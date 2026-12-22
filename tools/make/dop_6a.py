# -*- coding: utf-8 -*-
"""DOP-C02 分野6 その1（タスク 6.1：ID とアクセス管理）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-6a', task='6.1', title='ID とアクセス管理', part_title='分野6 その1', task_ja='大規模な ID とアクセス管理の方法を実装する',
 hero=('鍵を配らず、', '期限つきで許可する'), hero_sub='AWS IAM・IAM Identity Center・AWS STS・IAM Access Analyzer・AWS Organizations・AWS Secrets Manager・IAM Roles Anywhere',
 intro='失敗の理由は、すぐに見つかるようになりました。最後の分野は、セキュリティです。みなと商店グループには、社員 1,900 人と、動いているプログラム 4,300 個があります。長く使えるアクセスキーは 612 個、うち 240 個は、だれのものか分かりません。このデッキでは、人と機械の ID、最小権限、属性での許可、権限の委任、組織の上限、鍵の入れ替えを扱います。',
 how_title='許可は、|だれが・どこまで・いつまで|',
 how=[('1. だれが', 'blue', 'idc:人|会社の ID -> role:機械|ロール', ['人は、会社の ID と MFA で入ります。', '機械は、ロールで一時的な認証情報を使います。', '長く使える鍵は、作りません。']),
      ('2. どこまで', 'purple', 'iam:許可|最小 -> orgs:上限|SCP・RCP', ['使った操作だけに、しぼります。', '属性で決めると、ポリシーが増えません。', '組織の上限で、間違いを止めます。']),
      ('3. いつまで', 'green', 'sts:一時的|1 時間 -> secrets:入れ替え|自動', ['認証情報に、終わりの時刻を付けます。', '残る秘密は、自動で入れ替えます。', '使わない許可は、毎月消します。'])],
 how_note='許可の判定は「明示的な拒否 → 組織の上限（SCP・RCP）→ リソースのポリシー → 許可の境界 → セッションポリシー → ID のポリシー」の全部を見ます。どこかで拒否されたら、断られます。上限のポリシーは、許可を与えません。',
 goal='長く使える鍵、612 個から 3 個', back='7 の間違いを直した構成',
 zones=[('ID', 'blue', 1, ['②idc:Identity Center|社員 1,900 人', '①role:IAM ロール|プログラム 4,300', '①iam:Roles Anywhere|店舗のサーバー']),
        ('許可', 'purple', 1, ['④iam:属性での許可|チームのタグ', '⑤iam:許可の境界|開発チーム', '③iam:Access Analyzer|使わない許可']),
        ('上限と鍵', 'green', 1, ['⑥orgs:SCP・RCP|組織の上限', '⑦secrets:Secrets Manager|自動の入れ替え', '③ci-check:公開の前の検査|広すぎる許可'])],
 links=['a>d', 'b>e', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループの ID と許可の完成図です。左から、ID、許可、上限と鍵です。番号は、このあとのケースの番号と同じです。',
 closing=('鍵の数を減らし、', '期限を短くする'),
 rules=[('長く使える鍵を、作らない', '動く場所ごとに、一時的な認証情報の受け取り方がある'), ('許可は、使った記録から決める', '最初から正しくは書けない。広げず、しぼる'), ('委任するときは、上限も付ける', '自分より強い権限を作れないようにする')],
 next='次は「分野6 その2・セキュリティ制御の自動化」（タスク 6.2）',
 terms={'ID フェデレーション': '別の場所で確かめた ID を使って、AWS に入る方法', '許可セット': 'Identity Center で、アカウントに入ったときの権限を決めるもの', 'SCIM': '利用者とグループの情報を、自動で同期する決まり', 'OIDC': 'トークンで、相手がだれかを確かめる標準のしくみ', '許可の境界': 'IAM のユーザーやロールが持てる権限の、最大の範囲を決めるポリシー', 'ABAC': 'タグなどの属性が合うかどうかで、許可を決める方法', 'RBAC': '仕事の役割ごとに、許可を決める方法', 'RCP': '組織のリソースに対して、使える範囲の上限を決めるポリシー', '混乱した使節の問題': '権限のあるサービスが、第三者にだまされて使われる問題', 'トラストアンカー': 'IAM Roles Anywhere が信頼する、認証局の登録'})
CASES = [
dict(skill='6.1.K1 6.1.4', wrong='プログラムに鍵を渡す', right='動く場所のロールで受け取る',
 need='プログラムから、長く使える鍵をなくし、漏れても短い時間で使えなくしたい',
 L=[('ci-key', '長く使える鍵', '612 個'), ('ci-file', '設定ファイル', ''), ('ci-warn', '!持ち主が不明', '240 個')], Lc=['最も古い鍵は 9 年', '消すのが怖い'],
 R=[('role', '① ロール', ''), ('sts', '1 時間だけ', ''), ('iam', '外は証明書', '')], Rc=['鍵 612 → 3 個', '漏れても 1 時間'],
 prob='プログラムのアクセスキーが 612 個あり、240 個は持ち主が不明で、漏れたと分かっても、止める影響が読めなかった',
 key='「オンプレミスのサーバーから、鍵を置かずに AWS へ」→ IAM Roles Anywhere（X.509 証明書）',
 kw=('EKS の Pod ごとに、違う権限を付けたい', 'EKS Pod Identity（または IRSA）', 'EC2 の認証情報は、IMDSv2 を必須にして守る'),
 story='障害の原因は、9 分で見つかるようになりました。ある晩、GuardDuty が「見慣れない国からの API 呼び出し」を知らせます。使われた鍵は、7 年前に作られたものでした。止めれば、どのプログラムが止まるのか。だれにも分かりません。',
 fig=dict(title='|動く場所|ごとに、ロールを受け取る',
  groups=[('n', 'AWS の中', 0, 0, 0, 1), ('n', '一時的な認証情報', 2, 0, 3, 2)],
  nodes=dict(a=('ec2', 'EC2・ECS・Lambda', '', 0, 0), b=('eks', 'EKS の Pod', '', 0, 1), c=('onprem', '店舗のサーバー', '380 台', 0, 2), a1=('role', '実行のロール', '', 1, 0), b1=('role', 'Pod Identity', '', 1, 1), c1=('iam', 'Roles Anywhere', '証明書', 1, 2), s=('sts', 'STS', '1〜12 時間', 2, 1), t=('ci-tool', '外の CI', 'OIDC', 2, 2), u=('iam', '許可を確かめる', '', 3, 1), o=('orgs', '鍵を作らせない', 'SCP', 2, 0), r=('ci-list', '残りの鍵', '最後に使った日', 3, 0), z=('s3', '使うもの', '', 4, 1), g=('guardduty', '外での利用', '検知', 4, 0), l=('cloudtrail', 'だれの代わりか', '', 4, 2)),
  edges=[('a', 'a1', None, ''), ('b', 'b1', 1, ''), ('c', 'c1', 2, ''), ('a1', 's', None, ''), ('b1', 's', None, ''), ('c1', 's', None, ''), ('t', 's', 3, ''), ('s', 'u', 4, ''), ('u', 'z', None, ''), ('u', 'l', None, ''), ('r', 'g', 5, '')],
  steps=['AWS の中では、サービスのロールを使います。鍵を置く必要はありません。', '店舗のサーバーは、会社の認証局の証明書で確かめます。', 'GitHub Actions などの外の CI は、OIDC のトークンで確かめます。', 'どれも、短い時間で終わる認証情報を受け取ります。', '残った鍵は、最後に使った日を見て、止めてから消します。']),
 code=dict(title='|店舗のサーバー|だけが使えるロール', sec='IAM ・ Roles Anywhere 用の信頼ポリシー', cap='決めた認証局の、店舗の部署の証明書だけを信頼するもの', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [ {
    "Effect": "Allow",
    "Principal": { "Service": "rolesanywhere.amazonaws.com" },
    "Action": [ "sts:AssumeRole", "sts:TagSession",
                "sts:SetSourceIdentity" ],
    "Condition": {
      "StringEquals": {
        "aws:PrincipalTag/x509Subject/OU": "store-servers"
      },
      "ArnEquals": {
        "aws:SourceArn":
          "arn:aws:rolesanywhere:…:trust-anchor/0a1b-…"
      }
    }
  } ]
}''', marks=[(5, 'rolesanywhere', 'このサービスを通して、証明書を確かめた相手だけです。'), (10, 'x509Subject', '証明書の中の部署の名前です。書かなければ、同じ認証局の全部の証明書が使えます。'), (13, 'SourceArn', '決めたトラストアンカーに限ります。')], note='サーバーの側は、認証情報ヘルパーを AWS の設定ファイルの credential_process に書きます。'),
 table=dict(title='機械の ID を、|動く場所|で選ぶ', cols=['動く場所', '使うもの', '確かめ方'], rows=[('EC2', 'インスタンスプロファイル', 'IMDSv2 を必須に'), ('ECS・Lambda', 'タスクロール・実行ロール', 'サービスが渡す'), ('EKS の Pod', 'EKS Pod Identity・IRSA', 'サービスアカウント'), ('オンプレミス', 'IAM Roles Anywhere', 'X.509 証明書'), ('外の CI・ほかのクラウド', 'OIDC のフェデレーション', 'トークンの sub と aud')], hi=3),
 quiz=[('オンプレミスの 380 台のサーバーで動くプログラムが、S3 と SQS を使う。今は、IAM ユーザーのアクセスキーを置いている。会社には認証局がある。長く使える鍵をなくすには、どうするか。',
  [('IAM Roles Anywhere に認証局を登録し、サーバーの証明書で一時的な認証情報を受け取る', '証明書で確かめ、期限のある認証情報を使えます。'), ('アクセスキーを、90 日ごとに手で入れ替える', '長く使える鍵が、残ります。'), ('アクセスキーを、暗号化したファイルに置く', '鍵は残り、復号の鍵も要ります。'), ('全台で、1 つの IAM ユーザーを共有する', '漏れたときの影響が広がり、だれかも分かりません。')]),
  ('EKS のクラスターで、注文の Pod だけに DynamoDB の表を許可したい。同じノードには、ほかの Pod も動く。どうするか。',
  [('EKS Pod Identity で、注文のサービスアカウントに専用のロールを結び付ける', 'Pod ごとに、別の権限を渡せます。'), ('ノードのロールに、DynamoDB の権限を付ける', '同じノードの全部の Pod が、使えてしまいます。'), ('アクセスキーを ConfigMap に書く', '長く使える鍵が、読める形で残ります。'), ('Pod ごとに、ノードのグループを分ける', '費用と管理が増えます。')])]),

dict(skill='6.1.K2 6.1.4', wrong='アカウントごとにユーザーを作る', right='会社の ID で 1 か所から入る',
 need='社員が、会社の ID と MFA で入り、辞めた日に全部の権限がなくなるようにしたい',
 L=[('iam', 'IAM ユーザー', '65 か所'), ('users', '1,900 人', ''), ('ci-warn', '退職者 31 人', '')], Lc=['パスワードが 9 個', '消し忘れ'],
 R=[('idc', '② 1 つの入口', ''), ('ci-check', 'MFA', ''), ('ci-loop', '自動の同期', '')], Rc=['退職から 40 分で停止', 'IAM ユーザー 2 人'],
 prob='退職した 31 人の IAM ユーザーが、いくつかのアカウントに残り、そのうち 2 人は退職の後にも入っていた',
 key='「既にある会社の ID で、複数のアカウントに」→ IAM Identity Center ＋ 外部の IdP（SAML と SCIM）',
 kw=('アプリの利用者（客）のログイン', 'Amazon Cognito', '社員が AWS に入るのは Identity Center'),
 story='プログラムの鍵は、3 個まで減りました。次は、人です。65 のアカウントには、それぞれに IAM ユーザーがありました。1 人が 9 個のパスワードを持つこともあります。監査で名簿と比べると、退職した 31 人の名前が、まだ残っていました。',
 fig=dict(title='|人の出入り|に、権限が付いていく',
  groups=[('acct', 'Identity Center（委任管理者）', 1, 0, 3, 2)],
  nodes=dict(h=('users', '人事の名簿', '', 0, 0), i=('ci-key', '会社の IdP', 'MFA', 0, 1), s=('ci-loop', 'SCIM の同期', '', 1, 0), g=('idc', 'グループ', '12 個', 1, 1), p=('ci-list', '許可セット', '仕事ごと', 2, 1), t=('sts', '8 時間まで', '', 2, 2), a=('ci-check', '割り当て', '65 アカウント', 3, 1), x=('cloudtrail', 'だれが', '名前つき', 3, 2), r=('role', '開発', '書き込める', 4, 0), v=('role', '本番', '読むだけ', 4, 1), e=('role', '緊急', '承認つき', 4, 2), c=('cloudshell', 'aws sso login', 'CLI も同じ', 1, 2), n=('cfn', '許可セットの正本', '', 2, 0)),
  edges=[('h', 's', None, ''), ('i', 'g', 1, ''), ('s', 'g', None, ''), ('g', 'p', 2, ''), ('n', 'p', None, ''), ('p', 'a', 3, ''), ('p', 't', None, ''), ('a', 'r', None, ''), ('a', 'v', 4, ''), ('a', 'e', None, ''), ('a', 'x', 5, '')],
  steps=['会社の IdP で、MFA を含めて本人を確かめます。', '利用者とグループは、SCIM で自動で同期します。', 'グループに、許可セットとアカウントを割り当てます。', '本番は読むだけです。書く必要があるときは、期限つきで承認します。', '記録には、社員の名前が残ります。退職すると、IdP で止めるだけで入れなくなります。']),
 code=dict(title='|グループと役割|を、コードで割り当てる', sec='AWS CloudFormation ・ IAM Identity Center', cap='本番を読むだけの許可セットを、グループに割り当てるもの', lang='yaml',
  src='''ProdRead:
  Type: AWS::SSO::PermissionSet
  Properties:
    InstanceArn: !Ref IdcArn
    Name: ProdReadOnly
    SessionDuration: PT4H
    ManagedPolicies:
      - arn:aws:iam::aws:policy/job-function/ViewOnlyAccess
    PermissionsBoundary:
      CustomerManagedPolicyReference: { Name: people-boundary }
    InlinePolicy:
      Version: "2012-10-17"
      Statement:
        - Effect: Deny
          Action: [ "secretsmanager:GetSecretValue", "s3:GetObject" ]
          Resource: "*"
Assign:
  Type: AWS::SSO::Assignment
  Properties: { InstanceArn: !Ref IdcArn, PermissionSetArn:
    !GetAtt ProdRead.PermissionSetArn, PrincipalType: GROUP,
    PrincipalId: !Ref Devs, TargetType: AWS_ACCOUNT, TargetId: !Ref Prod }''', marks=[(6, 'PT4H', '画面に入ってから 4 時間で切れます。最長は 12 時間です。'), (10, 'boundary', '各アカウントに、同じ名前のポリシーを先に配っておきます。'), (20, 'GROUP', '人ではなく、グループに割り当てます。異動しても、割り当ては変えません。')]),
 table=dict(title='人が入る方法を、|相手|で選ぶ', cols=['相手', '使うもの', '要点'], rows=[('社員（複数のアカウント）', 'IAM Identity Center', '会社の IdP・SCIM・許可セット'), ('社員（1 つだけ・特別な条件）', 'IAM の SAML・OIDC プロバイダー', 'アカウントごとに設定'), ('アプリの客', 'Amazon Cognito', 'ユーザープールと ID プール'), ('別の会社', 'クロスアカウントロール', '外部 ID で確かめる'), ('非常のとき', '緊急用の IAM ユーザー', 'MFA・使ったら通知')], hi=0),
 quiz=[('Organizations の 65 アカウントに、社員 1,900 人が、会社の IdP（SAML 2.0 と SCIM に対応）で入る。退職したら、すぐに入れなくしたい。管理の手間を最も少なくするには、どうするか。',
  [('IAM Identity Center に IdP をつなぎ、SCIM で同期したグループに許可セットを割り当てる', '1 か所の設定で、全部のアカウントに効きます。'), ('各アカウントに、SAML プロバイダーとロールを作る', '動きますが、65 か所の管理が残ります。'), ('各アカウントに、IAM ユーザーを作る', '退職のたびに、65 か所で消します。'), ('Cognito のユーザープールに、社員を登録する', 'アプリの利用者のためのもので、アカウントの入口には向きません。')]),
  ('監視の会社に、自分のアカウントのロールを引き受けてもらう。その会社は、多くの客に同じしくみを使っている。ほかの客の立場で、自分のロールを使われるのを防ぐには、どうするか。',
  [('ロールの信頼ポリシーに、その会社が客ごとに決めた外部 ID（sts:ExternalId）の条件を付ける', '混乱した使節の問題を防ぎます。'), ('その会社に、IAM ユーザーの鍵を渡す', '長く使える鍵が、外に出ます。'), ('MFA の条件を付ける', '相手はプログラムなので、MFA を使えません。'), ('ロールの名前を、分かりにくくする', '名前を知られたら、防げません。')])]),

dict(skill='6.1.1', wrong='広く許可してから考える', right='使った記録から許可を決める',
 need='実際に使う操作だけに許可をしぼり、広い許可が入るのを、公開の前に止めたい',
 L=[('iam', '全部を許可', '「*」'), ('ci-list', '使ったのは 11', '1,400 のうち'), ('ci-warn', 'しぼれない', '')], Lc=['ロール 2,100 個', '管理者は 340 個'],
 R=[('cloudtrail', '③ 90 日の記録', ''), ('iam', '案を作る', ''), ('codebuild', '公開の前に検査', '')], Rc=['管理者 340 → 9 個', '月 60 個を整理'],
 prob='急いで作ったロール 340 個が管理者の権限のままで、使わなくなった 800 個のロールも、怖くて消せずに残っていた',
 key='「実際の利用から、最小権限のポリシーを作る」→ IAM Access Analyzer のポリシー生成（CloudTrail の記録）',
 kw=('使われていないロール・鍵・許可を、組織で見つける', 'IAM Access Analyzer の未使用アクセスの分析', '新しい許可を増やす変更は、カスタムポリシーチェックで断る'),
 story='入口は 1 つになりました。では、入った後に何ができるのでしょう。「とりあえず動くように」と作られたロールを調べると、340 個が管理者の権限でした。ある画像の処理は、1,400 の操作を許されていて、使っていたのは 11 個だけでした。',
 fig=dict(title='|作る前・動いた後・使わない分|',
  groups=[('n', '公開の前', 0, 0, 1, 2), ('n', '動いた後', 2, 0, 3, 2)],
  nodes=dict(d=('ci-code', 'ポリシーの変更', '', 0, 1), v=('ci-check', '書き方の検査', '', 1, 0), n=('ci-warn', '新しい許可か', '増えたら承認', 1, 1), p=('ci-warn', '公開になるか', '断る', 1, 2), c=('cloudtrail', '使った記録', '90 日', 2, 0), g=('iam', 'ポリシーの案', '11 の操作', 3, 0), u=('iam', '使わない許可', '組織で', 2, 1), r=('ci-list', '毎月の一覧', '持ち主へ', 3, 1), x=('ci-loop', '止めて 30 日', '戻せる', 4, 1), z=('ci-check', '消す', '', 4, 2), e=('iam', '外への公開', '', 2, 2), s=('securityhub', '直す仕事', '', 3, 2), k=('ci-branch', '正本に反映', '', 4, 0)),
  edges=[('d', 'v', None, ''), ('d', 'n', 1, ''), ('d', 'p', None, ''), ('n', 'u', None, ''), ('c', 'g', 2, ''), ('g', 'k', None, ''), ('u', 'r', 3, ''), ('r', 'x', 4, ''), ('x', 'z', None, ''), ('e', 's', 5, '')],
  steps=['公開の前に、前のポリシーと比べます。許可が増えるときだけ、人が確かめます。', '動いた後は、90 日の記録から、使った操作だけの案を作ります。', '使われていないロールと許可を、組織でまとめて見つけます。', '消す前に、許可を外して 30 日待ちます。困る人がいれば、すぐに戻せます。', '外から使えるリソースも、同時に見つけます。']),
 code=dict(title='|許可が増えたら|、止める', sec='シェル ・ IAM Access Analyzer のカスタムポリシーチェック', cap='CodeBuild で、ポリシーの変更を検査するもの', lang='bash',
  src='''# 1. 書き方の問題を調べる
aws accessanalyzer validate-policy \\
  --policy-type IDENTITY_POLICY \\
  --policy-document file://new.json \\
  --query 'findings[?findingType==`ERROR`||
    findingType==`SECURITY_WARNING`].[issueCode,findingDetails]'

# 2. 前より許可が増えていないか
R=$(aws accessanalyzer check-no-new-access \\
  --policy-type IDENTITY_POLICY \\
  --existing-policy-document file://old.json \\
  --new-policy-document file://new.json \\
  --query result --output text)
[ "$R" = PASS ] || echo "許可が増えます。承認が必要です"

# 3. 使ってはいけない操作が、入っていないか
aws accessanalyzer check-access-not-granted \\
  --policy-type IDENTITY_POLICY \\
  --policy-document file://new.json \\
  --access '[{"actions":["iam:CreateAccessKey",
    "iam:PassRole","s3:DeleteBucket"]}]' ''', marks=[(6, 'WARNING', '「*」への PassRole のような、危ない書き方を見つけます。'), (9, 'no-new-access', '文字ではなく、許可の意味で比べます。'), (20, 'CreateAccessKey', '組織で決めた、危ない操作の一覧です。')]),
 table=dict(title='最小権限の道具を、|時期|で使い分ける', cols=['時期', '道具', '分かること'], rows=[('書くとき', 'validate-policy', '間違いと、危ない書き方'), ('公開の前', 'check-no-new-access', '許可が増えるか'), ('動いた後', 'ポリシー生成', '使った操作の案'), ('毎月', '未使用アクセスの分析', '使わないロール・鍵・許可'), ('いつも', '外部アクセスの分析', '外から使えるリソース')], hi=1),
 quiz=[('動いているアプリのロールに、AdministratorAccess が付いている。アプリを止めずに、実際に使う操作だけのポリシーに変えたい。CloudTrail は 1 年分ある。どうするか。',
  [('IAM Access Analyzer のポリシー生成で、CloudTrail の記録から案を作り、確かめてから替える', '使った操作から、最小の案を作れます。'), ('権限を全部外し、エラーのたびに足す', 'アプリが、何度も止まります。'), ('AWS マネージドポリシーの PowerUserAccess に替える', 'まだ、とても広い許可です。'), ('Trusted Advisor の結果から、操作の一覧を作る', '使った操作の一覧は、出ません。')]),
  ('IaC のパイプラインで、IAM ポリシーの変更が「前より広い許可」になるときだけ、止めて承認を求めたい。どうするか。',
  [('IAM Access Analyzer の check-no-new-access を、ビルドの段で実行する', '新しいポリシーが、前より許可を増やすかを判定します。'), ('ポリシーの文字数を比べる', '長さでは、許可の広さは分かりません。'), ('公開の後に、Config で調べる', '公開の前に、止められません。'), ('全部の変更を、手で確かめる', '見落としが起き、時間もかかります。')])]),

dict(skill='6.1.2', wrong='チームごとにポリシーを作る', right='タグが合うかで決める',
 need='チームやプロジェクトが増えても、ポリシーを書き足さずに、自分の物だけを使わせたい',
 L=[('users', '86 チーム', ''), ('iam', 'ポリシー 410 個', ''), ('ci-warn', '新チームは 6 日待ち', '')], Lc=['似た内容の写し', '1 文字違いの事故'],
 R=[('idc', '④ 人のタグ', ''), ('iam', '1 つのポリシー', ''), ('ec2', '物のタグ', '')], Rc=['ポリシー 410 → 7', '新チームは当日'],
 prob='チームごとに写したポリシーが 410 個になり、写し間違いで、隣のチームの本番の表を消せる状態になっていた',
 key='「チームが増えても、ポリシーを変えない」→ ABAC（aws:PrincipalTag と aws:ResourceTag の比較）',
 kw=('同じ許可セットで、部署ごとに違う範囲を', 'Identity Center の「アクセス制御の属性」', 'タグを変える権限も、一緒にしぼる'),
 story='使わない許可は、毎月減っています。しかし、ポリシーの数は減りません。新しいチームができるたびに、前のチームのポリシーを写し、名前を書き換えるからです。410 個の中に、1 つだけ名前の直し忘れがありました。隣のチームの本番の表を、消せる状態でした。',
 fig=dict(title='|人のタグ|と、|物のタグ|を比べる',
  groups=[('n', '1 つのポリシー', 2, 0, 2, 2)],
  nodes=dict(i=('ci-key', '会社の IdP', '部署の情報', 0, 1), a=('users', '注文チーム', 'team=order', 1, 0), b=('users', '在庫チーム', 'team=stock', 1, 2), s=('sts', 'セッションタグ', '', 1, 1), c1=('ci-check', '同じなら許可', '', 2, 0), c2=('ci-tool', '作るときに付ける', '', 2, 1), c3=('ci-warn', '付け替えは拒否', '', 2, 2), r1=('dynamodb', '注文の表', 'team=order', 3, 0), r2=('dynamodb', '在庫の表', 'team=stock', 3, 2), n=('ec2', '新しい物', 'タグが必須', 3, 1), g=('orgs', 'タグポリシー', '値をそろえる', 4, 1), v=('config', 'タグの確認', '', 4, 2), l=('cloudtrail', 'タグつきの記録', '', 4, 0)),
  edges=[('i', 's', 1, ''), ('s', 'a', None, ''), ('s', 'b', None, ''), ('a', 'c1', 2, ''), ('c1', 'r1', None, ''), ('b', 'c3', None, ''), ('c3', 'r2', 4, 'bad'), ('c2', 'n', 3, ''), ('n', 'g', 5, ''), ('r2', 'v', None, ''), ('r1', 'l', None, '')],
  steps=['会社の IdP の部署の情報が、入るときにタグとして付きます。', '人のタグと物のタグが同じなら、許可します。', '新しく作る物には、自分のチームのタグを必ず付けます。', 'タグの付け替えは断ります。できると、他のチームの物を自分の物にできます。', 'タグの値は、組織の決まりでそろえます。']),
 code=dict(title='|1 つのポリシー|で、86 チームを扱う', sec='IAM ・ 属性ベースのポリシー', cap='自分のチームの物だけを使い、タグの付け替えを断るもの', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [
  { "Sid": "UseOwn", "Effect": "Allow",
    "Action": [ "ec2:StartInstances", "ec2:StopInstances",
                "ec2:TerminateInstances" ],
    "Resource": "arn:aws:ec2:*:*:instance/*",
    "Condition": { "StringEquals": {
      "aws:ResourceTag/team": "${aws:PrincipalTag/team}" } } },
  { "Sid": "CreateWithTag", "Effect": "Allow",
    "Action": [ "secretsmanager:CreateSecret",
                "secretsmanager:TagResource" ],
    "Resource": "*",
    "Condition": { "StringEquals": {
      "aws:RequestTag/team": "${aws:PrincipalTag/team}" } } },
  { "Sid": "KeepTag", "Effect": "Deny",
    "Action": [ "ec2:CreateTags", "ec2:DeleteTags",
                "secretsmanager:UntagResource" ],
    "Resource": "*",
    "Condition": {
      "ForAnyValue:StringEquals": { "aws:TagKeys": "team" },
      "StringNotEquals": { "ec2:CreateAction": "RunInstances" } } }
] }''', marks=[(7, 'PrincipalTag', '使う人のタグの値が、その場で入ります。'), (13, 'RequestTag', '作るときに付けるタグです。自分のチームの値でなければ、作れません。'), (19, 'TagKeys', 'team の付け替えと削除を断ります。')]),
 table=dict(title='RBAC と ABAC を、|変わるもの|で選ぶ', cols=['見る点', 'RBAC（役割）', 'ABAC（属性）'], rows=[('許可の決め方', '仕事の役割ごとにポリシー', 'タグが合うかどうか'), ('チームが増えたら', 'ポリシーを足す', '変えない'), ('向く場面', '役割が少なく、変わらない', 'チームと物が増え続ける'), ('大事な前提', '役割の見直し', 'タグの正しさと、変更の制限'), ('注意', 'ポリシーの数が増える', 'タグの条件に未対応の操作がある')], hi=1),
 quiz=[('プロジェクトが毎月増える。社員は、自分のプロジェクトの EC2 だけを操作できるようにしたい。プロジェクトが増えても、IAM ポリシーは変えたくない。どうするか。',
  [('人と EC2 に project のタグを付け、aws:ResourceTag と aws:PrincipalTag が同じときに許可する', '新しいプロジェクトは、タグを付けるだけです。'), ('プロジェクトごとに、ロールとポリシーを作る', '増えるたびに、書き足します。'), ('インスタンスの ID を、ポリシーに並べる', '台が替わるたびに、変えます。'), ('プロジェクトごとに、リージョンを分ける', '許可の問題は、残ります。')]),
  ('ABAC を入れた後、ある開発者が、他のチームの EC2 のタグを自分のチームの値に変えて、停止できてしまった。どう直すか。',
  [('許可に使うタグの付け替えと削除を、拒否する文を足す', '許可の材料になる値を、変えられなくします。'), ('EC2 の停止を、全員に禁止する', '必要な仕事も、できなくなります。'), ('タグの名前を、長くする', '付け替えは、防げません。'), ('CloudTrail を有効にする', '記録は残りますが、防げません。')])]),

dict(skill='6.1.K3 6.1.1', wrong='ロールの作成を中央だけで行う', right='許可の境界を付けて任せる',
 need='開発チームが自分でロールを作れるようにし、自分より強い権限は作れないようにしたい',
 L=[('users', '申請', ''), ('iam', '中央の 3 人', ''), ('ci-warn', '9 日待ち', '')], Lc=['月 240 件', '急ぎは共用のロール'],
 R=[('iam', '⑤ 境界つき', ''), ('ci-check', '自分で作成', ''), ('ci-warn', '強い権限は無効', '')], Rc=['待ち時間 0 日', '昇格 0 件'],
 prob='ロールの作成を 3 人だけで行っていて 9 日待ちになり、待てないチームが、強い権限の共用のロールを使い回していた',
 key='「開発者にロールの作成を任せる。権限の昇格は防ぐ」→ 許可の境界を付けることを条件にした委任',
 kw=('ロールは許可しているのに、断られる', '許可の境界と、ID のポリシーの両方にあるものだけが有効', '境界は、許可を与えない。リソースのポリシーとの関係に注意'),
 story='ポリシーは 7 つにまとまりました。残るのは、プログラムのロールです。新しい関数を作るたびに、専用のロールが要ります。作れるのは、中央の 3 人だけです。9 日待ちの列ができ、待てないチームは、前に作った強いロールを使い回していました。',
 fig=dict(title='|境界|を付けたロールだけを、作れる',
  groups=[('acct', '開発チームのアカウント', 1, 0, 3, 2)],
  nodes=dict(d=('users', '開発者', '', 0, 1), p=('codepipeline', 'パイプライン', '', 0, 0), c=('iam', 'ロールを作る', '', 1, 1), o1=('ci-check', '境界あり', '', 2, 0), o2=('ci-warn', '境界なし', '断られる', 2, 2), r=('role', '新しいロール', '', 3, 0), b=('iam', '許可の境界', '最大の範囲', 2, 1), e=('ci-split', '重なる所だけ', '有効な許可', 3, 1), n=('ci-warn', '境界を外す', '断られる', 3, 2), l=('lambda', '新しい関数', '', 4, 0), s=('orgs', 'SCP', '全体の上限', 4, 1), m=('config', '境界の確認', '毎日', 4, 2), g=('ci-doc', '決めた名前', 'app-*', 1, 0)),
  edges=[('d', 'c', 1, ''), ('p', 'c', None, ''), ('c', 'o1', 2, ''), ('c', 'o2', 3, 'bad'), ('c', 'g', None, ''), ('o1', 'r', None, ''), ('b', 'e', 4, ''), ('r', 'l', None, ''), ('e', 's', None, ''), ('n', 'm', 5, '')],
  steps=['開発者が、自分でロールを作ります。', '決めた境界を付ければ、作れます。', '付けなければ、作ること自体が断られます。', '実際に使えるのは、境界とポリシーの両方で許可したものだけです。管理者の権限を付けても、境界を超えません。', '境界を外す、境界の中身を変える操作も断ります。']),
 code=dict(title='|境界を条件|に、作成を任せる', sec='IAM ・ 開発者に付けるポリシー', cap='境界つきのロールだけを作れ、境界は変えられないもの', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [
  { "Sid": "MakeWithBoundary", "Effect": "Allow",
    "Action": [ "iam:CreateRole", "iam:PutRolePolicy",
      "iam:AttachRolePolicy", "iam:PutRolePermissionsBoundary" ],
    "Resource": "arn:aws:iam::111122223333:role/app-*",
    "Condition": { "StringEquals": { "iam:PermissionsBoundary":
      "arn:aws:iam::111122223333:policy/dev-boundary" } } },
  { "Sid": "PassOnlyToRuntime", "Effect": "Allow",
    "Action": "iam:PassRole",
    "Resource": "arn:aws:iam::111122223333:role/app-*",
    "Condition": { "StringEquals": { "iam:PassedToService":
      [ "lambda.amazonaws.com", "ecs-tasks.amazonaws.com" ] } } },
  { "Sid": "NoBoundaryChange", "Effect": "Deny",
    "Action": [ "iam:DeleteRolePermissionsBoundary",
      "iam:CreatePolicyVersion", "iam:SetDefaultPolicyVersion",
      "iam:DeletePolicy", "iam:DeletePolicyVersion" ],
    "Resource": [
      "arn:aws:iam::111122223333:policy/dev-boundary",
      "arn:aws:iam::111122223333:role/*" ] }
] }''', marks=[(6, 'PermissionsBoundary', 'この境界が付いているときだけ、作成と権限の追加ができます。'), (11, 'PassedToService', 'ロールを渡せる相手を、関数とコンテナに限ります。'), (18, 'dev-boundary', '境界の中身を変えられると、守りがなくなります。必ず断ります。')], note='dev-boundary の中にも、同じ 3 つの決まりを入れます。作ったロールから、さらに強いロールを作るのを防ぎます。'),
 table=dict(title='権限の上限を、|かかる相手|で分ける', cols=['上限', 'かかる相手', '決める人'], rows=[('SCP', 'アカウントの全部のプリンシパル', '組織の管理者'), ('RCP', '組織のリソース', '組織の管理者'), ('許可の境界', '1 つのユーザーかロール', 'アカウントの管理者'), ('セッションポリシー', '1 回のセッション', '引き受ける人'), ('VPC エンドポイントポリシー', 'その入口を通る要求', 'ネットワークの担当')], hi=2),
 quiz=[('開発者が、Lambda のためのロールを自分で作れるようにしたい。ただし、開発者も、作ったロールも、IAM の管理や請求の操作はできないようにする。どうするか。',
  [('許可の境界を作り、それを付けることを条件に、iam:CreateRole などを許可する', '作ったロールの最大の範囲が決まります。'), ('開発者に IAMFullAccess を付け、決まりを文書で伝える', '自分で、管理者の権限を作れます。'), ('ロールの作成を、中央のチームだけで行う', '安全でも、任せることができません。'), ('SCP で、iam:CreateRole を全部拒否する', 'だれも、ロールを作れなくなります。')]),
  ('ロールの ID ポリシーは s3:* を許可し、許可の境界は s3:GetObject と logs:* を許可している。このロールで、s3:PutObject と logs:PutLogEvents を呼ぶとどうなるか。ほかのポリシーはない。',
  [('どちらも断られる', 'PutObject は境界になく、PutLogEvents は ID ポリシーにありません。両方にあるものだけが有効です。'), ('PutObject だけ、許可される', '境界にないので、断られます。'), ('PutLogEvents だけ、許可される', '境界は、許可を与えません。'), ('どちらも許可される', '足し合わせるのではなく、重なる所だけです。')])]),

dict(skill='6.1.K4 6.1.1', wrong='自分の側の許可だけをしぼる', right='組織の外との境目を決める',
 need='社員やプログラムが間違えても、データが組織の外に出ない上限を作りたい',
 L=[('s3', '外に公開', ''), ('ci-key', '外の人の鍵', ''), ('ci-warn', '!持ち出し', '')], Lc=['SCP では防げない', '4,800 個を手で確認'],
 R=[('orgs', '⑥ SCP', '人の上限'), ('orgs', 'RCP', '物の上限'), ('endpoint', '通り道', '')], Rc=['外からの利用 0', '例外は 6 件だけ'],
 prob='バケットのポリシーに外のアカウントを書いた 1 行で、名簿が外から読めた。SCP は、外の人の操作を止められなかった',
 key='「組織の外のプリンシパルに、S3 を使わせない。全アカウントで」→ リソースコントロールポリシー（RCP）',
 kw=('全アカウントで、決めたリージョン以外を使わせない', 'SCP（aws:RequestedRegion）', 'SCP と RCP は、管理アカウントには効かない'),
 story='ロールの作成は、安心して任せられるようになりました。ところが、別の所に穴がありました。あるチームが、取引先に写真を渡すために、バケットのポリシーに 1 行を足します。アカウントの番号を 1 桁間違えていました。知らない会社が、名簿を読める状態になりました。',
 fig=dict(title='|人・物・通り道|の 3 つで囲む',
  groups=[('acct', 'みなと商店の組織', 1, 0, 3, 2)],
  nodes=dict(x=('users', '外の人', '', 0, 1), y=('ci-key', '持ち込んだ鍵', '外の会社の', 0, 2), r=('orgs', 'RCP', '物の上限', 1, 1), s=('s3', 'バケット', '4,800 個', 2, 1), p=('role', '社員とロール', '', 2, 0), c=('orgs', 'SCP', '人の上限', 3, 0), v=('endpoint', 'エンドポイント', '通り道', 2, 2), o=('s3', '外のバケット', '持ち出し', 4, 0), w=('ci-check', 'AWS のサービス', '例外', 3, 1), e=('ci-list', '決めた取引先', '6 件', 4, 1), t=('ci-loop', '1 つの OU で試す', '', 3, 2), l=('iam', '外部アクセス', '先に調べる', 4, 2)),
  edges=[('x', 'r', 1, 'bad'), ('r', 's', None, ''), ('p', 's', None, ''), ('p', 'c', 2, ''), ('c', 'o', None, 'bad'), ('y', 'v', 3, 'bad'), ('w', 's', 4, ''), ('e', 'w', None, ''), ('l', 't', 5, '')],
  steps=['RCP で、組織の外の人が、組織の物を使うのを断ります。バケットのポリシーが間違っていても効きます。', 'SCP で、組織の人が、外の物に書き込むのを断ります。', 'エンドポイントのポリシーで、外の会社の鍵が社内から使われるのを断ります。', 'AWS のサービスと、決めた取引先は、例外として通します。', '先に外からの利用を調べ、1 つの OU で試してから広げます。']),
 code=dict(title='|組織の外|からの利用を断る', sec='AWS Organizations ・ リソースコントロールポリシー', cap='組織の人・AWS のサービス・決めた取引先以外を断るもの', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [ {
    "Sid": "OnlyMyOrg",
    "Effect": "Deny",
    "Principal": "*",
    "Action": [ "s3:*", "sqs:*", "kms:*", "secretsmanager:*" ],
    "Resource": "*",
    "Condition": {
      "StringNotEqualsIfExists": {
        "aws:PrincipalOrgID": "o-minato0001",
        "aws:PrincipalAccount": [ "444455556666" ],
        "aws:ResourceTag/share": "partner"
      },
      "BoolIfExists": { "aws:PrincipalIsAWSService": "false" }
    }
  } ]
}''', marks=[(6, '*', '物の側の決まりなので、外の人にも効きます。SCP は、自分の組織の人だけです。'), (12, '444455556666', '取引先のアカウントです。例外は、ここに並べます。'), (15, 'AWSService', 'CloudTrail などの AWS のサービスが書き込むのは、止めません。')]),
 table=dict(title='組織の上限を、|止めたいこと|で選ぶ', cols=['止めたいこと', '使うもの', '条件の例'], rows=[('決めたリージョン以外の利用', 'SCP', 'aws:RequestedRegion'), ('外の人が、組織の物を使う', 'RCP', 'aws:PrincipalOrgID'), ('組織の人が、外の物に書く', 'SCP・エンドポイント', 'aws:ResourceOrgID'), ('会社の外からの操作', 'SCP', 'aws:SourceIp・aws:SourceVpce'), ('サービスの望ましい設定', '宣言型ポリシー', 'IMDSv2 の既定・公開の禁止')], hi=1),
 quiz=[('組織の全部の S3 バケットで、バケットポリシーの内容に関係なく、組織の外のプリンシパルの利用を断りたい。AWS のサービスの書き込みは続ける。運用の手間を最も少なくするには、どうするか。',
  [('RCP で、aws:PrincipalOrgID が自分の組織でない要求を断り、AWS のサービスを例外にする', '全アカウントのリソースに、中央から効きます。'), ('SCP で、同じ条件の拒否を書く', 'SCP は、組織の外のプリンシパルには効きません。'), ('全部のバケットポリシーに、拒否の文を足す', '数が多く、後から消されることもあります。'), ('CloudTrail で、外からの利用を毎日調べる', '見つけるだけで、断れません。')]),
  ('メンバーアカウントの管理者ロールは AdministratorAccess を持つが、ap-south-1 での EC2 の起動が「explicit deny in a service control policy」で断られた。このアカウントだけで起動が必要である。どうするか。',
  [('組織の管理者が、SCP の条件で、このアカウント（または専用の OU）を例外にする', 'SCP の拒否は、アカウントの中の許可では越えられません。'), ('ロールに、ec2:RunInstances の許可を足す', '許可は、既にあります。拒否が優先します。'), ('許可の境界を外す', '拒否したのは、SCP です。'), ('ルートユーザーで起動する', 'メンバーアカウントのルートにも、SCP は効きます。')])]),

dict(skill='6.1.3', wrong='年 1 回、手で入れ替える', right='自動で交互に入れ替える',
 need='なくせない秘密を、アプリを止めずに、自動で短い間隔で入れ替えたい',
 L=[('ci-doc', '手順書 48 行', ''), ('users', '深夜の作業', '年 1 回'), ('ci-warn', '更新の漏れ', '')], Lc=['入れ替えのたびに停止', '3 年同じものも'],
 R=[('secrets', '⑦ 30 日ごと', ''), ('ci-split', '2 人を交互に', ''), ('ci-loop', '失敗したら読み直す', '')], Rc=['停止 0 分', '外の会社の鍵も'],
 prob='DB のパスワードの入れ替えを年 1 回の深夜に手で行い、更新の漏れた 1 つのバッチが、翌朝の請求を止めた',
 key='「DB の認証情報を、停止なしで自動の入れ替え」→ Secrets Manager の交互ユーザーのローテーション',
 kw=('RDS・Aurora のマスターパスワードを、関数なしで管理', 'マネージドの統合（ManageMasterUserPassword）', 'Parameter Store の SecureString には、自動の入れ替えがない'),
 story='組織の境目も、守られました。最後に残ったのは、ロールにできない秘密です。DB のパスワードと、外の会社の API キーです。年 1 回の深夜、手順書を見ながら入れ替えます。昨年は、1 つのバッチの設定を直し忘れ、翌朝の請求が全部止まりました。',
 fig=dict(title='|2 人の利用者|を、交互に入れ替える',
  groups=[('n', '入れ替えの 4 つの段', 1, 0, 2, 2)],
  nodes=dict(s=('secrets', '秘密', '30 日ごと', 0, 1), a=('ci-key', '1. 新しい値', 'PENDING', 1, 0), b=('rds', '2. DB に設定', '使っていない人', 1, 1), c=('ci-check', '3. 試す', '入れるか', 1, 2), d=('ci-loop', '4. 切り替え', 'CURRENT', 2, 1), f=('ci-warn', '失敗', '前の値のまま', 2, 2), p=('ecs', 'アプリ', '前の人も使える', 3, 1), k=('ci-file', '1 時間の写し', 'キャッシュ', 3, 0), r=('ci-loop', '断られたら読み直す', '', 3, 2), x=('ci-tool', '外の会社の鍵', 'マネージド', 0, 0), m=('cloudwatch', '失敗の通知', '', 4, 2), v=('config', '入れ替えの確認', '', 4, 1), j=('secrets', '大阪に複製', '', 4, 0)),
  edges=[('s', 'a', None, ''), ('s', 'b', 1, ''), ('a', 'b', None, ''), ('b', 'c', 2, ''), ('b', 'd', None, ''), ('c', 'f', None, 'bad'), ('d', 'p', 3, ''), ('p', 'r', 4, ''), ('p', 'k', None, ''), ('p', 'v', 5, ''), ('r', 'm', None, '')],
  steps=['新しい値を作り、今は使っていない方の DB の利用者に設定します。', '入れることを試してから、次に進みます。失敗したら、前の値のままです。', '印（CURRENT）を付け替えます。前の利用者も、まだ使えるので、つながりは切れません。', 'アプリは、断られたときだけ読み直します。', '入れ替わっていない秘密を、毎日見つけます。']),
 code=dict(title='|30 日ごと|に、交互に入れ替える', sec='AWS CloudFormation ・ AWS Secrets Manager', cap='用意された関数で、2 人の利用者を入れ替えるもの', lang='yaml',
  src='''Transform: AWS::SecretsManager-2024-09-16
Resources:
  AppSecret:
    Type: AWS::SecretsManager::Secret
    Properties:
      GenerateSecretString:
        SecretStringTemplate: '{"username":"billing"}'
        GenerateStringKey: password
        PasswordLength: 32
      ReplicaRegions: [ { Region: ap-northeast-3 } ]
  Rotate:
    Type: AWS::SecretsManager::RotationSchedule
    DependsOn: Attach            # 秘密と DB の結び付け
    Properties:
      SecretId: !Ref AppSecret
      RotationRules: { ScheduleExpression: "rate(30 days)",
                       Duration: 2h }
      HostedRotationLambda:
        RotationType: PostgreSQLMultiUser
        SuperuserSecretArn: !Ref AdminSecret
        VpcSecurityGroupIds: !Ref RotateSg''', marks=[(10, 'Replica', '別のリージョンにも、同じ秘密を写します。入れ替えも伝わります。'), (17, '2h', '入れ替えを始めてよい時間の幅です。'), (19, 'MultiUser', '2 人の利用者を交互に使います。SingleUser では、切り替えの瞬間に断られることがあります。')], note='VPC のサブネット（VpcSubnetIds）は省略しています。'),
 table=dict(title='秘密の入れ替え方を、|種類|で選ぶ', cols=['秘密', '方法', '要点'], rows=[('RDS・Aurora の管理者', 'マネージドの統合', '7 日ごとが既定。関数は不要'), ('アプリの DB の利用者', '交互ユーザーのローテーション', '管理者の秘密が必要'), ('外の会社の鍵', 'マネージド外部シークレット', '対応の会社が増えている'), ('そのほかの API キー', '自分のローテーション関数', '4 つの段を書く'), ('IAM のアクセスキー', 'ロールに替えて、なくす', '残るなら 2 個目を作って移す')], hi=1),
 quiz=[('アプリが、Aurora PostgreSQL に専用の利用者でつなぐ。パスワードを 30 日ごとに自動で入れ替え、入れ替えの間も、つなげない時間を作りたくない。どうするか。',
  [('Secrets Manager で、交互ユーザー（MultiUser）のローテーションを設定する', '前の利用者が使える間に、次の利用者へ移ります。'), ('Parameter Store の SecureString に置き、30 日ごとに手で変える', '自動ではなく、切り替えの間に失敗します。'), ('単一ユーザーのローテーションを、毎時間行う', '切り替えの瞬間に、断られる回数が増えます。'), ('パスワードを、コンテナのイメージに入れる', '入れ替えのたびに作り直し、漏れるおそれもあります。')]),
  ('どうしても残る IAM ユーザーのアクセスキーを、アプリを止めずに入れ替えたい。正しい順番はどれか。',
  [('2 個目を作り、アプリを替え、1 個目を無効にして様子を見てから、消す', '使われていないと確かめてから、消せます。'), ('1 個目を消してから、2 個目を作る', '替わるまでの間、止まります。'), ('1 個目を無効にし、アプリを替えてから、2 個目を作る', '新しい鍵がないので、替えられません。'), ('パスワードを変える', 'アクセスキーは、変わりません。')])])]
SERVICES = [('iam', 'AWS IAM', 'ロール・ポリシー・許可の境界'), ('idc', 'IAM Identity Center', '社員の、1 つの入口'), ('sts', 'AWS STS', '期限のある認証情報'), ('role', 'IAM Roles Anywhere', 'AWS の外のサーバーに、証明書でロール'), ('iam', 'IAM Access Analyzer', '広すぎる許可・使わない許可'), ('orgs', 'AWS Organizations', 'SCP と RCP で、組織の上限'), ('secrets', 'AWS Secrets Manager', '秘密の保管と、自動の入れ替え'), ('cloudtrail', 'AWS CloudTrail', 'だれが、何をしたか')]
SOURCES = [D + x for x in ('rolesanywhere/latest/userguide/trust-model.html|IAM Roles Anywhere：信頼のしくみ', 'singlesignon/latest/userguide/permissionsetsconcept.html|IAM Identity Center：許可セット', 'IAM/latest/UserGuide/access-analyzer-policy-generation.html|IAM Access Analyzer：ポリシーの生成', 'IAM/latest/UserGuide/access-analyzer-custom-policy-checks.html|IAM Access Analyzer：カスタムポリシーチェック', 'IAM/latest/UserGuide/introduction_attribute-based-access-control.html|IAM：ABAC の考え方', 'IAM/latest/UserGuide/access_policies_boundaries.html|IAM：許可の境界', 'IAM/latest/UserGuide/reference_policies_evaluation-logic.html|IAM：ポリシーの評価', 'organizations/latest/userguide/orgs_manage_policies_rcps.html|Organizations：リソースコントロールポリシー', 'secretsmanager/latest/userguide/rotation-strategy.html|Secrets Manager：入れ替えの方式', 'secretsmanager/latest/userguide/managed-external-secrets.html|Secrets Manager：マネージド外部シークレット')]
