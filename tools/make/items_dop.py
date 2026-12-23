# -*- coding: utf-8 -*-
"""DOP-C02 の試験ガイドの項目（原文と日本語の要点）。1 行 = 番号|原文|日本語。K は Knowledge of、数字だけのものは Skills in。
番号は試験ガイドにないので、ガイドの並びの順に付けた。"""
ITEMS = '''
1.1.K1|Software development lifecycle (SDLC) concepts, phases, and models|ソフトウェア開発ライフサイクル（SDLC）の概念・フェーズ・モデル
1.1.K2|Pipeline deployment patterns for single- and multi-account environments|シングルアカウント環境とマルチアカウント環境のパイプラインデプロイパターン
1.1.1|Configuring code, image, and artifact repositories|コード・イメージ・アーティファクトのリポジトリを設定する
1.1.2|Using version control to integrate pipelines with application environments|バージョン管理を使用して、パイプラインをアプリケーション環境と統合する
1.1.3|Setting up build processes (for example, AWS CodeBuild)|ビルドプロセスをセットアップする（AWS CodeBuild など）
1.1.4|Managing build and deployment secrets (for example, AWS Secrets Manager, AWS Systems Manager Parameter Store)|ビルドとデプロイのシークレットを管理する（AWS Secrets Manager、Parameter Store など）
1.1.5|Determining appropriate deployment strategies (for example, AWS CodeDeploy)|適切なデプロイ戦略を決定する（AWS CodeDeploy など）
1.2.K1|Different types of tests (for example, unit tests, integration tests, acceptance tests, user interface tests, security scans)|テストの種類（単体テスト、統合テスト、受け入れテスト、UI テスト、セキュリティスキャンなど）
1.2.K2|Reasonable use of different types of tests at different stages of the CI/CD pipeline|CI/CD パイプラインの段階に応じた、各種テストの適切な使い分け
1.2.1|Running builds or tests when generating pull requests or code merges (for example, CodeBuild)|プルリクエストの作成時やコードのマージ時に、ビルドやテストを実行する（AWS CodeBuild など）
1.2.2|Running load/stress tests, performance benchmarking, and application testing at scale|負荷/ストレステスト・パフォーマンスベンチマーク・アプリケーションテストを大規模に実行する
1.2.3|Measuring application health based on application exit codes|アプリケーションの終了コードに基づいて、アプリケーションの正常性を測定する
1.2.4|Automating unit tests and code coverage|単体テストとコードカバレッジの測定を自動化する
1.2.5|Invoking AWS services in a pipeline for testing|テストのために、パイプラインから AWS のサービスを呼び出す
1.3.K1|Artifact use cases and secure management|アーティファクトのユースケースと安全な管理
1.3.K2|Methods to create and generate artifacts|アーティファクトを作成・生成する方法
1.3.K3|Artifact lifecycle considerations|アーティファクトのライフサイクルに関する考慮事項
1.3.1|Creating and configuring artifact repositories (for example, AWS CodeArtifact, Amazon S3, Amazon ECR)|アーティファクトリポジトリを作成して設定する（AWS CodeArtifact、Amazon S3、Amazon ECR など）
1.3.2|Configuring build tools for generating artifacts (for example, CodeBuild, AWS Lambda)|アーティファクトを生成するビルドツールを設定する（AWS CodeBuild、AWS Lambda など）
1.3.3|Automating Amazon EC2 instance and container image build processes (for example, EC2 Image Builder)|EC2 インスタンスとコンテナイメージのビルドプロセスを自動化する（EC2 Image Builder など）
1.4.K1|Deployment methodologies for various platforms (for example, Amazon EC2, Amazon ECS, Amazon EKS, Lambda)|さまざまなプラットフォームのデプロイ方法（Amazon EC2、Amazon ECS、Amazon EKS、Lambda など）
1.4.K2|Application storage patterns (for example, Amazon EFS, Amazon S3, Amazon EBS)|アプリケーションのストレージパターン（Amazon EFS、Amazon S3、Amazon EBS など）
1.4.K3|Mutable deployment patterns in contrast to immutable deployment patterns|ミュータブルなデプロイパターンとイミュータブルなデプロイパターンの違い
1.4.K4|Tools and services available for distributing code (for example, CodeDeploy, Image Builder)|コードの配布に使用できるツールとサービス（AWS CodeDeploy、EC2 Image Builder など）
1.4.1|Configuring security permissions to allow access to artifact repositories (for example, IAM, CodeArtifact)|アーティファクトリポジトリへのアクセス許可を設定する（IAM、AWS CodeArtifact など）
1.4.2|Configuring deployment agents (for example, CodeDeploy agent)|デプロイエージェントを設定する（CodeDeploy エージェントなど）
1.4.3|Troubleshooting deployment issues|デプロイに関する問題をトラブルシューティングする
1.4.4|Using different deployment methods (for example, blue/green, canary)|さまざまなデプロイ方法を使用する（ブルー/グリーン、カナリアなど）
2.1.K1|Infrastructure as code (IaC) options and tools for AWS|AWS の Infrastructure as Code（IaC）のオプションとツール
2.1.K2|Change management processes for IaC-based platforms|IaC ベースのプラットフォームの変更管理プロセス
2.1.K3|Configuration management services and strategies|設定管理のサービスと戦略
2.1.1|Composing and deploying IaC templates (for example, AWS SAM, AWS CloudFormation, AWS CDK)|IaC テンプレートを作成してデプロイする（AWS SAM、AWS CloudFormation、AWS CDK など）
2.1.2|Applying CloudFormation stack sets across multiple accounts and AWS Regions|CloudFormation スタックセットを、複数のアカウントと AWS リージョンに適用する
2.1.3|Determining optimal configuration management services (for example, AWS OpsWorks, AWS Systems Manager, AWS Config, AWS AppConfig)|最適な設定管理サービスを決定する（AWS Systems Manager、AWS Config、AWS AppConfig など）
2.1.4|Implementing infrastructure patterns, governance controls, and security standards into reusable IaC templates (for example, AWS Service Catalog, CloudFormation modules, AWS CDK)|インフラストラクチャ・ガバナンス・セキュリティの標準を、再利用可能な IaC テンプレートに実装する
2.2.K1|AWS account structures, best practices, and related AWS services|AWS アカウントの構造・ベストプラクティス・関連する AWS のサービス
2.2.1|Standardizing and automating account provisioning and configuration|アカウントのプロビジョニングと設定を標準化し、自動化する
2.2.2|Creating, consolidating, and centrally managing accounts (for example, AWS Organizations, AWS Control Tower)|アカウントを作成・統合し、一元管理する（AWS Organizations、AWS Control Tower など）
2.2.3|Applying IAM solutions for multi-account and complex organization structures (for example, SCPs, assuming roles)|マルチアカウントや複雑な組織構造に、IAM ソリューションを適用する（SCP、ロールの引き受けなど）
2.2.4|Implementing and developing governance and security controls at scale (AWS Config, AWS Control Tower, AWS Security Hub, Amazon Detective, Amazon GuardDuty, Service Catalog, SCPs)|ガバナンスとセキュリティのコントロールを大規模に実装・開発する（AWS Control Tower、SCP など）
2.3.K1|AWS services and solutions to automate tasks and processes|タスクとプロセスを自動化する AWS のサービスとソリューション
2.3.K2|Methods and strategies to interact with the AWS software-defined infrastructure|AWS のソフトウェア定義インフラストラクチャを操作する方法と戦略
2.3.1|Automating system inventory, configuration, and patch management (for example, Systems Manager, AWS Config)|システムインベントリ・設定・パッチの管理を自動化する（AWS Systems Manager、AWS Config など）
2.3.2|Developing AWS Lambda function automations for complex scenarios (for example, AWS SDKs, Lambda, AWS Step Functions)|複雑なシナリオ向けに、Lambda 関数による自動化を開発する（AWS SDK、AWS Step Functions など）
2.3.3|Automating the configuration of software applications to the desired state (for example, OpsWorks, Systems Manager State Manager)|アプリケーションを望ましい状態に自動設定する（Systems Manager State Manager など）
2.3.4|Maintaining software compliance (for example, Systems Manager)|ソフトウェアのコンプライアンスを維持する（AWS Systems Manager など）
3.1.K1|Multi-AZ and multi-Region deployments (for example, compute layer, data layer)|マルチ AZ とマルチリージョンのデプロイ（コンピューティングレイヤー、データレイヤーなど）
3.1.K2|SLAs|サービスレベルアグリーメント（SLA）
3.1.K3|Replication and failover methods for stateful services|ステートフルサービスのレプリケーションとフェイルオーバーの方法
3.1.K4|Techniques to achieve high availability (for example, Multi-AZ, multi-Region)|高可用性を実現する手法（マルチ AZ、マルチリージョンなど）
3.1.1|Translating business requirements into technical resiliency needs|ビジネス要件を、レジリエンスに関する技術要件に変換する
3.1.2|Identifying and remediating single points of failure in existing workloads|既存のワークロードの単一障害点を特定して修正する
3.1.3|Enabling cross-Region solutions where available (for example, Amazon DynamoDB, Amazon RDS, Amazon Route 53, Amazon S3, Amazon CloudFront)|利用可能なクロスリージョンソリューションを有効にする（Amazon DynamoDB、Amazon S3 など）
3.1.4|Configuring load balancing to support cross-AZ services|クロス AZ サービスをサポートするように、ロードバランシングを設定する
3.1.5|Configuring applications and related services to support multiple Availability Zones and AWS Regions while minimizing downtime|ダウンタイムを最小限に抑えながら、アプリケーションを複数の AZ とリージョンに対応させる
3.2.K1|Appropriate metrics for scaling services|サービスのスケーリングに適したメトリクス
3.2.K2|Loosely coupled and distributed architectures|疎結合アーキテクチャと分散アーキテクチャ
3.2.K3|Serverless architectures|サーバーレスアーキテクチャ
3.2.K4|Container platforms|コンテナプラットフォーム
3.2.1|Identifying and remediating scaling issues|スケーリングに関する問題を特定して修正する
3.2.2|Identifying and implementing appropriate auto scaling, load balancing, and caching solutions|適切な自動スケーリング・ロードバランシング・キャッシュのソリューションを特定して実装する
3.2.3|Deploying container-based applications (for example, Amazon ECS, Amazon EKS)|コンテナベースのアプリケーションをデプロイする（Amazon ECS、Amazon EKS など）
3.2.4|Deploying workloads in multiple Regions for global scalability|グローバルなスケーラビリティのために、ワークロードを複数のリージョンにデプロイする
3.2.5|Configuring serverless applications (for example, Amazon API Gateway, AWS Lambda, AWS Fargate)|サーバーレスアプリケーションを設定する（Amazon API Gateway、AWS Lambda、AWS Fargate など）
3.3.K1|Disaster recovery concepts (for example, RTO, RPO)|ディザスタリカバリの概念（RTO、RPO など）
3.3.K2|AWS Backup and recovery strategies (for example, pilot light, warm standby)|AWS のバックアップと復旧の戦略（パイロットライト、ウォームスタンバイなど）
3.3.K3|Recovery procedures|復旧手順
3.3.1|Testing failover of Multi-AZ and multi-Region workloads (for example, Amazon RDS, Amazon Aurora, Route 53, CloudFront)|マルチ AZ とマルチリージョンのワークロードのフェイルオーバーをテストする（Amazon RDS など）
3.3.2|Identifying and implementing appropriate cross-Region AWS Backup and recovery strategies (for example, AWS Backup, Amazon S3, AWS Systems Manager)|適切なクロスリージョンのバックアップと復旧の戦略を特定して実装する（AWS Backup など）
3.3.3|Configuring a load balancer to recover from backend failure|バックエンドの障害から復旧するように、ロードバランサーを設定する
4.1.K1|How to monitor applications and infrastructure|アプリケーションとインフラストラクチャをモニタリングする方法
4.1.K2|Amazon CloudWatch metrics (for example, namespaces, metrics, dimensions, and resolution)|Amazon CloudWatch メトリクス（名前空間、メトリクス、ディメンション、解像度など）
4.1.K3|Real-time log ingestion|リアルタイムのログ取り込み
4.1.K4|Encryption options for at-rest and in-transit logs and metrics (for example, client-side and server-side, AWS KMS)|保管時と転送中のログとメトリクスの暗号化オプション（クライアント側、サーバー側、AWS KMS など）
4.1.K5|Security configurations (for example, IAM roles and permissions to allow for log collection)|セキュリティ設定（ログ収集を許可する IAM ロールとアクセス許可など）
4.1.1|Securely storing and managing logs|ログを安全に保存して管理する
4.1.2|Creating CloudWatch metrics from log events by using metric filters|メトリクスフィルターを使用して、ログイベントから CloudWatch メトリクスを作成する
4.1.3|Creating CloudWatch metric streams (for example, Amazon S3 or Amazon Kinesis Data Firehose options)|CloudWatch メトリクスストリームを作成する（Amazon S3、Amazon Data Firehose など）
4.1.4|Collecting custom metrics (for example, using the CloudWatch agent)|カスタムメトリクスを収集する（CloudWatch エージェントの使用など）
4.1.5|Managing log storage lifecycles (for example, Amazon S3 lifecycles, CloudWatch log group retention)|ログストレージのライフサイクルを管理する（S3 ライフサイクル、ロググループの保持期間など）
4.1.6|Processing log data by using CloudWatch log subscriptions (for example, Amazon Kinesis, AWS Lambda, Amazon OpenSearch Service)|CloudWatch Logs のサブスクリプションを使用して、ログデータを処理する（AWS Lambda など）
4.1.7|Searching log data by using filter and pattern syntax or Amazon CloudWatch Logs Insights|フィルターとパターンの構文や CloudWatch Logs Insights を使用して、ログデータを検索する
4.1.8|Configuring encryption of log data (for example, AWS KMS)|ログデータの暗号化を設定する（AWS KMS など）
4.2.K1|Anomaly detection alarms (for example, CloudWatch anomaly detection)|異常検出アラーム（CloudWatch 異常検出など）
4.2.K2|Common CloudWatch metrics and logs (for example, CPU utilization with Amazon EC2, queue length with Amazon RDS, 5xx errors with an Application Load Balancer [ALB])|一般的な CloudWatch メトリクスとログ（Amazon EC2 の CPU 使用率、ALB の 5xx エラーなど）
4.2.K3|Amazon Inspector and common assessment templates|Amazon Inspector と一般的な評価テンプレート
4.2.K4|AWS Config rules|AWS Config ルール
4.2.K5|AWS CloudTrail log events|AWS CloudTrail のログイベント
4.2.1|Building CloudWatch dashboards and Amazon Quick Sight visualizations|CloudWatch ダッシュボードと Quick Sight のビジュアルを作成する
4.2.2|Associating CloudWatch alarms with CloudWatch metrics (standard and custom)|CloudWatch アラームを、標準とカスタムの CloudWatch メトリクスに関連付ける
4.2.3|Configuring AWS X-Ray for different services (for example, containers, Amazon API Gateway, Lambda)|さまざまなサービスに AWS X-Ray を設定する（コンテナ、Amazon API Gateway、Lambda など）
4.2.4|Analyzing real-time log streams (for example, using Amazon Kinesis Data Streams)|リアルタイムのログストリームを分析する（Amazon Kinesis Data Streams の使用など）
4.2.5|Analyzing logs with AWS services (for example, Amazon Athena, CloudWatch Logs Insights)|AWS のサービスでログを分析する（Amazon Athena、CloudWatch Logs Insights など）
4.3.K1|Event-driven, asynchronous design patterns (for example, S3 Event Notifications or Amazon EventBridge events to Amazon SNS or Lambda)|イベント駆動型の非同期設計パターン（S3 イベント通知、Amazon EventBridge のイベントなど）
4.3.K2|Capabilities of auto scaling for a variety of AWS services (for example, EC2 Auto Scaling groups, RDS storage auto scaling, Amazon DynamoDB, Amazon ECS capacity provider, Amazon EKS autoscalers)|さまざまな AWS のサービスの自動スケーリング機能（EC2 Auto Scaling グループなど）
4.3.K3|Alert notification and action capabilities (for example, CloudWatch alarms to Amazon SNS, Lambda, EC2 automatic recovery)|アラートの通知とアクションの機能（CloudWatch アラームによる SNS 通知や EC2 の自動復旧など）
4.3.K4|Health check capabilities in AWS services (for example, ALB target groups, Amazon Route 53)|AWS のサービスのヘルスチェック機能（ALB ターゲットグループ、Amazon Route 53 など）
4.3.1|Configuring solutions for auto scaling (for example, DynamoDB, EC2 Auto Scaling groups, RDS storage auto scaling, ECS capacity provider)|自動スケーリングのソリューションを設定する（DynamoDB、EC2 Auto Scaling グループなど）
4.3.2|Creating CloudWatch custom metrics and metric filters, alarms, and notifications (for example, Amazon SNS, Lambda)|CloudWatch のカスタムメトリクス・メトリクスフィルター・アラーム・通知を作成する
4.3.3|Configuring S3 events to process log files (for example, by using Lambda) and deliver log files to another destination (for example, OpenSearch Service, CloudWatch Logs)|ログファイルを処理して別の送信先に配信するように、S3 イベントを設定する（Lambda など）
4.3.4|Configuring EventBridge to send notifications based on a particular event pattern|特定のイベントパターンに基づいて通知を送信するように、EventBridge を設定する
4.3.5|Installing and configuring agents on EC2 instances (for example, AWS Systems Manager Agent [SSM Agent], CloudWatch agent)|EC2 インスタンスに SSM Agent や CloudWatch エージェントをインストールして設定する
4.3.6|Configuring AWS Config rules to remediate issues|問題を修復するように、AWS Config ルールを設定する
4.3.7|Configuring health checks (for example, Route 53, ALB)|ヘルスチェックを設定する（Amazon Route 53、ALB など）
5.1.K1|AWS services that generate, capture, and process events (for example, AWS Health, Amazon EventBridge, AWS CloudTrail)|イベントを生成・キャプチャ・処理する AWS のサービス（AWS Health、Amazon EventBridge など）
5.1.K2|Event-driven architectures (for example, fan out, event streaming, queuing)|イベント駆動型アーキテクチャ（ファンアウト、イベントストリーミング、キューイングなど）
5.1.1|Integrating AWS event sources (for example, AWS Health, EventBridge, CloudTrail)|AWS のイベントソースを統合する（AWS Health、EventBridge、CloudTrail など）
5.1.2|Building event processing workflows (for example, Amazon SQS, Amazon Kinesis, Amazon SNS, AWS Lambda, AWS Step Functions)|イベント処理ワークフローを構築する（Amazon SQS、Amazon SNS、AWS Step Functions など）
5.2.K1|Fleet management services (for example, AWS Systems Manager, AWS Auto Scaling)|フリート管理サービス（AWS Systems Manager、AWS Auto Scaling など）
5.2.K2|Configuration management services (for example, AWS Config)|設定管理サービス（AWS Config など）
5.2.1|Applying configuration changes to systems|設定の変更をシステムに適用する
5.2.2|Modifying infrastructure configurations in response to events|イベントに応じて、インフラストラクチャの設定を変更する
5.2.3|Remediating a non-desired system state|望ましくないシステム状態を修復する
5.3.K1|AWS metrics and logging services (for example, Amazon CloudWatch, AWS X-Ray)|AWS のメトリクスとログ記録のサービス（Amazon CloudWatch、AWS X-Ray など）
5.3.K2|AWS service health services (for example, AWS Health, CloudWatch, Systems Manager OpsCenter)|AWS のサービスの正常性を確認するサービス（AWS Health、Systems Manager OpsCenter など）
5.3.K3|Root cause analysis|根本原因分析
5.3.1|Analyzing failed deployments (for example, AWS CodePipeline, AWS CodeBuild, AWS CodeDeploy, AWS CloudFormation, CloudWatch synthetic monitoring)|失敗したデプロイを分析する（AWS CodePipeline、AWS CodeDeploy、AWS CloudFormation など）
5.3.2|Analyzing incidents regarding failed processes (for example, auto scaling, Amazon ECS, Amazon EKS)|プロセスの失敗に関するインシデントを分析する（自動スケーリング、Amazon ECS、Amazon EKS など）
6.1.K1|Appropriate usage of different IAM entities for human and machine access (for example, users, groups, roles, identity providers, identity-based policies, resource-based policies, session policies)|人間とマシンのアクセスに対する、IAM エンティティの適切な使用（ロール、ID プロバイダーなど）
6.1.K2|Identity federation techniques (for example, using IAM identity providers and AWS IAM Identity Center)|ID フェデレーションの手法（IAM ID プロバイダー、IAM Identity Center など）
6.1.K3|Permission management delegation by using IAM permissions boundaries|IAM のアクセス許可の境界を使用した、アクセス許可管理の委任
6.1.K4|Organizational SCPs|組織のサービスコントロールポリシー（SCP）
6.1.1|Designing policies to enforce least privilege access|最小権限アクセスを強制するポリシーを設計する
6.1.2|Implementing role-based and attribute-based access control patterns|ロールベースと属性ベースのアクセスコントロールのパターンを実装する
6.1.3|Automating credential rotation for machine identities (for example, AWS Secrets Manager)|マシン ID の認証情報のローテーションを自動化する（AWS Secrets Manager など）
6.1.4|Managing permissions to control access to human and machine identities (for example, enabling multi-factor authentication [MFA], AWS STS, IAM profiles)|人間とマシンの ID のアクセスを制御するために、アクセス許可を管理する（MFA、AWS STS など）
6.2.K1|Network security components (for example, security groups, network ACLs, routing, AWS Network Firewall, AWS WAF, AWS Shield)|ネットワークセキュリティコンポーネント（セキュリティグループ、ネットワーク ACL、AWS WAF など）
6.2.K2|Certificates and public key infrastructure (PKI)|証明書とパブリックキーインフラストラクチャ（PKI）
6.2.K3|Data management (for example, data classification, encryption, key management, access controls)|データ管理（データ分類、暗号化、キー管理、アクセスコントロールなど）
6.2.1|Automating the application of security controls in multi-account and multi-Region environments (for example, AWS Security Hub, AWS Organizations, AWS Control Tower, AWS Systems Manager)|マルチアカウント環境とマルチリージョン環境で、セキュリティコントロールの適用を自動化する
6.2.2|Combining security controls to apply defense in depth (for example, AWS Certificate Manager [ACM], AWS WAF, AWS Config, AWS Config rules, Security Hub, Amazon GuardDuty, security groups, network ACLs, Amazon Detective, Network Firewall)|セキュリティコントロールを組み合わせて、多層防御を適用する（AWS WAF、Amazon GuardDuty など）
6.2.3|Automating the discovery of sensitive data at scale (for example, Amazon Macie)|機密データの検出を大規模に自動化する（Amazon Macie など）
6.2.4|Encrypting data in transit and data at rest (for example, AWS KMS, AWS CloudHSM, ACM)|転送中と保管時のデータを暗号化する（AWS KMS、AWS CloudHSM、ACM など）
6.3.K1|Security auditing services and features (for example, AWS CloudTrail, AWS Config, VPC Flow Logs, AWS CloudFormation drift detection)|セキュリティ監査のサービスと機能（AWS CloudTrail、AWS Config、VPC フローログなど）
6.3.K2|AWS services for identifying security vulnerabilities and events (for example, GuardDuty, Amazon Inspector, IAM Access Analyzer, AWS Config)|セキュリティの脆弱性とイベントを特定する AWS のサービス（GuardDuty、Amazon Inspector など）
6.3.K3|Common cloud security threats (for example, insecure web traffic, exposed AWS access keys, S3 buckets with public access enabled or encryption disabled)|クラウドセキュリティの一般的な脅威（AWS アクセスキーの漏えい、S3 バケットの公開など）
6.3.1|Implementing robust security auditing|堅牢なセキュリティ監査を実装する
6.3.2|Configuring alerting based on unexpected or anomalous security events|予期しない、または異常なセキュリティイベントに基づくアラートを設定する
6.3.3|Configuring service and application logging (for example, CloudTrail, Amazon CloudWatch Logs)|サービスとアプリケーションのログ記録を設定する（AWS CloudTrail、CloudWatch Logs など）
6.3.4|Analyzing logs, metrics, and security findings|ログ・メトリクス・セキュリティの検出結果を分析する
'''
