import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from '../modules.mjs';

const {SurveyWalls,wallMesh}=await source('src/camera/survey-walls.ts');
const square=[[0,0],[20,0],[20,14],[0,14],[0,0]];
const court=[[4,4],[16,4],[16,10],[4,10]];
const wall={id:74002,rings:[square,court],height:98,base:12};

test('world walls retain the base and top, with inward faces in holes and no new roof',()=>{
  const mesh=wallMesh([wall]),v=new Float32Array(mesh.vertices),n=new Uint32Array(mesh.vertices);
  assert.equal(mesh.indices.length,8*6);
  assert.equal(v.length,8*4*8);
  assert(!mesh.field);
  for(let i=0;i<v.length;i+=32){
    assert.deepEqual([v[i+2],v[i+10],v[i+18],v[i+26]],[12,12,98,98]);
    assert.equal(v[i+6],0);assert.equal(v[i+22],86);
    assert((n[i+7]>>>16)>48);
  }
  // The south edges of the exterior and the courtyard face opposite ways.
  const normals=[];
  for(let i=0;i<v.length;i+=32)if(v[i+1]===v[i+9]&&v[i]<v[i+8])normals.push((n[i+3]>>>8)&255);
  assert.equal(normals.length,2);
  assert.notEqual(normals[0],normals[1]);
  assert.deepEqual(mesh.vertices,wallMesh([wall]).vertices);
});

test('empty, corrupt and very thin fragments do not create GPU work',()=>{
  const invalid=[{base:-2},{height:Infinity},{height:NaN},{height:2000},{height:13},{rings:[[[1,0],[2,0],[3,0]]]},{rings:[]}];
  assert.equal(wallMesh(invalid.map(changes=>({...wall,...changes}))),undefined);
  assert.equal(wallMesh([]),undefined);
});

test('only the latest mesh uploads on a matching frame and it releases exactly once',()=>{
  let uploads=0,disposals=0;
  const device={upload(m){uploads++;return {bytes:m.indices.byteLength+m.vertices.byteLength,destroy(){disposals++}}}};
  const scene=new SurveyWalls(),city={id:'sample'};
  scene.set(city,[wall]);scene.set(city,[wall,wall]);
  assert.equal(scene.draw(device,{...city}),undefined);
  assert.equal(uploads,0);assert.equal(scene.bytes,0);
  const live=scene.draw(device,city);
  assert.equal(live,scene.draw(device,city));
  assert.equal(uploads,1);
  assert.equal(scene.bytes,live.bytes);
  scene.set(city,[]);assert.equal(disposals,1);
  assert.equal(scene.draw(device,city),undefined);
  scene.set(city,[wall]);scene.draw(device,city);
  scene.clear();scene.clear();
  assert.equal(uploads,2);assert.equal(disposals,2);
  assert.equal(scene.bytes,0);
});

test('tile buffers clip actual edges without closing the cut or restarting windows',()=>{
  const block={...wall,rings:[square]};
  const mesh=wallMesh([{...block,clip:[5,-5,15,20]}]);
  const v=new Float32Array(mesh.vertices);
  assert.equal(mesh.indices.length,2*6);
  assert.deepEqual([v[0],v[1],v[8],v[9]],[5,0,15,0]);
  assert.deepEqual([v[5],v[13]],[5,15]);
  assert.deepEqual([v[32],v[33],v[40],v[41]],[15,14,5,14]);
  assert.equal(wallMesh([{...block,clip:[-10,-10,0,20]}]),undefined);
  assert.equal(wallMesh([{...block,clip:[8,2,12,10]}]),undefined);
  const diagonal=wallMesh([{...block,rings:[[[0,0],[20,20],[0,20]]],clip:[5,8,15,18]}]);
  const d=new Float32Array(diagonal.vertices);
  assert.equal(diagonal.indices.length,6);
  assert.deepEqual([d[0],d[1],d[8],d[9]],[8,8,15,15]);
});
