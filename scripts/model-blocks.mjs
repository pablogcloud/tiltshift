import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {hash} from 'node:crypto';
import {writeFile} from 'node:fs/promises';
import {packer,MODELS} from './pack.mjs';

// Only overview assets. Keep the individual files for sparse views and fallback.
function blocks(city,load){
  const cells=new Map(),files=new Map(),groups=[];
  for(const [i,m] of city.landmarks.entries()){
    if(!m.overview||m.motion)continue;
    const [x,y]=m.position,key=[Math.floor(x/640),Math.floor(y/640)].join(',');
    const data=load(m.overview);
    if(data.length>16000)continue;
    if(!cells.has(key))cells.set(key,[]);
    cells.get(key).push({i,x,y,data});
  }
  function split(items){
    if(items.length<4)return;
    if(items.length>20||items.reduce((n,m)=>n+m.data.length,0)>65536){
      const span=k=>Math.max(...items.map(m=>m[k]))-Math.min(...items.map(m=>m[k]));
      const k=span('x')>span('y')?'x':'y';
      items.sort((a,b)=>a[k]-b[k]);
      const mid=items.length>>1;
      split(items.slice(0,mid));split(items.slice(mid));return;
    }
    const data=Buffer.concat(items.map(m=>m.data));
    const digest=hash('sha256',data);
    files.set(digest,data);
    groups.push([digest,items.map(m=>[m.i,m.data.length])]);
  }
  for(const items of cells.values())split(items);
  return {groups,files};
}

// Only enrich the website's own opening copy. Tile releases and the SDK
// still work without this optional index. Never mix inputs across releases.
export async function blockManifest(bytes,found,out){
  const city=JSON.parse(bytes);
  if(city.id!=='new-york'||city.store?.models?.format!==MODELS||MODELS!==3)return bytes;
  const encode=await packer();
  const inputs=new Map();
  const plain=blocks(city,file=>{
    if(!/^landmarks\/[a-z0-9-]+\.bkm$/.test(file))throw Error('Unexpected overview path');
    const name=city.id+'/'+file;
    const data=readFileSync(join('tiles',name));
    if(hash('sha256',data)!==found.files[name]?.[0])throw Error('Stale overview '+name);
    inputs.set(file,data);
    return data;
  });
  const {groups,files}=blocks(city,file=>{
    const data=inputs.get(file);
    return encode(data,true)??data;
  });
  if(!groups.length)return bytes;
  // The opening preview has no model decoder. Keep its copies separate.
  for(const [digest,data] of plain.files)files.set(digest,data);
  for(const [digest,data] of files)await writeFile(join(out,'start',digest+'.bin'),data);
  return Buffer.from(JSON.stringify({...city,modelBlocks:plain.groups,packedBlocks:groups,siteBlocks:true}));
}
