const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const [src,expr]=process.argv.slice(2);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.addInitScript(()=>document.addEventListener("DOMContentLoaded",()=>{const s=document.createElement("style");s.textContent="body,body *,svg text,svg tspan{font-family:\"DejaVu Sans\",\"Noto Sans CJK JP\",sans-serif !important}";document.head.append(s);}));await p.goto('file://'+src+'?export');await p.waitForTimeout(1500);
console.log(JSON.stringify(await p.evaluate(expr),null,1));
await b.close();})();
