import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {broadGround,height,needsBroadGround,outsideSurvey,write}=await source('src/broad-ground.ts');
const size=256;
const at=(z,lng,lat)=>({z,x:Math.floor((lng+180)/360*2**z),y:Math.floor((.5-Math.asinh(Math.tan(lat*Math.PI/180))/(2*Math.PI))*2**z)});
// Sample one continuous surface, in pixels of level 15, for any tile.
function image({z,x,y},surface){
  const bytes=new Uint8ClampedArray(4*size*size).fill(255),k=2**(15-z);
  for(let j=0;j<size;j++)for(let i=0;i<size;i++)
    write(bytes,4*(j*size+i),surface((x*size+i+.5)*k,(y*size+j+.5)*k));
  return bytes;
}
async function settle(tile,surface){
  const bytes=image(tile,surface);
  const changed=await broadGround(async t=>image(t,surface))(tile,bytes);
  return {changed,h:(i,j)=>height(bytes,4*(j*size+i))};
}
const saigon=at(15,106.695311,10.776982);
// Trees and roofs, 20 m from top to bottom every 190 m.
const bumps=(x,y)=>15+10*Math.sin(x*2*Math.PI/40)*Math.sin(y*2*Math.PI/40);

test('radar bumps on level ground settle below the roof of a house',async()=>{
  for(const z of [12,13,14,15]){
    const {changed,h}=await settle(at(z,106.695311,10.776982),bumps);
    assert.equal(changed,true);
    let low=Infinity,high=-Infinity;
    for(let j=0;j<size;j++)for(let i=0;i<size;i++){low=Math.min(low,h(i,j));high=Math.max(high,h(i,j));}
    assert(low>13&&high<17,z+': '+low+' to '+high);
  }
});

test('steep hills keep their detail and gentle slopes keep their grade',async()=>{
  const hill=(x,y)=>500+3*(x-saigon.x*size)+bumps(x,y);
  const steep=await settle(saigon,hill);
  for(const [i,j] of [[0,0],[90,31],[255,200]])
    assert(Math.abs(steep.h(i,j)-hill(saigon.x*size+i+.5,saigon.y*size+j+.5))<.01);
  const ramp=(x,y)=>100+.2*(x-saigon.x*size);
  const gentle=await settle(saigon,ramp);
  for(const i of [0,100,255])assert(Math.abs(gentle.h(i,50)-(100+.2*(i+.5)))<.05);
});

test('neighboring tiles meet without a step',async()=>{
  const west=await settle(saigon,bumps),east=await settle({...saigon,x:saigon.x+1},bumps);
  for(const j of [0,77,255])assert(Math.abs(west.h(255,j)-east.h(0,j))<.2);
});

test('a hole in the elevations takes the height of the ground around it',async()=>{
  const {h}=await settle(saigon,(x,y)=>Math.abs(x-saigon.x*size)<6&&Math.abs(y-saigon.y*size)<6?-32768:20);
  assert(Math.abs(h(0,0)-20)<.05);
});

test('the bare ground surveys of the United States stay as they are',async()=>{
  for(const p of [[-122.42,37.79],[-157.8,21.3],[-149.9,61.2],[173,52.9]]){
    assert.equal(outsideSurvey(p),0);
    assert.equal(needsBroadGround(at(15,...p)),false);
  }
  for(const p of [[106.7,10.8],[-.09,51.5],[139.7,35.7],[0,0]])assert(outsideSurvey(p)>1);
  assert.equal(needsBroadGround(at(11,106.7,10.8)),false);
  const denver=at(15,-104.99,39.74);
  assert.equal((await settle(denver,bumps)).changed,false);
});
