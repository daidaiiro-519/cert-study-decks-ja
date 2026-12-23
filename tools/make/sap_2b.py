# -*- coding: utf-8 -*-
"""SAP-C03 分野2 その2（タスク 2.2：暗号化とキー・証明書の管理）の原稿。"""
META = dict(id='sap-2b',
 task='2.2',
 title='暗号化とキーの管理',
 part_title='分野2 その2',
 task_ja='暗号化とキー管理のソリューションを設計する',
 hero=('キーと証明書を、', '自動で更新する'),
 hero_sub='AWS KMS・自動キーローテーション・KMS マルチリージョンキー・AWS Certificate Manager・AWS Private CA・AWS CloudHSM・ML-KEM・ML-DSA',
 intro='権限は一時認証情報になりました。次は暗号化です。KMS キーの分離・証明書の自動更新・ポスト量子暗号への移行を、7 つのケースで学びます。',
 how_title='暗号化は、|保管時 → 転送中 → ポスト量子暗号|の順に設計する',
 how=[('1. 保管時の暗号化', 'blue', 'kms:AWS KMS|キーの権限と更新 -> s3:S3・DynamoDB|保存したデータ', ['キーの管理者と利用者の権限を分けます。', 'KMS キーは、180 日ごとに自動で更新します。', '専用の HSM は、カード決済だけに使います。']), ('2. 転送中の暗号化', 'purple', 'acm:ACM・Private CA|証明書の発行と更新 -> alb:ALB・CloudFront|TLS 1.3', ['公開サイトは、ACM の証明書を使います。', '社内は、AWS Private CA の証明書を使います。', '相互 TLS で、接続元の証明書も検証します。']), ('3. ポスト量子暗号', 'green', 'ci-key:ML-KEM|TLS の鍵交換 -> ci-doc:ML-DSA|プログラムの署名', ['20 年間の秘密が必要な通信から移行します。', '鍵交換で、ML-KEM と楕円曲線を併用します。', '15 年使う機器の署名は、ML-DSA で作成します。'])],
 goal='38 枚の証明書と KMS キーを、自動で更新できる構成',
 back='7 つの間違いを直した構成',
 closing=('KMS キーと証明書を', '自動で更新する'),
 rules=[('KMS で要件を満たせるかを先に確認する', 'CloudHSM は、専用の HSM が必要な処理だけに使う'), ('KMS キーと証明書の更新を自動化する', '自動キーローテーションと、ACM の DNS 検証を使う'), ('長期間の秘密が必要な通信から移行する', 'TLS 1.3 で、ML-KEM を併用する鍵交換を使う')],
 next='次は「分野2 その3・複数アカウントのガバナンス」（タスク 2.3）',
 terms={'カスタマーマネージドキー': 'キーポリシー・ローテーション・削除を、利用者が管理する KMS キー', 'HSM': 'ハードウェアセキュリティモジュール。キーを外に出さずに保管し、暗号化や署名を実行する専用の機器', 'エイリアス': 'KMS キーに付ける別名。参照先の KMS キーを、後から変更できる', 'グラント': 'KMS キーの使用を、AWS のサービスなどのプリンシパルに一時的に許可する機能', '暗号化コンテキスト': '暗号化のときに指定する、名前と値の組。復号のときも同じ値が必要で、CloudTrail に記録される', 'オンデマンドローテーション': '自動の間隔を待たずに、KMS キーのキーマテリアルを更新する機能', 'マルチリージョンキー': '複数のリージョンで、同じキー ID とキーマテリアルを使える KMS キー', 'プライマリキー': 'マルチリージョンキーのうち、レプリカキーを作成する元になる KMS キー', 'レプリカキー': 'プライマリキーから別のリージョンに作成した、同じキー ID とキーマテリアルを持つ KMS キー', '認証局': '証明書に署名して発行する機関（CA）。社内で運用する方法と、AWS Private CA を使う方法がある', 'ルート CA': '証明書の信頼の起点になる、最上位の認証局。自分の証明書に、自分で署名する', '下位 CA': '上位の認証局に署名され、サーバーやクライアントの証明書を発行する認証局', '証明書': 'X.509 証明書。パブリックキーと所有者の情報に、認証局が署名した電子証明書', 'パブリック証明書': 'ブラウザが信頼する公開の認証局が発行した証明書。ACM では Amazon の認証局が発行する', 'CA 証明書': '認証局のパブリックキーを含む証明書。その認証局が発行した証明書の検証に使う', '自己署名': '認証局ではなく、自分のプライベートキーで証明書に署名すること。接続先を、第三者が証明しない', 'プライベートキー': 'パブリックキーと対になる、所有者だけが保管するキー（秘密鍵）。署名に使う', 'パブリックキー': 'プライベートキーと対になる、公開してもよいキー（公開鍵）。署名の検証に使う', 'DNS 検証': 'ACM が指定する CNAME レコードを DNS に登録し、ドメインの所有を確認する方法', '相互 TLS': 'サーバーと接続元の両方が証明書を提示し、互いに検証する TLS の認証（mTLS）', 'トラストストア': '接続元の証明書の検証に使う、信頼する CA 証明書の一覧', 'CRL': '証明書失効リスト。有効期間の途中で無効にした証明書の一覧', '接続ログ': 'ALB への接続ごとに、TLS のバージョンや証明書の情報を記録するログ', 'ACME': '証明書の発行と更新を自動化する、標準のプロトコル', 'PKCS #11': 'アプリから HSM のキーを使うための、標準の API', 'JCE': 'Java のアプリで暗号化や署名を実行するための、標準の API', 'Client SDK': 'アプリから CloudHSM に接続し、暗号化や署名を実行するためのライブラリ', 'クォーラム認証': '重要な操作に、決めた人数の管理者の承認を必須にする CloudHSM の機能', 'CloudHSM キーストア': '自社の CloudHSM クラスターに保管したキーを、KMS キーとして使う機能', '外部キーストア': 'AWS の外の HSM に保管したキーを、KMS キーとして使う機能（XKS）', 'TDE': 'Transparent Data Encryption。データベースのファイルを、保存するときに暗号化する機能', 'ポスト量子暗号': '量子コンピューターを使っても、解読や偽造が難しい暗号の方式。ML-KEM や ML-DSA など', '鍵交換': 'TLS などの接続の始めに、通信の暗号化に使う鍵を、双方で共有する処理', 'ML-KEM': '通信する双方が、共有シークレットを安全に作るための、ポスト量子暗号の標準の方式', 'ML-DSA': 'デジタル署名のための、ポスト量子暗号の標準の方式', '楕円曲線': '鍵交換や署名に広く使われている方式。量子コンピューターで解読される恐れがある', 'RSA': '暗号化と署名に広く使われている方式。量子コンピューターで解読される恐れがある', '共有シークレット': '通信する双方だけが持つ、共通の秘密の値。暗号化の鍵を作る元になる', '暗号スイート': 'TLS の接続で使う、暗号化や認証の方式の組み合わせ', 'マニフェスト': 'ここでは、配布するファイルの名前とハッシュ値を並べた JSON のファイル', 'オリジン': 'CloudFront が、配信するコンテンツを取得する元のサーバー。S3 バケットや ALB など', 'クラスター': 'ここでは、キーを同期して使う、CloudHSM の HSM のまとまり', 'スナップショット': 'ある時点の、EBS ボリュームや DB インスタンスのデータを保存したコピー', 'レコード': 'DNS に登録する、ドメイン名と値の組。CNAME や CAA などの種類がある', 'レプリカ': '同じデータを複製して、別のリージョンなどに置いたもの', 'S3': 'Amazon S3。データをオブジェクトとしてバケットに保存するストレージサービス', 'バケット': 'S3 で、オブジェクトを保存する入れ物。暗号化やアクセスの権限を設定する単位', 'RDS': 'Amazon RDS。MySQL などのリレーショナルデータベースを、マネージドで提供するサービス', 'Aurora': 'Amazon Aurora。MySQL・PostgreSQL と互換性がある、AWS のリレーショナルデータベース', 'DynamoDB': 'Amazon DynamoDB。キーと値の形でデータを保存する、NoSQL のデータベースサービス', 'グローバルテーブル': 'DynamoDB のテーブルを、複数のリージョンに複製する機能。どのリージョンでも読み書きできる', 'Aurora Global Database': 'Aurora のデータベースを、別のリージョンに複製する機能', 'EBS': 'Amazon EBS。EC2 インスタンスに接続して使う、ブロックストレージのサービス', 'Secrets Manager': 'AWS Secrets Manager。パスワードなどのシークレットを保管し、自動でローテーションするサービス', 'Lambda': 'AWS Lambda。サーバーを管理せずに、コードを実行するサービス', 'VPC': 'Amazon VPC。AWS の中に作る、論理的に分離した仮想ネットワーク', 'サブネット': 'VPC の IP アドレスの範囲を区切ったもの。1 つの AZ の中に作る', 'セキュリティグループ': 'リソースごとに、許可する通信を指定する仮想ファイアウォール', 'API Gateway': 'Amazon API Gateway。API を作成・公開・管理するサービス', 'Route 53': 'Amazon Route 53。ドメイン名の DNS のレコードを管理し、名前解決に応答するサービス', 'ALB': 'Application Load Balancer。HTTP・HTTPS のリクエストを、複数のターゲットに振り分ける', 'DSSE-KMS': 'KMS キーを使い、独立した 2 つの層で暗号化する、S3 のサーバー側の暗号化', 'CloudHSM': 'AWS CloudHSM。専用の HSM を、自社の VPC から使うサービス', 'AWS CloudHSM': '専用の HSM を、自社の VPC から使うサービス', 'Private CA': 'AWS Private CA。社内用の認証局を作成し、証明書を発行するマネージドサービス', 'ディストリビューション': 'CloudFront で、配信するドメイン名・オリジン・証明書などをまとめた設定の単位', 'アクセスログ': 'ALB が処理したリクエストごとに、時刻やパスなどを記録するログ', 'ターゲット': 'ALB がリクエストを転送する先。EC2 インスタンスやコンテナなど', 'アカウント': 'AWS アカウント。リソース・権限・請求を分離する単位', 'EventBridge': 'Amazon EventBridge。イベントを受信し、ルールに一致したものをターゲットに送信するサービス', 'IAM ロール': 'ユーザーやサービスが引き受けて、一時的な認証情報で権限を使う IAM の ID', 'HMAC': '共通の秘密の値から認証コードを作り、データが改ざんされていないことを検証する方式', 'クロスリージョンレプリケーション': 'S3 のオブジェクトを、別のリージョンのバケットに自動で複製する機能（CRR）', 'TLS': '通信の暗号化と、接続先の証明に使う標準のプロトコル', 'HTTPS': 'TLS で暗号化した HTTP の通信', 'AZ': 'アベイラビリティーゾーン。リージョンの中で、電源とネットワークが独立したデータセンターのまとまり', 'CloudFormation': 'AWS CloudFormation。テンプレートに定義した AWS のリソースを、まとめて作成・更新するサービス', 'CloudFront': 'Amazon CloudFront。世界中のエッジロケーションから、コンテンツを配信するサービス', 'コンテナイメージ': 'コンテナの実行に使う、アプリケーションと依存関係をまとめたファイル', 'kms:Decrypt': 'KMS キーでの復号を許可する IAM アクション', 'kms:GenerateDataKey': 'KMS キーでのデータキーの生成を許可する IAM アクション'},
 d_how='''章 タスク 2.2 で問われるのは、カスタマーマネージドキー、証明書の管理、専用の HSM、ポスト量子暗号の 4 つです。
章 どのデータでも、復号できる IAM ロール、キーと証明書を更新する方法、秘密にする年数の 3 つを決めます。
読 左の列は保存したデータ、中央の列は通信、右の列は量子コンピューターでの解読に備える方式です。''',
 d_task='''章 KMS のカスタマーマネージドキーと自動キーローテーションで、保管時の暗号化を設計します。
章 ACM と AWS Private CA で証明書を管理し、TLS 1.3 と相互 TLS で通信を暗号化します。
章 専用の HSM が必要な規制には CloudHSM、将来の解読と署名の偽造には ML-KEM と ML-DSA で対応します。
読 ケース 1・2 が KMS キー、ケース 3・4 が証明書、ケース 5 が CloudHSM、ケース 6・7 がポスト量子暗号です。''',
 goal_g='''
 u=users:お客様 | f=cloudfront:Amazon CloudFront／公開サイト | c=acm:AWS Certificate Manager／証明書の自動更新#3 | k=kms:AWS KMS／会員とカード番号のキー#1 | r=kms:KMS マルチリージョンキー／レプリカキー#2
 . | a=alb:Application Load Balancer／健康相談の ML-KEM#6 | h=hsm:AWS CloudHSM／3 つの AZ#5 | e=ecs:Amazon ECS／決済アプリ | b=alb:Application Load Balancer／相互 TLS#4
 d=device:店舗の機器 | s=s3:Amazon S3／プログラムと署名 | g=codebuild:AWS CodeBuild／署名の処理 | q=kms:AWS KMS／ML-DSA のキー#7 | p=acm:AWS Private CA／社内の証明書#4
 [cloud] f c k r a h e b s g q p [acct 通販アカウント] f c [acct 会員アカウント] k r [region 大阪リージョン] r [acct 健康相談アカウント] a [acct 決済アカウント] h e b [acct 共通ツールアカウント] s g q [acct 監査アカウント] p [dc 実店舗 30 店] d
 u>f; u>a; c>f; k>r dash; p>b; b>e; e>h; g>q; g>s; s>d''',
 d_goal='''章 会員データの KMS キーは、180 日ごとに自動で更新します。カード番号は、大阪のレプリカキーでも復号できます。
章 公開サイトの 38 枚の証明書は ACM、社内の 60 サービスの証明書は AWS Private CA が発行します。
章 準備中のカード決済は CloudHSM、健康相談は ML-KEM を使います。店舗の機器のプログラムには、ML-DSA で署名します。
読 上の段が公開サイトの証明書と会員データの KMS キー、中央の段が健康相談とカード決済、下の段が店舗の機器の署名と社内の認証局です。''',
 no=('IP', 'RAW', 'バイト', 'コマンド', 'ソフトウェア', 'アーキテクチャ', '回復力', 'ガバナンス', 'コンプライアンス', 'IP アドレス', '準拠', '実行環境', 'リクエスト', 'リソース', 'デプロイ', 'イベント', 'ドメイン', '可用性', 'インポート', 'Lambda 関数', 'アベイラビリティーゾーン'))
CASES = [
dict(skill='2.2.1',
 t='|カスタマーマネージドキー|で、会員データの復号を制限する',
 wrong='AWS マネージドキーのまま運用する',
 right='カスタマーマネージドキーに変更する',
 need='会員データを復号できるロールを限定し、KMS キーを 180 日ごとに自動で更新したい',
 cmp='''
 o=users:S3 の管理者 | s=s3:Amazon S3／会員のデータ | k-=kms:AWS KMS／AWS マネージドキー & c+=kms:AWS KMS／カスタマーマネージドキー
 . | m=ecs:Amazon ECS／会員アプリ | p-=ci-doc:キーポリシー／変更できない & q+=ci-doc:キーポリシー／会員アプリだけを許可
 [cloud] m s k c p q
 - m>s; s>k; o>s bad 読める; p>k
 + m>s; s>c; o>s x 拒否; q>c''',
 prob='監査で、S3 の管理者が会員 200 万人の個人情報を読めることと、KMS キーの更新の間隔を決められないことを指摘された',
 key='「復号できるロールを限定」「更新の間隔を指定」「すぐに無効化」→ KMS のカスタマーマネージドキー',
 kw=('SSE-KMS のまま、KMS へのリクエストのコストを削減したい', 'S3 バケットキーを有効にする', 'バケット単位の短期のデータキーを、S3 が再利用する'),
 d='''場 人とアプリの権限は、一時認証情報になりました。次は、S3 に保存した会員 200 万人のデータの、保管時の暗号化です。
場 会員のバケットは、AWS マネージドキー（aws/s3）で暗号化していました。監査で、S3 の管理者も個人情報を読めることが分かりました。
し SSE-KMS のオブジェクトを読むには、`s3:GetObject` と `kms:Decrypt` の両方の許可が必要です。
し AWS マネージドキーのキーポリシーは、同じアカウントで S3 の権限を持つロールに、S3 を経由した復号を許可します。利用者は変更できません。
ほ SSE-S3 では、KMS の権限の確認がありません。`s3:GetObject` を持つロールは、すべて読めます。
試 「漏えいの疑いがあり、すべての復号をすぐに止める」→ カスタマーマネージドキーを、`DisableKey` で無効にします。
注 バケットの既定の暗号化を変更しても、既存のオブジェクトは前のキーのままです。`UpdateObjectEncryption` で、データをコピーせずに変更できます。''',
 fig=dict(title='|キーポリシー|で、キーの管理者と利用者の権限を分離する', g='''
 a=users:キーの管理者 | p=ci-doc:キーポリシー／管理と利用を分離 | k=kms:AWS KMS／会員データのキー | l=cloudtrail:AWS CloudTrail／キーの使用の記録
 . | m=ecs:Amazon ECS／会員アプリのロール | s=s3:Amazon S3／会員のバケット | .
 o=users:S3 の管理者 | . | . | .
 [acct 会員アカウント] p k l m s
 a>p 1 設定; p>k; m>s 2; s>k 3 復号; k>l 4; o>s 5 x''', steps=['キーの管理者が、キーポリシーと 180 日ごとの自動キーローテーションを設定します。自分には、復号を許可しません。', '会員アプリが、IAM ロールの一時認証情報で、S3 の会員のデータを読み取ります。', 'S3 が、会員アプリの権限で KMS を呼び出します。KMS は、キーポリシーを確認してデータキーを復号します。', 'CloudTrail が、KMS キーを使用したロールと時刻を記録します。', 'S3 の管理者がオブジェクトを読もうとすると、kms:Decrypt の許可がないため拒否されます。'], d='''し 自動キーローテーションは、新しいキーマテリアルを追加します。キー ID と ARN は変わらず、前のデータは古いキーマテリアルで復号します。
し 既定のキーポリシーには、アカウント（root）を許可する文があり、IAM ポリシーでもキーの権限を渡せます。この文を書かないと、キーポリシーのロールに限定できます。
ほ S3 のバケットポリシーでも読み取りを制限できますが、S3 の管理者はバケットポリシーを変更できます。KMS キーの権限は、S3 の権限とは別に管理できます。
試 「AWS のサービスに、キーの使用を一時的に許可する」→ キーポリシーの変更ではなく、グラント（`CreateGrant`）を使います。
注 `kms:PutKeyPolicy` を持つ管理者は、自分に復号を許可できます。キーポリシーの変更を EventBridge で検出し、SNS で通知します。'''),
 code=dict(title='会員アプリだけに復号を許可する、|KMS キー|を定義する', sec='CloudFormation ・ AWS KMS', cap='180 日ごとに自動で更新し、S3 を経由した復号だけを許可する KMS キーの CloudFormation テンプレート', lang='yaml', src='''MemberKey:
  Type: AWS::KMS::Key
  Properties:
    EnableKeyRotation: true
    RotationPeriodInDays: 180
    KeyPolicy:
      Statement:
        - Sid: KeyAdmin
          Effect: Allow
          Principal: { AWS: !Ref KeyAdminRoleArn }
          Action: [ "kms:Put*", "kms:Enable*", "kms:Disable*",
            "kms:Describe*", "kms:Get*", "kms:ScheduleKeyDeletion" ]
          Resource: "*"
        - Sid: UseViaS3
          Effect: Allow
          Principal: { AWS: !Ref MemberAppRoleArn }
          Action: [ "kms:Decrypt", "kms:GenerateDataKey" ]
          Resource: "*"
          Condition: { StringEquals: { "kms:ViaService":
            "s3.ap-northeast-1.amazonaws.com" } }''', marks=[(5, '180', '90〜2,560 日で指定します。省略すると 365 日です。'), (11, 'kms:Put*', '管理の操作だけを許可します。kms:Decrypt は含めません。'), (19, 'kms:ViaService', '東京リージョンの S3 を経由したリクエストだけを許可します。')], d='''し S3 は、暗号化コンテキストにオブジェクトの ARN を渡します。条件キー `kms:EncryptionContext:aws:s3:arn` で、対象のバケットも限定できます。
し スタックを削除すると、KMS キーは既定で 30 日の待機の後に削除されます。`DeletionPolicy: Retain` で、誤った削除を防ぎます。
ほ アプリの設定に、キー ID の代わりにエイリアスを書くと、別の KMS キーに切り替えるときも、アプリの変更は不要です。
注 作成するロールが `kms:PutKeyPolicy` を使えないキーポリシーは、KMS が拒否します。だれも管理できないキーになるのを防ぐためです。'''),
 table=dict(title='S3 の暗号化の方式を、|利用者が管理する内容|で選ぶ', cols=['暗号化の方式', '利用者が管理できること', '向く要件'], rows=[('SSE-S3', 'なし（S3 の既定）', '保管時の暗号化だけが必要'), ('SSE-KMS（AWS マネージドキー）', 'なし（使用は CloudTrail に記録）', 'キーの使用の記録が必要'), ('SSE-KMS（カスタマーマネージドキー）', 'キーポリシー・更新の間隔・無効化', '復号できるロールの限定、アカウント間の共有'), ('DSSE-KMS', 'SSE-KMS と同じ', '2 重の暗号化を求める規制'), ('クライアント側の暗号化', 'キーと暗号化の処理のすべて', 'S3 に平文を渡せない規制')], hi=2, d='''し DSSE-KMS は、オブジェクトに独立した 2 つの層の暗号化を適用します。S3 バケットキーは使えません。
し SSE-C は、リクエストごとに利用者がキーを渡す方式です。バケットの設定で、SSE-C での新しい保存をブロックできます。
ほ クライアント側の暗号化では、S3 も平文を扱いません。その代わり、Athena などの AWS のサービスで、中身を分析できなくなります。
試 「SSE-KMS でないアップロードを拒否する」→ バケットポリシーで、`s3:x-amz-server-side-encryption` の条件を使います。
注 AWS マネージドキーは、別のアカウントのロールに許可できません。アカウント間で共有するデータには使えません。'''),
 quiz=[('決済サービスの会社が、S3 の取引データを暗号化する。規制により、キーを 90 日ごとに更新し、使用を記録し、漏えいの疑いがあればすぐに無効化する。運用の負担を最小にするには、どうするか。', [('KMS のカスタマーマネージドキーを作り、自動キーローテーションの間隔を 90 日にする', '間隔は 90 日から指定できます。使用は CloudTrail に記録され、すぐに無効化できます。'), ('SSE-KMS で、AWS マネージドキー（aws/s3）を使う', '更新は約 1 年ごとで変更できません。利用者がキーを無効化することもできません。'), ('90 日ごとに新しい KMS キーを作り、エイリアスを切り替える Lambda 関数を実行する', '要件は満たせますが、関数の運用と、前のデータを復号する古いキーの管理が増えます。'), ('SSE-S3 を使い、バケットポリシーで HTTPS を必須にする', '更新の間隔の指定も、キーの使用の記録も、無効化もできません。')], '更新の間隔と無効化を管理するときは、カスタマーマネージドキーを使います。'), ('自社の HSM で作成したキーマテリアルを、KMS キーにインポートして使っている。キー ID を変えずに、1 年ごとに更新したい。どうするか。', [('新しいキーマテリアルをインポートし、オンデマンドローテーションを実行する', 'RotateKeyOnDemand は、インポートしたキーにも対応します。前のデータも復号できます。'), ('自動キーローテーションを有効にし、間隔を 365 日にする', '自動の対象は、KMS がキーマテリアルを作成した対称暗号化キーだけです。'), ('新しい KMS キーを作り、エイリアスの参照先を切り替える', 'アプリの設定は変わりませんが、キー ID が変わります。'), ('キーマテリアルを削除し、新しい値をインポートする', '削除したキーマテリアルで暗号化したデータを、復号できなくなります。')], 'インポートしたキーマテリアルは、オンデマンドローテーションで更新します。')]),

dict(skill='2.2.1',
 t='|KMS マルチリージョンキー|で、大阪でも同じ暗号文を復号する',
 wrong='東京の KMS キーだけで暗号化する',
 right='大阪リージョンにレプリカキーを作る',
 need='アプリで暗号化したカード番号を、東京リージョンの障害のときも大阪で復号したい',
 cmp='''
 a=ecs:Amazon ECS／東京の会員アプリ | d=dynamodb:DynamoDB グローバルテーブル／カード番号の暗号文を複製 | b=ecs:Amazon ECS／大阪の会員アプリ
 k-=kms:AWS KMS／単一リージョンのキー & m+=kms:KMS マルチリージョンキー／プライマリキー | . | r+=kms:KMS マルチリージョンキー／レプリカキー
 [region 東京リージョン] a k m [region 大阪リージョン] b r
 - a>d; d>b; a>k; b>k bad 復号できない
 + a>d; d>b; a>m; b>r; m>r dash 同期''',
 prob='復旧の訓練で、大阪のアプリが東京の KMS キーを呼び出せず、DynamoDB のカード番号の項目を復号できなかった',
 key='「アプリが暗号化したデータを、別のリージョンでも復号」→ KMS マルチリージョンキーのレプリカキー',
 kw=('暗号化した RDS のスナップショットを、別のリージョンにコピーしたい', 'コピー先のリージョンの KMS キーを指定する', 'RDS が、コピー先のキーで暗号化し直す'),
 d='''場 会員のバケットは、会員アプリだけが復号できるようになりました。大阪リージョンには、ディザスタリカバリ用に会員のデータを複製しています。
場 会員アプリは、カード番号の項目を KMS キーで暗号化してから、DynamoDB に保存します。東京の KMS を使わない訓練で、大阪のアプリは復号に失敗しました。
し プライマリキーとレプリカキーは、キーマテリアルが同じ KMS キーです。どちらかで作った暗号文を、もう一方で復号できます。
し 自動キーローテーションは、プライマリキーで設定します。新しいキーマテリアルは、KMS がレプリカキーに同期します。
ほ S3 や RDS のように AWS のサービスが暗号化するデータは、複製のときに、複製先のキーで暗号化し直します。
試 「Secrets Manager のシークレットを、大阪リージョンでも使う」→ シークレットのレプリケーションで、複製先の KMS キーを指定します。
注 単一リージョンのキーは、マルチリージョンキーに変更できません。新しいキーを作り、データを暗号化し直します。''',
 fig=dict(title='|レプリカキー|で、DynamoDB の暗号文を大阪で復号する', g='''
 . | s=s3:Amazon S3／会員のバケット | d=dynamodb:DynamoDB グローバルテーブル／東京のレプリカ | a=ecs:Amazon ECS／会員アプリ | k=kms:KMS マルチリージョンキー／プライマリキー
 y=kms:AWS KMS／大阪の S3 用のキー | t=s3:Amazon S3／大阪のバケット | e=dynamodb:DynamoDB グローバルテーブル／大阪のレプリカ | b=ecs:Amazon ECS／大阪の会員アプリ | r=kms:KMS マルチリージョンキー／レプリカキー
 [acct 会員アカウント] * [region 東京リージョン] k a d s [region 大阪リージョン] r b e t y
 a>k 1 暗号化; a>d 2; d>e 3 dash; e>b; b>r 4 復号; s>t 5 dash; t>y; k>r dash 同期''', steps=['会員アプリが、東京のプライマリキーを使い、カード番号の項目を暗号化します。', '会員アプリが、カード番号の暗号文を DynamoDB のテーブルに保存します。', 'DynamoDB グローバルテーブルが、暗号文のまま大阪リージョンに複製します。', '大阪の会員アプリが、大阪のレプリカキーで復号します。東京の KMS は呼び出しません。', 'S3 は、複製のときに大阪の KMS キーで暗号化し直します。このキーは、単一リージョンのキーです。'], d='''し DynamoDB の項目の暗号化には、AWS Database Encryption SDK を使えます。暗号化する属性を指定し、データキーを KMS キーで暗号化します。
し DynamoDB のテーブルの保管時の暗号化は、別の設定です。レプリカのリージョンごとに、KMS キーを指定します。
ほ AWS Encryption SDK では、データキーを、2 つのリージョンの別々の KMS キーで暗号化する方法もあります。リージョンごとに、キーマテリアルを分けられます。
試 「東京リージョンの障害中に、大阪で新しいデータを暗号化する」→ レプリカキーで `GenerateDataKey` を実行できます。プライマリキーの変更は不要です。
注 KMS の料金とクォータは、プライマリキーとレプリカキーのそれぞれに適用されます。'''),
 code=dict(title='大阪リージョンに、|レプリカキー|を作成する', sec='CloudFormation ・ AWS KMS', cap='東京のプライマリキーから、大阪リージョンにレプリカキーを作成する CloudFormation テンプレート', lang='yaml', src='''CardKeyOsaka:
  Type: AWS::KMS::ReplicaKey
  Properties:
    PrimaryKeyArn: !Ref TokyoKeyArn   # ...:key/mrk-1a2b
    KeyPolicy:
      Statement:
        - Effect: Allow
          Principal: { AWS: !Ref OsakaAppRoleArn }
          Action: [ "kms:Decrypt", "kms:GenerateDataKey" ]
          Resource: "*"
        - Effect: Allow
          Principal: { AWS: !Ref KeyAdminRoleArn }
          Action: [ "kms:Put*", "kms:Describe*" ]
          Resource: "*"''', marks=[(4, 'mrk-', 'マルチリージョンキーのキー ID は、mrk- で始まります。'), (5, 'KeyPolicy', 'キーポリシーは同期されません。大阪のロールをここで許可します。'), (9, 'kms:GenerateDataKey', '障害のときに、大阪で新しいデータを暗号化するための権限です。')], d='''し 東京のプライマリキーは、`MultiRegion: true` を指定して作成します。レプリカキーの KeySpec と KeyUsage は、プライマリキーと同じになります。
し このテンプレートは、大阪リージョンのスタックで使います。CloudFormation StackSets を使うと、複数のリージョンにまとめてデプロイできます。
ほ キーマテリアルをインポートしたキーでは、KMS は値を同期しません。レプリカキーにも、同じ値をインポートします。
注 レプリカキーがある間は、プライマリキーを削除できません。先に、大阪のレプリカキーを削除します。'''),
 table=dict(title='別リージョンへの複製で使うキーを、|暗号化の主体|で選ぶ', cols=['複製するデータ', '暗号化の主体', '複製先で使う KMS キー'], rows=[('アプリが暗号化した項目', '利用者のアプリ', 'マルチリージョンキーのレプリカキー'), ('S3 のクロスリージョンレプリケーション', 'Amazon S3', '複製先のバケットのリージョンのキー'), ('RDS・EBS のスナップショットのコピー', 'Amazon RDS・Amazon EBS', 'コピー先のリージョンのキー'), ('Aurora Global Database', 'Amazon Aurora', 'セカンダリのリージョンのキー'), ('Secrets Manager のレプリカ', 'AWS Secrets Manager', 'レプリカのリージョンのキー')], hi=0, d='''し S3 は、SSE-KMS のオブジェクトを既定では複製しません。ルールで `SseKmsEncryptedObjects` を有効にし、`ReplicaKmsKeyID` で複製先のキーを指定します。
し レプリケーションの IAM ロールには、東京のキーの `kms:Decrypt` と、大阪のキーの `kms:Encrypt` を許可します。
ほ S3 でも、マルチリージョンキーを使えます。`UseSourceMultiRegionKey` を指定すると、複製元のキーに関連するレプリカキーで暗号化します。
試 「暗号化していない RDS の DB インスタンスを暗号化する」→ KMS キーを指定してスナップショットをコピーし、新しい DB インスタンスに復元します。'''),
 quiz=[('モバイル決済の会社が、口座番号をアプリの中で KMS キーを使って暗号化し、DynamoDB グローバルテーブルに保存している。東京リージョンが停止しても、大阪リージョンのアプリで復号を続けたい。どうするか。', [('KMS マルチリージョンキーで暗号化し、大阪リージョンにレプリカキーを作る', 'レプリカキーは同じキーマテリアルを持つため、東京の KMS を呼び出さずに復号できます。'), ('大阪のアプリの設定に、東京の KMS キーの ARN を指定する', '東京リージョンの停止中は、KMS を呼び出せないため復号できません。'), ('大阪に単一リージョンのキーを作り、東京と同じエイリアスを付ける', 'エイリアスが同じでもキーマテリアルが違うため、東京で作った暗号文を復号できません。'), ('DynamoDB のテーブルの暗号化を、カスタマーマネージドキーに変更する', 'テーブルの保管時の暗号化の設定です。アプリが暗号化した項目の復号には使えません。')], 'アプリが暗号化したデータを複数のリージョンで復号するときは、マルチリージョンキーを使います。'), ('暗号化した EBS スナップショットを別のアカウントに共有したが、相手のアカウントでボリュームを作成できない。スナップショットは、AWS マネージドキー（aws/ebs）で暗号化している。どうするか。', [('カスタマーマネージドキーを指定してコピーし、コピーとキーの両方を共有する', 'カスタマーマネージドキーなら、キーポリシーで別のアカウントに使用を許可できます。'), ('aws/ebs のキーポリシーに、相手のアカウントを追加する', 'AWS マネージドキーのキーポリシーは変更できません。'), ('AWS RAM で、aws/ebs のキーを相手のアカウントに共有する', 'KMS キーは、AWS RAM で共有できるリソースではありません。'), ('マルチリージョンキーで暗号化し、相手のアカウントにレプリカキーを作る', 'レプリカキーは、同じアカウントの別のリージョンだけに作成できます。')], 'アカウント間で共有するスナップショットは、カスタマーマネージドキーで暗号化します。')]),

dict(skill='2.2.2',
 t='|AWS Certificate Manager|で、サイトの証明書を自動更新する',
 wrong='購入した証明書を手作業で更新する',
 right='ACM の証明書を DNS で検証する',
 need='公開サイトの 38 枚の証明書を、期限の前に自動で更新し、TLS 1.3 で通信したい',
 cmp='''
 u=users:お客様 | b=alb:Application Load Balancer／通販サイト | .
 o-=users:運用の担当者／表計算で期限を管理 | f-=acm:AWS Certificate Manager／インポートした証明書 & c+=acm:AWS Certificate Manager／発行した証明書 | r+=r53:Amazon Route 53／検証用の CNAME
 [cloud] b f c r
 - u>b bad 期限切れ; f>b; o>f
 + u>b TLS 1.3; c>b 自動更新; r>c''',
 prob='担当者の休暇中に証明書の期限が切れ、通販サイトが 3 時間停止した。38 枚の証明書を、表計算と手作業で更新していた',
 key='「公開サイトの証明書」「期限の前に自動更新」「運用の負担を最小に」→ ACM のパブリック証明書と DNS 検証',
 kw=('EC2 で運用する NGINX で、ACM の証明書を使いたい', 'エクスポート可能なパブリック証明書', '発行のときにエクスポートを有効にする（有料）'),
 d='''場 会員のデータは、大阪リージョンでも復号できるようになりました。次は、お客様と通販サイトの間の、転送中の暗号化です。
場 38 枚の証明書は外部の認証局で購入し、担当者が ACM にインポートしていました。業界の規則で、公開の証明書の有効期間は 2026 年 3 月から最長 200 日です。
し ACM が発行するパブリック証明書の有効期間は、198 日です。期限の 45 日前から自動で更新し、証明書の ARN は変わりません。
し 自動更新には、証明書が ALB や CloudFront に関連付けられていることと、検証用の CNAME レコードが DNS に残っていることが必要です。
ほ メール検証では、更新のたびに、ドメインの管理者がメールで承認します。DNS 検証では、この作業がありません。
試 「ACM の証明書を自動更新できない」→ CNAME レコードが削除されていないか、CAA レコードが Amazon の認証局を許可しているかを確認します。''',
 fig=dict(title='CloudFront と ALB の証明書を、|ACM|で自動更新する', g='''
 . | c1=acm:AWS Certificate Manager／CloudFront の証明書 | r=r53:Amazon Route 53／検証用の CNAME | c2=acm:AWS Certificate Manager／ALB の証明書 | v=eventbridge:Amazon EventBridge／期限のイベント
 u=users:お客様 | f=cloudfront:Amazon CloudFront／公開サイト | . | b=alb:Application Load Balancer／通販サイト | n=sns:Amazon SNS／メールで通知
 . | . | . | . | o=users:運用の担当者
 [acct 通販アカウント] c1 r c2 v f b n [region バージニア北部] c1 [region 東京リージョン] c2 v b n
 u>f 1 TLS 1.3; f>b 2; c1>f; c2>b; r>c1,c2 3 検証; c2>v 4; v>n 5; n>o''', steps=['お客様が、TLS 1.3 で CloudFront に接続します。CloudFront の証明書は、バージニア北部の ACM で発行します。', 'CloudFront が、東京の ALB に HTTPS で接続します。ALB の証明書は、東京の ACM で発行します。', 'ACM が、Route 53 の CNAME レコードでドメインの所有を検証し、期限の 45 日前から自動で更新します。', '証明書を更新できないまま期限が近づくと、ACM が EventBridge に 1 日 1 回イベントを送信します。', 'EventBridge のルールが SNS のトピックに渡し、運用の担当者にメールで通知します。'], d='''し CloudFront の TLS のバージョンは、セキュリティポリシーで決めます。`TLSv1.3_2025` は TLS 1.3 だけ、`TLSv1.2_2025` は TLS 1.2 も受け付けます。
し 期限のイベントは、既定で 45 日前に始まります。`PutAccountConfiguration` の `DaysBeforeExpiry` で変更できます。
ほ AWS Config の `acm-certificate-expiration-check` は、期限の近い証明書を非準拠として検出します。複数アカウントの結果は、Config アグリゲータで集計します。
試 「CloudFront が 502 エラーを返す。オリジンの EC2 は自己署名の証明書を使う」→ オリジンにも、信頼された認証局の証明書が必要です。'''),
 code=dict(title='ACM の証明書と、|TLS 1.3 のリスナー|を作成する', sec='CloudFormation ・ ACM と ELB', cap='DNS で検証する証明書と、その証明書を使う HTTPS のリスナーを作成する CloudFormation テンプレート', lang='yaml', src='''ShopCert:
  Type: AWS::CertificateManager::Certificate
  Properties:
    DomainName: shop.example.com
    ValidationMethod: DNS
    DomainValidationOptions:
      - DomainName: shop.example.com
        HostedZoneId: !Ref ZoneId
HttpsListener:
  Type: AWS::ElasticLoadBalancingV2::Listener
  Properties:
    LoadBalancerArn: !Ref Alb
    Port: 443
    Protocol: HTTPS
    SslPolicy: ELBSecurityPolicy-TLS13-1-2-Res-2021-06
    Certificates: [ { CertificateArn: !Ref ShopCert } ]
    DefaultActions:
      - { Type: forward, TargetGroupArn: !Ref ShopTargets }''', marks=[(5, 'DNS', 'CNAME レコードが残っている間、自動更新が続きます。'), (8, 'HostedZoneId', 'CloudFormation が、検証用の CNAME レコードを Route 53 に作成します。'), (15, 'TLS13-1-2', 'TLS 1.3 と TLS 1.2 の接続だけを受け付けます。')], d='''し CloudFormation は、DNS 検証が終わって証明書が発行されるまで、スタックの作成を完了しません。
し CNAME レコードを自動で作成できるのは、同じアカウントのホストゾーンだけです。別のアカウントのホストゾーンには、手動で追加します。
ほ CloudFront の証明書は、バージニア北部リージョンの別のスタックで作成します。東京のスタックでは、同じ証明書を参照できません。
試 「HTTP の接続も HTTPS に切り替える」→ ポート 80 のリスナーに、HTTPS へのリダイレクトのアクションを設定します。'''),
 table=dict(title='証明書の種類を、|使う場所と自動更新|で選ぶ', cols=['証明書の種類', '自動更新', '向く場面'], rows=[('ACM のパブリック証明書', 'あり', 'ALB・CloudFront・API Gateway の公開サイト'), ('ACM のエクスポート可能なパブリック証明書', 'あり（サーバーへの配布が必要）', 'EC2 やオンプレミスのサーバーの公開サイト'), ('ACM にインポートした証明書', 'なし', '認証局を指定する規則がある公開サイト'), ('AWS Private CA の証明書（ACM で発行）', 'あり', '社内だけで使うドメイン名')], hi=0, d='''し エクスポート可能なパブリック証明書は有料です。198 日の証明書 1 枚につき、ドメイン名は 7 USD、ワイルドカードは 79 USD です。
し ACM の ACME エンドポイントを使うと、ACME に対応したクライアントが、サーバーの証明書の発行を自動化できます。
ほ IAM のサーバー証明書は、ACM が使えないリージョンで HTTPS のリスナーを使うときの方法です。
試 「1 枚の証明書で、複数のサブドメインを保護する」→ ワイルドカード証明書です。`*.example.com` は、`a.b.example.com` には使えません。
注 ACM が ALB や CloudFront に配布する証明書は、AWS のサービスだけで使えます。プライベートキーは取り出せません。'''),
 quiz=[('外部の認証局で購入した証明書を ACM にインポートし、ALB で使っている。期限切れによる停止を、最小の運用の負担で防ぎたい。認証局の指定はない。どうするか。', [('ACM のパブリック証明書を DNS 検証で発行し、ALB のリスナーの証明書を置き換える', 'CNAME レコードが残っている間、ACM が期限の前に自動で更新します。'), ('インポートした証明書で、ACM の自動更新を有効にする', 'インポートした証明書は、自動更新の対象外です。'), ('EventBridge で期限のイベントを検出し、Lambda 関数で新しい証明書をインポートする', '期限切れは防げますが、証明書の購入と関数の運用が残ります。'), ('ACM のパブリック証明書を、メール検証で発行する', '更新のたびに、ドメインの管理者がメールで承認する必要があります。')], '公開サイトの証明書は、ACM のパブリック証明書と DNS 検証で自動更新します。'), ('CloudFront ディストリビューションに、独自のドメイン名を設定する。東京リージョンの ACM で証明書を発行したが、CloudFront の設定で選択できない。原因はどれか。', [('証明書が、バージニア北部リージョンの ACM にない', 'CloudFront に関連付けられるのは、バージニア北部（us-east-1）の ACM の証明書だけです。'), ('証明書を、エクスポート可能な証明書として発行していない', 'エクスポートは、EC2 などのサーバーで使うための設定です。CloudFront では不要です。'), ('同じ証明書を、オリジンの ALB に関連付けていない', 'オリジンの証明書は、CloudFront とオリジンの間の通信に使います。別の証明書で構いません。'), ('ディストリビューションに、代替ドメイン名を追加していない', '代替ドメイン名を先に追加しても、選択できる証明書は変わりません。証明書のリージョンで決まります。')], 'CloudFront の証明書は、us-east-1 の ACM で発行します。')]),

dict(skill='2.2.2',
 t='|AWS Private CA と相互 TLS|で、社内のサービスを認証する',
 wrong='自己署名の証明書の検証を省く',
 right='AWS Private CA の証明書を検証する',
 need='社内の 60 サービスが証明書で互いに認証し、証明書の発行と失効を 1 か所で管理したい',
 cmp='''
 o=ecs:Amazon ECS／注文サービス | b=alb:Application Load Balancer／決済の API | s-=ci-doc:自己署名の証明書／発行元が不明 & c+=acm:AWS Private CA／証明書を発行
 . | f=ci-warn:偽の決済 API／自己署名の証明書 | .
 - o>b; s>b; o>f bad 検証なし
 + o>b 相互 TLS; c>b; o>f x 拒否''',
 prob='60 のサービスが自己署名の証明書を使い、検証を無効にしていた。侵入テストで、決済の API になりすますことができた',
 key='「社内だけで使う証明書」「接続元も証明書で認証」→ AWS Private CA と、ALB の相互 TLS（verify\xa0モード）',
 kw=('紛失した加盟店の端末 1 台だけの接続を拒否したい', '証明書を失効させ、CRL をトラストストアに追加', 'CA 証明書を削除すると、すべての端末が接続できない'),
 d='''場 公開サイトの証明書は、ACM が自動で更新するようになりました。次は、社内の 60 のサービスの間の通信です。
場 開発者は自己署名の証明書を使い、エラーを避けるために検証を無効にしていました。侵入テストで、偽の決済 API に注文のデータが送信されました。
し 通常の TLS では、接続元がサーバーの証明書だけを検証します。相互 TLS では、サーバーも接続元の証明書を検証します。
し ALB は、検証した証明書のサブジェクトなどを、`X-Amzn-Mtls-Clientcert-Subject` などの HTTP ヘッダーでアプリに渡します。
ほ ACM のパブリック証明書は、所有を検証した公開のドメイン名に発行します。社内だけで使うドメイン名には、AWS Private CA を使います。
試 「オンプレミスの認証局が発行した証明書を、接続元の認証に使い続ける」→ その CA 証明書を、ALB のトラストストアに登録します。
注 AWS Private CA には、汎用モードと、有効期間が最長 7 日の短期証明書モードがあります。短期証明書モードの CA は、ACM での発行に使えません。''',
 fig=dict(title='ALB の|相互 TLS|で、注文サービスの証明書を検証する', g='''
 . | . | . | t=ci-doc:トラストストア／CA 証明書と CRL | .
 r=acm:AWS Private CA／ルート CA | s=acm:AWS Private CA／下位 CA | o=ecs:Amazon ECS／注文サービス | b=alb:Application Load Balancer／相互 TLS | p=ecs:Amazon ECS／決済の API
 . | m=ram:AWS RAM／下位 CA を組織に共有 | . | l=s3:Amazon S3／接続ログ | .
 [acct 監査アカウント] r s m [acct 通販アカウント] o [acct 決済アカウント] t b p l
 r>s 1 署名; s>m 2; s>o 3 発行; o>b 4; t>b 5; b>p; b>l 6''', steps=['ルート CA が、下位 CA の証明書に署名します。ルート CA は、この署名だけに使います。', '監査アカウントの下位 CA を、AWS RAM で組織のアカウントに共有します。', '下位 CA が、通販アカウントからのリクエストを受け、注文サービスに有効期間 7 日の証明書を発行します。', '注文サービスと ALB が、互いに証明書を提示して TLS で接続します。', 'ALB が、トラストストアの CA 証明書と CRL を使い、注文サービスの証明書を検証します。', 'ALB が、接続元の証明書と検証の結果を、接続ログとして S3 に保存します。'], d='''し AWS Private CA は、CA のプライベートキーを、FIPS 140-2 レベル 3 以上の認定を受けた HSM に保管します。
し 下位 CA は汎用モードで作ります。ALB のサーバー証明書は、共有した下位 CA の ARN を指定して ACM で発行し、ACM が自動で更新します。
ほ オンプレミスにルート CA がある会社では、下位 CA だけを AWS Private CA に作り、オンプレミスのルート CA で署名できます。
試 「発行した証明書の一覧を監査に提出する」→ AWS Private CA の監査レポートです。CSV か JSON のファイルを、S3 に出力します。
注 AWS Private CA の CRL は、既定では作成されません。CA の失効の設定で有効にし、CRL を保存する S3 バケットを指定します。'''),
 code=dict(title='ALB のリスナーで、|接続元の証明書を検証|する', sec='CloudFormation ・ Elastic Load Balancing', cap='信頼する認証局が発行した証明書の接続だけを受け付ける、ALB のリスナーの CloudFormation テンプレート', lang='yaml', src='''Trust:
  Type: AWS::ElasticLoadBalancingV2::TrustStore
  Properties:
    Name: minato-internal
    CaCertificatesBundleS3Bucket: minato-trust
    CaCertificatesBundleS3Key: ca-bundle.pem
PayListener:
  Type: AWS::ElasticLoadBalancingV2::Listener
  Properties:
    LoadBalancerArn: !Ref PayAlb
    Port: 443
    Protocol: HTTPS
    Certificates: [ { CertificateArn: !Ref PayCert } ]
    MutualAuthentication:
      Mode: verify
      TrustStoreArn: !Ref Trust
    DefaultActions:
      - { Type: forward, TargetGroupArn: !Ref PayTargets }''', marks=[(6, 'ca-bundle.pem', '信頼する CA 証明書をまとめた、PEM 形式のファイルです。'), (15, 'verify', 'ALB が接続元の証明書を検証し、失敗した接続を拒否します。')], d='''し `Mode` は、`off`（既定）・`passthrough`・`verify` から選びます。`passthrough` では、ALB は検証せず、証明書をアプリに渡します。
し S3 の CA 証明書のファイルを置き換えても、トラストストアには反映されません。`ModifyTrustStore` で読み込み直します。
ほ NLB の TLS リスナーも、`verify` に対応しています。HTTP 以外のプロトコルで相互 TLS を使うときに選びます。
注 `IgnoreClientCertificateExpiry` を有効にすると、期限切れの証明書も受け付けます。短い有効期間の証明書を使う構成では、有効にしません。'''),
 table=dict(title='社内と加盟店の通信の認証方法を、|接続元の環境|で選ぶ', cols=['接続元', '選ぶ機能', '認証に使う情報'], rows=[('ALB を経由するサービス', 'ALB の相互 TLS', '接続元とサーバーの証明書'), ('同じ名前空間の ECS サービス', 'ECS Service Connect の TLS', 'サーバーの証明書'), ('EKS の Pod', 'cert-manager と AWS Private CA', 'Pod に配布した証明書'), ('別の VPC やアカウントのサービス', 'VPC Lattice の認証ポリシー', 'IAM ロールの署名'), ('インターネットの加盟店の端末', 'API Gateway か CloudFront の相互 TLS', '端末とサーバーの証明書')], hi=0, d='''し ECS Service Connect の TLS では、AWS Private CA の ARN・KMS キー・IAM ロールを指定します。証明書の発行と更新は、ECS が行います。
し cert-manager は、Kubernetes の証明書を管理するオープンソースのツールです。AWS Private CA 用のプラグインを追加します。
ほ VPC Lattice の認証ポリシーは、リクエストの IAM の署名で接続元を認証します。証明書を配布する作業がありません。
試 「アプリのコードを変更せずに、ECS のサービスの間の通信を暗号化する」→ ECS Service Connect の TLS です。
注 セキュリティグループが確認するのは、IP アドレスとポートです。接続元のサービスを証明しないため、相互 TLS の代わりにはなりません。'''),
 quiz=[('200 の社内サービスの間で、相互 TLS を使う。証明書の有効期間は 7 日以内とし、30 のアカウントから発行する。コストと運用の負担を最小にするには、どうするか。', [('短期証明書モードの AWS Private CA を 1 つ作り、AWS RAM で組織に共有する', '短期証明書モードは、汎用モードより月額の料金が低くなります。CA も 1 つで足ります。'), ('30 のアカウントに、汎用モードの AWS Private CA を 1 つずつ作る', 'CA ごとに月額の料金がかかり、CA の管理も 30 個に増えます。'), ('ACM のパブリック証明書を発行し、各サービスにエクスポートする', '有効期間を 7 日に指定できません。社内だけのドメイン名にも発行できません。'), ('EC2 に OpenSSL の認証局を作り、証明書を配布する', 'CA のプライベートキーの保護と、認証局の可用性を、自社で運用することになります。')], '有効期間が 7 日以内の社内の証明書は、AWS Private CA の短期証明書モードで発行します。'), ('相互 TLS の verify モードを設定した ALB に、1 台の加盟店の端末だけが接続できない。接続ログには、この端末の TLS ハンドシェイクの失敗が記録されている。原因として考えられるものはどれか。', [('端末の証明書の期限が切れたか、発行した CA がトラストストアにない', 'verify モードの ALB は、有効期間と、発行した CA を検証し、失敗した接続を拒否します。'), ('ALB のサーバー証明書の期限が切れた', 'サーバー証明書の期限切れは、すべての端末の接続に影響します。'), ('ターゲットグループのヘルスチェックに失敗している', 'TLS ハンドシェイクは、端末と ALB の間の処理です。ターゲットの状態には関係しません。'), ('ALB のセキュリティグループが、端末の IP アドレスを許可していない', '許可されない接続は、TLS ハンドシェイクを始める前に破棄されます。')], '相互 TLS の接続の失敗は、接続元の証明書の期限・失効・発行した CA を確認します。')]),

dict(skill='2.2.3',
 t='|AWS CloudHSM|で、カード決済のキーを専用の HSM に保管する',
 wrong='全システムを CloudHSM に移す',
 right='カード決済だけに CloudHSM を使う',
 need='カード決済の署名は自社専用の HSM で実行し、ほかのシステムの運用は増やしたくない',
 cmp='''
 p=ecs:Amazon ECS／決済アプリ | h-=hsm:AWS CloudHSM／HSM 1 台に全キー & g+=hsm:AWS CloudHSM／3 つの AZ に 3 台 | .
 o=ecs:Amazon ECS／ほかのシステム | s=s3:Amazon S3／業務のデータ | k+=kms:AWS KMS／S3 の暗号化のキー
 - p>h 署名; o>s; o>h bad 連携を自作
 + p>g 署名; o>s; s>k''',
 prob='全システムのキーを CloudHSM の HSM 1 台に移す案では、1 台の故障で全システムが復号できず、S3 との連携も自作になる',
 key='「自社専用の HSM」「PKCS #11」「AWS もキーにアクセスできない」→ AWS CloudHSM（複数の AZ に HSM を配置）',
 kw=('カードの PIN と CVV の検証を、HSM の運用なしで行いたい', 'AWS Payment Cryptography', '決済用の API を提供する、マネージドサービス'),
 d='''場 社内のサービスは、証明書で互いに認証できるようになりました。次は、準備中のカード決済の事業です。
場 取引先の規定は、カードの取引の署名に「自社だけが使う HSM」を求めています。担当者は、全システムのキーを CloudHSM の 1 台に移す案を作りました。
し CloudHSM は、自社の VPC から使う専用の HSM です。HSM のユーザーは IAM とは別に管理し、AWS もキーやパスワードを復旧できません。
し 料金は、HSM の 1 台ごとに、時間単位でかかります。クラスターの HSM は、停止ではなく削除と追加で台数を変えます。
ほ KMS のキーも、FIPS 140 のレベル 3 の認定を受けた HSM の中で使われます。違いは、HSM をほかの AWS のお客様と共有することです。
試 「FIPS 140 のレベル 3 の HSM が必要。自社専用とは書かれていない」→ KMS で要件を満たせます。CloudHSM は必要ありません。''',
 fig=dict(title='カード決済の署名だけを、|3 つの AZ の CloudHSM|で実行する', g='''
 . | . | . | p=ecs:Amazon ECS／決済アプリ | .
 u=users:HSM の管理者 | c=ec2:Amazon EC2／CloudHSM CLI | h1=hsm:AWS CloudHSM／HSM 1 | h2=hsm:AWS CloudHSM／HSM 2 | h3=hsm:AWS CloudHSM／HSM 3
 . | o=ecs:Amazon ECS／ほかのシステム | s=s3:Amazon S3／業務のデータ | k=kms:AWS KMS／S3 の暗号化のキー | b=s3:Amazon S3／AWS が管理するバケット
 [acct 決済アカウント] h1 h2 h3 p c [vpc 決済の VPC] h1 h2 h3 p c [az AZ a] h1 [az AZ c] h2 [az AZ d] h3 [acct 通販アカウントなど] o s k
 u>c 1; c>h1; p>h2 2 PKCS #11; p>h1; p>h3; h1>h2 3 dash; h2>h3 dash; h3>b 4; o>s; s>k 5''', steps=['HSM の管理者が、ユーザーを管理します。重要な操作は、3 人のうち 2 人の承認を必須にします（クォーラム認証）。', '決済アプリが、CloudHSM の Client SDK を使い、PKCS #11 の API で署名を実行します。', 'クラスターが、3 台の HSM のキーを同期します。1 台が故障すると、Client SDK が残りの HSM に接続します。', 'CloudHSM が、クラスターを 1 日 1 回バックアップし、暗号化して、AWS が管理する S3 に保存します。', '規定の対象でないシステムは、S3 と連携する KMS のキーを使い続けます。'], d='''し Client SDK 5 は、PKCS #11・JCE・OpenSSL・Windows の CNG（KSP）に対応しています。アプリは、標準の API のまま HSM を使えます。
し バックアップの保持期間は、7〜379 日で指定します。別のリージョンにコピーすると、ディザスタリカバリ用のクラスターを作成できます。
ほ 決済アプリが PKCS #11 を使わず、AWS のサービスとの連携が必要な場合は、CloudHSM をキーの保管場所にした KMS キーを使えます。
試 「EC2 の Oracle Database の TDE のマスターキーを、専用の HSM に保管する」→ CloudHSM です。
注 HSM の 1 台が故障したときに、残りの台数で処理できる性能を確保します。管理者も複数にし、1 人のパスワードの紛失に備えます。'''),
 code=dict(title='3 つの AZ に、|CloudHSM の HSM|を追加する', sec='AWS CLI ・ AWS CloudHSM', cap='CloudHSM のクラスターを作成して初期化し、3 つの AZ に HSM を 1\xa0台ずつ追加する AWS CLI のコマンド', lang='bash', src='''# クラスターを作成する。サブネットは AZ ごとに 1 つ
CLUSTER_ID=$(aws cloudhsmv2 create-cluster \\
  --hsm-type hsm2m.medium --mode FIPS \\
  --backup-retention-policy Type=DAYS,Value=90 \\
  --subnet-ids "$SUBNET_A" "$SUBNET_C" "$SUBNET_D" \\
  --query Cluster.ClusterId --output text)

# 1 台目を追加し、自社の認証局の署名で初期化する
aws cloudhsmv2 create-hsm --cluster-id "$CLUSTER_ID" \\
  --availability-zone ap-northeast-1a
aws cloudhsmv2 initialize-cluster --cluster-id "$CLUSTER_ID" \\
  --signed-cert file://cluster.crt --trust-anchor file://ca.crt

# 残りの AZ に HSM を追加する
for az in ap-northeast-1c ap-northeast-1d; do
  aws cloudhsmv2 create-hsm --cluster-id "$CLUSTER_ID" \\
    --availability-zone "$az"
done''', marks=[(3, 'FIPS', 'FIPS で承認された方式だけを使うモードです。後から変更できません。'), (11, 'initialize-cluster', 'クラスターの CSR に署名した証明書を登録し、自社のクラスターにします。'), (16, 'create-hsm', '別の AZ の HSM が、障害のときに処理を続けます。')], d='''し 初期化の後に、CloudHSM CLI の `cluster activate` で、管理者（admin）のパスワードを設定します。その後に、キーを使うユーザーを作成します。
し HSM を追加すると、CloudHSM がバックアップを使い、既存のユーザーとキーを新しい HSM にコピーします。
ほ 台数を増やすと、可用性と処理の性能の両方が上がります。KMS のように、AWS が自動で台数を調整することはありません。
注 HSM への接続は、クラスターのセキュリティグループで許可します。決済アプリにも、同じセキュリティグループを関連付けます。'''),
 table=dict(title='キーの保管場所を、|専用の HSM と連携の要件|で選ぶ', cols=['選ぶサービス', 'キーの保管場所', '向く要件'], rows=[('AWS KMS', 'AWS が管理する共有の HSM', 'S3 や RDS などの保管時の暗号化'), ('KMS の CloudHSM キーストア', '自社の CloudHSM クラスター', '専用の HSM と、S3 などとの連携の両方'), ('KMS の外部キーストア（XKS）', 'AWS の外の HSM', 'キーを AWS の外に置く規制'), ('AWS CloudHSM', '自社の CloudHSM クラスター', 'PKCS #11 や JCE を使う専用の処理'), ('AWS Payment Cryptography', 'AWS が管理する決済用の HSM', 'カードの PIN や CVV の処理')], hi=3, d='''し CloudHSM キーストアで作成できるのは、単一リージョンの対称暗号化キーだけです。自動キーローテーションも使えません。
し 外部キーストアでは、KMS が、AWS の外の外部キーストアプロキシにリクエストを送信します。プロキシが停止すると、S3 のデータも復号できません。
ほ Payment Cryptography は、カード業界の TR-31 の形式で、決済の相手とキーを交換できます。汎用の暗号化には、KMS を使います。
試 「AWS がアクセスできない HSM で、JCE を使う Java のアプリを動かす」→ CloudHSM です。KMS は JCE のプロバイダーではありません。'''),
 quiz=[('S3 と EBS のデータを暗号化する。規制により、キーは AWS の中の自社専用の HSM に保管する。S3 と EBS の暗号化の機能は、そのまま使いたい。どうするか。', [('KMS の CloudHSM キーストアを作り、その KMS キーで S3 と EBS を暗号化する', 'キーは自社の CloudHSM に保管され、S3 と EBS は KMS キーとして使えます。'), ('KMS のカスタマーマネージドキーを、標準のキーストアに作る', 'KMS の標準のキーストアの HSM は、ほかの AWS のお客様と共有します。'), ('アプリから CloudHSM の PKCS #11 を呼び出し、S3 と EBS のデータを暗号化する', 'S3 と EBS の暗号化の機能は、CloudHSM を直接使えません。アプリの変更が必要です。'), ('KMS の外部キーストア（XKS）を作り、社内のデータセンターの HSM に接続する', 'キーを AWS の外に置く機能です。AWS の中の HSM という条件に合いません。')], '専用の HSM と AWS のサービスとの連携の両方が必要なら、CloudHSM キーストアを使います。'), ('CloudHSM のクラスターを、HSM 1 台で運用している。アベイラビリティーゾーンの障害のときも、署名の処理を続けたい。どうするか。', [('別の AZ のサブネットに、HSM を 1\xa0台以上追加する', 'クラスターの HSM はキーを同期し、Client SDK が使用できる HSM に接続します。'), ('同じ AZ のサブネットに、HSM をもう 1\xa0台追加する', 'HSM の故障には対応できますが、AZ の障害では 2 台とも使えません。'), ('毎日のバックアップを、別のリージョンにコピーする', '障害の後に復元はできますが、クラスターを作成する間は署名が止まります。'), ('Client SDK の設定で、HSM に接続を再試行する回数を増やす', '再試行しても、接続先は 1 台だけです。AZ が復旧するまで署名できません。')], 'CloudHSM の本番環境では、2 つ以上の AZ に HSM を配置します。')]),

dict(skill='2.2.4',
 t='|ML-KEM の鍵交換|で、健康相談の通信を将来の解読から保護する',
 wrong='従来の鍵交換のまま公開する',
 right='ML-KEM を併用する TLS 1.3 を使う',
 need='20 年間の秘密が条件の相談データを、暗号文の収集と将来の解読から保護したい',
 cmp='''
 u=mobile:健康相談のアプリ | b-=alb:Application Load Balancer／従来の鍵交換 & c+=alb:Application Load Balancer／ML-KEM を併用 | e=ecs:Amazon ECS／相談サービス
 x=ci-warn:攻撃者／暗号文を収集 | y=ci-doc:相談の内容／量子コンピューターで解読 | .
 [cloud] b c e
 - u>b; b>e; u>x dash; x>y bad 解読
 + u>c; c>e; u>x dash; x>y x 解読できない''',
 prob='公開前の試験で、健康相談の接続の鍵交換が、すべて楕円曲線だけだと分かった。20 年以内に、量子コンピューターで解読される恐れがある',
 key='「暗号文を今収集し、将来に解読する攻撃（harvest now, decrypt later）」→ ML-KEM を併用する TLS 1.3 の鍵交換',
 kw=('RSA のパブリックキーでの暗号化を、ポスト量子暗号に移行したい', 'KMS の ML-KEM キー', '共有シークレットを作り、データは AES で暗号化する'),
 d='''場 カード決済のキーは、CloudHSM に保管する設計にしました。次は、同じく準備中の健康相談のサービスです。
場 相談の内容は、20 年間の秘密が条件です。今の通信の暗号文を収集しておき、量子コンピューターの実用化の後に解読する攻撃が、課題になりました。
し ハイブリッドの鍵交換では、楕円曲線の X25519 と ML-KEM-768 の両方の結果から、TLS の鍵を作ります。どちらかの方式が安全なら、解読されません。
し ML-KEM は、TLS 1.3 の接続で使われます。クライアントとサーバーの両方が対応していないときは、楕円曲線だけの鍵交換になります。
ほ サーバー証明書を ML-DSA に変えても、鍵交換は変わりません。証明書の署名は接続先の証明に使い、通信の暗号化の鍵は作りません。
試 「移行する通信の優先順位を決める」→ 秘密にする年数が長く、インターネットを経由するデータの通信を先に移行します。''',
 fig=dict(title='|ポスト量子の TLS ポリシー|で、新旧の端末の接続を受け付ける', g='''
 n=mobile:新しいアプリ／ML-KEM に対応 | . | e=ecs:Amazon ECS／相談サービス | k=kms:AWS KMS／API のエンドポイント
 . | b=alb:Application Load Balancer／PQ の TLS ポリシー | . | d=s3:Amazon S3／相談の記録
 o=mobile:古い端末／TLS 1.2 だけに対応 | l=s3:Amazon S3／接続ログ | q=athena:Amazon Athena／鍵交換の集計 | .
 [acct 健康相談アカウント] b e k d l q
 n>b 1; o>b 2; b>e; e>k 3; e>d 4; b>l 5; l>q 6''', steps=['ML-KEM に対応したアプリは、TLS 1.3 で、楕円曲線と ML-KEM を併用して鍵を交換します。', 'TLS 1.2 の古い端末は、楕円曲線の鍵交換で接続します。接続は拒否されません。', '相談サービスは、ML-KEM に対応した AWS SDK で、KMS の API を呼び出します。', 'S3 に保存した相談の記録は、AES-256 で暗号化しています。量子コンピューターへの対策の変更は不要です。', 'ALB が、接続ごとの TLS のバージョンと鍵交換の方式を、接続ログとして S3 に保存します。', '公開前の試験で、Athena が接続ログを集計し、楕円曲線だけで接続した端末を特定します。'], d='''し KMS の API を ML-KEM で呼び出したかは、CloudTrail のイベントの `tlsDetails` にある `keyExchange` で確認できます。
し SDK の側も、ML-KEM に対応したバージョンに更新します。KMS や Secrets Manager のエンドポイントは、ハイブリッドの鍵交換に対応しています。
ほ API Gateway と Transfer Family でも、ポスト量子の TLS ポリシーを選べます。公開するエンドポイントごとに設定します。
試 「全アカウントのロードバランサーに、指定した TLS ポリシーを使わせる」→ SCP で、条件キー `elasticloadbalancing:SecurityPolicy` を使います。
注 ML-KEM の鍵交換では、最初のメッセージが約 1 KB 大きくなります。古いファイアウォールなどが接続を切断しないかを、試験で確認します。'''),
 code=dict(title='ALB のリスナーを、|ポスト量子の TLS ポリシー|に変更する', sec='AWS CLI ・ Elastic Load Balancing', cap='ALB の TLS ポリシーと接続ログを設定し、OpenSSL で鍵交換の方式を確認するコマンド', lang='bash', src='''aws elbv2 modify-listener \\
  --listener-arn "$LISTENER_ARN" \\
  --ssl-policy ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09

# 接続ログを有効にし、鍵交換の方式を記録する
aws elbv2 modify-load-balancer-attributes \\
  --load-balancer-arn "$ALB_ARN" \\
  --attributes Key=connection_logs.s3.enabled,Value=true \\
    Key=connection_logs.s3.bucket,Value=minato-alb-logs

# OpenSSL 3.5 以降で、ML-KEM の鍵交換を確認する
openssl s_client -connect soudan.example.com:443 \\
  -groups X25519MLKEM768''', marks=[(3, 'PQ-2025-09', 'ML-KEM と楕円曲線の両方に対応します。証明書の変更は不要です。'), (8, 'connection_logs', '接続ログは、既定では無効です。リクエストのアクセスログとは別の設定です。'), (13, 'X25519MLKEM768', 'X25519 と ML-KEM-768 を併用する、鍵交換の方式の名前です。')], d='''し 接続ログの保存先には、ALB と同じリージョンの S3 バケットを指定します。バケットポリシーで、ELB からの書き込みを許可します。
し ポリシーの名前の `TLS13-1-2` は、TLS 1.3 と 1.2 に対応することを表します。`Res` は、使用できる暗号スイートを制限したポリシーです。
ほ FIPS 140 の認定を受けた暗号モジュールが必要なときは、`ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09` を選びます。
注 リスナーのポリシーは、新しい接続から適用されます。CloudFormation で作成した ALB は、テンプレートの `SslPolicy` も変更します。'''),
 table=dict(title='ポスト量子暗号への移行を、|解読と偽造の影響が大きい順|に進める', cols=['対象', '移行する方式', '優先する理由'], rows=[('インターネットの TLS の鍵交換', 'ML-KEM と楕円曲線の併用', '収集された暗号文が、将来解読される'), ('拠点を接続する Site-to-Site VPN', 'ML-KEM を追加した IKEv2 の鍵交換', '収集された暗号文が、将来解読される'), ('長期間使う機器のプログラムの署名', 'ML-DSA', '出荷した機器の検証の方式は変更が難しい'), ('サーバー証明書の署名', 'ML-DSA（クライアントの対応後）', '将来の偽造が対象で、過去の通信に影響しない'), ('AES-256 で暗号化した保管データ', '変更なし', '量子コンピューターでも十分な強度がある')], hi=0, d='''し ML-KEM は FIPS 203、ML-DSA は FIPS 204 で標準になった方式です。ML-KEM は鍵の共有、ML-DSA はデジタル署名に使います。
し Site-to-Site VPN では、フェーズ 1 とフェーズ 2 に ML-KEM の追加の鍵交換を設定します。カスタマーゲートウェイの機器の対応も必要です。
ほ AWS Private CA は、ML-DSA の CA と証明書に対応しています。社内だけの相互 TLS や IAM Roles Anywhere は、公開サイトより先に移行できます。
試 「どのシステムが量子コンピューターで解読される方式を使うかを調べる」→ 暗号の使用箇所の一覧（インベントリ）を、移行の前に作成します。'''),
 quiz=[('研究機関が、30 年間の秘密が条件のデータを、インターネット経由で AWS に送信している。暗号文を今収集し、将来に解読する攻撃に備えたい。最初に行うことはどれか。', [('クライアントとサーバーの両方で、ML-KEM を併用する TLS 1.3 の鍵交換を有効にする', '通信の鍵を量子コンピューターで求められなくなり、収集された暗号文も解読されません。'), ('サーバー証明書を、ML-DSA で署名した証明書に変更する', '証明書の署名は、接続先の証明に使います。収集された暗号文の解読は防げません。'), ('サーバー証明書の RSA のキーを、2048 ビットから 4096 ビットに変更する', 'RSA は、キーを長くしても、量子コンピューターへの対策になりません。'), ('S3 の暗号化を、SSE-S3 からカスタマーマネージドキーの SSE-KMS に変更する', '保管時の暗号化の変更です。通信の鍵交換には影響しません。')], '長期間の秘密が必要な通信は、ML-KEM を併用する鍵交換に、最初に移行します。'), ('ALB の TLS ポリシーを ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09 に変更した。接続ログを集計すると、一部の端末は、楕円曲線だけの鍵交換で接続を続けていた。原因はどれか。', [('端末の TLS ライブラリが、ML-KEM を併用する TLS 1.3 の鍵交換に対応していない', 'ML-KEM の併用には、端末と ALB の両方の対応が必要です。未対応の端末は、従来の方式で接続します。'), ('ALB のサーバー証明書を、ML-DSA で署名した証明書に変更していない', '証明書の署名は、鍵交換の方式に影響しません。今の証明書のまま、ML-KEM を併用できます。'), ('ターゲットグループのプロトコルを、HTTPS に変更していない', 'ALB とターゲットの間の設定です。端末と ALB の間の鍵交換には影響しません。'), ('リスナーの相互 TLS を、verify モードに設定していない', '接続元の証明書を検証する設定です。鍵交換の方式は変わりません。')], 'ML-KEM の鍵交換には、接続元とサーバーの両方の対応が必要です。')]),

dict(skill='2.2.4',
 t='|KMS の ML-DSA のキー|で、店舗の機器のプログラムに署名する',
 wrong='PC に保存した RSA のキーで署名する',
 right='KMS の ML-DSA のキーで署名する',
 need='15 年使う店舗の機器で、プログラムの署名を検証し、改ざんしたプログラムの実行を防ぎたい',
 cmp='''
 a-=user:開発者／PC で署名 | g+=codebuild:AWS CodeBuild／署名の処理 | s=s3:Amazon S3／プログラムと署名 | d=device:店舗の機器／署名を検証
 r-=ci-key:RSA のキー／PC に保存 | k+=kms:AWS KMS／ML-DSA のキー | . | x=ci-warn:改ざんしたプログラム
 [cloud] g s k [dc 実店舗] d
 - a>r; a>s; s>d; r>x bad 漏えい; x>d bad 実行
 + g>k; g>s; s>d; x>d x''',
 prob='30 店の機器のプログラムに、開発者の PC に保存した RSA のキーで署名していた。キーが漏えいすると、改ざんしたプログラムにも署名できる',
 key='「15 年使う機器の署名」「プライベートキーを取り出せない」→ KMS の ML-DSA のキー（SIGN_VERIFY）',
 kw=('Lambda 関数に、署名済みのコードだけをデプロイしたい', 'AWS Signer と、Lambda のコード署名', 'コード署名の設定で、信頼する発行元を指定する'),
 d='''場 健康相談の通信は、ML-KEM の鍵交換に対応しました。残る課題は、30 店のレジと冷蔵庫の機器に配布するプログラムの署名です。
場 機器は 15 年間使い、署名を検証するパブリックキーを製造のときに書き込みます。方式を後から変更できないため、始めから ML-DSA を選びます。
し 非対称の KMS キーのプライベートキーは、KMS の HSM の外に平文で出ません。署名は `kms:Sign`、パブリックキーの取得は `kms:GetPublicKey` で許可します。
し ML-DSA のキーは、作成のときに KeyUsage を `SIGN_VERIFY` にします。作成した後は、KeySpec も KeyUsage も変更できません。
ほ AWS Signer は、Lambda 関数やコンテナイメージの署名を管理するサービスです。署名の方式は RSA と ECDSA なので、ML-DSA では KMS を使います。
試 「だれが、いつ、どのキーで署名したかを監査する」→ CloudTrail に記録された、KMS の `Sign` のイベントを確認します。''',
 fig=dict(title='承認したプログラムだけに、|KMS の ML-DSA のキー|で署名する', g='''
 u=users:リリースの責任者 | p=codepipeline:AWS CodePipeline／手動承認で待機 | g=codebuild:AWS CodeBuild／署名の処理 | s=s3:Amazon S3／プログラムと署名 | d=device:店舗の機器／署名を検証
 . | n=sns:Amazon SNS／承認の依頼 | k=kms:AWS KMS／ML-DSA-65 のキー | l=cloudtrail:AWS CloudTrail／署名の記録 | x=ci-warn:改ざんしたプログラム
 [cloud] p g s n k l [acct 共通ツールアカウント] p g s n k l [dc 実店舗 30 店] d
 p>n 1; n>u; u>p 2 承認; p>g; g>k 3; g>s 4; s>d 5; x>d 6 x; k>l dash''', steps=['CodePipeline が手動承認のアクションで停止し、SNS がリリースの責任者に承認の依頼を送信します。', 'リリースの責任者が承認すると、CodePipeline が CodeBuild の署名の処理を開始します。', 'CodeBuild が、ハッシュ値の一覧（マニフェスト）を KMS に渡し、ML-DSA の署名を受け取ります。', 'CodeBuild が、プログラム・マニフェスト・署名を S3 に保存します。', '店舗の機器が、製造のときに書き込んだパブリックキーで署名を検証し、プログラムを実行します。', '改ざんしたプログラムは、マニフェストのハッシュ値と一致しないため、機器が実行を拒否します。'], d='''し KMS のキーポリシーでは、`kms:Sign` を CodeBuild のサービスロールだけに許可します。開発者の PC からは署名できません。
し 機器の検証には、AWS への接続も認証情報も要りません。パブリックキーで検証するため、通信できない店舗でも実行の前に検証できます。
ほ HMAC のキーは、署名と検証に同じキーを使います。機器からキーが漏えいすると偽造できるため、配布するプログラムには非対称キーを使います。
試 「署名の処理を、責任者の承認の後だけに実行する」→ CodePipeline の手動承認です。通知には、SNS のトピックを指定します。
注 ML-DSA-65 の署名は 3,309 バイトで、RSA 2048 の 256 バイトより大きくなります。機器のメモリと起動の時間を、試験で確認します。'''),
 code=dict(title='マニフェストに、|ML-DSA のキー|で署名する', sec='AWS CLI ・ AWS KMS', cap='署名用の KMS キーを作成してマニフェストに署名し、機器に書き込むパブリックキーを取得するコマンド', lang='bash', src='''KEY=$(aws kms create-key --key-spec ML_DSA_65 \\
  --key-usage SIGN_VERIFY \\
  --query KeyMetadata.KeyId --output text)

# 4,096 バイトまでのメッセージは、RAW でそのまま渡す
aws kms sign --key-id "$KEY" \\
  --message fileb://manifest.json --message-type RAW \\
  --signing-algorithm ML_DSA_SHAKE_256 \\
  --query Signature --output text \\
  | base64 -d > manifest.sig

aws kms get-public-key --key-id "$KEY" \\
  --query PublicKey --output text \\
  | base64 -d > device.pub''', marks=[(1, 'ML_DSA_65', '44・65・87 の 3 種類があり、数が大きいほど強度が高くなります。'), (7, 'RAW', '4,096 バイトを超えるデータでは、EXTERNAL_MU を使います。'), (12, 'get-public-key', '取得したパブリックキーを、製造のときに機器に書き込みます。')], d='''し `EXTERNAL_MU` では、パブリックキーとメッセージから計算した 64 バイトの値 μ を渡します。大きいデータを KMS に送信せずに、署名できます。
し 取得したパブリックキーは、DER 形式です。OpenSSL 3.5 以降など、ML-DSA に対応したライブラリで検証できます。
ほ RSA と ECC のキーでは、4,096 バイトを超えるデータのハッシュ値を計算し、`DIGEST` で渡します。
注 署名用のキーを削除すると、同じパブリックキーを持つ機器に、新しいプログラムを配布できなくなります。`kms:ScheduleKeyDeletion` を SCP で制限します。'''),
 table=dict(title='KMS キーの種類を、|暗号化・署名・鍵の共有の用途|で選ぶ', cols=['用途', 'キーの種類（KeySpec）', '自動キーローテーション'], rows=[('S3 などのデータの暗号化', '対称（SYMMETRIC_DEFAULT）', '対応'), ('長期間使う署名', 'ML-DSA（ML_DSA_65 など）', '非対応'), ('ポスト量子暗号での鍵の共有', 'ML-KEM（ML_KEM_768 など）', '非対応'), ('JWT などの短期間の署名', 'ECC・RSA', '非対応'), ('自社のシステムの間の改ざんの検出', 'HMAC', '非対応')], hi=1, d='''し S3 や EBS などの AWS のサービスが、暗号化に使える KMS キーは、対称暗号化キーだけです。
し ML-KEM のキーでは、`Encapsulate` で 32 バイトの共有シークレットを作り、受信側が `Decapsulate` で同じ値を取り出します。
ほ 平文が 4,096 バイトを超えるときは、KMS で直接暗号化しません。`GenerateDataKey` のデータキーを使い、アプリの中で暗号化します。
試 「AWS の認証情報を持たない取引先が、データを暗号化して送信する」→ 非対称の KMS キーのパブリックキーを、取引先に渡します。'''),
 quiz=[('工場の設備を 15 年間使う。設備のプログラムの署名は、量子コンピューターでの偽造にも備える。プライベートキーは取り出せないようにする。どうするか。', [('KMS に ML-DSA のキーを作り、リリースの処理から Sign を呼び出し、パブリックキーを設備に書き込む', 'プライベートキーは KMS の外に出ません。設備は、AWS に接続せずに検証できます。'), ('KMS に ECC（P-256）のキーを作り、リリースの処理から Sign を呼び出す', 'プライベートキーは取り出せませんが、楕円曲線の署名は、量子コンピューターで偽造される恐れがあります。'), ('KMS に ML-KEM のキーを作り、リリースの処理で署名する', 'ML-KEM は、共有シークレットを作るための方式です。署名には使えません。'), ('KMS に HMAC のキーを作り、設備から VerifyMac を呼び出す', '設備ごとに、AWS への接続と認証情報が必要です。')], '長期間使う機器の署名には、KMS の ML-DSA のキーを使います。'), ('KMS の非対称キーで、配布するソフトウェアに署名している。社内の規則で、署名のキーを 2 年ごとに交換する。利用者の検証を止めずに交換するには、どうするか。', [('新しいキーを作り、パブリックキーを利用者に配布してから、エイリアスを切り替える', '非対称キーは自動で更新できません。新しいパブリックキーを、先に配布する必要があります。'), ('自動キーローテーションを有効にし、間隔を 730 日にする', '自動キーローテーションの対象は、KMS が作成した対称暗号化キーだけです。'), ('2 年ごとに、オンデマンドローテーション（RotateKeyOnDemand）を実行する', 'オンデマンドローテーションも、非対称キーには対応していません。'), ('新しいキーを作り、エイリアスだけを切り替える', '利用者のパブリックキーが古いままなので、新しい署名の検証に失敗します。')], '署名のキーを交換するときは、新しいパブリックキーを検証する側に先に配布します。')])]
SERVICES = [('kms', 'AWS KMS', 'KMS キーの作成・権限の管理・自動キーローテーション'),
 ('acm', 'AWS Certificate Manager', 'パブリック証明書の発行と自動更新'),
 ('acm', 'AWS Private CA', '社内の証明書を発行する、マネージドの認証局'),
 ('hsm', 'AWS CloudHSM', '自社専用の HSM。PKCS #11 や JCE で使う'),
 ('alb', 'Application Load Balancer', 'TLS 1.3・相互 TLS・ML-KEM の鍵交換'),
 ('ram', 'AWS RAM', '認証局を、組織のアカウントに共有する'),
 ('cloudtrail', 'AWS CloudTrail', 'KMS キーの使用と、署名の記録'),
 ('signer', 'AWS Signer', 'Lambda 関数とコンテナイメージのコード署名')]
SOURCES = ['https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-enable.html|KMS：自動キーローテーション',
 'https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html|KMS：マルチリージョンキー',
 'https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html|KMS：キーストアの種類',
 'https://docs.aws.amazon.com/kms/latest/developerguide/symm-asymm-choose-key-spec.html|KMS：キー仕様（ML-DSA を含む）',
 'https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html|ACM：マネージド更新',
 'https://aws.amazon.com/about-aws/whats-new/2026/02/aws-certificate-manager-updates-default/|ACM：有効期間 198 日のパブリック証明書',
 'https://docs.aws.amazon.com/elasticloadbalancing/latest/application/mutual-authentication.html|ALB の相互 TLS 認証',
 'https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html|AWS CloudHSM の概要',
 'https://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/|ポスト量子暗号への移行']
