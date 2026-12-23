# -*- coding: utf-8 -*-
"""SAP-C03 分野1 その6（タスク 1.5：データ・ストレージ・データベース）の原稿。"""
META = dict(id='sap-1f',
 task='1.5',
 title='データとデータベースの設計',
 part_title='分野1 その6',
 task_ja='データ・ストレージ・データベースのアーキテクチャを設計する',
 hero=('使い方を先に決め、', '保存先を選ぶ'),
 hero_sub='Amazon S3 Tables・Amazon MSK・Amazon EMR・Amazon Aurora・Amazon DynamoDB・Amazon FSx for Lustre・Amazon ElastiCache・AWS Lake Formation',
 intro='40 の VPC がつながりましたが、データは 1 つの RDS と CSV に集まっています。保存先・複製・キャッシュ・共有の設計を、8 つのケースで学びます。',
 how_title='データは、|分析 → 業務の保存先 → 共有|の順に設計する',
 how=[('1. 分析の基盤', 'blue', 'msk:Amazon MSK|注文のイベント -> s3:Amazon S3 Tables|Iceberg の表', ['行の更新がある表は、Iceberg の形式で保存します。', '数秒での判定は、MSK と Flink で行います。', '夜間の大量の加工は、EMR Serverless で行います。']), ('2. 業務の保存先', 'purple', 'aurora:Amazon Aurora|注文と商品 -> elasticache:Amazon ElastiCache|繰り返す読み取り', ['データベースは、アクセスパターンと一貫性で選びます。', '大阪への複製は、書き込むリージョンの数で選びます。', '同じ商品の読み取りは、キャッシュから返します。']), ('3. データの共有', 'green', 'lakeformation:Lake Formation|行と列の許可 -> athena:Amazon Athena|別アカウントの検索', ['表の定義は、Glue Data Catalog で一元管理します。', '別のアカウントには、必要な行と列だけを許可します。', '他社とは、Clean Rooms で集計の結果だけを共有します。'])],
 goal='14 か所のデータのコピーをなくし、用途別に保存した構成',
 back='8 つの間違いを直した構成',
 closing=('用途ごとに保存先を選び、', 'コピーせずに許可で共有する'),
 rules=[('1 件ずつの処理か集計かで、DB を選ぶ', '1 件ずつは Aurora・DynamoDB、集計は Redshift'), ('書き込むリージョンの数で、複製を選ぶ', '1 つは Global Database、複数はグローバルテーブル'), ('データはコピーせず、許可で共有する', '自社は Lake Formation、他社は Clean Rooms')],
 next='次は「分野2 その1・ID と権限の設計」（タスク 2.1）',
 terms={'エンジン': '表のデータを検索・加工する処理のソフトウェア。Athena・Redshift・Spark など', 'メタデータ': '表の列の定義や、データのファイルの一覧など、データについての情報', 'ステージ': 'API Gateway で、本番や開発などの環境ごとに API を公開する単位', 'スナップショット': 'ある時点のデータの状態を保存したもの。Iceberg は更新のたびに、Aurora はバックアップとして作成する', 'コンパクション': '多数の小さいファイルを、少数の大きいファイルに統合し、検索を速くする処理', 'MERGE': '条件に一致する行の更新・削除と、一致しない行の追加を、1 つの文で行う SQL', 'テーブルバケット': 'S3 Tables の表を保存する、専用のバケット', '汎用バケット': 'あらゆる種類のオブジェクトを保存する、通常の S3 のバケット', '論理レプリケーション': 'PostgreSQL で、変更を行の単位で取り出し、ほかのデータベースに送る仕組み', 'トピック': 'Kafka で、イベントを種類ごとに保存し、複数のアプリが読み取る単位', 'ウィンドウ': 'ストリームのイベントを、時間の範囲で区切って集計する単位', 'スライディングウィンドウ': '一定の間隔でずらし、重なりのある時間の範囲で集計するウィンドウ', 'タンブリングウィンドウ': '重ならない、一定の長さの時間の範囲で集計するウィンドウ', 'ウォーターマーク': 'ストリームの集計で、遅れて届くイベントをいつまで待つかを決める仕組み', 'ゼロ ETL 統合': '取り込みのパイプラインを作らずに、データベースの変更を Redshift などに反映する機能', '名前空間': 'Redshift で、データベース・表・権限をまとめた単位', 'プライマリ': 'Aurora Global Database で、書き込みを受け付けるリージョンのクラスター', 'セカンダリ': 'Aurora Global Database で、複製を受け取り、読み取りに使うリージョンのクラスター', 'リーダー': '読み取りだけを受け付ける、Aurora の DB インスタンス', 'グローバルライターエンドポイント': '常に現在のプライマリのライターに接続する、Aurora Global Database のエンドポイント', 'スイッチオーバー': '両方のリージョンが正常なときに、データを失わずに役割を入れ替える操作', '書き込み転送': 'セカンダリに送られた書き込みを、プライマリに転送する、Aurora Global Database の機能', 'ヘッドレス': 'DB インスタンスを置かず、ストレージだけを複製するセカンダリの構成', 'binlog': 'MySQL が、データの変更を記録するログ。レプリケーションに使う', 'MREC': 'マルチリージョンの結果整合性。グローバルテーブルの既定で、変更を非同期に複製する', 'MRSC': 'マルチリージョンの強い整合性。別のリージョンへの保存を待ってから、書き込みを完了する', 'ウィットネス': 'MRSC で、変更の記録だけを保存する 3 つ目のリージョン。アプリは読み書きできない', '条件付き書き込み': '指定した条件を満たすときだけ、項目を書き込む DynamoDB の機能', 'レイテンシールーティング': '利用者からのレイテンシーが最も低いリージョンのレコードを返す、Route 53 のルーティング', 'Global Datastore': 'ElastiCache のデータを、別のリージョンに非同期で複製する機能', 'HPC': 'ハイパフォーマンスコンピューティング。多数の計算ノードで、大規模な計算を並列に行うこと', 'スクラッチ': 'データを複製しない、短い期間の処理のための、FSx for Lustre のデプロイタイプ', 'パーシステント': 'データを AZ の中で複製する、長い期間の利用のための、FSx for Lustre のデプロイタイプ', 'マルチアタッチ': '1 つの EBS ボリュームを、同じ AZ の複数の EC2 インスタンスに接続する機能', 'エポック': 'モデルの学習で、すべてのデータを 1 回ずつ使い終える単位', 'リソースリンク': '別のアカウントから共有された表を、自分の Data Catalog から参照するためのリソース', 'LF タグ': 'Lake Formation で、表や列に付け、その値で許可の対象を決めるタグ', 'コラボレーション': 'Clean Rooms で、複数の会社が表を関連付け、許可した分析だけを実行する環境', '分析ルール': 'Clean Rooms で、表に対して実行できる分析と、結果の条件を決める設定', 'PartiQL': 'SQL と互換の書き方で、入れ子のデータも検索できるクエリ言語', 'データレイク': 'さまざまな形式のデータを S3 などに集めて保存し、複数のエンジンで分析する基盤', 'Spark': 'Apache Spark。大量のデータを、多数のノードで並列に処理する、オープンソースのフレームワーク'},
 d_how='''章 タスク 1.5 で問われるのは、データレイク、リアルタイムとバッチの分析、データベース、ストレージ、キャッシュ、データの共有です。
章 問題文から、アクセスパターン・一貫性・遅延の 3 つを読み取ると、選択肢を絞れます。
読 左の列をケース 1・2、中央の列をケース 3〜7、右の列をケース 8 で扱います。''',
 d_task='''章 売上の表を Iceberg にし、数秒での判定と夜間の加工を、別のサービスに分けます。
章 注文・カート・画像の保存先を選び、大阪への複製とキャッシュを設計します。
章 別のアカウントや他社に、売上のデータをコピーせずに共有します。
読 ケース 1・2 が分析の基盤、3〜5 がデータベースと複製、6 がストレージ、7 がキャッシュ、8 が共有です。''',
 goal_g='''
 . | y=dynamodb:Amazon DynamoDB／カートのレプリカ#5 | x=aurora:Amazon Aurora／注文のセカンダリ#4 | i=s3:Amazon S3／棚の画像 | g=fsxl:Amazon FSx for Lustre／GPU の学習#6
 . | d=dynamodb:Amazon DynamoDB／カートと閲覧の履歴#3,5 | . | n=ci-check:AWS Clean Rooms／他社との集計#8 | l=lakeformation:AWS Lake Formation／行と列の許可#8
 u=users:お客様 | p=ecs:Amazon ECS／通販のサービス | a=aurora:Amazon Aurora／注文と商品#3,4 | r=redshift:Amazon Redshift／売上の集計#3 | t=s3:Amazon S3 Tables／売上の表#1
 . | c=elasticache:Amazon ElastiCache／商品のキャッシュ#7 | . | m=msk:Amazon MSK／注文のイベント#2 | f=flink:Amazon Managed Service for Apache Flink／不正の判定#2
 [region 大阪リージョン] y x [acct 通販アカウント] d p a c [acct データアカウント] i g n l r t m f
 u>p; p>d; p>c; p>a; p>m; d>y both dash; a>x dash; a>r dash; l>t dash; t>n; i>g; m>f both''',
 d_goal='''章 通販のサービスは、注文を Aurora、カートを DynamoDB、繰り返し読む商品を ElastiCache に保存します。
章 データアカウントは、売上の表を 1 つだけ持ちます。加工会社には行と列の許可、広告会社には集計の結果だけを渡します。
読 上の段の左が、大阪リージョンです。カートは東京と大阪の両方で書き込み、注文は東京だけで書き込みます。
読 右の 2 列が、分析と共有です。上から、画像の学習、他社との共有、売上の集計、不正の判定です。図では、Firehose と Glue のジョブを省略しています。''',
 gl_per=10,
 no=('キュー', 'ゲートウェイ', '統合', 'タグ', 'プライマリノード', '拡張', 'イベント', 'コピー'))
CASES = [
dict(skill='1.5.1',
 t='|S3 Tables の Iceberg の表|で、売上を行単位で更新する',
 wrong='CSV を日付ごとに書き直す',
 right='Iceberg の表を行単位で更新する',
 need='返品や訂正を行単位で反映し、Athena・Redshift・EMR から同じ表を使いたい',
 cmp='''
 r=rds:注文と返品 | g=glue:売上の更新 | s-=s3:日付ごとの CSV & t+=s3:Amazon S3 Tables／売上の表
 . | . | a=athena:朝の会議の集計
 - r>g; g>s bad 全部を書き直す; a>s bad 途中が見える
 + r>g; g>t 該当する行だけ; a>t 確定した値だけ''',
 prob='1 件の返品でその日の CSV を全部書き直すため、書き直しの途中に集計すると、同じ日の売上でも、実行するたびに金額が変わった',
 key='「S3 のデータを行単位で更新」「過去の時点を参照」「複数のエンジンで使う」→ Apache Iceberg の表（S3 Tables）',
 kw=('小さいファイルの統合と、古いスナップショットの削除を自動で行いたい', 'Amazon S3 Tables', '汎用バケットの Iceberg の表は、保守の設定が別に必要'),
 d='''場 みなと商店グループの通販の売上は、日付ごとの CSV で S3 に保存しています。返品があると、その日のファイルを全部書き直します。
場 朝の会議で同じ集計を 2 回実行すると、違う金額が表示されました。1 回目の集計が、CSV の書き直しの途中だったためです。
し Iceberg は、更新のたびに新しいスナップショットを作り、確定した後に参照先を切り替えます。集計は、確定した値だけを読みます。
ほ Parquet のファイルを S3 に置くだけの構成は、追加だけのログに向きます。行の更新には、ファイルの書き直しが必要です。
試 「誤った更新の前の状態に、表を戻す」→ Iceberg のスナップショットを指定して、ロールバックします。''',
 fig=dict(title='変更だけを |S3 Tables| に反映し、3 つのエンジンで使う', g='''
 r=rds:Amazon RDS／注文と返品 | d=dms:AWS DMS／変更の取り出し | c=s3:Amazon S3／変更の記録 | . | a=athena:Amazon Athena／調査の SQL
 . | . | g=glue:AWS Glue／MERGE のジョブ | t=s3:Amazon S3 Tables／売上の表 | q=redshift:Amazon Redshift／経営の集計
 . | . | . | k=gluecatalog:AWS Glue Data Catalog／表の定義 | e=emr:Amazon EMR／大量の加工
 [acct 通販アカウント] r [acct データアカウント] d c g t k a q e
 r>d 1; d>c; c>g 2; g>t 3; t>k 4 dash; t>a 5; t>q; t>e''', steps=['AWS DMS が、RDS の注文と返品の変更だけを、継続して S3 に書き出します。', 'Glue のジョブが変更の記録を読み取り、注文番号と商品ごとに最新の 1 行に絞ります。', 'MERGE で、売上の表の該当する行だけを更新・追加・削除します。', '表の定義は Glue Data Catalog に登録します。エンジンごとに定義を作りません。', 'Athena・Redshift・EMR が、同じ表を検索します。エンジンごとのコピーは作りません。'], d='''し DMS の継続的なレプリケーション（CDC）は、RDS for PostgreSQL の論理レプリケーションを有効にして使います。
し S3 Tables を分析サービスと統合すると、テーブルバケットが、Data Catalog の `s3tablescatalog` というカタログに表示されます。
ほ Amazon Data Firehose は、ストリームのデータを、コードを書かずに Iceberg の表へ配信します。DMS は、データベースの変更を取り出します。
試 「S3 の表を、Spark と SQL の両方のエンジンで同時に更新する」→ トランザクションを使える Iceberg の表です。
注 同じ行の変更が 2 件残っていると、MERGE はエラーになります。先に、最新の 1 件に絞ります。'''),
 code=dict(title='|Iceberg の MERGE| で、返品のあった行だけを更新する', sec='Spark SQL ・ Apache Iceberg', cap='変更の記録を売上の表に反映し、過去の時点の売上も集計する SQL', lang='sql', src='''MERGE INTO sales.orders AS t
USING staging.changes AS c
  ON t.order_id = c.order_id AND t.sku = c.sku
WHEN MATCHED AND c.op = 'D' THEN DELETE
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED AND c.op <> 'D' THEN INSERT *;

-- 前日の朝 9 時の時点の売上を、もう一度集計する
SELECT sum(amount) FROM sales.orders
  TIMESTAMP AS OF '2026-12-21 09:00:00';''', marks=[(1, 'MERGE INTO', '更新・削除・追加を、1 つのトランザクションで確定します。'), (4, "c.op = 'D'", 'DMS が記録した、削除の変更です。売上の表からも削除します。'), (10, 'TIMESTAMP AS OF', '指定した時点のスナップショットを検索します。')], d='''し DMS は、変更の種類を I（追加）・U（更新）・D（削除）の 1 文字で記録します。`c.op` は、その列です。
し 2 つのジョブが同じ行を同時に更新すると、後から確定するジョブが失敗します。失敗したジョブは、再試行します。
ほ Athena でも、MERGE・UPDATE・DELETE を実行できます。過去の時点は、`FOR TIMESTAMP AS OF` と書きます。
注 S3 Tables は、古いスナップショットを自動で削除します。参照したい期間に合わせて、`maxSnapshotAgeHours` を設定します。'''),
 table=dict(title='分析用のデータの保存先を、|更新の有無|で選ぶ', cols=['保存先', '特徴', '選ぶ場面'], rows=[('S3 の Parquet ファイル', '低コスト。ファイルの追加が中心', '変更しないログ、長期の保管'), ('S3 Tables（Iceberg の表）', '行の更新、過去の時点の参照、自動の保守', '複数のエンジンで使う、更新のある表'), ('Redshift のテーブル', '多くの利用者の集計を、短い時間で返す', '毎日使うダッシュボード'), ('Redshift Spectrum', 'Redshift から S3 の表を直接検索', 'S3 の古いデータと Redshift の表の結合')], hi=1, d='''し S3 Tables の自動の保守は、小さいファイルの統合（コンパクション）、スナップショットの管理、参照されないファイルの削除の 3 つです。
し コンパクションで統合した後のファイルの大きさは、64〜512 MiB の範囲で設定します。
ほ 汎用バケットの Iceberg の表は、Glue Data Catalog のテーブルの最適化を有効にすると、同じ保守を自動で行えます。
試 「S3 の 10 年分の履歴を、読み込まずに Redshift の表と結合」→ Redshift Spectrum です。'''),
 quiz=[('お客様の依頼に応じて、S3 のデータレイクから特定の会員の行を削除する必要がある。Athena と EMR から同じ表を使う。小さいファイルの統合などの保守も、自動で行いたい。最も少ない運用の負担で実現するには、どうするか。', [('Amazon S3 Tables に Iceberg の表を作成し、DELETE 文で削除する', '行単位で削除でき、ファイルの統合と古いスナップショットの削除も自動です。'), ('汎用バケットに Iceberg の表を作成し、Lambda 関数で毎日 OPTIMIZE を実行する', '行単位で削除できますが、保守の処理を自社で作成・運用する必要があります。'), ('Parquet のファイルを会員番号でパーティション分割し、該当するプレフィックスを削除する', '会員の数だけ小さいファイルに分かれ、検索が遅くなります。保守も自動ではありません。'), ('Redshift に表を読み込み、DELETE と VACUUM を実行する', 'Redshift の表からは削除できますが、S3 の元のファイルには行が残ります。')], '行単位の削除と自動の保守が条件なら、S3 Tables です。'), ('汎用バケットに作成した Iceberg の表に、1 分ごとに書き込んでいる。検索するのは毎回、直近の 1 日分だけだが、Athena の検索が日ごとに遅くなっている。原因と対応の組み合わせはどれか。', [('小さいファイルが増えている。OPTIMIZE でファイルを統合する', '読み取るファイルとメタデータが減り、検索が速くなります。'), ('同時実行のクォータに達している。Athena のクォータの引き上げを申請する', 'クエリがキューで待つ原因です。1 つの検索が、日ごとに遅くなる原因ではありません。'), ('新しいパーティションが登録されていない。クローラーを定期的に実行する', 'Iceberg は、パーティションを表のメタデータで管理します。クローラーは要りません。'), ('S3 のリクエストが制限されている。S3 Transfer Acceleration を有効にする', '遠くのクライアントとの転送を速くする機能です。Athena が読むファイルの数は減りません。')], 'Iceberg の表は、小さいファイルの統合を定期的に行います。')]),

dict(skill='1.5.2',
 t='|Amazon MSK と Flink|で、不正な注文を出荷の前に検出する',
 wrong='夜間のバッチだけで集計する',
 right='ストリームで数秒以内に判定する',
 need='不正な注文を数秒で検出し、5 年分の売上の加工は低いコストで実行したい',
 cmp='''
 o=ecs:注文サービス | d-=rds:注文の表 & k+=msk:注文のイベント | e-=emr:夜間の集計 & f+=flink:1 分間の件数
 . | l+=lambda:保留の依頼 | x=ecs:配送サービス
 - o>d; d>e 1 日 1 回; e>x bad 出荷の後
 + o>k; k>f both 数秒; k>l; l>x 保留''',
 prob='同じカードで 1 分間に 20 件の注文があったが、集計は 1 日 1 回の夜間だけで、翌朝に分かったときには出荷した後だった',
 key='「数秒で判定」「1 分間の件数」→ Apache Flink。「Kafka の API を使う」→ MSK。「夜間の Spark」→ EMR Serverless',
 kw=('ストリームを、コードを書かずに Iceberg の表へ保存したい', 'Amazon Data Firehose', 'MSK と Kinesis Data Streams から読み取れる'),
 d='''場 売上の表は、行単位で更新できるようになりました。次の問題は速さです。同じカードで 1 分間に 20 件の注文が入る不正がありました。
場 夜間の集計で見つけ、翌朝に担当者が確認しましたが、商品は倉庫から出た後でした。
し 注文のイベントを MSK に保存し、Flink がカードごとに 1 分間の件数を数えます。10 件を超えると、出荷を保留します。
ほ 1 件ずつの条件で振り分けるだけなら、EventBridge のルールで足ります。一定の時間の件数や合計を使う判定には、Flink が必要です。
試 「届いた順番のまま、1 週間後にもう一度読み取る」→ イベントを残す MSK か Kinesis Data Streams です。SQS は、処理した後に削除します。''',
 fig=dict(title='|MSK の注文のイベント|を、判定と 5 年分の保存に使う', g='''
 . | o=ecs:Amazon ECS／注文サービス | x=ecs:Amazon ECS／配送サービス | . | .
 f=flink:Amazon Managed Service for Apache Flink／1 分間の件数 | k=msk:Amazon MSK／注文と不正の疑い | l=lambda:AWS Lambda／不正への対応 | n=sns:Amazon SNS／メールの配信 | u=users:不正対策の担当者
 . | h=firehose:Amazon Data Firehose／Iceberg で保存 | s=s3:Amazon S3 Tables／注文のイベント | e=emr:Amazon EMR Serverless／夜間の加工 | .
 [acct 通販アカウント] o x [acct データアカウント] f k l n h s e
 o>k 1; k>f 2 both; k>l; l>x 3; l>n 4; n>u; k>h 5; h>s; s>e 6''', steps=['注文サービスが Kafka の API で、注文のイベントを MSK のトピックに送信します。', 'Flink がカードごとに件数を数え、1 分間に 10 件を超えると、不正の疑いのトピックに書き込みます。', 'Lambda 関数が不正の疑いのトピックを読み取り、配送サービスの API を呼び出して、出荷を保留します。', '同じ Lambda 関数が、SNS で不正対策の担当者にも通知します。', 'Firehose が注文のトピックを読み取り、Iceberg の表に保存します。', 'EMR Serverless が、夜間に 5 年分のデータを加工します。'], d='''し MSK は、保持期間が過ぎるまでイベントを残します。Flink・Lambda・Firehose は、それぞれの位置から同じイベントを読み取ります。
し Firehose で MSK から読み取るには、クラスターの IAM 認証とマルチ VPC 接続を有効にし、クラスターポリシーで許可します。
ほ 追加だけの Iceberg の表なら、MSK の Express ブローカーから、ストリーミングテーブルに直接配信することもできます。
試 「加工会社の Kafka のアプリを、コードを変えずに AWS へ移す」→ Kinesis Data Streams でなく、MSK です。
注 Flink の処理が障害で止まっても、チェックポイントから再開できます。同じ判定が 2 回出力されても問題がないように、べき等に処理します。'''),
 code=dict(title='|Flink SQL| で、1 分間の注文をカードごとに数える', sec='Flink SQL ・ Apache Flink', cap='1 分間の注文が 10 件を超えたカードを、不正の疑いのトピックに出力する SQL', lang='sql', src='''INSERT INTO suspicious_orders
SELECT card_hash,
       window_start,
       COUNT(*) AS orders
FROM TABLE(
  HOP(TABLE orders, DESCRIPTOR(event_time),
      INTERVAL '10' SECOND, INTERVAL '1' MINUTE))
GROUP BY card_hash, window_start, window_end
HAVING COUNT(*) > 10;''', marks=[(6, 'event_time', '届いた時刻でなく、注文した時刻で数えます。'), (7, "'10' SECOND", '1 分間のウィンドウを、10 秒ずつずらします。境目をまたぐ集中も検出できます。'), (9, 'HAVING', '10 件を超えたカードだけを、不正の疑いのトピックに出力します。')], d='''し `HOP` はスライディングウィンドウです。重ならないウィンドウは `TUMBLE`、操作が途切れるまでのまとまりは `SESSION` を使います。
し ウォーターマークで、遅れて届くイベントを待つ時間を決めます。その時間を過ぎたイベントは、集計に入りません。
試 「5 分ごとに、重複なしで合計する」→ タンブリングウィンドウです。
注 ウィンドウが重なるため、同じカードが続けて出力されます。受け取る側は、同じ出荷を 2 回保留しないようにします。'''),
 table=dict(title='ストリームとバッチの分析サービスを、|要件|で選ぶ', cols=['要件', '選ぶサービス', '特徴'], rows=[('Kafka のアプリを、変更せずに使う', 'Amazon MSK', '容量の管理を減らすなら MSK Serverless'), ('AWS のサービスと連携するストリーム', 'Amazon Kinesis Data Streams', 'Lambda や Firehose が直接読み取る'), ('時間のウィンドウでの集計と判定', 'Managed Service for Apache Flink', '状態を保持し、障害の後に再開する'), ('Spark・Hive での大量の加工', 'Amazon EMR', '待機のコストをなくすなら Serverless'), ('Salesforce などの SaaS の取り込み', 'Amazon AppFlow', 'コードを書かずに、列のマスクも設定')], hi=2, d='''し EMR Serverless は、ジョブを送信すると自動で開始します。既定では、15 分間ジョブがないと自動で停止します。
し AppFlow のフローは、スケジュール・イベント・オンデマンドの 3 つの方法で開始します。
ほ AWS Glue も、Spark のジョブをサーバーレスで実行します。Spark や Hive の設定を細かく調整する既存のジョブは、EMR に移す方が変更が少なくなります。
試 「シャードの数を管理せずに、急な増加に対応する」→ Kinesis Data Streams のオンデマンドモードです。'''),
 quiz=[('SaaS の営業管理システムから、変更された顧客データを 1 時間ごとに S3 に取り込む。電話番号の列はマスクする。コードを書かずに、最も少ない運用の負担で実現するには、どうするか。', [('Amazon AppFlow のフローを作成し、スケジュールでの実行と列のマスクを設定する', '対応する SaaS から変更された分を取り込み、マスクやフィルターも設定だけで行えます。'), ('AWS DMS のタスクを作成し、SaaS から継続してレプリケーションする', 'DMS のソースはデータベースなどです。SaaS の API には接続できません。'), ('AWS Glue のジョブを 1 時間ごとに実行し、取り込みとマスクを行う', '取り込みと加工のジョブを、自社で作成・保守する必要があります。'), ('Amazon Data Firehose のストリームを作成し、SaaS のデータを 1 時間ごとに読み取る', 'Firehose は、送信されたデータを配信します。SaaS の API を定期的に呼び出す機能はありません。')], 'SaaS と S3 の間の、コードを書かない取り込みは AppFlow です。'), ('Amazon EC2 上の EMR クラスターを常に起動しているが、Spark のジョブを実行するのは 1 日 2 時間だけである。処理の量は、日によって 10 倍変わる。Spark のコードを変更せずに、コストと容量の管理を減らすには、どうするか。', [('Amazon EMR Serverless に移行し、ジョブの実行中だけリソースを使う', '処理の量に合わせて自動で増減し、待機中のコストと容量の計画がなくなります。'), ('EMR のマネージドスケーリングを有効にし、ノードの数を自動で増減する', '処理の量には合いますが、待機中もプライマリノードとコアノードの料金がかかります。'), ('タスクノードを、スポットインスタンスに変更する', '単価は下がりますが、常に起動しているクラスターの待機中のコストが残ります。'), ('Amazon Redshift Serverless に移行し、同じ加工を SQL で実行する', '使わない時間のコストは減りますが、Spark のコードを SQL に書き直す必要があります。')], '短い時間だけの Spark のジョブは、EMR Serverless で実行します。')]),

dict(skill='1.5.3',
 t='|Aurora・DynamoDB・Redshift|に、注文と履歴と集計を分ける',
 wrong='1 つの RDS にすべて保存する',
 right='用途ごとにデータベースを分ける',
 need='注文の処理を、月末の集計と、閲覧の履歴の急増から切り離したい',
 cmp='''
 o=ecs:注文サービス | a-=rds:Amazon RDS／CPU 100% & b+=aurora:注文 | r+=redshift:売上の集計 | u=users:経理
 p=ecs:商品サービス | d+=dynamodb:閲覧の履歴 | . | .
 - o>a; p>a; u>a bad
 + o>b; p>d; b>r; u>r''',
 prob='月末に経理が売上を集計すると、1 つの RDS の CPU が 100% になり、通販サイトの注文も処理できなくなった',
 key='「結合とトランザクション」→ Aurora。「キーで大量に読み書き」→ DynamoDB。「大量のデータの集計」→ Redshift',
 kw=('人と商品のつながりを何度もたどり、関連する商品を探したい', 'Amazon Neptune', '関係をたどる検索に向くグラフデータベース'),
 d='''場 不正な注文は、出荷の前に止まるようになりました。一方、注文・会員・商品・閲覧の履歴・集計は、まだ 1 つの RDS for PostgreSQL を使っています。
場 月末に経理が集計を始めると、商品ページの表示に 8 秒かかり、注文を確定する処理もタイムアウトしました。
し Aurora と DynamoDB は、1 件ずつの読み書きに向きます。Redshift は列単位で保存するので、一部の列だけを読む集計に向きます。
ほ RDS のリードレプリカでも、集計の負荷を分けられます。ただし行単位で保存するため、大量のデータの集計は Redshift より遅くなります。
試 「アプリの SQL を変えずに、読み取りだけを増やす」→ データベースを分けずに、リードレプリカを追加します。''',
 fig=dict(title='|ゼロ ETL 統合|で、注文の処理と売上の集計を分離する', g='''
 o=ecs:Amazon ECS／注文サービス | a=aurora:Amazon Aurora／注文・会員・商品 | r=redshift:Amazon Redshift／売上の集計 | u=users:経理
 p=ecs:Amazon ECS／商品サービス | d=dynamodb:Amazon DynamoDB／閲覧の履歴 | s=s3:Amazon S3 Tables／5 年分の売上 | .
 [acct 通販アカウント] o p a d [acct データアカウント] r s
 o>a 1; p>d 2; a>r 3 dash; u>r 4; r>s 5''', steps=['注文サービスは、注文と明細を 1 つのトランザクションで Aurora PostgreSQL に書き込みます。', '商品サービスは、閲覧の履歴を DynamoDB に保存します。セールの 20 倍の増加にも対応します。', 'ゼロ ETL 統合が、注文の変更を Redshift に継続して反映します。取り込みのジョブは作りません。', '経理は Redshift で集計します。注文を処理する Aurora には、負荷がかかりません。', '過去の売上は、Redshift から S3 Tables の表を直接検索し、今月の注文と結合します。'], d='''し ゼロ ETL 統合は、最初に既存のデータをコピーし、その後は変更だけを反映します。遅れは、通常は数秒から数分です。
し 別のアカウントの Redshift に反映するときは、Redshift のリソースポリシーで、送信元のアカウントとクラスターを許可します。
ほ Athena の横串検索（フェデレーテッドクエリ）は、データを動かさずに Aurora を検索します。集計の負荷は、Aurora にかかります。
試 「DynamoDB の表を、読み込み容量を使わずに S3 で分析する」→ DynamoDB の S3 へのエクスポートです。
注 ゼロ ETL で反映した表は、Redshift では読み取り専用です。加工した結果は、別の表に保存します。'''),
 code=dict(title='|集計に使う表だけ|を、Redshift に継続して反映する', sec='AWS CLI ・ Amazon Aurora', cap='Aurora の注文の表を Redshift に反映する、ゼロ ETL 統合を作成するコマンド', lang='bash', src='''aws rds create-integration \\
  --integration-name orders-to-redshift \\
  --source-arn "$AURORA_CLUSTER_ARN" \\
  --target-arn "$REDSHIFT_NAMESPACE_ARN" \\
  --data-filter 'include: shop.public.orders,
                 include: shop.public.order_items'

# Redshift で実行：統合のデータを検索するデータベースを作成する
# CREATE DATABASE orders_db
#   FROM INTEGRATION '<統合 ID>' DATABASE shop;''', marks=[(4, 'target-arn', '反映先は、データアカウントの Redshift の名前空間です。'), (5, 'data-filter', '集計に使う 2 つの表だけを反映します。会員の表は含めません。'), (10, 'FROM INTEGRATION', '経理は、作成したデータベースの表を SQL で検索します。')], d='''し データフィルターは「データベース.スキーマ.表」の形で、`include` と `exclude` を指定します。
ほ AWS DMS でも、Redshift に継続して複製できます。レプリケーションのタスクと容量は、自社で管理します。
試 「統合を作成したのに、一部の表だけが反映されない」→ 主キーのない表か、データフィルターの対象から外れた表です。
注 会員の氏名や住所が集計に要らないなら、反映する表から外します。Redshift 側の列の許可より、確実に保護できます。'''),
 table=dict(title='データベースを、|アクセスパターンと一貫性|で選ぶ', cols=['要件', '選ぶデータベース', '特徴'], rows=[('表の結合、複数の行のトランザクション', 'Amazon Aurora・Amazon RDS', '書き込みは 1 台のライターで処理'), ('キーでの読み書き、急な増加', 'Amazon DynamoDB', 'ミリ秒の応答。結合はできない'), ('大量のデータの集計', 'Amazon Redshift', '列単位で保存し、並列に集計'), ('複数リージョンで書き込む、強い一貫性の SQL', 'Amazon Aurora DSQL', 'PostgreSQL 互換のサーバーレス'), ('全文検索、ログの検索', 'Amazon OpenSearch Service', '元のデータは別のデータベースに保存')], hi=2, d='''し DynamoDB の 1 項目は、400 KB までです。大きい本文や画像は S3 に保存し、項目には保存先だけを書きます。
ほ MongoDB と互換の API が条件なら Amazon DocumentDB、Cassandra と互換なら Amazon Keyspaces です。
試 「使わない時間が長い、PostgreSQL の検証環境」→ Aurora serverless です。使わない間は、0 ACU まで減らせます。
注 DynamoDB は、後から検索の条件が増えると、グローバルセカンダリインデックスの追加が必要です。始めに、アクセスパターンを一覧にします。'''),
 quiz=[('ゲームのプレイヤーの持ち物を、プレイヤー ID で読み書きする。発売日には毎秒 100 万件のリクエストが見込まれる。表の結合は不要で、応答は 10 ミリ秒未満とし、障害でもデータを失わない。運用の負担が最も少ないデータベースはどれか。', [('Amazon DynamoDB のオンデマンドモード', 'キーでの読み書きを大きな規模でもミリ秒で処理し、サーバーの管理も要りません。'), ('Amazon Aurora PostgreSQL と、15 台の Aurora レプリカ', '読み取りは分散できますが、書き込みは 1 台のライターに集中します。'), ('Amazon ElastiCache for Valkey のクラスターモード', '応答は速くなりますが、障害で直前の書き込みを失うことがあります。主な保存先には向きません。'), ('Amazon Redshift Serverless', '集計のためのデータウェアハウスです。1 件ずつの大量の読み書きには向きません。')], 'キーでの大量の読み書きと、結合なし・ミリ秒の応答は、DynamoDB の条件です。'), ('Aurora PostgreSQL の注文データを、数分以内の遅れで Redshift に反映して集計したい。取り込みのパイプラインは、開発も運用もしたくない。本番の注文の処理にも、影響を与えたくない。どうするか。', [('Aurora と Redshift のゼロ ETL 統合を作成する', '変更が継続して反映されます。取り込みのジョブの開発と運用は要りません。'), ('Redshift のフェデレーテッドクエリで、Aurora の表を直接検索する', 'パイプラインは要りませんが、集計のたびに、本番の Aurora に負荷がかかります。'), ('Aurora のスナップショットを毎晩 S3 にエクスポートし、COPY で読み込む', '遅れが最大で 1 日になり、読み込みのジョブの運用も必要です。'), ('AWS Glue のジョブを 1 分ごとに実行し、更新された行を読み込む', 'ジョブの開発と運用が必要です。本番のデータベースにも、検索の負荷がかかります。')], '開発なしで、Aurora の変更を Redshift に反映するのは、ゼロ ETL 統合です。')]),

dict(skill='1.5.4',
 t='|Aurora Global Database|で、注文を大阪に複製する',
 wrong='毎日スナップショットをコピーする',
 right='Global Database で複製する',
 need='大阪で注文を低遅延で読み取り、東京の障害では、数分で書き込みを大阪に切り替えたい',
 cmp='''
 o=ecs:注文サービス | a=aurora:プライマリ | s-=aurora:スナップショット & c+=aurora:セカンダリ
 . | . | w=servers:大阪の倉庫
 [region 東京リージョン] o a [region 大阪リージョン] s c
 - o>a; a>s dash 1 日 1 回; w>a bad 東京を検索
 + o>a; a>c dash 1 秒未満; w>c''',
 prob='大阪への備えは 1 日 1 回のスナップショットだけで、東京の障害では最大 1 日分の注文を失い、復元に 3 時間かかる',
 key='「別のリージョンで低遅延の読み取り」「RPO は約 1 秒」「書き込みは 1 か所」→ Aurora Global Database',
 kw=('1 つのリージョンの中で、AZ の障害のときに自動で切り替えたい', '別の AZ に Aurora レプリカを追加', 'Global Database は、リージョンの障害への備え'),
 d='''場 注文は Aurora に分かれました。しかし、大阪の倉庫の端末は東京の Aurora を検索するため、一覧の表示が遅れます。
場 障害の訓練では、大阪で復元できる注文は、最大で 1 日前の分まででした。復元には 3 時間かかりました。
し 複製は、ストレージの層にある専用のインフラストラクチャで行います。東京のライターの性能には、ほとんど影響しません。
ほ RDS for PostgreSQL では、クロスリージョンのリードレプリカを使います。遅れが負荷で変わり、昇格した後は複製を作り直します。
試 「マルチリージョンの SQL で、RPO を 0 にする」→ 非同期の Global Database でなく、Aurora DSQL です。''',
 fig=dict(title='|Global Database| で、注文を通常 1 秒未満の遅れで複製する', g='''
 . | . | w=aurora:Aurora Global Database／プライマリ | . | o=ecs:Amazon ECS／注文サービス
 . | . | . | e=tag:グローバルライターエンドポイント | .
 u=servers:大阪の倉庫 | x=ecs:Amazon ECS／入出荷の画面 | s=aurora:Aurora Global Database／セカンダリ | . | .
 [region 東京リージョン] o w [region 大阪リージョン] x s
 o>e 1; e>w 2; w>s 3 dash; u>x 4; x>s; e>s 5 切り替え後 dash''', steps=['注文サービスは、グローバルライターエンドポイントに接続します。', 'エンドポイントは、プライマリである東京のライターを指します。書き込みは、東京だけで処理します。', '変更は、ストレージの層で大阪のセカンダリに複製されます。遅れは、通常 1 秒未満です。', '大阪の倉庫の画面は、同じリージョンのセカンダリのリーダーで注文を検索します。', '切り替えると、大阪がプライマリになります。エンドポイントの接続先も、自動で大阪に変わります。'], d='''し セカンダリは、最大 10 のリージョンに追加できます。DB インスタンスを置かない「ヘッドレス」の構成なら、ストレージと複製のコストだけで備えられます。
し Aurora PostgreSQL では、`rds.global_db_rpo` で RPO の上限を設定できます。遅れが上限を超えると、書き込みを待たせます。
ほ Aurora serverless をセカンダリに使うと、ふだんは小さい容量で待機し、切り替えた後に自動で拡張します。
試 「セカンダリの遅れを監視する」→ CloudWatch の `AuroraGlobalDBReplicationLag` です。
注 東京の障害を検出しても、自動では切り替わりません。担当者か自動化した手順が、フェイルオーバーの API を呼び出します。'''),
 code=dict(title='|スイッチオーバーとフェイルオーバー|を、訓練と障害で使い分ける', sec='AWS CLI ・ Amazon Aurora', cap='訓練のときと東京の障害のときに、書き込みを大阪に切り替えるコマンド', lang='bash', src='''# 訓練・保守：大阪が同期した後に切り替える（データの損失なし）
aws rds switchover-global-cluster \\
  --global-cluster-identifier minato-orders \\
  --target-db-cluster-identifier "$OSAKA_CLUSTER_ARN"

# 東京の障害：複製されていない変更の損失を承認して切り替える
aws rds failover-global-cluster \\
  --global-cluster-identifier minato-orders \\
  --target-db-cluster-identifier "$OSAKA_CLUSTER_ARN" \\
  --allow-data-loss''', marks=[(2, 'switchover', '両方のリージョンが正常なときに使います。データは失いません。'), (7, 'failover', '東京のリージョンの障害のときに使います。'), (10, 'allow-data-loss', '複製されていない変更が失われることを、承認する指定です。')], d='''し スイッチオーバーの後は、東京がセカンダリになり、複製も続きます。訓練の後は、同じコマンドで東京に戻せます。
ほ `remove-from-global-cluster` は、セカンダリを切り離し、独立したクラスターにする操作です。複製は、作り直しになります。
試 「四半期ごとの訓練で、データを失わずに大阪へ切り替える」→ フェイルオーバーでなく、スイッチオーバーです。
注 切り替えるかどうかの条件と、判断する担当者を、先に決めておきます。障害の範囲が分からないまま待つと、停止の時間が延びます。'''),
 table=dict(title='データベースの複製の方式を、|備える障害|で選ぶ', cols=['方式', '備える障害と特徴', '読み取りの分散'], rows=[('マルチ AZ 配置（スタンバイ 1 台）', 'AZ の障害。自動で切り替え', 'できない'), ('マルチ AZ DB クラスター（スタンバイ 2 台）', 'AZ の障害。切り替えは通常 35 秒未満', 'できる'), ('リードレプリカ', '読み取りの集中。昇格は手動', 'できる'), ('Aurora レプリカ', 'AZ の障害と読み取り。最大 15 台', 'できる'), ('Aurora Global Database', 'リージョンの障害。最大 10 リージョン', 'できる')], hi=4, d='''し マルチ AZ DB クラスターは、RDS for MySQL と RDS for PostgreSQL で使えます。スタンバイ 2 台は、読み取りにも使えます。
し Aurora のストレージは、3 つの AZ に 6 つのコピーを保存します。レプリカを追加しても、データのコピーは増えません。
試 「マルチ AZ 配置（スタンバイ 1 台）のスタンバイで、レポートを作る」→ できません。リードレプリカを追加します。
注 リードレプリカは非同期の複製です。書き込んだ直後の値は、読めないことがあります。'''),
 quiz=[('Aurora MySQL を東京で使っている。欧州の利用者の読み取りを速くし、東京の障害では RPO を数秒、RTO を数分にしたい。書き込みは東京だけでよい。運用の負担が最も少ない方法はどれか。', [('Aurora Global Database で、欧州のリージョンにセカンダリクラスターを追加する', '通常 1 秒未満の遅れで複製され、障害のときはセカンダリに切り替えられます。'), ('binlog のレプリケーションで、欧州に Aurora のリードレプリカのクラスターを作成する', '負荷が高いと遅れが大きくなり、RPO を守れないことがあります。切り替えの手順も自社で管理します。'), ('AWS Backup で、スナップショットを 1 時間ごとに欧州へコピーする', '欧州の読み取りには使えません。障害では、最大で 1 時間分の変更を失います。'), ('東京のクラスターに、Aurora レプリカを 15 台まで追加する', 'レプリカは同じリージョンにあります。欧州の遅延と、リージョンの障害には対応できません。')], 'RPO が数秒で、別のリージョンでも読み取るなら、Aurora Global Database です。'), ('Aurora Global Database のセカンダリのリージョンで動くアプリが、少量の書き込みも行うようになった。アプリの接続先は、1 つのままにしたい。どうするか。', [('セカンダリクラスターで、書き込み転送を有効にする', 'セカンダリに送られた書き込みが、プライマリのリージョンに転送されます。'), ('セカンダリクラスターを切り離し、独立したクラスターとして使う', '書き込めるようになりますが、複製が止まり、2 つのデータが別々になります。'), ('セカンダリのリージョンに、Amazon RDS Proxy を追加する', '接続をプールする機能です。書き込みを、別のリージョンに転送しません。'), ('セカンダリクラスターに、Aurora レプリカを追加する', '読み取りの処理能力は増えますが、書き込みはできません。')], 'セカンダリからの少量の書き込みは、書き込み転送で処理します。')]),

dict(skill='1.5.4',
 t='|DynamoDB グローバルテーブル|で、大阪からもカートに書き込む',
 wrong='カートの表を東京だけに置く',
 right='東京と大阪にレプリカを置く',
 need='東京と大阪のどちらでもカートに書き込み、片方の障害でも受付を続けたい',
 cmp='''
 u=users:お客様 | a=ecs:東京のカート | t=dynamodb:カートの表
 . | b=ecs:大阪のカート | o+=dynamodb:カートの表
 [region 東京リージョン] a t [region 大阪リージョン] b o
 - u>a; u>b; a>t; b>t bad 東京に依存
 + u>a; u>b; a>t; b>o; t>o both 複製''',
 prob='カートの表は東京だけにあり、大阪のアプリも東京の表に書き込むため、東京の障害では、全国のお客様がカートに追加できない',
 key='「複数のリージョンで書き込み」「切り替えの作業なし」「キーで読み書き」→ DynamoDB グローバルテーブル',
 kw=('確定した書き込みを、リージョンの障害でも 1 件も失いたくない', 'マルチリージョンの強い整合性（MRSC）', '3 つのリージョンが必要。書き込みの遅延は増える'),
 d='''場 注文は、大阪でも読み取れるようになりました。一方、DynamoDB のカートの表は、東京のリージョンだけにあります。
場 大阪でもカートサービスを動かしましたが、書き込み先は東京の表です。東京の障害では、大阪のサービスも止まります。
し 既存の表に大阪のレプリカを追加すると、グローバルテーブルになります。既定の整合性は、結果整合性（MREC）です。
ほ Aurora Global Database で書き込めるのは、プライマリの 1 つのリージョンだけです。障害のときは、切り替えの操作が必要です。
試 「2 つのリージョンで、セッションの情報を読み書きする」→ グローバルテーブルです。ElastiCache の Global Datastore は、セカンダリが読み取り専用です。''',
 fig=dict(title='|グローバルテーブル|で、カートの変更を相互に複製する', g='''
 . | h=r53:Route 53 ヘルスチェック／リージョンの監視 | b=alb:Application Load Balancer／東京 | a=ecs:Amazon ECS／カートサービス | t=dynamodb:Amazon DynamoDB／レプリカ
 u=users:お客様 | r=r53:Amazon Route 53／レイテンシールーティング | . | . | .
 . | . | c=alb:Application Load Balancer／大阪 | d=ecs:Amazon ECS／カートサービス | e=dynamodb:Amazon DynamoDB／レプリカ
 [region 東京リージョン] b a t [region 大阪リージョン] c d e
 u>r 1; r>b; r>c; b>a 2; c>d; a>t 3; d>e; t>e 4 both dash; h>b 5 dash; h>r dash''', steps=['Route 53 が、正常なリージョンのうち、レイテンシーが低い方の ALB の IP アドレスを返します。', 'ALB が、同じリージョンの ECS のカートサービスにリクエストを転送します。', 'カートサービスは、同じリージョンのレプリカに読み書きします。', '変更は、もう一方のレプリカに非同期で複製されます。通常 1 秒以内です。', '東京の ALB のヘルスチェックが失敗すると、Route 53 は大阪だけを返します。'], d='''し 同じ項目を 2 つのリージョンで同時に更新すると、最後の書き込みだけが残ります（Last Writer Wins）。
し カート全体を 1 項目にすると、同時の追加で、片方の商品が消えます。商品ごとに 1 項目に分けます。
ほ Global Accelerator を使うと、DNS のキャッシュの影響を受けずに、正常なリージョンに切り替えられます。
試 「誤って削除した項目を元に戻す」→ 削除も複製されるので、ポイントインタイムリカバリで復元します。
注 片方の障害では、残ったリージョンに全部のリクエストが集まります。テーブルの上限と ECS の最大タスク数は、2 リージョン分で設定します。'''),
 code=dict(title='|グローバルテーブル|を、東京と大阪のレプリカで作成する', sec='CloudFormation ・ Amazon DynamoDB', cap='東京と大阪にレプリカを持つ、カートのグローバルテーブルの定義', lang='yaml', src='''CartTable:
  Type: AWS::DynamoDB::GlobalTable
  Properties:
    TableName: cart
    BillingMode: PAY_PER_REQUEST
    MultiRegionConsistency: EVENTUAL
    AttributeDefinitions:
      - { AttributeName: customerId, AttributeType: S }
      - { AttributeName: sku, AttributeType: S }
    KeySchema:
      - { AttributeName: customerId, KeyType: HASH }
      - { AttributeName: sku, KeyType: RANGE }
    StreamSpecification: { StreamViewType: NEW_AND_OLD_IMAGES }
    Replicas:
      - Region: ap-northeast-1
        PointInTimeRecoverySpecification:
          { PointInTimeRecoveryEnabled: true }
      - Region: ap-northeast-3''', marks=[(6, 'EVENTUAL', '結果整合性（MREC）です。STRONG にすると、MRSC になります。'), (12, 'sku', '商品ごとに 1 項目にし、同時の更新の競合を減らします。'), (17, 'PointInTimeRecoveryEnabled', '誤った削除も複製されます。復元できるように、有効にします。')], d='''し このスタックは、1 つのリージョンだけに作成します。ほかのリージョンのレプリカも、同じスタックで管理します。
し `MultiRegionConsistency` を省略すると、MREC になります。MRSC にできるのは、データのない表だけです。
ほ `AWS::DynamoDB::Table` は、1 つのリージョンの表を作るリソースです。レプリカは指定できません。
注 既存の表を移すときは、テンプレートの型を書き換えません。表が削除されるおそれがあるので、リソースのインポートを使います。'''),
 table=dict(title='マルチリージョンのデータベースを、|整合性と RPO|で選ぶ', cols=['データベース', '書き込めるリージョン', 'RPO と注意'], rows=[('DynamoDB グローバルテーブル（MREC）', 'すべてのレプリカ', '通常 1 秒前後。同時の更新は、最後の書き込みが残る'), ('DynamoDB グローバルテーブル（MRSC）', 'すべてのレプリカ', '0。3 つのリージョンが必要'), ('Aurora Global Database', 'プライマリの 1 つだけ', '通常 1 秒前後。切り替えの操作が必要'), ('Aurora DSQL', 'ピアの 2 つか 3 つ', '0。PostgreSQL 互換の SQL')], hi=0, d='''し MRSC は、3 つのレプリカか、2 つのレプリカとウィットネスで構成します。東京・大阪・ソウルの組み合わせで作成できます。
し ウィットネスは、変更の記録だけを保存します。アプリからの読み書きはできません。
ほ DynamoDB Streams と Lambda でも複製できますが、再試行と競合の処理を自社で開発します。
試 「ポイントの残高のように、古い値を読めない」→ 強い整合性の MRSC か、Aurora DSQL です。
注 MRSC は、別のリージョンへの保存を待ってから書き込みを完了します。書き込みの遅延は、MREC より大きくなります。'''),
 quiz=[('会員のポイントの残高を、複数のリージョンで読み書きする。リージョンの障害でも、完了した書き込みを 1 件も失ってはならない。データベースは NoSQL でよく、複製の処理は開発しない。どうするか。', [('DynamoDB グローバルテーブルを、マルチリージョンの強い整合性（MRSC）で作成する', '別のリージョンへの保存を待ってから書き込みを完了するので、RPO は 0 です。'), ('DynamoDB グローバルテーブルを、結果整合性（MREC）で作成する', '複製は非同期です。障害の直前の書き込みを失うことがあります。'), ('MREC のグローバルテーブルを作成し、TransactWriteItems で書き込む', 'トランザクションが有効なのは、書き込んだリージョンの中だけです。複製は非同期のままです。'), ('DynamoDB Streams と Lambda 関数で、別のリージョンの表に書き込む', '非同期の複製です。再試行や競合の処理も、自社で開発する必要があります。')], 'NoSQL で RPO 0 なら、グローバルテーブルの MRSC です。'), ('DynamoDB グローバルテーブル（MREC）で、東京と大阪のアプリが、同じ商品の在庫の項目を同時に 1 ずつ減らしている。在庫の数が、実際に売れた数と合わない。最も適切な対策はどれか。', [('在庫の項目ごとに、書き込むリージョンを 1 つに決める', '同じ項目を 2 つのリージョンで同時に更新しないので、上書きが起きません。'), ('在庫が 1 以上であることを条件に、条件付き書き込みで更新する', '条件は、書き込んだリージョンの値だけで判定します。両方の更新が成功します。'), ('在庫を読み取るときに、強い整合性の読み込みを指定する', 'MREC では、ほかのリージョンの直前の書き込みは読めないことがあります。'), ('テーブルの書き込み容量を増やす', '原因は、容量の不足でなく、同時の更新の競合です。')], 'MREC では、最後の書き込みが残ります。同時に更新する項目は、書き込むリージョンを決めます。')]),

dict(skill='1.5.5',
 t='|Amazon FSx for Lustre|で、S3 の画像を GPU 100 台に渡す',
 wrong='学習の画像を EFS にコピーする',
 right='S3 と連携した Lustre で読む',
 need='200 TB の画像を GPU 100 台に毎秒 100 GB で渡し、元の画像は S3 に残したい',
 cmp='''
 s=s3:棚の画像 200 TB | e-=efs:画像のコピー & f+=fsxl:S3 と連携 | g=sagemaker:SageMaker トレーニングジョブ／GPU 100 台
 . | . | m=s3:学習済みモデル
 - s>e 全部をコピー; e>g bad 待ち時間 60%; g>m
 + s>f 読むときに取得; f>g 毎秒 100 GB; g>m''',
 prob='200 TB の画像を EFS にコピーして学習したところ、GPU 100 台への読み込みが追いつかず、学習の時間の 60% が待ち時間になった',
 key='「HPC・機械学習」「S3 と連携」「高いスループット」→ FSx for Lustre。「Windows」「SMB」→ FSx for Windows',
 kw=('EC2 のデータベースに、1 つのボリュームで 10 万 IOPS が必要', 'EBS の io2 Block Express', '最大 256,000 IOPS。gp3 は 80,000 IOPS まで'),
 d='''場 カートも、大阪で使えるようになりました。次は、棚の画像を解析するモデルの学習です。社内の共有ファイルは EFS に置く決まりで、画像もコピーしました。
場 GPU 100 台は、料金がかかる時間の 60% を、画像の読み込み待ちに使っていました。
し FSx for Lustre は、ファイルを多数のサーバーに分散して保存します。容量を増やすと、スループットも増えます。
ほ EFS は、多数の Linux のサーバーでの共有と、容量の自動の増減に向きます。ファイルの共有だけが目的なら、EFS を選びます。
試 「計算の間だけ使う、一時的な高速の保存先」→ FSx for Lustre のスクラッチです。長く使うなら、パーシステントを選びます。''',
 fig=dict(title='S3 の画像を、|FSx for Lustre| から GPU に渡す', g='''
 b=s3:Amazon S3／棚の画像 200 TB | f=fsxl:Amazon FSx for Lustre／/images | g=sagemaker:SageMaker トレーニングジョブ／GPU 100 台
 a=s3gir:S3 Glacier Instant Retrieval／古い画像 | . | m=s3:Amazon S3／学習済みモデル
 [acct データアカウント] b f g a m [vpc] f g [az アベイラビリティーゾーン a] f g
 b>f 1; f>g 2; g>m 3; b>a 4 ライフサイクル''', steps=['FSx for Lustre を S3 のバケットに関連付けます。一覧を先に取り込み、中身は最初に読むときに取得します。', 'GPU 100 台が、同じ AZ のファイルシステムから、合計で毎秒 100 GB の画像を並列に読み込みます。', '学習が終わると、SageMaker AI がモデルを S3 に保存します。ファイルシステムは削除します。', '学習に使わなくなった画像は、S3 ライフサイクルで、低コストのストレージクラスに移します。'], d='''し SSD のパーシステントでは、1 TiB あたり 125・250・500・1,000 MB/秒から選びます。200 TiB で 500 MB/秒なら、合計は約 100 GB/秒です。
し トレーニングジョブは VPC に接続し、ファイルシステムと同じサブネットかつ、通信を許可したセキュリティグループを使います。
ほ Amazon S3 Files は、S3 のバケットをファイルシステムとして共有する機能です。既存のアプリから、S3 のデータをファイルとして扱う用途に向きます。
試 「読み込みを待つ GPU の使用率が低い」→ GPU を増やさずに、ストレージのスループットを確かめます。
注 FSx for Lustre は、1 つの AZ に作成します。元の画像は、S3 に残します。'''),
 code=dict(title='S3 のバケットを、|FSx for Lustre| に関連付ける', sec='AWS CLI ・ Amazon FSx', cap='画像のバケットを、ファイルシステムの /images に関連付けるコマンド', lang='bash', src='''aws fsx create-data-repository-association \\
  --file-system-id fs-0123456789example \\
  --file-system-path /images \\
  --data-repository-path s3://minato-shelf-images \\
  --s3 'AutoImportPolicy={Events=[NEW,CHANGED,DELETED]},
        AutoExportPolicy={Events=[NEW,CHANGED]}' \\
  --batch-import-meta-data-on-create''', marks=[(5, 'AutoImportPolicy', 'S3 で追加・変更・削除した画像を、ファイルの一覧に自動で反映します。'), (6, 'AutoExportPolicy', 'ファイルシステムで作成・変更したファイルを、S3 に自動で書き出します。'), (7, 'batch-import-meta-data', '既存の画像の名前と大きさを、作成のときに取り込みます。')], d='''し 関連付けは、1 つのファイルシステムに 8 つまで作成できます。バケットかプレフィックスを、1 つのディレクトリに対応させます。
し `lfs hsm_restore` コマンドで、画像の中身を学習の前にまとめて取り込めます。最初のエポックも速くなります。
ほ AWS DataSync は、ファイルを決めた時刻に転送するサービスです。S3 のファイルを開いたときに取得する機能はありません。
試 「S3 に追加した画像が、ファイルの一覧に表示されない」→ 自動インポートのイベントに `NEW` があるかを確かめます。
注 同じファイルを S3 と Lustre の両方で変更すると、片方の変更が失われることがあります。変更する場所は、1 つに決めます。'''),
 table=dict(title='ストレージを、|接続の方法と共有の範囲|で選ぶ', cols=['要件', '選ぶサービス', '特徴'], rows=[('API で、大量のオブジェクトを低コストで保存', 'Amazon S3', '容量の上限がない'), ('1 台の EC2 のディスクで、高い IOPS', 'Amazon EBS（io2 Block Express）', '最大 256,000 IOPS、耐久性 99.999%'), ('多数の Linux のサーバーでファイルを共有', 'Amazon EFS', 'NFS。容量は自動で増減'), ('Windows の共有フォルダー', 'Amazon FSx for Windows File Server', 'SMB と Active Directory に対応'), ('学習や HPC で、S3 のデータを高速に読む', 'Amazon FSx for Lustre', '多数のサーバーから並列に読み取り')], hi=4, d='''し gp3 は、1 ボリュームで最大 80,000 IOPS・2,000 MiB/秒です。IOPS とスループットを、容量とは別に設定できます。
ほ NFS と SMB の両方で同じデータを使うなら、FSx for NetApp ONTAP です。ZFS のファイルサーバーの移行先は、FSx for OpenZFS です。
試 「1 つの EBS ボリュームを、2 台の EC2 で使う」→ 同じ AZ の io1・io2 のマルチアタッチと、クラスター対応のファイルシステムです。
注 インスタンスストアは高速ですが、インスタンスを停止するとデータが消えます。作り直せる一時ファイルだけに使います。'''),
 quiz=[('Windows Server の EC2 インスタンス 40 台で、同じファイルを共有する。既存の Active Directory のアクセス権と SMB を使う。AZ の障害でも、自動で切り替えて使い続けたい。運用の負担が最も少ないストレージはどれか。', [('Amazon FSx for Windows File Server のマルチ AZ', 'SMB と Active Directory に対応し、障害のときは別の AZ のファイルサーバーに自動で切り替わります。'), ('Amazon EFS のリージョンのファイルシステム', '複数の AZ で使えますが、NFS のファイルシステムです。Windows のインスタンスには対応していません。'), ('EC2 で動かす、Amazon S3 File Gateway の SMB ファイル共有', 'Active Directory に対応しますが、1 つのゲートウェイは 1 つの AZ で動きます。自動では切り替わりません。'), ('Amazon EBS の io2 ボリュームのマルチアタッチ', '接続できるのは、同じ AZ の 16 台までです。40 台での共有と AZ の障害に対応できません。')], 'SMB と Active Directory が条件なら、FSx for Windows File Server です。'), ('EC2 で動かすデータベースに、10 万 IOPS を安定して提供する。ボリュームの耐久性は 99.999% が必要である。インスタンスを停止しても、データを残す。どのストレージを使うか。', [('io2 Block Express のボリューム', '最大 256,000 IOPS と、99.999% の耐久性を提供します。'), ('gp3 のボリューム 2 つの RAID 0', '合計の IOPS は足りますが、耐久性が 99.999% になりません。'), ('io1 のボリューム', '1 つのボリュームで 64,000 IOPS までです。耐久性の条件も満たしません。'), ('NVMe のインスタンスストア', 'IOPS は高いですが、インスタンスを停止するとデータが消えます。')], '10 万 IOPS と耐久性 99.999% の両方が条件なら、io2 Block Express です。')]),

dict(skill='1.5.6',
 t='|Amazon ElastiCache|で、商品の読み取りをキャッシュする',
 wrong='毎回 Aurora から商品を読む',
 right='ElastiCache を先に読む',
 need='商品の情報を数ミリ秒で返し、価格の変更は、数秒以内に反映したい',
 cmp='''
 u=users:お客様 | p=ecs:商品サービス | a=aurora:商品の表
 . | . | c+=elasticache:商品のキャッシュ
 - u>p; p>a bad 毎秒 5 万件
 + u>p; p>a 5% だけ; p>c 先に読む''',
 prob='年末セールで毎秒 5 万件の読み取りが Aurora に集まり、リーダーを 12 台に増やしても、商品の応答に 400 ミリ秒かかる',
 key='「同じデータを繰り返し読む」「SQL の結果を速く返す」→ ElastiCache。「DynamoDB をマイクロ秒で読む」→ DAX',
 kw=('価格を変更した後も、キャッシュの期限まで古い価格が表示される', '変更のときにキャッシュも更新する', '書き込みスルーか、イベントでの更新を使う'),
 d='''場 データの保存先は、用途ごとに分かれました。年末セールでは、毎秒 5 万件の商品の読み取りが、Aurora に集まります。
場 リーダーを 12 台まで増やしましたが、応答は 400 ミリ秒のままでした。読み取りの 95% は、セールの同じ 500 商品です。
し 商品サービスは先にキャッシュを読み、なければ Aurora から読んで、キャッシュに保存します。これを遅延読み込みと呼びます。
ほ Aurora のリーダーの追加は、さまざまな条件の検索を分散するときに向きます。同じ値の読み取りは、キャッシュの方が低コストです。
試 「世界の利用者に、画像と HTML を速く返す」→ ElastiCache でなく、CloudFront です。''',
 fig=dict(title='|ElastiCache| を先に読み、価格の変更を Lambda で反映する', g='''
 u=users:お客様 | b=alb:Application Load Balancer／振り分け | p=ecs:Amazon ECS／商品サービス | c=elasticache:Amazon ElastiCache／商品のキャッシュ
 . | . | a=aurora:Amazon Aurora／商品の表 | .
 . | m=ecs:Amazon ECS／価格の管理 | e=eventbridge:Amazon EventBridge／価格の変更 | l=lambda:AWS Lambda／キャッシュの更新
 [region] * -u
 u>b 1; b>p; p>c 2; p>a 3; m>a 4; m>e; e>l 5; l>c''', steps=['お客様のリクエストを、ALB が ECS の商品サービスに転送します。', '商品サービスは、先に ElastiCache を読みます。95% のリクエストは、ここで返します。', 'キャッシュにない商品だけを Aurora から読み、TTL を付けて ElastiCache に保存します。', '価格の管理サービスが Aurora の価格を更新し、変更のイベントを EventBridge に送信します。', 'EventBridge のルールが Lambda 関数を呼び出し、関数が ElastiCache の価格を更新します。'], d='''し ElastiCache Serverless は、データの量とリクエストに合わせて自動で拡張します。ノードの種類と台数は選びません。
し Lambda 関数は、ElastiCache と同じ VPC に接続します。セキュリティグループで、関数からの接続を許可します。
ほ Memcached は、単純なキーと値のキャッシュに向きます。レプリカ・ランキング・Pub/Sub が必要なら、Valkey か Redis OSS を選びます。
試 「ノードの障害でも、キャッシュを使い続ける」→ レプリカを別の AZ に置き、マルチ AZ の自動フェイルオーバーを有効にします。
注 イベントの処理に失敗すると、古い価格が残ります。TTL を付けておくと、期限の後に Aurora から読み直します。'''),
 code=dict(title='|ElastiCache の TTL| を分散させ、Aurora への集中を防ぐ', sec='Python ・ Amazon ElastiCache', cap='商品をキャッシュから読み、なければ Aurora から読んで保存する関数', lang='python', src='''def get_product(sku):
    key = f"product:{sku}"
    if (hit := cache.get(key)):
        return json.loads(hit)

    # 同じ商品を Aurora から読む処理を、1 つに制限する
    if not cache.set(f"lock:{key}", 1, nx=True, ex=3):
        time.sleep(0.05)
        return get_product(sku)

    row = db.fetch_product(sku)
    ttl = 300 + random.randint(0, 60)
    cache.set(key, json.dumps(row), ex=ttl)
    return row''', marks=[(3, 'cache.get', 'キャッシュにあれば、Aurora を読まずに返します。'), (7, 'nx=True', 'ロックのキーがないときだけ設定します。1 つの処理だけが Aurora を読みます。'), (12, 'randint', 'TTL を 300〜360 秒に分散し、500 商品の期限が同時に切れることを防ぎます。')], d='''し `ex=3` は、ロックの期限です。Aurora を読む処理が途中で失敗しても、3 秒後には別の処理が読み取れます。
ほ 書き込みスルーは、データを更新するときに、キャッシュにも書き込む方式です。読まれないデータも保存するので、メモリを多く使います。
試 「存在しない商品番号のリクエストが、毎回データベースに届く」→ 「該当なし」という結果も、短い TTL で保存します。
注 会員ごとに価格が違うときは、キーに会員の区分を含めます。含めないと、ほかの会員の価格が表示されます。'''),
 table=dict(title='キャッシュのサービスを、|速くする対象|で選ぶ', cols=['サービス', '速くする対象', '注意'], rows=[('Amazon CloudFront', '画像・HTML・API の応答', 'キャッシュキーに含める値を選ぶ'), ('Amazon ElastiCache', 'SQL や計算の結果、セッション', 'アプリに読み書きのコードが必要'), ('DynamoDB Accelerator（DAX）', 'DynamoDB の読み取り', '結果整合性の読み込みだけが対象'), ('API Gateway のキャッシュ', 'REST API の応答', 'ステージごとに容量を選ぶ')], hi=1, d='''し DAX は、VPC の中に作るクラスターです。DynamoDB と互換の API なので、アプリのクライアントを DAX 用に替えるだけで使えます。
ほ 2026 年 11 月に、ElastiCache Serverless for Valkey にも DynamoDB との統合が加わりました。
試 「DAX を追加したのに、強い整合性の読み込みが速くならない」→ 強い整合性の読み込みは、DAX に保存されず、DynamoDB に届きます。
注 API Gateway のキャッシュは、容量に応じて、使わない時間も料金がかかります。'''),
 quiz=[('DynamoDB を使うアプリで、同じ項目の読み取りが集中している。応答を、ミリ秒からマイクロ秒に短縮したい。結果整合性の読み込みでよく、アプリのコードの変更は最小にする。どうするか。', [('DynamoDB Accelerator（DAX）のクラスターを追加する', 'DynamoDB と互換の API なので、クライアントを替えるだけでマイクロ秒の応答になります。'), ('ElastiCache のクラスターを追加し、遅延読み込みをアプリに実装する', '応答は速くなりますが、キャッシュを読み書きするコードの追加が必要です。'), ('DynamoDB の表をオンデマンドモードに変更する', 'スロットリングは減りますが、応答はミリ秒単位のままです。'), ('グローバルセカンダリインデックスを追加し、読み取りを分散する', '別のキーで検索する機能です。応答はミリ秒単位のままです。')], 'DynamoDB の読み取りをマイクロ秒にし、コードの変更が最小なら、DAX です。'), ('セールの商品 500 点を、毎日 0 時に、同じ TTL で ElastiCache に登録している。期限が切れるたびに、Aurora の CPU が 1 分間 100% になる。最も適切な対策はどれか。', [('TTL に、商品ごとの乱数を加える', '期限が分散し、Aurora への読み取りが同時に集中しなくなります。'), ('TTL を、今の 10 分の 1 に短くする', '期限が切れる回数が増え、Aurora への集中も増えます。'), ('ElastiCache のノードを、メモリの大きい種類に変更する', '保存できる量は増えますが、期限は同時に切れます。'), ('Aurora のリーダーを追加し、読み取りを分散する', 'CPU の負荷は下がりますが、期限のたびに読み取りが集中する原因は残ります。')], 'キャッシュの期限が同時に切れると、データベースに読み取りが集中します。TTL を分散させます。')]),

dict(skill='1.5.7',
 t='|AWS Lake Formation|で、必要な行と列だけを共有する',
 wrong='売上を部門ごとにコピーする',
 right='行と列を選んで許可する',
 need='加工会社には自社の商品の売上だけを見せ、広告会社とは会員の情報を渡さずに集計したい',
 cmp='''
 t=s3:Amazon S3 Tables／売上の表 | c-=s3:14 か所のコピー | a=athena:加工会社の検索
 . | l+=lakeformation:行と列の許可 | .
 [acct データアカウント] t c l [acct 加工会社アカウント] a
 - t>c 毎週; a>c bad 全店分
 + a>t 自社の商品だけ; l>t dash 許可の範囲''',
 prob='売上のデータを 14 の部門と会社に毎週コピーしていて、自社の商品だけを渡すはずの加工会社に、全店分の売上が渡っていた',
 key='「別のアカウントに、行と列を選んで共有」→ Lake Formation。「他社と、元のデータを見せずに集計」→ Clean Rooms',
 kw=('表や利用者が増えても、許可を 1 つずつ追加したくない', 'Lake Formation の LF タグ（LF-TBAC）', '部門や機密度のタグで、許可の対象を決める'),
 d='''場 商品の読み取りは、速くなりました。最後の課題は、売上のデータのコピーです。14 の部門と会社に、毎週コピーを渡しています。
場 加工会社には、自社の商品の売上だけを渡すはずでした。しかし、監査で調べると、全店分の売上が渡っていました。
し 売上の表は、データアカウントの 1 つだけにします。加工会社のアカウントには、行のフィルターと列を指定した SELECT だけを許可します。
ほ S3 のバケットポリシーで許可できるのは、オブジェクトの単位です。ファイルの中の行や列は選べません。
試 「許可を取り消した後も、相手の手元にデータが残る」→ コピーを渡す構成が原因です。元の表への許可で共有します。''',
 fig=dict(title='|Lake Formation と Clean Rooms| で、必要な範囲を共有する', g='''
 l=lakeformation:AWS Lake Formation／行と列の許可 | r=ram:AWS RAM／共有 | c=gluecatalog:AWS Glue Data Catalog／リソースリンク | a=athena:Amazon Athena／自社の商品だけ
 t=s3:Amazon S3 Tables／売上の表 | . | . | .
 g=glue:AWS Glue／必要な列だけ | p=s3:Amazon S3／共同分析用の表 | k=ci-check:AWS Clean Rooms／100 人以上の集計 | d=s3:Amazon S3／広告の閲覧記録
 [acct データアカウント] l r t g p [acct 加工会社アカウント] c a [acct 広告会社のアカウント] d
 l>t 1 dash; l>r 2; r>c; a>c 3; t>g 4; g>p; p>k 5; d>k''', steps=['データアカウントの Lake Formation が、S3 Tables の売上の表への許可を一元管理します。', '加工会社の商品の行と 3 つの列だけを許可します。許可は、AWS RAM で加工会社アカウントに共有されます。', '加工会社の管理者がリソースリンクを作成します。分析者は、自社の Athena で許可された行と列だけを検索します。', 'Glue のジョブが、広告会社との集計に使う列だけの表を、別のバケットに作成します。', '両社の表を Clean Rooms のコラボレーションに関連付け、100 人以上の集計の結果だけを返します。'], d='''し 同じ組織のアカウントには、AWS RAM の招待の承諾なしで共有できます。組織の外のアカウントでは、承諾が必要です。
し Athena は、Lake Formation から一時認証情報を受け取って読み取ります。分析者に、S3 のデータへの権限は要りません。
ほ Redshift のデータ共有は、Redshift のクラスターやワークグループの間で、最新の表をコピーせずに検索する機能です。
試 「共有先で、だれがどの表を検索したかを監査する」→ CloudTrail で、Lake Formation のアクセスの記録を確認します。
注 Clean Rooms は、Lake Formation に登録した S3 のバケットに対応していません。集計用の表は、登録していないバケットに作成します。'''),
 code=dict(title='|行と列のフィルター|を作成し、別のアカウントに許可する', sec='AWS CLI ・ AWS Lake Formation', cap='加工会社の商品の行と、3 つの列だけを許可するコマンド', lang='bash', src='''aws lakeformation create-data-cells-filter --table-data '{
  "TableCatalogId": "111122223333:s3tablescatalog/minato-sales",
  "DatabaseName": "sales", "TableName": "orders",
  "Name": "kakou_only",
  "RowFilter": { "FilterExpression": "supplier = '"'kakou'"'" },
  "ColumnNames": ["order_date", "sku", "qty"] }'

aws lakeformation grant-permissions \\
  --principal DataLakePrincipalIdentifier=444455556666 \\
  --resource '{ "DataCellsFilter": {
     "TableCatalogId": "111122223333:s3tablescatalog/minato-sales",
     "DatabaseName": "sales", "TableName": "orders",
     "Name": "kakou_only" } }' \\
  --permissions SELECT''', marks=[(5, 'RowFilter', '仕入先が加工会社の行だけを許可します。'), (6, 'ColumnNames', '日付・商品・数量の 3 列だけです。会員の情報は含めません。'), (9, '444455556666', '加工会社アカウントです。管理者が、自社の分析者に許可を渡します。')], d='''し S3 Tables の表のカタログ ID は、「アカウント ID:s3tablescatalog/テーブルバケット名」です。通常の表では、アカウント ID だけを書きます。
し 行のフィルターの式は、PartiQL で書きます。`ColumnWildcard` を使うと、除外する列だけを指定できます。
ほ LF タグの許可は、表と列に付けたタグの値で対象を決めます。新しい表も、タグを付けると許可の対象になります。
試 「フィルターを設定したのに、全部の行が見える」→ `IAMAllowedPrincipals` への許可が残っていないかを確かめます。'''),
 table=dict(title='データの共有方法を、|相手と共有する範囲|で選ぶ', cols=['共有の方法', '相手', '共有する範囲'], rows=[('AWS Lake Formation', '自社の組織、信頼する別アカウント', '表・列・行・LF タグの単位'), ('Amazon Redshift のデータ共有', '別の Redshift', '最新の表。コピーは作らない'), ('AWS Clean Rooms', '元のデータを見せられない他社', '許可した分析の結果だけ'), ('AWS Data Exchange', 'データの購読者', '商品として配布するデータ'), ('S3 アクセスポイント', 'アプリやチーム', 'バケットの中のプレフィックス')], hi=0, d='''し Clean Rooms の分析ルールは、集計・リスト・カスタムの 3 種類です。カスタムでは、承認した SQL だけを実行できます。
し 集計のルールでは、結果に含める最小の人数を設定します。人数が足りない行は、結果から除かれます。
ほ S3 アクセスポイントは、バケットへのアクセスを用途ごとに分ける機能です。行と列の許可はできません。
試 「別のアカウントの Redshift で、最新の売上をコピーせずに使う」→ Redshift のデータ共有です。
注 AWS Data Exchange は、2028 年 2 月 28 日に提供が終了します。新しい設計では使いません。'''),
 quiz=[('小売業の会社と広告代理店が、共通の顧客の購入の傾向を分析する。どちらも、相手に元の顧客データを見せてはならない。少人数の集計から、個人が推定されることも防ぐ。どうするか。', [('AWS Clean Rooms のコラボレーションを作成し、集計の分析ルールで最小の人数を設定する', '元の行を相手に見せずに、人数の条件を満たす集計の結果だけを返します。'), ('Lake Formation で行と列のフィルターを作成し、互いの表に SELECT を許可する', '許可した範囲の行は、相手が読めます。元の顧客データを見せない条件に合いません。'), ('Amazon Redshift のデータ共有で、互いの顧客の表を参照する', 'コピーは要りませんが、相手が顧客の行を検索できます。'), ('メールアドレスをハッシュ化し、S3 のクロスアカウントアクセスで交換する', '行ごとのデータが相手に渡ります。自社の顧客と照合すると、個人が分かります。')], '元のデータを見せない他社との集計は、AWS Clean Rooms です。'), ('Lake Formation で、別のアカウントに表を共有した。共有先のデータレイク管理者には、表が表示される。しかし、共有先の分析者が Athena で検索すると、権限のエラーになる。どうするか。', [('共有先の管理者が、分析者の IAM ロールに、共有された表の SELECT を許可する', 'アカウントへの許可は、共有先の管理者が、利用者に渡すと使えるようになります。'), ('共有元の S3 のバケットポリシーで、分析者の IAM ロールに GetObject を許可する', 'データへのアクセスは、Lake Formation が渡します。直接許可すると、行と列のフィルターが効きません。'), ('共有元のアカウントで、AWS RAM の共有を作成し直す', '共有先の管理者に表が見えているので、共有は届いています。'), ('共有先のアカウントで、AWS Glue のクローラーを実行し、表を登録し直す', '共有された表の定義は、すでに見えています。クローラーでは、権限のエラーは直りません。')], 'クロスアカウントの共有では、共有先の管理者が、利用者に許可を渡します。')])]
SERVICES = [('s3', 'Amazon S3 Tables', '売上を Iceberg の表で保存し、小さいファイルの統合などの保守を自動で行う'),
 ('msk', 'Amazon MSK', '注文のイベントを、Apache Kafka の API で受信して保存する'),
 ('flink', 'Amazon Managed Service for Apache Flink', '1 分間の注文の件数を数え、不正の疑いを検出する'),
 ('aurora', 'Amazon Aurora', '注文と商品を保存し、Global Database で大阪に複製する'),
 ('dynamodb', 'Amazon DynamoDB', 'カートと閲覧の履歴を保存し、カートを東京と大阪で書き込む'),
 ('fsxl', 'Amazon FSx for Lustre', 'S3 の棚の画像を、GPU 100 台に高速で渡す'),
 ('elasticache', 'Amazon ElastiCache', '繰り返し読む商品の情報を、メモリから返す'),
 ('lakeformation', 'AWS Lake Formation', '売上の表の行と列を選んで、別のアカウントに許可する')]
SOURCES = ['https://aws.amazon.com/s3/faqs/|Amazon S3 のよくある質問（S3 Tables・S3 Files）',
 'https://aws.amazon.com/blogs/big-data/stream-data-from-amazon-msk-to-apache-iceberg-tables-in-amazon-s3-and-amazon-s3-tables-using-amazon-data-firehose/|MSK から Firehose で、S3 Tables に保存する構成',
 'https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html|Aurora Global Database',
 'https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html|DynamoDB グローバルテーブルのしくみ',
 'https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html|EBS のボリュームの種類',
 'https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html|FSx for Lustre：S3 のバケットとの関連付け',
 'https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html|ElastiCache：キャッシュの方式',
 'https://docs.aws.amazon.com/lake-formation/latest/dg/s3-tables-cross-account-sharing.html|Lake Formation：S3 Tables の表のクロスアカウント共有',
 'https://docs.aws.amazon.com/clean-rooms/latest/userguide/prepare-data-S3.html|Clean Rooms：S3 のデータの準備（Lake Formation の制限）']
