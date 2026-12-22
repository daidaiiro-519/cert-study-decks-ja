#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""src/<デッキのid>.txt から、「詳しく」の補足（<id>.json）を作り、ページの題を直す。
    python3 tools/detail/build.py clf-1 …
書き方（1 行に 1 項目。同じ記号を 2 回書けば 2 項目）:
    # 1.1-1 CloudFormation で検証環境を数分で作成する     ← ケースの番号と新しい題（題を変えないときは番号だけ）
    m しくみと設定／d ほかの選択肢との違い／e 試験での問われ方／w 注意／c コードの補足／x コードの注意／t 表の補足
    @ 14 伸縮性は**需要に合わせて増減する**性質          ← 14 枚目の題
    ~ 直す前 => 直した後                                  ← 本文の語の直し（デッキの全部）"""
import glob, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
KEY = dict(m='m', d='d', e='e', w='w', c='c', x='cw', t='t')
SEC = re.compile(r'(<section\b[^>]*>)(.*?)(</section>)', re.S)
def width(t): return sum(1 if ord(c) > 0x2E7F else .56 for c in t)
def head(b, inner, plain):
    k = 1640 / max(1, width(plain)) / 64 * .97; st = '' if k >= 1 else ' style="font-size:%dpx"' % max(44, 64 * k)
    return re.sub(r'<h2\b[^>]*>.*?</h2>', lambda m: '<h2%s>%s</h2>' % (st, inner), b, count=1, flags=re.S)
def build(i):
    data, titles, pages, subs, cur = {}, {}, {}, [], None
    for l in open('%s/src/%s.txt' % (HERE, i), encoding='utf-8'):
        l = l.rstrip('\n'); k, _, v = l.partition(' ')
        if not l.strip(): continue
        if k == '#': cur, _, t = v.partition(' '); data[cur] = {}; titles[cur] = t.strip()
        elif k == '@': n, _, t = v.partition(' '); pages[int(n)] = t
        elif k == '~': subs.append(v.split(' => '))
        elif k in KEY: data[cur].setdefault(KEY[k], []).append(v)
        else: raise SystemExit('%s: 読めない行 %s' % (i, l))
    json.dump(data, open('%s/%s.json' % (HERE, i), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.path.insert(0, HERE); import detail
    p = glob.glob('%s/decks/*/%s.html' % (ROOT, i))[0]; s = open(p, encoding='utf-8').read()
    for a, b in subs:
        if a not in s and b not in s: print(i, '語が見つからない', a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); d = detail.deck(p); ids = {c['id']: c for c in d['cases']}; at = {c['slide']: c for c in d['cases']}
    for x in data:
        if x not in ids: print(i, 'ケースが無い', x)
    for x in ids:
        if x not in data: print(i, '補足が無い', x)
    n = [0]
    def one(m):
        n[0] += 1; c = at.get(n[0]); b = m[2]
        if c and titles.get(c['id']): t = titles[c['id']]; b = head(b, 'ケース%s：<span class="accent">%s</span>' % (c['id'].split('-')[-1], html.escape(t, quote=False)), 'ケース00：' + t)
        elif n[0] in pages: t = html.escape(pages[n[0]], quote=False); b = head(b, re.sub(r'\*\*(.+?)\*\*', r'<span class="accent">\1</span>', t), t.replace('**', ''))
        return m[1] + b + m[3]
    open(p, 'w', encoding='utf-8').write(SEC.sub(one, s))
    print(i, 'ケース', len(data), '題', sum(1 for t in titles.values() if t), 'ページ', len(pages))
if __name__ == '__main__':
    for i in sys.argv[1:]: build(i)
