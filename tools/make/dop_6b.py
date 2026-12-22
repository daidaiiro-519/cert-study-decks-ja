# -*- coding: utf-8 -*-
"""DOP-C02 分野6 その2（タスク 6.2：セキュリティ制御とデータ保護の自動化）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-6b', task='6.2', title='セキュリティ制御の自動化', part_title='分野6 その2', task_ja='セキュリティ制御とデータ保護を自動化する',
 hero=('守りを重ね、', '全部に自動で付ける'), hero_sub='AWS WAF・AWS Firewall Manager・AWS Network Firewall・AWS Certificate Manager・Amazon Macie・AWS KMS・AWS CloudHSM',
 intro='だれが、どこまで使えるかは決まりました。次は、通信とデータそのものを守ります。みなと商店グループには、公開の入口が 214 個、バケットが 4,800 個、証明書が 390 枚あります。人が 1 つずつ設定すると、必ず漏れます。このデッキでは、多層の防御、組織への自動の適用、出ていく通信、証明書、機密データの発見、本番データの扱い、暗号化のキーを扱います。',
 how_title='守りは、|入口・出口・データ|に重ねる',
 how=[('1. 入口', 'blue', 'waf:攻撃を断る|アプリの層 -> sg:相手をしぼる|層ごと', ['利用者に近い所で、攻撃を断ります。', '層ごとに、前の層だけを通します。', '新しい入口にも、自動で付けます。']),
      ('2. 出口', 'purple', 'r53:名前で断る|DNS -> nfw:行き先|決めた所だけ', ['外への通信を、決めた相手にしぼります。', '断った記録から、異常に気付きます。', '証明書で、相手と通信を守ります。']),
      ('3. データ', 'green', 'macie:見つける|機密 -> kms:暗号化|キーで分ける', ['どこに機密データがあるかを、自動で探します。', '本番のデータは、隠してから渡します。', 'キーの使用で、読める人を分けます。'])],
 how_note='「全アカウントの WAF・SG・Network Firewall をそろえる」は Firewall Manager、「S3 の中の個人情報を探す」は Macie、「公開の証明書」は ACM、「社内だけの証明書」は AWS Private CA、「専有のハードでキーを持つ」は CloudHSM です。',
 goal='守りの付いた入口、61% から 100%', back='7 の間違いを直した構成',
 zones=[('入口', 'blue', 1, ['①waf:WAF と Shield|攻撃を断る', '②fwm:Firewall Manager|214 の入口', '④acm:ACM|証明書 390 枚']),
        ('出口と通信', 'purple', 1, ['①sg:層ごとの SG|前の層だけ', '③nfw:Network Firewall|決めた相手', '④acm:Private CA|社内の相互認証']),
        ('データ', 'green', 1, ['⑦kms:KMS|用途ごとのキー', '⑤macie:Macie|4,800 バケット', '⑥rds:隠した写し|開発用'])],
 links=['a>d', 'b>e', 'c>f', 'd>g', 'e>h'],
 goal_note='みなと商店グループのデータ保護の完成図です。左から、入口、出口と通信、データの守りです。番号は、このあとのケースの番号と同じです。',
 closing=('人が付ける守りは、', '必ず漏れる'),
 rules=[('守りは、1 つに頼らない', '1 つが外れても、次の層で止まるようにする'), ('新しいものに、自動で付ける', '組織のポリシーで付け、外せないようにする'), ('キーを、用途と人で分ける', '1 つのキーで全部を守ると、分けて許可できない')],
 next='次は「分野6 その3・監視と監査」（タスク 6.3）',
 terms={'多層防御': '違う種類の守りを重ね、1 つが破れても次で止める考え方', 'ウェブ ACL': 'AWS WAF で、要求を通すか断るかを決めるルールの集まり', 'オリジンアクセスコントロール': 'CloudFront からだけ、S3 などの元の場所に届くようにする機能', 'DNS Firewall': '名前解決の段階で、危ないドメインへの問い合わせを断る機能', 'SNI': 'TLS で、つなぎたい相手の名前を最初に伝える情報', 'ACME': '証明書の取得と更新を、自動で行うための標準の手順', '相互 TLS': 'サーバーとクライアントの両方が、証明書で確かめ合う通信', 'カスタムデータ識別子': 'Macie で、自社の番号の形などを正規表現で探す設定', 'エンベロープ暗号化': 'データをデータキーで、データキーを KMS のキーで暗号化する方法', 'マルチリージョンキー': '複数のリージョンで、同じ材料と ID を持つ KMS のキー'})
CASES = [
dict(skill='6.2.K1 6.2.2', wrong='入口の 1 つの守りに頼る', right='層ごとに違う守りを重ねる',
 need='1 つの守りを回り込まれても、次の層で止まるようにしたい',
 L=[('waf', 'CDN に WAF', ''), ('alb', '!直接つなぐ', ''), ('rds', 'DB まで届く', '')], Lc=['WAF を回り込む', 'SG は 0.0.0.0/0'],
 R=[('waf', '① 入口', ''), ('sg', '前の層だけ', ''), ('kms', 'データ', '')], Rc=['直接の要求 0', '層ごとに記録'],
 prob='CloudFront に WAF を付けていたが、ALB に直接つなぐ攻撃者には効かず、会員の検索が 40 万回呼ばれた',
 key='「CloudFront を通らない要求を断る」→ VPC オリジン（ALB を非公開に）か、プレフィックスリスト＋秘密のヘッダー',
 kw=('大量の要求で、アプリの層を止める攻撃', 'WAF のレートベースのルールと、Shield Advanced', 'SG は許可だけ・状態あり。NACL は拒否もでき・状態なし'),
 story='人と機械の許可は、整いました。ある晩、会員の検索が 40 万回呼ばれます。CloudFront には WAF を付けていました。記録を見ても、攻撃の跡がありません。攻撃者は、ALB の名前を見つけて、直接つないでいたのです。正面のドアだけに、鍵を付けていました。',
 fig=dict(title='|前の層だけ|を通す',
  groups=[('vpc', '本番の VPC', 1, 0, 4, 2)],
  nodes=dict(u=('users', '利用者', '', 0, 0), x=('ci-warn', '直接の攻撃', '', 0, 2), c=('cloudfront', 'CloudFront', 'WAF・Shield', 0, 1), v=('alb', '非公開の ALB', 'VPC オリジン', 1, 1), s1=('sg', 'SG', 'CDN だけ', 1, 0), a=('ecs', 'アプリ', '', 2, 1), s2=('sg', 'SG', 'ALB だけ', 2, 0), d=('rds', 'DB', '暗号化', 3, 1), s3=('sg', 'SG', 'アプリだけ', 3, 0), n=('nacl', 'NACL', '急ぎの拒否', 1, 2), g=('guardduty', '動きの検知', '', 2, 2), k=('kms', 'KMS', '', 3, 2), l=('logs', '層ごとの記録', '', 4, 1)),
  edges=[('u', 'c', None, ''), ('c', 'v', 1, ''), ('x', 'n', 2, 'bad'), ('s1', 'v', None, ''), ('v', 'a', 3, ''), ('s2', 'a', None, ''), ('a', 'd', 4, ''), ('s3', 'd', None, ''), ('d', 'k', None, ''), ('d', 'l', 5, ''), ('a', 'g', None, '')],
  steps=['入口で、WAF が攻撃の形と多すぎる要求を断ります。', 'ALB を非公開のサブネットに移します。インターネットから直接はつながりません。', 'アプリは、ALB からの通信だけを受けます。', 'DB は、アプリからの通信だけを受けます。相手は IP ではなく、SG で指定します。', '層ごとに記録を残し、どこで止まったかが分かるようにします。']),
 code=dict(title='|前の層の SG|だけを、相手にする', sec='AWS CloudFormation ・ セキュリティグループ', cap='CloudFront から ALB、ALB からアプリ、アプリから DB', lang='yaml',
  src='''AlbSg:
  Type: AWS::EC2::SecurityGroup
  Properties:
    GroupDescription: from CloudFront only
    VpcId: !Ref Vpc
    SecurityGroupIngress:
      - { IpProtocol: tcp, FromPort: 443, ToPort: 443,
          SourcePrefixListId: !Ref CloudFrontList }
AppSg:
  Type: AWS::EC2::SecurityGroup
  Properties:
    GroupDescription: from ALB only
    VpcId: !Ref Vpc
    SecurityGroupIngress: [ { IpProtocol: tcp, FromPort: 8080,
      ToPort: 8080, SourceSecurityGroupId: !Ref AlbSg } ]
DbSg:
  Type: AWS::EC2::SecurityGroup
  Properties:
    GroupDescription: from app only
    SecurityGroupIngress: [ { IpProtocol: tcp, FromPort: 5432,
      ToPort: 5432, SourceSecurityGroupId: !Ref AppSg } ]''', marks=[(8, 'CloudFrontList', 'CloudFront の IP の範囲の、AWS マネージドの一覧です。'), (15, 'AlbSg', 'IP ではなく、前の層の SG を指定します。台が増えても変えません。'), (21, 'AppSg', 'アプリからだけです。踏み台や、人の端末からは届きません。')], note='DB の SG の VpcId は、省略しています。'),
 table=dict(title='守りの部品を、|層|で覚える', cols=['層', '部品', '断れるもの'], rows=[('入口（L3・L4）', 'AWS Shield', '通信量で止める攻撃'), ('入口（L7）', 'AWS WAF', '攻撃の形・多すぎる要求・ボット'), ('サブネット', 'ネットワーク ACL', '決めた IP（拒否も書ける）'), ('インスタンス', 'セキュリティグループ', '許可した相手以外の全部'), ('VPC の境目', 'Network Firewall', '通信の中身・行き先')], hi=3),
 quiz=[('CloudFront の後ろに、インターネット向けの ALB がある。WAF は CloudFront に付けた。ALB に直接つないで、WAF を通らない要求が見つかった。どう直すか。',
  [('ALB を非公開のサブネットに移し、CloudFront の VPC オリジンでつなぐ', 'ALB に、インターネットからの経路がなくなります。'), ('CloudFront の WAF のルールを増やす', '通らない要求には、効きません。'), ('ALB の名前を変える', '新しい名前も、見つけられます。'), ('CloudFront の地域の制限を設定する', '直接つなぐ要求には、効きません。')]),
  ('攻撃している 1 つの IP アドレスを、サブネットの全部の台に対して、すぐに断りたい。NLB の後ろの EC2 で、WAF は使えない。どうするか。',
  [('ネットワーク ACL に、小さい番号で拒否のルールを足す', 'NACL は拒否を書け、サブネット全体に効きます。'), ('セキュリティグループに、拒否のルールを足す', 'SG には、許可しか書けません。'), ('IAM ポリシーで、その IP を拒否する', 'アプリへの通信には、効きません。'), ('Route 53 のレコードを消す', '全部の利用者が、使えなくなります。')])]),

dict(skill='6.2.1 6.2.K1', wrong='守りの設定を各チームに頼む', right='組織のポリシーで自動で付ける',
 need='新しいアカウントや入口にも、決めた守りが、最初から付くようにしたい',
 L=[('ci-doc', '付け方の文書', ''), ('alb', '入口 214', ''), ('ci-warn', '!守りなし 83', '')], Lc=['チームごとに違う', '後から外せる'],
 R=[('fwm', '② 組織の決まり', ''), ('waf', '自動で付く', ''), ('securityhub', '外れたら通知', '')], Rc=['214 の全部に適用', '新しい入口は数分'],
 prob='WAF の付け方を文書で配ったが、214 の入口のうち 83 には付いておらず、新しく公開した会員の API が攻撃を受けた',
 key='「全アカウントの ALB に、同じ WAF。新しい物にも自動で」→ AWS Firewall Manager',
 kw=('複数アカウント・リージョンの検出を有効にする', 'GuardDuty・Security Hub などの組織の設定（委任管理者）', 'Firewall Manager には、Organizations と Config が必要'),
 story='本店の入口は、何重にも守られました。同じ設定の文書を、全部のチームに配ります。3 か月後に数えると、214 の入口のうち、守りがあるのは 131 でした。残りの 83 は「忙しくて後で」です。先週できたばかりの会員の API も、その 1 つでした。',
 fig=dict(title='|作られた物|に、後から自動で付ける',
  groups=[('acct', 'セキュリティのアカウント', 0, 0, 1, 2), ('acct2', '65 アカウント', 2, 0, 3, 2)],
  nodes=dict(f=('fwm', 'Firewall Manager', '委任管理者', 0, 1), p=('waf', '共通のルール', '最初と最後', 0, 0), s=('sg', 'SG の決まり', '広すぎる許可', 0, 2), t=('ci-loop', '数えるだけ', '2 週間', 1, 0), a=('ci-check', '自動で適用', '', 1, 1), g=('cfn', 'ほかの制御', 'StackSets', 1, 2), w1=('alb', '今の入口', '214', 2, 0), w2=('apigw', '新しい API', '数分で付く', 2, 1), w3=('sg', '開きすぎた SG', '直す', 2, 2), c=('waf', 'チームのルール', '間に足せる', 3, 0), d=('config', '状態の確認', '', 3, 1), n=('securityhub', '外れたら通知', '', 4, 1), e=('ci-list', '例外のタグ', '期限つき', 4, 0), v=('ci-check', '対象の OU', '', 3, 2)),
  edges=[('p', 't', 1, ''), ('t', 'a', 2, ''), ('f', 'a', None, ''), ('s', 'g', None, ''), ('a', 'w1', None, ''), ('a', 'w2', 3, ''), ('a', 'w3', None, ''), ('w1', 'c', None, ''), ('w2', 'd', 4, ''), ('d', 'n', 5, ''), ('c', 'e', None, ''), ('w3', 'v', None, '')],
  steps=['共通のルールを、中央で 1 つ作ります。', '最初の 2 週間は「数えるだけ」にし、正しい要求を断らないかを見ます。', '対象の OU の入口に、自動で付きます。新しく作られた物にも付きます。', '外されても、もう一度付きます。チームは、間に自分のルールを足せます。', '合っていない物を、Security Hub に集めます。']),
 code=dict(title='|OU の全部の ALB|に、WAF を付ける', sec='AWS CloudFormation ・ AWS Firewall Manager', cap='共通のルールを先に実行し、自動で直すポリシー', lang='yaml',
  src='''WebBaseline:
  Type: AWS::FMS::Policy
  Properties:
    PolicyName: web-baseline
    ResourceType: AWS::ElasticLoadBalancingV2::LoadBalancer
    RemediationEnabled: true
    IncludeMap: { ORGUNIT: [ ou-prod-0a1b2c3d ] }
    ExcludeResourceTags: true
    ResourceTags: [ { Key: waf-exception, Value: approved } ]
    SecurityServicePolicyData:
      Type: WAFV2
      ManagedServiceData: |
        {"type":"WAFV2","defaultAction":{"type":"ALLOW"},
         "overrideCustomerWebACLAssociation":false,
         "preProcessRuleGroups":[{"ruleGroupArn":null,
           "ruleGroupType":"ManagedRuleGroup","excludeRules":[],
           "overrideAction":{"type":"NONE"},
           "managedRuleGroupIdentifier":{"vendorName":"AWS",
             "managedRuleGroupName":"AWSManagedRulesCommonRuleSet",
             "version":null}}],
         "postProcessRuleGroups":[]}''', marks=[(6, 'true', '付いていない入口に、自動で付けます。false なら、見つけるだけです。'), (8, 'Exclude', 'このタグの付いた物だけを除きます。タグを付けられる人も、しぼります。'), (14, 'override', 'チームが既に付けたウェブ ACL は、置き換えません。')]),
 table=dict(title='組織に制御を広げる道具を、|制御|で選ぶ', cols=['広げたい制御', '道具', '新しい物への適用'], rows=[('WAF・SG・Network Firewall・Shield', 'Firewall Manager', '自動'), ('GuardDuty・Security Hub・Macie', '各サービスの組織の設定', '新しいアカウントで自動'), ('決まりの確認と修復', 'Config の適合パック（組織）', '自動'), ('ロールやルールなどの共通の物', 'CloudFormation StackSets', 'OU への自動デプロイ'), ('そもそも作らせない', 'SCP・RCP・宣言型ポリシー', '最初から効く')], hi=0),
 quiz=[('Organizations の全部のアカウントの ALB と API Gateway に、同じ WAF のルールを付けたい。新しく作られた物にも自動で付き、外されたら元に戻す。どうするか。',
  [('Firewall Manager の AWS WAF のポリシーを、自動の修復を有効にして作る', '今ある物にも、新しい物にも付きます。'), ('CloudFormation のテンプレートを、全部のチームに配る', '使わないチームや、外した物が残ります。'), ('CloudTrail で CreateLoadBalancer を探し、毎週手で付ける', '付くまでの間、守りがありません。'), ('SCP で、WAF のない ALB の作成を拒否する', '作成の時点では WAF を付けられず、条件にも書けません。')]),
  ('Firewall Manager のポリシーを作ろうとしたら、前提の条件が足りないと出た。Organizations は、全部の機能を有効にしてある。ほかに要るものはどれか。',
  [('Firewall Manager の管理者アカウントの指定と、対象のアカウント・リージョンでの AWS Config の有効化', 'リソースを見つけるのに、Config を使います。'), ('全アカウントでの Macie の有効化', 'S3 の中身を調べるもので、要りません。'), ('Direct Connect の接続', 'ポリシーの管理には、要りません。'), ('各アカウントの、ルートユーザーのアクセスキー', '作ってはいけない鍵です。')])]),

dict(skill='6.2.K1 6.2.2', wrong='入ってくる通信だけを見る', right='出ていく行き先も決める',
 need='侵入されても、データや鍵を外に送れないよう、外への通信を決めた相手にしぼりたい',
 L=[('nat', '外へは自由', ''), ('ec2', '!悪い部品', ''), ('ci-warn', '知らない国へ', '')], Lc=['行き先は無制限', '記録も見ていない'],
 R=[('r53', '③ 名前で断る', ''), ('nfw', '決めた相手', ''), ('endpoint', 'AWS は中を通る', '')], Rc=['行き先 9,100 → 38', '断ったら 2 分で通知'],
 prob='ビルドに混ざった悪い部品が、環境変数を外のサーバーへ送っていた。出ていく通信に決まりがなく、19 日間気付かなかった',
 key='「決めたドメインだけに、外への通信を許可」→ Network Firewall の TLS SNI・HTTP Host のルール',
 kw=('悪いドメインへの名前解決を断りたい', 'Route 53 Resolver DNS Firewall', 'SG は、ドメイン名を指定できない'),
 story='入口は、全部に守りが付きました。それでも、事故は起きます。ビルドで使う小さな部品に、悪いコードが混ざっていました。そのコードは、環境変数を読み、外のサーバーへ送ります。入ってくる通信だけを見ていたので、19 日間、だれも気付きませんでした。',
 fig=dict(title='|名前・行き先・中の道|で、出口をしぼる',
  groups=[('vpc', 'アプリの VPC', 0, 0, 1, 2), ('vpc', '点検の VPC', 2, 0, 3, 2)],
  nodes=dict(a=('ecs', 'アプリ', '', 0, 1), b=('codebuild', 'ビルド', '', 0, 0), d=('r53', 'DNS Firewall', '悪い名前', 1, 0), e=('endpoint', 'AWS へは中を通る', '', 1, 2), t=('tgw', 'Transit Gateway', '', 1, 1), f=('nfw', 'Network Firewall', '決めた 38 個', 2, 1), n=('nat', 'NAT', '', 3, 1), l=('logs', '断った記録', '', 2, 2), s=('ci-list', '許可の一覧', 'Git で管理', 2, 0), i=('ci-tool', '決済の会社', '', 4, 1), x=('ci-warn', '知らない相手', '', 4, 0), m=('cloudwatch', '急な増加', '2 分で通知', 3, 2), g=('guardduty', '怪しい通信', '', 4, 2)),
  edges=[('b', 'd', 1, ''), ('a', 't', None, ''), ('t', 'f', 2, ''), ('a', 'e', None, ''), ('s', 'f', 3, ''), ('f', 'n', None, ''), ('n', 'i', 4, ''), ('n', 'x', None, 'bad'), ('f', 'l', None, ''), ('l', 'm', 5, '')],
  steps=['悪い名前や、知らない名前の問い合わせを、DNS の段階で断ります。', '外への通信は、点検の VPC に集めます。', '行き先の一覧は、Git で確かめてから足します。', '一覧にある相手だけに出られます。S3 などは、エンドポイントで中を通ります。', '断った数が急に増えたら、すぐに知らせます。侵入の、早い合図です。']),
 code=dict(title='|決めた名前だけ|を通す', sec='AWS Network Firewall ・ Suricata 互換のルール', cap='2 つの相手だけを通し、ほかの TLS を記録して断るもの', lang='text',
  src='''# 決済の会社（サブドメインも含む）
pass tls $HOME_NET any -> $EXTERNAL_NET 443 (
  tls.sni; dotprefix; content:".payments.example.jp"; endswith;
  flow:to_server, established; sid:100001; rev:1;)

# 部品の置き場は、ビルドのサブネットからだけ
pass tls $BUILD_NET any -> $EXTERNAL_NET 443 (
  tls.sni; content:"packages.example.jp"; startswith; endswith;
  flow:to_server, established; sid:100002; rev:1;)

# そのほかの TLS は、記録して断る
drop tls $HOME_NET any -> $EXTERNAL_NET any (
  msg:"許可していない行き先"; tls.sni; pcre:"/.*/";
  flow:to_server, established; sid:100900; rev:1;)

# TLS でない通信も断る（相手を確かめる前の握手は通す）
drop tcp $HOME_NET any -> $EXTERNAL_NET !443 (
  msg:"443 以外"; flow:to_server, established;
  sid:100901; rev:1;)''', marks=[(3, 'dotprefix', '末尾が合う名前だけです。evil-payments.example.jp のような、似た名前は通しません。'), (7, 'BUILD_NET', '使う場所も、分けて決めます。'), (12, 'drop', '断った記録が、アラートのログに残ります。')], note='1 つのルールは、実際には 1 行で書きます。ルールの評価は「厳密な順序」にします。'),
 table=dict(title='外への通信の守りを、|見るもの|で選ぶ', cols=['見るもの', '部品', '注意'], rows=[('問い合わせた名前', 'Route 53 Resolver DNS Firewall', 'IP を直接使う通信は通る'), ('つなぐ相手の名前（SNI）', 'Network Firewall', '経路を通るように設計'), ('相手の IP とポート', 'セキュリティグループ', '名前は書けない'), ('AWS のサービスの、だれの物か', 'エンドポイントポリシー', '組織の物だけに'), ('要求ごとの行き先（プロキシ）', 'Network Firewall のプロキシ', '2026-08 はプレビュー')], hi=1),
 quiz=[('VPC の中のアプリから外への HTTPS を、決めた 20 のドメインだけに許可したい。相手の IP は変わる。断った通信の記録も残す。どうするか。',
  [('Network Firewall のステートフルルールで、SNI のドメインを許可の一覧と比べ、ログを有効にする', '名前で決められ、断った記録も残ります。'), ('セキュリティグループのアウトバウンドに、ドメイン名を書く', '書けるのは IP・プレフィックスリスト・SG です。'), ('ネットワーク ACL に、今の IP を書く', '相手の IP が変わると、つながりません。'), ('NAT ゲートウェイを消す', '必要な 20 の相手にも、つながりません。')]),
  ('VPC の中の台が、マルウェアの使う既知のドメインに問い合わせるのを断りたい。経路は変えず、すぐに始めたい。どうするか。',
  [('Route 53 Resolver DNS Firewall で、AWS 管理のドメインリストを断るルールグループを、VPC に関連付ける', '経路を変えずに、名前解決の段階で断れます。'), ('AWS WAF を、台に付ける', 'WAF は、入ってくるウェブの要求を見ます。'), ('VPC フローログを有効にする', '記録するだけで、断りません。'), ('CloudFront の地域の制限を使う', '外への通信とは、関係しません。')])]),

dict(skill='6.2.K2 6.2.4', wrong='証明書を手で入れ替える', right='取得から更新まで自動にする',
 need='短くなる証明書の期限に、人の作業なしで合わせ、期限切れをなくしたい',
 L=[('ci-list', '390 枚の表', ''), ('users', '手で更新', ''), ('ci-warn', '期限切れ', '年 4 回')], Lc=['期限は年々短く', '店舗は 380 台'],
 R=[('acm', '④ 自動の更新', ''), ('ci-loop', 'ACME', ''), ('cloudwatch', '30 日前に通知', '')], Rc=['期限切れ 0 回', '手の作業 0 枚'],
 prob='390 枚の証明書を表で管理し、年 4 回は期限が切れていた。最長の期間は 200 日になり、作業は 2 倍に増えた',
 key='「ALB・CloudFront の証明書を、自動で更新」→ ACM の公開証明書を、DNS の検証で',
 kw=('社内のサービスどうしの、相互 TLS', 'AWS Private CA の証明書', 'CloudFront に使う証明書は、バージニア北部に置く'),
 story='出口も、決めた相手だけになりました。その通信を守る証明書で、また電話が鳴ります。取引先の接続が、朝の 9 時に全部切れました。期限切れです。表には書いてありました。しかも、公開の証明書の最長の期間は、2026 年 3 月に 200 日になりました。2029 年には 47 日になります。',
 fig=dict(title='|使う場所|ごとに、自動の更新を選ぶ',
  groups=[('n', '証明書を出す', 1, 0, 1, 2), ('n', '使う場所', 2, 0, 3, 2)],
  nodes=dict(d=('r53', 'DNS の検証', '消さない', 0, 0), r=('ci-list', '組織の一覧', '390 枚', 0, 1), i=('ci-key', '社内の決まり', '', 0, 2), a=('acm', 'ACM', '公開', 1, 0), e=('acm', 'ACME の入口', '名前を先に承認', 1, 1), p=('acm', 'Private CA', '社内だけ', 1, 2), u1=('alb', 'ALB・CDN', '自動で更新', 2, 0), u2=('onprem', '店舗のサーバー', 'certbot', 2, 1), u3=('ecs', 'サービスの間', '相互 TLS', 2, 2), n=('cloudwatch', '残りの日数', '30 日で通知', 4, 1), h=('eventbridge', '期限が近い', '', 4, 0), c=('config', '期限の決まり', '', 4, 2), k=('ci-check', '鍵は外に出ない', '', 3, 0), t=('ci-loop', '更新して読み直す', '', 3, 1), s=('ci-check', '7 日の証明書', '短く', 3, 2)),
  edges=[('d', 'a', 1, ''), ('r', 'e', None, ''), ('i', 'p', None, ''), ('a', 'u1', None, ''), ('e', 'u2', 2, ''), ('p', 'u3', 3, ''), ('u1', 'k', None, ''), ('u2', 't', 4, ''), ('u3', 's', None, ''), ('k', 'h', None, ''), ('t', 'n', 5, ''), ('s', 'c', None, '')],
  steps=['AWS の中の入口は、ACM と DNS の検証にします。DNS の記録を残せば、更新は自動です。', '店舗のサーバーは、ACME の入口から自動で受け取ります。使える名前は、先に承認しておきます。', '社内のサービスの間は、Private CA の証明書で、互いに確かめます。', '更新したら、サーバーに読み直させます。', '残りの日数を見張ります。自動の更新が止まったときに、気付くためです。']),
 code=dict(title='|2 つの場所|の更新を、自動にする', sec='シェル ・ AWS Certificate Manager と certbot', cap='ALB 用は DNS の検証、店舗用は ACME で受け取るもの', lang='bash',
  src='''# 1. ALB 用：DNS で検証する公開の証明書
aws acm request-certificate --domain-name shop.example.jp \\
  --subject-alternative-names api.shop.example.jp \\
  --validation-method DNS --key-algorithm EC_prime256v1

# 2. 店舗のサーバー：ACM の ACME の入口から受け取る
certbot certonly --standalone \\
  --server "$ACM_ACME_URL" \\
  --eab-kid "$EAB_KID" --eab-hmac-key "$EAB_KEY" \\
  --domain pos-0123.store.example.jp \\
  --deploy-hook "systemctl reload nginx"

# 3. 残りが 30 日を切ったら、知らせる
aws cloudwatch put-metric-alarm --alarm-name cert-shop \\
  --namespace AWS/CertificateManager \\
  --metric-name DaysToExpiry --statistic Minimum \\
  --dimensions Name=CertificateArn,Value="$CERT_ARN" \\
  --period 86400 --evaluation-periods 1 --threshold 30 \\
  --comparison-operator LessThanThreshold \\
  --alarm-actions "$TOPIC"''', marks=[(4, 'DNS', '検証の CNAME を消さなければ、更新のときも自動で通ります。メールの検証は、2027 年に終わります。'), (9, 'eab', 'ACM が出す登録用の鍵です。Secrets Manager に置きます。'), (18, '30', 'ACM の更新は、期限の 45 日前から始まります。30 日を切ったら、失敗しています。')]),
 table=dict(title='証明書を、|使う場所|で選ぶ', cols=['使う場所', '選ぶもの', '更新'], rows=[('ALB・CloudFront・API Gateway', 'ACM の公開証明書', '自動（DNS の検証）'), ('EC2・オンプレミスの公開サーバー', 'ACM の ACME・書き出せる証明書', 'クライアントが自動で'), ('社内のサービス・相互 TLS', 'AWS Private CA', 'ACM の管理か、短い期間'), ('外で買った証明書', 'ACM に取り込む', '自動ではない。期限を見張る'), ('IoT の機器', 'AWS IoT Core の証明書', '機器の登録と一緒に')], hi=0),
 quiz=[('ALB に、ACM へ取り込んだ外部の証明書を使っている。更新を忘れて、期限が切れた。今後、人の作業をなくしたい。どうするか。',
  [('ACM で DNS 検証の公開証明書を作って ALB に付け、検証の CNAME を残す', 'ACM が自動で更新します。取り込んだ証明書は、自動では更新されません。'), ('取り込んだ証明書に、自動の更新を設定する', 'その機能は、ありません。'), ('期限の 1 週間前に、カレンダーで知らせる', '人の作業が、残ります。'), ('期限が 5 年の公開証明書を買う', '公開の証明書は、最長 200 日です（2026-03-15 から）。')]),
  ('社内の 60 のマイクロサービスの間で、互いに証明書で確かめる通信にしたい。インターネットには公開しない。証明書は、自動で短い期間ごとに入れ替える。どうするか。',
  [('AWS Private CA を作り、社内用の証明書を自動で出す（ECS Service Connect や cert-manager と組み合わせる）', '社内だけで信頼する認証局として使えます。'), ('ACM の公開証明書を、全部のコンテナに使う', '社内の名前が公開の記録に残り、クライアントの確認にも向きません。'), ('自己署名の証明書を、手で配る', '入れ替えと失効の管理ができません。'), ('全部を、1 枚の証明書にする', '1 つ漏れると、全部が危なくなります。')])]),

dict(skill='6.2.3 6.2.K3', wrong='機密の場所を聞き取りで調べる', right='中身を自動で調べ続ける',
 need='どのバケットに個人情報があるかを、増え続けるファイルから見つけ、すぐに守りたい',
 L=[('users', '聞き取り', '年 1 回'), ('ci-file', '「ありません」', ''), ('s3', '!免許証の写し', '')], Lc=['4,800 バケット', '回答は 40%'],
 R=[('macie', '⑤ 毎日の見本', ''), ('eventbridge', '見つけたら', ''), ('lambda', '隔離とタグ', '')], Rc=['19 か所を発見', '隔離まで 6 分'],
 prob='年 1 回の聞き取りでは「個人情報はない」だったログのバケットに、会員の免許証の番号が 21 万件入っていた',
 key='「S3 の中の個人情報を、自動で見つける」→ Amazon Macie（結果は EventBridge へ）',
 kw=('自社の会員番号の形も探したい', 'Macie のカスタムデータ識別子（正規表現とキーワード）', 'GuardDuty は脅威、Inspector は脆弱性、Macie は機密データ'),
 story='証明書の期限切れも、なくなりました。通信は守れています。では、守る相手のデータは、どこにあるのでしょう。年 1 回の聞き取りでは「ログだけです」と答えたバケットを、試しに開きました。問い合わせの添付のファイルに、会員の免許証の番号が並んでいました。',
 fig=dict(title='|見つけて、しるしを付け、隔離する|',
  groups=[('acct', 'セキュリティのアカウント', 1, 0, 3, 2)],
  nodes=dict(s=('s3', '4,800 バケット', '65 アカウント', 0, 1), a=('macie', '自動の発見', '毎日、見本を', 1, 0), j=('macie', '詳しいジョブ', '怪しい所だけ', 1, 1), c=('ci-search', '自社の形', '会員番号', 1, 2), f=('securityhub', '結果', '重さつき', 2, 0), e=('eventbridge', '重い結果', '', 2, 1), l=('lambda', '隔離', '', 3, 1), t=('ci-list', 'タグ', 'pii=high', 3, 0), q=('s3', '隔離の置き場', '別のキー', 4, 1), n=('sns', '持ち主へ', '', 3, 2), o=('ci-check', 'ログから消す', '元を直す', 4, 2), b=('iam', 'タグで許可', '', 4, 0), r=('s3', '結果の保存', '90 日より長く', 2, 2)),
  edges=[('s', 'a', None, ''), ('s', 'j', 1, ''), ('a', 'f', None, ''), ('j', 'e', 2, ''), ('c', 'r', None, ''), ('e', 'l', 3, ''), ('l', 't', None, ''), ('l', 'q', 4, ''), ('t', 'b', None, ''), ('l', 'n', None, ''), ('n', 'o', 5, '')],
  steps=['全部のバケットから、毎日見本を取って調べます。怪しい所だけを、詳しく調べます。', '免許証の番号などの重い結果を、イベントとして受けます。', 'ファイルにタグを付けると、決めた人しか読めなくなります。', '別のキーで暗号化した、隔離の置き場に移します。', '持ち主に知らせ、ログに書かないように、アプリを直します。']),
 code=dict(title='|見つけたら、6 分で隔離|', sec='Python ・ Macie の結果を受ける Lambda', cap='タグを付け、隔離の置き場に写してから、元を消すもの', lang='python',
  src='''# 型: {"source":["aws.macie"],"detail-type":["Macie Finding"],
#      "detail":{"severity":{"description":["High"]}}}
import boto3, os

s3 = boto3.client("s3")

def handler(event, context):
    d = event["detail"]
    if d.get("category") != "CLASSIFICATION":
        return
    hit = d["resourcesAffected"]
    b, k = hit["s3Bucket"]["name"], hit["s3Object"]["key"]
    s3.put_object_tagging(Bucket=b, Key=k, Tagging={
        "TagSet": [{"Key": "pii", "Value": "high"}]})
    if hit["s3Bucket"].get("tags") and any(
            t == {"key": "keep", "value": "in-place"}
            for t in hit["s3Bucket"]["tags"]):
        return                       # 業務で使う正しい場所
    s3.copy_object(Bucket=os.environ["QUARANTINE"], Key=f"{b}/{k}",
        CopySource={"Bucket": b, "Key": k})
    s3.delete_object(Bucket=b, Key=k)''', marks=[(9, 'CLASSIFICATION', '中身の結果だけを扱います。公開などの設定の結果は、別の流れです。'), (13, 'tagging', '先にタグを付けます。写している間も、読めなくなります。'), (21, 'delete', 'バージョニングが有効なら、前の版は残ります。間違いなら戻せます。')], note='put_object_tagging は、今あるタグを全部置き換えます。本番では、先に今のタグを読みます。'),
 table=dict(title='「見つける」サービスを、|見るもの|で分ける', cols=['サービス', '見るもの', '見つかるもの'], rows=[('Macie', 'S3 のファイルの中身と設定', '個人情報・公開のバケット'), ('GuardDuty', 'ログと動き・マルウェア', '侵入や、怪しい利用'), ('Inspector', 'EC2・ECR・Lambda・コード', '脆弱性'), ('IAM Access Analyzer', 'リソースのポリシー', '外から使えるもの'), ('CloudWatch Logs のデータ保護', 'ログの行', '個人情報（隠せる）')], hi=0),
 quiz=[('65 アカウントの S3 に、クレジットカードの番号や個人情報が置かれていないかを、続けて調べたい。費用は抑え、見つかったら自動で対応する。どうするか。',
  [('Macie を組織で有効にして自動の機密データ検出を使い、結果を EventBridge で Lambda に渡す', '見本を毎日調べて費用を抑え、見つけたらすぐ動けます。'), ('GuardDuty の S3 保護を有効にする', '怪しい操作は見つかりますが、中身の個人情報は探しません。'), ('S3 Inventory で、ファイル名を調べる', '名前と大きさだけで、中身は分かりません。'), ('全ファイルを毎日、Lambda で開いて正規表現で調べる', '費用と作りが大きくなります。')]),
  ('Macie が、社内の「MN-」で始まる 10 桁の会員番号を見つけない。どうするか。',
  [('正規表現と、近くに出るキーワードで、カスタムデータ識別子を作る', '自社だけの形は、自分で定義します。'), ('Macie の実行を、毎時間にする', '形を知らないので、回数を増やしても見つかりません。'), ('S3 のバージョニングを有効にする', '探す機能とは、関係しません。'), ('許可リストに「MN-」を足す', '許可リストは、結果から除くためのものです。')])]),

dict(skill='6.2.K3 6.2.1', wrong='本番の写しをそのまま渡す', right='隠してから、期限つきで渡す',
 need='開発や分析に本物に近いデータを使わせ、個人情報は渡さないようにしたい',
 L=[('rds', '本番の写し', ''), ('users', '開発 240 人', ''), ('ci-warn', '名簿が見える', '')], Lc=['写しが 73 個', 'いつまでも残る'],
 R=[('sfn', '⑥ 隔離して加工', ''), ('ci-check', '残りを検査', ''), ('rds', '14 日で消える', '')], Rc=['本物の名簿 0 件', '準備は 2 時間で自動'],
 prob='試験のために本番の DB の写しを 73 個作り、開発の 240 人が、420 万人の名前と電話番号を見られる状態だった',
 key='「本番のデータを、個人情報を除いて開発に」→ 隔離したアカウントで復元・マスキング・検査してから共有',
 kw=('別アカウントに、暗号化したスナップショットを共有', 'カスタマーマネージドキーで暗号化し、キーも共有', 'AWS マネージドキー（aws/rds）では、共有できない'),
 story='S3 の中の機密は、自動で見つかるようになりました。では、DB はどうでしょう。開発のアカウントを調べると、本番の写しが 73 個ありました。「本物のデータでないと、不具合が出ない」からです。そこには、420 万人の名前と電話番号が、そのまま入っていました。',
 fig=dict(title='|隔離・加工・検査|の後に渡す',
  groups=[('acct2', '本番', 0, 0, 0, 2), ('acct', '加工のアカウント', 1, 0, 3, 2)],
  nodes=dict(p=('rds', '本番の DB', '', 0, 1), s=('backup', '写し', 'CMK で暗号化', 0, 0), r=('rds', '復元', '外に出られない', 1, 1), f=('sfn', '毎週の流れ', '', 1, 0), m=('ci-tool', '隠す', '名前・電話・住所', 2, 1), k=('ci-key', '同じ人は同じ値', '結び付きを保つ', 2, 0), v=('ci-search', '残りの検査', '', 3, 1), x=('ci-warn', '見つかったら中止', '', 3, 2), d=('rds', '開発の DB', '別のキー', 4, 1), t=('ci-loop', '14 日で削除', '', 4, 2), o=('ci-check', '元の写しを消す', '', 3, 0), c=('orgs', '直接の共有を禁止', 'SCP', 0, 2), g=('ci-list', '件数は 10% に', '', 2, 2)),
  edges=[('p', 's', None, ''), ('s', 'f', None, ''), ('p', 'r', 1, ''), ('r', 'm', 2, ''), ('m', 'k', None, ''), ('m', 'g', None, ''), ('m', 'v', 3, ''), ('v', 'x', None, 'bad'), ('v', 'o', None, ''), ('v', 'd', 4, ''), ('d', 't', 5, '')],
  steps=['本番の写しを、人が入れない加工のアカウントに復元します。', '名前・電話・住所を、別の値に替えます。同じ人は同じ値になるので、表の結び付きは残ります。', '元の形の値が残っていないかを検査します。1 件でもあれば、渡しません。', '別のキーで暗号化した写しを、開発に渡します。', '14 日で消えます。新しいものは、毎週自動でできます。']),
 code=dict(title='|結び付きを残して|、隠す', sec='SQL ・ PostgreSQL（加工のアカウント）', cap='同じ人は同じ値にし、最後に残りを数えるもの', lang='sql',
  src='''-- 鍵は Secrets Manager から渡し、終わったら捨てる
CREATE EXTENSION IF NOT EXISTS pgcrypto;
BEGIN;
UPDATE members SET
  name  = '会員' || left(encode(
            hmac(member_id::text, :'k', 'sha256'), 'hex'), 8),
  email = left(encode(hmac(lower(email), :'k', 'sha256'),
            'hex'), 16) || '@example.com',
  phone = '000-0000-' || lpad((member_id % 10000)::text, 4, '0'),
  address = split_part(address, ' ', 1),
  birthday = date_trunc('year', birthday);
UPDATE inquiries SET body = '（本文は消しました）';
COMMIT;
VACUUM FULL members;
VACUUM FULL inquiries;

-- 残りの検査（0 でなければ、流れを止める）
SELECT count(*) AS leaked FROM members
 WHERE email !~ '@example\\.com$'
    OR phone !~ '^000-0000-';''', marks=[(6, 'hmac', '同じ会員は、同じ値になります。鍵がなければ、元の値を当てにくくなります。'), (12, 'body', '自由に書く欄には、何が入っているか分かりません。全部消します。'), (14, 'VACUUM', '更新の前の値は、ファイルの中に残ります。書き直して消します。')]),
 table=dict(title='データの守り方を、|一生の順|で決める', cols=['時期', '決めること', '使うもの'], rows=[('作る', '種類の印を付ける', 'タグ・Macie'), ('置く', '公開しない・暗号化', 'パブリックアクセスブロック・KMS'), ('使う', '見せる範囲をしぼる', 'Lake Formation・マスキング'), ('渡す', '除いて、期限を付ける', '加工の流れ・署名つき URL'), ('消す', '保持の後に消す', 'ライフサイクル・キーの削除')], hi=3),
 quiz=[('開発チームが、本番に近いデータで試験したい。個人情報は、開発のアカウントに入れてはいけない。毎週、自動で用意する。どうするか。',
  [('隔離したアカウントで写しを復元し、個人情報を隠して検査した後の写しだけを、開発に共有する', '元の値は、開発のアカウントに入りません。'), ('本番の写しを開発に復元し、すぐに隠す', '短い間でも、個人情報が入ります。'), ('開発の人に、本番の DB の読み取りの権限を付ける', '個人情報を、直接見られます。'), ('写しを共有し、「見ない」という決まりを作る', '見られる状態は、変わりません。')]),
  ('RDS の暗号化したスナップショットを、別のアカウントに共有しようとしたら、できなかった。既定のキー（aws/rds）で暗号化している。どうするか。',
  [('カスタマーマネージドキーで暗号化した写しを作り、キーポリシーで相手を許可してから共有する', 'AWS マネージドキーは、別のアカウントに使わせられません。'), ('スナップショットを、公開にする', '暗号化した写しは公開できず、してはいけません。'), ('相手に、aws/rds の権限を付ける', 'AWS マネージドキーのポリシーは、変えられません。'), ('暗号化を外した写しを、直接作る', '暗号化したものから、していない写しは作れません。')])]),

dict(skill='6.2.4 6.2.K3', wrong='1 つのキーで全部を暗号化する', right='用途と人でキーを分ける',
 need='暗号化を「印を付けるだけ」で終わらせず、読める人を分け、別の地域でも復号したい',
 L=[('kms', 'キー 1 つ', '全部に使用'), ('users', '全員が使える', ''), ('ci-warn', '消すと全滅', '')], Lc=['管理者も復号できる', '大阪では開けない'],
 R=[('kms', '⑦ 用途ごと', ''), ('ci-split', '管理と使用', ''), ('ci-loop', '自動の更新', '')], Rc=['34 個のキー', '大阪でも復号'],
 prob='全部のデータを 1 つのキーで暗号化し、だれでも使えたため、権限のない担当も、給与のファイルを復号できていた',
 key='「キーの管理者は、データを読めないように」→ キーポリシーで、管理と使用の権限を分ける',
 kw=('専有の HSM で、キーの材料を自分だけが管理', 'AWS CloudHSM（KMS のカスタムキーストアにも使える）', 'S3 の KMS の呼び出しの費用は、S3 バケットキーで減らす'),
 story='最後は、暗号化です。全部のデータに、暗号化の印が付いています。監査の人が聞きました。「このキーを使えるのは、だれですか」。答えは「全員」でした。1 つのキーで全部を守ると、1 つの許可で、全部が開きます。印はあっても、守りにはなっていませんでした。',
 fig=dict(title='|用途・役割・地域|でキーを分ける',
  groups=[('n', 'キー（KMS）', 1, 0, 2, 2)],
  nodes=dict(a=('users', 'キーの管理者', '中身は読めない', 0, 0), u=('role', '給与のアプリ', '使うだけ', 0, 1), h=('hsm', 'CloudHSM', '専有の装置', 0, 2), k1=('kms', '給与のキー', '', 1, 1), k2=('kms', '注文のキー', '複数リージョン', 1, 0), k3=('kms', '決済のキー', 'カスタムキーストア', 1, 2), r=('ci-loop', '毎年の更新', '自動', 2, 1), o=('kms', '大阪の同じキー', '', 2, 0), v=('ci-check', 'S3 からだけ', 'ViaService', 2, 2), s=('s3', '給与のファイル', 'バケットキー', 3, 1), d=('dynamodb', '注文の表', '', 3, 0), l=('cloudtrail', '復号の記録', '', 4, 1), p=('ci-warn', '削除は 30 日待つ', '知らせる', 4, 2), c=('config', '既定の暗号化', '全リージョン', 4, 0)),
  edges=[('a', 'k2', None, ''), ('u', 'k1', 1, ''), ('h', 'k3', None, ''), ('k2', 'o', 2, ''), ('k1', 'r', 3, ''), ('k3', 'v', None, ''), ('r', 's', 4, ''), ('o', 'd', None, ''), ('s', 'l', 5, ''), ('d', 'c', None, ''), ('l', 'p', None, '')],
  steps=['キーを使えるのは、そのデータを扱うロールだけです。管理者は、設定はできても復号はできません。', '別の地域でも使うデータは、マルチリージョンキーにします。', '材料は、毎年自動で新しくなります。古いデータも、そのまま復号できます。', 'S3 バケットキーで、KMS の呼び出しを減らします。', '復号は全部記録に残ります。キーの削除は、待つ間に取り消せます。']),
 code=dict(title='|管理する人と、使う人|を分ける', sec='AWS KMS ・ キーポリシー', cap='管理者は復号できず、アプリは S3 を通してだけ使えるもの', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [
  { "Sid": "Admin", "Effect": "Allow",
    "Principal": { "AWS":
      "arn:aws:iam::111122223333:role/key-admin" },
    "Action": [ "kms:Describe*", "kms:List*", "kms:Get*",
      "kms:PutKeyPolicy", "kms:EnableKeyRotation",
      "kms:EnableKey", "kms:DisableKey", "kms:TagResource",
      "kms:ScheduleKeyDeletion", "kms:CancelKeyDeletion" ],
    "Resource": "*" },
  { "Sid": "UseThroughS3", "Effect": "Allow",
    "Principal": { "AWS":
      "arn:aws:iam::111122223333:role/payroll-app" },
    "Action": [ "kms:Decrypt", "kms:GenerateDataKey" ],
    "Resource": "*",
    "Condition": { "StringEquals": {
      "kms:ViaService": "s3.ap-northeast-1.amazonaws.com",
      "kms:CallerAccount": "111122223333" } } },
  { "Sid": "NoQuickDelete", "Effect": "Deny", "Principal": "*",
    "Action": "kms:ScheduleKeyDeletion", "Resource": "*",
    "Condition": { "NumericLessThan": {
      "kms:ScheduleKeyDeletionPendingWindowInDays": "30" } } } ] }''', marks=[(5, 'Describe', '設定の操作だけです。kms:Decrypt は、入れていません。'), (16, 'ViaService', 'S3 を通した使用だけです。キーを直接使って、ほかの物を復号できません。'), (21, '30', '待つ期間を、最長の 30 日に決めます。')], note='管理者は、キーポリシーを変えて自分に権限を付けられます。PutKeyPolicy の実行は、必ず通知します。'),
 table=dict(title='キーの種類を、|求めること|で選ぶ', cols=['求めること', '選ぶもの', '要点'], rows=[('暗号化だけでよい', 'AWS 所有・AWS マネージドキー', 'ポリシーは変えられない'), ('使う人を決める・共有する', 'カスタマーマネージドキー', '更新は 90〜2560 日'), ('別の地域でも復号', 'マルチリージョンキー', '同じ材料。ポリシーは別'), ('材料を自分で用意', 'インポートしたキー', '材料の控えは自分で'), ('専有の HSM', 'CloudHSM・カスタムキーストア', '台の管理と、2 つの AZ')], hi=1),
 quiz=[('S3 の給与のファイルを、SSE-KMS で暗号化する。キーの管理者は、設定を変えられるが、ファイルは復号できないようにする。どうするか。',
  [('カスタマーマネージドキーのキーポリシーで、管理の操作と、使用の操作（Decrypt など）を、別のロールに許可する', '管理と使用を、分けて許可できます。'), ('AWS マネージドキー（aws/s3）を使う', 'ポリシーを変えられず、分けられません。'), ('SSE-S3 に変える', '読む人を、キーで分けられません。'), ('管理者のロールに、AdministratorAccess を付ける', '復号もできるようになります。')]),
  ('規制で、キーの材料を、自社だけが管理する専有の FIPS 140 レベル 3 の装置に置く必要がある。S3 や EBS の暗号化は、KMS の統合のまま使いたい。どうするか。',
  [('CloudHSM クラスターを作り、KMS のカスタムキーストアとして使う', '材料は専有の装置に残り、AWS のサービスの統合も使えます。'), ('KMS のカスタマーマネージドキーを、そのまま使う', '共有の装置で、専有の条件に合いません。'), ('Secrets Manager に、キーの材料を置く', 'HSM ではありません。'), ('アプリの中で暗号化し、キーをコードに書く', '管理の条件に合わず、漏れるおそれがあります。')])])]
SERVICES = [('waf', 'AWS WAF・AWS Shield', '入口の攻撃を断る'), ('fwm', 'AWS Firewall Manager', '守りを、組織に自動で付ける'), ('nfw', 'AWS Network Firewall', '外への通信を、決めた相手だけに'), ('acm', 'AWS Certificate Manager', '公開の証明書の取得と更新'), ('acm', 'AWS Private CA', '社内だけの証明書'), ('macie', 'Amazon Macie', 'S3 の中の機密データを見つける'), ('kms', 'AWS KMS', '用途ごとのキーと、使う人の許可'), ('hsm', 'AWS CloudHSM', '専有の装置でキーを持つ')]
SOURCES = [D + x for x in ('AmazonCloudFront/latest/DeveloperGuide/private-content-vpc-origins.html|CloudFront：VPC オリジン', 'waf/latest/developerguide/fms-chapter.html|AWS Firewall Manager', 'network-firewall/latest/developerguide/suricata-examples.html|Network Firewall：ルールの例', 'Route53/latest/DeveloperGuide/resolver-dns-firewall.html|Route 53 Resolver DNS Firewall', 'acm/latest/userguide/dochistory.html|ACM：変更の履歴（期間・ACME）', 'acm/latest/userguide/managed-renewal.html|ACM：自動の更新', 'macie/latest/user/discovery-asdd.html|Macie：自動の機密データ検出', 'AmazonRDS/latest/UserGuide/share-encrypted-snapshot.html|RDS：暗号化したスナップショットの共有', 'kms/latest/developerguide/key-policies.html|KMS：キーポリシー', 'kms/latest/developerguide/key-store-overview.html|KMS：カスタムキーストア')]
