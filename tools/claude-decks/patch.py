"""Insert new quizzes and an item->slide->quiz coverage table into a deck.
usage: patch.py <deck> <spec.json> <out.html>
spec: {"quizzes":[{"id":"A","after":19,"case":..., "q":..., "opts":[...], "correct":0, "ans":..., "exp":...}],
       "items":[[task,label,en,[slides],[quizIds]]], "tasknames":{task:name}, "covtitle_n": int}
"""
import json,re,sys,html
deck,specf,outf=sys.argv[1:4]
s=open(f'/tmp/decks/{deck}.html',encoding='utf-8').read()
spec=json.load(open(specf,encoding='utf-8'))
head,*secs=re.split(r'(?=<section[ >])',s)
# last section carries trailing html after </section>
tail=''
m=secs[-1].rfind('</section>'); tail=secs[-1][m+10:]; secs[-1]=secs[-1][:m+10]
for i,x in enumerate(secs):
    if not x.rstrip().endswith('</section>'):
        j=x.rfind('</section>'); secs[i]=x[:j+10]+'\n'; 
# term dictionary from existing tips
terms={}
for t,w in re.findall(r'<span class="tip" tabindex="0" data-tip="([^"]*)">([^<]+)</span>',s):
    terms.setdefault(html.unescape(w.strip()),html.unescape(t))
def tipify(text):
    used=set(); out=html.escape(text,quote=False)
    for w in sorted(terms,key=len,reverse=True):
        if len(w)<2 or w in used: continue
        ew=html.escape(w,quote=False)
        # replace first occurrence outside tags
        parts=re.split(r'(<[^>]+>.*?</span>)',out)
        done=False
        for k,p in enumerate(parts):
            if done or p.startswith('<'): continue
            idx=p.find(ew)
            if idx>=0:
                parts[k]=p[:idx]+f'<span class="tip" tabindex="0" data-tip="{html.escape(terms[w])}">{ew}</span>'+p[idx+len(ew):]
                done=True; used.add(w)
        out=''.join(parts)
    return out
def partof(n):
    x=secs[n-1]; p=re.search(r'data-part="([^"]*)"',x); c=re.search(r'data-case="([^"]*)"',x)
    return p.group(1), (c.group(1) if c else '')
def quiz_html(q):
    part,case=partof(q['after'])
    case=q.get('case',case)
    L='ABCD'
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
# old slide numbers -> keys
keys=[('old',i+1) for i in range(len(secs))]
blocks=list(secs)
ins={}
for q in spec['quizzes']: ins.setdefault(q['after'],[]).append(q)
newsecs=[];newkeys=[]
for i,x in enumerate(secs,1):
    newsecs.append(x); newkeys.append(('old',i))
    for q in ins.get(i,[]):
        newsecs.append(quiz_html(q)); newkeys.append(('new',q['id']))
# quiz numbering
qmap={}; qn=0
for k,(key,x) in enumerate(zip(newkeys,newsecs)):
    if re.search(r'class="[^"]*\bquiz\b',x):
        qn+=1
        if key[0]=='old':
            # old quiz id = its old order number
            pass
        qmap[key]=qn
        x=re.sub(r'<h2>確認問題[^<]*</h2>',f'<h2>確認問題 {qn}</h2>',x,1)
        x=re.sub(r'data-section="確認問題[^"]*"',f'data-section="確認問題 {qn}"',x,1)
        newsecs[k]=x
oldq=[key for key in newkeys if key[0]=='old' and re.search(r'class="[^"]*\bquiz\b',secs[key[1]-1])]
oldqid={str(i+1):qmap[key] for i,key in enumerate(oldq)}
def qnum(qid): return oldqid[qid] if qid in oldqid else qmap[('new',qid)]
pos={key:i+1 for i,key in enumerate(newkeys)}
# coverage slides
cov_old=spec['covslide']
tasks=[]
for it in spec['items']:
    if it[0] not in tasks: tasks.append(it[0])
covsecs=[]
total=len(spec['items']); nt=len(tasks)
firstslide={}
MAXR=8
for t in tasks:
    allrows=[it for it in spec['items'] if it[0]==t]
    nch=(len(allrows)+MAXR-1)//MAXR
    per=(len(allrows)+nch-1)//nch
    firstslide[t]=(len(covsecs),nch)
    for c in range(nch):
        rows=allrows[c*per:(c+1)*per]
        trs=''
        for j,(tt,label,en,sl,qs) in enumerate(rows,1+c*per):
            assert sl and qs, (tt,label)
            sn='・'.join(str(pos[('old',n)]) for n in sl)
            qq='・'.join(f'問{qnum(str(x))}' for x in qs)
            trs+=f'<tr><th><span class="tip" tabindex="0" data-tip="試験ガイドの項目（英語の要約）：{html.escape(en)}">{t}-{j}</span></th><td>{html.escape(label)}</td><td>{sn}</td><td>{qq}</td></tr>'
        name=spec['tasknames'][t]
        suf=f'（{c+1}/{nch}）' if nch>1 else ''
        slug=f'cov{t}' if nch==1 else f'cov{t}-{c+1}'
        covsecs.append(f'''<section class="slide" data-slug="{slug}" data-section="シラバス対応表 ・ タスク {t}" data-part="まとめ">
    <h2>対応表 {t}{suf}：<span class="accent">{len(allrows)}項目</span>すべてに説明と問題</h2>
    <table class="vs covtbl covitem"><thead><tr><th>項目</th><th>試験ガイドの項目（要約）</th><th>スライド</th><th>確認問題</th></tr></thead><tbody>{trs}</tbody></table>
    <div class="explain"><b>解説</b>タスク {t}（{html.escape(name)}）の項目ごとに、説明したスライドの番号と、その項目を問う確認問題の番号です。項目の番号にさわると、試験ガイドの項目の英語の要約が出ます。</div>
    <aside class="notes">タスク {t}（{html.escape(name)}）の項目ごとに、説明したスライドと確認問題の番号を並べた表です。</aside>
      <span class="tip more" tabindex="0" data-tip="解説：タスク {t}（{html.escape(name)}）の項目ごとに、説明したスライドと確認問題の番号を並べた表です。項目の番号にさわると、試験ガイドの項目の英語の要約が出ます。">詳しく</span>
</section>
''')
# summary slide: replace old coverage slide content
k=pos[('old',cov_old)]-1
nq=qn
summ=f'''<section class="slide" data-slug="cov" data-section="シラバス対応表" data-part="まとめ">
    <h2>シラバスの<span class="accent">{total}項目</span>すべてに、説明と確認問題がある</h2>
    <table class="vs covtbl"><thead><tr><th>タスク</th><th>項目</th><th>確認問題</th><th>項目ごとの表</th></tr></thead><tbody>'''
for i,t in enumerate(tasks):
    rows=[it for it in spec['items'] if it[0]==t]
    qs=sorted({qnum(str(x)) for it in rows for x in it[4]})
    summ+=f'<tr><th>{t} {html.escape(spec["tasknames"][t])}</th><td>{len(rows)} / {len(rows)} 項目</td><td>{len(qs)} 問</td><td>{'・'.join(str(k+2+firstslide[t][0]+c) for c in range(firstslide[t][1]))}</td></tr>'
summ+=f'''</tbody></table>
    <div class="explain"><b>解説</b>試験ガイドのこの分野の {total} 項目の、どれにも説明のスライドと確認問題があることを確かめた表です。次のスライドから、タスクごとに項目単位の対応を載せます。</div>
    <aside class="notes">試験ガイドのこの分野の {total} 項目の、どれにも説明のスライドと確認問題があることを確かめた表です。次のスライドから、タスクごとに項目単位の対応を載せます。</aside>
      <span class="tip more" tabindex="0" data-tip="解説：試験ガイドのこの分野の {total} 項目の、どれにも説明のスライドと確認問題があることを確かめた表です。次のスライドから、タスクごとに項目単位の対応を載せます。">詳しく</span>
</section>
'''
newsecs[k]=summ
newsecs[k+1:k+1]=covsecs
# small css for the item table
css='''
/* === Coverage by item === */
.covitem{font-size:26px}
.covitem th:first-child{white-space:nowrap;width:110px}
.covitem td:nth-child(3),.covitem td:nth-child(4){white-space:nowrap}
.covitem td,.covitem th{padding-top:10px;padding-bottom:10px}
'''
head=head.replace('</style>',css+'</style>',1)
out=head+''.join(newsecs)+tail
open(outf,'w',encoding='utf-8').write(out)
print('slides',len(newsecs),'quizzes',qn)
