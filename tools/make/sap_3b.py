# -*- coding: utf-8 -*-
"""SAP-C03 分野3 その2（タスク 3.2：ネットワークとデータ転送の費用）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-3b', task='3.2', title='通信の費用の設計', part_title='分野3 その2', task_ja='費用を最適化したネットワークとデータ転送を設計する',
 hero=('通る道を変えて、', '転送の費用を下げる'), hero_sub='CloudFront・Origin Shield・VPC エンドポイント・リージョナル NAT ゲートウェイ・S3 CRR・Transit Gateway・PrivateLink',
 intro='計算の費用を下げると、請求書の 2 番目にあった「データ転送」が目立つようになりました。月 700 万円のうち、多くは、遠回りの経路と、運ぶ必要のないデータでした。このデッキでは、外に出る通信、中の通信、リージョンの間の通信の 3 つを扱います。',
 how_title='通信の費用は、|外・中・リージョンの間|で分ける',
 how=[('1. 外に出る通信', 'blue', 'cloudfront:CloudFront|近くで返す -> s3:オリジン|呼ばれる回数を減らす', ['キャッシュで、オリジンからの転送を減らします。', 'AWS のオリジンから CloudFront への転送は無料です。', '大きな応答は、圧縮して返します。']),
      ('2. 中の通信', 'purple', 'endpoint:エンドポイント|NAT を通らない -> alb:同じ AZ|近くの宛先', ['S3 と DynamoDB は、無料のゲートウェイ型を使います。', 'AZ をまたぐ通信は、往復で料金がかかります。', '大量の通信は、処理の料金がない道を選びます。']),
      ('3. リージョンの間', 'green', 's3:複製|必要なものだけ -> bedrock:推論の送り先|追加の転送料金なし', ['複製は、必要なデータだけに絞ります。', '複製の先は、安い保管にします。', 'AI の推論は、データを運ばず要求だけを送ります。'])],
 how_note='通信の費用の問題では、「1 GB あたりいくらの部品を、何回通るか」を数えます。NAT、Transit Gateway、AZ の間、インターネットの 4 つが、よく出る費用の原因です。',
 goal='遠回りをなくし、必要なデータだけを運ぶ', back='7 の間違いを直した構成',
 zones=[('外との出入り', 'blue', 1, ['①cloudfront:CloudFront|キャッシュ', '②s3:Origin Shield|オリジンを守る']),
        ('VPC の中', 'purple', 1, ['③endpoint:エンドポイント|S3・ECR', '④nat:AZ の中で通信|リージョナル NAT', '⑥tgw:経路の使い分け|ピアリング・PrivateLink']),
        ('リージョンの間', 'green', 1, ['⑤s3:複製|注文だけを大阪へ', '⑦bedrock:推論の送り先|jp. と global.'])],
 links=['a>c', 'b>d', 'c>f', 'e>g'],
 goal_note='みなと商店グループの通信の費用の完成図です。左から、外との出入り、VPC の中、リージョンの間です。番号は、このあとのケースの番号と同じです。',
 closing=('1 GB が通る部品を、', '1 つずつ数える'),
 rules=[('キャッシュで、運ぶ量を減らす', '近くで返せば、速さと費用の両方がよくなる'), ('NAT と Transit Gateway を通る量を見る', '1 GB ごとの処理の料金がかかる'), ('複製は、データごとに必要かを決める', '全部を複製すると、保管・転送・要求の 3 つが増える')],
 next='次は「分野3 その3・費用の配分と見える化」（タスク 3.3）',
 terms={'Origin Shield': 'CloudFront とオリジンの間に置く、追加のキャッシュの層', 'キャッシュヒット率': '要求のうち、オリジンに行かずにキャッシュから返せた割合', 'データ処理料金': 'NAT ゲートウェイや Transit Gateway を通ったデータの量に応じてかかる料金', 'リージョナル NAT ゲートウェイ': '1 つの NAT ゲートウェイが、使っている AZ に自動で広がる種類', 'ゲートウェイエンドポイント': 'S3 と DynamoDB に、NAT を通らずにつなぐ、料金のかからない VPC エンドポイント', 'ゾーンアフィニティ': '要求を、同じ AZ の宛先に優先して送ること', 'レプリケーション時間のコントロール': 'S3 の複製を 15 分以内に行うことを約束する機能（RTC）。追加の料金がかかる'})
CASES = [
dict(skill='3.2.1', wrong='S3 と ALB から直接配信', right='CloudFront でキャッシュする',
 need='商品画像の転送の費用を下げ、オリジンの障害のときも表示を続けたい',
 L=[('users', 'お客様', ''), ('alb', 'ALB と S3', '月 300 TB'), ('ci-warn', '転送の料金', '')], Lc=['同じ画像を何度も送る', '障害でサイトが止まる'],
 R=[('users', 'お客様', ''), ('cloudfront', '① CloudFront', '95% をキャッシュ'), ('s3', 'S3', '東京と大阪')], Rc=['オリジンの転送が 20 分の 1', '障害は大阪に切り替え'],
 prob='商品画像を S3 から直接配信し、同じ画像を 1 日に何百万回も送って、転送の料金が月 400 万円かかった',
 key='「世界や全国の利用者・同じ内容・転送の費用」→ CloudFront ＋ 長いキャッシュ ＋ 圧縮',
 kw=('同じ内容の配信の費用を下げ、速くする', 'CloudFront のキャッシュ', 'AWS のオリジンからの転送は無料'),
 story='計算の費用は、約束の買い方で下がりました。請求書を見ると、次に大きいのは転送です。通販の商品画像は、S3 から直接お客様に送っています。画像は年に数回しか変わらないのに、毎回東京の S3 から送っていました。',
 fig=dict(title='|変わる頻度|で、キャッシュの時間を分ける',
  groups=[('region', '東京', 3, 0, 4, 1), ('region2', '大阪', 3, 2, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), cf=('cloudfront', 'CloudFront', '圧縮・HTTP/3', 1, 1), p1=('ci-file', '画像', '1 年', 2, 0), p2=('ci-list', '商品の一覧', '60 秒', 2, 1), s=('s3', '画像の S3', 'OAC', 3, 0), a=('alb', 'ALB', 'VPC オリジン', 3, 1), e=('ecs', '通販アプリ', '', 4, 1), s2=('s3', '大阪の S3', '予備', 3, 2), w=('waf', 'WAF', '', 1, 0)),
  edges=[('u', 'cf', 1, ''), ('w', 'cf', None, ''), ('cf', 'p1', 2, ''), ('p1', 's', None, ''), ('cf', 'p2', 3, ''), ('p2', 'a', None, ''), ('a', 'e', None, ''), ('cf', 's2', 4, 'dash')],
  steps=['お客様に近い場所から、圧縮した応答を返します。', '画像は、名前に版の番号を入れ、1 年間キャッシュします。替えるときは、新しい名前にします。', '商品の一覧は、60 秒だけキャッシュします。それでも、オリジンの負荷は大きく下がります。', '東京の S3 がエラーを返したときは、オリジンフェイルオーバーで大阪に切り替えます。']),
 code=dict(title='|キャッシュの鍵|を、必要なものだけにする', sec='Amazon CloudFront ・ CloudFormation', cap='商品の一覧を、カテゴリごとに 60 秒キャッシュするポリシー', lang='yaml',
  src='''ListCache:
  Type: AWS::CloudFront::CachePolicy
  Properties:
    CachePolicyConfig:
      Name: list-60s
      MinTTL: 1
      DefaultTTL: 60
      MaxTTL: 300
      ParametersInCacheKeyAndForwardedToOrigin:
        EnableAcceptEncodingGzip: true
        EnableAcceptEncodingBrotli: true
        CookiesConfig: { CookieBehavior: none }
        HeadersConfig: { HeaderBehavior: none }
        QueryStringsConfig:
          QueryStringBehavior: whitelist
          QueryStrings: [ category, page ]''', marks=[(11, 'Brotli', '圧縮して送るため、転送の量が減ります。'), (12, 'none', 'Cookie を鍵に入れると、人ごとに別のキャッシュになり、ほとんど当たりません。'), (16, 'category', '結果が変わる項目だけを鍵にします。広告の計測の値は入れません。')]),
 table=dict(title='オリジンは、|内容の種類|で選ぶ', cols=['内容', 'オリジン', 'キャッシュ'], rows=[('画像・動画・JS', 'S3（OAC で直接の利用を禁止）', '長い。名前に版を入れる'), ('商品の一覧・記事', 'ALB・API Gateway（VPC オリジン）', '数秒から数分'), ('カート・会員の情報', 'ALB・API Gateway', 'しない'), ('大きなファイルの配布', 'S3', '長い。範囲の要求にも対応'), ('AWS の外のサーバー', 'カスタムオリジン', '長くして、外への往復を減らす')], hi=0),
 quiz=[('S3 の画像を全国に配信し、月 200 TB の転送がある。画像はほとんど変わらない。費用を下げ、直接の S3 の利用も禁止したい。どうするか。',
  [('CloudFront を置き、長い TTL でキャッシュし、OAC で S3 への直接のアクセスを禁止する', 'S3 から CloudFront への転送は無料で、キャッシュにより要求も減ります。'), ('S3 Transfer Acceleration を有効にする', '遠くからのアップロードを速くする機能で、追加の料金がかかります。'), ('S3 を 3 つのリージョンに複製する', '保管と転送が増え、配信の費用も残ります。'), ('EC2 に画像を置き、NLB で配信する', '転送の料金は同じで、サーバーの費用も増えます。')]),
  ('CloudFront のキャッシュヒット率が 8% しかない。内容は全員に同じである。キャッシュポリシーでは、全部の Cookie とクエリ文字列を鍵にしている。どう直すか。',
  [('結果が変わる項目だけをキャッシュの鍵に残し、Cookie を外す', '同じ内容が 1 つのキャッシュにまとまり、ヒット率が上がります。'), ('エッジロケーションの数を増やす設定にする', '利用者が場所の数を増やす設定はなく、鍵の問題も残ります。'), ('TTL を 1 秒にする', 'キャッシュがすぐに切れ、ヒット率はさらに下がります。'), ('オリジンの ALB を大きくする', 'オリジンの処理は速くなりますが、ヒット率は変わりません。')])]),

dict(skill='3.2.1', wrong='各地からオリジンに集中', right='Origin Shield でまとめる',
 need='海外にも配信し、動画の変換の費用がかかるオリジンへの要求を、最小にしたい',
 L=[('cloudfront', '各地のキャッシュ', '別々に確認'), ('ecs', '変換のオリジン', '同じ動画を 12 回'), ('ci-warn', '変換の費用', '')], Lc=['地域ごとにオリジンへ', '公開の直後に集中'],
 R=[('cloudfront', '各地のキャッシュ', ''), ('cloudfront', '② Origin Shield', '東京に 1 か所'), ('ecs', '変換のオリジン', '1 回だけ')], Rc=['変換は 1 回', '公開の直後も安定'],
 prob='新しい動画の公開のたびに、12 の地域から同じ要求が来て、変換の処理が 12 回動いている',
 key='「オリジンの処理が高い・地域が多い・ライブ配信」→ Origin Shield',
 kw=('オリジンへの重複した要求を 1 つにする', 'CloudFront Origin Shield', 'オリジンに最も近いリージョンに置く'),
 story='国内の画像の配信は、ほとんどキャッシュで返るようになりました。次に、海外の店舗向けに、料理の動画を公開しました。要求のたびに端末に合わせて変換するため、オリジンの処理の費用が高く、公開の直後に要求が集中します。',
 fig=dict(title='地域のキャッシュの後ろに、|もう 1 層|を置く',
  groups=[('n', '世界の利用者', 0, 0, 1, 2), ('region', '東京', 2, 0, 4, 2)],
  nodes=dict(a=('users', '北米', '', 0, 0), b=('users', '欧州', '', 0, 1), c=('users', 'アジア', '', 0, 2), e1=('cloudfront', '地域のキャッシュ', '', 1, 0), e2=('cloudfront', '地域のキャッシュ', '', 1, 1), e3=('cloudfront', '地域のキャッシュ', '', 1, 2), o=('cloudfront', 'Origin Shield', '同じ要求をまとめる', 2, 1), t=('ecs', '変換の処理', '', 3, 1), s=('s3', '元の動画', '', 4, 1), k=('s3', '変換の結果', '保存して再利用', 3, 2)),
  edges=[('a', 'e1', None, ''), ('b', 'e2', 1, ''), ('c', 'e3', None, ''), ('e1', 'o', None, ''), ('e2', 'o', 2, ''), ('e3', 'o', None, ''), ('o', 't', 3, ''), ('t', 's', None, ''), ('t', 'k', 4, '')],
  steps=['利用者は、最も近い場所のキャッシュを使います。', 'キャッシュにないときは、どの地域からも Origin Shield に集まります。', '同じ動画への要求は 1 つにまとめ、オリジンには 1 回だけ送ります。', '変換の結果は S3 にも残し、次からは変換しません。']),
 code=dict(title='オリジンの近くに、|Origin Shield| を置く', sec='Amazon CloudFront ・ CloudFormation の一部', cap='東京のオリジンに、追加のキャッシュの層を付けるもの', lang='yaml',
  src='''Origins:
  - Id: video-convert
    DomainName: video.internal.example.com
    OriginShield:
      Enabled: true
      OriginShieldRegion: ap-northeast-1
    CustomOriginConfig:
      OriginProtocolPolicy: https-only
      OriginSSLProtocols: [ TLSv1.2 ]
DefaultCacheBehavior:
  TargetOriginId: video-convert
  ViewerProtocolPolicy: redirect-to-https
  Compress: true
  CachePolicyId: !Ref VideoCache
PriceClass: PriceClass_200''', marks=[(6, 'ap-northeast-1', 'オリジンに最も近いリージョンを選びます。'), (14, 'VideoCache', 'キャッシュできない内容には、Origin Shield の効果はありません。'), (15, 'PriceClass_200', '使う場所を絞ると、単価の高い地域の料金を避けられます。')]),
 table=dict(title='CloudFront の料金は、|使い方|で選ぶ', cols=['選ぶもの', '料金', '向く場面'], rows=[('従量課金', '転送と要求の量', '量が大きく変わる、機能を細かく選ぶ'), ('定額プラン', '月ごとの定額（WAF・DNS なども込み）', '量が決まった範囲で、請求を読みやすくしたい'), ('割引の契約', '最低の利用量を約束', '月 10 TB 以上を長く使う'), ('料金クラス', '使う場所を絞る', '遠い地域の速さを優先しない'), ('Origin Shield', '追加の要求の料金', 'オリジンの処理が高い')], hi=1),
 quiz=[('ライブ配信で、10 の地域の利用者から同じ動画の断片の要求が来る。オリジンのパッケージャーの負荷と費用を最小にしたい。どうするか。',
  [('オリジンの近くのリージョンで、CloudFront Origin Shield を有効にする', '各地からの同じ要求をまとめ、オリジンへの要求を減らします。'), ('Global Accelerator を、オリジンの前に置く', '経路は速くなりますが、キャッシュしません。'), ('全部の地域に、パッケージャーを置く', '負荷は分かれますが、費用が 10 倍に近くなります。'), ('TTL を 0 にして、いつも最新にする', '全部の要求が、オリジンに届きます。')]),
  ('Origin Shield を有効にしたが、費用が増え、オリジンの負荷は変わらない。内容は、利用者ごとに違う会員の画面である。正しい判断はどれか。',
  [('キャッシュできない内容なので、Origin Shield を外す', '効果はキャッシュできる要求だけにあり、追加の要求の料金だけがかかります。'), ('Origin Shield のリージョンを、もう 1 つ増やす', '1 つのオリジンに指定できるのは 1 つで、キャッシュもできません。'), ('会員の画面を、1 日キャッシュする', '他人の情報を表示する危険があります。'), ('CloudFront の圧縮を無効にする', '転送の量が増えます。')])]),

dict(skill='3.2.2', wrong='S3 への通信も NAT を通す', right='VPC エンドポイントを使う',
 need='プライベートサブネットから S3・ECR・CloudWatch への通信の費用を下げたい',
 L=[('ecs', 'ECS のタスク', ''), ('nat', 'NAT ゲートウェイ', '月 80 TB'), ('s3', 'S3・ECR', '')], Lc=['1 GB ごとに処理の料金', 'NAT の料金の 9 割が S3'],
 R=[('ecs', 'ECS のタスク', ''), ('endpoint', '③ エンドポイント', 'S3 は無料'), ('s3', 'S3・ECR', '')], Rc=['S3 の処理の料金がゼロ', 'インターネットに出ない'],
 prob='NAT ゲートウェイの処理の料金が月 75 万円あり、その 9 割が、同じリージョンの S3 への通信だった',
 key='「プライベートサブネットから S3・DynamoDB」→ ゲートウェイエンドポイント（料金なし）',
 kw=('S3 への通信を、NAT を通さず無料に', 'ゲートウェイエンドポイント', 'オンプレミスからはインターフェイス型'),
 story='外への配信の費用は、下がりました。次は、VPC の中です。NAT ゲートウェイの料金が、サーバーの料金より高いアカウントが見つかりました。VPC フローログを調べると、ほとんどが S3 と ECR への通信でした。',
 fig=dict(title='宛先ごとに、|安い道|を分ける',
  groups=[('vpc', '通販の VPC', 0, 0, 2, 2)],
  nodes=dict(t=('ecs', 'ECS のタスク', '', 0, 1), g=('endpoint', 'ゲートウェイ型', '無料', 2, 0), i=('endpoint', 'インターフェイス型', '時間 ＋ 量', 2, 1), n=('nat', 'NAT', '時間 ＋ 量', 2, 2), s=('s3', 'S3・DynamoDB', '', 4, 0), e=('ecr', 'ECR・ログ', '', 4, 1), x=('internet', '外部の決済 API', '', 4, 2), f=('cloudwatch', 'フローログ', '宛先ごとの量', 0, 2)),
  edges=[('t', 'g', 1, ''), ('g', 's', None, ''), ('t', 'i', 2, ''), ('i', 'e', None, ''), ('t', 'n', 3, ''), ('n', 'x', None, ''), ('t', 'f', 4, '')],
  steps=['S3 と DynamoDB は、ゲートウェイ型を使います。時間も量も、料金がかかりません。', 'ECR とログは、インターフェイス型を使います。NAT より 1 GB の単価が低い一方、AZ ごとに時間の料金がかかります。', 'NAT には、外部の API だけが残ります。', 'フローログで、宛先ごとの量を測ってから選びます。量が少ない宛先は、NAT のままのほうが安いこともあります。']),
 code=dict(title='S3 の道を、|ルートテーブルに足す|', sec='Amazon VPC ・ CloudFormation', cap='S3 のゲートウェイ型と、ECR のインターフェイス型を作るもの', lang='yaml',
  src='''S3Gateway:
  Type: AWS::EC2::VPCEndpoint
  Properties:
    VpcId: !Ref Vpc
    VpcEndpointType: Gateway
    ServiceName: com.amazonaws.ap-northeast-1.s3
    RouteTableIds: [ !Ref RouteA, !Ref RouteC, !Ref RouteD ]
EcrDocker:
  Type: AWS::EC2::VPCEndpoint
  Properties:
    VpcId: !Ref Vpc
    VpcEndpointType: Interface
    ServiceName: com.amazonaws.ap-northeast-1.ecr.dkr
    PrivateDnsEnabled: true
    SubnetIds: [ !Ref SubnetA, !Ref SubnetC, !Ref SubnetD ]
    SecurityGroupIds: [ !Ref EndpointSg ]''', marks=[(7, 'RouteTableIds', 'S3 への道が自動で入ります。付け忘れたサブネットは、NAT を通り続けます。'), (13, 'ecr.dkr', 'イメージの本体は S3 から届くため、S3 のゲートウェイ型も必要です。'), (14, 'PrivateDns', 'アプリの宛先を変えずに使えます。')]),
 table=dict(title='出口は、|宛先と量|で選ぶ', cols=['宛先', '選ぶもの', '料金'], rows=[('同じリージョンの S3・DynamoDB', 'ゲートウェイエンドポイント', 'なし'), ('そのほかの AWS のサービス（量が多い）', 'インターフェイスエンドポイント', '時間 ＋ 量（NAT より低い）'), ('インターネット（IPv4）', 'NAT ゲートウェイ', '時間 ＋ 量'), ('インターネット（IPv6）', 'エグレス専用インターネットゲートウェイ', '処理の料金なし'), ('オンプレミスから S3', 'S3 のインターフェイスエンドポイント', '時間 ＋ 量')], hi=0),
 quiz=[('プライベートサブネットの EC2 が、同じリージョンの S3 から毎日 5 TB を読む。NAT ゲートウェイの料金が高い。最も安い方法はどれか。',
  [('S3 のゲートウェイエンドポイントを作り、ルートテーブルに関連付ける', '時間の料金も、量の料金もかかりません。'), ('S3 のインターフェイスエンドポイントを作る', 'NAT より安くなりますが、時間と量の料金がかかります。'), ('NAT ゲートウェイを、NAT インスタンスに変える', '運用と可用性の問題が増え、EC2 の料金もかかります。'), ('EC2 をパブリックサブネットに移す', '処理の料金は減りますが、安全性が下がり、IPv4 アドレスの料金もかかります。')]),
  ('S3 のゲートウェイエンドポイントを作ったが、1 つの AZ のサブネットだけ、NAT の処理の量が減らない。原因はどれか。',
  [('そのサブネットのルートテーブルが、エンドポイントに関連付けられていない', 'ゲートウェイ型は、ルートテーブルごとに道を入れる必要があります。'), ('S3 のバケットが暗号化されている', '暗号化は、経路に影響しません。'), ('その AZ に、S3 がない', 'S3 はリージョンのサービスで、AZ を選びません。'), ('エンドポイントは、1 つの VPC で 1 つの AZ だけに使える', 'ゲートウェイ型に、AZ の制限はありません。')])]),

dict(skill='3.2.2', wrong='AZ をまたぐ通信を気にしない', right='同じ AZ を優先して通信',
 need='可用性は 3 つの AZ のまま、AZ の間の転送の費用を下げたい',
 L=[('ecs', 'アプリ', 'AZ a'), ('msk', 'Kafka・キャッシュ', 'AZ c・d'), ('nat', 'NAT は 1 台', 'AZ a だけ')], Lc=['読み取りの 2/3 が別の AZ', 'AZ a の障害で全停止'],
 R=[('ecs', 'アプリ', '各 AZ'), ('msk', '同じ AZ から読む', ''), ('nat', '④ リージョナル NAT', '各 AZ に自動')], Rc=['AZ の間の転送が 7 割減', 'NAT の設定が 1 つ'],
 prob='費用を減らそうと NAT を 1 台にしたため、AZ をまたぐ転送が増え、AZ の障害では全部が外に出られない',
 key='「AZ の間の転送を減らす」→ 同じ AZ から読む。「各 AZ の NAT を簡単に」→ リージョナル NAT ゲートウェイ',
 kw=('同じ AZ の複製から読み、転送を減らす', 'ラックアウェアネス・AZ アフィニティ', '書き込みは可用性のため AZ をまたぐ'),
 story='S3 への通信は、無料になりました。残る中の通信は、AZ をまたぐものです。以前、担当者が費用を減らすために NAT を 1 台にしました。NAT の時間の料金は減りましたが、AZ をまたぐ転送が増え、障害に弱くなっていました。',
 fig=dict(title='読み取りは、|同じ AZ の中|で終わらせる',
  groups=[('n', 'AZ a', 1, 0, 1, 2), ('n', 'AZ c', 2, 0, 2, 2), ('n', 'AZ d', 3, 0, 3, 2)],
  nodes=dict(l=('nlb', 'NLB', 'AZ 間の分散なし', 0, 0), a=('ecs', 'アプリ', '', 1, 0), b=('ecs', 'アプリ', '', 2, 0), c=('ecs', 'アプリ', '', 3, 0), k1=('msk', 'Kafka', 'リーダー', 1, 1), k2=('msk', 'Kafka', '複製', 2, 1), k3=('msk', 'Kafka', '複製', 3, 1), n=('nat', 'リージョナル NAT', '', 2, 2), x=('internet', '外部の API', '', 4, 2)),
  edges=[('l', 'a', 1, ''), ('a', 'k1', None, ''), ('b', 'k2', 2, ''), ('c', 'k3', None, ''), ('k1', 'k2', 3, ''), ('k2', 'k3', None, ''), ('k2', 'n', None, 'dash'), ('n', 'x', 4, '')],
  steps=['入口で受けた AZ の中で処理します。各 AZ の台数をそろえ、偏りを防ぎます。', 'Kafka は、同じ AZ の複製から読みます。', '複製の書き込みは、AZ をまたぎます。障害に備えるため、ここは減らしません。', 'リージョナル NAT ゲートウェイは、使っている AZ に自動で広がり、同じ AZ から外に出ます。']),
 code=dict(title='NAT を、|1 つの設定で全 AZ|に広げる', sec='Amazon VPC・Amazon MSK ・ AWS CLI と設定', cap='リージョナル NAT を作り、Kafka の読み取りを同じ AZ にするもの', lang='bash',
  src='''# 使っている AZ に自動で広がる NAT ゲートウェイ
aws ec2 create-nat-gateway \\
  --vpc-id "$VPC_ID" --availability-mode regional

# 全サブネットで、同じ ID を既定のルートにする
aws ec2 create-route --route-table-id "$PRIVATE_RT" \\
  --destination-cidr-block 0.0.0.0/0 \\
  --nat-gateway-id "$NAT_ID"

# Kafka：ブローカーの設定（MSK）
#   replica.selector.class=
#     org.apache.kafka.common.replica.RackAwareReplicaSelector
# Kafka：コンシューマーの設定（AZ の ID を入れる）
#   client.rack=apne1-az4''', marks=[(3, 'regional', '新しい AZ を使い始めると、自動で広がります。広がるまで最大 60 分かかることがあります。'), (8, 'NAT_ID', 'AZ ごとのルートテーブルを作る必要がありません。'), (14, 'client.rack', '名前ではなく AZ の ID を使います。名前は、アカウントごとに指す場所が違うためです。')]),
 table=dict(title='AZ の間の転送を、|減らす所と残す所|に分ける', cols=['通信', '判断', '方法'], rows=[('アプリからキャッシュの読み取り', '減らす', '同じ AZ のレプリカから読む'), ('Kafka の読み取り', '減らす', 'ラックアウェアネス'), ('EKS のサービスどうし', '減らす', 'トポロジーを考えた経路の設定'), ('データベースの同期の複製', '残す', 'マルチ AZ の可用性に必要'), ('ALB から宛先', '場合による', '偏りが出ないときだけ、AZ の間の分散を止める')], hi=0),
 quiz=[('3 つの AZ の EKS で、マイクロサービスの間の転送の料金が月 200 万円ある。可用性を保ちながら減らすには、どうするか。',
  [('各 AZ に十分な Pod を置き、同じ AZ の宛先を優先する設定にする', '同じ AZ の中の通信は無料で、障害のときは別の AZ に送れます。'), ('全部の Pod を 1 つの AZ に置く', '転送はなくなりますが、AZ の障害で止まります。'), ('NAT ゲートウェイを通すようにする', '処理の料金が、さらに増えます。'), ('Pod の間を、パブリック IP で通信させる', '同じリージョンでも、料金がかかります。')]),
  ('3 つの AZ に、AZ ごとの NAT ゲートウェイとルートテーブルがある。AZ を増やすたびに設定を忘れ、別の AZ を通る通信が出る。可用性を保ち、運用を減らすには、どうするか。',
  [('リージョナル NAT ゲートウェイに切り替え、全サブネットで同じ ID を使う', '使っている AZ に自動で広がり、同じ AZ の中から外に出ます。'), ('NAT ゲートウェイを 1 台にまとめる', 'AZ の間の転送が増え、その AZ の障害で止まります。'), ('NAT ゲートウェイをすべて消す', 'プライベートサブネットから、外部の API を使えなくなります。'), ('Transit Gateway を NAT の代わりにする', 'アドレスの変換はできず、処理の料金もかかります。')])]),

dict(skill='3.2.3', wrong='全データを大阪に複製', right='必要なものを、必要な速さで',
 need='大阪への災害対策を保ちながら、複製の費用を減らしたい',
 L=[('s3', '全バケット', '600 TB'), ('dynamodb', '全 80 表', 'グローバルテーブル'), ('s3', '大阪', '標準の保管')], Lc=['作り直せるデータも複製', '書き込みの料金が 2 倍'],
 R=[('ci-list', '重要さの分類', ''), ('s3', '⑤ 注文だけ複製', '90 TB'), ('s3', '大阪', '安い保管')], Rc=['費用は 5 分の 1', '必要なものは 15 分以内'],
 prob='縮小した画像や一時ファイルまで、全 600 TB を大阪の標準の保管に複製し、月 350 万円かかっていた',
 key='「複製の費用」→ 接頭辞とタグで絞る ＋ 複製の先のストレージクラスを下げる',
 kw=('複製の対象と保管を絞る', 'S3 CRR のフィルターとストレージクラス', '15 分の約束が必要なときだけ RTC'),
 story='VPC の中の通信は、3 割まで減りました。次は、大阪への複製です。災害対策の担当者は「全部あれば安心」と考え、全部のバケットと表を複製していました。元の画像から作り直せる縮小の画像まで入っていました。',
 fig=dict(title='|作り直せるか・何分失えるか|で決める',
  groups=[('region', '東京', 0, 0, 2, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(o=('dynamodb', '注文の表', '', 1, 0), i=('s3', '元の画像', '', 1, 1), t=('s3', '縮小の画像', '作り直せる', 1, 2), a=('ecs', '通販アプリ', '', 0, 0), o2=('dynamodb', '注文の複製', 'グローバルテーブル', 3, 0), i2=('s3', '複製', 'Glacier IR', 3, 1), l=('lambda', '作り直す手順', '復旧のとき', 4, 2), v=('dynamodb', '閲覧の履歴', 'バックアップだけ', 0, 1), b=('backup', 'バックアップ', '1 日 1 回', 4, 1)),
  edges=[('a', 'o', None, ''), ('o', 'o2', 1, ''), ('i', 'i2', 2, ''), ('t', 'l', 3, 'dash'), ('v', 'b', 4, 'dash')],
  steps=['注文は、グローバルテーブルで複製します。複製の書き込みの料金を払う価値があります。', '元の画像は、対象を絞って複製し、大阪では安い保管にします。', '縮小の画像は、複製しません。復旧のときに、元の画像から作り直します。', '閲覧の履歴は、1 日 1 回のバックアップだけを大阪に送ります。']),
 code=dict(title='|元の画像だけ|を、安い保管に複製する', sec='Amazon S3 ・ CloudFormation の一部', cap='originals/ だけを、大阪の Glacier Instant Retrieval に送るもの', lang='yaml',
  src='''ReplicationConfiguration:
  Role: !GetAtt ReplicationRole.Arn
  Rules:
    - Id: originals-to-osaka
      Status: Enabled
      Priority: 1
      Filter:
        Prefix: originals/
      DeleteMarkerReplication: { Status: Disabled }
      Destination:
        Bucket: arn:aws:s3:::minato-images-osaka
        StorageClass: GLACIER_IR
        EncryptionConfiguration:
          ReplicaKmsKeyID: !Ref OsakaKeyArn
      SourceSelectionCriteria:
        SseKmsEncryptedObjects: { Status: Enabled }''', marks=[(8, 'originals/', '縮小の画像の thumbs/ は、対象になりません。'), (9, 'Disabled', '東京での削除を、大阪に伝えません。誤った削除に備えます。'), (12, 'GLACIER_IR', 'めったに読まない予備なので、安い保管にします。読むときは、すぐに取り出せます。')]),
 table=dict(title='複製の方法は、|失える時間|で選ぶ', cols=['失える時間', '選ぶもの', '費用'], rows=[('0（1 件も失えない）', 'DynamoDB の MRSC・Aurora DSQL', '複製の数だけ書き込みの料金。書き込みも遅くなる'), ('数秒', 'グローバルテーブル（MREC）・Aurora Global Database', '書き込みごとに複製の料金'), ('15 分以内の約束', 'S3 CRR ＋ RTC', '量に応じて追加'), ('1 日', 'AWS Backup の別リージョンへのコピー', '保管と転送'), ('作り直せる', '複製しない。手順だけを保存', 'なし')], hi=3),
 quiz=[('S3 のデータレイク 400 TB を災害対策で大阪に複製している。監査で必要なのは raw/ の 60 TB だけで、ほかは raw/ から作り直せる。読むのは年 1 回以下で、復元は数時間待てる。費用を最小にするには、どうするか。',
  [('raw/ だけを複製するルールにし、複製の先を Glacier Flexible Retrieval にする', '転送と保管の両方が減り、数時間の復元の条件にも合います。'), ('全部を複製し、複製の先を標準のまま残す', '作り直せるデータの費用が残ります。'), ('RTC を有効にする', '15 分の約束の追加の料金がかかり、条件に必要ありません。'), ('複製をやめ、バージョニングだけにする', '東京のリージョンの障害に備えられません。')]),
  ('DynamoDB の 50 の表を、すべて 3 つのリージョンのグローバルテーブルにしている。大部分は、1 つのリージョンの分析用で、失っても 1 日前に戻せばよい。どうするか。',
  [('重要な表だけをグローバルテーブルに残し、ほかは AWS Backup で別のリージョンに 1 日 1 回コピーする', '複製の書き込みと、2 つの複製の保管の料金を減らせます。'), ('全部の表を、プロビジョンドキャパシティにする', '複製の書き込みの数は変わりません。'), ('グローバルテーブルを、5 つのリージョンに増やす', '書き込みと保管の料金が、さらに増えます。'), ('全部の表の TTL を 1 日にする', '必要なデータまで消えます。')])]),

dict(skill='3.2.4', wrong='全部 Transit Gateway を通す', right='量の多い経路を分ける',
 need='40 の VPC の接続の運用は簡単なまま、処理の料金を下げたい',
 L=[('vpcsvc', '分析の VPC', '月 500 TB'), ('tgw', 'Transit Gateway', '1 GB ごとに課金'), ('vpcsvc', 'データの VPC', '')], Lc=['2 つの VPC の間が 9 割', '処理の料金だけで月 150 万円'],
 R=[('vpcsvc', '分析の VPC', ''), ('ci-branch', '⑥ ピアリング', '処理の料金なし'), ('vpcsvc', 'データの VPC', '')], Rc=['大量の経路だけ直接', 'ほかは Transit Gateway'],
 prob='2 つの VPC の間の月 500 TB の通信が Transit Gateway を通り、処理の料金が月 150 万円かかっている',
 key='「2 つの VPC の間の大量の通信・費用」→ VPC ピアリング。「1 つのサービスだけ公開」→ PrivateLink',
 kw=('2 つの VPC の間で、大量に通信する', 'VPC ピアリング', '同じ AZ なら転送も無料'),
 story='複製の費用は、5 分の 1 になりました。Transit Gateway は、40 の VPC の経路の管理を簡単にしてくれました。一方で、1 GB ごとの処理の料金がかかります。調べると、通信の 9 割は、分析とデータの 2 つの VPC の間でした。',
 fig=dict(title='|多い経路だけ|、直接つなぐ',
  groups=[('acct', 'ネットワークアカウント', 2, 0, 2, 2)],
  nodes=dict(a=('vpcsvc', '分析の VPC', '', 0, 0), d=('vpcsvc', 'データの VPC', '', 4, 0), p=('ci-branch', 'VPC ピアリング', '500 TB', 2, 0), t=('tgw', 'Transit Gateway', '38 の VPC', 2, 1), v=('vpcsvc', 'ほかの VPC', '', 0, 1), o=('onprem', '本社', 'Direct Connect', 4, 1), s=('privatelink', 'PrivateLink', '決済の API', 2, 2), k=('vpcsvc', '加盟店の VPC', 'アドレスが重なる', 0, 2), n=('nlb', '決済の NLB', '', 4, 2)),
  edges=[('a', 'p', 1, ''), ('p', 'd', None, ''), ('v', 't', 2, ''), ('t', 'o', None, ''), ('k', 's', 3, ''), ('s', 'n', None, '')],
  steps=['通信の多い 2 つの VPC は、ピアリングで直接つなぎます。処理の料金がなく、同じ AZ の中なら転送も無料です。', 'ほかの VPC と本社は、Transit Gateway のままです。経路の管理が簡単です。', '加盟店には、決済の API だけを PrivateLink で公開します。アドレスが重なっていても使えます。']),
 code=dict(title='より細かいルートで、|ピアリングを優先|する', sec='Amazon VPC ・ CloudFormation', cap='データの VPC への通信だけを、直接の接続に送るもの', lang='yaml',
  src='''AnalyticsToData:
  Type: AWS::EC2::VPCPeeringConnection
  Properties:
    VpcId: !Ref AnalyticsVpc
    PeerVpcId: !Ref DataVpcId
    PeerOwnerId: "444455556666"
    PeerRoleArn: arn:aws:iam::444455556666:role/accept-peering
DirectRoute:
  Type: AWS::EC2::Route
  Properties:
    RouteTableId: !Ref AnalyticsRt
    DestinationCidrBlock: 10.40.0.0/16
    VpcPeeringConnectionId: !Ref AnalyticsToData
OtherRoute:
  Type: AWS::EC2::Route
  Properties:
    RouteTableId: !Ref AnalyticsRt
    DestinationCidrBlock: 10.0.0.0/8
    TransitGatewayId: !Ref Tgw''', marks=[(12, '10.40.0.0/16', '範囲の狭いルートが優先されます。データの VPC だけがピアリングを通ります。'), (18, '10.0.0.0/8', 'ほかの VPC と本社は、Transit Gateway を通ります。')]),
 table=dict(title='VPC の接続を、|数と量|で選ぶ', cols=['選ぶもの', '料金', '向く場面'], rows=[('VPC ピアリング', '接続は無料。AZ 間の転送だけ', '少ない数の VPC で、通信が多い'), ('Transit Gateway', '接続の時間 ＋ 1 GB ごと', '多くの VPC と本社をつなぐ'), ('PrivateLink', 'エンドポイントの時間 ＋ 1 GB ごと', '1 つのサービスだけを公開する'), ('VPC の共有（RAM）', '追加の料金なし', '同じ組織で、VPC を増やさない'), ('VPC Lattice', 'サービスの時間・量・要求', 'サービスごとの認可も必要')], hi=0),
 quiz=[('同じリージョンの 2 つの VPC の間で、毎月 800 TB を転送する。ほかの VPC との接続は不要で、アドレスは重なっていない。最も安い方法はどれか。',
  [('VPC ピアリングでつなぎ、できるだけ同じ AZ の中で通信する', '接続と処理の料金がなく、同じ AZ の中の転送も無料です。'), ('Transit Gateway でつなぐ', '800 TB の処理の料金がかかります。'), ('PrivateLink でつなぐ', 'エンドポイントの時間と、1 GB ごとの料金がかかります。'), ('NAT ゲートウェイを通して、パブリック IP でつなぐ', 'NAT の処理と転送の料金がかかります。')]),
  ('30 の VPC に、それぞれ SSM・ECR・CloudWatch など 10 種類のインターフェイスエンドポイントを 3 AZ で作り、時間の料金が大きい。通信の量は少ない。どう減らすか。',
  [('共有サービスの VPC にエンドポイントを集め、Transit Gateway と Route 53 のプロファイルで共用する', '900 の接続口を 30 に減らせます。量が少ないため、Transit Gateway の処理の料金は小さく済みます。'), ('エンドポイントを消し、全部の通信をパブリックサブネットに移す', '安全性の条件を満たせなくなります。'), ('VPC ごとのエンドポイントを、6 つの AZ に増やす', '時間の料金が 2 倍になります。'), ('S3 のゲートウェイエンドポイントを増やす', 'S3 と DynamoDB だけの機能で、ほかのサービスには使えません。')])]),

dict(skill='3.2.5', wrong='AI のためにデータを海外へ複製', right='要求だけを送る',
 need='別のリージョンのモデルの容量も使い、データの転送と複製の費用は増やしたくない',
 L=[('s3', '文書 80 TB', '東京'), ('s3', '複製', '米国'), ('bedrock', '米国のモデル', '')], Lc=['80 TB の転送と保管', '検索も海外を往復'],
 R=[('s3', '文書 80 TB', '東京だけ'), ('bedrock', '⑦ 推論プロファイル', '要求だけ送る'), ('bedrock', '別リージョンの容量', '')], Rc=['追加の転送の料金なし', 'データの置き場は 1 つ'],
 prob='混雑を避けるため、80 TB の文書と検索の索引を米国に複製し、転送と保管で月 250 万円増えた',
 key='「混雑に備える・データは動かさない」→ クロスリージョン推論（料金は呼び出し元の単価）',
 kw=('別リージョンの推論の容量を使う', 'クロスリージョン推論', 'データの複製も、経路の設定も要らない'),
 story='最後は、生成 AI の通信です。商品の質問に答えるアプリは、混雑のときに東京のモデルの制限に当たりました。担当者は、米国にも同じ環境を作り、文書と索引を全部コピーしました。ところが、必要だったのは、モデルの容量だけでした。',
 fig=dict(title='データは東京に残し、|推論だけ|を分ける',
  groups=[('region', '東京', 0, 0, 2, 2), ('region2', '大阪ほか', 4, 0, 4, 2)],
  nodes=dict(a=('ecs', '質問のアプリ', '', 0, 1), k=('s3vectors', '検索の索引', '東京だけ', 1, 0), s=('s3', '文書', '80 TB', 0, 0), e=('endpoint', 'エンドポイント', 'NAT を通らない', 1, 1), p=('bedrock', '推論プロファイル', 'jp. か global.', 2, 1), m1=('bedrock', '東京のモデル', '', 2, 0), m2=('bedrock', '大阪のモデル', '', 4, 1), c=('s3', '結果', '必要な分だけ', 0, 2), w=('cloudwatch', '費用と遅れ', '', 2, 2)),
  edges=[('s', 'k', None, ''), ('a', 'k', 1, ''), ('a', 'e', 2, ''), ('e', 'p', None, ''), ('p', 'm1', None, ''), ('p', 'm2', 3, ''), ('a', 'c', None, ''), ('p', 'w', 4, '')],
  steps=['検索は、東京の索引で行います。上位の数件だけを選びます。', '選んだ文と質問だけを、VPC エンドポイントを通して送ります。', '空いているリージョンで推論します。AWS のネットワークを通り、追加の転送の料金はかかりません。', '料金は、呼び出した東京の単価です。費用と、応答の時間を確かめます。']),
 code=dict(title='|推論プロファイル|に、費用のタグを付ける', sec='Amazon Bedrock ・ AWS CLI', cap='システムのプロファイルを元に、部門の費用を分けられるものを作る', lang='bash',
  src='''aws bedrock create-inference-profile \\
  --inference-profile-name shop-qa-jp \\
  --model-source copyFrom="$JP_PROFILE_ARN" \\
  --tags key=CostCenter,value=shop key=App,value=qa

# アプリは、作ったプロファイルの ARN を modelId に指定する
aws bedrock-runtime converse \\
  --model-id "$SHOP_PROFILE_ARN" \\
  --messages file://question.json

# どのリージョンで処理したかを、CloudTrail の記録で確かめる
#   additionalEventData.inferenceRegion = ap-northeast-3''', marks=[(3, 'copyFrom', '複数のリージョンに送るプロファイルを元にします。'), (4, 'CostCenter', '次のデッキで扱う、費用の配分に使うタグです。'), (12, 'inferenceRegion', 'データの場所の条件に合うかも、ここで確かめられます。')]),
 table=dict(title='AI の通信の費用を、|運ぶもの|で減らす', cols=['運ぶもの', '減らす方法'], rows=[('モデルへの要求', 'クロスリージョン推論（追加の転送の料金なし）'), ('検索で見つけた文書', '再ランクで上位の数件に絞る'), ('学習のデータ', '学習するリージョンを、データのある所に合わせる'), ('画像や動画の入力', '送る前に、必要な大きさに縮める'), ('Bedrock への経路', 'NAT でなくインターフェイスエンドポイント')], hi=0),
 quiz=[('東京の Bedrock のモデルが、混雑で制限に当たる。元のデータは東京に置いたまま、費用と運用を増やさずに処理量を増やしたい。処理は世界のどこでもよい。どうするか。',
  [('global. の推論プロファイルを指定して呼び出す', '要求だけが空いているリージョンに送られ、複製も経路の設定も要りません。'), ('米国に VPC と S3 を作り、データを複製する', '転送・保管・運用が増えます。'), ('VPC ピアリングで、米国の VPC とつなぐ', '経路ができるだけで、要求の振り分けは自分で作る必要があります。'), ('東京で、GPU の EC2 を一日中動かす', '混雑していない時間の費用もかかります。')]),
  ('SageMaker AI の学習を、GPU が安いバージニア北部で行う案がある。学習のデータ 200 TB は東京にあり、毎週 3 割が変わる。最初に確かめることはどれか。',
  [('毎週の転送と二重の保管の費用を足しても、GPU の差額より安いか', '毎週約 60 TB のリージョン間の転送がかかるため、合計で比べます。データの場所の条件も確かめます。'), ('GPU の単価だけを比べ、安いほうに決める', '転送と保管の費用が抜けています。'), ('推論プロファイルで、学習を海外に送れるか', '推論プロファイルは、モデルの呼び出しのためのもので、学習には使えません。'), ('CloudFront で、学習のデータをキャッシュできるか', '毎週変わる大量のデータの学習には向きません。')])]),
]
SERVICES = [('cloudfront', 'Amazon CloudFront', '近くのキャッシュから返し、転送を減らす'), ('endpoint', 'VPC エンドポイント', 'AWS のサービスへ、NAT を通らずにつなぐ'), ('nat', 'NAT ゲートウェイ', 'プライベートサブネットから外に出る。リージョナルは全 AZ に広がる'), ('s3', 'S3 クロスリージョンレプリケーション', '条件を絞って、別のリージョンに複製する'), ('dynamodb', 'DynamoDB グローバルテーブル', '表を複数のリージョンに複製する'), ('tgw', 'AWS Transit Gateway', '多くの VPC と本社をつなぐ。1 GB ごとの料金'), ('privatelink', 'AWS PrivateLink', '1 つのサービスだけを公開する'), ('bedrock', 'クロスリージョン推論', '要求だけを、空いているリージョンに送る')]
SOURCES = [D + x for x in ('AmazonCloudFront/latest/DeveloperGuide/ConfiguringCaching.html|CloudFront：キャッシュと可用性', 'AmazonCloudFront/latest/DeveloperGuide/origin-shield.html|CloudFront：Origin Shield', 'PricingPlanManager/latest/UserGuide/plans.html|AWS の定額プラン', 'vpc/latest/privatelink/gateway-endpoints.html|VPC：ゲートウェイエンドポイント', 'vpc/latest/userguide/nat-gateways-regional.html|VPC：リージョナル NAT ゲートウェイ', 'AmazonS3/latest/userguide/replication.html|S3：レプリケーション', 'amazondynamodb/latest/developerguide/global-tables-billing.html|DynamoDB：グローバルテーブルの料金', 'vpc/latest/peering/what-is-vpc-peering.html|VPC ピアリングの概要', 'bedrock/latest/userguide/cross-region-inference.html|Bedrock：クロスリージョン推論')] + ['https://aws.amazon.com/vpc/pricing/|Amazon VPC の料金']
