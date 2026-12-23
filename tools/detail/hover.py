# -*- coding: utf-8 -*-
"""図のホバーの説明と、番号とケースの対応表を入れる。何度実行しても結果は同じ。
- arch.py の図：部品と枠の題（<g class="pt" data-ic data-say>）を、サービスの説明・この図での役目・いまの問題や直した後の状態・役目の中の用語の説明が出る <g class="svc"> にする
- それ以外の図：アイコンに、サービス名と説明（svc.json）を付ける
- 図の中の文字のうち、そのデッキの用語にあるものに、点線の下線と用語の説明を付ける
- 全体の図（いまの構成・完成図）：ケースの番号に題とリンクを付け、図の横に「ケース7 題」の一覧を置く
- 構成と流れの図：右の説明の見出しを「図の流れ：左の図の番号 1〜4 の説明」にし、同じ番号の線と説明に data-n を付ける（マウスを置くと、同じ番号だけが目立つ）
CSS と動きは fig.css と fig.js。"""
import json, os, re, html, sys
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: open('%s/%s' % (HERE, n), encoding='utf-8').read()
SVC = json.loads(rd('svc.json')); CSS = rd('fig.css').strip(); JS = rd('fig.js').strip() + '\n'
USE = re.compile(r'(<g class="svc"[^>]*>\s*(?:<title>[^<]*</title>)?\s*)?<use href="#(aws-[\w-]+)"([^>]*?)(?:/>|></use>)(\s*</g>)?', re.S)
PT = re.compile(r'<g class="(?:pt|svc)" (?=[^>]*data-say=)([^>]*)>(.*?)</g>', re.S)
BIG = r'<svg\b(?=[^>]*(?:data-view="|viewBox="0 [\d.]+ 1[1-9]\d\d)).*?</svg>'
FULL = BIG.replace('.*?</svg>', r'(?:(?!</?svg\b).|<svg\b(?:(?!</?svg\b).)*</svg>)*</svg>')   # 流れの図は svg の中に svg があるので、外側の </svg> まで取る
MARU = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
E = lambda x: html.escape(x, quote=True)


def terms(s):
    """デッキの用語 → 説明（表示の文字がそのまま用語の頭にあるものだけ）"""
    t = {}
    for d, w in re.findall(r'<(?:t?span) class="tip"[^>]*data-tip="([^"]*)"[^>]*>([^<]+)</(?:t?span)>', s):
        w = html.unescape(w).strip()
        if len(w) > 1 and not d.startswith('番号の意味'): t.setdefault(w, d)
    return t


def parts(svg, used, T, rx):
    """arch.py の部品と枠の題に、ホバーの説明を付ける。公式の説明がない札（tag など）は、そのまま（中の用語に下線が付く）"""
    def one(m):
        at = dict(re.findall(r'([\w-]+)="([^"]*)"', m[1])); k = at['data-ic']
        if k not in SVC: return '<g class="pt" %s>%s</g>' % (' '.join('%s="%s"' % (a, at[a]) for a in ('data-ic', 'data-say', 'data-ns', 'data-c') if at.get(a)), m[2])
        used.add(k); n, r, st = (html.unescape(at['data-say']).split('｜') + ['', '', ''])[:3]; seen = []
        for w in rx.findall(E('　'.join((n, r, st)))) if rx else []:
            d = html.unescape(T[html.unescape(w)])
            if d not in seen and html.unescape(w) not in SVC[k][0] and d.split('：')[0] not in SVC[k][0]: seen.append(d)
        at['data-terms'] = E('｜'.join(seen[:3])); role = '%s（%s）' % (n, r) if n and r else n or r
        body = re.sub(r'<tspan class="tip"[^>]*>([^<]*)</tspan>', r'\1', m[2])
        return '<g class="svc" data-svc="%s" %s tabindex="0" role="button" aria-label="%s">%s</g>' % (k, ' '.join('%s="%s"' % (a, at[a]) for a in ('data-ic', 'data-say', 'data-terms', 'data-ns', 'data-c') if at.get(a)), E(SVC[k][0] + ('。この図では、' + role if role else '')), body)
    return PT.sub(one, svg)


def icons(svg, used):
    def one(m):
        k = m[2][4:]
        if k not in SVC: return m[0]
        used.add(k); n = E(SVC[k][0])
        g = '<g class="svc" data-svc="%s" tabindex="0" role="button" aria-label="%s"><title>%s</title><use href="#%s"%s/></g>' % (k, n, n, m[2], m[3])
        return g if m[1] and m[4] else (m[1] or '') + g + (m[4] or '')
    return USE.sub(one, svg)


def labels(svg, T, rx):
    """図の文字に、用語の説明を付ける（1 つの図で、同じ用語は 1 回）"""
    seen = set(html.unescape(x) for x in re.findall(r'<tspan class="tip"[^>]*>([^<]+)</tspan>', svg))
    def one(m):
        b = m[2]
        if '<' in b or 'data-num' in m[1] or 'data-fit' in m[1] or not b.strip(): return m[0]
        def w(k):
            x = html.unescape(k[0])
            if x in seen: return k[0]
            seen.add(x); return '<tspan class="tip" data-tip="%s">%s</tspan>' % (T[x], k[0])
        return m[1] + rx.sub(w, b) + m[3]
    out = re.split(r'(<g class="svc" [^>]*data-say=.*?</g>)', svg, flags=re.S)                     # 説明つきの部品の中には、二重に付けない
    return ''.join(x if i % 2 else re.sub(r'(<text\b[^>]*>)(.*?)(</text>)', one, x, flags=re.S) for i, x in enumerate(out))


def boxes(a, T, rx):
    """比較の図の下の「問題点」「見分け方」の文に、用語の説明を付ける（帯とその欄で、同じ用語は 1 回）"""
    from gloss import AFTER
    seen = {html.unescape(d).split('：')[0] for d in re.findall(r'<span class="tip"[^>]*data-tip="([^"]*)"', ''.join(re.findall(r'<div class="(?:story|eptext)">.*?</div>', a, re.S)))}
    def one(m):
        P = re.split(r'(<span\b.*?</span>)', m[2], flags=re.S)
        for i in range(0, len(P), 2):
            t = P[i]; after = re.sub(r'<[^>]+>', '', ''.join(P[i + 1:]))
            def w(k):
                x = html.unescape(k[0]); n = html.unescape(T[x]).split('：')[0]
                if n in seen or x in AFTER and (t[k.end():] + after).startswith(AFTER[x]): return k[0]
                seen.add(n); return '<span class="tip" tabindex="0" data-tip="%s">%s</span>' % (T[x], k[0])
            P[i] = rx.sub(w, t)
        return m[1] + ''.join(P) + m[3]
    return re.sub(r'(<p class="(?:bad|key)"[^>]*><b>.*?</b>)(.*?)(</p>)', one, a, flags=re.S)


def steps(svg):
    """構成と流れの図：説明の見出しに、どの番号の説明かを書き、同じ番号の丸と説明に data-n を付ける"""
    h = re.search(r'>(図の流れ|番号の説明)(?:：左の図の番号[^<]*)?</text>', svg)
    if not h: return svg
    a, b = svg[:h.start()], svg[h.end():]
    if 'class="stepc"' not in b:
        n = 0
        def one(m): return '<g class="stepc" data-n="%s">%s</g>' % (m[2], m[1] + m[3])
        b = re.sub(r'(<(?:rect|circle)\b[^>]*/><text\b[^>]*data-num="1"[^>]*>(\d+)</text>)((?:<text\b(?![^>]*data-num)[^>]*>.*?</text>)+)', one, b, flags=re.S)
    ns = [int(x) for x in re.findall(r'class="stepc" data-n="(\d+)"', b)]
    if not ns: return svg
    if not re.search(r'data-n="\d', a): a = re.sub(r'(?:<(?:rect|circle)\b[^>]*/>)<text\b[^>]*data-num="1"[^>]*>(\d+)</text>', lambda m: '<g data-n="%s">%s</g>' % (m[1], m[0]), a)
    v = a + '>%s：左の図の番号 %s の説明</text>' % (h[1].replace('番号の説明', '図の説明'), '1' if len(ns) == 1 else '%d〜%d' % (min(ns), max(ns))) + b
    return re.sub(r'<svg class="(?![^"]*arched)', '<svg class="arched ', v, count=1) if re.search(r'<path data-n=', v) else v


def nums(sec, cases, task):
    """arch.py でない全体の図の番号に、ケースの題とリンクを付ける。cases: {(タスク, 番号): (id, 題, よくある間違い)}"""
    def one(m):
        t = re.sub(r'<[^>]+>', '', m[3]).strip(); f = re.fullmatch(r'(?:(\d\.\d) )?([①-⑳]+)|(\d{1,2})', t)
        if not f: return m[0]
        tk = f[1] or task; ns = [MARU.index(c) + 1 for c in f[2]] if f[2] else [int(f[3])]; c = [(n, cases[(tk, n)]) for n in ns if (tk, n) in cases]
        if len(c) != len(ns): return m[0]
        return '<a class="casenum" href="#c%s" data-c="%s" data-tip="%s">%s</a>' % (c[0][1][0].replace('.', '-'), ' '.join(str(n) if tk == task else '%s-%d' % (tk, n) for n, _ in c), E('ケース%s：%s' % ('・'.join(str(n) for n, _ in c), '　'.join(x[1] for _, x in c))), (m[1] or '') + m[2] + t + '</text>')
    return re.sub(r'(<(?:circle|rect)\b[^>]*/>)?(<text\b[^>]*>)((?:<tspan[^>]*>)?[^<]*(?:</tspan>)?)</text>', one, sec)


def legend(a, cases, task):
    """図の横に「ケース7 題」の一覧を置く。いまの構成の図では、よくある間違いの題を並べる"""
    a = re.sub(r'\s*<ol class="numlist[^"]*">.*?</ol>', '', a, flags=re.S); sv = re.search(BIG, a, re.S)
    if not sv: return a
    v = sv[0]; now = 'data-view="now"' in v[:v.find('>')]; w, h = map(float, (re.search(r'data-view="[^>]*? width="([\d.]+)" height="([\d.]+)"', v[:v.find('>')]) or re.search(r'viewBox="0 [\d.]+ (1[1-9]\d\d) ([\d.]+)"', v)).groups())   # 拡大した図は、置く大きさ（width・height）で決める
    ks = sorted({k for x in re.findall(r'class="casenum"[^>]*data-c="([^"]+)"', v) for k in x.split()}, key=lambda k: (k.rpartition('-')[0], int(k.rpartition('-')[2])))
    if len(ks) < 3 or 'この構成で直' in v or ('data-view=' in v[:v.find('>')] and w > 1300): return a   # 図の中に説明があるか、横いっぱいの図（番号と状態は、図の札に書いてある）
    li = ''; long = lambda x: sum(1 if ord(c) > 0x2E7F else .58 for c in x); ts = [cases[(k.rpartition('-')[0] or task, int(k.rpartition('-')[2]))][2 if now else 1] for k in ks]
    high = lambda fs, lh, gap, lab: 34 + sum(-(-long(t) * fs * 1.05 // (414 - lab)) * lh + gap for t in ts); many = len(ks) > 12 or high(20, 25, 9, 96 if '-' in ks[0] else 84) > 745
    if many and high(18, 21.6, 4, 96 if '-' in ks[0] else 36) > 745: return a       # 一覧が図より高くなるときは置かない（番号の札に、題の説明が付いている）
    word = not many or '-' in ks[0] or high(18, 21.6, 4, 82) <= 745                 # 図の札と同じ「ケース7」と書く。高さが足りないときだけ、番号だけにする
    for k in ks:
        t, _, n = k.rpartition('-'); c = cases[(t or task, int(n))]; lab = '%sケース%s' % (t + ' ' if t else '', n) if word else n
        li += '<li><a href="#c%s" data-c="%s"><b>%s</b><span>%s</span></a></li>' % (c[0].replace('.', '-'), k, lab, E(c[2 if now else 1]))
    a = re.sub(r'\s*<p class="caption">(?:赤い枠は|色の枠は|試験ガイドの).*?</p>', '', a, flags=re.S); cl = 'numlist %s%s' % ('now' if now else 'goal', ' many' + ' word' * word if many else ''); rows = -(-len(ks) // 3)
    if w == 1240 or min(752, 1206 * h / w) >= min(700 - 46 * rows, 1664 * h / w):   # 図が大きく見えるほうに置く（右か、下）
        if '<div class="ep' not in a: a = re.sub(BIG, lambda m: '<div class="ep">%s</div>' % m[0], a, count=1, flags=re.S)
        return re.sub(r'<div class="ep(?: withnum)?">(<svg.*?</svg>)\s*</div>', lambda m: '<div class="ep withnum">%s<ol class="%s">%s</ol></div>' % (m[1], cl, li), a, count=1, flags=re.S)
    return re.sub(r'(\s*<div class="explain">)', lambda m: '\n    <ol class="%s">%s</ol>%s' % (cl, li, m[1]), a, count=1)


def words(T):
    ks = sorted((k for k in T if len(k) > 1), key=len, reverse=True)
    return re.compile('|'.join((r'(?<![A-Za-z0-9])%s(?![A-Za-z0-9])' if re.match(r'[A-Za-z0-9]', k) and re.search(r'[A-Za-z0-9]$', k) else r'(?<![ァ-ヶー一-龥])%s(?![ァ-ヶー一-龥])') % re.escape(E(k).replace('&#x27;', "'")) for k in ks)) if ks else None


def run(s, cs):
    """cs: detail.deck の cases"""
    T = terms(s); rx = words(T); cases = {}
    for c in cs: t, _, n = c['id'].rpartition('-'); cases[(t, int(n))] = (c['id'], re.sub(r'^ケース\s*\d+\s*[：:]\s*', '', c['title']), re.sub(r'。$', '', c['wrong'].split('。')[0]))
    tasks = sorted({k[0] for k in cases}); case_pages = {c['slide'] for c in cs}; used = set(); P = re.split(r'(?=<section\b)', s)
    for i in range(1, len(P)):
        a, z, r = P[i].partition('</section>'); head = a[:a.find('>')]
        def fig(m):
            v = m[0]
            if 'aria-hidden="true"' in v[:v.find('>')]: return v
            v = icons(parts(v, used, T, rx), used); v = steps(v)
            return labels(v, T, rx) if rx else v
        a = re.sub(FULL, fig, a, flags=re.S); a = boxes(a, T, rx) if rx else a; q = re.search(r'data-part="(\d\.\d)', head); task = q[1] if q else tasks[0] if len(tasks) == 1 else ''
        if i not in case_pages and not re.search(r'data-case="[^"]*ケース', head) and 'layout-section' not in head and 'class="plan' not in a and re.search(BIG, a, re.S):
            sv = re.search(BIG, a, re.S)
            if 'data-view=' not in sv[0][:sv[0].find('>')] and (i == 3 or '完成図' in head or '図' in head and 'episode big' in head):   # 前からある図の番号
                v = re.sub(r'<a class="casenum"[^>]*>(.*?)</a>', lambda m: re.sub(r'<tspan class="tip"[^>]*>([^<]*)</tspan>', r'\1', m[1]), sv[0], flags=re.S); n = nums(v, cases, task)
                a = a[:sv.start()] + (n if len(re.findall('class="casenum"', n)) >= 4 else v) + a[sv.end():]
            a = legend(a, cases, task)
        P[i] = a + z + r
    s = ''.join(P); used |= set(re.findall(r'data-svc="([^"]+)"', s)); d = {k: SVC[k] for k in sorted(used) if k in SVC}
    s = re.sub(r'(<script[^>]*id="svcdata"[^>]*>).*?(</script>)', lambda m: m[1] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + m[2], s, count=1, flags=re.S)
    s = re.sub(r'/\*hover\*/.*?/\*hover-end\*/\n?', '', s, flags=re.S); s = s.replace('</style>', CSS + '\n</style>', 1)
    j = s.find("getElementById('svcdata')"); assert j > 0, '表示のしくみが見つからない'; a = s.rfind('<script>', 0, j) + 8; z = s.find('</script>', j)
    return s[:a] + '\n' + JS + s[z:]


if __name__ == '__main__':
    import detail
    for p in sys.argv[1:]:
        s = open(p, encoding='utf-8').read(); t = run(s, detail.deck(p)['cases']); open(p, 'w', encoding='utf-8').write(t)
        print(os.path.basename(p), 'アイコン', len(re.findall(r'<g class="svc"', t)), '用語', len(re.findall('<tspan class="tip"', t)), '番号', len(re.findall('class="casenum"', t)), '一覧', len(re.findall(r'<ol class="numlist (?:goal|now)', t)), '番号の連動', len(re.findall('class="stepc"', t)))
