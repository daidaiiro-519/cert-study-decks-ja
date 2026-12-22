#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DEA-C01 分野4 その2（タスク 4.2 認可のしくみ）。作り方： python3 tools/make/dea_4b.py"""
from dea_common import *
U = 'https://docs.aws.amazon.com/'
D = dea('dea-4b', '分野4 その2', '認可のしくみ', ('必要な人に、', '必要な分だけ許す'), facts=facts(6))
D.terms({
 'Access Analyzer': 'IAM Access Analyzer。使われた操作の記録からポリシーを作ったり、外から届くリソースを見つけたりする IAM の機能',
 'Lake Formation': 'データレイクの表・列・行の単位で、誰が何を読めるかをまとめて決めるサービス',
 'IAMAllowedPrincipals': 'Lake Formation のグループ。これに Super が付いた表は、IAM のポリシーだけで読める（Lake Formation の許可は効かない）',
 'Super': 'Lake Formation の許可の 1 つ。その表やデータベースに対する、すべての操作',
 'LF-Tag': 'Lake Formation のタグ。表や列に付け、「このタグの表を読んでよい」と許可する',
 'LF-Tags': 'Lake Formation のタグ。表や列に付け、「このタグの表を読んでよい」と許可する',
 'データフィルター': 'Lake Formation の機能。読ませる列と行を決め、SELECT の許可に付ける',
 'ランタイムロール': 'Amazon EMR のステップやジョブごとに指定する IAM ロール',
 'インスタンスプロファイル': 'EC2 のインスタンスに IAM ロールを渡すための入れ物',
 'ABAC': '属性ベースのアクセス制御。人とリソースに付けたタグが合うかどうかで許可する',
 'RBAC': 'ロールベースのアクセス制御。役割に許可を付け、人には役割を渡す',
 'RLS': '行レベルのセキュリティ（row-level security）。人やロールごとに、見える行を絞る Redshift の機能',
 'SecureString': 'Parameter Store の種類の 1 つ。値を AWS KMS のキーで暗号化して保存する',
 'Parameter Store': 'AWS Systems Manager の機能。設定の値を、階層の名前を付けて保存する',
 'sys:secadmin': 'Redshift のシステム定義のロール。ユーザー・ロール・RLS のポリシーを管理できる',
 'lakeformation:GetDataAccess': 'Lake Formation から、データを読むための一時的な認証情報をもらう IAM の操作',
 '一時的な認証情報': '期限が来ると使えなくなる、アクセスキーとトークンの組',
 '最小権限': '仕事に必要な操作とリソースだけを許す考え方',
}, no=('Key', 'Action', 'Condition', 'Resource', 'Name', 'Table', '一覧'))
D.front('IAM のカスタムポリシー・Access Analyzer・Secrets Manager・Parameter Store・Redshift のロールと行レベルのセキュリティ・Lake Formation・ABAC・タスク 4.2', 'タスク 4.2 の 6 項目を 12 ケースで',
 'AWS Certified Data Engineer - Associate（DEA-C01）の分野4「データのセキュリティとガバナンス」のうち、タスク 4.2「認可のしくみを適用する」の 6 つの項目を扱います。認証（誰か）の次は、認可（何をしてよいか）です。',
 'DEA-C01 は、採点される 50 問と採点されない 15 問の、合わせて 65 問です。合格は 1,000 点中 720 点で、全体の点で決まります。このデッキでは、タスク 4.2 の 6 つのスキルを 12 のケースで扱います。',
 '3 つの場所で、**許す範囲を決める**',
 [('1. AWS の操作：IAM', 'blue', 'iam:ポリシー|操作とリソース -> s3:S3|レシート', ['IAM のポリシーで、どの操作を、どのリソースに許すかを書きます。', 'マネージドポリシーが広すぎるときは、カスタムポリシーを作ります。', 'プロジェクトが増えるときは、タグで判定する ABAC にします。']),
  ('2. データベースの中：Redshift', 'purple', 'users:担当者|DB ユーザー -> redshift:Redshift|ロールと行', ['Redshift の中の権限は、IAM ではなく GRANT で決めます。', 'ロールに権限を付け、ユーザーにロールを渡します。', '見える行は、行レベルのセキュリティで絞ります。']),
  ('3. データレイクの表：Lake Formation', 'green', 'athena:Athena|EMR・Redshift -> lakeformation:Lake Formation|表・列・行', ['S3 の上の表は、Lake Formation で許可します。', '表・列・行の単位で決められ、Athena・EMR・Redshift Spectrum に同じ許可が効きます。', '表が増えるときは、LF-Tag でまとめて許可します。'])],
 '認可は 3 つの場所で決めます。AWS の操作は IAM、データベースの中は Redshift の GRANT、S3 の上の表は Lake Formation です。問題文が「どこのデータへの、どの単位の許可か」を読み取ると、答えの場所が決まります。')

D.task('4.2', '認可のしくみ', 'タスク 4.2。ポリシー・データベースの権限・Lake Formation・タグで、必要な分だけ許す',
 'タスク 4.2 は、認可のしくみを適用する、です。みなと商店では、前のデッキで「入り方」を整えました。ここからは、入った人とプログラムに「どこまで許すか」を決めていきます。')
D.items([
 ('4.2-S1', 'Create custom IAM policies when a managed policy does not meet the needs.', 'マネージドポリシーでは足りないときに、カスタムの IAM ポリシーを作る'),
 ('4.2-S2', 'Store application and database credentials (for example, Secrets Manager, AWS Systems Manager Parameter Store).', 'アプリケーションとデータベースの認証情報を保存する（Secrets Manager・AWS Systems Manager Parameter Store など）'),
 ('4.2-S3', 'Provide database users, groups, and roles access and authority in a database (for example, for Amazon Redshift).', 'データベースのユーザー・グループ・ロールに、アクセスと権限を与える（Amazon Redshift など）'),
 ('4.2-S4', 'Manage permissions through AWS Lake Formation (for Amazon Redshift, Amazon EMR, Amazon Athena, and Amazon S3).', 'AWS Lake Formation で権限を管理する（Amazon Redshift・Amazon EMR・Amazon Athena・Amazon S3）'),
 ('4.2-S5', 'Apply authorization methods that address business needs (role-based, tag-based, and attribute-based).', '業務の要件に合う認可の方法を当てる（ロールベース・タグベース・属性ベース）'),
 ('4.2-S6', 'Construct custom policies that meet the principle of least privilege.', '最小権限の原則に合うカスタムポリシーを組み立てる')])
D.goal('必要な分だけ許す構成', [
 ('人とプログラム', 'blue', 1, ['①users:分析の担当者|カスタムポリシーで S3 を絞る', '②glue:Glue のジョブ|記録から作った最小の権限', '⑩emr:EMR のステップ|ランタイムロールで分ける', '⑫role:開発の担当者|タグが合うものだけ（ABAC）']),
 ('許可を決める所', 'purple', 1.05, ['③secrets:Secrets Manager|パスワードを暗号化して保管', '④ssm:Parameter Store|設定の値は階層で保存', '⑦⑧lakeformation:Lake Formation|表と列'.replace('⑦⑧', '⑦') + 'を許可', '⑪lakeformation:LF-Tag|タグで表をまとめて許可']),
 ('データ', 'green', 1.05, ['⑤redshift:Redshift の権限|ロールに GRANT する', '⑥redshift:Redshift の行|店ごとに見える行を絞る', '⑧gluecatalog:Data Catalog|IAM だけの許可をやめる', '⑨s3:売上のデータレイク|データフィルターで列と行']) ],
 ['b>e', 'a>f', 'c>g', 'd>h', 'e>i', 'g>k', 'g>l', 'h>l'],
 'みなと商店の完成図です。番号はケースの番号と同じです。左の人とプログラムは、IAM のポリシーとロールで操作を絞ります。中央の Secrets Manager・Parameter Store・Lake Formation が、認証情報と表の許可を受け持ちます。右の Redshift とデータレイクでは、ロール・行・列の単位で、見える範囲が決まります。',
 back_title='12 の間違いを直した構成', back_note='12 のケースを直した後の構成です。問題文に書かれた今の構成をこの図と比べ、欠けている番号を探すと、答えの場所が分かります。IAM で決めるのか、Redshift の中で決めるのか、Lake Formation で決めるのかを、データの置き場所から選びます。')
D.services([
 ('iam', 'IAM ポリシー', '操作・リソース・条件を JSON で書き、AWS への要求を許すか拒否するかを決める'),
 ('iam', 'IAM Access Analyzer', 'CloudTrail の記録から、実際に使った操作だけのポリシーのひな形を作る'),
 ('secrets', 'AWS Secrets Manager', 'データベースのパスワードを暗号化して保管し、自動でローテーションする'),
 ('ssm', 'Parameter Store', '設定の値を階層の名前で保存する。SecureString は KMS キーで暗号化する'),
 ('redshift', 'Amazon Redshift', 'ロール・GRANT・行レベルのセキュリティで、表と列と行の権限を決める'),
 ('lakeformation', 'AWS Lake Formation', 'データレイクの表・列・行の許可をまとめて管理し、一時的な認証情報を渡す'),
 ('gluecatalog', 'AWS Glue Data Catalog', '表の定義を持つ。Lake Formation の許可は、この表に対して付ける'),
 ('athena', 'Amazon Athena', 'S3 の表に SQL を実行する。Lake Formation の許可に従って結果を返す'),
 ('emr', 'Amazon EMR', 'Spark などのジョブを動かす。ランタイムロールで、ステップごとに権限を分ける')], '認可の道具')

# ---------- ケース 1
D.case('S3 のフルアクセスを付ける', 'カスタムポリシーで絞る', '分析の担当者に、売上のレポートだけを読ませたい',
 bad=dict(spec='users:分析の担当者|新人 -> !iam:AmazonS3FullAccess|AWS 管理ポリシー -> !s3:すべてのバケット|読み書きと削除', chip_items=['給与のバケットまで読める', '間違えて消すこともできる']),
 good=dict(spec='users:分析の担当者|新人 -> *iam:①カスタムポリシー|読み取りだけ -> *s3:売上のバケット|reports/ だけ', chip_items=['操作は GetObject と ListBucket', 'リソースは 1 つのバケットの reports/']),
 problem='AmazonS3FullAccess は、すべてのバケットへの、すべての S3 の操作を許します。レポートを読むだけの担当者には広すぎます',
 key='「AWS 管理ポリシーでは広すぎる」「特定のバケットだけ」→ カスタマー管理のカスタムポリシーを作る',
 story='みなと商店は、分析の担当者を 1 人増やしました。急いで AmazonS3FullAccess を付けたところ、売上のレポートだけでなく、給与のファイルが入ったバケットまで開けることが分かりました。',
 mech=dict(title='要求は、**操作・リソース・条件**の順に比べられる', rows=[
   F('S3 への要求が許可されるまで', Flow('users:分析の担当者|GetObject -> iam:①IAM が評価|既定は拒否 -[② Allow に合う]-> *s3:売上のバケット|reports/2026.csv'), color='blue'),
   [F('カスタムポリシー（JSON の要点）', Code('ReadSalesReports', '"Action": "s3:GetObject", ②\n"Resource":\n "arn:aws:s3:::minato-sales\n  /reports/*" ③'), color='purple', w=1.1),
    F('3 つの結果', Cards(('ok:Allow に合う', '許可'), ('④どこにも書いていない', '暗黙の拒否'), ('bad:⑤ Deny に合う', '必ず拒否。Allow より強い'), cols=1), color='amber')]],
  steps=['担当者が S3 のファイルを読もうとすると、IAM がポリシーを集めて評価します。何も書いていない操作は、最初から拒否です。', 'Action に書いた操作だけが許可されます。GetObject だけなら、書き込みと削除はできません。', 'Resource に書いた場所だけが対象です。reports/ の下だけに絞れます。', 'ほかのバケットは、どこにも書いていないので拒否されます。', '別のポリシーに Deny があると、Allow があっても拒否されます。']),
 code=dict(title='売上の reports/ だけを**読める**ポリシー', sec='AWS IAM ・ カスタムポリシー', cap='分析の担当者のグループに付ける、カスタマー管理の IAM ポリシー',
  src='{\n  "Version": "2012-10-17",\n  "Statement": [\n    {\n      "Effect": "Allow",\n      "Action": "s3:ListBucket", ①\n      "Resource": "arn:aws:s3:::minato-sales",\n      "Condition": {\n        "StringLike": { "s3:prefix": "reports/*" } ②\n      }\n    },\n    {\n      "Effect": "Allow",\n      "Action": "s3:GetObject", ③\n      "Resource": "arn:aws:s3:::minato-sales/reports/*"\n    }\n  ]\n}',
  notes=[('ListBucket はバケットに', '一覧を出す操作なので、リソースはバケットの ARN です。末尾に /* を付けません。'), ('s3:prefix で絞る', '一覧で見える範囲を、reports/ の下だけにします。'), ('GetObject は中身に', 'ファイルを読む操作なので、リソースはバケットの中のパスです。')]),
 table=dict(title='ポリシーの種類は、**誰が管理するか**で選ぶ', sec='AWS IAM ・ ポリシーの種類', head=('種類', '管理する人', '向いている使い方'), hi=(1,), rows=[
  ('AWS 管理ポリシー', 'AWS が作り、更新する', '始めたばかりのとき。広めの権限でよいとき'),
  ('カスタマー管理ポリシー', '自分のアカウントで作り、版を残せる', '操作とリソースを絞り、何人もの人やロールで使い回す'),
  ('インラインポリシー', '1 つのユーザー・ロールに埋め込む', 'その 1 つだけに必ずひも付けたいとき')]),
 quiz=[dict(q='みなと商店の分析の担当者には、1 つのバケットの reports/ だけを読ませたいです。今は AmazonS3FullAccess が付いています。最小権限にするには、どうしますか。', a='GetObject と ListBucket を、そのバケットと reports/ に絞ったカスタマー管理ポリシーに替える',
   w=[('AWS 管理の AmazonS3ReadOnlyAccess に替える', 'すべてのバケットを読めるままです。'), ('AmazonS3FullAccess はそのままで、バケット名を担当者に知らせない', '権限は残ったままです。'), ('担当者にアクセスキーを渡し、毎月替える', '認証の話で、許す範囲は変わりません。')], why='AWS 管理ポリシーが広すぎるときは、操作とリソースを絞ったカスタムポリシーを作ります。'),
  dict(q='次のポリシーを付けた担当者が、`minato-sales` の一覧を出せません。原因はどれですか。', code='"Action": ["s3:ListBucket", "s3:GetObject"],\n"Resource": "arn:aws:s3:::minato-sales/*"', a='ListBucket のリソースは、/* の付かないバケットの ARN でなければならない',
   w=[('GetObject と ListBucket は、同じ Statement に書けない', '同じ Statement に書けます。リソースを両方並べます。'), ('ListBucket は、AWS 管理ポリシーでしか許可できない', 'カスタムポリシーでも許可できます。'), ('S3 の一覧には、KMS キーの権限が必ず要る', '一覧に KMS の権限は使いません。')], why='ListBucket はバケットへの操作で、GetObject はオブジェクトへの操作です。リソースの書き方が違います。')],
 skills=['S1', 'S6'], kw=('AWS 管理ポリシーでは広すぎる', 'カスタマー管理のカスタムポリシー', 'IAM'),
 src=[('マネージドポリシーとインラインポリシー', U + 'IAM/latest/UserGuide/access_policies_managed-vs-inline.html'), ('S3 のポリシーのアクションとリソース', U + 'AmazonS3/latest/userguide/security_iam_service-with-iam.html')])

# ---------- ケース 2
D.case('権限を推測して広く書く', '記録からポリシーを作る', 'Glue のジョブのロールを、実際に使う操作だけにしたい',
 bad=dict(spec='glue:Glue のジョブ|夜の集計 -> !role:ジョブのロール|s3:* と glue:* -> !s3:すべてのデータ|使わない操作も', chip_items=['何を使うか分からず、* のまま', '絞るとジョブが止まりそうで怖い']),
 good=dict(spec='cloudtrail:CloudTrail|使った操作の記録 -> *iam:②Access Analyzer|ひな形を作る -> *role:ジョブのロール|使った操作だけ', chip_items=['最大 90 日の記録から作る', '確かめてから、ロールのポリシーを差し替える']),
 problem='必要な操作が分からないまま、s3:* のような広い権限を付けています。ジョブが乗っ取られたときの被害も、その分だけ広がります',
 key='「実際に使った操作だけに絞る」「CloudTrail の記録から」→ IAM Access Analyzer のポリシー生成',
 story='ケース1 で、人のポリシーは絞れました。次は、夜の集計をする Glue のジョブのロールです。作った人が退職していて、何の操作を使っているのかが分からず、s3:* と glue:* のまま半年がたっていました。',
 mech=dict(title='**使った記録**から、必要な操作だけのひな形を作る', rows=[
   F('ポリシーを作る流れ', Flow('glue:夜の集計のジョブ|操作を呼ぶ -[①]-> cloudtrail:CloudTrail の証跡|管理イベント -[②]-> *iam:Access Analyzer|ポリシーの生成 -[③]-> role:ジョブのロール|差し替える'), color='blue'),
   [F('出てくるひな形', Tbl(('サービス', 'ひな形の中身'), ('操作まで分かるもの', '使った操作が並ぶ'), ('サービスまでのもの', '操作は自分で足す'), ('リソース', '${BucketName} などを自分で埋める')), color='purple', w=1.15),
    F('記録に出ないもの', Cards(('bad:④iam:PassRole', 'CloudTrail に残らず、ひな形に入らない'), ('bad:S3 のデータイベント', 'GetObject などは、操作の単位では出ない'), cols=1), color='amber')]],
  steps=['ジョブがいつもの処理をすると、呼んだ操作が CloudTrail の証跡に残ります。', 'IAM Access Analyzer に、ロールと期間（最大 90 日）を指定して、ポリシーの生成を頼みます。', 'できたひな形を確かめ、バケット名などを埋めてから、カスタマー管理ポリシーとしてロールに付けます。', 'iam:PassRole と、S3 の GetObject のようなデータイベントは、ひな形に出てきません。必要なら自分で足します。']),
 code=dict(title='Access Analyzer に、**90 日分**のポリシーを作らせる', sec='IAM Access Analyzer ・ ポリシーの生成', cap='AWS CLI で、ジョブのロールの記録からポリシーのひな形を作り、結果を受け取るもの',
  src='aws accessanalyzer start-policy-generation \\\n  --policy-generation-details \\\n    principalArn=arn:aws:iam::111122223333:role/NightlyJob \\ ①\n  --cloud-trail-details file://trail.json ②\n\n# trail.json には、証跡の ARN・Access Analyzer が使うロール・\n# 調べる期間（startTime と endTime）を書く\n\naws accessanalyzer get-generated-policy \\ ③\n  --job-id 11112222-3333-4444-5555-666677778888',
  notes=[('調べるロール', '記録を調べる相手の IAM ロールを、ARN で指します。'), ('証跡と期間', '読む CloudTrail の証跡と、開始・終了の日時を渡します。期間は最大 90 日です。'), ('結果を受け取る', '作ったポリシーのひな形を JSON で受け取り、足りない操作とリソースを埋めます。')]),
 table=dict(title='最小権限に近づける道具は、**調べる向き**が違う', sec='AWS IAM ・ 最小権限の道具', head=('道具', '何が分かるか', '使う場面'), hi=(0,), rows=[
  ('ポリシーの生成', '記録から、使った操作のひな形', '広いロールを、これから絞る'),
  ('最終アクセス情報', 'サービスや操作を最後に使った日', '使っていない権限を見つけて外す'),
  ('ポリシーの検証', '書き方の間違いと、危ない書き方', '自分で書いたポリシーを、付ける前に確かめる'),
  ('アクセス許可の境界', '付けられる権限の上限', '開発者が作るロールに、上限を決めておく')]),
 quiz=[dict(q='夜の集計のロールに s3:* と glue:* が付いています。何を使っているかの資料はありません。手間を少なく、使った操作だけのポリシーにするには、どうしますか。', a='IAM Access Analyzer で、CloudTrail の記録からポリシーを生成する',
   w=[('すべての権限を外し、エラーが出るたびに 1 つずつ足す', '夜の処理が何度も止まります。'), ('AWS 管理の AWSGlueServiceRole だけに替える', '自分たちのバケットに必要な分とは合いません。'), ('Amazon GuardDuty を有効にする', '脅威を見つけるサービスで、ポリシーは作りません。')], why='Access Analyzer は、CloudTrail に残った操作から、ロールのポリシーのひな形を作ります。'),
  dict(q='Access Analyzer が作ったポリシーに替えたら、ジョブが S3 のファイルを読めなくなりました。考えられる原因はどれですか。', a='S3 の GetObject はデータイベントなので、ひな形に操作として出ておらず、足し忘れた',
   w=[('ポリシーの生成は、S3 には使えない', 'サービスとしては出てきます。操作の単位で出ないだけです。'), ('作ったポリシーは 7 日で自動的に外れる', '7 日はコンソールで結果を見られる期間です。付けたポリシーは外れません。'), ('Access Analyzer が、ロールの信頼ポリシーを書き換えた', '生成はひな形を作るだけで、ロールは変えません。')], why='データイベントは、生成したポリシーに操作の単位で出てきません。GetObject や PutObject は自分で足します。')],
 skills=['S1', 'S6'], kw=('実際に使った操作だけに絞る', 'IAM Access Analyzer のポリシー生成', 'IAM'),
 src=[('IAM Access Analyzer のポリシーの生成', U + 'IAM/latest/UserGuide/access-analyzer-policy-generation.html'), ('aws accessanalyzer start-policy-generation', U + 'cli/latest/reference/accessanalyzer/start-policy-generation.html')])
#@@NEXT@@
