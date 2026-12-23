"""構成図を格子の座標から描く。複数アカウント・複数リージョンの図に使う。
flow_svg(fig, aria)：左に構成図（最大 5 列 × 3 段）、右に番号つきの説明。fig の形は sap_1a.py を見本にする。
線は、アイコンと札を避ける道を自動で選ぶ。避けられないときは WARN に残す（座標を変えて直す）。"""
import html, re, sys, unicodedata
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figs
ACC, BAD, INK, MUTE = '#6D28D9', '#B42318', '#1F2328', '#57606A'
WARN = []
KIND = {  # 面, 縁, 札, 破線
 'acct': ('#E6F4F4', '#00838A', '#00757B', ''), 'acct2': ('#EEF2FA', '#4A6A94', '#46648C', ''), 'n': ('#F1F1EE', '#8C959F', '#57606A', ''),
 'region': ('#E6F4F4', '#00A4A6', '#00757B', '8 6'), 'region2': ('#EEF2FA', '#4A6A94', '#46648C', '8 6'), 'vpc': ('#F5F0FA', '#8C4FFF', '#6B3FC2', '6 5'), 'sf': ('#FBF4E6', '#B7791F', '#975A16', ''),
 'sec': ('#FCEEF0', '#C2334D', '#A62840', ''), 'bad': ('#FDECEA', '#B42318', '#B42318', '6 4'), 'onprem': ('#F1F1EE', '#6E7781', '#4B535B', '6 4')}
DEFS = lambda: '<defs>' + ''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (('dmN', '#57606A'), ('dmA', ACC), ('dmB', BAD), ('dmM', '#8C959F'))) + '</defs>'
def tw(s, fs): return figs.tw(s, fs)
def rect(x, y, w, h, rx, fill, stroke, sw, extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>'
def text(x, y, s, fs, fill=INK, b=False, a='middle', extra=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{700 if b else 400}" fill="{fill}" text-anchor="{a}"{extra}>{html.escape(s)}</text>'
def num(cx, cy, n, r=15): return rect(cx - r, cy - r, 2 * r, 2 * r, r, ACC, '#FFFFFF', 2) + text(cx, cy + 6.5, str(n), 18, '#FFFFFF', True, extra=' data-num="1"')
def wrap(s, w, fs):
    # 英数字・カタカナ・5 字までの漢字の語・「3 件」のような数と単位は、行の途中で切らない
    toks = re.findall(r"\d[\d,.]*(?: ?%| ?(?:つ|か月|か所|[一-龥]{1,3}(?![一-龥])))|(?:[A-Za-z0-9$@_\-./:%+'’=]|(?<=\d),(?=\d))+ ?|[ァ-ヶー]+|(?<![一-龥々])[一-龥々]{2,5}(?![一-龥々])|[ぁ-ん]{2,6}(?=。)|.", s); out, cur = [], ''
    for t in toks:
        if tw(cur + t, fs) <= w or (t in '、。）」・ー' and cur): cur += t; continue
        if len(t) > 1 and tw(t, fs) > w:
            for ch in t:
                if tw(cur + ch, fs) > w: out.append(cur); cur = ''
                cur += ch
            continue
        tail = ''
        while cur and cur[-1] in '（「': tail = cur[-1] + tail; cur = cur[:-1]
        out.append(cur.rstrip()); cur = tail + t.lstrip()
    if cur: out.append(cur)
    return out
def fit(s, w, hi, lo):
    fs = hi
    while tw(s, fs) > w and fs > lo: fs -= .5
    if tw(s, fs) > w: WARN.append(f'札が長い：{s}')
    return fs
def panel(x, h, w, head, sub):
    return [rect(x, 0, w, h, 14, '#FFFFFF', '#8C959F', 1.5, ' data-card="1"'), rect(x, 0, w, 52, 14, ACC, ACC, 0), rect(x, 30, w, 22, 0, ACC, ACC, 0, ' data-deco="1"'), text(x + 20, 36, head, 24, '#FFFFFF', True, 'start'), text(x + w - 18, 35, sub, 18, '#FFFFFF', False, 'end')]
def steps(x, h, items, head='図の流れ', w=520, sub='番号は、図の番号と同じ'):
    """図の右の説明。項目と、図の中の同じ番号の線を data-n で結ぶ"""
    o = panel(x, h, w, head, sub)
    for fs in (24, 23, 22, 21, 20):
        ls = [wrap(t, w - 84, fs) for t in items]; lh = fs * 1.42; need = sum(len(l) for l in ls) * lh
        gap = (h - 52 - 36 - need) / max(1, len(items) - 1)
        if gap >= 12: break
    else: WARN.append('説明が長い：' + items[0][:20])
    gap = min(gap, 34); y = 52 + 22
    for i, l in enumerate(ls, 1):
        o.append(f'<g class="st" data-n="{i}">' + rect(x + 8, y - 7, w - 16, len(l) * lh + 12, 8, '#FFFFFF', 'none', 0) + num(x + 34, y + lh / 2 - 1, i))
        for t in l: o.append(text(x + 62, y + fs * .98, t, fs, a='start')); y += lh
        o.append('</g>'); y += gap
    return ''.join(o)
def caselist(x, h, cases, w=520, head='図の番号とケース', sub='題を選ぶと、ケースへ移動'):
    """完成図の右の対応表。cases={番号: (ページの目印, 題)}"""
    import arch
    o = panel(x, h, w, head, sub); pw = max(tw(f'ケース{n}', 16) for n in cases) + 18; tx = x + 18 + pw + 12
    for fs in (24, 23, 22, 21, 20, 19, 18, 17):
        ls = {n: wrap(t, x + w - 14 - tx, fs) for n, (_, t) in cases.items()}; lh = fs * 1.38; need = sum(len(l) for l in ls.values()) * lh
        gap = (h - 52 - 36 - need) / max(1, len(cases) - 1)
        if gap >= (13 if len(cases) < 10 else 9): break
    else: WARN.append('ケースの対応表が長い')
    gap = min(gap, 40); y = 52 + 22
    for n, l in ls.items():
        o.append(f'<a class="casenum" href="#{cases[n][0]}">' + rect(x + 8, y - 6, w - 16, len(l) * lh + 10, 8, '#FFFFFF', 'none', 0) + arch.pill(x + 18, y + lh / 2 - 14, x + 18 + pw, y + lh / 2 + 14, [n], ACC, fs=16))
        for t in l: o.append(text(tx, y + fs * .98, t, fs, a='start')); y += lh
        o.append('</a>'); y += gap
    return ''.join(o)
def flow(fig, W=1120, H=700, top=48, ic=68):
    ns, gs, es = fig['nodes'], fig.get('groups', []), fig['edges']
    cols = max(max(n[3] for n in ns.values()), max([g[4] for g in gs] or [0])) + 1; rows = max(max(n[4] for n in ns.values()), max([g[5] for g in gs] or [0])) + 1
    cw = W / cols; body = 142; rp = min(228, (H - top - body) / max(1, rows - 1)) if rows > 1 else 0
    y0 = top + (H - top - body - rp * (rows - 1)) / 2 if rows > 1 else H / 2 - 60
    lw = min(cw - 14, 250); o = []
    cx = lambda c: cw * (c + .5); ry = lambda r: y0 + rp * r
    for k, name, c0, r0, c1, r1 in gs:
        f, s, p, d = KIND[k]; x, y, w, h = cw * c0 + 4, ry(r0) - 46, cw * (c1 - c0 + 1) - 8, ry(r1) - ry(r0) + 46 + body
        o.append(rect(x, y, w, h, 14, f, s, 2.5, (f' stroke-dasharray="{d}"' if d else '') + ' data-frame="1"'))
        fs = fit(name, w - 44, 20, 15); o.append(rect(x + 10, y + 7, tw(name, fs) + 26, 32, 16, p, p, 0) + text(x + 23, y + 7 + 16 + fs * .36, name, fs, '#FFFFFF', True, 'start'))
    box, lab = {}, {}
    for i, (kind, l, sub, c, r) in ns.items():
        x, y = cx(c), ry(r); f1 = fit(l, lw - 16, 21, 15.5); f2 = fit(sub, lw - 14, 17, 14) if sub else 0
        w = max(tw(l, f1), tw(sub, f2) if sub else 0) + 20; h = 58 if sub else 36; box[i] = (x, y, c, r); lab[i] = (w, h)
    def hit(p, skip):
        for (x1, y1), (x2, y2) in zip(p, p[1:]):
            a, b, c, d = min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)
            for j, (x, y, _, _) in box.items():
                w, h = lab[j]
                if j not in skip and b > x - ic / 2 - 2 and a < x + ic / 2 + 2 and d > y - 2 and c < y + ic + 2: return True
                if b > x - w / 2 - 1 and a < x + w / 2 + 1 and d > y + ic + 5 and c < y + ic + 7 + h and not (j in skip and (y1 == y2 or x1 == x2 == x)): return True
                if j in skip and y1 == y2 and b > x - w / 2 and a < x + w / 2 and d > y + ic + 5 and c < y + ic + 7 + h: return True
        return False
    lines, nums, used = [], [], {}
    for a, b, n, lb in es:
        x1, y1, c1, r1 = box[a]; x2, y2, c2, r2 = box[b]; my1, my2 = y1 + ic / 2, y2 + ic / 2; cand = []
        if c1 == c2:
            if r2 > r1: cand.append([(x1, y1 + ic + 8 + lab[a][1]), (x1, y2 - 6)])
            else: cand.append([(x1, y1 - 6), (x1, y2 + ic + 8 + lab[b][1])])
            for s in (1, -1): X = cx(c1) + s * cw / 2; cand.append([(x1 + s * (ic / 2 + 5), my1), (X, my1), (X, my2), (x2 + s * (ic / 2 + 6), my2)])
        else:
            s = 1 if c2 > c1 else -1; A = (x1 + s * (ic / 2 + 5), my1); B = (x2 - s * (ic / 2 + 6), my2)
            if r1 == r2: cand.append([A, B])
            else:
                for c in ([c2 - s * .5, c1 + s * .5] if abs(c2 - c1) > 1 else [c1 + s * .5]): X = cw * (c + .5); cand.append([A, (X, my1), (X, my2), B])
            for dy in ((-1, 1) if r2 <= r1 else (1, -1)):
                Y = ry(r1 + (dy > 0)) - 22 if 0 <= r1 + dy < rows or dy < 0 else ry(r1) + body + 14
                X1, X2 = x1 + s * cw / 2, x2 - s * cw / 2; cand.append([A, (X1, my1), (X1, Y), (X2, Y), (X2, my2), B])
        p = next((q for q in cand if not hit(q, (a, b))), None)
        if not p: p = cand[0]; WARN.append(f'線が部品と重なる：{a}→{b}（{ns[a][1]}→{ns[b][1]}）')
        bad = lb == 'bad'
        lines.append('<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + f'" fill="none" stroke="{BAD if bad else ACC}" stroke-width="3" marker-end="url(#{"dmB" if bad else "dmA"})" stroke-linejoin="round"' + (' stroke-dasharray="7 5"' if lb == 'dash' else '') + '/>')
        if n:
            (xa, ya), (xb, yb) = max(zip(p, p[1:]), key=lambda q: (q is not None) * (abs(q[0][0] - q[1][0]) + abs(q[0][1] - q[1][1])) + (.1 if q[1] == p[-1] else 0)) if len(p) == 2 else (p[-2], p[-1])
            nx, ny = (xa + xb) / 2, (ya + yb) / 2
            if len(p) > 2: nx = nx - (6 if xb > xa else -6)
            if any(abs(nx - u) < 26 and abs(ny - v) < 26 for u, v in nums): (xa, ya), (xb, yb) = p[0], p[1]; nx, ny = (xa + xb) / 2, (ya + yb) / 2
            if any(abs(nx - u) < 26 and abs(ny - v) < 26 for u, v in nums): WARN.append(f'番号が重なる：{n}')
            nums.append((nx, ny)); used[n] = (nx, ny)
    o += lines
    for i, (kind, l, sub, c, r) in ns.items():
        x, y, _, _ = box[i]; w, h = lab[i]; f1 = fit(l, lw - 16, 21, 15.5)
        o.append(rect(x - ic / 2, y, ic, ic, 10, '#FFFFFF', '#FFFFFF', 0) + f'<use href="#{kind if kind.startswith("ci-") else "aws-" + kind}" x="{x - ic / 2 + 4:.1f}" y="{y + 4:.1f}" width="{ic - 8}" height="{ic - 8}"' + (f' color="{ACC}"' if kind.startswith('ci-') else '') + '/>')
        o.append(rect(x - w / 2, y + ic + 6, w, h, 8, '#FFFFFF', '#D0D7DE', 1.5, ' data-card="1"') + text(x, y + ic + 6 + 25, l, f1, INK, True))
        if sub: o.append(text(x, y + ic + 6 + 48, sub, fit(sub, lw - 14, 17, 14), MUTE))
    o += [num(x, y, n) for n, (x, y) in used.items()]
    return ''.join(o)
def flow_svg(fig, aria):
    return f'<svg class="mech" width="1664" height="700" viewBox="0 0 1664 700" role="img" aria-label="{html.escape(aria)}">{DEFS()}<g font-family="BIZ UDPGothic, sans-serif">{flow(fig)}{steps(1144, 700, fig["steps"])}</g></svg>'
def icons(cases): return sorted({n[0] for c in cases for n in list(c['fig']['nodes'].values()) + c['L'] + c['R']})
if __name__ == '__main__':  # 図だけの一覧を作って見る： python3 gridfig.py sap_1a out.html
    import glob, importlib, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); m = importlib.import_module(sys.argv[1])
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'decks'); sym = {}
    for p in glob.glob(root + '/*/*.html'):
        for i, s in re.findall(r'(?s)<symbol id="([^"]+)".*?</symbol>', '') or [(re.search(r'id="([^"]+)"', x)[1], x) for x in re.findall(r'(?s)<symbol .*?</symbol>', open(p, encoding='utf-8').read())]: sym.setdefault(i, s)
    miss = [k for k in icons(m.CASES) if (k if k.startswith('ci-') else 'aws-' + k) not in sym]; b = ''
    for n, c in enumerate(m.CASES, 1):
        k = len(WARN); b += f'<div style="width:1664px;background:#fff;padding:32px;margin:0 0 20px">{flow_svg(c["fig"], c["right"])}</div>'
        for w in WARN[k:]: print(f'ケース{n}：{w}')
    open(sys.argv[2], 'w', encoding='utf-8').write('<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=BIZ+UDPGothic:wght@400;700&display=swap" rel="stylesheet"><body style="margin:0;background:#ddd"><svg width="0" height="0" style="position:absolute">' + ''.join(sym.values()) + '</svg>' + b)
    print('無いアイコン', miss)
