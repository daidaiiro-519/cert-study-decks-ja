#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""src/<デッキのid>.txt から、「詳しく」の補足（<id>.json）を作り、ページの題を直す。
    python3 tools/detail/build.py clf-1 …
書き方（1 行に 1 項目。同じ記号を 2 回書けば 2 項目）:
    # 1.1-1 CloudFormation で検証環境を数分で作成する     ← ケースの番号と新しい題（題を変えないときは番号だけ）
    m しくみと設定／d ほかの選択肢との違い／e 試験での問われ方／w 注意／c コードの補足／x コードの注意／t 表の補足
    @ 14 伸縮性は**需要に合わせて増減する**性質          ← 14 枚目の題
    | u=users:お客様 | s=s3:…   ← 比較の図を描き直すとき。1 行ごとに | を付け、make/arch.py の書き方で書く
    ! よくある間違いの題／? 会社の状況の札｜起きた問題（図の上の帯。札を省くと「求められていること」）／b 問題点       ← 図を描き直すときの文（書かなければ今の文）
    g 5 みなと商店の注文処理                              ← 5 枚目の完成図を描き直す。次の行から | で図を書く。部品の #7{いまの問題→直した後} が「ケース7」の札と状態の文になる
    p 収集とログ:1-4                                       ← 3 枚目に、ケースのまとまり（見出しと、ケースの範囲）を並べる。1 行に 1 まとまり。p@5 1.1 アクセスの制御:1.1-* なら 5 枚目に、タスク 1.1 の全部
    n 3 =5 みなと商店のいまの構成                         ← 3 枚目に、5 枚目と同じ図の「いまの構成」を描く。g 74 =5 なら、74 枚目にも同じ完成図を置く
    f 12 サインインから API の呼び出しまで                ← 12 枚目の「構成と流れ」の図を描き直す。| で図（線に番号）、s 見出し：説明 で、番号ごとの説明
    h 24 しくみと設定：文                                  ← 24 枚目の「詳しく」を、この行だけで書き直す（1 行に 1 項目。自動で組んだ中身は使わない）
    ~ 直す前 => 直した後                                  ← 本文の語の直し（デッキの全部）"""
import glob, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
KEY = dict(m='m', d='d', e='e', w='w', c='c', x='cw', t='t')
SEC = re.compile(r'(<section\b[^>]*>)(.*?)(</section>)', re.S)
def width(t): return sum(1 if ord(c) > 0x2E7F else .56 for c in t)
def head(b, inner, plain):
    k = 1640 / max(1, width(plain)) / 64 * .97; st = '' if k >= 1 else ' style="font-size:%dpx"' % max(44, 64 * k)
    return re.sub(r'<h2\b[^>]*>.*?</h2>', lambda m: '<h2%s>%s</h2>' % (st, inner), b, count=1, flags=re.S)
def cover(s, t):
    """表紙と最後のページの大きい題"""
    a, b = t.split('／'); k = min(1, 760 / (max(width(a), width(b)) * 100))
    h = '<h1%s>%s<br><span class="accent">%s</span></h1>' % ('' if k == 1 else ' style="font-size:%dpx"' % (100 * k), html.escape(a, quote=False), html.escape(b, quote=False))
    s = re.sub(r'<h1\b[^>]*>.*?</h1>', lambda m: h, s, flags=re.S); j = s.rfind('<section')
    return s[:j] + re.sub(r'<h2\b[^>]*>.*?</h2>', '<h2 style="font-size:%dpx">%s<br><span class="accent">%s</span></h2>' % (min(64, 800 / max(width(a), width(b))), html.escape(a, quote=False), html.escape(b, quote=False)), s[j:], count=1, flags=re.S)
CSS = '''
.slide.episode.cmpnew .ep{display:flex;flex-direction:column;gap:22px;flex:1 1 0;min-height:0}
.slide.episode.cmpnew .ep svg.cmp2{flex:0 0 auto;width:1664px;height:474px}
.slide.episode.cmpnew .eptext{grid-template-columns:1fr 1fr;gap:24px}
.slide.episode.cmpnew .eptext p{font-size:27px;line-height:1.45;padding:16px 26px}
.slide.episode.cmpnew .eptext b{font-size:24px}
'''
STORY = '''
.story{display:flex;align-items:center;gap:22px;background:#FFFFFF;border:2px solid #E3DFD6;border-radius:18px;padding:4px 18px;margin:-22px 0 -18px}
.story .st-when{flex:none;font-size:25px;font-weight:700;color:#FFFFFF;background:var(--accent);border-radius:12px;padding:6px 16px}
.story .st-ev{flex:1;font-size:25px;line-height:1.3;color:#1F2328}
.story .st-no{flex:none;font-size:24px;font-weight:700;color:#57606A;white-space:nowrap}
'''
def expand(f, num=False):
    """枠の * に、文字だけの札（tag）も入れる。比較の図では、説明のない番号を描かない"""
    t = '\n'.join(f) if num else re.sub(r'(>[\w,]+(?: (?:bad|dash|x|both))*) \d+(?=[ ;]|$)', r'\1', '\n'.join(f), flags=re.M); ids = re.findall(r'(?:^|[|&])\s*(\w+)[-+]?=tag:', t, re.M)
    L = t.split('\n'); c = [x for x in L if re.match(r'\|? *\[cloud', x)]; k = next((n for n, x in enumerate(L) if re.match(r'\|? *\[', x)), 0)   # 枠は AWS Cloud を先に（中身が同じとき、リージョンを内側にする）
    if c: L = L[:k] + c + [x for x in L[k:] if x not in c]; t = '\n'.join(L)
    return re.sub(r'(\[[^\]]+\] )\*(?= |$)', lambda m: m[1] + ' '.join(['*'] + ids), t, flags=re.M) if ids else t
def drawn(text, make, where):
    """線の文が図に入らないときは、その文だけを外して描き直す"""
    import arch
    for _ in range(5):
        try: return make(text)
        except arch.ArchError as e:
            m = re.search('文を置けない：(.+?)（|線の文が、線に重なる：([^／]+)', str(e)); w = m and (m[1] or m[2]).strip()
            n = w and re.sub(r'(>[^;\n]*?) =?%s(?= *(?:;|$))' % re.escape(w), r'\1', text, flags=re.M)
            if not n or n == text: raise
            print(where, '文を外した：', w); text = n
    raise arch.ArchError('文が入らない')
def redraw(b, c, f, right, accent, i, used, total=0):
    sys.path.insert(0, ROOT + '/tools/make'); import arch
    m = re.search(r'(<div class="ep">)(.*?)(</div>\s*<div class="(?:explain|notes|tip|detail))', b, re.S)
    if not m: print(i, c['id'], '図の場所が分からない'); return b
    old = m[2]; bad = f.get('b')
    if not bad:
        q = re.search(r'問題点</text>(.*?)</g>', old, re.S) or re.search(r'問題点</b>(.*?)</p>', old, re.S)
        bad = html.unescape(re.sub(r'<[^>]+>', '', q[1])) if q else ''
    q = re.search(r'>求められていること</text>\s*<text[^>]*>(.*?)</text>', old, re.S); ask = f.get('?') or (html.unescape(re.sub(r'<[^>]+>', '', q[1])) if q else ''); story = ''
    if ask and total:                                                            # 図の上の帯。「? 会社の状況の札｜起きた問題」か「? 求められていること」
        w, z, e = ask.partition('｜'); w, e = (w, e) if z else ('求められていること', w); b = re.sub(r'\s*<div class="story(?: ask)?">.*?</div>', '', b, count=1, flags=re.S); m = re.search(r'(<div class="ep">)(.*?)(</div>\s*<div class="(?:explain|notes|tip|detail))', b, re.S)
        story = '<div class="story ask"><span class="st-when">%s</span><span class="st-ev">%s</span><span class="st-no">ケース %s / %d</span></div>\n    ' % (html.escape(w, quote=False), html.escape(e, quote=False), c['id'].rpartition('-')[2], total)
    try: v = drawn(expand(f['fig']), lambda x: arch.compare(x, '', f.get('!', c['wrong'].split('。')[0]), right, accent), i + ' ' + c['id'])
    except (arch.ArchError, Exception) as e: print(i, c['id'], '図：', e); return b
    v = v.replace('height="540" viewBox="0 0 1664 540"', 'height="474" viewBox="0 68 1664 474"', 1); v = re.sub(r'(<g font-family="[^"]*">).*?(<rect x="0(?:\.0)?" y="70)', r'\1\2', v, count=1, flags=re.S)
    used.update(arch.icons_of(v)); t = lambda x: html.escape(x, quote=False)
    return b[:m.start()] + story + '<div class="ep">' + v + '<div class="eptext"><p class="bad"><b>⚠ 問題点</b>%s</p><p class="key"%s><b>見分け方（問題文のキーワード）</b>%s</p></div>' % (t(bad), ' style="font-size:%dpx"' % (23 if width(c['key']) > 100 else 25) if width(c['key']) > 78 else '', t(c['key'])) + m[3] + b[m.end():]
def goal(b, f, accent, i, n, used, cases):
    """全体の図。f['now'] なら「いまの構成」、そうでなければ「完成図」。番号は「ケース7」の札になり、横に題の一覧が付く（hover.py）"""
    sys.path.insert(0, ROOT + '/tools/make'); import arch
    t = expand(f['fig']); now = f.get('now'); m = {x for k in re.findall(r'#([\d.,-]+)', t) for x in k.split(',')}; m = {x for x in m if x in cases or x.isdigit() and int(x) in cases}
    if len(m) != len(re.findall(r'#[\d.]', t)) and not m: print(i, n, '図の番号に合うケースが無い')
    for size in ((1240, 770), 'goal') if len(m) <= 16 else ('goal',):   # 右に一覧を置く幅で描く。入らないときと、ケースが 17 以上のときは、横いっぱいに描く
        try: v = drawn(t, lambda x: arch.fig(x, f['t'].replace('**', ''), size, accent, side='-' if now else '+', case=True, cases=cases), '%s %d' % (i, n)); break
        except Exception as e: err = e
    else: print(i, n, '全体の図：', err); return b
    if size == 'goal' and len(m) <= 16: print(i, n, '全体の図は横いっぱいで描いた（', err, '）')
    v = v.replace('<svg class="arch"', '<svg class="arch" data-view="%s"' % ('now' if now else 'goal'), 1); used.update(arch.icons_of(v))
    b = re.sub(r'<div class="ep lfmini">.*?(?=<div class="(?:explain|notes|tip|detail))', '<div class="ep"></div>\n    ', b, count=1, flags=re.S) if 'class="ep lfmini"' in b else b   # CLF・SAA の古い一覧つきの図は、図も一覧も描き直す
    if '<div class="ep' in b: return re.sub(r'<div class="ep(?: withnum)?">.*?(</div>\s*(?:<ol class="numlist[^"]*">.*?</ol>\s*)?<div class="(?:explain|notes|tip|detail))', lambda m: '<div class="ep">' + v + m[1], b, count=1, flags=re.S)
    return re.sub(r'(</h2>).*?(\s*<div class="explain">)', lambda m: '%s\n    <div class="ep">%s</div>%s' % (m[1], v, m[2]), b, count=1, flags=re.S)
def flow(b, f, accent, i, n, used):
    """構成と流れの図。左に構成図、右に番号ごとの説明"""
    sys.path.insert(0, ROOT + '/tools/make'); import arch, archfig, figs; figs.A[0] = accent
    st = [tuple(x.split('：', 1)) if '：' in x[:24] else x for x in f.get('s', [])]; t = expand(f['fig'], True)
    for x in f.get('s', []):
        if 23 < x.find('：') < 45: print(i, n, '説明の見出しが長くて、本文になった（22 字までにする）：', x[:30])
    try: v = drawn(t, lambda x: archfig.MECH(x, f['t'], st, accent), '%s %d' % (i, n))
    except Exception as e: print(i, n, '流れの図：', e); return b
    got = {int(x) for x in re.findall(r'<path data-n="(\d+)"', v)}
    if got != set(range(1, len(st) + 1)): print(i, n, '図の番号と説明の数が合わない：図', sorted(got), '説明', len(st))
    used.update(arch.icons_of(v)); return re.sub(r'(</h2>).*?(\s*<div class="explain">)', lambda m: '%s\n    %s%s' % (m[1], v.replace('<svg class="mech"', '<svg class="carded mech"', 1), m[2]), b, count=1, flags=re.S)
def groups(b, plan, cases, titles):
    """試験で問われることのまとまりごとに、ケースの番号と題を並べる。範囲は、1-4 か 1,3,5（タスクが 1 つのデッキ）、1.2-*（そのタスクの全部）、1.2-3"""
    ids = [x['id'] for x in cases]; one = ids[0].rpartition('-')[0]; key = lambda x: (x.rpartition('-')[0], int(x.rpartition('-')[2])); got = []
    def pick(r):
        v = []
        for x in r.replace(' ', '').split(','):
            if x.endswith('-*'): v += sorted((i for i in ids if i.startswith(x[:-1])), key=key)
            elif '.' in x: v.append(x)
            else: a, _, z = x.partition('-'); v += ['%s-%d' % (one, n) for n in range(int(a), int(z or a) + 1)]
        got.extend(v); return v
    v = ''.join('<div><h3>%s</h3><ol class="numlist">%s</ol></div>' % (html.escape(h), ''.join('<li><a href="#c%s"><b>ケース%s</b><span>%s</span></a></li>' % (x.replace('.', '-'), x.rpartition('-')[2], html.escape(titles.get(x) or '', quote=False)) for x in pick(r))) for h, r in plan)
    if sorted(got) != sorted(ids): raise SystemExit('ケースのまとまりに、足りないか余った番号がある：足りない %s、余り %s' % (sorted(set(ids) - set(got)), sorted(x for x in got if x not in ids or got.count(x) > 1)))
    if '<div class="explain">' not in b: return re.sub(r'(</h2>).*?(?=\s*(?:<aside|<span class="tip more"|<div class="detail"|</section>|$))', lambda m: '%s\n    <div class="plan n%d">%s</div>' % (m[1], len(plan), v), b, count=1, flags=re.S)
    return re.sub(r'(</h2>).*?(\s*<div class="explain">)', lambda m: '%s\n    <div class="plan n%d">%s</div>%s' % (m[1], len(plan), v, m[2]), b, count=1, flags=re.S)
BAR = re.compile(r'<rect x="0" y="[\d.]+" width="1664" height="44"[^>]*/><text[^>]*>この章で直すこと（番号＝図の番号＝ケースの番号）</text>')
def boiler(s):
    """どのデッキにもある題を、単独で分かる文にする"""
    P = re.split(r'(?=<section\b)', s); tx = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
    parts = [html.unescape(x) for x in dict.fromkeys(re.findall(r'data-part="(\d\.\d [^"]+)"', s))]; topic = parts[0] if len(parts) == 1 else ''
    for i, b in enumerate(P):
        m = re.search(r'<h2\b[^>]*>(.*?)</h2>', b, re.S)
        if not m: continue
        t = tx(m[1]); n = None; k = re.search(r'data-(?:case|part)="(\d\.\d)', b); k = k[1] if k else (topic[:3] if topic else '')
        q = re.fullmatch(r'分野 ?(\d) ?は、?採点(?:対象)?の ?(\d+)%[。 ]*(?:このデッキは|(前編|中編|後編)は) ?タスク ?([\d.・〜 ]+)(.*)', t)
        if q: n = '分野 %s の配点は %s%%：このデッキはタスク %s%s' % (q[1], q[2], q[4].strip(), q[5] or ' を扱う')
        q = re.fullmatch(r'分野 ?(\d) ?は、?採点(?:対象)?の ?(\d+)%', t)
        if q: n = '分野 %s の配点は %s%%' % (q[1], q[2])
        q = re.fullmatch(r'(?:このデッキで学ぶ \d+ つのテーマ|(?:このデッキで|今のみなと商店で) ?直す ?(\d+) ?か所)', t)
        if q and topic and not q[1] and 'casenum' not in b: n = '%s：3 つのテーマで学ぶ' % topic
        elif q and topic: n = '%s：みなと商店の構成で直す %s か所' % (topic, q[1] or len(set(re.findall(r'data-case="\d\.\d ケース(\d+)', s))))
        q = re.fullmatch(r'(?:(\d\.\d) で使う ?サービス|この章で使うサービスと機能|この章のサービス)(?:：([^（]*))? ?(（\d/\d）)?(?:：.*)?', t)
        if q and 'svrow' in b:
            r = [re.sub(r'^(?:Amazon|AWS) |（[^）]*）', '', tx(x)) for x in re.findall(r'<div class="svrow[^"]*"><b>(.*?)</b>', b, re.S)]; v = []
            for x in r:
                if width('・'.join(v + [x])) < (22 if q[3] else 25) - (2.5 if len(r) > len(v) + 1 else 0) or not v: v.append(x)
                else: break
            if r: n = '%s で使うサービス%s：%s%s' % (q[1] or k, q[3] or '', '・'.join(v), ' など' if len(v) < len(r) else '')
        q = re.fullmatch(r'問題文の(?:言葉から、答えを当てる|キーワードと答え|キーワードと正解の対応|キーワードと正解のサービス)(（\d/\d）)?', t)
        if q: n = '%s問題文のキーワードと正解の対応%s' % (k + ' の' if k else '', q[1] or '')
        if n: a, c, z = n.partition('：'); P[i] = head(b, html.escape(a, quote=False) + c + ('<span class="accent">%s</span>' % html.escape(z, quote=False) if z else ''), n)
    return ''.join(P)
HUE = {'CLF': '#0369A1', 'AIF': '#4338CA', 'SAA': '#1E3A8A', 'DVA': '#0F766E', 'SOA': '#4D7C0F', 'DEA': '#6D28D9', 'MLA': '#A21CAF'}   # 試験ごとに 1 色（基準の 3）。間違いの赤と見分けにくい色（橙・茶）は使わない
KEEP = {'FAF8F3', 'F6F8FA', 'F3F5F7', 'E6F4F4', 'E3F4F4', 'F3F1EC', 'F1F3F5', 'F1EEE6', 'EEF1F4', 'F4F1EA', 'F7F5F0'}   # 地の色と、AWS の枠の面の色
def hue(s):
    """デッキの色を、試験の色にそろえる。色を白と混ぜた薄い色（図の面など）も、同じ割合で置き換える"""
    q = re.search(r'<title>[^<]*?\b([A-Z]{3})-C\d\d', s); m = re.search(r'--accent:\s*(#[0-9A-Fa-f]{6})', s); new = q and HUE.get(q[1])
    if not new or not m or m[1].upper() == new: return s
    rgb = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]; A, B = rgb(m[1]), rgb(new)
    def one(k):
        h = k[0].upper()
        if h == m[1].upper(): return new
        c = rgb(h); r = [(255 - x) / (255 - a) for x, a in zip(c, A) if a < 250]
        if min(c) < 200 or max(c) - min(c) < 3 or max(r) - min(r) > .02 or h[1:] in KEEP: return k[0]
        t = sum(r) / len(r); return '#%02X%02X%02X' % tuple(round(255 - t * (255 - b)) for b in B)
    s = re.sub(r'#[0-9A-Fa-f]{6}\b', one, s)
    return re.sub(r'rgba\(%d, *%d, *%d,' % tuple(A), 'rgba(%d,%d,%d,' % tuple(B), s)
def common(s):
    """全部のデッキに同じ直しをする。くり返しても結果は同じ"""
    s = hue(s)
    s = re.sub(r'ケースの順に(<span class="accent">)?みなと商店が育つ(</span>)?', lambda m: '%sみなと商店の成長%sとケースの対応' % (m[1] or '', m[2] or ''), s)
    def one(m):
        if not BAR.search(m[0]): return m[0]
        h = float(re.search(r'viewBox="0 0 1664 ([\d.]+)"', m[0])[1]) - 56
        return re.sub(r'(<svg class="carded[^"]*" width="1664" height=")[\d.]+(" viewBox="0 0 1664 )[\d.]+', lambda k: '%s%g%s%g' % (k[1], h, k[2], h), BAR.sub('', m[0]), count=1)
    s = re.sub(r'<span class="tip" tabindex="0" data-tip="(?:Amazon|AWS)：[^"]*">(Amazon|AWS)</span>(?=[  ]?(?:<span class="tip"|[A-Z]))', r'\1', s)   # サービス名の頭の Amazon・AWS に、別の説明を付けない
    s = s.replace('このデッキで足すコンポーネント', 'このデッキで足すサービス')
    s = re.sub(r'\n?\.glcols\[style\] dl\.gl dt\{[^}]*\}\.glcols\[style\] dl\.gl dd\{[^}]*\}', '', s)   # 前の版で、くり返し入った行
    s = re.sub(r'<(t?span) class="tip"[^>]*>\s*</\1>', '', s)                 # 文の直しで、中身がなくなった用語の札
    s = re.sub(r'(<style\b[^>]*>)(.*?)(</style>)', lambda m: m[1] + re.sub(r'\n{2,}', '\n', m[2]) + m[3], s, flags=re.S)
    s = re.sub(r'(?<=>)(\d+)(項目|件|問|枚)(?=</)', r'\1 \2', s); s = s.replace('この分野の', 'このタスクの') if len({x[:3] for x in re.findall(r'data-anchor="c(\d-\d)-', s)}) == 1 else s
    s = s.replace('pre .line{opacity:.5', 'pre .line{opacity:.72')
    return grow(boiler(SEC.sub(lambda m: marks(one(m)), s)))
def grow(s):
    """「みなと商店の成長とケースの対応」のページを、各ケースの比較のページの帯（会社の状況と、起きた問題）から作る"""
    S = {}; tx = lambda x: re.sub(r'<[^>]+>', '', x).strip()
    for b in SEC.finditer(s):
        a = re.search(r'data-anchor="c(\d)-(\d)-(\d+)"', b[1]); w = re.search(r'<span class="st-when">(.*?)</span><span class="st-ev">(.*?)</span>(?:<span class="st-no">|<svg class="dots"|\s*</div>)', b[2], re.S)
        if a and w: S.setdefault('%s.%s' % (a[1], a[2]), []).append((int(a[3]), w[1], w[2]))
    def one(m):
        b = m[2]; h = re.search(r'<h2\b[^>]*>(.*?)</h2>', b, re.S)
        if not h or '成長' not in tx(h[1]) or 'ケースの対応' not in tx(h[1]): return m[0]
        k = re.search(r'data-(?:case|part)="(\d\.\d)', m[1]); v = sorted(S.get(k[1] if k else '', []))
        if len(v) < 3: return m[0]
        co = re.search(r'<p class="growco">.*?</p>', b, re.S)
        if co: co = co[0]
        else:
            L = [(float(x), tx(t)) for x, t in re.findall(r'<text\b[^>]*? x="([\d.]+)"[^>]*>(.*?)</text>', b, re.S)]; L = [t for x, t in L if x < 440 and t]; i = next(j for j, t in enumerate(L) if '販売' in t) + 1
            co = '<p class="growco"><b>%s</b>：%s%s</p>' % (L[0], ''.join(L[1:i]), ''.join('<span><b>%s</b>（%s）</span>' % (a, z) for a, z in zip(L[i::2], L[i + 1::2])))
        n = len(v); f, q = (28, 15) if n <= 7 else (27, 11) if n <= 9 else (26, 8) if n <= 11 else (25, 7) if n <= 13 else (23, 4)
        t = '<table class="grow" style="--gf:%dpx;--gq:%dpx"><thead><tr><th>ケース</th><th>会社の状況</th><th>起きた問題</th></tr></thead><tbody>%s</tbody></table>' % (f, q, ''.join('<tr><th><a href="#c%s-%d">ケース%d</a></th><td class="when">%s</td><td>%s</td></tr>' % (k[1].replace('.', '-'), i, i, w, re.sub('。$', '', e)) for i, w, e in v))
        x = 'タスク %s の %d%sのケースを、みなと商店の成長の順に並べた表です。会社の状況は物語の設定で、数字は AWS の仕様ではありません。ケースの番号を選ぶと、そのケースのページに移動します。' % (k[1], n, ' 個' if n > 9 else ' つ')
        b = re.sub(r'(</h2>).*?(\s*<div class="explain">)', lambda q: '%s\n    %s\n    %s%s' % (q[1], co, t, q[2]), b, count=1, flags=re.S)
        b = re.sub(r'(<div class="explain">(?:<b>解説</b>)?).*?(</div>)', lambda q: q[1] + x + q[2], b, count=1, flags=re.S); b = re.sub(r'(<aside class="notes">).*?(</aside>)', lambda q: q[1] + x + q[2], b, count=1, flags=re.S)
        b = re.sub(r'(<span class="tip more"[^>]*data-tip=")[^"]*', lambda q: q[1] + '解説：' + x, b, count=1); return m[1] + b + m[3]
    return SEC.sub(one, s)
def marks(b):
    """説明のない丸い番号をなくす：ケースの番号は、どのページでも「ケース7」と書く"""
    h = b[:b.find('>')]; c = lambda x: str(MARU.index(x) + 1)
    b = re.sub(r'(data-section="[^"]*?)\s*・\s*完成図の[①-⑳]+(?=")', r'\1', b, count=1)
    b = re.sub(r'<svg class="dots"[^>]*aria-label="ケース(\d+)／(\d+)".*?</svg>', r'<span class="st-no">ケース \1 / \2</span>', b, flags=re.S)
    b = re.sub(r'<span class="cnum">[①-⑳]</span>(?=ケース)', '', b); b = re.sub(r'<small>完成図の[①-⑳]+</small>', '', b)
    if 'class="kw recap"' in b:                                                # まとめの表。1 つの行に 2 つのケースがあることもある
        b = re.sub(r'<tr><td>.*?</td>', lambda m: re.sub(r'([①-⑳])\s*', lambda q: '<b class="cno">ケース%s</b>　' % c(q[1]), m[0]) if re.match(r'<tr><td>(?:[①-⑳]|<b class="cno">)', m[0]) else m[0], b, flags=re.S)
        b = re.sub(r'<th>(?:みなと商店の(?:困りごと|課題)|よくある間違い)</th><th>(?:使ったサービス|正しい設計で使うサービス|正しい設計)</th>', '<th>よくある間違い</th><th>正しい設計</th>', b)
    if 'data-view=' in b or re.search(r'data-case="[^"]*(?:ゴール|全体)|完成図|まとめ図', h) or re.search(r'<h2\b[^>]*>(?:(?!</h2>).)*(?:完成図|まとめ図)', b, re.S):
        def words(m):
            t = re.sub(r'([①-⑳])〜([①-⑳])', lambda q: 'ケース%s〜%s' % (c(q[1]), c(q[2])), m[0]); return re.sub(r'[①-⑳]+', lambda q: 'ケース' + '・'.join(c(x) for x in q[0]), t)
        b = re.sub(r'<div class="explain">.*?</div>|<aside class="notes">.*?</aside>|<span class="tip more"[^>]*>', words, b, flags=re.S)
    return b
MARU = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
def uniq(s):
    """矢印の先などの id を、ページごとに別の名前にする（同じ id がほかのページにあると、隠れたページの物が使われて、矢印の先が消える）"""
    n = [0]
    def one(m):
        n[0] += 1; b = m[0]
        for k in sorted(set(re.findall(r'<(?:marker|clipPath|linearGradient|radialGradient|pattern|mask|filter)\b[^>]*? id="([^"]+)"', b)), key=len, reverse=True):
            v = re.sub(r'-s\d+$', '', k) + '-s%d' % n[0]
            if v != k: b = re.sub(r'(id="|url\(#|href="#)%s(?=["\)])' % re.escape(k), lambda q: q[1] + v, b)
        return b
    return SEC.sub(one, s)
def build(i):
    data, titles, pages, subs, cur, case, figs, plan = {}, {}, {}, [], None, None, {}, {}
    for l in open('%s/src/%s.txt' % (HERE, i), encoding='utf-8'):
        l = l.rstrip('\n'); k, _, v = l.partition(' ')
        if not l.strip(): continue
        if k == '#': cur, _, t = v.partition(' '); case = cur; data[cur] = {}; titles[cur] = t.strip()
        elif k == '@': n, _, t = v.partition(' '); pages[0 if n == 'C' else int(n)] = t   # @ C は、表紙（1行目／2行目）
        elif k == 'p' or re.fullmatch(r'p@\d+', k): h, _, r = v.rpartition(':'); plan.setdefault(int(k[2:] or 3), []).append((h, r))   # 3 ページ目（p@5 なら 5 ページ目）：ケースのまとまり
        elif k in ('g', 'n', 'f') and len(k) == 1:
            n, _, t = v.partition(' '); q = re.match(r'=(\d+) ?', t); cur = k + n if k == 'f' else 'g' + n; figs[cur] = {'t': t[q.end():] if q else t, 'now': k == 'n'}
            if q: figs[cur]['fig'] = figs['g' + q[1]]['fig']; figs[cur]['t'] = figs[cur]['t'] or figs['g' + q[1]]['t']
        elif k == 's': figs[cur].setdefault('s', []).append(v)
        elif k == '|': figs.setdefault(cur, {}).setdefault('fig', []).append(v)
        elif k in '!?b' and len(k) == 1: figs.setdefault(cur, {})[k] = v
        elif k == '~': subs.append(v.split(' => '))
        elif k == 'h': n, _, r = v.partition(' '); h, _, t = r.partition('：'); data.setdefault('p' + n, {}).setdefault(h, []).append(t)   # そのページの「詳しく」を、全部書き直す
        elif k in KEY: data[case].setdefault(KEY[k], []).append(v)
        else: raise SystemExit('%s: 読めない行 %s' % (i, l))
    json.dump(data, open('%s/%s.json' % (HERE, i), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.path.insert(0, HERE); import detail, gloss
    p = glob.glob('%s/decks/*/%s.html' % (ROOT, i))[0]; s = open(p, encoding='utf-8').read()
    for a, b in subs:
        if a not in s and b not in s: print(i, '語が見つからない', a)
        s = s.replace(a, b)
    s = gloss.run(common(s), i)[0]; open(p, 'w', encoding='utf-8').write(s); d = detail.deck(p); ids = {c['id']: c for c in d['cases']}; at = {c['slide']: c for c in d['cases']}
    for x in data:
        if x not in ids and x[0] != 'p': print(i, 'ケースが無い', x)
    for x in ids:
        if x not in data: print(i, '補足が無い', x)
    accent = re.search(r'--accent:\s*(#[0-9A-Fa-f]{6})', s)[1]; used = set()
    def link(task):
        """図の番号 → (ケースの番号, 題)。そのタスクのページでは 7、全体のページでは 1.2-7"""
        one = len({x.rpartition('-')[0] for x in ids}) == 1; r = {}
        for x, c in ids.items(): t, _, k = x.rpartition('-'); v = (x, titles.get(x) or re.sub(r'^ケース\s*\d+\s*[：:]\s*', '', c['title'])); r['%s-%s' % (t, k)] = v; r.update({int(k): v} if one or t == task else {})
        return r
    n = [0]
    def one(m):
        n[0] += 1; c = at.get(n[0]); b = m[2]
        if c and titles.get(c['id']): t = titles[c['id']]; b = head(b, 'ケース%s：<span class="accent">%s</span>' % (c['id'].split('-')[-1], html.escape(t, quote=False)), 'ケース00：' + t)
        if c and figs.get(c['id'], {}).get('fig'): b = redraw(b, c, figs[c['id']], titles[c['id']] or c['title'], accent, i, used, sum(1 for x in ids if x.rpartition('-')[0] == c['id'].rpartition('-')[0]))
        if figs.get('g%d' % n[0]): q = re.search(r'data-part="(\d\.\d)', m[1]); b = goal(b, figs['g%d' % n[0]], accent, i, n[0], used, link(q[1] if q else ''))
        if figs.get('f%d' % n[0]): b = flow(b, figs['f%d' % n[0]], accent, i, n[0], used)
        if n[0] in plan: b = groups(b, plan[n[0]], d['cases'], {x: titles.get(x) or re.sub(r'^ケース\s*\d+\s*[：:]\s*', '', q['title']) for x, q in ids.items()})
        if n[0] in pages and not c: t = html.escape(pages[n[0]], quote=False); b = head(b, re.sub(r'\*\*(.+?)\*\*', r'<span class="accent">\1</span>', t), t.replace('**', ''))
        a = m[1]
        if 'class="carded mech"' in b and 'figfill' not in a: a = re.sub(r'class="slide\b', 'class="slide mech figfill', a, count=1)
        elif 'class="carded mech"' in b and ' mech' not in a: a = a.replace('figfill', 'mech figfill', 1)
        if 'data-view="now"' in b and 'episode' not in a: a = re.sub(r'class="slide(?: figfill)?\b', 'class="slide episode big', a, count=1)
        if 'class="carded cmp2"' in b and 'eptext' in b and 'episode' in a and 'cmpslide' not in a and 'cmpnew' not in a: a = a.replace('slide episode', 'slide episode cmpnew', 1)
        if 'class="story ask"' in b and 'cmpslide' in a: a = a.replace('cmpslide', 'cmpnew')      # 帯を HTML で置いたページは、ほかのデッキと同じ配置にする
        return a + b + m[3]
    if 0 in pages: s = cover(s, pages[0])
    s = SEC.sub(one, s); ic = json.load(open(ROOT + '/tools/make/parts/icons.json', encoding='utf-8')) if used else {}
    add = [k for k in sorted(used) if 'id="%s"' % k not in s]
    if add: s = s.replace('<symbol ', ''.join(ic[k] for k in add) + '<symbol ', 1)
    s = re.sub(r'\n\.slide\.episode\.cmpnew [^\n]*', '', s)
    if used: s = s.replace('</style>', CSS + ('' if '.story{' in s else STORY) + '</style>', 1)
    import hover; open(p, 'w', encoding='utf-8').write(s); s = uniq(hover.run(s, detail.deck(p)['cases'])); open(p, 'w', encoding='utf-8').write(s)
    print(i, 'ケース', sum(1 for x in data if x[0] != 'p'), '題', sum(1 for t in titles.values() if t), 'ページ', len(pages))
if __name__ == '__main__':
    if sys.argv[1] == '--common':
        sys.path.insert(0, HERE); import gloss
        for p in sys.argv[2:]: s = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8').write(uniq(gloss.run(common(s), os.path.basename(p)[:-5])[0]))
    else:
        for i in sys.argv[1:]: build(i)
