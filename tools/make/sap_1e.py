# -*- coding: utf-8 -*-
"""SAP-C03 分野1 その5（タスク 1.4：ネットワークアーキテクチャ）の原稿。"""
META = dict(id='sap-1e',
 task='1.4',
 title='ネットワークの設計',
 part_title='分野1 その5',
 task_ja='ネットワークアーキテクチャを設計する',
 hero=('40 の VPC を、', '分けたままつなぐ'),
 hero_sub='AWS Transit Gateway・AWS PrivateLink・VPC IPAM・AWS Network Firewall・AWS\xa0WAF・AWS Firewall Manager・IPv6・AWS\xa0Global\xa0Accelerator',
 intro='社内とつながった VPC は、40 のうち 8 つだけです。残りも含めた接続・検査・IP アドレス・リージョンの切り替えを、7 つのケースで設計します。',
 how_title='ネットワークは、|接続 → 検査 → リージョンの切り替え|の順に設計する',
 how=[('1. 接続と IP アドレス', 'blue', 'tgw:Transit Gateway|VPC と本社を接続 -> privatelink:PrivateLink|API だけを公開', ['多数の VPC は、Transit Gateway で接続します。', '1 つの API の公開は、PrivateLink です。', 'CIDR は IPAM で割り当て、不足は IPv6 で補います。']), ('2. 通信の検査', 'purple', 'nfw:Network Firewall|外部への通信 -> waf:AWS WAF|公開サイトへのアクセス', ['外部への通信は、1 か所に集約して検査します。', '公開サイトは、CloudFront と WAF で保護します。', 'WAF のルールは、全アカウントに自動で適用します。']), ('3. リージョンの切り替え', 'green', 'ga:Global Accelerator|固定の IP アドレス -> r53:Route 53|DNS での振り分け', ['固定の IP アドレスで、別のリージョンに切り替えます。', 'DNS での振り分けは、ルーティングポリシーで選びます。', 'キャッシュできる内容は、CloudFront で配信します。'])],
 goal='40 の VPC を接続し、外部への通信を一括で検査する構成',
 back='7 つの間違いを直した構成',
 closing=('VPC の接続と検査を集約し、', '環境ごとに経路を分離する'),
 rules=[('接続する範囲で、サービスを選ぶ', 'VPC 全体は Transit Gateway、API は PrivateLink'), ('通信の向きで、検査の場所を選ぶ', '外部へは Network Firewall、外部からは WAF'), ('DNS のキャッシュの影響を確かめる', '固定の IP アドレスは Global Accelerator')],
 next='次は「分野1 その6・データの設計」（タスク 1.5）',
 terms={'アタッチメント': 'Transit Gateway に、VPC・VPN・Direct Connect ゲートウェイなどを接続するためのリソース', '伝播': '接続した VPC の CIDR を、Transit Gateway ルートテーブルに自動で登録すること', '静的ルート': '宛先と転送先を、手動で登録する経路', 'ブラックホールルート': '一致した通信を破棄する、Transit Gateway ルートテーブルの静的ルート', 'アプライアンスモード': '同じ通信の行きと戻りを、同じ AZ のアタッチメントに送る、Transit Gateway の設定', 'VPC IPAM': 'Amazon VPC IP Address Manager。組織の IP アドレスの割り当てと使用状況を一元管理する機能', 'IPAM': 'VPC IPAM の略。組織の IP アドレスの割り当てと使用状況を一元管理する機能', 'Direct Connect ゲートウェイ': 'Direct Connect を、複数のリージョンの Transit Gateway や VPC につなぐリソース', 'プライベート VIF': 'Direct Connect で、VPC のプライベート IP アドレスに接続する仮想インターフェイス', 'パブリック VIF': 'Direct Connect で、AWS のサービスのパブリック IP アドレスに接続する仮想インターフェイス', 'エンドポイントサービス': 'PrivateLink で、NLB などを登録し、自社のサービスをほかの VPC に公開するためのリソース', 'VPC Lattice': 'Amazon VPC Lattice。VPC とアカウントをまたぐ、サービスの間の接続・認可・監視を行うサービス', 'Cloud WAN': 'AWS Cloud WAN。世界の拠点と VPC を接続するネットワークを、1 つのポリシーで管理するサービス', 'gRPC': 'HTTP/2 を使い、サービスの間で処理を呼び出す通信の方式', 'Gateway Load Balancer': '他社製のファイアウォールなどの仮想アプライアンスに、通信を分散するロードバランサー', 'DNS Firewall': 'VPC からの DNS のクエリを、ドメインのリストで制限する Route 53 Resolver の機能', 'SNI': 'TLS の接続を始めるときに、クライアントが送る接続先のドメイン名（Server Name Indication）', 'シグネチャ': '既知の攻撃や、通信の特徴を記述したパターン', 'ステートレス': '接続の状態を記録せず、行きと戻りの通信を、それぞれルールで判定する方式', 'ウェブ ACL': 'WAF のルールをまとめたリソース。CloudFront や ALB に関連付けて使う', 'VPC オリジン': 'プライベートサブネットの ALB・NLB・EC2 を、CloudFront のオリジンに指定する機能', 'オリジンアクセスコントロール': 'S3 バケットなどへのアクセスを、CloudFront だけに許可する設定（OAC）', '自動修復': 'Firewall Manager で、ポリシーに準拠していないリソースに、ルールを自動で適用する設定', '評価期間': 'WAF のレートベースのルールで、リクエストを数える時間の長さ。既定は 5 分', 'デュアルスタック': 'IPv4 と IPv6 の両方のアドレスを使う構成', 'Egress-Only インターネットゲートウェイ': 'VPC から外部への IPv6 の通信だけを許可し、外部から始まる接続を拒否するゲートウェイ', 'DNS64': 'IPv4 だけの相手の名前に、IPv6 アドレス（64:ff9b::/96）を合成して返す機能', 'NAT64': 'IPv6 の通信を IPv4 に変換し、IPv4 だけの相手に接続する NAT ゲートウェイの機能', 'AAAA レコード': 'ドメイン名を、IPv6 アドレスに対応させる DNS のレコード', 'エンドポイントグループ': 'Global Accelerator で、1 つのリージョンのエンドポイント（ALB など）をまとめる単位', 'トラフィックダイヤル': 'Global Accelerator で、リージョンごとに、受信する通信の割合を決める設定', 'レイテンシールーティング': '利用者からのレイテンシーが最も低いリージョンのレコードを返す、Route 53 のルーティング', '位置情報ルーティング': '利用者のいる国や大陸ごとに、返すレコードを決める Route 53 のルーティング', '地理的近接性ルーティング': '利用者とリソースの距離と、バイアスの値で、返すレコードを決める Route 53 のルーティング', '複数値回答ルーティング': '正常なレコードを、最大 8 つまで返す Route 53 のルーティング', 'ALB': 'Application Load Balancer。HTTP・HTTPS のリクエストを、複数のターゲットに分散するロードバランサー', 'NLB': 'Network Load Balancer。TCP・UDP などの接続を、複数のターゲットに分散するロードバランサー', 'API Gateway': 'Amazon API Gateway。API を作成・公開・保護・モニタリングするサービス', 'Network Firewall': 'AWS Network Firewall。VPC の間や外部との通信を、ドメイン名などで検査する、マネージド型のファイアウォール', 'CloudFormation': 'AWS CloudFormation。テンプレートに定義したリソースを、スタックとしてまとめて作成・管理するサービス', 'CloudFront': 'Amazon CloudFront。エッジロケーションからコンテンツを配信する CDN サービス', 'Direct Connect': 'オンプレミスと AWS を、専用のネットワーク接続でつなぐサービス', 'DNS': 'ドメイン名を、IP アドレスに変換する仕組み（Domain Name System）', 'DynamoDB': 'Amazon DynamoDB。サーバーレスの NoSQL データベース', 'Elastic IP': 'アカウントに割り当てる、静的なパブリック IPv4 アドレス。別のリソースに付け替えられる', 'ElastiCache': 'Amazon ElastiCache。マネージド型のインメモリキャッシュサービス', 'Global Accelerator': 'AWS Global Accelerator。固定の IP アドレスで受信し、AWS のネットワークで正常なリージョンに転送するサービス', 'IAM': 'AWS Identity and Access Management。AWS のリソースへのアクセスを、認証と認可で制御するサービス', 'ネットワーク ACL': 'サブネットの通信を、許可と拒否のルールで制御する機能。戻りの通信のルールも必要', 'NAT ゲートウェイ': 'プライベートサブネットのリソースから、外部への接続だけを可能にするマネージド型のサービス', 'PrivateLink': 'AWS PrivateLink。VPC のプライベート IP アドレスで、AWS やほかの会社のサービスに接続する機能', 'RDS': 'Amazon RDS。マネージド型のリレーショナルデータベースサービス', 'Route 53': 'Amazon Route 53。DNS の名前解決と、ヘルスチェック、ルーティングを行うサービス', 'S3': 'Amazon S3。データを、バケットの中のオブジェクトとして保存するオブジェクトストレージサービス', 'SaaS': 'Software as a Service。事業者が運用するソフトウェアを、ネットワーク経由で利用する形態', 'SCP': 'サービスコントロールポリシー。組織のアカウントのプリンシパルが使える権限の上限', 'Shield Advanced': 'AWS Shield Advanced。DDoS 攻撃の検出と緩和を強化し、専門チームの支援も含む有料のサービス', 'SNS': 'Amazon SNS。1 つのメッセージを、複数のサブスクライバーに配信するサービス', 'TCP': '接続を確立し、データの到達と順序を保証するプロトコル', 'UDP': '接続を確立せずに、データを送信するプロトコル。ゲームや音声通話などで使う', 'TLS': '通信を暗号化するプロトコル。HTTPS で使う', 'Transit Gateway': 'AWS Transit Gateway。複数の VPC とオンプレミスのネットワークを接続する、中央のハブになるサービス', 'VPC': 'Amazon VPC。AWS アカウント専用の、論理的に分離された仮想ネットワーク', 'VPC エンドポイント': 'インターネットを通さずに、VPC から AWS のサービスなどに接続するためのリソース', 'VPC ピアリング': '2 つの VPC を接続し、プライベート IP アドレスで通信する機能。経路は中継しない', 'ピアリング': 'VPC ピアリング。2 つの VPC を接続する機能。経路は中継しない', 'Firewall Manager': 'WAF や Shield Advanced などのルールを、組織の全アカウントに一元的に適用するサービス', 'ルーター': 'ネットワークの間で、宛先に応じてパケットを転送する機器', '許可リスト': '許可するドメインや IP アドレスをまとめた一覧。載っていないものは拒否する', 'VPN': 'インターネットなどの上に、暗号化した接続を作る技術（Virtual Private Network）', 'WAF': 'AWS WAF。HTTP・HTTPS のリクエストを検査し、条件に一致したものを許可・拒否するサービス', 'アカウント': 'AWS アカウント。AWS のリソースを作成・管理する単位で、アクセスと請求の境界になる', 'インターネットゲートウェイ': 'VPC とインターネットの間の通信を可能にする、VPC のリソース', 'エッジロケーション': 'CloudFront や Global Accelerator が、利用者の近くで通信を受信する AWS の拠点', 'クラスター': 'Kubernetes のコントロールプレーンと、Pod を実行するノードの集まり', 'ゲートウェイエンドポイント': 'S3 と DynamoDB に接続する VPC エンドポイント。ルートテーブルに経路を追加して使う', 'サブネット': 'VPC の IP アドレスの範囲の一部。1 つの AZ の中に作成する', 'ステートフル': '接続の状態を記録し、許可した通信の戻りを、自動で許可する方式', 'セキュリティグループ': 'リソースのネットワークインターフェイスの通信を、許可のルールで制御する機能', 'ターゲット': 'ロードバランサーが、リクエストや接続を転送する先（EC2 インスタンス、IP アドレスなど）', 'ディストリビューション': 'CloudFront で、オリジンとキャッシュなどの配信の設定をまとめたリソース', 'パブリック IP': 'インターネットから到達できる IP アドレス', 'ファイアウォール': 'ルールに従って、通信を許可または拒否する機能や機器', 'プライマリ': '通常のときに使うリソースやレコード。障害のときは、セカンダリに切り替える', 'ロール': 'IAM ロール。引き受けたプリンシパルに、一時認証情報を渡す IAM のアイデンティティ'},
 d_how='''章 タスク 1.4 で問われるのは、複数の VPC の接続、IP アドレスの管理、通信の検査、IPv6 への移行、マルチリージョンの振り分けの 5 つです。
章 通信の向き（VPC の間、外部へ、外部から）を先に確かめると、使うサービスを絞れます。
読 左の列をケース 1・2・3・6、中央の列をケース 4・5、右の列をケース 7 で扱います。''',
 d_task='''章 Transit Gateway と PrivateLink で、40 の VPC・本社・取引先を接続します。
章 VPC の CIDR を IPAM のプールから割り当て、不足する VPC には IPv6 を追加します。
章 Network Firewall・WAF・セキュリティグループ・ネットワーク ACL を、検査する内容で使い分けます。
読 ケース 1〜3 が接続と IP アドレス、ケース 4・5 が検査、ケース 6 が IPv6、ケース 7 がマルチリージョンです。''',
 goal_g='''
 u=users:会員 | c=cloudfront:Amazon CloudFront／WAF で検査#5 | m=ecs:Amazon ECS／会員サイトと会員 API | p=vpcsvc:VPC IPAM／CIDR の割り当て#3 | .
 a=server:取引先のアプリ | s=privatelink:AWS PrivateLink／会員 API を公開#2 | k=eks:Amazon EKS／IPv6 の Pod#6 | t=tgw:AWS Transit Gateway／環境ごとに経路を分離#1 | o=onprem:本社
 w=users:海外の 2 店 | g=ga:AWS Global Accelerator／固定 IP アドレス#7 | e=ecs:Amazon ECS／受発注 | f=nfw:AWS Network Firewall／許可リスト#4 | .
 . | . | x=ecs:Amazon ECS／受発注の受付 | n=nat:NAT ゲートウェイ／共通の経路 | i=internet:外部の API
 [cloud] c s g m k e x p t f n [box 業務の VPC（東京）] m k e [region 大阪リージョン] x [acct ネットワークアカウント] p t f n [dc 本社データセンター] o [vendor 取引先] a
 u>c; c>m; a>s; s>m; w>g; g>e; g>x dash; m>t; k>t; e>t; p>m dash; t>o; t>f; f>n; n>i''',
 d_goal='''章 左の列は、会社の外から接続する会員・取引先と、海外の 2 店です。用途ごとに、CloudFront・PrivateLink・Global Accelerator を使います。
章 VPC の間の通信と、本社・外部への通信は、すべてネットワークアカウントの Transit Gateway を通ります。
読 上から順に、会員サイト、取引先への公開、海外の店舗の発注、大阪の受付です。CloudFront の WAF は、監査アカウントの Firewall Manager が適用します。
読 Network Firewall から NAT ゲートウェイへの通信も、実際は Transit Gateway を経由します。図では省略しています。''',
 no=('AWS Firewall Manager', 'AWS Network Firewall', 'Block', 'EU', 'Gateway', 'HTTP', 'HTTPS', 'IP', 'IP アドレス', 'Limit', 'URI', 'URL', 'アーキテクチャ', 'インスタンス', 'エンドポイント', 'ガバナンス', 'クエリ', 'グローバル', 'ゲートウェイ', 'コマンド', 'コンテンツ', 'コンプライアンス', 'コントロール', 'タイムアウト', 'ドメイン', 'ドメイン名', 'ハイブリッド', 'パブリック', 'フィルタリング', 'フローログ', 'リソース', '可用性', '回復力', '関連付け'),
 names={'Transit Gateway ルートテーブル': ('Transit Gateway に届いた通信を、どのアタッチメントに転送するかを決めるルートの一覧。', 'https://docs.aws.amazon.com/ja_jp/vpc/latest/tgw/tgw-route-tables.html'), 'Egress-Only\xa0インターネットゲートウェイ': ('VPC から外部への IPv6 の通信だけを許可し、外部から始まる接続を拒否するゲートウェイ。', 'https://docs.aws.amazon.com/ja_jp/vpc/latest/userguide/egress-only-internet-gateway.html')})
CASES = [
dict(skill='1.4.1',
 t='|AWS Transit Gateway|で、40 の VPC と本社を接続する',
 wrong='VPC ごとにピアリングで接続する',
 right='ルートテーブルで環境を分離する',
 need='40 の VPC と本社を少ない手間で接続し、本番と開発の間の通信は遮断したい',
 cmp='''
 p=vpcsvc:Amazon VPC／本番側 20 | k-=vpcsvc:VPC ピアリング／VPC ごとに 39 本 & t+=tgw:AWS Transit Gateway／環境ごとに経路を分離 | o=onprem:本社
 d=vpcsvc:Amazon VPC／開発側 20 | . | .
 [dc 本社データセンター] o
 - p>k; d>k; k>o x 中継不可; d>p bad 届く
 + p>t; d>t; t>o; d>p x 遮断''',
 prob='40 番目の VPC の追加に 39 本のピアリングと経路の設定が必要になり、開発の VPC から本番のデータベースにも接続できた',
 key='「多数の VPC」「オンプレミスとの接続を共有」「環境を分離」→ Transit Gateway と、環境ごとのルートテーブル',
 kw=('世界の拠点と複数リージョンの VPC を、1 つのポリシーで管理したい', 'AWS Cloud WAN', 'Transit Gateway はリージョンごとに作成する'),
 d='''場 本社と 8 つの VPC は、Direct Connect と Transit Gateway で接続しています。ほかの VPC の間は、必要になるたびに VPC ピアリングを作成していました。
場 40 番目の VPC の追加には 3 日かかりました。監査では、開発の VPC から本番のデータベースに接続できることも分かりました。
し VPC ピアリングは、2 つの VPC だけを接続します。ピアリングした VPC を経由して、ほかの VPC や Direct Connect には通信できません。
し 40 の VPC をすべて相互に接続すると、780 本のピアリングが必要です。Transit Gateway では、VPC ごとにアタッチメントを 1 つ作成します。
ほ VPC が数個だけで転送量が多い場合は、VPC ピアリングも候補です。接続の時間ごとの料金がかかりません。
試 「開発の VPC どうしも通信させない」→ 開発用のルートテーブルに、開発の VPC の経路を伝播させず、共有サービスの経路だけを登録します。''',
 fig=dict(title='|Transit Gateway のルートテーブル|で、本番と開発を分離する', g='''
 p=vpcsvc:Amazon VPC／本番側 | t1=tgw:Transit Gateway ルートテーブル／本番用 | x=dx:Direct Connect ゲートウェイ／4 本の専用線 | o=onprem:本社
 d=vpcsvc:Amazon VPC／開発側 | t2=tgw:Transit Gateway ルートテーブル／開発用 | s=vpcsvc:Amazon VPC／共有サービス | .
 [cloud] p d t1 t2 x s [acct 本番のアカウント] p [acct 開発のアカウント] d [acct ネットワークアカウント] t1 t2 x s [box AWS Transit Gateway] t1 t2 [dc 本社データセンター] o
 p>t1 1; t1>x 2; x>o; t1>s 3; d>t2 4; t2>s; d>p 5 x''', steps=['Transit Gateway を、AWS RAM で全アカウントに共有します。各 VPC は、アタッチメントを作成して接続します。', '本番用のルートテーブルにだけ、本社への経路を登録します。通信は、Direct Connect ゲートウェイを経由します。', '共有サービスの VPC への経路は、本番用と開発用の両方に伝播させます。', '開発側の VPC は、開発用のルートテーブルに関連付けます。', '開発用のルートテーブルには本番側の経路がないため、開発から本番への通信は破棄されます。'], d='''し 経路が伝播するのは、Transit Gateway のルートテーブルだけです。VPC のサブネットのルートテーブルには、Transit Gateway への経路を自分で追加します。
し 戻りの通信にも経路が必要です。共有サービスのアタッチメントは、本番と開発の両方の CIDR を登録した、別のルートテーブルに関連付けます。
ほ リージョンの間は、Transit Gateway のピアリングアタッチメントで接続します。経路は伝播しないので、静的ルートを登録します。
試 「特定の CIDR への通信だけを、確実に破棄したい」→ Transit Gateway ルートテーブルに、ブラックホールの静的ルートを登録します。
注 アタッチメントに指定できるサブネットは、AZ ごとに 1 つです。可用性のために、2 つ以上の AZ を指定します。'''),
 code=dict(title='|Transit Gateway の関連付けと伝播|を、本番の VPC に設定する', sec='CloudFormation ・ AWS Transit Gateway', cap='本番の VPC を本番用のルートテーブルに関連付け、共有サービスの経路を伝播させるテンプレート', lang='yaml', src='''ProdAssociation:
  Type: AWS::EC2::TransitGatewayRouteTableAssociation
  Properties:
    TransitGatewayAttachmentId: !Ref ProdAttachment
    TransitGatewayRouteTableId: !Ref ProdRoutes
SharedToProd:
  Type: AWS::EC2::TransitGatewayRouteTablePropagation
  Properties:
    TransitGatewayAttachmentId: !Ref SharedAttachment
    TransitGatewayRouteTableId: !Ref ProdRoutes
# 開発のアタッチメントは、ProdRoutes に伝播させない''', marks=[(2, 'Association', '本番の VPC からの通信は、ProdRoutes の経路で転送されます。'), (7, 'Propagation', '共有サービスの VPC の CIDR が、ProdRoutes に自動で登録されます。'), (11, '伝播させない', '開発の経路がないため、本番から開発への通信も破棄されます。')], d='''し 1 つのアタッチメントを関連付けられるルートテーブルは、1 つだけです。伝播の先には、複数のルートテーブルを指定できます。
し Transit Gateway は、既定では、全アタッチメントを 1 つのルートテーブルに自動で関連付けて伝播させます。環境を分離するときは無効にします。
ほ セキュリティグループだけで制限すると、経路は残ります。1 つのルールの誤りで、開発から本番に接続できます。
注 接続済みの VPC と CIDR が同じ VPC を追加しても、その経路は伝播しません。このため、重複する 5 つの VPC は、まだ接続できていません。'''),
 table=dict(title='VPC を接続する方法を、|接続の範囲と数|で選ぶ', cols=['接続の方法', '特徴', '向いている構成'], rows=[('AWS Transit Gateway', '経路を中継し、ルートテーブルで分離できる', '多数の VPC と、オンプレミスの接続'), ('VPC ピアリング', '経路を中継しない。CIDR の重複は不可', '少数の VPC の間の通信'), ('AWS PrivateLink', '1 つのサービスだけを、一方向に公開する', 'ほかの会社や、CIDR が重複する VPC'), ('Amazon VPC Lattice', 'サービスごとに接続し、IAM で認可する', 'HTTP や gRPC のサービス間の通信'), ('AWS Cloud WAN', '複数リージョンを、1 つのポリシーで管理する', '世界の拠点と、多数の VPC の接続')], hi=0, d='''し VPC ピアリングは、1 つの VPC で最大 125 本です。推移的なルーティングには対応していません。
し Cloud WAN は、コアネットワークポリシーの「セグメント」で環境を分離します。既定では、同じセグメントのアタッチメントだけが通信できます。
ほ サブネットを AWS RAM で共有すると、1 つの VPC を複数のアカウントで使えます。VPC の間を接続せずに、VPC の数を減らす方法です。
試 「CIDR が重複する VPC の、特定の API だけを利用したい」→ Transit Gateway ではなく、PrivateLink か VPC Lattice です。
注 Transit Gateway は、アタッチメントの時間と、処理したデータの量の両方に料金がかかります。'''),
 quiz=[('毎月増える 60 の VPC とオンプレミスを接続する。本番と検証の間は遮断し、共有サービスの VPC は両方から使う。運用の負担が最も少ない構成はどれか。', [('Transit Gateway を AWS RAM で共有し、本番用と検証用のルートテーブルを分けて、共有サービスの経路を両方に伝播させる', 'VPC を追加するときの作業は、アタッチメントの作成と関連付けだけです。環境は、経路の有無で分離されます。'), ('Transit Gateway の既定のルートテーブルに全 VPC を関連付け、ネットワーク ACL で本番と検証の間を拒否する', '経路が残ります。VPC を追加するたびに、全サブネットのネットワーク ACL の更新も必要です。'), ('共有サービスの VPC と各 VPC をピアリングで接続し、共有サービスの VPC にオンプレミスとの Direct Connect を接続する', 'ピアリングは経路を中継しません。共有サービスの VPC を経由して、オンプレミスに通信できません。'), ('共有サービスを AWS PrivateLink で公開し、各 VPC とオンプレミスを Site-to-Site VPN で接続する', '環境は分離できますが、VPN の作成と管理が VPC の数だけ増えます。')], '多数の VPC とオンプレミスは、Transit Gateway で接続し、ルートテーブルで環境を分離します。'), ('新しい VPC を Transit Gateway に接続し、VPC とオンプレミスの両方の経路が伝播した。しかし、VPC の EC2 からオンプレミスに接続できない。原因はどれか。', [('EC2 のサブネットのルートテーブルに、オンプレミスの CIDR を Transit Gateway に送る経路がない', 'Transit Gateway の経路は、VPC のルートテーブルには伝播しません。サブネットごとに追加します。'), ('アタッチメントのアプライアンスモードが無効になっている', '往復の通信を、同じ AZ の検査用アプライアンスに送る設定です。検査のない構成には不要です。'), ('EC2 のセキュリティグループに、オンプレミスからのインバウンドを許可するルールがない', 'セキュリティグループはステートフルです。EC2 から始めた通信の戻りは、自動で許可されます。'), ('Transit Gateway の DNS サポートが無効になっている', '別の VPC のパブリック DNS 名を、プライベート IP アドレスに解決する設定です。オンプレミスへの経路には影響しません。')], 'Transit Gateway と VPC の、両方のルートテーブルに経路を登録します。')]),

dict(skill='1.4.1',
 t='|AWS PrivateLink|で、会員 API だけを取引先に公開する',
 wrong='取引先の VPC と全体を接続する',
 right='会員 API だけを一方向に公開する',
 need='CIDR が重複する取引先にも、インターネットを通さずに、会員 API だけを公開したい',
 cmp='''
 a=server:取引先のアプリ／10.1.0.0/16 | k-=vpcsvc:VPC ピアリング／VPC 全体を接続 & e+=privatelink:AWS PrivateLink／会員 API だけ | m=ecs:Amazon ECS／会員 API 10.1.0.0/16
 . | . | x=server:管理用のサーバー
 [acct 取引先のアカウント] a [acct 会員アカウント] m x
 - a>k x 5 社は不可; k>m; k>x bad 7 社から届く
 + a>e; e>m; e>x x 届かない''',
 prob='取引先 12 社のうち 5 社は CIDR が重複して接続できず、接続した 7 社からは、会員 API 以外のサーバーにも届いた',
 key='「CIDR が重複」「1 つのサービスだけ」「相手からの一方向」→ AWS PrivateLink とエンドポイントサービス',
 kw=('ほかの VPC のデータベース 1 つに、NLB を作らずに接続したい', 'PrivateLink のリソースエンドポイント', 'データベースやドメイン名を共有できる'),
 d='''場 35 の VPC が Transit Gateway につながりました。次は、ポイントを連携する取引先 12 社に、会員 API を公開します。
場 取引先も AWS を使っています。5 社の VPC の CIDR が、会員アカウントと同じ 10.1.0.0/16 でした。
し PrivateLink では、取引先のアプリは、自分の VPC にあるエンドポイントの IP アドレスに接続します。会員アカウントの CIDR への経路は不要です。
し 接続を始められるのは、利用する取引先の側だけです。会員アカウントから、取引先の VPC には接続できません。
ほ VPC Lattice は、多数のサービスをサービスネットワークにまとめ、IAM の認証ポリシーで認可します。社内のサービス間の接続に向きます。
ほ Transit Gateway の 1:1 NAT（2026 年 10 月から）は、重複する CIDR を変換し、VPC 全体を接続します。API 1 つだけの公開には向きません。
試 「取引先のデータセンターからも API を使いたい」→ Direct Connect か VPN で取引先の VPC に接続すれば、同じエンドポイントを使えます。''',
 fig=dict(title='取引先の VPC に、|インターフェイスエンドポイント|を作る', g='''
 a=server:取引先のアプリ | e=endpoint:インターフェイスエンドポイント／10.1.5.20 | s=privatelink:エンドポイントサービス／NLB を登録 | n=nlb:Network Load Balancer／リクエストを分散 | m=ecs:Amazon ECS／会員 API
 r=r53:Route 53 VPC Resolver／名前解決 | . | o=ci-check:接続リクエストを承認／会員 API の担当者 | . | .
 [acct 取引先のアカウント] a e r [vpc VPC 10.1.0.0/16] a e r [acct 会員アカウント] s n m o [vpc VPC 10.1.0.0/16] n m
 o>s 1; a>r 2; a>e 3; e>s 4; s>n; n>m 5''', steps=['取引先が、自分の VPC にエンドポイントを作成します。会員アカウントは、その接続リクエストを承認します。', 'アプリが api.minato.example を解決すると、エンドポイントのプライベート IP アドレスが返ります。', 'アプリが、エンドポイントに HTTPS で接続します。', 'PrivateLink が、AWS のネットワークの中で、会員アカウントのエンドポイントサービスに通信を送ります。', 'NLB が、ECS で動く会員 API に通信を分散します。'], d='''し エンドポイントは、指定した AZ のサブネットごとに、プライベート IP アドレスのあるネットワークインターフェイスを作成します。
し api.minato.example で呼び出すには、エンドポイントサービスにプライベート DNS 名を設定し、そのドメインの所有者であることを証明します。
ほ 会員 API をパスで振り分けるときは、NLB のターゲットに ALB を登録します。ALB を、直接エンドポイントサービスに登録することはできません。
試 「エンドポイントに接続できる送信元を制限したい」→ エンドポイントに関連付けたセキュリティグループで、取引先のアプリだけを許可します。
注 PrivateLink は、通信を既定では暗号化しません。API の通信は、HTTPS（TLS）で暗号化します。'''),
 code=dict(title='|エンドポイントサービス|に、接続できるアカウントを登録する', sec='CloudFormation ・ AWS PrivateLink', cap='会員 API の NLB を、2 つの取引先のアカウントだけに公開するテンプレート', lang='yaml', src='''MemberService:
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
      - arn:aws:iam::777788889999:root''', marks=[(4, 'MemberNlb', '取引先が接続できるのは、この NLB のリスナーだけです。'), (5, 'AcceptanceRequired', '接続リクエストを、会員アカウントが承認するまで利用できません。'), (10, 'AllowedPrincipals', '接続リクエストを送信できる、取引先のアカウントです。')], d='''し 許可するプリンシパルには、アカウント・IAM ロール・IAM ユーザーの ARN を指定します。`*` を指定すると、すべての AWS アカウントが対象になります。
し 承認を待つエンドポイントの状態は `PendingAcceptance` です。`Available` になると利用できます。
ほ 取引先が別のリージョンを使う場合は、エンドポイントサービスの `SupportedRegions` に、そのリージョンを追加します。
注 PrivateLink が制御するのは、ネットワークの接続だけです。どの取引先がどの会員の情報を使えるかは、API の認証と認可で制御します。'''),
 table=dict(title='VPC エンドポイントの種類を、|接続先|で選ぶ', cols=['エンドポイントの種類', '接続先', '特徴'], rows=[('インターフェイス', 'AWS のサービス、エンドポイントサービス', 'プライベート IP アドレスを使う。オンプレミスからも利用できる'), ('ゲートウェイ', 'Amazon S3、Amazon DynamoDB', 'ルートテーブルに経路を追加する。追加料金がかからない'), ('Gateway Load Balancer', '他社製の検査用アプライアンス', '送信元と宛先を変えずに、通信を検査に送る'), ('リソース', 'ほかの VPC のデータベース、IP アドレス、ドメイン名', 'NLB を作らずに、1 つのリソースを共有する'), ('サービスネットワーク', 'VPC Lattice のサービスネットワーク', '複数のサービスとリソースに、まとめて接続する')], hi=0, d='''し インターフェイスエンドポイントの帯域は、AZ あたり 10 Gbps です。通信が増えると、100 Gbps まで自動で拡張します。
し エンドポイントポリシーを付けると、VPC から使える S3 のバケットや、DynamoDB のテーブルを制限できます。
ほ ゲートウェイエンドポイントを使えるのは、その VPC の中のリソースだけです。Direct Connect の先や、Transit Gateway の先からは使えません。
試 「プライベートサブネットの EC2 から、S3 に最も低いコストで接続したい」→ NAT ゲートウェイではなく、S3 のゲートウェイエンドポイントです。'''),
 quiz=[('SaaS の会社が、顧客 200 社の VPC に HTTPS の API を提供する。顧客の CIDR は互いに重複し、インターネットは使えない。顧客から、API 以外のサーバーには接続させない。どうするか。', [('NLB を登録したエンドポイントサービスを作成し、顧客は自分の VPC にインターフェイスエンドポイントを作成する', '顧客は、自分の VPC の IP アドレスに接続します。CIDR が重複していても、API だけを公開できます。'), ('Transit Gateway を AWS RAM で顧客に共有し、顧客ごとにルートテーブルを分ける', 'API の VPC から顧客に戻る経路が、重複する CIDR のために 1 つに決まりません。'), ('顧客の VPC とピアリングで接続し、セキュリティグループで API だけを許可する', '同じ CIDR の顧客への経路は、1 つしか登録できません。1 つの VPC のピアリングも、最大 125 本です。'), ('インターネット向けの ALB で公開し、AWS WAF で顧客の IP アドレスだけを許可する', 'インターネットを使えないという条件に合いません。')], 'CIDR が重複する多数の顧客に、1 つのサービスだけを公開するときは、PrivateLink を使います。'), ('オンプレミスのサーバーから、Direct Connect のプライベート VIF を通り、プライベート IP アドレスで S3 に接続したい。VPC には S3 のゲートウェイエンドポイントがあるが、オンプレミスからは使えない。どうするか。', [('S3 のインターフェイスエンドポイントを作成し、オンプレミスからエンドポイント固有の DNS 名で接続する', 'VPC のプライベート IP アドレスを使うので、Direct Connect や VPN の先からも接続できます。'), ('ゲートウェイエンドポイントのポリシーで、オンプレミスの CIDR を許可する', 'ポリシーは、権限の設定です。ゲートウェイエンドポイントを使えるのは、その VPC の中のリソースだけです。'), ('オンプレミスのルーターに、S3 のプレフィックスリストへの経路を追加する', 'プレフィックスリストを宛先にした経路は、VPC のルートテーブルで使います。オンプレミスの通信は、エンドポイントに届きません。'), ('Direct Connect に、パブリック VIF を追加する', 'S3 のパブリック IP アドレスに接続するため、プライベート IP アドレスを使う条件に合いません。')], 'オンプレミスから S3 にプライベートに接続するときは、インターフェイスエンドポイントを使います。')]),

dict(skill='1.4.2',
 t='|VPC IPAM|で、VPC の CIDR を重複なく割り当てる',
 wrong='CIDR の割り当てを表計算で管理する',
 right='IPAM のプールから割り当てる',
 need='新しい VPC の CIDR を重複なく自動で割り当て、使用状況を組織全体で監視したい',
 cmp='''
 u=users:業務の担当者 | i+=vpcsvc:VPC IPAM／プールから割り当て | v=vpcsvc:Amazon VPC／新しい VPC
 k-=doc:CIDR の一覧表／表計算 | . | t=tgw:AWS Transit Gateway／35 の VPC を接続
 [cloud] i v t
 - u>k 確認; u>v bad CIDR を手で指定; v>t x 重複
 + u>i /20 を依頼; i>v 自動; v>t''',
 prob='CIDR を表計算で管理していたため、記入漏れで 5 つの VPC の CIDR が重複し、Transit Gateway を通して通信できない',
 key='「組織全体の IP アドレスを管理」「重複を防ぐ」「自動で割り当て」→ VPC IPAM と、AWS RAM で共有するプール',
 kw=('オンプレミスが使う CIDR を、VPC に割り当てないようにしたい', 'IPAM のプールのカスタム割り当て', '予約した CIDR は VPC に割り当てられない'),
 d='''場 取引先には、PrivateLink で会員 API を公開できました。Transit Gateway に接続できていないのは、社内の 5 つの VPC です。
場 買収した加工会社の VPC は、通販と同じ 10.0.0.0/16 でした。同じように重複する VPC が、全部で 5 つ見つかりました。
し IPAM の管理は、Organizations の委任管理者のアカウントで行います。管理アカウントは、委任管理者に指定できません。
し 既存の VPC の CIDR は、プールの自動インポートで取り込みます。使用中の範囲を除いて、新しい CIDR が割り当てられます。
ほ Transit Gateway の 1:1 NAT は、CIDR を変えずに接続する方法です。変換の規則を管理し続けるので、作り直せる VPC は割り当て直します。
試 「作成した VPC の CIDR を、別の範囲に変更したい」→ プライマリ CIDR は変更できません。新しい VPC を作成して移行します。''',
 fig=dict(title='|IPAM の階層に分けたプール|から、CIDR を割り当てる', g='''
 top=vpcsvc:VPC IPAM／最上位 10.0.0.0/8 | k=tag:東京のプール／10.0.0.0/10 | p=tag:本番用のプール／既定は /20 | r=ram:AWS RAM／プールを共有 | v=vpcsvc:Amazon VPC／新しい /20
 . | o=tag:大阪のプール／10.64.0.0/10 | d=tag:開発用のプール／既定は /20 | . | x=vpcsvc:Amazon VPC／プールの指定なし
 . | . | . | s=orgs:SCP／プールの指定を必須に | .
 [acct ネットワークアカウント] top k o p d r [acct 加工会社アカウント] v x
 top>k 1; top>o; k>p 2; k>d; p>r; d>r; r>v 3; s>x 4 x''', steps=['最上位のプール（10.0.0.0/8）を、東京と大阪のリージョンのプールに分けます。', '東京のプールを、本番用と開発用に分けます。割り当てる CIDR の大きさは、既定で /20 にします。', '加工会社アカウントが、AWS RAM で共有されたプールを指定すると、VPC に空いている /20 が割り当てられます。', 'SCP が、IPAM のプールを指定しない VPC の作成を拒否します。'], d='''し プールは、最大 10 階層まで作成できます。リージョンごとに CIDR をまとめると、リージョンの間の静的ルートを 1 つに集約できます。
し 割り当てルールでは、ネットマスク長の最小・最大・既定の値と、必須のタグを指定します。違反した VPC は「非準拠」と表示されます。
試 「IP アドレスが不足する前に、通知を受けたい」→ プールの使用率の CloudWatch アラームを作成し、Amazon SNS で担当者に通知します。
注 重複する 5 つの VPC は、/20 の新しい VPC に移行します。EKS のクラスターは、作成した後に別の VPC へ移せないので、新しく作成します。
注 複数のアカウントを管理するには、IPAM の Advanced Tier が必要です。使用中の IP アドレスの数と時間に応じて、料金がかかります。'''),
 code=dict(title='|SCP|で、IPAM を使わない VPC の作成を拒否する', sec='JSON ・ AWS Organizations の SCP', cap='IPAM のプールを指定しない VPC の作成と、CIDR の追加を拒否する SCP', lang='json', src='''
{ "Version": "2012-10-17", "Statement": [ {
  "Sid": "RequireIpamPool",
  "Effect": "Deny",
  "Action": ["ec2:CreateVpc", "ec2:AssociateVpcCidrBlock"],
  "Resource": "arn:aws:ec2:*:*:vpc/*",
  "Condition": {
    "Null": { "ec2:Ipv4IpamPoolId": "true" },
    "ArnNotLike": {
      "aws:PrincipalArn": "arn:aws:iam::*:role/NetworkAdmin"
    }
  }
} ] }''', marks=[(4, 'AssociateVpcCidrBlock', '作成した VPC への、セカンダリ CIDR の追加も対象にします。'), (7, 'Null', 'CIDR を直接書いたリクエストには、プールの ID がないため、拒否されます。'), (9, 'NetworkAdmin', 'ネットワークの担当者のロールだけを、拒否の対象から外します。')], d='''し SCP は、許可を与えません。VPC を作成するロールには、IAM ポリシーでの許可が別に必要です。
し 特定のプールだけを使わせるときは、`StringNotEquals` の条件で、プールの ID を指定します。
ほ IPAM の「非準拠」の表示や AWS Config のルールは、作成した後の検出です。SCP は、作成のリクエストを拒否します。
注 SCP は、管理アカウントには効きません。すでに作成した VPC も、そのまま残ります。'''),
 table=dict(title='サブネットを、|インターネットへの経路|で分ける', cols=['サブネットの種類', '配置するリソース', 'ルートテーブルの経路'], rows=[('パブリック', 'インターネット向けの ALB、NAT ゲートウェイ', 'インターネットゲートウェイ'), ('プライベート', 'ECS や EC2 のアプリ', 'NAT ゲートウェイか、Transit Gateway'), ('分離されたサブネット', 'RDS や ElastiCache のデータ', 'VPC の中だけ'), ('Transit Gateway 用（/28）', 'Transit Gateway のアタッチメントだけ', 'VPC の中だけ。検査用の VPC では、ファイアウォール')], hi=1, d='''し 各サブネットの先頭の 4 つと最後の 1 つの IP アドレスは、AWS が予約します。/28 では、16 個のうち 11 個を使えます。
し サブネットは、1 つの AZ の中に作成します。3 つの AZ を使うときは、種類ごとに 3 つのサブネットが必要です。
ほ サブネットの種類は、設定の項目ではありません。インターネットゲートウェイへの経路があるサブネットを、パブリックサブネットと呼びます。
試 「データベースから、外部に通信できないようにしたい」→ NAT ゲートウェイや Transit Gateway への経路がない、分離されたサブネットに配置します。
注 VPC の CIDR は、/16 から /28 までの大きさです。あとからセカンダリ CIDR を追加できますが、作成した CIDR の大きさは変更できません。'''),
 quiz=[('100 のアカウントが、それぞれ VPC を作成する。CIDR の重複を防ぎ、割り当ての状況を 1 か所で監視したい。運用の負担が最も少ない方法はどれか。', [('IPAM の管理をメンバーアカウントに委任し、リージョンと環境ごとのプールを、AWS RAM で組織に共有する', 'VPC の作成時に、重複しない CIDR が自動で割り当てられます。使用率と重複も、1 か所で監視できます。'), ('CIDR の一覧を DynamoDB に保存し、Service Catalog の製品から Lambda 関数で割り当てる', '割り当ての処理を、自社で開発して保守する必要があります。使用率の監視も、別に作ります。'), ('AWS Config のカスタムルールで、CIDR が重複する VPC を検出し、担当者に通知する', '作成した後の検出です。重複しない CIDR を割り当てることはできません。'), ('使用中の CIDR をマネージドプレフィックスリストに登録し、AWS RAM で共有する', '経路やセキュリティグループで参照する一覧です。VPC に、空いている CIDR を割り当てる機能はありません。')], '組織の CIDR は、IPAM のプールから割り当てます。'), ('1 つの AZ のサブネットに NAT ゲートウェイを作成し、プライベートサブネットの経路に、0.0.0.0/0 の宛先として登録した。NAT ゲートウェイは利用可能だが、EC2 から外部の API への接続がタイムアウトする。考えられる原因はどれか。', [('NAT ゲートウェイのサブネットに、インターネットゲートウェイへの経路がない', 'NAT ゲートウェイは、インターネットゲートウェイへの経路がある、パブリックサブネットに作成します。'), ('EC2 インスタンスに、パブリック IP アドレスがない', 'NAT ゲートウェイが、送信元を自分の Elastic IP アドレスに変換します。EC2 のパブリック IP アドレスは不要です。'), ('NAT ゲートウェイのセキュリティグループで、EC2 からの通信を許可していない', 'NAT ゲートウェイには、セキュリティグループを関連付けられません。'), ('EC2 のサブネットに、インターネットゲートウェイへの経路がない', '追加すると、そのサブネットはパブリックになります。NAT ゲートウェイを使う EC2 には不要です。')], 'AZ ごとの NAT ゲートウェイは、パブリックサブネットに作成します。')]),

dict(skill='1.4.3',
 t='|AWS Network Firewall|で、外部への通信を 1 か所で検査する',
 wrong='VPC ごとに外部へ接続する',
 right='Network Firewall に集約する',
 need='40 の VPC から外部への通信を、許可したドメインだけに制限し、記録も残したい',
 cmp='''
 v=vpcsvc:Amazon VPC／40 の VPC | n-=nat:NAT ゲートウェイ／VPC ごと & f+=nfw:AWS Network Firewall／許可リストで検査 | g=internet:不明なドメイン
 . | m+=nat:NAT ゲートウェイ／共通の経路 | i=internet:業務で使う API
 [cloud] v n f m
 - v>n 40 か所; n>i; n>g bad 送信できる
 + v>f 集約; f>m; m>i; f>g x 破棄''',
 prob='開発の VPC から不明なドメインに、毎晩データが送信されていた。外部への経路は 40 か所あり、どこもドメイン名を検査していない',
 key='「ドメイン名で制限」「全 VPC に同じルール」「ログを集約」→ Transit Gateway に接続した Network Firewall',
 kw=('導入済みの他社製ファイアウォールで、VPC の通信を検査したい', 'Gateway Load Balancer', '複数のアプライアンスに通信を分散する'),
 d='''場 5 つの VPC の CIDR を割り当て直し、40 の VPC がすべて Transit Gateway につながりました。
場 監査で、開発の VPC から不明な海外のドメインに、毎晩データを送信していることが分かりました。外部への経路は、VPC ごとに 40 か所あります。
し Network Firewall は、TLS の SNI か HTTP の Host ヘッダーで、宛先のドメイン名を判定します。通信を復号する必要はありません。
し 各 VPC の NAT ゲートウェイを廃止し、外部への経路（0.0.0.0/0）を、Transit Gateway に変更します。
ほ Route 53 Resolver DNS Firewall は、DNS のクエリを制限します。IP アドレスを直接指定した通信は検査できないので、組み合わせて使います。
試 「HTTPS の URL のパスまで検査したい」→ Network Firewall の TLS インスペクションで復号します。SNI で判定できるのは、ドメイン名だけです。''',
 fig=dict(title='全 VPC の通信を、|Network Firewall|に転送する', g='''
 v=vpcsvc:Amazon VPC／本番側 | t1=tgw:Transit Gateway ルートテーブル／本番用・開発用 | t2=tgw:Transit Gateway ルートテーブル／検査の後 | n=nat:NAT ゲートウェイ／送信用の VPC | i=internet:許可したドメイン
 w=vpcsvc:Amazon VPC／開発側 | . | f=nfw:AWS Network Firewall／許可リストで判定 | . | g=internet:不明なドメイン
 . | . | . | l=s3:Amazon S3／ログアーカイブアカウント | .
 [cloud] v w t1 t2 n f l [acct 業務のアカウント] v w [acct ネットワークアカウント] t1 t2 n f [box AWS Transit Gateway] t1 t2
 v>t1 1; w>t1; t1>f 2; f>t2 3; t2>n 4; n>i 5; f>g x; f>l 6''', steps=['各 VPC が、外部宛て（0.0.0.0/0）の通信を、すべて Transit Gateway に送ります。', '本番用と開発用のルートテーブルが、外部宛ての通信を Network Firewall に転送します。', 'Network Firewall が、許可リストのドメインへの通信だけを Transit Gateway に戻し、ほかは破棄します。', '検査の後のルートテーブルが、送信用の VPC の NAT ゲートウェイに転送します。', 'NAT ゲートウェイが、インターネットゲートウェイを経由して、外部に接続します。', 'フローログとアラートログを、ログアーカイブアカウントの S3 に保存します。'], d='''し Transit Gateway に接続する Network Firewall には、検査用の VPC が不要です。往復の通信を同じ AZ で検査する、アプライアンスモードも自動で有効になります。
し 開発用のルートテーブルには、本番の CIDR のブラックホールルートも登録します。0.0.0.0/0 の経路だけでは、検査の後に本番へ届きます。
試 「外部の会社が、接続元の IP アドレスを許可リストに登録する」→ 共通の NAT ゲートウェイの Elastic IP アドレスを通知します。VPC ごとの通知は不要です。
注 外部への通信は Transit Gateway を 2 回通るため、データ処理の料金も 2 回かかります。
注 Network Firewall は、リージョンごとに作成します。大阪の VPC の通信は、大阪に作成した Network Firewall で検査します。'''),
 code=dict(title='|Network Firewall の許可リスト|で、ドメインを制限する', sec='CloudFormation ・ AWS Network Firewall', cap='許可したドメインへの HTTP と HTTPS だけを通すルールグループのテンプレート', lang='yaml', src='''EgressAllowList:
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
            - .kessai.example
            - api.haiso.example
          GeneratedRulesType: ALLOWLIST''', marks=[(9, 'HOME_NET', '検査する送信元の範囲です。ほかの VPC の通信を検査するときに必要です。'), (12, 'TLS_SNI', 'HTTPS は、TLS の SNI に含まれるドメイン名で判定します。'), (16, 'ALLOWLIST', 'リストにないドメインへの HTTP と HTTPS を破棄します。')], d='''し `.kessai.example` のように「.」で始めると、サブドメインもすべて対象になります。`api.haiso.example` は、このドメインだけが対象です。
し `Capacity` は、作成した後に変更できません。ドメインの追加を見込んで、大きめの値を指定します。
注 `.amazonaws.com` を許可すると、ほかの会社の S3 バケットにも送信できます。AWS のサービスには、VPC エンドポイントで接続します。
注 このルールが制限するのは、HTTP と HTTPS だけです。SSH などのほかのプロトコルは、別のステートフルルールで破棄します。'''),
 table=dict(title='通信を制御するサービスを、|検査する内容|で選ぶ', cols=['サービスか機能', '検査する内容', '適用する場所'], rows=[('セキュリティグループ', 'IP アドレスとポート。許可だけを設定する', 'ネットワークインターフェイス'), ('ネットワーク ACL', 'IP アドレスとポート。許可と拒否を設定する', 'サブネット'), ('AWS Network Firewall', 'ドメイン名、プロトコル、攻撃のシグネチャ', 'Transit Gateway、VPC'), ('Gateway Load Balancer', '他社製アプライアンスの機能で決まる', '検査用の VPC'), ('AWS WAF', 'HTTP リクエストのヘッダー、本文、URI', 'CloudFront、ALB、API Gateway')], hi=2, d='''し セキュリティグループはステートフルで、戻りの通信を自動で許可します。ネットワーク ACL はステートレスで、戻りの通信のポートも許可します。
し VPC フローログは、送信元・宛先・ポートと、許可か拒否かを記録します。通信の内容とドメイン名は記録しません。
ほ パケットの内容を調べるときは、VPC トラフィックミラーリングで、ネットワークインターフェイスの通信を検査用のサーバーにコピーします。
試 「攻撃元の IP アドレスからの通信を、サブネット全体で拒否したい」→ ネットワーク ACL です。セキュリティグループには、拒否のルールがありません。'''),
 quiz=[('50 の VPC から外部への HTTPS の通信を、許可したドメインだけに制限する。通信は復号しない。ルールとログは 1 か所で管理したい。どうするか。', [('Transit Gateway に Network Firewall を接続し、全 VPC の通信を、TLS の SNI の許可リストで検査する', '全 VPC の通信を 1 か所に集め、復号せずにドメイン名で判定できます。'), ('Firewall Manager で全 VPC に共通のセキュリティグループを適用し、許可するドメインを登録する', 'ルールの宛先は、CIDR・プレフィックスリスト・セキュリティグループです。ドメイン名は指定できません。'), ('Route 53 Resolver DNS Firewall の許可リストを、全 VPC に関連付ける', 'DNS のクエリは制限できますが、IP アドレスを直接指定した HTTPS の通信は制限できません。'), ('共通の NAT ゲートウェイに AWS WAF を関連付け、Host ヘッダーのドメイン名を検査する', 'WAF は、CloudFront や ALB が受信するリクエストを検査します。NAT ゲートウェイには関連付けられません。')], '外部への通信は、Transit Gateway に接続した Network Firewall に集約し、ドメイン名で制限します。'), ('他社製のファイアウォールを 2 つの AZ に配置した検査用の VPC を、Transit Gateway に接続した。VPC の間の通信が、ときどき途中で切れる。行きと戻りが、別の AZ のファイアウォールを通っていた。どうするか。', [('検査用の VPC のアタッチメントで、アプライアンスモードを有効にする', '同じ通信の行きと戻りが、同じ AZ のファイアウォールに送られます。'), ('検査用の VPC に、もう 1 つの AZ のファイアウォールを追加する', '可用性は上がりますが、行きと戻りが別の AZ を通ることは変わりません。'), ('検査用のサブネットのネットワーク ACL で、戻りの通信を許可する', '行きの通信を記録していないファイアウォールが、戻りの通信を破棄します。ネットワーク ACL では解決しません。'), ('Transit Gateway ルートテーブルに、AZ ごとの静的ルートを登録する', '静的ルートの宛先は、アタッチメントの単位で指定します。AZ は指定できません。')], '自社で作った検査用の VPC では、アタッチメントのアプライアンスモードを有効にします。')]),

dict(skill='1.4.3',
 t='|AWS Firewall Manager|で、公開サイトに WAF を適用する',
 wrong='ALB を公開し、WAF を個別に付ける',
 right='WAF を全サイトに自動で適用する',
 need='全アカウントの公開サイトに同じ WAF のルールを適用し、ALB への直接のアクセスも防ぎたい',
 cmp='''
 u=users:会員 | c+=cloudfront:Amazon CloudFront／WAF で検査 | a-=alb:Application Load Balancer／公開 & b+=alb:Application Load Balancer／内部向け
 x=client:攻撃者 | . | f+=fwm:AWS Firewall Manager／WAF を全サイトに適用
 [cloud] f c a b
 - u>a; x>a bad 1 分に 3 万回
 + f>c dash; u>c; c>b; x>c x 拒否''',
 prob='ログイン画面に 1 分間に 3 万回の試行があり、WAF のない 12 の公開サイトが停止した。ALB にも直接アクセスできた',
 key='「HTTP の攻撃」→ AWS WAF、「全アカウントに自動で適用」→ Firewall Manager、「ALB を公開しない」→ VPC オリジン',
 kw=('大規模な DDoS 攻撃のときに、AWS の専門チームの支援を受けたい', 'AWS Shield Advanced', '攻撃で増えた料金の保護も含まれる'),
 d='''場 外部への通信は、1 か所で検査できるようになりました。今度は、外部から公開サイトへの攻撃です。
場 会員サイトのログイン画面に、総当たりの攻撃がありました。WAF のあるサイトは動き続けましたが、WAF のない 12 のサイトは停止しました。
し Firewall Manager を使う前に、Organizations のすべての機能と、全アカウントの AWS Config を有効にし、管理者アカウントを指定します。
ほ Network Firewall は、外部への通信と VPC の間の検査に使います。ログインの回数や、リクエストの本文の検査には、WAF を使います。
ほ AWS Network Security Manager（2026 年 9 月から）も、WAF と Shield Advanced を組織に適用できます。こちらは AWS Config が不要です。
試 「WAF のない ALB を、変更せずに一覧で確認したい」→ Firewall Manager のポリシーを、自動修復を無効にして作成します。''',
 fig=dict(title='WAF で検査し、|VPC オリジン|で内部 ALB に送る', g='''
 . | w=waf:AWS WAF／共通のウェブ ACL | . | . | f=fwm:AWS Firewall Manager／WAF のポリシー
 u=users:会員 | c=cloudfront:Amazon CloudFront／エッジロケーション | a=alb:Application Load Balancer／内部向け | e=ecs:Amazon ECS／会員サイト | .
 x=client:攻撃者 | . | . | . | .
 [cloud] w c a e f [acct 会員アカウント] w c a e [private プライベートサブネット] a e [acct 監査アカウント] f
 u>c 1; c>w 2; c>a 3 VPC オリジン; a>e; f>w 4 dash; x>a 5 x''', steps=['CloudFront が、会員のリクエストを最寄りのエッジロケーションで受信します。', 'WAF が、リクエストを検査します。ログインの試行が多い IP アドレスは拒否します。', 'CloudFront が、許可したリクエストだけを、VPC オリジンで内部 ALB に送ります。', 'Firewall Manager が、WAF のないディストリビューションに、共通のウェブ ACL を自動で関連付けます。', '内部 ALB にはパブリック IP アドレスがないため、攻撃者は直接アクセスできません。'], d='''し VPC オリジンには、プライベートサブネットの ALB・NLB・EC2 を指定できます。VPC オリジンの追加料金はかかりません。
し ALB のスキームは、作成した後に変更できません。内部 ALB を新しく作成し、CloudFront のオリジンを切り替えます。
し VPC には、インターネットゲートウェイが必要です。通信の経路には使わないので、サブネットはプライベートのままです。
ほ AWS Shield Standard は、ネットワーク層とトランスポート層の一般的な DDoS 攻撃を、追加料金なしで緩和します。ログインの総当たりは検査しません。
試 「別のアカウントの ALB を、共通の CloudFront のオリジンにしたい」→ VPC オリジンを、AWS RAM でそのアカウントに共有します。
注 CloudFront に関連付けるウェブ ACL は、バージニア北部リージョン（us-east-1）で作成します。ALB のウェブ ACL は、ALB と同じリージョンです。'''),
 code=dict(title='|WAF のレートベースのルール|で、ログインの試行を制限する', sec='JSON ・ AWS WAF', cap='同じ IP アドレスから 5 分間に 100 回を超えるログインを、拒否するルール', lang='json', src='''{ "Name": "LoginRate", "Priority": 1,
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
    "CloudWatchMetricsEnabled": true } }''', marks=[(3, 'Limit', '評価期間に、1 つの IP アドレスから許可するリクエストの数です。'), (6, 'ScopeDownStatement', '/login で始まるパスへのリクエストだけを数えます。'), (12, 'Block', '始めは Count にして、正しい利用者を拒否しないことを確認します。')], d='''し 評価期間（EvaluationWindowSec）は、60・120・300・600 秒から選びます。既定は 300 秒、上限（Limit）の最小値は 10 です。
し WAF は、リクエストの数を約 10 秒ごとに確認します。上限を下回ると、拒否は自動で解除されます。
ほ 多数の IP アドレスから、漏えいしたパスワードを少しずつ試す攻撃には、アカウント乗っ取り防止（ATP）のマネージドルールグループを使います。
注 利用者と WAF の間に別のプロキシがあると、送信元はプロキシの IP アドレスになります。`FORWARDED_IP` を選び、ヘッダーの IP アドレスで数えます。'''),
 table=dict(title='|Firewall Manager のポリシー|を、対象のリソースで選ぶ', cols=['ポリシーの種類', '対象のリソース', '組織にそろえる内容'], rows=[('AWS WAF', 'CloudFront、ALB、API Gateway', 'ウェブ ACL の共通のルール'), ('Shield Advanced', 'CloudFront、ALB、Elastic IP アドレス', 'DDoS 攻撃からの保護'), ('セキュリティグループ', 'EC2、ALB、ネットワークインターフェイス', '共通のルールと、過剰なルールの検出'), ('Network Firewall', 'VPC', 'ファイアウォールと、共通のルール'), ('DNS Firewall', 'VPC', '制限するドメインのリスト')], hi=0, d='''し ポリシーの対象は、OU とリソースのタグで絞り込めます。OU を指定すると、後から追加したアカウントにも自動で適用されます。
し WAF のポリシーは、最初と最後に評価するルールグループを決めます。各アカウントは、その間に独自のルールを追加できます。
ほ CloudFormation StackSets は、同じリソースを全アカウントに作成します。後から作った ALB への関連付けは、自動になりません。
試 「使われていないセキュリティグループを、全アカウントで見つけたい」→ セキュリティグループの使用状況の監査ポリシーを使います。
注 ポリシーは、リージョンごとに作成します。CloudFront を対象にする WAF のポリシーは、グローバルを選んで作成します。'''),
 quiz=[('AWS Organizations の 60 アカウントで、公開しているすべての CloudFront と ALB に、同じ WAF のルールを適用する。新しく作成したリソースにも、自動で適用したい。運用の負担が最も少ない方法はどれか。', [('AWS Firewall Manager で組織を対象にした WAF のポリシーを作成し、自動修復を有効にする', '既存のリソースと新しいリソースの両方に、共通のルールが自動で適用されます。'), ('CloudFormation StackSets で、全アカウントに同じウェブ ACL を作成する', 'ウェブ ACL は作成できますが、新しいリソースへの関連付けは自動になりません。'), ('AWS Config のルールで WAF のない ALB を検出し、Amazon SNS で担当者に通知する', '検出と通知だけです。WAF の関連付けは、担当者の作業になります。'), ('全アカウントで AWS Shield Advanced を有効にする', 'DDoS 攻撃の検出と緩和を強化するサービスです。共通の WAF のルールを、組織に配布する機能ではありません。')], '組織の全アカウントに同じ WAF のルールを適用するときは、Firewall Manager を使います。'), ('CloudFront に WAF を関連付けたが、攻撃者が、インターネット向けの ALB の DNS 名に直接リクエストを送っている。ALB への直接のアクセスを、最も確実に防ぐ方法はどれか。', [('内部 ALB を作成し、CloudFront の VPC オリジンに指定する', 'パブリック IP アドレスがなくなり、インターネットから ALB に届く経路がありません。'), ('ALB のセキュリティグループで、CloudFront のマネージドプレフィックスリストだけを許可する', 'ほかの会社の CloudFront からも接続できます。ALB には、パブリック IP アドレスも残ります。'), ('CloudFront のオリジンアクセスコントロール（OAC）を設定する', 'OAC は、S3 や Lambda 関数 URL などのオリジンで使います。ALB には設定できません。'), ('ALB にも、CloudFront と同じウェブ ACL を関連付ける', '攻撃のリクエストは検査できますが、ALB に直接アクセスできる状態は変わりません。')], 'オリジンの ALB を公開しないときは、内部 ALB と CloudFront の VPC オリジンを使います。')]),

dict(skill='1.4.4',
 t='|デュアルスタックの VPC|で、IPv4 アドレスの不足を解消する',
 wrong='IPv4 の CIDR を追加し続ける',
 right='IPv6 を追加し、Pod で使う',
 need='Pod を増やしても IP アドレスが不足せず、IPv4 だけの取引先も、これまでどおり接続させたい',
 cmp='''
 u=users:取引先／IPv4 だけ | a-=cloudfront:Amazon CloudFront／IPv4 だけ & b+=cloudfront:Amazon CloudFront／IPv4 と IPv6 | l=alb:Application Load Balancer／内部向け | p-=eks:Amazon EKS／IPv4 の Pod & q+=eks:Amazon EKS／IPv6 の Pod
 w=users:取引先／IPv6 に対応 | . | . | s-=tag:IPv4 の空き 3%／Pod を増やせない & r+=tag:IPv6 の /64／Pod を増やせる
 [cloud] a l p s b q r
 - u>a; w>a; a>l; l>p; p>s bad
 + u>b; w>b; b>l; l>q; q>r''',
 prob='共有クラスターで 1,000 個の Pod を動かす /20 の VPC は、IPv4 アドレスの空きが 3% になり、新しい Pod を起動できない',
 key='「IP アドレスの枯渇」「IPv4 も残す」→ デュアルスタック、「外部への通信だけ」→ Egress-Only インターネットゲートウェイ',
 kw=('IPv6 だけのサブネットから、IPv4 だけの API に接続したい', 'DNS64 と、NAT ゲートウェイの NAT64', '64:ff9b::/96 を NAT ゲートウェイに送る'),
 d='''場 公開サイトは、WAF と VPC オリジンで保護できました。次は、ケース 3 で /20 に割り当て直した、加工会社の共有クラスターの VPC です。
場 IPAM のアラームで、IPv4 アドレスの空きが 3% と分かりました。取引先の半分は IPv4 だけなので、IPv6 だけにはできません。
し /20 の IPv4 アドレスは 4,096 個です。EKS Auto Mode は、Pod の IP アドレスを /28（16 個）の単位でノードに確保するため、Pod の数より多く使います。
し VPC には /56、サブネットには /64 の IPv6 の CIDR を追加します。IPv4 の CIDR は、そのまま使えます。
ほ IPv4 のまま増やす場合は、100.64.0.0/10 のセカンダリ CIDR を追加し、Pod だけを別のサブネットに配置します。
試 「Transit Gateway を通して、VPC の間でも IPv6 で通信したい」→ アタッチメントの IPv6 サポートを有効にします。既定では無効です。''',
 fig=dict(title='|IPv6 の Pod|から、外部の API に接続する', g='''
 . | . | . | e=igw:Egress-Only インターネットゲートウェイ／IPv6 の経路 | x=internet:IPv6 の API
 u=users:取引先／IPv4 と IPv6 | c=cloudfront:Amazon CloudFront／WAF で検査 | a=alb:Application Load Balancer／デュアルスタック | p=eks:Amazon EKS／IPv6 の Pod | .
 y=internet:IPv4 の API | n=nat:NAT ゲートウェイ／IPv4 の経路 | f=nfw:AWS Network Firewall／許可リスト | t=tgw:AWS Transit Gateway／ケース 4 の経路 | .
 [cloud] c a p e t f n [acct 加工会社アカウント] c a p e [vpc VPC（IPv4 と IPv6）] a p e [acct ネットワークアカウント] t f n
 u>c 1; c>a; a>p 2; p>e 3; e>x; p>t 4; t>f; f>n; n>y''', steps=['取引先は、IPv4 か IPv6 で CloudFront に接続します。CloudFront は、VPC オリジンで内部 ALB に送ります。', 'デュアルスタックの ALB が、IPv6 で Pod に送ります。Pod は、サブネットの IPv4 アドレスを使いません。', 'IPv6 の API へは、Egress-Only インターネットゲートウェイを通ります。外部からの接続は拒否されます。', 'IPv4 の API へは、ノードの IPv4 アドレスに変換して送ります。共通の Network Firewall と NAT を通ります。'], d='''し EKS の IP アドレスの種類は、クラスターの作成時だけに選べます。IPv6 の新しいクラスターを作成し、Pod を移行します。
し EKS Auto Mode の IPv6 のクラスターは、ノードごとに /80 のプレフィックスを割り当てます。IPv4 の CIDR の大きさを気にせずに、Pod を増やせます。
ほ Pod から IPv4 の API への変換は、EKS のノードが自動で行います。DNS64 と NAT64 は、IPv6 だけのサブネットの EC2 などで使います。
注 IPv6 の外部への通信は、共通の Network Firewall を通りません。DNS Firewall の許可リストで、接続できるドメインを制限します。
注 IPv6 の CIDR の追加も、ケース 3 の SCP の対象です。NetworkAdmin ロールで追加します。'''),
 code=dict(title='VPC に IPv6 を追加し、|IPv6 の EKS クラスター|を作成する', sec='CloudFormation ・ Amazon EKS', cap='VPC に IPv6 の CIDR と外部への経路を追加し、IPv6 の EKS クラスターを作成するテンプレート', lang='yaml', src='''
Ipv6Block:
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
SharedClusterV6:
  Type: AWS::EKS::Cluster
  Properties:
    RoleArn: !GetAtt ClusterRole.Arn
    ResourcesVpcConfig: { SubnetIds: !Ref DualStackSubnets }
    KubernetesNetworkConfig: { IpFamily: ipv6 }
# EKS Auto Mode の設定（ComputeConfig など）は省略''', marks=[(3, 'AmazonProvidedIpv6', '既存の VPC に、/56 の IPv6 の CIDR を追加します。'), (12, 'EgressOnlyInternetGatewayId', '外部への IPv6 の通信と、その戻りの通信だけを許可します。'), (18, 'IpFamily', 'Pod と Service に、IPv6 アドレスを割り当てます。')], d='''し サブネットには、/64 の CIDR と、IPv6 アドレスを自動で割り当てる設定（AssignIpv6AddressOnCreation）を追加します。
し IPv6 の CIDR も、IPAM のプールから割り当てられます。組織で連続した範囲を使うと、経路と許可リストを集約できます。
ほ インターネットゲートウェイを ::/0 の宛先にすると、外部からの接続も届く経路になります。公開する ALB のサブネットだけで使います。
注 Amazon が割り当てる IPv6 アドレスは、グローバルに一意なアドレスです。プライベートサブネットかどうかは、経路で決まります。'''),
 table=dict(title='IPv6 への移行を、|5 つの段階|で進める', cols=['段階', '設定すること', '確認すること'], rows=[('1. VPC とサブネット', 'VPC に /56、サブネットに /64 を追加する', 'セキュリティグループとネットワーク ACL の IPv6 のルール'), ('2. 公開サイト', 'CloudFront と ALB をデュアルスタックにする', 'DNS の AAAA レコードと、WAF の IP セット'), ('3. アプリ', 'IPv6 の EKS クラスターに Pod を移行する', 'ログや許可リストの、IP アドレスの形式'), ('4. 外部への通信', 'Egress-Only インターネットゲートウェイを使う', 'IPv4 だけに対応する接続先の一覧'), ('5. IPv4 の削減', 'IPv6 だけのサブネットを増やす', 'VPC フローログに残る IPv4 の通信')], hi=2, d='''し 利用者が IPv6 で接続を始めるのは、DNS に AAAA レコードを登録した後です。経路とルールの設定が終わってから登録します。
し WAF の IP セットは、IPv4 用と IPv6 用を別に作成します。IPv4 の拒否リストは、IPv6 の利用者には適用されません。
ほ IPv6 だけのサブネットは、IPv4 アドレスを使いません。デュアルスタックは、IPv4 の空きも必要です。
試 「IPv4 の利用者に影響を与えずに、IPv6 の公開を始めたい」→ ALB の IP アドレスタイプをデュアルスタックに変更します。A レコードは残ります。'''),
 quiz=[('プライベートサブネットの EC2 に、IPv6 アドレスだけを割り当てた。外部の IPv6 の API を呼び出せるようにし、外部から始まる接続は拒否したい。どうするか。', [('Egress-Only インターネットゲートウェイを作成し、::/0 の経路を追加する', 'VPC から始めた IPv6 の通信と、その戻りだけを許可します。'), ('インターネットゲートウェイを作成し、::/0 の経路を追加する', 'IPv6 アドレスはグローバルに一意なので、外部から始まる接続も届く経路になります。'), ('NAT ゲートウェイを作成し、::/0 の経路を追加する', 'NAT ゲートウェイが変換できるのは、IPv4 の相手との通信です。IPv6 の API への通信には使えません。'), ('サブネットの DNS64 を有効にし、64:ff9b::/96 の経路を NAT ゲートウェイに向ける', 'IPv4 だけの相手に接続するための設定です。IPv6 の API への経路は追加されません。')], 'IPv6 で外部への通信だけを許可するときは、Egress-Only インターネットゲートウェイを使います。'), ('VPC に IPv6 を追加し、インターネット向けの ALB をデュアルスタックに変更した。IPv4 の利用者は接続できるが、IPv6 の利用者は接続できない。AAAA レコードと、::/0 をインターネットゲートウェイに送る経路はある。考えられる原因はどれか。', [('ALB のセキュリティグループに、::/0 からの 443 を許可するルールがない', '0.0.0.0/0 のルールは、IPv4 だけに適用されます。IPv6 のルールを別に追加します。'), ('ターゲットグループの IP アドレスタイプが、IPv4 のままになっている', 'ALB は、IPv6 で受信したリクエストを、IPv4 のターゲットにも送れます。'), ('VPC に、Egress-Only インターネットゲートウェイを作成していない', 'VPC から外部への通信に使います。外部から ALB への通信は、インターネットゲートウェイを通ります。'), ('ALB のサブネットで、DNS64 が有効になっていない', 'VPC の中のリソースが、IPv4 だけの相手の名前を解決する設定です。外部の利用者には影響しません。')], 'IPv6 を追加するときは、セキュリティグループとネットワーク ACL にも、IPv6 のルールを追加します。')]),

dict(skill='1.4.5',
 t='|AWS Global Accelerator|で、障害時にリージョンを切り替える',
 wrong='DNS のレコードの変更で切り替える',
 right='固定の IP アドレスで切り替える',
 need='東京の障害のときに 1 分以内に大阪へ切り替え、店舗の端末の接続先は変えないようにしたい',
 cmp='''
 u=users:海外の 2 店／発注の端末 | g+=ga:AWS Global Accelerator／固定 IP アドレス 2 つ | t=alb:Application Load Balancer／東京（障害）!
 . | r-=r53:Amazon Route 53／レコードを大阪に変更 | o=alb:Application Load Balancer／大阪
 [region 東京リージョン] t [region 大阪リージョン] o
 - u>r 名前解決; u>t bad 30 分間、古い IP; r>o dash
 + u>g; g>t x; g>o''',
 prob='東京の障害で DNS のレコードを大阪に変えたが、海外の 2 店の端末は古い IP アドレスに接続し続け、30 分間発注できなかった',
 key='「固定の IP アドレス」「TCP・UDP」「DNS のキャッシュの影響を受けない」→ AWS Global Accelerator',
 kw=('取引先のファイアウォールに、接続先の IP アドレスを登録したい', 'Global Accelerator の静的 IP アドレス', 'ALB の IP アドレスは変わることがある'),
 d='''場 共有クラスターの IP アドレスは、不足しなくなりました。最後は、シンガポールとハワイの店舗が使う、受発注サービスです。
場 東京の障害で、担当者が DNS のレコードを大阪に変更しました。TTL は 60 秒でしたが、端末は古い IP アドレスを 30 分間使い続けました。
し Global Accelerator は、2 つの静的 IPv4 アドレスを、世界中のエッジロケーションから公開します。リージョンを切り替えても、IP アドレスは変わりません。
し 異常なリージョンへの通信は、1 分以内に、正常なリージョンに切り替わります。端末が DNS に問い合わせ直す必要はありません。
ほ Route 53 のフェイルオーバールーティングは、低いコストで切り替えられます。切り替わる時間は、端末とリゾルバーのキャッシュに左右されます。
ほ CloudFront は、HTTP のコンテンツのキャッシュと配信に使います。TCP・UDP の独自のプロトコルには、Global Accelerator を使います。
注 アクセラレーターごとの 1 時間あたりの料金と、転送量に応じた追加の料金がかかります。''',
 fig=dict(title='|Global Accelerator|で、正常なリージョンに通信を送る', g='''
 . | . | a=tag:東京のエンドポイントグループ／トラフィックダイヤル 100 | b=alb:Application Load Balancer／東京 | e=ecs:Amazon ECS／受発注
 u=users:海外の 2 店／発注の端末 | g=ga:AWS Global Accelerator／固定 IP アドレス 2 つ | . | . | .
 . | . | c=tag:大阪のエンドポイントグループ／トラフィックダイヤル 0 | d=alb:Application Load Balancer／大阪 | f=ecs:Amazon ECS／受発注の受付
 [cloud] g a b e c d f [acct 受発注アカウント] g a b e c d f [region 東京リージョン] a b e [region 大阪リージョン] c d f
 u>g 1; g>a 2; a>b; b>e 3; g>c 4 dash 障害時; c>d; d>f 5''', steps=['店舗の端末は、固定の 2 つの IP アドレスに接続します。通信は、最寄りのエッジロケーションに入ります。', 'エッジロケーションから AWS のネットワークを通り、東京のエンドポイントグループの ALB に届きます。', '東京の ALB が、ECS の受発注サービスにリクエストを分散します。', '東京の ALB のターゲットが異常になると、Global Accelerator が、大阪のエンドポイントグループに切り替えます。', '大阪の ALB が、ECS で動く受発注の受付にリクエストを送ります。'], d='''し ALB の正常性は、ALB のターゲットグループのヘルスチェックで判定します。エンドポイントグループの間隔やしきい値の設定は、ALB には使われません。
し 大阪のトラフィックダイヤルは 0 ですが、東京に正常なエンドポイントがなくなると、通信が送られます。
ほ 2 つのリージョンを同時に使う場合は、両方を 100 にします。利用者に最も近い、正常なリージョンに送られます。
試 「ALB のログに、利用者の IP アドレスを残したい」→ クライアント IP アドレスの保持を使います。ALB のエンドポイントでは、既定で有効です。
注 大阪で動くのは、受発注の受付だけです。在庫や決済も含めた切り替えには、データベースの複製と、大阪の処理の用意が必要です。'''),
 code=dict(title='Global Accelerator の|エンドポイントグループ|を作成する', sec='AWS CLI ・ AWS Global Accelerator', cap='東京に通信を送り、大阪を待機にする、2 つのエンドポイントグループを作成するコマンド', lang='bash', src='''
# 東京：通常はすべての通信を受信する
aws globalaccelerator create-endpoint-group \\
  --region us-west-2 \\
  --listener-arn "$LISTENER_ARN" \\
  --endpoint-group-region ap-northeast-1 \\
  --traffic-dial-percentage 100 \\
  --endpoint-configurations EndpointId="$TOKYO_ALB",Weight=128
# 大阪：東京に正常なエンドポイントがないときだけ受信する
aws globalaccelerator create-endpoint-group \\
  --region us-west-2 \\
  --listener-arn "$LISTENER_ARN" \\
  --endpoint-group-region ap-northeast-3 \\
  --traffic-dial-percentage 0 \\
  --endpoint-configurations EndpointId="$OSAKA_ALB",Weight=128''', marks=[(3, 'us-west-2', 'Global Accelerator の API は、オレゴンリージョンで呼び出します。'), (6, 'traffic-dial-percentage 100', '東京に、通信のすべてを送ります。既定の値も 100 です。'), (13, 'traffic-dial-percentage 0', '通常は、大阪に通信を送りません。')], d='''し 重み（Weight）は、同じエンドポイントグループの中の割合です。0〜255 で指定します。リージョンの間の割合は、トラフィックダイヤルで決めます。
し 1 つのリスナーに作成できるエンドポイントグループは、リージョンごとに 1 つです。エンドポイントは、ALB・NLB・EC2・Elastic IP アドレスから選びます。
ほ カスタムルーティングアクセラレーターは、特定の EC2 とポートに、利用者を割り当てます。ゲームの対戦の部屋などに使います。
注 東京を計画的に停止するときは、先に大阪のトラフィックダイヤルを 100 に、次に東京を 0 に変更します。'''),
 table=dict(title='世界の利用者の振り分けを、|問題文の条件|で選ぶ', cols=['問題文の条件', '選ぶサービスか機能', '振り分けの方法'], rows=[('固定の IP アドレス、TCP・UDP、1 分以内の切り替え', 'AWS Global Accelerator', '静的エニーキャスト IP アドレス'), ('HTTP のコンテンツを、利用者の近くでキャッシュ', 'Amazon CloudFront', 'エッジロケーションから配信'), ('レイテンシーが最も低いリージョン', 'Route 53 のレイテンシールーティング', 'DNS'), ('利用者の国や大陸ごとに決めたリージョン', 'Route 53 の位置情報ルーティング', 'DNS'), ('待機系のリージョンへの切り替え', 'Route 53 のフェイルオーバールーティング', 'DNS とヘルスチェック')], hi=0, d='''し Route 53 のヘルスチェックは、既定で 30 秒ごとに確認し、3 回続けて失敗すると異常と判定します。間隔は 10 秒にもできます。
し 地理的近接性ルーティングは、利用者とリソースの距離で振り分けます。バイアスの値で、対象の範囲を広げたり狭めたりできます。
ほ 加重ルーティングは、新しいリージョンに 5% だけ送るような、段階的な移行に使います。複数値回答ルーティングは、最大 8 つの正常なレコードを返します。
試 「ドメインのルート（minato.example）を、Global Accelerator に向けたい」→ Route 53 のエイリアスレコードです。CNAME はルートに作成できません。'''),
 quiz=[('UDP を使うゲームのサーバーを、3 つのリージョンに配置する。世界中の利用者を最も近い正常なリージョンに接続させ、接続先の IP アドレスは固定したい。どうするか。', [('Global Accelerator を作成し、各リージョンの NLB をエンドポイントに登録する', 'UDP に対応し、固定の IP アドレスのまま、近くの正常なリージョンに接続できます。'), ('CloudFront ディストリビューションを作成し、各リージョンの NLB をオリジンに登録する', 'CloudFront は HTTP の配信に使います。UDP のゲームの通信は扱えません。'), ('Route 53 のレイテンシールーティングで、各リージョンの NLB に振り分ける', '近いリージョンに振り分けられますが、接続先の IP アドレスはリージョンごとに変わります。'), ('Route 53 の複数値回答ルーティングで、各リージョンの NLB の Elastic IP アドレスを返す', '正常な IP アドレスを複数返しますが、利用者に近いリージョンは選べません。')], '固定の IP アドレスと TCP・UDP が条件のときは、Global Accelerator を使います。'), ('EU の利用者のデータは、必ず EU のリージョンで処理する規則がある。Route 53 で利用者を振り分け、EU のリージョンの障害のときも、ほかの地域には送らない。どのルーティングポリシーを使うか。', [('位置情報ルーティングで、欧州のレコードを EU のリージョンだけに設定する', '利用者のいる大陸や国で決まります。欧州のレコードを、EU のリージョンだけに向けます。'), ('地理的近接性ルーティングで、EU のリージョンのバイアスを大きくする', '距離とバイアスで決まるため、境界に近い EU の利用者が、ほかの地域に送られることがあります。'), ('レイテンシールーティングで、EU のリージョンのレコードを作成する', 'レイテンシーの低いリージョンに送ります。EU の利用者が、ほかの地域に送られることがあります。'), ('フェイルオーバールーティングで、EU をプライマリ、米国をセカンダリにする', 'EU の障害のときに、米国で処理されます。ほかの地域に送らないという条件に合いません。')], '利用者の国や大陸で、処理するリージョンを決めるときは、位置情報ルーティングを使います。')])]
SERVICES = [('tgw', 'AWS Transit Gateway', '40 の VPC と本社を接続し、環境ごとに経路を分離する'),
 ('privatelink', 'AWS PrivateLink', '会員 API だけを、CIDR が重複する取引先に公開する'),
 ('vpcsvc', 'VPC IPAM', '組織の CIDR を重複なく割り当て、使用状況を監視する'),
 ('nfw', 'AWS Network Firewall', '外部への通信を、許可したドメインだけに制限する'),
 ('waf', 'AWS WAF', '公開サイトへの HTTP リクエストを検査する'),
 ('fwm', 'AWS Firewall Manager', '全アカウントの公開サイトに、同じ WAF のルールを適用する'),
 ('igw', 'Egress-Only インターネットゲートウェイ', 'IPv6 の、外部への通信だけを許可する'),
 ('ga', 'AWS Global Accelerator', '固定の IP アドレスで、正常なリージョンに切り替える')]
SOURCES = ['https://docs.aws.amazon.com/vpc/latest/tgw/how-transit-gateways-work.html|Transit Gateway のしくみ（関連付けと伝播）',
 'https://aws.amazon.com/jp/privatelink/faqs/|AWS PrivateLink のよくある質問',
 'https://docs.aws.amazon.com/vpc/latest/ipam/scp-ipam.html|VPC IPAM：SCP で IPAM の利用を必須にする',
 'https://aws.amazon.com/blogs/networking-and-content-delivery/deployment-models-for-aws-network-firewall-transit-gateway-attachment-and-multiple-vpc-endpoints/|Network Firewall を Transit Gateway に接続する構成',
 'https://aws.amazon.com/jp/firewall-manager/faqs/|AWS Firewall Manager のよくある質問',
 'https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-vpc-origins.html|CloudFront：VPC オリジン',
 'https://docs.aws.amazon.com/eks/latest/userguide/auto-networking.html|EKS Auto Mode のネットワーク（IPv6 のクラスター）',
 'https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoint-groups-health-check-options.html|Global Accelerator：エンドポイントのヘルスチェック',
 'https://aws.amazon.com/route53/faqs/|Amazon Route 53 のよくある質問（ルーティングポリシー）']
