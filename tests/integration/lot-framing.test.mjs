import {test} from 'node:test';
import assert from 'node:assert/strict';
import {lotViews} from '../../scripts/lot.mjs';

const base={
  origin:[-100,25],scale:[100000,111000],ground:[[-10,-11],[10,-11],[10,11],[-10,11]],
  place:{center:[-100.00002,25.00001],pitch:56,bearing:28,zoom:20,altitude:6}
};

test('keep the four familiar cameras for a small lot',()=>{
  const {center,main,top,wide}=lotViews(base);
  assert.deepEqual(center,base.origin);
  assert.deepEqual(main,{pitch:52,bearing:28,zoom:19,elevation:0});
  assert.equal(top.zoom,19.2);
  assert.equal(wide.zoom,17);
});

test('use the authored target for towers and reset elevation for the footprint',()=>{
  const place={...base.place,zoom:17.3,altitude:115};
  const {main,top,wide}=lotViews({...base,place});
  assert.deepEqual(main.center,place.center);
  assert.equal(main.elevation,115);
  assert.equal(main.pitch,place.pitch);
  assert.ok(main.zoom<place.zoom&&wide.zoom<main.zoom);
  assert.equal(top.elevation,0);
  assert.equal(wide.elevation,0);
});

test('every stadium corner fits in the short dimension at any bearing',()=>{
  const ground=[[-75,-153],[141,-153],[141,119],[-75,119]];
  const {center,top,wide}=lotViews({...base,ground,place:{...base.place,zoom:17}});
  assert.deepEqual(center,[-100+33/100000,25-17/111000]);
  const px=512*2**top.zoom/(40075016.68558*Math.cos(25*Math.PI/180));
  assert.ok(Math.hypot(108,136)*px<=271);
  assert.ok(wide.zoom<top.zoom);
});

test('a tower on one corner still fits in the footprint shot',()=>{
  const height=210,ground=[[-65,-65],[65,-65],[65,65],[-65,65]];
  const {top}=lotViews({...base,ground},height);
  const metres=40075016.68558*Math.cos(25*Math.PI/180)/512;
  const distance=960*metres/2**top.zoom;
  assert.ok(Math.hypot(65,65)*960/(distance-height)<=271);
});
