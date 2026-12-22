# -*- coding: utf-8 -*-
"""SAP-C03 分野3 その4（タスク 3.4：ストレージとデータベースの費用）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(
 id='sap-3d', task='3.4', title='保管とデータの費用', part_title='分野3 その4', task_ja='費用を最適化したストレージとデータベースを設計する',
 hero=('使う頻度に合わせて、', '保管の場所を変える'), hero_sub='S3 Intelligent-Tiering・S3 ライフサイクル・EBS gp3・Aurora I/O-Optimized・DynamoDB・AWS Backup',
 intro='計算・通信・配分と進み、残るのはデータの費用です。みなと商店グループのデータは 1.8 PB あり、毎月 4% ずつ増えています。読まれているのは、そのうち 1 割だけです。このデッキでは、ファイル、データベース、控えと記録の 3 つを扱います。',
 how_title='データの費用は、|頻度・性能・期間|で決める',
 how=[('1. ファイル', 'blue', 's3:S3|頻度で階層を変える -> ebs:EBS|性能を別に買う', ['読む頻度が分からないときは、自動で移します。', '分かっているときは、日数で移します。', 'EBS は、容量と性能を別々に決めます。']),
      ('2. データベース', 'purple', 'aurora:Aurora|IO の割合で選ぶ -> dynamodb:DynamoDB|波で選ぶ', ['IO の費用が多いときは、IO 込みの構成にします。', '使わない時間があるときは、サーバーレスにします。', '安定した分は、1 年の約束で買います。']),
      ('3. 控えと記録', 'green', 'backup:AWS Backup|保持の期間 -> cloudwatch:ログ|入る前に減らす', ['バックアップは、必要な期間だけ残します。', '長く残すものは、安い保管に移します。', 'ログは、送る前に絞ります。'])],
 how_note='保管の問題では、「どのくらいの頻度で読むか」「何分で取り出したいか」「何日残すか」「オブジェクトの大きさ」を読み取ります。安い保管には、最低の期間・最小の大きさ・取り出しの料金があります。',
 goal='頻度・性能・期間を、データごとに決める', back='7 の間違いを直した構成',
 zones=[('ファイル', 'blue', 1, ['①s3:S3|階層を自動で移す', '②ebs:EBS gp3|性能を別に買う', '③efs:EFS|読まないものを移す']),
        ('データベース', 'purple', 1, ['④aurora:Aurora|構成を選ぶ', '⑤dynamodb:DynamoDB|キャパシティ']),
        ('控えと記録', 'green', 1, ['⑥backup:AWS Backup|保持の期間', '⑦cloudwatch:ログと指標|送る前に絞る'])],
 links=['a>d', 'b>e', 'd>f', 'e>g'],
 goal_note='みなと商店グループのデータの費用の完成図です。左から、ファイル、データベース、控えと記録です。番号は、このあとのケースの番号と同じです。',
 closing=('頻度と期間を調べ、', 'データごとに置き場を変える'),
 rules=[('頻度が不明なら Intelligent-Tiering', '分かっているなら、ライフサイクルのほうが安い'), ('性能と容量は別に買う', 'gp3 なら、容量を増やさずに IOPS を増やせる'), ('ログは、送る前に減らす', '取り込みの料金が、保管の料金よりずっと大きい')],
 next='次は「分野4 その1・移行とモダナイズ」（タスク 4.1）',
 terms={'ストレージクラス': 'S3 の保管の種類。読む頻度と取り出しの速さで、料金が違う', 'IOPS': '1 秒あたりの読み書きの回数', 'スループット': '1 秒あたりに読み書きできるデータの量', 'ACU': 'Aurora サーバーレスの大きさの単位。1 ACU は約 2 GiB のメモリ', 'プロビジョンドキャパシティ': 'DynamoDB で、1 秒あたりの読み書きの量を先に決める方式', 'コールドストレージ': '長く残すバックアップのための、安い保管。最低 90 日', 'カーディナリティ': '指標の項目の組み合わせの数。多いほど、指標の料金が増える', '増分': '前回から変わった部分だけを保存すること'})
CASES = [
dict(skill='3.4.1', wrong='すべて S3 標準に置き続ける', right='頻度で階層を移す',
 need='1.4 PB のうち、読む頻度の分からないものと、決まっているものの費用を下げたい',
 L=[('s3', '1.4 PB', '全部が標準'), ('ci-warn', '読むのは 1 割', ''), ('ci-file', '未完了の送信', '40 TB')], Lc=['読まないデータに全額', '見えないごみが残る'],
 R=[('s3', '頻度が不明', '① 自動で移動'), ('s3gir', '年 1 回の書類', '30 日で移動'), ('s3gda', '7 年の保存', '最も安い')], Rc=['保管の費用を 65% 削減', '読むときの速さは同じ'],
 prob='S3 の 1.4 PB をすべて標準に置き、9 割は 90 日間一度も読まれていなかった',
 key='「読む頻度が不明・変わる」→ Intelligent-Tiering。「頻度が決まっている」→ ライフサイクル',
 kw=('読む頻度が予想できない S3 のデータ', 'S3 Intelligent-Tiering', '取り出しの料金はかからない'),
 story='費用の持ち主が決まり、S3 の費用の大きさが目立つようになりました。利用者の写真、注文の書類、分析のデータが、すべて標準に入っています。担当者は一度、全部を Glacier に移そうとしましたが、写真の表示が止まるおそれがあり、やめました。',
 fig=dict(title='|頻度が分かるか|で、2 つの方法に分ける',
  groups=[('acct', 'データアカウント', 0, 0, 4, 2)],
  nodes=dict(l=('ci-search', 'Storage Lens', '全バケットを分析', 0, 1), p=('s3', '利用者の写真', '頻度が不明', 1, 0), i=('s3', 'Intelligent-Tiering', '自動で 3 階層', 2, 0), d=('s3', '注文の書類', '30 日は読む', 1, 1), g=('s3gir', 'Glacier IR', 'すぐ読める', 2, 1), a=('s3gda', 'Deep Archive', '12 時間以内', 3, 1), x=('ci-warn', '7 年で削除', '', 4, 1), t=('s3', '一時ファイル', '', 1, 2), e=('ci-warn', '7 日で削除', '未完了の送信も', 2, 2)),
  edges=[('l', 'p', None, ''), ('p', 'i', 1, ''), ('l', 'd', None, ''), ('d', 'g', 2, ''), ('g', 'a', 3, ''), ('a', 'x', None, ''), ('l', 't', None, ''), ('t', 'e', 4, '')],
  steps=['頻度の分からない写真は、自動で移します。30 日・90 日読まれないものは安い階層になり、読めば戻ります。', '書類は、30 日を過ぎるとほとんど読みません。すぐに取り出せる Glacier IR に移します。', '1 年が過ぎたら、最も安い Deep Archive に移します。', '一時ファイルと、途中で止まった送信の残りは、7 日で消します。']),
 code=dict(title='|日数で移す規則|と、残りの掃除を決める', sec='Amazon S3 ・ CloudFormation の一部', cap='書類を段階的に移し、未完了の送信と古い版を消すもの', lang='yaml',
  src='''LifecycleConfiguration:
  Rules:
    - Id: documents
      Status: Enabled
      Prefix: documents/
      Transitions:
        - { StorageClass: GLACIER_IR, TransitionInDays: 30 }
        - { StorageClass: DEEP_ARCHIVE, TransitionInDays: 365 }
      ExpirationInDays: 2560
    - Id: cleanup
      Status: Enabled
      AbortIncompleteMultipartUpload: { DaysAfterInitiation: 7 }
      NoncurrentVersionExpiration:
        NoncurrentDays: 30
        NewerNoncurrentVersions: 3''', marks=[(7, 'GLACIER_IR', '最低 90 日分の料金がかかります。すぐに消すものは入れません。'), (12, 'Incomplete…', '画面の一覧には出ない、途中の送信の残りです。'), (15, 'Newer…: 3', '新しい 3 つの版は残し、それより古い版を 30 日で消します。')]),
 table=dict(title='S3 のクラスは、|頻度と取り出しの時間|で選ぶ', cols=['クラス', '取り出し', '最低の期間', '向くデータ'], rows=[('標準', 'すぐ', 'なし', 'よく読む'), ('Intelligent-Tiering', 'すぐ（既定）', 'なし', '頻度が不明。128 KB 以上'), ('標準-IA', 'すぐ', '30 日', '月 1 回ほど'), ('Glacier Instant Retrieval', 'すぐ', '90 日', '年に数回'), ('Glacier Flexible Retrieval', '数分から 12 時間', '90 日', '年 1〜2 回、待てる'), ('Glacier Deep Archive', '12〜48 時間', '180 日', '規則で残すだけ')], hi=1),
 quiz=[('利用者が投稿した 500 TB の写真がある。どれが読まれるかは予想できず、古い写真が急に読まれることもある。表示の速さを変えず、運用を増やさずに費用を下げたい。どうするか。',
  [('S3 Intelligent-Tiering に移す', '読まれないものは自動で安い階層になり、読んだときの取り出しの料金も遅れもありません。'), ('30 日後に、標準-IA に移すライフサイクルを付ける', '急に読まれると、取り出しの料金が増えます。'), ('90 日後に、Glacier Deep Archive に移す', '取り出しに 12 時間以上かかり、表示できません。'), ('1 ゾーン-IA に移す', 'AZ の障害で失うおそれがあり、取り出しの料金もかかります。')]),
  ('1 KB の小さなファイル 20 億個を、Glacier Deep Archive に移すライフサイクルを設定したところ、最初の月の費用が大きく増えた。原因はどれか。',
  [('移す要求の料金がオブジェクトごとにかかり、保管の単価の差より大きかった', '小さいものは、まとめて大きなファイルにしてから移します。'), ('Deep Archive は、標準より保管の単価が高い', '単価は最も低いクラスです。'), ('ライフサイクルの設定に、月の料金がかかる', '設定の料金はなく、移す要求に料金がかかります。'), ('暗号化の料金が増えた', 'クラスの変更と関係しません。')])]),

dict(skill='3.4.2', wrong='IOPS のために容量を増やす', right='gp3 で性能を別に買う',
 need='データベースと一般のサーバーの EBS を、性能を下げずに安くしたい',
 L=[('ebs', 'gp2 の 5 TB', '使うのは 800 GB'), ('ebs', 'io1', '64,000 IOPS'), ('ebs', '未使用', '210 個')], Lc=['容量で性能を買っている', '消し忘れが残る'],
 R=[('ebs', '② gp3 の 1 TB', '12,000 IOPS'), ('ebs', 'io2', '本当に必要な所'), ('ebs', '未使用は削除', '控えを残す')], Rc=['費用を半分以下に', '止めずに変更できる'],
 prob='15,000 IOPS を得るために gp2 を 5 TB で作り、実際に使っているのは 800 GB だけだった',
 key='「容量を増やさずに IOPS とスループットを増やす」→ gp3。「1 ミリ秒未満で安定」→ io2 Block Express',
 kw=('gp2 と同じ性能を、安く', 'gp3', '基本は 3,000 IOPS・125 MiB/秒'),
 story='S3 の費用は 3 分の 1 になりました。次は EBS です。gp2 は、容量が大きいほど速くなります。以前の担当者は、性能を上げるために大きな容量を買っていました。止めたサーバーのボリュームも、210 個残っています。',
 fig=dict(title='|実際の性能|を測り、種類を変える',
  groups=[('acct', '全アカウント', 0, 0, 4, 2)],
  nodes=dict(w=('cloudwatch', 'CloudWatch', 'IOPS・待ち', 0, 0), c=('computeoptimizer', 'Compute Optimizer', 'ボリュームの提案', 1, 0), g=('ebs', '一般の gp3', '3,000 IOPS', 2, 0), m=('ebs', '忙しい gp3', '12,000 IOPS', 3, 0), i=('ebs', '決済の io2', '安定した速さ', 4, 0), u=('ebs', '未使用', '210 個', 0, 2), s=('backup', '最後の控え', 'アーカイブ', 1, 2), d=('ci-warn', '削除', '14 日後', 2, 2), e=('ec2', 'EC2 の上限', '先に確認', 3, 2)),
  edges=[('w', 'c', 1, ''), ('c', 'g', 2, ''), ('g', 'm', 3, ''), ('m', 'i', 4, ''), ('u', 's', 5, ''), ('s', 'd', None, '')],
  steps=['読み書きの回数と待ちの時間を測ります。', 'ほとんどのサーバーは、gp3 の基本の性能で足ります。動かしたまま種類を変えられます。', '忙しいものは、容量を変えずに IOPS とスループットだけを足します。', '決済のように、いつも 1 ミリ秒未満が必要なものだけ io2 にします。', '使われていないものは、控えをアーカイブに移してから消します。']),
 code=dict(title='動かしたまま、|gp3 に変える|', sec='Amazon EBS ・ AWS CLI', cap='gp2 を見つけて gp3 に変え、必要なものだけ性能を足すもの', lang='bash',
  src='''# 残っている gp2 と、使われていないボリュームを見つける
aws ec2 describe-volumes \\
  --filters Name=volume-type,Values=gp2 \\
  --query 'Volumes[].[VolumeId,Size,Iops]' --output table
aws ec2 describe-volumes \\
  --filters Name=status,Values=available \\
  --query 'Volumes[].[VolumeId,Size,CreateTime]' --output table

# 止めずに gp3 へ。忙しいものだけ性能を足す
aws ec2 modify-volume --volume-id "$VOL" \\
  --volume-type gp3 --iops 12000 --throughput 500

aws ec2 describe-volumes-modifications --volume-ids "$VOL"''', marks=[(6, 'available', 'どの EC2 にも付いていない状態です。料金はかかり続けます。'), (11, '12000', '基本の 3,000 を超えた分だけ、料金が増えます。'), (13, 'modifications', '変更の進み具合です。次の変更まで、時間を空ける必要があります。')]),
 table=dict(title='EBS の種類を、|性能の形|で選ぶ', cols=['種類', '性能', '向く場面'], rows=[('gp3', '基本 3,000 IOPS。別に追加できる', 'ほとんどの用途・起動ディスク'), ('io2 Block Express', '最大 256,000 IOPS・1 ミリ秒未満', '重要なデータベース'), ('st1', 'スループット重視の HDD', 'ログや大きなファイルを順に読む'), ('sc1', '最も安い HDD', 'ほとんど読まないデータ'), ('インスタンスストア', '最も速い。止めると消える', 'キャッシュ・作り直せるデータ')], hi=0),
 quiz=[('gp2 の 3 TB のボリュームで 9,000 IOPS を使っている。実際のデータは 500 GB である。止めずに費用を下げ、同じ性能を保つには、どうするか。',
  [('同じ容量のまま gp3 に変えて 9,000 IOPS を指定し、後で 1 TB の新しいボリュームへ移す計画を立てる', '種類の変更は止めずにでき、容量は縮められないため、小さくするには移し替えが必要です。'), ('gp2 のまま、500 GB に縮める', 'EBS は縮められず、gp2 では性能も下がります。'), ('st1 に変える', 'HDD は、小さな読み書きの多い処理に向きません。'), ('io1 の 9,000 IOPS に変える', '性能は足りますが、gp3 より高くなります。')]),
  ('gp3 で 16,000 IOPS を指定したが、EC2 から 6,000 IOPS しか出ない。待ち行列は長い。最も考えられる原因はどれか。',
  [('EC2 のインスタンスタイプの、EBS の IOPS の上限に当たっている', 'ボリュームとインスタンスの、低いほうの上限になります。'), ('gp3 は、3,000 IOPS までしか出ない', '追加を指定すれば、それ以上も使えます。'), ('スナップショットが足りない', '控えの数は、性能に関係しません。'), ('暗号化のため、半分に下がっている', '暗号化による IOPS への影響は、ほとんどありません。')])]),

dict(skill='3.4.1', wrong='共有ファイルを全部 SSD に', right='読まないファイルを移す',
 need='30 店舗と社内の共有ファイル 80 TB の費用を、使い方を変えずに下げたい',
 L=[('efs', 'EFS 標準', '60 TB'), ('fsx', 'FSx（SSD）', '20 TB'), ('users', '読むのは 8%', '')], Lc=['古いファイルに SSD の料金', '重複したファイルも多い'],
 R=[('efs', '③ EFS', '30 日で IA へ'), ('fsxl', 'FSx', '重複の排除と階層'), ('users', '使い方は同じ', '')], Rc=['EFS の費用を 80% 削減', 'アプリの変更なし'],
 prob='共有フォルダーの 92% は 1 年以上開かれていないが、すべて最も速い保管に置いている',
 key='「EFS の費用・読まないファイル」→ EFS のライフサイクル管理（IA・アーカイブ）',
 kw=('同じ共有のまま、読まないファイルを安く', 'EFS ライフサイクル管理', '読んだら標準に戻す設定もある'),
 story='EBS は半分になりました。次は、共有ファイルです。店舗のマニュアルや写真を置く EFS と、Windows の部門が使う FSx があります。社員は「使うかもしれない」と言って消しません。消さずに、費用だけを下げる必要があります。',
 fig=dict(title='アプリから見た場所は同じまま、|裏で移す|',
  groups=[('acct', '社内の共有アカウント', 1, 0, 4, 2)],
  nodes=dict(a=('ecs', '店舗のアプリ', '同じパス', 0, 0), e=('efs', 'EFS 標準', '最近のもの', 1, 0), i=('efs', 'EFS IA', '30 日後', 2, 0), r=('efs', 'EFS アーカイブ', '90 日後', 3, 0), w=('users', 'Windows の部門', '同じドライブ', 0, 2), f=('fsx', 'FSx for Windows', '重複を排除', 1, 2), o=('fsxl', 'FSx for ONTAP', '自動で階層', 2, 2), b=('backup', 'バックアップ', '35 日', 4, 0), m=('cloudwatch', '階層ごとの量', '', 4, 2)),
  edges=[('a', 'e', 1, ''), ('e', 'i', 2, ''), ('i', 'r', 3, ''), ('w', 'f', 4, ''), ('f', 'o', 5, 'dash')],
  steps=['アプリは、これまでと同じパスで読み書きします。', '30 日読まれないファイルは、自動で低頻度の階層（IA）に移ります。', '90 日を過ぎると、さらに安いアーカイブに移ります。もう一度読むと、標準に戻す設定にします。', 'Windows の共有は、データの重複排除で容量を減らします。', '読まないデータが多いときは、自動で安い階層に移す FSx for ONTAP も候補です。']),
 code=dict(title='|3 つの階層|を、自動で行き来させる', sec='Amazon EFS ・ CloudFormation', cap='読まれないファイルを移し、読まれたら戻すファイルシステム', lang='yaml',
  src='''SharedFiles:
  Type: AWS::EFS::FileSystem
  Properties:
    Encrypted: true
    PerformanceMode: generalPurpose
    ThroughputMode: elastic
    LifecyclePolicies:
      - TransitionToIA: AFTER_30_DAYS
      - TransitionToArchive: AFTER_90_DAYS
      - TransitionToPrimaryStorageClass: AFTER_1_ACCESS
    BackupPolicy: { Status: ENABLED }''', marks=[(6, 'elastic', '使った分だけの料金です。いつも忙しいときは、provisioned のほうが安いこともあります。'), (8, 'AFTER_30_DAYS', '読まれない日数です。ファイルごとに判定します。'), (10, 'AFTER_1_ACCESS', '1 回読まれたら、標準に戻します。')]),
 table=dict(title='共有ストレージは、|接続の方式|で選ぶ', cols=['選ぶもの', '接続', '費用を下げる機能'], rows=[('Amazon EFS', 'NFS（Linux）', 'IA・アーカイブへの自動の移動'), ('FSx for Windows File Server', 'SMB（Windows）', 'HDD・重複の排除'), ('FSx for NetApp ONTAP', 'NFS・SMB・iSCSI', '自動の階層・圧縮・複製の共有'), ('FSx for Lustre', '高速な計算', 'S3 との連携・使うときだけ作る'), ('S3 Files など S3 を直接使う方法', 'ファイルとして S3 を使う', 'S3 の階層の料金')], hi=0),
 quiz=[('Linux の 200 台が EFS の 50 TB を共有している。9 割のファイルは 60 日以上読まれない。アプリのパスを変えずに費用を下げたい。どうするか。',
  [('EFS のライフサイクル管理で、30 日後に IA、90 日後にアーカイブに移す', '同じパスのままで、読まれないファイルの単価が下がります。'), ('古いファイルを S3 に移し、アプリを直す', '費用は下がりますが、アプリの変更が必要です。'), ('EBS のマルチアタッチに変える', '200 台では使えず、同じファイルの共有にも向きません。'), ('EFS を 1 ゾーンに変える', '単価は下がりますが、AZ の障害に弱くなり、読まないファイルの問題も残ります。')]),
  ('EFS に IA の設定を付けた後、毎晩のウイルス検査が全ファイルを読み、IA の読み取りの料金が増えた。どう直すか。',
  [('検査を、新しく作られたか変わったファイルだけにする', '読まれないファイルを読まなくなり、IA のまま安く保てます。'), ('ライフサイクル管理を無効にする', '全部が標準の料金に戻ります。'), ('検査を 1 日 2 回に増やす', '読み取りの料金が、さらに増えます。'), ('スループットの方式を provisioned に変える', 'IA の読み取りの料金は残ります。')])]),

dict(skill='3.4.3', wrong='全データベースを同じ構成に', right='使い方で構成を選ぶ',
 need='70 の Aurora と RDS を、忙しいもの・使わない時間があるものに分けて安くしたい',
 L=[('aurora', '注文の Aurora', 'IO が費用の 45%'), ('aurora', '開発の 50 個', '夜間も動く'), ('rds', 'オンデマンド', '')], Lc=['IO の請求が毎月変わる', '開発が本番より高い'],
 R=[('aurora', '④ I/O-Optimized', '注文だけ'), ('aurora', 'サーバーレス', '0 ACU まで'), ('savingsplans', 'Database SP', '安定した分')], Rc=['合計で 48% の削減', '請求が読みやすい'],
 prob='開発用の 50 の Aurora が夜も休日も動き、本番の費用を超えていた',
 key='「IO が Aurora の費用の 25% を超える」→ I/O-Optimized。「使わない時間がある」→ サーバーレス（0 ACU）',
 kw=('Aurora の IO の費用が大きく、変動する', 'Aurora I/O-Optimized', '目安は、IO が費用の 25% 以上'),
 story='ファイルの費用は、8 割減りました。次は、データベースです。70 のデータベースが、同じ標準の構成・同じ大きさで作られています。注文は読み書きが激しく、開発用はほとんど使われていません。',
 fig=dict(title='|IO の割合と使う時間|で、4 つに分ける',
  groups=[('acct', 'データアカウント', 1, 0, 4, 2)],
  nodes=dict(c=('cur', '費用の明細', 'IO の割合', 0, 1), o=('aurora', '注文', 'I/O-Optimized', 1, 0), r=('aurora', '会員', '標準のまま', 1, 1), d=('aurora', '開発の 50 個', '0〜2 ACU', 1, 2), s=('savingsplans', 'Database SP', '1 年・35% まで', 2, 0), g=('rds', 'Graviton', '最新の世代', 2, 1), p=('ci-loop', '自動で停止', '5 分使わないと', 2, 2), x=('rds', '古い版', '延長サポート', 3, 1), u=('ci-check', '版の更新', '追加の料金をなくす', 4, 1)),
  edges=[('c', 'o', 1, ''), ('c', 'r', None, ''), ('c', 'd', 2, ''), ('d', 'p', None, ''), ('o', 's', 3, ''), ('r', 'g', None, ''), ('x', 'u', 4, '')],
  steps=['IO の費用が 25% を超える注文は、IO 込みの構成にします。計算と保管の単価は上がりますが、合計は下がります。', '開発用は、サーバーレスにします。使わないと 0 ACU になり、計算の料金がかかりません。', '一年中使う分は、Database Savings Plans で買います。エンジンや種類を変えても続きます。', '標準のサポートが終わった版は、延長サポートの料金がかかります。早めに更新します。']),
 code=dict(title='|使わないと 0 になる|開発用のデータベース', sec='Amazon Aurora ・ CloudFormation', cap='5 分使わないと自動で止まり、接続すると動き始めるもの', lang='yaml',
  src='''DevDb:
  Type: AWS::RDS::DBCluster
  Properties:
    Engine: aurora-postgresql
    EngineVersion: "16.8"
    StorageType: aurora
    ManageMasterUserPassword: true
    MasterUsername: dev
    ServerlessV2ScalingConfiguration:
      MinCapacity: 0
      MaxCapacity: 2
      SecondsUntilAutoPause: 300
DevInstance:
  Type: AWS::RDS::DBInstance
  Properties:
    Engine: aurora-postgresql
    DBClusterIdentifier: !Ref DevDb
    DBInstanceClass: db.serverless''', marks=[(6, 'aurora', '標準の構成です。IO 込みにするときは aurora-iopt1 にします。'), (10, 'MinCapacity: 0', '0 まで下がります。最初の接続は、起動に約 15 秒かかります。'), (12, '300', '接続が残っていると止まりません。接続プールの設定も確かめます。')]),
 table=dict(title='データベースの買い方を、|負荷の形|で選ぶ', cols=['負荷の形', '選ぶもの'], rows=[('一年中、安定して忙しい', 'プロビジョンド ＋ Savings Plans か リザーブド'), ('IO の費用が 25% 以上', 'Aurora I/O-Optimized'), ('波が大きく、予想できない', 'Aurora サーバーレス'), ('使わない時間が長い', 'Aurora サーバーレス（最小 0 ACU）'), ('同じ質問が多い', 'ElastiCache を足し、データベースを小さくする'), ('読み取りだけが多い', 'リードレプリカの自動の増減')], hi=1),
 quiz=[('Aurora MySQL の月の費用は、計算 40 万円・保管 5 万円・IO 55 万円である。費用を下げ、毎月の変動も減らしたい。アプリは変えない。どうするか。',
  [('クラスターのストレージを、Aurora I/O-Optimized に変える', 'IO の料金がなくなり、費用の半分以上が IO のこの例では、合計が下がります。'), ('リードレプリカを 3 台増やす', '計算の費用が増え、IO の料金も残ります。'), ('Aurora の保管を gp3 に変える', 'Aurora の保管は、EBS の種類を選びません。'), ('計算の大きさを 2 倍にする', 'キャッシュで IO が減ることはありますが、計算の費用が 2 倍になります。')]),
  ('開発用の Aurora サーバーレスを最小 0 ACU にしたが、夜間も 0.5 ACU から下がらない。最も考えられる原因はどれか。',
  [('接続プールや監視の接続が残っていて、使っていると判断されている', '利用者の接続がなくなると、自動の停止が始まります。'), ('0 ACU は、本番のアカウントだけで使える', 'アカウントの種類による制限はありません。'), ('保管の容量が大きい', '保管の量は、停止に影響しません。'), ('夜間は、AWS が 0.5 ACU を予約する', 'そのような動作はありません。')])]),

dict(skill='3.4.3', wrong='DynamoDB を最大の量で固定', right='波に合わせて方式を選ぶ',
 need='80 の表の読み書きと保管の費用を、制限のエラーを出さずに下げたい',
 L=[('dynamodb', 'プロビジョンド', '最大の量で固定'), ('ci-warn', '利用率 12%', ''), ('s3', '履歴 9 TB', '読まない')], Lc=['使わない量に払う', '古いデータも同じ単価'],
 R=[('dynamodb', '⑤ オンデマンド', '波のある表'), ('dynamodb', '自動の増減', '安定した表'), ('dynamodb', 'IA クラス', '履歴の表')], Rc=['制限のエラーなし', '費用を 57% 削減'],
 prob='年 1 回の特売に合わせた量で 80 の表を固定し、ふだんの利用率は 12% だった',
 key='「波が予想できない」→ オンデマンド。「安定して高い利用率」→ プロビジョンド ＋ 自動の増減 ＋ 予約',
 kw=('負荷の予想ができない DynamoDB の表', 'オンデマンドキャパシティ', '特売の前はウォームスループットを設定'),
 story='Aurora の費用は、半分になりました。DynamoDB は、3 年前の特売で制限のエラーが出た後、全部の表を大きな量で固定しています。いまのオンデマンドは当時より安くなり、最大の量も先に準備できます。',
 fig=dict(title='|波・古さ・項目の大きさ|の 3 つを見直す',
  groups=[('acct', '通販アカウント', 0, 0, 4, 2)],
  nodes=dict(c=('cloudwatch', '使った量', '表ごと', 0, 1), a=('dynamodb', 'カート', 'オンデマンド', 1, 0), b=('dynamodb', '在庫', 'プロビジョンド', 1, 1), h=('dynamodb', '注文の履歴', '標準-IA', 1, 2), w=('ci-key', 'ウォームスループット', '特売の前', 2, 0), s=('asg', '自動の増減', '70% を目標', 2, 1), t=('ci-loop', 'TTL', '期限で削除', 2, 2), r=('ci-doc', '予約・SP', '安定した分', 3, 1), x=('s3', 'S3 に書き出し', '分析は Athena', 3, 2)),
  edges=[('c', 'a', 1, ''), ('a', 'w', None, ''), ('c', 'b', 2, ''), ('b', 's', None, ''), ('s', 'r', 3, ''), ('c', 'h', 4, ''), ('h', 't', None, ''), ('t', 'x', 5, '')],
  steps=['波の大きいカートは、オンデマンドにします。特売の前は、ウォームスループットで最大の量を準備します。', '一日中安定した在庫は、プロビジョンドと自動の増減にします。', '必ず使う分は、1 年の約束で割引を受けます。', '保管の費用が中心の履歴は、標準-IA のクラスにします。', '期限を過ぎたものは TTL で消し、分析用は S3 に書き出します。TTL の削除に、書き込みの料金はかかりません。']),
 code=dict(title='表ごとに、|方式とクラス|を決める', sec='Amazon DynamoDB ・ CloudFormation', cap='波のあるカートと、読まない履歴の 2 つの表', lang='yaml',
  src='''Cart:
  Type: AWS::DynamoDB::Table
  Properties:
    BillingMode: PAY_PER_REQUEST
    OnDemandThroughput: { MaxWriteRequestUnits: 20000 }
    AttributeDefinitions: [ { AttributeName: pk, AttributeType: S } ]
    KeySchema: [ { AttributeName: pk, KeyType: HASH } ]
    TimeToLiveSpecification: { AttributeName: exp, Enabled: true }
OrderHistory:
  Type: AWS::DynamoDB::Table
  Properties:
    BillingMode: PAY_PER_REQUEST
    TableClass: STANDARD_INFREQUENT_ACCESS
    AttributeDefinitions: [ { AttributeName: pk, AttributeType: S } ]
    KeySchema: [ { AttributeName: pk, KeyType: HASH } ]''', marks=[(5, 'MaxWrite…', '誤ったプログラムによる急な費用の増加を防ぐ、上限です。'), (8, 'exp', '期限の日時を入れる項目です。過ぎると自動で消えます。'), (13, 'INFREQUENT…', '保管は安く、読み書きは高いクラスです。')]),
 table=dict(title='DynamoDB の費用を、|大きい項目|から減らす', cols=['大きい費用', '減らす方法'], rows=[('使わない容量', 'オンデマンドか、自動の増減'), ('保管', '標準-IA クラス・TTL・S3 への書き出し'), ('読み取り', '結果整合性の読み取り（半額）・DAX・キャッシュ'), ('大きな項目', '長い文は S3 に置き、場所だけを保存する'), ('セカンダリインデックス', '必要な項目だけを入れる・使わないものを消す'), ('全件の読み取り', '分析は S3 への書き出しと Athena に移す')], hi=0),
 quiz=[('新しいサービスの DynamoDB の表は、利用が予想できず、テレビで紹介されると数分で 50 倍になる。制限のエラーを避け、使わない時間の費用も減らしたい。どうするか。',
  [('オンデマンドにし、予定のある放送の前は、ウォームスループットを設定する', '使った分だけの料金で、最大の量も先に準備できます。'), ('プロビジョンドで、最大の 50 倍の量を固定する', '使わない時間も、全額がかかります。'), ('プロビジョンドの自動の増減だけにする', '数分の急な増加には、増やすのが間に合わないことがあります。'), ('3 年の予約を買う', '予想できない負荷に、長い約束は向きません。')]),
  ('DynamoDB の表の費用のうち、保管が 70%、読み書きが 30% である。データは消せず、読む回数は少ない。どうするか。',
  [('表のクラスを、標準-IA に変える', '保管の単価が下がります。保管が読み書きの約半分を超えるときに、効果が出ます。'), ('DAX を追加する', '読み取りは減りますが、保管の費用は変わらず、DAX の費用が増えます。'), ('オンデマンドをプロビジョンドに変える', '読み書きの費用だけに影響します。'), ('グローバルテーブルにする', '保管の費用が、複製の数だけ増えます。')])]),

dict(skill='3.4.4', wrong='全バックアップを 7 年残す', right='重要さで期間を変える',
 need='復旧の目標と規則を守りながら、バックアップの費用を下げたい',
 L=[('backup', '全リソース', '毎日・7 年'), ('ebs', '手動の控え', '9,000 個'), ('ci-warn', '月 260 万円', '')], Lc=['開発も 7 年残している', '持ち主の不明な控え'],
 R=[('backup', '⑥ 3 つの計画', 'タグで選ぶ'), ('backup', '長期は月 1 回', '安い保管'), ('ebs', '古い控えは削除', '')], Rc=['費用を 70% 削減', '規則の分は必ず残る'],
 prob='開発用も含めて毎日のバックアップを 7 年残し、費用が本番のデータベースを超えていた',
 key='「長く残すものは月 1 回・コールドストレージ」「重要さをタグで分ける」→ AWS Backup の計画',
 kw=('長期のバックアップの費用を下げる', 'AWS Backup のコールドストレージへの移行', 'コールドは最低 90 日'),
 story='データベースの本体は安くなりました。次に見つかったのは、バックアップです。「念のため」に、開発の環境まで毎日 7 年残す設定でした。退職した人が作った EBS のスナップショットも、9,000 個ありました。',
 fig=dict(title='|3 つの計画|を、タグで割り当てる',
  groups=[('sf', '管理アカウント', 0, 0, 0, 2), ('acct2', '各アカウント', 1, 0, 3, 2)],
  nodes=dict(p=('orgs', 'バックアップポリシー', '組織に配る', 0, 1), g=('backup', '金：注文', '連続＋日次 35 日', 1, 0), s=('backup', '銀：一般', '日次 14 日', 1, 1), d=('backup', '銅：開発', '週 1 回・14 日', 1, 2), m=('backup', '月次', '暖かい保管 30 日', 2, 0), c=('s3gda', 'コールド', '7 年', 3, 0), o=('backup', '大阪のコピー', '7 日だけ', 2, 1), e=('ebs', '古い控え', 'アーカイブ・削除', 3, 2), r=('ci-check', '復元の試験', '月 1 回', 4, 0)),
  edges=[('p', 'g', None, ''), ('p', 's', 1, ''), ('p', 'd', None, ''), ('g', 'm', 2, ''), ('m', 'c', 3, ''), ('g', 'o', 4, ''), ('c', 'r', 5, '')],
  steps=['Backup のタグ（gold・silver・bronze）で、計画を自動で選びます。', '注文だけは、連続バックアップで、35 日以内の任意の時点に戻せるようにします。', '規則で残す月次は、30 日後に安いコールドに移し、7 年で消します。', '大阪へのコピーは、災害のときに使う直近の 7 日だけにします。', '残すだけでなく、毎月、自動で復元して試します。']),
 code=dict(title='|月次だけ|を、安い保管に移す', sec='AWS Backup ・ CloudFormation', cap='毎日と毎月の 2 つの規則を持つ、注文のデータの計画', lang='yaml',
  src='''GoldPlan:
  Type: AWS::Backup::BackupPlan
  Properties:
    BackupPlan:
      BackupPlanName: gold
      BackupPlanRule:
        - RuleName: daily
          TargetBackupVault: !Ref Vault
          ScheduleExpression: cron(0 17 * * ? *)
          EnableContinuousBackup: true
          Lifecycle: { DeleteAfterDays: 35 }
          CopyActions:
            - DestinationBackupVaultArn: !Ref OsakaVaultArn
              Lifecycle: { DeleteAfterDays: 7 }
        - RuleName: monthly
          TargetBackupVault: !Ref Vault
          ScheduleExpression: cron(0 18 1 * ? *)
          Lifecycle:
            MoveToColdStorageAfterDays: 30
            DeleteAfterDays: 2560''', marks=[(9, '17 * *', 'UTC です。日本時間の午前 2 時になります。'), (14, '7', 'コピーは、元と別の期間にできます。'), (19, 'MoveToCold…', 'コールドに移した後、最低 90 日は残ります。対応するリソースを確かめます。')]),
 table=dict(title='控えの種類を、|目的|で分ける', cols=['目的', '選ぶもの', '期間の目安'], rows=[('誤った操作の前に戻す', '連続バックアップ（ポイントインタイム）', '7〜35 日'), ('障害からの復旧', '日次のスナップショット', '14〜35 日'), ('規則による保存', '月次 ＋ コールドストレージ', '数年'), ('リージョンの障害', '別リージョンへのコピー', '直近の数日'), ('めったに使わない EBS の全体の控え', 'EBS スナップショットアーカイブ', '90 日以上')], hi=2),
 quiz=[('規則で、月次のバックアップを 7 年残す。復元は年 1 回以下で、数時間待てる。日次は 35 日でよい。AWS Backup で費用を最小にするには、どうするか。',
  [('日次は 35 日で消し、月次は 30 日後にコールドストレージに移して 7 年で消す', '必要な期間だけを残し、長期の単価も下がります。'), ('日次を 7 年残し、すべて暖かい保管に置く', '2,500 個以上の控えが、高い単価で残ります。'), ('月次を、翌日にコールドに移し、30 日で消す', 'コールドは最低 90 日で、7 年の規則も満たせません。'), ('日次も月次も、別の 3 つのリージョンにコピーする', '要件になく、費用が 4 倍になります。')]),
  ('EBS のスナップショットの費用が高い。毎日の増分の控えを 30 個ずつ持つ。担当者が、すべてを EBS スナップショットアーカイブに移す案を出した。正しい判断はどれか。',
  [('増分の控えをアーカイブすると全体の控えになり、かえって高くなることがあるため、長く残す一部だけを移す', 'アーカイブは、ブロックの全体を保存します。最低 90 日で、復元に最大 72 時間かかります。'), ('アーカイブは無料なので、すべて移す', '単価は低いものの、無料ではありません。'), ('アーカイブに移すと、すぐに復元できる', '復元には、最大 72 時間かかります。'), ('増分の控えは、アーカイブに移せない', '移せますが、全体の控えに変わります。')])]),

dict(skill='3.4.5', wrong='全部のログを永久に残す', right='送る前に絞り、期間を決める',
 need='障害の調査に必要な情報を残しながら、監視の費用を半分にしたい',
 L=[('lambda', '全アプリ', 'DEBUG を出力'), ('cloudwatch', 'ログ', '期限なし'), ('ci-warn', '月 520 万円', '')], Lc=['8 割は一度も検索しない', '利用者 ID ごとの指標'],
 R=[('lambda', '全アプリ', 'INFO 以上'), ('cloudwatch', '⑦ 2 つのクラス', '30 日'), ('s3', '長期は S3', '')], Rc=['取り込みを 70% 削減', '調査の道具は残す'],
 prob='本番で DEBUG のログを出し続け、月 520 万円のうち 8 割が、一度も検索されないログの取り込みだった',
 key='「監視の費用」→ 取り込みを減らす → クラスを下げる → 期間を決める、の順',
 kw=('ログの費用で、最も大きい部分', '取り込みの量', '保管の単価は、取り込みよりずっと低い'),
 story='最後に残ったのは、監視の費用です。障害の後、「もっとログがあれば」と考えて、全アプリの DEBUG を有効にしたままでした。保存の期限もありません。担当者は期限を 30 日にしましたが、費用はほとんど下がりませんでした。',
 fig=dict(title='|送る量・置く場所・期間|の順に減らす',
  groups=[('acct', '各アカウント', 0, 0, 3, 2)],
  nodes=dict(a=('lambda', 'アプリ', 'JSON・INFO', 0, 0), v=('vpcsvc', 'フローログ', '必要な項目', 0, 2), s=('cloudwatch', '標準クラス', '警報に使う', 1, 0), i=('cloudwatch', 'Essentials クラス', '調査だけ', 1, 1), m=('cloudwatch', '指標', '集計して 1 つ', 2, 0), al=('ci-warn', 'アラーム', '', 3, 0), t=('s3', 'S3', 'Parquet', 1, 2), q=('athena', 'Athena', '必要なとき', 2, 2), r=('ci-loop', '保持の期間', '30 日を強制', 2, 1)),
  edges=[('a', 's', 1, ''), ('a', 'i', 2, ''), ('s', 'm', 3, ''), ('m', 'al', None, ''), ('i', 'r', 4, ''), ('v', 't', 5, ''), ('t', 'q', None, '')],
  steps=['エラーと業務の結果は、標準クラスに送ります。警報やすぐの検索に使います。', '調査のときだけ見るログは、Essentials（旧 低頻度アクセス）クラスに送ります。取り込みの単価が半分ほどになります。', 'ログの中の数字を集計し、1 つの指標にします。利用者 ID は、指標の項目にしません。', '期間は、組織の規則で必ず決めます。', '量の多いフローログは、S3 に直接送り、Athena で調べます。']),
 code=dict(title='|送る量とクラス|を、関数の設定で決める', sec='AWS Lambda・CloudWatch Logs ・ CloudFormation', cap='INFO 以上だけを、Essentials クラスのロググループに送る関数', lang='yaml',
  src='''AppLog:
  Type: AWS::Logs::LogGroup
  Properties:
    LogGroupName: /minato/shop/review
    LogGroupClass: ESSENTIALS
    RetentionInDays: 30
ReviewFn:
  Type: AWS::Lambda::Function
  Properties:
    Runtime: python3.13
    Handler: app.handler
    Role: !GetAtt ReviewRole.Arn
    Code: { S3Bucket: !Ref CodeBucket, S3Key: review.zip }
    LoggingConfig:
      LogFormat: JSON
      ApplicationLogLevel: INFO
      SystemLogLevel: WARN
      LogGroup: !Ref AppLog''', marks=[(5, 'ESSENTIALS', '以前の名前は INFREQUENT_ACCESS です。後から変えられません。メトリクスフィルターなどは使えないため、警報に使うログは標準にします。'), (16, 'INFO', 'DEBUG は、送られる前に捨てられます。コードの変更は要りません。'), (17, 'WARN', 'START や END などの記録も減らせます。')]),
 table=dict(title='監視の費用を、|原因ごと|に減らす', cols=['費用の原因', '減らす方法'], rows=[('ログの取り込み', 'ログのレベル・不要な項目の削除・Essentials クラス'), ('ログの保管', '保持の期間・S3 への書き出し'), ('独自の指標が多い', '項目の組み合わせを減らす・埋め込みメトリクス形式で集計'), ('トレース', '抜き取りの割合を決める（エラーは全部）'), ('使わないダッシュボードとアラーム', '3 か月ごとに見直して消す'), ('フローログ・アクセスログ', 'S3 に直接送る')], hi=0),
 quiz=[('CloudWatch Logs の費用の 85% が取り込みである。大半は、障害のときだけ検索するアプリのログで、警報には使わない。検索の機能を残して費用を下げるには、どうするか。',
  [('新しい Essentials（旧 低頻度アクセス）クラスのロググループに送り、DEBUG を止める', '取り込みの単価と量の両方が下がり、Logs Insights で検索できます。'), ('保持の期間を、30 日から 7 日にする', '保管は減りますが、85% の取り込みは変わりません。'), ('ロググループを KMS で暗号化する', '費用は下がりません。'), ('ログを、同じアカウントの別のロググループに複製する', '取り込みが 2 倍になります。')]),
  ('独自の指標の費用が急に増えた。指標には、API 名・状態・利用者 ID の 3 つの項目があり、利用者は 20 万人いる。どう直すか。',
  [('利用者 ID を指標の項目から外し、ログに残して必要なときに検索する', '項目の組み合わせごとに 1 つの指標と数えられるため、利用者の数だけ増えていました。'), ('指標を 1 秒ごとの高解像度にする', '費用は下がりません。'), ('アラームの数を減らす', 'アラームの料金は減りますが、指標の数は変わりません。'), ('指標を、別のリージョンに送る', '指標の数は同じです。')])]),
]
SERVICES = [('s3', 'Amazon S3', '頻度に合わせて、保管のクラスを変える'), ('ebs', 'Amazon EBS', 'gp3 は、容量と性能を別々に決める'), ('efs', 'Amazon EFS', '読まないファイルを、安い階層に移す'), ('aurora', 'Amazon Aurora', 'IO 込みの構成と、0 まで下がるサーバーレス'), ('dynamodb', 'Amazon DynamoDB', 'オンデマンドとプロビジョンド、2 つの表のクラス'), ('savingsplans', 'Database Savings Plans', 'データベースの利用額を 1 年約束する'), ('backup', 'AWS Backup', '計画をタグで割り当て、長期は安い保管に移す'), ('cloudwatch', 'Amazon CloudWatch', 'ログのクラスと期間、指標の数を決める')]
SOURCES = [D + x for x in ('AmazonS3/latest/userguide/storage-class-intro.html|S3：ストレージクラス', 'AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html|S3：ライフサイクルの注意点', 'ebs/latest/userguide/general-purpose.html|EBS：汎用 SSD', 'ebs/latest/userguide/snapshot-archive.html|EBS：スナップショットアーカイブ', 'efs/latest/ug/lifecycle-management-efs.html|EFS：ライフサイクル管理', 'AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-auto-pause.html|Aurora サーバーレス：自動の停止', 'amazondynamodb/latest/developerguide/bp-cost-optimization.html|DynamoDB：費用の最適化', 'aws-backup/latest/devguide/creating-a-backup-plan.html|AWS Backup：計画の作成', 'AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html|CloudWatch Logs：ログクラス')] + ['https://aws.amazon.com/rds/aurora/pricing/|Amazon Aurora の料金']
