import test from 'node:test';
import assert from 'node:assert/strict';
import {hash} from 'node:crypto';
import {mkdtemp,readFile,rm,mkdir} from 'node:fs/promises';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {blockManifest} from '../../scripts/model-blocks.mjs';
import {packer} from '../../scripts/pack.mjs';

test('New York site editions preserve every overview byte and only use pinned files',async t=>{
  const out=await mkdtemp(join(tmpdir(),'model-blocks-'));
  t.after(()=>rm(out,{recursive:true,force:true}));
  await mkdir(join(out,'start'));
  const original=await readFile('tiles/new-york/city.json');
  assert.equal(await blockManifest(original,{},out),original);
  const city=JSON.parse(original);
  city.store={models:{format:3}};
  const files={},models=new Map();
  for(const m of city.landmarks)if(m.overview){
    const name=city.id+'/'+m.overview,data=await readFile('tiles/'+name);
    files[name]=[hash('sha256',data)];
    models.set(m.overview,data);
  }
  const raw=JSON.stringify(city);
  await assert.rejects(blockManifest(raw,{files:{}},out),/Stale overview/);
  const {siteBlocks,modelBlocks,packedBlocks,...rest}=JSON.parse(await blockManifest(raw,{files},out));
  assert.deepEqual(rest,city);
  assert.equal(siteBlocks,true);
  const encode=await packer();
  for(const groups of [modelBlocks,packedBlocks]){
    assert.ok(groups.length);
    const seen=new Set();
    for(const [digest,items] of groups){
      const data=await readFile(join(out,'start',digest+'.bin'));
      assert.equal(hash('sha256',data),digest);
      assert.ok(data.length<=65536);
      let at=0;
      for(const [i,size] of items){
        assert.ok(!seen.has(i));seen.add(i);
        const input=models.get(city.landmarks[i].overview);
        const expected=groups===modelBlocks?input:encode(input,true)??input;
        assert.deepEqual(data.subarray(at,at+size),expected);
        at+=size;
      }
      assert.equal(at,data.length);
    }
  }
});
