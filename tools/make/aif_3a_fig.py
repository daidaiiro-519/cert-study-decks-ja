# -*- coding: utf-8 -*-
"""AIF-C01 タスク 3.1〜3.2 の構成図（書き方は arch.py の parse）。番号は、デッキの中のケースの順（1〜6 が 3.1、7〜11 が 3.2）"""
import html, re
def LEGEND(D, task, titles):
    """完成図とまとめ図の番号に、ケースへのリンクと対応表を付ける（hover.py の対応表は、タスクが 1 つのデッキだけに付くため）"""
    cid = lambda n: 'c%s-%d' % (task.replace('.', '-'), n); T = dict(enumerate(titles, 1))
    li = ''.join('<li><a href="#%s"><b>%d</b><span>%s</span></a></li>' % (cid(n), n, html.escape(t)) for n, t in T.items())
    link = lambda m: '<a class="casenum" href="#%s">%s<tspan class="tip" data-tip="番号の意味：ケース%s「%s」">%s</tspan></text></a>' % (cid(int(m[2])), m[1], m[2], html.escape(T[int(m[2])]), m[2])
    for x in D.sl:
        if x['sec'] == 'みなと商店の完成図（タスク %s）' % task and 'numlist' not in x['body']:
            b = re.sub(r'(<text\b[^>]*data-num="1"[^>]*>)(\d+)</text>', link, x['body'])
            x['body'] = re.sub(r'<div class="ep">(<svg.*</svg>)</div>', lambda m: '<div class="ep withnum">%s<ol class="numlist">%s</ol></div>' % (m[1], li), b, flags=re.S)
F = {
2: dict(cmp='''
. | p-=tag:推論パラメータ／指定しない（既定値） & q+=tag:推論パラメータ／温度 0.1 | .
u=users:総務の担当者 | l=lambda:規程アシスタント | b=bedrock:基盤モデル
. | . | x-=tag:応答／毎回変わる & y+=tag:応答／毎回ほぼ同じ
[region] l b p q x y
- u>l 有給は何日？; p>l dash bad; l>b; b>x bad
+ u>l 有給は何日？; q>l dash; l>b; b>y'''),
3: dict(cmp='''
u=users:社員 | l=lambda:規程アシスタント | k+=bedrock:Bedrock ナレッジベース／RAG で検索 | s+=s3:社内規程
. | . | m=bedrock:基盤モデル | x-=tag:応答／社内規程と違う & y+=tag:応答／出典付き
[region] s k l m x y
- u>l 質問; l>m bad 質問だけ; m>x bad
+ u>l 質問; s>k; l>k 検索; l>m 質問と規程; m>y''',
 mech='''
. | s=s3:規程の文書 | i=bedrock:Bedrock ナレッジベース／チャンキングと埋め込み
u=users:社員 | k=bedrock:Bedrock ナレッジベース／検索とプロンプトの拡張 | v=opensearch:規程の埋め込み
. | a=tag:引用付きの回答／上限は 1 万 2 千円（旅費規程 第 4 条） | m=bedrock:基盤モデル／回答を生成
[region] * a
s>i 1 同期; i>v 保存; u>k 質問; k>v 2 類似検索; k>m 3 チャンクを追加; m>a 4; a>u'''),
4: dict(cmp='''
u=users:お客様 | l=lambda:商品検索 | d=aurora:商品と在庫のデータ
. | . | v-=ec2:ベクトル専用の DB／埋め込みのコピー & p+=tag:pgvector／埋め込みの列を同じ表に追加
[region] l d v p
- u>l 検索; l>v bad 類似検索; d>v bad 同期の遅れ
+ u>l 検索; l>d SQL; p>d dash'''),
5: dict(cmp='''
s=s3:社内規程 | k+=bedrock:Bedrock ナレッジベース／RAG で規程を検索 | .
t=s3:口調の例 | f=bedrock:ファインチューニング／ラベル付きデータで学習 | m=bedrock:カスタムモデル
[region] *
- s>f bad 改定のたびに再学習; t>f; f>m
+ s>k 同期; k>m 規程; t>f 学習データ; f>m 口調'''),
6: dict(cmp='''
u=users:社員 | l-=lambda:規程アシスタント & a+=agentcore:AI エージェント | m=bedrock:基盤モデル
. | x-=tag:予定表・宿・申請／社員が手作業で入力 | t+=lambda:ツール／予定表・宿の検索・申請の下書き
[region] l a m t
- u>l 質問; l>m; u>x bad 自分で操作
+ u>a 依頼; a>m 次の手順を判断; a>t ツールの呼び出し'''),
10: dict(cmp='''
u=users:悪意のある利用者 | l=lambda:規程アシスタント | g+=bedrock:Bedrock ガードレール／入力と出力を評価 | m=bedrock:基盤モデル
. | t=tag:システムプロンプト／「内容は機密です」 | r+=tag:ブロック／設定した文を返す | x-=tag:応答／社内の連絡先まで表示
[region] l g m t r x
- u>l 攻撃; t>l dash; l>m bad; m>x bad
+ u>l 攻撃; t>l dash; l>g; g>m x; g>r'''),
11: dict(cmp='''
a=lambda:規程アシスタント | x-=tag:プロンプトのコピー／先月の内容 | .
b=lambda:申請アプリ | y-=tag:プロンプトのコピー／先月の内容 & p+=bedrock:Bedrock プロンプト管理／バージョン 3 | m=bedrock:基盤モデル
c=lambda:研修アプリ | z-=tag:プロンプトのコピー／半年前の内容 | .
[region] * x y z
- a>x; b>y; c>z bad; x>m; y>m; z>m bad
+ a>p; b>p ARN; c>p; p>m'''),
}
GOAL1 = '''
. | s=s3:規程と手順書 | k=bedrock:Bedrock ナレッジベース／RAG で規程を検索#3 | o=opensearch:規程の埋め込み | .
u=users:社員 | . | a=agentcore:AI エージェント#6 | b=bedrock:基盤モデルと推論パラメータ#1,2 | f=bedrock:ファインチューニング／口調を学習#5
. | . | t=lambda:予定表・宿・申請のツール | . | e=s3:口調の例
c=users:お客様 | . | l=lambda:商品検索 | d=aurora:商品・在庫と埋め込み（pgvector）#4 | .
[region] *
s>k 同期; k>o 埋め込み; u>a 質問と依頼; a>k 検索; a>b 推論; a>t ツールの呼び出し; e>f 学習データ; f>b カスタム; c>l 検索; l>d SQL'''
GOAL2 = '''
. | x=tag:プロンプト／コンテキスト・指示・例・思考の連鎖#1,2 | s=s3:評価用データ 30 件 | .
d=users:プロンプトの担当者 | p=bedrock:Bedrock プロンプト管理／テンプレートとバージョン#5 | e=bedrock:Bedrock Evaluations／変更前後を比較#3 | .
u=users:社員 | l=lambda:規程アシスタント | g=bedrock:Bedrock ガードレール／プロンプト攻撃を検出#4 | m=bedrock:基盤モデル
[region] * x
x>p dash; d>p 編集; p>e 比較; s>e; l>p バージョンを指定; u>l 質問; l>g 入力; g>m'''
