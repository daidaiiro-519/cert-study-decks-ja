# -*- coding: utf-8 -*-
"""SAP-C03 の試験ガイドの項目（原文と日本語の要点）。1 行 = 番号|原文|日本語。タスク 1.1 は sap_1a.py・sap_1b.py にある。"""
ITEMS = '''
1.1.1|Design event-driven architectures that use appropriate messaging patterns such as idempotency, ordering, and delivery guarantees (for example, by using Amazon EventBridge, Amazon SQS FIFO queues and standard queues, Amazon SNS, Amazon Kinesis with partition keys).|べき等性・順序・配信保証などのメッセージングパターンで、イベント駆動型アーキテクチャを設計する
1.1.2|Design stateless applications that use externalized state management (for example, by using Amazon DynamoDB, Amazon S3, Amazon ElastiCache).|ステート管理を外部化したステートレスアプリケーションを設計する
1.1.3|Design serverless data processing and analysis pipelines (for example, by using Amazon Kinesis Data Streams, AWS Glue, Amazon Athena, AWS Lambda).|サーバーレスのデータ処理と分析のパイプラインを設計する
1.1.4|Design multi-step workflows that have durable execution patterns (for example, by using AWS Step Functions, durable Lambda functions).|耐久性のある実行パターンを備えた、複数ステップのワークフローを設計する（Step Functions など）
1.1.5|Implement cross-account and cross-Region event routing patterns that use event buses and event forwarding.|イベントバスとイベント転送で、クロスアカウント・クロスリージョンのイベントルーティングを実装する
1.1.6|Design container orchestration for microservices by using managed services (for example, Amazon EKS, Amazon ECS, AWS Fargate).|マネージドサービスを使用して、マイクロサービスのコンテナオーケストレーションを設計する
1.1.7|Design service mesh architectures that facilitate microservice communication and observability (for example, by using Amazon VPC Lattice, Amazon ECS Service Connect).|マイクロサービスの通信とオブザーバビリティを容易にするサービスメッシュアーキテクチャを設計する
1.1.8|Manage container images by configuring security scans and lifecycle policies (for example, by using Amazon ECR).|セキュリティスキャンとライフサイクルポリシーを設定して、コンテナイメージを管理する（ECR など）
1.1.9|Design auto scaling patterns for serverless and containerized workloads (for example, by using Lambda concurrency, Horizontal Pod Autoscaler, Cluster Autoscaler, Amazon ECS service auto scaling, AWS Application Auto Scaling).|サーバーレスとコンテナ化されたワークロードの自動スケーリングパターンを設計する
1.1.10|Design ingress patterns and optimize resources for specific usage patterns (for example, Application Load Balancer, Network Load Balancer, AWS Load Balancer Controller, Amazon API Gateway).|イングレスパターンを設計し、特定の使用パターンに合わせてリソースを最適化する（ALB、NLB など）
1.1.11|Design edge architectures to meet latency requirements (for example, by using Amazon CloudFront Functions, Lambda@Edge).|レイテンシー要件を満たすエッジアーキテクチャを設計する（CloudFront Functions など）
1.1.12|Design architectures that support real-time data processing by using WebSocket and publish-subscribe patterns (for example, by using API Gateway WebSocket APIs).|WebSocket とパブリッシュ/サブスクライブで、リアルタイムデータ処理のアーキテクチャを設計する
1.1.13|Design multi-tenant architectures that use tenant isolation patterns (for example, siloed or pooled resources, Amazon Cognito tenant context, row-level security, tenant-specific encryption).|テナント分離パターンを使用するマルチテナントアーキテクチャを設計する（行レベルセキュリティなど）
1.2.1|Design generative AI integrations for applications, including for multi-account deployment patterns (for example, by using Amazon Bedrock).|マルチアカウントのデプロイパターンも含め、アプリケーションへの生成 AI の統合を設計する
1.2.2|Design AI agent architectures that integrate with tools (for example, by using Amazon Bedrock AgentCore, Amazon Bedrock Knowledge Bases).|ツールと統合する AI エージェントのアーキテクチャを設計する（Amazon Bedrock AgentCore など）
1.2.3|Design ML inference architectures (for example, Amazon SageMaker AI endpoints).|機械学習（ML）の推論アーキテクチャを設計する（Amazon SageMaker AI エンドポイントなど）
1.2.4|Design RAG architectures, including ingestion and retrieval strategies (for example, Amazon Bedrock knowledge bases that use vector stores).|取り込みと検索の戦略を含む RAG アーキテクチャを設計する（Amazon Bedrock ナレッジベースなど）
1.3.1|Design hybrid connectivity that provides redundancy and failover capabilities (for example, by using AWS Direct Connect, AWS VPN, AWS Transit Gateway).|冗長性とフェイルオーバー機能を備えたハイブリッド接続を設計する（AWS Direct Connect など）
1.3.2|Design data synchronization strategies for hybrid workloads (for example, by using AWS DataSync, AWS Storage Gateway, AWS Transfer Family).|ハイブリッドワークロードのデータ同期戦略を設計する（AWS DataSync、AWS Storage Gateway など）
1.3.3|Design integration patterns to modernize legacy systems by using data transformations (for example, by using API Gateway, Lambda, Amazon MQ).|データ変換を使用して、レガシーシステムをモダナイズする統合パターンを設計する（Amazon MQ など）
1.3.4|Design DNS solutions for hybrid environments (for example, by using Amazon Route 53 Resolver endpoints, Route 53 private hosted zones, split-horizon DNS, conditional forwarding).|ハイブリッド環境の DNS ソリューションを設計する（スプリットホライズン DNS、条件付き転送など）
1.3.5|Design hybrid compute patterns (for example, by using Amazon EKS Anywhere, Amazon ECS Anywhere, AWS Outposts, AWS Local Zones).|ハイブリッドコンピューティングのパターンを設計する（Amazon EKS Anywhere、AWS Outposts など）
1.4.1|Design multi-VPC architectures that provide hybrid and multi-account connectivity (for example, VPC peering, AWS PrivateLink).|ハイブリッド接続とマルチアカウント接続を備えたマルチ VPC アーキテクチャを設計する
1.4.2|Design VPC architectures by using subnet strategies, IP address management, and network segmentation (for example, by using Amazon VPC IP Address Manager [IPAM], public and private subnets).|サブネット戦略・IP アドレス管理・ネットワークセグメンテーションで VPC アーキテクチャを設計する
1.4.3|Design network security architectures that include traffic inspection, traffic filtering, and application layer protection (for example, by using AWS Network Firewall, AWS WAF, Gateway Load Balancers, security groups, network ACLs, VPC Flow Logs).|トラフィック検査・フィルタリング・アプリケーション層の保護で、ネットワークセキュリティを設計する
1.4.4|Design IPv6 adoption and dual-stack migration strategies.|IPv6 の採用と、デュアルスタックへの移行の戦略を設計する
1.4.5|Design global traffic routing strategies for multi-Region applications (for example, by using Route 53 routing policies, AWS Global Accelerator).|マルチリージョンのアプリケーション向けに、グローバルなトラフィックルーティング戦略を設計する
1.5.1|Design data lake and lakehouse architectures (for example, by using Amazon S3, AWS Lake Formation, Amazon Redshift Spectrum, Apache Iceberg).|データレイクとレイクハウスのアーキテクチャを設計する
1.5.2|Design real-time and batch analytics pipelines (for example, by using Amazon EMR, Amazon Redshift, Amazon Managed Streaming for Apache Kafka [Amazon MSK], Amazon AppFlow).|リアルタイム分析とバッチ分析のパイプラインを設計する
1.5.3|Select appropriate database services based on workload requirements such as access patterns, consistency needs, and scalability (for example, Amazon RDS, Amazon Aurora, Amazon DynamoDB, Amazon Redshift).|アクセスパターン・一貫性・拡張性に基づいて、データベースを選択する
1.5.4|Design database scaling solutions to provide high availability (for example, by using read replicas, Amazon Aurora Global Database, Amazon DynamoDB global tables, Amazon RDS Multi-AZ deployments).|高可用性のための、データベースのスケーリングを設計する
1.5.5|Design storage architectures based on access patterns and performance requirements (for example, by using Amazon S3, Amazon EBS, Amazon EFS, Amazon FSx).|アクセスパターンとパフォーマンス要件に基づいて、ストレージアーキテクチャを設計する
1.5.6|Design data caching strategies to optimize performance (for example, by using ElastiCache, DynamoDB Accelerator [DAX]).|パフォーマンスを最適化するためのデータキャッシュ戦略を設計する（ElastiCache、DAX など）
1.5.7|Design data cataloging and cross-account data sharing patterns (for example, AWS Glue Data Catalog, Lake Formation, AWS Clean Rooms).|データカタログとクロスアカウントのデータ共有のパターンを設計する（AWS Lake Formation など）
2.1.1|Implement identity federation by using standard protocols (for example, AWS IAM Identity Center, SAML 2.0, OpenID Connect, System for Cross-domain Identity Management [SCIM]).|標準プロトコルを使用して ID フェデレーションを実装する（SAML 2.0、OpenID Connect など）
2.1.2|Design application authentication and authorization solutions (for example, by using Amazon Cognito user pools, identity pools, OAuth 2.0, Amazon EKS Pod Identity).|アプリケーションの認証と認可のソリューションを設計する（Amazon Cognito、OAuth 2.0 など）
2.1.3|Design least-privilege access controls such as cross-account access and temporary credentials (for example, by using IAM roles, IAM policies, permissions boundaries, external IDs, session policies, attribute-based access control [ABAC]).|クロスアカウントアクセスや一時認証情報を含む、最小権限のアクセスコントロールを設計する
2.1.4|Design data perimeter controls and external access validation solutions (for example, by using AWS Identity and Access Management Access Analyzer, VPC endpoint policies, AWS Verified Access).|データ境界コントロールと外部アクセスの検証ソリューションを設計する（IAM Access Analyzer など）
2.1.5|Design workload identities for hybrid and multi-cloud environments (for example, by using IAM Roles Anywhere).|ハイブリッド環境とマルチクラウド環境のワークロードアイデンティティを設計する
2.2.1|Implement encryption at rest by using customer managed keys and automatic key rotation (for example, by using AWS KMS).|カスタマーマネージドキーと自動キーローテーションを使用して、保管時の暗号化を実装する
2.2.2|Implement encryption in transit by using certificate management (for example, TLS 1.3, AWS Certificate Manager [ACM], AWS Private CA).|証明書管理を使用して、転送中の暗号化を実装する（TLS 1.3、AWS Certificate Manager など）
2.2.3|Implement dedicated hardware security modules to comply with regulations (for example, AWS CloudHSM).|規制に準拠するために、専用のハードウェアセキュリティモジュールを実装する（AWS CloudHSM など）
2.2.4|Design post-quantum cryptography strategies (for example, by using AWS KMS with Module-Lattice Digital Signature Algorithm [ML-DSA], Module-Lattice-Based Key-Encapsulation Mechanism [ML-KEM]).|ポスト量子暗号の戦略を設計する（AWS KMS の ML-DSA、ML-KEM など）
2.3.1|Design organizational structures that include features such as guardrails, landing zones, and automated account provisioning (for example, by using AWS Organizations, OUs, AWS Control Tower, AWS Control Tower Account Factory).|ガードレール・ランディングゾーン・アカウントの自動プロビジョニングなどを含む組織構造を設計する
2.3.2|Implement centralized logging and configuration management solutions, including solutions for AI model invocations and responses (for example, by using AWS CloudTrail organization trails, AWS Config aggregation, AWS GuardDuty, Amazon Security Lake, AWS Security Hub, Amazon CloudWatch Logs).|AI モデルの呼び出しと応答も含め、一元的なログ記録と設定管理のソリューションを実装する
2.3.3|Configure cross-account resource sharing (for example, AWS Resource Access Manager [AWS RAM], AWS Transit Gateway).|クロスアカウントのリソース共有を設定する（AWS RAM、AWS Transit Gateway など）
2.3.4|Design policy enforcement by using SCPs and RCPs.|SCP と RCP を使用したポリシーの強制を設計する
2.3.5|Implement automated compliance monitoring (for example, by using AWS Config rules, AWS Security Hub CSPM).|コンプライアンスの自動モニタリングを実装する（AWS Config ルール、Security Hub CSPM など）
2.3.6|Configure automated vulnerability scanning and patch management (for example, by using Amazon Inspector, AWS Systems Manager Patch Manager).|脆弱性の自動スキャンとパッチ管理を設定する（Amazon Inspector、Patch Manager など）
2.4.1|Design architectures to meet data protection requirements (for example, by implementing encryption, access controls, audit logging).|データ保護要件を満たすアーキテクチャを設計する（暗号化、アクセスコントロール、監査ログなど）
2.4.2|Design solutions to meet regulatory requirements such as data sovereignty controls.|データ主権コントロールなどの規制要件を満たすソリューションを設計する
2.4.3|Implement audit trail management for regulated workloads, including for AI services.|AI サービスも含め、規制対象のワークロードの監査証跡管理を実装する
2.4.4|Design data residency controls such as AWS Region-specific deployments and transfer restrictions.|特定の AWS リージョンへのデプロイや転送制限などの、データレジデンシーコントロールを設計する
2.4.5|Implement compliance evidence collection and reporting solutions (for example, by using AWS Artifact).|コンプライアンスの証拠の収集と報告のソリューションを実装する（AWS Artifact など）
2.4.6|Implement risk assessment solutions for cloud architectures such as threat modeling and mitigation strategies.|脅威モデリングや緩和戦略など、クラウドアーキテクチャのリスク評価ソリューションを実装する
2.5.1|Implement content filtering and compliance controls for generative AI services (for example, by using Amazon Bedrock Guardrails).|生成 AI サービスに、コンテンツフィルタリングとコンプライアンスのコントロールを実装する
2.5.2|Implement access controls for generative and agentic AI applications (for example, by using Amazon Bedrock AgentCore Identity).|生成 AI とエージェンティック AI のアプリケーションに、アクセスコントロールを実装する
2.5.3|Design human oversight workflows that include approval mechanisms for AI operations (for example, by using AWS Step Functions).|AI の運用に対する承認メカニズムを含む、人間による監督のワークフローを設計する
3.1.1|Select appropriate purchase options based on usage patterns, including commitment-based and capacity-based options (for example, provisioned capacity, Reserved Instances, AWS Savings Plans, Spot Instances, On-Demand Instances).|使用パターンに基づいて、コミットメントベースや容量ベースを含む適切な購入オプションを選択する
3.1.2|Design cost-optimized architectures to meet workload requirements (for example, by using Graviton-based instances, AWS Step Functions Standard Workflows or Express Workflows, AWS Lambda functions).|ワークロードの要件を満たし、コストを最適化するアーキテクチャを設計する（Graviton など）
3.1.3|Implement rightsizing and scaling strategies based on performance metrics (for example, by using AWS Compute Optimizer, scheduled scaling, target tracking policies, AWS Fargate Spot).|パフォーマンスメトリクスに基づいて、適切なサイジングとスケーリングの戦略を実装する
3.1.4|Optimize costs for AI/ML workloads by selecting the appropriate service tier, implementing batching strategies, and designing caching patterns (for example, by using Amazon Bedrock, Amazon SageMaker AI).|サービス階層・バッチ処理・キャッシュで、AI/ML のコストを最適化する
3.2.1|Design content delivery architectures, origin selection strategies, caching strategies, and failover patterns (for example, by using Amazon CloudFront, Amazon CloudFront Origin Shield).|コンテンツ配信アーキテクチャと、オリジン選択・キャッシュ・フェイルオーバーの戦略を設計する
3.2.2|Optimize data transfer costs by using strategies such as private connectivity, Regional traffic patterns, and inter-Availability Zone/inter-Region strategies (for example, by using VPC endpoints, NAT gateways, Availability Zone-aware architectures).|プライベート接続や AZ 間・リージョン間のトラフィック戦略で、データ転送コストを最適化する
3.2.3|Configure cost-aware, multi-Region data replication (for example, by using Amazon S3 Cross-Region Replication, Amazon DynamoDB global tables).|コストを考慮した、マルチリージョンのデータレプリケーションを設定する
3.2.4|Design cost-effective network architectures (for example, by using AWS Transit Gateway data processing charges, AWS PrivateLink pricing models).|Transit Gateway や PrivateLink の料金を考慮して、コスト効率の高いネットワークを設計する
3.2.5|Optimize data transfer costs for AI/ML workloads by using strategies such as cross-Region inference routing.|クロスリージョン推論のルーティングなどで、AI/ML ワークロードのデータ転送コストを最適化する
3.3.1|Design tagging strategies for cost allocation (for example, by using tags for business units, projects, and environments).|コスト配分のためのタグ付け戦略を設計する（ビジネスユニット、プロジェクト、環境のタグなど）
3.3.2|Configure cost reporting and analytics solutions that use detailed billing data (for example, by using AWS Cost Explorer, AWS Cost and Usage Reports).|詳細な請求データを使用するコストレポートと分析のソリューションを設定する（Cost Explorer など）
3.3.3|Implement policy-based tagging enforcement for cost allocation (for example, by using SCPs, AWS Config rules, tag policies).|コスト配分のためのタグ付けを、ポリシーベースで強制する（AWS Config ルール、タグポリシーなど）
3.3.4|Implement chargeback and showback capabilities for cost allocation (for example, by using cost categories, split cost allocation, token usage monitoring for Amazon Bedrock).|コスト配分のためのチャージバックとショーバックの機能を実装する（分割コスト配分など）
3.3.5|Configure cost monitoring and alerting solutions that include budget thresholds and anomaly detection (for example, by using AWS Budgets, AWS Cost Anomaly Detection).|予算のしきい値と異常検出を含む、コストのモニタリングとアラートのソリューションを設定する
3.4.1|Implement intelligent storage tiering and lifecycle policies (for example, by using Amazon S3 Intelligent-Tiering, S3 Lifecycle policies, S3 Glacier storage classes, Amazon EFS lifecycle policies).|インテリジェントなストレージ階層化とライフサイクルポリシーを実装する
3.4.2|Optimize block storage costs by selecting appropriate volume types and provisioning appropriate input/output operations per second (IOPS) (for example, Amazon EBS gp3 volumes, EBS gp2 volumes, Provisioned IOPS).|適切なボリュームタイプと IOPS の選択で、ブロックストレージのコストを最適化する（EBS gp3 など）
3.4.3|Optimize database costs by selecting appropriate capacity modes and reserved capacity (for example, DynamoDB capacity modes, Amazon RDS reserved DB instances, Amazon Aurora serverless, Aurora I/O-Optimized, Database Savings Plans).|適切なキャパシティモードとリザーブドキャパシティを選択して、データベースのコストを最適化する
3.4.4|Implement backup and disaster recovery mechanisms that use cost-optimized retention policies (for example, by using AWS Backup, Amazon Data Lifecycle Manager).|コストを最適化した保持ポリシーで、バックアップとディザスタリカバリのメカニズムを実装する
3.4.5|Design cost-effective observability solutions that include features such as log filtering, metric aggregation, and retention optimization.|ログフィルタリング・メトリクス集約・保持の最適化で、コスト効率の高いオブザーバビリティを設計する
4.1.1|Design discovery and portfolio assessment solutions to map dependencies and plan migration waves.|検出とポートフォリオ評価のソリューションを設計し、依存関係をマッピングして移行ウェーブを計画する
4.1.2|Implement rehosting strategies (for example, by using AWS Transform MGN [previously known as AWS Application Migration Service], AWS Transform).|リホスト戦略を実装する（AWS Transform MGN［旧 AWS Application Migration Service］など）
4.1.3|Design database and data migration strategies (for example, by using AWS Database Migration Service, AWS DataSync).|データベースとデータの移行戦略を設計する（AWS DMS、AWS DataSync など）
4.1.4|Design replatforming strategies that use managed services to reduce operational overhead (for example, Amazon RDS, Amazon Aurora, Amazon ECS, AWS Lambda).|マネージドサービスを使用して運用上のオーバーヘッドを削減するリプラットフォーム戦略を設計する
4.1.5|Implement refactor strategies such as microservices decomposition, serverless adoption, and incremental modernization patterns (for example, strangler fig pattern).|マイクロサービスへの分解・サーバーレス化・段階的なモダナイズなどのリファクタリング戦略を実装する
4.1.6|Modernize legacy workloads, including mainframes, applications, and databases.|メインフレーム・アプリケーション・データベースを含むレガシーワークロードをモダナイズする
4.2.1|Design disaster recovery solutions to meet business requirements (for example, RTO, RPO, costs).|ビジネス要件（RTO、RPO、コストなど）を満たすディザスタリカバリソリューションを設計する
4.2.2|Configure continuous replication to recover quickly from incidents (for example, by using AWS Elastic Disaster Recovery).|インシデントから迅速に復旧できるように、連続レプリケーションを設定する（AWS DRS など）
4.2.3|Establish disaster recovery assessment and recovery procedures (for example, by using AWS Resilience Hub, AWS Systems Manager runbooks).|ディザスタリカバリの評価と復旧の手順を確立する（AWS Resilience Hub など）
4.2.4|Implement multi-Region disaster recovery solutions that include features such as data replication and failover (for example, by using Amazon Route 53 health checks, AWS Global Accelerator, Amazon Application Recovery Controller).|データレプリケーションとフェイルオーバーを含む、マルチリージョンのディザスタリカバリを実装する
4.2.5|Establish disaster recovery testing and validation procedures (for example, by using AWS Resilience Hub).|ディザスタリカバリのテストと検証の手順を確立する（AWS Resilience Hub など）
4.2.6|Implement multi-cluster container strategies to provide high availability and disaster recovery (for example, by using Amazon EKS, Amazon ECS).|高可用性とディザスタリカバリのために、マルチクラスターのコンテナ戦略を実装する
4.3.1|Configure centralized backup governance and cross-account backup policies (for example, by using AWS Backup).|一元的なバックアップガバナンスと、クロスアカウントのバックアップポリシーを設定する
4.3.2|Design failover tests and measure recovery times (for example, by using AWS Fault Injection Service, Amazon Route 53 health checks).|フェイルオーバーテストを設計し、復旧時間を測定する（AWS Fault Injection Service など）
4.3.3|Design technically resilient architectures that have features such as redundancy, fault tolerance, and self-healing capabilities.|冗長性・耐障害性・自己修復などの機能を備えた、レジリエントなアーキテクチャを設計する
4.3.4|Protect data against ransomware and accidental deletion (for example, by using Amazon S3 Object Lock, Amazon EBS snapshot lock, AWS Backup Vault Lock).|ランサムウェアや偶発的な削除からデータを保護する（Amazon S3 Object Lock など）
4.3.5|Implement chaos engineering with controlled failure scenarios (for example, by using AWS Fault Injection Service experiment templates, steady-state hypotheses).|制御された障害シナリオで、カオスエンジニアリングを実装する（AWS FIS の実験テンプレートなど）
5.1.1|Implement infrastructure as code by using declarative and imperative approaches (for example, AWS CloudFormation, AWS CDK).|宣言型（CloudFormation）と命令型（AWS CDK）のアプローチで Infrastructure as Code を実装する
5.1.2|Design policy as code to perform proactive validation, enforcement, and drift remediation (for example, by using AWS CloudFormation Hooks, AWS CDK aspects, AWS Config rules, SCPs).|プロアクティブな検証・強制・ドリフト修正を行う Policy as code を設計する
5.1.3|Manage secrets in infrastructure code (for example, by using AWS Secrets Manager, AWS Systems Manager Parameter Store).|インフラストラクチャコード内のシークレットを管理する（AWS Secrets Manager など）
5.1.4|Design multi-account and multi-Region infrastructure deployments (for example, by using CloudFormation StackSets).|マルチアカウント・マルチリージョンのインフラストラクチャのデプロイを設計する（StackSets など）
5.2.1|Design CI/CD solutions to orchestrate automated build and deployment pipelines (for example, by using AWS CodePipeline, AWS CodeBuild, AWS CodeDeploy, AWS CodeCommit).|自動化されたビルドとデプロイのパイプラインをオーケストレーションする CI/CD を設計する
5.2.2|Implement security scanning in pipelines to assess vulnerabilities and sign artifacts (for example, by using Amazon Inspector, Amazon ECR image scanning).|パイプラインにセキュリティスキャンを実装して脆弱性を評価し、アーティファクトに署名する
5.2.3|Configure multi-account and multi-Region deployment pipelines that include features such as role delegation and artifact promotion (for example, by using CodePipeline cross-account deployments).|ロールの委任とアーティファクトの昇格を含むマルチアカウント・マルチリージョンの CI/CD を設定する
5.2.4|Evaluate AI/ML applications and validate outputs (for example, by using Amazon Bedrock Evaluations).|AI/ML アプリケーションを評価し、出力を検証する（Amazon Bedrock Evaluations など）
5.2.5|Implement deployment strategies that provide rollback capabilities (for example, blue/green, canary, rolling deployments).|ロールバック機能を提供するデプロイ戦略を実装する（ブルー/グリーン、カナリア、ローリングなど）
5.3.1|Implement observability by collecting metrics, logs, and distributed tracing by using standardized instrumentation (for example, by using Amazon CloudWatch, AWS X-Ray, AWS Distro for OpenTelemetry).|標準化された計装でメトリクス・ログ・分散トレースを収集し、オブザーバビリティを実装する
5.3.2|Implement monitoring for containerized applications (for example, by using Amazon ECS, Amazon EKS with Container Insights).|コンテナ化されたアプリケーションのモニタリングを実装する（Container Insights など）
5.3.3|Implement multi-account log aggregation with cross-account subscriptions and centralized archives (for example, by using Amazon CloudWatch Logs subscriptions, Amazon S3 archival storage tiers).|クロスアカウントサブスクリプションと一元的なアーカイブで、マルチアカウントのログ集約を実装する
5.3.4|Configure alerting solutions (for example, by using CloudWatch alarms, Amazon SNS, AWS Systems Manager).|アラートソリューションを設定する（CloudWatch アラーム、Amazon SNS など）
5.3.5|Monitor metrics for AI/ML workloads, including model performance, AI agent performance, inference latency, and model drift.|モデルと AI エージェントのパフォーマンス・推論レイテンシー・モデルドリフトをモニタリングする
5.3.6|Design monitoring solutions for the user experience by using strategies such as synthetic transactions and real user monitoring (for example, by using Amazon CloudWatch Synthetics, Amazon CloudWatch RUM).|合成トランザクションとリアルユーザーモニタリングで、ユーザー体験のモニタリングを設計する
5.3.7|Design service-level objectives (SLOs) that have measurable indicators and alerts (for example, by using CloudWatch, CloudWatch Application Signals).|測定可能な指標とアラートを含むサービスレベル目標（SLO）を設計する（Application Signals など）
5.4.1|Implement health monitoring, capacity planning, and operational responses (for example, by using CloudWatch alarms, Amazon EventBridge, AWS Systems Manager, Service Quotas).|正常性のモニタリング・容量計画・運用上の対応を実装する（EventBridge、Service Quotas など）
5.4.2|Configure controlled remediation solutions that have safety constraints (for example, circuit breakers, rate limits, bulkhead patterns, retry patterns with exponential backoff).|安全上の制約（サーキットブレーカーなど）を備えた、制御された修復ソリューションを設定する
5.4.3|Configure auto scaling policies that are based on metrics and scheduled scaling policies (for example, target tracking scaling, predictive scaling for Auto Scaling groups).|メトリクスとスケジュールに基づく自動スケーリングポリシーを設定する（予測スケーリングなど）
5.4.4|Design automated failure recovery solutions that use health checks and replacement strategies (for example, by using Auto Scaling health checks, Amazon ECS task replacement, AWS Lambda retry policies).|ヘルスチェックと置き換えの戦略を使用する自動障害復旧ソリューションを設計する
5.4.5|Configure automated runbooks and incident response procedures for operational tasks such as patching, remediation, and scaling.|パッチ適用・修復・スケーリングなどの運用タスクに、自動ランブックとインシデント対応手順を設定する
'''
