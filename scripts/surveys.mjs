#!/usr/bin/env node
// Put compiled city surveys on the site. Each one gets a permanent folder of
// its own in the tile bucket, outside the pinned release, so an ordinary
// release never has to download or check half a million more files.
//   npm run surveys -- [--dry-run] [--only ID,ID] [--hold ID,ID] PACK ASSETS [PACK ASSETS ...]
// The pairs are the ones that scripts/preview-surveys.mjs opens. It checks
// them first. site/ui/surveys.json then lists what was uploaded.
import {createHash} from 'node:crypto'
import {mkdtemp,readFile,readdir,rm,stat,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {extname,join} from 'node:path'
import {fileURLToPath} from 'node:url'
import {composeSurveyPreview} from './preview-surveys.mjs'
import {blockManifest} from './model-blocks.mjs'
import {FORMAT,MODELS,modeled,pack,tiled} from './pack.mjs'

export const registry='site/ui/surveys.json'
const types={'.json':'application/json','.bkt':'application/octet-stream','.bkm':'application/octet-stream','.bkh':'application/octet-stream','.bka':'application/octet-stream','.bki':'application/octet-stream'}
const forever='public, max-age=31536000, immutable'
const sha=data=>createHash('sha256').update(data).digest('hex')
async function pool(items,n,work){
  const queue=items.values()
  await Promise.all(Array.from({length:n},async()=>{for(const item of queue)await work(item)}))
}

/** All files of a folder. Compiled packs can share tiles through links. */
async function walk(folder,at=''){
  const found=[]
  for(const name of await readdir(join(folder,at))){
    if(name.startsWith('.'))continue
    const path=at+name,info=await stat(join(folder,path))
    if(info.isDirectory())found.push(...await walk(folder,path+'/'))
    else found.push(path)
  }
  return found
}

/** Every file of one city under the address that its contents decide. The
 * smaller copies sit beside the originals. city.json comes last. */
export async function prepare(id,folder,{pack:shrink=pack,blockCache='.cache/survey-blocks'}={}){
  const names=(await walk(folder)).sort(),files=new Map(),small=new Map()
  if(!names.includes('city.json')||!names.includes('source.json'))throw Error('Incomplete survey '+id)
  for(const name of names)if(!types[extname(name)])throw Error('Unexpected file '+id+'/'+name)
  await pool(names,32,async name=>files.set(name,await readFile(join(folder,name))))
  const manifest=files.get('city.json')
  if(manifest[0]!==123||JSON.parse(manifest).store)throw Error('Unexpected manifest for '+id)
  // The compiler counted what it wrote. A gap here would be permanent.
  const {counts}=JSON.parse(files.get('source.json')),{landmarks}=JSON.parse(manifest)
  const tiles=names.filter(n=>tiled(id+'/'+n))
  if(tiles.length!==counts.tiles||tiles.reduce((sum,n)=>sum+files.get(n).length,0)!==counts.tile_bytes)throw Error('Missing tiles in '+id)
  if(landmarks.length!==counts.landmarks||landmarks.some(m=>[m.file,m.overview].some(f=>f&&!files.has(f))))throw Error('Missing models in '+id)
  const odd=[]
  for(const [kind,top] of [[tiled,'k'],[modeled,'l']]){
    const some=names.filter(n=>kind(id+'/'+n)).map(n=>id+'/'+n)
    if(!some.length)continue
    const saved=await shrink(some,async n=>files.get(n.slice(id.length+1)),async(n,data)=>{small.set(top+'/'+n,data)})
    odd.push(...saved.odd)
  }
  if(odd.length)throw Error('Could not pack '+odd[0])
  const store={folders:['./'],packed:{format:FORMAT,folders:['../k/'+id+'/']},models:{format:MODELS,folders:['../l/'+id+'/']}}
  files.set('city.json',Buffer.concat([Buffer.from('{"store":'+JSON.stringify(store)+','),manifest.subarray(1)]))
  if(landmarks.length>=96&&process.env.TILTSHIFT_MODEL_BLOCKS!=='0'){
    const bytes=await blockManifest(files.get('city.json'),null,null,{survey:{files,small},cache:blockCache})
    files.set('city.json',bytes)
  }
  const out=[...names.map(n=>[id+'/'+n,files.get(n)]),...small].sort((a,b)=>a[0]<b[0]?-1:1)
  const digest=createHash('sha256').update('survey 1\0')
  for(const [name,data] of out)digest.update(name+'\0'+data.length+'\0').update(data)
  const last=id+'/city.json'
  return {id,base:'surveys/'+digest.digest('hex').slice(0,16)+'/',files:[...out.filter(f=>f[0]!==last),out.find(f=>f[0]===last)]}
}

/** Upload, then read everything back as a visitor would. A folder whose
 * city.json is served was completed earlier, since that file goes last. */
export async function upload({base,files},{put,read}){
  const last=files.at(-1),rest=files.slice(0,-1)
  const same=async([name,data])=>{
    for(let tries=1;;tries++){
      if((await read(base+name))?.equals(data))return
      if(tries===5)throw Error('The public copy differs for '+base+name)
      await new Promise(done=>setTimeout(done,500*2**tries))
    }
  }
  // The edge remembers a missing file for hours. Ask at an address that no
  // visitor uses, so that the real one is first read after the upload.
  if((await read(base+last[0]+'?complete='+Date.now()))?.equals(last[1])){
    await same(last)
    return false
  }
  await pool(rest,96,([name,data])=>put(base+name,data,extname(name)==='.bin'?'application/octet-stream':types[extname(name)],forever))
  await pool(rest,96,same)
  await put(base+last[0],last[1],types['.json'],forever)
  await same(last)
  return true
}

/** What the page needs: each region with its address, and which original
 * regions have handed over every one of their places. */
export function directory(before,after,addresses){
  const kept=new Set(after.cities.map(c=>c.id))
  return {version:1,retired:before.cities.map(c=>c.id).filter(id=>!kept.has(id)),
    regions:after.cities.filter(c=>addresses.has(c.id)).map(c=>({...c,tiles:addresses.get(c.id)}))}
}
/** One region per line, so that a change to one city is a small diff. */
export const print=({version,retired,regions})=>
  `{"version":${version},"retired":${JSON.stringify(retired)},"regions":[\n${regions.map(r=>JSON.stringify(r)).join(',\n')}\n]}\n`

async function main(args){
  const flag=name=>{const at=args.indexOf(name);return at<0?undefined:args.splice(at,2)[1].split(',')}
  const only=flag('--only'),hold=flag('--hold')??[],at=args.indexOf('--dry-run'),dry=at>=0
  if(dry)args.splice(at,1)
  if(!args.length||args.length%2)throw Error('Use npm run surveys -- [--dry-run] [--only ID,ID] [--hold ID,ID] PACK ASSETS [PACK ASSETS ...]')
  const inputs=[]
  for(let i=0;i<args.length;i+=2){
    const {survey}=JSON.parse(await readFile(join(args[i+1],'assets.json')))
    if(!hold.includes(survey)&&(!only||only.includes(survey)))inputs.push({pack:args[i],assets:args[i+1]})
  }
  const temp=await mkdtemp(join(tmpdir(),'tiltshift-surveys-'))
  try{
    const lots=JSON.parse(await readFile('site/ui/lots.json')),before=JSON.parse(await readFile('tiles/catalog.json'))
    const after=await composeSurveyPreview(join(temp,'tiles'),{tiles:'tiles',lots,inputs})
    const regions=after.cities.filter(c=>c.surveyOrigins),addresses=new Map()
    for(const region of regions)if(!region.attribution?.length||!region.attribution.every(a=>a.name&&/^https:\/\//.test(a.href)))
      throw Error('Credits need a name and an https link in '+region.id)
    const host=(process.env.TILTSHIFT_TILES_URL||'https://tiles.tiltshiftmaps.com/').replace(/\/?$/,'/')
    const {put,ready}=await import('./r2.mjs')
    if(!dry)await ready()
    const read=async path=>{
      try{
        const r=await fetch(host+path,{signal:AbortSignal.timeout(60000)})
        return r.ok?Buffer.from(await r.arrayBuffer()):undefined
      }catch{}
    }
    let count=0,bytes=0
    for(const {id} of regions){
      const start=Date.now(),city=await prepare(id,join(temp,'tiles',id)),size=city.files.reduce((sum,f)=>sum+f[1].length,0)
      const sent=dry?false:await upload(city,{put,read})
      addresses.set(id,host+city.base);count+=city.files.length;bytes+=size
      console.log(`${addresses.size}/${regions.length} ${id} · ${city.files.length} files · ${(size/1e6).toFixed(1)} MB · ${dry?'prepared':sent?'uploaded':'already there'} · ${Math.round((Date.now()-start)/1000)} s`)
    }
    await writeFile(registry,print(directory(before,after,addresses)))
    console.log(`${dry?'Prepared':'Published'} ${regions.length} surveys · ${count} files · ${(bytes/1e6).toFixed(0)} MB · listed in ${registry}`)
  }finally{await rm(temp,{recursive:true,force:true})}
}
if(process.argv[1]===fileURLToPath(import.meta.url))await main(process.argv.slice(2)).catch(error=>{console.error(error.message);process.exitCode=1})
