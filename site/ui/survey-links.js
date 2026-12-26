// A survey changes which pack draws a model. Shared URLs, share pictures and
// author history still use the original (region, place) pair. A place ID by
// itself is ambiguous, e.g. several cities have a "union-station".
export function surveyLinks(cities){
  const present=new Set(cities.map(c=>c.id)),forward=new Map(),back=new Map()
  for(const region of cities){
    if(!region.surveyContext||!region.surveyOrigins)continue
    const ids=new Set(region.places.map(p=>p.id)),sources=new Map()
    for(const [city,places] of Object.entries(region.surveyOrigins)){
      for(const place of places){
        if(!ids.has(place))continue
        if(!forward.has(city))forward.set(city,new Map())
        forward.get(city).set(place,region.id)
        sources.set(place,city)
      }
    }
    back.set(region.id,sources)
  }
  return {
    resolve(city,place){
      const entries=forward.get(city)
      // A source city can lend just one landmark and still have its own menu.
      // Fully retired regions retain their original menu order in the register.
      if(entries&&!place&&!present.has(city))place=entries.keys().next().value
      return {city:entries?.get(place)??city,place}
    },
    source:(city,place)=>back.get(city)?.get(place)??city
  }
}
