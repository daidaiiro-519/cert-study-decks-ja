#!/usr/bin/env python3
"""デッキの HTML に、ページの目印（data-anchor）・目次と検索・全デッキの索引へのリンクを入れる。何度流しても同じ結果になる。
使い方： python3 tools/index/patch_nav.py decks/dea/dea-4b.html ...（省略すると全部）。先に build_index.py を流す。"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_index import ROOT, attr, anchor, deck
from services import S
HERE = os.path.dirname(os.path.abspath(__file__))
JS = open(HERE + '/nav.js', encoding='utf-8').read().strip(); CSS = open(HERE + '/nav.css', encoding='utf-8').read().strip()
AT = "const at=h=>{h=decodeURIComponent(h.slice(1));const a=slides.findIndex(s=>s.dataset.anchor===h);return a>=0?a:Math.min(Math.max(parseInt(h)||1,1),slides.length)-1;};\n  let i=at(location.hash),k=0;"

def once(s, a, b, n=1):
    assert s.count(a) == n, (a[:60], s.count(a)); return s.replace(a, b)
def patch(path):
    s = open(path, encoding='utf-8').read(); d = deck(path)
    seen = set()
    def sec(m):
        a = re.sub(r' data-anchor="[^"]*"', '', m[1]); body = m[2]
        an = anchor(attr(a, 'data-case')); q = re.search(r'<h2>確認問題 (\d+)</h2>', body)
        if q and 'class="quiz"' in body: an = 'q' + q[1]
        elif 'layout-section' in a:
            t = re.search(r'タスク ([\d.]+)', attr(a, 'data-section') + ' ' + re.sub('<[^>]+>', '', body)); an = 't' + t[1].replace('.', '-') if t else None
        if not an or an in seen: return '<section%s>%s</section>' % (a, body)
        seen.add(an); return '<section data-anchor="%s"%s>%s</section>' % (an, a, body)
    s = re.sub(r'<section([^>]*)>(.*?)</section>', sec, s, flags=re.S)
    old = "let i=Math.min(Math.max(parseInt(location.hash.slice(1))||1,1),slides.length)-1,k=0;"
    if old in s:
        s = once(s, old, AT)
        s = once(s, "location.pathname+location.search+'#'+(i+1)", "location.pathname+location.search+'#'+(slides[i].dataset.anchor||i+1)")
        s = once(s, "window.__go=go;", "window.__go=go;addEventListener('hashchange',()=>go(at(location.hash)));")
    s, n = re.subn(r"<script>\n?(?:/\*nav2|\(\(\)=>\{const slides=\[\.\.\.document\.querySelectorAll\('\.slide'\)\];const nav=).*?</script>", lambda m: '<script>\n' + JS + '\n</script>', s, flags=re.S); assert n == 1, n
    cs = [dict(anchor=c['anchor'], slide=c['slide'], task=c['task'], n=c['n'], title=c['title'], wrong=c['wrong'], pages=c['pages'], quiz=c['quiz']) for c in d['cases']]
    by = {}
    for k, c in enumerate(d['cases']):
        for sid in c['services']: by.setdefault(sid, []).append(k)
    sv = [dict(id=i, name=S[i][0], cases=v) for i, v in sorted(by.items(), key=lambda x: (-len(x[1]), S[x[0]][0]))]
    js = json.dumps(dict(cases=cs, services=sv), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    s = re.sub(r'<script type="application/json" id="deckindex">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('<script type="application/json" id="svcdata">', '<script type="application/json" id="deckindex">' + js + '</script>\n<script type="application/json" id="svcdata">', 1)
    s = re.sub(r'<style id="nav2">.*?</style>', '', s, flags=re.S); s = re.sub(r'<meta name="deck-portal"[^>]*>', '', s)
    # コードの行が右端で切れないようにする：はみ出す pre は字を縮め、余白を埋める拡大も、はみ出す手前で止める
    s = re.sub(r"/\*pre\*/.*?/\*pre-end\*/", '', s, flags=re.S)
    CUT = ("/*pre*/const cutPre=e=>{const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT),g=document.createRange(),B=e.getBoundingClientRect();if(!B.width)return false;let n,x=0;"
           "while(n=w.nextNode()){if(!n.textContent.trim())continue;g.selectNodeContents(n);x=Math.max(x,g.getBoundingClientRect().right);}return x>B.right-6*B.width/e.offsetWidth;};"
           "const prefit=s=>s.querySelectorAll('pre').forEach(e=>{const F=parseFloat(getComputedStyle(e).fontSize);let f=F;while(cutPre(e)&&f>F*.7){f-=.5;e.style.setProperty('font-size',f+'px','important');}});/*pre-end*/")
    s = once(s, 'const overN=s=>', CUT + 'const overN=s=>')
    s = once(s, "filter(e=>e.scrollWidth>e.clientWidth+2).length;};", "filter(e=>e.scrollWidth>e.clientWidth+2).length/*pre*/+[...s.querySelectorAll('pre')].filter(cutPre).length/*pre-end*/;};")
    s = once(s, 'pack(s);BASE.set(s,overN(s));', 'pack(s);/*pre*/prefit(s);/*pre-end*/BASE.set(s,overN(s));')
    s = s.replace('</head>', '<meta name="deck-portal" content="../../index.html"><style id="nav2">' + CSS + '</style></head>', 1)
    assert 'id="deckindex"' in s
    # 矢印の先（marker）は、最初に出る定義が隠れたスライドの中にあると描かれない。いつも表示される先頭の <defs> に集める
    a = s.index('<main'); h, b = s[:a], s[a:]; h = re.sub(r'<g id="mk-all">.*?</g>', '', h, flags=re.S)
    ms = {}
    for m in re.finditer(r'<marker id="([^"]+)".*?</marker>', b, re.S): ms.setdefault(m[1], m[0])
    h = h.replace('<defs>', '<defs><g id="mk-all">' + ''.join(v for k, v in ms.items() if 'id="%s"' % k not in h) + '</g>', 1); s = h + b
    open(path, 'w', encoding='utf-8').write(s); return len(seen)
if __name__ == '__main__':
    for p in sys.argv[1:] or sorted(glob.glob(ROOT + '/decks/*/*.html')): print(os.path.basename(p), patch(p))
