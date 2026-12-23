#!/usr/bin/env python3
"""索引のページを作る。
  リポジトリ用： python3 tools/index/build_portal.py                       → index.html と index/data.js（相対リンク）
  公開ページ用： python3 tools/index/build_portal.py --urls urls.json --out DIR → DIR/index.html と DIR/index/data.js
urls.json は {"dea-4b": "https://claude.ai/artifact/..."}。公開ページのリンクは作者だけのものなので、リポジトリには入れない。"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_index import ROOT
from exams import EXAMS
from services import S, CATS, TOPICS
import svcdict
a = argparse.ArgumentParser(); a.add_argument('--urls'); a.add_argument('--out', default=ROOT); a = a.parse_args()
urls = json.load(open(a.urls)) if a.urls else None
ex = [json.load(open(f'{ROOT}/index/{e}.json', encoding='utf-8')) for e in EXAMS if os.path.exists(f'{ROOT}/index/{e}.json')]
for x in ex:
    for d in x['decks']: d['url'] = urls[d['id']] if urls else d['file']      # 公開ページの登録もれは、ここで止まる
services, icons = svcdict.build(S)      # 説明のないサービスがあれば、ここで止まる
data = dict(exams=ex, cats=CATS, topics={i: n for i, n, _ in TOPICS}, services=services)
os.makedirs(a.out + '/index', exist_ok=True)
open(a.out + '/index/data.js', 'w', encoding='utf-8').write('window.DECK_INDEX=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\nwindow.DECK_ICONS=' + json.dumps(icons, ensure_ascii=False) + ';\n')
h = open(os.path.dirname(os.path.abspath(__file__)) + '/portal.html', encoding='utf-8').read()
if not urls: h = h.replace('<!--EXTRA-->', ' <a href="dist/cert-study-decks-ja.zip">すべてのデッキを zip でダウンロード</a>')
open(a.out + '/index.html', 'w', encoding='utf-8').write(h)
print('デッキ', sum(len(x['decks']) for x in ex), 'data.js', os.path.getsize(a.out + '/index/data.js') // 1024, 'KB')
