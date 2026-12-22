# -*- coding: utf-8 -*-
"""DOP-C02 分野5 その2（タスク 5.2：イベントに応じた設定の変更）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-5b', task='5.2', title='設定変更での対応', part_title='分野5 その2', task_ja='イベントに応じて、設定の変更を行う',
 hero=('変更は小さく広げ、', '元に戻せる形で'), hero_sub='AWS Systems Manager・Amazon EC2 Auto Scaling・AWS Config・AWS CloudFormation・Amazon EventBridge Scheduler・AWS Lambda',
 intro='出来事は、取りこぼさずに届くようになりました。次は、それを受けて「設定を変える」番です。みなと商店グループの昨年の障害 41 件のうち、18 件は、障害を直すための変更が広げたものでした。このデッキでは、全台への変更、台の入れ替え、変更の履歴、外からの知らせでの変更、くり返す違反、壊れた台、一時的な変更の終わりを扱います。',
 how_title='変更は、|広げ方・記録・戻し方|で決める',
 how=[('1. 広げる', 'blue', 'ssm:一部に|1% から -> cloudwatch:確かめる|アラーム', ['まず、少しの台にだけ当てます。', '失敗の割合で、自動で止まるようにします。', '台は書き換えるより、入れ替えます。']),
      ('2. 記録する', 'purple', 'config:何が|前と後 -> cloudtrail:だれが|操作', ['いつ、何が、どう変わったかを残します。', '関係するリソースも、一緒に追います。', '正本のコードと、違いがないか確かめます。']),
      ('3. 戻す', 'green', 'lambda:直す|自動 -> eventbridge:終える|期限つき', ['望ましい状態から外れたら、戻します。', '壊れた台は、直さず入れ替えます。', '一時的な変更には、終わりの時刻を付けます。'])],
 how_note='「設定が変わったことを知り、履歴を見たい」は AWS Config、「だれが API を呼んだか」は CloudTrail、「全台に手順を実行する」は Systems Manager、「台を入れ替える」は EC2 Auto Scaling です。',
 goal='変更が原因の障害、年 18 件から 2 件', back='7 の間違いを直した構成',
 zones=[('きっかけ', 'blue', 1, ['④s3:外の会社の一覧|更新の知らせ', '③config:Config|変更の履歴', '⑥alb:ヘルスチェック|壊れた台']),
        ('変える', 'purple', 1, ['④lambda:Lambda|プレフィックスリスト', '①ssm:Systems Manager|少しずつ', '②asg:Auto Scaling|入れ替え']),
        ('保つ', 'green', 1, ['⑦eventbridge:Scheduler|期限で戻す', '⑤cfn:CloudFormation|正本に合わせる', '②cloudwatch:アラーム|悪ければ戻す'])],
 links=['a>d', 'b>e', 'c>f', 'e>h', 'f>i'],
 goal_note='みなと商店グループの設定変更の完成図です。左から、きっかけ、変えるしくみ、保つしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('変える前に、', '戻し方を決めておく'),
 rules=[('全台に、一度に当てない', '割合と、止まる条件を必ず決める'), ('変更の元は 1 つにする', 'コードと自動の修復が、別の値を書くとくり返す'), ('一時的な変更に、終わりを付ける', '人の記憶ではなく、予定で戻す')],
 next='次は「分野5 その3・失敗の原因を調べる」（タスク 5.3）',
 terms={'レート制御': 'Systems Manager で、同時に行う台の数と、止まる失敗の数を決める設定', 'インスタンスリフレッシュ': 'Auto Scaling グループの台を、新しい設定の台に順に入れ替える機能', 'チェックポイント': '入れ替えの途中で、決めた割合で待って確かめる点', '設定項目': 'AWS Config が残す、ある時点のリソースの設定と関係', 'アグリゲータ': '複数のアカウントとリージョンの Config の情報を集める機能', 'プレフィックスリスト': 'IP アドレスの範囲をまとめ、名前で使える一覧', 'ドリフト': 'コードで決めた設定と、実際の設定の違い', '修復アクション': 'Config の違反を直すために実行する、SSM Automation のランブック', '猶予期間': '起動した直後に、ヘルスチェックの失敗を見ない時間', 'ユニバーサルターゲット': 'EventBridge Scheduler から、AWS の API を直接呼ぶ行き先'})
CASES = [
dict(skill='5.2.1 5.2.K1', wrong='全台に一度に当てる', right='少しずつ広げ、失敗で止める',
 need='数百台の設定を、悪い変更なら途中で止まる形で変えたい',
 L=[('ssm', '640 台', '同時に'), ('ci-warn', '設定に誤字', ''), ('ec2', '!全部止まる', '')], Lc=['47 分の停止', '戻すのも全台'],
 R=[('ssm', '① 1 台・5%・25%', ''), ('cloudwatch', 'アラーム', ''), ('ci-check', '自動で止まる', '')], Rc=['影響は最大 1 台', '失敗 2% で中止'],
 prob='時刻の同期の設定を 640 台に一度に当てたところ、誤字で設定が読めなくなり、全店の受注が 47 分間止まった',
 key='「多数の EC2 に、制御しながら変更」→ Run Command の max-concurrency と max-errors ＋ アラーム',
 kw=('失敗が一定の割合を超えたら、残りに実行しない', 'レート制御（同時実行数とエラーのしきい値）', '対象はタグかリソースグループで選ぶ'),
 story='出来事への対応は、流れで動くようになりました。ところが、その「対応」が障害を広げることがあります。時刻のずれを直すため、設定を 640 台に当てた日のことです。1 文字の間違いで、直そうとした 3 台の問題が、640 台の停止になりました。',
 fig=dict(title='|1 台、5%、25%|と広げる',
  groups=[('n', 'Systems Manager', 1, 0, 1, 2), ('sf', '本番の 640 台', 2, 0, 3, 2)],
  nodes=dict(g=('ci-doc', '設定のファイル', 'Git で確認', 0, 1), d=('ssm', 'ドキュメント', '版 12', 1, 0), r=('ssm', 'Run Command', '割合を決める', 1, 1), s=('ci-warn', '中止', '残りは変えない', 1, 2), a=('ec2', '1 台目', '試験用のタグ', 2, 0), b=('ec2', '5%', '32 台', 2, 1), c=('ec2', '残り', '25% ずつ', 2, 2), v=('ci-check', '読めるか確認', '当てる前に', 3, 0), w=('ci-loop', '前の設定', '写しから戻す', 3, 1), z=('ci-list', '台ごとの結果', '', 3, 2), m=('cloudwatch', '受注のアラーム', '', 4, 1), l=('logs', '出力', '', 4, 2)),
  edges=[('g', 'r', 1, ''), ('d', 'r', None, ''), ('r', 'a', None, ''), ('r', 'b', 2, ''), ('r', 'c', None, ''), ('a', 'v', 3, ''), ('b', 'w', None, ''), ('w', 'm', 4, ''), ('r', 's', 5, 'bad'), ('c', 'z', None, ''), ('z', 'l', None, '')],
  steps=['手順は、版のあるドキュメントにします。', '1 台、5%、残りの順に広げます。', '当てる前に、設定が読めるかを確かめます。読めなければ、その台は変えません。', '受注のアラームを見ます。', '失敗が 2% を超えるか、アラームが鳴ったら、残りには当てません。']),
 code=dict(title='|広げる割合と、止まる条件|', sec='AWS CLI ・ AWS Systems Manager Run Command', cap='5% ずつ当て、失敗 2% かアラームで止まるもの', lang='bash',
  src='''# 1. 試験用の 1 台で確かめる
aws ssm send-command \\
  --document-name minato-chrony --document-version 12 \\
  --targets "Key=tag:Ring,Values=canary"

# 2. 本番に、少しずつ広げる
CMD=$(aws ssm send-command \\
  --document-name minato-chrony --document-version 12 \\
  --targets "Key=tag:Env,Values=prod" \\
  --max-concurrency 5% \\
  --max-errors 2% \\
  --alarm-configuration \\
    'IgnorePollAlarmFailure=false,Alarms=[{Name=orders-down}]' \\
  --timeout-seconds 120 \\
  --query Command.CommandId --output text)

# 3. 失敗した台だけを見る
aws ssm list-command-invocations --command-id "$CMD" \\
  --filters key=Status,value=Failed \\
  --query 'CommandInvocations[].[InstanceId,StatusDetails]' ''', marks=[(10, '5%', '同時に実行する台です。書かなければ、50 台ずつです。'), (11, '2%', '失敗がこの割合を超えると、新しい台には送りません。'), (13, 'orders-down', '手順が成功しても、受注が落ちれば止まります。')]),
 table=dict(title='多くの台を変える道具を、|目的|で選ぶ', cols=['道具', '向く場面', '広げ方'], rows=[('Run Command', '今すぐ 1 回', '同時実行数とエラーのしきい値'), ('State Manager', '決めた状態を保つ', '予定と、同じレート制御'), ('Automation', '段のある手順・複数アカウント', 'アカウントごとの割合も'), ('Patch Manager', 'パッチ', 'メンテナンスウィンドウ'), ('インスタンスリフレッシュ', '台ごと入れ替える', '正常な台の割合')], hi=0),
 quiz=[('800 台の EC2 に、設定の変更を実行する。一度に影響を受けるのは 10% までとし、5 台で失敗したら、残りには実行しない。どうするか。',
  [('Run Command で max-concurrency を 10%、max-errors を 4 にし、タグで対象を選ぶ', '4 を超えた 5 台目の失敗で、新しい送信が止まります。'), ('ユーザーデータを書き換えて、全台を再起動する', '一度に全台へ影響し、止まる条件もありません。'), ('Lambda から、800 台に SSH でつなぐ', '割合も失敗の数も、自分で作ることになります。'), ('max-errors を指定せず、実行した後に失敗の台を数える', '悪い変更が、全台に届きます。')]),
  ('Run Command を実行したが、対象の 640 台のうち 12 台だけが、結果に出てこない。タグは正しい。最初に何を確かめるか。',
  [('SSM Agent が動いているか、インスタンスの権限と、Systems Manager への通信の経路', 'マネージドノードとしてつながっていない台には、送られません。'), ('max-concurrency の値', '順番の問題で、最後には全部に送られます。'), ('SSH の鍵', 'Run Command は、SSH を使いません。'), ('ドキュメントの版', '全台で同じ版を使うので、12 台だけの理由になりません。')])]),

dict(skill='5.2.1 5.2.K1', wrong='動いている台を書き換える', right='新しい型の台に入れ替える',
 need='起動の設定の変更を、動いている台にも、止めずに安全に届けたい',
 L=[('asg', '型だけ変更', ''), ('ec2', '古い台 26', ''), ('ec2', '新しい台 4', '')], Lc=['2 種類が 3 週間', '増えた台だけ失敗'],
 R=[('asg', '② 順に入れ替え', ''), ('cloudwatch', '10% で確認', ''), ('ci-loop', '自動で戻す', '')], Rc=['38 分で全台', '悪ければ元の版'],
 prob='起動テンプレートだけを変えたため、古い 26 台と新しい 4 台が 3 週間混ざり、増えた台だけで決済が失敗した',
 key='「起動テンプレートの変更を、今の台にも」→ インスタンスリフレッシュ（チェックポイント・自動ロールバック）',
 kw=('入れ替え中にアラームが鳴ったら、前の版に戻す', 'インスタンスリフレッシュの AutoRollback と、アラームの指定', '版は番号で指定。$Latest では戻せない'),
 story='変更は、少しずつ広げるようになりました。次は、台そのものの変更です。起動テンプレートの AMI を新しくして、作業は終わったはずでした。3 週間後、昼の混雑で増えた台だけで決済が失敗します。新しい AMI の台は、そのとき初めて使われたのでした。',
 fig=dict(title='|10%、50%|で待って確かめる',
  groups=[('sf', 'Auto Scaling グループ（30 台）', 1, 0, 3, 2)],
  nodes=dict(t=('ec2', '起動テンプレート', '版 41 → 42', 0, 1), r=('asg', '入れ替えの開始', '', 1, 1), a=('ec2', '3 台', '10%', 2, 0), b=('ec2', '15 台', '50%', 2, 1), c=('ec2', '30 台', '100%', 2, 2), w1=('ci-loop', '10 分待つ', '', 3, 0), w2=('ci-loop', '10 分待つ', '', 3, 1), w3=('ci-check', '15 分見守る', '完了の前に', 3, 2), m=('cloudwatch', '決済の失敗', 'アラーム', 4, 0), x=('ci-loop', '版 41 に戻す', '自動', 4, 1), e=('eventbridge', '進み具合', '知らせ', 1, 2), h=('alb', 'ヘルスチェック', '', 1, 0)),
  edges=[('t', 'r', 1, ''), ('h', 'r', None, ''), ('r', 'a', 2, ''), ('r', 'b', None, ''), ('r', 'c', None, ''), ('a', 'w1', None, ''), ('w1', 'm', 3, ''), ('b', 'w2', None, ''), ('m', 'x', 4, 'bad'), ('c', 'w3', 5, ''), ('r', 'e', None, '')],
  steps=['起動テンプレートの新しい版を、番号で指定します。', '新しい台を先に起動してから、古い台を外します。', '10% と 50% で待ち、決済のアラームを見ます。', '鳴ったら、入れ替えた台を、自動で版 41 に戻します。', '全部替わった後も 15 分見守ってから、完了にします。']),
 code=dict(title='|待つ点と、戻る条件|を書く', sec='AWS CLI ・ EC2 Auto Scaling（refresh.json）', cap='先に起動し、アラームで元に戻る入れ替え', lang='json',
  src='''{
  "AutoScalingGroupName": "checkout",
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
      "Alarms": [ "checkout-failures" ] }
  }
}''', marks=[(6, '42', '番号で書きます。$Latest では、自動で戻せません。'), (8, '100', '先に新しい台を起動するので、処理できる量は減りません。'), (15, 'AutoRollback', '失敗かアラームで、前の設定に戻します。')], note='aws autoscaling start-instance-refresh --cli-input-json file://refresh.json で始めます。'),
 table=dict(title='台に変更を届ける方法を、|変えるもの|で選ぶ', cols=['方法', '向く場面', '注意'], rows=[('インスタンスリフレッシュ', 'AMI・種類・ユーザーデータ', 'ユーザーデータだけの変更は、同じ台を飛ばす設定に注意'), ('ルートボリュームの置き換え', 'IP やデータを残して OS を替える', '条件あり。ロードバランサーは非対応'), ('最大の寿命', '定期的に新しくする', '最短 1 日'), ('CodeDeploy', 'アプリだけの変更', '台は同じ'), ('CloudFormation の UpdatePolicy', 'スタックの更新と一緒に', 'リフレッシュも指定可（2026-07）')], hi=0),
 quiz=[('Auto Scaling グループの起動テンプレートを新しい AMI の版にした。動いている台にも適用したい。処理できる量は減らさず、エラーが増えたら自動で元に戻したい。どうするか。',
  [('インスタンスリフレッシュを、正常な台の最小を 100%、自動ロールバックとアラームを有効にして始める', '先に起動して入れ替え、アラームで戻ります。'), ('希望する台数を 0 にしてから、元に戻す', 'その間、サービスが止まります。'), ('起動テンプレートを変えたので、待てばよい', '動いている台は、変わりません。'), ('全台に Run Command で OS の更新をする', 'AMI と違う状態になり、次に増えた台と合いません。')]),
  ('インスタンスリフレッシュで自動ロールバックを有効にしたところ、始められない。起動テンプレートの版は $Latest と指定していた。どうするか。',
  [('版を、番号で指定する', '戻り先が決まらないので、$Latest と $Default は使えません。'), ('チェックポイントを外す', 'チェックポイントは、理由ではありません。'), ('ヘルスチェックの猶予期間を延ばす', '始める条件とは、関係しません。'), ('グループの最大の台数を減らす', '入れ替えの余裕が、かえって減ります。')])]),

dict(skill='5.2.K2', wrong='今の設定だけを見る', right='変更の前と後を並べて追う',
 need='「いつから、何が違うのか」を、関係するリソースまで、すぐに調べたい',
 L=[('ec2', '今の設定', ''), ('users', '心当たりを聞く', '9 人'), ('ci-warn', 'だれも覚えていない', '')], Lc=['原因まで 5 時間', '前の値が不明'],
 R=[('config', '③ 時間の順の履歴', ''), ('ci-split', '関係', ''), ('cloudtrail', 'だれが', '')], Rc=['原因まで 6 分', '前の値にすぐ戻せる'],
 prob='在庫への接続が突然できなくなったが、前の設定が分からず、9 人に聞いて回り、原因を見つけるまで 5 時間かかった',
 key='「リソースの設定が、過去にどう変わったか」→ AWS Config の設定項目と時間の順の表示',
 kw=('全アカウントの今の設定を、条件で一覧にしたい', 'Config のアグリゲータと高度なクエリ', 'Config は「何が」、CloudTrail は「だれが」'),
 story='台の入れ替えも、安全になりました。ある朝、在庫への接続ができなくなります。今の設定を見ても、おかしいところは分かりません。「昨日と何が違うのか」。答えられる人を探して、9 人に聞いて回りました。',
 fig=dict(title='|変わった時刻|から、関係をたどる',
  groups=[('acct', '監査のアカウント', 1, 0, 3, 2)],
  nodes=dict(r=('ec2', '各アカウントの設定', '65 アカウント', 0, 1), a=('config', 'アグリゲータ', '組織の全部', 1, 1), t=('ci-list', '時間の順の履歴', '前と後', 2, 1), q=('ci-search', '高度なクエリ', '今の全部', 2, 0), e=('ci-split', '関係', '台・SG・サブネット', 2, 2), c=('cloudtrail', '呼んだ人', 'API の記録', 3, 1), g=('sg', '変わった SG', '7 時 12 分', 3, 2), l=('ci-doc', '一覧', '', 3, 0), f=('ci-loop', '前の値に戻す', '', 4, 1), n=('eventbridge', '変更の知らせ', '大事な型だけ', 1, 0), s=('s3', '長い保存', '7 年', 1, 2), w=('ci-branch', '変更の依頼', 'Git', 4, 2)),
  edges=[('r', 'a', 1, ''), ('a', 't', 2, ''), ('a', 'q', None, ''), ('q', 'l', None, ''), ('a', 'e', None, ''), ('e', 'g', 3, ''), ('t', 'c', 4, ''), ('c', 'f', 5, ''), ('a', 's', None, ''), ('g', 'w', None, '')],
  steps=['全アカウントの設定を、1 つのアカウントで見られるようにします。', '接続できない台の、時間の順の履歴を開きます。', '台そのものは同じでも、関係する SG が 7 時 12 分に変わっていました。', '同じ時刻の API の記録から、呼んだ人と道具を調べます。', '前の値が残っているので、すぐに戻せます。']),
 code=dict(title='|前と後|を、並べて取り出す', sec='AWS CLI ・ AWS Config', cap='SG の直前の設定と、使っている台を調べるもの', lang='bash',
  src='''# 1. 今の設定と、1 つ前の設定を並べる
aws configservice get-resource-config-history \\
  --resource-type AWS::EC2::SecurityGroup \\
  --resource-id sg-0stock01 --limit 2 \\
  --query 'configurationItems[].{
     time: configurationItemCaptureTime,
     conf: configuration}'

# 2. 組織の全部から、この SG を使う台を探す
aws configservice select-aggregate-resource-config \\
  --configuration-aggregator-name org \\
  --expression "SELECT accountId, awsRegion, resourceId
     WHERE resourceType = 'AWS::EC2::Instance'
     AND relationships.resourceId = 'sg-0stock01'"

# 3. 同じころに、だれが変えたか
aws cloudtrail lookup-events \\
  --lookup-attributes \\
    AttributeKey=ResourceName,AttributeValue=sg-0stock01 \\
  --start-time 2026-12-22T07:00:00Z --max-results 10''', marks=[(4, 'limit 2', '新しい順に返るので、2 件で前と後が比べられます。'), (14, 'relationships', '設定だけでなく、つながりでも探せます。'), (17, 'lookup-events', '過去 90 日の管理イベントです。古いものは、証跡の S3 を調べます。')]),
 table=dict(title='「変わった」を調べる場所を、|問い|で分ける', cols=['問い', '見る場所', '分からないこと'], rows=[('何が、どう変わったか', 'Config の設定項目', '呼んだ人の細かい情報'), ('だれが、何を呼んだか', 'CloudTrail', '変更の後の全体の姿'), ('コードと違うか', 'CloudFormation のドリフト検出', 'いつ変わったか'), ('決まりに合うか', 'Config ルール', '決めていないこと'), ('サーバーの中のソフト', 'Systems Manager インベントリ', 'AWS の側の設定')], hi=0),
 quiz=[('昨日まで動いていた EC2 に、つながらない。インスタンスと、関係するセキュリティグループが、いつ、どう変わったかを、前の値と一緒に見たい。どうするか。',
  [('AWS Config の、リソースの時間の順の表示で、設定と関係の変化を見る', '前と後の値と、関係するリソースの変化が並びます。'), ('Trusted Advisor を見る', '改善の候補で、変更の履歴は出ません。'), ('VPC フローログを見る', '通信の結果で、設定の前の値は分かりません。'), ('CloudWatch の CPU のグラフを見る', '数値だけで、設定の変化は分かりません。')]),
  ('65 アカウントで、暗号化していない EBS ボリュームを一覧にしたい。Config は、全アカウントで有効である。いちばん手間が少ない方法はどれか。',
  [('組織のアグリゲータを作り、高度なクエリで条件を指定して調べる', '1 つのアカウントから、SQL の形で調べられます。'), ('各アカウントに入り、画面で確かめる', '65 回のくり返しになります。'), ('CloudTrail から、CreateVolume を全部探す', '今あるかどうかは、分かりません。'), ('各アカウントに Lambda を置き、DescribeVolumes を呼ぶ', '動きますが、作りと権限の管理が増えます。')])]),

dict(skill='5.2.2', wrong='外の変更を人が写す', right='知らせを受けて、1 か所を変える',
 need='外の会社の IP アドレスが変わったとき、必要な通信の許可を、全部の場所で変えたい',
 L=[('ci-chat', 'メール', ''), ('users', '手で写す', '84 か所'), ('ci-warn', '3 か所の漏れ', '')], Lc=['決済が 2 時間失敗', '古い許可も残る'],
 R=[('s3', '④ 一覧の更新', ''), ('lambda', '確かめて反映', ''), ('ec2', '1 つの一覧', '')], Rc=['84 か所が 1 か所に', '前の版に戻せる'],
 prob='決済の会社の IP アドレスが変わり、84 個のセキュリティグループを手で直したが、3 か所が漏れ、決済が 2 時間失敗した',
 key='「多くの SG で、同じ IP の一覧を使う」→ カスタマーマネージドプレフィックスリスト（RAM で共有）',
 kw=('S3・CloudFront などの IP の範囲を許可したい', 'AWS マネージドプレフィックスリスト', '自分の一覧は、カスタマーマネージド'),
 story='自分たちの変更は、追えるようになりました。では、外の会社の変更はどうでしょう。決済の会社から「接続元の IP アドレスが変わります」とメールが来ます。84 個のセキュリティグループを、3 人で手分けして直しました。そして、3 か所が漏れました。',
 fig=dict(title='一覧を|1 つ|にして、参照する',
  groups=[('acct', 'ネットワークのアカウント', 1, 0, 3, 2)],
  nodes=dict(p=('ci-doc', '決済の会社の一覧', '署名つき', 0, 1), s=('s3', '受け取り', '', 1, 1), l=('lambda', '確かめる', '数・範囲・署名', 2, 1), x=('ci-warn', 'おかしい一覧', '人に知らせる', 2, 2), h=('ci-check', '大きな変更', '承認を待つ', 2, 0), f=('ec2', 'プレフィックスリスト', '版 17 → 18', 3, 1), v=('ci-loop', '前の版', '戻せる', 3, 2), r=('ram', '組織に共有', '', 3, 0), g1=('sg', 'SG 84 個', '名前で参照', 4, 0), g2=('subnet', 'ルートテーブル', '', 4, 1), g3=('nfw', 'ファイアウォール', '', 4, 2)),
  edges=[('p', 's', 1, ''), ('s', 'l', 2, ''), ('l', 'x', 3, 'bad'), ('l', 'h', None, ''), ('l', 'f', 4, ''), ('f', 'v', None, ''), ('f', 'r', None, ''), ('r', 'g1', 5, ''), ('f', 'g2', None, ''), ('f', 'g3', None, '')],
  steps=['決済の会社が出す一覧を、受け取ります。', '新しいファイルが届いたら、すぐに動きます。', '署名がない、空である、範囲が広すぎるときは、反映せずに人に知らせます。', '問題がなければ、プレフィックスリストの新しい版を作ります。', '参照している全部の場所が、同時に変わります。']),
 code=dict(title='|確かめてから|、1 か所を変える', sec='Python ・ S3 のイベントから呼ぶ Lambda', cap='広すぎる範囲を断り、差だけを反映するもの', lang='python',
  src='''import boto3, ipaddress, json, os
ec2, s3 = boto3.client("ec2"), boto3.client("s3")
PL = os.environ["PREFIX_LIST_ID"]

def handler(event, context):
    d = event["detail"]
    body = s3.get_object(Bucket=d["bucket"]["name"],
                         Key=d["object"]["key"])["Body"].read()
    want = {str(ipaddress.ip_network(c)) for c in json.loads(body)}
    if not want or any(int(c.split("/")[1]) < 24 for c in want):
        raise ValueError("空か、広すぎる範囲がある")
    now = {e["Cidr"] for e in
        ec2.get_managed_prefix_list_entries(PrefixListId=PL)["Entries"]}
    add, drop = want - now, now - want
    if add or drop:
        r = ec2.describe_managed_prefix_lists(PrefixListIds=[PL])
        ver = r["PrefixLists"][0]["Version"]
        ec2.modify_managed_prefix_list(
            PrefixListId=PL, CurrentVersion=ver,
            AddEntries=[{"Cidr": c} for c in add],
            RemoveEntries=[{"Cidr": c} for c in drop])''', marks=[(10, '24', '一覧が壊れていても、広い範囲を許可しません。'), (15, 'add or drop', '同じ内容が 2 回届いたら、何もしません。'), (20, 'CurrentVersion', '同時に変えた人がいれば、失敗します。上書きを防ぎます。')]),
 table=dict(title='出来事と、|変えるもの|を結び付ける', cols=['出来事', '受け取り方', '変えるもの'], rows=[('外の会社の IP の変更', 'S3 のイベント', 'プレフィックスリスト'), ('AWS の IP の範囲の変更', 'SNS の AmazonIpSpaceChanged', '外の会社に渡す一覧'), ('新しい VPC', 'CloudTrail の CreateVpc', 'フローログ・関連付け'), ('スポットの中断の予告', 'EC2 のイベント', '台を外して、先に増やす'), ('設定の値の変更', 'Parameter Store のイベント', 'アプリの読み直し')], hi=0),
 quiz=[('同じ 30 個の外部の IP の範囲を、組織の 90 個のセキュリティグループで許可している。範囲は毎月変わる。変更の手間と漏れを減らしたい。どうするか。',
  [('カスタマーマネージドプレフィックスリストを作り、AWS RAM で共有して、セキュリティグループから参照する', '1 か所の変更が、全部に届きます。'), ('90 個を順に直すスクリプトを、毎月手で動かす', '途中の失敗と、新しい SG の漏れが残ります。'), ('0.0.0.0/0 を許可する', 'だれでもつながります。'), ('NAT ゲートウェイの Elastic IP を増やす', '相手の IP の変更とは、関係しません。')]),
  ('プレフィックスリスト（最大の項目数 60）を参照するルールを、セキュリティグループに足そうとしたら、ルールの数の上限で失敗した。実際の項目は 12 個である。理由はどれか。',
  [('参照すると、最大の項目数の 60 が、ルールの数として数えられる', '実際の 12 ではなく、最大の数で数えます。必要な大きさに決めます。'), ('プレフィックスリストは、SG から参照できない', '参照できます。'), ('RAM で共有したリストは、数えられない', '共有したものも、数えられます。'), ('項目が 10 個を超えると、使えない', 'そのような制限はありません。')])]),

dict(skill='5.2.3 5.2.1', wrong='違反を何度も直し続ける', right='変更の元を見つけて直す',
 need='自動で直しても、また違反に戻る設定を、根本から止めたい',
 L=[('cfn', '古いテンプレート', ''), ('config', '!直す', '月 412 回'), ('ci-loop', 'また戻る', '')], Lc=['直す側と戻す側', '7 分だけ公開'],
 R=[('ci-search', '⑤ 元を特定', ''), ('cfn', 'テンプレートを直す', ''), ('config', '作る前に断る', '')], Rc=['同じ違反 0 回', '修復は最後の守り'],
 prob='自動の修復が公開のバケットを月 412 回閉じていたが、毎晩の公開が古いテンプレートでまた開け、毎回 7 分間公開されていた',
 key='「修復した設定が、また戻る」→ CloudTrail で変えた元を調べ、IaC の正本を直す ＋ 作る前の検査',
 kw=('スタックの外で変わった設定を、テンプレートに合わせたい', 'ドリフトの検出と、ドリフトを考慮した変更セット', '自動の修復と IaC が、違う値を書かないようにする'),
 story='外の変更にも、すぐに合わせられるようになりました。違反の自動の修復も、毎日動いています。成功の数は月 412 回です。よい数字に見えましたが、同じ 14 個のバケットが、毎晩開いては閉じていました。直す側と、戻す側が、戦っていたのです。',
 fig=dict(title='|直した回数|から、元を探す',
  groups=[('n', '起きていたこと', 0, 0, 1, 2), ('n', '直し方', 2, 0, 4, 2)],
  nodes=dict(p=('codepipeline', '毎晩の公開', '古い値', 0, 0), b=('s3', '14 個のバケット', '開いて閉じる', 0, 1), r=('config', '自動の修復', '月 412 回', 0, 2), c=('ci-list', '回数の集計', '同じ物が 3 回', 1, 1), w=('cloudtrail', '変えた役割', '公開の役割', 2, 1), t=('cfn', 'テンプレート', '正本を直す', 3, 1), g=('codebuild', '公開の前の検査', 'Guard', 3, 0), h=('cfn', 'フック', '作る前に断る', 4, 0), d=('cfn', 'ドリフトの検出', '毎日', 3, 2), v=('ci-check', '違いを戻す変更', '承認', 4, 2), z=('config', '最後の守り', '月 0〜2 回', 4, 1), o=('orgs', '組織の禁止', '公開の設定', 2, 0)),
  edges=[('p', 'b', None, 'bad'), ('r', 'b', None, ''), ('b', 'c', 1, ''), ('c', 'w', 2, ''), ('w', 't', 3, ''), ('t', 'g', 4, ''), ('g', 'h', None, ''), ('t', 'd', None, ''), ('d', 'v', 5, ''), ('t', 'z', None, ''), ('o', 'w', None, 'dash')],
  steps=['修復の成功の数ではなく、同じ物を何回直したかを数えます。', 'CloudTrail で、開けている役割を調べます。', '元の値を書いているテンプレートを直します。', '公開の前と、作る前にも検査し、同じ値が入らないようにします。', '毎日、コードと実際の違いを調べ、承認して合わせます。']),
 code=dict(title='|違いを見つけ、正本に戻す|', sec='AWS CLI ・ AWS CloudFormation', cap='ドリフトを調べ、テンプレートの値に合わせるもの', lang='bash',
  src='''# 1. コードと実際の違いを調べる
ID=$(aws cloudformation detect-stack-drift \\
  --stack-name media-prod --query StackDriftDetectionId \\
  --output text)
aws cloudformation describe-stack-drift-detection-status \\
  --stack-drift-detection-id "$ID"

# 2. 違う所だけを見る
aws cloudformation describe-stack-resource-drifts \\
  --stack-name media-prod \\
  --stack-resource-drift-status-filters MODIFIED DELETED

# 3. 違いも含めて、正本に戻す変更セットを作る
aws cloudformation create-change-set \\
  --stack-name media-prod --change-set-name fix-drift \\
  --template-body file://media.yaml \\
  --deployment-mode REVERT_DRIFT
aws cloudformation describe-change-set \\
  --stack-name media-prod --change-set-name fix-drift''', marks=[(6, 'id', '調べ終わるまで、状態を確かめます。すぐには出ません。'), (11, 'MODIFIED', '違いのあるものだけを出します。'), (17, 'REVERT_DRIFT', '実際の状態とも比べます。ふつうの変更セットは、前のテンプレートとだけ比べます。')]),
 table=dict(title='望ましくない状態の直し方を、|理由|で選ぶ', cols=['理由', '直し方', '次からの防ぎ方'], rows=[('人が画面で変えた', 'ドリフトを戻す', '本番の変更の権限をしぼる'), ('テンプレートの値が古い', '正本を直して公開', '公開の前の検査・フック'), ('2 つの自動化が争う', '担当を 1 つに決める', 'タグで管理の元を示す'), ('正しい例外である', '例外を期限つきで登録', '理由と見直しの日'), ('修復が失敗する', '役割の権限と依存を直す', '失敗を通知')], hi=1),
 quiz=[('Config の自動の修復が、同じセキュリティグループのルールを毎日削除している。翌朝には、また同じルールがある。どう直すか。',
  [('CloudTrail でルールを足している役割を調べ、その元のテンプレートや処理を直す', 'くり返しの元がなくなります。'), ('修復の再試行の回数を増やす', '修復は成功しています。元が残ります。'), ('Config ルールを無効にする', '違反が、見えなくなるだけです。'), ('Config の評価を、1 時間ごとにする', '開いている時間が、かえって延びることもあります。')]),
  ('CloudFormation で作ったリソースの設定を、障害のときに手で変えた。テンプレートは変えずに、手の変更を元に戻したい。ふつうの更新では「変更なし」になる。どうするか。',
  [('ドリフトを考慮した変更セット（REVERT_DRIFT）を作り、内容を確かめて実行する', '実際の状態との違いも、変更として扱います。'), ('スタックを消して、作り直す', 'データが失われ、停止します。'), ('スタックのポリシーを変える', '更新を防ぐもので、違いは戻りません。'), ('同じテンプレートで、もう一度更新する', '前のテンプレートと同じなので、変更なしのままです。')])]),

dict(skill='5.2.3 5.2.K1', wrong='壊れた台を起こして直す', right='壊れ方ごとに自動で入れ替える',
 need='壊れた台に気付き、人が入らなくても、正しい台に戻るようにしたい',
 L=[('ec2', '電源は入っている', ''), ('asg', '!正常と判断', ''), ('ci-warn', '応答なし', '')], Lc=['EC2 の検査だけ', '2 時間エラー'],
 R=[('alb', '⑥ 応答で判断', ''), ('asg', '入れ替え', ''), ('ec2', '1 台物は復旧', '')], Rc=['4 分で元どおり', '証拠も残る'],
 prob='アプリが応答しない台を、Auto Scaling が「正常」と判断して残し、要求の 8 分の 1 が 2 時間失敗し続けた',
 key='「アプリが止まっても、台が入れ替わらない」→ Auto Scaling で ELB のヘルスチェックを有効にする',
 kw=('Auto Scaling を使えない 1 台の EC2 を、ハードの故障から戻す', 'EC2 の自動復旧（簡易自動復旧か、CloudWatch アラームの recover）', '起動の直後に終了をくり返すなら、猶予期間を延ばす'),
 story='同じ違反は、くり返さなくなりました。次は、「台が壊れた」という望ましくない状態です。昼の 2 時間、要求の 8 回に 1 回が失敗しました。8 台のうち 1 台で、アプリが固まっていたのです。電源は入っていたので、Auto Scaling は、その台を正常と見ていました。',
 fig=dict(title='|壊れ方|に合わせて、戻し方を変える',
  groups=[('vpc', 'アプリの VPC', 0, 0, 3, 2)],
  nodes=dict(a=('ec2', '応答しない', 'アプリの固まり', 0, 0), b=('ebs', '読み書きできない', 'EBS の障害', 0, 1), c=('ec2', '1 台だけの機械', 'ハードの故障', 0, 2), h1=('alb', 'ELB の検査', '3 回失敗', 1, 0), h2=('ebs', 'EBS の検査', '', 1, 1), h3=('ec2', 'システムの検査', '', 1, 2), g=('asg', 'Auto Scaling', '入れ替える', 2, 0), k=('ci-loop', '終了の前に待つ', '証拠を集める', 3, 0), r=('ec2', '自動の復旧', '同じ ID・IP', 2, 2), n=('ec2', '新しい台', '', 3, 1), s=('s3', 'ログの写し', '', 4, 0), m=('cloudwatch', '入れ替えの数', '多ければ通知', 4, 1), v=('ci-check', '同じ設定で再開', '', 3, 2)),
  edges=[('a', 'h1', 1, ''), ('b', 'h2', None, ''), ('c', 'h3', None, ''), ('h1', 'g', 2, ''), ('h2', 'g', None, ''), ('g', 'k', None, ''), ('k', 's', 3, ''), ('g', 'n', None, ''), ('n', 'm', 5, ''), ('h3', 'r', 4, ''), ('r', 'v', None, '')],
  steps=['応答・ディスク・ハードを、別々に見ます。', 'Auto Scaling が、応答とディスクの検査も使うようにします。', '終了の前に少し待ち、ログを写します。後で原因を調べられます。', '1 台だけの機械は、同じ ID と IP のまま、別のハードで再開します。', '入れ替えが続くなら、アプリの問題です。数を監視します。']),
 code=dict(title='|3 つの検査|を、判断に使う', sec='AWS CloudFormation ・ EC2 Auto Scaling', cap='応答とディスクで判断し、証拠を集めてから終えるもの', lang='yaml',
  src='''Checkout:
  Type: AWS::AutoScaling::AutoScalingGroup
  Properties:
    MinSize: "8"
    MaxSize: "30"
    VPCZoneIdentifier: !Ref Subnets
    TargetGroupARNs: [ !Ref WebTargets ]
    HealthCheckType: ELB,EBS
    HealthCheckGracePeriod: 180
    LaunchTemplate:
      LaunchTemplateId: !Ref Template
      Version: !GetAtt Template.LatestVersionNumber
KeepEvidence:
  Type: AWS::AutoScaling::LifecycleHook
  Properties:
    AutoScalingGroupName: !Ref Checkout
    LifecycleTransition: autoscaling:EC2_INSTANCE_TERMINATING
    HeartbeatTimeout: 300
    DefaultResult: CONTINUE''', marks=[(8, 'ELB', 'EC2 の検査は、いつも有効です。ここに足した検査の失敗でも、入れ替えます。'), (9, '180', '起動に要る時間より長くします。短いと、起動の途中で終了をくり返します。'), (18, '300', 'この間に、ログとメモリの情報を S3 に写します。')]),
 table=dict(title='壊れ方と、|自動の戻し方|', cols=['壊れ方', '分かる検査', '戻し方'], rows=[('アプリが応答しない', 'ELB のヘルスチェック', 'Auto Scaling が入れ替え'), ('ハードの故障', 'システムのステータスチェック', '自動の復旧（同じ ID）'), ('OS の問題', 'インスタンスのステータスチェック', '再起動のアラーム・入れ替え'), ('EBS に届かない', 'アタッチ済み EBS のチェック', '入れ替え'), ('自分だけが分かる問題', 'set-instance-health', '自分の検査で異常と知らせる')], hi=0),
 quiz=[('ALB の背後の Auto Scaling グループで、ターゲットグループは台を unhealthy と示すのに、台が入れ替わらない。どうするか。',
  [('Auto Scaling グループのヘルスチェックに、ELB を追加する', '標準では、EC2 のステータスチェックだけで判断します。'), ('ALB のヘルスチェックの間隔を短くする', '判断に使われていないので、入れ替わりません。'), ('希望する台数を 1 つ増やす', '悪い台が、残ります。'), ('ターゲットグループの登録解除の遅延を延ばす', '外すときの待ち時間で、入れ替えとは関係しません。')]),
  ('Auto Scaling グループの新しい台が、起動の 1 分後に「ELB のヘルスチェックの失敗」で終了し、これをくり返す。アプリの起動には 3 分かかる。どうするか。',
  [('ヘルスチェックの猶予期間を、起動の時間より長くする', '起動が終わる前の失敗を、判断に使わなくなります。'), ('最大の台数を増やす', '同じ失敗の台が、増えます。'), ('ELB のヘルスチェックを外す', '固まった台が、残るようになります。'), ('スケールインの保護を付ける', '異常と判断された台の入れ替えは、防げません。')])]),

dict(skill='5.2.2 5.2.3', wrong='一時的な変更を後で戻す', right='終わりの時刻を付けて変える',
 need='緊急の変更は速く行い、終わったら、忘れずに必ず元に戻したい',
 L=[('sg', '調査で開けた', ''), ('users', '「後で戻す」', ''), ('ci-warn', '8 か月開いたまま', '')], Lc=['一時的な変更 37 件', '記録はチャットだけ'],
 R=[('ci-check', '⑦ 理由と期限', ''), ('eventbridge', '時刻に戻す', ''), ('config', '残りを確認', '')], Rc=['残り 0 件', '開く時間は 2 時間'],
 prob='障害の調査のために「少しだけ」開けた通信の許可が 37 件残り、うち 1 件は 8 か月間、外から管理の画面に入れた',
 key='「決めた時刻に 1 回だけ、API を呼ぶ」→ EventBridge Scheduler の 1 回だけのスケジュール',
 kw=('Lambda を書かずに、時刻で AWS の API を呼びたい', 'EventBridge Scheduler のユニバーサルターゲット', '終わった予定は、ActionAfterCompletion で自動で消す'),
 story='壊れた台は、自分で入れ替わるようになりました。最後は、人が急いで行う変更です。半年分の「一時的な変更」を調べると、37 件が残っていました。どれも、チャットに「後で戻します」と書いてあります。書いた人に、悪気はありませんでした。',
 fig=dict(title='|開けるときに、閉じる予定も作る|',
  groups=[('n', '緊急の変更の手順', 1, 0, 3, 2)],
  nodes=dict(u=('users', '当番', '理由・時間', 0, 1), a=('ssm', 'Automation', '決めた変更だけ', 1, 1), l=('ci-check', '2 時間まで', 'それ以上は承認', 1, 0), g=('sg', '通信を開ける', '相手は 1 つ', 2, 1), s=('eventbridge', '閉じる予定', '一緒に作る', 2, 0), t=('ci-file', '記録', 'チケット', 2, 2), c=('sg', '閉じる', '時刻になったら', 3, 0), f=('sqs', '失敗の置き場', '当番を呼ぶ', 4, 0), v=('config', '残っていないか', '毎日', 3, 1), m=('ci-list', '週の一覧', '', 4, 1), w=('ci-branch', '続ける変更', 'コードにする', 3, 2)),
  edges=[('u', 'a', 1, ''), ('l', 'a', None, ''), ('a', 's', 2, ''), ('a', 'g', 3, ''), ('a', 't', None, ''), ('s', 'c', 4, ''), ('c', 'f', None, ''), ('g', 'v', None, ''), ('v', 'm', 5, ''), ('t', 'w', None, '')],
  steps=['理由と、開けておく時間を入れます。変えられるものは、手順で決めておきます。', '開けるのと一緒に、閉じる予定を作ります。予定が作れなければ、すぐに閉じます。', '相手の 1 つの IP アドレスだけに開けます。', '時刻になったら、人がいなくても閉じます。失敗したら、当番を呼びます。', '毎日、残りがないかを調べます。続ける必要があれば、コードにします。']),
 code=dict(title='|2 時間後に閉じる|予定を作る', sec='AWS CLI ・ Amazon EventBridge Scheduler', cap='1 回だけ API を呼び、終わったら自分も消える予定', lang='bash',
  src='''END=$(date -u -d '+2 hours' +%Y-%m-%dT%H:%M:%S)
cat > target.json <<JSON
{ "Arn":
    "arn:aws:scheduler:::aws-sdk:ec2:revokeSecurityGroupIngress",
  "RoleArn": "$ROLE_ARN",
  "Input": "{\\"GroupId\\":\\"$SG_ID\\",
    \\"SecurityGroupRuleIds\\":[\\"$RULE_ID\\"]}",
  "RetryPolicy": { "MaximumRetryAttempts": 20 },
  "DeadLetterConfig": { "Arn": "$DLQ_ARN" } }
JSON
aws scheduler create-schedule \\
  --name "close-$RULE_ID" --group-name temp-access \\
  --schedule-expression "at($END)" \\
  --flexible-time-window Mode=OFF \\
  --action-after-completion DELETE \\
  --target file://target.json''', marks=[(4, 'aws-sdk', '関数を書かずに、API を直接呼びます。'), (9, 'Dead', '閉じられなかったときに残り、当番に知らせます。'), (13, 'at(', '1 回だけの時刻です。時間帯を決めなければ、UTC です。')], note='ルールの ID は、開けたときの返事に入ります。Input は、見やすいように改行しています（実際は 1 行で書きます）。'),
 table=dict(title='一時的なものの終わらせ方を、|種類|で決める', cols=['一時的なもの', '終わらせ方', '残りの見つけ方'], rows=[('通信の許可', 'Scheduler で規則を消す', 'Config ルール'), ('人の強い権限', '一時的な権限の割り当て・短いセッション', 'アクセスの見直し'), ('EC2 への接続', 'Session Manager（開けない）', 'セッションの記録'), ('検証の環境', '期限のタグと、毎晩の削除', '費用の一覧'), ('アラームの停止', 'ミュートルールの終わりの時刻', '停止中の一覧')], hi=0),
 quiz=[('障害の調査のとき、セキュリティグループのルールを一時的に足す。2 時間後に、必ず消したい。コードの管理は増やしたくない。どうするか。',
  [('EventBridge Scheduler で、2 時間後に 1 回、EC2 の API を直接呼ぶ予定を作る', '関数を書かずに、決めた時刻に消せます。'), ('チャットで、2 時間後に知らせてもらう', '人が忘れたら、残ります。'), ('Lambda を起動し、2 時間 sleep する', '今の実行時間の上限を超えます。'), ('Config ルールの評価を、待つ', '見つけるだけで、時刻どおりには消えません。')]),
  ('調査のために、22 番ポートを開けて EC2 に入ることが多い。開けること自体を、なくしたい。操作の記録も残す。どうするか。',
  [('Systems Manager の Session Manager で接続し、記録を S3 か CloudWatch Logs に残す', '受信のポートも、鍵も要りません。'), ('ポートの番号を 2222 に変える', '開いていることに、変わりはありません。'), ('全員で、1 つの鍵を共有する', 'だれの操作か、分からなくなります。'), ('ネットワーク ACL で、全部を許可する', '守りが、弱くなります。')])])]
SERVICES = [('ssm', 'AWS Systems Manager', '多くの台を、割合を決めて変える'), ('asg', 'Amazon EC2 Auto Scaling', '台の入れ替えと、壊れた台の交換'), ('config', 'AWS Config', '設定の履歴・関係・決まり'), ('cloudtrail', 'AWS CloudTrail', 'だれが変えたか'), ('cfn', 'AWS CloudFormation', '正本と、実際の違い'), ('lambda', 'AWS Lambda', '知らせを受けて、設定を変える'), ('eventbridge', 'Amazon EventBridge Scheduler', '決めた時刻に、元に戻す'), ('ram', 'AWS RAM', '1 つの一覧を、組織で共有する')]
SOURCES = [D + x for x in ('systems-manager/latest/userguide/send-commands-multiple.html|Systems Manager：多くの台への実行', 'autoscaling/ec2/userguide/instance-refresh-overview.html|Auto Scaling：インスタンスリフレッシュ', 'autoscaling/ec2/userguide/instance-refresh-rollback.html|Auto Scaling：入れ替えのロールバック', 'autoscaling/ec2/userguide/replace-root-volume.html|Auto Scaling：ルートボリュームの置き換え', 'config/latest/developerguide/view-manage-resource.html|AWS Config：設定と履歴の表示', 'config/latest/developerguide/querying-AWS-resources.html|AWS Config：高度なクエリ', 'vpc/latest/userguide/managed-prefix-lists.html|VPC：マネージドプレフィックスリスト', 'AWSCloudFormation/latest/UserGuide/drift-aware-change-sets.html|CloudFormation：ドリフトを考慮した変更セット', 'autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html|Auto Scaling：ヘルスチェック', 'scheduler/latest/UserGuide/managing-targets-universal.html|EventBridge Scheduler：ユニバーサルターゲット')]
