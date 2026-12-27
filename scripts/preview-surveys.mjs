// Compose a map-only tile root. Leave the publication catalog, search pages,
// lot registry, original meshes and history keys at their original addresses.
import {createHash} from 'node:crypto'
import {isDeepStrictEqual} from 'node:util'
import {readFile,writeFile,symlink,mkdir,mkdtemp,rm,readdir} from 'node:fs/promises'
import {join,resolve} from 'node:path'
import {tmpdir} from 'node:os'
import {fileURLToPath} from 'node:url'
import {once} from 'node:events'
import {server} from './serve.mjs'

const json=async file=>JSON.parse(await readFile(file))
const digest=bytes=>createHash('sha256').update(bytes).digest('hex')
const check=(ok,why)=>{if(!ok)throw Error(why)}
const valid=id=>typeof id==='string'&&/^[a-z0-9-]+$/.test(id)
function index(items,label){
  const result=new Map()
  for(const item of items){
    check(valid(item.id)&&!result.has(item.id),'Invalid or duplicate '+label+': '+item.id)
    result.set(item.id,item)
  }
  return result
}

// Each argument names a compiler output and the assets directory that made it.
// A shared output can contain multiple surveys, each with its own asset receipt.
export async function composeSurveyPreview(out,{tiles,lots,inputs}){
  check(inputs.length,'Supply one or more survey and asset pairs')
  const base=await json(join(tiles,'catalog.json'))
  check(base.version===1,'Unsupported catalog')
  const cities=index(base.cities,'city'),standalone=new Map()
  for(const row of lots){
    const key=row.lot.id
    check(valid(key)&&!cities.has(key)&&!standalone.has(key),'Duplicate region '+key)
    standalone.set(key,row)
  }
  const packs=new Map(),taken=new Map(),directories=new Map()
  for(const {pack,assets} of inputs){
    const receipt=await readFile(join(assets,'assets.json')),staged=JSON.parse(receipt)
    if(!directories.has(pack)){
      const catalog=await json(join(pack,'catalog.json')),bySurvey=new Map()
      check(catalog.version===1,'Unsupported survey catalog')
      for(const region of catalog.cities){
        check(valid(region.id)&&region.surveyContext===true,'Expected a survey region')
        const folder=resolve(pack,region.id),source=await json(join(folder,'source.json'))
        check(valid(source.survey)&&!bySurvey.has(source.survey),'Duplicate or missing survey')
        bySurvey.set(source.survey,{region,folder,source})
      }
      directories.set(pack,bySurvey)
    }
    const match=directories.get(pack).get(staged.survey)
    check(match,'No pack for '+staged.survey)
    const {region,folder,source}=match,id=region.id
    check(source.pack===id&&!source.window&&digest(receipt)===source.assets,'Incomplete or stale assets for '+id)
    check(!cities.has(id)&&!standalone.has(id)&&!packs.has(id),'Duplicate region '+id)
    const manifest=await json(join(folder,'city.json'))
    const models=index(manifest.landmarks,'model'),places=index(region.places,'place')
    check(manifest.id===id&&models.size===places.size&&places.size===source.counts.landmarks,'Catalog mismatch for '+id)
    const origins=new Map()
    async function claim(key,items){
      if(!taken.has(key))taken.set(key,new Set())
      const used=taken.get(key)
      for(const place of items){
        const mid=place.id,model=models.get(mid),link=places.get(mid)
        check(!used.has(mid)&&model?.file&&link,'Duplicate or missing destination '+key+'/'+mid)
        check(['name','center'].every(k=>isDeepStrictEqual(link[k],place[k])),'Moved or renamed destination '+key+'/'+mid)
        check(['name','center','zoom','pitch','bearing','altitude'].every(k=>isDeepStrictEqual(link[k],model[k])),
          'Manifest and menu disagree for '+id+'/'+mid)
        for(const file of [model.file,model.overview].filter(Boolean)){
          check(/^landmarks\/[a-z0-9-]+\.bkm$/.test(file),'Invalid model path')
          check(digest(await readFile(join(folder,file)))===staged.files[key+'/'+file],'Changed mesh '+key+'/'+file)
        }
        used.add(mid)
        places.delete(mid)
      }
      // Record the original menu order, including the default on a city-only URL.
      origins.set(key,items.map(p=>p.id))
    }
    for(const city of staged.cities){
      check(isDeepStrictEqual(cities.get(city.id),city),'Changed city '+city.id)
      const selected=staged.regionLandmarks?.[city.id]
      const items=selected?city.places.filter(p=>selected.includes(p.id)):city.places
      check(items.length&&(!selected||items.length===selected.length),'Unknown place in '+city.id)
      await claim(city.id,items)
    }
    for(const row of staged.lots){
      check(isDeepStrictEqual(standalone.get(row.lot.id),row),'Changed lot '+row.lot.id)
      await claim(row.lot.id,[row.lot.place])
    }
    check(!places.size,'Unclaimed models in '+id)
    packs.set(id,{folder,region:{...region,surveyOrigins:Object.fromEntries(origins)}})
  }

  // Only write in a new directory. Full folders are shared read-only. A donor
  // like Washington, DC keeps its other models and gets a private manifest.
  await mkdir(out)
  const catalog={...base,cities:[]}
  for(const item of await readdir(tiles)){
    if(item==='catalog.json'||cities.has(item))continue
    if(['earth','earth.geojson'].includes(item))await symlink(resolve(tiles,item),join(out,item))
  }
  for(const city of base.cities){
    const id=city.id,remove=taken.get(id),folder=resolve(tiles,id),link=join(out,id)
    if(!remove){
      catalog.cities.push(city)
      await symlink(folder,link)
      continue
    }
    const places=city.places.filter(p=>!remove.has(p.id))
    if(!places.length)continue
    const manifest=await json(join(folder,'city.json'))
    manifest.landmarks=manifest.landmarks.filter(p=>!remove.has(p.id))
    check(isDeepStrictEqual(new Set(places.map(p=>p.id)),new Set(manifest.landmarks.map(m=>m.id))),'Donor mismatch for '+id)
    await mkdir(link)
    for(const item of await readdir(folder)){
      if(!item.startsWith('city.json'))await symlink(join(folder,item),join(link,item))
    }
    await writeFile(join(link,'city.json'),JSON.stringify(manifest))
    catalog.cities.push({...city,places})
  }
  for(const [id,{region,folder}]of packs){
    await symlink(folder,join(out,id))
    catalog.cities.push(region)
  }
  await writeFile(join(out,'catalog.json'),JSON.stringify(catalog))
  return catalog
}

if(process.argv[1]===fileURLToPath(import.meta.url)){
  const args=process.argv.slice(2)
  check(args.length&&args.length%2===0,'Usage: node scripts/preview-surveys.mjs PACK ASSETS [PACK ASSETS ...]')
  const inputs=[]
  for(let i=0;i<args.length;i+=2)inputs.push({pack:args[i],assets:args[i+1]})
  const temp=await mkdtemp(join(tmpdir(),'tiltshift-surveys-'))
  try{
    const tiles=join(temp,'tiles')
    const lots=await json('dist/ui/lots.json')
    const catalog=await composeSurveyPreview(tiles,{tiles:'tiles',lots,inputs})
    const app=server({tiles})
    app.listen(Number(process.env.PORT??0),'127.0.0.1')
    await once(app,'listening')
    const city=catalog.cities.find(c=>c.surveyOrigins)
    console.log('http://127.0.0.1:'+app.address().port+'/map?city='+city.id)
    const close=()=>{app.close();app.closeAllConnections()}
    process.once('SIGINT',close)
    process.once('SIGTERM',close)
    await once(app,'close')
  }finally{await rm(temp,{recursive:true,force:true})}
}
