// Replace the full set of cities. Missing, invalid or empty means all off.
// Use the same tile credentials as scripts/tiles.mjs. No changes to packs.
import {put} from './r2.mjs'
const key='model-blocks.json',url='https://tiles.tiltshiftmaps.com/'+key
const [action,...ids]=process.argv.slice(2)
if(action==='set'&&ids.length&&ids.every(id=>/^[a-z0-9-]+$/.test(id))||action==='off'&&!ids.length){
  const data=JSON.stringify([...new Set(ids)].sort())
  await put(key,Buffer.from(data),'application/json','no-store')
  const response=await fetch(url,{headers:{origin:'https://tiltshiftmaps.com'}})
  if(!response.ok||await response.text()!==data||!response.headers.get('cache-control')?.includes('no-store')||
    !['*','https://tiltshiftmaps.com'].includes(response.headers.get('access-control-allow-origin')))
    throw Error('Check the public rollout file, cache policy and CORS before continuing')
  console.log('Verified enabled cities',data)
}else if(action==='show'&&!ids.length){
  const response=await fetch(url)
  if(!response.ok)throw Error('HTTP '+response.status)
  console.log(await response.json())
}else throw Error('Use show, set CITY [CITY ...], or off')
