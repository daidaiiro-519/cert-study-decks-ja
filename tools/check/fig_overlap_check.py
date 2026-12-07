import sys,asyncio,json
from playwright.async_api import async_playwright
JS=r'''
() => {
 const out=[];
 document.querySelectorAll('svg.proto').forEach((svg,si)=>{
  const T=[...svg.querySelectorAll('text')].filter(t=>t.textContent.trim()).map(t=>{const b=t.getBBox();return {s:t.textContent,x:b.x,y:b.y,w:b.width,h:b.height}});
  const R=[...svg.querySelectorAll('rect:not([data-deco])')].map(r=>({x:+r.getAttribute('x'),y:+r.getAttribute('y'),w:+r.getAttribute('width'),h:+r.getAttribute('height'),stroke:r.getAttribute('stroke')!=='none'}));
  const P=[...svg.querySelectorAll('path')].filter(p=>p.getAttribute('stroke')&&!p.closest('marker')&&!p.closest('g[transform]'));
  const ov=(a,b,m=0)=>a.x<b.x+b.w-m&&b.x<a.x+a.w-m&&a.y<b.y+b.h-m&&b.y<a.y+a.h-m;
  const inside=(a,b,m=0)=>a.x>=b.x+m&&a.y>=b.y+m&&a.x+a.w<=b.x+b.w-m&&a.y+a.h<=b.y+b.h-m;
  for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++) if(ov(T[i],T[j],2)) out.push([si,'text-text',T[i].s,T[j].s]);
  for(const t of T) for(const r of R){ if(r.w<1) continue; if(ov(t,r,1)&&!inside(t,r,4)) out.push([si,'text-rect',t.s,[r.x,r.y,r.w,r.h]]); }
  for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const a=R[i],b=R[j]; if(ov(a,b,1)&&!inside(a,b)&&!inside(b,a)) out.push([si,'rect-rect',[a.x,a.y,a.w,a.h],[b.x,b.y,b.w,b.h]]);}
  for(const p of P){const L=p.getTotalLength(); for(const t of T){ for(let k=0;k<=L;k+=4){const q=p.getPointAtLength(k); if(q.x>t.x-2&&q.x<t.x+t.w+2&&q.y>t.y-2&&q.y<t.y+t.h+2){out.push([si,'text-line',t.s,p.getAttribute('d').slice(0,40)]);break;}}}}
  const vb=svg.viewBox.baseVal; for(const t of T) if(t.x<0||t.y<0||t.x+t.w>vb.width||t.y+t.h>vb.height) out.push([si,'outside',t.s]);
 });
 return out;}
'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='body,body *,svg text,svg tspan{font-family:\"DejaVu Sans\",\"Noto Sans CJK JP\",sans-serif !important}';document.head.append(s)})")
        await pg.goto('file://'+sys.argv[1]+'?export'); await pg.wait_for_timeout(2000)
        r=await pg.evaluate(JS)
        for x in r: print(json.dumps(x,ensure_ascii=False))
        print('issues',len(r))
        await b.close()
asyncio.run(main())
