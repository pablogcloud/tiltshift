// Swap the map's daylight for a warm key, a cool fill and a rim light, and
// leave everything that is not the building transparent.
export function studio({x,y,near,far,scene}){
  const swap=(source,pairs)=>{
    for(const [a,b] of pairs){
      if(!source.includes(a))throw Error('The renderer changed. Update the studio light: '+a);
      source=source.replace(a,b);
    }
    return source;
  };
  const proto=WebGL2RenderingContext.prototype,load=proto.shaderSource,clear=proto.clearColor;
  if(!scene)proto.clearColor=function(){clear.call(this,0,0,0,0)};
  proto.shaderSource=function(shader,source){
    if(source.includes('vec3 day=base*'))source=swap(source,[
      ['vec3 day=base*(sky+direct*lit*(1.-shadow))*ao;',`
        vec3 flank=normalize(vec3(-sun.y,sun.x,.12));
        float fill=saturate(dot(n,flank)*.5+.5);
        float rise=smoothstep(-20.,260.,P.z);
        vec3 key=vec3(1.02,.84,.60)*lit*(1.-shadow);
        vec3 soft=mix(vec3(.33,.37,.50),vec3(.58,.63,.75),fill*.55+.45*saturate(n.z*.5+.5));
        vec3 day=pow(base,vec3(1.22))*(soft+key)*ao*(.90+.14*rise);`],
      ['day+=mix(vec3(.766,.908,1.),vec3(1.,.71,.443),lowSun)*spec*glaze;',`
        vec3 mirrorRay=reflect(-v,n);
        float glow=smoothstep(-.35,.75,mirrorRay.z);
        float strip=smoothstep(.55,1.,dot(normalize(mirrorRay.xy+1e-5),normalize(sun.xy)));
        day+=glaze*(vec3(.30,.42,.56)*glow+vec3(1.,.72,.42)*strip*.75+vec3(1.,.8,.55)*spec*.5);
        day+=vec3(1.,.83,.62)*pow(1.-abs(dot(v,n)),4.)*.20;
        day=mix(day,.72+.27*(1.-exp(-(day-.72)/.27)),step(.72,day));`],
      ['c+=emissive*smoothstep(.23,.964,night);',`
        c*=1.-.40*night;
        c+=night*(vec3(.34,.40,.78)*lit*base*.55+vec3(.42,.36,.80)*pow(1.-abs(dot(v,n)),5.)*.16);
        c+=emissive*1.06*smoothstep(.23,.964,night);`],
      ...scene?[]:[['float alpha=receiver&&reflectance>=0.?0.:1.;',
       'float alpha=1.;if(k==0){c=vec3(0.);alpha=shadow*mix(.34,.5,night)*(1.-smoothstep('+near.toFixed(1)+','+far.toFixed(1)+',distance(P.xy,vec2('+x.toFixed(2)+','+y.toFixed(2)+'))));}'],
      // Cutouts finish at the lit surface, before the map applies distance fog.
      ['vec4 surface=surfaceColor(v);','vec4 surface=surfaceColor(v); color=surface; return;']]
    ]);
    else if(scene);
    else if(source.includes('uniform vec3 center')&&source.includes('horizon'))
      source=source.replace(/color\s*=\s*vec4\([^;]*;/,'color=vec4(0.);');
    else if(source.includes('uniform bool keepSurface'))source=swap(source,[
      // Keep the contact shadow for the opacity. A soft edge is not water.
      ['vec3 shadeSurface(','float ao=0.;\nvec3 shadeSurface('],['float ao=min(','ao=min('],
      ['bool water=abs(','bool water=false&&abs('],
      ['color=vec4(refine(raw,z),keepSurface?texelColor.a:1.);',
       'float a=texelColor.a;color=vec4(raw,max(a,(1.-a)*ao*1.1));']
    ]);
    return load.call(this,shader,source);
  };
  const get=HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext=function(kind,options){
    return get.call(this,kind,kind==='webgl2'?{...options,alpha:true,preserveDrawingBuffer:true}:options);
  };
}
