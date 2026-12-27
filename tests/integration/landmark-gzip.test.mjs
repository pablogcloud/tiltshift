import test from 'node:test'
import assert from 'node:assert/strict'
import {readFile,glob} from 'node:fs/promises'
import {gunzipSync} from 'node:zlib'
import {retainGzip} from '../../scripts/landmark-gzip.mjs'
import {packer,pack,HISTORY_MIN_BYTES} from '../../scripts/pack.mjs'

// A gzip-only response stays cheap even when a new writer could save bytes.
// Content identity matters, including when a model moves to another folder.
test('the migration keeps native gzip responses by content',async()=>{
  const files=[]
  for await(const file of glob('tiles/*/landmarks/*.bkm')){
    const data=await readFile(file)
    if(retainGzip(data)){files.push(data);break}
  }
  // A partial or later catalog can have no original left. Exercise the
  // negative case below regardless of whether a historical file is present.
  assert.equal(retainGzip(Buffer.from('another model')),false)
  if(!files.length)return
  const [data]=files,other=Buffer.from(data)
  other[4]^=1 // gzip timestamp, without touching any model bytes
  assert.ok(gunzipSync(other).equals(gunzipSync(data)))
  assert.equal(retainGzip(other),false)
  const one=await packer()
  assert.equal(one(data,true),undefined)
  const names=Array.from({length:55},(_,i)=>'example/landmarks/moved-'+i+'.bkm')
  const written=new Set()
  const total=await pack(names,()=>data,(name,copy)=>{
    assert.ok(data.equals(copy))
    written.add(name)
  })
  assert.equal(written.size,names.length)
  assert.equal(total.kept,names.length)
  assert.deepEqual(total.odd,[])
})

test('the historical selection matches the complete BL01 release',{skip:!process.env.CHECK_LANDMARK_MIGRATION},async()=>{
  const pin=JSON.parse(await readFile('tiles.json'))
  assert.equal(pin.id,'d26b77f0c2556bc3','run this audit against the original pinned catalog')
  const encoder=new WebAssembly.Instance(new WebAssembly.Module(await readFile('wasm/pack.wasm'))).exports
  const reader=new WebAssembly.Instance(new WebAssembly.Module(await readFile('wasm/models.wasm'))).exports
  const packOne=await packer()
  assert.equal(HISTORY_MIN_BYTES,16*1024)
  let models=0,kept=0,smaller=0,original=0
  for await(const file of glob('tiles/*/landmarks/*.bkm')){
    const gzip=await readFile(file),raw=gunzipSync(gzip)
    const at=encoder.reserve(raw.length)
    new Uint8Array(encoder.memory.buffer,at,raw.length).set(raw)
    const size=encoder.pack_model()
    assert.ok(size,file)
    const legacy=new Uint8Array(encoder.memory.buffer,encoder.result(),size)
    const p=reader.reserve(size)
    new Uint8Array(reader.memory.buffer,p,size).set(legacy)
    const result=reader.restore(p,size)
    assert.ok(result,file)
    const [from,n]=new Uint32Array(reader.memory.buffer,result,2)
    assert.ok(raw.equals(new Uint8Array(reader.memory.buffer,from,n)),file)
    const plain=size>=gzip.length
    assert.equal(retainGzip(gzip),plain,file)
    const selected=packOne(gzip,true)
    assert.equal(!selected,plain,file)
    if(plain)kept++
    if(selected){
      assert.ok(selected.length<=size,file)
      if(raw.length<16*1024){
        assert.equal(selected.toString('ascii',0,4),'BL01',file)
        // packOne has a separate instance from the reference encoder.
        assert.ok(selected.equals(legacy),file)
        original++
      }else{
        assert.equal(selected.toString('ascii',0,4),'BL03',file)
      }
      if(selected.length<size)smaller++
    }
    models++
  }
  assert.deepEqual({models,kept,smaller,original},{models:3904,kept:39,smaller:3235,original:630})
})
