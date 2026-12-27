// After npm run build, use the same temporary TLS credentials as fidi.mjs.
// RATE is the shared tile response budget in decimal Mbps. RTT is in ms.
import {build} from 'esbuild';
import {chromium,webkit} from 'playwright';
import {createSecureServer} from 'node:http2';
import {readFileSync as read,existsSync,writeFileSync,mkdirSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {gzipSync} from 'node:zlib';
import {hash} from 'node:crypto';
import {packer,MODELS,FORMAT} from '../../scripts/pack.mjs';
import {blocks} from './model-blocks.mjs';
const dir='tiles/'+(process.env.CITY||'new-york')+'/',city=JSON.parse(read(dir+'city.json'));
const {groups,files}=blocks(city,dir);
const pack=await packer();
mkdirSync('.cache/packed',{recursive:true});
function packed(path){
  const original=read(dir+path),file='.cache/packed/'+hash('sha256',original);
  if(!existsSync(file))writeFileSync(file,pack(original,path.endsWith('.bkm'))??original);
  return read(file);
}
city.store={folders:['./'],models:{format:MODELS,folders:['/small/']},packed:{format:FORMAT,folders:['/small/']}};
const small=blocks(city,dir,packed);
for(const [name,bytes] of small.files)files.set(name,bytes);
let candidate={...city,modelBlocks:process.env.DUAL?groups:undefined,packedBlocks:small.groups,prefetchBlocks:!!process.env.AHEAD};
if(process.env.SITE){
  const {blockManifest}=await import(process.env.SITE);
  const entries={};
  for(const m of city.landmarks)if(m.overview)entries[city.id+'/'+m.overview]=[hash('sha256',read(dir+m.overview))];
  mkdirSync('.cache/start',{recursive:true});
  candidate=JSON.parse(await blockManifest(JSON.stringify(city),{files:entries},'.cache'));
  for(const [digest] of [...candidate.modelBlocks,...candidate.packedBlocks])files.set('blocks/'+digest+'.bin',read('.cache/start/'+digest+'.bin'));
}
candidate.managedBlocks=true;
const manifests=[city,candidate].map(x=>gzipSync(JSON.stringify(x)));
const scripts={},instant={base:{},lab:{}};
for(const name of ['base','lab']){
  const plugins=[{name:'gpu',setup:b=>b.onResolve({filter:/^\.{1,2}\/gpu$/},()=>({path:'./webgpu.js',external:true}))}];
  if(name==='base')plugins.push({name:'base',setup:b=>b.onLoad({filter:/\/stream\.ts$/},()=>({contents:execFileSync('git',['show',(process.env.BASE||'e635a30d1')+':src/stream.ts']).toString(),loader:'ts'}))});
  if(process.env.INSTANT){
    const chunks=await build({entryPoints:['src/instant.ts'],format:'esm',splitting:true,outdir:'instant',chunkNames:'[name]',external:['maplibre-gl'],plugins:[{name:'gpu',setup:b=>b.onResolve({filter:/^\.{1,2}\/gpu$/},()=>({path:'../webgpu.js',external:true}))},...plugins.slice(1)],bundle:true,minify:true,write:false,define:{__WORKER__:JSON.stringify(read('dist/worker.js','utf8'))}});
    for(const item of chunks.outputFiles)instant[name]['instant/'+item.path.split('/').pop()]=item.contents;
  }
  scripts[name]=(await build({entryPoints:['src/map.ts'],format:'esm',external:['maplibre-gl'],plugins,bundle:true,minify:true,write:false,define:{__WORKER__:JSON.stringify(read('dist/worker.js','utf8'))}})).outputFiles[0].contents;
}
let lab=false,log=[],queue=[],delay=0,rate=0;
const clock=setInterval(()=>{
  let budget=rate*125*5;
  while(queue.length&&budget>0){
    const item=queue.shift(),{res,bytes}=item;
    if(res.destroyed)continue;
    const n=Math.min(4096,bytes.length,budget);
    res.write(bytes.subarray(0,n));budget-=n;
    if(n===bytes.length)res.end();
    else queue.push({res,bytes:bytes.subarray(n)});
  }
},5);
const server=createSecureServer({key:read('.cache/key'),cert:read('.cache/cert'),allowHTTP1:true});
server.on('request',(req,res)=>{
  res.on('error',()=>{});
  const path=new URL(req.url,'https://localhost').pathname.slice(1);
  if(!path||path.includes('..')){res.writeHead(400);res.end();return;}
  const siteBlock=/^start\/[a-f0-9]{64}\.bin$/.test(path);
  const tile=path.startsWith(dir)||path.startsWith('small/')||siteBlock;
  const file=siteBlock?'blocks/'+path.slice(6):path.slice(path.startsWith(dir)?dir.length:6);
  let bytes;
  try{
    if(tile&&file==='city.json'){res.setHeader('content-encoding','gzip');bytes=manifests[+lab];}
    else if(tile&&files.has(file)&&process.env.BAD==='missing'){log.push({path,file,size:0});res.writeHead(404);res.end();return;}
    else if(tile&&files.has(file))bytes=process.env.BAD?Buffer.alloc(files.get(file).length):files.get(file);
    else if(path.startsWith('small/'))bytes=packed(file);
    else if(instant[lab?'lab':'base'][path])bytes=instant[lab?'lab':'base'][path];
    else if(path==='map.js')bytes=scripts[lab?'lab':'base'];
    else bytes=read(path.startsWith('tiles/')?path:'dist/'+path);
  }catch{console.error('missing',path);res.writeHead(404);res.end();return;}
  const mime={js:'text/javascript',mjs:'text/javascript',css:'text/css',html:'text/html',json:'application/json'};
  res.setHeader('content-type',mime[path.split('.').at(-1)]||'application/octet-stream');
  if(!tile){res.end(bytes);return;}
  log.push({path,file,size:bytes.length});
  setTimeout(()=>{if(!res.destroyed)rate?queue.push({res,bytes}):res.end(bytes)},delay);
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const frames=new Map();
const browser=process.env.WK?await webkit.launch():await chromium.launch({channel:'chrome',args:['--enable-gpu','--enable-unsafe-webgpu','--ignore-gpu-blocklist','--use-angle=metal','--disk-cache-size=1000000']});
try{
for(const renderer of (process.env.GPU||'webgl2').split(',')){
for(const profile of (process.env.NET||'80:10').split(',')){
[delay,rate]=profile.split(':').map(Number);
for(const variant of (process.env.ORDER||'base,lab').split(',')){
lab=variant==='lab';log=[];queue=[];
const p=await browser.newPage({ignoreHTTPSErrors:true,viewport:process.env.SMALL?{width:390,height:844}:{width:1400,height:960}});
await p.route('https://tiles.tiltshiftmaps.com/model-blocks.json',async route=>{
  await new Promise(ok=>setTimeout(ok,delay));
  await route.fulfill({json:process.env.OFF?[]:[city.id],headers:{'access-control-allow-origin':'*'}});
});
p.on('pageerror',e=>console.error(e.message.slice(0,200)));
p.on('console',m=>{if(m.type()==='error')console.error(m.text().slice(0,140))});
if(renderer==='webgl2')await p.addInitScript(()=>Object.defineProperty(navigator,'gpu',{value:undefined}));
const url='https://127.0.0.1:'+server.address().port+'/world.html?local&'+(process.env.INSTANT?'instant&':'')+'theme=night&renderer='+renderer+'&view='+(process.env.VIEW||'-74.01,40.7065,15,43,22');
await p.goto(url,{waitUntil:'domcontentloaded'});
await p.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0,null,{timeout:45000});
for(const step of process.env.COLD?['open']:process.env.TRIP?['open','fidi']:['open','move','close','return']){
  const result=await p.evaluate(async step=>{
    const layer=map.tiltshift,t=step==='open'?0:performance.now(),times=[];
    let last,done=false;
    function frame(now){if(!done){if(last)times.push(now-last);last=now;requestAnimationFrame(frame)}}
    requestAnimationFrame(frame);
    if(step!=='open'){
      const center=step==='move'?[-74.008,40.718]:[-74.01,40.7065];
      await new Promise(ok=>{map.once('moveend',ok);map.easeTo({center,pitch:43,zoom:step==='close'?17.7:15,bearing:step==='move'?100:22,duration:900,essential:true})});
    }
    await layer.whenIdle();
    done=true;times.sort((a,b)=>a-b);
    const s=layer.getStats();
    return {index:layer.stream.blocks?.size,failed:layer.stream.unavailable?.size,root:layer.stream.root,backend:layer.backend,ms:Math.round(performance.now()-t),p95:times.length?Math.round(times[Math.floor(times.length*.95)]):null,errors:s.errors,active:s.activeTiles,pending:s.pending,mem:Math.round(s.residentBytes/1e6)};
  },step);
  const models=log.filter(x=>/^(landmarks|blocks)\//.test(x.file));
  console.log(profile,variant,step,JSON.stringify({...result,models:models.length,blocks:models.filter(x=>x.file.startsWith('blocks')).length,packed:models.filter(x=>x.path.startsWith('small/')).length,kB:Math.round(models.reduce((n,x)=>n+x.size,0)/1000)}));
  if(result.errors||(result.failed&&!process.env.BAD)||result.backend!==renderer||result.pending)throw Error('Incorrect host state');
  if(process.env.OFF&&models.some(x=>x.file.startsWith('blocks/')))throw Error('Disabled city requested blocks');
  if(lab&&!process.env.OFF&&!process.env.INSTANT&&step==='open'&&!process.env.VIEW&&!models.some(x=>x.file.startsWith('blocks/')))throw Error('No blocks requested');
  if(step==='fidi'&&lab&&!models.some(x=>x.file.startsWith('blocks/')))throw Error('FiDi trip skipped blocks');
  if(process.env.PIXELS){
    const pixels=await p.evaluate(async()=>{
      const cv=map.getCanvas(),copy=document.createElement('canvas');
      copy.width=cv.width;copy.height=cv.height;
      const ctx=copy.getContext('2d');
      await new Promise(ok=>{map.once('render',()=>{ctx.drawImage(cv,0,0);ok()});map.triggerRepaint()});
      const data=ctx.getImageData(0,0,cv.width,cv.height).data;
      const digest=await crypto.subtle.digest('SHA-256',data);
      return {hash:Array.from(new Uint8Array(digest)).join('-'),labels:map.tiltshift.labels.active.size};
    });
    console.log(variant,step,'pixels',pixels.hash.slice(0,24),'labels',pixels.labels);
    const key=[renderer,profile,step].join('/');
    if(frames.has(key)&&frames.get(key)!==pixels.hash)throw Error('Scene changed '+key);
    frames.set(key,pixels.hash);
  }
  if(process.env.SHOTS)await p.screenshot({path:'.cache/'+renderer+variant+step+'.jpg',quality:93});
  log=[];
}
await p.close();
}
}
}
}finally{clearInterval(clock);await browser.close();server.close();}
