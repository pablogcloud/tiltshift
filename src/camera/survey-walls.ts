import {Mesh,norm,pack} from '../mesh';
import type {Batch,Engine} from '../gl/scene';
import type {CityManifest,Point} from '../types';

export interface RetainedWall {
  id:number;
  rings:Point[][];
  base:number;
  height:number;
}

/** Draw only vertical surfaces. The source extrusion owns the footprint,
 * the roof and the silhouette. Never create a survey replacement field
 * from this mesh, or a retained tower could hide itself on the next frame. */
export function wallMesh(walls:readonly RetainedWall[]){
  const mesh=new Mesh();
  for(const {id,rings,base,height} of walls){
    const rise=height-base;
    if(!Number.isFinite(base)||!Number.isFinite(height)||base<0||rise<3||height>1200)continue;
    const floors=Math.min(255,Math.max(1,Math.round(rise/3.35))),step=rise/floors;
    const seed=Math.imul(id,16777619)>>>24;
    const material=pack(32+(seed%3===0?0:3),seed,floors);
    for(let r=0;r<rings.length;r++){
      const ring=rings[r];
      let area=0;
      for(let i=0,j=ring.length-1;i<ring.length;j=i++){
        area+=ring[j][0]*ring[i][1]-ring[i][0]*ring[j][1];
      }
      if(!Number.isFinite(area)||Math.abs(area)<.5)continue;
      const order=(area>0)!==(r>0)?1:-1;
      for(let i=0,j=ring.length-1;i<ring.length;j=i++){
        const [x,y]=ring[j],[u,v]=ring[i],w=Math.hypot(x-u,y-v);
        if(w<.03||w>4095)continue;
        const normal=norm((v-y)*order,(x-u)*order,0);
        const first=mesh.vertex(x,y,base,normal,material,0,0,w,step);
        mesh.vertex(u,v,base,normal,material,w,0,w,step);
        mesh.vertex(u,v,height,normal,material,w,rise,w,step);
        mesh.vertex(x,y,height,normal,material,0,rise,w,step);
        mesh.quad(first);
      }
    }
  }
  return mesh.vertexCount?mesh.finish():undefined;
}

/** One non-pickable batch outside the tile cache. Queue the upload until
 * the next render pass, when the current graphics device is available. */
export class SurveyWalls {
  private city?:CityManifest;
  private pending?:readonly RetainedWall[];
  private batch?:Batch;
  get bytes(){return this.batch?.bytes??0;}
  set(city:CityManifest,walls:readonly RetainedWall[]){
    this.clear();
    if(walls.length){this.city=city;this.pending=walls;}
  }
  clear(){
    this.batch?.destroy();
    this.pending=this.batch=this.city=undefined;
  }
  draw(engine:Pick<Engine,'upload'>,city:CityManifest){
    if(city!==this.city)return;
    if(this.pending){
      const mesh=wallMesh(this.pending);
      this.pending=undefined;
      if(mesh)this.batch=engine.upload(mesh);
    }
    return this.batch;
  }
}
