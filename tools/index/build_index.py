#!/usr/bin/env python3
"""デッキの HTML から索引（index/<試験>.json）を作る。
使い方： python3 tools/index/build_index.py [試験 ...]    例： build_index.py dea saa（省略すると全部）
形は docs/INDEX-SPEC.md。デッキは data-case・data-section・対応表（covitem）を持つこと。"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from services import S, TOPICS
from exams import EXAMS
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SECT = re.compile(r'<section([^>]*)>(.*?)</section>', re.S)
RX = {k: re.compile(v[2]) for k, v in S.items()}
TRX = [(t, re.compile(r)) for t, _, r in TOPICS]

def text(s):
    s = re.sub(r'<(?:aside|script|style)\b.*?</(?:aside|script|style)>', '', s, flags=re.S)
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()
def attr(a, k):
    m = re.search(r'\b%s="([^"]*)"' % k, a); return html.unescape(m.group(1)) if m else ''
def h2(b):
    m = re.search(r'<h[12][^>]*>(.*?)</h[12]>', b, re.S); return text(m.group(1)) if m else ''
def anchor(case):                       # '4.1 ケース3' → 'c4-1-3'
    m = re.match(r'([\d.]+) ケース(\d+)$', case); return 'c%s-%s' % (m[1].replace('.', '-'), m[2]) if m else None
def kind(cls, sec, b):
    if 'class="quiz"' in b: return '問題'
    if '構成と流れ' in sec or 'mech' in cls: return '図'
    if '<pre' in b: return 'コード'
    if 'cmp' in cls or 'episode' in cls: return '比較'
    if '<table' in b: return '表'
    if re.search(r'<svg[^>]*(?:width|viewBox)="(?:0 0 )?1\d{3}', b): return '図'
    return '説明'
def ranges(s):
    out = []
    for p in re.split(r'[・、,]', s):
        m = re.match(r'\s*(\d+)(?:〜(\d+))?\s*$', p)
        if m: out.append([int(m[1]), int(m[2] or m[1])])
    return out

def deck(path):
    src = open(path, encoding='utf-8').read()
    secs = SECT.findall(src)
    title = html.unescape(re.search(r'<title>(.*?)</title>', src).group(1))
    lists = {}
    task = ''
    for a, b in secs:                   # 一覧の表：ケース番号 → (間違い, 正しい)
        t = re.match(r'([\d.]+) ', attr(a, 'data-case')); task = t[1] if t else task
        for tb in re.findall(r'<table class="caselist.*?</table>', b, re.S):
            for r in re.findall(r'<tr>(.*?)</tr>', tb, re.S):
                c = [text(x) for x in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)]
                m = re.search(r'ケース(\d+)', c[0]) if len(c) >= 3 else None
                if m: lists[task, int(m[1])] = (c[1], c[2])
    cases, order, quiz_no = {}, [], {}
    for i, (a, b) in enumerate(secs, 1):
        cs, sec, head = attr(a, 'data-case'), attr(a, 'data-section'), h2(b)
        an = anchor(cs)
        m = re.match(r'確認問題 (\d+)', head)
        if m and 'class="quiz"' in b: quiz_no[int(m[1])] = i
        if not an: continue
        c = cases.get(an)
        if not c:
            t, n = re.match(r'([\d.]+) ケース(\d+)', cs).groups()
            wrong, right = lists.get((t, int(n)), ('', ''))
            hd = re.sub(r'^ケース\d+(?: の正しい設計)?：', '', head)
            aria = html.unescape(' '.join(re.findall(r'aria-label="([^"]*)"', b)))
            mm = re.search(r'左：(.+?)。右：([^"]+?)(?= ケース|$)', aria) or re.search(r'：(.+?)（よくある間違い）と、(.+?)（正しい設計）', aria)
            if not wrong and mm: wrong = mm[1]
            key = re.search(r'見分け方（問題文のキーワード）</b>(.*?)</p>', b, re.S)
            if not key: key = re.search(r'　見分け方：(.*?)</div>()', b, re.S)
            if not key:                 # SAA・SOA は、見分け方が図の中に書かれている
                m2 = re.search(r'見分け方（問題文のキーワード）(.*?)</svg>', b, re.S)
                key = m2 and [None, re.sub(r'</text>\s*(?=<)', ' ', m2[1])]
            need = re.search(r'求められていること</text>.*?<text[^>]*>(.*?)</text>', b, re.S)
            st = re.search(r'<b>解説</b>(.*?)</div>', b, re.S)
            c = cases[an] = dict(id='%s-%s' % (t, n), anchor=an, slide=i, task=t, n=int(n), title=hd or right,
                                 wrong=wrong, right=right or hd, need=text(need[1]) if need else '',
                                 key=re.sub(r'(?<=[ぁ-んァ-ヶー一-龥]) (?=[ぁ-んァ-ヶー一-龥])', '', text(key[1])) if key else '', pages=[], quiz=[], _s={}, _t='')
            if not c['need'] and st:
                c['need'] = re.split(r'(?<=。)', text(st[1]))[0][:120] if text(st[1])[:1] != '左' else ''
                if re.match(r'(?:前の|この)ケース', c['need']): c['need'] = ''
            order.append(an)
        k = kind(attr(a, 'class'), sec, b)
        if k == '問題':
            if m: c['quiz'].append([int(m[1]), i])
            body = text(''.join(re.findall(r'<p class="q">.*?</p>|<div class="opt correct">.*?</div>', b, re.S)))
            top = ''
        else:
            sub = re.sub(r'^.*?ケース\d+(?: の続き)?(?: ・ )?', '', sec)
            c['pages'].append([i, k, head])
            top = head + ' ' + ('' if '完成図' in sub else sub)
            right = b
            if k == '比較':             # 比較の図は、右（正しい設計）と見分け方だけを数える
                parts = re.split(r'正しい設計</text>', b); right = parts[-1] if len(parts) > 1 else b
                top += ' ' + c['right'] + ' ' + c['key']
            body = text(re.sub(r'<h2.*?</h2>', '', right, flags=re.S))
            c['_t'] += ' ' + top + ' ' + c['wrong']
        for sid, rx in RX.items():
            sc = (4 if rx.search(top) else 0) + (min(2, len(rx.findall(body))) if k != '問題' else (1 if rx.search(body) else 0))
            if sc: c['_s'][sid] = c['_s'].get(sid, 0) + sc
    out = []
    for an in order:
        c = cases[an]; s = sorted(c.pop('_s').items(), key=lambda x: -x[1]); t = c.pop('_t')
        best = s[0][1] if s else 0
        c['services'] = [k for k, v in s if v >= max(5, best * .34)][:5] or [k for k, v in s[:1]]
        c['also'] = [k for k, v in s if k not in c['services'] and v >= 2]
        c['topics'] = [n for n, sc in sorted(((n, len(rx.findall(t))) for n, rx in TRX), key=lambda x: -x[1]) if sc][:4]
        out.append(c)
    items = []
    for a, b in secs:
        for tb in re.findall(r'<table class="[^"]*covitem.*?</table>', b, re.S):
            for r in re.findall(r'<tr>(.*?)</tr>', tb, re.S):
                td = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)
                if len(td) < 4 or text(td[0]) == '項目': continue
                # 用語の説明（span.tip）が中に入るので、</span> の最初の 1 つでは切らない
                en = re.search(r'class="en">(.*?)</span>\s*(?=<span class="ja">|$)', td[1], re.S); ja = re.search(r'class="ja">(.*)</span>', td[1], re.S)
                items.append(dict(id=text(td[0]), en=text(en[1]) if en else text(td[1]), ja=text(ja[1]) if ja else '',
                                  slides=ranges(text(td[2])), quiz=re.sub(r'問', '', text(td[3]))))
    parts = [p for p in dict.fromkeys(attr(a, 'data-part') for a, b in secs) if p and p not in ('概要', 'まとめ')]
    did = os.path.basename(path)[:-5]
    return dict(id=did, file='decks/%s/%s.html' % (did.split('-')[0], did), title=title, parts=parts,
                slides=len(secs), quizzes=len(quiz_no), cases=out, items=items)

def main():
    want = sys.argv[1:] or list(EXAMS)
    os.makedirs(ROOT + '/index', exist_ok=True)
    for e in want:
        ds = [deck(p) for p in sorted(glob.glob(f'{ROOT}/decks/{e}/{e}-*.html'))]
        if not ds: continue
        d = dict(id=e, **EXAMS[e], decks=ds)
        json.dump(d, open(f'{ROOT}/index/{e}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(e, 'デッキ', len(ds), 'ケース', sum(len(x['cases']) for x in ds), '項目', sum(len(x['items']) for x in ds),
              '枚', sum(x['slides'] for x in ds), '問', sum(x['quizzes'] for x in ds))
if __name__ == '__main__': main()
