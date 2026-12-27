import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

// Only overview assets. Keep the individual files for sparse views and fallback.
export function blocks(city,dir,load=file=>readFileSync(join(dir,file))){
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
    const hash=createHash('sha256').update(data).digest('hex');
    files.set('blocks/'+hash+'.bin',data);
    groups.push([hash,items.map(m=>[m.i,m.data.length])]);
  }
  for(const items of cells.values())split(items);
  return {groups,files};
}
