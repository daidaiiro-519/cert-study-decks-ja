import json,re,sys
k=sys.argv[1]
rows=json.load(open(f'/tmp/audit/{k}.idx.json')); items=json.load(open(f'/tmp/audit/items/{k}.json'))
qn={r['n']:i+1 for i,r in enumerate([r for r in rows if r['quiz']])}
res=[]
for t,label,kw in items:
    inpart=[r for r in rows if r['part'].startswith(t+' ') or r['part']==t]
    pool=inpart or rows
    sl=[r['n'] for r in pool if not r['quiz'] and re.search(kw,r['body']+' '+r['notes']) and not r['h'].startswith(('用語集','シラバス'))]
    qs=[qn[r['n']] for r in pool if r['quiz'] and re.search(kw,r['body']+' '+r['notes'])]
    res.append(dict(task=t,label=label,slides=sl,quiz=qs))
    flag='' if sl and qs else '  <<< ' + ('NO SLIDE ' if not sl else '')+('NO QUIZ' if not qs else '')
    print(t,label[:34],'|',sl[:10],'| Q',qs,flag)
json.dump(res,open(f'/tmp/audit/{k}.cov.json','w'),ensure_ascii=False)
