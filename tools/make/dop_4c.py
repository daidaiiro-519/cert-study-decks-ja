# -*- coding: utf-8 -*-
"""DOP-C02 分野4 その3（タスク 4.3：複雑な環境の監視とイベント管理の自動化）の原稿。"""
META = dict(gl_per=10,
 id='dop-4c',
 task='4.3',
 title='監視からの自動化',
 part_title='分野4 その3',
 task_ja='複雑な環境の監視とイベント管理を自動化する',
 hero=('気付いた後の作業を、', '人から渡す'),
 hero_sub='Amazon CloudWatch・Amazon EventBridge・Amazon SNS・AWS Lambda・AWS Config・AWS Systems Manager・Amazon Route 53',
 intro='通知は 1 日 6 件に減りましたが、夜間の呼び出しは月 31 回あります。障害への対応を、アラーム・イベント・設定のルールを使って自動化します。',
 how_title='イベント管理は、|検知 → 自動対応 → 通知|の順に設計する',
 how=[('1. 検知', 'blue', 'cloudwatch:CloudWatch アラーム|数値の変化 -> config:AWS Config|設定の違反', ['数値の変化は、アラームで検知します。', '操作と状態の変化は、イベントで検知します。', '設定の違反は、Config ルールで評価します。']), ('2. 自動対応', 'purple', 'ssm:Automation|修復のランブック -> lambda:AWS Lambda|独自の処理', ['EC2 は、アラームのアクションで復旧します。', '容量は、自動スケーリングで増やします。', '設定の違反は、ランブックで修復します。']), ('3. 通知', 'green', 'eventbridge:EventBridge|担当のイベント -> sns:Amazon SNS|担当別のトピック', ['人の判断が必要な障害だけを通知します。', '通知先は、重大度と担当で分けます。', '配信の失敗は、別のキューに保存します。'])],
 goal='夜間の呼び出しを、月 31 回から 3 回に減らした構成',
 back='7 つの間違いを直した構成',
 closing=('定型の対応は自動化し、', '判断が要る障害を通知する'),
 rules=[('AWS が用意したアクションを先に使う', 'EC2 の復旧と RDS の容量の追加は、設定だけでできる'), ('ポーリングを、イベントパターンに変える', '必要なイベントだけを選び、担当チームに通知する'), ('自動対応の失敗も検知できるようにする', 'デッドレターキューと Config の再評価で確認する')],
 next='次は「分野5 その1・イベントの処理」（タスク 5.1）',
 terms={'アラームアクション': 'CloudWatch アラームの状態が変わったときに、自動で実行する動作。通知・復旧・関数の呼び出しなど', 'システムステータスチェック': 'EC2 を動かす AWS の側（電源・ネットワーク・ホスト）の障害を検出する、EC2 のチェック', 'recover': '障害のある EC2 を、同じ ID と IP アドレスのまま、別のホストで起動するアラームのアクション', '簡易自動復旧': 'ホストの障害のとき、対応するインスタンスタイプの EC2 を自動で復旧する、既定の機能', '最大ストレージしきい値': 'RDS が、ストレージを自動で増やすときの上限の容量', 'ストレージの自動スケーリング': 'RDS の空き容量が減ったときに、ストレージを自動で増やす機能', 'マネージドスケーリング': 'ECS が、配置できないタスクに合わせて、EC2 の台数を自動で変更する機能', 'デフォルトのイベントバス': '各アカウントに最初からあり、AWS のサービスのイベントを受け取る EventBridge のバス', 'イベントパターン': 'EventBridge のルールで、受け取るイベントを、発生元や値で選ぶ条件', '入力トランスフォーマー': 'EventBridge で、イベントから必要な値を取り出し、ターゲットに送る文を作成する機能', '関連付け': 'State Manager で、SSM ドキュメント・対象のサーバー・スケジュールを組み合わせた設定', '修復アクション': 'AWS Config のルールに設定する、違反を直すための Automation ランブック', '修復の例外': 'AWS Config で、指定したリソースを自動修復の対象から外す設定', 'canary': 'お客様と同じ操作を定期的に実行し、サイトの状態を確認するスクリプト。CloudWatch Synthetics で作成する', '計算されたヘルスチェック': '複数の Route 53 のヘルスチェックの結果を集約して、正常か異常かを決めるヘルスチェック', 'Allow': '再帰ループの検出の設定値。ループを検出しても、関数の呼び出しを停止しない（既定は Terminate）', 'デフォルトのホスト管理設定': 'IAM インスタンスプロファイルがない EC2 も、Systems Manager で管理できるようにする設定', 'ポーリング': '変化がないかを、一定の間隔でくり返し確認する方法'},
 d_how='''章 タスク 4.3 で問われるのは、アラームのアクション、自動スケーリング、イベントパターン、S3 のイベント、エージェントの導入、Config の修復、ヘルスチェックです。
章 共通する考え方は「同じ対応を 2 回以上、人が行わない」です。直し方が決まった障害は自動で対応し、人には判断が必要な障害だけを通知します。
読 左の列から順に設計します。検知の種類（数値・イベント・設定）が決まると、使うサービスと自動対応の方法が決まります。''',
 d_task='''章 アラームの EC2 アクションと、RDS・DynamoDB・ECS の自動スケーリングで、人の作業を減らします。
章 EventBridge と S3 イベント通知で、変化が起きたときだけ処理を実行します。
章 State Manager・AWS Config・ヘルスチェックで、導入漏れと違反と停止を検知し、自動で対応します。
読 ケース 1・2 が障害と容量への対応、ケース 3・4 がイベント駆動の処理、ケース 5・6 がサーバーと設定の管理、ケース 7 が外部からの監視です。''',
 goal_g='''
 u=users:お客様 | r=r53:Amazon Route 53／外部のヘルスチェック#7 | a=alb:Application Load Balancer／通販のサイト | e=ec2:Amazon EC2／エージェント入り#1,5 | d=rds:Amazon RDS／ストレージを自動で増加#2
 . | y=synthetics:CloudWatch Synthetics／TLS 証明書の確認#7 | b=s3:Amazon S3／アクセスログ#4 | s=ssm:State Manager／エージェントの導入#5 | w=cloudwatch:CloudWatch アラーム／復旧と通知#1
 . | l=lambda:AWS Lambda／ログの変換#4 | q=sqs:Amazon SQS／ログのキュー#4 | c=config:AWS Config／違反の評価#6 | n=sns:Amazon SNS／担当別のトピック#1
 . | o=opensearch:Amazon OpenSearch Service／ログの検索 | m=ssm:Systems Manager Automation／違反の修復#6 | . | v=eventbridge:Amazon EventBridge／イベントパターン#3
 [cloud] r y a e d b s w o l q c n m v
 u>r; r>a; a>e; e>d; a>b; b>q; q>l; l>o; s>e; e>w dash both; w>n; c>m; c>v; v>n; y>a''',
 d_goal='''章 月 31 回の夜間の呼び出しは、自動の復旧と修復で 3 回になりました。通知は、担当のチームだけに届きます。
章 残る 3 回は、注文の失敗のように、人の判断が必要な障害です。
読 上の段がお客様のリクエストの経路、右の列が検知と通知です。CloudWatch アラームと EventBridge の通知は、担当別の SNS のトピックに集まります。
読 中央の S3 から、SQS と Lambda へ進む線が、ログの処理です。AWS Config が見つけた違反は、下の段の Automation が修復します。''',
 names={'EC2 アクション': ('CloudWatch アラームから、EC2 インスタンスの復旧・再起動・停止・終了を実行する機能', 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingAlarmActions.html')},
 no=('環境', '分類', 'コンソール', '予測', 'バージョン', 'アカウント', 'タスク', 'コマンド', 'OS', 'URL', 'トリガー', 'デフォルト'))
CASES = [
dict(skill='4.3.K3 4.3.2',
 t='CloudWatch の|アラームアクション|で、EC2 を自動で復旧する',
 wrong='すべてのアラームを全員に通知する',
 right='自動復旧と重大度別の通知に分ける',
 need='EC2 の障害は自動で復旧し、人の判断が必要な障害だけを担当者に通知したい',
 cmp='''
 e=ec2:Amazon EC2／在庫管理アプリ | w=cloudwatch:CloudWatch アラーム／ステータスチェック | .
 k+=tag:EC2 アクション／recover | n-=sns:Amazon SNS／1 つのトピック & m+=sns:Amazon SNS／重大度別のトピック | u-=users:運用チームの全員 & v+=users:担当者
 - e>w; w>n; n>u bad 月 31 回
 + e>w; w>k; k>e 自動で復旧; w>m; m>v''',
 prob='すべてのアラームを 1 つの SNS トピックで全員に送っていた。夜間の呼び出しは月 31 回で、多くは EC2 を再起動するだけの作業だった',
 key='「システムステータスチェックの失敗から、同じ ID と IP で復旧」→ CloudWatch アラームの recover アクション',
 kw=('使っていない EC2 を、コードを書かずに自動で停止したい', 'CloudWatch アラームの EC2 の stop アクション', 'CPU 使用率が低い状態の継続を条件にする'),
 d='''場 通知は 1 日 6 件に減りました。しかし、夜間の通知は運用チームの全員の携帯電話に届き、呼び出しは月 31 回あります。
場 多くは EC2 の障害でした。コンソールで再起動すれば終わる作業のために、全員が起こされていました。
し アラームのアクションには、SNS・Lambda・EC2・Auto Scaling・Systems Manager を、1 つの状態に 5 個まで指定できます。
し SNS のトピックは重大度で分けます。重大は担当者の SMS、通常は担当チームのメールに送ります。
ほ EC2 の簡易自動復旧は、対応するインスタンスタイプでは既定で有効です。recover アクションは、復旧の条件と通知先を自分で決めたいときに使います。
試 「Auto Scaling グループの EC2 が異常になった」→ recover ではなく、ヘルスチェックによるインスタンスの置き換えです。''',
 fig=dict(title='EC2 は|自動で復旧|し、注文の失敗だけを担当者に通知する', g='''
 s=cloudwatch:CloudWatch アラーム／システムの障害 | e=ec2:Amazon EC2／在庫管理アプリ | i=cloudwatch:CloudWatch アラーム／OS の応答なし | q=sns:Amazon SNS／通常のトピック | t=users:担当チーム
 f=ec2:Amazon EC2／店舗連携 | x=ssm:Run Command／古いログを削除 | l=lambda:AWS Lambda／削除を開始 | d=cloudwatch:CloudWatch アラーム／ディスク使用率 85% | .
 . | . | o=cloudwatch:CloudWatch アラーム／注文の失敗率 1% | h=sns:Amazon SNS／重大のトピック | u=users:オンコール担当者
 [region] * -t -u
 s>e 1 recover; i>e 2 reboot; d>l 3; l>x; x>f; i>q 4; d>q; q>t; o>h 5; h>u''', steps=['AWS の基盤の障害では、アラームの recover アクションが、EC2 を別のホストで復旧します。', 'OS が応答しない障害では、reboot アクションが、同じ EC2 を再起動します。', 'ディスク使用率が 85% を超えると、アラームが Lambda 関数を呼び出し、Run Command で古いログを削除します。', '自動で対応した結果は、通常のトピックからメールで送り、担当チームが翌朝に確認します。', '注文の失敗率が 1% を超えると、重大のトピックが、オンコール担当者に SMS を送ります。'], d='''し recover アクションでは、インスタンス ID・プライベート IP アドレス・Elastic IP アドレスが変わりません。メモリの内容は失われます。
し 注文の失敗率は、アプリが送るカスタムメトリクスです。ログの文字列から数える場合は、メトリクスフィルターで作成します。
ほ 複数のステップや承認が必要な対応は、Lambda 関数ではなく、Systems Manager Automation のランブックで実行します。
試 「メモリ使用率のアラームを作成したい」→ CloudWatch エージェントが必要です。EC2 の標準メトリクスには、メモリとディスクの使用率がありません。
注 Lambda 関数で同じ障害を何度も直しているなら、原因が残っています。実行回数も、メトリクスで確認します。'''),
 code=dict(title='|EC2 の復旧と再起動|を、2 つのアラームに設定する', sec='CloudFormation ・ CloudWatch', cap='基盤の障害では復旧し、OS の障害では再起動するアラームを定義したテンプレート', lang='yaml', src='''HostBroken:
  Type: AWS::CloudWatch::Alarm
  Properties:
    { Namespace: AWS/EC2, MetricName: StatusCheckFailed_System,
      Dimensions: [ { Name: InstanceId, Value: !Ref App } ],
      Statistic: Maximum, Period: 60, EvaluationPeriods: 2,
      Threshold: 1,
      ComparisonOperator: GreaterThanOrEqualToThreshold,
      AlarmActions: [ !Ref LowTopic,
        !Sub "arn:aws:automate:${AWS::Region}:ec2:recover" ],
      OKActions: [ !Ref LowTopic ] }
OsBroken:
  Type: AWS::CloudWatch::Alarm
  Properties:
    { Namespace: AWS/EC2, MetricName: StatusCheckFailed_Instance,
      Dimensions: [ { Name: InstanceId, Value: !Ref App } ],
      Statistic: Maximum, Period: 60, EvaluationPeriods: 3,
      Threshold: 1,
      ComparisonOperator: GreaterThanOrEqualToThreshold,
      AlarmActions: [ !Ref LowTopic,
        !Sub "arn:aws:automate:${AWS::Region}:ec2:reboot" ] }''', marks=[(4, '_System', 'AWS の基盤の障害です。別のホストで起動すると復旧します。'), (10, 'recover', 'ID・プライベート IP・Elastic IP は変わりません。'), (15, '_Instance', 'OS や設定の障害です。ホストを変えずに再起動します。')], d='''し `Period: 60` と `EvaluationPeriods: 2` で、2 分続けて失敗したときに ALARM の状態になります。
し `OKActions` は、アラームが OK に戻ったときのアクションです。復旧の完了を通知します。
ほ ステータスチェックには、アタッチ済みの EBS のチェックもあります。ボリュームへの I/O が完了しない障害を検出します。
注 評価期間は、復旧を 2 回、再起動を 3 回に分けます。2 つのアクションが同時に動くことを防ぐためです。'''),
 table=dict(title='アラームのアクションを、|障害の種類|で選ぶ', cols=['障害の種類', 'アクション', '注意点'], rows=[('AWS の基盤の障害', 'EC2 の recover', 'メモリの内容は失われる'), ('OS の応答なし', 'EC2 の reboot', '続く場合は、入れ替える'), ('負荷の増加', 'Auto Scaling のポリシー', '台数の上限を決める'), ('手順が決まった障害', 'Lambda 関数・OpsItem の作成', '処理の失敗も監視する'), ('人の判断が必要な障害', 'SNS のトピック', '担当と重大度で分ける')], hi=0, d='''し OpsItem は、Systems Manager の OpsCenter に作成する作業の記録です。関連するリソースと、対応の状況を残せます。
ほ EC2 のアプリケーションステータスチェックは、指定したポートとパスを 60 秒ごとに確認します。OS が正常で、アプリだけが応答しない障害を検出できます。
試 「インスタンスストアを使う EC2 が基盤の障害になった」→ 復旧するとデータが失われます。必要なデータは、EBS や S3 に保存しておきます。
注 recover と reboot のアクションを設定できるのは、1 つのインスタンスの EC2 のメトリクスに基づくアラームです。'''),
 quiz=[('Auto Scaling グループに入っていない 1 台の EC2 で、業務アプリが動いている。AWS の基盤の障害が 2 分続いたら、同じインスタンス ID とプライベート IP アドレスで自動で復旧し、指定の SNS トピックに通知したい。どうするか。', [('StatusCheckFailed_System のアラームに、recover アクションと SNS トピックを設定する', '別のホストで起動します。ID・プライベート IP アドレス・EBS ボリュームは変わりません。'), ('StatusCheckFailed_Instance のアラームに、reboot アクションと SNS トピックを設定する', 'OS の障害に使うアクションです。再起動ではホストが変わらず、基盤の障害は直りません。'), ('最小と最大を 1 台にした Auto Scaling グループに入れ、通知を設定する', '自動で復旧しますが、新しいインスタンスに置き換わるので、ID が変わります。'), ('AWS Backup で 1 時間ごとに AMI を作成し、障害のときに復元する', '復元すると新しいインスタンスになり、ID が変わります。復元も自動では始まりません。')], '基盤の障害は recover、OS の障害は reboot、Auto Scaling グループでは置き換えです。'), ('CloudWatch アラームのアクションに、Lambda 関数を直接指定した。アラームは ALARM の状態になるが、アクションに失敗し、関数が実行されない。どうするか。', [('関数のリソースベースのポリシーで、CloudWatch アラームからの呼び出しを許可する', 'プリンシパルに lambda.alarms.cloudwatch.amazonaws.com を指定します。'), ('関数の実行ロールに、cloudwatch:SetAlarmState の権限を追加する', '実行ロールは、関数が行う操作の権限です。関数の呼び出しは許可されません。'), ('アラームに IAM ロールを設定し、lambda:InvokeFunction を許可する', 'メトリクスのアラームには、アクション用の IAM ロールを設定する項目がありません。'), ('関数の予約された同時実行を増やす', 'スロットリングを防ぐ設定です。アラームからの呼び出しの許可は増えません。')], 'アラームから Lambda 関数を直接呼び出すには、関数のリソースベースのポリシーが必要です。')]),

dict(skill='4.3.1 4.3.K2',
 t='|RDS・DynamoDB・ECS| の容量を、自動で増やす',
 wrong='EC2 の台数だけを自動で増やす',
 right='データと実行環境の容量も増やす',
 need='EC2 の台数だけでなく、DB のストレージやコンテナの実行環境も、不足する前に増やしたい',
 cmp='''
 e=ec2:Amazon EC2／在庫管理アプリ | r-=rds:Amazon RDS／500 GiB で固定 & s+=rds:Amazon RDS／最大 2,000 GiB
 t=ecs:Amazon ECS／伝票のタスク | p-=ec2:Amazon EC2／台数を固定 & q+=ecs:ECS キャパシティープロバイダー／台数を自動で変更
 - e>r bad 空き 0; t>p bad 配置に失敗
 + e>s 自動で増加; t>q''',
 prob='在庫管理アプリの RDS のストレージを 500 GiB に固定していた。日曜の夜に空き容量がなくなり、書き込みが 2 時間失敗した',
 key='「RDS の空き容量の不足を、最も少ない運用の負担で防ぐ」→ ストレージの自動スケーリング（上限の容量も設定）',
 kw=('ECS のタスクが、EC2 のメモリ不足で配置できない', 'ECS キャパシティープロバイダー', 'タスクの数だけを増やしても、EC2 は増えない'),
 d='''場 夜間の通知は、担当者だけに届くようになりました。次の日曜の夜、在庫管理アプリの RDS のストレージが満杯になります。
場 会社では「自動スケーリングは設定済み」としていました。実際に自動だったのは、EC2 と Fargate のタスクの数だけでした。
し RDS は、空き容量が 10% 未満の状態が 5 分続くと、ストレージを増やします。増やす間も、DB は停止しません。
し DynamoDB のオンデマンドは、リクエスト数に合わせて自動で拡張します。容量を事前に計算する必要はありません。
ほ Aurora のストレージは、最初から自動で拡張します。読み取りの負荷は、リードレプリカの自動スケーリングで調整します。
試 「増えた RDS のストレージを減らしたい」→ ブルー/グリーンデプロイで、ストレージの小さい環境に切り替えます。''',
 fig=dict(title='|ECS・RDS・DynamoDB| の容量を増やし、上限の前に通知する', g='''
 t=ecs:Amazon ECS／伝票のタスク | c=ecs:ECS キャパシティープロバイダー／目標の使用率 90% | g=asg:Auto Scaling グループ／伝票の EC2 | w=cloudwatch:CloudWatch アラーム／最大台数の 80% | .
 i=ec2:Amazon EC2／在庫管理アプリ | r=rds:Amazon RDS／最大 2,000 GiB | . | n=sns:Amazon SNS／通常のトピック | u=users:担当チーム
 k=ecs:Amazon ECS／カート | d=dynamodb:Amazon DynamoDB／オンデマンド | . | x=cloudwatch:CloudWatch アラーム／上限の 80% | .
 [region] * -u
 t>c 1; c>g; i>r 2; k>d 3; g>w 4; w>n; d>x; x>n; r>n 5; n>u''', steps=['配置できないタスクがあると、キャパシティープロバイダーが、Auto Scaling グループの台数を増やします。', '在庫のデータが増え、空き容量が 10% 未満になると、RDS がストレージを増やします。', 'カートのリクエストが急に増えると、オンデマンドの DynamoDB が、上限の範囲で自動で拡張します。', 'EC2 の台数と DynamoDB のスループットが上限の 80% になると、アラームで通知します。', 'RDS は、ストレージが上限に近づくと、イベント通知を SNS のトピックに送ります。'], d='''し 目標の使用率を 90% にすると、EC2 の容量の 10% が空きます。新しいタスクは、EC2 の起動を待たずに配置できます。
し ECS のスケーリングは 2 段階です。Application Auto Scaling がタスクの数を、キャパシティープロバイダーが EC2 の台数を変更します。
ほ DynamoDB のプロビジョンドモードの自動スケーリングは、負荷を予測できる場合に向きます。急な増加では、拡張の前にスロットリングが起きます。
試 「EC2 の台数を減らすときに、実行中のタスクを止めたくない」→ キャパシティープロバイダーのマネージド終了保護です。
注 RDS のストレージを変更できるのは、24 時間に 4 回までです。大量のデータを入れる前には、手動で増やしておきます。'''),
 code=dict(title='|RDS・DynamoDB・ECS| の自動スケーリングと上限を設定する', sec='CloudFormation ・ 自動スケーリング', cap='ストレージ・スループット・EC2 の台数を自動で増やす設定のテンプレート', lang='yaml', src='''Db:
  Type: AWS::RDS::DBInstance
  Properties:
    { Engine: postgres, DBInstanceClass: db.m8g.xlarge,
      StorageType: gp3, AllocatedStorage: "500",
      MaxAllocatedStorage: 2000, MultiAZ: true,
      ManageMasterUserPassword: true, MasterUsername: app }
Cart:
  Type: AWS::DynamoDB::Table
  Properties:
    { BillingMode: PAY_PER_REQUEST, OnDemandThroughput:
        { MaxReadRequestUnits: 40000, MaxWriteRequestUnits: 20000 },
      KeySchema: [ { AttributeName: cartId, KeyType: HASH } ],
      AttributeDefinitions:
        [ { AttributeName: cartId, AttributeType: S } ] }
Hosts:
  Type: AWS::ECS::CapacityProvider
  Properties:
    AutoScalingGroupProvider:
      { AutoScalingGroupArn: !Ref HostAsg, ManagedScaling:
          { Status: ENABLED, TargetCapacity: 90 } }''', marks=[(6, 'MaxAllocatedStorage', '上限の容量です。設定しないと、ストレージは自動で増えません。'), (12, 'MaxReadRequestUnits', '不具合でリクエストが急増したときの、コストの上限になります。'), (21, 'TargetCapacity', 'EC2 の容量の 90% を使う設定です。既定は 100 で、空きがありません。')], d='''し `MaxAllocatedStorage` は、現在の容量より 26% 以上大きい値が推奨です。差が小さいと、上限に近いという通知がすぐに届きます。
し `OnDemandThroughput` は、オンデマンドのテーブルに設定する上限です。超えたリクエストは、スロットリングされます。
ほ キャパシティープロバイダーを作成しただけでは使われません。クラスターに関連付け、サービスのキャパシティープロバイダー戦略で指定します。
注 CloudFormation の外で RDS のストレージが増えると、テンプレートの `AllocatedStorage` と実際の値に差が出ます。'''),
 table=dict(title='自動で増える容量を、|サービス|ごとに比較する', cols=['サービス', '自動で増える容量', '設定する機能'], rows=[('Amazon EC2', 'インスタンスの台数', 'EC2 Auto Scaling'), ('Amazon RDS', 'ストレージ', 'ストレージの自動スケーリング'), ('Amazon Aurora', 'リードレプリカ・計算能力', 'Aurora Auto Scaling・Aurora serverless'), ('Amazon DynamoDB', '読み書きのスループット', 'オンデマンド・自動スケーリング'), ('ECS・EKS（EC2 で実行）', 'コンテナを実行する EC2', 'キャパシティープロバイダー・EKS Auto Mode')], hi=1, d='''し Aurora serverless は、ACU という単位で、CPU とメモリの量を負荷に合わせて変更します。
ほ EKS のノードを増やす方法は 3 つです。Cluster Autoscaler はノードグループの台数を変え、Karpenter は EC2 を直接起動します。EKS Auto Mode は、AWS がノードを管理します。
試 「コンテナを実行する EC2 を管理したくない」→ AWS Fargate です。EC2 の台数の自動スケーリングは不要になります。
注 どの自動スケーリングにも上限があります。サービスクォータの引き上げも、セールの前に申請します。'''),
 quiz=[('在庫のデータを保存する RDS for MySQL の容量が、月ごとに違う速さで増えている。空き容量の不足を、停止せず、最も少ない運用の負担で防ぎたい。ストレージの上限も決めたい。どうするか。', [('ストレージの自動スケーリングを有効にし、最大ストレージしきい値を設定する', '空き容量が減ると RDS が自動で増やします。上限の容量は超えません。'), ('FreeStorageSpace のアラームから Lambda 関数を呼び出し、DB のストレージを変更する', '実現できますが、関数の作成と保守が必要です。'), ('最初から、想定する最大の容量でストレージを作成する', '停止は防げますが、使わない容量の料金がかかり続けます。'), ('リードレプリカを追加し、読み取りのリクエストを分散する', '読み取りの負荷を減らす方法です。プライマリの空き容量は増えません。')], 'RDS のストレージは、自動スケーリングと上限の設定で管理します。'), ('ECS のサービスを EC2 で実行している。タスクの必要数を 12 から 20 に増やしたが、8 個が配置できない。サービスのイベントには、メモリの足りる EC2 がないと記録され、EC2 の台数は変わらない。どうするか。', [('マネージドスケーリングを有効にしたキャパシティープロバイダーを、サービスで使う', '配置できないタスクに合わせて、Auto Scaling グループの EC2 が増えます。'), ('Application Auto Scaling で、タスク数の最大値を増やす', 'タスクの数の上限です。配置できないタスクが、さらに増えます。'), ('タスク定義のメモリの値を増やす', '1 つのタスクに必要なメモリが増え、配置できる数が減ります。'), ('タスクの配置戦略を、binpack から spread に変更する', 'タスクを置く EC2 の選び方です。EC2 の台数は増えません。')], 'タスクの数と、タスクを実行する EC2 の台数は、別の自動スケーリングです。')]),

dict(skill='4.3.K1 4.3.4',
 t='|EventBridge| のルールで、必要な変化だけを通知する',
 wrong='5 分ごとに全アカウントを確認する',
 right='イベントパターンで変化を検知する',
 need='重要な操作と障害だけを、発生から数秒で、担当チームに分かる文で通知したい',
 cmp='''
 e=ec2:Amazon EC2／65 アカウントのリソース | l-=lambda:AWS Lambda／23 個の関数 & r+=eventbridge:EventBridge ルール／イベントパターン | n=sns:Amazon SNS／担当別のトピック
 . | s-=eventbridge:EventBridge Scheduler／5 分ごとに開始 | .
 - s>l; l>e bad 毎回確認; l>n
 + e>r 変化だけ; r>n 数秒''',
 prob='5 分ごとに 65 アカウントの状態を取得する関数が 23 個あった。99% の実行は変化がなく、ルートユーザーの利用の検知も最大 5 分遅れた',
 key='「特定の API の操作や状態の変化を通知する」→ EventBridge のイベントパターン（API の操作は CloudTrail 経由）',
 kw=('ルートユーザーのサインインを、すぐに通知したい', 'aws.signin の ConsoleLogin を選ぶルール', 'userIdentity.type が Root のイベントを選ぶ'),
 d='''場 容量の不足による障害は、なくなりました。運用チームの次の課題は、5 分ごとに動く 23 個の Lambda 関数です。
場 どの関数も、65 のアカウントの状態を取得して、前回と比較します。ほとんどの実行では、何も変わっていません。
し AWS のサービスは、状態の変化を、各アカウントのデフォルトのイベントバスに自動で送ります。
し API の操作は、CloudTrail を経由したイベントになります。操作の名前は、`detail.eventName` で選びます。
ほ EventBridge Scheduler は、決めた時刻に処理を開始する機能です。変化を条件にする処理には、EventBridge のルールを使います。
試 「ポーリングをやめる」「運用のコードを減らす」→ イベント駆動の設計です。''',
 fig=dict(title='|イベントパターン|で選び、理由を含む文に変換して通知する', g='''
 t=cloudtrail:AWS CloudTrail／API の操作 | d=eventbridge:EventBridge イベントバス／デフォルトのバス | b=eventbridge:EventBridge イベントバス／運用のバス | r=eventbridge:EventBridge ルール／注文のチーム用 | n=sns:Amazon SNS／注文のトピック
 e=ecs:Amazon ECS／タスクの停止 | . | . | q=sqs:デッドレターキュー／配信の失敗 | .
 . | . | . | . | u=users:注文のチーム
 [cloud] t d b r n e q [acct 65 のアカウント] t e d [acct 運用アカウント] b r n q
 t>d; e>d 1; d>b 2; b>r 3; r>n 4; n>u; r>q 5 bad''', steps=['ECS がタスクの停止を、CloudTrail が API の操作を、デフォルトのイベントバスに送ります。', '各アカウントのルールが、必要なイベントだけを、運用アカウントのイベントバスに転送します。', '運用アカウントのルールが、発生元と値の条件で、注文のチームのイベントを選びます。', '入力トランスフォーマーが、停止の理由を含む文を作成し、SNS で担当のチームに通知します。', '再試行しても配信できないイベントは、デッドレターキューに保存し、後で確認します。'], d='''し 転送のルールは、StackSets で全アカウントに配布します。運用アカウントのバスのポリシーで、`aws:PrincipalOrgID` が自社の組織のアカウントだけを許可します。
し 配信に失敗すると、既定では 24 時間、最大 185 回まで再試行します。
ほ EventBridge Pipes は、SQS や Kinesis などの 1 つのソースを、1 つのターゲットにつなぐ機能です。多数のアカウントのイベントを 1 か所に集めるには、バスとルールを使います。
試 「S3 の GetObject をルールで検知したい」→ CloudTrail の証跡で、データイベントを有効にします。
注 ルールで配信するカスタムイベントバスは、classic という種類です。新しい種類のバスは、ルールではなくサブスクライバーで配信します。'''),
 code=dict(title='|異常停止した ECS タスク|だけを選び、理由を通知する', sec='CloudFormation ・ EventBridge', cap='注文のサービスで異常停止したタスクを選び、通知の文に変換するルール', lang='yaml', src='''TaskStopped:
  Type: AWS::Events::Rule
  Properties:
    EventBusName: !Ref OpsBus
    EventPattern:
      source: [ aws.ecs ]
      detail-type: [ ECS Task State Change ]
      detail:
        lastStatus: [ STOPPED ]
        group: [ { prefix: "service:order" } ]
        stopCode: [ { anything-but: ServiceSchedulerInitiated } ]
    Targets:
      - Id: order-team
        Arn: !Ref OrderTopic
        DeadLetterConfig: { Arn: !GetAtt FailedEvents.Arn }
        InputTransformer:
          InputPathsMap: { t: $.detail.taskArn, a: $.account,
            why: $.detail.stoppedReason }
          InputTemplate: |
            "注文のタスクが停止しました。アカウント：<a>"
            "理由：<why>  タスク：<t>"''', marks=[(10, 'prefix', '前方一致の条件です。注文のサービスのタスクだけを選びます。'), (11, 'anything-but', 'デプロイやスケールインで停止したタスクを除きます。'), (16, 'InputTransformer', '必要な値を取り出し、担当者が読める文にします。')], d='''し `EventBusName` を省略すると、ルールはデフォルトのイベントバスに作成されます。転送先の運用のバスを指定します。
し イベントパターンの項目は、すべて一致したときだけ選ばれます。1 つの項目の中の複数の値は、どれか 1 つの一致で選ばれます。
し `InputPathsMap` で取り出した値を、`InputTemplate` の `<名前>` に入れます。取り出せる値は 100 個までです。
ほ 値の検索や計算が必要な場合は、ルールのターゲットを Lambda 関数にします。23 個の関数のうち、残した 4 個がこの種類です。
注 デッドレターキューには、EventBridge からの送信を許可するキューポリシーが必要です。'''),
 table=dict(title='イベント駆動の処理を、|開始の条件|で選ぶ', cols=['開始の条件', '使うサービス', '例'], rows=[('AWS のリソースの状態の変化', 'EventBridge のルール', 'ECS タスクの停止'), ('API の操作', 'EventBridge のルール（CloudTrail 経由）', 'セキュリティグループの変更'), ('S3 へのファイルの保存', 'S3 イベント通知・EventBridge', 'アクセスログの変換'), ('メトリクスのしきい値の超過', 'CloudWatch アラーム', '注文の失敗率の上昇'), ('決めた時刻', 'EventBridge Scheduler', '検証環境の夜間の停止')], hi=0, d='''し CloudWatch アラームの状態の変化も、EventBridge のイベントになります。複数のチームに配信する場合に使えます。
ほ SNS は、多数の宛先に同じ通知を送るサービスです。EventBridge は、イベントの内容で送り先を選べます。
試 「SaaS のイベントで、AWS の処理を開始したい」→ EventBridge のパートナーイベントソースです。
注 EventBridge のイベントは、2 回以上届くことがあります。同じイベントを 2 回処理しても、結果が変わらない処理にします。'''),
 quiz=[('セキュリティグループにインバウンドルールが追加されたら、変更した人の名前を含めて、数分以内に通知したい。運用の負担は最も少なくする。どうするか。', [('EventBridge のルールで AuthorizeSecurityGroupIngress を選び、SNS に送る', 'CloudTrail 経由のイベントに、操作した ID が含まれます。'), ('AWS Config のルールでセキュリティグループを評価し、違反を SNS に送る', '違反は通知できますが、評価の結果には、変更した人の名前が含まれません。'), ('VPC フローログを CloudWatch Logs に送り、メトリクスフィルターでアラームを作成する', '通信の記録です。設定の変更と、変更した人は分かりません。'), ('5 分ごとに Lambda 関数を実行し、前回のルールと比較する', '差分は分かりますが、変更した人が分からず、関数の保守も必要です。')], 'API の操作を通知するときは、CloudTrail 経由のイベントを EventBridge で選びます。'), ('東京リージョンに EventBridge のルールを作成し、IAM ユーザーの作成（CreateUser）を通知するようにした。イベントパターンは正しく、証跡も全リージョンで有効だが、ルールが一度も実行されない。どうするか。', [('バージニア北部リージョンにルールを作成し、必要なら東京のイベントバスに転送する', 'IAM はグローバルサービスで、イベントはバージニア北部に届きます。'), ('証跡で、データイベントの記録を有効にする', 'CreateUser は管理イベントです。すでに証跡に記録されています。'), ('SNS のトピックのポリシーで、EventBridge からの発行を許可する', '通知の配信に必要な設定です。ルールが実行されない原因ではありません。'), ('ルールに、デッドレターキューを設定する', '配信に失敗したイベントを保存します。ルールに一致しないイベントは残りません。')], 'IAM などのグローバルサービスの操作は、バージニア北部のルールで検知します。')]),

dict(skill='4.3.3',
 t='|S3 イベント通知と SQS| で、届いたログをすぐに処理する',
 wrong='ログを夜間にまとめて取り込む',
 right='届くたびに Lambda で変換する',
 need='S3 に届くアクセスログを、すぐに変換し、検索とアラームに使えるようにしたい',
 cmp='''
 b=s3:Amazon S3／アクセスログ | e-=ec2:Amazon EC2／夜間に 1 回だけ実行 & l+=lambda:AWS Lambda／変換と配信 | o=opensearch:Amazon OpenSearch Service／ログの検索
 . | q+=sqs:Amazon SQS／ログのキュー | .
 - b>e 9 万個; e>o bad 翌朝
 + b>q 通知; q>l; l>o 2 分''',
 prob='ALB と CloudFront の 1 日 9 万個のログを、夜間に 1 台の EC2 で取り込んでいたため、昼の攻撃が翌朝まで分からなかった',
 key='「S3 に届いたログを変換し、OpenSearch Service に配信する」→ S3 イベント通知 → Amazon SQS → Lambda',
 kw=('1 つのファイルの通知を、複数の処理で使いたい', 'S3 から EventBridge か SNS に送る', '1 つの通知を、複数の送信先に配信できる'),
 d='''場 5 分ごとの確認はなくなり、関数は 23 個から 4 個に減りました。次に残る大きな処理は、夜間のログの取り込みです。
場 昼に不正なアクセスが増えた日、担当者は翌朝の取り込みが終わるまで、ログを検索できませんでした。
し S3 は、オブジェクトの作成を、通常は数秒で SQS のキューに通知します。通知する範囲は、プレフィックスとサフィックスで絞れます。
し Lambda は、キューからメッセージを受け取ります。急にログが増えても、処理を待つ通知はキューに残ります。
ほ ALB のログは、2026 年 7 月から CloudWatch Logs と Data Firehose にも直接配信できます。加工が不要なら、この方法が簡単です。
試 「S3 の通知を SQS の FIFO キューに送れない」→ 送信先にできるのは標準キューだけです。EventBridge を経由すると、FIFO キューに送れます。''',
 fig=dict(title='届いたログを変換し、|検索・アラーム・分析|に配信する', g='''
 a=alb:Application Load Balancer／通販の Web | . | x=sqs:デッドレターキュー／5 回失敗した通知 | o=opensearch:Amazon OpenSearch Service／14 日分の検索
 . | b=s3:Amazon S3／元のログ | q=sqs:Amazon SQS／ログのキュー | l=lambda:AWS Lambda／ログの変換
 c=cloudfront:Amazon CloudFront／通販のサイト | . | p=s3:Amazon S3／分析用のログ | w=cloudwatch:Amazon CloudWatch Logs／攻撃のアラーム
 [acct 通販の本番アカウント] a c [acct ログアーカイブアカウント] b [acct 運用アカウント] q l o x p w
 a>b 1; c>b; b>q 2; q>l 3; l>o 4; l>w; l>p; q>x 5 bad''', steps=['ALB と CloudFront が、アクセスログを、ログアーカイブアカウントの S3 バケットに保存します。', 'S3 が、拡張子が .gz のファイルの作成だけを、運用アカウントの SQS のキューに通知します。', 'Lambda 関数が、通知を 10 件ずつ受け取り、ログを JSON に変換して、会員の種類を加えます。', '検索用は OpenSearch Service、アラーム用は CloudWatch Logs、分析用は別のバケットに送ります。', '5 回失敗した通知は、デッドレターキューに移します。関数を直した後に、元のキューに戻します。'], d='''し キューのポリシーで、S3 からの送信を許可します。`aws:SourceArn` にバケットの ARN を指定し、ほかのバケットからの送信を拒否します。
し 可視性タイムアウトは、関数のタイムアウトの 6 倍以上が推奨です。短いと、処理中の通知がもう一度渡されます。
ほ Amazon OpenSearch Ingestion は、S3 のログを OpenSearch Service に取り込むマネージドのパイプラインです。独自の加工が少なければ、関数の作成が不要になります。
試 「ログの加工なしで、必要なときだけ SQL で検索する」→ Amazon Athena です。OpenSearch Service のクラスターは不要です。
注 S3 の通知は、2 回届くことがあります。同じファイルを 2 回処理しても、検索の結果が重複しないようにします。'''),
 code=dict(title='|失敗したログの通知|だけを、キューから再処理する', sec='Python ・ AWS Lambda', cap='届いたログを変換し、失敗したメッセージの ID を返す Lambda 関数', lang='python', src='''import gzip, json, boto3
from urllib.parse import unquote_plus

s3 = boto3.client("s3")

def handler(event, context):
    failed = []
    for m in event["Records"]:
        try:
            body = json.loads(m["body"])
            for r in body.get("Records", []):   # s3:TestEvent は空
                name = r["s3"]["bucket"]["name"]
                key = unquote_plus(r["s3"]["object"]["key"])
                obj = s3.get_object(Bucket=name, Key=key)
                text = gzip.decompress(obj["Body"].read())
                rows = [to_json(x) for x in
                        text.decode().splitlines()]
                index(rows, doc_prefix=key)     # 同じ ID で上書き
        except Exception:
            failed.append({"itemIdentifier": m["messageId"]})
    return {"batchItemFailures": failed}''', marks=[(13, 'unquote_plus', '通知のキーは URL エンコードされています。元の名前に戻してから使います。'), (18, 'doc_prefix', 'ファイル名と行から ID を作成します。2 回届いても、重複しません。'), (21, 'batchItemFailures', '失敗したメッセージだけが、キューに戻ります。')], d='''し 一部の失敗を返すには、イベントソースマッピングの `FunctionResponseTypes` に `ReportBatchItemFailures` を設定します。
し 通知を設定すると、S3 が `s3:TestEvent` という確認用のメッセージを送ります。`Records` がないので、空のリストとして扱います。
ほ この設定がないと、1 件の失敗で、バッチの 10 件すべてがキューに戻ります。成功したログも、もう一度処理されます。
注 例外を捕捉して ID を返さないと、処理に成功したとみなされ、失敗した通知がキューから削除されます。'''),
 table=dict(title='S3 の通知の|送信先|を、処理の条件で選ぶ', cols=['送信先', '向いている条件', '注意点'], rows=[('Lambda 関数に直接', 'ファイルが少なく、処理が短い', '急な増加で同時実行数の上限に達する'), ('SQS → Lambda 関数', 'ファイルが多く、再処理が必要', 'キューのポリシーで S3 を許可'), ('SNS → 複数の SQS', '同じ通知を、複数の処理で使う', '標準のトピックだけに対応'), ('EventBridge', '細かい条件で、送信先を分ける', 'バケットで配信を有効にする')], hi=1, d='''し EventBridge への配信を有効にすると、バケットのすべてのイベントが届きます。オブジェクトのサイズやキーの条件は、ルールで設定します。
ほ 同じイベントの種類で、プレフィックスの範囲が重なる通知は、2 つ設定できません。複数の処理で使うときは、SNS か EventBridge で配信します。
試 「ファイルの内容の一部だけを、多数の関数で並列に処理する」→ Step Functions の分散マップです。
注 Lambda・SQS・SNS は、バケットと同じリージョンに作成します。'''),
 quiz=[('ALB と CloudFront のアクセスログを、S3 に保存している。届いたログに会員の種類を加え、数分以内に OpenSearch Service で検索したい。ログが急に増えても通知を失わず、失敗した分だけを再処理する。どうするか。', [('S3 イベント通知を SQS に送り、Lambda 関数で変換して書き込む。失敗した通知はデッドレターキューに移す', '通知がキューに残るので、急な増加でも失われず、失敗した分だけを再処理できます。'), ('S3 イベント通知から、変換と書き込みを行う Lambda 関数を直接呼び出す', '急な増加で同時実行数の上限に達します。6 時間以内に処理できない通知は失われます。'), ('EC2 で 1 時間ごとに S3 の一覧を取得し、新しいファイルを変換して書き込む', '検索できるまで、最大 1 時間かかります。失敗したファイルの管理も必要です。'), ('Amazon Athena で S3 のログを検索し、会員の表と結合する', '保存したログを直接検索する方法です。OpenSearch Service では検索できません。')], 'S3 → SQS → Lambda で、急な増加の吸収と、失敗した分の再処理ができます。'), ('S3 バケットの logs/ に届いたログを Lambda 関数で変換し、同じバケットの converted/ に保存した。Lambda から、再帰ループを検出して関数の呼び出しを停止したという通知が届いた。S3 の通知は、すべての作成が対象である。どうするか。', [('通知の対象をプレフィックス logs/ に限定するか、変換したログを別のバケットに保存する', '変換したファイルの保存が、次の通知を起こしていました。'), ('関数の再帰ループの検出を、Allow に変更する', '停止はなくなりますが、ループが続き、呼び出しの料金が増え続けます。'), ('S3 と Lambda 関数の間に、SQS のキューを追加する', 'キューを経由しても、変換したファイルの保存が、次の通知を起こします。'), ('関数の予約された同時実行を 1 に設定する', '処理の速さは下がりますが、ループは止まりません。')], '通知を受けた関数が同じ場所に書き込むと、ループになります。')]),

dict(skill='4.3.5',
 t='|State Manager| で、すべての EC2 にエージェントを導入する',
 wrong='手作業で 1 台ずつ導入する',
 right='State Manager で自動導入する',
 need='新しく起動した EC2 にも、SSM Agent と CloudWatch エージェントを必ず導入したい',
 cmp='''
 u-=users:サーバーの担当者 | e=ec2:Amazon EC2／新しい 40 台 | w=cloudwatch:Amazon CloudWatch／メトリクスとログ
 . | s+=ssm:State Manager／導入と設定を適用 | i+=ssm:Parameter Store／共通の設定
 - u>e 手作業; e>w bad 11 台が未送信
 + i>s; s>e 30 分ごと; e>w 全台''',
 prob='セール用に追加した EC2 40 台のうち、11 台に CloudWatch エージェントがなく、ディスクが満杯になっても通知されない状態だった',
 key='「増え続ける EC2 に、エージェントを自動で導入する」→ State Manager の関連付け（タグで対象を指定）',
 kw=('エージェントのない EC2 を、継続して見つけたい', 'AWS Config のマネージドルール', 'ec2-instance-managed-by-systems-manager など'),
 d='''場 ログを 2 分で検索できるようになり、監視の画面に、サーバーの一覧を追加しました。1,280 台のはずが、1,269 台しか表示されません。
場 セールの前に急いで追加した 40 台のうち、11 台で導入を忘れていました。メトリクスがないので、アラームも動きません。
し State Manager の関連付けは、作成の直後・予定の時刻・新しいインスタンスが対象になったときに実行されます。導入済みなら、何も変更しません。
ほ Run Command は、コマンドを 1 回だけ実行します。後から起動した EC2 には適用されません。
ほ CloudWatch のコンソールでも、タグのポリシーで CloudWatch エージェントを自動で導入できます。State Manager は、ほかのソフトウェアや設定にも使えます。
試 「起動の直後からログを送信したい」→ エージェント入りの AMI を作成します。State Manager の実行を待つ必要がありません。''',
 fig=dict(title='|AMI・State Manager・Config ルール|で、導入漏れをなくす', g='''
 i=imagebuilder:EC2 Image Builder／エージェント入りの AMI | s=ssm:State Manager／導入と設定 | p=ssm:Parameter Store／エージェントの設定 | . | .
 t=asg:Auto Scaling グループ／起動テンプレート | e=ec2:Amazon EC2／エージェントを実行 | w=cloudwatch:Amazon CloudWatch／メトリクスとログ | . | .
 . | c=config:Config ルール／エージェントの有無 | v=eventbridge:Amazon EventBridge／違反のルール | n=sns:Amazon SNS／基盤のトピック | u=users:基盤チーム
 [region] * -u
 i>t 1; t>e; s>e 2; p>s 3; e>w 4; c>e dash; c>v 5; v>n; n>u''', steps=['EC2 Image Builder が、エージェント入りの AMI を作成します。AMI は、起動テンプレートで指定します。', 'State Manager が、タグの付いた EC2 に、エージェントの導入と設定を適用します。', '設定は、Parameter Store の 1 つのパラメータから読み込みます。設定の違いがなくなります。', 'CloudWatch エージェントが、メモリとディスクのメトリクスと、ログを送信します。', 'Config ルールが、エージェントのない EC2 を見つけ、EventBridge と SNS で通知します。'], d='''し EC2 の IAM ロールには、マネージドポリシーの AmazonSSMManagedInstanceCore と CloudWatchAgentServerPolicy を付けます。
し `ec2-instance-managed-by-systems-manager` は、Systems Manager で管理されていない EC2 を違反にします。
し `ec2-managedinstance-applications-required` は、指定したソフトウェアがない EC2 を違反にします。SSM Agent がない EC2 は評価できないので、2 つを組み合わせます。
ほ SSM Agent は、Amazon Linux など、AWS が提供する多くの AMI に最初から入っています。CloudWatch エージェントは、別に導入します。
試 「AMI を作り直さずに、収集するログを追加したい」→ Parameter Store の設定を変更すると、次の適用で反映されます。'''),
 code=dict(title='|CloudWatch エージェント|を、タグの付いた EC2 に導入する', sec='CloudFormation ・ State Manager', cap='エージェントを導入する関連付けと、設定を適用する関連付けのテンプレート', lang='yaml', src='''Install:
  Type: AWS::SSM::Association
  Properties:
    Name: AWS-ConfigureAWSPackage
    Targets: [ { Key: "tag:Monitor", Values: [ "yes" ] } ]
    ScheduleExpression: rate(1 day)
    Parameters:
      action: [ Install ]
      name: [ AmazonCloudWatchAgent ]
Configure:
  Type: AWS::SSM::Association
  DependsOn: Install
  Properties:
    Name: AmazonCloudWatch-ManageAgent
    Targets: [ { Key: "tag:Monitor", Values: [ "yes" ] } ]
    ScheduleExpression: rate(30 minutes)
    Parameters:
      action: [ configure ]
      optionalConfigurationSource: [ ssm ]
      optionalConfigurationLocation: [ AmazonCloudWatch-linux ]
      optionalRestart: [ "yes" ]''', marks=[(4, 'AWS-ConfigureAWSPackage', 'エージェントのパッケージを導入する、AWS のドキュメントです。'), (5, 'tag:Monitor', '同じタグの EC2 が増えると、自動で対象に加わります。'), (20, 'AmazonCloudWatch-linux', '設定を保存した、Parameter Store のパラメータの名前です。')], d='''し パラメータの名前を `AmazonCloudWatch-` で始めると、CloudWatchAgentServerPolicy の権限だけで読み取れます。
し `DependsOn` が決めるのは、関連付けを作成する順番だけです。導入の前に設定が実行されて失敗しても、30 分後にもう一度適用されます。
ほ SSM Agent の更新には、AWS-UpdateSSMAgent ドキュメントの関連付けを使います。
注 タグのない EC2 は対象になりません。起動テンプレートでタグを付け、Config ルールで漏れを確認します。'''),
 table=dict(title='エージェントの問題の原因を、|症状|から切り分ける', cols=['症状', '主な原因', '対処'], rows=[('Systems Manager に表示されない', 'IAM ロール・通信・SSM Agent', 'ロールと HTTPS の送信を確認'), ('メモリのメトリクスがない', 'CloudWatch エージェントが未導入', 'State Manager で導入'), ('一部のメトリクスだけがない', 'エージェントの設定の誤り', 'パラメータを直して適用'), ('ログだけが届かない', 'ログのパス・権限の誤り', 'file_path と IAM ロールを確認'), ('途中から届かなくなった', 'ディスクやメモリの不足', 'エージェントのログを確認')], hi=1, d='''し State Manager の適用の結果は、コンプライアンスの画面に「準拠」か「非準拠」で表示されます。失敗したインスタンスは、出力のログで原因を確認します。
ほ EC2 のデフォルトのホスト管理設定を使うと、IAM インスタンスプロファイルがない EC2 も、Systems Manager で管理できます。CloudWatch エージェントの権限は、別に必要です。
試 「CPU 使用率は表示されるが、メモリ使用率がない」→ CPU は標準のメトリクス、メモリは CloudWatch エージェントのメトリクスです。
注 オンプレミスのサーバーでは、IAM ロールの代わりに、ハイブリッドアクティベーションで SSM Agent を登録します。'''),
 quiz=[('Auto Scaling グループで増えるすべての EC2 に、CloudWatch エージェントを導入し、共通の設定を適用したい。後から設定を変更しても、実行中の EC2 に自動で反映したい。どうするか。', [('設定を Parameter Store に保存し、State Manager の関連付けで、タグの付いた EC2 に導入と設定を定期的に適用する', '新しい EC2 にも、変更した設定にも、自動で対応できます。'), ('起動テンプレートのユーザーデータで、エージェントを導入し、設定ファイルを作成する', '起動のときだけ実行されます。実行中の EC2 には、変更した設定が反映されません。'), ('Run Command で、すべての EC2 に AWS-ConfigureAWSPackage を実行する', '1 回だけの実行です。後から起動した EC2 には導入されません。'), ('起動テンプレートで、CloudWatch の詳細モニタリングを有効にする', '標準のメトリクスを 1 分間隔にする設定です。エージェントは導入されません。')], '継続して同じ状態に保つには、State Manager の関連付けを使います。'), ('プライベートサブネットの EC2 が、Systems Manager のマネージドノードに表示されない。IAM ロールは正しく、SSM Agent も動いている。サブネットには、NAT ゲートウェイも VPC エンドポイントもない。どうするか。', [('ssm・ssmmessages・ec2messages のインターフェイスエンドポイントを作成し、443 番ポートの通信を許可する', 'SSM Agent が、VPC の中から Systems Manager に接続できるようになります。'), ('S3 のゲートウェイエンドポイントだけを作成する', 'パッチなどの取得に使います。Systems Manager への通信はできません。'), ('EC2 のセキュリティグループで、22 番ポートのインバウンドを許可する', 'SSM Agent は、EC2 の側から HTTPS で接続します。SSH は使いません。'), ('デフォルトのホスト管理設定を有効にする', 'IAM の権限を付ける設定です。ロールは正しく、通信の経路がないことが原因です。')], 'SSM Agent には、IAM の権限と、Systems Manager への HTTPS の経路が必要です。')]),

dict(skill='4.3.6',
 t='|AWS Config の自動修復|で、S3 バケットの公開を停止する',
 wrong='違反の一覧を毎朝メールで送る',
 right='修復アクションを自動で実行する',
 need='修復の方法が決まった違反は数分で直し、影響の大きい修復だけを、人が承認してから行いたい',
 cmp='''
 b=s3:Amazon S3／請求書のコピー | c=config:Config ルール／公開を検出 | l-=lambda:AWS Lambda／毎朝、一覧を作成 | .
 a+=ssm:Systems Manager Automation／公開を停止 | . | n-=sns:Amazon SNS／一覧を送信 | u-=users:担当者
 - b>c; c>l; l>n; n>u bad
 + b>c; c>a; a>b 4 分''',
 prob='設定の違反が 430 件あり、修復までに平均 19 日かかった。請求書のコピーを保存した S3 バケットも、公開されたままだった',
 key='「Config の違反を、コードを書かずに自動で修復」→ 修復アクション（Systems Manager Automation のランブック）',
 kw=('違反になる変更を、最初から実行できないようにしたい', 'SCP か CloudFormation Hooks', 'Config ルールは、変更の後に評価する'),
 d='''場 全 1,280 台を監視できるようになり、設定の違反も数えられるようになりました。65 のアカウントで 430 件です。
場 毎朝、一覧のメールが届いていましたが、修復まで平均 19 日かかっていました。その中に、請求書のコピーを公開したバケットがありました。
し Config ルールに修復アクションを設定し、自動修復を有効にします。違反を見つけると、指定した Automation のランブックを実行します。
し 修復した後も、設定の変更として、もう一度評価されます。公開されたバケットは、4 分で非公開に戻るようになりました。
ほ Amazon Macie は、バケットの中の個人情報を見つけるサービスです。公開の設定の修復は行いません。
試 「組織の全アカウントで、S3 の公開を禁止したい」→ AWS Organizations の S3 ポリシーか、アカウント単位のブロックパブリックアクセスです。''',
 fig=dict(title='|自動修復と承認後の修復|を、違反の影響で使い分ける', g='''
 b=s3:Amazon S3／公開に変更 | . | a=ssm:Systems Manager Automation／公開を停止 | r=role:IAM ロール／修復用の権限 | .
 . | c=config:Config ルール／変更のたびに評価 | . | v=eventbridge:Amazon EventBridge／違反と修復 | .
 g=ec2:Amazon EC2／SSH を全体に公開 | . | m=ssm:Systems Manager Automation／承認の後に修復 | n=sns:Amazon SNS／担当別のトピック | u=users:担当チーム
 [cloud] b c a r g v m n
 b>c 1; g>c; c>a 2; a>b; r>a dash; c>m 3; m>g; m>n 4; c>v 5; v>n; n>u''', steps=['バケットやセキュリティグループを変更すると、Config ルールが数分以内に評価します。', 'S3 の公開は、すぐに停止できます。ランブックが、修復用の IAM ロールの権限で自動で修復します。', 'SSH の全体への公開は、使っている人がいる場合があります。承認のあるランブックを実行します。', 'ランブックが SNS で承認を依頼し、承認された後に、インバウンドルールを削除します。', '修復後の評価の結果を、EventBridge と SNS で、担当のチームに通知します。'], d='''し 承認には、ランブックの `aws:approve` アクションを使います。承認されるまで待ち、期限を過ぎると失敗になります。
し 公開が必要なバケットは、修復の例外に期限を付けて登録します。例外のリソースは、自動修復の対象から外れます。
ほ Security Hub CSPM が作成した Config ルールには、修復アクションを設定できません。検出結果を EventBridge で受け、Automation を実行します。
試 「修復に複数のステップと、独自の確認が必要」→ カスタムの Automation ランブックを作成し、修復アクションに指定します。
注 同じ違反がくり返されるときは、作成元のテンプレートを直します。自動修復だけでは、公開と修復がくり返されます。'''),
 code=dict(title='|S3 の公開を検出するルール|に、自動修復を設定する', sec='CloudFormation ・ AWS Config', cap='公開された S3 バケットを検出し、ランブックで公開を停止するテンプレート', lang='yaml', src='''NoPublicRead:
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
    RetryAttemptSeconds: 300
    Parameters:
      S3BucketName: { ResourceValue: { Value: RESOURCE_ID } }
      AutomationAssumeRole:
        StaticValue: { Values: [ !GetAtt FixRole.Arn ] }''', marks=[(13, 'AWS-DisableS3Bucket', 'AWS が用意したランブックです。バケットの公開を停止します。'), (14, 'true', 'false にすると、担当者が開始するまで、修復は実行されません。'), (15, 'MaximumAutomaticAttempts', '300 秒の間に 5 回失敗すると、自動修復を止めます。')], d='''し `RESOURCE_ID` は、違反したリソースの ID に置き換わる値です。S3 のルールでは、バケットの名前になります。
し 回数を超えて失敗したリソースには、修復の例外が自動で付きます。原因を直した後に、例外を削除します。
ほ 組織のルールとコンフォーマンスパックのルールには、この方法で修復アクションを追加できません。パックのテンプレートの中で定義します。
注 AutomationAssumeRole のロールは、`ssm.amazonaws.com` を信頼し、S3 の設定を変更する権限だけを持たせます。'''),
 table=dict(title='違反への対応を、|修復の影響|で選ぶ', cols=['違反', '対応', '理由'], rows=[('S3 バケットの公開', '自動で修復する', '停止しても、業務への影響が小さい'), ('SSH を全体に公開', '承認の後に修復する', '使っている人の接続が切れる'), ('必須のタグがない', '担当に通知する', '正しい値は、担当だけが分かる'), ('EBS が暗号化されていない', '既定の暗号化で防ぐ', '作成後の暗号化には、作り直しが必要'), ('CloudTrail の証跡の停止', 'SCP で防ぐ', '停止の間の操作が、記録に残らない')], hi=0, d='''し EBS の既定の暗号化は、リージョンごとに有効にします。有効にした後に作成したボリュームが対象で、既存のボリュームは変わりません。
ほ Config ルールには、作成の前に評価するプロアクティブモードもあります。CloudFormation Hooks と組み合わせると、違反のあるリソースの作成を止められます。
試 「違反を見つけるが、変更はしない」→ 修復アクションを手動に設定するか、通知だけを行います。
注 SCP は、管理アカウントの操作には適用されません。'''),
 quiz=[('AWS Config のマネージドルールで、HTTP の通信を許可している S3 のバケットポリシーを検出している。検出したら、コードを書かずに、自動で修復したい。どうするか。', [('ルールの修復アクションに Systems Manager Automation のマネージドのランブックを指定し、自動修復を有効にする', '評価と修復を、設定だけで組み合わせられます。'), ('評価の結果を EventBridge で受け、Lambda 関数でバケットポリシーを変更する', '自動で修復できますが、関数のコードを書く必要があります。'), ('S3 のブロックパブリックアクセスを、すべてのバケットで有効にする', '公開を防ぐ設定です。HTTP の通信は拒否できません。'), ('Amazon GuardDuty の S3 Protection を有効にする', '不審なアクセスを検出する機能です。バケットポリシーは修復しません。')], 'Config の修復アクションは、Automation のランブックで実行します。'), ('AWS Config の自動修復を有効にしたが、違反した S3 バケットが修復されない。修復の状態は「失敗」で、Automation の実行の履歴には AccessDenied がある。どうするか。', [('AutomationAssumeRole のロールに、S3 の設定を変更する権限と、ssm.amazonaws.com への信頼を設定する', 'ランブックは、このロールの権限で実行されます。'), ('AWS Config のサービスにリンクされたロールに、S3 を変更する権限を追加する', '設定の記録に使うロールです。ランブックの実行には使われません。'), ('MaximumAutomaticAttempts を 25 に増やす', '試行の回数が増えるだけです。権限がないので、同じエラーになります。'), ('ルールのトリガーを、設定の変更から定期的な評価に変更する', '違反は検出できています。修復の権限は変わりません。')], '修復の失敗は、Automation の実行の履歴と、AutomationAssumeRole の権限で確認します。')]),

dict(skill='4.3.7 4.3.K4',
 t='|Route 53 と canary| で、サイトの停止を外部から検知する',
 wrong='サーバー内部のメトリクスだけを監視',
 right='外部と内部の両方から確認する',
 need='お客様がサイトを使えない状態を外部からすぐに検知し、お知らせのページに切り替えたい',
 cmp='''
 u=users:お客様 | . | a=alb:Application Load Balancer／TLS 証明書 | e=ec2:Amazon EC2／さざなみ雑貨の Web
 . | h+=r53:Route 53 ヘルスチェック／10 秒ごとに停止を確認 | y+=synthetics:CloudWatch Synthetics／1 分ごとに証明書を確認 | w=cloudwatch:CloudWatch アラーム／サイトの監視
 - u>a bad 期限切れ; a>e; e>w
 + u>a; a>e; h>a; y>a; y>w; e>w''',
 prob='さざなみ雑貨のサイトで TLS 証明書の期限が切れ、お客様は 51 分間利用できなかった。サーバー内部のメトリクスは正常のままだった',
 key='「お客様と同じ経路で、停止と証明書の期限切れを検知する」→ Route 53 のヘルスチェックと CloudWatch Synthetics',
 kw=('3 つのヘルスチェックのうち、2 つ以上が正常なら正常とする', '計算されたヘルスチェック', '正常な数のしきい値（HealthThreshold）を 2 にする'),
 d='''場 設定の違反は、数分で修復されるようになりました。最後に残った夜間の呼び出しは、買収した「さざなみ雑貨」の通販サイトの停止です。
場 CPU もディスクも正常でした。しかし ALB の証明書の期限が切れ、お客様のブラウザーには、エラーが表示されていました。
し Route 53 のヘルスチェックは、30 秒か 10 秒の間隔を選べます。10 秒の間隔で 3 回続けて失敗すると、約 30 秒で異常になります。
ほ ALB のヘルスチェックは、ALB からターゲットへの接続を確認します。お客様から ALB までの DNS と証明書は、確認できません。
試 「API の処理の順番や、画面の操作を確認したい」→ CloudWatch Synthetics の canary です。Route 53 が確認するのは、1 つの URL の応答だけです。
注 Route 53 の HTTPS のヘルスチェックは、TLS 証明書を検証しません。期限が切れても、正常のままです。証明書は canary で確認します。''',
 fig=dict(title='|外部・ALB・DB| の状態を確認し、お知らせのページに切り替える', g='''
 . | f=cloudfront:Amazon CloudFront／お知らせのページ | y=synthetics:CloudWatch Synthetics／購入の画面と証明書 | k=cloudwatch:CloudWatch アラーム／canary の失敗 | n=sns:Amazon SNS／重大のトピック
 u=users:お客様 | r=r53:Amazon Route 53／フェイルオーバー | a=alb:Application Load Balancer／さざなみ雑貨のサイト | e=ec2:Amazon EC2／/ready で応答 | d=rds:Amazon RDS／サイトの DB
 . | c=r53:Route 53 ヘルスチェック／外部と DB の結果を集約 | . | w=cloudwatch:CloudWatch アラーム／DB の接続の失敗 | .
 [cloud] f y k n r a e c w d
 u>r; r>a; c>a 1; a>e 2; y>a 3; y>k; k>n; e>d; e>w; w>c 4; c>r; r>f 5 dash''', steps=['Route 53 が、世界の複数の場所から、10 秒ごとに ALB の /ready を確認します。', 'ALB が、ターゲットの EC2 の /ready を確認し、正常なインスタンスだけにリクエストを送ります。', 'canary が、1 分ごとに購入の画面と TLS 証明書を確認します。失敗すると、アラームが通知します。', 'アプリが DB の接続の失敗を記録します。そのアラームに基づくヘルスチェックで、DB を確認します。', '外部か DB の確認が異常になると、Route 53 が、お知らせのページの DNS の値を返します。'], d='''し ACM は、証明書の残りの日数を `DaysToExpiry` メトリクスで送ります。30 日前のアラームを設定すると、期限が切れる前に更新できます。
し Route 53 は、18% を超えるチェッカーが正常と報告すれば、正常と判断します。一部の地域の通信の障害では、切り替わりません。
ほ ALB へのエイリアスレコードでは、「ターゲットの正常性の評価」を有効にすると、ヘルスチェックを作成せずに切り替えられます。
試 「サイトは使えるのに、ヘルスチェックが常に異常になる」→ ALB のセキュリティグループで、Route 53 のヘルスチェッカーの IP アドレス範囲を許可します。
注 ACM にインポートした証明書は、自動で更新されません。ACM が発行し、DNS で検証した証明書は、自動で更新されます。'''),
 code=dict(title='|外部と DB の状態|を、1 つのヘルスチェックに集約する', sec='CloudFormation ・ Route 53', cap='外部からの確認と、DB のアラームに基づく確認を集約するテンプレート', lang='yaml', src='''Outside:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: HTTPS_STR_MATCH, SearchString: '"ready":true',
        FullyQualifiedDomainName: shop.sazanami.example,
        ResourcePath: /ready, RequestInterval: 10,
        FailureThreshold: 3, EnableSNI: true }
Inside:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: CLOUDWATCH_METRIC,
        AlarmIdentifier: { Name: sazanami-db, Region: ap-northeast-1 },
        InsufficientDataHealthStatus: LastKnownStatus }
Both:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: CALCULATED, HealthThreshold: 2,
        ChildHealthChecks: [ !Ref Outside, !Ref Inside ] }''', marks=[(5, 'HTTPS_STR_MATCH', '本文の文字列も確認します。先頭の 5,120 バイトの中が対象です。'), (13, 'CLOUDWATCH_METRIC', '外部から接続できない DB は、アラームのメトリクスで確認します。'), (20, 'CALCULATED', '2 つとも正常なときだけ、正常と判断します。')], d='''し `InsufficientDataHealthStatus` は、メトリクスが足りないときの状態です。LastKnownStatus は、直前の状態を保ちます。
し Route 53 は、アラームの状態ではなく、アラームと同じメトリクスを直接確認します。SetAlarmState でテストしても、結果は変わりません。
ほ `HealthThreshold` は、正常と判断するために必要な、子のヘルスチェックの数です。1 にすると、どちらか 1 つが正常なら正常になります。
注 間隔（RequestInterval）と種類（Type）は、作成した後に変更できません。新しいヘルスチェックを作成して置き換えます。'''),
 table=dict(title='ヘルスチェックを、|確認する場所|で使い分ける', cols=['ヘルスチェック', '確認する場所', '異常のときの動作'], rows=[('Route 53', 'インターネットの複数の場所', '別のエンドポイントの DNS の値を返す'), ('ALB・NLB のターゲットグループ', 'VPC の中のロードバランサー', '異常なターゲットに送らない'), ('EC2 Auto Scaling', 'EC2 と ELB の結果', 'インスタンスを置き換える'), ('ECS のコンテナ', 'コンテナの中のコマンド', 'タスクを置き換える'), ('CloudWatch Synthetics', 'canary を実行する Lambda', 'メトリクスとアラームで通知する')], hi=0, d='''し Auto Scaling の既定は、EC2 のステータスチェックだけです。アプリの異常で置き換えるには、ELB のヘルスチェックを有効にします。
ほ CloudWatch Synthetics のマルチチェックのブループリントでは、HTTP・DNS・SSL 証明書・TCP の確認を、1 つの canary に 10 個まで設定できます。
試 「VPC の中だけで使う API を、canary で確認したい」→ canary を VPC のサブネットで実行します。
注 ターゲットグループのヘルスチェックに DB の確認まで含めると、DB の障害で、すべてのインスタンスが異常になります。'''),
 quiz=[('プライベートサブネットのアプリに、Route 53 のフェイルオーバールーティングを設定したい。Route 53 のヘルスチェッカーは、インターネットから接続するので、アプリに届かない。どうするか。', [('アプリのメトリクスに CloudWatch アラームを作成し、そのアラームに基づくヘルスチェックを使う', '外部から接続できなくても、メトリクスの状態で判断できます。'), ('アプリにパブリック IP アドレスを付け、ヘルスチェッカーの IP アドレス範囲だけを許可する', '確認できますが、プライベートなアプリを公開することになります。'), ('ヘルスチェックの種類を、HTTPS から TCP に変更する', 'ポートへの接続を確認する種類です。インターネットからは届きません。'), ('プライベートホストゾーンに、同じヘルスチェックを関連付ける', 'ホストゾーンを変えても、ヘルスチェッカーはインターネットから接続します。')], 'プライベートなリソースは、CloudWatch アラームに基づくヘルスチェックで確認します。'), ('公開サイトを、Route 53 の HTTPS のヘルスチェックで 10 秒ごとに監視している。TLS 証明書の期限が切れ、ブラウザーにはエラーが表示されたが、ヘルスチェックは正常のままだった。次から検知するには、どうするか。', [('TLS 証明書を確認する CloudWatch Synthetics の canary を作成し、失敗をアラームで通知する', 'お客様と同じように外部から接続するので、証明書の期限切れを検知できます。'), ('ヘルスチェックの種類を、HTTPS_STR_MATCH に変更する', '本文の文字列も確認しますが、証明書は検証しません。'), ('ヘルスチェックの失敗のしきい値を、3 回から 1 回に変更する', '検知は速くなりますが、証明書の誤りは失敗になりません。'), ('ALB のターゲットグループのヘルスチェックを、HTTPS に変更する', 'ALB からターゲットへの確認です。お客様に提示する証明書は対象外です。')], 'Route 53 の HTTPS のヘルスチェックは、証明書の期限切れを検知しません。')])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', 'アラームのアクションで、EC2 の復旧と通知を行う'),
 ('eventbridge', 'Amazon EventBridge', 'イベントパターンで選び、担当のチームに配信する'),
 ('sns', 'Amazon SNS', '重大度と担当で分けたトピックで通知する'),
 ('lambda', 'AWS Lambda', '届いたログの変換と、独自の対応を実行する'),
 ('config', 'AWS Config', '設定の違反を見つけ、修復アクションを開始する'),
 ('ssm', 'AWS Systems Manager', 'エージェントの導入と、修復のランブックを実行する'),
 ('r53', 'Amazon Route 53', '外部から確認し、お知らせのページに切り替える'),
 ('rds', 'Amazon RDS', '空き容量が減ると、ストレージを自動で増やす')]
SOURCES = ['https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingAlarmActions.html|CloudWatch：EC2 のアラームアクション',
 'https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html|EC2：自動復旧',
 'https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html|RDS：ストレージの自動スケーリング',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-auto-scaling.html|ECS：クラスターの自動スケーリング',
 'https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html|EventBridge：イベントパターン',
 'https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html|S3：イベント通知',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-associations.html|State Manager：関連付け',
 'https://docs.aws.amazon.com/config/latest/developerguide/remediation.html|AWS Config：修復アクション',
 'https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-types.html|Route 53：ヘルスチェックの種類']
