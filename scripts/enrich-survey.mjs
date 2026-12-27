// Publish one enriched survey while retaining the reviewed live destinations.
import {prepare,upload,registry,print} from './surveys.mjs'
import {readFile,writeFile,mkdtemp,cp,rm,readdir,stat} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import assert from 'node:assert/strict'
import {put,ready} from './r2.mjs'

const [root,id,previous,mode]=process.argv.slice(2)
assert(/^[a-z0-9-]+$/.test(id)&&['--dry-run','--publish'].includes(mode))
const read=async path=>JSON.parse(await readFile(path))
const initial=await readFile(registry,'utf8'),list=JSON.parse(initial)
const region=list.regions.find(r=>r.id===id)
assert.equal(region.tiles,previous)
const host='https://tiles.tiltshiftmaps.com/'
assert(previous.startsWith(host+'surveys/'))
const [target]= (await read(join(root,'catalog.json'))).cities
const city=await read(join(root,id,'city.json')),report=await read(join(root,'buildings.json'))
assert(city.surveyContext&&city.buildingGrid&&city.buildingGrid===report.source)
const fetchBytes=async url=>{
  for(let k=0;k<4;k++){
    try{
      const r=await fetch(url,{signal:AbortSignal.timeout(30000)})
      if(r.ok)return Buffer.from(await r.arrayBuffer())
      if(r.status===404)return
    }catch(e){if(k===3)throw e}
    await new Promise(r=>setTimeout(r,500*(k+1)))
  }
  throw Error('Could not read '+url)
}
const live=JSON.parse(await fetchBytes(previous+id+'/city.json'))
for(const key of ['id','bounds','scale','origin','surveyContext']){
  assert.deepEqual(city[key],live[key])
  assert.deepEqual(target[key],region[key])
}
const noCamera=({pitch,bearing,...rest})=>rest
assert.deepEqual(city.landmarks.map(noCamera),live.landmarks.map(noCamera))
assert.deepEqual(target.places.map(noCamera),region.places.map(noCamera))
city.landmarks=live.landmarks
const work=await mkdtemp(join(tmpdir(),'survey-'))
try{
  const dir=join(work,id)
  await cp(join(root,id),dir,{recursive:true})
  const files=(await readdir(join(dir,'landmarks'))).values()
  await Promise.all(Array.from({length:12},async()=>{
    for(const file of files){
      const path='landmarks/'+file
      const data=await fetchBytes(previous+id+'/'+path)
      assert(data?.length,'Unavailable landmark '+file)
      await writeFile(join(dir,path),data)
    }
  }))
  const source=await read(join(dir,'source.json'))
  const sizes=[]
  for(const d of ['0','1','2','3'])for(const name of await readdir(join(dir,d))){
    if(name.endsWith('.bkt'))sizes.push((await stat(join(dir,d,name))).size)
  }
  assert.equal(sizes.length,source.counts.tiles)
  source.counts.tile_bytes=sizes.reduce((a,b)=>a+b,0)
  source.counts.max_tile_bytes=Math.max(...sizes)
  source.buildingGrid=report
  source.sources.push({name:'OpenStreetMap contributors via OpenFreeMap and OpenMapTiles',
    url:'https://tiles.openfreemap.org/planet/'+city.buildingGrid+'/',terms:'ODbL-1.0',
    termsUrl:'https://opendatacommons.org/licenses/odbl/1-0/'})
  await writeFile(join(dir,'source.json'),JSON.stringify(source))
  await writeFile(join(dir,'city.json'),JSON.stringify(city))
  const pack=await prepare(id,dir)
  console.log(pack.base,pack.files.length,source.counts.tile_bytes)
  if(mode==='--publish'){
    await ready()
    let sent=0,checked=0
    await upload(pack,{put:async(...args)=>{await put(...args);if(++sent%1000===0)console.log('Uploaded',sent)},
      read:async key=>{const data=await fetchBytes(host+key);if(++checked%1000===0)console.log('Verified',checked);return data}})
    assert.equal(await readFile(registry,'utf8'),initial)
    Object.assign(region,{coverage:target.coverage,attribution:target.attribution,tiles:host+pack.base})
    await writeFile(registry,print(list))
    console.log('Verified',region.tiles)
  }
}finally{await rm(work,{recursive:true,force:true})}
