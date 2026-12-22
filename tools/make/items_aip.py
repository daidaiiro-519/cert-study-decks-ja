# -*- coding: utf-8 -*-
"""AIP-C01 の試験ガイドの項目（原文と日本語の要点）。1 行 = 番号|原文|日本語。原文の「for example」の例は省き、例のサービスは各ケースで扱う。"""
ITEMS = '''
1.1.1|Create comprehensive architectural designs that align with specific business needs and technical constraints|業務の目的と技術の制約に合う、全体の構成を設計する（モデル・統合・デプロイの方法）
1.1.2|Develop technical proof-of-concept implementations to validate feasibility, performance characteristics, and business value|本番の前に概念実証（PoC）を作り、実現性・性能・業務の価値を確かめる
1.1.3|Create standardized technical components to ensure consistent implementation across multiple deployment scenarios|標準の部品を作り、どの用途でも同じ作りにする（Well-Architected、Generative AI Lens）
1.2.1|Assess and choose FMs to ensure optimal alignment with specific business use cases and technical requirements|用途と要件に合う基盤モデルを、評価して選ぶ
1.2.2|Create flexible architecture patterns to enable dynamic model selection and provider switching without requiring code modifications|コードを変えずに、モデルや提供元を切り替えられる構成にする
1.2.3|Design resilient AI systems to ensure continuous operation during service disruptions|障害の間も動き続ける AI システムを設計する
1.2.4|Implement FM customization deployment and lifecycle management|カスタマイズしたモデルのデプロイと、ライフサイクルを管理する
1.3.1|Create comprehensive data validation workflows to ensure data meets quality standards for FM consumption|データが品質の基準を満たすかを、検証する流れを作る
1.3.2|Create data processing workflows to handle complex data types including text, image, audio, and tabular data|テキスト・画像・音声・表のデータを処理する流れを作る
1.3.3|Format input data for FM inference according to model-specific requirements|モデルの決まりに合わせて、入力の形を整える
1.3.4|Enhance input data quality to improve FM response quality and consistency|入力のデータの質を上げ、回答の質と安定を高める
1.4.1|Create advanced vector database architectures specifically for FM augmentation|基盤モデルを補うための、ベクトルデータベースの構成を作る
1.4.2|Develop comprehensive metadata frameworks to improve search precision and context awareness|メタデータの決まりを作り、検索の精度を上げる
1.4.3|Implement high-performance vector database architectures to optimize semantic search performance at scale|大規模でも速いベクトルデータベースの構成にする
1.4.4|Use AWS services to create integration components to connect with resources|文書管理・ナレッジベース・社内 Wiki などとつなぐ部品を作る
1.4.5|Design and deploy data maintenance systems to ensure that vector stores contain current and accurate information|ベクトルストアを、最新で正しい状態に保つしくみを作る
1.5.1|Develop effective document segmentation approaches to optimize retrieval performance|検索に合う、文書の分割（チャンク化）の方法を作る
1.5.2|Select and configure optimal embedding solutions to create efficient vector representations for semantic search|埋め込みモデルを選び、設定する
1.5.3|Deploy and configure vector search solutions to enable semantic search capabilities|ベクトル検索のしくみをデプロイし、設定する
1.5.4|Create advanced search architectures to improve the relevance and accuracy of retrieved information|ハイブリッド検索やリランクで、検索の関連性を上げる
1.5.5|Develop sophisticated query handling systems to improve the retrieval effectiveness and result quality|質問の拡張・分解・変換で、検索の結果をよくする
1.5.6|Create consistent access mechanisms to enable seamless integration with FMs|関数呼び出しや MCP で、検索をモデルから同じ形で使えるようにする
1.6.1|Create effective model instruction frameworks to control FM behavior and outputs|役割・方針・出力の形を決め、モデルの動きを制御する
1.6.2|Build interactive AI systems to maintain context and improve user interactions with FMs|会話の文脈を保ち、聞き返しなどで対話をよくする
1.6.3|Implement comprehensive prompt management and governance systems|プロンプトの管理・承認・記録のしくみを作る
1.6.4|Develop quality assurance systems to ensure prompt effectiveness and reliability for FMs|プロンプトの品質を、テストで保つ
1.6.5|Enhance FM performance to refine prompts iteratively and improve response quality beyond basic prompting techniques|構造化・出力の指定・思考の手順で、プロンプトをくり返し改善する
1.6.6|Design complex prompt systems to handle sophisticated tasks with FMs|複数のプロンプトをつなぎ、分岐や前後の処理を組み合わせる
2.1.1|Develop intelligent autonomous systems with appropriate memory and state management capabilities|記憶と状態を持つ、自律的なエージェントを作る
2.1.2|Create advanced problem-solving systems to give FMs the ability to break down and solve complex problems|ReAct や段階的な推論で、複雑な問題を分けて解かせる
2.1.3|Develop safeguarded AI workflows to ensure controlled FM behavior|停止の条件・時間切れ・権限の境界で、エージェントの動きを制御する
2.1.4|Create sophisticated model coordination systems to optimize performance across multiple capabilities|専門のモデルを組み合わせ、結果をまとめる
2.1.5|Develop collaborative AI systems to enhance FM capabilities with human expertise|人の確認・承認・フィードバックを組み込む
2.1.6|Implement intelligent tool integrations to extend FM capabilities and to ensure reliable tool operations|ツールの定義・引数の検証・エラー処理を行い、確実に動かす
2.1.7|Develop model extension frameworks to enhance FM capabilities|MCP サーバーを、用途に合う場所（Lambda・ECS など）で動かす
2.2.1|Deploy FMs based on specific application needs and performance requirements|用途と性能に合わせて、オンデマンド・プロビジョンド・SageMaker AI から選ぶ
2.2.2|Deploy FM solutions by addressing unique challenges of large language models (LLMs) that differ from traditional ML deployments|メモリ・GPU・トークンなど、LLM に特有の課題に合わせてデプロイする
2.2.3|Develop optimized FM deployment approaches to balance performance and resource requirements|小さいモデルの利用や段階的な呼び出しで、性能と資源の釣り合いを取る
2.3.1|Create enterprise connectivity solutions to seamlessly incorporate FM capabilities into existing enterprise environments|既存の社内システムと、API・イベント・データの同期でつなぐ
2.3.2|Develop integrated AI capabilities to enhance existing applications with GenAI functionality|既存のアプリケーションに、生成 AI の機能を組み込む
2.3.3|Create secure access frameworks to ensure appropriate security controls|ID フェデレーションとロールで、モデルとデータへのアクセスを制御する
2.3.4|Develop cross-environment AI solutions to ensure data compliance across jurisdictions while enabling FM access|データの所在の決まりを守りながら、モデルを使えるようにする
2.3.5|Implement CI/CD pipelines and GenAI gateway architectures|CI/CD と、生成 AI のゲートウェイを作る
2.4.1|Create flexible model interaction systems|同期・非同期の呼び出しと、要求の検証を使い分ける
2.4.2|Develop real-time AI interaction systems to provide immediate feedback from FM|ストリーミングで、回答をすぐに返し始める
2.4.3|Create resilient FM systems to ensure reliable operations|再試行・流量の制限・代替で、呼び出しを安定させる
2.4.4|Develop intelligent model routing systems to optimize model selection|内容や数値に応じて、モデルを振り分ける
2.5.1|Create FM API interfaces to address the specific requirements of GenAI workloads|ストリーミング・トークンの上限・時間切れに対応した API を作る
2.5.2|Develop accessible AI interfaces to accelerate adoption and integration of FMs|画面の部品・OpenAPI・ノーコードで、使いやすい入口を作る
2.5.3|Create business system enhancements|CRM や文書の処理などの業務システムを強化する
2.5.4|Enhance developer productivity to accelerate development workflows for GenAI applications|コードの生成・リファクタリング・テストで、開発の速さを上げる
2.5.5|Develop advanced GenAI applications to implement sophisticated AI capabilities|エージェントの設計パターンと、プロンプトの連鎖を組み合わせる
2.5.6|Improve troubleshooting efficiency for FM applications|ログとトレースで、生成 AI アプリの調査を速くする
3.1.1|Develop comprehensive content safety systems to protect against harmful user inputs to FMs|有害な入力から、モデルを守る
3.1.2|Create content safety frameworks to prevent harmful outputs|有害な出力を防ぐ
3.1.3|Develop accuracy verification systems to reduce hallucinations in FM responses|根拠の確認・信頼度・出力の形で、ハルシネーションを減らす
3.1.4|Create defense-in-depth safety systems to provide comprehensive protection against FM misuse|前処理・ガードレール・後処理・API の層で、守りを重ねる
3.1.5|Implement advanced threat detection to protect against adversarial inputs and security vulnerabilities|プロンプトインジェクションと脱獄を見つけ、攻撃のテストを自動で行う
3.2.1|Develop protected AI environments to ensure comprehensive security for FM deployments|ネットワークの分離・IAM・細かいデータのアクセス制御で、環境を守る
3.2.2|Develop privacy-preserving systems to protect sensitive information during FM interactions|個人情報の検出・出力の制御・保持の期間で、機密の情報を守る
3.2.3|Create privacy-focused AI systems to protect user privacy while maintaining FM utility and effectiveness|マスキングと匿名化で、役に立つ状態を保ちながらプライバシーを守る
3.3.1|Develop compliance frameworks to ensure regulatory compliance for FM deployments|モデルカード・データの系譜・判断の記録で、規制への対応を示す
3.3.2|Implement data source tracking to maintain traceability in GenAI applications|データの出どころを登録し、追えるようにする
3.3.3|Create organizational governance systems to ensure consistent oversight of FM implementations|組織の方針と規制に合う、統制のしくみを作る
3.3.4|Implement continuous monitoring and advanced governance controls to support safety audits and regulatory readiness|誤用・ドリフト・方針の違反を続けて監視し、対応を自動にする
3.4.1|Develop transparent AI systems in FM outputs|根拠・確かさ・推論の跡を、利用者に見せる
3.4.2|Apply fairness evaluations to ensure unbiased FM outputs|公平性を評価し、偏りのない出力にする
3.4.3|Develop policy-compliant AI systems to ensure adherence to responsible AI practices|方針に沿ったガードレール・モデルカード・自動の確認を行う
4.1.1|Develop token efficiency systems to reduce FM costs while maintaining effectiveness|トークンの見積もり・文脈の整理・出力の制限で、費用を減らす
4.1.2|Create cost-effective model selection frameworks|質問の難しさに合わせ、費用に見合うモデルを選ぶ
4.1.3|Develop high-performance FM systems to maximize resource utilization and throughput|バッチ・容量の計画・自動スケーリングで、資源を使い切る
4.1.4|Create intelligent caching systems to reduce costs and improve response times|プロンプトキャッシュ・意味でのキャッシュ・エッジで、呼び出しを減らす
4.2.1|Create responsive AI systems to address latency-cost tradeoffs and improve the user experience|事前の計算・低遅延のモデル・並列・ストリーミングで、応答を速くする
4.2.2|Enhance retrieval performance to improve the relevance and speed of retrieved information|索引・質問の前処理・ハイブリッド検索で、検索を速く正しくする
4.2.3|Implement FM throughput optimization to address the specific throughput challenges of GenAI workloads|トークンの処理・バッチ・同時の呼び出しを調整し、処理量を上げる
4.2.4|Enhance FM performance to achieve optimal results for specific GenAI use cases|温度・top-p などのパラメータを、用途に合わせて決める
4.2.5|Create efficient resource allocation systems specifically for FM workloads|トークンの量から容量を計画し、生成 AI の負荷に合わせて増減する
4.2.6|Optimize FM system performance for GenAI workflows|呼び出しの記録から遅い所を見つけ、全体の流れを速くする
4.3.1|Create holistic observability systems to provide complete visibility into FM application performance|性能・呼び出し・業務への影響を、まとめて見えるようにする
4.3.2|Implement comprehensive GenAI monitoring systems to proactively identify issues and evaluate key performance indicators|トークン・ハルシネーション・品質を監視し、異常に早く気付く
4.3.3|Develop integrated observability solutions to provide actionable insights for FM applications|運用・業務・監査の情報を、次の行動につながる形で見せる
4.3.4|Create tool performance frameworks to ensure optimal tool operation and utilization for FMs|ツールの呼び出しと、複数のエージェントの連携を監視する
4.3.5|Create vector store operational management systems to ensure optimal vector store operation and reliability|ベクトルストアの性能・索引・データの品質を管理する
4.3.6|Develop FM-specific troubleshooting frameworks to identify unique GenAI failure modes|生成 AI に特有の失敗を、正解データ・差分・推論の跡で見つける
5.1.1|Develop comprehensive assessment frameworks to evaluate the quality and effectiveness of FM outputs|関連性・正確さ・一貫性・流暢さで、出力を評価する
5.1.2|Create systematic model evaluation systems to identify optimal configurations|モデル評価・A/B テスト・カナリアで、最もよい設定を見つける
5.1.3|Develop user-centered evaluation mechanisms to continuously improve FM performance based on user experience|利用者の評価とアノテーションで、改善を続ける
5.1.4|Create systematic quality assurance processes to maintain consistent performance standards for FMs|継続の評価・回帰テスト・品質ゲートで、水準を保つ
5.1.5|Develop comprehensive assessment systems to ensure thorough evaluation from multiple perspectives|RAG の評価・LLM による採点・人の評価を組み合わせる
5.1.6|Implement retrieval quality testing to evaluate and optimize information retrieval components|検索の関連性・文脈の一致・速さをテストする
5.1.7|Develop agent performance frameworks to ensure that agents perform tasks correctly and efficiently|エージェントの完了率・ツールの使い方・推論の質を評価する
5.1.8|Create comprehensive reporting systems to communicate performance metrics and insights effectively to stakeholders|評価の結果を、関係者に伝わる形で報告する
5.1.9|Create deployment validation systems to maintain reliability during FM updates|モデルの更新のときに、模擬の操作と品質の確認で信頼性を保つ
5.2.1|Resolve content handling issues to ensure that necessary information is processed completely|文脈のあふれや切り捨てを調べ、必要な情報を最後まで処理させる
5.2.2|Diagnose and resolve FM integration issues to identify and fix API integration problems specific to GenAI services|モデルの API の統合の問題を、記録と検証で見つけて直す
5.2.3|Troubleshoot prompt engineering problems to improve FM response quality and consistency|プロンプトの問題を、テストと版の比較で直す
5.2.4|Troubleshoot retrieval system issues to identify and resolve problems that affect information retrieval effectiveness|埋め込み・分割・ドリフトなど、検索の問題を直す
5.2.5|Troubleshoot prompt maintenance issues to continuously improve the performance of FM interactions|テンプレートのテスト・スキーマの検証・トレースで、プロンプトを保守する
'''
