"""SCS-C03 タスク 5.1 の原稿（内容だけ）。組み立ては scs_make.py。"""
from scs_make import *
D = Deck('scs-5a', '5.1', '転送中のデータの保護',
  title='SCS-C03 対策 分野5 その1・転送中のデータの保護（物語つき網羅版）',
  task_ja='転送中のデータのコントロールを設計し、実装する',
  task_en='Design and implement controls for data in transit')
D.items = [
 ('S1', 'Design and configure mechanisms to require encryption when connecting to connect to resources (for example, by configuring Elastic Load Balancing [ELB] security policies, by enforcing TLS configurations).', 'リソースへの接続時に暗号化を義務付けるメカニズムを設計し、設定する [Elastic Load Balancing (ELB) セキュリティポリシーの設定、TLS 設定の強制適用など]', [1,2,3,4,5]),
 ('S2', 'Design and configure mechanisms for secure and private access to resources (for example, AWS PrivateLink, VPC endpoints, AWS Client VPN, AWS Verified Access).', 'リソースへのセキュアなプライベートアクセスのためのメカニズムを設計し、設定する (AWS PrivateLink、VPC エンドポイント、AWS Client VPN、AWS Verified Access など)', [6,7,8]),
 ('S3', 'Design and configure inter-resource encryption in transit (for example, inter-node encryption configurations for Amazon EMR, Amazon EKS, SageMaker AI, Nitro encryption).', '転送中のリソース間暗号化を設計し、設定する (Amazon EMR、Amazon EKS、SageMaker AI、Nitro 暗号化のためのノード間暗号化設定など)', [9,10,11,12]),
]
D.phases = [('暗号化を義務付ける', 1, 5), ('閉じた経路で接続する', 6, 8), ('リソースの間の暗号化', 9, 12)]

D.case(1, '', wrong='HTTPS にするだけ', right='ELB のセキュリティポリシーを更新',
 when='カード会社の検査の前',
 need='古い暗号化の方法での接続を、受け付けないようにしたい',
 prob='HTTPS にしているのに、検査で TLS 1.0 を受け付けると指摘された',
 key='「TLS 1.2 以上だけを、ロードバランサーで受け付ける」→ ELB のセキュリティポリシー',
 story='権限の整理が終わり、データの保護に進みます。来月はカード会社の検査です。通販サイトは HTTPS ですが、事前の検査で「TLS 1.0 を受け付けています」と指摘されました。',
 L=f('u users 古い端末|TLS 1.0 0,0; a alb ALB|2016-08 のまま 1,0!; e ec2 通販サイト|検査で不合格 2,0!', 'u>a! a>e!'),
 R=f('u users お客様|TLS 1.3 か 1.2 0,0; a alb ALB|新しいポリシー 1,0; e ec2 通販サイト|検査に合格 2,0; c acm ACM|証明書を自動更新 1,1', 'u>a a>e c>a'),
 mech=m('ALB の TLS リスナーの構成', 'h users HTTP のリクエスト|80 番 0,0; r alb リダイレクト|443 番へ 2,0; p shield セキュリティポリシー|バージョンと暗号の種類 4,0; c acm 証明書|サイトの名前を証明 4,2; s cloudfront HSTS|次も HTTPS だけ 2,2; o orgs SCP|古いポリシーを拒否 0,2',
   'h>r:1 r>p:2 p>c:3 c>s:4 s>o', 'HTTPS に移す｜80 番のリスナーは、443 番へのリダイレクトだけにします。','方法を合わせる｜ポリシーにある TLS のバージョンと、暗号の種類だけを使います。','サイトを証明する｜ACM の証明書を付けます。更新も自動です。','次からも守る｜HSTS のヘッダーで、ブラウザに HTTPS だけを使わせます。'),
 code=code('Elastic Load Balancing','HTTPS のリスナー','TLS 1.2 と 1.3 だけを受け付ける、ALB のリスナーの CloudFormation テンプレート','yaml','''
HttpsListener:
  Type: AWS::ElasticLoadBalancingV2::Listener
  Properties:
    LoadBalancerArn: !Ref ShopAlb
    Port: 443
    Protocol: HTTPS
    SslPolicy:
      ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09
    Certificates:
      - CertificateArn: !Ref ShopCert
    DefaultActions:
      - Type: forward
        TargetGroupArn: !Ref ShopTargets''', (8,'推奨のポリシーです。省くと、CloudFormation では古いバージョンも受け付ける 2016-08 になります。'), (10,'ACM の証明書です。同じリージョンに必要です。')),
 table=t('ELB のセキュリティポリシーの名前', '名前の一部｜意味', '''TLS13-1-2｜TLS 1.3 と 1.2 を受け付ける
TLS13-1-3｜TLS 1.3 だけを受け付ける
Res｜使える暗号の種類を、強い物に限定
FIPS｜FIPS の検証済みの暗号モジュールを使う
PQ｜TLS 1.3 で、量子コンピューターに備えたキー交換も使う''', 0, 'コンソールの既定は新しいポリシーですが、CLI、CloudFormation、CDK の既定は ELBSecurityPolicy-2016-08 です。テンプレートでは、ポリシーの名前を必ず書きます。使えるポリシーは、ELB の条件キーを使った SCP で限定できます。'),
 quiz=[q('みなと商店の ALB は CloudFormation で作成し、SslPolicy を書いていません。検査で「TLS 1.0 を受け付ける」と指摘されました。どうすべきですか。','SslPolicy に、TLS 1.2 以上のセキュリティポリシーを指定する','CloudFormation の既定は、古いバージョンも受け付ける 2016-08 のポリシーです','ACM の証明書を、新しく発行し直す｜証明書はサイトの名前を証明する物で、受け付ける TLS のバージョンは決めません','セキュリティグループで、443 番だけを許可する｜ポートは限定できますが、443 番の中の TLS のバージョンは選べません','ALB を、2 つの AZ に増やす｜可用性は上がりますが、暗号化の方法は変わりません'),
  q('みなと商店は、組織のどのアカウントでも、TLS 1.0 を受け付けるロードバランサーを作れないようにします。最も適切な方法はどれですか。','ELB のセキュリティポリシーの条件キーを使い、SCP で古いポリシーを拒否する','作成と変更の時点で、すべてのアカウントに同じ制限を適用できます','毎月、すべてのロードバランサーを手で確認する｜次の確認まで、古いポリシーのロードバランサーが動き続けます','ACM の証明書の発行を、すべて停止する｜HTTPS を使えなくなり、暗号化そのものができません','CloudTrail で、作成の操作を記録する｜作成の後に分かりますが、作成は防げません')])

D.case(2, '', wrong='利用者の設定に任せる', right='aws:SecureTransport で HTTP を拒否',
 when='写真の取り込みの確認',
 need='S3 への通信を、すべて暗号化した接続だけにしたい',
 prob='倉庫の古い機械が、HTTP のまま S3 に写真を送っている',
 key='「S3 への HTTP のリクエストを拒否」→ バケットポリシーの aws:SecureTransport',
 story='入口の次は S3 です。アクセスログを調べると、倉庫の古い機械が HTTP で写真を送っていました。S3 は HTTPS を使えますが、既定では HTTP のリクエストも受け付けます。',
 L=f('m device 倉庫の機械|HTTP のまま 0,0!; s s3 写真のバケット|受け付ける 1,0; x internet 途中の通信|読み取れる 0,1!', 'm>s! x>s!'),
 R=f('m device 倉庫の機械|HTTPS に変更 0,0; s s3 写真のバケット|HTTP は拒否 1,0; c config Config|設定を確認 2,0; o orgs RCP|全バケットに適用 1,1', 'm>s c>s o>s'),
 mech=m('S3 への HTTP のリクエストを拒否する流れ', 'r device リクエスト|HTTP か HTTPS 0,1; p s3 バケットポリシー|条件を確認 2,1; d shield 拒否|HTTP なら 403 4,0; a lambda 次の確認|HTTPS なら進む 4,2; o orgs RCP|組織のすべて 2,0; l cloudtrail 記録|使った TLS のバージョン 2,2',
   'r>p:1 p>d:2 p>a:3 o>p:4 p>l', 'リクエストが届く｜S3 は、接続が暗号化されているかを条件キーで渡します。','HTTP なら拒否する｜aws:SecureTransport が false のリクエストを、すべて拒否します。','HTTPS なら続ける｜拒否に一致しないだけで、許可は別に必要です。','組織全体に広げる｜RCP なら、すべてのバケットに同じ拒否を適用できます。'),
 code=code('S3','HTTP のリクエストを拒否する','写真のバケットのバケットポリシー。暗号化していない接続を、相手に関係なく拒否します','json','''
{
  "Sid": "DenyInsecureTransport",
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:*",
  "Resource": [
    "arn:aws:s3:::minato-photos",
    "arn:aws:s3:::minato-photos/*"
  ],
  "Condition": {"Bool": {
    "aws:SecureTransport": "false"
  }}
}''', (4,'すべての相手が対象です。許可ではなく拒否なので、公開にはなりません。'), (7,'バケットの操作と、オブジェクトの操作の両方を対象にします。'), (11,'暗号化していない接続に一致します。')),
 table=t('接続の暗号化を義務付ける場所', '対象｜設定', '''S3｜バケットポリシーの aws:SecureTransport
S3 の TLS のバージョン｜s3:TlsVersion の条件
SQS・SNS｜リソースのポリシーの aws:SecureTransport
CloudFront｜ビューワープロトコルポリシーで HTTPS だけ
EFS｜マウントのときに TLS を使い、ポリシーでも必須にする''', 0, 'よくある間違いは、「aws:SecureTransport が true なら許可」と書くことです。Principal が「*」だと、HTTPS を使う誰にでも公開してしまいます。必ず「false なら拒否」と書き、許可は別の記述にします。'),
 quiz=[q('みなと商店は、S3 バケットへの暗号化していない接続を、すべて拒否します。ほかのアクセスの許可は変えません。どうすべきですか。','aws:SecureTransport が false のリクエストを、明示的に拒否する','HTTP のリクエストだけに一致し、既存の許可はそのまま使えます','aws:SecureTransport が true のリクエストを、全員に許可する｜HTTPS を使う誰にでも、データを公開してしまいます','バケットの既定の暗号化を、SSE-KMS にする｜保管中のデータの暗号化で、接続の方法は制限しません','S3 Transfer Acceleration を有効にする｜転送を速くする機能で、HTTP の拒否はできません'),
  q('みなと商店の、次のバケットポリシーの問題はどれですか。','HTTPS を使えば、誰でもオブジェクトを読める','Principal が「*」の許可なので、暗号化した接続のすべてに公開されます','HTTP のリクエストだけを許可している｜条件は true なので、HTTPS のリクエストに一致します','オブジェクトが、暗号化されずに保存される｜保存のときの暗号化とは、別の設定です','ポリシーの書き方が間違っていて、保存できない｜正しい書き方なので、公開をブロックする設定がなければ保存できます',
   code=code('','','','json','''
{"Effect": "Allow", "Principal": "*",
 "Action": "s3:GetObject",
 "Resource": "arn:aws:s3:::minato-photos/*",
 "Condition": {"Bool":
   {"aws:SecureTransport": "true"}}}'''))])

D.case(3, '', wrong='暗号化は接続する側しだい', right='RDS で TLS 接続を必須にする',
 when='注文データベースの接続の確認',
 need='データベースへの接続を暗号化し、偽のサーバーにも接続しないようにしたい',
 prob='120 の接続のうち 31 が、暗号化されていない',
 key='「データベースへの接続に、TLS を強制」→ パラメータグループ（rds.force_ssl）と証明書の検証',
 story='次はデータベースです。Aurora は保管中のデータを暗号化しています。しかし、接続の一覧を見ると、31 の接続が暗号化されていませんでした。古いバッチの設定に、TLS の指定がなかったためです。',
 L=f('b lambda 古いバッチ|TLS の指定なし 0,0; d aurora データベース|受け付ける 1,0!; x internet 通信の内容|平文 2,0!', 'b>d! d>x!'),
 R=f('b lambda バッチ|証明書も検証 0,0; d aurora データベース|TLS を必須 1,0; c acm RDS の CA|サーバーを証明 0,1; p config パラメータ|force_ssl = 1 1,1', 'b>d c>b p>d'),
 mech=m('Aurora の TLS の強制と証明書の検証', 'p config パラメータグループ|TLS を必須 0,0; d aurora データベース|平文を拒否 2,0; s acm サーバー証明書|RDS の CA が発行 4,0; c lambda 接続する側|証明書を検証 4,2; n users 名前の確認|接続先と一致 2,2; m cloudwatch 確認|接続の状態 0,2',
   'p>d:1 d>s:2 s>c:3 c>n:4 n>m', '必須にする｜サーバーの側の設定で、暗号化していない接続を拒否します。','証明書を示す｜データベースは、RDS の認証局が発行した証明書を示します。','検証する｜接続する側に、RDS の CA の証明書を入れて検証します。','名前も確かめる｜verify-full で、接続先の名前も一致するかを確かめます。'),
 code=code('Amazon Aurora','接続の側で証明書を検証する','PostgreSQL に接続するアプリの設定。暗号化し、RDS の証明書と接続先の名前を確かめます','bash','''
# データベースの側（パラメータグループ）
#   rds.force_ssl = 1

psql "host=orders.cluster-xxxx.
        ap-northeast-1.rds.amazonaws.com
      port=5432
      dbname=orders
      user=app_order
      sslmode=verify-full
      sslrootcert=/certs/global-bundle.pem"''', (2,'暗号化していない接続を、データベースが拒否します。'), (9,'証明書の発行元と、接続先の名前の両方を確かめます。require では、暗号化だけで相手を確かめません。'), (10,'AWS が配布する、RDS の認証局の証明書です。古くなる前に更新します。')),
 table=t('データベースの TLS を必須にする設定', 'サービス｜設定', '''RDS・Aurora PostgreSQL｜rds.force_ssl を 1 にする
RDS・Aurora MySQL｜require_secure_transport を ON にする
RDS for SQL Server｜rds.force_ssl を 1 にする
Amazon Redshift｜require_ssl を true にする
ElastiCache｜作成のときなどに、転送中の暗号化を有効にする''', 0, '必須にする前に、暗号化していない接続を一覧で確認し、アプリを先に直します。確認をしないと、必須にした瞬間に古いバッチが止まります。RDS の CA の証明書には期限があるため、接続する側の証明書も計画して更新します。'),
 quiz=[q('みなと商店は、Aurora PostgreSQL への暗号化していない接続を、アプリの設定に関係なく拒否します。どうすべきですか。','パラメータグループで、rds.force_ssl を 1 にする','データベースの側で必須にするため、設定を忘れたアプリの接続も拒否できます','KMS で、データベースのストレージを暗号化する｜保管中のデータの暗号化で、接続の通信は暗号化しません','セキュリティグループで、5432 番を閉じる｜暗号化した接続も、すべて止まってしまいます','データベースのパスワードを、30 日ごとに変更する｜認証情報の保護で、通信の暗号化は変わりません'),
  q('みなと商店のアプリは、sslmode=require で Aurora に接続しています。通信は暗号化されていますが、検査で「偽のサーバーに接続するおそれ」を指摘されました。どうすべきですか。','RDS の CA の証明書を入れ、sslmode を verify-full にする','証明書の発行元と接続先の名前を確かめ、偽のサーバーへの接続を防げます','sslmode を disable にする｜暗号化もなくなり、さらに危険になります','rds.force_ssl を、もう一度 1 にする｜サーバーの側の設定で、接続する側の検証は増えません','ストレージの暗号化のキーを、変更する｜保管中のデータの設定で、接続先の確認には関係がありません')])

D.case(4, '', wrong='ロードバランサーまで暗号化', right='ALB からターゲットまで TLS にする',
 when='カード情報の通信の確認',
 need='カードの情報を、途中で一度も平文にせずに届けたい',
 prob='ALB で暗号化が終わり、その先の決済のサーバーまでは HTTP のまま',
 key='「エンドツーエンドの暗号化、途中で復号しない」→ NLB の TCP リスナー（パススルー）',
 story='検査の担当者が、構成図を見て質問しました。「ALB から決済のサーバーまでは、暗号化されていますか」。答えは HTTP でした。VPC の中でも、カードの情報を平文で送ってはいけないルールです。',
 L=f('u users お客様|HTTPS 0,0; a alb ALB|ここで復号 1,0; e ec2 決済サーバー|HTTP で届く 2,0!', 'u>a a>e!'),
 R=f('u users お客様|TLS 0,0; n nlb NLB|復号しない 1,0; e ec2 決済サーバー|ここで復号 2,0; k secrets 証明書のキー|サーバーだけ 2,1', 'u>n n>e k>e'),
 mech=m('TLS を終端する場所の選び方', 'u users リクエスト|TLS で送る 0,1; a alb ALB で復号|WAF を使える 2,0; r ec2 もう一度暗号化|HTTPS の対象 4,0; n nlb NLB の TCP|そのまま通す 2,2; s ec2 サーバーで復号|途中で読めない 4,2; w shield 選ぶ基準|検査か秘密か 4,1',
   'u>a:1 a>r:2 u>n:3 n>s:4 w>r', 'ALB で復号する｜内容を見て、WAF の検査やパスの振り分けができます。','もう一度暗号化する｜対象グループを HTTPS にし、サーバーまで暗号化します。','そのまま通す｜NLB の TCP リスナーは、TLS を復号せずに送ります。','サーバーで復号する｜途中では読めません。証明書はサーバーで管理します。'),
 table=t('復号する場所の選び方', '方法｜向いている場面', '''ALB だけで復号｜VPC の中の平文が許される
ALB で復号し、もう一度暗号化｜WAF を使い、サーバーまで暗号化もする
NLB の TLS リスナー｜証明書は ACM・HTTP 以外の通信
NLB の TCP リスナー｜途中で復号してはいけない
CloudFront の後ろ｜オリジンも HTTPS だけにする''', 1, 'ALB は、対象のサーバーの証明書を検証しません。自己署名の証明書でも接続できます。同じ VPC の中では、AWS のネットワークが送信元の偽装を防ぎます。それでも相手の証明が必要なら、サーバーどうしの mTLS を使います。'),
 quiz=[q('みなと商店の決済では、お客様の端末からサーバーまで、途中のどの機器でも復号してはいけません。負荷分散も必要です。どうすべきですか。','NLB の TCP リスナーを使い、サーバーで TLS を終わらせる','NLB は TLS をそのまま通すため、途中で復号されません','ALB の HTTPS リスナーを使い、対象も HTTPS にする｜サーバーまで暗号化できますが、ALB で一度復号されます','NLB の TLS リスナーに、ACM の証明書を付ける｜TLS リスナーでは、NLB で復号されます','CloudFront で、HTTPS だけを許可する｜CloudFront のエッジで復号されます'),
  q('みなと商店の会員ページは、AWS WAF でリクエストの内容を検査します。ALB からサーバーまでの通信も暗号化が必要です。どうすべきですか。','ALB の HTTPS リスナーで復号し、対象グループも HTTPS にする','ALB で WAF の検査ができ、その先は新しい TLS の接続で暗号化されます','NLB の TCP リスナーだけを使う｜途中で復号しないため、WAF で内容を検査できません','ALB の対象グループを、HTTP のままにする｜WAF は使えますが、サーバーまでの通信は平文です','ALB を外し、サーバーをインターネットに公開する｜WAF を付ける場所がなくなり、公開の範囲も広がります')])

D.case(5, '', wrong='API キーだけで相手を確認', right='API Gateway で mTLS を使う',
 when='取引先の API の追加',
 need='決めた取引先のサーバーだけが、API に接続できるようにしたい',
 prob='取引先の API キーが漏れ、別の場所から注文を送られた',
 key='「クライアントの証明書で、接続する相手を確認」→ 相互 TLS（mTLS）',
 story='卸売の取引先 12 社が、API で注文を送ります。1 社の API キーが漏れ、知らないサーバーから偽の注文が届きました。キーを知っていれば、どこからでも接続できる状態でした。',
 L=f('x internet 知らないサーバー|漏れたキー 0,0!; g apigw 注文の API|キーだけを確認 1,0; o dynamodb 偽の注文|46 件 2,0!', 'x>g! g>o!'),
 R=f('p onprem 取引先のサーバー|証明書を示す 0,0; g apigw 注文の API|証明書を検証 1,0; o dynamodb 注文|本物だけ 2,0; t s3 トラストストア|信頼する CA 1,1', 'p>g g>o t>g'),
 mech=m('相互 TLS（mTLS）の証明書の検証の流れ', 'c onprem 取引先|証明書とプライベートキー 0,0; g apigw カスタムドメイン|mTLS を有効 2,0; t s3 トラストストア|CA の証明書 4,0; v iam 失効の確認|番号を調べる 4,2; a lambda 会社を特定|証明書の名前 2,2; d dynamodb 注文|会社ごとに記録 0,2',
   'c>g:1 g>t:2 t>v:3 v>a:4 a>d', '証明書を示す｜接続のときに、取引先も証明書と、キーを持つ証明を送ります。','発行元を確かめる｜S3 に置いた CA の証明書で、信頼できる発行元かを見ます。','失効を調べる｜API Gateway は失効を確認しないため、Lambda で確認します。','会社を決める｜証明書の名前から会社を決め、その会社の注文だけを受けます。'),
 code=code('API Gateway','mTLS のドメイン名','取引先用の API のカスタムドメインで、mTLS を有効にする CloudFormation テンプレート','yaml','''
PartnerDomain:
  Type: AWS::ApiGateway::DomainName
  Properties:
    DomainName: partner.minato.example
    RegionalCertificateArn: !Ref ApiCert
    EndpointConfiguration:
      Types: [REGIONAL]
    SecurityPolicy: TLS_1_2
    MutualTlsAuthentication:
      TruststoreUri: s3://minato-trust/ca.pem
      TruststoreVersion: !Ref CaVersion''', (8,'TLS 1.2 以上を必須にします。'), (10,'信頼する認証局の証明書です。このバケットの書き込みは、厳しく制限します。'), (11,'S3 のバージョンを指定し、知らない間に差し替えられることを防ぎます。')),
 table=t('mTLS を使える場所', '場所｜特徴', '''API Gateway｜カスタムドメインが必要。失効の確認は自分で行う
ALB の検証モード｜トラストストアで検証。CRL も登録できる
ALB のパススルーモード｜証明書をヘッダーで渡し、アプリが検証する
NLB の TCP リスナー｜サーバーが、直接検証する
Amazon VPC Lattice など｜サービスの間は、IAM の署名も選べる''', 0, 'API Gateway の mTLS では、既定の execute-api の URL を無効にします。残すと、証明書なしでその URL から接続できます。mTLS は「相手が誰か」の確認なので、できることは別に認可で決めます。'),
 quiz=[q('みなと商店は、取引先のサーバーを X.509 証明書で確認する API を、API Gateway で作ります。カスタムドメインで mTLS を有効にしました。証明書なしでも、別の URL から接続できます。どうすべきですか。','既定の execute-api エンドポイントを無効にする','mTLS はカスタムドメインに適用され、既定の URL には適用されません','トラストストアを、別のリージョンに移す｜証明書の発行元の一覧の場所で、別の URL の接続は止まりません','API キーを、もう一度発行する｜キーを知っていれば、証明書なしで接続できます','TLS のセキュリティポリシーを、1.0 にする｜古い方法を許可するだけで、証明書は必須になりません'),
  q('みなと商店は、ALB の相互 TLS の検証モードを使っています。取引先の 1 社が、証明書のプライベートキーを漏えいしました。その証明書だけを、すぐに拒否するにはどうすべきですか。','発行元の CRL を更新し、ALB のトラストストアに登録する','失効した証明書の番号を使って、その 1 枚だけを拒否できます','トラストストアから、認証局の証明書を削除する｜同じ認証局を使う、ほかの取引先も接続できなくなります','ALB のサーバー証明書を、更新する｜ALB が示す証明書で、取引先の証明書の失効とは関係がありません','セキュリティグループで、443 番を閉じる｜すべての取引先の接続が止まります')])

D.case(6, '', wrong='VPC 全体を接続する', right='PrivateLink でサービスを公開する',
 when='在庫サービスの提供',
 need='取引先の VPC から、在庫の API だけを、インターネットを通さずに使わせたい',
 prob='VPC ピアリングで、取引先がデータベースの場所まで届いた',
 key='「別の VPC に、1 つのサービスだけをプライベートに提供」→ AWS PrivateLink',
 story='取引先の 1 社も AWS を使っています。在庫の API のために VPC ピアリングで接続すると、ルートとセキュリティグループの間違いで、取引先から社内のサーバーまで届くことが分かりました。',
 L=f('p vpcsvc 取引先の VPC|10.0.0.0/16 0,0; v vpcsvc みなと商店の VPC|全体に届く 1,0!; d rds データベース|見えてしまう 2,0!', 'p>v! v>d!'),
 R=f('p privatelink 取引先の VPC|エンドポイント 0,0; n nlb エンドポイントサービス|承認した相手 1,0; a ecs 在庫の API|これだけ 2,0', 'p>n n>a'),
 mech=m('PrivateLink で取引先に API を提供する構成', 'c ec2 取引先のアプリ|在庫を調べる 0,0; e privatelink エンドポイント|取引先の IP 2,0; s vpcsvc サービス|接続を承認 4,0; n nlb NLB|みなと商店の VPC 4,2; a ecs 在庫の API|TLS と認証 2,2; l cloudwatch ログ|利用を記録 0,2',
   'c>e:1 e>s:2 s>n:3 n>a:4 a>l', '近くに接続する｜取引先は、自分の VPC の中の IP に接続します。','承認を確かめる｜許可した相手のアカウントだけが、接続を申し込めます。','サービスに届ける｜通信は AWS のネットワークだけを通り、逆向きには接続できません。','認証も行う｜経路が閉じていても、TLS と API の認証は続けます。'),
 table=t('VPC の間の接続の選び方', '方法｜特徴', '''AWS PrivateLink｜1 つのサービスだけ・一方向・IP の重なりも可
VPC ピアリング｜2 つの VPC の全体・双方向・IP の重なりは不可
Transit Gateway｜多くの VPC とオンプレミスの全体
Amazon VPC Lattice｜多くのサービスを、認可のポリシー付きで接続
公開の API｜相手が AWS を使っていない''', 0, 'PrivateLink の接続は、経路を閉じるだけで、内容の暗号化を自動では追加しません。サービスでは TLS を使います。取引先の側では、エンドポイントのセキュリティグループで、使えるサーバーを限定します。'),
 quiz=[q('みなと商店は、取引先の VPC に、在庫の API だけをプライベートに提供します。2 つの VPC の IP アドレスの範囲は重なっています。どうすべきですか。','NLB で AWS PrivateLink のエンドポイントサービスを作る','1 つのサービスだけに接続でき、IP の範囲が重なっていても使えます','VPC ピアリングを設定する｜IP の範囲が重なる VPC の間では、作成できません','Transit Gateway に、2 つの VPC を接続する｜範囲が重なるとルートを決められず、公開の範囲も広くなります','API を公開し、取引先の IP だけを許可する｜インターネットを通るため、プライベートの条件に合いません'),
  q('みなと商店の PrivateLink のサービスに、取引先のエンドポイントが「pendingAcceptance」のまま接続できません。取引先の設定は正しく、許可したアカウントに含まれます。どうすべきですか。','サービスの側で、接続のリクエストを承認する','承認が必要な設定では、提供する側が承認するまで使えません','取引先の VPC に、インターネットゲートウェイを付ける｜PrivateLink は、インターネットゲートウェイを使いません','2 つの VPC の間に、ピアリングを追加する｜PrivateLink には不要で、公開の範囲も広がります','API の TLS の証明書を、削除する｜接続の承認とは関係がなく、通信の保護も失います')])

D.case(7, '', wrong='NAT から AWS に接続', right='VPC エンドポイントで S3 に接続',
 when='プライベートサブネットの確認',
 need='プライベートサブネットから S3 と Secrets Manager を、閉じた経路で使いたい',
 prob='シークレットの取得も、NAT ゲートウェイから公開のエンドポイントに出ている',
 key='「インターネットを使わずに、AWS のサービスに接続」→ VPC エンドポイント',
 story='次は、AWS のサービスへの経路です。注文のサーバーはプライベートサブネットにありますが、NAT ゲートウェイからどのサイトにも接続できます。侵害のときも、この道でデータが送られました。',
 L=f('e ec2 注文のサーバー|出口は 1 つ 0,0; n nat NAT|どこへでも 1,0!; x internet 攻撃者の S3|データを送れる 2,0!', 'e>n! n>x!'),
 R=f('e ec2 注文のサーバー|出口なし 0,0; v endpoint エンドポイント|ポリシーで限定 1,0; s s3 自社の S3|組織の中だけ 2,0; k secrets Secrets Manager|閉じた経路 1,1', 'e>v v>s v>k'),
 mech=m('ゲートウェイ型とインターフェイス型の構成', 'a ec2 アプリ|同じ URL を使う 0,1; g endpoint ゲートウェイ型|S3・DynamoDB 2,0; i privatelink インターフェイス型|ほかのサービス 2,2; p iam ポリシー|相手と対象 4,0; d r53 プライベート DNS|VPC の IP に変換 4,2; b s3 バケットの側|経路を限定 4,1',
   'a>g:1 a>i:2 g>p:3 i>d:4 p>b', 'S3 には道を作る｜ゲートウェイ型は、ルートテーブルに追加します。料金はかかりません。','ほかには IP を作る｜インターフェイス型は、サブネットに IP を作ります。','条件を付ける｜エンドポイントポリシーで、自社のリソースだけに限定します。','名前を変えない｜プライベート DNS で、同じ URL のまま閉じた経路を使います。'),
 code=code('VPC','自社の S3 だけに接続できる','S3 の VPC エンドポイントのポリシー。自社の組織の人が、自社の組織のバケットを使う場合だけを許可します','json','''
{
  "Statement": [{
    "Effect": "Allow",
    "Principal": "*",
    "Action": "s3:*",
    "Resource": "*",
    "Condition": {"StringEquals": {
      "aws:PrincipalOrgID": "o-minato1234",
      "aws:ResourceOrgID": "o-minato1234"
    }}
  }]
}''', (8,'自社の組織のロールだけです。攻撃者のキーを持ち込んでも使えません。'), (9,'自社の組織のバケットだけです。攻撃者のバケットには送れません。')),
 table=t('2 種類の VPC エンドポイント', '比べる点｜ゲートウェイ型とインターフェイス型', '''対象｜ゲートウェイ型は S3 と DynamoDB、もう一方は多くのサービス
仕組み｜ゲートウェイ型はルート、インターフェイス型は IP と SG
本店からの利用｜ゲートウェイ型は不可、インターフェイス型は可
料金｜ゲートウェイ型は無料、インターフェイス型は時間と量
ポリシー｜どちらも付けられる（対応するサービスのみ）''', 2, 'AWS が管理するバケットを使う処理（Amazon Linux の更新、一部のサービスのエージェントなど）は、自社の組織だけのポリシーで止まることがあります。必要な AWS のバケットを調べ、許可に追加してから適用します。'),
 quiz=[q('みなと商店は、Direct Connect で接続した本店のサーバーから、インターネットを通らずに S3 を使います。最も適切な方法はどれですか。','S3 のインターフェイス VPC エンドポイントを使う','VPC の中の IP を持つため、Direct Connect の先のサーバーからも接続できます','S3 のゲートウェイ VPC エンドポイントを使う｜VPC のルートを使う仕組みで、VPC の外からは使えません','NAT ゲートウェイを追加する｜公開のエンドポイントに出る方法で、閉じた経路ではありません','S3 バケットを公開し、本店の IP を許可する｜インターネットを通り、バケットの公開も必要になります'),
  q('みなと商店は、S3 のエンドポイントポリシーを、自社の組織のバケットだけに変更しました。直後から、Amazon Linux の EC2 で更新のパッケージを取得できません。原因はどれですか。','AWS が管理する、更新用の S3 バケットが許可に含まれていない','更新の配布に使う AWS のバケットは、自社の組織に属していません','EC2 のロールに、AdministratorAccess がない｜エンドポイントポリシーの制限は、ロールの権限を増やしても変わりません','S3 のゲートウェイ型には、ポリシーを付けられない｜ゲートウェイ型にも付けられ、実際に効いています','更新のパッケージが、暗号化されていない｜取得の拒否はポリシーの条件が原因で、暗号化は関係がありません')])

D.case(8, '', wrong='全員に同じ VPN を渡す', right='Client VPN の承認ルールで制限する',
 when='外部の保守の担当者の追加',
 need='保守の担当者に、必要なサーバーだけを暗号化した経路で使わせたい',
 prob='VPN に入ると、保守の担当者も 14 個の VPC のすべてに届く',
 key='「端末から VPC の決めた範囲に、暗号化して接続」→ AWS Client VPN と承認ルール',
 story='在宅の社員は、業務の Web アプリを Verified Access で使っています。今度は、倉庫の機械の保守の担当者が、専用のソフトで制御サーバーに接続します。古い VPN では、すべての VPC に届いてしまいます。',
 L=f('m users 保守の担当者|1 つの VPN 0,0; v vpn 古い VPN|範囲の制限なし 1,0!; a tgw 14 個の VPC|すべて届く 2,0!', 'm>v! v>a!'),
 R=f('m users 保守の担当者|SAML と MFA 0,0; v cvpn Client VPN|承認ルール 1,0; s ec2 制御サーバー|1 つの範囲だけ 2,0; w users 在宅の社員|Verified Access 0,1', 'm>v v>s'),
 mech=m('Client VPN の認証・承認・SG の構成', 'c device 端末|OpenVPN の接続 0,0; a idc 認証|証明書か SAML 2,0; r cvpn 承認ルール|グループと範囲 4,0; n vpcsvc 接続先のサブネット|送信元を変換 4,2; g sg SG|サーバーを限定 2,2; l cloudwatch 接続ログ|人と時間 0,2',
   'c>a:1 a>r:2 r>n:3 n>g:4 g>l', '本人を確かめる｜証明書、Active Directory、SAML の IdP を使えます。','範囲を承認する｜グループごとに、接続できる IP の範囲を決めます。','サブネットに入る｜通信は、関連付けたサブネットから VPC に入ります。','サーバーで絞る｜Client VPN の SG だけを、制御サーバーで許可します。'),
 table=t('社外の端末から接続する方法', '使う物｜方法', '''業務の Web アプリ｜AWS Verified Access（VPN なし）
専用のソフト・多くのポート｜AWS Client VPN
EC2 の操作だけ｜Session Manager
拠点の全体｜Site-to-Site VPN か Direct Connect
決めた取引先のサービス｜AWS PrivateLink''', 1, 'Client VPN のスプリットトンネルを有効にすると、VPC への通信だけが VPN を通ります。無効なら、端末のすべての通信が VPN を通るため、出口の検査ができます。検査が必要か、通信の量を減らすかで選びます。'),
 quiz=[q('みなと商店は、保守の担当者に、端末の専用ソフトから 10.20.5.0/24 の制御サーバーだけを使わせます。UDP と多くのポートを使います。通信は暗号化します。どうすべきですか。','AWS Client VPN で、担当者のグループに 10.20.5.0/24 だけを承認する','さまざまな通信を暗号化でき、接続できる範囲もグループごとに限定できます','制御サーバーに、パブリック IP を付ける｜インターネットから直接届き、公開の範囲が広がります','Site-to-Site VPN を、担当者の自宅に設置する｜拠点の接続の方法で、個人の認証はできません','ALB で、制御サーバーを公開する｜HTTP の通信のためのサービスで、UDP の専用ソフトには使えません'),
  q('みなと商店の担当者は、Client VPN の接続には成功しますが、制御サーバーに届きません。ルートは設定済みで、サーバーの SG も許可しています。次に確認すべきことはどれですか。','担当者のグループに、対象の範囲への承認ルールがあるか','接続できても、承認ルールのない範囲への通信は拒否されます','端末の Wi-Fi の名前｜VPN の接続に成功しているため、影響しません','制御サーバーの、ストレージの暗号化｜保管中のデータの設定で、通信の到達には関係がありません','Client VPN のサーバー証明書の期限｜期限切れなら、接続の時点で失敗します')])

D.case(9, '', wrong='VPC の中は平文でよい', right='VPC の暗号化コントロールを使う',
 when='VPC の中の通信の監査',
 need='VPC の中の通信も、暗号化していることを証明したい',
 prob='EC2 の間の通信が暗号化されているか、誰も答えられない',
 key='「VPC の中の通信の暗号化を、監視して強制」→ Nitro の暗号化と VPC 暗号化コントロール',
 story='検査の 2 日目です。「VPC の中の、サーバーの間の通信は暗号化されていますか」と聞かれました。対応する EC2 なら自動で暗号化されますが、古い種類も混ざっていて、誰も証明できません。',
 L=f('a ec2 古い種類|t2・m4 0,0!; b ec2 決済サーバー|平文の通信 1,0!; q users 検査の担当者|証拠がない 2,0!', 'a>b! b>q!'),
 R=f('a ec2 対応する種類|自動で暗号化 0,0; b ec2 決済サーバー|自動で暗号化 1,0; q s3 フローログ|状態を記録 2,0; v vpcsvc 暗号化コントロール|平文を発見 1,1', 'a>b b>q v>b'),
 mech=m('EC2 間の暗号化を監視し、強制する流れ', 'm vpcsvc モニタモード|まず観察 0,0; l cloudwatch フローログ|encryption-status 2,0; f ec2 平文の相手|古い種類など 4,0; r asg 置き換え|対応する種類へ 4,2; e vpcsvc 強制モード|平文を防ぐ 2,2; c config 証拠|検査に提出 0,2',
   'm>l:1 l>f:2 f>r:3 r>e:4 e>c', '観察を始める｜モニタモードは、通信を止めずに状態を調べます。','状態を見る｜フローログで、Nitro、アプリ、両方、なしの区別が分かります。','置き換える｜暗号化できない種類を、対応する種類に変えます。','強制する｜準備ができたら強制モードにし、平文のリソースを防ぎます。'),
 table=t('ネットワークの層の暗号化', '場所｜自動で暗号化される条件', '''EC2 の間｜対応する種類どうし・同じリージョン・同じ VPC かピアリング
間に中継があるとき｜ロードバランサーなどがあると対象外
AZ やリージョンの間｜AWS の施設の外の回線は、物理層で暗号化
Direct Connect｜既定では暗号化なし。MACsec か VPN を追加
アプリの TLS｜どの経路でも使え、相手の確認もできる''', 0, 'Nitro の暗号化は、性能に影響しません。ただし、守るのはインスタンスの間の通信だけで、相手が誰かは確かめません。相手の確認や、途中の機器を通る通信には、アプリの TLS も使います。暗号化コントロールは対応していないリソースもあるため、先にモニタモードで確認します。'),
 quiz=[q('みなと商店は、VPC の中の通信に平文がないかを調べ、最後には平文の通信を防ぎます。動いているシステムへの影響を最小にします。どう進めるべきですか。','VPC 暗号化コントロールをモニタモードで始め、直してから強制モードにする','通信を止めずに平文の相手を見つけ、置き換えた後に強制できます','すべての EC2 を、一度に停止して作り直す｜お客様への影響が大きく、平文の相手も分からないままです','セキュリティグループを、すべて拒否にする｜必要な通信も止まり、暗号化の状態は分かりません','S3 の既定の暗号化を、有効にする｜保管中のデータの設定で、EC2 の間の通信は変わりません'),
  q('みなと商店の 2 台の EC2 は、Nitro の暗号化に対応した種類で、同じ VPC にあります。間に NLB を置きました。通信の暗号化について、正しい説明はどれですか。','NLB を通る通信は自動の暗号化の対象外になるため、TLS を使う','自動の暗号化は、間に中継の機器がない、直接の通信が対象です','NLB を置くと、KMS のキーで自動で暗号化される｜KMS は、ネットワークの通信を自動では暗号化しません','対応する種類なら、どの経路でも必ず暗号化される｜ロードバランサーや Transit Gateway などを通ると、対象外です','NLB を置くと、通信はインターネットを通る｜内部の NLB なら、VPC の中だけを通ります')])

D.case(10, '', wrong='クラスターの中は信頼する', right='EKS の Pod 間を mTLS にする',
 when='注文のマイクロサービスの確認',
 need='EKS の Pod の間の通信を暗号化し、相手も確かめたい',
 prob='侵害された 1 つの Pod から、ほかのサービスの平文の通信が見えた',
 key='「EKS のサービスの間を、証明書で相互に認証して暗号化」→ mTLS（サービスメッシュなど）',
 story='注文のシステムは、EKS の 9 個のサービスに分かれています。演習で 1 つの Pod を侵害されたと仮定すると、ほかのサービスになりすまして、支払いの API を呼び出せました。',
 L=f('p eks 侵害された Pod|なりすまし 0,0!; s eks 支払いの Pod|HTTP で受ける 1,0!; d rds 支払いの記録|書き換え 2,0!', 'p>s! s>d!'),
 R=f('p eks 注文の Pod|証明書あり 0,0; s eks 支払いの Pod|注文だけを許可 1,0; d rds 支払いの記録|正しい更新 2,0; c secrets AWS Private CA|短い証明書 1,1', 'p>s s>d c>s'),
 mech=m('cert-manager と AWS Private CA の構成', 'a secrets AWS Private CA|認証局 0,0; i eks cert-manager|証明書をリクエスト 2,0; o eks 注文の Pod|プロキシが暗号化 4,0; y eks 支払いの Pod|プロキシが検証 4,2; r iam 認可のルール|注文だけを許可 2,2; n nacl ネットワークポリシー|通信も限定 0,2',
   'a>i:1 i>o:2 o>y:3 y>r:4 r>n', '認証局を用意する｜キーを HSM で守る、AWS Private CA を使います。','自動で配る｜Pod ごとに短い期限の証明書を作り、自動で交換します。','相互に確かめる｜Pod の横のプロキシが、mTLS で暗号化と確認を行います。','相手で許可する｜サービスの名前で、呼び出してよい相手を決めます。'),
 code=code('Amazon EKS','平文の通信を受け付けない設定','サービスメッシュ（Istio）で、支払いの名前空間に mTLS を必須にし、注文のサービスだけを許可します','yaml','''
apiVersion: security.istio.io/v1
kind: PeerAuthentication
metadata: {name: default, namespace: pay}
spec:
  mtls: {mode: STRICT}
---
apiVersion: security.istio.io/v1
kind: AuthorizationPolicy
metadata: {name: only-order, namespace: pay}
spec:
  rules:
  - from:
    - source: {principals:
        ["cluster.local/ns/shop/sa/order"]}''', (5,'STRICT は、mTLS ではない通信を拒否します。移行の間は PERMISSIVE で両方を受け付けます。'), (14,'注文のサービスアカウントの証明書を持つ Pod だけを許可します。')),
 table=t('コンテナの通信の保護', '目的｜方法', '''Pod の間の暗号化と相互の認証｜サービスメッシュの mTLS
証明書の発行と交換｜cert-manager と AWS Private CA
ノードの間の自動の暗号化｜対応する Nitro のインスタンス
ECS のサービスの間の TLS｜ECS Service Connect
Pod の通信の相手の限定｜ネットワークポリシー・Pod の SG''', 0, 'ノードの間の自動の暗号化は、同じノードの Pod の間や、相手の確認には使えません。AWS App Mesh は 2026-09-30 にサポートが終了したため、新しい設計では選びません。ECS では Service Connect、EKS では Istio などや VPC Lattice を使います。'),
 quiz=[q('みなと商店の EKS では、サービスの間の通信を暗号化し、相互の身元も証明書で確認します。アプリのコードは変更しません。どうすべきですか。','サービスメッシュで mTLS を必須にし、証明書を自動で交換する','Pod の横のプロキシなどが処理するため、アプリを変えずに暗号化と確認ができます','対応する Nitro のインスタンスだけを使う｜ノードの間は暗号化されますが、サービスの身元は確認しません','EKS の Secret を、KMS で暗号化する｜保存する Secret の保護で、Pod の間の通信は変わりません','Pod の数を、2 倍に増やす｜処理の量への対応で、暗号化や確認はできません'),
  q('みなと商店は、EKS の mTLS を STRICT に変更しました。直後から、クラスターの外の古いバッチだけが、支払いのサービスに接続できません。最も適切な対応はどれですか。','バッチに証明書を配るか、mTLS に対応した入口を通すように変更する','STRICT は平文を拒否するため、バッチも mTLS に対応する必要があります','支払いのサービスの認証を、すべて無効にする｜ほかのサービスの保護も失い、最初の問題に戻ります','EKS のノードを、再起動する｜設定どおりの動作なので、再起動しても変わりません','バッチの IAM ロールに、管理者の権限を付ける｜通信の暗号化の問題で、IAM の権限では解決しません')])

D.case(11, '', wrong='処理が終われば消えるので平文', right='EMR のノード間の暗号化を設定する',
 when='売上の集計クラスターの確認',
 need='EMR のノードの間で送る、お客様のデータを暗号化したい',
 prob='集計の途中で、ノードの間をお客様の名前と住所が平文で流れている',
 key='「EMR のノードの間の通信を暗号化」→ セキュリティ設定の転送中の暗号化（PEM 証明書）',
 story='夜の売上の集計は EMR で行います。S3 のデータは暗号化していますが、集計の途中では、ノードの間で大量のデータを交換します。その通信に、お客様の住所が平文で含まれていました。',
 L=f('s s3 売上データ|暗号化済み 0,0; a glue EMR のノード|並べ替え 1,0; b glue 別のノード|平文で交換 2,0!', 's>a a>b!'),
 R=f('s s3 売上データ|TLS で読む 0,0; a glue EMR のノード|TLS で交換 1,0; b glue 別のノード|TLS で交換 2,0; c secrets PEM 証明書|S3 から取得 1,1', 's>a a>b c>a'),
 mech=m('EMR のセキュリティ設定で暗号化する範囲', 'p secrets 証明書|PEM の zip 0,0; g config セキュリティ設定|転送中と保管中 2,0; c glue 新しいクラスター|設定を指定 4,0; n glue ノードの間|Spark・Hadoop 4,2; d ebs ローカルディスク|KMS で暗号化 2,2; t cloudwatch 性能の確認|処理の時間 0,2',
   'p>g:1 g>c:2 c>n:3 n>d:4 d>t', '証明書を用意する｜ノードの間の TLS で使う証明書を、S3 に置きます。','設定を作る｜転送中と保管中の暗号化を、1 つの設定にまとめます。','作るときに指定する｜動いているクラスターには、後から付けられません。','保管も守る｜ノードのディスクの一時的なデータも暗号化します。'),
 code=code('Amazon EMR','EMR のセキュリティ設定','ノードの間の TLS と、S3 とローカルディスクの暗号化を有効にするセキュリティ設定','json','''
{"EncryptionConfiguration": {
  "EnableInTransitEncryption": true,
  "InTransitEncryptionConfiguration": {
    "TLSCertificateConfiguration": {
      "CertificateProviderType": "PEM",
      "S3Object": "s3://minato-cfg/certs.zip"}},
  "EnableAtRestEncryption": true,
  "AtRestEncryptionConfiguration": {
    "S3EncryptionConfiguration": {
      "EncryptionMode": "SSE-S3"},
    "LocalDiskEncryptionConfiguration": {
      "EncryptionKeyProviderType": "AwsKms",
      "AwsKmsKey": "alias/minato-emr"}}
}}''', (2,'ノードの間の通信の暗号化です。既定では無効です。'), (6,'プライベートキーと証明書の zip です。このバケットの読み取りは、EMR のロールだけにします。'), (13,'ディスクに一時的に書かれるデータを守る KMS のキーです。')),
 table=t('分析と検索のサービスのノード間の暗号化', 'サービス｜設定', '''Amazon EMR｜セキュリティ設定で、PEM の証明書を指定
Amazon OpenSearch Service｜ノード間の暗号化を有効にする
Amazon MSK｜ブローカーの間とクライアントの TLS
Amazon ElastiCache｜転送中の暗号化を有効にする
AWS Glue｜セキュリティ設定と、接続の SSL を使う''', 0, 'OpenSearch Service のノード間の暗号化は、有効にした後に無効へ戻せません。EMR のように、作成のときにしか指定できないサービスもあります。どちらも CloudFormation などのテンプレートに書き、最初から有効にします。'),
 quiz=[q('みなと商店の動いている EMR クラスターで、ノードの間の通信が暗号化されていません。暗号化を有効にするには、どうすべきですか。','転送中の暗号化を有効にしたセキュリティ設定を作り、新しいクラスターで指定する','セキュリティ設定は、クラスターを作るときに指定する必要があります','動いているクラスターの、S3 バケットの暗号化を変える｜S3 に保管するデータの設定で、ノードの間の通信は変わりません','セキュリティグループで、ノードの間の通信を拒否する｜集計の処理が、動かなくなります','EMR のロールに、kms:Decrypt を追加する｜キーを使う権限で、通信の暗号化は有効になりません'),
  q('みなと商店の OpenSearch Service のドメインは、保管中の暗号化と HTTPS を有効にしています。監査で「データノードの間の通信が平文」と指摘されました。何を有効にすべきですか。','ノード間の暗号化（node-to-node encryption）','クラスターの中の、ノードの間の通信を TLS で暗号化します','きめ細かなアクセスコントロール｜利用者ごとの権限の機能で、ノードの間の通信は暗号化しません','自動スナップショット｜バックアップの機能で、通信の暗号化とは別です','マルチ AZ の配置｜可用性の機能で、通信の暗号化は変わりません')])

D.case(12, '', wrong='学習データの暗号化だけ', right='SageMaker のノード間を暗号化する',
 when='需要予測のモデルの学習',
 need='複数台での学習中も、モデルの情報を暗号化したい',
 prob='4 台で学習中に、モデルの重みが平文でやり取りされている',
 key='「SageMaker AI の分散学習で、コンテナの間の通信を暗号化」→ コンテナ間のトラフィックの暗号化',
 story='最後は、需要を予測するモデルの学習です。データとモデルの保存は KMS で暗号化しています。しかし、4 台で学習している間、台の間でモデルの重みを何度も交換する通信は平文でした。',
 L=f('d s3 学習データ|KMS で暗号化 0,0; a sagemaker 1 台目|学習中 1,0; b sagemaker 2〜4 台目|平文で交換 2,0!', 'd>a a>b!'),
 R=f('d s3 学習データ|エンドポイント経由 0,0; a sagemaker 1 台目|学習中 1,0; b sagemaker 2〜4 台目|暗号化で交換 2,0; g sg SG|自分だけを許可 1,1', 'd>a a>b g>a'),
 mech=m('SageMaker AI の学習ジョブの保護', 'v vpcsvc VPC の設定|自分のサブネット 0,0; g sg SG|UDP 500・ESP 2,0; e sagemaker 通信の暗号化|コンテナの間 4,0; i shield ネットワーク分離|外への通信なし 4,2; k kms 保管の暗号化|ディスクとモデル 2,2; p orgs 条件キー|必須にする 0,2',
   'v>g:1 g>e:2 e>i:3 i>k:4 k>p', 'VPC で動かす｜自分のサブネットと SG を、ジョブに指定します。','必要な通信を許可する｜SG で、自分自身からの UDP 500 と ESP を許可します。','暗号化を有効にする｜分散学習の、コンテナの間の通信を暗号化します。','外への通信を止める｜ネットワーク分離で、コンテナの外への通信を防ぎます。'),
 code=code('SageMaker AI','暗号化しない学習を拒否する','コンテナの間の暗号化と、VPC の指定がない学習ジョブの作成を拒否する IAM ポリシーの記述','json','''
[{
  "Effect": "Deny",
  "Action": "sagemaker:CreateTrainingJob",
  "Resource": "*",
  "Condition": {"Bool": {
"sagemaker:InterContainerTrafficEncryption":
      "false"}}
}, {
  "Effect": "Deny",
  "Action": "sagemaker:CreateTrainingJob",
  "Resource": "*",
  "Condition": {"Null": {
    "sagemaker:VpcSubnets": "true"}}
}]''', (6,'ジョブの設定 EnableInterContainerTrafficEncryption の値を確かめる条件キーです。'), (13,'VPC のサブネットを指定していないジョブに一致します。')),
 table=t('機械学習のデータの保護', '段階｜設定', '''学習データの読み取り｜S3 の VPC エンドポイントと TLS
複数台の間の通信｜コンテナ間のトラフィックの暗号化
学習中のディスク｜VolumeKmsKeyId で KMS のキーを指定
できたモデル｜OutputDataConfig の KmsKeyId
外への送信の防止｜ネットワーク分離''', 1, 'コンテナの間の暗号化は、1 台だけの学習には影響しません。複数台の深層学習では、学習の時間と料金が増えることがあります。扱うデータの重要さで決め、必要なジョブでは IAM の条件で必須にします。'),
 quiz=[q('みなと商店は、SageMaker AI で 4 台の分散学習を行います。学習中の台の間の通信も、暗号化が必要です。VPC は指定済みです。どうすべきですか。','EnableInterContainerTrafficEncryption を True にし、SG で自分自身からの UDP 500 と ESP を許可する','コンテナの間の通信が暗号化され、必要なプロトコルも通るようになります','VolumeKmsKeyId に、KMS のキーを指定する｜学習に使うディスクの暗号化で、台の間の通信は変わりません','学習データの S3 バケットで、SSE-KMS を有効にする｜保管中のデータの暗号化で、学習中の通信は対象外です','ノートブックのインターネット接続を、無効にする｜外への通信の設定で、学習の台の間は暗号化しません'),
  q('みなと商店は、分散学習でコンテナの間の暗号化を有効にしました。ジョブは始まりますが、台の間の通信に失敗します。暗号化を無効にすると成功します。最も可能性の高い原因はどれですか。','SG が、自分自身からの UDP 500 と ESP（50）を許可していない','暗号化した通信に必要なプロトコルが、止められています','学習データが、KMS で暗号化されている｜データの読み取りの問題なら、暗号化を無効にしても失敗します','学習の台数が、偶数になっている｜台数が偶数か奇数かは、暗号化に影響しません','モデルの出力先が、別のバケットにある｜出力は学習の最後の処理で、台の間の通信とは別です')])

G_ = 'https://docs.aws.amazon.com/'
D.src = [('SCS-C03 試験ガイド', GUIDE)] + [(a, G_ + b) for a, b in [
 ('ALB のセキュリティポリシー','elasticloadbalancing/latest/application/describe-ssl-policies.html'),
 ('S3 のセキュリティのベストプラクティス','AmazonS3/latest/userguide/security-best-practices.html'),
 ('EKS のネットワークセキュリティ','eks/latest/best-practices/network-security.html'),
 ('EMR のセキュリティ設定','emr/latest/ManagementGuide/emr-create-security-configuration.html'),
 ('SageMaker AI の学習中の通信の保護','sagemaker/latest/dg/train-encrypt.html'),
 ('Nitro System の構成','whitepapers/latest/security-design-of-aws-nitro-system/the-components-of-the-nitro-system.html'),
 ('ALB のリスナーの安全な設定','elasticloadbalancing/latest/application/secure-listener-settings.html'),
]]
D.checked = '2026-12-22'
D.h1 = ('TLS・VPN・エンドポイントで、', '転送中のデータを保護する')
D.lead = 'ELB セキュリティポリシー・TLS の強制・mTLS・AWS PrivateLink・VPC エンドポイント・AWS Client VPN・VPC 暗号化コントロール・Amazon EKS・Amazon EMR・SageMaker AI'
D.zones = [('接続する側', 0, 0, 1, 2), ('入口と経路', 2, 0, 3, 2), ('処理とデータ', 4, 0, 5, 2)]
D.arch = [
 A('cu','users','お客様',0,0,[],'',''), A('pt','onprem','取引先',0,1,[5],'API キーだけ','mTLS'),
 A('mt','device','保守の担当者',0,2,[8],'全 VPC に届く','承認ルール'), A('pv','vpcsvc','取引先の VPC',1,1,[6],'ピアリング','PrivateLink'),
 A('lb','alb','入口',2,0,[1],'TLS 1.0 も可','TLS 1.2 以上'), A('pl','nlb','決済の入口',3,0,[4],'途中で復号','そのまま通す'),
 A('ga','apigw','API',2,1,[],'',''), A('ve','endpoint','AWS への経路',2,2,[7],'NAT から','エンドポイント'),
 A('vc','vpcsvc','VPC の中',3,2,[9],'平文も混在','暗号化を確認'),
 A('ek','eks','注文サービス',4,0,[10],'HTTP','mTLS'), A('db','aurora','データベース',5,0,[3],'31 が平文','TLS を必須'),
 A('em','glue','EMR',4,1,[11],'平文で交換','TLS で交換'), A('s3','s3','写真',4,2,[2],'HTTP も可','HTTP を拒否'), A('sm','sagemaker','学習',5,2,[12],'平文で交換','暗号化で交換')]
D.links = [('cu','lb'),('lb','pl'),('pl','ek'),('ek','db'),('pt','pv'),('pv','ga'),('ga','em'),('mt','ve'),('ve','vc'),('vc','s3'),('s3','sm')]
D.now_title = '暗号化が ALB までで終わっている'
D.now_note = 'タスク5.1の始まりです。左はお客様、取引先、保守の担当者、中央は入口と経路、右は処理とデータです。HTTPS は使っていますが、古い方法も受け付け、その先の通信には平文が残っています。番号は、この問題を扱うケースの番号です。'
D.goal_title = 'すべての経路で暗号化を必須にする'
D.goal_note = 'タスク5.1の完成図です。入口は TLS 1.2 以上だけを受け付け、S3 とデータベースは暗号化していない接続を拒否します。取引先は証明書で確認し、別の VPC には PrivateLink で 1 つのサービスだけを提供します。AWS のサービスへは VPC エンドポイントを使います。Pod、EMR のノード、学習の台の間も暗号化します。'
D.end_note = 'タスク5.1では、転送中のデータの保護を学びました。暗号化は、接続する側に任せず、受ける側で必須にします。ELB のセキュリティポリシー、バケットポリシー、データベースのパラメータを使います。経路は、PrivateLink、VPC エンドポイント、Client VPN で必要な範囲だけに閉じます。リソースの間は、Nitro、mTLS、EMR と SageMaker AI の設定で暗号化します。'
D.svcs = [('alb','Elastic Load Balancing','受け付ける TLS のバージョンを決める'),('acm','AWS Certificate Manager','証明書を発行し、自動で更新する'),('s3','Amazon S3','HTTP のリクエストをポリシーで拒否する'),('aurora','Amazon Aurora','パラメータで TLS を必須にする'),('apigw','Amazon API Gateway','mTLS で取引先を確認する'),('privatelink','AWS PrivateLink','1 つのサービスだけを閉じた経路で提供する'),
 ('endpoint','VPC エンドポイント','AWS のサービスに閉じた経路で接続する'),('cvpn','AWS Client VPN','端末から決めた範囲に接続する'),('ec2','Amazon EC2','対応する種類の間を自動で暗号化する'),('eks','Amazon EKS','Pod の間を mTLS で保護する'),('glue','Amazon EMR','ノードの間を TLS で暗号化する'),('sagemaker','Amazon SageMaker AI','学習中の通信を暗号化する')]
D.closing = [('暗号化を必須にする','TLS のバージョン・SecureTransport・force_ssl'),('経路を閉じる','PrivateLink・エンドポイント・VPN'),('中の通信も守る','Nitro・mTLS・EMR・SageMaker AI')]
D.next = 'タスク 5.2 保管中のデータの保護'
D.terms = {}
