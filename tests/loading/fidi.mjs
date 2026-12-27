// Run from the repo root with NYC tiles and Chrome. Set WK=1 for WebKit,
// SMALL=1 for a portrait viewport, SHOTS=1 for screenshot pairs, or ORDER=base,lab,bad
// to also serve corrupted bundles. Create temporary loopback TLS credentials with
// mkdir -p .cache && openssl req -x509 -newkey rsa:2048 -nodes -days 1 -subj /CN=localhost -keyout .cache/key -out .cache/cert
import {build} from 'esbuild';
import {chromium,webkit} from 'playwright';
import {createSecureServer} from 'node:http2';
import {readFileSync as read} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {gzipSync} from 'node:zlib';
import {blocks} from './model-blocks.mjs';
const dir='tiles/new-york/',city=JSON.parse(read(dir+'city.json'));
const {groups,files}=blocks(city,dir);
const scripts={};
async function compile(entry,format,define={},plugins=[]){
  return (await build({entryPoints:[entry],format,define,plugins,bundle:true,minify:true,write:false})).outputFiles[0].text;
}
const define={__WORKER__:JSON.stringify(await compile('src/worker.ts','iife'))};
scripts.base=await compile('src/index.ts','esm',define,[{name:'base',setup:b=>b.onLoad({filter:/\/stream\.ts$/},()=>({contents:execFileSync('git',['show',(process.env.BASE||'origin/main')+':src/stream.ts']).toString(),loader:'ts'}))}]);
scripts.lab=await compile('src/index.ts','esm',define);
const manifests=[city,{...city,modelBlocks:groups}].map(x=>gzipSync(JSON.stringify(x)));
const server=createSecureServer({key:read('.cache/key'),cert:read('.cache/cert'),allowHTTP1:true});
let delay=0,variant,log=[],start;
server.on('request',(req,res)=>{
  res.on('error',()=>{});
  const path=req.url.slice(1);
  if(path==='favicon.ico'){res.writeHead(204);res.end();return;}
  if(path===''){res.end('<style>body{margin:0}</style><div id="view" style="height:100vh"></div>');return;}
  if(path==='sdk.js'){res.setHeader('content-type','text/javascript');res.end(scripts[variant.startsWith('base')?'base':'lab']);return;}
  if(!path.startsWith(dir)&&path!=='mesh.bin'){res.writeHead(404);res.end();return;}
  const file=path.slice(dir.length);
  if(file.includes('..')){res.writeHead(400);res.end();return;}
  let bytes;
  if(file==='city.json'){res.setHeader('content-encoding','gzip');bytes=manifests[+(!variant.startsWith('base'))];}
  else if(files.has(file))bytes=variant==='bad'?Buffer.alloc(files.get(file).length):files.get(file);
  else try{bytes=read(path==='mesh.bin'?'wasm/mesh.wasm':path);}catch{res.writeHead(404);res.end();return;}
  log.push([file,bytes.length,Date.now()-start]);
  setTimeout(()=>{if(!res.destroyed)res.end(bytes)},delay);
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const browser=process.env.WK?await webkit.launch():await chromium.launch({channel:'chrome',args:['--use-angle=metal','--disk-cache-size=1000000']});
const fidi={center:[-74.01,40.7065],zoom:15,pitch:43,bearing:22};
try{
for(delay of (process.env.RTT||'80,800').split(',').map(Number)){
for(variant of (process.env.ORDER||'base,lab').split(',')){
const p=await browser.newPage({ignoreHTTPSErrors:true,viewport:process.env.SMALL?{width:390,height:844}:{width:1670,height:1208}});
p.on('pageerror',e=>console.error(e));p.on('console',m=>{if(m.type()==='error')console.error(m.text().slice(0,140))});
await p.goto('https://127.0.0.1:'+server.address().port);
await p.evaluate(async()=>{window.SDK=await import('/sdk.js')});
for(const [name,view] of Object.entries({fidi,pan:{...fidi,center:[-74.008,40.718]},close:{...fidi,zoom:17.7},back:fidi})){
log=[];start=Date.now();
const result=await p.evaluate(async({view,name})=>{
  const t=performance.now(),frames=[];let prev=t,ground,near;
  if(!window.map)window.map=new SDK.TiltshiftMap({container:'#view',city:'new-york',theme:'night',...view});
  else map.jumpTo(view);
  await map.ready;
  const stream=map.source;
  if(name==='fidi'){
    window.idleBytes=0;
    const start=stream.startBlock;
    if(start)stream.startBlock=function(block,background){
      if(background)window.idleBytes+=block.bytes;
      return start.call(this,block,background);
    };
  }
  const central=stream.city.landmarks.filter(m=>Math.hypot((m.center[0]-view.center[0])*84466,(m.center[1]-view.center[1])*111049)<500);
  let stopped=false;
  function frame(now){
    if(stopped)return;
    if(now<t){requestAnimationFrame(frame);return;}
    if(prev>t)frames.push(now-prev);prev=now;
    if(stream.groundTiles&&!stream.refining)ground??=now-t;
    if(stream.models.length&&central.every(m=>![m.file,m.overview].some(f=>stream.wanted.has('m/'+f)&&!stream.resident.has('m/'+f))))near??=now-t;
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
  const s=await map.whenIdle(),idle=performance.now()-t;
  stopped=true;frames.sort((a,b)=>a-b);
  return {ms:Math.round(idle),near:Math.round(near??idle),ground:Math.round(ground??idle),p95:Math.round(frames[Math.floor(frames.length*.95)]||0),errors:s.errors,tri:s.triangles,active:s.activeTiles,mem:Math.round(s.residentBytes/1e6)};
},{view,name});
const models=log.filter(([f])=>/^(landmarks|blocks)\//.test(f));
if(result.errors)throw Error('Map errors '+result.errors);
console.log(delay,variant,name,JSON.stringify({...result,requests:models.length,blocks:models.filter(([f])=>f.startsWith('blocks')).length,KB:Math.round(models.reduce((n,m)=>n+m[1],0)/1000),totalKB:Math.round(log.reduce((n,m)=>n+m[1],0)/1000)}));
if(process.env.SHOTS){
  await p.screenshot({path:'.cache/'+variant+name+'.png'});
  await p.evaluate(()=>map.overlay.style.visibility='hidden');
  await p.screenshot({path:'.cache/'+variant+name+'raw.png'});
  await p.evaluate(()=>map.overlay.style.visibility='');
}
if(name==='fidi'){await p.waitForTimeout(650);console.log('idle prefetch bytes',await p.evaluate(()=>window.idleBytes))}
if(delay>400||variant==='bad'||process.env.COLD)break;
}
await p.close();
}
}
}finally{await browser.close();server.close();}
