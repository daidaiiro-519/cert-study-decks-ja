"""SCS-C03 の構成図で、アイコンと札にマウスを置いたときに出す説明。
ICON  アイコン → (公式名, 説明, 公式ページ)。全デッキ共通の tools/make/parts/svc.json に、OWN（共通に無い物と、SCS で意味が違う物）を足す
LABEL 札の名前 → (公式名, 説明, 公式ページ)。アイコンより先に引く（同じアイコンを、いろいろな機能に使うため）
FRAME 枠の種類 → (名前, 説明, 公式ページ)
どれにも無い札は、用語集（scs_terms.py）、アイコンの順に引く。"""
import json, os, re
_D = 'https://docs.aws.amazon.com/ja_jp/'
def _read(t):
    out = {}
    for l in t.strip().split('\n'):
        if not l.strip() or l.startswith('#'): continue
        k, n, d, *u = [x.strip() for x in l.split('|')]
        u = u[0] if u and u[0] else ''; out[k] = (n, d, _D + u[2:] if u.startswith('~/') else u if u.startswith('https://') else 'https://' + u if u else '')
    return out

OWN = _read('''
# ---- ID とアクセス
user|ユーザー|1 人の利用者や、1 つの ID を表すアイコン
users|利用者・担当者|人やチームを表すアイコン。AWS のサービスではない
permissions|アクセス許可・ポリシー|誰が、どの操作を、どのリソースに行えるかを決める設定|~/IAM/latest/UserGuide/access_policies.html
accessanalyzer|IAM Access Analyzer|外部と共有しているリソースと未使用のアクセスを見つけ、ポリシーを検証する IAM の機能|~/IAM/latest/UserGuide/what-is-access-analyzer.html
tempcred|一時的な認証情報|AWS STS が発行する、期限のある認証情報。期限が過ぎると使えない|~/IAM/latest/UserGuide/id_credentials_temp.html
longcred|IAM のアクセスキー|プログラムから AWS を使うための認証情報。期限がないため、漏えいすると使われ続ける|~/IAM/latest/UserGuide/id_credentials_access-keys.html
mfa|多要素認証（MFA）|パスワードに加えて、パスキーや認証アプリなどで本人を確認する方法|~/IAM/latest/UserGuide/id_credentials_mfa.html
rolesanywhere|IAM Roles Anywhere|AWS の外のサーバーが、証明書を使って IAM ロールの一時的な認証情報を受け取る機能|~/rolesanywhere/latest/userguide/introduction.html
avp|Amazon Verified Permissions|アプリケーションの中の認可を、Cedar のポリシーで判定するサービス|aws.amazon.com/jp/verified-permissions/
verifiedaccess|AWS Verified Access|VPN を使わずに、利用者と端末をリクエストごとに確認して、社内アプリケーションに接続させるサービス|aws.amazon.com/jp/verified-access/
managedad|AWS Managed Microsoft AD|AWS が運用する Microsoft Active Directory。社内の Active Directory と信頼関係を結べる|~/directoryservice/latest/admin-guide/directory_microsoft_ad.html
saml|SAML 2.0|ID プロバイダーとサービスの間で、認証の結果を受け渡す標準の形式|~/IAM/latest/UserGuide/id_roles_providers_saml.html
# ---- 検出と対応
securityhub|AWS Security Hub CSPM|リソースの設定をセキュリティの基準で評価し、検出結果を集約するサービス|aws.amazon.com/jp/security-hub/
securitylake|Amazon Security Lake|セキュリティのログを、標準のスキーマ（OCSF）で S3 に集約するサービス|aws.amazon.com/jp/security-lake/
securityir|AWS Security Incident Response|検出結果の優先付けと、AWS の専門家による対応の支援を提供するサービス|aws.amazon.com/jp/security-incident-response/
auditmanager|AWS Audit Manager|基準に合わせて、監査の証拠を自動で集めるサービス。新規の受付は終了|aws.amazon.com/jp/audit-manager/
# ---- ログと監視
cwalarm|Amazon CloudWatch アラーム|メトリクスがしきい値を超えたときに、通知や操作を実行する機能|~/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html
cwmask|CloudWatch Logs のデータ保護ポリシー|ログの中のカード番号などの機密データを検出し、マスクする機能|~/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html
cwmetrics|Amazon CloudWatch メトリクス|リソースとアプリケーションの状態を、時間ごとの数値で記録する機能|~/AmazonCloudWatch/latest/monitoring/working_with_metrics.html
cwoam|CloudWatch のクロスアカウントオブザーバビリティ|複数のアカウントのメトリクス、ログ、トレースを、モニタリングアカウントでまとめて見る機能|~/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html
grafana|Amazon Managed Grafana|複数のデータソースのメトリクスとログを、1 つのダッシュボードに表示するサービス|aws.amazon.com/jp/grafana/
flowlogs|VPC フローログ|VPC の通信の送信元、宛先、ポート、許可か拒否かを記録する機能|~/vpc/latest/userguide/flow-logs.html
ebrule|Amazon EventBridge ルール|条件に一致したイベントを、指定したターゲットに送信する設定|~/eventbridge/latest/userguide/eb-rules.html
scheduler|Amazon EventBridge スケジューラ|決めた日時や間隔で、処理を実行する機能|~/scheduler/latest/UserGuide/what-is-scheduler.html
# ---- Systems Manager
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
resolver|Amazon Route 53 VPC Resolver|VPC の名前解決を行い、オンプレミスの DNS とも連携できる機能（旧 Route 53 Resolver）|~/Route53/latest/DeveloperGuide/resolver.html
dnsfw|Route 53 Resolver DNS Firewall|VPC からの DNS の問い合わせを、ドメイン名のリストで許可・ブロックする機能|~/Route53/latest/DeveloperGuide/resolver-dns-firewall.html
dnslog|Route 53 VPC Resolver クエリログ|VPC からの DNS の問い合わせを記録する機能|~/Route53/latest/DeveloperGuide/resolver-query-logs.html
hostedzone|Route 53 ホストゾーン|ドメインの DNS レコードを管理する単位。プライベートホストゾーンは、指定した VPC の中だけで使える|~/Route53/latest/DeveloperGuide/hosted-zones-working-with.html
routing|ルートテーブル|通信の宛先ごとに、次の送り先を決める VPC の設定|~/vpc/latest/userguide/VPC_Route_Tables.html
eni|Elastic Network Interface（ENI）|VPC の中の仮想のネットワークカード。IP アドレスとセキュリティグループを設定する|~/AWSEC2/latest/UserGuide/using-eni.html
vpce|VPC エンドポイント|インターネットを経由せずに、VPC から AWS のサービスに接続するための機能|~/vpc/latest/privatelink/concepts.html
cgw|カスタマーゲートウェイ|Site-to-Site VPN で、オンプレミス側の機器の情報を登録する AWS のリソース|~/vpn/latest/s2svpn/your-cgw.html
nfwep|ファイアウォールエンドポイント|Network Firewall の検査に通信を通すために、サブネットに作成するエンドポイント|~/network-firewall/latest/developerguide/firewall-components.html
nwaa|Network Access Analyzer|条件に一致する意図しない経路を、ネットワークの設定から見つける VPC の機能|~/vpc/latest/network-access-analyzer/what-is-network-access-analyzer.html
# ---- エッジの保護
wafrule|AWS WAF ルール|リクエストの条件と、一致したときの動作（許可、ブロック、カウントなど）を決める設定|~/waf/latest/developerguide/waf-rules.html
wafmanaged|AWS WAF マネージドルール|AWS や AWS Marketplace の販売者が用意し、更新する WAF のルールのまとまり|~/waf/latest/developerguide/aws-managed-rule-groups.html
wafbot|AWS WAF Bot Control|ボットのリクエストを見分け、許可、ブロック、チャレンジを選べるマネージドルールグループ|~/waf/latest/developerguide/waf-bot-control.html
shieldadv|AWS Shield Advanced|高度な DDoS 攻撃の検出と緩和、専門チーム（SRT）の支援を受けられる有料のサービス|~/waf/latest/developerguide/ddos-advanced-summary.html
# ---- 暗号化とシークレット
pca|AWS Private Certificate Authority|社内で使うプライベート証明書を発行する、認証局のサービス|aws.amazon.com/jp/private-ca/
tls|TLS 証明書|通信の暗号化と、接続先の確認に使う証明書|~/acm/latest/userguide/acm-overview.html
signer|AWS Signer|コードやコンテナイメージに、改ざんされていないことを確認するための署名を付けるサービス|~/signer/latest/developerguide/Welcome.html
# ---- ストレージとバックアップ
objectlock|Amazon S3 Object Lock|決めた期間、オブジェクトの上書きと削除を防ぐ S3 の機能|~/AmazonS3/latest/userguide/object-lock.html
s3replication|Amazon S3 レプリケーション|オブジェクトを、別のバケットに自動でコピーする機能|~/AmazonS3/latest/userguide/replication.html
glaciervault|S3 Glacier のボールト|アーカイブの保存先。ボールトロックで、変更できないポリシーを設定できる|~/amazonglacier/latest/dev/working-with-vaults.html
snapshot|Amazon EBS スナップショット|EBS ボリュームの、ある時点の内容を保存したバックアップ|~/ebs/latest/userguide/ebs-snapshots.html
dlm|Amazon Data Lifecycle Manager|EBS スナップショットと AMI の作成、コピー、削除を自動化する機能|~/ebs/latest/userguide/snapshot-lifecycle.html
backupvault|AWS Backup のボールト|復旧ポイント（バックアップ）の保存先。アクセスポリシーと暗号化キーを設定できる|~/aws-backup/latest/devguide/vaults.html
vaultlock|AWS Backup ボールトロック|決めた保持期間の間、バックアップの削除と変更を防ぐ機能|~/aws-backup/latest/devguide/vault-lock.html
disk|データのコピー|AWS の外に保管する、データのコピーを表すアイコン
# ---- コンピューティングとコンテナ
ami|Amazon マシンイメージ（AMI）|OS と設定を含む、EC2 インスタンスの起動に使うイメージ|~/AWSEC2/latest/UserGuide/AMIs.html
fargate|Amazon ECS（AWS Fargate）|コンテナのデプロイと実行を管理するサービス。Fargate では、サーバーの管理が要らない|aws.amazon.com/jp/fargate/
# ---- AI
agentcore2|Amazon Bedrock AgentCore|AI エージェントの実行、ID、ツールへの接続を管理するサービス|aws.amazon.com/jp/bedrock/agentcore/
textract|AWS の AI サービス（Amazon Textract など）|文書の読み取りや翻訳などを行う、学習済みのモデルを使ったサービス|aws.amazon.com/jp/textract/
# ---- 複数アカウントとガバナンス
account|AWS アカウント|リソース、権限、請求を分ける単位。別のアカウントからは、許可しない限りアクセスできない|~/accounts/latest/reference/accounts-welcome.html
ctlake|AWS Control Tower|複数アカウントの環境（ランディングゾーン）を作成し、コントロールで統制するサービス|aws.amazon.com/jp/controltower/
servicecatalog|AWS Service Catalog|承認したテンプレートを製品として公開し、利用者が決められた範囲で作成できるサービス|aws.amazon.com/jp/servicecatalog/
resexp|AWS Resource Groups|タグなどの条件で、リソースをグループにまとめる機能|~/ARG/latest/userguide/resource-groups.html
wat|AWS Well-Architected Tool|ワークロードを、ベストプラクティスの質問で見直し、リスクを記録するサービス|aws.amazon.com/jp/well-architected-tool/
resiliencehub|AWS Resilience Hub|アプリケーションの回復力を、RTO と RPO の目標に対して評価するサービス|aws.amazon.com/jp/resilience-hub/
fis|AWS Fault Injection Service（FIS）|障害を意図的に起こす実験で、システムの回復力を検証するサービス|aws.amazon.com/jp/fis/
console|AWS マネジメントコンソール|ブラウザで AWS のサービスを操作する画面|aws.amazon.com/jp/console/
# ---- 開発とデプロイ
cfntemplate|CloudFormation テンプレート|作成するリソースと設定を、YAML か JSON で書いたファイル|~/AWSCloudFormation/latest/UserGuide/template-guide.html
cfnstack|CloudFormation のスタック|1 つのテンプレートから作成し、まとめて管理するリソースの集まり|~/AWSCloudFormation/latest/UserGuide/stacks.html
cffn|AWS CloudFormation Hooks|リソースの作成や更新の前に設定を検査し、違反をブロックできる機能|~/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html
code|ソースコード|アプリケーションやインフラストラクチャの設定を書いたファイル。Git などで管理する
# ---- IoT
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

ICON = {**{k: tuple(v) for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../parts/svc.json'), encoding='utf-8')).items()}, **OWN}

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
一元管理|メンバーアカウントのルートアクセスの一元管理|管理アカウントから、メンバーアカウントのルートの認証情報を削除し、必要な作業だけを行う IAM の機能|~/IAM/latest/UserGuide/id_root-enable-root-access.html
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
機密スコア|Macie の機密スコア|S3 バケットごとに、機密データが見つかった度合いを表す値|~/macie/latest/user/discovery-scoring-s3.html
相関ルール|OpenSearch の相関ルール|異なるログの検出結果を、1 つの脅威として関連付ける条件|~/opensearch-service/latest/developerguide/security-analytics.html
filter|Logs Insights の filter コマンド|条件に一致するログだけに絞るコマンド|~/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html
stats|Logs Insights の stats コマンド|件数や合計などを、項目ごとに集計するコマンド|~/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html
ディメンション|CloudWatch のディメンション|1 つのメトリクスを、サーバーや API ごとに分ける名前と値の組|~/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html
SSM Agent|SSM Agent（Systems Manager エージェント）|サーバーの中で動き、Systems Manager からの操作を実行するソフトウェア|~/systems-manager/latest/userguide/ssm-agent.html
Quick Setup|Systems Manager Quick Setup|パッチポリシーなどの設定を、複数のアカウントとリージョンにまとめて展開する機能|~/systems-manager/latest/userguide/systems-manager-quick-setup.html
パッチベースライン|Patch Manager のパッチベースライン|適用するパッチと、承認までの日数などの条件を決めた設定|~/systems-manager/latest/userguide/patch-manager-patch-baselines.html
レジリエンシーポリシー|Resilience Hub のレジリエンシーポリシー|アプリケーションの RTO と RPO の目標を決めた設定|~/resilience-hub/latest/userguide/resiliency-policies.html
ARC|Amazon Application Recovery Controller（ARC）|リージョンや AZ の切り替えを、可用性の高い API で行うサービス|~/r53recovery/latest/dg/what-is-route53-recovery.html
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
モニタリングモード|VPC 暗号化コントロールのモニタリングモード|通信を止めずに、暗号化されていない通信をフローログで見つけるモード|~/vpc/latest/userguide/vpc-encryption-controls.html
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
cert-manager|cert-manager|Kubernetes で、TLS 証明書の発行と更新を自動化するツール|https://docs.aws.amazon.com/eks/latest/userguide/community-addons.html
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
# ---- 4.2〜6.3 の追加
社内の認証局|プライベート認証局（CA）|社内用の証明書を発行する認証局。IAM Roles Anywhere では、トラストアンカーに登録して信頼する|~/rolesanywhere/latest/userguide/introduction.html
担当の変更|IdP の属性の変更|IdP の属性を変えると、次に渡すセッションタグの値が変わり、ABAC で使えるリソースも変わる
1 つのポリシー|ABAC のポリシー|aws:PrincipalTag と aws:ResourceTag の値が同じときだけ、操作を許可するポリシー|~/IAM/latest/UserGuide/reference_policies_condition-keys.html
テスト環境|テスト用のアカウント|本番と分けた AWS アカウント。変更を本番に適用する前に、実際の動作を確認する|~/accounts/latest/reference/accounts-welcome.html
有効な権限|有効なアクセス許可|SCP やアクセス許可の境界の上限と、IAM ポリシーの両方で許可された操作の範囲|~/IAM/latest/UserGuide/access_policies.html
作成の条件|条件キー iam:PermissionsBoundary|ロールを作成するときに、決めたアクセス許可の境界を付けることを必須にする条件キー
DeleteTable|DynamoDB の DeleteTable|テーブルと、その中のすべての項目を削除する API の操作|aws.amazon.com/jp/dynamodb/
permissions:結果|Policy Simulator の評価の結果|操作ごとの許可か拒否と、その判定に使われたポリシーのステートメントを示す表示|~/IAM/latest/UserGuide/access_policies_testing-policies.html
条件の値|条件キーの値|送信元 IP や MFA の有無など、Policy Simulator の評価に使うリクエストの条件の値|~/IAM/latest/UserGuide/access_policies_testing-policies.html
S3・KMS・SQS・IAM|IAM Access Analyzer が分析するリソース|バケットポリシーや信頼ポリシーなど、リソースベースのポリシーで外部と共有できるリソース|~/IAM/latest/UserGuide/what-is-access-analyzer.html
accessanalyzer:検出結果|IAM Access Analyzer の検出結果|共有されたリソース、アクセスできる外部のプリンシパル、許可された操作と条件を示す記録|~/IAM/latest/UserGuide/what-is-access-analyzer.html
管理者の権限|管理者権限（AdministratorAccess）|すべてのサービスの、すべての操作を許可する AWS 管理ポリシーの権限|~/IAM/latest/UserGuide/access_policies_managed-vs-inline.html
管理者権限|管理者権限（AdministratorAccess）|すべてのサービスの、すべての操作を許可する AWS 管理ポリシーの権限|~/IAM/latest/UserGuide/access_policies_managed-vs-inline.html
HTTP リスナー|ALB の HTTP リスナー|80 番ポートで受けたリクエストを、リダイレクトのアクションで HTTPS に誘導するリスナー|aws.amazon.com/jp/elasticloadbalancing/application-load-balancer/
HTTPS リスナー|ALB の HTTPS リスナー|証明書とセキュリティポリシーを設定し、クライアントとの TLS を終端するリスナー|aws.amazon.com/jp/elasticloadbalancing/application-load-balancer/
許可の評価|IAM のポリシーの評価|明示的な拒否がなく、許可するポリシーがあるときだけ、リクエストを認める判定|~/IAM/latest/UserGuide/access_policies.html
途中の通信|暗号化されていない通信（平文）|TLS を使わない接続で流れるデータ。通信の経路で、内容を読み取られるおそれがある|~/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html
接続先の名前の照合|サーバー証明書のホスト名の検証|証明書の発行元に加えて、接続先のホスト名が証明書の名前と一致するかを確認する（verify-full）|~/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html
Lambda オーソライザー|API Gateway の Lambda オーソライザー|リクエストの内容を Lambda 関数で確認し、許可か拒否のポリシーを返す認可の機能|aws.amazon.com/jp/api-gateway/
s3:トラストストア|API Gateway の相互 TLS のトラストストア|信頼する CA の証明書をまとめた PEM ファイル。S3 に置き、カスタムドメイン名に設定する|aws.amazon.com/jp/api-gateway/
インターフェイスエンドポイント|インターフェイスエンドポイント|サブネットに ENI を作成し、PrivateLink で AWS やほかの VPC のサービスに接続するエンドポイント|~/vpc/latest/privatelink/create-interface-endpoint.html
攻撃者の S3|ほかのアカウントの S3 バケット|NAT ゲートウェイ経由では接続できる。エンドポイントポリシーで、自社のバケットだけに限定できる|~/vpc/latest/privatelink/vpc-endpoints-access.html
プライベート DNS|インターフェイスエンドポイントのプライベート DNS|AWS のサービスの標準の DNS 名を、VPC の中でエンドポイントのプライベート IP に解決する設定|~/vpc/latest/privatelink/create-interface-endpoint.html
古い VPN|リモートアクセス VPN|社外の端末から、社内のネットワークや VPC に接続する VPN。接続先の範囲の制限が必要になる|aws.amazon.com/jp/vpn/client-vpn/
関連付けたサブネット|Client VPN のターゲットネットワーク|エンドポイントに関連付けたサブネット。端末の通信は、ここに作られた ENI を通って VPC に入る|aws.amazon.com/jp/vpn/client-vpn/
注文の Pod|Kubernetes の Pod|1 つ以上のコンテナを動かす、Kubernetes の最小の単位。EC2 のノードか Fargate で動く|aws.amazon.com/jp/eks/
支払いの Pod|Kubernetes の Pod|1 つ以上のコンテナを動かす、Kubernetes の最小の単位。EC2 のノードか Fargate で動く|aws.amazon.com/jp/eks/
侵害された Pod|Kubernetes の Pod|1 つ以上のコンテナを動かす、Kubernetes の最小の単位。EC2 のノードか Fargate で動く|aws.amazon.com/jp/eks/
認可のルール|サービスメッシュの認可ポリシー|証明書で確認した接続元のサービスごとに、呼び出しを許可するかを決める設定
EMR のノード|Amazon EMR のノード|処理を分担する EC2 インスタンス。処理の途中で、ノードの間でデータを交換する|aws.amazon.com/jp/emr/
emr:別のノード|Amazon EMR のノード|処理を分担する EC2 インスタンス。処理の途中で、ノードの間でデータを交換する|aws.amazon.com/jp/emr/
PEM の証明書|EMR の転送中の暗号化に使う証明書|PEM 形式の証明書とプライベートキーを zip にまとめて S3 に置き、セキュリティ設定で指定する|~/emr/latest/ManagementGuide/emr-data-encryption-options.html
emr:セキュリティ設定|Amazon EMR のセキュリティ設定|保管中と転送中の暗号化などを定義し、クラスターの作成時に指定する、再利用できる設定|~/emr/latest/ManagementGuide/emr-data-encryption-options.html
emr:新しいクラスター|Amazon EMR のクラスター|処理を分担する EC2 インスタンス（ノード）の集まり。セキュリティ設定は、作成時に指定する|aws.amazon.com/jp/emr/
emr:ノード間の通信|Amazon EMR の転送中の暗号化|Spark や Hadoop などの通信を、セキュリティ設定で指定した証明書の TLS で暗号化する機能|~/emr/latest/ManagementGuide/emr-data-encryption-options.html
ローカルディスク|Amazon EMR のローカルディスクの暗号化|インスタンスストアと EBS に書かれるデータを、KMS などのキーで暗号化する設定|~/emr/latest/ManagementGuide/emr-data-encryption-options.html
学習インスタンス 1|SageMaker AI の学習インスタンス|学習ジョブのコンテナを動かすインスタンス。分散学習では、モデルの重みなどを交換する|~/sagemaker/latest/dg/how-it-works-training.html
学習インスタンス 2〜4|SageMaker AI の学習インスタンス|学習ジョブのコンテナを動かすインスタンス。分散学習では、モデルの重みなどを交換する|~/sagemaker/latest/dg/how-it-works-training.html
IAM の条件キー|条件キー sagemaker:InterContainerTrafficEncryption|コンテナ間の通信を暗号化しない学習ジョブの作成を、拒否するために使う条件キー
sdk:署名|AWS Database Encryption SDK の署名|暗号化した項目に付け、読み取るときに、改ざんされていないかを検証するための値
キーの要件|暗号化キーの要件|キーの生成と管理を誰が行うか、専用の HSM が必要かなど、キーの種類を選ぶための条件
rds:設定の変更|RDS の DB インスタンスの変更|保管時の暗号化は作成時に決まり、作成した後に設定の変更で有効にすることはできない|aws.amazon.com/jp/rds/
DB スナップショット|Amazon RDS の DB スナップショット|DB インスタンス全体のバックアップ。暗号化していない DB からは、暗号化なしで作成される|aws.amazon.com/jp/rds/
暗号化したコピー|DB スナップショットの暗号化したコピー|コピーのときに KMS キーを指定して暗号化する。ここから、暗号化した DB を復元できる|aws.amazon.com/jp/rds/
新しいバージョン|S3 のオブジェクトの新しいバージョン|バージョニングで、上書きのたびに作られる。Object Lock の保持期間は、バージョンごとに付く|~/AmazonS3/latest/userguide/object-lock.html
バージョンの削除|S3 のバージョンを指定した削除|オブジェクトのバージョンを完全に削除する操作。Object Lock の保持期間中は拒否される|~/AmazonS3/latest/userguide/object-lock.html
ボールトアクセスポリシー|S3 Glacier のボールトアクセスポリシー|ボールトへのアクセスを管理するポリシー。ボールトロックポリシーと違い、いつでも変更できる|~/amazonglacier/latest/dev/vault-lock.html
担当者の zip|署名のないデプロイパッケージ|コード署名の設定が Enforce の Lambda 関数では、署名を検証できず、デプロイが拒否される|aws.amazon.com/jp/lambda/
コード署名の設定|Lambda のコード署名の設定|許可する署名プロファイルと、検証に失敗したときの動作（Enforce は拒否、Warn は警告）を決める設定|aws.amazon.com/jp/lambda/
s3:アップロード|S3 へのチェックサム付きのアップロード|送信側が計算した値をヘッダーに付けると、S3 が受信したデータから計算した値と比較する|aws.amazon.com/jp/s3/
オブジェクトのメタデータ|S3 のオブジェクトのメタデータ|オブジェクトと一緒に保存される情報。アップロードのときのチェックサムも、後から取得できる|aws.amazon.com/jp/s3/
以前のバージョン|S3 の以前のバージョン（最新以外のバージョン）|上書きや削除の後に残るバージョン。NoncurrentVersionExpiration のルールで完全に削除する|~/AmazonS3/latest/userguide/intro-lifecycle-rules.html
s3:期限切れ|S3 ライフサイクルの有効期限（Expiration）|バージョニングが有効なバケットでは、完全には削除されず、削除マーカーが追加される|~/AmazonS3/latest/userguide/intro-lifecycle-rules.html
未完了のアップロード|S3 の未完了のマルチパートアップロード|途中で止まったアップロードのパート。保存の料金がかかるため、日数を決めて自動で中止する|~/AmazonS3/latest/userguide/intro-lifecycle-rules.html
fsxl:自動バックアップ|Amazon FSx の自動日次バックアップ|保持期間は最大 90 日で、0 日にすると作成されない。ファイルシステムを削除すると、一緒に削除される|~/fsx/latest/LustreGuide/using-backups-fsx.html
スナップショットポリシー|Data Lifecycle Manager のスナップショットポリシー|対象のタグ、作成の間隔、保持する数を決め、EBS スナップショットを自動で作成・削除する設定|~/ebs/latest/userguide/snapshot-lifecycle.html
イベントベースのポリシー|Data Lifecycle Manager のイベントベースのポリシー|スナップショットが共有されたことをきっかけに、自分のアカウントへ自動でコピーする設定|~/ebs/latest/userguide/snapshot-lifecycle.html
復元テスト|AWS Backup の復元テスト|復旧ポイントを定期的に自動で復元し、復元できることと、かかる時間を確認する機能|aws.amazon.com/jp/backup/
複製先のバケット|S3 レプリケーションの送信先バケット|別のリージョンやアカウントに、オブジェクトのコピーを保存するバケット。両方でバージョニングが必要|~/AmazonS3/latest/userguide/replication.html
複製先の Amazon S3|S3 レプリケーションの送信先バケット|別のリージョンやアカウントに、オブジェクトのコピーを保存するバケット。両方でバージョニングが必要|~/AmazonS3/latest/userguide/replication.html
バケットの暗号化設定|S3 バケットのデフォルトの暗号化|新しいオブジェクトの暗号化の方法を決める設定。SSE-C を使う書き込みもブロックできる|aws.amazon.com/jp/s3/
DataSync エージェント|AWS DataSync エージェント|オンプレミスに置く仮想マシン。NFS や SMB のストレージを読み取り、TLS で AWS に送信する|aws.amazon.com/jp/datasync/
検証と差分の転送|DataSync のデータの検証と増分転送|変更のあったデータだけを転送し、送信元と送信先のチェックサムを比べて一致を確認する機能|aws.amazon.com/jp/datasync/
Amazon RDS と Amazon EBS|Amazon RDS と Amazon EBS|RDS はデータベース、EBS は EC2 のブロックストレージ。保管時の暗号化は、どちらも作成時に決まる
Amazon EFS と Amazon FSx|Amazon EFS と Amazon FSx|マネージドの共有ファイルシステム。EFS は NFS、FSx は Lustre や Windows などに対応する
ローテーション関数|Secrets Manager のローテーション関数|シークレットとデータベースのパスワードを、4 つのステップで更新する Lambda 関数|~/secretsmanager/latest/userguide/rotate-secrets_lambda-functions.html
管理者のシークレット|交代ユーザー戦略で使う管理者のシークレット|もう 1 人のデータベースユーザーの作成と、パスワードの変更に使う、管理者の認証情報|~/secretsmanager/latest/userguide/rotating-secrets.html
現在のシークレット|AWSCURRENT のシークレット|ステージングラベル AWSCURRENT が付いたバージョン。アプリケーションは、既定でこれを取得する|~/secretsmanager/latest/userguide/rotating-secrets.html
切り替え後のシークレット|新しい AWSCURRENT のシークレット|接続を試した後に、AWSCURRENT のラベルを移したバージョン。前のバージョンは AWSPREVIOUS になる|~/secretsmanager/latest/userguide/rotating-secrets.html
大阪のレプリカ|Secrets Manager のレプリカシークレット|別のリージョンに複製したシークレット。プライマリの値を更新すると、自動で反映される|aws.amazon.com/jp/secrets-manager/
チャット|社外のチャットサービス|メッセージが履歴と端末に残り、見られる人も多いため、認証情報の共有には使わない
KMS キーを作成|キーマテリアルのない KMS キーの作成|オリジンに EXTERNAL を指定し、自社のキーマテリアルをインポートするための KMS キーを作る操作|~/kms/latest/developerguide/importing-keys.html
パブリックキーとトークン|ラッピングパブリックキーとインポートトークン|キーマテリアルの暗号化に使うパブリックキーと、インポートのときに渡すトークン。24 時間で期限が切れる|~/kms/latest/developerguide/importing-keys.html
KMS にインポート|KMS へのキーマテリアルのインポート|暗号化したキーマテリアルとインポートトークンを渡し、KMS キーで使えるようにする操作|~/kms/latest/developerguide/importing-keys.html
外部キーマネージャー|外部キーマネージャー|外部キーストア（XKS）で使う、AWS の外のキー管理システム。キーを AWS に渡さずに、暗号化と復号を行う
Lambda と Guardrails|Lambda 関数と Amazon Bedrock ガードレール|Lambda 関数がメッセージをガードレールで検査し、機密情報をマスクしてから次のトピックに送る構成|aws.amazon.com/jp/bedrock/guardrails/
kms:ローテーション|マルチリージョンキーのローテーション|自動ローテーションはプライマリキーで設定する。新しいキーマテリアルは、レプリカキーにも反映される|~/kms/latest/developerguide/multi-region-keys-overview.html
KMS キーの無効化|KMS キーの無効化（DisableKey）|キーを一時的に使えなくする操作。元に戻せるため、削除の前に、使っているシステムがないかを確認できる
インポートした証明書|ACM にインポートした証明書|ACM の外で発行し、取り込んだ証明書。自動更新の対象外で、期限の前に自分でインポートし直す|~/acm/latest/userguide/acm-overview.html
証明書のリクエスト|ACM のパブリック証明書のリクエスト|ドメイン名と検証の方法を指定する操作。DNS 検証を選ぶと、更新も自動になる|~/acm/latest/userguide/acm-overview.html
証明書の発行|ACM のパブリック証明書の発行|ドメインの所有を検証した後に発行する。ALB や CloudFront などの AWS のサービスに関連付けて使う|~/acm/latest/userguide/acm-overview.html
マネージド更新|ACM のマネージド更新|DNS 検証の CNAME が残り、AWS のサービスで使用中の証明書を、期限の前に自動で更新する機能|~/acm/latest/userguide/acm-overview.html
ALB と CloudFront|ACM の証明書を使うサービス|ALB は同じリージョンの証明書を使う。CloudFront は米国東部（バージニア北部）の証明書を使う
セキュリティ用アカウント|セキュリティ用のアカウント|ログの保管や、セキュリティサービスの管理に使う、ワークロードと分けた AWS アカウント|~/organizations/latest/userguide/orgs_manage_ous.html
account:ログと監視|ログ用と監視用のアカウント|ログの保管とセキュリティサービスの管理を、ワークロードから分けて行う 2 つのアカウント|~/organizations/latest/userguide/orgs_manage_ous.html
account:本番と開発|本番用と開発用のアカウント|Workloads OU の下の OU（Prod、NonProd）に分け、それぞれに合う SCP を適用するアカウント|~/organizations/latest/userguide/orgs_manage_ous.html
招待の前の確認|アカウントの招待の前の確認|組織 ID を条件に使うポリシーと、契約や請求への影響を、組織に入る前に調べる作業
事前の確認|Control Tower への OU の登録の前の確認|AWSControlTowerExecution ロールと既存の AWS Config の設定を、登録の前に確認する作業|~/controltower/latest/userguide/what-is-control-tower.html
config:違反の一覧|検出コントロールの違反の一覧|AWS Config ルールが非準拠と評価したリソース。コントロールを有効にする前に作ったリソースも対象になる|~/controltower/latest/controlreference/controls.html
設定のリポジトリ|CfCT の設定のリポジトリ|SCP やテンプレートと、展開先の OU を書いたファイルの保存場所。変更すると、展開が始まる
グローバルサービス|リージョンを選ばないグローバルサービス|IAM、Route 53、CloudFront など。リージョンを制限する SCP では、NotAction で拒否の対象から除く
IAM の許可|IAM ポリシーによる許可|SCP と RCP は権限を与えない。実際の操作には、IAM ポリシーなどでの許可が別に必要になる|~/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html
プリンシパル|プリンシパル|AWS にリクエストを送る主体。IAM ユーザー、ロール、AWS アカウント、AWS のサービスなど
アカウントステータスレポート|宣言型ポリシーのアカウントステータスレポート|ポリシーを適用する前に、対象のアカウントの現在の設定を、組織や OU の単位で調べるレポート|~/organizations/latest/userguide/orgs_manage_policies_ec2.html
AWS の AI サービス|AWS の AI サービス（Amazon Transcribe など）|音声の文字起こしや感情の分析などを行う、学習済みのモデルを使ったサービス|aws.amazon.com/jp/transcribe/
新しい AI サービス|AWS の AI サービス（Amazon Transcribe など）|音声の文字起こしや感情の分析などを行う、学習済みのモデルを使ったサービス|aws.amazon.com/jp/transcribe/
サービスの改善|AWS の AI サービスの改善へのデータの利用|一部の AI サービスは、処理した内容を改善に使うことがある。オプトアウトポリシーで拒否できる|~/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html
子のポリシー|下位の OU とアカウントのポリシー|親のポリシーに @@none を指定すると、下位の OU やアカウントのポリシーでは変更できなくなる|~/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html
テスト用の OU|テスト用の OU|SCP の変更を本番の OU に適用する前に、影響を確認するための OU|~/organizations/latest/userguide/orgs_manage_ous.html
境界とセッション|アクセス許可の境界とセッションポリシー|どちらも、ロールが使える権限の上限を決めるポリシー。許可のない操作は拒否される|~/IAM/latest/UserGuide/access_policies.html
操作の結果|ポリシーの評価の結果|明示的な拒否がなく、すべての上限と IAM ポリシーで許可されたときだけ、操作が実行される|~/IAM/latest/UserGuide/troubleshoot_access-denied.html
guardduty:自動有効化|GuardDuty の自動有効化|組織に追加された新しいアカウントでも、GuardDuty を自動で有効にする設定。リージョンごとに設定する|aws.amazon.com/jp/guardduty/
アカウントの作成|Organizations でのアカウントの作成|組織にメンバーアカウントを追加する操作。入れた OU の SCP や設定ポリシーが適用される|~/organizations/latest/userguide/orgs_introduction.html
検出結果の集約|Security Hub CSPM のクロスリージョン集約|ほかのリージョンの検出結果とセキュリティスコアを、ホームリージョンにまとめて表示する機能|aws.amazon.com/jp/security-hub/
ルートの認証情報|メンバーアカウントのルートの認証情報|ルートユーザーのパスワード、アクセスキー、MFA など。一元管理を有効にすると、まとめて削除できる|~/IAM/latest/UserGuide/id_root-enable-root-access.html
sts:AssumeRoot|AWS STS の AssumeRoot|メンバーアカウントで、決めたルートの作業だけを行う STS の操作。認証情報の有効期間は最長 15 分|~/IAM/latest/UserGuide/id_root-enable-root-access.html
廃止した IAM ユーザー|IAM ユーザー|パスワードやアクセスキーを持つ IAM のアイデンティティ。人の利用には IAM Identity Center が推奨される|~/IAM/latest/UserGuide/id_users.html
緊急用のユーザー|緊急用（ブレークグラス）の IAM ユーザー|IdP や IAM Identity Center が使えないときだけ使う。MFA を必須にし、使用をすぐに通知する|~/IAM/latest/UserGuide/id_users.html
緊急用のロール|緊急用（ブレークグラス）の IAM ロール|緊急のときだけ引き受けるロール。引き受けられるユーザーを限定し、使用をすぐに通知する|~/IAM/latest/UserGuide/id_roles.html
認証情報の変更|緊急用のユーザーの認証情報の変更|使用した後にパスワードを変更し、次の緊急時まで、MFA と別の場所に保管する作業
訓練|緊急アクセスの訓練|緊急用のユーザーとロールで、実際にアクセスできることを定期的に確認する作業
失敗の許容数|StackSets の失敗の許容数（FailureToleranceCount）|リージョンごとに、展開に失敗してよいアカウントの数。超えると、残りの展開が止まる
プルリクエスト|Git のプルリクエスト|変更を取り込む前に、差分のレビューと自動の検査を行うための依頼
Guard のルール|CloudFormation Guard のルールファイル|リソースの設定の条件をコードで書いたファイル。S3 に保存し、バージョンを指定して Hook から使う|~/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html
検査の結果|CloudFormation Hooks の検査の結果|違反があると、FailureMode が FAIL なら操作を中止し、WARN なら警告を出して続ける|~/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html
CloudFormation Hooks|AWS CloudFormation Hooks|リソースの作成や更新の前に設定を検査し、違反をブロックできる機能|~/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html
Guard Hook|CloudFormation の Guard Hook|CloudFormation がリソースを作成・更新する前に、Guard のルールで設定を検証する機能|~/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html
スタックの更新|CloudFormation のスタックの更新|変更したテンプレートで、リソースの設定を変える操作。変更セットで、置換されるリソースを先に確認できる|~/AWSCloudFormation/latest/UserGuide/stacks.html
費用の集計|AWS Cost Explorer での費用の集計|有効にしたコスト配分タグごとに費用を集計する。キーや値の表記が違うと、別々に集計される|aws.amazon.com/jp/aws-cost-management/aws-cost-explorer/
resexp:違反の一覧|タグポリシーの準拠状況のレポート|タグポリシーに違反しているタグの付いたリソースを、組織全体で一覧にする機能
違反のレポート|タグポリシーの準拠状況のレポート|タグポリシーに違反しているタグの付いたリソースを、組織全体で一覧にする機能
enforced_for|タグポリシーの enforced_for|指定したリソースの種類で、決めた値と違うタグを付ける操作を拒否する設定。書かないと、違反の報告だけになる
タグの変更の制限|タグの変更と削除を拒否する SCP|アクセス許可などの条件に使うタグを、限られたロール以外が変更・削除できないようにする設定
securityhub:違反の一覧|Security Hub CSPM に集まる検出結果|Firewall Manager のポリシーに準拠していないリソースを、組織全体の検出結果として確認できる|aws.amazon.com/jp/security-hub/
共通の SG|Firewall Manager の共通セキュリティグループポリシー|基準になるセキュリティグループを、組織の EC2 インスタンスや ENI に自動で付ける設定|~/waf/latest/developerguide/security-group-policies.html
コンテンツ監査|Firewall Manager のセキュリティグループのコンテンツ監査ポリシー|許可しすぎているルールを、組織の全アカウントで見つけて直す設定|~/waf/latest/developerguide/security-group-policies.html
使用状況監査|Firewall Manager のセキュリティグループの使用状況監査ポリシー|使われていない、または重複したセキュリティグループを見つける設定|~/waf/latest/developerguide/security-group-policies.html
fwm:自動修復|Firewall Manager の自動修復|監査ポリシーに違反したルールを自動で直す設定。最初は検出だけにして、影響を確認してから有効にする|~/waf/latest/developerguide/security-group-policies.html
共有された製品|Service Catalog の共有された製品|ポートフォリオを OU やアカウントに共有すると、共有先の利用者も、制約の付いた製品を起動できる|aws.amazon.com/jp/servicecatalog/
起動ロール|Service Catalog の起動ロール（起動制約）|製品を起動するときに Service Catalog が引き受けるロール。利用者に、リソースを作成する権限は要らない|aws.amazon.com/jp/servicecatalog/
組織内での共有|AWS RAM の組織内での共有|管理アカウントで有効にすると、招待と承認なしで、組織や OU のアカウントとリソースを共有できる|~/ram/latest/userguide/what-is.html
RAM のアクセス許可|AWS RAM のアクセス許可|共有したリソースに対して、共有先のアカウントが行える操作を決める設定|~/ram/latest/userguide/what-is.html
サブネットとルートテーブル|共有サブネットとルートテーブル|変更できるのは所有者のアカウントだけ。共有先のアカウントは、サブネットに自分のリソースを作成する|~/vpc/latest/userguide/configure-subnets.html
起動許可|AMI の起動許可|AMI を使えるアカウント、組織、OU を指定する設定。暗号化した AMI では、KMS キーの使用の許可も必要|~/AWSEC2/latest/UserGuide/AMIs.html
共有先の IAM|共有先のアカウントの IAM ポリシー|別のアカウントの KMS キーを使うには、キーポリシーと、共有先の IAM ポリシーの両方で許可する|~/IAM/latest/UserGuide/access_policies.html
例外の記録|承認した例外の記録|直せない違反の理由、責任者、期限、代わりの対策（代替コントロール）を残し、期限に見直す記録
評価結果|AWS Config の評価結果|Config ルールが、リソースを「準拠」か「非準拠」などと判定した記録|~/config/latest/developerguide/evaluate-config.html
再評価|AWS Config ルールの再評価|修復した後に、リソースの設定がルールに準拠したかを、もう一度判定する操作|~/config/latest/developerguide/evaluate-config.html
自社の基準|自社のセキュリティの基準|設定の決まりを文章で定めたもの。マネージドルールで評価できない条件は、カスタムルールで評価する|~/config/latest/developerguide/evaluate-config_develop-rules.html
ルールのテスト|AWS Config カスタムルールのテスト|準拠と非準拠の設定の例で、意図したとおりに判定されるかを、組織に配布する前に確認する作業|~/config/latest/developerguide/evaluate-config_develop-rules.html
高度なクエリ|AWS Config の高度なクエリ|リソースの現在の設定を、SQL で検索する機能。アグリゲータを使うと、複数のアカウントを検索できる|~/config/latest/developerguide/aggregate-data.html
重要度の低い違反|重要度の低い違反のまとめ|すぐに通知せず、まとめて定期的に報告する違反。通知を減らし、重要な違反の見逃しを防ぐ
対応が必要な違反|Security Hub CSPM の検出結果|まだ対応していない検出結果。承認した例外を抑制（SUPPRESSED）すると、対応が必要なものだけが残る|aws.amazon.com/jp/security-hub/
スクリーンショット|手作業で集めた証拠|撮影した日や、内容が正しいことを証明しにくい。Config と CloudTrail の記録なら、自動で残せる
Config と CloudTrail|AWS Config と AWS CloudTrail|Config はリソースの設定、CloudTrail は API の操作を記録する。どちらも監査の証拠になる
手動の証拠|Audit Manager の手動の証拠|自動では集められない、教育の記録や契約書などの文書を、担当者が追加する証拠|~/audit-manager/latest/userguide/concepts.html
auditmanager:評価|Audit Manager の評価|フレームワークと対象のアカウントを指定して作成し、監査の証拠を継続して集める単位|~/audit-manager/latest/userguide/concepts.html
証拠の収集|Audit Manager の証拠の収集|コンプライアンスチェック、ユーザーの操作、設定のデータを自動で集め、手動の証拠も追加できる機能|~/audit-manager/latest/userguide/concepts.html
評価レポート|Audit Manager の評価レポート|監査のために選んだ証拠を要約した文書。S3 バケットに保存する|~/audit-manager/latest/userguide/concepts.html
AWS のデータセンター|AWS のデータセンター|建物や機器の管理は AWS の責任範囲。見学はできないため、AWS Artifact の監査のレポートで確認する|aws.amazon.com/jp/artifact/
監査の項目|監査の項目と責任共有モデル|AWS の責任範囲は Artifact のレポート、自社の責任範囲は Config などの記録で証明する
更新の通知|AWS Artifact の E メール通知|レポートと契約の更新を、AWS User Notifications を使って E メールで知らせる設定|~/artifact/latest/ug/managing-notifications.html
doc:契約|AWS Artifact の契約（Agreements）|BAA などの AWS との契約を確認し、承認する機能。組織のすべてのアカウントに適用することもできる|aws.amazon.com/jp/artifact/
日付の条件|条件キー aws:CurrentTime|現在の日時を、DateLessThan などの条件で比べるキー。決めた日時を過ぎたリクエストを許可しない|~/IAM/latest/UserGuide/reference_policies_condition-keys.html
リスクの一覧|Well-Architected Tool のリスクの一覧|質問への回答から、高リスク（HRI）と中リスク（MRI）の問題を示す。高リスクから改善する|~/wellarchitected/latest/userguide/workloads.html
改善計画|Well-Architected Tool の改善計画|見つかったリスクごとに、推奨される改善の方法を示す。担当者と期限を決めて進める|~/wellarchitected/latest/userguide/workloads.html
次のレビュー|Well-Architected の次のレビュー|前のマイルストーンと比べて、リスクが減ったかを確認する見直し|~/wellarchitected/latest/userguide/workloads.html
質問の表|チームごとに作った質問の表|チームごとに質問が違うと、結果を比べられない。カスタムレンズにすると、同じ質問で見直せる
レンズの JSON|カスタムレンズの JSON ファイル|柱、質問、選択肢、リスクの判定のルールを書いたファイル。Well-Architected Tool に取り込んで公開する
共通のリスク|複数のワークロードに共通するリスク|同じレンズの質問で見直すと、結果を比べられる。多くのチームで見つかった高リスクは、まとめて改善する
直っていない違反|修復していない違反|Config ルールを無効にすると評価されないため、違反が残っていても検出されない|~/config/latest/developerguide/evaluate-config.html
リスクの判断|リスクに基づく優先順位付け|影響の大きさと起こりやすさから、修復する順番と、例外として受け入れるかを決める作業
定期的な見直し|例外の定期的な見直し|期限の前や環境が変わったときに、例外と代わりの対策がまだ適切かを確認する作業
Amazon RDS・SG|Amazon RDS とセキュリティグループ|AWS Config が設定の変更を記録し、ルールで評価するリソースの例|~/config/latest/developerguide/evaluate-config.html
自社の HSM|自社のハードウェアセキュリティモジュール（HSM）|キーの生成と保管を行う専用のハードウェア。AWS の外で自社が運用し、AWS CloudHSM とは異なる
キーのコピー|キーマテリアルのコピー|KMS からは取り出せないため、期限切れや削除の後にもう一度インポートできるように、自社で保管する|~/kms/latest/developerguide/importing-keys.html
Amazon EC2 と EBS|Amazon EC2 と Amazon EBS|暗号化した EBS ボリュームを EC2 に接続すると、グラントで KMS キーの使用が EC2 に許可される
# ---- IoT
モノ（Thing）|AWS IoT のモノ（Thing）|AWS IoT に登録した、1 台の機器を表す設定|~/iot/latest/developerguide/iot-thing-management.html
トピック|MQTT のトピック|機器が送受信するメッセージの宛先を表す名前|~/iot/latest/developerguide/topics.html
Device Defender|AWS IoT Device Defender|機器の設定を監査し、いつもと違う通信を検出するサービス|aws.amazon.com/jp/iot-device-defender/
X-Frame-Options|X-Frame-Options ヘッダー|ページを、ほかのサイトの枠（iframe）の中に表示できるかを決めるヘッダー|~/AmazonCloudFront/latest/DeveloperGuide/understanding-response-headers-policies.html
# ---- 1.1〜4.1 の追加
判定は「正常」|Route 53 の TCP のヘルスチェックの判定|ポートに接続できれば正常とするため、エラー画面を返していても異常にならない判定|aws.amazon.com/jp/route53/
ヘルスチェックソース|Route 53 のヘルスチェックソース|Route 53 が VPC の中のエンドポイントを確認するために、VPC に作成するリソース|aws.amazon.com/jp/route53/
正常の範囲（帯）|CloudWatch 異常検出の期待値の範囲（バンド）|過去の値を学習したモデルが計算し、アラームが異常かどうかの判定に使う値の範囲|~/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html
YAML テンプレート|コンフォーマンスパックのテンプレート|まとめて配布する AWS Config ルールと修復アクションを、YAML で定義したファイル|aws.amazon.com/jp/config/
社外の製品|Security Lake のカスタムソース|AWS 以外の製品のログを、OCSF の形式に変換して Security Lake に保存する取り込み元|aws.amazon.com/jp/security-lake/
実行ロール|Lambda の実行ロール|Lambda 関数が、ログの書き込みやほかの AWS のサービスの操作のために引き受ける IAM ロール|~/IAM/latest/UserGuide/id_roles.html
インスタンスロール|EC2 のインスタンスロール|インスタンスプロファイルで EC2 インスタンスに割り当て、中のアプリやエージェントが使う IAM ロール|~/IAM/latest/UserGuide/id_roles.html
通信を待つ|VPC フローログの記録の開始|CloudWatch Logs のロググループは、通信が発生して、最初の記録が届いたときに作成される|~/vpc/latest/userguide/flow-logs.html
設定ファイル|CloudWatch エージェントの設定ファイル|収集するログとメトリクスを JSON で書き、fetch-config で読み込ませると反映されるファイル|aws.amazon.com/jp/cloudwatch/
アプリのログ|アプリケーションのログファイル|CloudWatch エージェントが送信するログで、エージェントの実行ユーザーに読み取りの権限が要る|aws.amazon.com/jp/cloudwatch/
送信先のアクセスポリシー|CloudWatch Logs の送信先のアクセスポリシー|送信先をサブスクリプションフィルターの宛先に指定できる、アカウントや組織を決めるポリシー|~/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html
期間と統計|CloudWatch アラームの期間と統計|メトリクスの値を何秒ごとに区切り、合計や平均などのどの方法で集計するかの設定|~/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html
user:緊急用のユーザー|緊急アクセス用の IAM ユーザー（ブレークグラス）|ID プロバイダーを使えないときだけ使い、ハードウェア MFA などの強い認証を設定する IAM ユーザー|~/IAM/latest/UserGuide/id_users.html
推奨の手順|Resilience Hub の運用上の推奨事項|構成の評価の結果から提案される、アラーム、復旧の標準作業手順（SOP）、FIS の実験|aws.amazon.com/jp/resilience-hub/
ソース ID|ソース ID（SourceIdentity）|ロールを引き受けるときに設定し、ロールの連鎖でも変わらずに CloudTrail に記録される、操作した人の名前|~/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html
担当者の名前|ソース ID（SourceIdentity）|ロールを引き受けるときに設定し、ロールの連鎖でも変わらずに CloudTrail に記録される、操作した人の名前|~/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html
internet:IP アドレス|Detective の IP アドレスのエンティティ|Detective が、通信した EC2 インスタンスや、API の呼び出しと関連付けて表示する IP アドレス|aws.amazon.com/jp/detective/
VPC オリジン|CloudFront の VPC オリジン|プライベートサブネットの ALB などを、公開せずに CloudFront のオリジンにする機能|aws.amazon.com/jp/cloudfront/
公開の ALB|インターネット向けの ALB（internet-facing）|パブリック IP アドレスを持ち、インターネットから直接接続できるロードバランサー|aws.amazon.com/jp/elasticloadbalancing/application-load-balancer/
内部の ALB|内部の ALB（internal）|プライベート IP アドレスだけを持ち、インターネットからは直接接続できないロードバランサー|aws.amazon.com/jp/elasticloadbalancing/application-load-balancer/
internet:リクエスト|HTTP・HTTPS のリクエスト|AWS WAF が検査し、送信元の IP、国、パス、ヘッダー、本文などをルールの条件に使える対象|~/waf/latest/developerguide/waf-rules.html
優先度 1|Amazon IP 評価リスト（AWS マネージドルール）|攻撃やボットの送信元として知られる IP アドレスを、最初にブロックするルールグループ|~/waf/latest/developerguide/aws-managed-rule-groups.html
優先度 2|レートベースルール|一定の時間のリクエストの数が、上限を超えた送信元を制限するルール|~/waf/latest/developerguide/waf-rule-statement-type-rate-based.html
優先度 3|コアルールセット（AWS マネージドルール）|XSS など、Web アプリケーションへの一般的な攻撃を防ぐルールグループ|~/waf/latest/developerguide/aws-managed-rule-groups.html
優先度 4|SQL データベースのルールグループ（AWS マネージドルール）|SQL インジェクションなど、データベースを悪用する攻撃のパターンを防ぐルールグループ|~/waf/latest/developerguide/aws-managed-rule-groups.html
優先度 5|自社で作成したルール（カスタムルール）|管理画面への接続元 IP の制限など、業務に合わせて条件と動作を決めるルール|~/waf/latest/developerguide/waf-rules.html
wafmanaged:Marketplace|AWS Marketplace の WAF マネージドルール|サードパーティーが販売と更新を行い、利用には契約と料金が必要なルールグループ|aws.amazon.com/jp/waf/
WAF のログ|AWS WAF のログ|リクエストごとに、一致したルールや送信元の IP を記録し、CloudWatch Logs や S3 に出力するログ|~/waf/latest/developerguide/logging.html
原因のルール|誤検出したルールの動作の上書き（Count）|マネージドルールグループの中の 1 つのルールだけを Count に変え、リクエストを止めないようにする設定|~/waf/latest/developerguide/aws-managed-rule-groups.html
ラベルのルール|ラベル一致ルールステートメントのルール|前のルールが付けたラベルとパスの条件を組み合わせ、例外のパス以外をブロックするルール|~/waf/latest/developerguide/waf-rules.html
残りのルール|誤検出のないマネージドルール|Count で影響がないことを確認してから、元の動作（Block など）に戻すルール|~/waf/latest/developerguide/aws-managed-rule-groups.html
wafrule:ブロック|AWS WAF の Block アクション|リクエストを止めて 403 を返し、残りのルールの評価を終える動作|~/waf/latest/developerguide/waf-rules.html
カスタム応答|AWS WAF のカスタムレスポンス（Block アクション）|ブロックしたときに返す既定の 403 の応答を、独自のステータスコード、ヘッダー、本文に置き換える設定|~/waf/latest/developerguide/waf-custom-request-response.html
地域のラベル|地理的一致ルールステートメントが付ける地域のラベル|送信元の IP から判定した国と地域（県や州）を表し、後のルールの条件に使えるラベル|~/waf/latest/developerguide/waf-rule-statement-type-geo-match.html
wafrule:動作|レートベースルールの動作（ルールアクション）|上限を超えたリクエストを、ブロック、カウント、CAPTCHA、チャレンジのどれで処理するかの設定|~/waf/latest/developerguide/waf-rule-statement-type-rate-based.html
wafrule:解除|レートベースルールの制限の解除|リクエストの数が上限を下回ると、WAF が自動で制限を終える動作|~/waf/latest/developerguide/waf-rule-statement-type-rate-based.html
先頭のルール|Firewall Manager の先頭のルールグループ|各アカウントのルールより先に評価され、各アカウントでは変更できない、組織で共通のルール|~/waf/latest/developerguide/waf-policies.html
間のルール|各アカウントが追加するルール|先頭と末尾のルールグループの間で評価され、各アカウントの担当者が追加と変更を行うルール|~/waf/latest/developerguide/waf-policies.html
末尾のルール|Firewall Manager の末尾のルールグループ|各アカウントのルールの後に評価され、各アカウントでは変更できない、組織で共通のルール|~/waf/latest/developerguide/waf-policies.html
Shield Standard|AWS Shield Standard|すべての利用者に追加料金なしで適用され、L3・L4 の一般的な DDoS 攻撃を緩和する保護|aws.amazon.com/jp/shield/
強化した AMI|強化した AMI（ゴールデン AMI）|必要な設定、パッチ、検査を済ませ、EC2 インスタンスを起動するときの基準にする AMI|~/AWSEC2/latest/UserGuide/AMIs.html
ベースイメージ|Image Builder のベースイメージ|レシピで指定し、設定とパッチを加えて新しい AMI を作成するときの、元になる AMI|aws.amazon.com/jp/image-builder/
パブリック AMI|パブリック AMI|すべての AWS アカウントに公開され、提供元を確認しないと、不正なプログラムが含まれることがある AMI|~/AWSEC2/latest/UserGuide/AMIs.html
Dockerfile|Dockerfile|コンテナイメージを作成する手順を書いたファイルで、マルチステージビルドの設定もここに書く
IMDSv2|インスタンスメタデータサービス バージョン 2（IMDSv2）|トークンのあるリクエストだけに、メタデータと IAM ロールの認証情報を返す、EC2 の方式|~/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html
tag:トークン|IMDSv2 のセッショントークン|PUT リクエストで取得し、メタデータを読むリクエストのヘッダーに付ける、有効期限のある値|~/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html
新しい脆弱性|新しく公表された脆弱性（CVE）|公表されると、Inspector が影響を受けるリソースを自動で再スキャンする、ソフトウェアの弱点|aws.amazon.com/jp/inspector/
EC2・Lambda|Amazon EC2 と AWS Lambda|Inspector が、OS のパッケージやライブラリの一覧を集めて、脆弱性を調べる対象|aws.amazon.com/jp/inspector/
ECS・EKS|Amazon ECS と Amazon EKS|コンテナを実行するサービスで、実行中のコンテナが使うイメージを、Inspector が対応付けて示す|aws.amazon.com/jp/inspector/
踏み台サーバー|踏み台サーバー|内部のサーバーに接続するために途中で経由し、SSH のポートの公開とキーの管理が要るサーバー|aws.amazon.com/jp/ec2/
internet:口コミ|AI が読み取る外部のデータ|攻撃者が指示を埋め込み、間接的なプロンプトインジェクションに使うことがある、投稿や Web ページの文章
internet:外部のデータ|AI が読み取る外部のデータ|攻撃者が指示を埋め込み、間接的なプロンプトインジェクションに使うことがある、投稿や Web ページの文章
NACL のインバウンドルール|ネットワーク ACL のインバウンドルール|サブネットに入る通信を、番号の小さい順に評価して、許可か拒否かを決めるルール|~/vpc/latest/userguide/vpc-network-acls.html
NACL のアウトバウンドルール|ネットワーク ACL のアウトバウンドルール|サブネットから出る通信を評価し、応答に使う一時ポート（1024〜65535）の許可も必要なルール|~/vpc/latest/userguide/vpc-network-acls.html
トンネル 1|Site-to-Site VPN のトンネル（1 本目）|1 つの VPN 接続に 2 本ある暗号化した経路の 1 本で、AWS の保守のときに停止することがある|aws.amazon.com/jp/vpn/site-to-site-vpn/
トンネル 2|Site-to-Site VPN のトンネル（2 本目）|1 本目とは別の AZ につながり、1 本目が停止したときに通信を引き継ぐ、暗号化した経路|aws.amazon.com/jp/vpn/site-to-site-vpn/
TLS|TLS（Transport Layer Security）|途中の回線や機器に関係なく、アプリケーションの間の通信を端から端まで暗号化するプロトコル|~/acm/latest/userguide/acm-overview.html
端末管理サービス|端末管理（MDM）などの外部のサービス|CrowdStrike や Jamf など、AWS の外で、端末のセキュリティの状態を管理するサービス|~/verified-access/latest/ug/trust-providers.html
端末の信頼プロバイダー|Verified Access のデバイスベースの信頼プロバイダー|端末管理サービスが持つ端末のセキュリティの情報を、Verified Access のポリシーの判定に使う設定|~/verified-access/latest/ug/trust-providers.html
Cedar ポリシー|Verified Access のアクセスポリシー|利用者の ID と端末の情報の条件を Cedar で書き、リクエストごとに許可か拒否かを決めるポリシー|aws.amazon.com/jp/verified-access/
本店の DNS|社内の DNS サーバー|AWS の名前の問い合わせを、Route 53 VPC Resolver のインバウンドエンドポイントに転送するサーバー|~/Route53/latest/DeveloperGuide/resolver.html
ルートテーブルと SG|ルートテーブルとセキュリティグループ|通信の送り先と、許可する通信を決め、組み合わせによって届く経路が決まる VPC の設定|~/vpc/latest/userguide/VPC_Route_Tables.html
ルートと SG|ルートテーブルとセキュリティグループ|通信の送り先と、許可する通信を決め、組み合わせによって届く経路が決まる VPC の設定|~/vpc/latest/userguide/VPC_Route_Tables.html
アクセス許可セット|アクセス許可セット|IAM Identity Center で、アカウントに割り当てる権限を定義した設定|~/singlesignon/latest/userguide/permissionsetsconcept.html
SCIM|SCIM（System for Cross-domain Identity Management）|利用者とグループの登録を、サービスの間で自動で同期するための標準|~/singlesignon/latest/userguide/manage-your-identity-source-idp.html
端末のパスキー|パスキー（FIDO2）|端末のプライベートキーで署名し、登録したドメイン名だけに応答するため、フィッシングに強い認証の方式|~/IAM/latest/UserGuide/id_credentials_mfa.html
saml:JWT|JSON Web Token（JWT）|ユーザープールが署名して発行し、受け取った API が署名と期限を検証する、利用者の情報を入れたトークン|aws.amazon.com/jp/cognito/
Google など|外部の ID プロバイダー（ソーシャルサインイン）|Google や Apple などのアカウントで認証し、その結果をユーザープールに渡すサービス|aws.amazon.com/jp/cognito/
users:サインイン|ユーザープールへのサインイン|Cognito の脅威保護が、IP アドレス、場所、端末の情報から、リスクのレベルを判定する操作|aws.amazon.com/jp/cognito/
cognito:ブロック|漏えいした認証情報でのサインインのブロック|漏えいしたパスワードと一致したときにサインインを止め、パスワードの変更を求める動作|~/cognito/latest/developerguide/cognito-user-pool-settings-compromised-credentials.html
OIDC トークン|GitHub の OIDC トークン|GitHub がジョブごとに署名して発行し、リポジトリとブランチの名前を sub に入れる、短い期限のトークン|~/IAM/latest/UserGuide/id_roles_providers_create_oidc.html
AWS のリソース|AWS のリソース|S3 バケットや EC2 インスタンスなど、アカウントの中に作成し、IAM でアクセスを制御する対象|~/IAM/latest/UserGuide/access_policies.html
次のロール|ロールの連鎖で引き受けるロール|引き受けたロールの認証情報を使って引き受け、セッションの時間が最大 1 時間に限られるロール|~/IAM/latest/UserGuide/id_roles.html
ID トークン|ユーザープールの ID トークン|サインインした利用者の情報を入れた署名付きの JWT で、ID プールで AWS の認証情報に交換できる|aws.amazon.com/jp/cognito/
Federate|IAM Identity Center のイベント Federate|アクセスポータルから、割り当てられたアカウントやアプリケーションに入ったことを示すイベント|~/singlesignon/latest/userguide/sso-info-in-cloudtrail.html
AuthWorkflowID|サインインイベントの AuthWorkflowID|1 回のサインインで記録される複数のイベントに共通の ID で、検索すると認証の流れを追える|~/singlesignon/latest/userguide/understanding-sign-in-events.html
サインインの確認|SAML の応答の検証|IdP が発行した応答の署名、NameID、宛先を、AWS に登録した設定と照合する処理|~/singlesignon/latest/userguide/manage-your-identity-source-idp.html
tls:署名|SAML の応答の署名|IdP のキーで付けられ、AWS に登録した IdP の証明書で検証する、改ざんの有無を確認するための値|~/IAM/latest/UserGuide/id_roles_providers_saml.html
saml:宛先|SAML の応答の宛先（ACS URL と Audience）|応答を受け取る URL と、対象のサービスを表し、AWS の設定と一致しないと拒否される値|~/IAM/latest/UserGuide/id_roles_providers_saml.html
ロールの属性|SAML の応答の Role 属性|引き受ける IAM ロールの ARN と、IAM に登録した IdP の ARN を、組で指定する項目|~/IAM/latest/UserGuide/id_roles_providers_saml.html
idc:グループ|IAM Identity Center のグループ|権限を割り当てる利用者のまとまりで、同じ名前で作り直すと ID が変わり、割り当てを引き継がない|aws.amazon.com/jp/iam/identity-center/
新しいグループ|IAM Identity Center のグループ|権限を割り当てる利用者のまとまりで、同じ名前で作り直すと ID が変わり、割り当てを引き継がない|aws.amazon.com/jp/iam/identity-center/
idc:割り当て|IAM Identity Center の割り当て|グループか利用者に、アカウントとアクセス許可セットの組を与える設定|~/singlesignon/latest/userguide/permissionsetsconcept.html
user:サービスアカウント|Active Directory のサービスアカウント|AD Connector などが、Active Directory の利用者とグループを読み取るために使うアカウント|~/directoryservice/latest/admin-guide/directory_microsoft_ad.html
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
    lk = next((k for k in (f'{ic}:{label}', label) if k in LABEL), None)      # 「アイコン:札の名前」で書いた説明を先に引く（同じ名前の札が、別の意味で使われるとき）
    if lk: hit = ('l:' + lk, *LABEL[lk])
    elif label and base[0] and (norm(label) in norm(base[0]) or norm(base[0]) in norm(label)): hit = (ic, *base)
    elif label in terms: hit = ('t:' + label, label, terms[label], base[2] if ic not in ('permissions', 'tag', 'doc') else '')
    else:
        for rx, k in SUB:
            if rx.search(label) and k in terms and ic in ('permissions', 'orgs', 'sg', 's3'): hit = ('t:' + k, k, terms[k], ''); break
    hit = hit or ((ic, *base) if base[0] else None)
    if not hit: return None
    return (*hit, '' if not label or norm(label) in norm(hit[1]) or norm(hit[1]) in norm(label) and len(norm(label)) - len(norm(hit[1])) < 2 else label)
