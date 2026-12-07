import re,sys,glob,os,json
def txt(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h))
out={}
for f in sorted(glob.glob('/tmp/decks/*.html')):
    s=open(f,encoding='utf-8').read(); k=os.path.basename(f)[:-5]
    secs=re.split(r'(?=<section)',s)[1:]
    parts=[]
    for p in re.findall(r'data-part="([^"]*)"',s):
        if p not in parts: parts.append(p)
    vers=sorted(set(re.findall(r'(?:v|Version |版 ?)1\.[01]',s)))
    quiz=len(re.findall(r'class="[^"]*\bquiz\b',s))
    cov=[x for x in secs if 'シラバス対応表' in x or '対応表' in txt(x)[:400]]
    covt=txt(re.sub(r'<aside.*?</aside>','',cov[-1],flags=re.S))[:1500] if cov else ''
    d=dict(slides=len(secs),parts=parts,vers=vers,quiz=quiz,
      toc=bool(re.search(r'目次',s) and re.search(r"key===?'[tT]'|e\.key==='t'|toc",s)),
      tips=len(re.findall(r'class="tip"',s)), more=len(re.findall(r'tip more',s)),
      glossary='用語集' in s, cases=len(set(re.findall(r'data-case="([^"]*)"',s))),
      nocase=sum(1 for x in secs if 'data-case' not in x[:600]),
      grid104='104px' in s, datafit='data-fit' in s, compare=len(re.findall(r'今の姿',s)),
      svc='class="svc"' in s, aiicon=bool(re.search(r'ai-skill|icon-skill|ai_icons|#ic-skill|#skill"',s)),
      quizcol=('確認問題' in covt), covt=covt)
    out[k]=d
json.dump(out,open('/tmp/audit/probe.json','w'),ensure_ascii=False,indent=1)
for k,d in out.items():
    print(k,d['slides'],'quiz',d['quiz'],'vers',d['vers'],'toc',d['toc'],'tips',d['tips'],'more',d['more'],'gloss',d['glossary'],'cases',d['cases'],'nocase',d['nocase'],'grid',d['grid104'],'fit',d['datafit'],'cmp',d['compare'],'ai',d['aiicon'],'qcol',d['quizcol'])
