// A survey changes which pack draws a model. Shared URLs, share pictures and
// author history still use the original (region, place) pair. A place ID by
// itself is ambiguous, e.g. several cities have a "union-station".
export function surveyLinks(cities){
  const present=new Set(cities.map(c=>c.id)),forward=new Map(),back=new Map()
  for(const region of cities){
    // Terrain packs can absorb standalone lots while keeping their native
    // ground and roads. Only facade surveys opt into the host context.
    const origins=region.surveyContext?region.surveyOrigins:region.absorbedLots
    if(!origins)continue
    // Compact openings include the origin register but can defer the menu.
    // Resolve the destination now, then validate IDs once its list arrives.
    let ids
    const survey={
      id:region.id,sources:new Map(),
      canOpen:place=>!!region.later||survey.has(place),
      has:place=>!region.later&&(ids??=new Set(region.places.map(p=>p.id))).has(place)
    }
    for(const [city,places] of Object.entries(origins)){
      for(const place of places){
        if(!forward.has(city))forward.set(city,new Map())
        forward.get(city).set(place,survey)
        survey.sources.set(place,city)
      }
    }
    back.set(region.id,survey)
  }
  return {
    resolve(city,place){
      const entries=forward.get(city)
      // A source city can lend just one landmark and still have its own menu.
      // Fully retired regions retain their original menu order in the register.
      // An unknown place in one opens there too, as it did in the original.
      if(entries&&!present.has(city)&&!entries.has(place))
        place=[...entries.keys()].find(id=>entries.get(id).canOpen(id))
      const survey=entries?.get(place)
      return {city:survey?.canOpen(place)?survey.id:city,place}
    },
    source(city,place){
      const survey=back.get(city)
      return survey?.has(place)?survey.sources.get(place)??city:city
    }
  }
}
