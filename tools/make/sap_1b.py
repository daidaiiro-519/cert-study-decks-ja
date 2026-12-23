# -*- coding: utf-8 -*-
"""SAP-C03 分野1 その2（タスク 1.1 後半：コンテナ・サービス間通信・スケーリング・入口・エッジ）の原稿。内容だけを書く。"""
META = dict(id='sap-1b',
 task='1.1',
 title='コンテナとエッジの設計',
 part_title='分野1 その2',
 task_ja='クラウド向けに構築するアーキテクチャを設計する（後半：コンテナ・サービス間通信・スケーリング・入口・エッジ）',
 hero=('コンテナを任せ、', 'エッジで受ける'),
 hero_sub='Amazon\xa0ECS・AWS\xa0Fargate・Amazon\xa0EKS・Amazon\xa0VPC\xa0Lattice・Amazon\xa0ECR・AWS\xa0Lambda・Amazon\xa0CloudFront',
 intro='注文の処理をイベントで分離し、通販と受発注を 20 のサービスに分けました。次は、コンテナ・サービス間通信・スケーリング・エッジの設計を、13 のケースで見直します。',
 how_title='マイクロサービスは、|実行基盤 → 通信 → 負荷への対応|の順に設計する',
 how=[('1. 実行基盤', 'blue', 'ecr:Amazon ECR|検査したイメージ -> ecs:ECS と EKS|コンテナの実行', ['Kubernetes が要件なら EKS、それ以外は ECS です。', 'ノードの管理は、Fargate か Auto Mode で減らします。', 'ECR でイメージを検査し、不要な分は自動で削除します。']), ('2. サービス間通信', 'purple', 'ecs:Service Connect|ECS の中 -> vpclattice:VPC Lattice|アカウントの間', ['ECS のサービス間は、短い名前で接続します。', 'アカウントをまたぐ呼び出しは、IAM で認可します。', '応答時間とエラーを、サービスごとに記録します。']), ('3. 負荷への対応', 'green', 'cloudfront:CloudFront|エッジの関数 -> autoscaling:Auto Scaling|タスクの増減', ['スケーリングの指標は、負荷の種類で選びます。', 'イングレスは、通信の種類と必要な機能で選びます。', 'URL の書き換えは、エッジの関数で行います。'])],
 goal='20 のサービスを、負荷に合わせて自動で増減できる構成',
 back='13 の間違いを直した構成',
 closing=('要件に合う実行基盤を選び、', '負荷に合う指標で増減する'),
 rules=[('Kubernetes が要件なら EKS、なければ ECS', 'Fargate と EKS Auto Mode で、ノードの管理を減らす'), ('スケーリングの指標は、負荷の種類で選ぶ', 'リクエスト数・待ち件数・時刻から、処理に合わせて選ぶ'), ('エッジの関数は、必要な機能で選ぶ', 'URL の変更は Functions、外部への通信は Lambda@Edge')],
 next='次は「分野1 その3・ネットワークの設計」（タスク 1.2）',
 terms={'バックログ': 'キューで処理を待っているメッセージの数', 'メトリクスの計算': '複数のメトリクスを式で組み合わせ、新しい値を求める CloudWatch の機能', 'キャパシティープロバイダー戦略': 'タスクを Fargate と Fargate Spot などに配置する割合を決める設定', 'ノード': 'Kubernetes で、Pod を実行するサーバー。EKS では主に EC2 インスタンス', 'Pending': 'ノードに空きがないなどの理由で、Pod がまだ配置されていない状態', 'Metrics Server': 'Pod とノードの CPU・メモリの使用量を集め、HPA などに渡すソフトウェア', 'VPA': 'Vertical Pod Autoscaler。使用量に合わせて、Pod の CPU とメモリのリクエストを変更する機能', 'Cluster Autoscaler': 'Pod の配置に必要な数に合わせて、Auto Scaling グループの台数を変更するソフトウェア', 'NodePool': 'Karpenter が起動するノードの条件と上限を書いた設定', 'EC2NodeClass': 'Karpenter が起動する EC2 の AMI・サブネット・IAM ロールを書いた設定', 'Pod Disruption Budget': '同時に停止してよい Pod の数を決める Kubernetes の設定（PDB）', 'IngressGroup': '同じ group.name を付けた Ingress を、1 台の ALB に集約する機能', 'アノテーション': 'Kubernetes のリソースに付ける、コントローラー向けの設定', 'Gateway API': 'Ingress の後継となる、Kubernetes の標準の API。基盤と開発のチームで設定を分担できる', 'VPC リンク': 'API Gateway から、VPC の中のロードバランサーに接続する設定', 'オリジン': 'CloudFront が、キャッシュにないコンテンツを取得するサーバー', 'ビューワーリクエスト': 'CloudFront がリクエストを受け取り、キャッシュを確認する前のイベント', 'オリジンリクエスト': 'キャッシュになく、CloudFront がオリジンに送る直前のイベント', 'オリジンレスポンス': 'オリジンの応答を受け取り、キャッシュに保存する前のイベント', 'ビューワーレスポンス': 'CloudFront が、お客様に応答を返す直前のイベント', 'KeyValueStore': 'CloudFront Functions から読み取る、キーと値の保存先', 'リダイレクト': 'ブラウザに、別の URL への移動を求める応答', 'Host ヘッダー': 'リクエストの宛先のドメイン名を表す HTTP ヘッダー', 'TTL': 'Time to Live。キャッシュを保存しておく時間', 'タスク': 'ECS で、タスク定義から起動する、1 つ以上のコンテナのまとまり', 'サービスメッシュ': 'サービス間の通信の接続・暗号化・記録を、アプリのコードの外で行う仕組み', 'プロキシ': 'アプリの代わりに通信を送受信し、接続先の選択と記録を行うプログラム', '名前空間': 'ここでは、ECS のサービスが短い名前で接続できる範囲。AWS Cloud Map に作成する', 'イングレス': '外部からの通信を受け付け、内部のサービスに振り分ける構成', 'マニフェスト': 'Kubernetes に作成するリソースを定義した、YAML 形式のファイル', 'Helm': 'Kubernetes のマニフェストを、Helm チャートというパッケージで管理するツール', 'DaemonSet': 'Kubernetes で、すべてのノードに Pod を 1 つずつ配置する設定', 'サービスアカウント': 'Kubernetes で、Pod に割り当てる ID', 'サービスネットワーク': 'VPC Lattice で、複数のサービスと、利用する VPC を関連付ける論理的な境界', '認証ポリシー': 'VPC Lattice のサービスを呼び出せるプリンシパルと条件を決めるポリシー（auth policy）', 'SigV4': '署名バージョン 4。IAM の認証情報で、リクエストに署名する方式', '重み': 'ここでは、リクエストを振り分ける割合を決める値', '拡張スキャン': 'Amazon Inspector で、OS と言語のパッケージの脆弱性を検出する、ECR の機能', 'ダイジェスト': 'ここでは、イメージの内容から計算した一意の値。内容が変わると、値も変わる', 'イミュータブル': '変更できない状態。ECR では、同じタグでの上書きを拒否する設定', '予約された同時実行': 'Lambda で、関数の専用の同時実行を確保し、その関数の上限にもする設定（予約済み同時実行）', '同時実行': 'Lambda 関数が、同時に処理しているリクエストの数', 'スロットリング': '上限を超えたリクエストを、一時的に拒否すること', 'エイリアス': 'Lambda で、関数の特定のバージョンを指す名前', 'リスナー': 'ロードバランサーや VPC Lattice で、指定したプロトコルとポートのリクエストを受け付ける設定', 'レスポンス': 'リクエストに対して、サーバーやサービスが返す応答', 'ディストリビューション': 'CloudFront で、オリジンとキャッシュ動作などを定義する、配信の設定の単位', 'SnapStart': 'Lambda で、初期化した実行環境のスナップショットから起動し、起動の時間を短くする機能'},
 d_how='''章 タスク 1.1 の後半で問われるのは、コンテナの実行基盤、サービスメッシュ、イメージの管理、スケーリング、イングレス、エッジの 6 つです。
章 共通する考え方は「サーバーの管理を減らす」「サービスごとに独立して更新する」「負荷に合う指標で増減する」です。
読 左の列から順に検討します。右の列は、サービスの数と負荷が増えたときに必要になります。''',
 d_task='''章 コンテナの実行基盤を選び、イメージの脆弱性の検出と、古いイメージの削除を自動化します。
章 サービスメッシュで、サービス間の通信を接続し、応答時間とエラーを記録します。
章 関数・タスク・Pod・ノードの数を負荷に合わせて増減し、イングレスとエッジの構成を使い分けます。
読 ケース 1・2 が実行基盤、3・4 がサービス間の通信、5・6 がイメージの管理、7〜9 がスケーリング、10・11 がイングレス、12・13 がエッジです。''',
 goal_g='''
 d=client:外部の開発者 | g=apigw:Amazon API Gateway#11 | o=ecs:Amazon ECS／受発注と帳票#8 | q=sqs:Amazon SQS／帳票のキュー | r=ecr:Amazon ECR／検査と自動削除#5,6
 w=client:倉庫の端末 | n=nlb:Network Load Balancer／固定 IP#11 | . | . | .
 u=users:お客様 | c=cloudfront:Amazon CloudFront／エッジの関数#12,13 | a=alb:Application Load Balancer／通販サイト | e=ecs:Amazon ECS／通販のサービス#1,3 | p=lambda:AWS Lambda／決済の関数#7
 s=users:加盟店 | b=alb:Application Load Balancer／12 サービスで共有#10 | h=eks:Amazon EKS／配送クラスター#9 | l=vpclattice:Amazon VPC Lattice／在庫 API の認可#4 | k=eks:Amazon EKS／共有クラスター#2
 [cloud] g o q r n c a e p b h l k [acct 受発注アカウント] g o q n [acct 共通ツールアカウント] r [acct 通販アカウント] c a e p [acct 加工会社アカウント] b h l k
 d>g; g>o VPC リンク; w>n; n>o; o>q both; u>c; c>a; a>e; e>p; s>b; b>h; e>l; l>k; r>e dash''',
 d_goal='''章 通販と受発注の 20 のサービスは ECS で、加工会社のアプリは EKS で動きます。コンテナイメージは、共通ツールアカウントの ECR から取得します。
章 イングレスは、通信の種類で分けました。お客様は CloudFront と ALB、外部の開発者は API Gateway、倉庫の端末は NLB に接続します。
読 上から順に、受発注、通販、加工会社のアカウントです。左の列は、それぞれのアカウントのサービスを使う人と端末です。
読 通販の ECS から下に伸びる線は、別アカウントの在庫 API の呼び出しです。VPC Lattice が、呼び出し元の IAM ロールを確認します。''',
 no=('環境', 'インストール', '分類', 'アーキテクチャ', 'リクエスト', 'インスタンス', 'バージョン', 'ステータスコード', 'ターゲット', 'イベント', 'Gateway', 'statusCode'),
 names={'AWS Load Balancer Controller': ('Kubernetes の Ingress や Service から、ALB と NLB を作成・管理するコントローラー。', 'https://docs.aws.amazon.com/eks/latest/userguide/aws-load-balancer-controller.html'), 'Fargate Spot': ('中断されてもよい ECS のタスクを、割引料金で実行する Fargate のキャパシティープロバイダー。', 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-capacity-providers.html'), 'CloudFront KeyValueStore': ('CloudFront Functions から読み取る、エッジロケーションのキーと値の保存先。', 'https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/kvs-with-functions.html')})
CASES = [
dict(skill='1.1.6',
 t='|ECS on Fargate|で、サーバーを管理せずにコンテナを実行する',
 wrong='EC2 に手作業でコンテナを配置する',
 right='ECS on Fargate で個別に実行する',
 need='サーバーの管理をなくし、20 のサービスを停止なしで個別に更新したい',
 cmp='''
 o=users:運用担当 | k-=ec2:Amazon EC2／1 台に 4 サービス & k2+=ecs:Amazon ECS／サービスごとに更新 | x-=ci-cube:注文のコンテナ／更新中 & x2+=fargate:AWS Fargate／注文のタスク
 . | . | y-=ci-cube:決済のコンテナ／停止 & y2+=fargate:AWS Fargate／決済のタスク
 - o>k SSH で配置; k>x; k>y bad 同時に停止
 + o>k2 注文を更新; k2>x2; k2>y2''',
 prob='20 のサービスを 5 台の EC2 に手作業で配置したため、注文サービスの更新で、同じ EC2 の 3 つのサービスも 12 分停止した',
 key='「コンテナのアプリ」「サーバーを管理しない」「Kubernetes の要件はない」→ Amazon ECS のサービスを AWS Fargate で実行',
 kw=('特定のインスタンスタイプを使い、EC2 の管理は AWS に委任したい', 'Amazon ECS Managed Instances', 'Fargate では、インスタンスタイプを選べない'),
 d='''場 注文の処理はイベントで分離でき、通販と受発注は 20 のサービスに分かれました。コンテナは、運用担当が SSH で 5 台の EC2 に配置しています。
場 注文サービスの更新で Docker を再起動すると、同じ EC2 の決済サービスも停止しました。OS のパッチを適用するときも、同じことが起きます。
し ECS のサービスに必要なタスク数を設定すると、停止したタスクの代わりが自動で起動します。
し ローリング更新の既定では、必要なタスク数の 100% を保ち、最大 200% まで新しいタスクを起動してから、古いタスクを停止します。
ほ Amazon EKS は、Kubernetes の API・マニフェスト・Helm チャートが要件にあるときに選びます。要件にない場合は、管理する対象が少ない ECS です。
試 「デプロイに失敗したら、自動で前のバージョンに戻す」→ ローリング更新で、デプロイサーキットブレーカーとロールバックを有効にします。''',
 fig=dict(title='|ECS サービス|が、6 つのタスクを 3 つの AZ に分散する', g='''
 . | . | t1=fargate:AWS Fargate／注文のタスク 2 つ | . | e=ecs:Amazon ECS／必要なタスク数 6
 u=users:お客様 | a=alb:Application Load Balancer／ヘルスチェック | t2=fargate:AWS Fargate／注文のタスク 2 つ | d=aurora:Amazon Aurora／注文のデータ | w=cloudwatch:Amazon CloudWatch／CPU とメモリ
 . | . | t3=fargate:AWS Fargate／注文のタスク 2 つ | . | r=ecr:Amazon ECR／コンテナイメージ
 [region] * -u [vpc 通販の VPC] a t1 t2 t3 d [az AZ a] t1 [az AZ c] t2 [az AZ d] t3
 u>a 1; a>t1,t2,t3 2; t2>d 3; e>t1 4; r>t3 5; e>w 6''', steps=['お客様のリクエストを、Application Load Balancer（ALB）が受け付けます。', 'ALB は、ヘルスチェックに合格したタスクだけに振り分けます。', '注文のタスクが、Aurora に注文のデータを書き込みます。', 'ECS は、必要なタスク数の 6 を維持し、停止したタスクの代わりを起動します。', 'タスクの起動のときに、ECR からコンテナイメージを取得します。', 'ECS が、サービスごとの CPU とメモリの使用率を、CloudWatch に送ります。'], d='''し ALB のターゲットタイプは ip です。Fargate のタスクは、タスクごとに ENI と IP アドレスを持つためです。
し availabilityZoneRebalancing は、AZ の間のタスク数の偏りを ECS が直す設定です。新しいサービスでは、既定で有効になります。
ほ デプロイ戦略には、ローリングのほかに、ブルー/グリーン・リニア・カナリアがあります。すぐに前のバージョンへ戻したい場合は、ブルー/グリーンです。
試 「起動に時間がかかるタスクが、ヘルスチェックの失敗で停止を繰り返す」→ ヘルスチェックの猶予期間を延ばします。既定は 0 秒です。
注 AWS は、基盤の更新のために、Fargate のタスクを入れ替えることがあります。通知から入れ替えまでの日数は、0・7・14 日から選べます。'''),
 code=dict(title='タスク定義で、|CPU・メモリと 2 つの IAM ロール|を指定する', sec='Amazon ECS ・ タスク定義', cap='Fargate で実行する注文サービスのタスクを、CloudFormation で定義したテンプレート', lang='yaml', src='''OrderTask:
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
        Image: !Ref OrderImage
        PortMappings: [{ ContainerPort: 8080 }]''', marks=[(5, 'awsvpc', 'タスクごとに ENI を割り当て、セキュリティグループを設定します。'), (8, 'ExecutionRoleArn', 'イメージの取得と、ログの出力に使うロールです。'), (9, 'TaskRoleArn', 'アプリが AWS の API を呼び出すときに使うロールです。')], d='''し Fargate では、cpu と memory の指定が必須です。0.5 vCPU（512）には、1〜4 GB のメモリを組み合わせられます。
し データベースのパスワードは、secrets に Secrets Manager の ARN を書いて、環境変数に渡します。取得の権限は、タスク実行ロールに付けます。
ほ EC2 で実行する場合は、ネットワークモードに bridge や host も選べます。Fargate で使えるのは awsvpc だけです。
試 「プライベートサブネットのタスクが、イメージを取得できない」→ NAT ゲートウェイか、ECR と S3 の VPC エンドポイントを用意します。'''),
 table=dict(title='コンテナの実行基盤を、|利用者が管理する範囲|で選ぶ', cols=['実行基盤', '利用者が管理する範囲', '選ぶ場面'], rows=[('ECS on Fargate', 'タスク定義とサービス', 'サーバーの管理をなくしたい'), ('ECS Managed Instances', 'インスタンスタイプの条件', '特定の EC2 の種類を使いたい'), ('ECS on EC2', 'EC2 の OS・パッチ・台数', 'ホストの設定まで変更したい'), ('Amazon EKS', 'マニフェストとアドオン', 'Kubernetes の API を使いたい'), ('AWS Lambda', '関数のコード', 'イベントで動く、30 分以内の処理')], hi=0, d='''し ECS Managed Instances は、AWS が EC2 インスタンスを起動・管理・終了する、キャパシティープロバイダーの 1 つです。
ほ ECS Express Mode は、イメージを指定すると、ALB とオートスケーリングを含む Web アプリを作成します。新規の受付が終わった App Runner の代わりになります。
試 「30 分を超えるバッチ処理を、コンテナで実行する」→ ECS のタスクを単独で実行（RunTask）するか、AWS Batch を使います。
注 Fargate では、ホストの OS に接続できません。コンテナの中を調査するには、ECS Exec を使います。'''),
 quiz=[('通販の 20 のサービスを、EC2 からコンテナの実行基盤に移行する。Kubernetes の経験者はいない。OS のパッチ適用をなくし、サービスごとに停止なしで更新したい。運用の負担が最も少ない構成はどれか。', [('Amazon ECS のサービスを、AWS Fargate で実行する', 'サーバーの管理がなく、サービスごとにローリング更新を行えます。'), ('Amazon ECS のサービスを、EC2 の Auto Scaling グループで実行する', 'サービスごとに更新できますが、EC2 の OS のパッチ適用が残ります。'), ('Amazon EKS のマネージドノードグループで、Pod を実行する', 'ノードの更新の開始と Kubernetes の運用が、利用者の作業に残ります。'), ('コンテナイメージから、AWS Lambda 関数を作成する', 'サーバーの管理はなくなりますが、アプリを Lambda のランタイム API に対応させる変更が必要です。')], 'Kubernetes の要件がなければ、運用の負担が最も少ないのは ECS on Fargate です。'), ('Fargate のタスクが、ECR からイメージを取得できず、AccessDenied のエラーで起動に失敗する。タスク定義には 2 つの IAM ロールがあり、片方には S3 を読み取る権限がある。どの設定を直すか。', [('タスク実行ロールに、ECR からイメージを取得する権限を追加する', 'イメージの取得には、タスク実行ロールを使います。'), ('タスクロールに、ECR からイメージを取得する権限を追加する', '起動した後のアプリが使うロールです。イメージの取得には使われません。'), ('ECS のサービスにリンクされたロールに、ECR の権限を追加する', 'ECS がロードバランサーなどを操作するためのロールです。権限は変更できません。'), ('タスクのセキュリティグループで、ECR への通信を許可する', '通信の設定の問題なら、AccessDenied でなくタイムアウトになります。')], 'イメージの取得はタスク実行ロール、アプリからの API の呼び出しはタスクロールです。')]),

dict(skill='1.1.6',
 t='|EKS Auto Mode|で、ノードの更新とスケーリングを自動化する',
 wrong='ノードグループを手作業で更新する',
 right='EKS Auto Mode がノードを更新する',
 need='Kubernetes のマニフェストを変えずに、ノードの管理の作業を減らしたい',
 cmp='''
 d=users:開発チーム | c=eks:Amazon EKS／コントロールプレーン | n=ec2:Amazon EC2／ノード
 o-=users:運用担当 | . | m+=eks:EKS Auto Mode／ノードの管理
 - d>c; c>n; o>n bad 毎週 2 日の更新
 + d>c; c>n; m>n 自動で交換''',
 prob='加工会社のアプリを EKS のクラスターで動かしているが、ノードの AMI とアドオンの更新に、運用担当が毎週 2 日かかっている',
 key='「Kubernetes のマニフェストを使い続ける」「ノードの運用を最小にする」→ Amazon EKS Auto Mode',
 kw=('独自の AMI や Windows のノードで、Pod を実行したい', 'マネージドノードグループか Karpenter', 'Auto Mode の AMI は、AWS が選ぶ Bottlerocket だけ'),
 d='''場 通販と受発注の 20 のサービスは ECS on Fargate に移り、更新のときに停止しなくなりました。
場 加工会社のアプリは、Kubernetes のマニフェストと Helm チャートで管理しているので、EKS で動かしています。しかし、ノードの更新が負担になっています。
し EKS は、Kubernetes のコントロールプレーンを複数の AZ で運用します。Auto Mode では、ノード・ネットワーク・ストレージの管理も AWS が行います。
し Auto Mode のノードは、最長 21 日で新しいノードに交換されます。最新の AMI で起動するので、OS のパッチ適用の作業がなくなります。
ほ AWS Fargate でも Pod を実行できますが、DaemonSet・特権コンテナ・EBS ボリュームは使えません。
試 「動いている EKS のクラスターで、ノードの運用を減らす」→ クラスターを作り直さずに、Auto Mode を有効にできます。''',
 fig=dict(title='Pod のリソースリクエストから、|ノードを自動で作成|する', g='''
 . | . | . | i=eks:EKS Pod Identity／受注のロール
 u=users:開発チーム | c=eks:Amazon EKS／コントロールプレーン | n1=ec2:Amazon EC2／受注の Pod | s=s3:Amazon S3／受注の伝票
 . | m=eks:EKS Auto Mode／ノードの管理 | n2=ec2:Amazon EC2／帳票の Pod（スポット） | .
 [region] * -u [vpc 加工会社の VPC] n1 n2
 u>c 1; c>m 2; m>n1,n2 3; c>n1 4; i>n1 5; n1>s 6''', steps=['開発チームは、これまでと同じマニフェストと Helm チャートを適用します。', '空きのあるノードがない Pod は、Pending（配置待ち）になります。これを、Auto Mode が検出します。', 'Auto Mode が、Pod のリソースリクエストに合う EC2 インスタンスを、ノードとして起動します。', 'コントロールプレーンが、起動したノードに Pod を配置します。', 'EKS Pod Identity が、受注の Pod に、IAM ロールの一時認証情報を渡します。', '受注の Pod は、ロールで許可された S3 のバケットだけを読み取ります。'], d='''し 組み込みのノードプールは、オンデマンドだけを使います。スポットを使うには、capacity-type を指定したノードプールを追加します。
し Pod Identity では、サービスアカウントと IAM ロールの関連付けを EKS に登録します。Auto Mode では、エージェントを追加する必要がありません。
ほ Karpenter を自分で導入した場合は、Karpenter の更新と、ノードの AMI の管理が利用者の作業に残ります。
試 「ノードの交換の間も、決めた数の Pod を動かし続ける」→ Pod Disruption Budget（PDB）を設定します。Auto Mode は、この設定に従います。
注 PDB の maxUnavailable を 0 にすると、ノードの交換が進みません。また、ノードには SSH でも Session Manager でも接続できません。'''),
 code=dict(title='マニフェストで、|リソースリクエストと AZ への分散|を指定する', sec='Amazon EKS ・ Deployment', cap='受注の Pod を 3 つの AZ に分散し、CPU とメモリのリクエストを定義した Deployment', lang='yaml', src='''apiVersion: apps/v1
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
          resources: { requests: { cpu: 500m, memory: 1Gi } }''', marks=[(10, 'serviceAccountName', 'Pod Identity で、IAM ロールを関連付けるサービスアカウントです。'), (12, 'topologyKey', 'AZ の間で、Pod の数の差を 1\xa0つまでにします。'), (18, 'requests', 'Auto Mode は、この値からノードの種類と数を決めます。')], d='''し whenUnsatisfiable を DoNotSchedule にすると、分散の条件を満たせない Pod は配置されません。ScheduleAnyway なら、できるだけ分散して配置します。
し requests は配置のために確保する量、limits は使用量の上限です。requests のない Pod は、空きの計算に入りません。
ほ Pod のアンチアフィニティは、同じ AZ やノードに同じ Pod を置かない設定です。数を均等にするには、topologySpreadConstraints を使います。
注 requests を実際の使用量より大きくすると、使われない空きが増え、EC2 のコストが上がります。'''),
 table=dict(title='EKS のノードを、|AWS が管理する範囲|で選ぶ', cols=['ノードの種類', 'AWS が管理する範囲', '選ぶ場面'], rows=[('EKS Auto Mode', 'ノードの作成・更新・削除とアドオン', 'ノードの運用を最小にしたい'), ('マネージドノードグループ', 'ノードの作成と、更新の手順', '独自の AMI を使い、更新の時期を決めたい'), ('AWS Fargate', 'Pod ごとの実行環境', 'DaemonSet と EBS が不要な Pod'), ('セルフマネージドノード', 'コントロールプレーンだけ', '起動と参加の設定まで自分で決めたい'), ('EKS Hybrid Nodes', 'コントロールプレーンだけ', '社内のサーバーで Pod を実行したい')], hi=0, d='''し Fargate の Pod は、プライベートサブネットだけで動きます。Pod の権限は、Pod Identity でなく IRSA で渡します。
ほ マネージドノードグループは、Auto Scaling グループで動きます。Pod に合わせた増減には、Cluster Autoscaler などを自分で導入します。
試 「Kubernetes のバージョンを更新する」→ どの種類でも、利用者が更新を開始します。Auto Mode では、その後のノードの交換が自動で進みます。
注 Auto Mode では、EC2 の料金に加えて、インスタンスタイプごとの管理の料金がかかります。'''),
 quiz=[('加工会社は、アプリを Kubernetes のマニフェストと Helm チャートで管理している。Amazon EKS で動かし、ノードの更新とスケーリングの作業を最も少なくしたい。マニフェストは変更しない。どうするか。', [('EKS Auto Mode のクラスターで実行する', 'Kubernetes の API を使いながら、ノードの作成・更新・削除を自動化できます。'), ('EKS のマネージドノードグループと、Cluster Autoscaler を使う', 'ノードの増減は自動ですが、AMI とアドオンの更新を利用者が行います。'), ('EKS のセルフマネージドノードを、Auto Scaling グループで実行する', 'AMI の作成と更新、クラスターに参加する設定が、利用者の作業になります。'), ('アプリを、Amazon ECS on Fargate のサービスに移行する', 'ノードの管理はなくなりますが、マニフェストをタスク定義に書き換える必要があります。')], 'Kubernetes の API が要件で、ノードの運用を減らすなら、EKS Auto Mode です。'), ('EKS Auto Mode のクラスターで、受注と帳票の Pod が同じノードで動いている。受注の Pod だけに、S3 のバケットを読み取る権限を渡したい。長期の認証情報は使わない。どうするか。', [('EKS Pod Identity で、受注のサービスアカウントに IAM ロールを関連付ける', '受注の Pod だけに、IAM ロールの一時認証情報が渡ります。'), ('ノードの IAM ロールに、S3 を読み取るポリシーをアタッチする', '同じノードで動く帳票の Pod も、S3 を読み取れるようになります。'), ('アクセスキーを、Kubernetes の Secret に保存して受注の Pod に渡す', '長期の認証情報です。漏えいのおそれがあり、更新の作業も必要です。'), ('S3 の VPC エンドポイントポリシーで、バケットの読み取りを許可する', 'VPC エンドポイントを通る通信の範囲を決める設定です。Pod ごとには分けられません。')], 'Pod ごとの権限は、EKS Pod Identity でサービスアカウントに関連付けます。')]),

dict(skill='1.1.7',
 t='|ECS Service Connect|で、サービス間を短い名前で接続する',
 wrong='サービスごとに内部 ALB を作成する',
 right='Service Connect の名前で接続する',
 need='ECS のサービス間を名前で接続し、応答時間とエラーをサービスごとに確認したい',
 cmp='''
 o=ecs:Amazon ECS／注文サービス | b-=alb:Application Load Balancer／内部 ALB 20 台 & c+=ecs:ECS Service Connect／http://stock | z=ecs:Amazon ECS／在庫サービス
 . | w+=cloudwatch:Amazon CloudWatch／応答時間とエラー | .
 - o>b; b>z bad 遅い呼び出しは不明
 + o>c; c>z; c>w''',
 prob='サービス間の通信に、内部 ALB を 20 台使い、料金が増えた。注文が 8 秒かかった日も、どのサービス間の通信が遅いのかを特定できなかった',
 key='「ECS のサービス間の通信」「コードを変更しない」「応答時間とエラーを記録」→ ECS Service Connect',
 kw=('ECS の外の EC2 や Lambda からも、サービスに接続したい', 'VPC Lattice か、内部 ALB', 'Service Connect の名前は、ECS サービスのタスクだけが使える'),
 d='''場 ECS のサービスは、個別に更新できるようになりました。サービス間の通信には、サービスごとに内部 ALB を作成したので、ALB も 20 台になりました。
場 注文が 8 秒かかった日に、在庫と会員のどちらの呼び出しが遅いのか、アプリのログからは分かりませんでした。
し Service Connect を有効にすると、ECS が各タスクにプロキシのコンテナを追加します。アプリは、http://stock:8080 のような短い名前で接続します。
し プロキシは、ラウンドロビンでタスクを選び、失敗が続くタスクを一時的に接続先から外します（外れ値の検出）。
ほ 内部 ALB の TargetResponseTime は、呼び出された側の応答時間です。どのサービスからの呼び出しが遅いのかは、区別できません。
ほ ECS のサービス検出（AWS Cloud Map の DNS）は、タスクの IP アドレスを返す機能です。再試行とメトリクスは、アプリに実装します。
試 「AWS App Mesh で作ったサービスメッシュを移行する」→ App Mesh は提供が終了しました。ECS のサービス間なら Service Connect です。''',
 fig=dict(title='Service Connect が、|接続先を選び応答時間を記録|する', g='''
 . | m=cloudmap:AWS Cloud Map／名前空間 minato | w=cloudwatch:Amazon CloudWatch／応答時間とエラー | . | .
 a=ci-cube:注文のアプリ | p=ci-tool:プロキシ | . | q1=ci-tool:プロキシ | z1=ci-cube:在庫のアプリ
 . | . | . | q2=ci-tool:プロキシ | z2=ci-cube:在庫のアプリ
 [region] * [vpc 通販の VPC] a p q1 z1 q2 z2 [box 注文のタスク] a p [box 在庫のタスク 1] q1 z1 [box 在庫のタスク 2] q2 z2
 a>p 1; m>p 2 dash; p>q1,q2 3; q1>z1 4; q2>z2; p>w 5''', steps=['注文のアプリが、http://stock:8080 に接続します。リクエストは、同じタスクのプロキシに届きます。', 'ECS は、名前空間 minato に登録したサービスの名前と接続先を、プロキシに設定します。', 'プロキシが、正常な在庫のタスクを選んで接続します。', '在庫のタスクのプロキシが受け取り、同じタスクの在庫のアプリに渡します。', 'プロキシが、リクエスト数・応答時間・エラーを、CloudWatch に送ります。'], d='''し プロキシのために、タスクの CPU に 256 ユニット、メモリに 64 MiB 以上を加えることが推奨です。
し アクセスログを有効にすると、リクエストごとのパス・応答コード・時間を、CloudWatch Logs などに出力します。
ほ VPC Lattice を使う場合は、タスクにプロキシを追加しません。VPC の側で、AWS が接続と振り分けを行います。
試 「新しく公開したサービスに、動いているタスクから接続できない」→ 呼び出す側のサービスも、もう一度デプロイします。名前は、起動のときに設定されます。
注 Service Connect は、VPC の間の経路を作りません。別の VPC のサービスに接続するには、VPC ピアリングなどが必要です。'''),
 code=dict(title='Service Connect で、在庫サービスを|stock という名前|で公開する', sec='Amazon ECS ・ Service Connect の設定', cap='在庫サービスで Service Connect を有効にする、CloudFormation のテンプレート', lang='yaml', src='''StockService:
  Type: AWS::ECS::Service
  Properties:
    Cluster: !Ref Cluster
    TaskDefinition: !Ref StockTask
    DesiredCount: 6
    ServiceConnectConfiguration:
      Enabled: true
      Namespace: minato
      Services:
        - PortName: http
          ClientAliases:
            - { DnsName: stock, Port: 8080 }''', marks=[(9, 'Namespace', '名前を使える範囲です。AWS Cloud Map の名前空間を指定します。'), (11, 'PortName', 'タスク定義の portMappings で、ポートに付けた名前です。'), (13, 'DnsName', '呼び出す側のアプリが使う、短い名前とポートです。')], d='''し ほかのサービスを呼び出すだけのサービスは、Enabled と Namespace だけを設定します。Services は、呼び出される側に必要です。
し portMappings の appProtocol に http・http2・grpc を指定すると、プロトコルごとのメトリクスも記録されます。
ほ サービス間の通信を TLS で暗号化するには、tls の設定に、AWS Private CA の認証局を指定します。
注 appProtocol は、後から変更できません。変更するには、ECS のサービスを作り直します。'''),
 table=dict(title='ECS のサービス間の通信を、|接続する相手|で選ぶ', cols=['方法', '接続先を決める仕組み', '選ぶ場面'], rows=[('ECS Service Connect', 'タスクに追加されたプロキシ', 'ECS のサービスどうし'), ('ECS のサービス検出', 'DNS が IP アドレスを返す', 'ECS の外からも、名前で IP を調べる'), ('内部 ALB', 'パスとホスト名のルール', 'ECS の外からも接続し、パスで分ける'), ('VPC Lattice', 'リスナーのルールと重み', '別のアカウント、EKS や Lambda も混在')], hi=0, d='''し Service Connect に、追加の料金はありません。プロキシが使う vCPU とメモリの分だけ、タスクの料金が増えます。
ほ サービス検出の DNS では、タスクが停止した後も、クライアントのキャッシュに古い IP アドレスが残ることがあります。
試 「呼び出し元の IAM ロールごとに、アクセスを許可する」→ Service Connect では設定できません。VPC Lattice の認証ポリシーを使います。
注 1 つの ECS サービスが参加できる名前空間は、1 つだけです。互いに呼び出すサービスは、同じ名前空間にまとめます。'''),
 quiz=[('同じリージョンの ECS クラスターで、20 のサービスが互いに呼び出している。サービスごとの内部 ALB をすべて廃止し、アプリのコードを変更せずに、サービス間の応答時間とエラーを記録したい。どうするか。', [('ECS Service Connect を有効にし、共通の名前空間を設定する', '各タスクのプロキシが接続先を選び、応答時間とエラーを CloudWatch に送ります。'), ('ECS のサービス検出を有効にし、DNS 名で接続する', '内部 ALB は不要になりますが、応答時間とエラーは記録されません。'), ('20 のサービスを、1 台の内部 ALB のパスで振り分ける', '台数は減りますが、内部 ALB をすべて廃止する条件に合いません。'), ('Amazon API Gateway のプライベート API を、サービスごとに作成する', '接続先の URL と API の定義を、サービスごとに変更する必要があります。')], 'ECS のサービス間の接続と記録は、ECS Service Connect で行います。'), ('ECS のサービス検出（AWS Cloud Map の DNS）で、在庫サービスを呼び出している。在庫サービスのデプロイの直後だけ、注文サービスで接続エラーが起きる。原因はどれか。', [('注文サービスが、停止したタスクの IP アドレスをキャッシュしている', 'キャッシュの有効期間（TTL）が過ぎるまで、停止したタスクの IP アドレスに接続し続けるためです。'), ('在庫サービスのタスクロールに、必要な権限がない', '権限が不足していれば、デプロイの直後に限らず失敗します。'), ('在庫サービスのセキュリティグループが、注文サービスを許可していない', '許可がなければ、いつも接続できません。'), ('サブネットの IP アドレスが不足している', '新しいタスクが起動できなくなります。動いているタスクへの接続は続きます。')], 'DNS のサービス検出では、停止したタスクの IP アドレスがキャッシュに残ることがあります。')]),

dict(skill='1.1.7',
 t='|VPC Lattice|で、別アカウントのサービスを IAM で認可する',
 wrong='VPC ピアリングで VPC 全体を接続する',
 right='VPC Lattice でサービスを公開する',
 need='CIDR が重複する別アカウントのサービスを、呼び出し元を限定して利用したい',
 cmp='''
 o=ecs:Amazon ECS／注文サービス | k-=vpcsvc:VPC ピアリング／CIDR が重複 & r+=vpclattice:Amazon VPC Lattice／認証ポリシー | z=eks:Amazon EKS／在庫 API
 b+=lambda:AWS Lambda／分析の関数 | . | .
 [acct 通販アカウント] o b [acct 加工会社アカウント] z
 - o>k; k>z x
 + o>r; r>z; b>r x 拒否''',
 prob='2 つの VPC の CIDR が 10.0.0.0/16 で重複し、VPC ピアリングを作成できない。在庫 API の呼び出し元も限定できない',
 key='「CIDR が重複」「アカウントをまたぐ」「サービスごとに IAM で認可」→ VPC Lattice のサービスネットワークと認証ポリシー',
 kw=('1 つのサービスだけを、多くの会社の VPC に一方向で公開したい', 'AWS PrivateLink のエンドポイントサービス', 'NLB の後ろのサービスを公開する'),
 d='''場 ECS のサービス間の通信は、Service Connect で整いました。次に、通販の注文サービスから、加工会社の在庫 API を呼び出します。
場 在庫 API は、加工会社アカウントの EKS で動いています。VPC ピアリングを作成しようとすると、CIDR の重複で失敗しました。
し サービスネットワークに、在庫 API のサービスと通販の VPC を関連付けます。別アカウントとは、AWS RAM でサービスネットワークを共有します。
し 認証タイプを AWS_IAM にして、認証ポリシーを設定します。既定の NONE では、IAM による認可を行いません。
ほ Transit Gateway の 1:1 NAT を使うと、CIDR が重複する VPC も接続できます。ただし、サービスごとに IAM で認可する機能はありません。
試 「ECS・EKS・Lambda・EC2 で動くサービスが混在する」→ IP・ALB・Lambda・インスタンスをターゲットにできる VPC Lattice です。''',
 fig=dict(title='サービスネットワークで、|別アカウントの API |を呼び出す', g='''
 b=lambda:AWS Lambda／分析の関数 | . | . | k1=eks:Amazon EKS／在庫 API v1
 . | . | l=vpclattice:Amazon VPC Lattice／認証ポリシー | .
 t=ecs:Amazon ECS／注文サービス | . | . | k2=eks:Amazon EKS／在庫 API v2
 v=tag:VPC の関連付け／サービスネットワークを利用 | r=ram:AWS RAM／サービスネットワークの共有 | s=s3:Amazon S3／アクセスログ | .
 [acct 通販アカウント] t b v [acct 加工会社アカウント] r s l k1 k2 [vpc VPC 10.0.0.0/16] t b [vpc VPC 10.0.0.0/16] k1 k2
 r>v 1 dash; t>l 2; b>l 3 x; l>k1,k2 4; l>s 5''', steps=['加工会社がサービスネットワークを AWS RAM で共有し、通販アカウントが自分の VPC を関連付けます。', '注文サービスは、タスクロールの認証情報でリクエストに署名（SigV4）し、在庫 API を呼び出します。', '認証ポリシーは、注文のタスクロールの GET だけを許可します。分析の関数のリクエストは拒否します。', 'リスナーのルールが、重みに従って振り分けます。割合は、v1 に 90%、v2 に 10% です。', 'リクエストごとの呼び出し元・応答コード・時間を、アクセスログとして S3 に保存します。'], d='''し 認証ポリシーは、サービスネットワークとサービスの両方に設定できます。両方に設定した場合は、両方の許可が必要です。
し EKS の Pod は、AWS Gateway API Controller が、ターゲットグループに登録します。重みは、HTTPRoute のマニフェストで設定します。
し VPC の関連付けには、セキュリティグループも設定できます。VPC の中のどのリソースから接続できるかを、ネットワークで制限します。
ほ 本社など、VPC の外から呼び出すときは、VPC の関連付けの代わりに、サービスネットワーク型の VPC エンドポイントを作成します。
試 「同じ API の新しいバージョンに、少しずつ切り替える」→ リスナーのルールで、2 つのターゲットグループの重みを変更します。
注 データの送信がない接続は、既定では 60 秒で切断されます。応答に時間がかかる API では、設定で 10 分まで延ばせます。'''),
 code=dict(title='認証ポリシーで、|注文のタスクロールの GET |だけを許可する', sec='Amazon VPC Lattice ・ 認証ポリシー', cap='通販アカウントの注文サービスからの GET だけを許可する、在庫 API の認証ポリシー', lang='json', src='''{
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
}''', marks=[(6, 'role/order-task', '通販アカウントにある、注文サービスのタスクロールです。'), (7, 'vpc-lattice-svcs:Invoke', 'VPC Lattice のサービスを呼び出すアクションです。'), (11, 'RequestMethod', 'HTTP のメソッドで制限します。パスやヘッダーも条件にできます。')], d='''し 注文のタスクロールのポリシーにも、vpc-lattice-svcs:Invoke の許可が必要です。認証ポリシーとの両方に許可がないと、拒否されます。
し 署名のないリクエストは、匿名のプリンシパルとして扱われます。タスクロールを指定した許可には一致しません。
ほ セキュリティグループは、IP アドレスとポートで制限します。IAM ロールや HTTP のメソッドで制限するのは、認証ポリシーです。
注 PutAuthPolicy の API に渡す JSON には、改行と空行を入れられません。1 行にまとめてから渡します。'''),
 table=dict(title='VPC をまたぐ接続を、|接続する単位と CIDR の重複|で選ぶ', cols=['方法', '接続する単位', 'CIDR が重複する場合'], rows=[('VPC Lattice', 'サービス（IAM で認可）', '接続できる'), ('AWS PrivateLink', '1 つのサービスへの一方向', '接続できる'), ('VPC ピアリング', '2 つの VPC の全体', '作成できない'), ('AWS Transit Gateway', '多数の VPC と社内のネットワーク', '1:1 NAT を使うと接続できる')], hi=0, d='''し Transit Gateway の 1:1 NAT は、2026 年 10 月に追加されました。重複する CIDR を、別の CIDR に 1 対 1 で変換します。
ほ PrivateLink では、利用する VPC ごとに、サービスの数だけエンドポイントを作成します。VPC Lattice では、VPC を 1 回関連付けます。
試 「すべての VPC と本社のネットワークを相互に接続する」→ Transit Gateway です。VPC Lattice は、サービスごとに接続します。
注 VPC ピアリングは推移的に接続しません。3 つの VPC を相互に接続するには、ピアリング接続が 3 つ必要です。'''),
 quiz=[('ECS・EKS・Lambda で動くサービスが、5 つのアカウントの VPC に分かれている。一部の VPC は CIDR が重複している。サービスごとに IAM で呼び出し元を制限し、リクエストのログも残したい。運用の負担が最も少ない方法はどれか。', [('VPC Lattice のサービスネットワークを AWS RAM で共有し、認証ポリシーを設定する', 'CIDR や実行基盤の種類に関係なく、サービスごとに IAM で認可し、アクセスログも残せます。'), ('Transit Gateway の 1:1 NAT で、5 つの VPC を接続する', '重複した CIDR も接続できますが、サービスごとに IAM で認可する機能がありません。'), ('サービスごとに、AWS PrivateLink のエンドポイントサービスを作成する', 'CIDR は重複してもかまいませんが、NLB とエンドポイントの数が増え、リクエストごとの認可もできません。'), ('5 つの VPC を、VPC ピアリングで相互に接続する', 'CIDR が重複する VPC の間では、ピアリング接続を作成できません。')], 'アカウントをまたぐサービス間の接続と認可は、VPC Lattice で行います。'), ('VPC Lattice で公開した在庫 API を呼び出すと、AccessDeniedException（403）になる。認証ポリシーとタスクロールのポリシーでは、どちらも呼び出しを許可している。原因はどれか。', [('呼び出す側のアプリが、リクエストに SigV4 の署名を付けていない', '署名がないと匿名のリクエストになり、タスクロールの許可に一致しません。'), ('呼び出す側と在庫 API の VPC で、CIDR が重複している', 'VPC Lattice の接続には影響しません。'), ('呼び出す側の VPC の関連付けに、セキュリティグループを設定していない', '省略できる設定です。設定しない場合は、ネットワークの制限が加わらないだけです。'), ('在庫 API のターゲットグループで、v2 の重みが 10% になっている', '振り分けの割合の設定です。認可の結果は変わりません。')], '認証タイプが AWS_IAM のサービスには、SigV4 で署名したリクエストを送ります。')]),

dict(skill='1.1.8',
 t='|ECR の拡張スキャン|で、イメージの脆弱性を継続的に検出する',
 wrong='latest タグの上書きで保存する',
 right='拡張スキャンとタグの上書きの禁止',
 need='イメージの脆弱性を継続的に検出し、動いているバージョンを特定したい',
 cmp='''
 b=codebuild:AWS CodeBuild／イメージの作成 | r-=ecr:Amazon ECR／latest を上書き & r2+=ecr:Amazon ECR／コミット ID のタグ | e=ecs:Amazon ECS／通販のサービス
 . | i+=inspector:Amazon Inspector／継続的スキャン | .
 - b>r; r>e bad バージョン不明
 + b>r2; r2>e; r2>i''',
 prob='20 のサービスのイメージを latest タグで上書きしていたため、監査で求められた脆弱性の一覧を、1 つのサービスも提出できなかった',
 key='「言語のパッケージも対象」「保存した後に公開された脆弱性も検出」→ ECR の拡張スキャン（継続的スキャン）',
 kw=('同じタグの上書きを防ぎたい', 'タグをイミュータブルにする', '一部のタグだけを除外できる'),
 d='''場 CIDR が重複したままでも、在庫 API を IAM の認可つきで呼び出せるようになりました。
場 取引先の監査で、本番で動くイメージの脆弱性の一覧を求められました。しかし、通販と受発注のイメージはすべて latest タグで、動いているバージョンも分かりません。
し 拡張スキャンでは、Amazon Inspector が、OS のパッケージと、Python・Java などの言語のパッケージを検査します。
し 継続的スキャンでは、新しい脆弱性が公開されると、push し直さなくても再評価します。再評価を続ける期間は、push の日か、最後に使われた日から数えます。
ほ 基本スキャンは、OS のパッケージだけが対象です。push の後に公開された脆弱性は、もう一度スキャンするまで検出されません。
試 「多くのアカウントの検出結果を集約し、優先順位を付ける」→ AWS Security Hub です。Inspector を有効にすると、検出結果が送られます。''',
 fig=dict(title='Inspector が、push の後の|新しい脆弱性を検出して通知|する', g='''
 . | b=codebuild:AWS CodeBuild／コミット ID のタグ | . | r=ecr:Amazon ECR／タグの上書きを禁止 | e=ecs:Amazon ECS／通販のサービス
 u=users:担当チーム | n=sns:Amazon SNS／重大な検出結果 | v=eventbridge:EventBridge ルール／重大度で選択 | i=inspector:Amazon Inspector／継続的スキャン | h=securityhub:AWS Security Hub／検出結果の集約
 [acct 共通ツールアカウント] b r i v n [acct 通販アカウント] e [acct 監査アカウント] h
 b>r 1; r>i 2; r>e 3; i>v 4; v>n; n>u; i>h 5''', steps=['CodeBuild が、コミット ID を含むタグを付けて push します。同じタグの上書きは、ECR が拒否します。', 'Amazon Inspector が、OS と言語のパッケージを検査し、新しい脆弱性の公開のたびに再評価します。', 'ECS は、デプロイのときにタグをダイジェストに変換し、全タスクで同じイメージを使います。', '重大な検出結果のイベントを、EventBridge のルールが SNS に送り、担当チームに通知します。', '検出結果は、監査アカウントの Security Hub に集約し、全アカウントの優先順位を確認します。'], d='''し 検出結果には、イメージを使用中の ECS タスクと EKS の Pod の数も表示されます。動いているイメージから先に修正できます。
ほ AWS Security Hub CSPM は、AWS の設定をセキュリティ標準でチェックする機能です。イメージの脆弱性は、Inspector が検査します。
試 「脆弱性のあるイメージのデプロイを止める」→ パイプラインに、検査の結果で中止するステップを追加します。通知だけでは止まりません。
注 拡張スキャンを有効にしたときに検査されるのは、過去 14 日以内に push したイメージです。古いイメージは、push し直します。'''),
 code=dict(title='拡張スキャンとタグの上書きの禁止を、|AWS CLI で設定|する', sec='Amazon ECR ・ 拡張スキャンの設定', cap='全サービスを継続的スキャンの対象にし、注文のリポジトリでタグの上書きを禁止するコマンド', lang='bash', src='''aws ecr put-registry-scanning-configuration \\
  --scan-type ENHANCED \\
  --rules '[{"scanFrequency": "CONTINUOUS_SCAN",
             "repositoryFilters": [
               {"filter": "minato/*", "filterType": "WILDCARD"}]}]'

aws ecr put-image-tag-mutability \\
  --repository-name minato/order \\
  --image-tag-mutability IMMUTABLE''', marks=[(2, 'ENHANCED', 'Amazon Inspector を使う、拡張スキャンに切り替えます。'), (3, 'CONTINUOUS_SCAN', 'push のときに加え、新しい脆弱性の公開のたびに再評価します。'), (9, 'IMMUTABLE', '同じタグの push は、エラーになります。')], d='''し スキャンの設定は、アカウントとリージョンごとに 1 つです。フィルターに一致しないリポジトリは、スキャンされません。
し latest だけは上書きを許可する場合は、IMMUTABLE_WITH_EXCLUSION を指定し、除外するタグのフィルターを設定します。
ほ SCAN_ON_PUSH は、push のときに 1 回だけ検査します。push の後に公開された脆弱性は検出しません。
注 拡張スキャンには、Amazon Inspector の料金がかかります。検査が不要なリポジトリは、フィルターの対象から外します。'''),
 table=dict(title='ECR の基本スキャンと拡張スキャンの、|対象と時期|を比較する', cols=['比較する点', '基本スキャン', '拡張スキャン'], rows=[('検査の対象', 'OS のパッケージ', 'OS と言語のパッケージ'), ('検査の時期', '手動・push のとき', 'push のとき・継続的'), ('検査するサービス', 'Amazon ECR', 'Amazon Inspector'), ('push の後に公開された脆弱性', '再スキャンで検出', '自動の再評価で検出')], hi=3, d='''し 1 つのリポジトリが、継続的とプッシュ時の両方のフィルターに一致した場合は、継続的スキャンになります。
ほ Amazon Inspector は、ECR のイメージのほかに、EC2 インスタンスと Lambda 関数の脆弱性も検査します。
試 「検出結果が出たら、自動で処理を始める」→ Inspector のイベントを、EventBridge のルールで Lambda や Step Functions に送ります。
注 スキャンは、脆弱性を検出するだけです。修正するには、ベースイメージやパッケージを更新し、イメージを作り直します。'''),
 quiz=[('ECR のイメージで、OS と Python のライブラリの脆弱性を検出したい。push した後に公開された脆弱性も、自動で検出する必要がある。運用の負担が最も少ない方法はどれか。', [('ECR の拡張スキャンを、継続的スキャンで有効にする', 'Amazon Inspector が OS と言語のパッケージを検査し、新しい脆弱性で再評価します。'), ('ECR の拡張スキャンを、プッシュ時のスキャンで有効にする', 'Python のライブラリも対象ですが、push の後に公開された脆弱性は検出されません。'), ('ECR の基本スキャンを、プッシュ時のスキャンで有効にする', 'OS のパッケージだけが対象です。Python のライブラリは検査されません。'), ('EventBridge Scheduler で、全イメージの基本スキャンを毎晩実行する', '再スキャンの仕組みを自分で管理します。Python のライブラリも検査されません。')], '言語のパッケージと、push の後の脆弱性は、拡張スキャンの継続的スキャンで検出します。'), ('本番のタスク定義は、イメージを latest タグで指定している。新しいイメージに不具合があり、1 つ前のイメージに戻そうとしたが、latest が上書きされていて特定できない。再発を防ぐには、どうするか。', [('push のたびに一意のタグを付け、リポジトリのタグをイミュータブルにする', 'バージョンごとにタグが残るので、タスク定義で前のタグを指定すると戻せます。'), ('ライフサイクルポリシーで、直近の 10 個のイメージを残す', 'イメージは残りますが、タグがないので、どれが前のバージョンか特定できません。'), ('ECS のデプロイサーキットブレーカーを有効にする', 'タスクが起動できないときに戻す機能です。起動した後に見つかった不具合では働きません。'), ('ECR のクロスリージョンレプリケーションを有効にする', '別のリージョンに複製する機能です。上書きされたタグも、同じように更新されます。')], 'イメージには一意のタグを付け、イミュータブルにして上書きを防ぎます。')]),

dict(skill='1.1.8',
 t='|ECR のライフサイクルポリシー|で、不要なイメージを削除する',
 wrong='イメージを手作業で削除する',
 right='ライフサイクルポリシーで自動削除する',
 need='不要なイメージを自動で削除し、本番用の直近 10 個は必ず残したい',
 cmp='''
 b=codebuild:AWS CodeBuild／1 日 80 回の push | r=ecr:Amazon ECR／20 のサービスのイメージ | e=ecs:Amazon ECS／本番のサービス
 . | p+=ci-list:ライフサイクルポリシー／件数と日数のルール | .
 . | o-=users:運用担当 | .
 - b>r 4 TB に増加; r>e bad 取得に失敗; o>r bad 本番用も削除
 + b>r; r>e; p>r''',
 prob='1 日 80 回のビルドで ECR が 4 TB に増え、手作業の削除で本番用のイメージも消えたため、新しいタスクが起動できなくなった',
 key='「古いイメージを自動で削除」「直近の N 個を残す」→ ECR のライフサイクルポリシー（imageCountMoreThan）',
 kw=('監査のために、古いイメージを低いコストで長期間保存したい', 'ライフサイクルポリシーでアーカイブする', '使うときは、標準のストレージに戻す'),
 d='''場 脆弱性を継続的に検出し、動いているバージョンも特定できるようになりました。タグの上書きも禁止したので、イメージは増え続けます。
場 ビルドは 1 日 80 回で、ECR は 4 TB になりました。運用担当が手作業で古いイメージを削除したときに、本番用のイメージも消えました。
し ライフサイクルポリシーは、タグ・件数・日数の条件に一致したイメージを、24 時間以内に期限切れ（削除）かアーカイブにします。
し 条件の countType は、件数の imageCountMoreThan、push からの日数の sinceImagePushed、最後の pull からの日数の sinceImagePulled などです。
ほ S3 のライフサイクルルールは、S3 のオブジェクトが対象です。ECR のイメージには使えません。
試 「適用する前に、削除されるイメージを確認する」→ ライフサイクルポリシーのプレビューを実行します。''',
 fig=dict(title='ライフサイクルポリシーの|優先順位|で、残すイメージを決める', g='''
 . | . | p1=ci-check:ルール 1／prod-* は 10 個を残す | k=ci-cube:本番用の 10 個 | e=ecs:Amazon ECS／通販のサービス
 b=codebuild:AWS CodeBuild／1 日 80 回の push | r=ecr:Amazon ECR／注文のリポジトリ | p2=ci-loop:ルール 2／タグなしは 1 日 | x=ci-warn:期限切れ／24 時間以内に削除 | .
 . | . | p3=ci-loop:ルール 3／dev-* は 14 日 | t=cloudtrail:AWS CloudTrail／削除の記録 | .
 [acct 共通ツールアカウント] b r p1 p2 p3 k x t [acct 通販アカウント] e [box ライフサイクルポリシー] p1 p2 p3
 b>r 1; r>p1,p2,p3 2; p1>k 3; p1>x 超えた分; p2>x 4; p3>x; k>e 5; x>t 6''', steps=['CodeBuild が、prod- か dev- で始まるタグを付けて、イメージを push します。', 'ECR が、ポリシーの 3 つのルールを評価し、優先順位の数字が小さいルールから適用します。', 'ルール 1 は、prod- のイメージを新しい順に 10 個残し、11 個目からを期限切れにします。', 'タグのないイメージは push から 1 日、dev- のイメージは 14 日で、期限切れになります。', 'ECS は、残した 10 個からイメージを取得します。前のバージョンに戻すときも使えます。', '期限切れになったイメージの記録は、CloudTrail で確認できます。'], d='''し 1 つのイメージに適用されるルールは、1 つだけです。ルール 1 のタグの条件に一致したイメージは、ルール 2 と 3 では削除されません。
し タグのないイメージは、latest を上書きしていたときに、タグが外れて残ったイメージです。
ほ EventBridge Scheduler と Lambda 関数でも削除できますが、権限・再試行・優先順位の処理を自分で管理します。
試 「タグのないイメージが、期限を過ぎても削除されない」→ マルチアーキテクチャのマニフェストリストから参照されている間は、削除されません。
注 ECR は、イメージが ECS で使用中かどうかを確認しません。残す数は、ロールバックに使う数より多くします。'''),
 code=dict(title='本番用は|件数|、タグのないイメージは|日数|で期限切れにする', sec='Amazon ECR ・ ライフサイクルポリシー', cap='本番用は 10 個を残し、タグのないイメージは 1 日で削除するライフサイクルポリシー', lang='json', src='''{ "rules": [
  { "rulePriority": 1,
    "selection": {
      "tagStatus": "tagged",
      "tagPatternList": ["prod-*"],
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
] }''', marks=[(2, 'rulePriority', '数字の小さいルールが優先されます。'), (6, 'imageCountMoreThan', '10 個を超えた分を、push の古い順に期限切れにします。'), (12, 'sinceImagePushed', 'push からの日数で期限切れにします。')], d='''し tagPatternList のパターンには、ワイルドカード（*）を 4 つまで使えます。図のルール 3 も、dev-* と 14 日を指定して追加します。
し tagStatus には、tagged・untagged・any を指定します。any のルールは、優先順位の数字を最も大きくします。
ほ 削除（expire）の代わりに、アーカイブのストレージクラスに移すこともできます。長期間保存するイメージのコストを下げます。
注 ポリシーは、リポジトリごとに設定します。新しいリポジトリには、リポジトリ作成テンプレートで自動的に設定できます。'''),
 table=dict(title='ECR のイメージの管理機能を、|目的|で選ぶ', cols=['機能', '動作', '使う場面'], rows=[('ライフサイクルポリシー', '件数と日数で削除・アーカイブする', '保存のコストを減らしたい'), ('ポリシーのプレビュー', '対象のイメージの一覧を表示する', '適用する前に、対象を確認したい'), ('レプリケーション', '別のリージョン・アカウントに複製する', '東京の障害のときに、大阪で起動したい'), ('プルスルーキャッシュ', '外部のレジストリのイメージを保存する', 'Docker Hub の取得の制限を避けたい')], hi=0, d='''し レプリケーションは、設定した後に push したイメージが対象です。設定の前のイメージは、レプリケーションバックフィルで複製します。
ほ プルスルーキャッシュは、最初の pull のときに外部から取得し、ECR に保存します。push したイメージの複製には使いません。
試 「別アカウントの ECS に、イメージの取得を許可する」→ リポジトリポリシーで、取得するアカウントを許可します。
注 レプリケーションは、既定ではイメージの削除を複製しません。大阪のリポジトリにも、ライフサイクルポリシーを設定します。'''),
 quiz=[('ECR のリポジトリに、1 日 80 個のイメージが push される。prod- で始まるタグのイメージは直近の 10 個を残し、タグのないイメージは 1 日後に削除したい。運用の負担が最も少ない方法はどれか。', [('件数と日数の 2 つのルールで、ライフサイクルポリシーを設定する', '条件に一致したイメージが、24 時間以内に自動で期限切れになります。'), ('EventBridge Scheduler と Lambda 関数で、毎日削除する', '同じ処理を実装できますが、コードと権限の管理が必要です。'), ('リポジトリのタグをイミュータブルにする', '同じタグの上書きを防ぐ設定です。古いイメージは削除されません。'), ('S3 のライフサイクルルールで、イメージを期限切れにする', 'ECR のイメージは、利用者の S3 バケットには保存されません。')], '古いイメージの自動の削除は、ECR のライフサイクルポリシーで行います。'), ('大阪リージョンの ECS は、東京リージョンの ECR からイメージを取得している。東京リージョンの障害のときも、大阪で新しいタスクを起動できるようにしたい。どうするか。', [('ECR のクロスリージョンレプリケーションを設定し、大阪のリポジトリを参照する', '大阪リージョンの中だけで、イメージを取得できます。'), ('大阪の VPC から東京の ECR に、プライベートに接続する経路を用意する', '経路があっても、東京の ECR が停止すると取得できません。'), ('大阪の ECS の必要なタスク数を、東京と同じ数に増やす', '動いているタスクは増えますが、新しいタスクの起動には東京のイメージが必要です。'), ('東京の ECR のライフサイクルポリシーで、残す数を増やす', '東京に残るイメージが増えるだけで、大阪からの取得先は変わりません。')], '別のリージョンでも起動するイメージは、レプリケーションで複製しておきます。')]),

dict(skill='1.1.9',
 t='|予約された同時実行|で、決済の関数のスロットリングを防ぐ',
 wrong='全関数で同時実行の上限を共有する',
 right='関数ごとに同時実行を予約する',
 need='集計の急増に影響されずに、決済の関数を遅延なく実行したい',
 cmp='''
 u=users:お客様 | o=ecs:Amazon ECS／決済サービス | p-=lambda:AWS Lambda／決済の関数 & p2+=lambda:AWS Lambda／決済に 300 を予約
 . | q=sqs:Amazon SQS／集計のキュー | a-=lambda:AWS Lambda／集計が 950 を使用 & a2+=lambda:AWS Lambda／集計は 200 まで
 [box 同時実行の上限 1,000] p a p2 a2
 - u>o; o>p bad 429 エラー; q>a
 + u>o; o>p2; q>a2''',
 prob='月末の集計の関数が、アカウントの同時実行の上限 1,000 のうち 950 を使い、決済の関数が 30\xa0分間スロットリングされた',
 key='「ほかの関数の急増に影響されない」「追加の料金をかけない」→ 予約された同時実行を設定する',
 kw=('関数の起動の遅延をなくしたい', 'プロビジョニングされた同時実行', '同時実行の予約では防げない'),
 d='''場 イメージの管理は自動になりました。通販アカウントでは、決済会社との通信や売上の集計など、60 の Lambda 関数も動いています。
場 月末に集計の関数が急増すると、決済サービスから決済の関数への呼び出しが、TooManyRequestsException（429）で失敗しました。
し 同時実行の上限は、アカウントのリージョンごとに、既定で 1,000 です。予約した分を引いた残りを、予約していない関数が共有します。
し 予約された同時実行（予約済み同時実行）は、関数の専用の分を確保し、その関数の上限にもなります。追加の料金はかかりません。
ほ プロビジョニングされた同時実行は、実行環境を事前に初期化し、コールドスタートを防ぎます。待機している間も料金がかかります。
試 「不具合のある関数を、すぐに停止する」→ 予約された同時実行を 0 に設定します。''',
 fig=dict(title='Lambda の同時実行 1,000 を、|関数ごとに割り当てる|', g='''
 u=users:お客様 | o=ecs:Amazon ECS／決済サービス | p=lambda:AWS Lambda／決済の関数 | v=lambda:AWS Lambda／プロビジョニングされた同時実行 50 | s=autoscaling:Application Auto Scaling／使用率 70%
 . | q=sqs:Amazon SQS／集計のキュー | a=lambda:AWS Lambda／集計の関数 | . | w=cloudwatch:Amazon CloudWatch／Throttles
 . | e=eventbridge:Amazon EventBridge／そのほかのイベント | x=lambda:AWS Lambda／ほかの 58 の関数 | . | .
 [acct 通販アカウント（東京リージョンの同時実行の上限 1,000）] o q e p v s a w x [box 予約 300] p v [box 予約 200] a [box 予約なし 500] x
 u>o; o>p 1; p>v 2; s>v 3; q>a 4; a>w 5; e>x''', steps=['決済サービスが、決済会社と通信する関数を呼び出します。予約した 300 は、ほかの関数が使えません。', 'プロビジョニングされた同時実行で初期化した 50 の実行環境から使います。超えた分は、新しく作ります。', 'Application Auto Scaling が、使用率 70% を目標に、初期化済みの数を増減します。', '集計の関数は 200 が上限です。超えた分は SQS のキューで待ち、後で処理されます。', 'スロットリングの回数を、CloudWatch の Throttles メトリクスで、関数ごとに確認します。'], d='''し 予約した 300 と 200 を引いた 500 を、ほかの 58 の関数が共有します。予約していない分は、100 以上を残す必要があります。
し 1 つの関数の同時実行は、10 秒あたり 1,000 まで増えます。
ほ SQS のイベントソースマッピングの最大同時実行数（2〜1,000）を使うと、関数を予約せずに、キューごとの並列数を制限できます。
試 「予約した関数で、SQS のメッセージがデッドレターキューに移る」→ スロットリングが原因なら、最大同時実行数で受信の数を抑えます。
注 予約した分は、使っていないときも、ほかの関数では使えません。ConcurrentExecutions で実際の数を確認してから、予約する数を決めます。'''),
 code=dict(title='決済の関数に、|予約 300 と初期化済み 50 |を設定する', sec='AWS Lambda ・ 同時実行の設定', cap='決済の関数に 2 種類の同時実行を設定する、AWS\xa0SAM のテンプレート', lang='yaml', src='''PayFunction:
  Type: AWS::Serverless::Function
  Properties:
    Handler: pay.handler
    Runtime: python3.13
    CodeUri: src/
    ReservedConcurrentExecutions: 300
    AutoPublishAlias: live
    ProvisionedConcurrencyConfig:
      ProvisionedConcurrentExecutions: 50''', marks=[(7, 'ReservedConcurrentExecutions', '確保する数で、上限にもなります。追加の料金はかかりません。'), (8, 'AutoPublishAlias', 'デプロイのたびにバージョンを発行し、エイリアスを更新します。'), (10, 'ProvisionedConcurrentExecutions', '初期化しておく数です。待機している間も料金がかかります。')], d='''し プロビジョニングされた同時実行は、バージョンかエイリアスに設定します。$LATEST には設定できません。
し 呼び出す側は、エイリアス live の ARN を指定します。関数名だけを指定すると $LATEST が実行され、初期化済みの環境は使われません。
ほ SnapStart も、起動の時間を短くする機能です。1 つのバージョンで、プロビジョニングされた同時実行と併用することはできません。
注 予約を設定した関数では、プロビジョニングされた同時実行の数を、予約の数より大きくできません。'''),
 table=dict(title='Lambda の同時実行の設定を、|目的と料金|で選ぶ', cols=['設定', '目的', '追加の料金'], rows=[('予約された同時実行', 'ほかの関数の影響を防ぎ、上限も決める', 'なし'), ('プロビジョニングされた同時実行', '実行環境を初期化し、起動の遅延を防ぐ', '待機中もかかる'), ('SnapStart', 'スナップショットから起動し、初期化を短くする', 'ランタイムで異なる'), ('SQS の最大同時実行数', 'キューごとに、関数の並列数を制限する', 'なし'), ('アカウントの上限の引き上げ', '全関数で共有する上限を増やす', 'なし')], hi=0, d='''し アカウントの上限は、Service Quotas で引き上げを申請します。上限を増やしても、1 つの関数の急増が、ほかの関数に影響する問題は残ります。
ほ SnapStart は、関数のバージョンを発行したときに、初期化した状態を保存します。初期化に時間がかかる Java などの関数に向きます。
試 「関数の急増で、データベースの接続数を超える」→ 予約された同時実行を関数の上限にするか、RDS Proxy で接続を共有します。'''),
 quiz=[('同じアカウントの集計の関数が急増すると、決済の関数がスロットリングされる。決済に必要な同時実行は、最大 300 である。追加の料金をかけずに、決済の処理を守るには、どうするか。', [('決済の関数に、予約された同時実行 300 を設定する', '300 が決済の専用になります。設定に追加の料金はかかりません。'), ('決済の関数に、プロビジョニングされた同時実行 300 を設定する', '300 を確保できますが、待機している間も料金がかかります。'), ('決済の関数のメモリを増やし、1 回の処理の時間を短くする', '必要な同時実行は減りますが、集計が上限を使い切ると、決済は失敗します。'), ('決済の関数に、SnapStart を設定する', '起動の時間を短くする機能です。同時実行は確保されません。')], 'ほかの関数の影響を防ぐには、予約された同時実行を設定します。'), ('加盟店が毎朝 8 時に一斉に使う Java の関数で、8 時の直後だけ応答が遅い。スロットリングは起きていない。料金を抑えながら、この遅延をなくしたい。どうするか。', [('Application Auto Scaling のスケジュールで、8 時の前にプロビジョニングされた同時実行を増やす', '使う時間だけ実行環境を初期化しておき、コールドスタートを防ぎます。'), ('ピークの数に合わせて、予約された同時実行を設定する', '実行できる数は確保されますが、実行環境は初期化されません。'), ('ピークの数のプロビジョニングされた同時実行を、終日維持する', '遅延はなくなりますが、使わない時間も料金がかかります。'), ('プロビジョニングされた同時実行を、使用率のターゲット追跡だけで増減する', '使用率が上がってから増えるので、8 時の直後の急増に間に合いません。')], '時刻が決まった急増には、スケジュールでプロビジョニングされた同時実行を増やします。')]),

dict(skill='1.1.9',
 t='|1 タスクあたりのバックログ|で、ECS のタスク数を増減する',
 wrong='CPU 使用率だけでタスクを増減する',
 right='1 タスクあたりの待ち件数で増減する',
 need='CPU 使用率が低くてもキューの待ち時間を 5 分以内に保ち、依頼がなければ 0 タスクにしたい',
 cmp='''
 q=sqs:Amazon SQS／帳票のキュー | s=ecs:Amazon ECS／帳票のサービス | m-=cloudwatch:CloudWatch アラーム／CPU の目標 70%
 n+=cloudwatch:CloudWatch アラーム／1 タスク 100 件 | a=autoscaling:Application Auto Scaling／タスク数を変更 | .
 - q>s; s>m CPU 25%; m>a; a>s bad 増えない
 + q>s; q>n 待ち件数; n>a; a>s 120 タスク''',
 prob='帳票の作成は外部の応答待ちが長く、CPU\xa0使用率が 25% のままだったため、タスクが増えず、12,000 件の処理に 3 時間以上かかった',
 key='「キューの処理」「CPU 使用率は低いのに遅れる」→ 1 タスクあたりのバックログを目標にした、ターゲット追跡スケーリング',
 kw=('過去の負荷のパターンから予測し、ECS のタスクを先に増やしたい', '予測スケーリング（ECS サービス）', '時刻が決まっている増減は、スケジュールで設定する'),
 d='''場 予約された同時実行で、決済の関数のスロットリングはなくなりました。次は、受発注アカウントの帳票です。月初に、加盟店 2,000 店の帳票を ECS で作ります。
場 スケーリングの目標は、CPU 使用率 70% でした。しかし、外部の API の応答を待つ時間が長く、CPU は 25% のままでした。
し 目標の値は、許容する待ち時間を 1 件の処理時間で割った数です。300 秒 ÷ 3 秒 ＝ 100 件で、12,000 件なら 120 タスクになります。
し タスクが 0 の間は、0 で割ることになり、値を計算できません。待ち件数が 1 件以上になるとタスクを増やす、ステップスケーリングを追加します。
ほ 待ち件数そのものを目標にすると、必要以上にタスクが増えることがあります。必要な数は、1 件の処理時間でも変わるためです。
試 「EC2 の Auto Scaling グループで、SQS のキューを処理する」→ InService のインスタンス数で割り、1 台あたりのバックログを目標にします。''',
 fig=dict(title='|SQS の待ち件数|から、必要なタスク数を計算する', g='''
 p=lambda:AWS Lambda／帳票の依頼 | q=sqs:Amazon SQS／帳票のキュー | . | f=fargate:AWS Fargate／最初の 10 タスク
 . | w=cloudwatch:CloudWatch アラーム／待ち件数 ÷ タスク数 | s=ecs:Amazon ECS／帳票のサービス | t=spot:Fargate Spot／残りの 110 タスク
 . | . | a=autoscaling:Application Auto Scaling／目標 100 件 | .
 [acct 受発注アカウント] *
 p>q 1 12,000 件; q>s 受信; q>w 2 待ち件数; s>w dash タスク数; w>a 3; a>s 4 最大 120; s>f 5; s>t''', steps=['月初に、Lambda 関数が、加盟店の帳票の依頼をキューに入れます。待ち件数は 12,000 件です。', 'CloudWatch が、SQS の待ち件数を、Container Insights の実行中のタスク数で割ります。', '目標の 100 件を超えると、アラームが発生し、スケーリングポリシーを実行します。', 'Application Auto Scaling が、必要タスク数を最大 120 に増やします。待ち件数が減ると 0 に戻します。', '最初の 10 タスクは Fargate、残りは Fargate Spot で実行します。中断された依頼は、キューに戻ります。'], d='''し 配置の割合は、キャパシティープロバイダー戦略で決めます。`base` に先に配置するタスク数、`weight` に残りの割合を指定します。
し Fargate Spot は、中断の 2 分前に通知します。処理を終えてからメッセージを削除すると、中断されても依頼は失われません。
ほ 1 件が数秒で終わる処理は、Lambda のイベントソースマッピングでも実行できます。スケーリングポリシーは不要です。
試 「スケールインで、処理中のタスクを止めない」→ ECS のタスクスケールイン保護を使います。既定で 2 時間、最長 48 時間保護します。
注 6 時間使われなかったキューは、メトリクスの記録が最大 15 分遅れます。月初の依頼の前に、スケジュールされたスケーリングでタスクを増やします。'''),
 code=dict(title='|待ち件数 ÷ タスク数|を、ターゲット追跡の目標にする', sec='Application Auto Scaling ・ ターゲット追跡', cap='1 タスクあたりのバックログを 100 件に保つ、ターゲット追跡スケーリングポリシー', lang='json', src='''{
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
}''', marks=[(2, 'TargetValue', '許容する待ち時間 300 秒を、1 件の処理時間 3 秒で割った値です。'), (6, 'ApproximateNumberOfMessagesVisible', '受信できるメッセージの数です。処理中のメッセージは含みません。'), (14, 'm1 / m2', '待ち件数をタスク数で割り、1\xa0タスクあたりの値を求めます。')], d='''し `ReturnData` が false のメトリクスは計算の材料です。目標と比べるのは、式 `m1 / m2` の結果だけです。
し クールダウンは、前のスケーリングの効果を待つ時間です。ECS の既定は、増やすときも減らすときも 300 秒です。
ほ CPU 使用率とメモリ使用率は、式を書かずに、事前定義されたメトリクスで指定できます。
注 `RunningTaskCount` は、クラスターの Container Insights を有効にすると記録されます。無効のままでは値を計算できず、スケーリングしません。'''),
 table=dict(title='|負荷の種類|ごとに、スケーリングのメトリクスを選ぶ', cols=['負荷の種類', 'メトリクス', 'スケーリングの方法'], rows=[('Web の API', 'ALB の 1 ターゲットあたりのリクエスト数', 'ターゲット追跡スケーリング'), ('CPU を多く使う計算', 'CPU 使用率', 'ターゲット追跡スケーリング'), ('キューの処理', '1 タスクあたりのバックログ', 'ターゲット追跡とメトリクスの計算'), ('決まった時刻のバッチ', '時刻（cron 式）', 'スケジュールされたスケーリング'), ('毎日・毎週繰り返す増減', '過去のメトリクスからの予測', '予測スケーリング')], hi=2, d='''し 複数のポリシーを設定すると、増やすときも減らすときも、タスク数が最も多くなるポリシーに従います。
し 予測スケーリングは、既定では予測だけを行います。予測が合うことを確かめてから、スケーリングを有効にします。
ほ スケジュールされたスケーリングは、決めた時刻に、最小と最大のタスク数を変更します。負荷は確認しません。
試 「CPU 使用率の急な増加に、1 分より早く対応する」→ ECS の 20 秒ごとの高解像度メトリクスを使います。
注 ターゲット追跡とステップスケーリングを併用するときは、減らす設定をターゲット追跡だけにします。増減の繰り返しを防げます。'''),
 quiz=[('SQS のキューから画像を処理する ECS サービスがある。CPU 使用率は 20% だが、未処理のメッセージは増え続ける。1 件の処理は 4 秒で、10 分以内に処理を始めたい。どのスケーリングを設定するか。', [('1 タスクあたりのバックログを 150 件に保つ、ターゲット追跡スケーリング', '600 秒 ÷ 4 秒 ＝ 150 件です。待ち件数に比例して、タスクが増減します。'), ('CPU 使用率の目標を 40% に下げた、ターゲット追跡スケーリング', '使用率は 20% なので、目標を 40% に下げてもタスクは増えません。'), ('キューの待ち件数を 150 件に保つ、ターゲット追跡スケーリング', '1 件の処理時間を反映できず、必要以上にタスクが増えることがあります。実行中のタスク数で割った値を使います。'), ('1 ターゲットあたりのリクエスト数を 150 に保つ、ターゲット追跡スケーリング', 'ALB が受けるリクエストのメトリクスです。キューの待ち件数は反映されません。')], 'キューを処理するタスクは、待ち件数 ÷ 実行中のタスク数を目標にして増減します。'), ('ECS サービスを、最小 0 タスクと、1 タスクあたりのバックログのターゲット追跡で増減している。夜間に 0 タスクになった後、朝にメッセージが届いても、タスクが起動しない。原因はどれか。', [('実行中のタスク数が 0 で、1 タスクあたりのバックログを計算できない', '0 で割るデータポイントは破棄され、目標と比べる値がありません。待ち件数で増やすステップスケーリングを追加します。'), ('Application Auto Scaling が、ECS サービスの最小タスク数 0 に対応していない', 'ECS サービスの最小タスク数は、0 にできます。実際に、夜間は 0 になっています。'), ('スケールアウトのクールダウンが終わっていない', 'ECS の既定は 300 秒です。朝まで起動しない原因にはなりません。'), ('キューの可視性タイムアウトが、処理の時間より短い', '同じメッセージが重複して処理される原因です。タスクの起動には影響しません。')], '0 タスクから増やすときは、待ち件数のアラームとステップスケーリングを追加します。')]),

dict(skill='1.1.9',
 t='|Karpenter|で、Pod に合わせて EKS のノードを自動で増減する',
 wrong='Pod の数だけを自動で増やす',
 right='Karpenter でノードも増やす',
 need='Pod の増加に合わせてノードを自動で追加し、負荷が下がったら、余ったノードを減らしたい',
 cmp='''
 h=eks:HPA／20 → 60 Pod | p=ci-cube:配送の Pod／40 が Pending | n=ec2:Amazon EC2／既存のノード
 . | k+=eks:Karpenter／不足を検出 | w+=ec2:Amazon EC2／追加のノード
 - h>p; p>n bad 空きなし
 + h>p; p>n 20 Pod; p>k; k>w 1 分未満''',
 prob='HPA が Pod を 20 から 60 に増やしたが、ノードに空きがなく、40 の Pod が Pending のまま配置されなかった',
 key='「Pod が Pending のまま」「Pod に合うインスタンスタイプを自動で選ぶ」→ Karpenter（NodePool で条件と上限を設定）',
 kw=('ノードの AMI の更新も、AWS に管理させたい', 'EKS Auto Mode', '独自の AMI は使えない'),
 d='''場 帳票の ECS は、待ち件数に合わせて増減するようになりました。一方、加工会社の配送クラスターは独自の AMI を使うため、ノードを自社で管理しています。
場 年末に注文が増え、HPA が Pod を増やしましたが、ノードの追加は手作業でした。40 の Pod は、ノードが増えるまで動きませんでした。
し HPA が変えるのは、Pod の数だけです。ノードの CPU とメモリに空きがないと、Kubernetes のスケジューラーは Pod を Pending のまま残します。
し Karpenter は、Pending の Pod のリクエスト（CPU・メモリ）と配置の条件を読み、合う EC2 インスタンスを 1 分未満で起動します。
ほ Cluster Autoscaler は、Auto Scaling グループの台数を変えます。インスタンスタイプは、ノードグループごとに先に決めます。
試 「ノードグループの種類が増え、管理の負担が大きい」→ Karpenter の NodePool で、複数のインスタンスタイプをまとめて指定します。''',
 fig=dict(title='HPA が Pod を、|Karpenter がノードを|増やす', g='''
 m=ci-tool:Metrics Server／CPU 使用率 | h=eks:HPA／20 → 60 Pod | p=ci-cube:配送の Pod／40 が Pending | n=ec2:Amazon EC2／オンデマンドのノード
 . | d=ci-doc:NodePool／ノードの条件と上限 | k=eks:Karpenter／ノードの起動と統合 | t=ec2:Amazon EC2／スポットのノード
 . | . | q=sqs:Amazon SQS／中断のキュー | v=eventbridge:Amazon EventBridge／中断の通知
 [acct 加工会社アカウント] * [box 配送クラスター（Amazon EKS）] m h p d k n t
 m>h 1; h>p 2; p>k 3; d>k dash; k>n 4; k>t; t>v 5; v>q; q>k''', steps=['Metrics Server が、Pod の CPU 使用率を収集し、HPA に渡します。', 'HPA が、目標の使用率に合わせて、Pod を 20 から 60 に増やします。', 'ノードに空きがなく、Pending になった 40 の Pod を、Karpenter が見つけます。', 'Karpenter が、NodePool の条件と Pod に合うインスタンスタイプを選び、EC2 のノードを起動します。', 'スポットの中断は、EventBridge が SQS に送ります。Karpenter が読み取り、代わりのノードを起動します。'], d='''し Karpenter のコントローラーは、Fargate か、少数のノードのノードグループで動かします。Karpenter が起動したノードでは動かしません。
し スポットの中断は、2 分前に通知されます。Karpenter は、中断されるノードに新しい Pod が配置されないようにし、動作中の Pod を退避させます。
ほ EKS Auto Mode では、Karpenter の導入と更新も AWS が行います。配送クラスターは、独自の AMI を使うため選べません。
試 「HPA の現在の値が unknown と表示される」→ Metrics Server がないか、Pod に CPU のリクエストが設定されていません。
注 Karpenter の導入・更新・可用性の確保は、利用者の責任です。AWS の SLA はありません。'''),
 code=dict(title='NodePool で、|ノードの条件と上限|を定義する', sec='Karpenter ・ NodePool', cap='スポットを優先し、CPU の合計を 400 に制限する NodePool のマニフェスト', lang='yaml', src='''apiVersion: karpenter.sh/v1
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
  limits: { cpu: "400" }
  disruption: { consolidationPolicy: WhenEmptyOrUnderutilized,
                consolidateAfter: 1m }''', marks=[(10, 'capacity-type', 'スポットを優先し、確保できないときはオンデマンドを起動します。'), (14, 'limits', 'この NodePool の CPU の合計の上限です。ノードの増えすぎを防ぎます。'), (15, 'consolidationPolicy', '使用率の低いノードの Pod を移し、余ったノードを終了します。')], d='''し EC2NodeClass には、AMI・サブネット・セキュリティグループ・IAM ロールを書きます。独自の AMI は、`amiSelectorTerms` で指定します。
し `limits` に達すると、新しいノードを起動しません。Pod は Pending のまま残るので、CPU の合計を監視します。
ほ `consolidationPolicy` を `WhenEmpty` にすると、Pod のないノードだけを終了します。動作中の Pod を移したくない場合に選びます。
注 統合などで同時に入れ替えるノードは、既定で全体の 10% までです。`budgets` で、数と時間帯を変更できます。'''),
 table=dict(title='|Pod とノード|のスケーリングの機能を使い分ける', cols=['機能', '増減する対象', '特徴'], rows=[('HPA', 'Pod の数', 'CPU 使用率などのメトリクスを、目標の値に保つ'), ('VPA', 'Pod の CPU・メモリのリクエスト', '実際の使用量に合わせて、Pod のサイズを変える'), ('Cluster Autoscaler', 'Auto Scaling グループの台数', 'インスタンスタイプは、ノードグループごとに決める'), ('Karpenter', 'EC2 のノード', 'Pod に合うインスタンスを選び、直接起動する'), ('EKS Auto Mode', 'EC2 のノード', 'AMI の選択とノードの更新も、AWS が行う')], hi=3, d='''し VPA は、Pod の CPU とメモリのリクエストを変更します。同じ CPU 使用率を使う HPA とは、組み合わせません。
ほ Fargate の Pod は、1 つずつ専用の環境で動きます。ノードのスケーリングは不要ですが、DaemonSet と GPU は使えません。
試 「SQS の待ち件数で、Pod の数を増減する」→ HPA だけでは SQS の値を読めません。KEDA（オープンソース）などを追加します。
注 HPA の CPU 使用率は、Pod のリクエストに対する割合です。リクエストが大きすぎると、使用率が低くなり、Pod が増えません。'''),
 quiz=[('EKS クラスターで HPA が Pod を増やしたが、多くが Pending のままで、イベントには「Insufficient cpu」と表示される。Pod のサイズはさまざまである。ノードグループを増やさずに、Pod に合うインスタンスタイプを自動で選びたい。どうするか。', [('Karpenter をインストールし、NodePool で条件と上限を設定する', '配置できない Pod に合うインスタンスタイプを選び、EC2 を直接起動します。'), ('Cluster Autoscaler をインストールし、ノードグループの最大の台数を増やす', 'ノードは増えますが、インスタンスタイプは、ノードグループごとに決めた種類だけです。'), ('HPA の最大の Pod 数を増やす', 'ノードの空きは増えません。配置できない Pod が、さらに増えます。'), ('VPA で、Pod の CPU とメモリのリクエストを調整する', 'Pod のサイズを変える機能です。ノードの数は増えません。')], 'Pod は HPA、ノードは Karpenter が増減します。'), ('Karpenter の NodePool に、WhenEmptyOrUnderutilized を設定した。負荷が下がっても、使用率の低いノードが残り、イベントに「Unconsolidatable」と表示される。原因はどれか。', [('Pod Disruption Budget が、Pod の退避を許可していない', '退避できない Pod があるノードは、統合の対象になりません。'), ('Metrics Server が停止している', 'HPA が使うメトリクスの供給元です。Karpenter は、Pod のリクエストで判断します。'), ('HPA の目標の CPU 使用率が高い', '目標が高いほど、Pod の数は少なくなります。ノードが残る原因にはなりません。'), ('consolidateAfter を 1 分に設定している', 'Pod の増減が 1 分間なければ統合を始める設定です。ノードが残り続ける原因にはなりません。')], 'ノードが減らないときは、Pod Disruption Budget と do-not-disrupt のアノテーションを確認します。')]),

dict(skill='1.1.10',
 t='|IngressGroup|で、EKS の ALB 12 台を 1 台に集約する',
 wrong='Ingress ごとに ALB を作る',
 right='Ingress 12 件で ALB を共有する',
 need='EKS の 12 サービスを HTTPS で公開し、ALB のコストと証明書の管理を減らしたい',
 cmp='''
 . | c=eks:AWS Load Balancer Controller | i-=ci-doc:Ingress（12 件）／個別の設定 & j+=ci-doc:Ingress（12 件）／同じ group.name
 u=users:お客様・加盟店 | x-=alb:Application Load Balancer／12 台 & y+=alb:Application Load Balancer／共有の 1 台 | p=ci-cube:12 サービスの Pod
 - i>c; c>x bad 12 台を作成; u>x; x>p
 + j>c; c>y ルールを登録; u>y; y>p''',
 prob='Ingress を作るたびに ALB が増えて 12 台になり、12 台分の料金と、12 か所の証明書の設定が必要だった',
 key='「EKS の複数のサービスを、1 台の ALB で公開」→ AWS Load Balancer Controller の IngressGroup（group.name）',
 kw=('EKS のサービスを、固定 IP アドレスの TCP で公開したい', 'type: LoadBalancer の Service（NLB）', 'Elastic IP は、アノテーションで指定する'),
 d='''場 配送クラスターは、Pod もノードも自動で増減するようになりました。次は、12 のサービスを公開する ALB のコストです。
場 サービスを担当するチームが、それぞれ Ingress を作ります。追跡画面・宛名ラベル・帳票などの 12 件に、ALB も 12 台ありました。
し AWS Load Balancer Controller は、Ingress を監視し、内容に合わせて ALB とリスナールールを作ります。既定では、Ingress ごとに ALB を 1 台作ります。
し `group.name` が同じ Ingress は、1 台の ALB を共有します。Ingress は、サービスごとに分けたまま管理できます。
ほ サービスごとに type: LoadBalancer の Service を使うと、NLB がサービスの数だけ作られます。台数は減りません。
試 「ほかのチームの Ingress に、自分のパスのルールを上書きされた」→ IngressGroup の共有を、信頼できるチームに限定します。''',
 fig=dict(title='12 件の Ingress を、|1 台の ALB のルール|に変換する', g='''
 . | i=ci-doc:Ingress（12 件）／同じ group.name | c=eks:AWS Load Balancer Controller／ルールを登録 | p=ci-cube:追跡画面の Pod／/tracking
 u=users:お客様・加盟店 | . | a=alb:Application Load Balancer／共有の 1 台 | q=ci-cube:宛名ラベルの Pod／/labels
 . | . | m=acm:AWS Certificate Manager／TLS 証明書 | r=ci-cube:帳票の Pod／/reports
 [acct 加工会社アカウント] * -u
 i>c 1; c>a 2; u>a 3 HTTPS; m>a dash; a>q 4; a>p; a>r''', steps=['各チームが、自分の Ingress のアノテーションに、同じ値の group.name を設定します。', 'AWS Load Balancer Controller が、12 件の内容を、1 台の ALB のリスナールールにまとめます。', '共有の ALB が HTTPS のリクエストを受け、ACM の証明書で TLS を終端します。', 'ALB がパスで振り分け、Pod の IP アドレスに直接送ります。ノードのポートは経由しません。'], d='''し ルールは、`group.order` の小さい順に評価されます。−1,000〜1,000 の整数で、既定は 0 です。範囲の狭いパスを先に評価させます。
し 証明書の ARN を書かないときは、Ingress のホスト名に合う ACM の証明書を、自動で検出します。
ほ EKS Auto Mode では、アノテーションの `group.name` を使えません。IngressClassParams に、グループの名前を書きます。
試 「EKS の Pod に、固定 IP アドレスとパスでの振り分けの両方が必要」→ `enable-frontend-nlb` のアノテーションで、ALB の前に NLB を作ります。
注 `scheme` のように 1 つしか選べない設定が Ingress の間で食い違うと、グループ全体の更新が止まります。'''),
 code=dict(title='アノテーションの |group.name| で、ALB を共有する', sec='Kubernetes ・ Ingress のアノテーション', cap='共有の ALB と /tracking のルールを設定する Ingress のマニフェスト', lang='yaml', src='''metadata:
  name: tracking
  annotations:
    alb.ingress.kubernetes.io/group.name: delivery
    alb.ingress.kubernetes.io/scheme: internet-facing
    alb.ingress.kubernetes.io/target-type: ip
spec:
  ingressClassName: alb
  rules:
    - http:
        paths:
          - path: /tracking
            pathType: Prefix
            backend:
              service: { name: tracking, port: { number: 80 } }''', marks=[(4, 'group.name', '同じ値の Ingress が、1 台の ALB を共有します。'), (6, 'target-type: ip', 'Pod の IP アドレスに送ります。既定の instance は、ノードのポートを経由します。'), (8, 'ingressClassName', 'この Ingress を、AWS Load Balancer Controller の対象にします。')], d='''し `scheme` の既定は internal です。インターネットに公開するときは、internet-facing を指定します。
し `certificate-arn` を指定すると、リスナーの既定は HTTPS の 443 番です。HTTP から HTTPS へのリダイレクトは、`ssl-redirect` で設定します。
ほ `group.name` を付けない Ingress は、1 件ごとに別のグループになり、ALB も別に作られます。
注 作成した ALB の `scheme` は変更できません。アノテーションの値を変えると、コントローラーが新しい ALB を作り、DNS 名も変わります。'''),
 table=dict(title='|Kubernetes のリソース|で、作られるロードバランサーが決まる', cols=['Kubernetes のリソース', 'ロードバランサー', '向く場面'], rows=[('Ingress', 'ALB', 'HTTP・HTTPS を、ホスト名とパスで振り分ける'), ('Service（type: LoadBalancer）', 'NLB', 'TCP・UDP を、固定 IP アドレスで受ける'), ('Gateway API の HTTPRoute', 'ALB', '基盤と開発のチームで、設定を分担する'), ('Gateway API の TCPRoute', 'NLB', 'TCP の経路を、Gateway API で管理する'), ('TargetGroupBinding', '作らない', 'IaC で作った既存のロードバランサーを使う')], hi=0, d='''し Gateway API では、基盤のチームが Gateway を、開発のチームが HTTPRoute を管理します。Ingress の後継の標準です。
し TargetGroupBinding は、Pod を既存のターゲットグループに登録します。ALB や NLB は、CloudFormation などで管理します。
ほ EKS Auto Mode では、ロードバランサーの管理も組み込まれています。コントローラーをインストールする必要はありません。
試 「CloudFormation で作った ALB のターゲットを、Pod の増減に合わせて更新する」→ TargetGroupBinding を使います。
注 AWS Load Balancer Controller をインストールしていないと、type: LoadBalancer の Service は、旧世代の Classic Load Balancer を作ります。'''),
 quiz=[('EKS で、12 のチームがそれぞれの Ingress を管理している。AWS Load Balancer Controller が ALB を 12 台作り、コストが増えた。チームが自分の Ingress を管理する体制は変えずに、ALB の台数を減らしたい。どうするか。', [('すべての Ingress に、同じ値の group.name のアノテーションを付ける', 'Ingress は分けたまま、1 台の ALB のリスナールールに集約されます。'), ('各サービスを、type: LoadBalancer の Service に変更する', 'サービスごとに NLB が作られます。ロードバランサーの台数は減りません。'), ('12 件の Ingress を 1 件に統合し、基盤のチームが管理する', 'ALB は 1 台になりますが、チームが自分の Ingress を管理する体制が変わります。'), ('CloudFront を作り、12 台の ALB をオリジンに登録する', 'ドメイン名は 1 つにまとまりますが、ALB は 12 台のまま残ります。')], '同じ group.name の Ingress は、1 台の ALB を共有します。'), ('EKS の Pod を Fargate で実行し、Ingress で ALB を作った。ALB はできたが、ターゲットグループに Pod が 1 つも登録されない。Ingress に、target-type のアノテーションは書いていない。どう直すか。', [('target-type を ip に設定する', '既定の instance は、EC2 のノードを登録します。Fargate の Pod には、ip が必要です。'), ('scheme を internet-facing に設定する', 'インターネットに公開するかを決める設定です。ターゲットの登録は変わりません。'), ('ヘルスチェックのパスを、Pod が応答するパスに変更する', '登録済みのターゲットを確認する設定です。登録されない原因ではありません。'), ('サブネットに、kubernetes.io/role/elb のタグを付ける', 'ALB を作るサブネットを検出するためのタグです。ALB は、すでに作られています。')], 'Fargate の Pod は、target-type を ip にして ALB に登録します。')]),

dict(skill='1.1.10',
 t='|ALB・NLB・API Gateway|を、通信の要件で使い分ける',
 wrong='すべての通信を ALB で受ける',
 right='NLB と API Gateway を使い分ける',
 need='固定 IP の TCP 通信と、会社ごとに回数を制限する API を、それぞれ公開したい',
 cmp='''
 w=device:倉庫の端末／TCP 9100 | x-=alb:Application Load Balancer／HTTP だけに対応 & n+=nlb:Network Load Balancer／Elastic IP | . | s=ecs:Amazon ECS／倉庫サービス
 d=ci-code:外部のアプリ／API を利用 | g+=apigw:Amazon API Gateway／使用量プラン | a=alb:Application Load Balancer／公開 API の振り分け | p=ecs:Amazon ECS／公開 API
 [cloud] x n g a s p
 - w>x x; x>s; d>a bad 上限なし; a>p
 + w>n; n>s; d>g; g>a; a>p''',
 prob='倉庫の端末は、TCP の 9100\xa0番ポートで、固定 IP アドレスに接続する。HTTP 用の ALB では、どちらの条件も満たせなかった',
 key='「固定 IP アドレス」「TCP・UDP」→ NLB と Elastic IP、「API キー」「1 日の回数の上限」→ API Gateway の使用量プラン',
 kw=('固定 IP アドレスで受け、URL のパスでも振り分けたい', 'NLB のターゲットに ALB を登録する', 'ALB には Elastic IP を割り当てられない'),
 d='''場 加工会社の ALB は 1 台になりました。同じころ、受発注アカウントに、ALB だけでは満たせない要件が 2 つ届きました。
場 倉庫のファイアウォールは、登録した IP アドレスへの接続だけを許可します。外部の開発者の API は、会社ごとに 1 日 1 万回までに制限します。
し NLB は、AZ ごとに固定の IP アドレスを 1 つ持ち、Elastic IP も割り当てられます。TCP・UDP・TLS の通信を転送します。
し API Gateway の使用量プランは、API キーごとに、毎秒のリクエスト数と、1 日・1 週・1 か月の回数を制限します。
ほ AWS Global Accelerator も、2 つの固定 IP アドレスを使えます。世界中の利用者を、近いリージョンに送る場合に選びます。
試 「約 6 分間通信がない端末の TCP 接続が切れる」→ NLB のアイドルタイムアウト（既定 350 秒）を、最長 6,000 秒まで延ばします。''',
 fig=dict(title='TCP は |NLB|、画面は |ALB|、外部 API は |API Gateway| で受ける', g='''
 w=device:倉庫の端末／TCP 9100 | . | n=nlb:Network Load Balancer／Elastic IP | s=ecs:Amazon ECS／倉庫サービス
 u=users:加盟店の画面／HTTPS | . | a=alb:Application Load Balancer／パスで振り分け | r=ecs:Amazon ECS／受発注サービス
 d=ci-code:外部のアプリ／API キー | g=apigw:Amazon API Gateway／使用量プラン | b=alb:Application Load Balancer／内部 ALB | p=ecs:Amazon ECS／公開 API
 [cloud] n a g b s r p [acct 受発注アカウント] n a g b s r p [vpc 受発注の VPC] n a b s r p
 w>n 1; n>s; u>a 2; a>r; d>g 3; g>b 4 VPC リンク; b>p''', steps=['倉庫の端末は、NLB の Elastic IP に TCP で接続します。NLB が、倉庫サービスに転送します。', '加盟店の画面の HTTPS は、ALB がホスト名とパスで振り分けます。', '外部のアプリのリクエストは、API Gateway が API キーで会社を識別し、使用量プランの上限を適用します。', 'API Gateway は、VPC リンクで内部 ALB に接続します。公開 API の ECS は、インターネットに公開しません。'], d='''し ALB に直接接続するには、VPC リンク V2 を使います。以前の REST API 用の VPC リンクは、同じアカウントの NLB だけに接続できます。
し IP アドレスで登録したターゲットでは、NLB の TCP のクライアント IP の保持は、既定で無効です。端末の IP アドレスを記録するときに有効にします。
ほ AWS PrivateLink で別の VPC に公開するサービスも、NLB の後ろに置きます。ALB は、エンドポイントサービスに直接登録できません。
注 NLB のクロスゾーン負荷分散は、既定で無効です。AZ ごとにタスク数が違うと、1 タスクあたりの負荷が偏ります。'''),
 code=dict(title='|使用量プラン|で、会社ごとの速度と回数を制限する', sec='Amazon API Gateway ・ 使用量プラン', cap='毎秒 20 リクエスト・1 日 1 万回の使用量プランを作り、API キーを関連付ける AWS CLI', lang='bash', src='''aws apigateway create-usage-plan \\
  --name partner-basic \\
  --throttle rateLimit=20,burstLimit=40 \\
  --quota limit=10000,period=DAY \\
  --api-stages apiId=a1b2c3,stage=prod

aws apigateway create-usage-plan-key \\
  --usage-plan-id "$PLAN_ID" \\
  --key-id "$PARTNER_KEY_ID" --key-type API_KEY''', marks=[(3, '--throttle', '毎秒 20 リクエストまでです。短い時間の集中は、40 まで受け付けます。'), (4, '--quota', '1 日の合計の上限です。週（WEEK）と月（MONTH）も選べます。'), (7, 'create-usage-plan-key', '会社ごとの API キーを、使用量プランに関連付けます。')], d='''し 使用量プランは、API キーを必須にしたメソッドだけに適用されます。API キーは、`x-api-key` ヘッダーで送ります。
し 上限を超えたリクエストには、API Gateway が 429 を返します。バックエンドには届きません。
ほ AWS WAF のレートベースのルールは、1〜10 分の間のリクエスト数で判定します。1 日の回数の管理には、使用量プランを使います。
注 API キーは識別に使い、認証には使いません。認証と認可は、Amazon Cognito・IAM・Lambda オーソライザーで行います。
注 使用量プランの上限は厳密ではなく、超えることがあります。課金の計算や不正なアクセスの遮断には使いません。'''),
 table=dict(title='|通信の要件|で、ロードバランサーと API を選ぶ', cols=['構成', '対応する通信', '選ぶ要件'], rows=[('ALB', 'HTTP・HTTPS・gRPC', 'ホスト名とパスでの振り分け、サインイン'), ('NLB', 'TCP・UDP・TLS', '固定 IP アドレス、低レイテンシー、PrivateLink'), ('NLB のターゲットに ALB', 'HTTP・HTTPS', '固定 IP アドレスと、パスでの振り分けの両方'), ('API Gateway の REST API', 'HTTPS', '使用量プラン、リクエスト検証、キャッシュ'), ('API Gateway の HTTP API', 'HTTPS', '低いコスト（使用量プランはない）')], hi=1, d='''し ALB は、Amazon Cognito や OIDC の ID プロバイダーと連携し、転送の前に利用者を認証できます。
し ALB のアイドルタイムアウトは、既定で 60 秒です。1〜4,000 秒の範囲で変更できます。
ほ Gateway Load Balancer は、ファイアウォールなどの仮想アプライアンスに、すべての IP パケットを送ります。
試 「利用者との双方向の通信」→ API Gateway の WebSocket API か ALB です。どちらも WebSocket に対応します。'''),
 quiz=[('取引先のファイアウォールは、固定の IP アドレスへの接続だけを許可する。公開するアプリは HTTPS で、URL のパスごとに、別の ECS サービスに振り分ける。運用の負担を最も小さくするには、どうするか。', [('Elastic IP を割り当てた NLB のターゲットに、ALB を登録する', 'NLB の固定 IP アドレスと、ALB のパスでの振り分けを両立できます。'), ('ALB に、Elastic IP を割り当てる', 'ALB には、Elastic IP を割り当てられません。IP アドレスは変わることがあります。'), ('NLB のリスナーで、パスごとにターゲットグループを選ぶ', 'NLB は、TCP などの接続を転送します。URL のパスでは振り分けられません。'), ('EC2 に Elastic IP を割り当て、リバースプロキシを動かす', '要件は満たせますが、サーバーの更新と冗長化の作業が必要です。')], '固定 IP アドレスとパスでの振り分けの両方が必要なら、NLB の後ろに ALB を置きます。'), ('外部の開発者に API を公開する。会社ごとに 1 日の回数を制限し、リクエストの形式も、バックエンドに届く前に検証したい。バックエンドは、プライベートサブネットの ECS である。どうするか。', [('API Gateway の REST API に使用量プランとリクエスト検証を設定し、VPC リンクで接続する', '回数の制限と形式の検証を API Gateway で行い、ECS を公開せずに接続できます。'), ('API Gateway の HTTP API を使い、VPC リンクで接続する', 'プライベートの ECS に接続できますが、使用量プランとリクエスト検証がありません。'), ('ALB で公開し、AWS WAF のレートベースのルールを設定する', '数分間のリクエスト数で判定する機能です。会社ごとの 1 日の回数は制限できません。'), ('CloudFront で公開し、会社ごとに署名付き URL を発行する', '利用できる期限や IP アドレスを制限する機能です。回数は制限できません。')], '使用量プランとリクエスト検証が必要なら、API Gateway の REST API を選びます。')]),

dict(skill='1.1.11',
 t='|CloudFront Functions|で、URL をエッジでリダイレクトする',
 wrong='東京の ECS でリダイレクトする',
 right='エッジの関数でリダイレクトする',
 need='世界中からのリクエストの URL を、1 ミリ秒未満の処理で書き換え・リダイレクトしたい',
 cmp='''
 u=users:海外のお客様 | c-=cloudfront:Amazon CloudFront／そのまま転送 & f+=cloudfront:CloudFront Functions／新しい URL を返す | a=alb:Application Load Balancer／東京
 . | k+=cloudfront:CloudFront KeyValueStore／新旧の URL | e-=ecs:Amazon ECS／301 を返す & e2+=ecs:Amazon ECS／商品ページ
 - u>c; c>a bad 200 ミリ秒; a>e bad
 + u>f both 301; f>k; f>a ほかの URL; a>e2''',
 prob='商品ページの URL を変更したため、海外からの古い URL のリクエストも東京の ECS まで往復し、301 を返すだけで約 200 ミリ秒かかった',
 key='「URL・ヘッダーの変更」「1 ミリ秒未満」「毎秒数百万のリクエスト」→ CloudFront Functions（ビューワーリクエスト）',
 kw=('関数を再デプロイせずに、リダイレクト先を更新したい', 'CloudFront KeyValueStore', '関数から、キーと値を読み取れる'),
 d='''場 倉庫・加盟店・外部の開発者の通信は、要件ごとに分かれました。次は、海外からの注文が増えている通販サイトです。
場 商品ページの URL を国ごとに変えたため、古い URL のリクエストは、東京の ECS がリダイレクトします。セールの最大時は、毎秒 5 万件です。
し 関数をビューワーリクエストに関連付けると、キャッシュを確認する前に実行します。関数が応答を返すと、キャッシュもオリジンも使いません。
し 処理の時間は 1 ミリ秒未満で、実行環境の数を設定しなくても、毎秒数百万のリクエストに対応します。
ほ ALB のリスナールールでもリダイレクトできます。ただし、リクエストが東京まで届くので、海外からの往復の時間は変わりません。
試 「すべてのレスポンスに、セキュリティヘッダーを追加する」→ コードの不要な、CloudFront のレスポンスヘッダーポリシーを使います。''',
 fig=dict(title='|ビューワーリクエスト|で、古い URL に 301 を返す', g='''
 u=users:海外のお客様／/item/123 | f=cloudfront:CloudFront Functions／ビューワーリクエスト | c=cloudfront:Amazon CloudFront／キャッシュ | a=alb:Application Load Balancer／通販サイト | e=ecs:Amazon ECS／商品ページ
 . | k=cloudfront:CloudFront KeyValueStore／新旧の URL の対応表 | . | . | .
 [acct 通販アカウント] f c k a e [box エッジロケーション] f c k [region 東京リージョン] a e
 u>f 1 both; f>k 2 both; f>c 3; c>a 4; a>e''', steps=['最寄りのエッジロケーションにリクエストが届くと、関数を実行します。', '関数が、KeyValueStore から新しい URL を読み取ります。見つかれば、お客様に 301 を返します。', '対応表にない URL は、そのまま進み、CloudFront がキャッシュを確認します。', 'キャッシュにないリクエストだけが、東京の ALB と ECS に届きます。'], d='''し 関数は JavaScript（ランタイム 2.0）で書き、サイズは 10 KB までです。KeyValueStore には、S3 の JSON ファイルから、値をまとめて取り込めます。
し KeyValueStore の値を更新すると、関数を再デプロイせずに、世界中のエッジロケーションに反映されます。
ほ 関数の `cf.fetch()` でも、登録したオリジンから値を読めます。1 回の実行で 1 回・1 秒までなので、更新の少ない対応表は KeyValueStore に置きます。
試 「お客様の国に合わせて URL を変える」→ `CloudFront-Viewer-Country` ヘッダーをキャッシュポリシーに加え、関数で読みます。
注 301 は、ブラウザがリダイレクト先を記憶します。一時的に変えるときは、302 を返します。'''),
 code=dict(title='|KeyValueStore|から、リダイレクト先を読み取る', sec='CloudFront Functions ・ JavaScript', cap='古い商品の URL を KeyValueStore で調べ、301 でリダイレクトする CloudFront Functions の関数', lang='js', src='''import cf from "cloudfront";
const kvs = cf.kvs();

async function handler(event) {
  const req = event.request;
  try {
    const to = await kvs.get(req.uri);
    return { statusCode: 301,
             headers: { location: { value: to } } };
  } catch (e) {
    return req;   // 対応表にない URL
  }
}''', marks=[(2, 'cf.kvs()', '関数に関連付けた KeyValueStore を使います。'), (8, 'statusCode: 301', '応答を返すと、キャッシュの確認も、オリジンへの転送も行いません。'), (11, 'return req', 'リクエストを返すと、CloudFront がキャッシュの確認に進みます。')], d='''し `kvs.get()` は、キーがないと例外になります。`catch` でリクエストを返し、通常の処理を続けます。
し KeyValueStore は、ランタイム 2.0 の関数だけで使えます。関数の設定で、KeyValueStore の ARN を関連付けます。
ほ URL の書き換えでは、応答を返さず、`req.uri` を変更してリクエストを返します。お客様の画面の URL は変わりません。
注 例外を処理しないと、お客様にエラーが返ります。関連付ける前に、テストの機能で応答と実行時間を確認します。'''),
 table=dict(title='|CloudFront Functions と Lambda@Edge|を使い分ける', cols=['比較する点', 'CloudFront Functions', 'Lambda@Edge'], rows=[('言語', 'JavaScript', 'Node.js・Python'), ('実行するイベント', 'ビューワーのリクエスト・レスポンス', 'ビューワーとオリジンのリクエスト・レスポンス'), ('処理の時間と規模', '1 ミリ秒未満・毎秒数百万のリクエスト', '最長 30 秒・リージョンごとに毎秒 1 万'), ('外部への通信', '登録したオリジンに 1\xa0回・1\xa0秒まで', '任意の宛先'), ('リクエストの本文', '読めない', '読める（Include Body を有効にする）')], hi=2, d='''し どちらの関数も、キャッシュ動作（パスのパターン）ごとに関連付けます。同じイベントに関連付けられる関数は 1 つです。
し CloudFront が追加する、国や端末の種類のヘッダーは、CloudFront Functions で読めます。Lambda@Edge では、オリジン側のイベントだけで読めます。
ほ ヘッダーの追加や CORS の設定だけなら、レスポンスヘッダーポリシーで足ります。関数の料金はかかりません。
試 「トークンの署名を検証し、無効なら拒否する」→ 共有キー（HMAC）の JWT なら、CloudFront Functions で検証できます。'''),
 quiz=[('世界中に配信するサイトで、国を示すヘッダーに応じて、URL の先頭に言語コードを付ける。ピークは毎秒 80 万リクエストで、処理は文字列の変更だけである。レイテンシーとコストを最も小さくするには、どうするか。', [('CloudFront Functions を、ビューワーリクエストに関連付ける', '軽い変更を、エッジロケーションで 1 ミリ秒未満で実行できます。'), ('Lambda@Edge を、ビューワーリクエストに関連付ける', 'ビューワーリクエストの Lambda@Edge では、国を示すヘッダーを読めません。コストも高くなります。'), ('Lambda@Edge を、オリジンリクエストに関連付ける', 'キャッシュを確認した後に実行されます。言語ごとの URL で、キャッシュを分けられません。'), ('ALB のリスナールールで、国ごとの URL にリダイレクトする', 'リクエストが、オリジンのリージョンまで往復します。')], 'URL とヘッダーの軽い変更は、CloudFront Functions で行います。'), ('CloudFront Functions で、リクエストの本文にある注文番号を読み、送り先のパスを変えようとした。しかし、関数から本文を取得できない。どうするか。', [('Lambda@Edge に移し、Include Body を有効にする', 'CloudFront Functions は、本文を読めません。Lambda@Edge は、設定を有効にすると本文を受け取れます。'), ('関数に、CloudFront KeyValueStore を関連付ける', '事前に登録した値を読む機能です。リクエストの本文は保存されません。'), ('関数を、JavaScript ランタイム 2.0 に変更する', 'KeyValueStore や非同期の処理を使えますが、本文は読めません。'), ('オリジンリクエストポリシーで、すべてのヘッダーを転送する', 'オリジンに送るヘッダーなどを決める設定です。関数に本文は渡りません。')], 'リクエストの本文を使う処理は、Lambda@Edge で行います。')]),

dict(skill='1.1.11',
 t='|Lambda@Edge|で、在庫のある地域のオリジンを選ぶ',
 wrong='CloudFront Functions で在庫を確認',
 right='Lambda@Edge で在庫を確認',
 need='キャッシュにないリクエストだけ、外部の在庫 API を確認し、送り先のオリジンを選びたい',
 cmp='''
 u=users:お客様 | c=cloudfront:Amazon CloudFront／通販サイト | f-=cloudfront:CloudFront Functions／すべてのリクエスト & l+=lambda:Lambda@Edge／キャッシュにないとき | o=alb:Application Load Balancer／在庫のある地域
 . | . | x=server:在庫 API／外部の会社 | .
 [cloud] c f l o
 - u>c; c>f; f>x bad 1 秒で失敗; f>o
 + u>c; c>l; l>x both 最長 30 秒; l>o''',
 prob='在庫 API をオリジンに登録し、CloudFront Functions から呼び出したが、応答が 1 秒を超えるとタイムアウトし、お客様に 503 が返った',
 key='「外部の API に問い合わせる」「キャッシュにないときだけ実行」→ Lambda@Edge（オリジンリクエスト）',
 kw=('オリジンが 5xx を返したら、別のリージョンに切り替えたい', 'CloudFront のオリジングループ', '関数を書かずに、フェイルオーバーできる'),
 d='''場 古い URL のリダイレクトは、エッジで終わるようになりました。次は、シンガポールからも発送する商品のページです。
場 在庫と配送日は、商品を発送する地域のオリジンが返します。地域は、物流の委託先の在庫 API で確認しますが、CloudFront Functions からの呼び出しはタイムアウトしました。
し Lambda@Edge のオリジンリクエストは、キャッシュにないときだけ実行します。1 回の実行は 30 秒まで延ばせて、任意の宛先と通信できます。
し 関数は、オリジンのドメイン名・パス・ヘッダーを変更してから、リクエストを返します。
ほ CloudFront Functions も、オリジンを変更できます。国やヘッダーだけで決まるときは、外部に問い合わせないので、こちらで足ります。
試 「お客様に近いリージョンのオリジンに送る」→ オリジンのドメイン名に、Route 53 のレイテンシールーティングのレコードを使います。''',
 fig=dict(title='|キャッシュにないリクエスト|だけ、在庫のある地域に送る', g='''
 . | . | x=server:在庫 API／商品ごとの地域 | . | .
 u=users:お客様／商品ページ | c=cloudfront:Amazon CloudFront／キャッシュ | l=lambda:Lambda@Edge／オリジンリクエスト | o=alb:Application Load Balancer／東京のオリジン | e=ecs:Amazon ECS／通販サイト
 . | . | . | p=alb:Application Load Balancer／シンガポールのオリジン | g=ecs:Amazon ECS／通販サイト
 [cloud] c l o e p g [region 東京リージョン] o e [region シンガポールリージョン] p g [vendor 物流の委託先] x
 u>c 1; c>l 2; l>x 3 both; l>o 4; l>p; o>e; p>g''', steps=['お客様のリクエストが届くと、CloudFront がキャッシュを確認し、あればすぐに応答します。', 'キャッシュにないときだけ、オリジンリクエストに関連付けた Lambda@Edge を実行します。', '関数が、物流の委託先の在庫 API に、商品の在庫がある地域を問い合わせます。', '関数が Host ヘッダーとドメイン名を変更し、CloudFront が、在庫のある地域の ALB に送ります。'], d='''し 関数はバージニア北部（us-east-1）に作り、番号の付いたバージョンを関連付けます。CloudFront が、世界中のリージョンに複製します。
し 関数のロールの信頼ポリシーでは、lambda.amazonaws.com と edgelambda.amazonaws.com の 2 つのサービスを許可します。
ほ ビューワーリクエストに関連付けると、キャッシュにある商品でも在庫 API を呼び出すため、応答が遅くなり、コストも増えます。
試 「関数の実行回数を減らす」→ キャッシュの有効期間（TTL）を延ばします。キャッシュにないリクエストが減り、関数の実行も減ります。
注 キャッシュにある間は、在庫が変わっても、前のオリジンの応答を返します。在庫の変化を反映する時間に合わせて、TTL を決めます。'''),
 code=dict(title='|オリジンのドメイン名|を、在庫のある地域の ALB に変更する', sec='Lambda@Edge ・ オリジンリクエスト', cap='在庫 API の結果で、送り先のオリジンを変更する Lambda@Edge の関数（Python）', lang='python', src='''def handler(event, context):
    req = event["Records"][0]["cf"]["request"]
    sku = req["uri"].rsplit("/", 1)[-1]
    region = stock_region(sku)      # 在庫 API。失敗したら None
    host = ORIGINS.get(region, ORIGINS["tokyo"])

    req["origin"]["custom"]["domainName"] = host
    req["headers"]["host"] = [{"key": "Host", "value": host}]
    return req''', marks=[(4, 'stock_region', '任意の宛先と通信できます。応答を待つ時間を短くし、失敗したら東京に送ります。'), (7, 'domainName', 'オリジンリクエストの関数は、送り先のドメイン名を変更できます。'), (8, 'host', 'Host ヘッダーも、新しいオリジンに合わせて変更します。')], d='''し `origin` の中の `custom` は、ALB などのカスタムオリジンの設定です。S3 のバケットでは、`s3` に変わります。
し Lambda@Edge では、環境変数と VPC への接続を使えません。設定値は、コードに含めるか、外部から読み取ります。
ほ オリジンの一覧から選ぶだけなら、CloudFront Functions の `selectRequestOriginById()` を使えます。
注 関数のエラーは、お客様に 5xx として返ります。在庫 API に接続できないときの送り先を、必ず決めます。'''),
 table=dict(title='Lambda@Edge の |4 つのイベント|を、実行の条件で選ぶ', cols=['イベント', '実行される条件', '向く処理'], rows=[('ビューワーリクエスト', 'すべてのリクエスト', '認証、URL の書き換え'), ('オリジンリクエスト', 'キャッシュにないリクエストだけ', 'オリジンの選択、外部への問い合わせ'), ('オリジンレスポンス', 'オリジンが応答したとき', '画像の変換、キャッシュする前のヘッダーの変更'), ('ビューワーレスポンス', 'すべてのレスポンス', 'お客様ごとの Cookie の追加')], hi=1, d='''し どのイベントの関数も、最長 30 秒まで実行できます。メモリの上限は、ビューワー側が 128 MB、オリジン側が 10,240 MB です。
し オリジンレスポンスの関数が変更した内容は、キャッシュに保存されます。キャッシュにある間は、関数を実行しません。
ほ ビューワーレスポンスの関数は、オリジンが 400 以上のステータスコードを返すと実行されません。
注 画像の変換では、関数が元の画像を S3 から読み取り、変換後の画像を応答の本文に設定します。関数のロールに、S3 の読み取りの権限が必要です。'''),
 quiz=[('CloudFront で配信する画像を、Lambda@Edge の関数が S3 から読み取り、WebP に変換する。変換後の画像をキャッシュし、関数の実行回数を最小にしたい。どのイベントに関連付けるか。', [('オリジンレスポンス', 'キャッシュに保存する前に実行されます。キャッシュにある間は、もう一度変換しません。'), ('ビューワーレスポンス', 'お客様に応答するたびに実行されます。変換後の画像は、キャッシュに保存されません。'), ('ビューワーリクエスト', 'キャッシュを確認する前に、すべてのリクエストで実行されます。'), ('CloudFront Functions のビューワーレスポンス', 'お客様に応答するたびに実行されます。画像の変換にも対応しません。')], '変更した結果をキャッシュするときは、オリジンレスポンスに関連付けます。'), ('Lambda@Edge の関数を、バージニア北部（us-east-1）に作った。CloudFront のディストリビューションに $LATEST を指定すると、関連付けに失敗する。どうするか。', [('関数のバージョンを発行し、そのバージョンの ARN を指定する', 'CloudFront に指定できるのは、番号の付いたバージョンだけです。'), ('関数のエイリアスを作り、エイリアスの ARN を指定する', 'エイリアスは指定できません。番号の付いたバージョンの ARN が必要です。'), ('関数を、オリジンと同じ東京リージョンに作り直す', 'Lambda@Edge の関数は、us-east-1 に作ります。東京の関数は関連付けられません。'), ('関数のロールの信頼ポリシーに、edgelambda.amazonaws.com を追加する', '実行に必要な設定ですが、$LATEST を指定できない原因は変わりません。')], 'Lambda@Edge には、番号の付いたバージョンの ARN を指定します。')])]
SERVICES = [('ecs', 'Amazon ECS', 'Fargate でタスクを実行し、必要な数を維持する'),
 ('eks', 'Amazon EKS', 'Kubernetes を実行する。Auto Mode はノードも管理する'),
 ('vpclattice', 'Amazon VPC Lattice', 'VPC とアカウントをまたぐサービスを接続し、IAM で認可する'),
 ('ecr', 'Amazon ECR', 'コンテナイメージを保存し、脆弱性の検査と自動の削除を行う'),
 ('lambda', 'AWS Lambda', '決済と集計の関数を実行する。同時実行を関数ごとに割り当てる'),
 ('autoscaling', 'Application Auto Scaling', 'ECS のタスクと Lambda の実行環境の数を、指標に合わせて増減する'),
 ('alb', 'Elastic Load Balancing', 'HTTP は ALB、TCP と固定 IP は NLB で受け付け、振り分ける'),
 ('cloudfront', 'Amazon CloudFront', 'エッジの関数で、URL の書き換えとオリジンの選択を行う')]
SOURCES = ['https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html|Amazon ECS：Service Connect',
 'https://docs.aws.amazon.com/eks/latest/userguide/automode.html|Amazon EKS：EKS Auto Mode',
 'https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.html|Amazon VPC Lattice：認証ポリシー',
 'https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html|Amazon ECR：拡張スキャン',
 'https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html|AWS Lambda：関数のスケーリングと同時実行',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-autoscaling-queue.html|Amazon ECS：SQS のキューに基づくスケーリング',
 'https://docs.aws.amazon.com/eks/latest/userguide/autoscaling.html|Amazon EKS：Karpenter と Cluster Autoscaler',
 'https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html|Amazon API Gateway：使用量プランと API キー',
 'https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html|Amazon CloudFront：CloudFront Functions と Lambda@Edge の比較']
