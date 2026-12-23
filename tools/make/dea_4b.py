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
# ---------- ケース 3
D.case('パスワードを平文で置く', 'Secrets Manager に置く', 'Redshift のパスワードを、暗号化して保管し、自動で替えたい',
 bad=dict(spec='glue:Glue のジョブ|起動時に読む -> !ssm:設定の値|String 型 -> !redshift:Redshift|同じパスワード', chip_items=['読める人なら、画面でパスワードが見える', '1 年間、替えていない']),
 good=dict(spec='glue:Glue のジョブ|必要なときに取得 -> *secrets:③Secrets Manager|KMS で暗号化 -> *redshift:Redshift|定期的に替わる', chip_items=['GetSecretValue を、ジョブのロールだけに許す', 'ローテーションを予定に入れる']),
 problem='Parameter Store の String 型は、暗号化されない平文です。見られる人が多く、パスワードも替わらないままです',
 key='「データベースの認証情報」「自動でローテーション」→ AWS Secrets Manager',
 story='ケース2 で、ジョブのロールは絞れました。ところが、ジョブが使う Redshift のパスワードは、Parameter Store の String 型に平文で置いてありました。設定を見られる人は、誰でもパスワードが読めます。',
 mech=dict(title='パスワードは、**使うときだけ**取りに行く', rows=[
   F('ジョブが Redshift につなぐまで', Flow('glue:Glue のジョブ|実行ロール <-[①GetSecret Value]-> *secrets:Secrets Manager|minato/redshift <-[②復号]-> kms:AWS KMS|キー'), color='blue'),
   [F('ローテーション', Flow('secrets:Secrets Manager|30 日ごと -[③]-> redshift:Redshift|新しいパスワード'), color='purple', w=1.2),
    F('ロールに要る許可', Cards(('④secretsmanager:GetSecretValue', 'リソースは、このシークレットの ARN だけ'), ('kms:Decrypt', '自分で作ったキーで暗号化したとき'), cols=1), color='amber')]],
  steps=['ジョブは、つなぐ直前に GetSecretValue を呼び、ユーザー名とパスワードを受け取ります。コードや設定には残しません。', 'シークレットは KMS のキーで暗号化して保存されています。取り出すときに復号されます。', 'ローテーションを設定すると、データベースとシークレットの両方のパスワードが、決めた間隔で替わります。', 'ジョブのロールには、このシークレットを読む許可だけを付けます。カスタマーマネージドキーを使うときは、kms:Decrypt も要ります。']),
 code=dict(title='ジョブは、**GetSecretValue** で受け取る', sec='AWS Secrets Manager ・ 値の取得', cap='Glue のジョブの中で、Redshift の認証情報を Secrets Manager から取る Python のコード',
  src='import json\nimport boto3\n\nclient = boto3.client("secretsmanager")\n\ndef redshift_login():\n    res = client.get_secret_value( ①\n        SecretId="minato/redshift/etl" ②\n    )\n    return json.loads(res["SecretString"]) ③\n\nlogin = redshift_login()\n# login["username"] と login["password"] で接続する',
  notes=[('実行ロールで呼ぶ', 'アクセスキーは書きません。ジョブの IAM ロールに GetSecretValue を許します。'), ('名前で指す', 'パスワードの本体は、コードにもジョブの引数にも出てきません。'), ('中身は JSON', 'データベースのシークレットは、username や password を持つ JSON です。')]),
 table=dict(title='秘密を置く 2 つの場所は、**自動で替えるか**で選ぶ', sec='Secrets Manager と Parameter Store', head=('比べる点', 'Secrets Manager', 'Parameter Store'), hi=(0,), rows=[
  ('自動ローテーション', 'ある', 'ない'), ('暗号化', '必ず KMS のキーで暗号化', 'SecureString 型だけが暗号化'), ('料金', 'シークレットの数と API の呼び出し', 'スタンダードは追加料金なし'), ('別のリージョンへの複製', 'ある', 'ない'), ('向いているもの', 'データベースのパスワード、API キー', '設定の値、ライセンスコードなど')]),
 quiz=[dict(q='みなと商店は、Redshift のパスワードを暗号化して保管し、30 日ごとに自動で替えたいです。運用の手間がいちばん少ないのは、どれですか。', a='Secrets Manager にシークレットを作り、ローテーションを設定する',
   w=[('Parameter Store の SecureString に置き、毎月手で替える', '暗号化はできますが、替える作業が残ります。'), ('S3 に暗号化したファイルを置き、ジョブが読む', 'ローテーションのしくみを自分で作ることになります。'), ('Glue のジョブの引数にパスワードを書く', '引数は、ジョブを見られる人に見えます。')], why='自動のローテーションが要るデータベースの認証情報は、Secrets Manager に置きます。'),
  dict(q='ジョブが GetSecretValue を呼ぶと、KMS の AccessDenied で失敗します。シークレットは、カスタマーマネージドキーで暗号化しています。何が足りませんか。', a='ジョブのロールに、そのキーの kms:Decrypt の許可がない',
   w=[('Secrets Manager が、そのリージョンで使えない', 'エラーは KMS の許可の不足を示しています。'), ('シークレットのローテーションが無効になっている', 'ローテーションが無くても、値は読めます。'), ('Redshift のセキュリティグループが閉じている', 'つなぐ前の段階のエラーです。')], why='カスタマーマネージドキーで暗号化したシークレットを読むには、secretsmanager:GetSecretValue に加えて、キーの kms:Decrypt が要ります。')],
 skills=['S2'], kw=('データベースの認証情報を自動でローテーション', 'AWS Secrets Manager', '秘密の保管'),
 src=[('Secrets Manager とは', U + 'secretsmanager/latest/userguide/intro.html'), ('Lambda で Secrets Manager を使う', U + 'lambda/latest/dg/with-secrets-manager.html')])

# ---------- ケース 4
D.case('設定もすべて秘密扱い', 'Parameter Store に分ける', '200 個の設定の値を、費用を抑えて、環境ごとに管理したい',
 bad=dict(spec='glue:Glue のジョブ|設定を読む -> !secrets:Secrets Manager|設定も 200 個 -> !costexplorer:毎月の請求|個数の分だけ', chip_items=['バケット名まで秘密として保管', '本番と開発の値が混ざる']),
 good=dict(spec='glue:Glue のジョブ|設定を読む -> *ssm:④Parameter Store|/prod/etl/… -> *kms:SecureString|秘密の値だけ', chip_items=['普通の設定は String で、追加料金なし', '階層の名前で、環境ごとに許可を分ける']),
 problem='替える必要のない設定の値まで Secrets Manager に入れたので、個数の分だけ料金がかかり、本番と開発の値も見分けにくくなりました',
 key='「設定の値」「階層で管理」「費用を抑える」→ Parameter Store（秘密は SecureString）',
 story='ケース3 でパスワードを Secrets Manager に移したところ、担当者が、バケット名や処理の件数といった普通の設定まで、200 個すべてを Secrets Manager に入れました。翌月、請求が増えました。',
 mech=dict(title='**階層の名前**で、読める範囲を分ける', rows=[
   F('設定を読む流れ', Flow('role:開発のジョブ|/dev/ だけ -[①/dev/etl]-> ssm:Parameter Store|階層で保存 <-[②/prod/etl]- role:本番のジョブ|/prod/ だけ'.replace('<-[②/prod/etl]-', '<-[②/prod/etl]->')), color='blue'),
   [F('保存されている値', Tbl(('名前', '型'), ('/prod/etl/bucket', 'String'), ('/prod/etl/columns', 'StringList'), ('/prod/etl/api-key', 'SecureString ③')), color='purple', w=1.1),
    F('2 つの層', Cards(('④スタンダード', '4 KB まで、1 万個まで。追加料金なし'), ('アドバンスト', '8 KB まで、10 万個まで。有料'), cols=1), color='amber')]],
  steps=['開発のジョブは、GetParametersByPath で /dev/etl の下をまとめて読みます。', '本番のジョブのロールには、/prod/etl の下だけを許します。IAM のリソースに階層の名前を書けます。', 'API キーのような秘密は SecureString 型にします。KMS のキーで暗号化され、読むには復号の許可も要ります。', '普通の設定はスタンダードの層で足ります。値が 4 KB を超えるときや、期限を付けたいときは、アドバンストの層にします。']),
 code=dict(title='本番のジョブに、**/prod/etl** の下だけを読ませる', sec='AWS Systems Manager ・ パラメータの階層', cap='階層の下をまとめて読む AWS CLI と、本番のロールに付ける IAM ポリシーの要点',
  src='aws ssm put-parameter --name /prod/etl/api-key \\\n  --type SecureString --value "$API_KEY" ①\n\naws ssm get-parameters-by-path \\\n  --path /prod/etl --with-decryption ②\n\n# 本番のジョブのロール\n{\n  "Effect": "Allow",\n  "Action": "ssm:GetParametersByPath",\n  "Resource":\n    "arn:aws:ssm:ap-northeast-1:111122223333:parameter/prod/etl" ③\n}',
  notes=[('SecureString', 'キーを指定しなければ、AWS マネージドキーの alias/aws/ssm で暗号化されます。'), ('--with-decryption', '付けないと、暗号化されたままの値が返ります。'), ('階層で絞る', '開発の /dev/ は、書いていないので読めません。')]),
 table=dict(title='パラメータの型は **3 つ**', sec='Parameter Store ・ パラメータの型', head=('型', '中身', '例'), hi=(2,), rows=[('String', '1 つの文字列。暗号化しない', 'バケット名、処理の件数'), ('StringList', 'カンマで区切った文字列。暗号化しない', '取り込む列の一覧'), ('SecureString', 'KMS のキーで暗号化した文字列', 'API キー、外部サービスのトークン')]),
 quiz=[dict(q='Glue のジョブが使う 200 個の設定の値があります。秘密ではなく、自動で替える必要もありません。費用を抑えて、本番と開発を分けて管理するには、どうしますか。', a='Parameter Store のスタンダードの層に、/prod/ と /dev/ の階層で保存する',
   w=[('Secrets Manager に 200 個のシークレットを作る', 'シークレットの数だけ料金がかかります。'), ('ジョブのコードに、環境ごとの値を書き分ける', '値を変えるたびに、コードを直して配ることになります。'), ('すべてアドバンストの層に置く', '有料です。大きさも数も、スタンダードで足ります。')], why='秘密でない設定は、追加料金のかからない Parameter Store のスタンダードの層に置きます。'),
  dict(q='次のコマンドで読んだ API キーを使うと、認証に失敗します。値を見ると、暗号化された文字列のようです。原因はどれですか。', code='aws ssm get-parameter --name /prod/etl/api-key', a='--with-decryption を付けていないので、復号されていない値が返っている',
   w=[('SecureString は、AWS CLI では読めない', 'AWS CLI でも読めます。'), ('名前に / を使ったので、別の値が返っている', '/ は階層の区切りで、正しい書き方です。'), ('スタンダードの層では、SecureString が使えない', 'スタンダードでも使えます。')], why='SecureString の値は、--with-decryption を付けて、kms:Decrypt の許可があるときに復号されます。')],
 skills=['S2'], kw=('設定の値を階層で、費用を抑えて', 'Parameter Store（秘密は SecureString）', '秘密の保管'),
 src=[('Parameter Store', U + 'systems-manager/latest/userguide/systems-manager-parameter-store.html'), ('SecureString と AWS KMS', U + 'systems-manager/latest/userguide/secure-string-parameter-kms-encryption.html')])

# ---------- ケース 5
D.case('1 人ずつ GRANT する', 'ロールに権限をまとめる', 'Redshift の権限を、役割ごとにまとめて管理したい',
 bad=dict(spec='users:担当者 20 人|DB ユーザー -> !ci-list:GRANT を 60 回|人 × 表 -> !redshift:売上のスキーマ|外し忘れが残る', chip_items=['異動のたびに、表の数だけ REVOKE', '誰が何を読めるか、言えない']),
 good=dict(spec='users:担当者 20 人|DB ユーザー -> *role:⑤sales_ro|DB のロール -> *redshift:売上のスキーマ|SELECT だけ', chip_items=['権限はロールに付け、人にはロールを渡す', '異動はロールを外すだけ']),
 problem='ユーザーごとに GRANT しているので、人が増えるほど数が増え、異動した人の権限が残ります',
 key='「Redshift」「役割ごとに権限」「管理の手間を減らす」→ CREATE ROLE と GRANT ROLE（RBAC）',
 story='ケース4 までで、AWS の側の許可は整いました。次は Redshift の中です。分析の担当者が 20 人に増え、1 人ずつ表の権限を付けていたら、異動した人が、まだ売上を読めることが分かりました。',
 mech=dict(title='ロールは、**ロールに渡して**重ねられる', rows=[
   F('みなと商店の Redshift のロール', Flow('users:分析の担当者|閲覧だけ -[①]-> *role:sales_ro|SELECT -[② 引き継ぐ]-> *role:sales_rw|INSERT・UPDATE <-[③]-> users:取り込みの担当者|書き込みも'), color='purple'),
   [F('システム定義のロール', Tbl(('ロール', 'できること'), ('sys:monitor', 'カタログとシステム表を見る'), ('sys:operator', 'さらに VACUUM・ANALYZE・取り消し'), ('sys:dba', 'さらに表やスキーマを作る・消す'), ('sys:secadmin', 'ユーザー・ロール・RLS の管理')), color='blue', w=1.45),
    F('覚えておくこと', Cards(('④スキーマの USAGE', '表の SELECT だけでは読めない'), ('bad:スーパーユーザー', '日常の仕事では使わない'), cols=1), color='amber')]],
  steps=['sales_ro に、スキーマの USAGE と、表の SELECT を付けます。分析の担当者には、このロールを渡します。', 'sales_ro を sales_rw に渡すと、読む権限がそのまま引き継がれます。sales_rw には、書く権限だけを足します。', '取り込みの担当者には sales_rw を渡します。異動のときは、REVOKE ROLE の 1 行で済みます。', '表の SELECT があっても、スキーマの USAGE がないと読めません。両方をロールに付けます。']),
 code=dict(title='権限は**ロール**に、ロールは**人**に', sec='Amazon Redshift ・ RBAC', cap='Redshift で、読むだけのロールと、書けるロールを作って渡す SQL',
  src='CREATE ROLE sales_ro;\nGRANT USAGE ON SCHEMA sales TO ROLE sales_ro; ①\nGRANT SELECT ON ALL TABLES IN SCHEMA sales\n  TO ROLE sales_ro;\n\nCREATE ROLE sales_rw;\nGRANT ROLE sales_ro TO ROLE sales_rw; ②\nGRANT INSERT, UPDATE ON ALL TABLES IN SCHEMA sales\n  TO ROLE sales_rw;\n\nGRANT ROLE sales_ro TO analyst01; ③\n\n-- 異動したとき\nREVOKE ROLE sales_ro FROM analyst01;',
  notes=[('スキーマの USAGE', '中の表に触るための入口です。表の権限と合わせて付けます。'), ('ロールをロールへ', 'sales_rw は、sales_ro の権限を引き継ぎます。'), ('人にはロールを渡す', '表が増えても、人の側の設定は変わりません。')]),
 table=dict(title='Redshift の権限は、**どこまで細かくするか**で選ぶ', sec='Amazon Redshift ・ 権限の単位', head=('単位', '書き方', '例'), hi=(0,), rows=[('ロール', 'GRANT … TO ROLE、GRANT ROLE … TO', '役割ごとにまとめる'), ('グループ', 'GRANT … TO GROUP', '昔からの方法。ロールは重ねられ、システム権限も付けられる'), ('列', 'GRANT SELECT (列, 列) ON 表', '電話番号の列だけ見せない'), ('行', 'CREATE RLS POLICY', '自分の店の行だけ見せる')]),
 quiz=[dict(q='Redshift を使う 20 人が、閲覧だけの人と、書き込みもする人に分かれます。異動も多いです。管理の手間がいちばん少ないのは、どれですか。', a='閲覧用と書き込み用のロールを作り、閲覧用を書き込み用に渡し、人にはロールを渡す',
   w=[('1 人ずつ、表ごとに GRANT する', '人と表の数だけ設定が増えます。'), ('全員で 1 つの DB ユーザーを共有する', '誰が何をしたかが分からなくなります。'), ('全員をスーパーユーザーにし、使い方を文書で決める', '最小権限になりません。')], why='ロールに権限をまとめ、ロールをロールに渡すと、読む権限を引き継げます。'),
  dict(q='analyst01 に SELECT ON sales.orders を GRANT しましたが、「スキーマへの権限がない」というエラーで読めません。何を足しますか。', a='GRANT USAGE ON SCHEMA sales',
   w=[('GRANT CREATE ON SCHEMA sales', '表を作る権限で、読むには要りません。'), ('GRANT ROLE sys:superuser', '広すぎる権限です。'), ('analyst01 の IAM ポリシーに redshift:*', 'データベースの中の権限は、IAM のポリシーでは付きません。')], why='表を読むには、表の SELECT に加えて、その表が入っているスキーマの USAGE が要ります。')],
 skills=['S3', 'S5'], kw=('Redshift の権限を役割ごとに', 'CREATE ROLE・GRANT ROLE（RBAC）', 'Redshift'),
 src=[('Redshift のロールベースのアクセス制御', U + 'redshift/latest/dg/t_Roles.html'), ('ロールを作る手順', U + 'redshift/latest/dg/r_tutorial-RBAC.html'), ('システム定義のロール', U + 'redshift/latest/dg/r_roles-default.html')])

# ---------- ケース 6
D.case('店ごとに表をコピーする', '行レベルのセキュリティ', '店長には、自分の店の売上の行だけを見せたい',
 bad=dict(spec='users:3 人の店長|自分の店だけ -> !redshift:店ごとの表|コピーを 3 つ -> !glue:毎晩の複製|ずれる・忘れる', chip_items=['店が増えるたびに、表とジョブが増える', '元の表と数字が合わない日がある']),
 good=dict(spec='users:3 人の店長|DB ユーザー -> *role:⑥行のポリシー|店のコードで判定 -> *redshift:売上の表|1 つだけ', chip_items=['同じ SQL で、見える行だけが変わる', 'コピーも、複製のジョブも要らない']),
 problem='見せる行を分けるために表をコピーしているので、複製のジョブが止まると数字がずれ、店が増えるほど表も増えます',
 key='「同じ表で、人ごとに見える行を変える」「Redshift」→ 行レベルのセキュリティ（RLS）',
 story='ケース5 で、役割ごとの権限はまとまりました。すると店長たちから「自分の店の売上を見たい」と頼まれました。ほかの店の数字は見せられません。担当者は、店ごとに表をコピーしてしのいでいました。',
 mech=dict(title='ポリシーを付けた表は、**既定で何も見えない**', rows=[
   F('同じ SQL でも、返る行が違う', Flow('users:港店の店長|SELECT * -[①]-> *role:行のポリシー|store = 港 -[②]-> redshift:売上の表|全店の行 ;; users:経理|ポリシーなし -[③]-> role:ポリシーが付かない|既定は拒否 -x[0 行]-> redshift:売上の表 |同じ表'), color='purple'),
   [F('設定の順番', Chips('④ CREATE RLS POLICY', 'ATTACH RLS POLICY … TO ROLE', 'ALTER TABLE … ROW LEVEL SECURITY ON'), color='blue', w=1.3),
    F('例外', Cards(('⑤IGNORE RLS', '全店を見る人のロールに付ける')), color='amber')]],
  steps=['港店の店長が SELECT * を実行すると、Redshift がロールに付いたポリシーを探します。', 'ポリシーの条件（店のコードが「港」）に合う行だけが返ります。SQL を書き換える必要はありません。', '行レベルのセキュリティを ON にした表では、ポリシーが付いていない人には 1 行も見えません。', 'ポリシーを作り、ロールに付け、表の設定を ON にする、の順で進めます。sys:secadmin のロールで行います。', '全店を見る本部のロールには、IGNORE RLS を付けます。']),
 code=dict(title='店長のロールに、**港店の行だけ**を見せる', sec='Amazon Redshift ・ 行レベルのセキュリティ', cap='sys:secadmin のロールを持つユーザーが実行する、行レベルのセキュリティの SQL',
  src="CREATE RLS POLICY only_minato\nWITH (store_code VARCHAR(10)) ①\nUSING (store_code = 'MINATO');\n\nATTACH RLS POLICY only_minato\n  ON sales.orders\n  TO ROLE store_minato; ②\n\nALTER TABLE sales.orders ROW LEVEL SECURITY ON; ③\n\n-- 本部は全店を見る\nGRANT IGNORE RLS TO ROLE head_office;",
  notes=[('判定に使う列', 'WITH に表の列を書き、USING の条件に合う行だけを見せます。'), ('ロールに付ける', '表とロールの組に付けます。人が増えても、ロールを渡すだけです。'), ('ON にして効く', 'ON にした瞬間から、ポリシーの無い人には何も見えなくなります。')]),
 table=dict(title='行のポリシーが**効く操作・効かない操作**', sec='行レベルのセキュリティ ・ 決まり', head=('場面', 'どうなるか'), hi=(0,), rows=[('SELECT・UPDATE・DELETE', 'ポリシーが効く'), ('INSERT・COPY', 'ポリシーは効かない。書き込みの権限で決まる'), ('ポリシーの無い人', '1 行も見えない（既定は拒否）'), ('IGNORE RLS を持つロール', 'すべての行が見える'), ('外部テーブル', '付けられない。Lake Formation のデータフィルターで絞る')]),
 quiz=[dict(q='Redshift の 1 つの売上の表を、3 人の店長が使います。それぞれ自分の店の行だけを見せ、店が増えても手間を増やしたくありません。どうしますか。', a='行レベルのセキュリティのポリシーを作り、店ごとのロールに付ける',
   w=[('店ごとにクラスターを分け、データを複製する', '費用と複製の手間が増えます。'), ('列レベルの GRANT で、店のコードの列を隠す', '列が隠れるだけで、ほかの店の行は見えます。'), ('店長に、WHERE で自分の店に絞るよう頼む', '絞らなければ、全店が見えてしまいます。')], why='行レベルのセキュリティは、同じ表と同じ SQL のまま、人やロールごとに見える行を変えます。'),
  dict(q='ALTER TABLE … ROW LEVEL SECURITY ON を実行したら、店長は正しく見えていますが、経理の担当者には 1 行も返らなくなりました。原因と直し方はどれですか。', a='経理のロールにポリシーが付いていない。全店を見る条件のポリシーを付けるか、IGNORE RLS を許す',
   w=[('経理の SELECT 権限が自動で外れた。GRANT し直す', '権限が無ければ、0 行ではなくエラーになります。'), ('表のデータが消えた。スナップショットから戻す', '店長には見えているので、データは残っています。'), ('VACUUM が済んでいない。実行して待つ', '見える行とは関係がありません。')], why='ON にした表では、ポリシーの付いていない人には、既定の拒否が当たり、何も見えません。')],
 skills=['S3'], kw=('同じ表で、人ごとに見える行を変える（Redshift）', '行レベルのセキュリティ（RLS）', 'Redshift'),
 src=[('行レベルのセキュリティ', U + 'redshift/latest/dg/t_rls.html'), ('行レベルのセキュリティの例', U + 'redshift/latest/dg/t_rls-example.html'), ('使うときの注意', U + 'redshift/latest/dg/t_rls_usage.html')])

# ---------- ケース 7
D.case('バケットポリシーで表を守る', 'Lake Formation で許可する', 'S3 の上の表を、表と列の単位で許可したい',
 bad=dict(spec='users:分析の担当者|Athena で SQL -> !s3:バケットポリシー|パスで許可 -> !s3:顧客の表|電話番号も見える', chip_items=['ファイルの単位でしか分けられない', 'ポリシーが 20 KB の上限に近づく']),
 good=dict(spec='users:分析の担当者|Athena で SQL -> *lakeformation:⑦Lake Formation|SELECT を許可 -> *s3:顧客の表|3 つの列だけ', chip_items=['表と列の名前で許可できる', 'Athena・EMR・Redshift Spectrum に同じ許可']),
 problem='S3 のポリシーで分けられるのは、パスまでです。1 つのファイルに入っている電話番号の列だけを隠すことはできません',
 key='「データレイク」「表や列の単位で」「一か所で管理」→ AWS Lake Formation',
 story='Redshift の中は、ケース6 で整いました。次は S3 のデータレイクです。Athena で顧客の表を使いたい人が増え、バケットポリシーにパスを足し続けていましたが、「電話番号の列は見せない」という決まりだけは守れませんでした。',
 mech=dict(title='データを読むための**鍵を、Lake Formation が渡す**', rows=[
   F('Athena が表を読むまで', Flow('users:分析の担当者|SELECT -[①]-> athena:Athena|表の名前で確認 <-[②③]-> *lakeformation:Lake Formation|許可を調べる'.replace('②③', '②許可と 認証情報')), color='blue'),
   F('登録した場所のデータ', Flow('athena:Athena |一時的な認証情報 -[③許された列だけ]-> s3:売上のデータレイク|登録した S3 の場所 -- role:登録に使うロール|S3 を読める'), color='green'),
   F('準備で必要なもの', Chips('④ S3 の場所を登録する', '表の定義は Glue Data Catalog', '⑤ 使う人の IAM に lakeformation:GetDataAccess'), color='amber')],
  steps=['担当者は、いつもどおり Athena で SQL を実行します。S3 のファイルのパスは意識しません。', 'Lake Formation が、その人に、その表と列の SELECT があるかを調べ、あれば一時的な認証情報を渡します。', 'Athena は、その認証情報で S3 を読み、許された列だけを返します。', '先に、データの入った S3 の場所を、読み書きできる IAM ロールと一緒に登録しておきます。', '使う人の IAM ポリシーには、S3 の許可ではなく lakeformation:GetDataAccess を付けます。S3 を直接読む許可は外します。']),
 code=dict(title='顧客の表の、**3 つの列だけ**を許可する', sec='AWS Lake Formation ・ 列の許可', cap='AWS CLI で、分析の担当者のロールに、顧客の表の 3 つの列の SELECT を付けるもの',
  src='aws lakeformation register-resource \\ ①\n  --resource-arn arn:aws:s3:::minato-lake/customers \\\n  --role-arn arn:aws:iam::111122223333:role/LakeAccess\n\naws lakeformation grant-permissions \\\n  --principal DataLakePrincipalIdentifier=\\\narn:aws:iam::111122223333:role/Analyst \\\n  --permissions SELECT \\ ②\n  --resource file://columns.json\n\n# columns.json\n{"TableWithColumns": {\n  "DatabaseName": "minato", "Name": "customers",\n  "ColumnNames": ["id", "city", "last_order"]}} ③',
  notes=[('場所を登録する', 'この場所のデータへは、Lake Formation が認証情報を渡すようになります。'), ('SELECT を許す', '表の許可には、SELECT・INSERT・DELETE・ALTER・DROP・DESCRIBE があります。'), ('列を選ぶ', '電話番号の列は書いていないので、Athena の結果に出てきません。')]),
 table=dict(title='S3 の表を読むには、**3 つがそろう**必要がある', sec='AWS Lake Formation ・ 必要な許可', head=('そろえるもの', '決める場所', '無いとどうなるか'), hi=(0,), rows=[('表や列の SELECT', 'Lake Formation', '表が見えない、または読めない'), ('lakeformation:GetDataAccess', '使う人の IAM ポリシー', '認証情報をもらえず、失敗する'), ('S3 を読めるロール', '場所を登録するとき', 'Lake Formation がデータに届かない'), ('S3 を直接読む許可', '付けない', '付けると、Lake Formation を通らずに読めてしまう')]),
 quiz=[dict(q='S3 のデータレイクに顧客の表があります。Athena・EMR・Redshift Spectrum のどれから使っても、電話番号の列を見せたくありません。一か所で管理するには、どうしますか。', a='S3 の場所を Lake Formation に登録し、見せる列だけの SELECT を許可する',
   w=[('サービスごとに IAM ポリシーを作り、列の名前を書く', 'IAM のポリシーでは、表の列を絞れません。'), ('バケットポリシーで、電話番号の列を拒否する', 'バケットポリシーは、ファイルの中の列を見分けられません。'), ('電話番号を消した表を、サービスごとにコピーする', 'コピーの数だけ、作り直しとずれの心配が増えます。')], why='Lake Formation は、表・列の許可を一か所に持ち、対応するサービスに同じように効かせます。'),
  dict(q='Lake Formation で列を絞ったのに、担当者が S3 のコンソールから元のファイルを開けてしまいます。原因はどれですか。', a='担当者の IAM ポリシーに、そのバケットを直接読む許可が残っている',
   w=[('Lake Formation の許可が反映されるまで、1 日かかる', '反映の遅れでは、直接読めることを説明できません。'), ('Glue Data Catalog の表の定義が古い', '表の定義は、S3 を直接読むときには使われません。'), ('Athena のワークグループの設定が違う', 'Athena を通っていません。')], why='Lake Formation は、S3 を直接呼ぶ操作までは止めません。使う人の IAM から、S3 を直接読む許可を外します。')],
 skills=['S4'], kw=('データレイクの表・列の許可を一か所で', 'AWS Lake Formation', 'Lake Formation'),
 src=[('データへのアクセスの制御', U + 'lake-formation/latest/dg/access-control-underlying-data.html'), ('Lake Formation の許可の一覧', U + 'lake-formation/latest/dg/lf-permissions-reference.html')])
# ---------- ケース 8
D.case('昔の許可が残ったまま', '既定の許可を外す', 'Lake Formation で許可した人だけに、表を読ませたい',
 bad=dict(spec='users:許可のない人|IAM は glue:* -> !gluecatalog:Data Catalog|既定の許可が残る -> !s3:給与の表|読めてしまう', chip_items=['IAMAllowedPrincipals に Super が付いている', '新しい表にも、同じ許可が付く']),
 good=dict(spec='users:許可のない人|IAM は glue:* -x-> *lakeformation:⑧Lake Formation|許可がなければ拒否 -> s3:給与の表|許可した人だけ', chip_items=['Super を取り消してから、必要な人に許可', '新しい表の既定の許可も外す']),
 problem='表には、最初から IAMAllowedPrincipals への Super が付いています。残っている間は、IAM の許可だけで表が読めてしまいます',
 key='「Lake Formation で許可していない人が読める」→ IAMAllowedPrincipals の Super を取り消す',
 story='ケース7 で、Lake Formation を使い始めました。ところが、許可した覚えのない担当者が、給与の表まで Athena で読めています。調べると、どの表にも IAMAllowedPrincipals という見慣れない許可が付いていました。',
 mech=dict(title='既定の許可が残る表は、**IAM だけ**で読める', rows=[
   [F('切り替える前', Flow('users:IAM だけの人|glue:GetTable -[①]-> !gluecatalog:給与の表|既定の許可が残る -> !s3:データ|読める'), color='red'),
    F('切り替えた後', Flow('users:IAM だけの人|glue:GetTable -x-> *lakeformation:給与の表|許可は個別に ④'.replace(' ④', '') + ' -> s3:データ|許可した人'), color='green')],
   F('安全に切り替える順番', Tbl(('順番', 'すること', '忘れると'), ('②先に許可', '今使っている人とジョブに、Lake Formation の許可を付ける', '取り消した瞬間に、夜のジョブが止まる'), ('③取り消し', 'データベースと表から、IAMAllowedPrincipals の Super を外す', 'IAM だけで読めるまま'), ('④既定を変える', '新しい表に付く既定の許可を、設定で外す', '新しい表が、また IAM だけで読める'), w0=[.8, 2.3, 1.8]), color='blue')],
  steps=['もとからある表には、IAMAllowedPrincipals というグループに Super が付いています。IAM の許可がある人は、全員が読めます。昔の動きを変えないための既定です。', '取り消す前に、今使っている人とジョブへ、Lake Formation の許可を付けます。', 'データベースと表の両方から、このグループの Super を取り消します。ここから、Lake Formation の許可だけで決まります。', 'Data Catalog の設定で、新しいデータベースと表に付く既定の許可も外します。']),
 code=dict(title='昔の許可を**取り消し**、残りがないかを確かめる', sec='AWS Lake Formation ・ 既定の許可の取り消し', cap='AWS CLI で、給与の表の IAMAllowedPrincipals の許可を取り消し、確かめるもの',
  src='aws lakeformation revoke-permissions \\\n  --principal \\\n    DataLakePrincipalIdentifier=IAM_ALLOWED_PRINCIPALS \\ ①\n  --permissions ALL \\ ②\n  --resource \'{"Table":\n    {"DatabaseName":"minato","Name":"payroll"}}\'\n\naws lakeformation list-permissions \\ ③\n  --resource \'{"Table":\n    {"DatabaseName":"minato","Name":"payroll"}}\'',
  notes=[('取り消す相手', '画面では IAMAllowedPrincipals と表示されるグループです。'), ('ALL は Super', '画面の Super は、CLI では ALL と書きます。'), ('残りを確かめる', '意図した人だけが並んでいるかを見ます。')]),
 table=dict(title='切り替え方は、**止めてよいか**で選ぶ', sec='AWS Lake Formation ・ 切り替え方', head=('方法', 'どうなるか', '向いている場面'), hi=(1,), rows=[('Super をまとめて取り消す', 'その表は、全員が Lake Formation の許可で決まる', '使う人とジョブが全部分かっている'), ('ハイブリッドアクセスモード', '選んだ人だけが Lake Formation、ほかの人は IAM のまま', '動いているジョブを止めずに、少しずつ移す'), ('そのままにする', '全員が IAM だけで読める', 'Lake Formation を使わない')]),
 quiz=[dict(q='Lake Formation で給与の表を経理だけに許可しましたが、ほかの担当者も Athena で読めます。担当者の IAM には glue:* と S3 の許可があります。まず何をしますか。', a='給与の表と、そのデータベースから、IAMAllowedPrincipals の Super を取り消す',
   w=[('経理への許可を、もう一度付け直す', '経理の許可は効いています。ほかの人が読めることが問題です。'), ('Athena のワークグループを、経理だけに分ける', 'ほかのワークグループからは読めるままです。'), ('Glue のクローラーをもう一度動かす', '表の定義が更新されるだけです。')], why='IAMAllowedPrincipals に Super がある表は、IAM の許可だけで読めます。取り消すと、Lake Formation の許可で決まるようになります。'),
  dict(q='IAMAllowedPrincipals の許可を取り消した夜、Glue のジョブが表を読めずに失敗しました。止めずに移すには、どうすべきでしたか。', a='先にジョブのロールへ Lake Formation の許可を付けるか、ハイブリッドアクセスモードで少しずつ移す',
   w=[('ジョブのロールに AdministratorAccess を付けてから取り消す', '広すぎます。IAM の許可だけでは、表は読めません。'), ('夜ではなく昼に取り消す', '失敗する時刻が変わるだけです。'), ('S3 の場所の登録をやめる', '列や表の許可が、効かなくなります。')], why='取り消すと、許可の無いジョブはすぐに読めなくなります。先に許可を付けます。ハイブリッドアクセスモードなら、選んだ人だけを移せます。')],
 skills=['S4'], kw=('Lake Formation で許可していないのに読める', 'IAMAllowedPrincipals の Super を取り消す', 'Lake Formation'),
 src=[('ハイブリッドアクセスモード', U + 'lake-formation/latest/dg/hybrid-access-workflow.html'), ('Lake Formation の許可の一覧', U + 'lake-formation/latest/dg/lf-permissions-reference.html')])

# ---------- ケース 9
D.case('隠した表を別に作る', 'データフィルターを使う', '港店の行だけを、電話番号を除いて、分析会社に見せたい',
 bad=dict(spec='s3:顧客の表|全店・全列 -> !glue:毎晩のジョブ|消して書き出す -> !s3:渡す用の表|相手の数だけ', chip_items=['相手が増えると、表もジョブも増える', '列が増えた日に、消し忘れが出る']),
 good=dict(spec='s3:顧客の表|1 つだけ -> *lakeformation:⑨データフィルター|行と列を指定 -> *athena:Athena|港店・電話なし', chip_items=['行の条件と、除く列を 1 つにまとめる', '同じ表から、相手ごとに違う見え方']),
 problem='隠した表を別に作っているので、相手の数だけジョブが増えます。元の表に列が増えると、消し忘れたまま渡してしまいます',
 key='「S3 の表の行と列を絞る」「コピーせずに」→ Lake Formation のデータフィルター（セルレベル）',
 story='ケース8 で、許可した人だけが表を読めるようになりました。次に、港店の売上を分析会社に見てもらうことになりました。ほかの店の行と、電話番号の列は見せられません。担当者は、毎晩、消した表を書き出そうとしていました。',
 mech=dict(title='行と列の**交わる所だけ**が見える', rows=[
   F('同じ表への問い合わせ', Flow('users:分析会社のロール|SELECT * -[①]-> athena:Athena|許可を確認 <-[②]-> *lakeformation:データフィルター|港店・電話以外 <-> s3:顧客の表|全店・全列'), color='blue'),
   [F('元の表と、見える範囲', Tbl(('店', 'お客様', '電話', '購入額'), ('港店', '101', '✕ 見えない', '3,200'), ('港店', '102', '✕ 見えない', '1,850'), ('山手店 ✕', '✕', '✕', '✕'), hi=(0, 1)), color='green', w=1.5),
    F('絞り方は 3 通り', Cards(('③列レベル', '列を選び、行はすべて'), ('行レベル', '行の条件だけ。列はすべて'), ('ok:セルレベル', '行の条件と列の両方'), cols=1), color='purple')]],
  steps=['分析会社のロールが、Athena で SELECT * を実行します。', 'Lake Formation のデータフィルターが、行の条件（港店）と、除く列（電話番号）を当てます。元の表は 1 つのままです。', '列だけ、行だけ、両方の 3 通りを作れます。Athena・EMR・Redshift Spectrum のどれから読んでも、同じように絞られます。', 'データフィルターに付けられる許可は SELECT だけです。書き込みの許可とは一緒に使えません。']),
 code=dict(title='**港店の行**から、**電話番号の列**を除くフィルター', sec='AWS Lake Formation ・ データフィルター', cap='AWS CLI の create-data-cells-filter に渡す、セルレベルのフィルターの JSON',
  src='aws lakeformation create-data-cells-filter \\\n  --table-data file://filter.json\n\n# filter.json\n{\n  "TableCatalogId": "111122223333",\n  "DatabaseName": "minato",\n  "TableName": "customers",\n  "Name": "minato-store-no-phone", ①\n  "RowFilter": {\n    "FilterExpression": "store_code=\'MINATO\'" ②\n  },\n  "ColumnWildcard": {\n    "ExcludedColumnNames": ["phone"] ③\n  }\n}',
  notes=[('フィルターの名前', 'SELECT を許可するときに、表の代わりにこの名前を指します。'), ('行の条件', 'SQL の WHERE と同じ書き方です。文字は一重引用符で囲みます。'), ('除く列', '列を並べて選ぶときは、ColumnNames を使います。')]),
 table=dict(title='行と列の絞り方は、**データの場所**で選ぶ', sec='行と列を絞る方法の選び方', head=('データの場所', '列を絞る', '行を絞る'), hi=(1,), rows=[('Redshift の中の表', '列を指定した GRANT', '行レベルのセキュリティ'), ('S3 の表（Data Catalog）', 'Lake Formation のデータフィルター', 'Lake Formation のデータフィルター'), ('DynamoDB', 'IAM の条件 dynamodb:Attributes', 'IAM の条件 dynamodb:LeadingKeys')]),
 quiz=[dict(q='S3 のデータレイクの顧客の表から、港店の行だけを、電話番号を除いて分析会社に見せます。データは複製しません。どうしますか。', a='行の条件と除く列を書いたデータフィルターを作り、分析会社のロールに SELECT を許可する',
   w=[('Glue のジョブで、条件に合う表を毎晩書き出す', '複製が増え、ずれと消し忘れが起きます。'), ('S3 のアクセスポイントで、電話番号の列を拒否する', 'アクセスポイントは、パスまでしか絞れません。'), ('Redshift の行レベルのセキュリティを、S3 の外部テーブルに付ける', '外部テーブルには付けられません。')], why='Lake Formation のデータフィルターは、行の条件と列の選択を合わせて、セルの単位で絞ります。'),
  dict(q='次のフィルターを付けた担当者に見えるのは、どれですか。', code='"RowFilter": {"AllRowsWildcard": {}},\n"ColumnWildcard": {"ExcludedColumnNames": ["phone"]}', a='すべての行の、phone 以外のすべての列',
   w=[('phone の列だけの、すべての行', 'Excluded は、除く列の意味です。'), ('phone が空の行だけ', '行の条件は「すべて」です。'), ('何も見えない', '除くのは phone だけです。')], why='AllRowsWildcard は行を絞らない指定で、ExcludedColumnNames は除く列です。列レベルのフィルターになります。')],
 skills=['S4'], kw=('S3 の表の行と列を、コピーせずに絞る', 'Lake Formation のデータフィルター', 'Lake Formation'),
 src=[('データフィルターとセルレベルのセキュリティ', U + 'lake-formation/latest/dg/data-filtering.html'), ('aws lakeformation create-data-cells-filter', U + 'cli/latest/reference/lakeformation/create-data-cells-filter.html')])

# ---------- ケース 10
D.case('全ジョブが同じロール', 'ランタイムロールで分ける', '1 つの EMR クラスターで、チームごとに読める表を分けたい',
 bad=dict(spec='users:2 つのチーム|ステップを送る -> !emr:EMR クラスター|共通のロール -> !s3:すべての表|どちらも読める', chip_items=['インスタンスプロファイルを全員で共有', 'チームごとにクラスターを分けると、高い']),
 good=dict(spec='users:2 つのチーム|ロールを指定 -> *emr:⑩ステップごと|ランタイムロール -> *lakeformation:自分の表だけ|Lake Formation', chip_items=['クラスターは 1 つのまま', '記録にも、チームのロールが残る']),
 problem='EMR のジョブは、クラスターのインスタンスプロファイルで S3 を読みます。1 つを共有すると、どのチームもすべての表を読めます',
 key='「1 つの EMR クラスターを複数のチームで」「ジョブごとに権限」→ ランタイムロール',
 story='ケース9 まで、Athena で読む人の許可は整いました。残っていたのは EMR です。商品チームと経理チームが 1 つのクラスターを使っていて、どちらのジョブも同じロールで動くので、商品チームの Spark から給与の表が読めました。',
 mech=dict(title='ステップごとに、**別のロール**で動く', rows=[
   F('1 つのクラスターを 2 つのチームで使う', Flow('users:商品チーム|--execution-role-arn -[①]-> *role:ProductRole|ランタイムロール -[②]-> *emr:商品のステップ|Spark -[③]-> s3:商品の表|読める ;; users:経理チーム|--execution-role-arn -[①]-> *role:FinanceRole|ランタイムロール -[②]-> *emr:経理のステップ|Spark -[③]-> s3:給与の表|読める'), color='blue'),
   F('使うための準備', Chips('④ セキュリティ設定で EnableApplicationScopedIAMRole を true', 'インスタンスプロファイルに sts:AssumeRole と sts:TagSession', '⑤ 送る人の IAM で、使えるロールを制限'), color='amber')],
  steps=['チームは、ステップを送るときに --execution-role-arn で自分のロールを指定します。', 'クラスターのロールが、指定されたロールを引き受けて、そのステップを動かします。', 'データを読むときは、ランタイムロールの許可で判定されます。Lake Formation と組み合わせると、列や行の単位でも絞れます。', 'EMR 6.7.0 以降で、セキュリティ設定を有効にしたクラスターを使います。', '条件キー elasticmapreduce:ExecutionRoleArn で、チームが使えるロールを決めておきます。ほかのチームのロールは指定できません。']),
 code=dict(title='ステップを送るときに、**ロールを指定**する', sec='Amazon EMR ・ ランタイムロール', cap='EMR のセキュリティ設定の JSON と、ランタイムロールを付けてステップを送る AWS CLI',
  src='# セキュリティ設定\n{"AuthorizationConfiguration": {\n  "IAMConfiguration": {\n    "EnableApplicationScopedIAMRole": true ①\n}}}\n\n# 商品チームのステップ\naws emr add-steps --cluster-id j-EXAMPLE \\\n  --steps file://product-step.json \\\n  --execution-role-arn \\ ②\n    arn:aws:iam::111122223333:role/ProductRole\n\n# ProductRole の信頼ポリシー（クラスターのロールを信頼）\n"Principal": {"AWS":\n  "arn:aws:iam::111122223333:role/EMR_EC2_DefaultRole"}, ③\n"Action": ["sts:AssumeRole", "sts:TagSession"]',
  notes=[('クラスターで有効にする', 'クラスターを作るときのセキュリティ設定に書きます。'), ('ステップのロール', 'このステップだけが、ProductRole の権限で動きます。'), ('引き受けを許す', 'クラスターのロールが引き受けられるように、信頼ポリシーに書きます。')]),
 table=dict(title='EMR に関わるロールは、**役目が違う**', sec='Amazon EMR ・ ロールの種類', head=('ロール', '誰が使うか', '何のためか'), hi=(2,), rows=[('サービスロール', 'EMR のサービス', 'EC2 の起動など、クラスターを用意する'), ('インスタンスプロファイル', 'クラスターの EC2', 'ノードの上のプログラムが、AWS を呼ぶ'), ('ランタイムロール', '1 つのステップや問い合わせ', 'ジョブごとに、読めるデータを分ける'), ('自動スケーリングのロール', 'EMR の自動スケーリング', 'ノードを増やす・減らす')]),
 quiz=[dict(q='2 つのチームが 1 つの EMR クラスターで Spark のステップを動かします。費用を増やさず、チームごとに読めるデータを分けるには、どうしますか。', a='ランタイムロールを有効にし、チームごとのロールを指定してステップを送る',
   w=[('チームごとに EMR クラスターを作る', '分けられますが、クラスターの費用が増えます。'), ('インスタンスプロファイルに、両方のチームの許可を足す', 'どちらのチームも、両方のデータを読めます。'), ('Spark のコードで、読む表を確認する', 'コードを変えれば読めるので、権限の制限になりません。')], why='ランタイムロールを使うと、同じクラスターの上でも、ステップごとに別の権限で動きます。'),
  dict(q='ランタイムロールを付けたステップが「ロールを引き受けられない」と失敗します。どこを確かめますか。', a='ランタイムロールの信頼ポリシーが、クラスターのインスタンスプロファイルのロールを信頼しているか',
   w=[('Lake Formation の表に、LF-Tag が付いているか', 'データを読む前の、引き受けの段階のエラーです。'), ('S3 のバケットで、バージョニングが有効か', 'ロールの引き受けとは関係がありません。'), ('ステップの Spark のメモリが足りているか', 'メモリの不足なら、別のエラーになります。')], why='インスタンスプロファイルのロールが、ランタイムロールを sts:AssumeRole で引き受けます。両方に許可が要ります。')],
 skills=['S4', 'S5'], kw=('1 つの EMR クラスターで、ジョブごとに権限', 'ランタイムロール', 'EMR'),
 src=[('EMR のステップのランタイムロール', U + 'emr/latest/ManagementGuide/emr-steps-runtime-roles.html'), ('EMR と Lake Formation', U + 'emr/latest/ManagementGuide/emr-lake-formation.html')])

# ---------- ケース 11
D.case('表を 1 つずつ許可する', 'LF-Tag でまとめて許可', '毎週増える表に、許可を付け直さずに済ませたい',
 bad=dict(spec='gluecatalog:120 個の表|毎週増える -> !ci-list:表の名前で許可|人 × 表 -> !users:8 つのチーム|付け忘れで止まる', chip_items=['新しい表のたびに、8 回の許可', '誰に何を許したか、追えない']),
 good=dict(spec='gluecatalog:120 個の表|タグを付ける -> *lakeformation:⑪LF-Tag|部門 = 販売 -> *users:8 つのチーム|タグに SELECT', chip_items=['新しい表は、データベースのタグを引き継ぐ', '許可は、タグに 1 回だけ']),
 problem='表の名前で許可しているので、許可の数が「チームの数 × 表の数」で増えます。新しい表は、許可を付けるまで誰も読めません',
 key='「表が増え続ける」「許可の数を減らす」「Lake Formation」→ LF-Tag（タグベースのアクセス制御）',
 story='ケース10 までで、読む側のしくみはそろいました。一方で、データレイクの表は 120 個を超え、毎週増えています。新しい表ができるたびに 8 つのチームへ許可を付ける作業が、担当者の月曜の仕事になっていました。',
 mech=dict(title='タグは、**上から下へ**引き継がれる', rows=[
   [F('表の側：タグを付ける', Flow('gluecatalog:販売のデータベース|部門=販売、機密=低い -[① 引き継ぐ]-> gluecatalog:注文の表|部門=販売、機密=低い -[②上書き]-> *ci-list:電話番号の列|機密=高い'), color='green')],
   F('人の側：タグに許可する', Flow('users:販売チーム|ロール <-[③]-> *lakeformation:部門=販売 と 機密=低い|両方に合うもの -[④]-> gluecatalog:注文の表|電話番号は見えない'), color='blue'),
   F('許可の数（例：8 チーム、120 個の表）', Tbl(('方法', '数え方', '新しい表が増えたとき'), ('表の名前で許可', 'チーム × 表 ＝ 960', '8 回の許可'), ('LF-Tag', 'タグ付け ＋ チームへの許可', 'データベースのタグを引き継ぐので、0 回'), hi=(1,), w0=[1, 1.5, 2]), color='purple')],
  steps=['データベースに「部門=販売」と「機密=低い」のタグを付けると、中の表と列に引き継がれます。', '電話番号の列だけは、「機密=高い」で上書きします。', '販売チームには、「部門=販売」と「機密=低い」の両方に合うものへの SELECT を許可します。違うキーどうしは「かつ」、同じキーの値どうしは「または」です。', '注文の表は読めますが、電話番号の列は見えません。新しい表は、置いた時点から同じ許可になります。'], H=750),
 code=dict(title='**タグの組み合わせ**に、SELECT を許可する', sec='AWS Lake Formation ・ LF-Tag', cap='AWS CLI で、LF-Tag を作り、データベースに付け、販売チームのロールに許可するもの',
  src='aws lakeformation create-lf-tag \\\n  --tag-key department --tag-values sales finance\n# sensitivity（low と high）も、同じように作る\n\naws lakeformation add-lf-tags-to-resource \\ ①\n  --resource \'{"Database":{"Name":"sales"}}\' \\\n  --lf-tags TagKey=department,TagValues=sales \\\n            TagKey=sensitivity,TagValues=low\n\naws lakeformation grant-permissions \\\n  --principal DataLakePrincipalIdentifier=$SALES_ROLE \\\n  --permissions SELECT \\\n  --resource \'{"LFTagPolicy": { ②\n    "ResourceType": "TABLE",\n    "Expression": [\n      {"TagKey":"department","TagValues":["sales"]}, ③\n      {"TagKey":"sensitivity","TagValues":["low"]}]}}\'',
  notes=[('データベースに付ける', '中の表と列に引き継がれます。表や列で上書きもできます。'), ('表の名前を書かない', 'タグの条件に合う表が、すべて対象になります。'), ('2 つのキーは「かつ」', '部門が販売で、しかも機密が低いものだけを読めます。')]),
 table=dict(title='認可の 3 つの方法は、**何で判定するか**が違う', sec='ロールベース・タグベース・属性ベース', head=('方法', '判定するもの', 'AWS での例', '向いている場面'), hi=(1,), rows=[('ロールベース（RBAC）', '人の役割', 'IAM のロール、Redshift のロール', '役割の数が決まっている'), ('タグベース（LF-TBAC）', 'データに付けたタグ', 'Lake Formation の LF-Tag', '表が増え続けるデータレイク'), ('属性ベース（ABAC）', '人とリソースの両方の属性', 'IAM の aws:PrincipalTag', 'プロジェクトやチームが増え続ける')]),
 quiz=[dict(q='Glue Data Catalog の表が毎週増えます。8 つのチームへの許可を、新しい表のたびに付け直さずに済ませたいです。どうしますか。', a='データベースに LF-Tag を付け、チームのロールには LF-Tag への許可を付ける',
   w=[('新しい表ができたら、Lambda で 8 チーム分の許可を付ける', '動きますが、しくみを自分で守ることになります。'), ('全チームに、すべての表への Super を許可する', '最小権限になりません。'), ('S3 のオブジェクトにタグを付け、IAM の条件で判定する', '表や列の単位では絞れません。')], why='LF-Tag は、データベースから表と列へ引き継がれます。許可はタグに対して 1 回で済みます。'),
  dict(q='販売チームには「department=sales かつ sensitivity=low」への SELECT を許可しました。sales のデータベースに置いた新しい表が読めません。表の sensitivity には、何も付いていません。原因はどれですか。', a='sensitivity のタグが付いていないので、2 つの条件の両方には合わない',
   w=[('LF-Tag は、表には引き継がれない', 'データベースから表と列へ引き継がれます。'), ('LF-Tag の許可は、作った日の表にだけ効く', '後からできた表にも効きます。'), ('条件が 2 つあると、どちらか 1 つに合えばよい', 'それなら読めるはずです。違うキーは「かつ」です。')], why='違うキーの条件は「かつ」です。データベースに sensitivity=low を付けておけば、新しい表にも引き継がれます。')],
 skills=['S4', 'S5'], kw=('増え続ける表に、許可を付け直さない', 'LF-Tag（タグベースのアクセス制御）', 'Lake Formation'),
 src=[('LF-Tag によるアクセス制御', U + 'lake-formation/latest/dg/tag-based-access-control.html'), ('LF-Tag の式', U + 'lake-formation/latest/dg/managing-tag-expressions.html')])

# ---------- ケース 12
D.case('案件ごとにロールを足す', 'タグで判定する（ABAC）', '案件が増えても、IAM ポリシーを書き直したくない',
 bad=dict(spec='users:開発の担当者|15 の案件 -> !role:案件ごとのロール|ポリシーも 15 -> !secrets:案件の秘密|ARN を毎回追記', chip_items=['新しい案件のたびに、ロールとポリシー', '案件が終わっても、残り続ける']),
 good=dict(spec='users:開発の担当者|project=tea -> *iam:⑫同じポリシー|タグが同じなら許可 -> *secrets:案件の秘密|project=tea', chip_items=['人とリソースの project タグを比べる', '新しい案件は、タグを付けるだけ']),
 problem='案件ごとにロールとポリシーを作っているので、案件が 1 つ増えるたびに IAM の変更が必要です。担当者の兼務にも対応しにくくなりました',
 key='「案件やチームが増え続ける」「ポリシーを変えずに」「タグが一致」→ ABAC（aws:PrincipalTag）',
 story='ケース11 で、表の許可はタグにまとまりました。同じ悩みが IAM にもありました。新商品の案件が 15 に増え、そのたびにロールとポリシーを作り、終わった案件のロールも残っていました。',
 mech=dict(title='**人のタグ**と**リソースのタグ**が同じなら許可', rows=[
   F('1 つのポリシーで、案件ごとに分かれる', Flow('users:お茶の担当者|project=tea -[①]-> *iam:同じポリシー|タグを比べる -[② 同じ]-> secrets:お茶の秘密|project=tea ;; users:お茶の担当者 |project=tea -[①]-> *iam:同じポリシー |タグを比べる -x[③ 違う]-> !secrets:海苔の秘密|project=nori'), color='blue'),
   [F('使う条件キー', Tbl(('条件キー', '比べるもの'), ('aws:PrincipalTag/project', '呼んだ人・ロールのタグ'), ('aws:ResourceTag/project', '操作されるリソースのタグ'), ('aws:RequestTag/project', '作るときに付けるタグ ④'.replace(' ④', ''))), color='purple', w=1.35),
    F('気をつけること', Cards(('④タグを変える権限', '自由に変えられると、ほかの案件に入れる'), ('⑤SAML の属性', 'セッションタグで人のタグにできる'), cols=1), color='amber')]],
  steps=['担当者が秘密を読もうとすると、IAM が担当者（ロール）の project タグを見ます。', 'リソースの project タグと同じなら、許可されます。', '違うときは、どこにも許可が書いていないのと同じになり、拒否されます。ポリシーは 1 つのままです。', 'タグを変える操作は、限られた人だけに許します。作るときに正しいタグを付けることも、aws:RequestTag の条件で必須にします。', '会社の ID プロバイダーの属性を、セッションタグとして渡すこともできます。人事の異動が、そのまま権限に反映されます。'], H=750),
 code=dict(title='案件が増えても、**書き直さない**ポリシー', sec='AWS IAM ・ 属性ベースのアクセス制御', cap='project タグが同じ秘密だけを読める IAM ポリシー',
  src='{\n  "Version": "2012-10-17",\n  "Statement": [{\n    "Effect": "Allow",\n    "Action": [\n      "secretsmanager:GetSecretValue",\n      "secretsmanager:DescribeSecret"\n    ],\n    "Resource": "*", ①\n    "Condition": {\n      "StringEquals": {\n        "aws:ResourceTag/project": ②\n          "${aws:PrincipalTag/project}" ③\n      }\n    }\n  }]\n}',
  notes=[('ARN を並べない', '範囲は、下の条件で絞ります。案件が増えても、書き足しません。'), ('秘密のタグ', '読まれる側のシークレットに付いた project の値です。'), ('呼んだ人のタグ', '実行のときに、その人やロールの project の値に置き換わります。')]),
 table=dict(title='RBAC と ABAC は、**何が増えるか**で選ぶ', sec='ロールベースと属性ベースの選び方', head=('比べる点', 'ロールベース（RBAC）', '属性ベース（ABAC）'), hi=(1,), rows=[('ポリシーの書き方', '役割ごとに、許すリソースを並べる', 'タグが一致するかを、1 つの条件で書く'), ('案件が増えたとき', 'ロールとポリシーを足す', '人とリソースにタグを付けるだけ'), ('前もって要るもの', '役割の整理', 'タグの付け方の決まりと、変える人の制限'), ('注意', '数が増えて、管理しきれなくなる', 'タグで許可できない操作もある。サービスごとに確かめる')]),
 quiz=[dict(q='新商品の案件が毎月増えます。担当者は、自分の案件のシークレットだけを読めるようにし、案件が増えても IAM ポリシーを変えたくありません。どうしますか。', a='ロールとシークレットに project タグを付け、両方の値が同じときだけ許可する条件を書く',
   w=[('案件ごとに、シークレットの ARN を書いたポリシーを作る', '案件のたびに、ポリシーを作ることになります。'), ('全員に secretsmanager:* を許し、名前の付け方で区別する', 'ほかの案件の秘密も読めます。'), ('案件ごとに、AWS アカウントのルートユーザーを渡す', 'ルートユーザーは、日常の仕事に使いません。')], why='ABAC では、aws:PrincipalTag と aws:ResourceTag を比べます。新しい案件は、タグを付けるだけで済みます。'),
  dict(q='ABAC のポリシーを付けた担当者が、自分のロールの project タグを nori に変えて、海苔の案件の秘密を読んでいました。どう防ぎますか。', a='iam:TagRole などのタグを変える操作を、管理者だけに許す',
   w=[('Condition の StringEquals を StringLike に変える', '比べ方がゆるくなり、かえって広がります。'), ('シークレットのローテーションを短くする', '新しい値も、同じように読めます。'), ('CloudTrail を無効にして、タグの値を隠す', '記録が消えるだけで、読めることは変わりません。')], why='ABAC では、タグが権限そのものです。タグを変えられる人は、権限を変えられる人と同じです。')],
 skills=['S5', 'S6'], kw=('案件が増えても、ポリシーを変えない', 'ABAC（aws:PrincipalTag と aws:ResourceTag）', 'IAM'),
 src=[('属性ベースのアクセス制御のチュートリアル', U + 'IAM/latest/UserGuide/tutorial_attribute-based-access-control.html')])

D.end()
D.build(('必要な人に、', '必要な分だけ許す'), [('AWS の操作', 'カスタムポリシー・Access Analyzer・ABAC'), ('データベースの中', 'Redshift のロールと行レベルのセキュリティ'), ('データレイクの表', 'Lake Formation・データフィルター・LF-Tag')], '次は 4.3 データの暗号化とマスキング')
