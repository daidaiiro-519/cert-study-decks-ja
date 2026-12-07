import re,sys,json
d=sys.argv[1]
h=open(f'/tmp/aws2/{d}.merged.html').read()
secs=re.split(r'(?=<section[ >])',h)[1:]
st=lambda x:re.sub(r'\s+',' ',re.sub('<[^>]+>','',x)).strip()
out=[];n=0
for i,x in enumerate(secs,1):
    if re.search(r'class="[^"]*\bquiz\b',x):
        n+=1
        mq=re.search(r"<p class=\"q\">(.*?)</p>",x,re.S)
        if not mq: print("SKIP",i,re.search(r"<h2>(.*?)</h2>",x,re.S).group(1)[:60]); continue
        q=st(mq.group(1))
        opts=[st(o) for o in re.findall(r'<div class="opt[^"]*">(.*?)</div>',x,re.S)]
        part=re.search(r'data-part="([^"]*)"',x); 
        out.append({'n':n,'slide':i,'part':part.group(1) if part else '','q':q,'opts':opts})
json.dump(out,open(f'/tmp/aws2/{d}.quiz.json','w'),ensure_ascii=False,indent=0)
print(d,len(out))
for o in out: print(f"Q{o['n']} s{o['slide']} [{o['part']}] {o['q'][:150]} || "+' | '.join(x[:40] for x in o['opts']))
