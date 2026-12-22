#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""既存のデッキから、新しいデッキに使い回す部品を取り出して parts/ に置く（shell.html・icons.json・svc.json・terms.json）。
既存のデッキの見た目や用語を直したときだけ、もう一度動かす。"""
import collections, glob, html, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(H + '/../..')
def main():
    icons, svc, terms = {}, {}, collections.defaultdict(collections.Counter)
    NEW = set(open(H + '/made.txt').read().split()) if os.path.exists(H + '/made.txt') else set()
    for f in sorted(glob.glob(ROOT + '/decks/*/*.html')):
        if os.path.basename(f)[:-5] in NEW: continue
        h = open(f, encoding='utf-8').read(); w = 3 if '/dea/' in f else 1
        for m in re.finditer(r'<symbol id="([^"]+)".*?</symbol>', h, re.S): icons.setdefault(m[1], m[0])
        m = re.search(r'id="svcdata">(.*?)</script>', h, re.S)
        if m: svc.update(json.loads(m[1]))
        for t, n in re.findall(r'<span class="tip" tabindex="0" data-tip="([^"]*)">([^<]+)</span>', h): terms[html.unescape(n)][html.unescape(t)] += w
    os.makedirs(H + '/parts', exist_ok=True); W = lambda n, d: json.dump(d, open(H + '/parts/' + n, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    W('icons.json', icons); W('svc.json', svc); W('terms.json', {k: v.most_common(1)[0][0] for k, v in terms.items() if '：' in v.most_common(1)[0][0]})
    h = open(ROOT + '/decks/dea/dea-4a.html', encoding='utf-8').read()
    a = h.index('<main class="deck">'); z = h.index('</main>'); s = h[:a] + '<main class="deck">\n@@SLIDES@@\n' + h[z:]
    s = re.sub(r'<symbol .*?</symbol>', '', s, flags=re.S).replace('aria-hidden="true"><defs>', 'aria-hidden="true"><defs>@@ICONS@@', 1)
    s = re.sub(r'<title>.*?</title>', '<title>@@TITLE@@</title>', s); s = re.sub(r'(id="svcdata">).*?(</script>)', r'\1@@SVC@@\2', s, flags=re.S)
    s = re.sub(r'<script type="application/json" id="deckindex">.*?</script>', '', s, flags=re.S)
    s = s.replace('#6D28D9', '@@ACCENT@@').replace('rgba(109,40,217,', 'rgba(@@RGB@@,')
    open(H + '/parts/shell.html', 'w', encoding='utf-8').write(s)
    print('アイコン', len(icons), 'サービスの説明', len(svc), '用語', len(terms), '外枠', len(s))
if __name__ == '__main__': main()
