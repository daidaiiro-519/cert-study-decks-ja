# -*- coding: utf-8 -*-
"""DOP-C02 分野6 その1（タスク 6.1：ID とアクセス管理）の原稿。"""
META = dict(gl_per=10,
 id='dop-6a',
 task='6.1',
 title='ID とアクセス管理',
 part_title='分野6 その1',
 task_ja='大規模な ID とアクセス管理の方法を実装する',
 hero=('鍵を配らず、', '期限つきで許可する'),
 hero_sub='IAM Identity Center・AWS STS・IAM Roles Anywhere・IAM Access Analyzer・AWS Organizations・AWS Secrets Manager・AWS CloudTrail',
 intro='障害の原因は、9 分で分かるようになりました。最後の分野はセキュリティです。社員 1,900 人とプログラム 4,300 個の、ID と権限を管理します。',
 how_title='ID と権限は、|認証 → 許可 → 上限と更新|の順に設計する',
 how=[('1. 認証', 'blue', 'idc:IAM Identity Center|社員 -> sts:AWS STS|一時認証情報', ['社員は、会社の IdP と MFA で認証します。', 'プログラムは、IAM ロールを引き受けます。', '長期のアクセスキーは作成しません。']), ('2. 許可', 'purple', 'iam:IAM Access Analyzer|使った操作 -> role:IAM ロール|最小権限', ['使った操作の記録から、許可を決めます。', 'タグの一致で許可し、ポリシーを減らします。', '境界を付けて、ロールの作成を委任します。']), ('3. 上限と更新', 'green', 'users:外部の会社|組織の外の ID -> orgs:RCP|操作を拒否', ['SCP で、組織の ID の上限を決めます。', 'RCP で、組織のリソースの上限を決めます。', 'DB のパスワードは、30 日ごとに変更します。'])],
 goal='長期のアクセスキーを、612 個から 3 個に減らした構成',
 back='7 つの間違いを直した構成',
 closing=('一時認証情報を使い、', '権限の上限を設定する'),
 rules=[('長期のアクセスキーを作成しない', '実行環境ごとに、IAM ロールを使う方法がある'), ('許可は、使った操作の記録から決める', 'Access Analyzer がポリシーの案を生成する'), ('アクセス許可の境界で、ロール作成を委任', '作成したロールの権限は、境界を超えない')],
 next='次は「分野6 その2・セキュリティ制御の自動化」（タスク 6.2）',
 terms={'ローテーション': 'パスワードなどの認証情報を、定期的に新しい値に変更すること', '交代ユーザー': 'Secrets Manager のローテーション戦略の 1 つ。2 つの DB ユーザーのパスワードを交互に変更する', 'シングルユーザー': 'Secrets Manager のローテーション戦略の 1 つ。1 つの DB ユーザーのパスワードを変更する', 'AWSCURRENT': 'Secrets Manager で、現在使うシークレットのバージョンに付くステージングラベル', 'マネージドローテーション': 'RDS などのサービスが設定と管理を行い、Lambda 関数を使わないローテーション', 'マネージド外部シークレット': '対応する外部サービスの認証情報を、関数を作らずにローテーションする Secrets Manager の機能', 'カスタムポリシーチェック': 'ポリシーの許可が増えたか、指定した操作を許可するかを判定する Access Analyzer の機能', 'ポリシー生成': 'CloudTrail の記録から、使った操作だけを許可するポリシーの案を作る Access Analyzer の機能', '未使用のアクセス': 'しきい値の日数を過ぎても使われていない、ロール・アクセスキー・パスワード・許可', '権限昇格': '自分に許可されていない強い権限を、ロールの作成などを通じて手に入れること', 'VPC エンドポイントポリシー': 'VPC エンドポイントを通るリクエストの、プリンシパル・操作・リソースを制限するポリシー', 'リソースタグ': 'S3 バケットや DynamoDB の表などのリソースに付けた、キーと値の組', 'タグポリシー': '組織で使うタグのキーの表記と値をそろえる、AWS Organizations のポリシー', '認証情報ヘルパー': '証明書で IAM Roles Anywhere を呼び出し、一時認証情報を受け取るコマンドラインツール', '長期のアクセスキー': '有効期限がない IAM ユーザーのアクセスキー。無効にするか削除するまで使える', 'IAM Roles Anywhere': 'AWS の外のサーバーに、X.509 証明書の認証で、IAM ロールの一時認証情報を渡す機能', 'スーパーユーザー': 'データベースで、ほかのユーザーの作成とパスワードの変更ができる、強い権限のユーザー', 'EKS Pod Identity': 'EKS のサービスアカウントに IAM ロールを関連付け、Pod に一時認証情報を渡す機能', 'Access Analyzer': 'IAM Access Analyzer。外部と共有したリソースや未使用の権限を検出し、ポリシーの検証と生成も行う機能', 'エンティティ': 'IAM で、認証と許可の対象になる、ユーザーやロールのこと', 'API キー': '外部サービスなどの API を呼び出すときに、利用者の識別と認証に使う文字列', 'PostgreSQL': 'オープンソースのリレーショナルデータベース。RDS と Aurora で使える', 'GitLab': 'Git のリポジトリと CI/CD の機能を提供する、外部のサービス'},
 d_how='''章 タスク 6.1 で問われるのは、人とプログラムの ID、最小権限、権限の委任、組織全体の上限、認証情報のローテーションです。
章 共通する考え方は「長期の認証情報を持たせない」「許可は記録から決める」「許可と上限を分けて設定する」です。
読 左の列から順に設計します。だれの操作かが分からないと、許可を絞ることも、上限の例外を決めることもできません。''',
 d_task='''章 IAM ロールと IAM Identity Center で、プログラムと社員に一時認証情報を渡します。
章 IAM Access Analyzer・ABAC・アクセス許可の境界で、最小権限を保ちながら、権限の管理を開発チームに委任します。
章 SCP と RCP で組織全体の上限を決め、Secrets Manager でパスワードを自動で変更します。
読 ケース 1・2 が認証、ケース 3〜5 が許可、ケース 6 が組織の上限、ケース 7 がパスワードのローテーションです。''',
 goal_g='''
 . | . | z=iam:IAM Access Analyzer／使った操作を分析#3 | o=orgs:RCP／組織の外を拒否#6 | .
 p=ci-key:会社の IdP／MFA | i=idc:IAM Identity Center／65 アカウント#2 | r=role:IAM ロール／team のタグ#4 | s=s3:Amazon S3／4,800 バケット | x=users:外部の会社
 v=server:店舗のサーバー／X.509 証明書 | a=iam:IAM Roles Anywhere／証明書を検証#1 | b=iam:アクセス許可の境界／ロールの作成を委任#5 | . | .
 . | m=secrets:AWS Secrets Manager／30 日ごと#7 | l=lambda:AWS Lambda／請求のバッチ | d=rds:Amazon RDS／会計の DB | .
 [cloud] z o i r s a b m l d [dc 社内と店舗] p v
 p>i; i>r; z>r dash; v>a; a>r; b>r dash 上限; r>s; o>s dash; x>s x; l>m; l>d''',
 d_goal='''章 社員は IAM Identity Center、店舗のサーバーは IAM Roles Anywhere から、同じように IAM ロールの一時認証情報を受け取ります。
章 IAM ロールの権限は、Access Analyzer の分析、team のタグ、アクセス許可の境界の 3 つで制限します。
読 中央の列の IAM ロールを、中心に読みます。左の列が認証する ID、右の S3 が操作の対象です。
読 右上の RCP は、リソースの側の上限です。バケットポリシーを誤っても、外部の会社の操作を拒否します。
読 下の段は、IAM ロールに替えられない DB のパスワードです。Secrets Manager が自動で変更します。''',
 no=('環境', '分類', 'イベント', 'トークン', 'タグ', '認証', '許可', 'アカウント', '操作', 'バッチ', 'リポジトリ', 'コマンド', '接続', 'グループ', 'リージョン', '暗号化', 'Duration'))
CASES = [
dict(skill='6.1.K1 6.1.4',
 t='|IAM ロール|で、プログラムの長期のアクセスキーをなくす',
 wrong='アクセスキーを設定ファイルに保存する',
 right='ロールの一時認証情報を使う',
 need='長期のアクセスキーをなくし、認証情報が漏れても、短時間で使えなくしたい',
 cmp='''
 v=server:店舗のサーバー | a+=iam:IAM Roles Anywhere／証明書を検証 | .
 . | k-=iam:AWS IAM／長期のアクセスキー & r+=role:IAM ロール／一時認証情報 | s=s3:Amazon S3／売上データ
 [cloud] a k r s [dc 店舗] v
 - v>k 設定ファイル; k>s bad 期限なし
 + v>a 証明書; a>r; r>s 1 時間''',
 prob='プログラムのアクセスキーが 612 個あり、240 個は所有者が不明だった。漏えいしたキーを無効にしたとき、何が停止するかも分からなかった',
 key='「オンプレミスのサーバーから、長期の認証情報なしで AWS を使う」→ IAM Roles Anywhere と X.509 証明書',
 kw=('外部の CI/CD ツールから、アクセスキーなしで AWS にデプロイしたい', 'IAM の OIDC プロバイダーと IAM ロール', '信頼ポリシーで、sub と aud を条件にする'),
 d='''場 障害の原因は、9 分で分かるようになりました。ある晩、GuardDuty が、ふだんと違う国からの API の呼び出しを検出します。
場 使われたのは、7 年前に作成されたアクセスキーでした。無効にするとどのプログラムが停止するか、だれも答えられません。
し アクセスキーに有効期限はありません。IAM ロールの一時認証情報は、既定では 1 時間で失効します。
し EC2・ECS・Lambda では、ロールを設定すると、AWS SDK が一時認証情報を自動で取得し、更新します。
ほ ロールを使えない外部の製品には、アクセスキーが残ります。みなと商店に残した 3 個も、外部の製品用です。
試 「アクセスキーが最後に使われた日を調べる」→ IAM の認証情報レポートか、GetAccessKeyLastUsed です。
注 キーは、先に無効にして影響を確認し、その後に削除します。無効なら元に戻せますが、削除したキーは戻せません。''',
 fig=dict(title='|実行環境|ごとに、IAM ロールの一時認証情報を渡す', g='''
 v=server:店舗のサーバー／X.509 証明書 | . | a=iam:IAM Roles Anywhere／証明書を検証 | o=orgs:SCP／キーの作成を拒否 | u=iam:AWS IAM／アクセスキー 3 個
 g=git:GitHub Actions／OIDC のトークン | . | t=sts:AWS STS／一時認証情報を発行 | r=role:IAM ロール／用途ごとの許可 | s=s3:Amazon S3／売上データ
 . | p=eks:Amazon EKS／検索の Pod | i=eks:EKS Pod Identity／ロールとの関連付け | . | .
 [cloud] a o u t r s p i [dc 店舗] v
 v>a 1; a>t; g>t 2; p>i 3; i>t; t>r 4; r>s; o>u 5 x''', steps=['店舗のサーバーは、X.509 証明書で署名したリクエストを IAM Roles Anywhere に送ります。', '外部の CI の GitHub Actions は、OIDC のトークンを AWS STS に送ります。', 'EKS の Pod は、サービスアカウントに関連付けたロールの認証情報を、EKS Pod Identity に要求します。', 'STS が一時認証情報を発行します。使えるのは、引き受けた IAM ロールが許可する操作だけです。', 'SCP で iam:CreateAccessKey を拒否し、アクセスキーが再び増えることを防ぎます。'], d='''し IAM Roles Anywhere のセッションは既定で 1 時間です。900 秒から 12 時間の間で設定できます。
し トラストアンカーには、社内の認証局の CA 証明書か、AWS Private CA を登録します。CRL を取り込むと、失効した証明書を拒否します。
ほ IRSA も、Pod ごとにロールを割り当てる機能です。クラスターごとに、IAM の OIDC プロバイダーの作成が必要です。
試 「Fargate で動く EKS の Pod に、専用のロールを割り当てる」→ IRSA です。EKS Pod Identity は、Fargate では使えません。
注 SCP で作成を拒否しても、既存のアクセスキーは使えます。プログラムをロールに切り替えてから、キーを無効にします。'''),
 code=dict(title='|店舗のサーバーの証明書|だけに、ロールの引き受けを許可する', sec='JSON ・ IAM', cap='登録した認証局が、店舗のサーバーに発行した証明書だけを信頼する、ロールの信頼ポリシー', lang='json', src='''{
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
}''', marks=[(5, 'rolesanywhere', 'IAM Roles Anywhere が、証明書を検証した後に、このロールを引き受けます。'), (10, 'x509Subject', '証明書の部署名が store-servers のサーバーだけを許可します。'), (13, 'SourceArn', '社内の認証局を登録した、特定のトラストアンカーに限定します。')], d='''し サーバーでは、AWS の設定ファイルの `credential_process` に、認証情報ヘルパーのコマンドを書きます。SDK が自動で実行します。
し `sts:SetSourceIdentity` を許可すると、証明書の CN が CloudTrail に残り、どのサーバーの操作かを追跡できます。
ほ 認証情報ヘルパーの `serve` は、IMDSv2 と同じ形式のエンドポイントを作ります。サーバーのどのプロセスも認証情報を取得できます。
注 `Condition` がないと、同じ認証局が発行したすべての証明書で、このロールを引き受けられます。'''),
 table=dict(title='プログラムの認証方法を、|実行環境|で選ぶ', cols=['実行環境', '認証情報を渡す機能', '設定の要点'], rows=[('EC2', 'インスタンスプロファイル', 'IMDSv2 を必須にする'), ('ECS・Lambda', 'タスクロール・実行ロール', 'アプリごとにロールを分ける'), ('EKS の Pod', 'EKS Pod Identity・IRSA', 'サービスアカウントに関連付ける'), ('オンプレミスのサーバー', 'IAM Roles Anywhere', 'X.509 証明書で認証する'), ('外部の CI・ほかのクラウド', 'IAM の OIDC プロバイダー', 'トークンの sub と aud を条件にする')], hi=3, d='''し IMDSv2 では、PUT リクエストで取得したセッショントークンが必要です。SSRF の攻撃で認証情報を盗まれる危険を減らします。
ほ ECS のタスクロールは、コンテナのアプリが使います。イメージの取得とログの出力には、タスク実行ロールを使います。
試 「GitHub Actions から引き受けるロールの作成が失敗する」→ 信頼ポリシーに、`sub` か `job_workflow_ref` の条件がないことが原因です。
注 1 つのロールを複数のアプリで共有すると、許可を絞れません。CloudTrail でも、どのアプリの操作かを区別しにくくなります。'''),
 quiz=[('オンプレミスの 380 台のサーバーのプログラムが、IAM ユーザーのアクセスキーで S3 と SQS を使っている。会社には、サーバーに証明書を発行する認証局がある。長期の認証情報をなくすには、どうするか。', [('IAM Roles Anywhere に認証局を登録し、サーバーの証明書で一時認証情報を取得する', '既存の証明書で認証し、有効期限のある認証情報を使えます。'), ('アクセスキーを AWS Secrets Manager に保存し、90 日ごとにローテーションする', '長期の認証情報が残ります。シークレットの取得にも、別の認証情報が必要です。'), ('IAM の OIDC プロバイダーに認証局を登録し、AssumeRoleWithWebIdentity を呼び出す', 'OIDC プロバイダーが検証するのは、IdP が発行した JWT です。X.509 証明書は使えません。'), ('IAM Identity Center にサーバーを登録し、アクセス許可セットを割り当てる', '社員などのユーザーのアクセスを管理するサービスです。サーバーの証明書は使えません。')], 'オンプレミスのサーバーは、X.509 証明書と IAM Roles Anywhere で認証します。'), ('EKS の Pod に DynamoDB の権限を渡すため、EKS Pod Identity の関連付けを作成した。新しく起動した Pod は成功するが、前から動いている Pod は、今もノードの IAM ロールを使い、AccessDenied になる。原因はどれか。', [('関連付けを作成した後に、Pod を再作成していない', '認証情報の取得先は、Pod の起動時に環境変数で渡されます。動作中の Pod には反映されません。'), ('クラスターの OIDC プロバイダーを、IAM に登録していない', 'IRSA で必要な設定です。EKS Pod Identity では使いません。'), ('クラスターに、EKS Pod Identity Agent のアドオンを追加していない', 'エージェントがなければ、新しく起動した Pod も専用のロールを使えません。'), ('ロールの信頼ポリシーで、pods.eks.amazonaws.com を許可していない', '信頼ポリシーが原因なら、新しい Pod の認証情報の取得も失敗します。')], '関連付けの後に Pod を再作成し、専用のロールの認証情報を渡します。')]),

dict(skill='6.1.K2 6.1.4',
 t='|IAM Identity Center|で、社員のアクセスを一元管理する',
 wrong='アカウントごとに IAM ユーザーを作る',
 right='IdP と連携し、ロールを割り当てる',
 need='社員が会社の ID と MFA でサインインし、退職したら全アカウントの権限をなくしたい',
 cmp='''
 u=users:社員 | . | a-=iam:AWS IAM／IAM ユーザー & x+=role:IAM ロール／読み取りだけ
 d+=ci-key:会社の IdP | c+=idc:IAM Identity Center／一元管理 | b-=iam:AWS IAM／IAM ユーザー & y+=role:IAM ロール／変更できる
 [cloud] a x b y c [acct 本番アカウント] a x [acct 検証アカウント] b y [dc 社内] u d
 - u>a bad 別のパスワード; u>b bad
 + u>d; d>c SAML・SCIM; c>x; c>y''',
 prob='65 アカウントの IAM ユーザーに、退職者 31 人が残っていた。このうち 2 人は、退職した後にもサインインしていた',
 key='「既存の IdP で、組織の全アカウントにサインインする」→ IAM Identity Center（認証は SAML、同期は SCIM）',
 kw=('モバイルアプリのお客様に、サインインの機能を提供したい', 'Amazon Cognito のユーザープール', '社員の AWS の利用は、IAM Identity Center'),
 d='''場 プログラムのアクセスキーは 3 個に減りました。次の課題は、社員の ID です。IAM Identity Center は、基盤チームと新しいアカウントだけで使っていました。
場 ほかのアカウントには、それぞれ IAM ユーザーがあります。退職した社員のユーザーは、アカウントごとに手作業で削除していました。
し 会社の IdP は、SCIM でユーザーとグループを同期します。退職を登録すると、40 分以内に新しいサインインができなくなります。
し アクセス許可セットを割り当てると、対象のアカウントに IAM ロールが自動で作成されます。
ほ 外部の IdP がない会社では、IAM Identity Center の組み込みのディレクトリに、ユーザーを登録できます。
試 「退職した社員の、使用中のセッションもすぐに止める」→ SCP の条件 `identitystore:userId` で、その社員の全操作を拒否します。
注 ユーザーを無効にしても、発行済みのロールのセッションは、アクセス許可セットのセッション時間が終わるまで残ります。''',
 fig=dict(title='|グループ|に、アクセス許可セットとアカウントを割り当てる', g='''
 h=users:人事の担当／退職の登録 | . | . | x=role:IAM ロール／検証の変更用
 . | p=ci-key:会社の IdP／MFA を必須に | c=idc:IAM Identity Center／グループと割り当て | .
 u=users:社員／サインイン | . | l=cloudtrail:CloudTrail 組織の証跡／社員の名前を記録 | y=role:IAM ロール／本番の読み取り用
 [cloud] c l x y [acct 管理アカウント] c l [acct 検証アカウント] x [acct 本番アカウント] y [dc 社内] h u p
 h>p 1; u>p 2; p>c 3; c>x 4; c>y; y>l 5 dash''', steps=['人事の担当が退職を登録すると、会社の IdP がその社員の ID を無効にします。', '社員は、会社の IdP でパスワードと MFA を使って認証します。', 'IdP は、認証の結果を SAML で、ユーザーとグループを SCIM で IAM Identity Center に送ります。', 'グループの割り当てに応じて、社員が各アカウントの IAM ロールを使います。本番は読み取りだけです。', 'CloudTrail に、ロールの操作が社員の名前つきで残ります。'], d='''し 作成される IAM ロールの名前は、`AWSReservedSSO_` で始まります。セッションの名前が社員のユーザー名になるので、CloudTrail で区別できます。
し AWS CLI でも、`aws sso login` で一時認証情報を取得できます。開発用のアクセスキーは不要です。
ほ Identity Center の日々の管理は、委任管理者のアカウントで行えます。管理アカウントにサインインする人を減らせます。
試 「IAM Identity Center の障害のときも、本番にアクセスする」→ IdP と各アカウントを SAML で直接連携した、緊急用のロールを事前に作ります。
注 外部の IdP を使うときの MFA は、IdP の側で必須にします。IAM Identity Center の MFA の設定は使えません。'''),
 code=dict(title='|アクセス許可セット|を定義し、グループに割り当てる', sec='YAML ・ AWS CloudFormation', cap='本番を読み取るアクセス許可セットを作り、開発者のグループに割り当てるテンプレート', lang='yaml', src='''ProdRead:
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
    PrincipalId: !Ref Devs, TargetType: AWS_ACCOUNT, TargetId: !Ref Prod }''', marks=[(6, 'PT4H', 'セッション時間は 4 時間です。既定は 1 時間、最長は 12 時間です。'), (10, 'people-boundary', '各アカウントに、同じ名前のポリシーを先に作成します。'), (20, 'GROUP', 'グループに割り当てます。異動のときも、割り当ての変更は不要です。')], d='''し ViewOnlyAccess は、リソースの一覧と設定を表示するための、職務機能用の AWS マネージドポリシーです。
し `InlinePolicy` の Deny で、シークレットの値と S3 のオブジェクトの読み取りを拒否します。後で許可を足しても、拒否が優先されます。
ほ ReadOnlyAccess は、S3 のオブジェクトの内容も読み取れます。設定だけを見せるときは、ViewOnlyAccess を選びます。
注 API や CLI でアクセス許可セットを変更したら、ProvisionPermissionSet で、割り当て済みのアカウントに反映します。'''),
 table=dict(title='人のアクセス方法を、|利用者とアカウントの数|で選ぶ', cols=['利用者', '使うサービス・機能', '設定の要点'], rows=[('社員（組織の複数アカウント）', 'IAM Identity Center', 'IdP・SCIM・アクセス許可セット'), ('社員（1 つのアカウント）', 'IAM の SAML プロバイダー', 'アカウントごとに設定する'), ('アプリのお客様', 'Amazon Cognito', 'ユーザープールで認証する'), ('取引先の会社', 'クロスアカウントの IAM ロール', '外部 ID を条件にする'), ('緊急時の担当者', 'SAML で直接連携した IAM ロール', '障害の前に作成しておく')], hi=0, d='''し IAM のグループには、IAM ユーザーだけを入れられます。IAM ロールや、IAM Identity Center のユーザーは入れられません。
ほ Cognito のユーザープールは認証、ID プールは AWS の一時認証情報の発行に使います。
試 「社員が 1 回のサインインで、AWS アカウントと SaaS のアプリを使う」→ IAM Identity Center です。SAML 2.0 のアプリも登録できます。
注 メンバーアカウントのルートユーザーの認証情報は、作成しません。必要な作業は、ルートアクセスの一元管理で行います。'''),
 quiz=[('AWS Organizations の 65 アカウントを、社員 1,900 人が使う。会社の IdP は、SAML 2.0 と SCIM に対応している。退職した社員のアクセスを、最も少ない運用の負担でなくすには、どうするか。', [('IAM Identity Center に IdP を接続し、SCIM で同期したグループにアクセス許可セットを割り当てる', 'IdP で ID を無効にすると、全アカウントへの新しいサインインが止まります。'), ('各アカウントの IAM に、SAML プロバイダーと IAM ロールを作成する', 'サインインは一元化できますが、65 アカウントのロールと設定の管理が残ります。'), ('Amazon Cognito のユーザープールに、会社の IdP を接続する', 'アプリの利用者を認証するサービスです。アカウントへの割り当ては管理できません。'), ('IAM Identity Center の組み込みのディレクトリに、社員を登録する', '会社の IdP と 2 か所の管理になります。退職のたびに、手作業での削除が必要です。')], '組織の社員のアクセスは、IAM Identity Center と SCIM の同期で管理します。'), ('外部の監視会社に、自社のアカウントの IAM ロールを引き受けてもらう。この会社は、多くの顧客を同じ AWS アカウントから監視している。ほかの顧客が、監視会社を通じて自社のロールを使うことを防ぐには、どうするか。', [('信頼ポリシーに、監視会社が顧客ごとに発行した sts:ExternalId の条件を付ける', 'ほかの顧客の設定では外部 ID が一致せず、ロールを引き受けられません。'), ('信頼ポリシーに、監視会社の IP アドレスの条件を付ける', 'ほかの顧客のためのリクエストも、同じ IP アドレスから送られます。'), ('信頼ポリシーに、監視会社の aws:PrincipalOrgID の条件を付ける', '監視会社であることは確認できますが、どの顧客のための操作かは区別できません。'), ('信頼ポリシーに、aws:MultiFactorAuthPresent の条件を付ける', '監視会社のプログラムは MFA を使えないので、正しいリクエストも拒否します。')], '第三者に渡すロールは、外部 ID で混乱した代理の問題を防ぎます。')]),

dict(skill='6.1.1',
 t='|IAM Access Analyzer|で、使った操作だけを許可する',
 wrong='ロールを管理者権限のまま運用する',
 right='使った操作からポリシーを生成する',
 need='実際に使う操作だけに許可を絞り、許可が増える変更はデプロイの前に止めたい',
 cmp='''
 l=lambda:AWS Lambda／商品画像の縮小 | r-=role:IAM ロール／管理者権限 & p+=role:IAM ロール／11 の操作だけ | s=s3:Amazon S3／商品画像
 t+=cloudtrail:AWS CloudTrail／90 日の記録 | a+=iam:IAM Access Analyzer／ポリシーを生成 | x=dynamodb:Amazon DynamoDB／カートの表
 - l>r; r>s; r>x bad 使わない操作
 + l>p; p>s; p>x x; t>a; a>p''',
 prob='ロール 2,100 個のうち、340 個が管理者権限のままだった。商品画像を縮小する関数が実際に使う操作は、11 だけだった',
 key='「実際に使った操作から、最小権限のポリシーを作る」→ IAM Access Analyzer のポリシー生成と CloudTrail の証跡',
 kw=('使っていないロール・アクセスキー・許可を、組織全体で見つけたい', 'Access Analyzer の未使用のアクセスの分析', 'しきい値は 1〜365 日で設定する'),
 d='''場 社員のアクセスは、IAM Identity Center で一元管理できました。次に、IAM ロールに許可した操作を調べます。
場 急いで作成した 340 個のロールが、管理者権限のままでした。使わなくなった 800 個のロールも、削除の影響が分からず残っています。
し ポリシー生成は、CloudTrail の証跡のうち、最長 90 日間の記録を分析します。案を確認し、リソースの ARN を指定してから適用します。
ほ IAM の最終アクセス情報は、サービスや操作を最後に使った日を示します。ポリシーの案は作りません。
試 「変更した後のポリシーで、必要な操作が許可されるかを試す」→ IAM ポリシーシミュレーターです。
注 四半期に 1 回だけ動く処理の操作は、分析する期間に含まれないと、案に入りません。
注 AWS Control Tower が作成した組織の証跡は使えません。ロールがあるアカウントの証跡を指定します。''',
 fig=dict(title='|Access Analyzer|で、デプロイの前と運用中に許可を確認', g='''
 . | b=codebuild:AWS CodeBuild／ポリシーの検査 | n=iam:IAM Access Analyzer／カスタムポリシーチェック | g=iam:IAM Access Analyzer／ポリシー生成 | c=cloudtrail:AWS CloudTrail／アカウントの証跡
 d=users:開発者 | p=codepipeline:AWS CodePipeline／手動承認 | . | f=cfn:AWS CloudFormation／ロールを更新 | r=role:IAM ロール／商品画像の縮小
 w=users:ロールの所有者 | . | s=sns:Amazon SNS／通知 | e=eventbridge:EventBridge ルール／検出結果を受信 | u=iam:IAM Access Analyzer／未使用のアクセス
 [cloud] b n p c g f r s e u [acct ツールアカウント] b n p [acct 本番アカウント] c g f r [acct 監査アカウント] s e u
 d>p 1; p>b; b>n 2; p>f 3; f>r; r>c; c>g 4; u>r dash; u>e 5; e>s; s>w''', steps=['開発者がポリシーの変更を push すると、パイプラインが CodeBuild を開始します。', 'CodeBuild が Access Analyzer の API を呼び出し、現在のポリシーより許可が増えるかを調べます。', '許可が増える変更は、手動承認で基盤チームが確認してから、本番のロールに適用します。', 'CloudTrail に残った 90 日間の操作から、Access Analyzer がポリシーの案を生成します。', '組織全体のロールを分析し、未使用のアクセスを EventBridge と SNS で所有者に通知します。'], d='''し 未使用のアクセスのアナライザーは、委任管理者のアカウントに、組織を対象にして作成します。料金は、分析するロールとユーザーの数で決まります。
し 使っていない許可の検出結果では、その許可を除いたポリシーの案も生成できます。
し 手動承認のステージに条件を設定し、許可が増えない変更では、ステージをスキップします。
ほ AWS Config ルールは、管理者権限のポリシーを検出できますが、使った操作だけを許可するポリシーの案は作りません。
注 ロールを削除する前に、許可を外して 30 日待ちます。必要なロールだと分かれば、すぐ元に戻せます。'''),
 code=dict(title='|許可が増える変更|を、デプロイの前に検出する', sec='シェル ・ IAM Access Analyzer', cap='CodeBuild で、変更した IAM ポリシーを 3 つの方法で検査するコマンド', lang='bash', src='''# 1. 構文の誤りと、安全でない書き方を調べる
aws accessanalyzer validate-policy \\
  --policy-type IDENTITY_POLICY \\
  --policy-document file://new.json \\
  --query 'findings[].[findingType,issueCode]' --output text

# 2. 現在のポリシーより、許可が増えていないかを調べる
NEW_ACCESS=$(aws accessanalyzer check-no-new-access \\
  --policy-type IDENTITY_POLICY \\
  --existing-policy-document file://old.json \\
  --new-policy-document file://new.json \\
  --query result --output text)

# 3. 組織で禁止した操作を、許可していないかを調べる
FORBIDDEN=$(aws accessanalyzer check-access-not-granted \\
  --policy-type IDENTITY_POLICY \\
  --policy-document file://new.json \\
  --access actions=iam:CreateAccessKey,s3:DeleteBucket \\
  --query result --output text)

[ "$FORBIDDEN" = PASS ] || exit 1''', marks=[(2, 'validate-policy', 'すべてのロールを渡せる PassRole などの、安全でない書き方を警告します。'), (8, 'check-no-new-access', '文字列ではなく、許可の範囲を比較します。結果は PASS か FAIL です。'), (18, 'CreateAccessKey', '1 つでも許可していると FAIL になり、ビルドを失敗させます。')], d='''し `NEW_ACCESS` を buildspec の `exported-variables` に指定すると、CodePipeline の手動承認のステージの条件で使えます。
ほ `check-no-public-access` は、S3 のバケットポリシーなどの、リソースベースのポリシーが公開アクセスを許可しないかを調べます。
試 「CloudFormation のテンプレートの IAM ポリシーを検査する」→ IAM Policy Validator for AWS CloudFormation か、CloudFormation Hooks から同じ API を呼び出します。
注 カスタムポリシーチェックには、API の呼び出しごとに料金がかかります。`validate-policy` は無料です。'''),
 table=dict(title='Access Analyzer の機能を、|開発と運用の段階|で選ぶ', cols=['段階', 'Access Analyzer の機能', '分かること'], rows=[('ポリシーの作成', 'ポリシーの検証', '構文の誤りと、安全でない書き方'), ('デプロイの前', 'カスタムポリシーチェック', '許可が増える変更'), ('運用の開始後', 'ポリシー生成', '使った操作だけの案'), ('毎月の見直し', '未使用のアクセスの分析', '使っていないロールと許可'), ('常時', '外部アクセスの分析', '組織の外と共有するリソース')], hi=2, d='''し 外部アクセスのアナライザーは、リージョンごとに作成します。リソースのポリシーを変更すると、約 30 分で分析します。
ほ 内部アクセスのアナライザーは、組織の中のどのロールが、指定した重要なリソースにアクセスできるかを示します。
試 「組織の外と共有している S3 バケットを一覧にする」→ 信頼ゾーンを組織にした、外部アクセスのアナライザーです。
注 外部アクセスの分析は無料です。未使用のアクセスと内部アクセスの分析は有料です。'''),
 quiz=[('IaC のパイプラインで、IAM ポリシーの変更によって許可が今より増えるときだけ、手動の承認を求めたい。ポリシーの種類は多く、禁止する操作の一覧は作れない。CodeBuild で何を実行するか。', [('IAM Access Analyzer の check-no-new-access', '現在と変更後のポリシーを比較し、新しい許可が増えるかを判定します。'), ('IAM Access Analyzer の validate-policy', '構文の誤りと安全でない書き方を調べます。前のポリシーとは比較しません。'), ('IAM Access Analyzer の check-access-not-granted', '指定した操作を許可しているかを調べます。操作の一覧が必要です。'), ('IAM ポリシーシミュレーター', '指定した操作が許可されるかを試します。2 つのポリシーの差は判定できません。')], '許可が増えたかどうかは、check-no-new-access で前のポリシーと比較します。'), ('Lambda 関数のロールを、IAM Access Analyzer のポリシー生成で作った案に変更した。EC2 の操作は成功するが、S3 の GetObject と、iam:PassRole が必要な操作が AccessDenied になる。原因はどれか。', [('S3 のデータイベントと PassRole の操作は、生成した案に含まれない', 'どちらも、ポリシー生成が案に入れない操作です。必要な操作を、案に自分で追加します。'), ('ロールに、アクセス許可の境界が設定されている', '境界が原因なら、案に変更する前から同じ操作が拒否されます。'), ('ロールの信頼ポリシーに、Access Analyzer のサービスプリンシパルがない', '分析に使うサービスロールの設定です。この関数のロールには不要です。'), ('未使用のアクセスのアナライザーを作成していない', '使っていない許可を検出する機能です。ポリシー生成には不要です。')], '生成した案には、データイベントと PassRole の許可を自分で追加します。')]),

dict(skill='6.1.2',
 t='|ABAC|で、タグが一致するリソースだけを許可する',
 wrong='チームごとにポリシーを作成する',
 right='タグの一致で許可する（ABAC）',
 need='チームが増えてもポリシーを変更せず、自分のチームのリソースだけを操作させたい',
 cmp='''
 a=users:カートのチーム | p-=iam:AWS IAM／チームごとの 410 個 & q+=iam:AWS IAM／共通のポリシー | t=dynamodb:Amazon DynamoDB／カートの表
 . | . | z=dynamodb:Amazon DynamoDB／在庫の表
 - a>p; p>t; p>z bad 表の名前の誤り
 + a>q team=cart; q>t 一致; q>z x 不一致''',
 prob='チームごとにコピーしたポリシーが 410 個に増えた。表の名前を 1 か所直し忘れ、隣のチームの本番の表を削除できる状態だった',
 key='「チームが増えても、ポリシーを変更しない」→ ABAC（aws:PrincipalTag と aws:ResourceTag を比較）',
 kw=('職務は 5 種類だけで、職務ごとに許可する操作も変わらない', '職務ごとの IAM ロール（RBAC）', '数が少なく、変わらないときに向く'),
 d='''場 管理者権限のロールは、340 個から 9 個に減りました。しかし、ポリシーの数は減りません。86 の開発チームが、別々に使っているためです。
場 新しいチームのポリシーは、ほかのチームからコピーし、作成に 6 日かかります。カートのチームのポリシーには、在庫の表の名前が残っていました。
し ABAC で使う条件キーは 3 つです。`aws:PrincipalTag` は操作する人、`aws:ResourceTag` は既存のリソース、`aws:RequestTag` は作成時に付けるタグです。
し 410 個のポリシーは、開発・運用・閲覧などの職務ごとの 7 個になりました。チームの違いは、タグだけで表します。
ほ リソースの名前の接頭辞でも制限できますが、チームごとに別のポリシーが必要です。
試 「タグの条件を書いたら、一部の操作だけが拒否される」→ その操作が、リソースタグの条件に対応しているかを確認します。
注 ABAC では、タグが権限を決めます。タグを変更できる人を制限しないと、ほかのチームのリソースを操作できます。''',
 fig=dict(title='|社員のタグとリソースのタグ|を比較して許可する', g='''
 . | . | p=iam:AWS IAM／共通のポリシー | t=dynamodb:Amazon DynamoDB／カートの表 team=cart
 i=ci-key:会社の IdP／所属のチーム | c=idc:IAM Identity Center／属性をタグに変換 | r=role:IAM ロール／team=cart | z=dynamodb:Amazon DynamoDB／在庫の表 team=stock
 . | . | o=orgs:タグポリシー／team の値を統一 | n=ec2:Amazon EC2／新しいサーバー
 [cloud] p t c r z o n [dc 社内] i
 i>c 1; c>r 2; p>r dash; r>t 3; r>z 4 x; r>n 5; o>n dash''', steps=['会社の IdP が、社員の所属のチームを IAM Identity Center に送ります。', 'IAM Identity Center は、チームの名前を、セッションタグ team として IAM ロールに渡します。', '社員とリソースの team の値が同じなら、共通のポリシーで操作を許可します。', '値が違うリソースの操作は拒否します。team のタグの変更も拒否します。', '新しい EC2 には、自分のチームのタグを必須にします。値の表記は、タグポリシーでそろえます。'], d='''し 社員の属性は、IAM Identity Center の「アクセスコントロールの属性」で設定します。IdP の SAML アサーションで渡す方法もあります。
し プログラムの IAM ロールには、ロール自体に team のタグを付けます。このタグも `aws:PrincipalTag` で比較されます。
ほ タグポリシーは、タグの値と大文字・小文字の表記をそろえます。タグがない作成を止めるには、SCP で `aws:RequestTag` の条件を使います。
試 「S3 の汎用バケットを、バケットのタグで許可したい」→ 先に、バケットごとに ABAC を有効にします。
注 タグの値は、大文字と小文字を区別して比較されます。`Cart` と `cart` は一致しません。'''),
 code=dict(title='|共通のポリシー|で、チームのタグの一致と変更の禁止を定義する', sec='JSON ・ IAM', cap='自分のチームのリソースだけを許可し、team のタグの変更を拒否するポリシー', lang='json', src='''{ "Version": "2012-10-17", "Statement": [
  { "Sid": "UseOwnTeamResources", "Effect": "Allow",
    "Action": [ "dynamodb:*Item", "dynamodb:Query", "dynamodb:DeleteTable",
                "ec2:StartInstances", "ec2:StopInstances" ],
    "Resource": "*",
    "Condition": { "StringEquals": {
      "aws:ResourceTag/team": "${aws:PrincipalTag/team}" } } },
  { "Sid": "RunWithTeamTag", "Effect": "Allow",
    "Action": "ec2:RunInstances",
    "Resource": "arn:aws:ec2:*:*:instance/*",
    "Condition": { "StringEquals": {
      "aws:RequestTag/team": "${aws:PrincipalTag/team}" } } },
  { "Sid": "DenyTeamTagChange", "Effect": "Deny",
    "Action": [ "ec2:CreateTags", "ec2:DeleteTags",
                "dynamodb:TagResource", "dynamodb:UntagResource" ],
    "Resource": "*",
    "Condition": {
      "ForAnyValue:StringEquals": { "aws:TagKeys": "team" },
      "StringNotEquals": { "ec2:CreateAction": "RunInstances" } } }
] }''', marks=[(7, 'PrincipalTag', '操作する社員の team の値に置き換わり、リソースのタグと比較されます。'), (12, 'RequestTag', '起動のときに、自分のチームのタグを付けないと拒否します。'), (18, 'TagKeys', 'team のタグの変更と削除を拒否します。ほかのタグは変更できます。')], d='''し `ec2:CreateAction` は、EC2 の起動と同時に付けるタグだけを、拒否の対象から外す条件です。
ほ 同じ条件は、IAM Identity Center のアクセス許可セットのインラインポリシーにも書けます。
注 RunInstances には、サブネットや AMI などへの許可と、起動時の ec2:CreateTags の許可も必要です。ここでは省きました。
注 DynamoDB の ABAC は、アカウントとリージョンごとの設定です。多くのアカウントでは有効ですが、コンソールの設定で確認します。'''),
 table=dict(title='RBAC と ABAC を、|チームとリソースの増え方|で選ぶ', cols=['比較する項目', 'RBAC（ロールベース）', 'ABAC（属性ベース）'], rows=[('許可の決め方', '職務ごとにポリシーを作る', 'タグが一致すれば許可する'), ('チームが増えたとき', 'ポリシーを追加する', 'タグを付けるだけでよい'), ('向く組織', '職務が少なく、変わらない', 'チームとリソースが増え続ける'), ('前提になる管理', 'ロールの定期的な見直し', 'タグの値と、変更する権限の管理'), ('主な制約', 'ポリシーの数が増える', 'タグの条件に未対応の操作がある')], hi=1, d='''し 1 つの IAM ロールには、管理ポリシーを既定で 20 個までアタッチできます。職務を細かく分けすぎると、この上限に達します。
ほ 2 つは組み合わせられます。職務ごとのロールで操作を決め、タグでリソースを限定する方法が、よく使われます。
試 「セッションタグを渡すと AssumeRole が拒否される」→ ロールの信頼ポリシーに `sts:TagSession` の許可がないことが原因です。
注 ABAC では、ポリシーを見ただけでは、だれが何を操作できるかが分かりません。タグの付け方も一緒に確認します。'''),
 quiz=[('プロジェクトが毎月増える。社員には、自分のプロジェクトの EC2 インスタンスの起動と停止だけを許可したい。プロジェクトが増えても、IAM ポリシーは変更したくない。どうするか。', [('社員とインスタンスに project タグを付け、2 つの値が一致したら許可するポリシーを作る', '新しいプロジェクトでは、タグを付けるだけで同じポリシーを使えます。'), ('プロジェクトごとに IAM Identity Center のグループとアクセス許可セットを作る', 'プロジェクトが増えるたびに、グループとポリシーの追加が必要です。'), ('SCP で、project タグが一致しない EC2 の操作を拒否する', 'SCP は権限の上限を決めるだけです。社員への許可は、別のポリシーで必要です。'), ('タグポリシーで、project タグに使える値を定義する', 'タグの値をそろえる機能です。操作の許可は変わりません。')], 'プロジェクトが増え続けるときは、aws:PrincipalTag と aws:ResourceTag を比較します。'), ('ABAC を使う組織で、ある開発者が、ほかのチームの EC2 インスタンスの team タグを自分のチームの値に変更し、停止してしまった。必要な操作への影響を最小限にして、再発を防ぐには、どうするか。', [('team タグの変更と削除を拒否するステートメントを、ポリシーに追加する', '許可の判定に使うタグだけを保護します。ほかのタグと、自分のチームの操作には影響しません。'), ('タグポリシーを適用し、team タグに使える値を制限する', '変更した後の値も、実在するチームの名前です。タグポリシーでは止められません。'), ('AWS Config ルールで、team タグの変更を検出して元に戻す', '変更された後の修復です。元に戻すまでの間に、停止できてしまいます。'), ('ec2:StopInstances に、MFA の条件を追加する', '開発者が MFA で認証すれば、変更したタグで停止できます。')], 'ABAC では、許可の判定に使うタグの変更を、必ず制限します。')]),

dict(skill='6.1.K3 6.1.1',
 t='|アクセス許可の境界|で、ロールの作成を委任する',
 wrong='ロールの作成を 3 人だけで行う',
 right='境界を付けてロールの作成を委任する',
 need='開発チームにロールの作成を委任し、強い権限のロールは作成させたくない',
 cmp='''
 d=users:開発チーム | s-=role:IAM ロール／強い権限を共用 & c+=iam:AWS IAM／境界を条件に許可 | .
 k-=users:基盤チーム／3 人だけ | b+=iam:アクセス許可の境界／権限の上限 | r=role:IAM ロール／新しい関数用
 [cloud] s c b r
 - d>k 申請; k>r 9 日待ち; d>s bad 再利用
 + d>c; c>r 作成; b>r dash''',
 prob='ロールを作成できるのは 3 人だけで、月 240 件の申請が 9 日待ちだった。待てないチームは、強い権限の共用のロールを再利用していた',
 key='「ロールの作成を開発者に委任し、権限昇格を防ぐ」→ アクセス許可の境界を条件にした、iam:CreateRole の許可',
 kw=('ロールは変更せず、引き受けるときのセッションだけ、許可をさらに絞りたい', 'AssumeRole のセッションポリシー', 'ロールの許可との共通部分だけが有効'),
 d='''場 人のポリシーは、7 個にまとまりました。次は、プログラムのロールです。新しい関数やコンテナのたびに、専用のロールが必要です。
場 作成できるのは、基盤チームの 3 人だけです。待てないチームが共用のロールを使うと、使わない操作まで許可されます。
し 境界には、管理ポリシーを 1 つ指定します。境界は許可を与えません。アイデンティティベースのポリシーとの共通部分だけが、有効な許可です。
し 開発者が作成したロールは、管理者権限のポリシーをアタッチしても、境界を超える操作ができません。
ほ SCP は、アカウントのすべてのプリンシパルの上限です。境界は、1 つのロールかユーザーごとに設定します。
試 「境界で許可した操作が、AccessDenied になる」→ ロールのポリシーに、その操作の許可がないことを確認します。
注 S3 などのリソースベースのポリシーが、ロールのセッションの ARN に直接許可すると、境界では制限されません。''',
 fig=dict(title='|アクセス許可の境界|があるロールだけを作成させる', g='''
 . | x=role:IAM ロール／境界なし | b=iam:アクセス許可の境界／dev-boundary | .
 d=users:開発者 | i=iam:AWS IAM／作成の条件を確認 | r=role:IAM ロール／app-image-resize | l=lambda:AWS Lambda／新しい関数
 . | . | m=iam:AWS IAM／管理者権限のポリシー | s=s3:Amazon S3／商品画像
 [cloud] x b i r l m s [acct 開発チームのアカウント] x b i r l m s
 d>i 1; i>x 2 x; i>r 3; b>r 4 dash; m>r dash; r>l 5; l>s''', steps=['開発者は、境界 dev-boundary を指定して、ロールの作成をリクエストします。', '境界を指定しない作成は、AccessDenied になります。', '境界があり、名前が app- で始まるロールだけを作成できます。', '有効なのは、境界とポリシーの両方が許可する操作です。管理者権限を付けても、境界を超えません。', '開発者は iam:PassRole で、ロールを Lambda に渡します。渡せるサービスは Lambda と ECS だけです。'], d='''し 有効な許可は、SCP・境界・ロールのポリシーのすべてが許可する操作です。どれか 1 つで明示的に拒否すると、拒否されます。
し dev-boundary は、CloudFormation StackSets で、開発用のすべてのアカウントに同じ名前で作成します。
ほ Service Catalog の起動制約は、標準の構成の作成を委任する機能です。構成が決まっていないときは、境界が向きます。
試 「開発者が、ロールの権限をサービスに渡せない」→ iam:PassRole の許可か、`iam:PassedToService` の値を確認します。
注 境界の内容を変更できると、上限の意味がなくなります。境界のポリシーの変更と、境界の削除も拒否します。'''),
 code=dict(title='|アクセス許可の境界|を条件に、ロールの作成を許可する', sec='JSON ・ IAM', cap='境界が付いたロールの作成だけを許可し、境界の変更を拒否する、開発者のポリシー', lang='json', src='''{ "Version": "2012-10-17", "Statement": [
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
] }''', marks=[(6, 'PermissionsBoundary', 'この境界を指定したときだけ、作成とポリシーの追加を許可します。'), (11, 'PassedToService', 'ロールを渡せるサービスを、Lambda と ECS に限定します。'), (18, 'dev-boundary', '境界のポリシーの、新しいバージョンの作成と削除を拒否します。')], d='''し dev-boundary の中にも、同じ条件を書きます。作成したロールを使って、境界のないロールを作成することを防ぐためです。
し `Resource` の `role/app-*` で、名前が app- で始まるロールだけを対象にします。基盤チームの管理用のロールは変更できません。
ほ `iam:PolicyARN` の条件を使うと、アタッチできる管理ポリシーを限定できます。境界より細かい制限です。
注 サービスにリンクされたロールには、境界を設定できません。'''),
 table=dict(title='権限の上限を、|対象の範囲|で選ぶ', cols=['上限を決めるポリシー', '対象の範囲', '設定する人'], rows=[('SCP', 'アカウントの全プリンシパル', '組織の管理者'), ('RCP', '組織のアカウントのリソース', '組織の管理者'), ('アクセス許可の境界', '1 つのロールかユーザー', 'アカウントの管理者'), ('セッションポリシー', 'ロールの 1 回のセッション', 'ロールを引き受ける側'), ('VPC エンドポイントポリシー', 'エンドポイントを通る通信', 'ネットワークの担当')], hi=2, d='''し どのポリシーも、上限を決めるだけです。操作には、アイデンティティベースかリソースベースのポリシーの許可が別に必要です。
ほ 境界はロールに残る設定です。セッションポリシーは、引き受けるときに渡し、そのセッションだけに効きます。
試 「65 アカウントのすべてのロールで、特定の操作を禁止する」→ 境界を 1 つずつ設定せず、SCP を使います。
注 SCP と RCP は、管理アカウントには効きません。サービスにリンクされたロールの操作も制限しません。'''),
 quiz=[('開発者が、Lambda 関数用の IAM ロールを自分で作成できるようにしたい。ただし、作成したロールでは、IAM の管理と請求の操作をできないようにする。同じアカウントの管理者の作業には影響を与えたくない。どうするか。', [('アクセス許可の境界を作り、その指定を条件に iam:CreateRole などを許可する', '作成したロールの権限は、境界を超えません。管理者のロールには影響しません。'), ('SCP で、IAM の管理と請求の操作を拒否する', 'アカウントのすべてのプリンシパルに効くので、管理者の作業も止まります。'), ('開発者に IAMFullAccess を付け、CloudTrail で操作を監視する', '管理者権限のロールを作成できます。監視で見つかるのは、作成された後です。'), ('開発者がロールを引き受けるときに、セッションポリシーを渡す', '開発者のセッションだけを制限します。作成したロールの権限は制限できません。')], 'ロールの作成を委任するときは、アクセス許可の境界の指定を条件にします。'), ('IAM ロールのポリシーは s3:* を許可し、アクセス許可の境界は s3:GetObject と logs:* を許可している。SCP はすべてを許可し、ほかのポリシーはない。s3:PutObject と logs:PutLogEvents を呼び出すと、どうなるか。', [('どちらも拒否される', 'PutObject は境界に、PutLogEvents はロールのポリシーに、許可がありません。'), ('s3:PutObject だけが許可される', 'ロールのポリシーは許可していますが、境界にはない操作です。'), ('logs:PutLogEvents だけが許可される', '境界は上限を決めるだけです。ロールのポリシーに許可がなければ、拒否されます。'), ('どちらも許可される', '2 つのポリシーの許可は、足し合わされません。共通部分だけが有効です。')], '境界とロールのポリシーの、両方が許可する操作だけが有効です。')]),

dict(skill='6.1.K4 6.1.1',
 t='|SCP と RCP|で、組織の外との S3 の共有を拒否する',
 wrong='SCP とバケットポリシーで制限する',
 right='RCP で組織の外を拒否する',
 need='バケットポリシーを誤っても、データが組織の外に共有されないようにしたい',
 cmp='''
 q-=orgs:SCP／自社の ID の上限 | p+=orgs:RCP／リソースの上限 | .
 r=role:IAM ロール／自社の社員 | s=s3:Amazon S3／会員の名簿 | x=users:外部の会社
 [cloud] s r q p
 - x>s bad 読み取れる; r>s; q>r dash
 + x>s x 拒否; r>s; p>s dash''',
 prob='バケットポリシーのアカウント ID が 1 桁違い、外部の会社が会員の名簿を読めた。SCP は、外部の会社の ID には効かなかった',
 key='「組織の外のプリンシパルの操作を、全アカウントの S3 で拒否する」→ リソースコントロールポリシー（RCP）',
 kw=('全アカウントで、許可したリージョンだけを使わせたい', 'SCP の aws:RequestedRegion', 'IAM などのグローバルサービスは除外する'),
 d='''場 開発チームが、自分でロールを作成できるようになりました。あるチームは、取引先に商品の写真を渡すために、バケットポリシーを変更します。
場 同じバケットには、会員の名簿もありました。アカウント ID を 1 桁間違え、関係のない会社に読み取りを許可していました。
し RCP は、組織のアカウントにあるリソースの上限です。S3・KMS・SQS・STS・Secrets Manager など、対応するサービスに効きます。
し `aws:PrincipalOrgID` が自社の組織でない操作を拒否すると、4,800 のバケットすべてに効きます。
ほ S3 のブロックパブリックアクセスは、だれでも使える公開の設定を拒否します。特定の外部アカウントへの許可は止めません。
試 「組織のロールが、外部のバケットにデータをコピーすることを防ぐ」→ SCP で、`aws:ResourceOrgID` を条件に拒否します。
注 SCP と RCP は、管理アカウントには効きません。業務のデータを、管理アカウントに置かないようにします。''',
 fig=dict(title='|ID・リソース・ネットワーク|の 3 つで、組織の外を拒否する', g='''
 c=orgs:SCP／外部への書き込みを拒否 | . | p=orgs:RCP／組織の外の ID を拒否 | .
 r=ec2:Amazon EC2／店舗連携のロール | v=endpoint:ゲートウェイエンドポイント／自社の ID だけ | s=s3:Amazon S3／4,800 バケット | x=users:外部の会社／誤って許可した相手
 . | . | . | t=users:取引先の 6 社／例外として許可
 . | . | . | o=s3:Amazon S3／外部の会社のバケット
 [cloud] c p r v s [org みなと商店の組織] c p r v s [vpc] r v [vendor 組織の外] x t o
 p>s dash; x>s 1 x; t>s 2; r>v 3; v>s; c>r 4 dash; v>o 5 x''', steps=['RCP が、組織の外の ID による S3 の操作を拒否します。バケットポリシーの許可よりも優先されます。', '取引先の 6 社は、AWS アカウント ID を RCP の例外にします。AWS のサービスの書き込みも例外です。', 'エンドポイントのポリシーで、自社の組織の ID だけを許可し、外部の認証情報での操作を拒否します。', 'SCP で、組織のロールが、外部の会社のリソースに書き込む操作を拒否します。', '外部のバケットへのデータのコピーは、SCP とエンドポイントポリシーの両方で拒否されます。'], d='''し この 3 つの組み合わせが、データ境界です。SCP では aws:ResourceOrgID、RCP では aws:PrincipalOrgID を主に使います。
し RCP を付ける前に、Access Analyzer の外部アクセスの分析で、外部との共有を調べます。取引先の 6 社は、この結果から決めました。
ほ VPC エンドポイントポリシーが効くのは、そのエンドポイントを通る通信だけです。インターネットからの操作は、RCP で拒否します。
試 「攻撃者が、自分の認証情報で、社内のデータを自分のバケットに送る」→ SCP は効きません。VPC エンドポイントポリシーで拒否します。
注 最初は 1 つの OU だけに適用し、影響を確認してから広げます。組織のルートに一度に適用すると、正しい共有も止まるおそれがあります。'''),
 code=dict(title='|組織の外の ID|による操作を、RCP で拒否する', sec='JSON ・ AWS Organizations', cap='自社の組織・取引先・AWS のサービス以外からの操作を拒否する、リソースコントロールポリシー', lang='json', src='''{
  "Version": "2012-10-17",
  "Statement": [ {
    "Sid": "DenyOutsideOrg",
    "Effect": "Deny",
    "Principal": "*",
    "Action": [ "s3:*", "sqs:*", "kms:*", "secretsmanager:*" ],
    "Resource": "*",
    "Condition": {
      "StringNotEqualsIfExists": {
        "aws:PrincipalOrgID": "o-minato0001",
        "aws:PrincipalAccount": [ "444455556666" ]
      },
      "BoolIfExists": {
        "aws:PrincipalIsAWSService": "false"
      }
    }
  } ]
}''', marks=[(6, '*', '組織の外の ID にも効きます。SCP が効くのは、自社の組織の ID だけです。'), (12, '444455556666', '例外にする取引先のアカウント ID です。6 社分を並べます。'), (15, 'PrincipalIsAWSService', 'CloudTrail などの、AWS のサービスによる書き込みを例外にします。')], d='''し `StringNotEqualsIfExists` の 2 つの条件キーは、AND で評価されます。自社の組織でも取引先でもない ID だけを拒否します。
し 自分で作る RCP に書けるのは Deny だけです。`Action` を `*` だけにはできず、`s3:*` のようにサービスを書きます。
ほ AWS のサービスを通じた、ほかの組織からの操作は、`aws:SourceOrgID` を条件にした別のステートメントで拒否します。
注 `IfExists` を付けると、匿名のリクエストのように条件キーがない操作も、拒否の対象になります。'''),
 table=dict(title='組織全体の上限を、|拒否する操作|で選ぶ', cols=['拒否する操作', 'ポリシーの種類', '主な条件キー・設定'], rows=[('許可していないリージョンの利用', 'SCP', 'aws:RequestedRegion'), ('外部の ID による、組織のリソースの操作', 'RCP', 'aws:PrincipalOrgID'), ('組織の ID による、外部のリソースの操作', 'SCP', 'aws:ResourceOrgID'), ('外部の認証情報による、VPC からの操作', 'VPC エンドポイントポリシー', 'aws:PrincipalOrgID'), ('AMI やスナップショットの公開', 'EC2 ポリシー（宣言型ポリシー）', '公開のブロック')], hi=1, d='''し SCP で許可が有効になるには、組織のルートからアカウントまでの、すべての階層での許可が必要です。拒否は、1 つの階層にあれば効きます。
ほ 宣言型ポリシーは、API の操作ではなく、サービスの設定を維持します。新しい API が増えても、公開は拒否されたままです。
試 「社内のネットワークの外からの操作を、全アカウントで拒否する」→ SCP の aws:SourceIp と aws:SourceVpc です。
注 1 つのルート・OU・アカウントにアタッチできる SCP は 10 個、1 つの SCP の長さは 10,240 文字までです。'''),
 quiz=[('AWS Organizations の全アカウントの S3 バケットで、バケットポリシーの内容に関係なく、組織の外のプリンシパルの操作を拒否したい。AWS のサービスからの書き込みは続ける。最も少ない運用の負担で実現するには、どうするか。', [('RCP で、aws:PrincipalOrgID が自社でない操作を拒否し、AWS のサービスを例外にする', '全アカウントのバケットに効き、新しいバケットへの設定も不要です。'), ('SCP で、aws:PrincipalOrgID が自社でない操作を拒否する', 'SCP が効くのは、自社の組織のプリンシパルだけです。外部の会社の操作は拒否できません。'), ('S3 のブロックパブリックアクセスを、組織の全アカウントで有効にする', '公開の設定を拒否する機能です。特定の外部アカウントへの許可は止まりません。'), ('IAM Access Analyzer で、組織を信頼ゾーンにした外部アクセスの分析を有効にする', '外部と共有しているバケットを検出しますが、操作は拒否できません。')], '組織の外からのリソースの操作は、RCP で全アカウントをまとめて拒否します。'), ('メンバーアカウントの管理者ロールは、AdministratorAccess を持つ。ムンバイリージョンで EC2 を起動すると、「explicit deny in a service control policy」で拒否された。このアカウントだけで起動を許可するには、どうするか。', [('組織の管理者が、このアカウントを SCP のリージョンの制限の例外にする', 'SCP の明示的な拒否は、アカウントの中の許可では上書きできません。'), ('管理者ロールに、ムンバイリージョンでの ec2:RunInstances の許可を追加する', '許可はすでにあります。SCP の明示的な拒否が優先されます。'), ('管理者ロールに設定した、アクセス許可の境界を外す', 'エラーの原因は SCP です。境界を外しても、結果は変わりません。'), ('メンバーアカウントのルートユーザーで起動する', 'SCP は、メンバーアカウントのルートユーザーにも効きます。')], 'エラーに SCP と表示されたら、組織の管理者が SCP を変更します。')]),

dict(skill='6.1.3',
 t='|Secrets Manager|で、DB のパスワードを自動で変更する',
 wrong='パスワードを手作業で変更する',
 right='30 日ごとにパスワードを自動変更',
 need='IAM ロールに替えられないパスワードを、アプリを停止せずに、短い間隔で変更したい',
 cmp='''
 . | a=lambda:AWS Lambda／請求のバッチ | d=rds:Amazon RDS／会計の DB
 u-=user:担当者 | m+=secrets:AWS Secrets Manager／30 日ごと | f+=lambda:AWS Lambda／ローテーション関数
 [cloud] a d m f
 - u>d 変更; u>a bad 更新漏れ; a>d bad 認証エラー
 + a>m 取得; a>d; m>f 開始; f>d 変更''',
 prob='DB のパスワードを年 1 回の深夜に手作業で変更していた。請求のバッチの設定を更新し忘れ、翌朝の請求書の発行がすべて止まった',
 key='「DB のパスワードを、アプリを停止せずに自動で変更する」→ Secrets Manager の交代ユーザーのローテーション',
 kw=('RDS のマスターユーザーのパスワードを、Lambda 関数を作らずに変更したい', 'RDS と Secrets Manager のマネージドローテーション', 'ManageMasterUserPassword を有効にする'),
 d='''場 組織の外との共有は、RCP で拒否できました。残る課題は、IAM ロールに替えられない DB のパスワードです。自動のローテーションは、テスト用の DB だけでした。
場 本番の会計の DB は、48 の手順で年 1 回変更します。昨年は、1 つのバッチの設定に、前のパスワードが残っていました。
し 交代ユーザーのローテーションは、権限が同じ 2 つの DB ユーザーを交互に使います。2 つ目は、1 回目のローテーションで自動で作られます。
し 使っていないユーザーのパスワードを変更するので、アプリが使用中のパスワードは、次の回まで有効です。
ほ シングルユーザーは、使用中のユーザーのパスワードを変更します。アプリが新しい値を取得するまで、接続が失敗することがあります。
試 「DB のパスワードを保存しない」→ RDS と Aurora の IAM データベース認証です。15 分間有効なトークンで接続します。
注 DB ユーザーの権限を変更するときは、2 つのユーザーの両方を変更します。''',
 fig=dict(title='|使っていない DB ユーザー|のパスワードを変更し、切り替える', g='''
 . | o=secrets:AWS Secrets Manager／シークレットのレプリカ | . | . | .
 . | s=secrets:AWS Secrets Manager／会計の DB のシークレット | . | n=sns:Amazon SNS／失敗の通知 | u=users:担当者
 a=lambda:AWS Lambda／請求のバッチ | d=rds:Amazon RDS／会計の DB | f=lambda:AWS Lambda／ローテーション関数 | w=cloudwatch:CloudWatch アラーム／関数のエラー | .
 [cloud] o s n a d f w [region 大阪リージョン] o [region 東京リージョン] s n a d f w [vpc] a d f
 s>f 1; f>d 2; a>s 3; a>d 4; f>w 5; w>n; n>u; s>o 6 dash''', steps=['Secrets Manager が、30 日ごとにローテーション関数を呼び出します。', '関数が、使っていないほうの DB ユーザーのパスワードを変更し、接続を確認します。', '関数が、AWSCURRENT のラベルを新しい値に移します。請求のバッチは、このラベルの値を取得します。', '請求のバッチは、新しいユーザーで接続します。前のユーザーも、次の回まで接続できます。', '関数が失敗すると、CloudWatch アラームと SNS で担当者に通知します。前の値は、そのまま使えます。', '新しい値は、大阪リージョンのレプリカにも自動で複製されます。'], d='''し ローテーション関数は、createSecret・setSecret・testSecret・finishSecret の 4 つのステップの順に呼び出されます。
し AWS のキャッシュ用のライブラリは、取得した値を既定で 1 時間使います。バッチのたびに Secrets Manager を呼び出さずに済みます。
ほ Parameter Store の SecureString もパスワードを暗号化して保存できますが、自動のローテーションの機能はありません。
試 「シークレットが 90 日以内に変更されたかを、全アカウントで確認する」→ AWS Config の `secretsmanager-secret-periodic-rotation` ルールです。
注 VPC の関数は、DB と Secrets Manager の両方に接続します。セキュリティグループと、インターフェイスエンドポイントを確認します。'''),
 code=dict(title='|交代ユーザーのローテーション|を、30 日ごとに設定する', sec='YAML ・ AWS CloudFormation', cap='AWS が用意したローテーション関数で、2 つの DB ユーザーを交互に使うテンプレート', lang='yaml', src='''Transform: AWS::SecretsManager-2024-09-16
Resources:
  BillingSecret:
    Type: AWS::SecretsManager::Secret
    Properties:
      GenerateSecretString:
        SecretStringTemplate: !Sub
          '{"username":"billing","masterarn":"${AdminSecret}"}'
        GenerateStringKey: password
      ReplicaRegions: [ { Region: ap-northeast-3 } ]
  Rotation:
    Type: AWS::SecretsManager::RotationSchedule
    DependsOn: Attachment    # シークレットと DB の関連付け
    Properties:
      SecretId: !Ref BillingSecret
      RotationRules: { ScheduleExpression: "rate(30 days)",
                       Duration: 2h }
      HostedRotationLambda:
        RotationType: PostgreSQLMultiUser
        SuperuserSecretArn: !Ref AdminSecret
        VpcSecurityGroupIds: !Ref RotationSecurityGroup''', marks=[(8, 'masterarn', 'スーパーユーザーのシークレットです。関数が、DB ユーザーの作成と変更に使います。'), (17, '2h', 'ローテーションを実行する時間帯の長さです。'), (19, 'MultiUser', '交代ユーザーの戦略です。SingleUser を選ぶと、1 つのユーザーを変更します。')], d='''し `HostedRotationLambda` を書くと、AWS が用意したローテーション関数が作成されます。関数のコードを書く必要はありません。
し `SuperuserSecretArn` は、関数にシークレットの読み取りを許可する設定です。`masterarn` は、関数が読む値なので、両方が必要です。
ほ RDS のマスターユーザーだけなら、`ManageMasterUserPassword` で足ります。ローテーション関数は作成されません。
注 VPC のサブネット（`VpcSubnetIds`）と、`Attachment` と `AdminSecret` の定義は省きました。'''),
 table=dict(title='認証情報のローテーション方法を、|種類|で選ぶ', cols=['認証情報の種類', 'ローテーションの方法', '設定の要点'], rows=[('RDS・Aurora のマスターユーザー', 'マネージドローテーション', 'Lambda 関数は不要'), ('アプリ用の DB ユーザー', '交代ユーザーのローテーション', 'スーパーユーザーのシークレットが必要'), ('対応する外部サービスの認証情報', 'マネージド外部シークレット', 'Okta・Datadog・GitLab など'), ('そのほかの API キー', '自作のローテーション関数', '4 つのステップを実装する'), ('IAM ユーザーのアクセスキー', 'IAM ロールに切り替える', '残すキーは、2 個目を作って交代する')], hi=1, d='''し アクセスキーは、1 つの IAM ユーザーに 2 個まで作成できます。2 個目に切り替え、1 個目を無効にし、影響がなければ削除します。
し ローテーションの間隔は、最短で 4 時間です。
ほ AWS Certificate Manager は、証明書を更新するサービスです。パスワードと API キーは、Secrets Manager で管理します。
試 「外部の SaaS の API キーを、関数を作らずに変更する」→ 対応するサービスなら、マネージド外部シークレットです。
注 カスタマーマネージドキーで暗号化したシークレットの取得には、GetSecretValue と kms:Decrypt の両方の許可が必要です。'''),
 quiz=[('アプリが、専用の DB ユーザーで Aurora PostgreSQL に接続する。パスワードを 30 日ごとに自動で変更し、変更の間も接続エラーを出したくない。アプリの再試行の処理は変更できない。どうするか。', [('Secrets Manager で、交代ユーザーのローテーションを設定する', '使用中のパスワードは次の回まで有効なので、変更の間も接続できます。'), ('Secrets Manager で、シングルユーザーのローテーションを設定する', '変更した直後に、前のパスワードを使う接続が拒否されることがあります。'), ('Aurora で ManageMasterUserPassword を有効にする', 'マスターユーザーだけが対象です。アプリ専用の DB ユーザーは変更されません。'), ('Parameter Store の SecureString に保存し、30 日の有効期限を設定する', '期限の通知と削除の設定です。DB のパスワードは変更されません。')], '接続エラーを出さずに変更するときは、交代ユーザーのローテーションを選びます。'), ('RDS のパスワードのローテーションを設定した。関数は DB と同じプライベートサブネットで動き、DB には接続できるが、Secrets Manager の API の呼び出しがタイムアウトする。NAT ゲートウェイはない。どう直すか。', [('VPC に、Secrets Manager のインターフェイスエンドポイントを作成する', '関数が、インターネットを通らずに Secrets Manager の API を呼び出せます。'), ('DB のセキュリティグループで、関数からの接続を許可する', 'DB には、すでに接続できています。Secrets Manager への経路は変わりません。'), ('ローテーションの時間帯（Duration）を長くする', '実行を始められる時間が長くなるだけです。API への経路は作られません。'), ('関数の実行ロールに、secretsmanager:GetSecretValue を許可する', '許可の不足なら、タイムアウトではなく AccessDenied になります。')], 'VPC のローテーション関数には、DB と Secrets Manager の両方への経路が必要です。')])]
SERVICES = [('role', 'IAM ロール', 'プログラムと社員に、一時認証情報で権限を渡す'),
 ('idc', 'IAM Identity Center', '会社の IdP と連携し、65 アカウントへのアクセスを管理する'),
 ('sts', 'AWS STS', 'ロールの引き受けに応じて、一時認証情報を発行する'),
 ('iam', 'IAM Roles Anywhere', '店舗のサーバーを、X.509 証明書で認証する'),
 ('iam', 'IAM Access Analyzer', '使った操作からポリシーの案を作り、外部との共有を見つける'),
 ('orgs', 'AWS Organizations', 'SCP と RCP で、組織全体の権限の上限を決める'),
 ('secrets', 'AWS Secrets Manager', 'DB のパスワードを保存し、30 日ごとに変更する'),
 ('cloudtrail', 'AWS CloudTrail', 'だれが、どの API を呼び出したかを記録する')]
SOURCES = ['https://docs.aws.amazon.com/rolesanywhere/latest/userguide/trust-model.html|IAM Roles Anywhere：信頼モデル',
 'https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html|IAM Identity Center：アクセス許可セット',
 'https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html|IAM Access Analyzer：ポリシー生成',
 'https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-custom-policy-checks.html|IAM Access Analyzer：カスタムポリシーチェック',
 'https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html|IAM：属性ベースのアクセスコントロール（ABAC）',
 'https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html|IAM：アクセス許可の境界',
 'https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html|Organizations：リソースコントロールポリシー（RCP）',
 'https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotation-strategy.html|Secrets Manager：ローテーション戦略',
 'https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-partners.html|Secrets Manager：マネージド外部シークレットの対応サービス']
