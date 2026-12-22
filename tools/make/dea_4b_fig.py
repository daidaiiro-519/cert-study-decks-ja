# -*- coding: utf-8 -*-
"""DEA-C01 タスク 4.2 の構成図（書き方は arch.py の parse）と、ケースの題"""
F = {
1: dict(wrong='AmazonS3FullAccess を付ける', right='カスタマー管理ポリシーで S3 の権限を絞る', cmp='''
. | p-=iam:AmazonS3FullAccess／AWS 管理ポリシー | q+=iam:カスタマー管理ポリシー／読み取りだけ | x=s3:給与のバケット
u=users:分析の担当者 | . | . | s=s3:売上のバケット
[region] s x
- p>u dash 付ける; u>s bad 読み書きと削除; u>x bad 読めてしまう
+ q>u dash 付ける; u>s reports/ を読む; u>x x''',
 mech='''
. | p=tag:カスタマー管理ポリシー／Allow s3:GetObject | d=tag:別のポリシー／Deny
u=users:分析の担当者 | i=iam:リクエストを評価 | s=s3:reports/ の売上
. | . | x=s3:給与のバケット
[region] s x
u>i 1 GetObject; p>i 2 dash; i>s 3 許可; i>x 4 x 暗黙の拒否; d>i 5 dash 明示的な拒否'''),
2: dict(wrong='使う操作を推測して s3:* を許す', right='Access Analyzer で使用した操作だけに絞る', cmp='''
t+=cloudtrail:操作の記録 | a+=iam:Access Analyzer／ポリシーを生成 | .
g=glue:夜間の集計ジョブ | r=role:ジョブのロール | s=s3:売上のデータ
[cloud] *
- g>r 引き受ける; r>s bad s3:* を許可
+ g>r 引き受ける; g>t dash 記録; t>a 90 日分; a>r 使った操作; r>s 必要な操作''',
 mech='''
g=glue:夜間の集計ジョブ | t=cloudtrail:証跡 | b=s3:証跡のログ
. | a=iam:IAM Access Analyzer／ポリシーの生成 | n=tag:ひな形に出ない操作／iam:PassRole、データイベント
. | p=tag:カスタマー管理ポリシー／不足を足して確認 | r=role:ジョブのロール
[cloud] * n p
g>t 1 API の呼び出し; t>b ; b>a 2 最大 90 日分; a>p 3 ひな形; n>p 4 dash 自分で足す; p>r 付ける'''),
3: dict(wrong='パスワードを平文のパラメータに置く', right='Secrets Manager で DB のパスワードを管理する', cmp='''
g=glue:売上の集計ジョブ | p-=ssm:Parameter Store／String 型（平文） | m+=secrets:認証情報を自動で更新 | d=redshift:売上の DW
. | . | k+=kms:暗号化のキー
[region] *
- g>p bad 読む; g>d 同じパスワードで接続
+ g>m GetSecretValue; m>k dash; m>d; g>d 接続''',
 mech='''
r=role:ジョブの実行ロール | k=kms:シークレットの暗号化 | .
g=glue:売上の集計ジョブ | m=secrets:minato/redshift/etl | l=lambda:ローテーション関数
. | d=redshift:売上の DW | .
[cloud] *
g>m 1 GetSecretValue; m>k 2 復号; m>l 3 30 日ごと; l>d 新しいパスワード; g>d 接続; r>g 4 dash 権限'''),
4: dict(wrong='設定の値も Secrets Manager に置く', right='Parameter Store で設定の値を階層で管理する', cmp='''
g=glue:売上の集計ジョブ | m-=secrets:200 個すべて | p+=ssm:Parameter Store／設定 198 個 | s+=secrets:パスワード 2 個
[region] *
- g>m bad 個数の分だけ課金
+ g>p /prod/etl を読む; g>s 認証情報'''),
5: dict(wrong='担当者 1 人ずつに GRANT する', right='Redshift のロールで権限をまとめて付与する', cmp='''
u=users:分析の担当者 20 人 | g-=tag:GRANT を 60 回／人 × テーブル | r+=tag:DB ロール sales_ro／SELECT をまとめる | d=redshift:売上のスキーマ
[region] d
- u>g bad; g>d bad 外し忘れ
+ u>r GRANT ROLE; r>d SELECT'''),
6: dict(wrong='店ごとにテーブルをコピーする', right='Redshift の行レベルセキュリティで行を絞る', cmp='''
. | e-=glue:毎晩の複製 | p+=tag:RLS ポリシー／店のコードで判定
u=users:3 人の店長 | c-=redshift:店ごとのテーブル 3 つ | d=redshift:売上のテーブル
[region] d c e
- u>c bad; d>e bad; e>c bad
+ u>d 同じ SQL; p>d dash 自分の店の行だけ'''),
7: dict(wrong='バケットポリシーでテーブルを守る', right='Lake Formation でテーブルと列の権限を管理する', cmp='''
. | l+=lakeformation:SELECT を 3 列に許可 | b-=tag:バケットポリシー／パスで許可
u=users:分析の担当者 | a=athena:SQL を実行 | s=s3:顧客のテーブル
[region] a l s
- u>a; a>s bad 電話番号も読める; b>s dash
+ u>a; a>l 認可; a>s 許可した列だけ''',
 mech='''
. | c=gluecatalog:顧客のテーブルの定義 | .
u=users:分析の担当者 | a=athena:SQL を実行 | s=s3:登録した場所のデータ
. | l=lakeformation:テーブルと列の許可 | r=role:登録用の IAM ロール
[cloud] *
u>a 1 SELECT; a>c 定義; a>l 2 GetDataAccess; l>a 3 一時的な認証情報; a>s 4 許可した列; r>l dash 場所の登録'''),
8: dict(wrong='IAMAllowedPrincipals の許可を残す', right='Lake Formation の既定の許可を取り消す', cmp='''
. | c=lakeformation:給与のテーブルの許可 | t-=tag:IAMAllowedPrincipals／Super | v+=tag:経理のロール／SELECT だけ
u=users:許可のない担当者 | a=athena:SQL を実行 | s=s3:給与のデータ
[cloud] * t v
- u>a; a>c 認可; t>c dash bad; a>s bad 読めてしまう
+ u>a; a>c 認可; a>s x 拒否; v>c dash'''),
9: dict(wrong='相手ごとに加工したテーブルを書き出す', right='Lake Formation のデータフィルターで行と列を絞る', cmp='''
. | g-=glue:毎晩の加工 | l+=lakeformation:データフィルター／港店の行、電話番号を除く
s=s3:顧客のテーブル | c-=s3:渡す用のコピー | a=athena:SQL を実行 | u=users:分析会社
[region] s g c a l
- s>g; g>c bad; c>a; a>u
+ s>a 絞った行と列; l>a dash; a>u'''),
10: dict(wrong='全ジョブが同じロールを使う', right='EMR のランタイムロールでジョブごとに権限を分ける', cmp='''
u=users:商品チーム | e=emr:1 つのクラスター | p=s3:商品のテーブル
. | r-=role:共通のインスタンスプロファイル | q+=role:商品チームのランタイムロール | k=s3:給与のテーブル
[cloud] *
- u>e ステップ; r>e dash bad; e>p; e>k bad 読めてしまう
+ u>e ロールを指定; q>e dash; e>p; e>k x 拒否'''),
11: dict(wrong='テーブルを 1 つずつ許可する', right='LF-Tag で増え続けるテーブルをまとめて許可する', cmp='''
n=gluecatalog:120 個のテーブル | l=lakeformation:許可 | u=users:8 つのチーム
. | w-=tag:テーブル名で許可／120 × 8 回 | t+=tag:LF-Tag 部門=販売／SELECT は 1 回
[region] n l
- n>l; w>l dash bad 毎週付け直す; l>u
+ n>l タグを引き継ぐ; t>l dash; l>u'''),
12: dict(wrong='案件ごとにロールとポリシーを作る', right='ABAC で案件が増えても同じ IAM ポリシーを使う', cmp='''
. | r-=role:案件ごとのロール 15 個 | p+=iam:共通のポリシー 1 つ／タグが一致したら許可
u=users:担当者／project=tea | . | s=secrets:案件のシークレット／project=tea
[region] s
- u>r bad 引き受ける; r>s bad ARN を毎回追記
+ p>u dash; u>s GetSecretValue''',
 mech='''
. | p=iam:共通のポリシー／PrincipalTag = ResourceTag | .
u=users:担当者／project=tea | m=secrets:Secrets Manager／リクエストを評価 | s=tag:minato/tea/api／project=tea
. | . | x=tag:minato/coffee/api／project=coffee
[region] m
u>m 1 GetSecretValue; p>m 2 dash; m>s 3 許可; m>x 4 x 拒否'''),
}
M = {
4: '''
d=role:開発のジョブ | m=ssm:Parameter Store／/dev と /prod の階層 | k=kms:SecureString を暗号化
p=role:本番のジョブ | n=tag:スタンダードの層／4 KB まで、追加料金なし | .
[cloud] * n
d>m 1 /dev/etl だけ; p>m 2 /prod/etl だけ; m>k 3 復号; n>m 4 dash''',
5: '''
a=users:分析の担当者 | r=role:sales_ro／閲覧用の DB ロール | t=redshift:売上のスキーマ
b=users:取り込みの担当者 | w=role:sales_rw／書き込み用の DB ロール | .
[cloud] r t w
r>a 1 GRANT ROLE; r>w 2 権限を引き継ぐ; w>b 3 GRANT ROLE; r>t 4 USAGE と SELECT; w>t INSERT・UPDATE''',
6: '''
a=users:港店の店長 | p=tag:RLS ポリシー／店のコード＝港 | c=users:sys:secadmin のロール
k=users:経理（ポリシーなし） | t=redshift:RLS を ON にした売上の表 | .
h=users:本部の担当者 | . | .
[region] t
a>p 1 SELECT; p>t 2 港店の行だけ; k>t 3 x 0 行; c>p 4 dash 作成と付与; h>t 5 IGNORE RLS で全店''',
8: '''
u=users:IAM だけの担当者 | c=gluecatalog:給与のテーブル | g=tag:IAMAllowedPrincipals／Super
. | l=lakeformation:許可を個別に管理 | s=s3:給与のデータ
. | j=glue:夜間のジョブ | n=tag:Data Catalog の設定／新しい表の既定の許可
[region] c j l s g n
g>c 1 dash 既定の許可; l>j 2 先に許可; u>c 3 x 取り消し後は拒否; n>l 4 dash 既定を外す; c>l 認可; l>s 許可した列''',
9: '''
. | f=lakeformation:データフィルター／港店の行、電話番号を除く | n=tag:許可は SELECT だけ
u=users:分析会社のロール | a=athena:許可した行と列を返す | s=s3:顧客のテーブル
. | e=emr:同じ許可で絞る | .
[region] f a s e n
u>a 1 SELECT *; f>a 2 dash 行と列を絞る; a>s ; f>n 4 dash; e>s 3 どこから読んでも同じ''',
10: '''
a=users:商品チーム | r=role:ProductRole／ランタイムロール | s=s3:商品のテーブル
c=tag:セキュリティ設定／ランタイムロールを有効 | e=emr:チームで共有するクラスター | .
b=users:経理チーム | q=role:FinanceRole／ランタイムロール | t=s3:給与のテーブル
[cloud] r s e q t
a>r 1 ロールを指定; b>q 1 ロールを指定; e>r 2 引き受ける; e>q 2 引き受ける; r>s 3 読める; q>t 3 読める; c>e 4 dash''',
11: '''
d=gluecatalog:販売のデータベース／部門=販売、機密=低い | t=gluecatalog:注文のテーブル／タグを引き継ぐ | c=tag:電話番号の列／機密=高い
. | l=lakeformation:LF-Tag で判定 | .
. | u=users:販売チームのロール | .
[region] d t l
d>t 1 引き継ぐ; t>c 2 上書き; l>t 4 電話番号以外を許可; u>l 3 部門=販売 かつ 機密=低い''',
}
for _k, _v in M.items(): F[_k]['mech'] = _v
GOAL = '''
u=users:分析の担当者 | i=iam:カスタマー管理ポリシー#1 | a=athena:SQL を実行 | l=lakeformation:テーブル・行・列・タグの許可#7,8,9,11 | s=s3:売上のデータレイク
. | g=glue:Access Analyzer で絞ったロール#2 | c=secrets:DB の認証情報#3 | w=redshift:ロールと行レベルの権限#5,6 | .
v=users:案件の担当者 | t=iam:ABAC のポリシー#12 | m=ssm:Parameter Store／設定の値#4 | e=emr:ランタイムロール#10 | .
[cloud] *
[region] a l s c w m e
u>i SELECT; i>a 許可; a>l ; l>s 許可した行と列; g>c 認証情報; c>w 接続; g>m 設定を読む; v>t ; t>c タグが一致; e>s ランタイムロールで読む'''
