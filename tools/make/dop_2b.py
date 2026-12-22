# -*- coding: utf-8 -*-
"""DOP-C02 分野2 その2（タスク 2.2：アカウントの作成・登録・保護の自動化）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-2b', task='2.2', title='アカウントの自動化', part_title='分野2 その2', task_ja='複数アカウント・複数リージョンの環境で、アカウントの作成・登録・保護を自動化する',
 hero=('アカウントを、', '最初から正しく作る'), hero_sub='AWS Organizations・AWS Control Tower・AFT・Amazon EventBridge・AWS IAM・AWS Security Hub・Amazon GuardDuty',
 intro='リソースは、コードで作れるようになりました。次は、それを入れるアカウントです。みなと商店グループには 46 のアカウントがあり、作り方も守り方もばらばらです。このデッキでは、分け方、作成の自動化、登録の後の仕上げ、ほかの組織からの移管、組織の制限、ルートの管理、セキュリティのサービスの一括の有効化を扱います。',
 how_title='アカウントは、|分ける・作る・守る|の順に決める',
 how=[('1. 分ける', 'blue', 'orgs:組織|OU の設計 -> controltower:着地点|共通のアカウント', ['役割と環境で、アカウントを分けます。', '制限の同じ物を、同じ OU に入れます。', '管理アカウントでは、何も動かしません。']),
      ('2. 作る', 'purple', 'git:申請|コード -> codepipeline:作成|自動', ['申請を、Git の変更として受けます。', '作った後の仕上げも、自動で行います。', '今あるアカウントも、同じ形に登録します。']),
      ('3. 守る', 'green', 'orgs:SCP|できる範囲 -> securityhub:検出|一括で有効', ['組織のポリシーで、範囲を決めます。', 'メンバーのルートの鍵をなくします。', '検出のサービスは、委任管理者で見ます。'])],
 how_note='「新しいアカウントにも自動で」が問われたら、OU に付けるもの（SCP・Control Tower の制御・StackSets・Security Hub の中央設定）を選びます。アカウントごとの設定は、増えるたびに漏れます。',
 goal='申請から 35 分で、守られたアカウント', back='7 の間違いを直した構成',
 zones=[('管理アカウント', 'blue', 1, ['①orgs:OU の設計|役割と環境', '⑤orgs:SCP|できる範囲', '⑥iam:ルートの管理|鍵をなくす']),
        ('作成の流れ', 'purple', 1, ['②git:申請|コードで受ける', '③eventbridge:仕上げ|作成の後に', '④orgs:移管|直接の移動']),
        ('各アカウント', 'green', 1, ['②controltower:標準の設定|記録・制御', '⑦guardduty:検出|自動で有効', '⑦securityhub:集約|1 か所で見る'])],
 links=['a>d', 'd>g', 'e>h'],
 goal_note='みなと商店グループの組織の完成図です。左から、管理アカウント、作成の流れ、各アカウントです。番号は、このあとのケースの番号と同じです。',
 closing=('手で直さず、', '作り方を直す'),
 rules=[('制限は、OU に付ける', 'アカウントに付けると、増えるたびに漏れる'), ('作成の終わりは、仕上げの終わり', '上限の引き上げや権限の割り当てまで、自動で行う'), ('日常の作業を、管理アカウントで行わない', '委任管理者のアカウントに分ける')],
 next='次は「分野2 その3・運用の自動化」（タスク 2.3）',
 terms={'OU': 'AWS Organizations で、アカウントをまとめる単位', 'ランディングゾーン': '記録や権限の基準をそろえた、複数アカウントの土台', 'SCP': 'サービスコントロールポリシー。メンバーアカウントでできることの上限を決める', 'RCP': 'リソースコントロールポリシー。リソースにアクセスできる人の上限を決める', 'AFT': 'Account Factory for Terraform。Git の変更で、Control Tower のアカウントを作るしくみ', '委任管理者': '管理アカウントに代わって、サービスを組織全体で管理するアカウント', 'ライフサイクルイベント': 'Control Tower が、アカウントの作成などの完了を知らせるイベント', '許可セット': 'IAM Identity Center で、アカウントでの権限を決めるひな形', '外部 ID': '別の会社にロールを引き受けさせるときに、なりすましを防ぐ合言葉', 'ルートユーザー': 'アカウントを作ったときの、すべての権限を持つ利用者'})
CASES = [
dict(skill='2.2.K1', wrong='部署ごとにアカウントを分ける', right='役割と環境で分ける',
 need='障害や誤操作の影響を小さくし、同じ制限を同じ場所に付けたい',
 L=[('orgs', '部署の OU', '11 個'), ('ec2', '開発と本番が同居', ''), ('ci-warn', '制限を付けられない', '')], Lc=['組織変更で全部移動', '例外だらけの SCP'],
 R=[('orgs', '① 役割の OU', ''), ('ci-check', '本番の OU', '厳しい制限'), ('ci-code', '検証の OU', '自由に試す')], Rc=['制限は OU に 1 回', '部署が変わっても同じ'],
 prob='部署の名前で OU を作ったため、組織変更のたびに 46 のアカウントを動かし、制限の例外が 37 件になった',
 key='「アカウントの分け方」→ 環境と役割で OU を作り、部署や費用はタグで分ける',
 kw=('本番と開発で、違う制限をかけたい', '環境ごとの OU に SCP を付ける', '管理アカウントには SCP が効かないので、何も動かさない'),
 story='リソースの作り方は決まりました。大阪の環境を入れるアカウントを作ろうとして、どの OU に入れるかで意見が割れました。いまの OU は「営業部」「物流部」のように、部署の名前です。営業部の中に、本番も開発も入っています。',
 fig=dict(title='|制限が同じ物|を、同じ OU に入れる',
  groups=[('n', 'AWS Organizations', 0, 0, 4, 2)],
  nodes=dict(m=('orgs', '管理アカウント', '請求と組織だけ', 0, 1), s=('shield', 'Security OU', '監査・ログ', 1, 0), i=('vpcsvc', 'Infrastructure OU', '通信・ツール', 1, 1), w=('ecs', 'Workloads OU', '', 1, 2), sl=('s3', 'ログの保管', '', 2, 0), au=('securityhub', '監査', '委任管理者', 3, 0), p=('ci-check', 'Prod', '厳しい制限', 2, 2), n=('ci-code', 'NonProd', '', 3, 2), nw=('tgw', 'ネットワーク', '', 2, 1), t=('codepipeline', 'ツール', '', 3, 1), sb=('ci-tool', 'Sandbox OU', '費用の上限', 4, 1), su=('ci-warn', 'Suspended OU', 'すべて拒否', 4, 2)),
  edges=[('m', 's', 1, ''), ('m', 'i', 2, ''), ('m', 'w', 3, ''), ('s', 'sl', None, ''), ('sl', 'au', None, ''), ('i', 'nw', None, ''), ('nw', 't', None, ''), ('w', 'p', None, ''), ('p', 'n', None, ''), ('t', 'sb', 4, '')],
  steps=['記録と監査は、専用のアカウントに分けます。本番の担当者も、記録を消せません。', '共通のネットワークとツールは、別の OU にします。', 'アプリは、本番とそれ以外で OU を分けます。アプリごとに 1 アカウントです。', '自由に試す場所と、閉じる予定の物の場所も作ります。']),
 code=dict(title='OU を、|コード|で作る', sec='AWS CloudFormation ・ AWS Organizations', cap='本番の OU を作り、タグの方針と制限を付けるもの', lang='yaml',
  src='''Workloads:
  Type: AWS::Organizations::OrganizationalUnit
  DeletionPolicy: Retain
  Properties: { Name: Workloads, ParentId: !Ref RootId }
Prod:
  Type: AWS::Organizations::OrganizationalUnit
  DeletionPolicy: Retain
  Properties: { Name: Prod, ParentId: !Ref Workloads }
ProdLimits:
  Type: AWS::Organizations::Policy
  Properties:
    Name: prod-limits
    Type: SERVICE_CONTROL_POLICY
    TargetIds: [ !Ref Prod ]
    Content:
      Version: "2012-10-17"
      Statement:
        - Effect: Deny
          Action: [ organizations:LeaveOrganization ]
          Resource: "*"''', marks=[(3, 'Retain', 'スタックを消しても、OU は残します。'), (13, 'SERVICE_CONTROL', '上限を決めるだけで、権限は与えません。'), (14, 'TargetIds', 'OU に付けるので、入ったアカウントのすべてに効きます。')]),
 table=dict(title='分ける理由と、|使うしくみ|', cols=['分けたい物', 'しくみ', '理由'], rows=[('本番と開発', 'アカウントと OU', '影響の範囲・制限が違う'), ('アプリごと', 'アカウント', '上限と費用が分かれる'), ('記録と監査', '専用のアカウント', '消されない・見る人が違う'), ('部署・プロジェクト', 'タグ・コストカテゴリ', '組織変更で変わる'), ('チームの権限', '許可セット', '人の異動で変わる')], hi=0),
 quiz=[('46 のアカウントを、Organizations で管理する。本番には厳しい制限、開発には緩い制限をかけたい。部署の名前は、年に 2 回変わる。OU をどう作るか。',
  [('本番・本番以外・セキュリティ・共通基盤のように、役割と環境で作り、部署はタグで表す', '制限を OU に付けられ、部署が変わっても移動が要りません。'), ('部署の名前で作り、例外を SCP に書き足す', '組織変更のたびに移動し、例外も増えます。'), ('1 つの OU に全部入れ、アカウントごとに SCP を付ける', '新しいアカウントで漏れます。'), ('OU を作らず、IAM ポリシーだけで制限する', '各アカウントの管理者が、変えられます。')]),
  ('組織のルートに、特定のリージョン以外を拒否する SCP を付けた。メンバーアカウントでは効いているが、管理アカウントでは、ほかのリージョンも使える。なぜか。',
  [('SCP は、管理アカウントには効かない', 'だから、管理アカウントではワークロードを動かしません。'), ('SCP の反映に、30 日かかる', '反映は、すぐに行われます。'), ('管理アカウントにも、同じ SCP を直接付ける必要がある', '直接付けても、効きません。'), ('管理アカウントには、AWS Config が必要である', 'SCP の効き方には関係しません。')])]),

dict(skill='2.2.1', wrong='申請のたびに手で作る', right='Git の変更で自動で作る',
 need='申請から 1 時間以内に、標準の設定が済んだアカウントを渡したい',
 L=[('users', '申請書', ''), ('controltower', '画面で作成', '47 項目'), ('ci-warn', '9 日かかる', '')], Lc=['設定の漏れ', '理由が残らない'],
 R=[('git', '② 申請のコード', '承認つき'), ('codepipeline', 'AFT', '自動'), ('controltower', 'アカウント', '35 分')], Rc=['申請の履歴が残る', '追加の設定も同じ流れ'],
 prob='新しいアカウントを画面で作り、47 項目を手で設定するため、渡すまでに 9 日かかり、毎回 2〜3 項目が漏れた',
 key='「Git でアカウントの作成と設定を管理」→ Control Tower の AFT（または AFC）',
 kw=('Terraform と Git で、アカウントの作成を自動化', 'Account Factory for Terraform（AFT）', '画面から選ぶだけなら、Account Factory Customization（AFC）'),
 story='OU が決まり、さっそく口コミのチームから申請が来ました。担当者は、Control Tower の画面でアカウントを作り、手順書を見ながら 47 項目を設定します。ほかの仕事の合間なので 9 日かかり、VPC の設定が 1 つ漏れていました。',
 fig=dict(title='|申請の承認|が、作成の始まりになる',
  groups=[('acct', 'AFT 管理アカウント', 1, 0, 3, 2), ('acct', '新しいアカウント', 4, 0, 4, 2)],
  nodes=dict(r=('git', '申請', 'プルリクエスト', 0, 1), ap=('users', '承認', '基盤チーム', 0, 0), p=('codepipeline', '申請の処理', '', 1, 1), q=('sqs', '順番待ち', '', 1, 2), af=('controltower', 'Account Factory', 'OU に登録', 2, 1), g=('codebuild', '全体の設定', '全アカウント', 3, 0), c=('codebuild', '個別の設定', '種類ごと', 3, 2), v=('vpcsvc', 'ネットワーク', '', 4, 0), b=('config', '標準の設定', '記録・制御', 4, 1), m=('cloudwatch', '監視・予算', '', 4, 2)),
  edges=[('ap', 'r', None, ''), ('r', 'p', 1, ''), ('p', 'q', None, ''), ('p', 'af', 2, ''), ('af', 'g', 3, ''), ('af', 'c', 4, ''), ('af', 'b', None, ''), ('g', 'v', None, ''), ('c', 'm', None, '')],
  steps=['チームが、アカウントの名前と種類を書いたコードを、プルリクエストで送ります。', '承認されると、Control Tower がアカウントを作り、指定の OU に登録します。', '全アカウントに共通の設定を当てます。', '「Web アプリ用」のような種類ごとの設定を当てます。後から設定を変えても、同じ流れで配れます。']),
 code=dict(title='アカウントの申請を、|コード|で書く', sec='Terraform ・ aft-account-request', cap='口コミのチームの本番のアカウントを頼むもの', lang='hcl',
  src='''module "review_prod" {
  source = "./modules/aft-account-request"

  control_tower_parameters = {
    AccountEmail              = var.review_prod_email
    AccountName               = "review-prod"
    ManagedOrganizationalUnit = "Prod (ou-ab12-prod0001)"
    SSOUserEmail              = var.review_owner_email
    SSOUserFirstName          = "Review"
    SSOUserLastName           = "Owner"
  }
  account_tags = {
    App = "review", Env = "prod", CostCenter = "1204"
  }
  change_management_parameters = {
    change_requested_by = "review-team"
    change_reason       = "口コミの新規サービス"
  }
  account_customizations_name = "web-app"
}''', marks=[(7, 'OrganizationalUnit', '入れる OU です。ここの SCP と制御が、最初から効きます。'), (15, 'change_management', 'だれが、なぜ頼んだかが、履歴に残ります。'), (19, 'web-app', '種類ごとの設定の名前です。ネットワークと監視が入ります。')]),
 table=dict(title='アカウントの作り方を、|チームの道具|で選ぶ', cols=['方法', '使い方', '向く場面'], rows=[('Control Tower の画面', '手で入力', 'はじめの数個'), ('Account Factory（Service Catalog）', '製品として起動・API', '申請の画面とつなぐ'), ('AFC', '画面で、設計図を選ぶ', 'CloudFormation の標準がある'), ('AFT', 'Git ＋ Terraform', '多くのアカウントを、コードで管理'), ('Organizations の CreateAccount', 'API だけ', 'Control Tower を使わない。設定は自分で')], hi=3),
 quiz=[('Control Tower を使っている。アカウントの作成と、作った後の設定を、Terraform のコードと Git の承認で管理したい。自分で作る物を減らすには、どうするか。',
  [('Account Factory for Terraform（AFT）を導入し、申請と設定をリポジトリで管理する', '申請の処理・登録・追加の設定の流れが、用意されています。'), ('Lambda で Organizations の CreateAccount を呼び、残りは手で行う', 'Control Tower への登録と設定が、自動になりません。'), ('1 つのアカウントを複製する', 'アカウントの複製の機能はありません。'), ('CloudFormation StackSets だけを使う', '設定は配れますが、アカウントの作成と登録は行いません。')]),
  ('AFT の追加の設定（customizations）を変え、46 のアカウントに反映したい。反映の前に、何が変わるかだけを確かめたい。どうするか。',
  [('設定を適用するステートマシンを、plan だけの指定（plan_only）で実行する', 'terraform plan の結果だけを出し、何も変えません。'), ('本番の 1 つのアカウントに、先に適用する', '確かめる前に、本番が変わります。'), ('AFT を消して、入れ直す', '差は分からず、管理も止まります。'), ('Control Tower のランディングゾーンを更新する', 'ランディングゾーンの更新で、追加の設定の差は分かりません。')])]),

dict(skill='2.2.1 2.2.2', wrong='作成が終わりだと考える', right='完了のイベントで仕上げる',
 need='アカウントの作成の後に要る社内の作業を、漏れなく自動で行いたい',
 L=[('controltower', '作成', '完了'), ('users', '残り 8 作業', '思い出したら'), ('ci-warn', '上限で停止', '')], Lc=['権限の割り当て忘れ', '監視に入っていない'],
 R=[('controltower', '作成', ''), ('eventbridge', '③ 完了のイベント', ''), ('sfn', '8 作業', '自動')], Rc=['6 分で終わる', '失敗は通知'],
 prob='新しいアカウントの Lambda の同時実行の上限を引き上げ忘れ、公開の初日に要求の 4 割が失敗した',
 key='「アカウント作成の後に、自動で作業」→ Control Tower のライフサイクルイベント ＋ EventBridge',
 kw=('Control Tower で新しいアカウントができたら、処理を始める', 'CreateManagedAccount のイベントを EventBridge で受ける', '管理アカウントで受け、別のアカウントのバスに渡す'),
 story='アカウントは 35 分で届くようになりました。それでも、公開の初日に口コミのアプリが止まりました。新しいアカウントの Lambda の上限は小さく、引き上げの申請が要ったのです。このような「作った後の作業」が、8 つありました。',
 fig=dict(title='|作成の完了|を、仕上げの始まりにする',
  groups=[('acct', '管理アカウント', 0, 0, 1, 2), ('acct', 'ツールアカウント', 2, 0, 4, 2)],
  nodes=dict(c=('controltower', 'Control Tower', '作成の完了', 0, 1), e=('eventbridge', 'ルール', 'SUCCEEDED だけ', 1, 1), b=('eventbridge', '共通のバス', '組織だけ許可', 2, 1), s=('sfn', '仕上げの流れ', '', 3, 1), q=('ci-tool', '上限の引き上げ', 'Service Quotas', 3, 0), i=('idc', '権限の割り当て', 'チームの許可セット', 4, 0), m=('cloudwatch', '監視に登録', '', 4, 1), v=('ci-list', '台帳に登録', '', 3, 2), n=('sns', '担当者に通知', '', 4, 2)),
  edges=[('c', 'e', 1, ''), ('e', 'b', 2, ''), ('b', 's', 3, ''), ('s', 'q', None, ''), ('s', 'i', None, ''), ('s', 'm', 4, ''), ('s', 'v', None, ''), ('s', 'n', 5, '')],
  steps=['Control Tower が、作成が終わったことをイベントで知らせます。', '管理アカウントでは、受けて渡すだけにします。', '共通のバスから、仕上げの流れを始めます。', '上限の引き上げ、権限の割り当て、監視への登録などを同時に進めます。', '全部終わったら、チームに知らせます。失敗した作業も、ここで分かります。']),
 code=dict(title='|作成の成功|だけを受け取る', sec='Amazon EventBridge ・ イベントパターン', cap='Control Tower で新しいアカウントの作成が成功したときだけ始めるもの', lang='json',
  src='''{
  "source": ["aws.controltower"],
  "detail-type": ["AWS Service Event via CloudTrail"],
  "detail": {
    "eventName": ["CreateManagedAccount"],
    "serviceEventDetails": {
      "createManagedAccountStatus": {
        "state": ["SUCCEEDED"],
        "organizationalUnit": {
          "organizationalUnitName": ["Prod", "NonProd"]
        }
      }
    }
  }
}''', marks=[(3, 'via CloudTrail', 'Control Tower のイベントは、CloudTrail を通して届きます。'), (5, 'CreateManaged', '新しい作成です。設定の更新は UpdateManagedAccount です。'), (8, 'SUCCEEDED', '失敗のときは FAILED です。別のルールで、担当者に知らせます。')]),
 table=dict(title='作った後の仕上げを、|始め方|で分ける', cols=['仕上げ', 'しくみ', '新しいアカウント'], rows=[('同じスタックを配る', 'StackSets の自動デプロイ', '自動'), ('禁止と検出', 'OU の SCP・制御', '自動'), ('API の作業（上限・台帳）', 'ライフサイクルイベント ＋ Step Functions', '自動'), ('上限の引き上げの申請', 'Service Quotas のリクエストテンプレート', '自動（組織での作成のとき）'), ('人の権限', 'Identity Center の割り当て', 'イベントから行う')], hi=2),
 quiz=[('Control Tower で新しいアカウントができるたびに、社内の台帳への登録と、担当者の権限の割り当てを自動で行いたい。どうするか。',
  [('EventBridge で CreateManagedAccount の成功のイベントを受け、Step Functions の流れを始める', '作成の完了を、確実に始まりとして使えます。'), ('毎朝、Lambda でアカウントの一覧を比べる', '最大で 1 日遅れ、比べるしくみも作ることになります。'), ('AWS Config で、新しいアカウントのリソースを記録する', '記録はできますが、作業は始まりません。'), ('Control Tower の制御に、台帳の登録を加える', '制御は、設定の禁止や検出を行うものです。')]),
  ('この EventBridge のルールを、ツールアカウントに作った。Control Tower でアカウントを作っても、一度も動かない。パターンは正しい。原因はどれか。',
  [('ライフサイクルイベントは管理アカウントのバスに届くので、そこからツールアカウントに渡すルールが要る', 'イベントは、起きたアカウントとリージョンのバスに届きます。'), ('state を IN_PROGRESS にする必要がある', '完了を受け取るので、SUCCEEDED が正しい値です。'), ('EventBridge では、Control Tower のイベントを受けられない', '受けられます。'), ('Step Functions の種類を Express にする必要がある', 'ルールが動いていないので、先の種類は関係しません。')])]),

dict(skill='2.2.2', wrong='アカウントを独立させて移す', right='組織の間を直接移す',
 need='買収した会社の 19 のアカウントを、止めずに、守りの切れ目なく自分の組織へ移したい',
 L=[('orgs', '前の組織', ''), ('ci-warn', '独立の状態', '制限なし'), ('orgs', '自分の組織', '')], Lc=['支払い方法の登録', '守りのない時間'],
 R=[('orgs', '前の組織', ''), ('ci-check', '④ 直接の移管', '招待を承認'), ('controltower', '登録', '')], Rc=['独立の状態がない', '移る前に影響を調べる'],
 prob='最初の 1 つを組織から出したとき、支払い方法がなくて 2 日止まり、その間は SCP も記録も効かなかった',
 key='「別の組織へアカウントを移す」→ 直接の移管（招待を送り、承認する）',
 kw=('アカウントを、別の組織に移したい', 'AWS Organizations の直接の移管', '移る前に、aws:PrincipalOrgID と RAM の共有を確かめる'),
 story='新しいアカウントは、作るだけで仕上がるようになりました。次は、買収した「さざなみ雑貨」の 19 のアカウントです。1 つ目を試しに前の組織から外すと、独立したアカウントになり、支払い方法の登録を求められて止まりました。',
 fig=dict(title='|影響を調べて|から、直接移す',
  groups=[('n', '前の組織', 0, 0, 1, 2), ('n', 'みなと商店の組織', 2, 0, 4, 2)],
  nodes=dict(a=('ec2', 'アカウント', '19 個', 0, 1), z=('ci-search', '影響を調べる', '組織に頼る設定', 0, 0), p=('s3', '組織 ID の条件', '新旧の両方を許可', 1, 0), r=('ram', 'RAM の共有', '作り直す', 1, 2), i=('ci-chat', '招待', '新しい組織から', 2, 0), t=('orgs', '移行用の OU', '緩い SCP', 2, 1), c=('controltower', '登録', '自動の登録', 3, 1), pr=('ci-check', 'Prod OU', '', 4, 1), b=('costexplorer', '請求', '移った日から', 3, 2)),
  edges=[('z', 'a', 1, ''), ('a', 'p', None, ''), ('a', 'r', None, ''), ('i', 't', None, ''), ('a', 't', 2, ''), ('t', 'c', 3, ''), ('c', 'pr', 4, ''), ('c', 'b', None, '')],
  steps=['組織の ID を条件にしたポリシー、RAM の共有、委任管理者の設定を調べ、先に直します。', '新しい組織から招待を送り、アカウントの側で承認します。独立した状態にはなりません。', '緩い制限の OU で受け、動きを確かめます。', 'Control Tower に登録し、本番の OU に移します。']),
 code=dict(title='|招待して、承認する|', sec='AWS CLI ・ AWS Organizations', cap='影響を調べ、招待を送り、移行用の OU に入れるもの', lang='bash',
  src='''# 0. 組織の ID を条件にしたバケットを探す（移すアカウントで）
aws s3api list-buckets --query "Buckets[].Name" --output text |
tr '\\t' '\\n' | while read -r b; do
  aws s3api get-bucket-policy --bucket "$b" \\
    --query Policy --output text 2>/dev/null |
  grep -q "PrincipalOrgID" && echo "要確認: $b"
done

# 1. 招待を送る（新しい組織の管理アカウントで）
aws organizations invite-account-to-organization \\
  --target Id=444455556666,Type=ACCOUNT

# 2. 承認する（移すアカウントで）
aws organizations accept-handshake --handshake-id h-examplehs1

# 3. 移行用の OU に入れる（新しい組織の管理アカウントで）
aws organizations move-account --account-id 444455556666 \\
  --source-parent-id r-ab12 \\
  --destination-parent-id ou-ab12-landing1''', marks=[(6, 'PrincipalOrgID', '移ると組織の ID が変わり、許可から外れます。'), (10, 'invite', '前の組織から外す作業は、先に行いません。'), (19, 'landing', '緩い SCP の OU で受け、確かめてから移します。')]),
 table=dict(title='組織を移る前に、|変わる物|を確かめる', cols=['設定', '移るとどうなるか', '前もって行うこと'], rows=[('aws:PrincipalOrgID の条件', '前の組織の許可から外れる', '新旧の両方の ID を書く'), ('RAM の共有（組織だけ）', '共有が切れる', '共有を作り直す'), ('SCP・制御', '新しい組織のものに変わる', '移行用の OU で試す'), ('リザーブドインスタンス・Savings Plans', 'アカウントと一緒に移る', '割引の範囲が変わることを確かめる'), ('CloudTrail の組織の証跡', '前の組織の証跡から外れる', '新しい組織の証跡を確かめる')], hi=0),
 quiz=[('買収した会社の Organizations にある 19 のアカウントを、自社の組織に移す。独立した状態の間に制限が外れることと、支払い方法の登録は避けたい。どうするか。',
  [('自社の組織から各アカウントに招待を送り、アカウントの側で承認して、直接移す', '組織の間を直接移れるので、独立の状態がありません。'), ('先に前の組織から外し、独立させてから招待する', '支払い方法の登録が要り、その間は組織の制限が効きません。'), ('自社に新しいアカウントを作り、リソースをすべて作り直す', '移行と停止が要ります。'), ('2 つの組織を、VPC ピアリングでつなぐ', 'ネットワークの接続で、組織の管理は変わりません。')]),
  ('アカウントを新しい組織に移したら、前の組織のアカウントにある S3 のバケットを読めなくなった。IAM のロールとバケットの名前は変わっていない。原因はどれか。',
  [('バケットポリシーが aws:PrincipalOrgID で、前の組織だけを許可している', '移ると、アカウントの組織の ID が変わります。'), ('S3 のバケットのリージョンが変わった', '組織を移っても、リージョンは変わりません。'), ('IAM のロールの ARN が変わった', 'アカウントの番号も、ロールの ARN も変わりません。'), ('S3 のバージョニングが無効になった', '組織の移動では変わりません。')])]),

dict(skill='2.2.3', wrong='IAM ポリシーだけで制限する', right='SCP で組織の上限を決める',
 need='どのアカウントの管理者でも、記録の停止と、使わないリージョンの利用をできなくしたい',
 L=[('iam', '各アカウントの IAM', ''), ('users', '管理者', '変えられる'), ('ci-warn', '記録を停止', '')], Lc=['46 か所で管理', '海外で 312 台'],
 R=[('orgs', '⑤ SCP', 'OU に 1 つ'), ('users', '管理者', '変えられない'), ('ci-check', '自動化は例外', '')], Rc=['新規にも効く', '公開の流れは止めない'],
 prob='開発アカウントの管理者のキーが漏れ、使っていないリージョンで EC2 が 312 台起動された',
 key='「管理者でも、できないようにする」→ SCP（Deny ＋ 例外のロールの条件）',
 kw=('メンバーアカウントの管理者にも、禁止したい操作がある', 'SCP', '許可は与えない。IAM の許可も要る'),
 story='移管も終わり、アカウントは 65 になりました。その週、さざなみ雑貨の開発アカウントのキーが漏れました。攻撃者は、CloudTrail の証跡を止めてから、サンパウロで 312 台を起動しました。管理者のキーだったので、IAM では止められません。',
 fig=dict(title='|上から順に|、できることを絞る',
  groups=[('n', 'AWS Organizations', 0, 0, 2, 2), ('acct', 'メンバーアカウント', 3, 0, 4, 2)],
  nodes=dict(r=('orgs', 'ルートの SCP', '脱退・記録の停止', 0, 1), p=('orgs', 'Prod の SCP', '使うリージョン', 1, 1), t=('ci-code', '試す OU', '先に当てる', 1, 2), d=('cloudtrail', '拒否の記録', '困る人がいないか', 2, 2), u=('users', '管理者', 'AdministratorAccess', 3, 0), a=('iam', 'デプロイのロール', '例外に指定', 3, 1), x=('ci-warn', '拒否', '記録の停止', 4, 0), o=('ci-check', '許可', '公開は通る', 4, 1), s=('ci-check', '重なる部分だけ', 'SCP と IAM', 2, 1)),
  edges=[('t', 'd', 1, ''), ('r', 'p', 2, ''), ('p', 's', 3, ''), ('s', 'u', None, ''), ('s', 'a', None, ''), ('u', 'x', 4, 'bad'), ('a', 'o', 5, '')],
  steps=['新しい SCP は、試す OU に先に当て、拒否された操作を CloudTrail で確かめます。', 'ルートには、どこでも禁止することだけを付けます。', '本番の OU には、使うリージョンの制限などを足します。実際にできるのは、SCP と IAM の両方で許された操作だけです。', '管理者でも、記録は止められません。', '基盤のロールは条件で外し、公開の流れを止めません。']),
 code=dict(title='|例外のロール|を決めた SCP', sec='AWS Organizations ・ SCP', cap='使わないリージョンと記録の停止を、管理者にも禁じるもの', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [
    { "Sid": "OnlyJapan", "Effect": "Deny",
      "NotAction": [ "iam:*", "organizations:*", "sts:*",
        "route53:*", "cloudfront:*", "waf:*", "support:*",
        "globalaccelerator:*", "budgets:*" ],
      "Resource": "*",
      "Condition": { "StringNotEquals": {
        "aws:RequestedRegion":
          ["ap-northeast-1", "ap-northeast-3"] } } },
    { "Sid": "KeepLogs", "Effect": "Deny",
      "Action": [ "cloudtrail:StopLogging",
        "cloudtrail:DeleteTrail", "config:Stop*",
        "config:DeleteConfigurationRecorder",
        "guardduty:DeleteDetector" ],
      "Resource": "*",
      "Condition": { "ArnNotLike": { "aws:PrincipalArn":
        "arn:aws:iam::*:role/PlatformAdmin" } } }
  ]
}''', marks=[(5, 'NotAction', 'リージョンのないサービスは、対象から外します。外さないと、IAM も使えなくなります。'), (10, 'RequestedRegion', '東京と大阪以外への要求を、拒否します。'), (18, 'ArnNotLike', '基盤のチームのロールだけは、拒否しません。')]),
 table=dict(title='組織のポリシーを、|止める相手|で選ぶ', cols=['ポリシー', '止める相手', '例'], rows=[('SCP', '自分の組織の人とロール', '記録の停止・使わないリージョン'), ('RCP', '外の人も含む、リソースへのアクセス', '組織の外からの S3 の読み取り'), ('宣言型ポリシー', 'サービスの設定', 'AMI の公開を禁止・IMDSv2'), ('許可の境界', '1 つのロールの上限', '開発者が作るロール'), ('許可セット', '人の権限', '読み取りだけ')], hi=0),
 quiz=[('組織のすべてのメンバーアカウントで、管理者の権限を持つ人でも、CloudTrail を止められないようにしたい。基盤のロールだけは、作業のために外したい。どうするか。',
  [('ルートに SCP を付け、停止と削除を拒否し、aws:PrincipalArn の条件で基盤のロールを外す', 'メンバーアカウントの管理者にも効き、例外も決められます。'), ('各アカウントの IAM グループで、停止を拒否する', '管理者は、そのポリシーを外せます。'), ('AWS Config ルールで、停止を見つける', '止まった後に分かります。'), ('SCP で、CloudTrail の操作をすべて許可する', 'SCP は許可を与えず、停止も止まりません。')]),
  ('OU の SCP は FullAWSAccess だけである。その OU のアカウントの開発者が、S3 のバケットを作れない。IAM のポリシーには、EC2 の許可だけがある。なぜか。',
  [('SCP は上限を決めるだけなので、IAM での S3 の許可も要る', 'できるのは、SCP と IAM の両方で許された操作だけです。'), ('FullAWSAccess には、S3 が入っていない', 'すべての操作が入っています。'), ('SCP の反映に、24 時間かかる', '反映の遅れではなく、IAM の許可がありません。'), ('バケットを作れるのは、管理アカウントだけである', 'メンバーアカウントでも作れます。')])]),

dict(skill='2.2.3', wrong='65 個のルートの鍵を管理する', right='鍵をなくし中央で管理する',
 need='メンバーアカウントのルートの鍵をなくし、必要な作業だけを短い権限で行いたい',
 L=[('ci-key', '65 のルート', ''), ('ci-list', '金庫の紙', ''), ('ci-warn', 'MFA なし 23', '')], Lc=['パスワードの再発行', '何でもできる鍵'],
 R=[('iam', '⑥ 中央の管理', ''), ('ci-check', 'ルートの鍵なし', ''), ('ci-tool', '決まった作業だけ', '15 分')], Rc=['守る鍵が 1 つ', '作業は記録される'],
 prob='65 のアカウントのルートのうち 23 個に MFA がなく、2 個にはアクセスキーもあった',
 key='「メンバーアカウントのルートを使わせない」→ ルートアクセスの一元管理（認証情報の削除・AssumeRoot）',
 kw=('多数のアカウントの、ルートユーザーの管理を減らす', 'IAM のルートアクセスの一元管理', '管理アカウントのルートは残るので、MFA で守る'),
 story='SCP で、管理者の操作は絞れました。次に見つかったのは、もっと強い鍵です。65 のアカウントの、それぞれのルートユーザーです。パスワードは金庫の紙にあり、買収した会社の分には、MFA のない物もありました。',
 fig=dict(title='鍵を消し、|決まった作業だけ|行う',
  groups=[('acct', 'セキュリティのアカウント', 0, 0, 2, 2), ('acct', 'メンバーアカウント', 3, 0, 4, 2)],
  nodes=dict(a=('users', '担当者', 'IAM Identity Center', 0, 1), d=('iam', '委任管理者', '', 1, 1), s=('sts', 'AssumeRoot', '15 分・作業ごと', 2, 1), r=('ci-key', 'ルートの鍵', '削除済み', 3, 0), n=('ci-check', '新しいアカウント', '最初から鍵なし', 4, 0), b=('s3', 'バケット', '全員拒否を外す', 3, 1), q=('sqs', 'キュー', '全員拒否を外す', 3, 2), ct=('cloudtrail', '記録', '', 1, 2), w=('eventbridge', 'ルートの利用', 'すぐ通知', 4, 2)),
  edges=[('a', 'd', 1, ''), ('d', 's', 2, ''), ('d', 'ct', None, ''), ('s', 'r', 3, ''), ('s', 'b', 4, ''), ('s', 'q', None, ''), ('r', 'n', None, ''), ('q', 'w', 5, 'dash')],
  steps=['担当者は、セキュリティのアカウントに入ります。', '作業の種類を選び、15 分だけのルートの権限を受け取ります。', 'メンバーアカウントのルートのパスワードとキーを消します。新しいアカウントには、最初からありません。', '全員を拒否してしまったバケットの方針なども、この方法で直せます。', 'ルートが使われたら、すぐに知らせます。']),
 code=dict(title='|作業を絞った|ルートの権限を使う', sec='AWS CLI ・ IAM と STS', cap='一元管理を有効にし、だれも入れないバケットの方針を外すもの', lang='bash',
  src='''# 1. 組織で有効にする（管理アカウントで 1 回）
aws organizations enable-aws-service-access \\
  --service-principal iam.amazonaws.com
aws iam enable-organizations-root-credentials-management
aws iam enable-organizations-root-sessions

# 2. 1 つの作業だけの権限を受け取る
aws sts assume-root \\
  --target-principal 444455556666 \\
  --task-policy-arn \\
arn=arn:aws:iam::aws:policy/root-task/S3UnlockBucketPolicy \\
  --duration-seconds 900 > creds.json

# 3. 受け取った権限で、バケットの方針を消す
aws s3api delete-bucket-policy --bucket sazanami-orders''', marks=[(4, 'credentials', 'メンバーアカウントのルートの鍵を、まとめて消せるようになります。'), (11, 'S3Unlock', 'できるのは、バケットの方針を直す作業だけです。'), (12, '900', '長くて 15 分です。')]),
 table=dict(title='別のアカウントに入る、|5 つの方法|', cols=['方法', '使う人', '要点'], rows=[('IAM Identity Center', '社員', '許可セット・短い権限'), ('ロールの引き受け', '自動の処理・別のアカウント', '信頼ポリシーで相手を決める'), ('外部 ID つきのロール', '別の会社のサービス', 'なりすまし（混乱した代理）を防ぐ'), ('AssumeRoot', '限られた担当者', '決まった 5 種類の作業だけ'), ('IAM ユーザーのキー', '使わない', '漏れると長く使われる')], hi=3),
 quiz=[('65 のメンバーアカウントのルートユーザーの、パスワードと MFA の管理をなくしたい。ルートでしかできない作業は、必要なときだけ行えるようにする。どうするか。',
  [('IAM のルートアクセスの一元管理を有効にし、ルートの認証情報を削除して、必要なときは AssumeRoot を使う', '鍵がなくなり、作業は種類と時間を絞って行えます。'), ('65 個のパスワードを、Secrets Manager で管理する', '強い鍵が残ります。'), ('SCP で、ルートの全操作を拒否するだけにする', '鍵の管理が残り、必要な作業もできなくなります。'), ('ルートユーザーを、IAM ユーザーに変換する', '変換の機能はありません。')]),
  ('監視サービスの会社に、自社のアカウントの情報を読ませるロールを作る。その会社は、多くの顧客のロールを引き受ける。別の顧客が自社のロールの ARN を教えて、情報を読むことを防ぐには、どうするか。',
  [('信頼ポリシーに、自社だけの外部 ID（sts:ExternalId）の条件を付ける', '会社は顧客ごとに違う値を使うので、別の顧客の依頼では引き受けられません。'), ('ロールの名前を、長くする', 'ARN が知られれば、防げません。'), ('自社の IAM ユーザーのキーを渡す', '長く使う鍵が、社外に残ります。'), ('ロールの最大の時間を 12 時間にする', 'なりすましは防げず、使える時間が延びます。')])]),

dict(skill='2.2.4', wrong='検出を各アカウントで有効にする', right='組織でまとめて有効にする',
 need='65 のアカウントと 2 つのリージョンの検出を、漏れなく有効にし、1 か所で見たい',
 L=[('users', '各チーム', ''), ('guardduty', '有効 41 / 65', ''), ('ci-warn', '気付くまで 11 日', '')], Lc=['画面が 130 個', '新規は無効'],
 R=[('orgs', '⑦ 委任管理者', ''), ('securityhub', '自動で有効', '全アカウント'), ('detective', '調べる', '')], Rc=['65 / 65', '重大は 5 分で通知'],
 prob='漏れたキーの利用を GuardDuty が見つけていたが、有効だったのは別のアカウントで、気付くまで 11 日かかった',
 key='「全アカウントの検出を、まとめて有効に」→ 委任管理者 ＋ 自動の有効化 ＋ Security Hub の集約',
 kw=('新しいアカウントでも、GuardDuty を自動で有効にする', 'GuardDuty の委任管理者と自動の有効化', '1 か所で見るのは Security Hub、原因を追うのは Detective'),
 story='漏れたキーの件を振り返ると、GuardDuty が有効なのは、65 のうち 41 でした。有効だった所でも、画面を見る人がいませんでした。守りの道具を配るだけでなく、集めて、見る人を決める必要があります。',
 fig=dict(title='|検出を集め|、重大なものから動く',
  groups=[('acct', 'メンバーアカウント', 0, 0, 1, 2), ('acct', '監査アカウント（委任管理者）', 2, 0, 4, 2)],
  nodes=dict(g=('guardduty', 'GuardDuty', '怪しい動き', 0, 0), c=('config', 'Config・CSPM', '設定の違反', 0, 1), i=('inspector', 'Inspector', '脆弱性', 0, 2), n=('ci-check', '新しいアカウント', '自動で有効', 1, 0), h=('securityhub', 'Security Hub', '東京に集約', 2, 1), e=('eventbridge', '重大だけ', '', 3, 1), t=('sns', '担当者', '5 分以内', 4, 0), s=('sfn', '自動の対応', '隔離・鍵の無効化', 4, 1), d=('detective', 'Detective', '前後の動きを追う', 3, 2), sc=('servicecatalog', '標準の製品', '最初から合格', 1, 2)),
  edges=[('g', 'h', 1, ''), ('c', 'h', 2, ''), ('i', 'h', None, ''), ('g', 'n', None, 'dash'), ('i', 'sc', None, 'dash'), ('h', 'e', 3, ''), ('e', 't', None, ''), ('e', 's', 4, ''), ('h', 'd', 5, '')],
  steps=['怪しい動きと脆弱性を、すべてのアカウントで調べます。新しいアカウントでは、自動で有効になります。', '設定の違反も、同じ場所に集めます。', '2 つのリージョンの結果を、東京に集約します。', '重大なものだけを選び、知らせて、決まった対応を始めます。', '原因を調べるときは、Detective で前後の動きを追います。']),
 code=dict(title='組織で|まとめて有効|にする', sec='AWS CLI ・ GuardDuty と Security Hub CSPM', cap='委任管理者を決め、すべてのアカウントで自動で有効にするもの', lang='bash',
  src='''# 管理アカウントで：監査アカウントに任せる
aws guardduty enable-organization-admin-account \\
  --admin-account-id 222233334444
aws securityhub enable-organization-admin-account \\
  --admin-account-id 222233334444

# 監査アカウントで：全アカウントで有効にする（リージョンごと）
aws guardduty update-organization-configuration \\
  --detector-id "$DETECTOR" \\
  --auto-enable-organization-members ALL

# 監査アカウントで：リージョンを集約し、中央で設定する
aws securityhub create-finding-aggregator \\
  --region ap-northeast-1 \\
  --region-linking-mode SPECIFIED_REGIONS \\
  --regions ap-northeast-3
aws securityhub update-organization-configuration \\
  --no-auto-enable --auto-enable-standards NONE \\
  --organization-configuration ConfigurationType=CENTRAL''', marks=[(2, 'admin-account', '日常の作業を、管理アカウントで行わないためです。'), (10, 'ALL', '今あるアカウントも、新しいアカウントも対象です。NEW なら新しい分だけです。'), (19, 'CENTRAL', '基準を OU ごとの方針として配り、各アカウントでは変えられなくします。')]),
 table=dict(title='統制のサービスを、|時点|で並べる', cols=['時点', 'サービス', 'できること'], rows=[('作る前', 'SCP・RCP・CloudFormation Hooks', '基準に合わない操作を止める'), ('作るとき', 'Service Catalog・Control Tower', '最初から標準の形で作る'), ('作った後', 'AWS Config・Security Hub CSPM', '設定の違反を見つける'), ('動いている間', 'GuardDuty・Inspector', '怪しい動き・脆弱性を見つける'), ('起きた後', 'Detective・CloudTrail', '範囲と原因を調べる')], hi=3),
 quiz=[('Organizations のすべてのアカウントで GuardDuty を有効にし、今後できるアカウントでも自動で有効にしたい。管理アカウントでの日常の作業は避けたい。どうするか。',
  [('セキュリティ用のアカウントを委任管理者にし、メンバーの自動の有効化を ALL にする', '今あるアカウントにも新しいアカウントにも効き、作業は専用のアカウントで行えます。'), ('各アカウントの担当者に、有効にするよう頼む', '漏れが出て、新しいアカウントにも効きません。'), ('SCP で、GuardDuty の有効化を許可する', 'SCP は、サービスを有効にしません。'), ('管理アカウントだけで、GuardDuty を有効にする', '見えるのは、管理アカウントの動きだけです。')]),
  ('GuardDuty が、ある IAM ロールの怪しい利用を見つけた。そのロールが、過去 1 週間に、どこから、どのリソースに何をしたかを、図と時間の流れで調べたい。どのサービスを使うか。',
  [('Amazon Detective', 'CloudTrail や VPC フローログなどをまとめ、前後の動きを追えます。'), ('Amazon Inspector', '脆弱性を調べるものです。'), ('AWS Service Catalog', '承認した構成を配るものです。'), ('Amazon Macie', 'S3 の機密データを見つけるものです。')])])]
SERVICES = [('orgs', 'AWS Organizations', 'アカウントの管理・SCP・直接の移管'), ('controltower', 'AWS Control Tower', '標準の土台・制御・Account Factory'), ('eventbridge', 'Amazon EventBridge', '作成の完了を受けて、仕上げを始める'), ('idc', 'IAM Identity Center', '人の権限を、許可セットで割り当てる'), ('iam', 'AWS IAM', 'ルートアクセスの一元管理・ロール'), ('securityhub', 'AWS Security Hub', '検出の結果を、1 か所に集める'), ('guardduty', 'Amazon GuardDuty', '怪しい動きを見つける'), ('detective', 'Amazon Detective', '見つけた後に、範囲と原因を追う')]
SOURCES = [D + x for x in ('whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html|複数アカウントの組織の作り方', 'controltower/latest/userguide/aft-overview.html|Control Tower：AFT', 'controltower/latest/userguide/methods-of-provisioning.html|Control Tower：アカウントの作り方', 'controltower/latest/userguide/lifecycle-events.html|Control Tower：ライフサイクルイベント', 'organizations/latest/userguide/orgs_account_migration.html|Organizations：別の組織への移管', 'organizations/latest/userguide/orgs_manage_policies_scps.html|Organizations：SCP', 'IAM/latest/UserGuide/id_root-enable-root-access.html|IAM：ルートアクセスの一元管理', 'IAM/latest/UserGuide/confused-deputy.html|IAM：混乱した代理の問題', 'guardduty/latest/ug/guardduty_organizations.html|GuardDuty：組織での管理', 'securityhub/latest/userguide/central-configuration-intro.html|Security Hub CSPM：中央設定')]
