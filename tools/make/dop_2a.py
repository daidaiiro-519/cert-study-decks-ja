# -*- coding: utf-8 -*-
"""DOP-C02 分野2 その1（タスク 2.1：IaC と再利用できる部品）の原稿。"""
META = dict(gl_per=10,
 id='dop-2a',
 task='2.1',
 title='IaC と構成管理',
 part_title='分野2 その1',
 task_ja='クラウドのインフラと再利用できる部品を定義し、作成から廃止まで管理する',
 hero=('構成を、', 'コードで管理する'),
 hero_sub='AWS CloudFormation・CloudFormation StackSets・AWS CDK・AWS SAM・AWS AppConfig・AWS Systems Manager・AWS Service Catalog',
 intro='アプリのデプロイは自動になりましたが、VPC やデータベースはコンソールで作ったままです。インフラをコードで管理する方法を学びます。',
 how_title='IaC は、|テンプレート → 変更 → 配布|の順に設計する',
 how=[('1. テンプレート', 'blue', 'cdk:AWS CDK|コードで定義 -> cfn:AWS CloudFormation|スタックを作成', ['既存のリソースは、インポートで取り込みます。', 'EC2 の初期化の完了は、シグナルで待ちます。', 'スタックに入らない作業は、カスタムリソースにします。']), ('2. 変更', 'purple', 'cfn:変更セット|DB の置き換えを確認 -> appconfig:AWS AppConfig|設定だけを変更', ['DB の置き換えは、変更セットで確認します。', 'スタックポリシーで、置き換えを拒否します。', '頻繁に変える設定は、AppConfig に分けます。']), ('3. 配布', 'green', 'cfn:StackSets|全アカウントの設定 -> servicecatalog:AWS Service Catalog|標準の製品', ['全アカウントには、StackSets で配布します。', '標準の構成は、CDK のコンストラクトにします。', '開発チームは、承認済みの製品から作成します。'])],
 goal='28 チームが、標準の環境をコードで作れる構成',
 back='7 つの間違いを直した構成',
 closing=('インフラをコードで管理し、', '変更前に差分を確認する'),
 rules=[('更新の前に、変更セットで置き換えを確認する', 'DB の置き換えは、スタックポリシーで拒否する'), ('全アカウントには、StackSets で配布する', '新しいアカウントには、自動デプロイで作成する'), ('頻繁に変える設定は、AppConfig に分ける', 'バリデーターとアラームで、誤った値の影響を防ぐ')],
 next='次は「分野2 その2・アカウントの自動化」（タスク 2.2）',
 terms={'レシピ': 'Chef で、サーバーに適用する設定の手順を定義したコード', '実行ロール': 'StackSets が、配布先のアカウントでスタックを作成するときに引き受ける IAM ロール', 'IaC ジェネレーター': '既存のリソースをスキャンし、選んだリソースのテンプレートを作成する CloudFormation の機能', 'スキャン': 'リージョンにあるリソースとその設定を調べ、一覧を作成する IaC ジェネレーターの処理', 'インポート': '既存のリソースを作り直さずに、スタックの管理に加える CloudFormation の操作', 'スタック': '1 つのテンプレートから作成し、まとめて更新・削除するリソースの集合', 'テンプレート': '作成するリソースと設定を、YAML か JSON で定義したファイル。CloudFormation が読み取る', 'ドリフト検出': 'テンプレートの設定と、実際のリソースの設定の差を見つける CloudFormation の機能', 'CREATE_COMPLETE': 'スタックやリソースの作成が完了したことを示す、CloudFormation のステータス', 'CreationPolicy': '成功のシグナルが必要な数だけ届くまで、リソースを作成完了にしない属性', 'UpdatePolicy': 'スタックの更新で、Auto Scaling グループのインスタンスを入れ替える方法を指定する属性', 'WaitCondition': '外部の処理からのシグナルを受け取るまで、スタックの作成を待つリソース', 'DependsOn': 'ほかのリソースの後に作成するように、順番を指定する属性', 'シグナル': '処理の成功か失敗を、CloudFormation に伝える通知', 'cfn-signal': 'EC2 で行った処理の成功か失敗を、CloudFormation に送るコマンド', 'cfn-init': 'テンプレートのメタデータを読み、パッケージ・ファイル・サービスを設定するコマンド', 'メタデータ': 'テンプレートで、リソースに付ける追加の情報。cfn-init の設定もここに書く', 'カスタムリソース': 'スタックの作成・更新・削除のときに、Lambda 関数などで独自の処理を実行するリソース', 'ランブック': '運用の作業の手順をまとめた文書。手で行うものと、自動で実行するものがある', 'マクロ': 'テンプレートの内容を、処理の前に Lambda 関数で変換する CloudFormation の機能', '動的参照': 'Secrets Manager などにある値を、テンプレートに書かずに参照する記法', 'レジストリ': 'CloudFormation で使うリソースタイプ・モジュール・Hooks を、登録して管理する機能', 'CloudFormation モジュール': '複数のリソースの定義をまとめ、別のテンプレートから再利用する機能', 'CloudFormation Hooks': 'リソースの作成・更新・削除の前に設定を検証し、基準に合わない操作を止める機能', '置き換え': '新しいリソースを作成してから、元のリソースを削除する更新。DB のデータは引き継がれない', 'スタックポリシー': 'スタックの更新で、許可する操作と拒否する操作を、リソースごとに定義する JSON', 'DB の識別子': 'RDS の DB インスタンスの名前。CloudFormation では DBInstanceIdentifier で指定する', '削除保護': '設定を無効にするまで、スタックや DB の削除を拒否する機能', 'スタックセット': '1 つのテンプレートから、複数のアカウントとリージョンにスタックを作成する定義', '信頼されたアクセス': 'Organizations と連携するサービスに、組織のアカウントでの操作を許可する設定', 'エージェント': 'サーバーやコンテナの中で動き、設定の取得やデータの送信を行うプログラム', 'サイドカー': '同じ ECS タスクの中で、アプリのコンテナを補助するコンテナ', 'ECS タスク': '1 つ以上のコンテナを、同じ設定で一緒に実行する ECS の単位', '関連付け': 'State Manager で、SSM ドキュメント・対象のサーバー・スケジュールを組み合わせた設定', 'AWS OpsWorks': 'Chef か Puppet で、サーバーの設定を自動化するサービス。提供は終了', 'Chef': 'サーバーの設定をコード（レシピ）で定義し、自動で適用するツール', '合成': 'CDK のコードから、CloudFormation のテンプレートを作成すること', 'コンストラクト': 'CDK で、1 つ以上のリソースの定義をまとめ、再利用できるようにした単位', '製品': 'Service Catalog に登録した承認済みのテンプレート。利用者が選んで起動する', 'テンプレート制約': 'Service Catalog で、利用者が選べるパラメータの値を限定する設定'},
 d_how='''章 タスク 2.1 で問われるのは、テンプレートの作成、変更管理、複数アカウントへの配布、設定管理のサービスの選択、標準の再利用です。
章 共通する考え方は「コンソールで直接変更しない」です。変更は Git のコードで行い、差分を確認してから実行します。
読 左の列から順に設計します。リソースをテンプレートにすると、変更の前に差分を確認でき、同じ構成を別のアカウントにも配布できます。''',
 d_task='''章 CloudFormation・AWS CDK・AWS SAM を、作る構成と、チームの使う言語で選びます。
章 更新の前に、変更セットで置き換えと削除を確認し、本番の DB を保護します。
章 アカウントへの配布は StackSets、開発チームへの配布は Service Catalog、アプリの設定は AppConfig で行います。
読 ケース 1〜3 がテンプレートの作成、ケース 4 と 6 が変更、ケース 5 と 7 が配布です。''',
 goal_g='''
 g=git:Git リポジトリ／テンプレートと CDK#1 | p=codepipeline:AWS CodePipeline／変更セットの承認#4 | c=cfn:AWS CloudFormation／本番のスタック#1,4 | a=asg:Auto Scaling グループ／在庫管理アプリ#2 | x=appconfig:AWS AppConfig／送料の設定#6
 . | b=codebuild:AWS CodeBuild／CDK のテストと合成#7 | l=lambda:AWS Lambda／カスタムリソース#3 | d=rds:Amazon RDS／注文の DB#4 | e=ecs:Amazon ECS／カート
 u=users:28 の開発チーム | s=servicecatalog:AWS Service Catalog／標準の製品#7 | t=cfn:AWS CloudFormation／製品のスタック | h=rds:Amazon RDS／チームの DB | .
 . | f=cfn:CloudFormation StackSets／委任管理者#5 | r=role:IAM ロール／監査用 | . | .
 [acct ツールアカウント] p b s f [acct 本番アカウント] c a x l d e [acct 開発チームのアカウント] t h [acct 組織の 45 アカウント] r
 g>p; p>c; c>a; c>l; l>d; x>e; p>b; b>s; u>s; s>t; t>h; f>r''',
 d_goal='''章 リソースの作成と変更は、Git のコードとパイプラインで行います。28 の開発チームは、標準の製品を選び、12 分で環境を作成できます。
章 大阪の注文の環境は、作成できることを確認した後に、コストを抑えるために削除しました。テンプレートがあるので、必要なときに作成できます。
読 左端が Git と開発チーム、2 列目がツールアカウント、右が作成先のアカウントです。
読 上の 2 段が本番の変更、3 段目が開発チームの環境の作成、4 段目が監査用の設定の配布です。''',
 names={'CloudFormation IaC ジェネレーター': ('既存のリソースをスキャンし、選んだリソースの CloudFormation テンプレートを作成する機能', 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html')},
 no=['URL', 'OS', 'Linux', 'コマンド', 'コンソール', 'アカウント', 'イベント', 'インシデント', 'インスタンス', 'オプション', 'ガバナンス', 'コンプライアンス', 'インフラストラクチャ', 'スケジュール', 'タスク', 'タイムアウト', 'デプロイ', 'バージョン', 'パッケージ', 'モニタリング', 'リクエスト', 'リージョン', 'ロール', 'バケット', 'ローカル', 'AWS Systems Manager', 'ELB', 'モジュール', 'AMI', 'AWS CDK', 'EC2', 'ECS', 'S3', 'RDS', 'VPC', 'Lambda', 'Lambda 関数', 'SaaS', 'TypeScript', 'YAML', 'アラーム', 'インバウンド', 'エンドポイント', 'セキュリティグループ', 'リソース', 'ロールバック', '暗号化', '単体テスト', '非同期', 'ライフサイクルルール', '環境変数', 'CloudWatch', 'サーバーレス', 'ヘルスチェック', 'Organizations', 'シークレット', 'デッドレターキュー', 'プライベートサブネット', 'SDLC', 'ツール'])
CASES = [
dict(skill='2.1.K1 2.1.1',
 t='|IaC ジェネレーター|で、既存のリソースをスタックに取り込む',
 wrong='新しいスタックで作り直す',
 right='既存のリソースをインポートする',
 need='コンソールで作成した本番の 214 リソースを、停止せずに CloudFormation で管理したい',
 cmp='''
 u=users:基盤チーム | n=cfn:AWS CloudFormation／東京のスタック | w-=rds:Amazon RDS／新しい空の DB
 . | g+=cfn:CloudFormation IaC ジェネレーター／テンプレートを作成 | r=rds:Amazon RDS／本番の注文の DB
 [region 東京リージョン] n w g r
 - u>n 手書き; n>w 新規作成; r>w bad 移行で停止
 + u>g; r>g スキャン; g>n; n>r インポート''',
 prob='東京の本番にはテンプレートがなく、大阪に同じ環境を作れない。214 リソースを作り直すと、データの移行の間、注文が停止する',
 key='「既存のリソースを、停止せずに IaC で管理する」→ IaC ジェネレーターと、CloudFormation のリソースのインポート',
 kw=('スタックのリソースが、コンソールで直接変更されていないか確認したい', 'CloudFormation のドリフト検出', 'テンプレートと実際の設定を比較し、差分を表示する'),
 d='''場 みなと商店グループのアプリのデプロイは、自動になりました。しかし、東京の本番の VPC・EC2・DB は、3 年かけてコンソールで作成したもので、テンプレートがありません。
場 大阪にあるのは、コンテナの環境だけです。災害対策のために、東京と同じ環境を大阪にも作ることになりました。
し IaC ジェネレーターは、リージョンのリソースをスキャンし、選んだリソースのテンプレートを作成します。スキャンの結果は、30 日で期限が切れます。
し インポートは、既存のリソースを作り直さずに、スタックの管理に加える操作です。1 回の変更セットで、200 リソースまで取り込めます。
ほ AWS Config は、リソースの設定の履歴を記録しますが、テンプレートは作成しません。
試 「1 つのスタックが大きくなったので、リソースを作り直さずに分割する」→ スタックリファクタリングです。
注 読み取りの権限がないリソースは、エラーにならずに、スキャンの結果から除かれます。''',
 fig=dict(title='東京の |214 リソースのテンプレート|から、大阪の環境も作成する', g='''
 . | s=cfn:CloudFormation IaC ジェネレーター／テンプレートを作成 | . | v=vpcsvc:Amazon VPC／ネットワーク
 g=git:Git リポジトリ／東京と大阪で共用 | i=cfn:CloudFormation 変更セット／インポート | c=cfn:AWS CloudFormation／東京のスタック | d=rds:Amazon RDS／注文の DB
 . | . | o=cfn:AWS CloudFormation／大阪のスタック | .
 [region 東京リージョン] s v i c d [region 大阪リージョン] o [box 本番の 214 リソース] v d
 s>v 1 スキャン; s>g 2 テンプレート; g>i 3; i>c 4; c>d 5 ドリフト検出; g>o 6''', steps=['基盤チームが、IaC ジェネレーターで、東京リージョンのリソースをスキャンします。', '選んだリソースのテンプレートを作成します。環境ごとに違う値をパラメータにして、Git に保存します。', '変更セットの種類に IMPORT を指定し、取り込むリソースの ID を渡します。', '変更セットを実行します。リソースは作り直されず、スタックの管理に加わります。', 'ドリフト検出で、テンプレートと実際の設定に差がないことを確認します。', '同じテンプレートに大阪用のパラメータを渡し、大阪のスタックを作成します。'], d='''し スタックは、ネットワーク・DB・アプリのように、変更の頻度と担当者で分けます。1 つのテンプレートに書けるリソースは、500 までです。
し スタックの間の値は、出力のエクスポートと `Fn::ImportValue` で渡します。ほかのスタックが参照している出力は、変更も削除もできません。
ほ `cdk migrate` は、IaC ジェネレーターの結果から、CDK アプリのコードを作成します。YAML でなく、プログラミング言語で管理する場合に使います。
試 「インポートの後に、テンプレートと実際の設定が同じか確認する」→ ドリフト検出です。インポートでは、設定の一致は確認されません。
注 ドリフト検出が比較するのは、テンプレートに書いた値だけです。ネストされたスタックには、個別に実行します。'''),
 code=dict(title='|インポート用の変更セット|で、本番の DB をスタックに加える', sec='AWS CLI ・ CloudFormation', cap='IaC ジェネレーターでテンプレートを作成し、既存の DB をスタックに取り込むコマンド', lang='bash', src='''# 1. 東京リージョンのリソースをスキャンする
aws cloudformation start-resource-scan

# 2. 選んだリソースから、テンプレートを作成する
aws cloudformation create-generated-template \\
  --generated-template-name minato-db \\
  --resources file://selected.json \\
  --template-configuration DeletionPolicy=RETAIN

# 3. テンプレートを get-generated-template で保存し、変更セットを作成する
aws cloudformation create-change-set \\
  --stack-name minato-db --change-set-name import-1 \\
  --change-set-type IMPORT \\
  --resources-to-import file://import.json \\
  --template-body file://minato-db.yaml

# 4. 変更セットを実行する（リソースは作り直されない）
aws cloudformation execute-change-set \\
  --stack-name minato-db --change-set-name import-1''', marks=[(8, 'DeletionPolicy', 'インポートに必須の属性です。スタックを削除しても、DB は残ります。'), (13, 'IMPORT', 'リソースを新規に作成せず、既存のリソースをスタックに加えます。'), (14, 'resources-to-import', '論理 ID と、実際のリソースの ID の組を書いたファイルです。')], d='''し スキャンの対象は、リージョン全体か、指定したリソースタイプだけにできます。実行できるのは 1 日 10 回までで、10,000 リソース以上なら 1 日 1 回です。
ほ 既存のリソースの名前をテンプレートに書けば、変更セットの `--import-existing-resources` で、同じ名前のリソースを自動で取り込めます。
試 「リソースをスタックの管理から外し、リソースは残す」→ DeletionPolicy を Retain にしてから、テンプレートから削除します。
注 インポートの変更セットには、新規の作成・削除・設定の変更を含められません。設定の変更は、取り込んだ後に、別の変更セットで行います。
注 パスワードなどの書き込み専用のプロパティは、スキャンで読み取れません。Secrets Manager を参照する書き方に変更します。'''),
 table=dict(title='IaC のツールを、|記述の方法と対象|で選ぶ', cols=['ツール', '記述の方法', '向く場面'], rows=[('AWS CloudFormation', 'YAML・JSON', 'AWS のリソースを、追加のツールなしで管理する'), ('AWS CDK', 'TypeScript・Python など', '標準の構成を再利用し、単体テストも実行する'), ('AWS SAM', '短い記法の YAML', 'サーバーレスのアプリを、ローカルでも実行する'), ('Terraform', 'HCL', '複数のクラウドと SaaS を、同じツールで管理する'), ('AWS Infrastructure Composer', '図の編集（VS Code など）', '図を見ながら、テンプレートを作成する')], hi=0, d='''し CDK は、`cdk synth` でコードからテンプレートを合成し、`cdk deploy` で CloudFormation のスタックを作成します。初回は `cdk bootstrap` が必要です。
し SAM は、テンプレートの `Transform` の 1 行で、短い記法を CloudFormation のリソースに変換します。`sam local invoke` で、関数を手元で実行できます。
ほ Terraform は、管理するリソースを状態ファイルに記録します。CloudFormation では、スタックが状態を記録するので、ファイルの管理は不要です。
試 「Lambda 関数と API を少ない記述で定義し、ローカルでテストする」→ AWS SAM です。
注 Infrastructure Composer の単独のコンソールは、2026 年 12 月に終了しました。VS Code の AWS Toolkit と、CloudFormation のコンソールでは、図で編集できます。'''),
 quiz=[('コンソールで作成した本番の VPC と DB を、停止せずに AWS CloudFormation で管理したい。テンプレートを手で書く作業も減らしたい。どうするか。', [('IaC ジェネレーターでテンプレートを作成し、リソースのインポートでスタックに取り込む', '既存のリソースを作り直さずに、スタックの管理に加えられます。'), ('IaC ジェネレーターのテンプレートから新しいスタックを作成し、データを移行する', 'テンプレートを書く作業は減りますが、データの移行の間、停止が必要です。'), ('AWS Config の記録を有効にし、設定の履歴を Amazon S3 に保存する', '設定の履歴は残りますが、CloudFormation での変更はできません。'), ('CloudFormation のドリフト検出を実行し、差分をテンプレートに反映する', 'ドリフト検出の対象は、すでにスタックにあるリソースだけです。')], '既存のリソースは、IaC ジェネレーターでテンプレートを作成し、インポートでスタックに取り込みます。'), ('開発チームは TypeScript を使っている。暗号化などの社内の標準を組み込んだ構成を再利用し、単体テストも実行したい。デプロイには AWS CloudFormation を使う。どのツールを選ぶか。', [('AWS CDK', 'TypeScript で構成を定義してテストし、CloudFormation のテンプレートに合成できます。'), ('AWS SAM', 'サーバーレスのリソースを短く書く YAML の記法です。TypeScript では定義できません。'), ('CloudFormation モジュール', '構成は再利用できますが、JSON か YAML で定義します。TypeScript の単体テストは使えません。'), ('Terraform', 'HCL で書き、CloudFormation を使わずに AWS の API を呼び出します。')], 'プログラミング言語・単体テスト・CloudFormation でのデプロイがそろうのは、AWS CDK です。')]),

dict(skill='2.1.1',
 t='|CreationPolicy と cfn-signal|で、初期化の完了を待つ',
 wrong='EC2 の起動だけで完了にする',
 right='初期化の成功を待って完了にする',
 need='アプリの初期化が成功したときだけ、スタックの作成を完了にしたい',
 cmp='''
 c=cfn:AWS CloudFormation／大阪のスタック | a=asg:Auto Scaling グループ／4 台を起動 | e=ec2:Amazon EC2／ユーザーデータ
 . | w-=tag:CREATE_COMPLETE／アプリは停止中 & k+=tag:CreationPolicy／成功を 4 つ待つ | s+=ci-code:cfn-signal／初期化の結果
 - c>a; a>e 起動; a>w bad 起動で完了
 + c>a; a>e 起動; e>s; s>k 送信; k>c 完了''',
 prob='スタックは CREATE_COMPLETE になったが、ユーザーデータが途中で失敗し、大阪の 4 台とも在庫管理アプリが動いていなかった',
 key='「EC2 の初期化が終わるまで、スタックを完了にしない」→ CreationPolicy と、cfn-signal',
 kw=('スタックの更新でも、新しいインスタンスの初期化を待って入れ替えたい', 'UpdatePolicy の WaitOnResourceSignals', 'CreationPolicy は、作成のときだけ有効'),
 d='''場 東京の 214 リソースを、停止せずにスタックに取り込みました。基盤チームは、同じテンプレートで、大阪に在庫管理アプリの環境を作成しました。
場 スタックは作成完了ですが、4 台ともアプリに接続できません。ユーザーデータが、大阪の Parameter Store にない値を取得しようとして、途中で終了していました。
し CloudFormation は、EC2 が起動すると、リソースを作成完了にします。OS の中で動くユーザーデータの結果は、確認しません。
し CreationPolicy には、必要な成功のシグナルの数（Count。既定は 1）と、待つ時間（Timeout。既定は 5 分、最長 12 時間）を設定します。
ほ DependsOn は、リソースを作成する順番を決める属性です。OS の中の初期化が終わったかどうかは、判定しません。
試 「AWS の外で行う処理の完了を、スタックの作成の途中で待つ」→ WaitCondition です。
注 必要なパッケージは、先に AMI に入れておきます。起動時の処理が少ないほど、初期化の時間と失敗の原因が減ります。''',
 fig=dict(title='4 台の初期化の結果を、|cfn-signal|で CloudFormation に送る', g='''
 c=cfn:AWS CloudFormation／大阪のスタック | a=asg:Auto Scaling グループ／4 台を起動 | i=ci-tool:cfn-init／設定とアプリの起動 | h=ci-check:ヘルスチェック／localhost:8080
 . | k=tag:CreationPolicy／15 分で 4 つ | . | s=ci-code:cfn-signal／終了コード
 [region 大阪リージョン] * [ec2 EC2 のユーザーデータ] i h s
 c>a 1; a>i 2; i>h 3; h>s 4; s>k 5 成功か失敗; k>c 6''', steps=['CloudFormation が、Auto Scaling グループを作成します。CreationPolicy があるので、まだ完了にしません。', 'Auto Scaling グループが 4 台を起動し、各インスタンスがユーザーデータを実行します。', 'cfn-init が、テンプレートのメタデータを読み、ファイルの作成とアプリの起動を行います。', 'アプリの URL に接続し、正常な応答が返ることを確認します。', 'cfn-signal が、確認の終了コードを CloudFormation に送ります。0 が成功、ほかは失敗です。', '成功が 4 つそろうと、作成が完了します。失敗か、15 分の超過で、ロールバックします。'], d='''し cfn-init が読むのは、テンプレートの `AWS::CloudFormation::Init` に書いた、パッケージ・ファイル・サービスの定義です。
し ヘルパースクリプトは、自動では動きません。cfn-init と cfn-signal のコマンドを、ユーザーデータに書きます。
ほ cfn-hup は、メタデータの変更を検知するデーモンです。インスタンスを入れ替えずに、OS の中の設定を更新する場合に使います。
試 「失敗の原因を調べるために、作成に失敗したリソースを残す」→ スタックの作成オプションで、ロールバックを無効にします。
注 cfn-signal は、CloudFormation のエンドポイントに HTTPS で接続します。シグナルが届かないときは、ネットワークの経路も確認します。'''),
 code=dict(title='|CreationPolicy と cfn-signal|を、テンプレートに設定する', sec='AWS CloudFormation ・ EC2 Auto Scaling', cap='4 台の初期化の成功を待ってから、作成と更新を完了にするテンプレートの抜粋', lang='yaml', src='''StockAsg:
  Type: AWS::AutoScaling::AutoScalingGroup
  CreationPolicy:
    ResourceSignal: { Count: 4, Timeout: PT15M }
  UpdatePolicy:
    AutoScalingRollingUpdate: { MinInstancesInService: 4,
      WaitOnResourceSignals: true, PauseTime: PT15M }
  # Properties と、cfn-init が読む Metadata は省略
StockTemplate:
  Type: AWS::EC2::LaunchTemplate
  Properties:
    LaunchTemplateData:
      UserData:
        Fn::Base64: !Sub |
          #!/bin/bash
          /opt/aws/bin/cfn-init --stack ${AWS::StackName} \\
            --resource StockTemplate --region ${AWS::Region}
          curl -sf --retry 30 --retry-delay 10 --retry-all-errors \\
            localhost:8080/health
          /opt/aws/bin/cfn-signal -e $? --stack ${AWS::StackName} \\
            --resource StockAsg --region ${AWS::Region}''', marks=[(4, 'Count: 4', '成功のシグナルが 15 分以内に 4 つ届かないと、作成は失敗します。'), (7, 'WaitOnResourceSignals', '更新でも、1 台ごとにシグナルを待ちます。既定は false です。'), (20, '-e $?', '直前の curl の終了コードを送ります。0 なら成功です。')], d='''し 更新で同時に入れ替える台数（MaxBatchSize）の既定は 1 です。1 台のシグナルを受け取ると、次の 1 台に進みます。
し ユーザーデータの出力は、インスタンスの `/var/log/cloud-init-output.log` に残ります。cfn-init のログは `/var/log/cfn-init.log` です。
ほ UpdatePolicy の AutoScalingReplacingUpdate は、新しい Auto Scaling グループを作成し、成功した後に、元のグループを削除します。
試 「起動テンプレートを変更しても、既存のインスタンスが入れ替わらない」→ UpdatePolicy を設定していない状態です。
注 cfn-signal の `--resource` には、CreationPolicy を付けたリソースの論理 ID を指定します。起動テンプレートの ID では、シグナルが数えられません。'''),
 table=dict(title='CloudFormation が待つ対象を、|属性とリソース|ごとに区別する', cols=['属性・リソース', '待つ対象', '使う場面'], rows=[('DependsOn', '指定したリソースの作成', '作成の順番を決める'), ('CreationPolicy', 'cfn-signal のシグナル', 'EC2 の初期化の完了を待つ'), ('UpdatePolicy', '入れ替えた EC2 のシグナル', 'Auto Scaling グループを順番に更新する'), ('WaitCondition', '署名付き URL へのシグナル', 'AWS の外の処理の完了を待つ'), ('カスタムリソース', 'Lambda 関数の応答', 'スタックの中で、独自の処理を実行する')], hi=1, d='''し `!Ref` や `!GetAtt` でほかのリソースを参照すると、CloudFormation が作成の順番を自動で決めます。
し DependsOn が必要なのは、参照がないのに順番がある場合です。例は、インターネットゲートウェイのアタッチと、それを使うルートです。
ほ CreationPolicy は、シグナルを待つリソース自身に付ける属性です。WaitCondition は、独立したリソースとしてテンプレートに追加します。
試 「DB の作成が終わってから、EC2 を起動する」→ DependsOn か、DB のエンドポイントの参照です。
注 VPC の中から WaitCondition にシグナルを送るには、CloudFormation が使う S3 バケットへの経路が必要です。'''),
 quiz=[('AWS CloudFormation で、Auto Scaling グループの 4 台を作成している。ユーザーデータの処理が失敗しても、スタックは作成完了になる。4 台すべての処理が成功したときだけ、作成完了にしたい。どうするか。', [('CreationPolicy で 4 つのシグナルを待ち、cfn-signal で処理の結果を送る', '4 つの成功が届くまで完了になりません。失敗か時間の超過なら、ロールバックします。'), ('UpdatePolicy でシグナルの待機を有効にし、cfn-signal で処理の結果を送る', 'スタックの更新だけに適用される設定です。作成のときは、シグナルを待ちません。'), ('DependsOn で、Auto Scaling グループの後に、確認用のリソースを作成する', '作成の順番を決める属性です。ユーザーデータの結果は確認しません。'), ('Auto Scaling グループのヘルスチェックを、ELB のヘルスチェックに変更する', '異常なインスタンスは置き換わりますが、スタックは、処理の結果を待たずに作成完了になります。')], 'EC2 の初期化の完了は、CreationPolicy で待ち、cfn-signal で伝えます。'), ('プライベートサブネットの EC2 で cfn-signal を実行しているが、スタックは毎回、時間の超過でロールバックする。ログでは、アプリの初期化は成功している。原因はどれか。', [('EC2 から CloudFormation のエンドポイントに接続する経路がない', 'NAT ゲートウェイか、CloudFormation のインターフェイス VPC エンドポイントが必要です。'), ('EC2 の IAM ロールに、cloudformation:SignalResource の許可がない', 'cfn-signal は、認証情報がなくても、自分が属するスタックにシグナルを送れます。'), ('セキュリティグループで、CloudFormation からのインバウンドを許可していない', 'シグナルは EC2 から送るので、インバウンドの許可は不要です。'), ('Auto Scaling グループに、UpdatePolicy を設定していない', '更新のときの設定です。作成のときのシグナルには影響しません。')], 'シグナルが届かないときは、EC2 から CloudFormation のエンドポイントへの経路を確認します。')]),

dict(skill='2.1.1',
 t='|Lambda のカスタムリソース|で、手作業をスタックに組み込む',
 wrong='ランブックを見て手作業で行う',
 right='カスタムリソースで自動にする',
 need='CloudFormation が対応しない 3 つの作業も、スタックの作成と削除に含めたい',
 cmp='''
 u=users:基盤チーム | c=cfn:AWS CloudFormation／大阪のスタック | d=rds:Amazon RDS／注文の DB
 k-=doc:ランブック／3 つの手作業 | l+=lambda:AWS Lambda／カスタムリソース | .
 [cloud] c d l
 - u>c; c>d 作成; u>k; k>d bad DB ユーザーの作成漏れ
 + u>c; c>d 作成; c>l; l>d ユーザー作成''',
 prob='大阪で、ランブックにある DB ユーザーの作成を忘れ、注文の API が DB に接続できなかった。作成のたびに、手作業が 3 つ必要になる',
 key='「CloudFormation が対応しない処理を、スタックの中で実行する」→ Lambda 関数を使うカスタムリソース',
 kw=('テンプレートで、常に最新の Amazon Linux の AMI を使いたい', 'Parameter Store のパラメータを参照する', 'カスタムリソースの Lambda 関数は不要'),
 d='''場 cfn-signal を使い、大阪の在庫管理アプリは、4 台とも正常に起動するようになりました。しかし、注文の環境の作成には、手作業が残っています。
場 DB ユーザーの作成、決済会社への環境の登録、S3 への初期データの配置の 3 つです。ランブックがあっても、1 つ忘れるとアプリが動きません。
し カスタムリソースの作成・更新・削除のときに、CloudFormation は、ServiceToken に指定した Lambda 関数か SNS トピックにリクエストを送ります。
し 応答が届くまで、スタックの処理は次に進みません。待つ時間は既定で 3,600 秒で、`ServiceTimeout` で短くできます。
ほ スタックの作成の後に CodeBuild で処理を実行する方法では、スタックを削除しても、登録の解除などの後始末が実行されません。
試 「スタックを更新しても、Lambda 関数が呼び出されない」→ カスタムリソースのプロパティに変更がないことが原因です。
注 Lambda 関数は、同じリクエストが 2 回届いても、結果が変わらないように作成します。ユーザーがすでにあるときは、エラーにしません。''',
 fig=dict(title='|Lambda 関数|が 3 つの作業を行い、CloudFormation に応答する', g='''
 c=cfn:AWS CloudFormation／大阪のスタック | l=lambda:AWS Lambda／カスタムリソース | n=nat:NAT ゲートウェイ／外部への経路 | p=server:決済会社の API
 r=s3:Amazon S3／応答の保存先 | e=endpoint:ゲートウェイエンドポイント／S3 への経路 | d=rds:Amazon RDS／注文の DB | .
 . | s=s3:Amazon S3／初期データ | . | .
 [vpc 大阪の VPC] l d e n [vendor 決済会社] p
 c>l 1; l>d 2; l>n; n>p 3; l>e; e>s 4; e>r 5; r>c 6''', steps=['DB の作成が終わると、CloudFormation が、作成のリクエストを Lambda 関数に送ります。', 'Lambda 関数が、注文の DB に、アプリが接続に使うユーザーを作成します。', '決済会社の API に、大阪の環境を登録します。外部への通信は、NAT ゲートウェイを通ります。', 'S3 のバケットに、初期データを配置します。', '成功か失敗の応答を、リクエストに含まれる署名付き URL で、S3 に保存します。', 'CloudFormation が応答を読み取ります。成功なら次のリソースに進み、失敗ならロールバックします。'], d='''し DB の管理者のパスワードは、Lambda 関数が Secrets Manager から取得します。カスタムリソースのプロパティには書きません。
し Lambda 関数を VPC に接続するのは、プライベートサブネットの DB に接続するためです。DB を使わない処理なら、VPC の設定は不要です。
ほ CDK の Provider フレームワークは、応答の送信を代わりに行います。`isComplete` を使うと、Lambda のタイムアウトより長い処理の完了も待てます。
試 「VPC の Lambda 関数は成功したのに、スタックが応答を待ち続ける」→ S3 への経路がなく、応答を送れない状態です。
注 応答に含めた値は、スタックのイベントなどに表示されます。シークレットを返すときは、`NoEcho` を true にします。'''),
 code=dict(title='カスタムリソースの Lambda 関数で、|応答を必ず送る|', sec='AWS Lambda ・ カスタムリソース', cap='初期データの配置と削除を行い、失敗したときも応答を送る Lambda 関数', lang='python', src='''import boto3, cfnresponse

s3 = boto3.resource("s3")

def handler(event, context):
    props = event["ResourceProperties"]
    physical_id = props["Bucket"]
    status, reason = cfnresponse.SUCCESS, "OK"
    try:
        bucket = s3.Bucket(props["Bucket"])
        if event["RequestType"] == "Delete":
            bucket.object_versions.delete()
        else:
            source = {"Bucket": props["Source"], "Key": "seed.json"}
            bucket.copy(source, "seed.json")
    except Exception as e:
        status, reason = cfnresponse.FAILED, str(e)
    finally:
        cfnresponse.send(event, context, status, {},
                         physical_id, reason=reason)''', marks=[(7, 'physical_id', '更新で違う ID を返すと置き換えとみなされ、前の ID に Delete が送られます。'), (11, 'Delete', '削除のときは、バケットを空にします。空でないバケットは、削除に失敗します。'), (19, 'cfnresponse.send', '例外が発生しても応答を送ります。送らないと、既定で 1 時間待ち続けます。')], d='''し cfnresponse は、テンプレートの中にコードを書いた関数（`ZipFile`）だけで使えるモジュールです。ZIP の関数には、同じ処理を自分で含めます。
し RequestType は、Create・Update・Delete の 3 つです。Create と Update では、初期データを配置します。
ほ 1 つの API を呼び出すだけの処理なら、CDK の AwsCustomResource で、Lambda 関数のコードを書かずに定義できます。
試 「Delete の処理が失敗し、スタックが DELETE_FAILED になった」→ 関数のエラーを修正するか、そのリソースを残す指定で、もう一度削除します。
注 プロパティのバケット名が変わると、新しいバケットに配置した後、前のバケットに Delete が実行されます。'''),
 table=dict(title='CloudFormation の機能を補う方法を、|用途|で選ぶ', cols=['方法', 'できること', '使う場面'], rows=[('カスタムリソース', 'Lambda 関数の呼び出し', 'DB ユーザーの作成など、独自の処理'), ('レジストリのリソースタイプ', '他社のリソースの管理', '監視などの SaaS を、テンプレートで定義'), ('マクロ', 'テンプレートの変換', '共通の設定を、作成の前に追加'), ('動的参照', 'シークレットなどの値の取得', 'パスワードを、テンプレートに書かない'), ('CloudFormation Hooks', '作成の前の設定の検証', '基準に合わないリソースの作成を拒否')], hi=0, d='''し 動的参照は `{{resolve:secretsmanager:名前:SecretString:password}}` の形式です。CloudFormation が、作成と更新のときに値を取得します。
し `Transform` に `AWS::LanguageExtensions` を書くと、`Fn::ForEach` で、同じ種類のリソースを繰り返して定義できます。
ほ レジストリのリソースタイプは、ドリフト検出に対応します。カスタムリソースで作成したものは、ドリフト検出の対象外です。
試 「他社の監視サービスの設定も、Lambda 関数を作らずにテンプレートで管理する」→ レジストリのリソースタイプです。
注 マクロが変換するのは、テンプレートの内容です。リソースを作成した後の処理には、カスタムリソースを使います。'''),
 quiz=[('CloudFormation のスタックを削除すると、Amazon S3 のバケットにオブジェクトが残っていて、毎回失敗する。バケットと中身を、スタックの削除と一緒に自動で削除したい。どうするか。', [('Lambda 関数を使うカスタムリソースを追加し、削除のリクエストでバケットを空にする', 'CloudFormation が、バケットの削除の前に関数を呼び出し、中身を削除できます。'), ('バケットの DeletionPolicy を Delete にする', '既定と同じ設定です。オブジェクトが残っているバケットは、削除に失敗します。'), ('S3 のライフサイクルルールで、オブジェクトを 1\xa0日後に期限切れにする', '削除は非同期なので、スタックを削除するときに空とは限りません。'), ('バケットの DeletionPolicy を Retain にする', 'スタックの削除は成功しますが、バケットと中身が残ります。')], 'CloudFormation が対応しない処理は、カスタムリソースの Lambda 関数で実行します。'), ('カスタムリソースの Lambda 関数で例外が発生した。ログにはエラーがあるが、スタックは CREATE_IN_PROGRESS のまま 1 時間進まない。例外のときは、すぐにロールバックさせたい。どうするか。', [('例外を処理し、FAILED の応答を署名付き URL に送る', 'CloudFormation は、応答で失敗を判断し、すぐにロールバックを始めます。'), ('Lambda 関数のタイムアウトを延ばす', '関数の実行時間の上限が変わるだけで、例外の応答は送られません。'), ('Lambda 関数に、デッドレターキューを設定する', '失敗したイベントを保存しますが、CloudFormation には応答が届きません。'), ('スタックの作成のタイムアウトを 30 分にする', '待つ時間は短くなりますが、例外の後も 30 分待ちます。')], 'カスタムリソースの関数は、成功でも失敗でも、必ず応答を送ります。')]),

dict(skill='2.1.K2',
 t='|変更セットとスタックポリシー|で、DB の置き換えを防ぐ',
 wrong='差分を確認せずに更新する',
 right='変更セットで確認し、DB を保護する',
 need='テンプレートの変更で、本番の DB が置き換えや削除にならないようにしたい',
 cmp='''
 u=users:基盤チーム | s+=cfn:CloudFormation 変更セット／置き換えを確認 | c=cfn:AWS CloudFormation／本番のスタック
 . | d=rds:Amazon RDS／注文の DB | k+=tag:スタックポリシー／DB の置き換えを拒否
 - u>c bad 確認なしで更新; c>d bad 置き換え・削除
 + u>s; s>c 実行; c>k; k>d x 置き換え''',
 prob='DB の識別子を変更した更新で、注文の DB が空の DB に置き換わり、元の DB は削除された。復元しても、6 時間分の注文を失った',
 key='「更新の前に、置き換えの有無を確認する」→ 変更セット、「DB の置き換えを拒否する」→ スタックポリシー',
 kw=('スタックを削除しても、DB のデータを残したい', 'DeletionPolicy の Retain か Snapshot', '置き換えのときの扱いは、UpdateReplacePolicy'),
 d='''場 3 つの作業もスタックに入り、大阪に注文の環境を作成できました。確認が終わったので、コストを抑えるために、この環境は削除しました。
場 次に、東京の本番で、命名規則に合わせて DB の識別子を変更しました。テンプレートの整理で UpdateReplacePolicy を消していたため、元の DB は削除されました。
し 更新の動作は、プロパティごとに「中断なし」「一時的な中断」「置き換え」のどれかに決まっています。RDS の `DBInstanceIdentifier` の変更は、置き換えです。
し 変更セットは、変更されるリソースごとに `Replacement`（True・False・Conditional）を表示します。実行するまで、リソースは変わりません。
ほ ドリフト検出は、スタックの外で変更された設定を見つける機能です。これから行う更新の影響は、変更セットで確認します。
試 「更新の後にエラーが増えたら、自動で元に戻す」→ ロールバックトリガーに、CloudWatch アラームを設定します。
注 DB が削除されると、自動スナップショットも削除されます。残るのは、手動のスナップショットだけです。''',
 fig=dict(title='|変更セットの確認と承認|の後に、本番のスタックを更新する', g='''
 g=git:Git リポジトリ／テンプレート | b=codebuild:AWS CodeBuild／Replacement を確認 | s=cfn:CloudFormation 変更セット／差分の一覧 | . | .
 . | p=codepipeline:AWS CodePipeline／本番の更新 | r=role:IAM ロール／本番の更新用 | c=cfn:AWS CloudFormation／本番のスタック | d=rds:Amazon RDS／注文の DB
 u=users:承認者 | n=sns:Amazon SNS／承認の依頼 | . | k=tag:スタックポリシー／置き換えを拒否 | .
 [acct ツールアカウント] b p n [acct 本番アカウント] s r c d k
 g>p 1; p>r 2; r>s; p>b ; b>s 3; p>n 4; n>u; u>p 承認; s>c 5 実行; c>d; k>c 6''', steps=['Git のテンプレートを変更すると、CodePipeline が開始します。', 'CloudFormation のアクションが、本番アカウントのロールを引き受け、変更セットを作成します。', 'CodeBuild が変更セットを調べ、DB の Replacement が True なら、パイプラインを停止します。', '手動承認のアクションが、Amazon SNS で承認を依頼します。承認者は、差分を確認して承認します。', '承認されると、変更セットを実行し、スタックを更新します。', 'スタックポリシーは、確認で見落とした場合でも、DB の置き換えと削除を拒否します。'], d='''し CloudFormation のアクションモードは、変更セットの作成が CHANGE_SET_REPLACE、実行が CHANGE_SET_EXECUTE です。
し 変更セットを実行すると、同じスタックのほかの変更セットは削除されます。更新の後のスタックには、使えないためです。
ほ 通常の変更セットは、コンソールで直接変更された設定を考慮しません。ドリフト対応の変更セット（`REVERT_DRIFT`）なら、実際の設定とも比較します。
試 「開発者に RDS の権限を付けずに、スタックだけを更新させる」→ CloudFormation のサービスロールを指定します。
注 変更セットを確認しても、更新が成功するとは限りません。権限やクォータの不足は、実行のときのエラーになります。'''),
 code=dict(title='DB の置き換えと削除を、|スタックポリシー|で拒否する', sec='AWS CloudFormation ・ スタックポリシー', cap='本番のスタックに設定し、DB の置き換えと削除だけを拒否するスタックポリシー', lang='json', src='''{
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "Update:*",
      "Principal": "*",
      "Resource": "*"
    },
    {
      "Effect": "Deny",
      "Action": [ "Update:Replace", "Update:Delete" ],
      "Principal": "*",
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "ResourceType": [ "AWS::RDS::DBInstance" ]
        }
      }
    }
  ]
}''', marks=[(5, 'Update:*', 'スタックポリシーを設定すると、許可を書いていない更新は、すべて拒否されます。'), (11, 'Update:Replace', '拒否は許可より優先されます。置き換えにならない変更は、実行できます。'), (16, 'ResourceType', 'リソースタイプで指定するので、DB を追加しても適用されます。')], d='''し スタックポリシーは、スタックの作成のときか、`set-stack-policy` で設定します。設定した後は、変更できますが、削除はできません。
し 置き換えが必要なときは、更新のコマンドに一時的なポリシーを指定します。有効なのは、その更新の間だけです。
ほ IAM ポリシーは、だれが更新できるかを制御します。スタックポリシーは、どのリソースを更新できるかを、すべての利用者に同じ条件で制御します。
試 「特定の DB だけを保護する」→ Resource に `LogicalResourceId/論理 ID` を指定します。
注 有効なのは、スタックの更新のときだけです。スタックの削除と、RDS のコンソールからの DB の削除は防げません。'''),
 table=dict(title='スタックと DB を保護する設定を、|防ぐ操作|で選ぶ', cols=['設定', '防ぐ操作', '設定する対象'], rows=[('DeletionPolicy', 'スタックの削除による、DB の削除', 'テンプレートのリソース'), ('UpdateReplacePolicy', '置き換えの後の、元の DB の削除', 'テンプレートのリソース'), ('スタックポリシー', '更新での置き換えと削除', 'スタック'), ('スタックの削除保護', 'スタックの削除', 'スタック'), ('RDS の削除保護', 'コンソールや API での、DB の削除', 'DB')], hi=2, d='''し DeletionPolicy の既定は削除です。例外として、RDS の DB インスタンス（クラスターに属さないもの）は、スナップショットを作成してから削除します。
し UpdateReplacePolicy の既定は、RDS でも削除です。DeletionPolicy の値は、置き換えのときには使われません。
ほ 値の Retain はリソースをそのまま残し、Snapshot はスナップショットを作成してから削除します。データだけを残すなら、Snapshot でコストを抑えられます。
試 「本番のスタックを、誤って削除できないようにする」→ スタックの削除保護です。既定では無効です。
注 Retain で残したリソースは、スタックの管理から外れます。料金は、リソースを削除するまでかかります。'''),
 quiz=[('AWS CloudFormation のスタックに、注文の DB がある。テンプレートの変更で DB が置き換わることを防ぎ、ほかのリソースは今までどおり更新したい。どうするか。', [('スタックポリシーで、DB への Update:Replace と Update:Delete を拒否する', '更新の途中で DB の置き換えを拒否し、ほかのリソースの更新は許可できます。'), ('スタックの削除保護を有効にする', 'スタック全体の削除を防ぐ設定です。更新での置き換えは防げません。'), ('DB の DeletionPolicy を Retain にする', 'スタックを削除したときに DB を残す設定です。更新での置き換えは防げません。'), ('RDS の DB の削除保護を有効にする', '元の DB の削除は防げますが、空の DB への置き換えは実行されます。')], '更新での置き換えと削除は、スタックポリシーで拒否します。'), ('テンプレートで、DB に DeletionPolicy: Retain を設定している。DB の識別子を変更して更新すると、新しい DB が作成され、元の DB は削除された。原因はどれか。', [('UpdateReplacePolicy を設定していない', '置き換えの後の元のリソースには、UpdateReplacePolicy が適用されます。既定は削除です。'), ('スタックの削除保護を有効にしていない', 'スタックの削除だけを防ぐ設定で、更新には影響しません。'), ('変更セットを使わずに、スタックを直接更新した', '確認の手順が違うだけで、変更セットを実行しても、元の DB は削除されます。'), ('DeletionPolicy の Retain は、RDS では使えない', 'Retain は、どのリソースにも使えます。')], '置き換えに備えて、DeletionPolicy と UpdateReplacePolicy の両方を設定します。')]),

dict(skill='2.1.2',
 t='|CloudFormation StackSets|で、監査用ロールを配布する',
 wrong='アカウントごとに手作業で作成する',
 right='スタックセットで OU に配布する',
 need='監査用の設定を、組織のすべてのアカウントと、今後追加するアカウントに自動で配布したい',
 cmp='''
 u=users:基盤チーム | s+=cfn:CloudFormation StackSets／1 回の操作 | a=role:IAM ロール／監査用
 . | . | n=role:IAM ロール／監査用
 [cloud] s a n [acct 既存のアカウント] a [acct 新しい 3 アカウント] n
 - u>a bad 手作業で 92 回; u>n x 作成漏れ
 + u>s; s>a; s>n 自動デプロイ''',
 prob='46 アカウントの 2 リージョンで、92 回の手作業が必要になる。前回は 2 週間かかり、新しい 3 アカウントの監査用ロールが漏れていた',
 key='「組織の全アカウントと、新しいアカウントに自動で配布する」→ StackSets のサービスマネージドと、自動デプロイ',
 kw=('AWS Organizations に参加していないアカウントにも、配布したい', 'StackSets のセルフマネージドのアクセス許可', '管理側と対象側に、IAM ロールを先に作成する'),
 d='''場 本番の DB の置き換えは、変更セットの確認とスタックポリシーで防げるようになりました。次は、すべてのアカウントに必要な、監査用の設定です。
場 監査の担当者が使うロールが、3 つのアカウントにありませんでした。CI/CD のために追加した、ツール・検証・本番のアカウントです。
し サービスマネージドのアクセス許可では、Organizations の信頼されたアクセスを使います。配布に必要なロールは、StackSets が自動で作成します。
し 自動デプロイを有効にすると、OU に追加されたアカウントにスタックを作成し、OU から外れたアカウントからは削除します。
ほ ネストされたスタックは、1 つのアカウントとリージョンの中で、テンプレートを分ける機能です。ほかのアカウントには配布できません。
試 「OU の中の一部のアカウントだけを、配布の対象から除く」→ アカウントのフィルターに DIFFERENCE を指定します。
注 IAM ロールはリージョンに属しません。同じ名前のロールを 2 つのリージョンのスタックで作成すると、2 つ目が失敗します。''',
 fig=dict(title='|委任管理者のスタックセット|から、45 アカウントに配布する', g='''
 . | . | r=role:IAM ロール／監査用 | .
 o=orgs:AWS Organizations／部署ごとの OU | s=cfn:CloudFormation StackSets／委任管理者 | a=cfn:AWS CloudFormation／監査用のスタック | c=config:AWS Config／設定の記録
 t=tag:新しいアカウント／OU に追加 | . | b=cfn:AWS CloudFormation／監査用のスタック | e=config:AWS Config／設定の記録
 [acct 管理アカウント] o t [acct ツールアカウント] s [acct 対象の 45 アカウント] r a c b e [region 東京リージョン] a c [region 大阪リージョン] b e
 o>s 1; s>a 2; a>r 3; a>c; s>b 4; b>e; t>o 5''', steps=['管理アカウントで、信頼されたアクセスを有効にし、ツールアカウントを委任管理者に登録します。', 'StackSets が、OU のアカウントに、東京のスタックを 10 アカウントずつ作成します。', '東京のスタックが、監査用のロールを作成し、AWS Config の記録を開始します。', '東京が終わると、大阪のスタックを作成します。約 40 分で、45 アカウントへの配布が完了します。', '新しいアカウントが OU に入ると、StackSets の自動デプロイが、同じスタックを作成します。'], d='''し スタックセットの配布先は、アカウントとリージョンの組（スタックインスタンス）で管理します。45 アカウントと 2 リージョンなので、90 個です。
し ロールは東京だけで作成します。テンプレートの Condition で、`AWS::Region` が東京のときだけ作成する条件を付けます。
ほ CodePipeline からも、StackSets のアクションでスタックセットを更新できます。テンプレートの変更に、承認を加える場合に使います。
試 「委任管理者のアカウントで AWS CLI を実行すると、スタックセットが見つからない」→ `--call-as DELEGATED_ADMIN` を付けます。
注 管理アカウントは対象になりません。同じテンプレートから、通常のスタックを作成します。46 アカウントのうち、対象が 45 なのはこのためです。'''),
 code=dict(title='|サービスマネージドのスタックセット|を、テンプレートで定義する', sec='AWS CloudFormation ・ StackSets', cap='監査用の設定を、OU の全アカウントの 2 リージョンに配布するスタックセットの定義', lang='yaml', src='''Baseline:
  Type: AWS::CloudFormation::StackSet
  Properties:
    StackSetName: audit-baseline
    PermissionModel: SERVICE_MANAGED
    CallAs: DELEGATED_ADMIN
    AutoDeployment:
      Enabled: true
      RetainStacksOnAccountRemoval: false
    Capabilities: [ CAPABILITY_NAMED_IAM ]
    TemplateURL: !Ref BaselineUrl
    OperationPreferences:
      MaxConcurrentCount: 10
      FailureToleranceCount: 2
      ConcurrencyMode: SOFT_FAILURE_TOLERANCE
      RegionConcurrencyType: SEQUENTIAL
    StackInstancesGroup:
      - DeploymentTargets:
          OrganizationalUnitIds: !Ref TargetOus
        Regions: [ ap-northeast-1, ap-northeast-3 ]''', marks=[(5, 'SERVICE_MANAGED', 'Organizations と連携します。各アカウントに、ロールを先に作る必要はありません。'), (8, 'Enabled: true', 'OU に追加されたアカウントに、自動でスタックを作成します。'), (14, 'FailureToleranceCount', 'リージョンごとに、失敗が 2 アカウントを超えると停止します。')], d='''し ConcurrencyMode の既定は STRICT_FAILURE_TOLERANCE で、同時に処理する数が「許容する失敗の数＋1」に下がります。SOFT_FAILURE_TOLERANCE では、指定した 10 のままです。
し `RegionConcurrencyType: SEQUENTIAL` は、Regions の順に 1 つずつ処理します。東京で停止すると、大阪には配布しません。
ほ RetainStacksOnAccountRemoval を true にすると、OU から外れたアカウントに、スタックとリソースが残ります。
試 「数アカウントの失敗では、全体の処理を止めない」→ 許容する失敗の数（FailureToleranceCount）を増やします。
注 サービスマネージドのスタックセットは、ネストされたスタックと、マクロ（SAM の Transform も含む）を使うテンプレートに対応しません。'''),
 table=dict(title='StackSets の|アクセス許可モデル|を、対象のアカウントで選ぶ', cols=['比較する項目', 'サービスマネージド', 'セルフマネージド'], rows=[('必要な IAM ロール', 'StackSets が自動で作成', '管理側と対象側に、自分で作成'), ('配布先の指定', '組織・OU', 'アカウント ID'), ('新しいアカウント', '自動デプロイで作成', '対象に追加する操作が必要'), ('管理アカウント', '対象にできない', '対象にできる'), ('向く場面', '組織の全アカウント', '組織に参加していないアカウント')], hi=2, d='''し セルフマネージドでは、管理側に AWSCloudFormationStackSetAdministrationRole、対象側に AWSCloudFormationStackSetExecutionRole を作成します。
し 作成のときの既定は、セルフマネージドです。サービスマネージドには、`SERVICE_MANAGED` の指定が必要です。
ほ どちらのモデルでも、東京と大阪のような複数のリージョンを、1 回の操作で指定できます。
試 「1 つのアカウントの、複数のリージョンに同じ構成を作成する」→ Organizations がなくても、セルフマネージドのスタックセットで作成できます。
注 委任管理者の権限は、OU ごとに制限できません。組織のすべてのアカウントに配布できるので、登録するアカウントを限定します。'''),
 quiz=[('AWS Organizations の 46 アカウントに、監査用の IAM ロールを作成したい。今後追加されるアカウントにも自動で作成し、アカウントごとの準備はなくしたい。どうするか。', [('サービスマネージドのスタックセットで OU を指定し、自動デプロイを有効にする', '必要なロールは自動で作成され、OU に追加されたアカウントにもスタックが作成されます。'), ('セルフマネージドのスタックセットで、46 のアカウント ID を指定する', 'アカウントごとに実行ロールの準備が必要で、新しいアカウントも自動では対象になりません。'), ('CodePipeline に、46 アカウントへのデプロイのアクションを追加する', 'アカウントごとに、ロールの作成とアクションの追加が必要です。'), ('Service Catalog のポートフォリオを、組織全体に共有する', '各アカウントの利用者が製品を起動するまで、ロールは作成されません。')], '組織の全アカウントへの配布は、サービスマネージドのスタックセットと自動デプロイです。'), ('サービスマネージドのスタックセットで、組織全体に監査用のロールを配布した。操作は成功したが、管理アカウントだけにロールがない。どうするか。', [('管理アカウントで、同じテンプレートから通常のスタックを作成する', 'サービスマネージドのスタックセットは、管理アカウントにはスタックを作成しません。'), ('管理アカウントを対象の OU に移動し、もう一度配布する', 'OU に入れても、管理アカウントは対象になりません。'), ('許容する失敗の数を増やして、もう一度配布する', '失敗ではなく、対象から除かれているので、結果は変わりません。'), ('自動デプロイを有効にして、次の配布を待つ', '対象になるのはメンバーアカウントだけです。管理アカウントには作成されません。')], 'サービスマネージドのスタックセットは、管理アカウントを対象にしません。')]),

dict(skill='2.1.3 2.1.K3',
 t='|AWS AppConfig|で、送料の設定を検証して段階的に反映する',
 wrong='設定の変更でアプリを再デプロイする',
 right='AppConfig で設定だけを変更する',
 need='送料の設定を、再デプロイせずに変更し、誤った値は反映の前に止めたい',
 cmp='''
 u=users:通販の担当者 | p-=codepipeline:AWS CodePipeline／再デプロイ 42 分 & a+=appconfig:AWS AppConfig／値を検証 | e=ecs:Amazon ECS／カート
 . | . | w+=cloudwatch:CloudWatch アラーム／注文の失敗率
 - u>p 送料; p>e bad 全員に
 + u>a 送料; a>e 20% ずつ; e>w; w>a ロールバック''',
 prob='送料を 500 円から 5,000 円に誤って変更し、会員全員に反映された。送料はコードに書かれていて、修正の再デプロイに 42 分かかった',
 key='「再デプロイせずに設定を変更し、異常があれば自動で戻す」→ AWS AppConfig の段階的なデプロイと、CloudWatch アラーム',
 kw=('EC2 の全台で、OS とエージェントの設定を、決めた状態に保ちたい', 'Systems Manager の State Manager', '関連付けのスケジュールで、設定を適用し続ける'),
 d='''場 監査用の設定は、新しいアカウントにも自動で配布されるようになりました。次の問題は、AWS のリソースではなく、アプリの設定で起きました。
場 カートの送料は、アプリのコードに書かれています。担当者が桁を誤り、修正の再デプロイが終わるまで、会員の画面に誤った送料が表示されました。
し AppConfig は、設定の新しいバージョンを、バリデーターで検証してからデプロイします。JSON スキーマか Lambda 関数を、2 つまで設定できます。
し デプロイ戦略は、反映する割合と時間、反映の後の監視時間（ベイク時間）を決めます。途中でアラームが発生すると、前のバージョンに戻ります。
ほ Parameter Store は、値を保存するサービスです。段階的な反映と自動ロールバックが必要なら、保存した値を AppConfig でデプロイします。
試 「デプロイが完了した後に、前の設定に戻す」→ 72 時間以内なら、完了したデプロイも停止の操作で戻せます。
注 バリデーターで止められるのは、範囲の外の値です。500 円を 600 円にする誤りは、段階的な反映とアラームで影響を小さくします。''',
 fig=dict(title='送料の設定を |20% ずつ反映|し、アラームで自動で戻す', g='''
 . | v=ci-check:バリデーター／0〜2,000 円 | . | .
 u=users:通販の担当者 | a=appconfig:AWS AppConfig／送料の設定 | g=appconfig:AWS AppConfig／エージェント | e=ecs:Amazon ECS／カートのアプリ
 . | . | w=cloudwatch:CloudWatch アラーム／注文の失敗率 | .
 [region 東京リージョン] v a g e w [box ECS タスク] g e
 u>a 1; a>v 2; a>g 3 20% ずつ; g>e 4; e>w 5; w>a 6 ロールバック''', steps=['担当者が、送料の設定の新しいバージョンを、AppConfig に登録します。', 'デプロイを開始すると、バリデーターが値を検証します。上限を超える 5,000 円は、ここで止まります。', '20 分かけて、カートの ECS タスクの 20% ずつに、新しい設定を反映します。', 'サイドカーの AppConfig エージェントが設定を取得し、アプリは localhost から読み取ります。', 'アプリが、注文の成功と失敗の数を、CloudWatch のメトリクスに送ります。', 'アラームが発生すると、AppConfig が、すべてのタスクを前の設定に戻します。'], d='''し エージェントは、既定で 45 秒ごとに新しい設定を確認し、ローカルにキャッシュします。設定が変わっても、タスクの再起動は不要です。
し アラームは、AppConfig の環境に 5 個まで登録できます。AppConfig がアラームの状態を読み取るための IAM ロールも、一緒に設定します。
ほ CodeDeploy のカナリアデプロイは、新しいコードに送るリクエストの割合を変えます。AppConfig は、新しい設定を使う実行環境の割合を変えます。
試 「Lambda 関数から、設定を低いレイテンシーで取得する」→ AppConfig エージェントの Lambda 拡張機能です。
注 反映の途中は、古い送料と新しい送料が混在します。注文の確定では、画面に表示した送料を使って計算します。'''),
 code=dict(title='|バリデーターとデプロイ戦略|を、テンプレートで定義する', sec='AWS CloudFormation ・ AppConfig', cap='送料を 0〜2,000 円に限定し、20 分かけて反映する AppConfig のテンプレート', lang='yaml', src='''ShippingProfile:
  Type: AWS::AppConfig::ConfigurationProfile
  Properties:
    ApplicationId: !Ref ShopApp
    Name: shipping
    LocationUri: hosted
    Validators:
      - Type: JSON_SCHEMA
        Content: |
          { "type": "object", "required": ["fee"],
            "properties": { "fee": { "type": "integer",
              "minimum": 0, "maximum": 2000 } } }
Rollout:
  Type: AWS::AppConfig::DeploymentStrategy
  Properties:
    Name: linear-20pct-20min
    DeploymentDurationInMinutes: 20
    GrowthFactor: 20
    FinalBakeTimeInMinutes: 10
    ReplicateTo: NONE''', marks=[(12, 'maximum', '2,000 円を超える設定は、デプロイを開始できません。'), (18, 'GrowthFactor', '4 分ごとに 20% ずつ増やし、20 分で 100% にします。'), (19, 'FinalBakeTime', '100% の後も 10 分間アラームを監視し、発生すると前の設定に戻します。')], d='''し `LocationUri: hosted` は、設定を AppConfig の中に保存する指定です。S3・Parameter Store・Secrets Manager にある値も指定できます。
し 割合の増やし方（GrowthType）は、同じ割合で増やす LINEAR と、後になるほど大きく増やす EXPONENTIAL から選びます。
ほ 定義済みの `AppConfig.Canary10Percent20Minutes` は、最初に 10% の実行環境に反映します。独自の戦略を定義しなくても使えます。
試 「誤った設定を、全体に反映する前に見つける」→ バリデーターと、段階的なデプロイ戦略の組み合わせです。
注 定義済みの `AppConfig.AllAtOnce` は、すべての実行環境にすぐに反映します。本番の設定の変更には使いません。'''),
 table=dict(title='設定管理のサービスを、|管理する対象|で選ぶ', cols=['サービス', '管理する対象', '使う場面'], rows=[('CloudFormation・CDK', 'AWS のリソース', 'VPC や DB を、コードで作成・変更する'), ('AWS AppConfig', 'アプリの設定・機能フラグ', '再デプロイせずに、設定を変更する'), ('AWS Systems Manager', 'サーバーの OS の設定', 'State Manager で、決めた状態に保つ'), ('AWS Config', 'リソースの設定の履歴', '変更を記録し、ルールで評価する'), ('AWS OpsWorks（終了）', 'Chef・Puppet でのサーバー設定', 'Systems Manager に移行する')], hi=1, d='''し State Manager は、SSM ドキュメントと対象のサーバーを関連付け、スケジュールに従って設定を適用します。オンプレミスのサーバーも対象にできます。
し AWS Config のルールは、設定が基準に合うかを評価します。設定の修正には、Systems Manager の Automation を使う修復アクションを追加します。
ほ Run Command は、コマンドを 1 回実行する機能です。設定を保ち続けるなら、State Manager を選びます。
試 「セキュリティグループの設定が、いつ、どのように変わったかを監査で示す」→ AWS Config です。
注 AWS OpsWorks は、2024 年に提供を終了しました。試験ガイドには名前が残っていますが、新しい設計には使えません。'''),
 quiz=[('Amazon ECS のアプリの割引率を、1 日に何度も変更する。再デプロイはせず、範囲の外の値は反映の前に止め、エラーが増えたら自動で前の値に戻したい。運用の負担は最小にする。どうするか。', [('AWS AppConfig に割引率を保存し、バリデーター・デプロイ戦略・CloudWatch アラームを設定する', '値の検証、段階的な反映、アラームでのロールバックを、設定だけで実現できます。'), ('Parameter Store に割引率を保存し、アプリが 1 分ごとに取得する', '再デプロイは不要ですが、すぐに全体に反映され、アラームで自動で戻す機能もありません。'), ('タスク定義の環境変数に割引率を保存し、CodeDeploy のカナリアデプロイで更新する', 'アラームで戻せますが、割引率を変更するたびに再デプロイが必要です。'), ('Amazon S3 に設定ファイルを保存し、変更のイベントで ECS のタスクを入れ替える', 'タスクの入れ替えが必要で、値の検証と段階的な反映も、自分で作成します。')], '設定だけを、検証してから段階的に反映するなら、AWS AppConfig です。'), ('AWS OpsWorks で、EC2 に Chef のレシピを適用していた。提供の終了の後も、既存のレシピを使い、スケジュールに従って設定を適用したい。管理用のサーバーは運用したくない。どうするか。', [('Systems Manager の State Manager で、AWS-ApplyChefRecipes の関連付けを作成する', '既存のレシピを、管理用のサーバーなしで、スケジュールに従って適用できます。'), ('EC2 に Chef のサーバーを構築し、各インスタンスを登録する', 'レシピは使えますが、管理用のサーバーの運用が必要です。'), ('AWS Config のルールで、各インスタンスの設定を評価する', '基準に合うかを評価する機能で、レシピは実行しません。'), ('AWS AppConfig で、レシピを段階的にデプロイする', 'アプリの設定を配信するサービスです。レシピは実行しません。')], 'サーバーの OS の設定を保つのは State Manager、アプリの設定を配信するのは AppConfig です。')]),

dict(skill='2.1.4',
 t='|CDK と Service Catalog|で、標準の環境を製品として配布する',
 wrong='標準を文書で配布する',
 right='標準を製品として配布する',
 need='社内の標準を満たす環境を、28 の開発チームが、申請なしで作成できるようにしたい',
 cmp='''
 u=users:28 の開発チーム | s+=servicecatalog:AWS Service Catalog／標準の製品 | r=rds:Amazon RDS／チームの DB
 d-=doc:標準の文書／84 ページ | q-=users:基盤チーム／申請の確認 & k+=cdk:AWS CDK／標準のコンストラクト | .
 [cloud] s r
 - u>d; d>q 申請; q>r bad 9 日
 + k>s 登録; u>s 選択; s>r 12 分''',
 prob='標準は 84 ページの文書で、環境の申請から作成まで 9 日かかった。作成した環境のうち、標準に適合していたのは 31% だった',
 key='「承認済みの構成だけを、利用者が自分で作成する」→ AWS Service Catalog の製品と、起動制約',
 kw=('テンプレートを書くチームに、標準の構成を再利用させたい', 'CloudFormation モジュール', 'レジストリに登録し、リソースのように書く'),
 d='''場 送料の設定は、再デプロイせずに変更できるようになりました。最後の課題は、28 の開発チームが使う環境の作成です。
場 暗号化・バックアップ・マルチ AZ の標準は、文書にあります。開発チームが読んで申請し、基盤チームが 1 件ずつ確認していました。
し Service Catalog は、テンプレートを製品として登録し、ポートフォリオにまとめて公開します。別のアカウントや OU にも共有できます。
し 起動制約で指定した IAM ロールの権限で、製品のスタックが作成されます。開発チームに、RDS などを作成する権限は不要です。
ほ CDK のコンストラクトだけを配布する方法は、CDK のコードを書くチームに向きます。画面で選んで作成する機能はありません。
試 「選べるインスタンスクラスを、承認した種類だけに限定する」→ テンプレート制約です。
注 Service Catalog で防げるのは、標準と違う構成での作成です。作成した後の変更は、ドリフト検出や AWS Config で見つけます。''',
 fig=dict(title='|標準の DB の製品|を公開し、開発チームが 12 分で作成する', g='''
 g=git:Git リポジトリ／コンストラクト | b=codebuild:AWS CodeBuild／テストと合成 | s=servicecatalog:AWS Service Catalog／標準の製品 | .
 u=users:開発チーム | . | p=servicecatalog:AWS Service Catalog／共有された製品 | r=role:IAM ロール／起動制約のロール
 . | d=rds:Amazon RDS／暗号化した DB | . | c=cfn:AWS CloudFormation／製品のスタック
 [acct ツールアカウント] b s [acct 開発チームのアカウント] p r c d
 g>b 1; b>s 2; s>p 3 共有; u>p 4 起動; p>r 5; r>c; c>d 6''', steps=['CDK のコンストラクトを変更すると、CodeBuild が単体テストを実行します。', 'CodeBuild が、CDK のコードからテンプレートを合成し、製品の新しいバージョンに登録します。', 'ポートフォリオを、AWS Organizations の OU に共有します。', '開発チームが、共有された製品を選び、パラメータを入力して起動します。', 'Service Catalog が、起動制約の IAM ロールを引き受け、スタックを作成します。', 'CloudFormation が、標準の設定の DB を作成します。12 分で使えるようになります。'], d='''し CDK の assertions モジュールを使うと、合成したテンプレートで暗号化が有効かを、デプロイの前に単体テストで確認できます。
し 製品のバージョンは、並べて公開できます。古いバージョンは、非推奨か無効にすると、新しい起動に使われなくなります。
ほ StackSets は、管理者が全アカウントに同じ構成を配布します。Service Catalog は、利用者が必要なときに、選んで作成します。
試 「製品で作成したリソースに、決めたタグを必ず付ける」→ TagOption を、ポートフォリオか製品に関連付けます。
注 起動制約のロールは、製品を起動するすべてのアカウントに必要です。同じ名前のロールを、StackSets で配布しておきます。'''),
 code=dict(title='|CDK のコンストラクト|で標準の DB を定義し、製品に登録する', sec='AWS CDK（TypeScript） ・ Service Catalog', cap='暗号化とマルチ AZ を組み込んだ DB を定義し、Service Catalog の製品にするコード', lang='typescript', src='''export class StandardDb extends Construct {
  constructor(scope: Construct, id: string, vpc: IVpc) {
    super(scope, id);
    new DatabaseInstance(this, "Db", {
      vpc, engine: DatabaseInstanceEngine.POSTGRES,
      storageEncrypted: true, multiAz: true,
      backupRetention: Duration.days(35),
    });
  }
}
// StandardDbStack は、StandardDb を含む ProductStack（省略）
const product = new CloudFormationProduct(this, "Product", {
  productName: "standard-db", owner: "platform-team",
  productVersions: [{
    productVersionName: "v3",
    cloudFormationTemplate: CloudFormationTemplate.fromProductStack(
      new StandardDbStack(this, "StandardDbStack")),
  }],
});
portfolio.addProduct(product);
portfolio.setLocalLaunchRoleName(product, "SCLaunchDb");''', marks=[(6, 'storageEncrypted', '暗号化とマルチ AZ を、コンストラクトの中で固定します。'), (16, 'fromProductStack', 'CDK のスタックから合成したテンプレートを、製品のバージョンにします。'), (21, 'setLocalLaunchRoleName', '起動制約です。各アカウントの、同じ名前のロールで作成します。')], d='''し コンストラクトには 3 つのレベルがあります。L1 は CloudFormation のリソースと 1 対 1、L2 は既定値とメソッドを持ち、L3 は複数のリソースをまとめます。
し DatabaseInstance（L2）は、DeletionPolicy と UpdateReplacePolicy の両方に、既定でスナップショットの作成を設定します。
ほ コンストラクトは、npm や PyPI のパッケージとして、CodeArtifact で配布できます。チームは、バージョンを指定して更新します。
試 「すべてのリソースに、暗号化の有無のチェックを追加する」→ CDK の Aspects で、スタックの全リソースを合成のときに検証します。
注 コンストラクトを変更しても、作成済みのリソースには反映されません。チームが新しいバージョンに更新し、デプロイする必要があります。'''),
 table=dict(title='標準の構成を配布する方法を、|使う人|で選ぶ', cols=['方法', '使う人', '特徴'], rows=[('Service Catalog の製品', '画面で選ぶ開発チーム', '起動制約で、権限を渡さずに作成'), ('CDK のコンストラクト', 'CDK のコードを書くチーム', 'パッケージとして、バージョンを管理'), ('CloudFormation モジュール', 'テンプレートを書くチーム', 'レジストリに登録し、名前で参照'), ('ネストされたスタック', 'テンプレートを書くチーム', 'S3 のテンプレートを、URL で参照'), ('CloudFormation Hooks', 'すべての利用者', '標準に合わない作成を拒否')], hi=0, d='''し モジュールの名前は `Minato::RDS::Standard::MODULE` のような 4 つの部分です。使うアカウントとリージョンごとに、レジストリに登録します。
し ネストされたスタックは、親のスタックから、ほかのテンプレートを 1 つのリソース（`AWS::CloudFormation::Stack`）として作成します。
ほ モジュールは、処理のときに元のリソースに展開され、1 つのスタックに入ります。ネストされたスタックは、別のスタックとして作成されます。
試 「作成の方法に関係なく、標準に合わないリソースの作成を止める」→ CloudFormation Hooks か SCP です。
注 AMI の ID など、環境ごとに違う値は、標準の構成に固定しません。パラメータか Parameter Store から渡します。'''),
 quiz=[('開発者が、承認済みの構成の Amazon RDS だけを、自分で作成できるようにしたい。開発者の IAM ロールには、RDS を作成する権限を付けない。どうするか。', [('構成を Service Catalog の製品にし、起動制約で作成用の IAM ロールを指定する', '製品のスタックは、起動制約のロールの権限で作成されます。開発者に RDS の権限は不要です。'), ('構成を Service Catalog の製品にし、テンプレート制約で選べる値を限定する', 'パラメータの値は限定できますが、開発者に RDS を作成する権限が必要です。'), ('構成を CloudFormation モジュールにし、開発者のテンプレートから参照させる', '構成は再利用できますが、開発者に RDS を作成する権限が必要です。'), ('アクセス許可の境界で、開発者のロールの権限を RDS の作成だけに制限する', '開発者が RDS を直接作成できるので、承認済みの構成だけに限定できません。')], '権限を渡さずに承認済みの構成を作成させるなら、Service Catalog の起動制約です。'), ('Service Catalog の製品を、組織のほかのアカウントに共有した。起動制約には、ローカルのロール名を指定している。共有先で製品を起動すると、ロールのエラーで失敗する。原因はどれか。', [('共有先のアカウントに、起動制約で指定した名前の IAM ロールがない', 'ローカルのロール名を指定すると、製品を起動するアカウントのロールが使われます。StackSets で配布します。'), ('共有先の開発者に、製品のリソースを作成する権限がない', '起動制約がある製品は、起動用のロールの権限で作成されます。開発者の権限は不要です。'), ('ポートフォリオを、OU ではなくアカウント ID で共有した', '共有の方法が違っても、起動に使うロールは変わりません。'), ('製品に、テンプレート制約を設定していない', '選べるパラメータの値を限定する設定で、ロールには影響しません。')], '起動制約のロールは、製品を起動するすべてのアカウントに用意します。')])]
SERVICES = [('cfn', 'AWS CloudFormation', 'テンプレートから、リソースを作成・更新する'),
 ('cfn', 'CloudFormation StackSets', '複数のアカウントとリージョンに、スタックを作成する'),
 ('cdk', 'AWS CDK', 'プログラミング言語で構成を定義し、テンプレートに合成する'),
 ('sam', 'AWS SAM', 'サーバーレスのアプリを、短いテンプレートで定義する'),
 ('appconfig', 'AWS AppConfig', 'アプリの設定を検証し、段階的に反映する'),
 ('ssm', 'AWS Systems Manager', 'State Manager で、サーバーの OS の設定を保つ'),
 ('config', 'AWS Config', 'リソースの設定の変更を記録し、ルールで評価する'),
 ('servicecatalog', 'AWS Service Catalog', '承認済みの構成を、製品として開発チームに公開する')]
SOURCES = ['https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html|CloudFormation：IaC ジェネレーター',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-creationpolicy.html|CloudFormation：CreationPolicy 属性',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-custom-resources-lambda.html|CloudFormation：Lambda 関数を使うカスタムリソース',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html|CloudFormation：スタックポリシー',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-updatereplacepolicy.html|CloudFormation：UpdateReplacePolicy 属性',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html|StackSets：自動デプロイ',
 'https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-deployment-strategy.html|AppConfig：デプロイ戦略',
 'https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints-launch.html|Service Catalog：起動制約',
 'https://docs.aws.amazon.com/infrastructure-composer/latest/dg/infrastructure-composer-end-of-support.html|Infrastructure Composer：サポートの終了']
