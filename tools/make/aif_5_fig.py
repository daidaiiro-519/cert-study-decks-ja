# -*- coding: utf-8 -*-
"""AIF-C01 分野5 の構成図（書き方は arch.py の parse）。CMP：ケースの比較、TOP：構成と流れの上の図、GOAL：完成図、plan：3 枚目のケースの一覧"""
import html
import figs
from arch import R, compare, fig
C = '#4338CA'
CMP = {
'5.1-1': '''
. | k-=iam:共用の認証情報／bedrock:* を許可 & i+=role:職種ごとのロール／規程だけ許可 | . | g=bedrock:規程のナレッジベース
u=users:アルバイト | a=lambda:社内アシスタント | n-=nat:パブリックエンドポイントへ & v+=endpoint:PrivateLink で接続 | x=bedrock:給与のナレッジベース
[cloud] *
[vpc] a v n
- u>a; k>a dash; a>n; n>g Retrieve; n>x bad 取得
+ u>a; i>a dash; a>v; v>g Retrieve; v>x x 拒否''',
'5.1-2': '''
c+=gluecatalog:所有者と更新日 | l+=smcatalog:データリネージュ | . | .
s=s3:手数料の表 | g=glue:文書を変換 | b=bedrock:ナレッジベース | u=users:税務の担当者
[region] s g b c l
- s>g; g>b; b>u bad 出典のない回答
+ s>g; g>b; s>c dash; g>l dash; b>u 引用つきの回答''',
'5.1-3': '''
. | m+=macie:個人情報を検出 | i+=role:学習ジョブだけに許可 | .
s=s3:問い合わせ記録 | g+=glue:マスキング | d+=s3:処理済みのデータ | t=sagemaker:モデルの学習
[cloud] *
- s>t bad 氏名と電話番号も学習に使う
+ s>m dash スキャン; m>g dash; s>g; g>d; i>d dash; d>t''',
'5.1-4': '''
s=s3:応募書類／隠れた指示を含む | f-=bedrock:Bedrock ガードレール／拒否トピックだけ評価 & g+=bedrock:Bedrock ガードレール／プロンプト攻撃も評価 | b=bedrock:採用アシスタント | u=users:採用の担当者
. | . | l+=cwlogs:入力と出力を記録 | .
[region] s f g b l
- s>f; f>b bad; b>u bad 全員が最高点
+ s>g; g>b; b>l dash; b>u 評価した出力''',
'5.1-5': '''
k=bedrock:ナレッジベース／保証規程 | b=bedrock:回答を生成 | f-=bedrock:Bedrock ガードレール／プロンプト攻撃だけ評価 & g+=bedrock:Bedrock ガードレール／グラウンディング 0.12 | u=users:お客様
. | . | . | h+=users:担当者
[region] k b f g
- k>b 保証は 1 年; b>f; f>u bad 保証は 5 年
+ k>b 保証は 1 年; b>g; g>u x ブロック; g>h 確認を依頼''',
'5.2-1': '''
b=bedrock:AI アシスタント | t+=cloudtrail:API の操作 | . | .
. | w-=tag:スクリーンショット／300 枚を手作業で撮影 | f+=artifact:監査レポート | k=users:監査の担当者
d=s3:学習データ | c+=config:設定の履歴 | . | .
[cloud] *
- b>w bad; d>w bad; w>k bad 撮影した時点だけの証拠
+ b>t; d>c; t>k 操作の履歴; c>k 設定の履歴; f>k''',
'5.2-2': '''
u=users:お客様 | b=bedrock:AI アシスタント | s=s3:会話ログ | n-=tag:ライフサイクルルールなし／5 年前の相談も残る & r+=tag:ライフサイクルルール／90 日後に削除
. | x-=bedrock:グローバル推論 | . | .
[cloud] b s n r x
[region] b s n r
[region 国外のリージョン] x
- u>b; b>s 保存; n>s dash bad; b>x bad 国外で処理
+ u>b; b>s 保存; r>s dash''',
'5.2-3': '''
a=users:公開チャットの利用者 | q+=tag:スコープ 1／機密情報の入力を禁止 | .
b=users:RAG アプリの開発者 | r-=tag:共通のルール 80 項目／2 年間見直しなし & s+=tag:スコープ 3／権限・ガードレール・ログ | x-=tag:ルールを読まない社員／無断での AI の利用 & v+=tag:レビューサイクル／3 か月ごと、研修は毎年
c=users:追加学習の担当者 | w+=tag:スコープ 4／学習データの権利を確認 | .
[none]
- a>r bad; b>r bad; c>r bad; r>x bad
+ a>q; b>s; c>w; q>v; s>v; w>v''',
}
TOP = {  # (高さ, 図)
'5.1-2': (356, '''
c=gluecatalog:場所とスキーマ#1 | l=smcatalog:データリネージュ#2 | m=sagemaker:SageMaker Model Cards／用途・リスク・評価結果#4 | .
s=s3:手数料の表 | g=glue:分割と変換 | k=bedrock:ナレッジベース | u=users:税務の担当者
[cloud] *
s>g; g>k; s>c dash; g>l dash; k>u 3 引用つきの回答; m>k dash'''),
'5.1-3': (330, '''
. | m=macie:個人情報を検出#2 | . | v=tag:バージョニング／変更の履歴を保持#4 | i=role:学習ジョブのロール#3
s=s3:集めたデータ | q=gluedq:ルールで品質を評価 | g=glue:マスキング | d=s3:処理済みのデータ | t=sagemaker:モデルの学習
[cloud] * v
s>q 1; q>g; s>m dash; m>g dash 検出結果; g>d; i>t dash; v>d dash; d>t'''),
'5.1-4': (330, '''
s=s3:応募書類 | g=bedrock:Bedrock ガードレール／入力を評価 | b=bedrock:採用アシスタント／最小権限のロール#2 | o=bedrock:Bedrock ガードレール／出力を評価 | u=users:採用の担当者
. | . | l=cwlogs:プロンプトと応答#4 | . | .
[cloud] *
s>g 1; g>b; b>o 3; o>u; b>l dash'''),
'5.1-5': (330, '''
k=bedrock:ナレッジベース／保証規程 | b=bedrock:回答を生成 | v=lambda:保証年数を照合 | g=bedrock:Bedrock ガードレール／スコアを計算 | u=users:お客様
. | . | d=dynamodb:商品マスター | . | h=users:担当者
[cloud] *
k>b 1; b>v 2; d>v dash; v>g 3; g>u 0.75 以上; g>h 0.75 未満'''),
'5.2-1': (384, '''
b=bedrock:AI アシスタント | t=cloudtrail#1 | f=artifact:監査レポート#4 | . | .
d=s3:学習データ | c=config#2 | . | k=users:監査の担当者 | q=users:取引先
e=ecr:コンテナイメージ | i=inspector:脆弱性#3 | a=trustedadvisor:Trusted Advisor／推奨事項#5 | . | .
[cloud] *
b>t; d>c; e>i; t>k; c>k; i>k; f>k; a>k; k>q 証拠を提出'''),
'5.2-2': (364, '''
u=users:お客様 | b=bedrock:東京リージョンで推論 | s=s3:会話ログ | i=s3ia:30 日後に移行 | x=tag:有効期限／90 日で削除
. | n=cwlogs:保持期間 30 日#2 | a=cloudwatch:件数の急増を通知#7 | . | .
[cloud] * x
u>b 1; b>n dash; n>a dash; b>s 保存; s>i 3; i>x 4'''),
}
GOAL = {
'5.1': '''
. | i=role:職種ごとの権限#1 | . | n=cwlogs:入力と出力を記録#4 | .
u=users:社員とお客様 | a=lambda:アシスタント | e=endpoint:PrivateLink で接続#1 | g=bedrock:Bedrock ガードレール／攻撃と根拠を評価#4,5 | b=bedrock:基盤モデル
. | m=macie:個人情報を検出#3 | l=smcatalog:データリネージュ#2 | . | k=bedrock:ナレッジベース／引用を返す#2
. | s=s3:元の文書 | t=glue:品質の評価とマスキング#3 | p=s3:処理済みの文書 | .
[cloud] *
[vpc] a e
u>a; i>a dash; a>e; e>g ; g>b ; k>b 検索結果; g>n dash; s>m dash; s>t; t>l dash; t>p; p>k 同期''',
'5.2': '''
. | . | l=s3:会話ログ／90 日で削除#2 | . | .
u=users:社員とお客様 | b=bedrock:AI アシスタント | t=cloudtrail:API の操作#1 | . | .
p=tag:AI 利用ポリシー／5 つのスコープ別#3 | d=s3:学習データ | c=config:設定の履歴#1 | k=users:監査の担当者 | q=users:取引先
v=users:開発者 | e=ecr:コンテナイメージ | i=inspector:脆弱性#1 | . | .
. | . | r=artifact:AWS の監査レポート#1 | . | .
[cloud] *
p>u dash; p>v dash; u>b ; b>l ; b>t; d>c; v>e ; e>i; t>k; c>k; i>k; r>k; k>q 証拠を提出''',
}
def cmp(id, need, wrong, right): return compare(CMP[id], need, wrong, right, C)
def mix(id, title, rows, steps, panel='図と表の番号'):
    """上に公式の書き方の構成図、下に表、右に番号の説明"""
    h, t = TOP[id]; title = title.replace('**', ''); b, say = fig(t, title, (1106, h - 20), C, inner=True)
    o = R(0, 0, 1130, h, 14, '#FFFFFF', '#D0D7DE', 1.5, ' data-frame="1"') + '<g transform="translate(12 10)">%s</g>' % b + figs.stack(rows, 0, h + 16, 1130, 704 - h)
    return figs.svg(1664, 720, o + figs.steps_panel(1154, 0, 510, 720, panel, steps), say, 'mech')
def goal(task, title, names):
    """左に完成図、右に番号とケースの対応表（題を選ぶと、そのケースに移動する）"""
    b, say = fig(GOAL[task], title, (1160, 746), C, inner=True); o = R(0, 0, 1184, 770, 16, '#FFFFFF', '#D0D7DE', 1.5, ' data-frame="1"') + '<g transform="translate(12 12)">%s</g>' % b
    x, y, w = 1208, 0, 456; o += R(x, y, w, 770, 14, '#FFFFFF', '#D0D7DE', 1.5, ' data-card="1"') + R(x, y, w, 52, 14, C, C) + R(x, y + 30, w, 22, 0, C, C, 0, ' data-deco="1"') + figs.text(x + 20, y + 36, '番号とケースの対応', 24, '#FFFFFF', bold=True)
    R_ = [figs.wrap(s, w - 86, 24) for s in names]; gap = min(56, (770 - 90 - sum(len(r) * 34 for r in R_)) / len(R_)); yy = y + 74
    for i, r in enumerate(R_):
        o += '<a href="#c%s-%d">' % (task.replace('.', '-'), i + 1) + figs.num(x + 34, yy + 17, i + 1, 16) + ''.join(figs.text(x + 64, yy + 25 + j * 34, l, 24).replace('<text ', '<text data-fit="386" ') for j, l in enumerate(r)) + '</a>'; yy += len(r) * 34 + gap
    return figs.svg(1664, 770, o, say, 'carded newfig')
def plan(rows, titles):
    """3 枚目：ケースのまとまり。rows = [(見出し, [ケースの番号…])…]"""
    e = lambda t: html.escape(t, quote=False)
    return '<div class="plan n%d">%s</div>' % (len(rows), ''.join('<div><h3>%s</h3><ol class="numlist">%s</ol></div>' % (e(h), ''.join(
        '<li><a href="#c%s"><b style="padding:0 10px">%s</b><span>%s</span></a></li>' % (i.replace('.', '-'), i, e(titles[i])) for i in r)) for h, r in rows))
