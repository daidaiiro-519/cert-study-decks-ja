# -*- coding: utf-8 -*-
"""DOP-C02 分野2 その3（タスク 2.3：複雑な作業と大規模な環境の自動化）の原稿。"""
META = dict(gl_per=10,
 id='dop-2c',
 task='2.3',
 title='運用の自動化',
 part_title='分野2 その3',
 task_ja='複雑な作業と大規模な環境のための、自動化のしくみを設計・構築する',
 hero=('手順書を、', '動くコードにする'),
 hero_sub='AWS Systems Manager・AWS Config・AWS Lambda・AWS Step Functions・Amazon EventBridge・AWS SDK',
 intro='65 のアカウントは、標準の設定で作れるようになりました。次は、その中にある 1,240 台のサーバーの運用です。一覧の作成、パッチの適用、作業の手順を自動にします。',
 how_title='大規模な運用の自動化は、|可視化 → 標準化 → 自動実行|の順に設計する',
 how=[('1. 可視化', 'blue', 'ssm:Systems Manager|全サーバーを管理 -> athena:Amazon Athena|一覧を検索', ['すべてのサーバーを、マネージドノードにします。', 'ソフトウェアの一覧を、自動で収集します。', '65 アカウントの情報を、SQL で検索します。']), ('2. 標準化', 'purple', 'ssm:State Manager|設定を適用 -> config:Config ルール|違反を検出', ['パッチは、検証の 7 日後に本番へ適用します。', 'OS とアプリの設定を、30 分ごとに適用します。', '禁止のソフトウェアを、自動で検出します。']), ('3. 自動実行', 'green', 'ssm:Automation|運用の作業 -> sfn:Step Functions|大量の処理', ['86 本の手順書を、ランブックにします。', '大量の処理は、分散マップで並列に実行します。', 'イベントを使い、API の呼び出しを減らします。'])],
 goal='1,240 台のサーバーを、自動で運用できる構成',
 back='7 つの間違いを直した構成',
 closing=('手順書をランブックにし、', '失敗した分を再実行する'),
 rules=[('すべてのサーバーを、マネージドノードにする', '権限がないと、一覧・パッチ・修復は動かない'), ('繰り返す作業は、ランブックで実行する', '権限は実行用のロールに付け、担当者に渡さない'), ('API の制限は、本番のアプリと共有している', '間隔を広げて再試行し、呼び出しを減らす')],
 next='次は「分野3 その1・高可用性」（タスク 3.1）',
 terms={'デフォルトのホスト管理設定': 'インスタンスプロファイルがない EC2 も、マネージドノードにする Systems Manager の設定', 'Quick Setup': 'Systems Manager の設定を、組織の複数のアカウントとリージョンにまとめて適用する機能', 'ハイブリッドアクティベーション': 'オンプレミスのサーバーなどを、マネージドノードとして登録するための設定', '関連付け': 'State Manager で、SSM ドキュメント・対象のノード・スケジュールを結び付ける設定', 'SSM ドキュメント': 'Systems Manager が実行する操作を、JSON か YAML で定義した文書', 'Maintenance Windows': '決めた時間帯に、パッチの適用などの作業を実行する Systems Manager の機能', 'Patch now': '選んだノードに、すぐパッチを適用する Patch Manager の操作', 'Playbook': 'サーバーの望ましい状態を YAML で定義した、Ansible の設定ファイル', 'レシピ': 'サーバーの設定の手順を定義した、Chef のコード', 'OpsWorks': 'Chef や Puppet でサーバーを設定するサービス。2024 年に提供を終了した', 'Config アグリゲータ': '複数のアカウントとリージョンの、AWS Config の設定と評価の結果を集約する機能', 'Systems Manager Compliance': 'マネージドノードの、パッチと関連付けの準拠状況を表示する機能', '実行用のロール': 'ランブックが、利用者の代わりに AWS の API を呼び出すときに使う IAM ロール', 'aws:approve': '承認者が承認か拒否をするまで、ランブックを一時停止するアクション', 'スナップショット': 'EBS ボリュームの、ある時点のデータのバックアップ', '標準ワークフロー': '最長 1 年間実行でき、実行履歴が残る、Step Functions のワークフローの種類', 'リドライブ': '失敗したワークフローを、失敗したステップから再実行する Step Functions の操作', 'ごみ箱': '削除したスナップショットや AMI を、決めた日数だけ残し、復元できるようにする機能', 'チェックポイント': '長い処理の途中の結果を保存し、中断した後に再開できるようにした時点', 'RequestLimitExceeded': 'Amazon EC2 の API で、リクエスト数の制限を超えたときのエラー', 'adaptive': 'スロットリングの応答に合わせ、送信の速さも下げる、AWS SDK の再試行モード', 'ページネーター': 'NextToken を使って続きのページを順に取得する、AWS SDK の機能', 'ウェイター': 'リソースが決めた状態になるまで、一定の間隔で確認する、AWS SDK の機能'},
 d_how='''章 タスク 2.3 で問われるのは、インベントリ・設定・パッチの管理、Lambda 関数による自動化、望ましい状態の維持、ソフトウェアのコンプライアンスです。
章 Systems Manager や AWS Config の機能で足りる場合は、関数を自作しません。保守するコードが増えるためです。
読 左の列から順に設計します。マネージドノードになっていないサーバーには、パッチの適用も、ランブックからのコマンドの実行もできません。''',
 d_task='''章 サーバーの一覧・パッチ・設定・ソフトウェアの評価を、Systems Manager と AWS Config で自動にします。
章 手順書はランブックに、大量の処理は Step Functions と Lambda 関数に置き換えます。
章 最後に、AWS SDK で API を呼び出すときの、再試行とページネーションを扱います。
読 ケース 1〜4 がサーバーの管理、ケース 5 と 6 が作業の自動化、ケース 7 が API の呼び出し方です。''',
 goal_g='''
 o=server:店舗のサーバー／380 台#1 | . | p=ssm:パッチポリシー／7 日後に本番#2 | e=ec2:Amazon EC2／860 台#1 | m=ssm:State Manager／30 分ごとに適用#3
 u=users:運用の担当者 | a=athena:Amazon Athena／SQL で検索#1 | s=s3:Amazon S3／インベントリの集約#1 | i=ssm:Systems Manager Inventory／12 時間ごと#1 | c=config:Config ルール／禁止と必須#4
 . | r=ssm:Systems Manager Automation／承認と開始#5 | . | . | n=ssm:Systems Manager Automation／作業と修復#4,5
 . | f=sfn:分散マップ／100 個ずつに分割#6 | l=lambda:AWS Lambda／削除と API の再試行#6,7 | . | b=ebs:EBS スナップショット／古い分を削除#6
 [acct 管理アカウント] p [acct 運用アカウント] a s r f l [acct 65 のアカウント] e m i c n b [dc 店舗] o
 p>e; m>e; e>i; o>i; i>s; a>s; u>a; i>c; c>n; u>r; r>n; n>b; f>l; l>b''',
 d_goal='''章 サーバーの一覧・パッチ・設定・ソフトウェアの評価は、担当者が操作しなくても進みます。担当者は、検索・作業の開始・承認だけを行います。
章 運用アカウントのランブックと Lambda 関数は、対象のアカウントのロールを引き受けて作業します。担当者には、EC2 を変更する権限を渡しません。
読 左から、店舗と担当者、運用アカウント、65 のアカウントの順に並びます。上の 2 段がサーバーの管理、3 段目が作業の実行、4 段目がスナップショットの削除です。
読 パッチポリシーは、Quick Setup の設定として管理アカウントに作成し、OU を指定して各アカウントに適用します。''',
 no=('ベースライン', '環境', '分類', '検証', 'バッチ', 'オートメーション', 'マネージドルール', 'データカタログ', 'アラーム'),
 names={'デフォルトのホスト管理設定': ('インスタンスプロファイルがない EC2 も、Systems Manager のマネージドノードにする設定', 'https://docs.aws.amazon.com/systems-manager/latest/userguide/managed-instances-default-host-management.html'), 'Systems Manager Compliance': ('マネージドノードの、パッチと関連付けの準拠状況を表示する機能', 'https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-compliance.html'), 'ごみ箱': ('削除したスナップショットや AMI を、決めた日数だけ残し、復元できるようにする機能', 'https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin.html')})
CASES = [
dict(skill='2.3.1',
 t='|Systems Manager Inventory|で、ソフトウェアを検索する',
 wrong='サーバーの一覧を手作業で更新する',
 right='インベントリを自動で収集し、検索する',
 need='65 のアカウントのサーバーにあるソフトウェアのバージョンを、すぐに検索したい',
 cmp='''
 u=users:運用の担当者 | x-=doc:手作業の一覧表 & a+=athena:Amazon Athena | s+=s3:集約用のバケット
 . | e=ec2:860 台のサーバー | i+=ssm:Systems Manager Inventory
 - u>x 月 1 回; x>e bad 320 台が不明
 + u>a; a>s SQL; e>i 12 時間ごと; i>s 同期''',
 prob='重大な脆弱性が公表された日、対象のバージョンが入ったサーバーを探すのに 4 日かかり、320 台は確認できなかった',
 key='「全アカウントのサーバーのソフトウェアを検索」→ Systems Manager Inventory と、リソースデータの同期（S3・Athena）',
 kw=('セキュリティグループなど、AWS リソースの設定の変更履歴を調べたい', 'AWS Config', 'インベントリが収集するのは、OS の中の情報'),
 d='''場 65 のアカウントは、作成と同時に標準の設定が適用されるようになりました。その翌週、広く使われるライブラリの重大な脆弱性が公表されます。
場 サーバーの一覧表は、月 1 回の手作業の更新です。1,240 台のうち 320 台は、Systems Manager のコンソールにも表示されませんでした。
し Systems Manager で管理するには、SSM Agent と、Systems Manager を呼び出す権限が必要です。320 台の EC2 には、権限を渡すインスタンスプロファイルがありませんでした。
し リソースデータの同期は、65 アカウントのインベントリを 1 つの S3 バケットに送ります。調査の時間は、4 日から 10 分になりました。
ほ Amazon Inspector は、既知の脆弱性を検出するサービスです。インベントリはソフトウェアの名前とバージョンを収集し、脆弱性は判定しません。
試 「オンプレミスのサーバーも同じ方法で管理」→ ハイブリッドアクティベーションで登録し、マネージドノードにします。''',
 fig=dict(title='|全サーバーのインベントリ|を、1 つの S3 バケットに集約する', g='''
 . | d=ssm:デフォルトのホスト管理設定／権限を付与 | e=ec2:Amazon EC2／860 台 | . | .
 o=server:店舗のサーバー／380 台を登録 | . | i=ssm:Systems Manager Inventory／12 時間ごと | s=s3:Amazon S3／65 アカウント分 | a=athena:Amazon Athena／バージョンで検索
 . | . | c=config:AWS Config／変更の履歴 | g=gluecatalog:AWS Glue Data Catalog／表の定義 | .
 [acct 各アカウント] d e i c [acct 運用アカウント] s a g [dc 店舗] o
 d>e 1; o>i 2; e>i 3; i>s 4 同期; a>s 5; a>g; i>c 6''', steps=['デフォルトのホスト管理設定が、860 台の EC2 に、Systems Manager を使う権限を付与します。', '店舗の 380 台は、ハイブリッドアクティベーションで登録し、マネージドノードにします。', 'インベントリが、アプリ・OS・ネットワークの情報を、12 時間ごとに収集します。', 'リソースデータの同期が、収集した情報を、運用アカウントの S3 バケットに送ります。', 'Athena が、S3 のデータを SQL で検索し、対象のバージョンが入ったサーバーの一覧を返します。', 'AWS Config が、ソフトウェアの追加と削除を記録します。追加された時期を調べられます。'], d='''し デフォルトのホスト管理設定の対象は、SSM Agent 3.2.582.0 以上で、IMDSv2 を使う EC2 です。IMDSv1 には対応していません。
し この設定は、アカウントとリージョンごとに有効にします。Quick Setup を使うと、OU とリージョンを指定してまとめて有効にできます。
ほ S3 のインベントリは、新しい情報で上書きされます。過去の状態を調べるときは、AWS Config の履歴を使います。
試 「SSM Agent は動作しているが、マネージドノードに表示されない」→ IAM の権限と、Systems Manager のエンドポイントへの HTTPS の接続を確認します。
注 リソースデータの同期は、アカウントとリージョンの組ごとに作成します。StackSets で配布すると、設定の漏れを防げます。'''),
 code=dict(title='インベントリの|収集と同期|を、CloudFormation で設定する', sec='AWS CloudFormation ・ Systems Manager', cap='ソフトウェアの情報を 12 時間ごとに収集し、S3 に送るテンプレートの抜粋', lang='yaml', src='''GatherInventory:
  Type: AWS::SSM::Association
  Properties:
    Name: AWS-GatherSoftwareInventory
    Targets:
      - Key: InstanceIds
        Values: [ "*" ]
    ScheduleExpression: rate(12 hours)
    Parameters:
      applications: [ Enabled ]
      services: [ Enabled ]
      networkConfig: [ Enabled ]
InventorySync:
  Type: AWS::SSM::ResourceDataSync
  Properties:
    SyncName: org-inventory
    SyncType: SyncToDestination
    S3Destination:
      BucketName: minato-inventory
      BucketRegion: ap-northeast-1
      SyncFormat: JsonSerDe''', marks=[(7, '"*"', 'アカウントとリージョンの、すべてのマネージドノードが対象です。'), (8, '12 hours', '収集の間隔です。最短は 30 分です。'), (14, 'ResourceDataSync', '新しい情報を収集するたびに、S3 バケットのデータを更新します。')], d='''し インベントリの収集は、State Manager の関連付けとして動作します。実行の結果は、State Manager の画面で確認できます。
し 送信先のバケットには、`ssm.amazonaws.com` からの書き込みを許可するバケットポリシーが必要です。
ほ 社内の管理番号のように、標準で収集しない情報は、カスタムインベントリとして登録します。
注 別のリージョンのバケットに同期すると、データ転送の料金がかかる場合があります。'''),
 table=dict(title='サーバーとリソースを調べるサービスを、|内容|で選ぶ', cols=['調べる内容', 'サービス', '対象'], rows=[('OS の中のソフトウェア', 'Systems Manager Inventory', 'EC2・オンプレミスのサーバー'), ('リソースの設定と変更履歴', 'AWS Config', '記録を有効にした AWS リソース'), ('リソースがある場所', 'AWS Resource Explorer', '複数のリージョンのリソース'), ('既知の脆弱性', 'Amazon Inspector', 'EC2・ECR・Lambda'), ('API を呼び出した利用者', 'AWS CloudTrail', 'AWS の API の操作')], hi=0, d='''し AWS Config でも、`AWS::SSM::ManagedInstanceInventory` を記録の対象にすると、OS の中のソフトウェアの変更履歴が残ります。
ほ AWS Config の高度なクエリは、記録したリソースの現在の設定を、SQL で検索する機能です。過去の設定は、履歴の画面で確認します。
試 「セキュリティグループを変更した利用者」→ CloudTrail、「変更の前後の設定」→ AWS Config です。'''),
 quiz=[('65 のアカウントに、EC2 とオンプレミスのサーバーがある。インストール済みのパッケージのバージョンを、すべてのサーバーについて SQL で検索したい。運用の負担が最も少ない方法はどれか。', [('Systems Manager Inventory で収集し、リソースデータの同期で 1 つの S3 バケットに送り、Athena で検索する', '収集・集約・検索を、用意された機能の設定だけで実現できます。'), ('Run Command で全サーバーのパッケージの一覧を出力し、S3 バケットに保存する', 'アカウントごとの実行と、出力を検索できる形式に変換する処理が必要です。'), ('Config アグリゲータで EC2 の設定を集約し、高度なクエリで検索する', 'EC2 の設定は、種類やタグなどの情報です。パッケージのバージョンは含まれません。'), ('Amazon Inspector を有効にし、検出結果を監査アカウントに集約する', '検出結果は、脆弱性があるパッケージだけです。すべてのパッケージは検索できません。')], 'OS の中の情報は Systems Manager Inventory で収集し、S3 に集約します。'), ('1 台の EC2 が、Systems Manager のマネージドノードに表示されない。最新の SSM Agent が動作し、IMDSv2 を使っている。インスタンスプロファイルはない。プライベートサブネットから、NAT ゲートウェイでインターネットに接続できる。どう直すか。', [('デフォルトのホスト管理設定を有効にする', 'インスタンスプロファイルがなくても、Systems Manager を使う権限を付与できます。'), ('Systems Manager の VPC エンドポイントを作成する', 'NAT ゲートウェイで接続できるので、ネットワークの経路は原因ではありません。'), ('セキュリティグループで、インバウンドの 443 番ポートを許可する', 'SSM Agent からアウトバウンドで接続します。インバウンドの許可は不要です。'), ('ハイブリッドアクティベーションで、インスタンスを登録する', 'オンプレミスのサーバーなど、EC2 以外を登録する方法です。')], 'マネージドノードには、SSM Agent・IAM の権限・ネットワークの接続の 3 つが必要です。')]),

dict(skill='2.3.1',
 t='|パッチポリシー|で、検証の 7 日後に本番へ適用する',
 wrong='アカウントごとにパッチの予定を決める',
 right='組織のパッチポリシーで適用する',
 need='検証環境で確認したパッチだけを、1,240 台のサーバーに同じ基準で適用したい',
 cmp='''
 a=users:運用の担当者 | q-=ssm:Patch Manager／65 通りの予定 & p+=ssm:パッチポリシー／OU で指定 | n=ec2:検証環境の EC2
 . | b+=tag:パッチベースライン／7 日後に承認 | r=ec2:本番の EC2
 - a>q; q>n; q>r bad 未検証で適用
 + a>p; b>p; p>n 毎週水曜; p>r 7 日後''',
 prob='パッチの適用率は 61% だった。検証せずに本番へ適用したパッチが原因で、伝票の発行が 3 時間止まった',
 key='「複数のアカウントのパッチを、1 つの設定で管理」→ Quick Setup のパッチポリシー（OU とリージョンを指定）',
 kw=('1 つのアカウントで、パッチの適用とほかの作業を、同じ時間帯に行いたい', 'Systems Manager の Maintenance Windows', '対象は、1 つのアカウントとリージョン'),
 d='''場 サーバーの一覧がそろうと、パッチの適用率は 61% だと分かりました。65 アカウントの担当者が、別々の予定で適用していたためです。
場 伝票のアプリでは、検証していないパッチを本番の EC2 に適用し、伝票の発行が 3 時間止まったこともありました。
し パッチポリシーは、Quick Setup の設定の 1 つです。スキャンとインストールの予定を別々に決められ、スキャンの既定は毎日です。
し 後から追加したアカウントやサーバーも、対象の OU とリージョンにあれば、自動で対象になります。適用率は 98% になりました。
ほ Auto Scaling のようにサーバーを入れ替える構成では、Image Builder でパッチ適用済みの AMI を作り、起動テンプレートを更新します。
試 「緊急のパッチを、1 つのアカウントのサーバーにすぐ適用」→ Patch now です。''',
 fig=dict(title='|検証環境で確認したパッチ|を、7 日後に本番へ適用する', g='''
 u=users:運用の担当者／検証環境を確認 | b=tag:パッチベースライン／検証用と本番用 | p=ssm:パッチポリシー／毎週水曜 | n=ec2:Amazon EC2／検証環境 | s=s3:Amazon S3／適用の結果
 . | . | . | r=ec2:Amazon EC2／本番の 640 台 | .
 [acct 管理アカウント] b p [acct 検証環境のアカウント] n [acct 本番アカウント] r [acct 運用アカウント] s
 b>p 1; p>n 2; u>b 3; p>r 4; n>s 5; r>s''', steps=['検証用のパッチベースラインは公開日に、本番用は 7 日後に、パッチを承認します。', '検証用のパッチポリシーが、毎週水曜に、検証環境の EC2 へ適用します。', '7 日の間に不具合が見つかったら、担当者が、本番用の拒否したパッチの一覧に追加します。', '次の水曜に、本番の EC2 へ 10% ずつ適用します。失敗がしきい値を超えると停止します。', '適用の結果は、リソースデータの同期で、運用アカウントの S3 に集まります。'], d='''し 水曜から水曜までは 7 日なので、本番で承認されるのは、前の週に検証環境へ適用したパッチと同じです。
し 同時に適用する数とエラーのしきい値は、台数か割合で指定します。再起動は「必要な場合に再起動」と「再起動しない」から選びます。
ほ ロードバランサーから外してから適用するなど、前後の処理が必要な場合は、AWS-RunPatchBaselineWithHooks ドキュメントを使います。
試 「適用したパッチが、未適用と表示される」→ ベースラインが違う別のスキャンの結果で、上書きされています。スキャンの設定を 1 つにします。
注 パッチポリシーを使うノードには、Quick Setup が作成するバケット（aws-quicksetup-patchpolicy-）を読み取る権限も必要です。'''),
 code=dict(title='本番用の|パッチベースライン|を、CloudFormation で定義する', sec='AWS CloudFormation ・ Patch Manager', cap='Amazon Linux 2023 のパッチを、公開の 7 日後に承認するパッチベースライン', lang='yaml', src='''ProdBaseline:
  Type: AWS::SSM::PatchBaseline
  Properties:
    Name: al2023-prod
    OperatingSystem: AMAZON_LINUX_2023
    ApprovalRules:
      PatchRules:
        - ApproveAfterDays: 7
          ComplianceLevel: CRITICAL
          PatchFilterGroup:
            PatchFilters:
              - { Key: CLASSIFICATION, Values: [ Security ] }
              - { Key: SEVERITY, Values: [ Critical, Important ] }
        - ApproveAfterDays: 7
          ComplianceLevel: MEDIUM
          PatchFilterGroup:
            PatchFilters:
              - { Key: CLASSIFICATION, Values: [ Bugfix ] }
    RejectedPatches: [ "docker*", "containerd*" ]
    RejectedPatchesAction: BLOCK''', marks=[(8, '7', '公開から 7 日後に承認します。検証用のベースラインでは 0 にします。'), (9, 'CRITICAL', '未適用のときに、準拠状況の画面に表示する重大度です。'), (20, 'BLOCK', 'ほかのパッケージの依存関係で必要になっても、適用しません。')], d='''し ApproveAfterDays は、0〜360 日で指定します。Ubuntu Server と Debian Server のパッチベースラインでは使えません。
し Docker と containerd を拒否しているのは、ECS のコンテナの実行環境を、AMI の入れ替えで更新するためです。
ほ ApproveUntilDate は、日付を指定し、その日までに公開されたパッチだけを承認する設定です。適用するパッチを固定できます。
注 緊急の脆弱性では、7 日を待てません。検証環境で確認した後、Patch now で、対象のサーバーだけに適用します。'''),
 table=dict(title='パッチの適用方法を、|対象の範囲|で選ぶ', cols=['適用方法', '対象の範囲', '向く場面'], rows=[('パッチポリシー', '組織・OU・複数のリージョン', '組織の標準（推奨）'), ('Maintenance Windows', '1 アカウント・1 リージョン', 'ほかの作業と同じ時間帯'), ('Patch now', '1 アカウント・1 リージョン', '緊急のパッチ'), ('AWS-RunPatchBaselineWithHooks', '選んだマネージドノード', '適用の前後に処理を追加'), ('EC2 Image Builder', 'AMI', '入れ替えるサーバー')], hi=0, d='''し Maintenance Windows には、Run Command・Automation・Lambda・Step Functions の 4 種類のタスクを登録できます。
ほ パッチグループは、ノードのタグでパッチベースラインを選ぶ、以前からの方法です。パッチポリシーでは、OS ごとに選ぶので不要です。
試 「適用はせず、未適用のパッチだけを毎日確認」→ パッチポリシーの操作を、スキャンだけにします。'''),
 quiz=[('50 のアカウントと 3 つのリージョンの EC2 に、同じ基準と予定でパッチを適用したい。新しいアカウントも、自動で対象にする。管理する設定が最も少ない方法はどれか。', [('Quick Setup で、OU とリージョンを指定したパッチポリシーを作成する', '1 つの設定で、複数のアカウントとリージョンに適用できます。'), ('StackSets で、各アカウントとリージョンにメンテナンスウィンドウを作成する', '自動で配布できますが、150 個のメンテナンスウィンドウを管理することになります。'), ('State Manager で、AWS-RunPatchBaseline を毎週実行する関連付けを作成する', '1 つの関連付けの対象は、1 つのアカウントとリージョンです。'), ('Image Builder で、パッチ適用済みの AMI を 50 のアカウントに配布する', '起動済みの EC2 には適用されません。インスタンスの入れ替えが必要です。')], '複数のアカウントとリージョンのパッチは、パッチポリシーで管理します。'), ('Auto Scaling グループの EC2 にパッチを適用した。翌日、スケールアウトで起動した EC2 には、パッチが適用されていなかった。起動にかかる時間は増やせない。どうするか。', [('Image Builder でパッチ適用済みの AMI を定期的に作り、起動テンプレートを更新する', '新しいインスタンスは、起動した時からパッチが適用されています。'), ('ライフサイクルフックで、起動のたびにパッチを適用する', 'パッチは適用されますが、サービスを開始するまでの時間が長くなります。'), ('パッチポリシーのスキャンを、1 日 2 回に増やす', '未適用のパッチを早く検出できますが、起動した時のパッチは古いままです。'), ('ウォームプールを追加し、初期化済みのインスタンスを待機させる', '待機するインスタンスも、同じ古い AMI から起動します。')], 'Auto Scaling では、起動済みの EC2 だけでなく、AMI のパッチも更新します。')]),

dict(skill='2.3.3',
 t='|State Manager|で、サーバーの設定を 30 分ごとに適用する',
 wrong='起動時のスクリプトだけで設定する',
 right='State Manager で定期的に適用する',
 need='サーバーの設定が手作業で変更されても、定義した状態に自動で戻したい',
 cmp='''
 u=users:アプリの担当者 | e=ec2:店舗連携の 84 台 | .
 . | d-=ci-code:ユーザーデータ & m+=ssm:State Manager | p+=s3:Playbook のバケット
 - d>e 初回だけ; u>e bad 手で変更
 + m>e 30 分ごと; e>p 取得; u>e 手で変更''',
 prob='同じ役割の 84 台の設定が 9 種類に分かれていた。再起動した 6 台は古い接続先に接続し、店舗との連携が失敗した',
 key='「サーバーの設定を、望ましい状態に保つ」→ State Manager の関連付け（Ansible・Chef・PowerShell DSC に対応）',
 kw=('多数のサーバーで、調査のコマンドを今すぐ 1 回だけ実行したい', 'Systems Manager の Run Command', '1 回だけなので、後の変更は元に戻らない'),
 d='''場 パッチの適用率は 98% になりました。しかし、店舗連携の 84 台では、再起動した後の障害が続きます。
場 起動時のスクリプトは最初の 1 回しか動作せず、その後は担当者が手作業で設定を変更していました。
し 関連付けは、SSM ドキュメント・対象・スケジュールを結び付ける設定です。対象にタグを指定すると、後から追加したサーバーにも適用します。
し スケジュールの rate 式は、30 分以上、31 日未満で指定します。
ほ 試験ガイドの例にある AWS OpsWorks は、2024 年に提供を終了しました。Chef のレシピも、State Manager で適用します。
試 「ユーザーデータを変更して再起動したが、反映されない」→ ユーザーデータは、既定では最初の起動の時だけ実行されます。''',
 fig=dict(title='|Git の Playbook|を、タグの付いたサーバーに適用し続ける', g='''
 g=git:Git リポジトリ／変更を承認 | p=codepipeline:AWS CodePipeline／S3 に配置 | s=s3:Amazon S3／バージョン別の Playbook | .
 . | . | e=ec2:Amazon EC2／店舗連携の 84 台 | c=ssm:Systems Manager Compliance／準拠状況
 . | . | m=ssm:State Manager／30 分ごと | n=ec2:Amazon EC2／追加したサーバー
 [acct ツールアカウント] p [acct 店舗連携の本番アカウント] s e n m c
 g>p 1; p>s; m>e 2; e>s 3 取得; m>n 4; e>c 5''', steps=['Git リポジトリで承認した Playbook の変更を、CodePipeline が S3 バケットに配置します。', 'State Manager が、Role タグの付いたサーバーに、30 分ごとに適用を指示します。', '各サーバーの SSM Agent が、Playbook を取得して適用します。同じ状態なら変更しません。', '新しく追加したサーバーには、30 分を待たずに適用します。', '適用の結果を、Compliance に記録します。失敗したサーバーは、非準拠と表示されます。'], d='''し S3 の Playbook を使うには、サーバーのロールに、バケットを読み取る権限が必要です。State Manager の権限では取得しません。
し cron 式で ApplyOnlyAtCronInterval を有効にすると、作成した直後には実行せず、決めた時刻まで待ちます。rate 式では使えません。
ほ CodeDeploy は、アプリの新しいバージョンを配置するサービスです。State Manager は、OS とミドルウェアの設定を保つために使います。
試 「何度実行しても同じ結果にする」→ Playbook をべき等にします。追記のコマンドを繰り返すと、30 分ごとに行が増えます。
注 手作業の変更は、次の適用で上書きされます。緊急の変更も、Git の Playbook に反映します。'''),
 code=dict(title='Playbook を適用する |State Manager の関連付け|を定義する', sec='AWS CloudFormation ・ State Manager', cap='Role タグの付いたサーバーに、30 分ごとに Playbook を適用するテンプレートの抜粋', lang='yaml', src='''StoreLinkConfig:
  Type: AWS::SSM::Association
  Properties:
    AssociationName: store-link-config
    Name: AWS-ApplyAnsiblePlaybooks
    Targets:
      - Key: tag:Role
        Values: [ store-link ]
    ScheduleExpression: rate(30 minutes)
    MaxConcurrency: "20%"
    MaxErrors: "5%"
    ComplianceSeverity: HIGH
    Parameters:
      SourceType: [ S3 ]
      SourceInfo:
        - !Sub '{"path":"https://${Bkt}.s3.amazonaws.com/v42/"}'
      PlaybookFile: [ site.yml ]
      InstallDependencies: [ "True" ]
      Check: [ "False" ]''', marks=[(5, 'Ansible', 'AWS が用意したドキュメントです。Chef では AWS-ApplyChefRecipes です。'), (11, '5%', '5% を超えるサーバーで失敗すると、残りのサーバーには適用しません。'), (19, 'Check', 'True にすると、サーバーを変更せずに、差分だけを確認します。')], d='''し MaxConcurrency の既定は 100% です。20% にすると、84 台のうち同時に適用する台数を約 5 分の 1 に抑えられます。
し Playbook の新しいバージョンは、SourceInfo のパスの v42 を変更し、スタックを更新して適用します。
し ComplianceSeverity は、適用に失敗したときに、準拠状況の画面に表示する重大度です。
ほ AWS-ApplyChefRecipes は、Chef サーバーなしで、S3 や GitHub の Cookbook を適用します。確認だけの Why-run モードもあります。
注 InstallDependencies を True にすると、Ansible などがない場合にインストールします。パッケージのリポジトリへの接続が必要です。'''),
 table=dict(title='Systems Manager の機能を、|実行のタイミング|で選ぶ', cols=['機能', '実行のタイミング', '向く場面'], rows=[('Run Command', '手動で 1 回', '調査・緊急の変更'), ('State Manager', '決めた間隔で繰り返す', '設定の維持'), ('Maintenance Windows', '決めた時間帯', '停止を伴う作業'), ('Automation', '手動・イベント・予定', 'AWS の API を使う作業'), ('Session Manager', '利用者が接続している間', 'SSH を使わない調査')], hi=1, d='''し Run Command はサーバーの中でコマンドを実行します。Automation は、AWS の API の呼び出しとコマンドを組み合わせられます。
ほ Parameter Store は、接続先などの設定値を保存する機能です。値を変更しても、サーバーの設定ファイルは自動では変わりません。
試 「SSH のポートを開けずに接続し、操作のログを残す」→ Session Manager です。ログは、S3 か CloudWatch Logs に保存します。'''),
 quiz=[('OpsWorks で管理していた Chef のレシピがある。EC2 に、これからも 1 時間ごとに適用したい。Chef サーバーは運用したくない。どうするか。', [('State Manager で、AWS-ApplyChefRecipes を 1 時間ごとに実行する関連付けを作成する', 'Chef サーバーがなくても、レシピを繰り返し適用できます。'), ('OpsWorks for Chef Automate のサーバーを作成し、レシピを移す', 'OpsWorks は、提供を終了しました。'), ('EC2 のユーザーデータに、レシピを適用するコマンドを書く', '既定では、最初の起動の時だけ実行されます。1 時間ごとには適用されません。'), ('Run Command で、AWS-ApplyChefRecipes を全台に実行する', '実行は 1 回だけです。その後に変更された設定は、元に戻りません。')], 'OpsWorks の代わりに、State Manager でレシピや Playbook を繰り返し適用します。'), ('State Manager の関連付けを、500 台のサーバーに適用する。設定に誤りがあった場合に、全台へ適用される前に止めたい。どの設定を使うか。', [('MaxConcurrency で同時に適用する台数を、MaxErrors で許容する失敗の数を指定する', '少ない台数から適用し、失敗が上限を超えると、残りの適用を止めます。'), ('ApplyOnlyAtCronInterval を有効にする', '決めた時刻まで適用を待つ設定です。その時刻には、全台に適用されます。'), ('ComplianceSeverity を CRITICAL にする', '失敗したときに表示する重大度です。適用は止まりません。'), ('SyncCompliance を MANUAL にする', '準拠状況を記録する方法の設定です。適用は止まりません。')], '多数のサーバーへの適用は、MaxConcurrency と MaxErrors で影響の範囲を抑えます。')]),

dict(skill='2.3.4',
 t='|AWS Config ルール|で、禁止のソフトウェアを検出し修復する',
 wrong='年 1 回の監査で確認する',
 right='Config ルールで評価し、修復する',
 need='禁止のソフトウェアと、必須のソフトウェアの有無を継続して評価し、違反を修復したい',
 cmp='''
 u-=users:監査の担当者 | e=ec2:本番と検証環境 | i+=ssm:Systems Manager Inventory
 . | r+=ssm:Systems Manager Automation | c+=config:Config ルール
 - u>e bad 年 1 回の確認
 + e>i 12 時間ごと; i>c 評価; c>r 違反; r>e 修復''',
 prob='年 1 回の監査で、サポートが終了したデータベースのソフトウェアが 57 台で見つかり、うち 9 台は本番だった',
 key='「禁止・必須のソフトウェアを継続して評価」→ AWS Config のマネージドルールと、Automation ランブックによる修復',
 kw=('パッチの適用と、関連付けの準拠状況を、まとめて確認したい', 'Systems Manager Compliance', 'ルールを作らなくても、2 つの結果を表示する'),
 d='''場 店舗連携の 84 台の設定は、1 種類にそろいました。続く年 1 回の監査で、サポートが終了したソフトウェアが 57 台で見つかります。
場 前の年の監査の後に、担当者がインストールしたものでした。State Manager は、Playbook に定義していないソフトウェアの追加を検出しません。
し ec2-managedinstance-applications-blacklisted は、インベントリのアプリケーション名を、禁止の一覧と比較するマネージドルールです。
し 必須のソフトウェアは、ec2-managedinstance-applications-required で評価します。名前は完全一致で、ワイルドカードは使えません。
ほ 社内の独自の基準は、カスタムコンプライアンスとして Systems Manager Compliance に登録できます。評価の処理は自作します。
試 「一部のリソースだけを、期限付きで修復の対象から外す」→ AWS Config の修復の例外です。有効期限を指定できます。''',
 fig=dict(title='|Config ルール|で違反を検出し、ランブックで修復する', g='''
 . | e=ec2:Amazon EC2／本番と検証環境 | i=ssm:Systems Manager Inventory／12 時間ごと | c=config:AWS Config／変更を記録 | .
 u=users:運用の担当者／影響を確認 | r=ssm:Systems Manager Automation／削除とインストール | . | l=config:Config ルール／禁止と必須 | g=config:Config アグリゲータ／組織の結果
 [acct 各アカウント] e i c l r [acct 監査アカウント] g
 e>i 1; i>c 2; c>l 3; l>r 4 違反; u>r 5; r>e; l>g 6''', steps=['インベントリが、各サーバーのソフトウェアの一覧を、12 時間ごとに収集します。', 'AWS Config が、ソフトウェアの追加・更新・削除を、設定の変更として記録します。', '変更が記録されると、Config ルールが、禁止と必須のソフトウェアを評価します。', '検証環境では、違反を検出すると、ランブックが自動で修復します。', '本番では、担当者がアプリへの影響を確認してから、修復を開始します。', '65 アカウントの評価の結果を、監査アカウントの Config アグリゲータに集約します。'], d='''し 自動修復は、既定で 5 回まで、60 秒の間隔で再試行します。修復に失敗したリソースは、修復の例外に登録され、自動では修復されなくなります。
し Config アグリゲータは、結果を表示する機能です。ほかのアカウントのルールの変更や、修復の開始はできません。
ほ 組織の Config ルールの定義には、修復アクションの項目がありません。コンフォーマンスパックなら、ルールと修復アクションを一緒に配布できます。
試 「評価の結果を、監査の担当者が全アカウントで確認」→ Config アグリゲータです。
注 例外を登録できるのは、非準拠と評価されたリソースだけです。先に手動の修復に設定し、例外を登録してから、自動の修復に変えます。'''),
 code=dict(title='|禁止のソフトウェア|のルールと、修復アクションを定義する', sec='AWS CloudFormation ・ AWS Config', cap='サポートが終了した MySQL を検出し、削除のランブックを関連付けるテンプレート', lang='yaml', src='''NoOldMySql:
  Type: AWS::Config::ConfigRule
  Properties:
    InputParameters:
      applicationNames: "mysql-community-server:5.7.44"
    Scope:
      ComplianceResourceTypes: [ AWS::SSM::ManagedInstanceInventory ]
    Source:
      Owner: AWS
      SourceIdentifier: EC2_MANAGEDINSTANCE_APPLICATIONS_BLACKLISTED
RemoveOldMySql:
  Type: AWS::Config::RemediationConfiguration
  Properties:
    ConfigRuleName: !Ref NoOldMySql
    TargetType: SSM_DOCUMENT
    TargetId: Remove-OldMySql
    Automatic: false
    Parameters:
      InstanceId: { ResourceValue: { Value: RESOURCE_ID } }
      AutomationAssumeRole:
        StaticValue: { Values: [ !GetAtt FixRole.Arn ] }''', marks=[(5, '5.7.44', 'このバージョンまでを禁止します。新しいバージョンは、違反になりません。'), (7, 'ManagedInstanceInventory', 'インベントリの変更が記録されると、ルールが評価します。'), (17, 'false', '本番用の設定です。担当者が修復を開始します。検証環境では true です。')], d='''し RESOURCE_ID は、違反したリソースの ID に置き換わります。このルールでは、マネージドノードの ID です。
し 修復の対象に指定できるのは、Systems Manager Automation のランブックだけです。ここでは、自作の Remove-OldMySql を指定しています。
ほ AWS が用意した修復用のランブック（AWSConfigRemediation- で始まる名前）もあります。目的に合うものがあれば、自作しません。
注 修復は、AutomationAssumeRole のロールの権限で実行されます。担当者には、パッケージを削除する権限を渡しません。'''),
 table=dict(title='|準拠状況|を評価する機能と、修復の方法を選ぶ', cols=['確認する内容', '評価する機能', '修復の方法'], rows=[('禁止・必須のソフトウェア', 'Config のマネージドルール', 'Automation ランブック'), ('パッチの適用', 'Patch Manager のスキャン', 'パッチポリシー'), ('サーバーの設定', 'State Manager の関連付け', '次の実行で再び適用'), ('社内の独自の基準', 'カスタムコンプライアンス', 'Run Command'), ('ライセンスの使用数', 'AWS License Manager', '上限を超える起動を拒否')], hi=0, d='''し カスタムコンプライアンスは、自作のスクリプトの結果を、PutComplianceItems API で登録します。
ほ Systems Manager Compliance は、準拠状況を表示する機能です。非準拠のノードは、Run Command や State Manager で修復します。
試 「購入したライセンスの数を超える EC2 の起動を防ぐ」→ License Manager で、上限の適用を有効にします。'''),
 quiz=[('すべての EC2 について、指定のセキュリティエージェントがインストールされているかを継続して評価する。ない場合は、自動でインストールしたい。開発の負担が最も少ない方法はどれか。', [('インベントリを AWS Config で記録し、必須アプリケーションのマネージドルールと、Automation による修復を設定する', '評価と修復を、用意された機能の設定で実現できます。'), ('エージェントを組み込んだ AMI を作成し、起動テンプレートを更新する', '起動済みの EC2 と、後からエージェントを削除した EC2 は検出できません。'), ('パッチポリシーのパッチベースラインで、エージェントのパッケージを承認する', 'インストール済みのソフトウェアを更新する機能です。ないソフトウェアは追加しません。'), ('GuardDuty Runtime Monitoring で、エージェントの自動設定を有効にする', '管理するのは、GuardDuty のセキュリティエージェントだけです。')], 'ソフトウェアの有無は、インベントリと Config のマネージドルールで評価します。'), ('Config ルール ec2-managedinstance-applications-required を作成したが、評価されるリソースが 1 つもない。AWS Config は、EC2 インスタンスの変更を記録している。原因はどれか。', [('インベントリの収集と、AWS::SSM::ManagedInstanceInventory の記録を有効にしていない', 'このルールは、AWS Config に記録したインベントリを評価します。'), ('Config アグリゲータを作成していない', '複数のアカウントの結果を集約する機能です。1 つのアカウントの評価には不要です。'), ('ルールを、コンフォーマンスパックに含めていない', 'ルールをまとめて配布する機能です。ルールは、単独でも評価されます。'), ('ルールに、修復アクションを関連付けていない', '修復アクションは、評価の後に実行されます。なくても評価されます。')], 'このルールの前提は、インベントリの収集と、AWS Config での記録です。')]),

dict(skill='2.3.K1',
 t='|Automation ランブック|で、86 本の手順書を自動化する',
 wrong='手順書を読み、手作業で実行する',
 right='ランブックで手順と権限を定義する',
 need='だれが実行しても同じ手順で進め、本番の作業は、承認の後に開始したい',
 cmp='''
 u=users:運用の担当者 | r+=ssm:Automation ランブック | s+=ebs:スナップショット
 . | . | v=ebs:本番のボリューム
 - u>v bad 強い権限で変更
 + u>r 開始だけ; r>s 作成; r>v 拡張''',
 prob='ボリュームの拡張に失敗したが、直前のスナップショットがなく、2 時間前のデータに戻した。手順の抜けは年 14 件ある',
 key='「手順書の自動化」「承認」「複数のアカウントで実行」→ Systems Manager Automation のランブック',
 kw=('毎日、決めた時刻に、1 つの AWS の API を呼び出したい', 'Amazon EventBridge Scheduler', '分岐や承認がなければ、ランブックは不要'),
 d='''場 禁止のソフトウェアの修復では、初めてランブックを使いました。ほかの作業は、86 本の手順書を読みながら、手作業で進めています。
場 最も多いのは、EBS ボリュームを拡張する作業です。1 回 45 分かかり、先月はスナップショットの作成が抜けました。
し ランブックは、手順を YAML か JSON で定義した SSM ドキュメントです。スキーマのバージョンは 0.3 です。
し ランブックに実行用のロールを指定すると、担当者に渡すのは、ランブックの開始とそのロールの iam:PassRole の権限だけです。作業は 6 分になりました。
ほ Run Command は、サーバーの中でコマンドを実行する機能です。AWS の API の呼び出し、承認、待機を、順番に並べた手順は定義できません。
試 「EC2 の再起動など、よくある作業を自動化」→ AWS-RestartEC2Instance など、AWS が用意したランブックを使います。''',
 fig=dict(title='|承認の後|、ランブックが別アカウントのボリュームを拡張する', g='''
 . | a=users:承認者 | .
 u=users:運用の担当者 | p=ssm:Systems Manager Automation／親のランブック | n=sns:Amazon SNS／承認の依頼
 . | c=ssm:Systems Manager Automation／子のランブック | s=ebs:EBS スナップショット／拡張の前の状態
 . | e=ec2:Amazon EC2／ファイルシステム | v=ebs:Amazon EBS／本番のボリューム
 [acct 運用アカウント] p n [acct 対象のアカウント] c s v e
 u>p 1; p>n 2; n>a; a>p 3; p>c 4; c>s 5; c>v 6; c>e''', steps=['担当者が、運用アカウントの親のランブックを開始します。担当者に、EC2 を変更する権限はありません。', '親のランブックが aws:approve のステップで一時停止し、SNS で承認者に通知します。', '承認者が、変更の内容を確認して承認すると、ランブックが再開します。', '親のランブックが、対象のアカウントの実行用のロールで、子のランブックを開始します。', '子のランブックが、EBS スナップショットを作成し、完了するまで待ちます。', 'ボリュームの容量を増やし、Run Command で EC2 のファイルシステムも拡張します。'], d='''し 対象のアカウントで使うロールの既定の名前は、AWS-SystemsManager-AutomationExecutionRole です。全アカウントに作成しておきます。
し 承認を待つ時間は、既定で 7 日、最長で 30 日です。時間を過ぎると、ランブックはタイムアウトで停止します。
ほ Systems Manager の Change Manager は、変更の申請と承認を管理する機能ですが、新規の受付は終了しています。
試 「自作のランブックを、ほかのアカウントで実行できない」→ ランブックを対象のアカウントに共有し、実行用のロールがあることを確認します。
注 EBS ボリュームの変更は、同じボリュームで 24 時間に 4 回までです。容量は増やせますが、減らすことはできません。'''),
 code=dict(title='|スナップショットの完了|を待ってから、ボリュームを拡張する', sec='YAML ・ Automation ランブック', cap='子のランブックのうち、スナップショットの作成とボリュームの拡張を行う部分', lang='yaml', src='''schemaVersion: "0.3"
assumeRole: "{{ RoleArn }}"
parameters: { RoleArn: {type: String}, VolumeId: {type: String},
  SizeGiB: {type: Integer} }
mainSteps:
  - name: snapshot
    action: aws:executeAwsApi
    inputs: { Service: ec2, Api: CreateSnapshot,
      VolumeId: "{{ VolumeId }}" }
    outputs: [ { Name: Id, Selector: $.SnapshotId, Type: String } ]
  - name: waitSnapshot
    action: aws:waitForAwsResourceProperty
    onFailure: Abort
    inputs: { Service: ec2, Api: DescribeSnapshots,
      SnapshotIds: ["{{ snapshot.Id }}"],
      PropertySelector: "$.Snapshots[0].State",
      DesiredValues: [ completed ] }
  - name: grow
    action: aws:executeAwsApi
    inputs: { Service: ec2, Api: ModifyVolume,
      VolumeId: "{{ VolumeId }}", Size: "{{ SizeGiB }}" }''', marks=[(2, 'assumeRole', '担当者の権限ではなく、実行用のロールの権限で実行します。'), (12, 'waitForAwsResourceProperty', 'スナップショットの状態が completed になるまで待ちます。'), (13, 'Abort', '作成に失敗したら停止し、ボリュームの拡張には進みません。')], d='''し aws:waitForAwsResourceProperty の待ち時間は、既定で 1 時間です。大きいボリュームでは、timeoutSeconds で延ばします。
し aws:executeAwsApi は、AWS の API を 1 つ呼び出すアクションです。ロールには、CreateSnapshot と ModifyVolume の権限が必要です。
ほ 条件による分岐は aws:branch、Python や PowerShell の処理は aws:executeScript で定義します。
注 スナップショットに入るのは、ボリュームに書き込み済みのデータです。DB では、書き込みを一時停止してから作成します。'''),
 table=dict(title='作業を自動化するサービスを、|作業の内容|で選ぶ', cols=['サービス', '向く作業', '例'], rows=[('Systems Manager Automation', '運用の手順・承認・複数のアカウント', 'ボリュームの拡張・AMI の更新'), ('Run Command', 'サーバーの中のコマンド', 'ログの取得・プロセスの再起動'), ('AWS Step Functions', '複数のサービスの連携・大量の並列処理', 'スナップショットの一括削除'), ('EventBridge Scheduler', '決めた時刻の API の呼び出し', '夜間の EC2 の停止'), ('AWS Lambda', '独自の条件の判定', 'タグの値の検証')], hi=0, d='''し ランブックは、手動の開始のほか、EventBridge のルール・State Manager・Maintenance Windows・Config の修復からも開始できます。
ほ CloudFormation は、リソースの状態を定義するサービスです。承認や待機を含む作業の手順は、ランブックで定義します。
試 「多数の EC2 に、数台ずつランブックを実行し、失敗が増えたら停止」→ レート制御で、同時実行数とエラーのしきい値を指定します。'''),
 quiz=[('運用の手順を自動化する。AWS の API の呼び出し、サーバーの中のコマンド、本番だけの承認があり、20 のアカウントで実行する。担当者には、EC2 を変更する権限を渡さない。開発の負担が最も少ない方法はどれか。', [('Systems Manager Automation のランブックに、aws:approve のステップと実行用のロールを定義する', '承認・コマンドの実行・複数のアカウントでの実行が、用意されています。'), ('Step Functions で、コールバックのタスクで承認を待つワークフローを作成する', '実現できますが、承認の通知と応答、サーバーの中のコマンドの実行を開発します。'), ('Run Command で、20 のアカウントのサーバーにスクリプトを実行する', '実行できるのは、サーバーの中のコマンドです。承認の機能もありません。'), ('CloudFormation StackSets で、変更後の設定を 20 のアカウントに配布する', 'リソースの定義を配布する機能です。サーバーの中のコマンドは実行できません。')], '承認と複数のアカウントでの実行が必要な運用の手順は、Automation のランブックにします。'), ('担当者は、ランブックを開始する権限だけを持つ。ランブックを開始すると、EC2 の API の手順が AccessDenied で失敗する。担当者に EC2 の権限を渡さずに直すには、どうするか。', [('ランブックの assumeRole に、必要な権限を持つロールを指定する', '指定しないと、開始した担当者の権限で API を呼び出します。'), ('対象の EC2 のインスタンスプロファイルに、EC2 を変更する権限を追加する', 'サーバーの中の処理で使う権限です。API の手順では使われません。'), ('aws:approve のステップを追加し、管理者に承認させる', '承認の後も、担当者の権限で実行されるので、同じ手順で失敗します。'), ('失敗する手順の onFailure を、Continue に変更する', '次の手順に進むだけです。EC2 の変更は行われません。')], 'ランブックの権限は、担当者ではなく、assumeRole のロールに付けます。')]),

dict(skill='2.3.2',
 t='|Step Functions の分散マップ|で、大量の削除を並列に実行する',
 wrong='1 つの Lambda 関数ですべて削除する',
 right='分散マップで分割し、並列に削除する',
 need='65 のアカウントにある 48 万個のスナップショットを、一部が失敗しても止めずに削除したい',
 cmp='''
 s=s3:対象の一覧 | f-=lambda:削除の関数 & m+=sfn:分散マップ | b=ebs:EBS スナップショット
 . | l+=lambda:100 個を削除する関数 | .
 - s>f; f>b bad タイムアウト
 + s>m; m>l 並列; l>b 削除''',
 prob='古いスナップショットを削除する Lambda 関数が、毎回タイムアウトで止まり、最初からやり直すため、4 か月で 1 割しか進まなかった',
 key='「大量の項目を並列に処理し、一部が失敗しても続ける」→ Step Functions の分散マップと、小さな Lambda 関数',
 kw=('Lambda 関数のコードのまま、長い処理を途中から再開したい', 'Lambda durable functions', '完了したステップの結果を、チェックポイントに保存'),
 d='''場 ランブックは、ボリュームを変更する前に、必ずスナップショットを作成します。削除の手順がなかったため、48 万個に増えました。
場 削除用の Lambda 関数は、1 個ずつ順番に処理するので、時間が足りません。タイムアウトの後は、また一覧の先頭から調べ直していました。
し 分散マップは、S3 にある一覧の項目を分割し、それぞれを子ワークフローとして実行します。同時に実行できるのは、最大 10,000 です。
し 子ワークフローの実行履歴は、親とは別に記録されます。1 つの実行の上限である 25,000 イベントに、達しにくくなります。
ほ Lambda のタイムアウトは、最長 30 分です。延長しても、1 個ずつ処理する関数の 1 回の実行では、48 万個を削除できません。
試 「今後作成するスナップショットを、世代数や日数で自動削除」→ Amazon Data Lifecycle Manager です。ほかの方法で作成したものは管理できません。''',
 fig=dict(title='48 万個のスナップショットを、|分散マップ|で並列に削除する', g='''
 t=eventbridge:EventBridge Scheduler／毎週日曜 | w=sfn:AWS Step Functions／削除のワークフロー | m=sfn:分散マップ／同時に 200 | f=lambda:AWS Lambda／100 個を削除 | b=ebs:EBS スナップショット／古い分
 . | l=lambda:AWS Lambda／対象の一覧を作成 | s=s3:Amazon S3／48 万行の一覧 | . | r=ebs:ごみ箱／7 日間保持
 [acct 運用アカウント] t w m f l s [acct 65 のアカウント] b r
 t>w 1; w>l 2; l>s; w>m; s>m 3; m>f 4; f>b 5; b>r 6''', steps=['EventBridge Scheduler が、毎週日曜に、削除のワークフローを開始します。', 'Lambda 関数が、各アカウントの古いスナップショットを調べ、一覧を S3 に保存します。', '分散マップが S3 の一覧を読み取り、100 個ずつに分割します。', '100 個ごとに子ワークフローを開始し、Lambda 関数を呼び出します。同時実行は 200 です。', '関数が、各アカウントの削除用のロールを引き受け、スナップショットを削除します。', '削除したスナップショットは、ごみ箱に 7 日間残ります。誤って削除しても復元できます。'], d='''し 一部の子ワークフローが失敗したときは、親の標準ワークフローをリドライブすると、失敗した分だけを再実行します。期限は 14 日以内です。
し ごみ箱の保持ルールは、リージョンごとに作成します。スナップショットの保持期間は、1〜365 日で指定します。
ほ 1 組の処理に 30 分以上かかる場合は、Lambda 関数の代わりに、Amazon ECS のタスクや AWS Batch のジョブを実行します。
試 「同時実行数を増やしたら、API のスロットリングが増えた」→ MaxConcurrency を下げ、再試行の間隔を広げます。
注 登録済みの AMI が使うスナップショットは、削除できません。先に AMI の登録を解除します。'''),
 code=dict(title='|分散マップ|で、S3 の一覧を 100 個ずつ並列に処理する', sec='ASL ・ AWS Step Functions', cap='CSV の一覧を読み取り、Lambda 関数を並列に呼び出す Map ステートの定義', lang='json', src='''"CleanUp": {
  "Type": "Map",
  "ItemReader": {
    "Resource": "arn:aws:states:::s3:getObject",
    "ReaderConfig": { "InputType": "CSV",
      "CSVHeaderLocation": "FIRST_ROW" },
    "Parameters": { "Bucket": "minato-ops", "Key": "old.csv" } },
  "ItemBatcher": { "MaxItemsPerBatch": 100 },
  "MaxConcurrency": 200,
  "ToleratedFailurePercentage": 5,
  "ItemProcessor": {
    "ProcessorConfig": { "Mode": "DISTRIBUTED",
      "ExecutionType": "STANDARD" },
    "StartAt": "Delete",
    "States": { "Delete": { "Type": "Task", "End": true,
      "Resource": "arn:aws:states:::lambda:invoke",
      "Parameters": { "FunctionName": "delete-snapshots",
        "Payload.$": "$" },
      "Retry": [ { "ErrorEquals": ["States.TaskFailed"],
        "BackoffRate": 2, "JitterStrategy": "FULL" } ] } } },
  "End": true }''', marks=[(9, '200', '同時に実行する子ワークフローの数です。EC2 の API の制限に合わせます。'), (10, '5', '失敗した項目が 5% を超えると、処理の全体を停止します。'), (12, 'DISTRIBUTED', '分散モードの指定です。INLINE では、同時に約 40 までです。')], d='''し ItemBatcher で 100 個を 1 組にすると、子ワークフローと Lambda 関数の呼び出しは、48 万回から 4,800 回に減ります。
し Retry の BackoffRate は、再試行のたびに待ち時間を何倍にするかの値です。JitterStrategy を FULL にすると、待ち時間がランダムになります。
ほ 子ワークフローの ExecutionType は、STANDARD か EXPRESS です。5 分以内に終わる処理では、EXPRESS も選べます。
注 再試行で同じ項目をもう一度処理しても、結果が変わらないようにします。削除済みのスナップショットのエラーは、成功として扱います。'''),
 table=dict(title='長い処理の実行方法を、|実行時間と処理の量|で選ぶ', cols=['実行方法', '上限', '向く処理'], rows=[('Lambda 関数', '1 回 30 分', '短い処理'), ('Lambda durable functions', '最長 366 日', '1 つのコードで書く長い処理'), ('Step Functions の標準ワークフロー', '最長 1 年', '複数のサービスの連携'), ('Step Functions の分散マップ', '同時に 10,000 の実行', 'S3 の一覧などの大量の項目'), ('AWS Batch', 'ジョブごとに指定', '計算の量が多いコンテナ')], hi=3, d='''し durable functions は、完了したステップの結果をチェックポイントに保存し、再開したときに、同じステップを再実行しません。
ほ 関数の中の複数の処理には durable functions、多くの AWS サービスの連携には Step Functions が向きます。両方を組み合わせることもできます。
試 「5 分以内に終わる処理を、大量に、低いコストで実行」→ Step Functions の Express ワークフローです。
注 Lambda のタイムアウトの上限は、2026 年 11 月に 15 分から 30 分になりました。古い教材の値に注意します。'''),
 quiz=[('S3 の一覧にある 50 万のリソースのタグを、週 1 回修正する。1 件に 1 秒かかる。失敗した件数を 1 か所で確認し、失敗した分だけを再実行したい。サーバーは管理しない。開発の負担が最も少ない方法はどれか。', [('Step Functions の分散マップで一覧を分割し、Lambda 関数を並列に呼び出す', '全体の進捗と失敗の件数を表示し、失敗した分だけを再実行できます。'), ('Step Functions のインラインモードの Map で、一覧の項目を処理する', '同時の処理は約 40 までです。50 万件では、実行履歴の上限にも達します。'), ('一覧の項目を SQS に送信し、Lambda 関数がキューから読み取る', '処理は可能ですが、全体の完了と失敗の件数を集計する処理を開発します。'), ('Lambda 関数のタイムアウトを上限まで延ばし、一覧を順番に処理する', '合計で 50 万秒かかるので、30 分の上限を超えます。')], 'S3 の一覧にある大量の項目は、Step Functions の分散マップで並列に処理します。'), ('EventBridge のルールが、Lambda 関数を非同期で呼び出す。関数は EC2 を 1 台起動する。まれに、1 つのイベントで EC2 が 2 台起動する。どう直すか。', [('イベントの ID を、RunInstances の ClientToken に指定する', '同じイベントで 2 回呼び出されても、起動する EC2 は 1 台だけです。'), ('関数の予約された同時実行を 1 に設定する', '同時の実行は防げますが、同じイベントを続けて 2 回処理することは防げません。'), ('関数の非同期呼び出しに、デッドレターキューを設定する', '失敗したイベントを保存する設定です。重複した処理は防げません。'), ('関数のメモリを増やし、処理の時間を短くする', '処理は速くなりますが、イベントが 2 回届くことは防げません。')], '自動化の処理は、同じイベントが 2 回届いても結果が変わらないように、べき等にします。')]),

dict(skill='2.3.K2',
 t='|SDK の再試行とページネーション|で、API の制限に備える',
 wrong='制限を考えずに API を呼び出す',
 right='再試行し、呼び出しの回数を減らす',
 need='多くのアカウントの API を呼び出す自動化を、本番のアプリに影響を与えずに完了させたい',
 cmp='''
 t-=ci-code:自作のツール & k+=lambda:SDK で再試行 | a=ec2:EC2 の API | g=asg:本番のグループ
 . | e+=eventbridge:状態の変化のイベント | .
 - t>a bad 同時に 500; g>a x 起動に失敗
 + k>a 間隔を調整; g>a 起動; a>e; e>k''',
 prob='使われていない EC2 を探す自作のツールが、EC2 の API の制限に達し、本番の Auto Scaling が EC2 の起動に 25 分間失敗した',
 key='「ThrottlingException」「RequestLimitExceeded」→ 指数バックオフとジッターで再試行し、API の呼び出しを減らす',
 kw=('一覧の API が 1,000 件しか返さず、エラーも出ない', 'SDK のページネーター', 'NextToken がある間、続きのページを取得する'),
 d='''場 48 万個のスナップショットの削除は、52 分で終わるようになりました。続けて、使われていない EC2 を探すツールも自作します。
場 ツールを実行した日、本番の Auto Scaling が EC2 を起動できなくなりました。API の制限は、アカウントとリージョンごとに共有されるためです。
し AWS SDK の再試行の既定は standard モードです。最初の 1 回を含めて 3 回まで、間隔を広げながら呼び出します（DynamoDB は 4 回）。
し adaptive モードは、スロットリングの応答に合わせて、クライアントから送る速さも下げます。
ほ API の制限の引き上げは、AWS に申請できます。先に、不要な呼び出しを減らします。
試 「API の呼び出しが AccessDenied で失敗する」→ 再試行しても成功しません。IAM ポリシーを修正します。''',
 fig=dict(title='|EventBridge のイベント|を使い、API の呼び出しを減らす', g='''
 r=eventbridge:EventBridge ルール／EC2 の状態の変化 | b=eventbridge:EventBridge イベントバス／運用のイベントバス | q=sqs:Amazon SQS／処理を待つイベント
 e=ec2:Amazon EC2／本番のインスタンス | . | l=lambda:AWS Lambda／SDK で API を呼び出し
 g=asg:Auto Scaling グループ／API の制限を共有 | . | c=config:Config アグリゲータ／EC2 の一覧
 [acct 本番アカウント] r e g [acct 運用アカウント] b q l [acct 監査アカウント] c
 e>r 1; r>b 2; b>q; q>l 3; l>e 4; g>e; l>c 5''', steps=['EC2 の状態が変わると、EventBridge のルールがイベントを受け取ります。', 'ルールが、イベントを運用アカウントのイベントバスに転送し、SQS のキューに保存します。', 'Lambda 関数が、最大同時実行数の範囲で、キューからイベントを読み取ります。', '関数が、本番アカウントのロールを引き受けて API を呼び出します。制限のエラーは再試行します。', '全アカウントの EC2 の一覧は、EC2 の API ではなく、Config アグリゲータで検索します。'], d='''し AssumeRole で受け取る一時認証情報は、既定で 1 時間有効です。長い処理では、期限が切れる前に取得し直します。
し SQS のイベントソースマッピングでは、最大同時実行数を 2 以上で指定できます。関数が同時に API を呼び出す数を抑えます。
ほ 予約された同時実行でも関数の数を制限できますが、SQS のメッセージの処理が遅れ、デッドレターキューに移動することがあります。
試 「EC2 の API のスロットリングを監視」→ CloudWatch の AWS/EC2/API 名前空間の RequestLimitExceeded です。先に有効化が必要です。
注 作成した直後のリソースは、結果整合性により、見つからないことがあります。すぐに失敗とせず、間隔を空けて確認します。'''),
 code=dict(title='boto3 の|再試行・ページネーター・ウェイター|を使う', sec='Python ・ boto3', cap='停止中の EC2 を最後のページまで検索し、AMI の作成の完了を待つコード', lang='python', src='''import boto3
from botocore.config import Config

cfg = Config(retries={"mode": "adaptive", "total_max_attempts": 8})
ec2 = boto3.client("ec2", config=cfg)

pages = ec2.get_paginator("describe_instances").paginate(
    Filters=[{"Name": "instance-state-name", "Values": ["stopped"]}],
    PaginationConfig={"PageSize": 100})

for page in pages:
    for res in page["Reservations"]:
        for i in res["Instances"]:
            iid = i["InstanceId"]
            ami = ec2.create_image(
                InstanceId=iid, Name=f"keep-{iid}")["ImageId"]
            ec2.get_waiter("image_available").wait(
                ImageIds=[ami],
                WaiterConfig={"Delay": 30, "MaxAttempts": 60})
            print(iid, ami)''', marks=[(4, 'adaptive', '制限のエラーに合わせて、送る速さも下げます。既定は standard です。'), (7, 'get_paginator', 'NextToken を使い、最後のページまで順に取得します。'), (17, 'get_waiter', 'AMI が使えるようになるまで、30 秒ごとに最大 60 回確認します。')], d='''し total_max_attempts は、最初の 1 回を含む回数です。8 では、最大 7 回の再試行をします。
し EC2 の DescribeInstances は、ページに分けて呼び出すことが推奨です。分けないと、スロットリングやタイムアウトが起きやすくなります。
ほ Lambda 関数の中でウェイターを使うと、待つ間も料金がかかります。Step Functions の Wait や、完了のイベントを使います。
注 ウェイターは、最大の回数を超えると例外を返します。AMI の作成に失敗した場合の処理も書きます。'''),
 table=dict(title='|API の呼び出しの失敗|を、原因ごとに直す', cols=['現象', '原因', '直し方'], rows=[('RequestLimitExceeded', '呼び出しの回数が多い', '間隔を広げて再試行・回数を減らす'), ('AccessDenied', 'IAM の権限がない', 'ポリシーを修正（再試行は無効）'), ('一覧の件数が足りない', '続きのページを取得していない', 'ページネーターを使う'), ('作成の直後の NotFound', '結果整合性', 'ウェイターで待つ'), ('VcpuLimitExceeded', 'vCPU の数がクォータに達した', 'Service Quotas で引き上げを申請')], hi=0, d='''し ジッターは、再試行の待ち時間をランダムにずらす方法です。多数のツールが、同じ時刻に再試行することを防ぎます。
ほ API の制限は呼び出しの速さ、サービスクォータはリソースの数などの上限です。エラーの名前で区別します。
試 「自動化の処理を、本番とは別のアカウントに分ける」→ API の制限はアカウントとリージョンごとなので、本番のアプリに影響しません。'''),
 quiz=[('30 個のツールが、EC2 の状態を 10 秒ごとに DescribeInstances で確認している。RequestLimitExceeded が増え、ほかの自動化も失敗するようになった。状態の変化にはすぐ対応したい。根本的に直すには、どうするか。', [('EventBridge で EC2 の状態の変化のイベントを受け取り、変化したときだけツールを実行する', '定期的な確認の呼び出しがなくなり、変化にもすぐ対応できます。'), ('各ツールの SDK の再試行を、adaptive モードに変更する', 'エラーは減りますが、30 個のツールが 10 秒ごとに確認する呼び出しは残ります。'), ('Config ルールの定期評価で、EC2 の状態を確認する', '定期評価の間隔は、最短で 1 時間です。変化にすぐ対応できません。'), ('ツールごとに IAM ロールを分け、API を呼び出す', 'API の制限は、アカウントとリージョンごとです。ロールを分けても増えません。')], '定期的な API の呼び出しは、EventBridge のイベントに置き換えます。'), ('MaxResults に 1,000 を指定した DescribeInstances を 1 回呼び出し、サーバーの一覧を作成した。EC2 は 2,400 台あるが、一覧には 1,000 台しかない。エラーは出ていない。原因はどれか。', [('応答の NextToken を使って、続きのページを取得していない', '1 回の応答は最大 1,000 件です。ページネーターを使うと、最後まで取得できます。'), ('API の制限に達し、SDK の再試行の回数を使い切った', '再試行しても成功しない場合は、RequestLimitExceeded のエラーになります。'), ('結果整合性により、残りの EC2 がまだ返されていない', '作成した直後のリソースで起きる現象です。1,400 台が欠け続けることはありません。'), ('IAM ポリシーのタグの条件で、一部の EC2 だけが許可されている', 'DescribeInstances は、EC2 ごとに許可を分けられません。')], '一覧の API は、NextToken がなくなるまで呼び出します。')])]
SERVICES = [('ssm', 'AWS Systems Manager', 'サーバーの一覧・パッチ・設定・運用の作業を自動にする'),
 ('config', 'AWS Config', 'ソフトウェアの変更を記録し、ルールで評価する'),
 ('lambda', 'AWS Lambda', '一覧の作成と、100 個ずつの削除を行う'),
 ('sfn', 'AWS Step Functions', '分散マップで、大量の項目を並列に処理する'),
 ('eventbridge', 'Amazon EventBridge', 'EC2 の状態の変化と時刻で、処理を開始する'),
 ('sdk', 'AWS SDK', '再試行とページネーションで、API を呼び出す'),
 ('athena', 'Amazon Athena', 'S3 に集約したインベントリを、SQL で検索する'),
 ('ebs', 'Amazon EBS', '作業の前の状態を、スナップショットで保存する')]
SOURCES = ['https://docs.aws.amazon.com/systems-manager/latest/userguide/managed-instances-default-host-management.html|Systems Manager：デフォルトのホスト管理設定',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-inventory.html|Systems Manager：Inventory',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-policies.html|Patch Manager：パッチポリシー',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-state.html|Systems Manager：State Manager',
 'https://docs.aws.amazon.com/config/latest/developerguide/ec2-managedinstance-applications-blacklisted.html|AWS Config：禁止ソフトウェアのルール',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/running-automations-multiple-accounts-regions.html|Automation：複数のアカウントでの実行',
 'https://docs.aws.amazon.com/step-functions/latest/dg/state-map-distributed.html|Step Functions：分散マップ',
 'https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html|AWS SDK：再試行の動作',
 'https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-throttling.html|Amazon EC2：API のスロットリング']
