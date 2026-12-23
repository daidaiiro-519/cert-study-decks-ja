# -*- coding: utf-8 -*-
"""DEA-C01 タスク 4.4 の構成図（書き方は arch.py の parse）。
F[ケースの番号] = dict(cmp=比較の図, mech=構成と流れの図[, h=図の高さ, tbl=(題, 表)])。tbl があるケースは、図の下に比較の表を置く。
完成図は tools/detail/src/dea-4d.txt の「g 5」の図をそのまま使う（図を 2 か所に書かない）。"""
import os, re
import figs
from arch import fig, ArchError
from figs import F as Zone, Tbl
HERE = os.path.dirname(os.path.abspath(__file__))
F = {
1: dict(cmp='''
o=orgs:40 個のアカウント | h-=cloudtrail:イベント履歴／過去 90 日間 & t+=cloudtrail:組織の証跡／全リージョン | n-=tag:去年の 6 月の操作／表示されない & s+=s3:ログのバケット
. | u=users:監査の担当者 | .
[cloud] *
[acct ログアーカイブ] s
- o>h 管理イベント; u>h アカウントごとに検索; h>n bad
+ o>t API の記録; t>s 配信; u>s 去年の 6 月を検索''',
 mech='''
a=orgs:40 個のアカウント | t=cloudtrail:組織の証跡／全リージョン | s=s3:JSON のログファイル
. | p=tag:メンバーアカウントの権限／証跡の表示だけ | u=users:監査の担当者
[acct 管理アカウント] t [acct ログアーカイブアカウント] s
a>t 1 API の呼び出し; t>s 2 約 5 分で配信; p>t 3 dash 変更と削除は不可; u>s 検索''',
 h=430, tbl=('④ イベント履歴と証跡の違い', Tbl(('比べる点', 'イベント履歴', '証跡'), ('保持期間', '過去 90 日間', 'S3 に保存している間'), ('記録するイベント', '管理イベントだけ', '管理イベント、データイベント、Insights など'), ('範囲', '1 つのアカウントの 1 つのリージョン', '組織の全アカウント・全リージョンに設定できる'), hi=(0,), w0=[.8, 1.2, 1.6]))),
2: dict(cmp='''
u=users:経理の担当者 | s=s3:給与のバケット | t=cloudtrail:組織の証跡 | l=s3:ログのバケット
. | . | c-=tag:既定の設定／管理イベントだけ & d+=tag:データイベント／読み取りを有効 | .
[region] s t l c d
- u>s GetObject; s>t x; c>t dash; t>l
+ u>s GetObject; s>t 記録; d>t dash; t>l''',
 mech='''
a=users:管理者 | b=s3:給与のバケットの設定 | t=cloudtrail:組織の証跡 | l=s3:ログのバケット
c=users:経理の担当者 | o=s3:給与のファイル | e=tag:高度なイベントセレクター／給与のバケット、読み取り | q=athena:GetObject を検索
[region] b o t l q e
a>b PutBucketPolicy; b>t 1 管理イベント; c>o GetObject; o>t 2 データイベント; e>t 3 dash; t>l 配信; q>l 4''',
 h=430, tbl=('管理イベントとデータイベントの例', Tbl(('サービス', '管理イベント（既定で記録）', 'データイベント（有効にすると記録）'), ('Amazon S3', 'CreateBucket、PutBucketPolicy', 'GetObject、PutObject、DeleteObject'), ('AWS Lambda', 'CreateFunction、UpdateFunctionConfiguration', 'Invoke'), ('Amazon DynamoDB', 'CreateTable、DeleteTable', 'GetItem、PutItem'), w0=[.8, 1.6, 1.5]))),
3: dict(cmp='''
t=cloudtrail:組織の証跡 | b-=s3:通常のバケット & s+=s3:オブジェクトロック | n-=tag:改ざんの有無／確認できない & v+=tag:validate-logs／改ざんを検出
. | u=users:管理者 | .
[acct 管理アカウント] t b [acct ログアーカイブ] s
- t>b 配信; u>b bad 自分の記録を削除; b>n bad
+ t>s 配信; u>s x 削除; s>v 検証''',
 mech='''
t=cloudtrail:組織の証跡 | l=s3:ログファイル | v=tag:validate-logs／ログとダイジェストを照合
. | d=s3:ダイジェストファイル | u=users:監査の担当者
. | o=tag:オブジェクトロック／保持期間中の削除を拒否 | .
[acct 管理アカウント] t [acct ログアーカイブアカウント] l d o
t>l 1 配信; t>d 2 1 時間ごと; l>v ; d>v ; u>v 3 実行; o>d dash''',
 h=430, tbl=('④ ログの改ざん対策の役割の違い', Tbl(('対策', '効果', '設定する場所'), ('ログファイルの整合性の検証', '配信後の変更と削除を検出する', 'CloudTrail の証跡'), ('S3 オブジェクトロック', '保持期間中の上書きと削除を防ぐ', 'ログのバケット'), ('ログアーカイブアカウント', '操作する人とログの管理者を分ける', '組織の証跡の配信先'), w0=[1.3, 1.6, 1.1]))),
4: dict(cmp='''
o=orgs:40 個のアカウント | h-=cloudtrail:イベント履歴／アカウントごと & e+=cloudtrail:CloudTrail Lake／イベントデータストア
. | u=users:監査の担当者
[cloud] *
- o>h 管理イベント; u>h bad =40 回検索して手で集計
+ o>e 全アカウントのイベント; u>e SQL を 1 回''',
 mech='''
. | p=tag:料金オプション／保持期間の上限を決める | .
o=orgs:40 個のアカウント | e=cloudtrail:CloudTrail Lake／組織のイベントデータストア | s=s3:クエリの結果
. | u=users:監査の担当者 | .
[cloud] o e s p
o>e 1 全リージョンのイベント; u>e 2; e>s 3 保存; p>e 4 dash''',
 h=478, tbl=('⑤ CloudTrail Lake の提供状況と、代わりの構成', Tbl(('状況', '使うサービス'), ('2026 年 5 月 30 日までに利用を開始している', 'CloudTrail Lake を継続して使える'), ('新しく始める', 'Amazon CloudWatch（AWS が推奨する移行先）'), ('S3 に証跡のログがある', 'Amazon Athena で SQL を実行する'), hi=(1,), w0=[1, 1.2]))),
5: dict(cmp='''
a=ec2:データの変換処理 | d-=ebs:/var/log のファイル & l+=cwlogs:ロググループ
s=tag:スケールイン／インスタンスを終了 | u=users:運用の担当者
[region] a d l
- a>d 書き込む; s>a dash; u>d x 一緒に削除された
+ a>l エージェントで送信; s>a dash; u>l 終了後も検索''',
 mech='''
e=ec2:データの変換処理 | l=cwlogs:ロググループ | f=lambda:注文の処理
. | j=glue:夜間の変換ジョブ | .
[region] *
e>l 1 CloudWatch エージェント; f>l 2 標準出力; j>l 3''',
 h=430, tbl=('④ ログの送信方法と、書き込み権限を付ける IAM ロール', Tbl(('実行環境', '送信方法', '権限を付けるロール'), ('EC2・オンプレミス', 'CloudWatch エージェントをインストールする', 'インスタンスプロファイルなど'), ('Lambda', '標準出力とロガーの出力を自動で送信する', '関数の実行ロール'), ('Glue 5.0', '既定で、リアルタイムに送信する', 'ジョブの IAM ロール'), ('EMR', 'S3 へのログの保存を設定する。エージェントも使える', 'EC2 インスタンスプロファイル'), w0=[.9, 1.8, 1.2]))),
6: dict(cmp='''
j=glue:夜間の変換ジョブ | l-=cwlogs:失効しない（既定） & m+=cwlogs:保持期間 90 日 | f+=firehose:S3 に配信 | s+=s3:5 年間保存
. | c-=tag:ストレージ料金／増え続ける | . | .
[region] *
- j>l ログ; l>c bad
+ j>m ログ; m>f; f>s''',
 mech='''
p=tag:保持期間／1 日〜10 年 | . | . | .
l=cwlogs:保持期間 90 日 | f=firehose:配信ストリーム | s=s3:S3 標準 | g=glacier:5 年間保存
. | e=tag:S3 へのエクスポート／1 回だけの取り出し | . | .
[region] l f s g p e
l>f 1 フィルターで送信; f>s 2 配信; s>g ライフサイクル; l>e dash ; e>s 3 dash; p>l 4 dash''',
 h=478, tbl=('CloudWatch Logs から S3 に送る方法の違い', Tbl(('方法', 'S3 に届くまでの時間', '向いている使い方'), ('サブスクリプションフィルターと Data Firehose', '数分以内（ほぼリアルタイム）', '継続的なアーカイブ'), ('S3 へのエクスポート', '最大 12 時間', '過去のログの 1 回だけの取り出し'), hi=(0,), w0=[1.5, 1.2, 1.2]))),
7: dict(cmp='''
f=lambda:注文の処理 | l=cwlogs:注文の処理のログ | u=users:運用の担当者
. | n-=tag:マスクの設定なし & p+=tag:データ保護ポリシー／メール、カード番号 | a+=users:調査の担当者
[region] f l
- f>l リクエスト; n>l dash; l>u bad 元の値が見える
+ f>l リクエスト; p>l dash; l>u マスク; l>a logs:Unmask''',
 mech='''
. | b=tag:設定前に取り込んだログ／マスクされない | .
f=lambda:注文の処理 | l=cwlogs:データ保護ポリシー | u=users:運用の担当者
. | m=cloudwatch:CloudWatch アラーム／検出した件数 | a=users:調査の担当者
[region] f l m b
f>l 1 取り込み時に検出; l>u 2 マスクした値; l>a 3 logs:Unmask で元の値; l>m 4; b>l 5 dash''',
 h=478, tbl=('機密データの検出に使う機能は、データの場所で選ぶ', Tbl(('データの場所', '機能'), ('CloudWatch Logs のロググループ', 'CloudWatch Logs のデータ保護ポリシー'), ('S3 のオブジェクト', 'Amazon Macie'), ('Amazon SNS のメッセージ', 'メッセージデータ保護（2026 年 4 月 30 日に新規の受付を終了）'), hi=(0,), w0=[1, 1.6]))),
8: dict(cmp='''
l=cwlogs:12 個のロググループ | i+=cloudwatch:CloudWatch Logs Insights／クエリを実行 | u=users:運用の担当者
. | d-=tag:ダウンロードしたファイル／数百万行 | .
[region] l i
- l>d bad 取り出す; d>u bad 手元で検索
+ l>i ERROR を検索; i>u 件数''',
 mech='''
l=cwlogs:12 個のロググループ | f=tag:filter／ERROR の行に絞る | p=tag:parse／job と status を抽出 | s=tag:stats／5 分ごとに集計 | d=cloudwatch:ダッシュボードに表示
[region] l d f p s
[box CloudWatch Logs Insights のクエリ] f p s
l>f 1; f>p 2; p>s 3; s>d 4''',
 h=380, tbl=('③ の集計の結果（例）', Tbl(('bin(5m)', 'job', 'errors'), ('2026-12-21 02:00', 'sales', '1'), ('2026-12-21 02:05', 'sales', '48'), ('2026-12-21 02:10', 'sales', '51'), hi=(1, 2)))),
9: dict(cmp='''
u=users:監査の担当者 | a=athena:1 日分を検索 | s-=s3:証跡のログ 3 年分 & d+=s3:2025/06/03 のログ
. | n-=tag:パーティションなし & p+=tag:パーティション射影／日付から場所を計算 | .
[region] a s d
- u>a WHERE; n>a dash; a>s bad 数 TB
+ u>a WHERE; p>a dash; a>d 数 GB''',
 mech='''
u=users:監査の担当者 | a=athena:SQL を実行 | d=s3:.../2025/06/03/
. | c=gluecatalog:テーブルのプロパティ | o=s3:ほかの日のプレフィックス
[region] a d c o
u>a 1 日付の条件; c>a 2 dash 射影の規則; a>d 3 この日だけ; a>o x 読まない''',
 h=430, tbl=('④ 日付のパーティションを追加する方法の違い', Tbl(('方法', '新しい日のパーティション', '運用の手間'), ('ALTER TABLE ADD PARTITION', '毎日、SQL で登録する', '大きい'), ('Glue クローラー', 'クローラーの実行時に検出する', '中'), ('パーティション射影', '規則から計算し、登録は不要', '小さい'), hi=(2,), w0=[1.3, 1.5, .7]))),
10: dict(cmp='''
l=cwlogs:アプリのログ | e-=s3:エクスポート & f+=lambda:JSON に変換 | a-=athena:SQL を毎回実行 & o+=opensearch:OpenSearch Service／全文検索 | u=users:運用の 20 人
[region] *
- l>e bad 数時間; e>a; a>u bad
+ l>f; f>o; o>u 検索''',
 mech='''
l=cwlogs:アプリのロググループ | x=lambda:ログを JSON に変換 | o=opensearch:ホットストレージ | w=opensearch:UltraWarm ストレージ | c=opensearch:コールドストレージ
. | . | u=users:運用の 20 人／OpenSearch Dashboards | . | .
[region] l x o w c
l>x 1 フィルターで送信; x>o 2 追加; u>o 3 検索; o>w 4 ISM; w>c''',
 h=430, tbl=('⑤ CloudWatch Logs のログの送信先と、送信方法', Tbl(('送信先', '送信方法', '向いている使い方'), ('OpenSearch Service', 'サブスクリプションフィルターと Lambda', '全文検索とダッシュボード'), ('S3', 'サブスクリプションフィルターと Data Firehose', '長期保存と、Athena での分析'), hi=(0,), w0=[1, 1.6, 1.3]))),
11: dict(cmp='''
u=users:分析の担当者 | r=redshift:顧客のテーブル | t-=cloudtrail:API の呼び出しだけ & l+=cwlogs:監査ログ
. | c-=tag:監査ログは無効（既定） & p+=tag:監査ログを有効／SQL の記録も true | .
[region] r t l
- u>r SELECT; r>t x SQL は残らない; c>r dash
+ u>r SELECT; r>l SQL と実行者; p>r dash''',
 mech='''
a=users:管理者 | r=redshift:売上のクラスター | k=cloudtrail:管理イベント
b=users:分析の担当者 | p=tag:パラメータグループ／enable_user_activity_logging | l=cwlogs:監査ログ
[region] r k l p
a>r ModifyCluster; b>r SELECT; r>k 1 API の呼び出し; r>l 2 接続と SQL; p>r 3 dash''',
 h=430, tbl=('Redshift の 3 種類の監査ログ', Tbl(('ログ', '記録される内容', '必要な設定'), ('接続ログ', '認証の試行、接続、切断', '監査ログを有効にする'), ('ユーザーログ', 'DB ユーザーの作成、変更、削除', '監査ログを有効にする'), ('ユーザーアクティビティログ', '実行されたクエリ', '監査ログ ＋ enable_user_activity_logging=true'), hi=(2,), w0=[1.2, 1.3, 1.9]))),
12: dict(cmp='''
s=s3:生のログ 5 TB | l-=lambda:1 つずつ変換 & e+=emr:S3DistCp と Spark | o-=s3:小さなファイル & q+=s3:日付ごとの Parquet | a=athena:SQL で分析
[region] *
- s>l bad =300 万回; l>o; o>a bad 遅い
+ s>e; e>q; q>a''',
 mech='''
s=s3:生のログ 300 万個 | h=emr:S3DistCp で結合 | p=emr:Spark で変換 | o=s3:日付ごとの Parquet | a=athena:SQL で分析
[region] *
[box 夜間だけ起動する EMR クラスター] h p
s>h 1; h>p HDFS; p>o 2; a>o 3''',
 h=380, tbl=('④ ログの量と処理の内容に合うサービスの選び方', Tbl(('ログの量と処理の内容', '使うサービス'), ('届いたログを、少しだけ変換して配信する', 'Data Firehose と Lambda'), ('毎日のバッチ変換。サーバーレスにしたい', 'AWS Glue の ETL ジョブ'), ('1 日に数 TB 以上。Spark や Hadoop を細かく調整したい', 'Amazon EMR（スポットインスタンスで費用を抑える）'), hi=(2,), w0=[1.4, 1.2]))),
}
def goal_text():
    """補足のファイルの「g 5」の図（完成図は 1 か所にだけ書く）"""
    t = open(HERE + '/../detail/src/dea-4d.txt', encoding='utf-8').read()
    return '\n'.join(l[2:] for l in re.search(r'^g 5 .*\n((?:\|.*\n)+)', t, re.M)[1].strip().split('\n'))
def mech(n, title, steps, color):
    """左に構成図（表があれば、その下に表）、右に番号つきの手順"""
    f = F[n]; title = title.replace('**', ''); h = f['h'] if 'tbl' in f else 720
    s = fig(f['mech'], title, (1130, h), color)
    s = re.sub(r'^<svg\b[^>]*>', '<svg x="0" y="0" width="1130" height="%d" viewBox="0 0 1130 %d">' % (h, h), s)
    if 'tbl' in f: s += Zone(f['tbl'][0], f['tbl'][1], color='purple').draw(0, h + 14, 1130, 720 - h - 14)
    return figs.svg(1664, 720, s + figs.steps_panel(1154, 0, 510, 720, '図の流れ', steps), title, 'mech')
