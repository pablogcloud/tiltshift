import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {hash,randomUUID} from 'node:crypto';
import {mkdir,rename,stat,readFile,writeFile} from 'node:fs/promises';
import {gunzipSync} from 'node:zlib';
import {packer,MODELS} from './pack.mjs';
import {retainGzip} from './landmark-gzip.mjs';

const digest=data=>hash('sha256',data);
const key=value=>digest(JSON.stringify(value));
// A delivery artifact may outlive a compiler or a change to the subdivision rule.
let revision;
const cacheVersion=()=>revision??=key([MODELS,...['./model-blocks.mjs','./pack.mjs','./landmark-gzip.mjs',
  '../wasm/pack.wasm','../wasm/models.wasm'].map(path=>digest(readFileSync(new URL(path,import.meta.url))))]);

async function previous(folder,name){
  if(!folder)return;
  try{
    const file=join(folder,name);
    if((await stat(file)).size>64*1024*1024)return;
    const seed=JSON.parse(await readFile(file,'utf8'));
    if(seed.version===cacheVersion())return seed;
  }catch{ /* A missing or incomplete seed is a cold build. */ }
}

// A code PR can supply the seed for a later trusted build. A matching file
// name alone is never sufficient. Prove that each packed slice restores the
// exact pinned input using the same decoder as the browser.
function verifier(){
  let wasm;
  return (data,original)=>{
    if(data.equals(original))return true;
    if(!data.length||data.length>=original.length||retainGzip(original))return false;
    try{
      wasm??=new WebAssembly.Instance(new WebAssembly.Module(readFileSync(new URL('../wasm/models.wasm',import.meta.url)))).exports;
      const at=wasm.reserve(data.length)>>>0;
      new Uint8Array(wasm.memory.buffer,at,data.length).set(data);
      const result=wasm.restore(at,data.length)>>>0;
      if(!result)return false;
      const [offset,length]=new Uint32Array(wasm.memory.buffer,result,2);
      return gunzipSync(original).equals(new Uint8Array(wasm.memory.buffer,offset,length));
    }catch{wasm=undefined;return false;}
  };
}

// Only split a changed 640 m cell. Stable file order keeps catalog insertion
// and removal from changing unrelated bundle URLs.
function partition(items){
  if(items.length<4)return [];
  if(items.length<=20&&items.reduce((n,m)=>n+m.data.length,0)<=65536)return [items];
  const span=k=>Math.max(...items.map(m=>m[k]))-Math.min(...items.map(m=>m[k]));
  const k=span('x')>span('y')?'x':'y';
  items.sort((a,b)=>a[k]-b[k]);
  const mid=items.length>>1;
  return [...partition(items.slice(0,mid)),...partition(items.slice(mid))];
}

// Cache membership by overview path. Catalog indices belong to one release
// and are always resolved again when producing its city manifest.
function restore(layout,items){
  if(!Array.isArray(layout)||!layout.length||layout.length>items.length/4)return;
  const left=new Map(items.map(m=>[m.file,m])),groups=[];
  for(const names of layout){
    if(!Array.isArray(names)||names.length<4||names.length>20)return;
    const group=[];
    for(const name of names){
      const item=left.get(name);
      if(!item)return;
      left.delete(name);group.push(item);
    }
    if(group.reduce((sum,m)=>sum+m.data.length,0)>65536)return;
    groups.push(group);
  }
  if(left.size)return;
  return groups;
}

function assemble(cells,kind,old,next,files,stats){
  const groups=[];
  for(const members of cells.values()){
    const items=members.filter(m=>m[kind].length<=16000).map(m=>({...m,data:m[kind]}));
    if(items.length<4)continue;
    const id=key([kind,items.map(m=>[m.file,m.x,m.y,m.sha,m.data.length])]);
    let layout=restore(old?.layouts?.[id],items);
    if(!layout){stats.partitions++;layout=partition(items);}
    next.layouts[id]=layout.map(group=>group.map(m=>m.file));
    for(const group of layout){
      const signature=key([kind,group.map(m=>[m.file,m.sha])]);
      const cached=old?.bundles?.[signature];
      let data;
      if(typeof cached==='string'&&cached.length<=88000){
        const candidate=Buffer.from(cached,'base64');
        let end=0;
        const matches=group.every(({data})=>{
          const start=end;
          end+=data.length;
          return candidate.subarray(start,end).equals(data);
        });
        if(matches&&end===candidate.length)data=candidate;
      }
      if(!data){data=Buffer.concat(group.map(m=>m.data));stats.built++;}
      else stats.reused++;
      next.bundles[signature]=data.toString('base64');
      const name=digest(data);
      files.set(name,data);
      groups.push([name,group.map(m=>[m.i,m.data.length])]);
    }
  }
  return groups;
}

// Website builds read verified pinned inputs. A separate survey publication
// already has both editions in memory. Do not encode its models a second time.
export async function blockManifest(bytes,found,out,{
  cache='.cache/http',seed=process.env.DELIVERY_SEED,tiles='tiles',report=console.log,survey
}={}){
  const city=JSON.parse(bytes);
  if(!/^[a-z0-9-]+$/.test(city.id)||city.landmarks.length<96||
    city.store?.models?.format!==MODELS||MODELS!==3)return bytes;
  const version=cacheVersion();
  const name='model-blocks-'+city.id+'.mb';
  const old=await previous(cache,name)??await previous(seed,name);
  const next={version,packed:{},layouts:{},bundles:{}};
  const stats={encoded:0,partitions:0,built:0,reused:0};
  const cells=new Map(),files=new Map(),verify=verifier();
  let encode;
  for(const [i,m] of city.landmarks.entries()){
    const file=m.overview;
    if(!file||m.motion)continue;
    if(!/^landmarks\/[a-z0-9-]+\.bkm$/.test(file))throw Error('Unexpected overview path');
    const path=city.id+'/'+file,sha=survey?digest(survey.files.get(file)):found.files[path]?.[0];
    if(!sha)throw Error('Stale overview '+path);
    const [x,y]=m.position,cell=[Math.floor(x/640),Math.floor(y/640)].join(',');
    if(!cells.has(cell))cells.set(cell,[]);
    cells.get(cell).push({i,x,y,file,path,sha});
  }
  for(const members of cells.values()){
    if(members.length<4)continue;
    members.sort((a,b)=>a.file<b.file?-1:a.file>b.file?1:0);
    for(const m of members){
      const data=survey?survey.files.get(m.file):readFileSync(join(tiles,m.path));
      if(digest(data)!==m.sha)throw Error('Stale overview '+m.path);
      m.plain=data;
      if(survey){
        m.packed=survey.small.get('l/'+m.path);
        if(!m.packed)throw Error('Missing packed overview '+m.path);
        continue;
      }
      const known=old?.packed?.[m.sha];
      if(typeof known==='string'&&known.length<=Math.ceil(data.length/3)*4){
        const candidate=Buffer.from(known,'base64');
        if(verify(candidate,data))m.packed=candidate;
      }
      if(!m.packed){
        encode??=await packer();
        m.packed=encode(data,true)??data;
        stats.encoded++;
      }
      next.packed[m.sha]=m.packed.toString('base64');
    }
  }
  const active=[...cells.values()].filter(members=>members.length>=4);
  const plain=assemble(active,'plain',old,next,files,stats);
  const packed=assemble(active,'packed',old,next,files,stats);
  if(!packed.length)return bytes;
  for(const [id,data] of files){
    if(survey)survey.small.set(city.id+'/blocks/'+id+'.bin',data);
    else await writeFile(join(out,'start',id+'.bin'),data);
  }
  // A new runner receives just this build's live entries, never a chain of
  // historical catalogs. The output directory is rebuilt on every release.
  try{
    await mkdir(cache,{recursive:true});
    const tmp=join(cache,name+'.'+randomUUID()+'.tmp');
    await writeFile(tmp,JSON.stringify(next));
    await rename(tmp,join(cache,name));
  }catch(error){console.warn('Skipped model bundle cache:',error.message);}
  report('Model bundles '+city.id,stats);
  return Buffer.from(JSON.stringify({...city,managedBlocks:true,modelBlocks:plain,packedBlocks:packed,siteBlocks:survey?undefined:true}));
}
