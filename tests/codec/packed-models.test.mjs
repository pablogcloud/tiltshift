// BL01 through BL03, the smaller copies of landmark models that only wasm/models.wasm reads.
import assert from 'node:assert/strict';
import {hash} from 'node:crypto';
import {existsSync,readFileSync,readdirSync} from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';
import {gunzipSync,gzipSync} from 'node:zlib';
import * as publication from '../../scripts/pack.mjs';
import {source} from '../modules.mjs';
import {Kernel,binary,decodeModel,difference,narrow} from './compare.mjs';
import {runPool} from './pool.mjs';
import {rng} from './random.mjs';

const codecWorker=new URL('./worker.mjs',import.meta.url);

const {Unpacker}=await source('src/models.ts');
const {MODELS,packer}=publication;
const pack=await packer(),exact=b=>b.buffer.slice(b.byteOffset,b.byteOffset+b.length);
const module=()=>Unpacker.load(async()=>readFileSync('wasm/models.wasm'));
const files=readdirSync('tiles').flatMap(c=>{
  const dir=`tiles/${c}/landmarks`;
  return existsSync(dir)?readdirSync(dir).filter(f=>f.endsWith('.bkm')).map(f=>dir+'/'+f):[];
}).sort();
assert.ok(files.length>1000);

// Any counts and any bytes, in each of the three versions.
function random(seed,large=false) {
  const r=rng(seed),int=n=>Math.floor(r()*n),out=[];
  const u16=v=>out.push(v&255,v>>8&255),u32=v=>{u16(v&65535);u16(v>>>16);};
  const version=[2,3,5][int(3)],n=large?2200+int(1000):1+int(400),t=large?1500+int(800):1+int(500),span=[3,200,65536][int(3)];
  out.push(66,77,48,48+version);u16(5+int(990));u32(n);u32(t);
  for(let i=0;i<8;i++)out.push(int(256));
  for(let i=0;i<3*n;i++)u16(int(span)-(span>>1));
  for(let i=0;i<t;i++)u32(int(2)?0xaabbcc40:int(2**32));
  let last=0;
  const zig=v=>{let x=v<0?-2*v-1:2*v;while(x>127){out.push(x&127|128);x>>=7;}out.push(x);};
  for(let i=0;i<t;i++){const f=[int(n),int(n),int(n)];zig(f[0]-last);zig(f[1]-f[0]);zig(f[2]-f[0]);last=f[0];}
  const some=(size,max)=>{const k=int(max);u16(k);for(let i=0;i<k*size;i++)out.push(int(256));};
  some(12,20);
  if(version>2)some(11,20);
  if(version>4)some(18,20);
  return Buffer.from(out);
}

// ALL=1 goes through every model instead of every fortieth.
test('packed landmarks of every city come back byte for byte and draw the same',{timeout:1800000},async()=>{
  const targets=files.filter((_,i)=>process.env.ALL||i%40===0);
  const results=await runPool(codecWorker,targets,{task:'packed-models-cities'});
  let before=0,after=0,kept=0;
  for(const r of results){before+=r.before;after+=r.after;kept+=r.kept;}
  assert.ok(after<before*.75,`${after} of ${before} bytes`);
  assert.ok(kept<files.length/50,kept+' kept');
});

test('random models survive packing, whatever they hold',async()=>{
  const count=+(process.env.FUZZ||400);
  const seeds=Array.from({length:count},(_,seed)=>seed);
  const results=await runPool(codecWorker,seeds,{task:'packed-models-fuzz'});
  const packed=results.reduce((sum,r)=>sum+r.packed,0);
  assert.ok(packed>Math.floor(count/2),packed+' packed');
});

test('a damaged, cut or foreign file is refused, and the next one is fine',async()=>{
  const unpacker=await module(),r=rng(5),int=n=>Math.floor(r()*n);
  const good=files.filter((_,i)=>i%500===7).map(f=>[gunzipSync(readFileSync(f)),pack(readFileSync(f),true)]).filter(g=>g[1]);
  assert.ok(good.length>3);
  for(let k=0;k<+(process.env.FUZZ||400);k++) {
    const [raw,small]=good[k%good.length];
    let bad=Buffer.from(small);
    if(k%5===0)bad=bad.subarray(0,int(bad.length));
    else if(k%5===1)bad[3]=48+[0,4,3,9][int(4)];
    else if(k%5===2)for(let i=0;i<8;i++)bad[4+i]=int(256);
    else if(k%5===3)bad[int(bad.length)]^=1<<int(8);
    else bad=Buffer.concat([bad.subarray(0,4),Buffer.from(Array.from({length:int(3000)},()=>int(256)))]);
    if(bad.equals(small))continue;
    const got=unpacker.unpack(exact(bad));
    // Never anything but the original.
    if(got)assert.ok(raw.equals(Buffer.from(got)),'case '+k);
    if(k%20===0)assert.ok(raw.equals(Buffer.from(unpacker.unpack(exact(small)))));
  }
  for(const other of [new ArrayBuffer(0),exact(Buffer.from('BL01')),exact(Buffer.from('BL02')),exact(Buffer.from('BL03')),exact(good[0][0]),exact(readFileSync(files[0]))])
    assert.equal(unpacker.unpack(other),undefined);
});

test('only the reader itself is taken for it, and only where it can run',async()=>{
  assert.ok(await module());
  for(const code of [readFileSync('wasm/mesh.wasm'),Buffer.from('<!doctype html>'),Buffer.alloc(0)])
    assert.equal(await Unpacker.load(async()=>code),undefined);
  assert.equal(await Unpacker.load(async()=>{throw Error('HTTP 404');}),undefined);
  // A policy without wasm-unsafe-eval refuses to compile. Don't download then.
  const {compile}=WebAssembly;let asked=0;
  WebAssembly.compile=async()=>{throw new WebAssembly.CompileError('blocked by CSP');};
  try{assert.equal(await Unpacker.load(async()=>{asked++;}),undefined);}finally{WebAssembly.compile=compile;}
  assert.equal(asked,0);
});

// The publishing script selects a version. Exercise all exports independently
// so the first format stays pinned after publication switches to the second.
const encoder=new WebAssembly.Instance(new WebAssembly.Module(readFileSync('wasm/pack.wasm'))).exports;
function encode(raw,format) {
  const at=encoder.reserve(raw.length);
  new Uint8Array(encoder.memory.buffer,at,raw.length).set(raw);
  const n=format===3?encoder.pack_model_v3():format===2?encoder.pack_model_v2():encoder.pack_model();
  assert.ok(n>0);
  const bytes=Buffer.from(new Uint8Array(encoder.memory.buffer,encoder.result(),n));
  assert.equal(bytes.toString('ascii',0,4),'BL0'+format);
  return bytes;
}

test('published models stay readable across the change of MODELS',()=>{
  // Never change a published digest. Add a new version and its own magic word.
  const expected={
    1:'8e34d2877a8690676ef52f3d59a5d7ce7fcfb089e15577824efa2f54acb18842',
    2:'c1f4f54fb1bfd7d90f193e4b79b3510a7cc77558aa2cde56d61dfbee19919f16',
    3:'b85fb60f9a1025ee21729c78e64879e253fe003f81845cc9942ccaca20bf8f5e',
  };
  const small=Array.from({length:40},(_,i)=>random(i));
  const zipped=small.map(raw=>gzipSync(raw,{level:0}));
  for(const version of [1,2,3]){
    const selected=small.map((raw,i)=>{
      const data=encode(raw,version);
      return data.length<zipped[i].length?data:Buffer.alloc(0);
    });
    assert.equal(hash('sha256',Buffer.concat(selected)),expected[version]);
  }
  // Include files large enough to use the additional instruction choices.
  const large=Array.from({length:24},(_,i)=>encode(random(i,true),2));
  assert.equal(hash('sha256',Buffer.concat(large)),'fbe86716bf8a8bcd09eaa3e43536fcf2252dd195702188534c9e17aae51f7e40');
  const sequence=Array.from({length:24},(_,i)=>encode(random(i,true),3));
  assert.equal(hash('sha256',Buffer.concat(sequence)),'2110e78071c54d5073206b9c06db92131c4b19c1999e3066c2a66b970e126ff1');
  // Check the publisher's selection against each immutable encoder. A
  // release may also retain the original frame below an explicit cutoff.
  const minimum=publication.HISTORY_MIN_BYTES??0;
  if(minimum)assert.equal(MODELS,3);
  for(const [i,raw] of [...small,...Array.from({length:4},(_,k)=>random(k,true))].entries()){
    const data=i<small.length?zipped[i]:gzipSync(raw,{level:0});
    const frame=encode(raw,raw.length<minimum?1:MODELS);
    const selected=frame.length<data.length?frame:undefined;
    assert.deepEqual(pack(data,true),selected,'published model '+i);
  }
});

test('the reader checks all model formats, their lengths and their canonical checksums',{timeout:300000},async()=>{
  const reader=await module();
  for(const file of files.filter((_,i)=>process.env.ALL||i%40===0)){
    const raw=gunzipSync(readFileSync(file));
    for(const version of [1,2,3]){
      const stream=encode(raw,version);
      assert.deepEqual(Buffer.from(reader.unpack(exact(stream))),raw,file);
    }
  }
  for(let seed=0;seed<80;seed++){
    const raw=random(seed,true);
    for(const version of [1,2,3]){
      const stream=encode(raw,version);
      const wrong=[1,2,3,4].filter(n=>n!==version).map(n=>{
        const data=Buffer.from(stream);
        data[3]=48+n;
        return data;
      });
      const crc=Buffer.from(stream);
      let pos=4;
      while(crc[pos++]&128){}
      crc[version!==1?crc.length-1:pos]^=1;
      const size=Buffer.from(stream);
      size[4]^=1;
      for(const bad of [...wrong,crc,size,stream.subarray(0,-1),Buffer.concat([stream,Buffer.alloc(2)])]){
        assert.equal(reader.unpack(exact(bad)),undefined);
      }
      assert.deepEqual(Buffer.from(reader.unpack(exact(stream))),raw);
    }
  }
});

test('a worker says when it can unpack models, and asks for the plain copy when it can not',async()=>{
  const file=files.find(f=>f.endsWith('fenway-park-small.bkm')),small=pack(readFileSync(file),true),position=[0,0,0];
  for(const works of [true,false])for(const site of [undefined,{level:0}]) {
    const replies=[];let wake;
    const self={postMessage(m){replies.push(m);wake?.();}};
    const until=async n=>{while(replies.length<n)await new Promise(done=>wake=done);};
    vm.runInContext(readFileSync('dist/worker.js','utf8'),vm.createContext({self,Blob,Response,DecompressionStream,TextDecoder,WebAssembly,
      fetch:async()=>works?new Response(readFileSync('dist/models.bin')):new Response('',{status:404})}));
    self.onmessage({data:{ways:[]}});
    self.onmessage({data:{id:1,data:exact(small),position,site}});
    await until(1);
    assert.deepEqual({...replies[0]},{id:1,plain:true});
    self.onmessage({data:{models:'models.bin'}});
    if(works){await until(2);assert.equal(replies[1].unpacks,true);}
    else await new Promise(done=>setTimeout(done,50));
    const n=replies.length;
    self.onmessage({data:{id:2,data:exact(small),position,site}});
    self.onmessage({data:{id:3,data:exact(small.subarray(0,500)),position,site}});
    self.onmessage({data:{id:4,data:exact(readFileSync(file)),position,site}});
    await until(n+3);
    const reply=id=>replies.find(m=>m.id===id);
    assert.ok(reply(4).mesh);
    if(works)assert.equal(difference(reply(4).mesh.vertices.byteLength,reply(2).mesh.vertices.byteLength),undefined);
    else assert.equal(reply(2).plain,true);
    assert.equal(reply(3).plain,true);
    assert.equal(replies.filter(m=>m.error).length,0);
  }
});
