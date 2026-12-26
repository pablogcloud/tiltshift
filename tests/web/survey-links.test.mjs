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
  assert.equal(links.resolve('old-la','missing').city,'old-la')
})

test('only IDs in a survey can claim a source name',()=>{
  const links=surveyLinks([{...city('original',['old']),surveyOrigins:{other:['old']}},
    city('new-place',['visible'],{nonexistent:['missing']})])
  assert.equal(links.source('original','old'),'original')
  assert.equal(links.source('new-place','missing'),'new-place')
  assert.equal(links.resolve('nonexistent','missing').city,'nonexistent')
})
