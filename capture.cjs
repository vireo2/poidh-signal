const {chromium}=require('playwright'),assert=require('node:assert')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
 for(const width of [390,1440,320]){
 const p=await b.newPage({viewport:{width,height:width===1440?1000:844},deviceScaleFactor:width===390?2:1})
 const err=[];p.on('pageerror',e=>err.push(e))
 await p.goto(process.argv[2]);await p.waitForSelector('.bar',{timeout:12000})
 assert.equal(await p.locator('.tiles .on').count(),61)
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 if(width!==320)await p.screenshot({path:'output/playwright/'+width+'.png'})
 await p.getByText('Exclude December leader',{exact:true}).click()
 assert((await p.locator('#compare').innerText()).includes('30.7%'))
 for(const button of await p.locator('#metrics button').all()){await button.click();assert.equal(await p.locator('.bar').count(),12)}
 assert.equal(err.length,0);console.log('PASS',width)
 if(width===1440&&process.argv[3]==='og'){
 await p.setViewportSize({width:1200,height:630})
 await p.addStyleTag({content:'section:not(.hero),footer,.note{display:none}body{background:#f8f6ef}header{padding:27px 0} header b{font-size:30px} header small,.meta{font-size:16px}.hero{padding:42px 0;border:none}h1{font-size:78px}.hero>div:first-child p:not(.note){font-size:22px}'})
 await p.evaluate(()=>window.scrollTo(0,0));await p.screenshot({path:'docs/og.png'})
 }
 await p.close()
 }
 }finally{await b.close()}
})()
