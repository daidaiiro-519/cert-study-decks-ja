"""usage: awspatch.py deck  -> /tmp/aws2/<deck>.final.html
reads /tmp/aws2/<deck>.merged.html, /tmp/aws2/<deck>.map.json, /tmp/aws2/spec/<deck>.py (ITEMS_Q, QUIZZES, JA overrides)"""
import json,re,sys,html,importlib.util
sys.path.insert(0,'/tmp/aws2'); from skel import skel
deck=sys.argv[1]
s=open(f'/tmp/aws2/{deck}.merged.html',encoding='utf-8').read()
mp={int(k):v for k,v in json.load(open(f'/tmp/aws2/{deck}.map.json')).items()}
spec_m=importlib.util.spec_from_file_location('sp',f'/tmp/aws2/spec/{deck}.py'); sp=importlib.util.module_from_spec(spec_m); spec_m.loader.exec_module(sp)
items,tnames=skel(deck)
JA=getattr(sp,'JA',{}); TJA=sp.TASKJA
for it in items:
    if it[1] in JA: it[2]=JA[it[1]]
    it.append([str(x) for x in sp.IQ[it[1]]])
assert set(sp.IQ)==set(it[1] for it in items),(set(sp.IQ)^set(it[1] for it in items))
head,*secs=re.split(r'(?=<section[ >])',s)
m=secs[-1].rfind('</section>'); tail=secs[-1][m+10:]; secs[-1]=secs[-1][:m+10]+'\n'
terms={}
for t,w in re.findall(r'<span class="tip" tabindex="0" data-tip="([^"]*)">([^<]+)</span>',s):
    terms.setdefault(html.unescape(w.strip()),html.unescape(t))
def tipify(text):
    used=set(); out=html.escape(text,quote=False)
    for w in sorted(terms,key=len,reverse=True):
        if len(w)<2 or w in used: continue
        ew=html.escape(w,quote=False)
        parts=re.split(r'(<[^>]+>.*?</span>)',out); done=False
        for k,p in enumerate(parts):
            if done or p.startswith('<'): continue
            idx=p.find(ew)
            if idx>=0:
                parts[k]=p[:idx]+f'<span class="tip" tabindex="0" data-tip="{html.escape(terms[w])}">{ew}</span>'+p[idx+len(ew):]; done=True; used.add(w)
        out=''.join(parts)
    return out
def partof(n):
    x=secs[n-1]; p=re.search(r'data-part="([^"]*)"',x); c=re.search(r'data-case="([^"]*)"',x)
    return (p.group(1) if p else ''), (c.group(1) if c else '')
def quiz_html(q):
    part,case=partof(q['after']); L='ABCD'
    opts=''.join(f'<div class="opt{" correct" if i==q["correct"] else ""}"><span class="l">{L[i]}</span><span>{tipify(o)}</span>{"<span class=\"mark step\">正解</span>" if i==q["correct"] else ""}</div>' for i,o in enumerate(q['opts']))
    e=html.escape(q['exp'])
    return f'''<section data-case="{case}" class="slide" data-slug="Q{q['id']}" data-section="確認問題" data-part="{part}">
    <h2>確認問題</h2>
    <div class="quiz">
      <p class="q">{tipify(q['q'])}</p>
      <div class="opts">{opts}</div>
      <p class="callout answer step">{html.escape(q['ans'])}</p>
    </div>
    <div class="explain"><b>解説</b>{e}</div>
    <aside class="notes">{e}</aside>
      <span class="tip more" tabindex="0" data-tip="解説：{e}">詳しく</span>
</section>
'''
QZ=sp.QUIZZES
for q in QZ:
    assert len(q['opts'])==4 and 0<=q['correct']<4, q['id']
    q['after']=mp[q['after']] if q.get('orig',True) else q['after']
ins={}
for q in QZ: ins.setdefault(q['after'],[]).append(q)
newsecs=[];newkeys=[]
for i,x in enumerate(secs,1):
    newsecs.append(x); newkeys.append(('old',i))
    for xs in getattr(sp,'EXTRA',[]):
        if xs['after']==i: newsecs.append(xs['html']); newkeys.append(('x',xs['id']))
    for q in ins.get(i,[]): newsecs.append(quiz_html(q)); newkeys.append(('new',q['id']))
qmap={}; qn=0
for k,(key,x) in enumerate(zip(newkeys,newsecs)):
    if re.search(r'class="[^"]*\bquiz\b',x):
        qn+=1; qmap[key]=qn
        x=re.sub(r'<h2>確認問題[^<]*</h2>',f'<h2>確認問題 {qn}</h2>',x,1)
        x=re.sub(r'data-section="確認問題[^"]*"',f'data-section="確認問題 {qn}"',x,1)
        newsecs[k]=x
oldq=[key for key in newkeys if key[0]=='old' and re.search(r'class="[^"]*\bquiz\b',secs[key[1]-1])]
oldqid={str(i+1):qmap[key] for i,key in enumerate(oldq)}
def qnum(qid): return oldqid[qid] if qid in oldqid else qmap[('new',qid)]
pos={key:i+1 for i,key in enumerate(newkeys)}
used_q=set()
for it in items:
    for x in it[5]: used_q.add(qnum(x))
# coverage slides, length-aware pagination
def lines(txt,size,width):
    w=sum(size*(1.0 if ord(c)>0x2E7F else 0.56) for c in txt); return max(1,int(w//width)+1)
TEXTW=1150; BUDGET=600
tasks=[]
for it in items:
    if it[0] not in tasks: tasks.append(it[0])
covsecs=[]; firstslide={}
for t in tasks:
    rows=[it for it in items if it[0]==t]
    hs=[(lines(r[3],24,TEXTW)+lines(r[2],24,TEXTW))*33+22 for r in rows]
    import math
    n=max(1,math.ceil(sum(hs)/BUDGET)); target=sum(hs)/n
    chunks=[[]]; hsum=0
    for r,h in zip(rows,hs):
        if chunks[-1] and (hsum+h>BUDGET or (hsum+h/2>target and len(chunks)<n)): chunks.append([]); hsum=0
        chunks[-1].append(r); hsum+=h
    firstslide[t]=(len(covsecs),len(chunks))
    for c,ch in enumerate(chunks):
        trs=''
        for (tt,iid,ja,en,sl,qs) in ch:
            assert sl and qs,(iid)
            sn='・'.join(str(pos[('old',mp[n])]) for n in sorted(set(sl),key=lambda n:mp[n]) if True)
            sn='・'.join(dict.fromkeys(sn.split('・')))
            xl=[str(pos[('x',x)]) for x in getattr(sp,'XSL',{}).get(iid,[])]
            if xl: sn='・'.join(sorted(dict.fromkeys(sn.split('・')+xl),key=int))
            qq='・'.join(f'<span style="white-space:nowrap">問{n}</span>' for n in sorted({qnum(x) for x in qs}))
            trs+=f'<tr><th>{iid}</th><td><span class="en">{html.escape(en)}</span><span class="ja">{html.escape(ja)}</span></td><td>{sn}</td><td>{qq}</td></tr>'
        nch=len(chunks); suf=f'・{c+1}/{nch}' if nch>1 else ''
        slug=f'cov{t}' if nch==1 else f'cov{t}-{c+1}'
        name=tnames[t]
        covsecs.append(f'''<section class="slide" data-slug="{slug}" data-section="シラバス対応表 ・ タスク {t}" data-part="まとめ">
    <h2>対応表 {t}{suf}：<span class="accent">{len(rows)}項目</span>すべてに説明と問題</h2>
    <table class="vs covtbl covitem"><thead><tr><th>項目</th><th>試験ガイドの項目（原文）と日本語の要点</th><th>スライド</th><th>確認問題</th></tr></thead><tbody>{trs}</tbody></table>
    <div class="explain"><b>解説</b>Task {t}: {html.escape(name)}（{html.escape(TJA[t])}）の項目を、試験ガイドの原文のまま並べ、説明したスライドの番号と、その項目を問う確認問題の番号を付けた表です。</div>
    <aside class="notes">Task {t} の項目ごとに、試験ガイドの原文、説明したスライド、確認問題の番号を並べた表です。</aside>
      <span class="tip more" tabindex="0" data-tip="解説：Task {t}: {html.escape(name)}（{html.escape(TJA[t])}）の項目を、試験ガイドの原文のまま並べ、説明したスライドの番号と、その項目を問う確認問題の番号を付けた表です。">詳しく</span>
</section>
''')
cov=sp.COVSLIDE
k=pos[('old',cov)]-1
total=len(items)
summ=f'''<section class="slide" data-slug="cov" data-section="シラバス対応表" data-part="まとめ">
    <h2>試験ガイドの<span class="accent">{total}項目</span>すべてに、説明と確認問題がある</h2>
    <table class="vs covtbl covsum"><thead><tr><th>タスク（試験ガイドの原文）</th><th>項目</th><th>確認問題</th><th>対応表</th></tr></thead><tbody>'''
for t in tasks:
    rows=[it for it in items if it[0]==t]
    qs=sorted({qnum(x) for it in rows for x in it[5]})
    summ+=f'<tr><th>Task {t}: {html.escape(tnames[t])}<span class="ja">{html.escape(TJA[t])}</span></th><td>{len(rows)}/{len(rows)}</td><td>{len(qs)} 問</td><td>{(str(k+2+firstslide[t][0])+"〜"+str(k+1+firstslide[t][0]+firstslide[t][1])) if firstslide[t][1]>2 else "・".join(str(k+2+firstslide[t][0]+c) for c in range(firstslide[t][1]))}</td></tr>'
summ+=f'''</tbody></table>
    <p class="caption">抜け 0件 ／ 全{total}項目 ／ 確認問題 {qn}問（出典：{html.escape(getattr(sp,'SRCSHORT',sp.SOURCE))}）</p>
    <div class="explain"><b>解説</b>試験ガイドのこの分野の {total} 項目の、どれにも説明のスライドと確認問題があることを確かめた表です。次のスライドから、タスクごとに、項目の原文と、スライド・確認問題の番号を載せます。</div>
    <aside class="notes">試験ガイドのこの分野の {total} 項目の、どれにも説明のスライドと確認問題があることを確かめた表です。</aside>
      <span class="tip more" tabindex="0" data-tip="解説：試験ガイドのこの分野の {total} 項目の、どれにも説明のスライドと確認問題があることを確かめた表です。次のスライドから、タスクごとに、項目の原文と、スライド・確認問題の番号を載せます。">詳しく</span>
</section>
'''
newsecs[k]=summ
newsecs[k+1:k+1]=covsecs
css='''
/* === Coverage by item (AWS, original wording) === */
.covitem{font-size:24px}
.covsum td,.covsum thead th{white-space:nowrap}\n.covsum tbody th{white-space:normal}
.covsum{table-layout:fixed;width:100%}
.covsum + p.caption{margin-top:0 !important}
.covsum th:nth-child(2),.covsum td:nth-child(2){width:100px}
.covsum th:nth-child(3),.covsum td:nth-child(3){width:120px}
.covsum th:nth-child(4),.covsum td:nth-child(4){width:150px}
.covsum td,.covsum th{padding-top:6px;padding-bottom:6px;vertical-align:top}
.covitem th:first-child{white-space:nowrap;width:120px}
.covitem th:nth-child(3),.covitem td:nth-child(3){width:230px;white-space:normal}
.covitem th:nth-child(4),.covitem td:nth-child(4){width:150px;white-space:normal}
.covitem td,.covitem th{padding-top:9px;padding-bottom:9px;vertical-align:top}
.covitem .en{display:block;font-size:24px;line-height:1.35}
.covitem .ja,.covtbl th .ja{display:block;font-size:24px;line-height:1.35;color:var(--muted);font-weight:400}
'''
head=head.replace('</style>',css+'</style>',1)
out=head+''.join(newsecs)+tail
open(f'/tmp/aws2/{deck}.final.html','w',encoding='utf-8').write(out)
print('slides',len(newsecs),'quizzes',qn,'items',total,'covslides',len(covsecs),'unused quizzes',sorted(set(range(1,qn+1))-used_q))
