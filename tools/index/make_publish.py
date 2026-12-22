#!/usr/bin/env python3
"""公開ページ用のファイルを書き出す。
使い方： make_publish.py artifacts.json OUT [デッキのid ...]
artifacts.json： {"portal": URL, "decks": {"dea-4b": URL, ...}}（リポジトリには入れない）"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[2]; m = json.load(open(sys.argv[1])); out = Path(sys.argv[2])
for d in sys.argv[3:] or m['decks']:
    s = (R / 'decks' / d.split('-')[0] / (d + '.html')).read_text(encoding='utf-8'); k = '<meta name="deck-portal" content="../../index.html">'
    assert s.count(k) == 1, d
    (out / d).mkdir(parents=True, exist_ok=True); (out / d / 'index.html').write_text(s.replace(k, '<meta name="deck-portal" content="%s">' % m['portal']), encoding='utf-8')
with tempfile.NamedTemporaryFile('w', suffix='.json') as t:
    json.dump(m['decks'], t); t.flush()
    subprocess.run([sys.executable, str(R / 'tools/index/build_portal.py'), '--urls', t.name, '--out', str(out / 'portal')], check=True)
