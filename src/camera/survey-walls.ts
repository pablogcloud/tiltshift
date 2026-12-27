import {Mesh,norm,pack} from '../mesh';
import type {Batch,Engine} from '../gl/scene';
import type {CityManifest,Point} from '../types';

export interface RetainedWall {
  id:number;
  rings:Point[][];
  /** Visible vector tile bounds in the same local metres as rings. */
  clip?:[number,number,number,number];
  base:number;
  height:number;
}

/** Draw only vertical surfaces. The source extrusion owns the footprint,
 * the roof and the silhouette. Never create a survey replacement field
 * from this mesh, or a retained tower could hide itself on the next frame. */
export function wallMesh(walls:readonly RetainedWall[]){
  const mesh=new Mesh();
  for(const {id,rings,base,height,clip} of walls){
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
        // Intersect individual edges, not closed polygons. A polygon
        // clip would fabricate a new wall through the middle of a tower.
        let from=0,to=1;
        const dx=u-x,dy=v-y;
        if(clip){
          const [west,south,east,north]=clip;
          if(dx){
            const a=(west-x)/dx,b=(east-x)/dx;
            from=Math.max(from,Math.min(a,b));to=Math.min(to,Math.max(a,b));
          }else if(x<=west||x>=east)continue;
          if(dy){
            const a=(south-y)/dy,b=(north-y)/dy;
            from=Math.max(from,Math.min(a,b));to=Math.min(to,Math.max(a,b));
          }else if(y<=south||y>=north)continue;
          if(!((to-from)*w>=.03))continue;
        }
        const normal=norm(dy*order,-dx*order,0);
        const x0=x+dx*from,y0=y+dy*from,x1=x+dx*to,y1=y+dy*to;
        const first=mesh.vertex(x0,y0,base,normal,material,w*from,0,w,step);
        mesh.vertex(x1,y1,base,normal,material,w*to,0,w,step);
        mesh.vertex(x1,y1,height,normal,material,w*to,rise,w,step);
        mesh.vertex(x0,y0,height,normal,material,w*from,rise,w,step);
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
