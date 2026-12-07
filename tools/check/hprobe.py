import sys,asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        if sys.argv[3]=='w': await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='body,body *,svg text,svg tspan{font-family:\"DejaVu Sans\",\"Noto Sans CJK JP\",sans-serif !important}';document.head.append(s)})")
        await pg.goto('file://'+sys.argv[1]+'?export'); await pg.wait_for_timeout(2500)
        print(await pg.evaluate('''n=>{const s=document.querySelectorAll('.slide')[n-1];const r=s.getBoundingClientRect();return [s.scrollHeight,s.clientHeight].concat([...s.querySelectorAll(':scope > *, :scope > * > *')].filter(e=>!e.closest('.notes')).map(e=>{const b=e.getBoundingClientRect();return e.tagName+'.'+e.className.toString().slice(0,20)+' '+Math.round(b.top-r.top)+'-'+Math.round(b.bottom-r.top)+' '+getComputedStyle(e).display})).join('\\n')}''',int(sys.argv[2])))
        await b.close()
asyncio.run(main())
