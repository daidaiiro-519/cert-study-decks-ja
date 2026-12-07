# usage: termfix.py in.html out.html old new
import sys,asyncio,re,json
from playwright.async_api import async_playwright
src,dst,old,new=sys.argv[1:5]
h=open(src).read()
n=h.count(old); h=h.replace(old,new); open(dst,'w').write(h)
print('replaced',n)
JS=r'''(w)=>{const res=[];let k=0;
document.querySelectorAll('svg text').forEach(t=>{ if(!t.textContent.includes(w)) return;
 const svg=t.ownerSVGElement; const b=t.getBBox(); const cx=b.x+b.width/2, cy=b.y+b.height/2;
 let best=null; svg.querySelectorAll('rect').forEach(r=>{const x=+r.getAttribute('x'),y=+r.getAttribute('y'),W=+r.getAttribute('width'),H=+r.getAttribute('height');
   if(!r.closest('defs')&&cx>x&&cx<x+W&&cy>y&&cy<y+H&&W<1200){ if(!best||W*H<best.W*best.H) best={x,y,W,H}; }});
 let avail = t.getAttribute('data-fit')? +t.getAttribute('data-fit') : null;
 if(best){ const anc=t.getAttribute('text-anchor')||'start'; const tx=+t.getAttribute('x');
   let a = anc==='middle'? 2*Math.min(tx-best.x,best.x+best.W-tx)-24 : (anc==='end'? tx-best.x-12 : best.x+best.W-tx-12);
   avail = avail? Math.min(avail,a): a; }
 if(avail && b.width>avail){ const fs=+t.getAttribute('font-size'); let nf=Math.max(24,Math.floor(fs*avail/b.width));
   t.setAttribute('font-size',nf); const b2=t.getBBox(); if(b2.width>avail){t.setAttribute('textLength',Math.floor(avail));t.setAttribute('lengthAdjust','spacingAndGlyphs');}
   t.setAttribute('data-tf',k); res.push([k,t.textContent,fs,nf,Math.round(b.width),Math.round(avail)]); }
 k++; });
 return res;}'''
async def main():
    global h
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='body,body *,svg text,svg tspan{font-family:\"DejaVu Sans\",\"Noto Sans CJK JP\",sans-serif !important}';document.head.append(s)})")
        await pg.goto('file://'+dst+'?export'); await pg.wait_for_timeout(2000)
        r=await pg.evaluate(JS,new)
        await b.close()
    # apply font changes back into source by order of occurrence of svg texts containing new
    adj={x[0]:x for x in r}
    out=[];k=0;pos=0
    for m in re.finditer(r'<text\b[^>]*>(?:(?!</text>).)*</text>',h,flags=re.S):
        txt=re.sub('<[^>]+>','',m.group(0))
        if new not in txt: continue
        if k in adj:
            _,_,fs,nf,w,av=adj[k]; s=m.group(0)
            s2=re.sub(r'font-size="[\d.]+"',f'font-size="{nf}"',s,count=1)
            if nf==24 and w*24/fs>av: s2=s2.replace('<text ',f'<text textLength="{av}" lengthAdjust="spacingAndGlyphs" ',1)
            out.append((m.start(),m.end(),s2))
        k+=1
    for a,e,s in reversed(out): h=h[:a]+s+h[e:]
    open(dst,'w').write(h)
    for x in r: print(json.dumps(x,ensure_ascii=False))
asyncio.run(main())
