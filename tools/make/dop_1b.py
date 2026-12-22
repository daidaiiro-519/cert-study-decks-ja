# -*- coding: utf-8 -*-
"""DOP-C02 分野1 その2（タスク 1.2：自動テストの組み込み）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-1b', task='1.2', title='自動テスト', part_title='分野1 その2', task_ja='CI/CD パイプラインに、自動テストを組み込む',
 hero=('速いテストから、', '順に止める'), hero_sub='AWS CodeBuild・AWS CodePipeline・AWS Step Functions・AWS Lambda・CloudWatch Synthetics・AWS Device Farm・AWS Fargate',
 intro='パイプラインは動き始めました。しかし、不具合の 6 割は本番で見つかります。このデッキでは、テストの並べ方、プルリクエストでの確認、カバレッジ、終了コード、AWS のサービスを使うテスト、負荷テスト、画面のテストを扱います。',
 how_title='テストは、|段階ごとに役割|を分ける',
 how=[('1. 統合の前', 'blue', 'ci-chat:プルリクエスト|数分 -> codebuild:単体テスト|部品ごと', ['書いた人が、すぐに直せます。', '単体テストと静的な検査を動かします。', '合格しない変更は、統合できません。']),
      ('2. 検証の環境', 'purple', 'codepipeline:検証へ公開|同じ成果物 -> sfn:結合テスト|つなげて', ['本物のサービスをつないで確かめます。', '画面と、性能も確かめます。', '終わったら、テスト用のデータを消します。']),
      ('3. 本番', 'green', 'codedeploy:一部に公開|少しだけ -> synthetics:カナリア|外から確認', ['一部の要求で、実際の動きを見ます。', '外から、画面の操作を続けて試します。', '異常があれば、前の版に戻します。'])],
 how_note='「プルリクエストのとき」「統合の後」「本番の直前」「公開の後」のどこで行うかが、この試験の選択肢の分かれ目です。速くて安いテストほど前に、遅くて費用のかかるテストほど後に置きます。',
 goal='不具合の 9 割を、本番の前で止める', back='7 の間違いを直した構成',
 zones=[('統合の前', 'blue', 1, ['①ci-list:テストの計画|段階ごと', '②codebuild:PR のテスト|統合の条件', '③ci-doc:カバレッジ|80% 以上']),
        ('ツールアカウント', 'purple', 1, ['④ci-tool:終了コード|0 だけが合格', '⑤sfn:サービスの試験|手順をまとめる', '⑤codepipeline:条件|数字で判断']),
        ('検証と本番', 'green', 1, ['⑥fargate:負荷テスト|3 倍の要求', '⑦devicefarm:画面のテスト|実機', '⑦synthetics:外からの確認|5 分ごと'])],
 links=['b>d', 'c>f', 'e>g', 'f>i'],
 goal_note='みなと商店グループのテストの完成図です。左から、統合の前、パイプラインの中、検証と本番です。番号は、このあとのケースの番号と同じです。',
 closing=('速く見つけて、', 'すぐに直す'),
 rules=[('速いテストを、前に置く', '数分で分かる失敗を、数時間後に見つけない'), ('合否は、終了コードと数字で決める', '人がログを読んで判断すると、見落としが出る'), ('本番でも、テストを続ける', '一部への公開と外からの確認で、残りの不具合を見つける')],
 next='次は「分野1 その3・アーティファクト」（タスク 1.3）',
 terms={'単体テスト': '関数や部品を、1 つずつ確かめるテスト', '結合テスト': 'アプリとデータベースなどを、つないで確かめるテスト', '受け入れテスト': '業務の要件を満たすかを確かめるテスト', 'UI テスト': '画面を実際に操作して確かめるテスト', 'カバレッジ': 'テストで実行されたコードの割合', '終了コード': 'プログラムが終わるときに返す数字。0 は成功、それ以外は失敗', '静的解析': 'コードを動かさずに、書き方の問題を調べること', 'シャーディング': 'テストを分けて、並列に動かすこと', 'スモークテスト': '公開の直後に、主な機能だけを短く確かめるテスト', 'p99': '遅い側から 1% の境目の時間。100 回のうち 99 回は、これより速い'})
CASES = [
dict(skill='1.2.K1 1.2.K2', wrong='公開の前にまとめて試す', right='段階ごとにテストを分ける',
 need='不具合を早く見つけ、テストの待ち時間も短くしたい',
 L=[('git', '2 週間の変更', ''), ('users', '手のテスト', '3 日'), ('ci-warn', '本番で 6 割', '')], Lc=['直すのは 2 週間後', '原因が分からない'],
 R=[('codebuild', '① 単体', '数分'), ('ecs', '結合', '検証環境'), ('synthetics', '本番', '続けて確認')], Rc=['速い順に止める', '不具合の 9 割は公開前'],
 prob='公開の前の 3 日に、画面の手作業のテストだけを行い、不具合の 6 割が本番で見つかっていた',
 key='「早く見つける」→ 単体テストは統合の前、結合・UI・負荷は検証環境、外からの確認は本番',
 kw=('テストを、パイプラインのどこに置くか', '速いものを前、遅いものを後', 'UI のテストは数を絞り、単体テストを多くする'),
 story='パイプラインができ、公開は速くなりました。しかし、テストは昔のままです。検証の担当者が、公開の前の 3 日に、画面を手で操作して確かめます。計算の誤りのような小さな不具合も、ここまで来ないと見つかりません。',
 fig=dict(title='|速いテスト|から順に並べる',
  groups=[('n', '統合の前', 0, 0, 1, 2), ('acct', '検証アカウント', 2, 0, 3, 2), ('acct', '本番アカウント', 4, 0, 4, 2)],
  nodes=dict(p=('git', 'プルリクエスト', '', 0, 1), s=('ci-search', '静的解析', '1 分', 1, 0), u=('codebuild', '単体テスト', '3,200 件・4 分', 1, 1), sc=('inspector', '脆弱性', '部品とコード', 1, 2), i=('ecs', '結合テスト', '240 件・9 分', 2, 1), ui=('devicefarm', 'UI テスト', '30 件・12 分', 3, 0), l=('fargate', '負荷テスト', '毎晩', 3, 2), a=('ci-check', '受け入れ', '業務の確認', 3, 1), c=('codedeploy', '一部に公開', '10%', 4, 1), y=('synthetics', '外から確認', '5 分ごと', 4, 2)),
  edges=[('p', 'u', 1, ''), ('p', 's', None, ''), ('p', 'sc', None, ''), ('u', 'i', 2, ''), ('i', 'a', 3, ''), ('i', 'ui', None, ''), ('i', 'l', None, ''), ('a', 'c', 4, ''), ('c', 'y', 5, '')],
  steps=['プルリクエストで、静的解析・単体テスト・脆弱性の検査を同時に動かします。', '統合の後に検証の環境へ公開し、データベースなどをつないで試します。', '画面と業務の流れは、大事な操作だけに絞って試します。', '本番では、10% の要求だけで様子を見ます。', '公開の後も、外から同じ操作を続けて試します。']),
 code=dict(title='テストを、|段階|に並べる', sec='AWS CodePipeline ・ 段階の抜粋', cap='検証の環境への公開の後に、結合と画面のテストを同時に動かすもの', lang='yaml',
  src='''- Name: Staging
  Actions:
    - Name: Deploy
      RunOrder: 1
      ActionTypeId: { Category: Deploy, Owner: AWS,
                      Provider: ECS, Version: "1" }
    - Name: Integration
      RunOrder: 2
      ActionTypeId: { Category: Test, Owner: AWS,
                      Provider: CodeBuild, Version: "1" }
      Configuration: { ProjectName: shop-integration }
    - Name: Ui
      RunOrder: 2
      ActionTypeId: { Category: Test, Owner: AWS,
                      Provider: CodeBuild, Version: "1" }
      Configuration: { ProjectName: shop-ui }''', marks=[(4, 'RunOrder: 1', '先に、検証の環境へ公開します。'), (8, 'RunOrder: 2', '公開が終わってから始めます。'), (13, 'RunOrder: 2', '番号が同じ作業は、同時に進みます。どちらかが失敗すると、この段階で止まります。')]),
 table=dict(title='テストの種類は、|見つけるもの|で使い分ける', cols=['種類', '見つけるもの', '置く段階', '速さ'], rows=[('静的解析', '書き方・秘密の値', 'プルリクエスト', '1 分'), ('単体テスト', '関数の誤り', 'プルリクエスト', '数分'), ('結合テスト', 'つなぎ目の誤り', '検証への公開の後', '10 分'), ('UI・受け入れ', '操作と業務の誤り', '本番の前', '10〜30 分'), ('負荷テスト', '性能と上限', '本番の前・毎晩', '1 時間'), ('外からの確認', '本番だけの問題', '公開の後', '続ける')], hi=1),
 quiz=[('不具合の多くが本番で見つかる。いまは、公開の前の 3 日に、画面の手作業のテストだけを行っている。早く見つけ、公開の間隔も短くしたい。最初に行うことはどれか。',
  [('単体テストと静的解析を、プルリクエストのたびに自動で動かす', '書いた直後に数分で分かり、直す手間が最も小さくなります。'), ('手作業のテストを、3 日から 6 日に延ばす', '見つかるのが、さらに遅くなります。'), ('すべてを UI のテストで自動化する', '遅く壊れやすいので、小さな誤りの原因も分かりにくくなります。'), ('本番の監視だけを増やす', '利用者に影響が出た後に気付くことになります。')]),
  ('プルリクエストでは 5 分以内に結果を返したい。次のうち、プルリクエストの段階に置かず、検証の環境に公開した後に置くべきものはどれか。',
  [('3 倍の要求を 1 時間送る負荷テスト', '時間も費用もかかり、公開された環境が要ります。'), ('関数の単体テスト', '数分で終わり、環境も要りません。'), ('コードの書き方の検査', '動かさずに調べられます。'), ('秘密の値がコードにないかの検査', '統合の前に見つけないと、履歴に残ります。')])]),

dict(skill='1.2.1', wrong='統合の後にテストする', right='プルリクエストで動かす',
 need='壊れた変更が main に入るのを防ぎ、外部の協力者の変更も安全に確かめたい',
 L=[('users', '40 人', ''), ('git', 'main', '先に統合'), ('ci-warn', '週 9 回壊れる', '')], Lc=['全員の作業が止まる', '原因探しに 1 時間'],
 R=[('ci-chat', 'プルリクエスト', ''), ('codebuild', '② 自動テスト', '6 分'), ('ci-check', '合格だけ統合', '')], Rc=['main は壊れない', '外部の変更は承認後'],
 prob='統合の後にテストしていたため、main が週に 9 回壊れ、40 人の作業がそのたびに止まった',
 key='「統合の前にビルドとテスト」→ CodeBuild の Webhook ＋ プルリクエストのイベント',
 kw=('プルリクエストの作成と更新で、ビルドを始める', 'CodeBuild の Webhook とフィルターグループ', '外部からの変更は、コメントでの承認の後に動かす'),
 story='テストの計画ができました。最初に、プルリクエストの段階を作ります。いまは main に入れた後にテストするので、壊れると全員が待ちます。公開の部品には、協力会社の人も変更を送ってきます。',
 fig=dict(title='|統合の前|に、結果を返す',
  groups=[('acct', '開発アカウント', 2, 0, 4, 2)],
  nodes=dict(d=('users', '開発者', '', 0, 1), x=('users', '協力会社', 'フォーク', 0, 2), g=('ci-chat', 'プルリクエスト', '作成・更新', 1, 1), w=('codebuild', 'Webhook', 'イベントで選ぶ', 2, 1), ap=('ci-check', '承認のコメント', '外部だけ', 2, 2), b=('codebuild', 'テスト', '権限は最小', 3, 1), r=('ci-doc', '報告', '', 3, 0), st=('ci-check', '状態を返す', '成功・失敗', 4, 1), m=('git', 'main', '合格が条件', 4, 0)),
  edges=[('d', 'g', 1, ''), ('x', 'g', None, ''), ('g', 'w', 2, ''), ('ap', 'w', None, ''), ('w', 'b', 3, ''), ('b', 'r', None, ''), ('b', 'st', 4, ''), ('st', 'm', 5, '')],
  steps=['プルリクエストを作るか、更新します。', 'Webhook が、イベントの種類と向き先の枝を見ます。外部の人の変更は、承認のコメントを待ちます。', 'テスト専用の権限で動かします。本番のシークレットは読めません。', '結果を、プルリクエストの画面に返します。', '成功を、統合の条件にします。']),
 code=dict(title='|プルリクエスト|でビルドを始める', sec='AWS CloudFormation ・ CodeBuild', cap='main に向けたプルリクエストでテストし、外部の変更は承認を待つもの', lang='yaml',
  src='''PrTest:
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
    # Artifacts・Environment は省略''', marks=[(8, 'ReportBuildStatus', '結果を GitHub に返します。統合の条件に使えます。'), (14, 'BASE_REF', '向き先が main のものだけです。同じグループの条件は、すべて満たす必要があります。'), (16, 'FORK_PULL_REQUESTS', '外部のフォークからの変更は、承認のコメントの後に動きます。')]),
 table=dict(title='ビルドの始まりは、|目的|で選ぶ', cols=['始まり', 'しくみ', '向く場面'], rows=[('プルリクエスト', 'CodeBuild の Webhook', '統合の前のテスト'), ('main への統合', 'CodePipeline のトリガー', '公開の流れの始まり'), ('CodeCommit の変更', 'EventBridge のルール', 'AWS の中の Git'), ('ベースのイメージの更新', 'EventBridge（ECR のイベント）', '部品の更新に追従'), ('決まった時刻', 'EventBridge Scheduler', '毎晩の長いテスト')], hi=0),
 quiz=[('GitHub のプルリクエストの作成と更新のたびに、単体テストを動かし、失敗した変更は main に統合できないようにしたい。どうするか。',
  [('CodeBuild の Webhook でプルリクエストのイベントを受け、結果を返して、GitHub の枝の保護で成功を必須にする', '統合の前に結果が分かり、失敗した変更を止められます。'), ('main への push で、CodePipeline を始める', '統合した後なので、main が壊れます。'), ('毎晩、EventBridge Scheduler でテストする', '翌朝まで、壊れたことに気付けません。'), ('開発者に、手元でテストするよう伝える', '実行したかどうかを確かめられません。')]),
  ('公開のリポジトリで、フォークからのプルリクエストも自動でビルドしている。悪意のある変更が buildspec を書き換え、サービスロールの権限を使う危険がある。最も効果のある対策はどれか。',
  [('フォークからの変更は承認のコメントを必須にし、テスト用のロールを最小の権限にする', '中身を見てから動かし、動いても使える権限を小さくできます。'), ('ビルドの時間の上限を短くする', '短い時間でも、権限は使えます。'), ('ログを無効にする', '調べる手がかりがなくなります。'), ('キャッシュを無効にする', '渡される権限は変わりません。')])]),

dict(skill='1.2.4', wrong='テストの量を感覚で決める', right='カバレッジを測り条件にする',
 need='テストのないコードを増やさず、結果の変化を後から比べたい',
 L=[('codebuild', 'テスト', ''), ('logs', 'ログに埋もれる', ''), ('ci-warn', 'カバレッジ不明', '')], Lc=['失敗を探すのに 20 分', '返金の処理にテストなし'],
 R=[('codebuild', '単体テスト', '4 並列'), ('ci-doc', '③ 報告', '推移が分かる'), ('ci-check', '80% 以上', '')], Rc=['下がったら失敗', '24 分 → 7 分'],
 prob='返金の計算の誤りが本番で見つかったが、その処理には、テストが 1 つもなかった',
 key='「テストの結果とカバレッジを見える形に」→ CodeBuild のレポートグループ',
 kw=('テストの合否とカバレッジの推移を見たい', 'CodeBuild のテストレポート', '下限はテストの道具で決め、下回ったら失敗にする'),
 story='main は壊れなくなりました。しかし、テストのあるコードだけの話です。返金の処理にはテストがなく、消費税の端数の誤りが本番に出ました。どこにテストがないかを、だれも知りません。',
 fig=dict(title='単体テストを|4 つに分け|、結果を 1 つにまとめる',
  groups=[('acct', '開発アカウント', 1, 0, 4, 2)],
  nodes=dict(p=('ci-chat', 'プルリクエスト', '', 0, 1), f=('codebuild', '分割', 'fanout 4', 1, 1), a=('codebuild', '組 1・2', '1,600 件', 2, 0), b=('codebuild', '組 3・4', '1,600 件', 2, 2), r=('ci-doc', 'レポートグループ', '合否・カバレッジ', 3, 1), s=('s3', '元のデータ', '保管', 3, 0), g=('ci-check', '80% の条件', '下回ると失敗', 4, 1), e=('eventbridge', '通知', '失敗したとき', 4, 2)),
  edges=[('p', 'f', 1, ''), ('f', 'a', 2, ''), ('f', 'b', None, ''), ('a', 'r', 3, ''), ('b', 'r', None, ''), ('r', 's', None, ''), ('r', 'g', 4, ''), ('g', 'e', 5, 'bad')],
  steps=['プルリクエストのたびに、すべての単体テストを動かします。', 'テストのファイルを 4 つの組に分け、同時に進めます。', '合否とカバレッジの結果を、レポートグループに集めます。過去との変化も見られます。', 'カバレッジが 80% を下回ったら、失敗にします。', '失敗を、書いた人に知らせます。']),
 code=dict(title='結果と|カバレッジ|を報告にする', sec='AWS CodeBuild ・ buildspec.yml', cap='テストを分けて動かし、2 種類の報告を残すもの', lang='yaml',
  src='''version: 0.2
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
    file-format: CLOVERXML''', marks=[(4, 'parallelism', '同じ手順を、4 つの環境で同時に動かします。'), (14, 'sharding', 'ファイルの数が同じになるように分けます。'), (18, 'JUNITXML', '合否の報告です。カバレッジは CLOVERXML などの形式です。')]),
 table=dict(title='カバレッジの|数字の読み方|', cols=['数字', '意味', '注意'], rows=[('行カバレッジ', '実行された行の割合', '条件の片側だけでも、行は数えられる'), ('分岐カバレッジ', '条件の両側を通った割合', '返金・割引の計算で重視する'), ('合格率', '成功したテストの割合', '無視したテストは入らない'), ('所要時間', 'テストごとの時間', '遅いテストから直す')], hi=1),
 quiz=[('CodeBuild で動かす単体テストの合否とカバレッジの推移を、コンソールで見たい。別のサーバーは増やしたくない。どうするか。',
  [('buildspec の reports に結果のファイルと形式を書き、レポートグループに集める', '合否とカバレッジの推移を、CodeBuild の画面で見られます。'), ('テストの結果を、メールで毎回送る', '推移の比較ができません。'), ('EC2 に、報告用のサーバーを立てる', 'サーバーの管理が増えます。'), ('CloudTrail で、テストの結果を検索する', 'API の呼び出しの記録で、テストの結果は入りません。')]),
  ('3,200 件の単体テストに 24 分かかり、プルリクエストの待ちが長い。テストは互いに関係しない。最も効果のある方法はどれか。',
  [('CodeBuild の並列テスト（build-fanout）で、テストを複数の環境に分けて動かす', '互いに関係しないテストは、分けた数に近い割合で短くなります。'), ('テストの半分を消す', '見つかる不具合も減ります。'), ('ビルドの時間の上限を 60 分に延ばす', '待ち時間は短くなりません。'), ('単体テストを、本番への公開の後に移す', '本番で不具合が見つかることになります。')])]),

dict(skill='1.2.3', wrong='失敗しても次へ進む', right='終了コードで止める',
 need='テストやジョブの失敗を、必ずパイプラインの失敗として扱いたい',
 L=[('codebuild', 'テスト失敗', ''), ('ci-code', '!tee で記録', '0 を返す'), ('ecs', '本番へ公開', '')], Lc=['画面は「成功」', '失敗に 4 日気付かない'],
 R=[('codebuild', 'テスト失敗', ''), ('ci-tool', '④ 終了コード 1', 'pipefail'), ('ci-check', 'ここで中止', '')], Rc=['0 だけが合格', '理由もコードで分かる'],
 prob='テストの結果をファイルに残すために「| tee」を付けたら、失敗しても成功と表示されていた',
 key='「失敗なのに成功と表示」→ 終了コード（pipefail・post_build の動き）を確かめる',
 kw=('テストが失敗したのに、パイプラインが進む', '終了コードが 0 になっていないか', 'build が失敗しても、post_build は実行される'),
 story='カバレッジは 83% になりました。ところが、4 日前から、失敗したテストが本番に届いていました。ログを見ると、テストは確かに失敗しています。それでも、CodeBuild の画面は「成功」です。',
 fig=dict(title='|0 だけ|を、合格として扱う',
  groups=[('acct', 'ツールアカウント', 0, 0, 2, 2), ('acct', '検証アカウント', 3, 0, 4, 2)],
  nodes=dict(b=('codebuild', 'build', 'テスト', 0, 1), z=('ci-check', '0', '成功', 1, 0), n=('ci-warn', '0 以外', '失敗', 1, 2), pb=('codebuild', 'post_build', '失敗でも動く', 2, 1), im=('ecr', 'イメージ', '成功のときだけ', 2, 0), t=('ecs', '移行のタスク', 'DB の変更', 3, 0), ec=('ci-tool', 'exitCode', '0・1・137', 4, 0), ev=('eventbridge', 'タスクの停止', '理由つき', 4, 1), no=('sns', '通知', '', 4, 2)),
  edges=[('b', 'z', 1, ''), ('b', 'n', None, 'bad'), ('n', 'pb', 2, 'bad'), ('z', 'im', 3, ''), ('im', 't', 4, ''), ('t', 'ec', None, ''), ('ec', 'ev', 5, ''), ('ev', 'no', None, '')],
  steps=['テストのコマンドが返した数字で、合否を決めます。', 'build が失敗しても、post_build は動きます。成否を確かめる処理を、先頭に入れます。', '成功のときだけ、イメージを置きます。', '検証の環境では、データベースの変更を ECS のタスクで動かします。', 'タスクの終了コードが 0 でなければ、止めて知らせます。']),
 code=dict(title='失敗を、|確実に|失敗にする', sec='AWS CodeBuild ・ buildspec.yml', cap='パイプの中の失敗を拾い、失敗のときはイメージを置かないもの', lang='yaml',
  src='''version: 0.2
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
          echo "テストが失敗したため、push しません"
          exit 1
        fi
      - docker push "$REPO:$TAG"''', marks=[(8, 'pipefail', 'パイプの途中の失敗も、全体の失敗にします。'), (11, 'post_build', 'build が失敗しても動く段階です。'), (14, 'SUCCEEDING', 'ここまで成功なら 1、失敗なら 0 です。')]),
 table=dict(title='終了コードから、|止まった理由|を読む', cols=['コード', '意味', '最初に見るもの'], rows=[('0', '正常に終わった', '常に動くはずのタスクなら、終わった理由'), ('1', 'アプリのエラー', 'アプリのログ'), ('126・127', '実行できない・見つからない', 'コマンドのパス・権限'), ('137', '強制的に止められた', 'メモリ不足・停止の時間切れ'), ('139', 'メモリの不正な使用', 'ネイティブの部品'), ('143', '終了の合図で止まった', '入れ替え・スケールイン')], hi=3),
 quiz=[('この buildspec で、npm test が失敗した。何が起きるか。',
  [('build は失敗になるが post_build は動き、壊れたイメージが push される', 'build が失敗しても post_build に進みます。成否を確かめるか、on-failure: ABORT を付けます。'), ('build で止まり、push は行われない', 'on-failure の指定がなければ、post_build は動きます。'), ('npm test が、自動で 3 回やり直される', '指定のない限り、やり直しはしません。'), ('ビルドの全体が、成功と表示される', 'build の段階が失敗なので、全体は失敗です。')], 'phases:\n  build: { commands: [ docker build -t "$REPO:$TAG" ., npm test ] }\n  post_build: { commands: [ docker push "$REPO:$TAG" ] }'),
  ('ECS のタスクが何度も止まる。停止した理由は「OutOfMemoryError」、コンテナの終了コードは 137 である。最初に行う対応はどれか。',
  [('メモリの使用量を調べ、タスク定義のメモリの上限を見直す', '137 は強制的な停止で、理由からメモリの不足と分かります。'), ('セキュリティグループに、受信の許可を足す', '通信の問題ではありません。'), ('イメージのタグを latest にする', 'メモリの使い方は変わりません。'), ('ヘルスチェックを無効にする', '停止の理由は、ヘルスチェックの失敗ではありません。')])]),

dict(skill='1.2.5', wrong='試験の手順を手で動かす', right='パイプラインから呼び出す',
 need='注文から配送までの結合テストを、準備と片付けも含めて自動で行いたい',
 L=[('users', '担当者', '32 手順'), ('sqs', '注文の処理', ''), ('ci-warn', 'データの残り', '')], Lc=['半日かかる', '片付けを忘れる'],
 R=[('codepipeline', 'パイプライン', ''), ('sfn', '⑤ Step Functions', '試験の手順'), ('ci-check', '合否を返す', '')], Rc=['9 分で終わる', '失敗でも片付ける'],
 prob='注文の結合テストが 32 の手作業で、前回のテストの注文が残り、在庫の数が合わなくなった',
 key='「パイプラインから AWS のサービスを呼んで試す」→ Step Functions・Lambda の呼び出しの作業',
 kw=('複数の手順のテストを、パイプラインから動かす', 'CodePipeline の Step Functions アクション', '短い 1 つの確認なら Lambda、コマンドなら CodeBuild'),
 story='失敗は、必ず止まるようになりました。次は、結合テストです。注文を入れ、キューの処理を待ち、在庫と配送の記録を確かめ、最後にデータを消します。担当者は、この 32 の手順を手で行っています。',
 fig=dict(title='|準備・実行・確認・片付け|を 1 つの流れにする',
  groups=[('acct', 'ツールアカウント', 0, 0, 0, 2), ('acct', '検証アカウント', 1, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', '結果を待つ', 0, 1), s=('sfn', '試験の流れ', '最長 20 分', 1, 1), d=('lambda', '準備', '試験用の会員', 2, 0), o=('apigw', '注文 API', '100 件', 2, 1), q=('sqs', '注文のキュー', '', 3, 1), w=('lambda', '確認', '在庫・配送', 4, 1), db=('dynamodb', '記録', '', 4, 0), c=('lambda', '片付け', '必ず動く', 2, 2), al=('cloudwatch', '条件', 'アラームなし', 4, 2)),
  edges=[('p', 's', 1, ''), ('s', 'd', 2, ''), ('s', 'o', 3, ''), ('o', 'q', None, ''), ('q', 'w', 4, ''), ('w', 'db', None, ''), ('s', 'c', 5, ''), ('w', 'al', None, '')],
  steps=['パイプラインが試験の流れを始め、終わるまで待ちます。', '試験用の会員と商品を作ります。', '注文を 100 件送ります。', 'キューの処理を待ち、在庫と配送の記録を確かめます。', '成功でも失敗でも、試験用のデータを消します。結果は、パイプラインの合否になります。']),
 code=dict(title='失敗しても、|片付け|まで進める', sec='AWS Step Functions ・ 状態の定義（抜粋）', cap='確認が失敗したら、片付けてから失敗として終わるもの', lang='json',
  src='''"Verify": {
  "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Arguments": { "FunctionName": "order-verify" },
  "Retry": [{
    "ErrorEquals": ["NotReadyYet"],
    "IntervalSeconds": 10, "MaxAttempts": 12
  }],
  "Catch": [{
    "ErrorEquals": ["States.ALL"],
    "Next": "CleanupAfterFail"
  }],
  "Next": "CleanupAfterPass"
},
"CleanupAfterFail": {
  "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Arguments": { "FunctionName": "order-cleanup" },
  "Next": "TestFailed"
},
"TestFailed": { "Type": "Fail", "Error": "IntegrationFailed" }''', marks=[(6, 'NotReadyYet', '処理が終わるまで、10 秒おきに確かめ直します。'), (10, 'States.ALL', 'どのエラーでも、片付けに進みます。'), (21, 'Fail', '失敗で終わると、パイプラインの作業も失敗になります。')]),
 table=dict(title='パイプラインからの試験は、|手順の数|で道具を選ぶ', cols=['道具', '向く試験', '時間の上限'], rows=[('CodeBuild', 'コマンドで動くテスト', '最長 36 時間'), ('Lambda の呼び出し', '短い 1 つの確認', '1 回 15 分'), ('Step Functions の呼び出し', '準備・待ち・片付けのある手順', '標準のワークフローは最長 1 年'), ('Device Farm', 'スマートフォンの実機', '1 回 150 分'), ('段階の条件', 'アラーム・変数・時間帯の確認', '数字だけで判断')], hi=2),
 quiz=[('CodePipeline の中で、注文を送り、非同期の処理が終わるのを待って結果を確かめ、最後にデータを消したい。失敗しても片付けは必ず行う。運用の手間が最も小さい方法はどれか。',
  [('Step Functions のステートマシンに手順をまとめ、CodePipeline の呼び出しの作業から始める', '待ち・やり直し・失敗のときの片付けを、設定で書けます。結果も自動で戻ります。'), ('1 つの Lambda 関数で、15 分を超えて待つ', '実行時間の上限を超えます。'), ('手動の承認を置き、担当者がテストする', '自動になりません。'), ('EC2 に、試験用の cron を設定する', 'パイプラインに合否が戻りません。')]),
  ('CodePipeline から呼んだ Lambda 関数は正常に終わったのに、作業が「進行中」のまま、時間切れで失敗する。原因はどれか。',
  [('関数が PutJobSuccessResult か PutJobFailureResult を呼んでいない', 'Lambda の作業は、関数が結果を CodePipeline に知らせるまで終わりません。'), ('関数のメモリが足りない', '関数は正常に終わっています。'), ('パイプラインが V2 である', 'V2 でも、Lambda の作業は使えます。'), ('関数に予約済み同時実行がない', '関数は動いているので、原因ではありません。')])]),

dict(skill='1.2.2', wrong='1 台の端末から負荷をかける', right='分散して本番の 3 倍を送る',
 need='年末のセールの要求を、公開の前に、実際の量で試したい',
 L=[('ec2', '端末 1 台', '毎秒 800'), ('alb', '検証の環境', ''), ('ci-warn', '本番で停止', '')], Lc=['端末が先に限界', '平均の時間だけ見る'],
 R=[('fargate', '⑥ 40 タスク', '毎秒 3 万'), ('alb', '検証の環境', '本番と同じ'), ('cloudwatch', 'p99', '前回と比べる')], Rc=['上限を先に見つける', '遅くなれば止める'],
 prob='負荷テストは毎秒 800 件で合格したが、セールの毎秒 9,000 件で、データベースの接続が尽きた',
 key='「大規模な負荷テスト」→ Distributed Load Testing on AWS（Fargate の分散）',
 kw=('本番と同じ量の要求で、性能を試したい', 'Distributed Load Testing on AWS', '平均ではなく p95・p99 で比べる'),
 story='結合テストは 9 分で終わるようになりました。残る心配は、年末のセールです。去年の負荷テストは 1 台の端末から行い、先に端末の CPU が限界になりました。本番では、その 11 倍の要求が来ました。',
 fig=dict(title='|本番の 3 倍|を、検証の環境に送る',
  groups=[('acct', 'ツールアカウント', 0, 0, 1, 2), ('acct', '検証アカウント', 2, 0, 4, 2)],
  nodes=dict(s=('eventbridge', '毎晩 2 時', '', 0, 0), p=('codepipeline', '公開の前', '', 0, 1), l=('fargate', '負荷のタスク', '40 個・2 リージョン', 1, 1), sc=('s3', '試験の内容', 'JMeter・K6', 1, 0), a=('alb', 'ALB', '本番と同じ大きさ', 2, 1), e=('ecs', 'アプリ', '自動で増える', 3, 1), d=('aurora', 'データベース', '接続の数', 4, 1), m=('cloudwatch', '測る', 'p99・エラー率', 3, 2), j=('ci-check', '判定', '前回 +10% まで', 4, 2), x=('xray', '遅い場所', '', 3, 0)),
  edges=[('s', 'p', None, ''), ('p', 'l', 1, ''), ('sc', 'l', None, ''), ('l', 'a', 2, ''), ('a', 'e', None, ''), ('e', 'd', 3, ''), ('e', 'm', 4, ''), ('m', 'j', 5, ''), ('e', 'x', None, '')],
  steps=['毎晩と、大きな公開の前に始めます。', '40 の Fargate のタスクから、段階を追って要求を増やします。', 'アプリ・データベース・外部のサービスの、どこが先に限界になるかを見ます。', '平均だけでなく、p99 とエラー率を測ります。', '前回より 10% 以上遅くなったら、公開を止めます。']),
 code=dict(title='性能の|合格の条件|をコードに書く', sec='K6 ・ 負荷テストのスクリプト', cap='要求を増やしながら、p99 とエラー率で合否を決めるもの', lang='javascript',
  src='''import http from 'k6/http';
import { check } from 'k6';

export const options = {
  scenarios: {
    sale: {
      executor: 'ramping-arrival-rate',
      startRate: 50, timeUnit: '1s',
      preAllocatedVUs: 500, maxVUs: 2000,
      stages: [ { target: 750, duration: '10m' },
                { target: 750, duration: '30m' } ],
    },
  },
  thresholds: {
    http_req_duration: ['p(99)<800'],
    http_req_failed: ['rate<0.001'],
  },
};
export default () => check(
  http.get(`${__ENV.TARGET}/items`), { ok: r => r.status === 200 });''', marks=[(10, 'target: 750', '1 タスクで毎秒 750 件です。40 タスクで 3 万件になります。'), (15, 'p(99)<800', '100 回のうち 99 回が、800 ミリ秒より速いことが条件です。'), (16, 'rate<0.001', '条件を満たさないと、0 以外の終了コードで終わります。')]),
 table=dict(title='性能の試験は、|知りたいこと|で分ける', cols=['試験', '知りたいこと', 'やり方'], rows=[('負荷テスト', '見込みの量に耐えるか', '本番の最大まで増やす'), ('ストレステスト', 'どこで壊れるか', '壊れるまで増やす'), ('スパイクテスト', '急な増加に追いつくか', '1 分で 10 倍にする'), ('長時間テスト', 'メモリの漏れなど', '同じ量を 24 時間送る'), ('ベンチマーク', '前の版より遅くないか', '同じ条件で毎回測る')], hi=0),
 quiz=[('Web アプリに毎秒 3 万件の要求を送る負荷テストを、複数のリージョンから行いたい。サーバーの管理は避け、JMeter や K6 のスクリプトを使いたい。どうするか。',
  [('Distributed Load Testing on AWS を使い、Fargate のタスクから要求を送る', '分散した負荷と結果の集計が用意されていて、サーバーの管理は要りません。'), ('大きな EC2 を 1 台立てて送る', '1 台では、送る側が先に限界になります。'), ('CloudWatch Synthetics のカナリアを 1 つ作る', '決まった操作を定期的に確かめるもので、大量の要求には向きません。'), ('AWS FIS で、CPU の負荷をかける', '障害を試すもので、利用者の要求は再現できません。')]),
  ('負荷テストで、平均の応答は 120 ミリ秒で変わらないが、利用者からは「ときどき 5 秒かかる」と苦情がある。何を見るべきか。',
  [('p99 などのパーセンタイルの応答時間', '一部の遅い要求は、平均には表れにくいからです。'), ('平均の応答時間の、1 か月の推移', '平均では、一部の遅さが隠れます。'), ('ディスクの空き容量', '応答の遅さとの関係は、まだ分かりません。'), ('デプロイの回数', '応答時間の分布は分かりません。')])]),

dict(skill='1.2.K1 1.2.5', wrong='画面は手元の端末で確かめる', right='実機と外からの確認を使う',
 need='いろいろな端末で購入の操作を確かめ、公開の後も動き続けていることを知りたい',
 L=[('users', '開発者の端末', '2 種類'), ('ci-check', '合格', ''), ('ci-warn', '古い端末で購入不可', '')], Lc=['利用者の 14% に影響', '苦情で気付く'],
 R=[('devicefarm', '⑦ 実機 20 台', ''), ('synthetics', '⑦ 本番の確認', '5 分ごと'), ('ci-loop', '自動で戻す', '')], Rc=['端末の違いを先に見つける', '利用者より先に気付く'],
 prob='古い Android の端末で購入ボタンが画面の外に出ていて、利用者の 14% が 2 日間買えなかった',
 key='「実機での画面のテスト」→ AWS Device Farm、「公開の後の確認」→ CloudWatch Synthetics',
 kw=('スマートフォンの実機で、アプリを試したい', 'AWS Device Farm', '公開中のサイトの操作を続けて確かめるなら CloudWatch Synthetics'),
 story='性能の心配も減りました。最後は、利用者の目に触れる画面です。アプリの新しい版は、開発者の手元の 2 台では問題ありませんでした。しかし、古い端末では購入のボタンが押せず、それを知ったのは苦情の電話でした。',
 fig=dict(title='|公開の前は実機|、|公開の後は外から|',
  groups=[('acct', 'ツールアカウント', 0, 0, 2, 2), ('acct', '本番アカウント', 3, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', '', 0, 1), b=('s3', 'アプリ', 'apk・ipa', 0, 0), df=('devicefarm', 'Device Farm', '実機 20 台', 1, 1), v=('ci-doc', '録画・ログ', '失敗の証拠', 1, 2), ok=('ci-check', '全端末で合格', '', 2, 1), pr=('ecs', '本番', '', 3, 1), sy=('synthetics', 'カナリア', '購入の操作', 4, 1), al=('cloudwatch', 'アラーム', '2 回続けて失敗', 4, 0), rb=('ci-loop', '前の版に戻す', '', 3, 0), im=('s3', '画面の写し', '差を比べる', 4, 2)),
  edges=[('b', 'p', None, ''), ('p', 'df', 1, ''), ('df', 'v', None, ''), ('df', 'ok', 2, ''), ('ok', 'pr', 3, ''), ('sy', 'pr', 4, ''), ('sy', 'im', None, ''), ('sy', 'al', None, ''), ('al', 'rb', 5, 'bad')],
  steps=['作ったアプリを、Device Farm の実機 20 台で動かします。', 'すべての端末で、購入の操作が終わることを確かめます。失敗したときは、録画とログを見ます。', '合格したら、本番に公開します。', 'カナリアが、外から 5 分ごとに購入の操作を試します。', '2 回続けて失敗したら、アラームで前の版に戻します。']),
 code=dict(title='購入の操作を、|外から試す|', sec='CloudWatch Synthetics ・ CloudFormation', cap='5 分ごとに、本番のサイトで購入の手前までを操作するもの', lang='yaml',
  src='''BuyCanary:
  Type: AWS::Synthetics::Canary
  Properties:
    Name: shop-buy
    RuntimeVersion: !Ref PlaywrightRuntime
    ExecutionRoleArn: !GetAtt CanaryRole.Arn
    ArtifactS3Location: s3://minato-canary/buy
    Schedule: { Expression: rate(5 minutes) }
    StartCanaryAfterCreation: true
    Code: { Handler: buy.handler, S3Bucket: code, S3Key: b.zip }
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
    ComparisonOperator: LessThanThreshold''', marks=[(5, 'Runtime', 'ブラウザを操作するランタイムです。版は、変数で渡します。'), (8, '5 minutes', '利用者がいない夜も、続けて試します。'), (15, 'SuccessPercent', '成功の割合です。2 回続けて 100 を下回ると、鳴ります。')]),
 table=dict(title='画面のテストの|道具を選ぶ|', cols=['道具', '確かめるもの', '置く段階'], rows=[('CodeBuild ＋ Playwright', 'ブラウザの操作', '検証への公開の後'), ('Device Farm（モバイル）', 'スマートフォンの実機の動き', '本番の前'), ('CloudWatch Synthetics', '公開中のサイトと API', '公開の後・常に'), ('CloudWatch RUM', '実際の利用者の速さとエラー', '公開の後・常に')], hi=1),
 quiz=[('スマートフォンのアプリを、公開の前に多くの種類の実機で自動でテストしたい。端末は買いたくない。CodePipeline の中で行いたい。どうするか。',
  [('CodePipeline のテストの作業に、AWS Device Farm を加える', '多くの実機で自動テストを動かし、録画とログも残せます。'), ('CloudWatch RUM を、アプリに入れる', '公開の後の、実際の利用者の情報を集めるものです。'), ('EC2 で、ブラウザのテストを動かす', '実機の違いは分かりません。'), ('Amazon Inspector で、アプリを調べる', '脆弱性を調べるもので、操作は試しません。')]),
  ('深夜に、本番の購入のページが動かなくなったが、利用者がいないので、エラーのメトリクスに変化がなかった。利用者がいない時間でも気付くには、どうするか。',
  [('CloudWatch Synthetics のカナリアで、購入の操作を定期的に試し、アラームを付ける', '実際の利用者がいなくても、同じ操作を続けて確かめられます。'), ('CloudWatch RUM の対象を増やす', '利用者の操作がないと、データが集まりません。'), ('ALB の 5xx のアラームの基準を下げる', '要求がなければ、エラーも出ません。'), ('X-Ray のサンプリングを 100% にする', '要求がなければ、トレースもありません。')])])]
SERVICES = [('codebuild', 'AWS CodeBuild', 'テストの実行・並列化・報告'), ('codepipeline', 'AWS CodePipeline', 'テストの段階を並べ、結果で止める'), ('sfn', 'AWS Step Functions', '準備・待ち・片付けのある試験の手順'), ('lambda', 'AWS Lambda', '短い確認と、試験用のデータの準備'), ('fargate', 'AWS Fargate', '負荷を送るコンテナを、必要な間だけ動かす'), ('synthetics', 'CloudWatch Synthetics', '公開中のサイトを、外から続けて試す'), ('devicefarm', 'AWS Device Farm', 'スマートフォンの実機でのテスト'), ('xray', 'AWS X-Ray', '負荷テストのときに、遅い場所を見つける')]
SOURCES = [D + x for x in ('codebuild/latest/userguide/github-webhook.html|CodeBuild：GitHub の Webhook', 'codebuild/latest/userguide/pull-request-build-policy.html|CodeBuild：プルリクエストの承認の方針', 'codebuild/latest/userguide/parallel-test.html|CodeBuild：並列テスト', 'codebuild/latest/userguide/test-reporting.html|CodeBuild：テストレポート', 'codebuild/latest/userguide/view-build-details-phases.html|CodeBuild：段階の進み方', 'codepipeline/latest/userguide/action-reference-StepFunctions.html|CodePipeline：Step Functions の呼び出し', 'codepipeline/latest/userguide/actions-invoke-lambda-function.html|CodePipeline：Lambda の呼び出し', 'solutions/latest/distributed-load-testing-on-aws/solution-overview.html|Distributed Load Testing on AWS', 'AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html|CloudWatch Synthetics', 'devicefarm/latest/developerguide/welcome.html|AWS Device Farm')]
