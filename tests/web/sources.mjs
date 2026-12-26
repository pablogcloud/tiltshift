import assert from 'node:assert/strict'
import {session} from '../engine.mjs'

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:390,height:844}})
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  // Distinct providers can link to the same license, even within one region.
  const license='https://creativecommons.org/licenses/by/4.0/'
  const credits=['Building outlines & roofs','Elevation estimates']
  await page.route('**/tiles/catalog.json',async route=>{
    const response=await route.fetch()
    const json=await response.json()
    const city=json.cities.find(c=>c.id==='new-york')
    for(const name of [...credits,credits[0]])city.attribution.push({name,href:license})
    await route.fulfill({response,json})
  })
  await page.goto(origin+'/map?city=new-york&light')
  const button=page.getByRole('button',{name:'Sources',exact:true})
  const names=page.locator('#credits span')
  await button.waitFor()
  assert.match(await names.innerText(),/OpenStreetMap.*OpenMapTiles/)
  assert.ok(await names.isVisible())
  await page.mouse.click(100,400)
  await names.waitFor({state:'hidden',timeout:1500})
  await button.click()
  const dialog=page.getByRole('dialog',{name:'Map sources'})
  await dialog.waitFor()
  assert.ok(await dialog.getByText('NYC Open Data',{exact:true}).isVisible())
  assert.ok(await dialog.getByText('USDOT/BTS',{exact:true}).isVisible())
  assert.ok(await dialog.locator('li').count()>=4)
  for(const name of credits){
    const link=dialog.getByRole('link',{name,exact:true})
    assert.equal(await link.count(),1,name)
    assert.equal(await link.getAttribute('href'),license)
  }
  await page.setViewportSize({width:320,height:300})
  const close=dialog.getByRole('button',{name:'Close map sources'})
  const top=(await close.boundingBox()).y
  const scrolled=await dialog.evaluate(node=>{
    node.scrollTop=node.scrollHeight
    return node.scrollTop
  })
  assert.ok(scrolled>0)
  assert.ok(Math.abs((await close.boundingBox()).y-top)<1)
  await page.keyboard.press('Escape')
  assert.ok(await button.evaluate(el=>el===document.activeElement))
  await page.setViewportSize({width:823,height:844})
  await names.waitFor()
  await button.click()
  await page.getByRole('button',{name:'Close map sources'}).click()
  assert.ok(!await dialog.isVisible())
  await page.setViewportSize({width:320,height:700})
  await page.reload()
  await button.waitFor()
  assert.ok(await names.isVisible())
  assert.ok((await page.locator('#credits').boundingBox()).x>=0)
  await names.waitFor({state:'hidden',timeout:8000})
  assert.ok(await button.isVisible())
  assert.deepEqual(errors,[])
  await page.close()
})
