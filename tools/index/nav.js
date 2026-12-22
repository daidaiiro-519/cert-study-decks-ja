/*nav2：目次・検索・ケース別・サービス別の表。デッキの中の索引は #deckindex、全デッキの索引は <meta name="deck-portal">*/
(()=>{const slides=[...document.querySelectorAll('.slide')],nav=document.querySelector('.nav');if(!nav||!window.__go)return;
const $=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;};
const D=JSON.parse(document.getElementById('deckindex').textContent),portal=document.querySelector('meta[name="deck-portal"]').content;
const btn=$('button','tocbtn','☰ 目次・検索');btn.setAttribute('aria-expanded','false');nav.prepend(btn);
const box=$('div','toc');box.setAttribute('role','dialog');box.setAttribute('aria-label','目次と検索');
const head=$('header'),x=$('button',null,'✕');x.setAttribute('aria-label','閉じる');
const q=$('input','tocq');q.type='search';q.placeholder='このデッキを検索（例：S3、暗号化）';q.setAttribute('aria-label','このデッキを検索');head.append(q,x);
const tabs=$('div','toctabs'),row=$('div','parts-row'),ol=$('ol'),foot=$('a','tocall','全デッキの索引を開く');foot.href=portal;
box.append(head,tabs,row,ol,foot);document.body.append(box);
const strip=e=>{const c=e.cloneNode(true);c.querySelectorAll('aside,.tip.more,script,style,.chrome-label,.parts').forEach(n=>n.remove());return c.textContent.replace(/\s+/g,' ').trim();};
const title=s=>{const h=s.querySelector('h1,h2');let t=(h?h.textContent:'').replace(/\s+/g,' ').trim();
 if(s.classList.contains('layout-section')){const p=s.querySelector('.sec p');t=(s.dataset.part||'')+'　'+t+(p?'　'+p.textContent.trim():'');}return t||s.dataset.section||'（無題）';};
const T=slides.map(title);let TXT=null;
const cur=()=>Math.max(0,slides.findIndex(s=>s.classList.contains('is-active')));
const jump=n=>{close();window.__go(n-1);};
const item=(n,label,cls,sub)=>{const li=$('li'),b=$('button',cls);const s=$('span','tt',label);if(sub)s.append($('small',null,sub));b.append($('span','tn',n),s);
 b.addEventListener('click',e=>{e.stopPropagation();jump(n);});li.append(b);if(n-1===cur())b.classList.add('cur');return li;};
const group=(label,href)=>{const li=$('li','tpart',label);if(href){const a=$('a','tx','ほかの試験でも見る');a.href=href;li.append(a);}ol.append(li);const b=$('button',null,label);
 b.addEventListener('click',e=>{e.stopPropagation();li.scrollIntoView({block:'start'});});row.append(b);};
const V={'ページ順':()=>{let last;slides.forEach((s,i)=>{const p=s.dataset.part||'';if(p&&p!==last)group(p);last=p;
  ol.append(item(i+1,T[i],s.classList.contains('layout-section')?'tsec':s.querySelector('.quiz')?'tq':''));});},
 'ケース別':()=>{let last;D.cases.forEach(c=>{if(c.task!==last)group('タスク '+c.task);last=c.task;
  ol.append(item(c.slide,'ケース'+c.n+'：'+c.title,'tsec','✕ '+c.wrong));
  c.pages.slice(1).forEach(p=>ol.append(item(p[0],p[2],'tin',p[1])));c.quiz.forEach(z=>ol.append(item(z[1],'確認問題 '+z[0],'tin tq')));});},
 'サービス別':()=>D.services.forEach(s=>{group(s.name,portal+'#s-'+s.id);s.cases.forEach(k=>{const c=D.cases[k];ol.append(item(c.slide,'ケース'+c.n+'：'+c.title,'','タスク '+c.task+' ・ ✕ '+c.wrong));});})};
let mode='ページ順';
const search=()=>{const w=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);TXT=TXT||slides.map(strip);let n=0;
 TXT.forEach((t,i)=>{const l=t.toLowerCase();if(!w.every(k=>l.includes(k)))return;n++;const at=l.indexOf(w[0]);
  ol.append(item(i+1,T[i],slides[i].querySelector('.quiz')?'tq':'',(at>24?'…':'')+t.slice(Math.max(0,at-24),at+56)+'…'));});
 ol.prepend($('li','tpart',n?n+' 枚に見つかりました':'見つかりません。全デッキの索引でも探せます'));};
const draw=()=>{ol.textContent='';row.textContent='';const s=!!q.value.trim();row.hidden=s;tabs.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',!s&&b.textContent===mode));s?search():V[mode]();ol.scrollTop=0;};
Object.keys(V).forEach(k=>{const b=$('button',null,k);b.addEventListener('click',e=>{e.stopPropagation();q.value='';mode=k;draw();});tabs.append(b);});
q.addEventListener('input',draw);
const open=f=>{draw();box.classList.add('on');btn.setAttribute('aria-expanded','true');const c=ol.querySelector('.cur');if(c)c.scrollIntoView({block:'center'});(f?q:c||q).focus({preventScroll:true});};
const close=()=>{box.classList.remove('on');btn.setAttribute('aria-expanded','false');};
btn.addEventListener('click',e=>{e.stopPropagation();box.classList.contains('on')?close():open(false);});x.addEventListener('click',e=>{e.stopPropagation();close();btn.focus();});
box.addEventListener('click',e=>e.stopPropagation());
document.addEventListener('click',e=>{if(box.classList.contains('on')&&!e.target.closest('.toc,.tocbtn')){e.stopPropagation();e.preventDefault();close();}},true);
addEventListener('keydown',e=>{if(box.classList.contains('on')){if(e.key==='Escape'){close();btn.focus();}e.stopPropagation();return;}
 if(e.metaKey||e.ctrlKey||document.body.classList.contains('export'))return;
 if(e.key==='t'||e.key==='T'){e.preventDefault();open(false);}else if(e.key==='/'){e.preventDefault();open(true);}},true);
})();
/*詳しく：右下のいつも同じ場所のボタンから開く、見出しつきの補足。中身は各スライドの <div class="detail" hidden>（なければ data-tip の文）*/
(()=>{const slides=[...document.querySelectorAll('.slide')],nav=document.querySelector('.nav');if(!nav||!window.__go)return;
const $=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;};
const D=JSON.parse(document.getElementById('deckindex').textContent),portal=document.querySelector('meta[name="deck-portal"]').content;
const btn=$('button','morebtn');btn.append($('i',null,'i'),'詳しく');btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-haspopup','dialog');nav.prepend(btn);document.body.classList.add('has-more');
const box=$('div','dpanel'),head=$('header'),h=$('b'),x=$('button',null,'✕'),body=$('div','dbody');box.setAttribute('role','dialog');box.setAttribute('aria-label','詳しく');x.setAttribute('aria-label','閉じる');
head.append(h,x);box.append(head,body);document.body.append(box);
const cur=()=>slides.find(s=>s.classList.contains('is-active'))||slides[0];
const fill=()=>{const s=cur(),d=s.querySelector('.detail'),t=s.querySelector('h1,h2'),m=s.querySelector('.tip.more');h.textContent=(t?t.textContent:s.dataset.section||'詳しく').replace(/\s+/g,' ').trim();body.textContent='';
 if(d){const c=d.cloneNode(true);c.hidden=false;c.removeAttribute('class');body.append(...c.childNodes);}
 else body.append($('p',null,((m&&m.dataset.tip)||'').replace(/^解説：/,'')));
 const n=slides.indexOf(s)+1,ks=D.cases.map((c,i)=>[c,i]).filter(([c])=>s.dataset.case&&c.pages.concat(c.quiz.map(q=>[q[1]])).some(p=>p[0]===n)).map(r=>r[1]);
 const sv=D.services.filter(v=>v.cases.some(k=>ks.includes(k)));
 if(sv.length){const p=$('p','dsv');p.append($('span',null,'サービス辞書で見る'));sv.forEach(v=>{const a=$('a',null,v.name);a.href=portal+'#s-'+v.id;p.append(a);});body.append(p);}body.scrollTop=0;};
const close=()=>{box.classList.remove('on');btn.setAttribute('aria-expanded','false');},open=()=>{fill();box.classList.add('on');btn.setAttribute('aria-expanded','true');x.focus({preventScroll:true});};
const on=()=>box.classList.contains('on');
btn.addEventListener('click',e=>{e.stopPropagation();on()?close():open();});x.addEventListener('click',e=>{e.stopPropagation();close();btn.focus();});box.addEventListener('click',e=>e.stopPropagation());
addEventListener('click',e=>{if(on()&&!e.target.closest('.dpanel,.nav')){e.stopPropagation();e.preventDefault();close();}},true);
new MutationObserver(()=>{if(on())fill();}).observe(document.querySelector('main')||document.body,{subtree:true,attributes:true,attributeFilter:['class']});
addEventListener('keydown',e=>{if(e.metaKey||e.ctrlKey||document.body.classList.contains('export')||e.target.closest('input'))return;
 if(e.key==='Escape'&&on()){e.stopPropagation();close();btn.focus();}else if(e.key==='i'||e.key==='I'){e.preventDefault();on()?close():open();}
 else if(on()&&e.target.closest('.dpanel')&&[' ','Enter','ArrowUp','ArrowDown','PageUp','PageDown'].includes(e.key))e.stopPropagation();},true);
})();
