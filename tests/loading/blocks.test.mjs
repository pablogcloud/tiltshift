import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {source,json} from '../modules.mjs';
import {blocks} from './model-blocks.mjs';

const {indexBlocks,verifyBlock}=await source('src/tiles/blocks.ts');
const dir='tiles/new-york/',city=json(dir+'city.json');
const {groups,files}=blocks(city,dir);
const index=indexBlocks({...city,modelBlocks:groups});

test('overview blocks restore each exact source asset, once, under the byte cap',async()=>{
  assert.ok(index.size>0);
  const seen=new Set();
  for(const block of new Set(index.values())){
    const data=files.get('blocks/'+block.hash+'.bin');
    await verifyBlock(block,data);
    assert.ok(data.length<=65536);
    let at=0;
    for(const [i,key] of block.keys.entries()){
      assert.ok(!seen.has(key));seen.add(key);
      const end=at+block.sizes[i];
      assert.deepEqual(data.subarray(at,end),readFileSync(dir+key.slice(2)));
      at=end;
    }
    assert.equal(at,data.length);
  }
});
test('missing index leaves individual loading intact, damaged blocks fail before caching',async()=>{
  assert.equal(indexBlocks(city).size,0);
  const block=index.values().next().value;
  await assert.rejects(verifyBlock(block,new Uint8Array(block.bytes)),/digest/);
  await assert.rejects(verifyBlock(block,new Uint8Array(1)),/length/);
});
