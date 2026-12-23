# -*- coding: utf-8 -*-
"""DOP-C02 分野4 その2（タスク 4.2：問題を見つけるための監視と分析）の原稿。"""
META = dict(gl_per=10,
 id='dop-4b',
 task='4.2',
 title='監視と分析',
 part_title='分野4 その2',
 task_ja='ログとメトリクスを監査・監視・分析し、問題を見つける',
 hero=('鳴ったら動く、', 'アラームだけにする'),
 hero_sub='CloudWatch アラーム・CloudWatch ダッシュボード・AWS X-Ray・Amazon Kinesis Data Streams・Amazon Athena・AWS CloudTrail・Amazon Inspector・AWS Config',
 intro='メトリクスとログは集まりました。しかし、オンコール担当者には 1 日 340 件の通知が届き、注文の失敗を見逃しました。問題を早く検出する方法を、7 つのケースで学びます。',
 how_title='監視と分析は、|検出 → 特定 → 調査|の順に設計する',
 how=[('1. 検出', 'blue', 'cloudwatch:CloudWatch アラーム|利用者への影響 -> cloudwatch:CloudWatch 異常検出|時間帯ごとの予測', ['利用者への影響が続いたときだけ、通知します。', '関連するアラームは、1 つの通知にまとめます。', '時間帯で変わる数は、異常検出で判定します。']), ('2. 特定', 'purple', 'cloudwatch:ダッシュボード|全体から詳細へ -> xray:AWS X-Ray|リクエストを追跡', ['全体の指標から、サービス別の画面に進みます。', '遅いサービスは、X-Ray のトレースで特定します。', 'ストリームは、時間のウィンドウで集計します。']), ('3. 調査', 'green', 'athena:Amazon Athena|証跡を SQL で検索 -> inspector:Amazon Inspector|脆弱性を評価', ['過去の API の操作は、Athena で検索します。', '脆弱性は、Inspector で継続的にスキャンします。', '設定の違反は、Config ルールで評価します。'])],
 goal='通知を 1 日 340 件から 6 件に減らした構成',
 back='7 つの間違いを直した構成',
 closing=('利用者への影響を通知し、', '原因はトレースで特定する'),
 rules=[('利用者への影響が続いたときだけ通知する', 'CPU 使用率などは、ダッシュボードで調べる'), ('時間帯で変わる数は、異常検出で判定する', '固定のしきい値では、昼の半減を見逃す'), ('調べる内容で、サービスを選ぶ', '遅延は X-Ray、API の操作は CloudTrail')],
 next='次は「分野4 その3・監視からの自動化」（タスク 4.3）',
 terms={'M/N': '直近の N 個の評価期間のうち、M 個のデータポイントがしきい値を超えたら、ALARM にする設定', 'しきい値': 'アラームの状態を ALARM に変える、境目の値', 'p99': '値を小さい順に並べたときの、99% の位置の値。遅い 1% のリクエストを見落とさないために使う', 'アラームミュートルール': '決めた時間帯だけ、アラームのアクションを止める CloudWatch の設定。評価は続く', 'アクションサプレッサー': '指定したアラームが ALARM の間、複合アラームのアクションを止める設定', '予測の範囲': '異常検出が、過去のメトリクスから計算した、正常と見なす値の上限と下限', 'SLO': 'サービスレベル目標。「成功率 99.9%」のように、利用者への品質を数値で決めた目標', 'バーンレート': 'SLO で許される失敗の量を、消費する速さ', '注釈': 'ダッシュボードのグラフに、デプロイの時刻やしきい値の線を表示する設定', '行レベルセキュリティ': '見る人ごとに、データセットの表示する行を制限する Quick Sight の機能', 'サイドカー': '同じ ECS タスクの中で、アプリのコンテナを補助するコンテナ', 'タスクロール': 'ECS のタスクの中のアプリが、AWS の API を呼び出すときに使う IAM ロール', 'フルスキャン': 'テーブルのすべての項目を読み取ってから、条件に合う項目を返す処理。DynamoDB では Scan', 'パーティションキー': 'データの保存先を決める値。Kinesis Data Streams では、同じ値のレコードが同じシャードに入る', 'ウィンドウ': 'ストリームのレコードを、時間の範囲で区切って集計する単位', 'ウォーターマーク': 'Flink で、どの時刻までのレコードが届いたと見なすかを示す値。遅れて届くレコードを待つ長さを決める', 'CIS ベンチマーク': 'OS などを安全に設定するために、CIS（Center for Internet Security）が公開する基準', '評価テンプレート': '提供を終了した Inspector Classic で、対象・ルールパッケージ・実行時間を決めた設定', 'ハイブリッドスキャンモード': 'SSM エージェントを使う方式と、エージェントレスの方式を、自動で切り替える Inspector の設定', '変更トリガー': '設定レコーダーが変更を記録したときに、Config ルールの評価を始める方式', 'ワークスペース': 'Amazon Managed Grafana で、ダッシュボードとユーザーの権限を管理する単位', 'データソース': 'Quick Sight で分析するデータの接続先。S3・Athena・Redshift など', 'インスタンスクラス': 'RDS の DB インスタンスの、vCPU とメモリの大きさを決める種類', '監査の担当': 'みなと商店で、操作の記録と設定の基準を確認する部門の担当者'},
 d_how='''章 タスク 4.2 で問われるのは、アラーム、ダッシュボード、分散トレース、ストリームの分析、ログの検索、脆弱性と設定の評価の使い分けです。
章 共通する考え方は「通知するのは利用者への影響だけ」「原因は、ダッシュボード・トレース・ログで調べる」です。
読 左の列で問題を検出し、中央の列で原因のサービスを特定し、右の列で過去の操作と脆弱性を調べます。''',
 d_task='''章 標準メトリクスとカスタムメトリクスにアラームを関連付け、複合アラームと異常検出で誤報と見逃しを減らします。
章 CloudWatch ダッシュボードと X-Ray で原因を特定し、Amazon Managed Service for Apache Flink で操作のストリームを分析します。
章 Athena で証跡を検索し、Amazon Inspector と AWS Config ルールで、脆弱性と設定の違反を評価します。
読 ケース 1・2 がアラーム、ケース 3・4 が原因の特定、ケース 5 がストリームの分析、ケース 6・7 が証跡・脆弱性・設定の調査です。''',
 goal_g='''
 o=users:オンコール担当者 | s=sns:Amazon SNS／1 日 6 件の通知 | a=cloudwatch:CloudWatch 複合アラーム／影響と異常検出#1,2 | d=cloudwatch:CloudWatch ダッシュボード／全体から詳細へ#3 | .
 . | e=ecs:Amazon ECS／注文と在庫の API | x=xray:AWS X-Ray／分散トレース#4 | r=config:Config ルール／設定の評価#7 | .
 . | f=flink:Managed Service for Apache Flink／1 分の集計#5 | k=kinesis:Kinesis Data Streams／画面の操作#5 | m=ec2:Amazon EC2／通販の Web など | i=inspector:Amazon Inspector／脆弱性の評価#7
 . | t=cloudtrail:AWS CloudTrail／組織の証跡#6 | b@2.5=s3:Amazon S3／1 年分のログ | . | q=athena:Amazon Athena／証跡の検索#6
 [acct 運用アカウント] s a d [acct 本番アカウント] e x k f r m [acct 管理アカウント] t [acct ログアーカイブアカウント] b [acct 監査アカウント] i q
 a>s; s>o; a>d; e>x; e>a; m>k; k>f; m>r; m>i; t>b; b>q''',
 d_goal='''章 通知は、利用者への影響と注文の減少だけです。原因を調べる情報は、ダッシュボード・トレース・ログに分けました。
章 運用アカウントは、本番アカウントのメトリクスとログを、コピーせずに参照します。監査アカウントは、証跡と脆弱性を調べます。
読 上の段が通知とダッシュボード、中央の 2 段が本番アカウントのトレース・ストリームの分析・設定の評価です。
読 下の段は、組織の証跡を S3 に保存し、監査アカウントの Athena で検索する流れです。''',
 names={'CloudWatch Logs 異常検出': ('ロググループのログのパターンを学習し、初めて現れたログや急に増えたログを検出する機能', 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/LogsAnomalyDetection.html'), 'AWS Quick Sight': ('S3・Athena・Redshift などのデータを、分析用のダッシュボードで表示する BI の機能（旧 Amazon Quick Sight）', 'https://docs.aws.amazon.com/quick/latest/userguide/what-is.html')},
 no=('環境', '分類', 'バージョン', 'コンプライアンス', '予測', 'URL'))
CASES = [
dict(skill='4.2.2 4.2.K2',
 t='|CloudWatch 複合アラーム|で、利用者への影響だけを通知する',
 wrong='すべてのメトリクスで通知する',
 right='複合アラームで影響だけを通知する',
 need='対応が必要な通知だけを、オンコール担当者に届けたい',
 cmp='''
 e=ecs:注文の API | a-=cloudwatch:CloudWatch アラーム／820 個 & c+=cloudwatch:CloudWatch 複合アラーム／注文の異常 | s=sns:通知 | u=users:オンコール担当者
 r=ec2:CPU 使用率 | d+=cloudwatch:CloudWatch ダッシュボード／原因の調査 | . | .
 - e>a; r>a; a>s; s>u bad 340 件
 + e>c; c>s; s>u 6 件; r>d''',
 prob='CPU 使用率が 1 分だけ上がっても通知され、1 日 340 件に埋もれて、オンコール担当者が本物の注文の失敗を 41 分見逃した',
 key='「誤報を減らす」「関連するアラームを 1 つの通知にまとめる」→ M/N のデータポイントの設定と、複合アラーム',
 kw=('毎週の計画メンテナンスの時間だけ、通知を止めたい', 'アラームミュートルール', '評価は続け、アクションだけを止める。cron で指定'),
 d='''場 メトリクスとログが集まったので、担当者はすべてのメトリクスにアラームを作成しました。合計は 820 個です。
場 CPU 使用率の 1 分の上昇でも通知され、1 つの障害で 47 件届く日もあります。担当者は通知を読まなくなり、注文の失敗を見逃しました。
し アラームは、直近の N 個の評価期間のうち、M 個のデータポイントがしきい値を超えると ALARM になります。「3 分のうち 2 分」なら、1 分だけの上昇では通知しません。
し 複合アラームは、100 個までのアラームの状態を AND・OR・NOT で組み合わせます。SNS への通知は、複合アラームだけに設定します。
ほ しきい値を高くするだけの方法は、通知の数は減りますが、本物の障害の検出も遅れます。
試 「デプロイ中のアラームが ALARM の間は通知しない」→ 複合アラームのアクションサプレッサー（ActionsSuppressor）です。''',
 fig=dict(title='|利用者への影響|を通知し、原因はダッシュボードで調べる', g='''
 e=ecs:Amazon ECS／注文の API | p=cloudwatch:CloudWatch アラーム／失敗率 1% 超 | c=cloudwatch:CloudWatch 複合アラーム／注文の異常 | s=sns:Amazon SNS／通知のトピック | u=users:オンコール担当者
 b=alb:Application Load Balancer／応答時間 p99 | q=cloudwatch:CloudWatch アラーム／1 秒超 | . | . | .
 r=rds:Amazon RDS／在庫管理の DB | . | d=cloudwatch:CloudWatch ダッシュボード／原因の調査 | . | .
 [region] * -u
 e>p 1; b>q 2; p>c 3; q>c; c>s 4; s>u; r>d 5''', steps=['カスタムメトリクスから、注文の失敗率を計算します。3 分のうち 2 分で 1% を超えると ALARM になります。', 'ALB の応答時間は標準メトリクスです。平均ではなく p99 で評価します。', '複合アラームが 2 つの状態を OR で評価し、1 つの障害を 1 件の通知にまとめます。', '複合アラームだけが SNS に通知します。説明の欄に、最初に行うランブックの URL を書きます。', 'RDS のディスクの待ちなど、原因を調べるためのメトリクスは、通知せずにダッシュボードに表示します。'], d='''し 高解像度（StorageResolution が 1）のカスタムメトリクスでは、アラームの期間に 10・20・30 秒も選べます。標準の解像度では 60 秒以上です。
し データがない期間の扱いは TreatMissingData で決めます。エラーの数は notBreaching、止まると困る処理の数は breaching にします。
ほ メトリクス計算式（Metric Math）は、複数のメトリクスの「値」を計算します。複合アラームは、アラームの「状態」を組み合わせます。
試 「標準メトリクスにない業務の数値で通知したい」→ PutMetricData か埋め込みメトリクスフォーマット（EMF）で送り、アラームを関連付けます。
注 元のアラームに SNS のアクションを残すと、複合アラームを作っても通知の数は減りません。'''),
 code=dict(title='注文の|失敗率のアラームと複合アラーム|を定義する', sec='CloudFormation ・ CloudWatch', cap='失敗率を計算するアラームと、通知を 1 つにまとめる複合アラームのテンプレート', lang='yaml', src='''OrderFailureRate:
  Type: AWS::CloudWatch::Alarm
  Properties:
    AlarmName: order-failure-rate
    EvaluationPeriods: 3
    DatapointsToAlarm: 2
    Threshold: 1
    ComparisonOperator: GreaterThanThreshold
    TreatMissingData: notBreaching
    Metrics:
      - { Id: rate, Expression: "100 * ng / (ok + ng)" }
      - { Id: ok, ReturnData: false, MetricStat: { Stat: Sum, Period: 60,
          Metric: { Namespace: Minato/Order, MetricName: Placed } } }
      - { Id: ng, ReturnData: false, MetricStat: { Stat: Sum, Period: 60,
          Metric: { Namespace: Minato/Order, MetricName: Failed } } }
OrderImpact:
  Type: AWS::CloudWatch::CompositeAlarm
  DependsOn: [ OrderFailureRate, OrderLatency ]
  Properties:
    AlarmRule: ALARM("order-failure-rate") OR ALARM("order-p99")
    AlarmActions: [ !Ref OnCallTopic ]
''', marks=[(6, 'DatapointsToAlarm', '直近の 3 分のうち 2 分で、しきい値を超えたら ALARM にします。'), (11, 'Expression', '件数ではなく割合で評価します。注文の多い昼も少ない夜も、同じ基準になります。'), (20, 'AlarmRule', '2 つのアラームの状態を組み合わせます。通知するのは、このアラームだけです。')], d='''し メトリクス計算式のアラームでは、評価する式を 1 つだけにし、元のメトリクスには ReturnData: false を付けます。
し AlarmRule は、元のアラームを名前か ARN で指定します。テンプレートでは DependsOn を付け、元のアラームを先に作成します。
ほ 「直近の 3 分のうち 3 分」にすると誤報はさらに減りますが、断続的に起きる失敗を検出できません。
注 Placed は成功した注文の数、Failed は失敗した注文の数です。OrderLatency の定義とディメンションは省略しています。'''),
 table=dict(title='|サービスごと|に、アラームで使う標準メトリクスを選ぶ', cols=['サービス', '標準メトリクス', '分かること'], rows=[('ALB', 'HTTPCode_Target_5XX_Count・TargetResponseTime', 'ターゲットのエラーと応答時間'), ('Amazon RDS', 'DiskQueueDepth・FreeStorageSpace', 'ディスクの待ちと空き容量'), ('AWS Lambda', 'Errors・Throttles・ConcurrentExecutions', 'エラーとスロットリング'), ('Amazon SQS', 'ApproximateAgeOfOldestMessage', 'キューの処理の遅れ'), ('Amazon EC2', 'CPUUtilization・StatusCheckFailed', 'CPU の負荷とインスタンスの異常')], hi=0, d='''し HTTPCode_Target_5XX_Count は、ターゲット（アプリ）が返したエラーです。HTTPCode_ELB_5XX_Count は、ALB が返したエラーです。
し DiskQueueDepth は、ディスクの読み書きを待つリクエストの数です。増え続けるときは、ストレージの IOPS かスループットの不足を疑います。
ほ SQS の ApproximateNumberOfMessagesVisible は、待っている件数です。どれだけ遅れているかは、最も古いメッセージの経過時間で分かります。
注 EC2 のメモリとディスクの使用率は、標準メトリクスにありません。CloudWatch エージェントで送ります。'''),
 quiz=[('EC2 の CPU 使用率が 80% を超え、かつ ALB の応答時間が 2 秒を超えたときだけ、オンコール担当者に通知したい。CPU 使用率だけが高いときは、通知しない。最も少ない運用の負担で実現するには、どうするか。', [('2 つのアラームを作り、両方が ALARM のときに ALARM になる複合アラームから、SNS に通知する', 'AND の条件で状態を組み合わせ、1 件の通知にまとめられます。'), ('2 つのアラームから、同じ SNS トピックに通知する', 'トピックを同じにしても、CPU 使用率だけが高いときに通知されます。'), ('CPU 使用率のアラームを、M/N の設定で 3 分のうち 3 分に変更する', '一時的な上昇は除けますが、応答時間の条件が入っていません。'), ('アラームの状態の変化を EventBridge で受け、Lambda 関数でもう一方の状態を確認して通知する', '実現できますが、関数の開発と保守が必要です。複合アラームなら設定だけで済みます。')], '複数のアラームの条件は、複合アラームで組み合わせます。'), ('Amazon RDS の応答が、夕方だけ遅い。CPU 使用率は 30%、接続の数はふだんと同じである。DiskQueueDepth は、通常の 2 から 60 に上がっている。最も考えられる原因はどれか。', [('ストレージの IOPS かスループットが足りず、読み書きが待たされている', 'ディスクの待ちが増え、CPU には余裕があるので、ストレージが原因です。'), ('インスタンスクラスの vCPU が足りず、クエリの処理が待たされている', 'CPU 使用率は 30% で、余裕があります。'), ('max_connections の上限に達し、新しい接続を受け付けられない', '接続の数はふだんと同じです。上限に達すると、遅延ではなく接続のエラーになります。'), ('マルチ AZ のフェイルオーバーが起き、接続先が切り替わっている', 'フェイルオーバーは短い中断です。毎日夕方だけディスクの待ちが増える説明になりません。')], 'DiskQueueDepth の増加は、ストレージの性能の不足を示します。')]),

dict(skill='4.2.K1',
 t='|CloudWatch 異常検出|で、時間帯で変わる注文の減少を検出する',
 wrong='固定のしきい値で注文の数を判定する',
 right='異常検出で時間帯ごとに判定する',
 need='時間帯や曜日で変わる注文の数から、ふだんと違う減少を検出したい',
 cmp='''
 m=cloudwatch:Amazon CloudWatch／1 分の注文の数 | a-=cloudwatch:CloudWatch アラーム／40 件未満で通知 & b+=cloudwatch:CloudWatch 異常検出／予測の下限未満で通知 | s=sns:通知 | u=users:オンコール担当者
 e=ecs:注文の API | . | . | .
 - e>m; m>a; a>s x; s>u
 + e>m; m>b; b>s; s>u 5 分''',
 prob='昼の注文が 1 分 160 件から 80 件に半減したが、固定のしきい値の 40 件を下回らず、アプリの不具合に 3 時間気付かなかった',
 key='「時間帯や曜日で変わる」「しきい値を決めにくい」→ CloudWatch 異常検出（上限・下限・両方から選ぶ）',
 kw=('ログに初めて現れたエラーを、パターンを書かずに検出したい', 'CloudWatch Logs の異常検出', 'メトリクスの異常検出とは別の機能'),
 d='''場 通知は 1 日 6 件に減りました。ところが、昼の注文が半分に減った日、アラームは OK のままでした。
場 スマートフォンのアプリの不具合で、注文のボタンが動かなかったのです。リクエストが届かないので、失敗率も上がりません。しきい値の 40 件は、深夜の注文に合わせた値でした。
し 異常検出は、最大 2 週間のメトリクスで学習し、時間・曜日ごとの変動を含めた予測の範囲を計算します。範囲の外の値を、異常と判定します。
し 注文の数は、減ったときだけが問題です。比較演算子に LessThanLowerThreshold を選び、下限だけを使います。
ほ ディスクの空き容量のように限界が決まっている値は、固定のしきい値が向きます。
試 「しきい値を時間帯ごとに保守したくない」→ 異常検出です。24 個のアラームや Lambda 関数による計算は、運用の負担が増えます。''',
 fig=dict(title='注文の数を、|時間帯ごとの予測の範囲|と比べる', g='''
 e=ecs:Amazon ECS／注文の API | m=cloudwatch:Amazon CloudWatch／1 分の注文の数 | b=cloudwatch:CloudWatch 異常検出／予測の範囲を計算 | a=cloudwatch:CloudWatch アラーム／下限を下回る | .
 . | . | x=tag:学習から除く期間／年末のセール | s=sns:Amazon SNS／通知のトピック | u=users:オンコール担当者
 l=logs:CloudWatch Logs／注文のログ | p=cloudwatch:CloudWatch Logs 異常検出／新しいパターン | . | . | .
 [region] * -u
 e>m 1; m>b 2; x>b dash; b>a 3; a>s 4; s>u; e>l; l>p 5''', steps=['注文の API が、注文の数を 1 分ごとにカスタムメトリクスとして送ります。', '異常検出が、時間帯と曜日の変動を学習します。年末のセールの期間は、学習から除きます。', 'アラームが、注文の数を予測の範囲の下限と比べます。', '5 分のうち 3 分で下限を下回ると、SNS がオンコール担当者に通知します。', 'ログの異常検出は、初めて現れたパターンや、急に増えたパターンを検出します。'], d='''し 学習から除く期間は ExcludedTimeRanges で指定します。セール・障害・大きなデプロイの期間を除くと、予測の範囲が不自然に広がりません。
し メトリクスの傾向が変わったときの追従の速さは、AdaptationSpeed（FAST・NORMAL・SLOW）で選べます。既定は NORMAL です。
ほ CloudWatch Logs の異常検出は、ロググループごとに設定します。フィルターのパターンを書かなくても、いつもと違うログが分かります。
試 「異常検出のアラームで Auto Scaling を動かしたい」→ できません。異常検出のアラームには、Auto Scaling のアクションを設定できません。'''),
 code=dict(title='注文の数に、|予測の範囲のアラーム|を作成する', sec='AWS CLI ・ CloudWatch', cap='注文の数が予測の範囲の下限を下回ったら、通知するアラームを作成するコマンド', lang='bash', src='''aws cloudwatch put-metric-alarm \\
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
     "Expression": "ANOMALY_DETECTION_BAND(m1, 3)" } ]' ''', marks=[(3, 'LessThanLowerThreshold', '予測の範囲の下限を下回ったときだけ、ALARM にします。増えたときは通知しません。'), (6, 'breaching', 'データが届かない期間も、異常として扱います。注文の停止を見逃しません。'), (15, 'ANOMALY_DETECTION_BAND', '2 つ目の値の 3 が、範囲の幅です。大きくすると、通知は減ります。')], d='''し threshold-metric-id に、予測の範囲を計算する式の ID を指定します。固定のしきい値（--threshold）は書きません。
し 範囲の幅は、標準偏差の何倍かを表す数です。誤報が多ければ大きくし、検出が遅ければ小さくします。
ほ 異常検出は、メトリクス計算式の結果にも使えます。失敗率のように、計算した値の変動も学習できます。
注 CloudWatch は、ディメンションが違う値を自動で合計しません。注文の全体の数を判定するために、Env だけを付けた `Placed` も送信しておきます。
注 モデルは、メトリクスと統計の組ごとに作られます。Sum で学習したモデルは、Average のアラームには使えません。'''),
 table=dict(title='しきい値の決め方を、|メトリクスの性質|で選ぶ', cols=['メトリクスの性質', '決め方', '例'], rows=[('限界の値が決まっている', '固定のしきい値', 'ディスクの空き容量 10%'), ('時間帯や曜日で変わる', 'CloudWatch 異常検出', '注文の数・リクエストの数'), ('品質の目標がある', 'Application Signals の SLO', '成功率 99.9% のバーンレート'), ('ログのパターンが変わる', 'CloudWatch Logs の異常検出', '初めて現れたエラー'), ('AWS の利用料金が変わる', 'AWS コスト異常検出', '急に増えたサービスの料金')], hi=1, d='''し バーンレートのアラームは、SLO で許される失敗の量を、どれだけ速く消費しているかで通知します。短い急な失敗と、長く続く小さな失敗の両方を検出できます。
ほ AWS Budgets は、決めた予算を超えたときに通知します。コスト異常検出は、予算を決めなくても、ふだんと違う増え方を検出します。
試 「Auto Scaling を需要の予測で先に増やしたい」は、異常検出ではなく予測スケーリングです。名前が似ているので、目的で区別します。
注 新しいサービスは学習するデータが少なく、最初の数日は予測の範囲が安定しません。固定のしきい値と併用します。'''),
 quiz=[('Web サイトのリクエストの数は、平日の昼に多く、夜と週末に少ない。ふだんと違う減少を自動で検出し、通知したい。しきい値を時間帯ごとに保守する負担は避けたい。どうするか。', [('CloudWatch 異常検出のアラームを作り、予測の範囲の下限を下回ったら通知する', '時間帯と曜日の変動を学習し、しきい値に当たる範囲を自動で更新します。'), ('CloudWatch アラームの固定のしきい値を、夜間の最小の値に設定する', '昼に半減しても夜間の最小の値を下回らないので、検出できません。'), ('時間帯ごとのアラームを作り、アラームミュートルールで切り替える', '実現はできますが、時間帯ごとのしきい値の保守が残ります。'), ('Application Signals で、可用性の SLO を作成する', '成功したリクエストの割合を評価します。リクエストの数の減少は検出できません。')], '周期的に変わるメトリクスは、異常検出で判定します。'), ('CloudWatch 異常検出の予測の範囲が、先週から急に広くなり、本物の異常で通知されなくなった。先週は年に 1 度のセールで、リクエストが 10 倍だった。どうするか。', [('セールの期間を、異常検出の学習から除く', '特別な期間の値を除いて学習し直すので、予測の範囲が通常の幅に戻ります。'), ('ANOMALY_DETECTION_BAND の幅の値を大きくする', '範囲がさらに広がり、異常を検出しにくくなります。'), ('アラームの DatapointsToAlarm を増やす', '通知までに必要な期間の数が増えるだけです。予測の範囲は広いままです。'), ('メトリクスの StorageResolution を 1 に変更する', '1 秒単位で保存する設定です。学習したセールの値は残ります。')], 'セールや障害の期間は、ExcludedTimeRanges で学習から除きます。')]),

dict(skill='4.2.1',
 t='|CloudWatch ダッシュボード|を、全体から詳細の順に設計する',
 wrong='140 個のグラフを 1 画面に並べる',
 right='全体から詳細へ進む画面に分ける',
 need='オンコール担当者が、原因のサービスを数分で特定できるようにしたい',
 cmp='''
 u=users:オンコール担当者 | a-=cloudwatch:CloudWatch ダッシュボード／140 個のグラフ & b+=cloudwatch:CloudWatch ダッシュボード／全体の 4 指標 | c+=cloudwatch:CloudWatch ダッシュボード／サービス別
 . | . | l=cloudwatch:CloudWatch Logs Insights／ログの検索
 - u>a; a>l bad 25 分
 + u>b; b>c; c>l 3 分''',
 prob='1 つの画面に 140 個のグラフが並び、注文が減ったと分かっても、原因のサービスを特定するまでに 25 分かかっていた',
 key='「運用のメトリクスを 1 つの画面に」→ CloudWatch ダッシュボード。「業務のデータを分析する画面」→ AWS Quick Sight',
 kw=('複数のアカウントのメトリクスとログを、コピーせずに参照したい', 'クロスアカウントオブザーバビリティ', '同じリージョンのアカウントを、リンクで接続する'),
 d='''場 注文の減少には、5 分で気付けるようになりました。ところが、担当者は通知を受けた後で時間がかかっています。
場 ダッシュボードには、65 のアカウントから集めた 140 個のグラフがあります。作った人には分かりますが、夜間に対応する担当者は、どのグラフから見るかを判断できません。
し 1 枚目は、注文の数・失敗率・応答時間・処理量の 4 指標だけです。異常のある指標から、サービス別の画面へリンクで移動します。
し サービス別の画面は、どのサービスも同じ並びにします。担当外のサービスでも、同じ順番で調べられます。
ほ Amazon Managed Grafana は、CloudWatch のほかに Prometheus や外部の製品のデータも 1 つの画面に表示するときに選びます。
試 「コンソールに入れない関係者にも見せたい」→ CloudWatch ダッシュボードの共有です。''',
 fig=dict(title='|全体の指標 → サービス別 → ログ|の順に原因を特定する', g='''
 m=cloudwatch:Amazon CloudWatch／メトリクスとログ | a=cloudwatch:CloudWatch ダッシュボード／全体の 4 指標 | b=cloudwatch:CloudWatch ダッシュボード／サービス別 | l=cloudwatch:CloudWatch Logs Insights／同じ時間帯のログ | u=users:オンコール担当者
 . | . | . | . | .
 z=s3:Amazon S3／注文と返品 | t=athena:Amazon Athena／1 時間ごとの集計 | q=quick:AWS Quick Sight／経営のダッシュボード | . | k=users:経営の担当者
 [acct 65 のアカウント] m [acct 運用アカウント] a b l [acct 本番アカウント] z t q
 m>a 1 参照; a>b 2; b>l 3; l>u; z>t 4; t>q; q>k 5''', steps=['運用アカウントが、65 のアカウントのメトリクスとログを、コピーせずに参照します。', '全体の画面には 4 つの指標だけを表示し、異常のある指標からサービス別の画面へ移動します。', '同じ時間帯のまま Logs Insights に移動し、エラーのログを検索します。', '業務のデータは運用のメトリクスと分け、Athena で 1 時間ごとに集計します。', '経営の担当者は、AWS Quick Sight のダッシュボードで、売上と返品を確認します。'], d='''し 運用アカウントをモニタリングアカウント、ほかをソースアカウントにします。モニタリングアカウント 1 つに、ソースアカウントを 100,000 まで接続できます。
し 組織全体を接続するときは、シンク（接続の受け口）に組織の ID を指定し、StackSets で各アカウントにリンクを作成します。
ほ クロスアカウントオブザーバビリティは、同じリージョンの中だけです。大阪リージョンも見るときは、クロスアカウントクロスリージョンのコンソールを使います。
試 「ログを別のアカウントにコピーして保存する」→ CloudWatch のログの一元化か、サブスクリプションフィルターです。
注 AWS Quick Sight は、旧 Amazon Quick Sight です。試験の問題文では、前の名前で出ることがあります。'''),
 code=dict(title='|変数と注釈|を付けたサービス別のダッシュボードを定義する', sec='JSON ・ CloudWatch ダッシュボード', cap='サービスを選ぶ変数と、デプロイの時刻の注釈を付けた、ダッシュボードの定義', lang='json', src='''{
 "variables": [ { "type": "property", "property": "ServiceName",
   "inputType": "select", "id": "svc", "label": "サービス",
   "values": [ {"value": "order"}, {"value": "stock"} ],
   "defaultValue": "order", "visible": true } ],
 "widgets": [
  { "type": "metric", "x": 0, "y": 0, "width": 12, "height": 6,
    "properties": { "title": "CPU 使用率", "period": 60,
      "region": "ap-northeast-1", "stat": "Average",
      "metrics": [ ["AWS/ECS", "CPUUtilization",
        "ClusterName", "shop", "ServiceName", "order",
        { "accountId": "111122223333" }] ],
      "annotations": { "vertical": [
        { "label": "デプロイ 212",
          "value": "2026-12-28T09:40:00Z" } ] } } },
  { "type": "log", "x": 12, "y": 0, "width": 12, "height": 6,
    "properties": { "title": "5xx のリクエスト",
      "region": "ap-northeast-1", "view": "table",
      "query": "SOURCE '/minato/prod/order' | filter status >= 500" } } ]
}
''', marks=[(2, 'variables', '画面の上でサービスを選べます。サービスの数だけ、ダッシュボードを作る必要がありません。'), (12, 'accountId', '別のアカウントのメトリクスを、同じグラフに表示します。'), (13, 'annotations', 'デプロイの時刻に縦の線を表示します。変更の直後に起きた異常かを判断できます。')], d='''し 注釈は、パイプラインの最後のステップで PutDashboard を実行して追加します。手作業で書くと、忘れたデプロイが残ります。
し 定義を CloudFormation の AWS::CloudWatch::Dashboard に書くと、変更をレビューでき、同じ画面を別のアカウントにも作成できます。
ほ メトリクスエクスプローラーは、タグでリソースを選んでグラフを作ります。増減する EC2 のように、ID を固定できないときに向きます。
注 ダッシュボードはグローバルなリソースですが、グラフのデータはリージョンごとです。ウィジェットに region を必ず書きます。'''),
 table=dict(title='可視化のサービスを、|見る人と知りたいこと|で選ぶ', cols=['見る人', '知りたいこと', 'サービス'], rows=[('オンコール担当者', '今、どのサービスが異常か', 'CloudWatch ダッシュボード'), ('開発チーム', '品質の目標を守れているか', 'Application Signals の SLO'), ('経営・業務の担当者', '売上や返品の傾向', 'AWS Quick Sight'), ('複数の監視製品を使うチーム', '外部のデータも含めた状態', 'Amazon Managed Grafana'), ('調査の担当者', 'ログの検索と集計', 'CloudWatch Logs Insights')], hi=0, d='''し Quick Sight の SPICE は、データを取り込んで高速に集計する、メモリ内のエンジンです。Athena に直接クエリを送る方法より、応答が速くなります。
し Quick Sight の行レベルセキュリティを使うと、店長に自分の店の行だけを表示できます。
ほ CloudWatch ダッシュボードにも表を表示できますが、見る人ごとに行を制限する機能はありません。
試 「S3・Athena・Redshift のデータを、業務の担当者が自分で分析する」→ Quick Sight、「メトリクスとログを 1 つの画面で見る」→ CloudWatch ダッシュボードです。'''),
 quiz=[('AWS Organizations の 65 アカウントで動くアプリの CloudWatch のメトリクスとログを、同じリージョンの運用アカウントの 1 つの画面で参照したい。データはコピーせず、追加のコストも抑えたい。どうするか。', [('クロスアカウントオブザーバビリティで、運用アカウントにほかのアカウントを接続する', 'データを元のアカウントに置いたまま、まとめて検索できます。'), ('CloudWatch のメトリクスストリームで、各アカウントから運用アカウントの S3 に送る', 'データのコピーが作られ、配信と保存の料金がかかります。'), ('CloudWatch Logs のサブスクリプションフィルターで、ログを運用アカウントに送る', 'ログのコピーが作られます。メトリクスは対象になりません。'), ('Config アグリゲータを、運用アカウントに作成する', '設定と評価の結果を集約します。メトリクスとログは含みません。')], '監視データをコピーせずに参照するときは、クロスアカウントオブザーバビリティです。'), ('S3 にある注文と返品のデータと、Amazon Redshift の会員のデータを組み合わせ、店長が自分で条件を変えて分析できる画面を作りたい。店長には、自分の店のデータだけを表示する。どうするか。', [('AWS Quick Sight でダッシュボードを作り、行レベルセキュリティを設定する', '複数のデータソースを組み合わせ、見る人ごとに表示する行を制限できます。'), ('CloudWatch ダッシュボードを作り、店長に共有する', 'メトリクスとログの画面です。店ごとに表示する行を制限できません。'), ('Amazon Managed Grafana のワークスペースを作り、店長に VIEWER の権限を付ける', '運用のデータの可視化に向くサービスです。VIEWER の権限では、行の単位で制限できません。'), ('Athena のクエリを保存し、店ごとのワークグループで実行する', '店長が SQL を実行する必要があり、分析用の画面になりません。')], '業務のデータの分析は Quick Sight、行の制限は行レベルセキュリティです。')]),

dict(skill='4.2.3',
 t='|AWS X-Ray|の分散トレースで、遅延の原因を特定する',
 wrong='サービスごとのログを別々に調べる',
 right='X-Ray で 1 つのリクエストを追跡する',
 need='複数のサービスを通るリクエストの、どこに時間がかかるかを特定したい',
 cmp='''
 g=apigw:在庫の確認 | f=lambda:受付 | e=ecs:在庫の API | d=dynamodb:在庫のテーブル
 . | w-=logs:CloudWatch Logs／サービスごと & x+=xray:AWS X-Ray／1 つのトレース | . | .
 - g>f; f>e; e>d; f>w bad; e>w bad
 + g>f; f>e; e>d; f>x; e>x''',
 prob='アプリの在庫の確認に 3.8 秒かかる原因を、5 つのチームが自分のログだけで 2 日調べたが、どこが遅いか分からなかった',
 key='「マイクロサービスのどこで遅延しているか」→ X-Ray のトレース。計装には OpenTelemetry（ADOT）を使う',
 kw=('トレースが、途中のサービスから先に続かない', 'トレースコンテキストのヘッダーを次のサービスに渡す', '送信の権限（IAM ロール）の不足も確認する'),
 d='''場 ダッシュボードで「在庫の確認が遅い」ことは、3 分で分かるようになりました。原因は、その先のサービスの中にあります。
場 スマートフォンのアプリの在庫の確認は、API Gateway・Lambda・ECS・DynamoDB を通ります。ログには共通の ID がなく、時刻だけでは突き合わせられません。
し トレースは、同じトレース ID を持つ記録の集まりです。サービスごとの記録がセグメント、その中の DB や API の呼び出しがサブセグメントです。
し サンプリングの既定のルールは、毎秒 1 件と、それを超えたリクエストの 5% です。全件を記録しないので、コストを抑えられます。
ほ CloudWatch Application Signals は、同じ計装のデータから、サービスごとの応答時間・エラー率と SLO を自動で表示します。
試 「どの API の操作を誰が行ったか」は CloudTrail です。X-Ray は、アプリの処理の時間とエラーを調べます。''',
 fig=dict(title='同じ|トレース ID|で、API Gateway から DynamoDB まで追跡する', g='''
 u=client:スマートフォンのアプリ／在庫の確認 | g=apigw:Amazon API Gateway／REST API | f=lambda:AWS Lambda／受付 | e=ecs:Amazon ECS／在庫の API | d=dynamodb:Amazon DynamoDB／在庫のテーブル
 . | . | . | o=otel:AWS Distro for OpenTelemetry／サイドカー | .
 v=users:開発チーム | . | x=xray:AWS X-Ray／トレースマップ | . | .
 [region] * -u -v
 u>g 1; g>f 2; f>e; e>d 4 bad 2.9 秒; g>x dash; f>x 3 dash; e>o; o>x dash; x>v 5''', steps=['API Gateway のステージでトレースを有効にすると、リクエストにトレース ID が付きます。', 'トレース ID は、HTTP ヘッダーで次のサービスに渡ります。', '各サービスが、処理の開始と終了の時刻を X-Ray に送ります。ECS は、サイドカーのコレクターから送ります。', '在庫の API は、DynamoDB のフルスキャンに 2.9 秒かかっていました。', '開発チームが、トレースマップで遅いサービスと呼び出しを特定します。'], d='''し 計装には OpenTelemetry を使います。X-Ray の SDK とデーモンはメンテナンスモードで、新しい機能は追加されません。
し SQS を通る処理では、トレース ID がメッセージのシステム属性 AWSTraceHeader に入り、受信側の Lambda 関数のトレースとリンクされます。
ほ ECS では、コレクターをサイドカーのほかに、共有のサービスとしても実行できます。タスクが多いときは、共有にするとコンテナの数が減ります。
試 「DynamoDB の Scan が遅い」→ 検索する属性をパーティションキーにした GSI を作り、Query に変更します。
注 トレースのデータの保存は 30 日です。長く残す調査の結果は、別に保存します。'''),
 code=dict(title='|API Gateway・Lambda・ECS|のトレースを有効にする', sec='AWS SAM ・ X-Ray と ADOT', cap='3 つのサービスのトレースを、X-Ray に送る SAM テンプレート', lang='yaml', src='''Globals:
  Api: { TracingEnabled: true }
  Function: { Tracing: Active }
Resources:
  StockFunction:
    Type: AWS::Serverless::Function
    Properties:
      Handler: app.handler
      Runtime: python3.14
      Layers: [ !Ref AdotLayerArn ]
      Environment: { Variables: {
        AWS_LAMBDA_EXEC_WRAPPER: /opt/otel-instrument } }
  StockTask:
    Type: AWS::ECS::TaskDefinition
    Properties:
      TaskRoleArn: !GetAtt XRayWriteRole.Arn
      ContainerDefinitions:
        - { Name: stock, Image: !Ref StockImage }
        - Name: adot
          Image: !Ref AdotImage
          Command: [ "--config=/etc/ecs/ecs-default-config.yaml" ]
''', marks=[(2, 'TracingEnabled', 'API Gateway のステージの設定です。アプリのコードは変更しません。'), (3, 'Active', '関数の実行を X-Ray に送ります。関数の中の呼び出しは、ADOT のレイヤーが計装します。'), (16, 'TaskRoleArn', 'コレクターが X-Ray に送るときのロールです。X-Ray への書き込みを許可します。')], d='''し AWS SAM で Tracing を Active にすると、関数の実行ロールに X-Ray への書き込みの権限が自動で付きます。
し アプリの OpenTelemetry は、既定で localhost の 4318 番ポート（OTLP/HTTP）に送ります。同じタスクのコレクターが受信します。
ほ Lambda のトレースのモードには PassThrough もあります。呼び出し元がサンプリングしたリクエストだけを記録します。
注 ネットワーク・CPU・メモリの設定と、API の定義は省略しています。'''),
 table=dict(title='トレースの設定を、|実行環境|ごとに確認する', cols=['実行環境', 'トレースの設定', '確認すること'], rows=[('API Gateway', 'ステージの X-Ray トレースを有効にする', 'REST API だけが対応'), ('AWS Lambda', 'アクティブトレースと ADOT のレイヤー', '実行ロールの権限'), ('Amazon ECS・Fargate', 'ADOT コレクターのサイドカー', 'タスクロールの権限'), ('Amazon EKS', 'CloudWatch Observability アドオン', 'Pod の IAM ロール'), ('Amazon EC2', 'CloudWatch エージェント', 'インスタンスプロファイル')], hi=2, d='''し CloudWatch エージェントは、OpenTelemetry と X-Ray の形式のトレースを受信し、X-Ray に送れます。メトリクスとログも、同じエージェントで集められます。
し サンプリングルールは、サービス名・URL のパス・HTTP メソッドごとに作れます。注文の API だけ割合を上げる設定ができます。
試 「HTTP API のリクエストのトレースがない」→ API Gateway の X-Ray は REST API だけです。後ろの Lambda 関数でトレースを有効にします。
注 Lambda の Duration が長くても、原因は呼び出し先にあることが多いです。関数のメモリを増やす前に、サブセグメントを確認します。'''),
 quiz=[('API Gateway（REST API）→ Lambda → DynamoDB のアプリで、一部のリクエストだけが遅い。どの処理に時間がかかっているかを、リクエストごとに調べたい。どうするか。', [('API のステージと関数でトレースを有効にし、関数の中の呼び出しを OpenTelemetry で計装して、X-Ray で確認する', 'サービスごとの処理の時間を、1 つのトレースで比較できます。'), ('Lambda の Duration の p99 を、CloudWatch ダッシュボードに表示する', '遅い実行があることは分かりますが、関数の中のどの呼び出しが遅いかは分かりません。'), ('CloudTrail で、DynamoDB のデータイベントを有効にする', '誰がどの項目を操作したかの記録です。処理の時間は分かりません。'), ('API Gateway のアクセスログに、統合の応答時間を出力する', 'API Gateway から見た合計の時間です。Lambda と DynamoDB の内訳は分かりません。')], 'リクエストごとの処理の内訳は、X-Ray のトレースで調べます。'), ('ECS on Fargate のサービスを OpenTelemetry で計装し、ADOT コレクターをサイドカーにした。X-Ray にトレースが表示されず、コレクターのログには AccessDenied が出ている。どうするか。', [('タスクロールに、xray:PutTraceSegments などの権限を付ける', 'タスクの中のコンテナが AWS の API を呼び出すときは、タスクロールを使います。'), ('タスク実行ロールに、xray:PutTraceSegments などの権限を付ける', 'イメージの取得とログの送信に使うロールです。コンテナの中の処理には使われません。'), ('X-Ray のサンプリングルールの割合を、100% にする', '記録するリクエストは増えますが、送信の権限がないので拒否されます。'), ('サブネットに、X-Ray のインターフェイスエンドポイントを作成する', '接続の経路の問題なら、タイムアウトになります。AccessDenied は権限の不足です。')], 'コンテナの中から AWS を呼び出す権限は、タスクロールに付けます。')]),

dict(skill='4.2.4',
 t='|Managed Service for Apache Flink|で、買い占めを検知する',
 wrong='S3 に保存し、1 時間ごとに集計する',
 right='Flink で 1 分のウィンドウを集計する',
 need='毎秒 4,000 件の操作の記録から、数十秒で不正な購入を検知したい',
 cmp='''
 w=asg:Auto Scaling グループ／通販の Web | h-=firehose:Amazon Data Firehose／配信 & k+=kinesis:Kinesis Data Streams／画面の操作 | s-=s3:Amazon S3／操作の記録 & f+=flink:Managed Service for Apache Flink／1 分のウィンドウ
 . | . | t-=athena:Amazon Athena／1 時間ごとに集計 & p+=kinesis:Kinesis Data Streams／20 秒で会員を出力
 - w>h; h>s; s>t bad 70 分後
 + w>k; k>f; f>p''',
 prob='福袋 3,000 個が、自動購入のプログラムに 4 分で買い占められたが、集計は 1 時間ごとで、分かったのは 70 分後だった',
 key='「ストリームを、時間のウィンドウで継続的に集計する」→ Kinesis Data Streams と Managed Service for Apache Flink',
 kw=('Kinesis Data Streams の読み取りの遅れを監視したい', 'IteratorAgeMilliseconds のアラーム', '増え続けるなら、処理の速さが足りない'),
 d='''場 在庫の確認は、Scan を Query に変更して速くなりました。次の問題は、年始の福袋の販売で起きました。
場 自動購入のプログラムが、同じ会員番号で 1 分に何十回もカートに入れていました。操作の記録は S3 にありましたが、集計は 1 時間に 1 回でした。
し Managed Service for Apache Flink は、Flink のアプリを AWS が管理する環境で実行します。集計の途中の状態を保持し、障害のときはチェックポイントから再開します。
し 10 秒ごとに直近の 1 分を集計し、遅れて届くレコードを 10 秒待ちます。そのため、上限を超えた会員は約 20 秒で分かります。
ほ Lambda のタンブリングウィンドウも集計できますが、最長 15 分で、シャードごとの集計です。ストリームの結合や、重なるウィンドウには Flink を選びます。
試 「決まった量か時間ごとに S3 へ保存するだけ」→ Data Firehose です。集計の処理は書きません。''',
 fig=dict(title='会員ごとの操作を|1 分のウィンドウ|で集計し、購入を制限する', g='''
 w=asg:Auto Scaling グループ／通販の Web | k=kinesis:Kinesis Data Streams／画面の操作 | f=flink:Managed Service for Apache Flink／会員ごとに集計 | o=kinesis:Kinesis Data Streams／上限を超えた会員 | l=lambda:AWS Lambda／制限の登録
 . | h=firehose:Amazon Data Firehose／操作の記録 | . | a=ecs:Amazon ECS／注文の API | d=dynamodb:Amazon DynamoDB／制限する会員
 . | s=s3:Amazon S3／全件の保存 | t=athena:Amazon Athena／判定の確認 | . | .
 [region] *
 w>k 1; k>f 2; f>o 3; o>l; l>d 4; a>d 照会; k>h 5; h>s; s>t''', steps=['通販の Web が、操作の記録を会員番号のパーティションキーで送ります。同じ会員の順番が保たれます。', 'Flink のアプリが、直近の 1 分にカートに入れた回数を、会員ごとに集計します。', '30 回を超えた会員だけを、次のストリームに送ります。', 'Lambda 関数が DynamoDB に会員番号を登録し、注文の API がその会員の購入数を制限します。', 'Data Firehose が全件を S3 に保存します。判定が正しかったかを、後で Athena で確認します。'], d='''し 1 シャードに書き込める量は、毎秒 1,000 件か 1 MB までです。毎秒 4,000 件には 4 シャード以上か、オンデマンドモードが必要です。
し 1 つのストリームを複数の処理で読むときは、拡張ファンアウトを使います。処理ごとに、1 シャードあたり毎秒 2 MB を専用で読み取れます。
ほ 注文の API が Flink の結果を直接待つ構成にすると、集計の遅れが注文の遅れになります。制限する会員を DynamoDB に保存し、処理を分けます。
注 パーティションキーが特定の値に偏ると、1 つのシャードに集中し、ProvisionedThroughputExceededException のエラーになります。'''),
 code=dict(title='|1 分のウィンドウとウォーターマーク|を Flink SQL で定義する', sec='Flink SQL ・ Managed Service for Apache Flink', cap='カートに入れた回数を会員ごとに集計し、30 回を超えた会員を出力する SQL', lang='sql', src='''CREATE TABLE clicks (
  member_id STRING,
  action    STRING,
  at_time   TIMESTAMP(3),
  WATERMARK FOR at_time AS at_time - INTERVAL '10' SECOND
) WITH (
  'connector' = 'kinesis',
  'stream.arn' = 'arn:aws:kinesis:ap-northeast-1:111122223333:stream/web',
  'aws.region' = 'ap-northeast-1',
  'format' = 'json'
);

INSERT INTO suspects
SELECT member_id, window_start, COUNT(*) AS n
FROM TABLE(HOP(TABLE clicks, DESCRIPTOR(at_time),
     INTERVAL '10' SECOND, INTERVAL '1' MINUTE))
WHERE action = 'add_to_cart'
GROUP BY member_id, window_start, window_end
HAVING COUNT(*) > 30;''', marks=[(5, 'WATERMARK', '10 秒までの遅れを待ちます。届いた時刻ではなく、操作の時刻で集計します。'), (15, 'HOP', '1 分のウィンドウを 10 秒ずつずらします。区切りをまたぐ操作も集計できます。'), (19, '30', '1 分に 30 回を超えた会員だけを出力します。')], d='''し HOP はスライディングウィンドウの関数です。重ならない区切りは TUMBLE、操作が途切れるまでを 1 つにするのは SESSION です。
し ウォーターマークより遅れて届いたレコードは、集計に入りません。待つ時間を長くすると正確になりますが、結果が遅くなります。
ほ Studio ノートブックでは、同じ SQL をコンソールから対話的に試せます。本番では、Flink のアプリとしてデプロイします。
注 レコードが届かないシャードがあると、ウォーターマークが進まず、結果が出ません。table.exec.source.idle-timeout を設定します（既定は無効）。'''),
 table=dict(title='ストリームの処理を、|分析する範囲|で選ぶ', cols=['分析する範囲', 'サービス', '例'], rows=[('1 件ずつ', 'AWS Lambda', '形式の変換・通知'), ('時間のウィンドウ・結合', 'Managed Service for Apache Flink', '1 分の回数・急な変化'), ('保存だけ', 'Amazon Data Firehose', 'S3・OpenSearch への配信'), ('届いたログを画面で確認', 'CloudWatch Logs の Live Tail', 'デプロイの直後の確認'), ('保存した後の集計', 'Amazon Athena・Redshift', '週ごとの傾向')], hi=1, d='''し CloudWatch Logs のログは、サブスクリプションフィルターで Kinesis Data Streams・Lambda・Data Firehose・OpenSearch に送れます。
し Kinesis Data Streams の保持期間は、既定の 24 時間から最長 365 日まで延長できます。処理に失敗しても、保持期間の中なら読み直せます。
ほ SQS は、処理したメッセージを削除します。同じデータを複数の処理で読み直すときは、Kinesis Data Streams を選びます。
試 「数秒の遅れでログを全文検索したい」→ サブスクリプションフィルターから OpenSearch Service に送ります。'''),
 quiz=[('Web のアクセスログが Kinesis Data Streams に届く。「直近の 5 分間に、ログインに 100 回以上失敗した IP アドレス」を継続的に検出したい。サーバーは管理しない。どうするか。', [('Managed Service for Apache Flink で、IP アドレスごとにスライディングウィンドウで集計する', '重なるウィンドウを継続的に集計し、集計の途中の状態もサービスが保持します。'), ('Lambda 関数をストリームに接続し、グローバル変数に IP アドレスごとの回数を保存する', '変数は実行環境ごとに分かれ、環境が終了すると消えます。正しく集計できません。'), ('Data Firehose で S3 に保存し、Athena のクエリを 5 分ごとに実行する', '5 分の区切りをまたぐ失敗を見落とします。配信と実行の待ち時間も加わります。'), ('CloudWatch Logs のメトリクスフィルターで、失敗の件数をメトリクスにする', '全体の件数は分かります。IP アドレスをディメンションにすると、メトリクスの数と料金が増えます。')], 'ストリームのウィンドウの集計は、Managed Service for Apache Flink です。'), ('Kinesis Data Streams を Lambda 関数で処理している。昼に IteratorAge が 0 から 2 時間まで増えた。関数のエラーはなく、1 回の処理は 800 ミリ秒である。最初に行う対応はどれか。', [('ParallelizationFactor かシャードの数を増やし、バッチサイズも見直す', '書き込みの量に、処理の速さが追いついていません。同時に処理するバッチを増やします。'), ('ストリームの保持期間を、24 時間から 7 日に延長する', 'データの期限切れは防げますが、処理の遅れは解消しません。'), ('Lambda 関数のタイムアウトを延長する', '1 回の処理は 800 ミリ秒で完了しています。タイムアウトは起きていません。'), ('イベントソースマッピングに、失敗時の送信先を設定する', '失敗したレコードの情報を残す設定です。エラーがないので、遅れは変わりません。')], 'IteratorAge が増え続けるときは、並列に処理する数を増やします。')]),

dict(skill='4.2.5 4.2.K5',
 t='|Amazon Athena|で、組織の証跡から過去の変更者を検索する',
 wrong='アカウントごとのイベント履歴で調べる',
 right='組織の証跡を Athena で検索する',
 need='誰が・いつ・どこから変更したかを、全アカウントの 1 年分から数分で調べたい',
 cmp='''
 c-=cloudtrail:AWS CloudTrail／イベント履歴 90 日 & t+=cloudtrail:CloudTrail 組織の証跡／65 アカウント | s+=s3:Amazon S3／1 年分のログ | q+=athena:Amazon Athena／SQL で検索 | u=users:監査の担当
 - c>u bad 1 週間
 + t>s; s>q; q>u 4 分''',
 prob='4 か月前にセキュリティグループを公開した担当者を聞かれたが、イベント履歴は 90 日分だけで、回答に 1 週間かかった',
 key='「過去の API の操作を、全アカウントから調べる」→ 組織の証跡のログを S3 に保存し、Athena で検索',
 kw=('S3 のオブジェクトを、誰が読み取ったかを調べたい', 'CloudTrail のデータイベント', '証跡の既定では記録しない。バケットを指定して有効にする'),
 d='''場 買い占めの対策が終わると、監査の担当から質問が届きました。「このセキュリティグループを 0.0.0.0/0 に公開したのは誰か」。4 か月前の変更です。
場 担当者は CloudTrail のイベント履歴を開きました。90 日より前の記録はなく、アカウントとリージョンを 1 つずつ切り替える必要があります。
し 組織の証跡は、組織のすべてのアカウントのイベントを、1 つの S3 バケットに保存します。Athena は、S3 のログをそのまま SQL で検索します。
し 証跡の既定で記録するのは、リソースの作成や設定の変更などの管理イベントです。今回の質問には、管理イベントだけで答えられます。
ほ CloudTrail Lake も SQL で検索できますが、新規の受付は終了しています。新しい設計では、S3 と Athena を使います。
試 「直近の数日のログを、すぐに検索したい」→ 証跡を CloudWatch Logs にも送り、Logs Insights で検索します。''',
 fig=dict(title='組織の証跡を|日付とアカウント|で分け、Athena で検索する', g='''
 m=sg:セキュリティグループ／設定の変更 | t=cloudtrail:CloudTrail 組織の証跡／管理イベント | s=s3:Amazon S3／1 年分のログ | .
 . | g=gluecatalog:AWS Glue Data Catalog／ログのテーブル | q=athena:Amazon Athena／SQL で検索 | u=users:監査の担当
 [acct 65 のアカウント] m [acct 管理アカウント] t [acct ログアーカイブアカウント] s [acct 監査アカウント] g q
 m>t 1; t>s 2; g>q 3 dash; s>q 4; q>u 5''', steps=['65 のアカウントの API の操作を、組織の証跡が管理イベントとして記録します。', 'ログアーカイブアカウントの S3 に、アカウント・リージョン・日付のプレフィックスで保存します。', 'テーブルのパーティション射影で、日付とアカウントからログの場所を計算します。', 'Athena が、WHERE で指定した日付とアカウントのログだけを読み取ります。', '監査の担当に、変更の日時・IAM ロール・接続元の IP アドレスを 4 分で回答します。'], d='''し ログは圧縮された JSON です。監査アカウントのロールには、S3 バケットの読み取りと、KMS キーの復号の両方の権限が必要です。
し パーティション射影を使うと、新しい日付のパーティションを追加する作業や、クローラーの実行が不要です。
ほ CloudTrail Insights は、API の呼び出しの数やエラー率が急に増えたことを検出します。誰が変更したかを調べる機能ではありません。
試 「ログが改ざんされていないことを証明する」→ 証跡のログファイルの整合性の検証です。ログの検索とは別の機能です。
注 検索には、調べるリソースの ID と、おおよその時期が必要です。変更の前後の値は、AWS Config の設定の履歴で確認します。'''),
 code=dict(title='セキュリティグループを公開した|IAM ロールと時刻|を検索する', sec='SQL ・ Amazon Athena', cap='4 か月前に、0.0.0.0/0 からの接続を許可した操作を検索するクエリ', lang='sql', src='''SELECT eventtime, recipientaccountid,
       useridentity.arn       AS who,
       useridentity.sessioncontext.sessionissuer.username AS role,
       sourceipaddress, useragent,
       json_extract_scalar(requestparameters, '$.groupId') AS sg
FROM   security.cloudtrail_org
WHERE  day BETWEEN '2026/09/01' AND '2026/09/30'
  AND  account IN ('111122223333', '444455556666')
  AND  eventsource = 'ec2.amazonaws.com'
  AND  eventname IN ('AuthorizeSecurityGroupIngress',
                     'ModifySecurityGroupRules')
  AND  requestparameters LIKE '%0.0.0.0/0%'
  AND  errorcode IS NULL
ORDER  BY eventtime
LIMIT  100;''', marks=[(3, 'sessionissuer', 'ロールを引き受けた操作では、元の IAM ロールの名前がここに入ります。'), (7, 'day', 'パーティションの列です。指定しないと、1 年分のログをすべて読み取ります。'), (13, 'errorcode', '拒否された操作を除きます。AccessDenied を指定すると、失敗した操作を検索できます。')], d='''し requestparameters は JSON の文字列です。json_extract_scalar で、セキュリティグループの ID などの値を取り出します。
し day と account は、パーティション射影で定義した列です。ログの本文にはない名前なので、テーブルを作るときに決めます。
ほ Logs Insights では、SQL のほかに独自のクエリ言語（fields・filter・stats）を使えます。対象は、保持期間の中のログです。
注 IPv6 で公開された場合は ::/0 になります。公開をすべて調べるときは、条件に加えます。'''),
 table=dict(title='ログの分析のサービスを、|期間と対象|で選ぶ', cols=['調べること', 'サービス', '調べられる範囲'], rows=[('直近の 1 件の変更', 'CloudTrail のイベント履歴', '90 日の管理イベント'), ('直近のアプリのログ', 'CloudWatch Logs Insights', 'ロググループの保持期間'), ('全アカウントの長期間の操作', 'Athena と S3', '保存したすべてのログ'), ('設定の変更の前後', 'AWS Config の設定タイムライン', '記録するリソースタイプ'), ('ALB と VPC の通信', 'Athena（アクセスログ・フローログ）', '有効にした後の通信')], hi=2, d='''し イベント履歴は、設定をしなくても使えます。リージョンごとに表示し、データイベントは含みません。
し Athena のワークグループでは、1 回のクエリで読み取る量に上限を付けられます。超えたクエリは自動で取り消されます。
ほ 毎日同じログを何度も検索するなら、Parquet に変換すると、必要な列だけを読み取れます。読み取る量と料金が減ります。
注 ALB のアクセスログと VPC フローログは、既定では無効です。有効にする前の通信は調べられません。'''),
 quiz=[('重要な S3 バケットのオブジェクトを、誰が読み取ったかを調べたい。組織の証跡は有効だが、GetObject の記録がない。今後の読み取りを記録するには、どうするか。', [('証跡で、そのバケットのデータイベント（読み取り）を有効にする', 'オブジェクトの操作はデータイベントで、証跡の既定では記録しません。有効にした後の操作から記録されます。'), ('CloudTrail Insights を、証跡で有効にする', 'API の呼び出しの急な増加を検出する機能です。GetObject の 1 件ずつの記録は残りません。'), ('AWS Config で、S3 バケットを記録の対象に加える', 'バケットの設定の変更を記録します。オブジェクトを読み取った人は分かりません。'), ('証跡の管理イベントで、読み取りの操作も記録する', 'DescribeInstances などの操作が対象です。GetObject は管理イベントに含まれません。')], 'S3 のオブジェクトの操作は、データイベントとして記録します。'), ('CloudTrail の 1 年分のログを、Athena で検索している。1 日分を調べるクエリでも 3 TB を読み取り、コストが高い。テーブルは、S3 のプレフィックス全体を 1 つの場所として定義した。どうするか。', [('アカウント・リージョン・日付のパーティション射影を定義し、WHERE で日付を指定する', '指定した日付のプレフィックスだけを読み取るので、料金が減ります。'), ('クエリの最後に LIMIT 100 を付ける', '返す行の数を減らす指定です。条件に合う行を探すために、多くのログを読み取ります。'), ('Athena で、クエリの結果の再利用を有効にする', '同じクエリを繰り返すときに有効です。条件が変わるたびに 3 TB を読み取ります。'), ('ワークグループで、1 回のクエリの読み取り量の上限を設定する', '上限を超えたクエリが取り消されるだけで、必要な検索ができません。')], 'Athena の料金は、パーティションで読み取る量を減らして抑えます。')]),

dict(skill='4.2.K3 4.2.K4',
 t='|Amazon Inspector|と Config ルールで、継続的に評価する',
 wrong='年 1 回の脆弱性診断だけを行う',
 right='Inspector と Config で常に評価する',
 need='新しい脆弱性と、基準に合わない設定を、公開や変更のたびに検出したい',
 cmp='''
 v-=users:診断会社 | e=ec2:Amazon EC2／本番のサーバー | i+=inspector:Amazon Inspector／継続的なスキャン
 . | g=sg:セキュリティグループ／接続の許可 | c+=config:Config ルール／設定の評価
 - v>e bad 年 1 回; v>g bad
 + e>i CVE の公開時; g>c 変更時''',
 prob='年 1 回の診断の 3 週間後に、アプリのライブラリに重大な脆弱性が公開されたが、次の診断は 11 か月後だった',
 key='「ソフトウェアの脆弱性を継続的に」→ Amazon Inspector。「設定が基準に合うか」→ AWS Config ルール',
 kw=('EC2 の OS の設定を、CIS ベンチマークで評価したい', 'Amazon Inspector の CIS スキャン', '1 回だけか、毎日・毎週・毎月の予定で実行する'),
 d='''場 セキュリティグループを公開した担当者は、4 分で特定できました。監査の担当の次の質問は、「今、脆弱性はいくつあるか」です。
場 手元にあるのは、年 1 回の診断の報告書 180 ページだけでした。
場 AMI とコンテナイメージは、ビルドのときにスキャンしています。しかし、動いているサーバーは対象外で、パッチポリシーはアプリのライブラリを更新しません。
し Amazon Inspector は、EC2・ECR のイメージ・Lambda 関数・コードリポジトリを自動で見つけてスキャンします。新しい CVE が公開されると、対象を再スキャンします。
し AWS Config ルールは、設定の変更のときか、決めた間隔（1・3・6・12・24 時間）で、リソースの設定を評価します。
ほ Amazon GuardDuty は、不審な通信や API の呼び出しを検出します。攻撃の前に直す脆弱性は、Inspector の対象です。
試 「評価テンプレート」「ルールパッケージ」は、提供を終了した Inspector Classic の用語です。今の Inspector では、スキャンの種類を選んで有効にします。''',
 fig=dict(title='全アカウントの|脆弱性と設定の違反|を、監査アカウントに集約する', g='''
 e=ec2:Amazon EC2／本番の 640 台 | i=inspector:Amazon Inspector／委任管理者 | b=eventbridge:EventBridge ルール／重大だけを選択 | s=sns:Amazon SNS／通知のトピック | u=users:担当チーム
 r=ecr:Amazon ECR／コンテナイメージ | . | . | . | .
 g=config:Config ルール／変更時と 24 時間ごと | h=securityhub:AWS Security Hub CSPM／違反の一覧 | . | . | .
 [acct 65 のアカウント] e r g [acct 監査アカウント] i b s h
 e>i 1; r>i; i>b 2; b>s; s>u 3; g>h 4''', steps=['Inspector が、EC2 と ECR のイメージを自動で見つけ、ソフトウェアの脆弱性をスキャンします。', '新しい CVE が公開されると再スキャンし、EventBridge ルールが重大（CRITICAL）の検出結果を選びます。', 'SNS が担当チームに通知し、2 日以内に修正します。修正が済むと、検出結果は自動で終了します。', 'Config ルールが設定を評価し、違反を監査アカウントの Security Hub CSPM に集約します。'], d='''し EC2 のスキャンは、SSM エージェントの情報を使います。ハイブリッドスキャンモードでは、エージェントのないインスタンスを、エージェントレスで 24 時間ごとにスキャンします。
し Inspector は、EC2 のポートがインターネットから到達できるかも調べます（ネットワーク到達可能性）。この検査にエージェントは不要です。
し OS のパッケージは Systems Manager Patch Manager で、アプリのライブラリはパイプラインで再ビルドして修正します。
ほ Security Hub CSPM は標準のコントロールで設定をチェックします。AWS Security Hub は、脆弱性と設定の検出結果を関連付け、優先順位を示します。
注 監査アカウントを Inspector の委任管理者にし、新しいアカウントの自動有効化を設定します。設定しないと、後から増えたアカウントがスキャンされません。'''),
 code=dict(title='|Config ルールと重大な脆弱性の通知|を定義する', sec='CloudFormation ・ Config と Inspector', cap='SSH の公開とアクセスキーの経過日数を評価し、重大な脆弱性を通知するテンプレート', lang='yaml', src='''NoOpenSsh:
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
    Targets: [ { Id: ticket, Arn: !Ref TicketTopic } ]''', marks=[(5, 'Scope', 'セキュリティグループの設定が変わったときに評価します。'), (12, 'TwentyFour_Hours', '日数がたつと違反になるルールは、決めた間隔で評価します。'), (18, 'aws.inspector2', '今の Inspector のイベントソースです。Inspector Classic は aws.inspector でした。')], d='''し INCOMING_SSH_DISABLED は、0.0.0.0/0 か ::/0 からの SSH を許可したセキュリティグループを、違反と判定するマネージドルールです。
し Config ルールは、リージョンごとに作成します。全アカウントに同じルールを作るときは、組織の Config ルールを使います。
ほ 独自の基準は、カスタムルールで評価します。Lambda 関数のほかに、CloudFormation Guard の構文でも書けます。
注 Config ルールは検出だけを行い、設定は変更しません。自動で直すには、修復アクションを設定します。'''),
 table=dict(title='セキュリティのサービスを、|検出する内容|で選ぶ', cols=['検出する内容', 'サービス', '例'], rows=[('ソフトウェアの脆弱性', 'Amazon Inspector', '古い OpenSSL・Log4j'), ('設定の違反', 'AWS Config ルール', 'SSH をインターネットに公開'), ('不審なアクティビティ', 'Amazon GuardDuty', '漏えいした認証情報の使用'), ('機密データの保存', 'Amazon Macie', 'S3 にある個人情報'), ('外部への共有', 'IAM Access Analyzer', '別のアカウントに公開したバケット')], hi=0, d='''し Inspector の重大度は CRITICAL・HIGH・MEDIUM・LOW などです。Inspector スコアは、CVSS の基本のスコアを、インスタンスへの到達可能性などの環境に合わせて調整した値です。
ほ ECR の基本スキャンは、イメージのプッシュ時か手動で、OS のパッケージだけを調べます。拡張スキャンは Inspector を使い、プログラミング言語のパッケージも継続的に調べます。
試 「検出結果を 1 つの画面にまとめる」→ Security Hub CSPM か Security Hub です。どちらも、検出そのものは各サービスが行います。
注 修正しないと決めた検出結果は、Inspector の抑制ルールで一覧から除きます。理由と期限を記録し、定期的に見直します。'''),
 quiz=[('AWS Organizations の全アカウントで、EC2・ECR のイメージ・Lambda 関数の既知の脆弱性を継続的に検出したい。新しい CVE が公開されたら再評価し、スキャンの予定は管理しない。どうするか。', [('Amazon Inspector の委任管理者を決め、全アカウントのスキャンを有効にする', '対象を自動で見つけ、CVE の公開のときに再スキャンします。'), ('AWS Config のルールを組織全体に作成し、24 時間ごとに評価する', 'リソースの設定を評価するサービスです。ソフトウェアの CVE は調べません。'), ('Amazon GuardDuty を、組織全体で有効にする', '不審なアクティビティを検出します。攻撃される前の脆弱性の一覧は作れません。'), ('Systems Manager Patch Manager で、全サーバーのパッチの適用状況を毎日スキャンする', 'パッチの不足は分かりますが、ECR のイメージと Lambda 関数は対象外です。')], '脆弱性の継続的なスキャンは、Amazon Inspector です。'), ('セキュリティグループを評価する、変更トリガーの Config カスタムルール（Lambda）を作成した。セキュリティグループを変更しても、ルールが評価されない。設定レコーダーは、S3 バケットだけを記録している。どうするか。', [('設定レコーダーの記録の対象に、AWS::EC2::SecurityGroup を加える', '変更トリガーのルールは、設定レコーダーが記録した変更で評価を始めます。'), ('Lambda 関数のリソースベースのポリシーで、AWS Config からの呼び出しを許可する', '必要な設定ですが、変更が記録されていないので、関数の呼び出しまで進みません。'), ('Config アグリゲータに、このアカウントを加える', '評価の結果を集約する機能です。評価を始める条件は変わりません。'), ('Security Hub CSPM の標準を有効にする', 'Security Hub CSPM が別のルールを作成します。このカスタムルールの評価は始まりません。')], '変更トリガーの Config ルールには、対象のリソースタイプの記録が必要です。')])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', '複合アラーム・異常検出・ダッシュボードで、影響の検出と原因の調査を行う'),
 ('xray', 'AWS X-Ray', '1 つのリクエストを追跡し、遅いサービスを特定する'),
 ('quick', 'AWS Quick Sight', '注文と返品のデータを、経営の担当者が分析する'),
 ('flink', 'Amazon Managed Service for Apache Flink', '操作のストリームを、1 分のウィンドウで集計する'),
 ('athena', 'Amazon Athena', 'S3 に保存した証跡のログを、SQL で検索する'),
 ('cloudtrail', 'AWS CloudTrail', '組織のすべてのアカウントの API の操作を記録する'),
 ('inspector', 'Amazon Inspector', 'EC2・ECR・Lambda の脆弱性を、継続的にスキャンする'),
 ('config', 'AWS Config', 'リソースの設定を記録し、Config ルールで評価する')]
SOURCES = ['https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Composite_Alarm.html|CloudWatch：複合アラーム',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html|CloudWatch：異常検出',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Cross-Account-Methods.html|CloudWatch：アカウントとリージョンをまたぐモニタリング',
 'https://docs.aws.amazon.com/xray/latest/devguide/xray-services-apigateway.html|X-Ray：API Gateway のアクティブトレース',
 'https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html|X-Ray：OpenTelemetry への移行',
 'https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html|Amazon Managed Service for Apache Flink',
 'https://docs.aws.amazon.com/athena/latest/ug/create-cloudtrail-table-partition-projection.html|Athena：パーティション射影を使う CloudTrail のテーブル',
 'https://docs.aws.amazon.com/inspector/latest/user/findings-understanding.html|Amazon Inspector：検出結果',
 'https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config-rules.html|AWS Config：ルールの評価']
