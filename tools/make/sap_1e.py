# -*- coding: utf-8 -*-
"""SAP-C03 分野1 その5（タスク 1.4：ネットワークアーキテクチャ）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-1e', task='1.4', title='ネットワークの設計', part_title='分野1 その5', task_ja='ネットワークアーキテクチャを設計する',
 hero=('40 の VPC を、', '分けたままつなぐ'), hero_sub='Transit Gateway・PrivateLink・IPAM・Network Firewall・WAF・Firewall Manager・IPv6・Global Accelerator',
 intro='みなと商店グループの VPC は、アカウントごとに増えて 40 になりました。つなぎ方も IP アドレスの割り当ても部門ごとに違い、どこからどこへ通信できるかを、だれも説明できません。このデッキでは、つなぎ方をそろえる、通信を検査する、世界中の利用者を受ける、の 3 つを扱います。',
 how_title='ネットワークは、|接続・検査・入口|の順に決める',
 how=[('1. 接続とアドレス', 'blue', 'vpcsvc:VPC|40 個 -> tgw:Transit Gateway|経路を分ける', ['多数の VPC は Transit Gateway、1 つのサービスの公開は PrivateLink です。', 'IP アドレスは IPAM で割り当て、重複を防ぎます。', 'アドレスが足りないときは、IPv6 を加えます。']),
      ('2. 検査と保護', 'purple', 'nfw:Network Firewall|VPC の間 -> waf:AWS WAF|HTTP の内容', ['VPC の間と外への通信は、1 か所で検査します。', 'HTTP の攻撃は、WAF で止めます。', 'ルールは、Firewall Manager で全アカウントに適用します。']),
      ('3. 世界からの入口', 'green', 'r53:Route 53|名前で振り分け -> ga:Global Accelerator|固定 IP', ['DNS の振り分けは、答えのキャッシュが残る間は変わりません。', '数秒での切り替えと固定 IP が要るなら、Global Accelerator です。', 'キャッシュできる内容は、CloudFront で配信します。'])],
 how_note='ネットワークの問題では、つなぐ範囲（VPC の全体か、1 つのサービスか）、CIDR の重複、検査が必要な通信の向き、プロトコル、切り替えの速さを読み取ります。',
 goal='分けたままつなぎ、1 か所で検査する', back='7 の間違いを直した構成',
 zones=[('入口', 'blue', 1, ['⑦ga:Global Accelerator|固定 IP と速い切り替え', '⑤waf:CloudFront ＋ WAF|攻撃をエッジで止める', '⑥igw:IPv6|デュアルスタック']),
        ('ネットワークアカウント', 'purple', 1, ['①tgw:Transit Gateway|経路テーブルで分ける', '④nfw:Network Firewall|全 VPC の通信を検査', '③vpcsvc:IPAM|重複のない割り当て']),
        ('業務アカウント', 'green', 1, ['ecs:本番の VPC|開発とは通信しない', '②privatelink:PrivateLink|会員 API だけを公開', 'ecs:開発の VPC|IPAM から取得'])],
 links=['b>d', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループのネットワークの完成図です。左から、入口、ネットワークアカウント、業務アカウントです。番号は、このあとのケースの番号と同じです。',
 closing=('つなぐ範囲を決め、', '検査を 1 か所にする'),
 rules=[('VPC の全体か、1 つのサービスか', '全体なら Transit Gateway、1 つなら PrivateLink'), ('検査はどの向きの通信か', '外から・外へ・VPC の間で、置く場所が変わる'), ('切り替えの速さを見る', 'DNS のキャッシュを待てないなら Global Accelerator')],
 next='次は「分野1 その6・データの設計」（タスク 1.5）',
 terms={'CIDR': 'IP アドレスの範囲の書き方。10.0.0.0/16 のように表す', 'アタッチメント': 'Transit Gateway に、VPC や VPN をつなぐ接続', 'エニーキャスト': '同じ IP アドレスを複数の場所から広告し、近い場所で受ける方式', 'デュアルスタック': 'IPv4 と IPv6 の両方を同時に使う構成'})
CASES = [
dict(skill='1.4.1', wrong='VPC を総当たりで接続', right='Transit Gateway に集める',
 need='40 の VPC と社内をつなぎ、本番と開発の間の通信は禁止したい',
 L=[('vpcsvc', '40 の VPC', ''), ('ci-split', 'ピアリング', '最大 780 本'), ('vpcsvc', '40 の VPC', '')], Lc=['経路の追加が終わらない', '社内の回線を共有できない'],
 R=[('vpcsvc', '40 の VPC', '接続は 1 本ずつ'), ('tgw', '① Transit Gateway', '経路を 2 つに分割'), ('onprem', '社内の回線', '全 VPC で共有')], Rc=['VPC の追加は 1 本', '本番と開発は通信できない'],
 prob='VPC を足すたびに 39 本のピアリングと経路を追加し、社内への通信もピアリングでは中継できない',
 key='「多数の VPC」「社内の回線を共有」「環境を分ける」→ Transit Gateway ＋ 複数のルートテーブル',
 kw=('多数の VPC と社内を 1 か所で接続', 'Transit Gateway', 'ピアリングは中継できない'),
 story='みなと商店グループでは、新しいアカウントができるたびに、必要な VPC とピアリングを作っていました。41 番目の VPC の追加に 3 日かかり、開発の VPC から本番のデータベースに届く経路が残っていることも分かりました。',
 fig=dict(title='ルートテーブルを分けて、|本番と開発|を分離する',
  groups=[('acct', '本番の VPC', 0, 0, 0, 0), ('acct2', '開発の VPC', 0, 2, 0, 2), ('sf', 'ネットワークアカウント', 1, 0, 3, 2)],
  nodes=dict(p=('vpcsvc', '本番 20 個', '10.0〜19', 0, 0), d=('vpcsvc', '開発 20 個', '10.20〜39', 0, 2), tp=('tgw', '本番の経路表', '社内・共有だけ', 1, 0), td=('tgw', '開発の経路表', '共有だけ', 1, 2), t=('tgw', 'Transit Gateway', '', 2, 1), s=('vpcsvc', '共有サービス', 'DNS・監視', 3, 0), dx=('dx', 'DX ゲートウェイ', '', 3, 2), o=('onprem', '本社', '', 4, 2)),
  edges=[('p', 'tp', 1, ''), ('d', 'td', None, ''), ('tp', 't', 2, ''), ('td', 't', None, ''), ('t', 's', 3, ''), ('t', 'dx', 4, ''), ('dx', 'o', None, '')],
  steps=['各 VPC は、Transit Gateway にアタッチメントを 1 本だけ作ります。Transit Gateway は AWS RAM で共有します。', '本番と開発のアタッチメントを、別々のルートテーブルに関連付けます。互いの経路を載せないため、通信できません。', '共有サービスの VPC への経路は、両方のテーブルに載せます。', '社内への回線は、本番だけが使えます。']),
 code=dict(title='|関連付けと伝播|で、届く相手を決める', sec='AWS Transit Gateway ・ CloudFormation', cap='本番の VPC を、本番のルートテーブルに関連付けるテンプレート', lang='yaml',
  src='''ProdAssociation:
  Type: AWS::EC2::TransitGatewayRouteTableAssociation
  Properties:
    TransitGatewayAttachmentId: !Ref ProdAttachment
    TransitGatewayRouteTableId: !Ref ProdRoutes
SharedToProd:
  Type: AWS::EC2::TransitGatewayRouteTablePropagation
  Properties:
    TransitGatewayAttachmentId: !Ref SharedAttachment
    TransitGatewayRouteTableId: !Ref ProdRoutes
# 開発のアタッチメントは、ProdRoutes に伝播させない''', marks=[(2, 'Association', '本番の VPC から出た通信が、どの表を見るかを決めます。1 つだけ選べます。'), (7, 'Propagation', '共有の VPC の経路を、本番の表に自動で載せます。'), (11, '伝播させない', '経路が無いので、本番から開発へは届きません。')]),
 table=dict(title='VPC のつなぎ方は、|数と範囲|で選ぶ', cols=['方法', '特徴', '向く場面'], rows=[('Transit Gateway', '中継できる。経路で分離できる。転送量に料金', '多数の VPC、社内の回線の共有'), ('VPC ピアリング', '中継できない。時間の料金なし', '少数の VPC で、転送量が多い'), ('AWS PrivateLink', '1 つのサービスだけを公開。CIDR の重複も可', '他社や他部門への公開'), ('AWS Cloud WAN', '複数リージョンの網を、ポリシーで管理', '世界中の拠点と VPC をつなぐ'), ('共有 VPC（AWS RAM）', '1 つの VPC のサブネットを、複数のアカウントで使う', 'VPC の数を減らしたい')], hi=0),
 quiz=[('35 の VPC（35 アカウント）と社内を接続する。本番と検証は互いに通信できず、どちらも共有サービスの VPC を使う。管理の手間が最も少ない構成はどれか。',
  [('共有した Transit Gateway に全 VPC を接続し、本番と検証でルートテーブルを分ける', '経路の有無で分離でき、VPC の追加は 1 本の接続で済みます。'), ('VPC ピアリングで、必要な組み合わせだけを接続する', '接続と経路の管理が増え、社内への中継もできません。'), ('全 VPC を Transit Gateway の既定のルートテーブルに接続し、セキュリティグループで分ける', '経路がつながったままで、設定の誤りが 1 つでもあると通信できてしまいます。'), ('35 の VPC のそれぞれに、社内への VPN を張る', 'VPN の数が増え、VPC の間の通信も別に必要です。')]),
  ('Transit Gateway に新しい VPC を接続し、ルートテーブルに関連付けた。社内から VPC への通信が届くが、VPC から社内への通信が届かない。最初に確認するものはどれか。',
  [('VPC のサブネットのルートテーブルに、社内の CIDR を Transit Gateway へ送る経路があるか', 'Transit Gateway の経路とは別に、VPC 側のサブネットにも経路が必要です。'), ('Transit Gateway の MTU が 1500 か', '届かない原因として、経路の確認が先です。'), ('VPC の DNS ホスト名が有効か', '名前解決の設定で、IP での通信には影響しません。'), ('Transit Gateway の数が足りているか', '1 つの Transit Gateway に、多数の VPC を接続できます。')])]),

dict(skill='1.4.1', wrong='1 つの API のために VPC を接続', right='PrivateLink で公開する',
 need='CIDR が重複する取引先の VPC に、会員 API だけを、インターネットを通さず公開したい',
 L=[('vpcsvc', '取引先の VPC', '10.0.0.0/16'), ('tgw', 'ネットワーク接続', 'CIDR が重複'), ('ecs', '会員 API', '10.0.0.0/16')], Lc=['重複していて接続できない', '他のサーバーにも届く'],
 R=[('vpcsvc', '取引先の VPC', '自分の IP で接続'), ('privatelink', '② PrivateLink', '一方向だけ'), ('ecs', '会員 API', '')], Rc=['CIDR の重複は無関係', '届くのは API だけ'],
 prob='取引先の VPC と CIDR が重複していて接続できず、つなげば API 以外のサーバーにも届いてしまう',
 key='「CIDR の重複」「1 つのサービスだけ」「一方向」→ AWS PrivateLink',
 kw=('CIDR が重複する相手に 1 つのサービスを公開', 'AWS PrivateLink', '利用する側から一方向'),
 story='グループの中の VPC は、Transit Gateway でまとまりました。次に、ポイントを連携する取引先 12 社へ、会員 API を公開します。取引先も AWS を使っていますが、そのうち 5 社の CIDR が、みなと商店と重複していました。',
 fig=dict(title='利用する側の VPC に、|API の入口|を作る',
  groups=[('acct2', '取引先のアカウント（10.0.0.0/16）', 0, 0, 1, 2), ('acct', '会員アカウント（10.0.0.0/16）', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '取引先のアプリ', '', 0, 1), e=('privatelink', 'エンドポイント', '取引先の IP', 1, 1), r=('r53', 'プライベート DNS', 'api.minato.example', 1, 0), s=('privatelink', 'PrivateLink', 'AWS の網の中', 2, 1), n=('nlb', 'NLB', 'エンドポイントサービス', 3, 1), t=('ecs', '会員 API', '', 4, 1), p=('ci-check', '接続の承認', '許可した相手だけ', 3, 2)),
  edges=[('a', 'r', 1, ''), ('r', 'e', None, ''), ('a', 'e', 2, ''), ('e', 's', None, ''), ('s', 'n', 3, ''), ('n', 't', None, ''), ('p', 'n', 4, '')],
  steps=['取引先のアプリは、いつもの名前で会員 API を呼びます。', '名前は、取引先の VPC の中にあるエンドポイントの IP に解決されます。', '通信は AWS のネットワークの中を通り、会員 API の NLB に届きます。会員側から取引先へは接続できません。', '許可したアカウントからの接続だけを承認します。']),
 code=dict(title='|承認が必要な|サービスとして公開する', sec='AWS PrivateLink ・ CloudFormation', cap='会員 API の NLB を、エンドポイントサービスとして公開するテンプレート', lang='yaml',
  src='''MemberService:
  Type: AWS::EC2::VPCEndpointService
  Properties:
    NetworkLoadBalancerArns: [ !Ref MemberNlb ]
    AcceptanceRequired: true
MemberPermissions:
  Type: AWS::EC2::VPCEndpointServicePermissions
  Properties:
    ServiceId: !Ref MemberService
    AllowedPrincipals:
      - arn:aws:iam::444455556666:root
      - arn:aws:iam::777788889999:root''', marks=[(4, 'MemberNlb', '公開する入口です。この NLB の先だけに届きます。'), (5, 'AcceptanceRequired', '接続の申し込みを、1 件ずつ承認します。'), (10, 'AllowedPrincipals', '申し込みできる取引先のアカウントです。')]),
 table=dict(title='VPC エンドポイントは、|宛先|で選ぶ', cols=['種類', '宛先', '特徴'], rows=[('インターフェイス', 'AWS のサービス、他のアカウントのサービス', 'VPC の IP を持つ。時間と転送量に料金。社内からも使える'), ('ゲートウェイ', 'S3・DynamoDB', 'ルートテーブルに追加。料金なし。社内からは使えない'), ('Gateway Load Balancer', '検査用の仮想アプライアンス', '通信を変えずに検査へ送る'), ('リソース', '他の VPC の DB や IP・ドメイン名', 'NLB を置かずに、1 つのリソースへ接続できる')], hi=0),
 quiz=[('SaaS の会社が、200 社の顧客の VPC に HTTPS のサービスを提供する。顧客の CIDR は重複し、インターネットは使えない。顧客のネットワークから SaaS のほかのサーバーに届いてはいけない。どうするか。',
  [('NLB の前にエンドポイントサービスを作り、PrivateLink で公開する', '顧客ごとの CIDR に関係なく、1 つのサービスだけを公開できます。'), ('顧客の VPC と、Transit Gateway で接続する', 'CIDR が重複すると経路を決められず、範囲も広くなります。'), ('顧客の VPC と、VPC ピアリングで接続する', 'CIDR が重複する VPC とはピアリングできません。'), ('ALB をインターネットに公開し、顧客の IP で制限する', 'インターネットを使わない要件に反します。')]),
  ('プライベートサブネットの EC2 から S3 に大量のデータを送っている。NAT ゲートウェイのデータ処理の料金が高い。変更を最小にして下げるには、どうするか。',
  [('S3 のゲートウェイエンドポイントを作り、ルートテーブルに関連付ける', 'S3 への通信が NAT を通らなくなり、エンドポイントの料金もかかりません。'), ('NAT ゲートウェイを、AZ ごとに増やす', 'データ処理の料金は、転送量に応じて続きます。'), ('EC2 をパブリックサブネットに移す', '費用は下がりますが、サーバーが外部に公開されます。'), ('S3 のインターフェイスエンドポイントを作る', 'NAT は通りませんが、エンドポイントの時間と転送量の料金がかかります。')])]),

dict(skill='1.4.2', wrong='CIDR を表計算で管理', right='IPAM で割り当てる',
 need='新しい VPC の CIDR を重複なく自動で割り当て、使用状況を組織全体で見たい',
 L=[('users', '各部門', ''), ('ci-doc', '表計算ファイル', '記入漏れ'), ('vpcsvc', 'VPC', 'CIDR が重複')], Lc=['接続できない VPC ができる', '空きが分からない'],
 R=[('users', '各部門', '大きさだけ指定'), ('vpcsvc', '③ IPAM', 'プールから割り当て'), ('vpcsvc', 'VPC', '重複なし')], Rc=['重複を自動で防ぐ', '使用率と違反を監視'],
 prob='CIDR の割り当てを表計算で管理し、記入漏れで 5 つの VPC が重複して、接続できなくなった',
 key='「組織の IP アドレスを管理」「重複を防ぐ」「自動で割り当て」→ Amazon VPC IPAM',
 kw=('組織全体の CIDR の割り当てと監視', 'VPC IPAM', 'プールを環境とリージョンで分ける'),
 story='取引先との CIDR の重複は PrivateLink で避けられました。しかし、グループの中でも重複が見つかりました。割り当ての表に記入せずに VPC を作った部門があり、Transit Gateway につなげない VPC が 5 つありました。',
 fig=dict(title='アドレスを、|階層のプール|から割り当てる',
  groups=[('sf', 'ネットワークアカウント（IPAM）', 0, 0, 2, 2), ('acct2', '業務アカウント', 3, 0, 4, 2)],
  nodes=dict(top=('vpcsvc', '最上位のプール', '10.0.0.0/8', 0, 1), t=('vpcsvc', '東京のプール', '10.0.0.0/10', 1, 0), o=('vpcsvc', '大阪のプール', '10.64.0.0/10', 1, 2), p=('vpcsvc', '本番のプール', '既定 /20', 2, 0), d=('vpcsvc', '開発のプール', '既定 /24', 2, 1), ram=('ram', 'AWS RAM', 'プールを共有', 3, 0), v=('vpcsvc', '新しい VPC', '自動で /20', 4, 0), scp=('orgs', 'SCP', 'IPAM の利用を必須に', 4, 2), cw=('cloudwatch', '使用率の監視', '重複・違反', 2, 2)),
  edges=[('top', 't', 1, ''), ('top', 'o', None, ''), ('t', 'p', 2, ''), ('t', 'd', None, ''), ('p', 'ram', None, ''), ('ram', 'v', 3, ''), ('scp', 'v', 4, '')],
  steps=['最上位のプールを、リージョンごとに分けます。リージョンごとに経路を 1 つにまとめられます。', 'さらに、本番と開発に分けます。プールごとに、割り当ててよい大きさを決めます。', '業務アカウントは、共有されたプールと大きさだけを指定して VPC を作ります。', 'SCP で、IPAM のプールを使わない VPC の作成を拒否します。']),
 code=dict(title='IPAM を使わない|VPC の作成を拒否|する', sec='AWS Organizations ・ SCP', cap='決められた IPAM のプールを指定しない CreateVpc を拒否する SCP', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [ {
  "Sid": "RequireIpamPool",
  "Effect": "Deny",
  "Action": ["ec2:CreateVpc", "ec2:AssociateVpcCidrBlock"],
  "Resource": "arn:aws:ec2:*:*:vpc/*",
  "Condition": { "StringNotEquals": {
    "ec2:Ipv4IpamPoolId": "ipam-pool-0123456789example"
  } }
} ] }''', marks=[(4, 'AssociateVpcCidrBlock', '後から CIDR を追加するときも、対象にします。'), (7, 'Ipv4IpamPoolId', '手で CIDR を書いた要求には、この値がないため、拒否されます。')]),
 table=dict(title='サブネットは、|届く範囲|で 3 段に分ける', cols=['サブネット', '置くもの', '経路'], rows=[('パブリック', 'ALB・NAT ゲートウェイ', 'インターネットゲートウェイ'), ('プライベート', 'アプリ', 'NAT ゲートウェイ、Transit Gateway、VPC エンドポイント'), ('データ', 'RDS・ElastiCache', 'VPC の中だけ。外への経路なし'), ('Transit Gateway 用', 'アタッチメント', '小さい /28 を AZ ごとに。アプリと分ける')], hi=1),
 quiz=[('100 アカウントで VPC を作る部門が、互いに重複しない CIDR を自動で受け取れるようにしたい。割り当ての状況も、組織で監視する。最も適切なものはどれか。',
  [('IPAM の管理を委任し、プールを AWS RAM で共有して、VPC の作成時に使わせる', '重複のない割り当てと、使用率や違反の監視を行えます。'), ('CIDR を DynamoDB に記録する Lambda 関数を作り、申請時に実行する', '仕組みを開発して保守する必要があり、直接の作成も防げません。'), ('AWS Config で、重複する VPC を検出する', '作成後の検出で、割り当ては行えません。'), ('全部門に、同じ CIDR の VPC を作らせる', '互いに接続できなくなります。')]),
  ('EKS の VPC（/20）で、Pod の IP が不足した。ノードの IP の範囲と、社内から届く経路は変えられない。最も適切な対応はどれか。',
  [('100.64.0.0/10 の範囲をセカンダリ CIDR として追加し、Pod をそのサブネットに置く', '社内に広告しない範囲を Pod に使うため、既存の経路と範囲を変えずに増やせます。'), ('VPC の CIDR を /16 に変更する', '作成済みの CIDR の大きさは変更できません。'), ('ノードの数を増やす', 'ノードも IP を使うため、不足が進みます。'), ('Pod を、NAT ゲートウェイのサブネットに置く', '用途の異なるサブネットで、範囲も小さく、解決になりません。')])]),

dict(skill='1.4.3', wrong='VPC ごとに検査を設定', right='1 か所に集めて検査する',
 need='VPC の間と、インターネットへ出る通信を、すべて同じルールで検査したい',
 L=[('vpcsvc', '40 の VPC', ''), ('sg', '各 VPC の設定', '部門ごとに違う'), ('internet', '外部', '')], Lc=['許可した宛先が不明', '検査の費用が 40 か所分'],
 R=[('vpcsvc', '40 の VPC', ''), ('nfw', '④ Network Firewall', 'TGW に接続'), ('nat', '共通の出口', '')], Rc=['ドメイン名で許可', '往復で同じ AZ を通る'],
 prob='業務の VPC から知らないドメインへの通信が見つかったが、出口が 40 か所あり、止められない',
 key='「VPC の間の検査」「ドメイン名で許可」「IPS」→ Network Firewall を集中配置',
 kw=('VPC の間と外への通信を検査', 'Network Firewall（集中型）', '他社製品なら Gateway LB'),
 story='IP アドレスの重複はなくなりました。監査で、開発の VPC から見覚えのない海外のドメインへ、毎晩データが送られていることが分かりました。セキュリティグループは IP とポートしか見ないため、宛先の名前では止められません。',
 fig=dict(title='すべての通信を、|検査のファイアウォール|に通す',
  groups=[('acct2', '業務アカウント', 0, 0, 0, 2), ('sf', 'ネットワークアカウント', 1, 0, 3, 2)],
  nodes=dict(a=('vpcsvc', '本番の VPC', '', 0, 0), b=('vpcsvc', '開発の VPC', '', 0, 2), t1=('tgw', '入口の経路表', '全部を検査へ', 1, 1), f=('nfw', 'Network Firewall', 'TGW に接続', 2, 1), t2=('tgw', '検査後の経路表', '宛先へ', 3, 1), n=('nat', 'NAT ゲートウェイ', '出口の VPC', 3, 0), i=('internet', '外部', '許可した名前だけ', 4, 0), l=('s3', '検査のログ', '', 2, 2)),
  edges=[('a', 't1', 1, ''), ('b', 't1', None, ''), ('t1', 'f', 2, ''), ('f', 't2', 3, ''), ('t2', 'n', 4, ''), ('n', 'i', None, ''), ('f', 'l', 5, '')],
  steps=['業務の VPC の通信は、既定の経路で Transit Gateway に入ります。', '入口のルートテーブルは、宛先に関係なく、すべてをファイアウォールへ送ります。', 'ファイアウォールが、ドメイン名・プロトコル・攻撃の特徴を調べます。許可した通信だけが戻ります。', '検査後のルートテーブルが、別の VPC か、共通の出口へ送ります。', '拒否と警告のログを、中央の S3 に残します。']),
 code=dict(title='許可した|ドメインだけ|に通信させる', sec='AWS Network Firewall ・ ルールグループ', cap='許可リストにあるドメインへの HTTPS だけを通すルール', lang='yaml',
  src='''EgressAllowList:
  Type: AWS::NetworkFirewall::RuleGroup
  Properties:
    RuleGroupName: egress-allow
    Type: STATEFUL
    Capacity: 100
    RuleGroup:
      RuleVariables:
        IPSets: { HOME_NET: { Definition: [10.0.0.0/8] } }
      RulesSource:
        RulesSourceList:
          TargetTypes: [TLS_SNI, HTTP_HOST]
          Targets:
            - .amazonaws.com
            - api.haiso.example
          GeneratedRulesType: ALLOWLIST''', marks=[(9, 'HOME_NET', '別の VPC から来る通信も、対象に含めます。書かないと、ファイアウォールの VPC の範囲だけになります。'), (12, 'TLS_SNI', '暗号化を解かずに、接続先の名前を調べます。'), (16, 'ALLOWLIST', 'リストに無い名前への通信を止めます。')]),
 table=dict(title='通信を守る部品は、|調べる内容|で選ぶ', cols=['部品', '調べる内容', '置く場所'], rows=[('セキュリティグループ', 'IP・ポート（ステートフル、許可だけ）', 'リソースごと'), ('ネットワーク ACL', 'IP・ポート（ステートレス、拒否も可）', 'サブネット'), ('Network Firewall', 'ドメイン名・プロトコル・攻撃の特徴', 'VPC の境界、Transit Gateway'), ('Gateway Load Balancer', '他社の検査用アプライアンスに渡す', '検査の VPC'), ('AWS WAF', 'HTTP の要求の内容', 'CloudFront・ALB・API Gateway')], hi=2),
 quiz=[('50 の VPC の、外への HTTPS 通信を、許可したドメインだけに制限する。暗号化は解かない。ルールとログは 1 か所で管理したい。どうするか。',
  [('Transit Gateway に接続した Network Firewall で、SNI の許可リストを使う', '全 VPC の通信を 1 か所に集め、接続先の名前で判定できます。'), ('各 VPC のセキュリティグループで、ドメイン名を許可する', 'セキュリティグループには、ドメイン名を書けません。'), ('各 VPC のネットワーク ACL で、宛先の IP を許可する', '宛先の IP は変わり、50 か所の管理も必要です。'), ('AWS WAF を、NAT ゲートウェイに関連付ける', 'WAF は、NAT ゲートウェイには関連付けられません。')]),
  ('検査用の VPC に、2 つの AZ のファイアウォールを自分で配置した。VPC の間の通信が、ときどき途中で切れる。行きと帰りで別の AZ を通っている。どうするか。',
  [('検査用 VPC のアタッチメントで、アプライアンスモードを有効にする', '同じ通信の行きと帰りが、同じ AZ のファイアウォールを通ります。'), ('ファイアウォールを 4 つの AZ に増やす', '別の AZ を通る可能性が高くなり、解決しません。'), ('セキュリティグループで、すべての通信を許可する', '通信の状態を持つのはファイアウォールで、原因が残ります。'), ('Transit Gateway を VPC ピアリングに変える', '検査用の VPC を経由する通信ができなくなります。')])]),

dict(skill='1.4.3', wrong='ALB を直接公開する', right='CloudFront と WAF で守る',
 need='全アカウントの公開サイトに同じ WAF のルールを適用し、ALB への直接の通信を防ぎたい',
 L=[('internet', '攻撃と利用者', ''), ('alb', 'ALB', 'WAF なし'), ('ecs', 'アプリ', '')], Lc=['ログインの総当たり', 'ルールの付け忘れ'],
 R=[('internet', '利用者', ''), ('waf', '⑤ CloudFront・WAF', 'エッジで検査'), ('alb', '内部の ALB', 'VPC オリジン')], Rc=['ALB は公開しない', '新しいサイトにも自動で適用'],
 prob='ログインの総当たりを受けた。WAF を付けていないサイトが 12 あり、ALB の直接のアドレスも公開されている',
 key='「HTTP の攻撃」→ WAF。「全アカウントに強制」→ Firewall Manager。「オリジンを隠す」→ VPC オリジン',
 kw=('WAF のルールを全アカウントに強制', 'AWS Firewall Manager', '組織と AWS Config が前提'),
 story='外へ出る通信は検査できるようになりました。次は、外から入る通信です。会員のログイン画面に、1 分間に 3 万回の試行がありました。WAF のあるサイトは守られましたが、付け忘れた 12 のサイトは、応答が止まりました。',
 fig=dict(title='エッジで検査し、|オリジンは公開しない|',
  groups=[('region2', 'エッジ', 1, 0, 2, 2), ('acct', '通販アカウント', 3, 0, 4, 2)],
  nodes=dict(u=('users', '利用者', '', 0, 1), c=('cloudfront', 'CloudFront', '', 1, 1), s=('shield', 'AWS Shield', 'DDoS への対応', 1, 0), w=('waf', 'AWS WAF', '共通のルール', 2, 1), v=('cloudfront', 'VPC オリジン', '', 3, 1), a=('alb', '内部の ALB', '公開 IP なし', 4, 1), f=('fwm', 'Firewall Manager', '全アカウントに適用', 2, 2), l=('s3', 'WAF のログ', '', 3, 2)),
  edges=[('u', 'c', 1, ''), ('s', 'c', None, ''), ('c', 'w', 2, ''), ('f', 'w', 3, ''), ('w', 'v', 4, ''), ('v', 'a', None, '')],
  steps=['利用者の通信は、最寄りのエッジに届きます。ネットワーク層の攻撃は、Shield が吸収します。', 'WAF が、総当たり、SQL インジェクション、ボットを判定します。', 'Firewall Manager のポリシーが、組織の全アカウントの配信に、同じルールを付けます。新しい配信も自動で対象になります。', '許可された要求だけが、VPC オリジンを通って内部の ALB に届きます。ALB には公開 IP がありません。']),
 code=dict(title='|ログインだけ|に、回数の制限を付ける', sec='AWS WAF ・ レートベースのルール', cap='同じ IP からのログインが 5 分に 100 回を超えたら止めるルール', lang='json',
  src='''{ "Name": "LoginRate", "Priority": 1,
  "Statement": { "RateBasedStatement": {
    "Limit": 100,
    "EvaluationWindowSec": 300,
    "AggregateKeyType": "IP",
    "ScopeDownStatement": { "ByteMatchStatement": {
      "FieldToMatch": { "UriPath": {} },
      "SearchString": "/login",
      "PositionalConstraint": "STARTS_WITH",
      "TextTransformations":
        [{ "Priority": 0, "Type": "NONE" }] } } } },
  "Action": { "Block": {} },
  "VisibilityConfig": { "MetricName": "LoginRate",
    "SampledRequestsEnabled": true,
    "CloudWatchMetricsEnabled": true } }''', marks=[(3, 'Limit', '評価の時間の中で許す、1 つの IP からの要求の数です。'), (6, 'ScopeDownStatement', '数える対象を、ログインのパスだけに絞ります。'), (12, 'Block', '最初は Count にして、正しい利用者が止まらないかを確かめます。')]),
 table=dict(title='Firewall Manager で、|まとめて適用|できるもの', cols=['対象', '適用できる内容'], rows=[('AWS WAF', 'CloudFront・ALB・API Gateway の共通のルール'), ('Shield Advanced', 'DDoS の保護を、対象のリソースに自動で追加'), ('セキュリティグループ', '共通のルールの配布と、使われていないルールの検出'), ('Network Firewall', '各 VPC、または集中型の配置'), ('DNS Firewall', '危険なドメインの問い合わせの拒否')], hi=0),
 quiz=[('AWS Organizations の 60 アカウントで、公開しているすべての ALB と CloudFront に、同じ WAF のルールを必ず適用する。新しく作られたリソースも自動で対象にしたい。どうするか。',
  [('AWS Firewall Manager の WAF ポリシーを、組織を対象に作り、自動修復を有効にする', '既存と新規の両方のリソースに、共通のルールが付きます。'), ('CloudFormation StackSets で、各アカウントに Web ACL を作る', 'Web ACL はできますが、新しいリソースへの関連付けは自動になりません。'), ('SCP で、WAF のない ALB の作成を拒否する', 'ALB の作成時に WAF の有無を判定する条件はなく、ルールも付きません。'), ('AWS Config で、WAF のない ALB を検出して、担当者に知らせる', '検出だけで、適用は手作業になります。')]),
  ('CloudFront の前に WAF を付けたが、攻撃者が ALB の DNS 名に直接送信している。CloudFront だけから通信を受けるようにしたい。最も安全な方法はどれか。',
  [('ALB を内部向けにし、CloudFront の VPC オリジンで接続する', 'ALB に公開 IP がなくなり、直接の通信が届きません。'), ('ALB の DNS 名を、推測しにくい名前に変える', '知られると、また直接送信できます。'), ('ALB のセキュリティグループで、利用者の国の IP だけを許可する', '同じ国の攻撃者は、直接送信できます。'), ('CloudFront のキャッシュの期間を長くする', 'ALB への直接の通信には影響しません。')])]),

dict(skill='1.4.4', wrong='IPv4 の追加で延命する', right='デュアルスタックにする',
 need='IPv4 のアドレス不足をなくし、IPv4 の利用者と取引先への影響は避けたい',
 L=[('eks', '受発注の Pod', '1 万個'), ('vpcsvc', 'IPv4 だけ', '残り 3%'), ('ci-warn', '起動できない', '')], Lc=['アドレスが足りない', 'パブリック IPv4 の料金'],
 R=[('users', 'IPv4・IPv6', '両方の利用者'), ('alb', '⑥ デュアルスタック', '両方で受ける'), ('eks', 'IPv6 の Pod', '不足しない')], Rc=['Pod は IPv6 で増やせる', '段階的に切り替え'],
 prob='IPv4 のアドレスが残り 3% になり、Pod を増やせない。パブリック IPv4 の料金も毎月増えている',
 key='「IP の枯渇」「IPv4 の利用者も残る」→ デュアルスタック。「外へ出るだけ」→ Egress-only IGW',
 kw=('IPv6 で外への通信だけを許可', 'Egress-only インターネットゲートウェイ', 'NAT ゲートウェイの代わり'),
 story='IPAM の画面で、受発注の VPC の空きが 3% と分かりました。Pod が 1 万個に増えたためです。一方で、取引先の半分は IPv4 しか使えません。すべてを一度に IPv6 に変えることはできません。',
 fig=dict(title='入口は両方で受け、|中を IPv6| にする',
  groups=[('vpc', '受発注の VPC（IPv4 ＋ IPv6 /56）', 1, 0, 4, 2)],
  nodes=dict(u6=('users', 'IPv6 の利用者', '', 0, 0), u4=('users', 'IPv4 の利用者', '', 0, 2), a=('alb', 'ALB', 'デュアルスタック', 1, 1), p=('eks', '受注の Pod', 'IPv6 だけ', 2, 1), d=('aurora', 'Aurora', 'デュアルスタック', 3, 1), e=('igw', 'Egress-only', 'IPv6 の外向き', 3, 0), n=('nat', 'NAT64', 'IPv4 の相手へ', 3, 2), x=('internet', '外部の API', '', 4, 0), y=('internet', 'IPv4 の取引先', '', 4, 2)),
  edges=[('u6', 'a', 1, ''), ('u4', 'a', None, ''), ('a', 'p', 2, ''), ('p', 'd', None, ''), ('p', 'e', 3, ''), ('e', 'x', None, ''), ('p', 'n', 4, ''), ('n', 'y', None, '')],
  steps=['ALB を、IPv4 と IPv6 の両方で受けるデュアルスタックにします。利用者の側の変更は要りません。', 'ALB から Pod へは IPv6 で通信します。Pod は IPv4 のアドレスを使いません。', 'IPv6 の相手へは、Egress-only インターネットゲートウェイから出ます。外からの接続は受けません。', 'IPv4 しかない相手へは、DNS64 と NAT ゲートウェイの NAT64 が、IPv6 を IPv4 に変換します。']),
 code=dict(title='IPv6 の|外向きだけ|を許可する', sec='Amazon VPC ・ CloudFormation', cap='受発注の VPC に IPv6 を加え、外への通信だけを許可するテンプレート', lang='yaml',
  src='''Ipv6Block:
  Type: AWS::EC2::VPCCidrBlock
  Properties: { VpcId: !Ref Vpc, AmazonProvidedIpv6CidrBlock: true }
EgressOnly:
  Type: AWS::EC2::EgressOnlyInternetGateway
  Properties: { VpcId: !Ref Vpc }
Ipv6Out:
  Type: AWS::EC2::Route
  Properties:
    RouteTableId: !Ref PrivateRoutes
    DestinationIpv6CidrBlock: ::/0
    EgressOnlyInternetGatewayId: !Ref EgressOnly
Nat64:
  Type: AWS::EC2::Route
  Properties:
    RouteTableId: !Ref PrivateRoutes
    DestinationIpv6CidrBlock: 64:ff9b::/96
    NatGatewayId: !Ref Nat''', marks=[(3, 'AmazonProvidedIpv6…', '既存の VPC に /56 を追加します。IPv4 の設定は変わりません。'), (12, 'EgressOnly…', 'IPv6 の戻りの通信だけを通し、外からの新しい接続は通しません。'), (17, '64:ff9b::/96', 'IPv4 の相手を表す IPv6 の範囲です。NAT ゲートウェイが変換します。')]),
 table=dict(title='IPv6 への移行は、|入口から順に|進める', cols=['段階', '行うこと', '確かめること'], rows=[('1. 入口', 'CloudFront・ALB をデュアルスタックにする', 'AAAA レコード、WAF の IPv6 のルール'), ('2. VPC', 'VPC とサブネットに IPv6 を追加する', 'セキュリティグループと NACL に IPv6 の規則'), ('3. アプリ', 'EKS・ECS を IPv6 で動かす', 'ログや許可リストの、アドレスの形式'), ('4. 外への通信', 'Egress-only、NAT64・DNS64', 'IPv4 しかない相手の一覧'), ('5. IPv4 の縮小', 'IPv6 だけのサブネットを増やす', '残る IPv4 の利用')], hi=0),
 quiz=[('プライベートサブネットの IPv6 のインスタンスから、外部の IPv6 の API を呼びたい。外から新しい接続を受けてはいけない。どうするか。',
  [('Egress-only インターネットゲートウェイを作り、::/0 の経路を追加する', '中から始めた通信と、その戻りだけを通します。'), ('インターネットゲートウェイに、::/0 の経路を追加する', 'IPv6 のアドレスは公開の範囲なので、外からの接続も届く経路になります。'), ('NAT ゲートウェイに、::/0 の経路を追加する', 'NAT ゲートウェイの IPv6 の変換は、IPv4 の相手との通信のためのものです。'), ('VPC ピアリングを作る', 'VPC の間の接続で、外部には出られません。')]),
  ('VPC に IPv6 を追加し、ALB をデュアルスタックにした。IPv4 の利用者は使えるが、IPv6 の利用者は接続できない。AAAA レコードはある。最初に確認するものはどれか。',
  [('ALB のセキュリティグループに、::/0 からの 443 を許可する規則があるか', 'IPv4 の 0.0.0.0/0 の規則は、IPv6 には適用されません。'), ('ALB の IPv4 アドレスの数', 'IPv6 の接続には関係しません。'), ('NAT ゲートウェイの帯域', '外から入る通信は、NAT ゲートウェイを通りません。'), ('ターゲットグループのプロトコルのバージョン', 'IPv4 の利用者が使えているため、ターゲットとの通信は成立しています。')])]),

dict(skill='1.4.5', wrong='DNS だけで切り替える', right='Global Accelerator を使う',
 need='リージョンの障害で 1 分以内に切り替え、店舗の端末には固定の IP を渡したい',
 L=[('users', '海外の店舗', 'DNS を長く保存'), ('r53', 'Route 53', 'TTL 60 秒'), ('alb', '東京と大阪', '')], Lc=['古い IP を使い続ける', '許可リストに IP を書けない'],
 R=[('users', '海外の店舗', '固定 IP 2 つ'), ('ga', '⑦ Global Accelerator', 'AWS の網を利用'), ('alb', '東京と大阪', '')], Rc=['IP を変えずに切り替え', '近いエッジから入る'],
 prob='東京の障害で DNS を大阪に変えたが、店舗の端末が古い IP を保存し続け、30 分つながらなかった',
 key='「固定 IP」「TCP・UDP」「DNS のキャッシュに左右されない」→ Global Accelerator',
 kw=('固定 IP で、リージョンをすばやく切り替え', 'AWS Global Accelerator', 'キャッシュできる内容は CloudFront'),
 story='最後の課題は、海外の店舗です。シンガポールとハワイの店舗が、東京の受発注サービスを使います。先月の障害では、DNS を大阪に切り替えましたが、端末が古い IP を使い続け、30 分間発注できませんでした。',
 fig=dict(title='固定 IP のまま、|正常なリージョン|へ送る',
  groups=[('region', '東京リージョン', 3, 0, 4, 0), ('region2', '大阪リージョン', 3, 2, 4, 2)],
  nodes=dict(u=('users', '海外の店舗', '同じ IP に接続', 0, 1), e=('ga', '近いエッジ', 'エニーキャスト', 1, 1), g=('ga', 'リスナー', 'TCP 443', 2, 1), a=('alb', 'ALB', '重み 100%', 3, 0), b=('alb', 'ALB', '障害時に受ける', 3, 2), x=('ecs', '受発注', '', 4, 0), y=('ecs', '受発注', '', 4, 2)),
  edges=[('u', 'e', 1, ''), ('e', 'g', 2, ''), ('g', 'a', 3, ''), ('g', 'b', 4, 'dash'), ('a', 'x', None, ''), ('b', 'y', None, '')],
  steps=['店舗の端末は、変わらない 2 つの IP アドレスに接続します。', '通信は最寄りのエッジに入り、そこから先は AWS のネットワークを通ります。', '通常は、東京の ALB に送ります。', '東京のヘルスチェックが失敗すると、大阪に送ります。端末の IP も DNS も変わりません。']),
 code=dict(title='|割合と正常性|で、送り先を決める', sec='AWS Global Accelerator ・ エンドポイントグループ', cap='東京のエンドポイントグループを作り、ヘルスチェックを設定するもの', lang='bash',
  src='''aws globalaccelerator create-endpoint-group \\
  --region us-west-2 \\
  --listener-arn "$LISTENER_ARN" \\
  --endpoint-group-region ap-northeast-1 \\
  --traffic-dial-percentage 100 \\
  --health-check-protocol HTTPS \\
  --health-check-path /health \\
  --health-check-interval-seconds 10 \\
  --threshold-count 3 \\
  --endpoint-configurations \\
    EndpointId="$TOKYO_ALB",Weight=128''', marks=[(2, 'us-west-2', '設定の API は、オレゴンリージョンで受け付けます。'), (5, 'traffic-dial', '更新のときに 0 にすると、このリージョンへの新しい通信を止められます。'), (8, 'interval', '10 秒ごとに 3 回続けて失敗すると、正常でないと判定します。')]),
 table=dict(title='世界の利用者の振り分けは、|要件の言葉|で選ぶ', cols=['要件', '選ぶもの'], rows=[('固定 IP・TCP や UDP・速い切り替え', 'Global Accelerator'), ('画像や動画など、キャッシュできる内容', 'CloudFront'), ('応答の速いリージョンへ', 'Route 53 レイテンシーに基づくルーティング'), ('国ごとに、決めたリージョンへ', 'Route 53 位置情報ルーティング'), ('距離で分け、境界を調整する', 'Route 53 地理的近接性ルーティング'), ('本番と予備を切り替える', 'Route 53 フェイルオーバールーティング')], hi=0),
 quiz=[('UDP を使うゲームのサーバーを 3 つのリージョンに置く。世界中の利用者を最も近い正常なリージョンに送り、固定の IP を提供したい。どうするか。',
  [('Global Accelerator を作り、各リージョンの NLB をエンドポイントにする', 'UDP に対応し、固定 IP と、数十秒での切り替えを提供します。'), ('CloudFront の配信を作り、各リージョンの NLB をオリジンにする', 'CloudFront は HTTP の配信で、UDP のゲームの通信は扱えません。'), ('Route 53 のレイテンシーに基づくルーティングを使う', '近いリージョンに送れますが、固定 IP を提供できません。'), ('3 つのリージョンの NLB の IP を、利用者に配る', '障害の判定と切り替えを、利用者の側で行うことになります。')]),
  ('EU の利用者のデータは、必ず EU のリージョンで処理する。DNS で振り分け、EU の障害のときも、ほかの地域には送らない。どのルーティングか。',
  [('位置情報ルーティングで、EU の記録を EU のリージョンだけに設定する', '利用者の場所で決まり、別の地域に送られません。'), ('レイテンシーに基づくルーティング', '応答の速さで決まるため、EU の外に送られることがあります。'), ('フェイルオーバールーティングで、米国を予備にする', '障害のときに、EU の外で処理されます。'), ('加重ルーティングで、EU を 90 にする', '10% が、ほかの地域に送られます。')])]),
]
SERVICES = [('tgw', 'AWS Transit Gateway', '多数の VPC と社内を 1 か所でつなぎ、経路で分ける'), ('privatelink', 'AWS PrivateLink', '1 つのサービスだけを、別の VPC に公開する'), ('vpcsvc', 'Amazon VPC IPAM', '組織の IP アドレスの割り当てと監視を行う'), ('nfw', 'AWS Network Firewall', 'ドメイン名や攻撃の特徴で、VPC の通信を検査する'), ('waf', 'AWS WAF', 'HTTP の要求の内容を調べ、攻撃とボットを止める'), ('fwm', 'AWS Firewall Manager', '組織の全アカウントに、保護のルールを適用する'), ('igw', 'Egress-only IGW', 'IPv6 の、外への通信だけを通す'), ('ga', 'AWS Global Accelerator', '固定 IP で受け、近くの正常なリージョンに送る'), ('r53', 'Amazon Route 53', '名前解決で、場所や応答の速さに合わせて振り分ける')]
SOURCES = [D + x for x in ('whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/transit-vpc-solution.html|複数 VPC のネットワークのホワイトペーパー', 'vpc/latest/tgw/how-transit-gateways-work.html|Transit Gateway のしくみ', 'vpc/latest/privatelink/what-is-privatelink.html|AWS PrivateLink の概要', 'vpc/latest/ipam/what-it-is-ipam.html|Amazon VPC IPAM の概要', 'vpc/latest/userguide/vpc-migrate-ipv6-add.html|VPC への IPv6 の追加', 'vpc/latest/userguide/nat-gateway-nat64-dns64.html|DNS64 と NAT64', 'whitepapers/latest/ipv6-on-aws/ipv6-adoption-strategies-and-mechanisms.html|IPv6 の採用の方法', 'waf/latest/developerguide/fms-chapter.html|AWS Firewall Manager', 'AmazonCloudFront/latest/DeveloperGuide/private-content-vpc-origins.html|CloudFront：VPC オリジン', 'global-accelerator/latest/dg/what-is-global-accelerator.html|Global Accelerator の概要', 'Route53/latest/DeveloperGuide/routing-policy.html|Route 53 のルーティングポリシー')] + ['https://aws.amazon.com/blogs/networking-and-content-delivery/choosing-the-right-inspection-architecture-for-aws-network-firewall/|Network Firewall の検査の構成の選び方']
