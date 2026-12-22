# -*- coding: utf-8 -*-
"""DOP-C02 分野4 その2（タスク 4.2：問題を見つけるための監視と分析）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-4b', task='4.2', title='監視と分析', part_title='分野4 その2', task_ja='ログとメトリクスを監査・監視・分析し、問題を見つける',
 hero=('鳴ったら動く、', 'アラームだけにする'), hero_sub='Amazon CloudWatch・AWS X-Ray・Amazon Athena・Amazon Kinesis Data Streams・AWS CloudTrail・Amazon Inspector・AWS Config',
 intro='記録は、集まるようになりました。次は、そこから問題を見つけます。みなと商店グループの当番には、1 日に 340 件の通知が届き、読まれるのは 4 件ほどです。このデッキでは、アラームの条件、異常検出、画面の作り方、リクエストの追跡、流れの分析、API の記録の分析、脆弱性と設定の評価を扱います。',
 how_title='見つけ方は、|問い|に合わせて選ぶ',
 how=[('1. 気付く', 'blue', 'cloudwatch:アラーム|影響 -> ci-search:異常検出|いつもと違う', ['利用者への影響で、鳴らします。', '続いたときだけ、人を呼びます。', '波のある数値は、幅で見ます。']),
      ('2. 絞る', 'purple', 'cloudwatch:画面|全体から -> xray:追跡|1 つの要求', ['全体から、部品へ順に見ます。', '1 つの要求が、どこで遅いかを追います。', '変更の時刻と、重ねて見ます。']),
      ('3. 調べる', 'green', 'athena:ログ|過去 -> cloudtrail:操作|だれが', ['長い期間は、SQL で調べます。', 'だれが何をしたかを、確かめます。', '弱い所と、設定の違反も見つけます。'])],
 how_note='「どこが遅いか」は X-Ray、「だれが変えたか」は CloudTrail、「設定がどう変わったか」は AWS Config、「弱い版が入っているか」は Inspector です。問いの種類で、サービスを決めます。',
 goal='通知は 1 日 6 件、原因まで 8 分', back='7 の間違いを直した構成',
 zones=[('気付く', 'blue', 1, ['①cloudwatch:アラーム|3 回のうち 2 回', '②ci-search:異常検出|曜日と時間', '⑤flink:流れの分析|1 分の窓']),
        ('絞る', 'purple', 1, ['③cloudwatch:ダッシュボード|全体 → 部品', '④xray:X-Ray|要求を追う', '③quick:Quick Sight|業務の画面']),
        ('調べる', 'green', 1, ['⑥athena:Athena|SQL で過去', '⑥cloudtrail:CloudTrail|だれが', '⑦inspector:Inspector・Config|弱点と違反'])],
 links=['a>d', 'b>e', 'd>g', 'e>h'],
 goal_note='みなと商店グループの監視の完成図です。左から、気付く、絞る、調べるしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('通知の数ではなく、', '気付くまでの時間で測る'),
 rules=[('人を呼ぶのは、影響が出たときだけ', '原因の候補は、画面と記録で見ればよい'), ('変更の時刻を、必ず重ねる', '多くの障害は、直前の変更から始まる'), ('問いの種類で、道具を決める', '遅さ・操作・設定・弱点は、別のサービスで見る')],
 next='次は「分野4 その3・監視からの自動化」（タスク 4.3）',
 terms={'複合アラーム': 'ほかのアラームの組み合わせで鳴る、CloudWatch のアラーム', '異常検出': '過去の動きから、普通の幅を計算し、外れた値を見つける機能', 'M / N': '直近の N 回のうち M 回超えたら鳴らす、という条件', 'トレース': '1 つの要求が、通った部品と時間の記録', 'セグメント': 'トレースの中の、1 つのサービスの分の記録', 'サンプリング': '全部ではなく、決めた割合だけを記録すること', 'サービスマップ': '部品のつながりと、遅さ・失敗を表した図', 'CVE': '公開された脆弱性に付く、共通の番号', 'CIS ベンチマーク': 'OS などを安全に設定するための、広く使われる基準', 'コンフォーマンスパック': 'AWS Config のルールと修復を、まとめた物'})
CASES = [
dict(skill='4.2.2 4.2.K2', wrong='全部の数値にアラームを付ける', right='影響が続いたときに鳴らす',
 need='本当に対応の要る通知だけを、当番に届けたい',
 L=[('cloudwatch', 'アラーム 820 個', ''), ('sns', '1 日 340 件', ''), ('ci-warn', '本物を見逃す', '')], Lc=['1 分の急な上がりで鳴る', '1 つの障害で 47 件'],
 R=[('alb', '① 影響の数値', '5xx・遅れ'), ('cloudwatch', '3 回のうち 2 回', ''), ('cloudwatch', '複合アラーム', '')], Rc=['1 日 6 件', '手順のリンクつき'],
 prob='CPU が 1 分だけ上がっても通知が来るため、1 日 340 件になり、当番は本物の注文の失敗を 41 分見逃した',
 key='「誤報を減らす」→ N 回のうち M 回（データポイント）・複合アラーム。メンテナンス中は、アラームのミュート',
 kw=('A と B の両方が悪いときだけ、通知したい', '複合アラーム（ALARM(A) AND ALARM(B)）', 'アクションは複合だけに付け、元のアラームは通知しない'),
 story='数値もログも、集まるようになりました。担当者は張り切って、すべてにアラームを付けました。820 個です。翌日から通知が 1 日 340 件届き、当番は中身を見なくなりました。そして、本物の注文の失敗が 41 分、見逃されました。',
 fig=dict(title='|影響|で呼び、原因の候補は画面に出す',
  groups=[('n', '数値', 0, 0, 0, 2), ('n', 'アラーム', 1, 0, 2, 2)],
  nodes=dict(e=('alb', '5xx の割合', '', 0, 0), l=('alb', '遅れの p99', '', 0, 1), d=('rds', 'ディスクの待ち', '', 0, 2), a1=('cloudwatch', '1% を超える', '3 回のうち 2 回', 1, 0), a2=('cloudwatch', '1 秒を超える', '3 回のうち 2 回', 1, 1), a3=('cloudwatch', '待ち 20', '通知なし', 1, 2), c=('cloudwatch', '複合アラーム', '注文が悪い', 2, 1), m=('ci-loop', 'ミュート', '計画した作業', 2, 0), s=('sns', '当番へ', '', 3, 1), r=('ci-doc', '手順のリンク', '', 4, 1), g=('cloudwatch', '画面', '候補を並べる', 3, 2), k=('ci-list', '月に 1 度見直す', '', 4, 2)),
  edges=[('e', 'a1', None, ''), ('l', 'a2', 1, ''), ('d', 'a3', None, ''), ('a1', 'c', None, ''), ('a2', 'c', 2, ''), ('m', 'c', None, ''), ('c', 's', 3, ''), ('s', 'r', 4, ''), ('a3', 'g', 5, ''), ('g', 'k', None, '')],
  steps=['利用者が困ることに直結する数値を選びます。', '1 回だけの変化では鳴らさず、続いたときに ALARM にします。', '複数のアラームを 1 つにまとめ、1 つの障害で 1 件にします。', '通知には、最初に行う手順のリンクを付けます。', 'CPU やディスクの待ちは、原因を探すときに画面で見ます。']),
 code=dict(title='割合で見て、|続いたとき|に鳴らす', sec='AWS CloudFormation ・ CloudWatch アラーム', cap='5xx の割合と、複合アラームの組み合わせ', lang='yaml',
  src='''ErrorRate:
  Type: AWS::CloudWatch::Alarm
  Properties:
    { AlarmName: order-5xx, EvaluationPeriods: 3,
      DatapointsToAlarm: 2, Threshold: 1,
      ComparisonOperator: GreaterThanThreshold,
      TreatMissingData: notBreaching }
    Metrics:
      - { Id: r, Expression: "100 * e / c", ReturnData: true }
      - { Id: e, ReturnData: false, MetricStat: { Metric: {
          Namespace: AWS/ApplicationELB, Dimensions: !Ref D,
          MetricName: HTTPCode_Target_5XX_Count },
          Stat: Sum, Period: 60 } }
      - { Id: c, ReturnData: false, MetricStat: { Metric: {
          Namespace: AWS/ApplicationELB, Dimensions: !Ref D,
          MetricName: RequestCount }, Stat: Sum, Period: 60 } }
OrderBad:
  Type: AWS::CloudWatch::CompositeAlarm
  Properties:
    AlarmRule: ALARM("order-5xx") OR ALARM("order-p99")
    AlarmActions: [ !Ref OnCall ]''', marks=[(5, 'Datapoints', '直近の 3 分のうち 2 分で超えたら、鳴らします。'), (9, '100 * e', '数ではなく割合です。要求の多い時間と少ない時間で、同じ基準になります。'), (20, 'AlarmRule', '通知は、ここからだけ出します。AND と NOT も使えます。')], note='Dimensions の値は、短く書いています。'),
 table=dict(title='よく使うメトリクスを、|サービス|で覚える', cols=['サービス', 'メトリクス', '分かること'], rows=[('ALB', 'HTTPCode_Target_5XX・TargetResponseTime', '後ろの失敗と遅れ'), ('RDS', 'DiskQueueDepth・FreeStorageSpace', 'ディスクの待ち・空き'), ('Lambda', 'Errors・Throttles・ConcurrentExecutions', '失敗・断られた数'), ('SQS', 'ApproximateAgeOfOldestMessage', '処理の遅れ'), ('EC2', 'CPUUtilization・StatusCheckFailed', '負荷・台の異常')], hi=0),
 quiz=[('CPU が 80% を超え、かつ応答時間が 2 秒を超えたときだけ、当番に通知したい。CPU だけのときは、通知しない。どうするか。',
  [('2 つのアラームを作り、両方が ALARM のときに鳴る複合アラームから通知する', 'AND の条件で、1 件にまとめられます。'), ('2 つのアラームの両方に、SNS を付ける', 'CPU だけでも、通知が届きます。'), ('CPU のしきい値を、95% に上げる', '応答時間を見ていません。'), ('アラームの期間を、1 時間にする', '気付くのが遅れ、条件も満たしません。')]),
  ('RDS の応答が、夕方だけ遅い。CPU は 30%、接続の数も普通である。DiskQueueDepth は、いつもの 2 から 60 に上がっている。最初に疑うのはどれか。',
  [('ストレージの IOPS かスループットが足りず、読み書きが待たされている', '待ちの行列が長く、CPU に余裕があります。'), ('インスタンスの CPU が足りない', '30% で、余裕があります。'), ('接続の数の上限に達した', '接続の数は、普通です。'), ('マルチ AZ の切り替えが起きた', '毎日夕方だけ、待ちが伸びる説明になりません。')])]),

dict(skill='4.2.K1', wrong='1 つの固定の値で判断する', right='いつもの幅から外れたら鳴らす',
 need='時間や曜日で変わる数値の、「いつもと違う」に気付きたい',
 L=[('ci-list', '固定の値', '毎分 200 件'), ('ci-warn', '夜は毎日鳴る', ''), ('ci-warn', '昼の半減は無音', '')], Lc=['波のある注文の数', '減ったことに気付かない'],
 R=[('cloudwatch', '② 過去を学ぶ', '2 週間'), ('ci-search', '普通の幅', '時間ごと'), ('sns', '下に外れた', '')], Rc=['夜の誤報 0', '昼の半減に 5 分で気付く'],
 prob='注文が昼に半分に減っても、固定の値の 200 件より多かったので、アプリの不具合に 3 時間気付かなかった',
 key='「時間帯で変わる・しきい値を決めにくい」→ CloudWatch の異常検出（幅の上・下・両方を選ぶ）',
 kw=('季節や曜日で変わる値の、異常を見つけたい', '異常検出アラーム（ANOMALY_DETECTION_BAND）', 'ログの文の変化は、CloudWatch Logs の異常検出'),
 story='通知は 1 日 6 件に減りました。でも、鳴らないことも問題になりました。昼の注文が半分に減った日、アラームは静かなままでした。「1 分に 200 件より少なければ鳴らす」という設定で、昼の半分は 450 件だったのです。',
 fig=dict(title='|時間ごとの幅|と比べる',
  groups=[('n', 'CloudWatch', 1, 0, 3, 2)],
  nodes=dict(o=('ecs', '注文の数', '', 0, 1), m=('cloudwatch', 'メトリクス', '', 1, 1), t=('ci-loop', '学ぶ', '最長 2 週間', 1, 0), x=('ci-list', '外す期間', 'セール・障害', 2, 0), b=('ci-search', '普通の幅', '幅の広さ 3', 2, 1), a=('cloudwatch', '下に外れた', '5 回のうち 3 回', 3, 1), s=('sns', '当番へ', '', 4, 1), l=('logs', 'ログの異常検出', '新しい型の行', 1, 2), p=('ci-search', '見つけた型', '増えた・初めて', 2, 2), c=('ci-check', '優先度', '', 3, 2), d=('budgets', '費用の異常検出', '別のサービス', 3, 0)),
  edges=[('o', 'm', 1, ''), ('m', 't', None, ''), ('t', 'x', 2, ''), ('m', 'b', None, ''), ('x', 'b', None, ''), ('b', 'a', 3, ''), ('a', 's', 4, ''), ('o', 'l', None, ''), ('l', 'p', 5, ''), ('p', 'c', None, '')],
  steps=['注文の数を、1 分ごとに送ります。', '曜日と時間の波を学びます。セールの日は、学ぶ対象から外します。', '今の値を、その時間の普通の幅と比べます。', '注文は、減ったときだけ鳴らします。増えるのは、よいことです。', 'ログでは、初めて見る型の行や、急に増えた行を見つけます。']),
 code=dict(title='|幅の広さと向き|を決める', sec='AWS CLI ・ CloudWatch の異常検出', cap='注文の数が、いつもの幅より下になったら知らせるもの', lang='bash',
  src='''aws cloudwatch put-metric-alarm \\
  --alarm-name order-count-low \\
  --comparison-operator LessThanLowerThreshold \\
  --evaluation-periods 5 --datapoints-to-alarm 3 \\
  --threshold-metric-id band \\
  --treat-missing-data breaching \\
  --alarm-actions "$ONCALL_TOPIC" \\
  --metrics '[
   { "Id": "m1", "ReturnData": true,
     "MetricStat": { "Stat": "Sum", "Period": 60,
       "Metric": { "Namespace": "Minato/Order",
                   "MetricName": "Placed",
        "Dimensions": [ {"Name": "Env", "Value": "prod"} ] } } },
   { "Id": "band", "ReturnData": true,
     "Expression": "ANOMALY_DETECTION_BAND(m1, 3)" } ]' ''', marks=[(3, 'LessThanLower', '下に外れたときだけです。両方なら LessThanLowerOrGreaterThanUpperThreshold です。'), (6, 'breaching', '注文の数が届かないのは、悪い知らせとして扱います。'), (15, '3', '幅の広さです。大きいほど、鳴りにくくなります。')]),
 table=dict(title='しきい値の決め方を、|数値の形|で選ぶ', cols=['数値の形', '決め方', '例'], rows=[('限界が決まっている', '固定の値', 'ディスクの空き 10%'), ('時間や曜日の波がある', '異常検出', '注文の数・要求の数'), ('目標がある', 'SLO のバーンレート', '成功 99.9%'), ('ログの文の変化', 'ログの異常検出', '初めて見る失敗'), ('AWS の費用', 'コスト異常検出', '急に増えたサービス')], hi=1),
 quiz=[('Web の要求の数は、平日の昼に多く、夜と週末に少ない。いつもと違う減り方に、自動で気付きたい。しきい値を、時間ごとに保守したくない。どうするか。',
  [('CloudWatch の異常検出のアラームを使い、幅の下に外れたら通知する', '時間と曜日の波を学び、幅を自動で作ります。'), ('夜の最小の値を、固定のしきい値にする', '昼の半減では、鳴りません。'), ('時間ごとに、24 個のアラームを作る', '保守が増え、週末にも合いません。'), ('昼の平均を、固定のしきい値にする', '夜は、毎日鳴ります。')]),
  ('異常検出の幅が、先週から急に広くなり、本物の異常で鳴らなくなった。先週は、年に 1 度のセールで、要求が 10 倍だった。どうするか。',
  [('セールの期間を、学習の対象から外す', '特別な日の値が、普通の幅に混ざっています。'), ('幅の広さの値を、大きくする', 'さらに、鳴りにくくなります。'), ('メトリクスを消して、作り直す', '過去の記録は、消せません。'), ('データポイントの数を増やす', '続く時間の条件で、幅は広いままです。')])]),

dict(skill='4.2.1', wrong='グラフを集めて並べる', right='問いの順番に並べる',
 need='当番が、障害のときに、どこから見ればよいかをすぐ分かるようにしたい',
 L=[('cloudwatch', 'グラフ 140 個', '1 枚'), ('users', '当番', 'どれを見る？'), ('ci-warn', '25 分', '')], Lc=['アカウントごとに別', '経営も同じ画面'],
 R=[('cloudwatch', '③ 全体', '4 つの数値'), ('cloudwatch', '部品', 'リンクで移る'), ('quick', '業務の画面', '経営向け')], Rc=['3 分で部品まで', '変更の時刻つき'],
 prob='1 枚の画面に 140 個のグラフがあり、原因の部品にたどり着くまでに、当番ごとに 25 分かかっていた',
 key='「運用の画面」→ CloudWatch ダッシュボード。「業務のデータと合わせた分析の画面」→ Amazon Quick Sight',
 kw=('複数のアカウント・リージョンを、1 つの画面で', 'CloudWatch のクロスアカウントオブザーバビリティ', 'S3・Athena・Redshift の可視化は Quick Sight'),
 story='「いつもと違う」に、5 分で気付けるようになりました。ところが当番は、そこから先で止まります。監視の画面には、グラフが 140 個あります。作った人は分かりますが、夜中に起こされた当番には、どこを見ればよいのか分かりません。',
 fig=dict(title='|全体 → 部品 → 記録|の順にたどる',
  groups=[('acct', '監視のアカウント', 1, 0, 3, 2)],
  nodes=dict(s=('orgs', '65 のアカウント', '共有を許可', 0, 1), a=('cloudwatch', '1. 全体', '注文・失敗・遅れ・量', 1, 1), d=('ci-list', '変更の印', 'デプロイの時刻', 1, 0), b=('cloudwatch', '2. 部品', '同じ並び', 2, 1), v=('ci-key', '変数', 'サービス・環境', 2, 0), l=('logs', '3. 記録', '同じ時間の範囲', 3, 1), q=('ci-search', '保存した検索', '', 3, 0), z=('s3', '注文・返品', '', 0, 2), t=('athena', '毎時の集計', '', 2, 2), k=('quick', 'Quick Sight', '経営の画面', 3, 2), u=('users', '当番', '3 分', 4, 1), m=('users', '経営', '', 4, 2)),
  edges=[('s', 'a', 1, ''), ('d', 'a', None, ''), ('a', 'b', 2, ''), ('v', 'b', None, ''), ('b', 'l', 3, ''), ('q', 'l', None, ''), ('l', 'u', None, ''), ('z', 't', 4, ''), ('t', 'k', None, ''), ('k', 'm', 5, '')],
  steps=['65 のアカウントの数値を、写さずに 1 つの場所で見ます。', '最初の画面は、4 つの数値だけです。悪い部品のリンクから、次に進みます。', '同じ時間の範囲のまま、ログに移ります。', '業務のデータは、別に集計します。', '経営は Quick Sight で、売上と失敗を並べて見ます。']),
 code=dict(title='画面も、|コード|で作る', sec='CloudWatch ダッシュボードの定義（JSON）', cap='サービスを選べる変数と、変更の印を付けたもの', lang='json',
  src='''{
 "variables": [ { "type": "property", "property": "ServiceName",
   "inputType": "select", "id": "svc", "label": "サービス",
   "values": [ {"value": "order"}, {"value": "stock"} ],
   "defaultValue": "order", "visible": true } ],
 "widgets": [
  { "type": "metric", "x": 0, "y": 0, "width": 12, "height": 6,
    "properties": { "title": "CPU（1 分）", "period": 60,
      "region": "ap-northeast-1", "stat": "Average",
      "metrics": [ ["AWS/ECS", "CPUUtilization",
        "ClusterName", "shop", "ServiceName", "order",
        { "accountId": "111122223333" }] ],
      "annotations": { "vertical": [
        { "label": "デプロイ 212",
          "value": "2026-12-22T09:40:00Z" } ] } } },
  { "type": "log", "x": 12, "y": 0, "width": 12, "height": 6,
    "properties": { "title": "失敗の多い画面",
      "region": "ap-northeast-1", "view": "table",
      "query": "SOURCE '/minato/prod/order' | filter status >= 500\\
 | stats count(*) by path" } } ]
}''', marks=[(2, 'variables', '画面の上で、サービスを選び直せます。同じ画面を、サービスの数だけ作りません。'), (12, 'accountId', '別のアカウントの数値を、そのまま並べます。'), (13, 'annotations', 'デプロイの時刻に線を引きます。変更の直後かが、すぐ分かります。')]),
 table=dict(title='画面を、|見る人と問い|で分ける', cols=['見る人', '問い', '道具'], rows=[('当番', '今、何が悪いか', 'CloudWatch ダッシュボード'), ('開発のチーム', '目標を守れているか', 'Application Signals の SLO'), ('経営・業務', '売上への影響は', 'Quick Sight'), ('複数の製品を使うチーム', '別の元の数値も一緒に', 'Managed Grafana'), ('全員', '自分で調べたい', 'Logs Insights・Athena')], hi=0),
 quiz=[('65 のアカウントの CloudWatch のメトリクスとログを、監視のアカウントの 1 つの画面で見たい。データは複製したくない。どうするか。',
  [('クロスアカウントオブザーバビリティで、監視のアカウントと送り元のアカウントをつなぐ', '元のアカウントに置いたまま、まとめて見て検索できます。'), ('各アカウントから、毎時 S3 にエクスポートする', '複製になり、遅れます。'), ('各アカウントのダッシュボードを、65 個開く', '1 つの画面になりません。'), ('CloudTrail の組織の証跡を作る', 'API の操作の記録で、メトリクスは見えません。')]),
  ('S3 にある注文と返品のデータと、Redshift の会員のデータを合わせ、店長が自分で絞り込める画面を作りたい。店長には、自分の店だけを見せる。どうするか。',
  [('Quick Sight で画面を作り、行レベルのセキュリティを設定する', '複数の元のデータを合わせ、見る人ごとに行を絞れます。'), ('CloudWatch ダッシュボードを共有する', '運用の数値の画面で、業務のデータの行ごとの制限はできません。'), ('Logs Insights の文を、店長に渡す', '業務のデータの画面には、向きません。'), ('X-Ray のサービスマップを見せる', '要求の流れを見るものです。')])]),

dict(skill='4.2.3', wrong='サービスごとのログを見比べる', right='1 つの要求を最後まで追う',
 need='複数のサービスを通る要求の、どこが遅いかを、すぐに見つけたい',
 L=[('apigw', '入口', '3.8 秒'), ('users', '5 チームの会議', ''), ('ci-warn', '「うちは速い」', '')], Lc=['時刻だけで突き合わせ', '2 日かかる'],
 R=[('apigw', '④ 番号を付ける', ''), ('otel', '全部で引き継ぐ', ''), ('xray', '1 本の図', '')], Rc=['8 分で特定', '記録は 5% ＋ 失敗'],
 prob='注文が 3.8 秒かかる原因を、5 つのチームがそれぞれのログで調べ、「うちは速い」と言い合って 2 日たった',
 key='「マイクロサービスのどこが遅いか」→ X-Ray のトレース（計測は OpenTelemetry / ADOT で行う）',
 kw=('トレースが途中で切れる', '次のサービスに、トレースの見出しを渡していない・権限がない', 'X-Ray の SDK とデーモンは保守のみ。新規は OpenTelemetry'),
 story='画面が整理され、「注文が遅い」までは 3 分で分かります。しかし注文は、API Gateway・Lambda・ECS・データベースを通ります。5 つのチームが集まり、それぞれのログを見て「うちは速い」と言いました。遅いのは、だれも見ていない間の部分でした。',
 fig=dict(title='|同じ番号|を、最後まで引き継ぐ',
  groups=[('acct2', '注文のサービス', 1, 0, 4, 1)],
  nodes=dict(u=('users', '要求', '番号 1-6769…', 0, 1), g=('apigw', 'API Gateway', '追跡を有効に', 1, 1), f=('lambda', '受け付け', 'Active ＋ ADOT', 2, 1), e=('ecs', '在庫', 'ADOT コレクター', 3, 1), d=('dynamodb', '在庫の表', '2.9 秒', 4, 1), s=('sqs', 'キュー', '番号も渡す', 2, 0), w=('lambda', 'メール', '', 3, 0), x=('xray', 'X-Ray', '', 2, 2), m=('ci-search', 'サービスマップ', '遅い所が赤い', 3, 2), a=('ci-list', '印', '店・会員の種類', 1, 2), r=('ci-loop', '割合', '5% ＋ 毎秒 1 件', 0, 2), q=('ci-check', '原因', 'フルスキャン', 4, 2)),
  edges=[('u', 'g', 1, ''), ('g', 'f', 2, ''), ('f', 'e', None, ''), ('e', 'd', 3, 'bad'), ('f', 's', None, ''), ('s', 'w', None, ''), ('f', 'x', 4, ''), ('r', 'a', None, ''), ('a', 'x', None, ''), ('x', 'm', None, ''), ('m', 'q', 5, '')],
  steps=['入口で、要求に番号が付きます。', '呼ぶたびに、番号を次のサービスへ渡します。キューも同じです。', '各サービスが、始まりと終わりの時刻を記録します。', '記録は、割合を決めて X-Ray に送ります。', '図で遅い所を見つけます。在庫の表の、フルスキャンでした。']),
 code=dict(title='|3 種類のサービス|で、追跡を有効にする', sec='AWS SAM ・ X-Ray と OpenTelemetry', cap='API Gateway・Lambda・ECS を、同じトレースにつなぐもの', lang='yaml',
  src='''Api:
  Type: AWS::Serverless::Api
  Properties: { StageName: prod, TracingEnabled: true }
Accept:
  Type: AWS::Serverless::Function
  Properties:
    { Handler: app.handler, Runtime: python3.14, Tracing: Active }
    Layers: [ !Ref AdotLayerArn ]
    Environment: { Variables: {
      AWS_LAMBDA_EXEC_WRAPPER: /opt/otel-instrument } }
StockTask:
  Type: AWS::ECS::TaskDefinition
  Properties:
    TaskRoleArn: !GetAtt XRayWriteRole.Arn
    ContainerDefinitions:
      - { Name: stock, Image: !Ref StockImage, Environment: [
          { Name: OTEL_SERVICE_NAME, Value: stock },
          { Name: OTEL_EXPORTER_OTLP_ENDPOINT,
            Value: "http://localhost:4318" } ] }
      - { Name: adot, Image: !Ref AdotImage,
          Command: [ "--config=/etc/ecs/ecs-default-config.yaml" ] }''', marks=[(3, 'TracingEnabled', 'ステージの設定です。コードは要りません。'), (7, 'Active', '関数の実行の記録が送られます。中の呼び出しは、ADOT の層が記録します。'), (20, 'adot', '同じタスクの中のコレクターが、X-Ray に送ります。タスクロールに書く権限が要ります。')], note='ネットワークやメモリの設定は省略しています。'),
 table=dict(title='追跡の設定を、|サービス|で分ける', cols=['サービス', '設定', 'よくある漏れ'], rows=[('API Gateway（REST）', 'ステージの X-Ray を有効に', 'HTTP API は対応していない'), ('Lambda', 'Active ＋ ADOT の層', '実行ロールの書く権限'), ('ECS・Fargate', 'ADOT コレクターをサイドカーに', 'タスクロール'), ('EKS', 'CloudWatch の可観測性アドオン', 'Pod の権限'), ('EC2', 'CloudWatch エージェント', 'インスタンスのロール')], hi=1),
 quiz=[('API Gateway（REST API）→ Lambda → DynamoDB の要求が、ときどき遅い。どの部分に時間がかかるかを、要求ごとに見たい。どうするか。',
  [('API のステージと関数でトレースを有効にし、関数の中の呼び出しを OpenTelemetry で計測して、X-Ray で見る', '部品ごとの時間が、1 本のトレースで分かります。'), ('Lambda の Duration の平均を見る', '中のどの呼び出しが遅いかは、分かりません。'), ('VPC フローログを見る', '通信の相手と量の記録で、要求の時間は分かりません。'), ('CloudTrail で、API の呼び出しを見る', 'だれが操作したかの記録です。')]),
  ('ECS（Fargate）のサービスに OpenTelemetry を入れたが、X-Ray に記録が出ない。アプリとコレクターは動いている。コレクターのログは AccessDenied である。どうするか。',
  [('タスクロールに、xray:PutTraceSegments などの権限を付ける', 'コンテナの中から AWS を呼ぶ権限は、タスクロールです。'), ('タスク実行ロールに、権限を付ける', 'イメージの取得やログの送信に使うロールです。'), ('サンプリングの割合を、100% にする', '権限がないので、すべて断られます。'), ('コンテナの CPU を増やす', '性能ではなく、権限の問題です。')])]),

dict(skill='4.2.4', wrong='保存した後にまとめて数える', right='流れの中で窓ごとに数える',
 need='何十万件の記録の流れから、数十秒の変化を見つけたい',
 L=[('s3', '毎時の保存', ''), ('athena', '1 時間後に集計', ''), ('ci-warn', '売り切れ後', '')], Lc=['買い占めは 4 分', '結果は 70 分後'],
 R=[('kinesis', '⑤ 流れ', '会員の番号で'), ('flink', '1 分の窓', ''), ('lambda', '買う数を制限', '')], Rc=['20 秒で検知', '遅れて届く分も数える'],
 prob='人気の商品が、自動の買い占めで 4 分で売り切れたが、集計は 1 時間ごとで、分かったのは 70 分後だった',
 key='「流れを、時間の窓で集計」→ Kinesis Data Streams ＋ Managed Service for Apache Flink',
 kw=('Kinesis の読み手が遅れているかを見る', 'IteratorAgeMilliseconds（増え続けたら、追いついていない）', '読み手が多いなら、拡張ファンアウト'),
 story='要求の遅れは直りました。年始の福袋の日、今度は速すぎる客が来ました。自動のプログラムが、4 分で 3,000 個を買い占めたのです。クリックの記録は残っていましたが、集計は 1 時間に 1 回です。分かったのは、売り切れてから 70 分後でした。',
 fig=dict(title='|1 分の窓|で数え、すぐに動く',
  groups=[('n', '流れ', 1, 0, 3, 2)],
  nodes=dict(w=('ecs', '画面の操作', '毎秒 4 万', 0, 1), k=('kinesis', 'Data Streams', '会員の番号で分ける', 1, 1), f=('flink', 'Flink', '1 分の窓で数える', 2, 1), l=('ci-loop', '遅れた記録', '10 秒待つ', 2, 0), o=('kinesis', '見つけた会員', '', 3, 1), a=('lambda', '制限をかける', '', 4, 1), d=('dynamodb', '制限の一覧', '', 4, 0), c=('cloudwatch', '読み手の遅れ', '', 1, 0), h=('firehose', 'Data Firehose', '', 1, 2), s=('s3', '全部を保存', '', 2, 2), t=('athena', '後で確かめる', '', 3, 2), n=('users', '不正の担当', '', 4, 2)),
  edges=[('w', 'k', 1, ''), ('k', 'f', 2, ''), ('l', 'f', None, ''), ('f', 'o', 3, ''), ('o', 'a', 4, ''), ('a', 'd', None, ''), ('k', 'c', None, ''), ('k', 'h', 5, ''), ('h', 's', None, ''), ('s', 't', None, ''), ('t', 'n', None, '')],
  steps=['操作の記録を、会員の番号で分けて流します。同じ会員の順番が保たれます。', '1 分ごとの窓で、会員ごとの「かごに入れる」を数えます。', '30 回を超えた会員だけを、次へ流します。', 'その会員の、買える数を制限します。', '全部の記録は S3 にも残し、判定が正しかったかを後で確かめます。']),
 code=dict(title='|窓と、遅れた記録|を SQL で書く', sec='Apache Flink SQL ・ Managed Service for Apache Flink', cap='1 分の窓で数え、多すぎる会員を流すもの', lang='sql',
  src='''CREATE TABLE clicks (
  member_id STRING,
  action    STRING,
  at_time   TIMESTAMP(3),
  WATERMARK FOR at_time AS at_time - INTERVAL '10' SECOND
) WITH (
  'connector' = 'kinesis',
  'stream.arn' = 'arn:aws:kinesis:ap-northeast-1:111122223333:'
               'stream/clicks',
  'aws.region' = 'ap-northeast-1',
  'format' = 'json'
);

INSERT INTO suspects
SELECT member_id, window_start, COUNT(*) AS n
FROM TABLE(HOP(TABLE clicks, DESCRIPTOR(at_time),
     INTERVAL '10' SECOND, INTERVAL '1' MINUTE))
WHERE action = 'add_to_cart'
GROUP BY member_id, window_start, window_end
HAVING COUNT(*) > 30;''', marks=[(5, 'WATERMARK', '10 秒までの遅れを待ちます。記録の時刻で数えるので、届いた順に左右されません。'), (16, 'HOP', '1 分の窓を、10 秒ずつずらします。境目をまたぐ動きも見つけます。'), (20, '30', '1 分に 30 回を超えた会員だけを、次へ流します。')]),
 table=dict(title='流れの処理を、|見る範囲|で選ぶ', cols=['見る範囲', '道具', '例'], rows=[('1 件ずつ', 'Lambda', '形を直す・通知'), ('時間の窓・結合', 'Managed Service for Apache Flink', '1 分の回数・急な変化'), ('保存だけ', 'Data Firehose', 'S3・OpenSearch'), ('今、目で見る', 'CloudWatch Logs ライブテール', 'デプロイの直後'), ('後でまとめて', 'Athena・Redshift', '週ごとの傾向')], hi=1),
 quiz=[('Web のクリックの流れから、「5 分間に 100 回以上失敗した IP」を、続けて見つけたい。サーバーは管理しない。どうするか。',
  [('Kinesis Data Streams で受け、Managed Service for Apache Flink の時間の窓で集計する', '流れを、窓ごとに続けて数えられます。'), ('S3 に保存し、1 日に 1 回 Athena で集計する', '続けて見つけることには、なりません。'), ('Lambda で 1 件ずつ処理し、メモリの中で数える', '実行環境ごとに分かれ、終わると消えます。'), ('Data Firehose だけを使う', '届ける機能で、窓の集計はできません。')]),
  ('Kinesis Data Streams を Lambda で読む。IteratorAge が、昼に 0 から 2 時間まで伸びた。関数の失敗はなく、1 回の処理は 800 ミリ秒である。最初に行うことはどれか。',
  [('シャードごとの並列の数（ParallelizationFactor）かシャードを増やし、バッチの大きさも見直す', '入る量に、読む速さが追いついていません。'), ('ストリームの保持の期間を短くする', '読む前に消えて、失われます。'), ('Lambda のタイムアウトを延ばす', '800 ミリ秒で終わっていて、時間切れではありません。'), ('デッドレターキューを付ける', '失敗がないので、変わりません。')])]),

dict(skill='4.2.5 4.2.K5', wrong='イベント履歴の画面で探す', right='記録を SQL で調べる',
 need='「だれが、いつ、どこから変えたか」を、全アカウントの 1 年分から、数分で答えたい',
 L=[('cloudtrail', '画面', '90 日・1 アカウント'), ('users', '65 回の検索', ''), ('ci-warn', '4 か月前は不明', '')], Lc=['データの読み取りは出ない', '1 週間かかる'],
 R=[('cloudtrail', '⑥ 組織の証跡', ''), ('s3', '1 年分', '日付で分ける'), ('athena', 'SQL', '')], Rc=['4 分で回答', '読む量 1/200'],
 prob='4 か月前にセキュリティグループを開けた人を聞かれたが、画面には 90 日分しかなく、答えに 1 週間かかった',
 key='「過去の API の操作を、まとめて調べる」→ 組織の証跡 ＋ S3 ＋ Athena。直近を続けて見るなら Logs Insights',
 kw=('S3 のオブジェクトを、だれが読んだか', 'CloudTrail のデータイベント（標準では記録しない）', '急な API の増加は CloudTrail Insights'),
 story='買い占めの対策の後、調査の依頼が続きました。今度は監査からです。「このセキュリティグループを、だれが開けましたか」。4 か月前のことでした。CloudTrail の画面には 90 日分しかなく、アカウントも 1 つずつしか見られません。',
 fig=dict(title='|全アカウントの記録|を、日付で分けて置く',
  groups=[('acct2', '65 のアカウント', 0, 0, 0, 2), ('acct', 'ログのアカウント', 1, 0, 4, 2)],
  nodes=dict(m=('cloudtrail', '管理イベント', '設定の変更', 0, 0), d=('cloudtrail', 'データイベント', '重要な S3 だけ', 0, 1), i=('cloudtrail', 'Insights', '急な増え方', 0, 2), t=('cloudtrail', '組織の証跡', '改ざんの検知', 1, 1), s=('s3', 'S3', 'アカウント・日付', 2, 1), g=('gluecatalog', '表', '日付を自動で計算', 2, 0), a=('athena', 'Athena', '', 3, 1), w=('ci-list', 'ワークグループ', '読む量の上限', 3, 0), l=('logs', 'CloudWatch Logs', '直近 30 日', 2, 2), q=('ci-search', 'Logs Insights', '', 3, 2), r=('users', '監査に回答', '4 分', 4, 1), c=('config', '設定の履歴', '前と後の値', 4, 0)),
  edges=[('m', 't', None, ''), ('d', 't', 1, ''), ('i', 't', None, ''), ('t', 's', 2, ''), ('g', 's', None, ''), ('s', 'a', 3, ''), ('w', 'a', None, ''), ('a', 'r', 4, ''), ('t', 'l', None, ''), ('l', 'q', 5, ''), ('c', 'r', None, '')],
  steps=['設定の変更は全部、データの読み取りは重要なバケットだけを記録します。', '組織の証跡で、1 つのバケットに集めます。', '日付とアカウントで分けた表にし、要る所だけを読みます。', 'だれが・いつ・どこから、に数分で答えます。変更の前後の値は、AWS Config で見ます。', '直近の調査は、CloudWatch Logs でも行えます。']),
 code=dict(title='|日付で絞って|から探す', sec='Amazon Athena ・ CloudTrail の表', cap='4 か月前に、全体へ開けた人を探すもの', lang='sql',
  src='''SELECT eventtime, recipientaccountid,
       useridentity.arn       AS who,
       useridentity.sessioncontext.sessionissuer.username AS role,
       sourceipaddress, useragent,
       json_extract_scalar(requestparameters, '$.groupId') AS sg
FROM   security.cloudtrail_org
WHERE  day BETWEEN '2026/08/01' AND '2026/08/31'
  AND  account IN ('111122223333', '444455556666')
  AND  eventsource = 'ec2.amazonaws.com'
  AND  eventname IN ('AuthorizeSecurityGroupIngress',
                     'ModifySecurityGroupRules')
  AND  requestparameters LIKE '%0.0.0.0/0%'
  AND  errorcode IS NULL
ORDER  BY eventtime
LIMIT  100;''', marks=[(3, 'sessionissuer', 'ロールを引き受けた操作は、元のロールの名前で見ます。'), (7, 'day', 'パーティションです。ここで絞らないと、1 年分を全部読みます。'), (13, 'errorcode', '断られた操作を除きます。逆に AccessDenied を探すと、試した跡が分かります。')]),
 table=dict(title='記録を調べる道具を、|期間と元|で選ぶ', cols=['調べたいこと', '道具', '範囲'], rows=[('直近の変更を 1 つ', 'CloudTrail のイベント履歴', '90 日・1 アカウント'), ('直近のログ・続けて見る', 'Logs Insights', '保持の期間'), ('長い期間・全アカウント', 'Athena ＋ S3', '残した分すべて'), ('設定の前と後', 'AWS Config のタイムライン', '記録した種類'), ('ALB・VPC の通信', 'Athena（アクセスログ・フローログ）', '有効にした後')], hi=2),
 quiz=[('重要な S3 バケットのオブジェクトを、だれが読んだかを調べたい。証跡は有効だが、GetObject の記録がない。どうするか。',
  [('証跡で、そのバケットのデータイベント（読み取り）を有効にする', 'オブジェクトの操作は、標準では記録されません。有効にした後の分から残ります。'), ('CloudTrail Insights を有効にする', '呼び出しの急な増え方を見つけるもので、1 件ずつは残しません。'), ('AWS Config で、S3 バケットを記録する', 'バケットの設定の変化で、読んだ人は分かりません。'), ('イベント履歴の期間を、1 年に延ばす', '延ばせず、データイベントも出ません。')]),
  ('CloudTrail の 1 年分のログを Athena で調べる。1 日だけを調べる文でも 3 TB を読み、費用が高い。表は、フォルダー全体を 1 つの場所として作った。どうするか。',
  [('日付・リージョン・アカウントのパーティション（パーティション射影）を設定し、WHERE で日付を絞る', '要るフォルダーだけを読みます。'), ('LIMIT 10 を付ける', '読む量は、ほとんど減らないことがあります。'), ('Athena のエンジンの版を上げる', '全部を読むことは、変わりません。'), ('S3 の階層を、Glacier に移す', '調べる前に戻す必要があり、読む量も同じです。')])]),

dict(skill='4.2.K3 4.2.K4', wrong='年 1 回の診断だけを行う', right='変わるたびに弱点を調べる',
 need='新しい脆弱性と、基準から外れた設定を、変わったときに見つけたい',
 L=[('users', '外部の診断', '年 1 回'), ('ci-doc', '報告書 180 枚', ''), ('ci-warn', '翌日には古い', '')], Lc=['直ったか分からない', '優先順位がない'],
 R=[('inspector', '⑦ Inspector', '続けて'), ('config', 'Config ルール', '変わるたび'), ('securityhub', '優先順位', '')], Rc=['重大は 2 日で修正', '直ると自動で閉じる'],
 prob='年 1 回の診断の 3 週間後に、重大な脆弱性が公開されたが、次の診断まで 11 か月、だれも調べる予定がなかった',
 key='「脆弱性を自動で続けて調べる」→ Amazon Inspector（EC2・ECR・Lambda・コード）。「設定が基準に合うか」→ AWS Config ルール',
 kw=('EC2 を、CIS ベンチマークで評価したい', 'Inspector の CIS スキャン', '以前の Inspector Classic の「評価テンプレート」は、予定を決めて動かす古い方式'),
 story='だれが開けたかは、すぐ答えられるようになりました。監査の最後の質問は、「今、弱い所はどこですか」。担当者は、去年の診断の報告書を出しました。180 枚です。その後に公開された脆弱性は、1 つも入っていませんでした。',
 fig=dict(title='|弱点と違反|を、続けて調べる',
  groups=[('acct2', '各アカウント', 0, 0, 2, 2), ('acct', '監査アカウント', 3, 0, 4, 2)],
  nodes=dict(e=('ec2', 'EC2', '入っている物', 0, 0), r=('ecr', 'ECR', '使用中のイメージ', 0, 1), l=('lambda', 'Lambda', '部品とコード', 0, 2), i=('inspector', 'Inspector', '新しい CVE で再評価', 1, 1), c=('ci-list', 'CIS スキャン', '毎週', 1, 0), g=('config', 'Config ルール', '変更・24 時間ごと', 2, 0), p=('config', 'パック', 'ルールのまとめ', 2, 2), s=('ci-search', '点数', '届くか・悪用されるか', 2, 1), h=('securityhub', 'Security Hub', '重ねて優先順位', 3, 1), t=('ci-chat', '担当のチーム', '期限つき', 4, 1), f=('ssm', '修復', '', 4, 0), x=('ci-file', '例外', '期限と理由', 3, 2)),
  edges=[('e', 'i', None, ''), ('r', 'i', 1, ''), ('l', 'i', None, ''), ('e', 'c', None, ''), ('i', 's', 2, ''), ('g', 'h', 3, ''), ('s', 'h', None, ''), ('p', 'h', None, ''), ('h', 't', 4, ''), ('t', 'f', 5, ''), ('h', 'x', None, '')],
  steps=['EC2・イメージ・Lambda を、自動で見つけて調べます。予定は要りません。', '新しい脆弱性が公開されると、もう一度評価します。外から届くかも、点数に入ります。', '設定は、変わったときと、決めた間隔で評価します。', '重なりを見て優先順位を決め、担当のチームに期限つきで渡します。', '直すと、検出は自動で閉じます。']),
 code=dict(title='|変更のとき・定期|の 2 つで評価する', sec='AWS CloudFormation ・ Config と Inspector', cap='公開した SSH と、キーの古さを調べ、重大な弱点を知らせるもの', lang='yaml',
  src='''NoOpenSsh:
  Type: AWS::Config::ConfigRule
  Properties:
    ConfigRuleName: no-open-ssh
    Scope: { ComplianceResourceTypes: [ AWS::EC2::SecurityGroup ] }
    Source: { Owner: AWS, SourceIdentifier: INCOMING_SSH_DISABLED }
OldKeys:
  Type: AWS::Config::ConfigRule
  Properties:
    ConfigRuleName: old-access-keys
    InputParameters: { maxAccessKeyAge: "90" }
    MaximumExecutionFrequency: TwentyFour_Hours
    Source: { Owner: AWS, SourceIdentifier: ACCESS_KEYS_ROTATED }
CriticalCve:
  Type: AWS::Events::Rule
  Properties:
    EventPattern:
      source: [ aws.inspector2 ]
      detail-type: [ Inspector2 Finding ]
      detail: { severity: [ CRITICAL ], status: [ ACTIVE ] }
    Targets: [ { Id: ticket, Arn: !Ref TicketTopic } ]''', marks=[(5, 'Scope', 'セキュリティグループが変わったときに、評価します。'), (12, 'TwentyFour', '時間で変わる物は、決めた間隔で評価します。'), (18, 'inspector2', '今の Inspector のイベントです。以前の Classic とは、発生元の名前が違います。')]),
 table=dict(title='見つけるサービスを、|弱点の種類|で選ぶ', cols=['弱点の種類', 'サービス', '例'], rows=[('ソフトウェアの脆弱性', 'Amazon Inspector', '古い OpenSSL'), ('設定の違反', 'AWS Config ルール', 'SSH を全体に公開'), ('怪しい動き', 'Amazon GuardDuty', '漏れたキーの利用'), ('機密データの場所', 'Amazon Macie', 'S3 の中の番号'), ('外への共有', 'IAM Access Analyzer', '別のアカウントに公開')], hi=0),
 quiz=[('EC2・ECR のイメージ・Lambda 関数の、既知の脆弱性を、続けて自動で調べたい。新しい CVE が公開されたら、もう一度評価する。予定の管理はしたくない。どうするか。',
  [('Amazon Inspector を、委任管理者から組織全体で有効にする', '対象を自動で見つけ、新しい CVE でも評価し直します。'), ('AWS Config のルールを、毎日動かす', '設定の評価で、CVE は調べません。'), ('GuardDuty を有効にする', '怪しい動きを見つけるものです。'), ('ECR の基本スキャンだけを使う', 'イメージだけで、続けての評価もしません。')]),
  ('Config のカスタムルール（Lambda）が、変更のたびに動くはずなのに、セキュリティグループを変えても評価されない。ルールの対象は AWS::EC2::SecurityGroup である。レコーダーは、S3 バケットだけを記録している。どうするか。',
  [('レコーダーの記録の対象に、セキュリティグループを加える', '変更で動くルールは、記録された変更で始まります。'), ('Lambda のメモリを増やす', '関数は、まだ呼ばれていません。'), ('Security Hub を有効にする', '記録の対象は、変わりません。'), ('ルールを、別のリージョンに作る', '変えたリージョンで、記録と評価が要ります。')])])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', 'アラーム・異常検出・ダッシュボード'), ('xray', 'AWS X-Ray', '1 つの要求を、サービスをまたいで追う'), ('quick', 'Amazon Quick Sight', '業務のデータの画面'), ('flink', 'Managed Service for Apache Flink', '流れを、時間の窓で集計'), ('athena', 'Amazon Athena', 'S3 の記録を、SQL で調べる'), ('cloudtrail', 'AWS CloudTrail', 'だれが、いつ、何をしたか'), ('inspector', 'Amazon Inspector', '脆弱性を、続けて調べる'), ('config', 'AWS Config', '設定の記録と、ルールでの評価')]
SOURCES = [D + x for x in ('AmazonCloudWatch/latest/monitoring/alarm-evaluation.html|CloudWatch：アラームの評価', 'AmazonCloudWatch/latest/monitoring/Create_Composite_Alarm.html|CloudWatch：複合アラーム', 'AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html|CloudWatch：異常検出', 'AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html|CloudWatch：アカウントをまたぐ可観測性', 'xray/latest/devguide/xray-sdk-migration.html|X-Ray：OpenTelemetry への移行', 'xray/latest/devguide/xray-services-lambda.html|X-Ray：Lambda との連携', 'managed-flink/latest/java/what-is.html|Managed Service for Apache Flink', 'athena/latest/ug/cloudtrail-logs.html|Athena：CloudTrail のログ', 'inspector/latest/user/what-is-inspector.html|Amazon Inspector', 'config/latest/developerguide/evaluate-config-rules.html|AWS Config：ルールの評価')]
