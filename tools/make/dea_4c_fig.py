# -*- coding: utf-8 -*-
"""DEA-C01 タスク 4.3 の構成図（書き方は arch.py の parse）と、ケースの題"""
F = {
1: dict(wrong='既定の SSE-S3 のまま保存する', right='カスタマーマネージドキーで S3 の復号を制御する', cmp='''
. | . | p+=tag:キーポリシー／ロールを限定 | .
u=users:分析の担当者 | s=s3:売上のデータ | m-=tag:S3 マネージドキー／権限を設定できない & k+=kms:KMS キー | t+=cloudtrail:復号の記録
[region] * m p
- u>s GetObject; s>m bad 記録なし
+ u>s GetObject; s>k 復号; p>k dash; k>t''',
 mech='''
. | . | p=tag:キーポリシー／復号できるロールを指定 | .
u=users:分析の担当者 | s=s3:売上のデータ（SSE-KMS） | k=kms:カスタマーマネージドキー | t=cloudtrail:Decrypt のイベント
. | i=tag:IAM ポリシー／s3:GetObject と kms:Decrypt | . | .
[cloud] * p i [region] * p
u>s 1 GetObject; i>s 1 dash 評価; s>k 2 Decrypt; k>t 3 記録; p>k 4 dash'''),
2: dict(wrong='オブジェクトごとに KMS を呼び出す', right='S3 バケットキーで KMS のリクエスト料金を減らす', cmp='''
. | b+=tag:S3 バケットキー／一定期間だけ再利用 | .
a=athena:数百万のファイルを読む | s=s3:売上のデータ（SSE-KMS） | k=kms:カスタマーマネージドキー
[region] * b
- a>s GET; s>k bad 毎回 Decrypt
+ a>s GET; b>s dash; s>k 要求を削減''',
 mech='''
a=athena:売上を読み取る | b=tag:バケットレベルのキー／S3 が一定期間だけ保持 | .
g=glue:売上を書き込む | s=s3:S3 バケットキーを有効化 | k=kms:カスタマーマネージドキー
. | o=tag:有効にする前のオブジェクト／CopyObject で適用 | t=cloudtrail:バケットの ARN で記録
[region] * b o
g>s 1 PUT; a>s 1 GET; s>k 2 キーを要求; b>s 3 dash データキーを生成; k>t 4; o>s 5 dash'''),
3: dict(wrong='毎年、新しい KMS キーを作り直す', right='KMS の自動ローテーションでキーを毎年更新する', cmp='''
u=users:セキュリティ担当者 | r+=tag:自動ローテーション／365 日ごと & n-=tag:手動ローテーション／毎年キーを作成 | k=kms:売上のキー
. | g=glue:12 の ETL ジョブ | s=s3:売上のデータ
[region] * r n
- u>n; n>k bad キー ID が変わる; u>g bad 設定を変更; g>s; s>k SSE-KMS
+ u>r 有効化; r>k キー ID は同じ; g>s; s>k SSE-KMS''',
 mech='''
e=tag:自動ローテーション／既定は 365 日ごと | k=kms:KMS キー sales（ID は不変） | n=tag:現在のキーマテリアル／新しい暗号化に使う
x=tag:非対称キー・HMAC キー／自動ローテーションの対象外 | s=s3:去年と今年のデータ | o=tag:以前のキーマテリアル／KMS が保持
[region] * e n x o
e>k 1 有効化; k>n 1 dash 毎年生成; s>k 2 Decrypt; k>o 2 dash 去年のデータ; x>e x ③対象外'''),
4: dict(wrong='S3 への出力だけを暗号化する', right='Glue のセキュリティ設定でログとブックマークも暗号化', cmp='''
. | . | l=cwlogs:ジョブのログ
c+=tag:セキュリティ設定／KMS キーを指定 | g=glue:12 の ETL ジョブ | s=s3:ジョブの出力
. | . | b=s3:ジョブのブックマーク
[region] * c
- g>l bad キーの指定なし; g>s SSE-KMS; g>b bad キーの指定なし
+ c>g dash; g>l SSE-KMS; g>s SSE-KMS; g>b CSE-KMS''',
 mech='''
c=tag:セキュリティ設定／minato-etl-sec | r=role:ジョブのロール | l=cwlogs:ログ（SSE-KMS）
. | g=glue:売上の ETL ジョブ | s=s3:出力（SSE-KMS）
k=kms:カスタマーマネージドキー | v=endpoint:KMS への接続 | b=s3:ブックマーク（CSE-KMS）
[region] * c [vpc] v
c>g 1 dash 適用; c>k 2 dash キーを指定; g>l 3; g>s 3; g>b 3; r>g 4 dash 権限; g>v 5; v>k'''),
5: dict(wrong='新しいクラスターにデータを移行する', right='Redshift クラスターの変更で KMS の暗号化を有効にする', cmp='''
a=users:管理者 | o=redshift:暗号化なしのクラスター & | b-=s3:UNLOAD したファイル & k+=kms:カスタマーマネージドキー
c=users:BI の利用者 | . | n-=redshift:新しいクラスター
[region] *
- a>o; o>b bad UNLOAD; b>n bad COPY; c>n bad 接続先を変更
+ a>o 設定を変更; o>k 暗号化; c>o 接続先は同じ''',
 mech='''
. | . | c=users:BI の利用者 | . | .
a=users:管理者 | . | o=redshift:変更前のクラスター | n=redshift:暗号化したクラスター | k=kms:カスタマーマネージドキー
. | w=glue:書き込みのジョブ | . | s=s3:スナップショット／暗号化される | .
[region] *
a>o 1 設定を変更; o>n 1 自動で移行; n>k 暗号化; c>o 2 SELECT; w>o x ③書き込み不可; n>s 4'''),
6: dict(wrong='バケットポリシーだけで許可する', right='キーポリシーで別アカウントに kms:Decrypt を許可する', cmp='''
. | q-=tag:キーポリシー／自社のロールだけ & p+=tag:キーポリシー／分析会社に Decrypt | k=kms:カスタマーマネージドキー
r=role:分析会社のロール | . | s=s3:売上のデータ（SSE-KMS）
[acct 分析会社のアカウント] r [acct みなと商店のアカウント] k s q p
- r>s GetObject; s>k x Decrypt; q>k dash
+ r>s GetObject; s>k Decrypt; p>k dash''',
 mech='''
i=tag:IAM ポリシー／GetObject と Decrypt | b=tag:バケットポリシー／s3:GetObject を許可 | q=tag:キーポリシー／kms:Decrypt を許可
r=role:分析会社のロール | s=s3:売上のデータ（SSE-KMS） | k=kms:カスタマーマネージドキー
. | . | m=kms:AWS マネージドキー aws/s3
[acct 分析会社のアカウント] r i [acct みなと商店のアカウント] s k m b q
b>s 1 dash; q>k 2 dash; i>r 3 dash; r>s GetObject; s>k Decrypt; r>m x ④使えない'''),
7: dict(wrong='スナップショットだけを共有する', right='スナップショットと KMS キーを別アカウントに共有する', cmp='''
p+=tag:キーポリシー／検証用に Decrypt | k=kms:カスタマーマネージドキー | .
c=redshift:本番のクラスター | s=s3:スナップショット／暗号化済み | v=redshift:検証用のクラスター
[acct 本番のアカウント] c k s p [acct 検証用のアカウント] v
- c>s; k>s dash; s>v x 復元できない
+ c>s; k>s dash; p>k dash 許可; s>v 復元''',
 mech='''
c=redshift:本番のクラスター | k=kms:カスタマーマネージドキー | p=tag:キーポリシー／検証用に kms:Decrypt | .
a=s3:自動スナップショット／共有できない | s=s3:手動スナップショット／共有できる | t=tag:アクセス許可／検証用のアカウント ID | v=redshift:検証用のクラスター
[acct 本番のアカウント] c k s a p t [acct 検証用のアカウント] v
p>k 1 dash; t>s 2 dash; s>v 3 復元; a>s 4 コピー; c>a; k>s dash 暗号化'''),
8: dict(wrong='HTTP と SSL なしの接続も受け付ける', right='SecureTransport と require_ssl で TLS を必須にする', cmp='''
u=client:古い集計ツール | p+=tag:バケットポリシー／HTTP を拒否 | s=s3:売上のデータ
v=users:分析の担当者 | q+=tag:require_ssl = true／パラメータグループ | r=redshift:売上の DWH
[region] s r p q
- u>s bad HTTP（平文）; v>r bad SSL なし
+ u>p HTTP; p>s x 拒否; v>q SSL; q>r''',
 mech='''
u=client:古い集計ツール | p=tag:バケットポリシー／SecureTransport = false を Deny | s=s3:売上のデータ
v=users:分析の担当者 | q=tag:パラメータグループ／require_ssl = true | r=redshift:売上の DWH
. | c=tag:Glue の接続／SSL 接続が必要 | g=glue:取り込みのジョブ
o=onprem:本社の注文 DB | . | .
[region] g s r p q c
u>p 1 HTTP; p>s x ②拒否; v>q 3 SSL; q>r; g>c 4 SSL; c>o'''),
9: dict(wrong='S3 が受信してから暗号化する', right='S3 Encryption Client で送信する前に暗号化する', cmp='''
. | e+=tag:S3 Encryption Client／アプリの中で暗号化 | k=kms:カスタマーマネージドキー
a=client:決済アプリ | . | s=s3:取引のデータ
[region] s k
- a>s bad 平文を TLS で送信; s>k SSE-KMS
+ k>e データキー; e>a dash; a>s 暗号文を送信''',
 mech='''
a=client:決済アプリ／S3 Encryption Client | k=kms:カスタマーマネージドキー | r=client:照合アプリ／S3 Encryption Client
. | s=s3:暗号文と暗号化されたデータキー | .
. | q=athena:クエリ | .
[region] s k q
k>a 1 データキー; a>s 2 暗号文を PUT; s>r 3 GET; k>r 3 Decrypt; s>q x ④復号しない'''),
10: dict(wrong='マスクしたテーブルを部署ごとに複製する', right='Redshift の動的データマスキングでロール別に表示する', cmp='''
. | g-=glue:毎晩のマスク処理 | p+=tag:マスキングポリシー／下 4 桁だけ表示
u=users:コールセンター | m-=redshift:マスクした複製 | t=redshift:顧客のテーブル
[region] * p
- u>m bad 翌日まで古い; t>g bad 全件; g>m bad
+ u>t 同じ SELECT; p>t dash ロールで判定''',
 mech='''
r=tag:行レベルセキュリティ／先に行を絞る | a=tag:mask_last4／優先度 10 | x=users:コールセンター／XXXX-XXXX-XXXX-4242
t=redshift:顧客のテーブル／全桁のまま保存 | b=tag:mask_none／優先度 20 | y=users:経理／4000-1234-5678-4242
. | c=tag:mask_full／PUBLIC、優先度 0 | z=users:そのほか／XXXX-XXXX-XXXX-XXXX
[region] t r a b c
t>a,b,c 1 全桁の値; a>x 2 call_center; b>y 2 finance; c>z 3; r>t 4 dash'''),
11: dict(wrong='個人情報を含むまま取り込む', right='Glue の Detect PII で個人情報を検出してマスクする', cmp='''
. | d+=tag:Detect PII／電話番号とメール | .
s=s3:問い合わせの原文 | g=glue:取り込みのジョブ | t=s3:分析用のデータ | a=athena:クエリ
[region] * d
- s>g; g>t bad 電話番号も保存; t>a
+ s>g; d>g dash; g>t マスク済み; t>a''',
 mech='''
. | c=tag:Detect PII in each cell／すべての行をスキャン | f=tag:Detect fields containing PII／サンプルの行をスキャン
s=s3:原文（閲覧者を制限） | g=glue:取り込みのジョブ | t=s3:マスク済みのデータ
. | r=tag:検出後の処理／置換・一部マスク・SHA-256 | a=athena:分析のクエリ
[region] * c f r
s>g 1; g>t 2 *******に置換; c>g 3 dash; f>g 3 dash; r>g 4 dash; t>a'''),
12: dict(wrong='電話番号をキーなしの SHA-256 でハッシュする', right='DataBrew の HMAC で電話番号をキー付きハッシュにする', cmp='''
. | k+=secrets:HMAC のキー | h-=tag:総当たりで照合／全番号の SHA-256 | .
t=s3:来店と購入のテーブル | d=databrew:電話番号を変換 | o=s3:提供用のテーブル | u=users:広告会社
[region] t d o k h
- t>d; d>o SHA-256; o>u; h>u bad 復元できる
+ t>d; k>d; d>o HMAC; o>u 照合できる''',
 mech='''
a=s3:来店のテーブル | k=secrets:HMAC のキー | . | .
b=s3:購入のテーブル | d=databrew:HMAC_SHA256 | o=s3:提供用のテーブル | u=users:広告会社
. | e=tag:確定的暗号化／キーで元の値に戻せる | n=tag:匿名化／列の削除・年代への一般化 | .
[region] * e n
a>d 1; b>d 1; k>d 1; d>o 2 同じ値; o>u 2 照合; e>d 3 dash; n>o 4 dash'''),
}
GOAL = '''
c=users:コールセンター | . | r=redshift:KMS の暗号化とマスキング#5,10 | v=redshift:検証用のクラスター#7
q=users:広告会社 | d=databrew:キー付きハッシュ#12 | s=s3:データレイク（SSE-KMS）#2,8 | p=role:分析会社のロール#6
a=client:決済アプリ／送信前に暗号化#9 | k=kms:カスタマーマネージドキー#1,3 | g=glue:PII の検出とセキュリティ設定#4,11 | .
. | . | b=s3:問い合わせの原文 | .
[acct みなと商店のアカウント] k b g s r d [region] k b g s r d [acct 検証用のアカウント] v [acct 分析会社のアカウント] p
r>c 下 4 桁だけ; s>r COPY; r>v 復元; s>d; d>q HMAC; s>p Decrypt を許可; a>s ; g>s マスク済み; b>g; g>k dash'''
