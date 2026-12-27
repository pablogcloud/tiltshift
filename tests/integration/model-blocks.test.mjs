import test from 'node:test';
import assert from 'node:assert/strict';
import {hash} from 'node:crypto';
import {mkdtemp,readFile,rm,mkdir,writeFile,readdir} from 'node:fs/promises';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {blockManifest} from '../../scripts/model-blocks.mjs';
import {packer} from '../../scripts/pack.mjs';
import {prepare} from '../../scripts/surveys.mjs';

async function fixture(t){
  const root=await mkdtemp(join(tmpdir(),'model-blocks-'));
  t.after(()=>rm(root,{recursive:true,force:true}));
  const folder=join(root,'example'),files={};
  await mkdir(join(folder,'landmarks'),{recursive:true});
  const original=JSON.parse(await readFile('tiles/new-york/city.json'));
  const samples=[];
  for(const m of original.landmarks){
    if(!m.overview||m.motion)continue;
    const data=await readFile('tiles/new-york/'+m.overview);
    if(data.length<6000)samples.push(data);
    if(samples.length===14)break;
  }
  const city={id:'example',store:{models:{format:3}},landmarks:[]};
  async function add(i,cell,data){
    const overview='landmarks/tower-'+i+'.bkm';
    files['example/'+overview]=[hash('sha256',data),data.length];
    await writeFile(join(folder,overview),data);
    return {overview,file:overview,position:[cell*640+i,10,0]};
  }
  for(let i=0;i<12;i++)city.landmarks.push(await add(i,i<6?0:1,samples[i]));
  while(city.landmarks.length<96)city.landmarks.push({file:city.landmarks[0].file});
  let serial=0;
  async function run(seed){
    const out=join(root,String(++serial)),cache=join(out,'cache'),stats={};
    await mkdir(join(out,'start'),{recursive:true});
    const result=await blockManifest(JSON.stringify(city),{files},out,{
      cache,seed:seed??'',tiles:root,report:(_,x)=>Object.assign(stats,x)
    });
    const manifest=JSON.parse(result),names=await readdir(join(out,'start'));
    for(const name of names){
      const data=await readFile(join(out,'start',name));
      assert.equal(name,hash('sha256',data)+'.bin');
    }
    return {stats,cache,out,manifest,names:names.sort()};
  }
  return {root,folder,city,files,samples,add,run};
}

test('code-only and reordered releases use exact original and packed bytes on a fresh runner',async t=>{
  const {run,city,folder,files}=await fixture(t);
  const cold=await run(),warm=await run(cold.cache);
  assert.deepEqual(warm.manifest,cold.manifest);
  assert.equal(cold.manifest.managedBlocks,true);
  assert.deepEqual(warm.stats,{encoded:0,partitions:0,built:0,reused:4});
  city.landmarks.reverse();
  const reordered=await run(warm.cache);
  assert.deepEqual(reordered.names,cold.names);
  assert.deepEqual(reordered.stats,warm.stats);
  const encode=await packer();
  for(const kind of ['modelBlocks','packedBlocks']){
    for(const [id,rows] of reordered.manifest[kind]){
      const data=await readFile(join(reordered.out,'start',id+'.bin'));
      let at=0;
      for(const [i,size] of rows){
        const original=await readFile(join(folder,city.landmarks[i].overview));
        const expected=kind==='modelBlocks'?original:encode(original,true)??original;
        assert.deepEqual(data.subarray(at,at+size),expected);
        at+=size;
      }
      assert.equal(at,data.length);
    }
  }
  files[Object.keys(files)[0]][0]='wrong';
  await assert.rejects(run(warm.cache),/Stale overview/);
});

test('editing, inserting, moving and deleting stay local and match clean builds',async t=>{
  const {run,city,add,samples}=await fixture(t);
  let prior=await run();
  async function check(encoded,built){
    const updated=await run(prior.cache);
    assert.deepEqual(updated.stats,{encoded,partitions:built,built,reused:4-built});
    const fresh=await run();
    assert.deepEqual(updated.manifest,fresh.manifest);
    assert.deepEqual(updated.names,fresh.names);
    prior=updated;
  }
  city.landmarks[0]=await add(0,0,samples[12]);
  await check(1,2);
  city.landmarks.unshift(await add(12,0,samples[13]));
  await check(1,2);
  city.landmarks[0].position[0]+=640;
  await check(0,4);
  city.landmarks.shift();
  await check(0,2);
  city.landmarks.pop();
  const sparse=await run(prior.cache);
  assert.deepEqual(sparse.manifest,city);
  assert.deepEqual(sparse.names,[]);
});

test('a damaged seed cannot replace a model or inject a bundle',async t=>{
  const {run}=await fixture(t),cold=await run();
  const path=join(cold.cache,'model-blocks-example.mb');
  const seed=JSON.parse(await readFile(path));
  seed.packed[Object.keys(seed.packed)[0]]='AQID';
  seed.bundles[Object.keys(seed.bundles)[0]]='AQID';
  seed.layouts[Object.keys(seed.layouts)[0]]=[['unknown']];
  await writeFile(path,JSON.stringify(seed));
  const repaired=await run(cold.cache);
  assert.deepEqual(repaired.manifest,cold.manifest);
  assert.deepEqual(repaired.stats,{encoded:1,partitions:1,built:1,reused:3});
  for(const data of ['{',JSON.stringify({...seed,version:'obsolete'})]){
    await writeFile(path,data);
    const fresh=await run(cold.cache);
    assert.deepEqual(fresh.manifest,cold.manifest);
    assert.deepEqual(fresh.stats,cold.stats);
  }
});

test('a separately published survey uses its own packed copies and immutable folder',async t=>{
  const {city,folder,root}=await fixture(t);
  delete city.store;
  await writeFile(join(folder,'city.json'),JSON.stringify(city));
  await writeFile(join(folder,'source.json'),JSON.stringify({counts:{tiles:0,tile_bytes:0,landmarks:96}}));
  const pack=async(names,read,write)=>{
    for(const name of names)await write(name,await read(name));
    return {odd:[]};
  };
  const options={pack,blockCache:join(root,'survey-cache')};
  const a=await prepare('example',folder,options),b=await prepare('example',folder,options);
  assert.deepEqual(a,b);
  assert.equal(a.files.at(-1)[0],'example/city.json');
  const manifest=JSON.parse(a.files.at(-1)[1]),assets=new Map(a.files);
  assert.equal(manifest.siteBlocks,undefined);
  assert.equal(manifest.managedBlocks,true);
  for(const [digest] of [...manifest.modelBlocks,...manifest.packedBlocks])
    assert.equal(hash('sha256',assets.get('example/blocks/'+digest+'.bin')),digest);
});
