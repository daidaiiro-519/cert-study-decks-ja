# -*- coding: utf-8 -*-
"""SAP-C03 分野2 その1（タスク 2.1：ID セキュリティ）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-2a', task='2.1', title='ID と権限の設計', part_title='分野2 その1', task_ja='ID セキュリティのアーキテクチャを設計する',
 hero=('長期のキーをなくし、', '必要な分だけ許す'), hero_sub='IAM Identity Center・SCIM・Cognito・EKS Pod Identity・外部 ID・アクセス許可の境界・ABAC・データ境界・IAM Roles Anywhere',
 intro='みなと商店グループの 40 アカウントには、IAM ユーザーが 600 人分残っています。退職した人のキー、外部の会社に渡したキー、工場のサーバーに置いたキーもあります。このデッキでは、人の入り方をそろえる、アプリと外部の会社に一時的な権限を渡す、組織の外に出さない境界を作る、の 3 つを扱います。',
 how_title='ID の設計は、|人・アプリ・境界|に分ける',
 how=[('1. 人の入り方', 'blue', 'users:社員|会社の ID -> idc:Identity Center|権限セット', ['社員は、会社の ID で 1 回だけサインインします。', '人の追加と削除は、SCIM で自動で反映します。', 'お客様のサインインは、Cognito で受けます。']),
      ('2. 一時的な権限', 'purple', 'ecs:アプリ・他社|鍵を持たない -> sts:AWS STS|期限つき', ['アプリには、実行環境のロールから期限つきの認証情報を渡します。', '他社には、外部 ID を付けたロールを引き受けてもらいます。', 'AWS の外のサーバーは、証明書で認証します。']),
      ('3. 組織の境界', 'green', 'orgs:SCP・RCP|全体の上限 -> endpoint:エンドポイント|通る道', ['信頼する人・リソース・ネットワークを決めます。', 'SCP は人の側、RCP はリソースの側の上限です。', '外部への公開は、Access Analyzer で見つけます。'])],
 how_note='ID の問題では、相手がだれか（社員・お客様・アプリ・他社・AWS の外のサーバー）を最初に読み取ります。相手が決まると、長期のキーを使わない方法が 1 つに絞られます。',
 goal='一時的な権限だけで、組織の中に限る', back='7 の間違いを直した構成',
 zones=[('使う人と相手', 'blue', 1, ['①idc:Identity Center|社員のサインイン', '②cognito:Cognito|お客様のサインイン', '④role:外部 ID つきロール|監査会社', '⑦iam:Roles Anywhere|工場のサーバー']),
        ('権限の範囲', 'purple', 1, ['③eks:Pod Identity|Pod ごとの権限', '⑤iam:境界と ABAC|チームに任せる上限', 'sts:AWS STS|期限つきの認証情報']),
        ('組織の境界', 'green', 1, ['⑥orgs:SCP と RCP|組織の外を拒否', '⑥endpoint:VPC エンドポイント|通ってよい道', 'iam:Access Analyzer|外部への公開を検出'])],
 links=['a>e', 'c>f', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループの ID の完成図です。左から、使う人と相手、権限の範囲、組織の境界です。番号は、このあとのケースの番号と同じです。',
 closing=('相手を見分け、', '期限つきの権限を渡す'),
 rules=[('長期のアクセスキーを作らない', '人は Identity Center、アプリと他社はロールを使う'), ('任せるときは上限を決める', 'アクセス許可の境界と、タグの条件を使う'), ('人とリソースの両側で守る', 'SCP と RCP とエンドポイントを組み合わせる')],
 next='次は「分野2 その2・暗号化とキーの管理」（タスク 2.2）',
 terms={'SCIM': '会社の ID の管理から、利用者とグループの追加・変更・削除を自動で反映する規格', 'SAML': '1 回のサインインの結果を、別のサービスに伝える規格', 'OIDC': 'OpenID Connect。サインインの結果を、トークンで伝える規格', '外部 ID': '他社にロールを引き受けてもらうとき、自社の設定だと確かめるための値', 'アクセス許可の境界': 'IAM のロールやユーザーに付けられる、権限の上限', 'データ境界': '信頼する人が、信頼するリソースに、想定したネットワークからだけアクセスする状態を保つ、全体の制限', '権限セット': 'IAM Identity Center で、アカウントに作るロールの内容を決めたもの', 'トラストアンカー': 'IAM Roles Anywhere で、信頼する認証局を登録したもの', '混乱した代理': '権限を持つサービスが、別の人に利用されて、許していない操作をしてしまう問題'})
CASES = [
dict(skill='2.1.1', wrong='アカウントごとに IAM ユーザー', right='Identity Center に統合する',
 need='会社の ID で全アカウントに入り、退職した人の権限をすぐに無効にしたい',
 L=[('users', '社員 600 人', ''), ('iam', 'IAM ユーザー', '40 アカウント'), ('ci-key', '長期のキー', '退職後も有効')], Lc=['退職の処理が 40 か所', 'パスワードが別々'],
 R=[('users', '社員 600 人', '会社の ID'), ('idc', '① Identity Center', 'グループで割り当て'), ('role', '権限セット', '期限つき')], Rc=['退職で自動的に無効', '1 回のサインイン'],
 prob='退職した人の IAM ユーザーが 23 人分残り、そのうち 4 人のアクセスキーが使われ続けている',
 key='「会社の ID」「複数アカウント」「自動で追加と削除」→ IAM Identity Center ＋ SAML ＋ SCIM',
 kw=('社員が会社の ID で全アカウントに入る', 'IAM Identity Center ＋ SCIM', 'SAML は入り方、SCIM は名簿の同期'),
 story='みなと商店グループでは、アカウントが増えるたびに、必要な人の IAM ユーザーを作っていました。監査で、退職した人のユーザーが 23 人分残っていることが分かりました。会社の ID は Microsoft Entra ID で管理しています。',
 fig=dict(title='会社のグループを、|権限セットに対応|させる',
  groups=[('n', '会社の ID 管理', 0, 0, 1, 2), ('sf', '管理アカウント（委任先）', 2, 0, 3, 2), ('acct2', '各アカウント', 4, 0, 4, 2)],
  nodes=dict(u=('users', '社員', '', 0, 1), e=('ci-key', 'Entra ID', '多要素認証', 1, 0), g=('ci-list', 'グループ', '開発・経理', 1, 2), c=('idc', 'Identity Center', '', 2, 1), p=('iam', '権限セット', '閲覧・開発・管理', 3, 1), r1=('role', '通販のロール', '最長 12 時間', 4, 0), r2=('role', 'データのロール', '', 4, 2)),
  edges=[('u', 'e', 1, ''), ('e', 'c', 2, ''), ('g', 'c', 3, ''), ('c', 'p', None, ''), ('p', 'r1', 4, ''), ('p', 'r2', None, '')],
  steps=['社員は、会社の ID と多要素認証でサインインします。', 'SAML で、サインインの結果が Identity Center に伝わります。', 'SCIM で、利用者とグループの変更が自動で反映されます。退職した人は、AWS でも無効になります。', 'グループと権限セットとアカウントの組を割り当てると、各アカウントにロールができます。期限つきの認証情報だけを使います。']),
 code=dict(title='グループに、|権限セットを割り当て|る', sec='IAM Identity Center ・ CloudFormation', cap='開発グループに、通販アカウントの閲覧の権限を割り当てるもの', lang='yaml',
  src='''ReadOnlySet:
  Type: AWS::SSO::PermissionSet
  Properties:
    InstanceArn: !Ref SsoInstance
    Name: ReadOnly
    SessionDuration: PT4H
    ManagedPolicies: [ "arn:aws:iam::aws:policy/ReadOnlyAccess" ]
DevToShop:
  Type: AWS::SSO::Assignment
  Properties:
    InstanceArn: !Ref SsoInstance
    PermissionSetArn: !GetAtt ReadOnlySet.PermissionSetArn
    PrincipalType: GROUP
    PrincipalId: !Ref DevGroupId
    TargetType: AWS_ACCOUNT
    TargetId: "111122223333"''', marks=[(6, 'PT4H', '4 時間で切れます。強い権限ほど短くします。'), (13, 'GROUP', '人ではなくグループに割り当てます。異動はグループの変更だけで済みます。')]),
 table=dict(title='フェデレーションは、|だれが使うか|で選ぶ', cols=['相手', '選ぶもの'], rows=[('社員が、複数のアカウントと業務アプリを使う', 'IAM Identity Center'), ('社員が、1 つのアカウントだけを使う（既存の構成）', 'IAM の SAML ID プロバイダー'), ('アプリのお客様', 'Amazon Cognito ユーザープール'), ('GitHub Actions など、外部の自動処理', 'IAM の OIDC ID プロバイダー'), ('AWS の外のサーバー', 'IAM Roles Anywhere')], hi=0),
 quiz=[('60 アカウントの組織で、社員が会社の Okta の ID で AWS に入る。異動と退職を自動で反映し、アカウントごとの設定を最小にしたい。どうするか。',
  [('IAM Identity Center を Okta と SAML で接続し、SCIM でグループを同期する', '1 か所の割り当てで全アカウントに反映され、退職も自動で反映されます。'), ('60 アカウントのそれぞれに、SAML の ID プロバイダーとロールを作る', '設定が 60 か所になり、変更の管理が難しくなります。'), ('Okta のグループごとに IAM ユーザーを作り、パスワードを共有する', '長期の認証情報を共有し、だれの操作かも分かりません。'), ('Amazon Cognito のユーザープールに、社員を登録する', 'アプリの利用者のためのもので、AWS アカウントへの割り当てには向きません。')]),
  ('Identity Center で、社員が会社の ID で入ろうとすると「利用者が見つからない」と出る。SAML の設定は正しい。最も考えられる原因はどれか。',
  [('SCIM の同期の対象に、その利用者かグループが入っていない', 'SAML は認証の結果を伝えるだけで、利用者の登録は SCIM などで先に行います。'), ('権限セットの期限が短すぎる', '入った後の時間の設定で、登録の有無には関係しません。'), ('各アカウントに、SAML の ID プロバイダーがない', 'Identity Center が必要なものを作るため、手で作る必要はありません。'), ('SCP が、サインインを拒否している', 'SCP は、サインインの利用者の登録を制限しません。')])]),

dict(skill='2.1.2', wrong='ログインを自作する', right='Cognito に任せる',
 need='お客様の登録と多要素認証を任せ、スマホのアプリから自分の写真だけを S3 に置かせたい',
 L=[('users', 'お客様', ''), ('ecs', '自作のログイン', 'パスワードを保存'), ('s3', 'S3', 'キーをアプリに埋め込み')], Lc=['漏えいの危険が大きい', '他人の写真も見える'],
 R=[('users', 'お客様', ''), ('cognito', '② Cognito', '認証と一時的な権限'), ('s3', 'S3', '自分のフォルダーだけ')], Rc=['パスワードを持たない', 'アプリに鍵を入れない'],
 prob='スマホのアプリに S3 のアクセスキーを入れたため、解析され、他人の写真が見られてしまう',
 key='「サインインとトークン」→ ユーザープール。「AWS の一時的な認証情報」→ ID プール',
 kw=('アプリの利用者に AWS の一時的な権限', 'Cognito ID プール', 'ユーザープールは認証とトークン'),
 story='社員の入り方はそろいました。次は、お客様です。スマホのアプリで、レビューの写真を投稿できるようにしました。アプリには S3 に書くためのアクセスキーが入っていて、外部の人から「他の人の写真が見える」と連絡がありました。',
 fig=dict(title='認証と、|AWS の権限|を分けて渡す',
  groups=[('acct', '通販アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'スマホのアプリ', '', 0, 1), up=('cognito', 'ユーザープール', '認証・多要素', 1, 0), ip=('cognito', 'ID プール', '', 1, 2), a=('apigw', 'API Gateway', 'トークンを検証', 3, 0), f=('lambda', 'レビューの関数', '', 4, 0), sts=('sts', 'AWS STS', '1 時間の権限', 2, 2), s=('s3', '写真', 'photos/本人の ID/', 4, 2)),
  edges=[('u', 'up', 1, ''), ('up', 'a', 2, ''), ('a', 'f', None, ''), ('u', 'ip', 3, ''), ('ip', 'sts', None, ''), ('sts', 's', 4, '')],
  steps=['アプリは、ユーザープールでサインインします。パスワードの保管と多要素認証は Cognito が行います。', '受け取ったアクセストークンで API を呼びます。API Gateway がトークンを検証します。', '写真を置くときは、ID トークンを ID プールに渡します。', '1 時間だけ使える AWS の認証情報を受け取り、自分の ID のフォルダーだけに写真を置きます。']),
 code=dict(title='|自分のフォルダー|だけを許可する', sec='AWS IAM ・ ID プールのロール', cap='サインインした本人のフォルダーだけに、写真の読み書きを許すポリシー', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [ {
    "Effect": "Allow",
    "Action": ["s3:PutObject", "s3:GetObject"],
    "Resource": "arn:aws:s3:::minato-photos/photos/
      ${cognito-identity.amazonaws.com:sub}/*"
  } ]
}''', marks=[(5, 'PutObject・GetObject', '一覧や削除は許可しません。'), (7, ':sub', '本人の ID に置き換わる変数です。人ごとにポリシーを作る必要はありません（実際は 1 行で書きます）。')]),
 table=dict(title='API の認可は、|利用者とトークン|で選ぶ', cols=['方法', '向く場面'], rows=[('Cognito オーソライザー', 'ユーザープールのトークンを、設定だけで検証する'), ('Lambda オーソライザー', '独自のトークンや、複雑な判定'), ('IAM 認可（SigV4）', 'AWS のロールを持つアプリやサービス'), ('Amazon Verified Permissions', '「店長は自店の返品だけ」のような細かい規則を、コードの外で管理する')], hi=0),
 quiz=[('スマホのアプリの利用者が、Google のアカウントでサインインし、自分のデータだけを DynamoDB から直接読む。アプリに鍵を入れず、サーバーも置きたくない。どうするか。',
  [('Cognito ID プールで一時的な認証情報を渡し、ポリシーの条件を利用者の ID にする', '利用者ごとの期限つきの権限で、DynamoDB の項目を絞れます。'), ('Cognito ユーザープールのトークンだけで、DynamoDB を呼び出す', 'DynamoDB の呼び出しには、AWS の認証情報が必要です。'), ('アプリに、読み取り専用の IAM ユーザーのキーを入れる', '鍵が漏れ、全員のデータを読めてしまいます。'), ('利用者ごとに IAM ユーザーを作る', '利用者の数だけ長期の鍵ができ、上限もあります。')]),
  ('夜間のバッチのプログラムが、Cognito で保護した API を呼ぶ。人のサインインはない。どの OAuth 2.0 の方式か。',
  [('クライアント認証情報（client credentials）', 'プログラム自身の ID と秘密の値で、トークンを受け取ります。'), ('認可コード ＋ PKCE', '人がブラウザやアプリでサインインするときの方式です。'), ('暗黙的（implicit）', '人が使う古い方式で、新しい設計では勧められません。'), ('ユーザー名とパスワードをプログラムに書く', '人の認証情報を使い回すことになります。')])]),

dict(skill='2.1.2', wrong='ノードのロールを共有', right='EKS Pod Identity を使う',
 need='同じクラスターの Pod ごとに、使える AWS のリソースを分けたい',
 L=[('eks', '40 の Pod', ''), ('role', 'ノードのロール', '全員で共有'), ('s3', '全バケット', '')], Lc=['1 つの侵入で全データ', '権限を減らせない'],
 R=[('ci-cube', '帳票の Pod', ''), ('eks', '③ Pod Identity', 'Pod ごとのロール'), ('s3', '帳票だけ', '')], Rc=['必要な権限だけを渡す', 'タグで 1 つのロールを共用'],
 prob='40 の Pod がノードのロールを共有し、広告の Pod から、会員のデータまで読める状態になっている',
 key='「EKS の Pod ごとの権限」「クラスターが多い」→ EKS Pod Identity',
 kw=('EKS の Pod ごとに AWS の権限', 'EKS Pod Identity', 'EKS 以外の Kubernetes は IRSA'),
 story='お客様の権限は、本人の分だけになりました。加工会社の EKS では、40 種類の Pod が動いています。必要な権限をノードのロールに足し続けた結果、どの Pod からも、ほぼすべてのバケットが読めるようになっていました。',
 fig=dict(title='Pod の名前から、|専用の権限|を渡す',
  groups=[('vpc', 'EKS クラスター', 0, 0, 1, 2), ('acct2', 'データアカウント', 3, 0, 4, 2)],
  nodes=dict(p=('ci-cube', '帳票の Pod', 'SA: reports', 0, 0), a=('eks', 'Pod Identity', 'エージェント', 1, 0), q=('ci-cube', '広告の Pod', 'SA: ads', 0, 2), n=('eks', 'EKS Auth', '名前を確認', 2, 0), r=('role', '帳票のロール', 'タグつき', 2, 1), t=('role', 'データ側のロール', '', 3, 1), s=('s3', '帳票バケット', '', 4, 1), x=('s3', '会員バケット', '', 4, 2)),
  edges=[('p', 'a', 1, ''), ('a', 'n', 2, ''), ('n', 'r', None, ''), ('r', 't', 3, ''), ('t', 's', None, ''), ('q', 'x', 4, 'bad')],
  steps=['Pod の中の AWS SDK が、同じノードのエージェントに認証情報を求めます。', 'EKS が、名前空間とサービスアカウントの名前から、対応するロールを選びます。クラスター名などのタグも付きます。', '別のアカウントのデータには、データ側のロールを続けて引き受けます。', '対応するロールのない Pod は、データに届きません。ノードのメタデータへの到達も止めておきます。']),
 code=dict(title='|サービスアカウントとロール|を結び付ける', sec='Amazon EKS ・ CloudFormation', cap='帳票のサービスアカウントに、2 つのアカウントのロールを関連付けるもの', lang='yaml',
  src='''ReportsAccess:
  Type: AWS::EKS::PodIdentityAssociation
  Properties:
    ClusterName: kakou-prod
    Namespace: reports
    ServiceAccount: reports
    RoleArn: !GetAtt ReportsRole.Arn
    TargetRoleArn: arn:aws:iam::444455556666:role/reports-data
ReportsRole:
  Type: AWS::IAM::Role
  Properties:
    AssumeRolePolicyDocument:
      Statement:
        - Effect: Allow
          Principal: { Service: pods.eks.amazonaws.com }
          Action: [ "sts:AssumeRole", "sts:TagSession" ]''', marks=[(6, 'ServiceAccount', 'この名前で動く Pod だけが、ロールを使えます。'), (8, 'TargetRoleArn', '別のアカウントのロールです。コードの変更は要りません。'), (15, 'pods.eks…', 'どのクラスターでも同じ信頼の設定です。')]),
 table=dict(title='Pod に権限を渡す方法を、|環境と数|で選ぶ', cols=['比べる点', 'EKS Pod Identity', 'IRSA'], rows=[('準備', 'エージェントを追加', 'クラスターごとに OIDC プロバイダー'), ('クラスターが増えたとき', '信頼ポリシーの変更なし', '信頼ポリシーを追加'), ('タグでの制御（ABAC）', 'できる', 'できない'), ('使える環境', 'Amazon EKS', 'EKS・EKS Anywhere・自分で管理する Kubernetes')], hi=1),
 quiz=[('1 つのアカウントに 150 の EKS クラスターを作る計画がある。Pod ごとに IAM ロールを使い、クラスターを足すたびに信頼ポリシーを変えたくない。どうするか。',
  [('EKS Pod Identity を使う', 'OIDC プロバイダーが不要で、同じ信頼ポリシーのロールを使い回せます。'), ('IRSA を使う', 'OIDC プロバイダーの既定の上限は 1 アカウント 100 で、信頼ポリシーもクラスターごとに追加が必要です。'), ('ノードのロールに、全 Pod の権限を付ける', 'Pod ごとに分ける要件に合いません。'), ('アクセスキーを Kubernetes の Secret に保存する', '長期の認証情報を、150 か所で管理することになります。')]),
  ('EKS Pod Identity を設定したが、Pod の AWS SDK が、まだノードのロールを使っている。関連付けは正しい。最初に確認するものはどれか。',
  [('Pod Identity エージェントのアドオンが動いているか、設定の後に Pod を作り直したか', '認証情報の設定は、Pod の作成時に入ります。古い Pod には反映されません。'), ('ノードのインスタンスタイプ', '認証情報の選び方には影響しません。'), ('Pod の CPU の要求量', '配置に関係する値で、権限には影響しません。'), ('S3 のバージョニング', '保存の設定で、認証情報には関係しません。')])]),

dict(skill='2.1.3', wrong='監査会社にキーを渡す', right='外部 ID つきロールを使う',
 need='監査会社に閲覧だけを期限つきで許し、ほかの顧客との取り違えも防ぎたい',
 L=[('users', '監査会社', ''), ('ci-key', 'IAM ユーザーのキー', '期限なし'), ('orgs', '全アカウント', '')], Lc=['相手の漏えいで侵入される', 'いつ使ったか追えない'],
 R=[('users', '監査会社', '自分のアカウント'), ('role', '④ 閲覧のロール', '外部 ID を確認'), ('orgs', '全アカウント', '')], Rc=['1 時間で切れる', '取り違えを防ぐ'],
 prob='監査会社に渡した IAM ユーザーのキーが、契約の終了から半年たっても使える状態だった',
 key='「第三者の AWS アカウント」→ クロスアカウントロール ＋ 外部 ID（混乱した代理の防止）',
 kw=('第三者に自社のアカウントを使わせる', 'クロスアカウントロール ＋ 外部 ID', 'sts:ExternalId で確認'),
 story='毎年の監査では、外部の会社が全アカウントの設定を確認します。昨年は、閲覧用の IAM ユーザーのキーをメールで渡していました。監査会社は、同じツールで数百の顧客を調べています。',
 fig=dict(title='相手のアカウントと、|外部 ID の両方|を確かめる',
  groups=[('n', '監査会社のアカウント', 0, 0, 1, 2), ('acct', 'みなと商店のアカウント', 3, 0, 4, 2)],
  nodes=dict(t=('ecs', '監査ツール', '', 0, 1), i=('ci-key', '外部 ID', 'みなと商店の専用', 1, 0), s=('sts', 'AssumeRole', '', 2, 1), r=('role', '閲覧のロール', 'SecurityAudit', 3, 1), c=('config', '設定の情報', '読み取りだけ', 4, 0), l=('cloudtrail', 'CloudTrail', 'だれがいつ', 4, 2), z=('users', '別の顧客', 'ARN を推測', 1, 2)),
  edges=[('t', 's', 1, ''), ('i', 's', None, ''), ('s', 'r', 2, ''), ('r', 'c', 3, ''), ('r', 'l', 4, ''), ('z', 's', 5, 'bad')],
  steps=['監査ツールは、みなと商店の専用の外部 ID を付けて、ロールを引き受けます。', '信頼ポリシーが、相手のアカウントと外部 ID の両方を確かめます。', '閲覧だけの、期限つきの認証情報で設定を読みます。', '使った記録は、CloudTrail に残ります。契約が終われば、ロールを削除します。', '別の顧客がロールの ARN を監査ツールに登録しても、外部 ID が違うため拒否されます。']),
 code=dict(title='信頼ポリシーで、|外部 ID を必須|にする', sec='AWS IAM ・ ロールの信頼ポリシー', cap='監査会社のロールだけに、外部 ID を条件として引き受けを許すもの', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [ {
    "Effect": "Allow",
    "Principal":
      { "AWS": "arn:aws:iam::999988887777:role/audit-tool" },
    "Action": "sts:AssumeRole",
    "Condition": {
      "StringEquals": { "sts:ExternalId": "minato-7f3a91" }
    }
  } ]
}''', marks=[(6, 'audit-tool', '相手のアカウントの全員ではなく、ツールのロールだけに絞ります。'), (9, 'sts:ExternalId', '監査会社が、顧客ごとに違う値を発行します。秘密の値ではなく、取り違えを防ぐ番号です。')]),
 table=dict(title='アカウントをまたぐ許可は、|相手とリソース|で選ぶ', cols=['方法', '向く場面', '注意'], rows=[('ロールの引き受け', '多くのサービスを使う、第三者に見せる', '引き受けている間、元の権限は使えない'), ('リソースポリシー', 'S3・SQS・KMS などを直接使わせる', '相手の側の IAM の許可も必要'), ('AWS RAM', 'サブネットや Transit Gateway の共有', '対応するリソースだけ'), ('セッションポリシー', '引き受けるたびに、権限をさらに狭める', '広げることはできない')], hi=0),
 quiz=[('SaaS の監視の会社が、顧客の AWS アカウントのロールを引き受ける。顧客 A が、顧客 B のロールの ARN を登録して、B の情報を見る攻撃を防ぎたい。どうするか。',
  [('顧客ごとに異なる外部 ID を発行し、ロールの信頼ポリシーの条件にする', 'A の登録で B のロールを引き受けると、外部 ID が一致せず拒否されます。'), ('ロールの名前を、推測しにくい文字列にする', 'ARN が知られると、攻撃できてしまいます。'), ('ロールの期限を 15 分にする', '短くしても、引き受けることはできます。'), ('顧客に、IAM ユーザーのキーを発行してもらう', '長期の認証情報を預かることになり、危険が増えます。')]),
  ('アカウント A のロールが、アカウント B の SSE-KMS で暗号化した S3 のオブジェクトを読めない。A の IAM と B のバケットポリシーは許可している。次に確認するものはどれか。',
  [('B のカスタマーマネージドキーのキーポリシーが、A のロールの kms:Decrypt を許可しているか', '別のアカウントからの復号には、キーポリシーと IAM の両方の許可が必要です。'), ('B のバケットで、バージョニングが有効か', '読み取りの許可には関係しません。'), ('A のアカウントに、同じ名前のキーがあるか', '復号に使うのは、暗号化した B のキーです。'), ('A と B が、同じ OU にあるか', 'OU の場所だけでは、許可は決まりません。')])]),

dict(skill='2.1.3', wrong='ロールの作成をすべて申請制に', right='上限を決めて任せる',
 need='開発チームに自分でロールを作らせ、権限の拡大と、ほかのチームの資源の操作は防ぎたい',
 L=[('users', '12 の開発チーム', ''), ('ci-list', '申請', '平均 5 日'), ('iam', 'ロール', '')], Lc=['開発が止まる', '急ぐと広い権限を付ける'],
 R=[('users', '12 の開発チーム', '自分で作成'), ('iam', '⑤ 境界と ABAC', '上限とタグ'), ('iam', 'ロール', '')], Rc=['上限を超える権限は無効', '自分のタグの資源だけ'],
 prob='IAM ロールの申請に 5 日かかり、急ぎの開発で AdministratorAccess のロールが増えている',
 key='「開発者に作らせる・上限を強制」→ アクセス許可の境界。「チームが増える・タグで分ける」→ ABAC',
 kw=('開発者のロール作成を、上限つきで許す', 'アクセス許可の境界', '許可を与えず、上限だけを決める'),
 story='第三者のキーはなくなりました。社内では、開発チームが Lambda 関数のロールを作るたびに、基盤チームに申請します。5 日待てないチームが、管理者の権限を付けたロールを使い回していることが分かりました。',
 fig=dict(title='許可と境界の、|重なる部分だけ|が使える',
  groups=[('acct', '開発アカウント', 0, 0, 4, 2)],
  nodes=dict(d=('users', '開発者', 'team=hanbai', 0, 1), c=('ci-check', '作成の条件', '境界を必ず付ける', 1, 1), r=('role', '新しいロール', 'team=hanbai', 2, 1), b=('iam', '境界', 'S3・SQS・DDB だけ', 2, 0), p=('ci-doc', '付けた許可', '管理者の権限', 2, 2), ok=('sqs', '自分のキュー', 'team=hanbai', 4, 0), ng=('orgs', '組織の設定', '境界の外', 4, 2), o=('sqs', '別のキュー', 'team=butsuryu', 4, 1)),
  edges=[('d', 'c', 1, ''), ('c', 'r', 2, ''), ('b', 'r', None, ''), ('p', 'r', None, ''), ('r', 'ok', 3, ''), ('r', 'ng', 4, 'bad'), ('r', 'o', 5, 'bad')],
  steps=['開発者が、自分でロールを作ります。', '決められた境界を付けたロールだけを作成できます。境界なしの作成は拒否されます。', '許可と境界の両方にあり、タグが一致する操作だけが成功します。', '管理者の権限を付けても、境界の外の操作はできません。', 'ほかのチームのタグの資源も操作できません。']),
 code=dict(title='|境界つき|のロールだけを作らせる', sec='AWS IAM ・ 開発者のポリシー', cap='決められた境界を付けたときだけ、ロールの作成を許すポリシー', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [
  { "Effect": "Allow",
    "Action": ["iam:CreateRole", "iam:AttachRolePolicy",
               "iam:PutRolePolicy"],
    "Resource": "arn:aws:iam::*:role/app/*",
    "Condition": { "StringEquals": { "iam:PermissionsBoundary":
      "arn:aws:iam::111122223333:policy/app-boundary" } } },
  { "Effect": "Deny",
    "Action": ["iam:DeleteRolePermissionsBoundary",
               "iam:CreatePolicyVersion"],
    "Resource": "*" }
] }''', marks=[(5, 'role/app/*', '作れる場所も限定します。基盤のロールは変更できません。'), (6, 'PermissionsBoundary', '指定した境界を付けない作成は、許可されません。'), (9, 'Delete…', '境界を外すことと、境界の中身を変えることを防ぎます。')]),
 table=dict(title='権限を絞る部品は、|対象の広さ|で選ぶ', cols=['部品', '対象', '働き'], rows=[('SCP', 'アカウントの全員', '組織の上限。許可は与えない'), ('RCP', 'アカウントのリソース', '組織の外からの利用の上限'), ('アクセス許可の境界', '1 つのロールやユーザー', '任せた相手の上限'), ('セッションポリシー', '1 回の引き受け', 'その回だけ狭める'), ('ABAC（タグの条件）', '人とリソースの組', 'チームが増えてもポリシーを増やさない')], hi=2),
 quiz=[('開発者に IAM ロールの作成を任せたい。開発者が、自分より強い権限のロールを作ることは防ぐ必要がある。最も適切なものはどれか。',
  [('iam:CreateRole に、決められたアクセス許可の境界を付ける条件を設定する', '作ったロールの権限は、境界を超えられません。'), ('SCP で、iam:CreateRole を拒否する', '開発者が、ロールを作れなくなります。'), ('作成されたロールを、毎週手で確認する', '確認までの間、強い権限が使えてしまいます。'), ('開発者のグループに、ReadOnlyAccess を追加する', '許可を足すだけで、作るロールの上限にはなりません。')]),
  ('チームは毎月増える。リソースには team のタグがある。「自分のチームのリソースだけを操作できる」を、ポリシーを増やさずに実現するには、どうするか。',
  [('ポリシーの条件で、aws:ResourceTag/team を ${aws:PrincipalTag/team} と比べる', '人のタグとリソースのタグが一致するときだけ許可され、チームが増えても変更が要りません。'), ('チームごとに、リソースの ARN を並べたポリシーを作る', 'チームとリソースが増えるたびに、変更が必要です。'), ('全チームを 1 つのグループにし、広い権限を付ける', '別のチームのリソースも操作できてしまいます。'), ('チームごとに SCP を作る', 'SCP は許可を与えず、同じアカウントの人を細かく分けるのにも向きません。')])]),

dict(skill='2.1.4', wrong='バケットごとに制限を書く', right='組織の境界で守る',
 need='会社のデータを組織の外の人に見せず、社員が外部のバケットに持ち出すことも防ぎたい',
 L=[('users', '組織の外', ''), ('s3', '800 のバケット', '設定がばらばら'), ('ci-warn', '公開の設定', '3 件の漏れ')], Lc=['1 つの設定ミスで漏れる', '外部への持ち出しは見えない'],
 R=[('orgs', '⑥ SCP・RCP', '組織の全体'), ('endpoint', 'エンドポイント', '通る道'), ('s3', '800 のバケット', '')], Rc=['設定ミスがあっても拒否', '外部のバケットへの書き込みも拒否'],
 prob='800 のバケットの設定を部門に任せ、3 つのバケットが、外部のアカウントから読める状態だった',
 key='「外の人から守る」→ RCP。「外へ出さない」→ SCP とエンドポイントポリシー。「公開の検出」→ Access Analyzer',
 kw=('組織の外の人からの利用を、全リソースで拒否', 'RCP ＋ aws:PrincipalOrgID', 'SCP は自分の組織の人が対象'),
 story='権限は、チームに任せられるようになりました。残る心配は、設定の誤りです。外部の会社と試験的に共有した 3 つのバケットが、そのままになっていました。社員が個人の AWS アカウントのバケットに、顧客の一覧をコピーした記録も見つかりました。',
 fig=dict(title='人・リソース・|ネットワーク|の 3 つで囲む',
  groups=[('sf', 'みなと商店の組織', 1, 0, 3, 2)],
  nodes=dict(x=('users', '組織の外の人', '', 0, 0), r=('orgs', 'RCP', 'リソースの側', 1, 0), s=('s3', '会社のバケット', '', 2, 0), u=('users', '社員・アプリ', '', 1, 2), scp=('orgs', 'SCP', '人の側', 2, 1), e=('endpoint', 'エンドポイント', '通る道', 2, 2), o=('s3', '個人のバケット', '組織の外', 4, 2), a=('iam', 'Access Analyzer', '外部からの利用を検出', 3, 0)),
  edges=[('x', 'r', 1, 'bad'), ('r', 's', None, ''), ('u', 'scp', 2, ''), ('u', 'e', None, ''), ('e', 'o', 3, 'bad'), ('a', 's', 4, '')],
  steps=['RCP が、組織の外の人からのアクセスを拒否します。バケットポリシーで許可していても、届きません。', 'SCP が、社員やアプリの操作を、組織のリソースだけに限ります。', 'VPC エンドポイントのポリシーが、社内のネットワークから外部のバケットへの書き込みを止めます。', 'IAM Access Analyzer が、組織の外から使えるリソースを見つけます。意図した共有だけを例外にします。']),
 code=dict(title='組織の外の人を、|リソースの側|で拒否する', sec='AWS Organizations ・ リソースコントロールポリシー', cap='組織の外からの S3 の利用を、全アカウントで拒否する RCP', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [ {
  "Sid": "OnlyMyOrg",
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:*",
  "Resource": "*",
  "Condition": {
    "StringNotEqualsIfExists": {
      "aws:PrincipalOrgID": "o-minato1234" },
    "BoolIfExists": {
      "aws:PrincipalIsAWSService": "false" }
  }
} ] }''', marks=[(4, 'Principal', 'RCP は、組織の外の人も含めて、だれが使うときも評価されます。'), (9, 'PrincipalOrgID', '自分の組織の ID と違うときに拒否します。'), (11, 'IsAWSService', 'CloudTrail など、AWS のサービスによる書き込みは止めません。')]),
 table=dict(title='データ境界の、|6 つの向き|', cols=['守ること', '使うもの', '条件キー'], rows=[('信頼する人だけが、会社のリソースを使う', 'RCP', 'aws:PrincipalOrgID'), ('社員は、信頼するリソースだけを使う', 'SCP', 'aws:ResourceOrgID'), ('社員は、想定したネットワークから使う', 'SCP', 'aws:SourceIp・aws:SourceVpc'), ('リソースは、想定したネットワークから使われる', 'RCP', 'aws:SourceVpc'), ('ネットワークから、信頼する人だけが出られる', 'エンドポイントポリシー', 'aws:PrincipalOrgID'), ('ネットワークから、信頼するリソースだけに届く', 'エンドポイントポリシー', 'aws:ResourceOrgID')], hi=0),
 quiz=[('部門がバケットポリシーで、誤って外部のアカウントを許可した場合でも、組織の全部の S3 のデータを外部の人が読めないようにしたい。最も適切なものはどれか。',
  [('aws:PrincipalOrgID の条件を付けた RCP を、組織のルートに付ける', 'リソースの側の上限なので、バケットポリシーの許可より優先して拒否されます。'), ('aws:PrincipalOrgID の条件を付けた SCP を、組織のルートに付ける', 'SCP は自分の組織の人だけに効き、外部の人には効きません。'), ('全バケットを SSE-S3 で暗号化する', '許可された外部の人には、復号された内容が渡ります。'), ('CloudTrail のデータイベントを有効にする', '記録は残りますが、読み取りは止められません。')]),
  ('社内の Web アプリを、VPN を使わず、社員の ID と端末の状態を毎回確かめて公開したい。どうするか。',
  [('AWS Verified Access で、ID プロバイダーと端末の情報を条件にする', '要求ごとに利用者と端末を確かめ、VPN なしでアプリに接続させます。'), ('ALB をインターネットに公開し、社内の IP だけを許可する', '社外からは使えず、端末の状態も確かめられません。'), ('AWS Client VPN を用意する', 'VPN を使わない要件に反し、ネットワークの全体に届きます。'), ('CloudFront の署名付き URL を、社員に配る', 'URL を知る人が使え、端末の状態も確かめられません。')])]),

dict(skill='2.1.5', wrong='工場のサーバーにキーを置く', right='IAM Roles Anywhere を使う',
 need='AWS の外の 200 台のサーバーから、長期のキーを置かずに S3 を使いたい',
 L=[('onprem', '工場のサーバー', '200 台'), ('ci-key', 'アクセスキー', '3 年前から同じ'), ('s3', 'S3', '')], Lc=['1 台の盗難で漏えい', '交換の作業が進まない'],
 R=[('onprem', '工場のサーバー', '証明書'), ('iam', '⑦ Roles Anywhere', '1 時間の権限'), ('s3', 'S3', '')], Rc=['長期のキーがない', '1 台ずつ失効できる'],
 prob='工場の 200 台のサーバーに同じアクセスキーを置き、交換すると全部が止まるため、3 年変えていない',
 key='「AWS の外のサーバー」「X.509 の証明書」→ IAM Roles Anywhere',
 kw=('AWS の外のサーバーに一時的な認証情報', 'IAM Roles Anywhere', '証明書で認証する'),
 story='最後に残ったのは、AWS の外にある長期のキーです。工場の 200 台のサーバーと、別のクラウドで動く分析のプログラムが、同じアクセスキーを使っています。工場には、端末を管理するための社内の認証局があります。',
 fig=dict(title='証明書で認証し、|1 時間の権限|を受け取る',
  groups=[('onprem', '加工会社の工場', 0, 0, 1, 2), ('acct', 'データアカウント', 2, 0, 4, 2)],
  nodes=dict(ca=('ci-key', '社内の認証局', '', 0, 0), s=('onprem', 'サーバー', '証明書と秘密鍵', 0, 1), h=('ci-tool', '補助のツール', 'aws_signing_helper', 1, 1), t=('iam', 'トラストアンカー', '認証局を登録', 2, 0), p=('iam', 'プロファイル', '使えるロール', 2, 1), r=('role', '工場のロール', '条件：証明書の名前', 3, 1), b=('s3', '検査の結果', '', 4, 1), c=('cloudtrail', 'CloudTrail', '証明書ごとの記録', 3, 2)),
  edges=[('ca', 's', 1, ''), ('s', 'h', 2, ''), ('h', 'p', 3, ''), ('t', 'p', None, ''), ('p', 'r', None, ''), ('r', 'b', 4, ''), ('r', 'c', 5, '')],
  steps=['社内の認証局が、サーバーごとに証明書を発行します。', '補助のツールが、秘密鍵で要求に署名します。秘密鍵は外に送りません。', 'IAM Roles Anywhere が、登録した認証局の証明書かを確かめます。', '期限つきの認証情報で、S3 に結果を保存します。既存の AWS SDK がそのまま使えます。', 'どの証明書が使ったかが記録に残ります。盗まれた 1 台は、証明書の失効で止めます。']),
 code=dict(title='SDK が、|自動で認証情報を受け取る|', sec='AWS CLI・SDK ・ 設定ファイル', cap='工場のサーバーの ~/.aws/config。必要なときに認証情報を取りに行くもの', lang='bash',
  src='''[profile factory]
region = ap-northeast-1
credential_process = aws_signing_helper credential-process
  --certificate /etc/pki/server.pem
  --private-key /etc/pki/server.key
  --trust-anchor-arn <トラストアンカーの ARN>
  --profile-arn <プロファイルの ARN>
  --role-arn arn:aws:iam::111122223333:role/factory''', marks=[(3, 'credential_process', 'SDK が、期限が切れる前に自動で実行します（実際は 1 行で書きます）。'), (5, 'private-key', '署名だけに使います。TPM などの安全な場所にも置けます。'), (8, 'role-arn', '信頼ポリシーで、証明書の名前や組織を条件にできます。')]),
 table=dict(title='AWS の外からの認証は、|持っている身分証|で選ぶ', cols=['相手', '身分証', '選ぶもの'], rows=[('オンプレミスのサーバー', 'X.509 の証明書', 'IAM Roles Anywhere'), ('Systems Manager で管理するサーバー', 'アクティベーションコード', 'ハイブリッドアクティベーション'), ('GitHub Actions・ほかのクラウド', 'OIDC のトークン', 'IAM の OIDC ID プロバイダー'), ('IoT の機器', '機器の証明書', 'AWS IoT Core の認証情報プロバイダー')], hi=0),
 quiz=[('データセンターの 300 台のサーバーが S3 を使う。社内の認証局があり、全サーバーに証明書がある。長期のアクセスキーをなくすには、どうするか。',
  [('社内の認証局をトラストアンカーに登録し、IAM Roles Anywhere で一時的な認証情報を受け取る', '既存の証明書で認証し、期限つきの認証情報を使えます。'), ('アクセスキーを Secrets Manager に置き、30 日ごとに交換する', '長期のキーが残り、Secrets Manager を呼ぶための認証情報も必要です。'), ('EC2 のインスタンスプロファイルを、サーバーに割り当てる', 'EC2 以外のサーバーには割り当てられません。'), ('サーバーごとに IAM ユーザーを作る', '長期のキーが 300 組になります。')]),
  ('GitHub Actions から AWS にデプロイする。リポジトリの設定にあるアクセスキーをなくし、main ブランチからだけ許可したい。どうするか。',
  [('IAM に GitHub の OIDC プロバイダーを登録し、信頼ポリシーで sub を main に限定する', 'ジョブごとのトークンで認証し、リポジトリとブランチで絞れます。'), ('IAM Roles Anywhere のために、証明書をリポジトリに置く', '秘密鍵をリポジトリに置くことになります。'), ('アクセスキーを、暗号化してリポジトリに置く', '長期のキーが残ります。'), ('信頼ポリシーで、GitHub の OIDC の全トークンを許可する', '別の人のリポジトリからも引き受けられてしまいます。')])]),
]
SERVICES = [('idc', 'IAM Identity Center', '社員が会社の ID で、複数のアカウントに入る'), ('cognito', 'Amazon Cognito', 'お客様のサインインと、一時的な AWS の権限の受け渡し'), ('eks', 'EKS Pod Identity', 'Pod ごとに IAM ロールを渡す'), ('sts', 'AWS STS', '期限つきの認証情報を発行する'), ('iam', 'IAM Access Analyzer', '組織の外から使えるリソースと、使われていない権限を見つける'), ('orgs', 'AWS Organizations', 'SCP と RCP で、人とリソースの上限を決める'), ('endpoint', 'VPC エンドポイント', '通ってよい人とリソースを、ポリシーで決める'), ('ci-check', 'AWS Verified Access', '利用者と端末を確かめて、VPN なしで社内アプリに接続させる'), ('iam', 'IAM Roles Anywhere', 'AWS の外のサーバーが、証明書で一時的な認証情報を受け取る')]
SOURCES = [D + x for x in ('singlesignon/latest/userguide/what-is.html|IAM Identity Center の概要', 'cognito/latest/developerguide/cognito-identity.html|Amazon Cognito ID プール', 'eks/latest/userguide/service-accounts.html|EKS：Pod Identity と IRSA の比較', 'eks/latest/userguide/pod-identities.html|EKS Pod Identity のしくみ', 'IAM/latest/UserGuide/confused-deputy.html|IAM：混乱した代理の問題', 'IAM/latest/UserGuide/access_policies_boundaries.html|IAM：アクセス許可の境界', 'IAM/latest/UserGuide/reference_policies_condition-keys.html|IAM：グローバル条件キー', 'organizations/latest/userguide/orgs_manage_policies_rcps.html|Organizations：RCP', 'whitepapers/latest/building-a-data-perimeter-on-aws/perimeter-implementation.html|データ境界の実装', 'verified-access/latest/ug/what-is-verified-access.html|AWS Verified Access の概要', 'rolesanywhere/latest/userguide/introduction.html|IAM Roles Anywhere の概要')]
