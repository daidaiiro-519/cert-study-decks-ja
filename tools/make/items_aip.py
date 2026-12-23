# -*- coding: utf-8 -*-
"""AIP-C01 の試験ガイドの項目（原文と日本語の要点）。1 行 = 番号|原文|日本語。原文の「for example」の例は省き、例のサービスは各ケースで扱う。"""
ITEMS = '''
1.1.1|Create comprehensive architectural designs that align with specific business needs and technical constraints|ビジネスニーズと技術的制約に沿った、包括的なアーキテクチャ設計を作成する（統合パターンなど）
1.1.2|Develop technical proof-of-concept implementations to validate feasibility, performance characteristics, and business value|概念実証（PoC）の技術的実装を開発し、実現可能性・パフォーマンス特性・ビジネス価値を検証する
1.1.3|Create standardized technical components to ensure consistent implementation across multiple deployment scenarios|標準化された技術コンポーネントを作成し、複数のデプロイシナリオで一貫した実装を確保する
1.2.1|Assess and choose FMs to ensure optimal alignment with specific business use cases and technical requirements|基盤モデルを評価し、ビジネスユースケースと技術要件に最適なモデルを選定する（ベンチマークなど）
1.2.2|Create flexible architecture patterns to enable dynamic model selection and provider switching without requiring code modifications|コードを変更せずに、モデルやプロバイダーを動的に切り替えられるアーキテクチャパターンを作成する
1.2.3|Design resilient AI systems to ensure continuous operation during service disruptions|サービスの中断中も継続的に運用できる、レジリエントな AI システムを設計する
1.2.4|Implement FM customization deployment and lifecycle management|カスタマイズした基盤モデルのデプロイとライフサイクル管理を実装する（LoRA など）
1.3.1|Create comprehensive data validation workflows to ensure data meets quality standards for FM consumption|基盤モデルで使用するデータが品質基準を満たすように、包括的なデータ検証ワークフローを作成する
1.3.2|Create data processing workflows to handle complex data types including text, image, audio, and tabular data|テキスト・画像・音声・表形式データなど、複雑なデータタイプを処理するワークフローを作成する
1.3.3|Format input data for FM inference according to model-specific requirements|モデル固有の要件に従って、基盤モデルの推論用の入力データをフォーマットする（JSON など）
1.3.4|Enhance input data quality to improve FM response quality and consistency|入力データの品質を高めて、基盤モデルの応答の品質と一貫性を向上させる
1.4.1|Create advanced vector database architectures specifically for FM augmentation|基盤モデルの拡張（RAG）に特化した、高度なベクトルデータベースアーキテクチャを作成する
1.4.2|Develop comprehensive metadata frameworks to improve search precision and context awareness|包括的なメタデータフレームワークを開発し、検索の適合率とコンテキスト認識を向上させる
1.4.3|Implement high-performance vector database architectures to optimize semantic search performance at scale|高性能なベクトルデータベースアーキテクチャを実装し、大規模なセマンティック検索を最適化する
1.4.4|Use AWS services to create integration components to connect with resources|AWS のサービスを使用して、文書管理システムや社内 Wiki に接続する統合コンポーネントを作成する
1.4.5|Design and deploy data maintenance systems to ensure that vector stores contain current and accurate information|ベクトルストアの情報を最新かつ正確に保つデータメンテナンスシステムを設計してデプロイする
1.5.1|Develop effective document segmentation approaches to optimize retrieval performance|ドキュメントのセグメンテーション（チャンキング）手法を開発し、検索パフォーマンスを最適化する
1.5.2|Select and configure optimal embedding solutions to create efficient vector representations for semantic search|最適な埋め込みモデルを選択して設定し、セマンティック検索用の効率的なベクトル表現を作成する
1.5.3|Deploy and configure vector search solutions to enable semantic search capabilities|ベクトル検索ソリューションをデプロイして設定し、セマンティック検索機能を有効にする
1.5.4|Create advanced search architectures to improve the relevance and accuracy of retrieved information|高度な検索アーキテクチャを作成し、検索結果の関連性と正確さを向上させる（ハイブリッド検索など）
1.5.5|Develop sophisticated query handling systems to improve the retrieval effectiveness and result quality|高度なクエリ処理システムを開発し、検索の有効性と結果の品質を向上させる（クエリ拡張など）
1.5.6|Create consistent access mechanisms to enable seamless integration with FMs|検索への一貫したアクセスメカニズムを作成し、基盤モデルとシームレスに統合する（MCP など）
1.6.1|Create effective model instruction frameworks to control FM behavior and outputs|効果的なモデル指示フレームワークを作成し、基盤モデルの挙動と出力を制御する（ロールの定義など）
1.6.2|Build interactive AI systems to maintain context and improve user interactions with FMs|対話型の AI システムを構築し、コンテキストを維持してユーザーインタラクションを改善する
1.6.3|Implement comprehensive prompt management and governance systems|プロンプトの管理とガバナンスのシステムを実装する（Amazon Bedrock Prompt Management など）
1.6.4|Develop quality assurance systems to ensure prompt effectiveness and reliability for FMs|プロンプトの有効性と信頼性を確保する品質保証システムを開発する（回帰テストなど）
1.6.5|Enhance FM performance to refine prompts iteratively and improve response quality beyond basic prompting techniques|基本的なプロンプト手法を超えてプロンプトを繰り返し改良し、基盤モデルの応答品質を向上させる
1.6.6|Design complex prompt systems to handle sophisticated tasks with FMs|基盤モデルで高度なタスクを処理する、複雑なプロンプトシステムを設計する（プロンプトチェーンなど）
2.1.1|Develop intelligent autonomous systems with appropriate memory and state management capabilities|適切なメモリとステート管理機能を備えた自律システムを開発する（Strands Agents など）
2.1.2|Create advanced problem-solving systems to give FMs the ability to break down and solve complex problems|基盤モデルが複雑な問題を分解して解決できるように、問題解決システムを作成する（ReAct など）
2.1.3|Develop safeguarded AI workflows to ensure controlled FM behavior|停止条件やタイムアウトなどで保護された AI ワークフローを開発し、基盤モデルの挙動を制御する
2.1.4|Create sophisticated model coordination systems to optimize performance across multiple capabilities|複数の機能にわたってパフォーマンスを最適化するモデル連携システムを作成する（アンサンブルなど）
2.1.5|Develop collaborative AI systems to enhance FM capabilities with human expertise|人間の専門知識を活用して基盤モデルの機能を強化する、協働型の AI システムを開発する
2.1.6|Implement intelligent tool integrations to extend FM capabilities and to ensure reliable tool operations|基盤モデルの機能を拡張し、ツールの動作の信頼性を確保するインテリジェントなツール統合を実装する
2.1.7|Develop model extension frameworks to enhance FM capabilities|基盤モデルの機能を強化するモデル拡張フレームワークを開発する（MCP サーバーなど）
2.2.1|Deploy FMs based on specific application needs and performance requirements|アプリケーションのニーズとパフォーマンス要件に基づいて、基盤モデルをデプロイする
2.2.2|Deploy FM solutions by addressing unique challenges of large language models (LLMs) that differ from traditional ML deployments|従来の ML とは異なる大規模言語モデル（LLM）固有の課題に対処して、基盤モデルをデプロイする
2.2.3|Develop optimized FM deployment approaches to balance performance and resource requirements|パフォーマンスとリソース要件のバランスを取る、最適化された基盤モデルのデプロイ手法を策定する
2.3.1|Create enterprise connectivity solutions to seamlessly incorporate FM capabilities into existing enterprise environments|基盤モデルの機能を既存のエンタープライズ環境にシームレスに組み込む接続ソリューションを作成する
2.3.2|Develop integrated AI capabilities to enhance existing applications with GenAI functionality|既存のアプリケーションを生成 AI の機能で強化する、統合された AI 機能を開発する
2.3.3|Create secure access frameworks to ensure appropriate security controls|適切なセキュリティコントロールを確保する、安全なアクセスフレームワークを作成する（RBAC など）
2.3.4|Develop cross-environment AI solutions to ensure data compliance across jurisdictions while enabling FM access|管轄区域をまたぐデータコンプライアンスを確保する、環境横断型の AI ソリューションを開発する
2.3.5|Implement CI/CD pipelines and GenAI gateway architectures|CI/CD パイプラインと生成 AI ゲートウェイのアーキテクチャを実装する（AWS CodePipeline など）
2.4.1|Create flexible model interaction systems|柔軟なモデルインタラクションシステムを作成する（同期リクエスト、非同期処理など）
2.4.2|Develop real-time AI interaction systems to provide immediate feedback from FM|基盤モデルからの即時フィードバックを提供するリアルタイム AI インタラクションシステムを開発する
2.4.3|Create resilient FM systems to ensure reliable operations|信頼性の高い運用を確保する、レジリエントな基盤モデルシステムを作成する（フォールバックなど）
2.4.4|Develop intelligent model routing systems to optimize model selection|モデル選択を最適化する、インテリジェントなモデルルーティングシステムを開発する
2.5.1|Create FM API interfaces to address the specific requirements of GenAI workloads|生成 AI ワークロード固有の要件に対応する、基盤モデルの API インターフェイスを作成する
2.5.2|Develop accessible AI interfaces to accelerate adoption and integration of FMs|基盤モデルの採用と統合を促進する、利用しやすい AI インターフェイスを開発する（OpenAPI など）
2.5.3|Create business system enhancements|ビジネスシステムの機能を強化する（CRM、ドキュメント処理、Bedrock Data Automation など）
2.5.4|Enhance developer productivity to accelerate development workflows for GenAI applications|デベロッパーの生産性を高めて、生成 AI アプリケーションの開発ワークフローを加速させる
2.5.5|Develop advanced GenAI applications to implement sophisticated AI capabilities|高度な AI 機能を実装した生成 AI アプリケーションを開発する（エージェント設計パターンなど）
2.5.6|Improve troubleshooting efficiency for FM applications|生成 AI アプリケーションのトラブルシューティングを効率化する（CloudWatch Logs Insights など）
3.1.1|Develop comprehensive content safety systems to protect against harmful user inputs to FMs|有害なユーザー入力を防ぐコンテンツ安全システムを開発する（Amazon Bedrock ガードレールなど）
3.1.2|Create content safety frameworks to prevent harmful outputs|有害な出力を防ぐコンテンツ安全フレームワークを作成する（Amazon Bedrock ガードレールなど）
3.1.3|Develop accuracy verification systems to reduce hallucinations in FM responses|基盤モデルの応答のハルシネーションを低減する、正確さの検証システムを開発する（信頼度スコアなど）
3.1.4|Create defense-in-depth safety systems to provide comprehensive protection against FM misuse|基盤モデルの誤用や悪用を包括的に防ぐ、多層防御の安全システムを作成する（前処理フィルターなど）
3.1.5|Implement advanced threat detection to protect against adversarial inputs and security vulnerabilities|プロンプトインジェクションなどの敵対的な入力や脆弱性から保護する、高度な脅威検出を実装する
3.2.1|Develop protected AI environments to ensure comprehensive security for FM deployments|基盤モデルのデプロイで包括的なセキュリティを確保する、保護された AI 環境を構築する
3.2.2|Develop privacy-preserving systems to protect sensitive information during FM interactions|基盤モデルとのインタラクション中に機密情報を保護するプライバシー保護システムを開発する
3.2.3|Create privacy-focused AI systems to protect user privacy while maintaining FM utility and effectiveness|基盤モデルの有用性と有効性を維持しつつ、ユーザーのプライバシーを保護する AI システムを作成する
3.3.1|Develop compliance frameworks to ensure regulatory compliance for FM deployments|基盤モデルのデプロイで規制への準拠を確保するコンプライアンスフレームワークを開発する
3.3.2|Implement data source tracking to maintain traceability in GenAI applications|生成 AI アプリケーションのトレーサビリティを維持するために、データソースの追跡を実装する
3.3.3|Create organizational governance systems to ensure consistent oversight of FM implementations|基盤モデルの実装を一貫して監督するために、組織のガバナンスシステムを構築する
3.3.4|Implement continuous monitoring and advanced governance controls to support safety audits and regulatory readiness|安全監査と規制対応に備えて、継続的なモニタリングと高度なガバナンスコントロールを実装する
3.4.1|Develop transparent AI systems in FM outputs|基盤モデルの出力の透明性が高い AI システムを開発する（出典の提示、推論トレースなど）
3.4.2|Apply fairness evaluations to ensure unbiased FM outputs|バイアスのない出力を確保するために、基盤モデルに公平性評価を適用する（A/B テストなど）
3.4.3|Develop policy-compliant AI systems to ensure adherence to responsible AI practices|責任ある AI のプラクティスを遵守する、ポリシー準拠の AI システムを開発する（モデルカードなど）
4.1.1|Develop token efficiency systems to reduce FM costs while maintaining effectiveness|有効性を維持しながら基盤モデルのコストを削減するトークン効率化システムを開発する
4.1.2|Create cost-effective model selection frameworks|コスト効率の高いモデル選択フレームワークを作成する（クエリの複雑さに基づくモデルの階層化など）
4.1.3|Develop high-performance FM systems to maximize resource utilization and throughput|リソース使用率とスループットを最大化する、高性能な基盤モデルシステムを開発する（バッチ処理など）
4.1.4|Create intelligent caching systems to reduce costs and improve response times|コストを削減して応答時間を改善するキャッシュシステムを作成する（セマンティックキャッシュなど）
4.2.1|Create responsive AI systems to address latency-cost tradeoffs and improve the user experience|レイテンシーとコストのトレードオフに対処し、応答性とユーザー体験に優れた AI システムを作成する
4.2.2|Enhance retrieval performance to improve the relevance and speed of retrieved information|検索パフォーマンスを強化し、検索結果の関連性と検索速度を向上させる（インデックス最適化など）
4.2.3|Implement FM throughput optimization to address the specific throughput challenges of GenAI workloads|生成 AI ワークロード固有の課題に対処する、基盤モデルのスループット最適化を実装する
4.2.4|Enhance FM performance to achieve optimal results for specific GenAI use cases|ユースケースに最適な結果を得るために、基盤モデルのパフォーマンスを強化する（温度、top-p など）
4.2.5|Create efficient resource allocation systems specifically for FM workloads|基盤モデルのワークロードに特化した、効率的なリソース割り当てシステムを作成する（容量計画など）
4.2.6|Optimize FM system performance for GenAI workflows|生成 AI ワークフロー向けに、基盤モデルシステムのパフォーマンスを最適化する
4.3.1|Create holistic observability systems to provide complete visibility into FM application performance|生成 AI アプリケーション全体のパフォーマンスを可視化するオブザーバビリティシステムを作成する
4.3.2|Implement comprehensive GenAI monitoring systems to proactively identify issues and evaluate key performance indicators|問題をプロアクティブに特定して KPI を評価する、包括的な生成 AI モニタリングシステムを実装する
4.3.3|Develop integrated observability solutions to provide actionable insights for FM applications|実用的なインサイトを提供する、生成 AI アプリケーションの統合オブザーバビリティを構築する
4.3.4|Create tool performance frameworks to ensure optimal tool operation and utilization for FMs|基盤モデルが使うツールの動作と利用を最適化する、ツールパフォーマンスフレームワークを作成する
4.3.5|Create vector store operational management systems to ensure optimal vector store operation and reliability|ベクトルストアの最適な運用と信頼性を確保する運用管理システムを作成する（データ品質の検証など）
4.3.6|Develop FM-specific troubleshooting frameworks to identify unique GenAI failure modes|生成 AI 固有の障害モードを特定する、基盤モデルのトラブルシューティングフレームワークを開発する
5.1.1|Develop comprehensive assessment frameworks to evaluate the quality and effectiveness of FM outputs|基盤モデルの出力の品質と有効性を評価する包括的なフレームワークを開発する（関連性、一貫性など）
5.1.2|Create systematic model evaluation systems to identify optimal configurations|最適な構成を特定する、体系的なモデル評価システムを作成する（A/B テスト、カナリアテストなど）
5.1.3|Develop user-centered evaluation mechanisms to continuously improve FM performance based on user experience|ユーザー体験に基づいて基盤モデルを継続的に改善する、ユーザー中心の評価メカニズムを開発する
5.1.4|Create systematic quality assurance processes to maintain consistent performance standards for FMs|基盤モデルの一貫したパフォーマンス基準を維持する品質保証プロセスを作成する（回帰テストなど）
5.1.5|Develop comprehensive assessment systems to ensure thorough evaluation from multiple perspectives|基盤モデルの出力を多角的に評価する包括的なシステムを開発する（RAG 評価、LLM-as-a-judge など）
5.1.6|Implement retrieval quality testing to evaluate and optimize information retrieval components|情報検索コンポーネントを評価・最適化する検索品質テストを実装する（関連性スコアリングなど）
5.1.7|Develop agent performance frameworks to ensure that agents perform tasks correctly and efficiently|エージェントがタスクを正確かつ効率的に実行するための、パフォーマンス評価フレームワークを開発する
5.1.8|Create comprehensive reporting systems to communicate performance metrics and insights effectively to stakeholders|パフォーマンスメトリクスとインサイトをステークホルダーに効果的に伝えるレポートシステムを作成する
5.1.9|Create deployment validation systems to maintain reliability during FM updates|基盤モデルの更新中も信頼性を維持するデプロイ検証システムを作成する（自動品質チェックなど）
5.2.1|Resolve content handling issues to ensure that necessary information is processed completely|必要な情報が完全に処理されるように、コンテンツ処理の問題を解決する（コンテキストの切り捨てなど）
5.2.2|Diagnose and resolve FM integration issues to identify and fix API integration problems specific to GenAI services|基盤モデルの統合の問題を診断して解決し、生成 AI サービス固有の API 統合の問題を特定して修正する
5.2.3|Troubleshoot prompt engineering problems to improve FM response quality and consistency|プロンプトエンジニアリングの問題をトラブルシューティングし、応答の品質と一貫性を向上させる
5.2.4|Troubleshoot retrieval system issues to identify and resolve problems that affect information retrieval effectiveness|検索システムをトラブルシューティングし、情報検索の有効性に影響する問題を特定して解決する
5.2.5|Troubleshoot prompt maintenance issues to continuously improve the performance of FM interactions|プロンプト保守の問題をトラブルシューティングし、基盤モデルとのインタラクションを継続的に改善する
'''
