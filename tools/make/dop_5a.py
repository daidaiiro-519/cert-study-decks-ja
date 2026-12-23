# -*- coding: utf-8 -*-
"""DOP-C02 分野5 その1（タスク 5.1：イベントの発生元と、通知・処理）の原稿。"""
META = dict(gl_per=10,
 id='dop-5a',
 task='5.1',
 title='イベントの処理',
 part_title='分野5 その1',
 task_ja='イベントの発生元を管理し、イベントの処理・通知・対応を行う',
 hero=('起きたことを、', '取りこぼさず次へ渡す'),
 hero_sub='AWS Health・Amazon EventBridge・AWS CloudTrail・Amazon SNS・Amazon SQS・Amazon Kinesis Data Streams・AWS Step Functions',
 intro='決まった対応は自動になりました。次は、1 日 2,300 万件のイベントです。失わずに処理し、通知と対応につなげます。',
 how_title='イベントの対応は、|受信 → 配信 → 処理|の順に設計する',
 how=[('1. 受信', 'blue', 'health:AWS Health|障害と予定 -> eventbridge:Amazon EventBridge|条件で選択', ['AWS の障害と予定を、1 か所で受信します。', '重要な操作を、CloudTrail で検知します。', '対象は、イベントパターンで定義します。']), ('2. 配信', 'purple', 'sns:Amazon SNS|受信側に配信 -> sqs:Amazon SQS|受信側ごとに保存', ['受信側の数と順序で、サービスを選びます。', '受信側が停止しても、キューに残します。', '過去のイベントを、再生できるようにします。']), ('3. 処理', 'green', 'sfn:AWS Step Functions|承認と再試行 -> lambda:AWS Lambda|べき等な処理', ['2 回届いても、結果を同じにします。', '失敗した分だけを、別の保存先に移します。', '人の承認は、ワークフローの中で待ちます。'])],
 goal='1 日 2,300 万件のイベントを、失わずに処理できる構成',
 back='7 つの間違いを直した構成',
 closing=('イベントをキューに残し、', '失敗した分を再処理する'),
 rules=[('受信側の処理は、べき等にする', '同じイベントが、2 回以上届くことがある'), ('受信側ごとに、SQS のキューを置く', '受信側が停止しても、再開した後に処理できる'), ('失敗したイベントの保存先を決める', '保存先がないと、失敗したイベントは失われる')],
 next='次は「分野5 その2・設定変更での対応」（タスク 5.2）',
 terms={'組織ビュー': 'AWS Health で、組織の全アカウントのイベントを 1 か所に集める機能', '廃止の予定': '物理ホストの故障などのため、AWS が EC2 インスタンスを停止か終了する予定', 'イベント駆動型アーキテクチャ': 'イベントの発生をきっかけに、疎結合にしたサービスを連携させる設計', 'イベントストリーミング': '発生するイベントを順に保存し、複数の処理が続けて読み取る方式', 'キューイング': 'メッセージをキューに保存し、受信側が自分の速さで取り出す方式', 'メッセージグループ ID': 'SQS FIFO キューで、順序を守る単位を指定する値', 'DLQ': 'デッドレターキュー。処理に繰り返し失敗したメッセージを移す、別のキュー', '再処理（redrive）': 'デッドレターキューのメッセージを、元のキューか別のキューに移す SQS の機能', 'DLQ の再処理': 'デッドレターキューのメッセージを、元のキューか別のキューに移す SQS の機能（redrive）', '失敗時の送信先': '処理に失敗したイベントの情報を、Lambda が送信する SQS・SNS・S3 などの保存先', '並列化係数': 'Kinesis の 1 つのシャードから、同時に処理するバッチの数（ParallelizationFactor）', '拡張ファンアウト': 'Kinesis で、コンシューマーごとに専用の読み取りの帯域を割り当てる機能', '再生': 'EventBridge のアーカイブに保存したイベントを、もう一度イベントバスに送信すること', 'アーカイブ': 'EventBridge で、イベントバスに届いたイベントを、指定した期間保存する機能', 'サブスクライバー': 'EventBridge の新しいカスタムイベントバスで、受信する条件とターゲットを設定するリソース', '公平キュー': '標準キューで、1 つのグループの大量のメッセージが、ほかのグループを待たせないようにする機能', '補償の処理': '途中のステップが失敗したときに、終わったステップの変更を取り消す処理', '運用のイベントバス': '運用アカウントにあり、各アカウントの AWS のイベントを集めるイベントバス', '業務のイベントバス': '注文や決済など、アプリが発行するイベントを集めるイベントバス', '標準ワークフロー': '最長 1 年の長い処理や、承認の待機に使う、Step Functions のワークフロー'},
 d_how='''章 タスク 5.1 で問われるのは、イベントソースの統合と、イベント処理ワークフローの構築の 2 つです。
章 イベント駆動型アーキテクチャの 3 つの方式（ファンアウト、イベントストリーミング、キューイング）の選び分けも問われます。
読 左の列から順に設計します。中央の列の配信方法で、受信側が停止したときにイベントが残るかどうかが決まります。''',
 d_task='''章 AWS Health・CloudTrail・EventBridge を統合し、AWS の予定と重要な操作に、すぐに対応します。
章 SNS・SQS・Kinesis で、イベントを失わずに配信します。
章 Step Functions と Lambda で、失敗と承認を含む処理を実装します。
読 ケース 1・2 が受信、ケース 3・4・6 が配信、ケース 5・7 が処理です。''',
 goal_g='''
 t=cloudtrail:AWS CloudTrail／証跡の停止#2 | e=eventbridge:EventBridge イベントバス／AWS のイベント#1,2,5 | r=lambda:AWS Lambda／証跡の再開#2 | n=sns:Amazon SNS／通知と承認の依頼 | u=users:オンコール担当者
 h=health:AWS Health／廃止の予定#1 | g=guardduty:Amazon GuardDuty／重大な検出#5 | s=sfn:AWS Step Functions／隔離と承認#1,5 | . | .
 o=ecs:Amazon ECS／注文の API | b=eventbridge:EventBridge イベントバス／業務のイベントと再生#6 | q=sqs:Amazon SQS／受信側ごとのキュー#3,4 | l=lambda:AWS Lambda／配送と会計 | .
 w=ec2:Amazon EC2／通販の Web | k=kinesis:Amazon Kinesis Data Streams／画面の操作#7 | m=lambda:AWS Lambda／操作の集計#7 | f=s3:Amazon S3／失敗したレコード#7 | .
 t>e; h>e; g>e; e>r; e>s; r>n; s>n; n>u; o>b; b>q; q>l; w>k; k>m; m>f''',
 d_goal='''章 AWS のサービスのイベントと、アプリの業務のイベントを、別のイベントバスで受信します。
章 どの処理にも、失敗したイベントの保存先があります。原因を直した後に、再処理できます。
読 上の 2 段が、AWS の予定・操作・脅威への対応です。結果は、SNS からオンコール担当者に届きます。
読 3 段目が注文のイベント、4 段目が画面の操作のイベントです。画面の操作は件数が多いので、Kinesis で処理します。''',
 no=('環境', '条件', '集計', '通知', '組織'))
CASES = [
dict(skill='5.1.K1 5.1.1',
 t='|AWS Health と EventBridge|で、廃止の予定を担当に届ける',
 wrong='管理者 1 人へのメールを待つ',
 right='組織ビューの予定を 1 か所で受信する',
 need='65 アカウントに影響する AWS の障害と予定を、担当チームに届けたい',
 cmp='''
 h=health:廃止の予定 | e+=eventbridge:予定を選択 | n+=sns:予定の通知 | u=users:在庫の担当チーム
 i=ec2:在庫のバッチ | s+=sfn:停止と開始の実行 | . | .
 - h>u bad 休暇中の 1 人にメール; h>i bad 停止
 + h>e; e>n; n>u; e>s; s>i''',
 prob='EC2 の廃止の予定は、2 週間前にメールで届いていた。受信した 1 人が休暇中で、在庫のバッチ用の 1 台が予定日に停止した',
 key='「自分のリソースに影響する AWS の障害と予定」→ AWS Health の組織ビューと、委任管理者のアカウントの EventBridge ルール',
 kw=('EC2 の廃止の予定に、自動で対応したい', 'EventBridge から Automation を実行', 'eventTypeCategory が scheduledChange のイベントを選ぶ'),
 d='''場 夜間の呼び出しは、月 3 回に減りました。そのうちの 1 回は、在庫のバッチ用の EC2 が、AWS の「廃止の予定」の日に停止したためです。
場 このバッチは 1 台だけで動き、Auto Scaling グループに入っていません。2 週間前のメールは、休暇中の 1 人にだけ届いていました。
し 管理アカウントで組織ビューを有効にし、運用アカウントを委任管理者に登録します。以後、65 アカウントの Health イベントが、運用アカウントに届きます。
ほ CloudWatch のステータスチェックは、インスタンスの異常を起きた後に検出します。廃止の予定は、事前には分かりません。
試 「AWS の障害か、自社のアプリの障害かを切り分けたい」→ AWS Health のイベントと、CloudWatch のメトリクスを並べて確認します。''',
 fig=dict(title='オレゴンの|1 つのルール|で、全リージョンの予定を受信する', g='''
 . | h=health:AWS Health／組織ビュー | e=eventbridge:EventBridge ルール／廃止の予定を選択 | b=eventbridge:EventBridge イベントバス／運用のイベント | s=sfn:AWS Step Functions／担当チームの判定
 u=users:在庫の担当チーム | . | . | n=sns:Amazon SNS／予定の通知 | .
 . | . | i=ec2:Amazon EC2／在庫のバッチ | m=ssm:Systems Manager Automation／停止と開始 | r=role:IAM ロール／Automation の実行
 [acct 運用アカウント（Health の委任管理者）] h e b s n [region オレゴンリージョン] e [region 東京リージョン] b s n [acct 在庫アカウント] r m i
 h>e 1; e>b 2; b>s; s>n 3; n>u; s>r 4; r>m; m>i 5''', steps=['組織ビューで、65 アカウントの Health イベントを、委任管理者の運用アカウントに集めます。', 'オレゴンのルールが廃止の予定を選び、東京の運用のイベントバスに転送します。', 'Step Functions が、影響を受けるアカウントから担当チームを判定し、SNS で通知します。', '予定日の前の夜間に、在庫アカウントの IAM ロールを引き受け、Automation を実行します。', 'Automation が EC2 を停止して開始します。インスタンスは、別のホストで起動します。'], d='''し AWS Health は、影響のあるリージョンとオレゴンの両方に、イベントを同時に送ります。リージョンごとにルールを作る必要はありません。
し 組織ビューのイベントでは、`detail.affectedAccount` に、影響を受けるアカウントの ID が入ります。担当チームは、この値から判定します。
ほ 受信を冗長にするときは、影響のあるリージョンにもルールを作ります。同じイベントが 2 回届くので、重複を除く処理が必要です。
試 「65 アカウントのそれぞれにルールを作る運用をやめたい」→ 組織ビューと委任管理者で、1 つのアカウントに集約します。
注 インスタンスストアから起動した EC2 は、停止できません。廃止の予定日の前に、新しいインスタンスに置き換えます。'''),
 code=dict(title='EC2 の|廃止の予定|を選ぶ EventBridge ルールを定義する', sec='CloudFormation ・ EventBridge', cap='EC2 の廃止の予定を選び、東京の運用のイベントバスに転送する、オレゴンのルール', lang='yaml', src='''Ec2Retire:
  Type: AWS::Events::Rule
  Properties:
    EventPattern:
      source: [ aws.health ]
      detail-type: [ AWS Health Event ]
      detail:
        service: [ EC2 ]
        eventTypeCategory: [ scheduledChange ]
        eventTypeCode:
          - AWS_EC2_INSTANCE_RETIREMENT_SCHEDULED
          - AWS_EC2_PERSISTENT_INSTANCE_RETIREMENT_SCHEDULED
    Targets:
      - Id: tokyo-ops-bus
        Arn: !Ref TokyoOpsBusArn
        RoleArn: !GetAtt PutEventsRole.Arn
        DeadLetterConfig: { Arn: !GetAtt ForwardDlq.Arn }''', marks=[(5, 'aws.health', 'AWS Health が送るイベントだけを対象にします。'), (9, 'scheduledChange', '予定の変更です。障害は issue、お知らせは accountNotification です。'), (15, 'TokyoOpsBusArn', '別のリージョンのイベントバスを、ターゲットに指定できます。')], d='''し イベントバスをターゲットにするルールには、転送先への `events:PutEvents` を許可した IAM ロールを設定します。
し 転送に失敗したイベントは、`DeadLetterConfig` の SQS キューに残ります。
ほ AWS Health API を定期的に呼び出す方法もあります。API の利用には、Business Support+ 以上のサポートプランが必要です。
注 `eventTypeCode` を省くと、EC2 のほかの予定（再起動やメンテナンス）も一致します。停止と開始の自動化は、廃止の予定だけに限定します。'''),
 table=dict(title='AWS の障害と予定を確認する方法を、|対象の範囲|で選ぶ', cols=['確認する方法', '対象の範囲', '向いている使い方'], rows=[('AWS Health のイベント', '自分のリソースと、公開の障害', 'EventBridge での通知と自動化'), ('AWS Health Dashboard', '自分のリソースと、公開の障害', '担当者が画面で確認'), ('AWS Health API', '自分のアカウントと組織', '社内のツールとの連携'), ('AWS Trusted Advisor', 'コストやクォータの推奨事項', '改善する設定の確認'), ('CloudWatch アラーム', '自分のメトリクス', '障害の影響の確認')], hi=0, d='''し AWS Health Dashboard は、サインインしなくても公開の障害を確認できます。サインインすると、自分のリソースに影響するイベントも表示します。
ほ Trusted Advisor は、コスト・セキュリティ・クォータなどの設定を評価して、推奨事項を示すサービスです。AWS の障害や予定は対象外です。
試 「AWS Health API の呼び出しが SubscriptionRequiredException で失敗する」→ サポートプランが条件を満たしていません。
注 画面を定期的に確認する運用では、見落としが残ります。期限のある予定は、EventBridge から通知します。'''),
 quiz=[('65 アカウントの組織で、全アカウントの EC2 の廃止の予定を 1 か所で受信し、停止と開始を自動で実行したい。管理アカウントでの運用は避ける。どうするか。', [('AWS Health の組織ビューに委任管理者を登録し、そのアカウントの EventBridge ルールで受信する', '全アカウントの Health イベントが、委任管理者のアカウントに届きます。'), ('管理アカウントの EventBridge ルールで、組織の Health イベントを受信する', '受信はできますが、管理アカウントでの運用を避ける条件に合いません。'), ('CloudWatch アラームで StatusCheckFailed を監視し、EC2 の復旧アクションを実行する', '異常が起きた後に動作します。廃止の予定は、事前に分かりません。'), ('Trusted Advisor の推奨事項の更新を、EventBridge ルールで受信する', 'コストやクォータなどの推奨事項です。EC2 の廃止の予定は含まれません。')], '全アカウントの AWS の予定は、組織ビューと委任管理者で 1 か所に集めます。'), ('EBS ボリュームから起動した EC2 インスタンスに、廃止の予定の通知が届いた。1 台で動いており、夜間の短い停止は許容できる。再構築の作業を避けるには、どうするか。', [('予定日の前の夜間に、インスタンスを停止してから開始する', '別のホストで起動します。EBS ボリュームのデータは、そのまま残ります。'), ('予定日の前の夜間に、インスタンスを再起動する', '再起動では同じホストのままなので、廃止の予定は残ります。'), ('AMI を作成し、新しいインスタンスを起動して切り替える', '移行できますが、接続先や IP アドレスを設定し直す作業が増えます。'), ('EC2 の自動復旧を有効にし、予定日を待つ', 'ホストの異常の後に動く機能です。予定日の停止は避けられません。')], '停止と開始では別のホストに移ります。再起動では、同じホストのままです。')]),

dict(skill='5.1.1 5.1.K1',
 t='|CloudTrail のイベント|で証跡の停止を検知し、自動で再開する',
 wrong='証跡のログを月 1 回確認する',
 right='証跡の停止を検知し、自動で再開する',
 need='証跡の停止などの重要な操作を、数分以内に検知して対応したい',
 cmp='''
 t=cloudtrail:管理アカウントの証跡 | e+=eventbridge:証跡の停止を検知 | n+=sns:再開の通知 | u=users:オンコール担当者
 s-=s3:証跡のログ | l+=lambda:証跡の再開 | . | .
 - t>s bad 23 日停止; u>s 月 1 回の確認
 + t>e; e>l; l>t; l>n; n>u''',
 prob='管理アカウントの証跡が、退職者のアクセスキーで停止された。ログの確認は月 1 回で、23 日分のログが S3 に残っていない',
 key='「CloudTrail の証跡が停止されたら、自動で再開する」→ EventBridge ルール（StopLogging）と Lambda か Automation',
 kw=('漏えいしたアクセスキーを、すぐに無効化したい', 'AWS Health のイベントを受信', 'eventTypeCode は AWS_RISK_CREDENTIALS_EXPOSED'),
 d='''場 AWS の予定は、担当チームに届くようになりました。次に、月 1 回のログの確認で、管理アカウントの証跡が 23 日間止まっていたことが分かります。
場 証跡の停止を拒否する SCP は、管理アカウントには効きません。運用のイベントバスのルールも、証跡の停止を対象にしていませんでした。
し CloudTrail が記録した API の呼び出しは、`AWS API Call via CloudTrail` という種類のイベントとして、EventBridge に届きます。
ほ AWS Config の `cloudtrail-enabled` ルールは、証跡の状態を定期的に評価します。操作の直後に検知するなら、EventBridge を選びます。
試 「ルートユーザーのサインインをすぐに通知する」→ EventBridge で、サインインのイベント（`AWS Console Sign In via CloudTrail`）を選びます。
注 停止していた間の管理イベントは、過去 90 日分なら、CloudTrail のイベント履歴で確認できます。''',
 fig=dict(title='運用アカウントから|IAM ロールを引き受け|、証跡を再開する', g='''
 t=cloudtrail:AWS CloudTrail／管理アカウントの証跡 | e=eventbridge:EventBridge ルール／StopLogging を選択 | b=eventbridge:EventBridge イベントバス／運用のイベント | .
 r=role:IAM ロール／証跡の再開だけを許可 | . | l=lambda:AWS Lambda／再開と確認 | .
 . | . | n=sns:Amazon SNS／再開の結果 | u=users:オンコール担当者
 [acct 管理アカウント] t e r [acct 運用アカウント] b l n
 t>e 1; e>b 2; b>l; l>r 3; r>t 4; l>n 5; n>u''', steps=['管理アカウントで証跡が停止されると、StopLogging のイベントが EventBridge に届きます。', 'EventBridge のルールが、イベントを運用アカウントの運用のイベントバスに転送します。', '運用アカウントの Lambda 関数が、管理アカウントの IAM ロールを引き受けます。', 'ロールの権限で StartLogging を呼び出します。停止から 4 分で、証跡が再開します。', '操作した ID と再開の結果を、SNS でオンコール担当者に通知します。'], d='''し ロールの権限は、`cloudtrail:StartLogging` と `cloudtrail:GetTrailStatus` だけです。信頼ポリシーで、この Lambda 関数の実行ロールだけに引き受けを許可します。
し CloudTrail のイベントは、API を呼び出したリージョンの EventBridge に届きます。IAM などのグローバルサービスの操作は、バージニア北部で受信します。
ほ Systems Manager Automation をターゲットにすると、関数を書かずに StartLogging を呼び出せます。結果で処理を分けるなら、Lambda が向きます。
試 「Describe や Get などの読み取りの API も検知したい」→ ルールの状態を `ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS` にします。
注 停止に使われた認証情報も無効化します。証跡を再開するだけでは、再び停止されるおそれがあります。'''),
 code=dict(title='停止された証跡を、|StartLogging|で再開する', sec='Python ・ AWS Lambda', cap='管理アカウントのロールで証跡を再開し、操作した ID と結果を通知する Lambda 関数', lang='python', src='''import boto3, json, os

sns, sts = boto3.client("sns"), boto3.client("sts")

def handler(event, context):
    d = event["detail"]
    name = d["requestParameters"].get("name", "")
    result = "担当者の確認が必要"
    if d["eventName"] == "StopLogging" and not d.get("errorCode"):
        c = sts.assume_role(RoleArn=os.environ["TRAIL_ROLE"],
            RoleSessionName="trail-recovery")["Credentials"]
        ct = boto3.client("cloudtrail", region_name=d["awsRegion"],
            aws_access_key_id=c["AccessKeyId"],
            aws_secret_access_key=c["SecretAccessKey"],
            aws_session_token=c["SessionToken"])
        ct.start_logging(Name=name)
        if ct.get_trail_status(Name=name)["IsLogging"]:
            result = "証跡を再開"
    sns.publish(TopicArn=os.environ["TOPIC"], Message=json.dumps(
        {"操作": d["eventName"], "証跡": name, "結果": result,
         "ID": d["userIdentity"].get("arn")}, ensure_ascii=False))''', marks=[(9, 'errorCode', '拒否された操作のイベントも届きます。成功した停止だけを対象にします。'), (10, 'assume_role', '管理アカウントのロールの一時認証情報を取得します。'), (17, 'IsLogging', '再開した後に、記録中かどうかを確認します。')], d='''し `start_logging` は、証跡が記録中でもエラーになりません。同じイベントが 2 回届いても、結果は変わりません。
し ルールには DeleteTrail・UpdateTrail・PutEventSelectors も含めます。これらは自動で戻さず、担当者に確認を依頼します。
ほ 削除された証跡は、StartLogging では戻りません。CloudFormation などのテンプレートから、作成し直します。
注 関数の失敗に備えて、非同期呼び出しの失敗時の送信先を設定します。設定がないと、再開できなかったことに気付けません。'''),
 table=dict(title='検知したイベントごとに、|最初の対応|を決める', cols=['検知すること', 'イベントの発生元', '最初の対応'], rows=[('証跡の停止', 'CloudTrail の StopLogging', '証跡を再開し、操作した ID を確認'), ('アクセスキーの漏えい', 'AWS Health のイベント', 'アクセスキーを無効化'), ('ルートユーザーのサインイン', 'CloudTrail のサインイン', '本人に確認'), ('EC2 の不審な通信', 'GuardDuty の検出結果', 'インスタンスを隔離'), ('KMS キーの削除の予約', 'CloudTrail の ScheduleKeyDeletion', '削除を取り消し、理由を確認')], hi=0, d='''し KMS キーの削除には、7〜30 日の待機期間があります。取り消したキーは無効の状態になるので、もう一度有効化します。
ほ 証跡のログを CloudWatch Logs に送り、メトリクスフィルターで検知する方法もあります。証跡が停止すると、後の操作のログは届きません。
試 「S3 の GetObject や Lambda の Invoke を EventBridge で検知したい」→ 証跡で、データイベントの記録を有効にします。
注 ルートユーザーのサインインのイベントは、バージニア北部に届くことがあります。東京のルールだけでは、見落とすおそれがあります。'''),
 quiz=[('管理アカウントの CloudTrail の証跡が停止されたら、数分以内に自動で再開し、担当者に通知したい。どうするか。', [('EventBridge ルールで StopLogging を検知し、Lambda 関数で StartLogging を呼び出し、SNS で通知する', '停止の操作のイベントをきっかけに、すぐに再開と通知を行えます。'), ('証跡の停止を拒否する SCP を、組織のルートにアタッチする', 'SCP は管理アカウントには効きません。停止した証跡の再開もできません。'), ('CloudTrail のログファイルの整合性の検証を有効にする', 'ログの改ざんや削除を後から確認する機能です。停止の検知や再開はできません。'), ('証跡のログを CloudWatch Logs に送り、メトリクスフィルターとアラームで通知する', '通知だけの構成です。証跡は自動で再開しません。')], '重要な操作は、CloudTrail のイベントを EventBridge で受信し、すぐに対応します。'), ('公開リポジトリに IAM ユーザーのアクセスキーが載り、AWS Health から通知が届いた。不正に使われたかどうかも、後で調査する。最初に行う対応はどれか。', [('アクセスキーを無効化し、CloudTrail で使用の履歴を調べる', '使用をすぐに止められます。必要なら、元の状態に戻すこともできます。'), ('アクセスキーを削除し、新しいキーをアプリに設定する', '削除は取り消せません。影響を確認できるように、先に無効化します。'), ('IAM ユーザーのコンソールのパスワードを変更する', 'アクセスキーは別の認証情報です。パスワードを変更しても使えます。'), ('該当のコミットを削除し、リポジトリを非公開にする', '複製や履歴に残っている場合があり、キーはそのまま使えます。')], '漏えいしたアクセスキーは、最初に無効化し、使用の履歴を調べてから削除します。')]),

dict(skill='5.1.K2',
 t='|SQS・SNS・EventBridge・Kinesis|を受信側の数や順序で選ぶ',
 wrong='SNS から HTTP で直接送信する',
 right='SNS と受信側ごとの SQS を使う',
 need='受信側が停止しても、イベントを失わない配信方法を選びたい',
 cmp='''
 o=ecs:注文の API | s=sns:注文の確定 | .
 . | q+=sqs:在庫用のキュー | a=ec2:在庫管理アプリ
 - o>s; s>a bad HTTP で送信、停止中は消失
 + o>s; s>q; q>a 再開した後に処理''',
 prob='SNS から在庫管理アプリに HTTP で直接送信していた。アプリが 2 時間停止した間の通知が失われ、1,900 商品の在庫の数がずれた',
 key='「同じイベントを複数の受信側に配信し、停止中の分も失わない」→ SNS か EventBridge と、受信側ごとの SQS キュー',
 kw=('複数の処理が、同じレコードを順序どおりに、過去の分から読みたい', 'Amazon Kinesis Data Streams', '受信側が 1 つで順序が必要なら、SQS FIFO キュー'),
 d='''場 重要な操作には、数分で対応できるようになりました。次に、店舗の担当者から、1,900 商品の在庫の数が合わないと連絡が来ます。
場 在庫管理アプリは、後から追加した受信側です。ほかの受信側には SQS のキューがありますが、このアプリには SNS から HTTP で直接送信していました。
し SNS の HTTP の再試行は、既定で 20 秒の間隔で 3 回です。SQS への配信は、最大 100,015 回、23 日間再試行します。
ほ 多数の受信側に同じ通知を配信するなら SNS、イベントの内容で細かく選ぶなら EventBridge です。どちらも、SQS のキューに送信できます。
試 「外部の会社の HTTPS エンドポイントに SNS から送信し、失敗した通知を残したい」→ サブスクリプションにデッドレターキューを設定します。''',
 fig=dict(title='SNS・EventBridge・Kinesis を、|受信側の条件|で選ぶ', g='''
 w=ec2:Amazon EC2／通販の Web | k=kinesis:Amazon Kinesis Data Streams／画面の操作 | f=flink:Amazon Managed Service for Apache Flink／売れ行きの集計 | .
 . | . | g=lambda:AWS Lambda／不正の検知 | .
 o=ecs:Amazon ECS／注文の API | t=sns:Amazon SNS／注文の確定 | q=sqs:Amazon SQS／在庫用のキュー | a=ec2:Amazon EC2／在庫管理アプリ
 . | b=eventbridge:EventBridge イベントバス／注文のイベント | c=sqs:Amazon SQS／配送用のキュー | l=lambda:AWS Lambda／冷蔵の配送の手配
 o>t 1; o>b; t>q 2; q>a 3; b>c 4; c>l; w>k; k>f 5; k>g''', steps=['注文の API は、SNS と EventBridge にイベントを発行します。受信側の一覧は持ちません。', '注文の確定は、SNS がすべての受信側に配信します。受信側ごとに SQS のキューを置きます。', '在庫管理アプリが停止しても、メッセージはキューに残り、再開した後に処理できます。', '冷蔵の注文だけのように、内容で選ぶイベントは、EventBridge のルールで配送用のキューに送ります。', '画面の操作は Kinesis に保存します。集計と不正の検知が、同じレコードを順に読みます。'], d='''し SQS の保持期間は、既定で 4 日、最長 14 日です。受信側が停止する時間より長く設定します。
し SNS から SQS に配信するには、キューポリシーで、トピックからの `sqs:SendMessage` を許可します。
し raw message delivery を有効にすると、SNS のメタデータを付けずに、発行した本文だけをキューに送ります。
ほ Amazon Data Firehose は、S3 や Redshift などに配信するサービスです。アプリがレコードを順に読むなら、Kinesis Data Streams を選びます。
試 「3 つの処理が 1 つの SQS キューを読み、それぞれに一部のメッセージしか届かない」→ 処理ごとにキューを分け、SNS で配信します。'''),
 code=dict(title='冷蔵の注文だけを、|EventBridge から SQS|に送信する', sec='CloudFormation ・ EventBridge', cap='冷蔵と冷凍の注文だけを選び、配送用のキューに送信するルール', lang='yaml', src='''ToCold:
  Type: AWS::Events::Rule
  Properties:
    EventBusName: orders
    EventPattern:
      source: [ minato.order ]
      detail-type: [ OrderPlaced ]
      detail:
        items: { storage: [ chilled, frozen ] }
        total: [ { numeric: [ ">", 0 ] } ]
        test: [ { exists: false } ]
    Targets:
      - Id: cold-queue
        Arn: !GetAtt ColdQueue.Arn
        DeadLetterConfig: { Arn: !GetAtt BusLost.Arn }
        RetryPolicy:
          { MaximumRetryAttempts: 185, MaximumEventAgeInSeconds: 86400 }
ColdQueue:
  Type: AWS::SQS::Queue
  Properties: { VisibilityTimeout: 180, RedrivePolicy:
    { deadLetterTargetArn: !GetAtt ColdDlq.Arn, maxReceiveCount: 5 } }''', marks=[(9, 'chilled', '保管温度で選びます。配列の値のどれか 1 つが一致すれば、対象になります。'), (11, 'exists', 'test の項目がない注文だけを選び、テストの注文を除きます。'), (15, 'DeadLetterConfig', 'キューに送信できなかったイベントを残します。処理の失敗とは別のキューです。')], d='''し ターゲットへの送信に失敗すると、EventBridge は、既定で 24 時間、最大 185 回まで再試行します。`RetryPolicy` で短くできます。
し キューポリシーでは、`events.amazonaws.com` からの送信を許可します。`aws:SourceArn` の条件に、ルールの ARN を指定します。
ほ SNS のフィルターポリシーも、属性か本文の値で受信側ごとに選べます。すでに SNS を使っている配信なら、こちらで足ります。
注 `VisibilityTimeout` の 180 秒は、配送の処理の時間より長くします。短いと、処理中のメッセージが、別の処理にもう一度渡されます。'''),
 table=dict(title='SQS・SNS・EventBridge・Kinesis を、|5 つの点|で比べる', cols=['比べる点', 'SQS', 'SNS', 'EventBridge', 'Kinesis'], rows=[('受信側の数', '1 つの処理', '多数', '多数（ルールごと）', '多数'), ('保存する期間', '最長 14 日', '標準は保存しない', 'アーカイブで保存', '最長 365 日'), ('順序の保証', 'FIFO キュー', 'FIFO トピック', 'なし', 'シャードの中'), ('内容での選択', 'なし', 'フィルターポリシー', 'イベントパターン', '受信側で選択'), ('過去の分の再処理', '削除するまで', '標準は不可', '再生', '保持期間の中で可能')], hi=1, d='''し Kinesis の保持期間は、既定で 24 時間です。新しく追加した処理も、`TRIM_HORIZON` を指定すると、保持期間の先頭から読めます。
し SNS の FIFO トピックは、メッセージを最長 365 日アーカイブし、サブスクリプションごとに再生できます。
ほ 2026-09 に追加された EventBridge のカスタムイベントバスは、1〜365 日の保持と、グループごとの順序に対応します。表は、ルールで配信する従来のバスの説明です。
試 「複数のアプリが、順序を保って、ほぼリアルタイムで処理する」→ Kinesis Data Streams です。処理を疎結合にするだけなら、SQS です。'''),
 quiz=[('注文のアプリが、イベントを SNS トピックに発行している。在庫・会計・分析の 3 つの処理が使い、会計は 3 日間停止することがある。停止中の分も、再開した後に処理したい。どうするか。', [('SNS トピックに処理ごとの SQS キューを登録し、保持期間を 3 日より長くする', '会計のキューにメッセージが残るので、再開した後に処理できます。'), ('SNS トピックに会計の HTTPS エンドポイントを登録し、再試行の回数を増やす', 'HTTPS の再試行は、最長でも 1 時間です。3 日間の停止には対応できません。'), ('SNS トピックに 1 つの SQS キューを登録し、3 つの処理が同じキューを読む', '1 つのメッセージは、どれか 1 つの処理だけに渡されます。'), ('SNS トピックから 1 つの Lambda 関数を呼び出し、3 つの処理を順に実行する', '会計が停止すると関数が失敗し、在庫と分析の処理にも影響します。')], '受信側ごとに SQS のキューを置き、停止する時間より長く保存します。'), ('店舗の機器から、毎秒 1 万件のデータが届く。機器ごとに順序どおりに処理する。来月追加する分析の処理でも、過去 5 日分を最初から読みたい。どうするか。', [('Kinesis Data Streams を使い、機器の ID をパーティションキーに、保持期間を 7 日にする', '機器ごとの順序を保ち、追加した処理も過去の分から読めます。'), ('SQS FIFO キューを使い、機器の ID をメッセージグループ ID にする', '順序は守られますが、処理したメッセージは削除され、後から読めません。'), ('EventBridge のルールで配信し、アーカイブの保持期間を 7 日にする', '再生はできますが、イベントの順序は保証されません。'), ('Amazon Data Firehose で S3 に保存し、S3 イベント通知で処理する', '過去の分は残りますが、機器ごとの順序は保証されません。')], '順序と過去の分の読み取りが必要で、複数の処理が使うなら、Kinesis Data Streams です。')]),

dict(skill='5.1.2',
 t='|SQS FIFO|のグループを注文ごとに分け、処理の停止を防ぐ',
 wrong='全注文を 1 つのグループにする',
 right='注文ごとのグループと DLQ を使う',
 need='同じ注文の中の順序は守り、1 件の失敗でほかの注文を止めたくない',
 cmp='''
 o=ecs:注文の API | q-=sqs:SQS FIFO キュー／グループは 1 つ & p+=sqs:SQS FIFO キュー／注文ごとのグループ | l=lambda:会計の記録
 . | d+=sqs:デッドレターキュー／失敗した 1 件 | .
 - o>q; q>l bad 31 万件が待機
 + o>p; p>l 並列に処理; p>d 5 回失敗''',
 prob='全注文を 1 つのメッセージグループにしていた。金額が空の 1 件が失敗し続け、4 日間、後続の 31 万件が処理されなかった',
 key='「順序を守りながら、並列に処理する」→ SQS FIFO のメッセージグループ ID を、注文やお客様の ID にする',
 kw=('失敗したメッセージが、何度もキューに戻る', 'デッドレターキューと maxReceiveCount', '原因を直した後に、元のキューに戻せる'),
 d='''場 在庫の数は、合うようになりました。順序が大切な会計の記録には、SQS FIFO キューを使っています。ある日、会計の画面が 4 日前から更新されていないと分かります。
場 金額が空の 1 件が失敗し続け、後続の 31 万件が待っていました。保持期間は 14 日に延ばしてあったので、メッセージは失われていません。
し FIFO キューは、メッセージグループごとに順序を守ります。処理中のメッセージがあるグループからは、次のメッセージを渡しません。
し Lambda の同時実行数は、最大で、処理を待つメッセージグループの数まで増えます。
ほ 標準キューにも MessageGroupId を設定できます。これは、グループの間の待ち時間を公平にする機能（公平キュー）で、順序は保証しません。
試 「順序は不要で、大量のメッセージを処理したい」→ 標準キューと、べき等な処理です。''',
 fig=dict(title='|注文番号|でグループを分け、失敗した 1 件だけを隔離する', g='''
 o=ecs:Amazon ECS／注文の API | q=sqs:SQS FIFO キュー／グループは注文番号 | l=lambda:AWS Lambda／会計の記録 | t=dynamodb:Amazon DynamoDB／処理済みの ID | .
 . | d=sqs:デッドレターキュー／5 回失敗した分 | m=cloudwatch:CloudWatch アラーム／DLQ の件数 | n=sns:Amazon SNS／失敗の通知 | u=users:会計の担当者
 [region] *
 o>q 1; q>l 2; l>t 3; q>d 4; d>m 5; m>n; n>u''', steps=['注文の API が、注文番号をメッセージグループ ID にして、イベントを送信します。', 'Lambda が、違う注文を並列に処理します。同じ注文の中では、送信した順に処理します。', '処理済みのイベントの ID を DynamoDB に記録します。2 回届いても、会計の記録は 1 回です。', '5 回失敗したメッセージだけを、デッドレターキューに移します。ほかの注文は進みます。', '件数のアラームで担当者に通知します。原因を直した後、DLQ の再処理で元のキューに戻します。'], d='''し FIFO キューのデッドレターキューは、FIFO キューで作成します。保持期間は、調査の時間を考えて、元のキューより長くします。
し 最も古いメッセージの経過時間（`ApproximateAgeOfOldestMessage`）も監視します。DLQ に移る前の遅れも検知できます。
し FIFO キューの重複の除外は、5 分間だけ有効です。5 分より後の再送は、DynamoDB の条件付き書き込みで防ぎます。
ほ 全注文の順序が必要なら、グループは 1 つにします。並列に処理できず、1 件の失敗で全体が止まることを受け入れます。
注 失敗した 1 件を DLQ に移すと、同じ注文の後続のメッセージが先に処理されることがあります。順序を崩せない処理には使いません。'''),
 code=dict(title='会計の記録を、|条件付き書き込み|で 1 回だけにする', sec='Python ・ AWS Lambda', cap='処理済みの ID を確認し、失敗した注文の後続のメッセージを処理しない Lambda 関数', lang='python', src='''import json, boto3

table = boto3.resource("dynamodb").Table("ledger")
ex = table.meta.client.exceptions
def handler(event, context):
    failed, stop = [], set()
    for m in event["Records"]:
        group = m["attributes"]["MessageGroupId"]
        try:
            if group in stop:
                raise RuntimeError("同じ注文の前のメッセージが失敗")
            b = json.loads(m["body"])
            table.put_item(
                Item={"id": b["eventId"], "yen": int(b["yen"])},
                ConditionExpression="attribute_not_exists(id)")
        except ex.ConditionalCheckFailedException:
            pass                             # 処理済み
        except Exception:
            stop.add(group)
            failed.append({"itemIdentifier": m["messageId"]})
    return {"batchItemFailures": failed}''', marks=[(10, 'in stop', '同じ注文の前のメッセージが失敗したら、後続も処理せず、順序を守ります。'), (15, 'attribute_not_exists', '同じ ID の記録がなければ書き込みます。2 回届いても、記録は 1 回です。'), (21, 'batchItemFailures', '失敗したメッセージの ID だけを返します。成功した分は、キューから削除されます。')], d='''し `batchItemFailures` を使うには、イベントソースマッピングの `FunctionResponseTypes` に `ReportBatchItemFailures` を設定します。
し この設定がないと、1 件でも例外が起きたときに、成功したメッセージも含むバッチの全体がキューに戻ります。
ほ Powertools for AWS Lambda には、べき等性と、部分的なバッチ応答の機能があります。同じ処理を自作せずに実装できます。
注 `id` には、注文番号ではなくイベントの ID を使います。注文番号にすると、同じ注文の支払いや取り消しが記録されません。'''),
 table=dict(title='SQS の処理で起きた|症状|から、見直す設定を選ぶ', cols=['症状', '見直す設定', '直し方'], rows=[('同じメッセージが 2 回処理される', '可視性タイムアウト', '処理の時間より長くする'), ('失敗したメッセージが何度も戻る', 'maxReceiveCount', '上限を決めて DLQ に移す'), ('FIFO の処理が並列にならない', 'メッセージグループ ID', '注文やお客様の ID で分ける'), ('空の受信でコストが増える', '受信の待ち時間', '20 秒のロングポーリング'), ('DLQ のメッセージを戻したい', 'DLQ の再処理', '元のキューを指定して実行')], hi=2, d='''し 可視性タイムアウトは、既定で 30 秒、最長 12 時間です。Lambda で処理するキューでは、関数のタイムアウトの 6 倍以上が推奨です。
し DLQ の再処理は、`StartMessageMoveTask` でも実行できます。速さは、毎秒 500 件まで指定できます。
ほ 処理の時間が毎回違うときは、処理の途中で `ChangeMessageVisibility` を呼び出し、可視性タイムアウトを延長します。
試 「Lambda の同時実行が増えすぎて、DB の接続が不足する」→ イベントソースマッピングの最大同時実行数を制限します。'''),
 quiz=[('SQS FIFO キューのメッセージを、Lambda で処理している。お客様ごとの順序を守る必要がある。待機するメッセージが増えても、関数は同時に 1 つしか実行されない。どうするか。', [('MessageGroupId を、固定の値からお客様の ID に変更する', 'お客様ごとの順序を守りながら、違うお客様の処理を並列に実行できます。'), ('標準キューに変更し、MessageGroupId にお客様の ID を設定する', '標準キューでは公平キューの設定になり、順序は保証されません。'), ('Lambda 関数の予約された同時実行を増やす', 'グループが 1 つなら、同時に処理できるのは 1 つだけです。'), ('FIFO キューの高スループットを有効にする', '送受信の上限を上げる設定です。1 つのグループの中は、並列になりません。')], 'FIFO キューの並列の数は、メッセージグループの数で決まります。'), ('デッドレターキューに 400 件のメッセージがある。原因の不具合は修正した。コードを書かずに、元の SQS キューに戻して処理したい。どうするか。', [('SQS のデッドレターキューの再処理（redrive）を実行する', '送信先と速さを指定して、メッセージを元のキューに戻せます。'), ('元のキューの maxReceiveCount を、5 から 100 に増やす', 'これから受信するメッセージの設定です。移動した 400 件は戻りません。'), ('デッドレターキューの保持期間を、14 日に延長する', '保存できる期間が延びるだけで、元のキューには戻りません。'), ('EventBridge のアーカイブから、400 件を再生する', 'SQS のメッセージは、EventBridge のアーカイブには保存されていません。')], '原因を直した後は、DLQ の再処理で元のキューに戻します。')]),

dict(skill='5.1.2',
 t='|Step Functions|で、EC2 の隔離と証拠の取得を順に実行する',
 wrong='1 つの関数ですべての対応を行う',
 right='ステップに分け、承認と再試行を行う',
 need='隔離・証拠の取得・承認・復旧を、記録を残しながら実行したい',
 cmp='''
 . | g=guardduty:重大な検出 | l-=lambda:900 行の対応の関数 & s+=sfn:ステップごとに実行 | i=ec2:対象のインスタンス
 u+=users:担当者 | n+=sns:承認の依頼 | . | b=ebs:EBS スナップショット／調査の証拠
 - g>l; l>i 停止; l>b x 途中で失敗
 + g>s; s>i 隔離; s>b 取得; s>n; n>u''',
 prob='EC2 を隔離する 900 行の Lambda 関数が、途中で失敗した。インスタンスは停止したが、スナップショットがなく、原因を調査できなかった',
 key='「複数のステップを順に実行し、人の承認を待つ」→ Step Functions の標準ワークフロー（Retry・Catch・タスクトークン）',
 kw=('EC2 の運用作業を、承認の後に、用意された手順で実行したい', 'Automation ランブックと aws:approve', '複雑な分岐や多くのサービスとの連携は Step Functions'),
 d='''場 会計の処理は、1 件の失敗では止まらなくなりました。次は、脅威を検出した後の対応です。EC2 を隔離する関数は、1 つで 900 行あります。
場 ある夜、関数が途中で失敗しました。インスタンスは停止しましたが、スナップショットは作成されていません。どこまで実行したかも分かりません。
し Step Functions は、ステップごとに、入力・出力・結果を記録します。失敗したステップと理由は、実行の履歴で確認できます。
し 標準ワークフローの料金は、状態遷移の数で決まります。承認を待つ間の料金はかかりません。
ほ Lambda durable functions も、途中の状態を保存して承認を待てます。1 つの関数のコードで、長い処理を書くときに向きます。
試 「毎秒数千回実行する、5 分以内の処理」→ Express ワークフローです。''',
 fig=dict(title='隔離と証拠の取得の後に、|タスクトークン|で担当者の承認を待つ', g='''
 g=guardduty:Amazon GuardDuty／重大な検出 | e=eventbridge:EventBridge ルール／重大度で選択 | s=sfn:AWS Step Functions／標準ワークフロー | p=apigw:Amazon API Gateway／承認と却下の受付 | u=users:セキュリティの担当者
 . | . | . | n=sns:Amazon SNS／承認の依頼 | .
 b=ebs:EBS スナップショット／調査の証拠 | i=ec2:Amazon EC2／隔離用の SG に変更 | r=role:IAM ロール／隔離と証拠の取得 | . | .
 [acct 監査アカウント] g e s n p [acct 通販の本番アカウント] r i b
 g>e 1; e>s; s>r 2; r>i 3; i>b; s>n 4; n>u; u>p 5; p>s''', steps=['GuardDuty の重大な検出結果を、EventBridge のルールで受信し、ワークフローを開始します。', 'Step Functions が、通販の本番アカウントの IAM ロールを引き受けます。', '隔離用のセキュリティグループに変更し、スナップショットを作成します。電源は切りません。', 'SNS で担当者に承認を依頼します。30 分返事がなければ、入れ替えに進みます。', '担当者の返事を API Gateway が受け付けます。承認なら入れ替え、却下なら元に戻します。'], d='''し Step Functions のタスクの `Credentials` にロールを指定すると、別のアカウントのロールで API を呼び出します。
し API Gateway は、返事とタスクトークンを `SendTaskSuccess` で Step Functions に渡し、ワークフローを再開します。
し `Catch` で失敗を受け取り、担当者に通知するステップに進めます。セキュリティグループを元に戻す、補償の処理も定義できます。
ほ 1 つのイベントに 1 つの動作で終わる対応なら、EventBridge から Lambda を直接呼び出す構成で足ります。
試 「メモリの内容も証拠として残したい」→ 停止する前に、Systems Manager の Run Command で取得します。停止すると失われます。
注 セキュリティグループを変更しても、確立済みの接続はすぐに切れないことがあります。ネットワーク ACL での遮断も検討します。'''),
 code=dict(title='隔離・再試行・|承認の待機|を、ステートマシンに定義する', sec='ASL（JSON）・ Step Functions', cap='EC2 を隔離し、証拠を取得した後、担当者の承認を 30 分待つステートマシンの定義', lang='json', src='''{ "StartAt": "Isolate", "States": {
  "Isolate": { "Type": "Task", "Next": "Evidence",
    "Resource": "arn:aws:states:::aws-sdk:ec2:modifyInstanceAttribute",
    "Credentials": { "RoleArn.$": "$.roleArn" },
    "Parameters": { "InstanceId.$": "$.id",
      "Groups": ["sg-quarantine"] }, "ResultPath": null,
    "Retry": [ { "ErrorEquals": ["States.ALL"], "MaxAttempts": 3 } ],
    "Catch": [ { "ErrorEquals": ["States.ALL"],
      "ResultPath": "$.err", "Next": "NotifyOnCall" } ] },
  "Evidence": { "Type": "Parallel", "ResultPath": "$.evidence",
    "Branches": "（スナップショットとメモリの取得）", "Next": "Approve" },
  "Approve": { "Type": "Task", "TimeoutSeconds": 1800,
    "Resource": "arn:aws:states:::sns:publish.waitForTaskToken",
    "Parameters": { "TopicArn": "arn:aws:sns:…:approval",
      "Message": { "id.$": "$.id", "token.$": "$$.Task.Token" } },
    "Catch": [ { "ErrorEquals": ["States.Timeout"],
      "ResultPath": "$.err", "Next": "Replace" } ],
    "Next": "Decide" },
  "…": "Decide・Replace・Restore・NotifyOnCall は省略" } }''', marks=[(4, 'Credentials', '通販の本番アカウントのロールで、API を呼び出します。'), (13, 'waitForTaskToken', '承認の返事が届くまで、ワークフローを止めて待ちます。'), (16, 'States.Timeout', '30 分返事がなければ、入れ替えのステップに進みます。')], d='''し 承認する側は、受け取ったタスクトークンを付けて、`SendTaskSuccess` か `SendTaskFailure` を呼び出します。呼び出せるのは、同じアカウントのプリンシパルだけです。
し `ResultPath` を null にすると、タスクの結果を使わず、入力をそのまま次のステップに渡します。
ほ `aws-sdk` の統合を使うと、Lambda 関数を書かずに、200 以上の AWS のサービスの API を呼び出せます。
注 承認のメールのリンクは、転送された人も開けます。API Gateway のオーソライザーで、承認者を認証します。'''),
 table=dict(title='イベントに対応する処理の実行方法を、|処理の長さと承認|で選ぶ', cols=['サービス', '向いている処理', '向いていない処理'], rows=[('Step Functions（標準）', '承認や並列がある、長い処理', '毎秒数千回の短い処理'), ('Step Functions（Express）', '5 分以内の、回数の多い処理', '承認を待つ処理'), ('Systems Manager Automation', 'EC2 などの運用作業', '複雑な分岐とデータの変換'), ('Lambda durable functions', 'コードで書く、長い処理', '図で管理したい処理'), ('EventBridge と Lambda', '1 つのイベントに 1 つの動作', '順序のある複数の処理')], hi=0, d='''し 標準ワークフローの実行の履歴は、終了から 90 日間残ります。Express ワークフローの履歴は、CloudWatch Logs に出力します。
し Automation の `aws:approve` では、承認できる IAM ユーザーやロールと、必要な承認の数を指定します。
ほ Lambda durable functions は、関数を作成するときだけ有効にできます。既存の関数には、後から設定できません。
試 「EC2 の停止・AMI の作成・開始を、多数のサーバーに順に行う」→ Automation ランブックと、レート制御（同時に実行する数の制限）です。'''),
 quiz=[('GuardDuty の重大な検出を受けて、EC2 の隔離、スナップショットの作成、担当者の承認、終了を順に行う。承認は最長 1 日待つ。失敗したステップを後で確認したい。どうするか。', [('EventBridge から Step Functions の標準ワークフローを開始し、承認はタスクトークンで待つ', 'ステップごとの履歴が残ります。1 日の待機にも、料金はかかりません。'), ('EventBridge から Step Functions の Express ワークフローを開始し、承認はタスクトークンで待つ', '最長 5 分です。タスクトークンの待機にも対応していません。'), ('EventBridge から Lambda 関数を呼び出し、タイムアウトを上限にして承認を待つ', 'Lambda 関数のタイムアウトの上限は 30 分で、1 日は待てません。'), ('SQS の遅延キューでメッセージを 1 日遅らせ、Lambda 関数で終了する', '遅延は最長 15 分です。承認の結果も受け取れません。')], '承認を待つ長い対応には、Step Functions の標準ワークフローを使います。'), ('不審な通信をしている EC2 インスタンスが見つかった。被害の拡大を防ぎ、後で原因を調査する。最初に行う対応はどれか。', [('隔離用のセキュリティグループに変更し、メモリの内容と EBS スナップショットを取得する', '通信を制限したうえで、調査に使う証拠を残せます。'), ('インスタンスを停止してから、EBS スナップショットを作成する', '停止すると、メモリの内容が失われます。'), ('インスタンスを終了し、Auto Scaling で新しいインスタンスを起動する', '既定では、ルートボリュームも削除されます。証拠が残りません。'), ('AWS WAF のルールで、不審な IP アドレスを拒否する', 'インスタンスから外部への通信は止まりません。')], '最初に隔離し、電源を切らずに証拠を取得します。')]),

dict(skill='5.1.K2 5.1.1',
 t='|EventBridge|の共有バスとアーカイブで、イベントを再処理する',
 wrong='受信側ごとに転送ルールを作る',
 right='共有のバスに発行し、アーカイブする',
 need='多くのチームがイベントを使い、不具合の後に再処理できるようにしたい',
 cmp='''
 o=ecs:注文の API | r-=eventbridge:転送ルール 38 本 & b+=eventbridge:業務のイベントバス | q=sqs:会計のキュー
 . | a+=eventbridge:EventBridge アーカイブと再生／30 日 | d=sqs:配送のキュー
 - o>r; r>q; r>d bad 再処理できない
 + o>b; b>q; b>d; b>a both''',
 prob='注文アカウントの転送ルールは 38 本に増えた。配送の不具合で 4 万件の処理を誤ったが、イベントは残っておらず、手作業で直した',
 key='「過去のイベントを、もう一度処理する」→ EventBridge のアーカイブと再生（受信側の処理はべき等にする）',
 kw=('組織のほかのアカウントから、イベントバスに発行させたい', 'イベントバスのリソースポリシー', '条件の aws:PrincipalOrgID で、自社の組織だけを許可'),
 d='''場 脅威への対応は、11 分で終わるようになりました。次は注文のイベントです。使うチームが増えるたびに転送ルールを追加し、38 本になりました。
場 配送の関数の不具合で、6 時間分の 4 万件を誤って処理しました。元のイベントは、どこにも残っていません。
し 発行する側は、業務のイベントバスに 1 回だけ送信します。受信するチームが増えても、発行する側の変更は不要です。
し アーカイブは、イベントパターンに一致したイベントを、指定した日数だけ保存します。日数を指定しないと、無期限に保存します。
ほ デッドレターキューに残るのは、失敗したイベントだけです。誤った内容のまま正常に終わった処理は、アーカイブから再生して直します。
試 「イベントの項目と型を、チームの間で共有したい」→ EventBridge のスキーマレジストリです。''',
 fig=dict(title='|業務のイベントバス|に 1 回発行し、受信側ごとに配信する', g='''
 o=ecs:Amazon ECS／注文の API | . | a=eventbridge:EventBridge アーカイブと再生／30 日保存 | q=sqs:Amazon SQS／配送のキュー | l=lambda:AWS Lambda／配送の手配
 p=lambda:AWS Lambda／決済 | b=eventbridge:EventBridge イベントバス／業務のイベント | r=eventbridge:EventBridge ルール／受信側ごとの条件 | k=sqs:Amazon SQS／会計のキュー | c=lambda:AWS Lambda／会計の記録
 [acct 発行側のアカウント] o p [acct 共有アカウント] b a r [acct 配送アカウント] q l [acct 会計アカウント] k c
 o>b 1; p>b; b>a 2; b>r; r>q 3; r>k; q>l 4; k>c; a>r 5 dash''', steps=['注文の API と決済の関数が、業務のイベントバスに、PutEvents で 1 回だけ発行します。', 'バスに届いた注文のイベントを、アーカイブに 30 日間保存します。', 'ルールが受信側ごとの条件でイベントを選び、各アカウントの SQS キューに送信します。', '配送と会計の Lambda 関数が、自分のアカウントのキューから読み取って処理します。', '不具合を直した後、期間と配送のルールを指定して、アーカイブから再生します。'], d='''し 別のアカウントの SQS キューに送るときは、ルールの実行ロールとキューポリシーの両方で、送信を許可します。
し 1 つのルールのターゲットは 5 つまで、1 つのバスのルールは 300 本まで（引き上げ可能）です。
ほ 2026-09 に追加されたカスタムイベントバスは、AWS RAM で共有し、受信側が自分のアカウントでサブスクライバーを作ります。ルールで配信する従来のバスは classic です。
試 「新しいチームが、発行側に依頼せずにイベントを使いたい」→ 共有のイベントバスに、そのチームのルールを追加します。
注 再生したイベントは、元の順序で届くとは限りません。`replay-name` の項目が付くので、受信側で再生したイベントを区別できます。'''),
 code=dict(title='アーカイブの作成と|期間を指定した再生|を、コマンドで行う', sec='AWS CLI ・ EventBridge', cap='組織からの発行を許可し、30 日間保存して、6 時間分のイベントを再生するコマンド', lang='bash', src='''# 1. 組織のアカウントからの送信を許可する
aws events put-permission --event-bus-name business \\
  --statement-id org --principal "*" \\
  --action events:PutEvents \\
  --condition '{"Type":"StringEquals",
    "Key":"aws:PrincipalOrgID","Value":"o-minato0001"}'

# 2. 注文のイベントを、アーカイブに 30 日間保存する
aws events create-archive --archive-name orders-30d \\
  --event-source-arn "$BUS_ARN" --retention-days 30 \\
  --event-pattern '{"source":["minato.order"]}'

# 3. 不具合のあった 6 時間分を、配送のルールだけに再生する
aws events start-replay --replay-name fix-delivery-1222 \\
  --event-source-arn "$ARCHIVE_ARN" \\
  --event-start-time 2026-12-22T00:00:00Z \\
  --event-end-time   2026-12-22T06:00:00Z \\
  --destination '{"Arn":"'"$BUS_ARN"'",
    "FilterArns":["'"$DELIVERY_RULE_ARN"'"]}' ''', marks=[(6, 'PrincipalOrgID', '自社の組織のアカウントだけが発行できます。アカウント ID の一覧は不要です。'), (10, '30', '30 日を過ぎたイベントは削除され、再生できません。'), (19, 'FilterArns', '再生の対象を配送のルールに限定し、会計の二重の処理を防ぎます。')], d='''し `--destination` の `Arn` には、アーカイブの元のイベントバスを指定します。別のバスには再生できません。
し 時刻は UTC で指定しています。この例は、日本時間の 9 時から 15 時までの 6 時間分です。
ほ CloudFormation では、`AWS::Events::EventBusPolicy` と `AWS::Events::Archive` で、同じ設定をコードで管理できます。
注 イベントがアーカイブに保存されるまでに、少し時間がかかります。発生の直後の期間は、10 分以上待ってから再生します。'''),
 table=dict(title='アカウントの間でイベントを渡す方法を、|規模と目的|で選ぶ', cols=['方法', '向いている規模と目的', '設定'], rows=[('バスからバスへの転送', '少数のアカウントの間', '受信側のバスのポリシーとロール'), ('組織に許可した共有のバス', '多くのチームの発行と受信', 'aws:PrincipalOrgID の条件'), ('AWS RAM で共有するバス', '受信側が自分で配信を設定', 'サブスクライバー（2026-09 から）'), ('SNS と別アカウントの SQS', '同じ通知を全員に配信', 'トピックとキューのポリシー'), ('パートナーイベントソース', 'SaaS のイベントの受信', '専用のイベントバス')], hi=1, d='''し 転送されたイベントは、さらに 3 つ目のアカウントのバスには送信されません。バスからバスへの転送を、いくつも重ねる構成は作れません。
ほ AWS RAM で共有するバスは、イベントを 1〜365 日保持します。アーカイブを作らずに、過去の時刻を指定して読み取れます。
試 「SaaS の製品のイベントを、コードを書かずに EventBridge で受信したい」→ パートナーイベントソースです。
注 イベントを発行した側と、ルールを持つ側の両方で、受信できない原因を調べます。送信の失敗は `FailedInvocations` で確認できます。'''),
 quiz=[('EventBridge のイベントで注文を処理する関数に、昨日の 9 時から 12 時まで不具合があり、誤った結果のまま正常に終了していた。イベントバスに届いたイベントは、30 日間保存する設定にしてある。この 3 時間分だけを再処理するには、どうするか。', [('アーカイブから、期間と対象のルールを指定して再生する', '必要な期間のイベントを、対象のルールだけに送信できます。'), ('関数のデッドレターキューから、イベントを送信し直す', '関数は正常に終了したので、デッドレターキューには残っていません。'), ('Lambda の非同期呼び出しの、最大再試行回数を増やす', '失敗した呼び出しの設定です。終わったイベントは、再試行されません。'), ('CloudTrail のログから、注文のイベントを取り出して送信する', 'API の操作の記録です。アプリが発行したイベントの内容は含まれません。')], '正常に終わった処理を再実行するには、アーカイブからイベントを再生します。'), ('注文アカウントのルールで、共有アカウントのイベントバスに転送する。ルールはイベントに一致しているが、共有アカウントに届かず、FailedInvocations が増えている。原因はどれか。', [('共有アカウントのバスのポリシーで、注文アカウントからの PutEvents を許可していない', '受信側のバスで、発行元のアカウントか組織を許可する必要があります。'), ('共有アカウントのバスに、同じイベントパターンのルールを作成していない', '届いた後の配信先を決めるルールです。注文アカウントの FailedInvocations は増えません。'), ('2 つのアカウントの VPC の間に、ピアリング接続がない', 'EventBridge の間の転送は、VPC を通りません。'), ('共有アカウントのバスに、アーカイブを作成していない', 'アーカイブは再生のための設定です。イベントの受信には影響しません。')], 'アカウントをまたぐ送信には、受信側のイベントバスのポリシーが必要です。')]),

dict(skill='5.1.2 5.1.K2',
 t='|Kinesis と Lambda|の再試行に上限を設け、処理の停止を防ぐ',
 wrong='既定の設定で再試行を続ける',
 right='バッチを分割し、再試行を制限する',
 need='ストリームの不正な 1 件で、後続のレコードの処理を止めたくない',
 cmp='''
 k=kinesis:画面の操作 | e-=ci-loop:既定の設定／再試行の上限なし & b+=ci-split:イベントソースマッピング／分割と再試行の上限 | l=lambda:操作の集計
 . | f+=s3:失敗したレコード | .
 - k>e; e>l bad 再試行が続く
 + k>b; b>l 40 秒で再開; b>f 不正な 1 件''',
 prob='形式の違う 1 件を含むバッチの再試行が、24 時間続いた。処理が追い付かず、後続の 820 万件が保持期間を過ぎて失われた',
 key='「Kinesis を読む Lambda が、同じバッチの失敗で止まる」→ バッチの分割・再試行の上限・失敗時の送信先',
 kw=('エラーはないが、Kinesis を読む Lambda の IteratorAge が増え続ける', '並列化係数かシャードの数を増やす', '処理の速さが足りないときの対策'),
 d='''場 イベントは、保存して再処理できるようになりました。最後は、最も件数の多い画面の操作のイベントです。ある日、1 つのシャードの処理だけが止まりました。
場 新しいバージョンの画面が、形式の違うレコードを 1 件だけ送信していました。Lambda は、同じ 500 件のバッチを再試行し続けました。
し Lambda は、シャードの中の順序を守るため、失敗したバッチが終わるまで次に進みません。既定では、レコードの保持期間が終わるまで再試行します。
し 分割と再試行の上限を設定すると、停止は 40 秒で終わります。不正な 1 件は S3 に残り、後で調査できます。
ほ SQS の標準キューでは、失敗したメッセージだけがキューに戻り、ほかのメッセージは処理が進みます。順序が不要なら、SQS が向きます。
試 「再試行の上限に達したレコードを、内容ごと保存したい」→ 失敗時の送信先に、Amazon S3 を指定します。''',
 fig=dict(title='|バッチの分割|で不正な 1 件を特定し、S3 に隔離する', g='''
 w=ec2:Amazon EC2／通販の Web | k=kinesis:Amazon Kinesis Data Streams／画面の操作 | b=ci-split:イベントソースマッピング／500 件のバッチを分割 | l=lambda:AWS Lambda／操作の集計 | .
 . | . | f=s3:Amazon S3／失敗したレコード | m=cloudwatch:CloudWatch アラーム／IteratorAge が 5 分超過 | .
 . | . | . | n=sns:Amazon SNS／遅れの通知 | u=users:オンコール担当者
 [region] *
 w>k 1; k>b 2; b>l 3; b>f 4; l>m 5; m>n; n>u''', steps=['通販の Web が、画面の操作を Kinesis に送信します。不正な 1 件は、1 つのシャードに入ります。', 'イベントソースマッピングが、シャードごとに、最大 500 件のバッチを読み取ります。', '関数が失敗すると、イベントソースマッピングがバッチを 2 つに分割して再試行し、不正な 1 件まで絞ります。', '5 回再試行しても失敗したレコードを S3 に保存し、次のレコードに進みます。', 'IteratorAge が 5 分を超えると、CloudWatch アラームと SNS で担当者に通知します。'], d='''し Kinesis の保持期間は、既定で 24 時間です。7 日に延ばすと、原因を直した後に、残っているレコードを読み直せます。
し 並列化係数は、1 つのシャードから同時に処理するバッチの数で、最大 10 です。パーティションキーごとの順序は守られます。
ほ DynamoDB Streams のイベントソースマッピングにも、同じ設定があります。保持期間は 24 時間で、延長できません。
試 「複数のアプリが同じストリームを読み、読み取りの上限を超える」→ 拡張ファンアウトで、アプリごとに専用の読み取りの帯域を割り当てます。
注 分割と再試行で、成功したレコードも、もう一度処理されることがあります。Lambda 関数の処理は、べき等にします。'''),
 code=dict(title='イベントソースマッピングに、|再試行の上限|を設定する', sec='CloudFormation ・ AWS Lambda', cap='不正なレコードで処理を止めない、Kinesis のイベントソースマッピングの設定', lang='yaml', src='''ReadClicks:
  Type: AWS::Lambda::EventSourceMapping
  Properties:
    EventSourceArn: !GetAtt Clicks.Arn
    FunctionName: !Ref Reader
    StartingPosition: TRIM_HORIZON
    BatchSize: 500
    MaximumBatchingWindowInSeconds: 5
    ParallelizationFactor: 4
    BisectBatchOnFunctionError: true
    MaximumRetryAttempts: 5
    MaximumRecordAgeInSeconds: 3600
    FunctionResponseTypes: [ ReportBatchItemFailures ]
    DestinationConfig:
      OnFailure: { Destination: !GetAtt FailedBucket.Arn }''', marks=[(10, 'BisectBatchOnFunctionError', '失敗したバッチを 2 つに分割します。分割は、再試行の回数に数えません。'), (11, 'MaximumRetryAttempts', '既定は -1 です。レコードの保持期間が終わるまで、再試行を続けます。'), (15, 'OnFailure', 'S3 には、元のレコードも保存します。SQS と SNS では、位置の情報だけです。')], d='''し `ReportBatchItemFailures` を設定すると、関数が返したシーケンス番号の位置から再試行します。成功したレコードの重複した処理が減ります。
し `MaximumRecordAgeInSeconds` の 3600 は、1 時間より古いレコードの処理をやめて、失敗時の送信先に送る設定です。
ほ 非同期呼び出しの失敗時の送信先は、関数に設定します。Kinesis の失敗時の送信先は、イベントソースマッピングに設定します。
注 `StartingPosition` を `LATEST` にすると、マッピングを作成している間のレコードを読み落とすことがあります。`TRIM_HORIZON` なら、先頭から読みます。'''),
 table=dict(title='Lambda の|呼び出し方|ごとに、失敗したときの動作を比べる', cols=['呼び出し方', '既定の動作', '失敗したイベントの扱い'], rows=[('同期（API Gateway）', '呼び出し元にエラーを返す', '呼び出し元で再試行'), ('非同期（S3・EventBridge）', '2 回再試行する', '失敗時の送信先か DLQ に保存'), ('SQS のキュー', '可視性タイムアウトの後に再受信', 'キューの DLQ に移動'), ('Kinesis・DynamoDB Streams', '保持期間が終わるまで再試行', '失敗時の送信先に保存'), ('Step Functions', 'Retry の定義のとおりに再試行', 'Catch で別のステップに進む')], hi=3, d='''し 非同期呼び出しでは、イベントを最長 6 時間、内部のキューに保存します。再試行の回数は、0〜2 回で設定できます。
ほ 失敗時の送信先には、関数の応答やエラーの詳細も送信します。DLQ に送信するのは、元のイベントの内容だけです。
試 「API Gateway から呼び出した関数の失敗は、だれが再試行するか」→ 呼び出し元です。Lambda は、同期呼び出しを再試行しません。
注 SQS のキューを読む Lambda では、DLQ をキューに設定します。関数の DLQ は、非同期呼び出しだけで使われます。'''),
 quiz=[('Kinesis Data Streams を読む Lambda 関数が、形式の違う 1 件のために、1 つのシャードで止まっている。ほかのレコードの処理を続け、不正なレコードは後で調査したい。どうするか。', [('イベントソースマッピングに、バッチの分割・再試行の上限・失敗時の送信先を設定する', '不正な 1 件だけを保存先に送り、後続のレコードの処理に進めます。'), ('止まっているシャードを、2 つに分割する', '不正なレコードは、元のシャードに残ります。処理は止まったままです。'), ('イベントソースマッピングの並列化係数を、10 に増やす', '処理の遅れを減らす設定です。失敗したバッチの再試行は続きます。'), ('Lambda 関数に、デッドレターキューを設定する', '関数の DLQ は、非同期呼び出し用です。Kinesis の読み取りでは使われません。')], 'ストリームの読み取りでは、分割・再試行の上限・失敗時の送信先を設定します。'), ('S3 イベント通知で起動する Lambda 関数が、外部の API の障害で失敗した。再試行も失敗し、イベントは残っていない。今後は、エラーの詳細と一緒に保存したい。どうするか。', [('関数の非同期呼び出しに、失敗時の送信先として SQS キューを設定する', '再試行がすべて失敗すると、イベントとエラーの詳細をキューに送信します。'), ('関数の非同期呼び出しの最大再試行回数を、5 回に増やす', '非同期呼び出しの再試行は、最大 2 回です。失敗したイベントも残りません。'), ('イベントソースマッピングに、失敗時の送信先を設定する', 'S3 の通知は非同期呼び出しで、イベントソースマッピングを使いません。'), ('S3 バケットのバージョニングを有効にする', 'オブジェクトの以前のバージョンは残りますが、失敗したイベントは残りません。')], '非同期呼び出しの失敗は、関数の失敗時の送信先に保存します。')])]
SERVICES = [('health', 'AWS Health', '自分のリソースに影響する、AWS の障害と予定を通知する'),
 ('cloudtrail', 'AWS CloudTrail', '重要な API の操作を記録し、EventBridge にイベントを送る'),
 ('eventbridge', 'Amazon EventBridge', '条件でイベントを選んで配信し、アーカイブから再生する'),
 ('sns', 'Amazon SNS', '同じ通知を、すべての受信側に配信する'),
 ('sqs', 'Amazon SQS', '受信側が処理するまで、メッセージを保存する'),
 ('kinesis', 'Amazon Kinesis Data Streams', '大量のイベントを順序どおりに保存し、複数の処理に渡す'),
 ('sfn', 'AWS Step Functions', '承認と再試行のある対応を、ワークフローとして実行する'),
 ('lambda', 'AWS Lambda', 'イベントを受け取り、べき等な処理を実行する')]
SOURCES = ['https://docs.aws.amazon.com/health/latest/ug/choosing-a-region.html|AWS Health：リージョンごとの EventBridge ルール',
 'https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html|EventBridge：CloudTrail 経由のイベント',
 'https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html|SNS：メッセージ配信の再試行',
 'https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagegroupid-property.html|SQS：メッセージグループ ID',
 'https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html|SQS：デッドレターキュー',
 'https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html|Step Functions：タスクトークンでの待機',
 'https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-archive.html|EventBridge：アーカイブと再生',
 'https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cross-account.html|EventBridge：アカウント間のイベントの送受信',
 'https://docs.aws.amazon.com/lambda/latest/dg/kinesis-on-failure-destination.html|Lambda：Kinesis の失敗したレコードの保存']
