# transform-aware overlap check for episode figures. usage: ck.py file.html [--all]
import sys,asyncio,json
from playwright.async_api import async_playwright
JS=r'''
(sel) => {
 const out=[];
 const secs=[...document.querySelectorAll('section.slide')];
 secs.forEach((sec,si)=>{ if(!sec.classList.contains('episode')) return;
 sec.querySelectorAll('.ep svg').forEach(svg=>{ if(svg.closest('defs')) return; if(svg.parentNode.closest('svg')) return;
  const bbTo=(e)=>{const b=e.getBBox(); let m=svg.createSVGMatrix(); for(let n=e;n&&n!==svg;n=n.parentNode){ if(n.transform&&n.transform.baseVal.numberOfItems){ m=n.transform.baseVal.consolidate().matrix.multiply(m);} }
     const pts=[[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]].map(([x,y])=>{const p=svg.createSVGPoint();p.x=x;p.y=y;return p.matrixTransform(m)});
     const xs=pts.map(p=>p.x),ys=pts.map(p=>p.y); return {x:Math.min(...xs),y:Math.min(...ys),w:Math.max(...xs)-Math.min(...xs),h:Math.max(...ys)-Math.min(...ys),m};};
  const T=[...svg.querySelectorAll('text')].filter(t=>t.textContent.trim()&&!t.closest('defs,symbol,marker')).map(t=>({s:t.textContent.trim(),...bbTo(t)}));
  const Rr=[...svg.querySelectorAll('rect')].filter(r=>!r.closest('defs,symbol,marker')&&!r.hasAttribute('data-deco')&&(r.getAttribute('fill')!=='none'||r.getAttribute('stroke')!=='none')).map(r=>({...bbTo(r),card:r.hasAttribute('data-card'),dash:r.hasAttribute('stroke-dasharray')}));
  const ov=(a,b,m=0)=>a.x<b.x+b.w-m&&b.x<a.x+a.w-m&&a.y<b.y+b.h-m&&b.y<a.y+a.h-m;
  const inside=(a,b,m=0)=>a.x>=b.x+m-0.5&&a.y>=b.y+m-0.5&&a.x+a.w<=b.x+b.w-m+0.5&&a.y+a.h<=b.y+b.h-m+0.5;
  for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++) if(ov(T[i],T[j],2)) out.push([si+1,'text-text',T[i].s,T[j].s]);
  for(const t of T) for(const r of Rr){ if(r.w<8||r.h<8) continue; if(ov(t,r,2)&&!inside(t,r,1)) out.push([si+1,'text-rect',t.s,[r.x|0,r.y|0,r.w|0,r.h|0]]); }
  if(sel) for(let i=0;i<Rr.length;i++)for(let j=i+1;j<Rr.length;j++){const a=Rr[i],b=Rr[j]; if(!(a.card||b.card)) continue; if(ov(a,b,2)&&!inside(a,b)&&!inside(b,a)) out.push([si+1,'card-rect',[a.x|0,a.y|0,a.w|0,a.h|0],[b.x|0,b.y|0,b.w|0,b.h|0]]);}
  const P=[...svg.querySelectorAll('path,line')].filter(p=>p.getAttribute('stroke')&&p.getAttribute('stroke')!=='none'&&!p.closest('defs,symbol,marker')&&!p.hasAttribute('data-deco'));
  for(const p of P){ let m=svg.createSVGMatrix(); for(let n=p;n&&n!==svg;n=n.parentNode){ if(n.transform&&n.transform.baseVal.numberOfItems){ m=n.transform.baseVal.consolidate().matrix.multiply(m);} }
    const L=p.getTotalLength?p.getTotalLength():0; const TE=[...svg.querySelectorAll('text')].filter(t=>t.textContent.trim()&&!t.closest('defs,symbol,marker')); const RE=[...svg.querySelectorAll('rect')].filter(r=>!r.closest('defs,symbol,marker')&&r.getAttribute('fill')&&r.getAttribute('fill')!=='none');
    for(const [ti,t] of T.entries()){ const covered=RE.some(r=>{const q=bbTo(r); return t.x>=q.x-1&&t.y>=q.y-1&&t.x+t.w<=q.x+q.w+1&&t.y+t.h<=q.y+q.h+1&&(p.compareDocumentPosition(r)&Node.DOCUMENT_POSITION_FOLLOWING);}); if(covered) continue; for(let k=0;k<=L;k+=4){const q0=p.getPointAtLength(k);const q=q0.matrixTransform(m); if(q.x>t.x+1&&q.x<t.x+t.w-1&&q.y>t.y+2&&q.y<t.y+t.h-2){out.push([si+1,'text-line',t.s]);break;}}}}
  const vb=svg.viewBox.baseVal; for(const t of T) if(t.x<-1||t.y<-1||t.x+t.w>vb.width+1||t.y+t.h>vb.height+1) out.push([si+1,'outside',t.s]);
  // bare: text not inside any rect (excluding full-panel/stage rects >= 60% of svg area)
  const GI=[...svg.querySelectorAll('use')].filter(u=>/^#aws-g-/.test(u.getAttribute('href')||'')).map(bbTo);
  for(const t of T){ const my=t.y+t.h/2; if(GI.some(g=>t.x>=g.x+g.w-6&&t.x<=g.x+g.w+24&&my>g.y-4&&my<g.y+g.h+4)) continue; const ok=Rr.some(r=>r.w*r.h<vb.width*vb.height*0.3&&inside(t,r)); if(!ok) out.push([si+1,'bare',t.s]); }
 });});
 return out;}
'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+sys.argv[1]+'?export'); await pg.wait_for_timeout(2500)
        r=await pg.evaluate(JS,'--rr' in sys.argv)
        import collections
        for x in r: print(json.dumps(x,ensure_ascii=False))
        print('issues',len(r),dict(collections.Counter(x[1] for x in r)))
        await b.close()
asyncio.run(main())
