# -*- coding: utf-8 -*-
"""SAP-C03 分野4 その1（タスク 4.1：移行とモダナイズ）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='sap-4a', task='4.1', title='移行とモダナイズ', part_title='分野4 その1', task_ja='移行とモダナイズの方法を設計する',
 hero=('調べて、分けて、', '順番に移す'), hero_sub='AWS Transform・AWS Transform MGN・AWS DMS・AWS DataSync・Amazon ECS・ストラングラーフィグ・メインフレーム',
 intro='みなと商店グループの本社データセンターは、14 か月後に契約が切れます。サーバーは 420 台、データベースは 60、メインフレームも 1 台あります。このデッキでは、調べて順番を決める、止める時間を短くして移す、移しながら新しくする、の 3 つを扱います。',
 how_title='移行は、|調べる・移す・新しくする|の順に進める',
 how=[('1. 調べる', 'blue', 'ci-search:一覧と依存|何がつながるか -> ci-list:ウェーブ|移す順番', ['サーバーの一覧と、通信の関係を集めます。', 'アプリごとに、7 つの方法から 1 つを選びます。', '一緒に移すものを、1 つの組にします。']),
      ('2. 移す', 'purple', 'mgn:MGN・DMS|動かしたまま複製 -> ec2:切り替え|短い停止', ['サーバーは、MGN で複製を続けます。', 'データベースは、DMS で変更も追いかけます。', '試験の切り替えをしてから、本番を行います。']),
      ('3. 新しくする', 'green', 'ci-code:古いアプリ|少しずつ -> lambda:新しい部品|1 機能ずつ', ['運用を減らすだけなら、マネージドに替えます。', '大きなアプリは、機能ごとに置き換えます。', '言語の変換は、AWS Transform を使います。'])],
 how_note='移行の問題では、期限・止めてよい時間・アプリを直せるか、の 3 つを最初に読み取ります。「期限が近い」「直さない」なら、リホストが答えになることがほとんどです。',
 goal='14 か月で移し、一部は新しくする', back='8 の間違いを直した構成',
 zones=[('本社', 'blue', 1, ['①ci-search:調査と計画|420 台の依存関係', '④onprem:ファイル|120 TB', '⑦onprem:メインフレーム|COBOL']),
        ('移す道具', 'purple', 1, ['②mgn:MGN|サーバーの複製', '③dms:DMS|データベースの複製', '④datasync:DataSync|ファイルの複製', '⑦awstransform:AWS Transform|変換']),
        ('AWS', 'green', 1, ['②ec2:EC2|そのまま移す', '⑤ecs:ECS・Aurora|運用を減らす', '⑥lambda:新しい部品|1 機能ずつ', '⑧ci-code:.NET のアプリ|Linux で動かす'])],
 links=['a>d', 'b>f', 'c>g', 'd>h', 'e>i', 'g>k'],
 goal_note='みなと商店グループの移行の完成図です。左から、本社、移す道具、AWS です。番号は、このあとのケースの番号と同じです。',
 closing=('期限と停止の時間から、', '方法を選ぶ'),
 rules=[('全部を作り直さない', '期限までに移すものと、時間をかけて新しくするものを分ける'), ('複製を続けて、停止を短くする', 'MGN と DMS は、動かしたまま変更を追いかける'), ('1 機能ずつ、戻せる形で替える', 'ストラングラーフィグで、入口から少しずつ切り替える')],
 next='次は「分野4 その2・災害対策」（タスク 4.2）',
 terms={'リホスト': 'アプリを変えずに、サーバーをそのまま移すこと', 'リプラットフォーム': '大きな作り直しはせず、データベースなどをマネージドに替えて移すこと', 'リファクタリング': 'アプリの構造を変え、クラウド向けに作り直すこと', 'ウェーブ': '同じ時期に、まとめて移すアプリの組', '変更データキャプチャ': '元のデータベースの変更を読み取り、移す先に続けて反映すること（CDC）', 'ストラングラーフィグ': '古いアプリの前に入口を置き、機能を 1 つずつ新しいものに切り替える進め方', '腐敗防止レイヤー': '古いしくみの形を新しい部品に持ち込まないよう、間で変換する部分', 'メインフレーム': '銀行や大きな会社の基幹の処理に使われてきた、大型のコンピューター'})
CASES = [
dict(skill='4.1.1', wrong='台帳の順に移し始める', right='依存関係を調べて組にする',
 need='420 台の移す方法と順番を決め、14 か月で終わる計画を作りたい',
 L=[('ci-list', '台帳', '3 年前'), ('ci-warn', '名前の順に移行', ''), ('onprem', '残ったサーバー', '通信が遅い')], Lc=['つながりを知らずに分断', '使っていない台も移す'],
 R=[('ci-search', '① 調査', '30 日の通信'), ('awstransform', 'AWS Transform', '組と順番'), ('ci-list', '9 つのウェーブ', '')], Rc=['一緒に移すものが分かる', '64 台は廃止'],
 prob='試しに移した在庫のアプリが、本社に残ったデータベースと 1 画面で 300 回通信し、12 秒かかるようになった',
 key='「依存関係を調べ、移す組を作る」→ AWS Transform の評価と、ウェーブの計画',
 kw=('サーバーの一覧と通信から、移す順番を決める', 'AWS Transform（評価・ウェーブの計画）', 'Migration Hub は新規の受け付けを終了'),
 story='分野3 で、AWS の費用は 3 割下がりました。経営会議は、本社データセンターの契約を更新しないと決めました。残りは 14 か月です。担当者は、台帳の上から順に移し始めましたが、最初のアプリが、とても遅くなりました。',
 fig=dict(title='|調べる・選ぶ・組にする|を 1 か月で行う',
  groups=[('onprem', '本社データセンター', 0, 0, 1, 2)],
  nodes=dict(v=('onprem', 'VMware', '380 台', 0, 0), p=('onprem', '物理サーバー', '40 台', 0, 1), c=('ci-tool', '調査の道具', '通信・使用量', 1, 1), t=('awstransform', 'AWS Transform', '分析', 2, 1), m=('ci-branch', '7 つの方法', 'アプリごと', 3, 0), w=('ci-list', 'ウェーブ', '9 組', 3, 1), b=('ci-doc', '費用の比較', '経営に説明', 3, 2), l=('controltower', '移す先の土台', '先に作る', 4, 0), f=('ci-check', 'ウェーブ 1', '小さく試す', 4, 1)),
  edges=[('v', 'c', 1, ''), ('p', 'c', None, ''), ('c', 't', 2, ''), ('t', 'm', 3, ''), ('t', 'w', 4, ''), ('t', 'b', None, ''), ('w', 'f', 5, ''), ('m', 'l', None, '')],
  steps=['サーバーの一覧だけでなく、30 日間の通信と使用量を集めます。月末の処理も入れるためです。', 'AWS Transform が、どのサーバーが 1 つのアプリかを分析します。', 'アプリごとに、そのまま移す・替える・やめるなどの方法を選びます。', '通信の多いものを、同じウェーブに入れます。', '最初のウェーブは、小さく、影響の少ないものにします。手順と時間を確かめます。']),
 code=dict(title='|1 つのウェーブ|の計画を、数字で書く', sec='移行の計画 ・ YAML', cap='依存関係・停止の時間・戻す条件を、組ごとに決めたもの', lang='yaml',
  src='''wave: 3
window: "2027-04-18 01:00-05:00 JST"
apps:
  - name: zaiko            # 在庫
    strategy: replatform
    servers: [ zk-web01, zk-web02, zk-batch01 ]
    database: { from: oracle-19c, to: aurora-postgresql }
    talks_to: [ hacchu, shop ]     # 同じ組か、先に移したもの
    downtime_max: 60m
  - name: hacchu           # 発注
    strategy: rehost
    servers: [ hc-app01, hc-db01 ]
    downtime_max: 120m
rollback:
  decide_by: "03:30"
  when: [ "照合の差が 1 件以上", "応答 p95 が 2 秒超" ]
owner: team-logistics''', marks=[(8, 'talks_to', '通信の多い相手が本社に残ると、画面が遅くなります。'), (9, 'downtime_max', '止めてよい時間が、移す道具を決めます。'), (15, 'decide_by', '戻すかを決める時刻です。後になるほど、戻すのが難しくなります。')]),
 table=dict(title='移行の |7 つの方法|を、条件で選ぶ', cols=['方法', '内容', '向く条件'], rows=[('リタイア', 'やめる', '使っていない'), ('リテイン', 'いまは残す', '規制・更新が近い'), ('リホスト', 'そのまま移す', '期限が近い・直せない'), ('リロケート', 'VMware のまま移す', '大量の VM を短期間で'), ('リパーチェス', '製品を SaaS に替える', '一般の業務（人事・経費）'), ('リプラットフォーム', '一部をマネージドに', '運用を減らしたい'), ('リファクタリング', '作り直す', '変更が多く、価値が高い')], hi=2),
 quiz=[('新しく AWS を使う会社が、600 台の VMware のサーバーを移す。アプリのまとまりと依存関係が分からない。移す組と順番、費用の比較を短い期間で作りたい。どうするか。',
  [('AWS Transform の評価で一覧と通信を取り込み、アプリの組とウェーブの計画を作る', '依存関係の分析から、計画と費用の比較まで行えます。'), ('AWS Migration Hub を新しく設定する', '2025 年 11 月から、新規の利用者は受け付けていません。'), ('IP アドレスの順に、50 台ずつ移す', '通信の多い相手と離れ、遅くなるおそれがあります。'), ('全部を同じ週末に移す', '問題が起きたときの影響が大きく、試す機会もありません。')]),
  ('移したアプリの画面が、0.8 秒から 14 秒になった。EC2 の CPU とメモリには余裕があり、データベースは本社に残っている。原因と対応として最も適切なものはどれか。',
  [('1 画面で何百回も本社のデータベースと往復しているため、アプリとデータベースを同じウェーブで移す', '1 回 20 ミリ秒の往復でも、数百回で数秒になります。'), ('EC2 のインスタンスタイプを大きくする', 'CPU とメモリに余裕があり、往復の遅れは減りません。'), ('CloudFront を前に置く', 'データベースとの往復は、変わりません。'), ('EBS を io2 に変える', 'ディスクの遅れが原因ではありません。')])]),

dict(skill='4.1.2', wrong='夜間に VM を書き出して運ぶ', right='MGN で複製を続ける',
 need='240 台をアプリを変えずに移し、1 台あたりの停止を 1 時間以内にしたい',
 L=[('onprem', 'VM', '止めて書き出し'), ('ci-file', 'イメージ', '9 時間'), ('ec2', 'EC2', '')], Lc=['1 台で一晩かかる', '失敗すると翌週'],
 R=[('onprem', 'サーバー', '動かしたまま'), ('mgn', '② MGN', 'ブロックを複製'), ('ec2', 'EC2', '')], Rc=['停止は 20 分', '試験の切り替えができる'],
 prob='VM を止めて書き出す方法では 1 台 9 時間かかり、240 台を期限までに移せない',
 key='「多数のサーバーを、変えずに、短い停止で」→ AWS Transform MGN（旧 Application Migration Service）',
 kw=('物理・VMware のサーバーをそのまま移す', 'AWS Transform MGN', '継続した複製 ＋ 試験 ＋ 切り替え'),
 story='ウェーブの計画ができました。420 台のうち 240 台は、そのまま移すリホストです。最初のウェーブで、VM を止めてイメージを書き出し、取り込む方法を試しました。1 台に 9 時間かかり、取り込みの失敗も 3 台ありました。',
 fig=dict(title='複製を続け、|試験してから切り替える|',
  groups=[('onprem', '本社', 0, 0, 0, 2), ('acct', '移す先のアカウント', 1, 0, 4, 2)],
  nodes=dict(s=('onprem', 'サーバー', 'エージェント', 0, 1), r=('ec2', '複製用のサーバー', '小さな EC2', 1, 1), e=('ebs', '複製のディスク', '数秒の遅れ', 2, 1), l=('ci-file', '起動の設定', '大きさ・場所', 2, 0), t=('ec2', '試験の EC2', '隔離した VPC', 3, 0), c=('ec2', '本番の EC2', '切り替え', 3, 2), a=('ssm', '起動後の処理', '監視・更新', 4, 2), f=('ci-check', '確認と完了', '複製を止める', 4, 1), dx=('dx', 'Direct Connect', '帯域を制限', 1, 0)),
  edges=[('s', 'r', 1, ''), ('dx', 'r', None, ''), ('r', 'e', None, ''), ('e', 't', 2, ''), ('l', 't', None, ''), ('e', 'c', 3, ''), ('c', 'a', 4, ''), ('a', 'f', 5, '')],
  steps=['サーバーにエージェントを入れ、動かしたまま、ディスクの変更を送り続けます。', '本番に影響しない VPC で、何度でも起動の試験ができます。', '切り替えのときだけ元のアプリを止め、最後の変更が届いてから起動します。', '起動の後に、監視やパッチの設定を自動で入れます。', '1〜2 週間の確認の後に完了とし、複製を止めます。']),
 code=dict(title='|切り替えの日の手順|を、コマンドにする', sec='AWS Transform MGN ・ AWS CLI', cap='複製の遅れを確かめ、ウェーブのサーバーをまとめて切り替えるもの', lang='bash',
  src='''# 1. 複製の遅れと状態を確かめる
aws mgn describe-source-servers \\
  --filters applicationIDs="$APP_ID" \\
  --query 'items[].[sourceServerID,lifeCycle.state,
    dataReplicationInfo.dataReplicationState,
    dataReplicationInfo.lagDuration]' --output table

# 2. 試験の起動（1 週間前までに終える）
aws mgn start-test --source-server-ids $SERVERS

# 3. 本番：元のアプリを止めてから切り替える
aws mgn start-cutover --source-server-ids $SERVERS

# 4. 1 週間の確認の後に、完了とする
aws mgn finalize-cutover --source-server-id "$ID"''', marks=[(6, 'lagDuration', '遅れがないことを確かめてから始めます。'), (9, 'start-test', '試験を省くと、起動の問題が本番で見つかります。'), (15, 'finalize', '複製用のサーバーとディスクが消え、料金が止まります。')]),
 table=dict(title='サーバーを移す道具を、|元の形|で選ぶ', cols=['元の環境', '選ぶもの'], rows=[('物理・VMware・Hyper-V・別のクラウド', 'AWS Transform MGN'), ('VMware の運用をそのまま続ける', 'Amazon Elastic VMware Service'), ('1〜2 台の VM のイメージだけ', 'VM Import/Export'), ('コンテナに入れられる Web のアプリ', 'ECS に載せ替える（リプラットフォーム）'), ('移した後も、災害対策で複製を続ける', 'AWS Elastic Disaster Recovery')], hi=0),
 quiz=[('物理サーバーと VMware のサーバーが合わせて 300 台ある。アプリは変えず、停止は 1 台 30 分以内、本番の前に何度も試したい。どうするか。',
  [('AWS Transform MGN で継続して複製し、試験の起動の後に切り替える', '元を動かしたまま複製し、停止は最後の同期と起動だけになります。'), ('VM Import/Export で、300 台を書き出す', '止めて書き出すため、30 分に収まりません。'), ('AWS DataSync で、OS のディスクを複製する', 'ファイルの複製のためのもので、起動できるサーバーは作れません。'), ('AWS DMS で、サーバーを複製する', 'データベースの中のデータを移すサービスです。')]),
  ('MGN の複製が、いつまでも「遅れ」のまま追い付かない。元のサーバーは 1 秒に 40 MB を書き込み、本社の回線の空きは 200 Mbps である。どう直すか。',
  [('書き込みの量が回線を超えているため、帯域を増やすか、書き込みの少ない時期に分けて複製する', '40 MB/秒は約 320 Mbps で、200 Mbps では追い付きません。'), ('EC2 の本番のインスタンスタイプを大きくする', '起動の後の大きさで、複製の速さは変わりません。'), ('複製を止めて、すぐに切り替える', '届いていない変更が失われます。'), ('エージェントを 2 つ入れる', '回線の量は変わりません。')])]),

dict(skill='4.1.3', wrong='週末に書き出して読み込む', right='DMS で変更を追いかける',
 need='8 TB の Oracle を Aurora PostgreSQL に変え、停止を 1 時間以内にしたい',
 L=[('onprem', 'Oracle 8 TB', '停止'), ('ci-file', '書き出し', '38 時間'), ('aurora', 'Aurora', '')], Lc=['週末に終わらない', '違いの確認ができない'],
 R=[('onprem', 'Oracle', '動かしたまま'), ('dms', '③ DMS', '全件＋変更'), ('aurora', 'Aurora', '')], Rc=['停止は 35 分', '1 行ずつ照合'],
 prob='書き出しと読み込みに 38 時間かかり、週末の停止の時間に収まらず、データベースの移行が中止になった',
 key='「別のエンジン・短い停止」→ DMS Schema Conversion ＋ DMS の全件ロードと CDC',
 kw=('Oracle から Aurora PostgreSQL へ短い停止で', 'DMS の全件ロード ＋ CDC', '型と手続きは先にスキーマ変換'),
 story='サーバーの移行は、毎週進んでいます。在庫のデータベースは Oracle で、ライセンスの更新が高いため、Aurora PostgreSQL に変えます。最初の案は、週末に全部を書き出す方法でしたが、試すと 38 時間かかりました。',
 fig=dict(title='先に形を変え、|変更を追いながら|移す',
  groups=[('onprem', '本社', 0, 0, 0, 2), ('acct', 'データアカウント', 1, 0, 4, 2)],
  nodes=dict(o=('onprem', 'Oracle', '変更ログ', 0, 1), sc=('dms', 'スキーマ変換', '生成 AI の補助', 1, 0), h=('users', '手で直す', '複雑な手続き', 2, 0), d=('dms', 'DMS', '全件 ＋ 変更', 1, 1), a=('aurora', 'Aurora', 'PostgreSQL', 3, 1), v=('ci-check', '検証', '1 行ずつ照合', 2, 2), app=('ecs', '在庫アプリ', '接続先を変更', 4, 1), b=('dms', '戻りの複製', 'Aurora → Oracle', 1, 2)),
  edges=[('o', 'sc', 1, ''), ('sc', 'h', None, ''), ('h', 'a', None, ''), ('o', 'd', 2, ''), ('d', 'a', 3, ''), ('a', 'v', None, ''), ('app', 'a', 4, ''), ('b', 'o', 5, 'dash')],
  steps=['表・索引・手続きを、PostgreSQL の形に変換します。変換できない所は、報告に従って人が直します。', '全件を移す間の変更も記録し、続けて反映します。', '遅れがなくなり、1 行ずつの照合で違いがないことを確かめます。', 'アプリを止め、残りの変更が届いてから、接続先を変えます。', '戻すときに備え、逆向きの複製も用意します。']),
 code=dict(title='|全件と変更|を、1 つのタスクで移す', sec='AWS DMS ・ CloudFormation', cap='在庫の表を移し、検証も行うレプリケーションの設定', lang='yaml',
  src='''StockReplication:
  Type: AWS::DMS::ReplicationConfig
  Properties:
    ReplicationConfigIdentifier: zaiko-to-aurora
    ReplicationType: full-load-and-cdc
    SourceEndpointArn: !Ref OracleEndpoint
    TargetEndpointArn: !Ref AuroraEndpoint
    ComputeConfig:
      MinCapacityUnits: 4
      MaxCapacityUnits: 32
      MultiAZ: true
      ReplicationSubnetGroupId: !Ref DmsSubnets
    ReplicationSettings:
      ValidationSettings: { EnableValidation: true }
      FullLoadSettings: { TargetTablePrepMode: DO_NOTHING }
    TableMappings:
      rules: [ { rule-type: selection, rule-id: "1", rule-name: zaiko,
        rule-action: include,
        object-locator: { schema-name: ZAIKO, table-name: "%" } } ]''', marks=[(5, 'full-load-and-cdc', '全件の後も、変更を反映し続けます。'), (10, '32', 'DMS サーバーレスが、量に合わせて増減します。'), (14, 'Validation', '元と先を 1 行ずつ比べ、違いを表に残します。'), (15, 'DO_NOTHING', '先に作った表を、消さずに使います。')]),
 table=dict(title='データベースの移行は、|エンジンと停止|で選ぶ', cols=['条件', '選ぶもの'], rows=[('同じエンジン・停止できる', '標準の道具（pg_dump・Data Pump など）'), ('同じエンジン・短い停止', 'エンジンの複製機能か、DMS の同種の移行'), ('別のエンジン・短い停止', 'スキーマ変換 ＋ DMS（全件 ＋ 変更）'), ('SQL Server のアプリを大きく直したくない', 'Babelfish for Aurora PostgreSQL'), ('RDS の MySQL から Aurora MySQL', 'Aurora リードレプリカを作って昇格')], hi=2),
 quiz=[('6 TB の Oracle を Aurora PostgreSQL に移す。停止は 1 時間以内で、300 のストアドプロシージャがある。どうするか。',
  [('DMS Schema Conversion で変換と手直しを行い、DMS の全件ロードと CDC で追い付いてから切り替える', '形とコードを先に変え、データは動かしたまま移せます。'), ('AWS Transform MGN で、Oracle のサーバーを移す', 'そのまま EC2 に移すだけで、PostgreSQL にはなりません。'), ('DMS だけで、プロシージャも自動で移す', 'DMS のデータの移行は、プロシージャを変換しません。'), ('Data Pump のファイルを、Aurora に読み込む', 'Oracle 専用の形式で、PostgreSQL では読めません。')]),
  ('DMS の全件ロードは終わったが、CDC の遅れが増え続ける。先の Aurora の CPU は 95% である。最初に試すことはどれか。',
  [('Aurora を一時的に大きくし、ロード中に不要な二次索引とトリガーを外して、反映を速くする', '先の書き込みが追い付いていないためです。索引は切り替えの前に戻します。'), ('元の Oracle を停止する', '変更は止まりますが、業務も止まります。'), ('検証を増やす', '先の読み取りが増え、遅れが大きくなることがあります。'), ('全件ロードを最初からやり直す', '先が遅い原因は、変わりません。')])]),

dict(skill='4.1.3', wrong='120 TB を rsync で送る', right='DataSync で増分を送る',
 need='120 TB の共有ファイルを 3 週間で移し、更新中のファイルも最後にそろえたい',
 L=[('onprem', 'ファイルサーバー', '120 TB'), ('ci-tool', 'rsync', '1 本ずつ'), ('fsx', 'FSx', '')], Lc=['推定 70 日', '失敗に気付かない'],
 R=[('onprem', 'ファイルサーバー', ''), ('datasync', '④ DataSync', '並列・検証'), ('fsx', 'FSx', '')], Rc=['全体で 14 日', '最後の差分は 40 分'],
 prob='自作の転送のスクリプトが途中で止まり、3 日後に、8 万ファイルが届いていないことが分かった',
 key='「大量のファイル・増分・検証・帯域の制限」→ AWS DataSync。「回線では間に合わない」→ 物理の運搬',
 kw=('NFS・SMB から S3・EFS・FSx へ移す', 'AWS DataSync', '権限と日時も引き継ぐ'),
 story='データベースは、35 分の停止で移せました。次は、部門の共有フォルダーと商品画像の、120 TB のファイルです。担当者は使い慣れた道具で送り始めましたが、進みが遅く、途中の失敗にも気付けませんでした。',
 fig=dict(title='|全体・差分・最後の差分|の 3 回で送る',
  groups=[('onprem', '本社', 0, 0, 1, 2), ('acct', '社内の共有アカウント', 3, 0, 4, 2)],
  nodes=dict(n=('onprem', 'Windows の共有', '80 TB', 0, 0), g=('onprem', '画像の NAS', '40 TB', 0, 2), a=('datasync', 'エージェント', 'VM で動かす', 1, 1), dx=('dx', 'Direct Connect', '1 Gbps', 2, 1), t=('datasync', 'タスク', '夜は全帯域', 3, 1), f=('fsx', 'FSx', '権限も引き継ぐ', 4, 0), s=('s3', 'S3', '画像', 4, 2), w=('cloudwatch', '結果の報告', '届いた数', 4, 1)),
  edges=[('n', 'a', 1, ''), ('g', 'a', None, ''), ('a', 'dx', 2, ''), ('dx', 't', None, ''), ('t', 'f', 3, ''), ('t', 's', 4, ''), ('t', 'w', 5, '')],
  steps=['本社に置いたエージェントが、共有フォルダーを読みます。', '圧縮と並列で、専用の接続を通して送ります。日中は 300 Mbps に抑えます。', 'Windows の権限と日時も、そのまま FSx に入ります。', '画像は S3 に入れます。安いクラスを直接指定できます。', '送った後に内容を照合し、結果を報告します。2 回目からは、変わったものだけを送ります。']),
 code=dict(title='|帯域と検証|を決めて、毎晩送る', sec='AWS DataSync ・ CloudFormation', cap='変わったファイルだけを毎晩送り、内容も確かめるタスク', lang='yaml',
  src='''NightlySync:
  Type: AWS::DataSync::Task
  Properties:
    SourceLocationArn: !Ref OnPremSmb
    DestinationLocationArn: !Ref FsxLocation
    Schedule: { ScheduleExpression: "cron(0 13 * * ? *)" }
    Options:
      TransferMode: CHANGED
      VerifyMode: ONLY_FILES_TRANSFERRED
      PreserveDeletedFiles: PRESERVE
      SecurityDescriptorCopyFlags: OWNER_DACL
      BytesPerSecond: 37500000
    TaskReportConfig:
      OutputType: STANDARD
      ReportLevel: ERRORS_ONLY
      Destination:
        S3: { S3BucketArn: !GetAtt Reports.Arn,
              BucketAccessRoleArn: !GetAtt ReportRole.Arn }''', marks=[(8, 'CHANGED', '前回から変わったものだけを送ります。'), (11, 'OWNER_DACL', '持ち主とアクセス権を引き継ぎます。'), (12, '37500000', '300 Mbps です。夜は、実行のときに上限を外します。')]),
 table=dict(title='データを送る方法は、|量と回線|で選ぶ', cols=['条件', '選ぶもの'], rows=[('ファイルを、差分と検証つきで送る', 'AWS DataSync'), ('本社でも使い続けながら、少しずつ S3 へ', 'Storage Gateway（S3 File Gateway）'), ('取引先が SFTP で送る', 'AWS Transfer Family'), ('回線では期限に間に合わない', 'AWS Data Transfer Terminal など、物理の持ち込み'), ('S3 から S3 へ（別のアカウント）', 'S3 バッチレプリケーション・DataSync')], hi=0),
 quiz=[('Windows の共有フォルダー 90 TB を、アクセス権を保って FSx for Windows File Server に移す。1 Gbps の Direct Connect があり、期間は 4 週間、最後の停止は 2 時間以内にしたい。どうするか。',
  [('DataSync で全体を送り、毎晩の差分の後、停止して最後の差分を送る', '90 TB は 1 Gbps で約 10 日で、最後は少ない差分だけになります。'), ('Storage Gateway のテープゲートウェイを使う', 'バックアップの製品のためのもので、共有フォルダーの移行には使えません。'), ('最後の週末に、全部を一度に送る', '約 10 日かかり、2 時間に収まりません。'), ('S3 に置き、利用者に署名付き URL を配る', 'アクセス権と、共有フォルダーの使い方が変わります。')]),
  ('500 TB の動画を、3 週間以内に AWS に移す。回線は 200 Mbps で、増やせない。どう判断するか。',
  [('回線では 200 日以上かかるため、データを持ち込む物理の方法を使う', '500 TB は 200 Mbps で約 230 日です。期限と回線から先に計算します。'), ('DataSync の圧縮で、3 週間に収める', '動画は既に圧縮されており、10 倍以上は縮みません。'), ('S3 Transfer Acceleration を使う', '会社の回線の 200 Mbps の上限は、変わりません。'), ('DMS で、動画を移す', 'データベースの移行のためのサービスです。')])]),

dict(skill='4.1.4', wrong='EC2 に移して同じ運用を続ける', right='マネージドに載せ替える',
 need='アプリを大きく直さず、OS とデータベースの運用の時間を減らしたい',
 L=[('ec2', 'EC2 に Tomcat', '18 台'), ('ec2', 'EC2 に MySQL', '手動の切り替え'), ('users', '運用', '月 160 時間')], Lc=['パッチと控えが手作業', '夜間の障害対応'],
 R=[('ecs', '⑤ ECS on Fargate', '同じアプリ'), ('aurora', 'Aurora MySQL', '自動の切り替え'), ('users', '運用', '月 25 時間')], Rc=['OS の管理がなくなる', 'コードの変更は設定だけ'],
 prob='発注のアプリを EC2 にそのまま移したが、パッチ・控え・切り替えの作業が、本社のときと同じだけ残った',
 key='「大きく直さない・運用を減らす」→ リプラットフォーム（RDS・Aurora・ECS・Fargate）',
 kw=('コードをほぼ変えず、運用の負担を減らす', 'リプラットフォーム', '構造まで変えるのはリファクタリング'),
 story='ファイルも移り、半分のウェーブが終わりました。期限に間に合わせるため、EC2 にそのまま移したアプリも多くあります。データセンターの作業はなくなりましたが、OS のパッチと MySQL の世話は、以前と同じように残りました。',
 fig=dict(title='同じアプリを、|管理の要らない土台|に載せる',
  groups=[('acct', '物流アカウント', 0, 0, 4, 2)],
  nodes=dict(w=('ci-file', '発注の WAR', 'コードは同じ', 0, 0), b=('codebuild', 'コンテナにする', '設定を外へ', 1, 0), r=('ecr', 'ECR', 'スキャン', 2, 0), alb=('alb', 'ALB', '', 2, 1), f=('fargate', 'ECS on Fargate', '3 AZ', 3, 1), s=('secrets', 'Secrets Manager', '接続の情報', 3, 0), a=('aurora', 'Aurora MySQL', '自動の切り替え', 4, 1), e=('elasticache', 'セッション', 'Valkey', 4, 0), o=('ec2', 'EC2 の MySQL', '複製', 3, 2), t=('eventbridge', '夜間の処理', 'タスクの予約', 2, 2)),
  edges=[('w', 'b', 1, ''), ('b', 'r', None, ''), ('alb', 'f', 2, ''), ('s', 'f', None, ''), ('f', 'a', 3, ''), ('o', 'a', 4, 'dash'), ('t', 'f', 5, '')],
  steps=['同じ WAR ファイルを、コンテナに入れます。サーバーに書いていた設定とログは、外に出します。', 'サーバーを管理しない Fargate で動かします。', 'データベースは、控え・切り替え・パッチが自動の Aurora にします。', '複製を使って短い停止で移します。', 'cron で動かしていた処理は、予約したタスクに替えます。']),
 code=dict(title='WAR を、|そのままコンテナ|に入れる', sec='Dockerfile と、タスク定義の一部', cap='アプリを変えず、設定を環境変数で渡すもの', lang='docker',
  src='''FROM public.ecr.aws/docker/library/tomcat:10.1-jre21
RUN rm -rf webapps/* && useradd -r app && chown -R app .
COPY hacchu.war webapps/ROOT.war
COPY context.xml conf/context.xml
USER app
EXPOSE 8080

# タスク定義（抜粋）
#   secrets:
#     - name: DB_PASSWORD
#       valueFrom: arn:aws:secretsmanager:...:hacchu-db
#   environment:
#     - { name: DB_HOST, value: hacchu.cluster-xxxx... }
#   logConfiguration: { logDriver: awslogs }''', marks=[(3, 'hacchu.war', '本社で動いていたものと同じファイルです。'), (4, 'context.xml', 'データベースの宛先を、環境変数から読む形にします。'), (10, 'DB_PASSWORD', 'パスワードは、起動のときに Secrets Manager から渡されます。')]),
 table=dict(title='載せ替える先を、|元の部品|ごとに選ぶ', cols=['元の部品', '載せ替える先', '直す所'], rows=[('EC2 の MySQL・PostgreSQL', 'RDS・Aurora', '接続先'), ('Tomcat・nginx のアプリ', 'ECS on Fargate', '設定・ログ・セッション'), ('RabbitMQ・ActiveMQ', 'Amazon MQ', '接続先（書き直すなら SQS）'), ('Redis・Memcached', 'ElastiCache', '接続先'), ('cron の処理', 'EventBridge Scheduler ＋ ECS タスク', '起動の方法'), ('ファイル共有', 'EFS・FSx', '接続先')], hi=1),
 quiz=[('Java の Web アプリと、自分で管理する PostgreSQL と RabbitMQ がある。コードの変更を最小にして、パッチ・控え・障害の切り替えの作業を減らしたい。どうするか。',
  [('アプリをコンテナにして ECS on Fargate で動かし、Aurora PostgreSQL と Amazon MQ に載せ替える', '同じ接続の方式が使えるため、変更は主に設定だけです。'), ('Lambda・DynamoDB・SQS で作り直す', '運用は減りますが、コードを大きく変えることになります。'), ('EC2 に 3 つとも移し、AMI を定期的に作る', '運用の作業が残ります。'), ('EKS に、PostgreSQL と RabbitMQ も自分で載せる', 'データベースの運用に、Kubernetes の運用が加わります。')]),
  ('Tomcat のアプリを ECS on Fargate に載せ替えたら、デプロイのたびに、利用者がログアウトされる。どう直すか。',
  [('セッションを ElastiCache などの外部に保存する', 'タスクが入れ替わっても、セッションが残ります。'), ('タスクの数を 1 つにする', '入れ替えのときに消えるのは変わらず、可用性も下がります。'), ('Fargate のタスクのメモリを増やす', '入れ替わると、メモリの中のセッションは消えます。'), ('ALB の待ち時間を延ばす', '終わるまでの時間は延びますが、新しいタスクにセッションはありません。')])]),

dict(skill='4.1.5', wrong='一度に全部を作り直す', right='1 機能ずつ置き換える',
 need='15 年使った通販の大きなアプリを、止めずに、機能ごとの部品に分けたい',
 L=[('ec2', '大きなアプリ', '320 万行'), ('ci-warn', '全面の作り直し', '2 年'), ('ci-code', '新しいアプリ', '')], Lc=['途中で価値が出ない', '切り替えの日に失敗'],
 R=[('apigw', '入口', '⑥ 経路を分ける'), ('lambda', '新しい在庫', '1 機能'), ('ec2', '残りは古いまま', '')], Rc=['6 週間で最初の機能', 'すぐに戻せる'],
 prob='2 年の全面の作り直しが、18 か月で仕様に追い付けず中止になり、2 億円が無駄になった',
 key='「止めずに・少しずつ・モノリス」→ ストラングラーフィグ（入口で機能ごとに切り替え）',
 kw=('モノリスを、危険を抑えて段階的に分ける', 'ストラングラーフィグ', '入口は API Gateway・ALB の経路'),
 story='載せ替えで、運用の時間は減りました。通販の中心のアプリは、変更のたびに全体の試験が必要で、1 つの改善に 3 か月かかります。以前、全面の作り直しに失敗しています。今度は、古いアプリを動かしたまま進めます。',
 fig=dict(title='入口で、|機能ごとに行き先|を変える',
  groups=[('acct', '通販アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '同じ URL', 0, 1), g=('apigw', '入口', '経路の設定', 1, 1), n=('lambda', '新しい在庫', '', 2, 0), nd=('dynamodb', '在庫の表', '専用', 3, 0), o=('ec2', '古いアプリ', '残りの機能', 2, 2), od=('aurora', '古い DB', '', 3, 2), e=('eventbridge', '変更のイベント', 'DMS・CDC', 4, 1), a=('ci-branch', '変換の層', '古い形を隠す', 3, 1)),
  edges=[('u', 'g', None, ''), ('g', 'n', 1, ''), ('n', 'nd', None, ''), ('g', 'o', 2, ''), ('o', 'od', None, ''), ('od', 'e', 3, ''), ('e', 'nd', None, ''), ('o', 'a', 4, ''), ('a', 'n', None, '')],
  steps=['/stock への要求だけを、新しい部品に送ります。最初は 5% から始めます。', 'ほかの要求は、古いアプリのままです。お客様の URL は変わりません。', '古いデータベースの変更をイベントで流し、2 つのデータをそろえます。', '古いアプリからは、変換の層を通して新しい在庫を呼びます。古い形が、新しい部品に入りません。']),
 code=dict(title='入口の経路で、|少しずつ切り替える|', sec='Elastic Load Balancing ・ CloudFormation', cap='/stock の 10% だけを、新しい部品に送る規則', lang='yaml',
  src='''StockRule:
  Type: AWS::ElasticLoadBalancingV2::ListenerRule
  Properties:
    ListenerArn: !Ref HttpsListener
    Priority: 10
    Conditions:
      - Field: path-pattern
        PathPatternConfig: { Values: [ "/stock/*" ] }
    Actions:
      - Type: forward
        ForwardConfig:
          TargetGroups:
            - { TargetGroupArn: !Ref LegacyTargets, Weight: 90 }
            - { TargetGroupArn: !Ref NewStockTargets, Weight: 10 }
          TargetGroupStickinessConfig:
            { Enabled: true, DurationSeconds: 3600 }
# 既定の規則は、LegacyTargets のまま残す''', marks=[(8, '/stock/*', '最初に分ける機能です。変更が多く、つながりの少ないものを選びます。'), (14, 'Weight: 10', '問題があれば、0 に戻すだけです。'), (15, 'Stickiness', '同じ人が、新旧を行き来しないようにします。')]),
 table=dict(title='分ける順番は、|価値とつながり|で決める', cols=['機能', '変更の頻度', 'つながり', '判断'], rows=[('在庫の照会', '多い', '少ない', '最初に分ける'), ('画像の処理', '少ない', '少ない', '2 番目。負荷が下がる'), ('おすすめ', '多い', '中くらい', '3 番目'), ('注文と決済', '多い', '多い', 'しくみに慣れてから'), ('古い帳票', 'なし', '多い', '分けずに、廃止を検討')], hi=0),
 quiz=[('12 年使った大きな Java のアプリを、サービスを止めずに、マイクロサービスへ変える。早く価値を出し、問題があればすぐに戻したい。どうするか。',
  [('前に ALB か API Gateway を置き、機能ごとに新しい部品へ経路を切り替える', 'ストラングラーフィグです。1 つずつ公開でき、経路を戻せば元に戻ります。'), ('新しいアプリを全部作り、完成した日に切り替える', '価値が出るのが遅く、切り替えの危険が大きくなります。'), ('アプリをそのまま、大きな EC2 に移す', 'リホストで、分けることにはなりません。'), ('データベースだけを、先に 12 個に分ける', 'アプリの変更が一度に必要になり、危険が大きくなります。')]),
  ('在庫を新しい部品に分けた後、注文の処理で「注文を記録し、在庫を減らす」を 1 つのトランザクションにできなくなった。整合性を保つには、どうするか。',
  [('Step Functions などでサーガにし、失敗したら取り消しの処理を行う', '部品ごとの処理をつなぎ、途中の失敗を打ち消します。'), ('新旧のデータベースに、2 相コミットを使う', 'DynamoDB と Aurora の間では使えず、部品どうしのつながりも強くなります。'), ('在庫の更新が失敗しても、無視する', '在庫の数が合わなくなります。'), ('注文のアプリから、在庫の表を直接書き換える', '部品の境界がなくなり、分けた意味がなくなります。')])]),

dict(skill='4.1.6', wrong='COBOL を手で書き直す', right='理解してから段階的に変える',
 need='資料のない 480 万行の COBOL の会計を、期限の中で安全に AWS へ移したい',
 L=[('onprem', 'メインフレーム', '40 年'), ('users', '分かる人は 2 人', ''), ('ci-code', '手で書き直し', '')], Lc=['仕様書がない', '結果が合うか確かめられない'],
 R=[('onprem', 'メインフレーム', ''), ('awstransform', '⑦ AWS Transform', '分析と変換'), ('ecs', 'Java のアプリ', '')], Rc=['規則を文書にできる', '新旧の結果を照合'],
 prob='会計の COBOL が分かる社員は 2 人で、2 年以内に退職する。仕様書は 1998 年から更新されていない',
 key='「メインフレーム・COBOL・資料がない」→ AWS Transform for mainframe（分析・文書化・変換）',
 kw=('COBOL の依存関係の分析と、Java への変換', 'AWS Transform for mainframe', '変更の少ない部分はそのまま、多い部分は作り直す'),
 story='通販のアプリの分割は、順調です。最後まで残っていたのが、会計のメインフレームです。480 万行の COBOL があり、夜間の処理は 1,200 本です。外部の会社の見積もりは、手での書き直しに 4 年でした。データセンターの期限に間に合いません。',
 fig=dict(title='|分析・分割・変換・照合|の順に進める',
  groups=[('onprem', '本社', 0, 0, 0, 2), ('acct', '会計アカウント', 1, 0, 4, 2)],
  nodes=dict(m=('onprem', 'メインフレーム', 'COBOL・JCL・Db2', 0, 1), s=('s3', '資産', 'コードと定義', 1, 1), t=('awstransform', '分析', '依存・業務の規則', 2, 1), d=('ci-doc', '仕様書', '人が確認', 2, 0), r=('ci-code', '変換', 'COBOL → Java', 3, 0), n=('ci-code', '作り直し', '請求だけ', 3, 1), e=('ecs', '新しい会計', '', 4, 0), a=('aurora', 'Aurora', 'Db2 から', 4, 1), v=('ci-check', '結果の照合', '3 か月の並行', 3, 2), x=('ci-warn', '使わない', '3 割を廃止', 2, 2)),
  edges=[('m', 's', 1, ''), ('s', 't', None, ''), ('t', 'd', 2, ''), ('t', 'x', None, ''), ('d', 'r', 3, ''), ('t', 'n', None, ''), ('n', 'a', None, ''), ('r', 'e', 4, ''), ('v', 'n', 5, 'dash')],
  steps=['COBOL・JCL・データの定義を集めます。足りないものも、この段階で分かります。', '依存関係と業務の規則を取り出し、仕様書の案を作ります。分かる 2 人が確かめます。', '変更の少ない部分は、同じ動きのまま Java に変換します。請求のように変えたい部分は、作り直します。', '夜間の処理は、AWS Batch か ECS で動かします。', '3 か月間、新旧に同じデータを入れ、結果を 1 円まで照合します。']),
 code=dict(title='新旧の|結果を 1 円まで照合|する', sec='Amazon Athena ・ SQL', cap='同じ日の残高を比べ、違いのある勘定だけを出すもの', lang='sql',
  src='''WITH diff AS (
  SELECT
    COALESCE(o.kanjo, n.kanjo) AS kanjo,
    COALESCE(o.zandaka, 0)     AS old_yen,
    COALESCE(n.zandaka, 0)     AS new_yen
  FROM mainframe_zandaka o
  FULL OUTER JOIN aws_zandaka n
    ON o.kanjo = n.kanjo AND o.hizuke = n.hizuke
  WHERE COALESCE(o.hizuke, n.hizuke) = DATE '2027-06-30'
)
SELECT kanjo, old_yen, new_yen, new_yen - old_yen AS sa
FROM diff
WHERE old_yen <> new_yen
ORDER BY ABS(new_yen - old_yen) DESC;''', marks=[(7, 'FULL OUTER', '片方だけにある勘定も見つけます。'), (9, '06-30', '月末・四半期末・年度末の処理を、必ず含めます。'), (13, '<>', '丸めの方法の違いで、1 円の差が出ることがあります。原因を 1 件ずつ記録します。')]),
 table=dict(title='メインフレームの進め方を、|変更の多さ|で選ぶ', cols=['進め方', '内容', '向く部分'], rows=[('廃止', '使っていないものを捨てる', '実行の記録がない処理'), ('リプラットフォーム', 'COBOL のまま、実行の環境を移す', '変更がなく、期限が近い'), ('自動のリファクタリング', 'COBOL を Java に変換する', '動きを変えずに、技術者を確保したい'), ('作り直し（リイマジン）', '業務の規則から、新しく設計する', '変更が多く、価値が高い'), ('データだけの連携', '変更を AWS に複製する', '分析を先に始めたい')], hi=2),
 quiz=[('資料のない 300 万行の COBOL がある。業務の規則を文書にし、動きを変えずに Java へ変換して AWS で動かしたい。期間を短くするには、どうするか。',
  [('AWS Transform for mainframe で分析と文書化を行い、分けた単位ごとに Java へ変換し、結果を照合する', '依存関係の分析から変換・試験まで、AI の補助で進められます。'), ('AWS Transform MGN で、メインフレームのディスクを複製する', 'x86 のサーバーのためのもので、メインフレームは動かせません。'), ('COBOL を 1 行ずつ、手で Python に直す', '期間が長く、抜けも確かめにくくなります。'), ('AWS DMS で、COBOL のプログラムを変換する', 'データの移行のサービスで、プログラムは変換しません。')]),
  ('変換した会計のアプリは、単体の試験にすべて合格した。本番に切り替える前に、最も重要な確認はどれか。',
  [('月末や年度末を含む期間、新旧に同じ入力を与え、出力をすべて照合する', '資料にない規則や丸めの違いは、実際のデータの照合で見つかります。'), ('Java のコードの行数が、COBOL より少ないこと', '行数は、正しさを示しません。'), ('開発者が画面を 1 日使ってみること', '月末や例外の処理は、確かめられません。'), ('CPU の利用率が低いこと', '結果の正しさは分かりません。')])]),

dict(skill='4.1.6', wrong='Windows のまま使い続ける', right='.NET を Linux で動かす',
 need='48 の .NET Framework のアプリの、Windows と SQL Server の費用を下げたい',
 L=[('ec2', 'Windows の EC2', '48 のアプリ'), ('rds', 'SQL Server', 'Enterprise'), ('ci-warn', 'ライセンス', '費用の 55%')], Lc=['コンテナの密度が低い', '更新の期限も近い'],
 R=[('awstransform', '⑧ AWS Transform', 'コードを変換'), ('ecs', 'Linux の Fargate', '.NET 10'), ('aurora', 'Aurora PostgreSQL', '')], Rc=['ライセンスの費用がゼロ', 'Graviton も使える'],
 prob='48 の .NET Framework のアプリの費用の 55% が、Windows と SQL Server のライセンスだった',
 key='「.NET Framework・Windows のライセンスの費用」→ クロスプラットフォームの .NET に変え、Linux で動かす',
 kw=('.NET Framework を、Linux で動く .NET に変える', 'AWS Transform（Windows のモダナイズ）', 'SQL Server は Aurora PostgreSQL へ'),
 story='メインフレームの変換が始まり、データセンターを空にする見通しが立ちました。移した後の費用を見ると、Windows のアプリの割合が高くなっています。1 つずつ手で直すと、48 のアプリに 6 年かかる見積もりでした。',
 fig=dict(title='|コード・データベース・配置|を一緒に変える',
  groups=[('acct', '業務アカウント', 1, 0, 4, 2)],
  nodes=dict(g=('ci-branch', 'リポジトリ', '48 のアプリ', 0, 1), t=('awstransform', 'AWS Transform', '評価と変換', 1, 1), c=('ci-code', '.NET の変換', 'Framework → 10', 2, 0), d=('dms', 'DB の変換', 'T-SQL → PL/pgSQL', 2, 2), p=('users', '人の確認', 'プルリクエスト', 3, 0), f=('fargate', 'Linux の Fargate', '', 4, 0), a=('aurora', 'Aurora', 'PostgreSQL', 4, 2), w=('ec2', '残すもの', 'Windows 専用の部品', 3, 1)),
  edges=[('g', 't', 1, ''), ('t', 'c', 2, ''), ('t', 'd', 3, ''), ('c', 'p', None, ''), ('p', 'f', 4, ''), ('d', 'a', None, ''), ('t', 'w', 5, 'dash')],
  steps=['リポジトリを読み取り、アプリごとの難しさと、依存する部品を調べます。', '.NET Framework のコードを、Linux でも動く新しい .NET に変えます。', 'SQL Server の表・手続き・アプリの中の SQL を、PostgreSQL の形に変えます。', '変更はプルリクエストになります。人が確認し、自動テストを通してから公開します。', 'Windows だけの部品を使うアプリは残し、置き換えるかを後で決めます。']),
 code=dict(title='変換の後の|違いやすい所|を試験する', sec='.NET 10 ・ xUnit（C#）', cap='Linux に移すと変わりやすい、日時と文字コードの試験', lang='csharp',
  src='''public class LinuxPortTests
{
    [Fact]
    public void Tokyo_time_zone_is_found()
    {
        var tz = TimeZoneInfo.FindSystemTimeZoneById("Asia/Tokyo");
        Assert.Equal(TimeSpan.FromHours(9), tz.BaseUtcOffset);
    }

    [Fact]
    public void Shift_jis_csv_is_read()
    {
        Encoding.RegisterProvider(
            CodePagesEncodingProvider.Instance);
        var path = Path.Combine("data", "torihiki.csv");
        var sjis = Encoding.GetEncoding("shift_jis");
        var text = File.ReadAllText(path, sjis);
        Assert.Contains("みなと商店", text);
    }
}''', marks=[(6, 'Asia/Tokyo', 'Windows の名前（Tokyo Standard Time）との違いで、失敗しやすい所です。'), (13, 'RegisterProvider', '新しい .NET では、Shift_JIS は登録しないと使えません。'), (15, 'Path.Combine', '区切りの文字と大文字小文字の扱いが、Linux では変わります。')]),
 table=dict(title='Microsoft のアプリの費用を、|直せる度合い|で下げる', cols=['直せる度合い', '選ぶもの'], rows=[('直せない・Windows 専用', 'EC2 の大きさの見直し・BYOL（Dedicated Hosts）'), ('設定だけ', 'SQL Server を Enterprise から Standard へ'), ('アプリの SQL は変えたくない', 'Babelfish for Aurora PostgreSQL'), ('コードを直せる', '.NET（Linux）＋ Fargate ＋ Aurora PostgreSQL'), ('大量の古い言語の版を上げる', 'AWS Transform custom（Java・Python・Node.js など）')], hi=3),
 quiz=[('60 の .NET Framework のアプリと SQL Server がある。ライセンスの費用をなくし、コンテナで動かしたい。ソースコードはあり、短い期間で多くのアプリを直したい。どうするか。',
  [('AWS Transform の Windows のモダナイズで、.NET と SQL Server の両方を変換し、Linux のコンテナで動かす', 'コードとデータベースをまとめて変換し、人は確認と試験に集中できます。'), ('Windows コンテナに入れ、ECS で動かす', 'コンテナにはなりますが、Windows のライセンスの費用が残ります。'), ('AWS Transform MGN で、EC2 に移す', 'そのまま移すため、ライセンスの費用が残ります。'), ('RDS for SQL Server の Enterprise に移す', '運用は減りますが、ライセンスの費用が残ります。')]),
  ('120 のリポジトリの Java 8 のアプリを、Java 21 に上げたい。書き換えの規則は社内で共通で、試験も自動化されている。どう進めるか。',
  [('AWS Transform custom で変換を定義し、数個で試してから、全リポジトリに順に適用する', '同じ変換を繰り返し使え、結果を試験とプルリクエストで確かめられます。'), ('120 のチームに、手順書を送る', '品質と時期がそろわず、時間がかかります。'), ('Lambda に、すべて作り直す', '版を上げるだけの目的には、変更が大きすぎます。'), ('Java 8 のまま、コンテナに入れる', '版は上がらず、更新の問題が残ります。')])]),
]
SERVICES = [('awstransform', 'AWS Transform', '評価・計画と、VMware・メインフレーム・Windows の変換'), ('mgn', 'AWS Transform MGN', 'サーバーを継続して複製し、短い停止で切り替える'), ('dms', 'AWS DMS', 'データベースの変換と、変更の追いかけ'), ('datasync', 'AWS DataSync', 'ファイルを、差分と検証つきで送る'), ('fargate', 'Amazon ECS on Fargate', 'サーバーを管理せずに、コンテナを動かす'), ('aurora', 'Amazon Aurora', '控えと切り替えが自動のデータベース'), ('apigw', 'Amazon API Gateway・ALB', '経路で、新旧の部品を切り替える'), ('controltower', 'AWS Control Tower', '移す先のアカウントの土台を作る')]
SOURCES = [D + x for x in ('transform/latest/userguide/what-is-service.html|AWS Transform の概要', 'transform/latest/userguide/transform-app-mainframe.html|AWS Transform：メインフレーム', 'mgn/latest/ug/what-is-application-migration-service.html|AWS Transform MGN の概要', 'migrationhub/latest/ug/migrationhub-availability-change.html|Migration Hub の提供の変更', 'dms/latest/userguide/CHAP_SchemaConversion.html|DMS：スキーマ変換', 'dms/latest/userguide/CHAP_Validating.html|DMS：データの検証', 'datasync/latest/userguide/what-is-datasync.html|AWS DataSync の概要', 'prescriptive-guidance/latest/large-migration-guide/migration-strategies.html|移行の 7 つの方法', 'prescriptive-guidance/latest/cloud-design-patterns/strangler-fig.html|ストラングラーフィグパターン')] + ['https://aws.amazon.com/transform/windows/|AWS Transform：Windows のモダナイズ']
