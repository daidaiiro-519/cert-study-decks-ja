import re,sys
f,w=sys.argv[1:3]
h=open(f).read()
n=0
for m in list(re.finditer(r'<text x="([\d.]+)" y="[\d.]+" text-anchor="middle" font-size="\d+" font-weight="700"[^>]*data-fit="(\d+)"[^>]*>[^<]*'+w+'[^<]*</text>',h))[::-1]:
    fit=int(m.group(2)); need=len(re.sub('<[^>]+>','',m.group(0)))*25
    if fit>=need*0.85: continue
    a=m.start(); seg=h[max(0,a-700):a]
    ru=seg.rfind('<use '); rr=seg.rfind('<rect ')
    if ru<0 or rr<0 or ru<rr: print('skip',fit); continue
    rect=seg[rr:]; rx=float(re.search(r' x="([\d.-]+)"',rect).group(1)); rw=float(re.search(r'width="([\d.]+)"',rect).group(1))
    cx=rx+rw/2; base=max(0,a-700)
    usem=re.match(r'<use [^>]*/>',seg[ru:]); 
    oldx=m.group(1)
    # rewrite this text and the following sub text with same x
    end=h.find('</text>',m.end())+7
    block=h[a:end]
    block=block.replace(f'x="{oldx}"',f'x="{cx:g}"').replace(f'data-fit="{fit}"',f'data-fit="{int(rw-20)}"')
    block=re.sub(r'font-size="2[5-9]"','font-size="24"',block,count=1)
    h=h[:base+ru]+h[base+ru+len(usem.group(0)):a]+block+h[end:]
    n+=1
open(f,'w').write(h); print('fixed',n)
