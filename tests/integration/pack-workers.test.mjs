import test from 'node:test'
import assert from 'node:assert/strict'
import {copyFile,mkdir,mkdtemp,readFile,rm} from 'node:fs/promises'
import {join} from 'node:path'
import {pathToFileURL} from 'node:url'
import {tmpdir} from 'node:os'
import {Worker} from 'node:worker_threads'
import {once} from 'node:events'
import {gzipSync} from 'node:zlib'
import {pack,packer,modeled} from '../../scripts/pack.mjs'
import {randomTile} from '../codec/random.mjs'

const file='boston/landmarks/fenway-park-small.bkm'

test('model-only batches need neither esbuild nor the survey modules',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'model-packer-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  for(const path of ['scripts','wasm'])await mkdir(join(dir,path))
  for(const path of ['scripts/pack.mjs','scripts/landmark-gzip.mjs','wasm/pack.wasm','wasm/models.wasm'])await copyFile(path,join(dir,path))
  const {pack}=await import(pathToFileURL(join(dir,'scripts/pack.mjs')))
  const input=await readFile('tiles/'+file),expected=(await packer())(input,true)
  assert.ok(expected)
  for(const n of [1,55]){
    const names=Array.from({length:n},(_,i)=>'boston/landmarks/test-'+i+'.bkm')
    const seen=new Set()
    const result=await pack(names,()=>input,(name,data)=>{
      assert.deepEqual(data,expected)
      assert.ok(!seen.has(name))
      seen.add(name)
    })
    assert.deepEqual(seen,new Set(names))
    assert.deepEqual(result,{files:n,kept:0,before:n*input.length,after:n*expected.length,odd:[]})
  }
})

test('workers can mix kinds, reuse borrowed inputs and recover after a bad file',async()=>{
  const model=await readFile('tiles/'+file),single=await packer()
  const names=Array.from({length:125},(_,i)=>i%2?'city/landmarks/a-'+i+'.bkm':'city/2/0_'+i+'.bkt')
  const bad=names[3],data=new Map(names.map((n,i)=>[n,n===bad?Buffer.from('bad'):modeled(n)?model:gzipSync(Buffer.from(randomTile(i+1).data))]))
  const expected=new Map()
  let before=0,after=0,kept=0
  for(const [name,b] of data){
    const got=name===bad?undefined:single(b,modeled(name))
    before+=b.length
    after+=(got??b).length
    if(!got)kept++
    expected.set(name,got??b)
  }
  const total=await pack(names,name=>data.get(name),(name,b)=>{
    assert.ok(Buffer.isBuffer(b))
    assert.deepEqual(b,expected.get(name))
    assert.ok(expected.delete(name))
  })
  assert.equal(expected.size,0)
  assert.deepEqual(total,{files:names.length,before,after,kept,odd:[bad]})
  assert.deepEqual(model,await readFile('tiles/'+file))
})

test('empty input skips setup, and file errors reach the caller',async()=>{
  assert.deepEqual(await pack([]),{files:0,before:0,after:0,kept:0,odd:[]})
  for(const n of [1,52]){
    const names=Array(n).fill(file)
    await assert.rejects(pack(names,async()=>{throw Error('read failed')}),/read failed/)
    await assert.rejects(pack(names,()=>Buffer.from('bad'),async()=>{throw Error('write failed')}),/write failed/)
  }
})

test('importing pack from an unrelated worker does not install a second message handler',{timeout:10000},async t=>{
  const url=new URL('../../scripts/pack.mjs',import.meta.url)
  const code='import '+JSON.stringify(url.href)
  const worker=new Worker(new URL('data:text/javascript,'+encodeURIComponent(code)))
  t.after(()=>worker.terminate())
  assert.deepEqual(await once(worker,'exit'),[0])
})

test('a failed batch waits for outstanding file operations before returning',async()=>{
  const names=Array.from({length:120},(_,i)=>'boston/landmarks/small-'+i+'.bkm')
  const model=await readFile('tiles/'+file)
  let reads=0,writes=0,active=0
  const delay=ms=>new Promise(done=>setTimeout(done,ms))
  await assert.rejects(pack(names,async()=>{
    active++
    const position=reads++
    try{
      await delay(position?25:5)
      if(!position)throw Error('missing input')
      return model
    }finally{active--}
  },()=>{writes++}),/missing input/)
  assert.equal(active,0)
  assert.equal(writes,0)
  assert.ok(reads<=6)
})
