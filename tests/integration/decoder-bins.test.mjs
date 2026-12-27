import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {gunzipSync} from 'node:zlib';
import {decoderGzip} from '../../scripts/decoder-gzip.mjs';

test('the standalone and instant SDKs ship the same gzip decoders',async()=>{
  for(const name of ['mesh','models']){
    const [module,standalone,instant]=await Promise.all([
      readFile('wasm/'+name+'.wasm'),
      readFile('dist/'+name+'.bin'),
      readFile('dist/instant/'+name+'.bin'),
    ]);
    assert.ok(standalone.equals(instant),name);
    assert.ok(standalone.equals(await decoderGzip(module)),name);
    assert.ok(gunzipSync(standalone).equals(module),name);
    assert.ok(standalone.length<module.length,name);
  }
});

test('new deflate blocks keep every byte, including optional or absent Wasm sections',async()=>{
  const header=Buffer.from([0,97,115,109,1,0,0,0]);
  // A custom section with a two-byte size and a byte that looks like the data section ID.
  const extra=Buffer.concat([Buffer.from([0,128,1,0]),Buffer.alloc(127,11)]);
  const emptyData=Buffer.from([11,1,0]);
  for(const sections of [[],[extra],[emptyData],[extra,emptyData,extra]]){
    const bytes=Buffer.concat([header,...sections]);
    assert.ok(WebAssembly.validate(bytes));
    assert.ok(gunzipSync(await decoderGzip(bytes)).equals(bytes));
  }
});
