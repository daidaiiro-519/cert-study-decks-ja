import sys,asyncio,json
from playwright.async_api import async_playwright
CHECK='''(() => {const SAFE=40,issues=[];document.querySelectorAll('.slide').forEach((s,n)=>{const r=s.getBoundingClientRect();
const out=[...s.querySelectorAll('*:not(.chrome-label):not(.notes):not(.notes *):not(.bg):not(.bg *)')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&(b.left<r.left+SAFE||b.right>r.right-SAFE||b.top<r.top+SAFE||b.bottom>r.bottom-SAFE);});
const small=[...s.querySelectorAll('*:not(.notes):not(.notes *)')].filter(e=>!e.closest('svg')&&e.childNodes.length&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<24&&getComputedStyle(e).display!=='none'&&e.offsetParent!==null);
const cut=[...s.querySelectorAll('.opt,td,th,.callout,h2,p')].filter(e=>!e.closest('.notes')&&(e.scrollWidth>e.clientWidth+2));
if(out.length||small.length||cut.length||s.scrollHeight>s.clientHeight+2)issues.push({slide:n+1,slug:s.dataset.slug,overflow:out.length,small:small.length,cut:cut.length,sh:s.scrollHeight-s.clientHeight,ex:out.slice(0,2).map(e=>e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,30)).concat(small.slice(0,2).map(e=>'SMALL '+e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,30)))});});return issues;})()'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for f in sys.argv[1:]:
            for wide in (False,True):
                pg=await b.new_page(viewport={'width':1920,'height':1080})
                if wide: await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='body,body *,svg text,svg tspan{font-family:\"DejaVu Sans\",\"Noto Sans CJK JP\",sans-serif !important}';document.head.append(s)})")
                await pg.goto('file://'+f+'?export'); await pg.wait_for_timeout(2500)
                r=await pg.evaluate(CHECK)
                print(f.split('/')[-1],'wide' if wide else 'normal',len(r)); 
                for x in r[:12]: print('  ',json.dumps(x,ensure_ascii=False)[:300])
                await pg.close()
        await b.close()
asyncio.run(main())
