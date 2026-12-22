# -*- coding: utf-8 -*-
"""SAP-C03 分野2 その2（タスク 2.2：暗号化とキー・証明書の管理）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-2b', task='2.2', title='暗号化とキーの管理', part_title='分野2 その2', task_ja='暗号化とキー管理のソリューションを設計する',
 hero=('キーと証明書を、', '自動で更新する'), hero_sub='AWS KMS・自動ローテーション・マルチリージョンキー・ACM・AWS Private CA・AWS CloudHSM・ML-KEM・ML-DSA',
 intro='みなと商店グループでは、暗号化はしているものの、キーの管理者が分かれておらず、証明書の期限切れで通販が 3 時間止まりました。このデッキでは、保管中の暗号化、転送中の暗号化、将来の量子コンピューターへの備えの 3 つを扱います。',
 how_title='暗号化の設計は、|保管・転送・将来|に分ける',
 how=[('1. 保管中のデータ', 'blue', 'kms:KMS キー|使う権限を分ける -> s3:S3・RDS|自動で暗号化', ['キーは、カスタマーマネージドキーで管理します。', 'ローテーションは、期間を決めて自動で行います。', '専用の機器が要る規制のときだけ、CloudHSM を使います。']),
      ('2. 転送中のデータ', 'purple', 'acm:ACM|期限前に更新 -> alb:ALB・CloudFront|TLS 1.3', ['公開のサイトは、ACM の公開証明書を使います。', '社内の通信は、AWS Private CA の証明書を使います。', '期限切れは、自動更新と通知で防ぎます。']),
      ('3. 量子コンピューター', 'green', 'ci-search:棚卸し|長く守るもの -> shield:ML-KEM・ML-DSA|順番に移行', ['いま盗んで、将来に復号する攻撃に備えます。', '通信の鍵の交換は ML-KEM、署名は ML-DSA です。', '長く秘密にするデータの通信から移行します。'])],
 how_note='暗号化の問題では、「だれがキーを管理するか」「証明書を自動で更新できるか」「どの規制があるか」を読み取ります。KMS で足りるときに CloudHSM を選ぶと、運用の負担が増えて不正解になります。',
 goal='キーと証明書を自動で更新する', back='7 の間違いを直した構成',
 zones=[('通信の入口', 'blue', 1, ['③acm:ACM|公開証明書の更新', '⑥alb:ALB|耐量子の鍵交換', '④privatelink:社内の API|相互の認証']),
        ('データとプログラム', 'purple', 1, ['②s3:S3・Aurora|大阪にも複製', '⑦lambda:署名の処理|ML-DSA', '⑤ecs:決済の処理|専用の機器で署名']),
        ('キーと認証局', 'green', 1, ['①kms:AWS KMS|自動ローテーション', '⑤hsm:AWS CloudHSM|専用の HSM', '④acm:AWS Private CA|社内の認証局'])],
 links=['b>d', 'd>g', 'e>g', 'f>h'],
 goal_note='みなと商店グループの暗号化の完成図です。左から、通信の入口、データとプログラム、キーと認証局です。番号は、このあとのケースの番号と同じです。',
 closing=('更新を自動にし、', '使う権限を分ける'),
 rules=[('KMS で足りるかを先に考える', 'CloudHSM は、専用の機器や独自の処理が必要なときに使う'), ('期限のあるものは自動で更新する', 'KMS の自動ローテーションと、ACM の自動更新を使う'), ('長く守るデータの通信から移行する', 'ML-KEM の鍵交換を、先に有効にする')],
 next='次は「分野2 その3・複数アカウントのガバナンス」（タスク 2.3）',
 terms={'HSM': 'ハードウェアセキュリティモジュール。暗号化のキーを、外に出さずに保管して使う専用の機器', 'ML-KEM': '量子コンピューターでも解読が難しい、鍵を共有するための標準の方式', 'ML-DSA': '量子コンピューターでも偽造が難しい、デジタル署名の標準の方式', '相互 TLS': '接続する側とされる側の両方が、証明書で相手を確かめる通信', '自動ローテーション': 'KMS キーの中の値を、決めた期間ごとに新しくする機能', 'マルチリージョンキー': '別のリージョンに、同じキー ID と同じ値を持つ複製を置ける KMS キー', 'カスタマーマネージドキー': '利用者が作成し、キーポリシーとローテーションを管理する KMS キー'})
CASES = [
dict(skill='2.2.1', wrong='AWS マネージドキーで済ませる', right='自分で管理するキーにする',
 need='キーを使える人を決め、180 日ごとのローテーションと、使用の記録を残したい',
 L=[('s3', '会員のデータ', ''), ('kms', 'AWS マネージドキー', '年 1 回の更新'), ('users', '管理者の全員', '')], Lc=['使う人を分けられない', '期間を変えられない'],
 R=[('s3', '会員のデータ', ''), ('kms', '① 自分で管理するキー', '180 日で更新'), ('role', '会員システムだけ', '')], Rc=['管理者も中身を読めない', '使用を記録する'],
 prob='監査で「S3 の管理者が、会員の個人情報まで読める」「更新の間隔を示せない」と指摘された',
 key='「キーの利用者を制御」「更新の期間を指定」「別アカウントと共有」→ カスタマーマネージドキー',
 kw=('キーポリシーと更新の期間を自分で決める', 'カスタマーマネージドキー', '自動ローテーションは 90〜2560 日'),
 story='前のデッキで、人とアプリの権限を整えました。次は、データの暗号化です。S3 の会員のデータは、AWS マネージドキーで暗号化しています。監査で、キーを使える人の範囲と、更新の間隔を説明できませんでした。',
 fig=dict(title='キーの|管理者と利用者|を分ける',
  groups=[('acct', 'セキュリティアカウント', 1, 0, 2, 2), ('acct2', '会員アカウント', 3, 0, 4, 2)],
  nodes=dict(a=('users', 'キーの管理者', '復号はできない', 0, 0), k=('kms', '会員のキー', '180 日で更新', 1, 0), p=('ci-doc', 'キーポリシー', '役割を分ける', 2, 0), r=('role', '会員システム', '', 3, 0), s=('s3', '会員のバケット', 'SSE-KMS', 4, 0), o=('users', 'S3 の管理者', '', 3, 2), c=('cloudtrail', 'CloudTrail', '使用の記録', 1, 2)),
  edges=[('a', 'k', 1, ''), ('k', 'p', None, ''), ('p', 'r', 2, ''), ('r', 's', 3, ''), ('o', 's', 4, 'bad'), ('k', 'c', 5, '')],
  steps=['キーの管理者は、設定と更新だけを行います。復号の権限はありません。', 'キーポリシーが、会員システムのロールだけに復号を許します。', '会員システムが読むときだけ、S3 が KMS を呼んで復号します。', 'S3 の管理者は、バケットの設定はできても、中身は読めません。', 'キーの使用は、すべて CloudTrail に残ります。']),
 code=dict(title='|180 日の更新|と、利用者を決める', sec='AWS KMS ・ CloudFormation', cap='会員システムだけが使える、自動で更新されるキー', lang='yaml',
  src='''MemberKey:
  Type: AWS::KMS::Key
  Properties:
    EnableKeyRotation: true
    RotationPeriodInDays: 180
    KeyPolicy:
      Statement:
        - Sid: Admin
          Effect: Allow
          Principal: { AWS: !Ref KeyAdminRoleArn }
          Action: [ "kms:Put*", "kms:Enable*", "kms:Describe*" ]
          Resource: "*"
        - Sid: UseViaS3
          Effect: Allow
          Principal: { AWS: !Ref MemberAppRoleArn }
          Action: [ "kms:Decrypt", "kms:GenerateDataKey" ]
          Resource: "*"
          Condition: { StringEquals: { "kms:ViaService":
            "s3.ap-northeast-1.amazonaws.com" } }''', marks=[(5, '180', '90〜2560 日で指定します。指定しないと 365 日です。'), (11, 'kms:Put*', '管理の操作だけです。Decrypt は含みません。'), (18, 'ViaService', 'S3 を通した利用だけに限ります。')]),
 table=dict(title='S3 の暗号化は、|管理したいこと|で選ぶ', cols=['方式', '管理できること', '向く場面'], rows=[('SSE-S3', 'なし（既定）', '特別な要件がない'), ('SSE-KMS（AWS マネージドキー）', '使用の記録', '同じアカウントの中だけで使う'), ('SSE-KMS（カスタマーマネージドキー）', '利用者・更新・無効化', '規制、別アカウントとの共有'), ('DSSE-KMS', '二重の暗号化', '二重の暗号化を求める規制'), ('クライアント側の暗号化', 'AWS に平文を渡さない', '送る前に暗号化する規制')], hi=2),
 quiz=[('規制で、暗号化のキーを 90 日ごとに更新し、キーの使用を記録し、すぐに無効にできることが求められる。運用は最小にしたい。どうするか。',
  [('KMS のカスタマーマネージドキーで、自動ローテーションの期間を 90 日にする', '期間を指定でき、古いデータの復号も自動で続きます。CloudTrail に使用が残ります。'), ('AWS マネージドキーを使う', '期間を変えられず、利用者が無効にすることもできません。'), ('90 日ごとに新しいキーを作り、全データを暗号化し直す', '要件は満たせますが、自動ローテーションより作業がずっと増えます。'), ('SSE-S3 を使う', '期間の指定も、キーごとの記録もできません。')]),
  ('外部で作った値を取り込んだ KMS キー（インポートしたキーマテリアル）を、毎年更新する必要がある。正しいものはどれか。',
  [('新しい値を取り込み、オンデマンドのローテーションを行う', '取り込んだ値のキーは自動ローテーションの対象外ですが、オンデマンドの更新に対応します。'), ('自動ローテーションを有効にする', '自動は、KMS が作った対称キーだけが対象です。'), ('更新はできないため、毎年データを平文に戻す', '平文に戻す必要はありません。'), ('AWS が、外部の値を自動で作り直す', '値を用意するのは利用者です。')])]),

dict(skill='2.2.1', wrong='東京のキーだけで大阪に複製', right='複製の先のキーを決める',
 need='大阪に暗号化したまま複製し、東京が止まっても復号できるようにしたい',
 L=[('kms', '東京のキー', ''), ('s3', '東京のデータ', ''), ('s3', '大阪のデータ', '復号できない')], Lc=['東京の停止で読めない', '復旧の訓練で発覚'],
 R=[('kms', '東京のキー', ''), ('kms', '② 大阪のキー', ''), ('s3', '大阪のデータ', '')], Rc=['大阪だけで復号できる', 'キーの権限も分けられる'],
 prob='復旧の訓練で、大阪のアプリが東京の KMS を呼ぶ設定のため、暗号化した項目を読めなかった',
 key='「アプリが暗号化した値を、別リージョンでも復号」→ マルチリージョンキー',
 kw=('同じ暗号文を、2 つのリージョンで復号', 'KMS マルチリージョンキー', 'S3 の複製は別々のキーでよい'),
 story='東京の会員のデータは、専用のキーで守れました。大阪には災害に備えた複製があります。復旧の訓練で、東京の KMS を使わない条件にしたところ、アプリが自分で暗号化したカード番号の項目が、大阪で復号できませんでした。',
 fig=dict(title='|サービスの複製|と、アプリの暗号化を分ける',
  groups=[('region', '東京', 0, 0, 2, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '会員アプリ', '項目を暗号化', 0, 0), m=('kms', 'マルチリージョンキー', 'mrk-…', 1, 0), d=('dynamodb', 'グローバルテーブル', '暗号文を保存', 2, 1), m2=('kms', '複製のキー', '同じ ID と値', 4, 0), d2=('dynamodb', '大阪のテーブル', '', 3, 1), s=('s3', '会員のバケット', '東京のキー', 1, 2), s2=('s3', '大阪のバケット', '大阪のキー', 3, 2), b=('ecs', '大阪のアプリ', '', 4, 1)),
  edges=[('a', 'm', 1, ''), ('m', 'm2', 2, ''), ('d', 'd2', 3, ''), ('d2', 'b', None, ''), ('b', 'm2', 4, ''), ('s', 's2', 5, '')],
  steps=['アプリが、カード番号の項目をマルチリージョンキーで暗号化します。', 'キーの複製を大阪に作ります。キー ID と中の値は同じです。', 'DynamoDB が、暗号文のまま大阪に複製します。', '大阪のアプリは、大阪の複製のキーで復号します。東京を呼びません。', 'S3 は、複製のときに大阪のキーで暗号化し直します。ふつうの単一リージョンのキーで足ります。']),
 code=dict(title='大阪に、|複製のキー|を作る', sec='AWS KMS ・ CloudFormation（大阪）', cap='東京のマルチリージョンキーの複製を、大阪のスタックで作るもの', lang='yaml',
  src='''CardKeyOsaka:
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
          Resource: "*"''', marks=[(4, 'mrk-', 'マルチリージョンキーの ID です。既存の単一リージョンのキーは、後から変えられません。'), (5, 'KeyPolicy', 'キーポリシーは複製ごとに別です。大阪にも必要な権限を書きます。')]),
 table=dict(title='別リージョンへの複製は、|だれが暗号化するか|で決める', cols=['データ', 'キーの選び方'], rows=[('アプリやクライアントが暗号化した値', 'マルチリージョンキー'), ('S3 のクロスリージョンレプリケーション', '複製の先のリージョンのキーを指定'), ('EBS・RDS のスナップショットのコピー', 'コピーの先のリージョンのキーを指定'), ('Aurora Global Database', '複製の先のリージョンのキーを指定'), ('別のアカウントへのコピー', 'カスタマーマネージドキーをキーポリシーで共有')], hi=0),
 quiz=[('アプリが KMS で暗号化した値を DynamoDB グローバルテーブルに保存している。東京のリージョンが止まっても、大阪で復号する必要がある。どうするか。',
  [('マルチリージョンキーで暗号化し、大阪に複製のキーを作る', '同じ値のキーが大阪にあるため、東京を呼ばずに復号できます。'), ('東京のキーの ARN を、大阪のアプリに設定する', '東京の KMS が止まると、復号できません。'), ('大阪に別のキーを作り、同じエイリアスを付ける', '名前が同じでも中の値が違い、復号できません。'), ('東京のキーの自動ローテーションを有効にする', '更新の機能で、別のリージョンでは使えません。')]),
  ('暗号化した EBS のスナップショットを、別のアカウントに共有したところ、相手がボリュームを作れない。暗号化は AWS マネージドキー（aws/ebs）である。どうするか。',
  [('カスタマーマネージドキーで暗号化し直したコピーを作り、キーとスナップショットの両方を共有する', 'AWS マネージドキーは、別のアカウントと共有できません。'), ('aws/ebs のキーポリシーに、相手のアカウントを足す', 'AWS マネージドキーのポリシーは変更できません。'), ('スナップショットを公開する', '暗号化したスナップショットは公開できず、情報の漏えいにもなります。'), ('相手のアカウントの aws/ebs キーで、自動的に復号される', '別のアカウントの aws/ebs は、別のキーです。')])]),

dict(skill='2.2.2', wrong='証明書を手で更新', right='ACM の自動更新を使う',
 need='公開サイトの証明書を、期限の前に自動で更新し、TLS 1.3 で通信したい',
 L=[('users', '担当者', '表計算で期限を管理'), ('ci-file', '証明書のファイル', '38 枚'), ('alb', 'ALB', '')], Lc=['期限切れで 3 時間停止', '有効期間は年々短くなる'],
 R=[('acm', '③ ACM', 'DNS で検証'), ('alb', 'ALB・CloudFront', 'TLS 1.3'), ('users', 'お客様', '')], Rc=['期限の前に自動で更新', '証明書の料金は無料'],
 prob='担当者の休みと重なって証明書の期限が切れ、通販のサイトが 3 時間止まった',
 key='「公開の証明書」「自動更新」「ALB・CloudFront・API Gateway」→ ACM ＋ DNS 検証',
 kw=('公開サイトの証明書を自動で更新', 'ACM ＋ DNS 検証', 'メール検証は毎回の承認が必要'),
 story='保管中のデータは、東京でも大阪でも復号できます。次は、通信の暗号化です。通販のサイトの証明書は、外部の認証局で買い、38 枚を手で入れ替えています。公開の証明書の有効期間は業界の決まりで短くなり、入れ替えの回数が増えています。',
 fig=dict(title='|DNS の記録|を残し、更新を続ける',
  groups=[('acct', '通販アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), cf=('cloudfront', 'CloudFront', '証明書は us-east-1', 1, 1), alb=('alb', 'ALB', '東京の証明書', 2, 1), app=('ecs', '通販アプリ', '', 3, 1), a1=('acm', 'ACM', '', 1, 0), a2=('acm', 'ACM（東京）', '', 2, 0), r=('r53', 'Route 53', '検証の CNAME', 3, 0), e=('eventbridge', 'EventBridge', '期限の接近', 3, 2), n=('sns', '担当者へ通知', '', 4, 2)),
  edges=[('u', 'cf', 1, ''), ('cf', 'alb', 2, ''), ('alb', 'app', None, ''), ('a1', 'cf', None, ''), ('a2', 'alb', None, ''), ('r', 'a2', 3, ''), ('e', 'n', 4, '')],
  steps=['お客様とは TLS 1.3 で通信します。CloudFront に付ける証明書は、バージニア北部に作ります。', 'CloudFront と ALB の間も、東京の証明書で暗号化します。', 'Route 53 に検証の記録がある間、ACM は期限の 45 日前から自動で更新します。', '更新できないときは、期限が近いことをイベントで知らせます。']),
 code=dict(title='|DNS で検証|する証明書を作る', sec='AWS Certificate Manager・ELB ・ CloudFormation', cap='証明書の自動更新と、TLS 1.3 のリスナー', lang='yaml',
  src='''ShopCert:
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
    SslPolicy: ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09
    Certificates: [ { CertificateArn: !Ref ShopCert } ]
    DefaultActions:
      - { Type: forward, TargetGroupArn: !Ref ShopTargets }''', marks=[(5, 'DNS', '記録を消さない限り、自動更新が続きます。'), (8, 'HostedZoneId', 'Route 53 に、検証の記録を自動で作ります。'), (15, 'TLS13-1-2', 'TLS 1.3 と 1.2 を受けます。')]),
 table=dict(title='証明書は、|使う場所と相手|で選ぶ', cols=['証明書', '自動更新', '向く場面'], rows=[('ACM の公開証明書', 'あり', 'ALB・CloudFront・API Gateway の公開サイト'), ('ACM の書き出しできる公開証明書', '更新後に配布が必要', 'EC2 やオンプレミスのサーバー（有料）'), ('ACM にインポートした証明書', 'なし', '指定の認証局の証明書を使う規則がある'), ('AWS Private CA の証明書', '発行の方法による', '社内のサービスどうしの通信')], hi=0),
 quiz=[('外部の認証局の証明書を ACM にインポートして、ALB で使っている。期限切れによる停止を、最小の運用で防ぎたい。認証局の指定はない。どうするか。',
  [('ACM の公開証明書を DNS 検証で発行し、ALB の証明書を入れ替える', '検証の記録がある限り、ACM が自動で更新します。'), ('インポートした証明書の自動更新を、有効にする', 'インポートした証明書は、自動更新の対象外です。'), ('期限の通知を受け取り、毎回インポートし直す', '止まる危険は減りますが、手作業が続きます。'), ('ACM の公開証明書を、メール検証で発行する', '更新のたびに、メールでの承認が必要です。')]),
  ('CloudFront に独自のドメイン名を設定する。東京の ACM で証明書を発行したが、CloudFront の画面で選べない。原因はどれか。',
  [('CloudFront で使う証明書は、us-east-1 の ACM に必要', 'CloudFront は、バージニア北部の証明書だけを使えます。'), ('CloudFront は、ACM の証明書に対応していない', '対応しています。'), ('東京の証明書を、CloudFront に共有する設定が必要', '証明書をリージョンの間で共有する設定はありません。'), ('CloudFront では、AWS Private CA の証明書が必要', '公開サイトには、公開の証明書を使います。')])]),

dict(skill='2.2.2', wrong='自己署名の証明書を配る', right='AWS Private CA で発行',
 need='社内のサービスどうしで互いを確かめ、証明書の発行と失効を 1 か所で管理したい',
 L=[('ecs', '社内の 60 サービス', ''), ('ci-warn', '自己署名', '検証を無効に'), ('ecs', '決済の API', '')], Lc=['なりすましに気付けない', '失効の手段がない'],
 R=[('ecs', '社内の 60 サービス', '証明書つき'), ('acm', '④ AWS Private CA', '短い有効期間'), ('alb', '決済の API', '相互 TLS')], Rc=['両側で相手を確かめる', '発行と失効を記録'],
 prob='社内の通信で証明書の検証を無効にしており、侵入テストで、決済の API になりすましができた',
 key='「社内だけの証明書」「相互 TLS」「認証局の運用を減らす」→ AWS Private CA',
 kw=('クライアントも証明書で確かめる', '相互 TLS ＋ AWS Private CA', '公開の ACM 証明書は公開サイト用'),
 story='お客様との通信は、自動で更新されます。社内の 60 のサービスは、開発者が作った自己署名の証明書を使い、エラーを避けるために検証を無効にしています。加盟店の端末からも、証明書で相手を確かめたいという要望が来ました。',
 fig=dict(title='社内の|認証局を階層|にし、両側で確かめる',
  groups=[('sf', 'セキュリティアカウント', 0, 0, 1, 2), ('acct', '決済アカウント', 2, 0, 4, 2)],
  nodes=dict(root=('acm', 'ルート認証局', 'ふだんは使わない', 0, 0), sub=('acm', '発行用の認証局', '', 1, 0), ram=('ram', 'AWS RAM', '組織に共有', 1, 1), c=('ecs', '注文のサービス', '7 日の証明書', 2, 1), alb=('alb', 'ALB', '相互 TLS', 3, 1), t=('s3', 'トラストストア', '信頼する認証局', 3, 0), p=('ecs', '決済の API', '', 4, 1), l=('s3', '接続のログ', '', 3, 2)),
  edges=[('root', 'sub', 1, ''), ('sub', 'ram', None, ''), ('ram', 'c', 2, ''), ('c', 'alb', 3, ''), ('t', 'alb', 4, ''), ('alb', 'p', None, ''), ('alb', 'l', 5, '')],
  steps=['ルート認証局は、発行用の認証局に署名するときだけ使います。', '発行用の認証局を、AWS RAM で各アカウントに共有します。', '注文のサービスは、有効期間の短い証明書で接続します。', 'ALB が、トラストストアの認証局が発行した証明書かを確かめます。', 'どの証明書が接続したかを、ログに残します。']),
 code=dict(title='ALB で、|相手の証明書を確かめる|', sec='Elastic Load Balancing ・ CloudFormation', cap='社内の認証局の証明書を持つ相手だけを通すリスナー', lang='yaml',
  src='''Trust:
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
      - { Type: forward, TargetGroupArn: !Ref PayTargets }''', marks=[(6, 'ca-bundle.pem', '信頼する認証局の証明書をまとめたファイルです。'), (15, 'verify', 'ALB が検証し、不正な証明書の接続を拒否します。passthrough は、確認をアプリに任せます。')]),
 table=dict(title='社内の通信の保護は、|実行環境|で選ぶ', cols=['環境', '選ぶもの'], rows=[('ALB の後ろのサービス、加盟店の端末', 'ALB の相互 TLS ＋ AWS Private CA'), ('ECS のサービスどうし', 'ECS Service Connect の TLS'), ('EKS の Pod どうし', 'cert-manager ＋ AWS Private CA のプラグイン'), ('AWS のロールを持つサービスどうし', 'VPC Lattice の IAM 認証'), ('短い有効期間の証明書だけを使う', 'Private CA の短期証明書モード（7 日まで）')], hi=0),
 quiz=[('200 の社内サービスの間で相互 TLS を使う。証明書は 7 日以内の短いものだけで、40 のアカウントから発行する。費用と運用を抑えるには、どうするか。',
  [('AWS Private CA の短期証明書モードの認証局を 1 つ作り、AWS RAM で組織に共有する', '短期証明書モードは月の料金が低く、共有すればアカウントごとの認証局が要りません。'), ('40 のアカウントに、汎用モードの認証局を 1 つずつ作る', '認証局ごとに月の料金がかかり、管理も増えます。'), ('EC2 に OpenSSL で認証局を作る', '秘密鍵の保護と可用性を、自分で運用することになります。'), ('ACM の公開証明書を、社内の名前で発行する', '社内だけの名前には発行できず、7 日の指定もできません。')]),
  ('相互 TLS にした ALB で、特定の加盟店の端末だけが接続を拒否される。ほかの端末は接続できる。最初に確認するものはどれか。',
  [('その端末の証明書の期限・失効と、発行した認証局がトラストストアにあるか', '相互 TLS では、相手の証明書が有効で、信頼する認証局が発行したものである必要があります。'), ('ALB のサーバー証明書の期限', '期限切れなら、すべての端末に影響します。'), ('ターゲットのヘルスチェック', '異常なら、ほかの端末も使えません。'), ('ALB のアクセスログの保存期間', '接続の可否には影響しません。')])]),

dict(skill='2.2.3', wrong='すべてのキーを CloudHSM に', right='必要な処理だけ専用機器に',
 need='決済の規制で専用の HSM が必要。ほかのデータの運用は増やしたくない',
 L=[('ecs', '全システム', ''), ('hsm', 'CloudHSM', '1 台'), ('s3', 'S3・RDS', '連携を自作')], Lc=['1 台の故障で全停止', '専門の担当者が必要'],
 R=[('ecs', '決済の処理だけ', ''), ('hsm', '⑤ CloudHSM', '3 つの AZ'), ('kms', 'その他は KMS', '')], Rc=['規制の範囲だけに限定', '1 台が故障しても続く'],
 prob='「規制に対応するため」と全データを CloudHSM 1 台に移す案が出て、費用と停止の危険が増えそうだ',
 key='「専用（シングルテナント）の HSM」「PKCS #11」「AWS がキーに触れない」→ CloudHSM',
 kw=('自社専用の HSM と、標準の API が必要', 'AWS CloudHSM', 'FIPS 140 レベル 3 だけなら KMS'),
 story='社内の通信も、両側で確かめられるようになりました。グループに加わった加工会社は、カードの決済を扱います。取引先の規定に「自社だけが使う HSM」で署名することとあり、担当者は、会社の全データのキーを CloudHSM に移す案を作りました。',
 fig=dict(title='決済だけ、|専用の HSM|に分ける',
  groups=[('vpc', '決済の VPC（3 つの AZ）', 1, 0, 3, 2)],
  nodes=dict(p=('ecs', '決済アプリ', 'PKCS #11', 1, 1), h1=('hsm', 'HSM', 'AZ a', 3, 0), h2=('hsm', 'HSM', 'AZ c', 3, 1), h3=('hsm', 'HSM', 'AZ d', 3, 2), u=('users', '鍵の管理者', '3 人のうち 2 人', 0, 0), b=('s3', 'バックアップ', '暗号化済み', 4, 1), o=('ecs', 'ほかのシステム', '', 0, 2), k=('kms', 'AWS KMS', '', 1, 2), c=('ci-tool', 'クライアント SDK', '自動で切り替え', 2, 1)),
  edges=[('u', 'p', 1, 'dash'), ('p', 'c', 2, ''), ('c', 'h1', None, ''), ('c', 'h2', 3, ''), ('c', 'h3', None, ''), ('h2', 'b', 4, ''), ('o', 'k', 5, '')],
  steps=['重要な操作は、3 人のうち 2 人の承認が必要な設定（クォーラム認証）にします。', '決済アプリは、標準の PKCS #11 で HSM を呼びます。AWS もキーには触れられません。', '3 つの AZ の HSM が同じキーを持ちます。1 台が故障しても、SDK が残りを使います。', '毎日のバックアップは、暗号化されて保存されます。', '規定の対象でないシステムは、KMS を使い続けます。']),
 code=dict(title='|複数の AZ|に、HSM を追加する', sec='AWS CloudHSM ・ AWS CLI', cap='クラスターを作り、AZ ごとに HSM を追加する手順', lang='bash',
  src='''aws cloudhsmv2 create-cluster \\
  --hsm-type hsm2m.medium --mode FIPS \\
  --backup-retention-policy Type=DAYS,Value=90 \\
  --subnet-ids subnet-a subnet-c subnet-d

for az in ap-northeast-1a ap-northeast-1c ap-northeast-1d; do
  aws cloudhsmv2 create-hsm \\
    --cluster-id cluster-minato1 \\
    --availability-zone $az
done''', marks=[(2, 'FIPS', '認定された方式だけを使うモードです。後から変えられません。'), (3, 'backup-retention', 'バックアップの保存日数です。'), (7, 'create-hsm', '本番では、別々の AZ に 2 台以上を置きます。')]),
 table=dict(title='キーの保管場所は、|規制の文言|で選ぶ', cols=['選ぶもの', 'キーのある場所', '向く場面'], rows=[('AWS KMS', 'AWS が運用する共有の HSM', '多くの場合。AWS のサービスと連携'), ('CloudHSM キーストア', '自社の CloudHSM', 'KMS の連携を使い、専用の HSM も必要'), ('外部キーストア（XKS）', 'AWS の外の HSM', 'キーを国外や AWS に置けない規制'), ('AWS CloudHSM', '自社の CloudHSM', 'PKCS #11 や JCE で直接使う'), ('AWS Payment Cryptography', '決済専用の HSM（管理不要）', 'カードの PIN と CVV の処理')], hi=3),
 quiz=[('S3 と EBS のデータを暗号化する。規制で「キーは自社専用の HSM に保管する」ことが必要だが、AWS のサービスとの連携も使いたい。どうするか。',
  [('KMS の CloudHSM キーストアを作り、そのキーで S3 と EBS を暗号化する', 'キーは自社の CloudHSM に保管され、KMS の連携も使えます。'), ('KMS の標準のキーストアを使う', 'HSM は複数の利用者で共有するため、専用の要件に合いません。'), ('アプリから CloudHSM を直接呼び、S3 と EBS の暗号化を自作する', 'EBS の暗号化との連携を、自作することは現実的でありません。'), ('ACM で、専用の証明書を発行する', '証明書の管理で、保管中の暗号化のキーではありません。')]),
  ('CloudHSM のクラスターを HSM 1 台で運用している。AZ の障害でも、署名の処理を続けたい。どうするか。',
  [('別の AZ に、HSM を 1 台以上追加する', 'クラスターの HSM は自動で同期し、SDK が使える HSM に切り替えます。'), ('同じ AZ に、HSM をもう 1 台追加する', 'AZ の障害では、2 台とも使えなくなります。'), ('毎日のバックアップから復元する', '復元している間、処理が止まります。'), ('HSM のインスタンスタイプを大きくする', '1 台のままでは、AZ の障害で止まります。')])]),

dict(skill='2.2.4', wrong='量子の対策は将来の話とする', right='鍵の交換から先に移行する',
 need='20 年間秘密にする医療の相談データを、いま盗まれて将来復号される攻撃から守りたい',
 L=[('users', '健康相談アプリ', ''), ('ci-key', '楕円曲線の鍵交換', ''), ('alb', 'ALB', '')], Lc=['暗号文を集められている', '将来、復号される恐れ'],
 R=[('users', '健康相談アプリ', '対応する TLS'), ('shield', '⑥ ML-KEM との併用', 'TLS 1.3'), ('alb', 'ALB', '新しいポリシー')], Rc=['将来の復号に備える', '未対応の相手は従来の方式'],
 prob='20 年守る必要がある相談データの通信が、量子コンピューターで解読できる鍵交換だけを使っている',
 key='「いま集めて、後で復号（harvest now, decrypt later）」→ ML-KEM を使うハイブリッドの鍵交換',
 kw=('長く守るデータの通信を、量子から守る', 'ML-KEM のハイブリッド鍵交換', '署名の対策は ML-DSA'),
 story='規制への対応は、必要な範囲で終わりました。食品の健康相談のサービスでは、相談の内容を 20 年間守る約束をしています。セキュリティの担当者から、暗号化した通信をいま集めておき、将来の量子コンピューターで復号する攻撃の説明がありました。',
 fig=dict(title='守る期間の長い|通信から移行|する',
  groups=[('acct', '健康相談アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', '新しいアプリ', 'ML-KEM に対応', 0, 0), o=('users', '古い端末', 'TLS 1.2', 0, 2), a=('alb', 'ALB', 'PQ ポリシー', 1, 1), app=('ecs', '相談アプリ', '新しい SDK', 2, 1), k=('kms', 'AWS KMS', 'ML-KEM の TLS', 3, 0), s=('secrets', 'Secrets Manager', '', 4, 0), d=('s3', '相談の記録', 'AES-256', 4, 1), l=('s3', '接続のログ', '鍵交換の方式', 1, 2), q=('athena', 'Athena', '残りを集計', 3, 2)),
  edges=[('u', 'a', 1, ''), ('o', 'a', 2, ''), ('a', 'app', None, ''), ('app', 'k', 3, ''), ('app', 'd', 4, ''), ('a', 'l', None, ''), ('l', 'q', 5, '')],
  steps=['対応するアプリとは、従来の方式と ML-KEM を組み合わせて鍵を交換します。', '古い端末は、従来の方式でつながります。接続は切れません。', 'AWS の API との通信も、新しい SDK で ML-KEM を使います。', '保存したデータの AES-256 は、量子コンピューターでも十分に安全とされ、変える必要はありません。', '接続のログで、従来の方式の端末を数え、更新を進めます。']),
 code=dict(title='ALB の、|TLS ポリシー|を切り替える', sec='Elastic Load Balancing ・ AWS CLI', cap='ML-KEM に対応するポリシーに替え、鍵交換の方式を確かめるもの', lang='bash',
  src='''aws elbv2 modify-listener \\
  --listener-arn "$LISTENER_ARN" \\
  --ssl-policy ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09

# 接続のログを有効にし、鍵交換の方式を記録する
aws elbv2 modify-load-balancer-attributes \\
  --load-balancer-arn "$ALB_ARN" \\
  --attributes Key=connection_logs.s3.enabled,Value=true \\
    Key=connection_logs.s3.bucket,Value=minato-alb-logs

# 対応する OpenSSL で確認する
openssl s_client -connect soudan.example.com:443 \\
  -groups X25519MLKEM768''', marks=[(3, 'PQ-2025-09', 'ML-KEM と従来の方式の両方を受けるポリシーです。証明書の変更は不要です。'), (8, 'connection_logs', 'どの方式で接続したかを、後から集計できます。'), (13, 'X25519MLKEM768', '従来の X25519 と、ML-KEM の組み合わせです。')]),
 table=dict(title='耐量子暗号の移行は、|危険の大きい順|に進める', cols=['対象', '方式', '急ぐ理由'], rows=[('インターネットの通信の鍵交換', 'ML-KEM ＋ 従来の方式', 'いま集められ、後で復号される'), ('拠点をつなぐ VPN', 'ML-KEM の鍵交換', '同じ危険がある'), ('長く使う署名（機器のプログラムなど）', 'ML-DSA', '機器の交換が難しい'), ('サーバー証明書の署名', '認証局の対応後に ML-DSA', '将来の偽造が対象で、過去の通信には影響しない'), ('保存データの AES-256', '変更なし', '対称キーは十分に長い')], hi=0),
 quiz=[('会社が、30 年間守る研究データを、インターネット経由で AWS に送っている。「暗号化した通信をいま集めて将来復号する」攻撃に備え、最初に行うことはどれか。',
  [('ML-KEM を使うハイブリッドの鍵交換に対応する TLS を、両側で有効にする', '通信の鍵を守るため、集められた暗号文も将来復号されにくくなります。'), ('S3 の暗号化を、AES-256 から ML-DSA に変える', 'ML-DSA は署名の方式で、データの暗号化には使いません。'), ('サーバー証明書の RSA のキーを、2048 から 4096 ビットにする', 'RSA は長くしても、量子コンピューターへの対策になりません。'), ('KMS キーのローテーションを、毎日にする', '通信の鍵交換には影響しません。')]),
  ('ALB のセキュリティポリシーを、PQ の付くものに変えた。TLS 1.2 だけの古い端末は、どうなるか（1.2 を含むポリシーを選んだ）。',
  [('従来の鍵交換で、これまでどおり接続できる', 'ML-KEM は TLS 1.3 で使われ、対応しない相手は従来の方式になります。'), ('接続を拒否される', '1.2 を含むポリシーなら、従来の方式で接続できます。'), ('ML-KEM で接続される', 'TLS 1.2 では、ハイブリッドの鍵交換は使われません。'), ('暗号化なしの HTTP に変わる', '暗号化のない接続に変わることはありません。')])]),

dict(skill='2.2.4', wrong='鍵ファイルで署名する', right='KMS の ML-DSA で署名する',
 need='店舗の機器のプログラムに、15 年使える署名を付け、改ざんしたものを動かさせたくない',
 L=[('users', '開発者', ''), ('ci-key', 'RSA の鍵ファイル', 'PC に保管'), ('ci-cube', '店舗の機器', '15 年使う')], Lc=['鍵が漏れると偽造される', '将来の偽造に弱い'],
 R=[('codepipeline', 'リリースの処理', ''), ('kms', '⑦ ML-DSA のキー', '外に出ない'), ('ci-cube', '店舗の機器', '公開鍵で確認')], Rc=['署名できる人を限る', '量子コンピューターに備える'],
 prob='店舗の機器のプログラムを、開発者の PC の RSA 鍵で署名しており、機器は 15 年間交換しない',
 key='「長く使う署名」「秘密鍵を外に出さない」→ KMS の ML-DSA の非対称キー',
 kw=('機器のプログラムに、将来も有効な署名', 'KMS ＋ ML-DSA', 'SIGN_VERIFY 用の非対称キー'),
 story='通信の備えは始まりました。最後は、署名です。30 店舗のレジと冷蔵庫の機器は、15 年使います。機器に入れた公開鍵は、後から変えるのが難しいため、いま選ぶ署名の方式が、15 年後まで残ります。',
 fig=dict(title='署名の|秘密鍵を KMS に置く|',
  groups=[('acct', 'リリース用アカウント', 0, 0, 3, 2), ('onprem', '店舗', 4, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'リリースの処理', '', 0, 1), a=('ci-check', '承認', '責任者', 1, 0), h=('codebuild', '署名の処理', 'ハッシュを計算', 1, 1), k=('kms', '署名のキー', 'ML_DSA_65', 2, 0), s=('s3', 'プログラムと署名', '', 3, 1), d=('ci-cube', '店舗の機器', '公開鍵を内蔵', 4, 1), c=('cloudtrail', 'CloudTrail', '署名の記録', 2, 2), x=('ci-warn', '改ざんしたもの', '', 4, 2)),
  edges=[('p', 'h', 1, ''), ('a', 'h', None, ''), ('h', 'k', 2, ''), ('h', 's', 3, ''), ('s', 'd', 4, ''), ('h', 'c', None, ''), ('x', 'd', 5, 'bad')],
  steps=['責任者の承認の後に、署名の処理が動きます。', 'プログラムのハッシュを KMS に渡し、ML-DSA で署名します。秘密鍵は KMS の外に出ません。', 'プログラムと署名を、一緒に保存します。', '機器は、工場で入れた公開鍵で署名を確かめてから動かします。', '改ざんしたプログラムは、署名が合わず動きません。']),
 code=dict(title='|ML-DSA のキー|で、署名と検証をする', sec='AWS KMS ・ AWS CLI', cap='署名用のキーを作り、小さなファイルに署名して公開鍵を取り出すもの', lang='bash',
  src='''KEY=$(aws kms create-key --key-spec ML_DSA_65 \\
  --key-usage SIGN_VERIFY \\
  --query KeyMetadata.KeyId --output text)

# 4096 バイトまでは、RAW でそのまま渡す
aws kms sign --key-id "$KEY" \\
  --message fileb://manifest.json --message-type RAW \\
  --signing-algorithm ML_DSA_SHAKE_256 \\
  --query Signature --output text | base64 -d > manifest.sig

aws kms get-public-key --key-id "$KEY" \\
  --query PublicKey --output text | base64 -d > device.pub''', marks=[(1, 'ML_DSA_65', '44・65・87 の 3 種類があり、数が大きいほど強く、署名も大きくなります。'), (7, 'RAW', '大きいファイルは、手元で計算した値を EXTERNAL_MU で渡します。'), (11, 'get-public-key', '公開鍵を機器に入れます。確認に AWS への通信は要りません。')]),
 table=dict(title='KMS キーの種類は、|使い道|で選ぶ', cols=['使い道', 'キーの種類', '自動ローテーション'], rows=[('データの暗号化', '対称（SYMMETRIC_DEFAULT）', 'できる'), ('長く使う署名', 'ML-DSA', 'できない'), ('一般の署名（トークンなど）', 'ECC・RSA', 'できない'), ('値の改ざんの確認', 'HMAC', 'できない'), ('AWS の外の相手が暗号化して送る', 'RSA の暗号化用', 'できない')], hi=1),
 quiz=[('工場の機器を 15 年使う。機器のプログラムに付ける署名を、量子コンピューターによる偽造にも強くし、秘密鍵を取り出せないようにしたい。どうするか。',
  [('KMS に ML-DSA の署名用のキーを作り、公開鍵を機器に入れる', '秘密鍵は KMS の外に出ず、機器は公開鍵だけで確認できます。'), ('KMS の対称キーでプログラムを暗号化し、機器に復号させる', '機器ごとに AWS の認証情報と通信が必要で、署名の代わりにもなりません。'), ('ML-KEM のキーで署名する', 'ML-KEM は鍵の交換のための方式で、署名はできません。'), ('RSA 4096 のキーで署名し、S3 に秘密鍵を保存する', '量子コンピューターへの備えにならず、秘密鍵も取り出せます。')]),
  ('KMS の非対称の署名用のキーを、2 年ごとに更新する規則がある。正しい方法はどれか。',
  [('新しいキーを作り、エイリアスを切り替え、確認する側に新しい公開鍵も配る', '非対称キーは自動ローテーションに対応せず、公開鍵も変わるため、配布の計画が必要です。'), ('自動ローテーションを有効にする', '自動ローテーションは、KMS が作った対称の暗号化キーだけが対象です。'), ('エイリアスだけを新しいキーに変える', '確認する側が古い公開鍵のままだと、新しい署名を確認できません。'), ('古いキーをすぐに削除する', '古い署名の確認や、切り替えの間の処理に影響します。')])]),
]
SERVICES = [('kms', 'AWS KMS', 'キーの作成・利用・更新と、使用の記録'), ('acm', 'AWS Certificate Manager', '公開証明書の発行と自動更新'), ('acm', 'AWS Private CA', '社内の証明書を発行する認証局'), ('hsm', 'AWS CloudHSM', '自社だけが使う HSM。PKCS #11 などで直接使う'), ('alb', 'Application Load Balancer', 'TLS の終端、相互 TLS、耐量子の鍵交換'), ('cloudtrail', 'AWS CloudTrail', 'キーの使用と管理の操作を記録する'), ('ram', 'AWS RAM', '認証局を、組織のアカウントに共有する')]
SOURCES = [D + x for x in ('kms/latest/developerguide/rotating-keys-enable.html|KMS：自動ローテーション', 'kms/latest/developerguide/multi-region-keys-overview.html|KMS：マルチリージョンキー', 'kms/latest/developerguide/key-store-overview.html|KMS：キーストアの種類', 'kms/latest/developerguide/symm-asymm-choose-key-spec.html|KMS：キーの種類（ML-DSA を含む）', 'acm/latest/userguide/managed-renewal.html|ACM：自動更新', 'privateca/latest/userguide/PcaWelcome.html|AWS Private CA の概要', 'elasticloadbalancing/latest/application/mutual-authentication.html|ALB の相互 TLS', 'elasticloadbalancing/latest/application/describe-ssl-policies.html|ALB のセキュリティポリシー', 'cloudhsm/latest/userguide/introduction.html|AWS CloudHSM の概要')] + ['https://aws.amazon.com/security/post-quantum-cryptography/|AWS の耐量子暗号の取り組み']
