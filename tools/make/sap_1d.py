# -*- coding: utf-8 -*-
"""SAP-C03 分野1 その4（タスク 1.3：ハイブリッドクラウドの統合）の原稿。"""
META = dict(id='sap-1d',
 task='1.3',
 title='ハイブリッド接続の設計',
 part_title='分野1 その4',
 task_ja='ハイブリッドクラウドの統合パターンを設計する',
 hero=('社内と AWS を、', '止まらない線でつなぐ'),
 hero_sub='AWS\xa0Direct\xa0Connect・Site-to-Site\xa0VPN・AWS\xa0Transit\xa0Gateway・AWS\xa0DataSync・S3\xa0File\xa0Gateway・Amazon\xa0MQ・Route\xa053\xa0VPC\xa0Resolver・EKS\xa0Hybrid\xa0Nodes',
 intro='AI のアプリに、本社の在庫も必要になりました。本社・3 つの倉庫・工場と AWS を接続する、回線・データの連携・名前解決・実行場所を、7 つのケースで設計します。',
 how_title='ハイブリッド構成は、|接続 → データ連携 → 実行場所|の順に設計する',
 how=[('1. 接続', 'blue', 'onprem:本社データセンター|専用線 4 本 -> tgw:AWS Transit Gateway|8 つの VPC', ['本社は、2 拠点に専用線を 2 本ずつ接続します。', '倉庫は、VPN で先に接続します。', '専用線の停止は、BGP の経路で切り替えます。']), ('2. データ連携', 'purple', 'onprem:社内のシステム|NFS・SMB・JMS -> s3:Amazon S3|写真と伝票', ['ファイルは、DataSync で差分を同期します。', '倉庫のアプリは、S3 File Gateway を使います。', '基幹システムは、Amazon MQ で連携します。']), ('3. 名前解決と実行場所', 'green', 'r53:VPC Resolver|双方向の転送 -> eks:EKS Hybrid Nodes|工場で実行', ['社内と VPC の間で、DNS の問い合わせを転送します。', '10 ミリ秒以内の判定は、工場で実行します。', '工場のサーバーも、東京の EKS で管理します。'])],
 goal='本社を 4 本の専用線で接続し、名前解決を統一した構成',
 back='7 つの間違いを直した構成',
 closing=('社内のアプリを変更せず、', '冗長な回線で連携する'),
 rules=[('99.99% は、2 拠点に専用線を 2 本ずつ', '別々の AWS デバイスに終端し、BGP で切り替える'), ('既存のアプリは、接続先だけを変更する', 'S3 File Gateway と Amazon MQ に接続する'), ('DNS は、問い合わせの向きで選ぶ', '社内からはインバウンド、VPC からはアウトバウンド')],
 next='次は「分野1 その5・ネットワークの設計」（タスク 1.4）',
 terms={'ルーター': '宛先に応じてパケットを転送するネットワーク機器', 'hosts ファイル': 'ホスト名と IP アドレスの対応を書く、サーバーの中のファイル', 'BGP': 'ネットワークの間で、宛先までの経路の情報を交換するルーティングプロトコル', 'BFD': '双方向転送検出。隣の機器との間で短い間隔の確認を行い、障害を早く検出するプロトコル', 'VIF': '仮想インターフェイス。1 本の Direct Connect の上に作る、接続先ごとの論理的な接続', 'トランジット VIF': 'Direct Connect ゲートウェイを経由して、Transit Gateway に接続する仮想インターフェイス', 'Direct Connect ゲートウェイ': '複数の専用線と、複数のリージョンの VPC や Transit Gateway を接続する、グローバルなリソース', '接続拠点': 'Direct Connect ロケーション。AWS のデバイスと、お客様や通信会社の機器を接続するデータセンター', 'AWS デバイス': '接続拠点で専用線を終端する、AWS のルーター', 'ASN': '自律システム番号。BGP で、ネットワークを識別する番号', 'ECMP': '等コストマルチパス。優先度が同じ複数の経路に、通信を分散する方法', 'LAG': 'リンクアグリゲーショングループ。同じ AWS デバイスの複数の専用接続を、1 本の接続として扱う機能', 'BGP コミュニティ': 'BGP の経路に付ける値。AWS に、使う経路の優先順位などを伝える', 'プライベート IP VPN': 'Direct Connect の上に、プライベート IP アドレスで作る Site-to-Site VPN', 'カスタマーゲートウェイ': 'VPN を接続する社内のルーターと、その IP アドレスを登録した AWS のリソース', 'トンネル': '2 つの拠点の間に作る、IPsec で暗号化した論理的な接続', 'DataSync エージェント': '社内の仮想マシンで動き、ファイルを読み取って DataSync に転送するソフトウェア', 'S3 File Gateway': '社内のアプリから、NFS か SMB の共有フォルダーとして S3 を使う、Storage Gateway の種類', 'ローカルキャッシュ': 'S3 File Gateway が、よく使うファイルを社内のディスクに保持する領域', 'Volume Gateway': '社内のアプリから、iSCSI のディスクとして使う、Storage Gateway の種類', 'Tape Gateway': 'バックアップソフトから、仮想のテープ装置として使う、Storage Gateway の種類', '変更データキャプチャ': 'データベースのログから、追加・更新・削除された行を継続して取り出す方法', 'Kinesis Data Streams': '大量のデータを受け取って保存し、複数のアプリがほぼリアルタイムに読み取るサービス', 'ブローカー': 'アプリの間でメッセージを受け取り、保存して配信するソフトウェアやサーバー', '固定長': '項目ごとに桁の数を決めて並べる、データの形式', 'STOMP': 'メッセージブローカーに接続するための、テキスト形式のプロトコル', 'AMQP': 'メッセージブローカーに接続するための、標準のプロトコル', '条件付き転送': '指定したドメイン名の問い合わせだけを、別の DNS サーバーに転送する設定', 'インバウンドエンドポイント': '社内からの DNS の問い合わせを受け取る、VPC の中の IP アドレス', 'アウトバウンドエンドポイント': 'VPC からの DNS の問い合わせを、社内の DNS サーバーに転送する VPC の中の IP アドレス', '転送ルール': 'Resolver ルール。転送するドメイン名と、転送先の DNS サーバーを決める設定', 'プライベートホストゾーン': '関連付けた VPC の中だけで使える、Route 53 の DNS レコードの集まり', 'スプリットホライズン DNS': '同じドメイン名に、社内とインターネットで違う IP アドレスを返す構成', 'Route 53 VPC Resolver': 'VPC の中の名前解決を行う DNS サーバー。社内との間で問い合わせを転送する', 'EKS Hybrid Nodes': '社内のサーバーを、Amazon EKS のクラスターのノードとして使う機能', 'ハイブリッドノード': 'EKS のクラスターに参加した、社内の物理サーバーか仮想マシン', 'ハイブリッドアクティベーション': '社内のサーバーを Systems Manager に登録し、IAM ロールの一時認証情報を渡す機能'},
 d_how='''章 タスク 1.3 で問われるのは、接続の冗長化、データの同期、既存システムとの連携、DNS、ハイブリッドのコンピューティングの 5 つです。
章 判断の基準は、社内のアプリを変更できるか、回線が停止したときに処理を続けられるか、の 2 つです。
読 左の列がケース 1・2、中央の列がケース 3・4・5、右の列がケース 6・7 です。''',
 d_task='''章 Direct Connect・Site-to-Site VPN・Transit Gateway を組み合わせ、接続の冗長性とフェイルオーバーを設計します。
章 DataSync・Storage Gateway・Transfer Family から、ファイルの使い方に合うサービスを選びます。
章 API Gateway・Lambda・Amazon MQ で、基幹システムを変更せずに、新しいアプリと連携します。
読 ケース 1・2 が接続、ケース 3・4 がデータの同期、ケース 5 がシステムの連携、ケース 6 が DNS、ケース 7 が実行場所です。''',
 goal_g='''
 k=server:基幹システム／在庫の Oracle | x@1,0.5=dx:AWS Direct Connect／2 拠点・4 本#1 | r=r53:Route 53 VPC Resolver／双方向の転送#6 | . | g=apigw:Amazon API Gateway／在庫の API#5
 f=datasync:DataSync エージェント／写真と伝票#3 | . | t=tgw:AWS Transit Gateway／8 つの VPC と社内 | q=mq:Amazon MQ／JMS のキュー#5 | l=lambda:AWS Lambda／形式を変換#5
 w=sgw:S3 File Gateway／検品の写真#4 | v=vpn:Site-to-Site VPN／専用線の予備#2 | . | e=endpoint:インターフェイスエンドポイント／VPC 経由の通信 | s=s3:Amazon S3／写真と伝票#3,4
 n=eks:EKS Hybrid Nodes／検査の画像の判定#7 | . | . | c=eks:Amazon EKS／配送クラスターの管理#7 | .
 [dc 本社データセンター] k f [dc 倉庫] w [dc 加工会社の工場] n
 [cloud] x r g t q l v e s c [acct ネットワークアカウント] x r t v [acct 連携アカウント] g q l [acct データアカウント] e s [acct 加工会社アカウント] c
 k>x; f>x; x>t; w>v; v>t; t>r; t>e; t>q; e>s; g>l; l>q; n>c VPN''',
 d_goal='''章 本社の専用線は 2 つの接続拠点に分かれ、倉庫と工場も AWS と接続しました。
章 ファイル・在庫のメッセージ・DNS の問い合わせは、どれも社内のアプリを変更せずに AWS と連携します。
読 左の列が社内の拠点、中央の 2 列がネットワークアカウント、右の 2 列が業務のアカウントです。
読 いちばん下の段は工場です。画像の判定は工場のノードが行い、管理は東京の EKS が行います。''',
 gl_per=10,
 no=('エージェント', 'Database', 'ゾーン', 'バージョン', 'レイヤー', 'デバイス', 'タスク', 'Gateway', 'Volume', 'コミュニティ', 'データキャプチャ', 'カメラ', 'ソフトウェア', 'パブリック', 'アーカイブ', 'コマンド', 'テープ'),
 names={'DataSync エージェント': ('社内の仮想マシンで動き、ファイルを読み取って AWS DataSync に転送するソフトウェア。', 'https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html'), 'インバウンドエンドポイント': ('社内のネットワークから VPC に届く DNS の問い合わせを受け取る、Route 53 VPC Resolver のエンドポイント。', 'https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-forwarding-inbound-queries.html'), 'アウトバウンドエンドポイント': ('VPC から社内の DNS サーバーに問い合わせを転送する、Route 53 VPC Resolver のエンドポイント。', 'https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-forwarding-outbound-queries.html'), 'Resolver ルール': ('転送するドメイン名と、転送先の DNS サーバーを決めるルール。', 'https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-forwarding-outbound-queries.html'), 'EKS Hybrid Nodes': ('社内のサーバーを、Amazon EKS のクラスターのノードとして使う機能。', 'https://docs.aws.amazon.com/eks/latest/userguide/hybrid-nodes-overview.html')})
CASES = [
dict(skill='1.3.1',
 t='|Direct Connect| を 2 拠点に分け、本社との接続を冗長にする',
 wrong='1 拠点に専用線を 1 本だけ接続する',
 right='2 拠点に専用線を 2 本ずつ接続する',
 need='接続拠点が停止しても基幹システムとの通信を続け、99.99% の SLA の条件を満たしたい',
 cmp='''
 r=server:ルーター／1 台目 | a-=dx:AWS Direct Connect／拠点 A に 1 本 & c+=dx:AWS Direct Connect／拠点 A に 2 本 | t=tgw:AWS Transit Gateway／8 つの VPC
 q+=server:ルーター／2 台目 | b+=dx:AWS Direct Connect／拠点 B に 2 本 | .
 [dc 本社データセンター] r q [cloud] a c b t [region 東京リージョン] t
 - r>a; a>t x 5 時間停止
 + r>c; c>t; q>b; b>t''',
 prob='接続拠点の停電で 1 本だけの専用線が切れ、基幹システムと 8 つの VPC の通信が 5 時間止まり、在庫を確認できなかった',
 key='「99.99%」「接続拠点の障害」→ 2 つの接続拠点で、別々の AWS デバイスに 2 本ずつ接続（最大回復性）',
 kw=('本番環境で、回線のコストを抑えながら、接続拠点の停止に備えたい', '2 拠点に 1 本ずつの高い回復性（SLA 99.9%）', 'デバイスの障害と重なると、通信が止まる'),
 d='''場 仕入れのエージェントなどの AI のアプリに、本社の在庫も必要になりました。在庫は、本社データセンターの基幹システムにあります。
場 基幹システムは、1 本の Direct Connect で 8 つの VPC と接続していました。接続拠点の停電で、通販と 30 店舗の在庫の確認が 5 時間止まりました。
し 接続拠点（Direct Connect ロケーション）は、AWS と通信会社の機器を接続するデータセンターです。本社から接続拠点までの回線は、通信会社と契約します。
し SLA 99.99% には、4 本を別々の AWS デバイスに終端するほかに、エンタープライズサポートと Well-Architected レビューも必要です。
ほ LAG は、複数の専用接続を 1 本の接続として扱う機能です。同じ AWS デバイスに終端するため、デバイスと拠点の障害には備えられません。
試 「1 つの拠点が停止しても、性能を下げない」→ 残りの拠点の専用線だけで、必要な帯域を確保します。''',
 fig=dict(title='4 本の専用線を、|Direct Connect ゲートウェイ|に集約する', g='''
 r=server:ルーター 1／1 つ目の通信会社 | a=dx:AWS Direct Connect／拠点 A に 2 本 | g=dx:Direct Connect ゲートウェイ／専用線を集約 | t=tgw:AWS Transit Gateway／東京リージョン | v=vpcsvc:Amazon VPC／社内と通信する 8 つ
 q=server:ルーター 2／2 つ目の通信会社 | b=dx:AWS Direct Connect／拠点 B に 2 本 | . | . | .
 o=users:ネットワーク担当者 | n=sns:Amazon SNS／メールで通知 | w=cloudwatch:CloudWatch アラーム／接続の状態 | . | .
 [dc 本社データセンター] r q o [cloud] a g t v b n w [acct ネットワークアカウント] a g t b n w [acct 業務アカウント] v
 r>a 1; q>b; a>g 2; b>g; g>t 3; t>v 4; b>w 5 dash; w>n 6; n>o''', steps=['2 台のルーターから、別々の接続拠点に 2 本ずつ専用線を接続します。', '4 本の専用線は、トランジット VIF で Direct Connect ゲートウェイに接続します。', 'Direct Connect ゲートウェイを、東京リージョンの Transit Gateway に関連付けます。', 'Transit Gateway が、社内と通信する 8 つの VPC に通信を転送します。', 'CloudWatch アラームが、4 本の専用線の接続の状態を監視します。', '接続が切れると、Amazon SNS がネットワーク担当者にメールで通知します。'], d='''し 専用線ごとに BGP のセッションを作り、同じ経路を広告します。1 本が切れると、残りの経路に自動で切り替わります。
し BFD は、AWS 側では始めから有効です。ルーターにも設定すると、300 ミリ秒の間隔で 3 回応答がないときに、障害と判定します。
ほ VPC に直接接続するプライベート VIF もあります。1 つの Direct Connect ゲートウェイで、トランジット VIF とは併用できません。
試 「1 組の専用線で、複数のリージョンの VPC に接続する」→ Direct Connect ゲートウェイです。最大 6 つの Transit Gateway を関連付けられます。
注 社内から広告できる経路は、1 つの BGP セッションで 100 までです。超えるとセッションが切れるため、社内の CIDR を集約して広告します。'''),
 code=dict(title='|Direct Connect のフェイルオーバーテスト|を実行する', sec='AWS CLI ・ AWS Direct Connect', cap='拠点 A の仮想インターフェイスの BGP を停止し、切り替えと履歴を確認する AWS CLI のコマンド', lang='bash', src='''aws directconnect start-bgp-failover-test \\
  --virtual-interface-id dxvif-a1example \\
  --test-duration-in-minutes 30

# 本社のサーバーから、拠点 B の経路に切り替わったことを確認する
traceroute 10.1.1.10

aws directconnect list-virtual-interface-test-history \\
  --virtual-interface-id dxvif-a1example''', marks=[(1, 'start-bgp-failover-test', '専用線を接続したまま、BGP のセッションだけを停止します。'), (3, '30', '30 分が過ぎると、BGP のセッションが自動で元に戻ります。'), (8, 'list-virtual-interface-test-history', 'テストを実行した時刻と、停止したセッションを確認します。')], d='''し テストの時間を指定しないと、180 分になります。途中で終えるときは、`stop-bgp-failover-test` を実行します。
し テストを実行できるのは、仮想インターフェイスを所有するアカウントだけです。履歴は 365 日間保存されます。
し `10.1.1.10` は、会員アカウントの VPC（10.1.0.0/16）のサーバーです。経路の途中のアドレスが、拠点 B の機器に変わります。
ほ ルーターのポートを閉じても、切り替えを確認できます。この場合は、社内の機器の設定の変更と、元に戻す作業が必要です。
注 拠点 A には専用線が 2 本あります。拠点の停止を再現するときは、2 本の仮想インターフェイスの両方でテストを開始します。'''),
 table=dict(title='Direct Connect の構成を、|SLA と障害の範囲|で選ぶ', cols=['構成', '専用線の接続の方法', 'SLA と備えられる障害'], rows=[('最大回復性', '2 拠点以上に 2 本ずつ。別々の AWS デバイス', '99.99%。デバイス・回線・拠点の停止'), ('高い回復性', '2 拠点以上に 1 本ずつ', '99.9%。回線か、1 つの拠点の停止'), ('開発とテスト', '1 拠点に 2 本。別々の AWS デバイス', '1 台のデバイスの停止だけ。本番環境には非推奨'), ('LAG', '1 拠点の同じ AWS デバイスに複数本', '1 本の回線の停止だけ。帯域を増やす機能'), ('Direct Connect ＋ VPN', '専用線 1 本と、インターネット経由の VPN', '専用線の停止。低いコストの予備')], hi=0, d='''し SLA の対象は、専用接続だけです。パートナーが提供するホスト型接続は、対象になりません。
し LAG にまとめた回線は、SLA では 1 本と数えます。本数は、1 Gbps と 10 Gbps が 4 本、100 Gbps と 400 Gbps が 2 本までです。
ほ コンソールの Direct Connect 回復性ツールキットでは、回復性のモデルを選ぶと、必要な本数の専用接続を申し込めます。
試 「専用線を 1 本追加し、拠点の停止に備える」→ 同じ拠点の 2 本目ではなく、別の接続拠点に接続します。
注 VPC との接続で SLA の対象になるには、VPC のリソースを 2 つ以上の AZ に配置することも必要です。'''),
 quiz=[('ある銀行が、オンプレミスの勘定系システムを Direct Connect で VPC と接続する。SLA 99.99% の条件を満たし、1 つの接続拠点（Direct Connect ロケーション）が停止しても、残りの回線を冗長にしておきたい。どうするか。', [('2 つの接続拠点に専用接続を 2 本ずつ接続し、別々の AWS デバイスに終端する', '1 つの拠点が停止しても 2 本が残り、AWS デバイスの障害が重なっても通信を続けられます。'), ('1 つの接続拠点に専用接続を 4 本接続し、別々の AWS デバイスに終端する', 'デバイスの障害には備えられますが、接続拠点の停止で 4 本とも切れます。'), ('2 つの接続拠点に、専用接続を 1 本ずつ接続する', 'SLA は 99.9% です。拠点が停止している間、回線は 1 本だけになります。'), ('4 本の専用接続を、1 つの LAG にまとめる', 'LAG は、同じ AWS デバイスに終端します。デバイスか拠点の障害で、4 本とも切れます。')], 'SLA 99.99% は、2 拠点に 2 本ずつと、別々の AWS デバイスが条件です。'), ('2 つの接続拠点に専用線を接続し、BGP で同じ経路を広告している。拠点 A の障害のとき、拠点 B への切り替えに 90 秒かかった。約 1 秒で切り替えたい。どうするか。', [('社内のルーターで、BFD（双方向転送検出）を設定する', 'AWS 側の BFD は有効なので、ルーターに設定すると、300 ミリ秒 × 3 回で障害を検出します。'), ('仮想インターフェイスの MTU を 8500 に変更する', '1 回に送信できるデータの大きさの設定です。障害を検出する時間は変わりません。'), ('ローカルプリファレンスの BGP コミュニティで、拠点 A を優先する', '使う経路の優先順位を決める設定です。障害を検出する時間は変わりません。'), ('Direct Connect SiteLink を有効にする', '接続拠点の間で直接通信する機能です。障害の検出には使えません。')], 'BFD は、BGP より早く障害を検出します。ルーター側の設定が必要です。')]),

dict(skill='1.3.1',
 t='|Site-to-Site VPN| で倉庫を先に接続し、専用線の予備にする',
 wrong='専用線の開通を 2 か月待つ',
 right='先に VPN で接続し、後で予備にする',
 need='大阪の倉庫を来週から AWS と接続し、専用線の開通後は、低いコストの予備の回線も残したい',
 cmp='''
 w=server:倉庫のルーター | d=dx:AWS Direct Connect／2 か月後に開通 | t=tgw:AWS Transit Gateway／8 つの VPC
 . | v+=vpn:Site-to-Site VPN／トンネル 2 本 | .
 [dc 大阪の倉庫] w [cloud] d t v [region 東京リージョン] t
 - w>d x 開通前; d>t
 + w>v 来週から; v>t; w>d dash 開通後; d>t dash''',
 prob='大阪の倉庫は来週から出荷を始めるのに、専用線の開通に 2 か月かかり、在庫のデータを AWS に送れない',
 key='「すぐに接続」「低いコストの予備」→ Site-to-Site VPN、「安定した帯域とレイテンシー」→ Direct Connect',
 kw=('Direct Connect の通信を、IPsec で暗号化したい', 'トランジット VIF の上のプライベート IP VPN', '10 Gbps 以上の専用接続なら MACsec もある'),
 d='''場 本社の回線は、2 つの接続拠点に分かれました。次は、来週から出荷を始める 3 つ目の倉庫（大阪）です。
場 専用線の開通には 2 か月かかります。倉庫が送るのは在庫のデータだけなので、帯域の変動は許容できます。
し VPN 接続は、数分で作成できます。倉庫には、IPsec に対応したルーターと、固定のグローバル IP アドレスを用意します。
し 1 つの VPN 接続には、トンネルが 2 本あります。帯域は 1 本あたり最大 1.25 Gbps で、大容量のトンネルでは最大 5 Gbps です。
ほ Accelerated Site-to-Site VPN は、インターネットの区間を短くし、AWS のグローバルネットワークを使います。
試 「VPN の帯域を 5 Gbps より増やす」→ Transit Gateway に複数の VPN を接続し、ECMP で分散します。仮想プライベートゲートウェイでは使えません。''',
 fig=dict(title='専用線の停止時に、|BGP| で VPN の経路に切り替える', g='''
 w=server:倉庫のルーター／カスタマーゲートウェイ | i=internet:インターネット | v=vpn:Site-to-Site VPN／トンネル 2 本 | t=tgw:AWS Transit Gateway／経路を選択 | s=ecs:Amazon ECS／在庫サービス
 . | . | d=dx:AWS Direct Connect／2 か月後に開通 | g=dx:Direct Connect ゲートウェイ／トランジット VIF | .
 [dc 大阪の倉庫] w [cloud] v t s d g [acct ネットワークアカウント] v t d g [acct 在庫アカウント] s
 w>i 1; i>v; v>t 2; w>d 3; d>g; g>t 4; t>s 5''', steps=['倉庫のルーターが、インターネット経由で、VPN 接続の 2 本のトンネルに接続します。', 'VPN 接続は Transit Gateway に接続します。2 本のトンネルは、別々の AZ に終端します。', '2 か月後に専用線が開通したら、VPN と同じ経路を BGP で広告します。', '同じ宛先の経路が 2 つあると、Transit Gateway は Direct Connect の経路を優先します。', '専用線が停止すると VPN の経路に切り替わり、在庫サービスとの通信を続けます。'], d='''し Transit Gateway は、宛先の範囲が最も狭い経路を選びます。範囲が同じ経路では、Direct Connect が Site-to-Site VPN より優先されます。
し 大阪の接続拠点からでも、Direct Connect ゲートウェイを経由すると、東京リージョンの Transit Gateway に接続できます。
ほ VPN を予備にするのは、1 Gbps 以下の専用線が目安です。それより速い専用線では帯域が不足するため、2 本目の専用線を予備にします。
試 「専用線が停止しても、VPN に切り替わらない」→ VPN でも、専用線と同じ経路を BGP で広告しているかを確認します。
注 トンネルは 2 本とも設定します。AWS がトンネルのメンテナンスを行う間、もう 1 本で通信を続けるためです。'''),
 code=dict(title='倉庫の VPN 接続を、|Transit Gateway| に作成する', sec='YAML ・ AWS CloudFormation', cap='倉庫のルーターを登録し、Transit Gateway と BGP の VPN で接続する CloudFormation テンプレート', lang='yaml', src='''WarehouseRouter:
  Type: AWS::EC2::CustomerGateway
  Properties:
    Type: ipsec.1
    BgpAsn: 65010
    IpAddress: 203.0.113.10
WarehouseVpn:
  Type: AWS::EC2::VPNConnection
  Properties:
    Type: ipsec.1
    CustomerGatewayId: !Ref WarehouseRouter
    TransitGatewayId: !Ref HubTgw
    StaticRoutesOnly: false''', marks=[(5, 'BgpAsn', '倉庫のルーターの ASN です。AWS と BGP で経路を交換します。'), (12, 'TransitGatewayId', 'Transit Gateway に接続すると、複数の VPN に通信を分散できます。'), (13, 'StaticRoutesOnly', 'false で BGP を使い、停止したときに経路を自動で切り替えます。')], d='''し `StaticRoutesOnly` の既定は `false` です。ルーターが BGP に対応していないときだけ `true` にし、経路を手作業で登録します。
し `IpAddress` は、倉庫のルーターのグローバル IP アドレスです。NAT の内側にあるときは、NAT の機器のグローバル IP アドレスを指定します。
ほ 仮想プライベートゲートウェイに接続するときは、`VpnGatewayId` を指定します。Accelerated Site-to-Site VPN は使えません。
注 テンプレートで作成するのは、AWS 側の設定だけです。倉庫のルーターには、2 本のトンネルと BGP を設定します。'''),
 table=dict(title='社内と AWS の接続方法を、|開通までの期間と帯域|で選ぶ', cols=['接続の方法', '開通までの期間と帯域', '暗号化と条件'], rows=[('Site-to-Site VPN', '数分で作成。1 トンネルは最大 1.25 Gbps', 'IPsec。インターネットの状態で遅延が変わる'), ('Accelerated Site-to-Site VPN', '帯域は同じ。AWS のネットワークで遅延が安定', 'IPsec。Transit Gateway への接続が必要'), ('Direct Connect の専用接続', '開通まで数週間から数か月。1〜400 Gbps', '既定は暗号化なし。10 Gbps 以上は MACsec'), ('Direct Connect ＋ プライベート IP VPN', '専用線の開通後に作成。帯域は VPN と同じ', 'IPsec。トランジット VIF が必要'), ('Transit Gateway Connect', 'Direct Connect か VPC の接続の上に作成', 'GRE と BGP。SD-WAN の機器を接続')], hi=0, d='''し 既存の VPN 接続を、Accelerated に変更することはできません。新しい VPN 接続を作成し、ルーターの接続先を切り替えます。
し Direct Connect には、AWS のポートを専有する専用接続のほかに、パートナーが 50 Mbps〜25 Gbps で提供するホスト型接続があります。
ほ MACsec は、社内のルーターと接続拠点の AWS デバイスの間を、レイヤー 2 で暗号化します。1 Gbps の専用接続とホスト型接続では使えません。
試 「グローバル IP アドレスを使わずに、専用線を IPsec で暗号化する」→ プライベート IP VPN です。
注 プライベート IP VPN と、インターネット経由の VPN の間では、ECMP で通信を分散できません。'''),
 quiz=[('データセンターを、1 Gbps の Direct Connect 1 本で Transit Gateway に接続している。専用線の停止中は帯域が下がってもよいので、自動で通信を続けたい。コストは最小にしたい。どうするか。', [('同じ Transit Gateway に Site-to-Site VPN を接続し、BGP で同じ経路を広告する', '通常は Direct Connect の経路が優先され、停止すると VPN の経路に自動で切り替わります。'), ('別の接続拠点に、2 本目の Direct Connect を接続する', '自動で切り替わりますが、2 本目の専用線の料金がかかり、VPN よりコストが高くなります。'), ('同じ専用接続に、2 つ目の仮想インターフェイスを作成する', '同じ専用線を使うため、専用線の停止で両方の通信が切れます。'), ('VPC ごとに、仮想プライベートゲートウェイの VPN を作成し、静的ルートを登録する', 'VPC の経路は Transit Gateway のままで、停止のたびに経路の変更が必要です。')], '低いコストの予備は、同じ Transit Gateway に接続した Site-to-Site VPN です。'), ('規制により、データセンターと VPC の間の通信をすべて暗号化する。10 Gbps の専用接続を使い、暗号化しても 10 Gbps の帯域を保ちたい。どうするか。', [('MACsec に対応した接続拠点の専用接続で、MACsec を有効にする', 'レイヤー 2 で回線の速度のまま暗号化するため、10 Gbps の帯域を保てます。'), ('トランジット VIF の上に、プライベート IP VPN を 1 本作成する', 'IPsec で暗号化できますが、帯域は 1 トンネルで最大 5 Gbps です。'), ('10 Gbps のホスト型接続に変更し、MACsec を有効にする', 'ホスト型接続では、MACsec を使えません。'), ('パブリック VIF に変更し、AWS のサービスに HTTPS で接続する', 'パブリック VIF で接続するのは、S3 などの公開のエンドポイントです。VPC のサーバーとの通信には使えません。')], '回線の帯域を保つ暗号化は MACsec、IPsec が条件ならプライベート IP VPN です。')]),

dict(skill='1.3.2',
 t='|AWS DataSync| で、80 TB のファイルの差分を毎晩同期する',
 wrong='自作のスクリプトで毎晩コピーする',
 right='DataSync で差分を転送し、検証する',
 need='80 TB のファイルを S3 に同期し、業務の通信を妨げずに、内容が一致していることも確認したい',
 cmp='''
 f=server:NFS サーバー／80 TB | k-=server:自作のスクリプト／1 件ずつコピー & a+=datasync:DataSync エージェント／差分を読み取り | s=s3:Amazon S3／写真と伝票
 . | . | d+=datasync:AWS DataSync／検証と記録
 [dc 本社データセンター] f k a [cloud] s d
 - f>k; k>s bad 朝まで続く
 + f>a; a>d 差分だけ; d>s''',
 prob='自作のスクリプトのコピーが朝の業務の時間まで続き、専用線の帯域を使い切った。途中で欠けたファイルにも気付けなかった',
 key='「大量のファイル」「定期的な差分の転送」「整合性の検証」→ AWS DataSync',
 kw=('取引先が、今と同じ SFTP のクライアントで、S3 にファイルを送りたい', 'AWS Transfer Family の SFTP サーバー', '社内のファイルの同期は、DataSync を使う'),
 d='''場 本社と 3 つの倉庫が、AWS と接続しました。本社のファイルサーバーには、商品の写真と伝票が 80 TB あります。
場 データアカウントで分析するため、自作のスクリプトで毎晩 S3 にコピーしていました。ファイルが増える月末は、朝になっても終わりません。
し DataSync は、最初の実行で全ファイルをコピーし、次の実行からは、追加・変更されたファイルだけを転送します。
し 80 TB を 500 Mbps で転送すると、計算上は約 15 日かかります。最初のコピーは、分析を始める日より前に終わるように計画します。
ほ 拡張モードのタスクは、ファイルの一覧の作成・転送・検証を並列に行います。社内からの転送で使えるのは、NFS・SMB から S3 への転送です。
試 「回線の停止で、転送が途中で止まった」→ 次の実行で、足りないファイルだけを転送します。転送済みのファイルは送信しません。''',
 fig=dict(title='|DataSync エージェント|が差分を読み取り、S3 に転送する', g='''
 f=server:NFS サーバー／写真と伝票 80 TB | t=tgw:AWS Transit Gateway／VPC に転送 | e=endpoint:インターフェイスエンドポイント／DataSync 用 | d=datasync:AWS DataSync／毎晩 1 時のタスク | s=s3:Amazon S3／写真と伝票
 a=datasync:DataSync エージェント／仮想マシン | x=dx:AWS Direct Connect／500 Mbps まで | . | l=logs:CloudWatch Logs／転送と検証の結果 | .
 [dc 本社データセンター] f a [cloud] t x e d s l [acct ネットワークアカウント] t x [acct データアカウント] e d s l
 f>a 1; a>x 2; x>t; t>e; e>d 3; d>s 4; d>l 5''', steps=['毎晩 1 時にタスクが始まり、DataSync エージェントが NFS でファイルの一覧と内容を読み取ります。', 'エージェントは、専用線から Transit Gateway とエンドポイントを経由し、TLS で暗号化して送信します。', 'DataSync が、転送元と S3 を比較し、追加・変更されたファイルだけを転送します。', 'S3 に保存した後、チェックサムを比較して、内容が一致していることを検証します。', '転送したファイルと検証の結果を、CloudWatch Logs に記録します。'], d='''し エージェントは、VMware ESXi・KVM・Hyper-V・Nutanix AHV の仮想マシンとして、社内に配置します。
し ファイルの更新日時・所有者・アクセス権は、S3 のオブジェクトのメタデータに保存されます。社内に戻すときに、同じ値を復元できます。
ほ 同じアカウントの S3・EFS・FSx の間で転送するときは、エージェントは不要です。
試 「どのファイルを転送・スキップしたかを監査する」→ DataSync のタスクレポートです。実行ごとの一覧を、S3 に保存します。
注 VPC エンドポイントを使う設定は、エージェントをアクティブ化するときに指定します。指定しないと、公開のエンドポイントに接続します。'''),
 code=dict(title='|帯域の上限とスケジュール|を、DataSync のタスクに設定する', sec='AWS CLI ・ AWS DataSync', cap='毎晩 1 時に、差分だけを S3 に転送するタスクを作成する AWS CLI のコマンド', lang='bash', src='''aws datasync create-task \\
  --name photos-nightly \\
  --source-location-arn "$NFS_LOCATION" \\
  --destination-location-arn "$S3_LOCATION" \\
  --schedule 'ScheduleExpression=cron(0 16 * * ? *)' \\
  --options '{
    "TransferMode": "CHANGED",
    "VerifyMode": "ONLY_FILES_TRANSFERRED",
    "BytesPerSecond": 62500000,
    "PreserveDeletedFiles": "PRESERVE",
    "LogLevel": "TRANSFER" }' \\
  --cloud-watch-log-group-arn "$LOG_GROUP_ARN"''', marks=[(5, 'cron', '時刻は UTC です。16 時は、日本時間の午前 1 時です。'), (8, 'ONLY_FILES_TRANSFERRED', '転送したファイルだけを、転送の後に検証します。'), (9, 'BytesPerSecond', '業務の通信のため、転送を 500 Mbps までに制限します。')], d='''し `TransferMode` の `CHANGED` は既定値で、内容かメタデータが違うファイルだけを転送します。`ALL` は、比較せずに全ファイルを転送します。
し `PRESERVE` は、転送元で削除したファイルを S3 に残します。S3 からも削除するときは、`REMOVE` を指定します。
し `BytesPerSecond` の単位はバイトです。500 Mbps を 8 で割り、62,500,000 を指定します。
し `LogLevel` の `TRANSFER` は、転送したファイルの 1 つずつの結果を、CloudWatch Logs に記録します。
ほ `POINT_IN_TIME_CONSISTENT` は、転送元と転送先の全ファイルを比較して検証します。基本モードのタスクの既定値で、拡張モードでは使えません。
注 スケジュールの間隔は、最短で 1 時間です。数分ごとの反映が条件なら、S3 File Gateway などを使います。'''),
 table=dict(title='ファイルとデータの転送を、|転送元と使い方|で選ぶ', cols=['サービス', '転送元と転送先', '向く場面'], rows=[('AWS DataSync', 'NFS・SMB・HDFS・ほかのクラウド → S3・EFS・FSx', '大量のファイルの移行と、定期的な同期'), ('AWS Storage Gateway', '社内のアプリ → S3（NFS・SMB・iSCSI）', '社内のアプリが、AWS の保存先を使い続ける'), ('AWS Transfer Family', 'SFTP・FTPS・AS2 のクライアント → S3・EFS', '取引先が、今と同じ手順でファイルを送る'), ('S3 レプリケーション', 'S3 バケット → 別の S3 バケット', '新しいオブジェクトを、継続的に複製する'), ('AWS DMS', 'データベース → データベース・S3', '移行中のデータベースの変更も反映する')], hi=0, d='''し Transfer Family の認証は、サービスマネージド・Microsoft Active Directory・独自の ID プロバイダーから選びます。
し Transfer Family の SFTP コネクタは、取引先の SFTP サーバーと S3 の間で、AWS の側からファイルを送受信します。
ほ DataSync は決めた時刻にまとめて転送します。Storage Gateway は、アプリが書き込むたびに、変更を S3 に送ります。
試 「古いファイルを、最も低いコストの保存先に直接移す」→ DataSync の転送先に、S3 Glacier Deep Archive を指定します。'''),
 quiz=[('データセンターの NFS サーバーにある 30 TB のファイルを、1 Gbps の専用線で Amazon EFS に移す。切り替えの日まで毎晩差分を反映し、所有者とアクセス権を保ち、内容も検証したい。運用の負担が最も少ない方法はどれか。', [('DataSync のタスクを作成し、スケジュールで差分を転送する', '差分の判定、所有者とアクセス権の保持、検証、スケジュールの実行を、DataSync が行います。'), ('社内のサーバーに EFS をマウントし、rsync を cron で毎晩実行する', '差分は転送できますが、並列の転送・失敗の検知・検証の記録を自分で作る必要があります。'), ('S3 File Gateway を社内に置き、NFS の共有フォルダーにコピーする', '保存先は S3 です。EFS には保存できません。'), ('Transfer Family の SFTP サーバーを EFS に接続し、毎晩アップロードする', '差分の判定と検証を、送信する側で作る必要があります。')], '社内のファイルの移行と定期的な同期は、DataSync を使います。'), ('DataSync のタスクが業務時間まで続き、専用線の帯域が不足している。転送の完了は翌朝でよい。実行中のタスクを止めずに、業務の通信への影響を減らしたい。どうするか。', [('実行中のタスクの BytesPerSecond の値を下げる', '実行中に変更できる設定です。転送を続けながら、使う帯域を制限できます。'), ('VerifyMode を NONE に変更する', '実行中は変更できません。検証を省略しても、転送に使う帯域は減りません。'), ('エージェントを追加し、転送の並列度を上げる', '早く終わりますが、終わるまでに使う帯域が増え、業務の通信への影響が大きくなります。'), ('インターフェイスエンドポイントを、別の VPC に移す', '専用線を通ることは変わらないため、使う帯域は減りません。')], 'DataSync の帯域の上限は、タスクの実行中でも変更できます。')]),

dict(skill='1.3.2',
 t='|S3 File Gateway| で、倉庫の検品の写真を S3 に保存する',
 wrong='倉庫のディスクを毎年増設する',
 right='S3 を共有フォルダーとして使う',
 need='検品アプリを変更せずに、写真の保存先を S3 に変更し、最近の写真は倉庫で速く表示したい',
 cmp='''
 a=server:検品アプリ／SMB で保存 | n-=server:ファイルサーバー／空きは残り 5% & g+=sgw:S3 File Gateway／最近の写真を保持 | s+=s3:Amazon S3／すべての写真
 . | e-=server:増設するディスク／毎年購入 | .
 [dc 倉庫] a n g e [cloud] s
 - a>n bad 写真が増加; n>e bad
 + a>g SMB; g>s 非同期''',
 prob='検品の写真でファイルサーバーの空きが残り 5% になり、毎年のディスクの増設が、写真の増える速さに追い付かない',
 key='「アプリは NFS・SMB のまま」「よく使うファイルは社内で速く読み取る」「保存先は S3」→ S3 File Gateway',
 kw=('すべてのデータを社内に置いたまま、AWS に非同期でバックアップしたい', 'Volume Gateway の保管型ボリューム', 'アプリは、iSCSI のディスクとして使う'),
 d='''場 本社の写真と伝票は、毎晩 S3 に同期されるようになりました。次は、倉庫の検品アプリです。
場 検品アプリは SMB の共有フォルダーに写真を保存し、変更できません。作業者が見返すのは、ほとんどが直近 1 か月の写真です。
し S3 File Gateway は、倉庫の仮想マシンか、専用のハードウェアアプライアンスで動きます。検品アプリの設定は、接続先のフォルダーの名前だけを変更します。
し ファイルの更新日時・所有者・アクセス権は、S3 のオブジェクトのメタデータに保存されます。
ほ DataSync は、決めた時刻にファイルをコピーするサービスです。倉庫のディスクには元のファイルが残るため、容量の不足は解決しません。
試 「写真を保存した直後に、AWS の分析で使う」→ S3 File Gateway です。保存した写真は、S3 のイベント通知の対象にもなります。''',
 fig=dict(title='|S3 File Gateway| が、倉庫の写真をすべて S3 に送る', g='''
 a=server:検品アプリ／SMB で保存 | g=sgw:S3 File Gateway／SMB の共有フォルダー | s=s3:Amazon S3／すべての写真 | . | w=ecs:Amazon ECS／検品の確認画面
 . | c=server:ローカルキャッシュ／最近の写真 | l=s3:S3 ライフサイクル／30 日後に移行 | i=s3ia:S3 標準-IA／古い写真 | .
 [dc 倉庫] a g c [cloud] s l i w [acct データアカウント] s l i [acct 物流アカウント] w
 a>g 1; g>c 2; g>s 3; s>w 4; s>l 5; l>i''', steps=['検品アプリは、今までと同じ SMB で、共有フォルダーに写真を保存します。', 'S3 File Gateway は、写真をローカルキャッシュに書き込み、保存の完了を返します。', '保存した写真は、HTTPS で非同期に S3 へ送ります。1 枚が 1 つのオブジェクトになります。', '物流アカウントの確認画面は、同じ写真を S3 の API で読み取ります。', 'S3 ライフサイクルが、30 日を過ぎた写真を S3 標準-IA に移行します。'], d='''し ローカルキャッシュに空きがないと、書き込みが失敗します。作業者が見返す 1 か月分の写真より、大きい容量にします。
し 別のアカウントから写真を読み取るため、データアカウントのバケットポリシーで、確認画面の IAM ロールを許可します。
ほ Volume Gateway と Tape Gateway のデータも S3 に保存されますが、AWS が管理するバケットのため、S3 の API では読み取れません。
試 「S3 ライフサイクルの後、共有フォルダーの古いファイルで I/O エラーになる」→ S3 Glacier に移したファイルは、S3 で復元してから開きます。
注 1 つのバケットに書き込むゲートウェイは、1 つにします。複数のゲートウェイで同じファイルに書き込むと、内容を上書きすることがあります。'''),
 code=dict(title='|SMB のファイル共有|を、S3 バケットに対応付ける', sec='AWS CLI ・ AWS Storage Gateway', cap='検品の写真を保存するファイル共有を、S3 File Gateway に作成する AWS CLI のコマンド', lang='bash', src='''aws storagegateway create-smb-file-share \\
  --client-token kenpin-2026 \\
  --gateway-arn "$GATEWAY_ARN" \\
  --role "$S3_ACCESS_ROLE" \\
  --location-arn arn:aws:s3:::minato-kenpin \\
  --default-storage-class S3_STANDARD \\
  --authentication ActiveDirectory \\
  --cache-attributes CacheStaleTimeoutInSeconds=300''', marks=[(5, 'location-arn', '共有フォルダーのファイルを、このバケットのオブジェクトとして保存します。'), (7, 'ActiveDirectory', '社内の Active Directory のユーザーに、フォルダーの利用を許可します。'), (8, 'CacheStaleTimeoutInSeconds', '最後の更新から 300 秒を過ぎると、S3 の一覧を取得し直します。')], d='''し `$S3_ACCESS_ROLE` は、S3 File Gateway がバケットを読み書きする IAM ロールです。対象のバケットだけを許可します。
し `--client-token` を指定すると、同じリクエストを再送しても、ファイル共有は 1 つだけ作成されます。
し `--authentication` には、共通のパスワードで接続する `GuestAccess` もあります。ユーザーごとに許可するときは、既定の `ActiveDirectory` を使います。
ほ NFS のファイル共有は `create-nfs-file-share` で作成し、`--client-list` で接続元の IP アドレスを制限します。
注 `CacheStaleTimeoutInSeconds` の値は、0 か、300〜2,592,000 秒（30 日）です。すぐに反映するときは、`refresh-cache` を実行します。'''),
 table=dict(title='Storage Gateway の種類を、|社内からの接続方法|で選ぶ', cols=['種類', '社内からの接続方法', '向く場面'], rows=[('S3 File Gateway', 'NFS・SMB の共有フォルダー', 'ファイルを S3 に保存し、AWS のサービスでも使う'), ('Volume Gateway（キャッシュ型）', 'iSCSI のディスク', '保存先を AWS にし、よく使うデータを社内に残す'), ('Volume Gateway（保管型）', 'iSCSI のディスク', '全データを社内に置き、AWS にバックアップする'), ('Tape Gateway', 'iSCSI の仮想テープライブラリ', 'バックアップソフトを変更せず、テープをなくす')], hi=0, d='''し Volume Gateway のデータは、EBS スナップショットとして保存できます。EC2 の EBS ボリュームに復元できるため、災害対策にも使えます。
し 1 つのボリュームの最大の容量は、キャッシュ型が 32 TB、保管型が 16 TB です。
し Tape Gateway のテープは、S3 Glacier Flexible Retrieval か S3 Glacier Deep Archive にアーカイブします。
注 FSx File Gateway は、新規の受付が終了しています。社内から Amazon FSx for Windows File Server を使うときは、専用線か VPN で接続します。'''),
 quiz=[('ある製造会社のバックアップソフトは、テープ装置への書き込みだけに対応している。ソフトウェアと手順を変更せずに、テープの輸送をなくし、10 年間の保管のコストを最小にしたい。どうするか。', [('Tape Gateway を仮想テープライブラリとして接続し、S3 Glacier Deep Archive にアーカイブする', 'バックアップソフトは同じ手順でテープに書き込み、長期の保管は最も低い料金になります。'), ('S3 File Gateway の共有フォルダーに書き込み、S3 ライフサイクルで移行する', '保管のコストは下がりますが、バックアップソフトが共有フォルダーに書き込めません。'), ('Volume Gateway の保管型ボリュームを、iSCSI で接続する', 'iSCSI のディスクとして接続するため、テープ装置への書き込みには使えません。'), ('DataSync で、テープのデータを S3 Glacier Deep Archive に転送する', 'DataSync の転送元は NFS や SMB などのファイルです。テープ装置からは読み取れません。')], 'テープの手順を変更せずに AWS に保存するのは、Tape Gateway です。'), ('2 つの工場が、それぞれの S3 File Gateway で同じ S3 バケットを共有している。片方の工場で保存したファイルが、もう片方の共有フォルダーに表示されない。どうするか。', [('ファイル共有のキャッシュの自動更新を設定する', 'ゲートウェイは、ほかの場所からの S3 の変更を検出しません。更新すると、一覧に表示されます。'), ('ローカルキャッシュのディスクを増設する', '社内に残せるファイルの量が増えるだけで、S3 の変更は検出しません。'), ('バケットの S3 Transfer Acceleration を有効にする', 'Storage Gateway は、Transfer Acceleration のエンドポイントを使いません。'), ('S3 のバージョニングを有効にする', '上書きの前のバージョンを残す機能です。共有フォルダーの一覧は更新されません。')], 'S3 File Gateway に S3 の変更を反映するには、キャッシュを更新します。')]),

dict(skill='1.3.3',
 t='|Amazon MQ| で、基幹システムを変更せずに API と連携する',
 wrong='基幹システムを 3 年で作り直す',
 right='Amazon MQ で既存の JMS と連携する',
 need='基幹システムを変更せずに、在庫の引き当てを、新しい API から利用できるようにしたい',
 cmp='''
 n-=server:新しい基幹システム／完成は 3 年後 | u=ecs:Amazon ECS／店舗のアプリ | g+=apigw:Amazon API Gateway／JSON の API
 k=server:基幹システム／JMS と固定長 | q+=mq:Amazon MQ／JMS のキュー | f+=lambda:AWS Lambda／固定長に変換
 [dc 本社データセンター] k n [cloud] u g f q
 - u>n x 利用できない; k>n bad
 + u>g; g>f; f>q; q>k''',
 prob='基幹システムの全面的な作り直しには 3 年かかり、その間、店舗のアプリと仕入れのエージェントは在庫を引き当てられない',
 key='「JMS・AMQP のアプリを変更しない」→ Amazon MQ、「JSON と固定長を変換する」→ API Gateway と Lambda',
 kw=('新しく作るマイクロサービスの間で、メッセージを非同期に送受信したい', 'Amazon SQS・Amazon SNS', '既存のプロトコルの条件がなければ、MQ は不要'),
 d='''場 本社と倉庫のファイルは、S3 に保存されました。次は在庫です。基幹システムは 20 年前の Java のアプリで、JMS のメッセージと固定長のデータだけを扱います。
場 在庫を使うのは、店舗のアプリと仕入れのエージェントです。基幹システムを変更できる担当者は、2 人だけです。
し 基幹システムでは、JMS の接続先を Amazon MQ のエンドポイントに変更します。JMS のコードは変更しません。
し 新しいアプリと基幹システムの間に、形式の変換を 1 か所にまとめます。この構成を腐敗防止層といいます。
ほ Amazon SQS も、メッセージを非同期に渡せます。ただし、基幹システムのコードか、使っているライブラリの変更が必要です。
試 「基幹システムの機能を、少しずつ新しいサービスに置き換える」→ ストラングラーフィグパターンです。機能ごとに、API の呼び出し先を切り替えます。''',
 fig=dict(title='|AWS Lambda| で JSON と固定長を変換し、結果を通知する', g='''
 u=ecs:Amazon ECS／店舗のアプリ | g=apigw:Amazon API Gateway／在庫の API | f=lambda:AWS Lambda／JSON を固定長に変換 | q=mq:Amazon MQ／ActiveMQ・2 つの AZ | k=server:基幹システム／JMS と固定長
 . | . | h=lambda:AWS Lambda／固定長を JSON に変換 | . | .
 n=sqs:Amazon SQS／結果のキュー | r=eventbridge:EventBridge ルール／引き当ての結果 | e=eventbridge:EventBridge イベントバス／結果のイベント | . | .
 [dc 本社データセンター] k [cloud] u g f q h n r e [acct 店舗アカウント] u n [acct 連携アカウント] g f q h [vpc 連携の VPC] f q h [acct イベント基盤アカウント] r e
 u>g 1; g>f; f>q 2; q>k 3 both; q>h 4; h>e 5; e>r; r>n 6; n>u''', steps=['店舗のアプリが、在庫の引き当てのリクエストを、JSON で API Gateway に送ります。', 'Lambda が JSON を固定長のメッセージに変換し、Amazon MQ のキューに送信します。', '基幹システムは、今までと同じ JMS で受信し、引き当ての結果を応答のキューに送ります。', '応答のキューのメッセージで Lambda が起動し、固定長の結果を JSON に変換します。', 'Lambda が結果のイベントを、イベント基盤アカウントのイベントバスに送信します。', 'ルールが結果を店舗アカウントのキューに配信し、店舗のアプリが受信します。'], d='''し API Gateway でリクエストの検証を設定すると、必須の項目がない JSON を、Lambda に渡さずに拒否できます。
し ブローカーは、2 つの AZ のアクティブ/スタンバイ構成です。切り替わったときに、基幹システムと Lambda が両方のエンドポイントに接続し直すように設定します。
し Lambda は、同じ結果を 2 回処理することがあります。相関 ID で、処理済みの結果を判定します。
ほ リクエストの中で結果を待つ、同期の構成もあります。REST API の統合タイムアウトは既定で 29 秒のため、基幹システムの応答が遅いときには使えません。
試 「別のアカウントのアプリも、引き当ての結果を使いたい」→ イベントバスにルールを追加します。基幹システムと Lambda は変更しません。'''),
 code=dict(title='JSON を固定長に変換し、|Amazon MQ のキュー|に送信する', sec='Python ・ AWS Lambda', cap='在庫の引き当てのリクエストを固定長に変換し、STOMP で Amazon MQ に送信する Python のコード', lang='python', src='''def to_fixed(o):
    # 基幹システムの仕様：区分 2・店舗 4・商品 10・数量 5（計 21 桁）
    return "%2s%04d%-10s%05d" % (
        "HK", o["store"], o["sku"], o["qty"])

def handler(event, context):
    order = json.loads(event["body"])
    body = to_fixed(order)
    conn.send(destination="/queue/HIKIATE",
              body=body.encode("cp932"),
              headers={"correlation-id": order["requestId"],
                       "persistent": "true"})
    return {"statusCode": 202,
            "body": json.dumps({"requestId": order["requestId"]})}''', marks=[(8, 'to_fixed', '基幹システムの形式を扱うのは、この変換の関数だけです。'), (11, 'correlation-id', '後から届く結果を、元のリクエストに対応付ける相関 ID です。'), (13, '202', '受け付けたことだけを返します。結果は、後からイベントで届きます。')], d='''し `conn` は、STOMP のライブラリで作成した接続です。ブローカーのパスワードは、AWS Secrets Manager から取得します。
し `%04d` は 0 で埋めた 4 桁、`%-10s` は右側を空白で埋めた 10 桁です。桁数を超える値は、変換の前に検証します。
し `persistent` を `true` にすると、ブローカーがメッセージを保存し、切り替わった後も失われません。STOMP では、指定しないと保存されません。
ほ ActiveMQ は、JMS・AMQP・STOMP・MQTT・WebSocket に対応します。Python は STOMP、Java は JMS で、同じキューに接続できます。
注 店舗のアプリは、再試行のときも同じ `requestId` を送ります。同じ ID のリクエストを検出し、在庫を二重に引き当てないためです。'''),
 table=dict(title='既存システムとの連携を、|対応している方式|で選ぶ', cols=['既存システムの方式', '使うサービス', '理由'], rows=[('JMS・AMQP・STOMP・MQTT', 'Amazon MQ', '接続先の変更だけで、アプリのコードを保てる'), ('SOAP・独自の HTTP', 'API Gateway ＋ Lambda', 'リクエストとレスポンスの形式を変換できる'), ('SFTP・AS2 のファイル', 'Transfer Family ＋ Lambda', 'S3 に保存されたファイルを、イベントで処理できる'), ('データベースだけ', 'AWS DMS の変更データキャプチャ', 'アプリを変更せずに、行の変更を取り出せる'), ('Salesforce などの SaaS', 'Amazon AppFlow', 'コードを書かずに、S3 や Redshift に転送できる')], hi=0, d='''し AppFlow のフローは、スケジュール・イベント・オンデマンドの 3 つの方法で実行できます。
し DMS のタスクでは、全件の移行の後に、変更データキャプチャを続ける設定もできます。
ほ 新しく作るアプリの連携には、SQS・SNS・EventBridge を使います。Amazon MQ と違い、ブローカーのインスタンスタイプを選ぶ必要がありません。
試 「RabbitMQ のアプリを、コードを変更せずに移行する」→ Amazon MQ for RabbitMQ です。3 つのノードのクラスターで、冗長にできます。'''),
 quiz=[('ある保険会社は、15 の Java アプリを、JMS で ActiveMQ のブローカーに接続している。アプリのコードを変更せずに AWS へ移行し、ブローカーの運用の負担も最小にする。1 つの AZ の障害でも処理を続けたい。どうするか。', [('Amazon MQ for ActiveMQ を、アクティブ/スタンバイ構成で使う', '接続先の変更だけで JMS のコードを使えます。2 つの AZ に配置され、障害のときに切り替わります。'), ('Amazon SQS の FIFO キューに移行する', 'ブローカーの運用はなくなりますが、15 のアプリでコードかライブラリの変更が必要です。'), ('Amazon MSK のクラスターに移行する', 'Kafka の API を使うため、JMS のコードを書き直す必要があります。'), ('EC2 に ActiveMQ を構築し、2 つの AZ に配置する', 'コードは変更せずに済みますが、パッチの適用と障害の対応が自社の作業として残ります。')], 'JMS のアプリを変更しない移行先は、Amazon MQ for ActiveMQ です。'), ('ある物流会社の配車システムは、オンプレミスの Oracle Database を使っている。変更された行を、数秒で AWS の新しいアプリに送りたい。配車システムは変更できず、データベースの負荷も増やせない。どうするか。', [('AWS DMS の変更データキャプチャで、Amazon Kinesis Data Streams に送信する', 'トランザクションログから変更を読み取るため、アプリの変更も、テーブルの検索も不要です。'), ('AWS Lambda で、変更された行を 1 秒ごとに検索する', '検索のたびにデータベースの負荷が増えます。削除された行は検出できません。'), ('Amazon AppFlow で、変更を S3 に転送する', 'AppFlow は、SaaS と AWS のサービスの間の転送に使います。トランザクションログは読み取れません。'), ('Oracle Database のトリガーから、Amazon SQS に送信する', 'トリガーは書き込みの処理の中で動くため、データベースの負荷と、書き込みの時間が増えます。')], 'アプリを変更せずに行の変更を送るには、DMS の変更データキャプチャを使います。')]),

dict(skill='1.3.4',
 t='|Route 53 VPC Resolver| で、社内と AWS の名前を解決する',
 wrong='hosts ファイルに IP アドレスを書く',
 right='DNS の問い合わせを双方向に転送する',
 need='社内と VPC の両方のサーバーが、IP アドレスではなく、名前で互いに接続できるようにしたい',
 cmp='''
 s=server:社内のサーバー／12 台 | . | b=rds:Amazon RDS／注文のデータベース
 h-=doc:hosts ファイル／古い IP アドレス & d+=server:社内の DNS サーバー／条件付き転送 | . | i+=r53:Route 53 VPC Resolver／最新の IP アドレス
 [dc 本社データセンター] s h d [cloud] b i
 - s>h; s>b x IP アドレスが変更
 + s>d; d>i 名前を問い合わせ; s>b 新しい IP アドレス''',
 prob='注文のデータベースのフェイルオーバーで IP アドレスが変わり、hosts ファイルで指定していた社内の 12 台が接続できなくなった',
 key='「社内から AWS の名前」→ インバウンドエンドポイント、「VPC から社内の名前」→ アウトバウンドエンドポイントと転送ルール',
 kw=('40 の VPC に、ホストゾーンの関連付けと転送ルールをまとめて適用したい', 'Route 53 Profiles を AWS RAM で共有', '設定を追加すると、すべての VPC に反映する'),
 d='''場 在庫の API ができ、社内と AWS の連携が増えました。どちらも、相手のサーバーを IP アドレスで指定していました。
場 夜間に、注文のデータベース（RDS）がフェイルオーバーしました。社内の 12 台は、hosts ファイルに残った古い IP アドレスに接続し続けました。
し 社内のドメインは corp.minato.example、AWS の内部のドメインは aws.minato.example です。社内の DNS サーバーは、AWS のドメインの問い合わせだけを転送します。
し VPC の中の VPC Resolver は、VPC の CIDR ＋ 2 の IP アドレスで動きます。VPC の外からの問い合わせには応答しないため、インバウンドエンドポイントが必要です。
ほ Route 53 Global Resolver は、インターネット上の端末から、暗号化した DNS の問い合わせを受け取るサービスです。
試 「社内のドメインのうち、1 つのサブドメインだけを AWS で解決する」→ そのサブドメインに、転送しないシステムルールを作成します。''',
 fig=dict(title='問い合わせの向きごとに、|Resolver エンドポイント|を作成する', g='''
 s@0,0.5=server:社内のサーバー／12 台 | d@1,0.5=server:社内の DNS サーバー／corp の名前を管理 | i=r53:インバウンドエンドポイント／社内からの問い合わせ | z=r53:プライベートホストゾーン／aws.minato.example | b=rds:Amazon RDS／注文のデータベース
 . | . | o=r53:アウトバウンドエンドポイント／社内への転送 | l=r53:Resolver ルール／corp.minato.example | a=ecs:Amazon ECS／通販のアプリ
 . | . | . | w=ram:AWS RAM／ルールを共有 | .
 [dc 本社データセンター] s d [cloud] i z b o l a w [acct ネットワークアカウント] i z o l w [vpc DNS 用の VPC] i o [acct 通販アカウント] b a [vpc 通販の VPC] b a
 s>d 1; d>i 2; i>z 3; z>b dash; l>w dash; w>a dash; a>l 4; l>o; o>d 5''', steps=['社内のサーバーが、aws.minato.example の名前を、社内の DNS サーバーに問い合わせます。', '社内の DNS サーバーは、条件付き転送で、インバウンドエンドポイントに問い合わせを送ります。', 'VPC Resolver が、プライベートホストゾーンのレコードから、RDS の最新の IP アドレスを返します。', '通販のアプリが corp.minato.example を問い合わせると、共有された転送ルールに一致します。', 'アウトバウンドエンドポイントが、社内の DNS サーバーに問い合わせを転送します。'], d='''し エンドポイントの IP アドレスは、2 つ以上の AZ に配置します。セキュリティグループでは、TCP と UDP の 53 番ポートを許可します。
し データベースの名前は、RDS のエンドポイントを指す CNAME レコードにします。IP アドレスが変わっても、レコードの変更は不要です。
し 転送ルールは、AWS RAM で通販アカウントに共有し、通販の VPC に関連付けます。
ほ VPC の DHCP オプションで、社内の DNS サーバーを指定する方法もあります。社内の DNS サーバーが停止すると、VPC の中の名前も解決できなくなります。
試 「同じ問い合わせに、2 つの転送ルールが一致する」→ 最も具体的なドメイン名のルールが使われます。'''),
 code=dict(title='社内のドメインの|転送ルール|を、AWS RAM で組織に共有する', sec='YAML ・ AWS CloudFormation', cap='社内のドメインの転送ルールを作成し、AWS RAM で組織に共有する CloudFormation テンプレート', lang='yaml', src='''CorpRule:
  Type: AWS::Route53Resolver::ResolverRule
  Properties:
    RuleType: FORWARD
    DomainName: corp.minato.example
    ResolverEndpointId: !Ref OutboundEndpoint
    TargetIps:
      - { Ip: 192.168.10.53, Port: "53" }
      - { Ip: 192.168.20.53, Port: "53" }
ShareRule:
  Type: AWS::RAM::ResourceShare
  Properties:
    Name: corp-dns
    ResourceArns: [ !GetAtt CorpRule.Arn ]
    Principals: [ !Ref OrganizationArn ]''', marks=[(5, 'corp.minato.example', 'このドメインと、すべてのサブドメインの問い合わせを転送します。'), (8, '192.168.10.53', '社内の DNS サーバーを 2 台指定し、1 台の停止に備えます。'), (15, 'OrganizationArn', '組織に共有し、アカウントごとのエンドポイントの作成をなくします。')], d='''し 共有を受けたアカウントでは、`AWS::Route53Resolver::ResolverRuleAssociation` を作成し、ルールを VPC に関連付けます。
し `RuleType` には、転送する `FORWARD` のほかに、VPC Resolver が解決する `SYSTEM` があります。
し 組織に共有する前に、管理アカウントで、AWS RAM と AWS Organizations の共有を有効にします。
ほ アカウントごとにエンドポイントを作成すると、料金と設定の数が増えます。1 組をネットワークアカウントに作成し、転送ルールだけを共有します。
注 共有を解除すると、VPC との関連付けも削除されます。その時点から、社内の名前を解決できなくなります。'''),
 table=dict(title='DNS の機能を、|問い合わせの向きと内容|で選ぶ', cols=['要件', '使う機能', '主な設定'], rows=[('社内から、AWS の内部の名前を解決する', 'インバウンドエンドポイント', '社内の DNS サーバーに、条件付き転送を設定'), ('VPC から、社内の名前を解決する', 'アウトバウンドエンドポイント', '転送ルールを作成し、VPC に関連付け'), ('社内と社外に、違う IP アドレスを返す', 'スプリットホライズン DNS', '同じ名前のパブリックとプライベートのゾーン'), ('別アカウントの VPC で、内部の名前を使う', 'プライベートホストゾーン', 'ゾーンの所有者が許可し、VPC を関連付け'), ('不正なドメインへの問い合わせを拒否する', 'Route 53 Resolver DNS Firewall', 'ルールグループを、VPC に関連付け')], hi=0, d='''し プライベートホストゾーンを使う VPC では、`enableDnsHostnames` と `enableDnsSupport` を有効にします。
し プライベートホストゾーンに登録していない名前は、既定では「存在しない」と返します。同じ名前のパブリックホストゾーンには問い合わせません。
ほ GuardDuty は、不正なドメインへの問い合わせを検出するサービスです。問い合わせを拒否するには、DNS Firewall を使います。
試 「転送ルールとプライベートホストゾーンが、同じドメイン名を対象にしている」→ 転送ルールが優先され、社内の DNS サーバーに転送されます。'''),
 quiz=[('ある製造会社のデータセンターは、Direct Connect で VPC と接続している。社内のサーバーから、プライベートホストゾーンに登録したデータベースの名前を解決したい。最小の運用負担で実現するには、どうするか。', [('インバウンドエンドポイントを作成し、社内の DNS サーバーに条件付き転送を設定する', 'インバウンドエンドポイントが受け取り、VPC Resolver がプライベートホストゾーンのレコードを返します。'), ('アウトバウンドエンドポイントを作成し、転送ルールを VPC に関連付ける', 'VPC から社内への問い合わせを転送する機能です。向きが逆です。'), ('社内の DNS サーバーから、VPC の CIDR ＋ 2 の IP アドレスに転送する', 'この IP アドレスの VPC Resolver は、VPC の外からの問い合わせに応答しません。'), ('EC2 に DNS サーバーを構築し、社内からの問い合わせを VPC Resolver に転送する', '名前は解決できますが、サーバーの冗長化とパッチの適用が、運用の負担になります。')], '社内から VPC の名前を解決するには、インバウンドエンドポイントを使います。'), ('社内のドメインの転送ルールを、AWS RAM で 30 アカウントに共有した。共有は承諾したが、各アカウントの VPC から、社内のサーバーの名前を解決できない。原因はどれか。', [('共有先のアカウントで、転送ルールを VPC に関連付けていない', '共有だけでは、転送ルールは使われません。VPC に関連付けると、問い合わせが転送されます。'), ('共有先のアカウントに、アウトバウンドエンドポイントがない', '共有された転送ルールは、所有者のアカウントのアウトバウンドエンドポイントを使います。'), ('プライベートホストゾーンを、共有先の VPC に関連付けていない', '社内の名前は、社内の DNS サーバーが解決します。プライベートホストゾーンは不要です。'), ('インバウンドエンドポイントのセキュリティグループで、53 番ポートを許可していない', 'インバウンドエンドポイントは、社内から VPC への問い合わせだけに使います。')], '共有された転送ルールは、VPC に関連付けてから使えます。')]),

dict(skill='1.3.5',
 t='|EKS Hybrid Nodes| で、検査の画像を工場の中で判定する',
 wrong='検査の画像を東京に送って判定する',
 right='工場のサーバーを EKS のノードにする',
 need='検査の画像を 10 ミリ秒以内に判定し、工場の既存のサーバーも、EKS でまとめて管理したい',
 cmp='''
 c=device:検査カメラ | n+=eks:EKS Hybrid Nodes／工場で判定 | k-=eks:Amazon EKS／東京で判定 & p+=eks:Amazon EKS／東京で管理
 . | m=server:制御装置／不良品を除く | .
 [dc 加工会社の工場] c n m [cloud] k p [region 東京リージョン] k p
 - c>k bad 往復 40 ミリ秒; k>m x 間に合わない
 + c>n; n>m 数ミリ秒; n>p dash''',
 prob='検査の画像を東京の EKS で判定すると 40 ミリ秒かかり、10 ミリ秒の制限を超えてラインが止まる。回線の停止でも検査が止まる',
 key='「既存のサーバー」「EKS で管理」→ EKS Hybrid Nodes、「AWS の機器を設置」→ AWS Outposts',
 kw=('大都市のゲームの利用者に、1 桁ミリ秒のレイテンシーで応答したい', 'AWS Local Zones', 'VPC を、利用者に近い AWS の施設に拡張する'),
 d='''場 社内と AWS の名前解決が統一されました。最後は加工会社の工場です。カメラで商品の傷を検査し、制御装置が不良品を取り除きます。
場 判定が 10 ミリ秒を超えると、ラインが止まります。工場には、3 年前に購入した GPU のサーバーがあります。
し EKS Hybrid Nodes では、EKS のコントロールプレーンを AWS が管理し、ノードの OS とハードウェアを自社で管理します。
し 料金は、クラスターの料金に加えて、ハイブリッドノードの vCPU の数と時間で決まります。
ほ AWS Outposts は、AWS の機器を工場に設置するサービスです。すでにある GPU のサーバーを使う条件には合いません。
試 「AWS に接続できない工場で、Kubernetes を使う」→ EKS Anywhere です。コントロールプレーンも、自社のサーバーで動きます。''',
 fig=dict(title='|Site-to-Site VPN| で、工場のノードを EKS に接続する', g='''
 . | m=server:制御装置／不良品を除く | . | . | r=ecr:Amazon ECR／判定のイメージ
 c=device:検査カメラ | p=ci-cube:判定の Pod／GPU を使用 | n=eks:EKS Hybrid Nodes／クラスターのノード | v=vpn:Site-to-Site VPN／工場と VPC を接続 | k=eks:Amazon EKS／配送クラスターの管理
 . | . | . | . | l=logs:CloudWatch Logs／判定のログ
 [dc 加工会社の工場] c m p n [box 工場の GPU サーバー] p n [cloud] v k r l [acct 加工会社アカウント] v k r l
 n>v 1 both; v>k both; r>n 2; c>p 3; p>m 4; n>l 5''', steps=['工場のサーバーが VPN で EKS のコントロールプレーンに接続し、ノードとして参加します。', 'EKS が判定の Pod を割り当て、工場のノードが、Amazon ECR からイメージを取得します。', '検査カメラの画像は、工場の中の判定の Pod に送ります。', 'Pod が数ミリ秒で判定して結果を送り、制御装置が不良品を取り除きます。', '判定のログだけを、東京の CloudWatch Logs に送ります。画像は送りません。'], d='''し クラスターには、工場のノードと Pod の IP アドレスの範囲を登録します。VPC と重複しない、プライベートアドレスの範囲を使います。
し 工場から東京へは TCP の 443 番、東京から工場へは TCP の 10250 番のポートを許可します。
し 東京までの接続は、100 Mbps 以上の帯域と、200 ミリ秒以内の往復の遅延が推奨されます。判定は工場の中で終わるため、この遅延の影響を受けません。
ほ Amazon VPC CNI は、ハイブリッドノードでは使えません。Pod のネットワークには、Cilium か Calico を使います。
試 「工場のノードだけに、判定の Pod を配置する」→ ノードにラベルを付け、Pod のノードアフィニティで指定します。
注 加工会社の VPC は、通販の VPC と IP アドレスの範囲が重複しています。このため、Transit Gateway ではなく、VPC に VPN を直接接続します。'''),
 code=dict(title='工場のサーバーを、|nodeadm| で EKS クラスターに登録する', sec='YAML ・ Amazon EKS', cap='工場のサーバーが、東京の配送クラスターに参加するための設定ファイルと、実行するコマンド', lang='yaml', src='''# nodeConfig.yaml
apiVersion: node.eks.aws/v1alpha1
kind: NodeConfig
spec:
  cluster:
    name: haiso
    region: ap-northeast-1
  hybrid:
    ssm:
      activationCode: "<アクティベーションコード>"
      activationId: "<アクティベーション ID>"

# 工場のサーバーで実行: nodeadm init -c file://nodeConfig.yaml''', marks=[(6, 'haiso', '東京リージョンにある、配送クラスターの名前です。'), (9, 'ssm', 'Systems Manager のハイブリッドアクティベーションで、一時認証情報を取得します。'), (13, 'nodeadm init', '設定ファイルを読み込み、サーバーをノードとして登録します。')], d='''し アクティベーションの期限は、既定で 24 時間、最長で 30 日です。登録できる台数の既定は 1 台なので、サーバーの台数を指定します。
し ハイブリッドノードの IAM ロールは、`HYBRID_LINUX` のアクセスエントリで、クラスターへの参加を許可します。
ほ 社内に認証局（CA）があるときは、IAM Roles Anywhere を使います。X.509 証明書を使って、一時認証情報を取得します。
試 「すでにあるクラスターに、工場のノードを追加する」→ クラスターのリモートネットワークの設定は、作成した後でも追加できます。
注 アクティベーションコードがあると、サーバーを登録できます。Git のリポジトリには保存しません。'''),
 table=dict(title='アプリの実行場所を、|機器と AWS への接続|で選ぶ', cols=['サービス', '使う機器と場所', '向く場面'], rows=[('EKS Hybrid Nodes', '自社のサーバー', '東京の EKS で管理する。AWS への接続が必要'), ('EKS Anywhere', '自社のサーバー', 'AWS と切断した環境で、Kubernetes を使う'), ('ECS Anywhere', '自社のサーバー', '社内で ECS のタスクを実行。AWS への接続が必要'), ('AWS Outposts', 'AWS の機器を、自社の建物に設置', 'EC2・EBS・RDS を、同じ API で社内に配置'), ('AWS Local Zones', '大都市の近くにある AWS の施設', '近くの利用者に、1 桁ミリ秒で応答')], hi=0, d='''し ECS Anywhere は、AWS への接続が切れても、実行中のタスクを続けます。新しいタスクの起動には、AWS への接続が必要です。
し Outposts のラックは、AWS が設置と保守を行います。EKS のノードと EBS を使えるのは、42U のラックです。
ほ AWS Wavelength は、通信会社の 5G ネットワークの中で、EC2 などを実行するサービスです。
注 Outposts のサーバー（1U・2U）では、EBS と RDS を使えません。使えるのは、EC2 や ECS などです。'''),
 quiz=[('ある病院は、規制により、患者のデータを建物の外に保存できない。EC2・EBS・RDS を使うアプリを、AWS と同じ API で動かし、機器の保守も AWS に委任したい。どうするか。', [('AWS Outposts のラックを、病院の建物に設置する', 'EC2・EBS・RDS を建物の中で実行できます。ラックの設置と保守は、AWS が行います。'), ('AWS Outposts のサーバー（2U）を、病院の建物に設置する', 'EC2 は建物の中で使えますが、EBS と RDS には対応していません。'), ('最寄りの AWS Local Zones に、アプリとデータベースを配置する', 'AWS の施設で処理するため、患者のデータが建物の外に保存されます。'), ('EKS Hybrid Nodes で、病院のサーバーをノードにする', 'コンテナは建物の中で動きますが、EC2・EBS・RDS は使えず、機器の保守も残ります。')], 'EC2・EBS・RDS を建物の中で使うには、AWS Outposts のラックを選びます。'), ('ある海運会社は、船の中のサーバーで Kubernetes のアプリを動かす。衛星回線は数日切れることがあり、その間も、アプリの更新と Pod の追加が必要である。どうするか。', [('EKS Anywhere で、コントロールプレーンも船の中のサーバーに置く', 'AWS と切断した環境で動くため、回線が切れている間も、更新と Pod の追加ができます。'), ('EKS Hybrid Nodes で、船の中のサーバーをノードにする', 'コントロールプレーンは AWS のリージョンにあり、切断中は更新も Pod の追加もできません。'), ('ECS Anywhere で、船の中のサーバーを登録する', '実行中のタスクは続きますが、切断中は更新できません。Kubernetes のアプリにも対応しません。'), ('AWS Local Zones に、EKS のノードを配置する', '陸上の AWS の施設で実行するため、衛星回線が切れると、船から使えません。')], '切断した環境で Kubernetes を管理するには、EKS Anywhere を使います。')])]
SERVICES = [('dx', 'AWS Direct Connect', '本社のデータセンターと AWS を、専用線で接続する'),
 ('vpn', 'Site-to-Site VPN', 'インターネット経由の IPsec の接続。専用線の予備にも使う'),
 ('tgw', 'AWS Transit Gateway', '多数の VPC と、社内の回線を 1 か所に集約する'),
 ('datasync', 'AWS DataSync', '大量のファイルの差分を転送し、内容を検証する'),
 ('sgw', 'S3 File Gateway', '社内のアプリから、NFS・SMB で S3 を使う'),
 ('mq', 'Amazon MQ', 'ActiveMQ と RabbitMQ の、マネージドなメッセージブローカー'),
 ('r53', 'Route 53 VPC Resolver', '社内と VPC の間で、DNS の問い合わせを転送する'),
 ('eks', 'EKS Hybrid Nodes', '自社のサーバーを、Amazon EKS のノードとして使う')]
SOURCES = ['https://aws.amazon.com/directconnect/sla/|AWS Direct Connect のサービスレベルアグリーメント',
 'https://aws.amazon.com/directconnect/resiliency-recommendation/|Direct Connect：回復性の推奨事項',
 'https://aws.amazon.com/directconnect/faqs/|AWS Direct Connect のよくある質問',
 'https://docs.aws.amazon.com/vpc/latest/tgw/how-transit-gateways-work.html|Transit Gateway：経路の優先順位',
 'https://aws.amazon.com/datasync/faqs/|AWS DataSync のよくある質問',
 'https://aws.amazon.com/storagegateway/faqs/|AWS Storage Gateway のよくある質問',
 'https://aws.amazon.com/amazon-mq/faqs/|Amazon MQ のよくある質問',
 'https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-considerations.html|Route 53：プライベートホストゾーンの考慮事項',
 'https://aws.amazon.com/eks/faqs/|Amazon EKS のよくある質問']
