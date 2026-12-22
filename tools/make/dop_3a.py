# -*- coding: utf-8 -*-
"""DOP-C02 分野3 その1（タスク 3.1：回復力の要件を満たす高可用性）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-3a', task='3.1', title='高可用性', part_title='分野3 その1', task_ja='回復力とビジネスの要件を満たす、可用性の高いソリューションを実装する',
 hero=('1 つ止まっても、', '注文は止めない'), hero_sub='Elastic Load Balancing・Amazon EC2 Auto Scaling・Amazon Aurora・Amazon RDS・Amazon DynamoDB・Amazon Route 53・Amazon CloudFront',
 intro='作る・配る・そろえるしくみは、自動になりました。次は、壊れたときの備えです。みなと商店グループでは、昨年 11 回の停止があり、合計は 26 時間でした。このデッキでは、要件の決め方、単一障害点、マルチ AZ の台数、データベース、負荷分散、リージョンをまたぐデータと入口を扱います。',
 how_title='可用性は、|数字・AZ・リージョン|の順に決める',
 how=[('1. 数字を決める', 'blue', 'ci-doc:要件|止まる時間 -> resilience:評価|今との差', ['止まってよい時間を、業務ごとに決めます。', '失ってよいデータの量も決めます。', '今の構成で守れるかを計算します。']),
      ('2. AZ をまたぐ', 'purple', 'alb:負荷分散|3 AZ -> aurora:データ|自動で切替', ['1 つしかない物を、なくします。', 'AZ が 1 つ減っても足りる台数を置きます。', 'データベースは、自動で切り替えます。']),
      ('3. リージョンをまたぐ', 'green', 'dynamodb:複製|2 リージョン -> r53:切り替え|正常性', ['必要な業務だけを、対象にします。', 'データの複製の方法を、先に選びます。', '切り替えの手順を、単純にします。'])],
 how_note='多くの要件は、1 つのリージョンのマルチ AZ で満たせます。マルチリージョンは、費用と難しさが大きく増えるので、「リージョン全体の障害でも続ける」「遠くの利用者を速くする」と書かれているときに選びます。',
 goal='AZ が 1 つ止まっても、注文は続く', back='7 の間違いを直した構成',
 zones=[('入口', 'blue', 1, ['⑦r53:Route 53|正常な方へ', '⑦cloudfront:CloudFront|予備のオリジン', '⑤alb:ALB|3 つの AZ']),
        ('東京', 'purple', 1, ['③asg:アプリ|1 AZ 減っても足りる', '④aurora:Aurora|別の AZ へ切替', '②nat:NAT|単一障害点なし']),
        ('大阪', 'green', 1, ['⑦ecs:アプリ|小さく動かす', '⑥aurora:Global Database|遅れ 1 秒', '⑥dynamodb:グローバルテーブル|両方で書ける'])],
 links=['c>f', 'e>h', 'd>g'],
 goal_note='みなと商店グループの注文システムの完成図です。①の要件が、すべての選び方の元になります。番号は、このあとのケースの番号と同じです。',
 closing=('要件の数字が、', '構成を決める'),
 rules=[('止まる時間は、分で決める', '「止まらないこと」では、構成を選べない'), ('切り替えの後の量で、台数を決める', '残った AZ だけで、いつもの要求を受けられること'), ('障害のときに、新しく作る物を減らす', '前もって用意した物に、切り替えるだけにする')],
 next='次は「分野3 その2・拡張性」（タスク 3.2）',
 terms={'可用性': '使いたいときに使える時間の割合', '単一障害点': '1 つ止まるだけで、全体が止まる部品', 'SLA': 'サービスレベルアグリーメント。下回ったときの返金などを決めた約束', 'SLO': 'サービスレベル目標。自分たちで決めた品質の目標', 'RTO': '目標復旧時間。止まってから戻るまでの、許される時間', 'RPO': '目標復旧時点。失ってよいデータの、時間の長さ', '静的安定性': '障害のときに新しく作らなくても、動き続けられる性質', 'ゾーンシフト': '1 つの AZ から、要求を一時的に外す操作', 'フェイルオーバー': '止まったものから、予備に切り替えること', 'コントロールプレーン': 'リソースの作成や変更を受け持つ部分'})
CASES = [
dict(skill='3.1.K2 3.1.1', wrong='「止まらないこと」と書く', right='業務ごとに分で決める',
 need='業務の損失に見合う備えを選び、費用の理由を説明したい',
 L=[('users', '経営', '止めないで'), ('ci-warn', '全部 2 リージョン', ''), ('budgets', '費用 2.4 倍', '')], Lc=['社内の掲示板も同じ備え', '守れるかは不明'],
 R=[('ci-doc', '① 業務の一覧', '損失 / 時間'), ('ci-list', 'RTO・RPO', '分で'), ('resilience', '評価', '差を見る')], Rc=['3 段階に分ける', '費用は 1.3 倍'],
 prob='要件が「止まらないこと」だけなので、全システムを 2 リージョンにする案が出て、費用が 2.4 倍になった',
 key='「要件を技術に置き換える」→ 業務ごとの RTO・RPO・可用性の目標（月に何分）を先に決める',
 kw=('直列につながる部品の、全体の可用性', '掛け算する（部品が増えるほど下がる）', 'AWS の SLA は返金の約束で、停止しない保証ではない'),
 story='昨年の停止は 11 回、26 時間でした。経営の会議で「もう止めないで」と言われた担当者は、全部を 2 リージョンにする見積もりを出しました。費用は 2.4 倍です。「掲示板も必要ですか」と聞かれ、だれも答えられませんでした。',
 fig=dict(title='|業務の損失|から、備えを決める',
  groups=[('n', '業務の要件', 0, 0, 1, 2), ('n', '技術の要件', 2, 0, 4, 2)],
  nodes=dict(o=('ecs', '注文', '1 時間 4,200 万円', 0, 0), i=('ecs', '在庫', '1 時間 300 万円', 0, 1), b=('ci-chat', '掲示板', 'ほぼなし', 0, 2), r1=('ci-list', '月 4 分', 'RPO 1 秒', 1, 0), r2=('ci-list', '月 43 分', 'RPO 5 分', 1, 1), r3=('ci-list', '1 日', 'RPO 24 時間', 1, 2), c1=('aurora', '複数 AZ ＋ 大阪', '', 2, 0), c2=('rds', '複数 AZ', '', 2, 1), c3=('backup', 'バックアップ', '', 2, 2), h=('resilience', '評価', '要件との差', 3, 1), s=('cloudwatch', 'SLO', '毎日の実績', 4, 1), f=('fis', '試験', '本当に戻るか', 3, 2), m=('users', '合意', '四半期に見直す', 4, 0)),
  edges=[('o', 'r1', 1, ''), ('i', 'r2', None, ''), ('b', 'r3', None, ''), ('r1', 'c1', 2, ''), ('r2', 'c2', None, ''), ('r3', 'c3', None, ''), ('c2', 'h', 3, ''), ('h', 'f', None, ''), ('h', 's', 4, ''), ('s', 'm', 5, '')],
  steps=['1 時間止まったときの損失を、業務ごとに出します。', '止まってよい時間と、失ってよいデータを決め、構成を選びます。', '今の構成で守れるかを評価し、障害を起こして確かめます。', '目標と実績の差を、毎日見ます。', '数字を見て、備えを足すか減らすかを決めます。']),
 code=dict(title='全体の可用性を、|掛け算|で確かめる', sec='Python ・ 見積もりの計算', cap='直列の部品と、並べた部品を比べるもの（値は例）', lang='python',
  src='''MONTH = 30 * 24 * 60  # 分

def series(*parts):          # どれが止まっても、止まる
    total = 1.0
    for p in parts:
        total *= p
    return total

def parallel(p, n):          # 全部止まったときだけ、止まる
    return 1 - (1 - p) ** n

def down(a):
    return round(MONTH * (1 - a), 1)

one = series(0.9999, 0.995, 0.995)
two = series(0.9999, parallel(0.995, 2), 0.9995)

print("1 台ずつ  :", down(one), "分 / 月")   # 435.2
print("AZ をまたぐ:", down(two), "分 / 月")   # 27.0
print("目標 99.9% :", down(0.999), "分 / 月")  # 43.2''', marks=[(6, '*=', '直列の部品は、掛け算です。部品が増えるほど下がります。'), (10, '** n', '独立に壊れる物を並べると、同時に止まる割合は小さくなります。'), (20, '0.999', '「99.9%」は、月に約 43 分の停止です。')]),
 table=dict(title='可用性の目標を、|止まる時間|に直す', cols=['目標', '月に止まる時間', '構成の目安'], rows=[('99%', '約 7.2 時間', '1 つの AZ ＋ 自動の復旧'), ('99.9%', '約 43 分', '複数の AZ・自動の切り替え'), ('99.95%', '約 22 分', '3 つの AZ・安全なデプロイ'), ('99.99%', '約 4 分', '人の作業なしで戻る'), ('リージョンの障害でも続ける', '要件で決める', '2 つのリージョン')], hi=1),
 quiz=[('ALB・アプリ・データベースが直列につながる。それぞれの可用性は、99.99%・99.95%・99.95% である。全体で 99.95% を約束してよいか。',
  [('できない。掛け算すると約 99.89% で、どの部品より低くなる', '直列では、どれか 1 つが止まると、全体が止まります。'), ('できる。いちばん低い部品の値になる', '最小の値ではなく、掛け算した値です。'), ('できる。3 つの平均は 99.96% である', '平均ではありません。'), ('できる。AWS の SLA があるので、止まらない', 'SLA は、下回ったときの返金などの約束です。')]),
  ('注文は「停止は月 5 分まで、AZ の障害でも自動で続ける」、社内の報告は「翌日までに戻ればよい」という要件である。費用を抑えるには、どうするか。',
  [('注文は 3 つの AZ と自動の切り替え、報告は毎日のバックアップからの復元にする', '業務ごとの要件に合わせ、余分な備えを避けます。'), ('両方を、2 つのリージョンで常に動かす', '要件より大きな備えで、費用が増えます。'), ('両方を、バックアップからの復元にする', '注文は、月 5 分に収まりません。'), ('両方を、1 つの AZ の大きなサーバーに置く', 'AZ の障害で、両方が止まります。')])]),

dict(skill='3.1.2', wrong='サーバーの台数だけを見る', right='経路の全部を順にたどる',
 need='今の構成に残る「1 つ止まると全部止まる物」を、見つけて直したい',
 L=[('ec2', 'アプリ 6 台', '2 AZ'), ('nat', 'NAT 1 台', '1 AZ'), ('ci-warn', '決済が止まる', '')], Lc=['冗長にしたつもり', '出口は 1 つ'],
 R=[('ci-list', '② 経路の一覧', ''), ('nat', 'リージョナル NAT', ''), ('fis', '止めて試す', '')], Rc=['単一障害点 9 → 0', '四半期ごとに確認'],
 prob='アプリは 2 つの AZ に 6 台あったが、NAT が片方の AZ に 1 台だけで、その AZ の障害で決済が 48 分止まった',
 key='「単一障害点を見つける」→ 要求の入口から出口まで、すべての部品と依存先をたどる',
 kw=('NAT Gateway が 1 つの AZ にある', 'AZ ごとに置くか、リージョナル NAT Gateway', '固定の 1 台が要るなら、最小 1・最大 1 の Auto Scaling で自動の復旧'),
 story='注文の目標は、月 4 分に決まりました。担当者は「アプリは 6 台あるから大丈夫」と言います。でも昨年いちばん長い停止は、サーバーではなく、外への出口が原因でした。NAT が、片方の AZ に 1 台だけだったのです。',
 fig=dict(title='|入口から出口まで|、1 つずつ確かめる',
  groups=[('vpc', '注文の VPC', 1, 0, 3, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), a=('alb', 'ALB', '3 AZ', 1, 1), e=('asg', 'アプリ', '3 AZ に 9 台', 2, 1), d=('aurora', 'Aurora', '別の AZ に予備', 3, 0), c=('elasticache', 'キャッシュ', '複製あり', 2, 0), n=('nat', 'NAT', 'リージョナル', 3, 1), p=('ci-tool', '決済の会社', '2 社', 4, 1), b=('ec2', 'バッチ', '最小 1・最大 1', 1, 2), s=('secrets', 'シークレット', '手元に控え', 2, 2), x=('fis', 'AZ を止める試験', '', 3, 2), h=('resilience', '見つける', '', 4, 2)),
  edges=[('u', 'a', 1, ''), ('a', 'e', None, ''), ('e', 'c', None, ''), ('c', 'd', 2, ''), ('e', 'n', 3, ''), ('n', 'p', 4, ''), ('e', 's', None, ''), ('x', 'n', 5, 'dash'), ('h', 'x', None, 'dash')],
  steps=['入口は、3 つの AZ に広がる ALB です。', '状態を持つ部品は、別の AZ に予備を持ちます。', '出口も、AZ ごとに用意します。リージョナル NAT なら、AZ に合わせて広がります。', '外の会社も、1 社だけなら単一障害点です。', 'AZ を止める試験で、見落としがないかを確かめます。']),
 code=dict(title='|1 つの AZ だけ|の物を探す', sec='AWS CLI ・ 一覧の確認', cap='よくある 4 つの見落としを、順に調べるもの', lang='bash',
  src='''# 1. 1 つの AZ だけの RDS
aws rds describe-db-instances --output table --query \\
 'DBInstances[?!MultiAZ].[DBInstanceIdentifier,Engine]'

# 2. AZ ごとの NAT Gateway の数
aws ec2 describe-nat-gateways \\
  --filter Name=state,Values=available \\
  --query 'NatGateways[].[VpcId,AvailabilityMode,SubnetId]'

# 3. サブネットが 1 つだけの Auto Scaling グループ
aws autoscaling describe-auto-scaling-groups --output text \\
  --query 'AutoScalingGroups[?length(AvailabilityZones)==`1`]
    .AutoScalingGroupName'

# 4. 複製のないキャッシュ
aws elasticache describe-replication-groups --output text \\
  --query 'ReplicationGroups[?AutomaticFailover!=`enabled`]
    .ReplicationGroupId' ''', marks=[(3, '!MultiAZ', '予備のないデータベースです。Aurora は、クラスターで別に確かめます。'), (8, 'AvailabilityMode', 'zonal の NAT が 1 つだけなら、その AZ が弱点です。'), (12, '==`1`', '台数が多くても、AZ が 1 つなら同時に止まります。')]),
 table=dict(title='単一障害点の、|見落としと直し方|', cols=['部品', 'よくある形', '直し方'], rows=[('NAT Gateway', '1 つの AZ に 1 台', 'リージョナル、または AZ ごと'), ('RDS', '予備なし', 'マルチ AZ に変更'), ('1 台だけのサーバー', '手で復旧', '最小 1・最大 1 の Auto Scaling'), ('Direct Connect', '1 本・1 拠点', '2 拠点、または VPN を予備'), ('EC2 の中のファイル', 'EBS 1 つ', 'EFS・S3 に移す')], hi=0),
 quiz=[('EC2 の 1 台だけで動くライセンス認証のサーバーがある。同時に 2 台は動かせない。サーバーや AZ が壊れても、人の作業なしで戻したい。固定の IP が要る。どうするか。',
  [('最小 1・最大 1 の Auto Scaling グループを複数の AZ で作り、起動のときに Elastic IP を付ける', '壊れたら、別の AZ でも自動で 1 台を作り直します。'), ('CloudWatch のアラームで、担当者に知らせる', '人の作業が要ります。'), ('EC2 の自動復旧だけを設定する', '同じ AZ の中で戻すので、AZ の障害には効きません。'), ('大きなインスタンスに変える', '1 台が壊れると、同じように止まります。')]),
  ('2 つの AZ に EC2 がある。片方の AZ の障害のとき、残った AZ の EC2 は動いていたのに、外部の決済の API を呼べなくなった。原因はどれか。',
  [('両方のプライベートサブネットのルートが、障害のあった AZ の NAT Gateway を向いていた', 'ゾーン単位の NAT は、その AZ と一緒に止まります。'), ('セキュリティグループが、リージョンに 1 つしかない', 'セキュリティグループは、AZ の障害では止まりません。'), ('インターネットゲートウェイが、片方の AZ にあった', 'インターネットゲートウェイは、VPC 全体で冗長です。'), ('IAM のロールが、AZ と一緒に消えた', 'IAM のロールは、AZ に属しません。')], '10.0.1.0/24 -> nat-a    10.0.2.0/24 -> nat-a')]),

dict(skill='3.1.K1 3.1.5', wrong='障害のときに台数を増やす', right='1 AZ 減っても足りる数を置く',
 need='AZ が 1 つ止まった直後から、いつもの量の注文を受けられるようにしたい',
 L=[('asg', '2 AZ・6 台', 'ぎりぎり'), ('ci-warn', '残り 3 台', 'CPU 100%'), ('ec2', '起動待ち', '容量不足')], Lc=['皆が同時に起動する', '14 分間エラー'],
 R=[('asg', '③ 3 AZ・9 台', ''), ('ci-check', '残り 6 台', 'CPU 78%'), ('alb', '自動で外す', '')], Rc=['起動を待たない', '余分は 1.5 倍'],
 prob='2 つの AZ に必要な数ちょうどの 6 台を置いたため、片方が止まると残り 3 台の CPU が 100% になり、14 分止まった',
 key='「AZ の障害でも、性能を保つ」→ 静的安定性（障害の前に、余分を置く）。3 AZ なら 1.5 倍、2 AZ なら 2 倍',
 kw=('必要な数は 6 台。1 つの AZ が止まっても 6 台を保つ', '3 AZ に 3 台ずつ（9 台）', '2 AZ なら 6 台ずつ（12 台）'),
 story='NAT を直し、もう一度、AZ を止める試験をしました。今度は出口は動きましたが、残った 3 台の CPU が 100% になりました。自動スケーリングは新しい台を頼みますが、障害のときは、ほかの会社も同じ種類を頼みます。',
 fig=dict(title='|残る台数|から、置く数を決める',
  groups=[('sf', 'AZ a', 1, 0, 1, 2), ('sf', 'AZ c', 2, 0, 2, 2), ('bad', 'AZ d（障害）', 3, 0, 3, 2)],
  nodes=dict(l=('alb', 'ALB', '正常な AZ だけ', 0, 1), a1=('ec2', '3 台', 'CPU 52% → 78%', 1, 1), c1=('ec2', '3 台', 'CPU 52% → 78%', 2, 1), d1=('ec2', '3 台', '止まる', 3, 1), s=('dynamodb', 'セッション', '台の外に置く', 1, 2), g=('asg', 'Auto Scaling', 'AZ をならす', 2, 2), z=('arc', 'ゾーン自動シフト', '', 3, 2), k=('cloudwatch', '残りの余裕', '毎日確かめる', 4, 1), t=('spot', '種類を増やす', '容量の不足に備える', 2, 0), w=('ci-check', '練習', '毎週 30 分', 4, 2)),
  edges=[('l', 'a1', 1, ''), ('a1', 'c1', None, ''), ('c1', 'd1', 2, 'bad'), ('a1', 's', 3, ''), ('g', 'c1', None, ''), ('t', 'c1', None, ''), ('z', 'd1', 4, ''), ('z', 'w', 5, '')],
  steps=['3 つの AZ に、同じ数を置きます。ふだんの CPU は、残りで足りる値にします。', '1 つの AZ が止まっても、残りの 6 台で受けられます。', 'セッションは、サーバーの外に置きます。どの台でも続けられます。', 'AZ の不調が見つかると、AWS が要求を自動で外します。', '毎週の練習で、残りの AZ で足りることを確かめます。']),
 code=dict(title='|AZ の障害の前|に、余分を置く', sec='AWS CloudFormation ・ Auto Scaling', cap='必要な 6 台を、1 つの AZ が減っても保つもの', lang='yaml',
  src='''OrderAsg:
  Type: AWS::AutoScaling::AutoScalingGroup
  Properties:
    MinSize: "9"
    MaxSize: "30"
    VPCZoneIdentifier: [ !Ref SubA, !Ref SubC, !Ref SubD ]
    HealthCheckType: ELB
    HealthCheckGracePeriod: 90
    AvailabilityZoneDistribution:
      CapacityDistributionStrategy: balanced-only
    AvailabilityZoneImpairmentPolicy:
      ZonalShiftEnabled: true
      ImpairedZoneHealthCheckBehavior: IgnoreUnhealthy
    MixedInstancesPolicy:
      LaunchTemplate:
        LaunchTemplateSpecification:
          { LaunchTemplateId: !Ref Lt, Version: !Ref Ver }
        Overrides:
          - InstanceType: m8g.large
          - InstanceType: m7g.large
          - InstanceType: c8g.xlarge''', marks=[(4, '9', '6 台 × 3 ÷ 2 です。1 つの AZ が減っても、6 台残ります。'), (7, 'ELB', '標準は EC2 の状態だけです。アプリの不調でも、入れ替えます。'), (12, 'ZonalShift', '要求を外した AZ に、新しい台を作りません。')]),
 table=dict(title='必要な 6 台を保つ、|置く台数|', cols=['AZ の数', '1 つの AZ に置く数', '全部の台数'], rows=[('1', '6', '6（AZ の障害で 0 台）'), ('2', '6', '12（2 倍）'), ('3', '3', '9（1.5 倍）'), ('4', '2', '8（1.33 倍）')], hi=2),
 quiz=[('ピークのとき、アプリに EC2 が 12 台要る。1 つの AZ が止まっても、新しい起動を待たずに 12 台を保ちたい。費用がいちばん小さいのはどれか。',
  [('3 つの AZ に、6 台ずつ', '1 つ減っても 12 台です。全部で 18 台です。'), ('2 つの AZ に、12 台ずつ', '12 台残りますが、全部で 24 台です。'), ('3 つの AZ に、4 台ずつ', '1 つ減ると 8 台で、足りません。'), ('2 つの AZ に、6 台ずつ', '1 つ減ると 6 台で、起動を待つことになります。')]),
  ('Auto Scaling グループの EC2 で、アプリのプロセスだけが止まった。ALB はその台を異常と判定したが、台は入れ替わらず、残りの台に負荷が集まる。何を直すか。',
  [('Auto Scaling グループのヘルスチェックの種類を、ELB も使うようにする', '標準の EC2 のチェックは、OS が動いていれば正常と判断します。'), ('ALB のヘルスチェックを、なくす', '壊れた台に、要求が流れます。'), ('最大の台数を増やす', '壊れた台は残ったままです。'), ('クールダウンを長くする', '入れ替えの判断には、関係しません。')], 'HealthCheckType: EC2')]),

dict(skill='3.1.K3', wrong='複製があれば切り替わると考える', right='自動の切り替えまで作る',
 need='データベースの障害で、データを失わず、1 分以内に書き込みを再開したい',
 L=[('rds', '主', '停止'), ('rds', '読み取り用の複製', '手で昇格'), ('ci-warn', '37 分', '')], Lc=['非同期で 40 件を失う', '接続先を手で変更'],
 R=[('aurora', '④ 書き込み', ''), ('aurora', '別の AZ の予備', '自動で昇格'), ('rdsproxy', 'RDS Proxy', '接続を保つ')], Rc=['25 秒で再開', '失うデータなし'],
 prob='主の障害のとき、読み取り用の複製を手で昇格し、接続先を書き換えるまで 37 分かかり、注文 40 件を失った',
 key='「同じリージョンで、データを失わず自動で切り替え」→ マルチ AZ（同期）。リードレプリカは読み取りの分散',
 kw=('可用性のためか、読み取りの性能のためか', '可用性ならマルチ AZ、性能ならリードレプリカ', 'Aurora のレプリカは、両方を兼ねる'),
 story='アプリの台数は足りました。次に壊れたのは、在庫のデータベースです。読み取り用の複製があったので安心していましたが、複製は自動では主になりません。担当者が昇格させ、アプリの接続先を変えるまでに 37 分かかりました。',
 fig=dict(title='|同期の予備|と、接続の入口を用意する',
  groups=[('sf', 'AZ a', 2, 0, 2, 2), ('sf', 'AZ c', 3, 0, 3, 2), ('sf', 'AZ d', 4, 0, 4, 2)],
  nodes=dict(a=('ecs', 'アプリ', '再接続する', 0, 1), p=('rdsproxy', 'RDS Proxy', '接続をためて待つ', 1, 1), w=('aurora', '書き込み', '', 2, 1), r=('aurora', '予備', '昇格の順番 0', 3, 1), r2=('aurora', '読み取り', '順番 1', 4, 1), s1=('ebs', '保存', '2 つの写し', 2, 2), s2=('ebs', '保存', '2 つの写し', 3, 2), s3=('ebs', '保存', '2 つの写し', 4, 2), e=('ci-key', '接続の名前', '変わらない', 1, 0), m=('cloudwatch', '切り替えの記録', '', 3, 0)),
  edges=[('a', 'p', 1, ''), ('p', 'w', 2, ''), ('w', 's1', None, ''), ('s1', 's2', 3, ''), ('s2', 's3', None, ''), ('w', 'r', 4, ''), ('r', 'r2', None, ''), ('e', 'p', None, ''), ('r', 'm', None, '')],
  steps=['アプリは、1 つの接続の名前だけを使います。', 'RDS Proxy が接続をまとめ、切り替えの間は待たせます。', 'データは、3 つの AZ に 6 つの写しで保存されます。', '書き込みの役が止まると、順番の若い予備が、自動で昇格します。']),
 code=dict(title='|昇格の順番と入口|を決める', sec='AWS CloudFormation ・ Amazon Aurora', cap='別の AZ に予備を置き、プロキシから接続するもの', lang='yaml',
  src='''Writer:
  Type: AWS::RDS::DBInstance
  Properties:
    { DBClusterIdentifier: !Ref Db, Engine: aurora-postgresql,
      DBInstanceClass: db.r8g.xlarge, PromotionTier: 0 }
Standby:
  Type: AWS::RDS::DBInstance
  Properties:
    { DBClusterIdentifier: !Ref Db, Engine: aurora-postgresql,
      DBInstanceClass: db.r8g.xlarge, PromotionTier: 0 }
Proxy:
  Type: AWS::RDS::DBProxy
  Properties:
    DBProxyName: stock
    EngineFamily: POSTGRESQL
    RoleArn: !GetAtt ProxyRole.Arn
    RequireTLS: true
    VpcSubnetIds: [ !Ref SubA, !Ref SubC, !Ref SubD ]
    Auth:
      - { AuthScheme: SECRETS, IAMAuth: REQUIRED,
          SecretArn: !Ref DbSecret }''', marks=[(10, 'PromotionTier', '数字の小さい物から昇格します。書き込みの役と同じ大きさにします。'), (12, 'DBProxy', '切り替えのときも、アプリの接続を切らずに待たせます。'), (18, 'SubA', 'プロキシも、3 つの AZ に置きます。')]),
 table=dict(title='データベースの予備を、|切り替え方|で比べる', cols=['構成', '複製', '切り替え'], rows=[('RDS マルチ AZ（インスタンス）', '同期・読めない予備', '自動・60〜120 秒'), ('RDS マルチ AZ（クラスター）', '半同期・読める予備 2 つ', '自動・35 秒未満が目安'), ('Aurora ＋ レプリカ', '共有の保存', '自動・30 秒未満が目安'), ('RDS リードレプリカ', '非同期', '手で昇格'), ('ElastiCache（自動の切り替え）', '非同期', '自動。少し失うことがある')], hi=2),
 quiz=[('RDS for PostgreSQL の単一の AZ の構成を使う。AZ の障害で、データを失わず自動で切り替わり、予備でも読み取りを行いたい。どうするか。',
  [('マルチ AZ の DB クラスターにし、読み取りはリーダーエンドポイントに向ける', '2 つの読める予備を持ち、自動で切り替わります。'), ('同じリージョンに、リードレプリカを作る', '非同期で、昇格は手で行います。'), ('マルチ AZ の DB インスタンスにする', '自動で切り替わりますが、予備は読めません。'), ('毎時のスナップショットを取る', '最大で 1 時間分を失い、復元にも時間がかかります。')]),
  ('RDS のマルチ AZ の切り替えは 70 秒で終わったのに、アプリは 15 分間つながらなかった。アプリの DNS のキャッシュは無期限の設定である。どうするか。',
  [('接続の名前の DNS の結果を長く持たないようにし、切れた接続を作り直すか、RDS Proxy を使う', 'アプリが、古い主の IP アドレスを使い続けています。'), ('切り替えの後、接続の名前を書き換える', '接続の名前は、切り替わっても同じです。'), ('インスタンスを大きくする', '切り替えは終わっていて、性能の問題ではありません。'), ('リードレプリカを増やす', '書き込みの接続先は、変わりません。')])]),

dict(skill='3.1.4', wrong='入口の設定を標準のまま使う', right='AZ と確認の方法を設定する',
 need='不調の台や AZ を、利用者が気付く前に外したい',
 L=[('alb', 'ALB', '/ を確認'), ('ec2', '応答は 200', '注文は失敗'), ('ci-warn', '要求が偏る', '')], Lc=['検知まで 150 秒', '1 台だけの AZ に半分'],
 R=[('alb', '⑤ 深さを分けた確認', ''), ('ci-loop', 'クロスゾーン', '均等'), ('arc', 'AZ ごと外す', '')], Rc=['検知 20 秒', '灰色の障害にも対応'],
 prob='ALB が見るのは固定の画面だけで、注文の処理が失敗する台を 26 分も正常と判断し、4 件に 1 件が失敗した',
 key='「不調の台に、要求を送らない」→ アプリの動きを確かめるヘルスチェック ＋ 1 つの AZ の不調はゾーンシフト',
 kw=('AZ ごとの台数が違い、負荷が偏る', 'クロスゾーン負荷分散を有効に（ALB は標準で有効、NLB は無効）', '1 つの AZ の不調なら、ARC のゾーンシフト'),
 story='データベースの切り替えは 25 秒になりました。ところが、ある AZ の通信が「少しだけ」遅くなった日、4 件に 1 件の注文が失敗しました。ALB の確認は固定の画面を見るだけで、注文の処理の失敗には気付かなかったのです。',
 fig=dict(title='|台の不調と AZ の不調|を、別々に外す',
  groups=[('sf', 'AZ a', 2, 0, 2, 2), ('sf', 'AZ c', 3, 0, 3, 2), ('bad', 'AZ d（不調）', 4, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), l=('alb', 'ALB', '入口も 3 AZ', 1, 1), h=('ci-search', '/ready', 'DB と設定を確認', 1, 0), a=('ecs', '6 台', '', 2, 1), c=('ecs', '6 台', '', 3, 1), d=('ecs', '6 台', '一部が失敗', 4, 1), z=('arc', 'ゾーンシフト', 'AZ ごと外す', 3, 2), m=('cloudwatch', 'AZ ごとの指標', '', 1, 2), dr=('ci-loop', '処理の完了待ち', '30 秒', 2, 0), x=('ci-warn', '1 台だけの失敗', '自動で外す', 4, 0)),
  edges=[('u', 'l', 1, ''), ('h', 'l', None, ''), ('l', 'a', 2, ''), ('a', 'c', None, ''), ('c', 'd', None, 'bad'), ('l', 'm', 3, ''), ('m', 'z', None, ''), ('z', 'd', 4, ''), ('a', 'dr', 5, '')],
  steps=['入口の ALB も、3 つの AZ に広げます。', 'アプリが要求を受けられるかを、/ready で確かめます。応答の確認は 10 秒ごとです。', 'AZ ごとの失敗の割合と遅れを見ます。', '1 つの AZ だけが悪ければ、その AZ を丸ごと外します。', '外す台は、処理中の要求が終わるまで 30 秒待ちます。']),
 code=dict(title='|確認と切り離し|の値を決める', sec='AWS CloudFormation ・ Elastic Load Balancing', cap='20 秒で外し、少なくなりすぎたら知らせるもの', lang='yaml',
  src='''OrderTg:
  Type: AWS::ElasticLoadBalancingV2::TargetGroup
  Properties:
    { VpcId: !Ref Vpc, Port: 8080, Protocol: HTTP, TargetType: ip }
    HealthCheckPath: /ready
    HealthCheckIntervalSeconds: 10
    HealthCheckTimeoutSeconds: 4
    UnhealthyThresholdCount: 2
    HealthyThresholdCount: 2
    TargetGroupAttributes:
      - Key: deregistration_delay.timeout_seconds
        Value: "30"
      - Key: slow_start.duration_seconds
        Value: "60"
      - Key: load_balancing.cross_zone.enabled
        Value: use_load_balancer_configuration
      - Key: "target_group_health.dns_failover.\\
          minimum_healthy_targets.count"
        Value: "4"''', marks=[(5, '/ready', '注文に必要な物を確かめます。ただし共通の DB が落ちたときに、全台を外さないようにします。'), (8, '2', '10 秒 × 2 回で外します。'), (17, 'dns_failover', '正常な台が 4 より少ない AZ は、入口の DNS から外します。')]),
 table=dict(title='入口の設定を、|起きること|で選ぶ', cols=['起きること', '設定', '注意'], rows=[('アプリの失敗に気付かない', 'ヘルスチェックのパス', '深すぎると、全台が外れる'), ('AZ ごとの台数の差で偏る', 'クロスゾーン負荷分散', 'NLB は標準で無効。通信料がかかる'), ('更新のときに切れる', '登録解除の遅延', '長い要求に合わせる'), ('起動の直後に遅い', 'スロースタート', '少しずつ増やす'), ('1 つの AZ が不調', 'ゾーンシフト・自動シフト', '残りの AZ の余裕が前提')], hi=4),
 quiz=[('NLB の後ろに、AZ a は 8 台、AZ c は 2 台ある。AZ c の台だけ、CPU が 95% になる。どうするか。',
  [('クロスゾーン負荷分散を有効にする', 'NLB は標準で、AZ ごとに半分ずつ受け、その AZ の台だけで分けます。'), ('ヘルスチェックの間隔を長くする', '偏りは変わりません。'), ('AZ c の台を小さくする', '1 台の余裕が、さらに減ります。'), ('スティッキーセッションを有効にする', '同じ台に寄るので、偏りが増えることがあります。')]),
  ('ヘルスチェックの /health は、共通のデータベースと外部の API まで確かめる。外部の API が 1 分止まると、全台が異常になり、サイト全体が止まった。どうするか。',
  [('ALB の確認は、その台が自分で直せる範囲にし、外部の API の失敗は、アプリで代わりの動きをする', '台を外しても直らない依存先で、全台を外さないためです。'), ('ヘルスチェックを 1 秒ごとにする', 'もっと早く、全台が外れます。'), ('台数を 2 倍にする', '全台が同じ依存先を見るので、同じことが起きます。'), ('ALB を NLB に変える', '同じ確認なら、同じように外れます。')])]),

dict(skill='3.1.3 3.1.K1', wrong='全部を同じ方法で複製する', right='書く場所と遅れで選ぶ',
 need='大阪でも続けるために、データごとの失ってよい量と、書く場所に合わせて複製したい',
 L=[('rds', '毎晩の写し', '大阪へ'), ('dynamodb', '複製なし', ''), ('ci-warn', '最大 24 時間を失う', '')], Lc=['カートが消える', '画像だけある'],
 R=[('aurora', '⑥ Global Database', '1 か所で書く'), ('dynamodb', 'グローバルテーブル', '両方で書く'), ('s3', 'レプリケーション', '15 分')], Rc=['注文は 1 秒', 'カートは両方で'],
 prob='大阪に切り替える訓練で、注文は前の晩のデータしかなく、カートの表は大阪に存在しなかった',
 key='「2 つのリージョンで書く」→ DynamoDB グローバルテーブル。「1 か所で書き、遅れは 1 秒」→ Aurora Global Database',
 kw=('強い整合性で、RPO は 0', 'DynamoDB のグローバルテーブル（MRSC）・Aurora DSQL', '非同期の標準は、同時に書くと後の書き込みが残る'),
 story='東京の中は強くなりました。注文だけは、リージョンの障害でも続ける要件です。大阪に切り替える訓練をすると、注文のデータは昨晩の物で、カートの表はありませんでした。データごとに、複製の方法を選び直します。',
 fig=dict(title='データごとに、|複製の方法|を選ぶ',
  groups=[('region', '東京', 0, 0, 1, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '注文', '', 0, 0), b=('ecs', 'カート', '', 0, 1), c=('ecs', '画像', '', 0, 2), da=('aurora', 'Aurora', '書き込み', 1, 0), db=('dynamodb', 'DynamoDB', '', 1, 1), ds=('s3', 'S3', '', 1, 2), m=('ci-loop', '複製', '秒の単位', 2, 1), oa=('aurora', 'Aurora', '読み取り', 3, 0), ob=('dynamodb', '同じ表', '書き込みも可', 3, 1), os=('s3', 'S3', '15 分以内が目標', 3, 2), w=('cloudwatch', '遅れの監視', '', 4, 1), k=('kms', 'キー・ECR', '大阪にも', 4, 2)),
  edges=[('a', 'da', None, ''), ('b', 'db', None, ''), ('c', 'ds', None, ''), ('da', 'oa', 1, ''), ('db', 'm', None, ''), ('m', 'ob', 2, ''), ('ds', 'os', 3, ''), ('ob', 'w', 4, ''), ('os', 'k', 5, '')],
  steps=['注文は、東京だけで書きます。Aurora Global Database が、普通は 1 秒以内で写します。', 'カートは、両方のリージョンで書けるグローバルテーブルにします。', '画像は、S3 のレプリケーションで写します。時間の目標を付けます。', '複製の遅れを監視し、目標を超えたら知らせます。', 'キー・コンテナのイメージ・シークレットも、大阪に置きます。']),
 code=dict(title='|両方で書ける表|を作る', sec='AWS CloudFormation ・ Amazon DynamoDB', cap='カートを、東京と大阪で書けるようにしたもの', lang='yaml',
  src='''Cart:
  Type: AWS::DynamoDB::GlobalTable
  DeletionPolicy: Retain
  UpdateReplacePolicy: Retain
  Properties:
    TableName: cart
    BillingMode: PAY_PER_REQUEST
    AttributeDefinitions:
      - { AttributeName: userId, AttributeType: S }
      - { AttributeName: itemId, AttributeType: S }
    KeySchema:
      - { AttributeName: userId, KeyType: HASH }
      - { AttributeName: itemId, KeyType: RANGE }
    StreamSpecification: { StreamViewType: NEW_AND_OLD_IMAGES }
    MultiRegionConsistency: EVENTUAL
    Replicas:
      - Region: ap-northeast-1
        PointInTimeRecoverySpecification:
          { PointInTimeRecoveryEnabled: true }
      - Region: ap-northeast-3''', marks=[(12, 'userId', '1 人の客は 1 つのリージョンで書くので、ぶつかりにくい形です。'), (15, 'EVENTUAL', '非同期です。STRONG にするなら、3 つのリージョン（1 つは監視役でもよい）が要ります。'), (18, 'PointInTime', '間違った削除も、すぐ複製されます。バックアップは別に要ります。')]),
 table=dict(title='リージョンをまたぐ複製を、|書く場所|で選ぶ', cols=['サービス', '書ける場所', '遅れ・失う量'], rows=[('Aurora Global Database', '1 か所', '普通は 1 秒以内'), ('DynamoDB（標準）', 'すべての場所', '普通は 1 秒以内。後の書き込みが残る'), ('DynamoDB（MRSC）・Aurora DSQL', '複数の場所', '0（強い整合性）'), ('RDS のリードレプリカ', '1 か所', '秒〜分。手で昇格'), ('S3 のレプリケーション', '片方向・双方向', 'RTC で 15 分以内が目標')], hi=0),
 quiz=[('カートを、東京と大阪の両方で読み書きする。どちらのリージョンが止まっても、もう片方で続けたい。数秒の遅れは許す。運用の手間を最小にするには、どうするか。',
  [('DynamoDB グローバルテーブルにする', 'どちらのリージョンでも書け、複製は自動です。'), ('Aurora Global Database にする', '書けるのは、1 つのリージョンだけです。'), ('DynamoDB Streams と Lambda で、自分で写す', '同じことを、自作することになります。'), ('ElastiCache の Global Datastore にする', '予備のリージョンでは、読み取りだけです。')]),
  ('グローバルテーブル（MREC）で在庫の数を持つ。東京と大阪で同時に「残り 1 個」を売ると、2 件とも成功した。在庫は、どちらか 1 件だけに売りたい。どうするか。',
  [('在庫の書き込みを 1 つのリージョンに集めるか、強い整合性（MRSC）の表にする', '非同期の複製では、条件付きの書き込みも、そのリージョンの中だけで判断されます。'), ('条件付きの書き込みを、両方で使う', '相手の書き込みが届く前なら、両方で成功します。'), ('TTL を短くする', '項目を消す時刻の設定です。'), ('オンデマンドにする', '容量の方式で、整合性は変わりません。')])]),

dict(skill='3.1.3 3.1.K4 3.1.5', wrong='切り替えの作業を障害の後に始める', right='動く予備に自動で切り替える',
 need='東京の全体が使えないとき、15 分以内に、大阪で注文を受けたい',
 L=[('users', '担当者', '手順 42'), ('ci-warn', '作成が進まない', ''), ('r53', 'TTL 24 時間', '')], Lc=['証明書がない', '全員に届くのは翌日'],
 R=[('ecs', '⑦ 大阪で動作中', '小さく'), ('r53', '正常性で切替', 'TTL 60 秒'), ('cloudfront', '予備のオリジン', '')], Rc=['8 分で切替', '四半期ごとに訓練'],
 prob='訓練で大阪の環境を作り始めたが、証明書と容量が足りず、DNS も古い値が残って、切り替えに 9 時間かかった',
 key='「リージョンの障害でも続ける」→ 動いている予備 ＋ Route 53 のヘルスチェック（データプレーン）で切り替え',
 kw=('静的な内容の、オリジンの障害に備える', 'CloudFront のオリジングループ（GET・HEAD・OPTIONS）', '書き込みの要求は、Route 53 かアプリで切り替える'),
 story='データは大阪に届くようになりました。最後は、入口の切り替えです。訓練では、障害が起きてから大阪に環境を作り始めました。証明書の発行と容量の確保に時間がかかり、DNS の古い値が消えたのは、翌日でした。',
 fig=dict(title='|動いている予備|に、入口だけを変える',
  groups=[('region', '東京', 2, 0, 4, 0), ('region2', '大阪', 2, 2, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), cf=('cloudfront', 'CloudFront', '予備のオリジン', 1, 1), r=('r53', 'Route 53', 'フェイルオーバー', 2, 1), a=('alb', 'ALB', '', 2, 0), e=('ecs', '注文', '60 タスク', 3, 0), d=('aurora', 'Aurora', '書き込み', 4, 0), a2=('alb', 'ALB', '', 2, 2), e2=('ecs', '注文', '6 → 60', 3, 2), d2=('aurora', 'Aurora', '昇格', 4, 2), h=('cloudwatch', 'ヘルスチェック', '外から見る', 3, 1), s=('arc', '切り替えの計画', '順番と承認', 4, 1)),
  edges=[('u', 'cf', 1, ''), ('cf', 'r', None, ''), ('r', 'a', None, ''), ('a', 'e', None, ''), ('e', 'd', None, ''), ('h', 'r', 2, ''), ('r', 'a2', 3, ''), ('a2', 'e2', None, ''), ('e2', 'd2', None, ''), ('s', 'd2', 4, '')],
  steps=['画像などの読み取りは、CloudFront が失敗を見て、予備のオリジンに取りに行きます。', '複数の場所から、注文の入口が動いているかを確かめます。', '東京が使えないと、Route 53 が大阪を答えます。TTL は 60 秒です。', '大阪のデータベースを昇格し、台数を増やします。順番は、ARC のリージョン切り替えの計画に決めておきます。']),
 code=dict(title='|主と予備|の答えを用意する', sec='AWS CloudFormation ・ Amazon Route 53', cap='東京が使えないときだけ、大阪を答えるもの', lang='yaml',
  src='''TokyoCheck:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: HTTPS, FullyQualifiedDomainName: tyo.minato.example,
        ResourcePath: /ready, RequestInterval: 10,
        FailureThreshold: 3 }
Primary:
  Type: AWS::Route53::RecordSet
  Properties:
    { HostedZoneId: !Ref Zone, Name: api.minato.example, Type: A,
      SetIdentifier: tokyo, Failover: PRIMARY,
      HealthCheckId: !Ref TokyoCheck,
      AliasTarget: { DNSName: !Ref TyoAlb, HostedZoneId: !Ref TyoZone,
        EvaluateTargetHealth: true } }
Secondary:
  Type: AWS::Route53::RecordSet
  Properties:
    { HostedZoneId: !Ref Zone, Name: api.minato.example, Type: A,
      SetIdentifier: osaka, Failover: SECONDARY, AliasTarget:
        { DNSName: !Ref OsaAlb, HostedZoneId: !Ref OsaZone } }''', marks=[(7, '3', '10 秒 × 3 回の失敗で、使えないと判断します。'), (12, 'PRIMARY', '正常な間は、東京だけを答えます。'), (20, 'SECONDARY', '障害のときに DNS を書き換えないので、設定の変更の操作に頼りません。')]),
 table=dict(title='入口の切り替えを、|対象|で選ぶ', cols=['しくみ', '切り替えの速さ', '向く場面'], rows=[('CloudFront のオリジングループ', '要求ごと', '読み取り（GET など）'), ('Route 53 のフェイルオーバー', 'TTL ＋ 判定の時間', '主と予備'), ('Route 53 のレイテンシー', '同じ', '両方で常に受ける'), ('Global Accelerator', '1 分以内が目安・DNS を待たない', '固定の IP・TCP と UDP'), ('ARC のリージョン切り替え', '計画の順に', '多くの部品を、順番に切り替える')], hi=1),
 quiz=[('Route 53 のフェイルオーバーで、東京から大阪に切り替える。大阪は、小さい構成で動いている。東京の全体の障害のとき、切り替えが、AWS の設定変更の API に頼らないようにするには、どうするか。',
  [('ヘルスチェックを付けた主と予備のレコードを、前もって作っておく', '正常性による答えの切り替えは、データプレーンで行われます。'), ('障害のときに、Lambda で A レコードを書き換える', '設定変更の API が使えないと、切り替わりません。'), ('TTL を 24 時間にする', '古い答えが、長く残ります。'), ('障害のときに、CloudFormation で大阪に ALB を作る', '障害のときの作成に頼ります。')]),
  ('CloudFront のオリジングループに、東京と大阪の ALB を設定した。東京の障害のとき、画面は表示されるが、注文の POST だけが失敗する。なぜか。',
  [('オリジンのフェイルオーバーは、GET・HEAD・OPTIONS の要求にだけ効く', 'POST は、Route 53 などで切り替えます。'), ('CloudFront は、POST を受け付けられない', '許可するメソッドを設定すれば、受け付けます。'), ('大阪の ALB に、WAF が付いていない', 'WAF がないことで、POST だけが失敗することはありません。'), ('キャッシュの時間が短い', 'POST は、キャッシュされません。')])])]
SERVICES = [('alb', 'Elastic Load Balancing', '正常な台と AZ にだけ送る'), ('asg', 'EC2 Auto Scaling', '壊れた台を入れ替え、AZ をならす'), ('aurora', 'Amazon Aurora', '3 つの AZ に保存・自動の昇格・Global Database'), ('dynamodb', 'Amazon DynamoDB', '複数のリージョンで書ける表'), ('rdsproxy', 'Amazon RDS Proxy', '切り替えの間も、接続を保つ'), ('r53', 'Amazon Route 53', '正常性を見て、答えを変える'), ('cloudfront', 'Amazon CloudFront', '予備のオリジンに取りに行く'), ('arc', 'Amazon Application Recovery Controller', '不調の AZ を外す・リージョンの切り替え')]
SOURCES = [D + x for x in ('wellarchitected/latest/reliability-pillar/welcome.html|Well-Architected：信頼性の柱', 'whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html|障害分離の境界', 'autoscaling/ec2/userguide/ec2-auto-scaling-availability-zone-balanced.html|EC2 Auto Scaling：AZ の分散', 'AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html|RDS：マルチ AZ', 'AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html|Aurora：高可用性', 'elasticloadbalancing/latest/application/target-group-health-checks.html|ALB：ヘルスチェック', 'r53recovery/latest/dg/arc-zonal-autoshift.html|ARC：ゾーン自動シフト', 'amazondynamodb/latest/developerguide/GlobalTables.html|DynamoDB：グローバルテーブル', 'Route53/latest/DeveloperGuide/dns-failover.html|Route 53：DNS フェイルオーバー', 'AmazonCloudFront/latest/DeveloperGuide/high_availability_origin_failover.html|CloudFront：オリジンのフェイルオーバー')]
