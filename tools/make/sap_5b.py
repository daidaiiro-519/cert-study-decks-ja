# -*- coding: utf-8 -*-
"""SAP-C03 分野5 その2（タスク 5.2：CI/CD とデプロイ）の原稿。"""
META = dict(gl_per=10,
 id='sap-5b',
 task='5.2',
 title='CI/CD とデプロイ',
 part_title='分野5 その2',
 task_ja='継続的インテグレーションと、デプロイの方法を設計する',
 hero=('小さく出して、', 'すぐに戻せる'),
 hero_sub='AWS CodePipeline・AWS CodeBuild・Amazon Inspector・AWS Signer・Amazon Bedrock Evaluations・Amazon ECS・AWS AppConfig',
 intro='構成はコードになりましたが、アプリの公開は月 1 回の手作業です。テスト・脆弱性の検査・署名・評価・カナリアデプロイの自動化を、7 つのケースで学びます。',
 how_title='CI/CD は、|ビルドと検査 → 昇格 → デプロイ|の順に設計する',
 how=[('1. ビルドと検査', 'blue', 'codebuild:AWS CodeBuild|1 回だけビルド -> inspector:Amazon Inspector|脆弱性の検査', ['変更のたびに、ビルドとテストを実行します。', '重大な脆弱性があれば、ビルドを中止します。', 'イメージに署名し、起動の前に検証します。']), ('2. 昇格', 'purple', 'codepipeline:CodePipeline|ステージの実行 -> role:IAM ロール|本番のアカウント', ['同じイメージを、検証から本番に昇格します。', '本番のロールを引き受け、キーは保存しません。', 'AI の変更は、評価の点数で合否を判定します。']), ('3. デプロイ', 'green', 'ecs:Amazon ECS|10% から切り替え -> cloudwatch:CloudWatch|アラームで監視', ['リクエストの 10% から、新しいタスクに送ります。', 'アラームが鳴ると、自動でロールバックします。', '表の変更は、前のバージョンも動く順番で行います。'])],
 goal='変更を 28 分で本番に公開し、自動でロールバックできる構成',
 back='7 つの間違いを直した構成',
 closing=('ビルドは 1 回だけ行い、', '10% から本番に公開する'),
 rules=[('ビルドは 1 回、同じイメージを昇格する', '環境ごとにビルドすると、違うイメージが本番に出る'), ('合否は、しきい値で自動で判定する', '脆弱性の件数・評価の点数・アラームで止める'), ('前のバージョンを残して切り替える', '表の変更も、前のバージョンが動く順番で行う')],
 next='次は「分野5 その3・オブザーバビリティ」（タスク 5.3）',
 terms={'プライマリ': '書き込みを受け付ける、本番で稼働中の DB インスタンス', 'Bitbucket': 'Git リポジトリの管理と CI/CD を提供する、Atlassian のサービス', 'Helpfulness': '回答が質問者の役に立つかを、評価用モデルが採点する Amazon Bedrock の評価指標', '昇格': '検証に合格したアーティファクトを、作り直さずに次の環境へ進めること', 'アーティファクトの昇格': '1 回だけビルドしたアーティファクトを、検証から本番へ順に進めること', 'リニアデプロイ': 'トラフィックを、同じ割合ずつ一定の間隔で新しいバージョンに移すデプロイ方法', '拡張スキャン': 'Amazon Inspector を使い、OS と言語のパッケージの脆弱性を検査する、ECR の機能', '継続的スキャン': 'push のときに加え、新しい脆弱性が公開されるたびにイメージを再評価するスキャン', 'Signer': 'AWS Signer。コードとコンテナイメージの署名に使う、証明書とキーを管理するサービス', '署名プロファイル': 'AWS Signer で、署名の形式と有効期間を定義する設定', 'Kyverno': 'Kubernetes のポリシーエンジン。リソースの作成のリクエストを、ポリシーで許可か拒否する', 'アドミッションコントローラー': 'Kubernetes の API サーバーで、リソースを作成する前に、リクエストを検証・変更する仕組み', 'Notation': 'コンテナイメージの署名と検証を行う、オープンソースのツール', 'テスト用リスナー': '新しいバージョンに、本番のリクエストより先にテストのリクエストを送るための、ロードバランサーの設定', '後方互換性': '新しいバージョンに変えた後も、前のバージョンがそのまま動く性質', '評価ジョブ': 'Bedrock Evaluations で、データセットの質問と回答を採点し、結果を S3 に保存する処理', '重大度': '脆弱性の影響の大きさを表す分類。CRITICAL・HIGH・MEDIUM・LOW など', 'コミット': 'Git で、変更を記録した単位。一意の ID が付く', 'データセット': '評価に使う、質問と正解の集まり', 'しきい値': '合格と不合格、正常と異常を分ける境目の値', 'DDL': 'CREATE や ALTER など、表の定義を変更する SQL の文', 'CodeArtifact': 'AWS CodeArtifact。npm や Maven などのパッケージを保存し、共有するサービス', '共通ツールアカウント': 'パイプライン・ビルド・イメージの保存に使う、みなと商店グループの専用アカウント', 'DevSecOps': '開発と運用の流れに、セキュリティの検査を組み込む進め方', 'ソフトウェア構成分析': 'アプリが使うオープンソースのパッケージの、既知の脆弱性を調べる検査（SCA）'},
 d_how='''章 タスク 5.2 で問われるのは、パイプラインの設計、脆弱性の検査と署名、アカウントをまたぐ昇格、AI の評価、ロールバックできるデプロイの 5 つです。
章 共通する考え方は「ビルドは 1 回だけ」「合否はしきい値で判定」「前のバージョンを残してから切り替える」です。
読 左の列から順に検討します。右の列で前のバージョンに戻せるのは、中央の列で同じイメージを昇格しているからです。''',
 d_task='''章 ビルドから本番のデプロイまでを、1 つのパイプラインで自動化します。
章 脆弱性・署名・AI の評価の合否を、担当者の目視ではなく、しきい値で判定します。
章 別のアカウントと別のリージョンに、長期のキーを使わずにデプロイし、異常があれば自動でロールバックします。
読 ケース 1〜3 がビルドと検査、ケース 4・5 が昇格、ケース 6・7 がデプロイです。''',
 goal_g='''
 . | . | i=inspector:Amazon Inspector／脆弱性の検査#2 | e=bedrock:Amazon Bedrock Evaluations／300 問の採点#5 | .
 g=git:GitHub／アプリのコード | p=codepipeline:AWS CodePipeline／ステージの実行#1 | b=codebuild:AWS CodeBuild／1 回だけビルド | r=ecr:Amazon ECR／上書きを禁止 | s=signer:AWS Signer／自動で署名#3
 . | t=ecs:Amazon ECS／検証の環境 | x=role:IAM ロール／デプロイ用#4 | c=ecs:Amazon ECS／カナリアデプロイ#6 | d=aurora:Amazon Aurora／列の追加と移行#7
 u=users:お客様 | . | l=alb:Application Load Balancer／重みで振り分け | w=cloudwatch:CloudWatch アラーム／税額の差とエラー率 | .
 [cloud] * -g -u [acct 共通ツールアカウント] p b i e r s [acct 検証アカウント] t [acct 通販アカウント] x c d l w
 g>p; p>b; b>i; b>e; b>r; r>s; p>t; p>x; x>c; c>d; u>l; l>c; c>w both''',
 d_goal='''章 28 分は、変更のマージから、本番のカナリアデプロイが始まるまでの時間です。その後は、アラームを見ながら 100% に切り替えます。
章 共通ツールアカウントでビルドしたイメージを、検証アカウントと通販アカウントで使います。本番でビルドし直すことはありません。
読 上の 2 段が共通ツールアカウントで、ビルド・検査・評価・署名を行います。3 段目の左が検証、右が通販の本番です。
読 下の段は、お客様のリクエストの振り分けと、ロールバックを判定するアラームです。''',
 no=('環境', '承認', '分類', 'バージョン', '予測'))
CASES = [
dict(skill='5.2.1',
 t='|CodePipeline|で、ビルドから本番のデプロイまで自動化する',
 wrong='月 1 回、62 の手順を手作業で行う',
 right='変更ごとに同じイメージを昇格する',
 need='28 のチームが、テスト済みの変更を 1 日に何度でも本番に公開したい',
 cmp='''
 g=git:GitHub／アプリのコード | b=codebuild:AWS CodeBuild／ビルド | s=ecs:Amazon ECS／通販の本番
 u-=users:運用担当／62 の手順 | p+=codepipeline:AWS CodePipeline／テストと昇格 | .
 [cloud] b s p
 - g>b; u>s bad 月 1 回
 + g>p; p>b; p>s 変更ごと''',
 prob='月 1 回の公開で 47 個の変更を同時に本番に出したため、障害の原因になった変更の特定に 5 時間かかった',
 key='「ビルド・テスト・デプロイを自動化し、承認も入れる」→ CodePipeline のステージと、CodeBuild・手動承認のアクション',
 kw=('GitHub への push で、アクセスキーを保存せずにパイプラインを開始したい', 'CodeConnections の接続', 'GitLab・Bitbucket なども接続できる'),
 d='''場 28 のチームの構成はコードになり、変更セットとスタックで管理しています。アプリのビルドも自動です。
場 一方、本番への公開は月 1 回、日曜の夜中に 62 の手順を手作業で行います。4 回に 1 回は失敗し、変更が多いため原因の特定に時間がかかります。
し CodePipeline は、ソース・ビルド・検証・本番のステージを順に実行し、失敗したステージで止まります。
し 既定の実行モードは SUPERSEDED です。ステージの間で待つ古い実行を、新しい実行が追い越します。
ほ すべての変更を順番どおりに本番へ出すときは、実行モードを QUEUED にします。
試 「公開した変更と障害の関係を、すぐに特定したい」→ 変更をまとめず、1 つずつ公開するパイプラインを選びます。''',
 fig=dict(title='|1 回だけビルド|したイメージを、検証から本番に昇格する', g='''
 . | . | b=codebuild:AWS CodeBuild／ビルドと単体テスト | e=ecr:Amazon ECR／コミット ID のタグ | t=ecs:Amazon ECS／結合テスト
 g=git:GitHub／アプリのコード | c=codeconnections:AWS CodeConnections／GitHub との接続 | p=codepipeline:AWS CodePipeline／ステージの実行 | . | .
 a=users:承認者 | n=sns:Amazon SNS／承認の依頼 | . | . | d=ecs:Amazon ECS／通販のサービス
 [cloud] b e t c p n d [acct 共通ツールアカウント] b e c p n [acct 検証アカウント] t [acct 通販アカウント] d
 g>c 1; c>p; p>b 2; b>e; p>t 3; p>n 4; n>a; a>p 承認; p>d 5''', steps=['GitHub のブランチにマージすると、CodeConnections の接続を通じて、パイプラインが始まります。', 'CodeBuild が単体テストとビルドを行い、合格したイメージを ECR に 1 回だけ push します。', '同じイメージを検証アカウントの ECS にデプロイし、結合テストを行います。', '決済の変更だけは、手動承認のアクションで止め、SNS で承認者に依頼します。', '承認の後か、自動の判定に合格した後に、同じイメージを通販アカウントの ECS にデプロイします。'], d='''し 手動承認は、承認者がコンソールか API で応答するまで待ちます。タイムアウトは既定で 7 日です。
し ステージの失敗時の動作に ROLLBACK を設定すると、前回成功した実行のアーティファクトで、そのステージを再実行します。
ほ CodeCommit のリポジトリは、CodeConnections を使わず、ソースのアクションに直接指定します。
試 「特定のブランチやファイルの変更だけで開始する」→ V2 のパイプラインのトリガーに、フィルターを設定します。
注 PARALLEL の実行モードでは、ステージのロールバックを使えません。'''),
 code=dict(title='テストとビルドの手順を、|buildspec|に定義する', sec='YAML ・ AWS CodeBuild', cap='単体テストに合格したときだけ、イメージを ECR に push する buildspec.yml', lang='yaml', src='''version: 0.2
phases:
  pre_build:
    commands:
      - aws ecr get-login-password | docker login
        --username AWS --password-stdin "$REGISTRY"
      - export TAG="$CODEBUILD_RESOLVED_SOURCE_VERSION"
  build:
    on-failure: ABORT
    commands:
      - npm ci && npm test -- --reporters=jest-junit
      - docker build -t "$REPO:$TAG" .
      - docker push "$REPO:$TAG"
  post_build:
    commands:
      - ./write-digest.sh "$REPO:$TAG" > image.json
reports:
  unit: { files: [ junit.xml ], file-format: JUNITXML }
artifacts: { files: [ image.json ] }
cache: { paths: [ "/root/.npm/**/*" ] }''', marks=[(7, 'SOURCE_VERSION', 'コミット ID をタグにします。どの変更のイメージか分かります。'), (9, 'ABORT', 'テストかビルドが失敗すると、ここで終了します。'), (16, 'image.json', 'ダイジェストを書き出し、次のステージに渡します。')], d='''し 既定では、build フェーズが失敗しても、post_build フェーズは実行されます。ABORT を指定すると、実行されません。
し `reports` に JUnit 形式の結果を指定すると、CodeBuild のテストレポートで、失敗したテストと合格率の推移を確認できます。
ほ `on-failure: CONTINUE` は、失敗しても次のフェーズに進む設定です。
注 Docker でイメージをビルドするには、プロジェクトの特権モード（privilegedMode）を有効にします。既定は無効です。'''),
 table=dict(title='CI/CD の AWS サービスを、|役割|で選ぶ', cols=['役割', 'サービス', '主な機能'], rows=[('公開までの流れの管理', 'CodePipeline', 'ステージ・承認・ロールバック'), ('ビルドとテスト', 'CodeBuild', 'サーバーの管理が不要な実行環境'), ('ソースコードの管理', 'CodeCommit・GitHub', 'プルリクエストと承認ルール'), ('パッケージの保存', 'CodeArtifact', '公開リポジトリからの取り込みの制限'), ('EC2 と Lambda へのデプロイ', 'CodeDeploy', '段階的な切り替えとロールバック')], hi=0, d='''ほ EKS へのデプロイでは、Argo CD などの GitOps も選べます。Git のマニフェストとクラスターの差分を検出し、同期します。
ほ ECS のカナリアとブルー/グリーンは、ECS の標準機能で実行できます。CodeDeploy は必須ではありません。
試 「社内と同じ名前の、公開された偽のパッケージを取り込まない」→ CodeArtifact のパッケージオリジンコントロールです。
注 CodeCatalyst と CodeStar は、新しい設計の選択肢になりません。CodeCatalyst は新規の受付が終わり、CodeStar は終了しました。'''),
 quiz=[('GitHub のリポジトリの変更ごとに、ビルド、テスト、検証環境へのデプロイ、承認、本番へのデプロイを順に行いたい。アクセスキーは保存せず、ビルド用のサーバーも管理しない。どうするか。', [('CodePipeline に CodeConnections で GitHub を接続し、CodeBuild と手動承認のアクションを設定する', 'ステージの順番と承認を管理でき、アクセスキーもビルド用のサーバーも不要です。'), ('Amazon EC2 に Jenkins を構築し、インスタンスプロファイルで AWS に接続する', 'アクセスキーは不要ですが、Jenkins のサーバーの更新と監視が残ります。'), ('CodeBuild の Webhook で開始し、1 つの buildspec で本番までデプロイする', '承認を待つ機能がありません。失敗した環境からの再実行も管理できません。'), ('CodeDeploy のデプロイ元に、GitHub のリビジョンを直接指定する', '配布だけの機能です。ビルド・テスト・承認の流れは管理できません。')], '公開までの流れは CodePipeline、ビルドとテストは CodeBuild で実行します。'), ('CodePipeline の検証ステージと本番ステージが、それぞれ docker build を行い、latest タグで push している。検証で合格したアプリが、本番だけで失敗する。根本の対策はどれか。', [('ビルドを 1 回にし、イメージのダイジェストを後のステージに渡す', '検証と本番が同じイメージになります。ビルドの時期で依存パッケージが変わることもありません。'), ('本番ステージのビルドで、Docker のレイヤーキャッシュを有効にする', 'ビルドは速くなりますが、別のイメージを作ることは変わりません。'), ('環境ごとに別のタグを付け、タグをイミュータブルにする', '上書きは防げますが、検証していないイメージが本番に出ます。'), ('パイプラインの実行モードを、QUEUED に変更する', '実行の順番の設定です。ステージごとのビルドは残ります。')], 'アーティファクトは 1 回だけビルドし、同じダイジェストを本番まで昇格します。')]),

dict(skill='5.2.2',
 t='|Amazon Inspector|の検査で、脆弱なイメージの公開を止める',
 wrong='脆弱性を、年 2 回の診断だけで調べる',
 right='ビルドで脆弱性を検査し、重大なら中止',
 need='重大な脆弱性のあるイメージを公開せず、公開後に見つかった脆弱性も検出したい',
 cmp='''
 b=codebuild:AWS CodeBuild／ビルド | r=ecr:Amazon ECR／アプリのイメージ | e=ecs:Amazon ECS／本番のアプリ | u-=users:外部の診断／年 2 回
 . | i+=inspector:Amazon Inspector／脆弱性の検査 | . | .
 [cloud] b r e i
 - b>r; r>e; u>e bad 14 件
 + b>i both; b>r; r>e; r>i''',
 prob='年 2 回の診断で、本社から移行した 9 つのアプリに重大な脆弱性が 14 件見つかり、修正が終わるまで本番で動き続けた',
 key='「脆弱性の件数で、ビルドを失敗にする」→ CodeBuild で SBOM を作り、Inspector の ScanSbom で検査する',
 kw=('コードを書かずに、パイプラインで脆弱性の件数のしきい値を設定したい', 'CodePipeline の InspectorScan アクション', 'ソースコードと ECR のイメージが対象'),
 d='''場 通販のアプリは、変更から 28 分で本番のデプロイが始まるようになりました。本社から移行したアプリも、同じパイプラインに載せました。
場 ところが、外部の診断で重大な脆弱性が見つかりました。通販と受発注の 20 のサービスは ECR の拡張スキャンの対象ですが、移行したアプリは設定から漏れていました。
し Inspector の CI/CD 統合では、SBOM ジェネレーターで SBOM を作り、ScanSbom API に送ると、脆弱性の一覧が返ります。
し ECR の拡張スキャンは、push の後の検査です。ビルドを止めるには、パイプラインの中で検査の結果を判定します。
ほ GuardDuty のランタイムモニタリングは、動いているコンテナの不審な動作を検出します。パッケージの脆弱性は検査しません。
試 「開発者が、プルリクエストの時点で脆弱性に気付く」→ Inspector のコードセキュリティです。''',
 fig=dict(title='|Inspector| で、コード・ビルド・レジストリの脆弱性を検査する', g='''
 g=git:GitHub／アプリのコード | p=codepipeline:AWS CodePipeline／ステージの実行 | b=codebuild:AWS CodeBuild／SBOM と判定 | r=ecr:Amazon ECR／拡張スキャン | e=ecs:Amazon ECS／発注アプリ
 . | c=inspector:Amazon Inspector／コードのスキャン | i=inspector:Amazon Inspector／SBOM の検査 | k=inspector:Amazon Inspector／継続的スキャン | h=securityhub:AWS Security Hub／優先順位
 u=users:担当チーム | n=sns:Amazon SNS／重大な検出結果 | v=eventbridge:EventBridge ルール／重大度で選択 | . | .
 [cloud] * -g -u [acct 共通ツールアカウント] p b r c i k n v [acct 受発注アカウント] e [acct 監査アカウント] h
 g>c 1; g>p; p>b; b>i 2 both; b>r 3; r>k both; r>e; k>v 4; v>n; n>u; k>h 5''', steps=['Inspector のコードセキュリティが、プルリクエストのコード・依存パッケージ・IaC を検査します。', 'CodeBuild がイメージの SBOM を作り、Inspector で検査します。重大度が CRITICAL なら中止します。', '検査に合格したイメージだけを、ECR に push します。', '公開後に見つかった脆弱性は、継続的スキャンが検出し、EventBridge と SNS で担当チームに通知します。', '検出結果は監査アカウントの Security Hub に集約し、外部に公開されたリソースから修正します。'], d='''し コードセキュリティの検査は、静的解析（SAST）、ソフトウェア構成分析（SCA）、IaC の 3 種類です。東京リージョンでも使えます。
し 拡張スキャンを有効にしたときの対象は、過去 14 日以内に push したイメージです。移行したアプリの古いイメージは、push し直します。
ほ AWS Security Hub CSPM は、リソースの設定を標準でチェックします。脆弱性と公開の状態を関連付け、優先順位を示すのは AWS Security Hub です。
試 「Lambda 関数の依存パッケージも、継続的に検査する」→ Inspector の Lambda の標準スキャンです。
注 例外を認めるときは、抑制ルールに理由と期限を記録します。しきい値は下げません。'''),
 code=dict(title='重大度が |CRITICAL の脆弱性|があれば、ビルドを失敗にする', sec='シェル ・ AWS CodeBuild', cap='SBOM を Inspector で検査し、件数がしきい値を超えたらビルドを失敗にするスクリプト', lang='bash', src='''set -euo pipefail
# 1. イメージの SBOM を作成する
inspector-sbomgen container --image "$REPO:$TAG" \\
  --outfile sbom.json

# 2. Amazon Inspector で脆弱性を検査する
aws inspector-scan scan-sbom --sbom file://sbom.json \\
  --output-format INSPECTOR > scan.json

# 3. CRITICAL と HIGH の件数を数える
count() { jq --arg s "$1" \\
  'first(.. | .vulnerability_count? // empty)[$s]' scan.json; }
CRIT=$(count critical); HIGH=$(count high)
echo "critical=$CRIT high=$HIGH"

# 4. しきい値を超えたら、ビルドを失敗にする
if [ "$CRIT" -gt 0 ] || [ "$HIGH" -gt 5 ]; then
  echo "脆弱性の件数が、しきい値を超えました"; exit 1
fi''', marks=[(3, 'sbomgen', 'イメージに含まれるパッケージとバージョンを、SBOM に出力します。'), (7, 'scan-sbom', 'SBOM を、最新の脆弱性の情報と照合します。'), (17, '-gt 0', 'CRITICAL は 1 件でも、HIGH は 6 件以上で失敗にします。')], d='''し ScanSbom API が受け付けるのは CycloneDX 1.5 形式の SBOM で、1 回のリクエストで 5,000 コンポーネントまでです。
し `exit 1` でビルドが失敗すると、CodePipeline のビルドのステージも失敗し、後のステージには進みません。
ほ InspectorScan アクションは、`CriticalThreshold` などを設定するだけで判定できます。独自の条件を加えるときは、このスクリプトを使います。
注 このスクリプトは、docker push の前に実行します。push の後では、脆弱なイメージが ECR に残ります。'''),
 table=dict(title='検査する対象ごとに、|検査の時期とサービス|を選ぶ', cols=['時期', '検査する対象', 'サービス・ツール'], rows=[('プルリクエスト', 'コードの弱点と依存パッケージ', 'Inspector のコードセキュリティ'), ('デプロイの前', 'テンプレートの設定', 'cfn-guard・cdk-nag'), ('ビルド', 'イメージのパッケージの脆弱性', 'Inspector の CI/CD 統合'), ('push の後', '新しく公開された脆弱性', 'ECR の拡張スキャン'), ('実行中', '不審なプロセスと通信', 'GuardDuty のランタイムモニタリング')], hi=2, d='''し テンプレートの設定は、CloudFormation Hooks でもデプロイのときに検証できます。cfn-guard は、同じルールをパイプラインで先に実行します。
ほ ECR の基本スキャンは、OS のパッケージだけが対象です。Java や Python のライブラリは、拡張スキャンで検査します。
試 「検査の時期」が問われます。「push の前に止める」はビルド、「公開後も検出を続ける」は拡張スキャンです。
注 早い時期の検査だけでは不十分です。脆弱性は、公開した後にも新しく見つかります。'''),
 quiz=[('コンテナイメージに CRITICAL の脆弱性があれば、Amazon ECR に push する前にビルドを失敗させたい。push の後に公開された脆弱性も、自動で検出したい。どうするか。', [('CodeBuild で SBOM を Inspector に送って判定し、ECR では継続的スキャンを有効にする', 'push の前の判定と、push の後の新しい脆弱性の検出の両方を満たします。'), ('ECR の継続的スキャンを有効にし、検出結果を EventBridge から SNS に通知する', 'push の後の検出と通知はできますが、push の前にビルドを失敗にできません。'), ('CodeBuild で SBOM を Inspector に送って判定し、ECR ではプッシュ時のスキャンを有効にする', 'push の前の判定はできますが、push の後に公開された脆弱性を検出できません。'), ('GuardDuty のランタイムモニタリングを有効にし、検出結果でタスクを停止する', '実行中の不審な動作を検出する機能です。パッケージの脆弱性は検査しません。')], 'ビルドの中の検査で push を止め、継続的スキャンで公開後の脆弱性を検出します。'), ('ECR の拡張スキャンが、1,200 件の CRITICAL の検出結果を報告した。修正の担当は 2 人である。リスクを最も早く減らすには、どうするか。', [('本番で使用中で、外部から到達できるイメージに絞り、共通のベースイメージから更新する', '影響の大きいイメージから直せます。ベースイメージの更新で、多くのイメージがまとめて直ります。'), ('CVSS の基本スコアが高い順に、すべてのイメージを修正する', '本番で使っていないイメージの修正にも、同じ時間がかかります。'), ('Security Hub CSPM の標準を有効にし、不合格のコントロールから修正する', 'リソースの設定のチェックです。イメージの脆弱性の優先順位は決められません。'), ('抑制ルールで、30 日より前に push したイメージの検出結果を非表示にする', '本番で使用中の古いイメージの脆弱性も、表示されなくなります。')], '使用中か、外部から到達できるかで優先順位を決め、ベースイメージから修正します。')]),

dict(skill='5.2.2',
 t='|AWS Signer|の署名で、承認したイメージだけを起動する',
 wrong='署名のないイメージも起動できる',
 right='自動で署名し、起動の前に検証する',
 need='自社のパイプラインで作ったイメージだけを、本番の EKS クラスターで動かしたい',
 cmp='''
 d=users:開発者／手元のイメージ | r=ecr:Amazon ECR／本番用のリポジトリ | k-=eks:Amazon EKS／検証なしで起動 & k2+=eks:Amazon EKS／署名を検証
 . | b=codebuild:AWS CodeBuild／パイプライン | s+=signer:AWS Signer／自動で署名
 [cloud] r b k k2 s
 - d>r bad 同じタグ; b>r; r>k bad
 + d>r x; b>r; r>s; r>k2''',
 prob='開発者が手元で作ったイメージで本番用のタグを上書きしたため、脆弱性を検査していないイメージが 3 週間、本番で動いていた',
 key='「自社で作ったイメージで、改ざんがないことを証明する」→ ECR のマネージド署名（AWS Signer）と、起動前の検証',
 kw=('署名のないコードの Lambda 関数へのデプロイを、拒否したい', 'Lambda のコード署名の設定', '信頼する署名プロファイルを指定'),
 d='''場 脆弱性の検査に合格したイメージだけが、パイプラインから ECR に push されるようになりました。
場 しかし、加工会社の受注集計アプリのリポジトリは、開発者も push でき、タグの上書きも許可していました。急ぎの修正を手元で作った開発者が、本番と同じタグで push していました。
し ECR のマネージド署名は、署名ルールに一致するリポジトリへの push のたびに、AWS Signer で自動で署名します。証明書とキーは AWS Signer が管理します。
し EKS では、Kyverno などのアドミッションコントローラーが、Pod の作成の前に署名を検証します。
ほ KMS での ECR の暗号化は、保管時のデータを保護する機能です。イメージを作った場所は証明しません。
試 「脆弱性がないこと」は Inspector、「承認されたパイプラインで作ったこと」は署名です。''',
 fig=dict(title='|ECR への push で署名|し、Pod の作成の前に検証する', g='''
 b=codebuild:AWS CodeBuild／パイプラインのロール | r=ecr:Amazon ECR／タグの上書きを禁止 | k=eks:Amazon EKS／共有クラスター | o=ci-cube:Pod／受注集計アプリ
 t=cloudtrail:AWS CloudTrail／署名の記録 | s=signer:AWS Signer／署名プロファイル | v=ci-check:Kyverno／署名の検証 | x=ci-warn:作成を拒否／署名なし
 [acct 共通ツールアカウント] b r t s [acct 加工会社アカウント] k o v x
 b>r 1; r>s 2; s>t; r>k 3; k>v 4 both; k>o 5; v>x bad''', steps=['リポジトリポリシーで、push できるのをパイプラインのロールだけにし、タグの上書きも禁止します。', 'push のたびに、ECR が AWS Signer で署名し、署名をイメージと同じリポジトリに保存します。', '共有クラスターのマニフェストでは、イメージをタグではなくダイジェストで指定します。', 'Pod の作成のリクエストを受けると、Kyverno が、信頼する署名プロファイルの署名かを検証します。', '検証に合格した Pod だけを作成します。署名のないイメージの Pod は、作成を拒否します。'], d='''し イメージを push するロールには、`signer:SignPayload` の許可が必要です。許可がないと、署名は作成されません。
し 署名プロファイルを AWS Signer で取り消すと、そのプロファイルの署名は検証に失敗します。漏えいが疑われるときに使います。
ほ Kyverno のほかに、Gatekeeper と Ratify の組み合わせでも検証できます。どちらも AWS Signer のプラグインを設定します。
ほ ECS では、サービスのデプロイのライフサイクルフックで Lambda 関数を呼び出し、署名を検証します。
試 「検証を有効にしたら、AWS のアドオンの Pod が起動しない」→ 検証の対象のイメージを、自社のリポジトリに限定します。
注 検証には、Notation のトラストストアとトラストポリシーを、先に設定します。'''),
 code=dict(title='|マネージド署名とタグの上書きの禁止|を設定する', sec='AWS CLI ・ Amazon ECR', cap='本番用のリポジトリに、自動の署名と、イミュータブルなタグを設定するコマンド', lang='bash', src='''# 1. コンテナイメージ用の署名プロファイルを作成する
aws signer put-signing-profile \\
  --profile-name minato_prod \\
  --platform-id Notation-OCI-SHA384-ECDSA \\
  --signature-validity-period value=12,type=MONTHS

# 2. prod/ で始まるリポジトリへの push で、自動で署名する
aws ecr put-signing-configuration \\
  --signing-configuration '{ "rules": [ {
    "signingProfileArn": "'"$PROFILE_ARN"'",
    "repositoryFilters": [ { "filter": "prod/*",
      "filterType": "WILDCARD_MATCH" } ] } ] }'

# 3. タグの上書きを禁止する
aws ecr put-image-tag-mutability \\
  --repository-name prod/kakou-orders \\
  --image-tag-mutability IMMUTABLE''', marks=[(4, 'Notation-OCI', 'コンテナイメージ用の署名の形式です。Lambda のコードには、別の形式を使います。'), (11, 'prod/*', '本番用のリポジトリだけを、署名の対象にします。'), (17, 'IMMUTABLE', 'push したタグは上書きできません。同じタグの push はエラーになります。')], d='''し 署名ルールは、レジストリごとに 10 個までです。フィルターを省略すると、レジストリのすべてのイメージに署名します。
し `signature-validity-period` は、署名の有効期間です。省略すると 135 か月になります。
ほ Notation の CLI で、パイプラインの中で署名することもできます。その場合は、CLI の更新と権限の管理が必要です。
注 署名しただけでは、署名のないイメージの起動は止まりません。クラスターの側で検証します。'''),
 table=dict(title='改ざんと差し替えを防ぐ機能を、|防げる問題|で選ぶ', cols=['機能', '防げる問題', '設定する場所'], rows=[('イメージの署名と検証', '自社のパイプライン以外のイメージの起動', 'ECR と EKS'), ('イミュータブルなタグ', '同じタグでのイメージの差し替え', 'ECR のリポジトリ'), ('ダイジェストの指定', '検証と違うイメージのデプロイ', 'マニフェスト・タスク定義'), ('リポジトリポリシー', '許可していないロールの push', 'ECR のリポジトリ'), ('コード署名の設定', '署名のないコードのデプロイ', 'Lambda 関数')], hi=0, d='''し Lambda のコード署名は、署名の検証に失敗したときの動作を、デプロイの拒否（Enforce）か警告（Warn）から選べます。
し ECS は、既定でデプロイのときにタグをダイジェストに変換します。デプロイ中に、別のイメージのタスクが混ざりません。
ほ Lambda のコード署名は、ZIP 形式の関数が対象です。コンテナイメージの関数には使えません。
試 「タグをイミュータブルにしたのに、検査していないイメージが動く」→ 新しいタグの push か、別のレジストリのイメージです。署名の検証で防ぎます。'''),
 quiz=[('規制により、EKS で動くイメージが、承認されたパイプラインで作られ、改ざんされていないことを証明する必要がある。署名のキーは自社で管理したくない。どうするか。', [('ECR のマネージド署名を有効にし、Kyverno で Pod の作成の前に署名を検証する', '作った場所と改ざんの有無を検証できます。証明書とキーは AWS Signer が管理します。'), ('ECR のリポジトリを、カスタマーマネージドキーで暗号化する', '保管中のデータは保護できますが、イメージを作った場所は証明できません。'), ('ECR のタグをイミュータブルにし、パイプラインのロールだけに push を許可する', '差し替えは防げますが、別のレジストリのイメージの起動を止められません。'), ('Cosign と自社の KMS キーで署名し、Kyverno で検証する', '検証はできますが、署名のキーの管理が自社に残ります。')], 'イメージの出所の証明は、ECR のマネージド署名と、起動前の検証で行います。'), ('EKS で Kyverno による署名の検証を有効にした直後、AWS のアドオンの Pod が「署名を検証できない」と拒否され、クラスターが不安定になった。どう直すか。', [('Audit モードで影響を調べ、検証の対象を自社のリポジトリのイメージに限定する', 'アドオンのイメージには、自社の署名プロファイルの署名がありません。'), ('Webhook の failurePolicy を Fail から Ignore に変更する', 'Webhook が応答しないときの動作の設定です。検証に失敗した Pod は拒否されます。'), ('Kyverno の Pod のレプリカを増やす', 'Kyverno の可用性は上がりますが、検証の結果は変わりません。'), ('アドオンのイメージを自社の ECR にコピーし、自社の署名を付ける', '検証には合格しますが、アドオンの更新のたびに、コピーと設定の変更が必要です。')], '署名の検証は、対象を自社のイメージに限定し、Audit モードで確認してから適用します。')]),

dict(skill='5.2.3',
 t='|クロスアカウントの IAM ロール|で、本番にデプロイする',
 wrong='本番の管理者のキーを CI に保存する',
 right='本番のロールを引き受けてデプロイする',
 need='1 つのパイプラインから、検証・本番のアカウントと大阪リージョンに最小権限でデプロイしたい',
 cmp='''
 c-=ec2:Amazon EC2／CI サーバー & p+=codepipeline:AWS CodePipeline／サービスロール | k-=iam:AWS IAM／管理者のアクセスキー & r+=role:IAM ロール／デプロイ用 | f=cfn:AWS CloudFormation／本番のスタック
 l-=logs:Amazon CloudWatch Logs／キーが表示 & a+=s3:Amazon S3／アーティファクト | . | .
 [acct 共通ツールアカウント] c p l a [acct 通販アカウント] k r f
 - c>k; k>f bad; c>l bad
 + p>r; r>f; p>a''',
 prob='本社から移行した CI サーバーのビルドのログに、本番の管理者のアクセスキーが表示され、62 人が閲覧できる状態だった',
 key='「長期のキーを使わずに、別のアカウントへデプロイする」→ デプロイ用ロールの引き受けと、カスタマーマネージドキー',
 kw=('1 つのパイプラインから、2 つのリージョンにデプロイしたい', 'リージョンごとのアーティファクトのバケット', 'CodePipeline がアーティファクトをコピーする'),
 d='''場 署名のないイメージは、本番で起動しなくなりました。次の問題は、デプロイに使う認証情報です。
場 本社から移行した CI サーバーは、移行のときに作った IAM ユーザーのキーで本番を操作していました。ビルドが失敗したときのログに、そのキーが残っていました。
し CodePipeline のサービスロールが、アクションに設定した本番のロールを引き受けます。使うのは AWS STS の一時認証情報なので、保存するキーはありません。
し アーティファクトの暗号化には、カスタマーマネージドキーが必要です。エイリアスはほかのアカウントで使えないので、キーの ARN を指定します。
ほ CloudFormation StackSets は、共通の設定を多くのアカウントに配布する機能です。検証から本番への昇格は、パイプラインで行います。
試 「共通ツールのアカウントと本番のアカウントを接続する」という選択肢に注意します。VPC ピアリングは、AWS の API の権限を与えません。''',
 fig=dict(title='|アカウントごとのロール|で、検証から本番にデプロイする', g='''
 k=kms:AWS KMS／カスタマーマネージドキー | . | r1=role:IAM ロール／検証のデプロイ用 | c1=cfn:AWS CloudFormation／検証のスタック
 s=s3:Amazon S3／アーティファクト | p=codepipeline:AWS CodePipeline／サービスロール | . | c2=cfn:AWS CloudFormation／本番のスタック
 . | . | r2@2,1.5=role:IAM ロール／本番のデプロイ用 | c3=cfn:AWS CloudFormation／本番のスタック
 [acct 共通ツールアカウント] k s p [acct 検証アカウント] r1 c1 [acct 通販アカウント] r2 c2 c3 [region 東京リージョン] c2 [region 大阪リージョン] c3
 p>s 1; k>s dash; p>r1 2; r1>c1; p>r2 3; r2>c2 4; r2>c3 5''', steps=['アーティファクトを S3 に暗号化して保存します。バケットとキーのポリシーで、2 つのアカウントを許可します。', '検証のロールを引き受けて CloudFormation のスタックを更新し、結合テストを行います。', '合格した同じアーティファクトを使い、本番のロールを引き受けます。', '本番のロールが CloudFormation を呼び出します。リソースの作成は、CloudFormation 用の別のロールが行います。', '大阪のバケットにコピーしたアーティファクトで、大阪リージョンのスタックを更新します。'], d='''し 本番のロールの信頼ポリシーでは、共通ツールアカウントの CodePipeline のサービスロールだけを許可します。
し パイプラインには、東京と大阪のそれぞれに、アーティファクト用の S3 バケットと KMS キーを設定します。
ほ GitHub Actions から直接デプロイするときは、IAM の OIDC ID プロバイダーを使い、信頼ポリシーの sub の条件でリポジトリを限定します。
試 「大阪のアクションだけが、アーティファクトを読み取れない」→ 大阪のバケットと KMS キーの許可を確認します。
注 別のアカウントのロールを使うアクションは、コンソールでは設定できません。AWS CLI か CloudFormation で設定します。'''),
 code=dict(title='|本番のデプロイ用ロール|を、ステージに設定する', sec='YAML ・ AWS CodePipeline', cap='共通ツールアカウントから、本番の 2 つのリージョンのスタックを更新するステージの定義（抜粋）', lang='yaml', src='''- Name: Prod
  OnFailure: { Result: ROLLBACK }
  Actions:
    - Name: Tokyo
      RunOrder: 1
      Region: ap-northeast-1
      RoleArn: arn:aws:iam::333344445555:role/PipelineDeploy
      ActionTypeId: { Category: Deploy, Owner: AWS,
                      Provider: CloudFormation, Version: "1" }
      InputArtifacts: [ { Name: Build } ]
      Configuration:
        ActionMode: CREATE_UPDATE
        StackName: shop-app
        TemplatePath: Build::app.yaml
        TemplateConfiguration: Build::prod.json
        RoleArn: arn:aws:iam::333344445555:role/CfnExecution
        Capabilities: CAPABILITY_NAMED_IAM
    # 大阪は、RunOrder: 2、Region: ap-northeast-3 で同じ設定''', marks=[(2, 'ROLLBACK', 'デプロイが失敗すると、前回成功した実行に戻します。'), (7, 'PipelineDeploy', 'CodePipeline が引き受ける、本番のアカウントのロールです。'), (16, 'CfnExecution', 'CloudFormation がリソースの作成に使うロールです。権限を分けます。')], d='''し 2 つの `RoleArn` は役割が違います。アクションの直下は CodePipeline が、`Configuration` の中は CloudFormation が引き受けます。
し `TemplateConfiguration` の prod.json には、環境ごとに違うパラメータの値を書きます。テンプレートとイメージは、検証と同じです。
ほ `ActionMode` を CHANGE_SET_REPLACE と CHANGE_SET_EXECUTE の 2 つのアクションに分けると、間に手動承認を入れられます。
注 `CAPABILITY_NAMED_IAM` がないと、名前を指定した IAM ロールを含むスタックの更新は失敗します。'''),
 table=dict(title='クロスアカウントのデプロイに必要な、|5 つの許可|', cols=['許可', '設定するアカウント', '許可する内容'], rows=[('ロールの信頼ポリシー', '本番', '共通ツールのサービスロールによる引き受け'), ('sts:AssumeRole', '共通ツール', '本番のデプロイ用ロールの引き受け'), ('S3 のバケットポリシー', '共通ツール', '本番のロールによる読み取り'), ('KMS のキーポリシー', '共通ツール', '本番のアカウントによる復号'), ('iam:PassRole', '本番', 'CloudFormation に実行用のロールを渡す')], hi=0, d='''し ECR のイメージを使うときは、共通ツールアカウントのリポジトリポリシーで、本番のアカウントの pull も許可します。
し 失敗したときは、CloudTrail で AccessDenied のイベントを検索し、拒否されたアクションとプリンシパルを確認します。
ほ 同じアカウントの中では、IAM ポリシーとバケットポリシーのどちらかの許可で読み取れます。アカウントをまたぐときは、両方が必要です。
注 信頼ポリシーで共通ツールアカウントの root を指定すると、そのアカウントで sts:AssumeRole を持つすべてのロールが引き受けられます。'''),
 quiz=[('共通ツールのアカウントの CodePipeline から、本番のアカウントに CloudFormation でデプロイしたい。長期の認証情報は使わず、本番のアカウントが許可した操作だけを実行させたい。どうするか。', [('本番のアカウントにデプロイ用のロールを作り、CodePipeline のサービスロールの引き受けを許可する', '一時認証情報を使い、許可する操作は本番のロールのポリシーで決められます。'), ('本番の IAM ユーザーのキーを Secrets Manager に保存し、自動ローテーションを設定する', '保存は安全になりますが、長期の認証情報を使うことは変わりません。'), ('SCP で、共通ツールのアカウントに、本番の CloudFormation の操作を許可する', 'SCP は権限の上限を決めるポリシーで、許可は与えません。'), ('本番のリソースを、AWS RAM で共通ツールのアカウントに共有する', 'サブネットなどの共有の機能です。スタックを更新する権限は与えません。')], '別のアカウントへのデプロイは、対象のアカウントのロールを引き受けて行います。'), ('本番へのデプロイのアクションが、アーティファクトを取得できず AccessDenied で失敗する。ロールの引き受けとバケットポリシーは正しい。アーティファクトは aws/s3 のキーで暗号化されている。どう直すか。', [('カスタマーマネージドキーで暗号化し、キーポリシーで本番のアカウントの復号を許可する', 'AWS マネージドキーは、キーポリシーを変更できず、ほかのアカウントに許可できません。'), ('本番のロールのポリシーに、aws/s3 のキーに対する kms:Decrypt を追加する', 'ロールの側で許可しても、キーポリシーがほかのアカウントを許可していません。'), ('バケットポリシーに、s3:GetObjectVersion の許可を追加する', '読み取りは許可済みです。復号の許可がないことが原因です。'), ('S3 レプリケーションで、アーティファクトを本番のアカウントにコピーする', 'アクションは、パイプラインに設定したバケットを読み取ります。コピー先は使いません。')], 'アカウントをまたぐアーティファクトは、カスタマーマネージドキーで暗号化します。')]),

dict(skill='5.2.4',
 t='|Bedrock Evaluations| の点数で、生成 AI の公開を判定する',
 wrong='担当者が 5 問を目視して公開する',
 right='300 問の点数で合否を判定する',
 need='問い合わせの AI のモデルやプロンプトを、回答の品質を下げずに変更したい',
 cmp='''
 . | p=codepipeline:AWS CodePipeline／モデルの変更 | a=ecs:Amazon ECS／問い合わせの AI
 u-=users:担当者／5 問を目視 | c+=codebuild:AWS CodeBuild／点数で合否を判定 | e+=bedrock:Amazon Bedrock Evaluations／300 問を採点
 [cloud] p a c e
 - u>p 承認; p>a bad 誤った案内
 + p>c both 合否; c>e both; p>a 合格だけ''',
 prob='モデルを変更した後、当日出荷の締め切りを 3 時間遅く案内し、2 日間で 212 件の苦情が届いた',
 key='「生成 AI の出力を、公開の前に自動で検証する」→ Bedrock Evaluations の点数を、パイプラインの合否に使う',
 kw=('エージェントが正しいツールを選んだかを、公開の前に評価したい', 'AgentCore Evaluations', 'ツールの選択と引数の正確さを採点する'),
 d='''場 本番のキーを保存せずに、アカウントをまたいでデプロイできるようになりました。問い合わせの AI も、同じパイプラインで公開します。
場 AI の回答は、通常のテストでは合否を判定できません。担当者が 5 問の回答を見て承認し、当日出荷の締め切りの誤りを見落としました。
し 評価用モデルを使う評価では、質問・正解・回答を渡すと、Correctness などの指標ごとに点数が返ります。
し RAG の評価では、検索した文書の関連性と、回答の忠実度を分けて採点します。検索とモデルのどちらに原因があるかを判断できます。
ほ Bedrock Guardrails のコンテキストグラウンディングチェックは、実行中の回答を検査する機能です。変更の前後の品質は比較できません。
試 「新旧のモデルの品質を比較する」→ 同じデータセットで評価ジョブを 2 つ実行し、点数を比べます。''',
 fig=dict(title='検証環境の|300 問の回答を採点|し、合格なら公開する', g='''
 g=git:GitHub／プロンプトと設定 | p=codepipeline:AWS CodePipeline／ステージの実行 | . | a=ecs:Amazon ECS／本番の問い合わせの AI
 . | b=codebuild:AWS CodeBuild／回答の収集と判定 | . | t=ecs:Amazon ECS／検証の問い合わせの AI
 . | s=s3:Amazon S3／質問・正解・回答 | e=bedrock:Amazon Bedrock Evaluations／評価用モデルで採点 | .
 [cloud] * -g [acct 共通ツールアカウント] p b s e [acct 通販アカウント] a [acct 検証アカウント] t
 g>p 1; p>b; b>t 2 both; b>s 3; b>e; s>e 4 both; p>a 5''', steps=['プロンプト・モデル ID・検索の設定を GitHub で管理し、変更をマージするとパイプラインが始まります。', 'CodeBuild が、検証アカウントの問い合わせの AI に 300 問を送り、回答を受け取ります。', '質問・正解・回答を JSONL 形式で S3 に保存し、評価ジョブを開始します。', 'Bedrock Evaluations が、評価用モデルで正確さと忠実度を採点し、結果を S3 に保存します。', 'CodeBuild が点数を判定し、合格した場合だけ、CodePipeline が本番にデプロイします。'], d='''し 評価ジョブには、先に集めた回答を渡せます。検証環境のアプリの回答を渡すと、プロンプト・検索・モデルを合わせた品質を評価できます。
し 1 つの評価ジョブで使える質問は、1,000 件までです。それより多いときは、ジョブを分けます。
ほ 応答の形式と時間は、評価ジョブではなく、CodeBuild の通常のテストで判定します。
試 「評価は合格なのに、本番で苦情が増える」→ 本番で多い質問が、データセットに含まれているかを確認します。
注 評価用モデルの推論にも料金がかかります。AI に関係のない変更では、ステージの条件で評価をスキップします。'''),
 code=dict(title='|しきい値と前のバージョンの点数|で、合否を判定する', sec='Python ・ AWS CodeBuild', cap='評価ジョブの点数が低いときに、ビルドを失敗にして公開を中止する関数', lang='python', src='''FLOOR = {"Correctness": 0.85, "Faithfulness": 0.90,
         "Harmfulness": 0.02}
MAX_DROP = 0.02

def gate(new, old):
    problems = []
    for name, floor in FLOOR.items():
        if name == "Harmfulness":           # 低いほど安全
            if new[name] > floor:
                problems.append(f"{name}={new[name]:.2f}")
            continue
        if new[name] < floor:
            problems.append(f"{name}={new[name]:.2f}")
        elif new[name] < old[name] - MAX_DROP:
            problems.append(f"{name} が前のバージョンより低下")
    if problems:
        raise SystemExit("公開を中止: " + ", ".join(problems))
    print("評価に合格しました")''', marks=[(1, '0.85', '合格の最低点です。誤った回答が業務に与える影響の大きさで決めます。'), (3, 'MAX_DROP', '採点の点数は実行のたびに少し変わるため、0.02 までの低下を許します。'), (14, 'old', '最低点を超えていても、前のバージョンより低ければ不合格にします。')], d='''し `raise SystemExit` に文字列を渡すと、終了コードは 1 になります。CodeBuild のビルドが失敗し、後のステージには進みません。
し 評価ジョブの結果は、質問ごとの点数が S3 に出力されます。平均を計算してから、この関数に渡します。
ほ 平均だけでは、一部の種類の質問の低下を見落とします。データセットに category を付けると、種類ごとの点数を確認できます。
注 評価用モデルを変えると、点数も変わります。前のバージョンの点数は、同じ評価用モデルで取り直します。'''),
 table=dict(title='生成 AI の評価の方法を、|評価する内容|で選ぶ', cols=['評価する内容', '評価の方法', '指標の例'], rows=[('出力の形式・応答時間', 'CodeBuild のテスト', 'JSON の形式・3 秒以内'), ('回答の正確さ・有用性', 'Bedrock Evaluations（評価用モデル）', 'Correctness・Helpfulness'), ('検索と、文書への忠実度', 'Bedrock Evaluations（RAG の評価）', 'ContextRelevance・Faithfulness'), ('エージェントのツールの選択', 'AgentCore Evaluations', 'ToolSelectionAccuracy'), ('文体・表現の好み', 'Bedrock Evaluations（人による評価）', '5 段階の評価・2 つの比較')], hi=2, d='''し 1 つの評価ジョブに設定できる指標は 25 個までです。自社で定義するカスタム指標は、10 個まで使えます。
ほ 人による評価は、文体や表現の好みの確認に向きますが、時間がかかります。変更のたびの判定には、評価用モデルを使います。
試 「有害な回答を、実行中に止める」→ 評価ではなく、Bedrock Guardrails です。
注 評価用モデルの採点にも誤りがあります。人が採点した回答と比べ、同じ傾向になることを確認してから使います。'''),
 quiz=[('ナレッジベースを使う RAG のアプリで、モデルを変更する。回答が検索した文書に基づくか、内容が正しいかを 500 問で確認し、しきい値より低ければパイプラインを止めたい。どうするか。', [('Bedrock Evaluations の RAG の評価を実行し、忠実度と正確さの点数で判定する', '同じ 500 問で変更のたびに採点し、点数で合否を判定できます。'), ('Bedrock Evaluations のプログラムによる自動評価で、有害性と堅牢性を判定する', '検索した文書に基づくかは判定できません。'), ('Bedrock Guardrails のコンテキストグラウンディングチェックを、本番で有効にする', '実行中の回答をブロックする機能です。公開の前の合否は決められません。'), ('CloudWatch で、検証環境の InvocationLatency とエラー率を確認する', '応答の速さと失敗の数は分かりますが、回答の内容は判定できません。')], 'RAG の回答の品質は、Bedrock Evaluations の RAG の評価で、公開の前に採点します。'), ('生成 AI の評価の点数は合格なのに、本番では配送の締め切りの誤った回答が増えた。評価用のデータセットを調べると、配送の質問が 1 問もなかった。どう直すか。', [('本番の質問の割合に合わせてデータセットを作り直し、誤った回答の質問と正解を追加し続ける', '本番で多い質問の品質が点数に表れ、同じ誤りを公開の前に検出できます。'), ('Correctness のしきい値を、0.85 から 0.95 に上げる', '配送の質問がないので、しきい値を上げても誤りを検出できません。'), ('評価用モデルを、より性能の高いモデルに変更する', '採点は正確になりますが、データセットにない質問は採点されません。'), ('評価ジョブを、変更のときに加えて毎晩実行する', '同じ質問の採点を繰り返すだけです。配送の質問の誤りは分かりません。')], '評価のデータセットは、本番の質問に合わせて更新し続けます。')]),

dict(skill='5.2.5',
 t='|ECS のカナリアデプロイ|で、異常なら自動でロールバックする',
 wrong='すべてのタスクを一度に入れ替える',
 right='10% から始め、アラームで戻す',
 need='注文のサービスの新しいバージョンを一部のリクエストで確認し、異常なら自動で戻したい',
 cmp='''
 u=users:お客様 | l=alb:Application Load Balancer／振り分け | n=ecs:Amazon ECS／新しいバージョン | w+=cloudwatch:CloudWatch アラーム／税額の差
 . | . | o+=ecs:Amazon ECS／前のバージョン | .
 - u>l; l>n bad 100%
 + u>l; l>n 10%; l>o 90%; n>w; w>o dash 戻す''',
 prob='消費税の計算を誤ったバージョンを全員に公開し、気付いて前のバージョンに戻すまでの 45 分間に、1,900 件の注文で税額を誤った',
 key='「一部のリクエストで確認し、異常なら自動で戻す」→ ECS のカナリアデプロイと、CloudWatch アラームによるロールバック',
 kw=('停止なしで全リクエストを一度に切り替え、すぐに戻せるようにしたい', 'ECS のブルー/グリーンデプロイ', '割合を分けて確認するなら、カナリア'),
 d='''場 問い合わせの AI は、評価の点数で公開を判定できるようになりました。次に問題が起きたのは、注文のサービスです。
場 消費税の計算を誤ったバージョンが、テストに合格して全員に公開されました。気付くまでに 20 分、停止した前のバージョンをデプロイし直すのに 25 分かかりました。
し カナリアデプロイは、新旧のタスクを同時に動かし、ロードバランサーの重みで割合を変えます。戻すときは、重みを変えるだけです。
し 計算の誤りは、エラー率には表れません。税額の差などの業務の値を、カスタムメトリクスとして CloudWatch に送ります。
ほ ローリングデプロイのサーキットブレーカーは、タスクが正常に起動しないときに戻す機能です。起動した後の計算の誤りでは動きません。
試 「10% ずつ、同じ間隔で移す」→ リニア、「一部で確認し、残りを一度に移す」→ カナリアです。''',
 fig=dict(title='前のタスクを残し、|10% のリクエスト|で新しいタスクを確認する', g='''
 . | t=lambda:AWS Lambda／税額のテスト | c=ecs:Amazon ECS／カナリアデプロイの制御 | .
 u=users:お客様 | l=alb:Application Load Balancer／本番用とテスト用のリスナー | n=ecs:Amazon ECS／新しいタスク | w=cloudwatch:CloudWatch アラーム／エラー率と税額の差
 . | . | o=ecs:Amazon ECS／前のタスク | .
 [cloud] t c l n w o [acct 通販アカウント] t c l n w o
 c>n 1; c>t; t>l 2; u>l; l>n 3 10%; l>o 90%; n>w 4; w>c 5 dash 戻す''', steps=['ECS が、前のタスクを残したまま、新しいタスクを起動します。', 'ライフサイクルフックの Lambda 関数が、テスト用リスナーから注文を送り、税額を確認します。', 'テストに合格すると、本番のリクエストの 10% だけを、新しいタスクに送ります。', '10 分間、ターゲットグループごとのエラー率と、税額の差をアラームで監視します。', 'アラームが鳴ると、ECS が重みを前のタスクに戻します。鳴らなければ、100% に切り替えます。'], d='''し フックの Lambda 関数は、hookStatus に SUCCEEDED か FAILED を返します。FAILED のときは、ECS がデプロイをロールバックします。
し 100% に切り替えた後も、ベイク時間の 15 分は前のタスクを残します。この間にアラームが鳴ると、すぐに戻せます。
ほ 担当者の確認を待つときは、PAUSE のフックを使います。ContinueServiceDeployment の API を呼び出すと、デプロイを再開します。
注 カナリアの間は新旧のタスクが同時に動くので、タスクのコストが一時的に最大 2 倍になります。vCPU のクォータも確認します。
注 変更から本番のデプロイの開始まで 28 分です。カナリアの 10 分とベイク時間の 15 分は、その後にかかります。'''),
 code=dict(title='|カナリアデプロイとロールバック|を、サービスに設定する', sec='YAML ・ AWS CloudFormation', cap='10% で 10 分間確認し、アラームが鳴ると前のバージョンに戻す、ECS サービスの定義（抜粋）', lang='yaml', src='''OrderService:
  Type: AWS::ECS::Service
  Properties:
    DeploymentController: { Type: ECS }
    DeploymentConfiguration:
      Strategy: CANARY
      CanaryConfiguration:
        CanaryPercent: 10
        CanaryBakeTimeInMinutes: 10
      BakeTimeInMinutes: 15
      Alarms:
        AlarmNames: [ order-5xx, tax-mismatch ]
        Enable: true
        Rollback: true
      LifecycleHooks:
        - HookTargetArn: !GetAtt SmokeTest.Arn
          RoleArn: !GetAtt HookRole.Arn
          LifecycleStages: [ POST_TEST_TRAFFIC_SHIFT ]
    # LoadBalancers に、2 つ目のターゲットグループも設定する''', marks=[(6, 'CANARY', 'ほかに ROLLING・BLUE_GREEN・LINEAR を指定できます。'), (12, 'tax-mismatch', 'エラーにならない計算の誤りを、税額の差のアラームで検出します。'), (18, 'POST_TEST', '本番のリクエストを送る前に、Lambda 関数でテストします。')], d='''し `CanaryPercent` の既定は 5%、`CanaryBakeTimeInMinutes` の既定は 10 分です。`BakeTimeInMinutes` は、100% に切り替えた後の監視の時間です。
し 2 つ目のターゲットグループと、本番用・テスト用のリスナールールは、`AdvancedConfiguration` に指定します。
ほ CodeDeploy で ECS のブルー/グリーンデプロイを行うときは、DeploymentController を CODE_DEPLOY にし、AppSpec ファイルを用意します。
注 CloudFormation でのデプロイは、全体で 36 時間までです。カナリアとベイク時間の合計を、これより短くします。'''),
 table=dict(title='デプロイ方法を、|影響の範囲・戻す速さ・コスト|で選ぶ', cols=['デプロイ方法', '影響を受ける範囲', '戻す速さ', '追加のコスト'], rows=[('一括', '全員', '遅い（再デプロイ）', 'なし'), ('ローリング', '少しずつ広がる', '遅い（逆順の入れ替え）', '少ない'), ('ブルー/グリーン', '切り替えの後は全員', '数秒', '一時的に 2 倍'), ('カナリア', '最初は 10% など', '数秒', '一時的に 2 倍'), ('リニア', '10% ずつ広がる', '数秒', '2 倍の時間が長い')], hi=3, d='''し ローリングデプロイで同時に入れ替えるタスクの数は、minimumHealthyPercent と maximumPercent で決まります。
ほ Lambda 関数では、エイリアスの重みを CodeDeploy が変えます。カナリアとリニアを選べ、アラームで前のバージョンに戻します。
試 「追加のコストを抑える」→ ローリング、「すぐに戻す」→ ブルー/グリーンかカナリアです。
注 「数秒」で戻せるのは、前のタスクが動いている間だけです。ベイク時間の後は、前のリビジョンを再デプロイします。'''),
 quiz=[('Amazon ECS のサービスの新しいバージョンを、最初は 5% のリクエストだけで確認したい。15 分間エラーが増えなければ残りを切り替え、増えたら自動で前のバージョンに戻す。どうするか。', [('ECS のカナリアデプロイを設定し、CloudWatch アラームによるロールバックを有効にする', '割合と確認の時間を設定でき、前のタスクが動いたままなので、すぐに戻せます。'), ('ECS のブルー/グリーンデプロイを設定し、ベイク時間を 15 分にする', '自動で戻せますが、最初から 100% のリクエストが新しいバージョンに届きます。'), ('ローリングデプロイを設定し、デプロイサーキットブレーカーを有効にする', '5% で止めて確認できません。起動に失敗したタスクだけが、ロールバックの条件です。'), ('Route 53 の加重ルーティングで、2 つのサービスに 5% と 95% で振り分ける', 'レコードの変更が必要で、DNS のキャッシュのため、すぐには戻りません。')], '一部で確認してから全部を切り替え、自動で戻すなら、カナリアデプロイです。'), ('ECS のカナリアデプロイで、新しいバージョンの割合は 5%、そのエラー率は 60% だった。しかし、サービス全体のエラー率が 5% を超えると鳴るアラームは鳴らず、ロールバックしなかった。どう直すか。', [('ターゲットグループごとのエラー率のアラームを作り、デプロイに設定する', '全体では約 3% ですが、新しいバージョンのターゲットグループでは 60% になり、検出できます。'), ('カナリアの確認の時間を、10 分から 60 分に延ばす', '全体のエラー率は約 3% のままなので、時間を延ばしてもアラームは鳴りません。'), ('アラームの評価の期間を、5 分から 1 分に短くする', '早く判定できますが、しきい値の 5% を超えないことは変わりません。'), ('カナリアの割合を、5% から 2% に下げる', '影響は減りますが、全体のエラー率はさらに低くなり、検出できません。')], 'カナリアのアラームは、サービス全体ではなく、ターゲットグループごとに作ります。')]),

dict(skill='5.2.5',
 t='|列の追加・移行・削除|を分け、データベースの変更を公開する',
 wrong='列名の変更とアプリを同時に公開する',
 right='列を追加し、古い列は後で削除する',
 need='注文の表の列名を停止なしで変更し、アプリをいつでも前のバージョンに戻したい',
 cmp='''
 n=ecs:Amazon ECS／新しいバージョン | d-=aurora:Amazon Aurora／列名を変更 & d2+=aurora:Amazon Aurora／新旧の列 | b+=batch:AWS Batch／過去の行のコピー
 o=ecs:Amazon ECS／前のバージョン | . | .
 - n>d; o>d bad 列がない
 + n>d2 両方の列; o>d2 古い列; b>d2''',
 prob='列名を変更した後にアプリをロールバックしたところ、前のバージョンが古い列を読み取れず、注文が 40 分間止まった',
 key='「表の変更を含むデプロイでも、ロールバックできる」→ 後方互換性のある変更を、追加・移行・削除に分けて公開する',
 kw=('再デプロイせずに、新しい機能を一部の会員だけに公開したい', 'AWS AppConfig の機能フラグ', 'アラームが鳴ると、設定を自動で戻せる'),
 d='''場 アプリは、アラームで自動でロールバックできるようになりました。税額の誤りの再発を防ぐため、注文の表の列名を tax から tax_yen に変えました。
場 アプリに別の不具合が見つかり、ロールバックすると、前のバージョンは tax 列を読み取れず、すべての注文が失敗しました。
し カナリアデプロイの間は、新旧のバージョンが同じ表を使います。どちらのバージョンも動く表の定義が必要です。
し 列の追加（expand）、データの移行、古い列の削除（contract）を別々に公開する方法を、expand and contract パターンと呼びます。
ほ RDS のブルー/グリーンデプロイは、エンジンのバージョンの更新などに使います。新旧のアプリが使う列の違いは、解決しません。
試 「古い列を削除した後に、アプリを戻したい」→ 戻せません。前のバージョンに戻さないと決まってから、削除します。''',
 fig=dict(title='表の変更を|3 段階|に分け、アプリを戻せる状態を保つ', g='''
 p=codepipeline:AWS CodePipeline／3 段階の公開 | . | m=ecs:Amazon ECS／DDL を実行するタスク | .
 . | f=appconfig:AWS AppConfig／読み取る列のフラグ | a=ecs:Amazon ECS／注文のサービス | d=aurora:Amazon Aurora／注文の表
 . | . | b=batch:AWS Batch／過去の行のコピー | .
 [acct 共通ツールアカウント] p [acct 通販アカウント] m f a d b
 p>m 1; m>d 5; a>d 2; b>d 3; a>f 4 dash''', steps=['追加：DDL を実行するタスクが、NULL を許可する tax_yen 列を追加します。前のバージョンも動きます。', '移行：新しいバージョンは、tax 列と tax_yen 列の両方に書き込み、tax 列を読み取ります。', '移行：AWS Batch のジョブが、過去の行を 1 万行ずつコピーし、2 つの列の差を数えます。', '差が 0 件なら、注文のサービスが AppConfig のフラグを取得し、読み取る列を tax_yen に変えます。', '削除：2 週間後に tax 列への書き込みをやめ、DDL を実行するタスクが tax 列を削除します。'], d='''し AppConfig の環境に CloudWatch アラームを設定すると、フラグの変更の後に異常があれば、前の設定に自動で戻します。
し 両方の列への書き込みは、1 つのトランザクションで行います。片方だけが更新されることを防ぎます。
ほ 環境変数で読み取る列を切り替えると、変更のたびにタスクの入れ替えが必要です。
試 「各タスクの起動のときに DDL を実行し、デプロイが止まる」→ 同時に実行された DDL が、ロックを待っています。パイプラインで 1 回だけ実行します。'''),
 code=dict(title='過去の行を、|1 万行ずつ新しい列にコピー|する', sec='SQL ・ Aurora PostgreSQL', cap='停止なしで列を追加し、過去の行をコピーして、2 つの列の差を数える SQL', lang='sql', src='''-- 追加：NULL を許可する列なので、前のバージョンも動く
SET lock_timeout = '2s';
ALTER TABLE orders ADD COLUMN tax_yen bigint;

-- 移行：過去の行を 1 万行ずつ、更新が 0 行になるまで繰り返す
WITH batch AS (
  SELECT id FROM orders
  WHERE tax_yen IS NULL AND tax IS NOT NULL
  ORDER BY id LIMIT 10000
  FOR UPDATE SKIP LOCKED
)
UPDATE orders o SET tax_yen = o.tax
FROM batch b WHERE o.id = b.id;

-- 読み取る列を切り替える前：2 つの列の差が 0 件かを確認する
SELECT count(*) FROM orders
WHERE tax_yen IS DISTINCT FROM tax;''', marks=[(2, 'lock_timeout', '2 秒でロックを取得できなければ、中止します。'), (10, 'SKIP LOCKED', '注文の処理がロックしている行を、飛ばします。'), (17, 'DISTINCT', '片方だけが NULL の行も、差として数えます。')], d='''し `lock_timeout` がないと、ALTER TABLE がロックを待つ間、後から来た注文の処理も待ちます。
し 1 万行ごとにコミットすると、ロックの時間が短くなり、失敗しても途中から再開できます。
ほ デフォルト値のない列の追加は、表の全行を書き換えません。列の型の変更は、全行を書き換えることがあり、その間は表をロックします。
注 `SKIP LOCKED` で飛ばした行は、次の繰り返しでコピーします。更新が 0 行になっても、最後に差の件数を確認します。'''),
 table=dict(title='変更の種類ごとに、|公開と戻し方|を選ぶ', cols=['変更の種類', '公開の方法', '戻す方法'], rows=[('列の追加', 'NULL を許可して追加', '新しい列を使わない'), ('列名・型の変更', '追加・移行・削除に分ける', '削除の前ならアプリを戻す'), ('エンジンのバージョンの更新', 'RDS ブルー/グリーンデプロイ', '切り替えの前なら中止'), ('機能の公開', 'AppConfig の機能フラグ', 'フラグを無効にする'), ('Lambda 関数の更新', 'CodeDeploy とエイリアス', 'エイリアスの重みを戻す')], hi=1, d='''し RDS のブルー/グリーンデプロイの切り替えによる停止は、単一リージョンの構成なら、通常 5 秒以内です。接続先のエンドポイントは変わりません。
し 切り替えのタイムアウトは既定で 300 秒です。超えると、変更を戻して中止します。
ほ Aurora のクローンは、テストに使うコピーです。作成した後の本番の変更は、クローンに反映されません。
注 切り替えの後は、新しい環境への書き込みが前の環境に反映されません。切り替えの後に戻す場合の方法は、先に準備します。'''),
 quiz=[('Amazon ECS のカナリアデプロイで公開するアプリが、Aurora PostgreSQL の列の型を変更する。停止は許されず、問題があればアプリをいつでも前のバージョンに戻したい。どうするか。', [('新しい型の列を追加して両方の列に書き込み、古い列は後のデプロイで削除する', '新旧のバージョンが同じ表で動くので、カナリアの間も、切り替えの後も戻せます。'), ('デプロイの直前に ALTER TABLE で型を変更し、戻すときに元の型に変更する', 'カナリアの間に前のバージョンが動きません。型の変更は、表をロックします。'), ('Aurora のクローンで型を変更し、新しいバージョンだけをクローンに接続する', 'クローンの後の書き込みは共有されず、注文のデータが 2 つに分かれます。'), ('RDS ブルー/グリーンデプロイで型を変更し、カナリアの開始と同時に切り替える', 'データベースは一度に切り替わるので、前のバージョンのタスクが動かなくなります。')], '表の変更は、新旧のアプリが動く追加から始め、削除は最後に行います。'), ('RDS for MySQL のメジャーバージョンを更新する。本番と同じデータで先にテストし、停止は 1 分以内にしたい。アプリの接続先は変えず、運用の負担を最小にするには、どうするか。', [('RDS のブルー/グリーンデプロイでグリーン環境を更新してテストし、切り替える', '本番の変更を反映したままテストでき、エンドポイントの名前も変わりません。'), ('マルチ AZ の DB インスタンスで、メジャーバージョンをインプレースで更新する', '更新の間は、プライマリとスタンバイの両方が停止します。先にテストもできません。'), ('リードレプリカを先に更新し、テストした後にプライマリに昇格する', '停止は短くできますが、昇格と、アプリの接続先の変更を自分で行います。'), ('新しいバージョンの DB インスタンスを作り、AWS DMS で継続的にレプリケーションする', '停止は短くできますが、タスクの構築と監視、接続先の変更が必要です。')], 'エンジンのバージョンの更新は、RDS のブルー/グリーンデプロイで停止を短くします。')])]
SERVICES = [('codepipeline', 'AWS CodePipeline', 'ビルドから本番までのステージ・承認・ロールバックを管理'),
 ('codebuild', 'AWS CodeBuild', 'ビルドとテストを、サーバーの管理なしで実行'),
 ('inspector', 'Amazon Inspector', 'コードとイメージの脆弱性を、公開の前後で検査'),
 ('signer', 'AWS Signer', 'パイプラインで作ったイメージに署名'),
 ('bedrock', 'Amazon Bedrock Evaluations', '生成 AI の回答を、同じ質問で採点'),
 ('ecs', 'Amazon ECS', 'カナリアデプロイと自動ロールバック'),
 ('codedeploy', 'AWS CodeDeploy', 'EC2 と Lambda のデプロイを段階的に切り替え'),
 ('appconfig', 'AWS AppConfig', '読み取る列と機能を、フラグで切り替え')]
SOURCES = ['https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html|CodePipeline：クロスアカウントのパイプライン',
 'https://docs.aws.amazon.com/codepipeline/latest/userguide/action-reference-InspectorScan.html|CodePipeline：InspectorScan アクション',
 'https://docs.aws.amazon.com/inspector/latest/user/scanning-cicd.html|Inspector：CI/CD でのスキャン',
 'https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html|ECR：マネージド署名',
 'https://docs.aws.amazon.com/eks/latest/userguide/image-verification.html|EKS：コンテナイメージの署名の検証',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html|Amazon Bedrock Evaluations',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/canary-deployment.html|ECS：カナリアデプロイ',
 'https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments-overview.html|RDS：ブルー/グリーンデプロイ',
 'https://docs.aws.amazon.com/appconfig/latest/userguide/what-is-appconfig.html|AWS AppConfig']
