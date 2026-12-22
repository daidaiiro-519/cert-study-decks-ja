"""SCS-C03 タスク 3.3 の原稿（内容だけ）。組み立ては scs_make.py。"""
from scs_make import *
D = Deck('scs-3c', '3.3', 'ネットワークの保護',
  title='SCS-C03 対策 分野3 その3・ネットワークセキュリティコントロール（物語つき網羅版）',
  task_ja='ネットワークセキュリティコントロールを設計し、トラブルシューティングする',
  task_en='Design and troubleshoot network security controls')
D.items = [
 ('S1', 'Design and troubleshoot appropriate network controls to permit or prevent network traffic as required (for example, security groups, network ACLs, AWS Network Firewall).', '必要に応じてネットワークトラフィックを許可または禁止するための適切なネットワークコントロールを設計し、トラブルシューティングする（セキュリティグループ、ネットワーク ACL、AWS Network Firewall など）', [1,2,3,4]),
 ('S2', 'Design secure connectivity between hybrid and multi-cloud networks (for example, AWS Site-to-Site VPN, AWS Direct Connect, MAC Security [MACsec]).', 'ハイブリッドネットワークとマルチクラウドネットワークの間のセキュアな接続を設計する（AWS Site-to-Site VPN、AWS Direct Connect、MAC セキュリティ（MACsec）など）', [5,6,7]),
 ('S3', 'Determine and configure security workload requirements for communication between hybrid environments and AWS (for example, by using AWS Verified Access).', 'ハイブリッド環境と AWS の間の通信に関するセキュリティワークロード要件を判断し、設定する（AWS Verified Access の使用など）', [8,9]),
 ('S4', 'Design network segmentation based on security requirements (for example, north/south and east/west traffic protections, isolated subnets).', 'セキュリティ要件に基づいてネットワークセグメンテーションを設計する（north-south と east-west のトラフィック保護、分離されたサブネットなど）', [10,11,12]),
 ('S5', 'Identify unnecessary network access (for example, AWS Verified Access, Network Access Analyzer, Amazon Inspector network reachability findings).', '不必要なネットワークアクセスを特定する（AWS Verified Access、Network Access Analyzer、Amazon Inspector のネットワーク到達可能性の検出結果など）', [13,14]),
]
D.phases = [('許可と拒否', 1, 4), ('ハイブリッド接続', 5, 9), ('ネットワークの分離', 10, 12), ('不要な経路の発見', 13, 14)]

D.case(1, '', wrong='IP の範囲を広く許可する', right='SG を送信元に指定して許可する',
 when='通信のルールの見直し',
 need='Web、アプリ、データベースの間で、必要な通信だけを許可したい',
 prob='データベースの SG が、VPC 全体の 10.0.0.0/16 を許可している',
 key='「特定の役割のサーバーだけを許可し、台数が変わっても直さない」→ SG の参照',
 story='サーバーの中の守りが整い、次は通信です。分野2 の侵害で、攻撃者は Web サーバーから、直接データベースに接続できました。データベースのルールは「VPC の中なら全部」を許可していました。',
 L=f('w ec2 Web|侵害された台 0,0!; a ec2 アプリ|同じ VPC 1,1; d rds データベース|10.0.0.0/16 2,0!', 'w>d! a>d'),
 R=f('w ec2 Web|web-sg 0,0; a ec2 アプリ|app-sg 1,0; d rds データベース|app-sg だけ 2,0; l alb ALB|alb-sg 0,1', 'w>a a>d l>w'),
 mech=m('3 層構成の SG の参照', 'c cloudfront CloudFront|入口 0,0; l alb ALB|443 番 2,0; w ec2 Web|alb-sg から 4,0; a ec2 アプリ|web-sg から 4,2; d rds データベース|app-sg から 2,2; n sg 戻りの通信|自動で許可 0,2',
   'c>l:1 l>w:2 w>a:3 a>d:4 d>n', '入口を限定する｜ALB は、CloudFront からの 443 番だけを受け付けます。','SG で指定する｜IP ではなく alb-sg を送信元にすると、ALB の IP が変わっても直しません。','次の段階も同じ｜アプリは、web-sg を付けた台からの通信だけを受け付けます。','データベースを守る｜app-sg からの 5432 番だけを許可し、Web からは届きません。'),
 code=code('EC2','アプリからだけデータベースを許可','データベースの SG に、app-sg を送信元とする受信のルールを追加する CloudFormation','yaml','''
DbFromApp:
  Type: AWS::EC2::SecurityGroupIngress
  Properties:
    GroupId: !Ref DbSg
    IpProtocol: tcp
    FromPort: 5432
    ToPort: 5432
    SourceSecurityGroupId: !Ref AppSg
    Description: "app to db (PostgreSQL)"''', (4,'ルールを追加する、データベースの SG です。'), (8,'IP の範囲ではなく、app-sg を付けたリソースだけを許可します。'), (9,'目的を書くと、後で不要なルールを見つけやすくなります。')),
 table=t('セキュリティグループとネットワーク ACL', '比べる点｜SG と NACL', '''適用する場所｜SG は ENI、NACL はサブネット
状態の記録｜SG はあり（戻りは自動）、NACL はなし
書けるルール｜SG は許可だけ、NACL は許可と拒否
評価の順番｜SG はすべて合わせる、NACL は番号の小さい順
向いている用途｜SG は役割ごとの許可、NACL は IP の拒否''', 1, 'SG の参照は、同じ VPC のほか、同じリージョンの VPC ピアリングでも使えます。Transit Gateway では、Transit Gateway とアタッチメントの両方で機能を有効にすると、受信のルールで使えます。途中にファイアウォールがある経路では使えません。'),
 quiz=[q('みなと商店のアプリは Auto Scaling で台数と IP が変わります。データベースには、アプリからの接続だけを許可します。運用が最も少ない設定はどれですか。','データベースの SG で、アプリの SG を送信元に指定する','同じ SG が付いた新しい台も自動で許可され、IP の管理が不要になります','アプリの台が増えるたびに、IP を SG に追加する｜増減に追い付かず、不要な IP のルールも残ります','アプリのサブネットからのすべてのポートを、NACL で許可する｜同じサブネットのほかの台と、不要なポートも許可されます','データベースを公開し、強いパスワードを設定する｜不要な経路ができ、パスワードの試行の攻撃を受けます'),
  q('みなと商店は、攻撃元の 1 つの IP からの通信を、サブネットのすべての EC2 で拒否したいと考えています。CloudFront や WAF を通らない TCP の通信です。どれを使用しますか。','ネットワーク ACL に、小さい番号の拒否のルールを追加する','SG には拒否のルールがなく、NACL ならサブネット全体で特定の IP を拒否できます','SG に、その IP の拒否のルールを追加する｜SG に書けるのは許可だけで、拒否のルールは作れません','IAM ポリシーの aws:SourceIp で拒否する｜AWS の API の呼び出しの条件で、サーバーへの TCP の通信は制御しません','Route 53 で、その IP の名前解決を止める｜攻撃者が IP で接続すると、DNS の設定は使われません')])

D.case(2, '', wrong='受信のルールだけを直す', right='NACL でエフェメラルポートを許可',
 when='NACL の追加の翌日',
 need='NACL を追加しても、必要な通信が切れないようにしたい',
 prob='NACL で 443 番の受信を許可したのに、お客様の接続がタイムアウトする',
 key='「SG は正しいのに接続できず、受信は ACCEPT、送信は REJECT」→ NACL の一時ポート',
 story='SG の整理の後、運用担当は公開サブネットに独自の NACL を追加しました。受信の 443 番を許可しましたが、サイトは表示されません。担当者は SG の受信をすべて許可し、さらに広げようとしました。',
 L=f('u users お客様|443 番で接続 0,0; n nacl NACL|受信だけ許可 1,0!; w alb ALB|応答が戻らない 2,0!', 'u>n n>w!', '次の対応：SG をすべて許可する'),
 R=f('u users お客様|一時ポートで受信 0,0; n nacl NACL|送信も許可 1,0; w alb ALB|応答が届く 2,0; f cloudwatch フローログ|REJECT を確認 1,1', 'u>n n>w f>n'),
 mech=m('NACL を通るリクエストとレスポンス', 'u users ブラウザ|50001 番 0,0; i nacl 受信のルール|宛先 443 2,0; s sg SG|受信 443 4,0; a alb ALB|応答を作る 4,2; o nacl 送信のルール|宛先 1024-65535 2,2; b users ブラウザへ|50001 番に戻る 0,2',
   'u>i:1 i>s:2 s>a a>o:3 o>b:4', 'リクエストを許可する｜受信のルールで、宛先が 443 番の通信を許可します。','SG を通る｜SG は接続を記録するため、応答は自動で許可します。','応答を調べる｜NACL は記録しないため、応答も送信のルールで調べます。','一時ポートへ戻る｜お客様の側のポートは OS ごとに違うため、1024〜65535 を許可します。'),
 code=code('VPC','フローログで方向を見分ける','ALB の ENI のフローログの抜粋（接続元、宛先、ポート、結果）。同じ接続の 2 行を比べます','text','''
srcaddr       dstaddr       srcport dstport action
203.0.113.8   10.0.1.20     50001   443     ACCEPT
10.0.1.20     203.0.113.8   443     50001   REJECT''', (2,'リクエストは、SG と NACL の両方の受信のルールを通りました。'), (3,'応答だけが REJECT です。SG は応答を自動で許可するため、原因は NACL の送信のルールです。')),
 table=t('接続できないときに、順に見る場所', '症状｜原因の候補', '''受信が REJECT｜SG か NACL の受信のルール
受信は ACCEPT、応答は REJECT｜NACL の送信のルール
記録がない｜ルートテーブル・IP の間違い・手前の装置
すぐに拒否される（refused）｜アプリが起動していない・ポートの違い
一部のサブネットだけ失敗｜サブネットごとの NACL とルート''', 1, '到達可能性アナライザー（Reachability Analyzer）は、送信元と宛先を指定すると、経路と、止めている設定を表示します。実際のパケットは送らず、設定から調べます。実際に届いた通信の結果は、フローログで確認します。'),
 quiz=[q('みなと商店の EC2 に接続できません。フローログでは、受信は ACCEPT、その応答は REJECT です。SG は 443 番の受信を許可しています。どう直すべきですか。','NACL の送信のルールで、一時ポートへの通信を許可する','NACL は状態を記録しないため、応答も送信のルールで許可する必要があります','SG の送信のルールに、443 番を追加する｜SG は受信を許可した接続の応答を、自動で許可します','NACL の受信のルールで、443 番の番号を小さくする｜受信は ACCEPT のため、受信のルールには問題がありません','EC2 に、もう 1 つの Elastic IP を付ける｜受信は届いているため、IP の追加では応答の拒否は直りません'),
  q('みなと商店の NACL の受信のルールは次のとおりです。203.0.113.9 からの攻撃が、まだ届いています。原因はどれですか。','100 番の許可が先に一致し、110 番の拒否が評価されない','NACL は番号の小さい順に評価し、最初に一致したルールで決まります','NACL には、拒否のルールを書けない｜拒否を書けないのは SG で、NACL では許可と拒否の両方を書けます','拒否のルールには、送信のルールも必要になる｜受信を拒否すれば、その IP からのリクエストは届きません','最後の「*」のルールが、すべてを許可している｜「*」のルールは、どれにも一致しない通信を拒否します',
   code=code('','','','text','''
100  TCP 443  0.0.0.0/0        ALLOW
110  TCP 443  203.0.113.9/32   DENY
*    ALL      0.0.0.0/0        DENY'''))])

D.case(3, '', wrong='外向きの通信を全部許可', right='Network Firewall でドメインを制限',
 when='外への通信の確認',
 need='サーバーから外への通信を、必要なドメインだけに限定したい',
 prob='侵害のとき、サーバーは攻撃者のサイトへ自由にデータを送れた',
 key='「外向きの通信を、ドメイン名の許可リストで制限」→ Network Firewall のステートフルルール',
 story='入る通信は絞れました。しかし、出る通信は「すべて許可」のままです。分野2 の侵害では、サーバーが攻撃者のサイトにデータを送っていました。SG ではドメイン名を指定できません。',
 L=f('e ec2 EC2|侵害された台 0,0; n nat NAT|すべて通す 1,0!; x internet 攻撃者のサイト|データを送信 2,0!', 'e>n n>x!'),
 R=f('e ec2 EC2|全 VPC 0,0; f nfw Network Firewall|許可リスト 1,0; n nat NAT|検査の後 2,0; d r53 DNS Firewall|名前解決も制限 0,1; l s3 アラートのログ|拒否を記録 1,1', 'e>f f>n f>l e>d'),
 mech=m('検査用 VPC に外向きの通信を集約する構成', 'v vpcsvc 各 VPC|14 個 0,1; t tgw Transit Gateway|検査へ転送 2,1; f nfw Network Firewall|SNI と Host 4,1; n nat NAT ゲートウェイ|許可した通信 4,2; i igw インターネット|決済・更新 2,2; l cloudwatch ログ|拒否した名前 4,0',
   'v>t:1 t>f:2 f>n:3 n>i f>l:4', '通信を集める｜14 個の VPC の既定のルートを、Transit Gateway に向けます。','名前を調べる｜TLS の SNI と HTTP の Host で、宛先のドメインを確認します。','許可だけを通す｜許可リストにない通信は、破棄してログに残します。','調整する｜最初はアラートだけで記録し、必要な宛先を集めてから拒否します。'),
 code=code('AWS Network Firewall','許可するドメインのルールグループ','検査用の VPC に集めた通信から、2 つのドメインだけを許可するルールグループ','json','''
{
  "RuleVariables": {"IPSets": {
    "HOME_NET": {"Definition":
      ["10.0.0.0/8"]}}},
  "RulesSource": {"RulesSourceList": {
    "Targets": [
      ".payment.example",
      "repo.minato.example"
    ],
    "TargetTypes": ["TLS_SNI", "HTTP_HOST"],
    "GeneratedRulesType": "ALLOWLIST"
  }}
}''', (3,'既定は、ファイアウォールの VPC の範囲だけです。集約するときは、全 VPC の範囲を書きます。'), (7,'先頭の「.」で、サブドメインも含みます。'), (11,'一覧にないドメインへの HTTP と HTTPS を拒否します。')),
 table=t('通信の制御に使うサービスの選び方', '必要なこと｜サービス', '''IP とポートで、役割ごとに許可する｜セキュリティグループ
ドメイン名、プロトコル、侵入のパターンで調べる｜Network Firewall
悪いドメインの名前解決を止める｜Route 53 Resolver DNS Firewall
Web のリクエストの内容を調べる｜AWS WAF
他社のファイアウォール製品を使う｜Gateway Load Balancer''', 1, 'SNI は、送信側が別の名前に変えられます。DNS Firewall と組み合わせるか、名前解決した IP と一致するかを確かめるターゲットタイプを追加します。DNS だけでも、IP を直接指定する通信は止められません。'),
 quiz=[q('みなと商店は、14 個の VPC から外への HTTPS を、許可したドメインだけに制限します。1 か所で管理し、拒否した通信を記録したいと考えています。どうすべきですか。','検査用の VPC に Network Firewall を置き、ドメインの許可リストを設定する','Transit Gateway で通信を集め、TLS の SNI を使って許可と記録ができます','各 VPC の SG に、許可するドメイン名を書く｜SG に指定できるのは IP、プレフィックスリスト、SG で、ドメイン名は使えません','NAT ゲートウェイに、WAF の Web ACL を関連付ける｜WAF は NAT ゲートウェイには関連付けられません','NACL で、すべての送信を拒否する｜必要な決済や更新の通信も止まり、ドメイン名での許可もできません'),
  q('みなと商店は、検査用の VPC（10.9.0.0/16）の Network Firewall に、ドメインの許可リストを設定しました。ほかの VPC からの通信は、一覧にないドメインにも接続できます。原因はどれですか。','HOME_NET が既定のままで、ほかの VPC の範囲を含んでいない','既定の HOME_NET はファイアウォールの VPC の範囲で、ほかの VPC の通信は検査の対象になりません','ドメインの一覧の先頭に、「.」がない｜サブドメインが一致しないだけで、一覧にない名前が許可される原因ではありません','NAT ゲートウェイの IP が、変わっていない｜変換後の IP の問題で、ドメインの検査には影響しません','CloudTrail で、データイベントを記録していない｜API の操作の記録で、通信の検査には関係がありません')])

D.case(4, '', wrong='行きだけを検査に通す', right='アプライアンスモードを有効にする',
 when='ファイアウォールの追加の後',
 need='暗号化された通信の内容も調べ、接続が切れないようにしたい',
 prob='検査を入れた後、AZ をまたぐ通信だけが途中で切れる',
 key='「検査用の VPC を通すと、一部の通信が切れる」→ 非対称ルーティング。アプライアンスモード',
 story='Network Firewall の導入の後、2 つの AZ の間の通信だけが、数秒で切れるようになりました。行きは AZ-a、戻りは AZ-c のファイアウォールを通り、途中の接続と判断できていませんでした。',
 L=f('a ec2 AZ-a の EC2|リクエスト 0,0; f nfw 検査（AZ-a）|行きだけ 1,0; b ec2 AZ-c の EC2|応答 2,0; g nfw 検査（AZ-c）|戻りだけ 1,1!', 'a>f f>b b>g! g>a!'),
 R=f('a ec2 AZ-a の EC2|リクエスト 0,0; t tgw Transit Gateway|アプライアンスモード 1,0; f nfw 同じ検査|行きと戻り 1,1; b ec2 AZ-c の EC2|応答 2,0', 'a>t t>f b>t'),
 mech=m('行きと戻りを同じ AZ で検査する構成', 'c ec2 クライアント|社内の CA を信頼 0,0; f nfw 復号|対象の通信だけ 2,0; r nfw ルール|内容を検査 4,0; e nfw 再び暗号化|宛先へ送る 4,2; s internet 宛先|外部のサイト 2,2; a acm ACM|CA の証明書 0,2',
   'c>f:1 a>f:2 f>r:3 r>e e>s:4', 'TLS の検査を設定する｜対象の IP とポートを決め、それ以外は復号しません。','証明書を用意する｜外向きの検査では、CA の証明書を ACM に登録し、台に信頼させます。','内容を調べる｜復号した HTTP の内容に、Suricata 互換のルールを適用します。','宛先に送る｜調べた後にもう一度暗号化し、宛先に送ります。'),
 code=code('AWS Network Firewall','Suricata 互換のステートフルルール','外への SSH を 22 番以外で使う通信と、IP を直接指定した HTTP を拒否します','text','''
reject ssh $HOME_NET any -> $EXTERNAL_NET !22 (
  msg:"SSH on non-standard port";
  flow:to_server; sid:1001; rev:1;)

reject http $HOME_NET any -> $EXTERNAL_NET any (
  http.host; content:".";
  pcre:"/^(?:[0-9]{1,3}\\.){3}[0-9]{1,3}$/";
  msg:"HTTP to IP address";
  flow:to_server; sid:1002; rev:1;)''', (1,'ポートではなくプロトコルで見分けるため、22 番以外の SSH も分かります。'), (7,'Host が IP の形のリクエストです。DNS の検査を避ける通信に多く見られます。'), (9,'ルールごとに、重複しない番号（sid）を付けます。紙面のため、1 つのルールを改行しています。')),
 table=t('Network Firewall のトラブルシューティング', '症状｜原因の候補', '''AZ をまたぐ通信が切れる｜アプライアンスモードが無効
NAT の先の応答が戻らない｜NAT のサブネットの戻りのルート
TLS の検査の後に証明書のエラー｜クライアントが CA を信頼していない
検査を追加した直後に切れる｜既存の TLS の接続は切れて、つなぎ直す
QUIC の通信を調べられない｜UDP の QUIC は復号の対象外。拒否する
許可したのに止まる｜ルールの評価の順番と、既定のアクション''', 0, 'Transit Gateway に直接接続する Network Firewall もあります。検査用の VPC とサブネットを自分で作る必要がなく、アプライアンスモードはいつも有効です。通信は、VPC ではなく Transit Gateway のルートテーブルで送ります。'),
 quiz=[q('みなと商店は、Transit Gateway と検査用の VPC で、VPC の間の通信を検査しています。同じ AZ の通信は成功しますが、AZ をまたぐ通信はタイムアウトします。どうすべきですか。','検査用の VPC のアタッチメントで、アプライアンスモードを有効にする','接続の間、行きと戻りが同じ AZ のファイアウォールを通るようになります','ファイアウォールのルールで、すべての通信を許可する｜ルールの前に、戻りだけが別の装置に届くため解決しません','各 VPC に、NAT ゲートウェイを追加する｜VPC の間の通信の経路には関係がありません','Transit Gateway の ASN を変更する｜BGP で使う番号で、AZ の選び方は変わりません'),
  q('みなと商店は、外への HTTPS の内容を Network Firewall で調べる設定をしました。すべてのサーバーで、証明書のエラーが出ています。原因はどれですか。','検査に使う CA の証明書を、サーバーの信頼する一覧に追加していない','ファイアウォールが作る証明書を検証するには、発行した CA をクライアントが信頼する必要があります','SG で、443 番の送信を許可していない｜接続が始まらず、証明書のエラーではなくタイムアウトになります','Network Firewall が、HTTPS に対応していない｜TLS の検査に対応しており、復号して調べられます','宛先のサイトの証明書が、すべて期限切れになっている｜すべてのサイトで同時に起きるとは考えられません')])

D.case(5, '', wrong='1 本のトンネルだけで接続', right='Site-to-Site VPN を 2 トンネルに',
 when='新しい倉庫との接続',
 need='倉庫と AWS を、インターネットの上で安全に、止まらずに接続したい',
 prob='トンネル 1 本と古い暗号で接続し、AWS の保守で 40 分止まった',
 key='「短い期間で、暗号化した接続をオンプレミスと作る」→ Site-to-Site VPN。2 本のトンネルと BGP',
 story='干物の新しい倉庫ができ、在庫のシステムを AWS と接続します。急いで VPN を作りましたが、設定したトンネルは 1 本だけでした。暗号の設定は、10 年前の機器の既定のままでした。',
 L=f('o onprem 倉庫|古い暗号 0,0; t vpn トンネル 1|保守で停止 1,0!; g vpcsvc 在庫の VPC|40 分止まる 2,0!', 'o>t t>g!', '2 本目のトンネルは未設定'),
 R=f('o onprem 倉庫|IKEv2・AES-256 0,0; t vpn トンネル 1|BGP 1,0; u vpn トンネル 2|別の AZ 1,1; g tgw Transit Gateway|自動で切替 2,0', 'o>t o>u t>g u>g'),
 mech=m('Site-to-Site VPN の冗長化と暗号化の構成', 'k secrets 事前共有キー|Secrets Manager 0,0; c onprem 倉庫の機器|2 本を設定 0,1; p kms 証明書|Private CA 0,2; t vpn トンネル 1|IKEv2 2,0; u vpn トンネル 2|IKEv2 2,2; g tgw Transit Gateway|BGP で経路交換 4,1; w cloudwatch TunnelState|停止を通知 4,2',
   'k>c:1 p>c c>t:2 c>u t>g:3 u>g g>w:4', '認証を決める｜事前共有キーは Secrets Manager に保存するか、証明書を使います。','暗号を限定する｜IKEv2 と AES-256 などの強い方式だけを許可し、古い方式を外します。','経路を交換する｜BGP を使うと、1 本が止まったときに自動で切り替わります。','監視する｜CloudWatch の TunnelState で、片方の停止にも気付けるようにします。'),
 table=t('Site-to-Site VPN の要件と設定', '要件｜設定', '''保守や故障でも止めない｜2 本のトンネル・BGP
倉庫の機器の故障にも備える｜2 台の機器と、2 つの VPN 接続
古い暗号を使わせない｜トンネルオプションで方式を限定
キーを安全に管理する｜Secrets Manager か、証明書の認証
遠い拠点の品質を安定させる｜高速 VPN（Global Accelerator を利用）
接続の失敗を調べる｜トンネルのログを CloudWatch Logs に保存''', 0, 'VPN のトンネルは、IKE のフェーズ 1 と 2 で、両側の設定が一致すると確立します。確立しない場合は、事前共有キー、IKE のバージョン、暗号の方式、UDP の 500 番と 4500 番の許可を、ログで順に確認します。'),
 quiz=[q('みなと商店の Site-to-Site VPN は、AWS の保守のたびに、1 本のトンネルの停止で通信が止まります。コンソールでは、もう 1 本は「ダウン」です。どうすべきですか。','倉庫の機器で 2 本目のトンネルも設定し、BGP で自動で切り替える','1 つの VPN 接続には 2 本のトンネルがあり、両方を使うと片方の保守でも通信が続きます','VPN 接続を削除し、同じ設定で作り直す｜1 本だけの設定では、次の保守でも止まります','VPC に、インターネットゲートウェイを追加する｜VPC と外の接続のリソースで、VPN の冗長性は変わりません','トンネルの事前共有キーを、毎日変更する｜変更の作業でも接続が切れ、停止の対策になりません'),
  q('みなと商店の監査で、VPN が IKEv1 と SHA-1 を受け付けることが指摘されました。通信を続けながら直すには、どうすべきですか。','トンネルオプションを、IKEv2 と強い方式だけに 1 本ずつ変更する','使える方式を限定でき、もう 1 本のトンネルで通信を続けられます','CloudTrail で、VPN の API を記録する｜設定の変更の記録で、使われる暗号は変わりません','SG で、IKEv1 の通信を拒否する｜VPN のトンネルの終端に、SG は適用されません','VPN の上で、HTTP の通信だけを使う｜内側の暗号化が減り、IKEv1 の問題も残ります')])

D.case(6, '', wrong='専用線なら暗号化は不要', right='Direct Connect に暗号化を追加する',
 when='本店の専用線の導入',
 need='本店との専用線の通信を、暗号化して守りたい',
 prob='「専用線は安全」と考え、決済のデータを暗号化せずに送っている',
 key='「Direct Connect を、回線の速度に近い速さで暗号化」→ MACsec。端から端まで→ VPN か TLS',
 story='本店と AWS を、10 Gbps の Direct Connect で接続しました。担当者は「インターネットを通らないので暗号化は不要」と説明しました。監査人は「専用線であることと、暗号化は別です」と指摘しました。',
 L=f('o onprem 本店|暗号化なし 0,0; d dx Direct Connect|平文で流れる 1,0!; v vpcsvc 決済の VPC|監査で指摘 2,0!', 'o>d d>v!'),
 R=f('o onprem 本店|対応ルーター 0,0; d dx Direct Connect|MACsec 1,0; v vpcsvc 決済の VPC|TLS も使う 2,0; k secrets CKN・CAK|キーを交換 1,1', 'o>d d>v k>d'),
 mech=m('MACsec と IPsec が暗号化する区間', 'o onprem 本店の機器|要件を確認 0,1; m dx MACsec|隣の機器まで 2,0; p vpn VPN|端末の間の IPsec 2,1; t acm TLS|アプリの間 2,2; l dx 接続の拠点|10・100・400 G 4,0; g tgw Transit Gateway|プライベート IP 4,1; a ec2 アプリ|内容を保護 4,2',
   'o>m:1 m>l o>p:2 p>g:3 o>t:4 t>a', 'レイヤー 2 で暗号化する｜MACsec は、本店の機器と Direct Connect の機器の間を高速に守ります。','レイヤー 3 で暗号化する｜Site-to-Site VPN は、本店から Transit Gateway までを守ります。','公開 IP を使わない｜プライベート IP の VPN なら、Direct Connect の中だけを通ります。','レイヤー 7 で暗号化する｜アプリの間の TLS は、途中の経路に関係なく守ります。'),
 code=code('Direct Connect','MACsec のキーを関連付ける','専用接続に MACsec のキーの組を登録し、暗号化が必須のモードに変えるコマンド','bash','''
aws directconnect associate-mac-sec-key \\
  --connection-id dxcon-0a1b2c3d \\
  --ckn "$CKN" \\
  --cak "$CAK"

aws directconnect describe-connections \\
  --connection-id dxcon-0a1b2c3d \\
  --query "connections[0].portEncryptionStatus"

aws directconnect update-connection \\
  --connection-id dxcon-0a1b2c3d \\
  --encryption-mode must_encrypt''', (3,'CKN と CAK は 64 文字の 16 進数です。本店の機器にも同じ値を設定します。'), (8,'「Encryption Up」になったことを確かめてから、次に進みます。'), (12,'既定の should_encrypt は、失敗すると平文で通信します。must_encrypt は通信を止めます。')),
 table=t('Direct Connect の暗号化の選び方', '条件｜方法', '''10 Gbps 以上の専用接続で、高速に暗号化｜MACsec
ホスト接続を使っている｜VPN か TLS（MACsec は使えない）
AWS の中の終端まで IPsec が必要｜Direct Connect の上の VPN
公開 IP を使わない IPsec が必要｜プライベート IP VPN（Transit Gateway）
端から端まで、アプリの内容を守る｜TLS''', 0, 'MACsec が守るのは、隣り合う機器の間だけです。Direct Connect の拠点から AWS のリージョンまでは、AWS が物理層で暗号化します。VPC の間の暗号化の状態は、VPC 暗号化コントロールのモニタリングモードと、フローログの項目で確認できます。'),
 quiz=[q('みなと商店は、10 Gbps の Direct Connect 専用接続の通信を、速度をほとんど落とさずに暗号化したいと考えています。暗号化できないときは、通信を止める必要があります。どうすべきですか。','MACsec を設定し、暗号化モードを must_encrypt にする','回線の速度に近い暗号化ができ、失敗したときに平文で送ることも防げます','MACsec を設定し、暗号化モードは should_encrypt のままにする｜暗号化に失敗すると、平文で通信が続きます','1 本の標準の Site-to-Site VPN だけを使う｜標準のトンネルは 1 本で最大 1.25 Gbps で、10 Gbps には足りません','パブリック仮想インターフェイスに変更する｜接続先が変わるだけで、通信は暗号化されません'),
  q('みなと商店は、パートナーから 500 Mbps のホスト接続を借りています。通信を IPsec で Transit Gateway まで暗号化し、公開の IP は使わない必要があります。どうすべきですか。','Direct Connect の上に、プライベート IP の Site-to-Site VPN を作成する','トランジット仮想インターフェイスの上で、プライベート IP だけの IPsec を使えます','ホスト接続で、MACsec を有効にする｜MACsec は専用接続の機能で、ホスト接続では使えません','VPC ピアリングを、本店との間に作成する｜VPC と VPC を接続する機能で、オンプレミスとは接続できません','S3 のゲートウェイエンドポイントを作成する｜VPC から S3 への経路で、本店との通信は暗号化されません')])

D.case(7, '', wrong='公開 API で他社と接続する', right='他社クラウドと VPN で接続する',
 when='分析の会社との連携',
 need='別のクラウドにある分析の環境と、安全に接続したい',
 prob='データの API をインターネットに公開し、全部の IP を許可している',
 key='「ほかのクラウドと、プライベートに接続」→ Site-to-Site VPN か、専用の相互接続',
 story='需要の予測を、Google Cloud を使う会社に任せることになりました。毎晩 200 GB の販売データを送ります。開発担当は、期限に間に合わせるため、データの API を公開して「全部の IP」を許可しました。',
 L=f('a apigw 公開の API|全 IP を許可 1,0!; g internet 分析の会社|別のクラウド 0,0; x internet 攻撃者|誰でも接続 2,0!', 'g>a x>a!'),
 R=f('g onprem 分析の会社|別のクラウド 0,0; v vpn VPN|BGP・IPsec 1,0; t tgw Transit Gateway|専用の経路表 2,0; r sg データの API|必要な相手だけ 2,1', 'g>v v>t t>r'),
 mech=m('マルチクラウドの接続方法の選び方', 'g onprem 別のクラウド|IP の重複を確認 0,1; v vpn VPN|早く始められる 2,0; i dx 専用の相互接続|量が多い 2,1; p privatelink 公開しない API|1 つのサービス 2,2; t tgw Transit Gateway|経路を限定 4,0; l cloudwatch 監視|量と相手を記録 4,1; s role 認証|短期の認証情報 4,2',
   'g>v:1 v>t:4 g>i:2 i>l g>p:3 p>s', 'VPN で始める｜両方のクラウドの VPN を IPsec と BGP で接続し、2 本以上で冗長にします。','量が増えたら専用に｜AWS Interconnect や Direct Connect の拠点での接続を検討します。','範囲を絞る｜1 つのサービスだけなら、ネットワーク全体を接続しない方法を選びます。','経路を限定する｜専用のルートテーブルで、データの VPC だけに届くようにします。'),
 table=t('マルチクラウドの接続の選び方', '条件｜方法', '''早く始めたい・量は少ない｜Site-to-Site VPN
量が多く、品質を安定させたい｜AWS Interconnect・Direct Connect
相手のクラウドのプログラムが API を使う｜IAM ロール（OIDC などの連携）
S3 のファイルを渡すだけ｜期限付きの権限と TLS
両方の IP の範囲が重なっている｜PrivateLink・プライベート NAT''', 0, 'AWS Interconnect のマルチクラウドは、2026年4月に一般提供になり、Google Cloud と接続できます。物理の接続は MACsec で暗号化されます。使えるリージョンは限られるため、設計の前に対応の一覧を確認します。'),
 quiz=[q('みなと商店は、別のクラウドの VPC と、1 週間以内に暗号化した接続を作る必要があります。量は 1 日 20 GB です。どの方法が適切ですか。','両方のクラウドの VPN ゲートウェイを、Site-to-Site VPN で接続する','既存のインターネットの上で、IPsec の暗号化した接続を短い期間で作れます','新しい Direct Connect の専用接続を申し込む｜物理の回線の準備に、一般に数週間以上かかります','VPC ピアリングで接続する｜AWS の VPC どうしの機能で、別のクラウドとは接続できません','データの API を公開し、URL を秘密にする｜URL が知られると、誰でも接続できてしまいます'),
  q('みなと商店は、分析の会社のクラウドと VPN で接続しました。しかし、分析の会社から決済の VPC にも接続できることが分かりました。Transit Gateway で最も適切な対応はどれですか。','VPN 用のルートテーブルを分け、データの VPC への経路だけを入れる','関連付けたルートテーブルに経路がない VPC には、通信が届きません','Transit Gateway の既定のルートテーブルに、すべてを関連付ける｜すべての VPC に届く、いまの問題と同じ構成です','VPN のトンネルを、1 本に減らす｜冗長性が下がるだけで、届く範囲は変わりません','決済の VPC の名前を変更する｜名前のタグの変更で、経路には影響しません')])

D.case(8, '', wrong='VPN で社内全体につなぐ', right='Verified Access でアプリに接続',
 when='在宅で働く人の増加',
 need='在宅の社員が、必要な社内のアプリだけを安全に使えるようにしたい',
 prob='VPN に入ると、感染したパソコンからでも、すべてのサーバーに届く',
 key='「VPN なしで、利用者と端末の状態を確認して社内アプリに接続」→ AWS Verified Access',
 story='在宅で働く人が 30 人に増えました。VPN に接続すると、社内のネットワーク全体に届きます。ある日、1 台のパソコンがウイルスに感染し、VPN を通して在庫のサーバーを調べ始めました。',
 L=f('u users 在宅の社員|感染した端末 0,0!; v cvpn 社内の VPN|1 回だけ認証 1,0; s ec2 全サーバー|どこにも届く 2,0!', 'u>v v>s!'),
 R=f('u users 在宅の社員|ブラウザ 0,0; v iam Verified Access|毎回評価 1,0; a alb 在庫の画面|1 つだけ 2,0; i idc 本人の情報|グループ 0,1; d device 端末の情報|安全な状態 1,1', 'u>v v>a i>v d>v'),
 mech=m('Verified Access の認証とポリシーの評価の流れ', 'u users 社員|リクエストを送る 0,0; i idc ID の提供元|グループ 2,0; d device 端末の提供元|安全の点数 4,0; p iam ポリシー|Cedar で判断 4,2; e alb 内部の ALB|公開しない 2,2; l s3 ログ|許可と拒否 0,2',
   'u>i:1 i>d:2 d>p:3 p>e:4 e>l', '本人を確かめる｜IAM Identity Center か、OIDC の ID の提供元で認証します。','端末を確かめる｜CrowdStrike、Jamf などの端末の管理の情報を使います。','ポリシーで判断する｜グループとエンドポイントのポリシーで、リクエストごとに評価します。','アプリに渡す｜許可したリクエストだけを、公開していない内部の ALB に送ります。'),
 code=code('AWS Verified Access','在庫の担当と、安全な端末だけを許可','Verified Access のグループのポリシー（Cedar）。2 つの条件の両方を満たすリクエストだけを許可します','text','''
permit(principal, action, resource)
when {
  context.idc.groups has
    "c242c5b0-6081-1845-6fa8-6e0d9513c107"
  && context has "crowdstrike"
  && context.crowdstrike.assessment.overall > 50
};''', (3,'idc は、信頼プロバイダーに付けた名前です。グループの ID で確認します。'), (5,'端末の情報がないと評価がエラーになるため、先に有無を確かめます。'), (6,'端末の安全の点数が、50 を超える場合だけ許可します。')),
 table=t('社内のアプリへの接続の選び方', '要件｜方法', '''アプリごとに、本人と端末を毎回確認する｜Verified Access
データベースや SSH にも同じ方法で接続する｜Verified Access（TCP）と接続用クライアント
ネットワーク全体への接続が必要｜AWS Client VPN
EC2 の管理だけが目的｜Session Manager
拠点と拠点を接続する｜Site-to-Site VPN''', 0, 'Verified Access は、ポリシーを書いていないグループとエンドポイントへのリクエストを、すべて拒否します。利用者の情報はヘッダーで内部のアプリに渡せます。ログを Security Lake などに送ると、使われていない接続の許可も見つけられます。'),
 quiz=[q('みなと商店は、在宅の社員に、VPN なしで在庫の画面だけを使わせます。社員のグループと、端末のセキュリティの状態を、リクエストごとに確認する必要があります。どれを使用しますか。','AWS Verified Access','ID と端末の信頼プロバイダーの情報を使い、アプリごとのポリシーで評価できます','AWS Client VPN｜接続のときの認証が中心で、接続の後はネットワークの範囲で届いてしまいます','ALB を公開し、送信元の IP で制限する｜在宅の IP は変わり、端末の状態も確認できません','AWS Site-to-Site VPN｜拠点のネットワークどうしの接続で、社員の端末の状態は確認しません'),
  q('みなと商店の Verified Access で、正しいグループの社員が拒否されます。端末は個人のパソコンで、CrowdStrike が入っていません。ポリシーは「点数が 50 を超えるか、または端末の管理者が承認済み」です。承認済みでも拒否される原因はどれですか。','ない情報を参照した評価がエラーになり、拒否されている','has で情報の有無を先に確かめると、エラーを避けて次の条件を評価できます','CloudFront のキャッシュに、拒否の応答が残っている｜Verified Access の評価は、CloudFront のキャッシュを使いません','内部の ALB に、公開の IP がない｜内部の ALB で使う構成が正しく、評価の結果には影響しません','社員のアクセスキーが、期限切れになっている｜ブラウザでの利用に、IAM のアクセスキーは使いません')])

D.case(9, '', wrong='公開の経路で AWS を使う', right='S3 のインターフェイスエンドポイント',
 when='本店からの S3 の利用',
 need='本店のサーバーから、インターネットを通らずに S3 と KMS を使いたい',
 prob='専用線があるのに、S3 への通信はインターネットを通っている',
 key='「オンプレミスから、プライベートに AWS のサービスを使う」→ インターフェイス VPC エンドポイント',
 story='社員の接続は安全になりました。次は、本店のサーバーです。毎晩、売上のファイルを S3 に保存します。専用線はありますが、名前解決の結果が公開の IP のため、通信はインターネットに出ていました。',
 L=f('o onprem 本店のサーバー|公開の IP で解決 0,0; i internet インターネット|専用線を使わない 1,0!; s s3 S3|どこからでも届く 2,0!', 'o>i! i>s!'),
 R=f('o onprem 本店のサーバー|専用線 0,0; e endpoint エンドポイント|プライベート IP 1,0; s s3 S3|経路を限定 2,0; r r53 Resolver|名前を解決 0,1; p iam ポリシー|組織だけ 1,1', 'o>e e>s o>r p>e'),
 mech=m('オンプレミスから S3 に閉域で接続する構成', 'o onprem 本店の DNS|条件付き転送 0,0; r r53 Resolver|受信エンドポイント 2,0; e endpoint VPC エンドポイント|プライベート IP 4,0; g sg SG|本店の範囲 4,2; b iam バケットポリシー|aws:SourceVpce 2,2; s s3 S3|売上のファイル 0,2',
   'o>r:1 r>e:2 e>g:3 g>b b>s:4', '名前を転送する｜本店の DNS から、Route 53 Resolver の受信エンドポイントに問い合わせます。','プライベート IP を返す｜エンドポイントの IP を返すと、専用線の経路を使います。','受信を許可する｜エンドポイントの SG で、本店の範囲からの 443 番を許可します。','経路を限定する｜バケットポリシーで、エンドポイントを通るリクエストだけを許可します。'),
 code=code('S3','エンドポイント以外を拒否する','売上のバケットへの、決めた VPC エンドポイントを通らないリクエストを拒否するバケットポリシー','json','''
{
  "Sid": "OnlyFromOurEndpoint",
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:*",
  "Resource": [
    "arn:aws:s3:::minato-sales",
    "arn:aws:s3:::minato-sales/*"
  ],
  "Condition": {"StringNotEquals": {
    "aws:SourceVpce": "vpce-0a1b2c3d4e5f"
  }}
}''', (3,'拒否は、ほかのすべての許可より優先されます。'), (8,'バケットと、オブジェクトの両方を書きます。'), (11,'コンソールからの操作も拒否されるため、管理用のロールの例外を先に検討します。')),
 table=t('S3 への 2 種類の VPC エンドポイント', '比べる点｜ゲートウェイ型とインターフェイス型', '''仕組み｜ゲートウェイ型はルートテーブル、もう一方は ENI
本店からの利用｜ゲートウェイ型は不可、インターフェイス型は可
料金｜ゲートウェイ型は無料、インターフェイス型は有料
SG｜ゲートウェイ型は付けない、インターフェイス型は付ける
対象｜ゲートウェイ型は S3 と DynamoDB だけ''', 1, 'エンドポイントポリシーで、自分の組織のバケット（aws:ResourceOrgID）だけに限定すると、侵害されたサーバーが、攻撃者のバケットにデータを送ることを防げます。バケットポリシーとは、守る向きが反対です。'),
 quiz=[q('みなと商店は、本店のサーバーから Direct Connect を通して S3 を使います。通信はインターネットに出さず、プライベート IP を使用します。どうすべきですか。','S3 のインターフェイス VPC エンドポイントを作成し、本店の DNS から解決できるようにする','エンドポイントの ENI はプライベート IP を持ち、専用線の先からも使用できます','S3 のゲートウェイエンドポイントを作成する｜VPC のルートテーブルで使う経路のため、本店からは使用できません','NAT ゲートウェイを作成し、本店の通信を通す｜通信はインターネットの側の経路に向かい、条件に合いません','S3 バケットを公開し、本店の IP だけを許可する｜公開のエンドポイントを使うため、プライベートな接続になりません'),
  q('みなと商店は、侵害された EC2 が、攻撃者の AWS アカウントの S3 バケットにデータを送ることを防ぎたいと考えています。EC2 は VPC エンドポイントを使っています。どうすべきですか。','エンドポイントポリシーで、aws:ResourceOrgID が自分の組織のバケットだけを許可する','どの認証情報を使っても、組織の外のバケットへのリクエストを拒否できます','自分のバケットのポリシーで、aws:SourceVpce を設定する｜自分のバケットを守る設定で、攻撃者のバケットへの送信は防げません','S3 のブロックパブリックアクセスを、有効にする｜自分のバケットの公開を防ぐ設定で、外への送信は止めません','EC2 の SG で、S3 の IP をすべて許可する｜攻撃者のバケットにも、同じ IP で届きます')])

D.case(10, '', wrong='プライベートなら十分と考える', right='DB を分離サブネットに配置する',
 when='顧客のデータベースの配置',
 need='顧客のデータベースが、インターネットと一切通信できないようにしたい',
 prob='プライベートサブネットに置いたが、NAT を通して外に出られる',
 key='「インターネットへの経路を持たないサブネットに置く」→ 分離されたサブネットと VPC エンドポイント',
 story='本店との通信が整いました。次は、顧客のデータベースの場所です。担当者は「プライベートサブネットなので安全」と答えました。しかし、ルートテーブルには NAT ゲートウェイへの経路がありました。',
 L=f('d rds 顧客のデータ|プライベート 0,0; n nat NAT|外への経路あり 1,0!; i internet インターネット|外に出られる 2,0!', 'd>n! n>i!'),
 R=f('a ec2 アプリ|プライベート 0,0; d rds 顧客のデータ|分離されたサブネット 1,0; e endpoint エンドポイント|S3・KMS だけ 2,0; r nacl ルートテーブル|local だけ 1,1', 'a>d d>e r>d'),
 mech=m('パブリック・プライベート・分離サブネット', 'i igw インターネット|入口と出口 0,1; p alb 公開|igw への経路 2,0; v ec2 プライベート|NAT への経路 2,1; s rds 分離|local だけ 2,2; w waf 保護|WAF・検査 4,0; n nat NAT|外向きだけ 4,1; e endpoint エンドポイント|AWS のサービス 4,2',
   'i>p:1 p>w i>v:2 v>n s>e:4 v>s:3', '公開サブネット｜ALB と NAT だけを置き、サーバーは置きません。','プライベートサブネット｜アプリを置きます。外からは届かず、NAT で外に出られます。','分離されたサブネット｜データを置きます。アプリからの通信だけを受け付けます。','AWS だけに接続｜バックアップなどは、VPC エンドポイントを通します。'),
 table=t('サブネットの種類と、置く物', '種類｜外への経路と、置く物', '''公開｜インターネットゲートウェイ。ALB、NAT ゲートウェイ
プライベート（出口あり）｜NAT ゲートウェイ。アプリ、コンテナ
分離｜なし。データベース、キャッシュ、機密の処理
ファイアウォール｜検査だけに使う。Network Firewall のエンドポイント
Transit Gateway 用｜接続だけに使う。小さな範囲（/28）''', 2, '「プライベート」という名前や、公開 IP がないことだけでは、外への通信がないとは言えません。サブネットの性質は、関連付けたルートテーブルで決まります。IPv6 では、Egress-Only インターネットゲートウェイへの経路も確認します。'),
 quiz=[q('みなと商店の顧客のデータベースは、インターネットとの通信が一切できない場所に置く必要があります。バックアップは S3 に保存します。どうすべきですか。','外への経路がないサブネットに置き、S3 はゲートウェイエンドポイントで接続する','ルートテーブルに外への経路がなく、S3 にだけ AWS の中の経路で接続できます','公開サブネットに置き、SG で受信をすべて拒否する｜外への経路が残り、SG の間違いで公開されるおそれがあります','プライベートサブネットに置き、NAT ゲートウェイを使う｜外への通信ができるため、条件に合いません','データベースの名前から、「public」を消す｜名前の変更では、通信の経路は変わりません'),
  q('みなと商店の、あるサブネットのルートテーブルは次のとおりです。このサブネットの説明として正しいものはどれですか。','EC2 はインターネットに出られるが、外から新しい接続はできない','0.0.0.0/0 が NAT ゲートウェイを指すため、外向きの接続だけができます','完全に分離され、インターネットとの通信はできない｜NAT ゲートウェイへの経路があるため、外向きの通信ができます','公開サブネットで、公開 IP があれば外から接続できる｜インターネットゲートウェイへの直接の経路がないため、外から接続できません','S3 への通信は、必ずインターネットを通る｜プレフィックスリストの経路が優先され、エンドポイントを通ります',
   code=code('','','','text','''
10.0.0.0/16      local
0.0.0.0/0        nat-0a1b2c3d
pl-61a54008 (S3) vpce-0f9e8d7c'''))])

D.case(11, '', wrong='全 VPC を互いに接続する', right='TGW のルートテーブルを分ける',
 when='14 個の VPC の接続の見直し',
 need='開発と本番の VPC を分離し、VPC の間の通信も調べたい',
 prob='14 個の VPC が全部つながり、開発の侵害が本番に広がる',
 key='「VPC の間の通信を分離し、検査する」→ Transit Gateway のルートテーブルの分割と、検査用の VPC',
 story='VPC の中は分けられました。しかし、14 個の VPC は、Transit Gateway の 1 つのルートテーブルで互いに接続しています。模擬の攻撃で、開発の VPC から、本番の決済の VPC まで 6 分で届きました。',
 L=f('d vpcsvc 開発の VPC|侵害 0,0!; t tgw Transit Gateway|1 つの経路表 1,0!; p vpcsvc 本番の VPC|そのまま届く 2,0!', 'd>t! t>p!'),
 R=f('d vpcsvc 開発の VPC|開発の経路表 0,0; t tgw Transit Gateway|経路表を分割 1,0; p vpcsvc 本番の VPC|本番の経路表 2,0; f nfw 検査|共有だけ許可 1,1', 'd>t p>t t>f'),
 mech=m('Transit Gateway の関連付けと伝播による分離', 'd vpcsvc 開発|開発の経路表 0,0; p vpcsvc 本番|本番の経路表 0,2; t tgw 関連付け|使う経路表 2,1; f nfw 検査|east-west 4,0; s vpcsvc 共有サービス|DNS・監視 4,1; x nacl ブラックホール|開発と本番の間 4,2',
   'd>t:1 p>t t>f:2 t>s:3 t>x:4', '経路表を分ける｜アタッチメントごとに、使うルートテーブルを 1 つ関連付けます。','検査を通す｜VPC の間の通信は、既定のルートで検査用の VPC に送ります。','共有だけに届ける｜DNS や監視などの共有サービスへの経路だけを、伝播します。','明示的に止める｜開発と本番の間には、ブラックホールのルートを書きます。'),
 table=t('north-south と east-west の保護', '向き｜通信と、主な保護', '''north-south（外から中）｜CloudFront・WAF・ALB の SG
north-south（中から外）｜Network Firewall のドメイン・DNS Firewall
east-west（VPC の間）｜Transit Gateway の経路表・検査用の VPC
east-west（VPC の中）｜SG の参照・サブネットの間の検査
east-west（サービスの間）｜VPC Lattice の認証ポリシー・TLS''', 2, 'VPC Lattice では、サービスごとの認証ポリシーで、どの IAM ロールがどのパスを呼び出せるかを決められます。IP やポートではなく、呼び出し元の ID で許可するため、VPC が違っても同じ方法で管理できます。'),
 quiz=[q('みなと商店の Transit Gateway には、開発と本番の VPC が接続されています。開発と本番は通信させず、両方から共有サービスの VPC には接続させます。どうすべきですか。','開発用と本番用のルートテーブルを作り、共有サービスへの経路だけを入れる','関連付けたルートテーブルに互いの経路がないため、開発と本番の間は通信できません','すべてを 1 つのルートテーブルに関連付け、SG だけで分離する｜SG の 1 つの間違いで、本番に届いてしまいます','開発と本番の VPC に、同じ CIDR を設定する｜経路の管理が難しくなり、共有サービスとの通信もできなくなります','開発と本番の間に、VPC ピアリングを追加する｜直接の経路ができ、分離の目的と反対になります'),
  q('みなと商店は、マイクロサービスの間の通信で「注文のロールだけが、在庫のサービスの GET /stock を呼び出せる」ことを強制します。サービスは複数の VPC とアカウントにあります。どれを使用しますか。','Amazon VPC Lattice の認証ポリシー','呼び出し元の IAM の ID、メソッド、パスを条件にして、サービスへのリクエストを許可できます','ネットワーク ACL｜IP とポートで判断するため、ロールやパスは条件にできません','Transit Gateway のブラックホールのルート｜宛先の IP の範囲をすべて止める設定で、一部だけの許可はできません','VPC フローログ｜通信の記録の機能で、リクエストの許可や拒否はできません')])

D.case(12, '', wrong='各チームの設定を信じる', right='VPC ブロックパブリックアクセス',
 when='検証の VPC の公開の事故',
 need='誰かが設定を間違えても、内部の VPC を公開させたくない',
 prob='開発担当が、検証の VPC にインターネットゲートウェイを追加した',
 key='「IGW の通信を、アカウントやリージョンでまとめて防ぐ」→ VPC ブロックパブリックアクセス',
 story='VPC の分離の 2 週間後、開発担当が外部のツールを試すため、検証の VPC に入口を作りました。SG も広く開けたため、検証のデータベースが 9 時間、インターネットに公開されていました。',
 L=f('u users 開発担当|入口を追加 0,0; g igw インターネット GW|誰でも作れる 1,0!; d rds 検証のデータ|9 時間公開 2,0!', 'u>g g>d!'),
 R=f('u users 開発担当|入口を追加 0,0; b shield ブロック|双方向で拒否 1,0; d rds 検証のデータ|届かない 2,0; o orgs 宣言型ポリシー|全アカウント 1,1; x alb 公開の VPC|除外で許可 0,1', 'u>b b>d o>b x>b'),
 mech=m('VPC BPA を組織に適用し、除外を作る構成', 'n vpcsvc 現状を調べる|アナライザー 0,0; e alb 除外を作る|公開の VPC だけ 2,0; m shield モードを決める|双方向・受信だけ 4,0; o orgs 組織で適用|宣言型ポリシー 4,2; f cloudwatch フローログ|拒否を確認 2,2; r config 除外の確認|定期的に見直す 0,2',
   'n>e:1 e>m:2 m>o:3 o>f:4 f>r', '影響を調べる｜いま IGW を使っている VPC とサブネットを、先に一覧にします。','例外を先に作る｜公開が必要な VPC かサブネットだけを、除外に登録します。','モードを決める｜双方向か、受信だけを止めるモードを選びます。','組織で適用する｜宣言型ポリシーで適用し、アカウントで変更できないようにします。'),
 table=t('VPC ブロックパブリックアクセスの動作', '対象｜双方向モードでの動作', '''インターネットゲートウェイの通信｜止まる
NAT ゲートウェイから外への通信｜止まる（受信だけのモードでは使える）
公開の ALB・NLB｜止まる。必要なら除外する
Site-to-Site VPN・Transit Gateway｜影響なし
Verified Access｜影響なし''', 1, 'SG や NACL が許可していても、VPC ブロックパブリックアクセスが優先されます。公開のロードバランサーの除外は、使っているすべてのサブネットで確認します。1 つだけ除外すると、そこから受けた通信が中に届きます。'),
 quiz=[q('みなと商店は、組織の全アカウントで、許可した VPC 以外とインターネットの間の通信を止めます。各アカウントの管理者が IGW や SG を変更しても、守られる必要があります。どうすべきですか。','VPC ブロックパブリックアクセスを宣言型ポリシーで適用し、公開の VPC だけを除外する','SG やルートの設定に関係なく、IGW の通信をまとめて止められます','すべての SG を毎週確認し、広いルールを削除する｜次の確認までの間は、公開の状態が続きます','各 VPC の NACL を、手作業で変更する｜新しい VPC で漏れが起き、管理者が元に戻せます','S3 のブロックパブリックアクセスを有効にする｜S3 バケットの公開を防ぐ設定で、VPC の通信は止めません'),
  q('みなと商店は、VPC ブロックパブリックアクセスの双方向モードを有効にしました。内部の EC2 が、NAT ゲートウェイを通した更新の取得に失敗します。外からの接続は止めたままにします。どうすべきですか。','受信だけを止めるモードに変更する','外からの接続は止めたまま、NAT ゲートウェイを通した外向きの通信を使えます','EC2 の SG で、送信をすべて許可する｜ブロックパブリックアクセスが優先され、SG を変えても通信できません','EC2 に、Elastic IP を付ける｜IGW を通る通信は、公開 IP があっても止まります','ブロックパブリックアクセスを、完全に無効にする｜外からの接続を止める保護も失われます')])

D.case(13, '', wrong='1 つずつ接続を試して調べる', right='Network Access Analyzer で検出',
 when='四半期の経路の監査',
 need='「データベースに外から届く経路がない」ことを、証明したい',
 prob='14 個の VPC の経路を、担当者が表計算ソフトで 3 週間調べている',
 key='「意図しないネットワークの経路を、設定から見つける」→ Network Access Analyzer',
 story='公開の事故の後、監査人は「意図しない経路がないことの証拠」を求めました。担当者は、ルートテーブルと SG を表に書き写し、1 台ずつ接続を試していました。3 週間たっても、まだ 4 つ目の VPC でした。',
 L=f('u users 担当者|1 台ずつ試す 0,0; r nacl 経路と SG|表に書き写す 1,0!; d rds 14 の VPC|3 週間で 4 つ 2,0!', 'u>r r>d!'),
 R=f('s vpcsvc スコープ|禁止の条件 0,0; n vpcsvc アナライザー|設定から分析 1,0; f securityhub 検出結果|2 つの経路 2,0; e eventbridge 毎週実行|自動で確認 1,1', 's>n n>f e>n'),
 mech=m('意図しないネットワーク経路を検出する流れ', 'm vpcsvc 一致の条件|IGW から DB へ 0,0; x nfw 除外の条件|検査を通る経路 2,0; a vpcsvc 分析|パケットは送らない 4,0; f securityhub 検出結果|経路のリソースを表示 4,2; r sg 直す|SG とルート 2,2; k s3 証拠|結果を保存 0,2',
   'm>x:1 x>a:2 a>f:3 f>r:4 r>k', '禁止の経路を書く｜「IGW から、データベースのサブネットへ」のように条件を決めます。','正しい経路を除く｜ファイアウォールを通る経路など、許可した物を除外します。','設定から調べる｜実際の通信がなくても、可能な経路を見つけます。','リソースで直す｜検出結果に、経路の途中のルートと SG が表示されます。'),
 code=code('Network Access Analyzer','ファイアウォールを通らない経路を探す','インターネットから、ファイアウォールを通らずにデータベースのサブネットに届く経路の条件','json','''
{
  "MatchPaths": [{
    "Source": {"ResourceStatement": {
      "ResourceTypes": ["AWS::EC2::InternetGateway"]}},
    "Destination": {"ResourceStatement": {
      "Resources": ["subnet-0db1234567890"]}}
  }],
  "ExcludePaths": [{
    "ThroughResources": [{"ResourceStatement": {
      "ResourceTypes":
        ["AWS::NetworkFirewall::Firewall"]}}]
  }]
}''', (4,'経路の始まりを、すべてのインターネットゲートウェイにします。'), (6,'経路の終わりを、データベースのサブネットにします。'), (11,'ファイアウォールを通る経路は、検出結果から除きます。')),
 table=t('ネットワークを調べる機能の違い', '知りたいこと｜使う機能', '''あってはいけない経路が、どこかにあるか｜Network Access Analyzer
A から B に、なぜ届かないか｜Reachability Analyzer
EC2 のポートが、外から届く状態か｜Inspector のネットワーク到達可能性
実際に、どの通信があったか｜VPC フローログ
Transit Gateway の経路が正しいか｜Network Manager の Route Analyzer''', 0, 'Network Access Analyzer の検出結果は「通信できる経路がある」という意味で、実際に通信があったことは示しません。使われているかどうかは、フローログと組み合わせて確かめてから、ルールを削除します。'),
 quiz=[q('みなと商店は、すべての VPC で「インターネットからデータベースのサブネットに届く経路がない」ことを、毎週確認して証拠を残したいと考えています。どれを使用しますか。','Network Access Analyzer で、条件をスコープに書いて分析する','設定から、条件に一致する意図しない経路をまとめて見つけ、結果を残せます','VPC フローログで、1 週間の通信を調べる｜通信がなかった経路は記録されず、経路がない証明になりません','Reachability Analyzer で、1 組の送信元と宛先を調べる｜決めた 2 点の確認の機能で、すべての経路は探せません','CloudWatch の NetworkIn を、毎週確認する｜通信の量の値で、経路の有無は分かりません'),
  q('みなと商店の新しい EC2 が、同じ VPC のキャッシュに接続できません。経路のどの設定が止めているかを、早く知りたいと考えています。どれを使用しますか。','Reachability Analyzer で、EC2 とキャッシュの ENI の間を分析する','2 点の間の経路を調べ、通信を止めている SG や NACL を表示します','Network Access Analyzer で、すべての IGW の経路を調べる｜意図しない経路を探す機能で、届かない原因の表示には向きません','Amazon Macie で、キャッシュの内容を調べる｜S3 の機密データを調べるサービスで、経路は分かりません','AWS Trusted Advisor で、コストを確認する｜費用の確認の項目で、接続の原因は分かりません')])

D.case(14, '', wrong='調べた時だけ直して終わる', right='不要な SG のルールを継続して削除',
 when='監査の後の運用',
 need='使っていない許可と公開を、これからも続けて見つけたい',
 prob='監査の 2 か月後、一時的に開けた 3389 番が 5 台で残っていた',
 key='「EC2 のポートの公開を継続的に検出」→ Inspector のネットワーク到達可能性の検出結果',
 story='監査は合格しました。ところが 2 か月後、障害の調査で一時的に開けた RDP のポートが、5 台で残っていました。ルールの説明の欄は空で、誰が何のために開けたのかも分かりませんでした。',
 L=f('u users 担当者|一時的に許可 0,0; s sg SG|説明がない 1,0!; e ec2 EC2 5 台|3389 番を公開 2,0!', 'u>s s>e!', '閉じる作業を忘れている'),
 R=f('i inspector Inspector|12 時間ごと 0,0; e eventbridge EventBridge|重大度で分ける 1,0; a ssm 自動で閉じる|承認の後 2,0; f fwm Firewall Manager|SG の監査 0,1; l cloudwatch フローログ|未使用を確認 1,1', 'i>e e>a f>e l>e'),
 mech=m('不要なネットワークアクセスを減らす運用の流れ', 'i inspector ポートの公開|到達可能性 0,0; n vpcsvc 経路|意図しない接続 0,1; v iam アプリの利用|Verified Access 0,2; q securityhub 一覧にまとめる|重複を除く 2,1; o users 所有者に確認|目的と期限 4,0; d sg 許可を減らす|小さく・期限付き 4,1; r config 再発を防ぐ|ルールで検出 4,2',
   'i>q:1 n>q v>q:2 q>o:3 q>d:4 q>r', 'ポートの公開を見つける｜Inspector が、IGW、ピアリング、VPN から届くポートを調べます。','使われ方も見る｜Verified Access とフローログで、使われていない許可を見つけます。','所有者に確かめる｜タグと説明から所有者を探し、必要な期間を確認します。','減らして保つ｜不要な許可を削除し、Config のルールで再発を見つけます。'),
 table=t('不要なネットワークアクセスを見つける方法', '見つけたい物｜使う機能', '''外から届く EC2 のポート｜Inspector のネットワーク到達可能性
意図しない VPC の経路｜Network Access Analyzer
使われていない社員の接続｜Verified Access のログ
広すぎる SG・使われていない SG｜Firewall Manager の SG の監査ポリシー
22 番や 3389 番を公開した SG｜Config のルール・Security Hub CSPM
使われていないルール｜VPC フローログの分析''', 0, 'Inspector のネットワーク到達可能性の検出結果は、EC2 が対象です。設定から判断するため、エージェントは必要ありません。同じ台の脆弱性の検出結果と合わせると、「外から届き、弱点もある」台を先に直せます。'),
 quiz=[q('みなと商店は、インターネットから届くポートがある EC2 を、エージェントなしで継続的に見つけ、脆弱性の情報と同じ場所で管理したいと考えています。どれを使用しますか。','Amazon Inspector のネットワーク到達可能性の検出結果','SG、NACL、ルートなどの設定から、外に開いたポートを 12 時間ごとに調べます','Amazon GuardDuty のポートスキャンの検出｜実際の不審な通信の検出で、届く設定があるだけでは表示しません','AWS Shield Advanced の保護の一覧｜DDoS の保護の対象の一覧で、開いたポートは調べません','IAM Access Analyzer の未使用のアクセス｜IAM の権限の分析で、ネットワークのポートは対象ではありません'),
  q('みなと商店は、組織の全アカウントで、0.0.0.0/0 から 3389 番を許可する SG を禁止します。見つけた物を自動で直し、新しいアカウントにも適用します。どれを使用しますか。','AWS Firewall Manager のコンテンツ監査セキュリティグループポリシー','禁止するルールを決め、組織の SG を監査して、自動で修復できます','各アカウントの VPC フローログを、手作業で確認する｜通信の記録で、SG の自動の修復はできません','Network Load Balancer のヘルスチェックを追加する｜ターゲットの状態の確認で、SG は調べません','Amazon Detective で、毎日 SG を調べる｜検出結果の原因の調査に使うサービスで、SG の修復はしません')])

G_ = 'https://docs.aws.amazon.com/'
D.src = [('SCS-C03 試験ガイド', GUIDE)] + [(a, G_ + b) for a, b in [
 ('独自のネットワーク ACL','vpc/latest/userguide/custom-network-acl.html'),
 ('ドメインのルールグループ','network-firewall/latest/developerguide/stateful-rule-groups-domain-names.html'),
 ('Suricata のルールの例','network-firewall/latest/developerguide/suricata-examples.html'),
 ('非対称ルーティングを避ける','network-firewall/latest/developerguide/asymmetric-routing.html'),
 ('TLS の検査の注意点','network-firewall/latest/developerguide/tls-inspection-considerations.html'),
 ('VPN のトンネルのオプション','vpn/latest/s2svpn/VPNTunnels.html'),
 ('Direct Connect の MACsec','directconnect/latest/UserGuide/MACsec.html'),
 ('Verified Access のポリシー','verified-access/latest/ug/auth-policies-policy-eval-short-circ.html'),
 ('Verified Access のエンドポイント','verified-access/latest/ug/verified-access-endpoints.html'),
 ('Transit Gateway のアタッチメント','vpc/latest/tgw/tgw-vpc-attachments.html'),
 ('VPC ブロックパブリックアクセス','vpc/latest/userguide/security-vpc-bpa-basics.html'),
 ('VPC 暗号化コントロール','vpc/latest/userguide/vpc-encryption-controls.html'),
 ('Network Access Analyzer の例','vpc/latest/network-access-analyzer/example-scopes.html'),
 ('Inspector の検出結果の種類','inspector/latest/user/findings-types.html'),
]] + [('AWS Interconnect の一般提供', 'https://aws.amazon.com/blogs/aws/aws-interconnect-is-now-generally-available-with-a-new-option-to-simplify-last-mile-connectivity/')]
D.checked = '2026-12-22'
D.h1 = ('SG・Network Firewall・VPN で、', '必要な通信だけを許可する')
D.lead = 'セキュリティグループ・NACL・Network Firewall・Transit Gateway・VPN・MACsec・Verified Access・Network Access Analyzer'
D.zones = [('社外と拠点', 0, 0, 1, 2), ('接続と検査', 2, 0, 3, 2), ('VPC の中', 4, 0, 5, 2)]
D.arch = [
 A('ho','users','在宅の社員',0,0,[8],'全体に届く VPN','毎回の確認'), A('ot','onprem','別のクラウド',1,0,[7],'公開の API','VPN と経路表'),
 A('wa','onprem','倉庫',0,1,[5],'トンネル 1 本','2 本と BGP'), A('dx','dx','専用線',1,1,[6],'平文で送る','MACsec'),
 A('st','onprem','本店の処理',0,2,[9],'公開の経路','エンドポイント'), A('ig','igw','外への出口',1,2,[12],'誰でも作れる','組織で防ぐ'),
 A('tg','tgw','VPC の接続',2,1,[11],'全部を接続','経路表を分割'), A('nf','nfw','検査',3,1,[4],'行きだけ通る','行きも戻りも'),
 A('eg','nat','外向きの通信',2,2,[3],'すべて許可','許可リスト'), A('na','nacl','NACL',3,2,[2],'戻りを忘れる','戻りも許可'),
 A('sg','sg','SG',4,1,[1],'IP を広く許可','SG を参照'), A('db','rds','顧客のデータ',5,1,[10],'NAT で外に出る','経路をなくす'),
 A('an','vpcsvc','経路の監査',4,0,[13],'手で 3 週間','条件で分析'), A('in','inspector','継続の確認',5,0,[14],'残った 3389 番','続けて減らす')]
D.links = [('ho','ot'),('wa','dx'),('dx','tg'),('st','ig'),('ig','eg'),('tg','nf'),('eg','na'),('nf','sg'),('sg','db'),('an','in'),('ot','an')]
D.now_title = 'ネットワークの許可の範囲が広すぎる'
D.now_note = 'タスク3.3の始まりです。左は在宅の社員、倉庫、本店、別のクラウド、中央は VPC の接続と検査、右は VPC の中です。どの経路も必要以上に広く、外への通信も止まりません。番号は、この問題を扱うケースの番号です。'
D.goal_title = '許可した経路だけを、検査して通す'
D.goal_note = 'タスク3.3の完成図です。拠点とは、2 本の VPN と MACsec の専用線で接続します。社員は Verified Access で、必要なアプリだけを使います。VPC の間は経路表で分け、Network Firewall で行きと戻りを検査します。データベースには外への経路がありません。残った不要な経路は、Network Access Analyzer と Inspector で見つけ続けます。'
D.end_note = 'タスク3.3では、ネットワークの守りを学びました。SG は役割で参照し、NACL は戻りの通信も許可します。外向きの通信は Network Firewall で限定し、行きと戻りを同じ場所に通します。拠点との接続は VPN、MACsec、TLS を要件で選び、社員は Verified Access で確認します。サブネット、経路表、ブロックパブリックアクセスで分離し、不要な経路を続けて見つけます。これで分野3は終わりです。'
D.svcs = [('sg','セキュリティグループ','役割を参照して、必要な通信を許可する'),('nacl','ネットワーク ACL','サブネットで、特定の IP を拒否する'),('nfw','AWS Network Firewall','ドメインと内容で、通信を検査する'),('tgw','AWS Transit Gateway','経路表を分けて、VPC を接続する'),('vpn','AWS Site-to-Site VPN','拠点と、暗号化した 2 本で接続する'),('dx','AWS Direct Connect','専用線を MACsec で暗号化する'),
 ('iam','AWS Verified Access','本人と端末を、リクエストごとに確認する'),('endpoint','VPC エンドポイント','AWS のサービスに、閉じた経路で接続する'),('r53','Route 53 Resolver','拠点との名前解決と、DNS の検査を行う'),('vpcsvc','Network Access Analyzer','意図しない経路を、設定から見つける'),('inspector','Amazon Inspector','外から届くポートを見つけ続ける'),('fwm','AWS Firewall Manager','組織の SG を監査する')]
D.closing = [('必要な通信だけ許可する','SG・NACL・Network Firewall'),('暗号化して接続する','VPN・MACsec・Verified Access'),('分けて、見つけ続ける','経路表・ブロック・アナライザー')]
D.next = 'タスク 4.1 認証の戦略'
D.terms = {}
