# -*- coding: utf-8 -*-
"""SAP-C03 分野3 その3（タスク 3.3：費用の配分と見える化）の原稿。"""
META = dict(id='sap-3c',
 task='3.3',
 title='費用の配分と監視',
 part_title='分野3 その3',
 task_ja='費用の見える化・配分・監視を設計する',
 hero=('だれの費用かを、', '毎日分かるようにする'),
 hero_sub='AWS Cost Explorer・AWS Data Exports（CUR 2.0）・AWS Cost Categories・タグポリシー・SCP・AWS Budgets・AWS Cost Anomaly Detection',
 intro='データ転送のコストは下がりましたが、どの事業のコストかが分かりません。タグ・明細・配分・予算の通知で所有者を特定する方法を、7 つのケースで学びます。',
 how_title='コスト管理は、|分類 → 集計と配分 → 監視|の順に設計する',
 how=[('1. 分類', 'blue', 'orgs:アカウント|事業と環境 -> ci-list:必須タグ|システムと担当', ['事業と環境は、アカウントで分けます。', 'アカウントの中は、4 つの必須タグで分けます。', 'タグのない作成は、SCP で拒否します。']), ('2. 集計と配分', 'purple', 'cur:CUR 2.0|リソースごとの明細 -> costexplorer:Cost Categories|事業ごとに配分', ['明細は、CUR 2.0 で S3 に出力します。', '共通のコストは、割合を決めて配分します。', 'EKS と Bedrock は、使用量で分けます。']), ('3. 監視', 'green', 'budgets:AWS Budgets|予算との比較 -> sns:Amazon SNS|担当者に通知', ['予算は、実績と予測の両方で通知します。', '急な増加は、異常検出で見つけます。', '開発環境は、予算の超過で自動停止します。'])],
 goal='4 つの必須タグで、コストの所有者を特定できる構成',
 back='7 つの間違いを直した構成',
 closing=('コストをタグで分類し、', '増加を担当者に通知する'),
 rules=[('事業はアカウント、システムはタグで分ける', 'タグのないコストも、アカウントで事業に分かれる'), ('必須のタグは、作成のときに強制する', 'SCP で、タグのない作成のリクエストを拒否する'), ('予算と異常検出を、両方使う', '予算の超過と、普段と違う増加を、別々に検出する')],
 next='次は「分野3 その4・保管とデータベースの費用」（タスク 3.4）',
 terms={'コスト配分タグ': '請求の明細に表示するために、管理アカウントで有効にしたタグ', '必須タグ': 'リソースの作成のときに、必ず付けると組織で決めたタグ。この会社では 4 つ', 'バックフィル': '有効にしたコスト配分タグを、過去のコストにもさかのぼって反映する処理', '償却コスト': '前払いやコミットメントの金額を、使った期間に分けて計算したコスト（Amortized cost）', '非ブレンドコスト': '請求された日の、実際の単価で計算したコスト（Unblended cost）', '分割請求ルール': '共通のコストを、比例・固定・均等の方法で、ほかの分類に配分する AWS Cost Categories の設定', '分割コスト配分データ': '共有の EC2 などのコストを、EKS の Pod や ECS のタスクごとに分けた、CUR の明細', 'ショーバック': '部門が使ったコストを示すこと。部門への請求はしない', 'チャージバック': '部門やグループ会社が使ったコストを、社内で実際に請求すること', '請求グループ': 'AWS Billing Conductor で、同じ単価で計算書を作るアカウントのまとまり', '計算書': 'AWS Billing Conductor が独自の単価で計算した明細。AWS からの請求額は変わらない', 'カスタムラインアイテム': 'AWS Billing Conductor の計算書に、定額か割合で加える行。管理料の上乗せなどに使う', 'requests': 'Kubernetes で、Pod が動くために確保する CPU とメモリの量', '名前空間': 'Kubernetes のクラスターの中を、チームやアプリごとに分ける単位', '予算アクション': '予算のしきい値に達したときに、IAM ポリシーや SCP の適用、EC2 の停止を実行する AWS Budgets の機能', 'AI 予算': 'Bedrock などの AI のコストを数分の遅れで集計し、通知や利用の拒否を行う AWS Budgets の予算', 'IAM プリンシパル': 'リクエストを送った IAM ユーザーやロール。Bedrock では、呼び出し元ごとのコストが記録される', 'セッションタグ': 'IAM ロールを引き受けるときに渡すタグ。CUR 2.0 の明細で、呼び出し元の部門を区別するために使う', 'Budgets': 'AWS Budgets。コストや使用量の予算を設定し、実績や予測がしきい値を超えると通知するサービス', 'required-tags': '決めたタグがリソースに付いているかを評価する、AWS Config のマネージドルール', '配分': '共通のコストを、決めた基準で事業や部門に分けること'},
 d_how='''章 タスク 3.3 で問われるのは、タグ付けの戦略、詳細な請求データの分析、タグ付けの強制、チャージバックとショーバック、予算と異常検出の 5 つです。
章 共通する考え方は、すべてのコストに所有者を決めることです。所有者がいないコストは、増えても誰も対応しません。
読 左の列から順に設定します。タグがそろっていないと、中央の列の集計も、右の列の通知も、事業ごとに分けられません。''',
 d_task='''章 アカウントとタグでコストを分類し、タグのない作成を SCP で拒否します。
章 CUR 2.0 と AWS Cost Categories で、コストを事業・Pod・アプリの単位に分けます。
章 AWS Budgets と Cost Anomaly Detection で、増加を担当者に通知します。
読 ケース 1・2 が分類、ケース 3〜6 が集計と配分、ケース 7 が監視です。''',
 goal_g='''
 k=eks:Amazon EKS／共有クラスター#5 | b=bedrock:推論プロファイル／アプリごと#6 | e=ec2:Amazon EC2／必須タグ付き#1 | . | .
 t=costexplorer:コスト配分タグ／4 つを有効化#1 | c=costexplorer:AWS Cost Categories／事業に分類・配分#4 | o=orgs:AWS Organizations／タグポリシーと SCP#2 | g=budgets:AWS Budgets／予算とアクション#7 | .
 d=cur:AWS Data Exports／CUR 2.0#3,5 | x=ci-warn:AWS Cost Anomaly Detection／急な増加を検出#7 | . | n=sns:Amazon SNS／コストの通知#7 | u=users:事業の責任者
 . | . | s=s3:Amazon S3／明細の保存先#3 | a=athena:Amazon Athena／SQL で集計#3 | .
 [acct 加工会社アカウント] k [acct AI 共通アカウント] b [acct 通販アカウント] e [acct 管理アカウント] t c o g d x n [acct 費用分析アカウント] s a
 k>c; b>c; e>c; o>e dash; t>c; t>d; c>x; x>n; g>n; n>u; d>s; s>a; a>u''',
 d_goal='''章 上の段は、コストが発生するメンバーアカウントです。リソースのタグ・Pod・推論プロファイルで、アカウントの中のコストを分けます。
章 中央の 2 段は管理アカウントです。全アカウントのコストを事業に分類し、予算の超過と急な増加を SNS で通知します。
章 下の段は費用分析アカウントです。CUR 2.0 の明細を S3 に保存し、Athena で集計します。
読 上の段から「コストの発生 → 分類と監視 → 明細の集計」の順に読みます。事業の責任者には、すぐの通知と、明細の集計の 2 つが届きます。
読 点線は、タグのない作成を拒否する SCP とタグポリシーです。管理アカウントのリソースには、SCP は効きません。''',
 no=('Flexible',),
 names={'コスト配分タグ': ('請求の明細に表示するために、管理アカウントで有効にしたタグ', 'https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html'), 'AWS Data Exports': ('CUR 2.0 などのコストのデータを、S3 バケットに定期的に出力するサービス', 'https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html'), 'AWS Quick Sight': ('集計したデータを、ダッシュボードで可視化し、共有する AWS Quick の BI の機能', 'https://aws.amazon.com/quick/quicksight/'), '分割請求ルール': ('共通のコストを、比例・固定・均等の方法で、ほかの分類に配分する AWS Cost Categories の設定', 'https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/splitcharge-cost-categories.html'), 'AWS Billing Conductor': ('独自の単価で、アカウントのグループごとの計算書を作るサービス', 'https://docs.aws.amazon.com/billingconductor/latest/userguide/what-is-billingconductor.html'), '予算アクション': ('予算のしきい値に達したときに、IAM ポリシーや SCP の適用、EC2 の停止を実行する AWS Budgets の機能', 'https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html'), 'AI 予算': ('Bedrock などの AI のコストを数分の遅れで集計し、通知や利用の拒否を行う AWS Budgets の予算', 'https://aws.amazon.com/blogs/aws-cloud-financial-management/ai-cost-governance/')})
CASES = [
dict(skill='3.3.1',
 t='|アカウントと必須タグ|で、コストを事業ごとに分類する',
 wrong='各チームが自由にタグを付ける',
 right='アカウントと 4 つの必須タグで分ける',
 need='事業・システム・環境ごとのコストを、すべてのアカウントで同じ基準で集計したい',
 cmp='''
 a-=tag:env=prod & x+=tag:Environment=prod | e=ec2:通販サイト | c=costexplorer:AWS Cost Explorer／コストの集計
 b-=tag:環境=本番 & y+=tag:Environment=prod | h=ecs:健康相談のアプリ | .
 [acct 通販アカウント] a x e [acct 健康相談アカウント] b y h
 - a>e; b>h; e>c; h>c bad 別の値
 + x>e; y>h; e>c; h>c 同じ値''',
 prob='「通販の本番のコストはいくらか」に答えるために、担当者がリソースの名前から所有者を推測し、表計算で 3 日かけて集計していた',
 key='「コストを部門ごとに分ける」→ アカウントの分割と、管理アカウントでのコスト配分タグの有効化',
 kw=('有効にする前のコストも、同じタグで分けて比較したい', 'コスト配分タグのバックフィル', '過去 12 か月まで。当時付いていたタグだけが対象'),
 d='''場 データ転送のコストも下がりました。次の会議で、社長が「通販と健康相談、どちらのコストが増えたのか」と質問します。
場 12 の開発チームで、`Env`・`env`・`環境` とタグの書き方が違います。リソースの 4 割には、タグがありません。
し タグのキーは、大文字と小文字を区別します。`Env` と `env` は、請求では別のタグになります。
し 組織でコスト配分タグを有効にできるのは、管理アカウントだけです。有効にしてから反映まで、最大 24 時間かかります。
ほ すぐに付け直せない既存のタグは、AWS Cost Categories のルールで `Env` と `env` を同じ値にまとめます。
試 「新しいタグのキーが、有効化の一覧に出ない」→ リソースに付けてから一覧に出るまで、最大 24 時間かかります。
注 タグの値は、請求の明細に表示されます。個人情報や機密の情報は書きません。''',
 fig=dict(title='|アカウント ID とタグ|の 2 つで、コストの所有者を決める', g='''
 t=tag:4 つの必須タグ／System=shop など | e=ec2:Amazon EC2／通販サイト | k=costexplorer:コスト配分タグ／4 つを有効化 | x=costexplorer:AWS Cost Explorer／コストの分析 | u=users:経理の担当者
 . | d=tag:タグのないコスト／一部のデータ転送 | . | . | .
 [acct 通販アカウント] t e d [acct 管理アカウント] k x
 t>e 1; e>k 2; k>x 3; d>x 4 アカウント別; x>u 5''', steps=['リソースの作成のときに、4 つの必須タグを付けます。System の値で、アカウントの中のシステムを区別します。', '使用量は、アカウント ID とタグの値とともに、管理アカウントの請求に集まります。', '4 つのキーをコスト配分タグとして有効にすると、最大 24 時間で Cost Explorer に表示されます。', 'タグの付かないコストは、アカウント ID で事業に分けます。', '経理の担当者は、事業・システム・環境を条件にして、月ごとのコストを比較します。'], d='''し 事業と環境はアカウントで分かれています。タグの `Environment` は、予算や自動停止の対象を選ぶときにも使います。
し 4 つのタグは、`CostCenter`・`System`・`Environment`・`Owner` です。使える値の一覧も、組織で 1 つに決めます。
ほ 1 つのアカウントをタグだけで分けると、タグの対象外のコストが「タグなし」に残り、事業に分けられません。
試 「部門の管理者に、自分のアカウントのコストだけを見せる」→ メンバーアカウントでの Cost Explorer の利用を許可します。
注 ネットワークアカウントのような共有のアカウントは、ID でもタグでも事業に分かれません。ケース 4 で配分します。'''),
 code=dict(title='|4 つのコスト配分タグ|を、管理アカウントで有効にする', sec='AWS CLI ・ コスト配分タグ', cap='4 つのタグを有効にし、過去のコストにも反映して、System ごとに集計するコマンド', lang='bash', src='''aws ce update-cost-allocation-tags-status \\
  --cost-allocation-tags-status \\
    TagKey=CostCenter,Status=Active \\
    TagKey=System,Status=Active \\
    TagKey=Environment,Status=Active \\
    TagKey=Owner,Status=Active

# 有効にする前のコストにも、タグを反映する（バックフィル）
aws ce start-cost-allocation-tag-backfill \\
  --backfill-from 2026-01-01T00:00:00Z

# System タグの値ごとに、11 月のコストを集計する
aws ce get-cost-and-usage --granularity MONTHLY \\
  --time-period Start=2026-11-01,End=2026-12-01 \\
  --metrics AmortizedCost \\
  --group-by Type=TAG,Key=System''', marks=[(3, 'CostCenter', 'タグのキーは、大文字と小文字を区別します。リソースのタグと同じ表記にします。'), (9, 'backfill', '過去 12 か月の月初まで指定できます。当時付いていたタグが対象です。'), (15, 'AmortizedCost', '前払いのコストを、使った期間に分けて集計します。')], d='''し バックフィルを実行できるのは、24 時間に 1 回です。開始日は、当月か過去 12 か月の月初を指定します。
し `UnblendedCost` を指定すると、請求された日の金額で集計します。前払いの月だけが大きくなります。
ほ Cost Explorer の画面は無料です。API は 1 リクエストに 0.01 ドルかかるので、大量の集計には CUR 2.0 が向きます。
注 バックフィルは、リソースにタグを付ける機能ではありません。タグがなかった期間のコストは、「タグなし」のままです。'''),
 table=dict(title='必須タグは、|使う目的|が決まっている 4 つに絞る', cols=['タグのキー', '値の例', '使う目的'], rows=[('CostCenter', '1010・1020', '部門への配分と、社内の請求'), ('System', 'shop・health', 'システムごとのコストの集計'), ('Environment', 'prod・stg・dev', '予算と、夜間の停止の対象'), ('Owner', 'team-shop', 'アラートと通知の宛先'), ('aws:createdBy（AWS が生成）', '作成したロールなど', '所有者が不明なリソースの調査')], hi=0, d='''し AWS が生成するタグも、管理アカウントで有効にすると請求に表示されます。`aws:createdBy` は、有効にした後に作成したリソースに付きます。
し 利用者が 1 つのリソースに付けられるタグは、50 個までです。
ほ 作成日や構成の履歴は、タグにしません。AWS CloudTrail と AWS Config に記録されています。
試 「誰が作成したか分からないリソースのコストを調べる」→ `aws:createdBy` か、CloudTrail の記録です。
注 必須タグを増やすほど、付け忘れと値の誤りが増えます。使う目的のないタグは、必須にしません。'''),
 quiz=[('組織の全アカウントのリソースに、CostCenter タグを付けた。3 日後も、管理アカウントの Cost Explorer で、このタグを条件に選べない。どうするか。', [('管理アカウントで、CostCenter をコスト配分タグとして有効にする', '有効にすると、最大 24 時間で Cost Explorer に表示されます。'), ('各メンバーアカウントで、CostCenter をコスト配分タグとして有効にする', '組織では、管理アカウントだけがコスト配分タグを有効にできます。'), ('タグポリシーで、CostCenter のキーの表記を統一する', 'タグの表記をそろえる機能です。請求の明細には表示されません。'), ('AWS Config の required-tags ルールで、CostCenter を評価する', 'タグのないリソースを検出する機能です。Cost Explorer には影響しません。')], 'タグを付けただけでは、請求に表示されません。管理アカウントで有効にします。'), ('1 つのアカウントで、3 つの事業のシステムが動いている。タグを付けられないコストも含めて、すべてのコストを事業ごとに分けたい。どうするか。', [('事業ごとに AWS アカウントを分け、アカウントの中はタグで分ける', 'タグの付かないコストも、アカウント ID で事業に分かれます。'), ('SCP で、事業のタグがないリソースの作成を拒否する', 'リソースの付け忘れは防げますが、タグを付けられないコストは残ります。'), ('事業ごとに VPC を分け、VPC に事業のタグを付ける', 'VPC のタグは、VPC の中のリソースのコストに引き継がれません。'), ('事業ごとに IAM ロールを分け、ロールのタグをコスト配分タグにする', 'ロールごとにコストが分かれるのは、Bedrock の呼び出しなどに限られます。')], '大きな単位はアカウント、アカウントの中はタグで分けます。')]),

dict(skill='3.3.3',
 t='|SCP とタグポリシー|で、タグのない作成を拒否する',
 wrong='タグ付けを文書で依頼する',
 right='SCP でタグのない作成を拒否する',
 need='必須タグのないリソースと、決めた値以外のタグを、作成のときに拒否したい',
 cmp='''
 d-=users:基盤チーム | s+=orgs:SCP／タグなしを拒否 | .
 u=users:開発者 | e=ec2:新しいインスタンス | c=costexplorer:AWS Cost Explorer／コストの集計
 - d>u 依頼; u>e; e>c bad 4 割がタグなし
 + u>e; s>e dash; e>c タグ付き''',
 prob='タグ付けを年 2 回依頼しても、新しいリソースの 4 割にタグがなく、所有者を探す作業が毎月続いていた',
 key='「タグのない作成を拒否する」→ SCP の aws:RequestTag の条件。「キーと値の表記をそろえる」→ タグポリシー',
 kw=('必須タグのない既存のリソースを、全アカウントで見つけたい', 'AWS Config の required-tags ルール', '作成した後に検出する。作成は拒否しない'),
 d='''場 4 つの必須タグを決め、12 の開発チームに文書で依頼しました。次の月も、新しいリソースの 4 割にタグがありません。
場 付け忘れのほか、`CostCenter` の値に部署の名前を書いた例もあります。依頼だけでは、表記がそろいません。
し SCP の `Null` 条件は、リクエストに指定したキーがないと `true` になります。`Deny` と組み合わせて、タグのない作成を拒否します。
し タグポリシーは、キーの表記と値の一覧を決めます。`enforced_for` に書いたサービスでは、合わない値を付ける操作を拒否します。
ほ タグポリシーを強制しても、タグのない作成は拒否されません。必須にするには、SCP と組み合わせます。
試 「SCP を適用したのに、管理アカウントではタグなしで作成できる」→ SCP は、管理アカウントには効きません。
注 SCP は権限の上限を決めるだけで、許可は与えません。作成の許可は、IAM ポリシーで与えます。''',
 fig=dict(title='|作成の前・作成時・作成後|に、必須タグを確認する', g='''
 . | p=orgs:タグポリシー／必須のキーと値 | s=orgs:SCP／タグなしを拒否 | . | .
 u=users:開発者 | f=cfn:CloudFormation Hooks／必須タグの検証 | e=ec2:Amazon EC2／新しいリソース | c=config:Config ルール／required-tags | a=config:Config アグリゲータ／全アカウントの結果
 [acct 管理アカウント] p s [acct 開発アカウント] f e c [acct 監査アカウント] a
 u>f 1; u>e 2 CLI; f>e 3; e>c 4; c>a 5; p>f dash; s>e dash''', steps=['CloudFormation Hooks が、テンプレートをタグポリシーの必須のキーと照合し、不足があれば作成の前に止めます。', 'コンソールや CLI からの作成は、CostCenter タグがなければ SCP が拒否します。', '検証に合格したテンプレートだけが、タグの付いたリソースを作成します。', 'required-tags ルールが、以前からあるリソースも評価し、タグの不足を検出します。', '結果を監査アカウントに集約します。基盤チームが、所有者にタグの追加を依頼します。'], d='''し 必須のキーは、タグポリシーの `report_required_tag_for` に書きます。Hook は `AWS::TagPolicies::TaggingComplianceValidator` です。
し Hook の動作は、警告だけの `WARN` と、デプロイを止める `FAIL` から選びます。アカウントとリージョンごとに有効にします。
ほ AWS Config の自動修復で、タグを付けることもできます。値を誤ると別の部門のコストになるので、ここでは検出だけにします。
試 「Terraform の適用の前に、必須タグを確認する」→ タグポリシーの必須タグを、`plan` の結果と照合します。
注 Config ルールが評価するのは、記録の対象にしたリソースタイプだけです。'''),
 code=dict(title='CostCenter タグのない|作成を拒否|する', sec='JSON ・ SCP', cap='EC2・EBS・RDS のタグのない作成と、EC2 のタグ削除を拒否する SCP', lang='json', src='''{ "Version": "2012-10-17", "Statement": [
  { "Sid": "NeedCostCenter",
    "Effect": "Deny",
    "Action": ["ec2:RunInstances", "ec2:CreateVolume",
               "rds:CreateDBInstance"],
    "Resource": ["arn:aws:ec2:*:*:instance/*",
                 "arn:aws:ec2:*:*:volume/*",
                 "arn:aws:rds:*:*:db:*"],
    "Condition": {
      "Null": { "aws:RequestTag/CostCenter": "true" } } },
  { "Sid": "KeepCostCenter",
    "Effect": "Deny",
    "Action": ["ec2:DeleteTags"],
    "Resource": "*",
    "Condition": { "ForAnyValue:StringEquals":
      { "aws:TagKeys": ["CostCenter"] } } }
] }''', marks=[(6, 'instance/*', '作成時にタグを付けるリソースだけを指定します。AMI を含めると、起動がすべて失敗します。'), (10, 'Null', 'リクエストに CostCenter タグがないと true になり、作成を拒否します。'), (13, 'DeleteTags', '作成した後に、CostCenter タグを削除する操作も拒否します。')], d='''し EC2 インスタンスを起動すると、EBS ボリュームも作成されます。この SCP では、両方にタグの指定が必要です。
し 4 つのタグを必須にするときは、キーごとに `Statement` を分けます。1 つの `Null` に並べると、すべてのタグがないときだけ拒否されます。
ほ IAM ポリシーにも同じ条件を書けます。各アカウントの管理者が変更できない上限にするには、SCP を使います。
注 Auto Scaling などのサービスにリンクされたロールには、SCP が効きません。起動テンプレートにタグを書き、AWS Config で検出します。
注 先に検証 OU で適用し、必要な作成が拒否されないことを確認します。'''),
 table=dict(title='必須タグを確認する機能を、|動作する時点|で選ぶ', cols=['機能', '動作する時点', 'できること'], rows=[('タグポリシーの必須タグ', 'IaC のデプロイの前', '必須のキーがないテンプレートを止める'), ('SCP の aws:RequestTag', '作成のリクエスト', 'タグのない作成を、どの方法でも拒否する'), ('タグポリシーの強制', 'タグの付与と変更', '決めた値以外のタグを拒否する'), ('CloudFormation のスタックのタグ', 'スタックの作成', '中のリソースに、同じタグを付ける'), ('AWS Config の required-tags', '作成の後', 'タグのないリソースを検出する')], hi=1, d='''し `required-tags` ルールには、キーと値の組を 6 つまで指定できます。
し Auto Scaling グループのタグは、`PropagateAtLaunch` を有効にすると、起動する EC2 インスタンスにも付きます。
ほ AWS Service Catalog の TagOptions は、カタログの製品を起動するときに、決めたキーと値を付ける機能です。
試 「開発者の作業を増やさずに、同じタグを付ける」→ スタックのタグか、起動テンプレートのタグです。拒否する機能とは分けて選びます。
注 スタックのタグは、CloudFormation がタグに対応するリソースにだけ付きます。'''),
 quiz=[('全アカウントで、CostCenter タグのない EC2 インスタンスの起動を拒否したい。コンソール・CLI・CloudFormation のどこから起動しても、同じ結果にする。どうするか。', [('SCP で、aws:RequestTag/CostCenter が Null の ec2:RunInstances を拒否する', 'リクエストにタグがなければ、どの方法でも起動を拒否します。'), ('タグポリシーで、CostCenter に使える値の一覧を強制する', '付けたタグの値は検証しますが、タグのない起動は拒否しません。'), ('タグポリシーの必須タグを、CloudFormation Hooks で検証する', 'CloudFormation だけが対象です。コンソールと CLI の起動は拒否できません。'), ('AWS Config の required-tags ルールを、全アカウントに配布する', '起動した後に検出する機能です。起動は拒否できません。')], 'タグのない作成の拒否は SCP、値の統一はタグポリシー、検出は AWS Config です。'), ('CostCenter タグのない作成を拒否する SCP を、EC2 のインスタンスとボリュームに適用した。CLI でインスタンスに CostCenter タグを指定しても、起動が拒否される。原因はどれか。', [('同時に作成される EBS ボリュームに、CostCenter タグを指定していない', 'TagSpecifications に、volume のタグも指定すると起動できます。'), ('起動に使う AMI に、CostCenter タグが付いていない', 'SCP の対象は、インスタンスとボリュームです。AMI のタグは評価しません。'), ('CostCenter を、コスト配分タグとして有効にしていない', '請求の明細に表示するための設定です。起動の可否には影響しません。'), ('タグポリシーに、CostCenter のキーを定義していない', 'タグポリシーがなくても、SCP の条件は評価されます。')], 'EC2 の起動では、インスタンスとボリュームの両方にタグを指定します。')]),

dict(skill='3.3.2',
 t='|CUR 2.0 と Athena|で、コストが増えた原因を特定する',
 wrong='請求書の PDF でコストを調べる',
 right='CUR 2.0 を Athena で集計する',
 need='リソースごとのコストを、バケットや操作などの条件で、自由に集計したい',
 cmp='''
 u=users:経理の担当者 | a-=tag:請求書の PDF／サービスの合計 & t+=athena:SQL で集計 | s+=s3:リソースごとの明細
 . | b=s3:通販の S3 バケット | x+=cur:AWS Data Exports／CUR 2.0
 - u>a bad 原因は不明; b>a
 + u>t; t>s; x>s; b>x''',
 prob='S3 のコストが 2 倍になったが、請求書にはサービスの合計しかなく、原因のバケットを特定できなかった',
 key='「リソースごと・1 時間ごとの明細を SQL で」→ CUR 2.0 と Athena。「傾向と予測を画面で」→ Cost Explorer',
 kw=('複数のクラウドのコストを、同じ列の形式で比較したい', 'FOCUS 形式のエクスポート', 'AWS Data Exports で、CUR 2.0 とは別に作成する'),
 d='''場 新しいリソースには、必須タグが付くようになりました。次の月、通販の本番の S3 のコストが 2 倍になります。
場 請求書で分かるのは、S3 の合計だけです。どのバケットの、どの操作が増えたのかは分かりません。
し AWS Data Exports は、CUR 2.0 を S3 バケットに出力します。更新は 1 日に最大 3 回で、リソース ID と 1 時間の単位を選べます。
ほ Cost Explorer では、月ごとのデータを最大 38 か月見られます。リソースごとのデータは、過去 14 日だけです。
試 「節約できる候補を、組織の全体で集めて金額の順に見る」→ 明細の分析ではなく、Cost Optimization Hub です。
注 明細には、全アカウントのリソース ID とコストが含まれます。読み取りの権限は、分析の担当者だけに与えます。''',
 fig=dict(title='|費用分析アカウント|に明細を集約し、Athena で集計する', g='''
 x=cur:AWS Data Exports／CUR 2.0 | s=s3:Amazon S3／明細（Parquet） | . | q=quick:AWS Quick Sight／部門ごとの画面 | u=users:開発チーム
 . | g=gluecatalog:AWS Glue Data Catalog／表の定義 | a=athena:Amazon Athena／SQL で集計 | . | f=users:経理の担当者
 [acct 管理アカウント] x [acct 費用分析アカウント] s a q g
 x>s 1; f>a 2; a>s 3; a>g; a>q 4; q>u 5''', steps=['管理アカウントの Data Exports が、費用分析アカウントの S3 バケットに、CUR 2.0 を直接出力します。', '経理の担当者は、費用分析アカウントの Athena で SQL を実行します。管理アカウントには入りません。', 'Athena は、Glue Data Catalog の表の定義を使い、指定した月のファイルだけを読み取ります。', '集計の結果を、Quick Sight のダッシュボードに表示します。', '開発チームは、自分の部門のコストだけを画面で確認します。'], d='''し 出力の設定で Athena との統合を選ぶと、Parquet 形式になります。表を作るためのスクリプトも、バケットに出力されます。
し 出力先のバケットポリシーで、管理アカウントからの出力を許可します。別のアカウントへ、レプリケーションでコピーする必要はありません。
ほ AWS が公開する Cloud Intelligence Dashboards は、CUR 2.0 を使う Quick Sight のダッシュボードのテンプレートです。
試 「分析の担当者に、管理アカウントの権限を与えたくない」→ 明細を、別のアカウントの S3 バケットに出力します。
注 Quick Sight の行レベルセキュリティを設定しないと、画面を開いた全員に、全部門のコストが表示されます。'''),
 code=dict(title='S3 のコストを、|バケットと操作|ごとに集計する', sec='SQL ・ Amazon Athena', cap='11 月の S3 のコストを、バケットと操作の種類ごとに、金額の大きい順に並べる SQL', lang='sql', src='''SELECT
  line_item_resource_id  AS bucket,
  line_item_operation    AS operation,
  resource_tags['user_system'] AS system,
  SUM(line_item_unblended_cost) AS cost
FROM cur2
WHERE billing_period = '2026-11'
  AND line_item_product_code = 'AmazonS3'
  AND line_item_line_item_type = 'Usage'
GROUP BY 1, 2, 3
ORDER BY cost DESC
LIMIT 20;''', marks=[(3, 'operation', 'PutObject や ListBucket など、S3 の操作の種類です。'), (4, 'resource_tags', '有効にしたコスト配分タグの値です。System タグは user_system に入ります。'), (7, 'billing_period', '月のパーティションを指定し、読み取るデータ量と料金を減らします。')], d='''し この SQL で、通販の画像のバケットの `ListBucket` が急増したと分かりました。画像を表示するたびに、一覧を取得していました。
し `line_item_line_item_type` には、`Usage` のほか、税金の `Tax`、割引を適用した `SavingsPlanCoveredUsage` などがあります。
ほ Savings Plans を適用した EC2 のコストは、`savings_plan_savings_plan_effective_cost` の列で集計します。
注 Athena の料金は、読み取ったデータ量で決まります。月を指定しないと、すべての月のファイルを読み取ります。'''),
 table=dict(title='コストを調べるサービスを、|分析の目的|で選ぶ', cols=['分析の目的', 'サービス', '特徴'], rows=[('傾向・予測・タグごとの比較', 'AWS Cost Explorer', '画面で条件を選んで確認'), ('リソースごとの明細の集計', 'CUR 2.0 と Amazon Athena', 'SQL で、ほかのデータとも結合'), ('複数のクラウドの比較', 'FOCUS 形式のエクスポート', '業界で共通の列の形式'), ('節約できる候補と金額', 'Cost Optimization Hub', '組織の推奨事項を集約'), ('部門ごとの画面での公開', 'AWS Quick Sight', '行の単位で閲覧を制限')], hi=1, d='''し Cost Explorer の予測は、月の単位で 18 か月先、日の単位で 3 か月先まで表示できます。
ほ Cost Optimization Hub は、サイズの変更・停止・Savings Plans の購入などの候補を、割引を反映した金額で示します。
試 問題文や選択肢では「AWS Cost and Usage Reports」と書かれることがあります。CUR 2.0 は、列の構成を固定した新しい形式です。
注 Cost Explorer で 1 時間の単位を使うには、設定で有効にします。対象は過去 14 日で、料金がかかります。'''),
 quiz=[('財務部門が、全アカウントのリソースごとのコストを 1 時間の単位で集計し、S3 にある売上のデータと結合したい。サーバーは管理しない。どうするか。', [('AWS Data Exports で CUR 2.0 を S3 に出力し、Athena で売上と結合する', 'リソースごとの明細を、サーバーレスの SQL で売上と結合できます。'), ('Cost Explorer で 1 時間の単位を有効にし、CSV をダウンロードする', '1 時間の単位は過去 14 日だけです。売上との結合も手作業になります。'), ('Cost Optimization Hub の推奨事項を、S3 に出力する', '節約の候補の一覧です。リソースごとの使用量とコストの明細はありません。'), ('AWS Budgets のレポートを、毎日メールで受け取る', '予算と実績の比較です。リソースごとの明細は含まれません。')], '最も細かい明細は CUR 2.0 で出力し、Athena の SQL で集計します。'), ('部門ごとの月のコストを比べると、ある部門の 1 月だけが 10 倍だった。1 月に、1 年分の Savings Plans を全額前払いで購入していた。月ごとに正しく比較するには、どうするか。', [('償却コスト（Amortized cost）で表示する', '前払いの金額が、1 年の利用に分けて表示されます。'), ('非ブレンドコスト（Unblended cost）で表示する', '請求された日の金額です。1 月だけが大きいままです。'), ('ブレンドコスト（Blended cost）で表示する', '組織の平均の単価で計算します。前払いの金額は、期間に分かれません。'), ('料金タイプの条件で、Savings Plans の前払いを除外する', '前払いの金額が消えるため、実際のコストより小さくなります。')], '前払いやコミットメントがあるコストの比較には、償却コストを使います。')]),

dict(skill='3.3.4',
 t='|AWS Cost Categories|で、共通のコストを事業に配分する',
 wrong='共通のコストを基盤チームに付ける',
 right='分割請求ルールで各事業に配分する',
 need='ネットワークやログの保管などの共通のコストを、計算の方法を示して、各事業に配分したい',
 cmp='''
 n=nfw:AWS Network Firewall／全 VPC の検査 | a-=costexplorer:AWS Cost Explorer／アカウント別 & c+=costexplorer:AWS Cost Categories／事業の分類と配分 | k-=users:基盤チーム & j+=users:各事業の責任者
 l=s3:全アカウントのログ | . | .
 [acct 基盤のアカウント] n l
 - n>a; l>a; a>k bad 800 万円
 + n>c; l>c; c>j 配分''',
 prob='共通の基盤の月 800 万円が、すべて基盤チームのコストに見え、各事業の責任者は、自分の使用量の増加に気付かなかった',
 key='「アカウントやタグを自社の分類にまとめ、共通のコストを配分する」→ AWS Cost Categories と分割請求ルール',
 kw=('分類のルールを変更し、過去の月のコストにも適用したい', 'コストカテゴリの適用の開始月を指定', '過去 12 か月まで。タグの付け直しは不要'),
 d='''場 S3 のコストは元に戻りました。次の会議では、基盤チームのコストが、どの事業よりも大きく表示されます。
場 Network Firewall・NAT ゲートウェイ・ログの保管は、全事業が使います。請求は、基盤チームが管理するアカウントに付きます。
し 分類のルールは上から順に評価し、最初に一致した値を付けます。共通のコストのルールを先頭に置くことが、推奨されています。
し 分割請求ルールの方法は、比例（`PROPORTIONAL`）・固定の割合（`FIXED`）・均等（`EVEN`）の 3 つです。
ほ コスト配分タグは、リソースに付けた値で分けます。Cost Categories は、リソースを変更せずに、請求の側で分類します。
試 「分類の結果を予算や異常検出の条件に使う」→ Cost Categories の値は、AWS Budgets と Cost Anomaly Detection でも選べます。
注 分割請求ルールの結果は、コストカテゴリの詳細ページと、その CSV だけに出ます。Cost Explorer と CUR 2.0 の金額は変わりません。''',
 fig=dict(title='共通のコストを、|各事業のコストに比例|して配分する', g='''
 n=nfw:AWS Network Firewall／全 VPC の検査 | . | . | .
 e=ecs:Amazon ECS／通販サイト | r=costexplorer:AWS Cost Categories／事業の分類 | s=costexplorer:分割請求ルール／割合で配分 | u=users:事業の責任者
 k=eks:Amazon EKS／水産加工のアプリ | b=ci-doc:AWS Billing Conductor／独自の単価の計算書 | . | v=users:加工会社の経理
 [acct ネットワークアカウント] n [acct 通販アカウント] e [acct 加工会社アカウント] k [acct 管理アカウント] r s b
 n>r 1; e>r 2; r>s 3; s>u 4; k>b 5; b>v''', steps=['先頭のルールで、ネットワークアカウントのコストを「共通」に分類します。', '次のルールで、事業のアカウントと System タグのコストを、事業ごとの値に分類します。', '分割請求ルールで、「共通」のコストを、各事業のコストに比例して配分します。', '配分の結果を、事業の責任者に毎月示します。実際の請求はしないショーバックです。', 'グループ会社の加工会社には、独自の単価の計算書を渡します。社内で請求するチャージバックです。'], d='''し どのルールにも一致しないコストは、`DefaultValue` の値になります。未分類の割合を毎月確認し、ルールを追加します。
し Billing Conductor では、加工会社のアカウントを 1 つの請求グループにまとめ、料金ルールで単価を決めます。
ほ Billing Conductor の計算書は、公開のオンデマンド料金が基準です。クレジット・税・AWS サポートの料金は含まれません。
試 「AWS からの請求額を変えずに、管理料を加えた計算書を渡す」→ Billing Conductor のカスタムラインアイテムです。
注 分類の誤りが残ったままチャージバックを始めると、誤った金額を請求します。最初の半年は、ショーバックで金額を確認します。'''),
 code=dict(title='共通のコストを、|比例|で 2 つの事業に配分する', sec='YAML ・ CloudFormation', cap='アカウントとタグで事業に分類し、共通のコストを比例で配分するテンプレート', lang='yaml', src='''BusinessCategory:
  Type: AWS::CE::CostCategory
  Properties:
    Name: Business
    RuleVersion: CostCategoryExpression.v1
    DefaultValue: Unallocated
    Rules: |
      [ { "Value": "shared", "Rule": { "Dimensions": {
            "Key": "LINKED_ACCOUNT", "Values": ["444455556666"] } } },
        { "Value": "ec", "Rule": { "Dimensions": {
            "Key": "LINKED_ACCOUNT", "Values": ["111122223333"] } } },
        { "Value": "health", "Rule": { "Tags": {
            "Key": "System", "Values": ["health"] } } } ]
    SplitChargeRules: |
      [ { "Source": "shared", "Method": "PROPORTIONAL",
          "Targets": ["ec", "health"] } ]''', marks=[(6, 'Unallocated', 'どのルールにも一致しないコストの値です。この値の割合を毎月確認します。'), (8, 'shared', '共通のコストのルールを、先頭に置きます。上から順に評価されるためです。'), (15, 'PROPORTIONAL', '各事業のコストに比例して配分します。固定は FIXED、均等は EVEN です。')], d='''し 1 つのコストカテゴリに書ける分割請求ルールは、10 個までです。
し `FIXED` では、`Parameters` の `ALLOCATION_PERCENTAGES` に、`Targets` と同じ順で割合を書きます。合計は 100 にします。
し `health` は `System` タグで分類します。健康相談の開発用の EC2 のように、ほかの事業と共有するアカウントのコストも分類できます。
ほ `EVEN` は、事業の大きさに関係なく同じ金額を配分します。金額の小さい共通のツールに向きます。
注 配分元にした値を、別のルールの配分先にはできません。共通のコストを 2 段階で配分する計算は、作れません。'''),
 table=dict(title='共通のコストの|配分の基準|を、コストの種類で選ぶ', cols=['配分の基準', '向くコスト', '注意すること'], rows=[('使用量', 'データ転送・EKS・Bedrock', '使用量を測定する設定が必要'), ('各事業のコストに比例', 'セキュリティ・ログの保管', 'ほかの事業の増減で、配分額が変わる'), ('固定の割合', '専用線・長期の契約', '割合を年に 1 回見直す'), ('均等', '金額の小さい共通のツール', '小さな事業の負担が大きくなる')], hi=1, d='''し Savings Plans と RI の割引は、組織のアカウントの間で共有されます。共有する範囲は、管理アカウントの請求の設定で決めます。
ほ Transit Gateway のデータ処理の料金は、送信側のアカウントに付きます。Flexible Cost Allocation で、宛先か中央のアカウントに変更できます。
試 「使用量の少ない部門から、均等の配分に苦情が出た」→ 比例か、使用量を基準にした配分に変更します。
注 配分の基準は、事業の責任者と先に合意します。毎月変えると、前の月と比較できません。'''),
 quiz=[('10 の事業が、共有の NAT ゲートウェイと Network Firewall を使う。この共通のコストを、各事業の AWS のコストに比例して、毎月配分したい。最も少ない運用の負担で行うには、どうするか。', [('Cost Categories で事業の分類を作り、比例の分割請求ルールを設定する', '配分は自動で計算され、詳細ページと CSV で確認できます。'), ('CUR 2.0 を Athena で集計し、配分の SQL を毎月実行する', '計算はできますが、SQL と事業の対応表を保守し続ける必要があります。'), ('NAT ゲートウェイに、10 の事業の CostCenter タグを付ける', '1 つのキーに付けられる値は 1 つです。コストを 10 の事業に分けられません。'), ('AWS Budgets で、共通のコストの予算を事業ごとに作る', '予算との比較と通知の機能です。コストは配分されません。')], '共通のコストは、Cost Categories の分割請求ルールで配分します。'), ('グループの IT 会社が、グループ各社の AWS アカウントを 1 つの組織で管理している。公開の料金に 5% の管理料を加えた計算書を、各社に毎月渡したい。どうするか。', [('AWS Billing Conductor で会社ごとの請求グループを作り、料金ルールを設定する', '独自の単価で計算した明細を、会社ごとに作成できます。'), ('Cost Categories の分割請求ルールで、管理料の 5% を各社に配分する', '発生したコストを分ける機能です。管理料の上乗せはできません。'), ('会社ごとに別の組織を作り、それぞれが請求書を受け取る', 'AWS の料金のままの請求書です。管理料は加わりません。'), ('Cost Explorer のレポートを会社ごとに保存し、共有する', '実際のコストの表示だけです。独自の単価では計算できません。')], '分類と配分は Cost Categories、独自の単価の計算書は Billing Conductor です。')]),

dict(skill='3.3.4',
 t='|分割コスト配分データ|で、EKS のコストを Pod ごとに分ける',
 wrong='クラスターのコストを等分する',
 right='Pod のリソース量でコストを分ける',
 need='共有の EKS クラスターを使う 9 チームに、使ったリソースに応じたコストを示したい',
 cmp='''
 a=ci-cube:分析チームの Pod／GPU を使用 | n=ec2:EKS のノード | x-=tag:9 チームで等分／約 67 万円ずつ & c+=cur:分割コスト配分データ／名前空間ごと
 b=ci-cube:受注チームの Pod／1 vCPU | . | .
 [acct 加工会社アカウント] a b n
 - a>n; b>n; n>x bad 月 600 万円
 + a>n; b>n; n>c''',
 prob='共有クラスターの月 600 万円を 9 チームで等分したため、GPU を使う 1 チームのコストを、ほかの 8 チームが負担していた',
 key='「共有の ECS・EKS のコストを、タスクや Pod ごとに分ける」→ 分割コスト配分データを有効にした CUR 2.0',
 kw=('Pod に付けた独自のラベルで、コストを集計したい', 'Kubernetes のラベルを、コスト配分タグとして有効化', '取り込めるラベルは、Pod ごとに 50 個まで'),
 d='''場 共通の基盤のコストは、事業に配分できました。残るのは、加工会社の共有クラスターです。9 チームの Pod が動いています。
場 1 台のノードに複数のチームの Pod があるため、EC2 のタグでは分けられません。使用量の少ないチームが、等分に反対しています。
し 管理アカウントの Cost Management の設定で EKS を選び、CUR 2.0 でも「分割コスト配分データ」と「リソース ID」を選びます。
し `aws:eks:namespace` などのタグが自動で付き、名前空間・ワークロード・ノードの単位で集計できます。
ほ チームごとにクラスターを分けると、コストも分かれます。ただし、クラスターの料金と更新の作業が、チームの数だけ増えます。
試 「有効にしたのに、Cost Explorer に Pod ごとのコストが出ない」→ 分割コスト配分データは、CUR だけに出力されます。
注 有効にしてから CUR に出力されるまで、最大 24 時間かかります。''',
 fig=dict(title='ノードの EC2 のコストを、|Pod のリソース量|で分ける', g='''
 a=ci-cube:分析チームの Pod／GPU を使用 | n=ec2:Amazon EC2／EKS のノード | s=cur:分割コスト配分データ／Pod ごとの明細 | q=athena:Amazon Athena／名前空間で集計 | u=users:9 つのチーム
 b=ci-cube:受注チームの Pod／1 vCPU | p=prometheus:Amazon Managed Service for Prometheus／実際の使用量 | . | . | v=users:基盤チーム
 [acct 加工会社アカウント] a b n p [acct 管理アカウント] s [acct 費用分析アカウント] q
 a>n 1; b>n; n>s 2; p>s 3 dash; s>q 4; q>u 5; q>v''', steps=['Pod は、requests の CPU とメモリをノードに確保します。チームごとに、名前空間を分けています。', '分割コスト配分データが、ノードの EC2 のコストを、1 時間ごとに Pod へ分けます。', 'Prometheus の使用量を取り込み、requests と使用量の大きいほうで計算します。', 'CUR 2.0 に出力された Pod ごとの明細を、Athena で名前空間ごとに集計します。', '各チームには Pod のコストを、基盤チームにはノードの未使用分のコストを示します。'], d='''し 計算に使う値は、リソースのリクエストだけ・Amazon Managed Service for Prometheus・CloudWatch Container Insights から選びます。
し GPU などのアクセラレーターがあるインスタンスは、どれを選んでも `requests` の値で計算します。
し Pod に分ける金額は、Savings Plans などの割引を反映した償却コストです。請求の明細と照合できます。
ほ CloudWatch Container Insights の画面では、CPU とメモリの使用量が分かります。金額は表示されません。
試 「一部の Pod のコストが出ない」→ リソースのリクエストだけで計算する設定では、`requests` のない Pod は明細に出ません。'''),
 code=dict(title='Pod のコストと未使用分を、|名前空間ごと|に集計する', sec='SQL ・ Amazon Athena', cap='共有クラスターの 11 月のコストを、名前空間ごとに金額の大きい順に並べる SQL', lang='sql', src='''SELECT
  resource_tags['aws_eks_namespace'] AS namespace,
  SUM(split_line_item_split_cost)    AS used_cost,
  SUM(split_line_item_unused_cost)   AS unused_cost
FROM cur2
WHERE billing_period = '2026-11'
  AND resource_tags['aws_eks_cluster_name'] = 'kakou-prod'
  AND split_line_item_split_cost IS NOT NULL
GROUP BY 1
ORDER BY used_cost DESC;''', marks=[(2, 'aws_eks_namespace', '名前空間の列です。分割コスト配分データが、自動で付ける値です。'), (3, 'split_cost', 'Pod のリソース量に応じて分けた、EC2 のコストです。'), (4, 'unused_cost', 'ノードの未使用分のコストを、Pod に割り当てた値です。')], d='''し 1 つの Pod のコストの合計は、`split_line_item_split_cost` と `split_line_item_unused_cost` の和です。
し `IS NOT NULL` の条件で、Pod の行だけを選びます。ノードの EC2 の行と、二重に集計することを防ぎます。
ほ `aws_eks_namespace` の代わりに `aws_eks_deployment` を使うと、Deployment ごとに集計できます。
注 `resource_tags` のキーの表記は、タグの名前と違います。SQL を書く前に、出力された表で実際のキーを確認します。
注 EKS クラスターの時間料金、EBS、ロードバランサーのコストは、Pod の行に含まれません。別に集計して配分します。'''),
 table=dict(title='共有リソースのコストを、|分ける単位|ごとの方法で配分する', cols=['共有リソース', '分ける単位', '方法'], rows=[('Amazon EKS のノード', 'Pod・名前空間・ラベル', '分割コスト配分データ'), ('Amazon ECS のクラスター', 'タスク・サービス', '分割コスト配分データ'), ('Amazon S3 のバケット', 'プレフィックス', '分割コスト配分データ'), ('NAT ゲートウェイ', '通信したリソース', 'Networking Flexible Cost Allocation'), ('Amazon Aurora', 'クラスター', 'チームごとにクラスターを分ける')], hi=0, d='''し S3 のプレフィックスごとの配分には、S3 Storage Lens のアドバンスドティアで、請求への公開を有効にします（2026 年 11 月から）。
し NAT ゲートウェイには、コスト配分のポリシーを関連付けます。結果は CUR に出力され、請求の合計は変わりません（2026 年 11 月から）。
ほ Transit Gateway は、メータリングポリシーで、送信側・宛先・中央のどのアカウントに料金を付けるかを選びます。
試 「1 つの Aurora クラスターを、複数のチームが使う」→ 請求では分けられません。クラスターを分けるか、社内の基準で配分します。'''),
 quiz=[('20 チームが 1 つの Amazon EKS クラスターを共有し、チームごとに名前空間がある。サードパーティーのツールを導入せずに、CPU とメモリの使用に応じたコストを、請求の明細から集計したい。どうするか。', [('分割コスト配分データを有効にし、CUR 2.0 を名前空間ごとに集計する', 'EC2 のコストが Pod ごとに分かれ、請求の明細とも一致します。'), ('ノードの EC2 に CostCenter タグを付け、コスト配分タグとして有効にする', '1 台のノードで複数のチームの Pod が動くため、チームごとに分かれません。'), ('CloudWatch Container Insights で、名前空間ごとの使用率を表示する', 'リソースの使用量は分かりますが、請求のコストは分かれません。'), ('Cost Categories の分割請求ルールで、20 チームに均等に配分する', '均等の配分です。チームごとの CPU とメモリの使用量は反映されません。')], '共有の EKS のコストは、分割コスト配分データで Pod ごとに分けます。'), ('分割コスト配分データで EKS のコストを分け、Prometheus の使用量も計算に使う。ある Pod は、CPU の使用率が 10% なのに、配分されたコストが大きい。requests は 16 vCPU である。どう直すか。', [('requests を、実際の使用量に近い値に下げる', 'requests と使用量の大きいほうで計算します。requests を下げると、配分も下がります。'), ('limits を、実際の使用量に近い値に下げる', 'limits は計算に使いません。requests が 16 vCPU のままなら、配分は変わりません。'), ('計算の方法を、リソースのリクエストだけに変更する', '使用量を見なくなるだけです。requests の 16 vCPU で計算され、配分は変わりません。'), ('CPU の使っていない分のコストを、基盤チームに配分する', '確保した CPU は、ほかの Pod が使えません。未使用分ではなく、その Pod のコストです。')], 'コストは、requests と使用量の大きいほうで計算されます。')]),

dict(skill='3.3.4',
 t='|推論プロファイル|で、Bedrock のコストをアプリごとに分ける',
 wrong='1 つのプロファイルを部門で共有する',
 right='アプリごとにプロファイルを作る',
 need='Bedrock のコストをアプリごとに分け、請求の明細で所有者を特定したい',
 cmp='''
 a=ecs:商品説明の作成 | p-=bedrock:推論プロファイル／通販部門 & r+=bedrock:推論プロファイル／App=catalog | c=costexplorer:AWS Cost Explorer／コストの集計
 b=ecs:商品の質問 | q+=bedrock:推論プロファイル／App=qa | .
 [acct 通販アカウント] a b [acct AI 共通アカウント] p r q
 - a>p; b>p; p>c bad 部門の合計
 + a>r; b>q; r>c アプリ別; q>c''',
 prob='1 つの推論プロファイルを通販部門の全アプリで共有していたため、コストが 3 倍になった原因のアプリを、1 週間特定できなかった',
 key='「アプリごとに分ける」→ タグを付けたアプリケーション推論プロファイル。「呼び出したロールごと」→ IAM プリンシパル',
 kw=('アプリごとのトークン数の急増を、分単位で検出したい', 'CloudWatch の InputTokenCount のアラーム', 'ModelId のディメンションで、プロファイルごとに分かれる'),
 d='''場 EKS のコストは、Pod ごとに分かれました。次の月、通販部門の Bedrock のコストが 3 倍になります。
場 AI 共通アカウントの推論プロファイルは、部門ごとに 1 つです。商品説明の作成と商品の質問の、どちらが増えたのか分かりません。
し アプリケーション推論プロファイルは、基盤モデルかシステム定義の推論プロファイルを指定して作り、`App` などのタグを付けます。
し 1 つのプロファイルに指定できるモデルは 1 つです。アプリが 2 つのモデルを使うなら、プロファイルも 2 つ作ります。
ほ IAM プリンシパルによるコスト配分は、呼び出したロールを自動で記録します。1 つのロールを共有するアプリは、分けられません。
試 「コードの変更を最小にして、アプリごとに分ける」→ `modelId` の値を、プロファイルの ARN に変更します。
注 プロファイルのタグも、管理アカウントでコスト配分タグとして有効にします。有効にするまで、請求には表示されません。''',
 fig=dict(title='Bedrock のコストを、|アプリと部門|の 2 つの軸で記録する', g='''
 a=ecs:Amazon ECS／商品説明の作成 | r=role:IAM ロール／アプリ専用 | p=bedrock:推論プロファイル／App=catalog | m=bedrock:Amazon Bedrock／基盤モデル | c=cur:AWS Data Exports／CUR 2.0
 q=lambda:AWS Lambda／社内の質問 | t=role:IAM ロール／部門のセッションタグ | k=bedrock:推論プロファイル／App=ask | . | b=budgets:AI 予算／Bedrock の上限
 . | . | . | . | u=users:AI の担当者
 [acct 通販アカウント] a [acct 社内共有アカウント] q [acct AI 共通アカウント] r p m t k [acct 管理アカウント] c b
 a>r 1; r>p; q>t 2; t>k; p>m 3; k>m; m>c 4; m>b 5; b>u''', steps=['商品説明のアプリは、専用のロールを引き受け、App=catalog タグのプロファイルを指定します。', '社内の質問アプリは、ロールを引き受けるときに、利用者の部門をセッションタグで渡します。', 'どちらも同じ基盤モデルを呼び出します。トークン数は、プロファイルごとに記録されます。', 'CUR 2.0 の明細に、プロファイルのタグと、呼び出し元のロール・部門が記録されます。', 'AI 予算が、数分の遅れでコストを集計し、しきい値に達すると担当者にメールを送ります。'], d='''し セッションタグを渡すには、ロールの信頼ポリシーで `sts:TagSession` も許可します。
し CUR 2.0 のエクスポートは、「呼び出し元の ID」を含める設定で新しく作ります。以前からあるエクスポートの明細には、追加されません。
し AI 予算は、2026 年 11 月に追加された AWS Budgets の機能です。アカウント単位なら、上限に達した後の Bedrock の利用を拒否できます。
ほ 通常の Cost Explorer・CUR 2.0・AWS Budgets のデータは、24〜48 時間遅れます。月の集計と、社内の請求に使います。
試 「1 回の呼び出しごとに、入力と応答の内容も調べる」→ コストの明細ではなく、モデル呼び出しのログ記録です。'''),
 code=dict(title='利用者の部門を、|セッションタグ|で Bedrock の明細に記録する', sec='Python ・ AWS STS', cap='社内の質問アプリが、部門ごとの一時認証情報で Bedrock を呼び出すコード', lang='python', src='''def client_for(department: str, app: str):
    creds = sts.assume_role(
        RoleArn=BEDROCK_ROLE,
        RoleSessionName=f"{app}-{department}"[:64],
        Tags=[{"Key": "department", "Value": department},
              {"Key": "app", "Value": app}],
        DurationSeconds=3600)["Credentials"]
    return boto3.client(
        "bedrock-runtime",
        aws_access_key_id=creds["AccessKeyId"],
        aws_secret_access_key=creds["SecretAccessKey"],
        aws_session_token=creds["SessionToken"])


# CUR 2.0 では、次の列に記録される
#   line_item_iam_principal          呼び出したロール
#   tags の iamPrincipal/department  部門''', marks=[(5, 'department', '部門の値をセッションタグにします。キーは、コスト配分タグとして有効にします。'), (7, '3600', '認証情報の有効期間は 1 時間です。部門ごとにキャッシュし、再利用します。'), (16, 'iam_principal', '呼び出したロールとセッション名が、明細の行ごとに記録されます。')], d='''し ロールのセッション名は 64 文字までなので、`[:64]` で切り取っています。
し リクエストのたびに `AssumeRole` を実行すると、応答が遅くなり、STS のスロットリングも起きます。有効期間中は、同じクライアントを使います。
ほ 部門ごとに専用のロールがあれば、ロールに付けたタグで分けられます。セッションタグは不要です。
注 セッションタグに、社員の氏名やメールアドレスを入れません。CUR 2.0 を読み取れる全員に表示されます。'''),
 table=dict(title='Bedrock のコストを調べる機能を、|集計の単位|で選ぶ', cols=['集計の単位', '使う機能', '確認する場所'], rows=[('アプリ・機能', 'アプリケーション推論プロファイルのタグ', 'Cost Explorer・CUR 2.0'), ('部門・ロール', 'IAM プリンシパルとセッションタグ', 'Cost Explorer・CUR 2.0'), ('1 分ごとのトークン数', 'InputTokenCount などのメトリクス', 'Amazon CloudWatch'), ('数分前までの金額', 'AI Cost Dashboard', '請求とコスト管理のコンソール'), ('1 回の呼び出し', 'モデル呼び出しのログ記録', 'CloudWatch Logs・S3')], hi=0, d='''し CUR 2.0 では、入力・出力・キャッシュの読み取り・キャッシュの書き込みが、別の行になります。4 つの行を合計しないと、請求の金額より小さくなります。
し モデル呼び出しのログ記録は、既定で無効です。リクエストの `requestMetadata` に、用途の名前を付けて記録できます。
ほ AWS Budgets は、コスト配分タグの値で絞り込めます。`App` タグごとに予算を作ると、アプリの所有者に通知できます。
試 「トークン数の急な増加を検出する」→ CloudWatch 異常検出か、AI 予算です。CUR 2.0 では、翌日以降になります。'''),
 quiz=[('8 つのアプリが、1 つの AWS アカウントから、Bedrock の同じモデルをオンデマンドで呼び出している。アプリごとのコストを、Cost Explorer とコスト配分タグで集計したい。どうするか。', [('アプリごとに、タグを付けたアプリケーション推論プロファイルを作って指定する', '推論のコストに、プロファイルのタグが付きます。'), ('基盤モデルに、アプリの名前のタグを付ける', '基盤モデルは AWS が管理するリソースで、タグを付けられません。'), ('モデル呼び出しのログ記録を有効にし、リクエストにアプリの名前を付ける', 'ログには残りますが、Cost Explorer のコスト配分タグにはなりません。'), ('システム定義の推論プロファイル（jp. など）を、全アプリで指定する', 'AWS が定義したプロファイルです。タグを付けられないので、アプリごとに分かれません。')], 'Bedrock のアプリごとのコストは、アプリケーション推論プロファイルのタグで分けます。'), ('社内の質問アプリが、1 つの IAM ロールで Bedrock を呼び出している。利用者の部門は 5 つある。長期の認証情報を使わずに、部門ごとのコストを、請求の金額と一致する明細で出したい。どうするか。', [('部門のセッションタグを付けてロールを引き受け、CUR 2.0 に呼び出し元の ID を含める', '1 つのロールのままで、部門ごとの明細が記録されます。'), ('IAM ロールに Department タグを付け、コスト配分タグとして有効にする', '全部門が同じロールを使うので、タグの値は 1 つになります。'), ('アプリのログでリクエストの回数を数え、回数の割合で配分する', 'リクエストごとにトークン数が違うため、請求の金額と一致しません。'), ('部門ごとに IAM ユーザーを作り、アクセスキーをアプリに保存する', 'コストは分かれますが、アクセスキーは長期の認証情報なので、条件に合いません。')], '1 つのロールを共有するアプリでは、セッションタグで部門を記録します。')]),

dict(skill='3.3.5',
 t='|AWS Budgets と異常検出|で、コストの増加を通知する',
 wrong='翌月の請求書で増加に気付く',
 right='予算と異常検出で担当者に通知する',
 need='予算を超える見込みのときと、普段と違う増加があるときに、担当者へ通知したい',
 cmp='''
 g=ec2:検証用の GPU | r-=tag:翌月の請求書 & x+=ci-warn:AWS Cost Anomaly Detection | u=users:健康相談のチーム
 . | b+=budgets:月の予算 | .
 - g>r; r>u bad 380 万円
 + g>x; g>b; x>u 翌日; b>u''',
 prob='検証用の GPU の EC2 インスタンスを停止し忘れ、翌月の請求書で気付いたときには、コストが 380 万円になっていた',
 key='「決めた金額と比較する」→ AWS Budgets。「しきい値を決めずに、普段と違う増加を検出する」→ Cost Anomaly Detection',
 kw=('予算を超えたら、開発用の EC2 を自動で停止したい', 'AWS Budgets の予算アクション', 'EC2・RDS の停止と、IAM ポリシー・SCP の適用'),
 d='''場 すべてのコストに、所有者が付きました。残る課題は、増加に気付くまでの時間です。
場 健康相談のチームが、開発アカウントで GPU の EC2 インスタンスを起動し、停止を忘れました。25 日間、誰も気付きません。
し AWS Budgets は、実績（Actual）と予測（Forecasted）のそれぞれに、しきい値を設定できます。
し Cost Anomaly Detection は、1 日に約 3 回、過去の使い方と比較します。検出まで、最大 24 時間かかります。
ほ CloudWatch の `EstimatedCharges` は、当月の概算の累計です。月末までの予測や、普段との比較はできません。
試 「購入した Savings Plans が、十分に使われているかを監視する」→ AWS Budgets の、Savings Plans の利用率の予算です。
注 どちらも、リアルタイムの通知ではありません。停止を忘れやすい開発環境は、毎晩の自動停止と組み合わせます。''',
 fig=dict(title='|予算・異常検出・自動停止|で、コストの増加を抑える', g='''
 y=budgets:予算アクション／上限で停止 | . | b=budgets:AWS Budgets／健康相談の予算 | . | .
 g=ec2:Amazon EC2／検証用の GPU | . | . | n=sns:Amazon SNS／コストの通知 | u=users:健康相談のチーム
 m=ssm:Systems Manager Automation／EC2 を停止 | e=eventbridge:EventBridge Scheduler／毎晩 20 時 | x=ci-warn:AWS Cost Anomaly Detection／急な増加を検出 | . | .
 [acct 開発アカウント] y g m e [acct 管理アカウント] b n x
 g>b 1; g>x 2; b>n; x>n; n>u 3; y>g 4; e>m 5; m>g''', steps=['AWS Budgets は、月のコストが予算の 80% に達したときと、月末の予測が 100% を超えたときに通知します。', 'Cost Anomaly Detection は、事業ごとの過去の使い方と比較し、金額のしきい値がなくても増加を検出します。', '通知は SNS からチームに届きます。異常の通知には、原因の候補のサービスとアカウントも含まれます。', '開発アカウントの予算アクションは、月のコストが上限に達すると、検証用の EC2 を停止します。', 'EventBridge Scheduler が毎晩 Automation を開始し、Environment=dev タグの EC2 を停止します。'], d='''し SNS トピックのアクセスポリシーで、`budgets.amazonaws.com` と `costalerts.amazonaws.com` からの発行を許可します。
し 予算アクションで停止する EC2 は、インスタンス ID で 100 個まで指定します。後から作成したインスタンスは、対象に入りません。
ほ 新しい起動も止めるには、`ec2:RunInstances` を拒否する IAM ポリシーか SCP を適用する予算アクションを追加します。
試 「本番のアカウントが予算を超えた」→ 自動では停止しません。通知か、承認の後に実行する予算アクション（`MANUAL`）にします。
注 予算アクションが使う IAM ロールは、予算と同じアカウントに作ります。'''),
 code=dict(title='健康相談の|急なコストの増加|を検出し、SNS で通知する', sec='YAML ・ CloudFormation', cap='健康相談の事業で、影響額が 35 ドル以上の異常を、すぐに SNS へ通知するテンプレート', lang='yaml', src='''HealthCostMonitor:
  Type: AWS::CE::AnomalyMonitor
  Properties:
    MonitorName: health-cost
    MonitorType: CUSTOM
    MonitorSpecification: |
      { "CostCategories": { "Key": "Business",
                            "Values": ["health"] } }
HealthCostAlert:
  Type: AWS::CE::AnomalySubscription
  Properties:
    SubscriptionName: health-cost-alert
    Frequency: IMMEDIATE
    MonitorArnList: [ !Ref HealthCostMonitor ]
    Subscribers: [ { Type: SNS, Address: !Ref CostTopic } ]
    ThresholdExpression: |
      { "Dimensions": {
          "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE",
          "MatchOptions": ["GREATER_THAN_OR_EQUAL"],
          "Values": ["35"] } }''', marks=[(7, 'CostCategories', 'ケース 4 で作った分類の、健康相談の値だけを監視します。'), (13, 'IMMEDIATE', '検出するとすぐに SNS へ送信します。DAILY と WEEKLY は、メールで送信します。'), (20, '35', '影響額の米ドルです。小さすぎると、通知が増えて確認されなくなります。')], d='''し すべての事業を監視するなら、AWS マネージドのモニターを使います。コストカテゴリに新しい値が増えても、自動で監視します。
し しきい値には、金額のほか、割合の `ANOMALY_TOTAL_IMPACT_PERCENTAGE` も指定できます。`And` と `Or` で組み合わせられます。
ほ このしきい値は、通知する条件です。異常かどうかの判定は、過去の使い方から学習したモデルが行います。
注 セールのような計画した増加も、検出されることがあります。「異常ではない」と評価すると、その後の検出に反映されます。'''),
 table=dict(title='コストの通知の方法を、|検出する状況|で選ぶ', cols=['検出する状況', 'サービス', '実行できること'], rows=[('決めた金額に達した', 'AWS Budgets（実績）', '通知・予算アクション'), ('月末に予算を超える見込み', 'AWS Budgets（予測）', '通知・予算アクション'), ('普段と違う増加', 'AWS Cost Anomaly Detection', '通知・原因の候補の表示'), ('Savings Plans の利用率の低下', 'AWS Budgets（利用率の予算）', '通知'), ('Bedrock の急な増加', 'AWS Budgets（AI 予算）', '数分で通知・利用の拒否')], hi=2, d='''し 予測には、過去の使用量のデータが必要です。使い始めたばかりのアカウントでは、予測を使う通知は送信されません。
し 予算は、アカウント・サービス・タグ・コストカテゴリで絞り込めます。
ほ AWS Compute Optimizer は、使われていない EC2 インスタンスを見つけます。コストの増加は通知しません。
試 「80% で通知し、100% で起動を拒否する」→ 1 つの予算に、通知のしきい値と、予算アクションのしきい値を設定します。
注 通知だけの予算は無料です。予算アクション付きの予算は、2 つまで無料です。'''),
 quiz=[('50 アカウントのコストは、季節によって大きく変わる。金額のしきい値をアカウントごとに決めずに、普段と違う増加を、原因のサービスとともに、発生から 1 日ほどで知りたい。どうするか。', [('Cost Anomaly Detection のモニターを作り、SNS で担当者に通知する', '過去の使い方と比較して増加を検出し、原因の候補のサービスも示します。'), ('AWS Budgets で、アカウントごとに月の予算と予測の通知を設定する', 'アカウントごとに金額を決める必要があり、季節の変化にも合いません。'), ('CloudWatch の EstimatedCharges に、静的なしきい値のアラームを設定する', '金額のしきい値が必要です。普段と違う増加かどうかは判定しません。'), ('Compute Optimizer で、使われていないリソースを一覧にする', 'リソースのサイズの推奨事項です。コストの増加は通知しません。')], '金額を決めるなら AWS Budgets、決めずに増加を検出するなら Cost Anomaly Detection です。'), ('研修用のアカウントで、月のコストが 5 万円を超えたら、新しい EC2 インスタンスの起動を自動で拒否したい。コードは書かない。どうするか。', [('予算アクションで、ec2:RunInstances を拒否する IAM ポリシーを適用する', 'しきい値に達すると、自動でポリシーを適用し、新しい起動を拒否します。'), ('予算アクションで、動いている EC2 インスタンスを停止する', '動いているインスタンスは止まりますが、新しい起動は拒否できません。'), ('Service Quotas で、EC2 の vCPU の上限を引き下げる', '同時に使える量の上限です。月のコストには連動しません。'), ('Cost Anomaly Detection のアラートを、SNS で管理者に送る', '通知だけの機能です。起動を拒否する操作は、別に作る必要があります。')], '予算を超えたときの自動の対応は、AWS Budgets の予算アクションで設定します。')])]
SERVICES = [('costexplorer', 'AWS Cost Explorer', 'コストの傾向と予測を、アカウントやタグごとに表示する'),
 ('cur', 'AWS Data Exports（CUR 2.0）', 'リソースごとのコストの明細を、S3 に出力する'),
 ('costexplorer', 'AWS Cost Categories', 'コストを事業に分類し、共通のコストを配分する'),
 ('orgs', 'タグポリシー・SCP', 'タグの表記をそろえ、タグのない作成を拒否する'),
 ('config', 'AWS Config', '必須タグのない既存のリソースを検出する'),
 ('budgets', 'AWS Budgets', '予算の超過と予測を通知し、EC2 の停止も実行する'),
 ('ci-warn', 'AWS Cost Anomaly Detection', '普段と違うコストの増加を検出する'),
 ('ci-doc', 'AWS Billing Conductor', '独自の単価で、グループ会社の計算書を作る')]
SOURCES = ['https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html|コスト配分タグ',
 'https://docs.aws.amazon.com/organizations/latest/userguide/enforce-required-tag-keys-iac.html|タグポリシー：IaC での必須タグの検証',
 'https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html|AWS Data Exports の概要',
 'https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/splitcharge-cost-categories.html|AWS Cost Categories：分割請求ルール',
 'https://docs.aws.amazon.com/billingconductor/latest/userguide/what-is-billingconductor.html|AWS Billing Conductor の概要',
 'https://docs.aws.amazon.com/cur/latest/userguide/enabling-split-cost-allocation-data.html|分割コスト配分データの有効化',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/cost-mgmt-iam-principal-tracking.html|Bedrock：IAM プリンシパルごとのコスト',
 'https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html|AWS Budgets：予算アクション',
 'https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html|AWS Cost Anomaly Detection']
