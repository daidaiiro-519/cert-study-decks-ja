# -*- coding: utf-8 -*-
"""DOP-C02 分野2 その2（タスク 2.2：アカウントの作成・登録・保護の自動化）の原稿。"""
META = dict(gl_per=10,
 id='dop-2b',
 task='2.2',
 title='アカウントの自動化',
 part_title='分野2 その2',
 task_ja='複数アカウント・複数リージョンの環境で、アカウントの作成・登録・保護を自動化する',
 hero=('アカウントを、', '最初から正しく作る'),
 hero_sub='AWS Organizations・AWS Control Tower・Account Factory for Terraform・Amazon EventBridge・AWS IAM・Amazon GuardDuty・AWS Security Hub CSPM',
 intro='リソースはコードで作れるようになりました。次は、リソースを置く 46 のアカウントです。アカウントの作成・移管・保護を自動にします。',
 how_title='アカウントは、|OU → 作成 → 保護|の順に設計する',
 how=[('1. OU', 'blue', 'orgs:AWS Organizations|役割と環境の OU -> controltower:AWS Control Tower|標準の設定', ['OU は、役割と環境で分けます。', '部署とコストの分類は、タグで行います。', '管理アカウントでは、アプリを動かしません。']), ('2. 作成と移管', 'purple', 'git:Git リポジトリ|アカウントの申請 -> controltower:Account Factory|作成と登録', ['作成の申請は、Git のプルリクエストで承認します。', '作成後の作業は、完了イベントで始めます。', '買収した会社のアカウントは、直接移管します。']), ('3. 保護', 'green', 'orgs:SCP|権限の上限 -> guardduty:Amazon GuardDuty|全アカウントで有効', ['SCP で、管理者の操作も制限します。', 'ルートユーザーの認証情報を削除します。', '検出結果は、監査アカウントに集約します。'])],
 goal='申請から 35 分で、保護されたアカウントを渡せる構成',
 back='7 つの間違いを直した構成',
 closing=('アカウントの設定を、', '組織の単位で自動化する'),
 rules=[('SCP は、アカウントでなく OU に適用する', '新しいアカウントにも、OU に入れるだけで適用される'), ('作成後の作業は、完了イベントで始める', 'クォータの引き上げと権限の割り当ても、漏れない'), ('セキュリティは、監査アカウントに委任する', '管理アカウントでの日常の作業を、最小限にする')],
 next='次は「分野2 その3・運用の自動化」（タスク 2.3）',
 terms={'Account Factory for Terraform': 'Control Tower のアカウントを、Terraform のパイプラインで作成・設定する機能（AFT）', 'Account Factory Customization': 'Control Tower の画面で、作成するアカウントに設定のテンプレートを適用する機能（AFC）', 'クロスリージョン集約': 'Security Hub CSPM で、ほかのリージョンの検出結果を、ホームリージョンに集める設定', 'ホームリージョン': 'Control Tower や Security Hub CSPM で、組織の設定と結果の管理に使うリージョン', 'CloudFormation Hooks': 'リソースの作成・更新・削除の前に設定を検証し、基準に合わない操作を止める機能', 'AFC': 'Account Factory Customization。Control Tower の画面で、作成するアカウントに設定のテンプレートを適用する機能', 'ベースライン': 'Control Tower が、登録したアカウントに作成する標準の設定。ログの記録や監査用のロールを含む', 'カスタマイズ': 'AFT で、作成したアカウントに追加で適用する Terraform の設定。全アカウント共通とアカウント別がある', '自動登録': '登録済みの OU に移動するだけで、アカウントにコントロールとベースラインを適用する Control Tower の機能', '移行用 OU': '移管したアカウントを最初に入れ、緩い SCP で動作を確認するための OU', 'ワンタイムパスコード': '本人の確認のために、メールアドレスに 1 回ごとに送られる番号', 'FullAWSAccess': 'すべての操作を許可する AWS マネージドの SCP。SCP を有効にすると、すべての階層に自動で付く', 'AssumeRoot': 'メンバーアカウントのルートの権限を、1 種類の作業だけ、最長 15 分使うための AWS STS の操作', 'AssumeRole': 'IAM ロールを引き受け、一時認証情報を受け取る AWS STS の操作', 'タスクポリシー': 'AssumeRoot で行える作業を決める AWS マネージドポリシー。5 種類から 1 つ選ぶ', '中央設定': 'Security Hub CSPM の標準とコントロールを、委任管理者が OU ごとの設定ポリシーで管理する方法', 'EC2 ポリシー': '宣言型ポリシーの 1 つ。AMI の公開のブロックなど、EC2・VPC・EBS の設定を組織で強制する', '宣言型ポリシー': 'サービスの設定そのものを、組織の単位で決めて維持する Organizations のポリシー', 'イベントパターン': 'EventBridge のルールで、処理するイベントの条件を定義する JSON', 'リクエストテンプレート': '組織で新しく作成するアカウントに、決めたクォータの引き上げを自動でリクエストする設定', '運用のイベントバス': 'アカウントの作成など、運用のイベントを集める、運用アカウントのカスタムイベントバス', 'コストカテゴリ': 'アカウントやタグの条件で、コストを部署などの分類にまとめる設定', '検証用の OU': '新しい SCP を先に適用し、影響を確認するための OU', '認証情報': 'パスワード・アクセスキー・MFA デバイスなど、本人であることを確認するための情報'},
 d_how='''章 タスク 2.2 で問われるのは、OU の構造、アカウントの作成と設定の自動化、SCP とロールの引き受け、組織全体のセキュリティサービスの管理です。
章 共通する考え方は「設定をアカウントごとに行わない」です。OU・イベント・委任管理者の単位で、組織全体に適用します。
読 左の列から順に設計します。OU が決まっていないと、作成したアカウントの登録先と、適用する SCP が決まりません。''',
 d_task='''章 役割と環境の OU を作り、Control Tower と AFT でアカウントの作成と設定を標準化します。
章 既存の組織のアカウントを、制限のない期間を作らずに、自社の組織に移管します。
章 SCP・ルートアクセスの一元管理・委任管理者で、すべてのアカウントを保護します。
読 ケース 1〜4 がアカウントの構造・作成・移管、ケース 5〜7 が保護です。''',
 goal_g='''
 g=git:Git リポジトリ／アカウントの申請#2 | a=controltower:Account Factory for Terraform／申請の処理#2 | b=eventbridge:EventBridge イベントバス／運用のイベント#3 | s=sfn:AWS Step Functions／8 つの作業#3 | m=lambda:AWS Lambda／口コミのアプリ
 . | c=controltower:AWS Control Tower／作成と自動登録#2,4 | e=eventbridge:EventBridge ルール／作成の成功#3 | h=securityhub:AWS Security Hub CSPM／東京に集約#7 | d=guardduty:Amazon GuardDuty／委任管理者#7
 z=users:さざなみ雑貨／招待を承認#4 | o=orgs:AWS Organizations／OU と SCP#1,5 | . | r=iam:IAM ルートアクセスの一元管理／委任管理者#6 | .
 [cloud] a c e o b s m r d h [acct AFT 管理アカウント] a [acct 管理アカウント] c e o [acct 運用アカウント] b s [acct 監査アカウント] r d h [acct 65 のアカウント] m
 g>a; a>c; c>e; e>b; b>s; s>m; z>o; o>c; o>r dash 委任; m>d; d>h''',
 d_goal='''章 作成は Git の申請で始まり、完了イベントの後の 8 つの作業まで自動です。申請した開発チームは、保護されたアカウントを 35 分で受け取ります。
章 SCP は OU に入った時点で適用され、GuardDuty は組織への参加の後に自動で有効になります。組織で作成したアカウントには、ルートの認証情報が最初からありません。
読 上の段が、申請から設定までの流れです。左下が、買収した会社のアカウントを受け入れる管理アカウントです。
読 右下の監査アカウントは、3 つのセキュリティ機能の委任管理者です。GuardDuty の検出結果は、Security Hub CSPM にも集まります。''',
 names={'Account Factory for Terraform': ('Control Tower のアカウントを、Git のコードと Terraform のパイプラインで作成・設定する仕組み（AFT）', 'https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html'), 'IAM ルートアクセスの一元管理': ('メンバーアカウントのルートユーザーの認証情報の削除と、ルートの権限が必要な作業を、組織でまとめて行う IAM の機能', 'https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html'), 'Service Quotas': ('AWS のサービスごとのクォータを確認し、引き上げをリクエストするサービス', 'https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html')},
 no=('環境', '分類', 'アカウント', 'AWS アカウント', 'イベント', 'リソース', 'リージョン', 'ポリシー', 'バージョン', 'ツール', 'アタッチ', 'インシデント', 'ガバナンス', 'クエリ', 'コンプライアンス', 'ソリューション', 'モニタリング', 'リクエスト', 'プロビジョニング', '時系列', '設定管理', 'SDLC', 'IaC', 'EC2', 'S3', 'Lambda', 'Allow', 'Athena', 'CNAME', 'クロスアカウント'))
CASES = [
dict(skill='2.2.K1',
 t='|AWS Organizations の OU|を、役割と環境で分ける',
 wrong='部署ごとに OU を作成する',
 right='役割と環境で OU を作成する',
 need='本番と検証に、別の制限を適用したい。部署の変更で、アカウントを移動したくない',
 cmp='''
 s=orgs:SCP／本番の制限 | a-=orgs:AWS Organizations／営業部の OU & p+=orgs:AWS Organizations／Prod の OU | x=ecs:Amazon ECS／本番のアプリ
 . | n+=orgs:AWS Organizations／NonProd の OU | y=ecs:Amazon ECS／検証のアプリ
 - s>a bad 例外 37 件; a>x; a>y
 + s>p; p>x; n>y''',
 prob='部署ごとの 11 の OU に、本番と検証のアカウントが混在していた。部署の変更のたびに移動し、SCP の例外は 37 件に増えた',
 key='「環境ごとに別の制限を適用する」→ 役割と環境で OU を作成し、SCP を OU にアタッチする。部署はタグで管理する',
 kw=('複数の部署が使うアカウントのコストを、部署ごとに集計したい', 'コスト配分タグかコストカテゴリ', '集計のために、OU を部署ごとに分ける必要はない'),
 d='''場 28 の開発チームは、標準の環境をコードで作れるようになりました。次に、口コミのアプリ用のアカウントを作成します。
場 ところが、どの OU に入れるかが決まりません。営業部の OU には本番と検証が混在し、本番の制限をかけると、検証の作業が止まります。
し OU にアタッチした SCP は、その OU と、下の階層の OU のアカウントすべてに適用されます。OU は、ルートの下に 5 階層まで作成できます。
し アカウントを別の OU に移動すると、元の OU の SCP は外れ、移動先の OU の SCP が適用されます。
ほ 1 つのアカウントの中を IAM ロールで分ける方法では、クォータと請求が共有され、誤操作の影響も本番に及びます。
試 「開発チームの負荷テストが、本番の API のスロットリングを起こす」→ クォータはアカウントごとなので、アカウントを分けます。''',
 fig=dict(title='アカウントを|役割の OU|に分け、SCP とログを管理する', g='''
 b=ec2:Amazon EC2／開発者の検証用 | n=ecs:Amazon ECS／検証アカウント | c=codepipeline:AWS CodePipeline／ツールアカウント
 o=orgs:AWS Organizations／OU と SCP | p=ecs:Amazon ECS／本番アカウント | .
 t=cloudtrail:AWS CloudTrail／組織の証跡 | l=s3:Amazon S3／ログアーカイブアカウント | a=role:IAM ロール／監査アカウント
 [acct 管理アカウント] o t [ou Infrastructure OU] c [ou NonProd OU] n [ou Prod OU] p [ou Security OU] a l [ou Sandbox OU] b
 o>p 1 SCP; o>b 2 SCP; c>n 3; c>p; t>l 4; a>l 5''', steps=['管理アカウントで、本番用の SCP を Prod の OU にアタッチします。', 'Sandbox の OU には、高額なインスタンスを拒否する SCP をアタッチします。', 'ツールアカウントのパイプラインが、NonProd で検証したアーティファクトを、Prod にもデプロイします。', '組織の証跡が、全アカウントの CloudTrail のログを、ログアーカイブアカウントの S3 に保存します。', '監査の担当者は、監査アカウントからログを読み取ります。本番の担当者は、ログを削除できません。'], d='''し Control Tower は、管理アカウント・ログアーカイブアカウント・監査アカウントを、共有アカウントとして使います。
し 閉鎖を待つアカウントは Suspended の OU に移動し、すべての操作を拒否する SCP を適用します。
ほ Control Tower を使うと、OU ごとに予防・検出・プロアクティブのコントロールを有効にできます。Organizations だけなら、SCP などを自分で作成します。
試 「ログを改ざんされない場所に集めたい」→ アプリのアカウントではなく、専用のログアーカイブアカウントに保存します。
注 管理アカウントには SCP が適用されません。そのため、アプリや CI/CD のパイプラインを置きません。'''),
 code=dict(title='OU と SCP を、|CloudFormation|で管理する', sec='AWS CloudFormation ・ AWS Organizations', cap='Workloads と Prod の OU を作成し、Prod に SCP をアタッチするテンプレート', lang='yaml', src='''Workloads:
  Type: AWS::Organizations::OrganizationalUnit
  DeletionPolicy: Retain
  Properties: { Name: Workloads, ParentId: !Ref RootId }
Prod:
  Type: AWS::Organizations::OrganizationalUnit
  DeletionPolicy: Retain
  Properties: { Name: Prod, ParentId: !Ref Workloads }
ProdLimits:
  Type: AWS::Organizations::Policy
  Properties:
    Name: prod-limits
    Type: SERVICE_CONTROL_POLICY
    TargetIds: [ !Ref Prod ]
    Content:
      Version: "2012-10-17"
      Statement:
        - Effect: Deny
          Action: [ organizations:LeaveOrganization ]
          Resource: "*"''', marks=[(3, 'Retain', 'スタックを削除しても、OU は残ります。'), (13, 'SERVICE_CONTROL_POLICY', '権限の上限を決めるポリシーです。権限は付与しません。'), (14, 'TargetIds', 'OU を指定します。OU に入るすべてのアカウントに適用されます。')], d='''し 1 つのルート・OU・アカウントに、SCP を 10 個までアタッチできます。1 つの SCP は 10,240 文字までです（2026 年 5 月に、5 個・5,120 文字から引き上げ）。
し TargetIds には、ルート・OU・アカウントの ID を複数指定できます。
ほ タグポリシーやバックアップポリシーも、同じリソースタイプで作成します。Type の値だけが変わります。
注 2026 年 7 月から、コンソールで新しく作成した組織には、組織からの脱退とアカウントの閉鎖を拒否する SCP が既定で付きます。以前からの組織では、自分で作成します。'''),
 table=dict(title='アカウント・OU・タグを、|分ける目的|で選ぶ', cols=['分ける対象', '使う単位', '理由'], rows=[('本番と検証', 'アカウントと OU', '適用する制限と、障害の影響の範囲が違う'), ('アプリごと', 'アカウント', 'クォータとコストを分けられる'), ('ログと監査', '専用のアカウント', 'アプリの担当者による削除を防ぐ'), ('部署・プロジェクト', 'タグ・コストカテゴリ', '組織変更で変わる'), ('担当者の権限', 'アクセス許可セット', '担当者の異動で変わる')], hi=0, d='''し 1 つの OU に、別の OU を入れられます。Workloads の下に、Prod と NonProd を作成しています。
し 1 つのアカウントが入る OU は、1 つだけです。複数の分類で集計したいときは、タグを使います。
ほ VPC で本番と検証を分ける方法では、IAM とクォータがアカウント全体で共有されます。
試 「部署ごとに請求を分けたいが、OU は変更しない」→ コスト配分タグを有効にして、部署ごとに集計します。'''),
 quiz=[('Organizations で 46 のアカウントを管理している。本番には厳しい制限、検証には緩い制限を適用したい。部署は年に 2 回変わる。運用の負担が最も少ない OU の構造はどれか。', [('本番・検証・セキュリティ・共通基盤の役割で OU を作成し、部署はタグで管理する', 'SCP を OU に 1 回アタッチするだけです。部署が変わっても、アカウントを移動しません。'), ('部署ごとに OU を作成し、その下に本番と検証の OU を作成する', '部署の数だけ、同じ SCP のアタッチが必要です。部署の変更で移動も発生します。'), ('1 つの OU に全アカウントを入れ、SCP の条件で検証アカウントを除外する', 'アカウントが増えるたびに、SCP の条件の変更が必要です。'), ('本番と検証を 1 つのアカウントにまとめ、IAM ロールで分ける', 'クォータを共有するので、検証の負荷が本番に影響します。')], 'OU は役割と環境で作成し、部署はタグで管理します。'), ('組織のルートに、東京と大阪以外のリージョンを拒否する SCP をアタッチした。メンバーアカウントでは拒否されるが、管理アカウントではほかのリージョンも使える。原因はどれか。', [('SCP は、管理アカウントのユーザーとロールには適用されない', 'ルートにアタッチしても、管理アカウントだけは制限されません。'), ('管理アカウントに、SCP を直接アタッチしていない', '直接アタッチしても、管理アカウントには適用されません。'), ('管理アカウントで、SCP のポリシータイプを有効にしていない', 'ポリシータイプは、組織のルートで有効にします。メンバーアカウントで拒否されているので、有効です。'), ('管理アカウントで、使わないリージョンを無効にしていない', 'リージョンの有効化は、アカウントの設定です。SCP が適用されるかどうかには関係しません。')], '管理アカウントには SCP が適用されないので、アプリを置きません。')]),

dict(skill='2.2.1',
 t='|Account Factory for Terraform|で、アカウントを作成する',
 wrong='画面から手作業で作成・設定する',
 right='Git のコードと AFT で自動化する',
 need='申請から 1 時間以内に、標準の設定が済んだアカウントを渡したい',
 cmp='''
 u=users:基盤チーム | c=controltower:Control Tower Account Factory／アカウントの作成 | v=vpcsvc:Amazon VPC／口コミのアカウント
 g+=git:Git リポジトリ／申請のコード | a+=controltower:Account Factory for Terraform／作成と設定 | .
 [cloud] c a v
 - u>c 画面で入力; c>v 作成; u>v bad 手作業で設定
 + u>g 承認; g>a; a>c; a>v 自動で設定''',
 prob='画面でアカウントを作成し、ランブックを見ながら手作業で設定していた。渡すまでに 9 日かかり、毎回 2〜3 項目の設定が漏れた',
 key='「アカウントの作成と設定を、Terraform と Git で管理する」→ Account Factory for Terraform（AFT）',
 kw=('Control Tower の画面で、設定のテンプレートを選んでアカウントを作成したい', 'Account Factory Customization（AFC）', 'Git のパイプラインは要らない。画面だけで完結する'),
 d='''場 OU の構造が決まり、口コミのチームからアカウントの申請が届きました。
場 基盤チームの担当者が、ほかの仕事の合間に設定したので 9 日かかりました。渡した後で、ログの保存の設定が 1 つ漏れていたと分かります。
し AFT は、Control Tower の管理アカウントとは別に、専用の AFT 管理アカウントで動きます。Terraform のモジュールとして導入します。
し 申請・全アカウント共通の設定・アカウント別の設定・作成時の処理を、4 つのリポジトリに分けて管理します。
ほ CloudFormation StackSets は、既存のアカウントに設定を配布する機能です。アカウントの作成と、Control Tower への登録は行いません。
試 「申請の履歴と承認を残す」→ プルリクエストで承認する AFT です。申請の理由も、コードに記録できます。''',
 fig=dict(title='|申請のコードの承認|から、アカウントの作成と設定を始める', g='''
 u=users:口コミのチーム | p=codepipeline:AWS CodePipeline／申請の適用 | q=sqs:Amazon SQS／申請のキュー | l=lambda:AWS Lambda／作成の呼び出し | f=controltower:Control Tower Account Factory／作成と登録
 g=git:Git リポジトリ／申請のコード | b=codebuild:AWS CodeBuild／Terraform の適用 | s=sfn:AWS Step Functions／設定の順番を管理 | e=eventbridge:EventBridge イベントバス／AFT 専用 | r=eventbridge:EventBridge ルール／作成の完了
 . | v=vpcsvc:Amazon VPC／標準のネットワーク | . | . | .
 [cloud] p q l f b s e r v [acct AFT 管理アカウント] p q l b s e [acct 管理アカウント] f r [acct 口コミの本番アカウント] v
 u>g 1; g>p; p>q 2; q>l; l>f 3; f>r; r>e 4; e>s; s>b; b>v 5''', steps=['口コミのチームが、申請のコードをプルリクエストで送信し、基盤チームが承認します。', 'CodePipeline が Terraform を実行して申請を記録し、処理の依頼が SQS のキューに入ります。', 'Lambda 関数が Account Factory を呼び出し、アカウントを作成して、指定の OU に登録します。', '作成の完了イベントを、管理アカウントのルールが AFT 専用のイベントバスに転送します。', 'Step Functions が、共通の設定とアカウント別の設定を、CodeBuild の Terraform で順に適用します。'], d='''し 申請は DynamoDB のテーブルに記録されます。変更が SQS の FIFO キューに入り、Lambda 関数が 5 分ごとに確認します。
し 口コミのアカウントの作成は、35 分で完了しました。ネットワークの設定も、同じパイプラインで適用済みです。
ほ AFT の作成方法は、既定では Service Catalog の Account Factory です。Organizations の CreateAccount と自動登録を使う方法も選べます。
試 「作成済みのアカウントを、AFT の管理に加える」→ 既存のアカウントの情報を、同じ形式の申請のコードに書いて追加します。
注 アカウントを別の OU に移動しても、設定は自動では再適用されません。`aft_customization_triggers` に `account_move` を指定すると、再適用されます。'''),
 code=dict(title='|アカウントの申請|を、Terraform のコードで記述する', sec='Terraform ・ AFT', cap='口コミのチームの本番アカウントを申請する、AFT のモジュールの定義', lang='hcl', src='''module "review_prod" {
  source = "./modules/aft-account-request"

  control_tower_parameters = {
    AccountEmail              = var.review_prod_email
    AccountName               = "review-prod"
    ManagedOrganizationalUnit = "Prod (ou-ab12-prod0001)"
    SSOUserEmail              = var.review_owner_email
    SSOUserFirstName          = "Review"
    SSOUserLastName           = "Owner"
  }
  account_tags = {
    App = "review", Env = "prod", CostCenter = "1204"
  }
  change_management_parameters = {
    change_requested_by = "review-team"
    change_reason       = "口コミの新規サービス"
  }
  account_customizations_name = "web-app"
}''', marks=[(7, 'ManagedOrganizationalUnit', '登録先の OU です。OU の SCP とコントロールが、作成の直後から適用されます。'), (15, 'change_management_parameters', '申請者と理由を記録します。Git の履歴と一緒に、監査で確認できます。'), (19, 'web-app', 'アカウント別の設定の名前です。ネットワークと監視の設定を適用します。')], d='''し ネストされた OU は「OU の名前 (OU の ID)」の形式で指定します。同じ名前の OU が複数あっても、区別できます。
し `account_tags` のタグは、アカウントに付きます。コスト配分タグとして有効にすると、部署ごとに集計できます。
ほ `account_customizations_name` を変えると、別の設定を適用できます。全アカウント共通の設定は、指定しなくても適用されます。
注 AccountEmail は、ほかの AWS アカウントで使っていないアドレスにします。担当者が変わっても通知を受け取れるように、チームの共有のアドレスを使います。'''),
 table=dict(title='アカウントの作成方法を、|管理の方法|で選ぶ', cols=['作成方法', '管理の方法', '向く場面'], rows=[('Control Tower の画面', '画面で入力', '最初の数アカウント'), ('Account Factory', 'Service Catalog の製品・API', '社内の申請システムとの連携'), ('AFC', '画面でテンプレートを選択', 'CloudFormation の標準がある'), ('AFT', 'Git と Terraform', '多数のアカウントをコードで管理'), ('CreateAccount API', 'Organizations の API だけ', 'Control Tower を使わない場合')], hi=3, d='''し AFC のテンプレートは、Service Catalog の製品として登録します。アカウントの作成時に、1 つを選んで適用します。
し Control Tower の自動登録を有効にすると、CreateAccount で作成したアカウントも、登録済みの OU に移動するだけで登録されます。
ほ CfCT（Customizations for AWS Control Tower）は、作成済みのアカウントに、CloudFormation と SCP の設定を配布するソリューションです。
試 「Terraform と Git」→ AFT、「CloudFormation のテンプレートを画面で選ぶ」→ AFC と区別します。'''),
 quiz=[('AWS Control Tower を使っている。アカウントの作成と、作成後のネットワークの設定を、Git の承認と Terraform で管理したい。自作する部分を最も少なくするには、どうするか。', [('Account Factory for Terraform（AFT）を導入し、申請と設定をリポジトリで管理する', '申請の処理・登録・設定の適用のパイプラインが、用意されています。'), ('Terraform で Organizations のアカウントを作成し、設定用のパイプラインを追加する', '登録と、設定を順に適用するパイプラインの自作が必要です。'), ('Account Factory Customization（AFC）で、テンプレートを選んで作成する', '画面で作成する機能です。Git の承認から作成を始める仕組みは含まれません。'), ('CloudFormation StackSets の自動デプロイで、ネットワークを作成する', '設定は配布できますが、アカウントの作成と、申請の承認は行いません。')], 'Terraform と Git でアカウントを管理するなら、AFT を使います。'), ('AFT で管理する 50 のアカウントに、共通の設定の変更を適用したい。適用の前に、各アカウントで何が変わるかだけを確認するには、どうするか。', [('設定を適用するステートマシンを、plan_only を指定して実行する', 'terraform plan だけを実行するので、アカウントの設定は変わりません。'), ('検証用の 1 アカウントだけを対象にして、ステートマシンを実行する', '対象のアカウントでは、変更が適用されます。ほかのアカウントの差分は分かりません。'), ('AWS Config で、各アカウントの設定の履歴を確認する', '過去の変更は分かりますが、これから適用する変更との差分は分かりません。'), ('CloudFormation の変更セットを、各アカウントで作成する', 'AFT の設定は Terraform で適用されるので、変更セットには表示されません。')], 'AFT の設定の変更は、plan だけの実行で、差分を確認してから適用します。')]),

dict(skill='2.2.1 2.2.2',
 t='|ライフサイクルイベント|で、アカウント作成後の作業を自動化する',
 wrong='作成後の作業を手作業で行う',
 right='完了イベントで作業を自動化する',
 need='アカウントの作成後に必要な社内の作業を、漏れなく自動で行いたい',
 cmp='''
 u-=users:基盤チーム | c=controltower:AWS Control Tower／作成の完了 | e+=eventbridge:Amazon EventBridge／完了のイベント
 . | l=lambda:AWS Lambda／口コミのアプリ | s+=sfn:AWS Step Functions／8 つの作業
 [cloud] c e l s
 - c>l; u>l x 申請漏れ
 + c>e; e>s; s>l クォータ''',
 prob='新しいアカウントで、Lambda の同時実行数の引き上げを申請し忘れ、口コミの公開初日にリクエストの 4 割が失敗した',
 key='「アカウントの作成が完了したら、処理を始める」→ Control Tower のライフサイクルイベントと EventBridge',
 kw=('組織で新しく作成するアカウントに、同じクォータの引き上げを自動で申請したい', 'Service Quotas のリクエストテンプレート', '既存のアカウントには適用されない'),
 d='''場 アカウントは 35 分で作成できるようになりました。ところが、口コミのアプリは公開の初日に、スロットリングのエラーを返します。
場 新しいアカウントの Lambda の同時実行数が小さく、引き上げの申請が必要でした。このような作成後の作業は、全部で 8 つありました。
し Lambda の同時実行数のクォータは既定で 1,000 ですが、新しいアカウントではより小さい値から始まります。
し Control Tower は、作成の完了を CreateManagedAccount というイベントで送信します。成功か失敗かは、イベントの state で分かります。
ほ AFT の設定は、アカウントの中のリソースを作成します。社内の台帳への登録など、アカウントの外の作業は、別のワークフローにします。
試 「OU の登録の完了を受けて処理する」→ RegisterOrganizationalUnit のイベントを使います。''',
 fig=dict(title='|アカウント作成の成功|で、8 つの作業を並列に実行する', g='''
 c=controltower:AWS Control Tower／作成の完了 | b=eventbridge:EventBridge イベントバス／運用のイベント | q=tag:Service Quotas／同時実行数の引き上げ | .
 e=eventbridge:EventBridge ルール／成功だけ | s=sfn:AWS Step Functions／8 つの作業 | m=cloudwatch:CloudWatch アラーム／標準の監視 | .
 i=idc:IAM Identity Center／権限の割り当て | n=sns:Amazon SNS／完了と失敗 | . | u=users:口コミのチーム
 [cloud] c b n e s q i m [acct 管理アカウント] c e i [acct 運用アカウント] b s n [acct 口コミの本番アカウント] q m
 c>e 1; e>b 2; b>s 3; s>q 4; s>m; s>i; s>n; n>u 5''', steps=['Control Tower が、作成の完了を、管理アカウントのイベントバスに送信します。', '管理アカウントのルールが、成功のイベントだけを、運用アカウントのイベントバスに転送します。', '運用のイベントバスのルールが、Step Functions のワークフローを開始します。', '新しいアカウントのロールを引き受け、クォータの引き上げをリクエストします。ほかの作業も並列に実行します。', '結果を SNS で通知します。AFT の設定と同時に進むので、渡すまでの 35 分は変わりません。'], d='''し ルールの転送先が別のアカウントのイベントバスのときは、転送用の IAM ロールが必要です。受け取るバスのポリシーで、組織の ID を許可します。
し Step Functions は、タスクごとに別のアカウントのロールを引き受けられます。ロールは、StackSets の自動デプロイで作成します。
ほ 転送したイベントは、3 つ目のアカウントには転送されません。必要なアカウントには、管理アカウントから直接転送します。
試 「処理の一部が失敗したら、その処理だけを再試行する」→ 1 つの Lambda 関数ではなく、Step Functions の Retry と Catch です。
注 ロールの作成が終わる前に、ワークフローが始まることがあります。間隔を空けた再試行を設定します。'''),
 code=dict(title='|アカウント作成の成功|に一致するイベントパターンを定義する', sec='Amazon EventBridge ・ イベントパターン', cap='Prod か NonProd の OU で、アカウントの作成が成功したときだけ一致する条件', lang='json', src='''{
  "source": ["aws.controltower"],
  "detail-type": ["AWS Service Event via CloudTrail"],
  "detail": {
    "eventName": ["CreateManagedAccount"],
    "serviceEventDetails": {
      "createManagedAccountStatus": {
        "state": ["SUCCEEDED"],
        "organizationalUnit": {
          "organizationalUnitName": ["Prod", "NonProd"]
        }
      }
    }
  }
}''', marks=[(3, 'via CloudTrail', 'Control Tower のイベントは、CloudTrail のサービスイベントとして届きます。'), (5, 'CreateManagedAccount', '新しい作成のイベントです。更新は UpdateManagedAccount です。'), (8, 'SUCCEEDED', '失敗は FAILED で届きます。別のルールで、基盤チームに通知します。')], d='''し イベントには、新しいアカウントの ID と名前、OU の ID と名前が入ります。Step Functions は、この ID で引き受けるロールを決めます。
し 転送するルールは、管理アカウントの、Control Tower のホームリージョン（東京）に作成します。
ほ Organizations の CreateAccountResult は、アカウントができた時点のイベントです。Control Tower の設定は、まだ終わっていません。
注 新しい種類のカスタムイベントバスは、ルールではなくサブスクライバーで配信します。このルールで受け取るバスは、classic で作成します。'''),
 table=dict(title='アカウント作成後の作業を、|作業の種類|に合う機能で行う', cols=['作業の種類', '使う機能', '始まるきっかけ'], rows=[('同じリソースの作成', 'StackSets の自動デプロイ', 'OU への追加'), ('操作の禁止と違反の検出', 'OU の SCP・コントロール', 'OU への登録'), ('台帳の登録・権限の割り当て', 'EventBridge と Step Functions', 'ライフサイクルイベント'), ('クォータの引き上げ', 'リクエストテンプレート', '組織でのアカウントの作成'), ('アカウント別の Terraform の設定', 'AFT のカスタマイズ', 'AFT のパイプライン')], hi=2, d='''し リクエストテンプレートには、サービス・クォータ・リージョン・希望する値を登録します。対象は、これから作成するアカウントだけです。
し IAM Identity Center の割り当ては、ユーザーかグループ・アクセス許可セット・アカウントの 3 つを指定します。
ほ Service Quotas の自動管理は、使用率に応じて通知や引き上げを行う機能です。アカウントごとに有効にします。
注 クォータの引き上げは、すぐに承認されないことがあります。公開の前に、適用された値を確認します。'''),
 quiz=[('Control Tower で新しいアカウントを作成するたびに、社内の台帳への登録と、担当者のグループへの権限の割り当てを自動で行いたい。設定の途中で始まることは避けたい。どうするか。', [('CreateManagedAccount の成功を EventBridge で受け、Step Functions を実行する', 'Control Tower の設定がすべて完了した後に届くイベントです。'), ('Organizations の CreateAccountResult を EventBridge で受け、Step Functions を実行する', 'アカウントができた時点のイベントです。Control Tower の設定が終わる前に始まります。'), ('EventBridge Scheduler で 1 時間ごとに、Lambda でアカウントの一覧を比較する', '最大 1 時間遅れます。前回との差分を管理する処理の自作も必要です。'), ('Service Quotas のリクエストテンプレートに、作業を登録する', '登録できるのは、クォータの引き上げのリクエストだけです。')], 'アカウントの作成後の作業は、CreateManagedAccount の成功で始めます。'), ('CreateManagedAccount に一致する EventBridge ルールを、運用アカウントに作成した。Control Tower でアカウントを作成しても、ルールが一度も実行されない。イベントパターンは正しい。原因はどれか。', [('管理アカウントから、運用アカウントのイベントバスへの転送を設定していない', 'イベントは、管理アカウントの既定のイベントバスに届きます。'), ('state の条件が SUCCEEDED で、IN_PROGRESS になっていない', '完了を示す値は SUCCEEDED か FAILED です。条件は正しい値です。'), ('運用アカウントで、CloudTrail の証跡を作成していない', '運用アカウントに証跡を作成しても、管理アカウントのイベントは届きません。'), ('Step Functions のワークフローが、Express ではなく Standard である', 'ルールが実行されていないので、ターゲットの種類は関係しません。')], 'Control Tower のイベントは、管理アカウントで受けて転送します。')]),

dict(skill='2.2.2',
 t='|Organizations の直接移管|で、買収した会社のアカウントを移す',
 wrong='前の組織から外してから招待する',
 right='招待を承認し、組織間で直接移管する',
 need='買収した会社の 18 アカウントを、制限と記録が途切れない方法で移したい',
 cmp='''
 p=orgs:AWS Organizations／さざなみ雑貨の組織 | . | m=orgs:AWS Organizations／みなと商店の組織
 . | s-=ec2:Amazon EC2／単独のアカウント & a+=ec2:Amazon EC2／18 のアカウント | .
 - p>s 組織から外す; s>m bad 2 日停止
 + p>a 所属のまま; a>m 招待と承認 both''',
 prob='1 つ目のアカウントを前の組織から外すとき、支払い方法の登録などに 2 日かかった。外れた後は、SCP と組織の証跡の対象外になった',
 key='「制限のない期間を作らずに、別の組織へ移す」→ 移管先の組織から招待し、アカウントで承認する（直接移管）',
 kw=('組織を移った後も、Transit Gateway などの共有を維持したい', 'AWS RAM の共有を維持する設定', '移管の後は、組織の外のアカウントへの共有として扱われる'),
 d='''場 新しいアカウントは、作成後の作業まで自動になりました。アカウントは 47 です。次は、買収した「さざなみ雑貨」の 18 アカウントを加えます。
場 試しに 1 つ目を前の組織から外す作業を始めると、支払い方法と連絡先の登録を求められ、作業が止まりました。
し 直接移管では、移管先の管理アカウントが招待を送信し、対象のアカウントが承認します。単独のアカウントになる期間はありません。
し 招待は 15 日間有効です。対象のアカウントのメールアドレスに届く、ワンタイムパスコードの入力が必要な場合もあります。
ほ リソースを新しいアカウントに作り直す方法では、データの移行と停止が必要です。直接移管では、アカウント ID もリソースも変わりません。
試 「買収した会社のアカウントを、停止せずに統合する」→ Organizations の招待です。サーバーの移行サービスは選びません。''',
 fig=dict(title='|組織 ID に依存する設定|を直し、招待と承認で移管する', g='''
 b=s3:Amazon S3／組織 ID の条件 | a=ec2:Amazon EC2／18 のアカウント | o=orgs:AWS Organizations／招待を送信 | c=controltower:AWS Control Tower／自動登録
 r=ram:AWS RAM／共有のリソース | . | t=ec2:Amazon EC2／移管したアカウント | p=ec2:Amazon EC2／登録済みのアカウント
 [cloud] b a r o c t p [org さざなみ雑貨の組織] b a r [org みなと商店の組織] o c t p [ou 移行用 OU] t [ou Workloads OU] p
 a>b 1 dash; a>r dash; o>a 2; a>t 3; t>p 4; c>p 5''', steps=['組織 ID を条件にしたポリシーと、RAM の共有を調べ、移管の後も使えるように直します。', 'みなと商店の管理アカウントが、対象のアカウントに招待を送信します。', '対象のアカウントで承認すると、組織が切り替わります。管理アカウントで、移行用 OU に移動します。', '移行用 OU の緩い SCP で動作を確認し、Workloads の OU に移動します。', 'Control Tower の自動登録が、OU のコントロールとベースラインをアカウントに適用します。'], d='''し 承認したアカウントは、移管先の組織のルートに入ります。ルートの SCP はすぐに適用されるので、影響を先に確認します。
し 自動登録は、ランディングゾーン 3.1 以上で有効にできます。登録済みの OU への移動だけで、数分から数時間で登録されます。
ほ 自動登録を使わない場合は、OU の再登録か、アカウントの更新を手動で行います。
試 「招待を承認できない」→ 前の組織の SCP が、`organizations:LeaveOrganization` を拒否していないかを確認します。承認には、この権限も必要です。
注 AWS Config の設定レコーダーがすでにあるアカウントは、Control Tower に登録する前に、追加の準備が必要です。'''),
 code=dict(title='アカウントの依存を調べ、|招待と承認|で移管する', sec='AWS CLI ・ AWS Organizations', cap='組織 ID を使うバケットを調べ、招待・承認・OU への移動を行うコマンド', lang='bash', src='''# 1. 組織 ID を条件にしたバケットを探す（移管するアカウントで実行）
aws s3api list-buckets --query "Buckets[].Name" --output text |
tr '\\t' '\\n' | while read -r b; do
  aws s3api get-bucket-policy --bucket "$b" \\
    --query Policy --output text 2>/dev/null |
  grep -q "PrincipalOrgID" && echo "要確認: $b"
done
# 2. 招待を送信する（みなと商店の管理アカウントで実行）
aws organizations invite-account-to-organization \\
  --target Id=444455556666,Type=ACCOUNT
# 3. 招待を承認する（移管するアカウントで実行）
aws organizations accept-handshake --handshake-id h-examplehs1
# 4. 移行用 OU に移動する（みなと商店の管理アカウントで実行）
aws organizations move-account --account-id 444455556666 \\
  --source-parent-id r-ab12 \\
  --destination-parent-id ou-ab12-transit1''', marks=[(6, 'PrincipalOrgID', '移管すると組織 ID が変わり、この条件の許可から外れます。'), (9, 'invite-account-to-organization', '前の組織から外す操作は、先に行いません。'), (16, 'transit1', '緩い SCP の移行用 OU で、動作を確認します。')], d='''し 組織 ID の条件は、バケットポリシーのほかに、KMS のキーポリシー・ロールの信頼ポリシー・VPC エンドポイントポリシーにもあります。
し `accept-handshake` の ID は、招待を受けたアカウントで `list-handshakes-for-account` を実行すると分かります。
ほ `remove-account-from-organization` は、アカウントを組織から外すだけの操作です。直接移管では使いません。
注 前の組織の管理アカウントは、メンバーを全部移し、組織を削除してからでないと、別の組織に入れません。'''),
 table=dict(title='組織を移ると|変わる設定|と、移管の前の準備', cols=['設定', '移管の後の状態', '移管の前の準備'], rows=[('aws:PrincipalOrgID の条件', '前の組織の許可から外れる', '両方の組織の ID を許可する'), ('AWS RAM の組織内の共有', '共有が終了する', '共有を維持する設定か、再作成'), ('SCP・コントロール', '移管先の組織の設定に変わる', '移行用 OU で影響を確認する'), ('組織の証跡', '移管先の組織の証跡に変わる', '移管先の証跡とログの保存先を確認する'), ('RI・Savings Plans', '購入したアカウントに残る', '割引の共有の範囲を確認する')], hi=0, d='''し 条件の値を配列にすると、2 つの組織 ID のどちらかに一致すれば許可されます。移管が終わったら、前の組織の ID を削除します。
し 委任管理者に登録しているアカウントは、移管の前に登録を解除し、別のアカウントに委任します。
ほ IAM ロールの ARN・アカウント ID・リソースの ARN は変わりません。ARN を指定したポリシーは、そのまま使えます。
試 「移管の後に、VPC のサブネットが使えない」→ RAM で共有されたサブネットの、共有の終了を確認します。'''),
 quiz=[('買収した会社の Organizations にある 18 アカウントを、自社の組織に移す。SCP と組織の証跡の対象から外れる期間を作らず、アカウントごとの支払い方法の登録も避けたい。どうするか。', [('自社の管理アカウントから招待を送信し、各アカウントで承認する', '組織の間を直接移管できるので、単独のアカウントになる期間がありません。'), ('前の組織の管理アカウントで各アカウントを外してから、自社の組織に招待する', '支払い方法の登録が必要です。外れている間は、SCP と組織の証跡の対象になりません。'), ('前の組織の管理アカウントを招待し、メンバーアカウントも一緒に移す', '管理アカウントは、組織を削除するまで別の組織に入れません。'), ('自社の組織に 18 のアカウントを作成し、AWS Transform MGN でサーバーを複製する', '停止を伴う移行と、サーバー以外のリソースの作り直しが必要です。')], '組織の間の移管は、先に外さず、招待と承認で直接行います。'), ('アカウントを新しい組織に移管したら、前の組織にある S3 バケットの 1 つだけが読み取れなくなった。ほかのバケットは読み取れる。IAM ロールは変更していない。原因はどれか。', [('バケットポリシーが、aws:PrincipalOrgID で前の組織だけを許可している', '移管すると、アカウントが属する組織の ID が変わります。'), ('移管によって、IAM ロールの ARN が変わった', 'アカウント ID とロールの ARN は、移管しても変わりません。'), ('移管先の OU の SCP が、S3 の読み取りを拒否している', 'SCP で拒否すると、ほかのバケットも読み取れなくなります。'), ('バケットが、AWS RAM で前の組織だけに共有されていた', 'S3 バケットへのクロスアカウントアクセスは、バケットポリシーで許可します。')], '移管の前に、組織 ID を条件にしたポリシーを調べます。')]),

dict(skill='2.2.3',
 t='|SCP|で、証跡の停止と使わないリージョンを拒否する',
 wrong='各アカウントの IAM で制限する',
 right='SCP を OU に適用し、上限を決める',
 need='メンバーアカウントの管理者にも、証跡の停止と、使わないリージョンの利用を拒否したい',
 cmp='''
 u=user:攻撃者 | i-=iam:AWS IAM／管理者のポリシー & s+=orgs:SCP／明示的な拒否 | t=cloudtrail:AWS CloudTrail／アカウントの証跡
 . | . | e=ec2:Amazon EC2／サンパウロ
 - u>i; i>t bad 停止; i>e bad 312 台
 + u>s; s>t x 拒否; s>e x 拒否''',
 prob='移管したアカウントの管理者のアクセスキーが漏えいし、証跡が停止された。使わないサンパウロで、EC2 が 312 台起動された',
 key='「アカウントの管理者にも、特定の操作を実行させない」→ SCP の Deny と、例外のロールの条件',
 kw=('SCP は FullAWSAccess だけだが、開発者がバケットを作成できない', 'IAM ポリシーに S3 の許可を追加する', 'SCP は上限だけを決め、権限は付与しない'),
 d='''場 移管が終わり、アカウントは 65 になりました。その後、さざなみ雑貨の開発アカウントで、請求が急に増えます。
場 既存の SCP は、組織からの脱退を拒否するだけでした。管理者の権限を持つキーなので、IAM ポリシーでは操作を防げませんでした。
し 実行できるのは、SCP と IAM ポリシーの両方で許可された操作だけです。どこか 1 つの階層の SCP に Deny があれば、拒否されます。
し SCP は、メンバーアカウントのルートユーザーにも適用されます。管理アカウントと、サービスにリンクされたロールには適用されません。
ほ AWS Config ルールは、設定の違反を後から検出します。操作の実行を、先に防ぐことはできません。
試 「組織の外の人が、自社の S3 バケットにアクセスするのを防ぐ」→ SCP ではなく、リソース側の上限を決める RCP です。''',
 fig=dict(title='SCP を|検証用の OU で確認|してから、組織に適用する', g='''
 b=users:基盤チーム | . | v=orgs:SCP／検証用の OU | q=role:IAM ロール／PlatformAdmin
 x=user:攻撃者／漏えいしたキー | i=iam:AWS IAM／管理者のポリシー | r=orgs:SCP／証跡の保護 | t=cloudtrail:AWS CloudTrail／アカウントの証跡
 . | . | w=orgs:SCP／リージョンの制限 | e=ec2:Amazon EC2／東京・大阪以外
 [cloud] v q i r t w e
 b>v 1; v>r 2; x>i; i>r; r>t 3 x; i>w; w>e 4 x; q>t 5''', steps=['新しい SCP を検証用の OU にアタッチし、必要な操作が拒否されないかを CloudTrail で確認します。', '確認の後、証跡の保護はルートに、リージョンの制限は Workloads と Sandbox の OU に適用します。', '管理者のキーで証跡を停止しようとしても、SCP の明示的な拒否が優先します。', '東京と大阪以外のリージョンでは、EC2 を起動できません。', '基盤チームの PlatformAdmin ロールは条件で除外し、証跡の設定を変更できるようにします。'], d='''し 証跡の保護では、`cloudtrail:StopLogging`・`DeleteTrail`・`UpdateTrail` と、AWS Config の記録の停止を拒否します。
し 管理アカウントが作成した組織の証跡は、メンバーアカウントから停止できません。SCP で保護するのは、アカウントごとの証跡です。
ほ Control Tower にも、OU の単位でリージョンを制限するコントロールがあります。独自の例外が不要なら、コントロールを有効にします。
試 「SCP を適用する前に、使用中のサービスを調べる」→ IAM の、サービスの最終アクセス情報と CloudTrail です。
注 リージョンの制限を、監査や運用のアカウントの OU には適用しません。ほかのリージョンのイベントやログを扱うためです。'''),
 code=dict(title='|東京・大阪以外のリージョン|を、SCP で拒否する', sec='JSON ・ SCP', cap='グローバルサービスと基盤チームのロールを除き、東京・大阪以外の操作を拒否するポリシー', lang='json', src='''{
  "Version": "2012-10-17",
  "Statement": [{ "Sid": "TokyoOsakaOnly", "Effect": "Deny",
    "NotAction": [
      "iam:*", "organizations:*", "sts:*", "route53:*",
      "route53domains:*", "cloudfront:*", "wafv2:*", "shield:*",
      "acm:*", "kms:*", "globalaccelerator:*",
      "support:*", "health:*", "trustedadvisor:*", "devicefarm:*",
      "budgets:*", "ce:*", "cur:*", "s3:ListAllMyBuckets"
    ],
    "Resource": "*",
    "Condition": {
      "StringNotEquals": {
        "aws:RequestedRegion": ["ap-northeast-1", "ap-northeast-3"]
      },
      "ArnNotLike": {
        "aws:PrincipalArn": "arn:aws:iam::*:role/PlatformAdmin"
      }
    }
  }]
}''', marks=[(4, 'NotAction', 'ここに書いた操作だけを、拒否の対象から除外します。'), (7, 'acm:*', 'CloudFront の証明書は、バージニア北部で作成するので除外します。'), (14, 'RequestedRegion', '東京と大阪以外へのリクエストを拒否します。')], d='''し IAM や Route 53 などのグローバルサービスは、API のエンドポイントがバージニア北部などにあります。除外しないと、操作が拒否されます。
し アプリのテストに使う Device Farm は、オレゴンリージョンだけで動くサービスです。グローバルサービスではありませんが、除外します。
し 2 つの条件は、両方に一致したときに Deny になります。PlatformAdmin のロールは、2 つ目の条件で除外されます。
ほ `Action` で書く方法では、拒否する操作をすべて並べます。`NotAction` は、新しく追加されたサービスも拒否します。
注 Control Tower の AWSControlTowerExecution など、組織の設定を適用するロールも除外します。除外しないと、登録や更新が失敗します。'''),
 table=dict(title='組織と IAM のポリシーを、|制限する対象|で選ぶ', cols=['ポリシー', '制限する対象', '例'], rows=[('SCP', 'メンバーアカウントのユーザーとロール', '証跡の停止・使わないリージョン'), ('RCP', 'リソースへのアクセス（組織の外からも）', '組織の外からの S3 の読み取り'), ('EC2 ポリシー（宣言型ポリシー）', 'サービスの設定', 'AMI の公開のブロック'), ('アクセス許可の境界', '1 つのユーザーかロール', '開発者が作成するロールの上限'), ('アクセス許可セット', '社員のサインイン後の権限', '読み取り専用のアクセス')], hi=0, d='''し RCP が対応するのは、S3・STS・KMS・SQS・Secrets Manager など、一部のサービスだけです。
し EC2 ポリシーは、API の操作ではなく設定の状態を決めます。新しい API や機能が追加されても、設定は維持されます。
ほ アクセス許可の境界は、アカウントの管理者が外せます。組織の全体で強制したいときは、SCP を使います。
試 「拒否されたときに、独自のメッセージを表示する」→ 宣言型ポリシーの機能です。SCP のエラーの文は変更できません。'''),
 quiz=[('組織のすべてのメンバーアカウントで、管理者の権限を持つユーザーにも、CloudTrail の証跡を停止させたくない。基盤チームのロールだけは、作業のために除外したい。どうするか。', [('証跡の停止を拒否する SCP に、基盤チームのロールを除外する条件を付ける', 'メンバーアカウントの管理者は、SCP を変更できません。'), ('証跡の停止を拒否するアクセス許可の境界を、各アカウントのロールに設定する', 'アカウントの管理者は、境界を外せます。新しいロールへの設定も漏れます。'), ('AWS Config ルールで証跡の停止を検出し、自動で再開する', '停止してから検出するので、停止の操作は防げません。'), ('IAM Identity Center のアクセス許可セットに、証跡の停止の Deny を追加する', 'アクセスキーを使う IAM ユーザーには適用されません。')], '管理者にも禁止する操作は、SCP の Deny で拒否します。'), ('東京と大阪以外を拒否する SCP を、OU に適用した。その後、CloudFront に使う証明書のリクエストが AccessDenied になる。IAM ポリシーでは許可されている。どう直すか。', [('SCP の NotAction に、acm:* を追加する', 'CloudFront の証明書は、バージニア北部の ACM で作成します。SCP がその操作を拒否しています。'), ('東京リージョンで、証明書をリクエストする', '証明書は作成できますが、CloudFront では使えません。'), ('IAM ポリシーに、バージニア北部の acm:* の Allow を追加する', 'SCP の明示的な拒否が優先するので、結果は変わりません。'), ('Route 53 に、証明書の検証用の CNAME レコードを追加する', '検証は、リクエストの後の手順です。AccessDenied は解決しません。')], 'リージョンを制限する SCP では、バージニア北部を使うサービスを除外します。')]),

dict(skill='2.2.3',
 t='|ルートアクセスの一元管理|で、ルートの認証情報を削除する',
 wrong='ルートのパスワードを個別に管理する',
 right='認証情報を削除し AssumeRoot を使う',
 need='ルートの認証情報をなくし、ルートが必要な作業は、最小限の権限で行いたい',
 cmp='''
 u=users:セキュリティ担当 | a+=sts:AWS STS／AssumeRoot | m=iam:AWS IAM／ルートの認証情報
 k-=doc:パスワードの台帳／65 件 | . | b=s3:Amazon S3／拒否されたバケット
 [cloud] a m b
 - u>k 確認; u>m bad MFA なし 23; u>b ルートで修正
 + u>a; a>m 削除; a>b ポリシー修正''',
 prob='65 のアカウントのルートユーザーのうち、23 で MFA が無効だった。2 つには、長期のアクセスキーも作成されていた',
 key='「メンバーアカウントのルートの認証情報を管理しない」→ IAM のルートアクセスの一元管理で削除し、AssumeRoot を使う',
 kw=('外部の会社に、自社のアカウントのログの読み取りを許可したい', '外部 ID を条件にした、クロスアカウントの IAM ロール', '外部の会社に、IAM ユーザーのアクセスキーを渡さない'),
 d='''場 SCP で、アカウントの管理者の操作を制限しました。次に、すべてのアカウントのルートユーザーを調べます。
場 パスワードは紙の台帳で管理し、MFA を有効にするかどうかは、アカウントの担当者が決めていました。そのため、23 のアカウントで MFA が無効のままでした。
し 認証情報の削除では、パスワード・アクセスキー・署名用証明書・MFA デバイスをまとめて削除します。パスワードの復旧も無効になります。
し 一元管理を有効にした後で作成したメンバーアカウントには、ルートの認証情報が最初からありません。
ほ ルートユーザーのすべての操作を拒否する SCP だけでは、認証情報が残ります。パスワードと MFA の管理は続きます。
試 「S3 のバケットポリシーで全員を拒否し、管理者も修正できない」→ AssumeRoot で、バケットポリシーだけを修正します。''',
 fig=dict(title='監査アカウントから、|1 種類の作業だけ|のルート権限を使う', g='''
 u=users:セキュリティ担当 | i=idc:IAM Identity Center／アクセス許可セット | o=iam:IAM ルートアクセスの一元管理／有効化と委任 | .
 . | a=role:IAM ロール／セキュリティ担当 | s=sts:AWS STS／AssumeRoot | r=iam:AWS IAM／ルートの認証情報
 . | l=cloudtrail:AWS CloudTrail／操作の記録 | . | b=s3:Amazon S3／拒否されたバケット
 [cloud] i o r a s b l [acct 管理アカウント] i o [acct 監査アカウント] a s l [acct 64 のメンバーアカウント] r b
 o>s 1 dash; u>i 2; i>a; a>s 3; s>r 4; s>b 5; s>l''', steps=['管理アカウントで一元管理を有効にし、監査アカウントを IAM の委任管理者に登録します。', '担当者は IAM Identity Center でサインインし、監査アカウントのロールを使います。', '作業の種類と対象のアカウントを指定し、AssumeRoot で最長 15 分の一時認証情報を取得します。', '64 のメンバーアカウントの、ルートの認証情報を削除します。', '全員を拒否しているバケットポリシーも、別の作業の種類を指定して修正します。'], d='''し 指定できる作業は 5 種類です。ルートの認証情報の確認・削除・パスワードの復旧の許可と、S3 バケット・SQS キューのポリシーの修正です。
し AssumeRoot のセッションにも、SCP が適用されます。S3 の操作を拒否する SCP があると、バケットポリシーを修正できません。
ほ AssumeRole は、対象のアカウントにあるロールの権限を使います。バケットポリシーで全員が拒否されていると、修正できません。
試 「メンバーアカウントのルートのパスワードを、もう一度設定したい」→ パスワードの復旧を許可する作業を、AssumeRoot で行います。
注 管理アカウントのルートユーザーは、対象外です。65 のうち残る 1 つは、MFA を設定して保護します。'''),
 code=dict(title='|AssumeRoot|で、バケットポリシーだけを修正する', sec='AWS CLI ・ IAM と AWS STS', cap='一元管理を有効にし、全員を拒否しているバケットポリシーを削除するコマンド', lang='bash', src='''# 1. 有効にして、監査アカウントに委任する（管理アカウントで実行）
aws organizations enable-aws-service-access \\
  --service-principal iam.amazonaws.com
aws iam enable-organizations-root-credentials-management
aws iam enable-organizations-root-sessions
aws organizations register-delegated-administrator \\
  --service-principal iam.amazonaws.com --account-id 222233334444
# 2. 1 種類の作業だけの一時認証情報を取得する（監査アカウントで実行）
read -r AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN \\
  < <(aws sts assume-root --region ap-northeast-1 \\
  --target-principal 444455556666 --duration-seconds 900 \\
  --task-policy-arn \\
    arn=arn:aws:iam::aws:policy/root-task/S3UnlockBucketPolicy \\
  --query 'Credentials.[AccessKeyId,SecretAccessKey,SessionToken]' \\
  --output text)
export AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN
# 3. 全員を拒否しているバケットポリシーを削除する
aws s3api delete-bucket-policy --bucket sazanami-orders''', marks=[(4, 'credentials', 'メンバーアカウントのルートの認証情報を、削除できるようにします。'), (11, '900', '上限の 15 分です。既定値も 900 秒です。'), (13, 'S3UnlockBucketPolicy', '実行できるのは、バケットポリシーに関する作業だけです。')], d='''し `enable-organizations-root-sessions` は、AssumeRoot によるルート権限のセッションを有効にします。認証情報の管理とは、別の設定です。
し AssumeRoot を呼び出せるのは、管理アカウントか、IAM の委任管理者のアカウントだけです。ルートユーザーの認証情報では、呼び出せません。
ほ 認証情報を削除するときは、タスクポリシーに IAMDeleteRootUserCredentials を指定します。
注 `sts:AssumeRoot` を許可するロールは、限られた担当者だけに割り当てます。条件キー `sts:TaskPolicyArn` で、作業の種類も制限できます。'''),
 table=dict(title='別のアカウントで操作する方法を、|使う人と作業|で選ぶ', cols=['方法', '使う人・プログラム', '特徴'], rows=[('IAM Identity Center', '社員', 'アクセス許可セットと一時認証情報'), ('IAM ロールの引き受け（AssumeRole）', '別のアカウントのプログラム', '信頼ポリシーで相手を指定'), ('外部 ID を条件にしたロール', '外部の会社のサービス', '混乱した代理の問題を防ぐ'), ('AssumeRoot', '限られたセキュリティ担当', 'ルートの 5 種類の作業だけ'), ('IAM ユーザーのアクセスキー', '新しい設計では使わない', '長期の認証情報が残る')], hi=3, d='''し AssumeRole では、対象のロールの信頼ポリシーと、呼び出す側の IAM ポリシーの両方で許可が必要です。
し Control Tower で作成したアカウントには、管理アカウントから引き受けられる AWSControlTowerExecution ロールがあります。
ほ リソースベースのポリシーに対応する S3 や KMS では、ロールを引き受けずに、別のアカウントを直接許可できます。
試 「社員が複数のアカウントに、1 回のサインインで入る」→ IAM Identity Center です。アカウントごとに IAM ユーザーは作成しません。'''),
 quiz=[('64 のメンバーアカウントのルートユーザーについて、パスワードと MFA の管理をなくしたい。ルートの権限が必要な作業は、必要なときだけ、種類を限定して行う。どうするか。', [('IAM のルートアクセスの一元管理で認証情報を削除し、必要なときは AssumeRoot を使う', '認証情報が残りません。作業の種類と時間も限定できます。'), ('各アカウントのルートのパスワードを、Secrets Manager に保存してローテーションする', '長期の認証情報が残り、MFA の管理も必要です。'), ('SCP で、ルートユーザーのすべての操作を拒否する', '操作は防げますが、認証情報が残ります。ルートが必要な作業もできません。'), ('各アカウントに AdministratorAccess のロールを作成し、AssumeRole で引き受ける', '全員を拒否したバケットポリシーの修正など、ルートが必要な作業はできません。')], 'メンバーアカウントのルートの認証情報は、一元管理で削除します。'), ('外部の監視会社に、自社のアカウントの設定を読み取るロールを引き受けさせる。監視会社は、多くの顧客のロールを引き受けている。別の顧客の依頼で、自社のロールが使われることを防ぐには、どうするか。', [('ロールの信頼ポリシーに、監視会社が自社だけに発行した外部 ID の条件を追加する', '別の顧客の依頼では外部 ID が一致しないので、ロールを引き受けられません。'), ('ロールの信頼ポリシーで、監視会社の特定の IAM ロールだけを許可する', '監視会社は、どの顧客の依頼でも同じロールを使うので、区別できません。'), ('ロールの信頼ポリシーに、aws:SourceArn の条件を追加する', 'AWS のサービスからの呼び出しを制限する条件です。外部の会社の依頼は区別できません。'), ('ロールの最大セッション時間を、1 時間に設定する', '使える時間は短くなりますが、別の顧客の依頼での引き受けは防げません。')], '外部の会社のロールには、外部 ID の条件を付けます。')]),

dict(skill='2.2.4',
 t='|GuardDuty と Security Hub CSPM|を、組織全体で有効にする',
 wrong='アカウントごとに有効にして確認する',
 right='委任管理者で有効化し、集約する',
 need='65 のアカウントの脅威と設定の違反を、漏れなく検出し、1 か所で確認したい',
 cmp='''
 g-=guardduty:Amazon GuardDuty／41 アカウント & d+=guardduty:Amazon GuardDuty／65 アカウント分 | h+=securityhub:AWS Security Hub CSPM／違反も集約 | u=users:セキュリティ担当
 n-=ec2:Amazon EC2／24 アカウントは未検出 & e+=eventbridge:EventBridge ルール／重大な検出 | s+=sns:Amazon SNS／担当に通知 | .
 - g>u bad 11 日気付かない; n>u x
 + d>e; e>s; s>u; d>h; h>u 確認''',
 prob='GuardDuty は証跡の停止を当日に検出したが、だれも 11 日間気付かなかった。有効なアカウントは 65 のうち 41 だけだった',
 key='「既存と新規の全アカウントで、GuardDuty を有効にする」→ 委任管理者を登録し、自動有効化を ALL にする',
 kw=('複数のリージョンの検出結果を、1 つのリージョンで確認したい', 'Security Hub CSPM のクロスリージョン集約', 'ホームリージョンに、ほかのリージョンの検出結果を集める'),
 d='''場 ルートの認証情報を削除しました。次に、アクセスキーの漏えいに気付くまで 11 日かかった理由を調べます。
場 GuardDuty は、証跡の停止を当日に検出していました。しかし、検出結果はそのアカウントの画面にあり、確認する担当者がいませんでした。
し 委任管理者は、組織のメンバーアカウントの検出結果を表示し、設定を管理できます。GuardDuty では、リージョンごとに登録します。
し 自動有効化の ALL は、既存と新規のメンバーアカウントが対象です。NEW は、これから組織に参加するアカウントだけが対象です。
ほ 組織に参加していないアカウントは、GuardDuty の招待で追加できます。組織では、委任管理者から有効にします。
試 「使わないリージョンの不正な利用も検出する」→ GuardDuty は、使わないリージョンも含めて有効にします。''',
 fig=dict(title='検出結果を|監査アカウント|に集め、重大な検出を通知する', g='''
 g=guardduty:Amazon GuardDuty／脅威の検出 | d=guardduty:Amazon GuardDuty／委任管理者 | e=eventbridge:EventBridge ルール／重大度 7 以上 | s=sns:Amazon SNS／重大な検出 | u=users:セキュリティ担当
 k=securityhub:AWS Security Hub CSPM／設定のチェック | h=securityhub:AWS Security Hub CSPM／東京に集約 | x=securityhub:AWS Security Hub CSPM／大阪リージョン | . | .
 c=config:AWS Config／設定の記録 | . | . | . | .
 [cloud] g k c d e s h x [acct 65 のアカウント] g k c [acct 監査アカウント] d e s h x
 d>g 1 both; d>e 2; e>s; s>u; c>k 3; k>h 4; d>h; x>h 5''', steps=['委任管理者の監査アカウントが、全アカウントの GuardDuty を自動で有効にし、検出結果を集めます。', '重大度 7 以上の検出結果だけを EventBridge ルールで選び、SNS でセキュリティ担当に通知します。', 'Security Hub CSPM が、AWS Config の記録を使い、設定の違反をコントロールで確認します。', '各アカウントの違反と、GuardDuty の検出結果を、監査アカウントの Security Hub CSPM に集めます。', '大阪リージョンの検出結果も、ホームリージョンの東京に集約します。'], d='''し GuardDuty は、検出結果を EventBridge に自動で送信します。重大度は、7.0 以上が「高」、9.0 以上が「重大」です。
し GuardDuty は、CloudTrail・VPC フローログ・DNS のログを、独自に取得して分析します。証跡が停止されても、検出は続きます。
ほ AWS Security Hub CSPM は、設定を標準と比べてチェックします。AWS Security Hub は、複数のサービスの検出結果を関連付けて、優先順位を示します。
試 「コントロールの結果がデータなしになる」→ そのアカウントとリージョンで、AWS Config の記録が有効かを確認します。
注 管理アカウントは、委任管理者にしないことが推奨です。日常の作業を、管理アカウントで行わないためです。'''),
 code=dict(title='|委任管理者|から、GuardDuty を全アカウントで有効にする', sec='AWS CLI ・ GuardDuty と CSPM', cap='監査アカウントに委任し、GuardDuty の自動有効化と、Security Hub CSPM の中央設定を行うコマンド', lang='bash', src='''# 1. 委任管理者を登録する（管理アカウントで、リージョンごとに実行）
aws guardduty enable-organization-admin-account \\
  --admin-account-id 222233334444
aws securityhub enable-organization-admin-account \\
  --admin-account-id 222233334444
# 2. 全アカウントで有効にする（監査アカウントで、リージョンごとに実行）
DETECTOR=$(aws guardduty list-detectors \\
  --query 'DetectorIds[0]' --output text)
aws guardduty update-organization-configuration \\
  --detector-id "$DETECTOR" \\
  --auto-enable-organization-members ALL
# 3. 東京に集約し、中央設定にする（監査アカウントで実行）
aws securityhub create-finding-aggregator \\
  --region ap-northeast-1 --regions ap-northeast-3 \\
  --region-linking-mode SPECIFIED_REGIONS
aws securityhub update-organization-configuration \\
  --region ap-northeast-1 --no-auto-enable \\
  --auto-enable-standards NONE \\
  --organization-configuration ConfigurationType=CENTRAL''', marks=[(2, 'admin-account', '日常の管理を、管理アカウントから監査アカウントに移します。'), (11, 'ALL', '既存と新規の、すべてのメンバーアカウントで有効にします。'), (19, 'CENTRAL', '標準とコントロールを、委任管理者が OU ごとに管理します。')], d='''し 中央設定にした後は、有効にする標準とコントロールを設定ポリシーで定義し、OU に関連付けます。関連付けるまで、新しい設定は適用されません。
し 中央設定の対象にしたアカウントでは、標準とコントロールの設定を、アカウントの担当者が変更できません。
ほ GuardDuty は 2026 年 10 月から、Security Hub CSPM は 11 月から、Organizations の宣言型ポリシーでも有効にできます。全リージョンを 1 つのポリシーで管理できます。
注 GuardDuty の追加の保護プランは、別の設定です。S3 や EKS などの機能ごとに、自動有効化を指定します。'''),
 table=dict(title='ガバナンスとセキュリティのサービスを、|適用する時点|で選ぶ', cols=['時点', 'サービス', '役割'], rows=[('作成の前', 'SCP・RCP・CloudFormation Hooks', '基準に合わない操作を拒否'), ('作成のとき', 'Service Catalog・Control Tower', '承認済みの構成で作成'), ('作成の後', 'AWS Config・Security Hub CSPM', '設定の違反を検出'), ('運用中', 'GuardDuty・Inspector', '脅威と脆弱性を検出'), ('検出の後', 'Detective', '原因と影響の範囲を調査')], hi=3, d='''し Control Tower のコントロールには、3 つの種類があります。予防は SCP など、検出は Config ルールなど、プロアクティブは CloudFormation Hooks で動きます。
し Service Catalog は、起動制約のロールでリソースを作成します。利用者に、リソースを直接作成する権限は要りません。
ほ Firewall Manager は、AWS WAF やセキュリティグループのルールを、組織の全アカウントに適用するサービスです。
試 「違反したリソースの作成を防ぐ」→ SCP か Hooks、「違反を見つけて一覧にする」→ Config と Security Hub CSPM と、時点で区別します。'''),
 quiz=[('AWS Organizations のすべての既存アカウントで GuardDuty を有効にし、今後追加するアカウントでも自動で有効にしたい。検出結果は、セキュリティ専用のアカウントで管理する。どうするか。', [('専用のアカウントを GuardDuty の委任管理者に登録し、自動有効化を ALL に設定する', '既存と新規のアカウントが対象です。検出結果も、委任管理者のアカウントで確認できます。'), ('専用のアカウントを GuardDuty の委任管理者に登録し、自動有効化を NEW に設定する', '対象は新しく参加するアカウントだけです。既存のアカウントは有効になりません。'), ('StackSets の自動デプロイで、各アカウントに GuardDuty のディテクターを作成する', '有効にはなりますが、検出結果は各アカウントに分かれたままです。'), ('管理アカウントから、GuardDuty の招待を各アカウントに送信する', 'アカウントごとに承認が必要です。新しいアカウントも自動では対象になりません。')], '組織の GuardDuty は、委任管理者と自動有効化の ALL で管理します。'), ('GuardDuty が、ある IAM ロールの不審な利用を検出した。過去 1 週間に、このロールがどの IP アドレスから、どのリソースを操作したかを調べたい。クエリを作成せずに、関連する動きをグラフで確認するには、どのサービスを使うか。', [('Amazon Detective', 'CloudTrail・VPC フローログ・GuardDuty の検出結果を関連付け、時系列とグラフで表示します。'), ('Amazon Athena', '証跡のログを検索できますが、テーブルの定義と SQL の作成が必要です。'), ('AWS Security Hub CSPM', '検出結果の集約と、設定のチェックを行います。ロールの過去の操作は調べられません。'), ('AWS Config', 'リソースの設定の変更の履歴を記録します。接続元の IP アドレスなどの動きは分析しません。')], '検出の後の原因と影響の範囲の調査には、Detective を使います。')])]
SERVICES = [('orgs', 'AWS Organizations', 'OU と SCP を管理し、アカウントの招待と直接移管を行う'),
 ('controltower', 'AWS Control Tower', 'アカウントを作成・登録し、標準の設定とコントロールを適用する'),
 ('eventbridge', 'Amazon EventBridge', 'アカウントの作成の成功を受け、作成後の作業を開始する'),
 ('sfn', 'AWS Step Functions', 'クォータの引き上げなど、作成後の 8 つの作業を実行する'),
 ('iam', 'AWS IAM', 'メンバーアカウントのルートの認証情報を、一元管理する'),
 ('guardduty', 'Amazon GuardDuty', '全アカウントの脅威を検出し、委任管理者に集める'),
 ('securityhub', 'AWS Security Hub CSPM', '全アカウントの設定をチェックし、検出結果を東京に集約する'),
 ('detective', 'Amazon Detective', '検出の後に、原因と影響の範囲を調査する')]
SOURCES = ['https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html|マルチアカウントの AWS 環境の構成（ホワイトペーパー）',
 'https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html|Control Tower：Account Factory for Terraform',
 'https://docs.aws.amazon.com/controltower/latest/userguide/lifecycle-events.html|Control Tower：ライフサイクルイベント',
 'https://docs.aws.amazon.com/controltower/latest/userguide/account-auto-enrollment.html|Control Tower：アカウントの自動登録',
 'https://aws.amazon.com/about-aws/whats-new/2025/11/aws-organizations-direct-account-transfers/|Organizations：アカウントの直接移管',
 'https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html|Organizations：SCP',
 'https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html|IAM：ルートアクセスの一元管理',
 'https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_organizations.html|GuardDuty：Organizations での管理',
 'https://docs.aws.amazon.com/securityhub/latest/userguide/central-configuration-intro.html|Security Hub CSPM：中央設定']
