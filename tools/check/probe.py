import sys,asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+sys.argv[1]+'?export'); await pg.wait_for_timeout(2500)
        print(await pg.evaluate(sys.argv[2]))
        await b.close()
asyncio.run(main())
