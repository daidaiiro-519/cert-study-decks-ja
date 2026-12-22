"""SAP-C03 分野1 その2（タスク 1.1 後半：コンテナ・サービス間通信・スケーリング・入口・エッジ）の原稿。内容だけを書く。"""
META = dict(
 id='sap-1b', task='1.1', title='コンテナとエッジの設計', part_title='分野1 その2', task_ja='クラウド向けに構築するアーキテクチャを設計する（後半：コンテナ・サービス間通信・スケーリング・入口・エッジ）',
 hero=('コンテナを任せ、', 'エッジで受ける'), hero_sub='ECS・EKS・Fargate・Service Connect・VPC Lattice・ECR・Auto Scaling・ALB／NLB・CloudFront Functions',
 intro='みなと商店グループは、イベントでつないだ注文の後段に続き、通販サイトと受発注サービスをマイクロサービスに分けました。サービスは 20 に増え、コンテナの配置、サービスどうしの通信、イメージの管理、負荷の増減、入口の作り方が課題になりました。このデッキでは、実行基盤を任せる、サービスを名前でつなぐ、負荷に合わせて受ける、の 3 つを扱います。',
 how_title='コンテナの設計は、|実行・通信・入口|に分ける',
 how=[('1. 実行を任せる', 'blue', 'ecr:ECR|イメージの検査 -> ecs:ECS・EKS|配置と維持', ['Kubernetes の API が必要なら EKS、不要なら ECS を選びます。', 'Fargate と EKS Auto Mode は、ノードの管理を AWS に任せます。', 'イメージは継続的にスキャンし、古いものは自動で削除します。']),
      ('2. 通信をつなぐ', 'purple', 'ecs:ECS|名前で呼ぶ -> vpcsvc:Lattice|VPC をまたぐ', ['ECS のサービスどうしは、Service Connect の短い名前で呼びます。', 'VPC とアカウントをまたぐときは、VPC Lattice で公開します。', 'どちらも、コードを変えずに通信の指標とログを取れます。']),
      ('3. 負荷と入口', 'green', 'cloudfront:CloudFront|エッジの処理 -> alb:ALB・NLB|振り分け', ['増減の指標は、負荷の種類で選びます。', '入口は、HTTP の振り分けなら ALB、固定 IP や TCP なら NLB です。', 'ヘッダーや URL の軽い変更は、エッジの関数で行います。'])],
 how_note='コンテナの問題では、Kubernetes が要件にあるか、ノードを管理したくないか、VPC やアカウントをまたぐか、HTTP か TCP かを読み取ります。この 4 つで、実行基盤と通信と入口の候補が 1 つか 2 つに絞られます。',
 goal='コンテナを任せ、入口とエッジで受ける', back='13 の間違いを直した構成',
 zones=[('エッジ', 'blue', 1, ['⑫cloudfront:CloudFront Functions|URL とヘッダーの変更', '⑬lambda:Lambda@Edge|外部の確認が要る処理']),
        ('入口', 'purple', 1, ['⑩alb:共有の ALB|Ingress をまとめる', '⑪nlb:NLB|固定 IP と TCP', '⑦lambda:Lambda|同時実行を割り当てる']),
        ('コンテナ', 'green', 1, ['①ecs:ECS on Fargate|サーバーを管理しない', '②eks:EKS Auto Mode|ノードを任せる', '⑧asg:待ち件数で増減|1 タスクあたり', '⑨ec2:Karpenter|ノードも増やす']),
        ('通信とイメージ', 'amber', 1, ['③ecs:Service Connect|ECS どうしを名前で', '④vpcsvc:VPC Lattice|VPC をまたぐ公開', '⑤ecr:継続的スキャン|毎日の新しい脆弱性', '⑥ecr:ライフサイクル|古いイメージを削除'])],
 links=['a>c', 'b>c', 'c>f', 'c>g', 'f>j', 'g>k'],
 goal_note='みなと商店グループの完成図です。左から、エッジ、入口、コンテナ、通信とイメージです。番号は、このあとのケースの番号と同じです。',
 closing=('要件の言葉から、', '任せる範囲を決める'),
 rules=[('Kubernetes が要件かを見る', '要件になければ ECS、あれば EKS を選ぶ'), ('増減の指標を負荷に合わせる', '要求数・待ち件数・時刻のどれかを選ぶ'), ('エッジの処理は軽いものから', '通信や本文が要るときだけ Lambda@Edge にする')],
 next='次は「分野1 その3・ネットワークの設計」（タスク 1.2）',
 terms={'Pod': 'Kubernetes で、一緒に動くコンテナのまとまり。配置の最小の単位', 'Ingress': 'Kubernetes で、外からの HTTP の通信を、どの Service に送るかを書く設定'})

ITEMS = [
 ('1.1.6', 'Design container orchestration for microservices by using managed services (for example, Amazon EKS, Amazon ECS, AWS Fargate).', 'マネージドサービスを使い、マイクロサービスのコンテナオーケストレーションを設計する', [1, 2]),
 ('1.1.7', 'Design service mesh architectures that facilitate microservice communication and observability (for example, by using Amazon VPC Lattice, Amazon ECS Service Connect).', 'マイクロサービスの通信とオブザーバビリティを助ける、サービスメッシュのアーキテクチャを設計する', [3, 4]),
 ('1.1.8', 'Manage container images by configuring security scans and lifecycle policies (for example, by using Amazon ECR).', 'セキュリティスキャンとライフサイクルポリシーを設定し、コンテナイメージを管理する', [5, 6]),
 ('1.1.9', 'Design auto scaling patterns for serverless and containerized workloads (for example, by using Lambda concurrency, Horizontal Pod Autoscaler, Cluster Autoscaler, Amazon ECS service auto scaling, AWS Application Auto Scaling).', 'サーバーレスとコンテナのワークロードの、自動スケーリングのパターンを設計する', [7, 8, 9]),
 ('1.1.10', 'Design ingress patterns and optimize resources for specific usage patterns (for example, Application Load Balancer, Network Load Balancer, AWS Load Balancer Controller, Amazon API Gateway).', '入口（イングレス）のパターンを設計し、使い方に合わせてリソースを最適化する', [10, 11]),
 ('1.1.11', 'Design edge architectures to meet latency requirements (for example, by using Amazon CloudFront Functions, Lambda@Edge).', 'レイテンシーの要件を満たす、エッジのアーキテクチャを設計する', [12, 13]),
]

CASES = [
dict(skill='1.1.6', wrong='EC2 に手作業で配置', right='ECS on Fargate で動かす',
 need='サーバーの管理をなくし、20 のサービスを個別に更新したい',
 L=[('users', '運用担当', 'SSH で配置'), ('ec2', 'EC2', '複数のサービス'), ('ec2', 'EC2', 'OS の更新')], Lc=['1 つの更新で全体を停止', 'OS のパッチも利用者の作業'],
 R=[('ecr', 'ECR', 'イメージ'), ('ecs', '① ECS サービス', '必要な数を維持'), ('fargate', 'Fargate', 'サーバー管理なし')], Rc=['停止したタスクを自動で交換', 'サービスごとに更新'],
 prob='EC2 に複数のサービスを手作業で配置し、1 つの更新のたびに同じ EC2 の全サービスが停止する',
 key='「コンテナ」「サーバーを管理しない」「Kubernetes の要件なし」→ ECS on Fargate',
 story='みなと商店グループは、通販サイトを 20 のサービスに分けました。運用担当は EC2 に SSH で接続し、手作業でコンテナを配置していたため、1 つの更新のたびに同じ EC2 のほかのサービスも停止していました。',
 fig=dict(title='ECS サービスが、|必要な数のタスク|を維持する',
  groups=[('vpc', '通販の VPC', 1, 0, 3, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), alb=('alb', 'ALB', 'ヘルスチェック', 1, 1), t1=('fargate', 'タスク（AZ-a）', '注文サービス', 2, 0), t2=('fargate', 'タスク（AZ-c）', '注文サービス', 2, 1), t3=('fargate', 'タスク（AZ-d）', '注文サービス', 2, 2), db=('aurora', 'Aurora', '', 3, 1), ecs=('ecs', 'ECS サービス', '必要な数＝3', 3, 0), ecr=('ecr', 'ECR', 'イメージ', 4, 0), cw=('cloudwatch', 'CloudWatch', 'ログと指標', 4, 2)),
  edges=[('u', 'alb', 1, ''), ('alb', 't1', 2, ''), ('alb', 't2', None, ''), ('alb', 't3', None, ''), ('ecs', 't1', 3, ''), ('ecr', 'ecs', 4, ''), ('t2', 'db', None, ''), ('t3', 'cw', 5, '')],
  steps=['お客様の要求は、ALB が受けます。', 'ALB は、ヘルスチェックに合格したタスクだけに振り分けます。', 'ECS サービスは、停止したタスクを自動で起動し直し、3 つの AZ に分散します。', '更新のときは、新しいイメージのタスクを起動してから、古いタスクを停止します。', 'ログと指標は CloudWatch に送ります。Fargate では OS のパッチは AWS が適用します。']),
 code=dict(title='タスク定義に、|権限と大きさ|を書く', sec='Amazon ECS ・ タスク定義', cap='CloudFormation で、Fargate のタスク定義を作るもの', lang='yaml',
  src='''OrderTask:
  Type: AWS::ECS::TaskDefinition
  Properties:
    RequiresCompatibilities: [FARGATE]
    NetworkMode: awsvpc
    Cpu: "512"
    Memory: "1024"
    ExecutionRoleArn: !GetAtt PullRole.Arn
    TaskRoleArn: !GetAtt OrderAppRole.Arn
    ContainerDefinitions:
      - Name: order
        Image: !Sub "${Repo}:1.8.2"
        PortMappings: [{ ContainerPort: 8080 }]''', marks=[(5, 'awsvpc', 'タスクごとに ENI が付き、タスク単位でセキュリティグループを設定できます。'), (8, 'ExecutionRoleArn', 'ECS がイメージの取得とログの出力に使うロールです。'), (9, 'TaskRoleArn', 'アプリのコードが AWS のサービスを呼ぶときに使うロールです。')]),
 table=dict(title='コンテナの実行基盤は、|管理の範囲|で選ぶ', cols=['選択肢', '向く場面'], rows=[('ECS on Fargate', 'サーバーを管理せず、AWS のサービスと組み合わせて使う'), ('ECS Managed Instances', 'EC2 の種類を選びつつ、起動・パッチ・縮小は AWS に任せる'), ('ECS on EC2', 'ホストの設定まで、すべて自分で管理する必要がある'), ('EKS', 'Kubernetes の API・ツール・既存のマニフェストを使う'), ('Lambda', '短い処理をイベントで動かす。1 回 15 分まで')], hi=0),
 quiz=[('20 のサービスを EC2 から移行する。Kubernetes の経験者はおらず、サーバーのパッチ適用をなくし、サービスごとに停止なしで更新したい。運用の負荷が最も小さい構成はどれか。',
  [('Amazon ECS のサービスを、Fargate で実行する', 'サーバーの管理が不要で、サービスごとにローリング更新できます。'), ('Amazon EKS を、セルフマネージドノードで実行する', 'ノードの更新と Kubernetes の運用が利用者の作業になります。'), ('EC2 に Docker を入れ、Systems Manager で配置する', '配置は自動化できますが、OS の管理と停止時の復旧が残ります。'), ('1 つの大きな EC2 に全サービスをまとめる', '1 台の障害と更新が、全サービスに影響します。')]),
  ('Fargate のタスクが、イメージの取得で AccessDenied になり起動しない。アプリのコードは S3 を読む権限を持っている。確認する設定はどれか。',
  [('タスク実行ロールに、ECR からイメージを取得する権限があるか', 'イメージの取得は、ECS がタスク実行ロールで行います。'), ('タスクロールに、S3 を読む権限があるか', 'タスクロールは、起動した後のアプリが使うロールです。'), ('ALB のヘルスチェックのパスが正しいか', '起動した後の確認で、イメージの取得には関係しません。'), ('サービスの必要なタスク数が足りているか', '数を増やしても、取得の権限がなければ起動できません。')])]),

dict(skill='1.1.6', wrong='ノードを自分で管理', right='EKS Auto Mode を使う',
 need='Kubernetes のマニフェストを維持し、ノードの管理を減らしたい',
 L=[('eks', 'EKS', 'コントロールプレーン'), ('ec2', 'ノードグループ', '手で更新'), ('users', '運用担当', '週 2 日の作業')], Lc=['ノードの更新が遅れる', 'アドオンの版も個別に管理'],
 R=[('eks', '② EKS', 'Auto Mode'), ('ec2', 'ノード', '自動で作成・交換'), ('users', '運用担当', 'アプリに集中')], Rc=['Pod に合わせてノードを追加', '使わないノードは削除'],
 prob='買収した会社の Kubernetes のアプリを EKS に移したが、ノードとアドオンの更新に毎週 2 日かかる',
 key='「Kubernetes の API を使う」「ノードの運用を最小に」→ EKS Auto Mode（または Fargate）',
 story='自社のサービスは ECS on Fargate に移りました。グループに加わった水産加工の会社は、Kubernetes のマニフェストとツールを使っています。EKS に移したものの、ノードとアドオンの更新が運用担当の負担になりました。',
 fig=dict(title='Pod の要求から、|ノードを自動で用意|する',
  groups=[('acct2', 'AWS が管理', 1, 0, 1, 2), ('vpc', '加工会社の VPC', 2, 0, 4, 2)],
  nodes=dict(dev=('users', '開発チーム', 'kubectl apply', 0, 1), cp=('eks', 'EKS', 'コントロールプレーン', 1, 1), am=('eks', 'Auto Mode', 'ノードの管理', 1, 2), n1=('ec2', 'ノード（AZ-a）', 'オンデマンド', 2, 0), n2=('ec2', 'ノード（AZ-c）', 'スポット', 2, 2), p1=('ci-cube', '受注の Pod', '', 3, 0), p2=('ci-cube', '帳票の Pod', '', 3, 2), id=('role', 'Pod Identity', 'Pod ごとの権限', 4, 0), s=('s3', 'S3', '', 4, 1)),
  edges=[('dev', 'cp', 1, ''), ('cp', 'am', 2, ''), ('am', 'n2', 3, ''), ('cp', 'n1', None, ''), ('n1', 'p1', None, ''), ('n2', 'p2', 4, ''), ('p1', 'id', 5, ''), ('id', 's', None, '')],
  steps=['開発チームは、今までと同じマニフェストを適用します。', 'コントロールプレーンは、EKS が複数の AZ で運用します。', '空きが足りない Pod があると、Auto Mode が条件に合うノードを作成します。', '帳票のように中断できる Pod は、スポットのノードに配置します。', 'EKS Pod Identity で、Pod ごとに IAM ロールの権限を渡します。']),
 code=dict(title='Pod の|要求量と配置|を書く', sec='Amazon EKS ・ Deployment', cap='Kubernetes のマニフェストで、要求量と AZ への分散を指定するもの', lang='yaml',
  src='''apiVersion: apps/v1
kind: Deployment
metadata: { name: juchu }
spec:
  replicas: 3
  selector: { matchLabels: { app: juchu } }
  template:
    metadata: { labels: { app: juchu } }
    spec:
      serviceAccountName: juchu
      topologySpreadConstraints:
        - { topologyKey: topology.kubernetes.io/zone, maxSkew: 1,
            whenUnsatisfiable: DoNotSchedule,
            labelSelector: { matchLabels: { app: juchu } } }
      containers:
        - name: app
          image: minato/juchu:2.4.0
          resources: { requests: { cpu: 500m, memory: 1Gi } }''', marks=[(10, 'serviceAccountName', 'Pod Identity で IAM ロールと関連付けるサービスアカウントです。'), (12, 'topologyKey', 'Pod を AZ に均等に分けます。'), (18, 'requests', 'この値をもとに、必要なノードの大きさと数が決まります。')]),
 table=dict(title='EKS のノードは、|任せる範囲|で選ぶ', cols=['方式', 'AWS が管理する範囲', '利用者の作業'], rows=[('Auto Mode', 'ノードの作成・交換・主要なアドオン', 'アプリと、ノードプールの条件'), ('マネージドノードグループ', 'ノードの作成と更新の手順', '更新の実行と、アドオンの管理'), ('Fargate', 'Pod ごとの実行環境', 'DaemonSet や特権コンテナは使えない'), ('セルフマネージドノード', 'なし', 'AMI・更新・参加の設定のすべて')], hi=0),
 quiz=[('買収した会社の Kubernetes のアプリを AWS で動かす。既存のマニフェストと Helm チャートを使い続け、ノードの更新とスケーリングの作業を最小にしたい。最も適切なものはどれか。',
  [('Amazon EKS Auto Mode を使う', 'Kubernetes の API のまま、ノードの作成・交換・縮小を任せられます。'), ('Amazon ECS on Fargate に書き換える', 'サーバーの管理は減りますが、マニフェストと Helm チャートの書き換えが必要です。'), ('EC2 に Kubernetes を自分で構築する', 'コントロールプレーンの運用まで利用者の作業になります。'), ('EKS のセルフマネージドノードを使う', 'AMI の作成と更新を利用者が行うため、作業が減りません。')]),
  ('EKS の Pod に、S3 の特定のバケットを読む権限だけを渡したい。ノードにはほかの Pod も動いている。最も適切な方法はどれか。',
  [('EKS Pod Identity で、サービスアカウントに IAM ロールを関連付ける', 'その Pod だけに、必要な権限の一時的な認証情報が渡ります。'), ('ノードの IAM ロールに S3 の権限を付ける', '同じノードのすべての Pod が、S3 を読めるようになります。'), ('アクセスキーを Kubernetes の Secret に保存する', '長期の認証情報の保管と更新が必要になります。'), ('S3 のバケットをパブリックにする', '誰でも読める状態になります。')])]),

dict(skill='1.1.7', wrong='サービスごとに内部 ALB', right='Service Connect でつなぐ',
 need='ECS のサービスどうしを名前で呼び、応答時間とエラーを見たい',
 L=[('ecs', '注文サービス', ''), ('alb', '内部 ALB', '20 台'), ('ecs', '在庫サービス', '')], Lc=['ALB の料金と設定が 20 台分', 'どの呼び出しが遅いか不明'],
 R=[('ecs', '注文サービス', 'http://stock'), ('ecs', '③ Service Connect', '名前で接続'), ('ecs', '在庫サービス', '')], Rc=['再試行と切り離しを自動で', '通信の指標を自動で収集'],
 prob='サービスどうしの通信のために内部 ALB を 20 台作り、料金と設定が増えている',
 key='「ECS どうし」「短い名前で接続」「コードの変更なしで通信を観測」→ ECS Service Connect',
 story='ECS のサービスが 20 に増え、サービスどうしの通信のために内部 ALB も 20 台になりました。注文が遅いときに、どのサービスの呼び出しが遅いのかも分かりませんでした。',
 fig=dict(title='タスクのプロキシが、|名前で接続先|を選ぶ',
  groups=[('sf', '名前空間 minato（ECS クラスター）', 0, 0, 3, 2)],
  nodes=dict(a=('ecs', '注文タスク', 'アプリ', 0, 1), pa=('ci-tool', 'プロキシ', '自動で追加', 1, 1), b1=('ecs', '在庫タスク 1', '', 2, 0), b2=('ecs', '在庫タスク 2', '', 2, 1), c=('ecs', '会員タスク', '', 2, 2), dbs=('dynamodb', '在庫テーブル', '', 3, 0), cw=('cloudwatch', 'CloudWatch', '応答時間・エラー', 4, 1)),
  edges=[('a', 'pa', 1, ''), ('pa', 'b1', 2, ''), ('pa', 'b2', None, ''), ('pa', 'c', 3, ''), ('b1', 'dbs', None, ''), ('b2', 'cw', 4, '')],
  steps=['アプリは http://stock:8080 のような短い名前を呼びます。', '同じタスクに自動で追加されたプロキシが、正常なタスクを選んで接続します。', 'ほかのサービスも、同じ名前空間の名前で呼べます。別のクラスターや、同じリージョンの別の VPC でも構いません。', '要求の数・応答時間・エラーが CloudWatch に送られ、遅い呼び出しを特定できます。']),
 code=dict(title='サービスに、|公開する名前|を付ける', sec='Amazon ECS ・ Service Connect の設定', cap='CloudFormation で、在庫サービスを stock という名前で公開するもの', lang='yaml',
  src='''StockService:
  Type: AWS::ECS::Service
  Properties:
    Cluster: !Ref Cluster
    TaskDefinition: !Ref StockTask
    DesiredCount: 2
    ServiceConnectConfiguration:
      Enabled: true
      Namespace: minato
      Services:
        - PortName: http
          ClientAliases:
            - { DnsName: stock, Port: 8080 }''', marks=[(9, 'Namespace', '名前を共有する範囲です。AWS Cloud Map の名前空間を使います。'), (11, 'PortName', 'タスク定義のポートに付けた名前です。'), (13, 'DnsName', '呼び出す側が使う短い名前です。')]),
 table=dict(title='ECS のサービス間の通信は、|4 つから|選ぶ', cols=['方法', '特徴'], rows=[('Service Connect', '短い名前、負荷分散、再試行、指標。ECS どうしの推奨'), ('サービス検出（Cloud Map）', 'DNS でタスクの IP を返す。再試行と古い DNS への対応はアプリ側'), ('内部 ALB', 'パスでの振り分けや、ECS 以外からの接続がある場合'), ('VPC Lattice', '別の VPC・アカウントや、EKS・Lambda・EC2 が混在する場合')], hi=0),
 quiz=[('同じリージョンの ECS クラスターで 20 のサービスが互いに呼び合う。内部 ALB をなくし、コードを変えずに、サービス間の応答時間とエラーを見たい。最も適切なものはどれか。',
  [('Amazon ECS Service Connect を有効にする', 'タスクに追加されるプロキシが、接続先の選択と指標の収集を行います。'), ('Route 53 のプライベートホストゾーンに、タスクの IP を手で登録する', 'タスクの入れ替えのたびに変更が要り、指標も取れません。'), ('すべてのサービスを 1 つのタスクにまとめる', '個別の更新とスケーリングができなくなります。'), ('各サービスの前に Network Load Balancer を置く', 'ロードバランサーの数と料金が減りません。')]),
  ('Cloud Map のサービス検出（DNS）で呼び出している ECS のサービスで、デプロイの直後だけ接続エラーが出る。原因として最も考えられるものはどれか。',
  [('呼び出す側が、停止したタスクの IP の DNS 応答をキャッシュしている', 'DNS の方式では、古い IP への対応と再試行をアプリ側で行う必要があります。'), ('在庫サービスのタスクロールに権限がない', '権限の問題なら、デプロイの直後に限らず失敗します。'), ('ECR のイメージのタグが上書きされた', '起動した後の接続エラーの、直接の原因にはなりません。'), ('VPC の CIDR が不足している', '不足した場合は、新しいタスクが起動できなくなります。')])]),

dict(skill='1.1.7', wrong='VPC を全部ピアリング', right='VPC Lattice で公開する',
 need='別アカウントのサービスを、VPC をつながずに認可つきで呼びたい',
 L=[('ecs', '通販の ECS', '10.0.0.0/16'), ('vpcsvc', 'VPC ピアリング', 'CIDR が重複'), ('eks', '加工会社の EKS', '10.0.0.0/16')], Lc=['重複した CIDR では接続不可', '呼び出し元の認可がない'],
 R=[('ecs', '通販の ECS', ''), ('vpcsvc', '④ VPC Lattice', '認可ポリシー'), ('eks', '加工会社の EKS', '')], Rc=['CIDR の重複を気にしない', 'IAM で呼び出し元を限定'],
 prob='加工会社の VPC と CIDR が重複していてピアリングできず、呼び出し元を限定するしくみも無い',
 key='「複数の VPC・アカウント」「CIDR の重複」「サービス単位の認可」→ VPC Lattice',
 story='自社の ECS の中の通信は Service Connect で整いました。通販サイトから加工会社の EKS の在庫 API を呼ぼうとしたところ、2 つの VPC の CIDR が重複していて、ピアリングができませんでした。',
 fig=dict(title='サービスネットワークで、|VPC をまたいで|呼ぶ',
  groups=[('acct', '通販アカウント（10.0.0.0/16）', 0, 0, 1, 2), ('sf', 'サービスネットワーク', 2, 0, 2, 2), ('acct2', '加工会社のアカウント（10.0.0.0/16）', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '注文サービス', 'SigV4 で署名', 0, 0), b=('lambda', '分析の関数', '', 1, 2), r=('role', '注文のロール', '', 1, 0), l=('vpcsvc', 'VPC Lattice', '認可ポリシー', 2, 1), ram=('ram', 'AWS RAM', 'アカウントで共有', 2, 2), v1=('eks', '在庫 API v1', '重み 90%', 3, 0), v2=('eks', '在庫 API v2', '重み 10%', 3, 1), lg=('s3', 'アクセスログ', '', 4, 2)),
  edges=[('a', 'r', 1, ''), ('r', 'l', 2, ''), ('b', 'l', 3, 'bad'), ('l', 'v1', 4, ''), ('l', 'v2', None, ''), ('v2', 'lg', 5, '')],
  steps=['注文サービスは、自分の IAM ロールで署名して、在庫サービスの名前を呼びます。', '認可ポリシーが、注文のロールからの GET だけを許可します。VPC の CIDR が重複していても構いません。', '許可されていない分析の関数の要求は拒否されます。', 'リスナーのルールが、重みに従って新旧の版に振り分けます。', '要求ごとのログを、S3・CloudWatch Logs・Firehose に出力できます。']),
 code=dict(title='認可ポリシーで、|呼び出し元と操作|を絞る', sec='Amazon VPC Lattice ・ 認可ポリシー', cap='在庫サービスの認可ポリシーで、注文のロールの GET だけを許可するもの', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "AWS": "arn:aws:iam::111122223333:role/order-task" },
    "Action": "vpc-lattice-svcs:Invoke",
    "Resource": "*",
    "Condition": {
      "StringEquals": {
        "vpc-lattice-svcs:RequestMethod": "GET" }
    }
  }]
}''', marks=[(6, 'role/order-task', '別アカウントのタスクロールを指定できます。'), (7, 'vpc-lattice-svcs:Invoke', 'サービスを呼び出す操作です。'), (11, 'RequestMethod', 'HTTP のメソッドで絞ります。パスやヘッダーの条件もあります。')]),
 table=dict(title='VPC をまたぐ接続は、|つなぐ単位|で選ぶ', cols=['方法', 'つなぐ単位', 'CIDR の重複'], rows=[('VPC Lattice', 'サービス（HTTP・TLS など）', '影響しない'), ('AWS PrivateLink', '1 つのサービスへの一方向の接続', '影響しない'), ('VPC ピアリング', 'VPC どうしの全体', '接続できない'), ('Transit Gateway', '多数の VPC と社内ネットワーク', '経路が重なり、通信できない')], hi=0),
 quiz=[('ECS・EKS・Lambda で動くサービスが、5 つのアカウントの VPC に分かれている。一部の VPC は CIDR が重複している。サービスごとに IAM で呼び出し元を制限し、通信のログも取りたい。最も適切なものはどれか。',
  [('VPC Lattice のサービスネットワークを AWS RAM で共有し、認可ポリシーを設定する', '計算基盤の種類や CIDR に関係なく、サービス単位で接続と認可ができます。'), ('すべての VPC を Transit Gateway に接続する', '重複した CIDR の間は経路を決められず、サービス単位の認可もできません。'), ('VPC ピアリングをフルメッシュで作る', '重複した CIDR の VPC とはピアリングできません。'), ('各サービスをインターネット向け ALB で公開する', '社内の通信が外部に公開され、IAM での認可も別に必要です。')]),
  ('VPC Lattice で公開した在庫サービスを呼ぶと、AccessDenied になる。認可ポリシーでは注文のタスクロールを許可している。最も考えられる原因はどれか。',
  [('呼び出し側の要求が、SigV4 で署名されていない', '署名のない要求は匿名として扱われ、ロールの許可に一致しません。'), ('在庫サービスの VPC の CIDR が重複している', 'CIDR の重複は、VPC Lattice の接続に影響しません。'), ('ターゲットグループの重みが 10% になっている', '重みは版の振り分けで、認可の結果は変わりません。'), ('アクセスログの出力先が設定されていない', 'ログの有無は、認可に影響しません。')])]),
]

CASES += [
dict(skill='1.1.8', wrong='latest タグで上書き', right='継続的にスキャンする',
 need='脆弱性を含むイメージを見つけ、同じタグの上書きを防ぎたい',
 L=[('codebuild', 'ビルド', 'latest で保存'), ('ecr', 'ECR', 'スキャンなし'), ('ecs', '本番環境', '版が不明')], Lc=['どの版が動いているか不明', '脆弱性に気付けない'],
 R=[('codebuild', 'ビルド', 'コミットのタグ'), ('ecr', '⑤ ECR', '拡張スキャン'), ('eventbridge', 'EventBridge', '検出を通知')], Rc=['タグは変更不可', '新しい CVE も自動で再評価'],
 prob='すべてのイメージを latest で上書きし、スキャンもしていないため、動いている版と脆弱性が分からない',
 key='「言語のパッケージも検査」「保存した後の新しい脆弱性」→ ECR 拡張スキャン（Amazon Inspector）',
 story='サービスは、アカウントをまたいで安全に呼び合えるようになりました。取引先の監査で、本番環境で動くイメージの脆弱性を確認するよう求められましたが、すべてのイメージが latest のタグで上書きされていました。',
 fig=dict(title='保存したときも、|その後も|スキャンする',
  groups=[('acct', '共通ツールのアカウント', 0, 0, 2, 2), ('acct2', '本番アカウント', 3, 0, 4, 2)],
  nodes=dict(b=('codebuild', 'ビルド', 'タグ＝コミット', 0, 0), r=('ecr', 'ECR', 'タグの変更不可', 1, 0), i=('inspector', 'Amazon Inspector', '継続的スキャン', 1, 1), e=('eventbridge', 'EventBridge', '重大な検出', 2, 1), n=('sns', '担当チーム', '通知', 2, 2), g=('codepipeline', 'デプロイの判定', '重大なら停止', 2, 0), s=('ecs', 'ECS サービス', 'ダイジェストを固定', 3, 0), h=('securityhub', 'Security Hub', '検出を集約', 4, 1)),
  edges=[('b', 'r', 1, ''), ('r', 'i', 2, ''), ('r', 'g', 3, ''), ('g', 's', None, ''), ('i', 'e', 4, ''), ('e', 'n', None, ''), ('e', 'h', 5, '')],
  steps=['ビルドのたびに、コミットの番号をタグに付けて保存します。タグの変更は禁止します。', 'Amazon Inspector が、OS と言語のパッケージの脆弱性を検査します。', 'パイプラインは検査の結果を確認し、重大な検出があればデプロイを停止します。', '保存した後に新しい脆弱性が公開されると、自動で再評価し、EventBridge に通知します。', '検出は Security Hub に集まり、全アカウントの状況を確認できます。']),
 code=dict(title='レジストリの単位で、|スキャンを有効|にする', sec='Amazon ECR ・ 拡張スキャンの設定', cap='AWS CLI で、本番用のリポジトリを継続的スキャンの対象にし、タグの変更を禁止するもの', lang='bash',
  src='''aws ecr put-registry-scanning-configuration \\
  --scan-type ENHANCED \\
  --rules '[{"scanFrequency": "CONTINUOUS_SCAN",
             "repositoryFilters": [
               {"filter": "prod*", "filterType": "WILDCARD"}]}]'

aws ecr put-image-tag-mutability \\
  --repository-name prod-order \\
  --image-tag-mutability IMMUTABLE''', marks=[(2, 'ENHANCED', 'Amazon Inspector を使う拡張スキャンです。'), (3, 'CONTINUOUS_SCAN', '保存したときに加え、新しい脆弱性の公開のたびに再評価します。'), (9, 'IMMUTABLE', '同じタグでの上書きを拒否します。')]),
 table=dict(title='基本スキャンと、|拡張スキャン|の違い', cols=['項目', '基本', '拡張'], rows=[('検査の対象', 'OS のパッケージ', 'OS と、言語のパッケージ'), ('頻度', '手動・プッシュ時', 'プッシュ時・継続的'), ('しくみ', 'ECR の機能', 'Amazon Inspector と連携'), ('新しい脆弱性', '再スキャンするまで分からない', '自動で再評価し、EventBridge に通知')], hi=3),
 quiz=[('ECR に保存した後のイメージで、新しく公開された脆弱性も自動で見つけたい。Python のライブラリの脆弱性も対象にする。最も運用の負荷が小さい方法はどれか。',
  [('ECR の拡張スキャンを、継続的スキャンで有効にする', 'Amazon Inspector が OS と言語のパッケージを検査し、新しい脆弱性で再評価します。'), ('ECR の基本スキャンを、プッシュ時に実行する', 'OS のパッケージだけが対象で、保存した後の新しい脆弱性には再スキャンが必要です。'), ('毎晩すべてのイメージを再ビルドする', '脆弱性の有無は分からず、ビルドの費用もかかります。'), ('AWS WAF のマネージドルールを有効にする', 'HTTP の要求を検査する機能で、イメージの中は検査しません。')]),
  ('本番環境で問題が起き、1 つ前の版に戻そうとしたが、latest のタグが上書きされていて戻せない。再発を防ぐ設定の組み合わせはどれか。',
  [('一意のタグを付け、リポジトリのタグの変更を禁止する（IMMUTABLE）', '版ごとにイメージが残り、タスク定義で特定の版に戻せます。'), ('latest のタグを、毎日バックアップする', '1 日の間の複数の版を区別できません。'), ('ECR のリポジトリを S3 のバージョニングで保護する', 'ECR のイメージは、利用者の S3 のバージョニングの対象ではありません。'), ('タスクの必要な数を増やす', '台数を増やしても、古い版のイメージは戻りません。')])]),

dict(skill='1.1.8', wrong='イメージを残し続ける', right='ライフサイクルポリシー',
 need='不要なイメージを自動で削除し、本番の直近 10 版は残したい',
 L=[('codebuild', 'ビルド', '1 日 80 回'), ('ecr', 'ECR', '4 TB'), ('users', '運用担当', '手で削除')], Lc=['保存の料金が毎月増える', '本番の版を誤って削除'],
 R=[('codebuild', 'ビルド', '1 日 80 回'), ('ecr', '⑥ ECR', 'ルールで削除'), ('ecs', '本番環境', '直近 10 版')], Rc=['タグのない版は 1 日で削除', '先にプレビューで確認'],
 prob='1 日 80 回のビルドで ECR が 4 TB になり、手作業の削除で本番の版まで消してしまった',
 key='「古いイメージを自動で削除」「直近の N 個を残す」→ ECR のライフサイクルポリシー',
 story='イメージの脆弱性を継続的に確認できるようになりました。一方、1 日 80 回のビルドでイメージは 4 TB になり、運用担当が手作業で削除したときに、本番の版まで消してしまいました。',
 fig=dict(title='優先順位の順に、|残す版と消す版|を決める',
  groups=[('acct', '共通ツールのアカウント', 0, 0, 3, 2), ('acct2', '本番アカウント', 4, 0, 4, 2)],
  nodes=dict(b=('codebuild', 'ビルド', '1 日 80 回', 0, 1), r=('ecr', 'リポジトリ', '', 1, 1), p1=('ci-check', 'ルール 1', 'prod* は 10 版', 2, 0), p2=('ci-loop', 'ルール 2', 'タグなしは 1 日', 2, 1), p3=('ci-loop', 'ルール 3', 'dev* は 14 日', 2, 2), k=('ecr', '残すイメージ', '', 3, 0), d=('ci-warn', '期限切れ', '自動で削除', 3, 2), e=('ecs', 'ECS サービス', '', 4, 0)),
  edges=[('b', 'r', 1, ''), ('r', 'p1', 2, ''), ('r', 'p2', None, ''), ('r', 'p3', None, ''), ('p1', 'k', 3, ''), ('p2', 'd', 4, ''), ('p3', 'd', None, ''), ('k', 'e', None, '')],
  steps=['ビルドのたびに、イメージがリポジトリに保存されます。', 'ルールは、優先順位の数字が小さい順に評価されます。', '本番用のタグ（prod*）は、新しい 10 版を残します。', 'タグの付いていない版と、14 日を過ぎた開発用の版は、期限切れとして自動で削除されます。']),
 code=dict(title='本番用の版は、|数で残す|', sec='Amazon ECR ・ ライフサイクルポリシー', cap='本番用は 10 版を残し、タグのないイメージは 1 日で削除するポリシー', lang='json',
  src='''{ "rules": [
  { "rulePriority": 1,
    "selection": {
      "tagStatus": "tagged",
      "tagPatternList": ["prod*"],
      "countType": "imageCountMoreThan",
      "countNumber": 10 },
    "action": { "type": "expire" } },
  { "rulePriority": 2,
    "selection": {
      "tagStatus": "untagged",
      "countType": "sinceImagePushed",
      "countUnit": "days",
      "countNumber": 1 },
    "action": { "type": "expire" } }
] }''', marks=[(2, 'rulePriority', '数字の小さいルールから評価します。上のルールで選ばれたイメージは、下のルールの対象になりません。'), (6, 'imageCountMoreThan', '10 を超えた分を、古い順に削除します。'), (12, 'sinceImagePushed', '保存からの日数で削除します。')]),
 table=dict(title='イメージの管理で、|組み合わせる機能|', cols=['機能', '役割'], rows=[('ライフサイクルポリシー', '数や日数で、古いイメージを自動で削除する'), ('ポリシーのプレビュー', '適用する前に、削除される対象を確認する'), ('レプリケーション', '別のリージョンやアカウントに複製する'), ('プルスルーキャッシュ', '外部のレジストリのイメージを ECR に保存して使う'), ('アーカイブ', '長く残すイメージを、安価に保存する')], hi=1),
 quiz=[('ECR のリポジトリで、本番用（prod で始まるタグ）の直近 10 版は残し、タグのないイメージは翌日に削除したい。最も運用の負荷が小さい方法はどれか。',
  [('2 つのルールを持つライフサイクルポリシーを設定し、プレビューで確認してから適用する', '条件に合うイメージが自動で削除されます。'), ('Lambda 関数を毎日実行し、日付を調べて削除する', '実現できますが、コードの保守と権限の管理が必要です。'), ('S3 のライフサイクルルールをリポジトリに設定する', 'ECR のイメージは、S3 のライフサイクルルールでは管理できません。'), ('リポジトリのタグの変更を禁止する', '上書きを防ぐ設定で、古いイメージは削除されません。')]),
  ('大阪リージョンの ECS は、東京の ECR からイメージを取得している。東京の障害のときに、大阪で新しいタスクを起動できるようにしたい。どうするか。',
  [('ECR のクロスリージョンレプリケーションで大阪に複製し、大阪のリポジトリを参照する', '大阪だけでイメージを取得でき、東京の障害の影響を受けません。'), ('東京のリポジトリの前に CloudFront を置く', 'ECR のレジストリの代わりになる構成ではありません。'), ('大阪のタスクの数を、普段から 2 倍にする', '既存のタスクは増えますが、新しいタスクの起動には東京のイメージが要ります。'), ('ライフサイクルポリシーの残す数を増やす', '東京に残る版が増えるだけで、大阪からの取得先は変わりません。')])]),

dict(skill='1.1.9', wrong='同時実行を全関数で奪い合う', right='同時実行を割り当てる',
 need='集計の急増で決済の関数が止まることを防ぎ、初回の遅れもなくしたい',
 L=[('lambda', '集計の関数', '急増して 950'), ('lambda', '決済の関数', 'スロットリング'), ('users', 'お客様', '決済エラー')], Lc=['アカウントの上限 1,000 を共有', '初回の起動が遅い'],
 R=[('lambda', '集計の関数', '上限 200'), ('lambda', '⑦ 決済の関数', '予約 300'), ('users', 'お客様', '待たない')], Rc=['決済の分は常に確保', '50 は起動済みで待機'],
 prob='集計の関数が急増してアカウントの同時実行 1,000 をほぼ使い切り、決済の関数がスロットリングされる',
 key='「ほかの関数の影響を受けない」→ 予約済み同時実行、「コールドスタートを避ける」→ プロビジョニングされた同時実行',
 story='コンテナの管理は自動になりました。Lambda の関数も 60 に増え、月末の集計の関数が一斉に動いたとき、同じアカウントの決済の関数がスロットリングされてお客様の決済が失敗しました。',
 fig=dict(title='アカウントの同時実行を、|関数ごとに分ける|',
  groups=[('acct', '通販アカウント（リージョンの同時実行 1,000）', 0, 0, 4, 2)],
  nodes=dict(g=('apigw', 'API Gateway', '決済の要求', 0, 0), q=('sqs', '集計のキュー', '月末に急増', 0, 1), o=('eventbridge', 'そのほか', '58 の関数', 0, 2), p=('lambda', '決済の関数', '予約 300', 2, 0), a=('lambda', '集計の関数', '予約 200', 2, 1), n=('lambda', 'ほかの関数', '残りの 500 を共有', 2, 2), pc=('ci-check', '起動済みの環境', '50', 3, 0), as_=('asg', '自動スケーリング', '使用率 70%', 4, 0), cw=('cloudwatch', 'CloudWatch', 'Throttles', 4, 1)),
  edges=[('g', 'p', 1, ''), ('p', 'pc', 2, ''), ('as_', 'pc', 3, ''), ('q', 'a', 4, ''), ('o', 'n', None, ''), ('a', 'cw', 5, '')],
  steps=['決済の関数には 300 を予約します。ほかの関数は、この分を使えません。', 'そのうち 50 は、初期化済みの環境として待機させ、コールドスタートを避けます。', 'Application Auto Scaling が、使用率や時刻に合わせて待機の数を増減します。', '集計の関数は 200 までに制限されます。超えた分はキューで待ち、データベースの負荷も抑えられます。', 'Throttles の指標で、上限に達した関数を見つけます。']),
 code=dict(title='予約と、|起動済みの数|を設定する', sec='AWS Lambda ・ 同時実行の設定', cap='AWS SAM のテンプレートで、決済の関数の同時実行を設定するもの', lang='yaml',
  src='''PayFunction:
  Type: AWS::Serverless::Function
  Properties:
    Handler: pay.handler
    Runtime: python3.13
    CodeUri: src/
    ReservedConcurrentExecutions: 300
    AutoPublishAlias: live
    ProvisionedConcurrencyConfig:
      ProvisionedConcurrentExecutions: 50''', marks=[(7, 'ReservedConcurrentExecutions', '確保する数で、同時に上限でもあります。追加の料金はかかりません。'), (8, 'AutoPublishAlias', '起動済みの環境は、バージョンかエイリアスに設定します。$LATEST には設定できません。'), (10, 'ProvisionedConcurrentExecutions', '待機している間も料金がかかります。')]),
 table=dict(title='同時実行の設定は、|目的|で選ぶ', cols=['設定', '目的', '料金'], rows=[('予約済み同時実行', 'ほかの関数の影響を防ぐ。急増の上限にもなる', '追加なし'), ('プロビジョニングされた同時実行', '初期化済みの環境で、コールドスタートを避ける', '待機中もかかる'), ('SnapStart', '初期化の状態を保存し、起動を短くする', '言語により異なる'), ('SQS の最大同時実行数', 'キューごとに、同時に動く数を制限する', '追加なし'), ('スケーリングの速さ', '関数ごとに 10 秒あたり 1,000 まで増える', '—')], hi=0),
 quiz=[('同じアカウントの集計の関数が急増すると、決済の関数がスロットリングされる。決済に必要な同時実行は最大 300 である。追加の料金をかけずに防ぐ方法はどれか。',
  [('決済の関数に、予約済み同時実行 300 を設定する', '300 が決済の専用になり、設定に追加の料金はかかりません。'), ('決済の関数に、プロビジョニングされた同時実行 300 を設定する', '確保はできますが、待機中も料金がかかります。'), ('決済の関数のメモリを 10 GB に増やす', '処理は速くなりますが、同時実行の枠は確保されません。'), ('集計の関数のタイムアウトを延ばす', '1 回の処理が長くなると、同時実行はかえって増えます。')]),
  ('平日の 9 時に加盟店が一斉に使う Java の関数で、開始直後だけ応答が遅い。時間帯は決まっている。最も適切な対応はどれか。',
  [('Application Auto Scaling のスケジュールで、9 時の前にプロビジョニングされた同時実行を増やす', '使う時間だけ初期化済みの環境を用意し、費用も抑えられます。'), ('予約済み同時実行を増やす', '枠は確保されますが、環境は初期化されず、コールドスタートは残ります。'), ('関数のタイムアウトを 15 分に延ばす', '遅い応答を待てるだけで、開始直後の遅れは変わりません。'), ('1 日中、最大数のプロビジョニングされた同時実行を維持する', '遅れは防げますが、使わない時間の料金がかかります。')])]),

dict(skill='1.1.9', wrong='CPU 使用率だけで増やす', right='1 タスクの待ち件数で増減',
 need='キューの待ち時間を 5 分以内に保ち、夜間は 0 台にしたい',
 L=[('sqs', '帳票のキュー', '12,000 件'), ('ecs', '帳票のタスク', 'CPU 25%'), ('cloudwatch', 'CPU の目標', '70%')], Lc=['CPU が低く、増えない', '待ち時間が 3 時間'],
 R=[('sqs', '帳票のキュー', '待ちの件数'), ('cloudwatch', '⑧ 1 タスクの件数', '目標 100 件'), ('ecs', '帳票のタスク', '0〜120')], Rc=['件数に比例して増える', '空になると 0 台'],
 prob='帳票の作成は外部の応答待ちが多く CPU が 25% のままで、キューに 12,000 件たまってもタスクが増えない',
 key='「キューの処理」「CPU は低いのに遅れる」→ 1 タスクあたりのバックログでターゲット追跡',
 story='関数の同時実行は用途ごとに分かれました。月初に加盟店の帳票を作る ECS のサービスは、CPU 使用率 70% を目標に増減する設定でした。外部のサービスの応答を待つ時間が長く、CPU は 25% のままで、キューの待ちは 3 時間になりました。',
 fig=dict(title='待ち件数を、|タスクの数で割った値|で増減する',
  groups=[('acct', '受発注アカウント', 0, 0, 4, 2)],
  nodes=dict(p=('lambda', '帳票の依頼', '', 0, 1), q=('sqs', '帳票のキュー', '待ち 12,000 件', 1, 1), m=('cloudwatch', 'メトリクスの計算', '件数 ÷ タスク数', 2, 0), t=('asg', '自動スケーリング', 'ターゲット追跡', 3, 0), s=('ecs', 'ECS サービス', '0〜120 タスク', 3, 1), f=('fargate', 'Fargate', '基本の 10', 4, 1), fs=('spot', 'Fargate Spot', '残りの 110', 4, 2)),
  edges=[('p', 'q', 1, ''), ('q', 'm', 2, ''), ('m', 't', 3, ''), ('t', 's', 4, ''), ('q', 's', None, ''), ('s', 'f', None, ''), ('s', 'fs', 5, '')],
  steps=['帳票の依頼がキューに入ります。', 'メトリクスの計算で、待ちの件数をタスクの数で割ります。', '1 件 3 秒・許容する待ちが 5 分なら、目標は 300 ÷ 3 ＝ 100 件です。', '12,000 件なら 120 タスクまで増え、空になれば最小の数まで減ります。', '中断してもキューに戻る処理なので、大半を Fargate Spot で実行します。']),
 code=dict(title='メトリクスの計算を、|目標の値|にする', sec='AWS Application Auto Scaling ・ ターゲット追跡', cap='ECS サービスのターゲット追跡ポリシーで、1 タスクあたりの待ち件数を 100 に保つもの', lang='json',
  src='''{
  "TargetValue": 100,
  "CustomizedMetricSpecification": { "Metrics": [
    { "Id": "m1", "ReturnData": false, "MetricStat": {
        "Metric": { "Namespace": "AWS/SQS",
          "MetricName": "ApproximateNumberOfMessagesVisible",
          "Dimensions": [ ... ] },
        "Stat": "Sum" } },
    { "Id": "m2", "ReturnData": false, "MetricStat": {
        "Metric": { "Namespace": "ECS/ContainerInsights",
          "MetricName": "RunningTaskCount",
          "Dimensions": [ ... ] },
        "Stat": "Average" } },
    { "Id": "e1", "Expression": "m1 / m2" }
  ] }
}''', marks=[(2, 'TargetValue', '許容する待ち時間を、1 件の処理時間で割った値です。'), (6, 'ApproximateNumberOfMessagesVisible', 'キューで待っているメッセージの数です。'), (14, 'm1 / m2', '1 タスクあたりの待ち件数です。0 タスクからの起動には、別にステップスケーリングを用意します。')]),
 table=dict(title='増減の指標は、|負荷の種類|で選ぶ', cols=['負荷', '指標', '方法'], rows=[('Web の要求', 'ALB の 1 ターゲットあたりの要求数', 'ターゲット追跡'), ('計算が中心', 'CPU・メモリの使用率', 'ターゲット追跡'), ('キューの処理', '1 タスクあたりの待ち件数', 'ターゲット追跡＋メトリクスの計算'), ('時間が決まっている', '時刻', 'スケジュールに基づくスケーリング'), ('複数のポリシー', 'どれかが増やす条件なら増やす', '減らすのは、全部が条件を満たすとき')], hi=2),
 quiz=[('SQS から処理する ECS サービスで、CPU 使用率は 25% だが待ちの件数が増え続けている。1 件の処理は 3 秒、待ち時間は 5 分以内にしたい。最も適切なスケーリングはどれか。',
  [('1 タスクあたりの待ち件数を計算し、目標 100 のターゲット追跡にする', '300 秒 ÷ 3 秒 ＝ 100 件を超えると、件数に比例してタスクが増えます。'), ('CPU 使用率の目標を 70% から 50% に下げる', '使用率は 25% なので、50% にしても増えません。'), ('待ちの件数そのものを、目標 100 のターゲット追跡にする', 'タスクが増えても件数の目標が変わらないため、必要な数に比例しません。'), ('毎日決まった時刻に、タスクを最大にする', '待ちの件数と関係なく動き、費用と遅れの両方が残ります。')]),
  ('ECS サービスの帳票の処理は、中断されてもキューに戻る。月初だけ 120 タスクが要る。最小 10 タスクは必ず維持し、費用を抑えたい。どうするか。',
  [('キャパシティプロバイダー戦略で、Fargate を base 10 にし、残りを Fargate Spot に割り当てる', '基本の 10 は中断されず、増えた分を安い Spot で実行できます。'), ('すべてを Fargate Spot で実行する', '費用は最も低くなりますが、最小の 10 も中断される可能性があります。'), ('すべてを Fargate で実行し、常に 120 タスクを維持する', '月初以外も最大の費用がかかります。'), ('120 タスク分の EC2 リザーブドインスタンスを購入する', '月初だけの負荷のために、1 年分の契約が必要になります。')])]),

dict(skill='1.1.9', wrong='Pod だけを増やす', right='ノードも一緒に増やす',
 need='Pod の増加に合わせてノードも数十秒で増やし、余ったら減らしたい',
 L=[('eks', 'EKS', 'HPA で増加'), ('ci-cube', '受注の Pod', 'Pending'), ('ec2', 'ノード', '空きなし')], Lc=['Pod が配置されない', '手でノードを追加'],
 R=[('ci-cube', 'HPA', 'Pod の数'), ('eks', '⑨ Karpenter', 'ノードを作成'), ('ec2', 'ノード', '必要な大きさ')], Rc=['1 分以内に起動', '空いたノードを統合'],
 prob='HPA が Pod を 60 に増やしたが、ノードに空きが無く、40 の Pod が Pending のまま残る',
 key='「Pod が Pending」「ノードの種類を自動で選ぶ」→ Karpenter（または Cluster Autoscaler・Auto Mode）',
 story='ECS の帳票は待ち件数で増減するようになりました。加工会社の EKS のうち、独自の AMI が必要な 1 クラスターは、ノードを自分で管理しています。年末の受注で Pod は増えましたが、ノードに空きがなく、40 の Pod が Pending のままでした。',
 fig=dict(title='HPA と Karpenter が、|2 段階|で増やす',
  groups=[('vpc', '加工会社の VPC（EKS クラスター）', 0, 0, 4, 2)],
  nodes=dict(m=('cloudwatch', 'Metrics Server', 'CPU の使用率', 0, 0), h=('ci-tool', 'HPA', '20 → 60 Pod', 1, 0), p=('ci-cube', '受注の Pod', '40 が Pending', 2, 0), k=('eks', 'Karpenter', '条件を確認', 3, 0), n1=('ec2', '既存のノード', '20 Pod', 2, 2), n2=('ec2', '新しいノード', 'オンデマンド', 3, 2), n3=('ec2', '新しいノード', 'スポット', 4, 2)),
  edges=[('m', 'h', 1, ''), ('h', 'p', 2, ''), ('p', 'k', 3, ''), ('k', 'n2', 4, ''), ('k', 'n3', None, ''), ('p', 'n1', None, '')],
  steps=['Metrics Server が、Pod の CPU 使用率を集めます。', 'Horizontal Pod Autoscaler（HPA）が、目標の使用率になるよう Pod の数を増やします。', '空きが無く Pending になった Pod を、Karpenter が見つけます。', 'Pod の要求量と条件に合うインスタンスタイプを選び、ノードを直接起動します。負荷が下がると、Pod をまとめて余ったノードを削除します。']),
 code=dict(title='NodePool に、|選んでよい種類|を書く', sec='Karpenter ・ NodePool', cap='Karpenter の NodePool で、購入オプション・CPU の種類・上限を決めるもの', lang='yaml',
  src='''apiVersion: karpenter.sh/v1
kind: NodePool
metadata: { name: general }
spec:
  template:
    spec:
      nodeClassRef: { group: karpenter.k8s.aws, kind: EC2NodeClass,
                      name: minato-ami }
      requirements:
        - { key: karpenter.sh/capacity-type, operator: In,
            values: [spot, on-demand] }
        - { key: kubernetes.io/arch, operator: In,
            values: [arm64, amd64] }
  limits: { cpu: 400 }
  disruption: { consolidationPolicy: WhenEmptyOrUnderutilized,
                consolidateAfter: 1m }''', marks=[(10, 'capacity-type', 'スポットを優先し、確保できないときはオンデマンドを使います。'), (14, 'limits', '増えすぎを防ぐ、CPU の合計の上限です。'), (15, 'consolidationPolicy', '使用率の低いノードの Pod をまとめ、余ったノードを削除します。')]),
 table=dict(title='EKS のスケーリングは、|Pod とノード|に分かれる', cols=['しくみ', '増減するもの', '特徴'], rows=[('HPA', 'Pod の数', 'CPU やカスタムメトリクスの目標値'), ('VPA', 'Pod の CPU・メモリの要求量', '大きさを使用量に合わせる'), ('Cluster Autoscaler', 'ノードの数', 'Auto Scaling グループの台数を変える'), ('Karpenter', 'ノード', '条件に合うインスタンスを直接起動する'), ('EKS Auto Mode', 'ノード', 'Karpenter のしくみを AWS が管理する')], hi=3),
 quiz=[('EKS で HPA が Pod を増やしたが、多くが Pending のままである。イベントには「Insufficient cpu」と出ている。Pod の大きさはさまざまで、適切なインスタンスタイプを自動で選びたい。最も適切なものはどれか。',
  [('Karpenter を導入し、NodePool で条件と上限を設定する', '配置できない Pod に合うノードを、直接起動します。'), ('HPA の最大の Pod 数を増やす', '配置できない Pod がさらに増えます。'), ('VPA で Pod の CPU の要求量を 2 倍にする', '必要な空きが大きくなり、配置がさらに難しくなります。'), ('Pod の前に ALB を追加する', 'ノードの空きが足りない問題は解決しません。')]),
  ('Karpenter を使うクラスターで、負荷が下がった後もノードが減らない。NodePool には consolidationPolicy が設定されている。確認する点として最も適切なものはどれか。',
  [('Pod Disruption Budget などの設定で、Pod の移動が妨げられていないか', '移動できない Pod があるノードは、統合の対象になりません。'), ('HPA の目標の使用率が高すぎないか', '目標が高いほど Pod は減りやすく、ノードが残る原因になりにくいです。'), ('ALB のアイドルタイムアウトが長くないか', '接続の維持時間で、ノードの統合とは直接関係しません。'), ('ECR のイメージが継続的スキャンの対象か', 'スキャンの設定は、ノードの数に影響しません。')])]),

dict(skill='1.1.10', wrong='サービスごとに ALB を作る', right='1 つの ALB に集約する',
 need='EKS の 12 サービスを HTTPS で公開し、入口の料金と証明書の管理を減らしたい',
 L=[('eks', '12 の Ingress', 'それぞれ作成'), ('alb', 'ALB 12 台', '証明書も 12'), ('ci-cube', '各サービス', '')], Lc=['使わない時間も 12 台分の料金', '証明書の更新が 12 回'],
 R=[('ci-tool', 'Controller', 'Ingress を監視'), ('alb', '⑩ 共有の ALB', 'group.name'), ('ci-cube', '各サービス', 'パスで分ける')], Rc=['ALB は 1 台', 'Pod の IP に直接転送'],
 prob='Ingress を作るたびに ALB が増え、12 台分の料金と証明書の管理が発生している',
 key='「EKS の入口」「ALB を共有」「パスで振り分け」→ Load Balancer Controller ＋ IngressGroup',
 story='加工会社の EKS では、受注や帳票などの 12 のサービスが、それぞれ Ingress を作っていました。AWS Load Balancer Controller は Ingress ごとに ALB を作るため、ALB が 12 台に増えていました。',
 fig=dict(title='複数の Ingress を、|1 つの ALB のルール|にまとめる',
  groups=[('vpc', '加工会社の VPC（EKS クラスター）', 1, 0, 4, 2)],
  nodes=dict(u=('users', '加盟店', 'HTTPS', 0, 1), alb=('alb', '共有の ALB', '証明書は 1 か所', 1, 1), lbc=('ci-tool', 'Controller', 'Ingress を監視', 1, 0), i=('ci-doc', 'Ingress 12 件', '同じ group.name', 2, 0), p1=('ci-cube', '受注の Pod', '/orders', 3, 0), p2=('ci-cube', '帳票の Pod', '/reports', 3, 1), p3=('ci-cube', '会員の Pod', '/members', 3, 2)),
  edges=[('i', 'lbc', 1, ''), ('lbc', 'alb', 2, ''), ('u', 'alb', 3, ''), ('alb', 'p1', None, ''), ('alb', 'p2', 4, ''), ('alb', 'p3', None, '')],
  steps=['12 の Ingress に、同じ group.name の注釈を付けます。', 'AWS Load Balancer Controller が、同じ組の Ingress を 1 つの ALB のリスナールールにまとめます。', '加盟店の要求は、共有の ALB で TLS を終端します。', 'target-type: ip の設定で、ノードを経由せずに Pod の IP へ直接転送します。Fargate の Pod でも使えます。']),
 code=dict(title='注釈の |group.name| で、ALB を共有する', sec='Kubernetes ・ Ingress の注釈', cap='受注サービスの Ingress で、共有の ALB に /orders のルールを足すもの', lang='yaml',
  src='''metadata:
  name: orders
  annotations:
    alb.ingress.kubernetes.io/group.name: minato
    alb.ingress.kubernetes.io/scheme: internet-facing
    alb.ingress.kubernetes.io/target-type: ip
spec:
  ingressClassName: alb
  rules:
    - http:
        paths:
          - path: /orders
            pathType: Prefix
            backend:
              service: { name: orders, port: { number: 80 } }''', marks=[(4, 'group.name', '同じ名前の Ingress が、1 つの ALB を共有します。'), (6, 'target-type: ip', 'Pod の IP をターゲットに登録します。instance にすると、ノードのポートを経由します。'), (8, 'ingressClassName', 'この Ingress を AWS Load Balancer Controller が処理します。')]),
 table=dict(title='Controller が作るのは、|リソースの種類|で決まる', cols=['Kubernetes のリソース', '作られるもの', '使う場面'], rows=[('Ingress', 'ALB', 'HTTP・HTTPS をパスやホスト名で分ける'), ('Service（type: LoadBalancer）', 'NLB', 'TCP・UDP、固定 IP'), ('Gateway API', 'ALB・NLB', '入口の管理とルートの管理を、別のチームに分ける')], hi=0),
 quiz=[('EKS で 12 のサービスがそれぞれ Ingress を持ち、AWS Load Balancer Controller が ALB を 12 台作っている。サービスのチームが自分の Ingress を管理する体制は変えずに、費用を下げたい。最も適切なものはどれか。',
  [('すべての Ingress に、同じ group.name の注釈を付ける', 'Ingress は分けたまま、1 つの ALB のルールにまとまります。'), ('12 のサービスを、type: LoadBalancer の Service に変える', 'サービスごとに NLB が作られ、台数は減りません。'), ('ALB のアイドルタイムアウトを短くする', '接続の維持時間が変わるだけで、台数分の料金は続きます。'), ('Ingress を 1 つに統合し、基盤チームだけが変更する', 'ALB は 1 台になりますが、チームごとに管理する体制が変わります。')]),
  ('EKS on Fargate の Pod を ALB で公開したが、ターゲットが 1 つも登録されない。Ingress の target-type は instance になっている。どうするか。',
  [('target-type を ip に変更する', 'Fargate の Pod には登録できる EC2 のノードがないため、Pod の IP を登録します。'), ('ALB を internal に変更する', '公開の範囲が変わるだけで、ターゲットの登録は変わりません。'), ('Pod の数を 2 倍に増やす', '登録の方法が合っていないので、数を増やしても登録されません。'), ('ALB のヘルスチェックのパスを変更する', '登録されたターゲットの判定に使う設定で、登録そのものには影響しません。')])]),

dict(skill='1.1.10', wrong='すべて ALB で受ける', right='通信の種類で入口を選ぶ',
 need='固定 IP の TCP 接続と、利用量を制限する API を、それぞれ合う入口で受けたい',
 L=[('onprem', '倉庫の端末', 'TCP 9100'), ('alb', 'ALB', 'HTTP のみ'), ('ecs', '倉庫サービス', '')], Lc=['TCP の独自の通信を受けられない', 'IP が変わり、許可リストに書けない'],
 R=[('onprem', '倉庫の端末', '固定 IP へ'), ('nlb', '⑪ NLB', 'Elastic IP'), ('ecs', '倉庫サービス', '')], Rc=['AZ ごとに固定の IP', 'API は API Gateway で制限'],
 prob='倉庫の端末は TCP の独自の通信で、接続先を IP で許可する。ALB では受けられない',
 key='「固定 IP」「TCP・UDP」→ NLB。「利用量プラン」「API キー」→ API Gateway',
 story='物流会社の倉庫では、ファイアウォールに登録した IP アドレスだけに接続できます。同じころ、外部の開発者に受発注の API を公開し、会社ごとに 1 日の回数を制限する計画も始まりました。どちらも ALB だけでは要件を満たせませんでした。',
 fig=dict(title='入口は、|通信の種類と管理の要件|で分ける',
  groups=[('vpc', '受発注の VPC', 2, 0, 4, 2)],
  nodes=dict(w=('onprem', '倉庫の端末', 'TCP 9100', 0, 0), s=('users', '加盟店の画面', 'HTTPS', 0, 1), d=('ci-code', '外部の開発者', 'API キー', 0, 2), n=('nlb', 'NLB', '固定 IP', 2, 0), a=('alb', 'ALB', 'パスで振り分け', 2, 1), g=('apigw', 'API Gateway', '利用量プラン', 1, 2), v=('alb', '内部 ALB', 'VPC リンク', 2, 2), t1=('ecs', '倉庫サービス', '', 4, 0), t2=('ecs', '受発注サービス', '', 4, 1), t3=('ecs', '公開 API', '', 4, 2)),
  edges=[('w', 'n', 1, ''), ('n', 't1', None, ''), ('s', 'a', 2, ''), ('a', 't2', None, ''), ('d', 'g', 3, ''), ('g', 'v', 4, ''), ('v', 't3', None, '')],
  steps=['倉庫の端末は、NLB に割り当てた Elastic IP に TCP で接続します。', '加盟店の画面の HTTPS は、ALB がパスとホスト名で振り分けます。', '外部の開発者の要求は、API Gateway が API キーで識別し、会社ごとの回数と速さを制限します。', 'API Gateway（REST API）は、VPC リンクで内部の ALB か NLB に接続し、VPC の中の API を公開します。']),
 code=dict(title='会社ごとの上限を、|利用量プラン|で決める', sec='Amazon API Gateway ・ 利用量プラン', cap='AWS CLI で、1 日 1 万回・毎秒 20 回までの利用量プランを作るもの', lang='bash',
  src='''aws apigateway create-usage-plan \\
  --name partner-basic \\
  --throttle rateLimit=20,burstLimit=40 \\
  --quota limit=10000,period=DAY \\
  --api-stages apiId=a1b2c3,stage=prod

aws apigateway create-usage-plan-key \\
  --usage-plan-id "$PLAN_ID" \\
  --key-id "$PARTNER_KEY_ID" --key-type API_KEY''', marks=[(3, '--throttle', '定常の速さ（毎秒）と、短い時間に許す集中です。'), (4, '--quota', '1 日・1 週・1 か月の、合計の回数の上限です。'), (7, 'usage-plan-key', '会社ごとの API キーを、プランに結び付けます。API キーは識別に使い、認可には IAM や Cognito を使います。')]),
 table=dict(title='3 つの入口を、|要件の言葉|で見分ける', cols=['入口', '扱う通信', '選ぶ理由'], rows=[('ALB', 'HTTP・HTTPS・gRPC', 'パス・ホスト名での振り分け、認証、WAF'), ('NLB', 'TCP・UDP・TLS', '固定 IP、低い遅延、PrivateLink の公開元'), ('API Gateway', 'REST・HTTP・WebSocket', '利用量プラン、要求の検証、キャッシュ、Lambda との統合'), ('NLB → ALB', 'HTTP・HTTPS', '固定 IP と、パスでの振り分けの両方が必要')], hi=1),
 quiz=[('取引先のファイアウォールは、IP アドレスでしか許可できない。公開するアプリは HTTPS で、パスごとに別のサービスへ振り分ける必要がある。運用の手間が最も少ない構成はどれか。',
  [('Elastic IP を付けた NLB のターゲットに、ALB を登録する', 'NLB の固定 IP と、ALB のパスでの振り分けを両立できます。'), ('ALB に Elastic IP を割り当てる', 'ALB には Elastic IP を割り当てられません。'), ('ALB の IP の変化を Lambda で監視し、取引先に毎回連絡する', '変化のたびに取引先の作業が必要になります。'), ('EC2 に Elastic IP を付け、リバースプロキシを自分で運用する', '要件は満たせますが、サーバーの管理と冗長化が必要です。')]),
  ('外部の開発者に API を公開する。会社ごとに 1 日の回数を制限し、要求の形式も入口で検証したい。バックエンドは VPC の中の ECS である。最も適切なものはどれか。',
  [('API Gateway の REST API に利用量プランを設定し、VPC リンクで接続する', '回数の制限と要求の検証を入口で行い、ECS を公開せずに済みます。'), ('NLB で公開し、セキュリティグループで回数を制限する', 'セキュリティグループは送信元とポートの許可で、回数は数えられません。'), ('ALB で公開し、リスナールールで回数を制限する', 'リスナールールは振り分けの条件で、会社ごとの 1 日の回数は管理できません。'), ('CloudFront で公開し、キャッシュの有効期間を 1 日にする', 'キャッシュの設定で、会社ごとの回数の制限にはなりません。')])]),

dict(skill='1.1.11', wrong='URL の変更をオリジンで行う', right='エッジの軽い関数で行う',
 need='URL の書き換えと転送を、1 ミリ秒未満で、全世界の要求に適用したい',
 L=[('cloudfront', 'CloudFront', 'そのまま転送'), ('alb', 'ALB', '東京'), ('ecs', '転送の処理', '301 を返す')], Lc=['海外から往復 200 ミリ秒', 'オリジンの負荷が増える'],
 R=[('users', 'お客様', ''), ('cloudfront', '⑫ Functions', 'エッジで実行'), ('alb', 'ALB', '必要な要求だけ')], Rc=['オリジンに届く前に応答', '毎秒数百万の要求に対応'],
 prob='古い URL の転送のためだけに、海外の要求が東京のオリジンまで往復している',
 key='「URL・ヘッダーの変更」「1 ミリ秒未満」「毎秒数百万」→ CloudFront Functions',
 story='通販サイトの海外からの注文が増えました。商品ページの URL を国ごとに変えたため、古い URL からの転送が毎秒 5 万件になり、転送の応答だけのために、要求が東京の ECS まで往復していました。',
 fig=dict(title='ビューワーリクエストで、|オリジンの手前|に応答する',
  groups=[('region2', 'エッジロケーション', 1, 0, 2, 2), ('region', '東京リージョン', 3, 0, 4, 2)],
  nodes=dict(u=('users', '海外のお客様', '/item/123', 0, 1), f=('cloudfront', 'Functions', 'ビューワーリクエスト', 1, 1), kv=('dynamodb', 'KeyValueStore', '新旧の URL の対応', 1, 2), c=('cloudfront', 'キャッシュ', '', 2, 1), a=('alb', 'ALB', '', 3, 1), e=('ecs', '商品サービス', '', 4, 1)),
  edges=[('u', 'f', 1, ''), ('f', 'kv', 2, ''), ('f', 'c', 3, ''), ('c', 'a', 4, ''), ('a', 'e', None, '')],
  steps=['お客様の要求が、最寄りのエッジロケーションに届きます。', '関数が、KeyValueStore から新しい URL を調べます。関数を再デプロイせずに対応表を更新できます。', '古い URL なら 301 を返し、それ以外は URL を整えてキャッシュを確認します。', 'キャッシュに無い要求だけが、東京のオリジンに届きます。']),
 code=dict(title='関数は、|要求を返すか、応答を返す|', sec='CloudFront Functions ・ JavaScript', cap='古い商品 URL を KeyValueStore で調べ、301 で転送する関数', lang='js',
  src='''import cf from "cloudfront";
const kvs = cf.kvs();

async function handler(event) {
  const req = event.request;
  try {
    const to = await kvs.get(req.uri);
    return { statusCode: 301,
             headers: { location: { value: to } } };
  } catch (e) {
    return req;   // 対応表に無い URL はそのまま続ける
  }
}''', marks=[(7, 'kvs.get', 'エッジにある対応表を読みます。無いキーは例外になります。'), (8, 'statusCode: 301', '応答を返すと、キャッシュにもオリジンにも進みません。'), (11, 'return req', '要求を返すと、次の処理に進みます。')]),
 table=dict(title='2 つのエッジ関数を、|できること|で選ぶ', cols=['比べる点', 'CloudFront Functions', 'Lambda@Edge'], rows=[('言語', 'JavaScript', 'Node.js・Python'), ('実行できる所', 'ビューワーの要求と応答', 'ビューワーとオリジンの、要求と応答'), ('速さと規模', '1 ミリ秒未満・毎秒数百万', '最大 30 秒・リージョンごと毎秒 1 万'), ('本文の読み取り', 'できない', 'できる'), ('外部への通信', '自由にはできない', 'できる')], hi=2),
 quiz=[('CloudFront で配信するサイトで、国を示すヘッダーに応じて URL の先頭に言語コードを付けたい。要求はピークで毎秒 80 万、処理は文字列の変更だけである。費用と遅延が最も小さい方法はどれか。',
  [('CloudFront Functions を、ビューワーリクエストに関連付ける', '軽い変更を、エッジで 1 ミリ秒未満で実行できます。'), ('Lambda@Edge を、ビューワーリクエストに関連付ける', '実現できますが、費用が高く、リージョンごとの要求数の上限も問題になります。'), ('ALB のリスナールールで転送する', '要求がオリジンのリージョンまで届き、海外の遅延が残ります。'), ('各国のリージョンに ECS を配置する', '文字列の変更のためだけに、多くの基盤を運用することになります。')]),
  ('CloudFront Functions で、要求の本文にある注文番号を読んで振り分けようとしたが、本文を取得できない。どうするか。',
  [('Lambda@Edge に移し、本文を含める設定を有効にする', 'CloudFront Functions は本文を読めません。Lambda@Edge は設定で本文を受け取れます。'), ('関数のメモリを増やす', 'CloudFront Functions のメモリは固定で、本文も扱えません。'), ('KeyValueStore に本文を保存する', 'KeyValueStore は関数から読む対応表で、要求の本文は入りません。'), ('キャッシュポリシーに本文を追加する', 'キャッシュキーに使えるのは、ヘッダー・Cookie・クエリ文字列です。')])]),

dict(skill='1.1.11', wrong='軽い関数で外部に問い合わせ', right='Lambda@Edge で処理する',
 need='オリジンへ送る直前に外部の在庫 API を確認し、オリジンを切り替えたい',
 L=[('users', 'お客様', ''), ('cloudfront', 'Functions', '外部 API を呼ぶ'), ('alb', 'オリジン', '')], Lc=['任意の通信ができない', '長い処理は中断される'],
 R=[('cloudfront', 'キャッシュに無い要求', ''), ('lambda', '⑬ Lambda@Edge', 'オリジンリクエスト'), ('alb', '近いオリジン', '')], Rc=['外部の API を呼べる', 'キャッシュに無いときだけ実行'],
 prob='CloudFront Functions から外部の API を呼ぼうとして、関数を実行できない',
 key='「エッジで外部に通信」「本文を使う」「オリジンを選ぶ」→ Lambda@Edge（オリジンリクエスト）',
 story='URL の変更は、CloudFront Functions で済むようになりました。次に、在庫のある倉庫に近いオリジンへ要求を送るため、同じ関数から外部の在庫 API を呼ぼうとしましたが、CloudFront Functions では任意の宛先に通信できませんでした。',
 fig=dict(title='|キャッシュに無い要求だけ|を、関数で処理する',
  groups=[('region2', 'CloudFront', 1, 0, 2, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), c=('cloudfront', 'キャッシュ', 'ヒットなら応答', 1, 1), l=('lambda', 'Lambda@Edge', 'オリジンリクエスト', 2, 1), api=('ci-tool', '在庫 API', '外部', 3, 0), o1=('alb', '東京のオリジン', '', 4, 1), o2=('alb', 'シンガポール', '', 3, 2)),
  edges=[('u', 'c', 1, ''), ('c', 'l', 2, ''), ('l', 'api', 3, ''), ('l', 'o1', 4, ''), ('l', 'o2', None, '')],
  steps=['お客様の要求は、先にキャッシュを確認します。ヒットすれば、関数は実行されません。', 'キャッシュに無い要求だけが、オリジンリクエストの関数に届きます。', '関数が、外部の在庫 API に問い合わせます。', '在庫のある地域のオリジンに、宛先のドメイン名を書き換えて転送します。']),
 code=dict(title='オリジンの|ドメイン名|を書き換える', sec='Lambda@Edge ・ オリジンリクエスト', cap='在庫 API の結果で、オリジンのドメイン名を選ぶ Python の関数', lang='python',
  src='''def handler(event, context):
    req = event["Records"][0]["cf"]["request"]
    sku = req["uri"].rsplit("/", 1)[-1]
    region = stock_region(sku)      # 外部の在庫 API
    host = ORIGINS.get(region, ORIGINS["tokyo"])

    req["origin"]["custom"]["domainName"] = host
    req["headers"]["host"] = [{"key": "Host", "value": host}]
    return req''', marks=[(4, '外部の在庫 API', 'Lambda@Edge は、任意の宛先に通信できます。応答が遅いときに備えて、短いタイムアウトを付けます。'), (7, 'domainName', 'オリジンリクエストでは、送り先のオリジンを変更できます。'), (8, 'host', '新しい宛先に合わせて、Host ヘッダーも変更します。')]),
 table=dict(title='関数を置く場所は、|実行の回数|で決める', cols=['イベント', '実行されるとき', '向く処理'], rows=[('ビューワーリクエスト', 'すべての要求', '認証、URL の変更、転送'), ('オリジンリクエスト', 'キャッシュに無い要求だけ', 'オリジンの選択、外部の確認'), ('オリジンレスポンス', 'オリジンが応答したとき', 'キャッシュする前のヘッダーの追加、画像の変換'), ('ビューワーレスポンス', 'すべての応答', 'セキュリティヘッダーの追加')], hi=1),
 quiz=[('CloudFront で、オリジンの応答の画像を WebP に変換し、変換後の画像をキャッシュしたい。関数の実行回数は最小にしたい。どのイベントに Lambda@Edge を関連付けるか。',
  [('オリジンレスポンス', 'キャッシュに保存する前に 1 回だけ実行され、結果がキャッシュされます。'), ('ビューワーレスポンス', 'お客様への応答のたびに実行され、変換の結果はキャッシュされません。'), ('ビューワーリクエスト', 'すべての要求で実行され、この時点では画像がまだありません。'), ('CloudFront Functions のビューワーレスポンス', '本文を扱えないため、画像を変換できません。')]),
  ('Lambda@Edge の関数を us-east-1 に作り、$LATEST のまま CloudFront に関連付けようとしたが失敗した。どうするか。',
  [('関数のバージョンを発行し、そのバージョンの ARN を関連付ける', 'CloudFront には、番号の付いたバージョンを指定します。$LATEST とエイリアスは使えません。'), ('関数を東京リージョンに作り直す', 'Lambda@Edge の関数は、us-east-1 に作る必要があります。'), ('関数を VPC に接続する', 'Lambda@Edge は VPC への接続に対応していません。'), ('エイリアスを作り、その ARN を関連付ける', 'エイリアスは指定できません。番号の付いたバージョンが必要です。')])]),
]

KEYWORDS = [('Kubernetes は不要・サーバーを管理しない', 'ECS on Fargate', 1, '要件が単純なら ECS'), ('Kubernetes の API のまま運用を減らす', 'EKS Auto Mode', 2, 'ノードも AWS が管理'), ('ECS どうしを短い名前で接続・観測', 'ECS Service Connect', 3, 'プロキシが自動で付く'), ('CIDR が重複・アカウントをまたぐ通信', 'VPC Lattice', 4, 'IAM で認可する'), ('新しい脆弱性を毎日検出', 'ECR の拡張スキャン（継続的）', 5, 'Amazon Inspector が検査'), ('古いイメージを自動で削除', 'ライフサイクルポリシー', 6, '件数か日数で決める'), ('ほかの関数に同時実行を奪われる', '予約済み同時実行', 7, '上限と確保の両方'), ('キューの待ち時間を一定にする', '1 タスクあたりの待ち件数で増減', 8, '件数 ÷ タスク数'), ('Pod が Pending のまま', 'Karpenter・Auto Mode', 9, 'Pod とノードは別に増える'), ('EKS の ALB を減らす', 'IngressGroup（group.name）', 10, 'ルールを 1 台にまとめる'), ('固定 IP・TCP で受ける', 'NLB（Elastic IP）', 11, 'ALB の前にも置ける'), ('エッジで URL・ヘッダーを軽く変更', 'CloudFront Functions', 12, '本文と任意の通信は不可'), ('エッジで本文・外部の API を使う', 'Lambda@Edge', 13, 'us-east-1 に版を発行')]

SERVICES = [('ecs', 'Amazon ECS', 'コンテナの配置と数の維持を行う'), ('eks', 'Amazon EKS', 'Kubernetes の管理を AWS が受け持つ。Auto Mode はノードも管理する'), ('fargate', 'AWS Fargate', 'サーバーを管理せずに、タスクと Pod を実行する'), ('vpcsvc', 'Amazon VPC Lattice', 'VPC とアカウントをまたぐサービスを公開し、IAM で認可する'), ('ecr', 'Amazon ECR', 'イメージを保存し、スキャンと古いイメージの削除を行う'), ('asg', 'Application Auto Scaling', 'ECS のタスクや Lambda の同時実行数を、指標に合わせて増減する'), ('alb', 'Application Load Balancer', 'HTTP の要求を、パスやホスト名で振り分ける'), ('nlb', 'Network Load Balancer', 'TCP・UDP を、固定 IP と低い遅延で受ける'), ('apigw', 'Amazon API Gateway', 'API の利用量の制限と、要求の検証を行う'), ('cloudfront', 'CloudFront Functions', 'エッジで、URL とヘッダーを 1 ミリ秒未満で変更する'), ('lambda', 'Lambda@Edge', 'エッジで、外部への通信や本文を使う処理を実行する')]

SOURCES = ['https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html|ECS：Service Connect', 'https://docs.aws.amazon.com/eks/latest/userguide/automode.html|EKS：Auto Mode', 'https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.html|VPC Lattice：認可ポリシー', 'https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html|ECR：拡張スキャン', 'https://docs.aws.amazon.com/AmazonECR/latest/userguide/LifecyclePolicies.html|ECR：ライフサイクルポリシー', 'https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html|Lambda：同時実行', 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html|Auto Scaling：SQS に基づくスケーリング', 'https://docs.aws.amazon.com/eks/latest/userguide/aws-load-balancer-controller.html|EKS：AWS Load Balancer Controller', 'https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html|NLB：概要', 'https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html|API Gateway：利用量プラン', 'https://docs.aws.amazon.com/apigateway/latest/developerguide/private-integration.html|API Gateway：プライベート統合', 'https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html|CloudFront：エッジ関数の選び方', 'https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-at-edge-function-restrictions.html|Lambda@Edge：制限']
