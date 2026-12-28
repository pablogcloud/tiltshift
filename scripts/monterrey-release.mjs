// Publish one native terrain pack in place of the former flat survey.
// This command never deploys the site. Review the registry change first.
import assert from 'node:assert/strict'
import {createHash,randomUUID} from 'node:crypto'
import {readFile,writeFile} from 'node:fs/promises'
import {join} from 'node:path'
import {spawnSync} from 'node:child_process'
import {prepare,upload,registry,print} from './surveys.mjs'
import {put,ready} from './r2.mjs'

const [root,archive,receipt,mode]=process.argv.slice(2)
assert(['--dry-run','--publish'].includes(mode))
const host='https://tiles.tiltshiftmaps.com/',id='monterrey'
const initial=await readFile(registry,'utf8'),list=JSON.parse(initial)
const index=list.regions.findIndex(r=>r.id===id),old=list.regions[index]
assert.equal(old.tiles,host+'surveys/b92bb2555d1293b4/')
const read=async f=>JSON.parse(await readFile(join(root,f)))
const {cities:[region,...rest]}=await read('catalog.json'),city=await read(id+'/city.json')
assert(!rest.length&&region.terrain&&region.overview&&!city.surveyContext)
for(const k of ['id','origin','scale','bounds']){
  assert.deepEqual(region[k],old[k])
  assert.deepEqual(city[k],old[k])
}
const places=new Set(region.places.map(p=>p.id))
assert.equal(places.size,164)
assert.deepEqual(places,new Set(city.landmarks.map(m=>m.id)))
for(const p of old.places)assert(places.has(p.id))
for(const [key,ids] of Object.entries(old.surveyOrigins))
  for(const place of ids)assert(region.absorbedLots[key]?.includes(place))
assert.deepEqual(city.attribution,region.attribution)
assert(city.attribution.some(a=>a.href.includes('issues/new?title=Monterrey%20landscape')))
const dir=join(root,id)
const check=spawnSync(process.env.PYTHON||'.venv/bin/python',['-c',`
from pathlib import Path
import sys,json,zipfile,hashlib
root=Path(sys.argv[1])
with zipfile.ZipFile(sys.argv[2]) as z:
    assert z.testzip() is None
    assert z.read('source.json')==(root/'source.json').read_bytes()
    pairs=json.loads(z.read('sha256.json'))
    assert set(pairs)=={str(p.relative_to(root)) for p in root.glob('[0-3]/*.bkt')}
    assert set(z.namelist())==set(pairs)|{'tile.py','source.json','tiles.json','views.json','attribution.json','LICENSE.txt','LICENSE-code.txt','sha256.json'}
    assert len(pairs)==27117
    for p,(a,b) in pairs.items():
        assert hashlib.sha256((root/p).read_bytes()).hexdigest()==a
        assert hashlib.sha256(z.read(p)).hexdigest()==b
`,dir,archive],{stdio:'inherit'})
assert.equal(check.status,0)
const pack=await prepare(id,dir)
console.log(pack.base,pack.files.length,'files')
if(mode==='--publish'){
  await ready()
  const data=await readFile(archive),sha256=createHash('sha256').update(data).digest('hex')
  const key='downloads/monterrey/'+randomUUID()+'.zip'
  const saved={release:pack.base,url:host+key,sha256,bytes:data.length}
  await writeFile(receipt,JSON.stringify(saved)+'\n',{flag:'wx',mode:0o600})
  await put(key,data,'application/zip','public, max-age=31536000, immutable')
  const fetchBytes=async key=>{
    for(let i=0;;i++){
      try{
        const r=await fetch(host+key,{signal:AbortSignal.timeout(60000)})
        if(r.status===404)return
        if(r.ok)return Buffer.from(await r.arrayBuffer())
        throw Error('Readback HTTP '+r.status)
      }catch(e){if(i>=4)throw e}
      await new Promise(done=>setTimeout(done,500*2**i))
    }
  }
  assert(data.equals(await fetchBytes(key)))
  console.log('Verified free archive',sha256)
  let sent=0,read=0
  await upload(pack,{
    put:async(...args)=>{await put(...args);if(++sent%2500===0)console.log('Staged',sent)},
    read:async path=>{const b=await fetchBytes(path);if(++read%2500===0)console.log('Verified',read);return b}
  })
  // Older clients enumerate surveyOrigins before their map code is updated.
  list.regions[index]={...region,surveyOrigins:region.absorbedLots,tiles:host+pack.base}
  assert.equal(await readFile(registry,'utf8'),initial)
  await writeFile(registry,print(list))
  console.log('Verified',list.regions[index].tiles)
}
