# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その3（タスク 2.3：企業のシステムとの統合）の原稿。"""
META = dict(gl_per=10,
 id='aip-2c',
 task='2.3',
 title='エンタープライズ統合',
 part_title='分野2 その3',
 task_ja='エンタープライズ統合アーキテクチャを設計し、実装する',
 hero=('エンタープライズ', '統合アーキテクチャ'),
 hero_sub='Amazon EventBridge・Amazon API Gateway・AWS IAM Identity Center・AWS PrivateLink・AWS Outposts・AWS CodePipeline',
 intro='推論のコストは 4 分の 1 になりました。次は、20 年使っている受注システムや、海外と工場への展開です。既存システムを止めずに統合する方法を、7 つのケースで学びます。',
 how_title='既存システムとの統合は、|疎結合 → アクセス制御 → 標準化|の順に設計する',
 how=[('1. 疎結合', 'blue', 'eventbridge:イベント|注文の作成を通知 -> lambda:AWS Lambda|後から処理', ['業務の処理の中で、モデルの応答を待ちません。', 'イベントを受け取り、非同期で処理します。', '既存の画面には、API で機能を追加します。']), ('2. アクセス制御', 'purple', 'idc:会社の ID|部門の属性 -> role:IAM ロール|最小権限', ['会社の ID で、社員を認証します。', '使えるモデルとデータを、部門の属性で制限します。', '国や工場の外に出せないデータは、その場所で処理します。']), ('3. 標準化', 'green', 'codepipeline:CI/CD|検査と評価 -> apigw:ゲートウェイ|全社の入口', ['プロンプトもモデルも、同じパイプラインで公開します。', '全社のモデルの呼び出しを、1 つの入口にまとめます。', '上限・コスト・ログを、アプリごとに管理します。'])],
 goal='40 のアプリが使っても、受注が止まらない構成',
 back='7 つの間違いを直した構成',
 closing=('モデルが停止しても、', '受注は止めない'),
 rules=[('業務の処理の中で、モデルの応答を待たない', 'イベントを送って非同期で処理し、結果は後から反映する'), ('エージェントには、利用者本人の権限だけを使わせる', '強い権限のロールで動かすと、だれでもすべてのデータを見られる'), ('全社のモデル呼び出しは、1 つのゲートウェイを通す', '上限・コスト・ログの管理を、アプリごとに作らない')],
 next='次は「分野2 その4・基盤モデルの API の統合」（タスク 2.4）',
 terms={'疎結合': '一方が停止しても、もう一方が動き続ける統合の方法', 'レガシーシステム': '長く使われ、簡単には変更できない既存のシステム', 'Webhook': 'イベントが起きたとき、指定した URL に HTTP リクエストを送る仕組み', 'ID フェデレーション': '会社の ID で認証し、AWS の一時的な認証情報を渡すこと', '属性ベースのアクセス制御': '部門などの属性をタグとして使い、権限を決める方法（ABAC）', 'インターフェイスエンドポイント': 'VPC の中から、AWS PrivateLink で AWS のサービスに接続する入口', 'データの所在地': 'データを保存し、処理する国や場所の要件（データレジデンシー）', 'AWS Outposts': 'AWS の機器を自社の建物に設置し、リージョンと同じ API で使うサービス', 'AWS Wavelength': '通信会社の 5G ネットワークの中で、AWS のサービスを動かすゾーン', '生成 AI ゲートウェイ': '全社のモデルの呼び出しを受け付け、認証・上限・ログを管理する入口'},
 d_how='''章 タスク 2.3 で問われるのは、既存システムとの統合、既存アプリの機能の拡張、アクセス制御、データの所在地、CI/CD とゲートウェイの 5 つです。
章 共通する考え方は「既存システムを止めない」「利用者の権限を超えない」「設定を 1 か所で管理する」です。
読 左の列から順に検討します。右の列は、アプリの数が増えてから必要になる仕組みです。''',
 d_task='''章 イベント駆動と API で、既存システムに生成 AI の機能を追加します。
章 会社の ID・VPC エンドポイント・SCP で、使えるモデルとデータを制限します。
章 CI/CD とゲートウェイで、全社の公開と利用の方法をそろえます。
読 ケース 1・2 が統合、ケース 3・4 がアクセス制御、ケース 5 がデータの所在地、ケース 6・7 が運用の標準化です。''',
 goal_g='''
 o=onprem:受注システム／既存のまま | e=eventbridge:Amazon EventBridge／注文のイベント#1 | q=sqs:Amazon SQS／混雑時のキュー | l=lambda:AWS Lambda／備考の分類 | .
 u=users:社員 | g=apigw:Amazon API Gateway／全社のゲートウェイ#2,7 | r=lambda:AWS Lambda／上限とモデルの選択 | b=bedrock:Amazon Bedrock／承認したモデル#4 | f=outposts:AWS Outposts／工場の小型モデル#5
 . | i=idc:IAM Identity Center／部門の属性#3 | p=codepipeline:AWS CodePipeline／検査と公開#6 | . | .
 [region] e q l g r b i p; [dc 工場] f
 o>e; e>q; q>l; l>b; u>g; g>r; r>b; i>g; p>r; p>f dash 設定を配布''',
 d_goal='''章 受注システムはイベントを送るだけなので、モデルが遅れても受注は止まりません。
章 すべてのアプリは、同じゲートウェイを通ってモデルを呼び出します。
読 上の段が受注システムとの統合、中央の段が社員のアプリです。
読 工場の図面は、AWS Outposts の小型モデルが建物の中で処理します。''')
CASES = [
dict(skill='2.3.1',
 t='|EventBridge と SQS|で、受注システムと疎結合にする',
 wrong='受注の処理の中でモデルを待つ',
 right='イベントを送り、後から分類する',
 need='20 年使っている受注システムを変更せずに、生成 AI の分類を追加したい',
 cmp='''
 o=onprem:受注システム | e+=eventbridge:注文のイベント | q+=sqs:分類のキュー | l=lambda:備考の分類
 . | . | . | b=bedrock:基盤モデル
 - o>l 同期で呼び出し; l>b bad 40 秒の遅延
 + o>e; e>q; q>l; l>b''',
 prob='受注の処理の途中でモデルの応答を待つ作りにしたため、応答が 40 秒遅れた日に、受注が 52 分間止まった',
 key='「既存システムに影響を与えずに追加」→ Amazon EventBridge と Amazon SQS による疎結合',
 kw=('社内のデータベースの変更を、継続的に同期したい', 'AWS DMS の CDC（変更データキャプチャ）', '分類の結果は別のテーブルに保存し、受注のテーブルは変えない'),
 d='''場 受注システムは 20 年使われ、変更できる人は 2 人だけです。備考欄の「ギフト」「急ぎ」を、モデルで分類することにしました。
場 担当は、注文を保存する処理の途中に、モデルの呼び出しを追加しました。11 月の夕方に応答が遅れ、380 店の受注が止まりました。
し 受注システムは、注文のイベントを EventBridge に送るだけです。モデルの応答は待ちません。
し イベントは SQS のキューに保存されるので、モデルが遅れても失われません。
ほ 同期の API 呼び出しは、その場で結果が必要なときに使います。タイムアウトしたときの応答も必要です。
試 「レガシーシステム」「疎結合」「影響を与えない」→ イベント駆動アーキテクチャです。''',
 fig=dict(title='受注システムは|イベントを送るだけ|にし、分類は後で行う', g='''
 o=onprem:受注システム／注文を保存 | e=eventbridge:Amazon EventBridge／注文のイベント | q=sqs:Amazon SQS／分類のキュー | l=lambda:AWS Lambda／備考の分類 | n=dynamodb:Amazon DynamoDB／分類の結果
 . | . | x=sqs:Amazon SQS／デッドレターキュー | b=bedrock:Amazon Bedrock／基盤モデル | .
 [region] *
 o>e 1; e>q 2; q>l 3; l>b; l>n 4; q>x 5 bad''', steps=['受注システムは、注文のイベントを送るだけです。応答を待ちません。', 'イベントは、SQS のキューに入ります。モデルが遅れても、受注は続きます。', 'Lambda 関数が、モデルの上限に合わせた速さで読み取り、備考を分類します。', '分類の結果は、別のテーブルに保存します。受注のテーブルは変更しません。', '4 回失敗したイベントは、デッドレターキューに移します。'], d='''し 注文の保存と同じトランザクションで、送信用のテーブルにイベントを書きます。イベントの送り忘れを防げます。
し 画面は、結果がまだないとき「未判定」と表示します。担当は、結果を待たずに出荷の準備を始められます。
ほ Step Functions は、複数の処理を順番に実行するときに使います。1 つの処理なら、SQS と Lambda で足ります。
試 「結果は後でよい」「ピークのときに失われる」→ SQS のキューで受け止めます。
注 同じイベントが 2 回以上届くことがあります。注文番号で、処理済みかを確認します。'''),
 code=dict(title='|注文のイベント|を、SQS のキューに入れて処理する', sec='AWS CloudFormation ・ EventBridge と SQS', cap='備考のある注文だけをキューに入れ、Lambda 関数で処理するテンプレート', lang='yaml', src='''NewOrder:
  Type: AWS::Events::Rule
  Properties:
    EventBusName: !Ref CompanyBus
    EventPattern:
      source: [ minato.orders ]
      detail-type: [ OrderPlaced ]
      detail:
        note: [ { anything-but: [ "" ] } ]
    Targets:
      - { Id: notes, Arn: !GetAtt Notes.Arn }
Notes:
  Type: AWS::SQS::Queue
  Properties: { VisibilityTimeout: 360, RedrivePolicy:
    { maxReceiveCount: 4, deadLetterTargetArn: !Ref Dead } }
ReadNotes:
  Type: AWS::Lambda::EventSourceMapping
  Properties: { EventSourceArn: !GetAtt Notes.Arn,
    FunctionName: !Ref Fn,
    ScalingConfig: { MaximumConcurrency: 20 } }''', marks=[(9, 'anything-but', '備考が空の注文は対象外です。7 割の注文で、モデルの料金がかかりません。'), (15, '4', '4 回失敗すると、デッドレターキューに移します。ほかの注文の処理は続きます。'), (20, '20', '同時に処理するのは 20 件までです。モデルの上限を使い切りません。')], d='''し `Dead` は、デッドレターキューの ARN を渡すパラメータです。
し `VisibilityTimeout` は、Lambda 関数のタイムアウトの 6 倍以上が推奨です。ここでは 60 秒の 6 倍で 360 秒です。
ほ `MaximumConcurrency` は、このキューから同時に呼び出す数の上限です。関数の予約済み同時実行数とは別に設定します。
注 EventBridge から SQS に送るには、キューのポリシーで `events.amazonaws.com` からの送信を許可します。'''),
 table=dict(title='|既存システムとの統合の方法|を、待てる時間で選ぶ', cols=['統合の方法', '向く場面', 'モデルが停止したとき'], rows=[('イベント（EventBridge・SQS）', '結果は後でよい', '業務は続く'), ('同期の API（API Gateway）', 'その場で結果が必要', 'タイムアウトの応答が必要'), ('データの同期（AWS DMS）', '社内のデータを検索に使う', '前回までの内容を使う'), ('ファイル（Transfer Family・S3）', '夜間にまとめて処理', '次の回に処理する'), ('画面の自動操作（RPA）', 'システムに API がない', '画面の変更で動かなくなる')], hi=0, d='''し DMS の CDC は、元のデータベースの変更ログを読み取り、変更だけを複製先に反映します。
ほ Amazon AppFlow は、SaaS のデータを S3 などに同期するサービスです。コードを書かずに設定できます。
試 試験ガイドの例は「API による統合」「イベント駆動」「データの同期」の 3 つです。
注 同期の API を選ぶなら、タイムアウトしたときに画面に表示する内容を、先に決めます。'''),
 quiz=[('変更が難しい受注システムに、注文の備考を生成 AI で分類する機能を追加する。受注が遅れたり止まったりしてはいけない。どうするか。', [('注文のイベントを EventBridge に送り、SQS と Lambda で非同期に分類する', '受注システムはイベントを送るだけなので、モデルの遅れの影響を受けません。'), ('受注の処理の中で、モデルを同期で呼び出す', 'モデルの遅れが、そのまま受注の遅れになります。'), ('受注システムを、すべて作り直す', '変更が難しいという条件に合いません。'), ('モデルのタイムアウトを、10 分に延ばす', '受注が最長 10 分止まります。')], '既存システムへの影響を避けるなら、イベント駆動で疎結合にします。'), ('注文のイベントを処理する Lambda 関数が、同じ注文を 2 回処理することがある。確認メールも 2 通届く。どう直すか。', [('注文番号とイベントの ID で、処理済みかを確認してから処理する', 'イベントは 2 回以上届くことがあるので、受け取る側を冪等にします。'), ('EventBridge をやめて、同期で呼び出す', '受注がモデルの応答を待つことになります。'), ('Lambda 関数のメモリを増やす', '同じイベントが 2 回届くことは変わりません。'), ('メールを削除する機能を作る', '2 回処理する原因が残ります。')], '少なくとも 1 回届く仕組みでは、処理を冪等にします。')]),

dict(skill='2.3.2 2.3.1',
 t='|API Gateway|で、既存の画面に生成 AI の機能を追加する',
 wrong='チャットの画面を別に作る',
 right='既存の画面から API を呼び出す',
 need='店舗の担当が毎日使う画面の中で、生成 AI を使えるようにしたい',
 cmp='''
 u=users:店舗の担当 | w=ec2:接客システム | a+=apigw:下書きの API | l+=lambda:下書きの作成
 . | c-=ci-chat:チャットの画面 | . | b=bedrock:基盤モデル
 - u>w; u>c bad 利用 6%; c>b
 + u>w 利用 81%; w>a; a>l; l>b''',
 prob='チャットの画面を別に作ったため、担当は接客の画面との間で 1 件に 7 回コピーする必要があり、利用は 6% だった',
 key='「既存のアプリに生成 AI の機能を追加」→ API Gateway と Lambda の API を、画面から呼び出す',
 kw=('外部の SaaS から Webhook を受け取り、生成 AI で処理したい', 'Webhook を処理する Lambda 関数（関数 URL か API Gateway）', '画面には下書きと根拠を表示し、送信は人が行う'),
 d='''場 受注は止まらなくなりました。次は、店舗の担当の支援です。担当者向けに新しいチャットの画面を作りましたが、1 か月後の利用は 6% でした。
場 「お客様の前で別の画面を開き、番号をコピーして、回答を貼り付ける時間はありません」と、担当は話しました。
し API Gateway が認証とスロットリングを行い、Lambda 関数が必要なデータを集めてモデルを呼び出します。
し 既存の画面が送るのは注文番号だけです。注文と会員の情報は、API の側で取得します。
ほ AWS Amplify で新しい画面を作る方法は、既存の画面がないときに向きます。
試 「マイクロサービスとの統合」→ API Gateway、「Webhook の処理」→ Lambda です。''',
 fig=dict(title='|既存の画面|と社内チャットから、|同じ機能|を呼び出す', g='''
 c=client:接客システム／既存の画面 | a=apigw:Amazon API Gateway／認証とスロットリング | l=lambda:AWS Lambda／下書きの作成 | d=dynamodb:Amazon DynamoDB／注文と会員
 . | . | b=bedrock:Amazon Bedrock／規則の検索と生成 | .
 s=ci-chat:社内チャット／Webhook を送信 | w=lambda:AWS Lambda／署名の確認 | z=lambda:AWS Lambda／質問への回答 | q=sqs:Amazon SQS／後で処理
 [region] * -s; [vendor 外部の SaaS] s
 c>a 1; a>l; l>d 2; l>b 3; s>w 4; w>q; q>z 5; z>b''', steps=['既存の画面に、ボタンを 1 つ追加します。画面が送るのは注文番号だけです。', '注文と会員の情報は、API の側で取得します。担当はコピーしません。', '社内の規則を検索し、下書きと根拠を一緒に返します。送信は人が行います。', '社内チャットの Webhook は、署名を確認してキューに入れ、すぐに応答します。', '質問への回答は、後から非同期で作成します。'], d='''し 画面には、下書きと、根拠にした規則へのリンクを表示します。担当が修正した量は、品質の指標になります。
し 同じ API を、電話やメールのシステムからも使えます。認証と上限を 1 か所で管理できます。
ほ EventBridge は、1 つのイベントを複数のアプリに配信するときに使います。
試 「既存アプリの機能を拡張する」→ 新しい画面ではなく、API による統合です。
注 画面からモデルを直接呼び出すと、認証情報が端末に残り、アプリごとの上限も管理できません。'''),
 code=dict(title='Webhook の|署名と時刻|を確認してから受け付ける', sec='Python ・ AWS Lambda の関数 URL', cap='署名と時刻を確認し、リクエストをキューに入れてすぐに応答するコード', lang='python', src='''import base64, hashlib, hmac, time

def handler(event, context):
    h = event["headers"]
    body = event["body"]
    if event.get("isBase64Encoded"):
        body = base64.b64decode(body).decode()

    ts = h.get("x-timestamp", "0")
    if abs(time.time() - int(ts)) > 300:
        return {"statusCode": 401}           # 古いリクエスト
    want = hmac.new(secret(), f"{ts}.{body}".encode(),
                    hashlib.sha256).hexdigest()
    if not hmac.compare_digest(want, h.get("x-signature", "")):
        return {"statusCode": 401}           # 署名が一致しない

    sqs.send_message(QueueUrl=QUEUE, MessageBody=body)
    return {"statusCode": 202}               # 受け付けたことだけを返す''', marks=[(10, '300', '5 分より古いリクエストは拒否します。盗まれたリクエストの再送（リプレイ攻撃）を防ぎます。'), (14, 'compare_digest', '署名の一致を確認します。送信元を名乗るだけのリクエストを拒否します。'), (18, '202', 'モデルの処理を待たずに応答します。送信元のタイムアウトと再送を防ぎます。')], d='''し 署名の作り方とヘッダーの名前は、送信元のサービスごとに違います。送信元の公式の説明に合わせます。
し `secret()` は、Secrets Manager から署名の鍵を取得する関数です。コードに鍵を書きません。
ほ 関数 URL は、Lambda だけで HTTPS の入口を作れます。使用量プランや WAF が必要なら、API Gateway を使います。
注 関数 URL の認証を `NONE` にすると、だれでも呼び出せます。署名の確認を必ず行います。'''),
 table=dict(title='生成 AI の機能を|追加する場所|ごとに、統合の方法を選ぶ', cols=['追加する場所', '統合の方法', '例'], rows=[('毎日使う画面', 'API Gateway と Lambda', '返信の下書き'), ('社内チャット', 'Webhook と関数 URL', '社内の質問への回答'), ('業務のイベント', 'EventBridge', '苦情の登録時に要約'), ('電話', 'Amazon Connect', '通話後の記録'), ('新しい画面', 'AWS Amplify', '調査専用のツール')], hi=0, d='''し Amazon Connect Customer（旧 Amazon Connect）は、通話の文字起こしや要約の機能を持つ、コンタクトセンターのサービスです。
ほ 複数の画面で同じ機能を使うなら、画面ごとにモデルを呼び出さず、1 つの API を共有します。
試 試験ガイドの例は、API Gateway・Webhook の Lambda 関数・EventBridge の 3 つです。
注 新しい画面は、担当が別に開く必要があります。利用率を毎月確認します。'''),
 quiz=[('既存の接客アプリに、返信の下書きを作る機能を追加する。ほかのアプリからも、後で同じ機能を使う予定である。どう作るか。', [('下書きを作る API を API Gateway と Lambda で作り、各アプリから呼び出す', '認証と上限を 1 か所にまとめ、どのアプリからも同じ機能を使えます。'), ('アプリごとに、モデルを呼び出すコードを書く', '同じコードが増え、修正の内容がアプリごとに違ってきます。'), ('担当に、別のチャットの画面を使ってもらう', 'コピーと貼り付けの手間が残ります。'), ('アプリにアクセスキーを入れて、モデルを直接呼び出す', 'アクセスキーが漏えいし、上限も管理できません。')], '複数のアプリで使う機能は、API にして共有します。'), ('外部のサービスからの Webhook を受け取り、モデルで要約する。処理に 40 秒かかり、送信元は 10 秒でタイムアウトして、同じリクエストを何度も送る。どう直すか。', [('署名を確認して SQS に入れ、すぐに 202 を返し、要約は後で行う', '送信元を待たせず、再送も防げます。'), ('送信元に、タイムアウトを延ばしてもらう', '外部のサービスの設定は、変えられないことが多いです。'), ('要約を 2 回実行して、早い方を返す', 'コストが増え、10 秒には間に合いません。'), ('署名の確認をやめて、処理を速くする', '40 秒はほとんど変わらず、偽のリクエストも受け付けます。')], 'Webhook は、受け付けと処理を分け、すぐに応答します。')]),

dict(skill='2.3.3',
 t='|IAM Identity Center|で、部門ごとに権限を分ける',
 wrong='共有の ID と 1 つのロールで使う',
 right='社員の部門の属性で権限を決める',
 need='会社の ID でサインインさせ、部門と役割に応じて使える範囲を変えたい',
 cmp='''
 u=users:社員 | i+=idc:会社の ID | a=ecs:社内のアプリ | d=dynamodb:相談の記録
 . | . | t=cloudtrail:操作の記録 | .
 - u>a 共有 ID; a>d bad 全件; a>t 不明
 + u>i; i>a; a>d 自部門; a>t 本人''',
 prob='共有の ID と 1 つのロールで動かしたため、全員がすべてのデータを見られ、退職者も 3 か月間サインインできた',
 key='「会社の ID で、部門ごとに権限を変える」→ IAM Identity Center と属性ベースのアクセス制御（ABAC）',
 kw=('お客様向けのアプリで、利用者をサインインさせたい', 'Amazon Cognito', 'エージェントには、利用者本人を超える権限を渡さない'),
 d='''場 店舗の担当の 81% が使うようになりました。監査の担当が「この会員の情報を見たのは、だれですか」と尋ねます。
場 記録の実行者は、4 万件すべてが `genai-app` でした。3 か月前に退職した人も、共有の ID でサインインできました。
し IAM Identity Center は、会社の ID プロバイダーと連携し、社員と部門の情報を同期します。
し 部門の属性をセッションタグとして渡すと、IAM ポリシーの条件で使えます。
ほ Amazon Cognito は、お客様など、社外の利用者の認証に使います。
試 「ID フェデレーション」「ロールベースのアクセス制御」「最小権限」→ 試験ガイドの 2.3.3 の言葉です。''',
 fig=dict(title='|部門のタグ|で、使えるデータとモデルを制限する', g='''
 p=onprem:ID プロバイダー／社員の情報 | i=idc:IAM Identity Center／部門の属性 | . | d=dynamodb:Amazon DynamoDB／自部門の行だけ
 u=users:社員 | a=ecs:Amazon ECS／社内のアプリ | r=role:IAM ロール／1 時間の認証情報 | b=bedrock:Amazon Bedrock／部門のモデルだけ
 . | . | . | t=cloudtrail:AWS CloudTrail／実行者の記録
 [region] *
 p>i 1; u>a 2; i>a; a>r 3; r>d 4; r>b; r>t 5''', steps=['会社の ID プロバイダーから、社員と部門の情報を同期します。退職した社員は、サインインできなくなります。', '社員は、会社の ID でサインインします。共有の ID は使いません。', 'アプリは、部門のタグが付いた一時的な認証情報を取得します。', 'IAM ポリシーの条件で、部門が一致する行とモデルだけを許可します。', 'CloudTrail に、実行した社員の名前が記録されます。'], d='''し 一時的な認証情報の有効期間は、ここでは 1 時間です。長期のアクセスキーは作りません。
し エージェントが動くときも、利用者本人の情報を渡します。本人とエージェントの両方に許可された操作だけを実行します。
ほ 部門ごとにロールを作る方法もあります。60 の部門があれば、60 個のロールの管理が必要です。
試 「部門が増えても、ポリシーを変更しない」→ 属性ベースのアクセス制御（ABAC）です。
注 利用者がタグの値を変更できると、権限を超えられます。属性の更新は、人事の担当だけに許可します。'''),
 code=dict(title='|部門のタグ|で、読める行と使えるモデルを制限する', sec='IAM ポリシー ・ 属性ベースのアクセス制御', cap='部門が一致する行と、推論プロファイルだけを許可する IAM ポリシー', lang='json', src='''{
  "Version": "2012-10-17",
  "Statement": [
    { "Sid": "OwnDeptRowsOnly",
      "Effect": "Allow",
      "Action": [ "dynamodb:GetItem", "dynamodb:Query" ],
      "Resource": "arn:aws:dynamodb:*:*:table/cases",
      "Condition": { "ForAllValues:StringEquals": {
        "dynamodb:LeadingKeys":
          [ "${aws:PrincipalTag/dept}" ] } } },
    { "Sid": "ApprovedModels",
      "Effect": "Allow",
      "Action": [ "bedrock:InvokeModel",
                  "bedrock:InvokeModelWithResponseStream" ],
      "Resource":
        "arn:aws:bedrock:*:*:application-inference-profile/*",
      "Condition": { "StringEquals": {
        "aws:ResourceTag/dept":
          "${aws:PrincipalTag/dept}" } } }
  ]
}''', marks=[(9, 'LeadingKeys', 'テーブルのパーティションキーが部門です。自分の部門の行だけを読めます。'), (10, 'PrincipalTag', '社員の部門のタグです。部門が増えても、ポリシーを変更しません。'), (18, 'ResourceTag', '部門のタグが付いた推論プロファイルだけを使えます。コストも部門ごとに集計できます。')], d='''し 推論プロファイルを使うには、その先の基盤モデルへの許可も、別のステートメントで必要です。
し `Scan` は許可しません。`Scan` では `LeadingKeys` の条件が働かず、すべての行を読めるためです。
ほ データレイクの表を行や列の単位で制限するなら、AWS Lake Formation を使います。
注 RAG では、ナレッジベースのメタデータフィルターにも、部門の条件を付けます。'''),
 table=dict(title='|利用者の種類|ごとに、認証のサービスを選ぶ', cols=['利用者', 'サービス', '要点'], rows=[('社員（会社の ID）', 'IAM Identity Center', '部門の属性を渡す'), ('お客様', 'Amazon Cognito', 'ユーザープールとグループ'), ('AI エージェント', 'AgentCore Identity', '利用者の代わりに動く'), ('取引先の AWS アカウント', 'IAM ロールの引き受け', '外部 ID を付ける'), ('社内のサーバー', 'IAM Roles Anywhere', '証明書で一時的な認証情報を取得')], hi=0, d='''し AgentCore Identity は、エージェントの ID を管理し、外部のサービスに接続するトークンを保管します。
し IAM Roles Anywhere は、X.509 証明書を使い、AWS の外のサーバーに一時的な認証情報を渡します。
試 「取引先に権限を渡す」→ 外部 ID を付けた IAM ロールです。混乱した代理の問題を防ぎます。
注 アクセスキーを共有する選択肢は、どの場面でも誤りです。'''),
 quiz=[('社員が会社の ID で社内の生成 AI アプリにサインインし、自分の部門のデータだけを使えるようにしたい。部門は 60 あり、よく変わる。どうするか。', [('IAM Identity Center で会社の ID と連携し、部門の属性をタグにして、ポリシーの条件で比べる', '1 つのポリシーをすべての部門に適用でき、異動も属性の変更だけで済みます。'), ('部門ごとに、共有の IAM ユーザーを作る', 'だれが使ったか分からず、長期のアクセスキーも残ります。'), ('部門ごとに、60 のアプリを作る', '運用の負担が大きすぎます。'), ('全員に、管理者の権限を渡す', 'すべてのデータを見られます。')], '部門が多く、よく変わるなら、属性ベースのアクセス制御を使います。'), ('エージェントが、強い権限のロールで社内のデータを読む。一般の社員がエージェントに依頼すると、本人には権限のない情報も返ってくる。どう直すか。', [('本人の情報をエージェントに渡し、本人とエージェントの両方に許可されたデータだけを使わせる', 'エージェントを経由して、本人の権限を超えることを防げます。'), ('エージェントの権限を、さらに強くする', '見える範囲が、もっと広がります。'), ('「権限のない情報は見せない」とプロンプトに書く', 'プロンプトの指示は、毎回守られるとは限りません。'), ('社員に、質問の仕方を教える', '権限のない情報が返ることは変わりません。')], 'エージェントは、利用者本人の権限の範囲で動かします。')]),

dict(skill='2.3.3 2.3.5',
 t='|SCP と VPC エンドポイント|で、使えるモデルを制限する',
 wrong='どのモデルもどこからでも使える',
 right='承認したモデルを閉じた経路で使う',
 need='承認したモデルだけを、社内のネットワークからだけ使わせたい',
 cmp='''
 l=lambda:社内のアプリ | n-=nat:インターネットへの経路 & p+=privatelink:VPC エンドポイント | m-=bedrock:31 のモデル & k+=bedrock:承認した 6 モデル
 . | . | s+=orgs:SCP で制限
 - l>n; n>m bad
 + l>p; p>k; s>k''',
 prob='全アカウントで 31 のモデルを自由に使え、利用条件を確認していない 9 つのモデルに、会員の相談を送っていた',
 key='「組織の全アカウントで、使えるモデルを制限」→ AWS Organizations のサービスコントロールポリシー（SCP）',
 kw=('VPC から、インターネットを通らずに Bedrock を呼び出したい', 'bedrock-runtime のインターフェイス VPC エンドポイント', 'エンドポイントポリシーでも、使えるモデルを制限できる'),
 d='''場 部門ごとに権限を分けました。請求書を見た法務の担当が「このモデルの提供元の利用条件は、確認しましたか」と尋ねます。
場 社内で使われたモデルは 31 でした。そのうち 9 つは、利用条件をだれも確認しないまま、会員の相談を処理していました。
し SCP は、組織のすべてのメンバーアカウントに適用されます。アカウントの管理者も、SCP を超える操作はできません。
し VPC エンドポイントを使うと、プライベートサブネットから、インターネットを通らずに Bedrock に接続できます。
ほ IAM ポリシーは、アカウントの管理者が変更できます。組織全体を制限するときは、SCP を使います。
試 「全アカウント」「管理者にも変更させない」→ SCP、「インターネットを通らない」→ AWS PrivateLink です。''',
 fig=dict(title='|承認したモデル|だけを、|閉じた経路|で使わせる', g='''
 . | l=lambda:AWS Lambda／社内のアプリ | p=privatelink:VPC エンドポイント／bedrock-runtime | b=bedrock:Amazon Bedrock／承認した 6 モデル
 . | . | . | x=bedrock:Amazon Bedrock／未承認のモデル!
 h=users:法務の担当 | . | . | o=orgs:AWS Organizations／SCP の許可リスト
 [region] l p b x; [vpc] l p
 l>p 1; p>b 2; p>x x; o>x 3 dash; h>o 4''', steps=['アプリは、VPC エンドポイントを通って Bedrock を呼び出します。', '承認した 6 つのモデルだけを使えます。', 'SCP の許可リストにないモデルは、どのアカウントでも拒否されます。', '新しいモデルは、法務の担当が利用条件を確認してから、許可リストに追加します。'], d='''し SCP は権限を与えません。許可できる範囲の上限を決めます。実際の許可は IAM ポリシーで行います。
し エンドポイントポリシーの `aws:PrincipalOrgID` の条件で、自社の組織のロールだけに限定できます。
ほ ゲートウェイエンドポイントは、S3 と DynamoDB 専用です。Bedrock にはインターフェイスエンドポイントを使います。
試 「使えないようにする」→ SCP。「使った後に見つける」→ CloudTrail や Config です。
注 SCP は、管理アカウントには適用されません。管理アカウントでは、アプリを動かしません。'''),
 code=dict(title='|承認していないモデル|と社外からの呼び出しを、SCP で拒否する', sec='AWS Organizations ・ サービスコントロールポリシー', cap='承認したモデルと、社内の経路だけに限定する SCP', lang='json', src='''{
  "Version": "2012-10-17",
  "Statement": [
    { "Sid": "OnlyReviewedModels",
      "Effect": "Deny",
      "Action": "bedrock:InvokeModel*",
      "NotResource": [
        "arn:aws:bedrock:*::foundation-model/amazon.nova-*",
        "arn:aws:bedrock:*::foundation-model/amazon.titan-*",
        "arn:aws:bedrock:*::foundation-model/anthropic.*",
        "arn:aws:bedrock:*:*:inference-profile/*",
        "arn:aws:bedrock:*:*:application-inference-profile/*" ] },
    { "Sid": "OnlyFromOurNetwork", "Effect": "Deny",
      "Action": "bedrock:InvokeModel*", "Resource": "*",
      "Condition": { "StringNotEquals": {
          "aws:SourceVpce": [ "vpce-0a1b2c3d4e5f60718" ] },
        "BoolIfExists": { "aws:ViaAWSService": "false" },
        "ArnNotLikeIfExists": { "aws:PrincipalArn":
          "arn:aws:iam::*:role/bedrock-kb-*" } } }
  ]
}''', marks=[(7, 'NotResource', '一覧にないモデルを拒否します。新しいモデルは、承認するまで使えません。'), (11, 'inference-profile', '推論プロファイルを許可しても、その先のモデルが一覧になければ拒否されます。'), (16, 'SourceVpce', '社内の VPC エンドポイントを通らない呼び出しを拒否します。漏えいしたアクセスキーも使えません。')], d='''し ナレッジベースのサービスロールは、社内の経路を通りません。`ArnNotLikeIfExists` で、2 つ目の拒否から除外します。
し `aws:ViaAWSService` は、AWS のサービスが利用者の代わりに行う呼び出しを除外する条件です。
ほ VPC エンドポイントが多いときは、`aws:SourceVpc` で VPC の単位にまとめて指定できます。
注 本番の組織に適用する前に、検証用の OU で動作を確認します。'''),
 table=dict(title='モデルの利用を|制限する場所|を、適用される範囲で選ぶ', cols=['制限する場所', '適用される範囲', '例'], rows=[('SCP', '組織のメンバーアカウント', '承認したモデルだけを許可'), ('IAM ポリシー', 'ロールごと', 'アプリごとに使えるモデル'), ('VPC エンドポイントポリシー', 'その経路の通信', '自社のロールだけを許可'), ('IAM の条件（ガードレール）', 'モデルの呼び出し', 'ガードレールなしを拒否'), ('生成 AI ゲートウェイ', 'ゲートウェイを通る通信', '上限とコストの管理')], hi=0, d='''し ガードレールの必須化は、IAM ポリシーの `bedrock:GuardrailIdentifier` の条件で行います。
ほ 制限は重ねて使えます。どれか 1 つで拒否されると、ほかで許可されていても使えません。
試 「200 のアカウント」「一元的に」→ 1 つずつ設定する方法ではなく、SCP を選びます。
注 SCP で広く拒否すると、既存のアプリが停止することがあります。先に CloudTrail で利用の状況を調べます。'''),
 quiz=[('200 のアカウントを持つ会社が、法務の承認した 5 つのモデル以外を、どのアカウントでも使えなくしたい。アカウントの管理者にも変更させない。どうするか。', [('AWS Organizations の SCP で、一覧にないモデルへの InvokeModel* を拒否する', 'すべてのメンバーアカウントに適用され、各アカウントの管理者も変更できません。'), ('200 のアカウントの IAM ポリシーを、1 つずつ変更する', '管理者が変更でき、設定の漏れも起きます。'), ('社内の案内で、使わないように依頼する', '守られる保証がありません。'), ('CloudTrail で、使った後に見つける', '使われることは防げません。')], '組織全体で使えるモデルを制限するのは、SCP です。'), ('VPC のプライベートサブネットの Lambda 関数から、Bedrock を呼び出す。通信をインターネットに出さない規則がある。どうするか。', [('bedrock-runtime のインターフェイス VPC エンドポイントを作る', 'AWS PrivateLink で、インターネットを通らずに Bedrock に接続できます。'), ('NAT ゲートウェイを作る', 'VPC の外の公開エンドポイントに接続する構成で、規則に合いません。'), ('Lambda 関数を、VPC の外で動かす', 'VPC の中で動かす構成ではなくなります。'), ('Amazon S3 のゲートウェイエンドポイントを作る', 'S3 専用のエンドポイントで、Bedrock には接続できません。')], 'VPC の中から Bedrock への接続には、インターフェイスエンドポイントを使います。')]),

dict(skill='2.3.4',
 t='|AWS Outposts|で、外に出せない図面を工場で処理する',
 wrong='すべてのデータを東京で処理する',
 right='データのある場所で処理する',
 need='国や工場の外に出せないデータでも、生成 AI を使えるようにしたい',
 cmp='''
 e=users:欧州の会員 | . | t-=bedrock:会員の相談 & f+=bedrock:会員の相談
 p=server:図面のサーバー | . | o+=outposts:小型モデル
 [region 東京リージョン] t
 [region フランクフルトリージョン] f
 [dc 工場] p o
 - e>t bad EU の外へ; p>t bad 工場の外へ
 + e>f EU の中; p>o 工場の中''',
 prob='契約では EU の中で処理するはずの、欧州の会員 210 万人分の相談を、東京リージョンで処理していた',
 key='「データを建物の外に出せない」「AWS と同じ API で運用」→ AWS Outposts と小型モデル',
 kw=('5G の端末に、超低遅延で結果を返したい', 'AWS Wavelength', 'リージョンの間で共有するのは、プロンプトと設定だけにする'),
 d='''場 使えるモデルは 6 つになり、経路も閉じました。評判を聞いた欧州の子会社と国内の工場も、同じアプリを使い始めます。
場 3 か月後、欧州の法務から連絡が来ました。契約では EU の中で処理するはずの相談が、東京リージョンで処理されていました。
し 欧州の会員のデータは、フランクフルトリージョンに保存し、EU の中の推論プロファイルで処理します。
し 図面を工場の外に出せないので、工場に設置した AWS Outposts の EC2 で小型モデルを動かします。
ほ AWS Local Zones は大都市の近く、AWS Wavelength は通信会社の 5G ネットワークの中で処理します。
試 「オンプレミスのデータ」「データレジデンシー」→ Outposts、「5G のエッジ」→ Wavelength です。''',
 fig=dict(title='会員のデータは移動せず、|プロンプトと設定だけ|を配布する', g='''
 a=users:日本の会員 | x=lambda:AWS Lambda／日本の会員データ | c=codepipeline:AWS CodePipeline／設定の配布 | y=lambda:AWS Lambda／欧州の会員データ | e=users:欧州の会員
 . | b=bedrock:Amazon Bedrock／jp. のプロファイル | . | f=bedrock:Amazon Bedrock／eu. のプロファイル | .
 . | g=server:図面のサーバー | o=outposts:AWS Outposts／小型モデル | . | .
 [region 東京リージョン] x b c; [region フランクフルトリージョン] y f; [dc 工場] g o
 a>x 1; x>b; e>y 2; y>f; g>o 3; c>x 4 dash; c>y dash; c>o dash''', steps=['日本の会員の相談は、東京リージョンで処理します。jp. の推論プロファイルは、日本の中だけで推論します。', '欧州の会員の相談は、フランクフルトリージョンで処理します。eu. の推論プロファイルは、EU の中だけで推論します。', '工場では、Outposts の EC2 で小型モデルを動かします。図面は工場の外に出ません。', '3 か所に配布するのは、プロンプトと設定だけです。会員のデータと図面は配布しません。'], d='''し 暗号化に使う KMS キーも、データと同じリージョンに作ります。
し 本部には、個人を特定できない集計値だけを送ります。
ほ global. の推論プロファイルはコストが下がりますが、処理するリージョンを限定できません。
試 「複数の法域の規制に従う」→ リージョンごとに配置し、地理的クロスリージョン推論を使います。
注 API の入口も、その地域のリージョンに置きます。東京の入口を通すと、相談の本文が EU の外に出ます。'''),
 code=dict(title='|会員の国|から、推論に使うリージョンを決める', sec='Python ・ 入口の Lambda', cap='会員が登録した国から、使ってよいリージョンと推論プロファイルを選ぶコード', lang='python', src='''PLACE = {
  "JP": {"region": "ap-northeast-1", "scope": "jp."},
  "DE": {"region": "eu-central-1",   "scope": "eu."},
  "FR": {"region": "eu-central-1",   "scope": "eu."},
}

def home(user):
    p = PLACE.get(user["country"])
    if p is None:
        raise Refused(f'{user["country"]} の処理場所が未登録です')
    return p

def ask(user, msgs, base_model):
    p = home(user)                      # 会員が登録した国で決める
    brt = boto3.client("bedrock-runtime",
                       region_name=p["region"])
    r = brt.converse(modelId=p["scope"] + base_model,
                     messages=msgs)
    audit(user=user["id"], region=p["region"],
          scope=p["scope"])             # 本文は記録しない
    return r''', marks=[(9, 'None', '処理する場所を決めていない国は拒否します。既定のリージョンでは処理しません。'), (17, 'scope', 'jp. や eu. を付けて、推論する地域を限定します。global. は使いません。'), (20, '本文', '処理したリージョンだけを記録します。相談の本文はログに残しません。')], d='''し `PLACE` の表は、法務の担当が管理します。国を追加するときは、この表だけを変更します。
し モデルによっては、jp. や eu. の推論プロファイルがありません。モデルカードで確認します。
ほ Route 53 の位置情報ルーティングは、利用者の現在地で振り分けます。旅行中の会員には使えません。
注 `audit` に渡す `user["id"]` も個人データです。記録は、その地域のリージョンに保存します。'''),
 table=dict(title='|データの所在地の要件|から、処理する場所を選ぶ', cols=['要件', '処理する場所', '使う機能'], rows=[('国・地域の中', 'その地域のリージョン', '地理的クロスリージョン推論'), ('特定の都市の中', 'AWS Local Zones', 'EC2 の小型モデル'), ('自社の建物の中', 'AWS Outposts', 'EC2 の小型モデル'), ('5G の端末に超低遅延', 'AWS Wavelength', 'EC2 の軽量な推論'), ('要件なし', '任意のリージョン', 'グローバルクロスリージョン推論')], hi=2, d='''し Outposts は、AWS が設置と保守を行う機器です。EC2・EBS・S3 などを、リージョンと同じ API で使えます。
ほ 端末の中で推論する方法もあります。通信が切れても動きますが、使えるモデルは小さくなります。
試 「クラウドとオンプレミスの間の安全な経路」→ AWS Direct Connect か Site-to-Site VPN です。
注 Outposts で使えるサービスの一覧に、Bedrock はありません。公開されている小型モデルを EC2 で動かします。'''),
 quiz=[('製造会社が、設計図を工場の外に出せない。設計図について回答するエージェントを、AWS と同じ API と管理の方法で作りたい。どうするか。', [('AWS Outposts の EC2 で、小型の言語モデルとベクトル検索を動かす', '設計図もモデルも工場の中にあり、AWS と同じ API で管理できます。'), ('設計図を東京リージョンの S3 に保存し、Bedrock を使う', '設計図が工場の外に出ます。'), ('設計図のファイル名だけを変えて、クラウドに送る', '設計図の内容が工場の外に出ます。'), ('グローバルの推論プロファイルを使う', '工場の外の、どのリージョンで処理されるかも限定できません。')], '建物の外に出せないデータは、AWS Outposts で処理します。'), ('欧州と日本に会員がいる。どちらの個人データも、その地域の外で処理してはいけない。エージェントのプロンプトと機能は同じにしたい。どうするか。', [('両方の地域に同じ構成をデプロイし、データはそれぞれに保存して、その地域の推論プロファイルを使う', 'コードとプロンプトだけを共有し、個人データは移動しません。'), ('すべてのデータを、欧州に集める', '日本のデータが、日本の外で処理されます。'), ('グローバルの推論プロファイルで、1 つにまとめる', '地域の外で処理されることがあります。'), ('データを暗号化して、日本に集める', '暗号化しても、欧州の外での処理になります。')], '構成とプロンプトは共有し、データは地域の中で処理します。')]),

dict(skill='2.3.5',
 t='|CodePipeline|で、プロンプトとモデルも自動テストする',
 wrong='プロンプトを画面で直接変更する',
 right='同じパイプラインで検査して公開する',
 need='プロンプト・モデル・ツールの変更も、コードと同じように検査して公開したい',
 cmp='''
 d=users:開発者 | p+=codepipeline:公開の手順 | c+=codebuild:検査と評価 | l=lambda:本番のアプリ
 . | . | . | w+=cloudwatch:品質とコスト
 - d>l bad 画面で変更
 + d>p; p>c; c>l; l>w''',
 prob='コードには検査があるのに、プロンプトは画面で変更していたため、アクセスキーの漏えいと 5 倍のコストが起きた',
 key='「生成 AI のコンポーネントを継続的にテスト・デプロイ」→ AWS CodePipeline と AWS CodeBuild',
 kw=('コードと依存ライブラリの脆弱性を、公開の前に検査したい', 'Amazon Inspector とシークレットの検査', 'コストと応答時間も、合格の条件に入れる'),
 d='''場 データは、決めた地域の外に出なくなりました。アプリは 15 に増え、毎日だれかがプロンプトを変更します。
場 ある日、プロンプトの例の中に、社内システムのアクセスキーが見つかりました。9 日間、モデルに送られていました。
し CodePipeline が、変更のたびに同じ順序で検査を実行します。1 つでも不合格なら公開しません。
し CodeBuild で、シークレットの検査、ツールの定義の検査、評価データによるテストを実行します。
ほ Bedrock Prompt Management のバージョンだけでは、コードとプロンプトの組み合わせを元に戻せません。
試 「セキュリティスキャン」「ロールバックのサポート」「自動テスト」→ 試験ガイドの CI/CD の言葉です。''',
 fig=dict(title='|7 つの検査|に合格した変更だけを、本番に公開する', g='''
 d=git:Git リポジトリ／コードとプロンプト | p=codepipeline:AWS CodePipeline／変更ごとに開始 | s=codebuild:AWS CodeBuild／静的な検査 | e=codebuild:AWS CodeBuild／評価データで比較
 h=users:承認者 | . | c=codedeploy:AWS CodeDeploy／10% から公開 | l=lambda:AWS Lambda／本番のアプリ
 . | . | . | w=cloudwatch:Amazon CloudWatch／品質とコスト
 [region] *
 d>p 1; p>s 2; s>e 3; e>c; h>c 承認; c>l 4; l>w; w>c 5 bad''', steps=['コード・プロンプト・ツールの定義を、同じリポジトリで管理します。', 'シークレット、ツールの形式、単体テストを確認します。', '評価データ 200 件と攻撃の例 40 件で、品質・コスト・応答時間を本番のバージョンと比べます。', '大きな変更は人が承認し、10% のリクエストから公開します。', 'アラームが発生したら、コードとプロンプトを一緒に前のバージョンに戻します。'], d='''し プロンプト・モデル ID・推論パラメータを、コードと一緒に 1 つのバージョンにします。まとめて元に戻せます。
し CodeDeploy は、Lambda 関数のエイリアスを使い、一部のリクエストから新しいバージョンに移します。
ほ Step Functions でも評価の手順を自動化できます。承認とデプロイの管理は CodePipeline が向きます。
試 「問題があれば自動で戻す」→ CodeDeploy の自動ロールバックと CloudWatch アラームです。
注 評価データに、お客様の個人情報を入れません。'''),
 code=dict(title='|シークレット・品質・コスト|の検査を、CodeBuild で実行する', sec='AWS CodeBuild ・ buildspec.yml', cap='検査が 1 つでも不合格なら、公開を停止する buildspec', lang='yaml', src='''version: 0.2
env:
  shell: bash
phases:
  install:
    commands: [ pip install -r requirements-test.txt ]
  build:
    commands:
      # 1. プロンプトとコードのシークレットの検査
      - detect-secrets-hook $(git ls-files prompts src)
      # 2. ツールの説明と、引数の形式
      - python checks/tools_schema.py tools/*.json
      # 3. 単体テスト（モデルは呼び出さない）
      - pytest tests/unit --junitxml=out/unit.xml
      # 4〜7. 品質・攻撃の例・コスト・応答時間
      - python checks/evaluate.py --cases cases/200.jsonl
          --attacks cases/attacks40.jsonl --baseline prod
          --max-cost-ratio 1.2 --max-p95-ms 6000
reports:
  unit: { files: [ out/unit.xml ] }
  eval: { files: [ out/eval.xml ] }''', marks=[(10, 'prompts', 'プロンプトも、コードと同じようにシークレットを検査します。'), (17, 'baseline', '現在の本番のバージョンと、同じ評価データで比べます。'), (18, '1.2', '品質が上がっても、コストが 1.2 倍を超えたら不合格にします。')], d='''し `detect-secrets-hook` は、公開ツールの detect-secrets のコマンドです。`checks` の 2 つは自作の検査です。
し `reports` に出力した結果は、CodeBuild のテストレポートで、前回の結果と比べられます。
ほ Amazon Inspector は、Lambda 関数のコードとコンテナイメージの脆弱性を検査します。
注 モデルの回答は毎回少し変わります。同じ質問を 3 回実行し、平均の点数で判定します。'''),
 table=dict(title='生成 AI の公開の前に|追加する検査|を決める', cols=['検査', '見つかる問題', '時間'], rows=[('シークレットの検査', 'プロンプトに書いたアクセスキー', '数秒'), ('ツールの定義の検査', '呼び出せなくなる変更', '数秒'), ('評価データによる品質', '前のバージョンからの低下', '数分'), ('攻撃の例', 'プロンプトインジェクションへの弱さ', '数分'), ('コストと応答時間', '長くなったプロンプト', '評価と同時')], hi=2, d='''し 数秒で終わる検査から実行します。明らかな誤りのために、評価の料金を払わずに済みます。
し 合格の条件は「品質 90% 以上」「コスト 1.2 倍以内」のように、数値で決めます。
ほ 本番での A/B テストは、公開した後に、利用者の反応で比べる方法です。
試 「公開の前に、品質の低下を見つける」→ パイプラインの中の自動評価です。'''),
 quiz=[('RAG のアプリで、コード・プロンプト・ナレッジベースの設定を変更する。品質の低下と安全の問題を公開の前に見つけ、問題があれば元に戻したい。どうするか。', [('すべてを Git で管理し、CodePipeline で検査・評価・段階的な公開・ロールバックを行う', 'どの変更も同じ検査を通り、まとめて前のバージョンに戻せます。'), ('コードだけをパイプラインに入れ、プロンプトはコンソールで変更する', 'プロンプトの問題が見つかりません。'), ('本番で、利用者に試してもらう', '利用者が先に問題を見つけることになります。'), ('月に 1 回、まとめて公開する', '1 回の変更が大きくなり、原因を特定しにくくなります。')], 'コード・プロンプト・設定を、同じパイプラインで検査します。'), ('新しいプロンプトで、評価の点数は 90 から 91 に上がった。しかし、1 件のコストは 3 倍、応答時間は 2 倍になり、公開の後に気づいた。パイプラインに何が必要だったか。', [('コストと応答時間にも合格の条件を決め、超えたら公開を停止する検査', '品質だけを確認すると、コストや応答時間の悪化を見落とします。'), ('点数が上がったら、自動で公開する設定', '1 点のために、3 倍のコストを払うことになります。'), ('評価を省略して、公開を速くする設定', '品質の低下も見つからなくなります。'), ('評価データを 5 件に減らす設定', 'コストの悪化は防げません。')], '合格の条件には、品質・コスト・応答時間の 3 つを入れます。')]),

dict(skill='2.3.5 2.3.3',
 t='|生成 AI ゲートウェイ|で、全アプリの上限とコストを管理する',
 wrong='アプリごとにモデルを呼び出す',
 right='全社のゲートウェイを通す',
 need='40 のアプリの上限・コスト・ログ・ガードレールを、1 か所で管理したい',
 cmp='''
 a=lambda:棚割りのアプリ | g+=apigw:生成 AI ゲートウェイ | b=bedrock:共通の上限
 c=lambda:ほかの 39 のアプリ | . | .
 - a>b bad 上限を使い切る; c>b x
 + a>g; c>g; g>b アプリごとの上限''',
 prob='1 つのアプリの終わらない繰り返しがアカウントの上限を使い切り、ほかの 39 のアプリも 3 時間止まった',
 key='「全社のモデルの利用を、上限・コスト・ログつきで一元管理」→ 生成 AI ゲートウェイ',
 kw=('アプリごとに、1 日のリクエスト数の上限を設定したい', 'API Gateway の使用量プラン', 'ゲートウェイが止まると全アプリが止まる。マルチ AZ で構成する'),
 d='''場 パイプラインができ、アプリは 40 に増えました。金曜の午後、棚割りのアプリが、終わらない繰り返しに入りました。
場 モデルの上限は、アカウントで共通です。40 のアプリが 3 時間止まり、原因のアプリを見つけるのに 1 時間かかりました。
し ゲートウェイは、アプリの認証・上限・モデルの選択・ガードレール・ログを、1 か所で受け持ちます。
し アプリは「small」「large」などの別名でモデルを指定します。モデルの入れ替えは、ゲートウェイの変更だけで済みます。
ほ 推論プロファイルのタグは、コストの集計に使えます。使いすぎを止めることはできません。
試 「一元化された抽象化レイヤー」「オブザーバビリティと制御」→ 生成 AI ゲートウェイです。''',
 fig=dict(title='|1 つのゲートウェイ|で、認証・上限・ログを管理する', g='''
 a=lambda:AWS Lambda／店舗のアプリ | g=apigw:Amazon API Gateway／アプリの認証 | r=lambda:AWS Lambda／モデルの選択 | b=bedrock:Amazon Bedrock／小型と大型のモデル
 k=ecs:Amazon ECS／本部のアプリ | w=cloudwatch:Amazon CloudWatch／アプリごとの記録 | d=dynamodb:Amazon DynamoDB／アプリごとの上限 | .
 . | . | n=sns:Amazon SNS／80% で通知 | .
 [region] *
 a>g 1; k>g; g>r; r>d 2; r>b 3; g>w 4; d>n 5''', steps=['すべてのアプリが、同じゲートウェイを呼び出します。アプリの名前は、認証の結果から取得します。', 'アプリごとに、1 日の金額と 1 分のトークン数の上限を確認します。超えたアプリだけを停止します。', '「small」「large」の別名からモデルを選び、ガードレールを付けて呼び出します。', 'リクエスト・トークン数・コストを、アプリごとに記録します。', '上限の 80% に達したら、アプリの担当に通知します。'], d='''し 棚割りのアプリが繰り返しに入っても、そのアプリだけが 429 エラーになります。ほかの 39 のアプリは動き続けます。
し 新しいアプリは、名前と上限を登録するだけで使えます。ログとガードレールは自動で付きます。
ほ 同じライブラリを配る方法もあります。バージョンが分かれ、使わないアプリも出てきます。
試 「チームごとの上限」「共通のガードレール」「モデルの入れ替え」がそろえば、ゲートウェイです。
注 ゲートウェイは単一障害点になります。複数の AZ で動かし、停止したときの代わりの経路も用意します。'''),
 code=dict(title='|アプリごとの 1 日の上限|を、DynamoDB で管理する', sec='Python ・ 全社の入口の Lambda と DynamoDB', cap='1 日の金額を確認し、別名からモデルを選ぶ、ゲートウェイの Lambda 関数', lang='python', src='''ALIAS = {"small": SMALL_ID, "large": LARGE_ID}

def handler(event, context):
    app = event["requestContext"]["authorizer"]["app"]
    body = json.loads(event["body"])
    plan = plans.get_item(Key={"app": app})["Item"]
    key = {"app": app, "day": str(date.today())}
    spent = usage.get_item(Key=key).get("Item", {}).get("yen", 0)
    if spent >= plan["yen_per_day"]:
        return res(429, "このアプリの、今日の上限です")
    if body["model"] not in plan["models"]:
        return res(403, "このアプリでは使えないモデルです")

    r = brt.converse(modelId=ALIAS[body["model"]],
        messages=body["messages"],
        guardrailConfig={"guardrailIdentifier": GUARD,
                         "guardrailVersion": GUARD_VER},
        requestMetadata={"app": app})
    usage.update_item(Key=key, UpdateExpression="ADD yen :y",
        ExpressionAttributeValues={":y": price(body, r["usage"])})
    return res(200, r["output"])''', marks=[(4, 'authorizer', 'アプリの名前は、認証の結果から取得します。本文に書かれた名前は信用しません。'), (9, 'yen_per_day', '上限を超えたアプリだけを停止します。ほかの 39 のアプリは動き続けます。'), (19, 'ADD', '使った金額を加算します。同時にリクエストが来ても、合計は正しく計算されます。')], d='''し 同時に多くのリクエストが来ると、上限を少し超えることがあります。厳密に止めるなら、先に見積もりの金額を加算します。
し 長い生成では、ストリーミングに対応した構成にします。
ほ API Gateway の使用量プランは、リクエスト数の上限です。トークン数や金額の上限は、このコードのように自分で管理します。
注 ゲートウェイのロール以外からの `InvokeModel*` を、SCP で拒否します。直接呼び出すアプリには、上限が適用されません。'''),
 table=dict(title='|ゲートウェイの作り方|を、必要な機能で選ぶ', cols=['作り方', '利点', '注意'], rows=[('API Gateway と Lambda', '規則を自由に実装できる', '自分で開発・運用する'), ('公開ソフトウェア（LiteLLM など）', '多くのモデルを同じ形式で呼び出せる', '更新と脆弱性の管理が必要'), ('Amazon Bedrock Gateway', '金額と回数の上限・モデルの別名', '2026 年 12 月はプレビュー'), ('推論プロファイルとタグ', 'コストを簡単に集計できる', '利用を停止できない'), ('アプリから直接呼び出す', '遅延が少ない', '全体の利用を把握できない')], hi=0, d='''し LiteLLM は、多くの提供元のモデルを同じ API の形式で呼び出す、オープンソースのゲートウェイです。ECS などで動かします。
ほ AgentCore Gateway は、エージェントのツールの入口です。モデルを呼び出す入口とは、役割が違います。
試 「運用の負担を減らす」という条件があれば、マネージドのサービスの組み合わせを優先します。
注 プレビューの機能は、本番での利用の前に、正式な提供の状況を確認します。'''),
 quiz=[('30 のチームが Bedrock を使う。チームごとの上限、コストの可視化、共通のガードレール、モデルの入れ替えを、アプリを変更せずに行いたい。どうするか。', [('全社の生成 AI ゲートウェイを作り、認証・上限・ガードレール・ログをまとめる', 'すべてのリクエストが 1 か所を通るので、設定の変更が 1 回で済みます。'), ('30 のチームに、同じライブラリを配る', 'バージョンが分かれ、使わないチームも出てきます。'), ('月末に、請求書を見て注意する', '使いすぎを、その日に止められません。'), ('全員で、1 つのアクセスキーを共有する', 'どのチームが使ったか分かりません。')], '多くのチームの利用を一元管理するのは、生成 AI ゲートウェイです。'), ('全社のゲートウェイを通さず、Bedrock を直接呼び出すチームが残っている。ガードレールも上限も適用されない。どうするか。', [('SCP などで、ゲートウェイのロール以外からの bedrock:InvokeModel* を拒否する', 'ゲートウェイを通るしか方法がなくなり、全チームに設定が適用されます。'), ('ゲートウェイの便利さを、もっと宣伝する', '直接呼び出す方法が残ります。'), ('ゲートウェイの利用料を、無料にする', '直接呼び出すことは、まだできます。'), ('直接呼び出した分を、月末に集計する', 'ガードレールも上限も適用されないままです。')], 'ゲートウェイの利用は、SCP で直接の呼び出しを拒否して徹底します。')])]
SERVICES = [('eventbridge', 'Amazon EventBridge', '既存システムと疎結合にするイベントの配信'),
 ('apigw', 'Amazon API Gateway', '既存の画面から呼び出す API と、全社のゲートウェイ'),
 ('idc', 'AWS IAM Identity Center', '会社の ID でのサインインと、部門の属性'),
 ('privatelink', 'AWS PrivateLink', 'インターネットを通らない Bedrock への接続'),
 ('orgs', 'AWS Organizations', 'SCP による、使えるモデルの制限'),
 ('outposts', 'AWS Outposts', '自社の建物の中での推論'),
 ('codepipeline', 'AWS CodePipeline', 'プロンプトとモデルの検査と公開'),
 ('bedrock', 'Amazon Bedrock Gateway', '上限とモデルの別名の管理（プレビュー）')]
SOURCES = ['https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html|EventBridge：イベントパターン',
 'https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html|Lambda：関数 URL',
 'https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.html|IAM Identity Center：属性での制御',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.html|Bedrock：インターフェイスエンドポイント',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/security-iam.html|Bedrock：IAM',
 'https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html|Organizations：SCP',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/geographic-cross-region-inference.html|Bedrock：地理的なクロスリージョン推論',
 'https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html|AWS Outposts とは',
 'https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html|CodeBuild：buildspec',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/gateway.html|Bedrock Gateway（プレビュー）']
