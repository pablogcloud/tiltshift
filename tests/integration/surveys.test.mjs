import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdtemp,mkdir,readFile,rm,symlink,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {dirname,join} from 'node:path'
import {directory,prepare,print,registry,upload} from '../../scripts/surveys.mjs'
import {addSurveys} from '../../site/ui/surveys.js'
import {packedURL,modelURL,tileURL} from '../../src/tiles/store.ts'

const pack=async(names,read,write)=>{for(const n of names)await write(n,Buffer.from('small '+n+(await read(n))));return {odd:[]}}
async function folder(t,change={}){
  const dir=await mkdtemp(join(tmpdir(),'survey-upload-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const files={'city.json':'{"id":"new","landmarks":[{"id":"hall","file":"landmarks/hall.bkm"}]}','source.json':'{"counts":{"tiles":1,"tile_bytes":4,"landmarks":1}}','3/0_-1.bkt':'tile','landmarks/hall.bkm':'model',...change}
  for(const [name,data] of Object.entries(files)){await mkdir(dirname(join(dir,name)),{recursive:true});await writeFile(join(dir,name),data)}
  return dir
}

test('the manifest leads the SDK to every original and smaller copy',async t=>{
  const {base,files}=await prepare('new',await folder(t),{pack}),bucket=new Map(files.map(([n,d])=>[base+n,d]))
  assert.match(base,/^surveys\/[a-f0-9]{16}\/$/)
  assert.equal(files.at(-1)[0],'new/city.json')
  const host='https://tiles.example/',root=host+base+'new/',city=JSON.parse(files.at(-1)[1]),at=url=>bucket.get(url.slice(host.length))?.toString()
  assert.equal(city.id,'new')
  assert.equal(at(tileURL(city,root,'3/0_-1.bkt')),'tile')
  assert.equal(at(packedURL(city,root,'3/0_-1.bkt')),'small new/3/0_-1.bkttile')
  assert.equal(at(modelURL(city,root,'landmarks/hall.bkm')),'small new/landmarks/hall.bkmmodel')
  const other=await prepare('new',await folder(t,{'3/0_-1.bkt':'next'}),{pack})
  assert.notEqual(other.base,base)
  await assert.rejects(folder(t,{'notes.txt':'x'}).then(f=>prepare('new',f,{pack})),/Unexpected file/)
  await assert.rejects(folder(t,{'city.json':'{"store":{}}'}).then(f=>prepare('new',f,{pack})),/Unexpected manifest/)
})

test('linked folders count, and a gap stops before the upload',async t=>{
  const whole=await folder(t),linked=await mkdtemp(join(tmpdir(),'survey-linked-'))
  t.after(()=>rm(linked,{recursive:true,force:true}))
  for(const name of ['3','landmarks','city.json','source.json'])await symlink(join(whole,name),join(linked,name))
  assert.deepEqual(await prepare('new',linked,{pack}),await prepare('new',whole,{pack}))
  await rm(join(linked,'3'))
  await assert.rejects(prepare('new',linked,{pack}),/Missing tiles/)
  await rm(join(whole,'landmarks/hall.bkm'))
  await assert.rejects(prepare('new',whole,{pack}),/Missing models/)
})

test('an interrupted upload runs again, and a finished one is left alone',async t=>{
  const city=await prepare('new',await folder(t),{pack}),bucket=new Map(),last=city.base+'new/city.json'
  const missed=new Set()
  let fail=true,puts=0
  const io={read:async p=>{if(!p.includes('?')&&!bucket.has(p))missed.add(p);return bucket.get(p.split('?')[0])},put:async(p,d)=>{puts++;if(fail&&p.endsWith('.bkm'))throw Error('offline');bucket.set(p,d)}}
  await assert.rejects(upload(city,io),/offline/)
  assert.ok(!bucket.has(last))
  fail=false
  assert.equal(await upload(city,io),true)
  assert.equal(bucket.size,city.files.length)
  assert.equal(missed.size,0,'an early read would leave a missing answer at the edge')
  puts=0
  assert.equal(await upload(city,io),false)
  assert.equal(puts,0)
})

const place=id=>({id}),region=(id,ids,surveyOrigins)=>({id,places:ids.map(place),...surveyOrigins?{surveyContext:true,surveyOrigins}:{}})
test('retired regions leave, donors keep the rest and new models stay visible',()=>{
  const old=()=>[region('dc',['library','pentagon']),region('arena',['needle']),region('campus',['hall','added-later'])]
  const surveys=[region('arlington',['pentagon'],{dc:['pentagon']}),region('seattle',['needle','hall'],{arena:['needle'],campus:['hall']})]
  const after={cities:[region('dc',['library']),...surveys]}
  const list=directory({cities:old()},after,new Map(surveys.map(s=>[s.id,'https://tiles.example/'+s.id+'/'])))
  assert.deepEqual(list.retired,['arena','campus'])
  assert.deepEqual(JSON.parse(print(list)),list)
  const cities=old(),same=addSurveys(cities,list)
  assert.equal(same,cities)
  assert.deepEqual(cities.map(c=>[c.id,c.places.map(p=>p.id)]),[['dc',['library']],['campus',['added-later']],['arlington',['pentagon']],['seattle',['needle','hall']]])
  assert.equal(cities.at(-1).tiles,'https://tiles.example/seattle/')
  addSurveys(cities,list)
  assert.equal(cities.length,4)
  const later=[{id:'dc',places:[],later:'/dc'},{id:'arena',places:[],later:'/arena'}]
  addSurveys(later,list)
  assert.deepEqual([...later[0].lent],['pentagon'])
  assert.ok(!later.some(c=>c.id==='arena'))
})

test('the committed directory matches the pinned regions and their credits',async()=>{
  const list=JSON.parse(await readFile(registry,'utf8')),ids=list.regions.map(r=>r.id)
  assert.equal(new Set(ids).size,ids.length)
  for(const r of list.regions){
    assert.match(r.tiles,/^https:\/\/tiles\.tiltshiftmaps\.com\/surveys\/[a-f0-9]{16}\/$/)
    assert.ok(r.places.length&&r.attribution.length&&r.attribution.every(a=>a.name&&a.href.startsWith('https://')))
    const ids=new Set(r.places.map(p=>p.id))
    if(r.absorbedLots){
      assert.ok(!r.surveyContext&&r.terrain&&r.overview)
      const aliases=Object.values(r.absorbedLots).flat()
      assert.equal(new Set(aliases).size,aliases.length)
      assert.ok(aliases.length&&aliases.every(id=>ids.has(id)))
    }else{
      assert.equal(r.surveyContext,true)
      assert.deepEqual(new Set(Object.values(r.surveyOrigins).flat()),ids)
    }
  }
})
