import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {survey,lotsNear}=await source('src/catalog.ts');
const {lotRegion}=await source('src/lot.ts');
const {offset,metresPerPixel}=await source('src/camera/anchor.ts');

// The published lot of the Bitexco tower in Ho Chi Minh City, 263 m tall.
const lot=altitude=>lotRegion({id:'bitexco',origin:[106.70444444444,10.771666666667],scale:[109370.806343109,110613.07125070125],
  ground:[[-41.939,16.915],[-33.865,-18.579],[6.392,-40.61],[41.939,-16.915],[62.984,34.612],[34.244,54.812],[-23.941,38.364]],
  replace:[],place:{id:'bitexco',name:'Tower',center:[106.70450772,10.77168497],zoom:17.3,pitch:62,bearing:22,altitude}});

function camera(lng,lat,zoom,pitch,bearing,width=1456,height=902) {
  const mpp=metresPerPixel(lat,zoom),focal=height*.5/Math.tan(35*Math.PI/360);
  const at=(east,north)=>({toArray:()=>[lng+east/109370.8,lat+north/110613.1]});
  return {getRoll:()=>0,getZoom:()=>zoom,getPitch:()=>pitch,getBearing:()=>bearing,getVerticalFieldOfView:()=>35,
    getCenter:()=>at(0,0),getCanvas:()=>({clientWidth:width,clientHeight:height}),
    unproject:p=>at(...offset({width,height,focal,origin:[width/2,height/2]},p,{pitch,bearing},focal*mpp))};
}

test('a tower stays while its base is below the screen',()=>{
  const tower=lot(131);
  for(const zoom of [17.15,17.3,17.5,17.656,17.868,18.1]){
    const map=camera(106.702362,10.769817,zoom,60.02,-133.2);
    assert.equal(survey(map,[tower])?.region,tower,'z'+zoom);
    assert.deepEqual(lotsNear(map,[tower]).map(n=>n.seen),[true],'z'+zoom);
  }
});

test('a low building below the screen and a tower behind the camera stay out',()=>{
  assert.equal(survey(camera(106.702362,10.769817,18.1,60.02,-133.2),[lot(4)]),undefined);
  // Look away from the tower, past the point where it stands.
  assert.equal(survey(camera(106.7115,10.7785,17.656,60.02,46.8),[lot(131)]),undefined);
});
