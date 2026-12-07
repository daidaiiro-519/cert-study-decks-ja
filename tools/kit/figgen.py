import re, html
ACC='#7C3AED'; ACC_L='#F3EEFE'; ACC_M='#DDD0FB'; RED='#B42318'; RED_L='#FCE8E6'
TXT='#1F2328'; MUT='#6E7781'; LINE='#E3DFD6'; S2='#F1EEE6'; WHITE='#FFFFFF'; DIM='#C9C3B6'
F='font-family="BIZ UDPGothic, sans-serif"'
def t(x,y,s,size=26,w=400,fill=TXT,anchor='start',fit=None):
    fa=f' data-fit="{fit}"' if fit else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{fa}>{html.escape(s)}</text>'
def icon(name,x,y,s,color): return f'<use href="#{name}" x="{x}" y="{y}" width="{s}" height="{s}" style="color:{color}"/>'
def rect(x,y,w,h,fill,stroke='none',sw=2,rx=14,dash=None,sh=False,deco=False):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    if sh: d+=' filter="url(#sh)"'
    if deco: d+=' data-deco="1"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def pill(cx,y,s,fill=WHITE,stroke=LINE,color=TXT,size=24,w=700):
    wd=sum(25 if ord(c)>255 else 15 for c in s)+40
    return rect(cx-wd/2,y,wd,40,fill,stroke,2,20)+t(cx,y+29,s,size,w,color,'middle')
def badge(x,y,ok):
    c=ACC if ok else RED
    mark='M-8 0 L-2 7 L9 -7' if ok else 'M-7 -7 L7 7 M7 -7 L-7 7'
    return f'<g transform="translate({x} {y})"><circle r="19" fill="{c}"/><path d="{mark}" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def arrow(d,color=MUT,sw=4,dash=None,marker='arrP'):
    da=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{da} marker-end="url(#{marker})" stroke-linejoin="round"/>'
def robot(cx,cy,s,ok=True,filled=False,label=None,sub=None):
    c=ACC if ok else TXT
    out=''
    if filled: out+=rect(cx-s/2-14,cy-s/2-14,s+28,s+28,ACC,'none',0,22)+icon('ci-agent',cx-s/2,cy-s/2,s,'#fff')
    else: out+=rect(cx-s/2-14,cy-s/2-14,s+28,s+28,WHITE,c if ok else '#9AA1A9',3,22)+icon('ci-agent',cx-s/2,cy-s/2,s,c)
    if label: out+=t(cx,cy+s/2+52,label,28,700,TXT,'middle')
    if sub: out+=t(cx,cy+s/2+86,sub,24,400,MUT,'middle')
    return out
def gauge(x,y,w,h,blocks,title,cap_ok=True,overflow=0):
    # blocks: list of (label,height,fill)
    out=t(x+w/2,y-16,title,24,700,MUT,'middle')
    out+=rect(x,y,w,h,WHITE,'#9AA1A9',3,12)
    cy=y+h
    for i,(lab,hh,fill,col) in enumerate(blocks):
        top=cy-hh
        if top<y-overflow: top=y-overflow
        out+=rect(x+8,top+4,w-16,cy-top-8,fill,'none',0,8)
        out+=t(x+w/2,(top+cy)/2+9,lab,24,700,col,'middle',fit=w-28)
        cy=top
    return out
def panel(x,y,w,h,ok,tag,chip=None):
    if ok: out=rect(x,y,w,h,ACC_L,ACC,3,28)
    else: out=rect(x,y,w,h,S2,'#DDD8CF',2,28)
    wd=sum(25 if ord(c)>255 else 15 for c in tag)+48
    out+=rect(x+24,y+22,wd,48,ACC if ok else RED,'none',0,24)+t(x+24+wd/2,y+55,tag,26,700,WHITE,'middle')
    if chip:
        cw=sum(25 if ord(c)>255 else 15 for c in chip)+40
        out+=rect(x+w-24-cw,y+26,cw,40,WHITE,ACC,2,20)+t(x+w-24-cw/2,y+54,chip,24,700,ACC,'middle')
    return out
DEFS=f'''<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#3C321E" flood-opacity=".13"/></filter><symbol id="ic-truck" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M2 6h11v9H2z M13 9h4l3 3v3h-7z"/><circle cx="6" cy="17.5" r="2" fill="#fff"/><circle cx="16.5" cy="17.5" r="2" fill="#fff"/></g></symbol><symbol id="ic-box" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M3 7.5l9-4 9 4v9l-9 4-9-4z M3 7.5l9 4 9-4 M12 11.5v9 M7.5 5.5l9 4"/></g></symbol><symbol id="ic-receipt" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z M9 8h6 M9 12h6 M9 16h3"/></g></symbol><marker id="arrP" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'''
def bubble(x,y,w,s,who='お客さん'):
    out=icon('ci-person',x,y,44,MUT)
    out+=rect(x+60,y-6,w,56,WHITE,LINE,2,28)+t(x+60+20,y+31,s,24,400,TXT,fit=w-40)
    return out
def svg(body,W=1664,H=740,label=''):
    return f'<svg class="proto carded" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(label)}"><g {F}>{DEFS}{body}</g></svg>'

# ---------- shared parts ----------
CAT={'注文':('#F3E9D6','#8A6D3B','ic-receipt'),'配送':('#DCE8F3','#2F5F86','ic-truck'),'返品':('#E0EEE2','#3F7A4F','ic-box')}
def paper(x,y,w,h,stroke=LINE,sw=2,fold='tr',sh=True):
    f=26
    out=rect(x,y,w,h,WHITE,stroke,sw,14,sh=sh)
    if fold=='tr': out+=f'<path d="M{x+w-f} {y} L{x+w} {y+f} L{x+w-f} {y+f} Z" fill="{S2}"/>'
    if fold=='br': out+=f'<path d="M{x+w-f} {y+h} L{x+w} {y+h-f} L{x+w-f} {y+h-f} Z" fill="{S2}"/>'
    return out
def bars(x,y,w,n,gap=18):
    return ''.join(rect(x,y+k*gap,w*(1 if k<n-1 else .6),8,'#E6E1D7','none',0,4,deco=True) for k in range(n))
def layer(x,y,w,h,cat,label=True):
    bg,fg,ic=CAT[cat]
    out=rect(x,y,w,h,bg,'none',0,10)
    if label:
        out+=icon(ic,x+16,y+h/2-22,44,fg)+t(x+72,y+h/2+9,f'{cat}ログ',24,700,fg,fit=w-84)
    else:
        out+=icon(ic,x+w/2-20,y+h/2-20,40,fg)
    return out
def tank(x,y,w,h,stroke='#9AA1A9'):
    return rect(x,y,w,h,'#FBFAF7',stroke,4,16,sh=True)

# ---------- case 1 ----------
def case1():
    b=''
    PW=800; L=0; R=864; H=740
    b+=panel(L,0,PW,H,False,'今の姿：1つで全部を調べる')
    b+=panel(R,0,PW,H,True,'正しい形：分けて並列に','決め手：調査が独立')
    # LEFT
    b+=bubble(L+40,104,600,'注文・配送・返品をまとめて調べて')
    b+=robot(L+140,450,84,ok=False,label='エージェント',sub='1つのコンテキスト')
    b+=arrow(f'M{L+210} 450 L{L+290} 450')
    tx,ty,tw,th=L+300,330,220,350
    b+=tank(tx,ty,tw,th)
    b+=layer(tx+10,ty+176,tw-20,164,'注文')
    b+=layer(tx+10,ty+10,tw-20,158,'配送')
    # overflowing layer above the tank
    b+=rect(tx,186,tw,132,CAT['返品'][0],RED,3,14,'10 8')
    b+=icon(CAT['返品'][2],tx+26,230,44,CAT['返品'][1])+t(tx+82,261,'返品ログ',24,700,CAT['返品'][1],fit=124)
    b+=t(tx+tw+16,262,'入らない',26,700,RED)
    # answer paper
    b+=arrow(f'M{tx+tw} 560 L{L+572} 560')
    b+=paper(L+580,440,196,240,RED,3)
    b+=icon('ci-file',L+596,456,36,MUT)+t(L+640,484,'回答',24,700,TXT)
    b+=bars(L+598,508,150,2)
    b+=t(L+598,578,'返品の回収日',24,400,TXT,fit=164)
    b+=rect(L+592,592,174,44,RED_L,'none',0,10)+t(L+600,623,'＝配送の日付',24,700,RED,fit=158)
    b+=badge(L+760,442,False)
    b+=t(L+678,716,'取り違える',24,700,RED,'middle')
    # RIGHT
    b+=bubble(R+40,104,600,'注文・配送・返品をまとめて調べて')
    ox,oy=R+150,380
    b+=robot(ox,oy,96,ok=True,filled=True,label='オーケストレーター')
    trunk=R+300
    b+=f'<path d="M{ox+62} {oy} L{trunk} {oy}" stroke="{ACC}" stroke-width="5" fill="none"/>'
    b+=f'<path d="M{trunk} 230 L{trunk} 530" stroke="{ACC}" stroke-width="5" fill="none"/>'
    for cat,wy in (('注文',230),('配送',380),('返品',530)):
        cx=R+340
        b+=arrow(f'M{trunk} {wy} L{cx-8} {wy}',ACC,5)
        b+=rect(cx,wy-62,440,124,WHITE,ACC_M,2,18,sh=True)
        b+=icon('ci-agent',cx+16,wy-28,56,ACC)
        b+=t(cx+84,wy-6,f'{cat}エージェント',26,700,TXT,fit=210)
        b+=t(cx+84,wy+30,'自分のコンテキスト',24,400,MUT,fit=210)
        b+=tank(cx+318,wy-48,106,96,'#B8B2A6')+layer(cx+326,wy-40,90,80,cat,label=False)
    # orchestrator keeps only 3 short summaries
    kx,ky=ox-64,520
    b+=tank(kx,ky,128,96,ACC)
    b+=t(ox,ky+36,'要約3つ',24,700,ACC,'middle')
    for k,cat in enumerate(('注文','配送','返品')):
        b+=rect(kx+14+k*36,ky+54,28,28,CAT[cat][0],CAT[cat][1],2,7)
    b+=rect(R+340,628,440,84,WHITE,ACC,3,16,sh=True)+icon('ci-file',R+358,652,36,MUT)
    b+=t(R+404,680,'回答：3つの報告を統合',26,700,TXT,fit=320)+badge(R+764,630,True)
    b+=arrow(f'M{ox} {ky+96} L{ox} 670 L{R+332} 670',ACC,4)
    return svg(b,label='ケース1：1つのエージェントで全部を調べるとコンテキストに入らず取り違える。オーケストレーターが分けて並列に任せる')

# ---------- case 3 ----------
def src_box(x,y,cat,name,ic=None,w=164):
    bg,fg,ci=CAT[cat]
    return rect(x,y,w,96,bg,'none',0,14,sh=True)+icon(ic or ci,x+12,y+28,40,fg)+t(x+58,y+58,name,24,700,fg,fit=w-68)
def case3():
    b=''
    PW=800; L=0; R=864; H=740
    b+=panel(L,0,PW,H,False,'今の姿：「調べて」だけ')
    b+=panel(R,0,PW,H,True,'正しい形：目的と範囲を書く','決め手：作業の重複')
    WALL=305
    for X,ok in ((L,False),(R,True)):
        b+=rect(X+24,96,250,256,WHITE,LINE,2,18,sh=True)
        b+=icon('ci-person',X+42,110,36,MUT)+t(X+88,138,'親の会話',24,700,MUT)
        for k,s in enumerate(('注文 A-1024','皿が割れていた','返品したい')):
            b+=rect(X+42,160+k*62,214,50,S2,'none',0,25)+t(X+60,193+k*62,s,24,400,TXT,fit=184)
        b+=robot(X+149,456,64,ok=ok,filled=ok,label='オーケストレーター')
        b+=f'<path d="M{X+WALL} 96 L{X+WALL} 606" stroke="#9AA1A9" stroke-width="6" stroke-dasharray="2 12" stroke-linecap="round"/>'
        b+=rect(X+WALL-90,624,180,72,WHITE,LINE,2,14,sh=True)+t(X+WALL,654,'親の会話は',24,700,MUT,'middle')+t(X+WALL,684,'見えない',24,700,MUT,'middle')
    # LEFT
    CX=L+366; CW=190
    for lab,yy in (('配送の係',110),('返品の係',400)):
        b+=rect(CX,yy,CW,200,WHITE,'#9AA1A9',2,16,sh=True)
        b+=icon('ci-agent',CX+14,yy+18,40,TXT)+t(CX+62,yy+48,lab,26,700,TXT,fit=CW-74)
        b+=t(CX+16,yy+96,'受けた指示',24,400,MUT,fit=CW-32)
        b+=paper(CX+14,yy+112,CW-28,72,'#C9C3B6',2,'br',sh=False)+t(CX+CW/2-6,yy+157,'「調べて」',26,700,TXT,'middle')
    b+=f'<path d="M{L+188} 456 L{L+330} 456" stroke="{MUT}" stroke-width="4" fill="none"/>'
    b+=arrow(f'M{L+330} 456 L{L+330} 210 L{CX-8} 210')
    b+=arrow(f'M{L+330} 456 L{L+330} 500 L{CX-8} 500')
    SX=L+620
    b+=src_box(SX,150,'注文','注文DB','ci-db')+src_box(SX,330,'配送','配送ログ')+src_box(SX,510,'返品','返品票')
    M=L+584
    b+=f'<path d="M{CX+CW} 500 L{M} 500 L{M} 210" fill="none" stroke="{RED}" stroke-width="4"/>'
    b+=arrow(f'M{CX+CW} 210 L{SX-6} 210',RED,4)
    b+=rect(SX+48,262,68,40,WHITE,RED,2,20)+t(SX+82,290,'2回',24,700,RED,'middle')
    b+=rect(SX-6,504,176,108,'none',RED,3,18,'10 8')
    b+=t(SX+82,646,'だれも見ない',24,700,RED,'middle')
    b+=badge(SX+154,150,False)
    # RIGHT
    def slip(x,y,rows,cat):
        out=paper(x,y,396,214,ACC,3,'br')
        for j,(k,v) in enumerate(rows):
            yy=y+46+j*46
            out+=rect(x+14,yy-30,84,38,ACC_L,'none',0,19)+t(x+56,yy-3,k,24,700,ACC,'middle',fit=72)
            if k=='ツール':
                bg,fg,ic=CAT[cat]
                out+=rect(x+110,yy-32,40,40,bg,'none',0,10)+icon(ic,x+114,yy-28,32,fg)+t(x+160,yy-3,v,24,700,TXT,fit=200)
            else:
                out+=t(x+112,yy-3,v,24,400,TXT,fit=250)
        return out
    SL=R+372
    b+=slip(SL,96,[('目的','回収日を出す'),('範囲','A-1024 の配送'),('ツール','配送ログだけ'),('形式','日付と根拠')],'配送')
    b+=slip(SL,340,[('目的','返品できるか'),('範囲','A-1024 の返品票'),('ツール','返品票だけ'),('形式','可否と理由')],'返品')
    b+=f'<path d="M{R+188} 456 L{R+336} 456" stroke="{ACC}" stroke-width="4" fill="none"/>'
    b+=arrow(f'M{R+336} 456 L{R+336} 203 L{SL-8} 203',ACC,4)
    b+=arrow(f'M{R+336} 456 L{SL-8} 456',ACC,4)
    b+=badge(SL+396,98,True)+badge(SL+396,342,True)
    b+=paper(R+430,590,350,96,ACC_M,2,'tr')+icon('ci-file',R+446,618,40,MUT)
    b+=t(R+496,632,'報告は決めた形',26,700,TXT,fit=250)
    b+=t(R+496,666,'統合しやすい',24,400,MUT,fit=250)
    return svg(b,label='ケース3：調べてだけを渡すと、係が同じ所を調べ、漏れも出る。目的・範囲・ツール・形式を書く')
