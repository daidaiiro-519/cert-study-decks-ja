# -*- coding: utf-8 -*-
"""SAP-C03 分野3 その1（タスク 3.1：コンピューティングの費用の最適化）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-3a', task='3.1', title='計算の費用の設計', part_title='分野3 その1', task_ja='費用を最適化したコンピューティングを設計する',
 hero=('使い方に合わせて、', '買い方を変える'), hero_sub='Savings Plans・スポットインスタンス・キャパシティ予約・Graviton・Step Functions・Compute Optimizer・Bedrock のサービスティア',
 intro='みなと商店グループの AWS の費用は、月 4,200 万円になりました。その 6 割が計算の費用で、ほとんどがオンデマンドです。このデッキでは、大きさを合わせる、買い方を選ぶ、AI の処理の費用を下げる、の 3 つを、この順に扱います。',
 how_title='計算の費用は、|大きさ・買い方・方式|で下げる',
 how=[('1. 大きさを合わせる', 'blue', 'computeoptimizer:Compute Optimizer|過剰を見つける -> asg:Auto Scaling|必要な分だけ', ['先に、余っている分を減らします。', 'CPU を Graviton に替え、同じ仕事を安くします。', '使わない時間は、台数を減らします。']),
      ('2. 買い方を選ぶ', 'purple', 'savingsplans:Savings Plans|いつも使う分 -> spot:スポット|止まってもよい分', ['1 年を通して使う分は、1 年か 3 年の約束で買います。', '中断してもよい処理は、スポットで動かします。', '起動できる保証は、キャパシティ予約で別に確保します。']),
      ('3. 処理の方式', 'green', 'bedrock:Bedrock|急ぐ・急がない -> batch:まとめて処理|安い単価', ['急がない AI の処理は、バッチか Flex にします。', '同じ長い指示は、キャッシュします。', '簡単な質問は、小さなモデルに回します。'])],
 how_note='費用の問題では、「安定して使うか」「中断してよいか」「何か月使うか」「急ぐか」を読み取ります。約束して買う前に大きさを合わせないと、余っている分まで 3 年間払うことになります。',
 goal='大きさを合わせてから、約束して買う', back='7 の間違いを直した構成',
 zones=[('使う量を減らす', 'blue', 1, ['①computeoptimizer:Compute Optimizer|大きさの見直し', '②ec2:Graviton|安い CPU', '③sfn:Step Functions|方式の使い分け']),
        ('買い方', 'purple', 1, ['④savingsplans:Savings Plans|いつも使う分', '⑤spot:スポット|中断できる処理']),
        ('AI の処理', 'green', 1, ['⑥bedrock:サービスティア|急ぐ・急がない', '⑦bedrock:キャッシュ|同じ指示を再利用'])],
 links=['a>d', 'b>e', 'd>f', 'e>g'],
 goal_note='みなと商店グループの計算の費用の完成図です。左から、使う量を減らす、買い方、AI の処理です。番号は、このあとのケースの番号と同じです。',
 closing=('余りを減らしてから、', '約束して買う'),
 rules=[('大きさを合わせるのが先', '余った分に、1 年や 3 年の約束をしない'), ('安定・変動・中断可の 3 つに分ける', 'Savings Plans・オンデマンド・スポットを重ねる'), ('AI の処理は、待てる時間で分ける', '急がないものは、バッチか Flex にする')],
 next='次は「分野3 その2・ネットワークの費用」（タスク 3.2）',
 terms={'Savings Plans': '1 時間あたりの利用額を 1 年か 3 年約束し、割引を受ける買い方', 'スポットインスタンス': 'AWS の空いている容量を安く使う買い方。容量が必要になると、2 分前の通知で中断される', 'オンデマンドキャパシティ予約': '決めた AZ で、決めたインスタンスを起動できる容量を確保すること。割引はない', 'ライトサイジング': '実際の使用量に合わせて、リソースの大きさを変えること', 'Graviton': 'AWS が設計した Arm の CPU。同じ性能の x86 より費用が低い場合が多い', 'サービスティア': 'Bedrock の推論を、急ぐ度合いと価格で分けた種類', 'プロンプトキャッシュ': '同じ書き出しの入力の処理結果を保存し、次の要求で安く再利用する機能', 'カバレッジ': '使った量のうち、約束の割引が適用された割合'})
CASES = [
dict(skill='3.1.3', wrong='最大の負荷に合わせて置く', right='実測で大きさを決める',
 need='台数と大きさを、実際の使用量に合わせ、夜間と休日の費用も減らしたい',
 L=[('ec2', '40 台の m5.4xlarge', ''), ('cloudwatch', 'CPU の平均 9%', ''), ('users', '夜間も同じ台数', '')], Lc=['8 割が余っている', '「念のため」で増やす'],
 R=[('computeoptimizer', '① 大きさの提案', '14 日の実測'), ('asg', 'Auto Scaling', '予定と目標'), ('ec2', '必要な分だけ', '')], Rc=['費用を 60% 削減', '忙しい時間は先に増やす'],
 prob='年末の最大の負荷に合わせた 40 台が、一年中動いており、CPU の平均は 9% だった',
 key='「使用率が低い」→ Compute Optimizer で大きさを見直す。「時間が決まった負荷」→ スケジュールの増減',
 kw=('余っている EC2 の適した大きさを知る', 'AWS Compute Optimizer', 'メモリの確認には CloudWatch エージェント'),
 story='分野2 で、安全のしくみが整いました。次は費用です。社長から、AWS の費用を 3 割減らすように言われました。担当者は 3 年の Savings Plans を買う案を出しましたが、調べると、サーバーの多くがほとんど使われていませんでした。',
 fig=dict(title='|測る・小さくする・増減する|の順で直す',
  groups=[('acct', '通販アカウント', 0, 0, 4, 2)],
  nodes=dict(w=('cloudwatch', 'CloudWatch', 'CPU・メモリ', 0, 0), c=('computeoptimizer', 'Compute Optimizer', '大きさの提案', 1, 0), t=('ec2', '検証', '1 台だけ変更', 2, 0), l=('ci-file', '起動テンプレート', 'm7g.xlarge', 3, 0), a=('asg', 'Auto Scaling', '', 3, 1), s=('eventbridge', '予定の増減', '夜は 2 台', 1, 1), g=('cloudwatch', '目標の追跡', 'CPU 50%', 1, 2), e=('ec2', '通販のサーバー', '2〜20 台', 4, 1), f=('fargate', '夜間の処理', 'Fargate Spot', 4, 2)),
  edges=[('w', 'c', 1, ''), ('c', 't', 2, ''), ('t', 'l', None, ''), ('l', 'a', None, ''), ('s', 'a', 3, ''), ('g', 'a', 4, ''), ('a', 'e', 5, '')],
  steps=['CloudWatch エージェントで、メモリも測ります。メモリがないと、正しい提案になりません。', 'Compute Optimizer が、大きさと種類の候補と、性能の危険を示します。1 台で試してから広げます。', '営業の時間が決まっているため、朝に先に増やし、夜に減らします。', '予想より増えたときは、CPU の目標に合わせて増やします。', '結果は、2 台から 20 台の間で動きます。']),
 code=dict(title='|予定と目標|の 2 つで増減する', sec='Amazon EC2 Auto Scaling ・ CloudFormation', cap='朝に台数の下限を上げ、日中は CPU 50% を保つもの', lang='yaml',
  src='''MorningUp:
  Type: AWS::AutoScaling::ScheduledAction
  Properties:
    AutoScalingGroupName: !Ref ShopAsg
    Recurrence: "30 8 * * *"
    TimeZone: Asia/Tokyo
    MinSize: 6
NightDown:
  Type: AWS::AutoScaling::ScheduledAction
  Properties:
    { AutoScalingGroupName: !Ref ShopAsg, MinSize: 2,
      Recurrence: "0 23 * * *", TimeZone: Asia/Tokyo }
KeepCpu50:
  Type: AWS::AutoScaling::ScalingPolicy
  Properties:
    AutoScalingGroupName: !Ref ShopAsg
    PolicyType: TargetTrackingScaling
    TargetTrackingConfiguration:
      PredefinedMetricSpecification:
        { PredefinedMetricType: ASGAverageCPUUtilization }
      TargetValue: 50''', marks=[(7, 'MinSize: 6', '下限だけを変えます。必要なら、目標の追跡がさらに増やします。'), (11, 'MinSize: 2', '夜は 2 台まで減らせます。'), (21, '50', '低すぎると余り、高すぎると急な増加に間に合いません。')]),
 table=dict(title='増減の方法は、|負荷の形|で選ぶ', cols=['負荷の形', '選ぶもの'], rows=[('一定の値を保ちたい', 'ターゲット追跡'), ('時間が決まっている（開店・月末）', 'スケジュールスケーリング'), ('毎日・毎週の波があり、起動に時間がかかる', '予測スケーリング'), ('急に大きく増える', 'ステップスケーリング ＋ ウォームプール'), ('ほとんど使わない', '停止・サーバーレスに変更')], hi=1),
 quiz=[('300 アカウントの EC2・EBS・Lambda の大きさの過不足を調べ、性能の危険も見て減らしたい。どうするか。',
  [('Compute Optimizer を組織で有効にし、CloudWatch エージェントでメモリも測る', '全アカウントの実測から、大きさの候補と危険を示します。'), ('Cost Explorer で、費用の高い順に半分の大きさにする', '費用だけでは、余っているかを判断できません。'), ('全部を 3 年の Savings Plans にする', '余っている分の費用も、約束してしまいます。'), ('CPU だけを見て、10% 以下のものをすべて停止する', 'メモリや通信を使う処理を、誤って止めるおそれがあります。')]),
  ('毎朝 9 時に利用が 10 倍になる。ターゲット追跡だけでは、最初の 15 分が遅い。インスタンスの起動には 8 分かかる。費用を抑えて直すには、どうするか。',
  [('予測スケーリングかスケジュールで、9 時の前に増やす', '必要な時間の前だけ増やすため、一日中の余りはありません。'), ('一日中、9 時の台数を保つ', '遅さは直りますが、ほかの時間の費用が無駄になります。'), ('ターゲットの CPU を 90% に上げる', '増え始めるのが、さらに遅くなります。'), ('スポットインスタンスだけに変える', '起動の時間は短くならず、中断のおそれもあります。')])]),

dict(skill='3.1.2', wrong='x86 のまま使い続ける', right='Graviton に段階的に移す',
 need='アプリの作り直しを最小にして、同じ性能の計算の費用を下げたい',
 L=[('ec2', 'm5（x86）', '7 年前の世代'), ('rds', 'db.m5', ''), ('lambda', 'x86 の関数', '')], Lc=['古い世代は割高', '「互換が不安」で放置'],
 R=[('ec2', '② Graviton', 'm8g'), ('rds', 'db.m8g', '設定の変更だけ'), ('lambda', 'arm64', '単価が 20% 低い')], Rc=['性能あたりの費用が下がる', 'マネージドから始める'],
 prob='7 年前の世代の x86 を使い続け、同じ処理に、新しい世代の 1.6 倍の費用を払っている',
 key='「コンテナ・インタプリタ言語・マネージドのデータベース」＋「費用を下げる」→ Graviton',
 kw=('性能あたりの費用がよい CPU', 'AWS Graviton（arm64）', 'Windows や x86 専用の部品は対象外'),
 story='台数は、4 割まで減りました。残ったサーバーは、7 年前に選んだ種類のままです。担当者は Arm の CPU に興味がありますが、「動かないものがあったら困る」と、手を付けていませんでした。',
 fig=dict(title='2 つの CPU の|イメージを作り|、少しずつ移す',
  groups=[('acct', '通販アカウント', 0, 0, 4, 2)],
  nodes=dict(b=('codebuild', 'ビルド', 'x86 と arm64', 0, 1), r=('ecr', 'ECR', '1 つのタグ', 1, 1), alb=('alb', 'ALB', '重みを付ける', 2, 1), x=('ecs', 'x86 のタスク', '90%', 3, 0), a=('ecs', 'arm64 のタスク', '10% から', 3, 2), m=('cloudwatch', '比較', '時間・エラー・費用', 4, 1), d=('rds', 'RDS・ElastiCache', '先に変更', 0, 0), w=('ec2', 'Windows の会計', '移さない', 0, 2)),
  edges=[('b', 'r', 1, ''), ('r', 'alb', None, ''), ('alb', 'x', 2, ''), ('alb', 'a', 3, ''), ('x', 'm', None, ''), ('a', 'm', 4, '')],
  steps=['1 つのタグに、x86 と arm64 の両方のイメージを入れます。', '今までの x86 で、9 割を処理します。', 'arm64 に 1 割を流し、問題がなければ増やします。', '応答の時間、エラー、1 件あたりの費用を比べます。RDS と ElastiCache は、コードの変更がないため最初に移します。Windows のサーバーは対象にしません。']),
 code=dict(title='|2 つの CPU のイメージ|を、同時に作る', sec='AWS CodeBuild ・ buildspec.yml', cap='1 つのタグで、どちらの CPU でも動くイメージを登録するもの', lang='yaml',
  src='''version: 0.2
phases:
  pre_build:
    commands:
      - aws ecr get-login-password |
        docker login --username AWS --password-stdin $ECR
      - docker buildx create --use --name multi
  build:
    commands:
      - docker buildx build
        --platform linux/amd64,linux/arm64
        --tag $ECR/shop:$CODEBUILD_RESOLVED_SOURCE_VERSION
        --push .''', marks=[(7, 'buildx', '複数の CPU 向けのイメージを作る機能です。'), (11, 'linux/arm64', 'Graviton 用です。動かす側の CPU に合うものが、自動で選ばれます。'), (12, 'VERSION', '同じタグなので、デプロイの設定は変わりません。')]),
 table=dict(title='Graviton への移行は、|変更の少ない順|に進める', cols=['対象', '必要な作業', '順番'], rows=[('RDS・Aurora・ElastiCache・OpenSearch', 'インスタンスの種類を変える', '1'), ('Lambda（Python・Node.js・Java）', 'arm64 に変えて試験する', '2'), ('ECS・EKS のコンテナ', '2 つの CPU のイメージを作る', '3'), ('Linux の EC2', '部品を確かめ、AMI を作り直す', '4'), ('Windows・x86 専用の製品', '移さない', '―')], hi=0),
 quiz=[('Python と Java のコンテナを EKS で動かし、Aurora PostgreSQL を使っている。アプリを大きく直さずに費用を 20% ほど下げたい。どうするか。',
  [('Aurora と EKS のノードを Graviton にし、コンテナは 2 つの CPU 向けに作る', 'これらは arm64 で動くことが多く、変更は主にビルドの設定です。'), ('全部を Lambda に作り直す', '作り直しが大きく、条件に合いません。'), ('Dedicated Hosts に移す', 'ライセンスなどのためのもので、費用は下がりません。'), ('ノードを Windows に変える', 'ライセンスの費用が増えます。')]),
  ('Lambda 関数を arm64 に変えたら、起動のときに「invalid ELF header」のエラーになった。原因はどれか。',
  [('依存する部品に、x86 用にコンパイルしたファイルが入っている', 'arm64 用の部品で、パッケージを作り直します。'), ('関数のメモリが足りない', 'メモリの不足は、別のエラーになります。'), ('IAM ロールの権限が足りない', 'AccessDenied になります。'), ('Lambda が arm64 に対応していない', '対応しています。')])]),

dict(skill='3.1.2', wrong='短い処理も標準で動かす', right='ワークフローの種類を選ぶ',
 need='1 日 800 万件の短い処理の費用を下げ、注文の確実さは保ちたい',
 L=[('apigw', '1 日 800 万件', '2 秒で終わる'), ('sfn', '標準ワークフロー', '1 件 9 遷移'), ('ci-warn', '費用', '月 800 万円')], Lc=['遷移の数で課金', '履歴も使っていない'],
 R=[('apigw', '1 日 800 万件', ''), ('sfn', '③ Express', '回数と時間で課金'), ('sfn', '注文は標準', '')], Rc=['費用は 20 分の 1 以下', '大事な処理は標準のまま'],
 prob='在庫の照会の短い処理まで標準ワークフローで動かし、状態の遷移の料金が月 800 万円になった',
 key='「大量・5 分以内・もう一度実行してよい」→ Express。「長い・1 回だけ・履歴が必要」→ 標準',
 kw=('大量で短いワークフローの費用を下げる', 'Step Functions Express', '注文や承認は標準ワークフロー'),
 story='サーバーの費用は下がりました。次に大きいのは、Step Functions です。注文の処理で便利だったため、アプリの画面を開くたびに動く、在庫の照会にも同じ種類を使っていました。',
 fig=dict(title='|長さと回数|で、種類を分ける',
  groups=[('acct', '通販アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'アプリ', '', 0, 1), a=('apigw', 'API Gateway', '', 1, 1), e=('sfn', 'Express', '在庫の照会', 2, 0), s=('sfn', '標準', '注文・返金', 2, 2), d=('dynamodb', '在庫の表', '直接読む', 3, 0), l=('lambda', '計算だけ', '1 つの関数', 4, 0), c=('cloudwatch', 'ログ', 'エラーだけ', 3, 1), h=('users', '承認', '最長 1 年', 3, 2), p=('ecs', '決済', '1 回だけ', 4, 2)),
  edges=[('u', 'a', None, ''), ('a', 'e', 1, ''), ('e', 'd', 2, ''), ('d', 'l', None, ''), ('e', 'c', 3, ''), ('a', 's', 4, ''), ('s', 'h', 5, ''), ('h', 'p', None, '')],
  steps=['短くて大量の照会は、Express で動かします。実行の回数と、時間とメモリで課金されます。', '表を読むだけなら、Lambda 関数を挟まず、サービスを直接呼びます。', 'Express の履歴は、CloudWatch Logs に残します。量が多いので、エラーだけにします。', '注文と返金は、標準のままです。同じ処理を 2 回実行しないことが大事だからです。', '承認を待つ間は、遷移がないため料金がかかりません。']),
 code=dict(title='|Express| に変え、エラーだけを記録する', sec='AWS Step Functions ・ CloudFormation', cap='照会用のワークフローを Express にし、記録の量も抑えるもの', lang='yaml',
  src='''StockLookup:
  Type: AWS::StepFunctions::StateMachine
  Properties:
    StateMachineType: EXPRESS
    RoleArn: !GetAtt LookupRole.Arn
    LoggingConfiguration:
      Level: ERROR
      IncludeExecutionData: false
      Destinations:
        - CloudWatchLogsLogGroup: { LogGroupArn: !GetAtt Log.Arn }
    DefinitionString: |
      { "QueryLanguage": "JSONata", "StartAt": "GetStock",
        "States": { "GetStock": {
          "Type": "Task",
          "Resource": "arn:aws:states:::dynamodb:getItem",
          "Arguments": {
            "TableName": "stock",
            "Key": { "sku": { "S": "{% $states.input.sku %}" } } },
          "End": true } } }''', marks=[(4, 'EXPRESS', '後から変えられないため、新しいワークフローとして作ります。'), (7, 'ERROR', '全部を記録すると、ログの料金が増えます。'), (15, 'dynamodb:getItem', 'Lambda 関数を使わずに読みます。')]),
 table=dict(title='標準と Express を、|確実さと回数|で選ぶ', cols=['比べる点', '標準', 'Express'], rows=[('最長の時間', '1 年', '5 分'), ('実行の回数', '正確に 1 回', '少なくとも 1 回（非同期）'), ('料金', '状態の遷移の数', '回数 ＋ 時間とメモリ'), ('履歴', '90 日間、画面で見られる', 'CloudWatch Logs に送る'), ('人の承認を待つ', 'できる', 'できない')], hi=2),
 quiz=[('IoT の機器から毎秒 5,000 件のデータが届く。1 件ごとに 3 つの変換を行い、2 秒で終わる。同じ処理を 2 回実行しても結果は同じである。費用を最小にする方式はどれか。',
  [('Step Functions の Express ワークフロー', '短く大量で、もう一度実行してもよい処理に向き、遷移の料金がかかりません。'), ('Step Functions の標準ワークフロー', '1 件ごとの遷移の料金が、大きくなります。'), ('EC2 で、最大の負荷に合わせて常に動かす', '少ない時間も費用がかかり、運用も増えます。'), ('Step Functions の標準で、履歴を無効にする', '標準の履歴は無効にできず、遷移の料金も変わりません。')]),
  ('Lambda 関数の費用が高い。メモリを 512 MB から 1,769 MB に増やすと、処理の時間が 8 秒から 2 秒になった。費用はどうなるか。',
  [('GB 秒が約 4.0 から約 3.5 に減り、費用も下がる', 'CPU もメモリに比例して増えるため、計算の処理では安く速くなることがあります。'), ('メモリが約 3.5 倍なので、費用も 3.5 倍になる', '時間が短くなった分を考えていません。'), ('費用は変わらず、速くなるだけである', '費用は、メモリと時間の積で変わります。'), ('メモリは料金に関係しない', 'メモリの量と時間で、課金されます。')])]),

dict(skill='3.1.1', wrong='最大量を 3 年分で買う', right='いつも使う分だけ約束する',
 need='EC2・Fargate・Lambda の割引を受けたいが、2 年後に EKS へ移る計画もある',
 L=[('ec2', '最大の利用量', ''), ('ci-doc', '3 年の RI', 'm5 に固定'), ('ci-warn', '使わない分', '40%')], Lc=['新しい種類に移れない', '払ったのに使わない'],
 R=[('ci-list', '最低の利用量', '一年中使う分'), ('savingsplans', '④ Compute SP', '種類を変えられる'), ('ec2', '超えた分は変動', '')], Rc=['利用率は 98%', '移行しても割引が続く'],
 prob='4 年前に m5 を指定した 3 年の予約を買い、Graviton に移した後も、使わない予約の料金を払った',
 key='「種類・リージョン・Fargate への移行の可能性」→ Compute Savings Plans',
 kw=('EC2 から Fargate や Lambda に移っても割引', 'Compute Savings Plans', '最大の割引は EC2 Instance SP'),
 story='大きさと種類の見直しが終わりました。ようやく、約束して買う段階です。前回は、種類を固定した 3 年の予約を最大量で買い、途中で使わなくなりました。通販のアプリは、2 年後に EKS と Fargate に移る計画です。',
 fig=dict(title='|3 つの層|を重ねて買う',
  groups=[('sf', '管理アカウント', 0, 0, 1, 2), ('acct2', '全アカウント', 3, 0, 4, 2)],
  nodes=dict(h=('costexplorer', '利用の実績', '60 日', 0, 0), r=('ci-list', '最低の利用額', '時間ごと', 0, 1), c=('savingsplans', 'Compute SP', '土台の 7 割', 1, 0), d=('savingsplans', 'Database SP', 'データベース', 1, 1), b=('budgets', '利用率の通知', '90% 未満', 1, 2), e=('ec2', 'EC2・Fargate', 'いつも使う分', 3, 0), o=('ec2', 'オンデマンド', '日中の増加', 4, 0), s=('spot', 'スポット', '夜間の処理', 4, 1), db=('aurora', 'Aurora・DynamoDB', '', 3, 1), k=('eks', '2 年後の EKS', '割引が続く', 3, 2)),
  edges=[('h', 'c', None, ''), ('r', 'c', 1, ''), ('c', 'e', 2, ''), ('d', 'db', 3, ''), ('e', 'o', 4, ''), ('b', 'c', None, 'dash'), ('c', 'k', 5, 'dash')],
  steps=['見直しの後の実績から、1 日で最も少ない時間の利用額を調べます。', 'その 7 割を、1 年の Compute Savings Plans で買います。四半期ごとに少しずつ足します。', 'データベースは、Database Savings Plans で別に買います。', '日中の増加は、オンデマンドです。止まってもよい処理は、スポットにします。', 'EKS と Fargate に移っても、同じ約束の割引が続きます。']),
 code=dict(title='|おすすめの約束額|を、数字で確かめる', sec='AWS Cost Explorer ・ AWS CLI', cap='組織の 60 日の実績から、購入の候補と利用率を調べるもの', lang='bash',
  src='''aws ce get-savings-plans-purchase-recommendation \\
  --savings-plans-type COMPUTE_SP \\
  --account-scope PAYER \\
  --term-in-years ONE_YEAR \\
  --payment-option NO_UPFRONT \\
  --lookback-period-in-days SIXTY_DAYS

# 買った後は、利用率とカバレッジを毎月確かめる
aws ce get-savings-plans-utilization \\
  --time-period Start=2026-11-01,End=2026-12-01
aws ce get-savings-plans-coverage \\
  --time-period Start=2026-11-01,End=2026-12-01''', marks=[(3, 'PAYER', '組織の全体で計算します。割引は、アカウントの間で共有されます。'), (6, 'SIXTY_DAYS', '見直しの前の期間が入ると、多すぎる提案になります。'), (9, 'utilization', '約束した額を使い切っているかです。カバレッジは、割引が効いた割合です。')]),
 table=dict(title='約束する買い方は、|変わる可能性|で選ぶ', cols=['選ぶもの', '最大の割引', '固定されるもの', '向く場面'], rows=[('Compute Savings Plans', '66%', '金額だけ', '種類やサービスが変わる'), ('EC2 Instance Savings Plans', '72%', '種類のファミリーとリージョン', '変えない EC2'), ('Database Savings Plans', '35%', '金額だけ（1 年）', 'Aurora・RDS・DynamoDB など'), ('SageMaker AI Savings Plans', '64%', '金額だけ', 'ノートブック・学習・推論'), ('RDS などのリザーブド', 'サービスによる', 'エンジンと種類', '変えないデータベース')], hi=0),
 quiz=[('会社は EC2 を一年中使うが、来年、一部を Fargate と Lambda に移し、大阪のリージョンも使い始める。割引を保ち、運用を最小にする買い方はどれか。',
  [('Compute Savings Plans を、最低の利用額に合わせて買う', 'サービス・種類・リージョンが変わっても、自動で割引が適用されます。'), ('EC2 Instance Savings Plans を 3 年分買う', '割引は大きいものの、Fargate・Lambda・別のリージョンには適用されません。'), ('スタンダードのリザーブドインスタンスを買う', '種類とリージョンが固定されます。'), ('全部をスポットインスタンスにする', '中断が起こり、一年中動かす処理には向きません。')]),
  ('Savings Plans の利用率は 100%、カバレッジは 45% である。オンデマンドの利用は、一日中ほぼ一定である。どう判断するか。',
  [('約束が足りないため、安定している分を見て、少しずつ買い足す', '利用率が高くカバレッジが低いのは、割引のない安定した利用が残っているためです。'), ('約束が多すぎるため、解約する', '利用率 100% は、使い切っていることを示し、解約もできません。'), ('問題はないので、何もしない', '55% の利用に、割引がありません。'), ('カバレッジを必ず 100% にするため、最大の利用額で買う', '変動する分まで買うと、使わない約束が増えます。')])]),

dict(skill='3.1.1', wrong='夜間の処理もオンデマンド', right='スポットで中断に備える',
 need='夜間の画像処理を安くし、月末の決算の EC2 は、必ず起動できるようにしたい',
 L=[('batch', '夜間の画像処理', ''), ('ec2', 'オンデマンド', '200 台'), ('ci-warn', '月末の決算', '起動できず')], Lc=['中断できる処理なのに高い', '容量の保証もない'],
 R=[('batch', '夜間の画像処理', ''), ('spot', '⑤ スポット', '種類を分散'), ('capres', '決算は予約', '月末の 3 日')], Rc=['最大 90% の割引', '必要な日だけ確保'],
 prob='月末の決算の日に、容量の不足で EC2 を起動できず、締めの処理が 6 時間遅れた',
 key='「中断できる」→ スポット。「必ず起動できる」→ オンデマンドキャパシティ予約（割引ではない）',
 kw=('特定の AZ で、必ず起動できるようにする', 'オンデマンドキャパシティ予約', '割引は Savings Plans で別に受ける'),
 story='いつも使う分の割引は、うまくいきました。残りは、時間が決まった処理です。夜間の画像処理は途中で止まってもやり直せます。月末の決算は、決まった日に必ず動かす必要があります。同じ「夜の処理」でも、選ぶ買い方は反対です。',
 fig=dict(title='|止まってよいか|で、買い方を分ける',
  groups=[('acct', '処理用アカウント', 0, 0, 4, 2)],
  nodes=dict(q=('sqs', '画像の待ち行列', '', 0, 0), b=('batch', 'AWS Batch', '', 1, 0), s1=('spot', 'スポット', 'c7g・m7g・r7g', 2, 0), i=('eventbridge', '中断の通知', '2 分前', 3, 0), k=('s3', '途中の結果', '続きから再開', 4, 0), c=('capres', 'キャパシティ予約', '月末の 3 日', 1, 2), e=('ec2', '決算の処理', '東京 AZ-a', 2, 2), g=('savingsplans', 'Compute SP', '割引は自動', 3, 2), m=('ec2', '学習用の GPU', 'Capacity Blocks', 4, 2)),
  edges=[('q', 'b', None, ''), ('b', 's1', 1, ''), ('s1', 'i', 2, ''), ('i', 'k', 3, ''), ('c', 'e', 4, ''), ('g', 'e', 5, '')],
  steps=['種類と AZ を多く指定し、空いている容量から、中断の少ないものを選びます。', '中断の 2 分前に、通知が届きます。', '途中の結果を S3 に保存し、別のインスタンスで続きを行います。', '決算の処理は、必要な 3 日だけ容量を予約します。予約の間は、使わなくても料金がかかります。', '予約に割引はありません。Savings Plans の割引が、重ねて適用されます。']),
 code=dict(title='中断の少ない|スポットを選ぶ|', sec='AWS Batch ・ CloudFormation', cap='複数の種類から、価格と空き容量を見て選ぶコンピューティング環境', lang='yaml',
  src='''ImageSpot:
  Type: AWS::Batch::ComputeEnvironment
  Properties:
    Type: MANAGED
    ComputeResources:
      Type: SPOT
      AllocationStrategy: SPOT_PRICE_CAPACITY_OPTIMIZED
      MinvCpus: 0
      MaxvCpus: 800
      InstanceTypes: [ c7g, m7g, r7g, c8g, m8g ]
      Subnets: [ !Ref SubnetA, !Ref SubnetC, !Ref SubnetD ]
      SecurityGroupIds: [ !Ref BatchSg ]
      InstanceRole: !GetAtt BatchProfile.Arn
ImageJob:
  Type: AWS::Batch::JobDefinition
  Properties:
    Type: container
    RetryStrategy: { Attempts: 5 }
    ContainerProperties: { Image: !Ref ImageUri,
      ResourceRequirements:
        [ { Type: VCPU, Value: "2" }, { Type: MEMORY, Value: "4096" } ] }''', marks=[(7, 'CAPACITY_…', '安さだけで選ぶと、中断が増えます。'), (8, 'MinvCpus: 0', '処理がないときは、0 台になります。'), (18, 'Attempts: 5', '中断のときに、もう一度実行します。')]),
 table=dict(title='EC2 の買い方は、|中断・期間・保証|で選ぶ', cols=['条件', '選ぶもの'], rows=[('中断してよく、やり直せる', 'スポットインスタンス'), ('短い期間で、中断できない', 'オンデマンド'), ('一年中、同じ程度使う', 'Savings Plans'), ('特定の AZ で必ず起動したい', 'オンデマンドキャパシティ予約'), ('GPU を、決まった期間だけまとめて使う', 'ML 用の Capacity Blocks'), ('ソケット単位のライセンスを持ち込む', 'Dedicated Hosts')], hi=0),
 quiz=[('動画の変換を、毎晩 6 時間以内に終える。途中から再開できる。費用を最小にし、容量の不足にも備えたい。どうするか。',
  [('AWS Batch で、多くの種類と AZ のスポットを使い、足りないときはオンデマンドの環境に回す', '割引を受けながら、期限に間に合わせられます。'), ('1 つの種類の最も安いスポットだけを使う', 'その種類の空きがなくなると、処理が止まります。'), ('キャパシティ予約を、一年中確保する', '使わない時間の料金もかかります。'), ('3 年の Savings Plans を買う', '1 日 6 時間だけの利用では、約束の多くを使えません。')]),
  ('災害対策のため、大阪の特定の AZ で、いつでも 50 台を起動できることを保証したい。ふだんは検証の環境に使う。割引も受けたい。どうするか。',
  [('大阪でオンデマンドキャパシティ予約を作り、Compute Savings Plans で割引を受ける', '容量の保証と割引は、別々のしくみです。重ねて使えます。'), ('Compute Savings Plans だけを買う', '料金の割引で、起動できる保証はありません。'), ('大阪でスポットを使う', '容量が必要になると中断され、保証はありません。'), ('大阪の AMI を用意するだけにする', '起動のときに、容量が不足することがあります。')])]),

dict(skill='3.1.4', wrong='急がない処理も標準で呼ぶ', right='待てる時間で方式を選ぶ',
 need='チャットは速く、レビュー 200 万件の分類は翌朝まででよい。AI の費用を下げたい',
 L=[('users', 'チャット', ''), ('ci-list', '200 万件の分類', ''), ('bedrock', '標準のオンデマンド', '全部同じ')], Lc=['急がない処理が高い', '混雑でチャットも遅れる'],
 R=[('bedrock', 'チャット', 'Priority'), ('bedrock', '⑥ 分類', 'バッチ推論'), ('bedrock', '要約', 'Flex')], Rc=['分類は半額', 'チャットの遅れが減る'],
 prob='レビューの分類を日中に標準の方式で呼び、チャットが混雑で遅れ、費用も月 900 万円になった',
 key='「数時間待てる大量の処理」→ バッチ推論。「少し待てる」→ Flex。「待てない」→ Priority か Reserved',
 kw=('急がない大量の推論を安くする', 'Bedrock のバッチ推論', '1 件ずつなら Flex ティア'),
 story='EC2 の費用は、半分になりました。いま最も伸びているのは、生成 AI の費用です。12 のアプリが、同じ標準の方式でモデルを呼んでいます。レビューの分類は翌朝までに終わればよいのに、チャットと同じ単価を払っていました。',
 fig=dict(title='|待てる時間|で、3 つに分ける',
  groups=[('acct', 'AI アカウント', 1, 0, 4, 2)],
  nodes=dict(c=('users', 'チャット', '2 秒以内', 0, 0), m=('users', '社内の要約', '数分', 0, 1), r=('s3', 'レビュー', '翌朝まで', 0, 2), p=('bedrock', 'Priority', '割増', 2, 0), f=('bedrock', 'Flex', '割引', 2, 1), b=('bedrock', 'バッチ推論', '約半額', 2, 2), l=('lambda', '要求の振り分け', '', 1, 1), w=('cloudwatch', 'ティア別の指標', '', 4, 1), o=('s3', '結果', '', 4, 2)),
  edges=[('c', 'p', 1, ''), ('m', 'l', None, ''), ('l', 'f', 2, ''), ('r', 'b', 3, ''), ('b', 'o', 4, ''), ('f', 'w', 5, '')],
  steps=['お客様を待たせるチャットは、Priority で優先して処理します。単価は標準より高くなります。', '社内の要約は、少し待てるため Flex で割引を受けます。', 'レビューの分類は、S3 にまとめて置き、バッチ推論で処理します。', '結果は S3 に届きます。24 時間以内が目安です。', '指標の ResolvedServiceTier で、実際に処理されたティアを確かめます。']),
 code=dict(title='要求ごとに、|サービスティア|を指定する', sec='Amazon Bedrock ・ Python（boto3）', cap='要約は Flex で呼び、分類はバッチのジョブにまとめるもの', lang='python',
  src='''runtime = boto3.client("bedrock-runtime")
res = runtime.converse(
    modelId=MODEL_ID,
    messages=messages,
    serviceTier={"type": "flex"})
print(res["serviceTier"]["type"], res["usage"])

bedrock = boto3.client("bedrock")
bedrock.create_model_invocation_job(
    jobName="review-2026-12-22",
    roleArn=ROLE_ARN,
    modelId=MODEL_ID,
    inputDataConfig={"s3InputDataConfig":
        {"s3Uri": "s3://minato-ai/reviews/in/"}},
    outputDataConfig={"s3OutputDataConfig":
        {"s3Uri": "s3://minato-ai/reviews/out/"}})''', marks=[(5, 'flex', 'priority・default・flex・reserved から選びます。モデルによって、使えるものが違います。'), (6, 'usage', 'トークンの数です。費用の計算に使います。'), (14, 'in/', 'JSONL の 1 行が、1 件の要求です。')]),
 table=dict(title='Bedrock の方式を、|急ぐ度合いと量|で選ぶ', cols=['方式', '価格', '向く場面'], rows=[('Reserved', '容量を 1 か月か 3 か月予約', '止められない大量の処理'), ('Priority', '標準より高い', 'お客様が待つ画面'), ('Standard（既定）', '標準', '一般の処理'), ('Flex', '標準より低い', '評価・要約・エージェントの裏の処理'), ('バッチ推論', '標準の約半額', '翌日までの大量の処理')], hi=4),
 quiz=[('毎晩、400 万件の商品の説明を生成 AI で作る。朝 8 時までに終わればよい。推論の費用を最小にするには、どうするか。',
  [('入力を JSONL で S3 に置き、Bedrock のバッチ推論で処理する', 'オンデマンドより安い単価で、まとめて処理できます。'), ('Priority ティアで、並列に呼び出す', '速くなりますが、単価が上がります。'), ('GPU の EC2 を、一日中動かす', '使わない時間の費用と運用が増えます。'), ('Lambda 関数で、標準ティアを 1 件ずつ呼ぶ', '単価が高く、混雑の制限にも当たりやすくなります。')]),
  ('自社のモデルを SageMaker AI で動かす。開発用のエンドポイントは、1 日に数回しか使わないが、GPU が一日中動いている。どう直すか。',
  [('推論コンポーネントを使い、使わないときにコピーの数を 0 まで減らす', '要求がない間の GPU の費用がなくなります。最初の要求は、起動を待ちます。'), ('SageMaker AI Savings Plans を 3 年分買う', '使わない時間の費用を、約束することになります。'), ('より大きな GPU に変える', '余りがさらに増えます。'), ('エンドポイントを 3 つの AZ に増やす', '費用が 3 倍になります。')])]),

dict(skill='3.1.4', wrong='毎回、全文を大きなモデルに', right='キャッシュと振り分けを使う',
 need='1 万トークンの同じ規則を毎回送るチャットの費用を、品質を保って下げたい',
 L=[('ci-doc', '同じ規則 1 万字', '毎回送る'), ('bedrock', '大きなモデル', '全部の質問'), ('ci-warn', '費用', '月 600 万円')], Lc=['入力の 9 割が同じ文', '簡単な質問も高い'],
 R=[('ci-doc', '⑦ キャッシュ', '同じ部分は安く'), ('bedrock', '小さなモデル', '簡単な質問'), ('bedrock', '大きなモデル', '難しい質問')], Rc=['入力の費用を約 8 割削減', '応答も速くなる'],
 prob='営業時間の質問にも、1 万トークンの規則と大きなモデルを使い、チャットの費用が月 600 万円になった',
 key='「同じ長い指示を繰り返す」→ プロンプトキャッシュ。「簡単な質問が多い」→ プロンプトルーティング',
 kw=('毎回同じ長い指示の費用を下げる', 'プロンプトキャッシュ', '変わる部分は最後に置く'),
 story='急がない処理は、半額になりました。残る費用の中心は、チャットです。返品や配送の規則を毎回モデルに渡しており、入力の 9 割は同じ文です。質問の 7 割は「営業時間は？」のような簡単なものでした。',
 fig=dict(title='|変わらない部分|を前に置き、使い回す',
  groups=[('acct', 'AI アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), f=('lambda', 'チャットの関数', '', 1, 1), s=('elasticache', '同じ質問', '答えを再利用', 1, 0), r=('bedrock', 'ルーター', '難しさで選ぶ', 2, 1), k=('ci-file', 'キャッシュ', '規則 1 万トークン', 2, 2), a=('bedrock', '小さなモデル', '7 割', 3, 0), b=('bedrock', '大きなモデル', '3 割', 3, 2), w=('cloudwatch', '使用量', 'CacheRead', 4, 1)),
  edges=[('u', 'f', None, ''), ('f', 's', 1, ''), ('f', 'r', 2, ''), ('k', 'b', 3, ''), ('r', 'a', 4, ''), ('r', 'b', None, ''), ('a', 'w', None, ''), ('b', 'w', 5, '')],
  steps=['意味が同じ質問には、前の答えを返します。モデルを呼びません。人ごとに違う内容には使いません。', '新しい質問は、難しさに合わせてモデルを選びます。', '規則は、キャッシュした結果を使います。読み取りの単価は、通常の入力より大幅に低くなります。', '簡単な質問は、小さなモデルが答えます。', 'キャッシュを読んだトークンの数を見て、効果を確かめます。']),
 code=dict(title='規則の後ろに、|キャッシュの区切り|を置く', sec='Amazon Bedrock ・ Python（Converse API）', cap='変わらない規則だけをキャッシュし、質問は最後に置くもの', lang='python',
  src='''res = runtime.converse(
    modelId=MODEL_ID,
    system=[
        {"text": RULES},                     # 毎回同じ
        {"cachePoint": {"type": "default"}},
    ],
    messages=[{"role": "user",
               "content": [{"text": question}]}],  # 毎回違う
    inferenceConfig={"maxTokens": 400})

u = res["usage"]
log.info("read=%s write=%s input=%s",
         u.get("cacheReadInputTokens", 0),
         u.get("cacheWriteInputTokens", 0),
         u["inputTokens"])''', marks=[(4, 'RULES', '1 文字でも変わると、別のキャッシュになります。日付や名前を入れません。'), (5, 'cachePoint', 'この位置までをキャッシュします。既定は 5 分で、使うたびに延びます。'), (13, 'cacheRead…', '0 のままなら、効いていません。')]),
 table=dict(title='トークンの費用を下げる方法を、|原因|で選ぶ', cols=['費用の原因', '選ぶもの'], rows=[('同じ長い指示や文書を毎回送る', 'プロンプトキャッシュ'), ('同じ意味の質問が多い', 'セマンティックキャッシュ（ElastiCache など）'), ('簡単な質問にも大きなモデル', 'インテリジェントプロンプトルーティング・小さなモデル'), ('検索で多くの文書を渡しすぎ', '再ランクで上位だけに絞る'), ('回答が長すぎる', '最大トークン数と、短い形式の指定'), ('大きなモデルの品質を、安く使いたい', 'モデル蒸留')], hi=0),
 quiz=[('契約の相談のアプリで、同じ 2 万トークンの約款を毎回送っている。質問は 1 分に 30 件ある。品質を変えずに費用と時間を下げるには、どうするか。',
  [('約款をプロンプトの先頭に置き、その後ろにキャッシュの区切りを入れる', '2 回目からは約款の部分が安い単価になり、処理も速くなります。'), ('約款を、2,000 トークンに切り詰める', '費用は下がりますが、必要な条件がなくなり品質が変わります。'), ('質問を先頭に、約款を最後に置く', '先頭が毎回変わるため、キャッシュが効きません。'), ('温度を 0 にする', '料金には影響しません。')]),
  ('プロンプトキャッシュを設定したが、cacheReadInputTokens がいつも 0 で、cacheWriteInputTokens だけが増えている。原因として最も考えられるものはどれか。',
  [('区切りの前に、現在の時刻や利用者の名前など、毎回変わる文字が入っている', '先頭から区切りまでが完全に同じときだけ、キャッシュを読めます。'), ('最大トークン数が小さい', '出力の長さの設定で、キャッシュには影響しません。'), ('S3 のバケットが暗号化されている', 'プロンプトキャッシュは、S3 を使いません。'), ('CloudWatch のログが無効である', '記録の設定で、キャッシュの動作は変わりません。')])]),
]
SERVICES = [('computeoptimizer', 'AWS Compute Optimizer', '実測から、適した大きさを提案する'), ('savingsplans', 'Savings Plans', '利用額を約束し、割引を受ける'), ('spot', 'EC2 スポットインスタンス', '空いている容量を安く使う。中断がある'), ('capres', 'キャパシティ予約', '特定の AZ で起動できる容量を確保する'), ('asg', 'Amazon EC2 Auto Scaling', '予定・目標・予測で台数を変える'), ('batch', 'AWS Batch', 'まとまった処理を、スポットなどで動かす'), ('sfn', 'AWS Step Functions', '標準と Express を、長さと回数で使い分ける'), ('bedrock', 'Amazon Bedrock', 'サービスティア・バッチ推論・キャッシュで費用を下げる')]
SOURCES = [D + x for x in ('compute-optimizer/latest/ug/what-is-compute-optimizer.html|AWS Compute Optimizer の概要', 'autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html|EC2 Auto Scaling：予測スケーリング', 'savingsplans/latest/userguide/plan-types.html|Savings Plans の種類', 'AWSEC2/latest/UserGuide/spot-best-practices.html|スポットインスタンスのベストプラクティス', 'AWSEC2/latest/UserGuide/ec2-capacity-reservations.html|オンデマンドキャパシティ予約', 'step-functions/latest/dg/choosing-workflow-type.html|Step Functions：標準と Express', 'bedrock/latest/userguide/service-tiers-inference.html|Bedrock：サービスティア', 'bedrock/latest/userguide/batch-inference.html|Bedrock：バッチ推論', 'bedrock/latest/userguide/prompt-caching.html|Bedrock：プロンプトキャッシュ')]
