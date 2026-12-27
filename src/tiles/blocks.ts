import type {CityManifest} from '../types';

export type ModelBlock=[string,[number,number][]];
export interface Block {hash:string; keys:string[]; sizes:number[]; bytes:number; x:number; y:number}

export type BlockCity=CityManifest&{
  modelBlocks?:ModelBlock[];
  packedBlocks?:ModelBlock[];
  prefetchBlocks?:boolean;
  managedBlocks?:boolean;
  siteBlocks?:boolean;
};
export function indexBlocks(city:BlockCity,packed=false){
  const index=new Map<string,Block>();
  for(const [hash,items] of (packed?city.packedBlocks:city.modelBlocks)??[]){
    if(!/^[a-f0-9]{64}$/.test(hash)||items.length>20||items.length<4)continue;
    const block:Block={hash,keys:[],sizes:[],bytes:0,x:0,y:0};
    for(const [i,size] of items){
      const m=city.landmarks[i];
      if(!m?.overview||!Number.isInteger(size)||size<=0)break;
      block.keys.push('m/'+m.overview);
      block.sizes.push(size);
      block.bytes+=size;
      block.x+=m.position[0]/items.length;
      block.y+=m.position[1]/items.length;
    }
    if(block.bytes<=65536&&block.keys.length===items.length)
      for(const key of block.keys)index.set(key,block);
  }
  return index;
}

export async function verifyBlock(block:Block,data:ArrayBuffer){
  if(data.byteLength!==block.bytes)throw Error('Wrong block length');
  const digest=new Uint8Array(await crypto.subtle.digest('SHA-256',data));
  if(Array.from(digest,b=>b.toString(16).padStart(2,'0')).join('')!==block.hash)
    throw Error('Wrong block digest');
}


// Only published manifests opt in. A failed lookup leaves the normal queue
// running. Share the lookup across preview and full streams on this page.
let policy:Promise<Set<string>>|undefined;
export async function permitted(id:string){
  policy??=(async()=>{
    try{
      const response=await fetch('https://tiles.tiltshiftmaps.com/model-blocks.json',{
        cache:'no-store',credentials:'omit',signal:AbortSignal.timeout(3000)
      });
      const list=response.ok&&await response.json();
      if(Array.isArray(list)&&list.every(value=>typeof value==='string'))return new Set<string>(list);
    }catch{}
    return new Set<string>();
  })();
  return (await policy).has(id);
}
