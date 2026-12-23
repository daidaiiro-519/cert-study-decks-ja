#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用語の説明を、gloss.tsv の 1 つの文にそろえる。点線の語の説明（data-tip）と、用語集のページの両方を直す。
    python3 tools/detail/gloss.py decks/clf/clf-1.html …      （build.py からも呼ぶ）
gloss.tsv： 用語<タブ>説明。デッキで意味が違うときは「用語@dva-3b,soa<タブ>説明」。用語の数は変えない。
語の途中に付いた説明（サポートの「ポート」など）と、別の意味の説明（「分散」にプレイスメントグループなど）は外す。"""
import html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); X = r'(?:clf|aif|saa|dva|soa|dea|mla|sap|dop|aip|scs)(?:-\w+)?'
BASE, OVER = {}, {}
for l in open(HERE + '/gloss.tsv', encoding='utf-8'):
    k, _, v = l.rstrip('\n').partition('\t'); a, _, b = k.rpartition('@')
    if a and re.fullmatch('%s(?:,%s)*' % (X, X), b): OVER.update({(d, a): v for d in b.split(',')})
    elif v: BASE[k] = v
NAME = {'リソースに付ける、キーと値の組（例': 'タグ', 'ベーシック・デベロッパー': 'サポートプラン'}                              # 壊れた用語の名前 → 正しい名前
WRONG = {('プレイスメントグループ', '分散'), ('ブロック・ファイル・オブジェクト', 'ファイル'), ('ステップスケーリング・スケジュール・予測', '予測'), ('ステップスケーリング・スケジュール・予測', 'スケジュール')}  # (用語, 画面の語)：別の意味の説明
AFTER = {'固定': '観念', '強化': '技術', 'Event': ' Notifications'}                 # 画面の語の後ろがこの字なら、別の語の一部
TIP = re.compile(r'(.?)<(t?span) class="tip"([^>]*?)data-tip="([^"]*)"([^>]*)>([^<]*)</\2>(?=(.{0,14}))', re.S)
ONE = re.compile('(?:サポート|レポート|トランスポート|インポート|エクスポート|パスポート|スコア|クロール|コントロール|スクロール|パトロール|アルバイト|(?:キロ|メガ|ギガ|テラ|ペタ)バイト|データセット|リセット|オフセット|アセット|プリセット)$')   # 1 つの語。後ろの半分だけに、別の語の説明を付けない
def find(t, deck): return OVER.get((deck, t)) or OVER.get((deck.split('-')[0], t)) or BASE.get(t)
def run(s, deck):
    n = [0, 0]
    def one(m):
        p, tag, a, tip, b, w, q = m.groups(); q = re.sub(r'<[^>]*>', '', m.string[m.end():m.end() + 400]); t, c, d = html.unescape(tip).partition('：'); t = NAME.get(t, t); x = html.unescape(w)
        r = re.search(r'[ァ-ヴー]*$', re.sub(r'.*>', '', m.string[max(0, m.start() - 14):m.start()] + p, flags=re.S))[0]
        if r and ONE.search(r + x) or (t, x) in WRONG or x in AFTER and q.startswith(AFTER[x]): n[1] += 1; return p + w
        if x != t and find(x, deck) and len(x) > 1: t = x                                   # 画面の語そのものの説明があれば、それを使う（「Spark」に EMR の説明が付かないように）
        v = find(t, deck)
        if v and c: n[0] += v != d; d = v
        return '%s<%s class="tip"%sdata-tip="%s"%s>%s</%s>' % (p, tag, a, html.escape(t + c + d), b, w, tag)
    s = TIP.sub(one, s)
    def dl(m):
        t = html.unescape(m[1]); t = NAME.get(t, t); v = find(t, deck)
        if not v: return m[0]
        n[0] += html.escape(v, quote=False) != m[2]; return '<dt>%s</dt><dd>%s</dd>' % (html.escape(t, quote=False), html.escape(v, quote=False))
    return pages(re.sub(r'<dt>([^<]*)</dt><dd>([^<]*)</dd>', dl, s)), n
def pages(s):
    """用語集のページの数は変えずに、語を並べ直して、どの列も収まる大きさにする。題に、そのページの最初と最後の語を書く"""
    S = [m for m in re.finditer(r'<section\b.*?</section>', s, re.S) if 'class="glcols"' in m[0]]; E = [e for m in S for e in re.findall(r'<div><dt>[^<]*</dt><dd>[^<]*</dd></div>', m[0])]
    if not E: return s
    sys.path.insert(0, HERE + '/../make'); from arch import wrap; line = lambda t, fs: len(wrap(html.unescape(t), 690, fs)); T = [re.findall(r'<d[td]>([^<]*)<', e) for e in E]; N = 2 * len(S)
    for k in (1, .96, .92, .88, .85, .82, .79, .76, .73):
        H = [k * (37.7 * line(a, 26 * k) + 34.8 * line(b, 24 * k)) + 11 for a, b in T]
        def cut(L):
            c, h = [[]], 0
            for i, v in enumerate(H):
                if h + v > L and c[-1]: c.append([]); h = 0
                c[-1].append(i); h += v
            return c
        lo, hi = max(H), sum(H)
        while hi - lo > 2: mid = (lo + hi) / 2; lo, hi = (lo, mid) if len(cut(mid)) <= N else (mid, hi)
        if hi <= 662: break
    C = cut(hi)
    while len(C) < N and max(map(len, C)) > 1: j = max(range(len(C)), key=lambda j: (len(C[j]) > 1, sum(H[i] for i in C[j]))); c = C[j]; z = -(-len(c) // 2); C[j:j + 1] = [c[:z], c[z:]]
    C += [[] for _ in range(N - len(C))]; nm = lambda i: re.split('（|・', html.unescape(T[i][0]))[0] or html.unescape(T[i][0]); out, at = [], 0
    for j, m in enumerate(S):
        a, b = C[2 * j], C[2 * j + 1]; x = m[0]; e = a + b
        x = re.sub(r'<div class="glcols"[^>]*>.*?</dl></div>', lambda _: '<div class="glcols"%s><dl class="gl">%s</dl><dl class="gl">%s</dl></div>' % (' style="--gk:%g"' % k if k < 1 else '', ''.join(E[i] for i in a), ''.join(E[i] for i in b)), x, count=1, flags=re.S)
        if e:                                                                               # 題が 2 行になると表がはみ出すので、長い語は途中で切る
            em = lambda t: sum(.55 if ord(c) < 256 else 1 for c in t); p, q2 = nm(e[0]), nm(e[-1]); room = 20.5
            for _ in range(40):
                if em(p) + em(q2) <= room: break
                if em(p) >= em(q2): p = p.rstrip('…')[:-1].rstrip() + '…'
                else: q2 = q2.rstrip('…')[:-1].rstrip() + '…'
            x = re.sub(r'<h2\b[^>]*>\s*用語集（(\d+)/(\d+)）.*?</h2>', lambda q: '<h2>用語集（%s/%s）：<span class="accent">%s〜%s</span></h2>' % (q[1], q[2], html.escape(p, quote=False), html.escape(q2, quote=False)), x, count=1, flags=re.S)
        out += [s[at:m.start()], x]; at = m.end()
    return ''.join(out) + s[at:]
if __name__ == '__main__':
    for p in sys.argv[1:]:
        s = open(p, encoding='utf-8').read(); s, n = run(s, os.path.basename(p)[:-5]); open(p, 'w', encoding='utf-8').write(s); print(os.path.basename(p), '説明をそろえた', n[0], '外した', n[1])
