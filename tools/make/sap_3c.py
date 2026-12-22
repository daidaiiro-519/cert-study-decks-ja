# -*- coding: utf-8 -*-
"""SAP-C03 分野3 その3（タスク 3.3：費用の配分と見える化）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-3c', task='3.3', title='費用の配分と監視', part_title='分野3 その3', task_ja='費用の見える化・配分・監視を設計する',
 hero=('だれの費用かを、', '毎日分かるようにする'), hero_sub='コスト配分タグ・タグポリシー・AWS Data Exports（CUR 2.0）・Cost Categories・分割コスト配分・AWS Budgets・Cost Anomaly Detection',
 intro='費用は下がり始めましたが、社長の「どの事業がいくら使ったのか」という質問に、すぐには答えられません。タグのないリソースが 4 割あり、共通の基盤の費用は分けられていません。このデッキでは、分ける、集める、知らせる、の 3 つを扱います。',
 how_title='費用の管理は、|分ける・集める・知らせる|の 3 段階',
 how=[('1. 分ける', 'blue', 'orgs:アカウント|事業ごと -> ci-list:タグ|環境と担当', ['大きな単位は、アカウントで分けます。', '細かい単位は、必須のタグで分けます。', 'タグのない作成は、組織の規則で止めます。']),
      ('2. 集める', 'purple', 'cur:明細|リソースごと -> costexplorer:分析|部門ごと', ['明細は、CUR 2.0 で S3 に出力します。', '共通の費用は、決めた割合で配ります。', 'EKS と生成 AI は、使った量で分けます。']),
      ('3. 知らせる', 'green', 'budgets:予算|超える前に -> ci-warn:異常の検出|ふだんと違うとき', ['予算は、実績と予測の両方で通知します。', '急な増加は、異常の検出で見つけます。', '開発の環境だけは、自動で止めます。'])],
 how_note='費用の見える化の問題では、「見るだけ（ショーバック）」か「実際に請求する（チャージバック）」か、「画面で分析」か「明細の行ごと」か、「決めた額」か「ふだんとの違い」かを読み分けます。',
 goal='1 円ごとに、持ち主が決まる', back='7 の間違いを直した構成',
 zones=[('分ける', 'blue', 1, ['①orgs:アカウントとタグ|事業・環境・担当', '②orgs:タグポリシー|ない作成を止める']),
        ('集める', 'purple', 1, ['③cur:CUR 2.0|明細を S3 へ', '④costexplorer:Cost Categories|共通の費用を配る', '⑤eks:分割コスト配分|Pod ごと', '⑥bedrock:生成 AI|部門と人ごと']),
        ('知らせる', 'green', 1, ['⑦budgets:予算と異常検出|超える前に気付く', 'quick:月次の報告|部門へ公開'])],
 links=['a>c', 'b>d', 'd>g', 'e>h'],
 goal_note='みなと商店グループの費用の管理の完成図です。左から、分ける、集める、知らせるです。番号は、このあとのケースの番号と同じです。',
 closing=('持ち主を決め、', '超える前に知らせる'),
 rules=[('大きくはアカウント、細かくはタグ', 'タグの付かない費用も、アカウントで分けられる'), ('必須のタグは、作るときに強制する', '後から付けても、過去の費用は分けられないことが多い'), ('予算と異常検出を両方使う', '決めた額と、ふだんとの違いは、別の問題を見つける')],
 next='次は「分野3 その4・保管とデータベースの費用」（タスク 3.4）',
 terms={'コスト配分タグ': '請求の明細に表示するために、管理アカウントで有効にしたタグ', 'CUR 2.0': 'AWS の費用と使用量の最も細かい明細。AWS Data Exports で S3 に出力する', 'ショーバック': '部門が使った費用を示すこと。実際の請求はしない', 'チャージバック': '部門が使った費用を、社内で実際に請求すること', 'Cost Categories': 'アカウントやタグの条件で、費用を自社の分類にまとめる機能', '分割コスト配分データ': 'ECS のタスクや EKS の Pod ごとに、EC2 の費用を分けた明細', '償却コスト': '前払いや約束の費用を、使った期間に分けて表した費用', '異常検出': 'ふだんの費用の動きを学び、違いが大きいときに知らせる機能'})
CASES = [
dict(skill='3.3.1', wrong='各チームが自由にタグを付ける', right='アカウントと必須タグで分ける',
 need='事業・システム・環境ごとの費用を、組織の全体で同じ軸で見たい',
 L=[('users', '12 のチーム', ''), ('ci-list', 'タグ', 'Env・env・環境'), ('costexplorer', '費用の分析', '')], Lc=['同じ意味のタグが 3 種類', '4 割が「タグなし」'],
 R=[('orgs', '事業のアカウント', ''), ('ci-list', '① 必須タグ 4 つ', '値も決める'), ('costexplorer', '費用の分析', '')], Rc=['95% に持ち主が付く', '付けられない費用も分かる'],
 prob='「通販の本番の費用は？」に答えるため、担当者が表計算で 3 日かけて、名前から推測していた',
 key='「費用を部門ごとに」→ アカウントの分割 ＋ コスト配分タグの有効化（管理アカウントで行う）',
 kw=('タグが Cost Explorer に表示されない', 'コスト配分タグを有効化', '有効にした後の費用が対象（12 か月の再処理も可）'),
 story='通信の費用も下がりました。次の会議で、社長が「通販と健康相談、どちらの費用が増えたのか」と聞きました。タグは付いていますが、書き方がチームごとに違い、同じ意味のものをまとめられませんでした。',
 fig=dict(title='|大きくはアカウント|、細かくはタグ',
  groups=[('sf', '管理アカウント', 3, 0, 4, 2)],
  nodes=dict(a=('orgs', '通販のアカウント', '事業', 0, 0), b=('orgs', '健康相談', '事業', 0, 2), t=('ci-list', '必須のタグ', '4 つだけ', 1, 1), r=('ec2', 'リソース', '', 2, 0), n=('ci-warn', 'タグが付かない', '転送・サポート', 2, 2), c=('ci-check', 'タグの有効化', '最大 24 時間', 3, 0), e=('costexplorer', 'Cost Explorer', '', 4, 0), m=('costexplorer', 'アカウント別', '', 3, 2)),
  edges=[('a', 'r', 1, ''), ('t', 'r', 2, ''), ('r', 'c', 3, ''), ('c', 'e', None, ''), ('b', 'n', None, ''), ('n', 'm', 4, '')],
  steps=['事業と環境は、アカウントで分けます。タグがなくても、必ず分かれます。', 'その中を、システム・担当・費用の部門・環境の 4 つのタグで分けます。値の一覧も決めます。', '管理アカウントで、コスト配分タグとして有効にします。有効にしないと、請求には出ません。', 'データ転送などタグの付かない費用は、アカウントの単位で分けます。']),
 code=dict(title='|コスト配分タグ|を有効にする', sec='AWS Billing and Cost Management ・ AWS CLI', cap='管理アカウントで、4 つのタグを有効にし、過去の分も作り直すもの', lang='bash',
  src='''aws ce update-cost-allocation-tags-status \\
  --cost-allocation-tags-status \\
    TagKey=CostCenter,Status=Active \\
    TagKey=System,Status=Active \\
    TagKey=Environment,Status=Active \\
    TagKey=Owner,Status=Active

# 過去にタグが付いていた分を、さかのぼって反映する
aws ce start-cost-allocation-tag-backfill \\
  --backfill-from 2026-01-01T00:00:00Z

# タグごとの費用を、月の単位で見る
aws ce get-cost-and-usage --granularity MONTHLY \\
  --time-period Start=2026-11-01,End=2026-12-01 \\
  --metrics AmortizedCost \\
  --group-by Type=TAG,Key=System''', marks=[(3, 'CostCenter', 'メンバーのアカウントでは、有効にできません。'), (9, 'backfill', '最大 12 か月さかのぼれます。リソースに、当時タグが付いていた場合だけです。'), (15, 'AmortizedCost', '約束の費用を、使った期間に分けて表します。月の比較に向きます。')]),
 table=dict(title='必須のタグは、|使い道|があるものだけ', cols=['タグ', '値の例', '使い道'], rows=[('CostCenter', '1010・1020', '部門への配分・請求'), ('System', 'shop・soudan', 'システムごとの費用'), ('Environment', 'prod・stg・dev', '夜間の停止・予算の対象'), ('Owner', 'team-shop', '通知の宛先'), ('（自動）aws:createdBy', '作った人', '持ち主が不明なものの調査')], hi=0),
 quiz=[('組織の全アカウントのリソースに CostCenter のタグを付けたが、管理アカウントの Cost Explorer で、このタグを選べない。どうするか。',
  [('管理アカウントの請求の画面で、CostCenter をコスト配分タグとして有効にする', '有効にすると、24 時間以内に分析で使えるようになります。'), ('メンバーの各アカウントで、コスト配分タグを有効にする', '組織では、管理アカウントで有効にします。'), ('タグの名前を、aws:CostCenter に変える', 'aws: で始まる名前は、利用者は付けられません。'), ('CloudWatch のメトリクスに、タグを送る', '請求の分析とは関係ありません。')]),
  ('事業ごとの費用を分けたい。データ転送・サポート・一部の API の料金など、タグを付けられない費用も、できるだけ正しく分ける必要がある。どうするか。',
  [('事業ごとに AWS アカウントを分け、アカウントの中はタグで分ける', 'タグの付かない費用も、アカウントの単位で必ず分かれます。'), ('1 つのアカウントで、タグの種類を 20 に増やす', 'タグを付けられない費用は、分かれないままです。'), ('リソースの名前に、事業の名前を入れる', '付け忘れがあり、名前のない費用は分けられません。'), ('事業ごとに、VPC を分ける', '通信は分けやすくなりますが、請求は VPC の単位になりません。')])]),

dict(skill='3.3.3', wrong='タグを付けるよう依頼する', right='作るときに強制する',
 need='必須のタグがないリソースと、決めていない値を、作る前に止めたい',
 L=[('ci-doc', '依頼の文書', '年 2 回'), ('users', '開発者', '忘れる'), ('ci-warn', 'タグなし 40%', '')], Lc=['後から持ち主を探す', '過去の費用は分けられない'],
 R=[('orgs', '② タグポリシー', '値と必須'), ('cfn', 'IaC の検証', '作る前に失敗'), ('config', '残りを検出', '')], Rc=['新しいものは 100%', '古いものも減っていく'],
 prob='タグの依頼を年 2 回送っても、新しいリソースの 4 割にタグがなく、費用の持ち主を探し続けている',
 key='「値をそろえる」→ タグポリシー。「ないと作れない」→ SCP。「既にあるものを見つける」→ AWS Config',
 kw=('必須のタグがない作成を拒否', 'SCP ＋ aws:RequestTag の Null 条件', 'タグポリシーだけでは、タグなしの作成は止まらない'),
 story='必須のタグを 4 つに決めました。ところが、次の月も、新しいリソースの 4 割にタグがありません。開発者は悪気なく忘れます。値の書き間違いも続いています。お願いではなく、しくみで守る必要があります。',
 fig=dict(title='|作る前・作るとき・作った後|で守る',
  groups=[('sf', '管理アカウント', 0, 0, 1, 2), ('acct2', '各アカウント', 2, 0, 4, 2)],
  nodes=dict(tp=('orgs', 'タグポリシー', '値の一覧・必須', 0, 0), scp=('orgs', 'SCP', 'タグなしを拒否', 0, 1), cp=('config', '適合パック', 'required-tags', 0, 2), cfn=('cfn', 'CloudFormation', '検証で失敗', 2, 0), api=('users', '画面・CLI', '', 2, 1), old=('ec2', '既にあるもの', '', 2, 2), ok=('ec2', '新しいリソース', 'タグつき', 4, 0), fix=('ssm', '自動で補う', 'アカウントの値', 4, 2)),
  edges=[('tp', 'cfn', 1, ''), ('cfn', 'ok', None, ''), ('scp', 'api', 2, ''), ('api', 'ok', 3, ''), ('cp', 'old', 4, ''), ('old', 'fix', 5, '')],
  steps=['CloudFormation と Terraform は、必須のタグがないと、作る前の検証で止まります。', '画面や CLI からの作成は、SCP が拒否します。', 'タグを付けて作り直すと、成功します。', '既にあるものは、AWS Config のルールで見つけます。', 'アカウントから決まる値は、自動で補います。']),
 code=dict(title='タグがない|作成を拒否|する', sec='AWS Organizations ・ SCP', cap='CostCenter のない EC2・ボリューム・RDS の作成を止めるもの', lang='json',
  src='''{ "Version": "2012-10-17", "Statement": [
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
] }''', marks=[(6, 'instance/*', '作成のときにタグを付けられるリソースだけを指定します。AMI やサブネットを入れると、起動できなくなります。'), (10, 'Null', 'タグが要求に入っていないとき、true になります。'), (13, 'DeleteTags', '後からタグを外すことも防ぎます。')]),
 table=dict(title='タグを守る方法は、|働く時点|で選ぶ', cols=['方法', '働く時点', 'できること'], rows=[('タグポリシー', '作成・変更', '大文字小文字と値をそろえる。対応するサービスで強制'), ('タグポリシーの必須タグ', 'IaC の検証', 'CloudFormation・Terraform で、ない作成を止める'), ('SCP', '作成', 'API の要求にタグがなければ拒否'), ('CloudFormation のスタックのタグ', '作成', 'スタックの中のリソースに自動で付ける'), ('AWS Config の required-tags', '作成の後', '見つけて、自動で直す')], hi=2),
 quiz=[('全アカウントで、CostCenter のタグがない EC2 の起動を、画面・CLI・IaC のどこからでも拒否したい。どうするか。',
  [('SCP で、aws:RequestTag/CostCenter が Null のときの ec2:RunInstances を拒否する', '要求にタグがなければ、どの方法でも拒否されます。'), ('タグポリシーで、CostCenter の値の一覧だけを決める', '付いたタグの値は確かめますが、タグなしの起動は止まりません。'), ('AWS Config の required-tags ルールを使う', '起動した後に見つけるもので、止められません。'), ('Cost Explorer で、タグなしを毎週確認する', '費用が発生した後の確認です。')]),
  ('CostCenter を必須にする SCP を付けたところ、Auto Scaling グループが新しい EC2 を起動できなくなった。どう直すか。',
  [('起動テンプレートの TagSpecifications で、インスタンスとボリュームの両方にタグを付ける', 'Auto Scaling の起動の要求にも、タグが入るようになります。'), ('SCP を外し、手作業でタグを付ける', '強制ができなくなります。'), ('Auto Scaling グループの最大の台数を増やす', '拒否の原因は、台数ではありません。'), ('AMI にタグを付ける', 'AMI のタグは、起動するインスタンスに自動では付きません。')])]),

dict(skill='3.3.2', wrong='請求書の PDF で分析する', right='明細を S3 に出して調べる',
 need='1 時間ごと・リソースごとの費用と、割引の配分を、自由な条件で調べたい',
 L=[('ci-doc', '請求書の PDF', '月 1 回'), ('users', '担当者', '手で転記'), ('ci-list', '表計算', '')], Lc=['サービスごとの合計だけ', '月末まで分からない'],
 R=[('cur', '③ CUR 2.0', '毎日・S3 へ'), ('athena', 'Athena', 'SQL で分析'), ('quick', '部門の画面', '')], Rc=['リソースごとに分かる', '前の日の増加に気付く'],
 prob='S3 の費用が 2 倍になったが、請求書にはサービスの合計しかなく、原因のバケットが分からなかった',
 key='「最も細かい明細・リソース ID・SQL」→ CUR 2.0 ＋ Athena。「すぐに画面で」→ Cost Explorer',
 kw=('リソースごとの費用を、SQL で分析', 'AWS Data Exports（CUR 2.0）＋ Athena', '簡単な傾向は Cost Explorer'),
 story='タグは、新しいリソースのすべてに付くようになりました。次の月、S3 の費用が急に 2 倍になりました。Cost Explorer で見ると、通販の本番と分かりましたが、どのバケットの、何の操作が増えたのかまでは分かりません。',
 fig=dict(title='明細を、|分析用のアカウント|に集める',
  groups=[('sf', '管理アカウント', 0, 0, 0, 2), ('acct', '費用分析アカウント', 1, 0, 4, 2)],
  nodes=dict(d=('cur', 'Data Exports', 'CUR 2.0', 0, 1), s=('s3', '明細', 'Parquet', 1, 1), g=('gluecatalog', 'データカタログ', '', 2, 1), a=('athena', 'Athena', 'SQL', 3, 1), q=('quick', '費用の画面', '部門ごと', 4, 0), o=('ci-search', '原因の調査', 'バケットと操作', 4, 1), h=('ci-list', '余りの一覧', '最適化の候補', 4, 2), r=('s3', '7 年の保存', '', 1, 2)),
  edges=[('d', 's', 1, ''), ('s', 'g', None, ''), ('g', 'a', 2, ''), ('a', 'q', 3, ''), ('a', 'o', 4, ''), ('a', 'h', None, ''), ('s', 'r', None, '')],
  steps=['管理アカウントから、専用のアカウントの S3 に、明細を毎日出力します。管理アカウントに人を入れずに済みます。', 'Athena で、SQL の条件を自由に書いて調べます。', '部門ごとの画面を作り、各チームに公開します。', '増えたバケットと操作（一覧の取得など）まで、分かります。']),
 code=dict(title='|増えた原因の操作|を、SQL で見つける', sec='Amazon Athena ・ CUR 2.0', cap='S3 の費用を、バケットと操作の種類ごとに並べるもの', lang='sql',
  src='''SELECT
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
LIMIT 20;''', marks=[(3, 'operation', 'PutObject・ListBucket など、操作の種類です。'), (4, 'resource_tags', '有効にしたコスト配分タグが、この列に入ります。'), (7, 'billing_period', '月で区切ると、読むデータと料金が減ります。')]),
 table=dict(title='費用を見る道具は、|細かさと目的|で選ぶ', cols=['目的', '選ぶもの'], rows=[('傾向・予測・タグごとの比較', 'AWS Cost Explorer'), ('リソースと時間ごとの明細', 'CUR 2.0 ＋ Athena'), ('複数のクラウドを、同じ形式で比べる', 'FOCUS 形式のエクスポート'), ('節約できる候補と金額', 'Cost Optimization Hub'), ('決まった利用者に画面で見せる', 'Quick（クラウド インテリジェンス ダッシュボード）')], hi=1),
 quiz=[('財務の部門が、全アカウントのリソースごとの 1 時間単位の費用を、社内のデータベースの売上と合わせて分析したい。どうするか。',
  [('AWS Data Exports で CUR 2.0 を Parquet で S3 に出力し、Athena で結合する', '最も細かい明細を、SQL で自由に分析できます。'), ('Cost Explorer の画面を、毎日写す', '社内のデータとの結合や、細かい条件ができません。'), ('AWS Budgets の報告のメールを使う', '予算との比較で、リソースごとの明細はありません。'), ('CloudWatch の EstimatedCharges を使う', 'サービスごとの概算だけです。')]),
  ('部門ごとの月の費用を比べたところ、1 月だけ、ある部門の費用が 10 倍に見えた。1 月に 1 年分の Savings Plans を前払いで買っていた。どう表すと正しく比べられるか。',
  [('償却コスト（Amortized）で表示する', '前払いの費用が 12 か月に分けられ、使った部門に配られます。'), ('非ブレンドコスト（Unblended）で表示する', '支払った日の額で表すため、1 月だけ大きくなります。'), ('1 月のデータを除く', '実際の利用の費用まで消えます。'), ('Savings Plans の購入を、毎月に分けて記録し直す', '請求の記録は、利用者が書き換えられません。')])]),

dict(skill='3.3.4', wrong='共通の費用を基盤チームに', right='決めた割合で配る',
 need='ネットワーク・監視・サポートの費用を、使った部門に、説明できる形で配りたい',
 L=[('tgw', '共通の基盤', '月 800 万円'), ('users', '基盤チーム', '赤字に見える'), ('orgs', '各事業', '')], Lc=['使い過ぎても気付かない', '事業の本当の費用が不明'],
 R=[('tgw', '共通の基盤', ''), ('costexplorer', '④ Cost Categories', '割合で分割'), ('orgs', '各事業', '')], Rc=['全費用に事業が付く', '計算の方法を公開'],
 prob='共通の基盤の月 800 万円が基盤チームの費用になり、事業の部門は、使い過ぎに気付けなかった',
 key='「独自の分類でまとめ、共通の費用を配る」→ AWS Cost Categories の分割請求ルール',
 kw=('共通の費用を、部門に割合で配る', 'Cost Categories の分割請求ルール', '社内への実際の請求は Billing Conductor'),
 story='明細を調べ、S3 の増加の原因も直せました。月次の会議で、基盤チームの費用だけが目立ちます。Transit Gateway・セキュリティ・サポートの費用は、全事業が使っていますが、基盤のアカウントに付いているためです。',
 fig=dict(title='分類のルールで、|全費用に事業|を付ける',
  groups=[('sf', '管理アカウント', 1, 0, 3, 2)],
  nodes=dict(a=('orgs', '通販のアカウント', '', 0, 0), b=('orgs', '基盤のアカウント', '共通の費用', 0, 1), t=('ci-list', 'タグのある費用', '', 0, 2), r=('costexplorer', '分類のルール', '上から順に判定', 1, 1), s=('ci-branch', '分割のルール', '3 つの方法', 2, 1), p=('ci-doc', '社内の価格表', 'Billing Conductor', 2, 2), x=('ci-list', '事業ごとの費用', '', 3, 1), sh=('quick', '見せる', 'ショーバック', 4, 0), ch=('ci-doc', '請求する', 'チャージバック', 4, 2)),
  edges=[('a', 'r', None, ''), ('b', 'r', 1, ''), ('t', 'r', None, ''), ('r', 's', 2, ''), ('s', 'x', 3, ''), ('x', 'sh', 4, ''), ('x', 'ch', 5, '')],
  steps=['アカウント・タグ・サービスの条件で、費用を事業に分類します。', '共通の費用は、各事業の費用の割合、決めた割合、または均等で配ります。', '全部の費用に、事業が付きます。分類できないものも「未分類」として見えます。', '最初の半年は、見せるだけにして、数字の誤りを直します。', '社内の単価で請求するときは、AWS Billing Conductor で別の計算書を作ります。']),
 code=dict(title='共通の費用を、|利用の割合|で配る', sec='AWS Cost Categories ・ CloudFormation', cap='アカウントで事業に分け、基盤の費用を比例で配るもの', lang='yaml',
  src='''Jigyo:
  Type: AWS::CE::CostCategory
  Properties:
    Name: Jigyo
    RuleVersion: CostCategoryExpression.v1
    DefaultValue: mibunrui
    Rules: |
      [ { "Value": "tsuhan", "Rule": { "Dimensions": {
            "Key": "LINKED_ACCOUNT", "Values": ["111122223333"] } } },
        { "Value": "soudan", "Rule": { "Tags": {
            "Key": "System", "Values": ["soudan"] } } },
        { "Value": "kiban", "Rule": { "Dimensions": {
            "Key": "LINKED_ACCOUNT", "Values": ["444455556666"] } } } ]
    SplitChargeRules: |
      [ { "Source": "kiban", "Method": "PROPORTIONAL",
          "Targets": ["tsuhan", "soudan"] } ]''', marks=[(6, 'mibunrui', 'どのルールにも合わない費用です。毎月、減らしていきます。'), (15, 'PROPORTIONAL', '各事業の費用に比例して配ります。FIXED（決めた割合）と EVEN（均等）もあります。')]),
 table=dict(title='共通の費用の配り方は、|納得できる基準|で選ぶ', cols=['配り方', '向く費用', '注意'], rows=[('使った量', 'データ転送・EKS・生成 AI', '量を測るしくみが必要'), ('費用に比例', 'サポート・セキュリティ', '節約した事業も下がる'), ('決めた割合', '本社の接続・長い契約', '年に 1 回見直す'), ('均等', '少額のもの', '小さな事業の負担が大きい')], hi=1),
 quiz=[('10 の事業があり、共通のセキュリティとサポートの費用を、各事業の AWS の費用に比例して配った結果を、Cost Explorer で毎月見たい。運用を最小にするには、どうするか。',
  [('Cost Categories で事業の分類を作り、分割請求ルールを PROPORTIONAL にする', '分類と分割が自動で計算され、過去の分も含めて画面で見られます。'), ('CUR を表計算に取り込み、毎月手で計算する', '計算はできますが、手作業が続きます。'), ('共通の費用を、全リソースのタグで分ける', 'サポートの費用などには、タグを付けられません。'), ('事業ごとに、別の組織を作る', '割引の共有や、統制のまとまりを失います。')]),
  ('グループの IT 会社が、AWS の費用に 5% の管理料を加え、独自の単価で、グループの各社に請求書を出したい。どうするか。',
  [('AWS Billing Conductor で請求グループと料金ルールを作り、社ごとの計算書を出す', '独自の単価の計算書を、各社のアカウントに見せられます。'), ('Cost Categories の DefaultValue を 5% にする', '分類の名前の設定で、金額は変えられません。'), ('AWS Budgets の予算を 5% 増やす', '通知の基準が変わるだけです。'), ('AWS サポートに、請求額の変更を依頼する', 'AWS からの請求は変わらず、社内の請求には使えません。')])]),

dict(skill='3.3.4', wrong='クラスターの費用を等分する', right='Pod ごとに配分する',
 need='共有の EKS を使う 9 チームに、実際に使った分だけの費用を示したい',
 L=[('eks', '共有の EKS', '月 600 万円'), ('users', '9 チーム', '等分'), ('ci-warn', '不満', '')], Lc=['使わないチームも同じ', '減らす理由がない'],
 R=[('eks', '共有の EKS', ''), ('cur', '⑤ 分割コスト配分', '名前空間ごと'), ('users', '9 チーム', '使った分')], Rc=['要求した CPU とメモリで計算', '余りの量も分かる'],
 prob='9 チームで等分しているため、GPU を使う 1 チームの費用を、ほかの 8 チームが払っている',
 key='「共有の ECS・EKS の費用を、タスクや Pod ごとに」→ 分割コスト配分データ（CUR 2.0）',
 kw=('EKS の費用を、名前空間やラベルで分ける', '分割コスト配分データ', 'CUR で有効にする'),
 story='事業ごとの費用は、分かるようになりました。次は、9 チームが使う共有の EKS です。EC2 のタグでは、1 台の中の Pod を分けられません。等分の計算に、費用の小さいチームから不満が出ています。',
 fig=dict(title='EC2 の費用を、|Pod の要求量|で分ける',
  groups=[('vpc', '共有の EKS クラスター', 0, 0, 1, 2)],
  nodes=dict(p1=('ci-cube', '通販の Pod', '4 vCPU', 0, 0), p2=('ci-cube', '分析の Pod', 'GPU', 0, 1), u=('ci-warn', '余り', '使われない分', 0, 2), n=('ec2', 'ノード', 'EC2 の費用', 1, 1), l=('ci-list', 'ラベル', 'CostCenter', 1, 0), s=('cur', '分割コスト配分', '1 時間ごと', 2, 1), a=('athena', 'Athena', '', 3, 1), t1=('users', '通販チーム', '使った分', 4, 0), t2=('users', '分析チーム', '使った分', 4, 1), b=('users', '基盤チーム', '余りを減らす', 4, 2)),
  edges=[('p1', 'l', None, ''), ('p2', 'n', 1, ''), ('n', 's', 2, ''), ('s', 'a', None, ''), ('a', 't1', 3, ''), ('a', 't2', None, ''), ('a', 'b', 4, '')],
  steps=['Pod の要求した量と実際に使った量の、大きいほうを数えます。', '1 時間ごとに、EC2 の費用を Pod に分けます。GPU にも対応します。', '名前空間とラベルで、チームごとにまとめます。', 'どの Pod も使わない余りは、基盤チームが減らします。']),
 code=dict(title='名前空間ごとに、|使った分と余り|を出す', sec='Amazon Athena ・ CUR 2.0', cap='EKS の名前空間ごとの費用と、使われなかった分を計算するもの', lang='sql',
  src='''SELECT
  resource_tags['aws_eks_namespace'] AS namespace,
  SUM(split_line_item_split_cost)    AS used_cost,
  SUM(split_line_item_unused_cost)   AS unused_cost
FROM cur2
WHERE billing_period = '2026-11'
  AND resource_tags['aws_eks_cluster_name'] = 'shared-prod'
  AND split_line_item_split_cost IS NOT NULL
GROUP BY 1
ORDER BY used_cost DESC;''', marks=[(2, 'namespace', 'EKS が自動で付ける、費用の配分用の値です。'), (3, 'split_cost', 'Pod が使った分の費用です。'), (4, 'unused_cost', 'ノードの余りを、使った割合で分けた値です。')]),
 table=dict(title='共有のリソースは、|分けられる単位|を確かめる', cols=['共有のもの', '分ける方法'], rows=[('EKS の Pod', '分割コスト配分データ（名前空間・ラベル）'), ('ECS のタスク', '分割コスト配分データ（サービス・タグ）'), ('Aurora のクラスター', 'チームごとにクラスターを分けるか、使用量で計算'), ('S3 のバケット', 'バケットを分けるか、接頭辞ごとの Storage Lens'), ('Transit Gateway', '接続ごとの処理の量')], hi=0),
 quiz=[('20 チームが 1 つの EKS クラスターを共有している。チームごとに名前空間がある。追加の製品を入れずに、CPU・メモリ・GPU の使用に応じた費用を、請求の明細で分けたい。どうするか。',
  [('分割コスト配分データを有効にし、CUR 2.0 の名前空間ごとの費用を集計する', 'EC2 の費用が Pod ごとに分けられ、請求の明細と一致します。'), ('EC2 のノードに、チームのタグを付ける', '1 台のノードで複数のチームの Pod が動くため、分けられません。'), ('チームごとに、EKS クラスターを 20 作る', '分けられますが、クラスターの費用と運用が 20 倍になります。'), ('CloudWatch の CPU の平均で等分する', 'メモリや GPU が入らず、請求の額とも合いません。')]),
  ('分割コスト配分の結果、分析チームは「CPU の利用率は 10% なのに、費用が高い」と言う。Pod の requests は 16 vCPU だった。正しい説明はどれか。',
  [('要求した量と使った量の大きいほうで計算するため、requests を実際に合わせて下げる', '要求した分は、ほかの Pod が使えないため、費用に入ります。'), ('計算の誤りなので、分析チームの費用を 10% にする', '要求した分のノードの費用が、だれにも配られなくなります。'), ('limits を 32 vCPU に上げる', '要求の量は変わらず、費用は下がりません。'), ('Pod の数を増やす', '要求の合計が増え、費用も増えます。')])]),

dict(skill='3.3.4', wrong='生成 AI の費用を 1 つにまとめる', right='呼んだ人とアプリで分ける',
 need='Bedrock の費用を、アプリ・部門・利用者ごとに分け、請求の額と合わせたい',
 L=[('users', '12 のアプリ', '共通のロール'), ('bedrock', 'Amazon Bedrock', ''), ('ci-doc', '請求', '1 行だけ')], Lc=['増えた原因が分からない', '自作の集計は額が合わない'],
 R=[('role', 'アプリごとのロール', 'タグつき'), ('bedrock', '⑥ プロファイル', 'アプリごと'), ('cur', '明細', '呼んだ人つき')], Rc=['部門と人ごとに分かる', '請求の額と一致する'],
 prob='Bedrock の費用が 1 か月で 3 倍になったが、共通のロールを使うため、どのアプリか分からなかった',
 key='「アプリごと」→ アプリケーション推論プロファイルのタグ。「呼んだ人ごと」→ IAM プリンシパルの配分',
 kw=('Bedrock の費用を、アプリごとに分ける', 'アプリケーション推論プロファイル ＋ タグ', '人ごとは CUR 2.0 の呼び出し元の情報'),
 story='EKS の費用は、Pod ごとに分かれました。最後に残った大きな 1 行が、Bedrock です。オンデマンドの推論には、EC2 のようなリソースがなく、タグの付け先がありません。先月は 3 倍に増えましたが、原因のアプリを探すのに 1 週間かかりました。',
 fig=dict(title='|アプリと人|の 2 つの軸で分ける',
  groups=[('acct', 'AI アカウント', 1, 0, 3, 2)],
  nodes=dict(a=('ecs', '通販のアプリ', '専用のロール', 0, 0), g=('apigw', '共通の入口', 'セッションタグ', 0, 1), d=('users', '開発者', '本人のロール', 0, 2), p=('bedrock', 'アプリのプロファイル', 'App=shop', 1, 0), m=('bedrock', 'モデル', '', 2, 1), w=('cloudwatch', 'トークンの数', '分ごと', 3, 0), c=('cur', 'CUR 2.0', '呼び出し元つき', 3, 1), b=('budgets', '予算の通知', 'アプリごと', 4, 0), r=('costexplorer', '部門の費用', '', 4, 1)),
  edges=[('a', 'p', 1, ''), ('p', 'm', None, ''), ('g', 'm', 2, ''), ('d', 'm', 3, ''), ('m', 'c', 4, ''), ('c', 'r', None, ''), ('m', 'w', 5, ''), ('w', 'b', None, '')],
  steps=['アプリは、タグを付けた推論プロファイルを指定して呼びます。', '共通の入口は、ロールを引き受けるときに、部門のタグを付けます。', '開発者は、本人のロールで呼びます。', '請求の明細に、呼んだロールとタグが入ります。請求の額と一致します。', '明細は翌日になるため、急な増加はトークンの数で見つけます。']),
 code=dict(title='呼び出しに、|部門のタグ|を渡す', sec='AWS STS・Amazon Bedrock ・ Python', cap='共通の入口が、部門ごとの一時的な権限でモデルを呼ぶもの', lang='python',
  src='''def client_for(department: str, app: str):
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


# CUR 2.0 では、次の列に入る
#   line_item_iam_principal          呼んだロール
#   tags の iamPrincipal/department  部門''', marks=[(5, 'department', '管理アカウントで、コスト配分タグとして有効にします。'), (7, '3600', '1 時間は使い回し、呼ぶたびに引き受けないようにします。'), (16, 'iam_principal', 'エクスポートの設定で、呼び出し元の情報を含めます。')]),
 table=dict(title='生成 AI の費用は、|見たい単位|で方法を選ぶ', cols=['見たい単位', '方法'], rows=[('アプリ・機能', 'アプリケーション推論プロファイルにタグ'), ('部門・利用者・ロール', 'IAM プリンシパルによる配分（CUR 2.0）'), ('1 分ごとのトークンの数', 'CloudWatch の InputTokenCount など'), ('1 回の会話', 'モデル呼び出しのログの metadata'), ('エージェントの道具ごと', 'AgentCore Observability のトレース')], hi=0),
 quiz=[('Bedrock の同じモデルを 8 つのアプリが使う。アプリごとの費用を、Cost Explorer とコスト配分タグで見たい。どうするか。',
  [('アプリごとに、タグを付けたアプリケーション推論プロファイルを作り、それを指定して呼ぶ', '推論の費用がプロファイルのタグに付き、画面で分けられます。'), ('基盤モデルに、アプリのタグを付ける', '基盤モデルは AWS のリソースで、タグを付けられません。'), ('プロンプトの先頭に、アプリの名前を書く', '請求には反映されません。'), ('8 つのリージョンに、アプリを分ける', '遅れと運用が増え、データの場所の条件にも影響します。')]),
  ('社内の AI の入口が、1 つの IAM ロールで全社員の要求を Bedrock に送っている。部門ごとの費用を、請求の額と合わせて出したい。どうするか。',
  [('ロールを引き受けるときに部門のセッションタグを付け、CUR 2.0 に呼び出し元の情報を含める', '1 つの入口のままで、部門ごとに費用が分かれます。'), ('入口のログの要求の数で、費用を等分する', 'トークンの数やモデルの違いが入らず、額が合いません。'), ('社員ごとに、IAM ユーザーとキーを作る', '長期のキーが増え、管理が難しくなります。'), ('入口をなくし、全員に同じキーを配る', '分けられず、安全性も下がります。')])]),

dict(skill='3.3.5', wrong='月末の請求で気付く', right='予算と異常検出で知らせる',
 need='予算を超える前と、ふだんと違う増え方をしたときの両方で、担当者に知らせたい',
 L=[('users', '開発者', 'GPU を消し忘れ'), ('ci-doc', '翌月の請求', ''), ('ci-warn', '380 万円', '')], Lc=['25 日間、気付かない', '合計の中に隠れる'],
 R=[('budgets', '⑦ 予算', '予測で通知'), ('ci-warn', '異常検出', 'ふだんとの差'), ('users', '持ち主に通知', '翌日')], Rc=['2 日目に止められた', '開発の環境は自動で止める'],
 prob='検証用の GPU を消し忘れ、月末の請求で初めて気付いたときには、380 万円になっていた',
 key='「決めた額」→ AWS Budgets。「ふだんと違う増え方」→ Cost Anomaly Detection。「自動で止める」→ 予算アクション',
 kw=('基準の額を決めずに、急な増加を見つける', 'AWS Cost Anomaly Detection', '決めた額なら AWS Budgets'),
 story='どの費用にも、持ち主が付きました。残る問題は、時期です。健康相談のチームが、検証のために GPU の EC2 を起動し、消し忘れました。会社の全体の費用から見ると小さな増加で、だれも気付きませんでした。',
 fig=dict(title='|額・違い・自動の停止|を組み合わせる',
  groups=[('sf', '管理アカウント', 0, 0, 2, 2), ('acct2', '各アカウント', 3, 0, 4, 2)],
  nodes=dict(c=('costexplorer', '費用のデータ', '1 日に数回', 0, 1), b=('budgets', '予算', '80%・予測 100%', 1, 0), a=('ci-warn', '異常検出', '事業ごと', 1, 1), s=('sns', '通知', '', 2, 1), ac=('role', '予算アクション', '開発だけ', 2, 0), o=('users', '持ち主', 'Owner のタグ', 3, 1), st=('ec2', '開発の EC2', '停止', 4, 0), sch=('eventbridge', '夜間の停止', '開発の環境', 1, 2), dv=('ec2', '開発の環境', '夜は停止', 4, 2)),
  edges=[('c', 'b', 1, ''), ('c', 'a', 2, ''), ('a', 's', None, ''), ('s', 'o', 3, ''), ('b', 'ac', None, ''), ('ac', 'st', 4, ''), ('sch', 'dv', 5, '')],
  steps=['予算は、実績の 80% と、月末の予測が 100% を超えたときに知らせます。', '異常検出は、事業やサービスごとに、ふだんの動きとの違いを見つけます。金額の基準を決める必要はありません。', '持ち主に、原因と思われるサービスとアカウントを知らせます。', '開発の環境だけは、予算を超えたら EC2 を止め、新しい作成も止めます。本番には使いません。', '開発の環境は、毎晩自動で止めます。']),
 code=dict(title='|ふだんとの違い|を、事業ごとに見つける', sec='AWS Cost Anomaly Detection ・ CloudFormation', cap='影響が 5,000 円分を超える異常を、すぐに通知するもの', lang='yaml',
  src='''JigyoMonitor:
  Type: AWS::CE::AnomalyMonitor
  Properties:
    MonitorName: by-jigyo
    MonitorType: CUSTOM
    MonitorSpecification: |
      { "CostCategories": { "Key": "Jigyo",
                            "Values": ["soudan"] } }
SoudanAlert:
  Type: AWS::CE::AnomalySubscription
  Properties:
    SubscriptionName: soudan-anomaly
    Frequency: IMMEDIATE
    MonitorArnList: [ !Ref JigyoMonitor ]
    Subscribers: [ { Type: SNS, Address: !Ref CostTopic } ]
    ThresholdExpression: |
      { "Dimensions": {
          "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE",
          "MatchOptions": ["GREATER_THAN_OR_EQUAL"],
          "Values": ["35"] } }''', marks=[(7, 'CostCategories', '前のケースの分類で、事業ごとに見ます。'), (13, 'IMMEDIATE', '見つけたらすぐに SNS へ送ります。DAILY と WEEKLY はメールです。'), (20, '35', '米ドルです。小さすぎると、通知が増えて見なくなります。')]),
 table=dict(title='費用の通知は、|気付きたいこと|で選ぶ', cols=['気付きたいこと', '選ぶもの'], rows=[('決めた額に近づいた', 'AWS Budgets（実績）'), ('このままだと月末に超える', 'AWS Budgets（予測）'), ('ふだんと違う増え方', 'Cost Anomaly Detection'), ('約束した分を使い切れていない', 'Savings Plans の利用率の予算'), ('数分の単位で増えている', 'CloudWatch の使用量の指標（トークン数など）')], hi=2),
 quiz=[('50 アカウントの費用は、季節で大きく変わる。金額の基準を決めずに、ふだんと違う増加を、原因のサービスとともに翌日までに知りたい。どうするか。',
  [('Cost Anomaly Detection のモニターを作り、担当者に通知する', '過去の動きから季節の変化も学び、原因の候補も示します。'), ('全アカウントに、同じ 100 万円の予算を作る', 'アカウントごとの差や季節の変化に合いません。'), ('CloudWatch の CPU のアラームを付ける', 'CPU が低い消し忘れや、ほかのサービスの費用は分かりません。'), ('毎月の請求書を確認する', '気付くのが 1 か月後になります。')]),
  ('研修用のアカウントで、月の費用が 5 万円を超えたら、新しい EC2 の起動を自動で止めたい。どうするか。',
  [('AWS Budgets の予算アクションで、起動を拒否する IAM ポリシーか SCP を付ける', '基準を超えたときに、自動か承認の後で適用できます。'), ('Cost Anomaly Detection で、起動を止める', '通知の機能で、止めることはできません。'), ('Cost Explorer の予測を、毎日見る', '人が見るまで止まりません。'), ('Savings Plans を 5 万円分買う', '割引の約束で、利用の上限にはなりません。')])]),
]
SERVICES = [('costexplorer', 'AWS Cost Explorer', '費用の傾向と予測を画面で見る'), ('cur', 'AWS Data Exports（CUR 2.0）', '最も細かい明細を S3 に出力する'), ('costexplorer', 'AWS Cost Categories', '自社の分類にまとめ、共通の費用を配る'), ('orgs', 'タグポリシー・SCP', 'タグの値をそろえ、ない作成を止める'), ('config', 'AWS Config', 'タグのないリソースを見つける'), ('budgets', 'AWS Budgets', '決めた額との比較と、自動の対応'), ('ci-warn', 'AWS Cost Anomaly Detection', 'ふだんと違う増加を見つける'), ('ci-doc', 'AWS Billing Conductor', '独自の単価で、社内の計算書を作る')]
SOURCES = [D + x for x in ('awsaccountbilling/latest/aboutv2/cost-alloc-tags.html|コスト配分タグ', 'awsaccountbilling/latest/aboutv2/manage-cost-categories.html|AWS Cost Categories', 'cur/latest/userguide/what-is-data-exports.html|AWS Data Exports の概要', 'cur/latest/userguide/split-cost-allocation-data.html|分割コスト配分データ', 'organizations/latest/userguide/orgs_manage_policies_tag-policies.html|タグポリシー', 'organizations/latest/userguide/enforce-required-tag-keys-iac.html|IaC での必須タグの強制', 'cost-management/latest/userguide/budgets-managing-costs.html|AWS Budgets', 'cost-management/latest/userguide/manage-ad.html|AWS Cost Anomaly Detection', 'bedrock/latest/userguide/cost-management.html|Bedrock：使用量と費用の追跡', 'billingconductor/latest/userguide/what-is-billingconductor.html|AWS Billing Conductor の概要')]
