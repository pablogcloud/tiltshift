// Compare two built checkouts against a single local catalog. Both roots must
// be trusted. The packers are the actual release scripts from those roots.
// See docs/codec/catalog-audit.md for the command line and timing boundaries.
import assert from 'node:assert/strict';
import {hash} from 'node:crypto';
import {once} from 'node:events';
import {globSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {join, resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {gunzipSync,gzipSync} from 'node:zlib';
import {build} from 'esbuild';
import {chromium, webkit} from 'playwright';

const [before,after,...rest]=process.argv.slice(2);
if(!before||!after||rest.some(x=>!['--pixels','--no-growth','--architecture'].includes(x)))throw Error('Pass BEFORE AFTER [--architecture] [--pixels] [--no-growth]');
const pixels=rest.includes('--pixels');
const family=process.env.BROWSER??'chromium',engine={chromium,webkit}[family];
if(!engine)throw Error('Use BROWSER=chromium or BROWSER=webkit');
const rounds=Number(process.env.ROUNDS??3);
if(!Number.isInteger(rounds)||rounds<1)throw Error('ROUNDS must be a positive integer');
const read=file=>readFileSync(file);
const json=file=>JSON.parse(read(file));
const sha=data=>hash('sha256',data);
const files=new Map();
const send=(path,body,type='application/octet-stream')=>files.set(path,{body,type});
send('/',Buffer.from('<!doctype html><title>Catalog comparison</title><link rel="icon" href="data:,">'),'text/html');
const browserCode=await build({entryPoints:['tests/codec/catalog-worker.mjs'],format:'esm',bundle:true,write:false});
send('/run.js',browserCode.outputFiles[0].contents,'text/javascript');

const experiment=rest.includes('--architecture')?await import('./architecture.mjs'):undefined;
const variants=[];
for(const [i,dir] of [before,after].entries()){
  const {packer,MODELS,HISTORY_MIN_BYTES=0}=await import(pathToFileURL(resolve(dir,'scripts/pack.mjs')));
  const digests={'pack.wasm':sha(read(join(dir,'wasm/pack.wasm')))};
  for(const file of ['worker.js','models.bin','mesh.bin']){
    const data=read(join(dir,'dist',file));
    if(file.endsWith('.bin')){
      const wasm=read(join(dir,'wasm',file.replace('.bin','.wasm')));
      assert.ok(gunzipSync(data).equals(wasm),'Stale '+dir+'/dist/'+file);
      digests[file]=sha(wasm);
    }else digests[file]=sha(data);
    send('/'+i+'/'+file,data,file.endsWith('.js')?'text/javascript':undefined);
  }
  const module=new WebAssembly.Module(read(join(dir,'wasm/models.wasm')));
  const reader=new WebAssembly.Instance(module).exports;
  const variant={dir:resolve(dir),version:MODELS,minimum:HISTORY_MIN_BYTES,digests,pack:await packer(),reader};
  if(i===1&&experiment){
    const trial=experiment.buildTrial(dir);
    variant.version='architecture';
    variant.reader=new WebAssembly.Instance(new WebAssembly.Module(trial.decoder)).exports;
    variant.search=experiment.trialPacker(trial,variant.pack,(frame,raw)=>verify(variant,frame,raw,'trial'));
    digests['trial-pack.wasm']=sha(trial.encoder);
    digests['models.bin']=sha(trial.decoder);
    digests['worker.js']=sha(trial.worker);
    send('/1/worker.js',trial.worker,'text/javascript');
    send('/1/models.bin',gzipSync(trial.decoder));
  }
  variants.push(variant);
}

// Restore the selected representation independently of the release packer.
function verify({reader,version,minimum},packed,raw,name){
  const frame=version===3&&raw.length<minimum?1:version;
  const magic=packed.toString('ascii',0,4);
  if(version==='architecture')assert.match(magic,/^B(?:L0[13]|[RS]03|A0[345])$/,name);
  else assert.equal(magic,'BL0'+frame,name);
  const p=reader.reserve(packed.length);
  new Uint8Array(reader.memory.buffer,p,packed.length).set(packed);
  const ptr=reader.restore(p,packed.length);
  assert.ok(ptr,name);
  const [at,len]=new Uint32Array(reader.memory.buffer,ptr,2);
  assert.ok(raw.equals(new Uint8Array(reader.memory.buffer,at,len)),name);
}

// Send one city at a time. The browser receives both representations in
// the same request and slices them outside the measured worker calls.
let next=0;
function cityData(id,rows){
  assert.match(id,/^[a-z0-9-]+$/);
  const root='tiles/'+id+'/';
  const {origin,scale,bounds,terrain,landmarks}=json(root+'city.json');
  const parts=[],jobs=[];
  let size=0;
  function add(data){
    const at=size;
    parts.push(data);
    size+=data.length;
    return [at,data.length];
  }
  const grid=terrain?add(read(root+terrain)):undefined;
  const ways=landmarks.flatMap(m=>m.replaceWays??[]);
  for(const m of landmarks)for(const file of [m.file,m.overview]){
    if(!file)continue;
    assert.match(file,/^landmarks\/[a-z0-9-]+\.bkm$/);
    const name=root+file;
    const gzip=read(name),plain=gunzipSync(gzip);
    const row={name,raw:plain.length,sha256:sha(plain),gzip:gzip.length,variants:[]};
    const original=add(gzip),copies=[];
    const first=next++%2;
    for(const i of [first,1-first]){
      // pack() restores and compares each compressed result before returning it.
      const start=performance.now();
      const {pack,search}=variants[i];
      const {packed,mode}=search?search(gzip):{packed:pack(gzip,true)};
      const ms=performance.now()-start;
      if(packed)verify(variants[i],packed,plain,name);
      const body=packed??gzip;
      assert.ok(body.length<=gzip.length,name);
      row.variants[i]={bytes:body.length,sha256:sha(body),fallback:!packed,packMs:ms,mode};
      copies[i]=packed?add(body):original;
    }
    rows.push(row);
    const roofHeight=!m.motion&&m.height>=45&&(m.group==='tower'||m.group==='building')?m.height:undefined;
    jobs.push({name,id:m.id,original,copies,position:m.position,roofHeight});
  }
  const meta=Buffer.from(JSON.stringify({city:{id,origin,scale,bounds},grid,ways,jobs}));
  const length=Buffer.alloc(4);
  length.writeUInt32LE(meta.length);
  return Buffer.concat([length,meta,...parts]);
}

const server=createServer((request,response)=>{
  const asset=files.get(request.url);
  if(!asset){response.writeHead(404).end();return;}
  response.writeHead(200,{'cache-control':'no-store','content-type':asset.type,
    'cross-origin-opener-policy':'same-origin','cross-origin-embedder-policy':'require-corp'});
  response.end(asset.body);
});
server.listen(0,'127.0.0.1');
await once(server,'listening');
let browser;
try{
  browser=await engine.launch(family==='chromium'?{channel:process.env.CHANNEL,args:['--enable-gpu','--ignore-gpu-blocklist']}:{});
  const page=await browser.newPage();
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  await page.evaluate(async options=>{
    const {start}=await import('/run.js');
    window.compare=await start(options);
  },{rounds,pixels});
  const all=[];
  for(const {id} of json('tiles/catalog.json').cities){
    const rows=[];
    const input=cityData(id,rows);
    if(!rows.length)continue;
    send('/city',input);
    const output=await page.evaluate(()=>window.compare());
    assert.equal(output.length,rows.length);
    for(const [i,row] of rows.entries()){
      assert.equal(row.name,output[i].name);
      all.push({...row,...output[i]});
    }
    assert.deepEqual(errors,[]);
  }
  const local=globSync('tiles/*/landmarks/*.bkm').map(name=>name.replaceAll('\\','/'));
  assert.ok(all.length>0);
  assert.deepEqual(all.map(r=>r.name).sort(),local.sort(),'Every local model must be covered once');
  const stats=variants.map(({dir,version,digests},i)=>{
    const sum=f=>all.reduce((a,b)=>a+f(b),0);
    const times=all.map(r=>r.ms[i]).sort((a,b)=>a-b);
    return {root:dir,version,digests,files:all.length,raw:sum(r=>r.raw),gzip:sum(r=>r.gzip),
      bytes:sum(r=>r.variants[i].bytes),fallback:sum(r=>+r.variants[i].fallback),
      packMs:sum(r=>r.variants[i].packMs),workerMs:sum(r=>r.ms[i]),p95:times[Math.ceil(.95*times.length)-1]};
  });
  console.table(stats.map(({digests,...s})=>s));
  const changed=all.filter(r=>r.variants[1].bytes>r.variants[0].bytes);
  const folder='.cache/codec-audit';
  mkdirSync(folder,{recursive:true});
  const file=join(mkdtempSync(folder+'/'+family+'-'),'results.json');
  writeFileSync(file,JSON.stringify({family,version:browser.version(),rounds,pixels,stats,files:all}));
  console.log('Checked',all.length,'files. Larger copies',changed.length,'Report',file);
  if(rest.includes('--no-growth'))assert.equal(changed.length,0,changed.slice(0,8).map(r=>r.name).join(', '));
}finally{
  await browser?.close();
  server.closeAllConnections();
  server.close();
}
