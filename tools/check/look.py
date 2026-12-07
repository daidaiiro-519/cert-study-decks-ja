# usage: look.py file.html idx1,idx2,... out.png   (1-based slide indices; 2-col grid)
import sys,asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    f,ids,out=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+f+'?export'); await pg.wait_for_timeout(2500)
        sl=pg.locator('section.slide'); ims=[]
        for i in ids:
            pth=f'/tmp/aws2/_s{i}.png'; await sl.nth(i-1).screenshot(path=pth); ims.append(Image.open(pth))
        await b.close()
    w,h=ims[0].size; cols=2; rows=(len(ims)+1)//2
    G=Image.new('RGB',(w*cols,h*rows),'white')
    for k,im in enumerate(ims): G.paste(im,((k%cols)*w,(k//cols)*h))
    G=G.resize((G.width//2,G.height//2)); G.save(out)
asyncio.run(main())
