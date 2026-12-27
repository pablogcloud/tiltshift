import {Renderer} from '../../src/gl/renderer.ts';
import {prepareTrees} from '../../src/gl/species.ts';
import {Camera,toGeo} from '../../src/camera.ts';

// The audit uses one copy of the project's renderer and two GL contexts.
// Lock the shot to the original mesh, so a translation or scale error is visible.
function shot(city,mesh,size){
  const xyz=new Float32Array(mesh.vertices);
  if(!xyz.length||mesh.compact)throw Error('Invalid model vertex layout');
  const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
  for(let i=0;i<xyz.length;i+=8)for(let k=0;k<3;k++){
    lo[k]=Math.min(lo[k],xyz[i+k]);
    hi[k]=Math.max(hi[k],xyz[i+k]);
  }
  const [x,y,z]=lo.map((v,i)=>(v+hi[i])*.5);
  let radius=1;
  for(let i=0;i<xyz.length;i+=8){
    radius=Math.max(radius,(xyz[i]-x)**2+(xyz[i+1]-y)**2+(xyz[i+2]-z)**2);
  }
  const d=Math.min(56000,Math.max(2,3.66*Math.sqrt(radius)));
  const target=[...toGeo(city,[x,y]),z];
  const eye=[...toGeo(city,[x+d*.48,y-d*.67]),z+d*.57];
  const input={target,eye,fieldOfView:35,datum:'city',visibility:Math.min(30000,Math.max(1500,d*8))};
  return Camera.fromShot(city,input,size,size);
}

function draw(engine,camera,batches,night,size){
  const gl=engine.gl;
  let stats;
  for(let t=0;t<16;t++){
    stats=engine.render({camera,batches,night,time:0,ambientTime:0,aperture:0,focus:1});
    if(!engine.refining)break;
    gl.finish();
  }
  const rgba=new Uint8Array(4*size*size);
  gl.readPixels(0,0,size,size,gl.RGBA,gl.UNSIGNED_BYTE,rgba);
  const error=gl.getError();
  if(error||gl.isContextLost())throw Error('GL readback '+error);
  return {stats,rgba};
}

function differentPixels(a,b){
  const p=new Uint32Array(a.buffer),q=new Uint32Array(b.buffer);
  let count=0;
  for(let i=0;i<p.length;i++)if(p[i]!==q[i])count++;
  return count;
}

async function sha(data){
  const digest=await crypto.subtle.digest('SHA-256',data);
  return Array.from(new Uint8Array(digest),v=>v.toString(16).padStart(2,'0')).join('');
}

export function makeJudge(size){
  const engines=Array.from({length:2},()=>{
    const canvas=document.createElement('canvas');
    canvas.width=canvas.height=size;
    const engine=new Renderer(canvas,'auto',undefined,0);
    engine.specialize=false;
    engine.check();
    return engine;
  });
  return async(city,landmark,models)=>{
    const camera=shot(city,models[0],size);
    const batches=models.map((mesh,i)=>{
      prepareTrees(mesh.instances,city.id,landmark);
      const batch=engines[i].upload(mesh);
      batch.landmark=landmark;
      return batch;
    });
    const result=[];
    try{
      for(const night of [0,1]){
        const a=draw(engines[0],camera,[batches[0]],night,size);
        const b=draw(engines[1],camera,[batches[1]],night,size);
        const empty=draw(engines[0],camera,[],night,size);
        const changed=differentPixels(a.rgba,b.rgba);
        const foreground=differentPixels(a.rgba,empty.rgba);
        const [before,after]=await Promise.all([sha(a.rgba),sha(b.rgba)]);
        if(changed||before!==after||!foreground||!a.stats.triangles||a.stats.triangles!==b.stats.triangles){
          throw Error(city.id+'/'+landmark+' night='+night+' changed='+changed+' foreground='+foreground);
        }
        result.push({night,before,after,foreground,triangles:a.stats.triangles});
      }
    }finally{
      for(const b of batches)b.destroy();
    }
    return result;
  };
}
