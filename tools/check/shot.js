const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const [src,out,sel]=process.argv.slice(2);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+src+'?export');await p.waitForTimeout(1500);
const els=await p.$$('.slide');
const want=sel?sel.split(',').map(Number):null;
for(let i=0;i<els.length;i++){if(want&&!want.includes(i+1))continue;await els[i].screenshot({path:`${out}/${String(i+1).padStart(3,'0')}.png`});}
await b.close();})();
