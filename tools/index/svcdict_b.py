# -*- coding: utf-8 -*-
"""サービス辞書（その2：セキュリティ〜アプリケーション統合）。書き方は svcdict_a.py と同じ。"""
from svcdict_a import add, G

add('iam', '誰が、どのリソースに、何をできるかを決める', 'ユーザー・グループ・ロールに、JSON のポリシーを付けます。既定はすべて拒否で、明示的な拒否は、どの許可よりも優先されます。',
 ['EC2 や Lambda に、必要な権限だけを渡す', '別のアカウントにアクセスを許可する'], ['最小権限', 'ロール', '一時的な認証情報'], [('idc', '社員が複数のアカウントにサインインするなら Identity Center'), ('cognito', 'アプリの利用者（顧客）の認証は Cognito'), ('orgs', 'アカウント全体の上限は、Organizations の SCP')],
 'ec2:Amazon EC2|アプリ > *iam:IAM ロール|S3 の読み取りを許可 > s3:Amazon S3|売上データ', ['評価の順：明示的な拒否 → 明示的な許可 → 既定の拒否', 'アクセスキーより、ロールの一時的な認証情報を使う', 'アクセス許可の境界は、上限を決めるだけで、許可は与えない'], G + 'IAM/latest/UserGuide/introduction.html')
add('accessanalyzer', '外部に公開された権限と、使っていない権限を見つける', 'リソースのポリシーを分析し、アカウントや組織の外からアクセスできる物を報告します。CloudTrail の記録から、最小権限のポリシーも作れます。',
 ['意図せず公開した S3 バケットを見つける', '使っていないロールや権限を減らす'], ['外部アクセス', '未使用のアクセス', 'ポリシーの検証'], [('trustedadvisor', 'Trusted Advisor は、費用や上限も含む広いチェック'), ('config', 'Config は、設定の変更の記録とルールの評価')],
 's3:S3・KMS・IAM ロール|ポリシー > *accessanalyzer:IAM Access Analyzer|分析 > eventbridge:EventBridge|通知', ['信頼ゾーン（アカウントか組織）の外からのアクセスを検出する'], G + 'IAM/latest/UserGuide/what-is-access-analyzer.html')
add('idc', '社員が 1 回のサインインで、複数の AWS アカウントとアプリを使う', '社内の ID プロバイダー（Entra ID、Okta など）と連携し、許可セットでアカウントごとの権限を決めます。旧称は AWS SSO です。',
 ['アカウントごとの IAM ユーザーをやめたい'], ['シングルサインオン', '複数のアカウント', '従業員'], [('cognito', '顧客向けのアプリのサインインは Cognito'), ('iam', 'IAM ユーザーは、長期の認証情報が残る')],
 'users:社員|サインイン > *idc:IAM Identity Center|許可セット > orgs:複数の AWS アカウント|一時的な権限', ['許可セットは、各アカウントに IAM ロールとして作られる'], G + 'singlesignon/latest/userguide/what-is.html')
add('sts', '期限つきの、一時的な認証情報を発行する', 'AssumeRole でロールを引き受けると、アクセスキー・シークレット・セッショントークンの 3 つが返ります。',
 ['別のアカウントのロールを使う', '外部の ID で AWS にアクセスする'], ['AssumeRole', '一時的な認証情報', 'クロスアカウント'], [('iam', 'IAM ロールは権限の定義。STS は認証情報を発行する')],
 'ec2:アカウント A|アプリ > *sts:AWS STS|AssumeRole > iam:アカウント B のロール|信頼ポリシー > s3:Amazon S3|データ', ['引き受けるには、ロールの信頼ポリシーと、呼ぶ側の権限の両方が必要', '第三者に渡すロールは、外部 ID で「混乱した代理」を防ぐ'], G + 'STS/latest/APIReference/welcome.html')
add('cognito', 'アプリの利用者のサインアップとサインインを受け持つ', 'ユーザープールは認証をしてトークン（JWT）を返し、ID プールは AWS のリソースを使う一時的な認証情報を渡します。',
 ['Web・モバイルアプリに会員のログインを付ける', 'Google などのアカウントでログインする'], ['ユーザープール', 'ソーシャルログイン', 'JWT'], [('idc', '社員が AWS アカウントに入るのは Identity Center'), ('sagv', 'ログイン後に「何をできるか」を細かく決めるのは Verified Permissions')],
 'users:会員|ログイン > *cognito:Cognito ユーザープール|トークンを発行 > apigw:API Gateway|トークンを検証 > lambda:AWS Lambda|処理', ['ユーザープール＝認証。ID プール＝AWS の一時的な認証情報', 'API Gateway のオーソライザーと、ALB の認証に使える'], G + 'cognito/latest/developerguide/what-is-amazon-cognito.html')
add('kms', '暗号化のキーを作り、使える人を決め、使った記録を残す', 'データはデータキーで暗号化し、そのデータキーを KMS キーで暗号化します（エンベロープ暗号化）。キーの本体は、KMS の外に出ません。',
 ['S3・EBS・RDS を、自分で管理するキーで暗号化する', 'キーを使った記録を監査する'], ['カスタマーマネージドキー', 'キーのローテーション', 'エンベロープ暗号化'], [('cloudhsm', '専有の HSM を自分だけで管理するなら CloudHSM'), ('secrets', 'パスワードそのものの保存は Secrets Manager'), ('acm', '通信の暗号化（TLS）の証明書は ACM')],
 's3:Amazon S3|オブジェクト > *kms:AWS KMS|データキーを発行 > cloudtrail:CloudTrail|使用の記録', ['削除には 7〜30 日の待機期間がある', '別アカウントに使わせるには、キーポリシーと相手の IAM ポリシーの両方が必要', 'Encrypt で直接暗号化できるのは 4 KB まで'], G + 'kms/latest/developerguide/overview.html')
add('cloudhsm', '自分専用のハードウェア（HSM）で、キーを管理する', '専有の HSM を VPC の中に置きます。キーを使えるのは自分だけで、AWS も見られません。',
 ['規制で、専有の HSM が必要', 'PKCS#11 などの標準の API を使う'], ['FIPS 140 レベル 3', '専有のハードウェア', 'キーを完全に自分で管理'], [('kms', 'ほとんどの用途は KMS で足りる。運用の手間も少ない')],
 'ec2:Amazon EC2|アプリ > *cloudhsm:AWS CloudHSM|専有の HSM', ['可用性のために、2 つ以上の AZ に HSM を置く', 'KMS のカスタムキーストアとしても使える'], G + 'cloudhsm/latest/userguide/introduction.html')
add('secrets', 'パスワードや API キーを保存し、自動で入れ替える', 'アプリは実行時に API で値を取り出します。RDS などのパスワードは、自動でローテーションできます。',
 ['コードや環境変数から、DB のパスワードをなくす'], ['自動ローテーション', '認証情報のハードコード'], [('ssm', 'Parameter Store は安い（標準は無料）が、自動ローテーションの機能はない'), ('kms', 'KMS は暗号化のキーを管理する')],
 'lambda:AWS Lambda|起動時に取得 > *secrets:Secrets Manager|パスワード > rds:Amazon RDS|30 日ごとに変更', ['シークレットは、KMS キーで暗号化される', '別のリージョンに複製できる'], G + 'secretsmanager/latest/userguide/intro.html')
add('acm', 'TLS の証明書を発行し、自動で更新する', 'ALB・CloudFront・API Gateway などに付ける公開の証明書を、無料で使えます。', ['サイトを HTTPS にする'], ['HTTPS', '証明書の自動更新'], [('privateca', '社内だけで使う証明書は AWS Private CA'), ('kms', '保存データの暗号化は KMS')],
 '*acm:AWS Certificate Manager|発行と自動更新 > elb:ALB|証明書を付ける + cloudfront:CloudFront|証明書を付ける', ['CloudFront に使う証明書は、us-east-1 で作る', 'DNS 検証にすると、更新が自動になる'], G + 'acm/latest/userguide/acm-overview.html')
add('privateca', '社内用の証明書を発行する、自分の認証局を作る', 'サーバーや IoT 機器に、社内だけで信頼される証明書を発行します。', ['社内のサービスどうしの相互 TLS', '機器の証明書'], ['プライベート証明書', 'mTLS'], [('acm', '公開のサイトの証明書は、ACM の公開証明書')],
 '*privateca:AWS Private CA|発行 > acm:ACM|配布と更新 > elb:社内用の ALB|HTTPS', ['ルートと下位の CA を分けて作れる'], G + 'privateca/latest/userguide/PcaWelcome.html')
add('sg', 'リソースごとに、許可する通信を決めるファイアウォール', 'ENI に付きます。許可のルールだけを書き、ステートフルなので、戻りの通信は自動で許可されます。',
 ['ALB からの通信だけを EC2 に許可する'], ['ステートフル', 'インスタンス単位'], [('nacl', 'ネットワーク ACL は、サブネット単位・拒否も書ける・ステートレス'), ('waf', 'HTTP の中身（SQL インジェクションなど）を見るのは WAF')],
 'elb:ALB|sg-alb > *sg:sg-app|送信元に sg-alb を指定 > ec2:Amazon EC2|アプリ', ['送信元に、IP アドレスの代わりに別のセキュリティグループを指定できる', '新しく作ると、受信はすべて拒否、送信はすべて許可'], G + 'vpc/latest/userguide/vpc-security-groups.html')
add('waf', 'HTTP のリクエストの中身を見て、攻撃を止める', 'CloudFront・ALB・API Gateway などに付け、SQL インジェクション、クロスサイトスクリプティング、大量のリクエストを、ルールでブロックします。',
 ['Web アプリの攻撃を防ぐ', '特定の国からのアクセスを止める'], ['SQL インジェクション', 'XSS', 'レートベースのルール'], [('shield', '大量の通信で止める DDoS 攻撃は Shield'), ('nfw', 'VPC 全体の通信の検査は Network Firewall')],
 'users:利用者|HTTPS > cloudfront:CloudFront|配信 > *waf:AWS WAF|ルールで検査 > elb:ALB|アプリ', ['まず「カウント」で影響を見てから「ブロック」にする', 'マネージドルールを使うと、自分で書く量が減る'], G + 'waf/latest/developerguide/what-is-aws-waf.html')
add('shield', 'DDoS 攻撃から守る', 'Standard は無料で、すべての利用者に自動で付きます。Advanced は、専門チームの支援と、攻撃で増えた料金の保護が付きます。',
 ['大規模な DDoS 攻撃への備え'], ['DDoS', '24 時間の専門チームの支援'], [('waf', 'WAF は、リクエストの中身で判断する')],
 'internet:攻撃|大量の通信 > *shield:AWS Shield|緩和 > cloudfront:CloudFront・ELB|サービスを継続', ['Standard：レイヤー 3・4 が対象、無料', 'Advanced：月額 3,000 ドル、1 年の契約'], G + 'waf/latest/developerguide/shield-chapter.html')
add('fwm', '組織の全アカウントに、ファイアウォールのルールをまとめて適用する', 'WAF・Shield Advanced・セキュリティグループ・Network Firewall などのポリシーを、新しいアカウントにも自動で適用します。',
 ['すべての ALB に、同じ WAF のルールを付ける'], ['複数のアカウント', '一元管理', '新しいリソースにも自動で適用'], [('waf', '1 つのアカウントだけなら、WAF を直接使う')],
 'orgs:Organizations|全アカウント > *fwm:Firewall Manager|ポリシー > waf:AWS WAF|各アカウントに適用', ['Organizations と AWS Config の有効化が前提'], G + 'waf/latest/developerguide/fms-chapter.html')
add('nfw', 'VPC に出入りする通信を検査する、マネージドのファイアウォール', 'ドメイン名での許可、侵入防止（IPS）、ステートフルな検査を、VPC の境界で行います。',
 ['許可したドメインへの通信だけを通す'], ['ドメインのフィルタリング', 'IPS', 'VPC 全体'], [('waf', 'WAF は HTTP のリクエストだけ'), ('sg', 'セキュリティグループは、IP アドレスとポートだけ')],
 'ec2:Amazon EC2|外への通信 > *nfw:Network Firewall|ドメインを検査 > nat:NAT ゲートウェイ|外へ', ['ファイアウォール用のサブネットを作り、ルートテーブルで通信を通す', 'Suricata 互換のルールを使える'], G + 'network-firewall/latest/developerguide/what-is-aws-network-firewall.html')
add('guardduty', 'ログを分析して、脅威を見つけ続ける', 'CloudTrail・VPC フローログ・DNS のログを、機械学習と脅威の情報で分析します。エージェントを入れずに、有効にするだけで始まります。',
 ['不正な API の呼び出しや、暗号通貨の採掘に気づきたい'], ['脅威の検出', '悪意のある IP アドレス', '有効にするだけ'], [('inspector', 'Inspector は、攻撃される前の「弱点」を探す'), ('macie', 'Macie は、S3 の個人情報を探す'), ('detective', 'Detective は、検出の後に原因を調べる')],
 'cloudtrail:CloudTrail・フローログ・DNS|ログ > *guardduty:Amazon GuardDuty|検出 > eventbridge:EventBridge|自動で対応', ['検出するだけで、止めない。対応は EventBridge → Lambda などで作る', 'S3・EKS・RDS・Lambda・マルウェアの保護を追加できる'], G + 'guardduty/latest/ug/what-is-guardduty.html')
add('inspector', 'EC2・ECR・Lambda の脆弱性を、自動でスキャンし続ける', 'パッケージの既知の脆弱性（CVE）と、ネットワークの到達性を調べ、リスクのスコアで並べます。',
 ['コンテナイメージの脆弱性を見つける'], ['CVE', '脆弱性の評価'], [('guardduty', 'GuardDuty は、起きている攻撃を見つける'), ('ssm', '見つけた後のパッチの適用は、Systems Manager の Patch Manager')],
 'ecr:ECR・EC2・Lambda|対象 > *inspector:Amazon Inspector|スキャン > securityhub:Security Hub|集約', ['新しい CVE が出ると、自動で再スキャンする'], G + 'inspector/latest/user/what-is-inspector.html')
add('macie', 'S3 の中の、個人情報や機密データを見つける', '機械学習とパターンの一致で、氏名・カード番号・認証情報などを見つけて報告します。', ['S3 に個人情報が混ざっていないかを調べる'], ['PII', 'S3 の機密データ'], [('comprehend', 'Comprehend は、渡した文章の中の PII を見つけて隠す'), ('guardduty', 'GuardDuty は、不審な動きの検出')],
 's3:Amazon S3|顧客のファイル > *macie:Amazon Macie|機密データを検出 > eventbridge:EventBridge|通知', ['対象は S3 だけ。暗号化されていない、公開されているバケットも報告する'], G + 'macie/latest/user/what-is-macie.html')
add('detective', '検出された脅威の原因と範囲を、つながりの図で調べる', 'CloudTrail・フローログ・GuardDuty の結果を集め、時間と関係で表示します。', ['GuardDuty の検出の後に、影響の範囲を調べる'], ['根本原因の調査', '可視化'], [('guardduty', 'GuardDuty は見つける、Detective は調べる')],
 'guardduty:GuardDuty|検出 > *detective:Amazon Detective|関係を分析 > users:セキュリティ担当|調査', ['最長 1 年分のデータで、過去の動きを見られる'], G + 'detective/latest/userguide/what-is-detective.html')
add('securityhub', 'セキュリティの検出結果を 1 か所に集め、基準と比べる', 'GuardDuty・Inspector・Macie などの結果を、共通の形にまとめます。CIS などの基準に沿ったチェックもします。',
 ['複数のアカウントの状態を 1 画面で見る'], ['検出結果の集約', 'セキュリティ基準への準拠', 'CIS'], [('guardduty', '検出そのものは、GuardDuty や Inspector が行う'), ('config', 'Config のルールを使って、設定をチェックしている')],
 'guardduty:GuardDuty・Inspector・Macie|検出結果 > *securityhub:Security Hub|集約と優先順位 > eventbridge:EventBridge|自動で修復', ['基準のチェックは Security Hub CSPM（旧 Security Hub）、検出結果の関連付けと優先順位付けは Security Hub と、名前が分かれた', '基準のチェックには、AWS Config の有効化が必要', '管理者アカウントに、組織全体の結果を集められる'], G + 'securityhub/latest/userguide/what-is-securityhub.html')
add('securitylake', 'セキュリティのログを、共通の形（OCSF）でデータレイクに集める', 'AWS・ほかの会社の製品・オンプレミスのログを、自分のアカウントの S3 にまとめます。', ['組織全体のログを、長く残して分析する'], ['OCSF', 'セキュリティのデータレイク'], [('securityhub', 'Security Hub は検出結果、Security Lake は元のログ')],
 'cloudtrail:CloudTrail・フローログ|各アカウント > *securitylake:Amazon Security Lake|OCSF で保存 > athena:Athena・OpenSearch|分析', ['データは自分の S3 に、Parquet 形式で保存される'], G + 'security-lake/latest/userguide/what-is-security-lake.html')
add('artifact', 'AWS の監査レポートと契約を、ダウンロードする', 'SOC・ISO・PCI などの報告書を、コンソールからすぐに取れます。', ['監査人に、AWS の準拠の証明を渡す'], ['SOC レポート', 'コンプライアンスの文書'], [('auditmanager', 'Audit Manager は、自分の使い方の証拠を集める')],
 'users:監査の担当|ダウンロード > *artifact:AWS Artifact|SOC・ISO の報告書', ['無料。BAA などの契約もここで結ぶ'], G + 'artifact/latest/ug/what-is-aws-artifact.html')
add('auditmanager', '監査に使う証拠を、自動で集める', 'フレームワーク（PCI DSS、GDPR など）に沿って、Config や CloudTrail から証拠を集めます。', ['監査の準備の手作業を減らす'], ['証拠の収集', '監査の準備'], [('artifact', 'Artifact は、AWS 側の報告書'), ('config', '設定のルールの評価は Config')],
 'config:Config・CloudTrail|記録 > *auditmanager:AWS Audit Manager|証拠を整理 > s3:Amazon S3|評価レポート', ['新規の受付は終了。既に使っているアカウントは続けて使える'], G + 'audit-manager/latest/userguide/what-is.html')
add('ds', 'Microsoft Active Directory を、AWS で使う', 'AWS Managed Microsoft AD は、本物の AD を AWS が運用します。AD Connector は、社内の AD への認証を中継します。',
 ['Windows の EC2 や FSx を、ドメインに参加させる'], ['Active Directory', 'ドメイン参加', '信頼関係'], [('idc', 'AWS アカウントへのサインインは Identity Center（AD とも連携する）')],
 'users:社員|サインイン > *ds:AWS Managed Microsoft AD|認証 > ec2:EC2・FSx|ドメインに参加', ['AD を AWS に置く → Managed Microsoft AD。社内の AD をそのまま使う → AD Connector', 'Simple AD は、新規の受付が終了'], G + 'directoryservice/latest/admin-guide/what_is.html')
add('ram', 'リソースを、ほかのアカウントと共有する', 'サブネット・Transit Gateway・Route 53 Resolver のルールなどを、コピーを作らずに共有します。', ['ネットワーク担当のアカウントのサブネットを、各チームに使わせる'], ['アカウント間で共有', '重複して作らない'], [('iam', 'IAM のクロスアカウントのロールは、操作の権限を渡す')],
 'vpc:ネットワークのアカウント|サブネット > *ram:AWS RAM|共有 > ec2:開発のアカウント|EC2 を起動', ['Organizations の中なら、招待の承認なしで共有できる'], G + 'ram/latest/userguide/what-is.html')
add('sagv', 'アプリの中の「誰が何をできるか」を、ポリシーで判定する', 'Cedar という言語で書いたポリシーを 1 か所に置き、アプリは許可か拒否かを問い合わせます。', ['注文の閲覧は本人だけ、のような細かい認可'], ['きめ細かな認可', 'Cedar'], [('cognito', 'Cognito は「誰か」を確かめる認証'), ('iam', 'IAM は、AWS のリソースへの権限')],
 'cognito:Cognito|本人を確認 > apigw:アプリの API|問い合わせ > *sagv:Verified Permissions|許可・拒否', ['認可のロジックを、アプリのコードから分けられる'], G + 'verifiedpermissions/latest/userguide/what-is-avp.html')
add('verifiedaccess', 'VPN なしで、社内のアプリに安全に接続する', 'リクエストのたびに、利用者の ID と端末の状態を確かめて、アプリごとに許可します。', ['在宅の社員に、社内の Web アプリだけを使わせる'], ['ゼロトラスト', 'VPN なし'], [('cvpn', 'Client VPN は、ネットワークに接続させる')],
 'users:社員|ブラウザ > *verifiedaccess:Verified Access|ID と端末を確認 > elb:社内のアプリ|内部の ALB', ['ポリシーは Cedar で書く'], G + 'verified-access/latest/ug/what-is-verified-access.html')
add('sharedresp', 'セキュリティの責任を、AWS と利用者で分ける考え方', 'AWS は「クラウドのセキュリティ」（建物・ハードウェア・基盤のソフト）、利用者は「クラウド内のセキュリティ」（データ・権限・設定）を受け持ちます。',
 ['パッチや暗号化を、どちらが行うかを決める'], ['誰の責任か', 'クラウド「の」とクラウド「内の」'], [('artifact', 'AWS 側の責任が果たされている証明は、Artifact で取る')],
 '', ['EC2：ゲスト OS のパッチは利用者。RDS：OS と DB のパッチは AWS', 'データの分類、IAM、暗号化の設定は、常に利用者', '教育と設定管理は、両方がそれぞれ行う'], 'https://aws.amazon.com/jp/compliance/shared-responsibility-model/')

add('cloudwatch', 'メトリクス・ログ・アラームで、状態を監視する', 'AWS のサービスが送る数値（メトリクス）を集め、しきい値を超えると、通知や Auto Scaling などのアクションを起こします。',
 ['CPU 使用率が高いときに通知する', 'ダッシュボードで全体を見る'], ['メトリクス', 'アラーム', 'ダッシュボード'], [('cloudtrail', '「誰が API を呼んだか」は CloudTrail'), ('config', '「設定がどう変わったか」は Config'), ('xray', '「どの処理が遅いか」は X-Ray')],
 'ec2:Amazon EC2|CPU 使用率 > *cloudwatch:CloudWatch アラーム|80% を超えた > sns:Amazon SNS|担当者に通知', ['EC2 は、基本 5 分・詳細 1 分の間隔', 'メモリとディスクの使用率は、CloudWatch エージェントが必要', '複合アラームで、複数の条件をまとめて通知を減らす'], G + 'AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html')
add('cwlogs', 'アプリとサービスのログを集めて、検索する', 'ロググループに保存し、Logs Insights で検索します。メトリクスフィルターで、ログの中の言葉を数えてアラームにできます。',
 ['Lambda のエラーを調べる', 'ERROR の数で通知する'], ['ログの検索', 'メトリクスフィルター', '保持期間'], [('opensearch', '大量のログの全文検索と可視化は OpenSearch'), ('athena', 'S3 に置いたログの SQL は Athena')],
 'lambda:AWS Lambda|ログを出力 > *cwlogs:CloudWatch Logs|ERROR を数える > cloudwatch:CloudWatch アラーム|通知', ['既定では無期限に残る。保持期間を設定して費用を抑える', 'サブスクリプションフィルターで、Firehose や Lambda にすぐに送れる'], G + 'AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html')
add('cloudtrail', '誰が、いつ、どの API を呼んだかを記録する', 'コンソール・CLI・SDK のすべての操作が残ります。証跡を作ると、S3 に長期間保存できます。', ['バケットを消した人を調べる', '監査の記録を残す'], ['API の呼び出し', '誰が削除したか', '監査'], [('cloudwatch', 'CloudWatch は、性能と動作の監視'), ('config', 'Config は、設定の履歴と、ルールに合うかの評価')],
 'users:利用者・サービス|API を呼ぶ > *cloudtrail:AWS CloudTrail|記録 > s3:Amazon S3|長期の保存', ['イベント履歴は、管理イベントを 90 日間、無料で見られる', 'S3 のオブジェクトの読み書き（データイベント）は、既定では記録しない', 'ログファイルの整合性の検証で、改ざんを見つけられる', 'CloudTrail Lake は、新規の受付が終了'], G + 'awscloudtrail/latest/userguide/cloudtrail-user-guide.html')
add('config', 'リソースの設定の履歴を残し、ルールに合うかを評価する', '「いつ、どう変わったか」を記録し、違反を見つけると、Systems Manager のオートメーションで直すこともできます。',
 ['暗号化していない EBS を見つけて直す', '先月のセキュリティグループの設定を調べる'], ['設定の変更履歴', 'コンプライアンス', '自動修復'], [('cloudtrail', 'CloudTrail は「誰が変えたか」'), ('securityhub', 'Security Hub は、結果をまとめて採点する')],
 'ec2:リソース|設定の変更 > *config:AWS Config|ルールで評価 > ssm:SSM オートメーション|自動で修復', ['違反を見つけるが、作成を止めることはできない（止めるのは SCP）', '適合パックで、複数のルールをまとめて配れる'], G + 'config/latest/developerguide/WhatIsConfig.html')
add('ssm', 'EC2 とオンプレミスのサーバーを、まとめて運用する', '1 つの名前の下に多くの機能があります。Session Manager（接続）、Patch Manager（パッチ）、Run Command（一斉実行）、Parameter Store（設定値）などです。',
 ['SSH のポートを開けずに接続する', '数百台にパッチを当てる'], ['踏み台なし', 'パッチの自動適用', '設定値の保存'], [('secrets', '自動ローテーションが必要なパスワードは Secrets Manager'), ('config', '設定の評価は Config')],
 'users:運用の担当|接続・実行 > *ssm:Systems Manager|SSM Agent 経由 > ec2:EC2 インスタンス|22 番ポートは閉じたまま', ['対象には、SSM Agent と、IAM の権限（インスタンスプロファイル）が必要', 'Change Manager・Incident Manager・Application Manager は、新規の受付が終了'], G + 'systems-manager/latest/userguide/what-is-systems-manager.html')
add('orgs', '複数の AWS アカウントを、まとめて管理する', '組織単位（OU）で分け、サービスコントロールポリシー（SCP）で使える操作の上限を決めます。請求も 1 つになります。',
 ['本番と開発のアカウントを分ける', '使えるリージョンを制限する'], ['SCP', '一括請求', 'OU'], [('controltower', 'Control Tower は、Organizations の上に、推奨の構成を自動で作る'), ('iam', 'SCP は上限だけ。許可は IAM ポリシーで与える')],
 '*orgs:Organizations|SCP > g-account:本番の OU|操作の上限 + g-account:開発の OU|別の上限', ['SCP は、管理アカウントには効かない', 'SCP は、ルートユーザーを含むメンバーアカウントの上限になる', '一括請求で、使用量の割引を全体で共有できる'], G + 'organizations/latest/userguide/orgs_introduction.html')
add('controltower', '安全な複数アカウントの環境（ランディングゾーン）を、自動で作る', 'ログと監査のアカウント、Identity Center、コントロール（旧ガードレール）を設定し、新しいアカウントを決まった形で作ります。',
 ['これから複数のアカウントを始める'], ['ランディングゾーン', 'コントロール（ガードレール）', 'Account Factory'], [('orgs', '細かく自分で作るなら Organizations だけでもよい')],
 '*controltower:Control Tower|設定 > orgs:Organizations|OU と SCP + idc:Identity Center|社員のサインイン', ['予防（SCP）・検出（Config）・プロアクティブ（CloudFormation フック）の 3 種類のコントロール', 'ドリフト（設定のずれ）を見つける'], G + 'controltower/latest/userguide/what-is-control-tower.html')
add('health', '自分のアカウントに影響する、AWS の障害と予定を知らせる', 'EC2 の廃止の予定や、使っているサービスの障害を、リソースの名前つきで表示します。', ['メンテナンスの予定に、自動で対応する'], ['アカウント固有の影響', '計画された変更'], [('trustedadvisor', 'Trusted Advisor は、自分の設定の改善点'), ('cloudwatch', 'CloudWatch は、自分のリソースの性能')],
 '*health:AWS Health|EC2 の廃止の予定 > eventbridge:EventBridge|ルール > sns:Amazon SNS|担当者に通知', ['Health API は、上位のサポートプランで使える。EventBridge での受け取りは、どのプランでもできる'], G + 'health/latest/ug/what-is-aws-health.html')
add('trustedadvisor', 'ベストプラクティスと比べて、改善点を示す', 'コスト最適化・パフォーマンス・セキュリティ・耐障害性・サービスの制限・運用上の優秀性を、自動でチェックします。',
 ['使っていないリソースを見つける', 'サービスの上限に近いことに気づく'], ['推奨事項', 'ベストプラクティスのチェック'], [('computeoptimizer', '大きさの推奨を詳しく見るなら Compute Optimizer'), ('config', '自分のルールで評価するなら Config')],
 'ec2:アカウントのリソース|設定と使用量 > *trustedadvisor:Trusted Advisor|チェック > users:管理者|改善', ['すべてのチェックは、Business Support+ 以上のサポートプランで使える。Basic は、サービスの制限と一部だけ'], G + 'awssupport/latest/user/trusted-advisor.html')
add('wellarch', '6 つの柱で、設計の良し悪しを見直す枠組み', '運用上の優秀性・セキュリティ・信頼性・パフォーマンス効率・コスト最適化・持続可能性の質問に答えて、リスクを見つけます。', ['設計のレビューをする'], ['6 つの柱', 'ベストプラクティス'], [('trustedadvisor', 'Trusted Advisor は、動いているリソースを自動でチェックする')],
 'users:設計者|質問に答える > *wellarch:Well-Architected Tool|リスクを表示 > ci-doc:改善の計画|記録', ['ツールの利用は無料。レンズで、サーバーレスや機械学習に合わせた質問を足せる'], G + 'wellarchitected/latest/framework/welcome.html')
add('xray', 'リクエストが通った道のりを追い、遅い所を見つける', 'サービスの間のつながりを図（トレースマップ）にし、どこで時間がかかり、どこでエラーになったかを示します。', ['マイクロサービスの遅延の原因を調べる'], ['分散トレーシング', 'ボトルネック'], [('cwlogs', 'ログの文字を調べるのは CloudWatch Logs'), ('cloudwatch', '全体の数値は CloudWatch メトリクス')],
 'apigw:API Gateway|トレース ID > lambda:AWS Lambda|120 ms > dynamodb:DynamoDB|15 ms > *xray:AWS X-Ray|まとめて表示', ['アノテーションは検索できる。メタデータは検索できない', '計測には、OpenTelemetry（ADOT）を使うことが推奨される'], G + 'xray/latest/devguide/aws-xray.html')
add('prometheus', 'Prometheus 互換のメトリクスの保存と検索を、マネージドで使う', 'EKS などのコンテナのメトリクスを集め、PromQL で検索します。', ['EKS のメトリクスを、Prometheus のまま大規模にする'], ['Prometheus', 'PromQL'], [('cloudwatch', 'AWS のサービスの標準のメトリクスは CloudWatch'), ('grafana', '表示するのは Grafana')],
 'eks:Amazon EKS|メトリクス > *prometheus:Managed Prometheus|保存と検索 > grafana:Managed Grafana|グラフ', ['容量の管理は不要。複数の AZ に保存される'], G + 'prometheus/latest/userguide/what-is-Amazon-Managed-Service-Prometheus.html')
add('grafana', '複数のデータソースを、1 つのダッシュボードで見る', 'CloudWatch・Prometheus・OpenSearch などをつなぎ、グラフとアラートを作ります。', ['複数の環境のメトリクスを 1 画面にする'], ['Grafana', '複数のデータソース'], [('cloudwatch', 'AWS のメトリクスだけなら、CloudWatch のダッシュボード'), ('quicksight', '売上などの業務の分析は Quick Sight')],
 'cloudwatch:CloudWatch・Prometheus|データ > *grafana:Managed Grafana|ダッシュボード > users:運用の担当|閲覧', ['利用者の認証は、Identity Center か SAML'], G + 'grafana/latest/userguide/what-is-Amazon-Managed-Service-Grafana.html')
add('licensemanager', 'ソフトウェアのライセンスの数を管理する', 'Oracle や Windows Server などのライセンスの使用数を数え、上限を超える起動を止められます。', ['ライセンスの使い過ぎを防ぐ'], ['ライセンス', 'BYOL'], [('servicecatalog', '使える製品を決めて配るのは Service Catalog')],
 '*licensemanager:License Manager|上限を設定 > ec2:Amazon EC2|超える起動を防ぐ', ['Dedicated Hosts と組み合わせて、ソケット・コア単位のライセンスを使う'], G + 'license-manager/latest/userguide/license-manager.html')
add('servicecatalog', '承認した構成だけを、利用者が自分で作れるようにする', '管理者が CloudFormation などのテンプレートを製品として登録し、利用者は権限がなくても、その製品だけを起動できます。', ['開発者に、決まった構成だけを使わせる'], ['セルフサービス', '承認済みの製品', '標準化'], [('cfn', 'CloudFormation は、テンプレートを直接使う。利用者にリソースの権限が必要'), ('marketplace', 'Marketplace は、ほかの会社の製品を買う場所')],
 'users:開発者|製品を選ぶ > *servicecatalog:Service Catalog|起動制約のロール > cfn:CloudFormation|構成を作成', ['起動制約で、製品を作るときだけ使うロールを決める'], G + 'servicecatalog/latest/adminguide/introduction.html')
add('appconfig', 'アプリの設定と機能フラグを、デプロイなしで安全に変える', '設定を少しずつ配り、アラームが鳴ると自動で元に戻します。', ['新機能を、一部の利用者だけに出す'], ['機能フラグ', '設定の段階的なデプロイ'], [('ssm', 'Parameter Store は値の保存。段階的な配布と自動の復元はない')],
 'users:開発者|フラグを変更 > *appconfig:AWS AppConfig|10% ずつ配布 > lambda:アプリ|設定を取得', ['適用の前に、スキーマか Lambda で値を検証できる'], G + 'appconfig/latest/userguide/what-is-appconfig.html')
add('quotas', 'サービスの上限（クォータ）を確認し、引き上げを申請する', '使用率を CloudWatch のアラームで監視し、上限に近づいたことに気づけます。', ['大きなイベントの前に、上限を上げておく'], ['サービスの制限', '上限の引き上げ'], [('trustedadvisor', 'Trusted Advisor も、上限の 80% を超えると知らせる')],
 '*quotas:Service Quotas|使用率 > cloudwatch:CloudWatch アラーム|80% で通知', ['クォータは、多くがリージョンごと。上げられないものもある'], G + 'servicequotas/latest/userguide/intro.html')
add('fis', 'わざと障害を起こして、復旧できるかを試す', 'EC2 の停止、AZ の電源障害、API のエラーなどを、決めた範囲で起こします。', ['マルチ AZ の切り替えを、本番の前に確かめる'], ['カオスエンジニアリング', '障害の注入'], [('resiliencehub', 'Resilience Hub は、構成から RTO・RPO を満たすかを評価する')],
 '*fis:Fault Injection Service|EC2 を停止 > asg:Auto Scaling グループ|別の AZ で起動 > cloudwatch:CloudWatch アラーム|異常なら中止', ['停止条件にアラームを付けて、影響が大きければ止める'], G + 'fis/latest/userguide/what-is.html')
add('resiliencehub', 'アプリが目標の RTO・RPO を満たすかを評価する', '構成を読み取り、足りないバックアップや監視、試すべき障害のテストを勧めます。', ['災害対策の弱い所を見つける'], ['RTO・RPO の評価', '回復力'], [('fis', '実際に障害を起こすのは FIS'), ('wellarch', '設計全体の見直しは Well-Architected')],
 'cfn:CloudFormation スタック|構成 > *resiliencehub:Resilience Hub|評価 > fis:FIS|勧められたテスト', ['CloudFormation・Terraform・EKS などから、アプリの構成を取り込む'], G + 'resilience-hub/latest/userguide/what-is.html')
add('devopsagent', '障害の原因を AI が調べ、対策を提案する', '以前の名前は AWS DevOps Agent です。アラームやチケットをきっかけに、メトリクス・ログ・デプロイの履歴をつなげて、原因の候補を示します。', ['夜間の障害の、最初の調査を早くする'], ['インシデントの調査', '根本原因の分析'], [('cloudwatch', 'CloudWatch は、値の監視と通知')],
 'cloudwatch:CloudWatch・デプロイの履歴|情報 > *devopsagent:AWS Ops Agent|原因を調査 > users:運用の担当|対策を判断', ['対策の実行は、人が確かめてから行う'], G + 'devopsagent/latest/userguide/what-is.html')

add('sqs', 'メッセージをためて、送る側と処理する側を切り離す', '処理が追いつかないときも、メッセージはキューに残ります。受信側が取りに行き（ポーリング）、処理が終わったら削除します。',
 ['注文の急増を受け止める', '失敗した処理を後でやり直す'], ['疎結合', 'バッファ', 'キュー', '順序と 1 回だけ → FIFO'], [('sns', '1 つの通知を複数に同時に配るなら SNS'), ('kinesis', '同じデータを複数の処理が順番どおりに読むなら Kinesis'), ('mq', '既存の JMS・AMQP のアプリをそのまま移すなら Amazon MQ')],
 'ec2:注文のアプリ|注文を送る > *sqs:Amazon SQS|キュー > lambda:AWS Lambda|順に処理 + sqs:デッドレターキュー|何度も失敗した注文', ['可視性タイムアウトは既定 30 秒。処理時間より長くする', '保持期間は既定 4 日、最長 14 日', '標準：順序が変わる・重複することがある。FIFO：順序を守り、重複を除く', 'ロングポーリング（最大 20 秒）で、空の受信を減らす'], G + 'AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html')
add('sns', '1 つのメッセージを、複数の相手に同時に届ける', 'トピックに発行すると、SQS・Lambda・HTTP・メール・SMS などのサブスクライバーに送られます（プッシュ型）。',
 ['アラームを担当者にメールする', '注文を、在庫と発送の両方に知らせる'], ['ファンアウト', 'パブリッシュ／サブスクライブ', '通知'], [('sqs', 'SQS は、ためておいて取りに行く'), ('eventbridge', '内容で細かく振り分ける、SaaS から受けるなら EventBridge')],
 'lambda:AWS Lambda|注文を発行 > *sns:Amazon SNS|注文のトピック > sqs:SQS（在庫）|在庫の処理 + sqs:SQS（発送）|発送の処理', ['フィルターポリシーで、必要なメッセージだけを受け取る', 'SNS → SQS の組み合わせで、失敗しても失わない'], G + 'sns/latest/dg/welcome.html')
add('eventbridge', 'イベントを内容で振り分け、サービスどうしをつなぐ', 'AWS・自分のアプリ・SaaS のイベントを受け、ルールに合うものをターゲットに送ります。Scheduler で、決まった時刻の実行もできます。',
 ['EC2 が停止したら通知する', '毎晩 2 時に処理を始める'], ['イベントパターン', 'スケジュール（cron）', 'SaaS との連携'], [('sns', '大量の相手に速く配るだけなら SNS'), ('sfn', '順番のある処理は Step Functions')],
 's3:AWS のサービス|イベント > *eventbridge:EventBridge|ルールで選ぶ > lambda:AWS Lambda|処理 + sfn:Step Functions|ワークフロー', ['1 つのルールに、ターゲットは 5 つまで', 'アーカイブと再生で、過去のイベントをもう一度流せる', 'DynamoDB Streams や SQS から直接つなぐなら EventBridge Pipes'], G + 'eventbridge/latest/userguide/eb-what-is.html')
add('sfn', '複数の処理の順番・分岐・再試行を、図で定義する', '状態遷移図（ステートマシン）で、Lambda や 200 以上のサービスの API を呼びます。失敗したときのやり直しも設定できます。',
 ['決済 → 在庫 → 発送の流れを管理する', '人の承認を待つ処理'], ['ワークフロー', 'オーケストレーション', '再試行とエラー処理'], [('eventbridge', '順番のない、イベントごとの反応は EventBridge'), ('mwaa', '既存の Airflow の DAG を使うなら MWAA')],
 'apigw:API Gateway|注文 > *sfn:Step Functions|流れを管理 > lambda:Lambda（決済）|失敗なら再試行 + lambda:Lambda（発送）|最後に実行', ['Standard：最長 1 年、履歴が残る。Express：最長 5 分、大量で安い', 'Retry と Catch で、エラーの処理をコードの外に書ける', '分散 Map で、S3 の大量のファイルを並列に処理する'], G + 'step-functions/latest/dg/welcome.html')
add('mq', 'ActiveMQ・RabbitMQ を、マネージドで使う', '標準のプロトコル（JMS・AMQP・MQTT・STOMP）を使う既存のアプリを、コードを変えずに移せます。', ['オンプレミスのメッセージブローカーを移行する'], ['JMS', 'AMQP', 'コードを変えずに移行'], [('sqs', '新しく作るなら、SQS・SNS のほうが管理が少なく、大きく増やせる')],
 'ec2:既存のアプリ|AMQP > *mq:Amazon MQ|ブローカー > ec2:既存の処理|受信', ['アクティブ／スタンバイで、2 つの AZ に置ける'], G + 'amazon-mq/latest/developer-guide/welcome.html')
add('appflow', 'SaaS と AWS の間で、データをコードなしで転送する', 'Salesforce・ServiceNow・Slack などから、S3 や Redshift に、定期的に、またはイベントで送ります。', ['Salesforce の顧客データを、毎日 S3 に入れる'], ['SaaS', 'コードを書かずに', 'Salesforce'], [('glue', '複雑な変換は Glue'), ('dms', 'データベースの移行と複製は DMS')],
 'internet:Salesforce|顧客データ > *appflow:Amazon AppFlow|毎日転送 > s3:Amazon S3|データレイク', ['PrivateLink で、インターネットを通さずに転送できる SaaS もある'], G + 'appflow/latest/userguide/what-is-appflow.html')
add('appsync', 'GraphQL の API を作り、変更をリアルタイムで届ける', '1 回のリクエストで、DynamoDB・Lambda・RDS などから必要な項目だけを集めて返します。', ['チャットやダッシュボードを、すぐに更新する', 'モバイルアプリの通信の量を減らす'], ['GraphQL', 'リアルタイム', 'サブスクリプション'], [('apigw', 'REST の API と WebSocket は API Gateway')],
 'users:モバイルアプリ|GraphQL > *appsync:AWS AppSync|まとめて取得 > dynamodb:DynamoDB・Lambda|データ', ['認証は、API キー・IAM・Cognito・OIDC・Lambda から選ぶ'], G + 'appsync/latest/devguide/what-is-appsync.html')
add('mwaa', 'Apache Airflow を、マネージドで使う', 'Python で書いた DAG で、データの処理の順番と時刻を管理します。', ['既存の Airflow のパイプラインを移す'], ['Airflow', 'DAG'], [('sfn', '新しく作る AWS 中心の流れは、Step Functions のほうが運用が簡単'), ('glue', 'Glue のジョブだけの流れなら Glue ワークフロー')],
 's3:Amazon S3|DAG のファイル > *mwaa:Amazon MWAA|毎晩の流れ > glue:Glue・EMR・Redshift|順に実行', ['DAG は S3 のバケットに置く'], G + 'mwaa/latest/userguide/what-is-mwaa.html')
add('ses', 'アプリから、メールを大量に送る', '注文の確認メールやお知らせを、API か SMTP で送ります。受信もできます。', ['注文の確認メールを送る'], ['メールの送信', '到達率', 'DKIM'], [('sns', 'SNS のメールは、担当者への短い通知向き')],
 'lambda:注文の処理|送信を依頼 > *ses:Amazon SES|メール > users:お客さま|確認メール', ['始めはサンドボックス。検証した宛先にしか送れない', '送信元のドメインを検証し、SPF・DKIM を設定する'], G + 'ses/latest/dg/Welcome.html')
add('signer', 'コードに署名し、改ざんされていないことを確かめる', '署名プロファイルで Lambda のコードやコンテナイメージに署名し、デプロイのときに検証します。', ['承認したコードだけを Lambda にデプロイする'], ['コード署名', '改ざんの防止'], [('kms', 'データの暗号化のキーは KMS'), ('acm', '通信の証明書は ACM')],
 'codebuild:CodeBuild|成果物 > *signer:AWS Signer|署名 > lambda:AWS Lambda|署名を検証', ['Lambda のコード署名の設定で、検証に失敗したときに警告か拒否かを選ぶ'], G + 'signer/latest/developerguide/Welcome.html')
add('securityir', 'セキュリティの事故への対応を、AWS の専門チームと進める', '検出結果の振り分け、調査、封じ込めを、専用の窓口と AWS の対応チーム（CIRT）が助けます。', ['事故のときに、すぐに専門家に相談したい'], ['インシデント対応', '24 時間の支援'], [('detective', '自分で原因を調べる道具は Detective'), ('guardduty', '脅威の検出は GuardDuty')],
 'guardduty:GuardDuty・Security Hub|検出結果 > *securityir:Security Incident Response|振り分けと調査 > users:対応の担当|封じ込め', ['Organizations の単位で有効にできる'], G + 'security-ir/latest/userguide/what-is.html')
