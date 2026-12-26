// node shot.js <url> <out.png> : phone-width page screenshot without cookie banners
const {chromium}=require('playwright');(async()=>{const [,,u,o]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:480,height:800},deviceScaleFactor:2,locale:'en-US'});
await p.goto(u,{waitUntil:'networkidle',timeout:30000}).catch(()=>{});await p.waitForTimeout(2500);
await p.evaluate(()=>document.querySelectorAll('body *').forEach(e=>{if(getComputedStyle(e).position=='fixed'||/truste|cookie|consent|onetrust/i.test(e.id+' '+(e.getAttribute('class')||'')))e.style.setProperty('display','none','important')}));
await p.screenshot({path:o});console.log(p.url(),'|',await p.title());await b.close()})()
