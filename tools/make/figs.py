# -*- coding: utf-8 -*-
"""デッキの図の部品。文字はすべて札・カード・枠の題に載せ、枠は色の面にする（docs/MECH-GUIDE.md の決まり）。
使い方は README.md。流れの書き方： "s3:売上のバケット|暗号化なし -> !glue:ジョブ|管理者の権限 -x[拒否]-> *redshift:Redshift" """
import html, json, os, re
FONT, MONO = 'BIZ UDPGothic, sans-serif', 'JetBrains Mono, monospace'
INK, SUB, BAD, LINE = '#1F2328', '#57606A', '#B42318', '#8C959F'
NUMS = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
ZONE = {  # 色の名前: (面, 縁, 題の札, 点線)
    'region': ('#E6F4F4', '#00A4A6', '#00838A', '8 6'), 'purple': ('#F5F0FA', '#8C4FFF', '#6B3FC2', ''),
    'cyan': ('#E2F0F3', '#0E7490', '#0E7490', ''), 'amber': ('#FBF4E6', '#B7791F', '#975A16', ''),
    'blue': ('#EAF0F8', '#4A6FA5', '#43628F', ''), 'green': ('#F0F6E8', '#5F8A1D', '#4C7015', ''),
    'gray': ('#F1F3F5', '#6E7781', '#4B5563', ''), 'red': ('#FDF1EF', '#C4473A', '#B42318', '')}
A = ['#6D28D9']                       # アクセント色（Deck が入れ替える）
USED = set()                          # 使ったアイコン（Deck が集める）
class FigError(Exception): pass
esc = lambda t: html.escape(str(t), quote=False)

WID = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/parts/width.json', encoding='utf-8'))   # BIZ UDPGothic（太字）の字幅（100 分率）。無い字は全角
def tw(t, fs, mono=False):
    if mono: return sum(fs if ord(c) > 0x2E7F or c in '→…①②③④⑤⑥⑦⑧⑨' else fs * .6 for c in t)
    return sum(WID.get(c, 100) for c in t) * fs * .0102
def rect(x, y, w, h, rx=10, fill='#FFFFFF', st=LINE, sw=1.5, dash='', extra=''):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s%s/>' % (
        x, y, w, h, rx, fill, st, sw, ' stroke-dasharray="%s"' % dash if dash else '', extra)
def text(x, y, t, fs=20, c=INK, anchor='start', bold=False, mono=False):
    return '<text x="%.1f" y="%.1f" font-size="%s" font-weight="%d" fill="%s" text-anchor="%s"%s>%s</text>' % (
        x, y, fs, 700 if bold else 400, c, anchor, ' font-family="%s" xml:space="preserve"' % MONO if mono else '', esc(t))
def num(cx, cy, n, r=16, bad=False):
    return rect(cx - r, cy - r, 2 * r, 2 * r, r, BAD if bad else A[0], '#FFFFFF', 2) + \
        text(cx, cy + r * .42, n, round(r * 1.2), '#FFFFFF', 'middle', True).replace('<text ', '<text data-num="1" ')
def icon(x, y, kind, size=80):
    USED.add(kind)
    return '<g data-svc="%s">' % kind + rect(x, y, size, size, 10, '#FFFFFF', '#FFFFFF', 0) + \
        '<use href="#%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f"/></g>' % (kind if kind.startswith('ci-') else 'aws-' + kind, x + size * .05, y + size * .05, size * .9, size * .9)

_NOHEAD = set('、。）」』】・ー々ぁぃぅぇぉっゃゅょァィゥェォッャュョ,.:;)%？！')
def wrap(t, w, fs=20):
    """幅 w で折り返す。英数字・カタカナの語の途中で切らず、行頭に句読点を置かない"""
    out = []
    for para in str(t).split('\n'):
        toks = re.findall(r'[A-Za-z0-9_./:%\-+()*@#$&\'"=]+ ?|[ァ-ヶー]+|[一-龥々]{1,4}|.', para)
        cur = ''
        for k in toks:
            if cur and tw(cur + k.rstrip(), fs) > w and k[0] not in _NOHEAD:
                m = re.search(r'[（「『]$', cur)
                if m: cur, k = cur[:-1], cur[-1] + k
                out.append(cur.rstrip()); cur = k
            else: cur += k
            while tw(cur.rstrip(), fs) > w * 1.06 + fs and len(cur) > 4:         # 1 語が幅を超えるときだけ、文字で切る
                j = len(cur)
                while tw(cur[:j], fs) > w: j -= 1
                out.append(cur[:j]); cur = cur[j:]
        out.append(cur.rstrip())
    if len(out) > 1 and len(out[-1]) <= 2 and w > fs * 8:      # 最後の行に 1〜2 字だけ残さない
        n = wrap(t, w - fs * 1.3, fs)
        if len(n) == len(out): return n
    return out

def chip_size(t, w, fs=20):
    t = re.sub(r'^(bad|ok|w):', '', t); n = None
    if t[:1] in NUMS: n, t = NUMS.index(t[0]) + 1, t[1:].strip()
    ls = wrap(t, w - 28 - (36 if n else 0), fs)
    return n, ls, max(tw(l, fs) for l in ls) * 1.04 + 28 + (36 if n else 0), 14 + len(ls) * (fs + 6)
def chip(cx, y, t, w=700, tone=None, fs=20):
    """短い文の札。先頭が ①… なら番号の丸を付ける。bad: 赤い点線、ok: アクセント色、w: 白"""
    m = re.match(r'(bad|ok|w):', t); tone = m[1] if m else tone or 'w'
    n, ls, cw, ch = chip_size(t, w, fs)
    c, f, st, d = {'bad': (BAD, '#FDECEA', BAD, '6 4'), 'ok': (A[0], '#EFF4FB', A[0], ''), 'w': (INK, '#FFFFFF', LINE, '')}[tone]
    x = cx - cw / 2
    o = rect(x, y, cw, ch, 8, f, st, 2, d)
    if n: o += num(x + 23, y + ch / 2, n, 14)
    for i, l in enumerate(ls):
        o += text(cx + (16 if n else 0), y + 7 + (i + 1) * (fs + 6) - 7, l, fs, c, 'middle', True)
    return ch, o
def chips(x, y, w, h, items, tone=None, gap=10, fs=20):
    """札を、入るだけ横に並べ、入らなければ段を分ける。h の中で縦に均等に置く"""
    rows, cur, cw = [], [], 0
    for t in items:
        _, _, a, b = chip_size(t, w - 8, fs)
        if cur and cw + gap * 2 + a > w: rows.append(cur); cur, cw = [], 0
        cur.append((t, a, b)); cw += a + (gap * 2 if len(cur) > 1 else 0)
    if cur: rows.append(cur)
    need = sum(max(b for _, _, b in r) for r in rows) + gap * (len(rows) - 1)
    if h is None: return need
    if need > h + 1: raise FigError('札が %d 高すぎる：%s' % (need - h, items))
    sp = min(22, (h - need) / (len(rows) + 1)); yy = y + (h - need - sp * (len(rows) - 1)) / 2
    o = ''
    for r in rows:
        tot = sum(a for _, a, _ in r) + gap * 2 * (len(r) - 1); xx = x + (w - tot) / 2; mh = max(b for _, _, b in r)
        for t, a, b in r:
            o += chip(xx + a / 2, yy + (mh - b) / 2, t, w - 8, tone, fs)[1]; xx += a + gap * 2
        yy += mh + gap + sp
    return o

def zone(x, y, w, h, title, color='region', ic=None):
    f, st, tab, d = ZONE[color]
    o = rect(x, y, w, h, 14, f, st, 2.5, d, ' data-frame="1"')
    if title:
        fs = 20
        while tw(title, fs) + 30 + (34 if ic else 0) > w - 20 and fs > 16: fs -= 1
        W = tw(title, fs) * 1.04 + 28 + (34 if ic else 0)
        if W > w - 14: raise FigError('枠の題が長い：' + title)
        o += rect(x + 10, y + 9, W, 35, 17, tab, tab, 0)
        if ic: USED.add(ic); o += '<use href="#aws-%s" x="%.1f" y="%.1f" width="25" height="25"/>' % (ic, x + 22, y + 14)
        o += text(x + 24 + (34 if ic else 0), y + 33, title, fs, '#FFFFFF', bold=True)
    return o

ARW = re.compile(r'\s+(<?-(?:(x?)(?:\[([^\]]*)\])?-)?>|--)\s+')
def parse(spec):
    """→ 段ごとに [(node, 次の線)…]。node = (印, 番号, アイコン, 名前, 補足)"""
    rows = []
    for r in spec.strip().split(';;'):
        parts = ARW.split(r.strip()); row = []
        for i in range(0, len(parts), 4):
            m = re.match(r'([!*]?)([%s]?)([a-z0-9-]*):(.*)$' % NUMS, parts[i].strip(), re.S)
            if not m: raise FigError('部品の書き方：' + parts[i])
            nm, _, sb = m[4].partition('|')
            e = None
            if i + 1 < len(parts): e = dict(both=parts[i + 1][0] == '<', x=bool(parts[i + 2]), none=parts[i + 1] == '--', t=parts[i + 3] or '')
            row.append(((m[1], m[2], m[3], nm.strip(), sb.strip()), e))
        rows.append(row)
    return rows
def path(pts, c, w=3.5, dash='', both=False, head=True):
    mk = {BAD: 'dmB', A[0]: 'dmA', LINE: 'dmM'}.get(c, 'dmN')
    return '<path d="M%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"%s%s%s/>' % (
        ' L'.join('%.1f %.1f' % p for p in pts), c, w, ' marker-end="url(#%s)"' % mk if head else '', ' marker-start="url(#%s)"' % mk if both else '', ' stroke-dasharray="%s"' % dash if dash else '')
def flow_h(spec, w=None):
    return sum((80 if any(n[2] for n, _ in r) else 0) + max(2 + (72 if n[4] else 42) for n, _ in r) for r in parse(spec)) + 26 * (len(parse(spec)) - 1)
def flow(x, y, w, h, spec, good=None, zones=None):
    """部品を横に並べて線でつなぐ。zones=[(題, 部品の数, 色)] で、部品の後ろに色の面を敷く（1 段のときだけ）"""
    rows = parse(spec); need = flow_h(spec); o = ''
    if need > h + 1: raise FigError('流れが %d 高すぎる：%s' % (need - h, spec[:40]))
    n0 = max(len(r) for r in rows)
    if zones:
        cw = w / n0; k = 0
        for t, c, col in zones:
            o += zone(x + cw * k + 5, y, cw * c - 10, h, t, col); k += c
        y, h = y + 46, h - 54
        if need > h + 1: raise FigError('枠つきの流れが %d 高すぎる：%s' % (need - h, spec[:40]))
    gap = (h - need) / (len(rows) + 1); yy = y + gap; lc = BAD if good is False else A[0] if good else SUB
    for r in rows:
        ic = 80 if any(n[2] for n, _ in r) else 0; ch = max(2 + (72 if n[4] else 42) for n, _ in r)
        cw = w / len(r); boxes = []; under = over = ''
        for i, ((tone, nn, kind, nm, sb), e) in enumerate(r):
            cx = x + cw * (i + .5); fs, f2 = 24, 20; lab = (nn + ' ' if nn else '') + nm
            lim = cw - 10
            while max(tw(lab, fs) + 22, 0) > lim and fs > 17: fs -= 1
            while sb and tw(sb, f2) + 20 > lim and f2 > 15: f2 -= 1
            W = max(tw(lab, fs) + 22, tw(sb, f2) + 20 if sb else 0)
            if W > lim + 4: raise FigError('名前が %d 長い：%s|%s' % (W - lim, lab, sb))
            c = BAD if tone == '!' else A[0] if tone == '*' or nn else INK
            hh = 72 if sb else 40; top = yy + ic + (2 if ic else (ch - hh) / 2)
            if kind: over += icon(cx - 40, yy, kind)
            over += rect(cx - W / 2, top, W, hh, 8, '#FFFFFF', c if tone or nn else '#D0D7DE', 2 if tone or nn else 1.5, '', ' data-card="1"')
            over += text(cx, top + (31 if sb else 28), lab, fs, c, 'middle', True)
            if sb: over += text(cx, top + 61, sb, f2, BAD if tone == '!' else SUB, 'middle')
            boxes.append((cx, 40 if ic else W / 2))
        ly = yy + 40 if ic else yy + ch / 2
        for i, (_, e) in enumerate(r[:-1]):
            if e['none']: continue
            a, b = boxes[i][0] + boxes[i][1] + 5, boxes[i + 1][0] - boxes[i + 1][1] - 7
            c = BAD if e['x'] or (good is False and r[i + 1][0][0] == '!') else lc if good is not False else SUB
            if b - a < 24: raise FigError('線が短い：' + spec[:40])
            under += path([(a, ly), (b, ly)], c, dash='9 7' if e['x'] else '', both=e['both'])
            mx = (a + b) / 2
            if e['x']:
                under += rect(mx - 17, ly - 17, 34, 34, 17, BAD, '#FFFFFF', 2) + '<path data-deco="1" d="M%.1f %.1f l14 14 m0 -14 l-14 14" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>' % (mx - 7, ly - 7)
            if e['t']:
                t = e['t']; nn = t[0] if t[0] in NUMS else ''; t = t[1:].strip() if nn else t
                fs = 18; ls = wrap(t, b - a + 14, fs) if t else []
                if len(ls) > 2: fs = 16; ls = wrap(t, b - a + 20, fs)
                if len(ls) > 2: raise FigError('線の文が長い：' + t)
                if ls:
                    W = max(tw(l, fs) for l in ls) + 16; H = len(ls) * (fs + 4) + 6; ty = ly - (22 if e['x'] else 10) - H
                    if W > b - a + 40: raise FigError('線の文が長い：' + t)
                    over += rect(mx - W / 2, ty, W, H, 6, '#FFFFFF', c, 1.5)
                    for j, l in enumerate(ls): over += text(mx, ty + (j + 1) * (fs + 4) - 3, l, fs, c, 'middle', True)
                if nn: over += num(mx, ly + (0 if not e['x'] else 34), NUMS.index(nn) + 1, 15)
        o += under + over; yy += ic + ch + 26 * 0 + gap + (26 if gap < 26 and len(rows) > 1 else 0) * 0
        yy += 26 - gap if gap < 26 and len(rows) > 1 else 0
    return o

# ---- 構成と流れの図（mech）の中身。どれも (自然な高さ, 描く関数(x, y, w, h)) を返す
class Block:
    def __init__(s, nat, draw, stretch=1): s.nat, s.draw, s.stretch = nat, draw, stretch
def Flow(spec, zones=None):
    return Block(lambda w: flow_h(spec) + (56 if zones else 0) + 6, lambda x, y, w, h: flow(x, y, w, h, spec, True, zones), 2)
def Chips(*items):
    return Block(lambda w: chips(0, 0, w, None, items), lambda x, y, w, h: chips(x, y, w, h, items))
def Say(t, title=None):
    def nat(w): return len(wrap(t, w - 36, 20)) * 28 + 26 + (34 if title else 0)
    def draw(x, y, w, h):
        n = nat(w); y += (h - n) / 2; o = rect(x, y, w, n, 10, extra=' data-card="1"'); yy = y + 13
        if title: o += text(x + 18, yy + 21, title, 21, A[0], bold=True); yy += 34
        for i, l in enumerate(wrap(t, w - 36, 20)): o += text(x + 18, yy + 21 + i * 28, l, 20)
        return o
    return Block(nat, draw, .5)
def Code(title, src, fs=20):
    """行の終わりに ①… を書くと、その行を強調して番号の丸を付ける"""
    L = src.strip('\n').split('\n'); lh = fs + 8
    def nat(w): return 46 + len(L) * lh + 12
    def draw(x, y, w, h):
        n = nat(w); y += (h - n) / 2; o = rect(x, y, w, n, 10, extra=' data-card="1"') + '<path data-deco="1" d="M%.1f %.1f h%.1f" stroke="#D0D7DE" stroke-width="1.5"/>' % (x, y + 40, w) + text(x + 14, y + 28, title, 20, bold=True)
        for i, l in enumerate(L):
            m = re.search(r'\s*([%s])$' % NUMS, l); yy = y + 46 + i * lh
            if m:
                l = l[:m.start()]; o += rect(x + 5, yy, w - 10, lh, 4, '#E8EEF9', '#E8EEF9', 0)
            if tw(l, fs, True) > w - 26 - (32 if m else 0): raise FigError('コードが長い（%d字まで）：%s' % ((w - 26 - (32 if m else 0)) / fs / .6, l))
            o += text(x + 14, yy + lh * .74, l, fs, A[0] if m else INK, bold=bool(m), mono=True) if l else ''
            if m: o += num(x + w - 24, yy + lh / 2, NUMS.index(m[1]) + 1, 13)
        return o
    return Block(nat, draw, .3)
def Cards(*items, cols=None):
    """(題, 文) のカード。題の先頭の ①… は番号の丸、bad:/ok: は色"""
    def lay(w):
        n = cols or min(len(items), max(1, int(w // 210))); cw = (w - 14 * (n - 1)) / n; rows = []
        for i in range(0, len(items), n):
            rs = [(t, wrap(b, cw - 28, 19) if b else []) for t, b in items[i:i + n]]
            rows.append((rs, max(42 + len(b) * 26 + (8 if b else 0) for _, b in rs)))
        return n, cw, rows
    def nat(w): _, _, r = lay(w); return sum(h for _, h in r) + 14 * (len(r) - 1)
    def draw(x, y, w, h):
        n, cw, rows = lay(w); ex = min(16, max(0, h - nat(w)) / (len(rows) + 1)); y += (h - nat(w) - ex * (len(rows) - 1)) / 2; o = ''
        for rs, rh in rows:
            for i, (t, b) in enumerate(rs):
                m = re.match(r'(bad|ok):', t); tone = m[1] if m else ''; t = t[4 if tone == 'bad' else 3:] if tone else t
                nn = t[0] if t[0] in NUMS else ''; t = t[1:].strip() if nn else t
                c = BAD if tone == 'bad' else A[0] if tone or nn else INK; xx = x + i * (cw + 14); fs = 21
                while tw(t, fs) > cw - 28 - (34 if nn else 0) and fs > 16: fs -= 1
                if tw(t, fs) > cw - 24 - (34 if nn else 0): raise FigError('カードの題が長い：' + t)
                o += rect(xx, y, cw, rh, 10, '#FDECEA' if tone == 'bad' else '#FFFFFF', c if c != INK else LINE, 2, '', ' data-card="1"')
                if nn: o += num(xx + 26, y + 23, NUMS.index(nn) + 1, 14)
                o += text(xx + 14 + (34 if nn else 0), y + 30, t, fs, c, bold=True)
                for j, l in enumerate(b): o += text(xx + 14, y + 58 + j * 26, l, 19, SUB if tone != 'bad' else BAD)
            y += rh + 14 + ex
        return o
    return Block(nat, draw)
def Tbl(head, *rows, w0=None, hi=()):
    """図の中の小さな表。w0 は列の幅の比"""
    def lay(w):
        n = len(head); r = w0 or [1] * n; cw = [w * v / sum(r) for v in r]
        R = [[wrap(c, cw[i] - 22, 19) for i, c in enumerate(row)] for row in rows]
        return cw, R, [max(len(c) for c in row) * 25 + 15 for row in R]
    def nat(w): return 40 + sum(lay(w)[2])
    def draw(x, y, w, h):
        cw, R, H = lay(w); n = nat(w); ex = min(12, max(0, h - n) / len(R)); H = [v + ex for v in H]; n += ex * len(R); y += (h - n) / 2
        o = rect(x, y, w, n, 10, extra=' data-card="1"') + rect(x, y, w, 40, 10, ZONE['gray'][2], ZONE['gray'][2], 0); xx = x
        for i, t in enumerate(head): o += text(xx + 12, y + 27, t, 19, '#FFFFFF', bold=True); xx += cw[i]
        yy = y + 40
        for k, row in enumerate(R):
            if k in hi: o += rect(x + 2, yy + 1, w - 4, H[k] - 2, 4, '#E8EEF9', '#E8EEF9', 0)
            elif k: o += '<path data-deco="1" d="M%.1f %.1f h%.1f" stroke="#D0D7DE" stroke-width="1.5"/>' % (x, yy, w)
            xx = x
            for i, ls in enumerate(row):
                t0 = yy + (H[k] - len(ls) * 25) / 2 + 19
                for j, l in enumerate(ls): o += text(xx + 12, t0 + j * 25, l, 19, A[0] if k in hi else INK, bold=i == 0 or k in hi)
                xx += cw[i]
            yy += H[k]
        return o
    return Block(nat, draw)
class F:
    """色の枠。F(題, 中身…, color=, w=幅の比, ic=アイコン)"""
    def __init__(s, title, *blocks, color='cyan', w=1, ic=None): s.title, s.blocks, s.color, s.w, s.ic = title, blocks, color, w, ic
    def nat(s, w): return 52 + sum(b.nat(w - 32) for b in s.blocks) + 14 * (len(s.blocks) - 1) + 14
    def draw(s, x, y, w, h):
        n = s.nat(w)
        if n > h + 1: raise FigError('枠「%s」が %d 高すぎる' % (s.title, n - h))
        o = zone(x, y, w, h, s.title, s.color, s.ic); ex = h - n; tot = sum(b.stretch for b in s.blocks); yy = y + 52
        for b in s.blocks:
            bh = b.nat(w - 32) + ex * b.stretch / tot; o += b.draw(x + 16, yy, w - 32, bh); yy += bh + 14
        return o

def defs():
    return '<defs>' + ''.join('<marker id="%s" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="%s"/></marker>' % m
                              for m in (('dmN', SUB), ('dmA', A[0]), ('dmB', BAD), ('dmM', LINE))) + '</defs>'
def svg(w, h, inner, label, cls):
    return '<svg class="%s" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">%s<g font-family="%s">%s</g></svg>' % (
        cls, w, h, w, h, html.escape(label), defs(), FONT, inner)

def side(x, y, spec, good, chip_items=(), zones=None, frame='東京リージョン', fcolor='region'):
    W, H = 768, 396
    o = zone(0, 0, W, H, frame, fcolor); top = 50 if frame else 12
    ch = chips(0, 0, W - 40, None, chip_items) + 14 if chip_items else 0
    o += flow(10, top, W - 20, H - top - ch - 12, spec, good, zones)
    if chip_items: o += chips(20, H - ch - 8, W - 40, ch, chip_items, 'ok' if good else 'bad')
    return '<g transform="translate(%d %d)">%s</g>' % (x, y, o)
def compare(wrong, right, need, bad, good):
    tint = '#%02X%02X%02X' % tuple(round(255 - (255 - int(A[0][i:i + 2], 16)) * .08) for i in (1, 3, 5))
    o = rect(0, 0, 1664, 54, 12, '#FFFFFF', '#D0D7DE') + rect(10, 8, 232, 38, 8, A[0], A[0], 0) + text(126, 35, '求められていること', 22, '#FFFFFF', 'middle', True)
    if tw(need, 24) > 1380: raise FigError('求められていることが長い：' + need)
    o += text(258, 36, need, 24, bold=True)
    for x, f, st, sw, lab, c, t in ((0, '#F3F1EC', '#DDD8CF', 2, '✕ よくある間違い', BAD, wrong), (872, tint, A[0], 3, '✓ 正しい設計', A[0], right)):
        o += rect(x, 70, 792, 470, 22, f, st, sw, '', ' data-frame="1"'); w = tw(lab, 22) + 38
        o += rect(x + 14, 80, w, 40, 20, c, c, 0) + text(x + 14 + w / 2, 108, lab, 22, '#FFFFFF', 'middle', True); W = tw(t, 22) * 1.03 + 26
        if W > 760 - w: raise FigError('間違い・正しい設計の題が長い：' + t)
        o += rect(x + 24 + w, 80, W, 40, 10, '#FFFFFF', c) + text(x + 37 + w, 108, t, 22, c, bold=True)
    o += side(12, 132, good=False, **bad) + side(884, 132, good=True, **good)
    o += rect(804, 277, 56, 56, 28, A[0], A[0], 0) + '<path data-deco="1" d="M816 305 H846 M834 292 L848 305 L834 318" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(1664, 540, o, '左：%s。右：%s' % (wrong, right), 'carded cmp2')

def steps_panel(x, y, w, h, title, steps):
    """番号つきの説明。steps は文か (見出し, 文)。題は、図の番号の説明だと分かる文にする"""
    if title in ('図の流れ', '番号の説明'): title = '%s：左の図の番号 %s の説明' % (title.replace('番号の説明', '図の説明'), '1' if len(steps) == 1 else '1〜%d' % len(steps))
    S = [s if isinstance(s, tuple) else ('', s) for s in steps]
    for fs, lh, gap in ((27, 38, 20), (26, 37, 18), (25, 35, 18), (24, 34, 16), (23, 33, 16), (22, 31, 13), (21, 29, 11), (20, 27, 9)):
        R = [(wrap(a, w - 80, fs) if a else [], wrap(s, w - 80, fs)) for a, s in S]; need = 60 + sum((len(a) + len(r)) * lh + gap for a, r in R)
        if need <= h: break
    else: raise FigError('図の流れが %d 高すぎる' % (need - h))
    ex = min(26, (h - need) / len(R)); yy = y + 62 + ex / 2
    o = rect(x, y, w, h, 14, extra=' data-card="1"') + rect(x, y, w, 52, 14, A[0], A[0], 0) + rect(x, y + 30, w, 22, 0, A[0], A[0], 0, '', ' data-deco="1"') + text(x + 20, y + 36, title, 24 if tw(title, 24) < w - 36 else 22, '#FFFFFF', bold=True)
    for i, (a, r) in enumerate(R):
        g = num(x + 34, yy + lh / 2, i + 1, 15 if fs < 24 else 17)
        for j, l in enumerate(a + r): g += text(x + 62, yy + lh * (j + .74), l, fs, A[0] if j < len(a) else INK, bold=j < len(a))
        o += '<g class="stepc" data-n="%d"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="transparent"/>%s</g>' % (i + 1, x + 8, yy - 4, w - 16, (len(a) + len(r)) * lh + 8, g); yy += (len(a) + len(r)) * lh + gap + ex
    return o
def stack(rows, x, y, w, h):
    """枠を段に積む。段の高さは中身から決め、余りを配る"""
    rows = [r if isinstance(r, (list, tuple)) else [r] for r in rows]; g = 18
    def ws(r): t = sum(f.w for f in r); return [(w - g * (len(r) - 1)) * f.w / t for f in r]
    nat = [max(f.nat(v) for f, v in zip(r, ws(r))) for r in rows]; ex = h - sum(nat) - g * (len(rows) - 1)
    if ex < -1: raise FigError('図が %d 高すぎる（段の高さ %s）' % (-ex, [round(v) for v in nat]))
    o = ''
    for r, n in zip(rows, nat):
        H = n + ex / len(rows); xx = x
        for f, v in zip(r, ws(r)): o += f.draw(xx, y, v, H); xx += v + g
        y += H + g
    return o
def mech(rows, steps, label, frame='東京リージョン', fcolor='region', wide=1130, H=720, panel='図の流れ'):
    o = zone(0, 0, wide, H, frame, fcolor); top = 54 if frame else 16
    o += stack(rows, 16, top, wide - 32, H - top - 16) + steps_panel(wide + 24, 0, 1664 - wide - 24, H, panel, steps)
    return svg(1664, H, o, label, 'mech')

def goal(zones, links, label, H=770, frame='東京リージョン'):
    """完成図。zones=[(題, 色, 幅の比, [部品…])]、部品 = "①s3:名前|直した所"（id は出た順の a, b, c…）、links=["a>b", "c>f:SQL"]（隣り合う枠の間だけ）"""
    o = zone(0, 0, 1664, H, frame, 'region'); g = 74; W = 1664 - 32 - g * (len(zones) - 1); tot = sum(z[2] for z in zones); x = 16; pos = {}; k = 0; body = ''; gx = []
    for zi, (t, col, r, ns) in enumerate(zones):
        w = W * r / tot; body += zone(x, 54, w, H - 70, t, col); ih = 88; sp = (H - 70 - 52 - ih * len(ns)) / (len(ns) + 1)
        if sp < 8: raise FigError('完成図の枠に部品が多い：' + t)
        yy = 54 + 48 + sp
        for n in ns:
            (tone, nn, kind, nm, sb), _ = parse(n)[0][0]; cx = x + 14
            body += rect(cx, yy, w - 28, ih, 12, '#FFFFFF', A[0] if nn else '#D0D7DE', 2, '', ' data-card="1"') + icon(cx + 8, yy + 9, kind, 70)
            if nn: body += num(cx + 12, yy + 10, NUMS.index(nn) + 1, 16)
            aw = w - 28 - 98; fs, f2 = 24, 19
            while tw(nm, fs) > aw and fs > 17: fs -= 1
            ls = wrap(sb, aw, f2) if sb else []
            if len(ls) > 2: f2 = 17; ls = wrap(sb, aw, f2)
            if tw(nm, fs) > aw + 2 or len(ls) > 2: raise FigError('完成図の部品が長い：%s|%s' % (nm, sb))
            y0 = yy + (ih - 28 - len(ls) * 24) / 2
            body += text(cx + 90, y0 + 23, nm, fs, INK, bold=True)
            for j, l in enumerate(ls): body += text(cx + 90, y0 + 48 + j * 24, l, f2, A[0] if nn else SUB, bold=bool(nn))
            pos['abcdefghijklmnopqrstuvwxyz'[k]] = (zi, cx, cx + w - 28, yy + ih / 2); k += 1; yy += ih + sp
        gx.append(x + w); x += w + g
    n_in, n_out, lane = {}, {}, {}
    P = []
    for s in links:
        a, b = re.split('>', s.split(':')[0]); t = s.partition(':')[2]; P.append((a, b, t))
        if pos[b][0] - pos[a][0] != 1: raise FigError('線は隣の枠へだけ：' + s)
        n_in.setdefault(b, []).append(a); n_out.setdefault(a, []).append(b)
    lines = labs = ''
    for a, b, t in P:
        za, _, xa, ya = pos[a]; zb, xb, _, yb = pos[b]
        ya += (n_out[a].index(b) - (len(n_out[a]) - 1) / 2) * 18; yb += (sorted(n_in[b], key=lambda q: pos[q][3]).index(a) - (len(n_in[b]) - 1) / 2) * 18
        i = lane[za] = lane.get(za, -1) + 1; cnt = sum(1 for q in P if pos[q[0]][0] == za and abs(pos[q[0]][3] - pos[q[1]][3]) > 1) or 1
        mx = gx[za] + 14 + (g - 34) * ((i + .5) / max(cnt, i + 1))
        lines += path([(xa + 2, ya), (xb - 6, yb)] if abs(ya - yb) < 2 else [(xa + 2, ya), (mx, ya), (mx, yb), (xb - 6, yb)], A[0], 3)
    return svg(1664, H, o + body + lines + labs, label, 'carded newfig')
def pillars(cols, label, H=640):
    """全体のしくみ：3〜4 本の柱。cols=[(題, 色, 流れ, [文…])]"""
    n = len(cols); w = (1664 - 20 * (n - 1)) / n; o = ''
    for i, (t, col, spec, says) in enumerate(cols):
        o += F(t, Flow(spec), *[Say(s) for s in says], color=col).draw(i * (w + 20), 0, w, H)
    return svg(1664, H, o, label, 'carded')
