/*svc-hover*/(()=>{const S=JSON.parse(document.getElementById('svcdata').textContent),fine=matchMedia('(hover:hover)'),near=(e,q)=>e.target.closest&&e.target.closest(q),paper=()=>document.body.classList.contains('export');
const box=document.createElement('div');box.className='svpop';box.setAttribute('role','dialog');document.body.append(box);
let T=0,W=0,cur=null,at='';const xy=e=>e.clientX+','+e.clientY,hide=()=>{clearTimeout(T);clearTimeout(W);box.classList.remove('on');cur=null;};
const add=(p,tag,t,c)=>{const e=document.createElement(tag);if(c)e.className=c;e.textContent=t;p.append(e);return e;},line=(k,t,c)=>{const p=add(box,'p','',c);add(p,'b',k+'：');p.append(t);};
const place=g=>{box.classList.add('on');const r=g.getBoundingClientRect(),w=box.offsetWidth,h=box.offsetHeight;let x=r.left+r.width/2-w/2;x=Math.max(8,Math.min(x,innerWidth-w-8));
 let y=r.bottom+6;if(y+h>innerHeight-8)y=r.top-h-6;if(y<8){y=Math.max(8,Math.min(r.top,innerHeight-h-8));x=r.right+w+8<innerWidth?r.right+6:Math.max(8,r.left-w-6);}box.style.left=x+'px';box.style.top=y+'px';};
const show=g=>{const d=S[g.dataset.svc];clearTimeout(T);if(!d||cur===g)return;cur=g;box.innerHTML='';add(box,'b',d[0]);add(box,'div',d[1]);
 const[n,r,s]=(g.dataset.say||'').split('｜'),v=g.closest('svg'),now=v&&v.dataset.view==='now',c=(g.dataset.c||'').split(' ').filter(Boolean).map(x=>x.replace('-',' ケース')).map(x=>/ケース/.test(x)?x:'ケース'+x).join('・');
 if(n||r)line('この図では',n&&r?n+'（'+r+'）':n||r);if(s)line((now?'いまの問題':'直した後')+(c?'（'+c+'）':''),s,now?'now':'');
 (g.dataset.terms||'').split('｜').filter(Boolean).forEach(t=>{const i=t.indexOf('：');line(t.slice(0,i),t.slice(i+1),'term');});
 if(d[2]){const a=add(box,'a','公式ページを開く ↗');a.href=d[2];a.target='_blank';a.rel='noopener';}place(g);};
const tell=a=>{clearTimeout(T);if(cur===a)return;cur=a;box.innerHTML='';const t=(a.dataset.tip||'').split('：');add(box,'b',t[0]);add(box,'div',t.slice(1).join('：'));place(a);};
const cases=(e,ns)=>{const f=e&&e.closest('.withnum');document.querySelectorAll('.hlc').forEach(x=>{if(x!==f)x.classList.remove('hlc');});document.querySelectorAll('.numlist a.on').forEach(x=>x.classList.remove('on'));if(!f)return;
 f.classList.toggle('hlc',!!ns&&!e.closest('.svc,.pt'));if(ns)f.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',x.dataset.c.split(' ').some(v=>ns.includes(v))));};
const light=(e,n)=>{let f=e&&e.closest('svg');while(f&&f.parentElement.closest('svg'))f=f.parentElement.closest('svg');document.querySelectorAll('svg.lit').forEach(x=>{if(x!==f)x.classList.remove('lit');});if(!f)return;f.classList.toggle('lit',!!n);
 if(n)f.querySelectorAll('[data-n],[data-ns]').forEach(x=>x.classList.toggle('on',x.dataset.n===n||(' '+(x.dataset.ns||'')+' ').includes(' '+n+' ')));};
const go=a=>{const h=a.getAttribute('href').slice(1),i=[...document.querySelectorAll('.slide')].findIndex(s=>s.dataset.anchor===h);hide();if(i>=0&&window.__go)window.__go(i);else location.hash=h;};
document.addEventListener('mouseover',e=>{if(!fine.matches||paper()||at===xy(e))return;at='';const g=near(e,'.svc'),n=near(e,'svg [data-n]'),c=near(e,'.withnum [data-c]'),k=near(e,'a.casenum');clearTimeout(W);
 if(near(e,'.svpop')){clearTimeout(T);return;}if((g||k)&&!near(e,'.tip'))W=setTimeout(()=>k?tell(k):show(g),90);light(n,n&&n.dataset.n);cases(c,c&&c.dataset.c.split(' '));});
document.addEventListener('mouseout',e=>{if(fine.matches&&near(e,'.svc,.svpop,.casenum')){clearTimeout(T);clearTimeout(W);T=setTimeout(hide,250);}});
addEventListener('click',e=>{if(paper())return;at='';const c=near(e,'a.casenum,.numlist a'),g=near(e,'.svc'),n=near(e,'svg [data-n]'),stop=()=>{e.preventDefault();e.stopImmediatePropagation();};
 if(c){stop();go(c);at=xy(e);return;}if(near(e,'.tip')){hide();return;}if(g){stop();show(g);return;}if(near(e,'.svpop')){e.stopPropagation();return;}
 if(n&&!fine.matches){stop();light(n,n.classList.contains('on')&&n.closest('svg.lit')?'':n.dataset.n);return;}
 if(box.classList.contains('on')&&!near(e,'.nav')){stop();hide();}},true);
addEventListener('keydown',e=>{const a=document.activeElement,g=a&&a.closest&&a.closest('.svc,.casenum');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();e.stopImmediatePropagation();g.matches('.casenum')?go(g):show(g);return;}if(e.key==='Escape'||cur)hide();},true);
addEventListener('resize',hide);addEventListener('hashchange',hide);})();/*svc-hover-end*/
