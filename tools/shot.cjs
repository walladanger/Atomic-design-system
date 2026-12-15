const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const P=process.argv[2],out=process.argv[3];const names=process.argv.slice(4);
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:900,height:600}});const errs=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('requestfailed',r=>errs.push('fail '+r.url()));
for(const th of ['light','dark'])for(const n of names){await pg.goto('file://'+P+'/components/'+n+'/preview.html');
await pg.evaluate(([css,th])=>{document.documentElement.dataset.theme=th;const s=document.createElement('style');s.textContent=css+`@font-face{font-family:Figtree;src:url(../../fonts/Figtree-var-latin.woff2);font-weight:300 900}@font-face{font-family:"DM Mono";src:url(../../fonts/DMMono-400-latin.woff2)}`;document.head.prepend(s)},[fs.readFileSync(P+'/components/bundle.css','utf8'),th]);
await pg.waitForTimeout(150);await pg.screenshot({path:`${out}/${n}-${th}.png`,fullPage:true});}
console.log(JSON.stringify(errs));await b.close()})();
