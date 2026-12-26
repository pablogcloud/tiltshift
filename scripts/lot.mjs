/** Set a model's lot on the live map and look for the ways it can go wrong.
 * The map's data changes by the day, so findings are advice. Nothing from
 * OpenStreetMap is written into the model or beside it. */
import {VectorTile} from '@mapbox/vector-tile';
import {PbfReader} from 'pbf';
import {build} from 'esbuild';

export const OPENFREEMAP='https://tiles.openfreemap.org/planet';
const zoom=14,drivable=new Set(['service','minor','unclassified','living_street','residential','tertiary','secondary','primary','trunk']);

export async function library() {
  const result=await build({stdin:{contents:"export * from './src/access';export * from './src/lot';",resolveDir:'.',loader:'ts'},
    bundle:true,format:'esm',platform:'node',write:false});
  return import('data:text/javascript;base64,'+Buffer.from(result.outputFiles[0].contents).toString('base64'));
}

async function get(url,binary) {
  const response=await fetch(url,{signal:AbortSignal.timeout(15000)});
  if(!response.ok)throw Error(url+' returned HTTP '+response.status);
  return binary?new Uint8Array(await response.arrayBuffer()):response.json();
}

/** Streets and buildings around the lot, in metres from its origin. */
export async function surroundings({origin,scale}) {
  const template=(await get(OPENFREEMAP)).tiles[0],n=2**zoom,tiles=new Set();
  for(const dx of [-150,150])for(const dy of [-150,150]){
    const lng=origin[0]+dx/scale[0],lat=(origin[1]+dy/scale[1])*Math.PI/180;
    tiles.add([Math.floor((lng+180)/360*n),Math.floor((1-Math.asinh(Math.tan(lat))/Math.PI)/2*n)].join());
  }
  const streets=[],buildings=[],metres=p=>[(p[0]-origin[0])*scale[0],(p[1]-origin[1])*scale[1]];
  for(const key of tiles){
    const [x,y]=key.split(',').map(Number);
    const {layers}=new VectorTile(new PbfReader(await get(template.replace('{z}',zoom).replace('{x}',x).replace('{y}',y),true)));
    const each=(layer,use)=>{for(let i=0;i<(layer?.length??0);i++){
      const f=layer.feature(i),g=f.toGeoJSON(x,y,zoom).geometry;
      use(f,g.type.startsWith('Multi')?g.coordinates:[g.coordinates]);
    }};
    each(layers.transportation,(f,parts)=>{
      const {class:kind,brunnel}=f.properties;
      if(drivable.has(kind)&&!['tunnel','bridge'].includes(brunnel))for(const p of parts)streets.push({kind,line:p.map(metres)});
    });
    each(layers.building,(f,parts)=>{for(const p of parts)buildings.push({id:f.id,ring:p[0].map(metres)});});
  }
  return {streets,buildings};
}

/** Metres from a point to a wall or lot line. */
function apart(p,a,b) {
  const dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy||1)));
  return Math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy);
}

export function review({lotRegion,driveway,share,replaced,inside},lot,{streets,buildings}) {
  const region=lotRegion(lot),problems=[],notes=[];
  const geo=([x,y])=>[lot.origin[0]+x/lot.scale[0],lot.origin[1]+y/lot.scale[1]];
  const metres=p=>[(p[0]-lot.origin[0])*lot.scale[0],(p[1]-lot.origin[1])*lot.scale[1]];
  const hidden=new Set(),beside=new Map();
  for(const {id,ring} of buildings){
    const part=share(ring,lot.replace);
    if(part>=replaced)hidden.add(id);
    // How much of the model a building that stays would run through.
    else if(part)beside.set(id,Math.max(...lot.replace.map(f=>share(f,[ring]))));
  }
  for(const id of hidden)beside.delete(id);
  notes.push(hidden.size+' map building'+(hidden.size===1?'':'s')+' replaced by the model');
  const through=[...beside.values()].filter(v=>v>.05);
  if(through.length)problems.push(through.length+' map building'+(through.length===1?' stays':'s stay')+' and runs through up to '+
    Math.round(Math.max(...through)*100)+'% of the model. Check `at`, `angle` and `replace`');
  const stays=buildings.filter(b=>!hidden.has(b.id));
  const onLot=new Set(stays.filter(b=>!beside.has(b.id)&&share(b.ring,[lot.ground])>.1).map(b=>b.id));
  if(onLot.size)notes.push(onLot.size+' other map building'+(onLot.size===1?' stands':'s stand')+' on the lot, such as a shed. Extend `replace` over any that the model draws');
  const roads=new Set();
  for(const {kind,line} of streets)for(let i=1;i<line.length;i++){
    const [a,b]=[line[i-1],line[i]],steps=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])));
    for(let k=0;k<=steps;k++){
      const p=[a[0]+(b[0]-a[0])*k/steps,a[1]+(b[1]-a[1])*k/steps];
      if(inside(lot.ground,...p)||lot.ground.some((c,i)=>apart(p,c,lot.ground[(i+1)%lot.ground.length])<2.5))roads.add(kind);
    }
  }
  if(roads.size)problems.push('The lot reaches into the road ('+[...roads].join(', ')+'). Pull `ground` back to the lot line');
  if(region.access){
    const drive=driveway(region,region.access[0],streets.map(s=>s.line.map(geo)));
    if(!drive.properties.joined)problems.push('No street within 45 metres ahead of the driveway. Check `angle`, or leave `driveway` out');
    else {
      const ring=drive.geometry.coordinates[0].map(metres);
      // Points down the middle of the new pavement, up to the street's edge.
      const n=(ring.length-1)/2,middle=[];
      for(let i=lot.driveway.path.length-1;i<n;i++){const p=ring[i],q=ring[2*n-1-i];middle.push([(p[0]+q[0])/2,(p[1]+q[1])/2]);}
      const length=Math.hypot(middle.at(-1)[0]-middle[0][0],middle.at(-1)[1]-middle[0][1]);
      notes.push(length?'The driveway reaches the street '+length.toFixed(1)+' m past the lot':'The driveway already ends at the street');
      if(length>25)problems.push('The map adds '+Math.round(length)+' m of driveway. Extend the lot toward the street if it is wrong');
      if(stays.some(b=>middle.some(p=>inside(b.ring,...p))))problems.push('The driveway runs through a neighboring building');
    }
  }
  return {problems,notes};
}

export async function check(lot) {
  let around;
  try{around=await surroundings(lot);}
  catch(error){console.log('Live map check skipped · '+error.message);return;}
  const {problems,notes}=review(await library(),lot,around);
  for(const line of notes)console.log('Lot · '+line);
  for(const line of problems)console.log('Lot · Fix or explain: '+line+'.');
  return problems;
}

// Match the 960 × 640 review viewport. The default street-level view suits
// small houses, but it cuts the crown off towers and the ends off stadiums.
export function lotViews({ground,origin,scale,place},height=0) {
  const xs=ground.map(p=>p[0]),ys=ground.map(p=>p[1]);
  const mid=a=>(Math.min(...a)+Math.max(...a))/2;
  const x=mid(xs),y=mid(ys),center=[origin[0]+x/scale[0],origin[1]+y/scale[1]];
  const {bearing}=place;
  const radius=Math.max(...ground.map(([u,v])=>Math.hypot(u-x,v-y)));
  const metres=40075016.68558*Math.cos(origin[1]*Math.PI/180)/512;
  // Even at zero pitch, an off-centre tower projects beyond its own base.
  // Leave 270 px for the radius at roof level with a 1.5 × 640 px lens.
  const overhead=Math.log2(metres*270/Math.max(1,radius+height*270/960));
  // Elevation is sticky in MapLibre. Clear it before looking straight down.
  const main=place.zoom<19.2||overhead<19
    ? {center:place.center,zoom:place.zoom-.24,pitch:place.pitch,bearing,elevation:place.altitude}
    : {zoom:19,pitch:52,bearing,elevation:0};
  const top={zoom:Math.min(19.2,overhead),pitch:0,bearing,elevation:0};
  const wide={zoom:Math.min(17,main.zoom-1,top.zoom-1),pitch:55,bearing,elevation:0};
  return {center,main,top,wide};
}

/** The model in place on the live map, for a person to look at. */
export async function shots(page,service,lot,folder) {
  const {lotRegion}=await library(),origin='http://127.0.0.1:'+service.address().port;
  const catalog={version:1,cities:[lotRegion(lot,origin+'/tiles/')]};
  await page.route(origin+'/lot',route=>route.fulfill({contentType:'text/html',body:`<!doctype html>
    <script type=importmap>{"imports":{"maplibre-gl":"/maplibre-gl.mjs"}}</script>
    <link rel=stylesheet href=/maplibre-gl.css><style>html,body,#map{margin:0;height:100%}</style><div id=map></div>`}));
  await page.goto(origin+'/lot');
  await page.evaluate(async({catalog,origin})=>{
    const {createMap}=await import(origin+'/instant/instant.js');
    window.map=await createMap({container:'map',catalog,city:catalog.cities[0].id});
  },{catalog,origin});
  const manifest=await (await fetch(origin+'/tiles/'+lot.id+'/city.json')).json();
  const model=manifest.landmarks.find(m=>m.id===lot.place.id);
  const {center,main,top,wide}=lotViews(lot,model.height);
  for(const [name,theme,view] of [['lot-day','day',main],['lot-night','night',main],
    ['lot-top','day',top],['lot-wide','day',wide]]){
    await page.evaluate(async({theme,view,center})=>{
      map.tiltshift.setTheme(theme,{duration:0});map.jumpTo({center,...view});
      const end=performance.now()+12000;
      do await new Promise(done=>setTimeout(done,400));while(performance.now()<end&&!(map.areTilesLoaded()&&map.getGlobalState()['bk-streets']));
      map.triggerRepaint();await new Promise(done=>setTimeout(done,1600));
    },{theme,view,center});
    await page.screenshot({path:folder+'/'+name+'.png'});
  }
}
