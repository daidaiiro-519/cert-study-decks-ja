# -*- coding: utf-8 -*-
"""SAP-C03 分野4 その1（タスク 4.1：移行とモダナイズ）の原稿。"""
META = dict(gl_per=10,
 id='sap-4a',
 task='4.1',
 title='移行とモダナイズ',
 part_title='分野4 その1',
 task_ja='移行とモダナイズの方法を設計する',
 hero=('調べて、分けて、', '順番に移す'),
 hero_sub='AWS Transform・AWS Transform MGN・AWS DMS・AWS DataSync・Amazon ECS・Amazon Aurora・Application Load Balancer',
 intro='コストが 3 割下がり、本社データセンターの契約を更新しないと決めました。14 か月での 420 台の移行とモダナイゼーションを、8 つのケースで設計します。',
 how_title='移行は、|計画 → 移行 → モダナイゼーション|の順に設計する',
 how=[('1. 計画', 'blue', 'awstransform:AWS Transform|依存関係を分析 -> ci-list:移行ウェーブ|9 つに分ける', ['サーバーの一覧と、通信の関係を収集します。', 'アプリごとに、7 つの移行戦略から選びます。', '依存するアプリは、同じウェーブで移行します。']), ('2. 移行', 'purple', 'mgn:MGN と DMS|変更も複製 -> ec2:切り替え|短い停止', ['サーバーは、MGN で複製を続けます。', 'データベースは、DMS の CDC で同期します。', 'ファイルは、DataSync で差分を転送します。']), ('3. モダナイゼーション', 'green', 'ec2:既存のアプリ|EC2 で実行 -> fargate:ECS on Fargate|コンテナで実行', ['運用を減らすなら、リプラットフォームです。', '大きなアプリは、機能ごとに切り替えます。', 'COBOL と .NET は、変換して移行します。'])],
 goal='本社の 420 台を、短い停止時間で AWS に移行できる構成',
 back='8 つの間違いを直した構成',
 closing=('稼働中に複製して移行し、', '機能ごとにモダナイズする'),
 rules=[('依存するアプリは、同じウェーブで移行する', '通信のデータを 30 日間集め、AWS Transform で分析'), ('稼働中に複製し、停止を短くする', 'サーバーは MGN、DB は DMS、ファイルは DataSync'), ('大きなアプリは、1 機能ずつ切り替える', 'ALB の経路を戻せば、すぐに切り戻せる')],
 next='次は「分野4 その2・災害対策」（タスク 4.2）',
 terms={'移行ウェーブ': '依存するアプリやサーバーを、同じ時期にまとめて移行する単位', 'リパーチェス': '移行戦略 7R の 1 つ。既存のアプリを、SaaS などの別の製品に切り替える方法', 'リテイン': '移行戦略 7R の 1 つ。移行せずに、既存の環境に残す方法', '切り戻し': '切り替えの後に問題が見つかったとき、元の環境に戻すこと', 'RVTools': 'VMware の仮想マシンの一覧を、Excel や CSV に書き出すツール', 'ステージングエリア': 'MGN が、複製用の EC2 と EBS を配置する、移行先のアカウントのサブネット', 'レプリケーションサーバー': 'MGN が自動で起動し、ディスクの変更を受け取って EBS に書き込む EC2', 'エージェントレス': 'サーバーにソフトウェアを入れずに行う方式。MGN では、vCenter 経由の複製を指す', 'ファイナライズ': 'MGN で移行の完了を確定し、複製を終了する操作', 'エージェント': 'サーバーや仮想マシンにインストールし、データを読み取って AWS に送るソフトウェア', '全件ロード': 'DMS で、移行元の既存のデータをすべてコピーする処理', 'スキーマ': 'データベースの表・列・型・索引などの構造の定義', 'PL/SQL': 'Oracle のストアドプロシージャなどを書く言語', 'サプリメンタルロギング': 'Oracle の変更ログに、行を特定する列の値も記録する設定', 'データ検証': 'DMS が、移行元と移行先のデータを 1 行ずつ比較する機能', 'Babelfish': 'SQL Server の通信プロトコルと T-SQL を使えるようにする、Aurora PostgreSQL の機能', 'NTFS': 'Windows のファイルシステム。ファイルごとにアクセス権を設定できる', 'バイナリログ': 'MySQL が、データの変更を順番に記録するログ', 'WAR': 'Java の Web アプリを 1 つにまとめたファイル', 'セッション': 'ログイン中の利用者の状態を保存したデータ', '腐敗防止レイヤー': '新旧のシステムの間で、データの形式と用語を変換する層（Anti-corruption layer）', 'strangler fig': '既存のアプリを、機能ごとに新しいサービスへ段階的に置き換えるパターン', 'サーガ': '複数のサービスの処理を順に実行し、失敗したら補償トランザクションで取り消すパターン', '加重ルーティング': '重みの割合で、リクエストを複数のターゲットグループに振り分ける設定', 'COBOL': 'メインフレームの業務アプリで広く使われてきたプログラミング言語', 'JCL': 'メインフレームで、ジョブの実行順と入出力を定義する言語', 'コピーブック': 'COBOL で、複数のプログラムが共有するデータの定義', '業務ルール': '計算式や判定の条件など、プログラムに書かれた業務の決まり', '.NET Framework': 'Windows だけで動く、以前の世代の .NET の実行環境', 'カバレッジ': '単体テストで実行されたコードの割合', 'Shift_JIS': '古い日本語のシステムで使われる文字コード'},
 d_how='''章 タスク 4.1 で問われるのは、検出と計画、リホスト、データの移行、リプラットフォーム、リファクタリング、レガシーのモダナイゼーションの 6 つです。
章 選ぶ条件は、移行の期限、許容できる停止時間、コードを変更できるかどうかの 3 つです。
読 左の列がケース 1、中央の列がケース 2〜4、右の列がケース 5〜8 です。期限のあるアプリは中央の方法で先に移行し、その後に右の列へ進みます。''',
 d_task='''章 サーバーの依存関係を分析し、リホストやリプラットフォームなどの移行戦略と、移行ウェーブを決めます。
章 MGN・DMS・DataSync で、稼働中のサーバー・データベース・ファイルを複製し、短い停止で切り替えます。
章 マネージドサービス・strangler fig パターン・AWS Transform で、移行したアプリをモダナイズします。
読 ケース 1 が計画、ケース 2〜4 がサーバーとデータの移行、ケース 5・6 がリプラットフォームとリファクタリング、ケース 7・8 がレガシーの変換です。''',
 goal_g='''
 s=server:本社のサーバー／420 台 | g=mgn:AWS Transform MGN／240 台の複製#2 | e=ec2:Amazon EC2／リホストしたアプリ | f=fargate:AWS Fargate／発注アプリ#5
 o=server:Oracle／在庫 8 TB | d=dms:AWS DMS／全件と変更の複製#3 | p=aurora:Amazon Aurora／在庫の DB#3 | l=alb:Application Load Balancer／販売管理の経路#6
 n=server:ファイルサーバー／120 TB | y=datasync:AWS DataSync／差分の転送#4 | x=fsx:Amazon FSx／共有フォルダー#4 | w=lambda:AWS Lambda／価格サービス#6
 m=server:メインフレーム／COBOL の会計 | t=awstransform:AWS Transform／計画とコードの変換#1,7,8 | j=ecs:Amazon ECS／会計の Java#7 | k=fargate:AWS Fargate／Linux の .NET#8
 [dc 本社データセンター] s o n m
 s>g; g>e; e>f; o>d; d>p; n>y; y>x; m>t; t>j; t>k; l>w''',
 d_goal='''章 420 台のうち、240 台をリホスト、64 台をリタイアにし、残りをリプラットフォームやリファクタリングで移行しました。
章 サーバー・データベース・ファイルの移行は、稼働中に複製し、短い停止で切り替えるという順番が同じです。
読 左の列が本社、2 列目が移行のサービス、右の 2 列が移行先です。上の 3 段は、サーバー・データベース・ファイルの移行です。
読 いちばん下の段は、AWS Transform による COBOL と .NET の変換です。右の列の ALB と Lambda は、前から AWS にある販売管理アプリの分割です。''',
 no=('照合', 'キャパシティー', 'ドメイン', 'バージョン', 'レイヤー', 'アカウント', 'パターン', 'タスク', 'ジョブ', 'クラス', 'ライター', 'Database', 'Data', '分析', 'Streams'),
 names={'AWS Transform 検出ツール': ('社内のサーバーの構成・使用率・通信を収集する、AWS Transform の仮想アプライアンス。', 'https://docs.aws.amazon.com/transform/latest/userguide/discovery-tool-configure.html'), 'DataSync エージェント': ('社内の仮想マシンで動き、ファイルを読み取って AWS DataSync に転送するソフトウェア。', 'https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html')})
CASES = [
dict(skill='4.1.1',
 t='|AWS Transform| で依存関係を分析し、移行ウェーブを計画する',
 wrong='台帳の順にサーバーを移行する',
 right='依存関係でウェーブを分ける',
 need='420 台の移行戦略と順番を決め、14 か月以内に終わる計画を作りたい',
 cmp='''
 v=server:本社のサーバー／420 台 | t+=awstransform:AWS Transform／依存関係の分析 | e=ec2:在庫のアプリ
 o=server:在庫の Oracle | . | d+=aurora:在庫の DB
 [dc 本社データセンター] v o
 - v>e bad 台帳の名前の順; e>o bad 1 画面 300 往復
 + v>t 通信; t>e 同じウェーブ; o>d; e>d''',
 prob='台帳の名前の順に移行した在庫のアプリが、本社に残ったデータベースと 1 画面で 300 回通信し、表示に 12 秒かかった',
 key='「依存関係が分からない」「移行の順番を決める」→ AWS Transform でアプリを分類し、移行ウェーブを計画',
 kw=('経営層の承認のために、AWS に移行した後のコストを短期間で見積もりたい', 'AWS Transform の評価（ビジネスケース）', 'サーバーの一覧から、移行後のコストを試算する'),
 d='''場 分野 3 で、AWS のコストは月 4,900 万円に下がりました。経営会議は、本社データセンターの契約を更新しないと決めました。残りは 14 か月です。
場 担当者が台帳の上から順に移行すると、最初の在庫のアプリの画面が 0.8 秒から 12 秒に遅くなりました。アプリは本社に戻しました。
し 往復の遅延と処理を合わせて 1 回 40 ミリ秒でも、300 回で 12 秒です。通信の回数が多いほど、離れた影響が大きくなります。
し AWS Transform は、サーバー名・サーバー間の通信・業務の条件から、サーバーをアプリごとに分類し、移行ウェーブを作ります。
ほ Migration Hub と Application Discovery Service は、2025 年 11 月 7 日に新規の受付を終了しました。後継は AWS Transform です。
試 「移行の前に、構成と依存関係を把握する」→ AWS Transform、「サーバーを複製して切り替える」→ AWS Transform MGN です。''',
 fig=dict(title='|30 日間の通信|を分析し、9 つの移行ウェーブに分ける', g='''
 v=server:VMware／380 台 | k=awstransform:AWS Transform 検出ツール／構成と通信 | t=awstransform:AWS Transform／分類と計画 | m=ci-branch:移行戦略／アプリごとに選ぶ | w=ci-list:移行ウェーブ／9 つ
 p=server:物理サーバー／40 台 | . | b=ci-doc:ビジネスケース／コストの試算 | . | f=mgn:AWS Transform MGN／ウェーブ 1 から実行
 [dc 本社データセンター] v k p
 v>k 1; p>k CSV; k>t 2; t>m 3; t>b; m>w 4; w>f 5''', steps=['検出ツールを VMware に配置し、構成・使用率・通信を 30 日間収集します。物理サーバーは CSV で登録します。', '収集した結果を書き出し、AWS Transform に取り込みます。30 日間にすると、月末の処理の通信も含まれます。', 'アプリごとに、7 つの移行戦略から 1 つを選びます。使われていない 64 台はリタイアにします。', '通信の多いアプリとデータベースを、同じ移行ウェーブに入れます。', '影響の小さいウェーブ 1 から、MGN などで移行します。手順と所要時間を、次のウェーブに反映します。'], d='''し 検出ツールは、OVA で配置する仮想アプライアンスです。収集したデータは、担当者が書き出すまで社内に残ります。
し サーバー間の通信を記録するには、OS へのアクセスの設定が必要です。設定しないと、依存関係の図を作れません。
ほ RVTools の一覧だけでも、コストの試算はできます。サーバー間の通信は含まれないので、依存関係は分かりません。
試 「計画の後に、新しい依存関係が見つかった」→ データを追加して取り込みます。影響するグループと、計画の変更案が示されます。
注 収集が 1 週間だけだと、月末や締めの処理の通信を見落とします。2〜4 週間が目安です。'''),
 code=dict(title='|停止時間と切り戻しの条件|を、移行ウェーブごとに定義する', sec='YAML ・ 移行の計画書', cap='在庫と発注のアプリを移行する、ウェーブ 3 の計画書', lang='yaml', src='''wave: 3
window: "2027-04-18 01:00-05:00 JST"
apps:
  - name: zaiko                 # 在庫
    strategy: replatform
    servers: [ zk-web01, zk-web02, zk-batch01 ]
    database: { from: oracle-19c, to: aurora-postgresql }
    depends_on: [ hacchu ]      # 同じウェーブで移行する
    downtime_max: 60m
  - name: hacchu                # 発注
    strategy: rehost
    servers: [ "hc-app[01-18]", "hc-db[01-02]" ]
    downtime_max: 120m
rollback:
  decide_by: "03:30"
  when: [ "データ検証の不一致が 1 件以上", "応答の p95 が 2 秒超" ]
owner: team-logistics''', marks=[(8, 'depends_on', '通信の多いアプリが本社に残ると、往復の遅延で画面が遅くなります。'), (9, 'downtime_max', '許容できる停止時間から、移行の方法を選びます。'), (15, 'decide_by', '切り戻しを判断する時刻です。作業の終了の 90 分前にします。')], d='''し この書式は自社で決めたもので、AWS のサービスは読み取りません。AWS Transform が作る計画に、切り戻しの条件を加えます。
し 在庫のデータベースを 60 分以内に切り替えるため、数週間前から DMS で複製しておきます。
ほ 発注のアプリはリホスト、在庫はリプラットフォームです。戦略が違っても、依存関係があれば同じウェーブで移行します。
注 切り替えの後に AWS で更新されたデータは、切り戻すと本社にありません。利用者に公開する前に、切り戻しを判断します。'''),
 table=dict(title='|7 つの移行戦略（7R）|を、期限と変更の量で選ぶ', cols=['移行戦略', '内容', '向く条件'], rows=[('リタイア', '使われていないサーバーを廃止する', '利用がない'), ('リテイン', '移行せずに、本社に残す', '規制で移行できない'), ('リホスト', '変更せずに EC2 へ移行する', '期限が近い、変更できない'), ('リロケート', 'VMware の環境のまま移行する', '大量の VM を短期間で移行する'), ('リパーチェス', 'SaaS などの製品に切り替える', '人事・経費などの一般の業務'), ('リプラットフォーム', '一部をマネージドサービスにする', '運用の負担を減らしたい'), ('リファクタリング', 'クラウド向けに設計し直す', '変更が多く、事業の価値が高い')], hi=2, d='''し 420 台のうち、240 台がリホスト、64 台がリタイアです。残りの 116 台は、リプラットフォームやリファクタリングの対象です。
ほ リロケートの移行先は、Amazon Elastic VMware Service（EVS）です。VPC の中で VMware の環境を実行し、同じ管理ツールで運用できます。
試 「期限が最優先」→ リホストで先に移行し、後でモダナイズします。「商用データベースのライセンスをなくす」→ リプラットフォームです。
注 AWS の大規模移行のガイドは、移行と同時のリファクタリングを勧めていません。変更が多く、期限に遅れる原因になるためです。'''),
 quiz=[('600 台の VMware の仮想マシンを移行する。アプリの構成と依存関係の資料はない。新しく AWS を使う会社が、最も少ない作業で、移行の順番と移行後のコストを決めたい。どうするか。', [('AWS Transform の検出ツールで通信を収集し、移行ウェーブとコストの試算を作成する', '通信のデータから依存関係を分析し、計画とコストの試算まで作成できます。'), ('AWS Application Discovery Service のエージェントを配置し、Migration Hub で分類する', '2 つとも、2025 年 11 月に新規の受付を終了しました。'), ('RVTools の一覧を AWS Transform に取り込み、サーバーの大きさの順に移行する', '一覧にサーバー間の通信が含まれず、依存関係とウェーブを決められません。'), ('AWS Transform MGN で全台の複製を始め、複製が終わったサーバーから切り替える', '通信の多いサーバーが、本社と AWS に分かれることがあります。')], '通信のデータから依存関係を分析し、同じウェーブで移行するアプリを決めます。'), ('アプリのサーバーだけを EC2 に移行し、データベースは本社に残した。画面の表示が 0.8 秒から 14 秒に遅くなった。1 画面で 350 回の SQL を順に実行し、EC2 の CPU とメモリには余裕がある。どう直すか。', [('アプリを本社に戻し、データベースと同じ移行ウェーブで移行する', '1 回 40 ミリ秒でも、350 回で 14 秒です。近くに置くと、往復の遅延が短くなります。'), ('Direct Connect の帯域を、1 Gbps から 10 Gbps に増やす', '帯域が増えても、往復の遅延は変わりません。小さい SQL の回数が原因です。'), ('EC2 を、ネットワーク帯域の大きいインスタンスタイプに変更する', 'EC2 の性能には余裕があります。本社までの往復の遅延は変わりません。'), ('EC2 を Auto Scaling グループに入れ、台数を増やす', '同時に処理できる数は増えますが、1 画面の 350 回の往復は減りません。')], '通信の多いアプリとデータベースは、離さずに同じウェーブで移行します。')]),

dict(skill='4.1.2',
 t='|AWS Transform MGN| で複製を続け、短い停止で切り替える',
 wrong='VM を停止し、イメージを書き出す',
 right='MGN で継続して複製する',
 need='240 台をアプリを変更せずに移行し、1 台の停止を 1 時間以内にしたい',
 cmp='''
 s=server:本社のサーバー | i-=s3:VM のイメージ & g+=mgn:AWS Transform MGN／変更を複製 | e=ec2:本番の EC2
 . | . | t+=ec2:テスト用の EC2
 [dc 本社データセンター] s
 - s>i bad 9 時間停止; i>e 取り込み
 + s>g 稼働中; g>e 20 分停止; g>t''',
 prob='VM を停止してイメージを書き出す方法は 1 台 9 時間かかり、3 台は取り込みにも失敗し、240 台が期限に間に合わない',
 key='「多数のサーバーを、変更せずに、短い停止で移行」→ AWS Transform MGN（旧 AWS Application Migration Service）',
 kw=('数台だけの VM のイメージを AMI に変換し、検証用の EC2 を起動したい', 'VM Import/Export', '書き出したイメージを、1 回だけ取り込む'),
 d='''場 依存関係から 9 つの移行ウェーブができました。420 台のうち 240 台は、アプリを変更しないリホストです。
場 ウェーブ 1 では、夜間に VM を停止し、イメージを書き出しました。1 台に 9 時間かかり、3 台は AWS への取り込みに失敗しました。
し サーバーに AWS Replication Agent をインストールすると、OS の稼働中に、ディスクの変更をブロック単位で複製します。
し 停止するのは、最後の変更が届き、EC2 が起動するまでの間だけです。みなと商店では 20 分でした。
ほ 移行の後も別のリージョンに複製を続けるなら、AWS Elastic Disaster Recovery です。MGN は、移行が完了すると複製を終了します。
試 「物理サーバー」「ほかのクラウド」「別のリージョンの EC2」からの移行でも、答えは MGN です。''',
 fig=dict(title='サーバーを|ステージングエリア|に複製し、テスト後に切り替える', g='''
 s=server:本社のサーバー／出荷管理アプリなど | r=ec2:Amazon EC2／レプリケーションサーバー | b=ebs:Amazon EBS／複製したディスク | t=ec2:Amazon EC2／テスト用 | .
 . | g=mgn:AWS Transform MGN／複製と起動の管理 | . | c=ec2:Amazon EC2／本番 | a=ssm:AWS Systems Manager／起動後の設定
 [dc 本社データセンター] s [acct 物流アカウント] r b t g c a [box ステージングエリア] r b
 s>r 1; r>b; b>t 2; b>c 3; a>c 4; g>r 5 dash''', steps=['エージェントが、稼働中のサーバーの変更を、TCP 1500 番でレプリケーションサーバーに送り続けます。', '本番と分けた VPC でテスト用の EC2 を起動し、アプリの動作を確認します。複製は止まりません。', '切り替えでは、本社のアプリを停止し、最後の変更が届いてから、本番の EC2 を起動します。', '起動の後に、監視のエージェントとパッチの設定を、Systems Manager が自動で行います。', '1 週間の確認の後に、MGN でファイナライズします。複製用の EC2 と EBS は削除されます。'], d='''し レプリケーションサーバーの既定は t3.small です。1 台が、約 15 本のディスクの変更を受け取ります。
し 移行先のアカウントが多いときは、1 つのアカウントのステージングエリアのサブネットを、AWS RAM で共有できます。
ほ VMware には、エージェントレスの複製もあります。2027 年 12 月 15 日に終了するので、新しい計画ではエージェントを使います。
試 「移行の通信を、インターネットに出さない」→ 複製の経路をプライベート IP にし、Direct Connect か VPN を通します。
注 MGN の利用は、サーバーごとに 2,160 時間（90 日）まで無料です。複製用の EC2 と EBS の料金は、別にかかります。'''),
 code=dict(title='|複製の遅延|を確認してから、ウェーブの全台を切り替える', sec='AWS CLI ・ AWS Transform MGN', cap='MGN でテスト・切り替え・ファイナライズを行うコマンド', lang='bash', src='''# 1. 複製の状態と遅延を確認する
aws mgn describe-source-servers \\
  --filters applicationIDs="$APP_ID" \\
  --query 'items[].[sourceServerID,lifeCycle.state,
    dataReplicationInfo.dataReplicationState,
    dataReplicationInfo.lagDuration]' --output table

# 2. テストの起動と合格の記録（1 週間前までに行う）
aws mgn start-test --source-server-ids $SERVERS
aws mgn change-server-life-cycle-state \\
  --source-server-id "$ID" --life-cycle state=READY_FOR_CUTOVER

# 3. 切り替え（本社のアプリを停止してから実行する）
aws mgn start-cutover --source-server-ids $SERVERS

# 4. 1 週間の確認の後に、ファイナライズする
aws mgn finalize-cutover --source-server-id "$ID"''', marks=[(6, 'lagDuration', '複製の遅延です。遅延がないことを確認してから切り替えます。'), (11, 'READY_FOR_CUTOVER', 'テストに合格したサーバーを、切り替えの対象にします。'), (17, 'finalize-cutover', '複製が終了し、複製用の EC2 と EBS の料金が止まります。')], d='''し `dataReplicationState` が `CONTINUOUS` なら、最初の複製が終わり、変更だけを送っている状態です。
し 起動する EC2 の大きさ・サブネット・セキュリティグループは、サーバーごとの起動テンプレートで決めます。
ほ AWS Transform を使うと、MGN の初期設定・エージェントの導入・起動テンプレートの作成を、ウェーブごとに自動化できます。
注 `start-cutover` は、本社のサーバーを停止しません。アプリを停止しないと、起動の後の更新は AWS に反映されません。
注 `finalize-cutover` の後は、複製したデータが削除されます。同じ複製から、もう一度切り替えることはできません。'''),
 table=dict(title='サーバーの移行方法を、|移行元と移行後の使い方|で選ぶ', cols=['移行元と条件', '選ぶサービス', 'アプリの変更'], rows=[('物理・VMware・Hyper-V・ほかのクラウド', 'AWS Transform MGN', 'なし'), ('VMware の運用をそのまま続ける', 'Amazon Elastic VMware Service', 'なし'), ('数台の VM のイメージ', 'VM Import/Export', 'なし（長い停止）'), ('ソースコードがある Web アプリ', 'Amazon ECS on AWS Fargate', 'コンテナへの変更'), ('移行の後も、別のリージョンに複製する', 'AWS Elastic Disaster Recovery', 'なし')], hi=0, d='''し AWS Transform は、ウェーブごとに「EC2 へのリホスト」か「ECS・EKS のコンテナ」かを選び、並行して移行できます。
ほ コンテナへの変換には、ソースコードが必要です。稼働中のサーバーや VM のイメージからは変換できません。
試 「VMware の管理ツールと IP アドレスを変更しない」→ Amazon Elastic VMware Service、「VMware のライセンスをなくす」→ MGN です。
注 サーバーのディスクを複製しても、データベースのエンジンは変わりません。Oracle を PostgreSQL にするときは、DMS を使います。'''),
 quiz=[('物理サーバーと VMware の仮想マシンが、合わせて 300 台ある。アプリは変更できず、停止は 1 台 30 分以内である。切り替えの前に、何度もテストしたい。どうするか。', [('AWS Transform MGN で継続して複製し、テストの起動の後に切り替える', '稼働中に複製するので、停止は最後の同期と EC2 の起動の間だけです。'), ('VM Import/Export で、停止した VM のイメージを取り込む', '書き出しの間は停止が続き、30 分に収まりません。物理サーバーは対象外です。'), ('AWS DataSync で、OS とアプリのディスクを S3 に転送する', 'ファイルを転送するサービスです。起動できる EC2 は作成できません。'), ('Amazon Elastic VMware Service に、VMware の環境を移行する', 'VMware の仮想マシンの移行先です。物理サーバーは、そのまま移行できません。')], '多数のサーバーのリホストは、MGN で複製し、テストしてから切り替えます。'), ('本社のサーバーから MGN で複製している。ディスクの書き込みは平均で毎秒 40 MB、回線の空きは 200 Mbps である。複製の遅延が増え続ける。どう直すか。', [('複製に使える帯域を、書き込みの量より大きくする', '毎秒 40 MB は約 320 Mbps です。200 Mbps では、変更を送りきれません。'), ('レプリケーションサーバーのインスタンスタイプを大きくする', '受け取る側の処理が遅いときの対処です。ここでは回線の帯域が足りません。'), ('起動テンプレートで、本番の EC2 のインスタンスタイプを大きくする', '切り替えの後の性能の設定です。複製の速さは変わりません。'), ('複製の帯域制限（bandwidthThrottling）を 100 Mbps に設定する', 'ほかの通信の帯域を確保する設定です。複製はさらに遅くなります。')], '複製の遅延が増えるときは、1 秒の書き込みの量と、回線の帯域を比較します。')]),

dict(skill='4.1.3',
 t='|AWS DMS| の全件ロードと CDC で、データベースを移行する',
 wrong='週末に全件を書き出して読み込む',
 right='DMS で変更も継続して複製する',
 need='8 TB の Oracle を Aurora PostgreSQL に移行し、停止を 1 時間以内にしたい',
 cmp='''
 o=server:在庫の Oracle／8 TB | f-=s3:書き出した CSV & d+=dms:AWS DMS／全件ロードと CDC | a=aurora:Amazon Aurora／PostgreSQL 互換
 . | s+=dms:DMS Schema Conversion／表の変換 | .
 [dc 本社データセンター] o
 - o>f bad 38 時間停止; f>a
 + o>d 稼働中; d>a 35 分停止; o>s; s>a''',
 prob='週末に CSV で書き出して読み込む試験は 38 時間かかり、許容できる停止時間に収まらず、移行が中止になった',
 key='「別のエンジンに移行」「停止を短くする」→ DMS Schema Conversion で変換し、DMS の全件ロードと CDC で同期',
 kw=('MySQL から RDS for MySQL へ、エンジンを変えずに、サーバーを管理せず移行したい', 'DMS の同種データ移行', 'MySQL の標準のツールを、DMS が実行する'),
 d='''場 サーバーは、ウェーブごとに毎週移行できています。次は、在庫の Oracle です。ライセンスの更新を避けるため、Aurora PostgreSQL に変更します。
場 全件を書き出して読み込む試験は、38 時間かかりました。通販と 30 店舗が在庫を使うので、長くは停止できません。
し DMS は、稼働中の Oracle から全件をコピーし、その間の変更も記録します。コピーの後は、変更だけを反映し続けます（CDC）。
し 遅延がなくなってからアプリを停止し、最後の変更を反映して、接続先を変更します。停止は 35 分でした。
ほ MGN でも Oracle のサーバーは移行できますが、EC2 の上の Oracle になります。ライセンスは残ります。
試 「エンジンは同じで、長い停止も許容できる」→ pg_dump や Data Pump などの標準のツールで足ります。''',
 fig=dict(title='DMS で|スキーマを変換|し、全件と変更を複製する', g='''
 u=users:データベース担当者／変換の確認と修正 | c=dms:DMS Schema Conversion／表と PL/SQL の変換 | a@2,0.5=aurora:Amazon Aurora／PostgreSQL 互換 | p@3,0.5=ecs:Amazon ECS／在庫のアプリ
 o=server:Oracle／在庫 8 TB | d=dms:AWS DMS／全件ロードと CDC | . | .
 . | b=dms:AWS DMS／切り戻し用の複製 | . | .
 [dc 本社データセンター] u o [acct 在庫アカウント] c d a p b
 u>c 1; o>d 2; c>a; d>a 3; p>a 4; a>b; b>o 5 dash''', steps=['表・インデックス・PL/SQL を PostgreSQL 用に変換します。自動で変換できない処理は、担当者が修正します。', '全件ロードの間の変更も記録し、全件の後に反映します。Oracle は稼働を続けます。', 'DMS が変更を Aurora に反映し、1 行ずつ検証します。遅延がなくなり、不一致が 0 件になるまで待ちます。', 'アプリを停止し、最後の変更が届いてから、接続先を Aurora に変更します。', '切り替えの後は、Aurora の変更を Oracle に複製し、切り戻しに備えます。'], d='''し Oracle では、ARCHIVELOG モードとサプリメンタルロギングを有効にします。有効でないと、DMS は変更を読み取れません。
し データ検証で見つかった不一致は、移行先の `awsdms_validation_failures_v1` 表に記録されます。
ほ DMS Schema Conversion は、生成 AI による変換にも対応し、東京リージョンで使えます。
注 DMS は、セカンダリインデックス・外部キー・ストアドプロシージャを作成しません。先に、スキーマの変換で作成します。
注 主キーのない表は、データ検証の対象になりません。件数と合計を、別の SQL で比較します。'''),
 code=dict(title='|全件ロードと CDC|を、DMS サーバーレスで設定する', sec='CloudFormation ・ AWS DMS', cap='在庫の表を複製し、データ検証も行うレプリケーションの設定', lang='yaml', src='''StockReplication:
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
        object-locator: { schema-name: ZAIKO, table-name: "%" } } ]''', marks=[(5, 'full-load-and-cdc', '全件ロードの後も、変更を反映し続けます。'), (10, '32', 'キャパシティーの上限です。負荷に合わせて 4〜32 で増減します。'), (14, 'EnableValidation', '移行元と移行先を 1 行ずつ比較し、不一致を記録します。')], d='''し キャパシティーの単位は DCU です。1 DCU はメモリ 2 GB で、最大 384 まで指定できます。
し `TargetTablePrepMode: DO_NOTHING` は、変換で作成した表を残す設定です。`DROP_AND_CREATE` にすると、表が削除されて作り直されます。
ほ 変更の量が一定なら、レプリケーションインスタンスも選べます。インスタンスクラスと台数は、自社で決めます。
注 データ検証は、移行元と移行先の両方で SQL を実行します。業務の負荷が高い時間は、遅延が増えることがあります。'''),
 table=dict(title='データベースの移行方法を、|エンジンと停止時間|で選ぶ', cols=['条件', '選ぶ方法', '停止時間'], rows=[('同じエンジンで、停止できる', '標準のツール（pg_dump・Data Pump）', 'データ量に比例'), ('同じエンジンで、停止を短くする', 'DMS の同種データ移行', '短い'), ('別のエンジンで、停止を短くする', 'スキーマの変換と DMS（全件ロードと CDC）', '短い'), ('SQL Server のアプリの SQL を残す', 'Babelfish for Aurora PostgreSQL', 'データの移行方法による'), ('RDS for MySQL から Aurora MySQL', 'Aurora リードレプリカを作成して昇格', '短い')], hi=2, d='''し Aurora リードレプリカの昇格は、RDS for MySQL と RDS for PostgreSQL から、同じエンジンの Aurora に移行するときに使えます。
ほ Oracle のまま移行するなら、RDS for Oracle か EC2 です。OS を操作できる RDS Custom for Oracle は、2027-03-31 に終了します。
試 「大規模なデータウェアハウスを Amazon Redshift に移行する」→ AWS Schema Conversion Tool で、スキーマの変換とデータの抽出を行います。
注 エンジンを変更すると、SQL の結果の順番や、空の文字列と NULL の扱いも変わります。アプリのテストも、移行の計画に入れます。'''),
 quiz=[('6 TB の Oracle を Aurora PostgreSQL に移行する。停止は 1 時間以内で、300 のストアドプロシージャがある。どうするか。', [('DMS Schema Conversion で変換し、DMS の全件ロードと CDC で同期してから切り替える', 'スキーマとコードを先に変換し、データは稼働中に複製できます。'), ('AWS Transform MGN で Oracle のサーバーを複製し、切り替える', 'EC2 の上の Oracle になるだけです。PostgreSQL には変わりません。'), ('DMS の同種データ移行で、全件と変更を複製する', '同じエンジンの間の移行の機能です。Oracle から PostgreSQL には使えません。'), ('DMS の全件ロードと CDC だけを実行し、表も DMS に作成させる', '表と主キーは作成されますが、ストアドプロシージャは変換されません。')], '別のエンジンへの移行は、スキーマの変換と、DMS のデータの複製を組み合わせます。'), ('DMS の全件ロードが終わり、CDC が動いている。移行元の遅延（CDCLatencySource）は数秒だが、移行先の遅延（CDCLatencyTarget）が増え続ける。移行先の Aurora の CPU は 95% である。どう直すか。', [('Aurora のライターを、大きいインスタンスクラスに変更する', '変更は読み取れています。移行先の書き込みが遅いので、移行先を増強します。'), ('Oracle のサーバーの CPU と、アーカイブログの領域を増やす', '移行元の読み取りが遅いときの対処です。移行元の遅延は数秒です。'), ('Aurora レプリカを 2 つ追加する', '読み取りを分散する機能です。DMS の書き込みは、ライターだけが処理します。'), ('データ検証のスレッドの数を増やす', '検証は移行先でも SQL を実行します。CPU の負荷がさらに増えます。')], 'CDC の遅延は、移行元と移行先のどちらで増えているかを、2 つのメトリクスで判断します。')]),

dict(skill='4.1.3',
 t='|AWS DataSync| で、120 TB の共有ファイルを差分で移行する',
 wrong='rsync のスクリプトで転送する',
 right='DataSync で差分を転送し検証する',
 need='120 TB の共有ファイルを 3 週間以内に移行し、切り替えの停止を短くしたい',
 cmp='''
 f=server:ファイルサーバー／120 TB | . | x=fsx:Amazon FSx／共有フォルダー
 k-=server:自作のスクリプト／rsync & a+=datasync:DataSync エージェント／差分を読み取り | d+=datasync:AWS DataSync／転送と検証 | s=s3:Amazon S3／動画・設計データ
 [dc 本社データセンター] f k a [cloud] x d s
 - f>k; k>s bad 推定 70 日; k>x bad
 + f>a; a>d; d>x; d>s''',
 prob='rsync のスクリプトは推定で 70 日かかり、途中のエラーで 8 万件が届いていないことも、3 日後まで分からなかった',
 key='「大量のファイル」「NTFS のアクセス権を保つ」「切り替えの停止を短く」→ AWS DataSync で、全体の後に差分を転送',
 kw=('500 TB の動画を、200 Mbps の回線しかない拠点から 1 か月以内に移行したい', 'AWS Data Transfer Terminal にディスクを持ち込む', '回線では 200 日以上かかる。先に日数を計算する'),
 d='''場 在庫のデータベースは、35 分の停止で移行できました。次は、部門の共有フォルダー 80 TB と、動画・設計データの NAS 40 TB です。
場 担当者は rsync で転送を始めましたが、推定で 70 日かかります。届いていない 8 万件は、部門からの問い合わせで見つかりました。
し DataSync は、実行のたびに移行元と移行先を比較し、変更されたファイルだけを転送します。転送の後に、内容を検証します。
し 全体の転送は 15 日で終わり、切り替えの日の最後の差分は 40 分でした。書き込みを止めたのは、この 40 分だけです。
ほ S3 File Gateway は、社内のアプリが S3 を使い続けるときに選びます。本社を閉鎖する移行には、DataSync が合います。
試 「移行中も利用者がファイルを更新する」→ 差分の転送を繰り返し、書き込みを止めてから、最後の差分を転送します。''',
 fig=dict(title='DataSync で全体を転送し、|差分だけを毎晩同期|する', g='''
 w=server:ファイルサーバー／Windows の共有 80 TB | . | . | . | f=fsx:Amazon FSx／共有フォルダー
 . | a=datasync:DataSync エージェント／VMware で実行 | x=dx:AWS Direct Connect／専用線 | d=datasync:AWS DataSync／転送と検証 | s=s3:Amazon S3／動画・設計データ
 n=server:NAS／動画・設計データ 40 TB | . | . | . | r=s3:Amazon S3／タスクレポート
 [dc 本社データセンター] w a n [cloud] x d f s r [acct 社内共有アカウント] d f s r
 w>a 1; n>a; a>x 2; x>d; d>f 3; d>s 4; d>r 5''', steps=['本社の VMware で動く DataSync エージェントが、SMB と NFS でファイルを読み取ります。', '変更されたファイルを圧縮し、専用線で転送します。帯域の上限は、日中が 500 Mbps、夜間が 1 Gbps です。', '共有フォルダーは、NTFS のアクセス権・所有者・日時を保って、FSx for Windows File Server に保存します。', '動画と設計データは S3 に保存します。アーカイブのストレージクラスも、直接指定できます。', '転送した内容をチェックサムで検証し、エラーになったファイルの一覧を S3 に保存します。'], d='''し 120 TB を日中 500 Mbps・夜間 1 Gbps で転送すると、約 15 日です。期限に間に合うかを、データ量と帯域から先に計算します。
し タスクの実行中に変更できる設定は、帯域の上限（`BytesPerSecond`）だけです。夜間は、この値を引き上げます。
ほ 社内の NFS・SMB から S3 への転送には、並列で処理する拡張モードがあります。FSx への転送は、基本モードです。
ほ 1 つの共有を NFS と SMB の両方で使うなら、移行先に FSx for NetApp ONTAP を選びます。
注 エージェントが使うアカウントには、全ファイルを読み取る権限が必要です。権限のないファイルは、転送がエラーになります。'''),
 code=dict(title='|アクセス権の引き継ぎと検証|を、DataSync のタスクに設定する', sec='CloudFormation ・ AWS DataSync', cap='共有フォルダーの差分を毎晩転送し、エラーを記録するタスクの設定', lang='yaml', src='''NightlySync:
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
      BytesPerSecond: 62500000
    TaskReportConfig:
      OutputType: STANDARD
      ReportLevel: ERRORS_ONLY
      Destination:
        S3: { S3BucketArn: !GetAtt Reports.Arn,
              BucketAccessRoleArn: !GetAtt ReportRole.Arn }''', marks=[(8, 'CHANGED', '前回の実行から変更されたファイルだけを転送します。'), (11, 'OWNER_DACL', 'NTFS の所有者とアクセス権を引き継ぎます。'), (12, '62500000', '1 秒あたりのバイト数で、500 Mbps です。朝まで続いても、業務の通信の帯域が残ります。')], d='''し `cron(0 13 * * ? *)` は、協定世界時（UTC）です。日本時間の 22 時に実行します。
し `ONLY_FILES_TRANSFERRED` は、転送したファイルだけを検証します。全体を比較する設定は `POINT_IN_TIME_CONSISTENT` です。
ほ 監査の設定（SACL）も引き継ぐときは、`OWNER_DACL_SACL` を指定します。
注 `PRESERVE` では、移行元で削除したファイルが移行先に残ります。最後の差分では `REMOVE` にして、内容をそろえます。'''),
 table=dict(title='ファイルの移行方法を、|期限と回線|で選ぶ', cols=['条件', '選ぶサービス', '選ぶ理由'], rows=[('回線で期限に間に合う', 'AWS DataSync', '差分の転送と検証を自動で行う'), ('回線では期限に間に合わない', 'AWS Data Transfer Terminal', 'ディスクを持ち込んで転送する'), ('社内のアプリが使い続ける', 'S3 File Gateway', 'NFS・SMB のまま S3 に保存する'), ('取引先が SFTP で送信する', 'AWS Transfer Family', '取引先の手順を変更しない'), ('既存のオブジェクトを別の S3 へ', 'S3 バッチレプリケーション', '別のアカウントにも複製できる')], hi=0, d='''し Data Transfer Terminal は、予約した施設に自社のディスクを持ち込み、AWS のネットワークに直接接続して転送します。東京にもあります。
し 100 TB を 1 Gbps で転送すると約 9 日、100 Mbps では約 93 日です。帯域を全部は使えないので、実際はもっと長くなります。
ほ AWS Snowball Edge は、データをデバイスで運ぶサービスでした。いまは、新しい移行では選べません。
試 問題文に「データ量」「帯域」「期限」の 3 つがあれば、最初に転送の日数を計算し、回線で間に合うかを判断します。'''),
 quiz=[('Windows の共有フォルダー 90 TB を、アクセス権を保って FSx for Windows File Server に移行する。1 Gbps の Direct Connect があり、期間は 4 週間、切り替えの停止は 2 時間以内である。どうするか。', [('DataSync で全体を転送し、差分の転送を繰り返した後、書き込みを止めて最後の差分を転送する', '90 TB は 1 Gbps で約 9 日です。最後に残るのは、少ない差分だけです。'), ('S3 File Gateway を社内に置き、共有フォルダーの内容を保存する', 'S3 に保存するゲートウェイです。FSx for Windows File Server には移行できません。'), ('AWS Transform MGN でファイルサーバーを複製し、EC2 で動かす', 'EC2 の上の Windows Server になります。FSx for Windows File Server には移行できません。'), ('切り替えの週末に、DataSync のタスクを 1 回だけ実行する', '全体の転送に約 9 日かかり、2 時間の停止に収まりません。')], '大量のファイルは、稼働中に全体を転送し、切り替えでは最後の差分だけを転送します。'), ('DataSync で、Windows の共有フォルダーを FSx for Windows File Server に移行した。ファイルは届いたが、NTFS のアクセス権がない。原因はどれか。', [('タスクの SecurityDescriptorCopyFlags を NONE に設定していた', 'アクセス権をコピーしない設定です。OWNER_DACL を指定します。'), ('タスクの VerifyMode を ONLY_FILES_TRANSFERRED に設定していた', '検証の範囲の設定です。アクセス権のコピーには影響しません。'), ('FSx を、社内の Active Directory のドメインに参加させていた', '既存のユーザーのアクセス権を使うために必要な設定です。'), ('エージェントを、インターフェイスエンドポイント経由で接続していた', '通信の経路の設定です。ファイルのメタデータには影響しません。')], 'NTFS のアクセス権は、SecurityDescriptorCopyFlags の設定で引き継ぎます。')]),

dict(skill='4.1.4',
 t='|ECS on Fargate と Aurora| で、発注アプリの運用を減らす',
 wrong='EC2 で同じ運用を続ける',
 right='マネージドサービスに移行する',
 need='アプリのコードを大きく変更せずに、OS とデータベースの運用の作業を減らしたい',
 cmp='''
 b=alb:Application Load Balancer／振り分け | e-=ec2:Amazon EC2／Tomcat 18 台 & f+=fargate:AWS Fargate／同じアプリ | m-=ec2:Amazon EC2／MySQL を手動で切り替え & a+=aurora:Amazon Aurora／MySQL 互換・自動で切り替え
 . | p-=tag:OS のパッチ／手作業 & q+=tag:OS のパッチ／AWS が適用 | c-=tag:バックアップ／手作業 & g+=tag:バックアップ／自動
 - b>e; e>m; p>e bad; c>m bad
 + b>f; f>a; q>f dash; g>a dash''',
 prob='EC2 にリホストした発注アプリは、OS のパッチ・バックアップ・MySQL の切り替えが手作業のままで、運用に月 160 時間かかった',
 key='「コードの変更を最小限に」「運用の負担を減らす」→ リプラットフォーム（ECS on Fargate と Aurora）',
 kw=('1 日に数回だけ動く数分の処理を、サーバーを管理せずに実行したい', 'EventBridge Scheduler と AWS Lambda', '30 分を超える処理は、Fargate のタスクにする'),
 d='''場 ファイルの移行も終わり、ウェーブの半分が完了しました。発注アプリは、期限を優先して EC2 にリホストしてあります。
場 データセンターの作業はなくなりましたが、18 台の OS のパッチと、MySQL のバックアップ、夜間の障害の対応は、本社のときと同じです。
し リプラットフォームは、アプリの構造を変えずに、実行環境とデータベースをマネージドサービスにする戦略です。運用は月 25 時間に減りました。
し Fargate では、ホストの OS のパッチを AWS が適用します。コンテナイメージの中の Tomcat と Java は、自社で更新します。
ほ Lambda と DynamoDB で作り直す方法は、リファクタリングです。運用はさらに減りますが、コードの大部分を変更します。
試 「Kubernetes の設定をそのまま使う」→ Amazon EKS、「コンテナの運用を最も減らす」→ ECS on Fargate です。''',
 fig=dict(title='WAR ファイルを|コンテナイメージ|にして、Fargate で実行する', g='''
 g=git:Git リポジトリ／発注アプリの WAR | b=codebuild:AWS CodeBuild／イメージの作成 | r=ecr:Amazon ECR／イメージの保存 | e=elasticache:Amazon ElastiCache／セッション | .
 u=users:発注の担当者 | l=alb:Application Load Balancer／振り分け | f=fargate:AWS Fargate／発注アプリ・3 AZ | a=aurora:Amazon Aurora／MySQL 互換 | o=ec2:Amazon EC2／移行元の MySQL
 . | . | h=eventbridge:EventBridge Scheduler／夜間の処理 | . | .
 [acct 受発注アカウント] b r o l f a h e
 g>b 1; b>r; r>f 2; u>l; l>f; f>e 3; f>a; o>a 4 dash; h>f 5''', steps=['CodeBuild が、変更していない WAR ファイルをコンテナイメージにし、ECR に保存します。', 'Fargate が ECR からイメージを取得し、3 つの AZ でタスクを実行します。', 'アプリは、ログイン中のセッションを ElastiCache に保存します。タスクが入れ替わっても、ログインが続きます。', 'EC2 の MySQL の変更を、バイナリログで Aurora に複製し、短い停止で切り替えます。', 'cron で動かしていた夜間の処理は、EventBridge Scheduler が Fargate のタスクとして起動します。'], d='''し EC2 の MySQL は、Percona XtraBackup のバックアップを S3 に置いて Aurora に復元し、その後の変更をバイナリログで複製できます。
し Aurora は、ライターが停止すると、リーダーを自動で昇格させます。アプリは、クラスターエンドポイントに接続し直します。
ほ アプリの数が多いときは、AWS Transform で、ソースコードから Dockerfile と ECS の Terraform のコードを作成できます。
試 「RabbitMQ のコードを変更せずに移行する」→ Amazon MQ です。Amazon SQS にすると、送受信のコードの変更が必要です。
注 セッションを ElastiCache に保存するには、Tomcat にセッションマネージャーを設定します。設定しないと、タスクのメモリに残ります。'''),
 code=dict(title='WAR ファイルを変更せずに、|コンテナイメージ|を作成する', sec='Dockerfile ・ Amazon ECS', cap='WAR ファイルをイメージに入れ、接続情報を環境変数で渡す定義', lang='docker', src='''FROM public.ecr.aws/docker/library/tomcat:9.0-jre17
RUN rm -rf webapps/* && useradd -r app && chown -R app .
COPY hacchu.war webapps/ROOT.war
COPY context.xml conf/context.xml
USER app
EXPOSE 8080

# ECS のタスク定義（抜粋）
#   secrets:
#     - name: DB_PASSWORD
#       valueFrom: arn:aws:secretsmanager:...:hacchu-db
#   environment:
#     - { name: DB_HOST, value: hacchu.cluster-xxxx... }
#   logConfiguration: { logDriver: awslogs }''', marks=[(3, 'hacchu.war', '本社で動いていた WAR ファイルを、変更せずに使います。'), (4, 'context.xml', 'データベースの接続先を、環境変数から読み取る設定にします。'), (10, 'DB_PASSWORD', 'タスクの起動のときに、Secrets Manager から取得して渡します。')], d='''し シークレットを取得するのは、タスク実行ロールです。`secretsmanager:GetSecretValue` を許可します。アプリが使うタスクロールとは別です。
し `awslogs` は、標準出力のログを CloudWatch Logs に送ります。ファイルに書くログは、標準出力に変更します。
注 Tomcat 10 から、パッケージ名が `javax` から `jakarta` に変わりました。古い WAR をそのまま使うなら、Tomcat 9 を選びます。
注 シークレットをローテーションしても、実行中のタスクの環境変数は変わりません。新しいデプロイでタスクを入れ替えます。'''),
 table=dict(title='|リプラットフォームの移行先|を、既存のソフトウェアごとに選ぶ', cols=['既存のソフトウェア', '移行先', '変更する設定'], rows=[('EC2 の MySQL・PostgreSQL', 'Amazon RDS・Amazon Aurora', '接続先'), ('Tomcat・nginx のアプリ', 'Amazon ECS on AWS Fargate', '設定・ログ・セッション'), ('RabbitMQ・ActiveMQ', 'Amazon MQ', '接続先'), ('Redis・Memcached', 'Amazon ElastiCache', '接続先'), ('cron の処理', 'EventBridge Scheduler と ECS タスク', '起動の方法'), ('NFS・SMB の共有', 'Amazon EFS・Amazon FSx', 'マウントの設定')], hi=1, d='''し Amazon MQ は、ActiveMQ と RabbitMQ のブローカーを管理するサービスです。AMQP・MQTT・STOMP などの標準のプロトコルで接続します。
ほ Aurora が対応するエンジンは、MySQL と PostgreSQL です。Oracle・SQL Server・MariaDB のままなら、RDS を選びます。
試 「複数の Fargate のタスクで、同じファイルを読み書きする」→ Amazon EFS です。タスクの一時ストレージは、停止すると消えます。
注 接続先だけの変更でも、エンジンのバージョンは上がることがあります。互換性のテストを、切り替えの前に行います。'''),
 quiz=[('Java の Web アプリと、EC2 で自社が管理する PostgreSQL と RabbitMQ がある。コードの変更を最小限にして、パッチ・バックアップ・フェイルオーバーの作業を減らしたい。どうするか。', [('アプリを ECS on Fargate、データベースを Aurora PostgreSQL、メッセージングを Amazon MQ に移行する', '同じプロトコルで接続できるので、変更は主に接続先の設定です。'), ('アプリを ECS on Fargate、データベースを Aurora PostgreSQL、メッセージングを Amazon SQS に移行する', 'SQS は AMQP に対応していません。メッセージの送受信のコードを変更します。'), ('アプリを AWS Lambda、データベースを DynamoDB、メッセージングを Amazon SQS に作り直す', '運用は減りますが、データの操作と処理の流れを大きく変更します。'), ('EKS のマネージドノードグループに、3 つともコンテナで配置する', 'データベースのバックアップとフェイルオーバーは、自社の作業のままです。')], 'リプラットフォームでは、同じプロトコルで接続できるマネージドサービスを選びます。'), ('Tomcat のアプリを ECS on Fargate に移行した。ALB のスティッキーセッションを有効にしたが、デプロイのたびに利用者がログアウトされる。どう直すか。', [('セッションを、ElastiCache などのタスクの外に保存する', 'デプロイでタスクが入れ替わっても、新しいタスクがセッションを読み取れます。'), ('スティッキーセッションの有効期間を、7 日に延ばす', '送り先のタスクが停止すると、メモリの中のセッションも失われます。'), ('ターゲットグループの登録解除の遅延を延ばす', '処理中のリクエストは待ちますが、停止したタスクのセッションは失われます。'), ('Fargate のタスクのメモリを増やす', '保存できる量は増えますが、タスクの停止でセッションは消えます。')], 'タスクが入れ替わるコンテナでは、セッションをタスクの外に保存します。')]),

dict(skill='4.1.5',
 t='|strangler fig パターン|で、販売管理アプリを段階的に分割する',
 wrong='全体を一度に作り直す',
 right='1 機能ずつ新しいサービスにする',
 need='320 万行の販売管理アプリを、停止せずに、機能ごとのサービスに分割したい',
 cmp='''
 u=users:社員と店舗 | l=alb:Application Load Balancer／経路の切り替え | o=ec2:Amazon EC2／既存のアプリ
 . | . | n-=ec2:Amazon EC2／新しいアプリの全機能 & p+=lambda:AWS Lambda／価格サービス
 - u>l; l>o; l>n x 公開前に中止
 + u>l; l>o ほかの機能; l>p 価格だけ''',
 prob='販売管理アプリの全面の作り直しは、2 年の計画の 18 か月目に、仕様の変更に追いつけず中止になり、2 億円を失った',
 key='「停止せずに」「段階的に」「モノリスを分割」→ strangler fig パターン（ALB か API Gateway の経路を機能ごとに切り替える）',
 kw=('新しいサービスに、古いアプリのデータ形式や用語を持ち込みたくない', '腐敗防止レイヤー', '新旧の間に、形式を変換する処理を置く'),
 d='''場 発注アプリの運用は、月 160 時間から 25 時間に減りました。次は、前から AWS の EC2 で動いている販売管理アプリです。
場 15 年前のアプリで、小さな変更にも全体のテストが必要です。価格の表示の改善に 3 か月かかり、過去の作り直しも失敗しました。
し 既存のアプリの前に ALB か API Gateway を置き、パスごとに送信先を切り替えます。利用者が使う URL は変わりません。
し 最初の価格の機能は、6 週間で公開できました。問題があれば、経路の設定を戻すだけで、既存のアプリに切り戻せます。
ほ Branch by Abstraction は、アプリのコードに共通のインターフェイスを作り、処理を置き換えるパターンです。URL で分けられない機能に使います。
試 「早く成果を出す」「すぐに切り戻す」→ strangler fig、「コードを変更せずに運用を減らす」→ リプラットフォームです。''',
 fig=dict(title='ALB の経路で、|価格の機能だけ|を新しいサービスに切り替える', g='''
 u=users:社員と店舗／URL は同じ | l=alb:Application Load Balancer／パスごとの経路 | p=lambda:AWS Lambda／価格サービス | d=dynamodb:Amazon DynamoDB／価格の表
 . | o=ec2:Amazon EC2／既存のアプリ | . | t=lambda:AWS Lambda／形式の変換
 . | b=aurora:Amazon Aurora／既存の DB | m=dms:AWS DMS／CDC で読み取り | k=kinesis:Amazon Kinesis Data Streams／価格の変更
 [acct 通販アカウント] l p d o t b m k
 u>l; l>p 1; p>d; l>o 2; o>b; b>m 3 dash; m>k; k>t; t>d 4; o>p 5''', steps=['ALB が、/price へのリクエストを加重ルーティングで価格サービスに送ります。10% から始め、段階的に増やします。', 'ほかの機能へのリクエストは、既存のアプリが処理します。', 'DMS が、既存の DB の価格の変更を CDC で読み取り、Kinesis Data Streams に送ります。', '腐敗防止レイヤーの Lambda 関数が、古い形式を新しい形式に変換し、DynamoDB に書き込みます。', '既存のアプリの見積もりの処理も、価格サービスの API を呼び出すように変更します。'], d='''し 経路が 100% になるまで、価格の登録は既存のアプリだけで行います。書き込む側を 1 つにすると、新旧のデータが競合しません。
し 100% になったら、登録も価格サービスに移します。その後、DMS の複製と、既存のアプリの価格のコードを削除します。
ほ アプリが新旧の両方に書き込む方法（二重書き込み）は、片方だけが失敗すると、データが一致しなくなります。
ほ この構成を作る AWS Migration Hub Refactor Spaces は、新規の受付を終了しました。ALB か API Gateway で作ります。
注 分割の途中では、新旧の両方を運用します。監視とデプロイの作業が増えるので、終わりの時期も計画します。'''),
 code=dict(title='|加重ルーティング|で、価格の 10% を新しいサービスに送る', sec='CloudFormation ・ ALB', cap='/price へのリクエストの 10% を、価格サービスに送るリスナールール', lang='yaml', src='''PriceRule:
  Type: AWS::ElasticLoadBalancingV2::ListenerRule
  Properties:
    ListenerArn: !Ref HttpsListener
    Priority: 10
    Conditions:
      - Field: path-pattern
        PathPatternConfig: { Values: [ "/price/*" ] }
    Actions:
      - Type: forward
        ForwardConfig:
          TargetGroups:
            - { TargetGroupArn: !Ref LegacyTargets, Weight: 90 }
            - { TargetGroupArn: !Ref PriceTargets, Weight: 10 }
          TargetGroupStickinessConfig:
            { Enabled: true, DurationSeconds: 3600 }
# ほかのパスは、既定のルールで LegacyTargets に転送する''', marks=[(8, '/price/*', '最初に分割する機能です。変更が多く、依存の少ない機能を選びます。'), (14, 'Weight: 10', '問題があれば 0 に戻します。アプリのデプロイは不要です。'), (15, 'Stickiness', '同じ利用者を、1 時間は同じターゲットグループに送ります。')], d='''し 重みは 0〜999 で指定し、合計に対する割合で振り分けます。90 と 10 なら、10% が新しいサービスに届きます。
し ターゲットグループには、EC2・IP アドレスのほかに、Lambda 関数も登録できます。
ほ Route 53 の加重ルーティングは、ドメイン名が単位です。パスごとの切り替えはできず、DNS のキャッシュで切り戻しも遅れます。
注 新しいサービスのエラー率は、ターゲットグループごとのメトリクスで監視します。全体の数だけでは、10% の側の異常が目立ちません。'''),
 table=dict(title='分割する機能の順番を、|変更の頻度と依存|で決める', cols=['機能', '変更の頻度', 'ほかの機能への依存', '判断'], rows=[('価格の照会', '多い', '少ない', '最初に分割する'), ('商品画像の変換', '少ない', '少ない', '2 番目に分割する'), ('売上の集計', '多い', '中くらい', '3 番目に分割する'), ('受注と請求', '多い', '多い', '経験を積んでから分割する'), ('古い帳票', 'なし', '多い', '分割せず、廃止を検討する')], hi=0, d='''し サービスの境界は、ドメイン駆動設計の「境界づけられたコンテキスト」で決めます。用語とデータの意味が同じ範囲が、1 つのサービスです。
し サービスごとに、専用のデータベースを持たせます（Database per Service）。ほかのサービスには、API かイベントでデータを渡します。
試 「分割したのに、別々にデプロイできない」→ 新旧のサービスが同じ表を更新している状態です。データの所有者を 1 つにします。
注 変更のない機能まで分割すると、サービスの間の通信と監視だけが増えます。帳票のように、廃止できる機能もあります。'''),
 quiz=[('12 年使った大きな Java のアプリを、停止せずにマイクロサービスに変更する。早く成果を出し、問題があればすぐに切り戻したい。どうするか。', [('既存のアプリの前に ALB を置き、機能ごとに、新しいサービスへパスの経路を切り替える', 'strangler fig パターンです。1 機能ずつ公開でき、経路を戻せば切り戻せます。'), ('新しいアプリをすべて作り、Route 53 の加重ルーティングで少しずつ切り替える', '全機能が完成するまで成果が出ません。機能ごとの切り戻しもできません。'), ('アプリ全体をコンテナイメージにし、ECS on Fargate に移行する', 'サーバーの運用は減りますが、1 つの大きなアプリのままです。'), ('データベースを先に機能ごとに分割し、アプリは最後に変更する', '既存のアプリの SQL を一度に変更する必要があり、切り戻しも難しくなります。')], 'モノリスは、経路を機能ごとに切り替えて、段階的に分割します。'), ('注文と在庫を、別のサービスに分割した。注文は Aurora、在庫は DynamoDB に保存する。在庫の引き当てが失敗すると、注文だけが残る。整合性を保つには、どうするか。', [('Step Functions でサーガを実装し、引き当てが失敗したら注文を取り消す', '各サービスの処理を順に実行し、途中の失敗は補償トランザクションで取り消します。'), ('DynamoDB の TransactWriteItems で、注文と在庫を 1 回で更新する', '対象は DynamoDB の表だけです。Aurora の注文は含められません。'), ('注文と在庫のデータベースに、2 フェーズコミットを設定する', 'Aurora と DynamoDB をまたぐ 2 フェーズコミットはできません。'), ('注文サービスから、在庫の表を直接更新する', 'サービスの間で表を共有することになり、別々に変更できなくなります。')], 'サービスをまたぐ整合性は、サーガと補償トランザクションで保ちます。')]),

dict(skill='4.1.6',
 t='|AWS Transform| で、COBOL を分析して Java に変換する',
 wrong='COBOL を手作業で書き直す',
 right='AWS Transform で分析し、変換する',
 need='仕様書のない 480 万行の COBOL の会計システムを、期限までに移行したい',
 cmp='''
 m=server:メインフレーム／COBOL 480 万行 | t+=awstransform:AWS Transform／分析と変換 | j=ecs:Amazon ECS／会計の Java
 . | r+=ci-doc:業務ルール／文書にする | c+=ci-check:新旧の結果を照合
 [dc 本社データセンター] m
 - m>j bad 手作業で 4 年
 + m>t; t>j; t>r; j>c''',
 prob='COBOL が分かる社員は 2 人で、2 年以内に退職する。仕様書は 1998 年のままで、手作業の書き直しは 4 年の見積もりだった',
 key='「メインフレーム」「COBOL」「仕様書がない」→ AWS Transform for mainframe（依存関係の分析・業務ルールの抽出・Java への変換）',
 kw=('COBOL の請求の機能を、業務を見直して、マイクロサービスとして作り直したい', 'AWS Transform の Reimagine', '業務ルールから要件を作り、新しく実装する'),
 d='''場 販売管理アプリの分割は、順調に進んでいます。本社に最後まで残ったのは、会計のメインフレームです。
場 480 万行の COBOL と、1,200 本の夜間のジョブがあります。4 年の見積もりでは、本社データセンターの契約の期限に間に合いません。
し COBOL・コピーブック・JCL・Db2 の定義を S3 に保存すると、AWS Transform が依存関係と、足りないファイルを調べます。
し 抽出した業務ルールは、元のコードの行と対応しています。COBOL を読めない経理の担当者も、文書で内容を確認できます。
ほ AWS Transform MGN は、x86 のサーバーを複製するサービスです。メインフレームは対象外です。
試 「機能を変えずに Java にする」→ リファクタリング、「業務ごとに新しく設計する」→ Reimagine です。''',
 fig=dict(title='|分析・変換・並行稼働|の順に、会計システムを移行する', g='''
 u=users:会計に詳しい社員／2 人 | w=ci-doc:業務ルールの文書 | . | a=aurora:Amazon Aurora／会計の DB
 m=server:メインフレーム／COBOL・JCL・Db2 | s=s3:Amazon S3／ソースコード | t=awstransform:AWS Transform／分析と変換 | j=ecs:Amazon ECS／会計の Java
 . | . | r=s3:Amazon S3／新旧の結果 | q=athena:Amazon Athena／残高の照合
 [dc 本社データセンター] u m [acct 会計アカウント] w s t a j r q
 m>s 1; s>t; t>w 2; u>w; t>j 3; j>a; m>r 4 dash; j>r; r>q 5''', steps=['COBOL・コピーブック・JCL・Db2 の定義を S3 に保存し、AWS Transform が依存関係を分析します。', '抽出した業務ルールを文書にし、社員 2 人が確認します。使われていない 3 割のプログラムは廃止します。', '機能を変えないプログラムを Java に変換し、ECS で実行します。Db2 の表は Aurora に移します。', '3 か月間、新旧に同じデータを入力し、両方の結果を S3 に保存します。', 'Athena で、勘定ごとの残高を 1 円まで照合します。月末と四半期末の処理も含めます。'], d='''し 変換した Java は、AWS Transform for mainframe のランタイムと一緒に、EC2・ECS・EKS で実行します。
し 使われていないプログラムは、依存関係と、実行の記録から探します。先に廃止すると、変換とテストの量が減ります。
ほ COBOL のまま実行環境を移す方法は、リプラットフォームです。AWS Mainframe Modernization のマネージドの実行環境は、新規の受付を終了しました。
試 「メインフレームは残し、データの分析だけを始める」→ 変更データを AWS に複製し、S3 や Redshift で分析します。'''),
 code=dict(title='新旧の残高を、|勘定ごとに 1 円まで|照合する', sec='SQL ・ Amazon Athena', cap='同じ日の残高を比較し、一致しない勘定だけを表示するクエリ', lang='sql', src='''WITH diff AS (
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
ORDER BY ABS(new_yen - old_yen) DESC;''', marks=[(7, 'FULL OUTER', '片方だけにある勘定も、不一致として表示します。'), (9, '2027-06-30', '四半期末です。決算の処理の結果も、同じクエリで照合します。'), (13, '<>', '端数の処理の違いで、1 円の差が出ることがあります。')], d='''し `COALESCE` は、値がないときに 0 を返します。片方にしかない勘定は、残高 0 との差として表示されます。
ほ 合計だけの比較では、2 つの勘定の間の誤りが打ち消し合い、見つかりません。勘定ごとに比較します。
注 COBOL の金額は固定小数点です。Java の `double` で計算すると誤差が出るので、`BigDecimal` を使います。
注 文字コードが EBCDIC から変わると、並べ替えの順番も変わります。帳票の行の順番も照合します。'''),
 table=dict(title='メインフレームの移行方法を、|変更の量と期限|で選ぶ', cols=['移行方法', '内容', '向く条件'], rows=[('リタイア', '使われていないプログラムを廃止する', '実行の記録がない'), ('リプラットフォーム', 'COBOL のまま、実行環境を移す', '変更がなく、期限が近い'), ('リファクタリング', 'COBOL を Java に変換する', '機能を変えず、Java で保守したい'), ('Reimagine（再設計）', '業務ルールから新しく実装する', '変更が多く、事業の価値が高い'), ('データの複製', '変更データを AWS に送る', '移行の前に、分析を始めたい')], hi=2, d='''し 1 つのメインフレームの中でも、機能ごとに方法を選びます。みなと商店は、請求だけを Reimagine にし、残りを Java に変換しました。
し Reimagine では、AWS Transform が業務ルールから要件と受け入れ基準を作ります。実装は、Kiro などの開発用のエージェントで行います。
試 「COBOL の開発者が、移行の後も保守を続ける」→ リプラットフォームです。Java に変換すると、必要なスキルが変わります。
注 変換だけでは、古い業務の流れは変わりません。業務を見直したい機能は、先に Reimagine の対象に分けます。'''),
 quiz=[('仕様書のない 300 万行の COBOL がある。業務ルールを文書にし、機能を変えずに Java へ変換して AWS で実行したい。最も短い期間で行うには、どうするか。', [('AWS Transform for mainframe で、分析・文書化・Java への変換を行い、新旧の結果を照合する', '依存関係の分析から変換まで自動化でき、人は確認とテストに集中できます。'), ('AWS Mainframe Modernization のマネージドの実行環境に、COBOL を移行する', '新規の受付を終了しています。COBOL のままで、Java にもなりません。'), ('AWS Transform custom で、COBOL を変換する独自の定義を作成する', '定義の作成と検証から始めます。メインフレームの依存関係の分析や JCL は対象外です。'), ('AWS DMS で Db2 を Aurora に移行し、アプリは後で変換する', 'データだけの移行です。業務ルールの文書化も、COBOL の変換もできません。')], 'COBOL の分析・文書化・Java への変換は、AWS Transform for mainframe で行います。'), ('COBOL から変換した会計の Java アプリが、単体テストにすべて合格した。仕様書はない。切り替えの前に、計算結果の誤りを見つけるには、どうするか。', [('月末の処理を含む期間、新旧に同じ入力を与え、出力をすべて照合する', '仕様書にないルールや端数の処理の違いも、実際のデータで見つかります。'), ('変換した Java のコードから単体テストを追加し、カバレッジを 100% にする', '変換した後のコードが基準になり、元の COBOL との違いは見つかりません。'), ('CloudWatch Synthetics で、主な画面の操作を 5 分ごとに確認する', '画面の動作は確認できますが、夜間のジョブの計算結果は確認できません。'), ('AWS Fault Injection Service で、ECS のタスクの停止を注入する', '障害からの回復を確認する方法です。計算結果の誤りは見つかりません。')], '変換したアプリは、新旧の並行稼働で、実際の出力を照合します。')]),

dict(skill='4.1.6',
 t='|AWS Transform| で .NET Framework を Linux に移行する',
 wrong='Windows の環境で使い続ける',
 right='Linux と Aurora PostgreSQL に変換',
 need='48 の .NET Framework のアプリの、Windows と SQL Server のライセンスをなくしたい',
 cmp='''
 l=alb:Application Load Balancer／振り分け | e-=ec2:Amazon EC2／Windows と .NET Framework & f+=fargate:AWS Fargate／Linux の .NET 10 | q-=ec2:Amazon EC2／SQL Server Enterprise & a+=aurora:Amazon Aurora／PostgreSQL 互換
 . | t+=awstransform:AWS Transform／コードと DB の変換 | c-=tag:ライセンス／コストの 55%
 - l>e; e>q; c>q bad
 + l>f; f>a; t>f dash; t>a dash''',
 prob='移行した 48 の .NET Framework のアプリは、コストの 55% が Windows と SQL Server のライセンスで、手作業で変換すると 6 年かかる',
 key='「.NET Framework」「ライセンスをなくす」→ AWS Transform で、Linux で動く .NET と Aurora PostgreSQL に変換',
 kw=('数百のリポジトリの Java 8 を、社内の共通のルールで Java 17 に更新したい', 'AWS Transform custom', '変換の定義を作り、多数のリポジトリに適用する'),
 d='''場 会計の変換も始まり、本社データセンターを閉鎖できる見通しです。次は、EC2 に移行した後のコストです。
場 48 の .NET Framework のアプリは、Windows Server だけで動き、データベースは SQL Server の Enterprise エディションです。
し AWS Transform は、.NET Framework 3.5 以降のコードを、Linux でも動く .NET 8 か .NET 10 に変換します。
し Linux で動くと、Windows のライセンスが不要です。Graviton の Fargate や Lambda も選べます。
ほ Windows コンテナにすると、コードの変更は少なくて済みますが、Windows のライセンスは残ります。
試 「ソースコードがない」「変更できない」→ Windows の EC2 のまま、Compute Optimizer でインスタンスの大きさを見直します。''',
 fig=dict(title='|.NET と SQL Server| を変換し、プルリクエストで確認する', g='''
 g=git:Git リポジトリ／48 のアプリ | t=awstransform:AWS Transform／評価と変換 | s=ec2:Amazon EC2／SQL Server | d=dms:AWS DMS／データの移行
 u=users:開発者／変更の確認 | b=codebuild:AWS CodeBuild／テストとイメージ作成 | f=fargate:AWS Fargate／Linux の .NET 10 | a=aurora:Amazon Aurora／PostgreSQL 互換
 [acct 社内共有アカウント] t s d b f a
 g>t 1 both; t>s 2; s>d 3; d>a; u>g 4; g>b; b>f 5; f>a''', steps=['AWS Transform が、48 のアプリのコードを .NET 10 に変換し、新しいブランチに保存します。', '同時に SQL Server に接続し、表とストアドプロシージャを PostgreSQL 用に変換します。', 'DMS が、SQL Server のデータを Aurora PostgreSQL に移行します。', '開発者が、プルリクエストで変更の内容を確認し、承認します。', 'CodeBuild がテストとイメージの作成を行い、合格したアプリを Fargate にデプロイします。'], d='''し 接続して変換できるのは、同じリージョンの EC2 か RDS で動く、2008 R2〜2022 の SQL Server です。社内のサーバーは、先に移行します。
し アプリと、そのデータベースは、同じウェーブで変換します。コードの中の SQL も、PostgreSQL 用に変わります。
し ASP.NET Web Forms の画面は、Blazor に変換されます。WinForms と WPF の変換は、プレビューです。
ほ DMS Schema Conversion だけでも、SQL Server の表は変換できます。アプリのコードの変換は含みません。
注 Windows 専用の製品に依存するアプリは、Windows の EC2 に残し、代わりの製品を検討します。'''),
 code=dict(title='|日時と文字コードの処理|が、Linux で正しく動くかをテストする', sec='C# ・ .NET 10 と xUnit', cap='Linux で違いが出やすい、タイムゾーンと Shift_JIS のテスト', lang='csharp', src='''public class LinuxPortTests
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
}''', marks=[(6, 'Asia/Tokyo', 'タイムゾーンのデータがないコンテナイメージでは、例外になります。'), (13, 'RegisterProvider', '新しい .NET では、登録しないと Shift_JIS を使えません。'), (15, 'Path.Combine', 'Linux では、パスの区切りの文字が「/」に変わります。')], d='''し .NET Framework は Shift_JIS を最初から使えます。新しい .NET では、登録しないと `GetEncoding` が例外を返します。
し テストは、本番と同じコンテナイメージの中で実行します。開発者の Windows で合格しても、Linux の違いは見つかりません。
ほ レジストリや COM に依存するコードは、テストでは直せません。AWS Transform の評価レポートで、変換の前に確認します。
注 `InvariantGlobalization` を有効にすると、イメージは小さくなりますが、日本語の並べ替えや日付の書式が変わります。'''),
 table=dict(title='Windows のアプリのコストを、|変更できる範囲|ごとに下げる', cols=['変更できる範囲', '選ぶ方法', 'なくなるライセンス'], rows=[('変更できない', 'EC2 の大きさの見直し、BYOL', 'なし'), ('SQL Server のエディション', 'Enterprise から Standard に変更', '差額だけ'), ('データベースの接続先', 'Babelfish for Aurora PostgreSQL', 'SQL Server'), ('コードとデータベース', '.NET（Linux）と Aurora PostgreSQL', 'Windows と SQL Server')], hi=3, d='''し BYOL は、保有するライセンスを AWS で使う方法です。Windows Server は、Dedicated Hosts などの条件を満たすときだけ持ち込めます。
し Compute Optimizer は、Enterprise の機能を使っていない SQL Server を見つけ、Standard への変更を推奨します。
ほ Babelfish は、T-SQL のすべてには対応していません。移行の前に、Babelfish Compass で、対応していない機能を調べます。
試 「SQL Server のアプリのコードを、できるだけ変更しない」→ Babelfish、「Windows のライセンスもなくす」→ .NET の変換です。'''),
 quiz=[('60 の .NET Framework のアプリと SQL Server が、EC2 で動いている。ソースコードはある。Windows と SQL Server のライセンスをなくし、短い期間でコンテナに移行したい。どうするか。', [('AWS Transform で .NET 10 と Aurora PostgreSQL に変換し、Linux のコンテナで動かす', 'コードとデータベースを一緒に変換でき、2 つのライセンスが不要になります。'), ('Windows コンテナにして Fargate で動かし、RDS for SQL Server に移行する', 'コンテナになりますが、Windows と SQL Server のライセンスの料金が残ります。'), ('Babelfish for Aurora PostgreSQL に接続先を変更し、アプリは EC2 で動かす', 'SQL Server のライセンスはなくなりますが、Windows のライセンスが残ります。'), ('Dedicated Hosts に、保有する Windows と SQL Server のライセンスを持ち込む', '保有するライセンスを使う方法です。ライセンスはなくなりません。')], 'Windows と SQL Server のライセンスをなくすには、コードとデータベースの両方を変換します。'), ('.NET Framework から変換したアプリを、Linux の Fargate で動かした。Windows では成功したのに、イメージの中の Data/Master.csv の読み取りが「ファイルが見つからない」で失敗する。コードの指定は data/master.csv である。原因はどれか。', [('Linux では、ファイルとフォルダーの名前の大文字と小文字が区別される', 'Windows では同じ名前として扱われます。コードの指定を、実際の名前に合わせます。'), ('Shift_JIS の文字コードを登録していない', '文字コードを使う処理で例外になります。ファイルが見つからないエラーにはなりません。'), ('タスクロールに、Amazon S3 の読み取りの権限がない', 'コンテナイメージの中のファイルです。読み取りに IAM の権限は使いません。'), ('タスクの一時ストレージが、既定の 20 GiB では足りない', '空き容量の不足は、書き込みのエラーになります。読み取りは失敗しません。')], 'Linux に移行するアプリは、ファイル名の大文字と小文字、文字コード、タイムゾーンをテストします。')])]
SERVICES = [('awstransform', 'AWS Transform', '依存関係の分析と移行計画、COBOL と .NET の変換を行う'),
 ('mgn', 'AWS Transform MGN', 'サーバーを稼働中に複製し、短い停止で切り替える'),
 ('dms', 'AWS DMS', 'データベースの全件と変更を、別のエンジンにも複製する'),
 ('datasync', 'AWS DataSync', 'ファイルの差分を転送し、内容を検証する'),
 ('fargate', 'Amazon ECS on AWS Fargate', 'サーバーを管理せずに、移行したアプリのコンテナを実行する'),
 ('aurora', 'Amazon Aurora', '在庫・発注のデータベースの、バックアップとフェイルオーバーを自動で行う'),
 ('alb', 'Application Load Balancer', 'パスと重みで、新旧のサービスにリクエストを振り分ける'),
 ('kinesis', 'Amazon Kinesis Data Streams', '既存のデータベースの変更を、新しいサービスに渡す')]
SOURCES = ['https://docs.aws.amazon.com/transform/latest/userguide/what-is-service.html|AWS Transform の概要',
 'https://aws.amazon.com/transform/faq/|AWS Transform のよくある質問',
 'https://docs.aws.amazon.com/transform/latest/userguide/transform-app-mainframe.html|AWS Transform：メインフレーム',
 'https://docs.aws.amazon.com/mgn/latest/ug/what-is-mgn.html|AWS Transform MGN の概要',
 'https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html|DMS：スキーマの変換',
 'https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Validating.html|DMS：データ検証',
 'https://aws.amazon.com/datasync/faqs/|AWS DataSync のよくある質問',
 'https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html|大規模移行の 7 つの移行戦略',
 'https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/strangler-fig.html|strangler fig パターン']
