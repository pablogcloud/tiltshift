// City surveys live outside the pinned tile release. scripts/surveys.mjs
// writes surveys.json, with the address of each one's tiles.
export async function loadSurveys(priority='auto'){
  for(let attempt=0;attempt<2;attempt++){
    try{
      const r=await fetch('./ui/surveys.json',{priority,signal:AbortSignal.timeout(10000)})
      if(!r.ok)throw Error('City directory returned '+r.status)
      const list=await r.json()
      if(list.version!==1||!Array.isArray(list.regions))throw Error('Unsupported city directory')
      return list
    }catch(error){
      if(attempt)console.warn('Unable to load the city surveys.',error)
    }
  }
}

/** Add the surveys to a list of regions that the map may already be using. A
 * region that handed over all of its places leaves. One that lent a few keeps
 * the rest, also when its menu arrives later. */
export function addSurveys(cities,{retired=[],regions=[]}={}){
  const known=new Set(cities.map(c=>c.id)),fresh=regions.filter(r=>!known.has(r.id)),taken=new Map()
  for(const region of fresh)for(const [city,places] of Object.entries(region.surveyOrigins??region.absorbedLots)){
    if(!taken.has(city))taken.set(city,new Set())
    for(const id of places)taken.get(city).add(id)
  }
  const gone=new Set(retired)
  for(let i=cities.length-1;i>=0;i--){
    const city=cities[i],lent=taken.get(city.id)
    if(!lent)continue
    if(city.later){
      if(gone.has(city.id))cities.splice(i,1)
      else city.lent=lent
      continue
    }
    const places=city.places.filter(p=>!lent.has(p.id))
    // A model added since the survey was compiled keeps its region open.
    if(places.length)city.places=places
    else cities.splice(i,1)
  }
  cities.push(...fresh)
  return cities
}
