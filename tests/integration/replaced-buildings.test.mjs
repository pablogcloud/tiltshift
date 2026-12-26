import test from 'node:test';
import assert from 'node:assert/strict';
import {PbfReader,PbfWriter} from 'pbf';
import {VectorTile} from '@mapbox/vector-tile';
import {source} from '../modules.mjs';

const {memo,split,plotID,poolID}=await source('src/plots.ts');
const {pooledReplacements,bindWorld}=await source('src/world.ts');
const {share}=await source('src/access.ts');
const {inside,lotRegion}=await source('src/lot.ts');

test('a tile is split once for the same bytes and lots',()=>{
  let runs=0;
  const run=memo(tile=>{runs++;return new Uint8Array(tile).map(b=>b+1).buffer;},2);
  const tile=(...b)=>Uint8Array.from(b).buffer,lot={id:'a'},other={id:'a'};
  const first=run(tile(1,2),5,6,[lot]);
  // The host transfers what it gets, which empties the buffer.
  structuredClone(first,{transfer:[first]});
  assert.deepEqual([...new Uint8Array(run(tile(1,2),5,6,[lot]))],[2,3]);
  assert.equal(runs,1);
  run(tile(1,3),5,6,[lot]);assert.equal(runs,2,'new bytes');
  run(tile(1,3),5,6,[other]);assert.equal(runs,3,'a changed lot');
  run(tile(1,3),5,6,[]);assert.equal(runs,4,'no lot');
  run(tile(1,3),5,7,[]);assert.equal(runs,5,'another tile');
  run(tile(1,2),5,6,[lot]);assert.equal(runs,6,'the oldest result is gone');
});

test('a failed split is tried again',()=>{
  let runs=0;
  const run=memo(()=>{if(!runs++)throw Error('damaged');return new ArrayBuffer(1);});
  assert.throws(()=>run(new ArrayBuffer(2),0,0,[]),/damaged/);
  assert.equal(run(new ArrayBuffer(2),0,0,[]).byteLength,1);
});

test('leaving out distant footprints does not change the share',()=>{
  let seed=7;
  const random=()=>(seed=seed*16807%2147483647)/2147483647;
  const ring=(spread,size)=>{
    const x=(random()-.5)*spread,y=(random()-.5)*spread,n=3+Math.floor(random()*9);
    return Array.from({length:n},(_,i)=>{const r=size*(.4+random()*.6),a=i/n*2*Math.PI;return [x+r*Math.cos(a),y+r*Math.sin(a)];});
  };
  const all=(outline,footprints)=>{
    const xs=outline.map(p=>p[0]),ys=outline.map(p=>p[1]),w=Math.min(...xs),s=Math.min(...ys);
    const dx=(Math.max(...xs)-w)/24,dy=(Math.max(...ys)-s)/24;
    let n=0,under=0;
    for(let j=0;j<24;j++)for(let i=0;i<24;i++){
      const x=w+(i+.5)*dx,y=s+(j+.5)*dy;
      if(!inside(outline,x,y))continue;
      n++;if(footprints.some(f=>inside(f,x,y)))under++;
    }
    return n?under/n:0;
  };
  const footprints=Array.from({length:20},()=>ring(200,25));
  let covered=0;
  for(let i=0;i<400;i++){
    const outline=ring(400,30),part=share(outline,footprints);
    assert.equal(part,all(outline,footprints));
    if(part)covered++;
  }
  assert.ok(covered>50&&covered<350,covered+' of 400 are covered');
});

test('replacement keeps the original 200 m vertex margin',()=>{
  const square=r=>[[-r,-r],[r,-r],[r,r],[-r,r]];
  assert.equal(share(square(10),[square(400)]),0);
  assert.equal(share(square(10),[square(210)]),0);
  assert.equal(share(square(10),[square(209)]),1);
  assert.equal(share(square(10),[square(400),square(1)]),1);
});

// Helpers for pooled lot-replacement tests in both plots.ts (MVT split) and world.ts.
const detail=2**14,anchor=[-100.335,25.651],scale=[100290,111200];
const merc=([lng,lat])=>[(lng+180)/360*detail,(.5-Math.log(Math.tan(Math.PI/4+lat*Math.PI/360))/(2*Math.PI))*detail];
const [tileX,tileY]=merc(anchor).map(Math.floor);
const geo=([e,n])=>[anchor[0]+e/scale[0],anchor[1]+n/scale[1]];
const geoBox=(l,b,r,t)=>[[l,b],[r,b],[r,t],[l,t]].map(geo);
const tileBox=(l,b,r,t)=>[[l,t],[r,t],[r,b],[l,b]].map(p=>{
  const q=merc(geo(p));
  return [Math.round((q[0]-tileX)*4096),Math.round((q[1]-tileY)*4096)];
});
const makeLot=(id,dx,dy,replace)=>lotRegion({
  id,name:id,origin:geo([dx,dy]),scale,attribution:[],
  place:{id,name:id,center:geo([dx,dy]),zoom:18,pitch:55,bearing:0,altitude:0},
  ground:[[-20,-20],[20,-20],[20,20],[-20,20]],replace
});
const makeTile=features=>{
  const zigzag=v=>v<0?-2*v-1:2*v;
  const encodeRings=rings=>{
    const out=[];let px=0,py=0;
    for(const ring of rings){
      ring.forEach(([u,v],i)=>{
        if(!i)out.push(9);else if(i===1)out.push((ring.length-1)<<3|2);
        out.push(zigzag(u-px),zigzag(v-py));px=u;py=v;
      });
      out.push(15);
    }
    return out;
  };
  const pbf=new PbfWriter();
  pbf.writeMessage(3,(_,l)=>{
    l.writeVarintField(15,2);l.writeStringField(1,'building');
    for(const {id,rings} of features)l.writeMessage(2,(_,f)=>{
      f.writeVarintField(1,id);f.writePackedVarint(2,[0,0]);f.writeVarintField(3,3);f.writePackedVarint(4,encodeRings(rings));
    });
    l.writeStringField(3,'render_height');
    l.writeMessage(4,(_,v)=>v.writeVarintField(4,15));
    l.writeVarintField(5,4096);
  });
  return pbf.finish().slice().buffer;
};
const readTile=buffer=>{
  const l=new VectorTile(new PbfReader(new Uint8Array(buffer))).layers.building;
  return Array.from({length:l.length},(_,i)=>{
    const f=l.feature(i);
    return {id:f.id,rings:f.loadGeometry().map(r=>r.slice(0,-1).map(p=>[p.x,p.y]))};
  });
};

test('pooled replacement hides a merged podium covered across adjacent lots',()=>{
  // 120 m x 40 m podium: each 18 m x 40 m footprint covers 15% alone, 30%+ for two, 45% for three.
  const rect=r=>[[-r,-20],[r,-20],[r,20],[-r,20]];
  const t1=makeLot('metro-1',-40,0,[rect(9)]);
  const t2=makeLot('metro-2',0,0,[rect(9)]);
  const t3=makeLot('metro-3',40,0,[rect(9)]);
  const podiumTile=tileBox(-60,-20,60,20),neighborTile=tileBox(-60,18,60,58);
  const podiumGeo=geoBox(-60,-20,60,20),neighborGeo=geoBox(-60,18,60,58);
  const raw=makeTile([{id:40,rings:[podiumTile,neighborTile]}]);

  // Single lot alone (15%): neither plots.ts nor world.ts replaces the podium.
  assert.deepEqual(readTile(split(raw,tileX,tileY,[t1])).map(f=>f.id),[40]);
  assert.deepEqual(pooledReplacements([t1],[{id:40,rings:[podiumGeo]}]),[]);

  // Three adjacent lots (45% combined): plots.ts splits podium to poolID, keeping neighbor in id 40.
  const splitOut=readTile(split(raw,tileX,tileY,[t1,t2,t3]));
  const pid=poolID([t1,t2,t3]);
  assert.deepEqual(splitOut.map(f=>f.id),[40,pid]);
  assert.deepEqual(splitOut[0].rings,[neighborTile]);
  assert.deepEqual(splitOut[1].rings,[podiumTile]);

  // world.ts pooled helper hides the split podium when >= 2 lots cover >= 30%, leaves neighbor visible.
  const buildings=[{id:40,rings:[neighborGeo]},{id:pid,rings:[podiumGeo]}];
  assert.deepEqual(pooledReplacements([t1],buildings),[]);
  assert.deepEqual(pooledReplacements([t1,t2],buildings),[pid]);
  assert.deepEqual(pooledReplacements([t1,t2,t3],buildings),[pid]);

  // Unsplit multi-polygon containing an unrelated building stays visible.
  assert.deepEqual(pooledReplacements([t1,t2,t3],[{id:40,rings:[podiumGeo,neighborGeo]}]),[]);
  // Unsplit isolated podium feature is also caught by pooledReplacements.
  assert.deepEqual(pooledReplacements([t1,t2,t3],[{id:99,rings:[podiumGeo]}]),[99]);
});

test('three lots at ~12% each require all three to reach 30% and overlapping footprints do not double-count',()=>{
  const rect=r=>[[-r,-19],[r,-19],[r,19],[-r,19]];
  const a=makeLot('lot-a',-40,0,[rect(7.5)]);
  const b=makeLot('lot-b',0,0,[rect(7.5)]);
  const c=makeLot('lot-c',40,0,[rect(7.5)]);
  const podiumGeo=geoBox(-60,-20,60,20);
  const podiumTile=tileBox(-60,-20,60,20);
  const raw=makeTile([{id:40,rings:[podiumTile]}]);

  assert.deepEqual(readTile(split(raw,tileX,tileY,[a,b])).map(f=>f.id),[40],'two at ~12% stay unsplit');
  const pid=poolID([a,b,c]);
  assert.deepEqual(readTile(split(raw,tileX,tileY,[a,b,c])).map(f=>f.id),[pid],'all three at ~36% split');
  assert.deepEqual(pooledReplacements([a,b],[{id:pid,rings:[podiumGeo]}]),[],'unloading third lot restores podium');
  assert.deepEqual(pooledReplacements([a,b,c],[{id:pid,rings:[podiumGeo]}]),[pid]);

  // Two lots stacked on the exact same 20% slice must not double-count to 40%.
  const dup1=makeLot('dup-1',0,0,[rect(12)]),dup2=makeLot('dup-2',0,0,[rect(12)]);
  assert.deepEqual(readTile(split(raw,tileX,tileY,[dup1,dup2])).map(f=>f.id),[40]);
  assert.deepEqual(pooledReplacements([dup1,dup2],[{id:99,rings:[podiumGeo]}]),[]);
});

test('single-lot precedence, distant lots (> 200 m), 200 m vertex margin, and multi-tile safety',()=>{
  const rect=r=>[[-r,-19],[r,-19],[r,19],[-r,19]];
  const small=makeLot('small',-40,0,[rect(9)]); // 15% of podium
  const large=makeLot('large',10,0,[[[-45,-19],[45,-19],[45,19],[-45,19]]]); // > 70% of podium
  const distant=makeLot('distant',350,0,[rect(15)]); // > 200 m away
  const podiumTile=tileBox(-60,-20,60,20),distantTile=tileBox(335,-19,365,19);
  const podiumGeo=geoBox(-60,-20,60,20);

  // Single lot covering >= 30% keeps its own plotID even when another lot overlaps the same building.
  const singleWins=readTile(split(makeTile([{id:40,rings:[podiumTile]}]),tileX,tileY,[small,large]));
  assert.deepEqual(singleWins.map(f=>f.id),[plotID(large)]);

  // Distant lot (> 200 m away) neither pools with small lot nor interferes with its own replacement.
  const withDistant=readTile(split(makeTile([{id:40,rings:[podiumTile,distantTile]}]),tileX,tileY,[small,distant]));
  assert.deepEqual(withDistant.map(f=>f.id),[40,plotID(distant)]);
  assert.deepEqual(withDistant[0].rings,[podiumTile]);
  assert.deepEqual(pooledReplacements([small,distant],[{id:40,rings:[podiumGeo]}]),[]);

  // 200 m vertex margin holds across pooled lots: a lot with vertices 400 m away cannot bypass
  // the margin by pooling with a tiny overlapping lot.
  const sq=r=>[[-r,-r],[r,-r],[r,r],[-r,r]];
  const huge=makeLot('huge',0,0,[sq(400)]),tiny=makeLot('tiny',0,0,[sq(2)]);
  const targetTile=tileBox(-10,-10,10,10),targetGeo=geoBox(-10,-10,10,10);
  assert.deepEqual(readTile(split(makeTile([{id:40,rings:[targetTile]}]),tileX,tileY,[huge,tiny])).map(f=>f.id),[40]);
  assert.deepEqual(pooledReplacements([huge,tiny],[{id:40,rings:[targetGeo]}]),[]);

  // Multi-tile fragment safety: if a feature ID is only covered in one clipped tile, keep it visible.
  const a=makeLot('part-a',-40,0,[rect(11)]),b=makeLot('part-b',0,0,[rect(11)]);
  const otherGeo=geoBox(100,-20,140,20);
  assert.deepEqual(pooledReplacements([a,b],[{id:77,rings:[podiumGeo]},{id:77,rings:[otherGeo]}]),[]);
});

test('bindWorld hides pooled podiums when contributing lots load and restores them on unload',t=>{
  const hadWindow='window' in globalThis,hadCancel='cancelAnimationFrame' in globalThis;
  if(!hadWindow)globalThis.window=globalThis;
  if(!hadCancel)globalThis.cancelAnimationFrame=()=>{};
  const rect=r=>[[-r,-19],[r,-19],[r,19],[-r,19]];
  const t1=makeLot('mc-1',-40,0,[rect(7.5)]);
  const t2=makeLot('mc-2',0,0,[rect(7.5)]);
  const t3=makeLot('mc-3',40,0,[rect(7.5)]);
  const pid=poolID([t1,t2,t3]);
  const podiumGeo=geoBox(-60,-20,60,20);
  const events={},sources=new Map(),layers=new Map([['tiltshift',{id:'tiltshift'}]]),filters=new Map();
  let queries=0,sourceLoaded=false,depthReady=()=>false;
  const featureList=[{id:pid,geometry:{type:'Polygon',coordinates:[podiumGeo]}}];
  const map={
    version:'6.23.0',
    setLight(){},
    getZoom:()=>16,
    getCenter:()=>({toArray:()=>anchor}),
    getBounds:()=>({contains:()=>true}),
    getLayer:id=>layers.get(id),
    getLayersOrder:()=>[...layers.keys()],
    addLayer:l=>layers.set(l.id,l),
    setLayoutProperty(){},
    getSource:id=>sources.get(id),
    addSource:(id,s)=>sources.set(id,{...s,setData(){}}),
    isSourceLoaded:()=>sourceLoaded,
    querySourceFeatures:(_src,opts)=>{
      if(opts?.sourceLayer!=='building')return [];
      queries++;
      return sourceLoaded?featureList:[];
    },
    setFilter:(id,f)=>filters.set(id,f),
    setGlobalStateProperty(){},
    getGlobalState:()=>({'bk-light':0,'bk-night':false}),
    unproject:()=>({toArray:()=>anchor}),
    triggerRepaint(){},
    on:(k,f)=>(events[k]??=[]).push(f),
    once:(k,f)=>(events[k]??=[]).push(f),
    off:(k,f)=>{if(events[k])events[k]=events[k].filter(fn=>fn!==f);}
  };
  const layer={
    id:'tiltshift',city:undefined,catalog:undefined,covered:false,surveyInfill:false,
    regions:[t1,t2,t3],captions:[],
    setWorldInfill(){},setWorldGround(){},
    setWorldDepth:fn=>{depthReady=fn;},
    getTheme:()=>'day',
    addEventListener(){},removeEventListener(){}
  };
  const fire=k=>{for(const fn of [...events[k]??[]])fn({sourceId:'bk-planet',tile:{}});};
  t.after(()=>{
    fire('remove');
    if(!hadWindow)delete globalThis.window;
    if(!hadCancel)delete globalThis.cancelAnimationFrame;
  });
  const hiddenIds=()=>filters.get('bk-houses')?.at(-1)?.[1]?.[2]?.[1]??[];

  const start=bindWorld(map,layer,'https://tiles.example/planet',false);
  start();
  fire('render');
  assert.ok(!hiddenIds().includes(pid),'before tiles load, poolID is not hidden yet');
  assert.equal(depthReady(t1),false);

  // Tile arrives: sourcedata marks pool dirty; next render hides poolID and holds depth testing.
  sourceLoaded=true;
  fire('sourcedata');
  fire('render');
  assert.ok(hiddenIds().includes(pid),'poolID is hidden once all three lots and tiles are loaded');
  assert.equal(depthReady(t1),false,'depth testing waits for the filter frame');

  // Steady-state renders do not re-query source features and enable depth testing once filter lands.
  const afterLoad=queries;
  fire('render');
  fire('render');
  assert.equal(queries,afterLoad,'cached pooled IDs avoid per-frame queries');
  assert.equal(depthReady(t1),true,'depth testing enables after the filter settles');

  // Unloading the third lot drops coverage below 30% and restores the podium immediately.
  layer.regions=[t1,t2];
  fire('render');
  assert.ok(!hiddenIds().includes(pid),'unloading third lot restores the pooled podium');
  assert.ok(hiddenIds().includes(plotID(t1))&&hiddenIds().includes(plotID(t2)));

  // Reloading the third lot hides the podium again.
  layer.regions=[t1,t2,t3];
  fire('render');
  assert.ok(hiddenIds().includes(pid),'reloading third lot hides the pooled podium again');
});
