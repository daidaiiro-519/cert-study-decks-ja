"""図のホバーの説明、番号とケースの対応表、同じ番号の強調の、CSS と動き（scs_make.py が 1 本ごとに埋め込む）。
.svc[data-svc][data-role]  部品と枠の題。マウスを置く（スマホはタップする）と、#svcdata の [公式名, 説明, URL] と、この図での役目を出す
a.casenum・.numlist a・a.cref  ケースの番号。選ぶと、そのケースに移動する
[data-n]  流れの図とコードの番号。どれかにマウスを置くと、同じ番号だけが目立つ
[data-c]  全体の図の札、番号、右の一覧。どれかにマウスを置くと、同じケースの札と一覧の行が目立つ"""
CSS = '''/*scs-fig*/
.slide svg text{letter-spacing:.01em}
svg tspan.tip{text-decoration:underline dotted;text-decoration-color:var(--accent);text-decoration-thickness:2.5px;text-underline-offset:5px;cursor:help}svg .svc{cursor:help;outline:none}svg .svc .nm{text-decoration:underline dotted;text-decoration-color:rgba(35,47,62,.55);text-decoration-thickness:2px;text-underline-offset:4px}svg .svc:hover .nm,svg .svc:focus-visible .nm{text-decoration-color:var(--accent);text-decoration-style:solid}svg .casenum{cursor:pointer;outline:none;text-decoration:none!important}svg .casenum:hover,svg .casenum:focus-visible{filter:brightness(1.25) drop-shadow(0 0 3px rgba(0,0,0,.45))}
.svpop{max-width:460px}.svpop .svrole{display:block;margin:8px 0 0;padding:6px 10px;border-left:4px solid var(--accent);background:#F3F7F4}.svpop .svrole.now{border-color:#B42318;background:#FDF3F1}.svpop .svrole b{display:inline;font-size:inherit;margin:0}
a.cref{display:inline-block;padding:3px 14px;border:0!important;border-radius:999px;background:var(--accent);color:#fff!important;font-size:22px;line-height:1.35;font-weight:700;text-decoration:none!important;white-space:nowrap;vertical-align:.08em}a.cref:hover{filter:brightness(1.25)}
table.caselist th{white-space:nowrap}table.kw td.note{white-space:nowrap}
.slide .ep.withnum.withnum.withnum{display:flex;flex-direction:row!important;gap:24px!important;align-items:center;align-self:stretch;width:100%;max-width:1664px;margin:0;flex:1 1 0;min-height:0}
.slide .ep.withnum.withnum.withnum>svg{margin:0;flex:1 1 0!important;width:0!important;height:auto!important;align-self:stretch;max-height:770px}
.ep.withnum ol.numlist{flex:none;width:420px;margin:0;padding:0;list-style:none;display:grid;grid-template-columns:minmax(0,1fr);gap:9px}
ol.numlist::before{font-size:19px;line-height:1.35;font-weight:700;color:var(--text)}ol.numlist.now::before{content:"いまの問題と、直すケース（選ぶと移動します）"}ol.numlist.goal::before{content:"正しい設計と、学ぶケース（選ぶと移動します）"}
.ep.withnum ol.numlist li{margin:0;padding:0;font-size:20px;line-height:1.25}ol.numlist li::before{content:none!important}
ol.numlist a{display:flex;gap:10px;align-items:flex-start;color:var(--text)!important;text-decoration:none!important;border:0;border-radius:6px}ol.numlist a:hover,ol.numlist a.on{background:rgba(22,101,52,.12)}
ol.numlist b{flex:none;min-width:78px;height:25px;border-radius:12.5px;background:var(--accent);color:#fff;font-size:16px;line-height:25px;text-align:center}ol.numlist.now b{background:#B42318}
.ep.withnum ol.numlist.many{gap:5px}.ep.withnum ol.numlist.many li{font-size:18.5px;line-height:1.2}.ep.withnum ol.numlist.many b{min-width:74px;height:23px;line-height:23px;font-size:15px}
[data-n],svg .svc,.codewrap .line{transition:opacity .12s}svg.mech [data-n],.codewrap [data-n]{cursor:help;outline:none}
.lit [data-n]:not(.on),svg.lit .svc:not(.on),svg.lit path[marker-end]:not(.on){opacity:.2}.codewrap.lit .line:not(.on){opacity:.35}svg.lit path[data-n].on{stroke-width:4.6}
.withnum.hlc svg .svc:not(.on):not([data-svc^="f:"]),.withnum.hlc svg .casechip:not(:has(.on)),.withnum.hlc svg path[marker-end]{opacity:.22}.withnum.hlc svg .casenum:not(.on){opacity:.5}.withnum svg .casechip,.withnum svg .casenum{transition:opacity .12s}
.notes-list.sx::before{content:"左のコードの右端にある番号の説明";font-size:21px;line-height:1.3;font-weight:700;color:var(--muted)}
body.export .lit [data-n],body.export svg.lit .svc{opacity:1}
/*scs-fig-end*/
'''
JS = '''/*scs-fig*/(()=>{const S=JSON.parse(document.getElementById('svcdata').textContent),fine=matchMedia('(hover:hover)'),near=(e,q)=>e.target.closest&&e.target.closest(q),paper=()=>document.body.classList.contains('export');
const box=document.createElement('div');box.className='svpop';box.setAttribute('role','dialog');document.body.append(box);
let T=0,W=0,cur=null;const hide=()=>{clearTimeout(T);clearTimeout(W);box.classList.remove('on');cur=null;};
const add=(p,tag,t,c)=>{const e=document.createElement(tag);if(c)e.className=c;e.textContent=t;p.append(e);return e;};
const show=g=>{const d=S[g.dataset.svc];clearTimeout(T);if(!d||cur===g)return;cur=g;box.innerHTML='';add(box,'b',d[0]);add(box,'div',d[1]);
 (g.dataset.role||'').split('｜').filter(Boolean).forEach(l=>{const i=l.indexOf('：')+1,p=add(box,'p','','svrole'+(l.startsWith('いまの問題')?' now':''));add(p,'b',l.slice(0,i));p.append(l.slice(i));});
 if(d[2]){const a=add(box,'a','公式ページを開く ↗');a.href=d[2];a.target='_blank';a.rel='noopener';}
 place(g);};
const place=g=>{box.classList.add('on');const r=g.getBoundingClientRect(),w=box.offsetWidth,h=box.offsetHeight;let x=r.left+r.width/2-w/2;x=Math.max(8,Math.min(x,innerWidth-w-8));
 let y=r.bottom+6;if(y+h>innerHeight-8)y=r.top-h-6;if(y<8){y=Math.max(8,Math.min(r.top,innerHeight-h-8));x=r.right+w+8<innerWidth?r.right+6:Math.max(8,r.left-w-6);}box.style.left=x+'px';box.style.top=y+'px';};
const tell=a=>{const n=a.dataset.c;clearTimeout(T);if(cur===a)return;cur=a;box.innerHTML='';const t=(a.dataset.tip||'').split('：');add(box,'b',t[0]);add(box,'div',t.slice(1).join('：'));place(a);};
const cases=(e,ns)=>{const f=e&&e.closest('.withnum');document.querySelectorAll('.hlc').forEach(x=>{if(x!==f)x.classList.remove('hlc');});document.querySelectorAll('.numlist a.on').forEach(x=>x.classList.remove('on'));if(!f)return;
 f.classList.toggle('hlc',!!ns&&!e.closest('.svc'));if(ns)f.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',x.dataset.c.split(' ').some(v=>ns.includes(v))));};
const light=(e,n)=>{const f=e&&e.closest('svg.mech,.codewrap');document.querySelectorAll('.lit').forEach(x=>{if(x!==f)x.classList.remove('lit');});if(!f)return;f.classList.toggle('lit',!!n);
 if(n)f.querySelectorAll('[data-n],[data-ns]').forEach(x=>x.classList.toggle('on',x.dataset.n===n||(' '+(x.dataset.ns||'')+' ').includes(' '+n+' ')));};
const go=a=>{const h=a.getAttribute('href').slice(1),i=[...document.querySelectorAll('.slide')].findIndex(s=>s.dataset.anchor===h);hide();if(i>=0)window.__go(i);};
let at='';const xy=e=>e.clientX+','+e.clientY;                          // 番号を選んで移動した直後は、マウスを動かすまで、移った先の説明を出さない
document.addEventListener('mouseover',e=>{if(!fine.matches||paper()||at===xy(e))return;at='';const g=near(e,'.svc'),n=near(e,'[data-n]'),c=near(e,'.withnum [data-c]');clearTimeout(W);
 if(near(e,'.svpop')){clearTimeout(T);return;}if(g||near(e,'.casenum'))clearTimeout(T),W=setTimeout(()=>g?show(g):tell(near(e,'.casenum')),90);light(n,n&&n.dataset.n);cases(c,c&&c.dataset.c.split(' '));});
document.addEventListener('mouseout',e=>{if(fine.matches&&near(e,'.svc,.svpop,.casenum')){clearTimeout(T);clearTimeout(W);T=setTimeout(hide,250);}});
addEventListener('click',e=>{if(paper())return;at='';const c=near(e,'a.casenum,.numlist a,a.cref'),g=near(e,'.svc'),n=near(e,'[data-n]'),stop=()=>{e.preventDefault();e.stopImmediatePropagation();};
 if(c){stop();go(c);at=xy(e);return;}if(near(e,'.tip')){hide();return;}if(g){stop();show(g);return;}if(near(e,'.svpop')){e.stopPropagation();return;}
 if(n&&!fine.matches){stop();light(n,n.classList.contains('on')&&n.closest('.lit')?'':n.dataset.n);return;}
 if(box.classList.contains('on')&&!near(e,'.nav')){stop();hide();}},true);
document.addEventListener('focusin',e=>{const n=near(e,'.stepc');if(n&&n.matches(':focus-visible'))light(n,n.dataset.n);});
addEventListener('keydown',e=>{const a=document.activeElement,g=a&&a.closest&&a.closest('.svc,.casenum');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();e.stopImmediatePropagation();g.matches('.casenum')?go(g):show(g);return;}if(e.key==='Escape'||cur)hide();},true);
addEventListener('resize',hide);addEventListener('hashchange',hide);})();/*scs-fig-end*/'''
