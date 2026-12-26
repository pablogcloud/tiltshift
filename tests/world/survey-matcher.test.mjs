import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {surveyMatcher}=await source('src/world.ts');
const city={origin:[0,0],scale:[1,1],surveyContext:true};
function building(x=0,height=8,id=1){
  const ring=[[x,0],[x+6,0],[x+6,6],[x,6],[x,0]];
  return {id,properties:{render_height:height},geometry:{type:'Polygon',coordinates:[ring]}};
}
function roof(x=0,h=20){
  return {field:{x,y:0,width:6,height:6,step:1,values:new Uint16Array(36).fill(h*10)}};
}
const noFetch=()=>{throw Error('queried unchanged vector tiles');};

test('replacement tracks uploads, evictions, offsets and finer page masks',()=>{
  const match=surveyMatcher(),first=roof(),second=roof(10);
  assert.deepEqual(match(city,[],false,()=>[building(),building(10,8,2)]),[]);
  assert.deepEqual(match(city,[first],false,noFetch),[1]);
  assert.deepEqual(match(city,[first,second],false,noFetch),[1,2]);
  assert.deepEqual(match(city,[second],false,noFetch),[2]);
  second.offset=[-10,0,0];
  assert.deepEqual(match(city,[second],false,noFetch),[1]);
  second.field.cover={replaced:()=>true};
  assert.deepEqual(match(city,[second],false,noFetch),[]);
  delete second.field.cover;
  assert.deepEqual(match(city,[second],false,noFetch),[1]);
});

test('all fragments must be covered even when a tile adds another copy of an id',()=>{
  const match=surveyMatcher(),b=[roof()];
  assert.deepEqual(match(city,b,true,()=>[building()]),[1]);
  assert.deepEqual(match(city,b,true,()=>[building(),building(10)]),[]);
  assert.deepEqual(match(city,b,true,()=>[building(10)]),[]);
  assert.deepEqual(match(city,b,true,()=>[building()]),[1]);
  assert.deepEqual(match({...city,origin:[20,0]},b,false,()=>[building()]),[]);
});

test('a low surveyed podium cannot hide a tall world tower',()=>{
  const match=surveyMatcher(),low=roof(0,42);
  assert.deepEqual(match(city,[low],true,()=>[building(0,30)]),[1]);
  assert.deepEqual(match(city,[low],true,()=>[building(0,98)]),[]);
  assert.deepEqual(match(city,[roof(0,95)],false,noFetch),[1]);
  assert.deepEqual(match(city,[{...low,landmark:'tower'}],false,noFetch),[1]);
  assert.deepEqual(match({...city,terrain:'terrain.bin'},[low],true,()=>[building(0,98)]),[1]);
});

const tile={z:2,x:2,y:1};
function tower(x=2,id=15,properties={},owner=tile){
  const feature=building(x,102,id);
  feature.geometry.coordinates[0].forEach(p=>p[1]+=2);
  return {...feature,tile:owner,properties:{...feature.properties,...properties}};
}
function tracker(){
  const uploads=[];
  const match=surveyMatcher((c,w)=>{uploads.push(w)});
  return {uploads,match};
}
function block(h=9){
  return {field:{x:0,y:0,width:18,height:12,step:1,values:new Uint16Array(216).fill(h*10)}};
}

test('wall uploads track tile owners and height changes without changing covered IDs',()=>{
  const {match,uploads}=tracker(),b=block();
  const features=()=>[tower(2,15,{render_min_height:18}),tower(10,20,{render_height:7})];
  assert.deepEqual(match(city,[b],true,features),[20]);
  assert.equal(uploads.length,1);
  const [p]=uploads[0];
  assert.equal(uploads[0].length,1);
  assert.deepEqual([p.id,p.height,p.base],[15,102,18]);
  assert.deepEqual(p.clip.slice(0,3),[0,0,90]);
  assert.ok(p.clip[3]>66&&p.clip[3]<67);
  match(city,[b],false,noFetch);
  match(city,[b],true,features);
  assert.equal(uploads.length,1);
  match(city,[b],true,()=>[tower(2,15,{render_min_height:34})]);
  assert.equal(uploads[1][0].base,34);
  assert.deepEqual(match(city,[block(90)],false,noFetch),[15]);
  assert.deepEqual(uploads[2],[]);
  match(city,[b],false,noFetch);
  match(city,[],false,noFetch);
  assert.deepEqual(uploads.map(a=>a.length),[1,1,0,1,0]);
});

test('plot filters also suppress the buffered strip of a split custom tower',()=>{
  const {match,uploads}=tracker(),b=block();
  const roofs=()=>[tower(2,15),tower(6,16),tower(12,17)];
  match(city,[b],true,roofs);
  match(city,[b],false,noFetch,[15]);
  // 16 overlaps the discarded fragment. 17 only touches a seam.
  assert.deepEqual(uploads.at(-1).map(x=>x.id),[17]);
  match(city,[b],false,noFetch,[]);
  assert.deepEqual(uploads.at(-1).map(x=>x.id),[15,16,17]);
  match(city,[b],true,()=>[tower(2,15,{}, {...tile,x:1})]);
  assert.deepEqual(uploads.at(-1),[]);
});

test('no detail for hidden, unowned, low, terrain, or off-survey shells',()=>{
  const {match,uploads}=tracker(),b=block();
  const unknown=tower();delete unknown.tile;
  match(city,[b],true,()=>[unknown,tower(2,16,{hide_3d:true}),tower(3,17,{render_min_height:101}),
    tower(4,18,{render_height:23}),tower(20,19),tower(4,20,{render_min_height:-10})]);
  match({...city,terrain:'ground.bin'},[b],true,()=>[tower()]);
  match({...city,surveyContext:false},[b],true,()=>[tower()]);
  assert.deepEqual(uploads,[]);
});

test('a single visible ID never repaints a covered fragment for another tile',()=>{
  const {match,uploads}=tracker(),b=block(90);
  assert.deepEqual(match(city,[b],true,()=>[tower(),tower(12,15,{render_height:230})]),[]);
  assert.deepEqual(uploads[0].map(p=>p.height),[230]);
});

test('an empty overzoom clip does not restore a tower already covered by a landmark',()=>{
  const match=surveyMatcher(),field=[{...roof(),landmark:'hotel'}];
  const hotel=building(0,134),edge=building(10,134);
  edge.geometry.coordinates=[Array.from({length:4},()=>[10,4])];
  assert.deepEqual(match(city,field,true,()=>[hotel,edge]),[1]);
  assert.deepEqual(match(city,field,true,()=>[edge,hotel]),[1]);
  assert.deepEqual(match(city,field,true,()=>[edge]),[]);
  assert.deepEqual(match(city,field,true,()=>[edge,hotel,building(10,134)]),[]);
  assert.deepEqual(match(city,[],true,()=>[hotel,edge]),[]);
});

test('coalesce survey roof work only during a continuous move in the same city',async t=>{
  const {bindWorld,OPENFREEMAP}=await source('src/world.ts');
  let now=100,moving=true,zoom=16;
  t.mock.method(performance,'now',()=>now);
  const writes=[],events=new Map();
  const map={
    version:'6.20',getZoom:()=>zoom,isMoving:()=>moving,
    on:(key,fn)=>events.set(key,fn),getLayer:()=>true,getSource:()=>({}),
    isSourceLoaded:()=>true,querySourceFeatures:()=>[building(),building(10,8,2)],
    setPaintProperty(){},setLayoutProperty(){},setGlobalStateProperty(){},
    setFilter(id,filter){
      if(id==='bk-shadow')writes.push(filter[0]==='all'?filter.at(-1)[1][2][1]:[]);
    }
  };
  const layer=Object.assign(new EventTarget(),{
    id:'test',surveyInfill:true,infillCity:city,infillBatches:[roof()],covered:false,regions:[],
    setWorldInfill(){},setWorldDepth(){},setWorldWalls(){},setWorldGround(){}
  });
  const start=bindWorld(map,layer,OPENFREEMAP);
  const render=events.get('render');
  const host=globalThis.window;
  try{globalThis.window={setTimeout:()=>0};start();}
  finally{if(host===undefined)delete globalThis.window;else globalThis.window=host;}
  render();
  assert.deepEqual(writes,[[1]]);
  layer.infillBatches=[roof(10)];now+=10;render();
  assert.deepEqual(writes,[[1]]);
  now+=100;render();
  assert.deepEqual(writes,[[1],[2]]);
  layer.infillBatches=[roof()];moving=false;now++;render();
  assert.deepEqual(writes.at(-1),[1]);
  moving=true;layer.infillBatches=[roof(10)];render();
  assert.deepEqual(writes.at(-1),[2]);
  layer.infillCity={...city};layer.infillBatches=[roof()];now++;render();
  assert.deepEqual(writes.at(-1),[1]);
  zoom=13;now++;render();
  assert.deepEqual(writes.at(-1),[]);
  zoom=16;now++;render();
  assert.deepEqual(writes.at(-1),[1]);
});

test('a neighboring buffer cannot veto or authorize a survey match',()=>{
  const {match,uploads}=tracker();
  for(const height of [11,49]){
    const main=tower(2,15,{render_height:height});
    const copy=tower(0,15,{render_height:height},{z:2,x:1,y:1});
    const model={...roof(4,60),landmark:'theater'};
    assert.deepEqual(match(city,[model],true,()=>[main,copy]),[15]);
    assert.deepEqual(match(city,[model],true,()=>[copy]),[]);
    assert.deepEqual(match(city,[model],true,()=>[copy,main]),[15]);
    assert.deepEqual(match(city,[],false,noFetch),[]);
    assert.deepEqual(match(city,[model],false,noFetch),[15]);
    delete copy.tile;
    // Without a tile owner the old conservative rule still applies.
    assert.deepEqual(match(city,[model],true,()=>[main,copy]),[]);
  }
  assert.deepEqual(uploads,[]);
});

function part(w,e,t=tile,h=42,base=0){
  const f=tower(0,15,{render_height:h,render_min_height:base},t);
  f.geometry.coordinates=[[[w,1],[e,1],[e,5],[w,5],[w,1]]];
  return f;
}

test('a buffered eave can follow its covered roof without losing its neighbors or lighting a seam',()=>{
  const west={z:2,x:1,y:1};
  const main=part(-1.25,5.5),edge=part(-1.5,1.5,west),annex=part(-7,1.5,west);
  const model={...roof(2,60),landmark:'hotel'};
  const under=roof(-7,5);
  const {match,uploads}=tracker();
  const b=[model,{...under,field:{...under.field,values:new Uint16Array(36)}}];
  assert.deepEqual(match(city,b,true,()=>[main,edge]),[15]);
  assert.deepEqual(match(city,b,true,()=>[edge,main]),[15]);
  assert.deepEqual(uploads,[]);
  // A narrow end cap shares half its area with the main roof. A full
  // neighboring wing with the same overlap fraction is still a separate part.
  const cap=part(-4,1.5,west),wing=part(-4,1.5,west);
  cap.geometry.coordinates[0].forEach(v=>{v[1]=1+(v[1]-1)*.15});
  assert.deepEqual(match(city,b,true,()=>[main,cap]),[15]);
  assert.deepEqual(match(city,b,true,()=>[main,wing]),[]);
  assert.deepEqual(match(city,b,true,()=>[main,annex]),[]);
  assert.deepEqual(uploads.at(-1).map(w=>w.id),[15]);
  assert.deepEqual(match(city,b,true,()=>[main,edge]),[15]);
  assert.deepEqual(uploads.at(-1),[]);
  assert.deepEqual(match(city,b,true,()=>[edge,main,part(-19,-14,west)]),[]);
  assert.deepEqual(match(city,b,true,()=>[main,part(-1.5,1.5,west,94)]),[]);
  assert.deepEqual(match(city,b,true,()=>[main,part(-1.5,1.5,west,42,16)]),[]);
  assert.deepEqual(match(city,b,true,()=>[main,part(-1.5,1.5)]),[]);
  assert.deepEqual(match(city,b,true,()=>[main,edge]),[15]);
  assert.deepEqual(match(city,[],false,noFetch),[]);
  assert.deepEqual(match(city,b,false,noFetch),[15]);
  assert.deepEqual(surveyMatcher()(city,b,true,()=>[main,edge]),[]);
  assert.deepEqual(match({...city,surveyContext:false},b,true,()=>[main,edge]),[]);
});

test('a roof in an open courtyard is not a buffered copy of the surrounding shell',()=>{
  const main=part(-2,6);
  main.geometry.coordinates.push([[-1.5,1.1],[-1.5,4.9],[1.5,4.9],[1.5,1.1],[-1.5,1.1]]);
  const inner=part(-1,1,{z:2,x:1,y:1});
  const {match}=tracker();
  assert.deepEqual(match(city,[roof(2,60)],true,()=>[main]),[15]);
  assert.deepEqual(match(city,[roof(2,60)],true,()=>[main,inner]),[]);
});
