# -*- coding: utf-8 -*-
"""DOP-C02 分野6 その2（タスク 6.2：セキュリティ制御とデータ保護の自動化）の原稿。"""
META = dict(gl_per=10,
 id='dop-6b',
 task='6.2',
 title='セキュリティ制御の自動化',
 part_title='分野6 その2',
 task_ja='セキュリティ制御とデータ保護を自動化する',
 hero=('守りを重ね、', '全部に自動で付ける'),
 hero_sub='AWS WAF・AWS Firewall Manager・AWS Network Firewall・AWS Certificate Manager・Amazon Macie・AWS KMS・AWS CloudHSM',
 intro='ID と権限は整いました。次は、通信とデータの保護です。214 の公開エンドポイントと 4,800 の S3 バケットを、自動で保護します。',
 how_title='セキュリティコントロールは、|受信 → 送信 → データ|の順に設計する',
 how=[('1. 受信の通信', 'blue', 'waf:AWS WAF|攻撃を拒否 -> sg:セキュリティグループ|前の層だけ許可', ['WAF を通らない接続をなくします。', '各層は、前の層からの通信だけを許可します。', '新しい API にも、WAF を自動で適用します。']), ('2. 送信と証明書', 'purple', 'nfw:AWS Network Firewall|送信先を限定 -> acm:ACM|証明書を自動更新', ['送信先を、許可したドメインに限定します。', '拒否した通信の増加を、アラームで通知します。', 'TLS の証明書は、自動で更新します。']), ('3. データ', 'green', 'macie:Amazon Macie|機密データを検出 -> kms:AWS KMS|用途ごとに暗号化', ['S3 の機密データを、毎日検出します。', '本番のデータは、マスキングして渡します。', '復号できるロールを、キーごとに限定します。'])],
 goal='214 の公開エンドポイントすべてに、WAF を適用した構成',
 back='7 つの間違いを直した構成',
 closing=('WAF は組織に自動適用し、', 'キーは用途ごとに分ける'),
 rules=[('公開エンドポイントは、多層防御で保護する', 'WAF・非公開の ALB・セキュリティグループを組み合わせる'), ('コントロールは、組織に自動で適用する', 'WAF は Firewall Manager、機密データの検出は Macie'), ('KMS キーは、用途ごとに分ける', '管理する権限と、復号する権限も分ける')],
 next='次は「分野6 その3・監視と監査」（タスク 6.3）',
 terms={'VPC オリジン': 'CloudFront から、プライベートサブネットの ALB・NLB・EC2 に直接接続する機能', 'マネージドプレフィックスリスト': 'AWS のサービスが使う IP アドレスの範囲を、AWS が更新する一覧', '多層防御': '種類の違う対策を重ね、1 つを突破されても次の層で防ぐ考え方', 'レートベースのルール': '一定時間のリクエスト数が上限を超えた送信元を、AWS WAF で拒否するルール', 'ポリシーの対象': 'Firewall Manager のポリシーを適用する、OU・アカウント・リソースの範囲', 'カウントモード': 'ルールに一致したリクエストを拒否せず、件数だけを記録する AWS WAF の動作', 'SNI': 'TLS の接続の始めに、クライアントが送信する接続先のドメイン名', '許可リスト': 'Network Firewall では通信を許可するドメインの一覧、Macie では検出結果から除外する文字列の一覧', '検出ジョブ': 'Macie の機密データ検出ジョブ。指定した S3 バケットを、1 回か定期的に検査するジョブ', '検査用の VPC': '外部への通信を集約し、Network Firewall で検査するための VPC', 'アラートログ': 'Network Firewall のルールが、拒否かアラートの動作をした通信の記録', 'ACME': '証明書の取得と更新を自動化する標準のプロトコル（Automatic Certificate Management Environment）', '証明書の透明性ログ': '公開の認証局が発行した証明書を記録し、誰でも検索できるようにする公開のログ（Certificate Transparency）', 'EAB': 'ACME クライアントを、許可したエンドポイントに登録するための認証情報（外部アカウントバインディング）', 'DNS 検証': 'ACM が指定した CNAME レコードで、ドメインの所有を確認する方法', 'certbot': '証明書を取得・更新する、代表的な ACME クライアント', 'カスタムデータ識別子': 'Macie で、自社で決めた形式のデータを、正規表現とキーワードで検出する設定', 'マネージドデータ識別子': 'Macie に用意されている、カード番号などの機密データの検出ルール', 'マスキング': '個人情報を、元の値が分からない別の値に置き換える処理', 'S3 バケットキー': 'バケットの単位のキーを再利用し、S3 から KMS へのリクエストを減らす機能', 'レプリカキー': 'マルチリージョンキーを別のリージョンに複製した、同じキー ID とキーマテリアルのキー', 'カスタムキーストア': 'KMS キーのキーマテリアルを、自社の CloudHSM クラスターに保存する機能'},
 d_how='''章 タスク 6.2 で問われるのは、コントロールの自動適用、多層防御、機密データの検出、転送中と保管時の暗号化の 4 つです。
章 共通する考え方は「1 つの対策に頼らない」「新しいリソースにも自動で適用する」です。
読 左の列から順に検討します。左と中央が通信の保護、右がデータの保護です。''',
 d_task='''章 CloudFront・WAF・セキュリティグループを組み合わせて、多層防御を作ります。
章 Firewall Manager と Macie で、65 アカウントへの適用と検出を自動化します。
章 ACM と KMS で、転送中と保管時のデータを暗号化します。
読 ケース 1・2 が受信、ケース 3・4 が送信先と証明書、ケース 5〜7 がデータの保護です。''',
 goal_g='''
 . | f=fwm:AWS Firewall Manager／WAF を自動で適用#2 | i=macie:Amazon Macie／機密データの検出#5 | s=s3:Amazon S3／4,800 のバケット | k=kms:AWS KMS／用途ごとの 34 のキー#7
 u=users:お客様 | c=cloudfront:Amazon CloudFront／VPC オリジン#1 | a=alb:Application Load Balancer／非公開#1 | e=ec2:Amazon EC2／会員の API | d=rds:Amazon RDS／会員の DB
 p=server:許可した送信先 | m=acm:AWS Certificate Manager／証明書の自動更新#4 | . | n=nfw:AWS Network Firewall／送信先を 38 に限定#3 | x=sfn:AWS Step Functions／毎週のマスキング#6
 [cloud] f i s k c a e d m x n [acct 監査アカウント] f i [acct 本番アカウント] c a e d [acct ネットワークアカウント] n [acct 加工用アカウント] x
 u>c; f>c; m>c; c>a; a>e; e>d; i>s; s>k; d>k; d>x; e>n; n>p''',
 d_goal='''章 会員の API への通信は、CloudFront と WAF を必ず通ります。外部への通信は、Network Firewall が送信先を確認します。
章 会員の DB のデータは、加工用アカウントでマスキングした後に、開発アカウントへ渡します。
読 2 段目が会員の API です。上の段の Firewall Manager と Macie は、監査アカウントから全アカウントを管理します。
読 右の列は、上から順に、暗号化のキー、会員の DB、マスキングのワークフローです。''',
 no=('環境', 'アカウント', 'リージョン', 'リクエスト', '透明性', 'アクセスコントロール'),
 names={'ACM の ACME エンドポイント': ('ACME クライアントが、公開証明書を取得して更新するための、ACM のマネージドなエンドポイント', 'https://docs.aws.amazon.com/acm/latest/userguide/acm-acme.html')})
CASES = [
dict(skill='6.2.K1 6.2.2',
 t='|CloudFront の VPC オリジン|で、ALB を非公開にする',
 wrong='WAF を CloudFront だけに適用する',
 right='ALB を非公開にし、多層防御にする',
 need='WAF を通らない接続をなくし、1 つの対策を突破されても次の層で防ぎたい',
 cmp='''
 u=users:お客様 | c=cloudfront:Amazon CloudFront／WAF を適用 | a-=alb:インターネット向け & v+=alb:VPC オリジン
 x=client:攻撃者のプログラム | . | e=ec2:会員の API
 [vpc 本番の VPC] a v e
 - u>c; c>a; x>a bad 40 万回; a>e
 + u>c; c>v; x>v x 経路なし; v>e''',
 prob='CloudFront に WAF を適用していたが、インターネット向けの ALB に直接接続され、会員の API が 1 晩で 40 万回呼び出された',
 key='「CloudFront を経由しないリクエストを拒否する」→ 非公開の ALB と、CloudFront の VPC オリジン',
 kw=('HTTP のリクエストを大量に送る DDoS 攻撃を防ぎたい', 'WAF のレートベースのルール', '専門チームの支援も必要なら、Shield Advanced を追加する'),
 d='''場 ID と権限は整いました。ある晩、会員の API が 40 万回呼び出され、アプリの応答が遅くなります。
場 CloudFront の WAF のログには、攻撃の記録がありません。攻撃者は、ALB の DNS 名に直接接続していました。
し VPC オリジンは、プライベートサブネットの ALB に、CloudFront から接続する機能です。ALB に公開の IP アドレスは要りません。
ほ ALB を公開したまま使う場合は、マネージドプレフィックスリストに加え、CloudFront が付けるカスタムヘッダーの値も確認します。
試 「S3 のバケットに、CloudFront からだけ接続させたい」→ オリジンアクセスコントロール（OAC）です。''',
 fig=dict(title='|セキュリティグループ|で、前の層からの通信だけを許可する', g='''
 u=users:お客様 | c=cloudfront:Amazon CloudFront／VPC オリジン | a=alb:Application Load Balancer／非公開の ALB | e=ec2:Amazon EC2／会員の API | d=rds:Amazon RDS／会員の DB
 . | w=waf:AWS WAF／リクエストの検査 | . | . | .
 x=client:攻撃者のプログラム | . | . | . | .
 [vpc 本番の VPC] a e d [private プライベートサブネット] a e d [sg ALB 用の SG] a [sg アプリ用の SG] e [sg DB 用の SG] d
 u>c 1; c>w 2 both; c>a 3; a>e 4; e>d; x>a 5 x''', steps=['お客様のリクエストは、近くのエッジロケーションの CloudFront に届きます。', 'CloudFront が、AWS WAF で検査します。攻撃のパターンと、上限を超えるリクエストを拒否します。', 'VPC オリジンで、非公開の ALB に転送します。ALB の SG は、CloudFront だけを許可します。', 'アプリの SG は ALB の SG だけを、DB の SG はアプリの SG だけを許可します。', '攻撃者が ALB の DNS 名を知っていても、インターネットからの経路がなく、接続できません。'], d='''し VPC オリジンを使う VPC には、インターネットゲートウェイが必要です。通信には使わず、ルートテーブルの変更も要りません。
し 別のアカウントの VPC オリジンは、AWS RAM で共有して使えます。
ほ セキュリティグループ（SG）はステートフルで、許可だけを書きます。ネットワーク ACL はステートレスで、拒否も書けます。
試 「1 つの IP アドレスを、サブネット全体ですぐに拒否する」→ ネットワーク ACL の、番号の小さい拒否ルールです。
注 VPC オリジンからの通信では、インバウンドのネットワーク ACL は評価されません。接続の制限は、ALB の SG で行います。'''),
 code=dict(title='SG のソースに、|前の層の SG|を指定する', sec='CloudFormation ・ Amazon VPC', cap='CloudFront・ALB・アプリ・DB の順にだけ通信を許可する、3 つのセキュリティグループの定義', lang='yaml', src='''AlbSg:
  Type: AWS::EC2::SecurityGroup
  Properties:
    GroupDescription: from CloudFront only
    VpcId: !Ref Vpc
    SecurityGroupIngress: [ { IpProtocol: tcp, FromPort: 443,
      ToPort: 443, SourcePrefixListId: !Ref CloudFrontList } ]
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
    VpcId: !Ref Vpc
    SecurityGroupIngress: [ { IpProtocol: tcp, FromPort: 5432,
      ToPort: 5432, SourceSecurityGroupId: !Ref AppSg } ]''', marks=[(7, 'CloudFrontList', 'CloudFront のマネージドプレフィックスリストの ID です。範囲は AWS が更新します。'), (14, 'AlbSg', 'IP アドレスでなく、ALB の SG を指定します。ALB の IP が変わっても、変更は不要です。'), (21, 'AppSg', 'アプリの EC2 だけが DB に接続できます。Auto Scaling で増えた EC2 も対象です。')], d='''し アウトバウンドのルールを書かない SG は、すべての送信を許可します。送信先は、ケース 3 で制限します。
し VPC オリジンを作ると、CloudFront 用の SG が VPC に作成されます。ソースには、この SG も指定できます。
ほ プレフィックスリストは、ほかの会社の CloudFront も許可します。自社に限定するには、CloudFront 用の SG を指定します。
注 マネージドプレフィックスリストは、SG のルール数の上限を、一覧の最大エントリ数だけ消費します。'''),
 table=dict(title='多層防御を、|層ごとのサービス|で設計する', cols=['層', 'サービス', '役割'], rows=[('エッジ', 'AWS Shield・AWS WAF', 'DDoS 攻撃と、攻撃のリクエストを拒否'), ('VPC の境界', 'AWS Network Firewall', '通信の中身と送信先のドメインを検査'), ('サブネット', 'ネットワーク ACL', '指定した IP アドレスを拒否'), ('インスタンス', 'セキュリティグループ', '許可したソース以外をすべて拒否'), ('検出と調査', 'GuardDuty・Config・Detective', '脅威と設定の違反を検出（通信は止めない）')], hi=3, d='''し Shield Standard は、追加料金なしで有効です。Shield Advanced は、専門チームの支援と、攻撃で増えた料金の保護を追加します。
ほ GuardDuty は脅威の検出、Config は設定の評価、Detective は検出の後の原因の調査に使います。
試 「どの層で止めるか」を問われます。SQL インジェクションは WAF、ポートの制限は SG、特定の IP の拒否はネットワーク ACL です。'''),
 quiz=[('CloudFront のオリジンが、インターネット向けの ALB である。WAF は CloudFront に適用した。ほかの会社の CloudFront を経由した接続も含めて、自社の WAF を通らないリクエストをなくしたい。運用の負担が最も少ない方法はどれか。', [('ALB をプライベートサブネットに移し、CloudFront の VPC オリジンで接続する', 'ALB にインターネットからの経路がなくなり、自社の CloudFront だけが接続できます。'), ('ALB の SG で、CloudFront のマネージドプレフィックスリストだけを許可する', 'ほかの会社の CloudFront も同じ IP の範囲を使うので、接続できてしまいます。'), ('CloudFront に、オリジンアクセスコントロール（OAC）を設定する', 'OAC の対象は、S3 や Lambda の関数 URL などです。ALB には設定できません。'), ('ALB にも、同じルールのウェブ ACL を関連付ける', '直接の接続は残ります。ルールを 2 か所で管理する負担も増えます。')], 'オリジンの ALB は、VPC オリジンで非公開にします。'), ('NLB の後ろの EC2 が、1 つの IP アドレスから攻撃を受けている。ルートテーブルを変更せずに、この IP アドレスからの通信を、サブネット全体ですぐに拒否したい。どうするか。', [('ネットワーク ACL に、番号の小さい拒否ルールを追加する', 'ネットワーク ACL は拒否を書けます。番号の小さい順に評価し、サブネット全体に適用されます。'), ('セキュリティグループに、この IP アドレスの拒否ルールを追加する', 'セキュリティグループには、許可のルールしか書けません。'), ('AWS WAF のウェブ ACL を、NLB に関連付ける', 'AWS WAF は、NLB には関連付けられません。ALB や CloudFront が対象です。'), ('AWS Network Firewall で、この IP アドレスを拒否する', '拒否はできますが、通信を通すためにルートテーブルの変更が必要です。')], '特定の IP アドレスの拒否は、ネットワーク ACL で行います。')]),

dict(skill='6.2.1 6.2.K1',
 t='|Firewall Manager|で、WAF を全アカウントに適用する',
 wrong='WAF の設定を各チームに依頼する',
 right='組織のポリシーで自動適用する',
 need='新しいアカウントや API にも、共通の WAF のルールを、作成した時点から適用したい',
 cmp='''
 t-=users:各チーム & . | f+=fwm:WAF ポリシー | a=alb:設定済みの 131
 . | . | n=apigw:取引先向けの API
 [cloud] f a n
 - t>a 手作業; t>n bad 未適用
 + f>a 共通のルール; f>n 自動で適用''',
 prob='WAF の設定手順を文書で配布したが、214 の公開エンドポイントのうち 83 に適用されず、取引先向けの API が攻撃を受けた',
 key='「全アカウントの ALB と API に、同じ WAF のルールを自動で適用する」→ AWS Firewall Manager の WAF ポリシー',
 kw=('全アカウントで、許可の範囲が広すぎる SG を監査したい', 'Firewall Manager の SG ポリシー', '監査だけでなく、違反したルールの自動修復も設定できる'),
 d='''場 会員の API は、多層防御になりました。基盤チームは、同じ設定の手順を、全チームに文書で配布します。
場 3 か月後に数えると、214 の公開エンドポイントのうち、WAF があるのは 131 でした。先週公開した、取引先向けの API にもありません。
し 前提は 3 つです。Organizations の全機能の有効化、Firewall Manager の管理者アカウントの指定、対象アカウントの AWS Config です。
ほ StackSets はウェブ ACL を配布できますが、後から作られた ALB には関連付けられません。
試 「アプリごとの独自のルールも残したい」→ 共通のルールを最初と最後に置き、チームのルールをその間で評価します。''',
 fig=dict(title='|Firewall Manager| で、新しい API を検出し WAF を適用する', g='''
 . | s=sns:Amazon SNS／非準拠の通知 | c=config:AWS Config／リソースの記録 | a=alb:Application Load Balancer／既存の API
 u=users:基盤チーム | f=fwm:AWS Firewall Manager／WAF ポリシー | w=waf:AWS WAF／ウェブ ACL | .
 . | h=securityhub:AWS Security Hub CSPM／非準拠の検出結果 | . | n=apigw:Amazon API Gateway／新しい API
 [acct 監査アカウント] s f h [acct 65 のアカウント] c w a n
 u>f 1; c>f 2; f>w 3; w>a 4; w>n; f>h 5; f>s; s>u''', steps=['基盤チームが、監査アカウントでポリシーを作成します。最初の 2 週間はカウントモードにします。', 'AWS Config が、対象の OU の ALB と API Gateway を記録し、新しいリソースも検出します。', 'Firewall Manager が、各アカウントにウェブ ACL を作成し、共通のルールを設定します。', 'ウェブ ACL を、既存の ALB と新しい API に関連付けます。外されても、もう一度関連付けます。', '自動で直せないリソースは、非準拠として Security Hub CSPM に送信し、SNS で通知します。'], d='''し ポリシーはリージョンごとに作成します。CloudFront のポリシーは、グローバル（バージニア北部）で作成します。
し 既存のウェブ ACL を残す設定（RETROFIT_EXISTING）では、共通のルールを、チームのウェブ ACL の最初と最後に追加します。
ほ Config ルールの `alb-waf-enabled` は、WAF のない ALB を見つけるだけです。関連付けは行いません。
試 「監査アカウントで管理したい」→ 管理アカウントから、監査アカウントを Firewall Manager の管理者に指定します。
注 対象外のリソースにも関連付いたウェブ ACL には、共通のルールを追加できません。非準拠として報告されます。'''),
 code=dict(title='OU の ALB と API に、|WAF のルール|を自動で適用する', sec='CloudFormation ・ AWS Firewall Manager', cap='既存のウェブ ACL に共通のルールを追加し、WAF のないリソースを自動で修復するポリシー', lang='yaml', src='''WebBaseline:
  Type: AWS::FMS::Policy
  Properties:
    PolicyName: web-baseline
    ResourceType: ResourceTypeList
    ResourceTypeList: [ AWS::ElasticLoadBalancingV2::LoadBalancer,
      AWS::ApiGateway::Stage ]
    RemediationEnabled: true
    IncludeMap: { ORGUNIT: [ ou-prod-0a1b2c3d ] }
    ExcludeResourceTags: true
    ResourceTags: [ { Key: waf-exception, Value: approved } ]
    SecurityServicePolicyData:
      Type: WAFV2
      ManagedServiceData: >-
        {"type":"WAFV2","webACLSource":"RETROFIT_EXISTING",
        "defaultAction":{"type":"ALLOW"},"optimizeUnassociatedWebACL":true,
        "overrideCustomerWebACLAssociation":false,
        "preProcessRuleGroups":[{"ruleGroupType":"ManagedRuleGroup",
        "managedRuleGroupIdentifier":{"vendorName":"AWS",
        "managedRuleGroupName":"AWSManagedRulesCommonRuleSet"},
        "overrideAction":{"type":"NONE"}}],"postProcessRuleGroups":[]}''', marks=[(8, 'true', 'WAF のないリソースに、自動で適用します。false にすると、非準拠を報告するだけです。'), (10, 'ExcludeResourceTags', '次の行のタグが付いたリソースを、対象から除外します。タグを付ける権限も限定します。'), (15, 'RETROFIT_EXISTING', 'チームのウェブ ACL を置き換えず、共通のルールを追加します。')], d='''し `overrideAction` を `COUNT` にすると、一致したリクエストを拒否せず、件数だけを記録します。誤検知がなければ `NONE` に戻します。
し `IncludeMap` に OU を指定すると、下位の OU と、後から追加したアカウントも対象になります。
ほ `ExcludeMap` は、指定した OU だけを除外します。両方を指定すると、`IncludeMap` だけが使われます。
注 `ManagedServiceData` は 1 行の JSON 文字列です。YAML では、改行を空白に変える `>-` で書きます。'''),
 table=dict(title='組織への自動適用を、|コントロールの種類|で選ぶ', cols=['適用するコントロール', '使うサービス', '新しいアカウントへの適用'], rows=[('WAF・SG・Network Firewall', 'Firewall Manager', '対象の OU に入ると自動'), ('GuardDuty・Security Hub CSPM', '委任管理者か、組織のポリシー', '組織に参加すると自動'), ('アカウントの標準の設定', 'AWS Control Tower', 'OU への登録で自動'), ('IAM ロールなどの共通リソース', 'CloudFormation StackSets', 'OU への自動デプロイ'), ('サーバーの設定とパッチ', 'AWS Systems Manager', '組織のパッチポリシーで自動')], hi=0, d='''し Control Tower は、予防（SCP）・検出（Config ルール）・プロアクティブ（CloudFormation Hooks）の 3 種類のコントロールを適用します。
ほ SCP は、許可しない API の呼び出しを拒否します。リソースに WAF を適用する機能はありません。
試 「リージョンが増えても、同じ設定を適用する」→ Firewall Manager のポリシーや StackSets の対象リージョンに追加します。'''),
 quiz=[('AWS Organizations の全アカウントの ALB に、同じ AWS WAF のルールを適用したい。新しい ALB にも自動で適用し、ウェブ ACL が外されたら元に戻す。運用の負担が最も少ない方法はどれか。', [('Firewall Manager で WAF ポリシーを作成し、自動修復を有効にする', '既存の ALB にも新しい ALB にも適用します。外されたウェブ ACL は、もう一度関連付けます。'), ('CloudFormation StackSets で、同じウェブ ACL を全アカウントに作成する', 'ウェブ ACL は作成できますが、新しい ALB への関連付けは自動になりません。'), ('Config の組織のルール alb-waf-enabled で、WAF のない ALB を検出する', '検出だけのルールです。修復の処理を、別に作成して管理する必要があります。'), ('SCP で、ウェブ ACL のない ALB の作成を拒否する', 'ALB の作成時には、WAF の有無を条件にできません。関連付けは作成の後に行います。')], '組織全体への WAF の適用は、Firewall Manager で自動化します。'), ('Firewall Manager で、組織全体を対象に WAF ポリシーを作成した。3 つのアカウントでは、ALB が準拠にも非準拠にも表示されない。原因はどれか。', [('そのアカウントで、AWS Config が有効になっていない', 'Firewall Manager は、Config の記録でリソースを見つけます。記録がなければ表示されません。'), ('ポリシーの自動修復を、有効にしていない', '自動修復が無効でも、WAF のない ALB は非準拠として表示されます。'), ('ALB に、チームが作成したウェブ ACL が関連付いている', 'ウェブ ACL があっても、ALB は準拠か非準拠として表示されます。'), ('そのアカウントで、Security Hub CSPM が有効になっていない', '検出結果の送信先です。リソースの検出には使いません。')], 'Firewall Manager の対象のアカウントとリージョンでは、Config を有効にします。')]),

dict(skill='6.2.K1 6.2.2',
 t='|Network Firewall|で、外部への通信先を限定する',
 wrong='受信の通信だけを制限する',
 right='許可したドメインだけに送信する',
 need='侵入されても、データや認証情報を外部に送信できないように、送信先を限定したい',
 cmp='''
 b=codebuild:通販のビルド | f+=nfw:38 のドメイン | n=nat:外部への接続 | p=server:正規の送信先
 . | . | . | x=server:攻撃者のサーバー
 [cloud] b n f
 - b>n; n>p; n>x bad
 + b>f; f>n; n>p; f>x x''',
 prob='依存パッケージに混入した悪意のあるコードが、ビルドの環境変数を外部に送信していた。送信先の制限がなく、19 日間気付かなかった',
 key='「許可したドメインだけに、外部への HTTPS を許可する」→ Network Firewall で、TLS の SNI を許可リストと照合',
 kw=('悪意のあるドメインの名前解決を、経路を変更せずに拒否したい', 'Route 53 Resolver DNS Firewall', 'DNS トンネリングの検出も設定できる'),
 d='''場 公開エンドポイントのすべてに、WAF を適用しました。次の問題は、外部に送信する通信で起きます。
場 CodeArtifact で取得した正規のパッケージに、悪意のあるコードが混入していました。ビルドの環境変数が、外部のサーバーに送信されます。
し Network Firewall は、TLS を復号しなくても、SNI のドメイン名で判断できます。送信先は 9,100 から 38 に減りました。
ほ セキュリティグループのアウトバウンドに指定できるのは、IP アドレス・プレフィックスリスト・SG です。ドメイン名は指定できません。
試 「HTTPS の中身まで検査する」→ Network Firewall の TLS インスペクションです。クライアントに CA 証明書の配布が必要です。
注 CodeBuild が Secrets Manager から取得した値も、実行中は環境変数です。ビルドの中の悪意のあるコードから読み取れます。''',
 fig=dict(title='|DNS Firewall と Network Firewall| で送信先を制限する', g='''
 b=codebuild:AWS CodeBuild／通販のビルド | d=r53:Route 53 Resolver DNS Firewall／悪意のあるドメインを拒否 | . | . | .
 t=tgw:AWS Transit Gateway／外部への経路 | f=nfw:AWS Network Firewall／38 のドメインを許可 | n=nat:NAT ゲートウェイ／インターネットへ | . | p=server:許可した送信先
 . | l=cloudwatch:Amazon CloudWatch Logs／拒否した通信 | m=cloudwatch:CloudWatch アラーム／拒否の件数 | s=sns:Amazon SNS／通知 | u=users:基盤チーム
 [cloud] b d t f n l m s [acct ツールアカウント] b d [acct ネットワークアカウント] t f n l m s [vpc 検査用の VPC] f n
 b>d 1; b>t 2; t>f 3; f>n 4; n>p; f>l 5; l>m; m>s 6; s>u''', steps=['ビルドの DNS クエリを、DNS Firewall が検査し、悪意のあるドメインの名前解決を拒否します。', '外部への通信は、Transit Gateway で、ネットワークアカウントに集約します。', 'Network Firewall が、TLS の SNI を、許可リストの 38 のドメインと照合します。', '一致した通信だけを、NAT ゲートウェイからインターネットに送信します。', '拒否した通信を、アラートログとして CloudWatch Logs に保存します。', '拒否の件数がしきい値を超えると、アラームが SNS で通知します。通知まで 2 分です。'], d='''し アラートログの件数は、メトリクスフィルターでメトリクスに変換します。アラームは、そのメトリクスを監視します。
し S3 と CodeArtifact には VPC エンドポイントで接続し、インターネットを経由しません。
ほ 2026-11 から、Network Firewall は明示的プロキシとしても使えます。ルートテーブルの変更は不要で、アプリにプロキシを設定します。
試 「IP アドレスを直接指定した通信も拒否する」→ DNS Firewall では拒否できません。Network Firewall を使います。
注 AWS のドメインを広く許可すると、攻撃者の S3 バケットにも送信できます。エンドポイントポリシーで、自社の組織に限定します。'''),
 code=dict(title='|許可リストのドメイン|だけに、TLS の通信を許可する', sec='Suricata ・ Network Firewall', cap='2 つの送信先だけを許可し、ほかの通信をログに記録して拒否する、ステートフルルール', lang='text', src='''# 決済会社の API（サブドメインを含む）
pass tls $HOME_NET any -> $EXTERNAL_NET 443 (
  tls.sni; dotprefix; content:".payments.example.jp"; endswith;
  flow:to_server, established; sid:100001; rev:1;)

# GitHub の API は、ビルドのサブネットだけに許可
pass tls $BUILD_NET any -> $EXTERNAL_NET 443 (
  tls.sni; content:"api.github.com"; startswith; endswith;
  flow:to_server, established; sid:100002; rev:1;)

# 許可リストにない TLS は、ログに記録して拒否
drop tls $HOME_NET any -> $EXTERNAL_NET any (
  msg:"denied TLS SNI"; tls.sni; pcre:"/.*/";
  flow:to_server, established; sid:100900; rev:1;)

# 443 以外の TCP も拒否（ハンドシェイクは除く）
drop tcp $HOME_NET any -> $EXTERNAL_NET !443 (
  msg:"denied non-443"; flow:to_server, established;
  sid:100901; rev:1;)''', marks=[(3, 'dotprefix', '末尾が一致するドメインだけです。evil-payments.example.jp は許可しません。'), (7, 'BUILD_NET', 'ビルドのサブネットの CIDR です。ほかのサブネットからは、GitHub に接続できません。'), (12, 'drop', '拒否した通信を、アラートログに記録します。アラームの件数に使います。')], d='''し ルールグループの評価の順序は「厳密な順序」にします。上のルールから順に評価し、`pass` に一致した通信を許可します。
し 実際のルールは、1 つを 1 行で書きます。ここでは、読みやすいように改行しています。
ほ ドメインだけで判断するなら、ドメインリストのルールグループで足ります。Suricata の構文を書かずに設定できます。
注 `$BUILD_NET` は、ルールグループの変数（IP セット）として定義します。定義がないと、ルールを作成できません。'''),
 table=dict(title='外部への通信の制限を、|検査する情報|で選ぶ', cols=['検査する情報', '使うサービス', '注意'], rows=[('DNS クエリのドメイン', 'Route 53 Resolver DNS Firewall', 'IP アドレスを直接使う通信は対象外'), ('TLS の SNI・HTTP の Host', 'Network Firewall', '通信を通すルートテーブルが必要'), ('プロキシに送る接続先', 'Network Firewall のプロキシ', 'アプリにプロキシの設定が必要'), ('送信先の IP とポート', 'セキュリティグループ', 'ドメイン名は指定できない'), ('S3 のバケットの所有者', 'VPC エンドポイントポリシー', '組織の ID を条件に指定')], hi=1, d='''し DNS Firewall の動作は、許可・拒否・アラートの 3 つです。最初はアラートで件数を確認し、その後に拒否へ変更します。
し DNS Firewall は、AWS が更新するマネージドドメインリストも使えます。
ほ GuardDuty は、悪意のあるドメインへの DNS クエリを検出しますが、通信は止めません。
試 「全アカウントの VPC に適用する」→ Firewall Manager は、DNS Firewall と Network Firewall のポリシーも管理できます。'''),
 quiz=[('VPC のアプリから外部への HTTPS を、20 のドメインだけに許可したい。送信先の IP アドレスは頻繁に変わる。IP アドレスを直接指定した通信も拒否し、拒否の記録を残す。どうするか。', [('Network Firewall で、SNI を許可リストのドメインと照合し、アラートログを有効にする', '接続のたびに SNI を確認します。リストにない通信を拒否し、記録も残します。'), ('DNS Firewall で、20 のドメイン以外の DNS クエリを拒否する', '名前解決をせずに、IP アドレスを直接指定した通信は拒否できません。'), ('SG のアウトバウンドで、20 のドメインの IP アドレスだけを許可する', 'IP アドレスが変わるたびに更新が必要です。拒否の記録も残りません。'), ('NAT ゲートウェイを使い、VPC フローログで送信先を監視する', '記録するだけで、許可していない通信を拒否できません。')], '送信先のドメインの制限は、Network Firewall の SNI のルールで行います。'), ('GuardDuty が、VPC の EC2 から、マルウェアの既知のドメインへの DNS クエリを検出した。ルートテーブルを変更せずに、今後の名前解決を拒否したい。どうするか。', [('DNS Firewall のマネージドドメインリストを拒否に設定し、VPC に関連付ける', '経路を変更せずに、VPC の DNS クエリを拒否できます。'), ('Network Firewall のドメインリストで、このドメインを拒否する', '通信を Network Firewall に通すために、ルートテーブルの変更が必要です。'), ('Route 53 VPC Resolver のクエリログを有効にする', '問い合わせたドメインを記録する機能です。名前解決は拒否しません。'), ('AWS WAF のマネージドルールを、EC2 に適用する', 'AWS WAF は、ALB などが受信する HTTP のリクエストを検査します。EC2 には適用できません。')], '名前解決の段階での拒否は、DNS Firewall で行います。')]),

dict(skill='6.2.K2 6.2.4',
 t='|ACM と AWS Private CA|で、証明書を自動更新する',
 wrong='証明書の期限を一覧表で管理する',
 right='ACM で発行し、自動で更新する',
 need='有効期間が短くなる証明書を、人の作業なしで更新し、期限切れをなくしたい',
 cmp='''
 p=users:取引先 | b=alb:取引先向けのサイト | .
 u-=users:各チーム／390 枚の一覧表 | a+=acm:公開証明書 | r+=r53:検証の CNAME
 [cloud] b a r
 - p>b bad 期限切れ; u>b 手作業で更新
 + p>b; a>b 自動更新; r>a''',
 prob='390 枚の証明書を一覧表で管理し、期限切れが年 4 回起きていた。有効期間の上限が 200 日に短縮され、更新の作業も増えた',
 key='「ALB や CloudFront の証明書を、自動で更新する」→ ACM の公開証明書を、DNS 検証で発行',
 kw=('社内のサービス間で、相互 TLS を使いたい', 'AWS Private CA の証明書', '社内だけで信頼する証明書を発行し、ドメイン名も公開されない'),
 d='''場 外部への通信は、38 のドメインに限定しました。ところが朝 9 時に、取引先の接続がすべて失敗します。
場 原因は、取引先向けのサイト の証明書の期限切れでした。一覧表には期限を書いていましたが、更新を忘れていました。
し 公開証明書の有効期間の上限は、2026 年 3 月から 200 日です。2027 年 3 月に 100 日、2029 年 3 月に 47 日になります。
し ACM の公開証明書は 198 日有効で、期限の 45 日前から自動で更新します。
ほ ACM にインポートした証明書は、自動では更新されません。期限の前に、もう一度インポートします。
注 ACM のメール検証は、2027 年 9 月 30 日に更新が終わります。DNS 検証に移行します。''',
 fig=dict(title='証明書の|使用場所|ごとに、自動更新の方法を選ぶ', g='''
 r=r53:Amazon Route 53／検証の CNAME | a=acm:AWS Certificate Manager／公開証明書 | b=alb:Application Load Balancer／取引先向けのサイト | p=users:取引先
 . | m=cloudwatch:CloudWatch アラーム／残日数 30 日未満 | n=sns:Amazon SNS／通知 | u=users:基盤チーム
 . | e=acm:ACM の ACME エンドポイント／事前承認のドメイン | . | s=server:店舗のサーバー
 . | c=acm:AWS Private CA／社内用の証明書 | k=eks:Amazon EKS／検索と推薦 | .
 [cloud] r a b m n e c k [dc 店舗] s
 r>a 1; a>b 2; p>b; s>e 3 both; c>k 4; a>m; m>n 5; n>u''', steps=['ACM が、Route 53 の CNAME で、ドメインの所有を確認します。この CNAME は削除しません。', '証明書を ALB に関連付けます。更新した証明書も、ACM が自動で適用します。', '店舗のサーバーの certbot が、ACME エンドポイントから証明書を取得し、期限の前に更新します。', 'EKS のサービス間の相互 TLS には、AWS Private CA が発行した証明書を使います。', '残日数が 30 日を下回ると、CloudWatch アラームが SNS で基盤チームに通知します。'], d='''し ACME エンドポイントでは、管理者がドメインを DNS で 1 回だけ検証します。サブドメインやワイルドカードを許可するかも選べます。
し クライアントの登録には、期限付きの認証情報（EAB）を使います。Secrets Manager に保存し、サーバーごとに分けます。
ほ ACM のエクスポート可能な公開証明書も、EC2 やオンプレミスで使えます。更新後の配布は、自社で自動化します。
試 「CloudFront のコンソールに、証明書が表示されない」→ 証明書を、バージニア北部の ACM で発行します。
注 自動更新が失敗しても、期限までは接続できます。残日数のアラームがないと、期限切れまで気付きません。'''),
 code=dict(title='|ALB と店舗のサーバー|の証明書を、自動で更新する', sec='シェル ・ ACM と certbot', cap='DNS 検証の証明書のリクエスト、ACME での取得、残日数のアラームを設定するコマンド', lang='bash', src='''# 1. ALB 用：DNS 検証の公開証明書をリクエスト
aws acm request-certificate --domain-name partner.example.jp \\
  --validation-method DNS --key-algorithm EC_prime256v1

# 2. 店舗のサーバー用：ACM の ACME エンドポイントから取得
certbot certonly --standalone -n --agree-tos --email "$MAIL" \\
  --server "$ACM_ACME_URL" \\
  --eab-kid "$EAB_KID" --eab-hmac-key "$EAB_KEY" \\
  -d store-api.example.jp \\
  --deploy-hook "systemctl reload nginx"

# 3. 残日数が 30 日を下回ったら通知
aws cloudwatch put-metric-alarm --alarm-name cert-partner \\
  --namespace AWS/CertificateManager \\
  --metric-name DaysToExpiry --statistic Minimum \\
  --dimensions Name=CertificateArn,Value="$CERT_ARN" \\
  --period 86400 --evaluation-periods 1 --threshold 30 \\
  --comparison-operator LessThanThreshold \\
  --alarm-actions "$TOPIC_ARN"''', marks=[(3, 'DNS', '検証の CNAME を残しておくと、更新のときの検証も自動で完了します。'), (10, 'deploy-hook', '更新の後に Nginx を再読み込みします。忘れると、古い証明書のまま期限が切れます。'), (17, '30', '自動更新は、期限の 45 日前に始まります。30 日を下回ったら、更新に失敗しています。')], d='''し `certbot` を入れると、更新の確認が定期的に実行されます。2 回目からは、EAB を指定する必要はありません。
し ACM は、期限の 45 日前から、EventBridge に期限のイベントを 1 日 1 件送信します。日数は変更できます。
ほ アラームは証明書ごとに作成します。すべての証明書を通知するなら、EventBridge ルールが向きます。
注 `--eab-hmac-key` の値は、コマンドの履歴に残ります。Secrets Manager から取得し、環境変数で渡します。'''),
 table=dict(title='証明書の発行元を、|使用場所|で選ぶ', cols=['使用場所', '選ぶ証明書', '更新の方法'], rows=[('ALB・CloudFront・API Gateway', 'ACM の公開証明書（DNS 検証）', 'ACM が自動で更新'), ('EC2・オンプレミスの Web サーバー', 'ACM の ACME エンドポイント', 'ACME クライアントが自動で更新'), ('社内のサービス間の相互 TLS', 'AWS Private CA', 'cert-manager などで自動更新'), ('外部の認証局の証明書が必要', 'ACM にインポート', '手動で再インポート。期限を監視'), ('IoT デバイス', 'AWS IoT Core の証明書', 'デバイスごとに発行し、交換')], hi=0, d='''し ACM の公開証明書は、AWS のサービスに関連付けて使う場合、無料です。エクスポートと ACME の発行は有料です。
し Private CA の有効期間が短い証明書のモードでは、最長 7 日の証明書だけを発行します。失効の管理を減らせます。
ほ CloudHSM は、証明書のプライベートキーを、専有の HSM に保存する要件で使います。
試 「EC2 の Nginx で TLS を終端する」→ DNS 検証の証明書を関連付ける方法は使えません。ACME かエクスポートを選びます。'''),
 quiz=[('ALB に、外部の認証局が発行した証明書を、ACM にインポートして使っている。更新を忘れ、期限が切れた。今後は、人の作業なしで更新したい。どうするか。', [('ACM で DNS 検証の公開証明書を発行して ALB に関連付け、検証の CNAME を残す', 'ACM が期限の前に自動で更新し、ALB の証明書も入れ替えます。'), ('インポートした証明書を、ACM のマネージド更新の対象に設定する', 'インポートした証明書は、マネージド更新の対象にできません。'), ('Config ルール acm-certificate-expiration-check で、期限を通知する', '期限に気付けますが、更新は人の作業のままです。'), ('ACM で、メール検証の公開証明書を発行する', '更新のたびに、メールの承認が必要です。メール検証は 2027 年に終了します。')], '自動更新の条件は、ACM が発行した DNS 検証の証明書です。'), ('Amazon EKS の 60 のサービス間で、相互 TLS を使いたい。サービスは社内だけに公開する。社内のドメイン名を外部に公開せず、短い有効期間の証明書を自動で更新する。どうするか。', [('AWS Private CA で認証局を作成し、cert-manager で証明書を発行・更新する', '社内だけで信頼する証明書を発行し、Pod の証明書を自動で更新します。'), ('ACM の公開証明書をエクスポートし、各 Pod に配布する', 'ドメイン名が、公開の証明書の透明性ログに記録されます。'), ('自己署名証明書を Secrets Manager に保存し、各 Pod で取得する', '証明書ごとに信頼の設定が必要です。発行と更新の仕組みも自作になります。'), ('ALB の相互 TLS を有効にし、クライアント証明書を検証する', 'ALB とクライアントの間の機能です。Pod 間の通信には使いません。')], '社内の相互 TLS には、AWS Private CA の証明書を使います。')]),

dict(skill='6.2.3 6.2.K3',
 t='|Amazon Macie|で、S3 の機密データを検出する',
 wrong='機密データの有無を聞き取りで調べる',
 right='Macie で毎日検出し、隔離する',
 need='増え続けるファイルから、個人情報を含むオブジェクトを見つけ、すぐに隔離したい',
 cmp='''
 o-=users:各チーム | m+=macie:毎日の自動検出 | b=s3:4,800 のバケット
 . | e+=eventbridge:検出結果のルール | l+=lambda:隔離の処理
 [cloud] m b l e
 - o>b bad 「個人情報なし」と回答
 + m>b 検査; m>e; e>l; l>b 隔離''',
 prob='年 1 回の聞き取りで「個人情報なし」と回答したログのバケットに、会員の運転免許証の番号が 16 万件保存されていた',
 key='「S3 の個人情報を、継続して自動で検出する」→ Amazon Macie の自動機密データ検出と、EventBridge の通知',
 kw=('社内の会員番号の形式も、機密データとして検出したい', 'Macie のカスタムデータ識別子', '正規表現と、近くにあるキーワードで定義する'),
 d='''場 証明書の期限切れは、0 回になりました。通信の保護の次は、保存しているデータです。
場 4,800 のバケットのうち、「ログだけです」と回答したバケットを調べます。問い合わせの添付ファイルに、運転免許証の番号がありました。
し 自動機密データ検出は、バケットごとに代表のオブジェクトを毎日選んで検査します。全オブジェクトの検査より、料金を抑えられます。
ほ GuardDuty は脅威を、Inspector は脆弱性を検出します。S3 のオブジェクトの中の個人情報は、Macie で検出します。
試 「特定のバケットの全オブジェクトを、1 回だけ検査する」→ Macie の機密データ検出ジョブです。''',
 fig=dict(title='|Macie と Lambda| で、免許証の番号を検出して隔離する', g='''
 b=s3:Amazon S3／4,800 のバケット | m=macie:Amazon Macie／自動機密データ検出 | e=eventbridge:EventBridge ルール／重大度 High | .
 r=role:IAM ロール／隔離用 | . | l=lambda:AWS Lambda／隔離の処理 | .
 . | q=s3:Amazon S3／隔離用のバケット | n=sns:Amazon SNS／通知 | u=users:バケットの所有者
 [cloud] b m e r l q n [acct 65 のアカウント] b r [acct 監査アカウント] m e l q n
 m>b 1; m>e 2; e>l 3; l>r 4; r>b; l>q 5; l>n 6; n>u''', steps=['Macie が、65 アカウントのバケットから代表のオブジェクトを毎日選び、中身を検査します。', '運転免許証の番号を見つけると、検出結果を EventBridge に送信します。', 'EventBridge ルールが、重大度が High の検出結果だけを選び、Lambda 関数を実行します。', '関数が、対象アカウントのロールを引き受け、オブジェクトに pii=high のタグを付けます。', '隔離用のバケットにコピーし、元のオブジェクトを削除します。検出から 6 分で完了します。', 'SNS で所有者に通知します。所有者は、ログに免許証の番号を出力しないように修正します。'], d='''し Macie のマネージドデータ識別子は、日本の運転免許証の番号に未対応です。12 桁の正規表現と「免許証番号」などのキーワードで定義します。
し カスタムデータ識別子の重大度は、既定で Medium です。件数のしきい値を設定し、High にします。
ほ 業務で個人情報を保存するバケットは、抑制ルールで除外します。抑制した検出結果は、EventBridge に送信されません。
試 「タグの付いたオブジェクトを読ませない」→ バケットポリシーの条件 `s3:ExistingObjectTag` で、GetObject を拒否します。
注 カスタマーマネージドキーで暗号化したオブジェクトの検査には、キーポリシーで Macie のロールに復号を許可します。'''),
 code=dict(title='Macie の検出結果を受けて、|オブジェクトを隔離|する', sec='Python ・ AWS Lambda', cap='対象アカウントのロールで、タグ付け・コピー・削除を行う Lambda 関数', lang='python', src='''import boto3, os

def handler(event, context):
    d = event["detail"]
    if d["category"] != "CLASSIFICATION":
        return
    c = boto3.client("sts").assume_role(
        RoleArn=f"arn:aws:iam::{d['accountId']}:role/macie-quarantine",
        RoleSessionName="quarantine")["Credentials"]
    s3 = boto3.client("s3", aws_access_key_id=c["AccessKeyId"],
        aws_secret_access_key=c["SecretAccessKey"],
        aws_session_token=c["SessionToken"])
    hit = d["resourcesAffected"]
    b, k = hit["s3Bucket"]["name"], hit["s3Object"]["key"]
    tags = s3.get_object_tagging(Bucket=b, Key=k)["TagSet"]
    tags = [t for t in tags if t["Key"] != "pii"]
    s3.put_object_tagging(Bucket=b, Key=k, Tagging={
        "TagSet": tags + [{"Key": "pii", "Value": "high"}]})
    s3.copy_object(Bucket=os.environ["QUARANTINE"],
        Key=f"{b}/{k}", CopySource={"Bucket": b, "Key": k})
    s3.delete_object(Bucket=b, Key=k)''', marks=[(5, 'CLASSIFICATION', '機密データの検出結果です。バケットの公開などの検出結果は、別の処理で扱います。'), (17, 'put_object_tagging', '先にタグを付けます。コピーの間も、バケットポリシーが読み取りを拒否します。'), (21, 'delete_object', 'バージョニングが有効なら、以前のバージョンが残ります。誤検知なら復元できます。')], d='''し `put_object_tagging` は、既存のタグをすべて置き換えます。15・16 行目で既存のタグを読み、残しています。
し `copy_object` で一度にコピーできるのは 5 GB までです。大きいオブジェクトには、マルチパートコピーを使います。
し EventBridge は、同じイベントを 2 回送信することがあります。オブジェクトがなければ、処理を終えるようにします。
注 読み取りを拒否するバケットポリシーでは、隔離用のロールを例外にします。例外がないと、コピーも失敗します。'''),
 table=dict(title='検出のサービスを、|検出する内容|で選ぶ', cols=['サービス', '調べる対象', '検出する内容'], rows=[('Amazon Macie', 'S3 のオブジェクトとバケット', '機密データ・公開のバケット'), ('Amazon GuardDuty', 'ログ・実行中の動作・マルウェア', '侵入や不正な操作'), ('Amazon Inspector', 'EC2・ECR・Lambda・コード', 'ソフトウェアの脆弱性'), ('IAM Access Analyzer', 'リソースベースのポリシー', '外部からアクセスできるリソース'), ('CloudWatch Logs のデータ保護', 'ログイベント', 'ログの中の機密データ（マスク可）')], hi=0, d='''し Macie は、組織の委任管理者から、全アカウントで有効にできます。設定と検出結果は、リージョンごとです。
し Macie が結果を保持するのは 90 日間です。長く保存するには、検出の結果を S3 バケットに出力します。
ほ S3 に公開のバケットがあるかだけを調べるなら、Config ルールか IAM Access Analyzer でも足ります。
試 「RDS の中の個人情報を検出する」→ Macie の対象は S3 だけです。スナップショットを S3 にエクスポートして検査します。'''),
 quiz=[('65 のアカウントの S3 バケットに、個人情報やクレジットカード番号が保存されていないかを、継続して調べたい。料金を抑え、見つけたら自動で隔離する。どうするか。', [('Macie を組織で有効にし、自動機密データ検出の結果を EventBridge で Lambda に送信する', '代表のオブジェクトを毎日検査するので料金を抑えられ、検出の直後に隔離できます。'), ('Macie の検出ジョブで、全バケットの全オブジェクトを毎日検査する', '検出はできますが、同じオブジェクトも毎日検査するため、料金が大きくなります。'), ('GuardDuty の S3 Protection を全アカウントで有効にする', '不審な操作を検出する機能です。オブジェクトの中の個人情報は検査しません。'), ('S3 Inventory の一覧を、Athena で毎日検索する', '名前・サイズ・暗号化の状態などの一覧です。オブジェクトの中身は含みません。')], '継続的な検出は、Macie の自動機密データ検出で行います。'), ('Macie の自動機密データ検出を有効にした。クレジットカード番号は検出されるが、同じファイルにある日本の運転免許証の番号は検出されない。どうするか。', [('正規表現とキーワードで、カスタムデータ識別子を作成する', '日本の運転免許証は、マネージドデータ識別子の対象外です。自社で形式を定義します。'), ('マネージドデータ識別子を、すべて有効にする', '運転免許証の識別子は、国ごとに用意されています。日本は含まれません。'), ('許可リストに、運転免許証の番号の正規表現を追加する', '許可リストは、一致した文字列を検出結果から除外する設定です。'), ('機密データ検出ジョブで、全オブジェクトを検査する', '検査の範囲は広がりますが、識別子がないので検出できません。')], 'マネージドデータ識別子にない形式は、カスタムデータ識別子で定義します。')]),

dict(skill='6.2.K3 6.2.1',
 t='|Step Functions| で、本番データをマスキングして開発に渡す',
 wrong='本番の DB のコピーをそのまま渡す',
 right='加工用アカウントでマスキングして渡す',
 need='本番に近いデータで開発のテストを行い、個人情報は開発のアカウントに渡さないようにしたい',
 cmp='''
 d=rds:会員の DB | m+=sfn:毎週のマスキング | v=rds:開発の DB
 . | . | u=users:開発者 240 人
 [cloud] d m v [acct 本番アカウント] d [acct 加工用アカウント] m [acct 開発アカウント] v
 - d>v bad 73 個のコピー; u>v bad 個人情報を閲覧
 + d>m; m>v; u>v''',
 prob='テストのために、本番の DB のコピーを 73 個作成していた。開発者 240 人が、会員 420 万人の氏名と電話番号を閲覧できた',
 key='「個人情報を除いた本番のデータを、開発に渡す」→ 隔離したアカウントで復元・マスキング・検査し、結果だけを共有',
 kw=('暗号化した RDS のスナップショットを、別のアカウントに共有したい', 'カスタマーマネージドキーで暗号化する', '相手のアカウントに、キーポリシーでキーの使用も許可する'),
 d='''場 S3 の個人情報は、Macie で検出できるようになりました。しかし、DB のデータは Macie の対象外です。
場 開発のアカウントを調べると、本番の DB のコピーが 73 個ありました。「本番のデータでないと、不具合を再現できない」という理由です。
し マスキングは、開発者がアクセスできない加工用アカウントで行います。元の値は、開発のアカウントに一度も入りません。
ほ 閲覧する列と行だけを制限するなら、データレイクでは Lake Formation のデータフィルターを使います。
試 「開発のアカウントで復元した後にマスキングする」選択肢は誤りです。短い時間でも、個人情報が開発のアカウントに入ります。
注 73 個のコピーは、マスキング済みの DB に切り替えた後に、スナップショットも含めて削除します。''',
 fig=dict(title='|Step Functions| で、復元・マスキング・検査を毎週実行する', g='''
 . | t=eventbridge:EventBridge Scheduler／毎週開始 | f=sfn:AWS Step Functions／加工のワークフロー | .
 p=rds:Amazon RDS／会員の DB | r=rds:Amazon RDS／復元した DB | c=ecs:Amazon ECS／マスキングの SQL | e=eventbridge:EventBridge Scheduler／14 日後に削除
 . | s=rds:Amazon RDS／マスキング後のスナップショット | . | v=rds:Amazon RDS／開発の DB
 [acct 本番アカウント] p [acct 加工用アカウント] t f r c s [acct 開発アカウント] e v
 t>f 1; p>r 2; f>c 3; c>r; r>s 4; s>v 5; e>v 6''', steps=['EventBridge Scheduler が、毎週、加工用アカウントの Step Functions を開始します。', 'Step Functions が、共有された会員の DB のスナップショットを、外部に接続できない VPC に復元します。', 'Step Functions が ECS のタスクを実行し、氏名・電話番号・住所を別の値に置き換えます。', 'Step Functions が、マスキングの漏れが 0 件と確認した後に、スナップショットを作成します。', '開発アカウントが、自分の KMS キーでスナップショットをコピーし、DB を復元します。', '14 日後に、EventBridge Scheduler が開発の DB を削除します。'], d='''し マスキングの漏れが 1 件でもあれば、Step Functions の実行を失敗にし、スナップショットを共有しません。
し 共有できるのは手動スナップショットです。自動スナップショットは、手動スナップショットにコピーしてから共有します。
ほ AWS DMS のデータマスキングは、移行や複製の途中で、列の値を置き換えます。継続して複製する場合に向きます。
試 「本番のアカウントから、直接共有できないようにする」→ SCP で、加工用のロール以外の `rds:ModifyDBSnapshotAttribute` を拒否します。
注 EventBridge Scheduler の削除は、復元のときに 1 回だけのスケジュールとして作成します。最終スナップショットは作成しません。'''),
 code=dict(title='表の関連を保って、|個人情報をマスキング|する', sec='SQL ・ RDS for PostgreSQL', cap='同じ会員は同じ値に置き換え、最後にマスキングの漏れを数える SQL', lang='sql', src='''-- HMAC のキー（:k）は、Secrets Manager から取得する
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
UPDATE inquiries SET body = '（削除済み）';
COMMIT;
VACUUM FULL members;
VACUUM FULL inquiries;

-- マスキングの漏れを数える（0 件でなければ失敗にする）
SELECT count(*) AS leaked FROM members
 WHERE email !~ '@example\\.com$'
    OR phone !~ '^000-0000-';''', marks=[(6, 'hmac', '同じ会員は、いつも同じ値になります。キーを知らなければ、元の値を推測できません。'), (12, 'body', '問い合わせの本文には、どの個人情報が含まれるか分かりません。全文を置き換えます。'), (14, 'VACUUM', '更新前の値は、DB のファイルに残ります。表を書き直して削除します。')], d='''し HMAC は、キーを使うハッシュ関数です。メールアドレスが同じなら同じ値になるので、別の表との結合も保てます。
し 住所は都道府県だけ、生年月日は年だけを残します。地域や年代ごとのテストには使えます。
ほ キーのないハッシュ関数では、電話番号の全部の組み合わせを計算して、元の値を特定できます。
注 HMAC のキーは、開発のアカウントからは取得できないようにします。漏えいすると、元の値と照合できます。'''),
 table=dict(title='データの保護を、|ライフサイクルの段階|ごとに決める', cols=['段階', '決めること', '使うサービスと機能'], rows=[('作成', 'データ分類', 'タグ・Macie'), ('保存', '非公開と暗号化', 'パブリックアクセスブロック・KMS'), ('利用', '閲覧できる列と行', 'Lake Formation・IAM'), ('共有', '個人情報の除去と利用の期限', 'マスキング・署名付き URL'), ('削除', '保持期間', 'S3 ライフサイクル・KMS キーの削除')], hi=3, d='''し データ分類は、「公開」「社内」「個人情報」のように、保護の強さを決める区分です。タグで記録し、ポリシーの条件に使います。
し 署名付き URL の有効期間は、最長 7 日です。IAM ロールで署名した URL は、一時認証情報の期限が切れると無効になります。
ほ マスキングは元に戻せません。元の値が必要な業務では、KMS で暗号化し、復号できるロールを限定します。
試 「バックアップも含めて、データを完全に読めなくする」→ 暗号化に使った KMS キーを削除します。'''),
 quiz=[('開発チームが、本番に近いデータでテストしたい。個人情報を、開発のアカウントに保存してはならない。毎週、自動で新しいデータを用意する。どうするか。', [('隔離したアカウントで復元・マスキング・検査し、その後のスナップショットだけを共有する', '元の値は、開発のアカウントに入りません。Step Functions で毎週実行できます。'), ('開発のアカウントに復元し、直後に Step Functions でマスキングする', 'マスキングが終わるまで、個人情報が開発のアカウントに保存されます。'), ('スナップショットを S3 にエクスポートし、Macie で検査してから共有する', 'Macie は検出だけを行います。個人情報の除去は、別に必要です。'), ('本番の DB のリードレプリカを、開発のアカウントに読み取り専用で公開する', '更新はできませんが、個人情報を閲覧できます。')], 'マスキングは、開発のアカウントに渡す前に、隔離したアカウントで行います。'), ('RDS のスナップショットを、別のアカウントに共有しようとすると、エラーになる。スナップショットは、既定の AWS マネージドキー（aws/rds）で暗号化されている。どうするか。', [('カスタマーマネージドキーでコピーを作成し、キーポリシーで相手を許可して共有する', 'カスタマーマネージドキーなら、別のアカウントに使用を許可できます。'), ('aws/rds のキーポリシーに、相手のアカウントの kms:Decrypt を追加する', 'AWS マネージドキーのキーポリシーは変更できません。'), ('相手のアカウントの IAM ロールに、aws/rds の kms:Decrypt を許可する', 'クロスアカウントの使用には、キーポリシーの許可も必要です。aws/rds には追加できません。'), ('スナップショットのコピーで暗号化を解除し、暗号化なしで共有する', '暗号化したスナップショットから、暗号化なしのコピーは作成できません。')], 'アカウント間で共有するデータは、カスタマーマネージドキーで暗号化します。')]),

dict(skill='6.2.4 6.2.K3',
 t='|KMS キー|を用途ごとに分け、復号の権限を限定する',
 wrong='業務データを 1 つのキーで暗号化する',
 right='用途ごとのキーで、権限を分ける',
 need='復号できるロールをデータごとに限定し、大阪リージョンでも同じデータを復号したい',
 cmp='''
 u=users:業務の担当者 | s=s3:給与のファイル | k-=kms:業務データの共通キー & p+=kms:給与のキー
 . | r=role:給与のアプリのロール | .
 [cloud] k p s r
 - r>s; s>k bad 復号; u>s bad 読み取れる
 + r>s; s>p 復号; u>s x 拒否''',
 prob='業務のデータを 1 つの KMS キーで暗号化し、全員のロールに使用を許可していた。権限のない担当者も、給与のファイルを復号できた',
 key='「キーの管理者に、データを復号させない」→ キーポリシーで、管理の権限と使用の権限を別のロールに許可',
 kw=('S3 の SSE-KMS で、KMS へのリクエストの料金を減らしたい', 'S3 バケットキー', '1 つのオブジェクトごとに、KMS を呼び出す必要がなくなる'),
 d='''場 本番のデータは、マスキングしてから開発に渡すようになりました。最後の課題は、暗号化のキーです。
場 監査で「このキーで復号できるのは誰か」と質問されます。答えは「全員」でした。暗号化していても、閲覧を制限できていません。
し 用途ごとに 34 個のキーに分けました。キーポリシーで、データを使うアプリのロールだけに `kms:Decrypt` を許可します。
し S3 の SSE-KMS では、`s3:GetObject` に加えて、KMS キーの `kms:Decrypt` も必要です。
ほ SSE-S3 と AWS マネージドキーでは、キーポリシーを変更できません。復号できるロールを、キーで限定できません。
試 「S3 の権限はあるのに AccessDenied になる」→ KMS キーの `kms:Decrypt` の許可を確認します。''',
 fig=dict(title='用途ごとに |KMS キー|を分け、大阪にレプリカキーを作る', g='''
 u=users:キーの管理者 | k=kms:AWS KMS／給与のキー | s=s3:Amazon S3／給与のファイル | a=ecs:Amazon ECS／給与のアプリ
 . | m=kms:KMS マルチリージョンキー／プライマリキー | c=ecs:Amazon ECS／カートのアプリ | d=dynamodb:Amazon DynamoDB／暗号化した住所
 . | o=kms:KMS マルチリージョンキー／レプリカキー | h=ecs:Amazon ECS／大阪のカート | g=dynamodb:Amazon DynamoDB／暗号化した住所
 [cloud] k s a m c d o h g [region 東京リージョン] k s m c d a [region 大阪リージョン] o h g
 a>s 1; s>k 2; u>k 3; m>o 4 dash; c>m; c>d 5; d>g dash; h>o 6; h>g''', steps=['給与のアプリが、タスクロールの権限で、S3 の給与のファイルを読み取ります。', 'S3 が、そのロールの権限で KMS に復号を依頼します。許可したロールは、これだけです。', 'キーの管理者は、キーの設定を管理します。復号の権限はありません。', 'カートのキーは、マルチリージョンキーです。大阪に、レプリカキーを作成します。', 'アプリが住所を暗号化して保存します。グローバルテーブルが、大阪に複製します。', '大阪のアプリは、レプリカキーで復号します。東京の KMS には接続しません。'], d='''し レプリカキーは、キー ID・キーマテリアル・自動ローテーションがプライマリと同じです。キーポリシーは、リージョンごとに設定します。
し 自動ローテーションは既定で 365 日ごと、90〜2,560 日で変更できます。以前のデータも、そのまま復号できます。
ほ S3 レプリケーションや Aurora Global Database では、複製先のリージョンのキーで暗号化し直せます。マルチリージョンキーは必須ではありません。
試 「アプリで暗号化したデータを、別のリージョンでも復号する」→ マルチリージョンキーです。
注 単一リージョンのキーは、後からマルチリージョンキーに変更できません。新しいキーで暗号化し直します。'''),
 code=dict(title='キーの|管理と使用の権限|を、別のロールに許可する', sec='JSON ・ KMS キーポリシー', cap='管理者には復号を許可せず、給与のアプリには S3 経由の使用だけを許可するキーポリシー', lang='json', src='''{ "Version": "2012-10-17", "Statement": [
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
      "kms:ScheduleKeyDeletionPendingWindowInDays": "30" } } } ] }''', marks=[(5, 'kms:Describe', '管理の操作だけを許可します。kms:Decrypt は含めません。'), (16, 'kms:ViaService', 'S3 を経由した使用だけを許可します。KMS の API を直接呼び出す復号は、拒否されます。'), (21, '30', '30 日より短い待機期間での削除を拒否します。待機期間の間は、取り消せます。')], d='''し キーの削除の待機期間は 7〜30 日で、既定は 30 日です。削除すると、そのキーで暗号化したデータは復号できません。
し `kms:GenerateDataKey` は、ファイルの書き込みで使います。S3 は、KMS が発行したデータキーでオブジェクトを暗号化します。
ほ 使わなくなったキーは、まず無効化します。CloudTrail で使用がないことを確認してから、削除をスケジュールします。
注 管理者は `kms:PutKeyPolicy` で、自分に復号を許可できます。この操作は、EventBridge で検知して通知します。
注 S3 バケットキーを使うと、CloudTrail に残る KMS のイベントが減ります。読み取りの記録には、S3 のデータイベントを使います。'''),
 table=dict(title='KMS キーの種類を、|要件|で選ぶ', cols=['要件', '選ぶキー', '注意'], rows=[('保管時に暗号化するだけ', 'AWS 所有・AWS マネージドキー', 'キーポリシーは変更できない'), ('復号の権限の限定、アカウント間の共有', 'カスタマーマネージドキー', 'キーごとに月額の料金'), ('別のリージョンでも同じデータを復号', 'マルチリージョンキー', '作成時に指定する'), ('キーマテリアルを自社で生成', 'キーマテリアルのインポート', '原本は自社で保管する'), ('AWS 上の専有の HSM で管理', 'CloudHSM のカスタムキーストア', '2 つ以上の AZ に HSM を配置')], hi=1, d='''し KMS の HSM は、複数のお客様が共有します。CloudHSM は専有の HSM で、ユーザーとキーを自社だけで管理します。
し インポートしたキーマテリアルには、有効期限を設定できます。期限が切れると、もう一度インポートするまで復号できません。
ほ AWS の外の HSM にキーを保存する要件には、外部キーストア（XKS）を使います。
試 「自動ローテーションが必要」→ カスタムキーストアのキーと、インポートしたキーマテリアルは、自動ローテーションの対象外です。'''),
 quiz=[('S3 の給与のファイルを、SSE-KMS で暗号化する。キーの管理者は、キーの設定を変更できるが、ファイルを復号できないようにする。どうするか。', [('カスタマーマネージドキーのキーポリシーで、管理と使用の操作を別のロールに許可する', '管理者のロールに kms:Decrypt を許可しなければ、ファイルを復号できません。'), ('AWS マネージドキー（aws/s3）を使い、IAM ポリシーで管理者を分ける', 'キーポリシーを変更できず、キーの管理者を決められません。'), ('SSE-S3 に変更し、バケットポリシーで管理者を拒否する', '暗号化のキーを自社で管理できず、キーの管理者を決められません。'), ('KMS のグラントで、管理者に CreateGrant を許可する', '管理者が、自分に Decrypt を許可するグラントを作成できます。')], 'キーの管理と使用の分離は、カスタマーマネージドキーのキーポリシーで行います。'), ('規制で、暗号化のキーを、AWS 上の専有の HSM で管理する必要がある。S3 と EBS では、SSE-KMS などの AWS のサービスの暗号化をそのまま使いたい。どうするか。', [('CloudHSM クラスターを作成し、KMS のカスタムキーストアに設定する', 'キーマテリアルは専有の HSM に保存され、S3 と EBS からは KMS キーとして使えます。'), ('KMS のカスタマーマネージドキーに、自社のキーマテリアルをインポートする', 'キーマテリアルは自社で生成できますが、保存先は共有の HSM です。'), ('CloudHSM をアプリから直接呼び出し、データを暗号化する', '専有の HSM ですが、S3 と EBS の暗号化の機能からは使えません。'), ('KMS の外部キーストア（XKS）で、社内の HSM に接続する', 'キーは AWS の外に保存されます。AWS 上の専有の HSM という要件に合いません。')], '専有の HSM と AWS のサービスの統合を両立するには、CloudHSM のカスタムキーストアを使います。')])]
SERVICES = [('waf', 'AWS WAF', '公開エンドポイントへの攻撃を拒否する'),
 ('fwm', 'AWS Firewall Manager', 'WAF を組織の全アカウントに適用する'),
 ('nfw', 'AWS Network Firewall', '外部への通信を許可したドメインに限定する'),
 ('acm', 'AWS Certificate Manager', '公開証明書を発行し、自動で更新する'),
 ('acm', 'AWS Private CA', '社内のサービス用の証明書を発行する'),
 ('macie', 'Amazon Macie', 'S3 の機密データを検出する'),
 ('kms', 'AWS KMS', '用途ごとのキーで、データを暗号化する'),
 ('hsm', 'AWS CloudHSM', '専有の HSM でキーを管理する')]
SOURCES = ['https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-vpc-origins.html|CloudFront：VPC オリジン',
 'https://docs.aws.amazon.com/waf/latest/developerguide/how-fms-manages-web-acls.html|Firewall Manager：ウェブ ACL の管理',
 'https://docs.aws.amazon.com/network-firewall/latest/developerguide/suricata-examples.html|Network Firewall：ルールの例',
 'https://aws.amazon.com/about-aws/whats-new/2026/11/network-firewall-proxy-nat-gateway/|Network Firewall：プロキシの一般提供（2026-11）',
 'https://aws.amazon.com/blogs/security/automate-certificates-with-acme-support-in-aws-certificate-manager/|ACM：ACME による証明書の自動化',
 'https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html|ACM：マネージド更新',
 'https://docs.aws.amazon.com/macie/latest/user/mdis-reference-pii.html|Macie：個人情報のマネージドデータ識別子',
 'https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/share-encrypted-snapshot.html|RDS：暗号化したスナップショットの共有',
 'https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html|KMS：キーポリシー']
