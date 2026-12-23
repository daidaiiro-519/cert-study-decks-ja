# -*- coding: utf-8 -*-
"""サービス辞書をまとめて、索引のページに渡す形にする。
説明は svcdict_a.py・svcdict_b.py・svcdict_c.py に書き、アイコンは tools/make/parts/icons.json から必要な物だけを取り出す。"""
import json, os, re
from svcdict_a import DICT
import svcdict_b, svcdict_c  # noqa: F401  （読み込むと DICT に足される）

# 同じ意味の公式アイコンを、別の id で使う物。公式のアイコンがない考え方・機能は、文字の札にする（None）
ICON = dict(lattice='aws-lattice', quicksight='aws-quick', iot='aws-iotcore', resiliencehub='aws-resiliencehub', internet='aws-internet', device='aws-device',
            onprem='aws-onprem', users='aws-users', dms='aws-dms', sct='aws-dms', datazone='aws-datazone', costtags=None, quotas=None, ipam=None, sharedresp=None,
            iceberg=None, strands=None, cloudhsm='aws-cloudhsm')
ICON['g-account'] = 'aws-account'; ICON['g-region'] = 'aws-g-region'
SYM = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../make/parts/icons.json'), encoding='utf-8'))


def icon(i):
    if i in ICON: return ICON[i]
    k = i if i.startswith('ci-') else 'aws-' + i
    assert k in SYM, 'アイコンがない：' + i
    return k


def flow(f):
    """'a:名前|役目 > *b:名前|役目 + c:名前|役目' → 段ごとの [[アイコン, 名前, 役目, このサービスか], ...]"""
    r = []
    for step in filter(None, f.split(' > ')):
        r.append([])
        for p in step.split(' + '):
            me = p.startswith('*'); i, t = p.lstrip('*').split(':', 1); n, _, w = t.partition('|'); r[-1].append([icon(i), n, w, int(me)])
    return r


def build(names):
    """names: id → (表示名, 分類)。ページに渡す辞書と、使うアイコンの SVG を返す。"""
    out, use = {}, set()
    for k, (n, c, *_) in names.items():
        d = DICT[k]; o = dict(name=n, cat=c, ic=icon(k), w=d['w'], d=d['d'], u=d['u'], q=d['q'], n=d['n'], url=d['url'], f=flow(d['f']))
        o['v'] = [[i, t] for i, t in d['v'] if i in names]
        out[k] = o; use |= {o['ic']} | {x[0] for step in o['f'] for x in step}
    return out, re.sub(r'(\d+\.\d\d)\d+', r'\1', ''.join(SYM[k] for k in sorted(u for u in use if u)))
