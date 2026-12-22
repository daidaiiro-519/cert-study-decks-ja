# -*- coding: utf-8 -*-
"""DEA-C01 のデッキに共通の値。ほかの試験は、これと同じ形のファイルを 1 つ作る（例：sap_common.py）。"""
from deckmaker import *
def dea(id, part, title, hero, **k):
    d = Deck(id, 'DEA-C01', 'AWS Certified Data Engineer - Associate', 'DEA-C01 対策 %s・%s（物語つき網羅版）' % (part, title), part, hero,
             [('データの取り込みと変換', 34), ('データストアの管理', 26), ('データの運用と支援', 22), ('データのセキュリティとガバナンス', 18)], k.pop('on', 4), accent='#6D28D9',
             guide='AWS Certified Data Engineer - Associate (DEA-C01) Exam Guide', date='2026-12-22', **k)
    d.guide_url = 'https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html'
    return d
def facts(n): return [('50 + 15', '採点＋採点外の問題'), ('720', '合格ライン／1,000'), ('%d 項目' % n, 'このデッキのスキル'), ('補償型', '全体の点で合否')]
