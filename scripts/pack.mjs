// Smaller copies of tiles and landmark models for the WebAssembly decoders. The
// formats are in docs/codec/packed.md and packed-models.md. Every result is
// decoded again with the module that ships and compared with the original
// before anyone can use it.
import {retainGzip} from './landmark-gzip.mjs'
import {readFileSync} from 'node:fs'
import {availableParallelism} from 'node:os'
import {fileURLToPath} from 'node:url'
import {gunzipSync} from 'node:zlib'
import {Worker,parentPort,workerData} from 'node:worker_threads'

/** Part of every address. A new model or prior needs the next number and a
 * new magic word, since a file only decodes with the prior that made it.
 * MODELS is the one for landmarks, which change on their own. */
export const FORMAT=1,MODELS=3
// Version 3 readers accept the original lossless frame. Below the
// encoder's 16 KiB search threshold there is little history to exploit.
// Keep those inputs on the original path, including later additions.
export const HISTORY_MIN_BYTES=16*1024
export const tiled=name=>/^[a-z0-9-]+\/([0-3]|paint)\/-?\d+_-?\d+\.bkt$/.test(name)

export const modeled=name=>/^[a-z0-9-]+\/landmarks\/[a-z0-9-]+\.bkm$/.test(name)

// Workers share compiled modules, never instances, memory or adaptive
// state. A model release has no use for the survey reader or its bundle.
async function prepare(tiles,models){
  const compile=name=>new WebAssembly.Module(readFileSync(new URL('../wasm/'+name+'.wasm',import.meta.url)))
  const encoder=compile('pack'),reader=models?compile('models'):undefined
  if(!tiles)return {encoder,reader}
  const {build}=await import('esbuild')
  const out=await build({entryPoints:[fileURLToPath(new URL('../src/wire.ts',import.meta.url))],bundle:true,format:'esm',write:false})
  const wire='data:text/javascript;base64,'+Buffer.from(out.outputFiles[0].contents).toString('base64')
  return {encoder,reader,decoder:compile('mesh'),wire}
}

/** Opens the encoder, and the decoders that check it. */
export async function packer(){return openPacker(await prepare(true,true))}

async function openPacker({encoder,reader,decoder,wire}){
  let enc,dec,models
  const {unpackTile}=wire?await import(wire):{}
  // No terrain and no angles. Unpacking uses neither.
  const words=8+2*812
  const open=()=>{
    enc=new WebAssembly.Instance(encoder).exports
    if(reader)models=new WebAssembly.Instance(reader).exports
    if(!decoder)return
    dec=new WebAssembly.Instance(decoder).exports
    const at=dec.setup(8*words)
    new Float64Array(dec.memory.buffer,at,words).fill(0)
    dec.start(at)
  }
  const place=(wasm,data)=>{
    const p=wasm.reserve(data.length)>>>0
    new Uint8Array(wasm.memory.buffer,p,data.length).set(data)
    return p
  }
  const work=(data,model)=>{
    if(model&&retainGzip(data))return
    const plain=gunzipSync(data)
    const raw=model?plain:new Uint8Array(unpackTile(plain.buffer.slice(plain.byteOffset,plain.byteOffset+plain.length)))
    place(enc,raw)
    const size=!model?enc.pack():
      raw.length<HISTORY_MIN_BYTES?enc.pack_model():enc.pack_model_v3()
    if(!size||size>=data.length)return
    // Own exactly these bytes. A worker can transfer them without detaching
    // the encoder memory or sharing a slab with the next result.
    const fromEncoder=enc.result()>>>0
    const small=Buffer.from(enc.memory.buffer.slice(fromEncoder,fromEncoder+size))
    const wasm=model?models:dec,p=place(wasm,small),found=(model?wasm.restore(p,size):wasm.unpack(p,size))>>>0
    if(!found)return
    const [from,length]=new Uint32Array(wasm.memory.buffer,found,2)
    if(Buffer.compare(raw,new Uint8Array(wasm.memory.buffer,from,length)))return
    return small
  }
  /** The packed file, or undefined if the original has to do. */
  return (data,model=false)=>{
    if(!enc)open()
    try{return work(data,model)}
    // An instance is of no use after a trap. The next tile gets a new one.
    catch(error){enc=undefined;throw error}
  }
}
/** Pack many files. `read` gets a name, and `write` a name and its contents,
 * which are the original bytes if packing did not work or did not help.
 * `odd` names those that made the encoder stop, which deserves a look. */
export async function pack(names,read,write){
  const total={files:names.length,before:0,after:0,kept:0,odd:[]}
  if(!names.length)return total
  const modules=await prepare(names.some(name=>!modeled(name)),names.some(modeled))
  const queue=names.values()
  let failure
  async function next(run){
    try{
      for(const name of queue){
        if(failure)return
        const data=await read(name)
        if(failure)return
        const {small,failed}=await run(data,modeled(name))
        if(failure)return
        if(failed)total.odd.push(name)
        if(!small)total.kept++
        total.before+=data.length
        total.after+=(small??data).length
        await write(name,small?Buffer.from(small.buffer,small.byteOffset,small.length):data)
      }
    }catch(error){failure??={error}}
  }
  // Most incremental releases are just a building and its preview.
  const count=Math.min(8,availableParallelism(),Math.ceil(names.length/50))
  if(count===1){
    const work=await openPacker(modules)
    await next((data,model)=>attempt(work,data,model))
  }else{
    await Promise.all(Array.from({length:count},one))
  }
  // No reads, writes or pending workers remain when the caller sees an error.
  if(failure)throw failure.error
  return total

  async function one(){
    let worker
    const pending=[]
    function stop(error){
      failure??={error}
      for(const item of pending.splice(0))item.reject(error)
    }
    const exited=code=>stop(Error('The packer stopped with '+code))
    try{
      worker=new Worker(new URL(import.meta.url),{workerData:{tiltshiftPacker:modules}})
      worker.once('error',stop)
      worker.once('exit',exited)
      // The worker encodes synchronously and answers in request order.
      worker.on('message',data=>pending.shift()?.resolve(data))
      const run=(data,model)=>new Promise((resolve,reject)=>{
        worker.postMessage({data,model})
        pending.push({resolve,reject})
      })
      // Overlap disk I/O with encoding. Each worker holds at most two files.
      await Promise.all([next(run),next(run)])
    }catch(error){stop(error)}
    finally{
      if(worker){
        worker.off('exit',exited)
        await worker.terminate()
      }
    }
  }
}

// Failure to encode or restore a file keeps the exact original.
function attempt(work,data,model){
  try{return {small:work(data,model)}}catch{return {failed:true}}
}
if(workerData?.tiltshiftPacker){
  const work=await openPacker(workerData.tiltshiftPacker)
  parentPort.on('message',({data,model})=>{
    const result=attempt(work,data,model)
    parentPort.postMessage(result,result.small?[result.small.buffer]:[])
  })
}
