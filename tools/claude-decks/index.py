import re,sys,json
def txt(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h)).strip()
k=sys.argv[1]
s=open(f'/tmp/decks/{k}.html',encoding='utf-8').read()
secs=re.split(r'(?=<section)',s)[1:]
rows=[]
for i,x in enumerate(secs,1):
    x=x.split('</section>')[0]
    notes=' '.join(re.findall(r'<aside class="notes">(.*?)</aside>',x,re.S))
    body=re.sub(r'<aside.*?</aside>','',x,flags=re.S)
    h=re.search(r'<h2[^>]*>(.*?)</h2>',body,re.S)
    part=re.search(r'data-part="([^"]*)"',x); case=re.search(r'data-case="([^"]*)"',x)
    rows.append(dict(n=i,part=part.group(1) if part else '',case=case.group(1) if case else '',
      quiz=bool(re.search(r'class="[^"]*\bquiz\b',x)),h=txt(h.group(1)) if h else '',body=txt(body),notes=txt(notes)))
json.dump(rows,open(f'/tmp/audit/{k}.idx.json','w'),ensure_ascii=False)
if len(sys.argv)>2:
    for r in rows: print(r['n'],r['part'].split()[0] if r['part'] else '', 'Q' if r['quiz'] else ' ', r['h'][:60])
