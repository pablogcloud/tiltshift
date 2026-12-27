// Runs in the browser. Use the built SDK workers, including real transfer,
// terrain, roof selection, compressed modules and gzip recovery paths.
import {readRelief} from '../../src/terrain.ts';
import {makeJudge} from './catalog-render.mjs';

function compare(a,b,where) {
  if(Object.is(a,b))return;
  if(!a||!b||typeof a!=='object'||typeof b!=='object'||a.constructor!==b.constructor)
    throw Error(where+' values or types differ');
  if(a instanceof ArrayBuffer||ArrayBuffer.isView(a)){
    const bytes=v=>v instanceof ArrayBuffer?new Uint8Array(v):new Uint8Array(v.buffer,v.byteOffset,v.byteLength);
    const x=bytes(a),y=bytes(b);
    if(x.length!==y.length)throw Error(where+' byte counts differ');
    for(let i=0;i<x.length;i++)if(x[i]!==y[i])throw Error(where+' differs at byte '+i);
    return;
  }
  if(Array.isArray(a)&&a.length!==b.length)throw Error(where+' different array lengths');
  const keys=Object.keys(a);
  if(keys.length!==Object.keys(b).length)throw Error(where+' different number of fields');
  for(const key of keys){
    if(!Object.hasOwn(b,key))throw Error(where+' missing '+key);
    compare(a[key],b[key],where+'.'+key);
  }
}

async function create(i) {
  const root=location.origin+'/'+i+'/';
  const worker=new Worker(root+'worker.js');
  const run=(data,transfer=[])=>new Promise((resolve,reject)=>{
    const timer=setTimeout(()=>reject(Error('Worker '+i+' timed out')),30000);
    worker.onmessage=event=>{clearTimeout(timer);resolve(event.data);};
    worker.onerror=err=>{clearTimeout(timer);reject(Error(err.message));};
    worker.postMessage(data,transfer);
  });
  if(!(await run({code:root+'mesh.bin'})).ready)throw Error('Mesh module unavailable');
  if(!(await run({models:root+'models.bin'})).unpacks)throw Error('Model reader unavailable');
  return {worker,run};
}

function median(values) {
  values.sort((a,b)=>a-b);
  const i=Math.floor(values.length/2);
  return values.length%2?values[i]:(values[i-1]+values[i])/2;
}

export async function start({pixels,rounds}) {
  const workers=await Promise.all([create(0),create(1)]);
  const judge=pixels?makeJudge(384):undefined;
  let id=0;
  return async()=>{
    const buf=await (await fetch('/city')).arrayBuffer();
    const size=new DataView(buf).getUint32(0,true);
    const {city,grid,ways,jobs}=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,size)));
    const take=([p,n])=>buf.slice(4+size+p,4+size+p+n);
    if(grid)city.relief=await readRelief(take(grid));
    for(const {worker} of workers)worker.postMessage({grid:city.relief,ways});
    const rows=[];
    for(const [index,job] of jobs.entries()){
      const {name,position,roofHeight}=job;
      const times=[[],[]],models=[];
      const request=async(i,source,record)=>{
        const data=take(source);
        const message={id:++id,position,roofHeight,data};
        const start=performance.now();
        const reply=await workers[i].run(message,[data]);
        if(record)times[i].push(performance.now()-start);
        if(!reply.mesh||reply.id!==id)throw Error(name+' worker '+i+' '+(reply.error??'requested fallback'));
        return reply.mesh;
      };
      // Establish a gzip reference and check both published representations.
      // This also warms each worker before its first timed job.
      const reference=await request(0,job.original,false);
      for(const i of [0,1]){
        const mesh=await request(i,job.copies[i],false);
        compare(reference,mesh,name+' worker '+i);
        models.push(mesh);
      }
      for(let round=0;round<rounds;round++){
        const first=(index+round)%2;
        for(const i of [first,1-first])await request(i,job.copies[i],true);
      }
      const frames=judge?await judge(city,job.id,models):undefined;
      rows.push({name,ms:times.map(median),frames});
    }
    return rows;
  };
}
