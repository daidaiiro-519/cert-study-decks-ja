# usage: extract.py deck.html out.json  -> per episode svg: chrome, content bbox, cards for bare labels
import sys,asyncio,json
from playwright.async_api import async_playwright
JS=r'''
() => {
 const res=[];
 const secs=[...document.querySelectorAll('section.slide')];
 secs.forEach((sec,si)=>{ if(!sec.classList.contains('episode')) return;
  [...sec.querySelectorAll('.ep > svg')].forEach((svg,vi)=>{
   const inv=svg.getScreenCTM().inverse();
   svg.querySelectorAll('g[data-orig]').forEach(g=>g.setAttribute('transform',g.dataset.orig));
   const G=[...svg.querySelectorAll('g')];
   const frameOf=e=>{for(let n=e.parentNode;n&&n!==svg;n=n.parentNode){ if(n.tagName==='g'&&n.getAttribute('transform')) return n;} return G[0];};
   const bbTo=(e,root)=>{const b=e.tagName==='use'?{x:+e.getAttribute('x')||0,y:+e.getAttribute('y')||0,width:+e.getAttribute('width')||e.getBBox().width,height:+e.getAttribute('height')||e.getBBox().height}:e.getBBox(); let m=svg.createSVGMatrix(); for(let n=e;n&&n!==root&&n!==svg;n=n.parentNode){ if(n.transform&&n.transform.baseVal.numberOfItems){ m=n.transform.baseVal.consolidate().matrix.multiply(m);} }
     const pts=[[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]].map(([x,y])=>{const p=svg.createSVGPoint();p.x=x;p.y=y;return p.matrixTransform(m)});
     const xs=pts.map(p=>p.x),ys=pts.map(p=>p.y); return {x:Math.min(...xs),y:Math.min(...ys),w:Math.max(...xs)-Math.min(...xs),h:Math.max(...ys)-Math.min(...ys)};};
   const bb=e=>bbTo(e,svg);
   const vb=svg.viewBox.baseVal; const W=vb.width,H=vb.height;
   const all=[...svg.querySelectorAll('rect,text,use,path,circle,line,polygon,ellipse')].filter(e=>!e.closest('defs,marker,symbol'));
   // chrome: full-size bg rect + tag pill + its text
   const chrome=new Set();
   for(const e of all){ if(e.tagName==='rect'){const b=bb(e); if(b.w>=W*0.97&&b.h>=H*0.9) chrome.add(e);} }
   for(const e of all){ if(e.tagName==='text'&&/^[✕✓]/.test(e.textContent.trim())){chrome.add(e); const b=bb(e);
       for(const r of all) if(r.tagName==='rect'&&!chrome.has(r)){const q=bb(r); if(q.x<=b.x+2&&q.y<=b.y+2&&q.x+q.w>=b.x+b.w-2&&q.y+q.h>=b.y+b.h-2&&q.h<70) chrome.add(r);} } }
   const content=all.filter(e=>!chrome.has(e));
   const boxes=content.filter(e=>e.tagName==='rect').map(e=>({e,b:bb(e)})).filter(o=>o.b.w>24&&o.b.h>24&&o.b.w*o.b.h<W*H*0.3&&(o.e.getAttribute('fill')!=='none'||o.e.getAttribute('stroke')!=='none'));
   const inside=(a,b,m=1)=>a.x>=b.x-m&&a.y>=b.y-m&&a.x+a.w<=b.x+b.w+m&&a.y+a.h<=b.y+b.h+m;
   const texts=content.filter(e=>e.tagName==='text'&&e.textContent.trim()).map(e=>({e,b:bb(e),s:e.textContent.trim()}));
   const gicons=content.filter(e=>e.tagName==='use'&&/^#aws-g-/.test(e.getAttribute('href')||'')).map(e=>({e,b:bb(e)}));
   const icons=content.filter(e=>e.tagName==='use'&&/^#aws-(?!g-)/.test(e.getAttribute('href')||'')).map(e=>({e,b:bb(e),h:e.getAttribute('href')}));
   const glabel=t=>gicons.some(g=>{const my=t.b.y+t.b.h/2; return t.b.x>=g.b.x+g.b.w-6&&t.b.x<=g.b.x+g.b.w+24&&my>g.b.y-4&&my<g.b.y+g.b.h+4;});
   const bare=texts.filter(t=>!boxes.some(o=>inside(t.b,o.b))&&!glabel(t));
   const used=new Set(); const cards=[];
   for(const ic of icons){ const grp=[ic.b]; let bottom=ic.b.y+ic.b.h; const cx=ic.b.x+ic.b.w/2;
     const cand=texts.filter(t=>!used.has(t)&&!glabel(t)&&boxes.every(o=>!inside(t.b,o.b)||inside(ic.b,o.b,2))).sort((a,b)=>a.b.y-b.b.y);
     for(const t of cand){ if(t.b.y>=bottom-8&&t.b.y<=bottom+30&&t.b.x<=cx+4&&t.b.x+t.b.w>=cx-4&&Math.abs(t.b.x+t.b.w/2-cx)<40){grp.push(t.b);used.add(t);bottom=t.b.y+t.b.h;} }
     // label beside the icon (right side)
     if(grp.length===1){ let side=null; for(const t of cand){ if(used.has(t))continue; const my=t.b.y+t.b.h/2; if(t.b.x>=ic.b.x+ic.b.w-4&&t.b.x<=ic.b.x+ic.b.w+30&&my>ic.b.y&&my<ic.b.y+ic.b.h){grp.push(t.b);used.add(t);side=side||t;} }
       if(!side){ for(const t of cand){ if(used.has(t))continue; const my=t.b.y+t.b.h/2; const r=t.b.x+t.b.w; if(r<=ic.b.x+4&&r>=ic.b.x-30&&my>ic.b.y&&my<ic.b.y+ic.b.h){grp.push(t.b);used.add(t);side=side||t;} } if(side){ let bot=Math.max(...grp.slice(1).map(b=>b.y+b.h)); const R0=side.b.x+side.b.w; for(const t of cand){ if(used.has(t))continue; if(Math.abs(t.b.x+t.b.w-R0)<8&&t.b.y>=bot-6&&t.b.y<=bot+14){grp.push(t.b);used.add(t);bot=t.b.y+t.b.h;} } side=null; } }
       if(side){ let bot=Math.max(...grp.slice(1).map(b=>b.y+b.h)); for(const t of cand){ if(used.has(t))continue; if(Math.abs(t.b.x-side.b.x)<8&&t.b.y>=bot-6&&t.b.y<=bot+14){grp.push(t.b);used.add(t);bot=t.b.y+t.b.h;} } } }
     const fr=frameOf(ic.e); const els=[ic.e,...cand.filter(t=>used.has(t)&&grp.includes(t.b)).map(t=>t.e)]; const lb=els.map(x=>bbTo(x,fr));
     const x0=Math.min(...lb.map(b=>b.x)),y0=Math.min(...lb.map(b=>b.y)),x1=Math.max(...lb.map(b=>b.x+b.w)),y1=Math.max(...lb.map(b=>b.y+b.h));
     let c={x:x0-12,y:y0-10,w:x1-x0+24,h:y1-y0+20,kind:'icon',n:grp.length-1,g:G.indexOf(fr),_m:els,_f:fr};
     const zs=content.filter(e=>e.tagName==='rect'&&!chrome.has(e)).map(e=>({e,b:bb(e)})).filter(o=>o.b.w*o.b.h<W*H*0.25&&inside(ic.b,o.b,-1)&&o.b.w>ic.b.w+8).sort((a,b)=>a.b.w*a.b.h-b.b.w*b.b.h);
     if(zs.length){ const z=bbTo(zs[0].e,fr); const ins=4; const nx=Math.max(c.x,z.x+ins), ny=Math.max(c.y,z.y+ins), nx2=Math.min(c.x+c.w,z.x+z.w-ins), ny2=Math.min(c.y+c.h,z.y+z.h-ins); if(nx2-nx>20&&ny2-ny>20){c.x=nx;c.y=ny;c.w=nx2-nx;c.h=ny2-ny;} }
     cards.push(c);
   }
   // avoid texts / small rects that are not members of the card
   for(const c of cards){ if(!c._m) continue; const fr=c._f;
     const obs=[...texts.filter(t=>!c._m.includes(t.e)&&fr.contains(t.e)).map(t=>bbTo(t.e,fr)), ...content.filter(e=>e.tagName==='rect'&&!chrome.has(e)&&!c._m.includes(e)&&fr.contains(e)).map(e=>bbTo(e,fr)).filter(b=>b.h<100&&b.w>8&&b.w<400)];
     for(const o of obs){ const ox=Math.min(c.x+c.w,o.x+o.w)-Math.max(c.x,o.x), oy=Math.min(c.y+c.h,o.y+o.h)-Math.max(c.y,o.y); if(ox<=0||oy<=0) continue;
       if(o.x>=c.x&&o.y>=c.y&&o.x+o.w<=c.x+c.w&&o.y+o.h<=c.y+c.h) continue; // fully inside: leave
       const cands=[]; if(o.y+o.h-c.y<=16) cands.push(['t',o.y+o.h-c.y]); if(c.y+c.h-o.y<=16) cands.push(['b',c.y+c.h-o.y]); if(o.x+o.w-c.x<=18) cands.push(['l',o.x+o.w-c.x]); if(c.x+c.w-o.x<=18) cands.push(['r',c.x+c.w-o.x]);
       if(!cands.length) continue; cands.sort((a,b)=>a[1]-b[1]); const [sd,d]=cands[0]; const k=d+3; const sv={x:c.x,y:c.y,w:c.w,h:c.h};
       if(sd==='t'){c.y+=k;c.h-=k;} else if(sd==='b'){c.h-=k;} else if(sd==='l'){c.x+=k;c.w-=k;} else {c.w-=k;}
       const MB=c._m.map(e=>bbTo(e,fr)); if(MB.some(b=>b.x<c.x+2||b.y<c.y+2||b.x+b.w>c.x+c.w-2||b.y+b.h>c.y+c.h-2)){ Object.assign(c,sv); c._bad=(c._bad||[]).concat([[o.x|0,o.y|0,o.w|0,o.h|0]]); } } }
   for(const c of cards){ if(!c._m) continue; const fr=c._f;
     const big=content.filter(e=>e.tagName==='rect'&&!chrome.has(e)&&!c._m.includes(e)&&fr.contains(e)&&(e.getAttribute('stroke')||'none')!=='none').map(e=>bbTo(e,fr)).filter(b=>b.w*b.h<W*H*0.9);
     for(const o of big){ const ox=Math.min(c.x+c.w,o.x+o.w)-Math.max(c.x,o.x), oy=Math.min(c.y+c.h,o.y+o.h)-Math.max(c.y,o.y); if(ox<=0||oy<=0) continue;
       if(c.x>=o.x&&c.y>=o.y&&c.x+c.w<=o.x+o.w&&c.y+c.h<=o.y+o.h) continue; if(o.x>=c.x&&o.y>=c.y&&o.x+o.w<=c.x+c.w&&o.y+o.h<=c.y+c.h) continue;
       const R=o.x+o.w,B=o.y+o.h; const sv={x:c.x,y:c.y,w:c.w,h:c.h}; const MB=c._m.map(e=>bbTo(e,fr));
       if(c.x<R&&c.x+c.w>R&&c.x+c.w-R<=16&&ox>c.w*0.6){ c.w=R-3-c.x; }
       else if(c.x<o.x&&c.x+c.w>o.x&&o.x-c.x<=16&&ox>c.w*0.6){ const k=o.x+3-c.x; c.x+=k; c.w-=k; }
       if(c.y<B&&c.y+c.h>B&&c.y+c.h-B<=16&&oy>c.h*0.6){ c.h=B-3-c.y; }
       else if(c.y<o.y&&c.y+c.h>o.y&&o.y-c.y<=16&&oy>c.h*0.6){ const k=o.y+3-c.y; c.y+=k; c.h-=k; }
       if(c.x<o.x&&c.x+c.w>o.x&&c.x+c.w-o.x<=16&&ox<c.w*0.4){ c.w=o.x-3-c.x; }
       else if(c.x<R&&c.x+c.w>R&&R-c.x<=16&&ox<c.w*0.4){ const k=R+3-c.x; c.x+=k; c.w-=k; }
       if(c.y<o.y&&c.y+c.h>o.y&&c.y+c.h-o.y<=16&&oy<c.h*0.4){ c.h=o.y-3-c.y; }
       else if(c.y<B&&c.y+c.h>B&&B-c.y<=16&&oy<c.h*0.4){ const k=B+3-c.y; c.y+=k; c.h-=k; }
       if(MB.some(b=>b.x<c.x+2||b.y<c.y+2||b.x+b.w>c.x+c.w-2||b.y+b.h>c.y+c.h-2)) Object.assign(c,sv); } }
   for(const c of cards){ delete c._m; delete c._f; }
   const bad=cards.filter(c=>c._bad).map(c=>c._bad);
   // resolve small overlaps between cards in the same frame
   const IC=cards.filter(c=>!(c.kind==='icon'&&c.n===0));
   for(let i=0;i<IC.length;i++)for(let j=i+1;j<IC.length;j++){const a=IC[i],b=IC[j]; if(a.g!==b.g) continue;
     const ox=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x), oy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);
     if(ox<=0||oy<=0) continue;
     if(oy<=ox&&oy<16){ const [u,d]=a.y<b.y?[a,b]:[b,a]; const cut=oy/2+3; u.h-=cut; d.y+=cut; d.h-=cut; }
     else if(ox<16){ const [l,r]=a.x<b.x?[a,b]:[b,a]; const cut=ox/2+3; l.w-=cut; r.x+=cut; r.w-=cut; } }
   for(const t of bare) if(!used.has(t)&&!cards.some(c=>c.kind==='icon'&&c.n>0&&false)){const fr=frameOf(t.e); const q=bbTo(t.e,fr); cards.push({x:q.x-12,y:q.y-6,w:q.w+24,h:q.h+12,kind:'text',s:t.s,g:G.indexOf(fr)});}
   const toSvg=(c)=>{const fr=G[c.g]; let m=svg.createSVGMatrix(); for(let n=fr;n&&n!==svg;n=n.parentNode){ if(n.transform&&n.transform.baseVal.numberOfItems){ m=n.transform.baseVal.consolidate().matrix.multiply(m);} } const p=svg.createSVGPoint();p.x=c.x;p.y=c.y;const a=p.matrixTransform(m);const q=svg.createSVGPoint();q.x=c.x+c.w;q.y=c.y+c.h;const z=q.matrixTransform(m);return {x:a.x,y:a.y,w:z.x-a.x,h:z.y-a.y};};
   const allP=[...svg.querySelectorAll('path')]; const pfix=[];
   allP.forEach((p,pi)=>{ if(p.closest('defs,symbol,marker')) return; const d=p.getAttribute('d')||''; if(!/^\s*M[\d\s.,LHVMlhv-]*$/.test(d)||/[a-z]/.test(d.replace(/\s/g,''))) return;
     const toks=d.match(/[MLHV]|-?[\d.]+/g); const pts=[]; let cmd='M',i=0,cx=0,cy=0;
     while(i<toks.length){ if(/[MLHV]/.test(toks[i])){cmd=toks[i];i++;continue;} if(cmd==='M'||cmd==='L'){cx=+toks[i];cy=+toks[i+1];i+=2;} else if(cmd==='H'){cx=+toks[i];i++;} else {cy=+toks[i];i++;} pts.push([cx,cy,cmd==='M'&&pts.length>0]); }
     if(pts.length<2||pts.some((q,k)=>k>0&&q[2])) return;
     const fr=frameOf(p); const gi=G.indexOf(fr); const CC=cards.filter(c=>c.g===gi&&!(c.kind==='icon'&&c.n===0));
     const inC=(x,y)=>CC.find(c=>x>c.x+1&&x<c.x+c.w-1&&y>c.y+1&&y<c.y+c.h-1);
     let ch=false;
     const clip=(a,b,c,gap)=>{ // move a toward b until outside c
       const dx=b[0]-a[0],dy=b[1]-a[1]; let t=0; if(dx>0) t=Math.max(t,(c.x+c.w-a[0])/dx); if(dx<0) t=Math.max(t,(c.x-a[0])/dx); if(dy>0) t=Math.max(t,(c.y+c.h-a[1])/dy); if(dy<0) t=Math.max(t,(c.y-a[1])/dy);
       // choose the axis exit: smallest positive t that leaves the box
       let ts=[]; if(dx>0) ts.push((c.x+c.w-a[0])/dx); if(dx<0) ts.push((c.x-a[0])/dx); if(dy>0) ts.push((c.y+c.h-a[1])/dy); if(dy<0) ts.push((c.y-a[1])/dy); t=Math.min(...ts.filter(v=>v>0));
       const L=Math.hypot(dx,dy)||1; t=Math.min(1,t+gap/L); return [a[0]+dx*t,a[1]+dy*t];};
     let c0=inC(pts[0][0],pts[0][1]); if(c0&&inC(pts[1][0],pts[1][1])!==c0){ const q=clip(pts[0],pts[1],c0,2); pts[0]=[q[0],q[1]]; ch=true; }
     const n=pts.length-1; let c1=inC(pts[n][0],pts[n][1]); if(c1&&inC(pts[n-1][0],pts[n-1][1])!==c1){ const q=clip(pts[n],pts[n-1],c1,4); pts[n]=[q[0],q[1]]; ch=true; }
     if(ch) pfix.push([pi,d,'M'+pts.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join(' L')]);
   });
   const cb=content.filter(e=>e.tagName!=='text'||e.textContent.trim()).map(bb).filter(b=>b.w>0||b.h>0);
   for(const c of cards){ if(c.kind==='icon'&&c.n===0) continue; cb.push(toSvg(c)); }
   const box={x:Math.min(...cb.map(b=>b.x)),y:Math.min(...cb.map(b=>b.y))}; box.w=Math.max(...cb.map(b=>b.x+b.w))-box.x; box.h=Math.max(...cb.map(b=>b.y+b.h))-box.y;
   res.push({si,vi,cls:sec.className,W,H,box,cards,pfix,bad,nchrome:chrome.size,ntext:texts.length,nbare:bare.length});
  });});
 return res;}
'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+sys.argv[1]+'?export'); await pg.wait_for_timeout(2500)
        r=await pg.evaluate(JS)
        json.dump(r,open(sys.argv[2],'w'),ensure_ascii=False)
        print(len(r),'svgs; bare',sum(x['nbare'] for x in r),'texts',sum(x['ntext'] for x in r),'cards',sum(len(x['cards']) for x in r))
        await b.close()
asyncio.run(main())
