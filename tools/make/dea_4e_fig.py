# -*- coding: utf-8 -*-
"""DEA-C01 タスク 4.5 の構成図（書き方は arch.py の parse）と、ケースの題。MIX は、構成図の下に表を置く「構成と流れ」のページ"""
import re, figs
from arch import fig
from figs import F as Frame, Tbl
COLOR = '#6D28D9'
F = {
1: dict(wrong='UNLOAD したファイルを毎晩渡す', right='Redshift のデータ共有で、別アカウントから最新のテーブルを読む', cmp='''
r=redshift:売上のテーブル | f-=s3:前日分のファイル & d+=tag:データシェア／参照の権限だけ | c=redshift:関連会社の分析
[acct みなと商店のアカウント] r f d [acct 関連会社のアカウント] c
- r>f bad UNLOAD; f>c bad COPY
+ r>d 追加; d>c 最新の値''',
 mech='''
. | a=users:みなと商店の管理者 | b=users:関連会社の管理者
t=redshift:プロデューサー／売上のテーブル | d=tag:データシェア／sales_share | c=redshift:コンシューマー／関連会社の分析
k=kms:保存時の暗号化 | . | m=kms:保存時の暗号化
[acct みなと商店のアカウント] t d k [acct 関連会社のアカウント] c m
t>d 1 スキーマとテーブル; a>d 2 USAGE の付与と承認; b>c 3 関連付け; d>c 4 SELECT; k>t 5 dash; m>c 5 dash'''),
2: dict(wrong='バケットごと別アカウントに複製する', right='Lake Formation で、必要な列だけを別アカウントに共有する', cmp='''
s=s3:本番のデータレイク | c-=s3:複製したバケット & l+=lakeformation:3 列の SELECT を許可 | a=athena:SQL を実行 | u=users:分析チーム
[acct 本番のアカウント] s l [acct 分析のアカウント] c a
- s>c bad 全部の列; c>a bad; u>a
+ s>l ; l>a =3 列だけ; u>a''',
 mech='''
. | i=tag:IAMAllowedPrincipals／共有の前に取り消す | . | .
c=gluecatalog:注文のテーブル | l=lakeformation:3 列の SELECT を許可 | r=ram:リソース共有の招待 | k=gluecatalog:リソースリンク orders_link
s=s3:注文のデータ | . | . | a=athena:SQL を実行
[acct 本番のアカウント] c l r s i [acct 分析のアカウント] k a
i>l 1 dash; c>l ; l>r 2; r>k 3 承認; a>k 4 SELECT; a>s 許可した列だけを読む'''),
3: dict(wrong='個人情報の一覧を手作業で更新する', right='Macie で S3 の個人情報（PII）を自動で検出する', cmp='''
b=s3:300 のバケット | p-=users:担当者への聞き取り & m+=macie:機密データの自動検出 | l-=tag:手作業の一覧／半年前の情報 & f+=tag:検出結果／場所と種類 | u=users:データの管理者
[region] b m
- b>p bad ; p>l bad ; l>u
+ b>m 分析; m>f ; f>u''',
 mech='''
b=s3:300 のバケット | m=macie:機密データの自動検出 | f=tag:検出結果／機密データ・ポリシー
j=s3:個人情報の多いバケット | k=macie:機密データ検出ジョブ | n=eventbridge:検出結果のイベント
i@0.5=tag:データ識別子／マネージド・カスタム | w@1.5=tag:許可リスト／テスト用の番号を除外
[region] * f i w
b>m 1 サンプリング; j>k 2 指定した範囲; m>f 3; k>f 3; f>n ; i>k 4 dash; w>k 4 dash'''),
4: dict(wrong='検出結果を担当者が週に 1 回確認する', right='Macie の検出結果から、LF-Tag で列の権限を自動で絞る', cmp='''
m=macie:検出結果 | e+=eventbridge:重要度 High | f+=lambda:LF-Tag を変更 | l=lakeformation:電話番号の列の権限
. | w-=users:週に 1 回の確認 | . | a=users:分析チーム
[region] m e f l
- m>w bad 最長 1 週間; w>l bad 手作業; a>l bad 読める
+ m>e; e>f; f>l ; a>l x''',
 mech='''
a=users:分析チーム／sensitivity=low を許可 | l=lakeformation:sensitivity=high に変更 | f=lambda:テーブルと列を特定
b=users:お客様対応／sensitivity=high を許可 | g=gluecatalog:電話番号の列 | e=eventbridge:重要度 High のルール
. | . | m=macie:機密データの検出結果
[region] m e f l g
m>e 1; e>f 2; f>l 3 タグを変更; a>l 4 bad 参照を拒否; b>l 許可; l>g dash'''),
5: dict(wrong='手順書で国内リージョンの使用を求める', right='SCP で、国内のリージョン以外の使用を拒否する', cmp='''
u=users:40 のチーム | i=iam:管理者の権限 | t=s3:国内のバケット
p-=tag:手順書／国内だけを使う | o+=orgs:SCP／国内以外を拒否 | x=s3:国外のバケット
[region 東京リージョン] t [region 国外のリージョン] x
- p>u dash; u>i; i>t; i>x bad 作成できる
+ o>i dash; u>i; i>t; o>x x''',
 mech='''
. | n=tag:NotAction／IAM・Route 53 などを除外 | .
. | o=orgs:SCP／国内以外を拒否 | t=s3:国内のバケット
u=users:アカウントの管理者 | i=iam:SCP と IAM ポリシーを評価 | .
. | . | x=s3:国外のバケット
[cloud] n o i t x [region 東京リージョン] t [region 国外のリージョン] x
u>i CreateBucket; i>x 1 bad 明示的な拒否; i>t 2 許可; n>o 3 dash; o>i dash'''),
6: dict(wrong='リクエスト先のリージョンだけを制限する', right='SCP の backup:CopyTargets で、国外へのコピーを拒否する', cmp='''
b=backup:東京のボールト | p-=orgs:SCP／リクエスト先だけを評価 & q+=orgs:SCP／コピー先も評価 | d=backup:大阪のボールト
. | . | x=backup:国外のボールト
[region 東京リージョン] b [region 大阪リージョン] d [region 国外のリージョン] x
- b>p コピー; p>d; p>x bad 国外にもコピー
+ b>q コピー; q>d 許可; q>x x'''),
7: dict(wrong='変更前の設定を担当者の記憶で調べる', right='AWS Config で、リソースの設定変更の履歴を記録する', cmp='''
j=glue:集計のジョブ | g=sg:ルールが変更された | r=redshift:売上の DWH | .
. | k-=tag:コンソール／今の設定だけ & c+=config:設定項目を記録 | . | u=users:データ基盤の担当者
[region] j g r c k
- j>g 接続; g>r x; g>k ; k>u bad 変更前は不明
+ j>g 接続; g>r x; g>c ; c>u 変更前と後''',
 mech='''
g=sg:Redshift の接続を許可 | c=config:設定レコーダー | s=s3:設定履歴を保存 | .
t=cloudtrail:API の呼び出しを記録 | l=tag:リソースタイムライン／変更前と変更後の設定 | . | u=users:データ基盤の担当者
o=config:ほかの 39 アカウント | a=config:アグリゲータ | . | .
[region] g c s t l o a
g>c 1 設定項目; c>s 2; c>l 3; t>l dash 変更した人; l>u; o>a 4 集約; a>u'''),
8: dict(wrong='公開されたバケットを人が見つけて直す', right='AWS Config の自動修復で、公開された S3 バケットを非公開に戻す', cmp='''
i=internet:インターネット | b=s3:公開されたバケット | .
. | u-=users:翌朝に気づいた担当者 & c+=config:マネージドルール | a+=ssm:自動修復
[region] b c a
- i>b bad 誰でも読める; u>b bad =10 時間後に修正
+ i>b x; b>c ; c>a 非準拠; a>b 公開をブロック''',
 mech='''
b=s3:公開されたバケット | . | .
r=config:s3-bucket-public-read-prohibited | a=ssm:Automation／ランブックを実行 | e=role:AutomationAssumeRole
p=config:適合パック | . | .
[cloud] *
b>r 1 設定変更; r>a 2 非準拠; a>b 3 パブリックアクセスをブロック; e>a dash 修復の権限; p>r 4 dash ルールと修復を配布'''),
9: dict(wrong='S3 の保存先のリージョンだけを確認する', right='KMS のキーと Bedrock の推論を国内に限定してデータ主権を守る', cmp='''
s=s3:顧客のデータ | b=bedrock:問い合わせの要約 | x=tag:国外のリージョン／推論とキーのレプリカ
. | k-=kms:マルチリージョンキー & q+=kms:単一リージョンのキー | .
[region 東京リージョン] s b k q
- s>b; b>x bad グローバル推論; k>s dash; k>x bad 複製
+ s>b; b>x x; q>s dash; q>x x'''),
10: dict(wrong='メールで依頼し、管理者が個別に許可する', right='SageMaker Catalog で、データの検索・申請・承認を一元化する', cmp='''
p=users:商品部の分析担当 | m-=tag:メール／所有者を探す & c+=smcatalog:検索と申請 | i-=iam:人ごとのポリシー & l+=lakeformation:プロジェクトに許可 | d=gluecatalog:配送のテーブル
o=users:物流部の所有者 | . | . | .
[region] c i l d
- p>m bad ; m>o bad =3 週間; o>i 依頼; i>d bad
+ p>c 申請; o>c 承認; c>l ; l>d''',
 mech='''
a=users:物流部のプロジェクト／データの所有者 | c=smcatalog:配送のアセット | . | b=users:商品部のプロジェクト／データの利用者
. | l=lakeformation:承認した列と行を許可 | q=athena:SQL を実行 | .
. | d=gluecatalog:配送のテーブル | s=s3:配送のデータ | .
[region] c l q d s
a>c 1 公開; b>c 2 検索と申請; c>l 3 承認後に付与; b>q 4 SELECT; q>l 認可; l>d ; q>s 許可した列だけ'''),
11: dict(wrong='中央のチームが全部門のデータを作る', right='データメッシュで、各部門がデータを所有し、権限を中央で管理する', cmp='''
s=s3:12 部門のデータ | g-=glue:5 人のチームが変換 & l+=lakeformation:カタログと権限 | a=athena:SQL を実行
[acct データを作る部門] s [acct 中央のアカウント] g l [acct データを使う部門] a
- s>g bad 順番待ち 80 件; g>a bad
+ s>l 定義を登録; l>a 権限; a>s 直接読む'''),
12: dict(wrong='データの扱いが担当者の知識に依存する', right='データガバナンスの枠組みで、役割・分類・品質・保存期間を定める', cmp='''
u-=users:詳しい担当者 1 人 & o+=users:データオーナー | c+=smcatalog:定義と分類を登録 | f+=config:ルールの準拠を評価
. | q-=tag:異動で不在／定義と保存期間が不明 | d=gluecatalog:売上のテーブル
[region] c f d
- u>q bad ; q>d bad
+ o>c ; c>d 定義・分類; f>d dash'''),
}
X = {   # 構成図（上）と表（下）を並べるページ：図と高さ
6: ('''
b=backup:東京のボールト | . | d=backup:大阪のボールト
s=s3:売上のバケット | p@1,0.5=orgs:SCP／コピー先と複製の設定を評価 | x=tag:国外へのコピーと複製
[region 東京リージョン] b s [region 大阪リージョン] d [region 国外のリージョン] x
b>p 1 コピー; p>d 2 許可; s>p 3 複製の設定; p>x x''', 380),
9: ('''
. | o=orgs:SCP／国外を拒否 | k=kms:単一リージョンのキー | b=bedrock:リージョン内で推論 | x=tag:グローバル推論
u=users:国内の担当者 | r=role:顧客データの閲覧 | s=s3:顧客のデータ | . | c=s3:複製先のバケット
[region 東京リージョン] k b s [region 大阪リージョン] c [region 国外のリージョン] x
o>r 1 dash; s>b 2; k>s 3; u>r 4; r>s ; s>c 5; b>x x''', 380),
11: ('''
q=gluedq:品質の検査 | t=cloudtrail:アクセスの監査 | .
s=s3:配送のデータ | l=lakeformation:カタログと権限 | a=athena:SQL を実行
[acct プロデューサーのアカウント] s q [acct 中央のアカウント] l t [acct コンシューマーのアカウント] a
s>l 1 定義を登録; l>a 2 権限を共有; a>s 3 データを直接読む; q>s dash; l>t dash''', 430),
12: ('''
a=users:データオーナー | c=smcatalog:分類と用語集 | l=lakeformation:LF-Tag の権限
b=users:データスチュワード | q=gluedq:品質のルール | s=s3:データレイク
d=users:データカストディアン | f=config:ルールの準拠を評価 | .
[region] c q l s f
a>c 1; c>l ; l>s ; b>q 2; q>s ; d>f 3; f>s dash''', 420),
}
GOAL = '''
u=users:部門のデータオーナー#11,12 | c=smcatalog:検索・申請・承認#10 | l=lakeformation:列の権限と LF-Tag#2,4 | . | a=athena:SQL を実行
. | m=macie:PII の検出#3 | s=s3:データレイク | r=redshift:データシェア#1 | q=redshift:売上を参照
. | g=config:変更の記録と自動修復#7,8 | k=kms:単一リージョンのキー#9 | b=backup:東京のボールト | d=backup:大阪のボールト
. | . | . | o=orgs:SCP／リージョンとコピー先を制限#5,6 | x=tag:作成とコピーを拒否
[region 東京リージョン] c l m s g r k b [acct 分析のアカウント] a [acct 関連会社のアカウント] q [region 大阪リージョン] d [region 国外のリージョン] x
u>c 承認; c>l 付与; l>a 許可した列; l>s dash; m>s 分析; g>s dash 評価; k>s dash; r>q 最新の値; k>b dash 暗号化; b>d コピー; o>x x'''
def _place(s, x, y, w, h, vw, vh):
    """fig の <svg> を、大きい図の中の位置に置く"""
    return re.sub(r'^<svg\b[^>]*>', '<svg x="%g" y="%g" width="%g" height="%g" viewBox="0 0 %g %g">' % (x, y, w, h, vw, vh), s)
def MIX(n, title, steps, label, table):
    """構成図（上）と表（下）と、図の流れ（右）。図は X[n]"""
    t, H = X[n]; title = title.replace('**', ''); figs.A[0] = COLOR; s = _place(fig(t, title, (1130, H), COLOR), 0, 0, 1130, H, 1130, H)
    aria = re.search(r'aria-label="([^"]*)"', fig(t, title, (1130, H), COLOR))[1]
    return figs.svg(1664, 720, s + Frame(label, table, color='purple').draw(0, H + 14, 1130, 706 - H) + figs.steps_panel(1154, 0, 510, 720, '図の流れ', steps), title, 'mech')
def goal(): return fig(GOAL, 'データの共有・保護・監視の構成', (1240, 770), COLOR)
