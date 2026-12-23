# -*- coding: utf-8 -*-
"""前の原稿に、直した所だけを書いたファイルを重ねて、新しい形の原稿を書き出す（見直しの作業用）。
使い方： python3 tools/make/rewrite.py aip_1b 直し.py    → tools/make/aip_1b.py を書き換える
直しのファイル： META=dict(…)、CASES=[dict(…)]（同じ順番。書いた項目だけが変わる）、SERVICES、SOURCES（書けば全部入れ替え）、W=[(前, 後)]（コード以外の文の置き換え）
 code と table は、書いた項目だけが変わる。code の rep=[(前, 後)] はコードの中の置き換え。quiz は書けば全部入れ替え、quizd=[覚えること ×2] だけを足すこともできる"""
import importlib.util, os, re, subprocess, sys, tempfile
BASE = 'fb5aa52'   # 見直しを始める前のコミット
HERE = os.path.dirname(os.path.abspath(__file__))
def load(p): s = importlib.util.spec_from_file_location('m' + str(abs(hash(p))), p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def walk(v, f, skip=()): return {k: x if k in skip else walk(x, f, skip) for k, x in v.items()} if isinstance(v, dict) else type(v)(walk(x, f, skip) for x in v) if isinstance(v, (list, tuple)) else f(v) if isinstance(v, str) else v
def lit(v):
    """Python の書き方に戻す。改行のある文は三重引用符"""
    if isinstance(v, str) and '\n' in v and "'''" not in v and v[-1] != "'": return "'''" + v.replace('\\', '\\\\') + "'''"
    if isinstance(v, dict): return 'dict(' + ', '.join('%s=%s' % (k, lit(x)) for k, x in v.items()) + ')' if all(re.match(r'[A-Za-z_]\w*$', k) and k != 'as' for k in v) else '{' + ', '.join('%r: %s' % (k, lit(x)) for k, x in v.items()) + '}'
    if isinstance(v, tuple): return '(' + ', '.join(map(lit, v)) + (',)' if len(v) == 1 else ')')
    if isinstance(v, list): return '[' + ', '.join(map(lit, v)) + ']'
    return repr(v)
def main(name, patch):
    old = HERE + '/%s.py' % name; src0 = subprocess.run(['git', 'show', '%s:tools/make/%s.py' % (BASE, name)], cwd=HERE, capture_output=True, text=True, check=True).stdout   # 何度でも、見直しの前の原稿から作り直す
    tmp = tempfile.mkdtemp() + '/%s.py' % name; open(tmp, 'w', encoding='utf-8').write(src0)
    doc = re.search(r'"""(.*?)"""', src0, re.S)[1]; a, b = load(tmp), load(patch); f = lambda t: t
    if os.path.exists(patch[:-3] + '_b.py'):                        # ケースの多いデッキを 2 人で書くとき：後半のケースと用語は、名前_b.py に書く
        b2 = load(patch[:-3] + '_b.py'); b.CASES = b.CASES + b2.CASES; b.SOURCES = list(dict.fromkeys(getattr(b, 'SOURCES', a.SOURCES) + getattr(b2, 'SOURCES', []))); M2 = getattr(b2, 'META', {})
        for k in ('terms', 'names'): b.META[k] = {**M2.get(k, {}), **b.META.get(k, {})}
        b.META['no'] = tuple(b.META.get('no', ())) + tuple(M2.get('no', ()))
    if hasattr(b, 'W'):
        def f(t):
            for x, y in b.W: t = t.replace(x, y)
            return t
    M = {k: v for k, v in a.META.items() if k not in ('zones', 'links', 'goal_note', 'how_note', 'back_note', 'frame')}; M = walk(M, f); M.update(b.META); out = []
    for i, c in enumerate(a.CASES):
        c = walk({k: v for k, v in c.items() if k not in ('L', 'R', 'Lc', 'Rc', 'story', 'fig', 'ex', 'Lf', 'Rf')}, f, ('src',)); n = b.CASES[i] if i < len(b.CASES) else {}
        for k, v in n.items():
            if k in ('code', 'table') and isinstance(v, dict) and k in c:
                v = dict(v); src = c[k].get('src')
                for x, y in v.pop('rep', ()): assert x in src, ('コードにない', i + 1, x); src = src.replace(x, y)
                c[k] = {q: z for q, z in dict(c[k], **v).items() if q != 'note'}
                if src and 'src' not in v: c[k]['src'] = src
            elif k == 'quizd': c['quiz'] = [tuple(q[:2]) + (x,) for q, x in zip(c['quiz'], v)]
            else: c[k] = v
        order = ['skill', 't', 'wrong', 'right', 'need', 'cmp', 'prob', 'key', 'kw', 'd', 'fig', 'code', 'table', 'quiz']; miss = [k for k in order if k not in c]; assert not miss or miss == ['code'] or miss == ['table'], (i + 1, miss)
        out.append({k: c[k] for k in order if k in c})
    S = b.SERVICES if hasattr(b, 'SERVICES') else walk(a.SERVICES, f); U = b.SOURCES if hasattr(b, 'SOURCES') else a.SOURCES; D = 'https://docs.aws.amazon.com/'
    t = '# -*- coding: utf-8 -*-\n"""%s"""\nMETA = dict(%s)\nCASES = [\n%s]\nSERVICES = %s\nSOURCES = %s\n' % (doc, ',\n '.join('%s=%s' % (k, lit(v)) for k, v in M.items()),
        ',\n\n'.join('dict(' + ',\n '.join('%s=%s' % (k, lit(v)) for k, v in c.items()) + ')' for c in out), '[' + ',\n '.join(map(lit, S)) + ']', '[' + ',\n '.join(map(repr, U)) + ']')
    open(old, 'w', encoding='utf-8').write(t); m = load(old); assert len(m.CASES) == len(a.CASES)
if __name__ == '__main__': main(*sys.argv[1:3])
