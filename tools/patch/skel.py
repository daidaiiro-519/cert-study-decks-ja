# build item skeleton: [task, id, ja, en, [orig slides]]
import re,json,sys
def skel(deck):
    items=json.load(open('/mnt/project-files/deck-upgrade/aws/saa-items.json'))[deck] if deck.startswith('saa') else None
    if items is None:
        raw=open('/tmp/raw/clf1.txt').read(); items=[]; t=None
        for l in raw.splitlines():
            m=re.match(r'## Task (\d\.\d): (.*)',l)
            if m: t=m.group(1); items.append({'id':t,'kind':'T','text':m.group(2)}); k=s=0; mode=None; continue
            if l.startswith('Knowledge'): mode='K'; continue
            if l.startswith('Skills'): mode='S'; continue
            if l.startswith('- '):
                if mode=='K': k+=1; items.append({'id':f'{t}-K{k}','kind':'K','text':l[2:]})
                else: s+=1; items.append({'id':f'{t}-S{s}','kind':'S','text':l[2:]})
    cov={}
    for l in open(f'/tmp/aws/{deck}.md'):
        m=re.match(r'\| (\d\.\d-[KS]\d+) \| (.*?) \| ([\d・]+) \|',l)
        if m: cov[m.group(1)]=(m.group(2),[int(x) for x in m.group(3).split('・')])
    from collections import defaultdict
    nk=defaultdict(int); ms=defaultdict(lambda:999)
    for k in cov:
        t,kind,n=k[:3],k[4],int(k[5:])
        if kind=='K': nk[t]=max(nk[t],n)
        else: ms[t]=min(ms[t],n)
    cov={ (k if k[4]=='K' or ms[k[:3]]!=nk[k[:3]]+1 else f"{k[:3]}-S{int(k[5:])-nk[k[:3]]}"):v for k,v in cov.items()}
    out=[]; names={}
    for it in items:
        if it['kind']=='T': names[it['id']]=it['text']; continue
        ja,sl=cov[it['id']]
        out.append([it['id'][:3],it['id'],ja,it['text'],sl])
    return out,names
if __name__=='__main__':
    o,n=skel(sys.argv[1]); print(json.dumps(n,ensure_ascii=False)); 
    for x in o: print(x[1],'|',x[2],'|',x[4])
