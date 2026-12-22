# -*- coding: utf-8 -*-
"""DOP-C02 分野5 その1（タスク 5.1：イベントの発生元と、通知・処理）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-5a', task='5.1', title='イベントの処理', part_title='分野5 その1', task_ja='イベントの発生元を管理し、イベントの処理・通知・対応を行う',
 hero=('起きたことを、', '取りこぼさず次へ渡す'), hero_sub='AWS Health・AWS CloudTrail・Amazon EventBridge・Amazon SQS・Amazon SNS・Amazon Kinesis Data Streams・AWS Step Functions',
 intro='決まった対応は、自動で動くようになりました。次は、数が多く、つながりの長い出来事です。みなと商店グループでは、1 日に 2,300 万件のイベントが流れ、そのうち何件が消えたかを、だれも知りません。このデッキでは、AWS からの知らせ、操作の検知、渡し方の選び方、順番と失敗、対応の流れ、アカウントをまたぐ共有、流れの失敗を扱います。',
 how_title='イベントは、|出す・渡す・処理する|に分ける',
 how=[('1. 出す', 'blue', 'health:AWS から|予定と障害 -> cloudtrail:操作から|だれが', ['AWS の予定と障害を、受け取ります。', '大事な操作を、起きたときに知ります。', 'アプリからも、同じ形で出します。']),
      ('2. 渡す', 'purple', 'eventbridge:振り分け|型 -> sqs:ためる|相手ごと', ['選んで渡すのか、全部渡すのかを決めます。', '受ける側が止まっても、残るようにします。', '後からやり直せるようにします。']),
      ('3. 処理する', 'green', 'sfn:流れ|状態を持つ -> lambda:処理|冪等', ['2 回届いても、同じ結果にします。', '失敗したものは、取り分けます。', '人の判断が要る所で、止まります。'])],
 how_note='「多くの相手に同じものを」は SNS、「内容で選んで」は EventBridge、「1 つの処理でためて」は SQS、「順番に、何度も読む」は Kinesis です。どれも「少なくとも 1 回」が基本なので、受ける側を冪等にします。',
 goal='1 日 2,300 万件、消えたのは 0 件', back='7 の間違いを直した構成',
 zones=[('出す', 'blue', 1, ['①health:AWS Health|オレゴンで受ける', '②cloudtrail:CloudTrail|大事な操作', '④ecs:アプリ|注文の出来事']),
        ('渡す', 'purple', 1, ['③eventbridge:EventBridge|型で選ぶ', '⑥eventbridge:共有のバス|組織で 1 つ', '⑦kinesis:Kinesis|順番に残す']),
        ('処理する', 'green', 1, ['⑤sfn:対応の流れ|承認つき', '④sqs:SQS|失敗を取り分ける', '⑦lambda:Lambda|分けてやり直す'])],
 links=['a>d', 'b>e', 'd>g', 'f>i'],
 goal_note='みなと商店グループのイベントの完成図です。左から、出す、渡す、処理するしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('届いた数と、', '終わった数を比べる'),
 rules=[('受ける側は、必ず冪等にする', '多くのサービスは、2 回以上届くことがある'), ('失敗の行き先を、先に決める', 'デッドレターキューがなければ、失敗は静かに消える'), ('間にためる場所を置く', '出す側と処理する側の、速さの違いを受け止める')],
 next='次は「分野5 その2・設定変更での対応」（タスク 5.2）',
 terms={'AWS Health': '自分のアカウントに関係する、AWS の障害と予定を知らせるサービス', 'イベント駆動': '起きた出来事をきっかけに、次の処理が動く作り方', 'ファンアウト': '1 つの出来事を、同時に複数の相手へ配ること', 'ストリーミング': '記録を順番に流し、続けて処理すること', 'メッセージグループ': 'SQS FIFO で、順番を守る単位', '毒入りメッセージ': '何度処理しても失敗し、後ろを止めてしまうメッセージ', 'アーカイブと再生': 'EventBridge で、過去のイベントを残し、もう一度流す機能', '補償': '途中で失敗したときに、前の段の結果を取り消す処理', 'シャード': 'Kinesis の流れを分ける単位。この中で順番が守られる', '冪等性': '同じ処理を何度行っても、結果が変わらない性質'})
CASES = [
dict(skill='5.1.K1 5.1.1', wrong='AWS からのメールを待つ', right='全社の分を 1 か所で受ける',
 need='AWS の障害と予定を、全アカウント分、担当のチームにすぐ届けたい',
 L=[('health', 'メール', '管理者 1 人'), ('users', '休暇中', ''), ('ci-warn', '予定どおり停止', '')], Lc=['65 アカウント分', '2 週間前に届いていた'],
 R=[('health', '① 組織の表示', '委任管理者'), ('eventbridge', '1 つのルール', 'オレゴン'), ('ci-list', '担当の予定表', '')], Rc=['見落とし 0 件', '障害は当番へ'],
 prob='EC2 の廃止の予定が、2 週間前にメールで届いていたが、受けた 1 人が休暇中で、在庫の台が予定どおり止まった',
 key='「自分のリソースに影響する AWS の予定・障害」→ AWS Health ＋ EventBridge（組織の表示で全アカウント）',
 kw=('EC2 の廃止の予定で、自動で停止・開始したい', 'AWS Health のイベント → EventBridge → SSM Automation', '公開の状況の画面では、自分への影響は分からない'),
 story='夜の呼び出しは、月 3 回になりました。そのうちの 1 回は、少し悔しいものでした。在庫のサーバーが止まったのは、AWS が 2 週間前に知らせた「廃止の予定」の日だったのです。知らせのメールは、休暇中の 1 人だけに届いていました。',
 fig=dict(title='|予定・障害・お知らせ|を分けて届ける',
  groups=[('acct', '運用のアカウント（委任管理者）', 1, 0, 3, 2)],
  nodes=dict(h=('health', 'AWS Health', '65 アカウント分', 0, 1), o=('orgs', '組織の表示', '', 0, 0), b=('eventbridge', 'オレゴンのルール', '1 つで全リージョン', 1, 1), k=('eventbridge', '予備のルール', 'バージニア北部', 1, 2), i=('ci-warn', '障害', 'issue', 2, 0), s=('ci-list', '予定', 'scheduledChange', 2, 1), n=('ci-doc', 'お知らせ', '通知', 2, 2), m=('ssm', '予定より前に', '止めて起こす', 3, 1), a=('sns', '当番', '', 4, 0), c=('ci-list', '作業の予定表', '', 4, 1), w=('ci-chat', '週のまとめ', '', 4, 2), d=('cloudwatch', '障害の数値と並べる', '', 3, 0)),
  edges=[('o', 'h', None, ''), ('h', 'b', 1, ''), ('b', 'k', None, 'dash'), ('b', 'i', None, ''), ('b', 's', 2, ''), ('b', 'n', None, ''), ('i', 'd', 3, ''), ('d', 'a', None, ''), ('s', 'm', 4, ''), ('m', 'c', None, ''), ('n', 'w', 5, '')],
  steps=['組織の表示を有効にし、運用のアカウントに任せます。Health のイベントは、起きたリージョンとオレゴンの両方に届きます。', '種類で分けます。', '障害は、自分の数値と並べて、当番に知らせます。', '廃止の予定は、都合のよい夜に、先に止めて起こします。', 'お知らせは、週に 1 回まとめます。']),
 code=dict(title='|廃止の予定|で、手順を始める', sec='AWS CloudFormation ・ EventBridge（オレゴン）', cap='EC2 の廃止の予定を受けて、ランブックを始めるもの', lang='yaml',
  src='''Ec2Retire:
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
      - Id: plan
        Arn: !Ref RetirePlanStateMachine
        RoleArn: !GetAtt StartRole.Arn
        DeadLetterConfig: { Arn: !GetAtt Lost.Arn }
        InputTransformer:
          InputPathsMap: { ids: "$.resources", acct:
            "$.detail.affectedAccount", start: "$.detail.startTime" }
          InputTemplate: '{"ids":<ids>,"acct":<acct>,"start":<start>}' ''', marks=[(5, 'aws.health', '自分のアカウントに関係する分だけが届きます。'), (9, 'scheduledChange', '障害は issue、お知らせは accountNotification です。'), (20, 'affectedAccount', '組織の表示では、影響を受けたアカウントの番号が入ります。')]),
 table=dict(title='AWS の状態を知る場所を、|範囲|で分ける', cols=['場所', '範囲', '使い方'], rows=[('AWS Health のイベント', '自分のリソース', 'EventBridge で自動化'), ('AWS Health Dashboard', '自分と公開の両方', '人が見る'), ('AWS Health API', '自分と組織', 'ビジネス以上のサポート契約'), ('Trusted Advisor', '改善の候補', '費用・上限・安全'), ('CloudWatch', '自分の数値', '影響の大きさを確かめる')], hi=0),
 quiz=[('Organizations の 65 のアカウントで、EC2 の廃止の予定を 1 か所で受け、決めた手順を自動で始めたい。管理アカウントでの作業は避ける。どうするか。',
  [('AWS Health の組織の表示を有効にして委任管理者を決め、そのアカウントの EventBridge のルールで受ける', '全アカウント分のイベントが、1 つのアカウントに届きます。'), ('各アカウントのルートのメールを、1 人に転送する', '自動の手順が始まらず、見落としも残ります。'), ('CloudWatch の StatusCheckFailed に、アラームを付ける', '止まった後に分かるもので、予定は分かりません。'), ('公開の状況の画面を、毎時間確かめる', '自分の台への影響は、分かりません。')]),
  ('EC2（EBS から起動）に「インスタンスの廃止の予定」が届いた。廃止の日の前に、短い停止で済ませたい。どうするか。',
  [('予定の前の都合のよい時間に、停止して、もう一度開始する', '新しいホストで動きます。再起動だけでは、同じホストのことがあります。'), ('OS の中から、再起動する', '同じホストのままのことがあり、予定が残ります。'), ('予定を無視する', '予定の日に、止まります。'), ('インスタンスの種類の名前（タグ）を変える', 'タグは、ホストを変えません。')])]),

dict(skill='5.1.1 5.1.K1', wrong='記録を後で読む', right='大事な操作は起きたときに知る',
 need='記録の停止や鍵の漏れのような、すぐ動くべき出来事に、数分で対応したい',
 L=[('cloudtrail', '記録', ''), ('users', '月 1 回の確認', ''), ('ci-warn', '停止から 23 日', '')], Lc=['証拠がない', '鍵は使われ続けた'],
 R=[('cloudtrail', '② 操作', ''), ('eventbridge', '7 つの型', ''), ('lambda', '戻す・止める', '')], Rc=['4 分で再開', '鍵は 2 分で無効'],
 prob='退職した人の鍵で証跡が止められたが、記録の確認は月に 1 回で、23 日間、何が行われたか分からなくなった',
 key='「CloudTrail が止められたら、自動で再開」→ EventBridge（StopLogging）→ Lambda か SSM Automation',
 kw=('アクセスキーが公開のリポジトリで見つかった知らせ', 'AWS Health の AWS_RISK_CREDENTIALS_EXPOSED を EventBridge で受ける', '読み取りの API は、設定しないと届かない'),
 story='AWS からの知らせは、届くようになりました。では、自分たちの側の出来事はどうでしょう。月に 1 回の記録の確認で、空白が見つかりました。23 日前に、だれかが証跡を止めていたのです。止めた人の記録だけが、最後に残っていました。',
 fig=dict(title='|止める・知らせる・調べる|を同時に',
  groups=[('acct2', '各アカウント', 0, 0, 1, 2), ('acct', 'セキュリティのアカウント', 2, 0, 4, 2)],
  nodes=dict(t=('cloudtrail', '証跡の停止', 'StopLogging', 0, 0), k=('health', '鍵の漏れ', 'Health から', 0, 1), g=('guardduty', '怪しい利用', '', 0, 2), r=('eventbridge', 'ルール', '7 つの型', 1, 1), b=('eventbridge', '共通のバス', '', 2, 1), a1=('lambda', '証跡を再開', '', 3, 0), a2=('lambda', '鍵を無効に', '消さずに止める', 3, 1), a3=('sfn', '調査の流れ', '', 3, 2), n=('sns', '当番へ', '', 4, 0), c=('ci-check', '結果の確認', '', 4, 1), d=('detective', '前後の動き', '', 4, 2), p=('orgs', 'SCP で防ぐ', '次から', 2, 0)),
  edges=[('t', 'r', None, ''), ('k', 'r', 1, ''), ('g', 'r', None, ''), ('r', 'b', 2, ''), ('b', 'a1', None, ''), ('b', 'a2', 3, ''), ('b', 'a3', None, ''), ('a1', 'n', None, ''), ('a2', 'c', 4, ''), ('a3', 'd', 5, ''), ('p', 'b', None, 'dash')],
  steps=['操作・知らせ・検出を、同じ形で受けます。', 'セキュリティのアカウントに集めます。', '証跡は再開し、鍵は無効にします。消すと、後で調べられません。', '本当に止まったかを確かめます。', '同時に調査を始めます。止まっている間の動きも追います。']),
 code=dict(title='|止まったら、すぐ再開|する', sec='Python ・ EventBridge から呼ぶ Lambda', cap='証跡の停止を戻し、止めた人を知らせるもの', lang='python',
  src='''# 型: {"source":["aws.cloudtrail"],
#      "detail":{"eventName":["StopLogging","DeleteTrail",
#      "UpdateTrail","PutEventSelectors"]}}
import boto3, json, os

SNS = boto3.client("sns")

def handler(event, context):
    d = event["detail"]
    who = d["userIdentity"].get("arn", "不明")
    name = d["requestParameters"].get("name", "")
    done = "人の確認が必要"
    if d["eventName"] == "StopLogging" and not d.get("errorCode"):
        ct = boto3.client("cloudtrail", region_name=d["awsRegion"])
        ct.start_logging(Name=name)
        ok = ct.get_trail_status(Name=name)["IsLogging"]
        done = "再開した" if ok else "再開できない"
    SNS.publish(TopicArn=os.environ["TOPIC"],
        Subject="CloudTrail の変更",
        Message=json.dumps({"操作": d["eventName"], "人": who,
            "証跡": name, "結果": done}, ensure_ascii=False))''', marks=[(13, 'errorCode', '断られた操作にも、イベントは届きます。成功したときだけ、戻します。'), (15, 'start_logging', 'もう動いていても、失敗しません。2 回届いても安全です。'), (16, 'IsLogging', '戻したつもりで終わらせず、状態を確かめます。')]),
 table=dict(title='すぐ動くべき出来事と、|最初の動き|', cols=['出来事', '発生元', '最初の動き'], rows=[('証跡の停止', 'CloudTrail の StopLogging', '再開して、止めた鍵を無効に'), ('鍵の漏れ', 'Health の RISK_CREDENTIALS_EXPOSED', '鍵を無効に'), ('ルートの利用', 'サインインのイベント', '本人に確認'), ('怪しい通信', 'GuardDuty Finding', '台を隔離'), ('KMS のキーの削除の予約', 'ScheduleKeyDeletion', '取り消して確認')], hi=1),
 quiz=[('だれかが CloudTrail の証跡を止めたら、数分以内に自動で再開し、知らせたい。どうするか。',
  [('EventBridge で StopLogging のイベントを受け、Lambda で StartLogging を呼んで SNS に知らせる', '操作のイベントから、すぐに動けます。'), ('S3 のログを、毎日 Athena で調べる', '気付くまで、最大 1 日かかります。'), ('CloudTrail のログファイルの検証を有効にする', '改ざんが分かるだけで、再開はしません。'), ('CloudWatch の CPU のアラームを使う', '証跡の停止とは、関係しません。')]),
  ('公開のリポジトリに、IAM ユーザーのアクセスキーが載った。AWS Health から知らせが来た。最初に行うことはどれか。',
  [('キーを無効にし、CloudTrail で使われた跡を調べてから、作り直す', 'すぐに使えなくして、調べる材料も残します。'), ('リポジトリの該当の行を消す', '履歴に残り、もう写されているかもしれません。'), ('IAM ユーザーのパスワードを変える', 'アクセスキーは、そのまま使えます。'), ('次の月の確認まで待つ', 'その間に、使われます。')])]),

dict(skill='5.1.K2', wrong='どこでも同じ渡し方にする', right='受け手の数と順番で選ぶ',
 need='出来事の種類ごとに、失わず、余分な作りもない渡し方を選びたい',
 L=[('sns', '全部 SNS', ''), ('ci-warn', '止まると消える', ''), ('ci-warn', '順番も不明', '')], Lc=['在庫が 1,900 件ずれる', '後から読めない'],
 R=[('sqs', '③ ためる', '1 つの処理'), ('eventbridge', '選んで配る', '多くの相手'), ('kinesis', '順に残す', '何度も読む')], Rc=['消えた件数 0', '新しい相手も過去から'],
 prob='全部を SNS から直接 HTTP で送っていたため、在庫の側が 2 時間止まった間の通知が消え、在庫が 1,900 件ずれた',
 key='「同じ出来事を複数へ、止まっても失わない」→ SNS（または EventBridge）→ 相手ごとの SQS',
 kw=('順番に、複数の処理が、同じ記録を、過去の分から読む', 'Kinesis Data Streams', '1 回だけ・順番どおりに 1 つの処理なら SQS FIFO'),
 story='大事な操作には、数分で動けるようになりました。ところが在庫の担当から、「数が合わない」と連絡が来ます。1,900 件のずれです。調べると、在庫の側が 2 時間止まった間の「注文できた」の知らせが、どこにも残っていませんでした。',
 fig=dict(title='|3 つの渡し方|を、組み合わせる',
  groups=[('n', '渡す', 1, 0, 2, 2)],
  nodes=dict(o=('ecs', '注文', '', 0, 1), t=('sns', 'ファンアウト', '同じものを全員へ', 1, 0), b=('eventbridge', '振り分け', '内容で選ぶ', 1, 1), k=('kinesis', 'ストリーミング', '順番・7 日残す', 1, 2), q1=('sqs', '在庫のキュー', '', 2, 0), q2=('sqs', '配送のキュー', '冷蔵だけ', 2, 1), q3=('ci-list', '読む位置', '読み手ごと', 2, 2), w1=('lambda', '在庫', '止まっても残る', 3, 0), w2=('lambda', '配送', '', 3, 1), w3=('flink', '売れ行き', '', 3, 2), w4=('lambda', '不正の検知', '過去から読む', 4, 2), d=('sqs', '失敗の置き場', '', 4, 0), m=('cloudwatch', '最も古い待ち', '', 4, 1)),
  edges=[('o', 't', None, ''), ('o', 'b', 1, ''), ('o', 'k', None, ''), ('t', 'q1', 2, ''), ('q1', 'w1', None, ''), ('b', 'q2', 3, ''), ('q2', 'w2', None, ''), ('k', 'q3', 4, ''), ('q3', 'w3', None, ''), ('w3', 'w4', None, ''), ('w1', 'd', 5, ''), ('w2', 'm', None, '')],
  steps=['注文は、出来事を出すだけです。だれが使うかは知りません。', '全員に同じものを配ります。相手ごとのキューで、止まっても残します。', '冷蔵の注文だけのように、内容で選んで渡します。', '順番が大事な記録は、流れに残します。読み手は、それぞれの位置から読みます。', '失敗は取り分け、待ちの長さを監視します。']),
 code=dict(title='|選んで、ためて|から渡す', sec='AWS CloudFormation ・ EventBridge と SQS', cap='冷蔵の注文だけを、配送のキューに渡すもの', lang='yaml',
  src='''ToCold:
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
    { deadLetterTargetArn: !GetAtt ColdDlq.Arn, maxReceiveCount: 5 } }''', marks=[(9, 'chilled', '値のどれかに合えば選びます。注文の側は、何も変えません。'), (11, 'exists', '試験の印のない注文だけを選びます。'), (15, 'DeadLetter', 'キューに届けられなかった分です。処理に失敗した分とは、別の置き場にします。')]),
 table=dict(title='渡し方を、|4 つの問い|で選ぶ', cols=['問い', 'SQS', 'SNS', 'EventBridge', 'Kinesis'], rows=[('受け手の数', '1 つの処理', '多数', '多数（ルールごと）', '多数'), ('残る期間', '最長 14 日', '残らない', 'アーカイブ', '最長 365 日'), ('順番', 'FIFO で守る', 'FIFO で守る', '標準のバスは守らない', 'シャードの中で守る'), ('中身で選ぶ', 'できない', 'フィルター', '細かい型', '読む側で選ぶ'), ('もう一度読む', '消すまで', 'できない', '再生', 'できる')], hi=1),
 quiz=[('注文の出来事を、在庫・会計・分析の 3 つが使う。会計は、3 日止まることがある。止まっている間の分も、後で処理したい。注文の側は変えない。どうするか。',
  [('SNS のトピックから、3 つの SQS のキューに配り、保持の期間を 3 日より長くする', '会計のキューにたまり、戻ってから処理できます。'), ('SNS から、会計の HTTP の入口に直接送る', '再試行の後、失われます。'), ('3 つの処理が、1 つの SQS のキューを読む', '1 つのメッセージは、どれか 1 つの処理にしか渡りません。'), ('注文が、会計の戻るのを待つ', '注文が、止まります。')]),
  ('機器の記録を、機器ごとに順番どおりに処理する。後から作る分析の処理でも、過去 5 日分を最初から読みたい。毎秒 1 万件ある。どれを使うか。',
  [('Kinesis Data Streams（機器の番号をパーティションキーにし、保持を 7 日にする）', '順番を守り、新しい読み手も過去から読めます。'), ('SQS 標準キュー', '順番が保証されず、処理すると消えます。'), ('SNS の標準トピック', '残らないので、過去の分は読めません。'), ('Lambda を直接、同期で呼ぶ', '記録が残らず、後からは読めません。')])]),

dict(skill='5.1.2', wrong='失敗しても順番を守り続ける', right='順番の単位を分け、取り分ける',
 need='同じ注文の中の順番は守り、1 つの失敗で、ほかの注文を止めないようにしたい',
 L=[('sqs', 'FIFO', 'グループ 1 つ'), ('sqs', '!壊れた 1 件', ''), ('ci-warn', '全部が待つ', '')], Lc=['4 日間くり返す', '待ち 31 万件'],
 R=[('sqs', '④ 注文ごと', 'グループ'), ('lambda', '冪等', ''), ('sqs', '5 回で取り分け', '')], Rc=['ほかは止まらない', '直して戻せる'],
 prob='全部を 1 つのメッセージグループにしたため、壊れた 1 件が何度も失敗し、後ろの 31 万件が 4 日間待った',
 key='「順番を守りつつ、並べて処理」→ FIFO のメッセージグループ ID を、注文や顧客の番号にする',
 kw=('失敗が何度も戻ってくる', 'デッドレターキューに移し、後で再処理', 'FIFO の重複の除去は 5 分間だけ'),
 story='渡し方を分け、在庫の数は合うようになりました。会計は、順番が大事なので SQS FIFO にしました。4 日後、会計の画面が止まっていることに気付きます。金額が空の注文が 1 件だけあり、その後ろで 31 万件が、順番を守って待っていました。',
 fig=dict(title='|注文ごと|に順番を守る',
  groups=[('n', 'SQS FIFO', 1, 0, 2, 2)],
  nodes=dict(o=('ecs', '注文', '', 0, 1), a=('ci-list', '注文 A', '作成 → 支払い', 1, 0), b=('ci-warn', '注文 B', '金額が空', 1, 1), c=('ci-list', '注文 C', '作成 → 取消', 1, 2), g=('ci-key', 'グループ', '注文の番号', 0, 0), l1=('lambda', '会計', '', 3, 0), l2=('lambda', '会計', '5 回失敗', 3, 1), l3=('lambda', '会計', '', 3, 2), d=('sqs', '失敗の置き場', '14 日', 4, 1), t=('dynamodb', '処理ずみの番号', '', 4, 0), f=('ci-loop', '直して戻す', '', 4, 2), s=('cloudwatch', '最も古い待ち', '10 分で通知', 2, 1)),
  edges=[('o', 'g', None, ''), ('o', 'a', None, ''), ('o', 'b', 1, ''), ('o', 'c', None, ''), ('a', 'l1', 2, ''), ('b', 's', None, ''), ('s', 'l2', None, 'bad'), ('c', 'l3', None, ''), ('l1', 't', 3, ''), ('l2', 'd', 4, ''), ('d', 'f', 5, '')],
  steps=['注文の番号を、メッセージグループにします。', '違う注文は、同時に処理します。同じ注文の中だけ、順番を守ります。', '処理した番号を残し、2 回届いても 1 回だけ記録します。', '5 回失敗した 1 件だけを、取り分けます。ほかの注文は進みます。', '中身を直し、元のキューに戻します。']),
 code=dict(title='|1 回だけ書く|ことを、表で守る', sec='Python ・ SQS FIFO と DynamoDB', cap='同じ番号は 1 回だけ記録し、グループの途中で止めるもの', lang='python',
  src='''import json, boto3

table = boto3.resource("dynamodb").Table("ledger")
ex = table.meta.client.exceptions
def handler(event, context):
    failed, stop = [], set()
    for m in event["Records"]:
        group = m["attributes"]["MessageGroupId"]
        try:
            if group in stop:
                raise RuntimeError("前の分が失敗")
            b = json.loads(m["body"])
            table.put_item(
                Item={"id": b["eventId"], "yen": int(b["yen"])},
                ConditionExpression="attribute_not_exists(id)")
        except ex.ConditionalCheckFailedException:
            pass                             # 処理ずみ
        except Exception:
            stop.add(group)
            failed.append({"itemIdentifier": m["messageId"]})
    return {"batchItemFailures": failed}''', marks=[(10, 'in stop', '同じ注文の後ろの分は、先に進めません。順番が崩れるからです。'), (15, 'not_exists', '同じ番号があれば、書きません。2 回届いても安全です。'), (19, 'stop.add', '失敗した注文だけを止め、ほかの注文は続けます。')]),
 table=dict(title='SQS の設定を、|起きること|で直す', cols=['起きること', '見る設定', '直し方'], rows=[('同じものが 2 回処理される', '可視性タイムアウト', '処理の時間より長く'), ('失敗が何度も戻る', 'maxReceiveCount', 'デッドレターキュー'), ('FIFO が遅い', 'メッセージグループ', '番号を細かく分ける'), ('空の取り出しで費用が増える', '待ち時間', 'ロングポーリング 20 秒'), ('直したものを戻したい', 'DLQ の再処理', '元のキューへ戻す')], hi=2),
 quiz=[('SQS FIFO のキューを Lambda で処理する。会計の記録は、顧客ごとに順番を守る必要がある。今は、待ちが増えても同時に 1 つしか動かない。どうするか。',
  [('MessageGroupId を、固定の値から顧客の番号に変える', 'グループごとに順番を守り、違う顧客は同時に処理できます。'), ('標準キューに変える', '顧客の中の順番も、守られません。'), ('Lambda の予約済み同時実行を増やす', 'グループが 1 つなら、同時に 1 つのままです。'), ('可視性タイムアウトを短くする', '同じものが、2 回処理されることが増えます。')]),
  ('デッドレターキューに 400 件たまった。原因のバグは直した。元のキューに戻して、もう一度処理したい。コードは書きたくない。どうするか。',
  [('SQS の DLQ の再処理（redrive）で、元のキューに戻す', '戻す速さも決められます。'), ('メッセージの保持を、14 日に延ばす', '残るだけで、処理されません。'), ('キューを消して、作り直す', '400 件が、失われます。'), ('maxReceiveCount を 100 にする', 'もう移った分は、戻りません。')])]),

dict(skill='5.1.2', wrong='1 つの関数で全部の対応をする', right='流れにして、判断で止める',
 need='調べる・止める・戻すの対応を、記録を残しながら、人の判断も入れて進めたい',
 L=[('lambda', '長い関数', '900 行'), ('ci-warn', '途中で失敗', ''), ('ci-warn', '半分だけ完了', '')], Lc=['どこまで終わったか不明', '承認ができない'],
 R=[('sfn', '⑤ 流れ', '状態が残る'), ('ci-check', '承認を待つ', ''), ('ci-loop', '取り消す', '')], Rc=['失敗の段が見える', '11 分で完了'],
 prob='怪しい台を隔離する関数が途中で失敗し、台は止まったが証拠の写しは取れておらず、原因を調べられなかった',
 key='「調査・承認・復旧を、順番に。記録も」→ Step Functions（並列・再試行・Catch・タスクトークンでの承認）',
 kw=('人の承認を待ってから続ける', '.waitForTaskToken（標準のワークフロー）', '運用の手順だけなら、SSM Automation の aws:approve も使える'),
 story='会計は順番どおりに、止まらず進むようになりました。次は、出来事への「対応」です。怪しい動きの台を隔離する関数は、900 行ありました。ある晩、途中で失敗します。台は止まりましたが、証拠の写しは取れていませんでした。',
 fig=dict(title='|順番・同時・承認|を、図で決める',
  groups=[('n', 'Step Functions', 1, 0, 4, 2)],
  nodes=dict(g=('guardduty', '検出', '重大', 0, 1), a=('ec2', '1. 通信を絞る', '隔離用の SG', 1, 1), b=('ebs', '2. 写しを取る', '', 2, 0), c=('ci-list', '2. 情報を集める', '', 2, 1), d=('ssm', '2. メモリの記録', '', 2, 2), h=('ci-check', '3. 人の判断', '30 分まで', 3, 1), t=('ec2', '4. 入れ替える', '', 4, 0), r=('ci-loop', '4. 元に戻す', '誤りのとき', 4, 1), f=('ci-warn', '失敗したら', '当番へ', 3, 2), l=('s3', '証拠の置き場', '消せない', 3, 0), z=('ci-file', '記録', '時刻つき', 4, 2)),
  edges=[('g', 'a', 1, ''), ('a', 'b', None, ''), ('a', 'c', 2, ''), ('a', 'd', None, ''), ('b', 'l', None, ''), ('c', 'h', 3, ''), ('h', 't', 4, ''), ('h', 'r', None, ''), ('d', 'f', 5, ''), ('r', 'z', None, '')],
  steps=['最初に、通信を絞ります。電源は切りません。メモリの中の証拠が消えるからです。', '写し・情報・メモリの記録を、同時に集めます。', '人が、本物かを判断します。30 分答えがなければ、安全な側に進めます。', '本物なら、新しい台に入れ替えます。誤りなら、元に戻します。', 'どの段で失敗しても、当番に知らせます。']),
 code=dict(title='|同時・承認・失敗|を、定義に書く', sec='AWS Step Functions ・ ステートマシンの定義', cap='写しを取った後、人の答えを待つもの', lang='json',
  src='''{ "StartAt": "Isolate", "States": {
  "Isolate": { "Type": "Task", "Next": "Evidence",
"Resource": "arn:aws:states:::aws-sdk:ec2:modifyInstanceAttribute",
    "Parameters": { "InstanceId.$": "$.id",
      "Groups": ["sg-quarantine"] }, "ResultPath": null,
    "Retry": [ { "ErrorEquals": ["States.ALL"], "MaxAttempts": 3,
      "BackoffRate": 2 } ],
    "Catch": [ { "ErrorEquals": ["States.ALL"], "Next": "Call" } ] },
  "Evidence": { "Type": "Parallel", "ResultPath": "$.ev",
    "Branches": "（写し・情報・メモリの 3 つ）", "Next": "Ask" },
  "Ask": { "Type": "Task", "TimeoutSeconds": 1800,
"Resource": "arn:aws:states:::sqs:sendMessage.waitForTaskToken",
    "Parameters": { "QueueUrl": "https://sqs…/approval",
      "MessageBody": { "id.$": "$.id",
        "token.$": "$$.Task.Token" } },
    "Catch": [ { "ErrorEquals": ["States.Timeout"],
      "ResultPath": "$.err", "Next": "Replace" } ],
    "Next": "Judge" },
  "…": "Judge・Replace・Restore・Call は省略" } }''', marks=[(3, 'aws-sdk', 'AWS の API を、関数を書かずに呼べます。'), (12, 'TaskToken', '答えが返るまで待ちます。待つ間の料金は、かかりません。'), (16, 'Timeout', '30 分答えがなければ、入れ替える側に進みます。')], note='構成を見やすくするため、一部を省略した形です。'),
 table=dict(title='対応の流れを、|道具の得意|で選ぶ', cols=['道具', '得意なこと', '向かないこと'], rows=[('Step Functions（標準）', '長い流れ・承認・並列・記録', '毎秒数千の短い処理'), ('Step Functions（Express）', '短くて数が多い', '承認の待ち・5 分を超える'), ('SSM Automation', '運用の手順・サーバーの中', '複雑な分岐とデータの加工'), ('Lambda durable functions', 'コードで書く、続きのある処理', '図で見せたい流れ'), ('EventBridge だけ', '1 つの出来事に 1 つの動作', '順番のある対応')], hi=0),
 quiz=[('GuardDuty の重大な検出を受け、台を隔離し、スナップショットを取り、担当者の承認の後に終了したい。承認は、最長 1 日待つ。失敗した段が分かるようにする。どうするか。',
  [('EventBridge から Step Functions の標準ワークフローを始め、承認はタスクトークンで待つ', '状態と記録が残り、待つ間の料金もかかりません。'), ('1 つの Lambda で全部を行い、承認まで sleep する', '1 日は待てず、途中の失敗も見えません。'), ('Step Functions の Express ワークフローを使う', '最長 5 分で、承認を待てません。'), ('SNS で、担当者に全部を頼む', '自動で行えることまで、人の作業になります。')]),
  ('怪しい動きのある EC2 への対応で、最初に行うことはどれか。後で、原因を調べる予定がある。',
  [('通信を絞る専用のセキュリティグループに変え、EBS のスナップショットとメモリの記録を取る', '広がりを止め、証拠も残します。'), ('すぐに、インスタンスを終了する', 'メモリも、場合によってはディスクも失われます。'), ('OS を更新して、再起動する', '証拠が、上書きされます。'), ('ウイルス対策を動かして、様子を見る', '通信が続き、広がるおそれがあります。')])]),

dict(skill='5.1.K2 5.1.1', wrong='チームごとに直接つなぐ', right='共有のバスに出し、残しておく',
 need='多くのチームが、互いを知らずにイベントを使い、バグの後には、もう一度流したい',
 L=[('ecs', '注文', '転送 38 本'), ('ci-warn', '新しい相手は 3 週間', ''), ('ci-warn', 'バグの間は消える', '')], Lc=['アカウントごとにルール', '形も決まっていない'],
 R=[('eventbridge', '⑥ 1 つのバス', '組織で共有'), ('ci-doc', '形の登録', ''), ('ci-loop', '再生', '')], Rc=['相手は 1 日で追加', '6 時間分をやり直し'],
 prob='配送の関数のバグで 6 時間分の処理が間違ったが、イベントは残っておらず、4 万件を手で作り直した',
 key='「過去のイベントを、もう一度処理する」→ EventBridge のアーカイブと再生（受ける側は冪等に）',
 kw=('別のアカウントのバスへ、イベントを送る', '受ける側のバスのリソースポリシーで、送る側か組織を許可', '多数での共有は、AWS RAM で共有するバス'),
 story='対応の流れも、記録つきで動くようになりました。便利になると、「うちも注文のイベントがほしい」というチームが増えます。そのたびに転送のルールを足し、38 本になりました。さらに配送のバグで 6 時間分をやり直したいのに、元のイベントがありません。',
 fig=dict(title='|出す人は、使う人を知らない|',
  groups=[('acct', '共有のバス', 1, 0, 2, 2)],
  nodes=dict(o=('ecs', '注文', '本番', 0, 0), p=('ecs', '支払い', '本番', 0, 1), s=('ci-tool', '外の会社', 'パートナー', 0, 2), b=('eventbridge', 'カスタムバス', '', 1, 1), r=('ram', '組織に共有', '', 1, 0), c=('ci-doc', '形の登録', '版つき', 1, 2), a=('ci-file', 'アーカイブ', '30 日', 2, 0), f=('ci-search', '受け手の条件', '', 2, 1), x=('ci-loop', '再生', '時間を指定', 2, 2), t1=('lambda', '配送', '', 3, 0), t2=('sqs', '会計', '', 3, 1), t3=('firehose', '分析', '', 3, 2), m=('cloudwatch', '届いた数', '', 4, 1), d=('sqs', '届かない分', '', 4, 0)),
  edges=[('o', 'b', None, ''), ('p', 'b', 1, ''), ('s', 'b', None, ''), ('r', 'b', None, ''), ('b', 'c', None, ''), ('b', 'f', 2, ''), ('f', 'a', None, ''), ('f', 't1', None, ''), ('f', 't2', 3, ''), ('f', 't3', None, ''), ('t2', 'm', 4, ''), ('t1', 'd', None, ''), ('x', 'f', 5, 'dash')],
  steps=['出す側は、共有のバスに 1 回だけ出します。', 'バスは、組織のアカウントに共有します。形は登録して、版で管理します。', '受ける側が、自分のほしい条件を決めます。出す側の変更は要りません。', '届いた数と、届かなかった数を見ます。', 'バグを直した後、時間を指定してもう一度流します。']),
 code=dict(title='|残す・許す・流し直す|', sec='AWS CLI ・ Amazon EventBridge', cap='組織に許可し、30 日残し、6 時間分を流し直すもの', lang='bash',
  src='''# 1. 組織のアカウントからの送信を許可する
aws events put-permission --event-bus-name shared \\
  --statement-id org --principal "*" \\
  --action events:PutEvents \\
  --condition '{"Type":"StringEquals",
    "Key":"aws:PrincipalOrgID","Value":"o-minato0001"}'

# 2. 注文のイベントを、30 日残す
aws events create-archive --archive-name orders-30d \\
  --event-source-arn "$BUS_ARN" --retention-days 30 \\
  --event-pattern '{"source":["minato.order"]}'

# 3. バグのあった 6 時間分を、配送のルールだけに流す
aws events start-replay --replay-name fix-delivery-1222 \\
  --event-source-arn "$ARCHIVE_ARN" \\
  --event-start-time 2026-12-22T00:00:00Z \\
  --event-end-time   2026-12-22T06:00:00Z \\
  --destination '{"Arn":"'"$BUS_ARN"'",
    "FilterArns":["'"$DELIVERY_RULE_ARN"'"]}' ''', marks=[(6, 'PrincipalOrgID', '組織の中のアカウントだけが送れます。アカウントを 1 つずつ書きません。'), (10, '30', '残した期間の分だけ、流し直せます。'), (19, 'FilterArns', '流す先のルールを絞ります。会計や在庫が、もう一度動くのを防ぎます。')]),
 table=dict(title='アカウントをまたぐ渡し方を、|規模|で選ぶ', cols=['方法', '向く規模', '要点'], rows=[('バスからバスへ転送', '少ないアカウント', '両方のルールとポリシー'), ('組織に許可した共通のバス', '運用のイベントの集約', 'aws:PrincipalOrgID'), ('RAM で共有するカスタムバス', '多くのチームで共有', '2026-09 から。順番も選べる'), ('SNS ＋ 別アカウントの SQS', '同じものを配る', 'トピックとキューのポリシー'), ('パートナーのイベント', '外の会社の製品', '専用のバス')], hi=2),
 quiz=[('EventBridge で届く注文を処理する関数に、昨日の 9 時から 12 時までバグがあった。直した後、その 3 時間分だけを、もう一度処理したい。アーカイブは有効である。どうするか。',
  [('アーカイブから、時間の範囲と対象のルールを指定して再生する', '必要な分だけを、必要な相手に流せます。'), ('CloudTrail から、注文のイベントを取り出す', 'アプリの出したイベントの中身は、記録されていません。'), ('Lambda の再試行の回数を増やす', '終わった分は、もう一度動きません。'), ('ルールを消して、作り直す', '過去のイベントは、流れません。')]),
  ('アカウント A のルールから、アカウント B のバスにイベントを送るが、届かない。A のルールは動き、FailedInvocations が増えている。どうするか。',
  [('B のバスのリソースポリシーで、A（または組織）の events:PutEvents を許可し、A の側のロールも確かめる', '受ける側の許可が要ります。'), ('A のイベントパターンを広げる', 'ルールは、もう動いています。'), ('B に、同じ名前の Lambda を作る', '送る先は、バスです。'), ('両方のアカウントで、VPC ピアリングを作る', 'EventBridge の送信には、要りません。')])]),

dict(skill='5.1.2 5.1.K2', wrong='失敗した塊をくり返す', right='半分に分けて原因だけ外す',
 need='流れてくる記録の中の、壊れた 1 件で、全体を止めないようにしたい',
 L=[('kinesis', '1 つの塊', '500 件'), ('lambda', '!1 件が失敗', ''), ('ci-warn', '24 時間くり返す', '')], Lc=['後ろの記録は期限切れ', '1 つのシャードが停止'],
 R=[('lambda', '⑦ 半分に分ける', ''), ('ci-loop', '5 回・1 時間まで', ''), ('s3', '失敗の情報', '')], Rc=['止まるのは 40 秒', '1 件だけ後で直す'],
 prob='形の違う 1 件を含む塊を、Lambda が 24 時間くり返し、その間に後ろの 820 万件が期限切れで消えた',
 key='「Kinesis の Lambda が、同じ塊で止まる」→ BisectBatchOnFunctionError・再試行の上限・失敗時の送信先',
 kw=('Kinesis・DynamoDB Streams を読む Lambda の、失敗の設定', '分割・最大の再試行・最大の経過時間・失敗時の送信先', '標準は、期限切れまでくり返す'),
 story='イベントは、残して流し直せるようになりました。最後は、いちばん量の多い、画面の操作の流れです。ある日、1 つのシャードだけが止まりました。新しい版の画面が、形の違う記録を 1 件だけ出していたのです。関数は、同じ 500 件を 24 時間くり返しました。',
 fig=dict(title='|分けて、絞って、外す|',
  groups=[('n', 'Kinesis', 0, 0, 0, 2), ('n', 'Lambda の読み取り', 1, 0, 3, 2)],
  nodes=dict(s1=('kinesis', 'シャード 1', '止まらない', 0, 0), s2=('kinesis', 'シャード 2', '壊れた 1 件', 0, 1), s3=('kinesis', 'シャード 3', '止まらない', 0, 2), b=('ci-split', '500 件', '失敗', 1, 1), h1=('ci-check', '250 件', '成功', 2, 0), h2=('ci-split', '250 件', '失敗', 2, 1), h3=('ci-warn', '最後の 1 件', '5 回失敗', 3, 1), c=('ci-list', '続きの位置', '保存', 3, 0), o=('s3', '失敗時の送信先', '元の記録も', 4, 1), m=('cloudwatch', 'IteratorAge', '5 分で通知', 1, 2), p=('ci-search', '調べて直す', '', 4, 2), d=('ci-doc', '形の確認', '出す側で防ぐ', 4, 0)),
  edges=[('s2', 'b', 1, ''), ('b', 'h1', None, ''), ('b', 'h2', 2, ''), ('h1', 'c', None, ''), ('h2', 'h3', 3, ''), ('h3', 'o', 4, ''), ('o', 'p', None, ''), ('b', 'm', 5, ''), ('d', 'o', None, 'dash')],
  steps=['壊れた記録のあるシャードだけが、影響を受けます。', '失敗したら、塊を半分に分けて、それぞれ試します。', 'くり返すと、最後は壊れた 1 件だけが残ります。', '5 回失敗したら、送信先に渡して、次へ進みます。', '読み取りの遅れを監視します。記録が消える前に気付けます。']),
 code=dict(title='|止まる条件|を、全部決める', sec='AWS CloudFormation ・ イベントソースマッピング', cap='壊れた記録で止まらない、流れの読み取り', lang='yaml',
  src='''ReadClicks:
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
      OnFailure: { Destination: !GetAtt FailedBucket.Arn }''', marks=[(10, 'Bisect', '失敗した塊を半分にします。分けることは、再試行の回数に数えません。'), (11, '5', '書かなければ、記録が期限切れになるまでくり返します。'), (15, 'OnFailure', 'S3 なら、元の記録も残ります。SQS と SNS では、位置の情報だけです。')]),
 table=dict(title='失敗したときの動きを、|呼び方|で覚える', cols=['呼び方', '標準の動き', '失敗の行き先'], rows=[('同期（API Gateway）', '呼んだ側に返す', '呼んだ側でやり直す'), ('非同期（S3・EventBridge）', '2 回やり直す', '失敗時の送信先・DLQ'), ('SQS', '可視性タイムアウトの後に戻る', 'キューの DLQ'), ('Kinesis・DynamoDB Streams', '期限切れまでくり返す', 'マッピングの送信先'), ('Step Functions', 'Retry に書いた分だけ', 'Catch')], hi=3),
 quiz=[('Kinesis Data Streams を読む Lambda が、形の違う 1 件のために、1 つのシャードで進まなくなる。ほかの記録の処理は続け、壊れた記録は後で調べたい。どうするか。',
  [('失敗時に塊を分ける設定と、再試行の上限、失敗時の送信先を設定する', '壊れた 1 件だけを外して、先に進めます。'), ('シャードの数を増やす', '壊れた記録のあるシャードは、止まったままです。'), ('Lambda のタイムアウトを延ばす', '時間切れではないので、また失敗します。'), ('保持の期間を、24 時間に縮める', '止まっている間に、記録が消えます。')]),
  ('S3 の通知で非同期に呼ばれる Lambda が、外部の障害で失敗した。3 回目の後、イベントがどこにも残っていない。次からは残したい。どうするか。',
  [('関数に、失敗時の送信先（SQS など）を設定する', '再試行の後のイベントが、理由と一緒に残ります。'), ('予約済み同時実行を増やす', '失敗したイベントは、残りません。'), ('SQS のキューの可視性タイムアウトを延ばす', 'この呼び方には、キューがありません。'), ('S3 のバージョニングを有効にする', 'ファイルの版が残るだけで、失敗したイベントは残りません。')])])]
SERVICES = [('health', 'AWS Health', '自分に関係する、AWS の障害と予定'), ('cloudtrail', 'AWS CloudTrail', '操作を、出来事として受ける'), ('eventbridge', 'Amazon EventBridge', '選んで渡す・残す・流し直す'), ('sqs', 'Amazon SQS', 'ためる・順番・失敗の取り分け'), ('sns', 'Amazon SNS', '同じものを、多くの相手に配る'), ('kinesis', 'Amazon Kinesis Data Streams', '順番に残し、何度も読む'), ('sfn', 'AWS Step Functions', '対応の流れと、承認の待ち'), ('lambda', 'AWS Lambda', '1 つの処理を、冪等に行う')]
SOURCES = [D + x for x in ('health/latest/ug/cloudwatch-events-health.html|AWS Health：EventBridge での監視', 'health/latest/ug/aggregating-health-events.html|AWS Health：組織の表示', 'eventbridge/latest/userguide/eb-service-event-cloudtrail.html|EventBridge：CloudTrail 経由のイベント', 'eventbridge/latest/userguide/eb-archive.html|EventBridge：アーカイブと再生', 'eventbridge/latest/userguide/eb-cross-account.html|EventBridge：別のアカウントへの送信', 'AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagegroupid-property.html|SQS：メッセージグループ ID', 'AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html|SQS：デッドレターキュー', 'step-functions/latest/dg/connect-to-resource.html|Step Functions：答えを待つ呼び出し', 'lambda/latest/dg/kinesis-on-failure-destination.html|Lambda：Kinesis の失敗した記録', 'decision-guides/latest/sns-or-sqs-or-eventbridge/sns-or-sqs-or-eventbridge.html|SQS・SNS・EventBridge の選び方')]
