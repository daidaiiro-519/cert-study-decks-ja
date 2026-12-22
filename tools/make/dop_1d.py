# -*- coding: utf-8 -*-
"""DOP-C02 分野1 その4（タスク 1.4：EC2・コンテナ・サーバーレスのデプロイ方法）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-1d', task='1.4', title='デプロイ方法', part_title='分野1 その4', task_ja='インスタンス・コンテナ・サーバーレスのデプロイの方法を実装する',
 hero=('動かす場所ごとに、', '出し方を決める'), hero_sub='AWS CodeDeploy・Amazon EC2 Auto Scaling・Amazon ECS・Amazon EKS・AWS Lambda・Amazon EFS・AWS IAM',
 intro='成果物は、決まった場所にそろいました。あとは動かすだけです。しかし、EC2・ECS・EKS・Lambda では、入れ替え方も失敗の直し方も違います。このデッキでは、入れ替えの考え方、権限、エージェント、失敗の調べ方、コンテナの切り替え、データの置き場を扱います。',
 how_title='デプロイは、|直す・入れ替える・確かめる|で考える',
 how=[('1. 入れ替え方', 'blue', 'ec2:今の台を直す|ミュータブル -> asg:新しい台|イミュータブル', ['今の台を直すと、台ごとに差が出ます。', '新しい台に替えると、差が残りません。', '戻すときは、前の版の台に替えます。']),
      ('2. 配り方', 'purple', 's3:成果物|読む権限 -> codedeploy:手順|フック', ['読む権限は、動く側のロールに付けます。', 'EC2 では、エージェントが取りに行きます。', '手順は、AppSpec のフックに書きます。']),
      ('3. 確かめ方', 'green', 'ci-check:検証|切り替えの前 -> cloudwatch:アラーム|切り替えの後', ['利用者に見せる前に、試します。', 'アラームで、自動で戻します。', '失敗は、最初のイベントから調べます。'])],
 how_note='「OS に入らずに入れ替える」「差をなくす」はイミュータブル、「台数を増やさない」「数分で直す」はインプレースの手がかりです。次に、EC2・ECS・EKS・Lambda のどれかで、使うサービスが決まります。',
 goal='4 つの場所に、同じ考え方で公開する', back='7 の間違いを直した構成',
 zones=[('ツールアカウント', 'blue', 1, ['②s3:成果物|読むだけ許可', '④logs:失敗の記録|最初の原因', '②ecr:イメージ|本番に許可']),
        ('EC2 とデータ', 'purple', 1, ['③codedeploy:手順|フックで確認', '①asg:新しい台|直さず替える', '⑦efs:共有のファイル|台の外に置く']),
        ('コンテナ', 'green', 1, ['⑤ecs:ブルー/グリーン|見せる前に試す', '⑥eks:GitOps|Git に合わせる', '⑤lambda:フック|自動の検証'])],
 links=['a>d', 'd>g', 'f>h'],
 goal_note='みなと商店グループの本番の完成図です。左から、成果物と記録、EC2 とデータ、コンテナです。番号は、このあとのケースの番号と同じです。',
 closing=('直さずに、', '入れ替える'),
 rules=[('動いている台を、直接直さない', '直した跡は残らず、次の台では元に戻る'), ('権限は、取りに行く側に付ける', 'EC2 はインスタンスプロファイル、ECS は実行ロール'), ('状態は、台の外に置く', 'ファイルもセッションも外なら、いつでも入れ替えられる')],
 next='次は「分野2 その1・IaC と構成管理」（タスク 2.1）',
 terms={'ミュータブル': '動いているサーバーを、その場で直していくやり方', 'イミュータブル': '動いているサーバーは直さず、新しいものに入れ替えるやり方', 'インプレースデプロイ': '今あるサーバーの上で、アプリを新しい版に入れ替える方法', 'ブルー/グリーンデプロイ': '新しい版を別に用意し、要求を切り替える方法', 'AppSpec': 'CodeDeploy の手順書。置く場所と、フックを書く', 'フック': '決まった時点で、自分の処理を呼び出すしくみ', 'インスタンスプロファイル': 'EC2 に IAM ロールを渡すための入れ物', '実行ロール': 'ECS がイメージの取得やログの送信に使うロール', 'GitOps': 'Git に書いた状態に、クラスターを合わせ続けるやり方', 'リリース': '利用者に、新しい機能を届けること'})
CASES = [
dict(skill='1.4.K3', wrong='動いているサーバーを直す', right='新しいサーバーに入れ替える',
 need='同じ役割のサーバーを必ず同じ状態にし、障害のときに原因を絞れるようにしたい',
 L=[('users', '担当者 6 人', ''), ('ec2', 'SSH で修正', '3 年分'), ('ci-warn', '14 台とも違う', '')], Lc=['直した記録がない', '増えた台だけ失敗'],
 R=[('ec2', '新しい AMI', ''), ('asg', '① 更新', '順に入れ替え'), ('ci-check', '14 台が同じ', '')], Rc=['SSH は使わない', '前の AMI に戻せる'],
 prob='3 年間 SSH で直してきた 14 台の設定がすべて違い、自動で増えた台だけがエラーを返した',
 key='「台ごとの差をなくす」→ イミュータブル ＋ Auto Scaling のインスタンスの更新',
 kw=('サーバーの状態の差（ドリフト）をなくしたい', 'イミュータブルデプロイ', '今の台を直すのは、急ぐ小さな変更のとき'),
 story='在庫のアプリは、EC2 の 14 台で動いています。困ったことがあると、担当者が SSH で入って直してきました。土曜の夜、Auto Scaling が 2 台を足すと、その 2 台だけがエラーを返しました。3 年分の修正が、入っていなかったのです。',
 fig=dict(title='|新しい台|を足してから、古い台を外す',
  groups=[('acct', '本番アカウント', 1, 0, 4, 2)],
  nodes=dict(im=('imagebuilder', '新しい AMI', 'v42', 0, 1), lt=('ec2', '起動テンプレート', '版 42', 1, 1), g=('asg', 'インスタンスの更新', '台数を保つ', 2, 1), n=('ec2', '新しい台', 'v42', 3, 0), o=('ec2', '古い台', 'v41', 3, 2), lb=('alb', 'ALB', 'ヘルスチェック', 4, 1), cw=('cloudwatch', 'アラーム', 'エラー率', 4, 0), rb=('ci-loop', '自動で戻す', '版 41', 2, 0)),
  edges=[('im', 'lt', 1, ''), ('lt', 'g', 2, ''), ('g', 'n', 3, ''), ('n', 'lb', 4, ''), ('g', 'o', None, 'dash'), ('o', 'lb', None, 'dash'), ('lb', 'cw', None, ''), ('cw', 'n', None, ''), ('g', 'rb', 5, 'bad')],
  steps=['設定もアプリも入った AMI を、パイプラインで作ります。', '起動テンプレートの新しい版にします。', 'インスタンスの更新が、新しい台を 2 割まで足しながら、順に入れ替えます。', 'ヘルスチェックに合格した台だけに、要求を送ります。古い台は、処理が終わってから止めます。', 'アラームが鳴ったら、前の版の台に戻します。']),
 code=dict(title='|台を入れ替える|設定を書く', sec='AWS CLI ・ EC2 Auto Scaling', cap='途中で様子を見て、アラームで戻す、インスタンスの更新', lang='bash',
  src='''aws autoscaling start-instance-refresh \\
  --auto-scaling-group-name stock-asg \\
  --desired-configuration '{
    "LaunchTemplate": {
      "LaunchTemplateName": "stock",
      "Version": "42" } }' \\
  --preferences '{
    "MinHealthyPercentage": 100,
    "MaxHealthyPercentage": 120,
    "InstanceWarmup": 180,
    "CheckpointPercentages": [ 20, 100 ],
    "CheckpointDelay": 600,
    "SkipMatching": true,
    "AutoRollback": true,
    "AlarmSpecification": {
      "Alarms": [ "stock-5xx", "stock-latency" ] } }'

aws autoscaling describe-instance-refreshes \\
  --auto-scaling-group-name stock-asg''', marks=[(9, '120', '先に 2 割を足してから外します。台数は減りません。'), (11, 'Checkpoint', '2 割を替えたら、10 分間様子を見ます。'), (14, 'AutoRollback', '失敗かアラームで、前の起動テンプレートに戻します。')]),
 table=dict(title='直すか、入れ替えるかの|違い|', cols=['', 'ミュータブル', 'イミュータブル'], rows=[('やり方', '今の台を更新する', '新しい台に替える'), ('台ごとの差', '時間とともに広がる', '**残らない**'), ('かかる時間', '**短い**', '起動の分だけ長い'), ('一時的な費用', '**増えない**', '新旧が並ぶ間は増える'), ('戻し方', '前の版をもう一度入れる', '前の台・前の AMI に替える'), ('例', 'CodeDeploy のインプレース', 'インスタンスの更新・ブルー/グリーン')], hi=1),
 quiz=[('Auto Scaling グループの EC2 が、長年の手作業の修正で台ごとに違う状態になっている。差をなくし、更新のたびに同じ状態の台だけにしたい。どうするか。',
  [('AMI をパイプラインで作り、インスタンスの更新で、すべての台を新しい台に入れ替える', '直すのではなく替えるので、差が残りません。'), ('全台に、同じ時刻に SSH で入って直す', '次の修正で、また差が出ます。'), ('最初の 1 台から、今の AMI を写して配る', '手作業の跡がそのまま入り、作り方も残りません。'), ('Auto Scaling を止め、14 台に固定する', '差は残り、急な増加にも対応できません。')]),
  ('この設定の更新で、10 台のうち 2 台が新しくなった。このあと、何が起きるか。',
  [('10 分間待ち、アラームが鳴らなければ残りを替える', '20% の所で、600 秒の様子見をします。鳴れば、前の設定に戻します。'), ('すぐに、残りの 8 台を同時に替える', '途中の確認の時間があり、台数の下限も守られます。'), ('人が承認するまで、止まったままになる', '承認ではなく、時間で進みます。'), ('2 台を消して、必ず最初からやり直す', '戻すのは、失敗かアラームのときだけです。')], '"MinHealthyPercentage": 100, "MaxHealthyPercentage": 120,\n"CheckpointPercentages": [20, 100], "CheckpointDelay": 600,\n"AutoRollback": true, "AlarmSpecification": {"Alarms": ["stock-5xx"]}')]),

dict(skill='1.4.1', wrong='取得用のキーをサーバーに置く', right='動く側のロールで読む',
 need='4 つの実行場所が、必要な成果物だけを、鍵を持たずに取得できるようにしたい',
 L=[('ec2', 'サーバー', ''), ('iam', '共通のキー', '全部読める'), ('ci-warn', '退職者も知る', '')], Lc=['変えると全部止まる', 'だれが読んだか不明'],
 R=[('ec2', 'サーバー', ''), ('iam', '② 専用のロール', '読むだけ'), ('ecr', '自分の成果物', '')], Rc=['短い権限を自動で更新', '範囲はアプリごと'],
 prob='成果物の取得用のアクセスキーが 14 台のファイルに書かれ、2 年前の退職者も知っていた',
 key='「成果物を取得する権限」→ EC2 はインスタンスプロファイル、ECS はタスク実行ロール',
 kw=('イメージを取得できず、ECS のタスクが始まらない', 'タスク実行ロールの ECR の権限と通信の経路', 'アプリが使う権限は、タスクロール'),
 story='サーバーの中を片付けていると、古い設定ファイルから、アクセスキーが見つかりました。成果物を取得するためのキーで、すべてのバケットを読めます。14 台で同じものを使い、2 年前に退職した人も知っています。',
 fig=dict(title='|取りに行く側|の、専用のロールで読む',
  groups=[('acct', '本番アカウント', 0, 0, 2, 2), ('acct', 'ツールアカウント', 3, 0, 4, 2)],
  nodes=dict(e=('ec2', 'EC2', '在庫', 0, 0), t=('ecs', 'ECS', 'カート', 0, 1), l=('lambda', 'Lambda', '決済', 0, 2), re=('iam', 'プロファイル', 's3:GetObject', 1, 0), rt=('iam', '実行ロール', 'ecr の取得', 1, 1), rl=('iam', 'デプロイのロール', '公開のとき', 1, 2), vp=('endpoint', 'VPC エンドポイント', '外を通らない', 2, 1), s=('s3', 'ZIP', 'stock/ だけ', 3, 0), ec=('ecr', 'イメージ', 'リポジトリの方針', 3, 1), k=('kms', 'キー', '復号の許可', 4, 0), ca=('codeartifact', '部品', 'ビルドだけ', 4, 2)),
  edges=[('e', 're', 1, ''), ('t', 'rt', 2, ''), ('l', 'rl', None, ''), ('re', 's', 3, ''), ('rt', 'vp', None, ''), ('vp', 'ec', 4, ''), ('rl', 'ec', None, ''), ('s', 'k', None, '')],
  steps=['EC2 は、インスタンスプロファイルのロールを使います。鍵のファイルは要りません。', 'ECS は、イメージの取得に実行ロールを使います。アプリが使うタスクロールとは別です。', '在庫のロールは、在庫の成果物だけを読めます。', '別のアカウントの ECR を読むには、リポジトリのポリシーでも許可します。']),
 code=dict(title='ECS の|2 つのロール|を分ける', sec='AWS CloudFormation ・ IAM', cap='イメージを取得する実行ロールと、アプリのタスクロール', lang='yaml',
  src='''ExecRole:                     # ECS が使う
  Type: AWS::IAM::Role
  Properties:
    AssumeRolePolicyDocument: *ecsTasks
    Policies:
      - PolicyName: pull
        PolicyDocument:
          Statement:
            - { Effect: Allow, Resource: "*",
                Action: ecr:GetAuthorizationToken }
            - { Effect: Allow, Resource: !Ref CartRepoArn,
                Action: [ ecr:BatchGetImage,
                          ecr:GetDownloadUrlForLayer ] }
            - { Effect: Allow, Resource: !GetAtt CartLog.Arn,
                Action: [ logs:CreateLogStream,
                          logs:PutLogEvents ] }
TaskRole:                     # アプリが使う
  Type: AWS::IAM::Role
  Properties:
    AssumeRolePolicyDocument: *ecsTasks
    ManagedPolicyArns: [ !Ref CartTablePolicy ]''', marks=[(10, 'AuthorizationToken', 'ログインの操作は、対象を絞れないので「*」にします。'), (11, 'CartRepoArn', '取得できるのは、カートのリポジトリだけです。'), (17, 'TaskRole', 'DynamoDB などを使う権限は、こちらに付けます。')]),
 table=dict(title='だれの権限で読むかを、|実行場所|ごとに覚える', cols=['実行場所', '成果物を読むロール', 'アプリが使うロール'], rows=[('EC2（CodeDeploy）', 'インスタンスプロファイル', '同じインスタンスプロファイル'), ('ECS', 'タスク実行ロール', 'タスクロール'), ('EKS', 'ノードのロール', 'EKS Pod Identity'), ('Lambda', '公開する人・デプロイのロール', '関数の実行ロール'), ('CodeBuild', 'サービスロール', 'サービスロール')], hi=1),
 quiz=[('ECS の Fargate のタスクが「CannotPullContainerError」で始まらない。タスクは非公開サブネットにあり、NAT ゲートウェイはない。タスク実行ロールの ECR の権限は正しい。どう直すか。',
  [('ECR の API と Docker の 2 つのインターフェイスエンドポイントと、S3 のゲートウェイエンドポイントを作る', 'イメージの中身は S3 から届くので、S3 への経路も要ります。'), ('タスクロールに、ECR の権限を足す', 'イメージの取得に使うのは、タスク実行ロールです。'), ('イメージのタグを latest に変える', '通信の経路がないことは変わりません。'), ('タスクのメモリを増やす', '始まる前の失敗で、メモリの問題ではありません。')]),
  ('CodeDeploy の EC2 へのデプロイが、DownloadBundle で AccessDenied になる。成果物は S3 にあり、CodeDeploy のサービスロールには S3 の権限がある。原因はどれか。',
  [('EC2 のインスタンスプロファイルに、S3 の読み取りの権限がない', '成果物を取りに行くのは EC2 の上のエージェントで、インスタンスのロールを使います。'), ('CodeDeploy のサービスロールの権限が足りない', 'サービスロールは、台やロードバランサーの操作に使います。'), ('S3 のバケットのバージョニングが無効である', '読む権限には関係しません。'), ('AppSpec のフックがない', 'フックは、なくてもかまいません。')])]),

dict(skill='1.4.2 1.4.K4', wrong='配る手順を人が実行する', right='エージェントとフックに任せる',
 need='止める・置く・始める・確かめるの順番を、すべての台で同じにしたい',
 L=[('users', '担当者', '手順書'), ('ec2', '1 台ずつ', '18 分'), ('ci-warn', '順番の間違い', '')], Lc=['14 台で 4 時間', '確認を忘れる'],
 R=[('codedeploy', '③ CodeDeploy', ''), ('ci-tool', 'エージェント', '各台'), ('ci-check', '自動の確認', '')], Rc=['14 台で 26 分', '失敗したら次へ進まない'],
 prob='手順書のとおりに 1 台ずつ公開していたが、5 台目で再起動を忘れ、古い版のまま 2 日動いた',
 key='「EC2 へ、決まった順に配る」→ CodeDeploy エージェント ＋ AppSpec のフック',
 kw=('EC2 とオンプレミスのサーバーに、同じ手順で配る', 'AWS CodeDeploy', 'エージェントの導入と更新は、Systems Manager で行う'),
 story='AMI の入れ替えは、週に 1 回です。しかし、在庫のアプリの小さな修正は、1 日に何度もあります。そのたびに AMI を作ると 40 分かかるので、アプリだけを配ることにしました。いまは、担当者が手順書を見ながら 1 台ずつ行っています。',
 fig=dict(title='|台を外し、入れ替え、確かめて|戻す',
  groups=[('acct', '本番アカウント', 1, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', '', 0, 1), s=('ssm', 'Systems Manager', 'エージェントを導入', 1, 0), cd=('codedeploy', 'CodeDeploy', '1 台ずつ', 1, 1), lb=('alb', 'ALB', '外す', 2, 0), st=('ci-loop', '止める・置く', 'BeforeInstall まで', 2, 1), ag=('ci-tool', 'エージェント', '443 で取りに行く', 2, 2), go=('ec2', '始める', 'ApplicationStart', 3, 1), v=('ci-check', '確かめる', 'ValidateService', 4, 1), b=('alb', 'ALB', '戻す', 4, 0), l=('logs', 'ログ', '', 4, 2)),
  edges=[('p', 'cd', 1, ''), ('s', 'cd', None, ''), ('cd', 'lb', 2, ''), ('cd', 'st', None, ''), ('ag', 'st', None, ''), ('st', 'go', 3, ''), ('go', 'v', 4, ''), ('v', 'b', 5, ''), ('v', 'l', None, '')],
  steps=['CodeDeploy が、対象の台を順に選びます。エージェントは Systems Manager で入れておきます。', 'ロードバランサーから外し、処理が終わるのを待ちます。', 'アプリを止め、成果物を置き、始めます。', '最後に、自分の画面が正しく返るかを確かめます。失敗なら、ここで止まります。', '合格した台を、ロードバランサーに戻します。']),
 code=dict(title='|フック|に、順番を書く', sec='AWS CodeDeploy ・ appspec.yml', cap='在庫のアプリを置き、始めてから確かめるもの', lang='yaml',
  src='''version: 0.0
os: linux
files:
  - source: /app
    destination: /opt/stock
file_exists_behavior: OVERWRITE
permissions:
  - object: /opt/stock
    owner: stock
hooks:
  ApplicationStop:
    - { location: scripts/stop.sh, timeout: 60, runas: root }
  AfterInstall:
    - { location: scripts/config.sh, timeout: 60, runas: root }
  ApplicationStart:
    - { location: scripts/start.sh, timeout: 60, runas: root }
  ValidateService:
    - { location: scripts/check.sh, timeout: 120, runas: stock }''', marks=[(6, 'OVERWRITE', '前からあるファイルを上書きします。書かないと、失敗になります。'), (11, 'ApplicationStop', '前回の成功した版に入っていたスクリプトが動きます。'), (17, 'ValidateService', '0 以外の終了コードで、この台は失敗になります。')]),
 table=dict(title='フックは、|この順番|で動く', cols=['順', 'イベント', '自分の処理', '使い方'], rows=[('1', 'BlockTraffic', '書けない', 'ロードバランサーから外す'), ('2', 'ApplicationStop', '書ける', 'アプリを止める'), ('3', 'DownloadBundle・Install', '書けない', '取得して置く'), ('4', 'BeforeInstall・AfterInstall', '書ける', '退避・設定・権限'), ('5', 'ApplicationStart', '書ける', 'アプリを始める'), ('6', 'ValidateService', '書ける', '動きを確かめる')], hi=5),
 quiz=[('EC2 とオンプレミスのサーバーに、同じアプリを配る。止める・置く・始める・確かめるの順番をそろえ、確認に失敗したら次の台に進まないようにしたい。どうするか。',
  [('CodeDeploy エージェントを入れ、AppSpec のフックに手順と確認のスクリプトを書く', '両方のサーバーに同じ手順で配れ、確認の失敗で止まります。'), ('ユーザーデータに、配る手順を書く', '起動のときに 1 回動くもので、アプリの更新には向きません。'), ('S3 の同期を、cron で 5 分ごとに動かす', '順番も確認もなく、全台が同時に変わります。'), ('Amazon ECS に、オンプレミスの OS を登録するだけにする', 'コンテナにしていないアプリは、そのままでは動きません。')]),
  ('CodeDeploy で、アプリの起動の後に /health が 200 を返すことを確かめ、返さなければその台を失敗にしたい。どのフックに書くか。',
  [('ValidateService', '起動の後の、動作の確認のための時点です。0 以外で終わると失敗になります。'), ('BeforeInstall', 'ファイルを置く前なので、新しい版は動いていません。'), ('ApplicationStop', '前の版を止める時点です。'), ('DownloadBundle', '自分の処理は書けません。')])]),

dict(skill='1.4.3', wrong='失敗したら何度もやり直す', right='最初の失敗から原因を絞る',
 need='失敗したデプロイの原因を 10 分以内に見つけ、同じ失敗をなくしたい',
 L=[('codedeploy', '失敗', ''), ('ci-loop', '6 回やり直し', ''), ('ci-warn', '3 時間', '')], Lc=['最後の表示だけを見る', '原因は別の所'],
 R=[('codedeploy', '最初の失敗', ''), ('logs', '④ 台のログ', ''), ('ci-check', '原因 1 つ', '')], Rc=['表示から順に絞る', '9 分で解決'],
 prob='「HEALTH_CONSTRAINTS」とだけ表示され、6 回やり直して 3 時間たっても原因が分からなかった',
 key='「すべてのイベントがスキップ」→ エージェント・通信・ロールを確かめる',
 kw=('すべてのライフサイクルイベントがスキップされる', 'エージェント停止・443 の通信・プロファイルを疑う', 'AllowTraffic の失敗は、ヘルスチェックの設定を疑う'),
 story='配る作業は 26 分になりました。それでも、ときどき失敗します。画面には「正常な台が足りない」としか出ません。担当者は 6 回やり直しました。本当の原因は、1 台目の、エージェントが止まっていたことでした。',
 fig=dict(title='|どこで止まったか|で、見る場所を決める',
  groups=[('acct', '本番アカウント', 1, 0, 4, 2)],
  nodes=dict(f=('codedeploy', '失敗', '全体の表示', 0, 1), i=('ci-search', '最初に失敗した台', '', 1, 1), a=('ci-list', 'すべてスキップ', '', 2, 0), d=('ci-list', 'DownloadBundle', '', 2, 1), h=('ci-list', 'AllowTraffic', '', 2, 2), a1=('ci-tool', 'エージェント', '停止・443', 3, 0), d1=('iam', 'S3 の権限', 'プロファイル', 3, 1), h1=('alb', 'ヘルスチェック', 'パス・ポート', 3, 2), l=('logs', 'CloudWatch Logs', '全台の記録', 4, 1), e=('eventbridge', '失敗の通知', '', 4, 0)),
  edges=[('f', 'i', 1, ''), ('i', 'a', 2, ''), ('i', 'd', 3, ''), ('i', 'h', 4, ''), ('a', 'a1', None, ''), ('d', 'd1', None, ''), ('h', 'h1', None, ''), ('d1', 'l', 5, '')],
  steps=['全体の表示ではなく、最初に失敗した台を開きます。', 'すべてのイベントがスキップなら、エージェントが仕事を受け取れていません。', '取得で止まったら、インスタンスのロールと、バケットのリージョンを見ます。', '最後の AllowTraffic で止まったら、ヘルスチェックの設定を見ます。', '台のログは、CloudWatch Logs に集めておきます。台が消えても調べられます。']),
 code=dict(title='原因を、|3 つの命令|で絞る', sec='AWS CLI ・ シェル', cap='失敗した台と、最初に失敗したイベントを取り出すもの', lang='bash',
  src='''# 1. 失敗した台を並べる
aws deploy list-deployment-targets \\
  --deployment-id d-9X1ABCDEF \\
  --target-filters TargetStatus=Failed

# 2. その台の、失敗したイベントとスクリプトのログを見る
aws deploy get-deployment-target \\
  --deployment-id d-9X1ABCDEF --target-id i-0abc1234 \\
  --query "deploymentTarget.instanceTarget.lifecycleEvents[?
    status=='Failed'].[lifecycleEventName,
    diagnostics.scriptName, diagnostics.logTail]"

# 3. 台の中で、エージェントの状態と記録を見る
systemctl status codedeploy-agent
tail -n 50 /var/log/aws/codedeploy-agent/codedeploy-agent.log
curl -sS -o /dev/null -w "%{http_code}\\n" \\
  https://codedeploy.ap-northeast-1.amazonaws.com''', marks=[(4, 'Failed', '成功やスキップは除きます。'), (11, 'logTail', 'スクリプトの出力の、最後の部分です。'), (14, 'codedeploy-agent', '止まっていると、すべてのイベントがスキップになります。')]),
 table=dict(title='表示から、|原因の見当|を付ける', cols=['表示', 'よくある原因', '直し方'], rows=[('HEALTH_CONSTRAINTS・全部スキップ', 'エージェントの停止・443 の通信・プロファイルなし', '1 台で状態を確かめる'), ('ApplicationStop の失敗', '前回の版のスクリプトの誤り', '失敗を無視する指定で 1 回公開'), ('file already exists', '手で置いたファイル', 'file_exists_behavior を指定'), ('AllowTraffic の失敗・ログなし', 'ヘルスチェックの設定の誤り', 'パス・ポート・しきい値を直す'), ('スクリプトの時間切れ', '後ろで動く処理が出力を握る', '出力をファイルか /dev/null へ')], hi=0),
 quiz=[('CodeDeploy の EC2 へのデプロイで、ある台のすべてのライフサイクルイベントが「スキップ」になり、全体は HEALTH_CONSTRAINTS で失敗した。最初に確かめるものはどれか。',
  [('その台のエージェントが動いているか、443 番で CodeDeploy に届くか、プロファイルがあるか', 'イベントが 1 つも動いていないので、台が仕事を受け取れていません。'), ('AppSpec の ValidateService のスクリプト', 'そこまで進んでいれば、前のイベントは成功になります。'), ('アプリのデータベースの性能', 'アプリはまだ始まっていません。'), ('ロードバランサーの証明書の期限', 'エージェントの仕事の受け取りには関係しません。')]),
  ('ApplicationStop で失敗する。スクリプトの誤りを直した新しい版を配っても、同じ所で失敗する。なぜか。どうすればよいか。',
  [('動くのは前回成功した版のスクリプトなので、--ignore-application-stop-failures を付けて 1 回公開する', '新しい版は、まだ置かれていません。1 回通れば、次からは直した版が使われます。'), ('新しい版の中のスクリプトを、もう一度直す', '新しい版のスクリプトは、この時点では使われません。'), ('デプロイ設定を AllAtOnce にする', '全部の台で、同じ失敗が起きます。'), ('EC2 のインスタンスの種類を変える', 'スクリプトの誤りは残ります。')])]),

dict(skill='1.4.4 1.4.K1', wrong='新しいタスクをすぐ利用者に見せる', right='テスト用の入口で先に試す',
 need='カートの新しい版を、利用者に見せる前に本番の環境で試し、だめなら数秒で戻したい',
 L=[('ecs', '新しいタスク', ''), ('alb', 'すぐに要求', ''), ('ci-warn', '割引が 0 円', '')], Lc=['本番だけの設定の誤り', '戻すのに 14 分'],
 R=[('ecs', '緑の環境', '0%'), ('lambda', '⑤ フック', '本番で試す'), ('alb', '切り替え', '')], Rc=['利用者には見えない', '前の版が 15 分残る'],
 prob='検証では正しかった割引が、本番の設定の違いで 0 円になり、14 分で 830 件の注文に影響した',
 key='「本番で、利用者に見せる前に確かめる」→ ECS のブルー/グリーン ＋ テストリスナー ＋ フック',
 kw=('コンテナを、切り替えの前に本番で試したい', 'ECS のブルー/グリーンデプロイとライフサイクルフック', '人の確認を待つなら、一時停止のフック'),
 story='EC2 の公開は落ち着きました。次は、ECS のカートです。ローリングで少しずつ入れ替えていましたが、新しいタスクは、始まるとすぐに利用者の要求を受けます。本番だけにある割引の設定の誤りに、先に気付くことができませんでした。',
 fig=dict(title='|テスト用の入口|から、先に試す',
  groups=[('acct', '本番アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', '利用者', '', 0, 0), h=('lambda', 'フック', '自動の試験', 0, 2), p=('alb', '本番の入口', '443', 1, 0), t=('alb', 'テストの入口', '8443', 1, 2), b=('ecs', '青：前の版', '15 分残す', 2, 0), g=('ecs', '緑：新しい版', '同じ台数', 2, 2), a=('cloudwatch', 'アラーム', 'エラー率・遅れ', 3, 1), ps=('users', '一時停止', '人の確認', 3, 2), r=('ci-loop', '青に戻す', '数秒', 4, 0), ok=('ci-check', '青を止める', '', 4, 2)),
  edges=[('u', 'p', None, ''), ('p', 'b', None, ''), ('h', 't', 2, ''), ('t', 'g', 1, ''), ('g', 'ps', 3, ''), ('p', 'g', 4, ''), ('g', 'a', None, ''), ('a', 'r', 5, 'bad'), ('a', 'ok', None, '')],
  steps=['新しい版を、同じ台数だけ用意します。利用者の要求は、まだ来ません。', 'フックの Lambda が、テストの入口から注文と割引を試します。', '大きな変更のときだけ、人の確認を待ちます。', '本番の入口を、新しい版に切り替えます。', '前の版を 15 分残します。アラームが鳴れば、入口の向きを戻します。']),
 code=dict(title='ブルー/グリーンと|フック|の設定', sec='AWS CloudFormation ・ Amazon ECS（抜粋）', cap='テストの要求を送った後に、自動の試験と人の確認を入れるもの', lang='yaml',
  src='''CartService:
  Type: AWS::ECS::Service
  Properties:
    DeploymentConfiguration:
      Strategy: BLUE_GREEN
      BakeTimeInMinutes: 15
      Alarms: { Enable: true, Rollback: true,
                AlarmNames: [ cart-5xx, cart-latency ] }
      LifecycleHooks:
        - HookTargetArn: !GetAtt CartTest.Arn
          RoleArn: !GetAtt HookRole.Arn
          LifecycleStages: [ POST_TEST_TRAFFIC_SHIFT ]
    LoadBalancers:
      - ContainerName: cart
        ContainerPort: 8080
        TargetGroupArn: !Ref Blue
        AdvancedConfiguration:
          AlternateTargetGroupArn: !Ref Green
          ProductionListenerRule: !Ref ProdRule
          TestListenerRule: !Ref TestRule
          RoleArn: !GetAtt EcsLbRole.Arn''', marks=[(6, 'Bake', '切り替えた後、前の版を 15 分残します。'), (12, 'POST_TEST', 'テストの入口に要求が流れた後に、Lambda を呼びます。FAILED を返すと、戻します。'), (20, 'TestListenerRule', '利用者には知らせない、確認のための入口です。')]),
 table=dict(title='ECS のデプロイの方法を、|見せ方|で選ぶ', cols=['方法', '新しい版への要求', '追加の台数', '戻し方'], rows=[('ローリング', '始まった分から', '少し', '前の版を出し直す'), ('ブルー/グリーン', '試した後に 100%', '同じ台数', '**数秒で戻す**'), ('カナリア', '10% → 残り', '同じ台数', '**数秒で戻す**'), ('リニア', '10% ずつ', '同じ台数', '**数秒で戻す**')], hi=1),
 quiz=[('ECS のサービスを更新する。新しい版を、利用者の要求を送る前に本番の環境で自動で試し、失敗したら切り替えずに終えたい。どうするか。',
  [('ECS のブルー/グリーンデプロイで、テストリスナーと、POST_TEST_TRAFFIC_SHIFT のフックを設定する', 'テストの要求の後に Lambda が試し、失敗を返せば切り替わりません。'), ('ローリングで、最小の正常率を 100% にする', '台数は保てますが、始まったタスクはすぐに利用者の要求を受けます。'), ('検証の環境で、もう 1 回テストする', '本番だけの設定の誤りは見つかりません。'), ('タスク定義のヘルスチェックの間隔を短くする', '動いているかは分かりますが、割引の計算は確かめられません。')]),
  ('ECS のブルー/グリーンデプロイで、切り替えの前に、担当者が画面を見て承認するまで待たせたい。長く返事がなければ、前の版のままにしたい。自分で作る物を最小にするには、どうするか。',
  [('一時停止（PAUSE）のフックを置き、時間切れの動作を ROLLBACK にする', '承認は ContinueServiceDeployment で伝えます。時間切れなら、自動で戻ります。'), ('Lambda のフックで、15 分以上待ち続ける', 'Lambda の実行時間の上限を超えます。'), ('ベイク時間を 24 時間にする', '切り替えた後の時間なので、利用者にはもう見えています。'), ('サービスの希望のタスク数を 0 にする', 'アプリが止まります。')])]),

dict(skill='1.4.K1', wrong='kubectl を手で実行する', right='Git の内容に合わせ続ける',
 need='4 つの EKS クラスターの状態を、いつも Git と同じに保ちたい',
 L=[('users', '担当者 5 人', 'kubectl'), ('eks', '4 クラスター', ''), ('ci-warn', '大阪だけ古い', '')], Lc=['だれの変更か不明', '管理者の権限を配る'],
 R=[('git', '変更は Git だけ', ''), ('ci-loop', '⑥ Argo CD', '合わせ続ける'), ('eks', '4 クラスター', '')], Rc=['手の変更は元に戻る', '前のコミットに戻せる'],
 prob='急ぎの修正を kubectl で 3 つのクラスターに当て、大阪の 1 つを忘れて、訓練で古い版が動いた',
 key='「複数の EKS を、Git に合わせる」→ GitOps（EKS の Argo CD の機能）',
 kw=('Kubernetes のマニフェストを Git で管理し、差を自動で直す', 'EKS Capabilities の Argo CD', 'パイプラインから直接配るなら、CodePipeline の EKS のデプロイ'),
 story='ECS のカートは、安全に切り替わるようになりました。検索と推薦のアプリは、EKS の 4 つのクラスターで動いています。5 人の担当者が、手元から kubectl で変更します。先月の急ぎの修正は、大阪にだけ入っていませんでした。',
 fig=dict(title='|Git に書いた状態|に、4 つを合わせる',
  groups=[('acct', 'ツールアカウント', 0, 0, 2, 2), ('acct', '本番アカウント', 3, 0, 4, 2)],
  nodes=dict(c=('codebuild', 'ビルド', 'イメージ', 0, 1), g=('git', '設定のリポジトリ', 'マニフェスト', 1, 1), pr=('ci-chat', '承認', 'プルリクエスト', 1, 0), a=('ci-loop', 'Argo CD', 'AWS が運用', 2, 1), id=('idc', 'IAM Identity Center', '見る人の権限', 2, 0), t=('eks', '東京 2 つ', '', 3, 0), o=('eks', '大阪 2 つ', '', 3, 2), r=('ci-check', 'カナリア', 'Argo Rollouts', 4, 0), d=('ci-warn', '手の変更', '自動で戻す', 4, 2)),
  edges=[('c', 'g', 1, ''), ('pr', 'g', 2, ''), ('g', 'a', 3, ''), ('id', 'a', None, ''), ('a', 't', 4, ''), ('a', 'o', None, ''), ('t', 'r', None, ''), ('d', 'o', 5, 'bad')],
  steps=['ビルドが、新しいイメージの番号を、設定のリポジトリに書きます。', '変更は、プルリクエストで承認します。クラスターの管理者の権限は配りません。', 'Argo CD が、Git の変化に気付きます。', '4 つのクラスターを、同じ内容に合わせます。', 'だれかが手で変えても、Git の内容に戻ります。']),
 code=dict(title='|Git の場所|と、|合わせ方|を書く', sec='Argo CD ・ Application', cap='検索のアプリを大阪のクラスターに配り、差を自動で直すもの', lang='yaml',
  src='''apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: search-osaka
  namespace: argocd
spec:
  project: shop
  source:
    repoURL: https://github.com/example/deploy.git
    targetRevision: main
    path: search/overlays/osaka
  destination:
    name: osaka-1
    namespace: search
  syncPolicy:
    automated:
      prune: true
      selfHeal: true''', marks=[(11, 'overlays/osaka', '共通の内容に、大阪だけの違いを重ねます。'), (17, 'prune', 'Git から消した物は、クラスターからも消します。'), (18, 'selfHeal', '手で変えた所を、Git の内容に戻します。')]),
 table=dict(title='実行場所ごとの、|標準の出し方|', cols=['場所', '道具', '選べる方法'], rows=[('EC2・オンプレミス', 'CodeDeploy', 'インプレース・ブルー/グリーン（EC2）'), ('EC2（AMI ごと）', 'インスタンスの更新', '順に入れ替え・確認の時間'), ('ECS', 'ECS のデプロイ', 'ローリング・ブルー/グリーン・カナリア・リニア'), ('EKS', 'Argo CD・CodePipeline', 'ローリング。カナリアは Argo Rollouts'), ('Lambda', 'CodeDeploy・SAM', 'カナリア・リニア・一度に全部')], hi=3),
 quiz=[('4 つの EKS クラスターを、Git のマニフェストと常に同じ状態に保ち、手での変更は自動で戻したい。GitOps の道具そのものの運用は、避けたい。どうするか。',
  [('EKS の Argo CD の機能を使い、Git を元に、自動の同期と自己修復を有効にする', 'Argo CD の運用は AWS が行い、差は自動で直ります。'), ('EC2 に Jenkins を立て、kubectl apply を毎晩動かす', 'サーバーの運用が増え、消した物も残ります。'), ('CodeDeploy エージェントを、EKS のノードに入れる', 'Kubernetes のマニフェストは扱えません。'), ('担当者に、変更のたびに 4 つとも実行するよう伝える', '忘れる問題が残ります。')]),
  ('CodePipeline の EKS へのデプロイの作業が「Unauthorized」で失敗する。パイプラインのロールには eks:DescribeCluster がある。足りないものはどれか。',
  [('クラスターの側で、そのロールにアクセスエントリと必要な Kubernetes の権限を与えること', 'IAM の権限だけでは、クラスターの中の操作はできません。'), ('ノードのロールへの、管理者の権限', '操作するのは、パイプラインのロールです。'), ('ECR のタグの上書きの許可', '認可のエラーには関係しません。'), ('クラスターの Kubernetes の版の更新', '権限は変わりません。')])]),

dict(skill='1.4.K2', wrong='台の中にファイルを保存する', right='役割に合う場所に出す',
 need='いつ台を入れ替えても、利用者のファイルとログイン状態が消えないようにしたい',
 L=[('ec2', '更新', ''), ('ebs', '台のディスク', '画像 9 万枚'), ('ci-warn', '画像が消えた', '')], Lc=['台ごとに中身が違う', 'ログインも切れる'],
 R=[('asg', '自由に入れ替え', ''), ('efs', '⑦ EFS', '共有'), ('s3', 'S3', '画像')], Rc=['どの台でも同じ', '台は使い捨て'],
 prob='AMI の入れ替えで、台のディスクに保存していた店舗の画像 9 万枚のうち 2.1 万枚が消えた',
 key='「入れ替えても消えない」→ 画像は S3、共有のファイルは EFS、セッションは ElastiCache・DynamoDB',
 kw=('複数の AZ の EC2 から、同じファイルを読み書き', 'Amazon EFS', '1 台だけの速いディスクは EBS、画像の配信は S3'),
 story='最後に、入れ替えの考え方を、在庫のアプリの全体に広げました。すると、店舗から画像がなくなったと連絡がありました。画像を、台のディスクに保存していたのです。新しい台には、その画像がありません。',
 fig=dict(title='台には、|消えてよい物|だけを置く',
  groups=[('acct', '本番アカウント', 0, 0, 4, 2)],
  nodes=dict(a=('asg', 'AZ-a の台', '', 0, 0), b=('asg', 'AZ-c の台', '', 0, 2), t=('ci-code', '台のディスク', '一時ファイルだけ', 1, 1), e=('efs', 'EFS', '帳票のひな形', 2, 0), s=('s3', 'S3', '店舗の画像', 2, 1), r=('elasticache', 'ElastiCache', 'ログイン状態', 2, 2), cf=('cloudfront', 'CloudFront', '画像の配信', 3, 1), bk=('backup', 'AWS Backup', '', 3, 0), l=('logs', 'CloudWatch Logs', 'ログ', 3, 2), u=('users', '店舗', '', 4, 1)),
  edges=[('a', 't', None, 'dash'), ('b', 't', None, 'dash'), ('a', 'e', 1, ''), ('t', 's', 2, ''), ('b', 'r', 3, ''), ('s', 'cf', 4, ''), ('cf', 'u', None, ''), ('e', 'bk', None, ''), ('r', 'l', None, 'dash')],
  steps=['複数の台で読み書きするひな形は、EFS に置きます。', '店舗の画像は、S3 に直接置きます。', 'ログイン状態は、ElastiCache に置きます。', '画像は、CloudFront から配ります。台は通りません。']),
 code=dict(title='EFS を、|起動のとき|につなぐ', sec='AWS CloudFormation ・ Amazon ECS', cap='どの AZ のタスクからも、同じひな形を暗号化した通信で読むもの', lang='yaml',
  src='''ReportTask:
  Type: AWS::ECS::TaskDefinition
  Properties:
    NetworkMode: awsvpc
    RequiresCompatibilities: [ FARGATE ]
    TaskRoleArn: !GetAtt ReportTaskRole.Arn
    Volumes:
      - Name: templates
        EFSVolumeConfiguration:
          FilesystemId: !Ref SharedFs
          TransitEncryption: ENABLED
          AuthorizationConfig:
            AccessPointId: !Ref ReportAp
            IAM: ENABLED
    ContainerDefinitions:
      - Name: report
        Image: !Ref ReportImage
        MountPoints:
          - SourceVolume: templates
            ContainerPath: /templates
            ReadOnly: true''', marks=[(11, 'TransitEncryption', '通信を暗号化します。IAM の認可にも必要です。'), (13, 'AccessPoint', '帳票用の入口です。見えるフォルダと利用者を固定します。'), (21, 'ReadOnly', '読むだけにします。ひな形の変更は、パイプラインで行います。')]),
 table=dict(title='データの置き場を、|使い方|で選ぶ', cols=['置き場', '使い方', '複数の台', '入れ替えたとき'], rows=[('EBS', 'データベース・速いディスク', '同じ AZ の中だけ', '付け替えが要る'), ('インスタンスストア', '一時ファイル・キャッシュ', 'できない', '消える'), ('EFS', '共有のファイル（Linux）', '**複数の AZ**', 'そのまま使える'), ('S3', '画像・ログ・成果物', '**どこからでも**', 'そのまま使える'), ('ElastiCache・DynamoDB', 'セッション', '**どこからでも**', 'そのまま使える')], hi=2),
 quiz=[('複数の AZ の EC2 で動く Linux のアプリが、同じフォルダのファイルを読み書きする。台は毎週入れ替える。アプリの変更は、できるだけ小さくしたい。どこに置くか。',
  [('Amazon EFS', '複数の AZ から同時に、普通のフォルダとして使えます。'), ('EBS のマルチアタッチ', '同じ AZ の中だけで、対応するファイルシステムも要ります。'), ('インスタンスストア', '台を止めると消えます。'), ('各台の EBS に置き、夜に写す', '台ごとに差が出て、昼の変更が失われます。')]),
  ('EC2 の入れ替えのたびに、利用者がログアウトされる。セッションは、各台のメモリにある。スティッキーセッションは有効にしている。どう直すか。',
  [('セッションを ElastiCache か DynamoDB に移す', '台が消えても、別の台が同じセッションを使えます。'), ('スティッキーセッションの時間を長くする', '送り先の台がなくなれば、セッションも失われます。'), ('入れ替えを、月に 1 回に減らす', '回数が減るだけで、パッチも遅れます。'), ('ALB を Network Load Balancer に替える', 'セッションの置き場は変わりません。')])])]
SERVICES = [('codedeploy', 'AWS CodeDeploy', 'EC2・オンプレミス・Lambda への、手順つきの配布'), ('asg', 'EC2 Auto Scaling', 'インスタンスの更新で、台を順に入れ替える'), ('ecs', 'Amazon ECS', 'ブルー/グリーン・カナリアの切り替え'), ('eks', 'Amazon EKS', 'Argo CD の機能で、Git に合わせる'), ('lambda', 'AWS Lambda', '切り替えの前後の、自動の試験'), ('ssm', 'AWS Systems Manager', 'エージェントの導入と更新'), ('efs', 'Amazon EFS', '複数の AZ で共有するファイル'), ('iam', 'AWS IAM', '成果物を読む、専用のロール')]
SOURCES = [D + x for x in ('autoscaling/ec2/userguide/asg-instance-refresh.html|EC2 Auto Scaling：インスタンスの更新', 'codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html|CodeDeploy：AppSpec のフック', 'codedeploy/latest/userguide/troubleshooting-deployments.html|CodeDeploy：EC2 のデプロイの問題', 'codedeploy/latest/userguide/deployment-configurations.html|CodeDeploy：デプロイ設定', 'AmazonECS/latest/developerguide/blue-green-deployment-how-it-works.html|ECS：ブルー/グリーンデプロイ', 'AmazonECS/latest/developerguide/deployment-lifecycle-hooks.html|ECS：ライフサイクルフック', 'AmazonECS/latest/developerguide/pause-lifecycle-hooks.html|ECS：一時停止のフック', 'AmazonECS/latest/developerguide/task_execution_IAM_role.html|ECS：タスク実行ロール', 'eks/latest/userguide/argocd.html|EKS：Argo CD の機能', 'AmazonECS/latest/developerguide/efs-volumes.html|ECS：EFS のボリューム')]
