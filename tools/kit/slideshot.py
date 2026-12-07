# slideshot.py deck.html out.png n1 n2 ... : 4-up sheet of given 1-based slides (wide font)
import sys, os
from playwright.sync_api import sync_playwright
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; ns=[int(x) for x in sys.argv[3:]]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='body,body *,svg text,svg tspan{font-family:\"DejaVu Sans\",\"Noto Sans CJK JP\",sans-serif !important}';document.head.append(s);});")
    pg.goto('file://' + os.path.abspath(src) + '?export'); pg.wait_for_timeout(1500)
    sl = pg.query_selector_all('.slide'); fs=[]
    for n in ns:
        f='/tmp/ss_%d.png'%n; sl[n-1].screenshot(path=f); fs.append(f)
    b.close()
s = Image.new('RGB', (1920, 1080*((len(fs)+3)//4)), 'white')
for j, f in enumerate(fs):
    s.paste(Image.open(f).resize((960, 540)), ((j % 2) * 960, (j // 4)*1080 + ((j//2)%2) * 540))
s.save(out)
