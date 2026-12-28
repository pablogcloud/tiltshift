import assert from 'node:assert/strict'
import test from 'node:test'
import {surveyLinks} from '../../site/ui/survey-links.js'

const city=(id,ids,surveyOrigins)=>({id,places:ids.map(id=>({id})),
  ...(surveyOrigins?{surveyContext:true,surveyOrigins}:{})})
const cities=[
  city('boston',['custom-house']),
  city('washington-dc',['union-station','library']),
  city('london',['custom-house'],{'london-custom-house':['custom-house']}),
  city('los-angeles',['city-hall','union-station'],{'old-la':['union-station','city-hall']}),
  city('arlington-va',['pentagon'],{'washington-dc':['pentagon']})
]

test('the source region disambiguates duplicate landmark names in both directions',()=>{
  const links=surveyLinks(cities)
  assert.deepEqual(links.resolve('london-custom-house','custom-house'),{city:'london',place:'custom-house'})
  assert.equal(links.source('london','custom-house'),'london-custom-house')
  assert.equal(links.source('boston','custom-house'),'boston')
  assert.equal(links.resolve('old-la','union-station').city,'los-angeles')
  assert.equal(links.resolve('washington-dc','union-station').city,'washington-dc')
})

test('a retired city link keeps the original first place, not the new menu order',()=>{
  const links=surveyLinks(cities)
  assert.deepEqual(links.resolve('old-la'),{city:'los-angeles',place:'union-station'})
  assert.deepEqual(links.resolve('los-angeles'),{city:'los-angeles',place:undefined})
  assert.deepEqual(links.resolve(undefined,'city-hall'),{city:undefined,place:'city-hall'})
  assert.equal(links.source('los-angeles',''),'los-angeles')
})

test('borrowing a boundary landmark preserves the rest of the source city',()=>{
  const links=surveyLinks(cities)
  assert.equal(links.resolve('washington-dc').city,'washington-dc')
  assert.equal(links.resolve('washington-dc','pentagon').city,'arlington-va')
  assert.equal(links.source('arlington-va','pentagon'),'washington-dc')
  assert.equal(links.resolve('washington-dc','library').city,'washington-dc')
  // A misspelt place still opens the city in the link, not New York.
  assert.deepEqual(links.resolve('old-la','missing'),{city:'los-angeles',place:'union-station'})
  assert.equal(links.resolve('washington-dc','missing').city,'washington-dc')
})

test('only IDs in a survey can claim a source name',()=>{
  const links=surveyLinks([{...city('original',['old']),surveyOrigins:{other:['old']}},
    city('new-place',['visible'],{nonexistent:['missing']})])
  assert.equal(links.source('original','old'),'original')
  assert.equal(links.source('new-place','missing'),'new-place')
  assert.equal(links.resolve('nonexistent','missing').city,'nonexistent')
})

test('a deferred survey speaks for its original lots before the menu arrives',()=>{
  const deferred={...city('seattle',[],{'sports':['union-station'],'old-tower':['needle']}),later:'/later'}
  const links=surveyLinks([...cities,deferred])
  assert.deepEqual(links.resolve('sports'),{city:'seattle',place:'union-station'})
  assert.equal(links.resolve('sports','union-station').city,'seattle')
  assert.equal(links.resolve('old-tower','needle').city,'seattle')
  assert.equal(links.resolve('washington-dc','union-station').city,'washington-dc')
  deferred.places=[{id:'needle'},{id:'union-station'}]
  delete deferred.later
  assert.equal(links.source('seattle','union-station'),'sports')
  assert.equal(links.source('seattle','needle'),'old-tower')
  assert.deepEqual(links.resolve('sports'),{city:'seattle',place:'union-station'})
})

test('the delivered menu must confirm a deferred origin before it can supply credits',()=>{
  const deferred={...city('midtown',[],{campus:['missing','theatre']}),later:'/later'}
  const links=surveyLinks([deferred])
  assert.equal(links.resolve('campus','missing').city,'midtown')
  assert.equal(links.source('midtown','missing'),'midtown')
  deferred.places=[{id:'theatre'}]
  delete deferred.later
  assert.equal(links.source('midtown','missing'),'midtown')
  assert.equal(links.resolve('campus','missing').city,'campus')
  assert.deepEqual(links.resolve('campus'),{city:'midtown',place:'theatre'})
})

test('a terrain pack claims only its absorbed lots and preserves their public links',()=>{
  const region={...city('monterrey',['torre','plaza']),terrain:'terrain.bkh',
    absorbedLots:{'monterrey-torre':['torre'],'monterrey-missing':['missing']}}
  const links=surveyLinks([...cities,region])
  assert.deepEqual(links.resolve('monterrey-torre'),{city:'monterrey',place:'torre'})
  assert.equal(links.resolve('monterrey-torre','torre').city,'monterrey')
  assert.equal(links.source('monterrey','torre'),'monterrey-torre')
  assert.equal(links.source('monterrey','plaza'),'monterrey')
  assert.equal(links.resolve('monterrey-missing','missing').city,'monterrey-missing')
  assert.equal(links.resolve('another-torre','torre').city,'another-torre')
  assert.equal(links.resolve('london-custom-house','custom-house').city,'london')
  assert.equal(region.surveyContext,undefined)
})

test('a deferred terrain pack skips a duplicate lot but waits for its menu to confirm credit',()=>{
  const region={...city('monterrey',[]),terrain:'terrain.bkh',later:true,
    absorbedLots:{'monterrey-torre':['torre']}}
  const links=surveyLinks([region])
  assert.equal(links.resolve('monterrey-torre','torre').city,'monterrey')
  assert.equal(links.source('monterrey','torre'),'monterrey')
  region.places=[{id:'torre'}]
  delete region.later
  assert.equal(links.source('monterrey','torre'),'monterrey-torre')
})

test('the survey directory admits a terrain pack and keeps unrelated places',async()=>{
  const {addSurveys}=await import('../../site/ui/surveys.js')
  const original=city('lot',['tower','keep'])
  const region={...city('monterrey',['tower','plaza']),absorbedLots:{lot:['tower']}}
  const regions=[region,city('other',['station'],{station:['station']})]
  const output=addSurveys([original,city('station',['station'])],{regions})
  assert.deepEqual(output.map(c=>c.id),['lot','monterrey','other'])
  assert.deepEqual(original.places.map(p=>p.id),['keep'])
})
