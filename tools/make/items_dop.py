# -*- coding: utf-8 -*-
"""DOP-C02 の試験ガイドの項目（原文と日本語の要点）。1 行 = 番号|原文|日本語。K は Knowledge of、数字だけのものは Skills in。
番号は試験ガイドにないので、ガイドの並びの順に付けた。"""
ITEMS = '''
1.1.K1|Software development lifecycle (SDLC) concepts, phases, and models|ソフトウェア開発ライフサイクル（SDLC）の考え方・段階・モデル
1.1.K2|Pipeline deployment patterns for single- and multi-account environments|単一アカウントと複数アカウントの、パイプラインのデプロイのパターン
1.1.1|Configuring code, image, and artifact repositories|コード・イメージ・アーティファクトのリポジトリを設定する
1.1.2|Using version control to integrate pipelines with application environments|バージョン管理を使い、パイプラインとアプリケーションの環境をつなぐ
1.1.3|Setting up build processes (for example, AWS CodeBuild)|ビルドの工程を設定する
1.1.4|Managing build and deployment secrets (for example, AWS Secrets Manager, AWS Systems Manager Parameter Store)|ビルドとデプロイのシークレットを管理する
1.1.5|Determining appropriate deployment strategies (for example, AWS CodeDeploy)|適切なデプロイの方法を決める
1.2.K1|Different types of tests (for example, unit tests, integration tests, acceptance tests, user interface tests, security scans)|テストの種類（単体・結合・受け入れ・UI・セキュリティスキャン）
1.2.K2|Reasonable use of different types of tests at different stages of the CI/CD pipeline|CI/CD の段階ごとの、テストの使い分け
1.2.1|Running builds or tests when generating pull requests or code merges (for example, CodeBuild)|プルリクエストやマージのときに、ビルドとテストを実行する
1.2.2|Running load/stress tests, performance benchmarking, and application testing at scale|負荷テスト・性能の測定・大規模なテストを実行する
1.2.3|Measuring application health based on application exit codes|アプリケーションの終了コードから、正常かどうかを判断する
1.2.4|Automating unit tests and code coverage|単体テストとコードカバレッジを自動化する
1.2.5|Invoking AWS services in a pipeline for testing|テストのために、パイプラインから AWS のサービスを呼び出す
1.3.K1|Artifact use cases and secure management|アーティファクトの使い道と、安全な管理
1.3.K2|Methods to create and generate artifacts|アーティファクトを作る方法
1.3.K3|Artifact lifecycle considerations|アーティファクトのライフサイクル
1.3.1|Creating and configuring artifact repositories (for example, AWS CodeArtifact, Amazon S3, Amazon ECR)|アーティファクトのリポジトリを作り、設定する
1.3.2|Configuring build tools for generating artifacts (for example, CodeBuild, AWS Lambda)|アーティファクトを作るビルドの道具を設定する
1.3.3|Automating Amazon EC2 instance and container image build processes (for example, EC2 Image Builder)|EC2 とコンテナのイメージの作成を自動化する
1.4.K1|Deployment methodologies for various platforms (for example, Amazon EC2, Amazon ECS, Amazon EKS, Lambda)|EC2・ECS・EKS・Lambda の、デプロイの方法
1.4.K2|Application storage patterns (for example, Amazon EFS, Amazon S3, Amazon EBS)|アプリケーションのストレージのパターン
1.4.K3|Mutable deployment patterns in contrast to immutable deployment patterns|ミュータブルとイミュータブルのデプロイの違い
1.4.K4|Tools and services available for distributing code (for example, CodeDeploy, Image Builder)|コードを配布する道具とサービス
1.4.1|Configuring security permissions to allow access to artifact repositories (for example, IAM, CodeArtifact)|アーティファクトのリポジトリへのアクセスの権限を設定する
1.4.2|Configuring deployment agents (for example, CodeDeploy agent)|デプロイのエージェントを設定する
1.4.3|Troubleshooting deployment issues|デプロイの問題を解決する
1.4.4|Using different deployment methods (for example, blue/green, canary)|ブルー/グリーンやカナリアなどの、デプロイの方法を使い分ける
2.1.K1|Infrastructure as code (IaC) options and tools for AWS|AWS の IaC の選択肢と道具
2.1.K2|Change management processes for IaC-based platforms|IaC を使う環境の、変更管理の手順
2.1.K3|Configuration management services and strategies|構成管理のサービスと方法
2.1.1|Composing and deploying IaC templates (for example, AWS SAM, AWS CloudFormation, AWS CDK)|IaC のテンプレートを作り、デプロイする
2.1.2|Applying CloudFormation stack sets across multiple accounts and AWS Regions|複数のアカウントとリージョンに、CloudFormation StackSets を適用する
2.1.3|Determining optimal configuration management services (for example, AWS OpsWorks, AWS Systems Manager, AWS Config, AWS AppConfig)|適した構成管理のサービスを決める
2.1.4|Implementing infrastructure patterns, governance controls, and security standards into reusable IaC templates (for example, AWS Service Catalog, CloudFormation modules, AWS CDK)|構成の型・統制・セキュリティの基準を、再利用できるテンプレートに入れる
2.2.K1|AWS account structures, best practices, and related AWS services|アカウントの構造・ベストプラクティス・関係するサービス
2.2.1|Standardizing and automating account provisioning and configuration|アカウントの作成と設定を、標準化し自動化する
2.2.2|Creating, consolidating, and centrally managing accounts (for example, AWS Organizations, AWS Control Tower)|アカウントを作り、まとめ、一元管理する
2.2.3|Applying IAM solutions for multi-account and complex organization structures (for example, SCPs, assuming roles)|複数アカウントと複雑な組織に、IAM のしくみを適用する
2.2.4|Implementing and developing governance and security controls at scale (AWS Config, AWS Control Tower, AWS Security Hub, Amazon Detective, Amazon GuardDuty, Service Catalog, SCPs)|統制とセキュリティの制御を、大規模に実装する
2.3.K1|AWS services and solutions to automate tasks and processes|作業と手順を自動化する、AWS のサービス
2.3.K2|Methods and strategies to interact with the AWS software-defined infrastructure|API で定義されたインフラを操作する方法
2.3.1|Automating system inventory, configuration, and patch management (for example, Systems Manager, AWS Config)|インベントリ・設定・パッチの管理を自動化する
2.3.2|Developing AWS Lambda function automations for complex scenarios (for example, AWS SDKs, Lambda, AWS Step Functions)|複雑な場面の自動化を、Lambda で作る
2.3.3|Automating the configuration of software applications to the desired state (for example, OpsWorks, Systems Manager State Manager)|ソフトウェアの設定を、望ましい状態に自動で合わせる
2.3.4|Maintaining software compliance (for example, Systems Manager)|ソフトウェアのコンプライアンスを保つ
3.1.K1|Multi-AZ and multi-Region deployments (for example, compute layer, data layer)|マルチ AZ とマルチリージョンの配置
3.1.K2|SLAs|サービスレベルアグリーメント（SLA）
3.1.K3|Replication and failover methods for stateful services|状態を持つサービスの、レプリケーションとフェイルオーバーの方法
3.1.K4|Techniques to achieve high availability (for example, Multi-AZ, multi-Region)|高可用性を得る方法
3.1.1|Translating business requirements into technical resiliency needs|ビジネスの要件を、回復力の技術の要件に置き換える
3.1.2|Identifying and remediating single points of failure in existing workloads|既存のワークロードの単一障害点を見つけ、直す
3.1.3|Enabling cross-Region solutions where available (for example, Amazon DynamoDB, Amazon RDS, Amazon Route 53, Amazon S3, Amazon CloudFront)|リージョンをまたぐ機能を使う
3.1.4|Configuring load balancing to support cross-AZ services|AZ をまたぐサービスのために、負荷分散を設定する
3.1.5|Configuring applications and related services to support multiple Availability Zones and AWS Regions while minimizing downtime|停止を短くしながら、複数の AZ とリージョンに対応させる
3.2.K1|Appropriate metrics for scaling services|スケーリングに適した指標
3.2.K2|Loosely coupled and distributed architectures|疎結合と分散のアーキテクチャ
3.2.K3|Serverless architectures|サーバーレスアーキテクチャ
3.2.K4|Container platforms|コンテナのプラットフォーム
3.2.1|Identifying and remediating scaling issues|スケーリングの問題を見つけ、直す
3.2.2|Identifying and implementing appropriate auto scaling, load balancing, and caching solutions|適した自動スケーリング・負荷分散・キャッシュを選び、実装する
3.2.3|Deploying container-based applications (for example, Amazon ECS, Amazon EKS)|コンテナのアプリケーションをデプロイする
3.2.4|Deploying workloads in multiple Regions for global scalability|世界規模の拡張のために、複数のリージョンにデプロイする
3.2.5|Configuring serverless applications (for example, Amazon API Gateway, AWS Lambda, AWS Fargate)|サーバーレスのアプリケーションを設定する
3.3.K1|Disaster recovery concepts (for example, RTO, RPO)|災害対策の考え方（RTO・RPO）
3.3.K2|AWS Backup and recovery strategies (for example, pilot light, warm standby)|AWS のバックアップと復旧の方法
3.3.K3|Recovery procedures|復旧の手順
3.3.1|Testing failover of Multi-AZ and multi-Region workloads (for example, Amazon RDS, Amazon Aurora, Route 53, CloudFront)|マルチ AZ とマルチリージョンの、フェイルオーバーを試す
3.3.2|Identifying and implementing appropriate cross-Region AWS Backup and recovery strategies (for example, AWS Backup, Amazon S3, AWS Systems Manager)|リージョンをまたぐバックアップと復旧の方法を選び、実装する
3.3.3|Configuring a load balancer to recover from backend failure|後ろのサーバーの障害から復旧するように、ロードバランサーを設定する
4.1.K1|How to monitor applications and infrastructure|アプリケーションとインフラの監視の方法
4.1.K2|Amazon CloudWatch metrics (for example, namespaces, metrics, dimensions, and resolution)|CloudWatch のメトリクス（名前空間・ディメンション・解像度）
4.1.K3|Real-time log ingestion|ログのリアルタイムの取り込み
4.1.K4|Encryption options for at-rest and in-transit logs and metrics (for example, client-side and server-side, AWS KMS)|ログとメトリクスの、保管中と転送中の暗号化
4.1.K5|Security configurations (for example, IAM roles and permissions to allow for log collection)|ログの収集に要る、IAM ロールと権限
4.1.1|Securely storing and managing logs|ログを安全に保管し、管理する
4.1.2|Creating CloudWatch metrics from log events by using metric filters|メトリクスフィルターで、ログからメトリクスを作る
4.1.3|Creating CloudWatch metric streams (for example, Amazon S3 or Amazon Kinesis Data Firehose options)|CloudWatch メトリクスストリームを作る
4.1.4|Collecting custom metrics (for example, using the CloudWatch agent)|カスタムメトリクスを集める
4.1.5|Managing log storage lifecycles (for example, Amazon S3 lifecycles, CloudWatch log group retention)|ログの保管期間を管理する
4.1.6|Processing log data by using CloudWatch log subscriptions (for example, Amazon Kinesis, AWS Lambda, Amazon OpenSearch Service)|サブスクリプションフィルターで、ログを処理する
4.1.7|Searching log data by using filter and pattern syntax or Amazon CloudWatch Logs Insights|フィルターの構文と Logs Insights で、ログを検索する
4.1.8|Configuring encryption of log data (for example, AWS KMS)|ログの暗号化を設定する
4.2.K1|Anomaly detection alarms (for example, CloudWatch anomaly detection)|異常検出のアラーム
4.2.K2|Common CloudWatch metrics and logs (for example, CPU utilization with Amazon EC2, queue length with Amazon RDS, 5xx errors with an Application Load Balancer [ALB])|よく使う CloudWatch のメトリクスとログ
4.2.K3|Amazon Inspector and common assessment templates|Amazon Inspector と、評価の内容
4.2.K4|AWS Config rules|AWS Config ルール
4.2.K5|AWS CloudTrail log events|CloudTrail のログのイベント
4.2.1|Building CloudWatch dashboards and Amazon Quick Sight visualizations|CloudWatch ダッシュボードと Quick Sight の可視化を作る
4.2.2|Associating CloudWatch alarms with CloudWatch metrics (standard and custom)|標準とカスタムのメトリクスに、アラームを付ける
4.2.3|Configuring AWS X-Ray for different services (for example, containers, Amazon API Gateway, Lambda)|コンテナ・API Gateway・Lambda で、X-Ray を設定する
4.2.4|Analyzing real-time log streams (for example, using Amazon Kinesis Data Streams)|リアルタイムのログの流れを分析する
4.2.5|Analyzing logs with AWS services (for example, Amazon Athena, CloudWatch Logs Insights)|Athena や Logs Insights で、ログを分析する
4.3.K1|Event-driven, asynchronous design patterns (for example, S3 Event Notifications or Amazon EventBridge events to Amazon SNS or Lambda)|イベント駆動と非同期の設計のパターン
4.3.K2|Capabilities of auto scaling for a variety of AWS services (for example, EC2 Auto Scaling groups, RDS storage auto scaling, Amazon DynamoDB, Amazon ECS capacity provider, Amazon EKS autoscalers)|いろいろなサービスの、自動スケーリングの機能
4.3.K3|Alert notification and action capabilities (for example, CloudWatch alarms to Amazon SNS, Lambda, EC2 automatic recovery)|アラームの通知とアクションの機能
4.3.K4|Health check capabilities in AWS services (for example, ALB target groups, Amazon Route 53)|AWS のサービスの、ヘルスチェックの機能
4.3.1|Configuring solutions for auto scaling (for example, DynamoDB, EC2 Auto Scaling groups, RDS storage auto scaling, ECS capacity provider)|自動スケーリングを設定する
4.3.2|Creating CloudWatch custom metrics and metric filters, alarms, and notifications (for example, Amazon SNS, Lambda)|カスタムメトリクス・メトリクスフィルター・アラーム・通知を作る
4.3.3|Configuring S3 events to process log files (for example, by using Lambda) and deliver log files to another destination (for example, OpenSearch Service, CloudWatch Logs)|S3 のイベントでログを処理し、別の場所に届ける
4.3.4|Configuring EventBridge to send notifications based on a particular event pattern|EventBridge のイベントパターンで、通知を送る
4.3.5|Installing and configuring agents on EC2 instances (for example, AWS Systems Manager Agent [SSM Agent], CloudWatch agent)|EC2 に、SSM Agent や CloudWatch エージェントを入れて設定する
4.3.6|Configuring AWS Config rules to remediate issues|AWS Config ルールで、問題を修復する
4.3.7|Configuring health checks (for example, Route 53, ALB)|Route 53 や ALB の、ヘルスチェックを設定する
5.1.K1|AWS services that generate, capture, and process events (for example, AWS Health, Amazon EventBridge, AWS CloudTrail)|イベントを出す・受け取る・処理する、AWS のサービス
5.1.K2|Event-driven architectures (for example, fan out, event streaming, queuing)|イベント駆動アーキテクチャ（ファンアウト・ストリーミング・キュー）
5.1.1|Integrating AWS event sources (for example, AWS Health, EventBridge, CloudTrail)|AWS のイベントの発生元をつなぐ
5.1.2|Building event processing workflows (for example, Amazon SQS, Amazon Kinesis, Amazon SNS, AWS Lambda, AWS Step Functions)|イベントを処理するワークフローを作る
5.2.K1|Fleet management services (for example, AWS Systems Manager, AWS Auto Scaling)|多数のサーバーを管理するサービス
5.2.K2|Configuration management services (for example, AWS Config)|構成管理のサービス
5.2.1|Applying configuration changes to systems|システムに、設定の変更を適用する
5.2.2|Modifying infrastructure configurations in response to events|イベントに応じて、インフラの設定を変える
5.2.3|Remediating a non-desired system state|望ましくない状態を修復する
5.3.K1|AWS metrics and logging services (for example, Amazon CloudWatch, AWS X-Ray)|メトリクスとログのサービス
5.3.K2|AWS service health services (for example, AWS Health, CloudWatch, Systems Manager OpsCenter)|サービスの状態を知るサービス
5.3.K3|Root cause analysis|根本原因の分析
5.3.1|Analyzing failed deployments (for example, AWS CodePipeline, AWS CodeBuild, AWS CodeDeploy, AWS CloudFormation, CloudWatch synthetic monitoring)|失敗したデプロイを分析する
5.3.2|Analyzing incidents regarding failed processes (for example, auto scaling, Amazon ECS, Amazon EKS)|自動スケーリング・ECS・EKS などの、処理の失敗を分析する
6.1.K1|Appropriate usage of different IAM entities for human and machine access (for example, users, groups, roles, identity providers, identity-based policies, resource-based policies, session policies)|人と機械のアクセスでの、IAM の要素の使い分け
6.1.K2|Identity federation techniques (for example, using IAM identity providers and AWS IAM Identity Center)|ID フェデレーションの方法
6.1.K3|Permission management delegation by using IAM permissions boundaries|許可の境界を使った、権限の管理の委任
6.1.K4|Organizational SCPs|組織の SCP
6.1.1|Designing policies to enforce least privilege access|最小権限のポリシーを設計する
6.1.2|Implementing role-based and attribute-based access control patterns|ロールと属性に基づくアクセス制御を実装する
6.1.3|Automating credential rotation for machine identities (for example, AWS Secrets Manager)|機械の認証情報のローテーションを自動化する
6.1.4|Managing permissions to control access to human and machine identities (for example, enabling multi-factor authentication [MFA], AWS STS, IAM profiles)|人と機械の ID のアクセスを、権限で制御する
6.2.K1|Network security components (for example, security groups, network ACLs, routing, AWS Network Firewall, AWS WAF, AWS Shield)|ネットワークセキュリティの部品
6.2.K2|Certificates and public key infrastructure (PKI)|証明書と公開鍵基盤（PKI）
6.2.K3|Data management (for example, data classification, encryption, key management, access controls)|データの管理（分類・暗号化・キーの管理・アクセス制御）
6.2.1|Automating the application of security controls in multi-account and multi-Region environments (for example, AWS Security Hub, AWS Organizations, AWS Control Tower, AWS Systems Manager)|複数のアカウントとリージョンに、セキュリティの制御を自動で適用する
6.2.2|Combining security controls to apply defense in depth (for example, AWS Certificate Manager [ACM], AWS WAF, AWS Config, AWS Config rules, Security Hub, Amazon GuardDuty, security groups, network ACLs, Amazon Detective, Network Firewall)|セキュリティの制御を組み合わせ、多層防御にする
6.2.3|Automating the discovery of sensitive data at scale (for example, Amazon Macie)|機密データの発見を、大規模に自動化する
6.2.4|Encrypting data in transit and data at rest (for example, AWS KMS, AWS CloudHSM, ACM)|転送中と保管中のデータを暗号化する
6.3.K1|Security auditing services and features (for example, AWS CloudTrail, AWS Config, VPC Flow Logs, AWS CloudFormation drift detection)|セキュリティの監査のサービスと機能
6.3.K2|AWS services for identifying security vulnerabilities and events (for example, GuardDuty, Amazon Inspector, IAM Access Analyzer, AWS Config)|脆弱性とセキュリティのイベントを見つけるサービス
6.3.K3|Common cloud security threats (for example, insecure web traffic, exposed AWS access keys, S3 buckets with public access enabled or encryption disabled)|よくあるクラウドの脅威
6.3.1|Implementing robust security auditing|確かなセキュリティの監査を実装する
6.3.2|Configuring alerting based on unexpected or anomalous security events|予期しないイベントや異常なイベントで、通知する
6.3.3|Configuring service and application logging (for example, CloudTrail, Amazon CloudWatch Logs)|サービスとアプリケーションのログを設定する
6.3.4|Analyzing logs, metrics, and security findings|ログ・メトリクス・検出結果を分析する
'''
