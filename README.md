# 資格対策スライドデッキ（非公式）

AWS 認定資格の試験対策として作った、1ファイルで開ける HTML のスライドデッキと、それを作り・検査するためのスクリプトです。ブラウザで HTML を開くだけで読めます（`?export` などの表示切り替えはデッキ内の案内を見てください）。

> **ご注意**
> - これは個人が作った**非公式**の学習資料です。Amazon Web Services（AWS）、Anthropic、そのほかの試験の実施団体とは関係がなく、それらが作成・確認・承認したものではありません。
> - デッキの説明は、架空の会社「**みなと商店**」のケース（物語）で組み立てています。登場する会社・人物・システムはすべて架空です。
> - 試験の範囲・配分・サービスの仕様は変わります。受験の前に、必ず公式の試験ガイドと AWS のドキュメントで確かめてください。
> - 各デッキの対応表には、範囲の確認のため、公式の試験ガイドのタスクと項目の文言（英語）を、出典を示して載せています。

## まとめてダウンロード

すべてのデッキを1つにまとめた zip があります：[dist/cert-study-decks-ja.zip](dist/cert-study-decks-ja.zip)（153本）。開いたページの「Download raw file」（↓のボタン）で保存し、展開して `index.html` を開いてください。

## デッキの一覧

`index.html` は、すべてのデッキを探せる索引です。サービス・やりたいこと・試験ガイドの項目・言葉から探し、該当するケース・確認問題のページへ直接飛べます。各デッキの右下の「目次・検索」からも、デッキの中のページと、同じサービスを扱うほかのデッキへ移れます。GitHub Pages を有効にすれば、ブラウザでそのまま読めます。

### AWS Certified Cloud Practitioner（CLF-C02）（7本）

| ファイル | 内容 |
|---|---|
| [decks/clf/clf-1.html](decks/clf/clf-1.html) | 分野1・クラウドのコンセプト（物語つき網羅版） |
| [decks/clf/clf-2.html](decks/clf/clf-2.html) | 分野2・セキュリティとコンプライアンス（物語つき網羅版） |
| [decks/clf/clf-3a.html](decks/clf/clf-3a.html) | 分野3 その1・デプロイとリージョン、EC2 とデータベース（物語つき網羅版） |
| [decks/clf/clf-3b.html](decks/clf/clf-3b.html) | 分野3 その2・ネットワークとストレージ（物語つき網羅版） |
| [decks/clf/clf-3c.html](decks/clf/clf-3c.html) | 分野3 その3・AI/ML・分析と、その他のサービス（物語つき網羅版） |
| [decks/clf/clf-4a.html](decks/clf/clf-4a.html) | 分野4 その1・料金モデルと請求・コスト管理（物語つき網羅版） |
| [decks/clf/clf-4b.html](decks/clf/clf-4b.html) | 分野4 その2・AWS の技術リソースとサポートオプション（物語つき網羅版） |

### AWS Certified AI Practitioner（AIF-C01）（6本）

| ファイル | 内容 |
|---|---|
| [decks/aif/aif-1.html](decks/aif/aif-1.html) | 分野1・AI と ML の基礎（物語つき網羅版） |
| [decks/aif/aif-2.html](decks/aif/aif-2.html) | 分野2・生成 AI の基礎（物語つき網羅版） |
| [decks/aif/aif-3a.html](decks/aif/aif-3a.html) | 分野3 前半・基盤モデルの応用：RAG とプロンプトエンジニアリング（物語つき網羅版） |
| [decks/aif/aif-3b.html](decks/aif/aif-3b.html) | 分野3 後半・基盤モデルのファインチューニングと評価（物語つき網羅版） |
| [decks/aif/aif-4.html](decks/aif/aif-4.html) | 分野4・責任ある AI（物語つき網羅版） |
| [decks/aif/aif-5.html](decks/aif/aif-5.html) | 分野5・セキュリティ・コンプライアンス・ガバナンス（物語つき網羅版） |

### AWS Certified Solutions Architect – Associate（SAA-C03）（4本）

| ファイル | 内容 |
|---|---|
| [decks/saa/saa-1.html](decks/saa/saa-1.html) | ドメイン1・セキュアなアーキテクチャの設計（物語つき網羅版） |
| [decks/saa/saa-2.html](decks/saa/saa-2.html) | ドメイン2・弾力性のある設計：疎結合と高可用性（物語つき網羅版） |
| [decks/saa/saa-3.html](decks/saa/saa-3.html) | ドメイン3・高パフォーマンスなアーキテクチャの設計（物語つき網羅版） |
| [decks/saa/saa-4.html](decks/saa/saa-4.html) | ドメイン4・コストを最適化したアーキテクチャの設計（物語つき網羅版） |

### AWS Certified Developer – Associate（DVA-C03）（12本）

| ファイル | 内容 |
|---|---|
| [decks/dva/dva-1a.html](decks/dva/dva-1a.html) | 分野1 その1・AWS で動くアプリのコードの開発（物語つき網羅版） |
| [decks/dva/dva-1b.html](decks/dva/dva-1b.html) | 分野1 その2・Lambda 関数の設定とエラー処理（物語つき網羅版） |
| [decks/dva/dva-1c.html](decks/dva/dva-1c.html) | 分野1 その3・開発で使うデータストア（物語つき網羅版） |
| [decks/dva/dva-2a.html](decks/dva/dva-2a.html) | 分野2 その1・アプリと AWS の認証と認可（物語つき網羅版） |
| [decks/dva/dva-2b.html](decks/dva/dva-2b.html) | 分野2 その2・暗号化と機密データの管理（物語つき網羅版） |
| [decks/dva/dva-2c.html](decks/dva/dva-2c.html) | 分野2 その3・AI サービスのセキュリティ（物語つき網羅版） |
| [decks/dva/dva-3a.html](decks/dva/dva-3a.html) | 分野3 その1・デプロイする成果物の準備（物語つき網羅版） |
| [decks/dva/dva-3b.html](decks/dva/dva-3b.html) | 分野3 その2・アプリケーションのテストの自動化（物語つき網羅版） |
| [decks/dva/dva-3c.html](decks/dva/dva-3c.html) | 分野3 その3・CI/CD によるコードのデプロイ（物語つき網羅版） |
| [decks/dva/dva-4a.html](decks/dva/dva-4a.html) | 分野4 その1・ログとトレースによる根本原因の分析（物語つき網羅版） |
| [decks/dva/dva-4b.html](decks/dva/dva-4b.html) | 分野4 その2・ログ記録とモニタリング（物語つき網羅版） |
| [decks/dva/dva-4c.html](decks/dva/dva-4c.html) | 分野4 その3・アプリケーションの最適化：同時実行・メモリ・キャッシュ（物語つき網羅版） |

### AWS Certified CloudOps Engineer – Associate（SOA-C03）（13本）

| ファイル | 内容 |
|---|---|
| [decks/soa/soa-1a.html](decks/soa/soa-1a.html) | 分野1 その1・メトリクスとアラームの実装（物語つき網羅版） |
| [decks/soa/soa-1b.html](decks/soa/soa-1b.html) | 分野1 その2・問題の特定と修復の自動化（物語つき網羅版） |
| [decks/soa/soa-1c.html](decks/soa/soa-1c.html) | 分野1 その3・パフォーマンスの最適化（物語つき網羅版） |
| [decks/soa/soa-2a.html](decks/soa/soa-2a.html) | 分野2 その1・スケーラビリティと伸縮性の実装（物語つき網羅版） |
| [decks/soa/soa-2b.html](decks/soa/soa-2b.html) | 分野2 その2・高可用性と回復力：ヘルスチェックと Multi-AZ（物語つき網羅版） |
| [decks/soa/soa-2c.html](decks/soa/soa-2c.html) | 分野2 その3・バックアップと復元の戦略（物語つき網羅版） |
| [decks/soa/soa-3a.html](decks/soa/soa-3a.html) | 分野3 その1・リソースのプロビジョニングと維持（物語つき網羅版） |
| [decks/soa/soa-3b.html](decks/soa/soa-3b.html) | 分野3 その2・既存リソースの管理の自動化（物語つき網羅版） |
| [decks/soa/soa-4a.html](decks/soa/soa-4a.html) | 分野4 その1・セキュリティとポリシー：IAM・SCP・AWS Config（物語つき網羅版） |
| [decks/soa/soa-4b.html](decks/soa/soa-4b.html) | 分野4 その2・データとインフラの保護：暗号化と検出結果の修復（物語つき網羅版） |
| [decks/soa/soa-5a.html](decks/soa/soa-5a.html) | 分野5 その1・ネットワークの機能と接続：VPC・PrivateLink・WAF（物語つき網羅版） |
| [decks/soa/soa-5b.html](decks/soa/soa-5b.html) | 分野5 その2・DNS とコンテンツ配信：Route 53・CloudFront（物語つき網羅版） |
| [decks/soa/soa-5c.html](decks/soa/soa-5c.html) | 分野5 その3・ネットワークのトラブルシューティング（物語つき網羅版） |

### AWS Certified Data Engineer – Associate（DEA-C01）（22本）

| ファイル | 内容 |
|---|---|
| [decks/dea/dea-1a.html](decks/dea/dea-1a.html) | 分野1 その1・データの取り込み：ストリームとバッチ（物語つき網羅版） |
| [decks/dea/dea-1b.html](decks/dea/dea-1b.html) | 分野1 その2・データの取り込み：スロットリングと再処理（物語つき網羅版） |
| [decks/dea/dea-1c.html](decks/dea/dea-1c.html) | 分野1 その3・データの変換：実行環境と接続（物語つき網羅版） |
| [decks/dea/dea-1d.html](decks/dea/dea-1d.html) | 分野1 その4・データの変換：形式の変換と提供（物語つき網羅版） |
| [decks/dea/dea-1e.html](decks/dea/dea-1e.html) | 分野1 その5・データパイプラインのオーケストレーション（物語つき網羅版） |
| [decks/dea/dea-1f.html](decks/dea/dea-1f.html) | 分野1 その6・データ処理の最適化と IaC でのデプロイ（物語つき網羅版） |
| [decks/dea/dea-1g.html](decks/dea/dea-1g.html) | 分野1 その7・CI/CD と分散処理・データ構造（物語つき網羅版） |
| [decks/dea/dea-2a.html](decks/dea/dea-2a.html) | 分野2 その1・データストアの選択：費用・性能・用途（物語つき網羅版） |
| [decks/dea/dea-2b.html](decks/dea/dea-2b.html) | 分野2 その2・データストアの選択：外部データと Iceberg（物語つき網羅版） |
| [decks/dea/dea-2c.html](decks/dea/dea-2c.html) | 分野2 その3・データカタログ：Glue Data Catalog（物語つき網羅版） |
| [decks/dea/dea-2d.html](decks/dea/dea-2d.html) | 分野2 その4・データのライフサイクル管理（物語つき網羅版） |
| [decks/dea/dea-2e.html](decks/dea/dea-2e.html) | 分野2 その5・データモデルとスキーマの設計（物語つき網羅版） |
| [decks/dea/dea-3a.html](decks/dea/dea-3a.html) | 分野3 その1・データ処理の自動化：オーケストレーション（物語つき網羅版） |
| [decks/dea/dea-3b.html](decks/dea/dea-3b.html) | 分野3 その2・データ処理の自動化：API・データ準備・イベント（物語つき網羅版） |
| [decks/dea/dea-3c.html](decks/dea/dea-3c.html) | 分野3 その3・データの分析：可視化と SQL（物語つき網羅版） |
| [decks/dea/dea-3d.html](decks/dea/dea-3d.html) | 分野3 その4・データパイプラインの監視とログ（物語つき網羅版） |
| [decks/dea/dea-3e.html](decks/dea/dea-3e.html) | 分野3 その5・データ品質の確保：品質ルールと偏りの対策（物語つき網羅版） |
| [decks/dea/dea-4a.html](decks/dea/dea-4a.html) | 分野4 その1・認証とアクセス制御：IAM・VPC・シークレット（物語つき網羅版） |
| [decks/dea/dea-4b.html](decks/dea/dea-4b.html) | 分野4 その2・認可のメカニズム（物語つき網羅版） |
| [decks/dea/dea-4c.html](decks/dea/dea-4c.html) | 分野4 その3・暗号化とマスキング（物語つき網羅版） |
| [decks/dea/dea-4d.html](decks/dea/dea-4d.html) | 分野4 その4・監査のためのログの準備（物語つき網羅版） |
| [decks/dea/dea-4e.html](decks/dea/dea-4e.html) | 分野4 その5・プライバシーとガバナンス（物語つき網羅版） |

### AWS Certified Machine Learning Engineer – Associate（MLA-C02）（12本）

| ファイル | 内容 |
|---|---|
| [decks/mla/mla-1a.html](decks/mla/mla-1a.html) | 分野1 その1・学習データの収集と保存先の選択（物語つき網羅版） |
| [decks/mla/mla-1b.html](decks/mla/mla-1b.html) | 分野1 その2・学習データの変換と特徴量エンジニアリング（物語つき網羅版） |
| [decks/mla/mla-1c.html](decks/mla/mla-1c.html) | 分野1 その3・学習データの品質とバイアスの検証（物語つき網羅版） |
| [decks/mla/mla-2a.html](decks/mla/mla-2a.html) | 分野2 その1・モデリングアプローチの選択：FM と AI サービス（物語つき網羅版） |
| [decks/mla/mla-2b.html](decks/mla/mla-2b.html) | 分野2 その2・モデルのトレーニングとチューニング（物語つき網羅版） |
| [decks/mla/mla-2c.html](decks/mla/mla-2c.html) | 分野2 その3・モデルの性能の評価と分析（物語つき網羅版） |
| [decks/mla/mla-3a.html](decks/mla/mla-3a.html) | 分野3 その1・ML モデルと FM のデプロイ方式の選択（物語つき網羅版） |
| [decks/mla/mla-3b.html](decks/mla/mla-3b.html) | 分野3 その2・ML・AI リソースのプロビジョニング（物語つき網羅版） |
| [decks/mla/mla-3c.html](decks/mla/mla-3c.html) | 分野3 その3・MLOps と AI の CI/CD パイプライン（物語つき網羅版） |
| [decks/mla/mla-4a.html](decks/mla/mla-4a.html) | 分野4 その1・モデルの推論と性能のモニタリング（物語つき網羅版） |
| [decks/mla/mla-4b.html](decks/mla/mla-4b.html) | 分野4 その2・ML と AI のコストとパフォーマンスの最適化（物語つき網羅版） |
| [decks/mla/mla-4c.html](decks/mla/mla-4c.html) | 分野4 その3・ML と AI のセキュリティの確保（物語つき網羅版） |

### AWS Certified Solutions Architect – Professional（SAP-C03）（22本）

| ファイル | 内容 |
|---|---|
| [decks/sap/sap-1a.html](decks/sap/sap-1a.html) | 分野1 その1・イベント駆動とステート管理の設計（物語つき網羅版） |
| [decks/sap/sap-1b.html](decks/sap/sap-1b.html) | 分野1 その2・コンテナ・スケーリング・エッジの設計（物語つき網羅版） |
| [decks/sap/sap-1c.html](decks/sap/sap-1c.html) | 分野1 その3・AI・ML サービスの統合（物語つき網羅版） |
| [decks/sap/sap-1d.html](decks/sap/sap-1d.html) | 分野1 その4・ハイブリッドクラウドの統合（物語つき網羅版） |
| [decks/sap/sap-1e.html](decks/sap/sap-1e.html) | 分野1 その5・ネットワークアーキテクチャの設計（物語つき網羅版） |
| [decks/sap/sap-1f.html](decks/sap/sap-1f.html) | 分野1 その6・データ・ストレージ・データベースの設計（物語つき網羅版） |
| [decks/sap/sap-2a.html](decks/sap/sap-2a.html) | 分野2 その1・アイデンティティセキュリティの設計（物語つき網羅版） |
| [decks/sap/sap-2b.html](decks/sap/sap-2b.html) | 分野2 その2・暗号化とキー管理の設計（物語つき網羅版） |
| [decks/sap/sap-2c.html](decks/sap/sap-2c.html) | 分野2 その3・マルチアカウントのガバナンス（物語つき網羅版） |
| [decks/sap/sap-2d.html](decks/sap/sap-2d.html) | 分野2 その4・コンプライアンス要件を満たす設計（物語つき網羅版） |
| [decks/sap/sap-2e.html](decks/sap/sap-2e.html) | 分野2 その5・セキュリティと責任ある AI の設計（物語つき網羅版） |
| [decks/sap/sap-3a.html](decks/sap/sap-3a.html) | 分野3 その1・AWS の料金モデルに基づく設計（物語つき網羅版） |
| [decks/sap/sap-3b.html](decks/sap/sap-3b.html) | 分野3 その2・データ転送とネットワークコストの最適化（物語つき網羅版） |
| [decks/sap/sap-3c.html](decks/sap/sap-3c.html) | 分野3 その3・コスト配分と可視化（物語つき網羅版） |
| [decks/sap/sap-3d.html](decks/sap/sap-3d.html) | 分野3 その4・ストレージとデータベースのコスト最適化（物語つき網羅版） |
| [decks/sap/sap-4a.html](decks/sap/sap-4a.html) | 分野4 その1・移行とモダナイゼーションの戦略（物語つき網羅版） |
| [decks/sap/sap-4b.html](decks/sap/sap-4b.html) | 分野4 その2・ディザスタリカバリの設計（物語つき網羅版） |
| [decks/sap/sap-4c.html](decks/sap/sap-4c.html) | 分野4 その3・事業の継続性と回復力の設計（物語つき網羅版） |
| [decks/sap/sap-5a.html](decks/sap/sap-5a.html) | 分野5 その1・Infrastructure as Code の設計（物語つき網羅版） |
| [decks/sap/sap-5b.html](decks/sap/sap-5b.html) | 分野5 その2・CI/CD と DevSecOps のパイプライン（物語つき網羅版） |
| [decks/sap/sap-5c.html](decks/sap/sap-5c.html) | 分野5 その3・オブザーバビリティとモニタリング（物語つき網羅版） |
| [decks/sap/sap-5d.html](decks/sap/sap-5d.html) | 分野5 その4・運用のオートメーションとレジリエンス（物語つき網羅版） |

### AWS Certified DevOps Engineer – Professional（DOP-C02）（19本）

| ファイル | 内容 |
|---|---|
| [decks/dop/dop-1a.html](decks/dop/dop-1a.html) | 分野1 その1・CI/CD パイプラインの実装（物語つき網羅版） |
| [decks/dop/dop-1b.html](decks/dop/dop-1b.html) | 分野1 その2・CI/CD への自動テストの統合（物語つき網羅版） |
| [decks/dop/dop-1c.html](decks/dop/dop-1c.html) | 分野1 その3・アーティファクトの構築と管理（物語つき網羅版） |
| [decks/dop/dop-1d.html](decks/dop/dop-1d.html) | 分野1 その4・EC2・コンテナ・サーバーレスのデプロイ戦略（物語つき網羅版） |
| [decks/dop/dop-2a.html](decks/dop/dop-2a.html) | 分野2 その1・IaC によるインフラの構築と管理（物語つき網羅版） |
| [decks/dop/dop-2b.html](decks/dop/dop-2b.html) | 分野2 その2・マルチアカウント環境の自動化（物語つき網羅版） |
| [decks/dop/dop-2c.html](decks/dop/dop-2c.html) | 分野2 その3・大規模環境の運用の自動化（物語つき網羅版） |
| [decks/dop/dop-3a.html](decks/dop/dop-3a.html) | 分野3 その1・高可用性ソリューションの実装（物語つき網羅版） |
| [decks/dop/dop-3b.html](decks/dop/dop-3b.html) | 分野3 その2・スケーラブルなソリューションの実装（物語つき網羅版） |
| [decks/dop/dop-3c.html](decks/dop/dop-3c.html) | 分野3 その3・RTO と RPO を満たす自動復旧（物語つき網羅版） |
| [decks/dop/dop-4a.html](decks/dop/dop-4a.html) | 分野4 その1・ログとメトリクスの収集・集計・保存（物語つき網羅版） |
| [decks/dop/dop-4b.html](decks/dop/dop-4b.html) | 分野4 その2・ログとメトリクスの監視と分析（物語つき網羅版） |
| [decks/dop/dop-4c.html](decks/dop/dop-4c.html) | 分野4 その3・モニタリングとイベント管理の自動化（物語つき網羅版） |
| [decks/dop/dop-5a.html](decks/dop/dop-5a.html) | 分野5 その1・イベントの処理・通知・対応（物語つき網羅版） |
| [decks/dop/dop-5b.html](decks/dop/dop-5b.html) | 分野5 その2・イベントに応じた設定の変更（物語つき網羅版） |
| [decks/dop/dop-5c.html](decks/dop/dop-5c.html) | 分野5 その3・障害のトラブルシューティング（物語つき網羅版） |
| [decks/dop/dop-6a.html](decks/dop/dop-6a.html) | 分野6 その1・大規模環境の ID とアクセス管理（物語つき網羅版） |
| [decks/dop/dop-6b.html](decks/dop/dop-6b.html) | 分野6 その2・セキュリティコントロールの自動化（物語つき網羅版） |
| [decks/dop/dop-6c.html](decks/dop/dop-6c.html) | 分野6 その3・セキュリティの監視と監査（物語つき網羅版） |

### AWS Certified Generative AI Developer – Professional（AIP-C01）（20本）

| ファイル | 内容 |
|---|---|
| [decks/aip/aip-1a.html](decks/aip/aip-1a.html) | 分野1 その1・要件の分析と生成 AI ソリューションの設計（物語つき網羅版） |
| [decks/aip/aip-1b.html](decks/aip/aip-1b.html) | 分野1 その2・基盤モデルの選択と設定（物語つき網羅版） |
| [decks/aip/aip-1c.html](decks/aip/aip-1c.html) | 分野1 その3・データの検証と前処理（物語つき網羅版） |
| [decks/aip/aip-1d.html](decks/aip/aip-1d.html) | 分野1 その4・ベクトルストアの設計と実装（物語つき網羅版） |
| [decks/aip/aip-1e.html](decks/aip/aip-1e.html) | 分野1 その5・RAG の検索の設計（物語つき網羅版） |
| [decks/aip/aip-1f.html](decks/aip/aip-1f.html) | 分野1 その6・プロンプトの設計と管理（物語つき網羅版） |
| [decks/aip/aip-2a.html](decks/aip/aip-2a.html) | 分野2 その1・AI エージェントとツールの統合（物語つき網羅版） |
| [decks/aip/aip-2b.html](decks/aip/aip-2b.html) | 分野2 その2・基盤モデルのデプロイ戦略（物語つき網羅版） |
| [decks/aip/aip-2c.html](decks/aip/aip-2c.html) | 分野2 その3・エンタープライズ統合アーキテクチャ（物語つき網羅版） |
| [decks/aip/aip-2d.html](decks/aip/aip-2d.html) | 分野2 その4・基盤モデルの API の統合（物語つき網羅版） |
| [decks/aip/aip-2e.html](decks/aip/aip-2e.html) | 分野2 その5・アプリケーションの統合と開発ツール（物語つき網羅版） |
| [decks/aip/aip-3a.html](decks/aip/aip-3a.html) | 分野3 その1・入力と出力の安全コントロール（物語つき網羅版） |
| [decks/aip/aip-3b.html](decks/aip/aip-3b.html) | 分野3 その2・データセキュリティとプライバシー（物語つき網羅版） |
| [decks/aip/aip-3c.html](decks/aip/aip-3c.html) | 分野3 その3・AI ガバナンスとコンプライアンス（物語つき網羅版） |
| [decks/aip/aip-3d.html](decks/aip/aip-3d.html) | 分野3 その4・責任ある AI の原則の実装（物語つき網羅版） |
| [decks/aip/aip-4a.html](decks/aip/aip-4a.html) | 分野4 その1・コストの最適化とリソースの効率化（物語つき網羅版） |
| [decks/aip/aip-4b.html](decks/aip/aip-4b.html) | 分野4 その2・パフォーマンスの最適化（物語つき網羅版） |
| [decks/aip/aip-4c.html](decks/aip/aip-4c.html) | 分野4 その3・生成 AI アプリのモニタリング（物語つき網羅版） |
| [decks/aip/aip-5a.html](decks/aip/aip-5a.html) | 分野5 その1・生成 AI の評価システム（物語つき網羅版） |
| [decks/aip/aip-5b.html](decks/aip/aip-5b.html) | 分野5 その2・生成 AI アプリのトラブルシューティング（物語つき網羅版） |

### AWS Certified Security – Specialty（SCS-C03）（16本）

| ファイル | 内容 |
|---|---|
| [decks/scs/scs-1a.html](decks/scs/scs-1a.html) | 分野1 その1・モニタリングとアラート（物語つき網羅版） |
| [decks/scs/scs-1b.html](decks/scs/scs-1b.html) | 分野1 その2・ロギング（物語つき網羅版） |
| [decks/scs/scs-1c.html](decks/scs/scs-1c.html) | 分野1 その3・監視とログのトラブルシューティング（物語つき網羅版） |
| [decks/scs/scs-2a.html](decks/scs/scs-2a.html) | 分野2 その1・インシデント対応計画の策定とテスト（物語つき網羅版） |
| [decks/scs/scs-2b.html](decks/scs/scs-2b.html) | 分野2 その2・セキュリティイベントへの対応（物語つき網羅版） |
| [decks/scs/scs-3a.html](decks/scs/scs-3a.html) | 分野3 その1・ネットワークエッジの保護（物語つき網羅版） |
| [decks/scs/scs-3b.html](decks/scs/scs-3b.html) | 分野3 その2・コンピューティングワークロードの保護（物語つき網羅版） |
| [decks/scs/scs-3c.html](decks/scs/scs-3c.html) | 分野3 その3・ネットワークセキュリティコントロール（物語つき網羅版） |
| [decks/scs/scs-4a.html](decks/scs/scs-4a.html) | 分野4 その1・認証の戦略（物語つき網羅版） |
| [decks/scs/scs-4b.html](decks/scs/scs-4b.html) | 分野4 その2・認可の戦略（物語つき網羅版） |
| [decks/scs/scs-5a.html](decks/scs/scs-5a.html) | 分野5 その1・転送中のデータの保護（物語つき網羅版） |
| [decks/scs/scs-5b.html](decks/scs/scs-5b.html) | 分野5 その2・保管中のデータの保護（物語つき網羅版） |
| [decks/scs/scs-5c.html](decks/scs/scs-5c.html) | 分野5 その3・機密データ・認証情報・キーの保護（物語つき網羅版） |
| [decks/scs/scs-6a.html](decks/scs/scs-6a.html) | 分野6 その1・AWS アカウントの一元的なデプロイと管理（物語つき網羅版） |
| [decks/scs/scs-6b.html](decks/scs/scs-6b.html) | 分野6 その2・クラウドリソースの安全で一貫したデプロイ（物語つき網羅版） |
| [decks/scs/scs-6c.html](decks/scs/scs-6c.html) | 分野6 その3・AWS リソースのコンプライアンスの評価（物語つき網羅版） |

公式の試験ガイド：
[CLF-C02](https://docs.aws.amazon.com/pdfs/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.pdf)・
[AIF-C01](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html)・
[SAA-C03](https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.pdf)・
[DVA-C03](https://docs.aws.amazon.com/pdfs/aws-certification/latest/developer-associate-03/developer-associate-03.pdf)・
[SOA-C03](https://docs.aws.amazon.com/pdfs/aws-certification/latest/sysops-administrator-associate-03/sysops-administrator-associate-03.pdf)・
[DEA-C01](https://docs.aws.amazon.com/pdfs/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.pdf)・
[MLA-C02](https://docs.aws.amazon.com/pdfs/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.pdf)
[MLA-C02](https://docs.aws.amazon.com/pdfs/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.pdf)・
[SAP-C03](https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.pdf)・
[DOP-C02](https://docs.aws.amazon.com/pdfs/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02.pdf)・
[AIP-C01](https://docs.aws.amazon.com/pdfs/aws-certification/latest/ai-professional-01/ai-professional-01.pdf)
[SCS-C03](https://docs.aws.amazon.com/pdfs/aws-certification/latest/security-specialty-03/security-specialty-03.pdf)

## フォルダの構成

| フォルダ | 中身 |
|---|---|
| `decks/` | 試験ごとのデッキ（HTML 1ファイルで完結。フォントは Google Fonts から読み込みます） |
| `index/` | 索引のデータ（`tools/index/` が作ります） |
| `tools/index/` | 索引と、デッキの目次・検索ボタンを作る道具（決まりは `docs/INDEX-SPEC.md`） |
| `tools/make/` | 新しいデッキを、文と図の指定から作る道具（使い方は `tools/make/README.md`） |
| `tools/kit/` | 図と構成図を描く部品（`aws.py`・`figkit.py`・`figgen.py`）、ケースと物語の部品（`casekit.py`・`story_clf.py`・`mechkit.py`）、共通の部品（`lib.py`） |
| `tools/check/` | 検査用（図の重なり `fig_overlap_check.py`、はみ出しやスライドの撮影 `ck.py`・`look.py`・`shot.js` など、確認問題の書き出し `quizdump.py`） |
| `tools/patch/` | 公開済みのデッキに対応表や確認問題を差し込む流れ（`build.sh` → `patches.py` → `extract.py` → `compose.py` → `awspatch.py`） |
| `tools/claude-decks/` | 別のデッキ群に使った対応表の差し込みと用語の置き換え（`patch.py`・`mapcov.py`・`termfix.py` など） |
| `docs/` | 作り方の決まり（`STANDARD.md`・`STORY-STANDARD.md`・`MECH-GUIDE.md`・`wording-rules.md`） |

スクリプトは作業用のもので、`/tmp/...` などの作業フォルダのパスがそのまま書かれています。使うときは、パスを自分の環境に合わせて書き換えてください。Python 3 と、撮影・検査には Playwright（Python または Node.js）を使います。

## AWS のアイコンについて

構成図の一部に、AWS が配布している [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) を使っています。アイコンの権利は Amazon.com, Inc. またはその関連会社にあります。使い方は同ページの案内に従ってください。このリポジトリは AWS の公式教材ではありません。

AWS、Amazon Web Services と各サービスの名前は、Amazon.com, Inc. またはその関連会社の商標です。

## 入れていないもの

- 書籍の内容をまとめたナレッジ（著作権のため）
- 試験ガイドの要点をまとめたファイル（元の資料の扱いのため）
- 古い版、作業途中のファイル、作業メモ

## 最新に合わせる手順

デッキは作者の作業場で直したあとに公開し直しています。このリポジトリを最新に合わせるときは、次の順で行います。

1. 作業場で公開し直したデッキの最新の HTML を取り出す（作業場の `public-repo/manifest.json` に、デッキの ID と公開ページの対応がある）。
2. `decks/<試験>/<ID>.html` に上書きする（公開中のデッキは開くのを軽くする直しが入った版。自分でビルドし直した HTML なら、その直しを通してから入れる）。ファイル名は変えない。新しいデッキは同じ決まり（例：`dea-4b.html`）で足し、README の一覧にも足す。足したら `tools/index/build_index.py` → `patch_nav.py` → `build_portal.py` の順に動かし、索引を作り直す。
3. 上書きした HTML に、メールアドレス・鍵・非公開ページへのリンクが入っていないかを確かめる（`python3 tools/check/scan_public.py decks` で検査できる）。
4. `tools/make_zip.sh` で `dist/cert-study-decks-ja.zip` を作り直す。
5. 変わったデッキの名前を書いてコミットし、`main` に push する。

## ライセンス

- **デッキと文書**（`decks/`・`docs/`・`index.html`・この README）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)（全文は [LICENSE-CONTENT](LICENSE-CONTENT)）。出典（このリポジトリと作者 daidaiiro-519）を示せば、改変・再配布・商用利用ができます。
- **スクリプト**（`tools/`）：[MIT](LICENSE)。
- **除外**：AWS Architecture Icons、試験ガイドから引いた項目の英文、AWS のサービス名などの商標は、このライセンスの対象外です。それぞれの権利者の条件に従ってください。
