"""SCS-C03 の構成図で、アイコンと札にマウスを置いたときに出す説明。
ICON  アイコン → (公式名, 説明, 公式ページ)
LABEL 札の名前 → (公式名, 説明, 公式ページ)。アイコンより先に引く（同じアイコンを、いろいろな機能に使うため）
FRAME 枠の種類 → (名前, 説明, 公式ページ)
どれにも無い札は、用語集（scs_terms.py）、アイコンの順に引く。"""
import re
_D = 'https://docs.aws.amazon.com/ja_jp/'
def _read(t):
    out = {}
    for l in t.strip().split('\n'):
        if not l.strip() or l.startswith('#'): continue
        k, n, d, *u = [x.strip() for x in l.split('|')]
        u = u[0] if u and u[0] else ''; out[k] = (n, d, _D + u[2:] if u.startswith('~/') else 'https://' + u if u else '')
    return out

ICON = _read('''
# ---- ID とアクセス
iam|AWS Identity and Access Management（IAM）|AWS への操作を、ユーザー、ロール、ポリシーで許可・拒否するサービス|aws.amazon.com/jp/iam/
role|IAM ロール|引き受けた相手に、期限のある認証情報で権限を渡す IAM のアイデンティティ|~/IAM/latest/UserGuide/id_roles.html
user|ユーザー|1 人の利用者や、1 つの ID を表すアイコン
users|利用者・担当者|人やチームを表すアイコン。AWS のサービスではない
permissions|アクセス許可・ポリシー|誰が、どの操作を、どのリソースに行えるかを決める設定|~/IAM/latest/UserGuide/access_policies.html
accessanalyzer|IAM Access Analyzer|外部と共有しているリソースと未使用のアクセスを見つけ、ポリシーを検証する IAM の機能|~/IAM/latest/UserGuide/what-is-access-analyzer.html
idc|AWS IAM Identity Center|社員の ID で、複数の AWS アカウントとアプリケーションにサインインするサービス|aws.amazon.com/jp/iam/identity-center/
sts|AWS Security Token Service（STS）|IAM ロールなどの、一時的な認証情報を発行するサービス|~/IAM/latest/UserGuide/id_credentials_temp.html
tempcred|一時的な認証情報|AWS STS が発行する、期限のある認証情報。期限が過ぎると使えない|~/IAM/latest/UserGuide/id_credentials_temp.html
longcred|IAM のアクセスキー|プログラムから AWS を使うための認証情報。期限がないため、漏えいすると使われ続ける|~/IAM/latest/UserGuide/id_credentials_access-keys.html
mfa|多要素認証（MFA）|パスワードに加えて、パスキーや認証アプリなどで本人を確認する方法|~/IAM/latest/UserGuide/id_credentials_mfa.html
rolesanywhere|IAM Roles Anywhere|AWS の外のサーバーが、証明書を使って IAM ロールの一時的な認証情報を受け取る機能|~/rolesanywhere/latest/userguide/introduction.html
cognito|Amazon Cognito|Web とモバイルのアプリケーションに、利用者の登録、認証、認可を追加するサービス|aws.amazon.com/jp/cognito/
avp|Amazon Verified Permissions|アプリケーションの中の認可を、Cedar のポリシーで判定するサービス|aws.amazon.com/jp/verified-permissions/
verifiedaccess|AWS Verified Access|VPN を使わずに、利用者と端末をリクエストごとに確認して、社内アプリケーションに接続させるサービス|aws.amazon.com/jp/verified-access/
managedad|AWS Managed Microsoft AD|AWS が運用する Microsoft Active Directory。社内の Active Directory と信頼関係を結べる|~/directoryservice/latest/admin-guide/directory_microsoft_ad.html
saml|SAML 2.0|ID プロバイダーとサービスの間で、認証の結果を受け渡す標準の形式|~/IAM/latest/UserGuide/id_roles_providers_saml.html
# ---- 検出と対応
guardduty|Amazon GuardDuty|ログと通信の記録を分析し、脅威を継続的に検出するサービス|aws.amazon.com/jp/guardduty/
securityhub|AWS Security Hub CSPM|リソースの設定をセキュリティの基準で評価し、検出結果を集約するサービス|aws.amazon.com/jp/security-hub/
securitylake|Amazon Security Lake|セキュリティのログを、標準のスキーマ（OCSF）で S3 に集約するサービス|aws.amazon.com/jp/security-lake/
securityir|AWS Security Incident Response|検出結果の優先付けと、AWS の専門家による対応の支援を提供するサービス|aws.amazon.com/jp/security-incident-response/
detective|Amazon Detective|ログと検出結果の関係をグラフで表し、原因と影響の範囲の調査を助けるサービス|aws.amazon.com/jp/detective/
inspector|Amazon Inspector|EC2、コンテナイメージ、Lambda 関数の脆弱性を継続的にスキャンするサービス|aws.amazon.com/jp/inspector/
macie|Amazon Macie|S3 のデータを調べ、個人情報などの機密データを検出するサービス|aws.amazon.com/jp/macie/
auditmanager|AWS Audit Manager|基準に合わせて、監査の証拠を自動で集めるサービス。新規の受付は終了|aws.amazon.com/jp/audit-manager/
artifact|AWS Artifact|AWS の監査レポート（SOC、PCI DSS など）を取得し、契約を管理するサービス|aws.amazon.com/jp/artifact/
# ---- ログと監視
cloudtrail|AWS CloudTrail|AWS アカウントでの API の呼び出しと操作を記録するサービス|aws.amazon.com/jp/cloudtrail/
cloudwatch|Amazon CloudWatch|メトリクスとログを集め、アラームで通知する監視のサービス|aws.amazon.com/jp/cloudwatch/
cwalarm|Amazon CloudWatch アラーム|メトリクスがしきい値を超えたときに、通知や操作を実行する機能|~/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html
cwlogs|Amazon CloudWatch Logs|ログを収集・保存し、検索と監視を行う CloudWatch の機能|~/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html
cwmask|CloudWatch Logs のデータ保護ポリシー|ログの中のカード番号などの機密データを検出し、マスクする機能|~/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html
cwmetrics|Amazon CloudWatch メトリクス|リソースとアプリケーションの状態を、時間ごとの数値で記録する機能|~/AmazonCloudWatch/latest/monitoring/working_with_metrics.html
cwoam|CloudWatch のクロスアカウントオブザーバビリティ|複数のアカウントのメトリクス、ログ、トレースを、監視アカウントでまとめて見る機能|~/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html
grafana|Amazon Managed Grafana|複数のデータソースのメトリクスとログを、1 つのダッシュボードに表示するサービス|aws.amazon.com/jp/grafana/
flowlogs|VPC フローログ|VPC の通信の送信元、宛先、ポート、許可か拒否かを記録する機能|~/vpc/latest/userguide/flow-logs.html
opensearch|Amazon OpenSearch Service|ログなどの全文検索、分析、可視化を行うサービス|aws.amazon.com/jp/opensearch-service/
athena|Amazon Athena|S3 のデータに、SQL でクエリを実行するサーバーレスのサービス|aws.amazon.com/jp/athena/
config|AWS Config|リソースの設定の変更を記録し、ルールに準拠しているかを評価するサービス|aws.amazon.com/jp/config/
eventbridge|Amazon EventBridge|イベントを受け取り、ルールに一致したイベントをターゲットに送信するサービス|aws.amazon.com/jp/eventbridge/
ebrule|Amazon EventBridge ルール|条件に一致したイベントを、指定したターゲットに送信する設定|~/eventbridge/latest/userguide/eb-rules.html
scheduler|Amazon EventBridge スケジューラ|決めた日時や間隔で、処理を実行する機能|~/scheduler/latest/UserGuide/what-is-scheduler.html
sns|Amazon SNS|トピックに送信したメッセージを、メール、SQS、Lambda などに配信するサービス|aws.amazon.com/jp/sns/
sqs|Amazon SQS|メッセージをキューに保存し、送信側と受信側の処理を分離するサービス|aws.amazon.com/jp/sqs/
# ---- Systems Manager
ssm|AWS Systems Manager|サーバーなどのノードの設定、パッチ、操作をまとめて管理するサービス|aws.amazon.com/jp/systems-manager/
ssmautomation|Systems Manager Automation|ランブックに書いた手順を、自動で実行する機能|~/systems-manager/latest/userguide/systems-manager-automation.html
ssmcompliance|Systems Manager Compliance|パッチの適用状況と設定の状態を、サーバーごとに準拠か非準拠で表示する機能|~/systems-manager/latest/userguide/systems-manager-compliance.html
ssmdoc|Systems Manager ドキュメント|実行する手順を定義した文書。Automation で使う物をランブックと呼ぶ|~/systems-manager/latest/userguide/documents.html
ssmops|Systems Manager OpsCenter|運用の問題を OpsItem として、1 か所で管理する機能|~/systems-manager/latest/userguide/OpsCenter.html
ssmparam|Systems Manager Parameter Store|設定の値や機密の文字列を、階層の名前で保存する機能|~/systems-manager/latest/userguide/systems-manager-parameter-store.html
ssmpatch|Systems Manager Patch Manager|OS とアプリケーションのパッチのスキャンと適用を自動化する機能|~/systems-manager/latest/userguide/patch-manager.html
ssmrun|Systems Manager Run Command|多数のサーバーで、コマンドをまとめて実行する機能|~/systems-manager/latest/userguide/run-command.html
ssmsession|Systems Manager Session Manager|インバウンドのポートを開けずにサーバーに接続し、操作の記録も残せる機能|~/systems-manager/latest/userguide/session-manager.html
ssmstate|Systems Manager State Manager|サーバーを、決めた設定の状態に保つ機能|~/systems-manager/latest/userguide/systems-manager-state.html
# ---- ネットワーク
alb|Application Load Balancer（ALB）|HTTP と HTTPS のリクエストを、パスやホスト名で選んだターゲットに分散するロードバランサー|aws.amazon.com/jp/elasticloadbalancing/application-load-balancer/
nlb|Network Load Balancer（NLB）|TCP、UDP、TLS の通信を、低いレイテンシーで分散するロードバランサー|aws.amazon.com/jp/elasticloadbalancing/network-load-balancer/
apigw|Amazon API Gateway|API を公開し、認証、認可、リクエスト数の制限を行うサービス|aws.amazon.com/jp/api-gateway/
cloudfront|Amazon CloudFront|世界各地のエッジロケーションからコンテンツを配信する CDN サービス|aws.amazon.com/jp/cloudfront/
r53|Amazon Route 53|DNS の名前解決と、ヘルスチェックを使ったルーティングを行うサービス|aws.amazon.com/jp/route53/
resolver|Amazon Route 53 Resolver|VPC の名前解決を行い、オンプレミスの DNS とも連携できる機能|~/Route53/latest/DeveloperGuide/resolver.html
dnsfw|Route 53 Resolver DNS Firewall|VPC からの DNS の問い合わせを、ドメイン名のリストで許可・ブロックする機能|~/Route53/latest/DeveloperGuide/resolver-dns-firewall.html
dnslog|Route 53 Resolver クエリログ|VPC からの DNS の問い合わせを記録する機能|~/Route53/latest/DeveloperGuide/resolver-query-logs.html
hostedzone|Route 53 ホストゾーン|ドメインの DNS レコードを管理する単位。プライベートホストゾーンは、指定した VPC の中だけで使える|~/Route53/latest/DeveloperGuide/hosted-zones-working-with.html
vpcsvc|Amazon VPC|AWS の中に、論理的に分離した仮想ネットワークを作成するサービス|aws.amazon.com/jp/vpc/
subnet|サブネット|VPC の IP アドレスの範囲。1 つの AZ に作成する|~/vpc/latest/userguide/configure-subnets.html
igw|インターネットゲートウェイ|VPC とインターネットの間の通信を可能にする VPC のコンポーネント|~/vpc/latest/userguide/VPC_Internet_Gateway.html
nat|NAT ゲートウェイ|プライベートサブネットからインターネットへの通信を中継するサービス|~/vpc/latest/userguide/vpc-nat-gateway.html
routing|ルートテーブル|通信の宛先ごとに、次の送り先を決める VPC の設定|~/vpc/latest/userguide/VPC_Route_Tables.html
eni|Elastic Network Interface（ENI）|VPC の中の仮想のネットワークカード。IP アドレスとセキュリティグループを設定する|~/AWSEC2/latest/UserGuide/using-eni.html
sg|セキュリティグループ|ENI ごとに、許可する通信を決める仮想ファイアウォール。応答は自動で許可する（ステートフル）|~/vpc/latest/userguide/vpc-security-groups.html
nacl|ネットワーク ACL|サブネットの出入りの通信を、番号の順のルールで許可・拒否する機能。応答も許可が必要（ステートレス）|~/vpc/latest/userguide/vpc-network-acls.html
vpce|VPC エンドポイント|インターネットを経由せずに、VPC から AWS のサービスに接続するための機能|~/vpc/latest/privatelink/concepts.html
privatelink|AWS PrivateLink|インターネットを経由せずに、VPC からサービスにプライベート IP で接続する技術|aws.amazon.com/jp/privatelink/
tgw|AWS Transit Gateway|多数の VPC とオンプレミスのネットワークを、1 つのハブで接続するサービス|aws.amazon.com/jp/transit-gateway/
vpn|AWS Site-to-Site VPN|オンプレミスと AWS を、IPsec で暗号化したトンネルで接続するサービス|aws.amazon.com/jp/vpn/site-to-site-vpn/
cvpn|AWS Client VPN|利用者の端末から VPC やオンプレミスに、TLS の VPN で接続するサービス|aws.amazon.com/jp/vpn/client-vpn/
cgw|カスタマーゲートウェイ|Site-to-Site VPN で、オンプレミス側の機器の情報を登録する AWS のリソース|~/vpn/latest/s2svpn/your-cgw.html
dx|AWS Direct Connect|オンプレミスと AWS を、専用のネットワーク回線で接続するサービス|aws.amazon.com/jp/directconnect/
nfw|AWS Network Firewall|VPC の通信を、ドメイン名や内容のパターンで検査するマネージドのファイアウォール|aws.amazon.com/jp/network-firewall/
nfwep|ファイアウォールエンドポイント|Network Firewall の検査に通信を通すために、サブネットに作成するエンドポイント|~/network-firewall/latest/developerguide/firewall-components.html
nwaa|Network Access Analyzer|条件に一致する意図しない経路を、ネットワークの設定から見つける VPC の機能|~/vpc/latest/network-access-analyzer/what-is-network-access-analyzer.html
# ---- エッジの保護
waf|AWS WAF|Web のリクエストを検査し、攻撃をブロックする Web アプリケーションファイアウォール|aws.amazon.com/jp/waf/
wafrule|AWS WAF ルール|リクエストの条件と、一致したときの動作（許可、ブロック、カウントなど）を決める設定|~/waf/latest/developerguide/waf-rules.html
wafmanaged|AWS WAF マネージドルール|AWS や AWS Marketplace の販売者が用意し、更新する WAF のルールのまとまり|~/waf/latest/developerguide/aws-managed-rule-groups.html
wafbot|AWS WAF Bot Control|ボットのリクエストを見分け、許可、ブロック、チャレンジを選べるマネージドルールグループ|~/waf/latest/developerguide/waf-bot-control.html
shield|AWS Shield|DDoS 攻撃から保護するサービス。Shield Standard は、すべての AWS の利用者に自動で適用される|aws.amazon.com/jp/shield/
shieldadv|AWS Shield Advanced|高度な DDoS 攻撃の検出と緩和、専門チーム（SRT）の支援を受けられる有料のサービス|~/waf/latest/developerguide/ddos-advanced-summary.html
fwm|AWS Firewall Manager|組織の全アカウントに、WAF やセキュリティグループなどのルールをまとめて適用するサービス|aws.amazon.com/jp/firewall-manager/
# ---- 暗号化とシークレット
kms|AWS Key Management Service（KMS）|暗号化キーを作成・管理し、キーポリシーで使用を制御するサービス|aws.amazon.com/jp/kms/
hsm|ハードウェアセキュリティモジュール（HSM）|暗号化キーを保管し、暗号の処理を行う専用の機器|aws.amazon.com/jp/cloudhsm/
secrets|AWS Secrets Manager|データベースの認証情報などのシークレットを保存し、自動でローテーションするサービス|aws.amazon.com/jp/secrets-manager/
acm|AWS Certificate Manager（ACM）|TLS 証明書を発行・管理し、期限の前に自動で更新するサービス|aws.amazon.com/jp/certificate-manager/
pca|AWS Private Certificate Authority|社内で使うプライベート証明書を発行する、認証局のサービス|aws.amazon.com/jp/private-ca/
tls|TLS 証明書|通信の暗号化と、接続先の確認に使う証明書|~/acm/latest/userguide/acm-overview.html
signer|AWS Signer|コードやコンテナイメージに、改ざんされていないことを確認するための署名を付けるサービス|~/signer/latest/developerguide/Welcome.html
# ---- ストレージとバックアップ
s3|Amazon S3|容量の上限なくデータを保存できる、オブジェクトストレージのサービス|aws.amazon.com/jp/s3/
objectlock|Amazon S3 Object Lock|決めた期間、オブジェクトの上書きと削除を防ぐ S3 の機能|~/AmazonS3/latest/userguide/object-lock.html
s3replication|Amazon S3 レプリケーション|オブジェクトを、別のバケットに自動でコピーする機能|~/AmazonS3/latest/userguide/replication.html
glacier|Amazon S3 Glacier|長期の保管のための、料金の低いアーカイブのストレージ|aws.amazon.com/jp/s3/storage-classes/glacier/
glaciervault|S3 Glacier のボールト|アーカイブの保存先。ボールトロックで、変更できないポリシーを設定できる|~/amazonglacier/latest/dev/working-with-vaults.html
ebs|Amazon EBS|EC2 インスタンスにアタッチして使うブロックストレージ|aws.amazon.com/jp/ebs/
snapshot|Amazon EBS スナップショット|EBS ボリュームの、ある時点の内容を保存したバックアップ|~/ebs/latest/userguide/ebs-snapshots.html
dlm|Amazon Data Lifecycle Manager|EBS スナップショットと AMI の作成、コピー、削除を自動化する機能|~/ebs/latest/userguide/snapshot-lifecycle.html
efs|Amazon EFS|多数のサーバーから同時に使える、マネージドの共有ファイルシステム|aws.amazon.com/jp/efs/
fsxl|Amazon FSx for Lustre|機械学習などの計算のための、高速なファイルシステム|aws.amazon.com/jp/fsx/lustre/
backup|AWS Backup|EBS や RDS などのバックアップを、バックアッププランで自動化し、一元管理するサービス|aws.amazon.com/jp/backup/
backupvault|AWS Backup のボールト|復旧ポイント（バックアップ）の保存先。アクセスポリシーと暗号化キーを設定できる|~/aws-backup/latest/devguide/vaults.html
vaultlock|AWS Backup ボールトロック|決めた保持期間の間、バックアップの削除と変更を防ぐ機能|~/aws-backup/latest/devguide/vault-lock.html
datasync|AWS DataSync|オンプレミスと AWS の間で、データを検証しながら自動で転送するサービス|aws.amazon.com/jp/datasync/
disk|データのコピー|AWS の外に保管する、データのコピーを表すアイコン
# ---- コンピューティングとコンテナ
ec2|Amazon EC2|仮想サーバー（インスタンス）を提供するサービス|aws.amazon.com/jp/ec2/
ami|Amazon マシンイメージ（AMI）|OS と設定を含む、EC2 インスタンスの起動に使うイメージ|~/AWSEC2/latest/UserGuide/AMIs.html
asg|Amazon EC2 Auto Scaling|負荷に合わせて、EC2 インスタンスの台数を自動で増減するサービス|aws.amazon.com/jp/ec2/autoscaling/
imagebuilder|EC2 Image Builder|AMI とコンテナイメージの作成、テスト、配布を自動化するサービス|aws.amazon.com/jp/image-builder/
lambda|AWS Lambda|サーバーを管理せずに、イベントに応じてコードを実行するサービス|aws.amazon.com/jp/lambda/
ecs|Amazon ECS|コンテナのデプロイと実行を管理するサービス|aws.amazon.com/jp/ecs/
fargate|Amazon ECS（AWS Fargate）|コンテナのデプロイと実行を管理するサービス。Fargate では、サーバーの管理が要らない|aws.amazon.com/jp/fargate/
eks|Amazon EKS|マネージドの Kubernetes でコンテナを実行するサービス|aws.amazon.com/jp/eks/
ecr|Amazon ECR|コンテナイメージを保存・管理し、脆弱性のスキャンもできるレジストリ|aws.amazon.com/jp/ecr/
# ---- データベースと分析
rds|Amazon RDS|MySQL や PostgreSQL などの、マネージドのリレーショナルデータベース|aws.amazon.com/jp/rds/
aurora|Amazon Aurora|MySQL と PostgreSQL に互換性のある、マネージドのリレーショナルデータベース|aws.amazon.com/jp/rds/aurora/
dynamodb|Amazon DynamoDB|キーと値でデータを読み書きする、サーバーレスの NoSQL データベース|aws.amazon.com/jp/dynamodb/
redshift|Amazon Redshift|大量のデータを SQL で集計する、マネージドのデータウェアハウス|aws.amazon.com/jp/redshift/
dms|AWS Database Migration Service（DMS）|データベースを、稼働を続けながら移行・複製するサービス|aws.amazon.com/jp/dms/
emr|Amazon EMR|Spark などで、大量のデータを分散して処理するサービス|aws.amazon.com/jp/emr/
glue|AWS Glue|データの抽出、変換、格納（ETL）を行うサーバーレスのサービス|aws.amazon.com/jp/glue/
gluecatalog|AWS Glue Data Catalog|データの場所とスキーマを保存する、メタデータのカタログ|~/glue/latest/dg/catalog-and-crawler.html
lakeformation|AWS Lake Formation|データレイクの表に、列と行の単位でアクセス許可を設定するサービス|aws.amazon.com/jp/lake-formation/
kinesis|Amazon Kinesis Data Streams|ストリーミングデータを受け取り、複数の処理から読み取れるように保持するサービス|aws.amazon.com/jp/kinesis/data-streams/
firehose|Amazon Data Firehose|ストリーミングデータを、S3 などの宛先に自動で配信するサービス|aws.amazon.com/jp/firehose/
# ---- AI
bedrock|Amazon Bedrock|基盤モデルを API で使い、生成 AI のアプリケーションを構築するサービス|aws.amazon.com/jp/bedrock/
agentcore2|Amazon Bedrock AgentCore|AI エージェントの実行、ID、ツールへの接続を管理するサービス|aws.amazon.com/jp/bedrock/agentcore/
sagemaker|Amazon SageMaker AI|機械学習モデルの構築、トレーニング、デプロイを行うサービス|aws.amazon.com/jp/sagemaker/ai/
smnotebook|SageMaker AI のノートブック|コード、結果、説明を 1 つの文書に残せる、Jupyter の実行環境|~/sagemaker/latest/dg/nbi.html
textract|AWS の AI サービス（Amazon Textract など）|文書の読み取りや翻訳などを行う、学習済みのモデルを使ったサービス|aws.amazon.com/jp/textract/
# ---- 複数アカウントとガバナンス
account|AWS アカウント|リソース、権限、請求を分ける単位。別のアカウントからは、許可しない限りアクセスできない|~/accounts/latest/reference/accounts-welcome.html
orgs|AWS Organizations|複数の AWS アカウントを組織にまとめ、ポリシーで一元管理するサービス|aws.amazon.com/jp/organizations/
ctlake|AWS Control Tower|複数アカウントの環境（ランディングゾーン）を作成し、コントロールで統制するサービス|aws.amazon.com/jp/controltower/
ram|AWS Resource Access Manager（RAM）|サブネットなどのリソースを、ほかのアカウントや組織と共有するサービス|aws.amazon.com/jp/ram/
servicecatalog|AWS Service Catalog|承認したテンプレートを製品として公開し、利用者が決められた範囲で作成できるサービス|aws.amazon.com/jp/servicecatalog/
resexp|AWS Resource Groups|タグなどの条件で、リソースをグループにまとめる機能|~/ARG/latest/userguide/resource-groups.html
wat|AWS Well-Architected Tool|ワークロードを、ベストプラクティスの質問で見直し、リスクを記録するサービス|aws.amazon.com/jp/well-architected-tool/
resiliencehub|AWS Resilience Hub|アプリケーションの回復力を、RTO と RPO の目標に対して評価するサービス|aws.amazon.com/jp/resilience-hub/
fis|AWS Fault Injection Service（FIS）|障害を意図的に起こす実験で、システムの回復力を検証するサービス|aws.amazon.com/jp/fis/
budgets|AWS Budgets|費用と使用量の予算を設定し、超えそうなときに通知するサービス|aws.amazon.com/jp/aws-cost-management/aws-budgets/
support|AWS Support|AWS への技術的な問い合わせと、対応の記録を管理するサービス|aws.amazon.com/jp/premiumsupport/
console|AWS マネジメントコンソール|ブラウザで AWS のサービスを操作する画面|aws.amazon.com/jp/console/
# ---- 開発とデプロイ
cfn|AWS CloudFormation|テンプレートに書いたリソースを、スタックとして作成・更新・管理するサービス|aws.amazon.com/jp/cloudformation/
cfntemplate|CloudFormation テンプレート|作成するリソースと設定を、YAML か JSON で書いたファイル|~/AWSCloudFormation/latest/UserGuide/template-guide.html
cfnstack|CloudFormation のスタック|1 つのテンプレートから作成し、まとめて管理するリソースの集まり|~/AWSCloudFormation/latest/UserGuide/stacks.html
cffn|AWS CloudFormation Hooks|リソースの作成や更新の前に設定を検査し、違反をブロックできる機能|~/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html
codebuild|AWS CodeBuild|ソースコードのビルドとテストを実行するマネージドサービス|aws.amazon.com/jp/codebuild/
codepipeline|AWS CodePipeline|ビルド、テスト、デプロイの各ステージを、変更のたびに自動で実行するサービス|aws.amazon.com/jp/codepipeline/
code|ソースコード|アプリケーションやインフラストラクチャの設定を書いたファイル。Git などで管理する
sfn|AWS Step Functions|複数の処理を、承認の待機、再試行、分岐も含めて順番に実行するサービス|aws.amazon.com/jp/step-functions/
ses|Amazon Simple Email Service（SES）|アプリケーションからメールを送信するサービス|aws.amazon.com/jp/ses/
# ---- IoT
iotcore|AWS IoT Core|IoT の機器を AWS に接続し、メッセージをやり取りするサービス|aws.amazon.com/jp/iot-core/
iotcert|X.509 クライアント証明書|AWS IoT Core に接続する機器を、1 台ずつ認証するための証明書|~/iot/latest/developerguide/x509-client-certs.html
iotpolicy|AWS IoT Core ポリシー|機器に許可する接続と、送受信できるトピックを決める設定|~/iot/latest/developerguide/iot-policies.html
iotsensor|IoT の機器|AWS IoT Core に接続する、センサーなどの機器
# ---- AWS の外
internet|インターネット|AWS の外の、インターネット側の相手を表すアイコン
onprem|社内の拠点・社外の組織|AWS の外にある、自社の拠点、データセンター、取引先などを表すアイコン
client|利用者の端末|パソコンやブラウザなど、AWS の外から接続する端末
mobile|モバイル端末|スマートフォンやそのアプリケーションなど、AWS の外から接続する端末
server|オンプレミスのサーバー|AWS の外に置いた、社内のサーバー
router|ネットワーク機器|ルーターなど、拠点に置いたネットワークの機器
firewall|ファイアウォール|通信を検査し、許可・拒否する機器やソフトウェア
doc|文書・ファイル|手順、設定、報告などの文書やファイルを表すアイコン
email|メール|メールでの連絡を表すアイコン
''')

LABEL = _read('''
# ---- IAM と認証
ValidatePolicy|IAM Access Analyzer の ValidatePolicy|ポリシーの文法と、ベストプラクティスに沿っているかを検査する API|~/IAM/latest/UserGuide/access-analyzer-policy-validation.html
CheckNoNewAccess|IAM Access Analyzer の CheckNoNewAccess|新しいポリシーが、元のポリシーより広いアクセスを許可しないかを検査する API|~/IAM/latest/UserGuide/access-analyzer-custom-policy-checks.html
CheckAccessNotGranted|IAM Access Analyzer の CheckAccessNotGranted|指定した操作やリソースを、ポリシーが許可していないかを検査する API|~/IAM/latest/UserGuide/access-analyzer-custom-policy-checks.html
CheckNoPublicAccess|IAM Access Analyzer の CheckNoPublicAccess|リソースベースのポリシーが、公開のアクセスを許可していないかを検査する API|~/IAM/latest/UserGuide/access-analyzer-custom-policy-checks.html
IAM ユーザー|IAM ユーザー|パスワードやアクセスキーを持つ IAM のアイデンティティ。人の利用には IAM Identity Center が推奨される|~/IAM/latest/UserGuide/id_users.html
IAM Policy Simulator|IAM Policy Simulator|実際に操作せずに、IAM ポリシーが許可するか拒否するかを評価するツール|~/IAM/latest/UserGuide/access_policies_testing-policies.html
Policy Simulator|IAM Policy Simulator|実際に操作せずに、IAM ポリシーが許可するか拒否するかを評価するツール|~/IAM/latest/UserGuide/access_policies_testing-policies.html
IAM ポリシー|IAM ポリシー|許可・拒否する操作とリソースを、JSON で書いた設定|~/IAM/latest/UserGuide/access_policies.html
OIDC プロバイダー|IAM の OIDC ID プロバイダー|GitHub などの外部の ID を信頼し、IAM ロールの引き受けを認めるための設定|~/IAM/latest/UserGuide/id_roles_providers_create_oidc.html
一元管理|メンバーアカウントのルートアクセスの一元管理|管理アカウントから、メンバーアカウントのルートの認証情報を削除し、必要な作業だけを行う IAM の機能|~/IAM/latest/UserGuide/id_root-user.html
CredentialChallenge|IAM Identity Center のイベント CredentialChallenge|サインインで、パスワードや MFA の入力を求めたことを示す CloudTrail の記録|~/singlesignon/latest/userguide/understanding-sign-in-events.html
CredentialVerification|IAM Identity Center のイベント CredentialVerification|入力された認証情報の確認が、成功か失敗かを示す CloudTrail の記録|~/singlesignon/latest/userguide/understanding-sign-in-events.html
UserAuthentication|IAM Identity Center のイベント UserAuthentication|求められた認証がすべて終わり、サインインできたことを示す CloudTrail の記録|~/singlesignon/latest/userguide/understanding-sign-in-events.html
アイデンティティベース|アイデンティティベースのポリシー|ユーザー、グループ、ロールに付けて、行える操作を決めるポリシー|~/IAM/latest/UserGuide/access_policies_identity-vs-resource.html
リソースベース|リソースベースのポリシー|S3 バケットなどのリソースに付けて、アクセスできる相手を決めるポリシー|~/IAM/latest/UserGuide/access_policies_identity-vs-resource.html
カスタマー管理ポリシー|カスタマー管理ポリシー|自分のアカウントで作成し、複数のユーザーやロールに付けられる IAM ポリシー|~/IAM/latest/UserGuide/access_policies_managed-vs-inline.html
403 AccessDenied|AccessDenied エラー|アクセス許可がないリクエストに、AWS が返すエラー|~/IAM/latest/UserGuide/troubleshoot_access-denied.html
aws:RequestTag|条件キー aws:RequestTag|リクエストで指定されたタグの値を確認する、IAM の条件キー|~/IAM/latest/UserGuide/reference_policies_condition-keys.html
ec2:CreateAction|条件キー ec2:CreateAction|タグの付与を、RunInstances などの作成の操作のときだけに限定する条件キー|~/AWSEC2/latest/UserGuide/supported-iam-actions-tagging.html
許可セット|アクセス許可セット|IAM Identity Center で、アカウントに割り当てる権限を定義した設定|~/singlesignon/latest/userguide/permissionsetsconcept.html
複数人の承認|マルチパーティ承認|重要な操作を実行する前に、複数の承認者の同意を求める機能|~/mpa/latest/userguide/what-is.html
漏えいした認証情報|Cognito の漏えいした認証情報の検出|ほかのサイトから漏えいしたパスワードでのサインインを、ブロックできる機能|~/cognito/latest/developerguide/cognito-user-pool-settings-compromised-credentials.html
プロファイル|IAM Roles Anywhere のプロファイル|引き受けられるロールと、セッションの権限の上限を決める設定|~/rolesanywhere/latest/userguide/introduction.html
社内の IdP|ID プロバイダー（IdP）|社員の本人確認を行い、結果を AWS などのサービスに渡す、社内のしくみ|~/singlesignon/latest/userguide/manage-your-identity-source-idp.html
本店の AD|Microsoft Active Directory|社員のアカウントとグループを管理する、社内のディレクトリ
本店の Active Directory|Microsoft Active Directory|社員のアカウントとグループを管理する、社内のディレクトリ
サービスアカウント|Kubernetes のサービスアカウント|Pod に割り当てる ID。IAM ロールと関連付けて、AWS の権限を渡す|~/eks/latest/userguide/service-accounts.html
# ---- 組織のポリシーとコントロール
SCP・RCP|SCP と RCP|SCP はメンバーアカウントの操作の上限、RCP はリソースへのアクセスの上限を決める、組織のポリシー|~/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html
RCP と SCP|RCP と SCP|RCP はリソースへのアクセスの上限、SCP はメンバーアカウントの操作の上限を決める、組織のポリシー|~/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html
組織のルート|組織のルート（Root）|組織の最上位の階層。ここに付けたポリシーは、すべての OU とアカウントに適用される|~/organizations/latest/userguide/orgs_getting-started_concepts.html
バックアップポリシー|Organizations のバックアップポリシー|組織のアカウントに、AWS Backup のバックアッププランをまとめて適用するポリシー|~/organizations/latest/userguide/orgs_manage_policies_backup.html
AI オプトアウト|AI サービスのオプトアウトポリシー|AWS の AI サービスが、データをサービスの改善に使わないように設定する、組織のポリシー|~/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html
オプトアウトポリシー|AI サービスのオプトアウトポリシー|AWS の AI サービスが、データをサービスの改善に使わないように設定する、組織のポリシー|~/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html
予防|予防コントロール|SCP や RCP で、違反になる操作を拒否する Control Tower のコントロール|~/controltower/latest/controlreference/controls.html
検出|検出コントロール|AWS Config ルールで、違反しているリソースを見つける Control Tower のコントロール|~/controltower/latest/controlreference/controls.html
プロアクティブ|プロアクティブコントロール|CloudFormation で作成する前に設定を検査し、違反の作成を防ぐ Control Tower のコントロール|~/controltower/latest/controlreference/controls.html
必須のコントロール|Control Tower の必須のコントロール|登録した OU に自動で適用され、無効にできないコントロール|~/controltower/latest/controlreference/controls.html
# ---- ポリシーと設定
バケットポリシー|Amazon S3 バケットポリシー|バケットへのアクセスを許可・拒否する、リソースベースのポリシー|~/AmazonS3/latest/userguide/bucket-policies.html
キーポリシー|AWS KMS のキーポリシー|KMS キーごとに必ず 1 つある、使用と管理を許可する相手を決めるポリシー|~/kms/latest/developerguide/key-policies.html
エンドポイントポリシー|VPC エンドポイントポリシー|エンドポイントを通して使える操作とリソースを制限するポリシー|~/vpc/latest/privatelink/vpc-endpoints-access.html
レスポンスヘッダーポリシー|CloudFront のレスポンスヘッダーポリシー|HSTS や CSP などのヘッダーを、応答に追加する設定|~/AmazonCloudFront/latest/DeveloperGuide/modifying-response-headers.html
Cedar のポリシー|Cedar のポリシー|誰が、どの操作を、どの対象に行えるかを書く、認可のための言語のポリシー|~/verifiedpermissions/latest/userguide/what-is-avp.html
スタックの保護|CloudFormation の削除保護|スタックが誤って削除されるのを防ぐ設定|~/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html
logs:Unmask|アクセス許可 logs:Unmask|マスクされたログの、元の値を表示するために必要な権限|~/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html
# ---- 検出と監視
Security Hub|AWS Security Hub|検出結果を関連付けて、優先して対応するリスクを示すサービス。設定の評価は Security Hub CSPM が行う|~/securityhub/latest/userguide/what-is-securityhub-v2.html
AWS Security Hub|AWS Security Hub|検出結果を関連付けて、優先して対応するリスクを示すサービス。設定の評価は Security Hub CSPM が行う|~/securityhub/latest/userguide/what-is-securityhub-v2.html
Config ルール|AWS Config ルール|リソースの設定が、決めた条件に準拠しているかを評価する設定|~/config/latest/developerguide/evaluate-config.html
カスタムルール|AWS Config カスタムルール|自社の条件を Lambda 関数か Guard のポリシーで書いて評価するルール|~/config/latest/developerguide/evaluate-config_develop-rules.html
カスタムポリシー|AWS Config カスタムポリシールール|自社の条件を、Lambda 関数を使わずに Guard のポリシーで書くルール|~/config/latest/developerguide/evaluate-config_develop-rules.html
Config アグリゲータ|AWS Config アグリゲータ|複数のアカウントとリージョンの評価の結果を、1 か所に集める機能|~/config/latest/developerguide/aggregate-data.html
送信先|CloudWatch Logs の送信先（デスティネーション）|別のアカウントのログを受け取るための設定。送信を許可するアカウントをポリシーで決める|~/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html
CloudWatch 異常検出|CloudWatch 異常検出|過去の値から正常の範囲を学習し、外れた値を見つける機能|~/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html
S3 データイベント|CloudTrail データイベント|S3 のオブジェクトの取得や削除など、データに対する操作の記録。既定では記録されない|~/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html
ログの検証|CloudTrail ログファイルの整合性の検証|ダイジェストファイルを使い、ログが変更・削除されていないかを確認する機能|~/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html
機密度スコア|Macie の機密度スコア|S3 バケットごとに、機密データが見つかった度合いを表す値|~/macie/latest/user/discovery-scoring-s3.html
相関ルール|OpenSearch の相関ルール|異なるログの検出結果を、1 つの脅威として関連付ける条件|~/opensearch-service/latest/developerguide/security-analytics.html
filter|Logs Insights の filter コマンド|条件に一致するログだけに絞るコマンド|~/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html
stats|Logs Insights の stats コマンド|件数や合計などを、項目ごとに集計するコマンド|~/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html
ディメンション|CloudWatch のディメンション|1 つのメトリクスを、サーバーや API ごとに分ける名前と値の組|~/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html
SSM Agent|SSM Agent（Systems Manager エージェント）|サーバーの中で動き、Systems Manager からの操作を実行するソフトウェア|~/systems-manager/latest/userguide/ssm-agent.html
Quick Setup|Systems Manager Quick Setup|パッチポリシーなどの設定を、複数のアカウントとリージョンにまとめて展開する機能|~/systems-manager/latest/userguide/systems-manager-quick-setup.html
パッチベースライン|Patch Manager のパッチベースライン|適用するパッチと、承認までの日数などの条件を決めた設定|~/systems-manager/latest/userguide/patch-manager-patch-baselines.html
レジリエンシーポリシー|Resilience Hub のレジリエンシーポリシー|アプリケーションの RTO と RPO の目標を決めた設定|~/resilience-hub/latest/userguide/resiliency-policies.html
Route 53 ARC|Amazon Application Recovery Controller（ARC）|リージョンや AZ の切り替えを、可用性の高い API で行う機能|~/r53recovery/latest/dg/what-is-route53-recovery.html
タスクトークン|Step Functions のタスクトークン|人の承認などの結果が返るまで、処理を待たせるための値|~/step-functions/latest/dg/connect-to-resource.html
# ---- ネットワークと WAF
ゲートウェイ型|ゲートウェイエンドポイント|ルートテーブルに経路を追加して、S3 と DynamoDB に接続するエンドポイント。追加の料金はない|~/vpc/latest/privatelink/gateway-endpoints.html
インターフェイス型|インターフェイスエンドポイント|サブネットに ENI を作成し、プライベート IP で AWS のサービスに接続するエンドポイント（PrivateLink）|~/vpc/latest/privatelink/create-interface-endpoint.html
logs|CloudWatch Logs 用のインターフェイスエンドポイント|インターネットを経由せずに、VPC から CloudWatch Logs にログを送信するためのエンドポイント|~/AmazonCloudWatch/latest/logs/cloudwatch-logs-and-interface-VPC.html
monitoring|CloudWatch 用のインターフェイスエンドポイント|インターネットを経由せずに、VPC から CloudWatch にメトリクスを送信するためのエンドポイント|~/AmazonCloudWatch/latest/monitoring/cloudwatch-and-interface-VPC.html
Instance Connect Endpoint|EC2 Instance Connect Endpoint|パブリック IP のない EC2 インスタンスに、SSH や RDP で接続するためのエンドポイント|~/AWSEC2/latest/UserGuide/connect-with-ec2-instance-connect-endpoint.html
プレフィックスリスト|マネージドプレフィックスリスト|IP アドレスの範囲の一覧。セキュリティグループやルートテーブルから参照できる|~/vpc/latest/userguide/managed-prefix-lists.html
ブロックパブリックアクセス|VPC ブロックパブリックアクセス|インターネットゲートウェイを使う通信を、リージョンの単位でまとめて止める設定|~/vpc/latest/userguide/security-vpc-bpa.html
除外|VPC ブロックパブリックアクセスの除外|インターネットに公開する VPC やサブネットだけを、ブロックの対象から外す設定|~/vpc/latest/userguide/security-vpc-bpa.html
ブロックのモード|VPC ブロックパブリックアクセスのモード|双方向の通信を止めるか、受信だけを止めるかの選択|~/vpc/latest/userguide/security-vpc-bpa.html
一致の条件|Network Access Analyzer の一致の条件（MatchPaths）|見つけたい経路の、送信元と宛先を指定する条件|~/vpc/latest/network-access-analyzer/what-is-network-access-analyzer.html
除外の条件|Network Access Analyzer の除外の条件（ExcludePaths）|結果から除く経路を指定する条件。ファイアウォールを通る経路などを指定する|~/vpc/latest/network-access-analyzer/what-is-network-access-analyzer.html
VPC 暗号化コントロール|VPC 暗号化コントロール|VPC の中と VPC の間の通信が、暗号化されているかを監視・強制する機能|~/vpc/latest/userguide/vpc-encryption-controls.html
モニタモード|VPC 暗号化コントロールのモニタモード|通信を止めずに、暗号化されていない通信をフローログで見つけるモード|~/vpc/latest/userguide/vpc-encryption-controls.html
強制モード|VPC 暗号化コントロールの強制モード|暗号化に対応しないリソースの作成と通信を防ぐモード|~/vpc/latest/userguide/vpc-encryption-controls.html
ステートフルルール|Network Firewall のステートフルルール|接続の状態を記録しながら、ドメイン名や内容のパターンで通信を検査するルール|~/network-firewall/latest/developerguide/stateful-rule-groups-ips.html
ネットワークポリシー|Kubernetes のネットワークポリシー|Pod の間の通信を、ラベルや名前空間で許可する設定|~/eks/latest/userguide/cni-network-policy.html
AWS Interconnect|AWS Interconnect|AWS とほかのクラウドや拠点を、専用のプライベート接続でつなぐサービス|aws.amazon.com/jp/interconnect/
Anti-DDoS ルール|AWS WAF の Anti-DDoS マネージドルールグループ|アプリケーション層の DDoS 攻撃を見分け、チャレンジやブロックをするルール|~/waf/latest/developerguide/aws-managed-rule-groups-anti-ddos.html
スコープダウン|WAF のスコープダウンステートメント|ルールで評価するリクエストを、条件で絞り込む設定|~/waf/latest/developerguide/waf-rule-scope-down-statements.html
集計のキー|WAF のレートベースルールの集計キー|IP アドレスやヘッダーなど、リクエストを数える単位|~/waf/latest/developerguide/waf-rule-statement-type-rate-based.html
評価の期間|WAF のレートベースルールの評価の期間|リクエストの数を数える時間の幅|~/waf/latest/developerguide/waf-rule-statement-type-rate-based.html
WAF のトークン|AWS WAF のトークン|チャレンジや CAPTCHA に成功したクライアントに発行される、確認済みを示す値|~/waf/latest/developerguide/waf-tokens.html
WAF ポリシー|Firewall Manager の AWS WAF ポリシー|組織のアカウントに、WAF の Web ACL をまとめて適用する設定|~/waf/latest/developerguide/waf-policies.html
内容の監査|Firewall Manager のセキュリティグループの内容の監査ポリシー|許可しすぎているルールを、組織の全アカウントで見つけて直す設定|~/waf/latest/developerguide/security-group-policies.html
使用の監査|Firewall Manager のセキュリティグループの使用の監査ポリシー|使われていない、または重複したセキュリティグループを見つける設定|~/waf/latest/developerguide/security-group-policies.html
# ---- 暗号化とデータ
インポートしたキー|KMS のインポートしたキーマテリアル|自社で生成したキーマテリアルを、KMS キーに取り込んで使う方法|~/kms/latest/developerguide/importing-keys.html
KMS が作るキー|KMS が生成するキーマテリアル|KMS の HSM の中で生成され、平文では外に出ないキー|~/kms/latest/developerguide/concepts.html
プライマリキー|マルチリージョンキーのプライマリキー|ほかのリージョンに複製する元になる KMS キー|~/kms/latest/developerguide/multi-region-keys-overview.html
レプリカキー|マルチリージョンキーのレプリカキー|プライマリキーと同じキーマテリアルを持つ、別のリージョンの KMS キー|~/kms/latest/developerguide/multi-region-keys-overview.html
対称キー|対称 KMS キー|暗号化と復号に同じキーを使う、KMS の標準のキー|~/kms/latest/developerguide/concepts.html
非対称キー|非対称 KMS キー|公開キーと秘密キーの組。署名と検証や、AWS の外での暗号化に使う|~/kms/latest/developerguide/symmetric-asymmetric.html
RotateKeyOnDemand|AWS KMS の RotateKeyOnDemand|KMS キーのローテーションを、すぐに実行する API|~/kms/latest/developerguide/rotate-keys.html
AWS CloudHSM|AWS CloudHSM|専有の HSM を AWS の中で使い、キーを自社だけで管理するサービス|aws.amazon.com/jp/cloudhsm/
自動ローテーション|Secrets Manager の自動ローテーション|シークレットの値を、決めた間隔で自動で更新する機能|~/secretsmanager/latest/userguide/rotating-secrets.html
createSecret|ローテーション関数の createSecret（1 番目）|新しいシークレットの値を生成し、AWSPENDING のラベルで保存する段階|~/secretsmanager/latest/userguide/rotate-secrets_lambda-functions.html
setSecret|ローテーション関数の setSecret（2 番目）|新しい値を、データベースに設定する段階|~/secretsmanager/latest/userguide/rotate-secrets_lambda-functions.html
testSecret|ローテーション関数の testSecret（3 番目）|新しい値で、データベースに接続できるかを確認する段階|~/secretsmanager/latest/userguide/rotate-secrets_lambda-functions.html
finishSecret|ローテーション関数の finishSecret（4 番目）|新しい値に AWSCURRENT のラベルを付け、切り替えを終える段階|~/secretsmanager/latest/userguide/rotate-secrets_lambda-functions.html
AWS Private CA|AWS Private Certificate Authority|社内で使うプライベート証明書を発行する、認証局のサービス|aws.amazon.com/jp/private-ca/
ルート CA|ルート認証局（ルート CA）|信頼の起点になる認証局。下位 CA の証明書だけを発行し、普段は使わない|~/privateca/latest/userguide/ca-hierarchy.html
下位 CA|下位認証局（下位 CA）|ルート CA から証明書を受け、サーバーなどの証明書を発行する認証局|~/privateca/latest/userguide/ca-hierarchy.html
RDS の CA|Amazon RDS の認証局（CA）|RDS のサーバー証明書を発行する認証局。接続する側は、CA の証明書で接続先を確認する|~/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html
cert-manager|cert-manager|Kubernetes で、TLS 証明書の発行と更新を自動化するツール|~/eks/latest/userguide/cert-manager.html
既定の保持|S3 Object Lock の既定の保持期間|バケットに保存する新しいオブジェクトに、自動で保持期間を付ける設定|~/AmazonS3/latest/userguide/object-lock.html
スナップショットロック|EBS スナップショットロック|決めた期間、スナップショットの削除を防ぐ機能|~/ebs/latest/userguide/ebs-snapshot-lock.html
隔離したボールト|AWS Backup の論理エアギャップボールト|バックアップを、AWS が管理する隔離された場所に、変更できない状態で保存するボールト|~/aws-backup/latest/devguide/logicallyairgappedvault.html
ボールトロックポリシー|S3 Glacier のボールトロックポリシー|ロックした後は変更できない、ボールトのアクセスのルール|~/amazonglacier/latest/dev/vault-lock.html
ロックポリシー|S3 Glacier のボールトロックポリシー|ロックした後は変更できない、ボールトのアクセスのルール|~/amazonglacier/latest/dev/vault-lock.html
グローバルテーブル|DynamoDB グローバルテーブル|複数のリージョンで、同じテーブルを読み書きできるようにする機能|~/amazondynamodb/latest/developerguide/GlobalTables.html
ビーコン|AWS Database Encryption SDK のビーコン|暗号化した項目を、復号せずに検索するために保存する短い値|~/database-encryption-sdk/latest/devguide/beacons.html
S3 バケットキー|S3 バケットキー|バケットの単位のキーを一時的に使い、KMS へのリクエストと料金を減らす機能|~/AmazonS3/latest/userguide/bucket-key.html
S3 バッチオペレーション|S3 バッチオペレーション|大量のオブジェクトに、コピーなどの操作をまとめて実行する機能|~/AmazonS3/latest/userguide/batch-ops.html
EFS のライフサイクル|Amazon EFS のライフサイクル管理|使われていないファイルを、料金の低いストレージクラスに移す設定|~/efs/latest/ug/lifecycle-management-efs.html
ネットワーク分離|SageMaker AI のネットワーク分離|学習や推論のコンテナから、外部への通信をすべて止める設定|~/sagemaker/latest/dg/mkt-algo-model-internet-free.html
署名付き URL|Amazon S3 の署名付き URL|期限と操作を決めて発行し、受け取った人だけが一時的に使える URL|~/AmazonS3/latest/userguide/using-presigned-url.html
# ---- 開発と AI
ガードレール|Amazon Bedrock ガードレール|有害な内容、禁止する話題、機密情報を、入力と出力の両方で検査してブロックする機能|aws.amazon.com/jp/bedrock/guardrails/
Bedrock Guardrails|Amazon Bedrock ガードレール|有害な内容、禁止する話題、機密情報を、入力と出力の両方で検査してブロックする機能|aws.amazon.com/jp/bedrock/guardrails/
terraform plan|Terraform の plan コマンド|実行する前に、リソースの変更の内容を表示するコマンド|developer.hashicorp.com/terraform/cli/commands/plan
terraform apply|Terraform の apply コマンド|計画した変更を、実際に実行するコマンド|developer.hashicorp.com/terraform/cli/commands/apply
GitHub Actions|GitHub Actions|GitHub のリポジトリの変更をきっかけに、ビルドやデプロイを自動で実行する機能|docs.github.com/ja/actions
Git リポジトリ|Git リポジトリ|ソースコードと変更の履歴を保存する場所
リソース共有|AWS RAM のリソース共有|共有するリソース、相手のアカウント、許可する操作をまとめた設定|~/ram/latest/userguide/what-is.html
Tag Editor|タグエディタ（Tag Editor）|複数のリージョンのリソースを検索し、タグをまとめて変更するツール|~/tag-editor/latest/userguide/tagging.html
設定ポリシー|Security Hub CSPM の設定ポリシー|有効にする基準とコントロールを、OU やアカウントにまとめて適用する設定|~/securityhub/latest/userguide/configuration-policies-overview.html
ワークロード|Well-Architected Tool のワークロード|見直しの対象として登録する、1 つのシステムのリソースとコードのまとまり|~/wellarchitected/latest/userguide/workloads.html
# ---- IoT
モノ（Thing）|AWS IoT のモノ（Thing）|AWS IoT に登録した、1 台の機器を表す設定|~/iot/latest/developerguide/iot-thing-management.html
トピック|MQTT のトピック|機器が送受信するメッセージの宛先を表す名前|~/iot/latest/developerguide/topics.html
Device Defender|AWS IoT Device Defender|機器の設定を監査し、いつもと違う通信を検出するサービス|aws.amazon.com/jp/iot-device-defender/
X-Frame-Options|X-Frame-Options ヘッダー|ページを、ほかのサイトの枠（iframe）の中に表示できるかを決めるヘッダー|~/AmazonCloudFront/latest/DeveloperGuide/understanding-response-headers-policies.html
''')

FRAME = _read('''
cloud|AWS Cloud|AWS の中の範囲。枠の外は、利用者、社内の拠点、ほかの会社
region|リージョン|AWS のデータセンターがある地域。多くのサービスは、リージョンごとに設定する|~/global-infrastructure/latest/regions/aws-regions.html
acct|AWS アカウント|リソース、権限、請求を分ける単位。別のアカウントからは、許可しない限りアクセスできない|~/accounts/latest/reference/accounts-welcome.html
vpc|VPC|AWS の中に作成する、論理的に分離した仮想ネットワーク|~/vpc/latest/userguide/what-is-amazon-vpc.html
az|アベイラビリティーゾーン（AZ）|リージョンの中の、独立したデータセンターのまとまり|~/global-infrastructure/latest/regions/aws-availability-zones.html
public|パブリックサブネット|インターネットゲートウェイへのルートがあるサブネット|~/vpc/latest/userguide/configure-subnets.html
private|プライベートサブネット|インターネットから直接接続できないサブネット|~/vpc/latest/userguide/configure-subnets.html
sg|セキュリティグループ|ENI ごとに、許可する通信を決める仮想ファイアウォール|~/vpc/latest/userguide/vpc-security-groups.html
asg|Auto Scaling グループ|台数を自動で増減する、EC2 インスタンスのまとまり|~/autoscaling/ec2/userguide/auto-scaling-groups.html
org|AWS Organizations の組織|複数の AWS アカウントを、まとめて管理する範囲|~/organizations/latest/userguide/orgs_introduction.html
ou|組織単位（OU）|組織の中でアカウントをまとめ、SCP などのポリシーを適用する単位|~/organizations/latest/userguide/orgs_manage_ous.html
dc|社内の拠点|AWS の外にある、自社の拠点やデータセンター
vendor|AWS の外の組織|自社の拠点やほかの会社など、AWS の外の範囲
''')
SUB = [(re.compile(p), k) for p, k in ((r'SCP', 'SCP'), (r'RCP', 'RCP'), (r'\bSG\b|SG$', 'セキュリティグループ'))]      # 「本番の SCP」のように、用語を含む札

norm = lambda t: re.sub(r'^(AWS|Amazon) |[ 　（）()・]', '', t).lower()
def find(ic, label, terms):
    """→ (鍵, 公式名, 説明, URL, 札の名前。公式名と同じなら空)"""
    base = ICON.get(ic, ('', '', '')); hit = None
    if label in LABEL: hit = ('l:' + label, *LABEL[label])
    elif label and base[0] and (norm(label) in norm(base[0]) or norm(base[0]) in norm(label)): hit = (ic, *base)
    elif label in terms: hit = ('t:' + label, label, terms[label], base[2] if ic not in ('permissions', 'tag', 'doc') else '')
    else:
        for rx, k in SUB:
            if rx.search(label) and k in terms and ic in ('permissions', 'orgs', 'sg', 's3'): hit = ('t:' + k, k, terms[k], ''); break
    hit = hit or ((ic, *base) if base[0] else None)
    if not hit: return None
    return (*hit, '' if not label or norm(label) in norm(hit[1]) or norm(hit[1]) in norm(label) and len(norm(label)) - len(norm(hit[1])) < 2 else label)
