# -*- coding: utf-8 -*-
"""SAP-C03 分野1 その6（タスク 1.5：データ・ストレージ・データベース）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-1f', task='1.5', title='データとデータベースの設計', part_title='分野1 その6', task_ja='データ・ストレージ・データベースのアーキテクチャを設計する',
 hero=('使い方を先に決め、', '保存先を選ぶ'), hero_sub='S3 Tables・Apache Iceberg・MSK・EMR・Aurora Global Database・DynamoDB グローバルテーブル・FSx・ElastiCache・Lake Formation・Clean Rooms',
 intro='みなと商店グループのデータは、1 つの大きな RDS と、S3 の CSV に集まっています。分析が業務を遅くし、別のリージョンでは使えず、部門の間ではコピーが増えています。このデッキでは、分析の基盤を分ける、業務のデータベースと保存先を選ぶ、コピーせずに共有する、の 3 つを扱います。',
 how_title='データの設計は、|分析・業務・共有|に分ける',
 how=[('1. 分析の基盤', 'blue', 'kinesis:ストリーム|数秒で届く -> s3:Iceberg の表|1 つの保存先', ['保存は S3 の Iceberg の表にまとめ、エンジンは用途で選びます。', '数秒で使うならストリーム、大量の集計ならバッチです。', 'Iceberg は、行の更新と、過去の時点の参照ができます。']),
      ('2. 業務の保存先', 'purple', 'aurora:Aurora|表の結合 -> elasticache:ElastiCache|繰り返し読む', ['検索の形、一貫性、増え方で、データベースを選びます。', '別のリージョンで何をするかで、複製の方式を選びます。', 'ファイルは、同時に使う台数と速さで選びます。']),
      ('3. コピーしない共有', 'green', 'gluecatalog:カタログ|1 か所 -> lakeformation:Lake Formation|行と列の許可', ['表の場所と形は、データカタログで共有します。', '別のアカウントには、Lake Formation で行と列を選んで許可します。', '他社とは、元のデータを見せずに Clean Rooms で集計します。'])],
 how_note='データの問題では、アクセスの形（1 件ずつか、集計か）、必要な一貫性、書き込みを行うリージョンの数、許せる遅れ、共有の相手を読み取ります。',
 goal='用途ごとに保存し、コピーせずに使う', back='8 の間違いを直した構成',
 zones=[('業務', 'blue', 1, ['③aurora:用途別の DB|注文・カート・検索', '⑦elasticache:ElastiCache|商品の読み取り', '⑥fsxl:FSx for Lustre|画像の学習']),
        ('複製と取り込み', 'purple', 1, ['④aurora:Global Database|大阪で読み、災害に備える', '⑤dynamodb:グローバルテーブル|両方で書き込む', '②msk:MSK と Flink|数秒で集計']),
        ('分析と共有', 'green', 1, ['①s3:Iceberg の表|更新できるデータレイク', '⑧lakeformation:Lake Formation|行と列で許可', 'ci-check:Clean Rooms|他社と集計'])],
 links=['a>d', 'b>e', 'f>g'],
 goal_note='みなと商店グループのデータの完成図です。左から、業務、複製と取り込み、分析と共有です。番号は、このあとのケースの番号と同じです。',
 closing=('アクセスの形から、', '保存先と複製を選ぶ'),
 rules=[('1 件ずつか、集計か', '1 件ずつなら DynamoDB か Aurora、集計なら Redshift か Athena'), ('どこで書き込むか', '1 か所なら Aurora Global Database、複数ならグローバルテーブル'), ('コピーする前に共有を考える', '同じ組織は Lake Formation、他社は Clean Rooms')],
 next='次は「分野2 その1・ID と権限の設計」（タスク 2.1）',
 terms={'Iceberg': 'Apache Iceberg。S3 の上のファイルを、更新や過去の参照ができる表として扱う形式', 'レイクハウス': 'データレイクの低い費用と、データウェアハウスの表の管理を組み合わせた構成', '結果整合性': '書いた直後は古い値が読めることがあり、少し後に一致する性質', '遅延読み込み': 'キャッシュに無いときだけ DB から読み、結果をキャッシュに入れる方法'})
CASES = [
dict(skill='1.5.1', wrong='CSV を毎日置き直す', right='Iceberg の表にする',
 need='返品や訂正を行の単位で反映し、Athena・Redshift・EMR から同じ表を使いたい',
 L=[('s3', '売上の CSV', '日付のフォルダー'), ('glue', '全部を書き直す', '毎晩 4 時間'), ('athena', 'Athena', '途中の状態が見える')], Lc=['1 行の訂正で全部を書き直す', '集計中に結果が変わる'],
 R=[('glue', '変更した行', 'MERGE'), ('s3', '① Iceberg の表', 'S3 Tables'), ('athena', '3 つのエンジン', '同じ表')], Rc=['行の更新と削除ができる', '過去の時点も参照できる'],
 prob='1 件の返品を反映するために、その日の CSV を全部書き直し、集計中の人には途中の状態が見える',
 key='「S3 のデータを行の単位で更新」「過去の時点を参照」「複数のエンジン」→ Apache Iceberg',
 kw=('S3 の表で UPDATE・DELETE・過去の参照', 'Apache Iceberg（S3 Tables）', 'ファイルではなく表として扱う'),
 story='みなと商店グループの売上は、日付ごとの CSV で S3 に保存しています。返品があると、その日のファイルを全部書き直します。朝の会議で、同じ集計を 2 回実行したら、書き直しの途中だったため、違う金額が出てしまいました。',
 fig=dict(title='1 つの表を、|複数のエンジン|で使う',
  groups=[('acct', 'データアカウント', 0, 0, 3, 2)],
  nodes=dict(src=('dynamodb', '注文と返品', '変更の記録', 0, 1), g=('glue', 'AWS Glue', 'MERGE を実行', 1, 1), t=('s3', 'S3 Tables', 'Iceberg の表', 2, 1), c=('gluecatalog', 'データカタログ', '表の定義', 2, 0), m=('ci-loop', '自動の保守', '小さいファイルをまとめる', 2, 2), a=('athena', 'Athena', '調査の SQL', 4, 0), r=('redshift', 'Redshift', '経営の集計', 4, 1), e=('emr', 'EMR', '大量の加工', 4, 2)),
  edges=[('src', 'g', 1, ''), ('g', 't', 2, ''), ('c', 't', None, ''), ('t', 'a', 3, ''), ('t', 'r', None, ''), ('t', 'e', None, ''), ('m', 't', 4, '')],
  steps=['注文と返品の変更だけを取り出します。', 'Glue のジョブが、MERGE で該当する行を更新・追加します。更新が終わるまで、読む側には前の状態が見えます。', 'Athena・Redshift・EMR が、データカタログの同じ表を使います。コピーは要りません。', 'S3 Tables は、小さいファイルの統合と、古い版の削除を自動で行います。']),
 code=dict(title='|変更した行だけ|を反映する', sec='Apache Iceberg ・ Spark SQL', cap='その日の注文と返品を、売上の表に反映する SQL', lang='sql',
  src='''MERGE INTO sales.orders AS t
USING staging.changes AS c
  ON t.order_id = c.order_id
WHEN MATCHED AND c.op = 'cancel' THEN DELETE
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;

-- 昨日の会議のときの集計を、もう一度確かめる
SELECT sum(total) FROM sales.orders
  TIMESTAMP AS OF '2026-12-21 09:00:00';''', marks=[(1, 'MERGE INTO', '更新・削除・追加を、1 つのまとまりとして確定します。'), (10, 'TIMESTAMP AS OF', '過去の時点の表を参照します。古い版を残す期間の中で使えます。')]),
 table=dict(title='分析の保存先は、|更新と費用|で選ぶ', cols=['保存先', '特徴', '向く場面'], rows=[('S3 の Parquet', '費用が低い。追加が中心', '変わらない記録、保管'), ('S3 Tables（Iceberg）', '行の更新、過去の参照、自動の保守', '複数のエンジンで使う、更新のある表'), ('Redshift のテーブル', '高い同時実行と、速い集計', '毎日使うダッシュボード'), ('Redshift Spectrum', 'Redshift から S3 の表を参照', '古いデータを S3 に置いたまま結合する')], hi=1),
 quiz=[('個人情報の削除の依頼に応じ、S3 のデータレイクから特定の顧客の行を消す必要がある。Athena と EMR の両方で同じ表を使い、ファイルの統合などの保守は自動にしたい。どうするか。',
  [('Amazon S3 Tables に Iceberg の表を作り、DELETE を実行する', '行の単位で削除でき、統合や古い版の削除も自動で行われます。古い版が残る期間は、要件に合わせます。'), ('CSV を顧客ごとのファイルに分け、ファイルを削除する', '小さいファイルが大量にでき、検索が遅くなります。'), ('S3 のライフサイクルで、1 年後に全部を削除する', '特定の顧客の行だけを、依頼に合わせて消すことができません。'), ('Redshift に全部をコピーし、Redshift の行だけを削除する', '元の S3 のデータが残ります。')]),
  ('自分で管理する Iceberg の表で、毎分の書き込みを続けたところ、Athena の検索が日ごとに遅くなった。原因と対応の組み合わせはどれか。',
  [('小さいファイルが増えたため、OPTIMIZE でファイルをまとめる', '読むファイルの数が減り、検索が速くなります。Glue や S3 Tables では自動化もできます。'), ('Athena の同時実行の上限に達したため、引き上げを申請する', '1 つの検索が遅くなる原因ではありません。'), ('S3 の要求の上限に達したため、バケットを増やす', 'ファイルの数を減らすことが先です。'), ('表の定義が古いため、毎分クローラーを実行する', 'Iceberg の表の定義は、書き込みのときに更新されます。')])]),

dict(skill='1.5.2', wrong='夜間のバッチだけで集計', right='ストリームとバッチを分ける',
 need='不正な注文は数秒で見つけ、5 年分の売上の分析は安く実行したい',
 L=[('msk', '注文のイベント', ''), ('emr', '夜間のバッチ', '翌朝に判明'), ('redshift', '集計', '')], Lc=['不正な注文を出荷してしまう', 'クラスターが昼も待機'],
 R=[('msk', '② Amazon MSK', 'イベントを保存'), ('flink', 'Flink', '数秒で判定'), ('emr', 'EMR Serverless', '夜だけ実行')], Rc=['出荷の前に止められる', '待機の費用なし'],
 prob='不正な注文の集計が夜間だけで、翌朝に気付いたときには、商品を出荷した後だった',
 key='「数秒で判定・時間の枠の集計」→ Flink。「Kafka をそのまま」→ MSK。「大量の加工」→ EMR',
 kw=('数秒の時間の枠で集計・判定', 'Managed Service for Apache Flink', '状態を持つストリーム処理'),
 story='売上の表は、行の単位で更新できるようになりました。次の問題は速さです。同じカードで 1 分間に 20 件の注文が入る不正がありましたが、集計は夜間のため、翌朝まで分かりませんでした。加工会社では、すでに Apache Kafka を使っています。',
 fig=dict(title='同じイベントを、|速い処理と大量の処理|で使う',
  groups=[('acct', 'データアカウント', 1, 0, 4, 2)],
  nodes=dict(o=('ecs', '注文サービス', 'Kafka で送信', 0, 1), k=('msk', 'Amazon MSK', '7 日間保存', 1, 1), f=('flink', 'Apache Flink', '1 分の枠で判定', 2, 0), a=('sns', '出荷を保留', '担当者に通知', 3, 0), h=('firehose', 'Firehose', 'Iceberg に変換', 2, 2), s=('s3', '売上の表', '5 年分', 3, 2), e=('emr', 'EMR Serverless', '夜間の加工', 4, 2), r=('redshift', 'Redshift', '経営の集計', 4, 1)),
  edges=[('o', 'k', 1, ''), ('k', 'f', 2, ''), ('f', 'a', None, ''), ('k', 'h', 3, ''), ('h', 's', None, ''), ('s', 'e', 4, ''), ('e', 'r', 5, '')],
  steps=['注文サービスは、今までと同じ Kafka の API で、MSK にイベントを送ります。', 'Flink が、カードごとに 1 分の枠で件数を数えます。10 件を超えたら、出荷を止めて通知します。', '同じイベントを Firehose が読み、Iceberg の表に保存します。', 'EMR Serverless が、夜間に 5 年分の売上を加工します。処理の間だけ費用がかかります。', '加工した結果を Redshift に入れ、経営の集計に使います。']),
 code=dict(title='|1 分の枠|で、注文の数を数える', sec='Apache Flink ・ SQL', cap='カードごとに 1 分間の注文を数え、10 件を超えたものを出力する SQL', lang='sql',
  src='''INSERT INTO suspicious_orders
SELECT card_hash,
       window_start,
       COUNT(*) AS orders
FROM TABLE(
  HOP(TABLE orders, DESCRIPTOR(event_time),
      INTERVAL '10' SECOND, INTERVAL '1' MINUTE))
GROUP BY card_hash, window_start, window_end
HAVING COUNT(*) > 10;''', marks=[(6, 'event_time', '届いた時刻ではなく、注文の時刻で数えます。'), (7, "'10' SECOND", '1 分の枠を、10 秒ずつずらして数えます。境目をまたぐ集中も見つかります。'), (9, 'HAVING', '10 件を超えたカードだけを、出荷の保留に送ります。')]),
 table=dict(title='分析の部品は、|遅れと既存の資産|で選ぶ', cols=['要件', '選ぶもの'], rows=[('既存の Kafka のアプリをそのまま使う', 'Amazon MSK（容量の管理を任せるなら Serverless）'), ('AWS のサービスと簡単につなぐストリーム', 'Kinesis Data Streams'), ('時間の枠での集計、複雑な判定', 'Managed Service for Apache Flink'), ('Spark・Hive で大量に加工する', 'Amazon EMR（待機をなくすなら Serverless）'), ('Salesforce などの SaaS から取り込む', 'Amazon AppFlow')], hi=2),
 quiz=[('SaaS の営業管理システムから、1 時間ごとに変更された顧客情報を S3 に取り込み、個人情報の列は除きたい。コードを書かずに行うには、どうするか。',
  [('Amazon AppFlow のフローを作り、スケジュールとマスクの設定を行う', '対応する SaaS から、差分の取り込みと、列の選択や加工を行えます。'), ('EC2 に取り込みのプログラムを置き、cron で実行する', 'コードとサーバーの管理が必要です。'), ('AWS DMS で、SaaS のデータベースに接続する', 'SaaS のデータベースには、直接接続できません。'), ('Amazon MSK を作り、SaaS から Kafka で送信する', 'SaaS の側に、送信の仕組みの開発が必要です。')]),
  ('EMR のクラスターを常に起動しているが、使うのは 1 日 2 時間の Spark ジョブだけである。処理量は日によって 10 倍変わる。コードは変えずに費用と手間を減らすには、どうするか。',
  [('EMR Serverless に移し、ジョブの間だけ資源を使う', '処理量に合わせて資源が増減し、待機の費用と容量の計画がなくなります。'), ('クラスターのノードを、最大の量に合わせて固定する', '待機の費用が増えます。'), ('Spark ジョブを、Lambda 関数に書き直す', 'コードの変更が必要で、15 分の上限もあります。'), ('Redshift の RA3 クラスターに移す', 'Spark のコードを、SQL などに書き直す必要があります。')])]),

dict(skill='1.5.3', wrong='1 つの RDS に全部を入れる', right='使い方ごとに DB を分ける',
 need='注文の整合性を保ち、カートの急増と、売上の集計が互いに影響しないようにしたい',
 L=[('ecs', '20 のサービス', ''), ('rds', '1 つの RDS', '接続の上限'), ('ci-warn', '集計で停止', '')], Lc=['集計の日に注文が遅い', '1 つの変更が全体に影響'],
 R=[('aurora', '注文：Aurora', '結合と取引'), ('dynamodb', '③ カート：DynamoDB', 'キーで読み書き'), ('redshift', '集計：Redshift', 'ゼロ ETL')], Rc=['負荷が分かれる', 'それぞれで拡張できる'],
 prob='月末の売上の集計で RDS の CPU が 100% になり、通販サイトの注文も止まった',
 key='「結合と取引」→ Aurora。「キーで大量の読み書き」→ DynamoDB。「大量の集計」→ Redshift',
 kw=('キーで読み書き・規模が大きく変わる', 'DynamoDB', '結合が要るなら Aurora'),
 story='ストリームで不正は止められるようになりました。しかし、注文・カート・集計は、まだ 1 つの RDS for PostgreSQL を使っています。月末に経理が集計を始めると、カートの追加に 8 秒かかり、注文の件数が半分に減りました。',
 fig=dict(title='アクセスの形で、|データベースを分ける|',
  groups=[('acct', '通販アカウント', 0, 0, 2, 2), ('acct2', 'データアカウント', 3, 0, 4, 2)],
  nodes=dict(o=('ecs', '注文サービス', '', 0, 0), c=('ecs', 'カートサービス', '', 0, 1), s=('ecs', '検索サービス', '', 0, 2), a=('aurora', 'Aurora', '注文と明細', 2, 0), d=('dynamodb', 'DynamoDB', 'カート', 2, 1), os=('opensearch', 'OpenSearch', '商品の検索', 2, 2), z=('ci-loop', 'ゼロ ETL', '数秒〜数分', 3, 0), r=('redshift', 'Redshift', '売上の集計', 4, 0), u=('users', '経理', '', 4, 2)),
  edges=[('o', 'a', 1, ''), ('c', 'd', 2, ''), ('s', 'os', 3, ''), ('a', 'z', 4, ''), ('z', 'r', None, ''), ('u', 'r', 5, '')],
  steps=['注文は、複数の表を 1 つの取引で更新するため、Aurora PostgreSQL に置きます。', 'カートは、お客様の ID だけで読み書きし、セールで 20 倍になります。DynamoDB のオンデマンドにします。', '商品の検索は、語の揺れや絞り込みに強い OpenSearch にします。', 'Aurora のゼロ ETL 統合が、注文の変更を Redshift に送り続けます。取り込みのジョブは作りません。', '経理は Redshift で集計し、注文には影響しません。']),
 table=dict(title='データベースは、|アクセスの形|で選ぶ', cols=['要件の言葉', '選ぶもの'], rows=[('表の結合、複数の行の取引、既存の SQL', 'Amazon Aurora・Amazon RDS'), ('複数リージョンで、強い一貫性の SQL を書き込む', 'Amazon Aurora DSQL'), ('キーでの読み書き、急な増加、ミリ秒の応答', 'Amazon DynamoDB'), ('数 TB 以上の集計', 'Amazon Redshift'), ('全文検索、ログの検索', 'Amazon OpenSearch Service'), ('人やもののつながりをたどる', 'Amazon Neptune')], hi=2),
 code=dict(title='注文の表だけを、|集計に送り続ける|', sec='Amazon Aurora ・ ゼロ ETL 統合', cap='Aurora の注文の表を、Redshift に自動で送る統合を作るもの', lang='bash',
  src='''aws rds create-integration \\
  --integration-name orders-to-redshift \\
  --source-arn "$AURORA_CLUSTER_ARN" \\
  --target-arn "$REDSHIFT_NAMESPACE_ARN" \\
  --data-filter 'include: shop.public.orders,
                 include: shop.public.order_items'

# Redshift 側：届いた統合から、データベースを作る
# CREATE DATABASE orders_db
#   FROM INTEGRATION '<統合 ID>' DATABASE shop;''', marks=[(3, 'source-arn', '本番の書き込みに大きな負荷をかけずに、変更を取り出します。'), (5, 'data-filter', '集計に使う表だけを送ります。個人情報の表は含めません。'), (10, 'FROM INTEGRATION', 'Redshift から、普通の表として SQL で使えます。')]),
 quiz=[('ゲームの順位と持ち物を保存する。プレイヤー ID で読み書きし、発売日は毎秒 100 万件の要求が見込まれる。結合は不要で、応答は 10 ミリ秒未満、運用は最小にしたい。どれを選ぶか。',
  [('Amazon DynamoDB', 'キーでの読み書きを、大きな規模でもミリ秒で処理し、サーバーの管理もありません。'), ('Amazon Aurora PostgreSQL', '書き込みは 1 台に集まり、この規模の急増には設計の工夫が必要です。'), ('Amazon Redshift', '集計のためのデータベースで、1 件ずつの読み書きには向きません。'), ('Amazon RDS for MySQL のマルチ AZ', '可用性は高まりますが、書き込みの処理能力は増えません。')]),
  ('Aurora の注文データを、数分以内の遅れで Redshift で集計したい。取り込みのパイプラインの開発と運用は避けたい。どうするか。',
  [('Aurora と Redshift のゼロ ETL 統合を作る', '変更が自動で反映され、取り込みのジョブを作る必要がありません。'), ('毎晩、スナップショットを S3 に書き出して読み込む', '遅れが 1 日になります。'), ('Lambda で、1 分ごとに全件を検索して書き込む', '本番に負荷がかかり、開発と運用も必要です。'), ('Aurora のリードレプリカで集計する', '本番との分離はできますが、行の形の保存のため、大量の集計は遅くなります。')])]),

dict(skill='1.5.4', wrong='大阪にスナップショットを送る', right='Aurora Global Database',
 need='大阪で 1 秒以内の古さで読み取り、東京の障害では数分で書き込みも移したい',
 L=[('aurora', '東京の Aurora', ''), ('backup', '1 日 1 回のコピー', '最大 24 時間の損失'), ('aurora', '大阪で復元', '3 時間')], Lc=['1 日分の注文が消える', '大阪の読み取りも東京まで'],
 R=[('aurora', '東京の Aurora', '書き込み'), ('aurora', '④ Global Database', '1 秒未満の遅れ'), ('aurora', '大阪のクラスター', '読み取り')], Rc=['大阪の近くで読める', '数分で昇格できる'],
 prob='大阪への備えが 1 日 1 回のコピーだけで、東京の障害では 1 日分の注文と 3 時間を失う',
 key='「別のリージョンで読む」「RPO 1 秒程度」「書き込みは 1 か所」→ Aurora Global Database',
 kw=('別リージョンの読み取りと、数分での切り替え', 'Aurora Global Database', '書き込みは 1 リージョン'),
 story='注文のデータベースは、Aurora に分かれました。大阪の物流センターも同じ注文を参照しますが、東京まで問い合わせるため遅く、災害のときの計算では、最大で 1 日分の注文が失われることが分かりました。',
 fig=dict(title='ストレージの層で、|大阪に複製|する',
  groups=[('region', '東京リージョン', 0, 0, 1, 2), ('region2', '大阪リージョン', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '注文サービス', '', 0, 0), w=('aurora', 'ライター', '', 1, 0), s=('ebs', 'ストレージ', '3 つの AZ', 1, 2), r=('ci-loop', '専用の複製', '通常 1 秒未満', 2, 2), s2=('ebs', 'ストレージ', '', 3, 2), rd=('aurora', 'リーダー', '', 3, 0), b=('ecs', '物流の画面', '近くで読む', 4, 0), ep=('r53', 'ライターの', 'エンドポイント', 2, 0)),
  edges=[('a', 'w', 1, ''), ('w', 's', None, ''), ('s', 'r', 2, ''), ('r', 's2', None, ''), ('s2', 'rd', None, ''), ('b', 'rd', 3, ''), ('ep', 'w', 4, ''), ('ep', 'rd', None, 'dash')],
  steps=['書き込みは、東京のライターだけが受けます。', '変更はストレージの層で大阪に送られます。遅れは通常 1 秒未満で、東京の処理にはほとんど影響しません。', '大阪の画面は、近くのリーダーから読みます。', '計画した切り替え（スイッチオーバー）では、データを失わずに大阪が書き込みを受けます。障害のとき（フェイルオーバー）は、届いていない変更が失われることがあります。ライターのエンドポイントは、自動で新しい側を指します。']),
 code=dict(title='|計画の切り替えと障害|で、操作を分ける', sec='Amazon Aurora ・ グローバルデータベース', cap='訓練と障害のときに、大阪に書き込みを移す AWS CLI', lang='bash',
  src='''# 訓練や保守：データを失わずに移す
aws rds switchover-global-cluster \\
  --global-cluster-identifier minato-orders \\
  --target-db-cluster-identifier "$OSAKA_CLUSTER_ARN"

# 東京が使えないとき：未到達の変更が失われるのを許して移す
aws rds failover-global-cluster \\
  --global-cluster-identifier minato-orders \\
  --target-db-cluster-identifier "$OSAKA_CLUSTER_ARN" \\
  --allow-data-loss''', marks=[(2, 'switchover', '両方が正常なときに使います。大阪が追い付いてから切り替えます。'), (7, 'failover', '東京の障害のときに使います。'), (10, 'allow-data-loss', '届いていない変更が失われることを、明示して実行します。')]),
 table=dict(title='複製の方式は、|何に備えるか|で選ぶ', cols=['方式', '備えられるもの', '読み取りの増強'], rows=[('マルチ AZ 配置（1 スタンバイ）', 'AZ の障害。自動で切り替わる', 'できない'), ('マルチ AZ DB クラスター（2 スタンバイ）', 'AZ の障害。通常 35 秒未満', 'できる'), ('リードレプリカ', '読み取りの集中。昇格は手動', 'できる'), ('Aurora レプリカ', 'AZ の障害と読み取り。最大 15 台', 'できる'), ('Aurora Global Database', 'リージョンの障害。最大 10 の副リージョン', 'できる')], hi=4),
 quiz=[('Aurora MySQL を東京で使っている。欧州の利用者の読み取りを速くし、東京の障害では RPO を数秒、RTO を数分にしたい。書き込みは東京だけでよい。運用の手間が最も少ない方法はどれか。',
  [('Aurora Global Database で、欧州のリージョンに副クラスターを追加する', '通常 1 秒未満の遅れで複製され、障害のときに昇格できます。'), ('AWS DMS で、欧州の Aurora に継続的に複製する', '複製の環境と、切り替えの手順を自分で管理する必要があります。'), ('自動バックアップを、欧州にコピーする', '読み取りには使えず、復元に時間がかかります。'), ('東京のクラスターに、Aurora レプリカを 15 台追加する', 'すべて東京にあるため、欧州の遅延とリージョンの障害に対応できません。')]),
  ('Aurora Global Database の副リージョンにあるアプリが、少量の書き込みも行う。アプリの接続先を 2 つに分けたくない。どうするか。',
  [('書き込み転送を有効にする', '副クラスターに送った書き込みが、主リージョンに転送されます。'), ('副クラスターを、読み書きできるクラスターに昇格する', '複製から切り離され、2 つのデータが別々になります。'), ('副リージョンに、RDS Proxy を追加する', '接続の管理の機能で、書き込みを主リージョンに送りません。'), ('副クラスターに、マルチ AZ を設定する', '可用性の設定で、書き込みはできません。')])]),

dict(skill='1.5.4', wrong='カートを東京だけに置く', right='グローバルテーブルにする',
 need='東京と大阪のどちらでもカートを書き込み、片方が停止しても続けたい',
 L=[('users', '全国のお客様', ''), ('dynamodb', '東京のテーブル', '書き込みは東京'), ('ci-warn', '東京の停止', 'カートも停止')], Lc=['大阪から書き込めない', '切り替えの作業が必要'],
 R=[('ecs', '東京のアプリ', '読み書き'), ('dynamodb', '⑤ グローバル', '相互に複製'), ('ecs', '大阪のアプリ', '読み書き')], Rc=['両方で書き込める', '昇格の作業がない'],
 prob='カートのテーブルが東京だけにあり、東京の停止で、大阪の利用者もカートに追加できない',
 key='「複数リージョンで書き込み」「切り替えの作業なし」→ DynamoDB グローバルテーブル',
 kw=('複数リージョンで読み書き', 'DynamoDB グローバルテーブル', 'RPO 0 なら強い整合性の MRSC'),
 story='注文は、大阪でも復旧できるようになりました。カートは東京の DynamoDB だけにあります。東京と大阪の両方でアプリを動かし、利用者に近い側で受けたいのですが、大阪からの書き込みも東京まで届ける必要がありました。',
 fig=dict(title='近いリージョンに書き、|互いに複製|する',
  groups=[('region', '東京リージョン', 1, 0, 3, 0), ('region2', '大阪リージョン', 1, 2, 3, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), r=('r53', 'Route 53', '近い方へ', 1, 1), a=('ecs', 'カート', '', 2, 0), b=('ecs', 'カート', '', 2, 2), t=('dynamodb', 'レプリカ', '', 3, 0), o=('dynamodb', 'レプリカ', '', 3, 2), c=('ci-loop', '相互の複製', '通常 1 秒以内', 4, 1)),
  edges=[('u', 'r', 1, ''), ('r', 'a', None, ''), ('r', 'b', None, ''), ('a', 't', 2, ''), ('b', 'o', None, ''), ('t', 'c', 3, ''), ('o', 'c', None, '')],
  steps=['Route 53 が、応答の速い、正常なリージョンに送ります。', 'アプリは、同じリージョンのレプリカに読み書きします。', '変更は、もう一方に非同期で複製されます。同じ項目を同時に変えると、後の書き込みが残ります。', '片方のリージョンが停止しても、DNS の向きが変わるだけで、書き込みを続けられます。']),
 code=dict(title='|整合性のモード|を、最初に選ぶ', sec='Amazon DynamoDB ・ CloudFormation', cap='東京と大阪にレプリカを持つ、カートのグローバルテーブル', lang='yaml',
  src='''CartTable:
  Type: AWS::DynamoDB::GlobalTable
  Properties:
    TableName: cart
    BillingMode: PAY_PER_REQUEST
    MultiRegionConsistency: EVENTUAL
    AttributeDefinitions:
      - { AttributeName: customerId, AttributeType: S }
    KeySchema:
      - { AttributeName: customerId, KeyType: HASH }
    StreamSpecification: { StreamViewType: NEW_AND_OLD_IMAGES }
    Replicas:
      - Region: ap-northeast-1
        PointInTimeRecoverySpecification:
          { PointInTimeRecoveryEnabled: true }
      - Region: ap-northeast-3''', marks=[(6, 'EVENTUAL', '結果整合性（MREC）です。STRONG にすると、強い整合性（MRSC）になります。作成後にそのまま変えることはできません。'), (15, 'PointInTime…', '誤った削除は両方に複製されます。バックアップは別に必要です。')]),
 table=dict(title='複数リージョンの書き込みは、|整合性|で選ぶ', cols=['選択肢', '書き込み', 'RPO と注意'], rows=[('DynamoDB（MREC）', '全リージョン', '通常 1 秒程度。同時の更新は、後の書き込みが残る'), ('DynamoDB（MRSC）', '全リージョン', '0。3 リージョン（1 つは監視役でも可）。書き込みの遅延が増える'), ('Aurora Global Database', '1 リージョン', '通常 1 秒程度。書き込みの移動に数分'), ('Aurora DSQL', '2 リージョン', '0。PostgreSQL と互換の SQL')], hi=0),
 quiz=[('会員のポイントの残高を、複数のリージョンで読み書きする。リージョンの障害でも、確定した書き込みを 1 件も失わないこと。NoSQL でよい。最も適切なものはどれか。',
  [('DynamoDB グローバルテーブルを、マルチリージョンの強い整合性（MRSC）で作る', '別のリージョンへの複製を終えてから成功を返すため、RPO が 0 になります。'), ('DynamoDB グローバルテーブルを、結果整合性（MREC）で作る', '非同期の複製なので、障害の直前の書き込みが失われることがあります。'), ('1 つのリージョンのテーブルに、ポイントインタイムリカバリを設定する', '別のリージョンで、すぐに書き込みを続けられません。'), ('DynamoDB Streams と Lambda で、別のリージョンに複製する', '非同期の複製で、競合の処理も自分で作ることになります。')]),
  ('グローバルテーブルで、東京と大阪の両方が同じ在庫の項目を 1 ずつ減らしたところ、数が合わなくなった。MREC を使っている。最も適切な設計はどれか。',
  [('在庫の項目ごとに、書き込むリージョンを 1 つに決める', '同じ項目を同時に更新しないため、後の書き込みによる上書きが起きません。'), ('テーブルの書き込み容量を増やす', '容量ではなく、同時の更新の競合が原因です。'), ('両方のリージョンで、強い整合性の読み取りを使う', 'MREC の強い整合性の読み取りは、同じリージョンの書き込みにだけ有効です。'), ('TTL を設定して、古い項目を消す', '在庫の数の競合は解決しません。')])]),

dict(skill='1.5.5', wrong='どのファイルも EFS に置く', right='使い方ごとに保存先を選ぶ',
 need='画像の学習では 100 台の GPU に毎秒 100 GB で読ませ、元の画像は S3 に残したい',
 L=[('s3', '学習の画像', '200 TB'), ('efs', 'EFS にコピー', '読み込みが遅い'), ('sagemaker', 'GPU 100 台', '待ち時間 60%')], Lc=['GPU の待ち時間が長い', '同じ画像を二重に保存'],
 R=[('s3', '学習の画像', '元のまま'), ('fsxl', '⑥ FSx for Lustre', 'S3 と連携'), ('sagemaker', 'GPU 100 台', '')], Rc=['大量の台数で同時に読める', '結果は S3 に書き戻す'],
 prob='100 台の GPU が EFS から画像を読むのを待ち、学習の時間の 60% が待ち時間になっている',
 key='「高性能計算・学習・S3 と連携」→ FSx for Lustre。「Windows・SMB」→ FSx for Windows',
 kw=('S3 のデータを、多数の計算ノードで高速に読む', 'FSx for Lustre', '一時的な作業場所として使う'),
 story='棚の画像を解析するモデルを、200 TB の画像で学習し直します。共有のファイルは EFS に置く決まりだったため、画像をコピーして GPU に読ませました。1 時間に数十万円かかる GPU の多くが、読み込みを待っていました。',
 fig=dict(title='S3 の画像を、|高速な共有ディスク|として見せる',
  groups=[('acct', 'データアカウント', 0, 0, 4, 2)],
  nodes=dict(s=('s3', '元の画像', '200 TB', 0, 1), f=('fsxl', 'FSx for Lustre', '必要な分を読み込む', 1, 1), g1=('sagemaker', 'GPU の群 1', '', 2, 0), g2=('sagemaker', 'GPU の群 2', '', 2, 2), m=('s3', '学習の結果', 'モデル', 3, 1), e=('ebs', 'ローカル', '一時ファイル', 3, 2), l=('s3gir', 'アーカイブ', '古い画像', 0, 2)),
  edges=[('s', 'f', 1, ''), ('f', 'g1', 2, ''), ('f', 'g2', None, ''), ('g1', 'm', 3, ''), ('g2', 'e', None, ''), ('s', 'l', 4, '')],
  steps=['ファイルシステムを S3 のバケットに関連付けます。ファイルの一覧はすぐに見え、中身は最初に読むときに取り込まれます。', '100 台が同じディレクトリを同時に読みます。複数のサーバーに分けて置くため、台数に合わせて速さを増やせます。', '結果は S3 に書き戻し、学習が終わったらファイルシステムを削除します。', '使わなくなった画像は、S3 の安いクラスに移します。']),
 table=dict(title='保存先は、|見え方と共有の範囲|で選ぶ', cols=['要件の言葉', '選ぶもの'], rows=[('HTTP で大量のオブジェクト、低い費用', 'Amazon S3'), ('1 台の EC2 のディスク。最高の IOPS と耐久性', 'Amazon EBS（gp3、必要なら io2 Block Express）'), ('Linux の多数のサーバーで共有、容量は自動', 'Amazon EFS'), ('Windows の共有フォルダー、Active Directory', 'Amazon FSx for Windows File Server'), ('学習や高性能計算、S3 と連携', 'Amazon FSx for Lustre'), ('NetApp の機能（スナップショット、複製）', 'Amazon FSx for NetApp ONTAP')], hi=4),
 code=dict(title='バケットを、|ディレクトリに対応|させる', sec='Amazon FSx for Lustre ・ S3 との連携', cap='AWS CLI で、画像のバケットを /images として見せるもの', lang='bash',
  src='''aws fsx create-data-repository-association \\
  --file-system-id fs-0123456789example \\
  --file-system-path /images \\
  --data-repository-path s3://minato-shelf-images \\
  --batch-import-meta-data-on-create \\
  --s3 'AutoImportPolicy={Events=[NEW,CHANGED,DELETED]},
        AutoExportPolicy={Events=[NEW,CHANGED]}'
''', marks=[(4, 'data-repository-path', '元の画像があるバケットです。先に全部をコピーする必要はありません。'), (6, 'AutoImport', 'S3 に追加された画像が、自動で一覧に現れます。'), (7, 'AutoExport', '作ったファイルを、自動で S3 に書き戻します。')]),
 quiz=[('Windows の EC2 インスタンス 40 台で、同じファイルを共有する。既存の Active Directory の権限と SMB を使い、AZ の障害でも続けたい。どれを選ぶか。',
  [('Amazon FSx for Windows File Server のマルチ AZ', 'SMB と Active Directory に対応し、別の AZ に自動で切り替わります。'), ('Amazon EFS のリージョナル', 'NFS のファイルシステムで、Windows のインスタンスには対応していません。'), ('Amazon EBS のマルチアタッチ', '通常のファイルシステムでは、複数の Windows から安全に共有できません。'), ('Amazon S3 を、SDK で使う', 'SMB と Active Directory の権限をそのまま使えません。')]),
  ('EC2 の上のデータベースに、10 万 IOPS を安定して提供し、耐久性 99.999% が必要である。どの EBS ボリュームか。',
  [('io2 Block Express', '最大 256,000 IOPS と、99.999% の耐久性を提供します。'), ('gp3', '上限は 1 つのボリュームで 80,000 IOPS で、耐久性の要件も満たしません。'), ('st1', '順番に読む大きなデータのための HDD で、IOPS は低くなります。'), ('インスタンスストア', '速度は出ますが、インスタンスを停止するとデータが消えます。')])]),

dict(skill='1.5.6', wrong='毎回データベースから読む', right='読み取りをキャッシュする',
 need='商品ページの応答を 1 桁ミリ秒にし、価格の変更は数秒で反映したい',
 L=[('ecs', '商品サービス', '毎秒 5 万件'), ('aurora', 'Aurora', '同じ 500 商品'), ('ci-warn', '応答 400 ミリ秒', '')], Lc=['読み取りの 95% が同じ商品', 'リーダーの増設が続く'],
 R=[('ecs', '商品サービス', ''), ('elasticache', '⑦ ElastiCache', '1 ミリ秒未満'), ('aurora', 'Aurora', '無いときだけ')], Rc=['Aurora の負荷が 95% 減る', '変更のときに書き換える'],
 prob='セールの商品 500 点の読み取りが毎秒 5 万件になり、Aurora のリーダーを増やし続けている',
 key='「繰り返し読む」→ ElastiCache。「DynamoDB の読み取りをマイクロ秒に、コード変更は最小」→ DAX',
 kw=('DynamoDB の読み取りをマイクロ秒に', 'DAX', 'SQL の結果なら ElastiCache'),
 story='保存先は用途ごとに分かれました。次は速さです。商品ページは、毎秒 5 万件の読み取りのうち 95% が、セールの同じ 500 商品です。Aurora のリーダーを 12 台まで増やしましたが、応答は 400 ミリ秒のままです。',
 fig=dict(title='無いときだけ読み、|変更のときに書き換える|',
  groups=[('acct', '通販アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), p=('ecs', '商品サービス', '', 1, 1), c=('elasticache', 'ElastiCache', 'Valkey', 2, 0), a=('aurora', 'Aurora', '', 2, 2), adm=('ecs', '価格の管理', '', 4, 2), e=('eventbridge', '価格の変更', 'イベント', 4, 0), f=('lambda', '更新の関数', '', 3, 0)),
  edges=[('u', 'p', 1, ''), ('p', 'c', 2, ''), ('p', 'a', 3, ''), ('adm', 'a', 4, ''), ('adm', 'e', None, ''), ('e', 'f', None, ''), ('f', 'c', 5, '')],
  steps=['お客様が商品ページを開きます。', '先にキャッシュを読みます。あれば、1 ミリ秒未満で返ります。', '無いときだけ Aurora を読み、結果を有効期限つきでキャッシュに入れます（遅延読み込み）。', '価格が変わると、Aurora を更新し、イベントを発行します。', '更新の関数が、キャッシュの値も書き換えます。数秒で新しい価格になります。']),
 code=dict(title='期限を|少しずつずらす|', sec='ElastiCache ・ Python（Valkey）', cap='商品をキャッシュから読み、無ければ Aurora から読む関数', lang='python',
  src='''def get_product(sku):
    key = f"product:{sku}"
    if (hit := cache.get(key)):
        return json.loads(hit)

    # 同時に多数が Aurora を読むのを防ぐ
    if not cache.set(f"lock:{key}", 1, nx=True, ex=3):
        time.sleep(0.05)
        return get_product(sku)

    row = db.fetch_product(sku)
    ttl = 300 + random.randint(0, 60)
    cache.set(key, json.dumps(row), ex=ttl)
    return row''', marks=[(3, 'cache.get', '95% の要求は、ここで終わります。'), (7, 'nx=True', '1 つの処理だけが Aurora を読みに行きます。期限切れの瞬間の集中を防ぎます。'), (12, 'randint', '期限をずらし、500 商品が同時に切れるのを防ぎます。')]),
 table=dict(title='キャッシュの場所は、|何を速くするか|で選ぶ', cols=['場所', '速くするもの', '注意'], rows=[('CloudFront', '画像・HTML・API の応答', '利用者ごとの内容は、キャッシュキーに注意'), ('ElastiCache', 'SQL の結果、計算の結果、セッション', 'アプリに読み書きのコードが必要'), ('DAX', 'DynamoDB の読み取り', '結果整合性の読み取りだけを速くする'), ('API Gateway のキャッシュ', 'REST API の応答', 'ステージごとに容量を選ぶ')], hi=1),
 quiz=[('DynamoDB を使うアプリで、同じ項目の読み取りが集中している。応答をマイクロ秒にしたい。アプリの変更は最小で、結果整合性の読み取りでよい。どうするか。',
  [('DynamoDB Accelerator（DAX）を追加する', 'DynamoDB と互換の API なので、クライアントを替えるだけで使えます。'), ('ElastiCache を追加し、遅延読み込みを実装する', '速くなりますが、読み書きのコードを追加する必要があります。'), ('グローバルセカンダリインデックスを追加する', '検索の方法が増えますが、読み取りはミリ秒のままです。'), ('すべてを、強い整合性の読み取りに変える', '消費する容量が 2 倍になり、速くもなりません。')]),
  ('ElastiCache の期限が切れるたびに、Aurora の CPU が 1 分間 100% になる。多数の商品を、同じ時刻に同じ TTL で登録している。最も適切な対応はどれか。',
  [('TTL に乱数を加え、期限切れの時刻を分散する', '同時に切れなくなり、Aurora への集中が起きません。'), ('TTL を 10 秒に短くする', '期限切れの回数が増え、Aurora の負荷が高くなります。'), ('ElastiCache のノードを大きくする', '容量が増えても、期限は同時に切れます。'), ('Aurora を、キャッシュより先に読む', 'キャッシュの効果がなくなります。')])]),

dict(skill='1.5.7', wrong='部門ごとにデータをコピー', right='許可だけを渡して共有する',
 need='加工会社に自社の商品の売上だけを見せ、広告会社とは顧客を明かさずに集計したい',
 L=[('s3', '売上のデータ', ''), ('ci-doc', '部門にコピー', '14 か所'), ('users', '加工会社', '全店分が見える')], Lc=['古いコピーが残る', '見せてはいけない行も渡る'],
 R=[('gluecatalog', '売上の表', '1 か所'), ('lakeformation', '⑧ Lake Formation', '行と列を選ぶ'), ('athena', '加工会社', '自分の商品だけ')], Rc=['コピーを作らない', '許可の取り消しがすぐに効く'],
 prob='売上を 14 の部門と会社にコピーし、どこに何が残っているかも、削除したかも分からない',
 key='「行と列で許可・別アカウント」→ Lake Formation。「元のデータを見せずに他社と集計」→ Clean Rooms',
 kw=('他社と、元のデータを見せずに集計', 'AWS Clean Rooms', '許可した集計だけを実行できる'),
 story='最後の課題は、データのコピーです。売上のデータを、部門や取引先に毎週コピーしてきました。加工会社には、自社の商品の行だけを見せるはずが、全店の売上が渡っていました。広告会社との共同の分析の話も進んでいます。',
 fig=dict(title='表は動かさず、|許可だけを渡す|',
  groups=[('acct', 'データアカウント', 0, 0, 1, 2), ('acct2', '加工会社のアカウント', 3, 0, 4, 0), ('n', '広告会社のアカウント', 3, 2, 4, 2)],
  nodes=dict(t=('s3', '売上の表', '', 0, 1), l=('lakeformation', 'Lake Formation', '行と列のフィルター', 1, 1), ram=('ram', 'AWS RAM', '', 2, 0), c=('gluecatalog', 'リンクした表', '', 3, 0), a=('athena', 'Athena', '自社の商品だけ', 4, 0), cr=('ci-check', 'Clean Rooms', '集計だけを許可', 2, 2), ad=('s3', '広告の記録', '', 4, 2), an=('ci-search', '分析のルール', '100 人以上の集計', 3, 2)),
  edges=[('t', 'l', 1, ''), ('l', 'ram', 2, ''), ('ram', 'c', None, ''), ('c', 'a', 3, ''), ('l', 'cr', 4, ''), ('ad', 'an', None, ''), ('an', 'cr', 5, '')],
  steps=['売上の表を、データカタログと Lake Formation で管理します。', '行のフィルター（仕入先＝加工会社）と、見せる列を決めて、加工会社のアカウントに許可します。AWS RAM で共有されます。', '加工会社は、自分の Athena から検索します。フィルターに合う行と列だけが返ります。', '広告会社とは、Clean Rooms のコラボレーションに表を関連付けます。元の行は、互いに見えません。', '「100 人以上の集計だけを返す」などのルールで、個人が分かる結果を防ぎます。']),
 code=dict(title='|行と列|を決めて、別アカウントに許可する', sec='AWS Lake Formation ・ データフィルター', cap='加工会社の商品の行だけを見せるフィルターを作り、許可するもの', lang='bash',
  src='''aws lakeformation create-data-cells-filter --table-data '{
  "TableCatalogId": "111122223333",
  "DatabaseName": "sales", "TableName": "orders",
  "Name": "kakou_only",
  "RowFilter": { "FilterExpression": "supplier = '"'kakou'"'" },
  "ColumnNames": ["order_date", "sku", "qty"] }'

aws lakeformation grant-permissions \\
  --principal DataLakePrincipalIdentifier=444455556666 \\
  --permissions SELECT \\
  --resource '{ "DataCellsFilter": {
     "TableCatalogId": "111122223333",
     "DatabaseName": "sales", "TableName": "orders",
     "Name": "kakou_only" } }\'''', marks=[(5, 'RowFilter', '仕入先が加工会社の行だけにします。'), (6, 'ColumnNames', '氏名や住所の列は含めません。'), (9, '444455556666', '相手のアカウントです。相手の管理者が、自分の利用者に許可を渡します。')]),
 table=dict(title='データの共有は、|相手と見せる範囲|で選ぶ', cols=['方法', '相手', '見せる範囲'], rows=[('Lake Formation', '組織の中、信頼できる別アカウント', '表・列・行・タグの単位'), ('Redshift データ共有', '別の Redshift', '最新の表を、コピーせずに読む'), ('AWS Clean Rooms', '他社', '決めた集計の結果だけ'), ('AWS Data Exchange', '購入者、購読者', '商品として配布するデータ'), ('S3 アクセスポイント', 'アプリやチーム', 'バケットの中のプレフィックス')], hi=0),
 quiz=[('小売業と広告代理店が、互いの顧客の重なりを分析する。どちらも、相手に元の顧客データを見せてはならず、個人が分かる結果も出してはいけない。どうするか。',
  [('AWS Clean Rooms でコラボレーションを作り、集計の分析ルールを設定する', '元の行を渡さず、許可した集計の結果だけを得られます。'), ('Lake Formation で、互いの表に SELECT を許可する', '相手が行を読めるため、元のデータが見えます。'), ('顧客のメールアドレスをハッシュにして、S3 で交換する', '相手に行が渡り、突き合わせで個人が分かることがあります。'), ('第三者のアカウントに両方のデータをコピーする', 'データのコピーが増え、第三者には元の内容が見えます。')]),
  ('Lake Formation で別のアカウントに表を共有した。相手の管理者には見えるが、相手の分析者が Athena で検索すると権限のエラーになる。どうするか。',
  [('相手の管理者が、分析者の IAM ロールに、共有された表の SELECT を許可する', 'アカウントへの許可は、管理者が利用者に渡して初めて使えます。'), ('売上の S3 バケットを、パブリックにする', '全員に公開され、Lake Formation の制御も効かなくなります。'), ('共有元で、表を CSV に変換する', '形式は、権限のエラーに関係しません。'), ('相手のアカウントに、同じ表をコピーする', 'コピーが増え、共有の目的に反します。')])]),
]
SERVICES = [('s3', 'Amazon S3 Tables', 'Iceberg の表を保存し、ファイルの統合などの保守を自動で行う'), ('msk', 'Amazon MSK', 'Apache Kafka のマネージドなクラスター'), ('flink', 'Managed Service for Apache Flink', 'ストリームを、時間の枠で集計・判定する'), ('emr', 'Amazon EMR', 'Spark などで大量のデータを加工する'), ('aurora', 'Amazon Aurora', 'MySQL・PostgreSQL と互換のデータベース。Global Database で別リージョンに複製する'), ('dynamodb', 'Amazon DynamoDB', 'キーで読み書きするデータベース。グローバルテーブルで複数リージョンに書き込める'), ('fsxl', 'Amazon FSx for Lustre', 'S3 のデータを、多数の計算ノードに高速で渡す'), ('elasticache', 'Amazon ElastiCache', '繰り返し読むデータを、メモリに置く'), ('lakeformation', 'AWS Lake Formation', 'データレイクの表を、行と列の単位で許可する'), ('ci-check', 'AWS Clean Rooms', '元のデータを見せずに、他社と集計する')]
SOURCES = [D + x for x in ('sagemaker-lakehouse-architecture/latest/userguide/s3-tables-integration.html|S3 Tables とレイクハウス', 'lake-formation/latest/dg/cross-account-notes.html|Lake Formation：クロスアカウントの共有', 'AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html|Aurora Global Database', 'amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html|DynamoDB グローバルテーブルのしくみ', 'amazondynamodb/latest/developerguide/GlobalTables.html|DynamoDB グローバルテーブル', 'ebs/latest/userguide/ebs-volume-types.html|EBS のボリュームの種類', 'decision-guides/latest/decision-guides/choosing-aws-storage-service.html|AWS のストレージサービスの選び方', 'fsx/latest/LustreGuide/create-dra-linked-data-repo.html|FSx for Lustre：S3 との連携', 'AmazonElastiCache/latest/dg/Strategies.html|ElastiCache：キャッシュの方法', 'clean-rooms/latest/userguide/what-is.html|AWS Clean Rooms の概要')]
