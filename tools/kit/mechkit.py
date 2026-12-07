# -*- coding: utf-8 -*-
# CLF の説明の図（「ケースN の続き」）を、ケースの比較図と同じ密度で描き直す部品（2026-12-07・利用者の指摘による）
#  - 枠はすべて色のついた面（aws.py の GROUP と story_clf._fillframes）
#  - アイコンは 80px、名前と状態は白い札（PI）。赤い注記は赤い札（XCHIP）
#  - 手順は線の上の番号の丸（NUM）と、番号つきの文を並べたカード（STEPS）。単語だけの説明欄は使わない
#  - MECH[見出しの文字] = 関数（→ (中身, 高さ)）で、add() のときにそのスライドの図を差し替える
# story_clf.py のあとに exec する
MECH = {}
def _mtw(t, fs=24):
    return sum(fs if ord(c) > 0x2E80 else fs * 0.62 for c in str(t))
_BRK_AFTER = set('、。）」』はがをにでとのもやへ・')
def _wrap(t, w, fs=24):
    """_wrap1 で分け、最後の行が3字以下になるときは幅を少しずつ狭めて行の長さをならす"""
    L = _wrap1(t, w, fs)
    f = 1.0
    while len(L) > 1 and len(L[-1].strip()) <= 3 and f > 0.78:
        f -= 0.03
        M = _wrap1(t, w * f, fs)
        if len(M) > len(L): break
        if min(len(x.strip()) for x in M) > 3:
            return M
    return L
def _wrap1(t, w, fs=24):
    """文を幅 w に収まるように行に分ける。英数字の語の途中では切らず、助詞・読点の後ろで切る。行頭に句読点・小さい仮名を置かない"""
    toks = re.findall(r'[A-Za-z0-9_.:/%\-+()]+|[ァ-ヶー]+|.', t)
    lines, cur = [], []
    for tk in toks:
        if cur and _mtw(''.join(cur) + tk, fs) * 1.02 > w:
            k = len(cur)
            for j in range(len(cur) - 1, max(0, len(cur) - 9), -1):
                if cur[j] in _BRK_AFTER or (cur[j][-1].isascii() != tk[0].isascii() and j == len(cur) - 1):
                    k = j + 1; break
            nxt = cur[k:] + [tk]
            if nxt and nxt[0] in '、。）」』ゃゅょっャュョッー':
                k -= 1; nxt = cur[k:] + [tk]
            if k > 1 and cur[k - 1] in '（「『':
                k -= 1; nxt = cur[k:] + [tk]
            lines.append(''.join(cur[:k]).rstrip()); cur = [x for x in nxt]
            if cur and cur[0] == ' ': cur = cur[1:]
        else:
            cur.append(tk)
    if cur: lines.append(''.join(cur))
    return lines
def PLATE(x, y, w, h, tone='w'):
    f, st = {'w': ('#FFFFFF', '#D5DAE0'), 'bad': ('#FDECEA', '#E8A39D'), 'ok': ('#FFFFFF', A)}[tone]
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, f, st)
def PI(x, y, kind, label=None, sub=None, size=80, side='below', tone='w'):
    """アイコン（80px）と、名前・状態を載せた白い札"""
    o = AW.icon(x, y, kind, None, None, 'below', size)
    if not label: return o
    lc = BAD if tone == 'bad' else (A if label[0] in NUMS else '#1F2328')
    w = max(_mtw(label), _mtw(sub) if sub else 0) * 1.08 + 24
    hh = 70 if sub else 42
    cx = x + size / 2
    if side == 'below':
        px, py = cx - w / 2, y + size + 8
    elif side == 'right':
        px, py = x + size + 12, y + size / 2 - hh / 2
    else:
        px, py = x - 12 - w, y + size / 2 - hh / 2
    o += PLATE(px, py, w, hh, 'bad' if tone == 'bad' else 'w')
    o += text(px + w / 2, py + 30, label, 24, lc, anchor='middle', bold=True)
    if sub: o += text(px + w / 2, py + 60, sub, 24, BAD if tone == 'bad' else '#57606A', anchor='middle')
    return o
def PBOX(x, y, w, t, sub=None, tone='w'):
    """アイコンのないもの（人の役割・社外・概念）を白い札の箱で"""
    hh = 70 if sub else 44
    o = PLATE(x, y, w, hh, tone)
    o += text(x + w / 2, y + 30, t, 24, BAD if tone == 'bad' else '#1F2328', anchor='middle', bold=True)
    if sub: o += text(x + w / 2, y + 60, sub, 24, BAD if tone == 'bad' else '#57606A', anchor='middle')
    return o
def MNUM(cx, cy, n, bad=False):
    c = BAD if bad else A
    # 丸は rx=20 の四角で描く（線より後に描いた塗りの図形として、検査が「線を隠している」と分かるように）
    return '<rect x="%d" y="%d" width="40" height="40" rx="20" fill="%s" stroke="#FFFFFF" stroke-width="3"/>' % (cx - 20, cy - 20, c) + text(cx, cy + 8, str(n), 24, '#FFFFFF', anchor='middle', bold=True)
def FL(pts, n=None, at=None, bad=False, muted=False, dash=False, head=True, seg=None):
    """線。n があれば、いちばん長い区間の中ほど（at=0..1）に番号の丸を置く"""
    o = L(pts, ok=not bad, dash=dash, muted=muted or bad, head=head)
    if bad: o = o.replace('stroke="#6E7781"', 'stroke="%s"' % BAD, 1)
    if n is not None:
        segs = list(zip(pts, pts[1:])); a, b = segs[seg] if seg is not None else max(segs, key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))
        t = .5 if at is None else at
        o += MNUM(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, n, bad)
    return o
def XCHIP(x, y, t, tone='bad', anchor='start'):
    """短い注記の札（赤＝問題、ok＝直した所、w＝補足）"""
    w = _mtw(t) * 1.08 + 28
    if anchor == 'middle': x -= w / 2
    elif anchor == 'end': x -= w
    c = {'bad': BAD, 'ok': A, 'w': '#1F2328'}[tone]
    f, st = {'bad': ('#FDECEA', '#E8A39D'), 'ok': ('#FFFFFF', A), 'w': ('#FFFFFF', '#D5DAE0')}[tone]
    return ('<rect x="%.1f" y="%.1f" width="%.1f" height="42" rx="10" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, f, st)
            + text(x + w / 2, y + 29, t, 24, c, anchor='middle', bold=True))
def MDOC(x, y, w, title, lines, tone='w', mono=False):
    """題つきのカード。lines は文（自動で折り返す）。(高さ, svg) を返す"""
    hd = {'w': ('#EEF1F4', '#1F2328'), 'bad': ('#FBE3E1', BAD), 'ok': ('#E6F2F1', A)}[tone]
    rows = []
    for ln in lines: rows += _wrap(ln, w - 40)
    h = 56 + 16 + len(rows) * 38 + 12
    o = '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="#FFFFFF" stroke="%s" stroke-width="2"/>' % (x, y, w, h, '#D5DAE0' if tone == 'w' else hd[1])
    o += '<path d="M%d %d h%d a12 12 0 0 1 12 12 v44 h%d v-44 a12 12 0 0 1 12 -12z" fill="%s"/>' % (x + 12, y, w - 24, -w, hd[0])
    o += text(x + 20, y + 38, title, 24, hd[1], bold=True)
    for i, r in enumerate(rows):
        o += text(x + 20, y + 56 + 16 + 26 + i * 38, r, 24, '#1F2328', mono=mono)
    return h, o
def STEPS(x, y, w, h, title, steps):
    """番号つきの手順を文で書いたカード。steps = [(題, 文), ...]。各段の高さは文の行数で決める"""
    o = '<rect x="%d" y="%d" width="%d" height="%d" rx="16" fill="#FFFFFF" stroke="#D5DAE0" stroke-width="2"/>' % (x, y, w, h)
    o += '<path d="M%d %d h%d a16 16 0 0 1 16 16 v44 h%d v-44 a16 16 0 0 1 16 -16z" fill="%s" fill-opacity=".12"/>' % (x + 16, y, w - 32, -w, A)
    o += text(x + 24, y + 40, title, 26, A, bold=True)
    rows_all = [_wrap(s, w - 100) for t, s in steps]
    need = sum(len(r) + 1 for r in rows_all)
    lh = next((v for v in (36, 34, 32, 30) if 84 + need * v + 12 * len(steps) <= h), 30)
    gap = max(8, min(40, (h - 84 - need * lh) // max(1, len(steps))))
    cy = y + 60 + 24
    for i, (t, s) in enumerate(steps):
        o += MNUM(x + 44, cy + 6, i + 1)
        o += text(x + 76, cy + 14, t, 24, '#1F2328', bold=True)
        rows = rows_all[i]
        for j, r in enumerate(rows):
            o += text(x + 76, cy + 14 + lh * (j + 1), r, 24, '#3B4249')
        cy += lh * (len(rows) + 1) + gap
        if i < len(steps) - 1:
            o += '<path d="M%d %d H%d" stroke="#E3E6EA" stroke-width="2"/>' % (x + 24, cy - 12, x + w - 24)
    assert cy - gap + 8 <= y + h, ('STEPS が高さに収まらない', title, cy - y, h)
    return o
_RX_H2 = re.compile(r'<h2>(.*?)</h2>', re.S)
_RX_SVG = re.compile(r'<svg width="\d+" height="\d+" viewBox="0 0 \d+ \d+" role="img" aria-label="([^"]*)">.*?</svg>', re.S)
def _mech(slide):
    m = _RX_H2.search(slide)
    if not m: return slide
    key = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    if key not in MECH: return slide
    inner, hh = MECH.pop(key)()
    sm = _RX_SVG.search(slide, m.end())
    assert sm, ('図が見つからない', key)
    out = slide[:sm.start()] + sv(1664, hh, inner, H.unescape(sm.group(1))) + slide[sm.end():]
    # 図の下の1文（caption）は、手順のカードに入れたので消して図を大きくする
    out = re.sub(r'\s*<p class="caption">.*?</p>', '', out, count=1, flags=re.S)
    # 単語だけの説明欄（rules）は消し、図を全幅にする。中身は図の手順のカードに文で書く
    if '<ul class="rules">' in out:
        out = re.sub(r'<div class="split">(.*?)<ul class="rules">.*?</ul></div>', r'\1', out, flags=re.S)
        out = out.replace(' class="slide"', ' class="slide figfill"', 1)
    return out
_add_m0 = add
def add(slide, *items):
    return _add_m0(_mech(slide), *items)
def MECH_DONE():
    assert not MECH, ('差し替えなかった図', list(MECH))
