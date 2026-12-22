// Optional offline smoke test. Runs the local preview logic against a minimal document.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const path = require('node:path')
const base = path.resolve(__dirname, '../plugins/drdc/skills/admin/assets')
const html = fs.readFileSync(path.join(base, 'studio.html'), 'utf8')
const doc = new Map()
const events = {}
const document = {
  documentElement: {style:{setProperty(){}}},
  querySelector(q) {
    if (!doc.has(q)) doc.set(q,{open:false, showModal(){this.open=true}, close(){this.open=false}})
    return doc.get(q)
  },
  addEventListener(k,cb){events[k]=cb}
}
for (const id of ['catalog', 'preset']) {
  document.querySelector('#'+id).textContent=html.split('<script id="'+id+'" type="application/json">')[1].split('</script>')[0]
}
assert.deepEqual(JSON.parse(doc.get('#catalog').textContent),JSON.parse(fs.readFileSync(path.join(base,'profiles.json'),'utf8')))
const context = vm.createContext({
  assert, document, events, URL, crypto:require('node:crypto'),
  FormData: class extends Map {constructor(fields){super(Object.entries(fields))}},
  window:{scrollTo(){}}, clearTimeout(){},setTimeout(){},confirm(){return true}
})
vm.runInContext(html.split('<script>')[1].split('</script>')[0],context)
const check = vm.runInContext(`(async()=>{
  B.company = 'Fictional Store'
  for (const row of list) {
    choose(row.id)
    assert.equal(profile().id,row.id)
    assert.ok(app.innerHTML.includes('support@drdc.in'))
    assert.ok(app.innerHTML.includes('Fictional Store'))
    assert.ok(idata(row.records).length>0)
    for (const area of [...collections(),...B.features,'Settings']) {
      active=area
      assert.ok(section().length>0)
    }
    active='Overview'
  }
  choose('021')
  for(let i=0; i<5; i++) {
    events.submit({target:{id:'setupform'},preventDefault(){}})
  }
  assert.equal(isFull,true)
  assert.ok(modal.innerHTML.includes('/admin-multi-ventor'))
  modal.close()
  openSection('Pages')
  const save = async (id,title,stage)=>{
    edit('Pages',id)
    await $('#entry').onsubmit({target:{title,stage,a:'spring',body:'Example'},preventDefault(){}})
  }
  await save(null,'Spring',0)
  const id = idata('Pages').find(x=>x.title==='Spring').id
  const current = ()=>visible('Pages').find(x=>x.id===id)
  assert.ok(!current())
  await save(id,'Spring',3)
  assert.equal(current().title,'Spring')
  await save(id,'Summer',0)
  assert.equal(current().title,'Spring')
  const press = (op,val)=>events.click({target:{closest(){return {dataset:{op,val}}}}})
  press('restore','0')
  assert.equal(idata('Pages').find(x=>x.id===id).stage,0)
  press('hide','Pages|'+id)
  assert.ok(!current())
  press('unhide','Pages|'+id)
  assert.equal(current().title,'Spring')
  B.company='<Sample>'
  refresh()
  assert.ok(app.innerHTML.includes('&lt;Sample&gt;') && !app.innerHTML.includes('<Sample>'))
})()`,context)
check.then(()=>console.log('PASS studio logic, 100 profiles, 5 steps, draft, publish, revision, archive, restore and text escaping'))
     .catch(err=>{console.error(err);process.exitCode=1})
