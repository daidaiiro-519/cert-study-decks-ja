# -*- coding: utf-8 -*-
"""SAP-C03 分野1 その4（タスク 1.3：ハイブリッドクラウドの統合）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-1d', task='1.3', title='ハイブリッド接続の設計', part_title='分野1 その4', task_ja='ハイブリッドクラウドの統合パターンを設計する',
 hero=('社内と AWS を、', '止まらない線でつなぐ'), hero_sub='Direct Connect・Site-to-Site VPN・Transit Gateway・DataSync・Storage Gateway・Amazon MQ・VPC Resolver・Outposts',
 intro='みなと商店グループには、本社のデータセンター、3 つの倉庫、買収した加工会社の工場があります。基幹システムはまだデータセンターで動き、AWS のサービスと毎日データをやり取りしています。このデッキでは、回線を冗長にする、ファイルとメッセージをつなぐ、名前解決と実行場所をそろえる、の 3 つを扱います。',
 how_title='ハイブリッドは、|回線・データ・実行場所|で考える',
 how=[('1. 回線をつなぐ', 'blue', 'onprem:データセンター|2 本の回線 -> tgw:Transit Gateway|全 VPC へ', ['安定した帯域は Direct Connect、すぐに使える接続は VPN です。', '求められる可用性で、回線と拠点の数を決めます。', '名前解決は、VPC Resolver のエンドポイントで双方向にします。']),
      ('2. データをつなぐ', 'purple', 'onprem:ファイル|NFS・SMB -> datasync:DataSync|S3・EFS・FSx', ['まとめて転送・同期するなら DataSync です。', '社内から使い続けるなら Storage Gateway です。', '取引先との SFTP なら Transfer Family です。']),
      ('3. 実行する場所', 'green', 'ecs:ECS・EKS|管理は AWS -> onprem:工場・店舗|実行は現地', ['既存のサーバーを使うなら、ECS Anywhere か EKS Hybrid Nodes です。', 'AWS の機器を置くなら Outposts です。', '都市の近くで低い遅延が要るなら Local Zones です。'])],
 how_note='ハイブリッドの問題では、止まってよい時間、データの向きと頻度、処理をどこで行う必要があるかを読み取ります。「すぐに」「最も安い」「99.99%」のような条件が、回線の選び方を決めます。',
 goal='回線・データ・名前・実行場所をつなぐ', back='7 の間違いを直した構成', frame='社内と AWS をつないだ構成',
 zones=[('社内', 'gray', 1, ['⑦onprem:工場のサーバー|EKS Hybrid Nodes', '③onprem:ファイルサーバー|DataSync で同期', '④sgw:S3 File Gateway|よく使う分を手元に']),
        ('接続', 'blue', 1, ['①dx:Direct Connect 2 拠点|別々の場所と機器', '②vpn:VPN の予備|暗号化した迂回路', '⑥r53:VPC Resolver|双方向の名前解決']),
        ('AWS', 'green', 1, ['tgw:Transit Gateway|40 の VPC へ', '⑤mq:Amazon MQ|基幹の通信をそのまま', 's3:S3|文書と売上'])],
 links=['a>d', 'b>e', 'c>f', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループのハイブリッド構成の完成図です。左が社内、中央が接続、右が AWS です。番号は、このあとのケースの番号と同じです。',
 closing=('止まってよい時間と、', 'データの向きを読む'),
 rules=[('回線は場所も分ける', '1 か所に 2 本では、拠点の障害に備えられない'), ('転送と利用を区別する', '運ぶなら DataSync、使い続けるなら Storage Gateway'), ('実行場所の理由を確かめる', '遅延・データの場所・既存の機器のどれが条件かを見る')],
 next='次は「分野1 その5・ネットワークの設計」（タスク 1.4）',
 terms={'BGP': '経路の情報を交換する、ネットワークの機器どうしの規格', '条件付き転送': 'ドメイン名ごとに、問い合わせを送る先の DNS サーバーを変える設定', 'Direct Connect': 'データセンターと AWS を専用線でつなぐサービス', 'オンプレミス': '自社の建物やデータセンターに置いた設備'})
CASES = [
dict(skill='1.3.1', wrong='1 か所に専用線を 1 本', right='2 つの拠点から専用線を引く',
 need='拠点の停止でも基幹システムとの通信を続け、99.99% の可用性を満たしたい',
 L=[('onprem', 'データセンター', ''), ('dx', '専用線 1 本', '1 つの拠点'), ('tgw', 'AWS', '')], Lc=['拠点の停止で全通信が切断', '機器の保守でも停止'],
 R=[('onprem', 'データセンター', 'ルーター 2 台'), ('dx', '① 2 拠点・4 本', '別々の機器'), ('tgw', 'AWS', '')], Rc=['機器と拠点の停止に耐える', 'SLA 99.99% の構成'],
 prob='専用線の接続拠点で停電があり、40 アカウントと基幹システムの通信が 5 時間止まった',
 key='「99.99%」「拠点の障害」→ 複数の拠点で、別々の機器に専用線を引く（最大回復性）',
 kw=('Direct Connect で 99.99%', '2 拠点 × 別々の機器', '99.9% は 2 拠点に 1 本ずつ'),
 story='みなと商店グループの基幹システムは、Direct Connect で AWS とつながっています。接続拠点の停電で、注文の確定に必要な在庫の確認ができず、通販サイトと 30 店舗の売上が 5 時間止まりました。',
 fig=dict(title='|拠点・機器・回線|のどれが停止しても続ける',
  groups=[('onprem', '本社データセンター', 0, 0, 0, 2), ('n', '接続拠点 A・B', 1, 0, 2, 2), ('region', '東京リージョン', 3, 0, 4, 2)],
  nodes=dict(r1=('ci-tool', 'ルーター 1', '', 0, 0), r2=('ci-tool', 'ルーター 2', '', 0, 2), a1=('dx', '拠点 A', '機器 1・2', 1, 0), b1=('dx', '拠点 B', '機器 1・2', 1, 2), g=('dx', 'DX ゲートウェイ', '', 3, 1), t=('tgw', 'Transit Gateway', '40 の VPC', 4, 1), cw=('cloudwatch', 'CloudWatch', '接続の状態', 4, 2)),
  edges=[('r1', 'a1', 1, ''), ('r2', 'b1', None, ''), ('a1', 'g', 2, ''), ('b1', 'g', None, ''), ('g', 't', 3, ''), ('g', 'cw', 4, '')],
  steps=['データセンターの 2 台のルーターから、別々の接続拠点に回線を引きます。通信会社と経路も分けます。', '各拠点で 2 本ずつ、別々の AWS の機器に接続します。', 'Direct Connect ゲートウェイから Transit Gateway を通り、全アカウントの VPC に届きます。', '接続の状態を CloudWatch で監視します。フェイルオーバーテストで BGP を止め、切り替わりを定期的に確かめます。']),
 code=dict(title='BGP を止めて、|切り替わりを確かめる|', sec='AWS Direct Connect ・ フェイルオーバーテスト', cap='拠点 A の仮想インターフェイスの BGP を、30 分だけ停止するもの', lang='bash',
  src='''aws directconnect start-bgp-failover-test \\
  --virtual-interface-id dxvif-a1example \\
  --test-duration-in-minutes 30

# 拠点 B に切り替わったかを、社内から確かめる
traceroute 10.20.1.10

aws directconnect list-virtual-interface-test-history \\
  --virtual-interface-id dxvif-a1example''', marks=[(1, 'start-bgp-failover-test', '回線を抜かずに、BGP のセッションだけを止めます。'), (3, '30', '指定した時間が過ぎると、自動で元に戻ります。')]),
 table=dict(title='回復性のモデルは、|SLA|で選ぶ', cols=['モデル', '構成', '備えられる障害'], rows=[('最大回復性（99.99%）', '2 拠点以上で、別々の機器に 2 本ずつ', '機器・回線・拠点の停止'), ('高い回復性（99.9%）', '2 拠点に 1 本ずつ', '機器か、1 つの拠点の停止'), ('開発とテスト', '1 拠点で、別々の機器に 2 本', '機器の停止だけ')], hi=0),
 quiz=[('重要な基幹システムを Direct Connect で AWS と接続する。99.99% の SLA と、接続拠点の停止への対応が必要である。どの構成か。',
  [('2 つの拠点のそれぞれで、別々の機器に終端する専用線を 2 本ずつ引く', '拠点の停止と機器の停止が重なっても、通信が続きます。'), ('1 つの拠点で、別々の機器に終端する専用線を 4 本引く', '本数は多くても、拠点の停止で全部が切れます。'), ('2 つの拠点に、専用線を 1 本ずつ引く', '99.9% の構成です。拠点が停止している間は 1 本だけになります。'), ('1 本の専用線に、仮想インターフェイスを 4 つ作る', '同じ回線を共有するため、回線の停止で全部が切れます。')]),
  ('専用線を 2 拠点に引いたが、拠点 A の障害のとき、通信の切り替えに 90 秒以上かかった。物理的な障害の検出を早くするには、どうするか。',
  [('ルーターで BFD（双方向転送検出）を有効にする', 'BGP の既定の待ち時間より速く、1 秒未満で障害を検出できます。'), ('専用線の帯域を増やす', '帯域を増やしても、障害の検出の時間は変わりません。'), ('MACsec を有効にする', '回線の暗号化の機能で、障害の検出には影響しません。'), ('仮想インターフェイスの MTU を大きくする', '1 回に送る大きさの設定で、検出の時間は変わりません。')])]),

dict(skill='1.3.1', wrong='新しい回線の開通を待つ', right='VPN を予備と先行に使う',
 need='倉庫を来週つなぎ、専用線の開通後は VPN を安い予備として残したい',
 L=[('onprem', '新しい倉庫', '来週稼働'), ('dx', '専用線', '開通まで 2 か月'), ('tgw', 'AWS', '')], Lc=['稼働に間に合わない', '専用線の予備もない'],
 R=[('onprem', '新しい倉庫', ''), ('vpn', '② VPN', 'インターネット経由'), ('tgw', 'Transit Gateway', '')], Rc=['数日で接続できる', '専用線の停止時に自動で迂回'],
 prob='倉庫の稼働は来週なのに、専用線の開通に 2 か月かかり、在庫の連携を始められない',
 key='「すぐに接続」「費用を抑えた予備」→ Site-to-Site VPN。「帯域と遅延の安定」→ 専用線',
 kw=('安い予備・すぐに接続', 'Site-to-Site VPN', '経路は専用線が優先される'),
 story='本社の専用線は、2 つの拠点に分けました。次に、新しい倉庫をつなぎます。専用線は申し込みから開通まで 2 か月かかりますが、倉庫は来週から出荷を始めます。扱うのは在庫のデータだけで、短い時間の帯域の低下は許されます。',
 fig=dict(title='専用線の停止を、|BGP の経路|で迂回する',
  groups=[('onprem', '新しい倉庫', 0, 0, 0, 2), ('region', '東京リージョン', 3, 0, 4, 2)],
  nodes=dict(r=('ci-tool', '倉庫のルーター', 'BGP', 0, 1), d=('dx', 'Direct Connect', '2 か月後に開通', 1, 0), n=('internet', 'インターネット', '', 1, 2), v=('vpn', 'VPN 接続', 'トンネル 2 本', 2, 2), t=('tgw', 'Transit Gateway', '経路を選択', 3, 1), w=('ecs', '在庫サービス', '', 4, 1)),
  edges=[('r', 'n', 1, ''), ('n', 'v', None, ''), ('v', 't', 2, ''), ('r', 'd', 3, ''), ('d', 't', None, ''), ('t', 'w', 4, '')],
  steps=['先に、倉庫のルーターからインターネット経由で VPN を張ります。通信は IPsec で暗号化されます。', 'VPN 接続には 2 本のトンネルがあり、別々の AZ に終端します。両方を設定します。', '専用線が開通したら、同じ経路を BGP で広告します。', 'Transit Gateway は、同じ経路なら専用線を優先します。専用線が停止すると、VPN に切り替わります。']),
 code=dict(title='VPN を、|Transit Gateway|につなぐ', sec='Site-to-Site VPN ・ CloudFormation', cap='倉庫のルーターとの VPN を、BGP を使って作るテンプレート', lang='yaml',
  src='''WarehouseRouter:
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
    StaticRoutesOnly: false''', marks=[(5, 'BgpAsn', '倉庫のルーターの番号です。BGP で経路を交換します。'), (12, 'TransitGatewayId', '仮想プライベートゲートウェイではなく、Transit Gateway につなぐと、複数の VPN で帯域を増やせます。'), (13, 'StaticRoutesOnly', 'false で、停止したときの経路の切り替えが自動になります。')]),
 table=dict(title='接続の方法は、|期限・帯域・費用|で選ぶ', cols=['方法', '長所', '注意'], rows=[('Site-to-Site VPN', '数日で使える。費用が低い。暗号化される', '帯域と遅延はインターネットの状態で変わる'), ('Direct Connect', '帯域と遅延が安定。転送の料金が低い', '開通に時間がかかる。既定では暗号化されない'), ('Direct Connect ＋ VPN', '専用線の上を IPsec で暗号化する', '機器の設定と、VPN の帯域の上限'), ('Accelerated VPN', '近いエッジから AWS のネットワークに入る', 'Transit Gateway への接続が必要')], hi=0),
 quiz=[('Direct Connect を 1 本使っている。停止のときだけ、低い帯域でもよいので自動で通信を続けたい。費用は最小にしたい。どうするか。',
  [('同じ Transit Gateway に Site-to-Site VPN を追加し、BGP で同じ経路を広告する', '通常は専用線が優先され、停止すると VPN に切り替わります。'), ('別の拠点に、2 本目の Direct Connect を引く', '可用性は高くなりますが、費用が最小になりません。'), ('停止のたびに、担当者が VPN を作成する', '自動で切り替わらず、停止の時間が長くなります。'), ('同じ拠点の専用線に、2 つ目の仮想インターフェイスを追加する', '同じ回線の上なので、回線の停止に備えられません。')]),
  ('規制により、データセンターと AWS の間のすべての通信を暗号化する。10 Gbps の専用接続の帯域を下げずに実現したい。どうするか。',
  [('対応する拠点の専用接続で MACsec を有効にする', '回線の層で暗号化するため、10 Gbps の帯域を保てます。'), ('Direct Connect は既定で暗号化されるため、何もしない', '専用線は、既定では暗号化されません。'), ('1 本の Site-to-Site VPN を専用線の上に張る', '暗号化できますが、トンネルの帯域が上限になります。'), ('Direct Connect ゲートウェイに ACM の証明書を付ける', 'ゲートウェイは TLS を終端しません。')])]),

dict(skill='1.3.2', wrong='夜間のスクリプトでコピー', right='DataSync で同期する',
 need='80 TB のファイルを検証しながら移し、その後は毎晩の差分だけを同期したい',
 L=[('onprem', 'ファイルサーバー', '80 TB'), ('ci-code', '自作のスクリプト', '1 本ずつ順番'), ('s3', 'S3', '')], Lc=['朝までに終わらない', '欠けたファイルに気付かない'],
 R=[('onprem', 'ファイルサーバー', 'NFS'), ('datasync', '③ DataSync', '並列・検証つき'), ('s3', 'S3', '')], Rc=['差分だけを転送', '内容の一致を自動で確認'],
 prob='自作のスクリプトのコピーが朝までに終わらず、途中で欠けたファイルにも気付けなかった',
 key='「大量のファイルの転送」「定期的な差分」「検証」→ AWS DataSync',
 kw=('大量のファイルを検証つきで同期', 'AWS DataSync', '帯域の上限も指定できる'),
 story='本社のファイルサーバーには、商品の写真と伝票が 80 TB あります。AWS の分析で使うため、夜間のスクリプトでコピーしていました。月末はファイルが多く、朝の業務の時間まで続いて、専用線の帯域を使い切りました。',
 fig=dict(title='エージェントが読み、|並列で転送|する',
  groups=[('onprem', '本社データセンター', 0, 0, 1, 2), ('acct', 'データアカウント', 3, 0, 4, 2)],
  nodes=dict(f=('onprem', 'NFS サーバー', '80 TB', 0, 1), a=('datasync', 'エージェント', '仮想マシン', 1, 1), e=('privatelink', 'VPC エンドポイント', '専用線を経由', 2, 1), t=('datasync', 'DataSync タスク', '毎晩 1 時', 3, 1), s=('s3', 'S3', '写真と伝票', 4, 1), cw=('cloudwatch', '結果の記録', '件数・検証', 3, 2)),
  edges=[('f', 'a', 1, ''), ('a', 'e', 2, ''), ('e', 't', None, ''), ('t', 's', 3, ''), ('t', 'cw', 4, '')],
  steps=['データセンターに置いたエージェントが、NFS か SMB でファイルを読みます。', '専用線と VPC エンドポイントを通り、TLS で暗号化して並列に転送します。', '毎晩、転送元と転送先を比べ、変わったファイルだけを送ります。', '転送の後に内容の一致を検証し、件数と失敗を記録します。']),
 code=dict(title='|帯域と時刻|を決めて、差分を送る', sec='AWS DataSync ・ タスクの作成', cap='AWS CLI で、毎晩 1 時に差分を送るタスクを作るもの', lang='bash',
  src='''aws datasync create-task \\
  --name photos-nightly \\
  --source-location-arn "$NFS_LOCATION" \\
  --destination-location-arn "$S3_LOCATION" \\
  --schedule 'ScheduleExpression=cron(0 16 * * ? *)' \\
  --options '{
    "TransferMode": "CHANGED",
    "VerifyMode": "ONLY_FILES_TRANSFERRED",
    "BytesPerSecond": 62500000,
    "PreserveDeletedFiles": "PRESERVE" }\'''', marks=[(5, 'cron', '時刻は UTC です。16 時は、日本時間の午前 1 時です。'), (7, 'CHANGED', '前回から変わったファイルだけを送ります。'), (9, 'BytesPerSecond', '業務の通信を妨げないよう、毎秒 500 Mb に制限します。')]),
 table=dict(title='ファイルの移動は、|向きと使い方|で選ぶ', cols=['サービス', '向く場面'], rows=[('AWS DataSync', '大量のファイルの移行と、定期的な同期。NFS・SMB・HDFS・ほかのクラウドから'), ('AWS Storage Gateway', '社内のアプリが、AWS の保存先を使い続ける'), ('AWS Transfer Family', '取引先が SFTP・FTPS・AS2 でファイルを送る'), ('S3 のレプリケーション', 'S3 のバケットどうしの、継続的なコピー'), ('AWS DMS', 'データベースの行を、変更も含めて移す')], hi=0),
 quiz=[('データセンターの NFS に 80 TB のファイルがある。1 Gbps の専用線で Amazon EFS に移し、切り替えの日まで毎晩差分を反映する。権限とタイムスタンプを保ち、内容を検証したい。最も手間が少ない方法はどれか。',
  [('DataSync のタスクを作り、スケジュールで差分を転送する', '並列の転送、属性の保持、検証、スケジュールを備えています。'), ('EFS を社内からマウントし、rsync を cron で実行する', '並列化、検証、失敗への対応を自分で作る必要があります。'), ('S3 File Gateway を置き、NFS のファイルをコピーする', '保存先は S3 で、EFS にはなりません。'), ('Transfer Family の SFTP サーバーに、手でアップロードする', '差分の検出と、毎晩の自動化ができません。')]),
  ('DataSync のタスクで、業務時間中に専用線の帯域が不足する。転送の完了は翌朝でよい。どうするか。',
  [('タスクの帯域の上限を設定し、時間帯に合わせて変更する', '実行中のタスクでも上限を変えられ、業務の通信を守れます。'), ('検証を無効にする', '帯域の使い方はほとんど変わらず、欠けたファイルに気付けなくなります。'), ('エージェントを 3 台に増やす', '転送が速くなり、帯域の不足がさらに進みます。'), ('転送先を別のリージョンに変える', '社内からの回線の使用量は変わりません。')])]),

dict(skill='1.3.2', wrong='社内のストレージを増設', right='S3 File Gateway を置く',
 need='倉庫のアプリを変えずに、保存先を S3 にし、最近のファイルは速く読みたい',
 L=[('onprem', '倉庫のアプリ', 'SMB で保存'), ('ebs', '社内ディスク', '残り 5%'), ('ci-warn', '増設', '毎年')], Lc=['容量の追加に数か月', '古い写真も高い装置に保存'],
 R=[('onprem', '倉庫のアプリ', 'SMB のまま'), ('sgw', '④ File Gateway', '最近の分を保持'), ('s3', 'S3', '全ファイル')], Rc=['容量の追加が不要', '古い分は安いクラスへ'],
 prob='検品の写真で倉庫のディスクがいっぱいになり、毎年、装置を買い足している',
 key='「アプリは NFS・SMB のまま」「手元にキャッシュ」「保存は S3」→ S3 File Gateway',
 kw=('社内のアプリから NFS・SMB で S3 を使う', 'S3 File Gateway', '1 ファイル＝ 1 オブジェクト'),
 story='本社の写真は、S3 に同期できました。倉庫では、検品のアプリが SMB の共有フォルダーに写真を保存し続けています。アプリは変更できず、ディスクの残りは 5% です。見返すのは、ほとんどが直近 1 か月の写真です。',
 fig=dict(title='よく使うファイルだけを、|手元に残す|',
  groups=[('onprem', '倉庫', 0, 0, 1, 2), ('acct', 'データアカウント', 2, 0, 4, 2)],
  nodes=dict(a=('ci-file', '検品のアプリ', 'SMB', 0, 1), g=('sgw', 'S3 File Gateway', 'キャッシュ 2 TB', 1, 1), s=('s3', 'S3', '1 写真＝1 個', 2, 1), l=('s3gir', '低頻度のクラス', '30 日後に移動', 3, 0), r=('rekognition', '画像の分析', '同じ写真を利用', 3, 2), at=('athena', '一覧の集計', '', 4, 2)),
  edges=[('a', 'g', 1, ''), ('g', 's', 2, ''), ('s', 'l', 3, ''), ('s', 'r', 4, ''), ('r', 'at', None, '')],
  steps=['アプリは、今までと同じ共有フォルダーに書き込みます。', 'ゲートウェイが手元のキャッシュに保存し、HTTPS で S3 に送ります。最近のファイルは、キャッシュから読みます。', 'S3 のライフサイクルで、30 日を過ぎた写真を安いストレージクラスに移します。', '写真は通常の S3 オブジェクトなので、AWS の分析サービスからそのまま使えます。']),
 table=dict(title='Storage Gateway は、|社内での見え方|で選ぶ', cols=['種類', '社内での見え方', '向く場面'], rows=[('S3 File Gateway', 'NFS・SMB の共有フォルダー', 'ファイルを S3 に保存し、AWS でも使う'), ('Volume Gateway（キャッシュ型）', 'iSCSI のディスク', '主な保存先を AWS にし、よく使う分を手元に置く'), ('Volume Gateway（保管型）', 'iSCSI のディスク', '全部を手元に置き、AWS に非同期でバックアップする'), ('Tape Gateway', '仮想のテープ装置', '既存のバックアップソフトを変えず、テープをなくす')], hi=0),
 code=dict(title='共有フォルダーを、|バケットに対応|させる', sec='AWS Storage Gateway ・ SMB ファイル共有', cap='AWS CLI で、検品の写真の SMB 共有を作るもの', lang='bash',
  src='''aws storagegateway create-smb-file-share \\
  --client-token kenpin-2026 \\
  --gateway-arn "$GATEWAY_ARN" \\
  --role "$S3_ACCESS_ROLE" \\
  --location-arn arn:aws:s3:::minato-kenpin \\
  --default-storage-class S3_STANDARD \\
  --authentication ActiveDirectory \\
  --cache-attributes CacheStaleTimeoutInSeconds=300''', marks=[(5, 'location-arn', '共有フォルダーの中身が、このバケットのオブジェクトになります。'), (7, 'ActiveDirectory', '社内のアカウントで、フォルダーの利用を許可します。'), (8, 'CacheStale…', 'S3 に直接置いたファイルを、5 分後に社内の一覧へ反映します。')]),
 quiz=[('社内のバックアップソフトは、テープ装置への書き込みにしか対応しない。ソフトと手順を変えずに、テープの保管と輸送をなくしたい。最も適切なものはどれか。',
  [('Tape Gateway を仮想のテープ装置として接続する', 'ソフトはテープと同じ方法で書き込み、データは S3 のアーカイブに保存されます。'), ('S3 File Gateway の共有フォルダーに書き込む', 'ソフトが、フォルダーへの書き込みに対応していません。'), ('DataSync で、テープ装置の内容をコピーする', 'DataSync は、テープ装置を転送元にできません。'), ('Volume Gateway の保管型を使う', '見えるのは iSCSI のディスクで、テープ装置ではありません。')]),
  ('S3 File Gateway を 2 つの倉庫に置き、同じバケットを共有している。横浜で保存したファイルが、神戸の一覧にしばらく出ない。どうするか。',
  [('神戸のファイル共有で、キャッシュの更新（自動の間隔か RefreshCache）を設定する', 'ゲートウェイは、ほかの場所からの変更を自動では知りません。更新すると一覧に反映されます。'), ('バケットを倉庫ごとに分ける', '互いのファイルが見えなくなり、要件に合いません。'), ('S3 のバージョニングを有効にする', '版は残りますが、一覧の更新はされません。'), ('キャッシュのディスクを増やす', '保持できる量が増えるだけで、変更は検出されません。')])]),

dict(skill='1.3.3', wrong='基幹システムを一度に作り直す', right='変換の層を間に置く',
 need='固定長と JMS しか話せない基幹システムを変えずに、新しい API から使いたい',
 L=[('ecs', '新しいアプリ', 'JSON・REST'), ('ci-warn', '全面の作り直し', '3 年'), ('onprem', '基幹システム', 'JMS・固定長')], Lc=['完成まで新機能を出せない', '一度の切り替えで危険が大きい'],
 R=[('apigw', 'API Gateway', 'JSON'), ('lambda', '⑤ 変換と MQ', 'JMS につなぐ'), ('onprem', '基幹システム', '変更なし')], Rc=['基幹は変更しない', '機能ごとに置き換えられる'],
 prob='基幹システムの全面の作り直しに 3 年かかり、その間、新しいアプリから在庫を使えない',
 key='「JMS・AMQP・MQTT のまま」→ Amazon MQ。「新しく作る」→ SQS・SNS・EventBridge',
 kw=('JMS・AMQP のアプリを変えずに移す', 'Amazon MQ', '新しく作るなら SQS・SNS'),
 story='本社の基幹システムは、20 年前の Java で作られ、JMS のメッセージと固定長のファイルしか扱えません。スマートフォンのアプリから店舗の在庫を引き当てたいのですが、基幹システムを変更できる担当者は 2 人だけです。',
 fig=dict(title='新しい API と、|既存の通信方式|を変換する',
  groups=[('acct', '連携アカウント', 1, 0, 3, 2), ('onprem', '本社データセンター', 4, 0, 4, 2)],
  nodes=dict(u=('users', 'スマホのアプリ', 'JSON', 0, 0), g=('apigw', 'API Gateway', '形式の検証', 1, 0), f=('lambda', '変換の関数', 'JSON → 固定長', 2, 0), q=('mq', 'Amazon MQ', 'ActiveMQ', 3, 0), k=('onprem', '基幹システム', 'JMS', 4, 0), f2=('lambda', '変換の関数', '固定長 → JSON', 3, 2), e=('eventbridge', 'EventBridge', '在庫の変更', 2, 2), n=('ecs', '新しいサービス', '', 1, 2)),
  edges=[('u', 'g', 1, ''), ('g', 'f', None, ''), ('f', 'q', 2, ''), ('q', 'k', 3, ''), ('q', 'f2', 4, ''), ('f2', 'e', None, ''), ('e', 'n', 5, '')],
  steps=['アプリは、API Gateway に JSON で要求を送ります。形式の誤りは、ここで返します。', '関数が JSON を固定長の電文に変え、Amazon MQ のキューに入れます。', '基幹システムは、今までと同じ JMS でキューから受け取ります。変更は接続先だけです。', '基幹システムの応答も、キューから関数が受け取ります。', '関数が JSON のイベントに変えて発行します。新しいサービスは、基幹の形式を知らずに使えます。']),
 code=dict(title='|固定長の電文|に変えて、キューに入れる', sec='AWS Lambda ・ 変換の関数', cap='在庫の引き当ての JSON を、固定長の電文に変える Python のコード', lang='python',
  src='''def to_telegram(o):
    # 基幹の仕様：区分 2・店 4・商品 10・数量 5（計 21 桁）
    return "%2s%04d%-10s%05d" % (
        "HK", o["store"], o["sku"], o["qty"])

def handler(event, context):
    order = json.loads(event["body"])
    body = to_telegram(order)
    conn.send(destination="/queue/HIKIATE",
              body=body.encode("cp932"),
              headers={"correlation-id": order["requestId"]})
    return {"statusCode": 202,
            "body": json.dumps({"requestId": order["requestId"]})}''', marks=[(8, 'to_telegram', '基幹の形式を知るのは、この変換の層だけです。'), (11, 'correlation-id', '後から届く応答を、元の要求に結び付ける番号です。'), (12, '202', '受け付けたことだけを返します。結果は後で通知します。')]),
 table=dict(title='既存との連携は、|相手が話せる方式|で選ぶ', cols=['相手の方式', '使うもの', '理由'], rows=[('JMS・AMQP・STOMP・MQTT', 'Amazon MQ', '接続先を変えるだけで、コードを保てる'), ('SOAP・独自の HTTP', 'API Gateway ＋ Lambda', '要求と応答の形式を変換できる'), ('ファイルの受け渡し', 'Transfer Family ＋ Lambda', '届いたファイルをイベントで処理する'), ('データベースだけ', 'AWS DMS の変更データキャプチャ', 'アプリを変えずに、行の変更を取り出す'), ('SaaS', 'Amazon AppFlow', 'コードなしで S3 や Redshift へ送る')], hi=0),
 quiz=[('オンプレミスの Java アプリは、JMS で ActiveMQ のブローカーを使っている。コードをほとんど変えずに AWS へ移し、ブローカーの運用も減らしたい。最も適切なものはどれか。',
  [('Amazon MQ for ActiveMQ の、アクティブ/スタンバイ構成に移す', '同じ JMS で使え、2 つの AZ で冗長になります。'), ('Amazon SQS の標準キューに移す', 'API が異なるため、コードの変更が必要です。'), ('Amazon MSK に移す', 'Kafka の API への書き換えと、処理の方法の変更が必要です。'), ('EC2 に ActiveMQ を自分で構築する', 'コードは保てますが、ブローカーの運用が残ります。')]),
  ('基幹システムの注文テーブルの変更を、数秒で AWS の新しいサービスに伝えたい。基幹のアプリもデータベースの定義も変更できない。どうするか。',
  [('AWS DMS の変更データキャプチャで、変更を Kinesis Data Streams に送る', 'データベースのログから変更を読むため、アプリを変えません。'), ('アプリに、EventBridge へ発行する処理を追加する', 'アプリを変更できないという条件に反します。'), ('1 日 1 回、全件をファイルに出力する', '数秒で伝えることができません。'), ('Lambda で、1 秒ごとに全件を検索する', '基幹の負荷が増え、削除された行も分かりません。')])]),

dict(skill='1.3.4', wrong='名前を hosts に手で書く', right='VPC Resolver で転送する',
 need='社内と AWS のどちらからも、互いのサーバーを名前で呼べるようにしたい',
 L=[('onprem', '社内のサーバー', ''), ('ci-doc', 'hosts ファイル', '手作業で更新'), ('rds', 'AWS の DB', 'IP が変わる')], Lc=['IP の変更で接続できない', '40 アカウント分の更新'],
 R=[('onprem', '社内の DNS', '条件付き転送'), ('r53', '⑥ VPC Resolver', '両方向の口'), ('rds', 'AWS の DB', '名前で接続')], Rc=['どちらからも名前で解決', 'ルールを全アカウントで共有'],
 prob='AWS の IP が変わるたびに、社内のサーバーの hosts を直し、漏れたサーバーが接続できない',
 key='「社内 → AWS の名前」→ インバウンド。「AWS → 社内の名前」→ アウトバウンド ＋ 転送ルール',
 kw=('社内と AWS で互いに名前解決', 'インバウンド／アウトバウンドエンドポイント', 'VPC から見た DNS の向き'),
 story='変換の層で、社内と AWS の連携が増えました。どちらも相手を IP アドレスで指定していたため、データベースのフェイルオーバーで IP が変わった夜、社内の 12 台のサーバーが接続できなくなりました。',
 fig=dict(title='問い合わせの向きごとに、|2 つのエンドポイント|を置く',
  groups=[('onprem', '本社データセンター', 0, 0, 1, 2), ('acct', 'ネットワークアカウント', 2, 0, 3, 2), ('acct2', '業務アカウント', 4, 0, 4, 2)],
  nodes=dict(s=('onprem', '社内のサーバー', '', 0, 0), d=('ci-list', '社内の DNS', 'corp.minato', 1, 1), i=('r53', 'インバウンド', '社内 → AWS', 2, 0), o=('r53', 'アウトバウンド', 'AWS → 社内', 2, 2), z=('r53', 'プライベート', 'ホストゾーン', 3, 0), ram=('ram', 'AWS RAM', '転送ルールを共有', 3, 2), a=('ecs', '業務アプリ', '', 4, 2)),
  edges=[('s', 'd', 1, ''), ('d', 'i', 2, ''), ('i', 'z', 3, ''), ('a', 'ram', 4, ''), ('ram', 'o', None, ''), ('o', 'd', 5, '')],
  steps=['社内のサーバーは、いつもの社内 DNS に問い合わせます。', '社内 DNS は、aws.minato の問い合わせだけを、インバウンドエンドポイントの IP に転送します。', 'VPC Resolver が、プライベートホストゾーンの記録を返します。', '業務アプリの VPC には、AWS RAM で共有した転送ルールを関連付けます。', 'corp.minato の問い合わせは、アウトバウンドエンドポイントから社内 DNS に転送されます。']),
 code=dict(title='|corp.minato| を、社内 DNS に転送する', sec='Route 53 VPC Resolver ・ CloudFormation', cap='社内のドメインの転送ルールを作り、組織に共有するテンプレート', lang='yaml',
  src='''CorpRule:
  Type: AWS::Route53Resolver::ResolverRule
  Properties:
    RuleType: FORWARD
    DomainName: corp.minato
    ResolverEndpointId: !Ref OutboundEndpoint
    TargetIps:
      - { Ip: 192.168.10.53, Port: "53" }
      - { Ip: 192.168.20.53, Port: "53" }
ShareRule:
  Type: AWS::RAM::ResourceShare
  Properties:
    Name: corp-dns
    ResourceArns: [ !GetAtt CorpRule.Arn ]
    Principals: [ !Ref OrganizationArn ]''', marks=[(5, 'DomainName', 'このドメインと、その下の名前だけを転送します。'), (6, 'OutboundEndpoint', '2 つ以上の AZ に IP を置き、冗長にします。'), (15, 'OrganizationArn', '組織に共有すると、各アカウントにエンドポイントを作らずに済みます。')]),
 table=dict(title='DNS の設計は、|誰がどの名前を聞くか|で決める', cols=['要件', '使うもの'], rows=[('社内から、AWS の内部の名前を解決', 'インバウンドエンドポイント ＋ 社内 DNS の条件付き転送'), ('AWS から、社内の名前を解決', 'アウトバウンドエンドポイント ＋ 転送ルール'), ('同じ名前で、社内と社外の答えを変える', '同名のパブリックとプライベートのホストゾーン（スプリットホライズン）'), ('別アカウントの VPC で、同じ内部の名前を使う', 'プライベートホストゾーンを複数の VPC に関連付け'), ('危険なドメインへの問い合わせを止める', 'Route 53 VPC Resolver DNS Firewall')], hi=0),
 quiz=[('オンプレミスのサーバーから、VPC の RDS を db.aws.example という内部の名前で呼びたい。プライベートホストゾーンはある。ほかに必要な設定はどれか。',
  [('インバウンドエンドポイントを作り、社内 DNS から aws.example を転送する', 'VPC の DNS は、VPC の外から直接は使えません。インバウンドエンドポイントが受け口になります。'), ('アウトバウンドエンドポイントを作り、aws.example を転送する', 'VPC から社内への向きで、逆です。'), ('社内 DNS から、VPC の「ネットワークアドレス＋2」の IP に直接転送する', 'その IP は、VPC の外からの問い合わせに応答しません。'), ('プライベートホストゾーンを、社内のネットワークに関連付ける', '関連付けられるのは VPC だけです。')]),
  ('30 アカウントの VPC から、社内の corp.example を解決したい。費用と設定の数を最小にするには、どうするか。',
  [('ネットワークアカウントにアウトバウンドエンドポイントと転送ルールを 1 組作り、AWS RAM でルールを共有する', '各アカウントは、共有されたルールを VPC に関連付けるだけです。'), ('30 アカウントのそれぞれに、アウトバウンドエンドポイントを作る', 'エンドポイントの料金と設定が、30 組分になります。'), ('すべての VPC の DHCP オプションを、社内 DNS に変える', 'AWS の内部の名前の解決にも影響し、社内 DNS の停止が全 VPC に及びます。'), ('全 VPC に、社内のサーバーの記録を持つホストゾーンを作る', '社内の変更のたびに、手で更新が必要です。')])]),

dict(skill='1.3.5', wrong='工場の処理もリージョンで', right='必要な場所で実行する',
 need='検査の画像を 10 ミリ秒以内に判定し、工場の既存のサーバーも EKS で管理したい',
 L=[('onprem', '工場のカメラ', ''), ('eks', '東京の EKS', '往復 40 ミリ秒'), ('ci-warn', 'ラインが停止', '判定が遅れる')], Lc=['回線の停止で検査も止まる', '遅延の要件を満たせない'],
 R=[('onprem', '工場のカメラ', ''), ('eks', '⑦ Hybrid Nodes', '工場で実行'), ('cloudwatch', '東京で管理', '')], Rc=['数ミリ秒で判定', '管理は同じ EKS で行う'],
 prob='検査の画像を東京に送って判定し、往復の遅延と回線の停止で、工場のラインが止まる',
 key='「既存のサーバー＋ EKS」→ Hybrid Nodes。「AWS の機器を設置」→ Outposts',
 kw=('既存のサーバーを EKS のノードにする', 'EKS Hybrid Nodes', '切断が続くなら EKS Anywhere'),
 story='名前解決がそろい、加工会社の工場も AWS とつながりました。工場では、カメラで商品の傷を検査します。判定が 10 ミリ秒を超えるとラインが止まるため、東京のリージョンでは間に合いません。工場には、3 年前に買ったサーバーがあります。',
 fig=dict(title='管理は東京で、|実行は工場|で行う',
  groups=[('region', '東京リージョン', 0, 0, 1, 2), ('onprem', '加工会社の工場', 3, 0, 4, 2)],
  nodes=dict(cp=('eks', 'EKS', 'コントロールプレーン', 0, 0), ecr=('ecr', 'ECR', '判定のイメージ', 0, 1), cw=('cloudwatch', 'CloudWatch', 'ログと指標', 0, 2), t=('tgw', 'Transit Gateway', '', 1, 0), d=('dx', '専用線・VPN', '', 2, 0), n=('onprem', 'Hybrid Nodes', '既存のサーバー', 3, 0), p=('ci-cube', '判定の Pod', 'GPU', 3, 1), c=('ci-search', '検査カメラ', '', 4, 1), s=('ci-tool', '制御装置', '不良品を除く', 4, 2)),
  edges=[('cp', 't', 1, ''), ('t', 'd', None, ''), ('d', 'n', None, ''), ('n', 'p', 2, ''), ('c', 'p', 3, ''), ('p', 's', 4, ''), ('p', 'cw', 5, '')],
  steps=['EKS のコントロールプレーンは、東京で AWS が運用します。', '工場のサーバーが、専用線か VPN を通してノードとして参加し、判定の Pod を動かします。', 'カメラの画像は、工場の中だけで処理します。', '結果を数ミリ秒で制御装置に送ります。', 'ログと指標だけを東京に送ります。']),
 code=dict(title='工場のサーバーを、|ノードとして登録|する', sec='Amazon EKS Hybrid Nodes ・ nodeadm', cap='工場のサーバーで、EKS クラスターに参加するための設定', lang='yaml',
  src='''# nodeConfig.yaml
apiVersion: node.eks.aws/v1alpha1
kind: NodeConfig
spec:
  cluster:
    name: minato-factory
    region: ap-northeast-1
  hybrid:
    ssm:
      activationCode: "<有効化コード>"
      activationId: "<有効化 ID>"

# 実行： nodeadm init -c file://nodeConfig.yaml''', marks=[(6, 'minato-factory', 'リージョンの EKS クラスターに参加します。'), (9, 'ssm', 'Systems Manager のハイブリッドアクティベーションか、IAM Roles Anywhere で、一時的な認証情報を受け取ります。')]),
 table=dict(title='実行する場所は、|条件の理由|で選ぶ', cols=['選択肢', '機器', '向く条件'], rows=[('EKS Hybrid Nodes', '自社のサーバー', '管理は AWS に任せる。リージョンとの安定した接続がある'), ('EKS Anywhere', '自社のサーバー', '切断された場所でも、クラスターの全部を現地で動かす'), ('ECS Anywhere', '自社のサーバー', 'ECS で管理する。外への通信が中心の処理'), ('AWS Outposts', 'AWS の機器を設置', 'EC2・EBS・RDS などを、同じ API で現地に置く'), ('AWS Local Zones', 'AWS の施設', '大都市の利用者に、数ミリ秒で応答する')], hi=0),
 quiz=[('規制により、患者のデータを病院の建物の外に出せない。EC2・EBS・RDS を AWS と同じ API で使い、機器の保守は AWS に任せたい。最も適切なものはどれか。',
  [('病院に AWS Outposts を設置する', 'AWS の機器を建物の中に置き、同じ API とサービスで使えます。'), ('EKS Hybrid Nodes で、病院のサーバーを登録する', 'コンテナは動きますが、EC2 と RDS は使えず、機器の保守も残ります。'), ('最寄りの AWS Local Zones を使う', 'AWS の施設で処理するため、建物の外にデータが出ます。'), ('リージョンに置き、カスタマーマネージドキーで暗号化する', '暗号化しても、データは建物の外に保存されます。')]),
  ('船の中で Kubernetes のアプリを動かす。衛星回線は数日切れることがあり、その間もクラスターの操作が必要である。最も適切なものはどれか。',
  [('EKS Anywhere で、コントロールプレーンも船の中に置く', 'リージョンに接続できない間も、クラスターの全機能を使えます。'), ('EKS Hybrid Nodes で、船のサーバーを登録する', 'コントロールプレーンがリージョンにあるため、切断中は操作できません。'), ('Fargate でアプリを動かす', 'リージョンの中で実行され、船では動きません。'), ('AWS Local Zones にクラスターを作る', '陸上の施設なので、回線が切れると使えません。')])]),
]
SERVICES = [('dx', 'AWS Direct Connect', 'データセンターと AWS を専用線でつなぐ'), ('vpn', 'Site-to-Site VPN', 'インターネットを通る、暗号化された接続。専用線の予備にも使う'), ('tgw', 'AWS Transit Gateway', '多数の VPC と社内の回線を、1 か所でつなぐ'), ('datasync', 'AWS DataSync', '大量のファイルを、検証しながら転送・同期する'), ('sgw', 'AWS Storage Gateway', '社内のアプリから、NFS・SMB・iSCSI・テープとして AWS の保存先を使う'), ('mq', 'Amazon MQ', 'ActiveMQ と RabbitMQ のマネージドなブローカー'), ('r53', 'Route 53 VPC Resolver', '社内と VPC の間で、DNS の問い合わせを転送する'), ('eks', 'EKS Hybrid Nodes', '自社のサーバーを、EKS のノードとして使う'), ('onprem', 'AWS Outposts', 'AWS の機器を、自社の建物に設置して使う')]
SOURCES = [D + x for x in ('directconnect/latest/UserGuide/resiliency_toolkit.html|Direct Connect：回復性ツールキット', 'directconnect/latest/UserGuide/resiliency_failover.html|Direct Connect：フェイルオーバーテスト', 'Route53/latest/DeveloperGuide/resolver.html|Route 53 VPC Resolver', 'decision-guides/latest/decision-guides/choosing-aws-storage-service.html|AWS のストレージサービスの選び方', 'eks/latest/userguide/hybrid-nodes-overview.html|EKS Hybrid Nodes の概要', 'AmazonECS/latest/developerguide/ecs-anywhere.html|ECS：外部インスタンス', 'eks/latest/userguide/eks-outposts.html|EKS：Outposts への配置')] + ['https://aws.amazon.com/datasync/faqs/|AWS DataSync のよくある質問', 'https://aws.amazon.com/storagegateway/faqs/|AWS Storage Gateway のよくある質問']
