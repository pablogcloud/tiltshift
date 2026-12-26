import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdtemp,mkdir,readFile,writeFile,rm,realpath} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {createHash} from 'node:crypto'
import {composeSurveyPreview} from '../../scripts/preview-surveys.mjs'

const digest=v=>createHash('sha256').update(v).digest('hex')
const read=async f=>JSON.parse(await readFile(f))
const place=id=>({id,name:id,center:[1,2],zoom:17,pitch:60,bearing:10})
const model=p=>({...p,file:'landmarks/'+p.id+'.bkm'})
async function fixture(t){
  const dir=await mkdtemp(join(tmpdir(),'survey-directory-test-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const file=async(path,v)=>writeFile(join(dir,path),typeof v==='string'?v:JSON.stringify(v))
  for(const path of ['base/original','base/inland','base/old','pack/new/landmarks','assets','base/earth'])await mkdir(join(dir,path),{recursive:true})
  const hall=place('hall'),station=place('station'),library=place('library'),tower=place('tower')
  const original={id:'original',places:[hall,station]},old={id:'old',places:[tower]}
  const inland={id:'inland',places:[place('station')]},lot={lot:{id:'standalone',place:library},tiles:'version-one'}
  await file('base/catalog.json',{version:1,cities:[original,old,inland]})
  await file('base/original/city.json',{id:'original',landmarks:original.places.map(model)})
  await file('base/original/city.json.br','source sidecar')
  await file('base/original/terrain.bkh','ground')
  const region={id:'new',surveyContext:true,places:[tower,station,library]}
  await file('pack/catalog.json',{version:1,cities:[region]})
  const header={id:'new',landmarks:region.places.map(model)}
  await file('pack/new/city.json',header)
  const files={}
  for(const [source,p] of [['standalone',library],['original',station],['old',tower]]){
    const m=model(p)
    files[source+'/'+m.file]=digest(m.id)
    await file('pack/new/'+m.file,m.id)
  }
  const assets={survey:'example',cities:[original,old],regionLandmarks:{original:['station']},lots:[lot],files}
  const seal=async overrides=>{
    await file('assets/assets.json',assets)
    await file('pack/new/source.json',{survey:'example',pack:'new',counts:{landmarks:3},assets:digest(JSON.stringify(assets)),...overrides})
  }
  await seal()
  const out=join(dir,'preview')
  const args={tiles:join(dir,'base'),lots:[lot],inputs:[{pack:join(dir,'pack'),assets:join(dir,'assets')}]}
  return {dir,out,assets,header,file,seal,args,run:()=>composeSurveyPreview(out,args)}
}

test('each original link survives a whole pack, a single lot and a partial handoff',async t=>{
  const {out,dir,run}=await fixture(t)
  const catalog=await run()
  assert.deepEqual(catalog,await read(join(out,'catalog.json')))
  assert.deepEqual(catalog.cities.map(c=>[c.id,c.places.map(p=>p.id)]),[
    ['original',['hall']],['inland',['station']],['new',['tower','station','library']]
  ])
  assert.deepEqual(catalog.cities[2].surveyOrigins,{original:['station'],old:['tower'],standalone:['library']})
  assert.deepEqual((await read(join(out,'original/city.json'))).landmarks.map(m=>m.id),['hall'])
  assert.equal((await read(join(dir,'base/original/city.json'))).landmarks.length,2)
  await assert.rejects(readFile(join(out,'original/city.json.br')),{code:'ENOENT'})
  for(const [a,b] of [['original/terrain.bkh','base/original/terrain.bkh'],['new','pack/new'],['earth','base/earth']])
    assert.equal(await realpath(join(out,a)),await realpath(join(dir,b)))
  await assert.rejects(run(),{code:'EEXIST'})
})

test('a stale directory, edited input or sample window fails before mounting',async t=>{
  const {args,out,assets,seal,file,run}=await fixture(t)
  args.lots[0].tiles='new release'
  await assert.rejects(run(),/Changed lot/)
  args.lots[0].tiles='version-one'
  await file('assets/assets.json',{...assets,files:{}})
  await assert.rejects(run(),/stale assets/)
  await seal({window:[0,0,1,1]})
  await assert.rejects(run(),/Incomplete/)
  await assert.rejects(realpath(out),{code:'ENOENT'})
})

test('a moved model, changed mesh or version mismatch cannot borrow another model’s credits',async t=>{
  const {header,file,run}=await fixture(t)
  header.landmarks[0].center=[3,4]
  await file('pack/new/city.json',header)
  await assert.rejects(run(),/Manifest and menu disagree/)
  header.landmarks[0].center=[1,2]
  await file('pack/new/city.json',header)
  await file('pack/new/landmarks/tower.bkm','another model')
  await assert.rejects(run(),/Changed mesh/)
})

test('reject duplicate packs and unknown partial handoffs',async t=>{
  const {args,assets,seal,run}=await fixture(t)
  args.inputs.push(args.inputs[0])
  await assert.rejects(run(),/Duplicate region/)
  args.inputs.pop()
  assets.regionLandmarks.original=['absent']
  await seal()
  await assert.rejects(run(),/Unknown place/)
})
