# -*- coding: utf-8 -*-
"""SAP-C03 分野2 その4（タスク 2.4：コンプライアンスとデータ保護）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-2d', task='2.4', title='規制とデータの保護', part_title='分野2 その4', task_ja='コンプライアンスとデータ保護のソリューションを設計する',
 hero=('規制の言葉を、', 'AWS の設定に変える'), hero_sub='Amazon Macie・S3 Object Lock・外部キーストア・CloudTrail データイベント・推論プロファイル・AWS Artifact・脅威モデリング',
 intro='みなと商店グループは、健康相談と決済の事業を始め、守る規則が増えました。規則は「国内に保存する」「7 年間変えられないようにする」のような文章で書かれています。このデッキでは、データを分けて守る、場所と記録を規則に合わせる、証拠と危険をまとめる、の 3 つを扱います。',
 how_title='規制への対応は、|分ける・守る・示す|の順に行う',
 how=[('1. 分ける', 'blue', 'macie:Macie|個人情報を探す -> s3:分類のタグ|扱いを決める', ['どこに、どの種類のデータがあるかを調べます。', '分類のタグで、暗号化と閲覧の条件を変えます。', '期限が来たら、確実に消します。']),
      ('2. 守る', 'purple', 'orgs:使える場所|東京と大阪 -> cloudtrail:変えられない記録|7 年間', ['保存と処理の場所を、リージョンで制限します。', '監査の記録は、だれも消せない設定にします。', 'AI の処理の場所も、同じように制限します。']),
      ('3. 示す', 'green', 'artifact:AWS Artifact|AWS の報告書 -> config:適合パック|自社の証拠', ['AWS の側の証拠は、AWS Artifact から取ります。', '自社の側の証拠は、設定の評価から作ります。', '残る危険は、脅威モデリングで一覧にします。'])],
 how_note='規制の問題では、「変更できない」「国内だけ」「キーを自社で持つ」「証拠を出す」などの条件の言葉に印を付けます。1 つの条件に、1 つの機能がほぼ対応しています。',
 goal='国内で保存し、証拠を自動で残す', back='7 の間違いを直した構成',
 zones=[('データ', 'blue', 1, ['①macie:Amazon Macie|分類と検出', '②s3:保持と削除|期限を決める', '③kms:外部キーストア|キーを自社で持つ']),
        ('場所と記録', 'purple', 1, ['④orgs:リージョンの制限|東京と大阪', '④bedrock:jp. の推論|国内で処理', '⑤cloudtrail:監査証跡|7 年間変えない']),
        ('証拠と危険', 'green', 1, ['⑥artifact:AWS Artifact|AWS の報告書', '⑥config:適合パック|自社の証拠', '⑦ci-search:脅威モデル|危険と対策'])],
 links=['a>d', 'b>f', 'c>e', 'f>h'],
 goal_note='みなと商店グループの規制対応の完成図です。左から、データ、場所と記録、証拠と危険です。番号は、このあとのケースの番号と同じです。',
 closing=('条件の言葉を、', '1 つずつ機能に当てる'),
 rules=[('最初にデータを分類する', '全部を最も厳しく扱うと、費用と手間が増える'), ('消せない記録と、消す義務を分ける', 'Object Lock のモードと期間を、データごとに決める'), ('AWS の証拠と自社の証拠を分ける', 'Artifact は AWS の側、適合パックは自社の側')],
 next='次は「分野2 その5・生成 AI のガバナンス」（タスク 2.5）',
 terms={'データ主権': 'データを保存・処理する場所と、アクセスできる人を、国や組織の規則に従って自分で決められること', 'データレジデンシー': 'データを、決められた国や地域の中に保存・処理すること', '監査証跡': 'だれが、いつ、何をしたかを、後から確かめられる記録', '脅威モデリング': '設計の段階で、攻撃の方法と対策を一覧にして優先順位を決める作業', 'STRIDE': 'なりすまし・改ざん・否認・情報の漏えい・サービス停止・権限の昇格の 6 つの視点で、脅威を探す方法', '推論プロファイル': '生成 AI の要求を送るリージョンの範囲や、費用の集計の単位を決めるもの', '暗号化キーの削除による消去': 'データを復号するキーを削除し、データを読めなくする消し方', 'オブジェクトロック': 'S3 のオブジェクトを、決めた期間、変更も削除もできなくする機能'})
CASES = [
dict(skill='2.4.1', wrong='全データを同じ扱いにする', right='個人情報を見つけて分ける',
 need='2,000 のバケットのどこに個人情報があるかを調べ、分類に応じて閲覧を制限したい',
 L=[('s3', '2,000 のバケット', ''), ('ci-list', '自己申告の台帳', '2 年前'), ('users', '分析の担当', '全部を閲覧')], Lc=['台帳にない個人情報', '開発用にも本物のデータ'],
 R=[('s3', '2,000 のバケット', ''), ('macie', '① Macie', '自動で検出'), ('iam', 'タグで制限', '')], Rc=['場所を一覧にできる', '分類ごとに扱いを変える'],
 prob='台帳では個人情報がないはずの開発用バケットに、会員 4 万人の名簿のコピーがあった',
 key='「S3 の中の個人情報を見つける」→ Amazon Macie。「扱いを変える」→ 分類のタグと条件',
 kw=('S3 の機密データを自動で見つける', 'Amazon Macie', '設定の誤りは AWS Config'),
 story='前のデッキで、全アカウントの規則がそろいました。健康相談の事業を始めるにあたり、個人情報の保管場所の一覧を求められました。各部門の台帳は 2 年前のもので、実際の中身と合っていません。',
 fig=dict(title='|見つける・印を付ける・制限する|をつなぐ',
  groups=[('acct2', '各アカウント', 0, 0, 1, 2), ('sec', 'セキュリティツール', 2, 0, 3, 2)],
  nodes=dict(s=('s3', '会員のバケット', '', 0, 0), d=('s3', '開発のバケット', '名簿のコピー', 0, 1), l=('cloudwatch', 'アプリのログ', 'データ保護', 0, 2), m=('macie', 'Macie', '自動の検出', 2, 0), e=('eventbridge', 'EventBridge', '', 2, 1), f=('lambda', 'タグを付ける', 'class=pii', 1, 1), h=('securityhub', 'Security Hub', '', 3, 0), n=('sns', '所有者へ通知', '', 3, 1), a=('users', '分析の担当', 'PII は見えない', 4, 1)),
  edges=[('s', 'm', 1, ''), ('m', 'h', None, ''), ('m', 'e', 2, ''), ('e', 'f', None, ''), ('f', 'd', 3, ''), ('e', 'n', None, ''), ('n', 'a', 4, 'dash')],
  steps=['Macie が、全アカウントのバケットから標本を取り、個人情報を探します。', '見つけた結果を、イベントで送ります。', '関数が、オブジェクトに分類のタグを付けます。', '分析の担当は、個人情報のタグが付いたものを読めません。必要なときは、隠した別のデータを使います。ログの個人情報は、CloudWatch Logs のデータ保護で隠します。']),
 code=dict(title='|分類のタグ|で、読み取りを止める', sec='AWS IAM ・ RCP または バケットポリシー', cap='個人情報のタグがあるものは、許可した役割だけが読めるようにする', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [ {
  "Sid": "PiiOnlyForApproved",
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::minato-*/*",
  "Condition": {
    "StringEquals": {
      "s3:ExistingObjectTag/class": "pii" },
    "StringNotEquals": {
      "aws:PrincipalTag/clearance": "pii" }
  }
} ] }''', marks=[(9, 'class', 'Macie の結果から付けたタグです。'), (11, 'clearance', '人やロールの側のタグです。両方が合うときだけ読めます。')]),
 table=dict(title='データの保護は、|データの場所|で道具が変わる', cols=['場所', '個人情報への対応'], rows=[('S3 のファイル', 'Macie で検出する'), ('アプリのログ', 'CloudWatch Logs のデータ保護ポリシーで隠す'), ('データレイクの表', 'Lake Formation で列と行を制限する'), ('Redshift の表', '動的データマスキングで隠す'), ('生成 AI の入力と応答', 'ガードレールの機密情報フィルターで隠す'), ('取り込みの途中', 'Glue の機密データの検出で置き換える')], hi=0),
 quiz=[('300 アカウントの S3 のどこに、マイナンバーやカード番号があるかを継続して調べ、結果を 1 か所で見たい。運用を最小にするには、どうするか。',
  [('Amazon Macie を、委任管理者から組織の全アカウントで有効にする', '機密データを自動で検出し、結果を 1 か所に集めます。'), ('Amazon Inspector を、全アカウントで有効にする', 'ソフトウェアの脆弱性を調べるサービスです。'), ('Athena で、全バケットを正規表現で検索する', '形式ごとの準備と継続の運用が必要です。'), ('S3 Storage Lens で、個人情報の量を見る', '容量や設定の分析で、中身は調べません。')]),
  ('Macie の結果、バックアップ用のバケットで多くの個人情報が見つかったが、社内の社員番号も「クレジットカード番号」として多数検出されている。誤検出を減らすには、どうするか。',
  [('社員番号の形式を、許可リストに登録する', '許可リストに合う文字列は、検出の対象から外れます。'), ('Macie を無効にする', '本物の個人情報も見つけられなくなります。'), ('バケットを SSE-KMS で暗号化する', '保管の設定で、検出の精度には影響しません。'), ('検出の結果を、30 日で消す', '誤検出の数は変わりません。')])]),

dict(skill='2.4.1', wrong='消せない設定を全部に付ける', right='保持と削除を分けて決める',
 need='取引の記録は 7 年間変えられず、退会した会員の情報は 30 日以内に消したい',
 L=[('s3', '取引と会員', '同じバケット'), ('ci-key', '7 年の保持', '全部に設定'), ('users', '退会した会員', '')], Lc=['消す義務を守れない', '会員の情報が残る'],
 R=[('s3', '取引の記録', '② 7 年間変更不可'), ('s3', '会員の情報', '会員ごとのキー'), ('kms', 'キーを削除', '30 日以内')], Rc=['2 つの義務を両立', 'バックアップも読めなくなる'],
 prob='退会した会員の削除の依頼に、コンプライアンスモードの保持があるため、応じられなかった',
 key='「管理者も消せない」→ コンプライアンスモード。「バックアップも含めて消す」→ 会員ごとのキーの削除',
 kw=('ルートユーザーも期間内に消せない', 'S3 Object Lock のコンプライアンスモード', 'ガバナンスは権限があれば外せる'),
 story='個人情報の場所が分かりました。税の規則では、取引の記録を 7 年間変えずに残します。一方で、退会した会員の情報は、消す義務があります。担当者は安全のため、両方のバケットに、7 年間消せない設定を付けていました。',
 fig=dict(title='残す義務と、|消す義務|を分ける',
  groups=[('acct', '会員アカウント', 0, 0, 4, 1), ('sf', '記録用アカウント', 2, 2, 4, 2)],
  nodes=dict(u=('users', '退会の申し込み', '', 0, 0), w=('sfn', '削除の手順', '30 日以内', 1, 0), t=('dynamodb', 'データキーの表', '会員ごとの鍵', 2, 0), k=('kms', 'KMS キー', '鍵を暗号化', 2, 1), s=('s3', '会員の情報', '暗号化して保存', 3, 0), b=('backup', 'バックアップ', '読めなくなる', 4, 0), p=('ecs', '決済アプリ', '', 0, 1), r=('s3', '取引の記録', '7 年間変更不可', 2, 2), g=('s3gda', '長期の保管', '1 年後', 3, 2)),
  edges=[('u', 'w', 1, ''), ('w', 't', 2, ''), ('k', 't', None, ''), ('t', 's', None, ''), ('s', 'b', 3, ''), ('p', 'r', 4, ''), ('r', 'g', 5, '')],
  steps=['退会を受け付けると、削除の手順が始まります。', 'その会員だけのデータキーを消します。KMS キーは全体で 1 つのまま、会員ごとの暗号化済みのキーを表に置きます。', '本体を消し、バックアップに残ったものも復号できなくなります。', '取引の記録は、別のアカウントのバケットに、会員の番号だけで保存します。', '1 年後に安い保管に移しても、変更できない設定は続きます。']),
 code=dict(title='|7 年間変えられない|バケットを作る', sec='Amazon S3 ・ CloudFormation', cap='取引の記録を 7 年間保持し、1 年後に安い保管へ移すもの', lang='yaml',
  src='''TaxRecords:
  Type: AWS::S3::Bucket
  Properties:
    BucketName: minato-tax-records
    ObjectLockEnabled: true
    VersioningConfiguration: { Status: Enabled }
    ObjectLockConfiguration:
      ObjectLockEnabled: Enabled
      Rule:
        DefaultRetention: { Mode: COMPLIANCE, Years: 7 }
    LifecycleConfiguration:
      Rules:
        - Id: archive-then-expire
          Status: Enabled
          Transitions:
            - { StorageClass: DEEP_ARCHIVE, TransitionInDays: 365 }
          ExpirationInDays: 2560''', marks=[(10, 'COMPLIANCE', 'ルートユーザーも、期間を短くすることと、消すことはできません。'), (16, 'DEEP_ARCHIVE', '保管の種類が変わっても、保持の設定は続きます。'), (17, '2560', '7 年が過ぎてから消します。')]),
 table=dict(title='変更できない保管は、|だれを止めるか|で選ぶ', cols=['選ぶもの', '止められる相手', '向く場面'], rows=[('コンプライアンスモード', 'ルートユーザーも含む全員', '規制で、期間内の変更を禁止'), ('ガバナンスモード', '特別な権限のない全員', '誤操作の防止、本番の前の試験'), ('リーガルホールド', '解除するまで全員', '裁判や調査で、期間が決まっていない'), ('AWS Backup のボールトロック', '管理者を含む全員', '複数のサービスのバックアップ')], hi=0),
 quiz=[('金融の規則で、取引の記録を 5 年間、管理者を含めてだれも変更・削除できない形で保存する必要がある。どうするか。',
  [('S3 Object Lock を有効にし、コンプライアンスモードで 5 年の保持を設定する', 'ルートユーザーも、期間内は削除も短縮もできません。'), ('S3 Object Lock のガバナンスモードを使う', '特別な権限を持つ人は、保持を外せます。'), ('バケットポリシーで、s3:DeleteObject を拒否する', '管理者がポリシーを変えれば、削除できます。'), ('バージョニングと MFA Delete を使う', 'ルートユーザーは、MFA を使えば削除できます。')]),
  ('退会した会員のデータを、7 年分のバックアップの中も含めて、30 日以内に読めなくする必要がある。バックアップを 1 つずつ書き換えるのは現実的でない。どうするか。',
  [('会員ごとのデータキーで暗号化して保存し、退会時にそのキーを消す', 'キーがなくなれば、バックアップに残る暗号文も復号できません。'), ('全会員のデータを、1 つの KMS キーで暗号化し、退会時に削除する', 'ほかの全会員のデータも読めなくなります。'), ('S3 のライフサイクルで、30 日後に全データを消す', '退会していない会員のデータも消えます。'), ('バックアップの保持を 30 日にする', '7 年間残す条件に合いません。')])]),

dict(skill='2.4.2', wrong='主権の条件を契約だけで守る', right='キーと場所を技術で制御',
 need='「復号のキーを AWS の外に置き、いつでも止められること」という公共の仕事の条件を満たしたい',
 L=[('users', '自治体', '仕様書'), ('kms', 'AWS KMS', '標準のキー'), ('s3', '住民の相談', '')], Lc=['キーが AWS の中にある', '自社で止める手段がない'],
 R=[('hsm', '自社の HSM', '国内のデータセンター'), ('kms', '③ 外部キーストア', '呼ぶたびに確認'), ('s3', '住民の相談', '')], Rc=['自社で止められる', '使用を 2 か所で記録'],
 prob='自治体の仕様書に「復号のキーはクラウド事業者の外で保管」とあり、KMS の標準では入札できない',
 key='「キーを AWS の外に保管」→ KMS の外部キーストア（XKS）。代わりに可用性と遅延の責任を持つ',
 kw=('復号のキーを AWS の外に置く', 'KMS 外部キーストア（XKS）', '自社の HSM が止まると復号も止まる'),
 story='残すデータと消すデータを分けられました。次は、自治体の健康相談の仕事です。仕様書には、保存は国内、復号のキーは AWS の外、AWS の担当者が内容を見られないことの説明、の 3 つの条件がありました。',
 fig=dict(title='復号のたびに、|自社の HSM|を通す',
  groups=[('region', '東京リージョン', 0, 0, 2, 2), ('onprem', '国内のデータセンター', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '相談アプリ', 'Nitro の EC2', 0, 1), s=('s3', '相談の記録', '', 0, 0), k=('kms', 'XKS のキー', '', 1, 1), v=('endpoint', 'VPC エンドポイント', '専用の経路', 2, 1), p=('ecs', 'XKS プロキシー', '2 台以上', 3, 1), h=('hsm', '自社の HSM', '2 か所', 4, 1), l=('cloudtrail', 'CloudTrail', 'AWS 側の記録', 1, 2), m=('ci-list', '自社の記録', '', 4, 2), o=('users', '停止の担当', 'キーを止める', 4, 0)),
  edges=[('a', 's', None, ''), ('a', 'k', 1, ''), ('k', 'v', None, ''), ('v', 'p', 2, ''), ('p', 'h', None, ''), ('k', 'l', 3, ''), ('h', 'm', None, ''), ('o', 'h', 4, '')],
  steps=['アプリが読むとき、S3 は KMS に復号を依頼します。', 'KMS は、自社のプロキシーを通して、自社の HSM に処理を依頼します。返事は 250 ミリ秒以内が必要です。', '使用の記録は、AWS と自社の両方に残ります。', '自社でキーを止めると、AWS の中のデータは復号できなくなります。']),
 code=dict(title='|外部キーストア|を作り、キーを結び付ける', sec='AWS KMS ・ AWS CLI', cap='自社の HSM のキーを、KMS のキーとして使えるようにする手順', lang='bash',
  src='''aws kms create-custom-key-store \\
  --custom-key-store-name minato-xks \\
  --custom-key-store-type EXTERNAL_KEY_STORE \\
  --xks-proxy-connectivity VPC_ENDPOINT_SERVICE \\
  --xks-proxy-uri-endpoint https://xks.minato.example \\
  --xks-proxy-uri-path /kms/xks/v1 \\
  --xks-proxy-vpc-endpoint-service-name "$SERVICE_NAME" \\
  --xks-proxy-authentication-credential file://cred.json

aws kms connect-custom-key-store \\
  --custom-key-store-id "$STORE_ID"

aws kms create-key --origin EXTERNAL_KEY_STORE \\
  --custom-key-store-id "$STORE_ID" --xks-key-id minato-01''', marks=[(4, 'VPC_ENDPOINT…', 'インターネットを通らず、専用の経路で自社につなぎます。'), (13, 'EXTERNAL_KEY…', 'キーの値は、AWS の中に保存されません。'), (14, 'xks-key-id', '自社の HSM の中のキーの名前です。')]),
 table=dict(title='データ主権の条件は、|言葉ごと|に対応を決める', cols=['仕様書の言葉', '選ぶもの'], rows=[('クラウド事業者の外でキーを保管する', 'KMS 外部キーストア'), ('自社専用の HSM', 'AWS CloudHSM'), ('AWS の担当者がアクセスできないことの説明', 'Nitro System の設計と、AWS Artifact の報告書'), ('自社の建物の中に保存する', 'AWS Outposts・S3 on Outposts'), ('自社だけが使う AWS の設備', 'Dedicated Local Zones・AWS AI Factories'), ('EU の中で独立して運用される', 'AWS European Sovereign Cloud')], hi=0),
 quiz=[('政府の仕様で「暗号化のキーは国内の自社の HSM だけに保管し、AWS のサービスの保管中の暗号化に使う」ことが必要である。どうするか。',
  [('KMS の外部キーストアを作り、自社の HSM のキーで S3 や EBS を暗号化する', 'キーは AWS の外に残り、KMS と連携するサービスで使えます。'), ('自社の HSM で作った値を、KMS にインポートする', 'インポートすると、値が AWS KMS の中にも保存されます。'), ('CloudHSM のクラスターを、東京に作る', 'HSM は AWS のデータセンターにあり、条件に合いません。'), ('AWS マネージドキーを使い、契約書に記載する', 'キーは AWS が管理し、技術的な条件を満たしません。')]),
  ('外部キーストアを使い始めた後、ときどき S3 の読み取りが失敗する。KMS のメトリクスで XksProxyLatency が高くなっている。適切な対応はどれか。',
  [('プロキシーと HSM をリージョンの近くに置き、台数を増やし、S3 バケットキーで呼び出しを減らす', '外部キーストアでは、遅延と可用性は自社の責任です。'), ('KMS のクォータの引き上げだけを申請する', '原因は、自社の側の応答の遅さです。'), ('S3 を Transfer Acceleration に変える', '転送の速さの機能で、復号の遅さは変わりません。'), ('自動ローテーションを有効にする', '外部キーストアのキーは対象外で、遅延も変わりません。')])]),

dict(skill='2.4.4', wrong='保存だけを国内にする', right='複製と AI の処理も制限',
 need='健康相談のデータの保存・複製・AI の処理を、すべて国内に限りたい',
 L=[('s3', '相談の記録', '東京'), ('bedrock', '生成 AI', 'global. の推論'), ('s3', '複製', '海外')], Lc=['推論が海外で行われる', '複製の先を制限していない'],
 R=[('s3', '相談の記録', '東京と大阪'), ('bedrock', '④ jp. の推論', '東京か大阪'), ('orgs', 'SCP', 'ほかは拒否')], Rc=['処理も国内で完結', '設定の誤りも止める'],
 prob='保存は東京だけだが、要約に使う生成 AI の要求が、海外のリージョンで処理される設定だった',
 key='「AI の処理も国内で」→ jp. の推論プロファイル ＋ global. を拒否する SCP',
 kw=('生成 AI の処理を日本の中に限る', 'jp. のクロスリージョン推論プロファイル', 'global. は世界のリージョンで処理'),
 story='キーの条件は満たせました。次は「国内で保存し、処理する」という条件です。S3 は東京だけですが、相談の要約に使う生成 AI は、費用が安い global. のプロファイルを使っていました。要求の内容が、海外のリージョンで処理されることがあります。',
 fig=dict(title='保存・複製・推論を、|東京と大阪|に限る',
  groups=[('region', '東京', 0, 0, 2, 2), ('region2', '大阪', 3, 0, 3, 2)],
  nodes=dict(a=('ecs', '相談アプリ', '', 0, 1), s=('s3', '相談の記録', '', 1, 0), s2=('s3', '複製', '大阪だけ', 3, 0), p=('bedrock', 'jp. の推論', 'プロファイル', 1, 1), m=('bedrock', 'モデル', '東京', 2, 1), m2=('bedrock', 'モデル', '大阪', 3, 1), scp=('orgs', 'SCP', '場所の制限', 0, 2), t=('cloudtrail', 'CloudTrail', '処理した場所', 2, 2), g=('ga', '海外', 'global. の推論', 4, 1), f=('s3', '海外の複製', '', 4, 0)),
  edges=[('a', 's', 1, ''), ('s', 's2', 2, ''), ('a', 'p', 3, ''), ('p', 'm', None, ''), ('m', 'm2', None, ''), ('m2', 'g', 4, 'bad'), ('m', 't', 5, ''), ('s2', 'f', None, 'bad')],
  steps=['アプリは、東京のバケットに保存します。', '災害に備えた複製は、大阪だけを許可します。', '要約は、jp. で始まるプロファイルで呼び出します。混雑に応じて、東京か大阪で処理されます。', 'global. のプロファイルと海外への複製は、SCP で拒否します。', '実際に処理したリージョンは、CloudTrail の inferenceRegion で確かめます。']),
 code=dict(title='海外の推論と複製を、|SCP で拒否|する', sec='AWS Organizations ・ SCP', cap='国内以外の Bedrock の処理と、許可していない複製の先を止めるもの', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [
  { "Sid": "BedrockOnlyJapan",
    "Effect": "Deny",
    "Action": "bedrock:InvokeModel*",
    "Resource": "*",
    "Condition": { "StringNotEquals": { "aws:RequestedRegion":
      ["ap-northeast-1", "ap-northeast-3"] } } },
  { "Sid": "NoGlobalProfile",
    "Effect": "Deny",
    "Action": "bedrock:InvokeModel*",
    "Resource": "arn:aws:bedrock:*:*:inference-profile/global.*" },
  { "Sid": "NoReplicationChange",
    "Effect": "Deny",
    "Action": "s3:PutReplicationConfiguration",
    "Resource": "*",
    "Condition": { "ArnNotLike": { "aws:PrincipalArn":
      "arn:aws:iam::*:role/PlatformAdmin" } } }
] }''', marks=[(6, 'RequestedRegion', '推論を実際に行うリージョンにも適用されます。'), (11, 'global.*', '世界のリージョンに送るプロファイルを、名前で止めます。'), (14, 'Replication', '複製の先は、基盤チームだけが決めます。')]),
 table=dict(title='推論の場所は、|プロファイルの頭文字|で決まる', cols=['選ぶもの', '処理する場所', '向く場面'], rows=[('リージョンのモデル ID', '呼んだリージョンだけ', '1 つのリージョンに限る（使えるモデルを確認）'), ('jp. のプロファイル', '東京か大阪', '国内に限り、混雑にも強くする'), ('apac. のプロファイル', 'アジア太平洋のリージョン', '地域の中でよい'), ('global. のプロファイル', '世界の商用リージョン', '場所の条件がなく、処理量と費用を優先')], hi=1),
 quiz=[('日本の会社が、医療の記録を Bedrock で要約する。データの処理を日本国内に限り、1 つのリージョンの混雑にも備えたい。どうするか。',
  [('jp. の推論プロファイルを使い、SCP で東京と大阪以外を拒否する', '要求は東京か大阪だけで処理され、混雑のときは 2 つに分かれます。'), ('global. の推論プロファイルを使い、結果を東京の S3 に保存する', '保存は国内でも、処理が海外で行われることがあります。'), ('東京のモデル ID だけを使う', '国内に限れますが、東京の混雑に備えられません。'), ('CloudFront の地域制限で、日本だけを許可する', '利用者の場所の制限で、推論の場所は決まりません。')]),
  ('組織に「東京以外を拒否」の SCP を付けたところ、jp. の推論プロファイルの呼び出しが、ときどき AccessDenied になる。原因と直し方はどれか。',
  [('要求が大阪に送られると拒否されるため、SCP の許可に ap-northeast-3 を加える', 'クロスリージョン推論では、プロファイルに含まれる全リージョンの許可が必要です。'), ('モデルのクォータが足りないため、引き上げを申請する', 'クォータの不足は、スロットリングのエラーになります。'), ('東京の IAM ロールの期限が短いため、延ばす', '期限が切れると、ときどきではなく続けて失敗します。'), ('global. のプロファイルに変える', '許可していないリージョンが増え、国内の条件にも合いません。')])]),

dict(skill='2.4.3', wrong='管理イベントだけを残す', right='規制の範囲はデータまで残す',
 need='健康相談のファイルをだれが読んだか、AI のエージェントが何をしたかを、7 年間示したい',
 L=[('users', '担当者・エージェント', ''), ('s3', '相談のファイル', ''), ('cloudtrail', '管理イベント', '設定の変更だけ')], Lc=['読んだ記録がない', 'エージェントの操作も不明'],
 R=[('users', '担当者・エージェント', '別々の ID'), ('cloudtrail', '⑤ データイベント', '規制の範囲だけ'), ('s3', '変更できない保管', '7 年間')], Rc=['1 件ずつ追える', '費用は必要な分だけ'],
 prob='「だれが相談のファイルを見たか」という監査の質問に、設定の変更の記録しかなく、答えられなかった',
 key='「オブジェクトを読んだ人」「モデルやエージェントの利用」→ CloudTrail のデータイベント',
 kw=('S3 のオブジェクトを読んだ人を記録', 'CloudTrail データイベント', '既定では記録されない'),
 story='場所の制限ができ、健康相談の事業が始まりました。最初の監査で「3 月に、この相談を見たのはだれか」と質問されました。CloudTrail は動いていましたが、既定では、ファイルを読んだことは記録されません。',
 fig=dict(title='規制の対象だけ、|データイベント|を残す',
  groups=[('acct', '健康相談アカウント', 0, 0, 1, 2), ('sf', 'ログアーカイブ', 3, 0, 4, 2)],
  nodes=dict(u=('role', '担当者のロール', '本人の名前つき', 0, 0), g=('agentcore', 'エージェント', '専用の ID', 0, 1), s=('s3', '相談のファイル', '', 1, 0), b=('bedrock', 'モデル', '', 1, 1), c=('cloudtrail', 'CloudTrail', 'データイベント', 2, 0), i=('cloudwatch', '呼び出しログ', '内容', 1, 2), a=('s3', '監査の記録', '7 年・変更不可', 3, 0), v=('ci-check', '整合性の確認', 'ダイジェスト', 4, 0), q=('athena', 'Athena', '監査の質問', 3, 2), w=('users', '監査の担当', '', 4, 2)),
  edges=[('u', 's', 1, ''), ('s', 'c', 2, ''), ('g', 'b', 3, ''), ('b', 'c', None, ''), ('b', 'i', None, ''), ('c', 'a', None, ''), ('a', 'v', 4, ''), ('a', 'q', 5, ''), ('q', 'w', None, '')],
  steps=['担当者は、Identity Center の本人の名前が付いたロールで読みます。', '相談のバケットだけ、読み取りも記録します。', 'エージェントは、人とは別の ID で動かし、モデルとツールの利用を記録します。', 'ダイジェストのファイルで、記録が変えられていないことを確かめます。', '監査の質問には、Athena の検索で答えます。']),
 code=dict(title='|規制の対象のバケット|だけを記録する', sec='AWS CloudTrail ・ CloudFormation の一部', cap='相談のバケットと、エージェントの利用のデータイベントを選ぶもの', lang='yaml',
  src='''AdvancedEventSelectors:
  - Name: management-events
    FieldSelectors:
      - { Field: eventCategory, Equals: [ Management ] }
  - Name: soudan-objects
    FieldSelectors:
      - { Field: eventCategory, Equals: [ Data ] }
      - { Field: resources.type, Equals: [ "AWS::S3::Object" ] }
      - Field: resources.ARN
        StartsWith: [ "arn:aws:s3:::minato-soudan/" ]
  - Name: agent-invocations
    FieldSelectors:
      - { Field: eventCategory, Equals: [ Data ] }
      - Field: resources.type
        Equals: [ "AWS::BedrockAgentCore::Runtime" ]''', marks=[(7, 'Data', 'データイベントは、件数に応じて料金がかかります。'), (10, 'StartsWith', '対象のバケットだけに絞り、費用を抑えます。'), (15, 'AgentCore…', 'エージェントの実行も、同じ証跡に残します。')]),
 table=dict(title='監査の質問に、|どの記録|が答えるか', cols=['監査の質問', '見る記録'], rows=[('だれが設定を変えたか', 'CloudTrail の管理イベント'), ('だれがファイルを読んだか', 'CloudTrail のデータイベント'), ('AI に何を入力し、何と答えたか', 'Bedrock のモデル呼び出しのログ'), ('エージェントがどのツールを使ったか', 'AgentCore のトレースと、CloudTrail'), ('データベースで何を検索したか', 'Aurora・RDS の監査ログ'), ('当時の設定はどうだったか', 'AWS Config の設定の履歴')], hi=1),
 quiz=[('監査で、特定の S3 のバケットのオブジェクトを読んだ全員の一覧を、毎年求められる。ほかの 500 のバケットは対象外で、費用を抑えたい。どうするか。',
  [('CloudTrail の高度なイベントセレクターで、そのバケットのデータイベントだけを記録する', '必要なバケットの読み書きだけが残り、費用も限られます。'), ('全バケットのデータイベントを記録する', '答えは出せますが、対象外の記録の費用がかかります。'), ('CloudTrail の管理イベントを使う', 'オブジェクトの読み取りは含まれません。'), ('S3 のバージョニングを有効にする', '変更の版は残りますが、読んだ人は分かりません。')]),
  ('監査で「CloudTrail の記録が、保存の後に変えられていないこと」を示す必要がある。どうするか。',
  [('ログファイルの整合性の検証を有効にし、aws cloudtrail validate-logs で確かめる', '1 時間ごとの署名つきのダイジェストで、変更・削除・欠けを見つけられます。'), ('ログのバケットを SSE-KMS で暗号化する', '暗号化は、変更がなかったことの証明になりません。'), ('ログのファイルの更新日時を示す', '日時だけでは、内容の証明になりません。'), ('CloudWatch のアラームを付ける', '通知の機能で、過去の記録の証明にはなりません。')])]),

dict(skill='2.4.5', wrong='監査のたびに画面を撮る', right='証拠を自動で集める',
 need='AWS の側の認証の報告書と、自社の設定の証拠を、いつでも出せるようにしたい',
 L=[('users', '監査の担当', '4 人'), ('ci-file', '画面の写真', '1,200 枚'), ('ci-list', '監査の会社', '')], Lc=['準備に 2 か月', '撮った日の状態しか示せない'],
 R=[('artifact', '⑥ AWS Artifact', 'AWS の報告書'), ('config', '適合パック', '常に評価'), ('ci-list', '監査の会社', '')], Rc=['準備は 3 日', '期間の全体を示せる'],
 prob='年 1 回の監査の準備で、4 人が 2 か月かけて、設定の画面を 1,200 枚撮っている',
 key='「AWS の SOC 報告書・ISO の証明書」→ AWS Artifact。「自社の設定の証拠」→ Config の適合パック',
 kw=('AWS の SOC 2 の報告書を監査に出す', 'AWS Artifact', '自社の側の証拠は Config・Security Hub CSPM'),
 story='記録は 7 年間残ります。監査では、記録のほかに「AWS のデータセンターの安全性」と「自社の設定が規則に合っていること」の証拠も必要です。責任共有モデルの両側の証拠を、いまは手作業で集めています。',
 fig=dict(title='AWS の側と、|自社の側|の証拠を分けて集める',
  groups=[('n', 'AWS の側の証拠', 0, 0, 1, 0), ('sec', '自社の側の証拠', 0, 1, 2, 2)],
  nodes=dict(a=('artifact', 'AWS Artifact', 'SOC・ISO・PCI', 0, 0), g=('ci-doc', '契約', '組織の全体で合意', 1, 0), c=('config', '適合パック', '規則ごとの評価', 0, 1), h=('securityhub', 'Security Hub CSPM', 'PCI DSS の点数', 0, 2), l=('lambda', '月次の集計', '', 1, 1), s=('s3', '証拠の保管', '変更不可', 2, 1), w=('ci-list', '手作業の証拠', '教育・契約', 2, 2), r=('quick', '準拠の一覧', '', 3, 1), u=('users', '監査の会社', '読み取りだけ', 4, 1)),
  edges=[('a', 'g', 1, ''), ('g', 's', None, ''), ('c', 'l', 2, ''), ('h', 'l', None, ''), ('l', 's', 3, ''), ('w', 's', 4, ''), ('s', 'r', None, ''), ('r', 'u', 5, '')],
  steps=['AWS の報告書は、Artifact から取り出します。個人情報の契約なども、組織の全体で結べます。', '適合パックが、自社の設定を規則の番号ごとに評価し続けます。', '毎月の結果を、変更できない形で保存します。', '社員の教育など、AWS では測れない証拠は人が登録します。', '監査の会社には、読み取りだけの画面を見せます。']),
 code=dict(title='規則ごとの|適合パック|を、組織に配る', sec='AWS Config ・ CloudFormation', cap='規則の番号を付けたルールを、全アカウントに展開するもの', lang='yaml',
  src='''KenkoPack:
  Type: AWS::Config::OrganizationConformancePack
  Properties:
    OrganizationConformancePackName: kenko-kisei
    DeliveryS3Bucket: awsconfigconforms-minato-audit
    ExcludedAccounts: [ "222233334444" ]
    TemplateBody: |
      Resources:
        Kisoku31Encryption:
          Type: AWS::Config::ConfigRule
          Properties:
            ConfigRuleName: kisoku-3-1-rds-encrypted
            Source:
              Owner: AWS
              SourceIdentifier: RDS_STORAGE_ENCRYPTED
        Kisoku42Trail:
          Type: AWS::Config::ConfigRule
          Properties:
            ConfigRuleName: kisoku-4-2-trail-enabled
            Source: { Owner: AWS, SourceIdentifier: CLOUD_TRAIL_ENABLED }''', marks=[(2, 'Organization…', '新しく入るアカウントにも、自動で展開します。'), (5, 'awsconfigconforms', '組織の適合パックのバケットは、この名前で始めます。'), (12, 'kisoku-3-1', 'ルールの名前に規則の番号を入れると、報告書を作りやすくなります。')]),
 table=dict(title='証拠は、|だれの責任の範囲か|で集め方が変わる', cols=['証拠', '集め方'], rows=[('データセンター・設備・AWS の運用', 'AWS Artifact の報告書'), ('自社のリソースの設定', 'AWS Config の適合パック'), ('PCI DSS・NIST などの基準との比較', 'Security Hub CSPM の標準'), ('Marketplace の製品の会社の報告書', 'AWS Artifact のサードパーティーの報告書'), ('Audit Manager を既に使っている組織', '継続して使える（2026 年 4 月 30 日から新規の受け付けは終了）')], hi=0),
 quiz=[('監査の会社から、AWS の SOC 2 の報告書と、自社の全アカウントの RDS が暗号化されている証拠を求められた。どうするか。',
  [('SOC 2 は AWS Artifact から取得し、暗号化は AWS Config の適合パックの結果を出す', '責任共有モデルの、AWS の側と利用者の側を分けて示せます。'), ('両方とも、AWS サポートに作成を依頼する', '自社の設定の証拠は、利用者が用意します。'), ('両方とも、AWS Artifact から取得する', 'Artifact に、自社のリソースの設定の証拠はありません。'), ('データセンターを、監査の会社に見学させる', '利用者の依頼による見学は受けていません。報告書を使います。')]),
  ('新しく始める会社が、PCI DSS に沿った設定の評価を、100 アカウントで継続したい。点数と、基準ごとの不足を見たい。どうするか。',
  [('Security Hub CSPM の PCI DSS の標準を、中央設定で全アカウントに有効にする', '基準ごとの評価と点数を、1 か所で見られます。'), ('AWS Audit Manager を新しく設定する', '2026 年 4 月 30 日から、新規の利用者は受け付けていません。'), ('AWS Artifact の PCI DSS の報告書を、そのまま提出する', 'AWS の側の証明で、自社の設定の評価にはなりません。'), ('Trusted Advisor の確認だけを使う', 'PCI DSS の基準ごとの評価はできません。')])]),

dict(skill='2.4.6', wrong='公開の直前に診断する', right='設計の段階で脅威を洗い出す',
 need='健康相談の新機能の危険を、作る前に見つけ、対策の優先順位を決めたい',
 L=[('ci-doc', '設計', ''), ('ci-code', '開発', '4 か月'), ('ci-warn', '侵入テスト', '重大 9 件')], Lc=['作り直しに 2 か月', '同じ問題を繰り返す'],
 R=[('ci-doc', '設計', '⑦ 脅威モデル'), ('ci-code', '開発', '対策つき'), ('ci-check', '侵入テスト', '重大 0 件')], Rc=['作る前に直せる', '残る危険を承認して記録'],
 prob='公開の 1 週間前の侵入テストで、重大な問題が 9 件見つかり、公開が 2 か月遅れた',
 key='「設計の段階で攻撃の方法と対策を決める」→ 脅威モデリング（STRIDE）と、対策の追跡',
 kw=('設計の段階で危険を洗い出す', '脅威モデリング（STRIDE）', '作った後の検査だけでは遅い'),
 story='証拠の準備は 3 日になりました。最後は、これから作るものの危険です。健康相談に、写真を送る機能を足しました。公開の直前の侵入テストで、他人の写真を見られる問題などが見つかり、設計からやり直しました。',
 fig=dict(title='データの流れに、|脅威と対策|を書き込む',
  groups=[('acct', '相談の新機能の設計', 1, 0, 3, 2)],
  nodes=dict(u=('users', 'お客様', '信頼の境界の外', 0, 1), w=('waf', 'WAF・API', '停止の攻撃', 1, 1), id=('cognito', 'Cognito', 'なりすまし', 1, 0), f=('lambda', '写真の処理', '権限の昇格', 2, 1), s=('s3', '写真', '情報の漏えい', 3, 1), t=('cloudtrail', '記録', '否認', 2, 2), k=('kms', '署名', '改ざん', 2, 0), r=('ci-list', '危険の一覧', '点数・担当・期限', 4, 1), a=('users', '責任者', '残る危険を承認', 4, 2)),
  edges=[('u', 'w', 1, ''), ('w', 'id', 2, ''), ('w', 'f', None, ''), ('f', 's', 3, ''), ('f', 't', None, ''), ('f', 'k', None, ''), ('s', 'r', 4, ''), ('r', 'a', 5, '')],
  steps=['データの流れの図を書き、信頼できる範囲の境界に線を引きます。', '境界を越える場所ごとに、STRIDE の 6 つの視点で、起こりうる攻撃を書きます。', '「他人の写真を見る」には、利用者の ID ごとの権限で対策します。', '起こりやすさと影響で点数を付け、担当と期限を決めます。', '対策しない危険は、責任者が承認し、設計が変わるたびに見直します。']),
 code=dict(title='脅威と対策を、|コードと同じ場所|に置く', sec='脅威モデルのファイル ・ YAML', cap='設計の変更と一緒に見直せるように、リポジトリに保存する一覧', lang='yaml',
  src='''system: soudan-photo
threats:
  - id: T1
    stride: InformationDisclosure
    text: 写真の URL を推測し、他人の写真を見る
    score: { likelihood: 4, impact: 5 }
    response: mitigate
    controls: [ presigned-url-5min, owner-check ]
    test: tests/authz/other_user_photo.py
  - id: T2
    stride: DenialOfService
    text: 大きな写真を大量に送り、処理を止める
    score: { likelihood: 3, impact: 3 }
    response: mitigate
    controls: [ waf-rate-limit, max-10mb ]
  - id: T3
    stride: Repudiation
    text: 担当者が、閲覧していないと言う
    score: { likelihood: 2, impact: 4 }
    response: accept
    approved_by: ciso''', marks=[(6, 'score', '起こりやすさと影響の積で、順番を決めます。'), (9, 'test', '対策が続いていることを、自動テストで確かめます。'), (20, 'accept', '対策しないと決めた危険にも、承認した人を残します。')]),
 table=dict(title='STRIDE の|6 つの視点|と、AWS での対策', cols=['視点', '例', '主な対策'], rows=[('なりすまし（S）', '他人としてサインイン', 'Cognito・多要素認証・相互 TLS'), ('改ざん（T）', '注文の金額を変える', '署名・Object Lock'), ('否認（R）', '操作していないと言う', 'CloudTrail・本人の ID'), ('情報の漏えい（I）', '他人の写真を見る', 'IAM の条件・KMS・Macie'), ('サービス停止（D）', '大量の要求', 'Shield・WAF・スロットリング'), ('権限の昇格（E）', '関数から管理者になる', '最小権限・アクセス許可の境界')], hi=3),
 quiz=[('開発の後半で、設計の問題によるセキュリティの手戻りが続いている。設計の段階で、攻撃の方法と対策を体系的に見つけるには、どうするか。',
  [('データの流れの図をもとに、STRIDE で脅威を洗い出し、点数・対策・担当を決める', '境界ごとに 6 つの視点で考えるため、設計の抜けを早く見つけられます。'), ('公開の後に、GuardDuty で攻撃を検出する', '動いているものの検出で、設計の段階では使えません。'), ('公開の前の侵入テストを、2 回に増やす', '見つかる時期が遅く、手戻りは減りません。'), ('全リソースに AWS Shield Advanced を付ける', 'DDoS 攻撃だけの対策で、設計の問題は見つかりません。')]),
  ('脅威モデルで、30 の危険が見つかった。全部に対策する時間はない。最も適切な進め方はどれか。',
  [('起こりやすさと影響で順番を付け、対策・移転・回避・受容を決め、受容は責任者が承認する', '重大なものから対策し、残る危険も明確になります。'), ('見つかった順に対策し、時間切れのものは記録しない', '重大な危険が残っても、だれも気付けません。'), ('対策の簡単なものだけを直す', '影響の大きい危険が残ることがあります。'), ('全部を対策するまで、公開を無期限に延ばす', '小さな危険まで対策することは、事業の目的に合いません。')])]),
]
SERVICES = [('macie', 'Amazon Macie', 'S3 の中の個人情報を見つける'), ('s3', 'Amazon S3 Object Lock', '決めた期間、変更と削除を止める'), ('kms', 'AWS KMS 外部キーストア', 'キーを AWS の外の HSM に置く'), ('cloudtrail', 'AWS CloudTrail', 'データイベントで、読み書きの記録を残す'), ('bedrock', 'Amazon Bedrock', '推論プロファイルで、処理する場所を決める'), ('artifact', 'AWS Artifact', 'AWS の監査の報告書と、契約'), ('config', 'AWS Config', '適合パックで、自社の設定の証拠を集める'), ('orgs', 'AWS Organizations', 'SCP で、使えるリージョンを制限する')]
SOURCES = [D + x for x in ('macie/latest/user/what-is-macie.html|Amazon Macie の概要', 'AmazonS3/latest/userguide/object-lock.html|S3 Object Lock', 'kms/latest/developerguide/keystore-external.html|KMS：外部キーストア', 'bedrock/latest/userguide/cross-region-inference.html|Bedrock：クロスリージョン推論', 'awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html|CloudTrail：データイベント', 'awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html|CloudTrail：ログの整合性の検証', 'artifact/latest/ug/what-is-aws-artifact.html|AWS Artifact の概要', 'config/latest/developerguide/conformance-packs.html|AWS Config：適合パック', 'audit-manager/latest/userguide/audit-manager-availability-change.html|Audit Manager の提供の変更', 'wellarchitected/latest/security-pillar/sec_securely_operate_threat_model.html|Well-Architected：脅威モデル')]
