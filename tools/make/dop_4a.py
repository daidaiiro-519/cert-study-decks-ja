# -*- coding: utf-8 -*-
"""DOP-C02 分野4 その1（タスク 4.1：ログとメトリクスの収集・集約・保管）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-4a', task='4.1', title='ログとメトリクスの収集', part_title='分野4 その1', task_ja='ログとメトリクスの収集・集約・保管を設定する',
 hero=('止まった理由を、', '記録から読める'), hero_sub='Amazon CloudWatch・Amazon CloudWatch Logs・CloudWatch エージェント・Amazon Data Firehose・Amazon S3・AWS KMS・Amazon OpenSearch Service',
 intro='壊れても、自動で戻るようになりました。ところが、戻った後に「なぜ壊れたのか」を調べると、記録がありません。みなと商店グループのログは、サーバーの中や、65 のアカウントに散らばっています。このデッキでは、メトリクスの設計、エージェント、ログからの数値化、リアルタイムの処理、外への配信、保管の期間と検索、暗号化を扱います。',
 how_title='記録は、|集める・使う・しまう|の順に決める',
 how=[('1. 集める', 'blue', 'ec2:発生元|エージェント -> logs:CloudWatch|集約', ['数値とログの、両方を集めます。', 'サーバーの中の値は、エージェントで送ります。', '細かさは、使い道から決めます。']),
      ('2. 使う', 'purple', 'logs:ログ|流れ -> cloudwatch:数値|すぐ見る', ['ログの中の失敗を、数値にします。', '必要な分だけを、すぐ別の場所へ送ります。', '調べるときは、検索の文で絞ります。']),
      ('3. しまう', 'green', 's3:保管|期間 -> kms:守る|暗号化', ['保持の期間を、必ず決めます。', '長くしまう分は、安い場所へ移します。', '見る人と、消せる人を分けます。'])],
 how_note='「リアルタイム」はサブスクリプションフィルター、「数値にして警報」はメトリクスフィルター、「長く安く」は S3、「その場で調べる」は Logs Insights です。S3 へのエクスポートは、まとめて行う方法で、リアルタイムには向きません。',
 goal='1 つの注文を、2 分で追える', back='7 の間違いを直した構成',
 zones=[('発生元', 'blue', 1, ['②ec2:サーバー|エージェント', '①ecs:アプリ|数値の設計', '③lambda:関数|埋め込みの数値']),
        ('CloudWatch', 'purple', 1, ['①cloudwatch:メトリクス|1 分・1 秒', '⑦logs:ログ|暗号化・権限', '⑥ci-search:検索|2 分で見つける']),
        ('使う・しまう', 'green', 1, ['⑤firehose:配信|外の画面へ', '④kinesis:流れ|不正を見つける', '⑥s3:長い保管|7 年'])],
 links=['a>d', 'b>e', 'c>f', 'd>g', 'e>h'],
 goal_note='みなと商店グループの記録の完成図です。左から、発生元、CloudWatch、使う・しまう場所です。番号は、このあとのケースの番号と同じです。',
 closing=('調べる問いから、', '集める物を決める'),
 rules=[('保持の期間を、最初に決める', '標準は「無期限」で、費用が増え続ける'), ('ログは、機械が読める形で書く', 'JSON にして、注文の番号を必ず入れる'), ('数値の分け方は、絞って決める', '利用者の番号で分けると、費用が急に増える')],
 next='次は「分野4 その2・監視と分析」（タスク 4.2）',
 terms={'名前空間': 'メトリクスの入れ物の名前。AWS/EC2 など', 'ディメンション': 'メトリクスを分ける、名前と値の組', '解像度': 'メトリクスの細かさ。標準は 60 秒、高解像度は 1 秒', '埋め込みメトリクス形式': 'EMF。ログの中に数値を書くと、メトリクスにもなる形', 'メトリクスフィルター': 'ログの中の文字や値から、メトリクスを作る設定', 'サブスクリプションフィルター': 'ログを、届いたときに別の場所へ送る設定', 'メトリクスストリーム': 'メトリクスを、続けて外へ送る機能', 'ロググループ': '同じ設定で扱う、ログの入れ物', 'ログクラス': 'ロググループの種類。標準と、安い Essentials（以前の低頻度アクセス）がある', 'Logs Insights': 'CloudWatch Logs のログを、文で検索・集計する機能'})
CASES = [
dict(skill='4.1.K1 4.1.K2', wrong='標準のメトリクスだけを見る', right='利用者の体験から決めて集める',
 need='利用者に影響が出たことに、苦情より先に気付きたい',
 L=[('ec2', 'CPU の平均', '5 分ごと'), ('ci-check', '画面は緑', ''), ('users', '注文の失敗', '電話で知る')], Lc=['平均に隠れる', '32 分後に気付く'],
 R=[('ecs', '① 注文の成功', '業務の数値'), ('cloudwatch', '分けて見る', '店・支払い'), ('ci-check', '99 番目の値', '1 分')], Rc=['2 分で気付く', '分け方は 3 つまで'],
 prob='見ていたのは EC2 の CPU の 5 分の平均だけで、カード払いの失敗が 32 分続いても、画面は緑のままだった',
 key='「1 分より細かく・独自の数値」→ カスタムメトリクス（高解像度は 1 秒）。遅れは平均でなく p99 で見る',
 kw=('EC2 の標準のメトリクスは 5 分ごと。1 分で見たい', '詳細モニタリングを有効にする', 'メモリとディスクの使用率は、標準では出ない'),
 story='自動の復旧が整い、停止の時間は短くなりました。それでも、苦情の電話が先に来る日があります。カード払いだけが失敗していた 32 分間、監視の画面は緑でした。見ていたのは、サーバーの CPU の平均だけだったのです。',
 fig=dict(title='|4 つの層|から、数値を集める',
  groups=[('n', '発生元', 0, 0, 1, 2), ('n', 'CloudWatch', 2, 0, 3, 2)],
  nodes=dict(u=('synthetics', '外からの試験', '1 分ごと', 0, 0), b=('ecs', '業務', '注文の成功', 0, 1), a=('alb', '入口', '5xx・遅れ', 1, 0), s=('ec2', '土台', 'CPU・メモリ', 0, 2), d=('aurora', 'データ', '接続・遅れ', 1, 2), o=('otel', 'OpenTelemetry', '同じ形で送る', 1, 1), m=('cloudwatch', 'メトリクス', '名前空間で分ける', 2, 1), n=('ci-list', '分け方', '店・支払い・版', 2, 0), p=('ci-search', '統計', 'p99・合計', 3, 1), r=('ci-loop', '細かさ', '業務 10 秒・他 60 秒', 2, 2), w=('users', '画面と警報', '', 4, 1)),
  edges=[('u', 'a', None, ''), ('b', 'o', 1, ''), ('s', 'd', None, ''), ('o', 'm', 2, ''), ('a', 'n', None, ''), ('n', 'm', 3, ''), ('r', 'm', None, ''), ('m', 'p', 4, ''), ('p', 'w', 5, '')],
  steps=['まず、業務の数値を決めます。注文の成功の数です。', 'アプリからは、OpenTelemetry か SDK で送ります。', '分け方（ディメンション）は、原因を絞るのに使うものだけにします。', '遅れは、99 番目の値で見ます。平均では、遅い 1% が隠れます。', '画面と警報は、同じ数値を使います。']),
 code=dict(title='|業務の数値|を、1 回で送る', sec='Python ・ boto3 と CloudWatch', cap='注文の成功・失敗と、遅れの分布を送るもの', lang='python',
  src='''import boto3

cw = boto3.client("cloudwatch")

def send(ok, ng, latencies_ms, pay):
    dims = [{"Name": "Pay", "Value": pay},
            {"Name": "Env", "Value": "prod"}]
    cw.put_metric_data(
        Namespace="Minato/Order",
        MetricData=[
            {"MetricName": "Placed", "Dimensions": dims,
             "Value": ok, "Unit": "Count", "StorageResolution": 1},
            {"MetricName": "Failed", "Dimensions": dims,
             "Value": ng, "Unit": "Count", "StorageResolution": 1},
            {"MetricName": "Latency", "Dimensions": dims,
             "Values": latencies_ms, "Unit": "Milliseconds"},
        ])

send(ok=412, ng=3, latencies_ms=[180, 210, 950], pay="card")''', marks=[(6, 'Pay', '支払いの種類で分けます。利用者の番号では、分けません。'), (12, 'Resolution', '1 で高解像度です。書かなければ 60 秒です。'), (16, 'Values', '1 件ずつの値を送ると、p99 を計算できます。平均だけを送ると、できません。')]),
 table=dict(title='メトリクスの要素を、|例|で覚える', cols=['要素', '意味', '例'], rows=[('名前空間', '入れ物', 'AWS/ApplicationELB・Minato/Order'), ('ディメンション', '分け方（最大 30）', 'InstanceId・Pay'), ('解像度', '細かさ', '60 秒・1 秒'), ('統計', 'まとめ方', 'Sum・Average・p99'), ('保持', '細かさごとの期間', '1 分は 15 日・1 時間は 15 か月')], hi=1),
 quiz=[('EC2 の負荷が、30 秒だけ急に上がる。標準の設定では、グラフに出ない。アプリの処理の数も、10 秒ごとに見たい。どうするか。',
  [('アプリの処理の数を、高解像度のカスタムメトリクスとして送る', '1 秒までの細かさで保存し、10 秒ごとに見られます。'), ('詳細モニタリングだけを有効にする', '1 分ごとになりますが、30 秒の変化と独自の数値は見えません。'), ('グラフの期間を、1 秒にする', '元の記録が 5 分ごとなら、細かくなりません。'), ('CloudTrail で、API の記録を見る', '負荷の数値は、記録されません。')]),
  ('カスタムメトリクスのディメンションに、利用者の番号を加えた。翌月、CloudWatch の費用が 40 倍になった。なぜか。',
  [('ディメンションの値の組ごとに、別のメトリクスとして数えられる', '種類の多い値はログに書き、Logs Insights などで調べます。'), ('高解像度は、利用者の数だけ料金がかかる', '細かさと、利用者の数は関係しません。'), ('ディメンションは、1 つしか使えない', '最大 30 まで使えます。'), ('名前空間を、独自に作ったためである', '名前空間の数では、増えません。')])]),

dict(skill='4.1.4 4.1.K5', wrong='見えない値を推測する', right='エージェントで中の値を送る',
 need='EC2 と店舗のサーバーの、メモリ・ディスク・ログを、鍵を置かずに集めたい',
 L=[('ec2', 'メモリ不明', ''), ('ci-key', '鍵をファイルに', ''), ('ci-warn', 'ディスク満杯', '')], Lc=['標準の画面に出ない', '設定は手で 84 回'],
 R=[('ssm', '② 設定を 1 つに', 'パラメータ'), ('ec2', 'エージェント', '全台'), ('iam', 'ロール', '鍵なし')], Rc=['残り 10% で通知', '店舗も同じ画面'],
 prob='EC2 の画面では正常に見えたのに、実際はディスクが満杯で、店舗連携のサーバー 12 台が書き込めなくなっていた',
 key='「EC2 のメモリ・ディスクの使用率」→ CloudWatch エージェント ＋ CloudWatchAgentServerPolicy のロール',
 kw=('エージェントを多数の台に、同じ設定で入れる', 'SSM の Run Command か State Manager ＋ パラメータストア', 'オンプレミスは、ハイブリッドアクティベーション'),
 story='業務の数値が見えるようになり、次の朝、店舗連携の失敗にすぐ気付きました。でも、原因が分かりません。EC2 の画面では、CPU もネットワークも正常です。サーバーに入ってみると、ディスクが満杯でした。標準の画面には、出ない値です。',
 fig=dict(title='|設定は 1 か所|、権限はロールで渡す',
  groups=[('acct2', '本番', 1, 0, 2, 2), ('n', 'CloudWatch', 3, 0, 4, 2)],
  nodes=dict(p=('ssm', 'パラメータ', 'エージェントの設定', 0, 0), s=('ssm', 'State Manager', '入れる・起動する', 0, 1), e=('ec2', 'EC2 84 台', 'エージェント', 1, 1), r=('iam', 'ロール', '送る権限だけ', 1, 0), o=('onprem', '店舗のサーバー', '登録した ID', 1, 2), v=('endpoint', 'VPC エンドポイント', '外に出ない', 2, 1), m=('cloudwatch', 'メモリ・ディスク', 'CWAgent', 3, 0), l=('logs', 'アプリのログ', '', 3, 1), a=('sns', '残り 10%', '', 4, 0), k=('ci-list', 'プロセスの数', 'procstat', 3, 2), i=('ci-search', '台ごとに検索', '', 4, 1), h=('iam', '短い権限', '', 0, 2)),
  edges=[('p', 's', None, ''), ('s', 'e', 1, ''), ('r', 'e', 2, ''), ('h', 'o', None, ''), ('e', 'v', 3, ''), ('v', 'm', 4, ''), ('v', 'l', None, ''), ('v', 'k', None, ''), ('m', 'a', 5, ''), ('l', 'i', None, '')],
  steps=['設定をパラメータに置き、全台に同じ物を入れます。', '送る権限は、インスタンスのロールで渡します。鍵は置きません。', 'プライベートサブネットからは、VPC エンドポイントを通します。', 'メモリ・ディスク・プロセスの数が、メトリクスになります。', '残りが 10% になったら、知らせます。']),
 code=dict(title='|集める値とログ|を決める', sec='CloudWatch エージェントの設定（JSON）', cap='メモリ・ディスク・プロセスと、アプリのログを送るもの', lang='json',
  src='''{
  "agent": { "metrics_collection_interval": 60 },
  "metrics": {
    "namespace": "CWAgent",
    "append_dimensions": { "InstanceId": "${aws:InstanceId}" },
    "aggregation_dimensions": [ ["InstanceId"] ],
    "metrics_collected": {
      "mem": { "measurement": ["mem_used_percent"] },
      "disk": { "measurement": ["used_percent"],
                "resources": ["/", "/data"] },
      "procstat": [ { "exe": "store-link",
                      "measurement": ["pid_count"] } ]
    } },
  "logs": { "logs_collected": { "files": { "collect_list": [
    { "file_path": "/var/log/store-link/app.json",
      "log_group_name": "/minato/prod/store-link",
      "log_stream_name": "{instance_id}",
      "retention_in_days": 30 } ] } } }
}''', marks=[(8, 'mem_used', 'EC2 の標準のメトリクスには、ありません。'), (11, 'procstat', 'プロセスが生きているかを、数で見ます。'), (18, '30', '保持の期間も、ここで決められます。')]),
 table=dict(title='収集の部品を、|役割|で分ける', cols=['部品', '役割', '要る権限'], rows=[('CloudWatch エージェント', 'メトリクス・ログ・トレースを送る', 'CloudWatchAgentServerPolicy'), ('SSM Agent', '管理の指示を受ける', 'AmazonSSMManagedInstanceCore'), ('ADOT コレクター', 'OpenTelemetry の形で集める', '送り先ごとの書き込み'), ('Fluent Bit（FireLens）', 'コンテナのログを振り分ける', 'タスクロール'), ('awslogs ドライバー', 'ECS のログをそのまま送る', 'タスク実行ロール')], hi=0),
 quiz=[('200 台の EC2 のメモリの使用率を、CloudWatch で見たい。設定は 1 か所で管理し、認証情報はサーバーに置かない。どうするか。',
  [('設定をパラメータストアに置き、Systems Manager で CloudWatch エージェントを入れ、ロールに CloudWatchAgentServerPolicy を付ける', '設定の配布も権限も、鍵なしで管理できます。'), ('詳細モニタリングを有効にする', '間隔が 1 分になるだけで、メモリは出ません。'), ('各サーバーに IAM ユーザーのキーを置き、cron で送る', '認証情報を置くことになります。'), ('VPC フローログを有効にする', '通信の記録で、メモリは分かりません。')]),
  ('CloudWatch エージェントを入れた。メトリクスは届くが、ログだけが届かない。エージェントのログには、logs:PutLogEvents の AccessDeniedException がある。どうするか。',
  [('インスタンスのロールに、logs:CreateLogStream と PutLogEvents などを許可する', 'メトリクスとログは、別の権限です。'), ('セキュリティグループで、受信の 443 番を開ける', '送信の通信で、メトリクスは届いています。'), ('詳細モニタリングを有効にする', 'ログの権限には、関係しません。'), ('SSM Agent を入れ直す', 'ログを送るのは、CloudWatch エージェントです。')])]),

dict(skill='4.1.2', wrong='失敗をログの中に残すだけ', right='ログから数値を作る',
 need='アプリを変えずに、ログの中の失敗を数え、増えたらすぐ知りたい',
 L=[('logs', 'ERROR の行', ''), ('users', '翌朝に検索', ''), ('ci-warn', '9 時間後', '')], Lc=['気付くのは人', '増え方が見えない'],
 R=[('logs', '同じログ', ''), ('ci-search', '③ フィルター', '型に合う行'), ('cloudwatch', '数値と警報', '')], Rc=['アプリの変更なし', '2 分で通知'],
 prob='支払い会社の時間切れが、ログには夜の間に 4,100 行も出ていたが、だれも見ず、9 時間後に気付いた',
 key='「ログの中の文字を数えて警報」→ メトリクスフィルター ＋ アラーム（Lambda での集計は不要）',
 kw=('ログに出る特定の失敗の数で、アラームを出したい', 'CloudWatch Logs のメトリクスフィルター', '作る前のログは数えない。アプリから出すなら EMF'),
 story='サーバーの中の値も、届くようになりました。集まったログを見た担当者が、青ざめます。昨夜、支払い会社の時間切れが、4,100 行も記録されていました。記録はあったのに、だれも見ていなかったのです。',
 fig=dict(title='|型に合う行|を、数える',
  groups=[('n', 'CloudWatch Logs', 1, 0, 2, 2), ('n', 'CloudWatch', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '注文', 'JSON のログ', 0, 1), f=('lambda', '新しい関数', 'EMF で書く', 0, 2), l=('logs', 'ロググループ', '', 1, 1), p=('ci-search', 'フィルター', '時間切れの行', 2, 1), v=('ci-search', '値を取り出す', '遅れのミリ秒', 2, 0), e=('ci-code', 'EMF', '自動で数値に', 2, 2), m=('cloudwatch', '失敗の数', '支払い会社ごと', 3, 1), t=('cloudwatch', '遅れの p99', '', 3, 0), b=('cloudwatch', '処理の数', '', 3, 2), al=('sns', '5 分で 20 件', '', 4, 1), g=('ci-search', '元の行へ', '', 4, 2)),
  edges=[('a', 'l', 1, ''), ('f', 'l', None, ''), ('l', 'p', 2, ''), ('l', 'v', None, ''), ('l', 'e', None, ''), ('p', 'm', 3, ''), ('v', 't', None, ''), ('e', 'b', 4, ''), ('m', 'al', 5, ''), ('al', 'g', None, '')],
  steps=['アプリは、1 行を 1 つの JSON で書きます。', '「種類が PAY_TIMEOUT」の行だけを選びます。', '合った行を 1 と数え、支払い会社ごとに分けます。', '新しい関数は、ログに数値を埋め込む形（EMF）で書きます。フィルターは要りません。', '5 分で 20 件を超えたら、知らせます。元の行にも、すぐ移れます。']),
 code=dict(title='|型・数え方・値がないとき|', sec='AWS CloudFormation ・ メトリクスフィルター', cap='支払いの時間切れを、支払い会社ごとに数えて知らせるもの', lang='yaml',
  src='''PayTimeout:
  Type: AWS::Logs::MetricFilter
  Properties:
    LogGroupName: /minato/prod/order
    FilterPattern: '{ $.type = "PAY_TIMEOUT" && $.ms > 3000 }'
    MetricTransformations:
      - MetricNamespace: Minato/Order
        MetricName: PayTimeout
        MetricValue: "1"
        Unit: Count
        Dimensions: [ { Key: Provider, Value: $.provider } ]
PayTimeoutAlarm:
  Type: AWS::CloudWatch::Alarm
  Properties:
    { Namespace: Minato/Order, MetricName: PayTimeout,
      Dimensions: [ { Name: Provider, Value: card-a } ],
      Statistic: Sum, Period: 300, EvaluationPeriods: 1,
      Threshold: 20, TreatMissingData: notBreaching,
      ComparisonOperator: GreaterThanThreshold,
      AlarmActions: [ !Ref OnCall ] }''', marks=[(5, 'FilterPattern', 'JSON の項目で選びます。文字だけなら "ERROR" のように書きます。'), (9, '"1"', '1 行を 1 と数えます。$.ms にすると、値そのものを使えます。'), (18, 'notBreaching', '失敗がないと値も出ません。ないことを、正常として扱います。')]),
 table=dict(title='ログから数値を作る、|3 つの方法|', cols=['方法', 'アプリの変更', '向く場面'], rows=[('メトリクスフィルター', '要らない', '今あるログの失敗を数える'), ('EMF（埋め込みメトリクス）', '要る', '細かい情報も、ログに残したい'), ('PutMetricData', '要る', 'ログなしで、数値だけを送る'), ('ログのアラーム', '要らない', '検索の文の結果で、直接知らせる')], hi=0),
 quiz=[('既存のアプリが、CloudWatch Logs に「OutOfStock」と書く。コードを変えず、5 分間に 50 回を超えたら通知したい。運用の手間を最小にするには、どうするか。',
  [('メトリクスフィルターで回数を数え、アラームから SNS に通知する', '設定だけで、数値と通知を作れます。'), ('サブスクリプションフィルターで Lambda に送り、回数を DynamoDB で数える', 'できますが、作って保守する物が増えます。'), ('毎日、S3 にエクスポートして Athena で数える', '5 分では、気付けません。'), ('アプリに PutMetricData を加える', 'コードの変更が要ります。')]),
  ('失敗の回数のアラームが、夜になると「INSUFFICIENT_DATA」になり、朝の失敗の通知も遅れる。夜は、該当するログがない。どうするか。',
  [('フィルターの defaultValue を 0 にするか、アラームの欠落データの扱いを notBreaching にする', '値がないことを、正常として扱えます（defaultValue は、ディメンションを使わないとき）。'), ('アラームの期間を、24 時間にする', '気付くのが、遅くなります。'), ('ロググループの保持を延ばす', '残す期間の設定で、数値は増えません。'), ('アラームを消し、夜だけ人が見る', '自動の通知が、なくなります。')])]),

dict(skill='4.1.K3 4.1.6', wrong='1 時間ごとに書き出して調べる', right='届いたその場で流す',
 need='不正なログインの流れを数秒で見つけ、全アカウントのログも 1 か所で処理したい',
 L=[('logs', '65 アカウント', ''), ('s3', '1 時間ごとに出力', ''), ('ci-warn', '着いたら終わり', '')], Lc=['1 つずつしか出力できない', '遅れ 70 分'],
 R=[('logs', '④ フィルター', '必要な行だけ'), ('kinesis', '流れ', ''), ('lambda', '判定', '')], Rc=['遅れ 6 秒', '相手が遅れても残る'],
 prob='盗まれたパスワードでのログインが 18 分続いたが、書き出しは 1 時間ごとで、気付いたのは終わった後だった',
 key='「ログをリアルタイムに処理」→ サブスクリプションフィルター ＋ Kinesis・Lambda・Data Firehose',
 kw=('別のアカウントへ、ログをすぐに送りたい', 'サブスクリプションフィルター ＋ 送り先（destination）', '保管だけの集約なら、CloudWatch Logs の一元化'),
 story='失敗の数で気付けるようになった翌週、別の知らせが来ました。盗まれたパスワードで、多くの会員にログインされていたのです。ログインの記録はありました。でも、調べるしくみは 1 時間ごとの書き出しで、攻撃は 18 分で終わっていました。',
 fig=dict(title='|必要な行だけ|を、その場で流す',
  groups=[('acct2', '65 のアカウント', 0, 0, 1, 2), ('acct', 'ログのアカウント', 2, 0, 4, 2)],
  nodes=dict(a=('logs', 'ログインの記録', '', 0, 1), f=('ci-search', 'フィルター', '失敗だけ', 1, 1), d=('iam', '送る権限', '', 1, 0), t=('ci-list', '送り先', '組織に許可', 2, 0), k=('kinesis', 'Data Streams', '24 時間残る', 2, 1), l=('lambda', '判定', '1 分に 50 回', 3, 1), w=('waf', '遮断の一覧', '', 4, 1), h=('firehose', 'Data Firehose', 'まとめて保存', 3, 2), s=('s3', '長い保管', '', 4, 2), o=('opensearch', 'OpenSearch', '画面で調べる', 3, 0), q=('sqs', '失敗の置き場', '', 4, 0)),
  edges=[('a', 'f', 1, ''), ('d', 'f', None, ''), ('f', 'k', 2, ''), ('t', 'k', None, ''), ('k', 'l', 3, ''), ('k', 'o', None, ''), ('l', 'w', 4, ''), ('k', 'h', 5, ''), ('h', 's', None, ''), ('l', 'q', None, '')],
  steps=['ログインの記録が、CloudWatch Logs に届きます。', '失敗の行だけを選び、別のアカウントの送り先へ流します。', '同じ相手からの失敗が、1 分に 50 回あるかを数えます。', '見つけたら、入口で遮断します。', '同じ流れを、保管にも使います。読む側が遅れても、流れに残ります。']),
 code=dict(title='|圧縮された記録|をほどいて読む', sec='Python ・ Kinesis から読む Lambda', cap='サブスクリプションフィルターの記録を、1 件ずつにするもの', lang='python',
  src='''import base64, gzip, json
from collections import Counter

LIMIT = 50

def handler(event, context):
    failed = []
    seen = Counter()
    for rec in event["Records"]:
        try:
            raw = base64.b64decode(rec["kinesis"]["data"])
            body = json.loads(gzip.decompress(raw))
            if body["messageType"] != "DATA_MESSAGE":
                continue            # つながるかの確認の記録
            for ev in body["logEvents"]:
                seen[json.loads(ev["message"])["ip"]] += 1
        except Exception:
            seq = rec["kinesis"]["sequenceNumber"]
            failed.append({"itemIdentifier": seq})
    block([ip for ip, n in seen.items() if n >= LIMIT])
    return {"batchItemFailures": failed}''', marks=[(12, 'gzip', '記録は gzip で圧縮され、1 つに複数のログが入ります。'), (13, 'DATA_MESSAGE', '確認用の CONTROL_MESSAGE は、飛ばします。'), (21, 'batchItem', '失敗した所から、やり直せるようにします。')], note='1 回の呼び出しの中だけで数えています。実際は、窓の集計や DynamoDB で合わせます。'),
 table=dict(title='ログの送り先を、|使い道|で選ぶ', cols=['送り先', '向く使い道', '注意'], rows=[('Lambda', '少しの処理・通知', '同時の数に注意'), ('Kinesis Data Streams', '複数の読み手・自分の処理', 'シャードかオンデマンド'), ('Data Firehose', 'S3・OpenSearch・外の製品へ保存', '数秒〜数分まとめる'), ('OpenSearch Service', '全文の検索・画面', 'クラスターの費用'), ('S3 へのエクスポート', '過去の分を、まとめて出す', 'すぐには使えない（最大 12 時間）')], hi=1),
 quiz=[('CloudWatch Logs のログを、数秒以内に、別のアカウントの 3 つの処理で使いたい。処理の 1 つが止まっても、後で読み直したい。どうするか。',
  [('サブスクリプションフィルターで、別のアカウントの Kinesis Data Streams に送り、3 つの処理で読む', '残っている間は、それぞれの処理が自分の速さで読めます。'), ('S3 へのエクスポートを、1 分ごとに動かす', 'エクスポートは、すぐに使える方法ではなく、同時に 1 つです。'), ('3 つの処理が、FilterLogEvents を 1 秒ごとに呼ぶ', 'API の制限にかかり、費用も増えます。'), ('メトリクスフィルターを、3 つ作る', '数値になるだけで、ログの中身は渡りません。')]),
  ('ロググループの一覧で、あるグループだけ、サブスクリプションフィルターを作れない。費用を下げるため、先月、ログクラスを選んで作り直したグループである。なぜか。',
  [('Essentials（以前の低頻度アクセス）のクラスは、サブスクリプションフィルターとメトリクスフィルターに対応していない', 'クラスは後から変えられないので、標準で作り直します。'), ('保持の期間が、30 日より短い', '保持の期間は、関係しません。'), ('KMS で暗号化している', '暗号化していても、使えます。'), ('ロググループの名前に、/ がある', '名前の / は、使えます。')])]),

dict(skill='4.1.3', wrong='API で数値を取りに行く', right='メトリクスを続けて流す',
 need='CloudWatch の数値を、外の監視の製品と S3 に、遅れ少なく続けて送りたい',
 L=[('ci-tool', '外の製品', '5 分ごと'), ('cloudwatch', 'GetMetricData', '月 4 億回'), ('ci-warn', '制限の超過', '')], Lc=['遅れ 8〜15 分', '費用が毎月増える'],
 R=[('cloudwatch', '⑤ ストリーム', '必要な分'), ('firehose', 'Data Firehose', ''), ('ci-tool', '外の製品・S3', '')], Rc=['遅れ 2〜3 分', '取りに行かない'],
 prob='外の監視の製品が、全アカウントの数値を API で取りに来て、制限の超過で欠け、費用も月 180 万円になった',
 key='「CloudWatch のメトリクスを、続けて外へ」→ メトリクスストリーム ＋ Data Firehose（S3・外の製品）',
 kw=('メトリクスを、ほぼリアルタイムで S3 のデータレイクへ', 'CloudWatch メトリクスストリーム → Data Firehose → S3', '画面を 1 つにするだけなら、クロスアカウントオブザーバビリティ'),
 story='ログは、その場で流れるようになりました。買収した「さざなみ雑貨」は、外の監視の製品を使っています。その製品は、5 分ごとに CloudWatch の数値を取りに来ていました。アカウントが増え、API の呼び出しが月に 4 億回になりました。',
 fig=dict(title='|取りに行かず|、流れてくる形にする',
  groups=[('acct2', '本番のアカウント', 0, 0, 1, 2), ('acct', '監視のアカウント', 2, 0, 3, 2)],
  nodes=dict(m=('cloudwatch', 'メトリクス', '', 0, 1), f=('ci-list', '選ぶ', '4 つの名前空間', 0, 0), s=('cloudwatch', 'ストリーム', 'OpenTelemetry の形', 1, 1), st=('ci-search', '足す統計', 'p99', 1, 0), h=('firehose', 'Data Firehose', '60 秒まとめる', 2, 1), x=('ci-tool', '外の監視の製品', '', 4, 0), b=('s3', '長い保管', 'Parquet', 3, 1), g=('gluecatalog', '表', '', 3, 0), a=('athena', '年の比較', '', 4, 1), e=('s3', '送れなかった分', '', 3, 2), o=('cloudwatch', '1 つの画面', 'アカウントをまたぐ', 2, 2)),
  edges=[('f', 'm', None, ''), ('m', 's', 1, ''), ('st', 's', None, ''), ('s', 'h', 2, ''), ('h', 'x', 3, ''), ('h', 'b', 4, ''), ('b', 'g', None, ''), ('b', 'a', None, ''), ('h', 'e', 5, ''), ('m', 'o', None, 'dash')],
  steps=['要る名前空間だけを選びます。全部を流すと、費用が増えます。', '新しい値が出るたびに、流れていきます。', '外の製品へは、HTTP の入口に送ります。', 'S3 にも残し、15 か月を超えた比較に使います。', '送れなかった分は、別の場所に残して、後で送り直します。']),
 code=dict(title='|選ぶ・流す・形|を決める', sec='AWS CloudFormation ・ メトリクスストリーム', cap='4 つの名前空間だけを、p99 も付けて送るもの', lang='yaml',
  src='''Stream:
  Type: AWS::CloudWatch::MetricStream
  Properties:
    Name: to-monitoring
    FirehoseArn: !GetAtt Delivery.Arn
    RoleArn: !GetAtt StreamRole.Arn
    OutputFormat: opentelemetry1.0
    IncludeFilters:
      - Namespace: AWS/ApplicationELB
      - Namespace: AWS/ECS
      - Namespace: AWS/RDS
        MetricNames: [ CPUUtilization, DatabaseConnections ]
      - Namespace: Minato/Order
    StatisticsConfigurations:
      - IncludeMetrics:
          - Namespace: AWS/ApplicationELB
            MetricName: TargetResponseTime
        AdditionalStatistics: [ p99 ]''', marks=[(7, 'opentelemetry', '受ける側に合わせます。JSON も選べます。'), (12, 'MetricNames', '名前空間の中で、要る物だけに絞れます。'), (18, 'p99', '標準は最小・最大・件数・合計です。p99 は、足す指定が要ります。')]),
 table=dict(title='メトリクスを、|どこで見るか|で選ぶ', cols=['やりたいこと', 'しくみ', '特徴'], rows=[('外の製品・S3 に流し続ける', 'メトリクスストリーム', '遅れは 2〜3 分'), ('少しの数値を、ときどき取る', 'GetMetricData', '呼ぶ回数で課金'), ('複数のアカウントを、1 つの画面で', 'クロスアカウントオブザーバビリティ', '写さずに見る'), ('Prometheus の形で集める', 'Managed Service for Prometheus', 'PromQL・コンテナ向き'), ('OpenTelemetry のまま送る', 'CloudWatch の OTLP の入口', 'PromQL でも調べられる')], hi=0),
 quiz=[('CloudWatch のメトリクスを、ほぼリアルタイムで S3 に置き、ほかの業務のデータと合わせて分析したい。コードは書かない。どうするか。',
  [('メトリクスストリームを作り、Data Firehose から S3 に届ける', '新しい値が、続けて S3 に置かれます。'), ('Lambda を 1 分ごとに動かし、GetMetricData の結果を S3 に置く', 'コードが要り、数が増えると制限にかかります。'), ('CloudWatch Logs の S3 エクスポートを使う', 'ログのための機能です。'), ('ダッシュボードを共有する', '画面で見られるだけで、データは S3 に入りません。')]),
  ('メトリクスストリームから届く応答時間に、p99 がない。最小・最大・合計・件数だけがある。どうするか。',
  [('ストリームの統計の設定で、そのメトリクスに p99 を加える', '標準の 4 つの統計のほかは、指定したものだけが送られます。'), ('最大と最小から、p99 を計算する', 'この 4 つの値からは、正しく計算できません。'), ('ストリームを 2 つ作る', '同じ設定なら、同じ統計だけが届きます。'), ('Data Firehose のまとめる時間を短くする', '届く速さの設定で、統計は増えません。')])]),

dict(skill='4.1.5 4.1.7', wrong='無期限に置き、目で探す', right='期間を決め、文で調べる',
 need='最近のログはすぐ調べ、古いログは安く残し、要らないログは消したい',
 L=[('logs', '保持は無期限', '412 グループ'), ('users', '画面で探す', ''), ('ci-warn', '月 310 万円', '')], Lc=['5 年前のデバッグの行', '調査に 3 時間'],
 R=[('logs', '⑥ 30 日', '標準'), ('ci-search', 'Logs Insights', '2 分'), ('s3', '7 年', '安い階層')], Rc=['月 94 万円', '期間はタグで決める'],
 prob='412 のロググループが無期限のままで、費用が月 310 万円になり、1 つの注文を追うのにも 3 時間かかった',
 key='「ログの費用を下げ、期間を守る」→ ロググループの保持 ＋ S3 のライフサイクル。調べるのは Logs Insights',
 kw=('30 日は検索し、その後 7 年は残すだけ', '保持を 30 日にし、Data Firehose で S3 へ流して Glacier に移す', '保持を短くすると、古い分は消える'),
 story='数値も流れるようになり、請求を見た経理から質問が来ました。「ログに月 310 万円、何に使っていますか」。調べると、412 のロググループの保持は、どれも無期限でした。しかも、いちばん困るのは、探しても見つからないことでした。',
 fig=dict(title='|時間とともに|、安い場所へ移す',
  groups=[('n', '調べる（30 日）', 0, 0, 2, 2), ('n', 'しまう（7 年）', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', 'アプリ', '注文の番号つき', 0, 1), l=('logs', 'ロググループ', '保持 30 日', 1, 1), i=('ci-search', 'Logs Insights', '2 分で見つける', 2, 0), x=('ci-key', 'フィールドの索引', 'orderId', 1, 0), c=('config', '期間なしを直す', '毎日', 1, 2), f=('firehose', 'Data Firehose', '', 2, 1), s=('s3', 'S3', '90 日', 3, 1), g=('glacier', 'Glacier', '7 年', 4, 1), t=('athena', 'Athena', '過去を調べる', 3, 0), d=('ci-check', '期限で削除', '', 4, 2), v=('ci-list', 'デバッグの行', '送らない', 0, 2)),
  edges=[('a', 'l', 1, ''), ('a', 'v', None, ''), ('x', 'i', 2, ''), ('l', 'x', None, ''), ('l', 'c', 3, ''), ('l', 'f', None, ''), ('f', 's', 4, ''), ('s', 't', None, ''), ('s', 'g', 5, ''), ('g', 'd', None, '')],
  steps=['どのアプリも、注文の番号を付けて JSON で書きます。', 'よく探す項目に索引を付け、読む量を減らして検索します。', '保持の期間のないグループを毎日見つけ、30 日を付けます。', '長く残す分は、S3 に流します。過去の分は、Athena で調べます。', '90 日たったら、安い階層に移します。7 年で消します。']),
 code=dict(title='|絞る・取り出す・数える|の順に書く', sec='CloudWatch Logs Insights のクエリ', cap='注文の流れを追うものと、遅い画面を並べるもの', lang='sql',
  src='''# 1. 1 つの注文を、複数のサービスで追う
fields @timestamp, @log, service, msg, ms
| filterIndex orderId = "A-20261222-0417"
| sort @timestamp asc
| limit 200

# 2. 失敗の多い画面を、5 分ごとに数える
filter status >= 500
| stats count(*) as errors,
        pct(ms, 99) as p99 by path, bin(5m)
| sort errors desc
| limit 20

# 3. JSON でないログから、値を取り出す
filter @message like /timeout/
| parse @message "provider=* took=*ms" as provider, took
| stats count(*) as n, max(took) as worst by provider
| sort n desc''', marks=[(3, 'filterIndex', '索引のある項目で、読むログそのものを減らします。'), (10, 'pct', '99 番目の値です。5 分ごとに分けて、いつからかを見ます。'), (16, 'parse', '決まった形の文字から、値を取り出して名前を付けます。')]),
 table=dict(title='ログの置き場所を、|使う頻度|で選ぶ', cols=['使い方', '置き場所', '調べ方'], rows=[('毎日調べる・警報に使う', 'CloudWatch Logs（標準）', 'Logs Insights・ライブテール'), ('たまに調べるだけ', 'CloudWatch Logs（Essentials）', 'Logs Insights'), ('月に数回・ほかのデータと合わせる', 'S3 標準・低頻度', 'Athena'), ('監査のために残すだけ', 'S3 Glacier', '戻してから'), ('要らない', '送らない・消す', '—')], hi=0),
 quiz=[('Lambda のログを、30 日は CloudWatch で調べ、その後は 5 年間、いちばん安く残したい。取り出すのは年に 1 回で、12 時間待てる。どうするか。',
  [('サブスクリプションフィルターと Data Firehose で S3 に置き、ロググループの保持を 30 日、S3 は Glacier Deep Archive に移すルールにする', '調べる期間と、残す期間を分けられます。'), ('ロググループの保持を、5 年にする', 'CloudWatch Logs に置き続けるので、高くなります。'), ('ロググループの保持を、30 日にするだけにする', '30 日を過ぎた分は、消えます。'), ('S3 標準に、5 年間置く', '年に 1 回なら、安い階層があります。')]),
  ('Logs Insights で、直近 1 時間のタイムアウトの多い関数を、上から 10 個知りたい。どの文か。',
  [('filter @message like /Task timed out/ | stats count(*) as n by @log | sort n desc | limit 10', '絞ってから数え、多い順に並べます。'), ('fields @log | limit 10', '最初の 10 行を出すだけです。'), ('stats count(*) as n by @log | limit 10', 'タイムアウトで絞らず、並べ替えもありません。'), ('filter @message like /Task timed out/ | sort @timestamp', '行が並ぶだけで、数えていません。')])]),

dict(skill='4.1.1 4.1.8 4.1.K4 4.1.K5', wrong='ログにだれでも触れる', right='書く・見る・消すを分ける',
 need='ログの中の個人情報を守り、管理者でも記録を消せないようにしたい',
 L=[('users', '開発者全員', '閲覧と削除'), ('logs', '電話番号の行', '平文'), ('ci-warn', '記録の削除', '')], Lc=['本番のアカウントだけ', 'だれが見たか不明'],
 R=[('kms', '⑦ 自分のキー', ''), ('ci-key', '隠して表示', ''), ('s3', '消せない保管', '別アカウント')], Rc=['見る人は 6 人', '復号も記録'],
 prob='デバッグの行に会員の電話番号が 21 万件あり、開発者 140 人が見られ、ロググループの削除もできた',
 key='「ログを自分のキーで暗号化」→ ロググループに KMS キーを関連付け、キーポリシーで logs サービスを許可する',
 kw=('ログに混ざる個人情報を、見えなくしたい', 'CloudWatch Logs のデータ保護ポリシー（マスク）', '見るには logs:Unmask の権限が要る'),
 story='ログが探しやすくなると、別の問題が見えました。「電話番号」で検索すると、21 万件も出たのです。だれかがデバッグのために書いた行でした。見られるのは開発者 140 人で、その全員が、記録を消すこともできました。',
 fig=dict(title='|書く・見る・消す|を、別の人にする',
  groups=[('acct2', '本番', 0, 0, 2, 2), ('acct', 'ログのアカウント', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', 'アプリ', '書くだけ', 0, 1), t=('ci-key', 'TLS', '転送中', 0, 0), l=('logs', 'ロググループ', '削除の保護', 1, 1), k=('kms', '自分のキー', 'logs だけに許可', 1, 0), m=('ci-search', 'データ保護', '電話番号を隠す', 1, 2), v=('users', '開発者', '隠れた値を見る', 2, 2), c=('ci-loop', '一元化のルール', '組織', 2, 1), g=('logs', '集約したログ', '', 3, 1), s=('s3', 'オブジェクトロック', '7 年', 4, 1), u=('users', '限られた 6 人', 'Unmask', 3, 2), ct=('cloudtrail', 'だれが見たか', '', 4, 2), o=('orgs', 'SCP', '停止と削除を禁止', 2, 0)),
  edges=[('a', 'l', 1, ''), ('t', 'a', None, ''), ('k', 'l', 2, ''), ('l', 'm', 3, ''), ('m', 'v', None, ''), ('l', 'c', None, ''), ('o', 'c', None, ''), ('c', 'g', 4, ''), ('g', 's', 5, ''), ('g', 'u', None, ''), ('u', 'ct', None, '')],
  steps=['アプリのロールには、書く権限だけを渡します。通信は TLS です。', 'ロググループを、自分で管理するキーで暗号化します。', '電話番号などを自動で見つけ、隠して表示します。', '別のアカウントに集めます。本番の管理者は、触れません。', '監査に要る分は、消せない設定の S3 に置きます。']),
 code=dict(title='|キーの使い道|を、ログだけに絞る', sec='AWS CloudFormation ・ KMS と CloudWatch Logs', cap='1 つのロググループだけに使えるキーと、隠す設定', lang='yaml',
  src='''LogKey:
  Type: AWS::KMS::Key
  Properties:
    EnableKeyRotation: true
    KeyPolicy: { Version: "2012-10-17", Statement: [
      { Sid: Admin, Effect: Allow, Action: "kms:*", Resource: "*",
        Principal: { AWS: !Ref KeyAdminArn } },
      { Sid: Logs, Effect: Allow, Resource: "*",
        Principal: { Service: logs.ap-northeast-1.amazonaws.com },
        Action: [ "kms:Encrypt*", "kms:Decrypt*",
          "kms:ReEncrypt*", "kms:GenerateDataKey*",
          "kms:Describe*" ],
        Condition: { ArnEquals: {
          "kms:EncryptionContext:aws:logs:arn": !Sub
"arn:aws:logs:${AWS::Region}:${AWS::AccountId}:log-group:/app" }}}]}
AppLog:
  Type: AWS::Logs::LogGroup
  Properties: { LogGroupName: /app, RetentionInDays: 30,
    KmsKeyId: !GetAtt LogKey.Arn, DeletionProtectionEnabled: true,
    DataProtectionPolicy: !Ref MaskPolicy }''', marks=[(9, 'logs.', 'ログのサービスに、キーの利用を許可します。リージョンの名前が要ります。'), (14, 'Encryption', 'このロググループの暗号化だけに、使い道を絞ります。'), (19, 'KmsKeyId', '付けた後に届くログから、このキーで暗号化されます。')]),
 table=dict(title='ログを守る方法を、|守る所|で選ぶ', cols=['守る所', 'しくみ', '要点'], rows=[('送る途中', 'TLS・VPC エンドポイント', '標準で TLS'), ('保管中', '標準の暗号化・KMS のキー', 'キーポリシーが要る'), ('中身の個人情報', 'データ保護ポリシー', '見るには Unmask'), ('送る前', 'アプリ側での暗号化・削除', '検索はできなくなる'), ('消される', '別アカウント・SCP・オブジェクトロック', '権限を分ける')], hi=2),
 quiz=[('ロググループを、カスタマーマネージドキーで暗号化しようとすると、「キーが存在しないか、使えない」という失敗になる。キーは、同じリージョンで有効である。どうするか。',
  [('キーポリシーで、logs のサービスプリンシパルに、暗号化と復号などを許可する', 'CloudWatch Logs が、キーを使えるようにします。'), ('キーを、us-east-1 に作り直す', '同じリージョンのキーが要ります。'), ('ロググループを、消して作り直す', 'キーの許可がなければ、同じ失敗をします。'), ('自動のキーローテーションを無効にする', 'ローテーションは、関係しません。')]),
  ('アプリのログに、ときどきメールアドレスが混ざる。開発者にはログを見せたいが、個人情報は隠したい。アプリは、すぐには直せない。どうするか。',
  [('ロググループに、データ保護ポリシーを付け、logs:Unmask は限られた人にだけ許可する', '見つけた値が、隠れて表示されます。'), ('ロググループを、KMS で暗号化する', '見る権限のある人には、そのまま見えます。'), ('開発者から、ログを見る権限を外す', '調べられなくなります。'), ('Amazon Macie で、ロググループを調べる', 'Macie は、S3 のデータを調べるものです。')])])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', 'メトリクス・高解像度・ストリーム'), ('logs', 'Amazon CloudWatch Logs', 'ログの保管・フィルター・検索'), ('ssm', 'AWS Systems Manager', 'エージェントと設定を、全台に配る'), ('kinesis', 'Amazon Kinesis Data Streams', '複数の処理で、ログをすぐ読む'), ('firehose', 'Amazon Data Firehose', 'S3 や外の製品へ、まとめて届ける'), ('s3', 'Amazon S3', '長い保管・階層・消せない設定'), ('opensearch', 'Amazon OpenSearch Service', '全文の検索と画面'), ('kms', 'AWS KMS', 'ログを、自分のキーで暗号化')]
SOURCES = [D + x for x in ('AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html|CloudWatch：メトリクスの考え方', 'AmazonCloudWatch/latest/monitoring/Install-CloudWatch-Agent.html|CloudWatch エージェント', 'AmazonCloudWatch/latest/logs/MonitoringLogData.html|CloudWatch Logs：メトリクスフィルター', 'AmazonCloudWatch/latest/logs/SubscriptionFilters.html|CloudWatch Logs：サブスクリプションフィルター', 'AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html|CloudWatch：メトリクスストリーム', 'AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html|CloudWatch Logs：ログクラス', 'AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html|Logs Insights：クエリの構文', 'AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html|CloudWatch Logs：KMS での暗号化', 'AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html|CloudWatch Logs：個人情報の保護', 'AmazonCloudWatch/latest/monitoring/CloudWatch_Embedded_Metric_Format.html|埋め込みメトリクス形式（EMF）')]
