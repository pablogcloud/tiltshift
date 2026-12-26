import type {LngLat} from './types';

export type Tile={z:number;x:number;y:number};
export const scale=256;
/** Tiles from 12 up share their sources. Below it, London stands 14 m higher. */
export const broadest=12;
// Average 4 by 4 pixels of a level 12 tile, about 150 m across at the equator.
const block=4,cells=scale/block;
// Rise over run of the broad ground. Hills steeper than this keep their detail.
const gentle=.15,steep=.35;
// The lowest land and seabed are above this. Anything below is a hole.
const hole=-12000;
const equator=40075017;
const wrap=(x:number,n:number)=>(x%n+n)%n;
const smooth=(t:number)=>{t=Math.min(1,Math.max(0,t));return t*t*(3-2*t);};

type Box=[west:number,south:number,east:number,north:number];
/** 3DEP maps the bare ground here. The Aleutians continue past the dateline. */
const surveyed:Box[]=[[-125,24.3,-66.8,49.4],[-188,51,-129.9,71.6],[-161,18.8,-154.7,22.4]];
const fade=.1;

/** Degrees outside the elevation surveys of the United States, zero within. */
export function outsideSurvey([lng,lat]:LngLat){
  let nearest=Infinity;
  for(const [w,s,e,n] of surveyed){
    const x=w+wrap(lng-w,360),dx=x<=e?0:Math.min(x-e,w+360-x);
    nearest=Math.min(nearest,Math.hypot(dx,Math.max(s-lat,0,lat-n)));
  }
  return nearest;
}

const longitude=(u:number)=>360*u-180;
const latitude=(v:number)=>Math.atan(Math.sinh(Math.PI*(1-2*v)))*180/Math.PI;

/** Does any of the tile lie outside the surveys? */
export function needsBroadGround({z,x,y}:Tile){
  if(z<broadest)return false;
  const n=2**z;
  for(const u of [x,x+1])for(const v of [y,y+1])
    if(outsideSurvey([longitude(u/n),latitude(v/n)])>0)return true;
  return false;
}

export const height=(bytes:Uint8ClampedArray,i:number)=>bytes[i]*256+bytes[i+1]+bytes[i+2]/256-32768;
export function write(bytes:Uint8ClampedArray,i:number,value:number){
  const rgb=Math.round((32768+value)*256);
  if(rgb===Math.round((32768+height(bytes,i))*256))return false;
  bytes[i]=rgb>>>16;bytes[i+1]=(rgb>>>8)&255;bytes[i+2]=rgb&255;
  return true;
}

function average(bytes:Uint8ClampedArray){
  const total=new Float32Array(cells*cells),count=new Uint8Array(total.length);
  for(let j=0;j<scale;j++)for(let i=0;i<scale;i++){
    const h=height(bytes,4*(j*scale+i)),at=Math.floor(j/block)*cells+Math.floor(i/block);
    if(h>hole){total[at]+=h;count[at]++;}
  }
  for(let at=0;at<total.length;at++)total[at]=count[at]?total[at]/count[at]:0;
  return total;
}

// Cubic B-spline weights and their derivatives for one row of pixels.
function spline(first:number,step:number){
  const start=Math.floor(first)-1,at=new Int32Array(scale),w=new Float64Array(4*scale),d=new Float64Array(4*scale);
  for(let i=0;i<scale;i++){
    const u=first+i*step,k=Math.floor(u),t=u-k,s=1-t;
    at[i]=k-1-start;
    w.set([s*s*s/6,(3*t*t*t-6*t*t+4)/6,(3*s*s*s-6*s*s+4)/6,t*t*t/6],4*i);
    d.set([-s*s/2,(3*t*t-4*t)/2,(4*s-3*s*s)/2,t*t/2],4*i);
  }
  return {start,size:at[scale-1]+4,at,w,d};
}

/**
 * Outside the United States much of the elevation comes from radar. It records
 * treetops and roofs, so level streets rise and fall by 20 m and hide the
 * houses. Replace those bumps with the broad ground, and keep real hills.
 */
export function broadGround(load:(tile:Tile)=>Promise<Uint8ClampedArray>){
  const averages=new Map<string,Promise<Float32Array>>();
  function broad(x:number,y:number){
    const id=x+'/'+y;
    let saved=averages.get(id);
    if(saved)averages.delete(id);
    else {
      saved=load({z:broadest,x,y}).then(average);
      saved.catch(()=>averages.delete(id));
    }
    averages.set(id,saved);
    if(averages.size>48)averages.delete(averages.keys().next().value!);
    return saved;
  }
  /** Change the pixels in place. Returns whether any of them moved. */
  return async({z,x,y}:Tile,bytes:Uint8ClampedArray)=>{
    const n=2**z,step=2**(broadest-z)/block,world=cells*2**broadest;
    const cols=spline((x*scale+.5)*step-.5,step),rows=spline((y*scale+.5)*step-.5,step);
    // The spline reaches into the neighbors.
    const grid=new Float64Array(cols.size*rows.size),jobs=new Map<string,Promise<Float32Array>>();
    const cell=(i:number,j:number)=>{
      const u=wrap(cols.start+i,world),v=Math.min(world-1,Math.max(0,rows.start+j));
      return {tx:Math.floor(u/cells),ty:Math.floor(v/cells),at:(v%cells)*cells+u%cells};
    };
    for(let j=0;j<rows.size;j++)for(let i=0;i<cols.size;i++){
      const {tx,ty}=cell(i,j),id=tx+'/'+ty;
      if(!jobs.has(id))jobs.set(id,broad(tx,ty));
    }
    const ready=new Map(await Promise.all([...jobs].map(async([id,job])=>[id,await job] as const)));
    for(let j=0;j<rows.size;j++)for(let i=0;i<cols.size;i++){
      const {tx,ty,at}=cell(i,j);
      grid[j*cols.size+i]=ready.get(tx+'/'+ty)![at];
    }
    // Interpolate every row of cells across, then each column of pixels down.
    const across=new Float64Array(rows.size*scale),rise=new Float64Array(across.length);
    for(let j=0;j<rows.size;j++)for(let i=0;i<scale;i++)for(let k=0;k<4;k++){
      const h=grid[j*cols.size+cols.at[i]+k];
      across[j*scale+i]+=cols.w[4*i+k]*h;rise[j*scale+i]+=cols.d[4*i+k]*h;
    }
    let changed=false;
    for(let j=0;j<scale;j++){
      const lat=latitude((y+(j+.5)/scale)/n);
      const meters=equator/world*Math.cos(lat*Math.PI/180);
      for(let i=0;i<scale;i++){
        const share=smooth(outsideSurvey([longitude((x+(i+.5)/scale)/n),lat])/fade);
        if(!share)continue;
        let ground=0,east=0,south=0;
        for(let k=0;k<4;k++){
          const at=(rows.at[j]+k)*scale+i;
          ground+=rows.w[4*j+k]*across[at];
          east+=rows.w[4*j+k]*rise[at];
          south+=rows.d[4*j+k]*across[at];
        }
        const at=4*(j*scale+i),old=height(bytes,at);
        const slope=Math.hypot(east,south)/meters;
        const keep=old>hole?1-share*(1-smooth((slope-gentle)/(steep-gentle))):0;
        changed=write(bytes,at,ground+keep*(old-ground))||changed;
      }
    }
    return changed;
  };
}
