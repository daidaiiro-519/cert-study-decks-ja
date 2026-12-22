# -*- coding: utf-8 -*-
"""DOP-C02 分野2 その3（タスク 2.3：複雑な作業と大規模な環境の自動化）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-2c', task='2.3', title='運用の自動化', part_title='分野2 その3', task_ja='複雑な作業と大規模な環境のための、自動化のしくみを設計・構築する',
 hero=('手順書を、', '動くコードにする'), hero_sub='AWS Systems Manager・AWS Config・AWS Lambda・AWS Step Functions・Amazon EventBridge・AWS SDK',
 intro='65 のアカウントは、標準の設定で作れるようになりました。残るのは、その中で毎日行う作業です。みなと商店グループには、サーバーが 1,240 台あり、手順書が 86 本あります。このデッキでは、台帳、パッチ、設定の維持、ソフトウェアの基準、手順の自動化、関数の組み合わせ、API の呼び方を扱います。',
 how_title='運用は、|知る・そろえる・動かす|の順に自動にする',
 how=[('1. 知る', 'blue', 'ssm:管理ノード|全台 -> ci-list:インベントリ|中身', ['すべてのサーバーを、管理の対象にします。', '中のソフトウェアを、自動で集めます。', '設定の変化も、記録します。']),
      ('2. そろえる', 'purple', 'ssm:State Manager|定期 -> config:Config|評価', ['望ましい状態を、文書に書きます。', '決めた間隔で、自動で合わせます。', '外れた物を、同じ場所で見ます。']),
      ('3. 動かす', 'green', 'eventbridge:出来事|開始 -> sfn:手順|分岐と再試行', ['手順書を、ランブックに直します。', '長い手順は、状態を外に持ちます。', '何度実行しても、同じ結果にします。'])],
 how_note='サーバーの中の作業は Systems Manager、AWS の API を順に呼ぶ手順は Automation か Step Functions、1 つの小さな判断は Lambda が目安です。すでにある機能を先に探し、足りない所だけを関数で書きます。',
 goal='1,240 台を、86 の手作業なしで保つ', back='7 の間違いを直した構成',
 zones=[('知る', 'blue', 1, ['①ssm:管理ノード|1,240 台', '①ci-list:インベントリ|組織で集約', '④config:評価|基準との差']),
        ('そろえる', 'purple', 1, ['②ssm:パッチポリシー|組織で 1 つ', '③ssm:State Manager|30 分ごと', '④ssm:コンプライアンス|社内の基準も']),
        ('動かす', 'green', 1, ['⑤ssm:Automation|手順書を実行', '⑥sfn:Step Functions|多数を並べる', '⑦sdk:AWS SDK|制限に強い'])],
 links=['a>d', 'b>e', 'c>f', 'f>i'],
 goal_note='みなと商店グループの運用の完成図です。左から、知る、そろえる、動かすしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('2 回目の手作業を、', '自動化の合図にする'),
 rules=[('見えない物は、直せない', '管理の対象から漏れたサーバーを、先になくす'), ('何度実行しても、同じ結果にする', '再試行とやり直しを、安心して行える'), ('用意された機能を先に使う', '自作の関数は、保守も自分で行うことになる')],
 next='次は「分野3 その1・高可用性」（タスク 3.1）',
 terms={'管理ノード': 'Systems Manager で管理できる状態のサーバー', 'SSM Agent': 'サーバーの中で、Systems Manager の指示を受けるプログラム', 'インベントリ': 'サーバーに入っているソフトウェアや設定の一覧', 'パッチベースライン': 'どのパッチを、いつ承認するかの決まり', 'パッチポリシー': 'Quick Setup で、組織全体のパッチの予定と基準を決める設定', '関連付け': 'State Manager で、文書・対象・間隔を結び付けたもの', 'ランブック': 'Systems Manager Automation で動く、手順を書いた文書', '冪等性': '同じ処理を何度実行しても、結果が変わらない性質', 'ジッター': '再試行の待ち時間に加える、ばらつき', 'ページネーション': '多くの結果を、何回かに分けて受け取るしくみ'})
CASES = [
dict(skill='2.3.1', wrong='管理の表を手で書く', right='台帳を自動で集める',
 need='どのサーバーに何が入っているかを、65 のアカウントでいつでも答えたい',
 L=[('users', '担当者', '月 1 回'), ('ci-file', '表計算の台帳', '3 週間前'), ('ec2', '1,240 台', '312 台が不明')], Lc=['手で書き写す', '脆弱性の調査に 4 日'],
 R=[('ssm', '① 全台を管理', '初期設定で'), ('ci-list', 'インベントリ', '自動'), ('athena', '組織で検索', '')], Rc=['12 時間以内の情報', '調査は 10 分'],
 prob='重大な脆弱性が出た日、該当する版が入ったサーバーを探すのに 4 日かかり、312 台は調べられなかった',
 key='「サーバーのソフトウェアの一覧」→ SSM インベントリ ＋ リソースデータの同期（S3・Athena）',
 kw=('EC2 とオンプレミスの、入っているソフトウェアを集める', 'Systems Manager インベントリ', 'AWS リソースの設定の履歴は AWS Config'),
 story='アカウントがそろった翌週、広く使われるライブラリに重大な脆弱性が見つかりました。「どのサーバーに入っていますか」という質問に、台帳では答えられません。312 台は、Systems Manager からも見えませんでした。ロールが付いていなかったのです。',
 fig=dict(title='全台を|見える状態|にして集める',
  groups=[('acct', '各アカウント', 0, 0, 2, 2), ('acct', '運用アカウント', 3, 0, 4, 2)],
  nodes=dict(d=('iam', '標準のホスト管理', 'ロールを個別に付けない', 0, 0), e=('ec2', 'EC2', 'SSM Agent', 0, 1), o=('onprem', '店舗のサーバー', '登録して管理', 0, 2), i=('ci-list', 'インベントリ', 'アプリ・パッケージ', 1, 1), c=('config', 'AWS Config', '変化の履歴', 1, 2), r=('ssm', 'データの同期', '', 2, 1), s=('s3', '集約バケット', '', 3, 1), g=('gluecatalog', '表の定義', '', 3, 0), a=('athena', 'Athena', '版で検索', 4, 1), q=('quick', '一覧の画面', '', 4, 0)),
  edges=[('d', 'e', 1, ''), ('e', 'i', 2, ''), ('o', 'i', None, ''), ('i', 'r', None, ''), ('i', 'c', 3, ''), ('r', 's', 4, ''), ('s', 'g', None, ''), ('s', 'a', 5, ''), ('a', 'q', None, '')],
  steps=['標準のホスト管理の設定で、EC2 を自動で管理の対象にします。', 'エージェントが、アプリ・パッケージ・ネットワークの設定などを集めます。', 'AWS Config で記録すると、いつ変わったかも分かります。', 'すべてのアカウントとリージョンの情報を、1 つのバケットに同期します。', '「この版が入ったサーバー」を、1 つのクエリで探します。']),
 code=dict(title='|全台から集めて同期|する', sec='AWS CloudFormation ・ Systems Manager', cap='12 時間ごとに集め、集約バケットに送るもの（StackSets で配る）', lang='yaml',
  src='''GatherInventory:
  Type: AWS::SSM::Association
  Properties:
    Name: AWS-GatherSoftwareInventory
    Targets:
      - Key: InstanceIds
        Values: [ "*" ]
    ScheduleExpression: rate(12 hours)
    Parameters:
      applications: [ Enabled ]
      services: [ Enabled ]
      networkConfig: [ Enabled ]
InventorySync:
  Type: AWS::SSM::ResourceDataSync
  Properties:
    SyncName: org-inventory
    SyncType: SyncToDestination
    S3Destination:
      BucketName: minato-inventory
      BucketRegion: ap-northeast-1
      SyncFormat: JsonSerDe''', marks=[(7, '"*"', 'アカウントの中の、すべての管理ノードです。後から増えた物も入ります。'), (8, '12 hours', '集める間隔です。'), (14, 'ResourceDataSync', '各アカウントの情報を、1 つのバケットに送り続けます。')]),
 table=dict(title='「何があるか」を知る、|4 つのしくみ|', cols=['知りたいこと', 'しくみ', '見える範囲'], rows=[('サーバーの中のソフトウェア', 'SSM インベントリ', 'EC2・オンプレミスの中'), ('AWS のリソースの設定と履歴', 'AWS Config', 'リソースの外側と変化'), ('どこに何があるかの検索', 'Resource Explorer', 'リージョンをまたぐ検索'), ('既知の脆弱性', 'Amazon Inspector', 'EC2・ECR・Lambda'), ('だれが変えたか', 'CloudTrail', 'API の記録')], hi=0),
 quiz=[('65 のアカウントの EC2 とオンプレミスのサーバーについて、入っているパッケージの版を集め、SQL で検索したい。運用の手間を最小にするには、どうするか。',
  [('SSM インベントリで集め、リソースデータの同期で 1 つの S3 バケットに送り、Athena で検索する', '用意された機能だけで、アカウントをまたいで集められます。'), ('各サーバーに cron を置き、結果をメールで送る', '新しいサーバーで漏れ、集計も手作業です。'), ('AWS Config だけで、オンプレミスのパッケージを直接調べる', 'パッケージの情報は、SSM インベントリが集めます。'), ('CloudTrail の記録から、パッケージの版を探す', 'サーバーの中のソフトウェアは、記録されません。')]),
  ('EC2 の 1 台が、Systems Manager の管理ノードに出てこない。SSM Agent は動いている。インスタンスプロファイルはなく、標準のホスト管理の設定も有効でない。サブネットからは NAT で外へ出られる。何を直すか。',
  [('標準のホスト管理の設定を有効にするか、AmazonSSMManagedInstanceCore を持つロールを付ける', 'エージェントが Systems Manager と話す権限がありません。'), ('セキュリティグループで、受信の 22 番を開ける', 'エージェントは外向きに通信するので、受信の許可は要りません。'), ('キーペアを作り直す', 'Systems Manager は、キーペアを使いません。'), ('インスタンスを、パブリックサブネットに移す', 'NAT で外へ出られるので、場所は原因ではありません。')])]),

dict(skill='2.3.1', wrong='アカウントごとにパッチを当てる', right='組織で 1 つのポリシーにする',
 need='1,240 台に、検証してから順番に、同じ決まりでパッチを当てたい',
 L=[('users', '65 チーム', ''), ('ssm', '予定が 65 個', ''), ('ci-warn', '適用率 61%', '')], Lc=['決まりがばらばら', '新しいサーバーは対象外'],
 R=[('orgs', '② パッチポリシー', '組織で 1 つ'), ('ci-code', '検証', '毎週水曜'), ('ci-check', '本番', '7 日後')], Rc=['適用率 98%', '一度に 10% ずつ'],
 prob='パッチの適用率は 61% で、あるチームは検証せずに本番へ当て、伝票の発行が 3 時間止まった',
 key='「複数アカウントのパッチを、1 か所で」→ Quick Setup のパッチポリシー',
 kw=('組織全体のパッチの予定と基準を、まとめて管理したい', 'Systems Manager のパッチポリシー', 'メンテナンスウィンドウは、1 つのアカウントとリージョンごと'),
 story='台帳ができ、どのサーバーが古いかが分かりました。適用率は 61% です。65 のチームが、それぞれの予定で当てていたからです。物流のチームは、検証せずに本番へ当て、伝票の発行を 3 時間止めたことがありました。',
 fig=dict(title='|検証で当てて|から、本番へ進む',
  groups=[('acct', '運用アカウント', 0, 0, 1, 2), ('acct', 'NonProd', 2, 0, 2, 2), ('acct2', 'Prod', 3, 0, 4, 2)],
  nodes=dict(b=('ci-list', 'ベースライン', '重大は 0 日・ほかは 7 日', 0, 0), p=('ssm', 'パッチポリシー', 'OU で指定', 0, 1), s=('ssm', 'スキャン', '毎日', 1, 0), d=('ssm', '適用', '', 1, 1), n=('ec2', '検証の台', '水曜 2 時', 2, 1), t=('ci-check', '動作の確認', '', 2, 2), a=('ec2', '本番の 10%', '次の水曜', 3, 1), z=('ec2', '残り', '10% ずつ', 4, 1), h=('alb', '外して戻す', '前後のフック', 3, 0), c=('securityhub', '適用の状況', '', 4, 2), w=('cloudwatch', 'アラーム', '', 3, 2)),
  edges=[('b', 'p', 1, ''), ('p', 'd', None, ''), ('p', 's', None, ''), ('d', 'n', 2, ''), ('n', 't', None, ''), ('n', 'a', 3, ''), ('h', 'a', None, ''), ('a', 'z', 4, ''), ('w', 'a', None, 'dash'), ('z', 'c', 5, '')],
  steps=['OS ごとに、承認する種類と、待つ日数を決めます。', '検証の OU に、水曜の夜に当てます。', '7 日後に、本番の 10% へ当てます。負荷分散から外し、確かめてから戻します。', '失敗の割合が上限を超えなければ、10% ずつ進めます。', '結果は、組織で 1 つの画面に集まります。']),
 code=dict(title='|承認の決まり|をコードで書く', sec='AWS CloudFormation ・ パッチベースライン', cap='Amazon Linux 2023 の、重大なものと普通のものを分けたもの', lang='yaml',
  src='''Baseline:
  Type: AWS::SSM::PatchBaseline
  Properties:
    Name: al2023-minato
    OperatingSystem: AMAZON_LINUX_2023
    ApprovalRules:
      PatchRules:
        - ApproveAfterDays: 0
          ComplianceLevel: CRITICAL
          PatchFilterGroup:
            PatchFilters:
              - { Key: CLASSIFICATION, Values: [ Security ] }
              - { Key: SEVERITY, Values: [ Critical ] }
        - ApproveAfterDays: 7
          ComplianceLevel: HIGH
          PatchFilterGroup:
            PatchFilters:
              - { Key: CLASSIFICATION, Values: [ Security, Bugfix ] }
    RejectedPatches: [ "kernel-livepatch*" ]
    RejectedPatchesAction: BLOCK''', marks=[(8, '0', '重大なセキュリティのパッチは、出た日に承認します。'), (14, '7', 'ほかは 7 日待ちます。問題のあるパッチを避けるためです。'), (19, 'Rejected', '当てない物を決めます。BLOCK なら、依存する物としても入れません。')]),
 table=dict(title='パッチの当て方を、|対象|で選ぶ', cols=['方法', '範囲', '向く場面'], rows=[('パッチポリシー', '組織・OU・複数のリージョン', '標準（推奨）'), ('メンテナンスウィンドウ', '1 アカウント・1 リージョン', 'ほかの作業と同じ時間に行う'), ('今すぐパッチ', '選んだノード', '緊急'), ('AWS-RunPatchBaselineWithHooks', '選んだノード', '前後に自分の処理を入れる'), ('Image Builder', 'AMI', '入れ替えるサーバー')], hi=0),
 quiz=[('50 のアカウントと 3 つのリージョンの EC2 に、同じ基準と予定でパッチを当て、状況を 1 か所で見たい。新しいアカウントも対象にする。管理する設定を最小にするには、どうするか。',
  [('Systems Manager の Quick Setup で、OU を対象にしたパッチポリシーを作る', '1 つの設定で、複数のアカウントとリージョンに効きます。'), ('各アカウントの各リージョンに、メンテナンスウィンドウを作る', '150 個の設定を管理することになります。'), ('Lambda から SSH で、全台に接続する', '鍵と接続の管理が増えます。'), ('AWS Config ルールで、パッチを当てる', 'ルールは評価するもので、パッチの予定は管理しません。')]),
  ('自動スケーリングのグループの EC2 にパッチを当てた。翌日、台数が増えると、新しいサーバーのパッチが古かった。どうするか。',
  [('Image Builder でパッチ済みの AMI を定期的に作り、起動テンプレートを更新して入れ替える', '新しいサーバーは AMI から作られるので、元を直します。'), ('スケールインを止める', '台数が増えるときの版は、変わりません。'), ('パッチのスキャンの回数を増やす', '見つけるだけで、AMI は古いままです。'), ('インスタンスの種類を大きくする', 'パッチには関係しません。')])]),

dict(skill='2.3.3', wrong='起動のときだけ設定する', right='決めた間隔で状態を合わせる',
 need='サーバーのソフトウェアの設定を、手で変えられても、決めた状態に戻したい',
 L=[('ci-code', '起動スクリプト', '最初の 1 回'), ('ec2', 'サーバー', '半年で変化'), ('ci-warn', '設定が 9 種類', '')], Lc=['手で直して戻さない', '再起動で壊れる'],
 R=[('git', '設定の文書', ''), ('ssm', '③ State Manager', '30 分ごと'), ('ci-check', '設定は 1 種類', '')], Rc=['ずれは自動で戻る', '新しい台にも適用'],
 prob='同じ役割の 84 台に 9 種類の設定があり、再起動した 6 台だけが、古い接続先につながった',
 key='「サーバーの設定を、望ましい状態に保つ」→ State Manager の関連付け（Ansible・Chef・DSC も実行できる）',
 kw=('OpsWorks の代わりに、設定を維持したい', 'State Manager（AWS-ApplyAnsiblePlaybooks など）', '1 回だけの実行は Run Command'),
 story='パッチはそろいましたが、店舗連携の 84 台で障害が続きます。起動のときのスクリプトは 1 回しか動かず、その後は担当者が手で直していました。前は OpsWorks で管理していましたが、サービスの終了で外したままになっていたのです。',
 fig=dict(title='|文書を正本|にして、くり返し合わせる',
  groups=[('acct', '運用アカウント', 0, 0, 2, 2), ('acct2', 'Prod', 3, 0, 4, 2)],
  nodes=dict(g=('git', 'Playbook', '承認つき', 0, 1), s=('s3', '版つきの置き場', '', 1, 1), m=('ssm', 'State Manager', '30 分ごと', 2, 1), ps=('ssm', 'パラメータ', '環境ごとの値', 2, 0), t=('ci-list', '対象のタグ', 'Role=store-link', 2, 2), e=('ec2', '84 台', '', 3, 1), n=('ec2', '新しい台', '起動ですぐ適用', 3, 0), h=('users', '手での変更', '', 3, 2), c=('ci-check', '結果', '合格・不合格', 4, 1), a=('sns', '不合格を通知', '', 4, 2)),
  edges=[('g', 's', 1, ''), ('s', 'm', None, ''), ('ps', 'm', None, ''), ('t', 'm', None, ''), ('m', 'e', 2, ''), ('m', 'n', 3, ''), ('h', 'e', 4, 'bad'), ('e', 'c', 5, ''), ('c', 'a', None, '')],
  steps=['設定の変更は、Git の承認を通して置き場に入れます。', 'タグの付いたサーバーに、30 分ごとに当てます。同じ状態なら、何も変えません。', '新しいサーバーには、起動してすぐ当てます。', '手で変えられても、次の実行で元に戻ります。', '合わなかったサーバーは、結果に残って知らせます。']),
 code=dict(title='|文書・対象・間隔|を結ぶ', sec='AWS CloudFormation ・ State Manager', cap='Ansible の設定を、タグの付いたサーバーに当て続けるもの', lang='yaml',
  src='''StoreLinkConfig:
  Type: AWS::SSM::Association
  Properties:
    AssociationName: store-link-config
    Name: AWS-ApplyAnsiblePlaybooks
    Targets:
      - Key: tag:Role
        Values: [ store-link ]
    ScheduleExpression: rate(30 minutes)
    MaxConcurrency: "20%"
    MaxErrors: "5%"
    ComplianceSeverity: HIGH
    Parameters:
      SourceType: [ S3 ]
      SourceInfo:
        - !Sub '{"path":"https://${Bkt}.s3.amazonaws.com/v42/"}'
      PlaybookFile: [ site.yml ]
      InstallDependencies: [ "True" ]
      Check: [ "False" ]''', marks=[(5, 'Ansible', 'Chef のレシピなら AWS-ApplyChefRecipes です。'), (11, '5%', '5% を超えて失敗したら、残りには進みません。'), (19, 'Check', 'True にすると、変えずに差だけを調べます。')]),
 table=dict(title='Systems Manager を、|動く回数|で選ぶ', cols=['機能', '動き方', '向く場面'], rows=[('Run Command', 'その場で 1 回', '調査・緊急の変更'), ('State Manager', '決めた間隔でくり返す', '設定の維持'), ('Maintenance Windows', '決めた時間帯に', '止まってよい時間の作業'), ('Automation', '手順を順番に', 'AWS の API を使う作業'), ('Session Manager', '人が入る', 'SSH の代わりの調査')], hi=1),
 quiz=[('OpsWorks で管理していた Chef のレシピがある。EC2 に、これからも 1 時間ごとに当て続けたい。設定のサーバーは持ちたくない。どうするか。',
  [('State Manager で、AWS-ApplyChefRecipes の文書を 1 時間ごとの関連付けにする', 'Chef のサーバーなしで、レシピをくり返し当てられます。'), ('OpsWorks のスタックを、新しいリージョンに作る', 'OpsWorks は終了しています。'), ('ユーザーデータに、レシピの実行を書く', '標準では、最初の起動のときにしか動きません。'), ('Run Command で、レシピを 1 回当てる', 'その後のずれは、戻りません。')]),
  ('State Manager の関連付けを、500 台に当てる。設定に誤りがあったとき、全台に広がる前に止めたい。どの値を設定するか。',
  [('MaxConcurrency で同時の台数を、MaxErrors で止める失敗の数を決める', '少しずつ進め、失敗が続けば残りに進みません。'), ('ScheduleExpression を、短くする', '間隔が短くなり、誤りがくり返し当たります。'), ('ComplianceSeverity を、CRITICAL にする', '結果の重大さの表示で、実行は止まりません。'), ('対象のタグを、増やす', '範囲の話で、失敗したときに止まりません。')])]),

dict(skill='2.3.4', wrong='基準の確認を年 1 回行う', right='毎日評価し、自動で直す',
 need='入れてよいソフトウェアと必ず要る設定を、全台で毎日確かめ、外れたら直したい',
 L=[('users', '監査', '年 1 回'), ('ci-file', '確認の表', '1,240 台'), ('ci-warn', '禁止の物が 57 台', '')], Lc=['11 か月は不明', '直したかも不明'],
 R=[('ssm', '④ 適合の記録', '毎日'), ('config', '評価', ''), ('ssm', '自動の修復', '')], Rc=['57 台が 0 台', '例外は期限つき'],
 prob='年 1 回の監査で、サポートの切れたデータベースの部品が 57 台から見つかり、うち 9 台は本番だった',
 key='「禁止のソフトウェア・必須のエージェント」→ Config のマネージドルール（インベントリを使う）＋ 自動の修復',
 kw=('EC2 に、禁止のアプリが入っていないかを評価', 'ec2-managedinstance-applications-blacklisted', 'インベントリの収集と、Config での記録が前提'),
 story='設定が保たれるようになり、監査の季節が来ました。確認の表には、「禁止のソフトウェアなし」と書く欄があります。実際に調べると、サポートの切れた部品が 57 台から見つかりました。去年の監査の後に、だれかが入れたのです。',
 fig=dict(title='評価から|修復まで|をつなぐ',
  groups=[('acct', '各アカウント', 0, 0, 3, 2), ('acct', '監査アカウント', 4, 0, 4, 2)],
  nodes=dict(e=('ec2', 'サーバー', '', 0, 1), i=('ci-list', 'インベントリ', 'アプリの一覧', 1, 0), p=('ssm', 'パッチの状態', '', 1, 1), x=('ci-tool', '社内の確認', '独自の項目', 1, 2), c=('config', 'Config ルール', '禁止・必須', 2, 0), k=('ssm', 'SSM の適合', '1 つにまとめる', 2, 1), r=('ssm', '自動の修復', '外す・入れる', 3, 0), q=('users', '本番は承認', '', 3, 1), t=('ci-doc', '例外の表', '期限つき', 3, 2), a=('securityhub', '組織の一覧', '', 4, 1)),
  edges=[('e', 'i', 1, ''), ('e', 'p', None, ''), ('e', 'x', None, ''), ('i', 'c', 2, ''), ('p', 'k', 3, ''), ('x', 'k', None, ''), ('c', 'r', 4, ''), ('r', 'a', 5, ''), ('k', 'q', None, ''), ('q', 'a', None, '')],
  steps=['サーバーの中の情報を、毎日集めます。', '禁止の一覧と必須の一覧を、Config ルールで評価します。', 'パッチの状態と、社内の独自の項目は、SSM のコンプライアンスにまとめます。', '外れた物は、ランブックで直します。本番は、承認してから動かします。', '組織の全体を、監査アカウントで見ます。監査の資料にもなります。']),
 code=dict(title='|禁止の一覧と修復|を組にする', sec='AWS CloudFormation ・ AWS Config', cap='サポートの切れた部品を見つけ、外すもの', lang='yaml',
  src='''NoOldDb:
  Type: AWS::Config::ConfigRule
  Properties:
    ConfigRuleName: no-unsupported-db
    InputParameters: { applicationNames: "mysql56-server" }
    Scope:
      ComplianceResourceTypes:
        - AWS::SSM::ManagedInstanceInventory
    Source: { Owner: AWS, SourceIdentifier:
      EC2_MANAGEDINSTANCE_APPLICATIONS_BLACKLISTED }
FixOldDb:
  Type: AWS::Config::RemediationConfiguration
  Properties:
    ConfigRuleName: !Ref NoOldDb
    TargetType: SSM_DOCUMENT
    TargetId: Remove-OldDb
    Automatic: false
    Parameters:
      InstanceId: { ResourceValue: { Value: RESOURCE_ID } }
      AutomationAssumeRole:
        StaticValue: { Values: [ !GetAtt FixRole.Arn ] }''', marks=[(8, 'Inventory', 'SSM インベントリの情報を、Config で記録しておきます。'), (10, 'BLACKLISTED', '必ず要る物は、APPLICATIONS_REQUIRED です。'), (17, 'false', '本番では、人が確かめてから実行します。検証では true にします。')]),
 table=dict(title='守れているかの確認を、|対象|で選ぶ', cols=['確かめる物', 'しくみ', '直し方'], rows=[('禁止・必須のアプリ', 'Config のマネージドルール', 'SSM Automation'), ('パッチ', 'SSM のコンプライアンス', 'パッチポリシー'), ('設定の維持', 'State Manager の結果', '次の実行で戻る'), ('社内の独自の項目', 'カスタムのコンプライアンス項目', 'Run Command'), ('買ったライセンスの数', 'License Manager', '起動を止める')], hi=0),
 quiz=[('すべての EC2 に、決められたセキュリティのエージェントが入っているかを毎日評価し、ない物には自動で入れたい。どうするか。',
  [('インベントリを Config で記録し、必須アプリのマネージドルールで評価して、SSM Automation で入れる', '評価と修復を、用意された機能でつなげられます。'), ('GuardDuty で、エージェントのないサーバーを探す', '怪しい動きを見つけるもので、ソフトウェアの有無は評価しません。'), ('AMI にエージェントを入れるだけにする', '後から消された物や、古い AMI のサーバーを見つけられません。'), ('CloudTrail で、パッケージの削除を探す', 'サーバーの中のコマンドは、記録されません。')]),
  ('Config のルール ec2-managedinstance-applications-required を付けたが、EC2 が 1 台も評価されない。Config は、すべての EC2 インスタンスを記録している。何が足りないか。',
  [('SSM のインベントリの収集と、AWS::SSM::ManagedInstanceInventory の記録', 'このルールは、インベントリの情報を評価します。'), ('CloudWatch エージェントの導入', '指標とログのためのもので、このルールには使いません。'), ('EC2 の詳細モニタリング', '指標の間隔が変わるだけです。'), ('Config の適合パック', '複数のルールをまとめるもので、1 つのルールの評価には要りません。')])]),

dict(skill='2.3.K1', wrong='手順書を人が読んで行う', right='ランブックで手順を実行する',
 need='よくある 86 の作業を、だれが行っても同じ結果で、記録が残る形にしたい',
 L=[('ci-doc', '手順書', '86 本'), ('users', '担当者', '強い権限'), ('ci-warn', '手順の飛ばし', '年 14 件')], Lc=['1 回 45 分', '画面の記録なし'],
 R=[('ssm', '⑤ ランブック', '版つき'), ('ci-check', '承認', '本番だけ'), ('iam', '専用のロール', '')], Rc=['1 回 6 分', '全アカウントで実行'],
 prob='ディスクを広げる作業で、スナップショットを取る手順が飛ばされ、失敗したときに 2 時間前まで戻った',
 key='「手順書を自動化・承認つき・複数アカウント」→ Systems Manager Automation のランブック',
 kw=('AWS の API と、サーバーの中の作業を、順番に行う', 'Systems Manager Automation', 'AWS が用意したランブックを先に探す'),
 story='基準の修復で、初めてランブックを使いました。すると担当者が、86 本の手順書を見せてくれました。いちばん多いのは、ディスクを広げる作業です。先月は、最初のスナップショットを飛ばして失敗し、2 時間前のデータまで戻りました。',
 fig=dict(title='|手順・権限・記録|を、1 つにまとめる',
  groups=[('acct', '運用アカウント', 0, 0, 2, 2), ('acct2', '対象のアカウント', 3, 0, 4, 2)],
  nodes=dict(a=('cloudwatch', 'アラーム', '空き 10%', 0, 0), u=('users', '担当者', '実行の権限だけ', 0, 1), e=('eventbridge', '自動の開始', '', 1, 0), r=('ssm', 'ランブック', '版 7', 1, 1), g=('git', '元のコード', '', 1, 2), p=('ci-check', '承認', '本番だけ', 2, 1), l=('iam', '実行のロール', '必要な操作だけ', 3, 0), s=('ebs', '1. 保存', 'スナップショット', 3, 1), x=('ebs', '2. 広げる', '', 4, 1), f=('ec2', '3. 中で反映', 'Run Command', 4, 2), h=('cloudtrail', '記録', '', 2, 2)),
  edges=[('a', 'e', None, ''), ('e', 'r', 1, ''), ('u', 'r', None, ''), ('g', 'r', None, ''), ('r', 'p', 2, ''), ('p', 's', 3, ''), ('l', 's', None, ''), ('s', 'x', 4, ''), ('x', 'f', 5, ''), ('p', 'h', None, '')],
  steps=['空きが 10% を切ると、ランブックが始まります。人が始めることもできます。', '本番では、承認を待ちます。', '対象のアカウントのロールで動きます。担当者は、強い権限を持ちません。', 'スナップショットが終わるまで、次に進みません。飛ばせません。', 'サーバーの中で、ファイルシステムを広げます。']),
 code=dict(title='手順書を、|飛ばせない手順|にする', sec='Systems Manager ・ Automation ランブック', cap='保存してから、ディスクを広げるもの', lang='yaml',
  src='''schemaVersion: "0.3"
assumeRole: "{{ RoleArn }}"
parameters: { RoleArn: {type: String}, VolumeId: {type: String},
  SizeGiB: {type: Integer} }
mainSteps:
  - name: snapshot
    action: aws:executeAwsApi
    inputs: { Service: ec2, Api: CreateSnapshot,
      VolumeId: "{{ VolumeId }}" }
    outputs: [ { Name: Id, Selector: $.SnapshotId, Type: String } ]
  - name: waitSnapshot
    action: aws:waitForAwsResourceProperty
    onFailure: Abort
    inputs: { Service: ec2, Api: DescribeSnapshots,
      SnapshotIds: ["{{ snapshot.Id }}"],
      PropertySelector: "$.Snapshots[0].State",
      DesiredValues: [ completed ] }
  - name: grow
    action: aws:executeAwsApi
    inputs: { Service: ec2, Api: ModifyVolume,''' + '\n      VolumeId: "{{ VolumeId }}", Size: "{{ SizeGiB }}" }', marks=[(2, 'assumeRole', '担当者の権限ではなく、決めたロールで動きます。'), (12, 'waitForAws', '保存が終わるまで待ちます。自作の待ち時間は要りません。'), (13, 'Abort', '保存できなければ、広げる手順に進みません。')]),
 table=dict(title='手順の自動化を、|作業の中身|で選ぶ', cols=['しくみ', '得意なこと', '例'], rows=[('SSM Automation', '運用の手順・承認・複数アカウント', 'ディスクの拡張・AMI の更新'), ('Run Command', 'サーバーの中のコマンド', 'ログの取得'), ('Step Functions', '多くのサービス・長い流れ・多数の並列', '業務の処理・大量の片付け'), ('EventBridge Scheduler', '決めた時刻に、API を 1 つ呼ぶ', '夜間に止める'), ('Lambda', '独自の判断', '通知の文を作る')], hi=0),
 quiz=[('運用の手順を自動化する。AWS の API の呼び出し、サーバーの中のコマンド、本番だけの承認があり、20 のアカウントで実行する。担当者には、EC2 の変更の権限を渡さない。どうするか。',
  [('Systems Manager Automation のランブックを作り、aws:approve と実行用のロールを使う', '承認・コマンド・複数アカウントの実行が、用意されています。'), ('担当者に管理者のロールを渡し、手順書を直す', '強い権限を渡さない要件に合わず、飛ばしも防げません。'), ('CloudFormation のスタックで、手順を表す', '状態を作るもので、手順と承認の流れには向きません。'), ('cron で、シェルスクリプトを動かす', '承認も、アカウントをまたぐ権限も、自分で作ることになります。')]),
  ('このランブックは、担当者が始めると EC2 の権限の不足で失敗する。担当者は、ランブックを始める権限だけを持つ。何を直すか。',
  [('assumeRole で、必要な権限を持つロールを指定する', '指定がないと、始めた人の権限で動きます。'), ('担当者に、AdministratorAccess を付ける', '必要のない権限まで渡します。'), ('onFailure を Continue にする', '失敗を無視するだけで、作業は行われません。'), ('schemaVersion を 2.2 にする', '2.2 は Command の文書の形です。')], 'mainSteps: [ { name: grow, action: aws:executeAwsApi } ]')]),

dict(skill='2.3.2', wrong='1 つの関数で全部を回す', right='手順と処理を分ける',
 need='65 のアカウントの 48 万個のスナップショットを、止まっても続きから片付けたい',
 L=[('lambda', '1 つの関数', '30 分で停止'), ('ci-loop', '最初から', ''), ('ci-warn', '同じ物を 2 回', '')], Lc=['途中が分からない', '並べられない'],
 R=[('sfn', '⑥ 手順', '状態を持つ'), ('lambda', '小さな関数', '1 組 100 個'), ('ci-check', '失敗だけ再実行', '')], Rc=['48 万個を 52 分', '確認してから消す'],
 prob='古いスナップショットを消す関数が、30 分の上限で毎回止まり、4 か月で 1 割しか終わらなかった',
 key='「多数の対象・長い時間・一部の失敗」→ Step Functions の分散マップ ＋ 小さな Lambda',
 kw=('数十万の項目を並列に処理し、失敗した分だけやり直す', 'Step Functions の Map（分散モード）', '1 つの関数のコードで続きから、なら Lambda durable functions'),
 story='ランブックは、保存を必ず取ります。そのため、古いスナップショットが 48 万個まで増えました。片付けの関数を書きましたが、毎回 30 分で止まり、次の日は最初から数え直します。4 か月たっても、1 割しか終わりませんでした。',
 fig=dict(title='|手順は外|に、判断は関数に置く',
  groups=[('acct', '運用アカウント', 0, 0, 3, 2), ('acct2', '65 のアカウント', 4, 0, 4, 2)],
  nodes=dict(t=('eventbridge', '予定', '毎週日曜', 0, 1), l=('lambda', '一覧を作る', '', 1, 0), s=('s3', '対象の一覧', '48 万行', 1, 1), m=('sfn', '分散マップ', '同時に 200', 2, 1), a=('users', '件数の承認', '', 1, 2), f=('lambda', '1 組を処理', '100 個', 3, 1), r=('ci-loop', '再試行', '間隔を広げる', 3, 0), x=('s3', '失敗の一覧', '', 2, 2), d=('ebs', '削除', 'ごみ箱に 7 日', 4, 1), i=('iam', '片付けのロール', 'タグで限定', 4, 0)),
  edges=[('t', 's', 1, ''), ('l', 's', None, ''), ('s', 'a', 2, ''), ('s', 'm', 3, ''), ('m', 'f', 4, ''), ('f', 'r', None, ''), ('f', 'd', 5, ''), ('i', 'd', None, ''), ('m', 'x', 6, '')],
  steps=['毎週、消す候補の一覧を作り、S3 に置きます。', '件数がいつもより多いときは、人が確かめます。', '一覧を 100 個ずつに分け、同時に処理します。', '関数は、1 組だけを受け持つので、上限にかかりません。', '消した物は、ごみ箱に 7 日残します。残す印のある物は消しません。', '失敗した組は一覧に残り、その分だけやり直せます。']),
 code=dict(title='|分散マップ|で、多数を並べる', sec='AWS Step Functions ・ ステートマシンの定義', cap='S3 の一覧を 100 個ずつ、同時に 200 組まで処理するもの', lang='json',
  src='''"CleanUp": {
  "Type": "Map",
  "ItemReader": {
    "Resource": "arn:aws:states:::s3:getObject",
    "ReaderConfig": { "InputType": "CSV",
      "CSVHeaderLocation": "FIRST_ROW" },
    "Parameters": { "Bucket": "minato-ops", "Key": "old.csv" } },
  "ItemBatcher": { "MaxItemsPerBatch": 100 },
  "MaxConcurrency": 200,
  "ToleratedFailurePercentage": 5,
  "ItemProcessor": {
    "ProcessorConfig": { "Mode": "DISTRIBUTED",
      "ExecutionType": "STANDARD" },
    "StartAt": "Delete",
    "States": { "Delete": { "Type": "Task", "End": true,
      "Resource": "arn:aws:states:::lambda:invoke",
      "Parameters": { "FunctionName": "delete-snapshots",
        "Payload.$": "$" },
      "Retry": [ { "ErrorEquals": ["States.TaskFailed"],
        "BackoffRate": 2, "JitterStrategy": "FULL" } ] } } },
  "End": true }''', marks=[(9, '200', '同時の数です。相手の API の制限に合わせます。'), (10, '5', '失敗が 5% を超えたら、全体を止めます。'), (12, 'DISTRIBUTED', 'INLINE では、同時に 40 までです。')]),
 table=dict(title='長い処理のしくみを、|書き方|で選ぶ', cols=['しくみ', '時間', '向く場面'], rows=[('Lambda 1 つ', '1 回 30 分まで', '小さな処理'), ('Lambda durable functions', '最長 1 年', 'コードのまま、続きから進める'), ('Step Functions 標準', '最長 1 年', '多くのサービスをつなぐ・図で見る'), ('Step Functions の分散マップ', '同時に 1 万まで', 'S3 の一覧・多数の項目'), ('CodeBuild・AWS Batch', '長い・重い計算', 'コンテナで動かす')], hi=3),
 quiz=[('S3 の一覧にある 50 万のリソースのタグを、週 1 回直す。1 件 1 秒かかる。一部が失敗しても続け、失敗した分だけをやり直したい。サーバーは管理しない。どうするか。',
  [('Step Functions の Map を分散モードで使い、Lambda に小さな組で渡す', '多くの並列の処理と、失敗した分のやり直しができます。'), ('1 つの Lambda 関数で、タイムアウトを最大にして回す', '50 万秒かかるので、30 分の上限を超えます。'), ('Map をインラインのモードで使う', '同時の数と、1 回の実行の履歴の上限にかかります。'), ('常に動く EC2 で、スクリプトを動かす', 'サーバーの管理が要ります。')]),
  ('Lambda 関数が、EventBridge から非同期で呼ばれ、EC2 の作成とタグ付けを行う。ときどき同じ EC2 が 2 台できる。どうするか。',
  [('イベントの ID を冪等性のキーにし、処理済みかを確かめて、RunInstances には ClientToken を渡す', '同じイベントが 2 回届いても、結果が 1 つになります。'), ('Lambda のメモリを増やす', '速くなるだけで、2 回届くことは防げません。'), ('タイムアウトを短くする', '途中で切れてやり直しが増え、悪くなることがあります。'), ('デッドレターキューを付ける', '失敗したイベントを残すもので、重複は防げません。')])]),

dict(skill='2.3.K2', wrong='API を休まず呼び続ける', right='制限と続きを考えて呼ぶ',
 need='多くのアカウントに API を呼ぶ自動化を、アプリの動きに影響させずに終えたい',
 L=[('ci-code', '自作の道具', '同時に 500'), ('ci-warn', '制限の超過', ''), ('autoscaling', '本番の台数', '増やせない')], Lc=['最初の 1,000 件だけ', '同じ枠を取り合う'],
 R=[('sdk', '⑦ SDK の再試行', '間隔を調整'), ('ci-list', '最後まで読む', ''), ('eventbridge', '変化で動く', '')], Rc=['超過は 0 件', '見に行く回数は 1/40'],
 prob='自作の道具が EC2 の API を休まず呼び、制限を使い切ったため、本番の自動スケーリングが 25 分動かなかった',
 key='「ThrottlingException・RequestLimitExceeded」→ 間隔を広げる再試行 ＋ ジッター ＋ 呼ぶ回数を減らす',
 kw=('API の呼び出しが、制限で失敗する', 'SDK の再試行（standard・adaptive）と、イベントでの検知', '結果が足りないなら、ページネーションの漏れ'),
 story='片付けが速くなり、同じ考えで「使われていない EC2 を探す道具」も作りました。ところが動かした日に、本番の台数が増えなくなりました。API の呼び出しの制限は、同じアカウントの、同じリージョンの全員で共有しているのです。',
 fig=dict(title='|呼ぶ回数を減らし|、断られたら待つ',
  groups=[('acct', '運用アカウント', 0, 0, 2, 2), ('acct2', 'Prod', 3, 0, 4, 2)],
  nodes=dict(c=('ci-code', '自動化のコード', '', 0, 1), k=('sdk', 'AWS SDK', '再試行・ページ', 1, 1), j=('ci-loop', '待ってやり直す', 'ばらつきつき', 1, 0), e=('eventbridge', '変化の知らせ', '', 1, 2), q=('sqs', '順番待ち', '同時の数を絞る', 2, 2), s=('sts', '短い権限', '', 2, 1), a=('ci-warn', 'API の制限', '全員で共有', 3, 1), o=('autoscaling', '自動スケーリング', '影響なし', 4, 0), r=('ec2', 'EC2', '', 4, 1), m=('cloudwatch', '使用量の監視', '80% で通知', 3, 0), n=('config', '状態の写し', '読み取りはここへ', 3, 2)),
  edges=[('c', 'k', 1, ''), ('k', 's', None, ''), ('s', 'a', 2, ''), ('k', 'j', 3, ''), ('a', 'r', None, ''), ('a', 'm', 4, ''), ('n', 'q', 5, 'dash'), ('q', 'e', None, 'dash'), ('r', 'o', None, '')],
  steps=['SDK を使い、署名・再試行・続きの読み取りを任せます。', '対象のアカウントの短い権限で、API を呼びます。', '断られたら、間隔を広げ、ばらつきを加えて待ちます。', '制限の使用量を監視し、足りなければ引き上げを申請します。', '何度も見に行く代わりに、変化の知らせと、AWS Config の記録を使います。']),
 code=dict(title='|再試行・続き・待つ|を SDK に任せる', sec='Python ・ boto3', cap='止まった EC2 を最後まで探し、AMI を作って待つもの', lang='python',
  src='''import boto3
from botocore.config import Config

cfg = Config(retries={"mode": "adaptive", "total_max_attempts": 8})
ec2 = boto3.client("ec2", config=cfg)

pages = ec2.get_paginator("describe_instances").paginate(
    Filters=[{"Name": "instance-state-name", "Values": ["stopped"]}],
    PaginationConfig={"PageSize": 100})

for page in pages:
    for res in page["Reservations"]:
        for i in res["Instances"]:
            iid = i["InstanceId"]
            ami = ec2.create_image(
                InstanceId=iid, Name=f"keep-{iid}")["ImageId"]
            ec2.get_waiter("image_available").wait(
                ImageIds=[ami],
                WaiterConfig={"Delay": 30, "MaxAttempts": 60})
            print(iid, ami)''', marks=[(4, 'adaptive', '断られ方に合わせて、送る速さも落とします。標準は standard です。'), (7, 'paginator', '続きがある間、最後まで読みます。'), (17, 'waiter', '決めた間隔で確かめ、終わるまで待ちます。')]),
 table=dict(title='API の失敗を、|直し方|で分ける', cols=['失敗', '意味', '直し方'], rows=[('Throttling・RequestLimitExceeded', '速く呼びすぎ', '間隔を広げて再試行・回数を減らす'), ('AccessDenied', '権限がない', '再試行しない。ポリシーを直す'), ('結果が足りない', '続きを読んでいない', 'ページネーション'), ('作った直後に見つからない', '反映に時間がかかる', 'waiter で待つ'), ('LimitExceeded（数の上限）', 'クォータに達した', '引き上げの申請')], hi=0),
 quiz=[('EC2 の状態を 10 秒ごとに DescribeInstances で確かめる道具が 30 個ある。RequestLimitExceeded が増え、ほかの自動化も失敗する。根本から直すには、どうするか。',
  [('EventBridge で EC2 の状態の変化のイベントを受け、変わったときだけ動かす', '見に行く呼び出しが、なくなります。'), ('確かめる間隔を、5 秒にする', '呼び出しが倍になります。'), ('再試行の待ち時間をなくす', 'さらに制限にかかります。'), ('IAM のポリシーに、DescribeInstances を足す', '権限の問題ではなく、回数の問題です。')]),
  ('次のコードで、サーバーの台帳を作った。2,400 台あるのに、台帳には 1,000 台しかない。エラーは出ない。原因はどれか。',
  [('1 回の結果に上限があり、NextToken を使って続きを読んでいない', 'paginator を使うと、最後まで読めます。'), ('SDK の再試行の回数が足りない', '失敗なら、エラーになります。'), ('EC2 のクォータが 1,000 台である', '2,400 台が、すでに動いています。'), ('IAM で、1,000 台だけを許可している', 'DescribeInstances は、台数で許可を分けられません。')], 'r = ec2.describe_instances(MaxResults=1000)')])]
SERVICES = [('ssm', 'AWS Systems Manager', '台帳・パッチ・設定の維持・手順の自動化'), ('config', 'AWS Config', '設定の記録・評価・修復の開始'), ('lambda', 'AWS Lambda', '小さな判断と処理'), ('sfn', 'AWS Step Functions', '手順・再試行・多数の並列'), ('eventbridge', 'Amazon EventBridge', '変化と時刻で、自動化を始める'), ('sdk', 'AWS SDK', '再試行・続きの読み取り・待つ処理'), ('athena', 'Amazon Athena', '集めた台帳を、SQL で検索'), ('orgs', 'AWS Organizations', '組織全体に、同じ運用を配る')]
SOURCES = [D + x for x in ('systems-manager/latest/userguide/systems-manager-inventory.html|Systems Manager：インベントリ', 'systems-manager/latest/userguide/patch-manager-policies.html|Patch Manager：パッチポリシー', 'systems-manager/latest/userguide/systems-manager-state.html|Systems Manager：State Manager', 'systems-manager/latest/userguide/systems-manager-automation.html|Systems Manager：Automation', 'systems-manager/latest/userguide/managed-instances-default-host-management.html|標準のホスト管理の設定', 'config/latest/developerguide/ec2-managedinstance-applications-blacklisted.html|Config：禁止アプリのルール', 'step-functions/latest/dg/state-map-distributed.html|Step Functions：分散マップ', 'lambda/latest/dg/durable-functions.html|Lambda durable functions', 'sdkref/latest/guide/feature-retry-behavior.html|AWS SDK：再試行の動き', 'ec2/latest/devguide/ec2-api-throttling.html|EC2：API の制限')]
