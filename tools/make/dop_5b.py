# -*- coding: utf-8 -*-
"""DOP-C02 分野5 その2（タスク 5.2：イベントに応じた設定の変更）の原稿。"""
META = dict(gl_per=10,
 id='dop-5b',
 task='5.2',
 title='設定変更での対応',
 part_title='分野5 その2',
 task_ja='イベントに応じて、設定の変更を行う',
 hero=('変更は小さく広げ、', '元に戻せる形で'),
 hero_sub='AWS Systems Manager・Amazon EC2 Auto Scaling・AWS Config・AWS CloudFormation・AWS RAM・AWS CloudTrail・Amazon EventBridge Scheduler',
 intro='イベントは、失われずに届くようになりました。次は、イベントに応じた設定の変更です。昨年の障害 41 件のうち、18 件は変更が原因でした。この障害を、7 つのケースで減らします。',
 how_title='設定の変更は、|段階的な適用 → 記録 → 修復|の順に設計する',
 how=[('1. 段階的な適用', 'blue', 'ssm:Run Command|5% ずつ適用 -> cloudwatch:CloudWatch アラーム|異常なら停止', ['一度に適用する割合と、停止の条件を決めます。', 'AMI の変更は、インスタンスを順に入れ替えます。', 'アラームが発生したら、自動で戻します。']), ('2. 記録', 'purple', 'config:AWS Config|変更の前と後 -> cloudtrail:AWS CloudTrail|変更した人', ['変更の前と後の設定を、AWS Config で比較します。', '関係するリソースも、一緒に調べます。', '共通の IP アドレスは、1 つの一覧で管理します。']), ('3. 修復', 'green', 'asg:Auto Scaling グループ|異常なら入れ替え -> eventbridge:EventBridge Scheduler|期限に削除', ['違反が再発したら、変更元のテンプレートを直します。', '応答しないインスタンスは、自動で入れ替えます。', '一時的な変更は、期限の時刻に戻します。'])],
 goal='変更が原因の障害を、年 18 件から 2 件に減らした構成',
 back='7 つの間違いを直した構成',
 closing=('変更を段階的に適用し、', '戻す方法を先に決める'),
 rules=[('設定の変更は、段階的に適用する', '同時に実行する割合と、停止の条件を指定する'), ('違反が再発したら、変更元を直す', '自動修復は、手作業の変更への備えに残す'), ('一時的な変更は、期限に自動で戻す', '変更と同時に、削除のスケジュールを作成する')],
 next='次は「分野5 その3・失敗の原因を調べる」（タスク 5.3）',
 terms={'同時実行数': 'レート制御で、コマンドを同時に実行するインスタンスの数か割合', 'レート制御': 'Systems Manager で、同時に実行する台数と、許容する失敗の数を指定する設定', 'チェックポイント': 'インスタンスの更新で、入れ替えを一時停止して確認する割合', 'ベイク時間': 'すべてのインスタンスを入れ替えた後、完了にする前にアラームを監視する時間', 'ウォームアップ': '新しいインスタンスが正常になってから、次の入れ替えに進むまで待つ時間', 'リソースタイムライン': 'AWS Config で、1 つのリソースの設定の変更を、時刻の順に表示する画面', '高度なクエリ': 'AWS Config に記録した現在の設定を、SQL の SELECT 文で検索する機能', 'プレフィックスリスト': 'CIDR をまとめた一覧。セキュリティグループやルートテーブルから参照する', 'カスタマーマネージドプレフィックスリスト': '利用者が CIDR を登録して管理し、ほかのアカウントに共有できるプレフィックスリスト', '最大エントリ数': 'プレフィックスリストに登録できる CIDR の数の上限。作成するときに指定する', 'エントリ': 'プレフィックスリストに登録した 1 つの CIDR', 'ドリフト': 'テンプレートに書いた設定と、実際の設定の違い', 'ドリフト検出': 'テンプレートと実際の設定の違いを調べる、CloudFormation の機能', 'ドリフト対応の変更セット': '実際の設定とも比較し、ドリフトをテンプレートの値に戻せる変更セット', 'CloudFormation Guard': 'テンプレートを、コードで書いたルールと照合するオープンソースのツール（cfn-guard）', 'CloudFormation Hooks': 'リソースの作成や変更の前に設定を検査し、違反する操作を拒否する機能', '猶予期間': 'インスタンスの起動後、ヘルスチェックの失敗を入れ替えの判定に使わない時間', 'ライフサイクルフック': 'インスタンスの起動や終了を途中で待機させ、決めた処理を実行する仕組み', '失敗時の送信先': '非同期の呼び出しに失敗したイベントを、SNS や SQS などに送る Lambda の設定', 'ステータスチェック': 'EC2 が、ホスト・OS・EBS の状態を自動で確認する機能', 'セキュリティグループ': 'リソースごとに、許可する通信だけを定義するファイアウォール'},
 d_how='''章 タスク 5.2 で問われるのは、設定の変更の適用、イベントに応じたインフラストラクチャの変更、望ましくない状態の修復の 3 つです。
章 共通する考え方は「影響の範囲を小さくする」「変更の前と後を残す」「元に戻す方法を先に決める」です。
読 左の列から順に設計します。変更を記録していないと、右の列の修復で、どの状態に戻すかを決められません。''',
 d_task='''章 Systems Manager と EC2 Auto Scaling で、多数のインスタンスに変更を段階的に適用します。
章 AWS Config で、設定の変更の履歴と、関係するリソースを調べます。
章 イベントを受けて設定を変更し、望ましくない状態を自動で修復します。
読 ケース 1・2 が変更の適用、ケース 3 が記録、ケース 4 が社外の変更への対応、ケース 5〜7 が修復です。''',
 goal_g='''
 u=users:運用の担当者 | r=ssm:Run Command／5% ずつ適用#1 | e=ec2:Amazon EC2／本番のサーバー | w=cloudwatch:CloudWatch アラーム／停止とロールバック#1,2 | c=cfn:CloudFormation Hooks／違反を拒否#5
 . | m=ssm:Systems Manager Automation／期限付きの変更#7 | g=asg:Auto Scaling グループ／入れ替え#2,6 | k=config:AWS Config／履歴と自動修復#3,5 | b=s3:Amazon S3／店舗の画像
 . | h=eventbridge:EventBridge Scheduler／期限に削除#7 | . | s=sg:セキュリティグループ／84 個 | .
 p=server:決済会社のシステム | x=s3:Amazon S3／IP アドレスの一覧 | l=lambda:AWS Lambda／一覧を検証#4 | f=vpcsvc:プレフィックスリスト／許可する IP#4 | .
 [vendor 決済会社] p [acct 本番アカウント] r e w c m g k b h s [acct ネットワークアカウント] x l f
 u>r; r>e; e>w; g>e; c>b; k>b; u>m; m>h; h>s; k>s; p>x; x>l; l>f; f>s''',
 d_goal='''章 変更は段階的に適用し、異常があればアラームで止めます。変更の前と後は AWS Config に残り、一時的な変更は期限に戻ります。
章 停止の条件にない異常は、変更の後に見つかります。原因を調べる方法は、次のデッキで学びます。
読 上の 3 段が、本番アカウントです。1 段目が変更の適用、2 段目が入れ替えと修復、3 段目が期限の管理です。
読 下の段がネットワークアカウントです。決済会社の IP アドレスの変更が、プレフィックスリストを通して 84 個のセキュリティグループに反映されます。''',
 no=('環境', '分類', 'バージョン', 'スケジュール', 'コンソール', 'ドキュメント', 'カナリア', 'アカウント', 'イベント', '予測', 'タグ', '関連付け', 'ロール', 'エンドポイント'),
 names={'プレフィックスリスト': ('CIDR をまとめた一覧。セキュリティグループやルートテーブルから参照する', 'https://docs.aws.amazon.com/vpc/latest/userguide/managed-prefix-lists.html')})
CASES = [
dict(skill='5.2.1 5.2.K1',
 t='|Run Command|で、設定の変更を段階的に適用する',
 wrong='全台に同時に適用する',
 right='5% ずつ適用し、アラームで止める',
 need='数百台の EC2 の設定を変更し、異常があれば途中で止めたい',
 cmp='''
 u=users:運用の担当者 | r-=ssm:Run Command／同時に全台 & c+=ssm:Run Command／5% ずつ | e=ec2:Amazon EC2／本番の 640 台
 . | . | w+=cloudwatch:CloudWatch アラーム／受注の件数
 - u>r; r>e bad 640 台が停止
 + u>c; c>e 32 台ずつ; e>w; w>c 停止''',
 prob='時刻同期の設定を 640 台に同時に適用したところ、設定ファイルの誤字でサーバーが停止し、全店の受注が 47 分止まった',
 key='「多数の EC2 に適用し、失敗が増えたら止める」→ Run Command の同時実行数とエラーのしきい値、アラーム',
 kw=('複数のアカウントに、承認を含む手順を段階的に実行したい', 'Automation のレート制御', 'Run Command の対象は、1 つのアカウントとリージョン'),
 d='''場 昨年の障害 41 件のうち、18 件は変更が原因でした。その 1 つが、時刻同期の設定の変更です。
場 時刻がずれた 3 台を直すために、同じ設定を 640 台に適用しました。設定ファイルの誤字で、全店の受注が 47 分止まりました。
し `max-concurrency` は同時に実行する台数で、既定は 50 台です。`max-errors` は許容する失敗の数で、既定は 0 です。
し コマンドは最初に 1 台へ配信され、指定した台数まで段階的に増えます。割合は、対象の台数から計算されます。
ほ 同じ設定を定期的に適用し続けるなら、State Manager の関連付けを使います。
試 「コマンドは成功したが、アプリが停止した」→ 失敗の数では止まりません。CloudWatch アラームを指定します。''',
 fig=dict(title='設定を |1 台で確認|してから、本番の 640 台に 5% ずつ適用する', g='''
 . | c=ec2:Amazon EC2／最初の 1 台 | . | .
 u=users:運用の担当者 | r=ssm:Run Command／レート制御 | e=ec2:Amazon EC2／本番の 640 台 | l=logs:Amazon CloudWatch Logs／実行の結果
 . | . | w=cloudwatch:CloudWatch アラーム／受注の件数 | .
 [acct 本番アカウント] c r e l w
 u>r 1; r>c 2; r>e 3; e>l 4; e>w; w>r 5 dash''', steps=['担当者が、ドキュメントのバージョンと対象のタグを指定して、Run Command を実行します。', '最初は、canary タグを付けた 1 台だけに適用し、時刻の同期と受注を確認します。', '次に、本番の 640 台に 5% ずつ適用します。失敗が 2% を超えると、残りには送信しません。', 'SSM Agent が、設定の書式を検証してから適用し、結果を CloudWatch Logs に出力します。', '受注の件数のアラームが発生すると、Run Command が残りへの実行を止めます。'], d='''し ドキュメントには、配布、書式の検証、サービスの再起動、動作の確認を順に書きます。検証に失敗したら、設定を変更しません。
し 動作の確認で異常があれば、0 以外の終了コードを返します。失敗として数えられ、しきい値の判定に使われます。
ほ メンテナンスウィンドウは、Run Command や Automation を、決めた時間帯に実行する機能です。
試 「配信のタイムアウトが多いのに、実行が止まらない」→ 配信のタイムアウトは、`max-errors` に数えられません。
注 しきい値に達しても、実行中のコマンドは最後まで動きます。失敗の数を必ず守るには、`max-concurrency` を 1 にします。'''),
 code=dict(title='Run Command に、|同時に実行する割合と停止の条件|を指定する', sec='AWS CLI ・ Run Command', cap='1 台で確認した後、5% ずつ適用し、失敗が 2% を超えるかアラームが発生したら止めるコマンド', lang='bash', src='''# 1. canary タグの 1 台で確認する
aws ssm send-command \\
  --document-name minato-chrony --document-version 12 \\
  --targets "Key=tag:Ring,Values=canary"

# 2. 本番の 640 台に、5% ずつ適用する
CMD=$(aws ssm send-command \\
  --document-name minato-chrony --document-version 12 \\
  --targets "Key=tag:Env,Values=prod" \\
  --max-concurrency 5% \\
  --max-errors 2% \\
  --alarm-configuration \\
    'IgnorePollAlarmFailure=false,Alarms=[{Name=orders-down}]' \\
  --timeout-seconds 120 \\
  --query Command.CommandId --output text)

# 3. 失敗したインスタンスを表示する
aws ssm list-command-invocations --command-id "$CMD" \\
  --filters key=Status,value=Failed \\
  --query 'CommandInvocations[].[InstanceId,StatusDetails]' ''', marks=[(10, '5%', '同時に実行する割合です。640 台なら 32 台です。'), (11, '2%', '失敗がこの割合を超えると、残りには送信しません。'), (13, 'orders-down', 'コマンドが成功しても、受注が減れば止まります。')], d='''し `IgnorePollAlarmFailure=false` にすると、アラームの状態を取得できないときも、実行を止めます。指定できるアラームは 1 つです。
し `--timeout-seconds` は、配信のタイムアウトです。この時間までに始まらないインスタンスでは、実行しません。
ほ `--instance-ids` で指定できるのは 50 台までです。それより多いときは、`--targets` でタグを指定します。
注 バージョンの番号を固定します。実行の間にドキュメントが更新されても、同じ手順が適用されます。'''),
 table=dict(title='EC2 の設定を変更する機能を、|目的|で選ぶ', cols=['機能', '目的', '段階的に適用する設定'], rows=[('Run Command', '1 回だけ実行する', '同時実行数とエラーのしきい値'), ('State Manager', '同じ設定を定期的に適用する', 'スケジュールと、同じレート制御'), ('Automation', '複数の手順・複数のアカウント', 'アカウントごとの同時実行数'), ('Patch Manager', 'OS にパッチを適用する', '環境ごとの適用日とレート制御'), ('インスタンスの更新', '新しい AMI に入れ替える', '正常な割合とチェックポイント')], hi=0, d='''し State Manager の関連付けは、同時実行数の既定が 100% です。指定しないと、対象の全台に同時に適用されます。
し Automation では、`TargetLocations` に、アカウント・OU・リージョンと、それぞれの同時実行数を指定します。
ほ アプリの設定の値は、AWS AppConfig のデプロイ戦略で段階的に反映します。サーバーのファイルを書き換える必要がありません。
試 「新しく起動した EC2 にも、同じ設定を自動で適用する」→ State Manager の関連付けです。Run Command は、実行したときの対象だけです。'''),
 quiz=[('1 つのアカウントにある 800 台の EC2 に、スクリプトを 1 回実行する。同時に実行するのは 10% までとし、失敗が 5 台になったら、残りのインスタンスには送信しない。運用の負担が最も少ない方法はどれか。', [('Run Command で対象のタグを指定し、max-concurrency を 10%、max-errors を 4 にする', '許容する失敗が 4 台なので、5 台目の失敗で送信が止まります。'), ('Run Command で対象のタグを指定し、max-concurrency を 10%、max-errors を 5 にする', '許容する失敗が 5 台になります。送信が止まるのは、6 台目の失敗です。'), ('State Manager の関連付けを、既定のレート制御のまま作成する', '同時実行数の既定は 100% です。800 台に同時に適用されます。'), ('AWS CodeDeploy で、デプロイ設定の OneAtATime を使って配布する', '1 台ずつの実行になります。CodeDeploy エージェントと、アプリの定義も必要です。')], '`max-errors` は、許容する失敗の数です。それを超えた失敗で止まります。'), ('タグで 640 台を指定して Run Command を実行した。12 台だけが、実行結果の一覧に表示されない。12 台にも、同じタグが付いている。原因はどれか。', [('SSM Agent が停止しているか、Systems Manager に接続できない', 'マネージドノードとして登録されていないインスタンスは、対象になりません。'), ('セキュリティグループで、22 番ポートの受信を許可していない', 'SSM Agent からの送信の通信を使います。受信のポートは不要です。'), ('max-errors に達し、残りのインスタンスへの送信が止まった', '送信を取り消されたインスタンスは、「Terminated」として一覧に表示されます。'), ('max-concurrency の値が、対象の台数より小さい', '同時に実行する数の設定です。残りのインスタンスにも、順に送信されます。')], 'Run Command の対象は、Systems Manager に接続できるマネージドノードだけです。')]),

dict(skill='5.2.1 5.2.K1',
 t='|インスタンスの更新|で、新しい AMI に入れ替える',
 wrong='起動テンプレートだけを変更する',
 right='インスタンスの更新で全台を入れ替える',
 need='新しい AMI を、稼働中のインスタンスにも、停止せずに適用したい',
 cmp='''
 t=ec2:起動テンプレート／新しい AMI | g=asg:Auto Scaling グループ／30 台 | o-=ec2:Amazon EC2／古い AMI の 26 台 & n+=ec2:Amazon EC2／新しい AMI の 30 台
 . | w+=cloudwatch:CloudWatch アラーム／決済の失敗 | m-=ec2:Amazon EC2／新しい AMI の 4 台
 - t>g; g>o; g>m bad 決済が失敗
 + t>g; g>n 10% ずつ; n>w; w>g 戻す''',
 prob='起動テンプレートの AMI だけを変更したため、古い 26 台と新しい 4 台が 3 週間混在し、増えた 4 台だけで決済が失敗した',
 key='「稼働中のインスタンスにも、新しい AMI を適用する」→ インスタンスの更新（チェックポイント・自動ロールバック）',
 kw=('入れ替えの途中でエラーが増えたら、前の AMI に自動で戻したい', 'AutoRollback と CloudWatch アラームの指定', '起動テンプレートのバージョンは番号で指定'),
 d='''場 設定の変更は、5% ずつ適用し、途中で止められるようになりました。次は、さざなみ雑貨の通販サイトの AMI の更新です。
場 起動テンプレートを新しい AMI に変え、作業は終わったと考えていました。3 週間後の混雑で 4 台増え、その 4 台で決済が失敗しました。
し 起動テンプレートの変更は、その後に起動するインスタンスだけに適用されます。稼働中のインスタンスは変わりません。
し インスタンスの更新が成功すると、Auto Scaling グループの起動設定も、新しいバージョンに変わります。
ほ CodeDeploy は、稼働中のインスタンスのアプリを更新します。AMI の変更は適用されません。
試 「スケールアウトの後、増えた台だけでエラーになる」→ 起動テンプレートと、稼働中のインスタンスの AMI が違う状態です。''',
 fig=dict(title='インスタンスの更新を |10% と 50%| で待機させ、確認する', g='''
 . | s=sns:Amazon SNS／確認の依頼 | e=eventbridge:Amazon EventBridge／チェックポイント | . | .
 u=users:運用の担当者 | t=ec2:起動テンプレート／バージョン 42 | g=asg:Auto Scaling グループ／インスタンスの更新 | n=ec2:Amazon EC2／新しい AMI | b=alb:Application Load Balancer／ヘルスチェック
 . | . | w=cloudwatch:CloudWatch アラーム／決済の失敗 | . | .
 [acct さざなみ雑貨の本番アカウント] t w g n b s e
 u>t 1; t>g; g>n 2; b>n; g>e 3; e>s; s>u; n>w; w>g 4 dash''', steps=['担当者が、起動テンプレートのバージョン 42 を作成し、その番号を指定してインスタンスの更新を開始します。', '新しいインスタンスを 3 台ずつ先に起動し、ヘルスチェックに合格してから、古い 3 台を終了します。', '10% と 50% のチェックポイントで 10 分待機します。EventBridge と SNS で、担当者に確認を依頼します。', '決済の失敗のアラームが発生すると、入れ替えたインスタンスを、バージョン 41 に自動で戻します。'], d='''し 最小の割合が 100%、最大の割合が 110% なので、30 台のうち 3 台を先に起動します。処理できる量は減りません。
し 全台の入れ替えの後、15 分のベイク時間でもアラームを監視します。開始から完了までは、約 1 時間です。
ほ CloudFormation で管理するグループは、`UpdatePolicy` に `AutoScalingInstanceRefresh` を指定すると、スタックの更新で入れ替えが始まります。
試 「1 時間待った後に、更新が失敗する」→ スケールインから保護したインスタンスがあります。既定では、保護の解除を 1 時間待ちます。
注 インスタンスの中に保存したデータは、入れ替えで失われます。ログとセッションは、インスタンスの外に保存します。'''),
 code=dict(title='インスタンスの更新で、|自動ロールバック|の条件を指定する', sec='JSON ・ EC2 Auto Scaling', cap='新しいインスタンスを先に起動し、アラームで前のバージョンに戻す、インスタンスの更新の設定（refresh.json）', lang='json', src='''{
  "AutoScalingGroupName": "sazanami-web",
  "DesiredConfiguration": {
    "LaunchTemplate": {
      "LaunchTemplateId": "lt-0a1b2c3d4e5f60001",
      "Version": "42" } },
  "Preferences": {
    "MinHealthyPercentage": 100,
    "MaxHealthyPercentage": 110,
    "InstanceWarmup": 120,
    "SkipMatching": true,
    "CheckpointPercentages": [ 10, 50, 100 ],
    "CheckpointDelay": 600,
    "BakeTime": 900,
    "AutoRollback": true,
    "AlarmSpecification": {
      "Alarms": [ "sazanami-payment-failures" ] }
  }
}''', marks=[(6, '42', '番号で指定します。`$Latest` は、自動ロールバックの対象外です。'), (8, '100', '新しいインスタンスを先に起動するので、台数は減りません。'), (15, 'AutoRollback', '更新の失敗かアラームで、前のバージョンに戻します。')], d='''し `start-instance-refresh` コマンドの `--cli-input-json` に、このファイルを指定して開始します。
し `CheckpointDelay` の既定は 3,600 秒です。最後のチェックポイントを 100 にすると、全台を入れ替えます。
し `SkipMatching` を有効にすると、バージョン 42 で動いている 4 台は、入れ替えの対象から外れます。
ほ 手動で戻すときは、`rollback-instance-refresh` を使います。使えるのは、更新の実行中だけです。
注 AMI の ID を Parameter Store から取得する起動テンプレートも、自動ロールバックの対象外です。'''),
 table=dict(title='稼働中の EC2 を更新する方法を、|変更の内容|で選ぶ', cols=['方法', '変更の内容', '注意'], rows=[('インスタンスの更新', 'AMI・インスタンスタイプ', 'インスタンス内のデータは失われる'), ('ルートボリュームの置き換え', 'OS だけ（ID は同じ）', '対応する条件を確認する'), ('最大存続期間', '定期的な入れ替え', '最短は 1 日'), ('CodeDeploy', 'アプリだけ', 'AMI は変わらない'), ('CloudFormation の UpdatePolicy', 'スタックの更新に合わせた入れ替え', '指定しないと、稼働中の台は変わらない')], hi=0, d='''し ルートボリュームの置き換えは、`StartInstanceRefresh` の `Strategy` に `ReplaceRootVolume` を指定します。既定は `Rolling` です。
し 最大存続期間（`MaxInstanceLifetime`）は秒で指定します。最小は 86,400 秒です。
ほ 最大存続期間は、古いインスタンスを残さないための設定です。新しい AMI をすぐに適用する用途には向きません。
試 「毎週、OS を最新の AMI にする」→ EC2 Image Builder で AMI を作成し、インスタンスの更新で適用します。'''),
 quiz=[('Auto Scaling グループの起動テンプレートに、新しい AMI のバージョンを追加した。処理できる量を減らさずに、稼働中のインスタンスにも適用したい。エラーが増えたら、自動で前の AMI に戻す必要がある。どうするか。', [('正常な割合の最小を 100% にし、自動ロールバックとアラームを指定して、インスタンスの更新を開始する', '新しいインスタンスを先に起動します。アラームが発生すると、前のバージョンに戻ります。'), ('希望する容量を 2 倍に増やし、安定した後に、元の容量に戻す', '台数を戻すと古いインスタンスを減らせますが、エラーが増えても、前の AMI に戻りません。'), ('起動テンプレートのデフォルトバージョンを、新しいバージョンに変更する', '新しく起動するインスタンスだけに適用されます。稼働中のインスタンスは変わりません。'), ('最大存続期間を 1 日に設定し、インスタンスを順に入れ替える', '入れ替えは進みますが、アラームで前のバージョンに戻す機能がありません。')], '稼働中のインスタンスへの AMI の適用は、インスタンスの更新で行います。'), ('インスタンスの更新が完了した 2 日後に、新しい AMI の不具合が見つかった。rollback-instance-refresh を実行したが、エラーになった。全台を前の AMI に戻すには、どうするか。', [('前のバージョンの番号を指定して、新しいインスタンスの更新を開始する', 'ロールバックは、更新の実行中だけ使えます。完了した後は、もう一度更新します。'), ('AutoRollback を有効にしてから、もう一度ロールバックを実行する', '更新の開始のときに指定する設定です。完了した更新には使えません。'), ('起動テンプレートのデフォルトバージョンを、前の番号に戻す', '稼働中のインスタンスは変わりません。不具合のある AMI のまま動き続けます。'), ('Auto Scaling グループのウォームアップを延長する', '次の入れ替えに進むまでの時間の設定です。AMI は変わりません。')], '完了した更新を取り消すには、前のバージョンで新しい更新を開始します。')]),

dict(skill='5.2.K2',
 t='|AWS Config|で、設定の変更の履歴と関係を調べる',
 wrong='現在の設定だけを確認する',
 right='変更の前と後の設定を比較する',
 need='設定がいつ、どう変わったかを、関係するリソースまで調べたい',
 cmp='''
 u=users:運用の担当者 | x-=tag:コンソールの画面／現在の設定だけ & k+=config:AWS Config／変更の履歴 | s=sg:セキュリティグループ／DB の許可
 . | a=ec2:Amazon EC2／在庫管理アプリ | d=rds:Amazon RDS／在庫の DB
 - u>x; s>x bad 変更前が不明; a>d x 接続できない
 + u>k; s>k 前と後を記録; a>d 6 分で回復''',
 prob='在庫管理アプリが DB に接続できなくなったが、変更前の設定が分からず、9 人に聞いて原因を見つけるまで 5 時間かかった',
 key='「リソースの設定が、いつ、どう変わったか」→ AWS Config の設定項目とリソースタイムライン',
 kw=('65 アカウントのリソースを、現在の設定の条件で一覧にしたい', 'Config アグリゲータと高度なクエリ', '変更の履歴は、リソースのあるアカウントで見る'),
 d='''場 さざなみ雑貨のサイトは、約 1 時間で全台を入れ替えられるようになりました。ある朝、在庫管理アプリが DB に接続できなくなります。
場 現在の設定を見ても、何が変わったか分かりません。セキュリティグループの変更が原因と分かるまで、5 時間かかりました。
し AWS Config は、リソースの変更を設定項目として記録します。設定項目には、関係するリソースも含まれます。
し DB の設定項目から、関係するセキュリティグループをたどり、その変更の前と後を比較します。
ほ 組織の証跡を Athena で検索する方法は、リソースか API の名前が分かるときに向きます。今回は、どちらも不明でした。
試 「だれが変更したか」→ CloudTrail、「何がどう変わったか」→ AWS Config、と役割を分けて答えます。''',
 fig=dict(title='DB と関係する|セキュリティグループの変更|を特定する', g='''
 . | q=config:Config アグリゲータ／高度なクエリ | . | .
 u=users:運用の担当者 | k=config:AWS Config／リソースタイムライン | s=sg:セキュリティグループ／DB の許可 | d=rds:Amazon RDS／在庫の DB
 . | t=cloudtrail:AWS CloudTrail／イベント履歴 | . | a=ec2:Amazon EC2／在庫管理アプリ
 [acct 監査アカウント] q [acct 在庫の本番アカウント] k s d t a
 u>k 1; s>k 2 dash; u>t 3; u>q 4; k>q dash; s>d dash; a>d 5''', steps=['担当者が、在庫の DB のタイムラインを開きます。DB に変更はなく、関係するセキュリティグループを確認します。', 'セキュリティグループの履歴から、7 時 12 分に、アプリからの接続を許可するルールが削除されたと分かります。', '同じ時刻の CloudTrail のイベントで、変更した人と、呼び出した API を確認します。', '監査アカウントのアグリゲータで、同じセキュリティグループを使うリソースを検索します。', '削除されたルールを戻すと、在庫管理アプリから DB への接続が回復します。'], d='''し アグリゲータは、65 アカウントの設定を集約する、読み取り専用のビューです。集約先から、各アカウントの設定は変更できません。
し 設定項目の保持期間は、既定で 7 年です。30 日から 2,557 日の範囲で指定できます。
ほ CloudFormation のドリフト検出は、テンプレートとの違いを調べます。変更の時刻と、変更した人は分かりません。
試 「1 日に 3 回変わったのに、履歴が 1 件しかない」→ 記録の頻度が「日次」です。変更のたびに記録するには「継続的」にします。
注 履歴があるのは、AWS Config の記録を有効にした後の変更だけです。対象のリソースタイプも確認します。'''),
 code=dict(title='セキュリティグループの|変更の前と後|を取得する', sec='AWS CLI ・ AWS Config', cap='直前の設定、影響を受ける EC2、変更した人を順に調べるコマンド', lang='bash', src='''# 1. 現在の設定と、1 つ前の設定を取得する
aws configservice get-resource-config-history \\
  --resource-type AWS::EC2::SecurityGroup \\
  --resource-id sg-0stock01 --limit 2 \\
  --query 'configurationItems[].{
     time: configurationItemCaptureTime,
     conf: configuration}'

# 2. 組織全体から、この SG を使う EC2 を検索する
aws configservice select-aggregate-resource-config \\
  --configuration-aggregator-name org \\
  --expression "SELECT accountId, awsRegion, resourceId
     WHERE resourceType = 'AWS::EC2::Instance'
     AND relationships.resourceId = 'sg-0stock01'"

# 3. 同じ時刻に変更した人を調べる
aws cloudtrail lookup-events \\
  --lookup-attributes \\
    AttributeKey=ResourceName,AttributeValue=sg-0stock01 \\
  --start-time 2026-12-22T07:00:00+09:00 --max-results 10''', marks=[(4, 'limit 2', '新しい順に返るので、2 件で変更の前と後を比較できます。'), (14, 'relationships', '関係するリソースの ID でも検索できます。'), (17, 'lookup-events', '過去 90 日の管理イベントを検索します。')], d='''し 1 と 3 は在庫の本番アカウントで、2 はアグリゲータのある監査アカウントで実行します。
し 高度なクエリの対象は、現在の設定だけです。変更前の設定は、`get-resource-config-history` で取得します。
ほ `lookup-events` で指定できる検索の条件は、1 回に 1 つです。90 日より前のイベントは、証跡のログを Athena で検索します。
注 時刻には、時差（`+09:00`）を付けます。`Z` は UTC なので、日本時間の 7 時を指定すると 9 時間ずれます。'''),
 table=dict(title='設定の変更を調べるサービスを、|調べること|で選ぶ', cols=['調べること', '使うサービス', '分からないこと'], rows=[('何が、どう変わったか', 'AWS Config のタイムライン', '呼び出し元の詳細'), ('だれが、どの API を呼び出したか', 'AWS CloudTrail', '変更した後の設定の全体'), ('テンプレートと違うか', 'CloudFormation ドリフト検出', '変更した人と時刻'), ('ルールに準拠しているか', 'Config ルール', 'ルールにない設定の誤り'), ('OS にどのソフトウェアがあるか', 'Systems Manager Inventory', 'AWS リソースの設定')], hi=0, d='''し Config ルールの結果もタイムラインに表示されます。いつから非準拠になったかを調べられます。
ほ VPC フローログは、通信が許可されたか拒否されたかを記録します。拒否の原因になった設定の変更は記録しません。
試 「監査人に、半年前のセキュリティグループの設定を示す」→ AWS Config の設定項目です。CloudTrail のイベント履歴は 90 日までです。
注 継続的な記録では、設定項目の数に応じて料金がかかります。頻繁に変わるリソースタイプは、日次の記録も検討します。'''),
 quiz=[('昨日まで動いていたアプリが、DB に接続できない。DB と、関係するセキュリティグループの設定が、いつ、どう変わったかを、変更前の値と一緒に確認したい。どうするか。', [('AWS Config のリソースタイムラインで、DB と関係するリソースの設定項目を比較する', '変更の前と後の値と、関係するリソースの変更を確認できます。'), ('CloudTrail のイベント履歴で、DB の名前を検索する', '呼び出された API は分かりますが、変更した後の設定の全体と、関係するリソースは表示されません。'), ('CloudFormation のドリフト検出を、アプリのスタックに実行する', 'テンプレートとの違いは分かりますが、いつ変わったかは分かりません。'), ('VPC フローログで、拒否された通信を検索する', '通信が拒否されたことは分かりますが、設定の変更前の値は分かりません。')], '設定の変更の前と後は、AWS Config の設定項目で比較します。'), ('65 アカウントで、AWS Config の記録を有効にしている。暗号化していない EBS ボリュームを、1 つのアカウントから一覧にしたい。運用の負担が最も少ない方法はどれか。', [('組織のアグリゲータを作成し、高度なクエリで検索する', '全アカウントの現在の設定を、1 つのアカウントから SQL で検索できます。'), ('組織の証跡を Athena で検索し、CreateVolume のイベントを集計する', '作成の記録です。削除されたボリュームも含まれ、現在の状態は分かりません。'), ('Systems Manager Inventory のデータを、1 つのバケットに集約する', 'OS のソフトウェアなどの情報です。EBS の暗号化の設定は含みません。'), ('各アカウントに Lambda 関数を配置し、DescribeVolumes を定期的に呼び出す', '一覧にできますが、65 アカウントの関数と権限を管理する負担が残ります。')], '現在の設定を条件で探すときは、アグリゲータの高度なクエリを使います。')]),

dict(skill='5.2.2',
 t='|プレフィックスリスト|で、許可する IP を 1 か所で管理する',
 wrong='84 個の設定を手作業で変更する',
 right='1 つの一覧を、84 個から参照する',
 need='決済会社の IP アドレスが変わったとき、許可の設定をすべて漏れなく変更したい',
 cmp='''
 p=server:決済会社のシステム | x+=s3:Amazon S3／IP の一覧 | f+=vpcsvc:プレフィックスリスト／許可する IP
 u-=users:3 人の担当者 | l+=lambda:AWS Lambda／一覧を検証 | s=sg:セキュリティグループ／84 個
 [vendor 決済会社] p [cloud] x l f s
 - p>u メール; u>s bad 手作業で 3 個の漏れ
 + p>x; x>l; l>f 更新; f>s 参照''',
 prob='決済会社の IP アドレスの変更で、84 個のセキュリティグループを手作業で変更したが、3 個が漏れ、決済が 2 時間失敗した',
 key='「多数のセキュリティグループで、同じ IP の範囲を許可する」→ カスタマーマネージドプレフィックスリスト',
 kw=('CloudFront の IP アドレスの範囲だけを許可したい', 'AWS マネージドプレフィックスリスト', 'エントリは AWS が更新する'),
 d='''場 自社の変更は、6 分で原因まで調べられるようになりました。今度は社外の変更です。決済会社から、API の IP アドレスが変わるとメールが届きました。
場 3 人で 84 個のセキュリティグループを変更しましたが、3 個が漏れました。使われなくなった IP アドレスの許可も残っています。
し プレフィックスリストは、複数の CIDR をまとめたリソースです。セキュリティグループのルールの送信先に、ID を指定します。
し エントリを変更すると、新しいバージョンが作成されます。参照するリソースは、常に最新のバージョンを使います。
ほ セキュリティグループのルールには、ドメイン名を指定できません。ドメイン名で許可するなら、AWS Network Firewall を使います。
試 「誤った一覧を反映したので、すぐに戻す」→ 前のバージョンのエントリを復元します。復元も、新しいバージョンになります。''',
 fig=dict(title='決済会社の|一覧を検証|し、プレフィックスリストに反映する', g='''
 p=server:決済会社のシステム | x=s3:Amazon S3／IP アドレスの一覧 | l=lambda:AWS Lambda／一覧を検証 | f=vpcsvc:プレフィックスリスト／バージョン 18
 u=users:運用の担当者 | . | n=sns:Amazon SNS／検証の失敗 | r=ram:AWS RAM／組織に共有
 . | . | . | s=sg:セキュリティグループ／84 個
 [vendor 決済会社] p [cloud] x l f n r s [acct ネットワークアカウント] x l f n r [acct 通販の各アカウント] s
 p>x 1; x>l 2; l>n 3 bad; n>u; l>f 4; f>r; r>s 5''', steps=['決済会社のシステムが、許可された IAM ロールを引き受けて、新しい一覧を S3 に保存します。', 'S3 のイベント通知が Lambda 関数を呼び出します。関数は、一覧が空でないか、広すぎる範囲がないかを検証します。', '検証に失敗すると、反映しません。失敗時の送信先の SNS から、担当者に通知します。', '検証に合格すると、変わったエントリだけを更新します。バージョンが 17 から 18 に変わります。', '更新した一覧は、RAM で共有した各アカウントの、84 個のセキュリティグループに反映されます。'], d='''し S3 は、Lambda 関数を非同期で呼び出します。エラーになると 2 回再試行し、それでも失敗すると、失敗時の送信先に送ります。
し プレフィックスリストを使えるのは、作成したリージョンだけです。大阪リージョンにも、同じ一覧を別に作成します。
ほ 社内の VPC の CIDR なら、Amazon VPC IPAM と同期し、エントリを自動で更新できます。
試 「共有を受けたアカウントで、エントリを変更できない」→ 変更できるのは所有者だけです。所有者のアカウントで変更します。
注 エントリは、この関数だけが変更します。CloudFormation のテンプレートにもエントリを書くと、更新が互いに上書きされます。'''),
 code=dict(title='|IP の一覧を検証|し、変わったエントリだけを更新する', sec='Python ・ AWS Lambda', cap='S3 に保存された一覧を検証し、プレフィックスリストを更新する Lambda 関数', lang='python', src='''import boto3, ipaddress, json, os
ec2, s3 = boto3.client("ec2"), boto3.client("s3")
PL = os.environ["PREFIX_LIST_ID"]

def handler(event, context):
    src = event["Records"][0]["s3"]
    body = s3.get_object(Bucket=src["bucket"]["name"],
                         Key=src["object"]["key"])["Body"].read()
    want = {str(ipaddress.ip_network(c)) for c in json.loads(body)}
    if not want or any(int(c.split("/")[1]) < 24 for c in want):
        raise ValueError("一覧が空か、/24 より広い範囲を含む")
    r = ec2.describe_managed_prefix_lists(PrefixListIds=[PL])
    ver = r["PrefixLists"][0]["Version"]
    now = {e["Cidr"] for e in
        ec2.get_managed_prefix_list_entries(PrefixListId=PL)["Entries"]}
    add, drop = want - now, now - want
    if add or drop:
        ec2.modify_managed_prefix_list(
            PrefixListId=PL, CurrentVersion=ver,
            AddEntries=[{"Cidr": c} for c in add],
            RemoveEntries=[{"Cidr": c} for c in drop])''', marks=[(10, '24', '一覧に誤りがあっても、/24 より広い範囲は許可しません。'), (17, 'add or drop', '同じ一覧が 2 回届いたときは、何も変更しません。'), (19, 'CurrentVersion', 'ほかの変更と重なると失敗し、上書きを防ぎます。')], d='''し 1 回の `modify_managed_prefix_list` で変更できるのは、追加と削除のそれぞれ 100 エントリまでです。
し 関数のロールには、対象のプレフィックスリストの ARN に限定して、`ec2:ModifyManagedPrefixList` を許可します。
ほ 人の承認の後に反映するなら、Step Functions か Automation の承認のステップを、更新の前に追加します。
注 S3 のイベントでは、キーが URL エンコードされます。空白や日本語を含む名前は、デコードしてから使います。'''),
 table=dict(title='イベントごとに、|受け取る方法|と変更する設定を決める', cols=['イベント', '受け取る方法', '変更する設定'], rows=[('決済会社の IP アドレスの変更', 'S3 のイベント通知', 'プレフィックスリスト'), ('AWS の IP アドレス範囲の変更', 'SNS の AmazonIpSpaceChanged', '社内のファイアウォールの許可リスト'), ('VPC の作成', 'EventBridge（CreateVpc の記録）', 'VPC フローログの有効化'), ('スポットインスタンスの中断の予告', 'EventBridge（EC2 のイベント）', 'ロードバランサーからの登録解除'), ('Parameter Store の値の変更', 'EventBridge（SSM のイベント）', 'アプリの設定の再読み込み')], hi=0, d='''し `CreateVpc` のような API の呼び出しを EventBridge で受け取るには、CloudTrail の証跡が必要です。
し スポットインスタンスの中断の予告は、中断の 2 分前に届きます。Auto Scaling グループでは、容量の再調整も使えます。
ほ 一定の間隔で確認するだけなら、EventBridge Scheduler を使います。変更から反映までに、最長で間隔の分の遅れがあります。
試 「VPC の作成のたびに、フローログを有効にする」→ EventBridge ルールから Lambda か Automation を呼び出します。'''),
 quiz=[('組織の 90 個のセキュリティグループで、同じ 30 個の社外の IP アドレスの範囲を許可している。範囲は毎月変わる。変更の漏れと、運用の負担を減らすには、どうするか。', [('カスタマーマネージドプレフィックスリストを作成し、AWS RAM で共有して、各グループから参照する', '1 か所のエントリの変更が、参照するすべてのセキュリティグループに反映されます。'), ('AWS マネージドプレフィックスリストに 30 個の範囲を追加し、各グループから参照する', 'エントリを管理するのは AWS です。利用者は追加も変更もできません。'), ('CloudFormation StackSets で、90 個のグループのルールを毎月更新する', '90 個のテンプレートの値を毎月変更します。スタックで管理していないグループは更新されません。'), ('Route 53 のプライベートホストゾーンに登録し、各グループのルールでその名前を許可する', 'セキュリティグループのルールには、ドメイン名を指定できません。')], '多数の設定で使う IP の範囲は、プレフィックスリストで管理して共有します。'), ('ルールの上限が 60 のセキュリティグループに、ルールが 10 個ある。最大エントリ数が 60、登録ずみのエントリが 12 個のプレフィックスリストを参照するルールを追加すると、上限のエラーになった。どうするか。', [('プレフィックスリストの最大エントリ数を、必要な数に減らす', 'ルールの数には、最大エントリ数の 60 が加算されます。20 に減らせば、合計は 30 です。'), ('使っていないエントリを削除し、10 個に減らす', '加算されるのは最大エントリ数です。登録ずみの数を減らしても変わりません。'), ('プレフィックスリストの古いバージョンを復元する', 'エントリの内容が変わるだけです。最大エントリ数は変わりません。'), ('同じプレフィックスリストを、ネットワーク ACL のルールから参照する', 'ネットワーク ACL のルールには、プレフィックスリストを指定できません。')], '参照すると、最大エントリ数の分だけ、ルールの数に加算されます。')]),

dict(skill='5.2.3 5.2.1',
 t='|CloudFormation Hooks|で、再発する違反を拒否する',
 wrong='自動修復で違反を直し続ける',
 right='変更元を直し、Hooks で拒否する',
 need='自動で修復しても再発する違反を、変更元から直したい',
 cmp='''
 p=codepipeline:AWS CodePipeline／毎晩のデプロイ | t-=cfn:AWS CloudFormation／公開を許可 & u+=cfn:AWS CloudFormation／修正した設定 | b=s3:Amazon S3／14 個のバケット
 . | h+=cfn:CloudFormation Hooks／違反を拒否 | k=config:AWS Config／自動修復
 - p>t; t>b bad 毎晩、公開に戻る; k>b 月 420 回
 + p>u; h>u; u>b; k>b 0 回''',
 prob='毎晩のデプロイが、テンプレートの公開の設定に戻すため、自動修復が同じ 14 個のバケットを月 420 回閉じていた',
 key='「修復した違反が、また起きる」→ CloudTrail で変更元を調べ、テンプレートを直し、Hooks でデプロイ前に検査する',
 kw=('コンソールで変更された設定を、テンプレートの値に戻したい', 'ドリフト対応の変更セット', '通常の変更セットは「変更なし」になる'),
 d='''場 決済会社の変更は、漏れなく反映されるようになりました。一方で、S3 バケットの公開を閉じる自動修復が、月 420 回も動いています。
場 毎晩、同じ 14 個のバケットが公開され、4 分後に閉じていました。デプロイがドリフト対応の変更セットを使い、公開を許可する古いテンプレートの値に戻していました。
し CloudFormation Hooks は、リソースの作成や変更の前に設定を検査します。失敗モードが `FAIL` なら、違反する操作を拒否します。
し CloudFormation Guard は、テンプレートをルールと照合するツールです。同じルールを、パイプラインと Hooks の両方で使えます。
ほ AWS Config の自動修復は、違反が起きた後に動きます。検出と修復が終わるまでの間は、違反の状態が続きます。
試 「開発者が CLI で直接デプロイするスタックも検査する」→ Hooks です。パイプラインの検査は、そこを通る変更だけが対象です。''',
 fig=dict(title='|変更元のテンプレート|を直し、デプロイの前に検査する', g='''
 . | . | . | . | t=cloudtrail:AWS CloudTrail／バケットの設定の変更
 u=users:基盤チーム | g=git:Git リポジトリ／テンプレート | p=codepipeline:AWS CodePipeline／毎晩のデプロイ | c=cfn:CloudFormation 変更セット／ドリフトの修正 | b=s3:Amazon S3／14 個のバケット
 . | . | v=codebuild:AWS CodeBuild／Guard で検査 | h=cfn:CloudFormation Hooks／違反を拒否 | k=config:AWS Config／自動修復
 [acct ツールアカウント] p v [acct 本番アカウント] t c h b k
 b>t dash; t>u 1; u>g 2; g>p; p>v 3; p>c 4; h>c 5; c>b; k>b 6 dash''', steps=['CloudTrail で、公開に戻した API の呼び出し元を調べます。毎晩のデプロイのロールでした。', '基盤チームが、Git のテンプレートから、公開を許可する設定を削除します。', 'CodeBuild が、Guard のルールでテンプレートを検査します。違反があれば、パイプラインを停止します。', 'ドリフト対応の変更セットを実行し、実際の設定を、修正したテンプレートの値にそろえます。', 'Hooks が、バケットを変更する前に設定を検査し、公開を許可する操作を拒否します。', 'AWS Config の自動修復は残します。コンソールで変更されたときに、バケットを閉じます。'], d='''し Guard のルールは S3 に保存し、Guard Hook から参照します。対象の操作は、スタック・リソース・変更セットから選びます。
し 失敗モードの既定は `WARN` です。警告だけで影響を確認し、問題がなければ `FAIL` に変更します。
ほ AWS Control Tower のプロアクティブコントロールも、Hooks で検査します。用意されたルールを選ぶだけで使えます。
試 「Terraform など、Cloud Control API で作成するリソースも検査する」→ Hooks の対象の操作に、`CLOUD_CONTROL` を追加します。
注 Hooks は、アカウントとリージョンごとに有効にします。全アカウントには、StackSets で配布します。'''),
 code=dict(title='|ドリフトを検出|し、テンプレートの値に戻す', sec='AWS CLI ・ AWS CloudFormation', cap='ドリフトを調べ、実際の設定をテンプレートの値に戻す変更セットを作成するコマンド', lang='bash', src='''# 1. ドリフト検出を開始し、状態を確認する
ID=$(aws cloudformation detect-stack-drift \\
  --stack-name media-prod --query StackDriftDetectionId \\
  --output text)
aws cloudformation describe-stack-drift-detection-status \\
  --stack-drift-detection-id "$ID"

# 2. ドリフトのあるリソースだけを表示する
aws cloudformation describe-stack-resource-drifts \\
  --stack-name media-prod \\
  --stack-resource-drift-status-filters MODIFIED DELETED

# 3. テンプレートの値に戻す変更セットを作成する
aws cloudformation create-change-set \\
  --stack-name media-prod --change-set-name fix-drift \\
  --template-body file://media.yaml \\
  --deployment-mode REVERT_DRIFT
aws cloudformation describe-change-set \\
  --stack-name media-prod --change-set-name fix-drift''', marks=[(6, 'ID', '検出には時間がかかります。完了になるまで状態を確認します。'), (11, 'MODIFIED', '変更されたリソースと、削除されたリソースだけを表示します。'), (17, 'REVERT_DRIFT', '実際の設定とも比較する、ドリフト対応の変更セットです。')], d='''し ドリフト対応の変更セットは、実際の設定・前回のデプロイ・新しいテンプレートの 3 つを比較します。
し 変更セットは、作成しただけでは反映されません。内容を確認し、`execute-change-set` で実行します。
ほ 手作業の変更が正しいときは、テンプレートの方を実際の値に合わせます。次のデプロイで、元に戻ることを防げます。
注 先にテンプレートの値が正しいかを確認します。誤った値のまま実行すると、このケースのように、毎回違反の状態に戻ります。'''),
 table=dict(title='違反が再発する|原因ごとに、直し方|を決める', cols=['再発の原因', '直し方', '再発の防止'], rows=[('コンソールでの手作業の変更', 'ドリフト対応の変更セットで戻す', '変更できるロールを限定する'), ('テンプレートの古い設定', 'テンプレートを修正する', 'Guard と Hooks で検査する'), ('2 つの自動化が別の値を設定', '管理する仕組みを 1 つにする', '管理元をタグに記録する'), ('業務に必要な例外', '期限を決めて対象から外す', '例外を定期的に見直す'), ('修復アクションの失敗', '実行ロールの権限を修正する', '失敗をイベントで通知する')], hi=1, d='''し 修復の成功の件数だけでは、再発に気付きません。同じリソースを何回修復したかを、リソースの ID ごとに集計します。
し Config の自動修復には、再試行の回数と、その時間の上限を設定します。上限に達すると、それ以上は自動で実行しません。
ほ SCP で API を拒否すると、正しい変更も止まります。値の条件で拒否できる設定では SCP、細かい検査では Hooks を使います。
試 「修復した設定が、Auto Scaling で増えた台だけ元に戻る」→ 変更元は起動テンプレートです。AMI かユーザーデータを直します。'''),
 quiz=[('AWS Config の自動修復が、同じセキュリティグループの違反するルールを毎日削除している。翌朝には、また同じルールがある。再発を防ぐには、どうするか。', [('CloudTrail でルールを追加したロールを調べ、その変更元のテンプレートを修正する', 'ルールを追加している処理を直すので、違反が再発しません。'), ('修復アクションの最大再試行回数を増やす', '修復は成功しています。回数を増やしても、ルールは毎晩追加されます。'), ('Config ルールの評価を、定期的な評価から、設定の変更での評価に切り替える', '違反の時間は短くなりますが、毎晩の追加は止まりません。'), ('SCP で、AuthorizeSecurityGroupIngress を全アカウントで拒否する', '正しいルールを追加するデプロイも失敗します。変更元のテンプレートも残ります。')], '違反が再発するときは、修復の回数ではなく、変更元を調べます。'), ('CloudFormation で作成したリソースの設定を、障害の対応のときにコンソールで変更した。テンプレートは変えずに、元の設定に戻したい。同じテンプレートで変更セットを作成すると「変更なし」になる。どうするか。', [('デプロイモードに REVERT_DRIFT を指定して、変更セットを作成する', '実際の設定とも比較するので、手作業の変更を元に戻す内容になります。'), ('ドリフト検出を実行してから、同じ変更セットをもう一度作成する', 'ドリフト検出は、違いを表示するだけです。通常の変更セットの比較の対象は変わりません。'), ('リソースを、同じスタックにもう一度インポートする', 'スタックの外にあるリソースを取り込む機能です。設定は元に戻りません。'), ('スタックポリシーで、対象のリソースの更新を拒否する', 'スタックの更新から保護する設定です。コンソールでの変更は戻りません。')], '手作業の変更は、ドリフト対応の変更セットで戻します。')]),

dict(skill='5.2.3 5.2.K1',
 t='|ELB のヘルスチェック|で、応答しない EC2 を入れ替える',
 wrong='EC2 の状態だけで判定する',
 right='ELB と EBS の状態でも判定する',
 need='アプリが応答しないインスタンスを、人が操作せずに、正常なインスタンスに入れ替えたい',
 cmp='''
 a=alb:Application Load Balancer／会員の API | e=ec2:Amazon EC2／応答しない 1 台 | g-=asg:Auto Scaling グループ／EC2 だけで判定 & h+=asg:Auto Scaling グループ／ELB でも判定
 . | n=ec2:Amazon EC2／残りの 7 台 | w+=ec2:Amazon EC2／新しい 1 台
 - a>e x; a>n bad 過負荷; g>e 正常
 + a>e x; a>n; h>e 終了; h>w 起動''',
 prob='会員の API の 8 台のうち 1 台が応答しなくなったが、入れ替わらず、残りの 7 台に負荷が集中して、2 時間リクエストが失敗した',
 key='「ALB では異常なのに、インスタンスが入れ替わらない」→ Auto Scaling グループの ELB のヘルスチェック',
 kw=('1 台だけの EC2 を、ホストの障害から自動で復旧したい', 'EC2 の自動復旧', 'インスタンス ID と IP アドレスは同じ'),
 d='''場 同じ違反は再発しなくなりました。次は、会員の API の障害です。8 台のうち 1 台で、アプリが応答を停止しました。
場 ALB は振り分けから外しましたが、Auto Scaling は入れ替えません。昼の混雑を 7 台で処理し、2 時間エラーが続きました。
し Auto Scaling グループの既定は、EC2 のステータスチェックだけです。OS が動いていれば、アプリが停止しても正常と判定します。
し ELB と EBS のヘルスチェックを有効にすると、どれか 1 つの異常で、インスタンスを入れ替えます。
ほ EC2 の自動復旧は、ホストの障害に対応する機能です。Auto Scaling グループのインスタンスは対象外で、入れ替えになります。
試 「DB の障害で、全台が入れ替わった」→ ヘルスチェックのパスで DB まで確認しています。アプリの応答だけを確認します。''',
 fig=dict(title='|ログを保存|してから、応答しないインスタンスを終了する', g='''
 u=users:会員 | a=alb:Application Load Balancer／ヘルスチェック | n=ec2:Amazon EC2／新しい 1 台 | .
 . | g=asg:Auto Scaling グループ／ELB と EBS で判定 | e=ec2:Amazon EC2／応答しない 1 台 | s=s3:Amazon S3／調査用のログ
 . | v=eventbridge:Amazon EventBridge／終了前のイベント | m=ssm:Systems Manager Automation／ログの収集 | .
 [acct 会員の本番アカウント] a n g e s v m
 u>a; a>n 5; a>g 1; g>n 2; g>e; g>v 3; v>m; m>e 4; e>s''', steps=['ALB のヘルスチェックが 30 秒間隔で 3 回続けて失敗し、1 台を異常と判定します。', 'Auto Scaling グループが、異常なインスタンスの終了処理と、新しいインスタンスの起動を始めます。', '終了処理をライフサイクルフックで待機させ、EventBridge にイベントを送信します。', 'EventBridge が Automation ランブックを実行し、アプリのログを S3 に保存します。', '保存が終わると、応答しない 1 台を終了します。ALB は、新しい 1 台を含む 8 台に振り分けます。'], d='''し 異常の判定から、新しい 1 台に振り分けるまでは約 4 分です。ログの保存を待たずに、新しい 1 台を起動します。
し フックの待機時間は 30〜7,200 秒で、既定は 3,600 秒です。完了の通知には、`CompleteLifecycleAction` を使います。
し 待機時間が過ぎると、`DefaultResult` の値で処理を続けます。既定は `ABANDON` です。
ほ インスタンスメンテナンスポリシーで最小の割合を 100% にすると、新しいインスタンスを先に起動し、台数の減少を防ぎます。
試 「自社の監視ツールが見つけた異常で、入れ替える」→ `SetInstanceHealth` で、Unhealthy を設定します。
注 入れ替えが続くときは、アプリか AMI の不具合です。終了したインスタンスの数を、CloudWatch アラームで監視します。'''),
 code=dict(title='ヘルスチェックに、|ELB と EBS を追加|する', sec='CloudFormation ・ EC2 Auto Scaling', cap='ELB と EBS の状態で判定し、ログを保存してから終了する、Auto Scaling グループのテンプレート', lang='yaml', src='''MemberApi:
  Type: AWS::AutoScaling::AutoScalingGroup
  Properties:
    MinSize: "8"
    MaxSize: "16"
    VPCZoneIdentifier: !Ref Subnets
    TargetGroupARNs: [ !Ref ApiTargets ]
    HealthCheckType: ELB,EBS
    HealthCheckGracePeriod: 180
    LaunchTemplate:
      LaunchTemplateId: !Ref Template
      Version: !GetAtt Template.LatestVersionNumber
KeepLogs:
  Type: AWS::AutoScaling::LifecycleHook
  Properties:
    AutoScalingGroupName: !Ref MemberApi
    LifecycleTransition: autoscaling:EC2_INSTANCE_TERMINATING
    HeartbeatTimeout: 300
    DefaultResult: CONTINUE''', marks=[(8, 'ELB,EBS', 'EC2 のステータスチェックに追加します。EC2 は無効にできません。'), (9, '180', 'アプリの起動にかかる時間より長くします。'), (18, '300', '終了を最長 300 秒待機させ、その間にログを保存します。')], d='''し `HealthCheckType` に追加できるのは、ELB・EBS・VPC_LATTICE です。複数の値は、カンマで区切ります。
し 猶予期間の既定は、コンソールで作成すると 300 秒、CLI と SDK では 0 秒です。
ほ `DefaultInstanceWarmup` は、スケーリングのメトリクスに含めるまでの時間です。ヘルスチェックの判定は遅らせません。
注 登録解除の遅延を設定した ALB では、処理中のリクエストの完了を待ってから終了します。'''),
 table=dict(title='EC2 の|障害の種類ごとに、復旧の方法|を決める', cols=['障害の種類', '検知する機能', '復旧の方法'], rows=[('アプリが応答しない', 'ELB のヘルスチェック', 'Auto Scaling で入れ替える'), ('ホストのハードウェアの障害', 'システムステータスチェック', '自動復旧か、入れ替え'), ('OS の停止', 'インスタンスステータスチェック', '再起動アクションか、入れ替え'), ('EBS を読み書きできない', 'EBS ステータスチェック', 'Auto Scaling で入れ替える'), ('独自の監視で見つけた異常', 'SetInstanceHealth API', 'Auto Scaling で入れ替える')], hi=0, d='''し 自動復旧では、インスタンス ID・プライベート IP アドレス・Elastic IP アドレスが変わりません。メモリのデータは失われます。
し 再起動と復旧は、CloudWatch アラームの EC2 アクションで設定します。再起動は、インスタンスステータスチェックに使います。
ほ 入れ替えると、IP アドレスが変わり、インスタンス内のデータは失われます。状態を持つ 1 台のサーバーでは、自動復旧を使います。
注 インスタンスストアのデータは、復旧でも失われます。残すデータは、EBS か S3 に保存します。'''),
 quiz=[('ALB の背後で、EC2 を Auto Scaling グループで実行している。ターゲットグループでは 1 台が異常と表示されるが、数時間たっても入れ替わらない。インスタンスのステータスチェックは正常である。どうするか。', [('Auto Scaling グループのヘルスチェックに、ELB を追加する', '既定では EC2 のステータスチェックだけで判定します。ELB を追加すると、入れ替えの対象になります。'), ('ターゲットグループの、異常と判定する失敗の回数を減らす', 'ALB は、すでに異常と判定しています。Auto Scaling の判定には使われていません。'), ('EC2 の簡易自動復旧を有効にする', 'ホストの障害に対応する機能です。Auto Scaling グループのインスタンスは対象外です。'), ('ターゲット追跡スケーリングで、1 台あたりのリクエスト数の目標値を下げる', '台数は増えますが、応答しないインスタンスは残ります。')], 'ALB の判定で入れ替えるには、ELB のヘルスチェックを有効にします。'), ('Auto Scaling グループの新しいインスタンスが、起動の 1 分後に「ELB のヘルスチェックの失敗」で終了し、これを繰り返す。アプリの起動には 3 分かかる。どうするか。', [('ヘルスチェックの猶予期間を、3 分より長くする', '起動が終わるまでの失敗を、入れ替えの判定に使わなくなります。'), ('デフォルトのインスタンスウォームアップを、3 分より長くする', 'スケーリングのメトリクスに含めるまでの時間です。ヘルスチェックの判定は変わりません。'), ('Auto Scaling グループの最小の容量を増やす', '新しいインスタンスも、起動の途中で同じように終了します。'), ('ヘルスチェックの種類を、EC2 だけに戻す', '繰り返しは止まりますが、アプリが応答しないインスタンスを検知できなくなります。')], '猶予期間は、アプリの起動にかかる時間より長くします。')]),

dict(skill='5.2.2 5.2.3',
 t='|EventBridge Scheduler|で、一時的な変更を期限に戻す',
 wrong='調査の後に、手作業で戻す',
 right='変更と同時に、削除を予約する',
 need='緊急の調査で加えた一時的な変更を、期限の時刻に必ず元に戻したい',
 cmp='''
 u=users:オンコール担当者 | m+=ssm:Systems Manager Automation／期限付きの変更 | s=sg:セキュリティグループ／調査用の許可
 . | h+=eventbridge:EventBridge Scheduler／2 時間後に 1 回 | .
 - u>s bad 戻し忘れが 37 件
 + u>m; m>s 追加; m>h; h>s 削除''',
 prob='調査のために「後で戻す」とした変更が 37 件残り、最長の 1 件は 8 か月間、社外から管理画面に接続できる状態だった',
 key='「決めた時刻に 1 回だけ、AWS の API を呼び出す」→ EventBridge Scheduler の 1 回限りのスケジュール',
 kw=('Lambda 関数を作らずに、決めた時刻に AWS の API を呼び出したい', 'EventBridge Scheduler のユニバーサルターゲット', '実行した後に、スケジュールを自動で削除できる'),
 d='''場 応答しないインスタンスは、4 分で入れ替わるようになりました。最後は、障害の調査のときに人が加える、一時的な変更です。
場 過去 1 年の作業の記録を調べると、戻していない変更が 37 件ありました。どの記録にも「後で戻します」と書かれています。
し 1 回限りのスケジュールは、`at(2026-12-23T15:00:00)` の形式で指定します。タイムゾーンを指定しないと、UTC になります。
し ユニバーサルターゲットは、AWS のサービスの API を直接呼び出します。Lambda 関数の作成と保守が不要です。
ほ Config ルールの自動修復は、違反を検出するとすぐに動きます。調査の間だけ許可する用途には向きません。
試 「同じ変更を、毎週金曜の夜に実行する」→ `cron` 式の、繰り返しのスケジュールです。''',
 fig=dict(title='調査用の許可の追加と同時に、|削除のスケジュール|を作成する', g='''
 u=users:オンコール担当者 | m=ssm:Systems Manager Automation／期限付きの変更 | s=sg:セキュリティグループ／調査用の許可 | k=config:Config ルール／残った許可を検出
 . | . | h=eventbridge:EventBridge Scheduler／2 時間後に 1 回 | q=sqs:デッドレターキュー／削除の失敗
 . | . | n=sns:Amazon SNS／失敗の通知 | w=cloudwatch:CloudWatch アラーム／メッセージの数
 [acct 本番アカウント] m s k h q n w
 u>m 1; m>s 2; m>h 3; h>s 4; h>q 5 bad; q>w; w>n; n>u; k>s 6 dash''', steps=['オンコール担当者が、理由と時間（最長 2 時間）を入力し、Automation ランブックを実行します。', 'ランブックが、1 つの IP アドレスだけを許可するルールを追加し、ルールの ID を受け取ります。', '続けて、1 回限りのスケジュールを作成します。作成に失敗したら、その場でルールを削除します。', '2 時間後に、EventBridge Scheduler が EC2 の API を呼び出し、ルールを削除します。', '再試行しても削除できないと、イベントがデッドレターキューに入り、アラームと SNS で担当者に通知します。', 'Config ルールが、期限を過ぎても残っている許可を検出します。'], d='''し 担当者には、ランブックの実行だけを許可します。セキュリティグループの変更は、ランブックのロールが行います。
し スケジュールの実行ロールは、`scheduler.amazonaws.com` を信頼し、`ec2:RevokeSecurityGroupIngress` と、デッドレターキューへの `sqs:SendMessage` だけを許可します。
ほ サーバーへの接続だけなら、Session Manager を使います。受信のポートを開けないので、戻す作業も不要です。
試 「時刻になったのに、ルールが残っている」→ 多くは、実行ロールの権限の不足です。デッドレターキューのエラーの内容を確認します。
注 続けて使う許可は、ランブックで延長せず、CloudFormation のテンプレートに書いて承認を受けます。'''),
 code=dict(title='|2 時間後に許可のルールを削除|するスケジュールを作成する', sec='AWS CLI ・ EventBridge Scheduler', cap='1 回だけ EC2 の API を呼び出し、完了後に自動で削除されるスケジュールを作成するコマンド', lang='bash', src='''END=$(date -u -d '+2 hours' +%Y-%m-%dT%H:%M:%S)
cat > target.json <<JSON
{ "Arn":
    "arn:aws:scheduler:::aws-sdk:ec2:revokeSecurityGroupIngress",
  "RoleArn": "$ROLE_ARN",
  "Input": "{\\"GroupId\\":\\"$SG\\",\\"SecurityGroupRuleIds\\":[\\"$RULE\\"]}",
  "RetryPolicy": { "MaximumRetryAttempts": 20 },
  "DeadLetterConfig": { "Arn": "$DLQ_ARN" } }
JSON
aws scheduler create-schedule \\
  --name "close-$RULE" --group-name temp-access \\
  --schedule-expression "at($END)" \\
  --flexible-time-window Mode=OFF \\
  --action-after-completion DELETE \\
  --target file://target.json''', marks=[(4, 'aws-sdk', 'Lambda 関数を使わずに、EC2 の API を直接呼び出します。'), (8, 'DeadLetterConfig', '削除できなかったイベントを、キューに保存します。'), (14, 'DELETE', '実行が終わったスケジュールを、自動で削除します。')], d='''し 再試行の上限は、回数が 185 回、時間が 24 時間です。先に達した方で止まり、デッドレターキューに送ります。
し `$RULE` は、`authorize-security-group-ingress` の応答に含まれる、セキュリティグループルールの ID です。
ほ `--flexible-time-window` を有効にすると、指定した時間の範囲の中で実行されます。期限の時刻を守るので、`OFF` にします。
注 `at()` の時刻は UTC で計算しています。日本時間で指定するときは、`--schedule-expression-timezone` に `Asia/Tokyo` を指定します。'''),
 table=dict(title='一時的な変更の|種類ごとに、期限の付け方|を決める', cols=['一時的な変更', '期限の付け方', '残っていないかの確認'], rows=[('セキュリティグループの許可', 'Scheduler で削除する', 'Config ルール'), ('EC2 への接続', 'Session Manager を使う', 'セッションの履歴'), ('管理者の権限', 'アクセス許可セットの割り当てを外す', '割り当ての一覧'), ('検証用の環境', '期限のタグを付け、毎晩削除する', 'タグでの検索'), ('アラームの通知の停止', 'ミュートルールに終了日時を指定', 'ミュートルールの一覧')], hi=0, d='''し CloudWatch のアラームミュートルールは、アラームの状態の評価を続けたまま、通知などのアクションだけを止めます。
し アクセス許可セットの割り当ては、IAM Identity Center の API で外します。発行ずみのセッションは、期限まで有効です。
ほ アラームのアクションを `disable-alarm-actions` で止める方法には、終わりの時刻がありません。戻し忘れの原因になります。
試 「AWS Config の記録で、変更が残っていないことを監査人に示す」→ Config ルールの準拠の履歴を使います。'''),
 quiz=[('障害の調査のために、セキュリティグループにルールを一時的に追加する。追加の 2 時間後に、必ず削除したい。Lambda 関数の作成と保守は避けたい。どうするか。', [('EventBridge Scheduler で、2 時間後に EC2 の API を直接呼び出す、1 回限りのスケジュールを作成する', 'ユニバーサルターゲットを使うので、関数を作らずに、決めた時刻に削除できます。'), ('AWS Config の restricted-ssh ルールに、自動修復を設定する', '違反を検出するとすぐに削除します。2 時間の調査の途中で接続できなくなります。'), ('EventBridge ルールのスケジュールで、2 時間ごとに実行する処理を作成する', '繰り返しの実行です。セキュリティグループのルールを削除するには、Lambda 関数なども必要です。'), ('Systems Manager のメンテナンスウィンドウに、削除の手順を登録する', '決まった時間帯に繰り返す作業の機能です。追加の 2 時間後に 1 回だけ、という指定に向きません。')], '期限に 1 回だけ API を呼び出す処理は、EventBridge Scheduler で作成します。'), ('調査のために 22 番ポートを一時的に開け、プライベートサブネットの EC2 に接続することが多い。受信のポートを開けずに接続し、実行したコマンドの出力も記録したい。どうするか。', [('Session Manager で接続し、セッションのログを S3 か CloudWatch Logs に保存する', '受信のポートも SSH キーも不要です。コマンドの出力を記録できます。'), ('EC2 Instance Connect エンドポイントを経由して、SSH で接続する', 'パブリック IP アドレスは不要になりますが、エンドポイントからの SSH の許可が必要です。コマンドの出力は記録されません。'), ('踏み台サーバーを配置し、社内の IP アドレスだけに 22 番ポートを許可する', '踏み台サーバーと EC2 の両方で、22 番ポートの受信の許可が必要です。'), ('Run Command で、SSH の公開キーを一時的に配布する', '接続には、22 番ポートの受信の許可が必要です。')], '調査の接続には Session Manager を使い、受信のポートを開けません。')])]
SERVICES = [('ssm', 'AWS Systems Manager', 'Run Command と Automation で、設定を段階的に変更する'),
 ('asg', 'Amazon EC2 Auto Scaling', '新しい AMI への入れ替えと、異常なインスタンスの入れ替え'),
 ('config', 'AWS Config', '設定の変更の履歴と関係を記録し、違反を修復する'),
 ('cloudtrail', 'AWS CloudTrail', '設定を変更した人と、呼び出した API を記録する'),
 ('cfn', 'AWS CloudFormation', 'ドリフトを戻し、Hooks で違反を拒否する'),
 ('lambda', 'AWS Lambda', '新しい IP アドレスの一覧を検証し、反映する'),
 ('ram', 'AWS RAM', 'プレフィックスリストを、組織のアカウントに共有する'),
 ('eventbridge', 'Amazon EventBridge Scheduler', '一時的な変更を、期限の時刻に削除する')]
SOURCES = ['https://docs.aws.amazon.com/systems-manager/latest/userguide/send-commands-multiple.html|Systems Manager：多数のノードでのコマンドの実行',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-refresh-overview.html|Auto Scaling：インスタンスの更新',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-refresh-rollback.html|Auto Scaling：インスタンスの更新のロールバック',
 'https://docs.aws.amazon.com/config/latest/developerguide/view-manage-resource.html|AWS Config：リソースの設定と履歴の表示',
 'https://docs.aws.amazon.com/vpc/latest/userguide/managed-prefix-lists.html|Amazon VPC：マネージドプレフィックスリスト',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/drift-aware-change-sets.html|CloudFormation：ドリフト対応の変更セット',
 'https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/guard-hooks-activate-hooks.html|CloudFormation Hooks：Guard Hook の有効化',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html|Auto Scaling：ヘルスチェック',
 'https://docs.aws.amazon.com/scheduler/latest/UserGuide/managing-targets-universal.html|EventBridge Scheduler：ユニバーサルターゲット']
