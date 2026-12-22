# -*- coding: utf-8 -*-
"""DOP-C02 分野1 その1（タスク 1.1：CI/CD パイプラインの実装）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-1a', task='1.1', title='CI/CD パイプライン', part_title='分野1 その1', task_ja='CI/CD パイプラインを実装する',
 hero=('変更を小さくし、', '毎日公開する'), hero_sub='AWS CodePipeline・AWS CodeBuild・AWS CodeConnections・AWS CodeArtifact・Amazon ECR・AWS Secrets Manager・AWS CodeDeploy',
 intro='みなと商店グループの公開基盤チームは、34 のアプリの公開を受け持ちます。いまは枝の統合だけで 1 週間かかります。このデッキでは、枝の運用、リポジトリの保護、公開の始まり方、ビルド、シークレット、アカウントをまたぐ流れ、デプロイの選び方を、順に直します。',
 how_title='パイプラインは、|入口・工程・出口|に分けて設計する',
 how=[('1. 入口', 'blue', 'git:変更|小さく -> codepipeline:トリガー|枝とパス', ['main に、毎日小さく統合します。', '枝とファイルのパスで、始まりを絞ります。', '承認のない変更は、main に入りません。']),
      ('2. 工程', 'purple', 'codebuild:ビルド|1 回だけ -> ecr:成果物|変えない', ['ビルドの手順は、buildspec に書きます。', 'シークレットは、実行のときに読みます。', '成果物は、作った後に変えません。']),
      ('3. 出口', 'green', 'iam:ロール|アカウントごと -> codedeploy:切り替え|少しずつ', ['環境ごとに、アカウントを分けます。', '対象のロールを引き受けて公開します。', '切り替え方は、戻す速さと費用で選びます。'])],
 how_note='この試験では、「何が始まりか」「誰の権限か」「どう戻すか」の 3 つを問題文から読み取ると、選択肢を絞れます。CodePipeline は全体の流れ、CodeBuild はビルドとテスト、CodeDeploy は配布と切り替えを受け持ちます。',
 goal='1 つの変更が、42 分で本番に届く', back='7 の間違いを直した構成',
 zones=[('開発アカウント', 'blue', 1, ['①git:main に統合|毎日・小さく', '②ecr:リポジトリ|承認・上書き禁止', '③codeconnections:トリガー|枝とパス']),
        ('ツールアカウント', 'purple', 1, ['④codebuild:ビルド|キャッシュ・並列', '⑤secrets:シークレット|実行のときに読む', '⑥codepipeline:流れ|ロールを引き受け']),
        ('本番アカウント', 'green', 1, ['⑦codedeploy:切り替え|少しずつ', '⑦ecs:アプリ|新旧を並べる', '⑦cloudwatch:アラーム|自動で戻す'])],
 links=['a>d', 'c>f', 'f>g'],
 goal_note='みなと商店グループのパイプラインの完成図です。左から、開発、ツール、本番のアカウントです。番号は、このあとのケースの番号と同じです。',
 closing=('小さく入れて、', '同じ形で出す'),
 rules=[('統合を先に、公開を後に', '毎日 main に統合すると、公開の失敗の原因が小さくなる'), ('入口で絞り、途中で変えない', '枝とパスで始まりを決め、成果物は 1 回だけ作る'), ('権限は、対象のアカウントが決める', 'ツールアカウントは、ロールを引き受けるだけにする')],
 next='次は「分野1 その2・自動テスト」（タスク 1.2）',
 terms={'トランクベース開発': '全員が 1 本の main に、毎日小さく統合する進め方', 'SDLC': 'ソフトウェア開発ライフサイクル。計画・実装・テスト・公開・運用の流れ', '継続的インテグレーション': '変更のたびに main に統合し、ビルドとテストを自動で行うこと', '継続的デリバリー': 'いつでも本番に出せる状態を保つこと。最後に人の承認が入ることがある', '継続的デプロイ': 'テストに合格した変更を、承認なしで本番に出すこと', '機能フラグ': '公開した後に、機能を設定で有効・無効にするしくみ', 'モノレポ': '複数のアプリを、1 つのリポジトリに置くやり方', '成果物': 'ビルドで作られたもの。コンテナのイメージや ZIP など', 'buildspec': 'CodeBuild の手順を書くファイル', 'ダイジェスト': 'イメージの中身から計算した値。中身が変わると値も変わる'})
CASES = [
dict(skill='1.1.K1', wrong='機能ごとの枝を 1 か月育てる', right='main に毎日小さく統合する',
 need='統合の作業をなくし、変更を 1 日以内に本番へ出せるようにしたい',
 L=[('users', '開発者 40 人', ''), ('git', '長い枝 23 本', '平均 34 日'), ('ci-warn', '統合の週', '衝突 310 か所')], Lc=['統合に 5 日', '公開は月に 1 回'],
 R=[('git', '① 短い枝', '1 日以内'), ('codebuild', '自動テスト', '毎回'), ('ci-check', 'main', 'いつでも出せる')], Rc=['衝突は 1 日 1 か所', '未完成は機能フラグで隠す'],
 prob='23 本の枝を月末にまとめて統合し、310 か所の衝突を直すのに 5 日かかった',
 key='「統合の衝突を減らす・公開を速く」→ トランクベース開発 ＋ 小さな変更 ＋ 機能フラグ',
 kw=('長い枝の統合に時間がかかる', 'トランクベース開発', '未完成の機能は、枝ではなく機能フラグで隠す'),
 story='公開基盤チームが最初に見たのは、道具ではなく進め方でした。通販アプリの開発者は、機能ごとの枝を平均 34 日育て、月末にまとめて統合します。統合の週は、だれも新しい機能を作れません。',
 fig=dict(title='|1 日以内の枝|を、テストしてから main に入れる',
  groups=[('n', '開発の流れ', 1, 0, 2, 2), ('acct', '本番アカウント', 4, 0, 4, 2)],
  nodes=dict(u=('users', '開発者', '小さく分ける', 0, 1), br=('git', '短い枝', '1 日以内', 1, 1), pr=('ci-chat', 'プルリクエスト', '200 行まで', 2, 1), t=('codebuild', '自動テスト', '10 分以内', 2, 0), m=('git', 'main', 'いつでも出せる', 3, 1), f=('appconfig', '機能フラグ', '公開前は無効', 4, 0), p=('ecs', '本番', '毎日公開', 4, 1), w=('cloudwatch', '監視', '結果を計画へ', 4, 2)),
  edges=[('u', 'br', 1, ''), ('br', 'pr', 2, ''), ('t', 'pr', None, ''), ('pr', 'm', 3, ''), ('m', 'p', 4, ''), ('f', 'p', None, ''), ('p', 'w', 5, '')],
  steps=['作業を、1 日で終わる大きさに分けます。', 'プルリクエストのたびに、ビルドとテストを動かします。', '合格して承認された変更だけを、main に入れます。', 'main は、いつでも本番に出せる状態です。未完成の機能は、機能フラグで無効にして公開します。', '本番の数字を見て、次の作業を決めます。']),
 code=dict(title='未完成の機能を、|機能フラグ|で隠す', sec='AWS AppConfig ・ 機能フラグの設定', cap='新しい決済の画面を、社内と 5% の会員だけに見せるもの', lang='json',
  src='''{
  "version": "1",
  "flags": { "newCheckout": { "name": "新しい決済の画面" } },
  "values": {
    "newCheckout": {
      "_variants": [
        { "name": "staff",
          "enabled": true,
          "rule": "(eq $group \\"staff\\")" },
        { "name": "beta",
          "enabled": true,
          "rule": "(split pct::5 by::$userId)" },
        { "name": "default",
          "enabled": false }
      ]
    }
  }
}''', marks=[(9, 'staff', '社内の人には、最初から見せます。'), (12, 'split', '会員の 5% だけに見せます。同じ人には、いつも同じ結果です。'), (14, 'false', 'それ以外には見せません。コードは本番に入っています。')]),
 table=dict(title='開発の進め方は、|公開の間隔|で選ぶ', cols=['進め方', '特徴', '向く場面'], rows=[('ウォーターフォール', '段階を順に終わらせる', '要件が固定で、変更が少ない'), ('アジャイル', '短い期間で作り、直す', '要件が変わる'), ('DevOps', '作る人と動かす人が一緒に自動化', '毎日の公開と運用'), ('トランクベース', 'main に毎日統合', '継続的デリバリー'), ('Gitflow', 'develop・release の枝を使う', '複数の版を同時に保守する')], hi=3),
 quiz=[('開発者 40 人が、機能ごとの枝を 1 か月使っている。月末の統合で衝突が多く、公開が遅れる。未完成の機能を利用者に見せずに、毎日公開したい。どうするか。',
  [('main に毎日小さく統合し、未完成の機能は AWS AppConfig の機能フラグで無効にする', '衝突が小さくなり、公開と機能の提供を分けられます。'), ('枝の数を増やし、1 人 1 本にする', '統合の衝突が、さらに増えます。'), ('統合の担当者を増やす', '衝突の量は変わりません。'), ('CodeBuild の計算の種類を大きくする', 'ビルドは速くなりますが、統合の問題は残ります。')]),
  ('継続的デリバリーと継続的デプロイの違いを、正しく説明しているものはどれか。',
  [('どちらも本番に出せる状態まで自動で進めるが、継続的デリバリーは、本番への公開に人の承認が入ることがある', '違いは、最後の公開を人が決めるかどうかです。'), ('継続的デリバリーは、テストを行わない', 'どちらも、自動テストが前提です。'), ('継続的デプロイは、月に 1 回だけ公開する', '合格した変更を、そのたびに公開します。'), ('継続的デプロイは、手作業のデプロイを指す', '承認なしで、自動で公開することです。')])]),

dict(skill='1.1.1', wrong='だれでも直接書き換えられる', right='承認と上書き禁止で守る',
 need='コード・イメージ・部品のどれも、確かめたものだけを使い、後から変わらないようにしたい',
 L=[('users', '開発者', ''), ('git', 'main', '直接 push'), ('ecr', 'latest を上書き', '')], Lc=['だれの変更か追えない', '昨日と違うイメージ'],
 R=[('users', '承認 2 人', ''), ('git', '② 守られた main', ''), ('ecr', '② 上書き禁止', 'タグは 1 回だけ')], Rc=['変更に必ず承認', '同じタグは同じ中身'],
 prob='latest のタグが上書きされ、障害の後に前の版へ戻しても、同じ障害が続いた',
 key='「直接の変更と上書きを防ぐ」→ 承認ルール ＋ ECR のタグのイミュータビリティ',
 kw=('同じタグの中身が変わるのを防ぐ', 'ECR のタグのイミュータビリティ', '古いイメージはライフサイクルポリシーで消す'),
 story='main に毎日統合するようになりました。次は、置き場の守りです。main には、だれでも直接 push できます。イメージのタグは latest だけで、毎日上書きされます。障害の夜、前の版に戻したつもりが、中身は同じ壊れた版でした。',
 fig=dict(title='コード・部品・イメージの|3 つの置き場|を守る',
  groups=[('acct', '開発アカウント', 1, 0, 3, 2)],
  nodes=dict(u=('users', '開発者', '', 0, 1), g=('codecommit', 'コード', 'main は承認が必要', 1, 1), ap=('ci-check', '承認ルール', '2 人', 1, 0), b=('codebuild', 'ビルド', '', 2, 1), ca=('codeartifact', '部品', '社内と公開の npm', 2, 0), ec=('ecr', 'イメージ', '上書き禁止', 3, 1), lc=('ci-loop', 'ライフサイクル', '古い版を消す', 3, 2), sc=('inspector', 'スキャン', '脆弱性', 3, 0), pr=('ecs', '本番', 'ダイジェストで指定', 4, 1)),
  edges=[('u', 'g', 1, ''), ('ap', 'g', None, ''), ('g', 'b', 2, ''), ('ca', 'b', None, ''), ('b', 'ec', 3, ''), ('ec', 'lc', 4, ''), ('ec', 'sc', None, ''), ('ec', 'pr', 5, '')],
  steps=['main への直接の push を禁止し、プルリクエストだけを受け付けます。', '承認のある変更だけをビルドします。部品は CodeArtifact から取ります。', 'イメージのタグは、コミットの番号です。同じタグでは、もう置けません。', '使わない古いイメージは、ライフサイクルポリシーで消します。', '本番は、中身で決まるダイジェストを指定して動かします。']),
 code=dict(title='main を|直接変えられない|ようにする', sec='AWS IAM ・ CodeCommit のポリシー', cap='開発者のロールに、main への直接の push と統合を禁じるもの', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Deny",
    "Action": [
      "codecommit:GitPush",
      "codecommit:PutFile",
      "codecommit:DeleteBranch",
      "codecommit:MergeBranchesByFastForward"
    ],
    "Resource": "arn:aws:codecommit:*:*:shop-*",
    "Condition": {
      "StringEqualsIfExists": {
        "codecommit:References": ["refs/heads/main"]
      },
      "Null": { "codecommit:References": "false" }
    }
  }]
}''', marks=[(6, 'GitPush', 'main への直接の push を断ります。'), (14, 'refs/heads/main', '対象は main だけです。ほかの枝には push できます。'), (16, 'Null', '枝の情報がある要求だけに当てます。clone などは止めません。')]),
 table=dict(title='置き場ごとに、|守る設定|が違う', cols=['置き場', '入れるもの', '守る設定'], rows=[('CodeCommit・GitHub', 'コード', '承認ルール・枝の保護'), ('CodeArtifact', 'npm・PyPI・Maven の部品', 'パッケージの出どころの制御'), ('ECR', 'コンテナのイメージ', 'タグの上書き禁止・スキャン・ライフサイクル'), ('S3', 'ZIP・テンプレート', 'バージョニング・オブジェクトロック')], hi=2),
 quiz=[('ECR のイメージのタグが上書きされ、前の版に戻せなかった。同じタグの中身が変わらないようにし、古いイメージの費用も抑えたい。どうするか。',
  [('リポジトリでタグのイミュータビリティを有効にし、ライフサイクルポリシーで古いイメージを消す', '上書きができなくなり、保管の数も自動で保てます。'), ('毎回 latest で push し、夜に手で写しを取る', '上書きは続きます。'), ('リポジトリを毎週作り直す', '前の版が失われます。'), ('ECR のスキャンを有効にする', '脆弱性を調べるもので、上書きは防ぎません。')]),
  ('このポリシーを付けた開発者が、feature/cart の枝に push した。結果はどうなるか。',
  [('push できる', '拒否の条件は refs/heads/main だけです。ほかに許可があれば、push できます。'), ('すべての push が拒否される', '条件に合うのは、main への操作だけです。'), ('clone もできなくなる', '枝の情報がない要求には、この拒否は当たりません。'), ('push できるが、枝が自動で消える', 'このポリシーに、枝を消す働きはありません。')], '"Effect": "Deny", "Action": ["codecommit:GitPush"], "Condition": {\n  "StringEqualsIfExists": {"codecommit:References": ["refs/heads/main"]},\n  "Null": {"codecommit:References": "false"} }')]),

dict(skill='1.1.2', wrong='どの変更でも全部を公開する', right='枝とパスで始まりを絞る',
 need='1 つのリポジトリの 6 つのアプリを、変わったものだけ公開したい',
 L=[('git', 'モノレポ', '6 アプリ'), ('codepipeline', '6 本が全部動く', ''), ('ci-warn', '待ち 3 時間', '')], Lc=['文書の修正でも公開', '関係のない障害'],
 R=[('git', 'cart/ の変更', ''), ('codeconnections', '③ トリガー', '枝とパス'), ('codepipeline', 'カートだけ', '')], Rc=['変わったアプリだけ', '1 本 18 分'],
 prob='README の 1 行の修正で 6 本のパイプラインが動き、急ぎの修正が 3 時間待たされた',
 key='「モノレポで、変わったアプリだけ公開」→ CodePipeline V2 のトリガー（枝とパスのフィルター）',
 kw=('特定の枝やフォルダの変更だけで始めたい', 'CodePipeline V2 のトリガーのフィルター', '除外は、含めるより優先される'),
 story='置き場は守られました。次は、変更と公開のつなぎ方です。通販アプリは、カートや検索など 6 つのアプリを 1 つのリポジトリに置いています。どこを変えても 6 本のパイプラインが動き、順番待ちが続きます。',
 fig=dict(title='|変わった場所|で、動かすパイプラインを決める',
  groups=[('acct', 'ツールアカウント', 1, 0, 3, 2)],
  nodes=dict(g=('git', 'モノレポ', 'cart・search ほか', 0, 1), cn=('codeconnections', '接続', '鍵を置かない', 1, 1), tc=('codepipeline', 'カート', 'cart/**', 2, 0), ts=('codepipeline', '検索', 'search/**', 2, 1), no=('ci-doc', '文書だけ', '始めない', 2, 2), b=('codebuild', 'ビルド', '同じ成果物', 3, 0), q=('sqs', '順番', 'QUEUED', 3, 1), st=('ecs', '検証', 'main', 4, 0), pd=('ecs', '本番', 'タグ v*', 4, 1)),
  edges=[('g', 'cn', 1, ''), ('cn', 'tc', 2, ''), ('cn', 'ts', None, 'dash'), ('cn', 'no', None, 'dash'), ('tc', 'b', 3, ''), ('b', 'q', 4, ''), ('b', 'st', None, ''), ('q', 'pd', 5, '')],
  steps=['CodeConnections が、変更の知らせを受けます。', '枝とファイルのパスを見て、カートのパイプラインだけを始めます。', 'ビルドは 1 回だけです。環境の違いは、設定の値で渡します。', '実行のモードを QUEUED にし、来た順に 1 つずつ進めます。', '本番は、版のタグが付いたコミットだけで始めます。']),
 code=dict(title='|枝とパス|で、始まりを絞る', sec='AWS CloudFormation ・ パイプラインの抜粋', cap='カートのフォルダが main で変わったときだけ始めるもの', lang='yaml',
  src='''CartPipeline:
  Type: AWS::CodePipeline::Pipeline
  Properties:
    PipelineType: V2
    ExecutionMode: QUEUED
    Triggers:
      - ProviderType: CodeStarSourceConnection
        GitConfiguration:
          SourceActionName: Source
          Push:
            - Branches:
                Includes: [ main ]
              FilePaths:
                Includes: [ "cart/**", "common/**" ]
                Excludes: [ "**/*.md" ]
    Variables:
      - Name: DEPLOY_ENV
        DefaultValue: staging''', marks=[(5, 'QUEUED', '前の実行を捨てずに、順番に進めます。'), (14, 'cart/**', 'カートと共通の部品が変わったときに始めます。'), (15, '*.md', '含める指定に合っていても、除外が優先されます。')]),
 table=dict(title='実行のモードは、|追い越し|の扱いで選ぶ', cols=['モード', '次の変更が来たとき', '向く場面'], rows=[('SUPERSEDED', '待っている古い実行を、新しいもので置き換える', '最新だけを出せばよい'), ('QUEUED', '来た順に、1 つずつ進める', 'すべての変更を順に確かめる'), ('PARALLEL', '同時に、別々に進める', '枝ごとの検証・互いに関係しない実行')], hi=1),
 quiz=[('1 つの GitHub リポジトリに 6 つのアプリがある。cart/ の変更で、カートのパイプラインだけを動かしたい。管理するコードは増やしたくない。どうするか。',
  [('CodePipeline の V2 のトリガーで、枝とファイルのパスのフィルターを設定する', 'パイプラインの設定だけで、変わった場所を見分けられます。'), ('Lambda で差分を調べ、パイプラインを始めるしくみを作る', '動きますが、管理するコードが増えます。'), ('1 分ごとに、リポジトリを調べる', '無駄な実行が増え、パスの判断もできません。'), ('6 つのアプリを、1 本のパイプラインで全部公開する', '関係のないアプリまで公開されます。')]),
  ('この設定で、main に cart/README.md だけを変更する push があった。どうなるか。',
  [('パイプラインは始まらない', '含める指定と除外の指定の両方に合うときは、除外が優先されます。'), ('カートのパイプラインが始まる', 'cart/** に合っていますが、*.md の除外が優先されます。'), ('承認を待つ状態で始まる', '承認は段階の設定で、トリガーとは別です。'), ('設定の誤りとして、失敗する', '両方の指定を書くことができます。')], 'Push:\n  - Branches: { Includes: [ main ] }\n    FilePaths: { Includes: [ "cart/**" ], Excludes: [ "**/*.md" ] }')]),

dict(skill='1.1.3', wrong='1 台のサーバーでビルドする', right='CodeBuild で並列にする',
 need='ビルドの待ちをなくし、サーバーの管理をやめ、1 回を 10 分以内にしたい',
 L=[('git', '変更 60 件／日', ''), ('ec2', 'Jenkins 1 台', '待ち 2 時間'), ('ci-warn', 'ディスク不足', '')], Lc=['週末は使わないのに課金', '前のビルドの残り'],
 R=[('git', '変更', ''), ('codebuild', '④ CodeBuild', '同時に 20'), ('ecr', '成果物', '')], Rc=['毎回きれいな環境', '38 分 → 9 分'],
 prob='ビルドのサーバーが 1 台で、昼は 2 時間待ち、前のビルドの残りのファイルでテストが失敗していた',
 key='「ビルドのサーバーを管理しない」→ CodeBuild ＋ キャッシュ ＋ バッチビルド',
 kw=('ビルドの待ちと、サーバーの管理をなくす', 'AWS CodeBuild', '速くするにはキャッシュと並列。VPC の中へは VPC の設定'),
 story='必要なパイプラインだけが動くようになりました。それでも、ビルドで詰まります。1 台の EC2 の Jenkins に、1 日 60 件の変更が集まります。前のビルドの残りがテストに混ざり、同じコードが通ったり落ちたりします。',
 fig=dict(title='毎回、|新しい環境|でビルドする',
  groups=[('acct', 'ツールアカウント', 1, 0, 3, 2), ('vpc', 'VPC', 4, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', '', 0, 1), bt=('codebuild', 'バッチ', '並列', 1, 1), b1=('codebuild', 'x86', '', 2, 0), b2=('codebuild', 'Graviton', '', 2, 1), b3=('codebuild', 'テスト', '4 つに分割', 2, 2), c=('s3', 'キャッシュ', '部品を再利用', 1, 2), e=('ecr', 'ECR', '2 種類を 1 つの名前に', 3, 1), r=('cloudwatch', 'ログ・報告', '', 3, 2), db=('rds', 'テストの DB', '非公開', 4, 2)),
  edges=[('p', 'bt', 1, ''), ('c', 'bt', None, ''), ('bt', 'b1', None, ''), ('bt', 'b2', 2, ''), ('bt', 'b3', None, ''), ('b2', 'e', 3, ''), ('b1', 'e', None, ''), ('b3', 'r', 4, ''), ('r', 'db', None, 'dash')],
  steps=['ビルドのたびに、新しいコンテナの環境を作ります。使った時間だけの料金です。', 'バッチビルドで、x86 と Graviton とテストを同時に進めます。', '2 種類のイメージを、1 つのマニフェストにまとめます。', 'テストは、VPC の設定を付けたプロジェクトで動かします。非公開のデータベースにも届きます。']),
 code=dict(title='ビルドを、|並列|に分ける', sec='AWS CodeBuild ・ buildspec.yml（バッチ）', cap='2 種類の CPU のイメージを同時に作り、最後にまとめるもの', lang='yaml',
  src='''version: 0.2
batch:
  fast-fail: true
  build-graph:
    - identifier: x86
      env: { type: LINUX_CONTAINER,
             compute-type: BUILD_GENERAL1_MEDIUM }
    - identifier: arm
      env: { type: ARM_CONTAINER,
             compute-type: BUILD_GENERAL1_MEDIUM }
    - identifier: manifest
      depend-on: [ x86, arm ]
      buildspec: manifest.yml
phases:
  build:
    commands:
      - docker build -t "$REPO:$TAG-$(uname -m)" .
      - docker push "$REPO:$TAG-$(uname -m)"
cache:
  paths: [ "/root/.npm/**/*" ]''', marks=[(3, 'fast-fail', '1 つが失敗したら、ほかも止めて費用を抑えます。'), (12, 'depend-on', '2 つの成功の後に、まとめる処理を始めます。'), (20, 'cache', 'ダウンロードした部品を、次のビルドで使います。')]),
 table=dict(title='CodeBuild の設定は、|困りごと|で選ぶ', cols=['困りごと', '設定'], rows=[('部品のダウンロードが遅い', 'S3 キャッシュ・ローカルキャッシュ'), ('Docker のレイヤーを毎回作る', 'Docker サーバー・Docker レイヤーキャッシュ'), ('起動の待ちをなくしたい', 'リザーブドキャパシティのフリート'), ('短い処理を速く始めたい', 'Lambda のコンピューティング'), ('非公開の DB につなぎたい', 'VPC の設定（サブネット・セキュリティグループ）'), ('失敗したビルドの中を見たい', 'サンドボックス・Session Manager')], hi=0),
 quiz=[('ビルド用の EC2 が 1 台で、待ちが長い。前のビルドの残りで、テストの結果も安定しない。サーバーの管理をなくし、同時に多くのビルドを動かしたい。どうするか。',
  [('AWS CodeBuild に移し、部品のダウンロードには S3 のキャッシュを使う', '毎回新しい環境で動き、数に合わせて同時に進みます。'), ('EC2 のインスタンスを大きくする', '1 台のままで、残りのファイルの問題も続きます。'), ('CodeDeploy エージェントを入れる', '配布のための道具で、ビルドは行いません。'), ('ビルドを夜だけにする', '変更の確認が、翌日になります。')]),
  ('CodeBuild のテストが、非公開サブネットの RDS への接続でタイムアウトする。ビルドのサービスロールには RDS の権限がある。原因はどれか。',
  [('プロジェクトに VPC の設定がなく、ビルドの環境が RDS のネットワークに届いていない', 'VPC・サブネット・セキュリティグループを設定し、RDS の側でも許可します。'), ('buildspec の version が 0.2 になっている', '0.2 は正しい値です。'), ('キャッシュが有効になっている', '部品の再利用の設定で、接続には関係しません。'), ('ロールに管理者の権限がない', 'タイムアウトはネットワークの問題です。権限の不足なら、拒否のエラーが出ます。')])]),

dict(skill='1.1.4', wrong='キーを環境変数に直接書く', right='参照だけを書き実行時に読む',
 need='ビルドの設定とログのどちらにも、シークレットの値が残らないようにしたい',
 L=[('codebuild', 'ビルドの設定', ''), ('ci-key', 'DB のパスワード', '平文'), ('users', '62 人が閲覧', '')], Lc=['設定の画面で見える', '変更に 34 か所の修正'],
 R=[('codebuild', 'buildspec', '名前だけ'), ('secrets', '⑤ Secrets Manager', '30 日で変更'), ('ci-check', 'ログは ***', '')], Rc=['値はどこにも書かない', '変更は 1 か所'],
 prob='CodeBuild の平文の環境変数に DB のパスワードがあり、設定を見られる 62 人が読める状態だった',
 key='「ビルドで使うパスワードの保護」→ buildspec の env.secrets-manager・parameter-store',
 kw=('ビルドの設定に、パスワードの値を残さない', 'buildspec の secrets-manager', '自動の変更が要れば Secrets Manager、設定の値は Parameter Store'),
 story='ビルドは 9 分になりました。移すときに、設定を 1 つずつ見直しました。すると、データベースのパスワードと外部のサービスのキーが、環境変数に平文で書かれていました。同じ値は、34 のプロジェクトにあります。',
 fig=dict(title='|名前だけ|を書き、動くときに値を読む',
  groups=[('acct', 'ツールアカウント', 0, 0, 3, 2), ('acct', '本番アカウント', 4, 0, 4, 2)],
  nodes=dict(s=('ci-code', 'buildspec', '名前だけ', 0, 1), b=('codebuild', 'CodeBuild', 'サービスロール', 1, 1), sm=('secrets', 'Secrets Manager', 'パスワード', 2, 0), ps=('ssm', 'Parameter Store', '設定の値', 2, 2), k=('kms', 'KMS キー', '復号の許可', 3, 0), r=('lambda', 'ローテーション', '30 日ごと', 3, 1), l=('logs', 'ログ', '値は ***', 1, 2), t=('ecs', '本番のタスク', '自分で読む', 4, 1), ps2=('secrets', '本番の値', 'ビルドは読めない', 4, 0)),
  edges=[('s', 'b', 1, ''), ('b', 'sm', 2, ''), ('b', 'ps', None, ''), ('sm', 'k', None, ''), ('r', 'sm', 3, ''), ('b', 'l', 4, ''), ('ps2', 't', 5, '')],
  steps=['buildspec には、シークレットの名前だけを書きます。', 'サービスロールの権限で、始まるときに値を読みます。KMS の復号の許可も要ります。', 'パスワードは、自動で変わります。次のビルドは、新しい値を読みます。', 'ログに出た値は、*** に置き換わります。', '本番のパスワードは、本番のタスクが自分で読みます。ビルドには渡しません。']),
 code=dict(title='シークレットを、|実行のとき|に読む', sec='AWS CodeBuild ・ buildspec.yml', cap='テスト用の DB のパスワードと設定の値を、名前で参照するもの', lang='yaml',
  src='''version: 0.2
env:
  variables:
    NODE_ENV: test
  parameter-store:
    DB_HOST: /shop/test/db-host
  secrets-manager:
    DB_USER: shop/test/db:username
    DB_PASSWORD: shop/test/db:password
  exported-variables: [ IMAGE_TAG ]
phases:
  build:
    commands:
      - export IMAGE_TAG="$CODEBUILD_RESOLVED_SOURCE_VERSION"
      - npm ci
      - npm run test:integration''', marks=[(6, 'parameter-store', '設定の値は Parameter Store から読みます。'), (9, ':password', 'シークレットの名前と、JSON の中の項目の名前です。'), (10, 'exported', '次の段階に渡す変数です。シークレットは入れません。')]),
 table=dict(title='Secrets Manager と|Parameter Store|の使い分け', cols=['', 'Secrets Manager', 'Parameter Store'], rows=[('向くもの', 'パスワード・API キー', '設定の値・簡単な秘密'), ('自動ローテーション', '**あり**', 'なし'), ('アカウントをまたぐ共有', 'リソースポリシー', 'アドバンストの共有（RAM）'), ('別のリージョンへの複製', 'あり', 'なし'), ('料金', '1 件ごと・呼び出しごと', '標準のパラメータは無料'), ('階層', '名前で表す', '/shop/test/ の形で取得')], hi=1),
 quiz=[('CodeBuild で使うデータベースのパスワードを、設定やログに残さず、30 日ごとに自動で変えたい。作業は最小にしたい。どうするか。',
  [('Secrets Manager に置いて自動ローテーションを有効にし、buildspec の secrets-manager で参照する', '値は実行のときに読まれ、変わっても設定の修正は要りません。'), ('平文の環境変数に置き、30 日ごとに書き換える', '設定を見られる人に、値が見えます。'), ('Git のリポジトリに、暗号化せずに置く', '履歴に残り、取り消せません。'), ('Parameter Store の String に置く', '暗号化されず、自動のローテーションもありません。')]),
  ('buildspec の secrets-manager の参照で、ビルドの始まりに AccessDeniedException が出る。シークレットはカスタマーマネージドキーで暗号化されている。サービスロールには secretsmanager:GetSecretValue がある。足りないものはどれか。',
  [('そのキーに対する kms:Decrypt の許可', '自分で作ったキーで暗号化したときは、復号の許可も要ります。'), ('シークレットの自動ローテーション', '値を変えるしくみで、読む権限とは別です。'), ('exported-variables の指定', '次の段階に変数を渡すための設定です。'), ('CodeBuild の VPC の設定', '権限のエラーなので、ネットワークの問題ではありません。')])]),

dict(skill='1.1.K2', wrong='1 つのアカウントに全環境を置く', right='環境ごとのアカウントに運ぶ',
 need='検証の作業が本番に影響せず、本番へは決まったパイプラインだけが触れるようにしたい',
 L=[('codepipeline', 'パイプライン', ''), ('ec2', '検証と本番が同居', ''), ('ci-warn', '本番を削除', '')], Lc=['権限を分けられない', '上限を取り合う'],
 R=[('codepipeline', '⑥ ツール', ''), ('iam', '対象のロール', '引き受け'), ('ecs', '本番アカウント', '')], Rc=['影響は環境の中だけ', '同じ成果物を運ぶ'],
 prob='検証用のスタックを消すつもりで、同じアカウントの本番のスタックを消してしまった',
 key='「環境を分けて、1 本で公開」→ ツールアカウント ＋ クロスアカウントのロール ＋ カスタマーマネージドキー',
 kw=('1 本のパイプラインから、複数のアカウントに公開', 'クロスアカウントのロール', '成果物の暗号化には、カスタマーマネージドキー'),
 story='シークレットは片付きました。しかし、検証と本番は同じアカウントにあります。先週、検証のスタックの削除で名前を間違え、本番の配送のスタックが消えました。環境ごとにアカウントを分け、パイプラインは専用のアカウントに移します。',
 fig=dict(title='ツールアカウントから、|順に運ぶ|',
  groups=[('acct', 'ツールアカウント', 0, 0, 1, 2), ('acct', '検証', 2, 0, 2, 2), ('acct', '本番', 3, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', 'V2', 0, 1), s=('s3', '成果物', 'バケットポリシー', 1, 0), k=('kms', 'KMS キー', '対象に復号を許可', 1, 2), rs=('iam', '検証のロール', '', 2, 1), ts=('ci-check', '結合テスト', '', 2, 2), ap=('users', '承認', '', 3, 0), rp=('iam', '本番のロール', 'ツールだけ信頼', 3, 1), cf=('cfn', 'CloudFormation', '実行ロール', 4, 1), ec=('ecs', '本番', '', 4, 2)),
  edges=[('p', 's', 1, ''), ('p', 'k', None, ''), ('p', 'rs', 2, ''), ('rs', 'ts', None, ''), ('rs', 'rp', 3, ''), ('ap', 'rp', None, ''), ('rp', 'cf', 4, ''), ('cf', 'ec', 5, '')],
  steps=['成果物を S3 に置き、カスタマーマネージドキーで暗号化します。バケットとキーの両方で、対象のアカウントを許可します。', '検証のアカウントのロールを引き受けて公開し、結合テストをします。', '承認の後に、同じ成果物を本番に進めます。', '本番のロールは、CloudFormation に実行ロールを渡すだけです。', 'リソースを作る権限は、実行ロールだけが持ちます。']),
 code=dict(title='本番の|デプロイ用のロール|を作る', sec='AWS CloudFormation ・ 本番アカウント', cap='ツールアカウントのパイプラインだけが引き受けられるロール', lang='yaml',
  src='''DeployRole:
  Type: AWS::IAM::Role
  Properties:
    RoleName: PipelineDeploy
    AssumeRolePolicyDocument:
      Statement:
        - Effect: Allow
          Principal: { AWS: "arn:aws:iam::111122223333:role/Pipe" }
          Action: sts:AssumeRole
    Policies:
      - PolicyName: deploy
        PolicyDocument:
          Statement:
            - { Effect: Allow, Resource: !Ref StackArn,
                Action: [ "cloudformation:*Stack*",
                          "cloudformation:*ChangeSet*" ] }
            - { Effect: Allow, Resource: !GetAtt CfnExec.Arn,
                Action: iam:PassRole }
            - { Effect: Allow, Resource: !Ref ToolKeyArn,
                Action: [ kms:Decrypt, kms:DescribeKey ] }''', marks=[(8, 'Principal', 'ツールアカウントの、パイプラインのロールだけを信頼します。'), (18, 'PassRole', '渡せるのは、CloudFormation の実行ロール 1 つだけです。'), (20, 'kms:Decrypt', '成果物を復号します。ツール側のキーポリシーでも許可します。')]),
 table=dict(title='またぐ公開は、|4 つの許可|がそろって動く', cols=['許可', '書く場所', 'ないときのエラー'], rows=[('ロールの信頼', '本番', 'AssumeRole の拒否'), ('バケットポリシー', 'ツール', '成果物を読めない'), ('KMS のキーポリシー', 'ツール', '復号の拒否'), ('iam:PassRole', '本番', '実行ロールを渡せない')], hi=2),
 quiz=[('ツールアカウントの CodePipeline から、別のアカウントに CloudFormation で公開する。成果物は S3 の既定のキー（aws/s3）で暗号化されている。必要な変更の組み合わせはどれか。',
  [('カスタマーマネージドキーで暗号化し、キーとバケットのポリシーで対象のアカウントを許可して、対象にロールを作る', 'AWS マネージドキーは、ほかのアカウントに許可できません。'), ('対象のアカウントに、同じ名前のバケットを作る', 'バケットの名前は重ねられず、権限の問題も残ります。'), ('対象のアカウントの IAM ユーザーのキーを、環境変数に入れる', '長く使うキーが残ります。'), ('2 つのアカウントを VPC ピアリングでつなぐ', 'AWS の API の権限には関係しません。')]),
  ('本番の段階が「is not authorized to perform: iam:PassRole on resource: CfnExec」で失敗する。何を直すか。',
  [('本番のデプロイ用のロールに、CfnExec だけを対象にした iam:PassRole を足す', 'CloudFormation に実行ロールを渡す権限が足りません。対象は 1 つに絞ります。'), ('CfnExec に、管理者の権限を付ける', '渡す側の権限の問題なので、直りません。'), ('ツールアカウントの KMS キーを作り直す', '復号のエラーではありません。'), ('CodeBuild のサービスロールを変える', '失敗しているのは、デプロイの段階のロールです。')])]),

dict(skill='1.1.5', wrong='どのアプリも同じ方法で出す', right='戻す速さと費用で選ぶ',
 need='34 のアプリに、停止の許容・戻す速さ・費用に合ったデプロイの方法を割り当てたい',
 L=[('ec2', '34 アプリ', ''), ('ci-loop', '全部を一度に', ''), ('ci-warn', '停止 12 分', '')], Lc=['決済も社内用も同じ', '戻すのに 40 分'],
 R=[('ecs', '決済', ''), ('codedeploy', '⑦ カナリア', '10% から'), ('cloudwatch', 'アラーム', '自動で戻す')], Rc=['戻すのは数秒', '社内用は費用を優先'],
 prob='決済のアプリを全台で一度に入れ替え、不具合の版が 12 分間、すべての注文を止めた',
 key='「影響を小さく・すぐ戻す」→ カナリア、「すぐ戻す」→ ブルー/グリーン、「費用」→ ローリング',
 kw=('一部で試し、問題があればすぐに戻す', 'カナリアデプロイ ＋ CloudWatch アラーム', '費用を増やさないなら、ローリング'),
 story='パイプラインは、環境をまたいで動くようになりました。最後は、本番での切り替え方です。34 のアプリは、どれも全台を一度に入れ替えています。社内用なら困りませんが、決済では 12 分の停止が 1,900 件の注文を失わせました。',
 fig=dict(title='|10% で試し|、アラームで判断する',
  groups=[('acct', '本番アカウント', 1, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', '', 0, 1), cd=('codedeploy', 'CodeDeploy', 'カナリア', 1, 1), lb=('alb', 'ALB', '割合で分ける', 2, 1), ol=('ecs', '前の版', '90%', 3, 0), nw=('ecs', '新しい版', '10%', 3, 1), al=('cloudwatch', 'アラーム', 'エラー率・遅れ', 4, 1), rb=('ci-loop', '自動で戻す', '前の版へ', 4, 0), hk=('lambda', '検証のフック', '本番の前に確認', 2, 2), ok=('ci-check', '100% へ', '5 分後', 4, 2)),
  edges=[('p', 'cd', 1, ''), ('cd', 'lb', None, ''), ('hk', 'nw', 2, ''), ('lb', 'nw', 3, ''), ('lb', 'ol', None, ''), ('nw', 'al', 4, ''), ('al', 'rb', 5, 'bad'), ('al', 'ok', None, '')],
  steps=['新しい版を、前の版の隣に用意します。', '利用者の要求を送る前に、フックの Lambda で動きを確かめます。', '10% の要求だけを、新しい版に送ります。', '5 分間、エラー率と遅れのアラームを見ます。', '異常があれば、前の版に戻します。なければ、残りの 90% も送ります。']),
 code=dict(title='|自動で戻す|設定を付ける', sec='AWS CloudFormation ・ CodeDeploy', cap='Lambda の決済の処理を、10% から始めてアラームで戻すもの', lang='yaml',
  src='''PayDeployGroup:
  Type: AWS::CodeDeploy::DeploymentGroup
  Properties:
    ApplicationName: !Ref PayApp
    ServiceRoleArn: !GetAtt DeployRole.Arn
    DeploymentStyle:
      DeploymentType: BLUE_GREEN
      DeploymentOption: WITH_TRAFFIC_CONTROL
    DeploymentConfigName:
      CodeDeployDefault.LambdaCanary10Percent5Minutes
    AlarmConfiguration:
      Enabled: true
      Alarms: [ { Name: pay-errors }, { Name: pay-latency } ]
    AutoRollbackConfiguration:
      Enabled: true
      Events:
        - DEPLOYMENT_FAILURE
        - DEPLOYMENT_STOP_ON_ALARM''', marks=[(10, 'Canary10Percent', '10% を送り、5 分後に残りを送ります。'), (13, 'Alarms', 'どちらかが鳴ると、デプロイを止めます。'), (18, 'STOP_ON_ALARM', 'アラームで止まったとき、前の版に自動で戻します。')]),
 table=dict(title='デプロイの方法を、|戻す速さと費用|で比べる', cols=['方法', '停止', '戻す速さ', '追加の費用'], rows=[('一度に全部', 'あり', '遅い（出し直し）', 'なし'), ('ローリング', 'なし（台数は減る）', '遅い（出し直し）', 'なし'), ('追加のバッチつきローリング', 'なし（台数を保つ）', '遅い（出し直し）', '少し'), ('ブルー/グリーン', 'なし', '**速い（向きを戻す）**', '一時的に 2 倍'), ('カナリア', 'なし', '**速い・影響が小さい**', '一時的に 2 倍')], hi=4),
 quiz=[('決済の Lambda 関数を更新する。まず一部の要求で確かめ、エラーが増えたら自動で前の版に戻したい。作業は最小にしたい。どうするか。',
  [('CodeDeploy で LambdaCanary10Percent5Minutes を使い、CloudWatch アラームで自動の巻き戻しを設定する', 'エイリアスの割合の変更と、戻す処理を任せられます。'), ('$LATEST を直接更新し、エラーが出たら手で戻す', 'すべての要求が、新しい版に送られます。'), ('同じ関数を別の名前で作り、利用者に URL を伝える', '割合の制御も、自動で戻すこともできません。'), ('CloudFormation のドリフト検出を使う', '設定の違いを見つけるもので、要求は分けられません。')]),
  ('社内用の Web アプリが、EC2 の 10 台で動いている。停止は避けたいが、台数が一時的に減るのはかまわない。追加の費用は出せない。適した方法はどれか。',
  [('CodeDeploy のインプレースで、少しずつ更新する（ローリング）', '今ある台数の中で、順に入れ替えます。追加の費用は要りません。'), ('ブルー/グリーンで、10 台を新しく用意する', '一時的に、2 倍の台数の費用がかかります。'), ('10 台を同時に更新する', '更新の間、アプリが止まります。'), ('別のリージョンに同じ構成を作る', '費用が増え、更新の方法の問題は残ります。')])])]
SERVICES = [('codepipeline', 'AWS CodePipeline', 'ソースから本番までの、段階の流れ'), ('codebuild', 'AWS CodeBuild', 'サーバーの管理なしで、ビルドとテスト'), ('codeconnections', 'AWS CodeConnections', 'GitHub などの外の Git との接続'), ('codecommit', 'AWS CodeCommit', 'AWS の中の Git のリポジトリ'), ('codeartifact', 'AWS CodeArtifact', 'npm・PyPI・Maven などの部品の置き場'), ('ecr', 'Amazon ECR', 'コンテナのイメージの置き場'), ('secrets', 'AWS Secrets Manager', 'パスワードの保管と自動の変更'), ('codedeploy', 'AWS CodeDeploy', 'EC2・Lambda・ECS への配布と切り替え')]
SOURCES = [D + x for x in ('codepipeline/latest/userguide/pipelines-filter.html|CodePipeline：トリガーのフィルター', 'codepipeline/latest/userguide/concepts-how-it-works.html|CodePipeline：実行のモード', 'codepipeline/latest/userguide/pipelines-create-cross-account.html|CodePipeline：別のアカウントのリソース', 'codebuild/latest/userguide/build-spec-ref.html|CodeBuild：buildspec の書き方', 'codebuild/latest/userguide/batch-build.html|CodeBuild：バッチビルド', 'codebuild/latest/userguide/vpc-support.html|CodeBuild：VPC の利用', 'codecommit/latest/userguide/how-to-conditional-branch.html|CodeCommit：枝への push を制限する', 'AmazonECR/latest/userguide/image-tag-mutability.html|ECR：タグの上書きの禁止', 'codedeploy/latest/userguide/deployment-configurations.html|CodeDeploy：デプロイ設定', 'appconfig/latest/userguide/appconfig-creating-multi-variant-feature-flags.html|AppConfig：機能フラグ')]
