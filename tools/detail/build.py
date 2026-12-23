#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""src/<デッキのid>.txt から、「詳しく」の補足（<id>.json）を作り、ページの題を直す。
    python3 tools/detail/build.py clf-1 …
書き方（1 行に 1 項目。同じ記号を 2 回書けば 2 項目）:
    # 1.1-1 CloudFormation で検証環境を数分で作成する     ← ケースの番号と新しい題（題を変えないときは番号だけ）
    m しくみと設定／d ほかの選択肢との違い／e 試験での問われ方／w 注意／c コードの補足／x コードの注意／t 表の補足
    @ 14 伸縮性は**需要に合わせて増減する**性質          ← 14 枚目の題
    | u=users:お客様 | s=s3:…   ← 比較の図を描き直すとき。1 行ごとに | を付け、make/arch.py の書き方で書く
    ! よくある間違いの題／? 求められていること／b 問題点       ← 図を描き直すときの文（書かなければ今の文）
    g 5 みなと商店の注文処理                              ← 5 枚目の完成図を描き直す。次の行から | で図を書く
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
    return s[:j] + re.sub(r'<h2\b[^>]*>.*?</h2>', '<h2 style="font-size:%dpx">%s<br><span class="accent">%s</span></h2>' % (min(64, 860 / max(width(a), width(b))), html.escape(a, quote=False), html.escape(b, quote=False)), s[j:], count=1, flags=re.S)
CSS = '''
.slide.episode.cmpnew .ep{display:flex;flex-direction:column;gap:22px;flex:1 1 0;min-height:0}
.slide.episode.cmpnew .ep svg.cmp2{flex:0 0 auto;width:1664px;height:474px}
.slide.episode.cmpnew .eptext{grid-template-columns:1fr 1fr;gap:24px}
.slide.episode.cmpnew .eptext p{font-size:27px;line-height:1.45;padding:16px 26px}
.slide.episode.cmpnew .eptext b{font-size:24px}
'''
def expand(f):
    """枠の * に、文字だけの札（tag）も入れる"""
    t = re.sub(r'(>[\w,]+(?: (?:bad|dash|x|both))*) (\d+) (?=[^;\s])', r'\1 =\2 ', '\n'.join(f)); ids = re.findall(r'(?:^|\|)\s*(\w+)[-+]?=tag:', t, re.M)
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
def redraw(b, c, f, right, accent, i, used):
    sys.path.insert(0, ROOT + '/tools/make'); import arch
    m = re.search(r'(<div class="ep">)(.*?)(</div>\s*<div class="(?:explain|notes|tip|detail))', b, re.S)
    if not m: print(i, c['id'], '図の場所が分からない'); return b
    old = m[2]; bad = f.get('b')
    if not bad:
        q = re.search(r'問題点</text>(.*?)</g>', old, re.S) or re.search(r'問題点</b>(.*?)</p>', old, re.S)
        bad = html.unescape(re.sub(r'<[^>]+>', '', q[1])) if q else ''
    try: v = drawn(expand(f['fig']), lambda x: arch.compare(x, f.get('?', ''), f.get('!', c['wrong'].split('。')[0]), right, accent), i + ' ' + c['id'])
    except (arch.ArchError, Exception) as e: print(i, c['id'], '図：', e); return b
    if not f.get('?'): v = v.replace('height="540" viewBox="0 0 1664 540"', 'height="474" viewBox="0 68 1664 474"', 1); v = re.sub(r'(<g font-family="[^"]*">).*?(<rect x="0(?:\.0)?" y="70)', r'\1\2', v, count=1, flags=re.S)
    used.update(arch.icons_of(v)); t = lambda x: html.escape(x, quote=False)
    return b[:m.start()] + '<div class="ep">' + v + '<div class="eptext"><p class="bad"><b>⚠ 問題点</b>%s</p><p class="key"%s><b>見分け方（問題文のキーワード）</b>%s</p></div>' % (t(bad), ' style="font-size:%dpx"' % (23 if width(c['key']) > 100 else 25) if width(c['key']) > 78 else '', t(c['key'])) + m[3] + b[m.end():]
def goal(b, f, accent, i, n, used):
    sys.path.insert(0, ROOT + '/tools/make'); import arch
    for size in ((1240, 770), 'goal'):   # 右に番号の対応表を置く幅で描く。入らないときだけ、横いっぱいに描く
        try: v = drawn(expand(f['fig']), lambda x: arch.fig(x, f['t'].replace('**', ''), size, accent), '%s %d' % (i, n)); break
        except Exception as e: err = e
    else: print(i, n, '完成図：', err); return b
    if size == 'goal': print(i, n, '完成図は横いっぱいで描いた')
    used.update(arch.icons_of(v)); return re.sub(r'<div class="ep(?: withnum)?">.*?(</div>\s*(?:<ol class="numlist[^"]*">.*?</ol>\s*)?<div class="(?:explain|notes|tip|detail))', lambda m: '<div class="ep">' + v + m[1], b, count=1, flags=re.S)
def groups(b, plan, cases, titles):
    """3 ページ目：試験で問われることのまとまりごとに、ケースの番号と題を並べる"""
    c = {int(x['id'].split('-')[-1]): x['id'] for x in cases}; got = sorted(n for _, r in plan for n in r)
    if got != sorted(c): raise SystemExit('ケースのまとまりに、足りないか余った番号がある：%s' % got)
    v = ''.join('<section-card><h3>%s</h3><ol class="numlist">%s</ol></section-card>' % (html.escape(h), ''.join('<li><a href="#c%s"><b>%d</b><span>%s</span></a></li>' % (c[n].replace('.', '-'), n, html.escape(titles[c[n]], quote=False)) for n in r)) for h, r in plan).replace('section-card', 'div')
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
def common(s):
    """全部のデッキに同じ直しをする。くり返しても結果は同じ"""
    s = re.sub(r'ケースの順に(<span class="accent">)?みなと商店が育つ(</span>)?', lambda m: '%sみなと商店の成長%sとケースの対応' % (m[1] or '', m[2] or ''), s)
    def one(m):
        if not BAR.search(m[0]): return m[0]
        h = float(re.search(r'viewBox="0 0 1664 ([\d.]+)"', m[0])[1]) - 56
        return re.sub(r'(<svg class="carded[^"]*" width="1664" height=")[\d.]+(" viewBox="0 0 1664 )[\d.]+', lambda k: '%s%g%s%g' % (k[1], h, k[2], h), BAR.sub('', m[0]), count=1)
    s = re.sub(r'<span class="tip" tabindex="0" data-tip="(?:Amazon|AWS)：[^"]*">(Amazon|AWS)</span>(?=[  ]?(?:<span class="tip"|[A-Z]))', r'\1', s)   # サービス名の頭の Amazon・AWS に、別の説明を付けない
    s = s.replace('このデッキで足すコンポーネント', 'このデッキで足すサービス')
    return boiler(SEC.sub(one, s))
def build(i):
    data, titles, pages, subs, cur, figs, plan = {}, {}, {}, [], None, {}, []
    for l in open('%s/src/%s.txt' % (HERE, i), encoding='utf-8'):
        l = l.rstrip('\n'); k, _, v = l.partition(' ')
        if not l.strip(): continue
        if k == '#': cur, _, t = v.partition(' '); data[cur] = {}; titles[cur] = t.strip()
        elif k == '@': n, _, t = v.partition(' '); pages[0 if n == 'C' else int(n)] = t   # @ C は、表紙（1行目／2行目）
        elif k == 'p': h, _, r = v.rpartition(':'); plan.append((h, [n for x in r.split(',') for a, _, b in [x.partition('-')] for n in range(int(a), int(b or a) + 1)]))   # 3 ページ目：ケースのまとまり
        elif k == 'g': n, _, t = v.partition(' '); cur = 'g' + n; figs[cur] = {'t': t}
        elif k == '|': figs.setdefault(cur, {}).setdefault('fig', []).append(v)
        elif k in '!?b' and len(k) == 1: figs.setdefault(cur, {})[k] = v
        elif k == '~': subs.append(v.split(' => '))
        elif k in KEY: data[cur].setdefault(KEY[k], []).append(v)
        else: raise SystemExit('%s: 読めない行 %s' % (i, l))
    json.dump(data, open('%s/%s.json' % (HERE, i), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.path.insert(0, HERE); import detail
    p = glob.glob('%s/decks/*/%s.html' % (ROOT, i))[0]; s = open(p, encoding='utf-8').read()
    for a, b in subs:
        if a not in s and b not in s: print(i, '語が見つからない', a)
        s = s.replace(a, b)
    s = common(s); open(p, 'w', encoding='utf-8').write(s); d = detail.deck(p); ids = {c['id']: c for c in d['cases']}; at = {c['slide']: c for c in d['cases']}
    for x in data:
        if x not in ids: print(i, 'ケースが無い', x)
    for x in ids:
        if x not in data: print(i, '補足が無い', x)
    accent = re.search(r'--accent:\s*(#[0-9A-Fa-f]{6})', s)[1]; used = set()
    n = [0]
    def one(m):
        n[0] += 1; c = at.get(n[0]); b = m[2]
        if c and titles.get(c['id']): t = titles[c['id']]; b = head(b, 'ケース%s：<span class="accent">%s</span>' % (c['id'].split('-')[-1], html.escape(t, quote=False)), 'ケース00：' + t)
        if c and figs.get(c['id'], {}).get('fig'): b = redraw(b, c, figs[c['id']], titles[c['id']] or c['title'], accent, i, used)
        if figs.get('g%d' % n[0]): b = goal(b, figs['g%d' % n[0]], accent, i, n[0], used)
        if n[0] == 3 and plan: b = groups(b, plan, d['cases'], titles)
        if n[0] in pages and not c: t = html.escape(pages[n[0]], quote=False); b = head(b, re.sub(r'\*\*(.+?)\*\*', r'<span class="accent">\1</span>', t), t.replace('**', ''))
        a = m[1]
        if 'class="carded cmp2"' in b and 'eptext' in b and 'episode' in a and 'cmpslide' not in a and 'cmpnew' not in a: a = a.replace('slide episode', 'slide episode cmpnew', 1)
        return a + b + m[3]
    if 0 in pages: s = cover(s, pages[0])
    s = SEC.sub(one, s); ic = json.load(open(ROOT + '/tools/make/parts/icons.json', encoding='utf-8')) if used else {}
    add = [k for k in sorted(used) if 'id="%s"' % k not in s]
    if add: s = s.replace('<symbol ', ''.join(ic[k] for k in add) + '<symbol ', 1)
    s = re.sub(r'\n\.slide\.episode\.cmpnew [^\n]*', '', s)
    if used: s = s.replace('</style>', CSS + '</style>', 1)
    import hover; open(p, 'w', encoding='utf-8').write(s); s = hover.run(s, detail.deck(p)['cases']); open(p, 'w', encoding='utf-8').write(s)
    print(i, 'ケース', len(data), '題', sum(1 for t in titles.values() if t), 'ページ', len(pages))
if __name__ == '__main__':
    if sys.argv[1] == '--common':
        for p in sys.argv[2:]: s = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8').write(common(s))
    else:
        for i in sys.argv[1:]: build(i)
