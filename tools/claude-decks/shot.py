import sys,asyncio,json
from playwright.async_api import async_playwright
f=sys.argv[1]; slugs=sys.argv[2].split(','); out=sys.argv[3]
CHECK='''(() => {const SAFE=40,issues=[];document.querySelectorAll('.slide').forEach((s,n)=>{const r=s.getBoundingClientRect();
const out=[...s.querySelectorAll('*:not(.chrome-label):not(.notes):not(.notes *):not(.bg):not(.bg *)')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&(b.left<r.left+SAFE||b.right>r.right-SAFE||b.top<r.top+SAFE||b.bottom>r.bottom-SAFE);});
const small=[...s.querySelectorAll('*:not(.notes):not(.notes *)')].filter(e=>e.childNodes.length&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<24&&getComputedStyle(e).display!=='none');
const cut=[...s.querySelectorAll('.opt,td,th,.callout,h2,p')].filter(e=>!e.closest('.notes')&&(e.scrollWidth>e.clientWidth+2));
if(out.length||small.length||cut.length||s.scrollHeight>s.clientHeight)issues.push({slide:n+1,slug:s.dataset.slug,overflow:out.length,small:small.length,cut:cut.length,ex:out.slice(0,2).map(e=>e.className+':'+(e.textContent||'').slice(0,20))});});return issues;})()'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        if len(sys.argv)>4: await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='body,body *,svg text,svg tspan{font-family:\"DejaVu Sans\",\"Noto Sans CJK JP\",sans-serif !important}';document.head.append(s)})")
        await pg.goto('file://'+f+'?export'); await pg.wait_for_timeout(2500)
        print(json.dumps(await pg.evaluate(CHECK),ensure_ascii=False)[:3000])
        for sl in slugs:
            el=pg.locator(f'section[data-slug="{sl}"]').first
            await el.screenshot(path=f'{out}/{sl}.png')
        await b.close()
asyncio.run(main())
