import {availableParallelism} from 'node:os';
import {Worker} from 'node:worker_threads';

/**
 * Distributes `items` round-robin across worker threads running `script` and resolves with each worker's result.
 */
export function runPool(script,items,shared={},maxWorkers=Math.min(6,availableParallelism())) {
  const count=Math.max(1,Math.min(maxWorkers,items.length));
  const chunks=Array.from({length:count},()=>[]);
  items.forEach((item,i)=>chunks[i%count].push(item));
  return Promise.all(chunks.map(chunk=>new Promise((resolve,reject)=>{
    const worker=new Worker(script,{workerData:{...shared,items:chunk}});
    let settled=false;
    worker.on('message',msg=>{
      settled=true;
      worker.terminate().then(()=>resolve(msg),()=>resolve(msg));
    });
    worker.on('error',err=>{
      if(settled)return;
      settled=true;
      reject(err);
    });
    worker.on('exit',code=>{
      if(settled)return;
      settled=true;
      reject(new Error(`Worker exited with code ${code} before returning a result`));
    });
  })));
}
