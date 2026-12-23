# -*- coding: utf-8 -*-
"""AIF-C01 分野2 の構成図（書き方は arch.py の parse）と、ケースの題。aif_2.py が使う"""
import html, figs
from arch import fig, ArchError  # noqa: F401
C = '#4338CA'
TASK = {'2.1': '生成 AI の基本概念', '2.2': '生成 AI の可能性と制限', '2.3': 'AWS の生成 AI サービス'}
ASK = {'2.1': '用語の定義と、適したユースケースの選択', '2.2': '利点とデメリット、モデルの選択の要素', '2.3': '要件に合うサービスと料金の選択'}
F = {   # 全部のケースの通し番号: (間違い, 正しい, 比較の図)
1: ('規程集の全文を一度に LLM へ入力する', 'トークン数を確認し、LLM への入力量を管理する', '''
u=users:担当者 | k+=tag:必要な章を選択／トークン数を確認 | b=bedrock:LLM | r-=ci-warn:エラー／上限を超過 & a+=ci-doc:章の要約／上限内で完了
[cloud] b
- u>b bad 規程集 300 ページの全文; b>r bad
+ u>k; k>b 上限内; b>a 応答'''),
2: ('規程集をキーワードの完全一致で検索する', 'チャンク化と埋め込みで、意味の近い文書を検索する', '''
u=users:お客様 | q-=ci-search:キーワード検索／「返金」に一致 & e+=bedrock:埋め込みモデル | v=opensearch:規程集の検索 | r-=tag:結果 0 件／完全一致なし & c+=tag:該当の章／「払い戻し」のチャンク
[region] v e q
- u>q 返金; q>v; v>r bad
+ u>e 返金; e>v ベクトル; v>c'''),
3: ('すべてのタスクにテキスト生成の LLM を使う', 'LLM・マルチモーダル・拡散モデルを用途で選ぶ', '''
. | a=tag:紹介文の作成／テキスト → テキスト | l=bedrock:LLM
u=users:販促担当 | b=tag:チラシの作成／テキスト → 画像 | i+=bedrock:拡散モデル
. | c=tag:写真の説明／画像 → テキスト | m+=bedrock:マルチモーダルモデル
[cloud] l i m
u>a,b,c
- a>l; b>l bad; c>l bad
+ a>l; b>i; c>m'''),
4: ('最初からファインチューニングを計画する', '基盤モデルのライフサイクルに沿って評価・改善する', '''
u=users:開発者 | f-=bedrock:ファインチューニング & p+=bedrock:モデルを選択 | r-=tag:3 か月の学習／効果は未確認 & e+=bedrock:モデル評価 | d+=tag:デプロイ／フィードバックを収集
[region] p e f
- u>f bad 評価なし; f>r bad
+ u>p 要件; p>e 比較; e>d 合格'''),
5: ('会話の全履歴と規程の全文を毎回入力する', 'コンテキストエンジニアリングで入力トークンを減らす', '''
h=agentcore:AgentCore Memory／会話の履歴 | . | .
v=opensearch:規程集の検索 | a@1,0.5=agentcore:AgentCore Runtime／みなとアシスタント | b@2,0.5=bedrock:LLM
[region] *
- h>a bad 全履歴; v>a bad 全文; a>b bad 20,000 トークン
+ h>a 要約; v>a 上位 3 件; a>b 3,000 トークン'''),
6: ('1 つのエージェントに 60 個のツールを接続する', 'マルチエージェントと MCP で返品の処理を分担する', '''
. | . | c+=agentcore:AgentCore／注文担当 | . | .
u@0,0.5=users:お客様 | s-@1,0.5=agentcore:AgentCore／1 つのエージェント & p+@1,0.5=agentcore:AgentCore／スーパーバイザー | r+=agentcore:AgentCore／返金担当 | g+@3,0.5=agentcore:Gateway／MCP で接続 | o@4,0.5=dynamodb:DynamoDB／注文データ
[cloud] *
- u>s 返品; s>o bad =60 個のツールから誤って選択
+ u>p 返品; p>c; p>r; c>g; r>g; g>o'''),
7: ('想定問答との完全一致だけで回答する', '生成 AI の適応性と会話能力で問い合わせに回答する', '''
u=users:お客様 | x-=lambda:Lambda／自動応答 & a+=agentcore:AgentCore／みなとアシスタント | q-=dynamodb:DynamoDB／想定問答 & b+=bedrock:Bedrock／LLM | r-=tag:「分かりません」／電話の窓口へ転送 & s+=tag:切り身を提案／骨取りと調理法
[region] *
- u>x 質問; x>q; q>r bad
+ u>a 質問; a>b; b>s'''),
8: ('LLM の出力をそのままお客様に表示する', 'RAG とガードレールでハルシネーションを減らす', '''
. | s+=s3:配送料の料金表 | . | h+=users:担当者の承認
u=users:お客様 | b=bedrock:LLM | g+=bedrock:Bedrock ガードレール／根拠を確認 | v-=tag:「全国送料無料」／実際は 800 円 & w+=tag:「送料は 800 円」／根拠のある回答
[region] b s g
- u>b 送料は？; b>v bad
+ u>b 送料は？; s>b; b>g; g>w; h>w dash'''),
9: ('評判だけで最大のモデルを選ぶ', '要件とモデル評価で、基盤モデルを選ぶ', '''
q=tag:分類のデータ／評価用 200 件 | f+=tag:要件を確認／3 つに絞る | e+=bedrock:モデル評価 | b-=bedrock:最大のモデル & s+=bedrock:小型のモデル
. | . | . | r-=tag:応答に 8 秒／コストが超過 & t+=tag:1 秒以内に応答／精度も基準以上
[region] e b s
- q>b bad 評価せずに採用; b>r bad
+ q>f; f>e; e>s; s>t'''),
10: ('利用回数だけで効果を報告する', 'コンバージョン率と ROI でビジネス価値を測定する', '''
a=agentcore:みなとアシスタント | m-=tag:会話 5 万回／利用回数だけ & c+=tag:コンバージョン率と ROI／導入の前後を比較 | q=quick:効果のレポート | p=users:社長
[cloud] a m c q
- a>m; m>q bad; q>p bad
+ a>c; c>q; q>p'''),
11: ('すべての用途に SageMaker AI を選ぶ', '利用者と目的で Quick・Bedrock・SageMaker AI を選ぶ', '''
a=users:店長／売上データに質問 | q+=quick:社内データの分析
b=users:アプリ開発者／API で推論 | r+=bedrock:基盤モデルの API
c=users:データサイエンティスト／モデルを学習 | s=sagemaker:学習とデプロイ
[cloud] *
- a>s bad 学習が必要; b>s bad; c>s
+ a>q 自然言語で質問; b>r API; c>s'''),
12: ('GPU のサーバーでモデルを自社運用する', 'Amazon Bedrock で生成 AI アプリを短期間で公開する', '''
u=users:お客様 | a=agentcore:AgentCore／みなとアシスタント | g-=ec2:Amazon EC2／GPU インスタンス & b+=bedrock:Bedrock／基盤モデルの API | r-=tag:公開まで半年／夜間も料金が発生 & t+=cloudtrail:CloudTrail／API の記録
[cloud] * -r
- u>a; a>g bad; g>r bad
+ u>a; a>b; b>t dash'''),
13: ('すべての推論を Standard で実行する', 'バッチ推論とサービスティアで推論のコストを下げる', '''
a=tag:お客様への回答／すぐに応答 | s=bedrock:Standard
b=tag:商品説明の要約／数分の遅れは可 | f+=bedrock:Flex
c=tag:夜間の口コミの集計／急がない大量の処理 | t+=bedrock:バッチ推論
[cloud] s f t
- a>s; b>s bad; c>s bad 同じ単価
+ a>s 標準の単価; b>f 低い単価; c>t 50% の料金'''),
}
GOALS = {
'2.1': ('みなとアシスタント（試作）の構成', '''
. | s=s3:規程集と商品情報 | e=bedrock:チャンク化と埋め込みモデル#2 | v=opensearch:ベクトルストア
u=users:お客様 | p=agentcore:AgentCore Runtime／スーパーバイザー#6 | b=bedrock:LLM・拡散モデル#1,3 | l=bedrock:モデル評価#4
. | m=agentcore:AgentCore Memory／会話の要約#5 | g=agentcore:AgentCore Gateway／MCP でツールに接続#6 | o=dynamodb:注文データ
[region] *
u>p 質問; s>e 文書; e>v ベクトル; v>b 関連チャンク; p>b 入力トークン; b>l dash 応答を評価; m>p 履歴; p>g; g>o 注文を確認'''),
'2.2': ('先行公開したみなとアシスタントの構成', '''
. | s=s3:料金表と規程#2 | l=bedrock:モデル評価#3 | . | .
u=users:お客様 | a=agentcore:みなとアシスタント#1 | b=bedrock:LLM#1,3 | g=bedrock:Bedrock ガードレール／根拠を確認#2 | h=users:担当者
. | w=cloudwatch:利用のメトリクス | . | q=quick:コンバージョン率と ROI#4 | p=users:社長
[region] a s l b g w q
u>a both 質問と回答; s>a 根拠の資料; a>b 質問と資料; l>b dash モデルを選択; b>g 回答案; g>h dash 返金は承認; a>w; w>q; q>p レポート'''),
'2.3': ('みなとアシスタントの本番の構成', '''
k=kiro:仕様から開発#1 | r=agentcore:AgentCore Runtime／Strands Agents のエージェント#1 | b=bedrock:Standard で推論#2,3 | . | i=iam:モデルの呼び出し権限#2
u=users:お客様 | . | . | t=cloudtrail:API の呼び出しを記録#2 | .
m=users:店長 | q=quick:売上データに質問#1 | s=s3:売上と口コミ | n=bedrock:バッチ推論で集計#3 | .
[cloud] * -k [region] r b q s n t
k>r デプロイ; u>r 質問; r>b Converse; i>b dash 許可; b>t dash 記録; m>q 自然言語; q>s; s>n 夜間'''),
}
def cases(task): a = {'2.1': 1, '2.2': 7, '2.3': 11}[task]; return [F[k][1] for k in range(a, a + {'2.1': 6, '2.2': 4, '2.3': 3}[task])]
def _list(x, y, w, task, fs=21, lh=29, gap=16):
    """番号とケースの題の一覧。題を選ぶと、そのケースに移動する"""
    o = ''
    for n, t in enumerate(cases(task), 1):
        L = figs.wrap(t, w - 50, fs); o += '<a href="#c%s-%d" style="text-decoration:none">' % (task.replace('.', '-'), n) + figs.num(x + 16, y + lh / 2, n, 15)
        for j, l in enumerate(L): o += figs.text(x + 42, y + lh * (j + .74), l, fs)
        o += '</a>'; y += len(L) * lh + gap
    return o, y
def GOAL(task):
    """左に構成図、右に番号とケースの対応表"""
    title, t = GOALS[task]; s = fig(t, title, (1190, 770), C); i = s.index('>')
    s = '<svg x="0" y="0" width="1190" height="770" viewBox="0 0 1190 770">' + s[i + 1:]
    x, w = 1214, 450; o, y = _list(x + 18, 72, w - 36, task, gap=20)
    p = figs.rect(x, 0, w, y - 2, 14, extra=' data-card="1"') + figs.rect(x, 0, w, 52, 14, C, C, 0) + figs.rect(x, 30, w, 22, 0, C, C, 0, '', ' data-deco="1"') + figs.text(x + 18, 36, '図の番号とケースの対応', 23, '#FFFFFF', bold=True)
    return figs.svg(1664, 770, s + p + o, title, 'mech')
def HOW():
    """3 ページ目：タスクごとに、ケースの番号と題を並べる"""
    o = ''; w = 538
    for k, t in enumerate(TASK):
        x = k * (w + 25); o += figs.rect(x, 0, w, 700, 16, extra=' data-card="1"') + figs.rect(x, 0, w, 10, 5, C, C, 0, '', ' data-deco="1"')
        o += figs.text(x + 26, 58, 'タスク ' + t, 22, C, bold=True) + figs.text(x + 26, 98, TASK[t], 30, bold=True) + _list(x + 26, 132, w - 46, t, 22, 30, 15)[0]
        o += figs.rect(x + 20, 606, w - 40, 76, 10, '#EEEDFA', '#EEEDFA', 0) + figs.text(x + 36, 638, '試験での問われ方', 19, C, bold=True) + figs.text(x + 36, 668, ASK[t], 21)
    return figs.svg(1664, 700, o, '分野2 の 3 つのタスクとケースの一覧', 'mech')
