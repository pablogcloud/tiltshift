import test from 'node:test';
import assert from 'node:assert/strict';
import {PbfReader,PbfWriter} from 'pbf';
import {VectorTile} from '@mapbox/vector-tile';
import {source} from '../modules.mjs';

const {plots,split,plotID}=await source('src/plots.ts');
const x=8192,y=8192,extent=4096;
const at=(u,v)=>[(x+u/extent)/2**14*360-180,Math.atan(Math.sinh(Math.PI*(1-2*(y+v/extent)/2**14)))*180/Math.PI];
const place={id:'plaza',center:at(500,500)};
const survey={id:'city',surveyContext:true,places:[place],origin:place.center,scale:[111319,110574]};
const box=(x,y,s=36)=>[[x-s,y-s],[x+s,y-s],[x+s,y+s],[x-s,y+s]];
const tower=box(500,500),court=box(500,500,10).reverse(),neighbor=box(1300,1100);
function fixture(rings,kind='building',id=3002117670){
  const out=[],zig=n=>n<0?-n*2-1:n*2;
  let u=0,v=0;
  for(const ring of rings){
    for(const [i,[x,y]]of ring.entries()){
      if(i===0)out.push(9);
      if(i===1)out.push((ring.length-1)*8+2);
      out.push(zig(x-u),zig(y-v));u=x;v=y;
    }
    out.push(15);
  }
  const p=new PbfWriter();
  p.writeMessage(3,(_,l)=>{
    l.writeVarintField(15,2);l.writeStringField(1,kind);
    l.writeMessage(2,(_,f)=>{
      f.writeVarintField(1,id);f.writePackedVarint(2,[0,0]);
      f.writeVarintField(3,3);f.writePackedVarint(4,out);
    });
    l.writeStringField(3,'render_height');l.writeMessage(4,(_,v)=>v.writeVarintField(4,143));
    l.writeVarintField(5,extent);
  });
  return p.finish().slice().buffer;
}
function read(tile){
  const l=new VectorTile(new PbfReader(new Uint8Array(tile))).layers.building;
  return Array.from({length:l.length},(_,i)=>{
    const f=l.feature(i);
    return {id:f.id,height:f.properties.render_height,rings:f.loadGeometry().map(r=>r.slice(0,-1).map(p=>[p.x,p.y]))};
  });
}
test('a surveyed landmark and an unrelated tower of the same height can be filtered independently',()=>{
  const raw=fixture([tower,court,neighbor]);
  const bytes=split(raw,x,y,[survey]),parts=read(bytes);
  assert.equal(parts.length,2);
  assert.equal(new Set(parts.map(p=>p.id)).size,2);
  assert.deepEqual(parts.find(p=>p.rings.length===2).rings,[tower,court]);
  assert.deepEqual(parts.find(p=>p.rings.length===1).rings,[neighbor]);
  assert.equal(parts.find(p=>p.rings.length===1).id,3002117670);
  assert.ok(parts.every(p=>p.height===143&&Number.isSafeInteger(p.id)&&p.id!==plotID(survey)));
  assert.deepEqual(split(raw,x,y,[survey]),bytes);
});
test('a second nearby footprint also receives its own stable identity',()=>{
  const raw=fixture([tower,box(600,500),neighbor]);
  const pieces=read(split(raw,x,y,[survey]));
  assert.equal(pieces.length,3);
  assert.equal(new Set(pieces.map(p=>p.id)).size,3);
  const next={...survey,places:[{...place,center:at(extent+500,500)}]};
  const second=read(split(raw,x+1,y,[next]));
  assert.equal(second.length,3);
  assert.equal(new Set([...second,...pieces].map(p=>p.id)).size,5);
});
test('ordinary cities, distant polygons, single buildings, water and explicit lot masks keep their semantics',()=>{
  const same=fixture([tower,neighbor]);
  assert.deepEqual(split(same,x,y,[]),same);
  assert.deepEqual(split(same,x,y,[{...survey,surveyContext:false}]),same);
  for(const raw of [fixture([neighbor,box(2100,2000)]),fixture([tower,court]),fixture([tower,neighbor],'water')]){
    assert.deepEqual(split(raw,x,y,[survey]),raw);
  }
  const lot={...survey,id:'lot',surveyContext:false,replace:[tower.map(p=>at(...p))]};
  assert.deepEqual(read(split(same,x,y,[survey,lot])).map(p=>p.id).sort(),[3002117670,plotID(lot)].sort());
});
test('only detailed vector tiles around explicit survey landmarks enter the splitter',()=>{
  const provider=plots(()=>[survey]);
  try{
    const url=(x,y,z=14)=>'https://example.org/'+z+'/'+x+'/'+y+'.pbf';
    assert.notEqual(provider.route(url(x,y),'Tile').url,url(x,y));
    for(const s of [url(x+1,y),url(x,y,13)])assert.equal(provider.route(s,'Tile').url,s);
    assert.equal(provider.route(url(x,y),'Source'),undefined);
    const ordinary=plots(()=>[{...survey,surveyContext:false}]);
    try{assert.equal(ordinary.route(url(x,y),'Tile').url,url(x,y));}finally{ordinary.remove();}
  }finally{provider.remove();}
});

test('tile-edge footprints keep their own identities without borrowing masks from another survey',()=>{
  const edge={...survey,places:[{...place,center:at(8,500)}]};
  const raw=fixture([box(2,500,26),neighbor]),west=fixture([box(extent+2,500,26),neighbor]);
  const local=read(split(raw,x,y,[edge]));
  const adjacent=read(split(west,x-1,y,[edge]));
  assert.equal(local.length,2);
  assert.equal(adjacent.length,2);
  const ids=new Set([...local,...adjacent].map(p=>p.id));
  assert.equal(ids.size,3);
  const remote={...edge,places:[{...place,center:at(9*extent,500)}]};
  assert.deepEqual(split(raw,x,y,[remote]),raw);
  const mask=tower.map(p=>at(...p));
  const protectedSite={...survey,replace:[mask]};
  const grouped=read(split(fixture([tower,neighbor]),x,y,[protectedSite]));
  assert.ok(grouped.some(p=>p.id===plotID(protectedSite)));
  assert.ok(grouped.some(p=>p.id===3002117670));
  assert.deepEqual(split(fixture([tower,neighbor]),x,y,[protectedSite]),split(fixture([tower,neighbor]),x,y,[protectedSite,remote]));
});

test('the tile transform observes a change of catalog and respects the caller’s URL and headers',async()=>{
  const url='https://example.org/14/'+x+'/'+y+'.pbf';
  const headers={test:'ok'};
  let cities=[survey];
  const adapter=plots(()=>cities,async url=>({url:url+'?v=2',headers}));
  try{
    const transformed=await adapter.route(url,'Tile');
    assert.match(transformed.url,/^tiltshift-plots-\d+:\/\//);
    assert.ok(transformed.url.includes(url+'?v=2'));
    assert.deepEqual(transformed.headers,headers);
    cities=[{...survey,places:[]}];
    assert.deepEqual(await adapter.route(url,'Tile'),{url:url+'?v=2',headers});
    assert.deepEqual(await adapter.route(url,'Source'),{url:url+'?v=2',headers});
  }finally{adapter.remove();}
});

const podium=[[470,460],[530,460],[530,860],[470,860]];
const station={...survey,replace:[box(500,500,46).map(p=>at(...p))]};
const extentOf=ring=>[Math.min(...ring.map(p=>p[1])),Math.max(...ring.map(p=>p[1]))];

test('a station can replace the end of a longer podium and leave the far end in the world',()=>{
  for(const reverse of [false,true]){
    const city={...station,replace:station.replace.map(r=>reverse?[...r].reverse():r)};
    for(const bottom of [860,660]){
      const outline=podium.map(([u,v])=>[u,Math.min(v,bottom)]);
      const raw=fixture([outline,neighbor]);
      const result=split(raw,x,y,[city]),parts=read(result);
      const removed=parts.find(p=>p.id===plotID(city));
      const retained=parts.find(p=>p.id>=2**51);
      assert.equal(parts.length,3);
      assert.deepEqual(extentOf(removed.rings[0]),[460,546]);
      assert.deepEqual(extentOf(retained.rings[0]),[546,bottom]);
      assert.deepEqual(parts.find(p=>p.id===3002117670).rings,[neighbor]);
      assert.ok(parts.every(p=>p.height===143));
      assert.deepEqual(split(raw,x,y,[city]),result);
    }
  }
});

test('oblique cuts use the same integer vertices for the station and the remainder',()=>{
  const tilted=[[460,448],[548,456],[540,548],[452,540]];
  const city={...survey,replace:[tilted.map(p=>at(...p))]};
  const parts=read(split(fixture([podium]),x,y,[city]));
  assert.equal(parts.length,2);
  const [left,right]=parts.map(p=>p.rings[0]);
  const seam=left.filter(([x,y])=>right.some(q=>x===q[0]&&y===q[1]));
  assert.deepEqual(seam.sort(),[[470,542],[530,547]]);
  assert.equal(left.length+right.length,podium.length+4);
});

test('a side overlap, a hole or a disconnected section cannot claim the end of a roof',()=>{
  const cavity=box(500,500,14).reverse();
  const notch=[[470,460],[490,460],[490,625],[510,625],[510,460],[530,460],[530,950],[470,950]];
  const side={...station,replace:[box(540,500,35).map(p=>at(...p))]};
  for(const [site,rings]of [[station,[podium,cavity]],[station,[notch]],[side,[podium]],
    [{...station,surveyContext:false},[podium]],[survey,[podium]]]){
    const raw=fixture(rings);
    assert.deepEqual(split(raw,x,y,[site]),raw);
  }
});

test('a tangent or nearly collapsed vertex stays in the original outline',()=>{
  const withJoin=[[470,460],[530,460],[530,546],[530,860],[470,860]];
  for(const delta of [-1,0,1]){
    const mask=box(500,500+delta,46).map(p=>at(...p));
    const city={...survey,replace:[mask]};
    const raw=fixture([withJoin]);
    assert.deepEqual(split(raw,x,y,[city]),raw);
  }
});
