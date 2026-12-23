#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「詳しく」の中身を、見出しと箇条書きにして、デッキの HTML に入れる。何度流しても同じ結果になる。
使い方： python3 tools/detail/detail.py decks/dea/dea-4b.html ...      （HTML を書き換える。先に build_index・patch_nav）
        python3 tools/detail/detail.py --list decks/dea/dea-4b.html  （ケースごとの、書く材料を並べる）

ケースごとの補足は tools/detail/<デッキのid>.json に書く。スライドに無いことを、1 項目 1〜2 文（80 字まで）で書く。
{"4.2-3": {"m": 図のしくみと設定, "d": ほかの選択肢との違い, "e": 試験での問われ方, "w": 図の注意, "c": コードの補足, "cw": コードの注意, "t": 表の補足（違い）}}  値は文の一覧
場面・コードと表の説明・確認問題の理由は、デッキの解説の文から自動で組む。1 枚だけ書き直すときは "p24": {"見出し": ["項目"]}（24 はスライドの番号）。"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../index')
from build_index import SECT, attr, h2, kind, deck, text
M, D, E, W, S = 'しくみと設定', 'ほかの選択肢との違い', '試験での問われ方', '注意', '場面'


def sents(t):
    """文に分ける。かっこの中の「。」では分けない"""
    out, b, dep = [], '', 0
    for c in t:
        b += c; dep += (c in '（「『(') - (c in '）」』)')
        if c == '。' and dep <= 0: out.append(b.strip()); b = ''; dep = 0
    if b.strip(): out.append(b.strip())
    return [x for x in out if len(x) > 3]


def points(n):
    """「【見出し】説明 【見出し】説明 ふつうの文…」を、要点の一覧と、残りの文に分ける"""
    q = re.split(r'【([^】]+)】', n)
    if len(q) < 3: return [], n
    last = re.match(r'(.*?[^\x00-\x7f]) (?=[^\x00-\x7f]|[A-Z0-9][^ ]*[ぁ-ん])(.*)$', q[-1].strip(), re.S); rest = q[0]
    if last and '。' in last[2]: q[-1] = last[1]; rest = (rest + last[2]).strip()
    return ['%s：%s' % (a, b.strip()) for a, b in zip(q[1::2], q[2::2])], rest


def note(b):
    m = re.search(r'<aside class="notes">(.*?)</aside>', b, re.S)
    return text(m[1]) if m else ''


OPT = re.compile(r'([A-F](?:[・、と][A-F])*)\s*(?:は|の(?!よう|方|場合)|だと|では|も)[、]?')   # 「A のように」は、選択肢の理由の始まりではない
def quiz(b, key):
    ans = text((re.search(r'<p class="callout answer[^>]*>(.*?)</p>', b, re.S) or ['', ''])[1])
    ok, ng = [], []
    opts = {text(m[2])[0]: (text(re.sub(r'<span class="mark.*', '', m[2], flags=re.S))[1:].strip(), 'correct' in m[1])
            for m in re.finditer(r'<div class="opt(| correct)">(.*?)</div>', b, re.S)}
    right = [k for k, v in opts.items() if v[1]]
    head_, *rest = re.split(r'\s*[✕×]\s*(?=[A-F](?:[・、と][A-F])*\s*(?:：|は|の))', ans)                # 「✕ B：理由」の形
    for x in rest: m = re.match(r'([A-F](?:[・、と][A-F])*)\s*(?:：|は|の)[、]?', x); ng.append((m[1], x[m.end():].strip()))
    for s in sents(head_):
        m = OPT.match(s)
        if m and set(re.findall('[A-F]', m[1])) <= set(right): ok.append(s)
        elif m: ng.append((m[1], s[m.end():].strip()))   # 「C の Scan は…」は「C（…）：Scan は…」にする
        elif rest or not ng: ok.append(s)
        elif not ok: ok.append(s)
        else: ng[-1] = (ng[-1][0], ng[-1][1] + s)
    extra, have = [], set(''.join(k for k, _ in ng))
    for s in sents(note(b)):                                                       # 解説の文に「Bは、…」とあれば、選択肢の理由にする（正解の文の横に同じ選択肢の理由があれば、足さない）
        if re.match(r'クリックで正解|正解は|[A-F](?:[・、と][A-F])* ?が(?:正しい|正解)', s) or s in ans or re.match(r'ケース\s?\d+ ?の確認', s): continue
        m = OPT.match(s); ks = re.findall('[A-F]', m[1]) if m else []
        if not m: extra.append(s)
        elif not set(ks) <= have and not set(ks) & set(right): ng.append((m[1], s[m.end():].strip())); have |= set(ks)
    lines = []
    for k, s in sorted(ng, key=lambda x: x[0]):
        ks = re.findall('[A-F]', k); q = opts.get(ks[0], ('', 0))[0]
        lines.append('%s：%s' % ('%s（%s）' % (ks[0], q if len(q) <= 26 else q[:25] + '…') if len(ks) == 1 else '・'.join(ks), s))
    ok = [x for x in ok if not re.fullmatch(r'正解は ?[A-F](?:[・、と ]+[A-F])* ?(?:です)?。', x)]; ok = [re.sub(r'^正解は ?[A-F](?:[・、と ]+[A-F])* ?(?:です)?。 ?', '', x) for x in ok]
    if ok: ok[0] = re.sub(r'^[A-F](?:[・、と][A-F])* ?が(?:正しく|正解で)、', '', ok[0])
    return [('正解の理由', ['正解は %s です。' % '・'.join(right)] + ok), ('ほかの選択肢が違う理由', lines), ('覚えること', list(dict.fromkeys(([key] if key else []) + extra)))]


def page(i, a, b, d, by, data, sec_cases):
    """1 枚の [(見出し, [項目])]"""
    if 'p%d' % i in data: return list(data['p%d' % i].items())
    sec, cls, n = attr(a, 'data-section'), attr(a, 'class'), note(b); c = by.get(i); head = h2(b); k = kind(cls, sec, b)
    if c:
        x = data.get(c['id'], {})
        if k == '問題': return quiz(b, c['key'])
        n = re.sub(r'\s*見分け方：.*$', '', n); ss = sents(n)
        first = [p[0] for p in c['pages'][1:]][:1] == [i]
        if k == '比較':
            ss = [s for s in ss if not re.match(r'左がよくある間違い|左：|左は、?よくある間違い', s)]
            cut = next((j for j, s in enumerate(ss) if '正しい設計は' in s or s.startswith('そこで')), len(ss))
            up = [re.sub(r'^そこで、', '', z) if j == 0 else z for j, z in enumerate(ss[cut:])]
            return [(S, ss[:cut]), (M, up), (D, x.get('d', [])), (E, ([c['key']] if c['key'] else []) + x.get('e', []))]
        if k == '図':
            ss = [s for s in ss if s not in c['_story']]; seen = re.sub(r'\s', '', text(re.sub(r'<div class="tip.*', '', b, flags=re.S)))
            if first and x.get('m'): ss = [s for s in ss if re.sub(r'\s', '', s) not in seen]      # 図の横の手順と同じ文は、くり返さない
        if k == '図': return [(M, ss + (x.get('m', []) if first else [])), (W, x.get('w', []) if first else [])]
        same = [ii for ii, kk, _ in c['pages'] if kk == k]                                                # 同じケースにコードや表が 2 枚以上あるとき、補足は 1 枚目だけに書く
        if k in ('コード', '表') and same[:1] != [i] and same and ss: return [(M, ss), (E, x.get('e', []))]
        if k == 'コード': return [(M, ss + x.get('c', [])), (W, x.get('cw', []) or ([] if any(kk == '図' for _, kk, _ in c['pages']) else x.get('w', [])))]
        return [(M, ss), (D, x.get('t', [])), (E, [] if x.get('t') else x.get('e', []))]
    if 'layout-section' in cls:
        return [('この章で学ぶこと', ['ケース%d：%s' % (z['n'], z['title']) for z in sec_cases(i)]), ('読み方', sents(n))]
    if re.search('試験で(?:使う|の)|対応表|用語集|出典|配点|ケースの一覧|キーワード|振り返り', sec + head) or 'covitem' in b: return [('このページの使い方', sents(n))]
    P, n = points(n)
    return [('このページの使い方' if i == 1 else '読み方', sents(n)), ('要点', P)]


def clean(items):
    out = []
    for s in items:
        s = re.sub(r'\s+', ' ', s).strip()
        if s and s not in out: out.append(s)
    return out


def fmt(s):
    s = html.escape(s, quote=False)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


def patch(path):
    src = open(path, encoding='utf-8').read(); src = re.sub(r'\s*<div class="detail" hidden>.*?</div><!--/detail-->', '', src, flags=re.S); d = deck(path)
    jf = '%s/%s.json' % (HERE, d['id']); data = json.load(open(jf, encoding='utf-8')) if os.path.exists(jf) else {}
    secs = SECT.findall(src); by = {}
    for c in d['cases']:
        c['_story'] = note(secs[c['slide'] - 1][1])
        for p in c['pages']: by[p[0]] = c
        for q in c['quiz']: by[q[1]] = c
    tops = [j for j, (a, _) in enumerate(secs, 1) if 'layout-section' in attr(a, 'class')]
    def sec_cases(i):
        nx = next((t for t in tops if t > i), 10 ** 6); return [c for c in d['cases'] if i < c['slide'] < nx]
    n, thin = [0], []
    def one(m):
        n[0] += 1; hs = [(h, clean(v)) for h, v in page(n[0], m[1], m[2], d, by, data, sec_cases)]; hs = [(h, v) for h, v in hs if v]
        if not hs: thin.append(n[0]); return m[0]
        if n[0] in by and sum(len(v) for _, v in hs) < 2: thin.append(n[0])
        return '<section%s>%s  <div class="detail" hidden>%s</div><!--/detail-->\n</section>' % (m[1], m[2].rstrip() + '\n', ''.join('<h4>%s</h4><ul>%s</ul>' % (h, ''.join('<li>%s</li>' % fmt(s) for s in v)) for h, v in hs))
    src = SECT.sub(one, src); open(path, 'w', encoding='utf-8').write(src)
    miss = [c['id'] for c in d['cases'] if not all(data.get(c['id'], {}).get(k) for k in 'mde')]
    return n[0], thin, miss


def show(path):
    d = deck(path); secs = SECT.findall(open(path, encoding='utf-8').read()); print('#', d['id'], d['title'])
    for c in d['cases']:
        print('\n## %s %s' % (c['id'], c['title'])); print('✕', c['wrong'], '／見分け方', c['key'])
        for p in c['pages']: print('-', p[0], p[1], p[2], '｜', re.sub(r'\s*見分け方：.*$', '', note(secs[p[0] - 1][1]))[:230])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--list']:
        for p in a[1:]: show(p)
    else:
        for p in a:
            n, thin, miss = patch(p); print(os.path.basename(p), n, '枚', '見出しが足りない', thin, '補足のないケース', len(miss))
