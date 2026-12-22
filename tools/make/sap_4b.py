# -*- coding: utf-8 -*-
"""SAP-C03 分野4 その2（タスク 4.2：災害対策）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-4b', task='4.2', title='災害対策', part_title='分野4 その2', task_ja='災害対策と事業継続の方法を設計する',
 hero=('止まってよい時間から、', '備えを決める'), hero_sub='AWS Elastic Disaster Recovery・AWS Resilience Hub・Route 53・ARC・Aurora Global Database・Amazon EKS',
 intro='みなと商店グループのシステムは、ほとんどが東京リージョンで動くようになりました。本社データセンターの閉鎖で、これまでの「予備の機械」もなくなります。このデッキでは、東京リージョン全体が使えなくなっても、大阪リージョンで業務を続ける方法を扱います。',
 how_title='災害対策は、|決める・複製する・切り替える|の順に作る',
 how=[('1. 決める', 'blue', 'ci-list:RTO と RPO|業務ごと -> ci-branch:4 つの方式|費用と比べる', ['止まってよい時間と、失ってよいデータを決めます。', '業務ごとに、方式を選びます。', '全部を最も高い方式にはしません。']),
      ('2. 複製する', 'purple', 'aurora:データベース|秒の遅れ -> drs:サーバー|ディスクごと', ['データは、種類に合う方法で大阪に送ります。', 'サーバーは、DRS で複製します。', '設定やイメージも、忘れずに送ります。']),
      ('3. 切り替える', 'green', 'ci-list:手順|自動の実行 -> r53:行き先|大阪へ', ['手順は、文書ではなく計画として実行します。', '切り替えは、東京に頼らずに行います。', '定期的に試し、かかった時間を測ります。'])],
 how_note='災害対策の問題は、RTO（戻すまでの時間）と RPO（失ってよいデータの時間）の数字から、方式が決まります。「最も安く」とあれば、数字を満たす中で、最も待機の少ない方式を選びます。',
 goal='東京が止まっても、大阪で続ける', back='7 の間違いを直した構成',
 zones=[('東京', 'blue', 1, ['①ci-list:業務の一覧|RTO・RPO', '②ec2:移したサーバー|DRS で複製', '④aurora:データベース|注文・会員']),
        ('切り替えと確認', 'purple', 1, ['③resilience:Resilience Hub|弱い所を探す', '⑤arc:ARC・Route 53|計画の実行', '⑥fis:切り替えの試験|四半期ごと']),
        ('大阪', 'green', 1, ['②drs:復旧のサーバー|必要なときに起動', '④aurora:複製|秒の遅れ', '⑦eks:2 つ目のクラスター|Git から同じ構成'])],
 links=['a>d', 'b>e', 'c>f', 'e>h', 'f>i'],
 goal_note='みなと商店グループの災害対策の完成図です。左から、東京、切り替えのしくみ、大阪です。番号は、このあとのケースの番号と同じです。',
 closing=('数字で決めて、', '試して確かめる'),
 rules=[('RTO と RPO を、業務ごとに決める', '数字を満たす中で、最も安い方式を選ぶ'), ('切り替えは、壊れた側に頼らない', '待機側から実行でき、データプレーンで動く方法を使う'), ('試していない手順は、動かないと考える', '定期的に切り替え、かかった時間を記録する')],
 next='次は「分野4 その3・データの保護と障害の試験」（タスク 4.3）',
 terms={'RTO': '障害が起きてから、業務を再開するまでの目標の時間', 'RPO': '失ってもよいデータの量を、時間で表した目標', 'パイロットライト': 'データだけを複製し続け、サーバーは止めておく災害対策の方式', 'ウォームスタンバイ': '小さい構成を動かし続け、障害のときに広げる災害対策の方式', 'アクティブ/アクティブ': '2 つ以上の場所で、同時に要求を受ける構成', 'フェイルバック': '障害が直った後に、元の場所へ戻すこと', 'データプレーン': 'サービスの本来の仕事をする部分。設定を変える部分（コントロールプレーン）より止まりにくい', 'リージョン切り替え': 'ARC の機能。別のリージョンへ移す手順を計画にして、順番に実行する', 'スプリットブレイン': '2 つの場所が、どちらも自分が本番だと考えて書き込む状態'})
CASES = [
dict(skill='4.2.1', wrong='全部を 2 倍にして待機する', right='業務ごとに方式を選ぶ',
 need='業務ごとの RTO と RPO を満たし、災害対策の費用を最も低くしたい',
 L=[('ec2', '東京 100%', '34 の業務'), ('ec2', '大阪 100%', '同じ大きさ'), ('ci-warn', '費用', '月 2,400 万円')], Lc=['帳票も通販も同じ備え', '費用の承認が下りない'],
 R=[('ci-list', '① 4 つの組', 'RTO・RPO で分ける'), ('ci-branch', '4 つの方式', ''), ('ci-check', '費用', '月 610 万円')], Rc=['通販だけ常に動かす', '帳票は控えから戻す'],
 prob='34 の業務のすべてを大阪に同じ大きさで置く案は、費用が今の 2 倍になり、承認されなかった',
 key='「RTO・RPO を満たす、最も安い方式」→ 4 つの方式から、業務ごとに選ぶ',
 kw=('RTO が数十分、RPO が数分。費用は低く', 'パイロットライト', '数時間なら控えと復元、ほぼゼロならアクティブ/アクティブ'),
 story='移行が終わりに近づき、本社の予備の機械も廃棄が決まりました。東京リージョンが止まったときの備えが要ります。担当者は、大阪に全部を同じ大きさで置く案を出しましたが、費用が 2 倍になるため、経営会議で承認されませんでした。',
 fig=dict(title='|止まってよい時間|で、4 つの組に分ける',
  groups=[('region', '東京', 0, 0, 1, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '通販の注文', 'RTO 5 分', 0, 0), b=('ecs', '在庫・発注', 'RTO 30 分', 0, 1), c=('ec2', '会計・帳票', 'RTO 24 時間', 0, 2), da=('aurora', '注文の DB', '', 1, 0), dc=('backup', '毎日の控え', '', 1, 2), db=('aurora', '在庫の DB', '', 1, 1), r1=('ecs', '小さく動かす', '30% の量', 3, 0), r2=('aurora', 'データだけ', 'サーバーは 0', 3, 1), r3=('backup', '控えのコピー', '起動しない', 3, 2), u=('r53', 'Route 53', '行き先', 4, 0), i=('cfn', 'テンプレート', '必要なときに作る', 4, 1)),
  edges=[('a', 'da', None, ''), ('b', 'db', None, ''), ('c', 'dc', None, ''), ('da', 'r1', 1, ''), ('db', 'r2', 2, ''), ('dc', 'r3', 3, ''), ('r1', 'u', None, ''), ('r2', 'i', 4, '')],
  steps=['注文は、大阪でも小さい構成を動かし続けます（ウォームスタンバイ）。広げるだけで引き継げます。', '在庫と発注は、データだけを複製します（パイロットライト）。サーバーは、切り替えのときに増やします。', '会計と帳票は、控えを大阪にコピーするだけです（バックアップと復元）。', 'ネットワークやサーバーの構成は、テンプレートで同じものを作れるようにします。']),
 code=dict(title='業務ごとの|目標と方式|を、台帳にする', sec='災害対策の台帳 ・ YAML', cap='業務の責任者が決めた数字と、選んだ方式を並べたもの', lang='yaml',
  src='''tiers:
  - name: 注文・決済
    rto: 5m
    rpo: 1m
    strategy: warm-standby       # 大阪で 30% を常に動かす
    loss_per_hour_yen: 18000000
  - name: 在庫・発注
    rto: 30m
    rpo: 5m
    strategy: pilot-light        # データだけ複製
    loss_per_hour_yen: 2100000
  - name: 会計・帳票
    rto: 24h
    rpo: 24h
    strategy: backup-restore     # 控えのコピーだけ
    loss_per_hour_yen: 60000
review: every-6-months
owners_sign_off: required''', marks=[(3, 'rto', '技術の担当ではなく、業務の責任者が決めます。'), (6, 'loss_per_hour', '1 時間止まったときの損失です。備えの費用と比べる材料になります。'), (10, 'pilot-light', '数字を満たす中で、待機の費用が低いものです。')]),
 table=dict(title='4 つの方式は、|待機の量|が違う', cols=['方式', '大阪に置くもの', 'RTO / RPO の目安', '費用'], rows=[('バックアップと復元', '控えのコピー', '数時間 / 数時間', '最も低い'), ('パイロットライト', 'データの複製だけ', '数十分 / 数分', '低い'), ('ウォームスタンバイ', '小さい構成', '数分 / 数秒〜数分', '中'), ('アクティブ/アクティブ', '同じ構成', 'ほぼゼロ / ほぼゼロ', '最も高い')], hi=1),
 quiz=[('発注のアプリは、RTO が 45 分、RPO が 5 分である。災害対策の費用は、できるだけ低くしたい。どの方式がよいか。',
  [('パイロットライト。データベースを大阪に複製し続け、アプリは切り替えのときに起動する', '数分の遅れの複製と、数十分の起動で、目標を満たします。'), ('バックアップと復元。1 日 1 回の控えを大阪にコピーする', 'RPO が最大 24 時間になり、5 分を満たしません。'), ('アクティブ/アクティブ。両方で常に要求を受ける', '目標は満たしますが、費用が最も高くなります。'), ('ウォームスタンバイ。大阪で 50% を常に動かす', '目標は満たしますが、パイロットライトより費用が高くなります。')]),
  ('パイロットライトの訓練で、データベースは 3 分で昇格したが、全体の復旧に 3 時間かかった。大阪の Auto Scaling の起動が「vCPU の上限」で失敗し、上限の引き上げを待っていた。今後の対策はどれか。',
  [('大阪のサービスクォータを東京に合わせて先に上げ、重要な分はキャパシティの予約も検討する', '待機側のクォータの不足は、切り替えの日に初めて気付くことが多い原因です。'), ('データベースを大きくする', '3 分で昇格しており、遅れの原因ではありません。'), ('Route 53 の TTL を短くする', '行き先の切り替えの前で止まっています。'), ('RTO を 3 時間に変える', '業務の要件を満たさなくなります。')])]),

dict(skill='4.2.2', wrong='毎晩の AMI で備える', right='DRS で複製を続ける',
 need='EC2 に移した 60 台のサーバーを、RPO 数秒、RTO 20 分で大阪に復旧したい',
 L=[('ec2', '60 台', '東京'), ('ci-file', '毎晩の AMI', '大阪へコピー'), ('ci-warn', '起動', '手作業')], Lc=['最大 24 時間分を失う', '起動の順番が分からない'],
 R=[('ec2', '60 台', '動かしたまま'), ('drs', '② DRS', '数秒の遅れ'), ('ec2', '大阪で起動', '順番どおり')], Rc=['直前の時点に戻せる', '待機のサーバーは不要'],
 prob='毎晩の AMI から戻す訓練で、その日の発注 4,200 件が消え、60 台の起動に 9 時間かかった',
 key='「サーバーごと・RPO 秒・RTO 分・待機の費用は低く」→ AWS Elastic Disaster Recovery',
 kw=('EC2・物理・VMware のサーバーを、短い RPO で復旧', 'AWS Elastic Disaster Recovery', '移すだけなら MGN、備え続けるなら DRS'),
 story='方式が決まりました。そのまま移した 60 台のサーバーには、データベースを自分で動かしているものや、製品の入ったものもあり、マネージドの複製は使えません。毎晩の AMI を大阪にコピーする方法で訓練すると、1 日分のデータが消えました。',
 fig=dict(title='|安い待機場所|に複製し、必要なときに起動する',
  groups=[('region', '東京', 0, 0, 0, 2), ('region2', '大阪', 1, 0, 4, 2)],
  nodes=dict(s=('ec2', '60 台', 'エージェント', 0, 1), r=('ec2', '複製用のサーバー', '小さな EC2', 1, 1), e=('ebs', '待機のディスク', '安い種類', 2, 1), p=('ebs', '時点の控え', '分・時・日ごと', 2, 0), l=('ci-list', '復旧プラン', '起動の順番', 3, 0), a=('ec2', '① DB・認証', '先に起動', 3, 1), b=('ec2', '② アプリ', '後から起動', 4, 1), d=('ci-check', '訓練', '隔離した VPC', 3, 2), f=('ci-loop', '戻す', '逆向きの複製', 1, 2)),
  edges=[('s', 'r', 1, ''), ('r', 'e', None, ''), ('e', 'p', 2, ''), ('e', 'a', 3, ''), ('l', 'a', None, ''), ('a', 'b', None, ''), ('e', 'd', 4, ''), ('f', 's', 5, 'dash')],
  steps=['エージェントが、ディスクの変更を数秒の遅れで送り続けます。', '時点の控えも残ります。データが壊れたときは、壊れる前の時点を選べます。', '復旧プランが、データベース、認証、アプリの順に起動します。', '訓練のモードでは、複製を止めずに、隔離した場所で起動できます。', '東京が直ったら、逆向きに複製し、時間を決めて戻します。']),
 code=dict(title='複製の|遅れ|を見て、訓練を始める', sec='AWS Elastic Disaster Recovery ・ AWS CLI', cap='遅れているサーバーを探し、訓練として起動するもの', lang='bash',
  src='''export AWS_REGION=ap-northeast-3   # 大阪から実行する

# 1. 複製が続いているかを確かめる
aws drs describe-source-servers \\
  --query 'items[].[sourceProperties.identificationHints.hostname,
    dataReplicationInfo.dataReplicationState,
    dataReplicationInfo.lagDuration]' --output table

# 2. 訓練として起動する（本番には影響しない）
aws drs start-recovery --is-drill \\
  --source-servers sourceServerID=s-0a1b2c3d4e5f67890

# 3. 終わったら、訓練のサーバーを消す
aws drs terminate-recovery-instances \\
  --recovery-instance-ids "$DRILL_INSTANCE"''', marks=[(1, 'ap-northeast-3', '本番の切り替えでも、東京に頼らず大阪から実行します。'), (7, 'lagDuration', '遅れが、いまの RPO です。アラームにもします。'), (10, 'is-drill', '訓練では、元のサーバーも複製も止まりません。')]),
 table=dict(title='サーバーの備えを、|失ってよい時間|で選ぶ', cols=['失ってよい時間', '選ぶもの', '注意'], rows=[('24 時間', 'AWS Backup の毎日のコピー', '最も安い'), ('1 時間', 'AWS Backup の 1 時間ごとの控えとコピー', 'コピーの時間も含める'), ('数秒〜数分', 'AWS Elastic Disaster Recovery', 'サーバーごとに料金'), ('データベースだけ数秒', 'Aurora Global Database', 'アプリは別に用意'), ('移行が目的', 'AWS Transform MGN', '切り替えたら終わり')], hi=2),
 quiz=[('本社の VMware のサーバー 80 台を、当面は本社で動かす。災害のときだけ AWS で動かし、RPO は数秒、RTO は 30 分以内、ふだんの費用は低くしたい。どうするか。',
  [('AWS Elastic Disaster Recovery で継続して複製し、復旧プランと訓練を設定する', '待機側は小さなサーバーと安いディスクだけで、災害のときに起動します。'), ('AWS Transform MGN で移し、切り替えを終える', '移行のためのもので、本社での運用を続ける要件に合いません。'), ('AWS Backup で毎日控え、AWS に復元する', 'RPO が最大 24 時間になります。'), ('80 台の EC2 を、同じ大きさで常に動かす', '目標は満たしますが、ふだんの費用が高くなります。')]),
  ('DRS で複製している発注のサーバーが、14:05 にランサムウェアに感染し、ファイルが暗号化された。14:20 に気付いた。どう復旧するか。',
  [('14:05 より前の時点の控えを選んで、隔離した場所で起動し、安全を確かめてから切り替える', '最新の複製には、暗号化された変更も入っています。'), ('最新の状態を選んで起動する', '暗号化されたファイルが、そのまま起動します。'), ('複製の速さを上げる', '壊れたデータが、より早く届くだけです。'), ('東京のサーバーを再起動する', '暗号化されたファイルは戻りません。')])]),

dict(skill='4.2.3', wrong='年 1 回、人の目で点検する', right='Resilience Hub で評価し続ける',
 need='34 の業務が RTO・RPO を満たすかを続けて評価し、復旧の手順も実行できる形にしたい',
 L=[('users', '点検の会議', '年 1 回'), ('ci-doc', '手順書', '2 年前'), ('ci-warn', '実際の構成', '変わっている')], Lc=['弱い所に気付けない', '手順のコマンドが古い'],
 R=[('ci-list', '方針', 'SLO・RTO・RPO'), ('resilience', '③ Resilience Hub', '弱い所を分析'), ('ssm', 'ランブック', '実行できる手順')], Rc=['毎週の評価', '隠れた依存も見つかる'],
 prob='大阪に切り替えたつもりの在庫のアプリが、東京のパラメータを読んでいて、起動できなかった',
 key='「RTO・RPO を満たすかを評価・改善の提案」→ AWS Resilience Hub、「手順の自動実行」→ SSM のランブック',
 kw=('アプリの回復力を評価し、弱い所と直し方を出す', 'AWS Resilience Hub', '手順の実行は Systems Manager Automation'),
 story='サーバーの複製ができ、訓練も始まりました。ところが、在庫のアプリは大阪で起動に失敗しました。開発チームが先月足した設定の読み取りが、東京を向いていたためです。年 1 回の点検では、毎週の変更に追い付けません。',
 fig=dict(title='|方針・評価・直し・手順|を 1 つの輪にする',
  groups=[('acct', '運用アカウント', 1, 0, 4, 2)],
  nodes=dict(o=('users', '業務の責任者', 'RTO・RPO', 0, 0), t=('ci-code', '在庫のサービス', 'タグ・スタック', 0, 1), p=('ci-list', '回復力の方針', '共通で使う', 1, 0), h=('resilience', 'Resilience Hub', '評価', 2, 1), d=('ci-search', '依存の発見', 'DNS の記録から', 1, 2), f=('ci-warn', '弱い所の一覧', '理由と直し方', 3, 1), c=('ci-code', '構成の修正', 'テンプレート', 4, 0), r=('ssm', 'ランブック', '復旧の手順', 4, 1), g=('ci-check', '点数の推移', '毎月の報告', 4, 2)),
  edges=[('o', 'p', 1, ''), ('p', 'h', None, ''), ('t', 'h', 2, ''), ('d', 'h', 3, ''), ('h', 'f', 4, ''), ('f', 'c', None, ''), ('f', 'r', 5, ''), ('f', 'g', None, '')],
  steps=['業務の責任者が決めた数字を、回復力の方針として登録します。', 'アプリを、タグや CloudFormation のスタックで登録すると、部品のつながりを読み取ります。', 'DNS の問い合わせの記録から、東京への隠れた呼び出しも見つけます。', '起こりうる障害ごとに、理由と直し方が出ます。', '人の手で行っていた復旧は、ランブックにして、同じ手順を実行できるようにします。']),
 code=dict(title='復旧の手順を、|ランブック|にする', sec='AWS Systems Manager ・ Automation', cap='待機のサービスを増やし、動いたことを確かめるもの', lang='yaml',
  src='''schemaVersion: "0.3"
description: 在庫のサービスを大阪で本番の大きさにする
assumeRole: "{{ AutomationAssumeRole }}"
parameters:
  AutomationAssumeRole: { type: String }
  Count: { type: Integer, default: 24 }
mainSteps:
  - name: ScaleOut
    action: aws:executeAwsApi
    inputs: { Service: ecs, Api: UpdateService, cluster: osaka,
              service: zaiko, desiredCount: "{{ Count }}" }
  - name: WaitRunning
    action: aws:waitForAwsResourceProperty
    timeoutSeconds: 600
    inputs: { Service: ecs, Api: DescribeServices, cluster: osaka,
              services: [ zaiko ],
              PropertySelector: "$.services[0].runningCount",
              DesiredValues: [ "{{ Count }}" ] }''', marks=[(6, 'default: 24', '東京のふだんの最大の数です。'), (13, 'waitFor', '起動の完了を確かめてから、次に進みます。'), (14, '600', '10 分で終わらなければ失敗とし、担当者に知らせます。')]),
 table=dict(title='回復力の道具は、|聞かれていること|で選ぶ', cols=['聞かれていること', '選ぶもの'], rows=[('RTO・RPO を満たせるかを評価したい', 'AWS Resilience Hub'), ('実際に壊して確かめたい', 'AWS Fault Injection Service'), ('復旧の手順を自動で実行したい', 'Systems Manager Automation'), ('リージョンの切り替えを順番に行いたい', 'ARC のリージョン切り替え'), ('AWS 側の障害の情報がほしい', 'AWS Health')], hi=0),
 quiz=[('120 のアプリが、決めた RTO と RPO を満たせる構成かを、変更のたびに確かめたい。足りないときは、直し方の提案もほしい。どうするか。',
  [('AWS Resilience Hub に方針とアプリを登録し、定期の評価を行う', '構成を読み取り、弱い所と直し方を示します。'), ('AWS Config のルールだけで、RTO を計算する', '設定の状態は調べられますが、復旧の時間は評価しません。'), ('AWS Trusted Advisor の耐障害性の項目だけを見る', '一般の確認はできますが、アプリごとの RTO・RPO とは比べません。'), ('年 1 回、手順書を読み合わせる', '変更に追い付けません。')]),
  ('大阪への切り替えの訓練で、アプリが起動しない。ログに、東京の Secrets Manager への接続の失敗が出ている。根本の対策はどれか。',
  [('シークレットを大阪に複製し、アプリは動いているリージョンの複製を読むようにする', '待機側が東京に頼ると、東京の障害で一緒に止まります。'), ('東京の Secrets Manager への接続の待ち時間を延ばす', '東京が止まっていると、いつまでも成功しません。'), ('大阪のタスクの数を増やす', '同じ失敗をするタスクが増えるだけです。'), ('パスワードを、コンテナのイメージに書く', '漏えいの危険が高く、変更にも弱くなります。')])]),

dict(skill='4.2.4', wrong='同じ方法で全部を複製する', right='データごとに複製を選ぶ',
 need='注文・決済・会員・画像を、それぞれの RPO を満たす方法で大阪に置きたい',
 L=[('aurora', '全部のデータ', ''), ('ci-loop', '1 時間ごとの控え', ''), ('ci-warn', '大阪', '')], Lc=['決済の記録が消える', '画像には費用が高い'],
 R=[('aurora', '④ 注文', 'Global Database'), ('dynamodb', '決済の状態', '強い整合性'), ('s3', '画像', 'レプリケーション')], Rc=['決済は RPO ゼロ', '注文は約 1 秒'],
 prob='1 時間ごとの控えから戻すと、決済済みなのに注文がない客が 380 人になる試算だった',
 key='「RPO ゼロ」→ DynamoDB の強い整合性・Aurora DSQL、「約 1 秒」→ Aurora Global Database',
 kw=('リレーショナルの DB を、約 1 秒の遅れで別リージョンへ', 'Aurora Global Database', 'データも失えないなら MRSC・Aurora DSQL'),
 story='弱い所が見つかり、直す順番も決まりました。次は、データの複製です。注文のデータは 1 時間ごとの控えだけでした。東京が止まると、支払いは終わったのに注文が残っていない、という状態が起こります。',
 fig=dict(title='|失ってよい量|で、4 つの方法に分ける',
  groups=[('region', '東京', 0, 0, 1, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(a=('ecs', '注文', '', 0, 0), p=('lambda', '決済', '', 0, 1), i=('cloudfront', '商品の画像', '', 0, 2), da=('aurora', 'Aurora', '書き込み', 1, 0), dp=('dynamodb', '決済の状態', '', 1, 1), s=('s3', 'S3', '', 1, 2), ra=('aurora', 'Aurora', '読み取り', 3, 0), rp=('dynamodb', '同じ表', '書き込みも可', 3, 1), rs=('s3', 'S3', '15 分以内', 3, 2), k=('kms', 'キー', '大阪のキー', 4, 1), e=('ecr', 'ECR・設定', '忘れやすい', 4, 2), m=('cloudwatch', '遅れの監視', 'RPO の実績', 4, 0)),
  edges=[('a', 'da', None, ''), ('p', 'dp', None, ''), ('i', 's', None, ''), ('da', 'ra', 1, ''), ('dp', 'rp', 2, ''), ('s', 'rs', 3, ''), ('ra', 'm', 4, '')],
  steps=['注文は、ストレージの層で約 1 秒の遅れで複製します。切り替えのときに、大阪を書き込みにします。', '決済の状態は、別のリージョンにも書き終えてから成功とします。遅れは増えますが、失うデータはありません。', '画像は、S3 のレプリケーションです。時間の約束が要るなら、RTC を付けます。', '複製の遅れを監視します。遅れが、いまの RPO です。キー・イメージ・設定も、大阪に置きます。']),
 code=dict(title='|RPO ゼロの表|を、3 つのリージョンに作る', sec='Amazon DynamoDB ・ CloudFormation', cap='マルチリージョンの強い整合性の設定を持つ、決済の状態の表', lang='yaml',
  src='''PaymentState:
  Type: AWS::DynamoDB::GlobalTable
  DeletionPolicy: Retain
  Properties:
    TableName: payment-state
    BillingMode: PAY_PER_REQUEST
    MultiRegionConsistency: STRONG
    AttributeDefinitions:
      - { AttributeName: orderId, AttributeType: S }
    KeySchema:
      - { AttributeName: orderId, KeyType: HASH }
    StreamSpecification: { StreamViewType: NEW_AND_OLD_IMAGES }
    Replicas:
      - Region: ap-northeast-1        # 東京
        DeletionProtectionEnabled: true
      - Region: ap-northeast-3        # 大阪
        DeletionProtectionEnabled: true
    GlobalTableWitnesses:
      - Region: ap-northeast-2        # ソウル（証人）''', marks=[(7, 'STRONG', '別のリージョンに届いてから、書き込みが成功になります。'), (13, 'Replicas', '東京と大阪の、どちらでも読み書きできます。'), (18, 'Witnesses', '読み書きはできず、多数決のためだけに置きます。国外に置けないデータでは使えません。')]),
 table=dict(title='複製の方法を、|データの種類と RPO|で選ぶ', cols=['データ', '方法', 'RPO', '書き込み'], rows=[('Aurora', 'Global Database', '約 1 秒', '1 リージョン'), ('RDS', 'リージョン間のリードレプリカ', '数秒〜数分', '1 リージョン'), ('DynamoDB', 'グローバルテーブル（既定）', '約 1 秒', '両方'), ('DynamoDB', 'グローバルテーブル（強い整合性）', 'ゼロ', '両方'), ('リレーショナル・新規', 'Aurora DSQL', 'ゼロ', '両方'), ('S3', 'レプリケーション（RTC 付き）', '15 分以内', '双方向も可')], hi=0),
 quiz=[('Aurora PostgreSQL の注文のデータベースがある。リージョンの障害で失うデータは数秒まで、復旧は数分以内にしたい。アプリの変更は、できるだけ避けたい。どうするか。',
  [('Aurora Global Database にし、大阪のクラスターを切り替えられるようにする', 'ふだんの遅れは約 1 秒で、数分で書き込みを引き継げます。'), ('5 分ごとに pg_dump を大阪の S3 に送る', '失うデータが 5 分を超え、復元にも時間がかかります。'), ('DynamoDB のグローバルテーブルに作り直す', 'アプリの大きな変更が必要です。'), ('同じリージョンの別の AZ に、レプリカを増やす', 'AZ の障害には備えられますが、リージョンの障害では使えません。')]),
  ('DynamoDB のグローバルテーブル（既定の設定）で、東京と大阪の両方が、同じポイントの残高を同時に更新した。残高が、片方の更新しか反映していない。原因と対策はどれか。',
  [('既定では最後の書き込みが残るため、強い整合性にするか、会員ごとに書き込むリージョンを決める', '同時の更新は、後の時刻のものだけが残ります。'), ('キャパシティが足りないため、オンデマンドにする', '不足なら、エラーになります。片方が消えることはありません。'), ('TTL の時間が短いため、延ばす', 'TTL は項目の削除のしくみで、更新の競合とは関係がありません。'), ('ストリームを止める', '複製ができなくなります。')])]),

dict(skill='4.2.4', wrong='人が 42 の手順を実行する', right='切り替えを計画として実行する',
 need='大阪への切り替えを、決めた順番で、東京が使えなくても確実に行いたい',
 L=[('users', '担当者 6 人', '42 の手順'), ('ci-warn', '東京の画面', '開けない'), ('r53', 'DNS の変更', '手作業')], Lc=['2 時間 10 分', '順番の間違い'],
 R=[('ci-check', '承認 1 回', ''), ('arc', '⑤ リージョン切り替え', '大阪から実行'), ('ecs', '大阪', '')], Rc=['11 分', '東京に頼らない'],
 prob='訓練で、DNS を先に切り替えたため、書き込めないデータベースに 14 分間、注文が届いた',
 key='「複数のサービスの切り替えを、順番に、待機側から」→ ARC のリージョン切り替え',
 kw=('DB の昇格・増強・DNS を、まとめて切り替える', 'ARC のリージョン切り替え（計画）', 'AZ から逃がすだけならゾーンシフト'),
 story='データの複製がそろい、全体の切り替えの訓練を行いました。担当者 6 人が 42 の手順を分担しましたが、DNS の変更がデータベースの昇格より先になりました。また、手順の一部は、東京のコンソールを使う前提でした。',
 fig=dict(title='|DB・台数・DNS|の順に、大阪から実行する',
  groups=[('region', '東京', 0, 0, 0, 2), ('region2', '大阪', 1, 0, 4, 2)],
  nodes=dict(t=('ecs', '東京のアプリ', '止まっている', 0, 0), w=('cloudwatch', '大阪からの監視', '外から見る', 1, 0), h=('users', '承認', '責任者 2 人', 1, 1), p=('arc', '切り替えの計画', 'ARC', 2, 1), a=('aurora', 'Aurora', '書き込みに昇格', 3, 0), e=('ecs', 'ECS', '24 タスクへ', 3, 1), l=('lambda', 'キャッシュの準備', '独自の処理', 3, 2), r=('r53', 'Route 53', '行き先を大阪へ', 4, 1), g=('ci-doc', '実行の報告', 'かかった時間', 2, 2)),
  edges=[('w', 'h', 1, ''), ('h', 'p', 2, ''), ('p', 'a', 3, ''), ('p', 'e', None, ''), ('p', 'l', None, ''), ('e', 'r', 4, ''), ('p', 'g', 5, '')],
  steps=['東京の状態は、大阪や外の場所から監視します。東京の監視だけでは、一緒に止まります。', '切り替えは、データを失うことがあるため、人が承認します。', '計画が、データベースの昇格、サービスの増強、独自の処理を行います。', '準備ができたことを確かめてから、最後に Route 53 の行き先を変えます。', 'かかった時間が記録され、RTO と比べられます。']),
 code=dict(title='切り替えの|順番|を、計画に書く', sec='ARC リージョン切り替え ・ ワークフロー（JSON の抜粋）', cap='承認、昇格、増強、DNS の順に進む、大阪を有効にする計画', lang='json',
  src='''[ { "workflowTargetAction": "activate",
    "workflowTargetRegion": "ap-northeast-3",
    "steps": [
  { "name": "approve", "executionBlockType": "ManualApproval",
    "executionBlockConfiguration": { "executionApprovalConfig":
      { "approvalRole": "arn:aws:iam::111122223333:role/DrLead" } } },
  { "name": "db", "executionBlockType": "AuroraGlobalDatabase",
    "executionBlockConfiguration": { "globalAuroraConfig": {
      "behavior": "switchoverOnly",
      "ungraceful": { "ungraceful": "failover" },
      "globalClusterIdentifier": "orders",
      "databaseClusterArns": [ "...tokyo...", "...osaka..." ] } } },
  { "name": "app", "executionBlockType": "ECSServiceScaling",
    "executionBlockConfiguration": { "ecsCapacityIncreaseConfig": {
      "targetPercent": 100,
      "services": [ { "...": "tokyo" }, { "...": "osaka" } ] } } },
  { "name": "dns", "executionBlockType": "Route53HealthCheck",
    "executionBlockConfiguration": { "route53HealthCheckConfig":
      { "hostedZoneId": "Z0123", "recordName": "shop.example.com" } } }
] } ]''', marks=[(9, 'switchoverOnly', '東京が動いているときは、データを失わない切り替えにします。'), (10, 'ungraceful', '東京が使えないときは、最後の数秒を失う可能性があるフェイルオーバーにします。'), (17, 'dns', '必ず最後です。先に変えると、書き込めない所に注文が届きます。')]),
 table=dict(title='切り替えの道具を、|範囲と速さ|で選ぶ', cols=['場面', '選ぶもの', '特徴'], rows=[('複数の部品を順番に切り替える', 'ARC のリージョン切り替え', '待機側から実行できる'), ('DNS で、異常なら自動で別の場所へ', 'Route 53 のフェイルオーバー', 'TTL の分の遅れ'), ('固定の IP で、数十秒で別の場所へ', 'AWS Global Accelerator', 'DNS のキャッシュに影響されない'), ('スイッチのように確実に切り替える', 'ARC のルーティングコントロール', '5 リージョンのクラスター'), ('1 つの AZ から逃がす', 'ARC のゾーンシフト', 'ALB・NLB・ASG・EKS')], hi=0),
 quiz=[('Aurora Global Database・ECS・Route 53 を使うアプリを、別のリージョンに切り替える。順番を守り、人の承認を入れ、元のリージョンが使えなくても実行したい。開発は少なくしたい。どうするか。',
  [('ARC のリージョン切り替えで計画を作り、待機側のリージョンから実行する', '昇格・増強・DNS の部品が用意され、実行も待機側で行えます。'), ('元のリージョンの Step Functions に、手順を作る', '元のリージョンが止まると、実行できません。'), ('Route 53 のヘルスチェックだけで、DNS を自動で切り替える', 'データベースの昇格や増強を待たずに、要求が届きます。'), ('ARC のゾーンシフトを使う', '1 つの AZ から逃がすもので、リージョンの切り替えはできません。')]),
  ('世界中の端末が使うゲームのサーバーを、2 つのリージョンで動かしている。Route 53 のフェイルオーバーでは、一部の端末が古い IP を 1 時間以上使い続ける。どう直すか。',
  [('AWS Global Accelerator を前に置き、固定の IP のまま、正常なリージョンに送る', 'IP が変わらないため、端末の DNS のキャッシュに影響されません。'), ('TTL を 0 にする', 'TTL を守らない端末やリゾルバーには、効きません。'), ('CloudFront のキャッシュの時間を延ばす', 'ゲームの TCP・UDP の通信の行き先は、変わりません。'), ('ヘルスチェックの間隔を 10 秒にする', '異常に早く気付けますが、端末のキャッシュは残ります。')])]),

dict(skill='4.2.5', wrong='手順書の読み合わせで済ませる', right='実際に切り替えて測る',
 need='大阪への切り替えが、RTO と RPO を満たすことを、証拠つきで定期的に確かめたい',
 L=[('users', '読み合わせ', '年 1 回'), ('ci-doc', '「問題なし」', ''), ('ci-warn', '本当の障害', '4 時間')], Lc=['動くか分からない', '監査で証拠を出せない'],
 R=[('ci-list', '試験の計画', '四半期ごと'), ('resilience', '⑥ 切り替えの試験', '実際に実行'), ('ci-doc', '測った値', 'RTO 11 分')], Rc=['大阪で 1 日営業する', '結果を監査に出せる'],
 prob='読み合わせで「問題なし」だった手順が、実際の試験では、証明書がなく 50 分止まった',
 key='「災害対策の検証・証拠」→ 切り替えの試験を定期的に行い、RTO・RPO を測って記録する',
 kw=('災害対策の手順が動くかを、本番に近い形で確かめる', 'Resilience Hub の試験・DRS の訓練', '読み合わせは、最初の段階だけ'),
 story='切り替えの計画ができ、11 分で終わるようになりました。監査の担当者から、「実際に動くという証拠を出してください」と求められました。これまでの記録は、会議で手順書を読み合わせたことだけです。',
 fig=dict(title='|小さい試験から、本番の切り替え|へ進む',
  groups=[('acct', '共通の運用', 0, 0, 4, 2)],
  nodes=dict(a=('users', '読み合わせ', '毎月', 0, 0), b=('drs', '部品の試験', '復元・起動', 1, 0), c=('resilience', 'リージョンの分離', '東京を切り離す', 2, 0), d=('arc', '本番の切り替え', '年 2 回・1 日', 3, 0), s=('ci-warn', '中止の条件', 'アラーム', 2, 1), m=('cloudwatch', '時間を測る', '開始・再開', 3, 1), r=('ci-doc', '報告', 'S3 に保存', 4, 1), t=('ci-list', '直す課題', '期限つき', 3, 2), f=('ci-loop', '東京へ戻す', '戻しも試す', 4, 0)),
  edges=[('a', 'b', 1, ''), ('b', 'c', None, ''), ('c', 'd', 2, ''), ('s', 'c', 3, ''), ('d', 'm', None, ''), ('m', 'r', 4, ''), ('m', 't', None, ''), ('d', 'f', 5, '')],
  steps=['読み合わせの後に、控えからの復元やサーバーの起動など、部品ごとの試験をします。', '東京を切り離しても大阪だけで動くかを試してから、本番の切り替えに進みます。', 'アラームが鳴ったら、試験を止めます。', '止まった時刻と再開した時刻、失ったデータを測り、報告を保存します。', '大阪で 1 日営業した後、東京に戻す手順も試します。']),
 code=dict(title='|失ったデータ|を、数えて確かめる', sec='復旧の試験の確認 ・ Python', cap='試験の直前まで書き続けた印を、大阪で数えるもの', lang='python',
  src='''def measure(run_id, tokyo_log, osaka_db):
    # 東京で成功と返った書き込みの記録（別の場所に保存）
    sent = {r["seq"]: r["at"] for r in tokyo_log if r["ok"]}
    # 切り替えの後に、大阪に残っている印
    kept = {row.seq for row in osaka_db.query(
        "SELECT seq FROM dr_marker WHERE run_id = %s", run_id)}

    lost = sorted(set(sent) - kept)
    stopped = max(sent.values())
    resumed = osaka_db.first_write_time(run_id)
    return {
        "rto_sec": (resumed - stopped).total_seconds(),
        "rpo_sec": (stopped - sent[lost[0]]).total_seconds()
                   if lost else 0,
        "lost_rows": len(lost),
    }''', marks=[(3, 'ok', '「成功」と返したものだけを数えます。'), (8, 'lost', '東京で成功したのに、大阪にないものです。'), (12, 'rto_sec', '画面の操作ではなく、書き込みが再開した時刻で測ります。')]),
 table=dict(title='試験は、|影響の小さいもの|から進める', cols=['段階', '内容', '頻度', '本番への影響'], rows=[('読み合わせ', '手順と担当を確かめる', '毎月', 'なし'), ('部品の試験', '控えの復元・DRS の訓練', '毎月', 'なし'), ('分離の試験', '大阪だけで動くかを見る', '四半期', '小さい'), ('本番の切り替え', '大阪で実際に営業する', '年 2 回', '数分の停止'), ('抜き打ち', '担当者に知らせずに行う', '慣れてから', '数分の停止')], hi=3),
 quiz=[('金融の規制で、災害対策が目標の時間を満たすことを、年 2 回、証拠つきで示す必要がある。本番の複製を止めず、サーバー 60 台の復旧も確かめたい。どうするか。',
  [('DRS の訓練で復旧プランを実行し、切り替えの試験の開始と再開の時刻、失ったデータを記録して保存する', '訓練は複製を止めず、測った値が証拠になります。'), ('手順書に、責任者の署名をもらう', '実際に動く証拠になりません。'), ('RTO の計算の値を、設計書に書く', '測った値ではありません。'), ('本番の複製を止め、東京のサーバーを起動し直す', '別の場所での復旧の確認にならず、試験の間の備えもなくなります。')]),
  ('大阪への切り替えの試験は成功したが、3 週間後に東京に戻すと、大阪で受けた注文が東京に入っていなかった。どの準備が足りなかったか。',
  [('戻す前に、大阪から東京への逆向きの複製を作り、追い付いたことを確かめる手順', '戻す手順も、切り替えと同じように設計と試験が必要です。'), ('大阪のサーバーの数', '注文は大阪で受けられており、原因ではありません。'), ('Route 53 の TTL', '行き先が変わる速さで、データの欠けとは関係がありません。'), ('東京の AZ の数', 'データの向きの問題は、解決しません。')])]),

dict(skill='4.2.6', wrong='1 つの大きなクラスターに集める', right='同じ構成の 2 つに分ける',
 need='EKS と ECS のアプリを、クラスターやリージョンの障害でも続け、更新も安全にしたい',
 L=[('eks', '1 つのクラスター', '東京'), ('ci-warn', '更新の失敗', ''), ('ci-warn', '全部が停止', '')], Lc=['影響が全アプリに及ぶ', '同じものを作り直せない'],
 R=[('git', 'Git', '構成の正本'), ('eks', '⑦ 東京・大阪', '同じ構成'), ('r53', '行き先', '')], Rc=['片方ずつ更新できる', '状態は外の DB に置く'],
 prob='EKS のアドオンの更新に失敗し、配送の 14 のサービスが 3 時間、すべて止まった',
 key='「クラスターの障害にも備える」→ 複数のクラスターを Git から同じ構成にし、入口で切り替える',
 kw=('複数の EKS を、同じ構成に保つ', 'GitOps（Argo CD）＋ 入口の切り替え', '状態は、クラスターの外のデータベースに'),
 story='切り替えの試験も定着しました。最後は、加工会社が持ち込んだ EKS です。配送の 14 のサービスが、東京の 1 つのクラスターで動いています。先週、アドオンの更新で名前解決が壊れ、全部が 3 時間止まりました。',
 fig=dict(title='|構成は Git、状態は外|に置き、2 つで動かす',
  groups=[('region', '東京', 2, 0, 3, 0), ('region2', '大阪', 2, 2, 3, 2)],
  nodes=dict(u=('users', '配送の端末', '', 0, 1), r=('ga', 'Global Accelerator', '固定の IP', 1, 1), g=('git', 'Git → 東京', '構成の正本', 1, 0), h=('git', 'Git → 大阪', '同じ内容', 1, 2), a=('eks', 'EKS 東京', '14 サービス', 2, 0), b=('eks', 'EKS 大阪', '同じ 14', 2, 2), da=('aurora', 'Aurora', '書き込み', 3, 0), db=('aurora', 'Aurora', '複製', 3, 2), e=('ecr', '② ECR', '両方に複製', 4, 1)),
  edges=[('g', 'a', 1, ''), ('h', 'b', None, ''), ('da', 'db', 3, ''), ('a', 'da', None, ''), ('b', 'db', None, ''), ('u', 'r', 4, ''), ('r', 'a', None, ''), ('r', 'b', None, '')],
  steps=['Git の内容を、2 つのクラスターに自動で入れます。手での変更は、元に戻します。', 'イメージは、両方のリージョンの ECR に置きます。', '注文などの状態は、クラスターの外のデータベースに置き、複製します。', '端末は固定の IP に接続し、正常なクラスターに送られます。', '更新は、片方の要求を止めてから行い、確かめた後にもう片方を更新します。']),
 code=dict(title='2 つのクラスターに、|同じアプリ|を配る', sec='Argo CD ・ ApplicationSet', cap='登録されたすべてのクラスターに、Git の内容を入れ続けるもの', lang='yaml',
  src='''apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata: { name: haiso, namespace: argocd }
spec:
  generators:
    - clusters:
        selector: { matchLabels: { app: haiso } }
  template:
    metadata: { name: "haiso-{{name}}" }
    spec:
      project: logistics
      source:
        repoURL: https://git.example.com/haiso.git
        targetRevision: main
        path: "overlays/{{metadata.labels.region}}"
      destination: { server: "{{server}}", namespace: haiso }
      syncPolicy:
        automated: { prune: true, selfHeal: true }''', marks=[(7, 'matchLabels', '印のあるクラスターすべてが対象です。3 つ目を足しても、同じ構成になります。'), (15, 'overlays', '台数や接続先など、リージョンごとの違いだけを分けます。'), (18, 'selfHeal', '手で変えられた設定を、Git の内容に戻します。')]),
 table=dict(title='コンテナの構成は、|止めたくない範囲|で決める', cols=['備える障害', '構成', '注意'], rows=[('コンテナ・ノード', '複数のタスク・自動の入れ替え', '1 つだけで動かさない'), ('AZ', '3 AZ に広げ、ゾーンシフトを有効に', '残りの AZ に余力を持つ'), ('クラスターの更新', '同じリージョンに 2 つ、片方ずつ更新', '入口の重みで移す'), ('リージョン', '別のリージョンに同じ構成', 'イメージ・シークレットも複製'), ('誤った削除', 'AWS Backup で EKS を控える', '状態とボリュームも')], hi=3),
 quiz=[('東京と大阪の EKS クラスターで同じアプリを動かし、設定の違いが出ないようにしたい。リージョンの障害では、端末の設定を変えずに、残りのクラスターで続けたい。どうするか。',
  [('Git を正本にした GitOps で両方に配り、AWS Global Accelerator で正常な方へ送る', '構成が自動でそろい、固定の IP のまま行き先が変わります。'), ('kubectl で、両方に手で適用する', '適用の忘れで、違いが生まれます。'), ('1 つのクラスターのノードを、東京と大阪に置く', 'EKS のクラスターは、1 つのリージョンの中で動きます。'), ('クラスターを、障害のときに手で作る', '数十分以上かかり、手順の間違いも起こります。')]),
  ('大阪の ECS に切り替えたところ、タスクが「イメージを取得できない」と出て起動しない。イメージは、東京の ECR にだけある。どう直すか。',
  [('ECR のレプリケーションで大阪にも送り、大阪のタスク定義は大阪の ECR を指すようにする', '東京が止まっても、大阪だけでイメージを取得できます。'), ('東京の ECR への VPC エンドポイントを作る', '東京が止まると、取得できません。'), ('タスクのメモリを増やす', 'イメージの取得とは関係がありません。'), ('大阪の開発者の端末から、障害のときに送る', '復旧の時間が延び、同じイメージである保証もありません。')])]),
]
SERVICES = [('drs', 'AWS Elastic Disaster Recovery', 'サーバーを数秒の遅れで複製し、必要なときに起動'), ('resilience', 'AWS Resilience Hub', '目標を満たすかを評価し、試験する'), ('arc', 'ARC・Route 53', '切り替えの計画と、行き先の変更'), ('ga', 'AWS Global Accelerator', '固定の IP のまま、正常な場所へ送る'), ('aurora', 'Aurora Global Database', '約 1 秒の遅れで、別のリージョンへ'), ('dynamodb', 'DynamoDB グローバルテーブル', '両方で書き込み、強い整合性も選べる'), ('ssm', 'Systems Manager Automation', '復旧の手順を、ランブックで実行'), ('eks', 'Amazon EKS・Amazon ECS', '同じ構成のクラスターを、2 つ以上動かす')]
SOURCES = [D + x for x in ('whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html|災害対策の 4 つの方式', 'drs/latest/userguide/what-is-drs.html|AWS Elastic Disaster Recovery の概要', 'resilience-hub/latest/userguide/what-is.html|AWS Resilience Hub の概要', 'r53recovery/latest/dg/region-switch-plans.html|ARC：リージョン切り替え', 'r53recovery/latest/dg/working-with-rs-execution-blocks.html|ARC：計画の部品', 'AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html|Aurora Global Database の切り替え', 'amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html|DynamoDB グローバルテーブルの整合性', 'prescriptive-guidance/latest/strategy-database-disaster-recovery/choosing-database.html|RTO・RPO とデータベースの選び方')] + ['https://aws.amazon.com/blogs/aws/introducing-the-next-generation-of-aws-resilience-hub-for-generative-ai-based-sre-resilience-journey/|次世代の AWS Resilience Hub', 'https://aws.amazon.com/about-aws/whats-new/2026/08/elastic-disaster-recovery-plans/|DRS：復旧プラン']
