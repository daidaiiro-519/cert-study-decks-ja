# -*- coding: utf-8 -*-
"""DOP-C02 分野1 その2（タスク 1.2：自動テストの組み込み）の原稿。"""
META = dict(gl_per=10,
 id='dop-1b',
 task='1.2',
 title='自動テスト',
 part_title='分野1 その2',
 task_ja='CI/CD パイプラインに、自動テストを組み込む',
 hero=('速いテストから、', '順に止める'),
 hero_sub='AWS CodeBuild・AWS CodePipeline・AWS Step Functions・AWS Lambda・AWS Fargate・AWS Device Farm・CloudWatch Synthetics',
 intro='パイプラインは 42 分で動きますが、リリース前の手作業のテストに 3 日かかります。不具合の 6 割は本番で見つかります。テストを自動にし、パイプラインに組み込みます。',
 how_title='自動テストは、|マージ前 → 検証環境 → 本番|の順に設計する',
 how=[('1. マージ前', 'blue', 'git:プルリクエスト|作成と更新 -> codebuild:AWS CodeBuild|単体テスト', ['プルリクエストのたびに、単体テストを実行します。', 'カバレッジが 80% 未満なら不合格にします。', '終了コードが 0 以外なら、マージできません。']), ('2. 検証環境', 'purple', 'sfn:AWS Step Functions|注文の結合テスト -> fargate:AWS Fargate|負荷テスト', ['注文から配送まで、連携を確認します。', 'セールの約 3 倍のリクエストを送信します。', '実機 20 台で、購入の画面を確認します。']), ('3. 本番', 'green', 'synthetics:canary|購入の操作 -> cloudwatch:アラーム|連続の失敗', ['購入の操作を、5 分ごとに外部から確認します。', '2 回続けて失敗したら、担当に通知します。', '直後の失敗なら、自動でロールバックします。'])],
 goal='不具合の 9 割をリリース前に検出できる構成',
 back='7 つの間違いを直した構成',
 closing=('合否は終了コードで決め、', '失敗した変更を止める'),
 rules=[('環境が要らないテストほど、先に実行する', '単体テストはプルリクエスト、結合・負荷は検証環境'), ('合否は、終了コードとしきい値で決める', 'pipefail・カバレッジ 80%・p99 で自動で判定する'), ('リリースの後も、canary で確認を続ける', '利用者がいない夜も、購入の操作を 5 分ごとに試す')],
 next='次は「分野1 その3・アーティファクト」（タスク 1.3）',
 terms={'canary': 'CloudWatch Synthetics で、Web サイトや API の操作を定期的に実行し、成功するかを確認するスクリプト', 'フォーク': 'ほかの人のリポジトリを、自分のアカウントにコピーして変更する GitHub の機能', 'ステータスチェック': 'GitHub で、テストの成否をコミットに表示する機能。成功をマージの必須条件にできる', 'フィルターグループ': 'CodeBuild の Webhook で、ビルドを開始するイベントやブランチの条件をまとめた設定', '受け入れテスト': '業務の要件を満たしているかを、利用する側の視点で確認するテスト', 'UI テスト': 'ブラウザやアプリの画面を自動で操作し、表示と動作を確認するテスト', '行カバレッジ': 'テストで実行されたコードの行の割合', '分岐カバレッジ': 'if などの条件の、成立する場合と成立しない場合の両方を実行した割合', 'pipefail': 'bash の設定。パイプでつないだコマンドのどれかが失敗すると、全体を失敗にする', 'post_build': 'CodeBuild の buildspec で、build の後に実行するフェーズ。build が失敗しても実行される', 'DLT': 'Distributed Load Testing on AWS。Fargate のタスクから大量のリクエストを送る、AWS のソリューション', 'RunOrder': 'ステージの中でアクションを実行する順番。同じ番号のアクションは並列に実行される', 'デバイスプール': 'Device Farm で、テストに使う実機の種類と OS のバージョンを選んだ一覧', 'ステージの条件': 'CodePipeline の V2 で、ステージの前後にアラームなどのルールを確認し、停止やロールバックを行う機能', '負荷テスト': '想定する量のリクエストを送り、応答時間とエラー率が基準を満たすかを確認するテスト', 'ストレステスト': '想定を超える量まで負荷を増やし、どこで性能が下がるかを確認するテスト', 'スパイクテスト': '負荷を急に増やし、スケーリングが追いつくかを確認するテスト', 'ベンチマーク': '同じ条件で性能を測定し、前のバージョンと比較すること', '実機': 'エミュレーターではない、実際のスマートフォンやタブレット', 'ビジュアルモニタリング': 'canary の画面のスクリーンショットを、基準の画像と比較して差を検出する機能', 'シャード': 'テストのファイルを分割した 1 つ分。CodeBuild が、シャードごとに別の環境で並列に実行する', 'build-fanout': 'CodeBuild のバッチビルドの種類。同じ buildspec を複数の環境で実行し、テストを分割する', 'SIGTERM': 'プロセスに、正常な終了を求めるシグナル。終了コードは 143 になる', 'SIGKILL': 'プロセスを強制的に終了させるシグナル。終了コードは 137 になる', 'アクション': 'CodePipeline のステージの中で実行する、1 つの処理（ビルド・テスト・デプロイ・呼び出しなど）', 'マージ': 'プルリクエストの変更を、main などのブランチに取り込むこと', 'ベースライン': '比較の基準として登録した、合格した負荷テストの結果', 'リリース': '新しいバージョンを、利用者が使える状態にすること', 'フェーズ': 'CodeBuild のビルドを区切る単位。install・pre_build・build・post_build の順に実行する', 'ステージ': 'パイプラインで、ビルド・検証・本番などの工程ごとにアクションをまとめた単位', 'Duration': 'CodeBuild のメトリクス。ビルドにかかった時間を示す', 'InvokeFunction': 'Lambda 関数の実行を許可する IAM のアクション（lambda:InvokeFunction）', 'stopTimeout': 'ECS で、SIGTERM を送ってから SIGKILL で強制終了するまでの秒数', '静的解析': 'コードを実行せずに分析し、書き方の誤りや脆弱性を見つける方法', 'PutJobSuccessResult': 'Lambda 関数などが、処理の成功を CodePipeline に知らせる API', 'exitCode': 'ECS のタスクの情報に含まれる、コンテナの終了コード', 'デプロイ用ロール': '対象アカウントで、デプロイを許可した IAM ロール。ツールアカウントのパイプラインが引き受ける', 'ツールアカウント': 'パイプライン・ビルド・テストを実行する、CI/CD 専用の AWS アカウント', '検証環境': '本番と同じ構成で、リリースの前にテストを実行する環境。検証アカウントにある'},
 d_how='''章 タスク 1.2 で問われるのは、テストの種類と実行する段階、プルリクエストでのテスト、カバレッジ、終了コード、大規模な負荷テストです。
章 共通する考え方は「環境が要らないテストほど先に実行する」「合否は、終了コードとしきい値で自動で決める」です。
読 左の列から順に設計します。左の列で見つけた誤りほど、短い時間と低いコストで直せます。''',
 d_task='''章 単体・結合・受け入れ・UI・セキュリティ・負荷のテストを、パイプラインの適切な段階に配置します。
章 CodeBuild のテストと、Step Functions・Lambda・Device Farm の呼び出しを使い分けます。
章 終了コードとしきい値で合否を判定し、失敗した変更を本番に進めません。
読 ケース 1 が全体の計画、ケース 2〜4 がマージ前とビルドのテスト、ケース 5〜7 が検証環境と本番のテストです。''',
 goal_g='''
 . | b=codebuild:AWS CodeBuild／単体テストとカバレッジ#2,3 | d=devicefarm:AWS Device Farm／実機 20 台#7 | v=ec2:Amazon EC2／検証の通販の Web | .
 g=git:GitHub／通販の 6 アプリ | p=codepipeline:AWS CodePipeline／テストの段階#1 | c=codebuild:AWS CodeBuild／終了コードで判定#4 | . | .
 . | a=cloudwatch:CloudWatch アラーム／2 回続けて失敗#7 | l=fargate:AWS Fargate／負荷のタスク 40 個#6 | s=sfn:AWS Step Functions／注文の結合テスト#5 | o=ecs:Amazon ECS／検証の注文の API
 . | . | y=synthetics:CloudWatch Synthetics／購入の操作#7 | r=ec2:Amazon EC2／本番の通販の Web | .
 [acct ツールアカウント] b p a d c l y [acct 検証アカウント] v s o [acct 本番アカウント] r
 g>b both; g>p; p>d; d>v; p>c; c>l; l>v; p>s; s>o; p>r; y>r; y>a; a>p dash''',
 d_goal='''章 手作業のテストはなくなり、リリースは 2 週間に 1 回から毎日になりました。本番で見つかる不具合は、6 割から 1 割に減りました。
章 テストを実行するサービスはツールアカウント、テストの対象は検証アカウントにあります。
読 左の GitHub から始まります。上の段の CodeBuild がマージの前、中央の CodePipeline がマージの後のテストです。
読 検証アカウントのテストにすべて合格した変更だけを、下の段の本番アカウントにデプロイします。
読 canary とアラームは本番の外にあるので、本番アカウントの障害でも確認を続けられます。''',
 no=['URL', 'DNS', 'ソフトウェア', 'コマンド', '分類', '環境', '関連付け', 'ライフサイクル', 'ルーティング', 'インストール', 'イベント', 'インシデント', 'コンプライアンス', 'モニタリング', 'リクエスト', 'リージョン', 'ホスト', 'IAM', 'ポリシー', 'ロール', 'Git', 'Pipeline', 'サブネット', 'デプロイ', 'ビルド', 'バケット', 'バージョン', 'パッケージ', 'ホスト名', 'リポジトリ', '脆弱性', 'Docker', 'EC2', 'Auto Scaling', 'GitHub', 'Lambda 関数', 'main', 'push', 'イメージ', 'インスタンス', 'コンソール', 'タイムアウト', 'ブランチ', '環境変数', 'ユーザー', '起動', 'スケーリング', 'カナリア', 'グループ', 'メトリクス', 'ログの形式', 'XML'])
CASES = [
dict(skill='1.2.K1 1.2.K2',
 t='|CodePipeline のステージ|ごとに、実行するテストを決める',
 wrong='リリース前に手作業でテストする',
 right='段階ごとに自動テストを実行する',
 need='不具合をリリースの前に見つけ、テストの待ち時間も短くしたい',
 cmp='''
 d=users:通販の開発者 | p=codepipeline:カートのパイプライン | v=ecs:検証のカート
 m-=users:検証の担当者 | b+=codebuild:単体・結合・UI テスト | r=ecs:本番のカート
 [cloud] p v b r
 - d>p 2 週間分; p>v; m>v bad 3 日; p>r bad
 + d>p 毎日; p>v; p>b; b>v; p>r''',
 prob='リリース前の 3 日間に、画面の手作業のテストだけを行い、不具合の 6 割が本番で見つかっていた',
 key='「不具合を早い段階で見つける」→ 単体テストはビルドの段階、結合・UI・負荷テストは検証環境で実行する',
 kw=('UI テストが増え、パイプラインの時間が延びている', '単体テストを多くし、UI テストは主要な操作に絞る', 'UI テストは遅く、画面の小さな変更でも失敗しやすい'),
 d='''場 パイプラインは 42 分で動きます。しかし、リリースの前に、検証の担当者が 3 日かけて画面を操作します。リリースは 2 週間に 1 回です。
場 消費税の計算のような小さな誤りも、画面の操作まで見つかりません。2 週間前のコードなので、原因の特定にも時間がかかります。
し 単体テストは関数、結合テストは API や DB との連携、UI テストは画面の操作、受け入れテストは業務の要件を確認します。
し CodePipeline のテストのアクションが失敗すると、ステージは失敗になり、次のステージに進みません。
ほ 手動承認アクションは、業務の担当者による受け入れの判断など、自動化できない確認だけに使います。
試 「デプロイした環境が必要か」で段階を決めます。必要のないテストはデプロイの前、必要なテストは検証環境へのデプロイの後です。''',
 fig=dict(title='|静的解析と単体テスト|を先に実行し、合格した変更だけを進める', g='''
 g=git:GitHub／main ブランチ | u=codebuild:AWS CodeBuild／静的解析と単体テスト | s=codepipeline:AWS CodePipeline／検証ステージ | t=codebuild:AWS CodeBuild／結合テストと UI テスト | q=codepipeline:AWS CodePipeline／本番ステージ
 . | . | v=ecs:Amazon ECS／検証のカート | . | r=ecs:Amazon ECS／本番のカート
 [acct ツールアカウント] u s t q [box カートのパイプライン] u s t q [acct 検証アカウント] v [acct 本番アカウント] r
 g>u 1; u>s; s>v 2; s>t 3; t>v; t>q 4; q>r 5''', steps=['main が更新されると、パイプラインの最初のステージで、静的解析と 3,200 件の単体テストを実行します。', '合格した変更を、CodePipeline が検証アカウントのカートにデプロイします。', 'デプロイした環境で、結合テスト 240 件と UI テスト 30 件を並列に実行します。', '1 件でも失敗すると、検証ステージが失敗になり、本番ステージには進みません。', '合格した変更は、検証と同じイメージのまま、本番アカウントにデプロイします。'], d='''し 件数は、単体 3,200・結合 240・UI 30 です。小さく速いテストほど多くする考え方を、テストピラミッドといいます。
し セキュリティスキャンも段階で分けます。コードと依存関係のスキャンはデプロイの前、動作中のアプリへのスキャンは検証環境で実行します。
ほ 検証と本番で別々にビルドすると、テストに合格したイメージと、本番のイメージが一致しません。ビルドは 1 回だけ行います。
試 「失敗したテストだけをもう一度実行する」→ ステージの再試行で、失敗したアクションだけ（FAILED_ACTIONS）を選びます。
注 この時点の単体テストは、main へのマージの後に実行されます。プルリクエストでの実行は、ケース 2 で加えます。'''),
 code=dict(title='デプロイの後に、|2 つのテストを並列|に実行する検証ステージ', sec='YAML ・ AWS CodePipeline', cap='検証環境へのデプロイが終わってから、結合テストと UI テストを開始するステージの定義', lang='yaml', src='''- Name: Staging
  Actions:
    - Name: Deploy
      RunOrder: 1
      RoleArn: !Ref StagingDeployRoleArn
      ActionTypeId: { Category: Deploy, Owner: AWS,
                      Provider: ECS, Version: "1" }
      Configuration: { ClusterName: staging, ServiceName: cart }
    - Name: Integration
      RunOrder: 2
      ActionTypeId: { Category: Test, Owner: AWS,
                      Provider: CodeBuild, Version: "1" }
      Configuration: { ProjectName: shop-integration }
    - Name: Ui
      RunOrder: 2
      ActionTypeId: { Category: Test, Owner: AWS,
                      Provider: CodeBuild, Version: "1" }
      Configuration: { ProjectName: shop-ui }
  # InputArtifacts は省略''', marks=[(5, 'RoleArn', '検証アカウントのデプロイ用ロールです。パイプラインが引き受けて、ECS を更新します。'), (10, 'RunOrder: 2', 'RunOrder が 1 のデプロイが終わってから、テストを開始します。'), (15, 'RunOrder: 2', '番号が同じアクションは、並列に実行されます。')], d='''し RunOrder は 1〜999 の整数です。番号は連続していなくてもよく、小さい順に実行されます。
し CodeBuild は、ビルド用（Category: Build）とテスト用（Category: Test）のどちらのアクションにも使えます。
ほ 結合テストと UI テストを別のステージに分けると、順番に実行されます。並列にするには、同じステージで同じ番号にします。
注 並列のテストが同じ DB のデータを変更すると、結果が不安定になります。テストごとに、別の会員と商品を使います。'''),
 table=dict(title='テストの種類ごとに、|見つかる不具合と実行する段階|を比較する', cols=['種類', '見つかる不具合', '実行する段階', '時間の目安'], rows=[('静的解析・セキュリティスキャン', '脆弱性、コード内のシークレット', 'プルリクエスト', '1 分'), ('単体テスト', '関数の計算や分岐の誤り', 'プルリクエスト', '数分'), ('結合テスト', 'API や DB との連携の誤り', '検証環境', '約 10 分'), ('UI・受け入れテスト', '画面の操作や業務の要件の誤り', '検証環境', '10〜30 分'), ('負荷テスト', '応答時間の悪化、容量の不足', '検証環境（毎晩）', '約 1 時間')], hi=1, d='''し CodeBuild で実行するテストは、CodePipeline からも、プルリクエストの Webhook からも開始できます。同じプロジェクトの設定を再利用できます。
ほ 本番のカナリアデプロイや canary は、検証環境で再現できない不具合を見つける方法です。リリース前のテストの代わりにはなりません。
試 「シークレットがコードに含まれていないかを確認する」→ プルリクエストの段階です。マージすると、Git の履歴に残ります。
注 時間のかかる負荷テストを変更ごとに実行すると、パイプラインが混雑します。毎晩の実行に分けます。'''),
 quiz=[('小売業の会社は、リリース前の 3 日間に、担当者が画面を操作してテストする。不具合の多くが本番で見つかり、原因の特定にも時間がかかる。不具合をできるだけ早い段階で見つけ、リリースの間隔も短くするには、どうするか。', [('単体テストと静的解析を、変更のたびに CodeBuild で自動で実行する', '環境が要らないテストを先に自動化すると、変更した直後に誤りが分かります。'), ('画面の操作を UI テストで自動化し、リリースの直前にまとめて実行する', '自動になりますが、不具合が見つかるのは、リリースの直前のままです。'), ('本番の CloudWatch アラームを増やし、異常があればロールバックする', '利用者に影響が出た後の対応です。リリースの前には見つかりません。'), ('CodePipeline に手動承認アクションを追加し、テストの結果を確認する', '承認を待つ機能です。3 日のテストも、不具合が見つかる時期も変わりません。')], '環境が要らないテストから自動化し、変更のたびに実行します。'), ('CodePipeline の検証ステージに、ECS へのデプロイ、結合テスト、UI テストの 3 つのアクションがある。デプロイが終わる前に結合テストが始まり、失敗することがある。どう直すか。', [('デプロイの RunOrder を 1、2 つのテストの RunOrder を 2 にする', '小さい番号のアクションがすべて終わってから、次の番号を開始します。'), ('3 つのアクションの RunOrder を、同じ番号にそろえる', '同じ番号は並列に実行されます。デプロイの完了を待ちません。'), ('パイプラインの実行モードを、QUEUED に変更する', '実行どうしの順番を決める設定です。ステージの中の順番は変わりません。'), ('テストのアクションのタイムアウトを延ばす', '開始の順番は変わらないので、デプロイの途中でテストが始まります。')], 'ステージの中の順番は、アクションの RunOrder で決めます。')]),

dict(skill='1.2.1',
 t='|CodeBuild の Webhook|で、プルリクエストをテストする',
 wrong='main へのマージの後にテストする',
 right='プルリクエストでテストする',
 need='テストに失敗する変更のマージを防ぎ、協力会社の変更も安全にテストしたい',
 cmp='''
 u=users:開発者 40 人 | q+=git:プルリクエスト | b=codebuild:単体テスト
 . | m=git:main ブランチ | .
 [vendor GitHub] q m [cloud] b
 - u>m bad 先にマージ; m>b bad 週 9 回失敗
 + u>q; q>b both 結果; q>m 合格だけ''',
 prob='マージの後にテストしていたため、main のテストが週に 9 回失敗し、直るまで 40 人の作業が止まっていた',
 key='「プルリクエストのたびにテストを実行する」→ CodeBuild の Webhook と、PULL_REQUEST のイベントのフィルター',
 kw=('テストに失敗した変更のマージを、自動で防ぎたい', 'CodeBuild の結果を、GitHub の必須のステータスチェックにする', 'ReportBuildStatus を有効にし、結果を GitHub に返す'),
 d='''場 テストは段階ごとに自動になりました。しかし、単体テストは、main へのマージの後に実行されます。
場 テストが失敗すると、原因の変更を探して直すまで、ほかの開発者もマージできません。1 週間に 9 回起きていました。
し Webhook で選ぶイベントは、PULL_REQUEST_CREATED・PULL_REQUEST_UPDATED・PULL_REQUEST_REOPENED です。
し 同じフィルターグループの条件はすべて満たす必要があります。グループを複数書くと、どれか 1 つで開始します。
ほ CodePipeline の V2 のトリガーも、プルリクエストで開始できます。検証環境へのデプロイまで自動で確認するときに使います。
試 「CodeCommit のプルリクエストでテストする」→ EventBridge のルールでイベントを受け、CodeBuild のビルドを開始します。''',
 fig=dict(title='|マージの前|にテストし、フォークの変更は承認の後に実行する', g='''
 d=users:開発者／変更を作成 | q=git:GitHub／プルリクエスト | w=tag:Webhook の条件／イベントとブランチ | b=codebuild:AWS CodeBuild／静的解析と単体テスト
 x=users:協力会社／フォークから送信 | m=git:GitHub／main ブランチ | k=ci-check:コメントでの承認／フォークだけ | r=role:IAM ロール／テスト専用
 [vendor GitHub] q m [cloud] w k b r [acct ツールアカウント] w k b r
 d>q 1; x>q; q>w 2; w>b; w>k; k>b 3; r>b 4 dash; b>q 5 結果; q>m 6''', steps=['開発者が、main に向けたプルリクエストを作成します。更新したときも、同じテストを実行します。', 'GitHub が Webhook でイベントを送ります。CodeBuild が、イベントの種類とマージ先のブランチを確認します。', 'フォークからの変更は、社員がコメントで承認するまで、ビルドを開始しません。', 'ビルドはテスト専用のロールで実行します。本番のシークレットを読み取る権限はありません。', 'テストの結果を、プルリクエストのステータスとして GitHub に返します。', 'ステータスが成功になった変更だけを、main にマージできます。'], d='''し 承認できる人は `ApproverRoles` で、GitHub の権限（Write・Maintain・Admin など）から選びます。この権限を持つ人の変更は、承認なしで開始します。
し `HEAD_REF` は変更元、`BASE_REF` はマージ先のブランチです。`FILE_PATH` を使うと、変更したファイルでも絞れます。
ほ GitHub Actions のワークフローをそのまま使うなら、CodeBuild をランナーにします。イベントは WORKFLOW_JOB_QUEUED です。
試 「README だけの変更ではビルドしない」→ フィルターに `FILE_PATH` の条件を加え、`ExcludeMatchedPattern` で除外します。
注 フォークのテストのコードは、環境変数やロールの認証情報を読み取れます。承認の前に、buildspec とテストの変更も確認します。'''),
 code=dict(title='|プルリクエストのイベント|で、CodeBuild のビルドを開始する', sec='CloudFormation ・ AWS CodeBuild', cap='main に向けたプルリクエストをテストし、フォークの変更には承認を必須にするプロジェクトの定義', lang='yaml', src='''PrTest:
  Type: AWS::CodeBuild::Project
  Properties:
    ServiceRole: !GetAtt PrTestRole.Arn
    Source:
      Type: GITHUB
      Location: https://github.com/example/shop.git
      ReportBuildStatus: true
    Triggers:
      Webhook: true
      FilterGroups:
        - - { Type: EVENT, Pattern:
              "PULL_REQUEST_CREATED, PULL_REQUEST_UPDATED" }
          - { Type: BASE_REF, Pattern: "^refs/heads/main$" }
      PullRequestBuildPolicy:
        RequiresCommentApproval: FORK_PULL_REQUESTS
    # Artifacts・Environment は省略''', marks=[(8, 'ReportBuildStatus', '結果を GitHub に返します。必須のステータスチェックに指定できます。'), (14, 'BASE_REF', 'マージ先が main のプルリクエストだけを、テストの対象にします。'), (16, 'FORK_PULL_REQUESTS', 'フォークからの変更は、コメントで承認されるまで開始しません。')], d='''し フィルターの Pattern は、EVENT ではイベント名をカンマで区切り、BASE_REF などでは正規表現で書きます。
し GitHub への接続は、CodeConnections か個人アクセストークンで、先に登録します。
ほ `ALL_PULL_REQUESTS` は社員の変更にも承認を求め、`DISABLED` はすべて自動で開始します。
注 GitHub のブランチ保護で、このビルドのステータスを必須にします。設定しないと、失敗してもマージできます。'''),
 table=dict(title='CodeBuild のビルドの開始方法を、|実行したい時点|で選ぶ', cols=['実行したい時点', '使う機能', '主な用途'], rows=[('GitHub のプルリクエスト', 'CodeBuild の Webhook', 'マージの前のテスト'), ('main へのマージ', 'CodePipeline のトリガー', '検証環境と本番へのデプロイ'), ('CodeCommit のプルリクエスト', 'EventBridge のルール', 'AWS 内のリポジトリのテスト'), ('決まった時刻', 'EventBridge Scheduler', '毎晩の負荷テスト'), ('手動・スクリプト', 'StartBuild API', '不具合の再現と調査')], hi=0, d='''し EventBridge のルールは、CodeBuild のプロジェクトをターゲットに指定できます。Lambda 関数を間に置く必要はありません。
ほ Webhook は、GitHub・GitLab・Bitbucket のイベントを受け取る方法です。CodeCommit には使えません。
試 「ビルドの失敗を開発者に通知する」→ EventBridge のルールで、ビルドの状態の変化を受け、SNS に送ります。
注 同じ変更で、Webhook の PUSH と CodePipeline のトリガーの両方を設定すると、同じテストが 2 回実行されます。'''),
 quiz=[('GitHub のプルリクエストの作成と更新のたびに単体テストを実行し、失敗した変更は main にマージできないようにしたい。運用の負担は最小にする。どうするか。', [('CodeBuild の Webhook でプルリクエストを受け、結果を必須のステータスチェックにする', 'マージの前に結果が分かり、失敗した変更のマージを GitHub が拒否します。'), ('CodePipeline のトリガーで main への push を受け、失敗したらロールバックする', 'マージの後に実行されます。失敗する変更が main に入ります。'), ('CodeBuild の Webhook でプルリクエストを受け、結果を SNS でレビュー担当者に送る', '結果は届きますが、失敗した変更もマージできてしまいます。'), ('EventBridge Scheduler で、main のテストを 1 時間ごとに実行する', 'マージの後のテストです。失敗する変更を、最大 1 時間見つけられません。')], 'プルリクエストの Webhook と、必須のステータスチェックを組み合わせます。'), ('オープンソースのリポジトリで、フォークからのプルリクエストを CodeBuild で自動でビルドしている。悪意のある変更が buildspec を書き換え、サービスロールの権限を使うおそれがある。最も効果のある対策はどれか。', [('フォークの変更はコメントでの承認を必須にし、テスト用のロールを最小権限にする', '内容を確認してから実行し、実行しても使える権限を小さくできます。'), ('Webhook のフィルターで、マージ先を main に限定する', '悪意のある変更も、main に向けて作成できます。'), ('シークレットを、環境変数の平文から Secrets Manager の参照に変更する', '平文は避けられますが、サービスロールの権限で値を取得できます。'), ('ビルドのタイムアウトを、60 分から 5 分に短縮する', '5 分でも、認証情報の読み取りと外部への送信はできます。')], '外部の変更のビルドは、承認と最小権限の 2 つで保護します。')]),

dict(skill='1.2.4',
 t='|CodeBuild のレポート|で、カバレッジを判定する',
 wrong='テストの結果をログだけで確認する',
 right='カバレッジ 80% 未満を不合格にする',
 need='テストのない処理を見つけ、カバレッジが下がる変更のマージを防ぎたい',
 cmp='''
 q=git:プルリクエスト | b=codebuild:単体テスト | g-=logs:テストのログ & r+=codebuild:レポートグループ
 . | . | j+=lambda:80% の判定
 [cloud] b g r j
 - q>b 24 分; b>g bad 割合が不明
 + q>b 7 分; b>r 結果; r>j; j>q 合否''',
 prob='返金の消費税の計算を誤ったまま、本番にリリースした。この処理には、単体テストが 1 件もなかった',
 key='「単体テストの合否とカバレッジの推移を確認する」→ CodeBuild のテストレポートとレポートグループ',
 kw=('数千件の単体テストを、短い時間で終わらせたい', 'CodeBuild の並列テスト（build-fanout）', 'テストのファイルを分割し、複数の環境で同時に実行する'),
 d='''場 失敗する変更は、main に入らなくなりました。しかし、テストが確認するのは、テストを書いた処理だけです。
場 返金の処理にはテストがなく、端数の計算の誤りが本番に出ました。どの処理にテストがないかを、だれも把握していません。
し レポートグループは、buildspec の `reports` に名前とファイルの形式を書くと、最初のビルドで自動で作成されます。
し レポートは 30 日で期限切れになります。長く保存するときは、S3 へのエクスポートを設定します。
ほ CodeBuild のメトリクスは、ビルドの回数・時間・失敗を示します。テストごとの合否とカバレッジは、レポートで確認します。
試 「テストの結果を 1 年間保存する」→ レポートグループのエクスポート先に、S3 バケットを指定します。''',
 fig=dict(title='単体テストを|4 つのシャード|に分け、統合した結果で判定する', g='''
 q=git:GitHub／プルリクエスト | f=codebuild:AWS CodeBuild／バッチビルド | a=codebuild:AWS CodeBuild／シャード 1・2 | r=codebuild:AWS CodeBuild／レポートグループ | s=s3:Amazon S3／結果のファイル
 . | . | b=codebuild:AWS CodeBuild／シャード 3・4 | . | .
 . | . | e=eventbridge:Amazon EventBridge／シャードの終了 | l=lambda:AWS Lambda／80% の判定 | .
 [cloud] f a b r s l e [acct ツールアカウント] f a b r s l e
 q>f 1; f>a 2; f>b; a>r 3; b>r; r>s dash; b>e 4; e>l; r>l dash; l>q 5 合否''', steps=['プルリクエストの Webhook で、バッチビルドを開始します。', '3,200 件のテストをファイル単位で 4 つのシャードに分け、別の環境で同時に実行します。', 'CodeBuild が、4 つのシャードの合否とカバレッジを、1 つのレポートに統合します。', 'シャードのビルドが終わるたびに、EventBridge が Lambda 関数を実行します。', '関数は、全シャードの終了後に分岐カバレッジを取得し、80% 未満なら失敗のステータスを GitHub に返します。'], d='''し 24 分のテストは、4 並列で 7 分になりました。環境の準備の時間があるので、4 分の 1 にはなりません。
し EventBridge が受け取るのは、ビルドごとの CodeBuild Build State Change のイベントです。1 つのシャードの終了だけでは、判定できません。
し 関数は、BatchGetBuildBatches でバッチビルド全体の終了を確認します。終了前なら、エラーを返して再試行させます。
し 同じ API で統合したレポートの ARN を取得し、BatchGetReports でカバレッジを読み取ります。
し GitHub に合否を書き込むトークンは、Secrets Manager に保存します。
ほ 並列にしないビルドでは、Jest などのテストのツールにしきい値を設定するだけで足ります。下回ると、終了コードが 0 以外になります。
注 シャードの中でしきい値を判定すると、分割したテストだけのカバレッジになり、実際より低い値で失敗します。'''),
 code=dict(title='テストを 4 つに分割し、|合否とカバレッジのレポート|を作成する', sec='buildspec.yml ・ AWS CodeBuild', cap='build-fanout で単体テストを並列に実行し、2 種類のレポートを作成する buildspec', lang='yaml', src='''version: 0.2
batch:
  build-fanout:
    parallelism: 4
phases:
  install:
    commands: [ npm ci ]
  build:
    commands:
      - |
        codebuild-tests-run \\
          --files-search "codebuild-glob-search 'test/**/*.js'" \\
          --test-command "npx jest --ci --coverage" \\
          --sharding-strategy equal-distribution
reports:
  shop-unit:
    files: [ junit.xml ]
    file-format: JUNITXML
  shop-coverage:
    files: [ coverage/clover.xml ]
    file-format: CLOVERXML''', marks=[(4, 'parallelism', '同じ buildspec を、4 つの環境で同時に実行します。'), (14, 'sharding', 'テストのファイルを、4 つのシャードに同じ数ずつ分けます。'), (21, 'CLOVERXML', 'カバレッジの形式です。合否のレポートは、JUNITXML などを使います。')], d='''し `codebuild-tests-run` は、CodeBuild の環境に入っているコマンドです。環境ごとに、担当するシャードのファイルだけを `--test-command` に渡します。
し 分割の方法は、同じ数に分ける `equal-distribution` と、ファイルが増えても割り当てを変えにくい `stability` の 2 つです。
ほ `build-matrix` は、OS や言語のバージョンの組み合わせごとに、同じテストをすべて実行する種類です。テストは分割しません。
注 build-fanout は、バッチビルドで開始したときだけ有効です。Webhook の BuildType に、BUILD_BATCH を指定します。'''),
 table=dict(title='|CodeBuild のレポート|で、カバレッジと合格率を読み分ける', cols=['指標', '意味', '注意'], rows=[('行カバレッジ', '実行された行の割合', 'if の片側だけでも、その行は実行済みになる'), ('分岐カバレッジ', '条件の両方を実行した割合', '割引や返金の計算で重視する'), ('合格率', '成功したテストの割合', 'テストのない処理は、数字に表れない'), ('テストの時間', 'テストごとにかかった時間', '長いテストから、分割や見直しを行う')], hi=1, d='''し GetReportGroupTrend API で、PASS_RATE・DURATION・LINE_COVERAGE・BRANCH_COVERAGE などの推移を取得できます。
し 同じファイルを複数のシャードが実行したときは、行カバレッジが最も高いシャードの値が、統合したレポートに使われます。
試 「すべてのテストに合格しているのに、不具合が本番に出る」→ 合格率でなく、カバレッジを確認します。
注 カバレッジが 100% でも、結果を検証しないテストでは誤りを見つけられません。しきい値は、下がったことに気づくために使います。'''),
 quiz=[('CodeBuild で実行する単体テストについて、テストごとの合否と、カバレッジの推移をコンソールで確認したい。運用の負担が最も少ない方法はどれか。', [('buildspec の reports に、結果のファイルと形式を指定する', 'レポートグループに結果が集まり、推移をコンソールで確認できます。'), ('結果の XML を S3 に保存し、Athena のクエリで集計する', '集計できますが、テーブルの定義とクエリの作成・保守が必要です。'), ('CloudWatch の FailedBuilds と Duration のメトリクスを表示する', 'ビルド単位の指標です。テストごとの合否とカバレッジは含みません。'), ('ログにメトリクスフィルターを設定し、ダッシュボードを作成する', 'ログの形式に合わせたフィルターの作成と保守が必要です。')], 'テストの結果とカバレッジは、buildspec の reports でレポートにします。'), ('3,200 件の単体テストを、1 つの環境で 1 件ずつ実行し、24 分かかっている。テストは互いに依存しない。プルリクエストの待ち時間を最も短くできる方法はどれか。', [('CodeBuild の並列テストで、テストを複数の環境に分割する', '依存しないテストは、分割した環境の数に応じて短くなります。'), ('S3 のキャッシュに、依存関係のパッケージを保存する', 'インストールは速くなりますが、テストの 24 分は短くなりません。'), ('CodeBuild の同時に実行できるビルドの数を引き上げる', '別のビルドを同時に実行できます。1 回のテストは分割されません。'), ('build-matrix で、4 種類の環境を定義する', '4 つの環境で同じテストをすべて実行します。時間は短くなりません。')], '依存しない多数のテストは、build-fanout で分割して並列に実行します。')]),

dict(skill='1.2.3',
 t='|終了コード|で、テストの失敗をパイプラインに返す',
 wrong='tee の終了コードで合否を決める',
 right='pipefail でテストの失敗を返す',
 need='テストやジョブの失敗を、必ずパイプラインの失敗として扱いたい',
 cmp='''
 p=codepipeline:パイプライン | b=codebuild:失敗したテスト | k-=tag:終了コード 0／tee の結果 & n+=tag:終了コード 1／pipefail
 . | . | r=ecs:本番のカート
 - p>b; b>k bad; k>r bad 4 日間公開
 + p>b; b>n; n>r x 中止''',
 prob='テストの結果を「| tee」でファイルに保存したため、失敗しても成功と判定され、不具合のある変更が 4 日間、本番で動いていた',
 key='「テストが失敗したのに、ビルドは成功になる」→ コマンドの終了コードを確認し、bash の pipefail を設定する',
 kw=('build が失敗したのに、イメージが push された', 'post_build で成否を確認するか、on-failure: ABORT を指定', 'post_build は、build が失敗しても実行される'),
 d='''場 カバレッジは 83% になりました。ところが、テストに失敗した変更が、4 日前から本番で動いていました。
場 CodeBuild のログには失敗が残っています。しかし、ビルドの状態は「成功」で、だれも気づきませんでした。
し 終了コードは、プロセスが終わるときに返す数値です。CodeBuild は、コマンドが 0 以外を返すと、そのフェーズを失敗にします。
し シェルのパイプは、最後のコマンドの終了コードを返します。`npm test | tee` では、tee が成功すれば 0 です。
ほ `|| true` を付けたコマンドも、いつも 0 を返します。失敗を無視してよい、削除などの処理だけに使います。
試 「CodeBuild は成功するのに、テストは失敗している」→ パイプ・`|| true`・スクリプトの最後の `exit 0` を確認します。''',
 fig=dict(title='ビルドと ECS のタスクの|終了コード|で、パイプラインを止める', g='''
 e=ecr:Amazon ECR／カートのイメージ | b=codebuild:AWS CodeBuild／テストとビルド | . | . | .
 p=codepipeline:AWS CodePipeline／カートのパイプライン | m=codebuild:AWS CodeBuild／DB の変更を実行 | t=ecs:Amazon ECS／DB を変更するタスク | . | .
 . | . | v=eventbridge:Amazon EventBridge／タスクの停止 | n=sns:Amazon SNS／失敗の通知 | u=users:担当の開発者
 [cloud] p b e m n v t [acct ツールアカウント] p b e m [acct 検証アカウント] t v n
 p>b 1; b>e 2; p>m; m>t 3; t>m 4 exitCode dash; t>v 5; v>n; n>u''', steps=['テストのコマンドが 0 以外を返すと、build フェーズは失敗します。', 'build が失敗しても、post_build は実行されます。先頭で成否を確認し、成功のときだけイメージを push します。', '次の CodeBuild が検証アカウントのロールを引き受け、DB を変更する ECS のタスクを実行します。', 'タスクの停止を待ち、コンテナの exitCode を確認します。0 以外なら exit 1 を返し、パイプラインを止めます。', 'EventBridge が、終了コードが 0 以外のタスクの停止を受け取り、SNS で担当に通知します。'], d='''し `aws ecs run-task` は、タスクを開始できれば 0 を返します。`aws ecs wait tasks-stopped` で待ち、`describe-tasks` で exitCode を読み取ります。
し EventBridge のルールは、`ECS Task State Change` のイベントのうち、`lastStatus` が STOPPED で、コンテナの `exitCode` が 0 以外のイベントを選びます。
ほ ECS のサービスは、終了コードが 0 でも、停止したタスクを新しいタスクに入れ替えます。1 回だけの処理は、サービスでなく RunTask で実行します。
試 「デプロイは成功したが、DB の変更が反映されていない」→ RunTask の成功だけで判定していないかを確認します。
注 DB の変更は、アプリのデプロイの前に実行します。前のバージョンのアプリも動くように、列の追加と削除を別のリリースに分けます。'''),
 code=dict(title='|pipefail と成否の確認|で、失敗したイメージの push を防ぐ', sec='buildspec.yml ・ AWS CodeBuild', cap='パイプの中の失敗も検出し、成功したときだけイメージを push する buildspec', lang='yaml', src='''version: 0.2
env:
  shell: bash
phases:
  build:
    commands:
      - |
        set -euo pipefail
        npm test 2>&1 | tee test.log
      - docker build -t "$REPO:$TAG" .
  post_build:
    commands:
      - |
        if [ "$CODEBUILD_BUILD_SUCCEEDING" != "1" ]; then
          echo "build が失敗したため、push を中止します"
          exit 1
        fi
      - docker push "$REPO:$TAG"''', marks=[(8, 'pipefail', 'npm test が失敗すると、tee が成功しても、全体が失敗になります。'), (11, 'post_build', 'build が失敗しても実行されるフェーズです。'), (14, 'CODEBUILD_BUILD_SUCCEEDING', 'ここまで成功していれば 1、失敗していれば 0 です。')], d='''し `set -e` は最初のエラーで、`-u` は未定義の変数を使ったときに、シェルを終了させます。
し フェーズに `on-failure: ABORT` を指定すると、失敗した時点でビルドを終了し、post_build を実行しません。
ほ `finally` ブロックは、同じフェーズの commands が失敗しても実行されます。テストのログの保存や、一時データの削除に使います。
注 pipefail は bash の設定です。Linux の環境で bash を使うために、`env` の `shell` に bash を指定します。'''),
 table=dict(title='|コンテナの終了コード|から、停止の原因を調べる', cols=['終了コード', '意味', '最初に調べる内容'], rows=[('0', '正常に終了した', 'サービスのタスクなら、処理が終わった理由'), ('1', 'アプリのエラーで終了した', 'アプリのログ'), ('126・127', 'コマンドを実行できない、見つからない', '実行権限と、ENTRYPOINT のパス'), ('137', 'SIGKILL で強制終了した', 'メモリの不足、停止のタイムアウト'), ('143', 'SIGTERM で終了した', 'デプロイやスケールインの時刻')], hi=3, d='''し 128 を超える終了コードは、128 にシグナルの番号を足した値です。SIGKILL は 9 なので 137、SIGTERM は 15 なので 143 です。
し ECS は、タスクを止めるときに SIGTERM を送ります。`stopTimeout`（既定 30 秒、Fargate は最長 120 秒）を過ぎると、SIGKILL を送ります。
試 「デプロイのたびに、終了コード 137 が記録される」→ アプリが SIGTERM を処理せず、停止のタイムアウトで強制終了されています。
注 `stoppedReason` も確認します。同じ 137 でも、OutOfMemoryError ならメモリの不足です。'''),
 quiz=[('buildspec の build に docker build と npm test、post_build に docker push を、この順に書いた。on-failure は指定していない。npm test が失敗した。何が起きるか。', [('ビルドは失敗になるが、post_build が実行され、イメージが push される', 'build が失敗しても post_build に進みます。先頭で成否を確認します。'), ('build フェーズで終了し、イメージは push されない', 'on-failure: ABORT を指定したときの動作です。'), ('post_build の push が成功するので、ビルド全体は成功になる', 'どれかのフェーズが失敗すると、ビルド全体は失敗になります。'), ('npm test が自動で再試行され、成功するまで push されない', '再試行は、設定したときだけ行われます。')], 'post_build の先頭で CODEBUILD_BUILD_SUCCEEDING を確認します。'), ('ECS のタスクが、1 日に何度も停止する。停止の理由は OutOfMemoryError、コンテナの終了コードは 137 である。最初に行う対応はどれか。', [('メモリの使用量を調べ、タスク定義のメモリの上限を見直す', '理由から、メモリの上限を超えて強制終了されたと分かります。'), ('stopTimeout を延ばし、終了処理の時間を確保する', 'SIGTERM の後の待ち時間です。メモリの不足による停止は防げません。'), ('ヘルスチェックの猶予期間を延ばす', 'ヘルスチェックの失敗なら、停止の理由に表示されます。'), ('サービスのタスクの必要数を増やす', 'ほかのタスクは動きますが、同じ原因の停止は続きます。')], '137 は強制終了です。停止の理由と合わせて、原因を判断します。')]),

dict(skill='1.2.5',
 t='|Step Functions|で、注文の結合テストを自動化する',
 wrong='32 の手順を手作業で実行する',
 right='テストを Step Functions で実行する',
 need='注文から配送までの結合テストを、データの準備と削除も含めて自動化したい',
 cmp='''
 u-=users:検証の担当者 | p+=codepipeline:パイプライン | l+=lambda:準備・注文・確認・削除
 . | s+=sfn:テストのワークフロー | o=ecs:検証の注文の API
 [cloud] p s o l
 - u>o bad 32 手順・半日
 + p>s 9 分; s>l; l>o''',
 prob='注文の結合テストは 32 の手作業で、半日かかる。前回のテストの注文が残り、在庫の数が合わず失敗していた',
 key='「複数の手順・待機・後処理のあるテストを、パイプラインから実行する」→ CodePipeline の Step Functions アクション',
 kw=('デプロイの後に、1 つの URL の応答だけを確認したい', 'CodePipeline の Lambda アクション', '関数が、結果を PutJobSuccessResult で返す'),
 d='''場 テストの失敗は、必ずパイプラインを止めるようになりました。残る手作業は、注文から配送までの結合テストです。
場 注文を送り、配送の伝票ができるまで待ち、在庫の数を確認し、データを削除します。複数のアプリにまたがるので、手作業のままでした。
し CodePipeline の Step Functions アクションは、ステートマシンを開始し、標準ワークフローの完了を待って、成否をアクションの結果にします。
し 入力は、設定に JSON を直接書くか、アーティファクトの JSON ファイルを指定します。
ほ CodeBuild のスクリプトでも実行できますが、待機・再試行・失敗時の削除を、すべて自分で書く必要があります。
試 「パイプラインから、承認や長い待機のある処理を実行する」→ Step Functions アクションです。最長 7 日待ちます。''',
 fig=dict(title='|準備・注文・確認・削除|を、1 つのワークフローで実行する', g='''
 . | . | a=lambda:AWS Lambda／データの準備 | m=rds:Amazon RDS／検証の注文の DB | .
 p=codepipeline:AWS CodePipeline／検証ステージ | r=role:IAM ロール／検証の実行用 | s=sfn:AWS Step Functions／テストのワークフロー | b=lambda:AWS Lambda／注文を 100 件送信 | o=ecs:Amazon ECS／注文の API
 . | x=lambda:AWS Lambda／データの削除 | c=lambda:AWS Lambda／伝票と在庫の確認 | t=ecs:Amazon ECS／伝票と在庫 | .
 [acct ツールアカウント] p [acct 検証アカウント] r s a m b o c t x
 p>r 1; r>s; s>a 2; a>m; s>b 3; b>o; o>m; o>t; s>c 4; c>t; s>x 5''', steps=['CodePipeline が検証アカウントのロールを引き受け、ステートマシンを開始して、完了を待ちます。', 'Lambda 関数が、テスト用の会員と商品を DB に登録します。', '別の関数が、注文を 100 件、検証の注文の API に送ります。', '配送の伝票ができるまで 10 秒おきに確認し、在庫の数が 100 件分減ったことも確かめます。', '成功でも失敗でも、テスト用のデータを削除します。最後の状態が、アクションの成否になります。'], d='''し ツールアカウントから検証アカウントのステートマシンを開始するので、アクションの `RoleArn` に、検証アカウントのロールを指定します。
し 準備・注文・確認・削除を別の関数に分けると、失敗したステートの名前だけで、どの手順の失敗かが分かります。
ほ Express ワークフローも開始できますが、出力アーティファクトは使えません。結果を後のアクションに渡すなら、標準ワークフローを選びます。
試 「前回のテストのデータが残り、次のテストが失敗する」→ `Catch` で、失敗のときも削除のステートに進めます。
注 テスト用の会員の ID に、パイプラインの実行 ID を含めます。並列に実行しても、データが混ざりません。'''),
 code=dict(title='確認に失敗しても、|データの削除|を実行してから終了する', sec='JSON ・ AWS Step Functions', cap='伝票の作成を待ち、失敗しても削除のステートに進む、ステートマシンの定義（抜粋）', lang='json', src='''"Verify": {
  "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Arguments": { "FunctionName": "order-verify" },
  "Retry": [{
    "ErrorEquals": ["NotReadyYet"], "BackoffRate": 1,
    "IntervalSeconds": 10, "MaxAttempts": 12
  }],
  "Catch": [{
    "ErrorEquals": ["States.ALL"], "Next": "CleanupAfterFail"
  }],
  "Next": "CleanupAfterPass"
},
"CleanupAfterFail": {
  "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Arguments": { "FunctionName": "order-cleanup" },
  "Next": "TestFailed"
},
"TestFailed": { "Type": "Fail", "Error": "IntegrationFailed" }''', marks=[(6, 'BackoffRate', '1 にすると、間隔を広げずに、10 秒おきに最大 12 回確認します。'), (10, 'States.ALL', '再試行しても失敗したときは、データの削除に進みます。'), (20, 'Fail', '実行を失敗で終了します。パイプラインのアクションも失敗になります。')], d='''し `NotReadyYet` は、伝票がまだないときに、確認の関数が発生させるエラーの名前です。ほかのエラーは再試行せず、すぐに `Catch` に進みます。
し `BackoffRate` を省略すると、既定値の 2.0 で、待ち時間が毎回 2 倍になります。
し `Arguments` は、クエリ言語が JSONata のときの書き方です。JSONPath では `Parameters` を使います。
ほ `Wait` ステートで決まった時間だけ待つ方法もあります。早く終わっても待つので、テストの時間が延びます。
注 `Retry` の合計は約 2 分です。伝票の作成がこれより遅いと、アプリが正常でもテストは失敗します。'''),
 table=dict(title='パイプラインから使うサービスを、|テストの内容|で選ぶ', cols=['アクション', '向くテスト', 'アクションの最長時間'], rows=[('CodeBuild', 'コマンドで実行するテスト', '36 時間'), ('Commands', 'プロジェクトを作らない、短いコマンド', '55 分'), ('Lambda', '1 回で終わる短い確認', '24 時間（関数の 1 回は 30 分）'), ('Step Functions', '準備・待機・削除のある手順', '7 日'), ('Device Farm', 'スマートフォンの実機でのテスト', '8 時間（1 台は 150 分）')], hi=3, d='''し Lambda アクションでは、関数が継続トークンを返すと、CodePipeline が後でもう一度関数を呼び出します。30 分を超える処理の完了を確認できます。
ほ ステージの条件は、アラームの状態・変数の値・デプロイの時間帯などを確認し、ステージの開始や完了を止める機能です。テストは実行しません。
試 「テストのために新しいサーバーを管理しない」→ CodeBuild・Lambda・Step Functions のアクションから選びます。
注 1 つのステージで並列に実行できるアクションは、100 個までです。'''),
 quiz=[('CodePipeline の中で、注文を送り、非同期の処理が終わるまで数分待ち、結果を確認し、最後にテスト用のデータを削除したい。失敗しても削除は必ず行う。運用の負担が最も少ない方法はどれか。', [('Step Functions のステートマシンに手順を定義し、Step Functions アクションで開始する', '待機・再試行・失敗時の削除を定義でき、成否もパイプラインに返ります。'), ('Lambda アクションで 1 つの関数を実行し、関数の中で処理の完了を待つ', '待つ間も課金され、再試行と失敗時の削除も、コードで実装します。'), ('CodeBuild アクションで、すべての手順を 1 つのスクリプトにまとめる', '実行できますが、待機・再試行・削除の処理を、自分で書いて保守します。'), ('手動承認アクションを追加し、担当者が手順を実行してから承認する', '手作業が残ります。データの削除が漏れることも防げません。')], '待機と後処理のあるテストは、Step Functions アクションで実行します。'), ('CodePipeline の Lambda アクションから実行した関数は、正常に終了した。しかし、アクションは進行中のまま、20 分後にタイムアウトした。原因はどれか。', [('関数が、PutJobSuccessResult か PutJobFailureResult を呼び出していない', '関数が成否を CodePipeline に知らせるまで、アクションは完了しません。'), ('パイプラインのロールに、lambda:InvokeFunction の許可がない', '許可がなければ関数は実行されません。関数は正常に終了しています。'), ('関数のタイムアウトが、20 分より短く設定されている', '関数はタイムアウトせず、正常に終了しています。'), ('関数の戻り値が、JSON の形式になっていない', '戻り値は、アクションの成否に使われません。')], 'Lambda アクションの関数は、成否を API で CodePipeline に知らせます。')]),

dict(skill='1.2.2',
 t='|Distributed Load Testing|で、毎秒 3 万件を送信する',
 wrong='1 台の端末から負荷をかける',
 right='Fargate から毎秒 3 万件を送信する',
 need='年末のセールの負荷に耐えられるかを、リリースの前に、実際の量で確認したい',
 cmp='''
 c-=client:端末 1 台 | f+=fargate:負荷のタスク 40 個 | a=alb:検証の ALB
 . | d=rds:商品の DB | w=ec2:通販の Web
 [cloud] f a d w
 - c>a bad 毎秒 800 件; a>w; w>d
 + f>a 毎秒 3 万件; a>w; w>d''',
 prob='昨年の負荷テストは、1 台の端末から送った毎秒 800 件で合格とした。セールでは毎秒 9,000 件が届き、DB の接続数が上限に達した',
 key='「サーバーを管理せずに、大規模な負荷テストを行う」→ Distributed Load Testing on AWS（Fargate のタスク）',
 kw=('負荷テストの結果で、パイプラインを自動で止めたい', 'しきい値を超えたら、0 以外の終了コードを返す', 'DLT の CLI では、--fail-on-p99 などで指定する'),
 d='''場 注文の結合テストは、9 分で終わるようになりました。次の課題は、年末のセールの負荷です。
場 昨年は、送信する端末の CPU が先に 100% になり、毎秒 800 件が限界でした。セールでは、その 11 倍のリクエストが届きました。
し Distributed Load Testing on AWS（DLT）は、CloudFormation で自分のアカウントにデプロイするソリューションです。JMeter・k6・Locust のスクリプトを使えます。
し 送信する量は、タスクの数と、タスクごとの同時ユーザー数で決まります。料金は、使った Fargate などのリソースにかかります。
ほ AWS FIS は、障害を起こして回復を確認するサービスです。利用者のリクエストは送信しません。
試 「海外の利用者からのアクセスも再現する」→ DLT のリージョン用のスタックを追加し、複数のリージョンから同時に送信します。''',
 fig=dict(title='見込みの約 3 倍の|毎秒 3 万件|を、毎晩、検証環境に送信する', g='''
 e=eventbridge:EventBridge Scheduler／毎晩 2 時 | p=codepipeline:AWS CodePipeline／毎日のリリース | b=codebuild:AWS CodeBuild／DLT の CLI | f=fargate:AWS Fargate／負荷のタスク 40 個
 . | . | j=s3:Amazon S3／テストの結果 | .
 . | m=cloudwatch:Amazon CloudWatch／CPU と接続数 | w=ec2:Amazon EC2／通販の Web | a=alb:Application Load Balancer／検証環境
 . | . | d=rds:Amazon RDS／商品の DB | .
 [acct ツールアカウント] e p b f j [acct 検証アカウント] m w a d
 e>p 1; p>b; b>f 2; f>a 3; a>w; w>d; w>m 4 dash; d>m dash; f>j 5 dash; j>b''', steps=['毎晩 2 時に、EventBridge Scheduler がリリース用のパイプラインを開始します。', 'CodeBuild が CLI で DLT の API を呼び出し、DLT が 40 個の Fargate のタスクを起動します。', '商品の一覧へのリクエストを、10 分かけて毎秒 3 万件まで増やします。', 'Web と DB の CPU・接続数を CloudWatch で確認し、最初に上限に達するリソースを特定します。', '結果の p99 とエラー率を CLI が判定します。しきい値を超えるとビルドが失敗し、本番に進みません。'], d='''し 1 つのタスクが毎秒 750 件を送り、40 個で毎秒 3 万件です。見込みの毎秒 9,000 件に対して、余裕がどれだけあるかを確認します。
し 送信する側の CPU も確認します。タスクの CPU が上限に近いと、応答が遅い原因を、アプリの問題と誤って判断します。
ほ 本番に直接負荷をかけると、お客様の注文に影響します。検証環境を、テストの間だけ本番と同じ台数に増やします。
試 「DB の接続数が先に上限に達する」→ Web の台数を増やしても改善しません。接続プールの上限を見直します。
注 テストに約 40 分かかるので、変更ごとの 42 分のパイプラインには入れません。毎晩 1 回、その日の変更をまとめてテストします。'''),
 code=dict(title='負荷テストの|合格の条件|を、パイプラインのコードに書く', sec='buildspec.yml ・ AWS CodeBuild', cap='DLT の CLI で負荷テストを実行し、しきい値を超えたらビルドを失敗にする buildspec', lang='javascript', src='''version: 0.2
phases:
  install:
    commands:
      - chmod +x tools/dlt-cli.mjs
      - ln -s "$PWD/tools/dlt-cli.mjs" /usr/local/bin/dlt
  pre_build:
    commands:
      - dlt configure --from-file tools/aws-exports.json
      - dlt login --iam
  build:
    commands:
      - |
        dlt scenarios start "$TEST_ID" --wait \\
          --fail-on-p99 800 \\
          --fail-on-error-rate 0.1 \\
          --fail-on-throughput-below 9000
      - |
        dlt scenarios results "$TEST_ID" \\
          --fail-on-baseline-regression 10''', marks=[(14, '--wait', 'テストが終わるまで待ちます。テスト自体の失敗は、終了コード 1 です。'), (15, '--fail-on-p99', '99% のリクエストが、800 ミリ秒以内に完了することが条件です。'), (20, '--fail-on-baseline-regression', '基準の結果より 10% を超えて悪化すると、不合格にします。')], d='''し `--fail-on-…` のしきい値を超えると、CLI は終了コード 2 を返します。CodeBuild は 0 以外を失敗として扱うので、パイプラインが止まります。
し `--fail-on-throughput-below` は、毎秒 9,000 件を送信できなかったテストを不合格にします。送信量が足りないまま合格することを防ぎます。
し `dlt login --iam` は、ビルドのサービスロールの権限で DLT の API を呼び出します。パスワードは要りません。
ほ 合格の条件は、k6 の `thresholds` にも書けます。ただし、DLT の標準のモードでは使えません。
注 CodeBuild のタイムアウトは既定で 60 分です。タスクの起動の時間も含めて、90 分に延ばします。'''),
 table=dict(title='性能のテストの種類を、|確認したいこと|で選ぶ', cols=['種類', '確認したいこと', '負荷のかけ方'], rows=[('負荷テスト', '見込みの負荷に耐えられるか', '見込みの最大まで、段階的に増やす'), ('ストレステスト', 'どこが最初に上限に達するか', 'エラーが出るまで増やす'), ('スパイクテスト', '急な増加に、スケーリングが追いつくか', '1 分で 10 倍に増やす'), ('長時間のテスト', 'メモリリークや接続の漏れがないか', '同じ負荷を 24 時間続ける'), ('ベンチマーク', '前のバージョンより遅くなっていないか', '同じ条件で、毎回測定する')], hi=0, d='''し p99 は、リクエストの 99% が完了する時間です。毎秒 3 万件では、これより遅いリクエストが毎秒 300 件あります。
ほ Lambda や DynamoDB などのサーバーレスの構成でも、負荷テストは必要です。同時実行数やスループットのクォータに達することがあります。
試 「数時間後に応答が遅くなり、再起動すると直る」→ 長時間のテストで、メモリや接続の漏れを確認します。
注 大量の通信を送るテストは、AWS のテストポリシーの対象になることがあります。DDoS 攻撃の再現には、別のポリシーがあります。'''),
 quiz=[('Web アプリに毎秒 3 万件のリクエストを送る負荷テストを、複数のリージョンから行いたい。既存の JMeter のスクリプトを使い、負荷を送るサーバーは管理したくない。どうするか。', [('Distributed Load Testing on AWS をデプロイし、Fargate のタスクから送信する', 'JMeter のスクリプトを使え、サーバーの管理と結果の集計が不要です。'), ('EC2 Auto Scaling グループに JMeter をインストールし、一斉に実行する', '実行できますが、OS・JMeter・結果の集計を自分で管理します。'), ('CloudWatch Synthetics の canary を、複数のリージョンで実行する', '決まった操作を定期的に確認する機能です。大量の負荷は送れません。'), ('AWS FIS の実験で、EC2 インスタンスの CPU に負荷をかける', '障害への耐性を確認する機能です。利用者のリクエストは送りません。')], '大規模な負荷テストは、Distributed Load Testing on AWS で分散して送信します。'), ('負荷テストの平均の応答時間は 120 ミリ秒で、前回と同じである。しかし、リリースの後、一部の利用者から「ときどき 5 秒かかる」と問い合わせがある。負荷テストで何を判定に加えるべきか。', [('p99 などの、パーセンタイルの応答時間', '一部の遅いリクエストは平均に表れにくく、p99 で分かります。'), ('平均の応答時間の、1 分ごとの推移', '時間を細かく分けても、平均では一部の遅さが隠れます。'), ('1 秒あたりのリクエスト数の合計', '送信した量は分かりますが、応答の遅さは分かりません。'), ('ターゲットグループの正常なホストの数', '台数の確認です。遅くても応答があれば、正常と判定されます。')], '応答時間は、平均でなく p95 や p99 で判定します。')]),

dict(skill='1.2.K1 1.2.5',
 t='|Device Farm と canary|で、購入の画面を確認する',
 wrong='開発者の端末 2 台だけで確認する',
 right='実機 20 台と canary で確認する',
 need='多くの種類の端末で購入の操作を確認し、リリースの後の異常にも気づきたい',
 cmp='''
 t-=mobile:開発者の端末 2 台 | p=codepipeline:通販の Web | w=ec2:本番の通販の Web | c=mobile:お客様の古い端末
 . | d+=devicefarm:実機 20 台 | y+=synthetics:購入の操作 | .
 [cloud] p w d y
 - t>p; p>w; c>w x
 + p>d; p>w; y>w; c>w''',
 prob='開発者の端末 2 台だけで確認したため、古い Android では購入ボタンが画面の外に出て、利用者の 14% が 2 日間購入できなかった',
 key='「多くの種類の実機でテストする」→ AWS Device Farm、「公開中のサイトの操作を定期的に確認する」→ CloudWatch Synthetics',
 kw=('実際の利用者の、表示時間と JavaScript のエラーを集めたい', 'CloudWatch RUM', 'canary は決まった操作、RUM は実際の利用者の操作を記録する'),
 d='''場 性能の確認も自動になりました。残るのは、お客様が操作する画面です。新しい画面は、開発者の 2 台の端末では正しく表示されました。
場 しかし、古い端末では購入ボタンを押せません。サーバーのエラーは増えないので、気づいたのは 2 日後の問い合わせでした。
し Device Farm は、デバイスプールで選んだ実機でテストを実行し、動画・ログ・スクリーンショットを残します。
し Web アプリは、Android の Chrome と iOS の Safari で確認します。ネイティブアプリは、APK や IPA のファイルを渡します。
ほ CodeBuild で実行する Playwright は、デスクトップのブラウザの操作に向きます。実機の OS や画面の大きさの違いは確認できません。
試 「画面の表示が崩れたことを検出する」→ canary のビジュアルモニタリングで、基準のスクリーンショットと比較します。''',
 fig=dict(title='購入の操作を、リリース前は|実機|、後は|canary|で確認する', g='''
 . | s=s3:Amazon S3／テストのコード | d=devicefarm:AWS Device Farm／実機 20 台 | . | v=ec2:Amazon EC2／検証の通販の Web
 . | . | p=codepipeline:AWS CodePipeline／通販の Web | . | r=ec2:Amazon EC2／本番の通販の Web
 u=users:担当の開発者 | n=sns:Amazon SNS／異常の通知 | a=cloudwatch:CloudWatch アラーム／2 回続けて失敗 | y=synthetics:CloudWatch Synthetics／購入の操作 | .
 [acct ツールアカウント] s d p n a y [acct 検証アカウント] v [acct 本番アカウント] r
 p>d 1; s>d; d>v 2; p>r 3; y>r 4; y>a 5; a>n; n>u; a>p 6 dash''', steps=['CodePipeline が検証ステージで、Device Farm のアクションを実行します。', '20 台の実機のブラウザで、検証の通販の Web の購入の操作を試します。失敗すると、次に進みません。', '合格した変更を、本番の通販の Web にデプロイします。', 'canary が、5 分ごとにインターネットから本番のサイトを開き、購入の操作を確認します。', '2 回続けて失敗すると、CloudWatch アラームが SNS で担当に通知します。', 'デプロイの後の 15 分間にアラームが発生したら、パイプラインが前の成功した実行にロールバックします。'], d='''し ロールバックは、本番ステージの成功時の条件（OnSuccess）に、CloudWatchAlarm のルールを設定して行います。待つ時間は `WaitTime` に分で指定します。
し Device Farm の実機は、オレゴンリージョンにあります。別リージョンのアクションになるので、オレゴンにもアーティファクトのバケットを用意します。
ほ canary をツールアカウントに置くと、本番アカウントの設定の誤りや障害の影響を受けずに、確認を続けられます。
試 「公開していない検証環境を実機でテストする」→ Device Farm の IP アドレスの範囲を、検証環境で許可します。
注 canary は、購入を確定する手前で操作を止めます。確定まで行うと、5 分ごとに本番の注文と在庫が変わります。'''),
 code=dict(title='購入の操作を 5 分ごとに確認する|canary とアラーム|', sec='CloudFormation ・ CloudWatch Synthetics', cap='購入の手前までの操作を 5 分ごとに実行し、2 回続けて失敗したらアラームを出すテンプレート', lang='yaml', src='''BuyCanary:
  Type: AWS::Synthetics::Canary
  Properties:
    Name: shop-buy
    RuntimeVersion: !Ref PlaywrightRuntime
    ExecutionRoleArn: !GetAtt CanaryRole.Arn
    ArtifactS3Location: s3://minato-canary/buy
    Schedule: { Expression: rate(5 minutes) }
    StartCanaryAfterCreation: true
    Code: { Handler: buy.handler, S3Bucket: minato-code, S3Key: b.zip }
BuyAlarm:
  Type: AWS::CloudWatch::Alarm
  Properties:
    Namespace: CloudWatchSynthetics
    MetricName: SuccessPercent
    Dimensions: [ { Name: CanaryName, Value: shop-buy } ]
    Statistic: Average
    Period: 300
    EvaluationPeriods: 2
    Threshold: 100
    ComparisonOperator: LessThanThreshold''', marks=[(8, 'rate(5 minutes)', '利用者がいない深夜も、同じ操作を確認します。'), (15, 'SuccessPercent', '成功した実行の割合です。1 回の失敗で 0 になります。'), (19, 'EvaluationPeriods', '5 分の期間が 2 回続けて 100 を下回ると、アラームが発生します。')], d='''し ランタイムは、Node.js の Playwright か Puppeteer、Python の Selenium などから選びます。バージョンは、パラメータで渡して更新します。
し `RetryConfig` の `MaxRetries` で、失敗した実行を最大 2 回まで自動で再試行できます。一時的な通信の失敗による通知が減ります。
ほ Route 53 のヘルスチェックは、URL の応答を確認します。ログインや購入のような、複数の画面の操作は確認できません。
注 スクリーンショットとログは `ArtifactS3Location` のバケットに残ります。バケットの名前に、ピリオドは使えません。'''),
 table=dict(title='画面のテストと監視の機能を、|確認する対象|で選ぶ', cols=['機能', '確認する対象', '実行する時点'], rows=[('CodeBuild と Playwright', 'デスクトップのブラウザの操作', '検証環境へのデプロイの後'), ('Device Farm', 'スマートフォンの実機の表示と操作', '本番へのデプロイの前'), ('CloudWatch Synthetics', '公開中のサイトと API の決まった操作', 'リリースの後、定期的に'), ('CloudWatch RUM', '実際の利用者の表示時間とエラー', 'リリースの後、常に')], hi=1, d='''し Device Farm の 1 台のテストは、最長 150 分です。従量課金では、台数の上限なしで並列に実行できます。
し 従量課金の料金は 1 台 1 分 0.17 USD で、最初の 1,000 分は無料です。毎日長く使うなら、定額のデバイススロットを選びます。
ほ Device Farm には、デスクトップのブラウザで Selenium のテストを実行する機能もあります。テストのコードは、CodeBuild などで実行します。
試 「不具合の報告があった機種で、画面を手で操作して再現する」→ Device Farm のリモートアクセスです。'''),
 quiz=[('小売業の会社は、モバイルアプリの公開の前に、多くの種類の Android と iOS の実機で、自動テストを実行したい。端末は購入しない。CodePipeline のステージの中で行うには、どうするか。', [('CodePipeline に、AWS Device Farm のテストアクションを追加する', '選んだ実機でテストを実行し、失敗したときは動画とログで調べられます。'), ('CodeBuild で Android のエミュレーターを起動し、UI テストを実行する', '実機の機種ごとの違いは確認できません。iOS の実機も使えません。'), ('アプリに CloudWatch RUM を組み込み、表示のエラーを集める', '公開の後の、実際の利用者の情報を集める機能です。'), ('CloudWatch Synthetics の canary で、アプリの API を確認する', 'API の応答は確認できますが、実機の画面の操作は確認できません。')], '多くの種類の実機でのテストは、AWS Device Farm で行います。'), ('深夜に、本番の購入の画面が動かなくなった。利用者がほとんどいないので、エラーのメトリクスは変化せず、朝まで気づかなかった。利用者がいない時間でも検出するには、どうするか。', [('CloudWatch Synthetics の canary で購入の操作を定期的に実行し、アラームを設定する', '利用者がいなくても、同じ操作を続けて確認できます。'), ('CloudWatch RUM の収集の対象を、すべてのセッションに広げる', '利用者の操作がなければ、データは集まりません。'), ('ALB の 5xx のアラームのしきい値を、1 件に下げる', 'リクエストが届かなければ、エラーも記録されません。'), ('ALB のヘルスチェックの間隔を、10 秒に短縮する', 'サーバーの応答だけを確認します。画面の操作の失敗は検出できません。')], '利用者がいない時間の異常は、canary で定期的に操作して検出します。')])]
SERVICES = [('codebuild', 'AWS CodeBuild', 'プルリクエストのテスト・並列テスト・レポート'),
 ('codepipeline', 'AWS CodePipeline', 'テストの段階を順番に実行し、失敗で止める'),
 ('sfn', 'AWS Step Functions', '準備・待機・削除のある結合テストを実行する'),
 ('lambda', 'AWS Lambda', 'カバレッジの判定と、結合テストの各手順を実行する'),
 ('fargate', 'AWS Fargate', '負荷を送信するタスクを、テストの間だけ実行する'),
 ('devicefarm', 'AWS Device Farm', 'スマートフォンの実機で、画面の操作をテストする'),
 ('synthetics', 'CloudWatch Synthetics', '公開中のサイトの操作を、canary で定期的に確認する'),
 ('cloudwatch', 'Amazon CloudWatch', '負荷テストの CPU と接続数、canary の失敗を監視する')]
SOURCES = ['https://docs.aws.amazon.com/codebuild/latest/userguide/github-webhook.html|CodeBuild：GitHub の Webhook',
 'https://docs.aws.amazon.com/codebuild/latest/userguide/pull-request-build-policy.html|CodeBuild：プルリクエストの承認ポリシー',
 'https://docs.aws.amazon.com/codebuild/latest/userguide/parallel-test-auto-merge.html|CodeBuild：並列テストのレポートの統合',
 'https://docs.aws.amazon.com/codebuild/latest/userguide/view-build-details-phases.html|CodeBuild：ビルドフェーズの移行',
 'https://docs.aws.amazon.com/codepipeline/latest/userguide/limits.html|CodePipeline：クォータ',
 'https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference-CloudWatchAlarm.html|CodePipeline：CloudWatchAlarm ルール',
 'https://github.com/aws-solutions/distributed-load-testing-on-aws|Distributed Load Testing on AWS',
 'https://aws.amazon.com/device-farm/faqs/|AWS Device Farm：よくある質問',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html|CloudWatch Synthetics：canary']
