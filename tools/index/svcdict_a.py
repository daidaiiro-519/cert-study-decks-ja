# -*- coding: utf-8 -*-
"""サービス辞書（その1：コンピューティング〜ネットワーク）。1 サービス = 1 つの add。
add(id, ひとことで, しくみ, 使う場面[…], 問題文の言葉[…], 違い[(相手の id か名前, 文)], 構成, 覚えること[…], 公式の URL)
構成： "users:利用者|注文 > *lambda:AWS Lambda|注文の処理 > dynamodb:Amazon DynamoDB|注文の保存"（* はこのサービス、名前|役目。並列の相手は " + " でつなぐ）"""
DICT = {}
def add(id, w, d, u, q, v, f, n, url): DICT[id] = dict(w=w, d=d, u=u, q=q, v=[list(x) for x in v], f=f, n=n, url=url)
G = 'https://docs.aws.amazon.com/'

add('ec2', '仮想サーバー（インスタンス）を、必要な台数だけ起動する', 'OS から上を自分で管理します。CPU とメモリの組み合わせ（インスタンスタイプ）と、元になる AMI を選んで起動します。',
 ['OS やミドルウェアを自由に設定したい', '長時間、常に動く処理', 'オンプレミスのサーバーをそのまま移行する'], ['OS へのアクセスが必要', '特定のソフトウェアのライセンス', '常時稼働'],
 [('lambda', 'Lambda はサーバーの管理がなく、イベントのたびに実行する'), ('fargate', 'Fargate はコンテナを、サーバーの管理なしで動かす')],
 'users:利用者|アクセス > alb:ALB|振り分け > *ec2:Amazon EC2|Web サーバー > rds:Amazon RDS|注文の DB', ['料金は、オンデマンド・Savings Plans・リザーブド・スポットから選ぶ', 'AWS へのアクセスは、アクセスキーでなく IAM ロールで許可する', 'メモリとディスクの使用率は、CloudWatch エージェントを入れて送る'], G + 'AWSEC2/latest/UserGuide/concepts.html')
add('asg', 'EC2 の台数を、負荷や時刻に合わせて自動で増減する', '最小・希望・最大の台数を決め、スケーリングポリシーで増減します。異常なインスタンスは、終了して新しく起動します。',
 ['アクセスの増減に合わせて台数を変えたい', '壊れたインスタンスを自動で置き換えたい', '複数の AZ に均等に置きたい'], ['需要に合わせて自動で増減', 'CPU 使用率を 50% に保つ', '毎朝 9 時に増やす'],
 [('elb', 'ELB は届いたリクエストを振り分ける。台数は変えない'), ('ec2', 'ECS・DynamoDB・Aurora などの増減は、Application Auto Scaling が行う')],
 'elb:ELB|リクエストを振り分け > *asg:Auto Scaling グループ|2〜10 台に増減 > cloudwatch:CloudWatch|CPU 使用率', ['ターゲット追跡：目標の値を保つ。迷ったら最初に選ぶ', 'スケジュール：時刻が決まっている。予測：周期がある', '起動が遅いなら、ウォームプールで待機させる'], G + 'autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html')
add('lambda', 'サーバーを用意せずに、イベントのたびにコードを実行する', 'S3 への保存、API の呼び出し、キューへの到着などをきっかけに関数が動きます。料金は、リクエストの数と、実行時間×メモリで決まります。',
 ['ときどき起きる短い処理', 'サービスとサービスの間のつなぎ', '運用の手間を最小にしたい API'], ['サーバーを管理しない', 'イベント駆動', '実行した分だけ課金'],
 [('fargate', '30 分を超える処理や、常に動くコンテナは Fargate'), ('sfn', '複数の関数の順序・分岐・再試行は Step Functions'), ('ec2', 'OS の設定が必要なら EC2')],
 'users:利用者|注文 > apigw:API Gateway|API の入り口 > *lambda:AWS Lambda|注文の処理 > dynamodb:DynamoDB|注文の保存', ['タイムアウトの上限は 30 分（1,800 秒）。2026 年 11 月に 15 分から延長', 'メモリは 128 MB〜10,240 MB。増やすと CPU も増える', '同時実行数は、リージョンごとに既定で 1,000'], G + 'lambda/latest/dg/welcome.html')
add('batch', '大量のバッチジョブを、順番待ちと台数の調整つきで実行する', 'ジョブキューに入れたジョブを、優先度に合わせて、EC2・スポット・Fargate のコンピューティング環境で動かします。',
 ['何時間もかかる計算を大量に流す', 'スポットを使って安く処理する'], ['大量の独立したジョブ', 'ジョブキュー', 'バッチコンピューティング'], [('lambda', 'Lambda は 1 回 30 分まで。短い処理向き'), ('emr', 'EMR は Spark・Hadoop の分散処理')],
 's3:Amazon S3|入力データ > *batch:AWS Batch|ジョブを実行 > ec2:EC2 スポット|計算', ['ジョブ定義・ジョブキュー・コンピューティング環境の 3 つで組む'], G + 'batch/latest/userguide/what-is-batch.html')
add('beanstalk', 'コードを渡すだけで、Web アプリの環境をまとめて作る', 'EC2・Auto Scaling・ELB などを自動で用意します。作られたリソースは自分のアカウントにあり、設定を変えられます。',
 ['開発者がインフラを意識せずにデプロイしたい'], ['コードをアップロードするだけ', 'リソースの制御は残したい'], [('cfn', 'CloudFormation は、あらゆるリソースをテンプレートで定義する'), ('ecs', 'コンテナを細かく管理するなら ECS')],
 'ci-code:アプリのコード|アップロード > *beanstalk:Elastic Beanstalk|環境を作成 > ec2:Amazon EC2|アプリを実行', ['デプロイの方式：all at once・ローリング・イミュータブル・Blue/Green', 'サービス自体は無料。作ったリソースに課金'], G + 'elasticbeanstalk/latest/dg/Welcome.html')
add('sam', 'サーバーレスのアプリを、短いテンプレートで定義してデプロイする', 'CloudFormation の拡張です。関数・API・テーブルを数行で書き、sam build・sam deploy で反映します。手元での実行もできます。',
 ['Lambda と API をコードで管理したい', '手元で関数を試したい'], ['サーバーレスアプリのテンプレート', 'sam local', '段階的なデプロイ'], [('cfn', 'SAM のテンプレートは、CloudFormation に変換されて実行される'), ('cdk', 'CDK は TypeScript や Python などの言語で書く')],
 'ci-code:template.yaml|SAM で記述 > *sam:AWS SAM|変換とデプロイ > lambda:AWS Lambda|関数', ['先頭に Transform: AWS::Serverless-2016-10-31 が必要', 'DeploymentPreference で、カナリアやリニアのデプロイができる'], G + 'serverless-application-model/latest/developerguide/what-is-sam.html')
add('outposts', 'AWS の機器を自社のデータセンターに置き、同じ API で使う', 'AWS が管理するラックやサーバーを社内に設置し、EC2・EBS・ECS などを動かします。親のリージョンに接続して管理します。',
 ['データを社内に置く必要がある', '社内の機器と、とても低いレイテンシーで通信したい'], ['オンプレミスに置く', 'データレジデンシー', '同じ API'], [('localzones', 'Local Zones は、都市の近くにある AWS の設備を使う')],
 'onprem:社内のシステム|工場の機器 > *outposts:AWS Outposts|社内で EC2 を実行 > g-region:東京リージョン|管理', ['リージョンとの接続（サービスリンク）が必要'], G + 'outposts/latest/userguide/what-is-outposts.html')
add('localzones', '利用者の近くで計算し、レイテンシーを下げる場所', 'Local Zones は大都市の近く、Wavelength は通信会社の 5G ネットワークの中に、EC2 などを置けます。',
 ['数ミリ秒の応答が必要な映像・ゲーム', '5G の端末から低いレイテンシーで使う'], ['1 桁ミリ秒', '特定の都市の利用者', '5G'], [('outposts', 'Outposts は、自社の建物の中に置く'), ('cloudfront', 'CloudFront は、キャッシュと配信で速くする')],
 'users:利用者|都市の近く > *wavelength:Local Zones|EC2 を実行 > g-region:親のリージョン|DB など', ['VPC を拡張して、サブネットを作る'], G + 'local-zones/latest/ug/what-is-aws-local-zones.html')
add('spot', '余っている EC2 の容量を、最大 90% の割引で使う', 'AWS が容量を必要とすると、2 分前の通知の後に中断されます。中断に耐えられる処理に使います。',
 ['中断しても再開できるバッチ', '複数の台数に分けられる処理'], ['中断に耐えられる', '最も安く', 'ステートレス'], [('savingsplans', 'Savings Plans・リザーブドは、1 年か 3 年の約束で割引。中断はない')],
 'batch:AWS Batch|ジョブ > *spot:スポットインスタンス|安く実行 > s3:Amazon S3|途中の結果を保存', ['中断の 2 分前に通知が届く', '複数のインスタンスタイプと AZ に分けると、中断の影響が減る'], G + 'AWSEC2/latest/UserGuide/using-spot-instances.html')
add('imagebuilder', 'AMI とコンテナイメージの作成・テスト・配布を自動化する', 'パイプラインが、元のイメージに設定を加え、テストし、ほかのリージョンやアカウントに配布します。',
 ['最新のパッチを当てた AMI を定期的に作る'], ['ゴールデン AMI', 'イメージの作成を自動化'], [('ssm', 'Patch Manager は、起動中のインスタンスにパッチを当てる')],
 'ci-doc:レシピ|設定とテスト > *imagebuilder:EC2 Image Builder|毎週作成 > ec2:Amazon EC2|新しい AMI で起動', ['レシピ・インフラ設定・配布設定・パイプラインで組む'], G + 'imagebuilder/latest/userguide/what-is-image-builder.html')
add('computeoptimizer', '使用状況から、EC2・EBS・Lambda などの適切な大きさを勧める', 'CloudWatch のメトリクスを分析し、大きすぎる・小さすぎるリソースと、変更した場合の費用を示します。',
 ['大きすぎるインスタンスを見つけたい'], ['ライトサイジング', '適切なインスタンスタイプの推奨'], [('trustedadvisor', 'Trusted Advisor は、費用・セキュリティ・上限などを広くチェックする'), ('costexplorer', 'Cost Explorer は、費用の推移と内訳を見る')],
 'cloudwatch:CloudWatch|使用率 > *computeoptimizer:Compute Optimizer|推奨を作成 > ec2:Amazon EC2|サイズを変更', ['メモリも見て判断させるには、CloudWatch エージェントが必要'], G + 'compute-optimizer/latest/ug/what-is-compute-optimizer.html')
add('ecs', 'AWS 独自の仕組みで、コンテナを配置・実行・管理する', 'タスク定義にイメージ・CPU・メモリ・ロールを書き、サービスが決めた数のタスクを保ちます。動かす場所は EC2 か Fargate です。',
 ['コンテナを、少ない学習コストで本番に出したい', 'ALB とつないだマイクロサービス'], ['コンテナのオーケストレーション', '運用の手間が少ない'], [('eks', 'Kubernetes を使う、ほかの環境にも持ち出すなら EKS'), ('fargate', 'Fargate は ECS・EKS の「動かす場所」。オーケストレーションはしない')],
 'elb:ALB|リクエスト > *ecs:Amazon ECS|注文のサービス > aurora:Amazon Aurora|注文の DB', ['タスクロール：アプリの権限。タスク実行ロール：イメージの取得とログの送信の権限', 'awsvpc モードでは、タスクごとに ENI とセキュリティグループを持つ'], G + 'AmazonECS/latest/developerguide/Welcome.html')
add('eks', 'Kubernetes のコントロールプレーンを、AWS が管理する', 'Kubernetes の標準の API をそのまま使えます。ワーカーは、マネージドノードグループ・Fargate・Auto Mode などから選びます。',
 ['既に Kubernetes を使っている', 'ほかのクラウドやオンプレミスと同じ方法で運用したい'], ['Kubernetes', 'オープンソース', 'マニフェストをそのまま使う'], [('ecs', 'Kubernetes が条件でなければ、ECS のほうが運用が簡単')],
 'elb:ALB|リクエスト > *eks:Amazon EKS|Pod を実行 > rds:Amazon RDS|DB', ['Pod の AWS 権限は、EKS Pod Identity か IRSA で渡す', 'クラスターへのアクセスは、アクセスエントリで管理する'], G + 'eks/latest/userguide/what-is-eks.html')
add('fargate', 'コンテナを、サーバーの管理なしで実行する', 'ECS・EKS のタスクや Pod に必要な CPU とメモリを指定するだけで動きます。EC2 の台数やパッチを管理しません。',
 ['コンテナを使いたいが、EC2 は管理したくない', '台数の増減が読めない'], ['サーバーを管理せずにコンテナ', 'サーバーレスのコンテナ'], [('lambda', 'Lambda は短いイベント処理。Fargate は長く動くコンテナ'), ('ec2', 'GPU やホストの細かい制御が必要なら、EC2 起動タイプ')],
 'elb:ALB|リクエスト > *fargate:AWS Fargate|コンテナを実行 > dynamodb:DynamoDB|データ', ['料金は、vCPU とメモリの量×時間', '中断に耐えられるなら Fargate Spot で安くなる'], G + 'AmazonECS/latest/developerguide/AWS_Fargate.html')
add('ecr', 'コンテナイメージを保存し、脆弱性をスキャンする', 'IAM で権限を管理する、非公開（または公開）のレジストリです。ECS・EKS・Lambda がここからイメージを取得します。',
 ['イメージを安全に保存したい', 'プッシュしたイメージの脆弱性を調べたい'], ['コンテナイメージの保存', 'スキャン', '古いイメージの削除'], [('codeartifact', 'CodeArtifact は、npm・pip・Maven などのパッケージを保存する')],
 'codebuild:CodeBuild|イメージを作成 > *ecr:Amazon ECR|保存とスキャン > ecs:Amazon ECS|取得して実行', ['ライフサイクルポリシーで、古いイメージを自動で削除', 'タグのイミュータブル設定で、上書きを防ぐ', '拡張スキャンは Amazon Inspector が行う'], G + 'AmazonECR/latest/userguide/what-is-ecr.html')

add('s3', '容量を気にせずに、ファイル（オブジェクト）を保存する', 'バケットにオブジェクトを入れ、キー（名前）で読み書きします。3 つ以上の AZ に保存され、99.999999999% の耐久性があります。',
 ['画像・ログ・バックアップの保存', '静的な Web サイト', 'データレイク'], ['オブジェクトストレージ', '容量の上限がない', '耐久性イレブンナイン'], [('ebs', 'EBS は 1 台の EC2 に接続するディスク'), ('efs', 'EFS は複数の EC2 から同時に使う共有フォルダー'), ('glacier', 'めったに読まないデータは Glacier のストレージクラス')],
 'users:利用者|画像を見る > cloudfront:CloudFront|配信 > *s3:Amazon S3|画像を保存', ['新しいオブジェクトは、既定で SSE-S3 により暗号化される', 'ブロックパブリックアクセスは、新しいバケットでは既定で有効', '上書きと削除から守るのはバージョニング。変更を禁止するのはオブジェクトロック', 'アクセスの頻度が読めないなら Intelligent-Tiering'], G + 'AmazonS3/latest/userguide/Welcome.html')
add('glacier', 'めったに読まないデータを、とても安く長期保存する', 'S3 のストレージクラスです。取り出しの速さで、Instant Retrieval・Flexible Retrieval・Deep Archive の 3 つがあります。',
 ['7 年残す監査ログ', '年に 1 回だけ読むデータ'], ['長期のアーカイブ', '取り出しに数時間かかってもよい', '最も安い'], [('s3', '月に 1 回程度読むなら、S3 標準-IA')],
 's3:S3 標準|新しいログ > *glacier:S3 Glacier Deep Archive|90 日後に移行', ['Instant：ミリ秒。Flexible：数分〜12 時間。Deep Archive：12 時間以内（標準）', '最低保存期間は、Instant と Flexible が 90 日、Deep Archive が 180 日', '移行は、ライフサイクルルールで自動にする'], G + 'AmazonS3/latest/userguide/glacier-storage-classes.html')
add('s3tables', 'S3 に、Apache Iceberg の表を最適な形で保存する', 'テーブルバケットに Iceberg の表を置くと、小さなファイルの圧縮や古いスナップショットの削除を自動で行います。',
 ['データレイクの表を、管理の手間なしで速く検索したい'], ['Iceberg', '表の自動メンテナンス'], [('iceberg', '汎用のバケットに置く Iceberg は、圧縮を自分で設定する')],
 'glue:AWS Glue|変換 > *s3tables:Amazon S3 Tables|Iceberg の表 > athena:Amazon Athena|SQL', ['Athena・Redshift・EMR から検索できる'], G + 'AmazonS3/latest/userguide/s3-tables.html')
add('s3vectors', 'ベクトル（埋め込み）を、S3 に安く保存して検索する', 'ベクトル専用のバケットとインデックスを作り、意味の近い物を検索します。常に動くサーバーはありません。',
 ['大量のベクトルを低い費用で保存したい RAG', '検索の頻度が低い'], ['ベクトルを低コストで', '検索の頻度が低い'], [('opensearch', '高い頻度・低いレイテンシーの検索や、キーワードとの併用は OpenSearch')],
 'bedrock:Bedrock|埋め込みを作成 > *s3vectors:S3 Vectors|ベクトルを保存 > bedrock:ナレッジベース|近い文書を検索', ['Bedrock ナレッジベースのベクトルストアに選べる'], G + 'AmazonS3/latest/userguide/s3-vectors.html')
add('ebs', 'EC2 に接続する、ブロックストレージ（ディスク）', '同じ AZ の EC2 に接続して、OS やデータベースのディスクに使います。スナップショットを S3 に取り、別の AZ やリージョンで復元できます。',
 ['EC2 の OS のディスク', 'EC2 の上のデータベース'], ['ブロックストレージ', 'IOPS', 'スナップショット'], [('efs', '複数の AZ・複数の EC2 で共有するなら EFS'), ('instancestore', 'インスタンスストアは速いが、停止するとデータが消える')],
 'ec2:Amazon EC2|DB サーバー > *ebs:Amazon EBS|gp3 のボリューム > s3:スナップショット|増分で保存', ['gp3：汎用。容量と別に IOPS を増やせる。io2：高い IOPS が必要な DB', 'st1・sc1 は、起動ボリュームに使えない', '暗号化は、アカウントとリージョンごとに既定で有効にできる'], G + 'ebs/latest/userguide/what-is-ebs.html')
add('instancestore', 'EC2 のホストに直接つながった、とても速い一時ディスク', 'ネットワークを通らないので IOPS が高い一方、停止・休止・終了、またはハードウェアの故障でデータが消えます。',
 ['一時ファイル、バッファ、キャッシュ', 'レプリカを別に持つ分散 DB'], ['最も低いレイテンシー', '一時的なデータ', '消えてもよい'], [('ebs', '残す必要があるデータは EBS')],
 'ec2:Amazon EC2|計算 > *instancestore:インスタンスストア|一時データ', ['再起動では消えない。停止と終了では消える'], G + 'AWSEC2/latest/UserGuide/InstanceStorage.html')
add('efs', '複数の Linux サーバーから同時に使う、共有ファイルシステム', 'NFS でマウントします。容量は自動で増減し、複数の AZ から同じファイルを読み書きできます。',
 ['複数の EC2・ECS・Lambda でファイルを共有する'], ['共有ファイル', 'NFS', 'Linux', '複数の AZ'], [('fsx', 'Windows（SMB）や Lustre が必要なら FSx'), ('ebs', '1 台だけで使うなら EBS'), ('s3', 'HTTP で読み書きするなら S3')],
 'ec2:EC2（AZ-a）|Web + ec2:EC2（AZ-c）|Web > *efs:Amazon EFS|共有の画像', ['マウントターゲットを AZ ごとに作り、セキュリティグループで TCP 2049 を許可する', 'めったに読まないファイルは、IA・Archive に自動で移せる'], G + 'efs/latest/ug/whatisefs.html')
add('fsx', '業務用のファイルシステムを、マネージドで使う', 'Windows File Server・Lustre・NetApp ONTAP・OpenZFS の 4 種類があります。',
 ['Windows の共有フォルダーを移行する', '機械学習や HPC で大量のデータを高速に読む'], ['SMB・Active Directory → Windows File Server', 'HPC・高いスループット → Lustre'], [('efs', 'Linux の一般的な共有は EFS')],
 'users:社員|共有フォルダー > *fsx:FSx for Windows|SMB で共有 > ds:Directory Service|認証', ['Lustre は S3 のバケットと連携して、データを読み込める'], G + 'fsx/latest/WindowsGuide/what-is.html')
add('sgw', 'オンプレミスから、AWS のストレージを今までの方法で使う', '社内に置いたゲートウェイが、よく使うデータをキャッシュし、実体を AWS に保存します。',
 ['社内のファイルサーバーの容量が足りない', 'テープのバックアップをクラウドに移す'], ['オンプレミスから S3 に', 'NFS・SMB', '仮想テープ'], [('datasync', 'DataSync は、データを転送して移す。使い続けるための入り口ではない')],
 'onprem:社内のサーバー|NFS・SMB > *sgw:Storage Gateway|キャッシュ > s3:Amazon S3|ファイルを保存', ['S3 ファイル・ボリューム・テープの種類がある', 'FSx File Gateway は、新規の受付が終了'], G + 'storagegateway/latest/userguide/WhatIsStorageGateway.html')
add('backup', '複数のサービスのバックアップを、1 か所で計画・管理する', 'バックアッププランで頻度と保存期間を決め、タグで対象を選びます。別のリージョンやアカウントにもコピーできます。',
 ['EBS・RDS・DynamoDB・EFS のバックアップをまとめたい', '監査でバックアップの証明が必要'], ['一元管理', '保存期間のポリシー', '別アカウントにコピー'], [('drs', '数分で復旧したいサーバーは、Elastic Disaster Recovery')],
 'rds:RDS・EBS・EFS|タグで選ぶ > *backup:AWS Backup|毎日取得 > g-region:大阪リージョン|コピー', ['ボールトロックで、保存期間中の削除を防ぐ', 'Backup Audit Manager で、ルールに合っているかを確認する'], G + 'aws-backup/latest/devguide/whatisbackup.html')
add('drs', 'サーバーを AWS に複製し続け、災害のときに数分で起動する', 'ブロック単位で継続的にレプリケーションし、普段は安い待機用のリソースだけを動かします。',
 ['オンプレミスのサーバーを、低い費用で災害対策する'], ['RPO は秒、RTO は分', '継続的なレプリケーション'], [('backup', 'AWS Backup は、決まった時刻のバックアップ'), ('mgn', 'MGN は移行のために使う。しくみは似ている')],
 'onprem:社内のサーバー|複製 > *drs:Elastic Disaster Recovery|待機 > ec2:Amazon EC2|災害のときに起動', ['訓練（ドリル）を、本番に影響なく実行できる'], G + 'drs/latest/userguide/what-is-drs.html')

add('rds', 'リレーショナルデータベースを、マネージドで使う', 'MySQL・PostgreSQL・MariaDB・Oracle・SQL Server・Db2 に対応します。OS と DB のパッチ、バックアップ、フェイルオーバーを AWS が行います。',
 ['トランザクションがある業務データ', '既存の DB エンジンのまま移行する'], ['SQL', 'マルチ AZ', 'リードレプリカ'], [('aurora', 'MySQL・PostgreSQL 互換で、より高い性能と可用性は Aurora'), ('dynamodb', 'キーで読み書きし、大きく増えるデータは DynamoDB'), ('redshift', '分析の集計は Redshift')],
 'ec2:Amazon EC2|アプリ > *rds:RDS（プライマリ）|注文の DB > rds:RDS（スタンバイ）|別の AZ に同期', ['マルチ AZ：可用性のため。同期。スタンバイ（インスタンス型）は読めない', 'リードレプリカ：読み取りの分散のため。非同期', '自動バックアップの保存は最長 35 日。その期間の任意の時点に戻せる'], G + 'AmazonRDS/latest/UserGuide/Welcome.html')
add('aurora', 'MySQL・PostgreSQL と互換の、クラウド向けに作られた DB', 'ストレージが 3 つの AZ に 6 つのコピーを自動で保ち、容量も自動で増えます。リーダーは最大 15 台です。',
 ['高い可用性と読み取りの性能が必要', '負荷の変動が大きい（Serverless v2）', '別のリージョンに 1 秒未満で複製（Global Database）'], ['MySQL・PostgreSQL 互換', '自動でスケール', 'グローバル'], [('rds', 'Oracle・SQL Server・MariaDB が必要なら RDS'), ('dynamodb', 'スキーマが決まらない、キーでのアクセスだけなら DynamoDB')],
 'ec2:Amazon EC2|アプリ > *aurora:Aurora ライター|書き込み + aurora:Aurora リーダー|読み取り', ['ライターエンドポイントに書き、リーダーエンドポイントから読む', 'バックトラック（MySQL 互換）は、復元せずに過去の時点に戻す'], G + 'AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html')
add('rdsproxy', 'アプリと DB の間で、接続をまとめて使い回す', '接続のプールを持ち、Lambda のような大量の短い接続から DB を守ります。フェイルオーバーの時間も短くなります。',
 ['Lambda から RDS・Aurora に接続する'], ['too many connections', '接続数の上限', 'Lambda から RDS'], [('elasticache', 'ElastiCache は、結果をキャッシュして DB の読み取りを減らす')],
 'lambda:AWS Lambda|多数の関数 > *rdsproxy:RDS Proxy|接続を共有 > aurora:Amazon Aurora|注文の DB', ['認証情報は Secrets Manager から取る。IAM 認証も必須にできる', 'VPC の中からだけ使える'], G + 'AmazonRDS/latest/UserGuide/rds-proxy.html')
add('dynamodb', 'どの規模でも 1 桁ミリ秒で応答する、キー・バリューの NoSQL', 'パーティションキー（とソートキー）で項目を読み書きします。サーバーの管理はなく、容量は自動で増えます。',
 ['カート、セッション、ゲームのスコア', 'アクセスの量が予測できない'], ['1 桁ミリ秒', 'NoSQL', 'サーバーレス', 'キーで検索'], [('rds', '表の結合や複雑な SQL が必要なら RDS・Aurora'), ('dax', 'マイクロ秒の読み取りが必要なら、前に DAX を置く')],
 'lambda:AWS Lambda|注文の処理 > *dynamodb:Amazon DynamoDB|注文の表 > lambda:Streams → Lambda|変更を通知', ['オンデマンド：量が読めないとき。プロビジョンド：安定しているとき', '別のキーで検索するには GSI（後から追加できる）', 'グローバルテーブルは、複数のリージョンで書き込める', 'TTL で、期限が切れた項目を自動で削除'], G + 'amazondynamodb/latest/developerguide/Introduction.html')
add('dax', 'DynamoDB 専用のインメモリキャッシュ', 'DynamoDB と同じ API で使えるので、コードをほとんど変えずに、読み取りをマイクロ秒にできます。',
 ['同じ項目を何度も読む'], ['DynamoDB の読み取りをマイクロ秒に', 'コードの変更を最小に'], [('elasticache', 'ElastiCache は、どの DB の前にも置ける。コードにキャッシュの処理を書く')],
 'ec2:Amazon EC2|アプリ > *dax:DAX|キャッシュ > dynamodb:DynamoDB|商品の表', ['VPC の中のクラスターとして動く', '結果整合性のある読み取りだけをキャッシュする'], G + 'amazondynamodb/latest/developerguide/DAX.html')
add('elasticache', 'Valkey・Redis OSS・Memcached を、マネージドで使う', 'よく読むデータやセッションをメモリに置き、DB の負荷と応答時間を減らします。',
 ['DB の読み取りの結果をキャッシュする', 'ログインのセッションを共有する', 'ランキング'], ['インメモリ', 'ミリ秒未満', 'セッションの保存'], [('dax', 'DynamoDB の前だけなら DAX が簡単'), ('memorydb', 'キャッシュでなく、主となる DB にするなら MemoryDB')],
 'ec2:Amazon EC2|アプリ > *elasticache:ElastiCache|キャッシュ > rds:Amazon RDS|元のデータ', ['遅延読み込み：読んだときに入れる。書き込みスルー：書くときに入れる', 'レプリカ・永続化・フェイルオーバーが必要なら Valkey・Redis OSS'], G + 'AmazonElastiCache/latest/dg/WhatIs.html')
add('memorydb', 'Valkey・Redis OSS と互換の、耐久性があるインメモリ DB', 'データを複数の AZ のトランザクションログに残すので、キャッシュでなく主となるデータベースに使えます。',
 ['マイクロ秒で読み、データも失いたくない'], ['Redis 互換', '耐久性', '主となるデータベース'], [('elasticache', '元のデータが別にあり、消えてもよいなら ElastiCache')],
 'ecs:Amazon ECS|アプリ > *memorydb:Amazon MemoryDB|主となる DB', ['読み取りはマイクロ秒、書き込みは 1 桁ミリ秒'], G + 'memorydb/latest/devguide/what-is-memorydb.html')
add('neptune', 'つながりを検索する、グラフデータベース', '人・商品・取引などの関係を、点と線で保存し、何段も先のつながりを速くたどります。',
 ['おすすめ、不正の検出、知識グラフ'], ['関係', 'グラフ', 'ソーシャルネットワーク'], [('rds', '関係が 1〜2 段の結合で済むなら RDS')],
 'lambda:AWS Lambda|問い合わせ > *neptune:Amazon Neptune|人と商品の関係', ['Gremlin・openCypher・SPARQL で検索する'], G + 'neptune/latest/userguide/intro.html')
add('documentdb', 'MongoDB と互換の、ドキュメントデータベース', 'JSON のような文書を、そのままの形で保存・検索します。ストレージは自動で増えます。',
 ['MongoDB のアプリを移行する', '項目が商品ごとに違うカタログ'], ['MongoDB 互換', 'JSON の文書'], [('dynamodb', 'MongoDB の互換が不要で、キーで読むなら DynamoDB')],
 'ec2:Amazon EC2|アプリ > *documentdb:Amazon DocumentDB|商品カタログ', ['リーダーは最大 15 台'], G + 'documentdb/latest/developerguide/what-is.html')
add('keyspaces', 'Apache Cassandra と互換の、サーバーレスの DB', 'CQL の書き方のまま使えます。サーバーの管理はありません。', ['Cassandra のアプリを移行する'], ['Cassandra', 'CQL'], [('dynamodb', 'Cassandra の互換が不要なら DynamoDB')],
 'ec2:Amazon EC2|アプリ > *keyspaces:Amazon Keyspaces|時系列の記録', ['オンデマンドとプロビジョンドの容量モードがある'], G + 'keyspaces/latest/devguide/what-is-keyspaces.html')
add('timestream', '時刻つきのデータを保存・分析する、時系列データベース', 'センサーやメトリクスのように、時刻の順に増えるデータに向いています。', ['IoT のセンサーの記録'], ['時系列', 'センサーデータ'], [('dynamodb', '最新の値だけを読むなら DynamoDB')],
 'iotcore:AWS IoT Core|センサー > *timestream:Amazon Timestream|温度の記録', ['Timestream for LiveAnalytics は、新規の受付が終了。新しく使うなら Timestream for InfluxDB'], G + 'timestream/latest/developerguide/what-is-timestream.html')

add('vpc', 'AWS の中に、自分だけのネットワークを作る', 'IP アドレスの範囲（CIDR）を決め、AZ ごとにサブネットに分けます。どこへ通信できるかは、ルートテーブルで決まります。',
 ['EC2 や RDS を、外から見えない場所に置く', '通信の経路を自分で決めたい'], ['サブネット', 'ルートテーブル', 'CIDR'], [('sg', '通信の許可は、セキュリティグループとネットワーク ACL で決める')],
 'igw:インターネットゲートウェイ|外との出入り口 > elb:ALB|パブリックサブネット > *ec2:Amazon EC2|プライベートサブネット > rds:Amazon RDS|プライベートサブネット', ['パブリックサブネット＝インターネットゲートウェイへのルートがあるサブネット', 'サブネットは 1 つの AZ の中に作る', '各サブネットで 5 つの IP アドレスは AWS が使う'], G + 'vpc/latest/userguide/what-is-amazon-vpc.html')
add('ipam', '組織全体の IP アドレスの範囲を、計画・割り当て・監視する', 'プールを作り、VPC を作るときに重ならない CIDR を自動で割り当てます。', ['アカウントが多く、CIDR の重複を防ぎたい'], ['IP アドレスの重複', '一元管理'], [('vpc', 'VPC が数個なら、表での管理でも足りる')],
 'orgs:Organizations|全アカウント > *ipam:VPC IPAM|範囲を割り当て > vpc:Amazon VPC|重ならない CIDR', ['Organizations と統合して、全アカウントを見られる'], G + 'vpc/latest/ipam/what-it-is-ipam.html')
add('endpoint', 'インターネットを通らずに、VPC から AWS のサービスに接続する', 'ゲートウェイ型は S3 と DynamoDB だけで無料です。インターフェイス型は、サブネットに ENI を作り、多くのサービスに接続します（AWS PrivateLink）。',
 ['プライベートサブネットから S3 に接続する', '自社のサービスを、ほかの VPC に非公開で提供する'], ['インターネットを経由しない', 'プライベートに接続', 'NAT の費用を減らす'], [('nat', 'NAT ゲートウェイは、インターネットに出るための物'), ('peering', 'ピアリングは、VPC どうしの全体をつなぐ')],
 'ec2:Amazon EC2|プライベートサブネット > *endpoint:VPC エンドポイント|社内だけの経路 > s3:Amazon S3|売上データ', ['ゲートウェイ型：ルートテーブルに追加。追加料金なし', 'インターフェイス型：時間とデータ量で課金。セキュリティグループを付ける', 'エンドポイントポリシーで、使えるバケットを絞れる'], G + 'vpc/latest/privatelink/what-is-privatelink.html')
add('nat', 'プライベートサブネットから、外への通信だけを許可する', 'パブリックサブネットに置き、EC2 が更新プログラムを取りに行く通信などを中継します。外から始まる通信は通しません。',
 ['プライベートの EC2 から、外の API を呼ぶ'], ['アウトバウンドのみ', '外から接続させない'], [('igw', 'インターネットゲートウェイは、双方向の出入り口'), ('endpoint', 'S3・DynamoDB だけなら、ゲートウェイエンドポイントが無料')],
 'ec2:Amazon EC2|プライベート > *nat:NAT ゲートウェイ|パブリックに配置 > igw:インターネットゲートウェイ|外へ', ['止まらないようにするには、AZ ごとに 1 つ置く', '時間とデータ処理の量に課金される'], G + 'vpc/latest/userguide/vpc-nat-gateway.html')
add('igw', 'VPC とインターネットの、双方向の出入り口', 'VPC に 1 つ付け、パブリックサブネットのルートテーブルで 0.0.0.0/0 の宛先にします。', ['Web サイトを公開する'], ['インターネットに公開', '0.0.0.0/0'], [('nat', 'NAT ゲートウェイは、外への通信だけ')],
 'users:利用者|HTTPS > *igw:インターネットゲートウェイ|出入り口 > elb:ALB|パブリックサブネット', ['EC2 が外と通信するには、パブリック IP も必要'], G + 'vpc/latest/userguide/VPC_Internet_Gateway.html')
add('nacl', 'サブネットの単位で、通信を許可・拒否する', '番号の小さいルールから順に評価します。ステートレスなので、行きと帰りの両方を許可します。', ['特定の IP アドレスを拒否したい'], ['サブネット単位', '拒否のルール', 'ステートレス'], [('sg', 'セキュリティグループは、リソース単位・許可だけ・ステートフル')],
 'internet:インターネット|通信 > *nacl:ネットワーク ACL|サブネットで判定 > sg:セキュリティグループ|EC2 で判定 > ec2:Amazon EC2|Web', ['帰りの通信には、エフェメラルポート（1024〜65535）の許可が必要', '既定の ACL は、すべて許可'], G + 'vpc/latest/userguide/vpc-network-acls.html')
add('flowlogs', 'VPC の中の通信の記録を取る', '送信元・宛先・ポート・許可か拒否かを、CloudWatch Logs・S3・Firehose に送ります。通信の中身は記録しません。', ['接続できない原因を調べる', '怪しい通信を後から調べる'], ['ACCEPT・REJECT', '通信のログ'], [('reachability', 'Reachability Analyzer は、設定から到達できるかを調べる'), ('cloudtrail', 'CloudTrail は、API の操作の記録')],
 'vpc:Amazon VPC|ENI の通信 > *flowlogs:VPC フローログ|記録 > cwlogs:CloudWatch Logs|REJECT を検索', ['VPC・サブネット・ENI の単位で有効にする'], G + 'vpc/latest/userguide/flow-logs.html')
add('elb', 'リクエストを、正常な複数のサーバーに振り分ける', 'ALB は HTTP のパスやホスト名で、NLB は TCP・UDP で、GWLB はセキュリティ機器へ振り分けます。ヘルスチェックに失敗した相手には送りません。',
 ['複数の AZ に負荷を分ける', 'パスごとに別のサービスに送る'], ['パスベースルーティング → ALB', '固定 IP・低レイテンシー・TCP → NLB', '仮想アプライアンス → GWLB'], [('r53', 'Route 53 は DNS で振り分ける。リージョンをまたげる'), ('ga', 'Global Accelerator は、固定 IP で世界中から近い入り口に入れる')],
 'users:利用者|HTTPS > *elb:ALB|/api と /web で分ける > ec2:EC2・ECS|2 つの AZ', ['502：ターゲットの応答が不正。503：正常なターゲットがない。504：応答がタイムアウト', 'クロスゾーン負荷分散は、ALB では常に有効'], G + 'elasticloadbalancing/latest/userguide/what-is-load-balancing.html')
add('r53', 'ドメイン名を IP アドレスに変え、条件で行き先を選ぶ DNS', 'ヘルスチェックとルーティングポリシーで、障害のときの切り替えや、近いリージョンへの案内ができます。',
 ['独自ドメインで公開する', 'リージョンの障害で切り替える'], ['フェイルオーバー', '加重 10%', 'レイテンシー', '位置情報'], [('cloudfront', 'CloudFront は、中身をキャッシュして配信する'), ('ga', 'Global Accelerator は、DNS の切り替えを待たない')],
 'users:利用者|example.com > *r53:Amazon Route 53|フェイルオーバー > elb:ALB（東京）|普段 + elb:ALB（大阪）|障害のとき', ['AWS のリソースには、エイリアスレコード（Zone Apex でも使える、クエリは無料）', 'プライベートホストゾーンは、VPC の中だけで名前解決する', 'オンプレミスとの名前解決は、Resolver エンドポイント'], G + 'Route53/latest/DeveloperGuide/Welcome.html')
add('cloudfront', '世界中のエッジロケーションから、キャッシュして速く配信する CDN', 'S3 や ALB をオリジンにし、利用者に近い場所から返します。HTTPS、WAF、署名付き URL も使えます。',
 ['世界の利用者に画像や動画を速く届ける', 'S3 を非公開のまま公開サイトにする'], ['CDN', 'エッジ', '静的コンテンツのレイテンシー'], [('ga', 'Global Accelerator は、キャッシュできない TCP・UDP の通信を速くする'), ('r53', 'Route 53 は名前解決だけ')],
 'users:利用者|世界中 > *cloudfront:CloudFront|近いエッジで返す > s3:Amazon S3|非公開のバケット', ['S3 を非公開のまま使うには、オリジンアクセスコントロール（OAC）', '証明書は、バージニア北部（us-east-1）の ACM で作る', '軽い処理は CloudFront Functions、重い処理は Lambda@Edge'], G + 'AmazonCloudFront/latest/DeveloperGuide/Introduction.html')
add('ga', '固定の IP アドレスで、AWS の高速な回線に入れる', '利用者は近いエッジから AWS のネットワークに入り、正常で近いリージョンの ALB・NLB・EC2 に届きます。',
 ['ゲームや音声など、キャッシュできない通信', '固定 IP で複数のリージョンに分ける'], ['静的 IP アドレス 2 つ', 'TCP・UDP', 'リージョン間の速い切り替え'], [('cloudfront', 'HTTP の中身をキャッシュできるなら CloudFront')],
 'users:利用者|世界中 > *ga:Global Accelerator|固定 IP > elb:NLB（東京・米国）|近いほうへ', ['エンドポイントの重み（トラフィックダイヤル）で、段階的に切り替えられる'], G + 'global-accelerator/latest/dg/what-is-global-accelerator.html')
add('apigw', 'API を公開し、認証・流量の制限・検証を受け持つ', 'REST API・HTTP API・WebSocket API の 3 種類があります。後ろに Lambda や HTTP のサーバーをつなぎます。',
 ['Lambda を API として公開する', '利用者ごとに呼び出しの回数を制限する'], ['スロットリング', 'API キーと使用量プラン', 'WebSocket'], [('elb', 'ALB は振り分けが目的。API キーや使用量プランはない'), ('appsync', 'GraphQL なら AppSync')],
 'users:アプリ|HTTPS > *apigw:API Gateway|認証と制限 > lambda:AWS Lambda|処理', ['HTTP API は安くて速い。REST API は、API キー・キャッシュ・リクエスト検証などが使える', '認証は、IAM・Cognito・Lambda オーソライザーから選ぶ', '上限を超えると 429 を返す'], G + 'apigateway/latest/developerguide/welcome.html')
add('dx', 'オンプレミスと AWS を、専用線でつなぐ', 'インターネットを通らないので、帯域とレイテンシーが安定します。開通までに数週間以上かかります。',
 ['大量のデータを安定して転送する'], ['専用線', '一貫したレイテンシー', 'インターネットを経由しない'], [('vpn', 'すぐに必要、費用を抑えるなら Site-to-Site VPN'), ('tgw', '多数の VPC に広げるなら、Transit Gateway と組み合わせる')],
 'onprem:本社|サーバー > *dx:Direct Connect|専用線 > tgw:Transit Gateway|集約 > vpc:Amazon VPC|本番', ['通信は既定で暗号化されない。必要なら MACsec か、上に VPN を重ねる', '予備の回線に、2 本目の Direct Connect か VPN を用意する'], G + 'directconnect/latest/UserGuide/Welcome.html')
add('vpn', 'インターネットの上に、暗号化した拠点間の接続を作る', '社内のルーターと AWS の間に IPsec のトンネルを 2 本作ります。短い時間で始められます。',
 ['本社と VPC をすぐにつなぐ', 'Direct Connect の予備'], ['暗号化', 'すぐに', '低コスト'], [('dx', '安定した帯域が必要なら Direct Connect'), ('cvpn', '社員の PC からの接続は Client VPN')],
 'onprem:本社|カスタマーゲートウェイ > *vpn:Site-to-Site VPN|IPsec > vpc:Amazon VPC|仮想プライベートゲートウェイ', ['トンネルは 2 本。両方を設定して可用性を高める'], G + 'vpn/latest/s2svpn/VPC_VPN.html')
add('cvpn', '社員の PC から、VPC に暗号化して接続する', 'OpenVPN のクライアントで接続し、Active Directory・SAML・証明書で認証します。', ['在宅の社員が社内のシステムを使う'], ['リモートアクセス', '社員の PC から'], [('vpn', '拠点全体をつなぐなら Site-to-Site VPN'), ('verifiedaccess', 'VPN なしでアプリごとに許可するなら Verified Access')],
 'users:在宅の社員|PC > *cvpn:Client VPN|認証と暗号化 > vpc:Amazon VPC|社内システム', ['承認ルールで、接続できる範囲を決める'], G + 'vpn/latest/clientvpn-admin/what-is.html')
add('tgw', '多数の VPC とオンプレミスを、1 か所で中継する', 'VPC・VPN・Direct Connect をアタッチし、ルートテーブルで通信できる組み合わせを決めます。',
 ['VPC が増え、1 対 1 の接続では管理できない'], ['ハブアンドスポーク', '数百の VPC', '推移的なルーティング'], [('peering', 'VPC が 2〜3 個なら、ピアリングが安くて簡単')],
 'vpc:本番の VPC|アタッチ > *tgw:Transit Gateway|中継 > onprem:本社|VPN・専用線', ['ルートテーブルを分けて、本番と開発の通信を分離する', 'リージョン間はピアリングでつなぐ'], G + 'vpc/latest/tgw/what-is-transit-gateway.html')
add('peering', '2 つの VPC を、直接つなぐ', '別のアカウントや別のリージョンの VPC ともつながります。両方のルートテーブルに追加が必要です。', ['2 つの VPC の間で通信する'], ['1 対 1', '推移的でない'], [('tgw', 'VPC が増えるなら Transit Gateway'), ('endpoint', '1 つのサービスだけを公開するなら PrivateLink')],
 'vpc:VPC A|10.0.0.0/16 > *peering:VPC ピアリング|直接 > vpc:VPC B|10.1.0.0/16', ['CIDR が重なると、つなげない', 'A–B と B–C があっても、A から C へは行けない'], G + 'vpc/latest/peering/what-is-vpc-peering.html')
add('lattice', 'VPC やアカウントをまたいで、サービスどうしを接続する', 'サービスネットワークに登録したサービスへ、IAM の認証つきで HTTP・gRPC の通信をします。ピアリングや CIDR の調整が不要です。',
 ['複数のアカウントのマイクロサービスをつなぐ'], ['サービス間通信', 'CIDR の重複', 'IAM で認可'], [('tgw', 'Transit Gateway は、ネットワーク全体をつなぐ')],
 'ecs:注文サービス|VPC A > *lattice:VPC Lattice|認証と経路 > lambda:在庫サービス|VPC B', ['認証ポリシーで、呼べる相手を決める'], G + 'vpc-lattice/latest/ug/what-is-vpc-lattice.html')
add('reachability', '2 点の間で通信できるかを、設定から分析する', '実際にパケットを送らず、ルート・セキュリティグループ・ACL を調べ、どこで止まるかを示します。', ['EC2 から RDS に接続できない原因を調べる'], ['どこで遮断されているか', '経路の分析'], [('flowlogs', 'フローログは、実際に起きた通信の記録')],
 'ec2:Amazon EC2|送信元 > *reachability:Reachability Analyzer|経路を分析 > rds:Amazon RDS|宛先', ['分析 1 回ごとに課金'], G + 'vpc/latest/reachability/what-is-reachability-analyzer.html')
add('cloudmap', 'サービスの場所（名前と IP アドレス）を登録し、探せるようにする', 'ECS のタスクのように、場所が変わる相手を、名前か API で見つけます。', ['マイクロサービスが、互いの場所を見つける'], ['サービスディスカバリ'], [('r53', 'Route 53 は、一般の DNS。Cloud Map は登録と解除を自動にする')],
 'ecs:注文サービス|相手を探す > *cloudmap:AWS Cloud Map|場所を返す > ecs:在庫サービス|タスクの IP', ['ECS のサービスディスカバリの土台'], G + 'cloud-map/latest/dg/what-is-cloud-map.html')
add('arc', 'リージョンや AZ の障害のときに、確実に切り替える', 'ゾーンシフトで、問題のある AZ から通信を外します。ルーティングコントロールで、リージョンの切り替えを手動で確実に行います。',
 ['1 つの AZ の不調を、すぐに避けたい'], ['ゾーンシフト', '復旧の制御'], [('r53', 'Route 53 のヘルスチェックは、自動の切り替え')],
 'elb:ALB|3 つの AZ > *arc:ARC のゾーンシフト|AZ-a を外す > ec2:Amazon EC2|AZ-c・d', ['ゾーンオートシフトは、AWS の判断で自動で移す', '準備状況チェック（Readiness Check）は、新規の受付が終了'], G + 'r53recovery/latest/dg/what-is-route53-recovery.html')
