const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const [src,expr]=process.argv.slice(2);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+src+'?export');await p.waitForTimeout(1500);
console.log(JSON.stringify(await p.evaluate(expr),null,1));
await b.close();})();
