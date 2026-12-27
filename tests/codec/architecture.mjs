// Offline experiment for trusted catalog inputs. Never emit release assets.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {cpSync,mkdtempSync,readFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {basename,join,resolve} from 'node:path';
import {crc32,gunzipSync} from 'node:zlib';

export function buildTrial(dir){
  const root=mkdtempSync(join(tmpdir(),'architecture-'));
  try{
    const src=join(root,'wasm');
    cpSync(join(dir,'wasm'),src,{recursive:true,filter:path=>basename(path)!=='target'&&!path.endsWith('.wasm')});
    execFileSync('git',['apply','--whitespace=error',resolve('tests/codec/architecture.patch')],{cwd:src});
    function build(part,name){
      const cwd=join(src,part),target=join(cwd,'target');
      execFileSync('cargo',['build','--offline','--locked','--release','--lib','--target','wasm32-unknown-unknown'],
        {cwd,env:{...process.env,CARGO_TARGET_DIR:target},stdio:'inherit'});
      return readFileSync(join(target,'wasm32-unknown-unknown/release/tiltshift_'+name+'.wasm'));
    }
    const original=readFileSync(join(dir,'dist/worker.js'),'utf8');
    const pattern='/^BL0[123]$/';
    assert.equal(original.split(pattern).length,2,'Unexpected worker format dispatch');
    const worker=Buffer.from(original.replace(pattern,'/^B(?:L0[123]|[RS]03|A0[345])$/'));
    return {encoder:build('encoder','pack'),decoder:build('models','models'),worker};
  }finally{
    rmSync(root,{recursive:true,force:true});
  }
}

export function trialPacker({encoder},regular,verify){
  const wasm=new WebAssembly.Instance(new WebAssembly.Module(encoder)).exports;
  return gzip=>{
    const original=regular(gzip,true),raw=gunzipSync(gzip);
    let best=original,mode=0;
    // Also verify all modes on files that must stay gzip.
    for(const candidate of [3012,4012,5012,3032,4032,5032,1006,1032,12,32]){
      const at=wasm.reserve(raw.length);
      new Uint8Array(wasm.memory.buffer,at,raw.length).set(raw);
      const size=wasm.pack_shapes(candidate,raw.length),start=wasm.result();
      assert.ok(size>4);
      const frame=Buffer.from(wasm.memory.buffer.slice(start,start+size));
      assert.equal(frame.readUInt32LE(size-4),(~crc32(raw))>>>0);
      verify(frame,raw);
      if(best&&size<best.length){best=frame;mode=candidate;}
    }
    return {packed:best,mode};
  };
}
