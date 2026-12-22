# -*- coding: utf-8 -*-
"""DOP-C02 分野3 その3（タスク 3.3：RTO と RPO を満たす自動の復旧）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-3c', task='3.3', title='自動の復旧', part_title='分野3 その3', task_ja='RTO と RPO の要件を満たす、自動の復旧のしくみを実装する',
 hero=('バックアップより、', '復旧を確かめる'), hero_sub='AWS Backup・Amazon Aurora・Amazon S3・AWS FIS・Amazon Application Recovery Controller・AWS Systems Manager・Elastic Load Balancing',
 intro='量が 10 倍になっても、応答は保てるようになりました。最後は、壊れた後です。みなと商店グループには毎晩のバックアップがありますが、最後に復元したのは 2 年前でした。このデッキでは、方式の選び方、バックアップ、データの巻き戻し、フェイルオーバーの試験、予備のリージョンの保ち方、入口からの復旧を扱います。',
 how_title='復旧は、|決める・備える・試す|の順に作る',
 how=[('1. 決める', 'blue', 'ci-doc:RTO・RPO|業務ごと -> ci-list:方式|4 つから', ['戻すまでの時間を決めます。', '失ってよいデータの量を決めます。', '満たす中で、いちばん安い方式を選びます。']),
      ('2. 備える', 'purple', 'backup:写し|別の場所 -> cfn:環境|コード', ['写しは、別のリージョンとアカウントに置きます。', '環境は、コードで作り直せるようにします。', '消せない場所にも、1 つ置きます。']),
      ('3. 試す', 'green', 'fis:障害|起こす -> cloudwatch:実測|目標と比べる', ['本当に戻るかを、自動で試します。', 'かかった時間を測ります。', '手順の足りない所を直します。'])],
 how_note='RPO は「どのくらい前のデータに戻るか」、RTO は「どのくらいで戻るか」です。問題文の「分」「時間」がどちらを指すかを、先に読み分けます。費用が最小と書かれていれば、要件を満たす中で、いちばん動かす物の少ない方式です。',
 goal='戻す手順を、毎週試している', back='7 の間違いを直した構成',
 zones=[('東京（本番）', 'blue', 1, ['⑦alb:入口|壊れた後ろを外す', '④aurora:データ|自動の昇格', '③ci-loop:巻き戻し|秒の単位']),
        ('復旧のしくみ', 'purple', 1, ['⑤arc:切り替えの計画|順番と承認', '②backup:AWS Backup|消せない写し', '①ci-list:方式|業務ごと']),
        ('大阪（予備）', 'green', 1, ['⑥cfn:同じ環境|小さく動かす', '②backup:写し|別のアカウント', '③ci-check:復元テスト|毎週'])],
 links=['a>d', 'd>g', 'b>e', 'e>h'],
 goal_note='みなと商店グループの復旧のしくみの完成図です。左が本番、右が大阪の予備です。番号は、このあとのケースの番号と同じです。',
 closing=('試していない復旧は、', '計画でしかない'),
 rules=[('RTO と RPO を、先に数字にする', '方式は、数字から選ぶ'), ('複製は、バックアップの代わりにならない', '間違った削除も、すぐに複製される'), ('復元まで行って、初めて成功とする', 'かかった時間を測り、目標と比べる')],
 next='次は「分野4 その1・ログとメトリクスの収集」（タスク 4.1）',
 terms={'バックアップと復元': '写しだけを置き、障害の後に環境を作って戻す方式', 'パイロットライト': 'データの複製だけを動かし、アプリは止めておく方式', 'ウォームスタンバイ': '同じ環境を、小さい規模で動かしておく方式', 'アクティブ／アクティブ': '複数のリージョンで、いつも要求を受ける方式', 'PITR': 'ポイントインタイムリカバリ。決めた範囲の、好きな時点に戻す機能', 'ボールト': 'AWS Backup で、写しを入れる保管庫', 'ボールトロック': '決めた期間、だれも写しを消せなくする設定', 'ゲームデイ': '障害を実際に起こし、人としくみの動きを試す日', 'フェイルバック': '予備から、元の場所に戻すこと', '停止条件': '実験の影響が大きくなったとき、FIS が自動で止める条件'})
CASES = [
dict(skill='3.3.K1 3.3.K2', wrong='全部を同じ方式で備える', right='RTO と RPO で方式を選ぶ',
 need='業務ごとの要件を満たす中で、いちばん費用の小さい備えを選びたい',
 L=[('backup', '全部、毎晩の写し', ''), ('ci-warn', '注文に 9 時間', ''), ('ec2', '掲示板は待機 2 倍', '')], Lc=['足りない業務と余る業務', '根拠がない'],
 R=[('ci-list', '① 業務の一覧', '数字'), ('ecs', '注文', '小さく動かす'), ('backup', '掲示板', '写しだけ')], Rc=['4 つの方式から選ぶ', '費用は 0.8 倍'],
 prob='注文も掲示板も毎晩のバックアップだけで、訓練では注文を戻すのに 9 時間かかり、目標の 15 分に届かなかった',
 key='「RTO・RPO・費用の最小」→ 満たす中で、いちばん動かす物の少ない方式（写し → 種火 → 小さく稼働 → 両方稼働）',
 kw=('RPO は数分、RTO は 1 時間。費用は抑える', 'パイロットライト（データは複製、アプリは停止）', 'RTO が数分なら、ウォームスタンバイ'),
 story='可用性の目標を決めたとき、注文は「リージョンの障害でも 15 分で再開」としました。今回、本当に戻せるかを訓練すると、9 時間かかりました。どの業務も同じ「毎晩のバックアップ」だったからです。',
 fig=dict(title='|左ほど安く、右ほど速い|',
  groups=[('n', 'バックアップと復元', 0, 0, 0, 2), ('n', 'パイロットライト', 1, 0, 1, 2), ('n', 'ウォームスタンバイ', 2, 0, 3, 2), ('n', '両方で稼働', 4, 0, 4, 2)],
  nodes=dict(b1=('ci-chat', '掲示板', 'RTO 24 時間', 0, 0), b2=('backup', '写し', '', 0, 1), b3=('cfn', '環境はコード', '', 0, 2), p1=('ecs', '在庫', 'RTO 1 時間', 1, 0), p2=('aurora', 'DB は複製中', '', 1, 1), p3=('ci-warn', 'アプリは 0 台', '', 1, 2), w1=('ecs', '注文', 'RTO 15 分', 2, 0), w2=('aurora', 'DB は複製中', '', 2, 1), w3=('ecs', 'アプリは 1 割', '', 2, 2), wx=('autoscaling', '切替で 10 倍に', '', 3, 2), a1=('users', 'カート', 'RTO ほぼ 0', 4, 0), a2=('dynamodb', '両方で書く', '', 4, 1), a3=('ecs', '両方で受ける', '', 4, 2)),
  edges=[('b1', 'b2', 1, ''), ('b2', 'b3', None, ''), ('p1', 'p2', 2, ''), ('p2', 'p3', None, ''), ('w1', 'w2', 3, ''), ('w2', 'w3', None, ''), ('w3', 'wx', None, ''), ('a1', 'a2', 4, ''), ('a2', 'a3', None, '')],
  steps=['写しとコードだけを置きます。障害の後に、環境から作ります。', 'データは複製し続け、アプリは止めておきます。切り替えのときに起動します。', '小さい規模で、いつも動かします。要求を受けられるので、増やすだけです。', '両方のリージョンで、いつも受けます。費用と難しさは、いちばん大きくなります。']),
 code=dict(title='要件から、|方式|を選ぶ', sec='Python ・ 業務の一覧の確認', cap='RTO と RPO から、いちばん安い方式を選ぶもの（時間は社内の実測）', lang='python',
  src='''# 方式: (実測の RTO 分, 実測の RPO 分, 費用の倍率)
WAYS = [
    ("backup",       540, 1440, 0.05),
    ("pilot-light",   45,    1, 0.20),
    ("warm-standby",   8,    1, 0.45),
    ("active-active",  1,    1, 1.10),
]

def choose(rto, rpo):
    ok = [w for w in WAYS if w[1] <= rto and w[2] <= rpo]
    return min(ok, key=lambda w: w[3]) if ok else None

NEEDS = {
    "注文":   (15, 5),
    "在庫":   (60, 5),
    "掲示板": (1440, 1440),
}
for name, (rto, rpo) in NEEDS.items():
    print(name, choose(rto, rpo))
# 注文 warm-standby / 在庫 pilot-light / 掲示板 backup''', marks=[(3, '540', '訓練で測った時間を使います。見積もりだけでは決めません。'), (10, 'if w[1]', 'RTO と RPO の両方を満たすものだけを残します。'), (11, 'min', '残った中で、費用がいちばん小さいものを選びます。')]),
 table=dict(title='4 つの方式を、|待機の量|で比べる', cols=['方式', '予備で動く物', 'RTO の目安', 'RPO の目安'], rows=[('バックアップと復元', 'なし', '数時間', '数時間'), ('パイロットライト', 'データの複製', '数十分', '数分'), ('ウォームスタンバイ', '全部を小さく', '数分', '秒〜分'), ('アクティブ／アクティブ', '全部', 'ほぼ 0', 'ほぼ 0')], hi=2),
 quiz=[('東京の Web システムを、リージョンの障害のとき、大阪で再開したい。RPO は 5 分、RTO は 1 時間である。待機の費用は、できるだけ小さくする。どうするか。',
  [('データベースを大阪に複製し続け、アプリはコードと AMI だけを用意して、切り替えのときに起動する', 'パイロットライトです。5 分と 1 時間を満たし、待機の費用も小さくなります。'), ('毎晩のスナップショットを、大阪にコピーする', '最大で 1 日分を失います。'), ('大阪でも、同じ台数をいつも動かす', '満たしますが、費用が大きくなります。'), ('東京の 3 つの AZ に広げる', 'リージョンの障害には、備えられません。')]),
  ('要件は「失ってよいデータは 1 時間分、再開は翌日でよい」である。S3 と RDS を使う。いちばん費用の小さい方式はどれか。',
  [('1 時間に 1 回以上の写しを別のリージョンに置き、障害の後に復元する', 'RPO 1 時間、RTO 1 日なら、写しと復元で足ります。'), ('ウォームスタンバイ', '数分で戻せますが、いつも動かす費用がかかります。'), ('パイロットライトで、データベースの複製を動かす', '満たしますが、複製の費用が余分です。'), ('1 日 1 回の写しを置く', '最大で 24 時間分を失い、RPO を満たしません。')])]),

dict(skill='3.3.2 3.3.K2', wrong='同じアカウントに写しを置く', right='別の場所で消せなくする',
 need='本番のアカウントが乗っ取られても、消えない写しから戻せるようにしたい',
 L=[('backup', '写し', '同じアカウント'), ('users', '攻撃者', '管理者の鍵'), ('ci-warn', '写しも削除', '')], Lc=['東京だけ', '対象の漏れ 34 個'],
 R=[('orgs', '② 組織の計画', 'タグで対象'), ('backup', '大阪・別アカウント', ''), ('ci-key', '消せない保管庫', '')], Rc=['対象の漏れ 0', '管理者でも消せない'],
 prob='侵入の訓練で、本番の管理者の権限を取られると、データベースも、同じアカウントの写しも、3 分で全部消せると分かった',
 key='「ランサムウェア・消せない・別のアカウント」→ AWS Backup のクロスアカウントコピー ＋ ボールトロック（論理エアギャップ保管庫）',
 kw=('組織の全アカウントで、バックアップの決まりをそろえる', 'AWS Organizations のバックアップポリシー', 'ルートも消せないのは、ボールトロックのコンプライアンスモード'),
 story='方式が決まり、掲示板は「写しだけ」になりました。では、その写しは安全でしょうか。セキュリティのチームが訓練をすると、本番の管理者の鍵で、データベースも写しも、3 分で全部消せました。写しが、同じ場所にあったからです。',
 fig=dict(title='|別のアカウントの、消せない場所|に写す',
  groups=[('acct2', '本番（東京）', 0, 0, 2, 2), ('acct', 'バックアップ用（大阪）', 3, 0, 4, 2)],
  nodes=dict(o=('orgs', 'バックアップポリシー', '組織で 1 つ', 0, 0), r=('aurora', 'DB・表・ファイル', 'backup=gold', 0, 1), p=('backup', '計画', '1 時間ごと', 1, 1), v=('backup', '保管庫', '35 日', 2, 1), g=('guardduty', '写しの検査', 'マルウェア', 2, 2), c=('backup', 'コピーの保管庫', '', 3, 1), a=('ci-key', '論理エアギャップ', '消せない・共有できる', 4, 1), k=('kms', '別のキー', '', 3, 0), m=('ci-check', '複数人の承認', '', 4, 0), t=('ec2', '復元のアカウント', 'きれいな場所', 4, 2), n=('config', '対象の漏れ', '', 1, 2)),
  edges=[('o', 'r', None, ''), ('r', 'p', 1, ''), ('p', 'v', 2, ''), ('p', 'n', None, ''), ('v', 'g', None, ''), ('v', 'c', 3, ''), ('c', 'k', None, ''), ('c', 'a', 4, ''), ('a', 'm', None, ''), ('a', 't', 5, '')],
  steps=['タグの付いたリソースを、自動で対象にします。', '決めた間隔で、写しを取ります。', '大阪の、別のアカウントにコピーします。', '1 つは、期限まで消せない保管庫に置きます。', '乗っ取られたときは、きれいなアカウントに共有して戻します。']),
 code=dict(title='|写しの計画とコピー先|を書く', sec='AWS CloudFormation ・ AWS Backup', cap='1 時間ごとに取り、大阪の別のアカウントにも置くもの', lang='yaml',
  src='''Gold:
  Type: AWS::Backup::BackupPlan
  Properties:
    BackupPlan:
      BackupPlanName: gold
      BackupPlanRule:
        - RuleName: hourly
          TargetBackupVault: !Ref Vault
          ScheduleExpression: cron(0 * * * ? *)
          EnableContinuousBackup: true
          Lifecycle: { DeleteAfterDays: 35 }
          CopyActions:
            - DestinationBackupVaultArn: !Ref OsakaAirGapVaultArn
              Lifecycle: { DeleteAfterDays: 35 }
GoldTargets:
  Type: AWS::Backup::BackupSelection
  Properties:
    BackupPlanId: !Ref Gold
    BackupSelection: { SelectionName: gold, IamRoleArn: !Ref Role,
      ListOfTags: [ { ConditionType: STRINGEQUALS,''' + '\n        ConditionKey: backup, ConditionValue: gold } ] }', marks=[(10, 'Continuous', '対応するサービスでは、35 日以内の好きな時点にも戻せます。'), (13, 'AirGap', 'コピー先は、別のアカウントの消せない保管庫です。'), (20, 'ListOfTags', '名前で選びません。タグが付けば、新しい物も対象です。')]),
 table=dict(title='写しを守るしくみを、|防ぎたいこと|で選ぶ', cols=['防ぎたいこと', 'しくみ', '強さ'], rows=[('リージョンの障害', 'クロスリージョンコピー', '別の場所'), ('アカウントの乗っ取り', 'クロスアカウントコピー', '別の権限'), ('管理者による削除', 'ボールトロック（ガバナンス）', '権限があれば外せる'), ('ルートも含む削除', 'ボールトロック（コンプライアンス）', 'だれも外せない'), ('S3 のオブジェクトの上書き', 'バージョニング ＋ オブジェクトロック', '版ごとに守る')], hi=3),
 quiz=[('規制により、バックアップを 7 年間、ルートユーザーを含むだれにも消せないようにする。対象は RDS・EBS・EFS である。どうするか。',
  [('AWS Backup のボールトロックを、コンプライアンスモードで設定する', '猶予の期間が過ぎると、だれも変えられません。'), ('ボールトロックを、ガバナンスモードで設定する', '権限のある人は、外せます。'), ('ボールトのアクセスポリシーで、削除を拒否する', 'ポリシーを変えられる人は、消せます。'), ('IAM で、担当者の削除の権限を外す', 'ルートや管理者は、消せます。')]),
  ('大阪の別のアカウントへ、暗号化した EBS のバックアップをコピーすると失敗する。元は、AWS マネージドキー（aws/ebs）で暗号化されている。どうするか。',
  [('カスタマーマネージドキーで暗号化し直し、コピー先のアカウントに、キーの利用を許可する', 'AWS マネージドキーは、キーポリシーを変えられず、別のアカウントに共有できません。'), ('コピー先に、同じ名前のキーを作る', '名前が同じでも、別のキーです。'), ('aws/ebs のキーポリシーを書き換える', 'AWS マネージドキーのポリシーは、変えられません。'), ('バックアップの暗号化を外す', '暗号化したボリュームの写しは、暗号化を外せません。')])]),

dict(skill='3.3.K3', wrong='複製があるので安心する', right='壊れる前の時点に戻す',
 need='間違った更新でデータが壊れたとき、ほかの注文を失わず、壊れた分だけを戻したい',
 L=[('users', '誤った更新', '14:03'), ('aurora', '大阪にも複製', '1 秒後'), ('ci-warn', '昨晩に戻す', '')], Lc=['14 時間分を失う', '復元の練習なし'],
 R=[('ci-loop', '③ 時点の復元', '14:02'), ('ci-search', '差を取り出す', ''), ('ci-check', '毎週の復元テスト', '')], Rc=['失う注文なし', '41 分で完了'],
 prob='価格を直すつもりの更新で 8 万件が 0 円になり、1 秒後には大阪の複製も同じ値になった',
 key='「誤った削除・更新から戻す」→ PITR で別の環境に戻し、差だけを書き戻す（複製では戻せない）',
 kw=('Aurora MySQL で、同じクラスターを数時間前に巻き戻す', 'バックトラック（Aurora MySQL だけ・先に有効化）', 'DynamoDB の PITR は、新しい表に戻る'),
 story='写しを、消せない場所に置きました。次の月、別の事故が起きます。14 時 3 分、担当者が価格の更新で条件を書き忘れ、8 万件が 0 円になりました。大阪の複製を見ると、もう同じ 0 円でした。複製は、間違いも正確に写します。',
 fig=dict(title='|別の場所に戻し|、差だけを書き戻す',
  groups=[('acct2', '本番', 0, 0, 1, 2), ('acct', '復元のアカウント', 2, 0, 4, 2)],
  nodes=dict(x=('ci-warn', '誤った更新', '14:03', 0, 0), d=('aurora', '本番の DB', '', 0, 1), l=('ci-list', '更新の記録', '時刻を特定', 1, 0), p=('backup', '連続の写し', '35 日', 1, 1), s=('ci-tool', '画面を止める', '価格の表示だけ', 0, 2), r=('aurora', '14:02 の DB', '新しいクラスター', 2, 1), q=('ci-search', '差の取り出し', '8 万件', 3, 1), a=('ci-check', '件数と金額', '2 人で確認', 4, 1), b=('ci-loop', '本番へ書き戻す', '', 3, 2), t=('backup', '復元テスト', '毎週・自動', 2, 0), m=('cloudwatch', 'かかった時間', '', 3, 0)),
  edges=[('x', 'd', None, 'bad'), ('d', 'p', None, ''), ('d', 's', 1, ''), ('l', 'p', 2, ''), ('p', 'r', 3, ''), ('r', 'q', 4, ''), ('q', 'a', None, ''), ('q', 'b', 5, ''), ('t', 'm', None, ''), ('r', 't', None, 'dash')],
  steps=['まず、影響のある画面だけを止めます。注文の受け付けは続けます。', '記録から、壊れた時刻を分の単位で決めます。', '壊れる 1 分前の状態で、新しいクラスターを作ります。本番は上書きしません。', '本番と比べ、壊れた 8 万件だけを取り出します。', '確かめてから、書き戻します。その後の注文は、残ります。']),
 code=dict(title='|壊れる前の時点|に、別に戻す', sec='AWS CLI ・ Aurora と AWS Backup', cap='14:02 の状態を作り、毎週の復元テストも決めるもの', lang='bash',
  src='''# 1. 14:02（日本時間）の状態で、新しいクラスターを作る
aws rds restore-db-cluster-to-point-in-time \\
  --source-db-cluster-identifier shop \\
  --db-cluster-identifier shop-1402 \\
  --restore-to-time 2026-12-22T05:02:00Z \\
  --db-subnet-group-name restore --vpc-security-group-ids "$SG"
aws rds create-db-instance --db-cluster-identifier shop-1402 \\
  --db-instance-identifier shop-1402-1 \\
  --engine aurora-mysql --db-instance-class db.r8g.large

# 2. 毎週、最新の写しから復元できるかを自動で試す
aws backup create-restore-testing-plan --restore-testing-plan '{
  "RestoreTestingPlanName": "weekly",
  "ScheduleExpression": "cron(0 18 ? * SUN *)",
  "StartWindowHours": 1,
  "RecoveryPointSelection": {
    "Algorithm": "LATEST_WITHIN_WINDOW",
    "RecoveryPointTypes": ["SNAPSHOT", "CONTINUOUS"],
    "IncludeVaults": ["*"], "SelectionWindowDays": 7 } }' ''', marks=[(4, 'shop-1402', '本番とは別の名前です。上書きではなく、新しく作ります。'), (5, '05:02', '時刻は UTC です。壊れた 14:03 の 1 分前です。'), (12, 'restore-testing', '復元し、時間を記録し、終わったら自動で消します。中身の確認は、自分の関数でも足せます。')]),
 table=dict(title='データの戻し方を、|サービス|で確かめる', cols=['サービス', '戻し方', '戻る場所'], rows=[('RDS・Aurora', 'PITR（最長 35 日）', '新しい DB'), ('Aurora MySQL', 'バックトラック（最長 72 時間）', '同じクラスター'), ('DynamoDB', 'PITR（1〜35 日）', '新しい表'), ('S3', 'バージョニング・Backup の PITR', '同じバケットか別'), ('EBS・EFS', 'スナップショット・Backup', '新しいボリューム')], hi=0),
 quiz=[('DynamoDB のグローバルテーブルで、バグのあるアプリが 1 時間、間違った値を書いた。2 つのリージョンの両方が間違っている。どうするか。',
  [('PITR で、書き始める前の時点の新しい表を作り、壊れた項目だけを書き戻す', '複製は間違いも写すので、時点の復元が要ります。'), ('もう片方のリージョンの表に切り替える', '同じ間違いが、もう複製されています。'), ('DAX のキャッシュから戻す', 'キャッシュは、正しい過去の値の保管場所ではありません。'), ('オンデマンドに変える', '容量の方式で、値は戻りません。')]),
  ('RDS を PITR で戻したが、アプリは古い（壊れた）データを読み続けている。復元は成功と表示されている。なぜか。',
  [('復元は新しい DB インスタンスを作るので、アプリの接続先が元のままである', '接続先を変えるか、名前を付け替えます。'), ('復元の反映に、24 時間かかる', '新しいインスタンスは、使えるようになった時点で正しい値です。'), ('マルチ AZ の予備から読んでいる', 'マルチ AZ の DB インスタンスの予備は、読めません。'), ('復元の後に、暗号化が要る', '暗号化は、読む値に関係しません。')])]),

dict(skill='3.3.1', wrong='切り替わるはずと考える', right='実際に落として測る',
 need='マルチ AZ の切り替えが、アプリまで含めて目標の時間で終わることを確かめたい',
 L=[('aurora', 'マルチ AZ', '設定ずみ'), ('users', '試したことなし', ''), ('ci-warn', 'アプリは 11 分', '')], Lc=['画面の設定だけ確認', '接続が残る'],
 R=[('fis', '④ 実験', '主を落とす'), ('cloudwatch', '停止の条件', ''), ('ci-check', '28 秒', '目標 60 秒')], Rc=['毎週、検証で', '月 1 回、本番で'],
 prob='マルチ AZ は有効だったが、初めての本番の切り替えで、アプリが古い接続を使い続け、11 分間エラーが出た',
 key='「マルチ AZ の切り替えを試す」→ 再起動 with フェイルオーバー、または FIS（停止条件つき）',
 kw=('RDS のマルチ AZ が、本当に切り替わるかを確かめたい', 'reboot-db-instance --force-failover', 'Aurora は failover-db-cluster。くり返すなら FIS'),
 story='データの巻き戻しは、毎週試すようになりました。では、切り替えはどうでしょう。半年前にマルチ AZ にしたとき、担当者は設定の画面だけを確かめていました。本番で初めて切り替わった日、データベースは 30 秒で戻り、アプリは 11 分戻りませんでした。',
 fig=dict(title='|影響の範囲を決めて|から落とす',
  groups=[('n', '実験', 0, 0, 1, 2), ('vpc', '注文のシステム', 2, 0, 4, 2)],
  nodes=dict(p=('codepipeline', '毎週の実行', '', 0, 1), f=('fis', 'FIS', '主を落とす', 1, 1), h=('ci-doc', '仮説', '60 秒で戻る', 0, 0), s=('cloudwatch', '停止の条件', 'エラー 5% が 3 分', 1, 0), l=('ci-loop', '本物に近い負荷', '', 2, 0), a=('ecs', 'アプリ', '接続を作り直す', 2, 1), w=('aurora', '主', '落とす', 3, 1), r=('aurora', '予備', '昇格', 4, 1), m=('cloudwatch', '実測', '28 秒', 3, 0), t=('ci-list', '直す項目', '接続の設定', 4, 0), rp=('ci-file', '結果の記録', '', 1, 2)),
  edges=[('h', 'p', None, ''), ('p', 'f', 1, ''), ('s', 'f', 2, ''), ('l', 'a', None, ''), ('f', 'a', None, ''), ('a', 'w', 3, 'bad'), ('w', 'r', 4, ''), ('w', 'm', 5, ''), ('m', 't', None, ''), ('f', 'rp', None, '')],
  steps=['「60 秒以内に戻る」という仮説を立て、毎週動かします。', '影響が大きくなったら、自動で止める条件を付けます。', '負荷をかけながら、主のデータベースを落とします。', '予備が昇格します。アプリが、つなぎ直せるかを見ます。', '落としてから、注文が成功するまでの時間を測ります。']),
 code=dict(title='|落とす・止める|を定義する', sec='AWS CloudFormation ・ AWS FIS', cap='Aurora の主を切り替え、エラーが増えたら止めるもの', lang='yaml',
  src='''FailoverTest:
  Type: AWS::FIS::ExperimentTemplate
  Properties:
    Description: "Aurora の切り替えで、注文が 60 秒以内に戻る"
    RoleArn: !GetAtt FisRole.Arn
    Targets:
      Db:
        ResourceType: aws:rds:cluster
        ResourceTags: { fis: allowed }
        SelectionMode: ALL
    Actions:
      Failover:
        ActionId: aws:rds:failover-db-cluster
        Targets: { Clusters: Db }
    StopConditions:
      - Source: aws:cloudwatch:alarm
        Value: !GetAtt OrderErrorAlarm.Arn
    LogConfiguration: { LogSchemaVersion: 2,
      CloudWatchLogsConfiguration: { LogGroupArn: !GetAtt Log.Arn } }
    Tags: { Name: aurora-failover }''', marks=[(9, 'fis: allowed', '印のある物だけが対象です。ほかのデータベースには、触りません。'), (13, 'failover', '主を切り替えます。データは失いません。'), (15, 'StopConditions', 'アラームが鳴ったら、実験を止めます。')]),
 table=dict(title='切り替えの試し方を、|対象|で選ぶ', cols=['対象', '試し方', '確かめること'], rows=[('RDS（マルチ AZ）', '--force-failover で再起動', 'アプリの再接続'), ('Aurora', 'failover-db-cluster・FIS', '昇格の順番'), ('ElastiCache', 'TestFailover', 'キャッシュなしの負荷'), ('AZ の全体', 'FIS の AZ 停電のシナリオ', '残りの台数'), ('Route 53', 'ヘルスチェックの反転', '答えと TTL')], hi=1),
 quiz=[('RDS for MySQL のマルチ AZ の DB インスタンスで、切り替えのときのアプリの動きを、計画した時間に試したい。どうするか。',
  [('reboot-db-instance に --force-failover を付けて実行する', '予備に切り替わり、アプリの再接続を確かめられます。'), ('予備のインスタンスに接続して、停止する', '予備には接続できず、操作もできません。'), ('マルチ AZ を無効にして、また有効にする', '切り替えは起きず、予備を作り直すだけです。'), ('スナップショットから復元する', '復元の試験で、切り替えの試験ではありません。')]),
  ('FIS の実験を、本番で行う。注文の失敗が増えたときに、自動で止めたい。どうするか。',
  [('CloudWatch アラームを、停止条件に指定する', 'アラームの状態になると、実験が止まります。'), ('担当者が、画面を見て止める', '気付くまでの遅れがあります。'), ('実験の時間を、1 分にする', '1 分の間に増えた失敗でも、止まりません。'), ('AWS Budgets で、費用の上限を決める', '費用の通知で、失敗の割合は見ません。')])]),

dict(skill='3.3.1', wrong='切り替えだけを練習する', right='戻すところまで計画に入れる',
 need='大阪への切り替えと、東京に戻す手順を、決めた順番で、だれでも実行したい',
 L=[('users', '担当者 1 人', '手順 42'), ('ci-warn', '順番の間違い', ''), ('ci-loop', '戻せない', '')], Lc=['両方で書き込み', '戻すのに 3 日'],
 R=[('arc', '⑤ 切り替えの計画', ''), ('ci-check', '承認 1 回', ''), ('ci-loop', '戻す計画', '')], Rc=['9 分で切替', '四半期に 1 回'],
 prob='大阪への訓練で、入口を先に変えたため、昇格の前の DB に書き込みが届いて失敗し、東京に戻すのに 3 日かかった',
 key='「複数のリージョンの切り替えを、順番どおりに」→ ARC のリージョン切り替え（計画・承認・記録）',
 kw=('Aurora Global Database を、計画した訓練で切り替える', 'スイッチオーバー（RPO 0）', '本当の障害では、フェイルオーバー（失うことがある）'),
 story='東京の中の切り替えは、28 秒になりました。四半期の訓練では、大阪へ切り替えます。担当者が手順書のとおりに進めましたが、入口を先に変えたため、書き込みが失敗しました。さらに、東京に戻す手順は、どこにもありませんでした。',
 fig=dict(title='|順番・承認・戻し方|を計画にする',
  groups=[('n', '計画（大阪で動く）', 0, 0, 2, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(a=('cloudwatch', '東京の失敗', '3 つの合図', 0, 0), u=('users', '当番', '判断する', 0, 1), p=('arc', '切り替えの計画', '', 1, 1), c=('ci-check', '承認', '', 1, 0), e=('ci-search', '前の確認', '複製の遅れ・容量', 1, 2), s=('ecs', '1. 台数を増やす', '6 → 60', 3, 0), d=('aurora', '2. DB を昇格', '', 3, 1), r=('r53', '3. 入口を変える', '', 3, 2), v=('synthetics', '4. 注文の試験', '', 4, 1), b=('ci-loop', '戻す計画', '複製を作り直す', 4, 2), o=('ci-list', '順番', '', 2, 1), t=('cloudtrail', '記録と時間', '', 2, 0)),
  edges=[('a', 'u', 1, ''), ('u', 'p', None, ''), ('p', 'c', 2, ''), ('p', 'e', None, ''), ('p', 'o', None, ''), ('o', 's', 3, ''), ('o', 'd', None, ''), ('o', 'r', None, ''), ('d', 'v', 4, ''), ('v', 'b', 5, ''), ('o', 't', None, '')],
  steps=['1 つの合図だけで切り替えません。外からの監視・失敗の割合・AWS Health を見ます。', '当番が計画を始め、もう 1 人が承認します。', '台数・データベース・入口の順に進めます。前の段が終わるまで、次に進みません。', '試験の注文で、本当に使えるかを確かめます。', '戻すときは、東京への複製が追いついてから、計画した切り替えを行います。']),
 code=dict(title='|訓練と障害|で、命令を変える', sec='AWS CLI ・ Aurora Global Database', cap='計画した切り替え・障害の切り替え・遅れの確認', lang='bash',
  src='''# 0. 複製の遅れを見る（ミリ秒）
aws cloudwatch get-metric-statistics --region ap-northeast-1 \\
  --namespace AWS/RDS --metric-name AuroraGlobalDBRPOLag \\
  --dimensions Name=DBClusterIdentifier,Value=shop-tyo \\
  --start-time "$FROM" --end-time "$TO" \\
  --period 60 --statistics Maximum

# A. 訓練・戻すとき：両方が正常。データを失わない
aws rds switchover-global-cluster --region ap-northeast-1 \\
  --global-cluster-identifier shop \\
  --target-db-cluster-identifier "$OSAKA_CLUSTER_ARN"

# B. 東京が使えないとき：遅れの分を失うことがある
aws rds failover-global-cluster --region ap-northeast-3 \\
  --global-cluster-identifier shop \\
  --target-db-cluster-identifier "$OSAKA_CLUSTER_ARN" \\
  --allow-data-loss''', marks=[(3, 'RPOLag', 'この遅れが、失うかもしれない量です。'), (9, 'switchover', '同期が終わるのを待ってから替わるので、RPO は 0 です。'), (17, 'allow-data-loss', '失うことを分かったうえで行う、という指定です。大阪の側で実行します。')]),
 table=dict(title='切り替えの訓練を、|深さ|で分ける', cols=['訓練', '行うこと', '頻度の例'], rows=[('読み合わせ', '手順と連絡先の確認', '毎月'), ('部品の試験', 'DB の切り替え・台の停止', '毎週・自動'), ('AZ の試験', 'ゾーンシフトの練習', '毎週・自動'), ('リージョンの試験', '大阪で注文を受ける', '四半期'), ('データの復旧', '消せない写しから復元', '半年')], hi=3),
 quiz=[('Aurora Global Database を使う。東京は正常で、四半期の訓練として、大阪を書き込みの場所にしたい。データは 1 件も失わない。どうするか。',
  [('switchover-global-cluster を実行する', '同期してから役割を替えるので、失いません。'), ('failover-global-cluster に --allow-data-loss を付けて実行する', '障害のときの方法で、遅れの分を失うことがあります。'), ('大阪のクラスターを、グローバルから切り離す', '複製が切れ、作り直すことになります。'), ('東京のクラスターを消す', '訓練の後に、戻せません。')]),
  ('CloudFront の後ろの東京の ALB を止め、予備のオリジン（大阪）に切り替わるかを試した。商品の画像は大阪から届いたが、いくつかの画面は 504 のままだった。オリジングループの切り替えの条件は、500 と 502 だけである。どうするか。',
  [('切り替えの条件に 503 と 504 も加え、接続の待ち時間も短くする', '決めた状態コードと接続の失敗のときだけ、予備に取りに行きます。'), ('大阪の ALB の台数を増やす', '予備に、要求が届いていません。'), ('Route 53 の TTL を長くする', 'CloudFront の中の切り替えには、関係しません。'), ('CloudFront のキャッシュを、すべて無効化する', '条件が足りないので、同じ失敗をします。')])]),

dict(skill='3.3.2 3.3.K3', wrong='予備の環境を手で作る', right='同じ配布の流れで保つ',
 need='大阪の環境を、いつでも東京と同じ版・設定にしておきたい',
 L=[('ecs', '東京', '版 212'), ('ecs', '大阪', '版 187'), ('ci-warn', 'シークレットなし', '')], Lc=['半年前に手で作成', '上限は初期値'],
 R=[('codepipeline', '⑥ 同じ流れ', ''), ('cfn', 'StackSets', '両方へ'), ('config', '差の確認', '毎日')], Rc=['版の差 0', '上限も同じ'],
 prob='切り替えた大阪のアプリは 25 個前の版で、パラメータとシークレットもなく、起動に失敗した',
 key='「予備のリージョンが古い」→ 本番と同じパイプラインで配り、イメージ・シークレット・設定も自動で複製する',
 kw=('シークレットを、別のリージョンでも使う', 'Secrets Manager のレプリケーション（自動で同じ値）', 'KMS のキー・ACM の証明書・クォータは、リージョンごと'),
 story='計画どおりに切り替えると、今度は大阪のアプリが起動しません。版は 25 個前で、新しく増えた設定も、シークレットもありませんでした。大阪は、半年前に手で作ったままだったのです。環境は、作った日から古くなっていきます。',
 fig=dict(title='|本番と同じ流れ|で、予備にも配る',
  groups=[('acct', 'ツール', 0, 0, 1, 2), ('region', '東京', 2, 0, 2, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(g=('git', '1 つのコード', '', 0, 1), p=('codepipeline', 'パイプライン', '', 1, 1), e=('ecr', 'イメージ', 'レプリケーション', 1, 0), i=('imagebuilder', 'AMI', '両方へ配布', 1, 2), t=('ecs', '60 タスク', '版 212', 2, 1), s=('secrets', 'シークレット', '', 2, 0), ps=('ssm', '設定', '', 2, 2), o=('ecs', '6 タスク', '版 212', 3, 1), s2=('secrets', '写し', '自動', 3, 0), ps2=('ssm', '設定', '同じ流れで配る', 3, 2), q=('ci-list', '上限・証明書', '同じ値', 4, 0), v=('synthetics', '毎時の試験', '大阪で注文', 4, 1), d=('config', '差の確認', '', 4, 2)),
  edges=[('g', 'p', 1, ''), ('p', 'e', None, ''), ('p', 'i', None, ''), ('p', 't', 2, ''), ('t', 'o', 3, ''), ('s', 's2', 4, ''), ('ps', 'ps2', None, ''), ('s2', 'q', None, ''), ('o', 'v', 5, ''), ('ps2', 'd', None, '')],
  steps=['環境もアプリも、1 つのコードから作ります。', 'まず東京に出します。', '東京がよければ、同じ物を大阪に出します。違うのは台数だけです。', 'シークレットは、自動で写します。証明書と上限も、大阪で用意しておきます。', '大阪にも、毎時、試験の注文を送ります。使えないことに、障害の前に気付けます。']),
 code=dict(title='|台数だけ|を変えて、両方に配る', sec='AWS CloudFormation ・ StackSets とシークレット', cap='違いを 1 か所にまとめ、シークレットを写すもの', lang='yaml',
  src='''Mappings:
  ByRegion:
    ap-northeast-1: { Tasks: 60, Role: primary }
    ap-northeast-3: { Tasks: 6, Role: standby }
Conditions:
  IsPrimary: !Equals [ !Ref AWS::Region, ap-northeast-1 ]
Resources:
  Order:
    Type: AWS::ECS::Service
    Properties:
      Cluster: !Ref Cluster
      TaskDefinition: !Ref Task
      DesiredCount:
        !FindInMap [ ByRegion, !Ref AWS::Region, Tasks ]
  PayKey:
    Type: AWS::SecretsManager::Secret
    Condition: IsPrimary
    Properties:
      Name: shop/pay
      ReplicaRegions:
        - { Region: ap-northeast-3, KmsKeyId: alias/shop }''', marks=[(4, '6', '違いは、台数だけにします。ほかの違いを、作りません。'), (17, 'IsPrimary', 'シークレットは東京で作ります。大阪は写しなので、作りません。'), (20, 'Replica', '値を変えると、大阪の写しも自動で変わります。')]),
 table=dict(title='予備のリージョンに、|先に用意する物|', cols=['用意する物', 'しくみ', '忘れるとどうなるか'], rows=[('コンテナのイメージ・AMI', 'ECR のレプリケーション・Image Builder', '起動できない'), ('シークレット・設定', 'レプリケーション・同じパイプライン', 'アプリが失敗する'), ('KMS のキー', 'マルチリージョンキー・別のキー', '復号できない'), ('証明書', 'リージョンごとに ACM で発行', '入口が作れない'), ('クォータ', '引き上げの申請', '台数を増やせない')], hi=4),
 quiz=[('大阪のパイロットライトを、障害のときに Systems Manager Automation のランブックで立ち上げる。ランブックは東京のリージョンにあり、大阪の環境を作る。この設計の問題はどれか。',
  [('東京が使えないと、東京にあるランブックを実行できない', 'ランブックと実行のロール・設定は、大阪にも置き、大阪で動かします。'), ('Automation は、別のリージョンの操作ができない', '複数のリージョンで実行できます。'), ('パイロットライトでは、自動化を使えない', '切り替えの時間を短くするために使います。'), ('ランブックには、手の承認が必ず要る', '承認は、必要なときに加える手順です。')]),
  ('大阪で復元した RDS に、アプリがつながらない。シークレットの値は正しく、復号のところで AccessDenied になる。シークレットは、東京の KMS のキーの ARN で暗号化されている。どうするか。',
  [('Secrets Manager のレプリケーションで、大阪のキーを指定した写しを作り、そのキーを使う権限を付ける', 'KMS のキーは、リージョンごとのものです。'), ('RDS のパスワードを空にする', '安全でなく、復号の失敗も直りません。'), ('アプリのタイムアウトを延ばす', '権限の失敗なので、待っても変わりません。'), ('大阪のセキュリティグループで、全部を許可する', '通信ではなく、復号の失敗です。')])]),

dict(skill='3.3.3', wrong='後ろが全滅したら 503 のまま', right='入口で外し、代わりを返す',
 need='後ろのサーバーが壊れても、入口で外し、自動で入れ替え、最低限の画面は返したい',
 L=[('alb', 'ALB', ''), ('ecs', '!全部が異常', '新しい版'), ('ci-warn', '503', '34 分')], Lc=['壊れた版を起動し続ける', '客には英語のエラー'],
 R=[('alb', '⑦ 別の後ろへ', '重み'), ('ecs', '前の版に戻す', '自動'), ('s3', '代わりの画面', '')], Rc=['エラー 90 秒', '注文は受け付けのみ'],
 prob='起動はするが応答しない版が出て、全部の後ろが異常になり、503 の英語の画面が 34 分間続いた',
 key='「後ろの障害から入口で復旧」→ ヘルスチェック・Auto Scaling の ELB 判定・別のターゲットグループ・Route 53 の代わりの画面',
 kw=('ALB の後ろが全部異常。代わりの静的な画面を出す', 'Route 53 のフェイルオーバー（または CloudFront のカスタムエラー）で S3 へ', '台の入れ替えは、ヘルスチェックの種類を ELB に'),
 story='大阪の備えも整いました。その週の停止は、もっと身近な物でした。起動はするのに応答しない版が出て、東京の後ろが全部「異常」になりました。リージョンは正常なので、大阪には切り替わりません。客には、英語の 503 だけが見えました。',
 fig=dict(title='|3 つの段|で、後ろの障害を受け止める',
  groups=[('acct2', '東京', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), c=('cloudfront', 'CloudFront', '5xx の代わり', 0, 0), l=('alb', 'ALB', '重みつき', 1, 1), g=('ecs', '新しい版', '異常', 2, 0), b=('ecs', '前の版', '正常', 2, 1), q=('sqs', '受け付けのみ', '後で処理', 2, 2), d=('ci-loop', '遮断', '前の版へ', 3, 0), a=('asg', '入れ替え', 'ELB の判定', 3, 1), m=('cloudwatch', '正常な台の数', '', 3, 2), s=('s3', '代わりの画面', '', 1, 0), n=('sns', '当番へ', '', 4, 2), k=('ci-search', '壊れた台を 1 つ残す', '原因を調べる', 4, 0), w=('ec2', '新しい台', '', 4, 1)),
  edges=[('u', 'c', None, ''), ('u', 'l', 1, ''), ('c', 's', 2, ''), ('l', 'g', None, 'bad'), ('l', 'b', None, ''), ('l', 'q', None, ''), ('g', 'd', 3, ''), ('d', 'k', None, ''), ('b', 'a', 4, ''), ('a', 'w', None, ''), ('q', 'm', None, ''), ('m', 'n', 5, '')],
  steps=['ALB は、正常な後ろにだけ送ります。異常な版の重みは 0 になります。', '全部が異常のときは、CloudFront が S3 の案内の画面を返します。', 'ECS のデプロイの遮断（サーキットブレーカー）が、前の版に戻します。', 'EC2 の台は、ALB の判定で入れ替えます。', '正常な台が減ったら、当番に知らせます。']),
 code=dict(title='|自動の重み付け|で、異常な台を避ける', sec='AWS CloudFormation ・ ALB と ECS', cap='失敗の多い台を避け、壊れた版は前に戻すもの', lang='yaml',
  src='''Tg:
  Type: AWS::ElasticLoadBalancingV2::TargetGroup
  Properties:
    { VpcId: !Ref Vpc, Port: 8080, Protocol: HTTP, TargetType: ip,
      HealthCheckPath: /ready, HealthCheckIntervalSeconds: 10,
      UnhealthyThresholdCount: 2 }
    TargetGroupAttributes:
      - Key: load_balancing.algorithm.type
        Value: weighted_random
      - Key: load_balancing.algorithm.anomaly_mitigation
        Value: "on"
Order:
  Type: AWS::ECS::Service
  DependsOn: Rule
  Properties:
    { Cluster: !Ref Cluster, TaskDefinition: !Ref Task,
      DesiredCount: 9, HealthCheckGracePeriodSeconds: 60 }
    DeploymentConfiguration:
      { MinimumHealthyPercent: 100, MaximumPercent: 200,
        DeploymentCircuitBreaker: { Enable: true, Rollback: true } }''', marks=[(10, 'anomaly', '5xx や接続の失敗が、ほかより多い台への要求を減らします。'), (19, '100', '新しい版が正常になるまで、前の版を減らしません。'), (20, 'Rollback', '新しい版が続けて失敗したら、前の版に戻します。')]),
 table=dict(title='後ろの障害を、|入口の失敗の番号|で読む', cols=['番号', '意味', '最初に見る所'], rows=[('502', '後ろが、不正な応答か接続の切断', 'アプリの異常終了・keep-alive の時間'), ('503', '正常な後ろがない', '台の数・ヘルスチェック'), ('504', '後ろの応答が時間切れ', '遅い DB・セキュリティグループ'), ('500（後ろから）', 'アプリの中の失敗', 'アプリのログ'), ('460', '客が先に切った', '客の時間切れの設定')], hi=1),
 quiz=[('ALB の後ろの EC2 が全部異常になったとき、利用者に「ただいま混み合っています」という静的な画面を、自動で出したい。手間を最小にするには、どうするか。',
  [('Route 53 のフェイルオーバーで ALB を主にし、ターゲットの正常性を評価して、S3 の静的サイト（CloudFront 経由）を予備にする', '正常な台がなくなると、予備の画面を答えます。'), ('EC2 の中に、静的な画面のファイルを置く', 'EC2 が全部異常なので、返せません。'), ('担当者が、DNS を書き換える', '自動ではなく、時間がかかります。'), ('ALB のアイドルタイムアウトを延ばす', '正常な台は、増えません。')]),
  ('ALB で、ときどき 502 が出る。負荷は低く、アプリのログに失敗はない。ALB のアイドルタイムアウトは 60 秒、アプリの keep-alive は 5 秒である。どうするか。',
  [('アプリの keep-alive の時間を、ALB のアイドルタイムアウトより長くする', 'アプリが先に閉じた接続に、ALB が要求を送っていました。'), ('ALB のアイドルタイムアウトを、300 秒にする', '差が広がり、増えることがあります。'), ('ヘルスチェックの間隔を短くする', '台は正常なので、変わりません。'), ('台数を増やす', '接続の閉じ方の問題は、残ります。')])])]
SERVICES = [('backup', 'AWS Backup', '計画・コピー・消せない保管庫・復元テスト'), ('aurora', 'Amazon Aurora', '時点の復元・切り替え・Global Database'), ('fis', 'AWS FIS', '障害を起こし、条件で止める'), ('arc', 'Amazon Application Recovery Controller', 'リージョンの切り替えの計画'), ('ssm', 'AWS Systems Manager', '復旧の手順を、ランブックで実行'), ('alb', 'Elastic Load Balancing', '壊れた後ろを外し、別の後ろへ送る'), ('r53', 'Amazon Route 53', '正常性で、入口の答えを変える'), ('secrets', 'AWS Secrets Manager', 'シークレットを、予備のリージョンに写す')]
SOURCES = [D + x for x in ('whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html|クラウドでの災害対策の方式', 'aws-backup/latest/devguide/vault-lock.html|AWS Backup：ボールトロック', 'aws-backup/latest/devguide/logicallyairgappedvault.html|AWS Backup：論理エアギャップ保管庫', 'aws-backup/latest/devguide/restore-testing.html|AWS Backup：復元テスト', 'AmazonRDS/latest/AuroraUserGuide/aurora-pitr.html|Aurora：時点の復元', 'AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html|Aurora：Global Database の切り替え', 'fis/latest/userguide/fis-actions-reference.html|FIS：アクションの一覧', 'r53recovery/latest/dg/region-switch.html|ARC：リージョン切り替え', 'secretsmanager/latest/userguide/replicate-secrets.html|Secrets Manager：レプリケーション', 'elasticloadbalancing/latest/application/load-balancer-troubleshooting.html|ALB：トラブルシューティング')]
