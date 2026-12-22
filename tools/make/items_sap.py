# -*- coding: utf-8 -*-
"""SAP-C03 の試験ガイドの項目（原文と日本語の要点）。1 行 = 番号|原文|日本語。タスク 1.1 は sap_1a.py・sap_1b.py にある。"""
ITEMS = '''
1.2.1|Design generative AI integrations for applications, including for multi-account deployment patterns (for example, by using Amazon Bedrock).|複数アカウントへの展開も含め、生成 AI をアプリケーションに統合する設計をする
1.2.2|Design AI agent architectures that integrate with tools (for example, by using Amazon Bedrock AgentCore, Amazon Bedrock Knowledge Bases).|ツールと連携する AI エージェントのアーキテクチャを設計する
1.2.3|Design ML inference architectures (for example, Amazon SageMaker AI endpoints).|機械学習の推論のアーキテクチャを設計する
1.2.4|Design RAG architectures, including ingestion and retrieval strategies (for example, Amazon Bedrock knowledge bases that use vector stores).|取り込みと検索の方法も含め、RAG のアーキテクチャを設計する
1.3.1|Design hybrid connectivity that provides redundancy and failover capabilities (for example, by using AWS Direct Connect, AWS VPN, AWS Transit Gateway).|冗長性とフェイルオーバーを備えた、ハイブリッド接続を設計する
1.3.2|Design data synchronization strategies for hybrid workloads (for example, by using AWS DataSync, AWS Storage Gateway, AWS Transfer Family).|ハイブリッドのワークロードの、データ同期の方法を設計する
1.3.3|Design integration patterns to modernize legacy systems by using data transformations (for example, by using API Gateway, Lambda, Amazon MQ).|データの変換を使い、既存システムを新しくするための統合パターンを設計する
1.3.4|Design DNS solutions for hybrid environments (for example, by using Amazon Route 53 Resolver endpoints, Route 53 private hosted zones, split-horizon DNS, conditional forwarding).|ハイブリッド環境の DNS を設計する
1.3.5|Design hybrid compute patterns (for example, by using Amazon EKS Anywhere, Amazon ECS Anywhere, AWS Outposts, AWS Local Zones).|ハイブリッドのコンピューティングのパターンを設計する
1.4.1|Design multi-VPC architectures that provide hybrid and multi-account connectivity (for example, VPC peering, AWS PrivateLink).|ハイブリッドと複数アカウントの接続を備えた、複数 VPC のアーキテクチャを設計する
1.4.2|Design VPC architectures by using subnet strategies, IP address management, and network segmentation (for example, by using Amazon VPC IP Address Manager [IPAM], public and private subnets).|サブネット・IP アドレス管理・ネットワークの分割を使い、VPC を設計する
1.4.3|Design network security architectures that include traffic inspection, traffic filtering, and application layer protection (for example, by using AWS Network Firewall, AWS WAF, Gateway Load Balancers, security groups, network ACLs, VPC Flow Logs).|通信の検査・フィルタリング・アプリケーション層の保護を含む、ネットワークセキュリティを設計する
1.4.4|Design IPv6 adoption and dual-stack migration strategies.|IPv6 の採用と、デュアルスタックへの移行の方法を設計する
1.4.5|Design global traffic routing strategies for multi-Region applications (for example, by using Route 53 routing policies, AWS Global Accelerator).|マルチリージョンのアプリケーションの、世界規模の通信の振り分けを設計する
1.5.1|Design data lake and lakehouse architectures (for example, by using Amazon S3, AWS Lake Formation, Amazon Redshift Spectrum, Apache Iceberg).|データレイクとレイクハウスのアーキテクチャを設計する
1.5.2|Design real-time and batch analytics pipelines (for example, by using Amazon EMR, Amazon Redshift, Amazon Managed Streaming for Apache Kafka [Amazon MSK], Amazon AppFlow).|リアルタイムとバッチの分析パイプラインを設計する
1.5.3|Select appropriate database services based on workload requirements such as access patterns, consistency needs, and scalability (for example, Amazon RDS, Amazon Aurora, Amazon DynamoDB, Amazon Redshift).|アクセスパターン・一貫性・スケーラビリティの要件から、データベースを選ぶ
1.5.4|Design database scaling solutions to provide high availability (for example, by using read replicas, Amazon Aurora Global Database, Amazon DynamoDB global tables, Amazon RDS Multi-AZ deployments).|高可用性を備えた、データベースのスケーリングを設計する
1.5.5|Design storage architectures based on access patterns and performance requirements (for example, by using Amazon S3, Amazon EBS, Amazon EFS, Amazon FSx).|アクセスパターンと性能の要件から、ストレージを設計する
1.5.6|Design data caching strategies to optimize performance (for example, by using ElastiCache, DynamoDB Accelerator [DAX]).|性能を高めるキャッシュの方法を設計する
1.5.7|Design data cataloging and cross-account data sharing patterns (for example, AWS Glue Data Catalog, Lake Formation, AWS Clean Rooms).|データのカタログ化と、アカウントをまたぐデータ共有のパターンを設計する
2.1.1|Implement identity federation by using standard protocols (for example, AWS IAM Identity Center, SAML 2.0, OpenID Connect, System for Cross-domain Identity Management [SCIM]).|標準のプロトコルを使い、ID フェデレーションを実装する
2.1.2|Design application authentication and authorization solutions (for example, by using Amazon Cognito user pools, identity pools, OAuth 2.0, Amazon EKS Pod Identity).|アプリケーションの認証と認可を設計する
2.1.3|Design least-privilege access controls such as cross-account access and temporary credentials (for example, by using IAM roles, IAM policies, permissions boundaries, external IDs, session policies, attribute-based access control [ABAC]).|クロスアカウントアクセスや一時的な認証情報など、最小権限のアクセス制御を設計する
2.1.4|Design data perimeter controls and external access validation solutions (for example, by using AWS Identity and Access Management Access Analyzer, VPC endpoint policies, AWS Verified Access).|データ境界の制御と、外部からのアクセスの検証を設計する
2.1.5|Design workload identities for hybrid and multi-cloud environments (for example, by using IAM Roles Anywhere).|ハイブリッドとマルチクラウドの、ワークロードの ID を設計する
2.2.1|Implement encryption at rest by using customer managed keys and automatic key rotation (for example, by using AWS KMS).|カスタマーマネージドキーと自動ローテーションで、保管中の暗号化を実装する
2.2.2|Implement encryption in transit by using certificate management (for example, TLS 1.3, AWS Certificate Manager [ACM], AWS Private CA).|証明書の管理を使い、転送中の暗号化を実装する
2.2.3|Implement dedicated hardware security modules to comply with regulations (for example, AWS CloudHSM).|規制に従うため、専用のハードウェアセキュリティモジュールを実装する
2.2.4|Design post-quantum cryptography strategies (for example, by using AWS KMS with Module-Lattice Digital Signature Algorithm [ML-DSA], Module-Lattice-Based Key-Encapsulation Mechanism [ML-KEM]).|耐量子暗号の方法を設計する
2.3.1|Design organizational structures that include features such as guardrails, landing zones, and automated account provisioning (for example, by using AWS Organizations, OUs, AWS Control Tower, AWS Control Tower Account Factory).|ガードレール・ランディングゾーン・アカウントの自動作成を含む、組織の構造を設計する
2.3.2|Implement centralized logging and configuration management solutions, including solutions for AI model invocations and responses (for example, by using AWS CloudTrail organization trails, AWS Config aggregation, AWS GuardDuty, Amazon Security Lake, AWS Security Hub, Amazon CloudWatch Logs).|AI モデルの呼び出しと応答も含め、ログと構成管理を集約する
2.3.3|Configure cross-account resource sharing (for example, AWS Resource Access Manager [AWS RAM], AWS Transit Gateway).|アカウント間のリソース共有を設定する
2.3.4|Design policy enforcement by using SCPs and RCPs.|SCP と RCP を使い、ポリシーの適用を設計する
2.3.5|Implement automated compliance monitoring (for example, by using AWS Config rules, AWS Security Hub CSPM).|コンプライアンスの監視を自動化する
2.3.6|Configure automated vulnerability scanning and patch management (for example, by using Amazon Inspector, AWS Systems Manager Patch Manager).|脆弱性のスキャンとパッチの管理を自動化する
2.4.1|Design architectures to meet data protection requirements (for example, by implementing encryption, access controls, audit logging).|暗号化・アクセス制御・監査ログで、データ保護の要件を満たす設計をする
2.4.2|Design solutions to meet regulatory requirements such as data sovereignty controls.|データ主権の制御など、規制の要件を満たす設計をする
2.4.3|Implement audit trail management for regulated workloads, including for AI services.|AI サービスも含め、規制の対象のワークロードの監査証跡を管理する
2.4.4|Design data residency controls such as AWS Region-specific deployments and transfer restrictions.|特定のリージョンへの配置と転送の制限で、データの保管場所を制御する
2.4.5|Implement compliance evidence collection and reporting solutions (for example, by using AWS Artifact).|コンプライアンスの証拠の収集と報告を実装する
2.4.6|Implement risk assessment solutions for cloud architectures such as threat modeling and mitigation strategies.|脅威モデリングと緩和策など、クラウドのリスク評価を実装する
2.5.1|Implement content filtering and compliance controls for generative AI services (for example, by using Amazon Bedrock Guardrails).|生成 AI のコンテンツフィルタリングと、コンプライアンスの制御を実装する
2.5.2|Implement access controls for generative and agentic AI applications (for example, by using Amazon Bedrock AgentCore Identity).|生成 AI とエージェントのアプリケーションに、アクセス制御を実装する
2.5.3|Design human oversight workflows that include approval mechanisms for AI operations (for example, by using AWS Step Functions).|AI の操作に承認のしくみを入れた、人による監督のワークフローを設計する
3.1.1|Select appropriate purchase options based on usage patterns, including commitment-based and capacity-based options (for example, provisioned capacity, Reserved Instances, AWS Savings Plans, Spot Instances, On-Demand Instances).|使い方に合わせて、契約や容量に基づくものを含む購入オプションを選ぶ
3.1.2|Design cost-optimized architectures to meet workload requirements (for example, by using Graviton-based instances, AWS Step Functions Standard Workflows or Express Workflows, AWS Lambda functions).|ワークロードの要件を満たし、コストを最適化したアーキテクチャを設計する
3.1.3|Implement rightsizing and scaling strategies based on performance metrics (for example, by using AWS Compute Optimizer, scheduled scaling, target tracking policies, AWS Fargate Spot).|性能の指標に基づき、適正なサイズとスケーリングを実装する
3.1.4|Optimize costs for AI/ML workloads by selecting the appropriate service tier, implementing batching strategies, and designing caching patterns (for example, by using Amazon Bedrock, Amazon SageMaker AI).|サービスティア・バッチ・キャッシュで、AI/ML のコストを最適化する
3.2.1|Design content delivery architectures, origin selection strategies, caching strategies, and failover patterns (for example, by using Amazon CloudFront, Amazon CloudFront Origin Shield).|コンテンツ配信・オリジンの選択・キャッシュ・フェイルオーバーを設計する
3.2.2|Optimize data transfer costs by using strategies such as private connectivity, Regional traffic patterns, and inter-Availability Zone/inter-Region strategies (for example, by using VPC endpoints, NAT gateways, Availability Zone-aware architectures).|プライベート接続や、AZ 間・リージョン間の通信の見直しで、データ転送のコストを最適化する
3.2.3|Configure cost-aware, multi-Region data replication (for example, by using Amazon S3 Cross-Region Replication, Amazon DynamoDB global tables).|コストを考慮した、マルチリージョンのデータレプリケーションを設定する
3.2.4|Design cost-effective network architectures (for example, by using AWS Transit Gateway data processing charges, AWS PrivateLink pricing models).|費用対効果の高いネットワークのアーキテクチャを設計する
3.2.5|Optimize data transfer costs for AI/ML workloads by using strategies such as cross-Region inference routing.|クロスリージョン推論などで、AI/ML のデータ転送のコストを最適化する
3.3.1|Design tagging strategies for cost allocation (for example, by using tags for business units, projects, and environments).|コスト配分のためのタグ付けの方法を設計する
3.3.2|Configure cost reporting and analytics solutions that use detailed billing data (for example, by using AWS Cost Explorer, AWS Cost and Usage Reports).|詳細な請求データを使う、コストの報告と分析を設定する
3.3.3|Implement policy-based tagging enforcement for cost allocation (for example, by using SCPs, AWS Config rules, tag policies).|コスト配分のためのタグ付けを、ポリシーで強制する
3.3.4|Implement chargeback and showback capabilities for cost allocation (for example, by using cost categories, split cost allocation, token usage monitoring for Amazon Bedrock).|コスト配分のためのチャージバックとショーバックを実装する
3.3.5|Configure cost monitoring and alerting solutions that include budget thresholds and anomaly detection (for example, by using AWS Budgets, AWS Cost Anomaly Detection).|予算のしきい値と異常検出を含む、コストの監視と通知を設定する
3.4.1|Implement intelligent storage tiering and lifecycle policies (for example, by using Amazon S3 Intelligent-Tiering, S3 Lifecycle policies, S3 Glacier storage classes, Amazon EFS lifecycle policies).|ストレージの階層化とライフサイクルポリシーを実装する
3.4.2|Optimize block storage costs by selecting appropriate volume types and provisioning appropriate input/output operations per second (IOPS) (for example, Amazon EBS gp3 volumes, EBS gp2 volumes, Provisioned IOPS).|ボリュームの種類と IOPS を適切に選び、ブロックストレージのコストを最適化する
3.4.3|Optimize database costs by selecting appropriate capacity modes and reserved capacity (for example, DynamoDB capacity modes, Amazon RDS reserved DB instances, Amazon Aurora serverless, Aurora I/O-Optimized, Database Savings Plans).|容量モードと予約を適切に選び、データベースのコストを最適化する
3.4.4|Implement backup and disaster recovery mechanisms that use cost-optimized retention policies (for example, by using AWS Backup, Amazon Data Lifecycle Manager).|コストを最適化した保持ポリシーで、バックアップと災害対策を実装する
3.4.5|Design cost-effective observability solutions that include features such as log filtering, metric aggregation, and retention optimization.|ログの絞り込み・指標の集約・保持期間の最適化で、費用対効果の高いオブザーバビリティを設計する
4.1.1|Design discovery and portfolio assessment solutions to map dependencies and plan migration waves.|依存関係を調べて移行のウェーブを計画する、検出とポートフォリオ評価を設計する
4.1.2|Implement rehosting strategies (for example, by using AWS Transform MGN [previously known as AWS Application Migration Service], AWS Transform).|リホストの方法を実装する
4.1.3|Design database and data migration strategies (for example, by using AWS Database Migration Service, AWS DataSync).|データベースとデータの移行の方法を設計する
4.1.4|Design replatforming strategies that use managed services to reduce operational overhead (for example, Amazon RDS, Amazon Aurora, Amazon ECS, AWS Lambda).|マネージドサービスで運用の負担を減らす、リプラットフォームの方法を設計する
4.1.5|Implement refactor strategies such as microservices decomposition, serverless adoption, and incremental modernization patterns (for example, strangler fig pattern).|マイクロサービスへの分割・サーバーレス・段階的なモダナイズなど、リファクタリングの方法を実装する
4.1.6|Modernize legacy workloads, including mainframes, applications, and databases.|メインフレーム・アプリケーション・データベースなど、既存のワークロードをモダナイズする
4.2.1|Design disaster recovery solutions to meet business requirements (for example, RTO, RPO, costs).|RTO・RPO・コストなどの要件を満たす、災害対策を設計する
4.2.2|Configure continuous replication to recover quickly from incidents (for example, by using AWS Elastic Disaster Recovery).|継続的なレプリケーションを設定し、障害からすばやく復旧する
4.2.3|Establish disaster recovery assessment and recovery procedures (for example, by using AWS Resilience Hub, AWS Systems Manager runbooks).|災害対策の評価と復旧の手順を確立する
4.2.4|Implement multi-Region disaster recovery solutions that include features such as data replication and failover (for example, by using Amazon Route 53 health checks, AWS Global Accelerator, Amazon Application Recovery Controller).|データのレプリケーションとフェイルオーバーを含む、マルチリージョンの災害対策を実装する
4.2.5|Establish disaster recovery testing and validation procedures (for example, by using AWS Resilience Hub).|災害対策のテストと検証の手順を確立する
4.2.6|Implement multi-cluster container strategies to provide high availability and disaster recovery (for example, by using Amazon EKS, Amazon ECS).|高可用性と災害対策のため、複数クラスターのコンテナの構成を実装する
4.3.1|Configure centralized backup governance and cross-account backup policies (for example, by using AWS Backup).|バックアップの一元的な統制と、クロスアカウントのバックアップポリシーを設定する
4.3.2|Design failover tests and measure recovery times (for example, by using AWS Fault Injection Service, Amazon Route 53 health checks).|フェイルオーバーのテストを設計し、復旧時間を測る
4.3.3|Design technically resilient architectures that have features such as redundancy, fault tolerance, and self-healing capabilities.|冗長性・耐障害性・自己修復を備えた、回復力のあるアーキテクチャを設計する
4.3.4|Protect data against ransomware and accidental deletion (for example, by using Amazon S3 Object Lock, Amazon EBS snapshot lock, AWS Backup Vault Lock).|ランサムウェアと誤った削除から、データを保護する
4.3.5|Implement chaos engineering with controlled failure scenarios (for example, by using AWS Fault Injection Service experiment templates, steady-state hypotheses).|制御された障害のシナリオで、カオスエンジニアリングを実装する
5.1.1|Implement infrastructure as code by using declarative and imperative approaches (for example, AWS CloudFormation, AWS CDK).|宣言型と命令型の方法で、Infrastructure as Code を実装する
5.1.2|Design policy as code to perform proactive validation, enforcement, and drift remediation (for example, by using AWS CloudFormation Hooks, AWS CDK aspects, AWS Config rules, SCPs).|事前の検証・強制・ドリフトの修復を行う、Policy as Code を設計する
5.1.3|Manage secrets in infrastructure code (for example, by using AWS Secrets Manager, AWS Systems Manager Parameter Store).|インフラストラクチャのコードで、シークレットを管理する
5.1.4|Design multi-account and multi-Region infrastructure deployments (for example, by using CloudFormation StackSets).|複数アカウント・複数リージョンへのインフラストラクチャのデプロイを設計する
5.2.1|Design CI/CD solutions to orchestrate automated build and deployment pipelines (for example, by using AWS CodePipeline, AWS CodeBuild, AWS CodeDeploy, AWS CodeCommit).|自動のビルドとデプロイのパイプラインをまとめる、CI/CD を設計する
5.2.2|Implement security scanning in pipelines to assess vulnerabilities and sign artifacts (for example, by using Amazon Inspector, Amazon ECR image scanning).|パイプラインに、脆弱性を調べるスキャンと成果物の署名を実装する
5.2.3|Configure multi-account and multi-Region deployment pipelines that include features such as role delegation and artifact promotion (for example, by using CodePipeline cross-account deployments).|ロールの委任と成果物の昇格を含む、複数アカウント・複数リージョンのパイプラインを設定する
5.2.4|Evaluate AI/ML applications and validate outputs (for example, by using Amazon Bedrock Evaluations).|AI/ML のアプリケーションを評価し、出力を検証する
5.2.5|Implement deployment strategies that provide rollback capabilities (for example, blue/green, canary, rolling deployments).|ロールバックできるデプロイの方法を実装する
5.3.1|Implement observability by collecting metrics, logs, and distributed tracing by using standardized instrumentation (for example, by using Amazon CloudWatch, AWS X-Ray, AWS Distro for OpenTelemetry).|標準の計装で指標・ログ・分散トレースを集め、オブザーバビリティを実装する
5.3.2|Implement monitoring for containerized applications (for example, by using Amazon ECS, Amazon EKS with Container Insights).|コンテナのアプリケーションの監視を実装する
5.3.3|Implement multi-account log aggregation with cross-account subscriptions and centralized archives (for example, by using Amazon CloudWatch Logs subscriptions, Amazon S3 archival storage tiers).|クロスアカウントのサブスクリプションと集約したアーカイブで、複数アカウントのログを集める
5.3.4|Configure alerting solutions (for example, by using CloudWatch alarms, Amazon SNS, AWS Systems Manager).|通知のしくみを設定する
5.3.5|Monitor metrics for AI/ML workloads, including model performance, AI agent performance, inference latency, and model drift.|モデルとエージェントの性能・推論の遅延・モデルドリフトなど、AI/ML の指標を監視する
5.3.6|Design monitoring solutions for the user experience by using strategies such as synthetic transactions and real user monitoring (for example, by using Amazon CloudWatch Synthetics, Amazon CloudWatch RUM).|合成トランザクションとリアルユーザーモニタリングで、利用者の体験の監視を設計する
5.3.7|Design service-level objectives (SLOs) that have measurable indicators and alerts (for example, by using CloudWatch, CloudWatch Application Signals).|測定できる指標とアラートを持つ、サービスレベル目標（SLO）を設計する
5.4.1|Implement health monitoring, capacity planning, and operational responses (for example, by using CloudWatch alarms, Amazon EventBridge, AWS Systems Manager, Service Quotas).|正常性の監視・容量計画・運用の対応を実装する
5.4.2|Configure controlled remediation solutions that have safety constraints (for example, circuit breakers, rate limits, bulkhead patterns, retry patterns with exponential backoff).|安全の制約を持つ、制御された修復のしくみを設定する
5.4.3|Configure auto scaling policies that are based on metrics and scheduled scaling policies (for example, target tracking scaling, predictive scaling for Auto Scaling groups).|指標に基づくスケーリングと、スケジュールに基づくスケーリングのポリシーを設定する
5.4.4|Design automated failure recovery solutions that use health checks and replacement strategies (for example, by using Auto Scaling health checks, Amazon ECS task replacement, AWS Lambda retry policies).|ヘルスチェックと置き換えで、障害からの自動の復旧を設計する
5.4.5|Configure automated runbooks and incident response procedures for operational tasks such as patching, remediation, and scaling.|パッチ・修復・スケーリングなどの運用の作業に、自動の Runbook とインシデント対応の手順を設定する
'''
