# -*- coding: utf-8 -*-
"""DOP-C02 分野4 その3（タスク 4.3：複雑な環境の監視とイベント管理の自動化）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-4c', task='4.3', title='監視からの自動化', part_title='分野4 その3', task_ja='複雑な環境の監視とイベント管理を自動化する',
 hero=('気付いた後の作業を、', '人から渡す'), hero_sub='Amazon CloudWatch・Amazon EventBridge・Amazon SNS・AWS Lambda・AWS Config・AWS Systems Manager・Amazon Route 53',
 intro='通知は 1 日 6 件まで減り、原因も 8 分で分かるようになりました。次は、気付いた後の作業です。同じ対応を、当番が夜中に何度も行っています。このデッキでは、アラームからの動作、いろいろな自動スケーリング、イベントの振り分け、ログのファイルの処理、エージェントの導入、設定の修復、ヘルスチェックを扱います。',
 how_title='自動化は、|気付く・選ぶ・動く|をつなぐ',
 how=[('1. 気付く', 'blue', 'cloudwatch:数値|アラーム -> config:設定|違反', ['数値の変化は、アラームで受けます。', '出来事は、EventBridge で受けます。', '設定の違反は、Config で受けます。']),
      ('2. 選ぶ', 'purple', 'eventbridge:型|合うものだけ -> ci-list:行き先|担当ごと', ['要るものだけを、型で選びます。', '担当のチームに振り分けます。', '人が要るかどうかを、先に決めます。']),
      ('3. 動く', 'green', 'ssm:手順|ランブック -> ci-check:確認|直ったか', ['用意された動作を、先に使います。', '失敗したときの行き先も決めます。', '直ったことを、数値で確かめます。'])],
 how_note='「指標が値を超えたら」は CloudWatch アラーム、「何かが起きたら」は EventBridge、「設定が基準に合わなければ」は AWS Config です。始まりの種類が決まると、つなぐ先も決まります。',
 goal='夜の呼び出し 月 31 回 → 3 回', back='7 の間違いを直した構成',
 zones=[('気付く', 'blue', 1, ['①cloudwatch:アラーム|数値', '⑥config:Config|設定の違反', '⑦r53:ヘルスチェック|外から見る']),
        ('選ぶ', 'purple', 1, ['③eventbridge:EventBridge|型で選ぶ', '①sns:SNS|担当へ配る', '④s3:S3 の通知|ファイルが届いた']),
        ('動く', 'green', 1, ['②autoscaling:自動の増減|台・表・容量', '⑤ssm:Systems Manager|導入と修復', '④lambda:Lambda|小さな処理'])],
 links=['a>d', 'b>e', 'e>h', 'f>i'],
 goal_note='みなと商店グループの自動の対応の完成図です。左から、気付く、選ぶ、動くしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('2 回目の対応は、', 'しくみに任せる'),
 rules=[('用意された動作を、先に使う', 'EC2 の復旧や RDS の容量の増加は、設定だけでできる'), ('型は、できるだけ狭く書く', '広い型は、関係のない出来事でも動いてしまう'), ('失敗したときの行き先を決める', '自動の対応が止まったことに、気付けるようにする')],
 next='次は「分野5 その1・イベントの処理」（タスク 5.1）',
 terms={'アラームアクション': 'アラームの状態が変わったときに、自動で行う動作', 'イベントパターン': 'EventBridge で、受け取るイベントを選ぶ条件', '入力トランスフォーマー': 'EventBridge で、届ける前に文の形を変える機能', '簡易自動復旧': 'ハードウェアの障害のとき、EC2 を別のホストで起こす機能', 'ストレージの自動スケーリング': 'RDS の空きが減ったとき、容量を自動で増やす機能', 'キャパシティプロバイダー': 'ECS のタスクを、どの容量で動かすかを決める設定', '自動修復': 'AWS Config が、違反を見つけて、ランブックを動かすこと', 'ヘルスチェック': '相手が使えるかを、決めた間隔で確かめるしくみ', '計算されたヘルスチェック': 'ほかのヘルスチェックの結果を、まとめて判断するもの', 'デッドレターキュー': '届けられなかったものを、残しておくキュー'})
CASES = [
dict(skill='4.3.K3 4.3.2', wrong='全部を当番に電話する', right='動作と通知を、重さで分ける',
 need='自動で直せるものは直し、人が要るものだけを、担当のチームに知らせたい',
 L=[('cloudwatch', 'アラーム', ''), ('sns', '1 つの宛先', '全員'), ('users', '夜中に再起動', '月 31 回')], Lc=['担当でない人も起きる', '毎回同じ作業'],
 R=[('cloudwatch', '① 動作を付ける', ''), ('ec2', '自動の復旧', ''), ('sns', '重さで分ける', '')], Rc=['人が要るのは 3 回', '担当だけに届く'],
 prob='EC2 の土台の故障で「再起動してください」という電話が、月 31 回、担当に関係なく全員にかかっていた',
 key='「システムステータスチェックの失敗で、同じ ID・IP のまま戻す」→ EC2 の自動復旧（recover アクション）',
 kw=('アラームから、直接 EC2 を止める・復旧する', 'CloudWatch アラームの EC2 アクション', '独自の処理は、アラームから Lambda を直接呼べる'),
 story='通知が減ると、残ったものの中身が見えてきました。月 31 回の夜の電話は、ほとんどが同じ内容です。EC2 の土台が故障し、当番が画面を開いて止めて起こす。5 分の作業のために、全員が起きていました。',
 fig=dict(title='|直せるもの|は動作へ、|残り|は人へ',
  groups=[('n', 'アラームの動作', 1, 0, 3, 2)],
  nodes=dict(s=('ec2', '土台の故障', 'StatusCheck', 0, 0), d=('cloudwatch', '古いファイル', 'ディスク 85%', 0, 1), o=('cloudwatch', '注文の失敗', '1% を超える', 0, 2), r=('ec2', '復旧', '同じ ID と IP', 1, 0), l=('lambda', '片付け', '直接呼ぶ', 1, 1), t1=('sns', '重大', '電話と画面', 1, 2), v=('ci-check', '直ったか', 'OK で確認', 2, 0), k=('ci-loop', '10 分で戻らない', '', 2, 1), c=('ci-chat', 'チャット', '担当の部屋', 2, 2), q=('sns', '普通', '朝に見る', 3, 0), u=('users', '当番', '担当だけ', 3, 2), m=('ci-list', '回数の記録', '根本を直す', 4, 1)),
  edges=[('s', 'r', 1, ''), ('d', 'l', 2, ''), ('r', 'v', None, ''), ('v', 'q', 3, ''), ('l', 'k', None, ''), ('k', 'c', 4, ''), ('o', 't1', 5, ''), ('t1', 'c', None, ''), ('c', 'u', None, ''), ('k', 'm', None, '')],
  steps=['土台の故障は、アラームの動作で復旧します。人は要りません。', 'ディスクは、Lambda が古いファイルを片付けます。', '直ったものは、朝に見る場所へ送るだけです。', '10 分で戻らないときだけ、人に渡します。', '注文の失敗は、すぐに担当の当番へ知らせます。']),
 code=dict(title='|復旧と通知|を、1 つに付ける', sec='AWS CloudFormation ・ CloudWatch アラーム', cap='土台の故障は復旧し、台の中の故障は再起動するもの', lang='yaml',
  src='''HostBroken:
  Type: AWS::CloudWatch::Alarm
  Properties:
    { Namespace: AWS/EC2, MetricName: StatusCheckFailed_System,
      Dimensions: [ { Name: InstanceId, Value: !Ref App } ],
      Statistic: Maximum, Period: 60, EvaluationPeriods: 2,
      Threshold: 1,
      ComparisonOperator: GreaterThanOrEqualToThreshold }
    AlarmActions:
      - !Sub arn:aws:automate:${AWS::Region}:ec2:recover
      - !Ref LowTopic
    OKActions: [ !Ref LowTopic ]
OsBroken:
  Type: AWS::CloudWatch::Alarm
  Properties:
    { Namespace: AWS/EC2, MetricName: StatusCheckFailed_Instance,
      Dimensions: [ { Name: InstanceId, Value: !Ref App } ],
      Statistic: Maximum, Period: 60, EvaluationPeriods: 3,
      Threshold: 1,
      ComparisonOperator: GreaterThanOrEqualToThreshold,
      AlarmActions: [ !Sub "arn:aws:automate:${AWS::Region}:ec2:reboot" ] }''', marks=[(4, '_System', 'AWS の側の故障です。別のホストに移すと、直ります。'), (10, 'recover', 'ID・プライベート IP・Elastic IP・EBS は、そのままです。'), (16, '_Instance', 'OS や設定の故障です。移しても直らないので、再起動します。')]),
 table=dict(title='アラームの動作を、|直し方|で選ぶ', cols=['起きたこと', '動作', '要点'], rows=[('土台の故障', 'EC2 の recover', 'メモリの中身は消える'), ('OS が応答しない', 'EC2 の reboot', '続くなら入れ替え'), ('負荷が増えた', 'Auto Scaling のポリシー', '台数を変える'), ('決まった手順で直る', 'Lambda・SSM の OpsItem', '独自の処理・記録'), ('人の判断が要る', 'SNS → チャット・電話', '担当と重さで分ける')], hi=0),
 quiz=[('1 台の EC2 で動く業務アプリがある。AWS の側のハードウェアの故障のとき、同じインスタンス ID と IP アドレスのまま、自動で戻したい。どうするか。',
  [('StatusCheckFailed_System のアラームに、EC2 の復旧アクションを付ける', '別のホストで起き、ID・IP・EBS を引き継ぎます。'), ('StatusCheckFailed_Instance のアラームに、終了アクションを付ける', '台が消え、ID も IP も変わります。'), ('Auto Scaling の最小と最大を 1 にする', '自動で戻りますが、新しい ID の台になります。'), ('AWS Backup で、毎晩の写しを取る', '自動では戻らず、データも古くなります。')]),
  ('CloudWatch アラームから Lambda を直接呼ぶ設定にした。アラームは ALARM になるが、関数が動かない。履歴には「アクションの実行に失敗」とある。どうするか。',
  [('関数のリソースポリシーで、lambda.alarms.cloudwatch.amazonaws.com からの呼び出しを許可する', '呼ぶ側のサービスに、許可が要ります。'), ('関数の実行ロールに、cloudwatch:PutMetricAlarm を付ける', '関数が、何をできるかの権限です。'), ('アラームの期間を、短くする', 'アラームは、もう ALARM になっています。'), ('関数を、VPC の中に入れる', '呼び出しの許可は、変わりません。')])]),

dict(skill='4.3.1 4.3.K2', wrong='アプリの台数だけを自動にする', right='容量のあるもの全部で決める',
 need='台数だけでなく、ディスク・表・コンテナの置き場所も、足りなくなる前に増やしたい',
 L=[('asg', 'EC2 は自動', ''), ('rds', 'DB の空き', '手で追加'), ('ci-warn', '満杯で停止', '')], Lc=['夜中に書き込みが失敗', '表の容量も固定'],
 R=[('rds', '② 容量の自動', '上限つき'), ('dynamodb', '表', 'オンデマンド'), ('ecs', '置き場所', '自動')], Rc=['満杯での停止 0', '上限に近づけば通知'],
 prob='EC2 は自動で増えるのに、RDS のディスクは手で足していて、日曜の夜に満杯になり、書き込みが 2 時間止まった',
 key='「RDS の空き容量がなくなる」→ ストレージの自動スケーリング（最大の容量を設定。縮小はしない）',
 kw=('ECS のタスクが、EC2 の空きがなくて置けない', 'キャパシティプロバイダーのマネージドスケーリング', 'DynamoDB は、オンデマンドか自動スケーリング'),
 story='夜の電話が減った次の日曜、当番の電話が鳴りました。今度は、データベースのディスクが満杯です。担当者は「うちは自動スケーリングです」と言っていました。自動だったのは、EC2 の台数だけでした。',
 fig=dict(title='|増えるもの|を並べ、それぞれに決める',
  groups=[('n', '計算', 0, 0, 1, 2), ('n', 'データ', 3, 0, 4, 2)],
  nodes=dict(a=('asg', 'EC2', '台数', 0, 0), e=('ecs', 'ECS のタスク', '', 0, 1), k=('eks', 'EKS の Pod', '', 0, 2), a2=('ci-list', '目標の CPU', '', 1, 0), c=('ec2', '置き場所', '空き 10%', 1, 1), k2=('ec2', 'ノード', 'Auto Mode', 1, 2), m=('cloudwatch', '上限までの残り', '80% で通知', 2, 1), q=('ci-tool', 'クォータ', '引き上げの申請', 2, 0), r=('rds', 'RDS のディスク', '空き 10% で追加', 3, 0), d=('dynamodb', 'DynamoDB', 'オンデマンド', 3, 1), u=('aurora', 'Aurora の読み取り', '1 → 8', 3, 2), r2=('ci-list', '最大 2 TB', '縮小はしない', 4, 0), d2=('ci-list', '最大の量', '費用の上限', 4, 1), u2=('ci-list', '接続の数で', '', 4, 2)),
  edges=[('a', 'a2', None, ''), ('e', 'c', 1, ''), ('k', 'k2', None, ''), ('c', 'm', 2, ''), ('m', 'q', None, ''), ('r', 'r2', 3, ''), ('d', 'd2', 4, ''), ('u', 'u2', 5, ''), ('m', 'd', None, '')],
  steps=['ECS では、タスクが増えると、置く EC2 も自動で増やします。空きを 10% 残します。', 'どの自動にも上限があります。上限の 80% で知らせます。', 'RDS のディスクは、空きが 10% を切ると増えます。小さくは戻りません。', 'DynamoDB は、オンデマンドにして最大の量を決めます。', 'Aurora の読み取り用は、接続の数で増減します。']),
 code=dict(title='|ディスク・表・置き場所|の 3 つ', sec='AWS CloudFormation ・ 3 つの自動の増減', cap='RDS・DynamoDB・ECS の容量を、自動で増やすもの', lang='yaml',
  src='''Db:
  Type: AWS::RDS::DBInstance
  Properties:
    { Engine: postgres, DBInstanceClass: db.m8g.xlarge,
      StorageType: gp3, AllocatedStorage: "500",
      MaxAllocatedStorage: 2000, MultiAZ: true,
      ManageMasterUserPassword: true, MasterUsername: app }
Orders:
  Type: AWS::DynamoDB::Table
  Properties:
    { BillingMode: PAY_PER_REQUEST, OnDemandThroughput:
        { MaxReadRequestUnits: 40000, MaxWriteRequestUnits: 20000 },
      KeySchema: [ { AttributeName: id, KeyType: HASH } ],
      AttributeDefinitions:
        [ { AttributeName: id, AttributeType: S } ] }
Hosts:
  Type: AWS::ECS::CapacityProvider
  Properties:
    AutoScalingGroupProvider:
      { AutoScalingGroupArn: !Ref HostAsg, ManagedScaling:
          { Status: ENABLED, TargetCapacity: 90 } }''', marks=[(6, 'MaxAllocated', 'ここまで自動で増えます。書かなければ、自動になりません。'), (12, 'MaxRead', 'バグで要求が増えたときの、費用の上限になります。'), (21, '90', '90% まで使います。残りの 10% に、新しいタスクをすぐ置けます。')]),
 table=dict(title='自動の増減を、|サービス|で覚える', cols=['サービス', '増えるもの', 'しくみ'], rows=[('EC2', '台数', 'Auto Scaling グループ'), ('RDS', 'ディスク', 'ストレージの自動スケーリング'), ('Aurora', '読み取り用・計算の量', 'レプリカの自動・Serverless v2'), ('DynamoDB', '読み書きの量', 'オンデマンド・自動スケーリング'), ('ECS（EC2）', 'タスクと EC2', 'キャパシティプロバイダー')], hi=1),
 quiz=[('RDS for MySQL のデータが、月ごとに違う速さで増える。空きがなくなる前に、停止なしで自動で増やし、増えすぎも防ぎたい。どうするか。',
  [('ストレージの自動スケーリングを有効にし、最大の容量（MaxAllocatedStorage）を設定する', '空きが減ると自動で増え、上限を超えません。'), ('FreeStorageSpace のアラームで、担当者にメールする', '人の作業が要ります。'), ('最初から、最大の容量で作る', '使わない分の費用がかかり続けます。'), ('リードレプリカを増やす', 'データの大きさは、変わりません。')]),
  ('ECS（EC2）のサービスの必要な数を 20 に増やしたが、12 個しか動かない。イベントは「メモリが足りる EC2 がない」で、EC2 の台数は変わっていない。どうするか。',
  [('キャパシティプロバイダーのマネージドスケーリングを有効にして、サービスで使う', '置けないタスクに合わせて、EC2 の台数が増えます。'), ('タスクの必要な数を、40 にする', '置けないタスクが増えるだけです。'), ('ALB のターゲットグループを増やす', '動いていないタスクには、関係しません。'), ('タスク実行ロールの権限を増やす', '権限ではなく、置き場所の問題です。')])]),

dict(skill='4.3.K1 4.3.4', wrong='定期的に状態を見に行く', right='起きた出来事で動く',
 need='大事な変化だけを、担当のチームに、読みやすい文で、すぐ届けたい',
 L=[('eventbridge', '5 分ごと', ''), ('lambda', '全部を確認', '65 か所'), ('ci-warn', '99% は変化なし', '')], Lc=['最大 5 分の遅れ', '関数 23 個'],
 R=[('eventbridge', '③ 型で選ぶ', ''), ('ci-doc', '文を整える', 'コードなし'), ('ci-chat', '担当の部屋', '')], Rc=['数秒で届く', '関数 23 → 4'],
 prob='5 分ごとに 65 のアカウントを見に行く関数が 23 個あり、ルートの利用に気付くのも最大 5 分遅れていた',
 key='「特定の API・状態の変化で通知」→ EventBridge のイベントパターン（API の操作は CloudTrail 経由）',
 kw=('コンソールへのルートのサインインを、すぐ知りたい', 'EventBridge：aws.signin の ConsoleLogin と userIdentity.type = Root', 'IAM などグローバルの操作は、us-east-1 で受ける'),
 story='容量の自動化が済み、当番の仕事はさらに減りました。残った自動化を見直すと、「5 分ごとに見に行く関数」が 23 個ありました。ほとんどの回は、何も変わっていません。AWS の側から、起きたことを知らせてもらう形に変えます。',
 fig=dict(title='|型に合うもの|だけを、担当へ',
  groups=[('acct2', '65 のアカウント', 0, 0, 1, 2), ('acct', '運用のアカウント', 2, 0, 4, 2)],
  nodes=dict(a=('iam', 'ルートの利用', 'サインイン', 0, 0), b=('ecs', 'タスクの停止', '状態の変化', 0, 1), c=('health', 'AWS Health', '予定と障害', 0, 2), r=('eventbridge', '転送のルール', 'StackSets で配布', 1, 1), h=('eventbridge', '共通のバス', '組織だけ許可', 2, 1), p1=('ci-search', '重大の型', '', 3, 0), p2=('ci-search', 'アプリの型', '停止の理由つき', 3, 1), p3=('ci-search', '予定の型', '', 3, 2), n1=('sns', 'セキュリティ', '', 4, 0), n2=('ci-chat', '開発の部屋', '文を整える', 4, 1), n3=('ci-list', '作業の予定表', '', 4, 2), q=('sqs', '届かない分', '', 2, 2), z=('ci-loop', 'アーカイブ', '試し直す', 2, 0)),
  edges=[('a', 'r', None, ''), ('b', 'r', 1, ''), ('c', 'r', None, ''), ('r', 'h', 2, ''), ('h', 'p1', None, ''), ('h', 'p2', 3, ''), ('h', 'p3', None, ''), ('p1', 'n1', None, ''), ('p2', 'n2', 4, ''), ('p3', 'n3', None, ''), ('h', 'q', 5, ''), ('h', 'z', None, '')],
  steps=['AWS のサービスは、変化を自分のアカウントのバスに送ります。', '要るものだけを、共通のバスに転送します。', '内容で選びます。発生元・種類・中の値まで使えます。', '届ける前に、人が読む文に変えます。関数は要りません。', '届けられなかった分は、キューに残します。']),
 code=dict(title='|型と、読める文|を書く', sec='AWS CloudFormation ・ EventBridge のルール', cap='異常に止まった ECS のタスクだけを、文にして知らせるもの', lang='yaml',
  src='''TaskDied:
  Type: AWS::Events::Rule
  Properties:
    EventPattern:
      source: [ aws.ecs ]
      detail-type: [ ECS Task State Change ]
      detail:
        lastStatus: [ STOPPED ]
        group: [ { prefix: "service:order" } ]
        stopCode: [ { anything-but: ServiceSchedulerInitiated } ]
    Targets:
      - Id: chat
        Arn: !Ref OrderChatTopic
        DeadLetterConfig: { Arn: !GetAtt Lost.Arn }
        RetryPolicy: { MaximumRetryAttempts: 20 }
        InputTransformer:
          InputPathsMap: { t: $.detail.taskArn, a: $.account,
            why: $.detail.stoppedReason }
          InputTemplate: |
            "注文のタスクが止まりました（<a>）。"
            "理由：<why>  対象：<t>"''', marks=[(9, 'prefix', '名前の先頭で選びます。注文のサービスだけです。'), (10, 'anything-but', 'デプロイや増減で止めた分を除きます。'), (16, 'InputTransformer', '要る値だけを取り出し、文にします。')]),
 table=dict(title='出来事の受け方を、|始まり|で選ぶ', cols=['始まり', 'しくみ', '例'], rows=[('AWS の状態の変化', 'EventBridge', 'タスクの停止・Health'), ('API の操作', 'EventBridge（CloudTrail 経由）', 'ルールの変更'), ('S3 にファイルが届いた', 'S3 の通知・EventBridge', 'ログの処理'), ('指標が値を超えた', 'CloudWatch アラーム', 'CPU・失敗の割合'), ('決めた時刻', 'EventBridge Scheduler', '夜の停止')], hi=0),
 quiz=[('だれかがセキュリティグループの受信ルールを加えたら、数分以内に、変更した人の名前つきで知らせたい。どうするか。',
  [('CloudTrail 経由の AuthorizeSecurityGroupIngress を EventBridge のパターンで受け、入力トランスフォーマーで整えて SNS に送る', '操作した人を含む記録から、すぐに知らせられます。'), ('VPC フローログを Athena で毎日調べる', '通信の記録で、変更した人は分からず、遅れます。'), ('CloudWatch の NetworkIn にアラームを付ける', '通信の量で、設定の変更は分かりません。'), ('Lambda で、5 分ごとに全グループを比べる', '変更した人が分からず、作る物も増えます。')]),
  ('ルールを作り、IAM ユーザーの作成（CreateUser）で知らせるようにした。東京のリージョンに作り、パターンは正しいが、一度も動かない。証跡は、すべてのリージョンで有効である。どうするか。',
  [('ルールを us-east-1 に作る（または us-east-1 から東京のバスへ転送する）', 'IAM はグローバルサービスで、イベントは us-east-1 に届きます。'), ('パターンの source を aws.s3 にする', 'IAM の操作は、出てきません。'), ('ターゲットを、SNS から SQS に変える', 'ルールが、まだ動いていません。'), ('Config のレコーダーを有効にする', 'EventBridge に届くリージョンは、変わりません。')])]),

dict(skill='4.3.3', wrong='夜にまとめて取り込む', right='届いたファイルから処理する',
 need='S3 に届くアクセスログを、届いた順に処理し、検索の画面と警報に使いたい',
 L=[('s3', 'ログのファイル', '1 日 9 万'), ('ec2', '夜の取り込み', '1 台'), ('ci-warn', '翌日にならないと', '')], Lc=['途中で止まると全部やり直し', '昼の攻撃は翌朝に分かる'],
 R=[('s3', '④ 届いたら通知', ''), ('sqs', 'ためる', ''), ('lambda', '変換して届ける', '')], Rc=['2 分で画面に', '失敗した分だけ再処理'],
 prob='CDN とロードバランサーのログを夜に 1 台で取り込んでいたため、昼の攻撃の様子が、翌朝まで見えなかった',
 key='「S3 に置かれたログを、すぐ OpenSearch や CloudWatch Logs へ」→ S3 イベント通知 → SQS → Lambda',
 kw=('1 つのバケットの通知を、複数の処理で使いたい', 'S3 → EventBridge（または SNS のファンアウト）', '同じバケットに書き戻すと、無限にくり返す'),
 story='出来事で動く形に変わり、関数は 4 つに減りました。残った大きな処理は、夜の取り込みです。ロードバランサーのログは S3 に届きますが、画面に出るのは翌朝です。昼に攻撃を受けた日、担当者は 9 万個のファイルを前に、手が出ませんでした。',
 fig=dict(title='|届いたことを、知らせて|もらう',
  groups=[('acct', 'ログのアカウント', 0, 0, 4, 2)],
  nodes=dict(a=('alb', 'ALB・CloudFront', '5 分ごと', 0, 0), b=('s3', '元のログ', 'raw/', 0, 1), e=('ci-list', '条件', 'raw/ と .gz だけ', 1, 0), q=('sqs', 'キュー', '10 個ずつ', 1, 1), l=('lambda', '変換', '国・会員を足す', 2, 1), o=('opensearch', 'OpenSearch', '14 日', 3, 0), c=('logs', 'CloudWatch Logs', '警報用', 3, 1), p=('s3', '整えた形', '別のバケット', 3, 2), d=('sqs', '失敗の置き場', '', 1, 2), r=('ci-loop', '直して戻す', '', 2, 2), v=('users', '画面', '', 4, 0), w=('cloudwatch', '警報', '', 4, 1), t=('athena', '長い分析', '', 4, 2)),
  edges=[('a', 'b', 1, ''), ('e', 'q', None, ''), ('b', 'q', 2, ''), ('q', 'l', 3, ''), ('l', 'o', None, ''), ('l', 'c', 4, ''), ('l', 'p', None, ''), ('o', 'v', None, ''), ('c', 'w', None, ''), ('p', 't', None, ''), ('q', 'd', 5, ''), ('d', 'r', None, '')],
  steps=['サービスが、ログのファイルを S3 に置きます。', '決めた場所と名前のファイルだけ、キューに知らせます。', '10 個ずつ取り出し、変換します。', '画面・警報・長い分析の 3 か所に届けます。書き出しは、別のバケットです。', '5 回失敗したファイルは取り分け、直してから戻します。']),
 code=dict(title='|1 つずつ成功・失敗|を返す', sec='Python ・ S3 → SQS → Lambda', cap='届いたログを変換し、失敗した分だけやり直すもの', lang='python',
  src='''import gzip, json, boto3
from urllib.parse import unquote_plus

s3 = boto3.client("s3")

def handler(event, context):
    failed = []
    for m in event["Records"]:
        try:
            body = json.loads(m["body"])
            for r in body.get("Records", []):   # 試験の通知は空
                name = r["s3"]["bucket"]["name"]
                key = unquote_plus(r["s3"]["object"]["key"])
                obj = s3.get_object(Bucket=name, Key=key)
                text = gzip.decompress(obj["Body"].read())
                rows = [to_json(x) for x in
                        text.decode().splitlines()]
                index(rows, doc_prefix=key)     # 同じ番号で上書き
        except Exception:
            failed.append({"itemIdentifier": m["messageId"]})
    return {"batchItemFailures": failed}''', marks=[(13, 'unquote_plus', '通知のキーは、空白や日本語が変換されています。戻してから使います。'), (18, 'doc_prefix', 'ファイルの名前と行から番号を作ります。2 回届いても、二重になりません。'), (21, 'batchItem', '失敗したものだけが、キューに戻ります。')]),
 table=dict(title='S3 の通知を、|届け先|で選ぶ', cols=['届け先', '向く場面', '注意'], rows=[('Lambda に直接', '少ない数・軽い処理', '急に増えると、断られる'), ('SQS → Lambda', '数が多い・やり直したい', 'キューのポリシー'), ('SNS → 複数の SQS', '同じ通知を、複数の処理へ', 'フィルターで分ける'), ('EventBridge', '細かい条件・多くの届け先', 'バケットで有効にする'), ('Data Firehose（直接届くログ）', 'S3 を通さない', '元のサービスが対応している')], hi=1),
 quiz=[('ALB のアクセスログが、S3 に 5 分ごとに置かれる。置かれたらすぐに整え、OpenSearch Service で検索したい。急に増えても失わず、失敗した分だけやり直したい。どうするか。',
  [('S3 のイベント通知を SQS に送り、Lambda で読んで OpenSearch に書く。失敗はデッドレターキューへ', 'ためてから処理するので、増えても失いません。'), ('EC2 の cron で、毎晩 S3 の一覧を取る', 'すぐには見えず、やり直しも難しくなります。'), ('S3 のレプリケーションで、OpenSearch に送る', 'レプリケーションの先は、S3 のバケットです。'), ('CloudTrail のデータイベントを、OpenSearch に送る', '置いた記録だけで、ログの中身は届きません。')]),
  ('S3 に置かれた画像を Lambda で縮小し、同じバケットの thumb/ に保存した。数分で、呼び出しが何万回にもなった。通知は、すべての作成を対象にしている。どうするか。',
  [('通知を raw/ だけに絞るか、出力を別のバケットにする', '書き出したファイルが、また通知を起こしていました。'), ('Lambda の同時実行を増やす', '繰り返しが、速くなるだけです。'), ('S3 のバージョニングを無効にする', '新しいファイルの通知は、止まりません。'), ('Lambda のタイムアウトを短くする', '呼び出しの数は、減りません。')])]),

dict(skill='4.3.5', wrong='担当者が 1 台ずつ入れる', right='起動したら自動で入れる',
 need='新しいサーバーにも、管理と監視のエージェントが、必ず入っているようにしたい',
 L=[('ec2', '新しい 40 台', ''), ('users', '手順書で導入', ''), ('ci-warn', '11 台が無監視', '')], Lc=['名前と版がばらばら', '止まっても気付かない'],
 R=[('imagebuilder', '⑤ AMI に入れる', ''), ('ssm', 'そろえる', '30 分ごと'), ('config', '漏れを見つける', '')], Rc=['無監視 0 台', '版は自動で更新'],
 prob='セールの前に増やした 40 台のうち、11 台にエージェントがなく、ディスクが満杯でも通知が来なかった',
 key='「すべての EC2 にエージェントを、続けて」→ State Manager の関連付け（タグで対象を決める）',
 kw=('SSM で、CloudWatch エージェントを入れて設定する', 'AWS-ConfigureAWSPackage で入れ、AmazonCloudWatch-ManageAgent で設定を読ませる', 'SSM Agent は、多くの公式の AMI に最初から入っている'),
 story='ログの処理が自動になり、画面にサーバーの一覧を出しました。すると、数が合いません。1,280 台あるはずが、11 台足りないのです。セールの前に急いで増やした台で、エージェントを入れ忘れていました。見えないので、忘れたことにも気付けません。',
 fig=dict(title='|作る・そろえる・見つける|の 3 段',
  groups=[('acct2', '本番', 1, 0, 3, 2)],
  nodes=dict(i=('imagebuilder', 'AMI', 'エージェント入り', 0, 0), t=('asg', '起動', '', 1, 0), e=('ec2', '新しい台', '', 2, 0), s=('ssm', 'State Manager', '30 分ごと', 0, 1), a=('ssm', '1. 入れる', 'パッケージ', 1, 1), b=('ssm', '2. 設定を読む', 'パラメータ', 2, 1), c=('ci-check', '3. 動いているか', '', 3, 1), g=('config', 'Config ルール', '管理されていない台', 1, 2), h=('ci-list', '起動の数と比べる', '', 2, 2), n=('sns', '担当へ', '', 4, 2), m=('cloudwatch', '全台の画面', '', 4, 1), r=('iam', 'ロール', '起動テンプレート', 3, 0), u=('ssm', '自動で更新', 'SSM Agent', 0, 2)),
  edges=[('i', 't', 1, ''), ('t', 'e', None, ''), ('r', 'e', None, ''), ('s', 'a', 2, ''), ('a', 'b', None, ''), ('b', 'c', 3, ''), ('c', 'm', None, ''), ('u', 'g', None, ''), ('g', 'h', 4, ''), ('h', 'n', 5, '')],
  steps=['エージェントを入れた AMI から起動します。ロールは、起動テンプレートで付けます。', '古い AMI の台にも、30 分ごとに入れます。入っていれば、何も変えません。', '設定を読ませ、動いていることを確かめます。', '管理されていない台を、Config で見つけます。', '起動した数と、画面の数を比べ、違えば知らせます。']),
 code=dict(title='|入れる・設定する|を続ける', sec='AWS CloudFormation ・ State Manager', cap='タグの付いた台に、エージェントを入れて設定するもの', lang='yaml',
  src='''Install:
  Type: AWS::SSM::Association
  Properties:
    Name: AWS-ConfigureAWSPackage
    Targets: [ { Key: "tag:Monitor", Values: [ "yes" ] } ]
    ScheduleExpression: rate(1 day)
    Parameters:
      { action: [ Install ], name: [ AmazonCloudWatchAgent ] }
Configure:
  Type: AWS::SSM::Association
  DependsOn: Install
  Properties:
    Name: AmazonCloudWatch-ManageAgent
    Targets: [ { Key: "tag:Monitor", Values: [ "yes" ] } ]
    ScheduleExpression: rate(30 minutes)
    ApplyOnlyAtCronInterval: false
    Parameters:
      action: [ configure ]
      optionalConfigurationSource: [ ssm ]
      optionalConfigurationLocation: [ AmazonCloudWatch-linux ]
      optionalRestart: [ "yes" ]''', marks=[(4, 'Package', 'エージェントを、パッケージとして入れます。'), (16, 'false', '新しい台には、予定を待たずに、すぐ当てます。'), (20, 'linux', '設定を置いたパラメータの名前です。AmazonCloudWatch- で始めると、管理ポリシーで読めます。')]),
 table=dict(title='エージェントの問題を、|見える症状|で分ける', cols=['症状', '原因', '直し方'], rows=[('管理ノードに出ない', 'ロール・通信・SSM Agent', 'ロールと HTTPS の出口'), ('SSM は動くが、数値がない', 'CloudWatch エージェントが未導入', 'State Manager で入れる'), ('一部の数値だけない', '設定のファイル', 'パラメータを直して読ませる'), ('ログだけない', 'ファイルの場所・権限', 'file_path と logs の権限'), ('ある日から止まった', 'ディスク・メモリ・版', '再起動・更新')], hi=1),
 quiz=[('Auto Scaling で増えるすべての EC2 に、CloudWatch エージェントを自動で入れ、共通の設定を読ませ、後から設定を変えても反映したい。どうするか。',
  [('設定をパラメータストアに置き、State Manager の関連付けで、導入と設定をタグの付いた台にくり返し当てる', '新しい台にも、設定の変更にも、自動で対応できます。'), ('ユーザーデータで入れ、設定もその中に書く', '起動の後の変更が、反映されません。'), ('Run Command を、担当者が必要なときに動かす', '新しい台で、漏れが出ます。'), ('CloudWatch の詳細モニタリングを有効にする', 'エージェントの数値は、増えません。')]),
  ('プライベートサブネットの EC2 が、Systems Manager に出てこない。ロールは正しく、SSM Agent も動いている。このサブネットには、NAT も VPC エンドポイントもない。どうするか。',
  [('ssm・ssmmessages・ec2messages のインターフェイスエンドポイントを作り、443 番の通信を許可する', 'エージェントが、サービスに届く道がありません。'), ('セキュリティグループで、22 番の受信を許可する', 'Systems Manager は、SSH を使いません。'), ('S3 のゲートウェイエンドポイントだけを作る', 'パッケージの取得には要りますが、管理の通信は通りません。'), ('SSM Agent を、入れ直す', '動いていて、通信の道の問題です。')])]),

dict(skill='4.3.6', wrong='違反の一覧をメールする', right='見つけたら自動で直す',
 need='直し方の決まっている違反は、数分で自動で直し、危ない直し方だけ人が決めたい',
 L=[('config', '違反 412 件', ''), ('sns', '毎朝メール', ''), ('ci-warn', '直るまで 19 日', '')], Lc=['同じ違反が戻る', '担当が分からない'],
 R=[('config', '⑥ ルール', ''), ('ssm', '修復の手順', '専用ロール'), ('ci-check', 'もう一度評価', '')], Rc=['公開は 4 分で閉じる', '例外はタグと期限'],
 prob='S3 の公開を許す設定が見つかってから直るまで、平均 19 日かかり、その間、請求書の写しがだれでも見られた',
 key='「Config の違反を自動で直す」→ 修復アクション（SSM Automation のランブック）を自動にする',
 kw=('Config ルールで見つけた違反を、コードを書かずに直す', 'マネージドの Automation ランブックを、修復アクションに設定', '最初から防ぐなら、SCP・制御・CloudFormation Hooks'),
 story='全台が見えるようになり、設定の違反も数えられるようになりました。412 件です。毎朝、一覧のメールが届きますが、直るまで平均 19 日かかっていました。中には、請求書の写しがだれでも見られるバケットもありました。',
 fig=dict(title='|自動・承認・防止|の 3 つに分ける',
  groups=[('acct2', '各アカウント', 0, 0, 3, 2)],
  nodes=dict(b=('s3', 'バケット', '公開に変更', 0, 1), c=('config', 'Config', '変更を評価', 1, 1), a=('ssm', '自動で直す', '公開を閉じる', 2, 0), m=('ssm', '承認して直す', 'SG の変更', 2, 1), x=('ci-list', '例外', 'タグと期限', 1, 0), l=('iam', '修復のロール', '必要な操作だけ', 3, 0), r=('ci-check', 'もう一度評価', '', 3, 1), f=('sqs', '5 回失敗', '人へ', 2, 2), t=('ci-chat', '担当の部屋', '直した内容', 4, 1), p=('orgs', '防ぐ', '同じ違反が続くとき', 4, 0), g=('cloudtrail', 'だれが変えたか', '', 1, 2)),
  edges=[('b', 'c', 1, ''), ('x', 'c', None, ''), ('c', 'a', 2, ''), ('c', 'm', 3, ''), ('l', 'a', None, ''), ('m', 'r', None, ''), ('r', 't', 4, ''), ('m', 'f', None, ''), ('c', 'g', None, ''), ('t', 'p', 5, '')],
  steps=['バケットの設定が変わると、数分で評価します。', '安全に直せるものは、自動で直します。', '通信を切るかもしれない直し方は、承認してから行います。', 'もう一度評価し、直ったことを確かめて、担当に知らせます。', '同じ違反が続くなら、SCP などで、最初からできなくします。']),
 code=dict(title='|回数の上限つき|で、自動で直す', sec='AWS CloudFormation ・ AWS Config の修復', cap='公開されたバケットを見つけ、公開を閉じるもの', lang='yaml',
  src='''NoPublicRead:
  Type: AWS::Config::ConfigRule
  Properties:
    ConfigRuleName: s3-no-public-read
    Scope: { ComplianceResourceTypes: [ AWS::S3::Bucket ] }
    Source: { Owner: AWS,
      SourceIdentifier: S3_BUCKET_PUBLIC_READ_PROHIBITED }
ClosePublic:
  Type: AWS::Config::RemediationConfiguration
  Properties:
    ConfigRuleName: !Ref NoPublicRead
    TargetType: SSM_DOCUMENT
    TargetId: AWS-DisableS3BucketPublicReadWrite
    Automatic: true
    MaximumAutomaticAttempts: 5
    RetryAttemptSeconds: 120
    Parameters:
      S3BucketName: { ResourceValue: { Value: RESOURCE_ID } }
      AutomationAssumeRole:
        StaticValue: { Values: [ !GetAtt FixRole.Arn ] }''', marks=[(13, 'AWS-Disable', 'AWS が用意したランブックです。先に一覧から探します。'), (14, 'true', 'false なら、人が始めるまで待ちます。'), (15, '5', '5 回直しても違反のままなら止めます。だれかのしくみと、直し合いになるのを防ぎます。')]),
 table=dict(title='違反への対応を、|直す危なさ|で分ける', cols=['違反', '対応', '理由'], rows=[('S3 の公開', '自動で直す', '閉じても、影響が小さい'), ('暗号化されていない新しい EBS', '防ぐ（既定の暗号化）', '後から直すのは手間'), ('SSH を全体に公開', '承認して直す', '使っている人がいるかもしれない'), ('タグがない', '通知し、期限で止める', '値は人しか知らない'), ('記録の停止', '防ぐ（SCP）', '起きてはいけない')], hi=0),
 quiz=[('AWS Config で、暗号化されていない通信を許す S3 のバケットポリシーを見つけた。見つけたら、コードを書かずに自動で直したい。どうするか。',
  [('ルールの修復アクションに、合う Systems Manager Automation のランブックを設定し、自動の修復を有効にする', '評価と修復が、設定だけでつながります。'), ('Config の結果を、S3 に出力する', '記録が残るだけで、直りません。'), ('CloudTrail で、バケットの作成を記録する', '記録で、修復は行いません。'), ('GuardDuty の S3 の保護を有効にする', '怪しい利用を見つけるもので、ポリシーは直しません。')]),
  ('自動の修復を有効にしたが、違反のバケットが直らない。修復の状態は「失敗」で、Automation の実行には AccessDenied がある。どうするか。',
  [('AutomationAssumeRole のロールに、S3 の設定を変える権限と、ssm.amazonaws.com からの信頼を付ける', 'ランブックは、このロールの権限で動きます。'), ('Config のレコーダーのロールに、管理者の権限を付ける', '評価の側のロールで、修復には使われません。'), ('試す回数を、10 回に増やす', '権限がないので、10 回とも失敗します。'), ('ルールの種類を、定期の評価に変える', '評価は、できています。')])]),

dict(skill='4.3.7 4.3.K4', wrong='サーバーの中だけで確かめる', right='外と中の両方から確かめる',
 need='利用者から見て使えるかを確かめ、使えない入口から自動で外したい',
 L=[('ec2', '中の確認', 'OK'), ('r53', 'ヘルスチェックなし', ''), ('ci-warn', '証明書の期限切れ', '')], Lc=['中からは正常', '外からは 51 分使えない'],
 R=[('r53', '⑦ 外から', '世界の複数の場所'), ('alb', '入口から', '10 秒ごと'), ('synthetics', '注文の試し', '')], Rc=['30 秒で気付く', '中の DB も見る'],
 prob='サーバーの中の確認は正常のまま、入口の証明書の期限が切れ、外の利用者は 51 分間、何もできなかった',
 key='「プライベートなリソースの状態で、DNS を切り替える」→ CloudWatch アラームに基づく Route 53 のヘルスチェック',
 kw=('複数の確認のうち、2 つ以上が正常なら正常とする', '計算されたヘルスチェック', 'Route 53 の確認の元の IP を、入口の許可に入れる'),
 story='設定の違反は、数分で直るようになりました。最後の夜の呼び出しは、少し変わっていました。サーバーも画面も、全部が緑です。でも客は、何もできません。入口の証明書の期限が切れていて、中からの確認では、それが見えなかったのです。',
 fig=dict(title='|外・入口・中|の 3 か所で確かめる',
  groups=[('acct2', '本番', 2, 0, 4, 2)],
  nodes=dict(w=('internet', '世界の確認の元', '', 0, 1), r=('r53', 'Route 53', 'HTTPS と文字', 1, 1), c=('ci-list', '計算の確認', '2 つ以上が正常', 1, 0), a=('alb', 'ALB', '/ready', 2, 1), e=('ecs', 'アプリ', '', 3, 1), d=('rds', 'DB', '外から見えない', 4, 1), m=('cloudwatch', 'DB のアラーム', '', 4, 0), h=('r53', 'アラームの確認', '', 3, 0), s=('synthetics', '注文の試し', '5 分ごと', 1, 2), k=('ci-key', '証明書の残り', '30 日で通知', 2, 2), p=('ci-check', 'コンテナの確認', '', 3, 2), f=('ci-loop', '別の入口へ', '', 0, 0)),
  edges=[('w', 'r', 1, ''), ('r', 'a', None, ''), ('a', 'e', 2, ''), ('e', 'd', None, ''), ('d', 'm', 3, ''), ('m', 'h', None, ''), ('h', 'c', 4, ''), ('r', 'c', None, ''), ('c', 'f', None, ''), ('s', 'k', 5, ''), ('e', 'p', None, '')],
  steps=['世界の複数の場所から、HTTPS で確かめます。証明書の問題も見つかります。', 'ALB は、台ごとに /ready を確かめます。', '外から見えない DB は、アラームの状態で判断します。', '複数の結果をまとめ、使えなければ別の入口に切り替えます。', '注文の流れも、本物の画面で試します。証明書の残りの日数も見ます。']),
 code=dict(title='|外からと、中の状態|をまとめる', sec='AWS CloudFormation ・ Route 53 のヘルスチェック', cap='入口の確認と、DB のアラームを、1 つにするもの', lang='yaml',
  src='''Outside:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: HTTPS_STR_MATCH, SearchString: '"ready":true',
        FullyQualifiedDomainName: api.minato.example,
        ResourcePath: /ready, RequestInterval: 10,
        FailureThreshold: 3, EnableSNI: true }
Inside:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: CLOUDWATCH_METRIC,
        AlarmIdentifier: { Name: db-down, Region: ap-northeast-1 },
        InsufficientDataHealthStatus: LastKnownStatus }
Both:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: CALCULATED, HealthThreshold: 2,
        ChildHealthChecks: [ !Ref Outside, !Ref Inside ] }''', marks=[(5, 'STR_MATCH', '200 だけでなく、中の文字も確かめます。先頭の 5,120 バイトの中にある文字です。'), (13, 'CLOUDWATCH', 'プライベートな物は外から見えないので、アラームで代わりに判断します。'), (20, 'CALCULATED', '2 つとも正常なら、正常とします。')]),
 table=dict(title='ヘルスチェックを、|確かめる場所|で選ぶ', cols=['しくみ', '確かめる場所', '外れるとどうなるか'], rows=[('Route 53', '世界の複数の場所から', 'DNS の答えから外す'), ('ALB・NLB', 'VPC の中から、台ごとに', '要求を送らない'), ('Auto Scaling', 'EC2・ELB の結果', '台を入れ替える'), ('ECS のコンテナ', 'コンテナの中', 'タスクを作り直す'), ('Synthetics', '画面の操作', '知らせる（外しはしない）')], hi=0),
 quiz=[('プライベートサブネットのアプリに、Route 53 のフェイルオーバーを設定したい。Route 53 のヘルスチェックは、インターネットから確かめるので届かない。どうするか。',
  [('アプリの状態の CloudWatch アラームを作り、そのアラームに基づくヘルスチェックを使う', '外から届かなくても、アラームの状態で判断できます。'), ('アプリに、パブリック IP を付ける', '確かめるために、公開することになります。'), ('ヘルスチェックの間隔を、30 秒にする', '間隔を変えても、届きません。'), ('加重ルーティングだけを使う', '状態を見ないので、使えない所にも案内します。')]),
  ('Route 53 のヘルスチェックを、ALB の入口に付けた。利用者は問題なく使えるのに、いつも「異常」になる。ALB のセキュリティグループは、会社の拠点の IP だけを許可している。どうするか。',
  [('Route 53 のヘルスチェッカーの IP の範囲を、受信の許可に加える', '確かめる通信が、断られています。AWS 管理のプレフィックスリストも使えます。'), ('失敗のしきい値を、10 回にする', '毎回断られるので、変わりません。'), ('ALB のヘルスチェックのパスを変える', 'ALB から台への確認で、別のものです。'), ('TTL を短くする', '答えの残る時間で、確認の結果は変わりません。')])])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', 'アラームから、動作と通知を始める'), ('eventbridge', 'Amazon EventBridge', '出来事を型で選び、整えて届ける'), ('sns', 'Amazon SNS', '重さと担当で、通知を分ける'), ('lambda', 'AWS Lambda', '届いたログの変換・小さな処理'), ('config', 'AWS Config', '違反を見つけ、修復を始める'), ('ssm', 'AWS Systems Manager', 'エージェントの導入・修復の手順'), ('r53', 'Amazon Route 53', '外から確かめ、入口を切り替える'), ('rds', 'Amazon RDS', 'ディスクの自動の増加')]
SOURCES = [D + x for x in ('AmazonCloudWatch/latest/monitoring/UsingAlarmActions.html|CloudWatch：EC2 のアラームアクション', 'AWSEC2/latest/UserGuide/ec2-instance-recover.html|EC2：自動復旧', 'AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html|RDS：ストレージの自動スケーリング', 'AmazonECS/latest/developerguide/cluster-auto-scaling.html|ECS：クラスターの自動スケーリング', 'eventbridge/latest/userguide/eb-event-patterns.html|EventBridge：イベントパターン', 'AmazonS3/latest/userguide/EventNotifications.html|S3：イベント通知', 'systems-manager/latest/userguide/state-manager-associations.html|State Manager：関連付け', 'AmazonCloudWatch/latest/monitoring/install-CloudWatch-Agent-on-EC2-Instance-fleet.html|CloudWatch エージェント：SSM での導入', 'config/latest/developerguide/remediation.html|AWS Config：修復', 'Route53/latest/DeveloperGuide/health-checks-types.html|Route 53：ヘルスチェックの種類')]
