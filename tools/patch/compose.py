# usage: compose.py deck   (reads /tmp/aws/<deck>.html + /tmp/aws2/<deck>.ext.json; writes /tmp/aws2/<deck>.merged.html + map)
import sys,re,json,html as H
deck=sys.argv[1]
h=open(f'/tmp/aws2/{deck}.src.html').read()
ext=json.load(open(f'/tmp/aws2/{deck}.ext.json'))
EX={(e['si'],e['vi']):e for e in ext}
parts=re.split(r'(?=<section[ >])',h); head=parts[0]; secs=parts[1:]
last=secs[-1]; endi=last.find('</section>')+10; tail=last[endi:]; secs[-1]=last[:endi]+'\n'
st=lambda x:re.sub(r'\s+',' ',re.sub('<[^>]+>','',x)).strip()
acc=re.search(r'--accent:\s*(#[0-9A-Fa-f]{6})',head).group(1)
def mix(c,a):
    r,g,b=(int(c[i:i+2],16) for i in (1,3,5)); return '#%02X%02X%02X'%tuple(round(v*(1-a)+255*a) for v in (r,g,b))
ACC,ACC_L,ACC_M=acc,mix(acc,.92),mix(acc,.72)
RED='#B42318'; RED_L='#FCE8E6'; TXT='#1F2328'; MUT='#6E7781'
CARD_STROKE='#D6D0C4'
def cw(s,size):  # estimated text width
    return sum(size*(1.0 if ord(c)>0x2E7F else 0.62) for c in s)
def wrap(s,size,maxw):
    maxw=maxw-8
    toks=re.findall(r'[A-Za-z0-9./:%\-+_#&()\[\]]+ ?|.',s); lines=['']
    for tk in toks:
        if cw(lines[-1]+tk,size)>maxw and lines[-1]: lines.append(tk.lstrip())
        else: lines[-1]+=tk
    return [l.rstrip() for l in lines]
def bwrap(s,size,maxw):
    if cw(s,size)<=maxw: return [s]
    best=None
    for i in range(1,len(s)):
        a,b=s[:i],s[i:]
        if cw(a,size)>maxw or cw(b.lstrip(),size)>maxw: continue
        if re.match(r'[A-Za-z0-9]',s[i-1]) and re.match(r'[A-Za-z0-9]',s[i]): continue
        score=abs(cw(a,size)-cw(b,size))-(60 if s[i-1] in '、。 ・' else 0)-(30 if s[i-1] in 'をにでとはがへもの' else 0)
        if best is None or score<best[0]: best=(score,i)
    if best is None: return wrap(s,size,maxw)
    return [s[:best[1]].rstrip(),s[best[1]:].lstrip()]
def T(x,y,s,size=24,w=400,fill=TXT,anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{H.escape(s)}</text>'
def R(x,y,w,h,fill,stroke='none',sw=2,rx=14,extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>'
def insert_cards(svg,e):
    if e.get('pfix'):
        pp=[m.start() for m in re.finditer(r'<path\b',svg)]
        for pi,old,new in sorted(e['pfix'],reverse=True):
            p=pp[pi]; q=svg.find('>',p)
            seg=svg[p:q].replace(f'd="{old}"',f'd="{new}"',1); svg=svg[:p]+seg+svg[q:]
    groups={}
    for c in e['cards']:
        if c['kind']=='icon' and c['n']==0: continue
        groups.setdefault(c['g'],[]).append(R(c['x'],c['y'],c['w'],c['h'],'#FFFFFF',CARD_STROKE,2,12,' data-card="1"'))
    if not groups: return svg
    pos=[m.end() for m in re.finditer(r'<g(?=[\s>])[^>]*>',svg)]
    for k in sorted(groups,reverse=True):
        p=pos[k]; ins=''.join(groups[k])
        if k==0:
            m=re.match(r'\s*<rect x="0" y="0"[^>]*/>',svg[p:])
            if m: p+=m.end()
        svg=svg[:p]+ins+svg[p:]
    return svg
def svg_inner(svg):
    m=re.match(r'(<svg[^>]*>)(.*)(</svg>)$',svg,re.S); return m.group(1),m.group(2),m.group(3)
def strip_chrome(inner,W):
    g=re.match(r'(<g [^>]*>)(.*)(</g>)$',inner,re.S)
    body=g.group(2)
    body=re.sub(r'^<rect x="0" y="0" width="%s"[^>]*/>'%re.escape(str(int(W)) if W==int(W) else str(W)),'',body,1)
    body=re.sub(r'<rect[^>]*/><text[^>]*>[✕✓][^<]*</text>','',body,1)
    return g.group(1),body
def tagpill(x,y,s,ok,maxw):
    size=26
    while cw(s,size)+44>maxw and size>20: size-=1
    w=min(maxw,cw(s,size)+44)
    return R(x,y,w,50,ACC if ok else RED,'none',0,25)+T(x+w/2,y+34,s,size,700,'#FFFFFF','middle')
def callout(x,y,w,label,text,ok):
    lines=wrap(text,24,w-40)
    hh=50+34*len(lines)+14
    o=R(x,y,w,hh,ACC_L if ok else RED_L,ACC_M if ok else '#F2B8B5',2,16)
    o+=T(x+20,y+36,label,24,700,ACC if ok else RED)
    for i,l in enumerate(lines): o+=T(x+20,y+36+38+34*i,l,24,400,TXT)
    return o,hh
DEFS='<defs><filter id="shc" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="7" flood-color="#3C321E" flood-opacity=".12"/></filter></defs>'
PW=800; GAP=64; SW=1664; SH=740
def panel_svg(e,svg,ok,tag,ctext,clabel):
    pass
def build_pair(ea,sa,eb,sb,titA,titB,badtxt,keytxt,label):
    pad=24; IW=PW-48
    cA,hA=callout(24,0,IW,'問題点',badtxt,False) if badtxt else ('',0)
    cB,hB=callout(24,0,IW,'見分け方',keytxt,True) if keytxt else ('',0)
    ch=max(hA,hB)
    LA=bwrap(titA,28,IW-40); LB=bwrap(titB,28,IW-40)
    nl=max(len(LA),len(LB)); hh=22+40*nl
    scs=[min((IW-2*pad)/e['box']['w'],1.3) for e in (ea,eb)]
    figh=max(240,max(e['box']['h']*k for e,k in zip((ea,eb),scs))+2*pad)
    stage_y=88; stage_h=hh+figh
    SH=int(stage_y+stage_h+(16+ch if ch else 0)+24)
    o=''
    for X,e,s_,ok,L,(cs,chh),sc in ((0,ea,sa,False,LA,(cA,hA),scs[0]),(PW+GAP,eb,sb,True,LB,(cB,hB),scs[1])):
        o+=f'<g transform="translate({X} 0)">'
        o+=R(0,0,PW,SH,ACC_L if ok else '#F3F1EC',ACC if ok else '#DDD8CF',3 if ok else 2,28)
        tag='✓ 正しい設計' if ok else '✕ よくある間違い'
        w=cw(tag,26)+44; o+=R(24,20,w,50,ACC if ok else RED,'none',0,25)+T(24+w/2,54,tag,26,700,'#FFFFFF','middle')
        o+=R(24,stage_y,IW,stage_h,'#FFFFFF',ACC_M if ok else '#DDD8CF',2,20,' filter="url(#shc)"')
        o+=R(34,stage_y+10,IW-20,hh-14,ACC_L if ok else '#F3F1EC','none',0,12)
        for i,l in enumerate(L): o+=T(44,stage_y+18+30+40*i-(0 if nl==len(L) else -20*(nl-len(L))),l,28,700,ACC if ok else TXT)
        _,inner,_=svg_inner(insert_cards(s_,e)); gopen,body=strip_chrome(inner,e['W'])
        b=e['box']; fy=stage_y+hh
        tx=24+(IW-b['w']*sc)/2-b['x']*sc; ty=fy+(figh-b['h']*sc)/2-b['y']*sc
        o+=f'<g transform="translate({tx:.1f} {ty:.1f}) scale({sc:.3f})">{gopen}{body}</g></g>'
        if cs: o+=f'<g transform="translate(0 {SH-24-ch})">{cs}</g>'
        o+='</g>'
    mx=PW+GAP/2; my=stage_y+stage_h/2
    o+=f'<circle cx="{mx}" cy="{my}" r="24" fill="{ACC}"/><path d="M{mx-10} {my} L{mx+8} {my} M{mx+1} {my-8} L{mx+9} {my} L{mx+1} {my+8}" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round" data-deco="1"/>'
    return f'<svg class="proto carded awscmp" viewBox="0 0 {SW} {SH}" width="{SW}" height="{SH}" role="img" aria-label="{H.escape(label)}"><g font-family="BIZ UDPGothic, sans-serif">{DEFS}{o}</g></svg>'
def card_inplace(svg,e):
    return insert_cards(svg,e)
    cs=''
    if not cs: return svg
    op,inner,cl=svg_inner(svg)
    g=re.match(r'(<g [^>]*>)(.*)(</g>)$',inner,re.S)
    if not g: return op+cs+inner+cl
    body=g.group(2)
    m=re.match(r'(\s*<rect[^>]*/>)',body)
    if m and e['nchrome']>0: body=m.group(1)+cs+body[m.end():]
    else: body=cs+body
    return op+g.group(1)+body+g.group(3)+cl
def h2parts(x):
    m=re.search(r'<h2>(.*?)</h2>',x,re.S); inner=m.group(1)
    a,b=inner.split('：',1) if '：' in inner else ('',inner)
    return st(a),b
def para(x,cls,prefix):
    m=re.search(rf'<p class="{cls}">(.*?)</p>',x,re.S)
    if not m: return ''
    s=st(m.group(1)); s=re.sub(prefix,'',s).strip(); return s
pairs=[]
for i in range(len(secs)-1):
    a,b=secs[i],secs[i+1]
    if 'episode' not in a[:300] or 'episode' not in b[:300]: continue
    ha,hb=st(re.search(r'<h2>(.*?)</h2>',a,re.S).group(1)),st(re.search(r'<h2>(.*?)</h2>',b,re.S).group(1))
    if 'のよくある間違い' in ha and 'の正しい設計' in hb and ha.split(' の')[0]==hb.split(' の')[0]: pairs.append(i)
newsecs=[];mp={};skip=set(p+1 for p in pairs)
def svgs_of(x): return re.findall(r'<svg class="carded[^"]*"[^>]*>.*?</svg>|<svg width="\d+" height="\d+" viewBox[^>]*>.*?</svg>',x,re.S)
for i,s in enumerate(secs):
    body=s[:s.find('</section>')+10]+'\n'
    if i in skip: continue
    if i in pairs:
        a,b=secs[i],secs[i+1]
        ea,eb=EX[(i,0)],EX[(i+1,0)]
        sa=re.search(r'<div class="ep">(<svg.*?</svg>)',a,re.S).group(1); sb=re.search(r'<div class="ep">(<svg.*?</svg>)',b,re.S).group(1)
        preA,tA=h2parts(a); preB,tB_html=h2parts(b)
        caseno=preA.split(' ')[0]
        tagA=st(tA); tagB=st(tB_html)
        bad=para(a,'bad',r'^問題点'); key=para(b,'key',r'^見分け方（問題文のキーワード）')
        if not key: key=para(b,'key',r'^[^「]*')
        label=f'{caseno}：{st(tA)}（よくある間違い）と、{st(tB_html)}（正しい設計）の比較'
        svg=build_pair(ea,sa,eb,sb,tagA,tagB,bad,key,label)
        attrs=re.match(r'<section([^>]*)>',a).group(1); attrs=re.sub(r'class="[^"]*"','class="slide episode big awsmerged"',attrs)
        na=st(re.search(r'<aside class="notes">(.*?)</aside>',a,re.S).group(1)); nb=st(re.search(r'<aside class="notes">(.*?)</aside>',b,re.S).group(1))
        expl=na+('　正しい設計：'+nb if nb and nb not in na else '')+('　見分け方：'+key if key else '')
        e=H.escape(expl,quote=False)
        new=f'<section{attrs}>\n    <h2>{caseno}：<span class="accent">{tB_html}</span></h2>\n    <div class="ep">{svg}</div>\n    <div class="explain"><b>解説</b>{e}</div>\n    <aside class="notes">{e}</aside>\n      <span class="tip more" tabindex="0" data-tip="解説：{H.escape(expl,quote=True)}">詳しく</span>\n</section>\n'
        newsecs.append(new); mp[i+1]=len(newsecs); mp[i+2]=len(newsecs); continue
    if 'episode' in s[:300]:
        k=0
        def rep(m):
            global k
            e=EX.get((i,rep.k)); rep.k+=1
            return card_inplace(m.group(0),e) if e else m.group(0)
        rep.k=0
        body=re.sub(r'(?<=<div class="ep">)<svg.*?</svg>|(?<=<div class="ep scene">)<svg.*?</svg>|(?<=<div class="ep cmp">)<svg.*?</svg>',rep,body,flags=re.S)
    newsecs.append(body); mp[i+1]=len(newsecs)
css='<style>.episode.big.awsmerged .ep svg.awscmp{width:100%;height:100%;max-height:none}</style>'
if css not in head: head=head.replace('</head>',css+'</head>')
tail=tail.replace("var k = Math.max(1, Math.min(kmax, aw / b.width, ah / b.height));\n    if (b.width * k > aw + 1 || b.height * k > ah + 1) k = 1;","var k = Math.min(kmax, aw / b.width, ah / b.height);")
head=head.replace("var k = Math.max(1, Math.min(kmax, aw / b.width, ah / b.height));\n    if (b.width * k > aw + 1 || b.height * k > ah + 1) k = 1;","var k = Math.min(kmax, aw / b.width, ah / b.height);")
out=head+''.join(newsecs)+tail
open(f'/tmp/aws2/{deck}.merged.html','w').write(out)
json.dump(mp,open(f'/tmp/aws2/{deck}.map.json','w'))
print('pairs',len(pairs),'slides',len(secs),'->',len(newsecs))
