# -*- coding: utf-8 -*-
"""DEA-C01 のデッキに共通の値。ほかの試験は、これと同じ形のファイルを 1 つ作る（例：sap_common.py）。"""
from deckmaker import *
def dea(id, part, title, hero, **k):
    d = Deck(id, 'DEA-C01', 'AWS Certified Data Engineer - Associate', 'DEA-C01 対策 %s・%s（物語つき網羅版）' % (part, title), part, hero,
             [('データの取り込みと変換', 34), ('データストアの管理', 26), ('データの運用と支援', 22), ('データのセキュリティとガバナンス', 18)], k.pop('on', 4), accent='#6D28D9',
             guide='AWS Certified Data Engineer - Associate (DEA-C01) Exam Guide', date='2026-12-22', **k)
    d.guide_url = 'https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html'
    d.terms({'タグ': 'リソースに付ける、キーと値の組（例：project=tea）。権限の判定にも使える', 'セル': '表の、1 つの行と 1 つの列が交わるます目', 'トークン': 'ここでは、本人だと示すために、要求に付ける文字列',
             'ALL': 'その対象への、すべての権限', 'プロジェクト': '仕事の単位。人・データ・道具をまとめて扱う', 'スタンダード': 'Parameter Store の無料の種類。1 つの値は 4 KB まで', 'String': '文字列の型', 'アプリケーション': '業務に使うプログラム',
             'サービスロール': 'AWS のサービスが、利用者の代わりに動くときに引き受ける IAM ロール', 'スキーマ': 'ここでは、データベースの中で表をまとめる入れ物。または、表の列の並びと型', '属性': '人や物の性質を表す値（部門・店など）',
             'レポート': '集計した結果をまとめた表やファイル', 'メモリ': '処理中のデータを置く、作業用の記憶領域'}, no=('SCHEMA', 'USAGE', 'USING', '環境', 'VACUUM', 'カンマ', 'コマンド', 'チーム', 'ファイル', 'INSERT', 'パラメータ', 'Python'))
    return d
def facts(n): return [('50 + 15', '採点＋採点外の問題'), ('720', '合格ライン／1,000'), ('%d 項目' % n, 'このデッキのスキル'), ('補償型', '全体の点で合否')]
