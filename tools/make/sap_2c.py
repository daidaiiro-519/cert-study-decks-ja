# -*- coding: utf-8 -*-
"""SAP-C03 分野2 その3（タスク 2.3：複数アカウントのガバナンス）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-2c', task='2.3', title='複数アカウントの統制', part_title='分野2 その3', task_ja='複数アカウントのガバナンスを設計する',
 hero=('アカウントを増やしても、', '同じ規則を保つ'), hero_sub='AWS Organizations・AWS Control Tower・Account Factory・SCP・RCP・AWS RAM・AWS Config・Security Hub・Amazon Inspector・Patch Manager',
 intro='みなと商店グループのアカウントは、買収した加工会社を含めて 40 になりました。アカウントごとに設定が違い、新しいアカウントの準備に 3 週間かかります。このデッキでは、組織の形を決める、記録とネットワークを 1 か所にまとめる、違反と脆弱性を自動で直す、の 3 つを扱います。',
 how_title='複数アカウントの統制は、|形・集約・是正|の順に作る',
 how=[('1. 組織の形', 'blue', 'orgs:OU|規則の単位 -> controltower:Control Tower|アカウントの作成', ['OU は、同じ規則を使うアカウントのまとまりで分けます。', 'アカウントは、規則が入った状態で自動で作ります。', 'SCP と RCP で、越えてはいけない上限を決めます。']),
      ('2. 集約', 'purple', 's3:ログの保管|専用のアカウント -> securityhub:検出結果|1 つの画面', ['操作の記録は、組織の証跡で全アカウントから集めます。', '生成 AI の入力と応答の記録も、同じ場所に集めます。', 'ネットワークは、AWS RAM で共有します。']),
      ('3. 是正', 'green', 'config:AWS Config|違反を検出 -> ssm:Systems Manager|自動で直す', ['設定の違反は、AWS Config が見つけます。', '直し方が決まっている違反は、自動で直します。', '脆弱性は Inspector、更新は Patch Manager です。'])],
 how_note='複数アカウントの問題では、「止める（SCP・RCP）」「見つける（Config・Security Hub）」「直す（Systems Manager）」のどれを求められているかを読み取ります。「作成を防ぐ」に、検出のサービスを選ぶと不正解です。',
 goal='規則の入ったアカウントを、自動で作る', back='7 の間違いを直した構成',
 zones=[('規則とアカウント', 'blue', 1, ['①controltower:Control Tower|アカウントの作成', '⑤orgs:SCP・RCP|権限の上限']),
        ('各アカウント', 'purple', 1, ['④ram:共有サブネット|AWS RAM', '③bedrock:Amazon Bedrock|呼び出しの記録', '⑦inspector:EC2・コンテナ|スキャンと更新']),
        ('専用アカウント', 'green', 1, ['②s3:ログアーカイブ|組織の証跡', '⑥config:AWS Config|違反の検出と是正', 'securityhub:Security Hub|結果をまとめる'])],
 links=['a>c', 'b>d', 'd>f', 'e>h'],
 goal_note='みなと商店グループの統制の完成図です。左から、規則とアカウント、各アカウント、専用アカウントです。番号は、このあとのケースの番号と同じです。',
 closing=('規則は組織に付け、', '違反は自動で直す'),
 rules=[('OU は規則の単位で分ける', '会社の部署の図ではなく、同じ SCP を使うまとまりにする'), ('止める・見つける・直すを分ける', 'SCP と RCP、Config、Systems Manager の役割を区別する'), ('セキュリティの運用は委任する', '管理アカウントは、組織の管理だけに使う')],
 next='次は「分野2 その4・規制とデータの保護」（タスク 2.4）',
 terms={'ランディングゾーン': '複数のアカウントを、安全な設定で始めるための土台', 'ガードレール': '全アカウントに適用する規則。Control Tower ではコントロールと呼ぶ', '組織の証跡': '組織の全アカウントの操作を、まとめて記録する CloudTrail の設定', '委任管理者': '管理アカウントの代わりに、サービスを組織の全体で管理するメンバーアカウント', '適合パック': 'AWS Config のルールと修復の設定をまとめて配るもの', 'OU': '組織単位。同じ規則を付けるアカウントのまとまり', 'パッチベースライン': '自動で適用してよい更新の条件を決めたもの', '共有サブネット': 'AWS RAM で、ほかのアカウントに使わせるサブネット'})
CASES = [
dict(skill='2.3.1', wrong='部署の図のまま OU を作る', right='規則の単位で OU を作る',
 need='新しいアカウントを、必要な規則とネットワークが入った状態で、1 日以内に渡したい',
 L=[('users', '部署ごとの OU', '4 階層'), ('ci-list', '手順書', '86 項目'), ('orgs', '新アカウント', '3 週間')], Lc=['組織変更のたびに移動', '設定の漏れが出る'],
 R=[('orgs', '規則ごとの OU', '本番・開発・隔離'), ('controltower', '① Account Factory', '自動で作成'), ('orgs', '新アカウント', '1 時間')], Rc=['同じ規則が必ず入る', '異動があっても変わらない'],
 prob='新しいアカウントの準備に 3 週間かかり、記録の設定が抜けたアカウントが 6 つ見つかった',
 key='「多数のアカウントを標準の設定で作る」→ AWS Control Tower ＋ Account Factory',
 kw=('規則の入ったアカウントを自動で作る', 'Control Tower の Account Factory', 'OU は部署でなく規則の単位'),
 story='分野2 では、ID と暗号化を整えました。その設定を、40 のアカウントに同じように入れる必要があります。いまは部署の図のとおりに OU を作り、アカウントの準備は 86 項目の手順書で行っています。',
 fig=dict(title='OU に規則を付け、|アカウントを作って入れる|',
  groups=[('sf', '管理アカウント', 0, 0, 1, 2), ('n', 'みなと商店の OU', 3, 0, 4, 2)],
  nodes=dict(q=('users', '申請', '名前・OU・用途', 0, 1), ct=('controltower', 'Account Factory', '', 1, 1), id=('idc', 'Identity Center', '権限の割り当て', 1, 0), c=('cfn', '追加の設定', 'AFC・StackSets', 2, 1), sec=('orgs', 'Security OU', 'ログ・監査', 3, 0), pr=('orgs', '本番 OU', '厳しい規則', 3, 1), dv=('orgs', '開発 OU', '費用の上限', 3, 2), a=('ecs', '新アカウント', '規則つき', 4, 1), q2=('orgs', '隔離 OU', '全操作を拒否', 4, 2)),
  edges=[('q', 'ct', 1, ''), ('ct', 'id', None, ''), ('ct', 'c', 2, ''), ('c', 'pr', 3, ''), ('pr', 'a', 4, ''), ('dv', 'q2', 5, 'dash')],
  steps=['申請には、名前と、どの規則が必要かだけを書きます。', 'Account Factory が、アカウントと ID の割り当てを作ります。', 'ネットワークや監視などの追加の設定を、テンプレートで入れます。', 'OU に付いた規則が、新しいアカウントにすぐに適用されます。', '侵害が疑われるアカウントは、全操作を拒否する隔離 OU に移します。']),
 code=dict(title='OU に、|コントロールを有効|にする', sec='AWS Control Tower ・ CloudFormation', cap='本番 OU の全アカウントに、2 つの規則を適用するもの', lang='yaml',
  src='''NoRootKey:
  Type: AWS::ControlTower::EnabledControl
  Properties:
    TargetIdentifier: !Ref ProdOuArn
    ControlIdentifier: !Sub "arn:aws:controltower:
      ${AWS::Region}::control/AWS-GR_RESTRICT_ROOT_USER_ACCESS_KEYS"
EncryptEbs:
  Type: AWS::ControlTower::EnabledControl
  Properties:
    TargetIdentifier: !Ref ProdOuArn
    ControlIdentifier: !Sub "arn:aws:controltower:
      ${AWS::Region}::control/AWS-GR_ENCRYPTED_VOLUMES"''', marks=[(4, 'ProdOuArn', 'アカウントではなく、OU に付けます。後から入るアカウントにも適用されます。'), (6, 'ROOT_USER…', '予防のコントロールです。SCP で操作を止めます。'), (12, 'ENCRYPTED…', '検出のコントロールです。AWS Config のルールで見つけます。')]),
 table=dict(title='コントロールの 3 種類を、|働く時点|で区別する', cols=['種類', '働く時点', 'しくみ'], rows=[('予防', '操作したとき', 'SCP・RCP が拒否する'), ('検出', '作られた後', 'AWS Config のルールが違反を示す'), ('プロアクティブ', 'CloudFormation で作る前', 'CloudFormation フックが止める')], hi=0),
 quiz=[('150 アカウントの会社が、毎月 10 のアカウントを増やす。ログの集約・ID・基本の規則を入れた状態で、部門が自分で作れるようにしたい。運用を最小にするには、どうするか。',
  [('Control Tower を有効にし、Account Factory で作る', '集約・ID・規則が入ったアカウントを、標準の機能で作れます。'), ('Organizations の CreateAccount を呼ぶスクリプトと、手順書を用意する', '作成はできますが、設定と規則を自分で作り、保守することになります。'), ('1 つのアカウントを複製する', 'アカウントを複製する機能はありません。'), ('全部門で 1 つのアカウントを使い、IAM で分ける', '影響の範囲と上限を分けられません。')]),
  ('会社は、営業・物流などの部署ごとに OU を作っている。本番と開発で違う規則が必要になり、同じ SCP を何度も付けている。最も適切な改善はどれか。',
  [('OU を、本番・開発・基盤など、同じ規則を使うまとまりに作り直す', '規則を OU に 1 回付ければ済み、部署の変更にも影響されません。'), ('部署の OU の下に、さらに部署の階層を増やす', '同じ SCP を付ける場所が増えます。'), ('全アカウントに、SCP を直接付ける', 'アカウントが増えるたびに、付け忘れが起こります。'), ('SCP をやめ、部署ごとに IAM ポリシーを作る', '管理者が変更でき、組織の上限になりません。')])]),

dict(skill='2.3.2', wrong='各アカウントに記録を置く', right='ログ専用アカウントに集める',
 need='全アカウントの操作を消せない形で残し、検出の結果も 1 か所で調べたい',
 L=[('users', '各部門', '管理者'), ('cloudtrail', '40 の証跡', '設定が違う'), ('s3', '各自のバケット', '')], Lc=['侵入者が記録を消せる', '調査で 40 か所を見る'],
 R=[('orgs', '全アカウント', ''), ('cloudtrail', '② 組織の証跡', '変更できない'), ('s3', 'ログ専用', 'Object Lock')], Rc=['消せない記録が残る', '1 か所で検索できる'],
 prob='侵入されたアカウントで証跡が止められ、何をされたか調べられなかった',
 key='「全アカウントの操作を、メンバーが止められない形で」→ 組織の証跡 ＋ ログ専用アカウント',
 kw=('メンバーが止められない操作の記録', 'CloudTrail の組織の証跡', '保管は別のアカウント'),
 story='新しいアカウントは、1 時間で渡せるようになりました。先月、開発アカウントのキーが漏れました。侵入者は管理者の権限で CloudTrail を止め、記録を消していたため、何が起きたかを確かめられませんでした。',
 fig=dict(title='|3 種類の記録|を、専用のアカウントに集める',
  groups=[('acct2', '各アカウント', 0, 0, 0, 2), ('sf', 'ログアーカイブ', 2, 0, 3, 0), ('sec', 'セキュリティツール', 2, 1, 4, 2)],
  nodes=dict(a=('cloudtrail', '操作の記録', '', 0, 0), b=('guardduty', '脅威の検出', '', 0, 1), c=('config', '設定の記録', '', 0, 2), s=('s3', '組織の証跡', 'Object Lock', 2, 0), l=('s3', 'Security Lake', 'OCSF 形式', 3, 0), h=('securityhub', 'Security Hub', '', 2, 1), g=('config', 'Config の集約', '', 2, 2), q=('athena', 'Athena', '', 4, 1), n=('sns', '当番へ通知', '', 4, 2)),
  edges=[('a', 's', 1, ''), ('b', 'h', 2, ''), ('c', 'g', 3, ''), ('s', 'l', None, ''), ('l', 'q', 4, ''), ('h', 'n', 5, '')],
  steps=['組織の証跡は、メンバーのアカウントから止めることも、変えることもできません。', 'GuardDuty などの結果は、委任管理者のアカウントの Security Hub にまとまります。', 'AWS Config のアグリゲーターが、全アカウントの設定を 1 か所で見せます。', 'Security Lake が、形式をそろえて保存します。Athena で、全アカウントを 1 回で調べます。', '重大な結果だけを、当番に通知します。']),
 code=dict(title='|組織の証跡|を 1 つだけ作る', sec='AWS CloudTrail ・ CloudFormation', cap='全アカウント・全リージョンの操作を、ログ専用アカウントに保存するもの', lang='yaml',
  src='''OrgTrail:
  Type: AWS::CloudTrail::Trail
  Properties:
    TrailName: minato-org-trail
    IsOrganizationTrail: true
    IsMultiRegionTrail: true
    IncludeGlobalServiceEvents: true
    EnableLogFileValidation: true
    IsLogging: true
    S3BucketName: minato-log-archive
    KMSKeyId: !Ref LogKeyArn
    AdvancedEventSelectors:
      - Name: management
        FieldSelectors:
          - { Field: eventCategory, Equals: [ Management ] }
      - Name: member-data
        FieldSelectors:
          - { Field: eventCategory, Equals: [ Data ] }
          - { Field: resources.type, Equals: [ "AWS::S3::Object" ] }''', marks=[(5, 'IsOrganizationTrail', '後から追加するアカウントも、自動で対象になります。'), (8, 'Validation', '記録が後から変えられていないことを確かめられます。'), (18, 'Data', 'オブジェクトの読み書きです。料金がかかるため、必要なものに絞ります。')]),
 table=dict(title='集約の方法は、|見たいもの|で選ぶ', cols=['見たいもの', '選ぶもの'], rows=[('だれが、どの API を呼んだか', 'CloudTrail の組織の証跡'), ('リソースの設定と、変更の履歴', 'AWS Config のアグリゲーター'), ('脅威の検出', 'GuardDuty（委任管理者で全アカウント）'), ('検出の結果を、危険の大きい順に', 'AWS Security Hub'), ('他社の製品のログも含めた、長期の分析', 'Amazon Security Lake'), ('アプリのログ', 'CloudWatch Logs の一元化ルール')], hi=0),
 quiz=[('メンバーアカウントの管理者が、CloudTrail の記録を止めたり、保存先から消したりできないようにしたい。今後増えるアカウントも含める。どうするか。',
  [('管理アカウントか委任管理者で組織の証跡を作り、別のアカウントの S3 に Object Lock つきで保存する', 'メンバーは証跡を変更できず、記録も別のアカウントで守られます。'), ('各アカウントに証跡を作り、管理者に消さないように頼む', '依頼だけでは、侵入者の操作を防げません。'), ('各アカウントの証跡の保存先に、バージョニングを付ける', '同じアカウントの管理者なら、証跡を止められます。'), ('AWS Config で、証跡の停止を検出する', '見つけられますが、止めることは防げません。')]),
  ('100 アカウントの VPC フローログ・Route 53 のログ・他社のファイアウォールのログを、同じ形式で 1 年以上保存し、好きな分析ツールで調べたい。どうするか。',
  [('Amazon Security Lake を組織で有効にし、他社のログもカスタムソースで取り込む', 'OCSF 形式にそろえて S3 に保存し、Athena や他社のツールで調べられます。'), ('Security Hub に、すべてのログを送る', '検出の結果をまとめるサービスで、元のログの保管には使いません。'), ('CloudWatch のダッシュボードを共有する', '指標の表示で、形式をそろえた長期の保存はできません。'), ('各アカウントの Athena で、個別に検索する', '形式がそろわず、100 回の検索が必要です。')])]),

dict(skill='2.3.2', wrong='AI の入力と応答を記録しない', right='呼び出しの記録を有効にする',
 need='全アカウントの生成 AI の入力と応答を残し、不正な使い方と費用を調べたい',
 L=[('users', '12 のアプリ', ''), ('bedrock', 'Amazon Bedrock', '既定の設定'), ('cloudtrail', 'CloudTrail', '呼んだ事実だけ')], Lc=['何を聞いたか分からない', '苦情の原因を追えない'],
 R=[('users', '12 のアプリ', ''), ('bedrock', '③ 呼び出しログ', '入力と応答'), ('s3', '監査用に集約', '閲覧を限定')], Rc=['内容まで調べられる', 'トークン数も分かる'],
 prob='「AI が誤った返品の案内をした」と苦情が来たが、入力と応答が残っておらず、確かめられない',
 key='「モデルの入力と応答の内容を記録」→ Bedrock のモデル呼び出しのログ（CloudTrail では不足）',
 kw=('生成 AI の入力と応答を残す', 'モデル呼び出しのログ', 'リージョンごとに有効にする'),
 story='操作の記録は、消されない形で集まりました。通販の返品の案内には、生成 AI を使っています。お客様から「返品できると言われた」と苦情が来ました。CloudTrail には呼び出した事実だけがあり、何と答えたかは残っていませんでした。',
 fig=dict(title='内容の記録と、|呼び出しの記録|を組み合わせる',
  groups=[('acct2', '各アカウント', 0, 0, 2, 2), ('sf', 'ログアーカイブ', 3, 0, 4, 2)],
  nodes=dict(a=('lambda', '返品の案内', '', 0, 1), b=('bedrock', 'Amazon Bedrock', '', 1, 1), t=('cloudtrail', 'CloudTrail', 'だれがいつ', 1, 0), w=('cloudwatch', '呼び出しログ', '入力・応答', 2, 1), s=('s3', '大きなデータ', '画像・長い文', 2, 2), o=('s3', '組織の証跡', '', 3, 0), c=('cloudwatch', '集約したログ', '個人情報を隠す', 3, 1), q=('users', '監査の担当', '限定した権限', 4, 1), m=('ci-warn', '不正の通知', '', 4, 2)),
  edges=[('a', 'b', 1, ''), ('b', 't', None, ''), ('t', 'o', 2, ''), ('b', 'w', 3, ''), ('w', 's', None, ''), ('w', 'c', 4, ''), ('c', 'q', 5, ''), ('c', 'm', None, '')],
  steps=['アプリが、Bedrock のモデルを呼び出します。', 'CloudTrail は、だれがどのモデルを呼んだかを残します。内容は含みません。', '呼び出しのログは、入力・応答・トークン数を残します。同じアカウントとリージョンに保存します。', '一元化ルールで、ログ専用アカウントに複製します。', '個人情報はデータ保護ポリシーで隠し、決めた担当者だけが見られます。']),
 code=dict(title='|モデル呼び出しのログ|を有効にする', sec='Amazon Bedrock ・ AWS CLI', cap='リージョンごとに 1 回実行し、入力と応答を記録するもの', lang='bash',
  src='''cat > logging.json <<'EOF'
{ "cloudWatchConfig": {
    "logGroupName": "/bedrock/invocations",
    "roleArn": "arn:aws:iam::111122223333:role/BedrockLogs",
    "largeDataDeliveryS3Config": {
      "bucketName": "minato-ai-large" } },
  "textDataDeliveryEnabled": true,
  "imageDataDeliveryEnabled": true,
  "embeddingDataDeliveryEnabled": false }
EOF

for r in ap-northeast-1 ap-northeast-3; do
  aws bedrock put-model-invocation-logging-configuration \\
    --region $r --logging-config file://logging.json
done''', marks=[(5, 'largeData…', 'CloudWatch Logs に入らない大きな入力と応答の保存先です。リージョンごとのバケットを指定します。'), (9, 'embedding…', '埋め込みの値は、量が多く調査に使わないため残しません。'), (12, 'for r', '設定は、アカウントとリージョンごとです。')]),
 table=dict(title='生成 AI の記録は、|知りたいこと|で組み合わせる', cols=['知りたいこと', '記録'], rows=[('入力と応答の内容、トークン数', 'Bedrock のモデル呼び出しのログ'), ('だれがどのモデルを呼んだか', 'CloudTrail'), ('ガードレールが止めた理由', 'ガードレールのトレースと CloudWatch の指標'), ('エージェントが呼んだツールと順序', 'AgentCore Observability のトレース'), ('部門ごとの費用', 'アプリケーション推論プロファイルのタグ')], hi=0),
 quiz=[('規制の対象の会社が、Bedrock のモデルへの入力と応答を、7 年間保存する必要がある。どうするか。',
  [('モデル呼び出しのログを、使うすべてのリージョンで有効にし、S3 に保存して保持を設定する', '入力と応答の本文が残り、S3 の Object Lock で期間も守れます。'), ('CloudTrail の組織の証跡だけで足りる', 'API の呼び出しは残りますが、入力と応答の本文は残りません。'), ('CloudWatch の指標を 7 年保存する', '件数や時間だけで、本文は残りません。'), ('Bedrock は、すべての入力を自動で 7 年間保存する', '既定では、呼び出しのログは無効です。')]),
  ('モデル呼び出しのログに、お客様の電話番号が入っている。調査の担当者には見せずに、ログを使えるようにしたい。どうするか。',
  [('CloudWatch Logs のデータ保護ポリシーで隠し、logs:Unmask の権限を限定する', '該当する部分が伏せ字になり、許可した人だけが元の値を見られます。'), ('モデル呼び出しのログを無効にする', '調査ができなくなります。'), ('ロググループを KMS で暗号化する', '閲覧の権限がある担当者には、復号された内容が見えます。'), ('ログの保存期間を 1 日にする', '調査の期間が足りず、1 日の間は見えてしまいます。')])]),

dict(skill='2.3.3', wrong='アカウントごとに VPC を作る', right='サブネットを共有する',
 need='小さなアプリのアカウントに、ネットワークを作らせず、統一した経路を使わせたい',
 L=[('vpcsvc', '40 の VPC', '各自で設計'), ('nat', '120 の NAT', ''), ('tgw', '40 の接続', '')], Lc=['アドレスが足りない', '費用が重なる'],
 R=[('vpcsvc', '共有の VPC', '基盤チーム'), ('ram', '④ AWS RAM', 'サブネットを共有'), ('ecs', '各アカウント', 'アプリだけ')], Rc=['ネットワークは 1 チーム', '費用と権限は別のまま'],
 prob='アプリごとの VPC で IP アドレスが足りなくなり、NAT ゲートウェイの料金も月 60 万円になった',
 key='「アカウントは分け、ネットワークは共通に」→ AWS RAM によるサブネットの共有',
 kw=('別のアカウントに、サブネットを使わせる', 'AWS RAM の共有サブネット', '権限と費用は使う側に残る'),
 story='記録は 1 か所に集まりました。次は、費用の話です。アカウントを増やすたびに VPC と NAT ゲートウェイを作った結果、小さなアプリにも同じ固定の費用がかかり、IP アドレスの範囲も重なり始めました。',
 fig=dict(title='基盤チームの|サブネットを共有|する',
  groups=[('acct', 'ネットワークアカウント', 0, 0, 2, 2), ('acct2', '参加するアカウント', 4, 0, 4, 2)],
  nodes=dict(t=('tgw', 'Transit Gateway', '本社へ', 0, 0), v=('vpcsvc', '共有 VPC', '10.20.0.0/16', 1, 0), n=('nat', 'NAT', '共用', 0, 1), s1=('subnet', 'サブネット A', '本番の OU へ', 2, 0), s2=('subnet', 'サブネット B', '開発の OU へ', 2, 1), l=('licensemanager', 'ライセンス設定', '', 2, 2), r=('ram', 'AWS RAM', '組織の中だけ', 3, 1), a=('ecs', '通販アカウント', '', 4, 0), b=('lambda', '開発アカウント', '', 4, 1), c=('ec2', '分析アカウント', '', 4, 2)),
  edges=[('t', 'v', None, ''), ('v', 's1', 1, ''), ('s1', 'r', None, ''), ('s2', 'r', 2, ''), ('r', 'a', 3, ''), ('r', 'b', 4, ''), ('r', 'c', None, ''), ('n', 's2', None, '')],
  steps=['VPC・ルート・NAT は、基盤チームが 1 か所で管理します。', 'AWS RAM で、OU ごとに使えるサブネットを決めます。組織の中では、相手の承認は要りません。', '参加するアカウントは、サブネットに ECS や RDS を作ります。料金と権限は、作った側のアカウントのままです。', '参加するアカウントは、ルートやサブネットを変更できません。']),
 code=dict(title='OU に、|サブネットを共有|する', sec='AWS RAM ・ CloudFormation', cap='本番の OU の全アカウントに、2 つのサブネットを共有するもの', lang='yaml',
  src='''ProdSubnets:
  Type: AWS::RAM::ResourceShare
  Properties:
    Name: prod-subnets
    AllowExternalPrincipals: false
    ResourceArns:
      - !Sub "arn:aws:ec2:ap-northeast-1:111122223333:subnet/${A}"
      - !Sub "arn:aws:ec2:ap-northeast-1:111122223333:subnet/${C}"
    Principals:
      - !Ref ProdOuArn
    Tags:
      - { Key: owner, Value: network-team }''', marks=[(5, 'false', '組織の外への共有を禁止します。'), (10, 'ProdOuArn', 'OU を指定すると、後から入るアカウントも使えます。')]),
 table=dict(title='アカウント間の共有は、|共有するもの|で選ぶ', cols=['共有するもの', '選ぶもの', '向く場面'], rows=[('サブネット', 'AWS RAM', 'ネットワークを 1 チームで管理する'), ('Transit Gateway', 'AWS RAM', '各アカウントが自分の VPC を持つ'), ('1 つの API・サービス', 'PrivateLink・VPC Lattice', '相手のネットワーク全体は見せない'), ('コンテナのイメージ', 'ECR のリポジトリポリシー', '組織の全アカウントから取得する'), ('CIDR の割り当て', 'IPAM のプール ＋ RAM', 'アドレスの重なりを防ぐ')], hi=0),
 quiz=[('60 のアカウントに、小さな社内アプリがある。アカウントごとの費用と権限は分けたまま、VPC・NAT・ルートの管理を 1 チームにまとめたい。どうするか。',
  [('ネットワークアカウントの VPC のサブネットを、AWS RAM で共有する', '各アカウントは共有サブネットにリソースを作り、ネットワークは 1 チームが管理します。'), ('60 の VPC を、VPC ピアリングでつなぐ', 'VPC と NAT は 60 組のままで、接続の数も増えます。'), ('60 のアカウントを、1 つにまとめる', '費用と権限を分ける条件に合いません。'), ('PrivateLink で、VPC を共有する', 'PrivateLink は 1 つのサービスを公開するもので、サブネットは共有できません。')]),
  ('共有サブネットに EC2 を起動した参加側のアカウントが、サブネットのルートテーブルを変えられない。正しい説明はどれか。',
  [('ルートを変えられるのは所有者だけなので、ネットワークの担当に依頼する', '参加側が管理できるのは、自分が作ったリソースだけです。'), ('参加側に AdministratorAccess を付ければ、変更できる', '参加側の IAM の権限を広げても、所有者のルートは変えられません。'), ('AWS RAM の共有をやり直せば、変更できる', '共有しても、サブネットの管理の権限は渡りません。'), ('EC2 を起動し直せば、変更できる', 'EC2 の起動は、ルートの権限に関係しません。')])]),

dict(skill='2.3.4', wrong='SCP をすぐに全体に付ける', right='段階を分けて適用する',
 need='使わないリージョンと危険な操作を止め、業務は止めたくない',
 L=[('orgs', 'ルートに直接', ''), ('ci-warn', '東京以外を拒否', ''), ('users', '全アカウント', '')], Lc=['IAM と請求の画面も停止', '管理アカウントには効かない'],
 R=[('orgs', '検証の OU', ''), ('orgs', '⑤ SCP と RCP', '例外を決める'), ('orgs', '本番の OU', '')], Rc=['影響を先に確かめる', '人と資源の両側で止める'],
 prob='東京以外を拒否する SCP をルートに付けたところ、IAM や CloudFront の操作まで止まった',
 key='「使えるリージョンを制限」→ SCP ＋ aws:RequestedRegion ＋ グローバルサービスの例外',
 kw=('承認したリージョンだけを使わせる', 'SCP ＋ aws:RequestedRegion', 'グローバルサービスは NotAction で除く'),
 story='ネットワークもまとまりました。漏れたキーを使った侵入者は、ふだん使わない海外のリージョンで、大量の EC2 を起動していました。担当者が急いで SCP を付けたところ、今度は IAM や CloudFront の操作までできなくなりました。',
 fig=dict(title='上限は、|上から順に狭まる|',
  groups=[('n', '組織のルート', 0, 0, 4, 2)],
  nodes=dict(m=('orgs', '管理アカウント', 'SCP は効かない', 0, 0), r=('orgs', 'ルートの SCP', '記録の停止を拒否', 1, 1), t=('orgs', '検証の OU', '先に試す', 2, 0), p=('orgs', '本番の OU', 'リージョンを制限', 2, 1), rc=('orgs', '本番の RCP', '組織の外を拒否', 2, 2), u=('users', '開発者', 'IAM の許可', 3, 1), ok=('ec2', '東京の EC2', '', 4, 0), ng=('ec2', '海外の EC2', '', 4, 1), s=('s3', '会社のバケット', '', 3, 2), x=('users', '組織の外の人', '', 4, 2)),
  edges=[('t', 'p', 1, 'dash'), ('r', 'p', 2, ''), ('p', 'u', None, ''), ('u', 'ok', 3, ''), ('u', 'ng', 4, 'bad'), ('rc', 's', None, ''), ('x', 's', 5, 'bad')],
  steps=['新しい SCP は、検証の OU で影響を確かめてから、本番の OU に付けます。', 'ルート・OU・アカウントの SCP のすべてで許され、IAM でも許された操作だけができます。', '東京の EC2 は、起動できます。', '海外のリージョンは、管理者の権限があっても拒否されます。', 'RCP は、組織の外の人が会社のリソースを使うことを拒否します。']),
 code=dict(title='リージョンを制限し、|例外を決める|', sec='AWS Organizations ・ SCP', cap='東京と大阪以外の操作を、グローバルサービスを除いて拒否するもの', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [ {
  "Sid": "OnlyJapan",
  "Effect": "Deny",
  "NotAction": [
    "iam:*", "organizations:*", "sts:*", "route53:*",
    "cloudfront:*", "globalaccelerator:*", "waf:*",
    "support:*", "health:*", "account:*", "billing:*"
  ],
  "Resource": "*",
  "Condition": {
    "StringNotEquals": { "aws:RequestedRegion":
      ["ap-northeast-1", "ap-northeast-3"] },
    "ArnNotLike": { "aws:PrincipalArn":
      "arn:aws:iam::*:role/PlatformAdmin" }
  }
} ] }''', marks=[(4, 'NotAction', '書いたサービスは拒否しません。us-east-1 で動くグローバルサービスを入れます。'), (11, 'RequestedRegion', '操作の先のリージョンです。'), (13, 'PrincipalArn', '基盤チームのロールだけを例外にします。')]),
 table=dict(title='組織のポリシーは、|止めたいこと|で選ぶ', cols=['止めたいこと・そろえたいこと', '選ぶもの'], rows=[('自分の組織の人の操作', 'SCP'), ('会社のリソースへの、組織の外からの利用', 'RCP'), ('公開の AMI・公開の IP など、EC2 の設定', '宣言型ポリシー（EC2）'), ('生成 AI の全呼び出しに、同じ保護を付ける', 'Amazon Bedrock ポリシー'), ('タグの書き方', 'タグポリシー'), ('バックアップの計画', 'バックアップポリシー')], hi=0),
 quiz=[('SCP で ec2:RunInstances を拒否したが、管理アカウントの管理者は、まだ EC2 を起動できる。理由はどれか。',
  [('SCP は、管理アカウントには適用されない', 'そのため、管理アカウントではワークロードを動かさず、人の利用も減らします。'), ('SCP は、ルートユーザーだけに適用される', 'メンバーアカウントの IAM ユーザーとロール、ルートユーザーに適用されます。'), ('IAM の許可は、SCP の拒否より優先される', '明示的な拒否は、いつも優先されます。'), ('SCP の反映には、1 か月かかる', 'そのような長い時間はかかりません。')]),
  ('OU に「S3 と EC2 だけを許可」する SCP を付け、既定の FullAWSAccess を外した。開発者の IAM には AdministratorAccess があるが、DynamoDB を使えない。また、IAM の許可がない人は、S3 も使えない。正しい説明はどれか。',
  [('SCP は上限を決めるだけで、使えるのは SCP と IAM の両方で許された操作である', 'DynamoDB は SCP になく、IAM の許可がない人には SCP は何も与えません。'), ('SCP の許可があれば、IAM の許可は要らない', 'SCP は、権限を与えません。'), ('AdministratorAccess があれば、SCP の範囲外も使える', 'SCP の上限を、IAM で超えることはできません。'), ('DynamoDB は、SCP の対象外のサービスである', 'SCP で制御できます。')])]),

dict(skill='2.3.5', wrong='年 1 回の監査で確認する', right='違反を見つけて自動で直す',
 need='暗号化や公開の設定の違反を、全アカウントで常に見つけ、決まった違反は自動で直したい',
 L=[('users', '監査の担当', '年 1 回'), ('ci-list', '表計算', '400 項目'), ('orgs', '40 アカウント', '')], Lc=['違反が半年残る', '確認だけで 2 か月'],
 R=[('config', '⑥ AWS Config', '変更のたびに評価'), ('ssm', '自動修復', '手順書を実行'), ('securityhub', '点数と一覧', '')], Rc=['数分で直る', '準拠の状況がいつも分かる'],
 prob='年 1 回の監査で、公開されたセキュリティグループが 47 件見つかり、最も古いものは 11 か月前だった',
 key='「設定の違反を継続して評価し、自動で直す」→ AWS Config ルール ＋ Systems Manager Automation',
 kw=('設定の違反を見つけ、自動で直す', 'AWS Config ＋ SSM Automation', '全アカウントへは適合パック'),
 story='SCP で、危険な操作は止まるようになりました。それでも、SCP では表せない規則があります。「SSH を全世界に開けない」「RDS は暗号化する」などの規則です。年 1 回の監査では、違反が長く残ります。',
 fig=dict(title='見つける・直す・|まとめる|をつなぐ',
  groups=[('acct2', '各アカウント', 0, 0, 2, 2), ('sec', 'セキュリティツール', 3, 0, 4, 2)],
  nodes=dict(u=('users', '開発者', '22 番を公開', 0, 0), g=('ci-key', 'セキュリティグループ', '', 1, 0), c=('config', 'Config のルール', '変更を評価', 1, 1), a=('ssm', '修復の手順書', '公開を削除', 0, 1), cp=('config', '適合パック', '組織に配布', 3, 0), h=('securityhub', 'Security Hub CSPM', '基準の点数', 3, 1), e=('eventbridge', 'EventBridge', '重大なもの', 3, 2), t=('ci-list', 'チケット', '人が判断', 4, 2), d=('ci-search', '月次の報告', '', 4, 1)),
  edges=[('u', 'g', 1, ''), ('g', 'c', 2, ''), ('c', 'a', 3, ''), ('cp', 'c', None, 'dash'), ('c', 'h', 4, ''), ('h', 'd', None, ''), ('h', 'e', None, ''), ('e', 't', 5, '')],
  steps=['開発者が、SSH の 22 番を全世界に開けてしまいました。', 'AWS Config が変更を記録し、ルールで違反と判定します。', '決まった直し方がある違反は、Systems Manager の手順書が自動で直します。', 'Security Hub CSPM が、CIS などの基準ごとに点数を出します。', '自動で直すと業務に影響する違反は、チケットにして人が判断します。']),
 code=dict(title='違反を見つけ、|自動で直す|', sec='AWS Config ・ CloudFormation', cap='SSH を全世界に公開した設定を見つけ、公開の規則を消すもの', lang='yaml',
  src='''NoOpenSsh:
  Type: AWS::Config::ConfigRule
  Properties:
    ConfigRuleName: no-open-ssh
    Source: { Owner: AWS, SourceIdentifier: INCOMING_SSH_DISABLED }
FixOpenSsh:
  Type: AWS::Config::RemediationConfiguration
  Properties:
    ConfigRuleName: !Ref NoOpenSsh
    TargetType: SSM_DOCUMENT
    TargetId: AWS-DisablePublicAccessForSecurityGroup
    Automatic: true
    MaximumAutomaticAttempts: 3
    RetryAttemptSeconds: 60
    Parameters:
      GroupId: { ResourceValue: { Value: RESOURCE_ID } }
      AutomationAssumeRole:
        StaticValue: { Values: [ !GetAtt FixRole.Arn ] }''', marks=[(5, 'INCOMING_SSH…', 'AWS が用意した管理ルールです。'), (12, 'Automatic', 'false にすると、人がボタンを押したときだけ直します。最初は false で試します。'), (16, 'RESOURCE_ID', '違反したセキュリティグループの ID が入ります。')]),
 table=dict(title='準拠の確認は、|目的|で使い分ける', cols=['目的', '選ぶもの'], rows=[('リソースの設定を評価し、直す', 'AWS Config ルール ＋ 自動修復'), ('ルールをまとめて、全アカウントに配る', '組織の適合パック'), ('CIS・PCI DSS などの基準の点数を見る', 'AWS Security Hub CSPM'), ('監査の証拠を集めて出す', 'Config の適合パック・AWS Artifact（次のデッキ）'), ('作る前に止める', 'CloudFormation フック・SCP')], hi=0),
 quiz=[('全アカウントで、暗号化していない EBS ボリュームや公開の S3 バケットを継続して評価し、会社で決めた 60 の規則をまとめて配りたい。どうするか。',
  [('AWS Config の適合パックを、委任管理者から組織に展開する', '規則と修復の設定を、全アカウントに同じ形で配れます。'), ('60 の SCP を作り、ルートに付ける', '付けられる数に上限があり、既にあるリソースの評価もできません。'), ('GuardDuty を全アカウントで有効にする', '脅威の検出で、設定の規則は評価しません。'), ('Trusted Advisor を毎月確認する', '独自の 60 の規則は、評価できません。')]),
  ('AWS Config の自動修復を有効にしたが、違反が見つかっても直らない。ルールは「非準拠」と正しく表示している。最初に確認するものはどれか。',
  [('修復に使うロールの権限と、Systems Manager Automation の実行の履歴', '多くは、手順書が使うロールに、リソースを変える権限が足りません。'), ('AWS Config の設定レコーダーが止まっていないか', '評価が動いているため、記録はできています。'), ('Security Hub CSPM が有効か', '自動修復は、Security Hub がなくても動きます。'), ('SCP で AWS Config を許可しているか', '評価が動いているため、Config の利用は許可されています。')])]),

dict(skill='2.3.6', wrong='月 1 回、手でパッチを当てる', right='検出から適用まで自動にする',
 need='EC2・コンテナ・Lambda の脆弱性を常に調べ、重大なものは 7 日以内に直したい',
 L=[('users', '担当者', '月 1 回の作業'), ('ec2', '300 台の EC2', '手で更新'), ('ecs', 'コンテナ', '対象外')], Lc=['更新まで平均 45 日', '漏れた台数が分からない'],
 R=[('inspector', '⑦ Inspector', '常にスキャン'), ('ssm', 'Patch Manager', '時間帯を決めて適用'), ('ec2', '300 台の EC2', '')], Rc=['危険の大きい順に直す', '段階を分けて適用'],
 prob='公開された重大な脆弱性への更新が、300 台のうち 38 台で 2 か月間適用されていなかった',
 key='「脆弱性を継続してスキャン」→ Amazon Inspector。「更新を時間帯を決めて適用」→ Patch Manager',
 kw=('EC2・コンテナ・関数の脆弱性を調べる', 'Amazon Inspector', '更新の適用は Patch Manager'),
 story='設定の違反は、自動で直るようになりました。最後は、ソフトウェアの脆弱性です。月 1 回の休日に、担当者が 300 台を手で更新しています。コンテナと Lambda 関数は、対象に入っていませんでした。',
 fig=dict(title='|調べる・直す・確かめる|を繰り返す',
  groups=[('sec', 'セキュリティツール', 0, 0, 1, 2), ('acct2', '各アカウント', 2, 0, 4, 2)],
  nodes=dict(i=('inspector', 'Inspector', '全アカウント', 1, 1), h=('securityhub', 'Security Hub', '危険の順', 0, 1), p=('ssm', 'パッチポリシー', '全アカウントへ', 1, 0), e=('ec2', '検証の EC2', '公開から 3 日後', 3, 0), e2=('ec2', '本番の EC2', '7 日後', 4, 0), c=('ecr', 'ECR のイメージ', '', 3, 1), b=('codebuild', '作り直し', '新しい土台', 4, 1), l=('lambda', 'Lambda 関数', '', 3, 2), m=('ssm', '時間帯', '深夜 2〜4 時', 2, 0)),
  edges=[('i', 'h', 1, ''), ('p', 'm', 2, ''), ('m', 'e', None, ''), ('e', 'e2', 3, ''), ('i', 'c', 4, ''), ('c', 'b', 5, ''), ('i', 'l', None, '')],
  steps=['Inspector が、EC2・コンテナのイメージ・Lambda 関数を調べます。新しい脆弱性が公開されると、すぐに再評価します。', 'Systems Manager のパッチポリシーを、全アカウントに配ります。', '検証の環境で問題がなければ、本番に適用します。一度に止める台数も決めます。', '動いているコンテナが使うイメージの脆弱性も分かります。', 'コンテナは中を更新せず、新しい土台で作り直して入れ替えます。']),
 code=dict(title='|自動で承認する更新|の条件を決める', sec='AWS Systems Manager ・ CloudFormation', cap='重大な更新を 7 日後に承認するパッチベースライン', lang='yaml',
  src='''ProdBaseline:
  Type: AWS::SSM::PatchBaseline
  Properties:
    Name: prod-al2023
    OperatingSystem: AMAZON_LINUX_2023
    PatchGroups: [ prod ]
    ApprovalRules:
      PatchRules:
        - ApproveAfterDays: 7
          ComplianceLevel: CRITICAL
          PatchFilterGroup:
            PatchFilters:
              - Key: SEVERITY
                Values: [ Critical, Important ]
              - Key: CLASSIFICATION
                Values: [ Security ]
    RejectedPatches: [ "kernel-6.1.99*" ]
    RejectedPatchesAction: BLOCK''', marks=[(6, 'prod', 'PatchGroup のタグが prod の EC2 が対象です。'), (9, '7', '公開から 7 日後に、自動で承認します。検証の環境は 3 日にします。'), (17, 'Rejected…', '問題が分かっている更新を止めます。')]),
 table=dict(title='更新の方法は、|動かしているもの|で変える', cols=['対象', '見つける', '直す'], rows=[('長く動く EC2・オンプレミス', 'Inspector', 'Patch Manager'), ('Auto Scaling の EC2', 'Inspector', '新しい AMI で入れ替える'), ('コンテナ', 'Inspector ＋ ECR', 'イメージを作り直してデプロイ'), ('Lambda 関数', 'Inspector', '依存するライブラリを更新してデプロイ'), ('RDS', 'AWS からの通知', 'メンテナンスの時間帯に更新')], hi=0),
 quiz=[('200 アカウントの EC2・ECR・Lambda の脆弱性を、新しい CVE の公開後すぐに再評価し、1 か所で見たい。どうするか。',
  [('Amazon Inspector を、委任管理者から組織の全アカウントで有効にする', '3 種類の対象を継続してスキャンし、結果を 1 か所に集めます。'), ('Patch Manager のスキャンを、毎月実行する', '更新の有無を調べる機能で、ECR や Lambda は対象外です。'), ('GuardDuty を有効にする', '不審な動きの検出で、ソフトウェアの脆弱性の一覧は出しません。'), ('AWS Config で、OS のバージョンの規則を作る', '新しい CVE との照合は、できません。')]),
  ('Auto Scaling グループの EC2 に Patch Manager で更新を適用しているが、台数が増えると、更新されていない EC2 が起動する。根本の直し方はどれか。',
  [('更新済みの AMI を定期的に作り、インスタンスの更新で入れ替える', '新しく起動する EC2 も、最初から更新済みになります。'), ('Patch Manager の実行を、1 時間ごとにする', '起動から適用までの間、脆弱な状態が残り、再起動も増えます。'), ('Auto Scaling を止め、台数を固定する', '負荷の変化に対応できなくなります。'), ('Inspector のスキャンを増やす', '見つける回数が増えるだけで、直りません。')])]),
]
SERVICES = [('controltower', 'AWS Control Tower', '規則つきのアカウントを作り、組織を管理する'), ('orgs', 'AWS Organizations', 'OU と、SCP・RCP などのポリシー'), ('cloudtrail', 'AWS CloudTrail', '組織の証跡で、全アカウントの操作を残す'), ('s3', 'Amazon Security Lake', 'セキュリティのログを、同じ形式で集める'), ('ram', 'AWS RAM', 'サブネットなどを、別のアカウントに共有する'), ('config', 'AWS Config', '設定の記録・評価・自動修復'), ('securityhub', 'AWS Security Hub', '検出の結果をまとめ、危険の大きい順に示す'), ('inspector', 'Amazon Inspector', 'EC2・コンテナ・Lambda の脆弱性を調べる'), ('ssm', 'AWS Systems Manager', '更新の適用と、修復の手順の実行')]
SOURCES = [D + x for x in ('controltower/latest/userguide/what-is-control-tower.html|AWS Control Tower の概要', 'controltower/latest/userguide/key-changes-lz-v4.html|ランディングゾーン 4.0 の変更点', 'whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html|複数アカウントの環境の構成', 'awscloudtrail/latest/userguide/creating-trail-organization.html|CloudTrail：組織の証跡', 'bedrock/latest/userguide/model-invocation-logging.html|Bedrock：モデル呼び出しのログ', 'AmazonCloudWatch/latest/logs/CloudWatchLogs_Centralization.html|CloudWatch Logs：ログの一元化', 'vpc/latest/userguide/vpc-sharing.html|VPC：サブネットの共有', 'organizations/latest/userguide/orgs_manage_policies.html|Organizations：ポリシーの種類', 'config/latest/developerguide/remediation.html|AWS Config：修復', 'inspector/latest/user/what-is-inspector.html|Amazon Inspector の概要', 'systems-manager/latest/userguide/patch-manager.html|Systems Manager：Patch Manager')]
