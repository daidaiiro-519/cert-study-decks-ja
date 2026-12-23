# -*- coding: utf-8 -*-
"""DOP-C02 分野1 その4（タスク 1.4：EC2・コンテナ・サーバーレスのデプロイ方法）の原稿。"""
META = dict(gl_per=10,
 id='dop-1d',
 task='1.4',
 title='デプロイ方法',
 part_title='分野1 その4',
 task_ja='インスタンス・コンテナ・サーバーレスのデプロイの方法を実装する',
 hero=('動かす場所ごとに、', '出し方を決める'),
 hero_sub='Amazon EC2 Auto Scaling・AWS CodeDeploy・Amazon ECS・Amazon EKS・AWS Lambda・Amazon EFS・AWS IAM',
 intro='アーティファクトは S3 と ECR にそろいました。しかし、在庫管理アプリの EC2 14 台への配布は手作業です。EC2・ECS・EKS・Lambda に、停止と手作業なしでデプロイします。',
 how_title='デプロイは、|権限とデータ → 入れ替え → 検証|の順に設計する',
 how=[('1. 権限とデータ', 'blue', 'role:IAM ロール|アーティファクトの取得 -> s3:Amazon S3|画像の保存', ['アーティファクトは、実行環境ごとのロールで取得します。', 'アクセスキーは、サーバーに保存しません。', '消えると困るデータは、EC2 の外に保存します。']), ('2. 入れ替え', 'purple', 'asg:Auto Scaling グループ|AMI の入れ替え -> codedeploy:AWS CodeDeploy|アプリの更新', ['OS と設定は、新しい AMI に入れ替えます。', 'アプリの修正は、CodeDeploy で配布します。', 'EKS は、Git のマニフェストに同期します。']), ('3. 検証', 'green', 'ecs:Amazon ECS|公開前の検証 -> cloudwatch:CloudWatch アラーム|自動ロールバック', ['会員に公開する前に、本番環境で検証します。', 'アラームが発生したら、自動で戻します。', '失敗の原因は、失敗したイベントから調べます。'])],
 goal='4 つの実行環境に、停止せずにデプロイできる構成',
 back='7 つの間違いを直した構成',
 closing=('実行環境に合う方法で、', '停止せずにデプロイする'),
 rules=[('稼働中のサーバーを、SSH で変更しない', 'AMI の入れ替えと CodeDeploy で、同じ設定に保つ'), ('アーティファクトは、IAM ロールで取得する', 'EC2 はプロファイル、ECS はタスク実行ロール'), ('データは、EC2 の外に保存する', '画像は S3、共有は EFS、セッションは ElastiCache')],
 next='次は「分野2 その1・IaC と構成管理」（タスク 2.1）',
 terms={'ミュータブル': '稼働中のサーバーを、入れ替えずに直接変更して更新する方法', 'イミュータブル': '稼働中のサーバーを変更せず、新しいバージョンのサーバーに入れ替える方法', 'インスタンスプロファイル': 'EC2 インスタンスに、IAM ロールの情報を渡すための設定', 'タスク実行ロール': 'ECS が、イメージの取得やログの送信に使う IAM ロール', 'タスクロール': 'ECS のコンテナの中のアプリが、AWS の API を呼び出すときに使う IAM ロール', 'フック': 'デプロイの決まった時点で、スクリプトや Lambda 関数を実行する設定', 'チェックポイント': 'インスタンスの更新を一時停止し、新しいインスタンスを確認する時点。割合で指定する', 'ウォームアップ': '新しいインスタンスが起動した後、次の入れ替えに進むまで待つ時間', '自動ロールバック': 'デプロイの失敗やアラームの発生で、自動で前のバージョンに戻すこと', 'GitOps': 'Git リポジトリの内容を正しい状態とし、実行環境を自動で一致させる運用の方法', 'Argo CD': 'Git のマニフェストと Kubernetes クラスターを同期する、オープンソースのツール', 'マニフェスト': 'Kubernetes のリソースの、あるべき状態を定義した YAML ファイル', 'クラスター': 'EKS では、Pod を実行するノードをまとめて管理する Kubernetes の環境', 'ノード': 'Kubernetes で、Pod を実行するサーバー（EC2 インスタンスなど）', 'アクセスエントリ': 'EKS のクラスターの操作を、IAM のロールやユーザーに許可する設定', '自己修復': 'Argo CD が、手作業で変更されたリソースを、Git の状態に自動で戻す機能', 'ベイク時間': '本番のトラフィックを切り替えた後、前のバージョンを残して監視する時間', 'テストリスナー': '新しいバージョンの検証だけに使う、本番とは別のポートのリスナー', 'カナリア': '一部のトラフィックだけを新しいバージョンに送り、異常がなければ残りを切り替える方法', 'カナリアデプロイ': '一部のトラフィックだけを新しいバージョンに送り、異常がなければ残りを切り替える方法', 'ローリングデプロイ': 'インスタンスやタスクを、少しずつ新しいバージョンに入れ替える方法', 'マウントターゲット': 'EFS に接続するために、アベイラビリティーゾーンごとに作成するエンドポイント', 'アクセスポイント': 'EFS で、アプリがアクセスできるフォルダとユーザーを固定する接続先', 'EFS': 'Amazon EFS。複数の EC2 やコンテナから同時に使える、共有のファイルシステム', 'ElastiCache': 'Amazon ElastiCache。データをメモリに保存する、マネージドのキャッシュのサービス', 'セッション': 'ログインの状態など、リクエストの間で引き継ぐ利用者ごとの情報', 'スティッキーセッション': '同じ利用者のリクエストを、同じインスタンスに送り続ける ALB の設定', 'サービスロール': 'AWS のサービスが、利用者の代わりに操作するために引き受ける IAM ロール', 'ツールアカウント': 'パイプライン・ビルド・アーティファクトを置く、CI/CD 専用の AWS アカウント', 'デプロイ用ロール': '対象アカウントで、デプロイの操作を許可した IAM ロール。パイプラインなどが引き受ける', 'アーティファクト': 'ビルドで作成し、デプロイに使うファイル（成果物）。ZIP・コンテナイメージ・AMI など', 'HEALTH_CONSTRAINTS': '正常なインスタンスが不足し、CodeDeploy のデプロイ全体が失敗したことを示すエラー', 'タスク': 'ECS で、タスク定義から起動するコンテナの実行の単位', 'エージェント': 'CodeDeploy エージェント。インスタンスで、デプロイの処理を実行するソフトウェア', 'ユーザーデータ': 'EC2 インスタンスの起動時に実行するスクリプト', 'アクセスポリシー': 'EKS のアクセスエントリに関連付けて、クラスターの中で許可する操作を決めるポリシー', 'アタッチ': 'EBS ボリュームを、EC2 インスタンスに接続すること', 'ドメイン': 'CodeArtifact で、複数のリポジトリをまとめて管理する単位', 'デプロイ戦略': '新しいバージョンに切り替える順番と割合を決める方法', '実行環境': 'アプリを実行する環境。このデッキでは、EC2・ECS・EKS・Lambda の 4 つ', 'ライフサイクルイベント': 'CodeDeploy のデプロイを構成する、停止・配置・起動・確認などの処理の段階'},
 d_how='''章 タスク 1.4 で問われるのは、デプロイ方法の選択、アーティファクトへの権限、CodeDeploy エージェント、失敗の調査、データの保存先です。
章 共通する考え方は「稼働中のサーバーを直接変更しない」「公開の前に検証する」「ロールバックの方法を先に決める」です。
読 左の列は、入れ替えの前提です。権限がないとアーティファクトを取得できず、データが EC2 に残っていると、入れ替えで失われます。''',
 d_task='''章 ミュータブルとイミュータブルの違いを説明し、EC2・ECS・EKS・Lambda で使えるデプロイ方法を区別します。
章 アーティファクトを取得するロールと、アプリが使うロールを区別します。
章 CodeDeploy の失敗を、エラーの表示とライフサイクルイベントから調べます。
読 ケース 1〜4 は EC2、ケース 5 は ECS、ケース 6 は EKS、ケース 7 はデータの保存先です。Lambda のカナリアデプロイは、タスク 1.1 のデッキで扱いました。''',
 goal_g='''
 . | m=imagebuilder:EC2 Image Builder／毎週の AMI#1 | e=ec2:Amazon EC2／在庫管理アプリ#1 | . | f=efs:Amazon EFS／共有ファイル#7
 . | s=s3:Amazon S3／アプリの ZIP#2 | d=codedeploy:AWS CodeDeploy／フックで確認#3,4 | l=lambda:AWS Lambda／決済 | x=s3:Amazon S3／店舗の画像#7
 . | c=ecr:Amazon ECR／コンテナイメージ#2 | k=ecs:Amazon ECS／カート#5 | w=cloudwatch:CloudWatch アラーム／ロールバック#5 | r=elasticache:Amazon ElastiCache／セッション#7
 g=git:GitHub／マニフェスト#6 | . | a=eks:Argo CD／Git と同期#6 | q=eks:Amazon EKS／検索と推薦#6 | .
 [acct ツールアカウント] m s c [acct 本番アカウント] e d l k w f x r a q
 m>e; s>d; d>e; d>l; c>k; w>k; g>a; a>q; e>f; e>x; e>r''',
 d_goal='''章 4 つの実行環境は、在庫管理アプリの EC2、カートの ECS、検索と推薦の EKS、決済の Lambda です。停止と手作業なしでデプロイできます。
読 左のツールアカウントから、中央の本番アカウントへアーティファクトが渡ります。EKS だけは、Argo CD が GitHub の変更を確認して同期します。
読 AMI は 1 段目、ZIP は 2 段目、コンテナイメージは 3 段目です。CodeDeploy は、EC2 への配布と、Lambda のカナリアデプロイの両方に使います。
読 右の列は、在庫管理アプリのデータの保存先です。EC2 の外にあるので、インスタンスを入れ替えても残ります。''',
 no=('canary', 'Deployment', 'スキップ', 'バージョン', 'パッケージ', 'ストレージ'),
 names={'Argo CD': ('Git リポジトリのマニフェストと Kubernetes クラスターを自動で同期する GitOps のツール。EKS Capabilities では AWS が運用する', 'https://docs.aws.amazon.com/eks/latest/userguide/argocd.html')})
CASES = [
dict(skill='1.4.K3',
 t='|インスタンスの更新|で、EC2 を新しい AMI に入れ替える',
 wrong='SSH でサーバーごとに修正する',
 right='新しい AMI に入れ替える',
 need='すべてのインスタンスを同じ設定にし、障害のときは短時間で前のバージョンに戻したい',
 cmp='''
 u=users:担当者 | m+=imagebuilder:EC2 Image Builder／AMI の作成 | g=asg:Auto Scaling グループ／AMI を指定
 . | e=ec2:Amazon EC2／稼働中の 14 台 | n=ec2:Amazon EC2／追加の 2 台
 - u>e bad SSH で修正; g>e; g>n bad 修正なし
 + u>m レシピ; m>g 新しい AMI; g>e 入れ替え; g>n 同じ AMI''',
 prob='3\xa0年間の SSH での修正で、14\xa0台の設定がすべて違っていた。負荷が増えて自動で追加された 2\xa0台には修正がなく、エラーを返した',
 key='「インスタンスごとの設定の違いをなくす」→ 新しい AMI と、EC2 Auto Scaling のインスタンスの更新',
 kw=('起動テンプレートを変更しても、稼働中の EC2 は古い AMI のまま', 'インスタンスの更新を開始する', 'テンプレートの変更は、次に起動するインスタンスから反映'),
 d='''場 前のデッキで、アーティファクトは S3 と ECR にそろいました。しかし、在庫管理アプリの EC2 14 台は、担当者が SSH で接続して修正しています。
場 土曜の夜に負荷が増え、Auto Scaling が 2 台を追加しました。標準の AMI から起動した 2 台には SSH での修正がないため、エラーを返しました。
し 最小の正常率の既定は 90% です。100% にし、最大の正常率を 100% より大きくすると、新しいインスタンスを先に起動してから、古いインスタンスを終了します。
ほ Elastic Beanstalk のイミュータブルデプロイは、別の Auto Scaling グループに新しいインスタンスを一式起動します。1 台でも不合格なら、新しい側だけを終了します。
試 「入れ替えた後で問題が見つかった。前の AMI に戻したい」→ 完了した更新はロールバックできません。前のバージョンを指定し、新しい更新を開始します。
注 この時点で入れ替えるのは、検証環境だけです。本番の 14 台には手作業で置いたファイルが残っているため、内容を調べてから入れ替えます。''',
 fig=dict(title='EC2 の 20% を入れ替え、|アラームで自動ロールバック|する', g='''
 m=imagebuilder:EC2 Image Builder／毎週の AMI | . | t=ec2:起動テンプレート／バージョン 42 | . | .
 c=codebuild:AWS CodeBuild／CLI の実行 | r=role:IAM ロール／検証のデプロイ用 | g=asg:Auto Scaling グループ／インスタンスの更新 | n=ec2:Amazon EC2／新しい AMI | b=alb:Application Load Balancer／ヘルスチェック
 . | . | w=cloudwatch:CloudWatch アラーム／5xx とレイテンシー | o=ec2:Amazon EC2／古い AMI | .
 [acct ツールアカウント] m c [acct 検証アカウント] r t g n o b w
 m>t 1; c>r 2; r>g; t>g; g>n 3; b>n 4; b>o; b>w 5 dash; w>g 6 dash''', steps=['Image Builder が、検証アカウントに AMI を配布し、起動テンプレートの新しいバージョンを作成します。', 'CodeBuild が検証アカウントのロールを引き受け、インスタンスの更新を開始します。', 'Auto Scaling グループが、新しい AMI のインスタンスを起動し、20% を入れ替えます。', 'ALB は、ヘルスチェックに合格したインスタンスだけにリクエストを送ります。', 'チェックポイントで 10\xa0分間待機し、5xx エラーとレイテンシーのアラームを確認します。', 'アラームが発生すると、前のバージョンに自動で戻します。発生しなければ、残りを入れ替えます。'], d='''し チェックポイントは、入れ替えた割合が指定の値以上になると到達します。14 台で 20% を指定すると、3 台目で一時停止します。
し 到達すると、EventBridge にイベントが送信されます。SNS に転送すると、担当者は待機中に確認を始められます。
ほ CodeDeploy のブルー/グリーンデプロイは、新しい Auto Scaling グループを作成し、ALB の送信先を切り替えます。切り戻しは速いですが、台数は一時的に 2 倍です。
試 「ALB では異常なのに、入れ替えが進む」→ Auto Scaling グループのヘルスチェックが EC2 だけです。ELB のヘルスチェックを有効にします。
注 自動ロールバックには、番号で指定した起動テンプレートのバージョンが必要です。`$Latest` と、前のデッキで使った Parameter Store の AMI の参照は使えません。'''),
 code=dict(title='|インスタンスの更新|を、確認の時間とアラーム付きで開始する', sec='AWS CLI ・ EC2 Auto Scaling', cap='20% を入れ替えて 10\xa0分待ち、アラームが発生したら前のバージョンに戻すコマンド', lang='bash', src='''aws autoscaling start-instance-refresh \\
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
  --auto-scaling-group-name stock-asg''', marks=[(9, '120', '最大 120% まで先に起動します。処理できる台数は減りません。'), (11, 'Checkpoint', '20% を入れ替えると、600\xa0秒間、一時停止します。'), (14, 'AutoRollback', '失敗やアラームの発生で、前の設定に戻します。既定は無効です。')], d='''し `InstanceWarmup` は、起動から次の入れ替えに進むまでの待ち時間です。省略すると、グループの既定のウォームアップか、ヘルスチェックの猶予期間を使います。
し `SkipMatching` を true にすると、すでに新しいバージョンのインスタンスは入れ替えません。再実行するときの時間を短くできます。
ほ CloudFormation で管理する Auto Scaling グループでは、CLI を使わず、`UpdatePolicy` にローリング更新かインスタンスの更新を設定します。
試 「スケールイン保護のインスタンスだけが古いまま残る」→ 既定では 1 時間待機して失敗します。`ScaleInProtectedInstances` を `Refresh` にします。
注 更新を途中でキャンセルしても、入れ替えたインスタンスは元に戻りません。戻すときは、`rollback-instance-refresh` を実行します。'''),
 table=dict(title='|ミュータブルとイミュータブル|のデプロイを比較する', cols=['比較する点', 'ミュータブル', 'イミュータブル'], rows=[('更新の方法', '稼働中のサーバーを変更する', '新しいサーバーに入れ替える'), ('設定の違い', 'サーバーごとに増えていく', '**残らない**'), ('デプロイの時間', '**短い**', '起動とウォームアップの分だけ長い'), ('ロールバック', '前のバージョンを再デプロイする', '前の AMI や、前の環境に切り替える'), ('実装の例', 'CodeDeploy のインプレースデプロイ', 'インスタンスの更新、ブルー/グリーン')], hi=1, d='''し イミュータブルでは、新旧のインスタンスが同時に動く間、台数とコストが増えます。最大の正常率を 110% にすると、増える台数を 10% 分に抑えられます。
ほ ECS と Lambda のデプロイは、もともとイミュータブルです。稼働中のタスクや発行済みのバージョンは変更せず、新しく作成して切り替えます。
試 「1 日に何度も、アプリの小さな修正を短時間で反映する」→ インプレースデプロイ、「更新の失敗で設定が混在するのを防ぐ」→ イミュータブルです。
注 SSH で接続できる状態のままでは、入れ替えた後にも手作業の変更が起きます。セキュリティグループで 22 番ポートを閉じます。'''),
 quiz=[('業務アプリの EC2 が、Auto Scaling グループで動いている。長年の手作業の修正で、インスタンスごとに設定が異なり、スケールアウトで起動したインスタンスだけがエラーになる。更新のたびに、すべてのインスタンスを同じ設定にしたい。どうするか。', [('EC2 Image Builder で AMI を作成し、起動テンプレートを更新して、インスタンスの更新を実行する', '稼働中のインスタンスを変更せずに入れ替えるので、設定の違いが残りません。'), ('正常なインスタンスから AMI を作成し、起動テンプレートに設定する', '記録のない手作業の変更が AMI に残ります。稼働中のインスタンスも入れ替わりません。'), ('CodeDeploy のインプレースデプロイで、すべてのインスタンスのアプリを更新する', 'アプリのファイルはそろいますが、OS とミドルウェアの設定の違いは残ります。'), ('ユーザーデータに修正のコマンドを追加し、すべてのインスタンスを再起動する', 'ユーザーデータは、既定では最初の起動のときだけ実行されます。再起動しても反映されません。')], '起動テンプレートを変更しただけでは、稼働中のインスタンスは変わりません。インスタンスの更新で入れ替えます。'), ('Auto Scaling グループの起動テンプレートは、バージョンが $Latest である。自動ロールバック付きでインスタンスの更新を開始すると、エラーになった。どうするか。', [('Auto Scaling グループの起動テンプレートを、バージョンの番号で指定する', '戻す先のバージョンを特定できる必要があります。$Latest と $Default は使えません。'), ('チェックポイントを追加し、待機時間を長くする', 'チェックポイントは、途中で確認するための設定です。戻す先のバージョンは決まりません。'), ('最小の正常率を 100% から 90% に下げる', '一度に入れ替えられる台数が変わるだけで、自動ロールバックの条件は満たしません。'), ('AMI の ID を、Parameter Store のパラメータで参照する', 'Parameter Store で AMI を参照する起動テンプレートも、自動ロールバックに使えません。')], '自動ロールバックを使うときは、Auto Scaling グループの起動テンプレートを、バージョンの番号で指定します。')]),

dict(skill='1.4.1',
 t='実行環境ごとの |IAM ロール|で、アーティファクトを取得する',
 wrong='アクセスキーをサーバーに保存',
 right='IAM ロールの権限で取得する',
 need='長期の認証情報を使わず、4\xa0つの実行環境に必要なアーティファクトだけを取得させたい',
 cmp='''
 e=ec2:Amazon EC2／14 台 | k-=iam:アクセスキー & r+=role:IAM ロール／専用のロール | s=s3:Amazon S3／アーティファクト用
 . | u=users:退職した社員 | .
 [cloud] e k r s
 - e>k; k>s bad 全バケット; u>k bad 今も使える
 + e>r; r>s 自分の ZIP; u>s x''',
 prob='すべてのバケットを読み取れるアクセスキーが、14\xa0台のファイルに平文で書かれていた。2\xa0年前に退職した社員も、このキーを知っていた',
 key='「長期の認証情報なしでアーティファクトを取得する」→ EC2 はインスタンスプロファイル、ECS はタスク実行ロール',
 kw=('別のアカウントの CodeArtifact から、パッケージを取得できない', 'ドメインとリポジトリのリソースポリシー', 'トークンの取得には sts:GetServiceBearerToken も必要'),
 d='''場 検証環境の入れ替えは終わりました。本番を入れ替える前に 14 台のファイルを調べると、アーティファクトを取得するアクセスキーが見つかりました。
場 退職した社員も知っているキーです。しかし、キーを変更すると 14 台すべてのデプロイが止まるため、2 年間そのままになっていました。
し EC2 のロールの認証情報は、インスタンスメタデータから自動で取得されます。期限の前に自動で更新されるので、アプリは認証情報を保存しません。
ほ Secrets Manager でアクセスキーを自動ローテーションしても、長期の認証情報は残ります。AWS の中で動くアプリには、IAM ロールを使います。
試 「タスクは起動したが、アプリの DynamoDB の操作が拒否される」→ タスクロールの権限不足です。起動の前に失敗するなら、タスク実行ロールです。
注 見つけたキーは、IAM の最終使用日時を確認し、無効にしてから削除します。すぐに削除すると、使用中のアプリが停止しても元に戻せません。''',
 fig=dict(title='ツールアカウントのアーティファクトを、|本番のロール|に許可する', g='''
 e=ec2:Amazon EC2／在庫管理アプリ | r=role:IAM ロール／インスタンスプロファイル | . | s=s3:Amazon S3／アプリの ZIP | k=kms:AWS KMS／暗号化のキー
 t=ecs:Amazon ECS／カート | x=role:IAM ロール／タスク実行ロール | v=endpoint:インターフェイスエンドポイント／ECR 用 | c=ecr:Amazon ECR／コンテナイメージ | .
 l=lambda:AWS Lambda／決済 | d=role:IAM ロール／デプロイ用 | . | p=codepipeline:AWS CodePipeline／関数の更新 | .
 [acct 本番アカウント] e r t x v l d [acct ツールアカウント] s k c p
 e>r 1; r>s 2; s>k dash; t>x 3; x>v; v>c 4; p>d 5; d>l''', steps=['EC2 は、インスタンスプロファイルで渡されたロールの、一時認証情報を使います。', 'ロールとバケットポリシーの両方で、在庫管理アプリの ZIP だけを許可します。', 'ECS は、タスク実行ロールでイメージを取得します。アプリが使うタスクロールとは別です。', 'プライベートサブネットのタスクは、VPC エンドポイントから ECR に接続します。', 'CodePipeline が、本番アカウントのデプロイ用ロールを引き受け、Lambda 関数を更新します。'], d='''し NAT ゲートウェイを使わないときは、`ecr.api` と `ecr.dkr` のインターフェイスエンドポイントと、S3 のゲートウェイエンドポイントが必要です。
し S3 への経路が必要なのは、ECR がイメージのレイヤーを S3 に保存しているためです。awslogs を使うなら、`logs` のエンドポイントも追加します。
ほ ECR のレプリケーションで本番アカウントにもイメージをコピーすると、取得のたびに別のアカウントへ接続する必要がなくなります。保存のコストは増えます。
試 「別のアカウントの S3 の ZIP が AccessDenied になる」→ ロールのポリシー、バケットポリシー、KMS のキーポリシーの 3 つを確認します。
注 AWS マネージドキー（aws/s3）で暗号化したアーティファクトは、別のアカウントから読み取れません。キーポリシーを変更できるカスタマーマネージドキーを使います。'''),
 code=dict(title='ECS の|タスク実行ロールとタスクロール|を分ける', sec='CloudFormation ・ IAM', cap='イメージの取得とログの送信は ExecRole、DynamoDB の操作は TaskRole に許可するテンプレート（抜粋）', lang='yaml', src='''ExecRole:                     # ECS が使う
  Type: AWS::IAM::Role
  Properties:
    AssumeRolePolicyDocument: { Statement: [ { Effect: Allow,
        Principal: { Service: ecs-tasks.amazonaws.com },
        Action: sts:AssumeRole } ] }
    Policies:
      - PolicyName: pull
        PolicyDocument:
          Statement:
            - { Effect: Allow, Resource: "*",
                Action: ecr:GetAuthorizationToken }
            - { Effect: Allow, Resource: !Ref CartRepoArn,
                Action: [ ecr:BatchGetImage, ecr:GetDownloadUrlForLayer ] }
            - { Effect: Allow, Resource: !GetAtt CartLog.Arn,
                Action: [ logs:CreateLogStream, logs:PutLogEvents ] }
TaskRole:                     # アプリが使う
  Type: AWS::IAM::Role
  Properties:                 # 信頼ポリシーは、ExecRole と同じ（省略）
    ManagedPolicyArns: [ !Ref CartTablePolicy ]''', marks=[(12, 'GetAuthorizationToken', '認証トークンの取得は、リソースを限定できないので「*」にします。'), (13, 'CartRepoArn', 'イメージの取得は、カートのリポジトリだけに許可します。'), (17, 'TaskRole', 'コンテナの中のアプリに、DynamoDB の操作を許可します。')], d='''し タスク定義では、`ExecutionRoleArn` に ExecRole、`TaskRoleArn` に TaskRole を指定します。ECR の認証トークンの有効期間は 12 時間です。
し タスク定義の `Secrets` で Secrets Manager の値を参照するときは、タスク実行ロールに `secretsmanager:GetSecretValue` も許可します。
ほ AWS 管理ポリシーの `AmazonECSTaskExecutionRolePolicy` は、対象のリソースが「*」です。範囲を限定するときは、このように自分で定義します。
試 「タスクは動いているが、CloudWatch Logs にログが出ない」→ タスク実行ロールの `logs:PutLogEvents` を確認します。
注 どちらのロールも、信頼ポリシーで `ecs-tasks.amazonaws.com` を許可します。`ec2.amazonaws.com` を許可しても、タスクはロールを引き受けられません。'''),
 table=dict(title='アーティファクトを取得するロールを、|実行環境|ごとに区別する', cols=['実行環境', 'アーティファクトを取得するロール', 'アプリが使うロール'], rows=[('EC2', 'インスタンスプロファイルのロール', '左と同じロール'), ('ECS', 'タスク実行ロール', 'タスクロール'), ('EKS', 'ノードの IAM ロール', 'EKS Pod Identity のロール'), ('Lambda', '関数をデプロイするロール', 'Lambda の実行ロール'), ('CodeBuild', 'サービスロール', '左と同じロール')], hi=1, d='''し EKS の Pod を Fargate で動かすときは、ノードのロールの代わりに、Pod 実行ロールがイメージを取得します。
し CodeBuild は、サービスロールで CodeArtifact の認可トークンを取得します。トークンの有効期間は、最長で 12 時間です。
ほ オンプレミスのサーバーには、インスタンスプロファイルを関連付けられません。IAM Roles Anywhere などで、一時認証情報を取得します。
試 「Pod から S3 への操作が AccessDenied になる」→ ノードのロールに権限を追加せず、EKS Pod Identity で Pod 専用のロールを関連付けます。
注 1 つのインスタンスプロファイルに設定できるロールは 1 つです。同じ EC2 で動くアプリは、すべて同じ権限になります。'''),
 quiz=[('EC2 と ECS のアプリのアーティファクトが、別のアカウントの S3 と ECR にある。長期の認証情報を使わず、それぞれに必要なアーティファクトだけを取得させたい。どうするか。', [('EC2 のインスタンスプロファイルと ECS のタスク実行ロールに許可し、S3 と ECR のリソースポリシーでも許可する', '一時認証情報で取得します。別のアカウントなので、両方の許可が必要です。'), ('EC2 のインスタンスプロファイルと ECS のタスクロールに許可し、S3 と ECR のリソースポリシーでも許可する', 'タスクロールはアプリが使うロールで、イメージの取得には使われません。'), ('S3 と ECR のリソースポリシーだけで、本番アカウント全体に取得を許可する', '取得する側のロールの許可も必要です。範囲も広すぎます。'), ('アクセスキーを Secrets Manager に保存し、90\xa0日ごとに自動でローテーションする', 'ローテーションしても、アクセスキーは長期の認証情報です。')], 'EC2 はインスタンスプロファイル、ECS はタスク実行ロールです。別のアカウントのアーティファクトには、リソースポリシーの許可も必要です。'), ('Fargate のタスクが CannotPullContainerError で起動しない。NAT ゲートウェイのないプライベートサブネットにあり、タスク実行ロールの ECR の権限は正しい。どうするか。', [('ecr.api と ecr.dkr のインターフェイスエンドポイントと、S3 のゲートウェイエンドポイントを作成する', 'ECR の API と、レイヤーが保存されている S3 の両方に、VPC の中から接続できます。'), ('ecr.api と ecr.dkr のインターフェイスエンドポイントだけを作成する', 'イメージのレイヤーは S3 から取得されるので、S3 への経路も必要です。'), ('タスクロールに、ecr:BatchGetImage と ecr:GetDownloadUrlForLayer を許可する', 'イメージの取得には、タスク実行ロールが使われます。その権限は正しいので、経路の問題です。'), ('ECR のリポジトリポリシーで、本番アカウントからの取得を許可する', '権限がない場合の対応です。ポリシーを変更しても、ECR に接続できないままです。')], 'プライベートサブネットから ECR を使うには、ecr.api・ecr.dkr・S3 の 3\xa0つのエンドポイントを作成します。')]),

dict(skill='1.4.2 1.4.K4',
 t='|CodeDeploy エージェント|で、EC2 への配布を自動化する',
 wrong='手作業で 1\xa0台ずつ更新する',
 right='CodeDeploy で同じ手順を実行',
 need='アプリの停止・配置・起動・確認を、すべてのサーバーで同じ順番で自動的に実行したい',
 cmp='''
 u=users:担当者 | c+=codedeploy:AWS CodeDeploy／1 台ずつ更新 | b=alb:Application Load Balancer／リクエストの振り分け
 . | e=ec2:Amazon EC2／1〜4 台目 | f=ec2:Amazon EC2／5 台目
 - u>e 手作業; u>f bad 再起動を忘れる; b>f
 + u>c リビジョン; c>e フック; c>b 登録と解除; c>f 次の 1 台; b>f''',
 prob='14\xa0台を手作業で更新すると、4\xa0時間かかる。5\xa0台目で再起動を忘れ、2\xa0日間、古いバージョンのまま動いていた',
 key='「EC2 とオンプレミスのサーバーに、同じ手順でデプロイする」→ CodeDeploy エージェントと AppSpec ファイル',
 kw=('多数のサーバーで、CodeDeploy エージェントの導入と更新を自動化したい', 'AWS Systems Manager', 'AWSCodeDeployAgent パッケージを、スケジュールで導入する'),
 d='''場 アクセスキーは削除しました。次の課題は、週に何度もある在庫管理アプリの小さな修正です。AMI の作成は週 1 回なので、待てません。
場 担当者は、ランブックを見て、停止・コピー・設定・再起動・確認を手作業で行っていました。1 台に約 18 分かかります。
し エージェントは、443 番ポートの HTTPS で CodeDeploy に接続し、実行する処理を確認します。インバウンドのポートは開放しません。
ほ CodePipeline の EC2 デプロイアクションも、Linux の EC2 に配布できます。指定できるスクリプトは、配布の前と後の 2 つだけです。
試 「デプロイの途中で失敗が続いたら停止する」→ デプロイ設定の最小の正常ホスト数です。既定の `CodeDeployDefault.OneAtATime` は、1 台ずつ更新します。
注 エージェントが必要なのは、EC2 とオンプレミスのサーバーだけです。CodeDeploy で ECS と Lambda にデプロイするときは、不要です。''',
 fig=dict(title='EC2 を ALB から外して更新し、|ValidateService| で確認する', g='''
 p=codepipeline:AWS CodePipeline／デプロイの開始 | r=role:IAM ロール／本番のデプロイ用 | d=codedeploy:AWS CodeDeploy／1 台ずつ更新 | . | b=alb:Application Load Balancer／登録と解除
 s=s3:Amazon S3／アプリの ZIP | . | a=codedeploy:CodeDeploy エージェント／フックの実行 | c=ci-code:在庫管理アプリ | v=ci-check:ValidateService／応答を確認
 . | . | m=ssm:AWS Systems Manager／エージェントの導入 | . | .
 [acct ツールアカウント] p s [acct 本番アカウント] r d b a c v m [ec2 EC2 インスタンス] a c v
 p>r 1; r>d; d>b 2; a>d dash 処理を確認; a>c 3; s>a 4; c>v 5; v>b 6; m>a dash''', steps=['CodePipeline が本番アカウントのロールを引き受け、CodeDeploy のデプロイを開始します。', 'CodeDeploy が 1\xa0台を ALB から登録解除し、処理中のリクエストの終了を待ちます。', 'エージェントが、ApplicationStop のスクリプトでアプリを停止します。', 'エージェントが、インスタンスプロファイルの権限で S3 の ZIP を取得し、配置します。', '設定と起動のスクリプトを実行し、ValidateService で /health の応答を確認します。', '合格すると、CodeDeploy が ALB に再登録し、次の 1\xa0台に進みます。失敗すると、残りを停止します。'], d='''し デプロイグループに Auto Scaling グループを指定すると、スケールアウトで起動したインスタンスにも、前回成功したリビジョンが自動でデプロイされます。
し ALB の登録解除の遅延は、既定で 300 秒です。このままでは 1 台に 5 分以上かかるため、30 秒に短縮し、14 台を 26 分で更新します。
ほ CodeDeploy のブルー/グリーンデプロイは、新しい EC2 を用意して ALB の送信先を切り替えます。オンプレミスのサーバーには使えません。
試 「スケールアウトで起動した EC2 だけ、アプリが古い」→ デプロイグループの対象を、タグでなく Auto Scaling グループにします。
注 1 台ずつ更新する間は、13 台でリクエストを処理します。容量に余裕がない時間帯は、先に台数を増やしてから開始します。'''),
 code=dict(title='停止・配置・起動・確認の手順を、|AppSpec ファイル|で定義する', sec='YAML ・ AWS CodeDeploy', cap='在庫管理アプリを停止・配置・起動し、最後に応答を確認する appspec.yml', lang='yaml', src='''version: 0.0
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
    - { location: scripts/check.sh, timeout: 120, runas: stock }''', marks=[(6, 'OVERWRITE', '同じ名前のファイルを上書きします。既定の DISALLOW では失敗します。'), (11, 'ApplicationStop', '前回成功したリビジョンの stop.sh を実行します。'), (17, 'ValidateService', 'スクリプトが 0 以外で終了すると、このインスタンスは失敗です。')], d='''し appspec.yml は、リビジョンの ZIP の最上位のフォルダに置きます。`timeout` の合計は、1 つのイベントで 3,600 秒までです。
し ApplicationStop は、最初のデプロイでは実行されません。前回のリビジョンが、まだインスタンスにないためです。
ほ ECS と Lambda の AppSpec ファイルには、スクリプトの代わりに、検証を実行する Lambda 関数の名前を書きます。
試 「1 つのリビジョンで、環境ごとに設定を変える」→ スクリプトで環境変数 `DEPLOYMENT_GROUP_NAME` を確認し、設定ファイルを選びます。
注 `DownloadBundle`・`Install`・`BlockTraffic`・`AllowTraffic` は、CodeDeploy が処理するイベントです。スクリプトは指定できません。'''),
 table=dict(title='インプレースデプロイの|イベントの順番|を確認する', cols=['イベント（実行される順）', 'スクリプト', '実行する処理'], rows=[('BlockTraffic', '指定できない', 'ALB から登録を解除する'), ('ApplicationStop', '指定できる', 'アプリを停止する'), ('DownloadBundle、BeforeInstall、Install', 'BeforeInstall だけ', '取得、バックアップ、配置'), ('AfterInstall、ApplicationStart', '指定できる', '設定の変更、起動'), ('ValidateService、AllowTraffic', 'ValidateService だけ', '応答の確認、ALB に再登録')], hi=4, d='''し BlockTraffic と AllowTraffic は、デプロイグループにロードバランサーを指定したときだけ実行されます。前後には、Before と After のフックも使えます。
ほ ECS の標準機能のブルー/グリーンデプロイは、AppSpec ファイルを使いません。フックは、ECS サービスのデプロイの設定に書きます。
試 「配置の前に、現在のファイルをバックアップする」→ BeforeInstall、「ファイルのアクセス許可を変更する」→ AfterInstall です。
注 ロードバランサーを指定しないと、停止中のサーバーにもリクエストが送られます。インプレースデプロイでも、ALB を指定します。'''),
 quiz=[('EC2 とオンプレミスのサーバーで、同じアプリを動かしている。停止・配置・起動・確認を同じ手順で自動化し、確認に失敗したら残りのサーバーに進まないようにしたい。どうするか。', [('CodeDeploy エージェントを両方に導入し、AppSpec ファイルのフックに確認のスクリプトを書く', '両方のサーバーで同じ手順を実行します。確認に失敗すると、残りのデプロイが停止します。'), ('EC2 Image Builder で AMI を作成し、インスタンスの更新で入れ替える', 'インスタンスの更新は Auto Scaling グループの機能で、オンプレミスのサーバーには使えません。'), ('CodeDeploy のブルー/グリーンデプロイで、新しいサーバーに切り替える', 'ブルー/グリーンデプロイの対象は EC2 だけです。オンプレミスはインプレースだけです。'), ('Systems Manager Run Command で、すべてのサーバーに配布のスクリプトを同時に実行する', '両方に実行できますが、同時に実行すると、確認に失敗する前に全体が更新されます。')], 'CodeDeploy エージェントは、EC2 とオンプレミスの両方で動きます。手順は AppSpec ファイルのフックに書きます。'), ('CodeDeploy のインプレースデプロイで、新しいバージョンの起動の後に /health を確認し、応答が異常ならそのインスタンスを失敗にしたい。どのイベントにスクリプトを指定するか。', [('ValidateService', 'アプリの起動の後に実行されるイベントです。スクリプトが 0 以外で終了すると、失敗になります。'), ('AfterInstall', 'ファイルの配置の直後で、新しいバージョンはまだ起動していません。'), ('AllowTraffic', 'CodeDeploy が ALB に再登録するイベントです。スクリプトは指定できません。'), ('ApplicationStop', '配置の前に実行されます。使われるスクリプトも、前回のリビジョンの内容です。')], '起動した後の確認は、ValidateService で行います。失敗したインスタンスは、ALB に再登録されません。')]),

dict(skill='1.4.3',
 t='CodeDeploy の失敗を、|ライフサイクルイベント|から調べる',
 wrong='原因を調べずに再デプロイする',
 right='最初に失敗したイベントを調べる',
 need='失敗したデプロイの原因を 10\xa0分以内に特定し、同じ失敗を繰り返さないようにしたい',
 cmp='''
 u=users:担当者 | d=codedeploy:AWS CodeDeploy／HEALTH_CONSTRAINTS | e=ec2:Amazon EC2／1 台目
 . | v+=ci-list:ライフサイクルイベント／すべてスキップ | a+=codedeploy:CodeDeploy エージェント／停止中
 [cloud] d e v a
 - u>d bad 再デプロイ; d>e bad 毎回失敗
 + u>d 失敗を確認; d>v 最初の 1 台; v>a 原因; a>e 起動''',
 prob='画面には HEALTH_CONSTRAINTS としか表示されない。原因を調べずに 6\xa0回デプロイし直し、3\xa0時間たっても解決しなかった',
 key='「すべてのライフサイクルイベントがスキップされた」→ エージェント・443\xa0番ポート・インスタンスプロファイルを確認',
 kw=('AllowTraffic で失敗したが、デプロイのログにエラーがない', 'ロードバランサーのヘルスチェックの設定', 'パス・ポート・しきい値の誤りで、合格しない'),
 d='''場 14 台への配布は、4 時間から 26 分になりました。ところが翌週のデプロイは 1 台目で失敗し、残りの 13 台は古いバージョンのままでした。
場 原因は、1 台目の CodeDeploy エージェントの停止でした。ディスクの空き容量が不足していました。イベントを確認してから 9 分で特定できました。
し CodeDeploy は、前回失敗したインスタンスから先にデプロイします。再実行しても、必ず同じインスタンスで失敗します。
ほ 自動ロールバックは、前のリビジョンをもう一度デプロイする機能です。エージェントが停止したインスタンスでは、ロールバックも失敗します。
試 「InvalidSignatureException で失敗する」→ インスタンスの時刻のずれが原因です。Amazon Time Sync Service で時刻を同期します。
注 エージェントのログは、インスタンスのディスクにあります。原因を特定する前に、異常なインスタンスを終了しないでください。''',
 fig=dict(title='CodeDeploy が失敗した|イベント|から、確認する対象を決める', g='''
 u=users:基盤チーム | d=codedeploy:AWS CodeDeploy／イベントの一覧 | a=codedeploy:CodeDeploy エージェント／動作と接続 | r=role:IAM ロール／インスタンスプロファイル | s=s3:Amazon S3／アプリの ZIP
 . | b=alb:Application Load Balancer／ヘルスチェック | c=ci-code:在庫管理アプリ／フックのスクリプト | . | .
 [acct 本番アカウント] d a r c b [acct ツールアカウント] s [ec2 EC2 インスタンス] a c
 u>d 1; a>d 2; a>r; r>s 3; a>c 4; b>c 5''', steps=['デプロイの詳細で、最初に失敗したインスタンスのイベントを確認します。', 'すべてスキップなら、エージェントが動作し、443\xa0番ポートで接続できるかを確認します。', 'DownloadBundle の失敗なら、ロールの S3 の権限と、バケットのリージョンを確認します。', 'フックの失敗なら、スクリプトの終了コードと、ログの最後の部分を確認します。', 'AllowTraffic の失敗なら、ALB のヘルスチェックのパスとポートを確認します。'], d='''し 前のイベントの終了から 5 分以内に次のイベントが始まらないと、デプロイは失敗します。始まった後の上限は、1 つのイベントで 1 時間です。
し メモリかディスクの不足で、エージェントが停止することがあります。設定の `max_revisions` を小さくすると、保存する過去のリビジョンが減ります。
ほ CloudTrail に記録されるのは、`CreateDeployment` などの API の呼び出しです。スクリプトの失敗の原因は、エージェントのログで調べます。
試 「NAT ゲートウェイのない VPC で、すべてのイベントがスキップされる」→ `codedeploy` と `codedeploy-commands-secure` のエンドポイントを作成します。
注 インスタンスプロファイルを後から関連付けたときは、インスタンスを再起動します。ZIP のバケットは、EC2 と同じリージョンに置きます。'''),
 code=dict(title='失敗したインスタンスとイベントを、|AWS CLI| で調べる', sec='AWS CLI ・ AWS CodeDeploy', cap='失敗したインスタンスのイベントの結果と、エージェントの状態を確認するコマンド', lang='bash', src='''# 1. 失敗したインスタンスを一覧にする
aws deploy list-deployment-targets \\
  --deployment-id d-9X1ABCDEF \\
  --target-filters TargetStatus=Failed

# 2. そのインスタンスの、イベントごとの結果を見る
aws deploy get-deployment-target \\
  --deployment-id d-9X1ABCDEF --target-id i-0abc1234 \\
  --query "deploymentTarget.instanceTarget.lifecycleEvents[].
    [lifecycleEventName, status,
     diagnostics.errorCode, diagnostics.logTail]"

# 3. インスタンスに接続し、エージェントを確認する
sudo systemctl status codedeploy-agent
sudo tail -n 50 \\
  /var/log/aws/codedeploy-agent/codedeploy-agent.log
curl -sS -o /dev/null -w "%{http_code}\\n" \\
  https://codedeploy.ap-northeast-1.amazonaws.com''', marks=[(4, 'Failed', '失敗したインスタンスだけを表示します。'), (10, 'status', 'すべて Skipped なら、エージェントが処理を始めていません。'), (14, 'codedeploy-agent', '停止していたら、原因を直して起動し、再デプロイします。')], d='''し `logTail` には、スクリプトの出力の最後の 4 KB が入ります。全体は `/opt/codedeploy-agent/deployment-root/` の `logs/scripts.log` にあります。
し `errorCode` は、ScriptMissing・ScriptNotExecutable・ScriptTimedOut・ScriptFailed などです。
ほ インスタンスへの接続には、Session Manager を使います。SSH の 22 番ポートを開放する必要がありません。
試 「スクリプトが起動した処理は正常なのに、ScriptTimedOut になる」→ バックグラウンドの処理の標準出力と標準エラー出力を、`/dev/null` などに変更します。
注 curl で数字のコードが返れば、443 番ポートで接続できています。応答がなければ、ルートテーブルとセキュリティグループを確認します。'''),
 table=dict(title='|エラーの表示|から、CodeDeploy の失敗の原因を特定する', cols=['エラーの表示', '主な原因', '対処'], rows=[('HEALTH_CONSTRAINTS・すべてスキップ', 'エージェントの停止、443\xa0番ポートの遮断', 'エージェントと経路を直す'), ('DownloadBundle の失敗', 'インスタンスプロファイルの S3 の権限不足', 'ロールのポリシーで許可する'), ('specified file already exists', '配置先に、手作業で置いたファイルがある', 'file_exists_behavior を指定する'), ('ScriptTimedOut', 'バックグラウンドの処理が、出力を閉じない', '出力を /dev/null に変更する'), ('AllowTraffic の失敗（ログなし）', 'ALB のヘルスチェックの設定の誤り', 'パス・ポート・しきい値を直す')], hi=0, d='''し `file_exists_behavior` の値は、DISALLOW（既定。失敗にする）、OVERWRITE（上書きする）、RETAIN（既存のファイルを残す）の 3 つです。
ほ HEALTH_CONSTRAINTS_INVALID は、開始の前に、最小の正常ホスト数を満たせないときのエラーです。デプロイ設定か、インスタンスの台数を見直します。
試 「一部のインスタンスを停止した後から、デプロイが失敗する」→ 停止中のインスタンスは、失敗と同じ扱いです。起動するか、対象のタグを外します。
注 1 台ずつのデプロイでは、最後の 1 台だけが失敗しても、全体は成功と表示されます。インスタンスごとの結果も確認します。'''),
 quiz=[('CodeDeploy で EC2 にデプロイすると、1\xa0台ですべてのライフサイクルイベントがスキップされ、全体は HEALTH_CONSTRAINTS で失敗した。前回までは成功していた。最初に確認するものはどれか。', [('そのインスタンスで CodeDeploy エージェントが動作し、443\xa0番ポートで CodeDeploy に接続できるか', 'イベントが 1\xa0つも始まっていないので、エージェントが処理を受け取れていません。'), ('AppSpec ファイルの ValidateService のスクリプトが、0 以外で終了していないか', 'その場合は、前のイベントが成功し、ValidateService だけが失敗と表示されます。'), ('ALB のヘルスチェックのパスとポートが、新しいバージョンと合っているか', 'ヘルスチェックの誤りでは、最後の AllowTraffic で失敗します。'), ('デプロイ設定の最小の正常ホスト数が、インスタンスの台数より多くないか', 'その場合は、デプロイを開始できず、HEALTH_CONSTRAINTS_INVALID になります。')], 'すべてのイベントがスキップされたときは、エージェントの状態・443\xa0番ポート・インスタンスプロファイルを確認します。'), ('ALB を使う EC2 のデプロイが、AllowTraffic で失敗した。それより前のイベントはすべて成功し、デプロイのログにエラーはない。原因として、最も可能性が高いものはどれか。', [('ターゲットグループのヘルスチェックのパスが、新しいバージョンでは存在しない', 'ヘルスチェックに合格しないため、ALB への再登録が終わりません。スクリプトのエラーは記録されません。'), ('CodeDeploy エージェントが停止している', 'エージェントが停止していれば、前のイベントも成功しません。'), ('インスタンスプロファイルに、S3 の読み取りの権限がない', 'アーティファクトを取得できず、DownloadBundle で失敗します。'), ('ApplicationStart のスクリプトが、制限時間内に終わらない', 'ApplicationStart のイベントに、ScriptTimedOut が記録されます。')], 'AllowTraffic だけが失敗し、ログにエラーがないときは、ロードバランサーのヘルスチェックの設定を確認します。')]),

dict(skill='1.4.4 1.4.K1',
 t='|ECS のブルー/グリーンデプロイ|で、公開の前に検証する',
 wrong='新しいタスクをすぐに公開する',
 right='検証してから本番を切り替える',
 need='カートの新しいバージョンを、会員に公開する前に本番環境で検証し、異常があればすぐに戻したい',
 cmp='''
 u=users:会員 | b=alb:Application Load Balancer／リクエストの振り分け | . | o=ecs:Amazon ECS／前のバージョン
 . | t+=lambda:AWS Lambda／割引のテスト | . | g=ecs:Amazon ECS／新しいバージョン
 [cloud] b o t g
 - u>b; b>o; b>g bad すぐに公開
 + u>b; b>o 公開中; t>b; b>g dash 検証だけ''',
 prob='本番環境だけの設定の誤りで、カートの割引が適用されなかった。前のバージョンに戻すまでの 14\xa0分間に、830\xa0件の注文の金額が誤っていた',
 key='「公開の前に、本番環境で検証する」→ ECS のブルー/グリーンデプロイと、テストリスナー・ライフサイクルフック',
 kw=('一部の会員だけに公開して確認し、異常がなければ残りを切り替えたい', 'ECS のカナリアデプロイ', '最初に切り替える割合の既定は 5%、待機は 10\xa0分'),
 d='''場 在庫管理アプリへの配布は安定しました。次は、ECS のカートです。ローリングデプロイで、タスクを少しずつ入れ替えていました。
場 検証環境では正しかった割引が、本番環境では適用されませんでした。新しいタスクは、ヘルスチェックに合格した直後から会員に公開されていました。
し ECS の標準機能だけで、ブルー/グリーン・カナリア・リニアを使えます。CodeDeploy は不要です。
し ECS がトラフィックを自動で切り替えるのは、ALB・NLB、Service Connect、VPC Lattice を使うサービスです。ALB では、2 つのターゲットグループを用意します。
ほ デプロイサーキットブレーカーは、起動に失敗するタスクを検出して戻します。使えるのはローリングデプロイだけで、割引の計算の誤りは検出しません。
試 「ヘルスチェックには合格するが、処理の結果が誤っている」→ フックの Lambda で、公開の前に結果を確認します。
注 切り替えの前後は、2 つのバージョンが同じ DynamoDB のテーブルを使います。項目の形式は、どちらのバージョンでも読み書きできるようにします。''',
 fig=dict(title='|テストリスナー|で検証してから、本番リスナーを切り替える', g='''
 u=users:会員 | a=alb:Application Load Balancer／本番とテストのリスナー | . | b=ecs:Amazon ECS／ブルーのタスク | .
 . | l=lambda:AWS Lambda／割引のテスト | . | g=ecs:Amazon ECS／グリーンのタスク | .
 o=users:基盤チーム | s=ecs:Amazon ECS／サービスのデプロイ | . | . | w=cloudwatch:CloudWatch アラーム／5xx とレイテンシー
 [acct 本番アカウント] a l s b g w
 u>a; a>b; s>g 1; s>l 2; l>a 3; o>s 4; a>g 5; w>s 6 dash''', steps=['ECS が、グリーンのタスクをブルーと同じ数だけ起動します。まだ会員には公開しません。', 'ECS が、テストリスナーをグリーンに切り替え、フックで Lambda を呼び出します。', 'Lambda が、テストリスナーを経由してグリーンに注文を送り、割引の金額を確認します。', '大きな変更では、PAUSE のフックで待機します。担当者が確認して再開します。', 'ECS が、本番リスナーをグリーンに切り替えます。ブルーのタスクは、15\xa0分間残します。', '15\xa0分のベイク時間にアラームが発生すると、本番リスナーをブルーに戻します。'], d='''し PAUSE のフックの既定のタイムアウトは 24 時間、タイムアウト時の動作の既定はロールバックです。担当者は `ContinueServiceDeployment` で再開します。
し フックは、タスクの起動の前後、テストのトラフィックの切り替えの前後、本番の切り替えの前後など、8 つの段階に設定できます。
ほ CodePipeline の手動承認は、デプロイを始める前に待機します。本番環境で動くグリーンを見て判断するには、PAUSE のフックを使います。
試 「切り替えの直後に異常が見つかった。タスクの起動を待たずに戻したい」→ ベイク時間の間は、ブルーのタスクが残っているので、すぐに戻せます。
注 テストの注文は、本番のデータに保存されます。テスト用の会員で実行し、集計の対象から外します。'''),
 code=dict(title='ECS サービスに、|ブルー/グリーンデプロイとフック|を設定する', sec='CloudFormation ・ Amazon ECS', cap='テストの後に本番リスナーを切り替え、15\xa0分間アラームを監視するテンプレート（抜粋）', lang='yaml', src='''CartService:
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
          RoleArn: !GetAtt EcsLbRole.Arn''', marks=[(6, 'Bake', '本番の切り替えの後、ブルーのタスクを 15\xa0分間残します。'), (12, 'POST_TEST', 'テストリスナーを切り替えた後に、Lambda を呼び出します。'), (20, 'TestListenerRule', '検証用のリスナールールです。会員のリクエストは届きません。')], d='''し PAUSE のフックは、`LifecycleHooks` に `TargetType: PAUSE` と、`PRE_PRODUCTION_TRAFFIC_SHIFT` などの段階を書いて追加します。
し `HookRole` は ECS が Lambda を呼び出すロール、`EcsLbRole` は ECS がリスナールールとターゲットグループを変更するロールです。
ほ CodeDeploy で ECS をデプロイする構成では、`DeploymentController` を `CODE_DEPLOY` にし、AppSpec ファイルとデプロイグループを作成します。
試 「最初に 10% だけ切り替え、10 分後に残りを切り替える」→ `Strategy` を `CANARY` に変更し、割合と待機時間を指定します。
注 `Rollback: true` がないと、アラームが発生してもデプロイが失敗になるだけです。前のバージョンには戻りません。'''),
 table=dict(title='ECS の|デプロイ戦略|を、公開の方法とコストで選ぶ', cols=['戦略', '新しいバージョンの公開', '追加のタスク', 'ロールバック'], rows=[('ローリング', '起動したタスクから順番に', '割合で調整', '前のタスクを起動し直す'), ('ブルー/グリーン', '検証の後に 100%', '同じ数', '**トラフィックを戻すだけ**'), ('カナリア', '一部を公開し、待機の後に残り', '同じ数', '**トラフィックを戻すだけ**'), ('リニア', '同じ割合ずつ、一定の間隔で', '同じ数', '**トラフィックを戻すだけ**')], hi=1, d='''し ローリングデプロイの既定は、最小の正常率 100%、最大 200% です。最大を 150% にすると、追加のタスクを半分に抑えられます。
ほ Lambda では、CodeDeploy がエイリアスの加重を変更して、カナリアかリニアで切り替えます。事前に起動するタスクがないので、待機のコストは増えません。
試 「追加のコストを最小にし、起動に失敗したら自動で戻す」→ ローリングデプロイとデプロイサーキットブレーカーです。
注 カナリアとリニアも、テストリスナーがなければ、検証の前に一部の利用者へ公開されます。公開の前に検証するなら、テストリスナーとフックを設定します。'''),
 quiz=[('ECS のサービスを更新する。新しいバージョンを、利用者のリクエストを送る前に本番環境で自動テストし、失敗したら公開せずに終了したい。運用の負担は最小にしたい。どうするか。', [('ECS のブルー/グリーンデプロイで、テストリスナーと、Lambda を呼び出すライフサイクルフックを設定する', 'テストリスナーで検証し、失敗すると本番リスナーを切り替えません。ECS の標準機能だけで実現できます。'), ('ローリングデプロイで、デプロイサーキットブレーカーと自動ロールバックを有効にする', '起動の失敗は検出できますが、起動したタスクはテストの前に公開されます。'), ('ECS のカナリアデプロイで 5% に公開し、CloudWatch アラームで異常を検出する', '5% の利用者には、テストの前に公開されます。'), ('2\xa0つの ECS サービスを作成し、Route 53 の加重ルーティングで切り替える', 'サービスの作成・検証・切り替えを自社で管理するので、運用の負担が増えます。')], '公開の前に本番環境で検証するときは、ブルー/グリーンデプロイとテストリスナーを使います。'), ('ECS のブルー/グリーンデプロイで、本番リスナーを切り替える前に、担当者がグリーンの画面を確認する。4\xa0時間以内に承認がなければ、元に戻したい。開発の作業を最小にするには、どうするか。', [('PAUSE のライフサイクルフックを追加し、タイムアウトを 240\xa0分、タイムアウト時の動作を ROLLBACK にする', 'コードを書かずに待機できます。担当者が ContinueServiceDeployment で再開し、タイムアウトすると自動で戻ります。'), ('Lambda のライフサイクルフックで承認の状態を確認し、承認されるまで切り替えを待機させる', '実現できますが、承認の画面と、状態を管理する処理を開発する必要があります。'), ('ベイク時間を 240\xa0分にし、その間に担当者が確認する', 'ベイク時間は、本番リスナーを切り替えた後の時間です。すでに利用者に公開されています。'), ('CodePipeline の手動承認アクションを、ECS のデプロイアクションの前に追加する', 'デプロイの前に待機するので、グリーンの画面を確認できません。')], '切り替えの前に人が確認するときは、PAUSE のフックを使います。ベイク時間は、切り替えの後の監視です。')]),

dict(skill='1.4.K1',
 t='|Argo CD|で、4\xa0つの EKS クラスターを Git と同期する',
 wrong='kubectl で 1\xa0つずつ変更する',
 right='Git の変更を自動で同期する',
 need='4\xa0つのクラスターを常に Git のマニフェストと同じ状態にし、手作業の変更は自動で元に戻したい',
 cmp='''
 u=users:基盤チーム | . | . | t=eks:Amazon EKS／東京の 2 つ
 g+=git:GitHub／マニフェスト | a+=eks:Argo CD／自動で同期 | . | o=eks:Amazon EKS／大阪の 2 つ
 [cloud] a t o
 - u>t kubectl; u>o bad 1 つを忘れる
 + u>g 変更; g>a; a>t; a>o''',
 prob='急ぎの修正を 3\xa0つのクラスターに kubectl で適用し、大阪の 1\xa0つを忘れた。大阪に切り替える訓練で、古いバージョンが動いた',
 key='「複数の EKS クラスターを、Git のマニフェストと同じ状態に保つ」→ GitOps。EKS Capabilities の Argo CD',
 kw=('EKS の Pod を、カナリアデプロイで更新したい', 'Argo Rollouts', 'Kubernetes の標準は、ローリング更新と一括の入れ替えだけ'),
 d='''場 カートは、公開の前に検証できるようになりました。次は、検索と推薦のアプリです。東京と大阪の、4 つの EKS クラスターで動いています。
場 基盤チームの 5 人が、それぞれの PC から kubectl で変更していました。誰が何を変更したかの記録も残っていませんでした。
し EKS Capabilities の Argo CD は、AWS が管理するコントロールプレーンで動きます。ノードへのインストールと、バージョンの更新は不要です。
ほ Argo CD を自社でインストールすると、独自のプラグインも使えます。その代わり、更新・冗長化・スケーリングも自社で行います。
試 「前のバージョンに戻し、変更の履歴も残す」→ Git のコミットを取り消します。Argo CD が、4 つのクラスターを前の状態に同期します。
注 EKS のガイドは、本番環境に手動の同期を推奨しています。この会社は、プルリクエストの承認を必須にして、自動の同期を使います。''',
 fig=dict(title='承認した|プルリクエスト|を、4\xa0つの EKS クラスターに反映する', g='''
 . | b=codebuild:AWS CodeBuild／イメージのタグの変更 | . | . | o=eks:Amazon EKS／大阪の 2 クラスター
 g=git:GitHub／マニフェスト | . | a=eks:Argo CD／Git と同期 | . | t=eks:Amazon EKS／東京の 2 クラスター
 u=users:基盤チーム | . | i=idc:IAM Identity Center／サインイン | . | .
 [cloud] b a t o i [acct ツールアカウント] b [acct 本番アカウント] a t o [region 東京リージョン] a t [region 大阪リージョン] o
 b>g 1; u>g 2; g>a 3; a>t 4; a>o; u>i 5; i>a''', steps=['CodeBuild が、イメージのタグを変更するプルリクエストを、GitHub に作成します。', '基盤チームが、変更の内容を確認し、承認してマージします。kubectl は使いません。', 'Argo CD が、main ブランチの変更を検出します。既定では 6\xa0分ごとに確認します。', 'Argo CD が、4\xa0つのクラスターに適用します。手作業の変更も、Git の状態に戻します。', '基盤チームは、IAM Identity Center でサインインし、同期の状態を確認します。'], d='''し 同期先のクラスターは、ARN で登録します。Argo CD を作成したクラスターも、自動では登録されません。
し 大阪のクラスターには、Argo CD のロールのアクセスエントリを作成します。リージョンが違っても、VPC ピアリングは不要です。
ほ CodePipeline の EKS デプロイアクションは、パイプラインの実行のときだけ適用します。その後の手作業の変更は、元に戻しません。
試 「同じアプリを、多数のクラスターに、設定を変えて配布する」→ ApplicationSet で、クラスターごとの Application を自動で作成します。
注 本番環境のアクセスエントリには、`AmazonEKSClusterAdminPolicy` を使いません。名前空間を限定したアクセスポリシーを関連付けます。'''),
 code=dict(title='|Argo CD の Application| で、Git と大阪のクラスターを対応付ける', sec='YAML ・ Argo CD', cap='検索アプリを大阪のクラスターに配布し、Git との差を自動で修正するマニフェスト', lang='yaml', src='''apiVersion: argoproj.io/v1alpha1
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
      selfHeal: true''', marks=[(11, 'overlays/osaka', '共通の設定に、大阪だけの設定を重ねるフォルダです。'), (17, 'prune', 'Git から削除したリソースを、クラスターからも削除します。'), (18, 'selfHeal', 'kubectl で変更されたリソースを、Git の状態に戻します。')], d='''し `destination.name` は、登録したクラスターの名前です。`server` で指定するときは、API の URL でなく、クラスターの ARN を書きます。
し `path` には、Kustomize のフォルダ、Helm チャート、通常の YAML のフォルダを指定できます。`overlays` は、Kustomize の書き方です。
ほ `automated` を書かないと、手動の同期になります。Git との差は画面に表示されますが、担当者が同期を実行するまで適用されません。
試 「データベースの変更が終わってから、アプリを更新する」→ sync wave か PreSync フックで、適用する順番を指定します。
注 自動の同期が有効なときは、Argo CD の画面からのロールバックは既定で拒否されます。Git のコミットを取り消して戻します。'''),
 table=dict(title='4\xa0つの実行環境の|デプロイ方法|を比較する', cols=['実行環境', '主なサービス', '選べるデプロイ方法'], rows=[('EC2・オンプレミス', 'CodeDeploy', 'インプレース。EC2 はブルー/グリーンも可'), ('EC2 Auto Scaling', 'インスタンスの更新', 'ローリング。確認の待機とロールバック付き'), ('ECS', 'ECS の標準機能', 'ローリング、ブルー/グリーン、カナリア、リニア'), ('EKS', 'Argo CD、CodePipeline', 'ローリング。カナリアは Argo Rollouts'), ('Lambda', 'CodeDeploy、AWS SAM', 'カナリア、リニア、一括')], hi=3, d='''し Kubernetes の Deployment のローリング更新では、`maxUnavailable` と `maxSurge` の既定が、どちらも 25% です。
ほ Elastic Beanstalk は、一括・ローリング・追加バッチとローリング・イミュータブル・トラフィック分割の 5 つから選びます。
試 「Lambda の関数を、10 分ごとに 10% ずつ切り替える」→ `CodeDeployDefault.LambdaLinear10PercentEvery10Minutes` です。
注 CodeDeploy は、EKS へのデプロイには対応していません。デプロイ先は、EC2 とオンプレミス・ECS・Lambda の 3 種類です。'''),
 quiz=[('4\xa0つの EKS クラスターを、常に Git のマニフェストと同じ状態に保ちたい。kubectl での変更は自動で元に戻し、GitOps のツールの運用の負担は最小にする。どうするか。', [('EKS Capabilities の Argo CD に 4\xa0つのクラスターを登録し、自動の同期と自己修復を有効にする', 'Argo CD は AWS が運用します。Git との差を検出し、自動で元の状態に戻します。'), ('各クラスターに Helm で Argo CD をインストールし、自己修復を有効にする', '自動で元に戻せますが、4\xa0つの Argo CD の更新と冗長化を自社で行います。'), ('CodePipeline の EKS デプロイアクションで、変更のたびに 4\xa0つのクラスターに適用する', '適用するのは、実行のときだけです。その後の kubectl の変更は元に戻りません。'), ('EKS のコントロールプレーンの監査ログを有効にし、kubectl の変更をアラームで通知する', '変更した人は分かりますが、元の状態に自動では戻りません。')], '複数の EKS クラスターを Git と同じ状態に保つには、GitOps を使います。EKS Capabilities の Argo CD は、AWS が運用します。'), ('CodePipeline の EKS デプロイアクションが、Unauthorized のエラーで失敗する。パイプラインのサービスロールには、eks:DescribeCluster の許可がある。どうするか。', [('クラスターにサービスロールのアクセスエントリを作成し、アクセスポリシーを関連付ける', 'IAM の権限だけでは、クラスターの中を操作できません。Kubernetes の権限は、アクセスエントリで許可します。'), ('ノードの IAM ロールに、eks:DescribeCluster と ECR からの取得の権限を追加する', 'クラスターを操作するのは、ノードでなく、パイプラインのサービスロールです。'), ('EKS Pod Identity で、アプリの Pod にサービスロールを関連付ける', 'Pod の中のアプリが、AWS の API を呼び出すための機能です。パイプラインの権限は変わりません。'), ('サービスロールの信頼ポリシーに、eks.amazonaws.com を追加する', 'このロールを引き受けるのは CodePipeline です。クラスターの中の権限は変わりません。')], 'EKS のクラスターを操作するには、IAM の権限に加えて、アクセスエントリで Kubernetes の権限を許可します。')]),

dict(skill='1.4.K2',
 t='|S3 と EFS| に保存し、EC2 を入れ替えてもデータを残す',
 wrong='画像をローカルディスクに保存',
 right='用途に合うストレージに保存',
 need='EC2 をいつ入れ替えても、画像・共有ファイル・ログインの状態が失われないようにしたい',
 cmp='''
 o=ec2:Amazon EC2／古い AMI | g=asg:Auto Scaling グループ／インスタンスの更新 | n=ec2:Amazon EC2／新しい AMI
 d-=ebs:Amazon EBS／画像も削除 | s+=s3:Amazon S3／店舗の画像 | e-=ebs:Amazon EBS／画像がない
 g>o 終了; g>n 起動
 - o>d bad 保存; n>e bad
 + o>s 保存; s>n 取得''',
 prob='本番の最初の 3\xa0台を入れ替えると、ローカルディスクに保存していた店舗の画像 9\xa0万枚のうち、2.1\xa0万枚が消えた',
 key='「EC2 を入れ替えてもデータを残す」→ 画像は S3、共有ファイルは EFS、セッションは ElastiCache か DynamoDB',
 kw=('複数の AZ の EC2 から、同じファイルを読み書きしたい', 'Amazon EFS', 'EBS ボリュームを使えるのは、同じ AZ の EC2 だけ'),
 d='''場 4 つの実行環境のデプロイが、自動になりました。最後に、後回しにしていた在庫管理アプリの本番の 14 台を、新しい AMI に入れ替えます。
場 3 台を入れ替えると、店舗から「画像が表示されない」と連絡がありました。事前の調査で見落とした画像です。チェックポイントで待機中の更新を止めました。
し EBS のルートボリュームは、既定ではインスタンスの終了と同時に削除されます。`DeleteOnTermination` の既定が true のためです。
ほ 起動のたびに、ユーザーデータで S3 から画像をコピーする方法もあります。ただし、起動が遅くなり、EC2 で更新した画像は S3 に反映されません。
試 「期限が過ぎたセッションを、自動で削除する」→ DynamoDB の TTL か、ElastiCache のキーの有効期限を使います。
注 残りの 11 台は、先に画像を S3 にコピーし、アプリの保存先も変更します。その後で、インスタンスの更新を新しく開始します。''',
 fig=dict(title='EC2 には、|再作成できるファイル|だけを保存する', g='''
 u=users:店舗の担当者 | b=alb:Application Load Balancer／振り分け | e=ec2:Amazon EC2／在庫管理アプリ | . | r=elasticache:Amazon ElastiCache／セッション
 . | . | a=asg:Auto Scaling グループ／インスタンスの更新 | . | f=efs:Amazon EFS／帳票のひな形
 . | . | . | . | s=s3:Amazon S3／店舗の画像
 [acct 本番アカウント] b e a r f s [vpc] b e a r f
 u>b 1; b>e; e>r 2; e>f 3; e>s 4; u>s 5; a>e 6''', steps=['ALB が、2\xa0つの AZ の EC2 にリクエストを振り分けます。', 'EC2 は、ログインの状態を ElastiCache に保存します。別の EC2 も同じ状態を使えます。', '帳票のひな形は、EFS に保存します。すべての EC2 が、同じファイルを読み書きします。', '店舗の画像は、S3 に保存します。バージョニングで、誤った削除から復元できます。', '画像の表示では、店舗の端末が、署名付き URL で S3 から直接取得します。', 'インスタンスの更新で EC2 を入れ替えます。データは、EC2 の外に残ります。'], d='''し EFS には、AZ ごとに作成したマウントターゲットから、2049 番ポートの NFS で接続します。接続元は、EC2 のセキュリティグループに限定します。
し ElastiCache は、別の AZ にレプリカを作成し、自動フェイルオーバーを有効にします。1 台の障害で、全員がログアウトされるのを防ぎます。
ほ EBS のマルチアタッチで共有できるのは、同じ AZ の 16 台までです。io1 か io2 と、クラスター対応のファイルシステムが必要です。
試 「数百万枚の画像を、最も低いコストで保存する」→ EFS でなく S3 です。アプリは、S3 の API で読み書きします。
注 署名付き URL は、期限が切れるまで、URL を知っている人なら誰でも使えます。有効期間を短くします。'''),
 code=dict(title='ECS のタスクに、|EFS のアクセスポイント|をマウントする', sec='CloudFormation ・ ECS と EFS', cap='帳票のタスクが、EFS のひな形を読み取り専用で使うためのタスク定義', lang='yaml', src='''ReportTask:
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
            ReadOnly: true''', marks=[(11, 'TransitEncryption', '通信を暗号化します。IAM の認可を使うときは必須です。'), (13, 'AccessPointId', '帳票のタスクが使うフォルダとユーザーを固定します。'), (21, 'ReadOnly', 'コンテナからの書き込みを禁止します。')], d='''し `IAM: ENABLED` では、タスクロールの権限で接続します。読み取りには `elasticfilesystem:ClientMount`、書き込みには `ClientWrite` が必要です。
し Fargate の一時ストレージは、既定で 20 GiB、最大で 200 GiB です。タスクが停止すると、内容は失われます。
ほ EKS の Pod では、EFS CSI ドライバーで共有のボリュームを使います。EBS CSI ドライバーのボリュームは、1 つの AZ の中だけで使えます。
試 「タスクが EFS に接続できず、起動に失敗する」→ マウントターゲットのセキュリティグループで、2049 番ポートを許可します。
注 アクセスポイントを指定するときは、`RootDirectory` を省略するか `/` にします。別の値を指定すると、エラーになります。'''),
 table=dict(title='データの種類から、|ストレージ|を選ぶ', cols=['ストレージ', '保存するデータ', '複数の EC2 での共有', 'EC2 を入れ替えたとき'], rows=[('インスタンスストア', '一時ファイル、キャッシュ', 'できない', '失われる'), ('Amazon EBS', 'データベース、OS', '同じ AZ の中だけ', 'アタッチし直す'), ('Amazon EFS', '複数の EC2 が更新するファイル', '複数の AZ から同時に使える', '**そのまま使える**'), ('Amazon S3', '画像、ログ、アーティファクト', 'S3 の API で使える', '**そのまま使える**'), ('ElastiCache、DynamoDB', 'セッション', '各サービスの API で使える', '**そのまま使える**')], hi=3, d='''し S3 では、オブジェクトの全体を置き換えます。ファイルの一部だけを何度も更新するアプリには、EFS か EBS を使います。
ほ Mountpoint for Amazon S3 を使うと、バケットをフォルダのように読み取れます。ただし、既存のファイルの一部だけを変更することはできません。
試 「Active Directory で認証する Windows のアプリの、共有フォルダを移行する」→ Amazon FSx for Windows File Server です。
注 インスタンスストアのデータは、インスタンスの停止と終了で失われます。再起動では失われません。'''),
 quiz=[('複数の AZ の EC2 で動く Linux のアプリが、同じフォルダのファイルを読み書きする。EC2 は毎週、新しい AMI に入れ替える。アプリの変更を最小にするには、ファイルをどこに保存するか。', [('Amazon EFS のファイルシステムを、すべての EC2 にマウントする', '複数の AZ の EC2 から同時に、通常のファイルとして読み書きできます。'), ('io2 の EBS ボリュームを、マルチアタッチですべての EC2 に接続する', 'マルチアタッチを使えるのは、同じ AZ の EC2 だけです。'), ('Amazon S3 のバケットに保存し、AWS SDK で読み書きする', 'データは残りますが、ファイルの処理を S3 の API に変更する必要があります。'), ('各 EC2 の EBS のスナップショットを毎晩作成し、新しい EC2 で復元する', '昼の間の変更が失われます。複数の EC2 で、同じファイルを共有することもできません。')], '複数の AZ の EC2 で同じファイルを読み書きするときは、EFS を使います。アプリは、通常のフォルダとして使えます。'), ('EC2 を入れ替えるたびに、利用者がログアウトされる。セッションは各 EC2 のメモリに保存し、ALB のスティッキーセッションを有効にしている。どうするか。', [('セッションを、ElastiCache か DynamoDB に保存する', '元の EC2 が終了しても、別の EC2 が同じセッションを取得できます。'), ('スティッキーセッションの Cookie の有効期間を、1\xa0日から 7\xa0日に延長する', '送信先の EC2 が終了すると、そのメモリのセッションは失われます。'), ('ターゲットグループの登録解除の遅延を、300\xa0秒から 3,600\xa0秒に延長する', '処理中のリクエストの完了を待つ時間です。EC2 が終了すると、セッションは失われます。'), ('インスタンスの更新の最小の正常率を、90% から 100% に変更する', '処理できる台数は減りませんが、終了した EC2 のセッションは引き継がれません。')], 'セッションを EC2 の外に保存すると、どの EC2 でも処理できます。スティッキーセッションだけでは、EC2 の終了に対応できません。')])]
SERVICES = [('asg', 'Amazon EC2 Auto Scaling', 'インスタンスの更新で、EC2 を新しい AMI に入れ替える'),
 ('codedeploy', 'AWS CodeDeploy', 'EC2・オンプレミス・Lambda へ、フック付きでデプロイする'),
 ('ecs', 'Amazon ECS', 'ブルー/グリーンデプロイで、公開の前に検証する'),
 ('eks', 'Amazon EKS', 'Argo CD で、クラスターを Git と同期する'),
 ('lambda', 'AWS Lambda', 'ライフサイクルフックで、新しいバージョンをテストする'),
 ('ssm', 'AWS Systems Manager', 'CodeDeploy エージェントを、導入して更新する'),
 ('efs', 'Amazon EFS', '複数の AZ の EC2 と ECS で、ファイルを共有する'),
 ('iam', 'AWS IAM', '実行環境ごとのロールで、アーティファクトの取得を許可する')]
SOURCES = ['https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-instance-refresh.html|EC2 Auto Scaling：インスタンスの更新',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-refresh-rollback.html|EC2 Auto Scaling：インスタンスの更新のロールバック',
 'https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html|CodeDeploy：AppSpec ファイルのフック',
 'https://docs.aws.amazon.com/codedeploy/latest/userguide/troubleshooting-deployments.html|CodeDeploy：EC2 のデプロイのトラブルシューティング',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-blue-green.html|ECS：ブルー/グリーンデプロイ',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/pause-lifecycle-hooks.html|ECS：PAUSE のライフサイクルフック',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_execution_IAM_role.html|ECS：タスク実行ロール',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/efs-volumes.html|ECS：Amazon EFS のボリューム',
 'https://docs.aws.amazon.com/eks/latest/userguide/argocd-considerations.html|EKS：Argo CD の考慮事項']
