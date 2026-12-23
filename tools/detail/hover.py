# -*- coding: utf-8 -*-
"""図のホバーの説明と、番号の対応表を入れる。何度実行しても結果は同じ。
- 図のアイコンに、サービス名と説明（svc.json）を付ける
- 図の中の文字のうち、そのデッキの用語にあるものに、用語の説明を付ける
- 「直す箇所」「完成図」のページの番号に、ケースの題とリンクを付け、図の下に番号とケースの対応表を置く"""
import json, os, re, html, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SVC = json.load(open(HERE + '/svc.json', encoding='utf-8'))
USE = re.compile(r'(<g class="svc"[^>]*>\s*(?:<title>[^<]*</title>)?\s*)?<use href="#(aws-[\w-]+)"([^>]*?)(?:/>|></use>)(\s*</g>)?', re.S)
MARU = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
E = lambda x: html.escape(x, quote=True)
CSS = '''/*hover*/
svg .svc{cursor:help}svg .casenum{cursor:pointer}svg .casenum tspan.tip{text-decoration:none!important}
ol.numlist{list-style:none;margin:14px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px 26px;max-width:1664px}
ol.numlist::before{content:"番号はケースの番号です（題を選ぶと、そのケースに移動します）";grid-column:1/-1;font-size:18px;line-height:1.3;color:var(--muted)}
ol.numlist li{margin:0;padding:0;font-size:21px;line-height:1.3;color:inherit}ol.numlist li::before{content:none!important}
ol.numlist a{display:flex;gap:10px;align-items:flex-start;color:var(--text)!important;text-decoration:none!important;border:0}ol.numlist a:hover{text-decoration:underline}
ol.numlist b{flex:none;min-width:28px;height:28px;border-radius:14px;background:var(--accent);color:#fff;font-size:18px;line-height:28px;text-align:center}
.slide.episode.big:has(ol.numlist) .ep{gap:0}
.slide .ep.withnum.withnum.withnum{display:flex;align-self:stretch;width:100%;max-width:1664px;margin:0;flex:1 1 0;min-height:0;flex-direction:row!important;gap:28px!important;align-items:center}
.slide .ep.withnum.withnum.withnum > svg{margin:0;flex:1 1 0!important;width:0!important;height:auto!important;align-self:stretch;max-height:752px}
.ep.withnum ol.numlist{flex:none;width:430px;margin:0;grid-template-columns:1fr;gap:8px}.ep.withnum ol.numlist li{font-size:20px;line-height:1.22}
.ep.withnum ol.numlist.many{gap:3px}.ep.withnum ol.numlist.many li{font-size:18px;line-height:1.2}.ep.withnum ol.numlist.many b{height:24px;line-height:24px;font-size:16px}
.plan{display:grid;grid-template-columns:1fr 1fr;gap:26px;flex:1 1 0;align-content:stretch;max-width:1664px;margin-top:8px}.plan.n3{grid-template-columns:repeat(3,1fr)}
.plan>div{background:var(--surface);border:1px solid var(--line);border-top:8px solid var(--accent);border-radius:16px;padding:24px 28px}
.plan h3{font-size:30px;line-height:1.35;margin:0 0 16px;color:var(--text)}.plan ol.numlist{display:flex;flex-direction:column;gap:12px;margin:0}.plan ol.numlist::before{content:none}.plan ol.numlist li{font-size:24px;line-height:1.3}
.plan ol.numlist b{min-width:32px;height:32px;line-height:32px;font-size:19px;border-radius:16px}
/*hover-end*/'''
JS = '''/*svc-hover*/{let T;const over=e=>e.target.closest&&e.target.closest('.svc'),fine=matchMedia('(hover:hover)');
document.addEventListener('mouseover',e=>{if(!fine.matches||document.body.classList.contains('export'))return;const g=over(e);if(g){clearTimeout(T);show(g);}else if(e.target.closest&&e.target.closest('.svpop'))clearTimeout(T);});
document.addEventListener('mouseout',e=>{if(fine.matches&&(over(e)||(e.target.closest&&e.target.closest('.svpop')))){clearTimeout(T);T=setTimeout(hide,250);}});}/*svc-hover-end*/
'''


def terms(s):
    """デッキの用語 → 説明（表示の文字がそのまま用語の頭にあるものだけ）"""
    t = {}
    for d, w in re.findall(r'<(?:t?span) class="tip"[^>]*data-tip="([^"]*)"[^>]*>([^<]+)</(?:t?span)>', s):
        w = html.unescape(w).strip()
        if len(w) > 1 and not d.startswith('番号の意味'): t.setdefault(w, d)
    return t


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
    return re.sub(r'(<text\b[^>]*>)(.*?)(</text>)', one, svg, flags=re.S)


def nums(sec, cases):
    """番号に、ケースの題とリンクを付ける。cases: {(タスク, 番号): (id, 題)}"""
    hit = set(); task = sorted({k[0] for k in cases})
    def one(m):
        t = re.sub(r'<[^>]+>', '', m[2]).strip(); f = re.fullmatch(r'(?:(\d\.\d) )?([①-⑳]+)|(\d{1,2})', t)
        if not f: return m[0]
        tk = f[1] or (task[0] if len(task) == 1 else None); ns = [MARU.index(c) + 1 for c in f[2]] if f[2] else [int(f[3])]
        c = [(n, cases[(tk, n)]) for n in ns if (tk, n) in cases]
        if len(c) != len(ns): return m[0]
        hit.update(n for n in ns)
        tip = '%s：%s' % ('番号の意味', '　'.join('ケース%d「%s」' % (n, x[1]) for n, x in c))
        return '<a class="casenum" href="#c%s">%s<tspan class="tip" data-tip="%s">%s</tspan>%s</a>' % (c[0][1][0].replace('.', '-'), m[1], E(tip), t, m[3])
    sec = re.sub(r'<a class="casenum"[^>]*>(<text.*?</text>)</a>', r'\1', sec, flags=re.S)
    return re.sub(r'(<text\b[^>]*>)((?:<tspan[^>]*>)?[^<]*(?:</tspan>)?)(</text>)', one, sec), hit


def legend(sec, cases, hit, task):
    sec = re.sub(r'\s*<ol class="numlist[^"]*">.*?</ol>', '', sec, flags=re.S)
    if not hit: return sec
    li = ''.join('<li><a href="#c%s"><b>%d</b><span>%s</span></a></li>' % (cases[(task, n)][0].replace('.', '-'), n, E(cases[(task, n)][1])) for n in sorted(hit))
    sec = re.sub(r'\s*<p class="caption">(?:赤い枠は|色の枠は|試験ガイドの).*?</p>', '', sec, flags=re.S)
    w, h = map(float, re.search(r'viewBox="0 [\d.]+ (1[1-9]\d\d) ([\d.]+)"', sec).groups()); rows = -(-len(hit) // 3)
    if w == 1240 or min(752, 1206 * h / w) >= min(700 - 46 * rows, 1664 * h / w):   # 図が大きく見えるほうに置く（右か、下）
        if '<div class="ep' not in sec: sec = re.sub(r'<svg\b(?=[^>]*viewBox="0 [\d.]+ 1[1-9]\d\d).*?</svg>', lambda m: '<div class="ep">%s</div>' % m[0], sec, count=1, flags=re.S)
        return re.sub(r'<div class="ep(?: withnum)?">(<svg.*?</svg>)\s*(?:<ol.*?</ol>)?\s*</div>', lambda m: '<div class="ep withnum">%s<ol class="numlist%s">%s</ol></div>' % (m[1], ' many' if len(hit) > 12 else '', li), sec, count=1, flags=re.S)
    return re.sub(r'(\s*<div class="explain">)', lambda m: '\n    <ol class="numlist">%s</ol>%s' % (li, m[1]), sec, count=1)


def run(s, cs):
    """cs: detail.deck の cases"""
    T = terms(s); ks = sorted((k for k in T if len(k) > 1), key=len, reverse=True)
    rx = re.compile('|'.join((r'(?<![A-Za-z0-9])%s(?![A-Za-z0-9])' if re.match(r'[A-Za-z0-9]', k) and re.search(r'[A-Za-z0-9]$', k) else r'(?<![ァ-ヶー一-龥])%s(?![ァ-ヶー一-龥])') % re.escape(E(k).replace('&#x27;', "'")) for k in ks)) if ks else None
    cases = {}
    for c in cs: t, _, n = c['id'].rpartition('-'); cases[(t, int(n))] = (c['id'], re.sub(r'^ケース\s*\d+\s*[：:]\s*', '', c['title']))
    tasks = {k[0] for k in cases}; first = min(c['slide'] for c in cs); used = set(json.loads(re.search(r'id="svcdata"[^>]*>(.*?)</script>', s, re.S)[1])); P = re.split(r'(?=<section\b)', s)
    for i in range(1, len(P)):
        a, z, r = P[i].partition('</section>')
        def fig(m):
            v = m[0]
            if 'aria-hidden="true"' in m[0][:m[0].find('>')] : return v
            v = icons(v, used); return labels(v, T, rx) if rx else v
        a = re.sub(r'<svg\b(?=[^>]*viewBox="0 [\d.]+ 1[1-9]\d\d).*?</svg>', fig, a, flags=re.S)
        if i < first and ('class="ep' in a or i == 3) and 'layout-section' not in a[:200]:
            sv = re.search(r'<svg\b(?=[^>]*viewBox="0 [\d.]+ 1[1-9]\d\d).*?</svg>', a, re.S)
            if sv and 'class="plan' not in a:
                v, hit = nums(sv[0], cases)
                own = 'この構成で直' in v   # 図の中に、番号の説明がもうある
                if len(hit) >= 4: a = a[:sv.start()] + v + a[sv.end():]; a = legend(a, cases, () if own else hit, *tasks) if len(tasks) == 1 else a
        P[i] = a + z + r
    s = ''.join(P); d = {k: SVC[k] for k in sorted(used) if k in SVC}
    s = re.sub(r'(<script[^>]*id="svcdata"[^>]*>).*?(</script>)', lambda m: m[1] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + m[2], s, count=1, flags=re.S)
    s = re.sub(r'/\*hover\*/.*?/\*hover-end\*/\n?', '', s, flags=re.S); s = s.replace('</style>', CSS + '\n</style>', 1)
    s = re.sub(r'/\*svc-hover\*/.*?/\*svc-hover-end\*/\n', '', s, flags=re.S)
    k = "addEventListener('resize',hide);addEventListener('hashchange',hide);})();"; j = s.find(k, s.find("getElementById('svcdata')")); assert j > 0, '表示のしくみが見つからない'
    return s[:j] + JS + s[j:]


if __name__ == '__main__':
    import detail
    for p in sys.argv[1:]:
        s = open(p, encoding='utf-8').read(); t = run(s, detail.deck(p)['cases']); open(p, 'w', encoding='utf-8').write(t)
        print(os.path.basename(p), 'アイコン', len(re.findall(r'<g class="svc"', t)), '用語', len(re.findall('<tspan class="tip"', t)), '番号', len(re.findall('class="casenum"', t)), '対応表', t.count('<ol class="numlist">'))
