#!/usr/bin/env python3
"""SCS-C03 のデッキを、内容だけを書いた原稿（tools/make/scs/scs_1a.py など）から組み立てる。
使い方： python3 tools/make/scs/scs_make.py scs_1a [scs_1b ...]
図は、部品を列と行に置き、線でつなぐだけで書く（F・M・N・E）。枠（CSS・動き）は既存のデッキ dea-4a から読む。"""
import glob, html, importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
sys.path.insert(0, HERE)
import awsfig, figui
AC, TINT, LIGHT, RED = '#166534', '22,101,52', '#E6F3EA', '#B42318'
CIRC = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
esc = lambda s: html.escape(s, quote=False)

PROB = []
def chk(ok, *msg):                              # 直す所をためて、最後にまとめて出す
    if not ok: PROB.append(msg[0] if len(msg) == 1 else msg)
# ---- 原稿の部品 ----
class O:
    def __init__(s, **k): s.__dict__.update(k)
def N(id, kind, label, sub='', c=0, r=0, bad=0): return O(id=id, kind=kind, label=label, sub=sub, c=c, r=r, bad=bad)
def E(a, b, t='', tone=''): return O(a=a, b=b, t=t, tone=tone)
def F(n, e, chips=()): return O(n=n, e=e, chips=chips)
def M(title, n, e, steps): return O(title=title, n=n, e=e, steps=steps)
def T(title, head, rows, hi, note): return O(title=title, head=head, rows=rows, hi=hi, note=note)
def Q(stem, right, why, wrong, code=None): return O(stem=stem, right=right, why=why, wrong=wrong, code=code)
def Code(svc, title, cap, lang, text, notes): return O(svc=svc, title=title, cap=cap, lang=lang, text=text, notes=notes)
def A(id, kind, label, c, r, nums, now, fixed): return O(id=id, kind=kind, label=label, c=c, r=r, nums=nums, now=now, fixed=fixed, sub='', bad=0)
# 短い書き方（1.2 から使う）。部品 'id アイコン 名前|補足 列,行'（末尾の ! は赤）を ; で、線 'a>b'（!＝赤、:1＝番号、=文字）を空白で区切る
def _n(t):
    out = []
    for x in filter(None, (y.strip() for y in t.replace(chr(10), ' ').split(';'))):
        m = re.match(r'(\w+) ([\w-]+) (.+?) (\d),(\d)(!?)$', x); assert m, ('部品の書き方', x)
        lb, _, sb = m[3].partition('|'); out.append(N(m[1], m[2], lb.strip(), sb.strip(), int(m[4]), int(m[5]), 1 if m[6] else 0))
    return out
def _e(t):
    out = []
    for x in t.split():
        m = re.match(r'(\w+)>(\w+)(?::(\d+)|=([^!]+))?(!?)$', x); assert m, ('線の書き方', x)
        out.append(E(m[1], m[2], int(m[3]) if m[3] else (m[4] or ''), 'bad' if m[5] else ''))
    return out
_s = lambda x: tuple(y.strip() for y in x.split('｜'))
def f(n, e, *chips): return F(_n(n), _e(e), list(chips))
def m(title, n, e, *steps): return M(title, _n(n), _e(e), [_s(x) for x in steps])
def t(title, head, rows, hi, note): return T(title, _s(head), [_s(x) for x in rows.strip().split('\n')], hi, note)
def q(stem, right, why, *wrong, code=None): return Q(stem, right, why, [_s(x) for x in wrong], code)
def code(svc, title, cap, lang, text, *notes): return Code(svc, title, cap, lang, text, list(notes))
class Deck:
    def __init__(s, id, task, short, **k): s.id, s.task, s.short, s.cases = id, task, short, []; s.__dict__.update(k)
    def case(s, n, title, **k): assert n == len(s.cases) + 1, n; k.setdefault('code', None); s.cases.append(O(n=n, title=title, **k))

# ---- 見直しの原稿（detail/<番号>.txt）：題、公式の書き方の図、「詳しく」 ----
HEAD = {'場': '場面', '仕': 'しくみと設定', '違': 'ほかの選択肢との違い', '試': '試験での問われ方', '注': '注意', '覚': '覚えること'}
def read_detail(id):
    """@番号 題 / L・R・M・G 図 / MT・CT・TT 続きの題 / S 番号の順の説明 / 比・図・コ・表・問1・問2|仕 …|違 …|試 …|注 …"""
    p = f'{HERE}/detail/{id}.txt'; out = {}; cur = None
    if not os.path.exists(p): return out
    for l in open(p, encoding='utf-8'):
        l = l.rstrip()
        if not l or l.startswith('#'): continue
        k, _, v = l.partition(' ')
        if k.startswith('@'): cur = out[k[1:]] = {'title': v, 'S': [], 'd': {}}; continue
        m = re.match(r'(比|図|コ|表|問1|問2)\|(.*)$', l)
        if m: cur['d'][m[1]] = [(x[0], x[2:].strip()) for x in re.split(r'[|](?=[場仕違試注覚] )', m[2])]; assert all(a in HEAD for a, _ in cur['d'][m[1]]), l; continue
        if k == 'S': cur['S'] += [_s(v)]
        else: assert k in ('L', 'R', 'M', 'G', 'MT', 'CT', 'TT', 'P'), l; cur[k] = v
    return out
def sents(t, lim=84):                            # 文を 80 字ほどの項目にまとめる
    out = []
    for x in re.findall(r'[^。]+。(?:」と?[^。]*。)?|[^。]+$', t):
        if out and len(out[-1]) + len(x) <= lim: out[-1] += x
        else: out.append(x)
    return out
def group(items):                                # [(見出しの字か名前, 文)] → [(見出し, [文])]
    out = []
    for k, x in items:
        h = HEAD.get(k, k)
        if out and out[-1][0] == h: out[-1][1].append(x)
        else: out.append((h, [x]))
    order = list(HEAD.values()); return sorted(out, key=lambda q: order.index(q[0]) if q[0] in order else -1) if all(q[0] in order for q in out) else out

# ---- 文字の幅と折り返し ----
WID = json.load(open(ROOT + '/tools/make/parts/width.json', encoding='utf-8'))   # BIZ UDPGothic の字幅（100 分率）
def tw(t, fs): return sum(WID.get(c, 100) for c in t) * fs / 100
AFTER = set('、。）」はがをにでとのもやへ・')
def wrap(t, w, fs):
    tk = re.findall(r'[A-Za-z0-9_.:/%\-+()]+|[ァ-ヶー]+|.', t); L, cur = [], []
    for x in tk:
        if cur and tw(''.join(cur) + x, fs) > w:
            k = len(cur)
            for j in range(len(cur) - 1, max(0, len(cur) - 5), -1):
                if cur[j] in AFTER: k = j + 1; break
            rest = cur[k:] + [x]
            while rest and rest[0] in '、。）」ゃゅょっャュョッー' and k > 1: k -= 1; rest = cur[k:] + [x]
            L.append(''.join(cur[:k]).strip()); cur = rest
        else: cur.append(x)
    if cur: L.append(''.join(cur).strip())
    if len(L) > 1 and len(L[-1]) <= 3 and w > 200:
        L2 = wrap(t, w * .93, fs)
        if len(L2) == len(L): return L2
    return L

# ---- 図 ----
def rect(x, y, w, h, rx=8, fill='#FFFFFF', st='#D0D7DE', sw=1.5, extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{st}" stroke-width="{sw}"{extra}/>'
def txt(x, y, t, fs=24, c='#1F2328', b=0, a='middle'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{700 if b else 400}" fill="{c}" text-anchor="{a}">{esc(t)}</text>'
def pill(x, y, t, c, fs=20): return rect(x, y, tw(t, fs) + 28, 36, 18, c, c, 0) + txt(x + 14, y + 25, t, fs, '#FFFFFF', 1, 'start')
def pill2(x, y, t, c, fs=20): return rect(x, y, tw(t, fs) * 1.05 + 32, 36, 18, c, c, 0) + txt(x + 16, y + 25, t, fs, '#FFFFFF', 1, 'start')
def chip(cx, y, t, bad, fs=22):
    w = tw(t, fs) + 32; c = RED if bad else AC
    return rect(cx - w / 2, y, w, 42, 8, '#FDECEA' if bad else LIGHT, c, 2, ' stroke-dasharray="6 4"' if bad else '') + txt(cx, y + 29, t, fs, c, 1)
def num(cx, cy, n, c=AC): return f'<rect x="{cx-17:.1f}" y="{cy-17:.1f}" width="34" height="34" rx="17" fill="{c}" stroke="#FFFFFF" stroke-width="2"/>' + f'<text x="{cx:.1f}" y="{cy+7.5:.1f}" font-size="21" font-weight="700" fill="#FFFFFF" text-anchor="middle" data-num="1">{n}</text>'
MK = ''.join(f'<marker id="dm{k}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for k, c in (('N', '#57606A'), ('A', AC), ('B', RED)))
def frame(x, y, w, h, label, fill='#E6F4F4', st='#00A4A6', pc='#00838A', dash=1): return rect(x, y, w, h, 14, fill, st, 2.5, (' stroke-dasharray="8 6"' if dash else '') + ' data-frame="1"') + (pill(x + 12, y + 10, label, pc) if label else '')
ICONS = set(); ME = sys.modules[__name__]
SVC, TM, CS = {}, {}, {}                         # 図のホバーの説明 {鍵: [公式名, 説明, URL]}／用語の説明／{ケースの番号: (目印, 題)}
def case_href(n): return '#' + CS[n][0]
def case_tip(n): return f'ケース{n}：{CS[n][1]}（選ぶと、このケースに移動します）'
def cref(n, t=''): return f'<a class="cref" href="{case_href(n)}">{t or "ケース" + str(n)}</a>'
def node(n, cx, cy, maxw, size=72, good=None, fs=24, tag=None):
    """cy はアイコンの中心。戻り値は (svg, 札の下端, 札の半幅)"""
    ICONS.add(n.kind); h = size / 2; f1 = fs
    while tw(n.label, f1) + 24 > maxw and f1 > 18: f1 -= 1
    chk(tw(n.label, f1) + 20 <= maxw + 4, ('名前が長い', n.label, maxw))
    f2 = 20
    while n.sub and tw(n.sub, f2) + 20 > maxw and f2 > 17: f2 -= 1
    chk(not n.sub or tw(n.sub, f2) + 16 <= maxw + 6, ('補足が長い', n.sub, maxw))
    c = RED if n.bad else '#1F2328'; st = RED if n.bad else (AC if good else '#D0D7DE')
    w = max(tw(n.label, f1) + 26, tw(n.sub, f2) + 24 if n.sub else 0, 84); H = 68 if n.sub else 40; y = cy + h + 6
    s = rect(cx - h, cy - h, size, size, 10, '#FFFFFF', '#FFFFFF', 0) + f'<use href="#aws-{n.kind}" x="{cx-h+3:.1f}" y="{cy-h+3:.1f}" width="{size-6}" height="{size-6}"/>'
    s += rect(cx - w / 2, y, w, H, 8, '#FFFFFF', st, 2 if n.bad or good else 1.5, ' data-card="1"') + txt(cx, y + 29, n.label, f1, c, 1)
    if n.sub: s += txt(cx, y + 57, n.sub, f2, RED if n.bad else '#57606A')
    return s, y + H, w / 2
def route(a, b, P, occ, size):
    """部品 a から b への直角の線。間のマスに部品が無い道を選ぶ"""
    ax, ay, ab, aw = P[a.id]; bx, by, bb, bw = P[b.id]; h = size / 2 + 5
    free = lambda r, c1, c2: not any((c, r) in occ for c in range(min(c1, c2) + 1, max(c1, c2)))
    if a.c == b.c:
        return [(ax, ab + 3), (bx, by - h)] if b.r > a.r else [(ax, ay - h), (bx, bb + 5)]
    d = 1 if b.c > a.c else -1; sx, ex = ax + d * h, bx - d * h
    if a.r == b.r: return [(sx, ay), (ex, by)] if free(a.r, a.c, b.c) else [(ax, ay - h), (ax, ay - h - 14), (bx, ay - h - 14), (bx, by - h)]
    cols = sorted({p.c for p in occ.values()})
    def gap(c, dd):                              # 列 c の dd 側のすき間の中央
        o = [x for x in cols if (x - c) * dd > 0]; o = o[0] if dd > 0 else o[-1]
        e1 = max(q[0] + dd * q[3] for q in [P[p.id] for p in occ.values() if p.c == c]) if dd > 0 else min(q[0] - q[3] for q in [P[p.id] for p in occ.values() if p.c == c])
        e2 = min(q[0] - q[3] for q in [P[p.id] for p in occ.values() if p.c == o]) if dd > 0 else max(q[0] + q[3] for q in [P[p.id] for p in occ.values() if p.c == o])
        return (e1 + e2) / 2
    if free(b.r, a.c, b.c): m = gap(a.c, d)
    elif free(a.r, a.c, b.c): m = gap(b.c, -d)
    else: chk(0, f'線の道が無い {a.id}->{b.id}'); m = gap(a.c, d)
    return [(sx, ay), (m, ay), (m, by), (ex, by)]
def line(pts, tone):
    c = {'bad': RED, 'good': AC}.get(tone, '#57606A'); k = {'bad': 'B', 'good': 'A'}.get(tone, 'N')
    return '<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f'" fill="none" stroke="{c}" stroke-width="3.5" marker-end="url(#dm{k})" stroke-linejoin="round"' + (' stroke-dasharray="9 6"' if tone == 'bad' else '') + '/>'
def longest(pts):
    i = max(range(len(pts) - 1), key=lambda i: abs(pts[i][0] - pts[i + 1][0]) + abs(pts[i][1] - pts[i + 1][1])); return ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
def graph(ns, es, X, Y, maxw, size, good=False, tone='good', fs=24):
    P, occ, body = {}, {}, ''
    for n in ns:
        assert (n.c, n.r) not in occ, ('重なり', n.id)
        s, b, w = node(n, X[n.c], Y[n.r], maxw, size, good and not n.bad, fs); body += s; P[n.id] = (X[n.c], Y[n.r], b, w); occ[n.c, n.r] = n
    by = {n.id: n for n in ns}; ln = mk = ''; used = {x for e in es for x in (e.a, e.b)}
    for n in ns: chk(not es or n.id in used, '線の無い部品', n.label, n.sub)
    for e in es:
        p = route(by[e.a], by[e.b], P, occ, size); ln += line(p, e.tone or tone); cx, cy = longest(p)
        if isinstance(e.t, int): mk += num(cx, cy, e.t)
        elif e.t: w = tw(e.t, 20) + 20; mk += rect(cx - w / 2, cy - 44, w, 32, 8) + txt(cx, cy - 21, e.t, 20)
    return ln + body + mk
def svg(cls, w, h, label, g): return f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}"><defs>{MK}</defs><g font-family="BIZ UDPGothic, sans-serif">{g}</g></svg>'
def side(f, bad, lab, also=''):
    if isinstance(f, str): return awsfig.draw(ME, f, 'side', lab, also)
    two = max(n.r for n in f.n) > 0; g = frame(0, 0, 768, 396, lab); cs = max(n.c for n in f.n)
    X = [130, 384, 638] if cs == 2 else [210, 558]; Y = [88, 268] if two else [124, 0]
    g += graph(f.n, f.e, X, Y, 236 if cs == 2 else 300, 68 if two else 84, not bad, 'bad' if False else ('' if bad else 'good'))
    ys = [274, 330] if len(f.chips) == 2 else [300]
    if two and f.chips: ys = [342]
    for y, t in zip(ys, f.chips): chk(not two or 'two' == '', ('2 段の図に注記は置けない', t)); g += chip(384, y, t, bad)
    return g
def compare(c):
    g = rect(0, 0, 1664, 54, 12) + rect(10, 8, 232, 38, 8, AC, AC, 0) + txt(126, 35, '求められていること', 22, '#FFFFFF', 1) + txt(258, 36, c.need, 24, b=1, a='start')
    chk(tw(c.need, 24) < 1390, '要件が長い', c.need)
    for x, bad, t, st, f, fill in ((0, 1, c.wrong, RED, c.L, '#F3F1EC'), (872, 0, c.right, AC, c.R, '#EAF3EE')):
        g += rect(x, 70, 792, 470, 22, fill, '#DDD8CF' if bad else st, 2 if bad else 3, ' data-frame="1"'); hd = '✕ よくある間違い' if bad else '✓ 正しい設計'; w = tw(hd, 22) + 36
        tl = tw(t, 22) * 1.03 + 30; chk(tl <= 760 - w, ('比較の札が長い', t))
        g += rect(x + 14, 80, w, 40, 20, st, st, 0) + txt(x + 14 + w / 2, 108, hd, 22, '#FFFFFF', 1) + rect(x + 24 + w, 80, tl, 40, 10, '#FFFFFF', st) + txt(x + 38 + w, 108, t, 22, st, 1, 'start')
        if isinstance(f, str): g += rect(x + 8, 128, 776, 404, 14, '#FFFFFF', '#FFFFFF', 0, ' data-frame="1"')
        g += f'<g transform="translate({x+12} 132)">{side(f, bad, getattr(c, "place", "みなと商店の AWS 環境") if not isinstance(f, str) else f"ケース{c.n}の{'間違い' if bad else '正しい設計'}", c.R if bad else c.L)}</g>'
    g += f'<rect x="804" y="277" width="56" height="56" rx="28" fill="{AC}"/><path d="M816 305 H846 M834 292 L848 305 L834 318" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg('carded cmp2', 1664, 540, f'左：{c.wrong}。右：{c.right}', g)
def mech(m):
    """左に図、右に番号の説明。線・線の番号・右の説明に同じ data-n を付け、どれかにマウスを置くと、同じ番号だけが目立つ"""
    if isinstance(m.n, str): g = awsfig.draw(ME, m.n, (1090, 700), '図：' + m.title)
    else: rows = max(n.r for n in m.n); Y = [118, 338, 558] if rows == 2 else ([190, 470] if rows == 1 else [300]); g = frame(0, 0, 1090, 700, 'みなと商店の AWS 環境') + graph(m.n, m.e, {0: 160, 1: 352, 2: 545, 3: 738, 4: 930}, Y, 270 if not any(n.c % 2 for n in m.n) else 180, 84)
    x, w = 1114, 550; g += rect(x, 0, w, 700, 14, '#FBF4E6', '#B7791F', 2.5, ' data-frame="1"') + pill2(x + 12, 10, f'図の流れ：左の図の番号 1〜{len(m.steps)} の説明', '#975A16')
    blocks = [(h, wrap(t, w - 64, 23)) for h, t in m.steps]; hs = [54 + 33 * len(l) for _, l in blocks]; gap = min(26, (700 - 62 - sum(hs)) / len(hs)); chk(gap >= 7, ('手順の文が長い', m.title, gap)); y = 62
    for i, ((h, l), H) in enumerate(zip(blocks, hs), 1):
        chk(tw(h, 24) <= 462, ('手順の見出しが長い', h))
        g += f'<g class="stepc" data-n="{i}" tabindex="0">' + rect(x + 14, y, w - 28, H, 10, extra=' data-card="1"') + num(x + 40, y + 25, i) + txt(x + 66, y + 34, h, 24, AC, 1, 'start')
        for k, s in enumerate(l): g += txt(x + 32, y + 67 + 33 * k, s, 23, a='start')
        g += '</g>'; y += H + gap
    if isinstance(m.n, str): n = {int(v) for v in re.findall(r':(\d+)', m.n.split('|')[2])}; chk(n == set(range(1, len(m.steps) + 1)), ('図の番号と、番号の説明が合わない', m.title, sorted(n), len(m.steps)))
    return svg('mech', 1664, 700, m.title, g)
def arch(D, fixed):
    """章の全体の構成図。fixed=False はいまの状態（赤い札）、True は直したあと"""
    if 'G' in D.dt.get('図', {}):
        g = awsfig.draw(ME, D.dt['図']['G'], (1220, 770), '全体の図', '', {a.id: a.nums for a in D.arch}, {a.id: (a.fixed if fixed else a.now) for a in D.arch}, not fixed)
        ids = set(awsfig.parts(D.dt['図']['G'])); chk({a.id for a in D.arch if a.nums} <= ids, ('全体の図に番号のある部品がない', [a.id for a in D.arch if a.nums and a.id not in ids]))
        L = [(c.n, c.right if fixed else c.wrong) for c in D.cases]; used = {n for a in D.arch for n in a.nums}; chk(used == {n for n, _ in L}, ('全体の図に無いケース', sorted({n for n, _ in L} - used)))
        return '<div class="ep withnum">' + svg('carded newfig', 1220, 770, ('正しい設計にした構成' if fixed else 'いまの構成') + f'（タスク {D.task}）。札の「ケース1」などは、その{"設計を学ぶ" if fixed else "問題を直す"}ケースの番号', g) + f'<ol class="numlist {"goal" if fixed else "now"}{" many" if len(L) > 15 else ""}">' + ''.join(f'<li><a href="{case_href(n)}" data-c="{n}"><b>ケース{n}</b><span>{esc(x)}</span></a></li>' for n, x in L) + '</ol></div>'
    g = frame(0, 0, 1664, 770, 'みなと商店の AWS 環境'); X = [150 + 272.8 * i for i in range(6)]; Y = [118, 354, 590]; ln = body = mk = ''; P, occ = {}, {}
    for z in D.zones: g += frame(X[z[1]] - 134, Y[z[2]] - 62, X[z[3]] - X[z[1]] + 268, Y[z[4]] - Y[z[2]] + 226, '', '#EAF1F8', '#5A7FA8', dash=0)
    for n in D.arch:
        s, b, w = node(n, X[n.c], Y[n.r], 250, 72, fixed); body += s; t = n.fixed if fixed else n.now; f = 20
        while t and tw(t, f) + 20 > 256 and f > 16: f -= 1
        if t: chk(tw(t, f) + 14 <= 262, ('札が長い', t)); c = AC if fixed else RED; w2 = tw(t, f) + 20; body += rect(X[n.c] - w2 / 2, b + 5, w2, 34, 8, LIGHT if fixed else '#FDECEA', c, 1.5) + txt(X[n.c], b + 28, t, f, c, 1); b += 39
        for k, i in enumerate(n.nums): mk += num(X[n.c] + 46 + 34 * k, Y[n.r] - 28, i, AC if fixed else RED)
        P[n.id] = (X[n.c], Y[n.r], b, w); occ[n.c, n.r] = n
    by = {n.id: n for n in D.arch}
    for a, b in D.links: ln += line(route(by[a], by[b], P, occ, 72), 'good' if fixed else '')
    return '<div class="ep">' + svg('carded newfig', 1664, 770, ('直したあとの構成' if fixed else 'いまの構成') + f'（タスク {D.task}）。番号はケースの番号', g + ln + body + mk) + '</div>'

# ---- 文字とスライド ----
class Tips:
    def __init__(s, terms):
        s.t = terms; s.used = set(); ks = sorted(terms, key=len, reverse=True)
        s.rx = re.compile('|'.join((r'(?<![A-Za-z0-9])' if k[0].isascii() else '(?<![ァ-ヶー])') + re.escape(k) + (r'(?![A-Za-z0-9])' if k[-1].isascii() else '(?![ァ-ヶー])') for k in ks))
    def __call__(s, h, seen):                    # タグの外の文字だけに、1 枚で 1 回だけ説明を付ける
        def one(m):
            k = m[0]; s.used.add(k)
            if k in seen: return k
            seen.add(k); return f'<span class="tip" tabindex="0" data-tip="{html.escape(k + "：" + s.t[k])}">{k}</span>'
        return ''.join(p if p.startswith('<') else s.rx.sub(one, p) for p in re.split(r'(<[^>]+>)', h))
    def fig(s, v):                               # 図の中の文字にも、1 つの図で 1 回だけ説明を付ける。部品の札（svc）は札ごと説明が出るため、付けない
        seen = set()
        def one(m):
            k = m[0]
            if k in seen: return k
            seen.add(k); s.used.add(k); return f'<tspan class="tip" data-tip="{html.escape(k + "：" + s.t[k])}">{k}</tspan>'
        txts = lambda p: re.sub(r'(<text\b[^>]*>)([^<]*)(</text>)', lambda m: m[0] if 'data-num' in m[1] else m[1] + s.rx.sub(one, m[2]) + m[3], p)
        return ''.join(p if p.startswith('<g class="svc"') else txts(p) for p in re.split(r'(<g class="svc".*?</g>)', v, flags=re.S))
class Build:
    def __init__(s, D, terms): s.D, s.out, s.tip, s.part, s.strict = D, [], Tips(terms), f'{D.task} {D.short}', bool(D.dt)
    def add(s, body, note, sec='', part=None, case='', cls='', tip=True, slug=None):
        n = len(s.out) + 1; seen = set()
        if tip:                                  # 図は、図の中だけで数える。コードと見出しには付けない
            body = ''.join(s.tip.fig(p) if p.startswith('<svg') and 'role="img"' in p[:p.find('>')] else p if re.match(r'<(svg|pre|h2|ol class="numlist)', p) else s.tip(p, seen) for p in re.split(r'(<svg.*?</svg>|<pre.*?</pre>|<h2.*?</h2>|<ol class="numlist.*?</ol>)', body, flags=re.S))
        a = (f' data-case="{case}"' if case else '') + f' class="slide{" " + cls if cls else ""}" data-slug="{slug or "%02d" % n}"' + (f' data-section="{html.escape(sec)}"' if sec else '') + (f' data-part="{part or s.part}"' if sec else '')
        if isinstance(note, list):               # 見出しと箇条書きの「詳しく」
            det = '\n    <div class="detail" hidden>' + ''.join(f'<h4>{h}</h4><ul>' + ''.join(f'<li>{esc(x)}</li>' for x in L) + '</ul>' for h, L in note) + '</div>'
            size = sum(len(x) for _, L in note for x in L); chk(size <= (560 if n == 4 else 520), ('詳しくが長い', slug or n, case, size)); note = ''.join(f'【{h}】' + ''.join(L) for h, L in note)
        else: det = ''; chk(not s.strict, ('詳しくが散文', n, case))
        nt = esc(note); s.out.append(f'<section{a}>\n{body}\n    <div class="explain"><b>解説</b>{nt}</div>\n    <aside class="notes">{nt}</aside>\n    <span class="tip more" tabindex="0" data-tip="解説：{html.escape(note)}">詳しく</span>{det}\n</section>'); return n
def hl(line, lang):
    e = esc(line)
    if line.strip().startswith('#'): return f'<span class="c">{e}</span>'
    if lang == 'json': return re.sub(r'("[^"]*")(\s*:)?', lambda m: f'<span class="{"k" if m[2] else "s"}">{m[1]}</span>{m[2] or ""}', e)
    if lang == 'yaml': return re.sub(r'^(\s*-?\s*)([\w:.\-]+)(:)(?=\s|$)', r'\1<span class="k">\2</span>\3', e)
    if lang == 'sql': return re.sub(r'\b(SELECT|FROM|WHERE|AND|OR|GROUP BY|ORDER BY|LIMIT|COUNT|AS|DESC|IN|NOT|LIKE|BY|BETWEEN)\b', r'<span class="k">\1</span>', e)
    return re.sub(r'(--[a-z][\w-]*)', r'<span class="f">\1</span>', e)
def pre(c, size=0):
    L = c.text.strip('\n').split('\n'); tags = {l: i for i, (l, _) in enumerate(c.notes, 1)}; m = max(sum(1 if ord(x) > 0x2E80 else .6 for x in l) + (3 if i in tags else 0) for i, l in enumerate(L, 1))
    fs = min(26, int(800 / m) if m else 26, int(690 / len(L) / 1.65)); chk(fs >= 20, ('コードが大きい', c.title, fs))
    if size: return min(980, max(800, int(m * fs) + 90))        # コードの枠の幅
    return f'<pre style="font-size:{fs}px !important">' + ''.join(f'<span class="line{" hl" if i in tags else ""}"{f" data-n={chr(34)}{tags[i]}{chr(34)}" if i in tags else ""}>{hl(l, c.lang) or " "}{f"<span class=tag>{tags[i]}</span>".replace("class=tag", chr(99) + "lass=" + chr(34) + "tag" + chr(34)) if i in tags else ""}</span>' for i, l in enumerate(L, 1)) + '</pre>'
X_ = f'<svg class="mk x" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="{RED}"/><path d="M13 13 L27 27 M27 13 L13 27" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/></svg>'
O_ = f'<svg class="mk o" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="{AC}"/><path d="M11 21 L17 27 L29 14" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
OPS = re.compile(r'(Null|Condition|Bool(IfExists)?|(ForAnyValue:|ForAllValues:)?(String|Arn|Date|Numeric|Ip)\w*)$')     # IAM の条件演算子。見出しには、その中の条件キーを使う
def codelab(L, n, room=33):
    """コードの説明の見出し。枠に入る行はそのまま、長い行は、項目の名前（オプションやキー）だけにする。値だけの行は、その値を持つキーを上の行から探す"""
    def key(l):                                  # その行のキー。条件演算子の行は、中の条件キー。値が次の行にある行は、最後のキー
        ks = re.findall(r'"([^"\s]+)"\s*:', l); good = [k for k in ks if not OPS.match(k)] or ks
        return 'Principal' if {'Principal', 'AWS'} & set(ks) else (good[-1] if l.rstrip().endswith(':') else good[0]) if ks else None
    def up():                                    # 値だけの行の、上にあるキー
        ind = len(L[n - 1]) - len(L[n - 1].lstrip())
        for l in reversed(L[:n - 1]):
            if len(l) - len(l.lstrip()) < ind: 
                if key(l): return key(l)
                m = re.findall(r'([\w-]+):(?=\s|$)', l)
                if m: return m[-1]
    def clean(t):                                # 対になっていない括弧と引用符を落とす
        t = re.sub(r'^#\s+', '', t).replace(': ["', ': "') if t.count('[') > t.count(']') else re.sub(r'^#\s+', '', t)
        for o, c in ('{}', '[]', '()'):
            while t.endswith(c) and t.count(c) > t.count(o): t = t[:-1].rstrip()
            while t.startswith(o) and t.count(o) > t.count(c): t = t[1:].lstrip()
        for q in '"\'':
            if t.count(q) % 2: t = t[:-1].rstrip() if t.endswith(q) else t[1:] if t.startswith(q) else t
            if t.count(q) == 2 and t[0] == t[-1] == q: t = t[1:-1]
        return t
    t = re.sub(r'\s*\\$|[{,\[(]\s*$', '', L[n - 1].strip()).strip() or L[n - 1].strip()
    if t.endswith(':') and key(L[n - 1]): return key(L[n - 1])
    if re.fullmatch(r'"\d+"[\]}]*', t): return up() or clean(t)
    m = re.match(r'(?:[\w-]+:)?\d{12}:([^"\]]+)', t)                                 # ARN の途中で改行した行
    if m: return m[1].strip()
    if len(clean(t)) <= room: return clean(t)
    m = re.match(r'(--[\w-]+(?: (?!--)\S+)?)(?= --|$)', t)                          # --name value --other …
    if m and len(m[1]) <= room and "'" not in m[1]: return m[1]
    m = re.match(r'[\[{(]*("[^"]+": (?:"[^"]*"|\[[^\]]*\]|[\w.]+))', t)                # "key": value, …
    if m and len(m[1]) <= room: return m[1]
    m = re.match(r'"Service": "([^"]+)"', t)
    if m and len(m[1]) <= room: return m[1]
    if re.match(r'[\[{(]*"[^"]+"\s*:', t): return key(L[n - 1])
    if ' == ' in t: return t.lstrip('& ')
    for p in (r'(--[A-Za-z][\w-]+)', r'(-[a-z] [\w-]+)', r'(?:sudo )?aws [\w-]+ ([\w-]+)', r"'([^']+)'\s*=", r'((?:alert|drop|reject|pass) \w+) ', r'- !\w+ ([\w.]+)$', r'- "([^"]+)"$',
              r'-?\s*([A-Za-z_][\w.-]*):(?=\s|$|")', r'(?:WHERE |AND |&& |\()*([$\w.]+(?:\["\w+"\])?)\s*(?:[<>=]=?)', r'\S*?(\$\{[\w:.-]+\})'):
        m = re.match(p, t)
        if m: return m[1].strip()
    return (up() if t[0] in '"\'[' else None) or clean(t)
def chunks(L, n):
    k = -(-len(L) // n); q, r = divmod(len(L), k); out, i = [], 0
    for j in range(k): m = q + (j < r); out.append(L[i:i + m]); i += m
    return out
def pg(i, n): return f'（{i}/{n}）' if n > 1 else ''
def motif(ok):
    s = ''
    for r in range(5):
        for c in range(4):
            x, y = 60 + c * 195, 60 + r * 200; on = ok or (r * 4 + c) not in (6, 13); f = '#FAF8F3'
            s += f'<g transform="translate({x} {y})" opacity="{.95 if on and (r, c) in ((1, 1), (2, 2), (3, 0)) else .3 if on else .95}"><path d="M75 0 L150 26 V84 C150 128 112 154 75 168 C38 154 0 128 0 84 V26 Z" fill="{f if on else "none"}" stroke="{f}" stroke-width="6"{"" if on else " stroke-dasharray=" + chr(34) + "14 10" + chr(34)}/>' + (f'<path d="M44 84 L68 108 L110 60" fill="none" stroke="{AC}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>' if on else '') + '</g>'
    return s
WEIGHTS = [('検出', 16), ('インシデント対応', 14), ('インフラストラクチャのセキュリティ', 18), ('Identity and Access Management', 20), ('データ保護', 18), ('セキュリティ基盤とガバナンス', 14)]
GUIDE = 'https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html'

def two(a, *b):                                  # 章の扉・一覧・完成図：この章で学ぶこと／読み方
    return [('この章で学ぶこと', a if isinstance(a, list) else sents(a)), ('読み方', list(b))]
USE = 'このページの使い方'
def h1size(D, top):                              # 表紙と結びの題が、812px の枠に 1 行ずつで入る大きさ
    w = lambda x: sum(1 if ord(c) > 0x2E7F else WID.get(c, 100) / 100 for c in x) * 1.02
    return min(top, int(800 / max(w(x) for x in D.h1)))
def build(D):
    from scs_terms import TERMS
    ICONS.clear(); SVC.clear(); TM.clear(); CS.clear(); D.dt = read_detail(D.id.split('-')[1]); X = lambda c: D.dt.get(str(c.n), {'d': {}, 'S': []}); B = Build(D, dict(TERMS, **getattr(D, 'terms', {}))); t = D.task; TM.update(B.tip.t); CS.update({c.n: (f'c{t.replace(".", "-")}-{c.n}', X(c).get('title', c.right)) for c in D.cases}); dom = int(t[0]); C = D.cases; nq = 0; rng = {}; qno = {}
    cp = lambda tag: f'{t} {tag}'
    B.add(f'    <div class="panel-map bg" aria-hidden="true"><svg width="860" height="1080" viewBox="0 0 860 1080"><use href="#shields"/></svg></div>\n    <div class="copy"><p class="term">AWS SCS-C03 対策 ・ 分野 {dom} ・ タスク {t}</p><h1 style="font-size:{h1size(D, 84)}px">{D.h1[0]}<br><span class="accent">{D.h1[1]}</span></h1><p style="font-size:34px;color:var(--muted)">{D.lead}</p><p class="caption">{len(C)} のケース ・ 確認問題 {sum(len(c.quiz) for c in C)} 問</p></div>',
          [(USE, [f'SCS-C03 の分野{dom}「{WEIGHTS[dom-1][0]}」のうち、タスク{t}「{D.task_ja}」を扱います。', f'架空の会社「みなと商店」が成長する順に、{len(C)} のケースで、よくある間違いと正しい設計を比べます。', '各ページの右下の「詳しく」に、スライドの補足と、試験での問われ方があります。'])], cls='with-map', tip=False)
    B.add(f'    <h2>分野{dom}は採点の <span class="accent">{WEIGHTS[dom-1][1]}%</span>。このデッキはタスク {t}</h2>\n    <div class="bars">' + ''.join(f'<div class="row{" on" if i == dom else ""}"><span>{i}. {n}</span><div class="track"><div class="fill" style="width:{w/20*100:.0f}%"></div></div><span class="pct">{w}%</span></div>' for i, (n, w) in enumerate(WEIGHTS, 1)) +
          f'</div>\n    <div class="facts" style="gap:16px"><div class="fact"><b>50 + 15</b><span>採点＋採点外の問題</span></div><div class="fact"><b>750</b><span>合格ライン／1,000</span></div><div class="fact"><b>{len(D.items)} 項目</b><span>このデッキのスキル</span></div><div class="fact"><b>4 形式</b><span>択一・複数選択・並べ替え・対応付け</span></div></div>\n    <p class="caption">出典：AWS Certified Security - Specialty (SCS-C03) Exam Guide</p>',
          [(USE, ['採点される 50 問と、採点されない 15 問の、合わせて 65 問です。どの問題が採点されないかは、試験中に分かりません。', '合格は 1,000 点中 750 点です。分野ごとの合格点はなく、全体の点で決まります。', '回答しない問題は不正解になります。間違えても減点はないため、すべての問題に回答します。'])], 'SCS-C03 試験 ・ 配点と出題形式', '概要')
    B.add(f'    <h2>いまの構成（{t}）：<span class="accent">{D.now_title}</span></h2>\n    {arch(D, 0)}', two([f'この章では、赤い札の {len(C)} の問題を、ケースの番号の順に直します。'], *sents(D.now_note)), f'SCS-C03 分野{dom} ・ みなと商店のいまの構成', '概要', cls='episode big')
    B.add(f'    <div class="sec"><span class="num">{t}</span><div><h2{" style=" + chr(34) + "font-size:84px" + chr(34) if len(D.short) > 10 else ""}>{D.short}</h2><p>{D.task_ja}</p></div></div>', two([f'{t}-{s_}：{ja}' for s_, _, ja, _ in D.items] if sum(len(i[2]) for i in D.items) < 330 else [f'{t}-{s_}：{re.sub(r"（[^（）]*）", "", ja)}' for s_, _, ja, _ in D.items], f'試験ガイドの原文は「{D.task_en}」です。英語の問題文でも、同じ言葉で出ます。'), f'タスク {t}', cls='layout-section', tip=False)
    B.add(f'    <h2>{t} の完成図：<span class="accent">{D.goal_title}</span></h2>\n    {arch(D, 1)}', two(D.goal_note, '緑の札の「ケース1」などは、その構成を学ぶケースの番号です。札か右の題を選ぶと、そのケースに移動します。', 'アイコンにマウスを置く（スマホはタップする）と、サービスの説明と、この図での役目が出ます。'), f'みなと商店の完成図（タスク {t}）', case=cp('ゴール'), cls='episode big')
    ch = chunks(C, 9)
    for i, L in enumerate(ch, 1):
        B.add(f'    <h2>{t} で扱う <span class="accent">{len(C)} のよくある間違い</span>{pg(i, len(ch))}</h2>\n    <table class="caselist"><thead><tr><th></th><th>よくある間違い</th><th>正しい設計</th></tr></thead><tbody>' + ''.join(f'<tr><th>{cref(c.n)}</th><td class="w"><div class="cl">{X_}<span>{c.wrong}</span></div></td><td class="r"><div class="cl">{O_}<span>{c.right}</span></div></td></tr>' for c in L) + '</tbody></table>',
              two([f'{n}（ケース{a}〜{b}）' if a != b else f'{n}（ケース{a}）' for n, a, b in D.phases], 'ケースの番号は、完成図の「ケース1」などの札と同じです。番号を選ぶと、そのケースに移動します。', '前のケースの正しい設計が、次のケースの出発点になります。復習では、左の列だけを見て、右の列を答えられるかを確認します。'), f'タスク {t} ・ ケースの一覧', case=cp('一覧'))
    ph = ''.join(f'<li><b>{f"ケース{a}〜{b}" if a != b else f"ケース{a}"}　{n}</b>{C[a-1].when}　→　{C[b-1].when}</li>' for n, a, b in D.phases)
    B.add(f'    <h2>みなと商店の成長と、<span class="accent">ケースの対応</span></h2>\n    <ol class="eplist few" style="flex:1;align-content:space-evenly">{ph}</ol>', two(['会社の成長に合わせて、どのセキュリティの問題が、どの順に起きるかを学びます。'], 'みなと商店は、干物と海産物を、実店舗 3 店と通販サイトで販売する架空の会社です。店長、開発担当、運用担当、セキュリティ担当がいます。', '人数やアカウントの数は物語の設定で、AWS の仕様ではありません。'), f'タスク {t} ・ みなと商店の成長', case=cp('物語'))
    ch = chunks(D.svcs, 6)
    for i, L in enumerate(ch, 1):
        for k, *_ in L: ICONS.add(k)
        B.add(f'    <h2>{t} で使うサービスと、<span class="accent">その役割</span>{pg(i, len(ch))}</h2>\n    <div class="svcmap-rows svcrows">' + ''.join(f'<div class="svrow"><b><svg class="ico aws" viewBox="0 0 80 80" aria-hidden="true"><use href="#aws-{k}"/></svg>{n}</b><span>{d}</span></div>' for k, n, d in L) + '</div>', two(['似たサービスの役割の違いを学びます。試験では、名前の似たサービスが選択肢に並びます。'], 'サービス名を見て、右の役割を言えるかを確認します。', '言えないサービスは、「目次・検索」で名前を検索すると、使っているケースに移動できます。'), f'タスク {t} ・ この章で使うサービス', case=cp('地図'))
    for c in C:
        x = X(c); ds = x['d']
        if 'L' in x: c.L, c.R = x['L'], x['R']
        if 'M' in x: c.mech = O(title=x['MT'], n=x['M'], e=None, steps=x['S'] or c.mech.steps)
        if 'TT' in x: c.table.title = x['TT']
        if 'CT' in x: c.code.title = x['CT']
        note = lambda k, old: group(ds[k]) if k in ds else old
        ttl = f'ケース{c.n}：<span class="accent">{x["title"]}</span>' if 'title' in x else f'ケース{c.n} の正しい設計：<span class="accent">{c.right}</span>'
        if D.dt: chk(set(ds) >= {'比', '図', '表', '問1', '問2'} | ({'コ'} if c.code else set()), ('詳しくがそろっていない', c.n, sorted(ds)))
        cs, cont = cp(f'ケース{c.n}'), f'ケース{c.n} の続き ・ '
        a = B.add(f'    <h2>{ttl}</h2>\n    <div class="ep">{compare(c)}<div class="eptext"><p class="bad"><b><svg class="ico" aria-hidden="true" viewBox="0 0 24 24"><use href="#ci-warn"/></svg>問題点</b>{esc(c.prob)}</p><p class="key"><b><svg class="ico" aria-hidden="true" viewBox="0 0 24 24"><use href="#ci-key"/></svg>見分け方（問題文のキーワード）</b>{esc(c.key)}</p></div></div>',
              [('場面', sents(f'{c.when}。{c.story}'))] + group(ds['比']) if '比' in ds else f'【{c.when}】{c.story}左がよくある間違い（{c.wrong}）、右が正しい設計（{c.right}）です。', f'タスク {t} のケース{c.n} ・ 完成図のケース{c.n}', case=cs, cls='episode cmpslide')
        B.add(f'    <h2>{c.mech.title}</h2>\n    {mech(c.mech)}', note('図', ''.join(f'{CIRC[i]} {h}：{y}' for i, (h, y) in enumerate(c.mech.steps))), cont + '構成と流れ', case=cs, cls='figfill mech')
        if c.code:
            k = c.code; L = k.text.strip('\n').split('\n'); lb = {n: getattr(D, 'codelab', {}).get((c.n, n)) or codelab(L, n) for n, _ in k.notes}; chk(len(set(lb.values())) == len(lb), ('コードの説明の見出しが同じ', c.n, list(lb.values())))
            B.add(f'    <h2>{k.title}</h2>\n    <div class="codewrap sx" style="grid-template-columns:{pre(k, 1)}px minmax(560px,1fr)"><div class="codebox"><p class="codecap"><b>これは</b>{k.cap}</p>{pre(k)}</div><ol class="notes-list sx">' + ''.join(f'<li data-n="{i}"><span class="badge">{i}</span><div><b style="font-family:var(--font-code);font-size:{max(20, min(23, int(23 * 29 / len(lb[n]))))}px">{esc(lb[n])}</b><span class="muted">{x}</span></div></li>' for i, (n, x) in enumerate(k.notes, 1)) + '</ol></div>',
                  note('コ', f'これは、{k.cap}です。' + ''.join(y for _, y in k.notes)), cont + f'{k.svc} ・ 設定の実物', case=cs)
        tb = c.table; b = B.add(f'    <h2>{tb.title}</h2>\n    <table class="vs big"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in tb.head) + '</tr></thead><tbody>' + ''.join(f'<tr{" class=" + chr(34) + "hi" + chr(34) if i == tb.hi else ""}><th style="white-space:normal;width:{"34%" if len(r) == 2 else "24%"}">{esc(r[0])}</th>' + ''.join(f'<td>{esc(x)}</td>' for x in r[1:]) + '</tr>' for i, r in enumerate(tb.rows)) + f'</tbody></table>\n    <p class="callout">{esc(tb.note)}</p>', note('表', tb.note), cont + '仕様と選び方', case=cs)
        qs = []
        for i, q in enumerate(c.quiz, 1):
            nq += 1; qs.append(nq); k = (nq * 7 + nq // 4) % 4; opts = [(x, w, 0) for x, w in q.wrong]; opts.insert(k, (q.right, q.why, 1)); assert len(opts) == 4, (c.n, q.stem)
            ex = '正解は ' + 'ABCD'[k] + f' です。{q.why}。' + ''.join(f'{"ABCD"[j]}：{w}。' for j, (x, w, r) in enumerate(opts) if not r); chk(len(ex) >= 90, '解説が短い', ex)
            exh = f'<p><b>正解 {"ABCD"[k]}</b><span>{esc(q.why)}。</span></p>' + ''.join(f'<p><b>{"ABCD"[j]}</b><span>{esc(w)}。</span></p>' for j, (x, w, r) in enumerate(opts) if not r)
            cd = pre(q.code).replace('<pre style="font-size:', '<pre style="line-height:1.4;padding:12px 24px !important;--x:') if q.code else ''
            B.add(f'    <h2>確認問題 {nq}</h2>\n    <div class="quiz">\n      <p class="q">{esc(q.stem)}</p>{cd}\n      <div class="opts">' + ''.join(f'<div class="opt{" correct" if r else ""}"><span class="l">{"ABCD"[j]}</span><span>{esc(x)}</span>{"<span class=" + chr(34) + "mark step" + chr(34) + ">正解</span>" if r else ""}</div>' for j, (x, w, r) in enumerate(opts)) + f'</div>\n      <div class="callout answer step">{exh}</div>\n    </div>', [('正解の理由', [f'{"ABCD"[k]}：{q.why}。']), ('ほかの選択肢が違う理由', [f'{"ABCD"[j]}：{w}。' for j, (_, w, r) in enumerate(opts) if not r])] + group(ds[f'問{i}']) if f'問{i}' in ds else ex, f'確認問題 {nq}', case=cs)
        rng[c.n] = (a, len(B.out)); qno[c.n] = qs
    ch = chunks(C, 5)
    for i, L in enumerate(ch, 1):
        B.add(f'    <h2>問題文のキーワードと、<span class="accent">正解の対応</span>{pg(i, len(ch))}</h2>\n    <table class="kw"><thead><tr><th>問題文のキーワード</th><th>正解のサービスと設定</th><th>ケース</th></tr></thead><tbody>' + ''.join('<tr><td>%s</td><td class="svc">%s</td><td class="note">%s</td></tr>' % (*[esc(x.strip()) for x in c.key.split('→', 1)], cref(c.n)) for c in L) + '</tbody></table>', [(USE, ['左のキーワードだけを見て、正解のサービスと設定を言えるかを確認します。試験の直前の復習に使えます。', '答えられなかった行は、右の「ケース1」などを選んでそのケースに戻り、よくある間違いの構成と比べます。'])], f'タスク {t} ・ 問題文のキーワード', case=cp('選び方')); kw1 = len(B.out)
    B.add(f'    <h2>{t} のまとめ図：<span class="accent">{len(C)} の間違いを直した構成</span></h2>\n    {arch(D, 1)}', [(USE, sents(D.end_note))], f'みなと商店のまとめ図（タスク {t}）', case=cp('ゴールに戻る'), cls='episode big')
    ch = chunks(C, 9)
    for i, L in enumerate(ch, 1):
        B.add(f'    <h2>{t} のまとめ：<span class="accent">よくある間違いと正しい設計</span>{pg(i, len(ch))}</h2>\n    <table class="kw recap"><thead><tr><th>よくある間違い</th><th>正しい設計</th></tr></thead><tbody>' + ''.join(f'<tr><td>{cref(c.n)}　{c.wrong}</td><td class="used">{c.right}</td></tr>' for c in L) + '</tbody></table>', [(USE, ['左の間違いを見て、右の正しい設計と、その理由を言えるかを確認します。', '試験の誤答の選択肢は、左の列の形でよく出ます。'])], f'タスク {t} ・ 振り返り', case=cp('まとめ'))
    # 対応表
    n1 = len(B.out) + 1; ch = chunks(D.items, 3 if sum(len(en) + 2 * len(ja) for _i, en, ja, _c in D.items[:4]) > 1100 else 4); nc = len(ch); allq = sum(len(v) for v in qno.values()); assert {c for i in D.items for c in i[3]} == {c.n for c in C}, '項目に入っていないケースがある'
    B.add(f'    <h2>試験ガイドの<span class="accent">{len(D.items)}項目</span>すべてに、説明と確認問題がある</h2>\n    <table class="vs covtbl covsum"><thead><tr><th>タスク（試験ガイドの原文）</th><th>項目</th><th>確認問題</th><th>対応表</th></tr></thead><tbody><tr><th style="white-space:normal">Task {t}: {D.task_en}.<span class="ja">{D.task_ja}</span></th><td>{len(D.items)}/{len(D.items)}</td><td>{allq} 問</td><td>{"・".join(str(n1 + k) for k in range(1, nc + 1))}</td></tr></tbody></table>\n    <p class="caption">抜け 0件 ／ 全{len(D.items)}項目 ／ 確認問題 {allq}問（出典：SCS-C03 試験ガイド）</p>',
          [(USE, [f'試験ガイドのタスク{t}の {len(D.items)} 項目のすべてに、説明のスライドと確認問題があることを確認した表です。', '次のページから、項目の原文と、スライドと確認問題の番号を載せます。'])], 'シラバス対応表', 'まとめ', slug='cov')
    for i, L in enumerate(ch, 1):
        B.add(f'    <h2>対応表 {t}{"・%d/%d" % (i, nc) if nc > 1 else ""}：<span class="accent">{len(D.items)}項目</span>すべてに説明と問題</h2>\n    <table class="vs covtbl covitem"><thead><tr><th>項目</th><th>試験ガイドの項目（原文）と日本語</th><th>スライド</th><th>確認問題</th></tr></thead><tbody>' + ''.join(f'<tr><th>{t}-{s}</th><td><span class="en">{esc(en)}</span><span class="ja">{esc(ja)}</span></td><td>{"・".join("%d〜%d" % rng[c] for c in cs)}</td><td>{"・".join("<span style=" + chr(34) + "white-space:nowrap" + chr(34) + ">問%d〜問%d</span>" % (qno[c][0], qno[c][-1]) for c in cs)}</td></tr>' for s, en, ja, cs in L) + '</tbody></table>', [(USE, ['苦手な項目の説明と確認問題を、番号から探せます。', '日本語は、試験ガイドの日本語版の表記に合わせています。'])], f'シラバス対応表 ・ タスク {t}', 'まとめ', slug=f'cov{t}-{i}', tip=False)
    ch = chunks(D.src, 6)
    for i, L in enumerate(ch, 1):
        B.add('    <h2>この資料の根拠は、<span class="accent">試験ガイドと公式ドキュメント</span></h2>\n    <ul class="srclist">' + ''.join(f'<li><b>{n}</b><a href="{u}">{u.replace("https://", "")}</a></li>' for n, u in L) + f'</ul>\n    <p class="caption">{D.checked} 時点で確認。料金・上限・提供状況は変わるため、受験前に最新の情報を確認してください</p>', [(USE, ['各スライドの事実は、ここに挙げた試験ガイドと AWS の公式ドキュメントで確認しています。', '上限や料金は変わるため、受験の前にリンク先で最新の値を確認します。'])], f'出典 {i}', 'まとめ', tip=False)
    G = sorted(B.tip.used, key=lambda x: (not x[0].isascii(), x.lower())); ch = chunks(G, 12)
    for i, L in enumerate(ch, 1):
        h = -(-len(L) // 2); col = lambda M: '<dl class="gl">' + ''.join(f'<div><dt>{k}</dt><dd>{esc(B.tip.t[k])}</dd></div>' for k in M) + '</dl>'
        B.add(f'    <h2>用語集{pg(i, len(ch))}</h2>\n    <div class="glcols">{col(L[:h])}{col(L[h:])}</div>', [(USE, ['本文の下線の言葉の意味を、まとめて確認できます。', '印刷や PDF では説明の吹き出しが出ないため、ここで確認します。'])], '用語集', 'まとめ', tip=False)
    B.add(f'    <div class="panel-map bg" aria-hidden="true"><svg width="860" height="1080" viewBox="0 0 860 1080"><use href="#shields2"/></svg></div>\n    <div class="copy"><p class="caption">まとめ</p><h2 style="font-size:{h1size(D, 64)}px">{D.h1[0]}<br><span class="accent">{D.h1[1]}</span></h2><ul class="rules">' + ''.join(f'<li><b>{a}</b><span class="muted">{b}</span></li>' for a, b in D.closing) + f'</ul><p class="caption">次は {D.next}</p></div>', [(USE, ['3 つの行を見て、使うサービスと設定を言えるかを確認します。', f'次は {D.next}に進みます。'])], 'まとめ', 'まとめ', cls='with-map', tip=False)
    # 枠
    sh = open(ROOT + '/decks/dea/dea-4a.html', encoding='utf-8').read(); a, z = sh.find('<section'), sh.rfind('</section>') + 10; head, tail = sh[:a], sh[z:]
    head = re.sub(r'<title>.*?</title>', f'<title>{D.title}</title>', head).replace('#6D28D9', AC).replace('109,40,217', TINT); sy = {}
    for p in sorted(glob.glob(ROOT + '/decks/*/*.html')):
        if '/scs/' in p or not (ICONS - set(sy)): continue
        for i, x in re.findall(r'(?=<symbol id="aws-([\w-]+)"(.*?</symbol>))', open(p, encoding='utf-8').read(), re.S): sy.setdefault(i, f'<symbol id="aws-{i}"{x}')
    for i, x in [y for z in (HERE + '/icons_scs.json', ROOT + '/tools/make/parts/icons.json') for y in json.load(open(z, encoding='utf-8')).items()]:
        if i.startswith('aws-') and i[4:] in ICONS: sy.setdefault(i[4:], x)
    miss = ICONS - set(sy); assert not miss, ('アイコンが無い', miss)
    b = head.find('<svg width="0"'); keep = ''.join(x for x in re.findall(r'<symbol id="ci-.*?</symbol>', head, re.S))
    head = head[:b] + '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + keep + ''.join(sy[i] for i in sorted(ICONS)) + f'<g id="shields">{motif(0)}</g><g id="shields2">{motif(1)}</g></defs></svg>\n<main class="deck">\n'
    head = head.replace('</head>', '<style>' + figui.CSS + '.quiz pre{font-size:22px !important;margin:0}.quiz:has(pre) .q{padding-top:14px !important;padding-bottom:14px !important}.quiz:has(pre) .opt{padding-top:10px !important;padding-bottom:10px !important;min-height:0 !important}table.kw.recap td{padding:15px 24px;line-height:1.4}table.kw td{padding-top:20px;padding-bottom:20px}table.caselist td{padding:12px 28px}.bars{gap:12px}.bars .row{font-size:28px;grid-template-columns:640px minmax(0,1fr) 110px}.bars .row span:first-child{white-space:nowrap}.bars .track{height:26px}.bars{padding:20px 24px !important}.fact span{font-size:25px}.fact b{font-size:44px}.fact{padding:18px 24px}.bars+.facts+.caption{margin:0}.notes-list.sx b{display:block;line-height:1.35;overflow-wrap:anywhere}.notes-list.sx li>div{min-width:0}.quiz{gap:18px !important}.quiz .q{padding-top:22px !important;padding-bottom:22px !important;overflow-wrap:anywhere}.quiz .answer{font-size:25px;line-height:1.45;display:grid;gap:2px}.quiz .answer p{margin:0;display:grid;grid-template-columns:112px minmax(0,1fr);font-size:inherit;line-height:inherit;color:inherit}.quiz .answer b{color:var(--accent);text-align:right;padding-right:20px}.quiz .answer p:first-child{font-weight:600}.slide .callout:not(.answer){font-size:27px;line-height:1.6}.slide h2{font-size:46px}.covitem td:nth-child(4){width:190px!important}</style></head>', 1)
    a = tail.index("(()=>{const S=JSON.parse(document.getElementById('svcdata')"); z = tail.index('</script>', a); tail = tail[:a] + figui.JS + '\n' + tail[z:]      # 図のホバーの動きと説明を、このデッキの物に入れ替える
    a = 'r.right>sr.right-44*kk'; assert tail.count(a) == 1; tail = tail.replace(a, "r.right>sr.right-(e.closest('.codewrap')?126:44)*kk")      # コードのページは、右の余白まで広げない
    tail, k = re.subn(r'(<script[^>]*id="svcdata"[^>]*>).*?(</script>)', lambda m: m[1] + json.dumps(dict(sorted(SVC.items())), ensure_ascii=False).replace('</', '<\\/') + m[2], tail, count=1, flags=re.S); assert k == 1
    tail = tail.replace('#6D28D9', AC); out = f'{ROOT}/decks/scs/{D.id}.html'; os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(head + '\n'.join(B.out) + tail); print(D.id, len(B.out), '枚', nq, '問', len(C), 'ケース', '用語', len(G))
if __name__ == '__main__':
    sys.modules['scs_make'] = sys.modules['__main__']
    for _a in sys.argv[1:]: PROB.clear(); build(importlib.import_module(_a).D); [print('  ✕', x) for x in PROB]
