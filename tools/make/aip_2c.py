# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その3（タスク 2.3：企業のシステムとの統合）の原稿。"""
META = dict(gl_per=10,
 id='aip-2c',
 task='2.3',
 title='エンタープライズ統合',
 part_title='分野2 その3',
 task_ja='エンタープライズ統合アーキテクチャを設計し、実装する',
 hero=('エンタープライズ', '統合アーキテクチャ'),
 hero_sub='Amazon\xa0EventBridge・Amazon\xa0SQS・Amazon\xa0API\xa0Gateway・AWS\xa0PrivateLink・IAM\xa0Identity\xa0Center・AWS\xa0Organizations・AWS\xa0Outposts・AWS\xa0CodePipeline',
 intro='推論のコストは 4 分の 1 になりました。次は、20 年使っている受注システムとの統合と、海外や工場への展開です。既存システムを止めずに統合する方法を、7 つのケースで学びます。',
 how_title='システム統合は、|疎結合 → アクセスコントロール → 標準化|の順に設計する',
 how=[('1. 疎結合', 'blue', 'eventbridge:Amazon EventBridge|注文のイベント -> lambda:AWS Lambda|後から処理', ['業務の処理の中で、モデルの応答を待ちません。', 'イベントを受け取り、非同期で処理します。', '既存の画面には、API で機能を追加します。']), ('2. アクセスコントロール', 'purple', 'idc:IAM Identity Center|部門の属性 -> role:IAM ロール|最小権限', ['会社の ID で、社員を認証します。', '使えるモデルとデータを、部門の属性で制限します。', '外に出せないデータは、国や工場の中で処理します。']), ('3. 標準化', 'green', 'codepipeline:AWS CodePipeline|検査と公開 -> apigw:Amazon API Gateway|全社のゲートウェイ', ['プロンプトの変更も、パイプラインで検査します。', 'モデルの呼び出しを、ゲートウェイに集約します。', '上限・コスト・ログを、アプリごとに管理します。'])],
 goal='40 のアプリが使っても、受注が止まらない構成',
 back='7 つの間違いを直した構成',
 closing=('既存システムを止めず、', 'モデルを一元管理する'),
 rules=[('業務の処理の中で、モデルの応答を待たない', 'イベントを送って非同期で処理し、結果は後から反映する'), ('エージェントには、利用者本人の権限だけを使わせる', '共有のロールで動かすと、全員がすべてのデータを見られる'), ('全社のモデル呼び出しは、1 つのゲートウェイを通す', '上限・コスト・ログの管理を、アプリごとに作らない')],
 next='次は「分野2 その4・基盤モデルの API の統合」（タスク 2.4）',
 terms={'疎結合': '一方が停止しても、もう一方は動き続ける統合の方法', 'シークレット': 'パスワードやアクセスキーなど、外に出してはいけない値', '関数 URL': 'Lambda 関数に付ける、専用の HTTPS エンドポイント。API Gateway を使わずに、関数を呼び出せる', '許可リスト': '使用を許可する物だけを書いた一覧。この構成では、承認したモデルの一覧', 'ID フェデレーション': '会社の ID で認証し、AWS の一時認証情報を渡すこと', 'セッションタグ': 'ロールを引き受けるときに付け、IAM ポリシーの条件で使うタグ', '属性ベースのアクセスコントロール': '部門などの属性をタグとして使い、権限を決める方法（ABAC）', '外部 ID': '取引先がロールを引き受けるとき、信頼ポリシーの条件で確認する値。混乱した代理の問題を防ぐ', 'インターフェイス VPC エンドポイント': 'VPC の中のプライベート IP で、AWS のサービスに接続するエンドポイント。AWS PrivateLink を使う', '推論プロファイル': 'モデルと、推論するリージョンの範囲を定義した、Bedrock\xa0のリソース。タグを付けると、コストを集計できる', '地理的クロスリージョン推論': '日本や EU など、決まった地域の中の複数のリージョンで推論する Bedrock の機能', 'グローバルクロスリージョン推論': 'Bedrock の機能。推論を世界中のリージョンに振り分ける。処理する国は限定できない', 'Prompt Management': 'Amazon Bedrock Prompt Management。プロンプトを保存し、バージョンを管理する機能', 'バージョン': 'プロンプト・モデル ID・コードなどを、後で戻せるように番号を付けて保存したもの', '生成 AI ゲートウェイ': '全社のモデルの呼び出しを受け付け、認証・上限・ログを 1\xa0か所で管理する仕組み', 'Bedrock Gateway': 'Amazon Bedrock Gateway。モデルの別名と、金額や回数の上限を管理する Bedrock の機能（プレビュー）'},
 d_how='''章 タスク 2.3 で問われるのは、既存システムとの統合、既存アプリの機能の拡張、アクセスコントロール、データレジデンシー、CI/CD とゲートウェイの 5 つです。
章 共通する考え方は「既存システムを止めない」「利用者の権限を超えない」「設定を 1 か所で管理する」です。
読 左の列から順に検討します。右の列は、アプリの数が増えてから必要になる仕組みです。''',
 d_task='''章 イベント駆動と API で、既存システムに生成 AI の機能を追加します。
章 会社の ID・VPC エンドポイント・SCP で、使えるモデルとデータを制限します。
章 CI/CD とゲートウェイで、全社の公開と利用の方法をそろえます。
読 ケース 1・2 が統合、ケース 3・4 がアクセスコントロール、ケース 5 がデータレジデンシー、ケース 6・7 が運用の標準化です。''',
 goal_g='''
 . | . | i=idc:IAM Identity Center／部門の属性#3 | . | s=orgs:AWS Organizations／SCP の許可リスト#4
 u=users:社員 | . | a=ecs:Amazon ECS／社内のアプリ | g=apigw:Amazon API Gateway／全社のゲートウェイ#2,7 | r=lambda:AWS Lambda／上限とモデルの選択
 o=onprem:受注システム | e=eventbridge:Amazon EventBridge／注文のイベント#1 | q=sqs:Amazon SQS／分類のキュー | l=lambda:AWS Lambda／備考の分類 | v=privatelink:VPC エンドポイント／bedrock-runtime
 f=outposts:AWS Outposts／図面と小型モデル#5 | . | . | p=codepipeline:AWS CodePipeline／検査と公開#6 | b=bedrock:Amazon Bedrock／承認したモデル
 [region] a g r v e q l b p; [dc 工場] f
 u>a; i>a; a>g; g>r; s>r dash; r>v; v>b; o>e; e>q; q>l; l>g; p>l; p>f dash''',
 d_goal='''章 受注システムはイベントを送るだけなので、モデルが遅れても受注は止まりません。
章 社員のアプリも備考の分類も、同じゲートウェイを通ってモデルを呼び出します。
読 上の段が社員のアプリ、中央の段が受注システムとの統合、下の段が公開と工場の構成です。
読 図は東京リージョンです。欧州の会員のデータは、フランクフルトリージョンに作った同じ構成で処理します。''',
 d_back='''章 7 つのケースで直した所を、1 つの構成図で振り返ります。
読 矢印をたどり、社員の質問と注文のイベントが、どのサービスを順に通るかを説明してみてください。
読 AWS Organizations からの点線は、通信ではありません。SCP が、アカウントのロールに使えるモデルの上限を適用することを表します。''',
 names={'手動承認': ('承認者が承認するまで、パイプラインを次のステージに進めない CodePipeline のアクション', 'https://docs.aws.amazon.com/codepipeline/latest/userguide/approvals.html')},
 no=('ゲートウェイ', '分類', 'Prompt', 'Gateway', 'プライベート', 'リプレイ', 'データキャプチャ'))
CASES = [
dict(skill='2.3.1',
 t='|EventBridge と SQS|で、受注システムとモデルを疎結合にする',
 wrong='受注の処理の中でモデルの応答を待つ',
 right='イベントを送り、後から分類する',
 need='20 年使っている受注システムに影響を与えずに、生成 AI の分類を追加したい',
 cmp='''
 o=onprem:受注システム | e+=eventbridge:注文のイベント | q+=sqs:分類のキュー | l=lambda:備考の分類
 . | . | . | b=bedrock:基盤モデル
 - o>l 同期で呼び出し; l>b bad 40 秒の遅延
 + o>e; e>q; q>l; l>b''',
 prob='受注の処理の中でモデルを同期で呼び出したため、応答が 40 秒遅れた日に、受注が 52 分間停止した',
 key='「既存システムに影響を与えずに追加」→ EventBridge と SQS による疎結合',
 kw=('社内のデータベースの変更を、継続的に同期したい', 'AWS DMS の CDC（変更データキャプチャ）', 'データベースの変更ログを読み取り、変更だけを複製する'),
 d='''場 受注システムは 20 年使われ、変更できる人は 2 人だけです。備考欄の「ギフト」「急ぎ」を、モデルで分類することにしました。
場 担当は、注文を保存する処理の途中に、モデルの呼び出しを追加しました。11 月の夕方に応答が遅れ、380 店の受注が止まりました。
し 受注システムは、注文のイベントを EventBridge に送るだけです。モデルの応答は待ちません。
し SQS のキューは、メッセージを既定で 4 日、最長で 14 日保存します。モデルが停止しても、回復した後に処理できます。
ほ 同期の API は、その場で結果が必要なときに使います。タイムアウトしたときに表示する内容も決めておきます。
試 「レガシーシステム」「疎結合」「影響を与えない」→ イベント駆動アーキテクチャです。''',
 fig=dict(title='受注システムは|イベントを送るだけ|にし、分類は後で行う', g='''
 o=onprem:受注システム／注文を保存 | e=eventbridge:Amazon EventBridge／注文のイベント | q=sqs:Amazon SQS／分類のキュー | l=lambda:AWS Lambda／備考の分類 | n=dynamodb:Amazon DynamoDB／分類の結果
 . | . | x=sqs:デッドレターキュー／失敗したメッセージ | b=bedrock:Amazon Bedrock／基盤モデル | .
 [region] *
 o>e 1; e>q 2; q>l 3; l>b; l>n 4; q>x 5 bad''', steps=['受注システムは、注文のイベントを EventBridge に送ります。モデルの応答は待ちません。', 'EventBridge のルールが、備考のある注文のイベントだけを、SQS のキューに送ります。', 'Lambda 関数が、モデルのクォータを超えない速さでキューから読み取り、備考を分類します。', '分類の結果は、別のテーブルに保存します。受注のテーブルは変更しません。', '5 回失敗したメッセージは、デッドレターキューに移します。ほかの注文の処理は続きます。'], d='''し 注文の保存と同じトランザクションで、送信用のテーブルにイベントを書きます。送り忘れを防ぐ、トランザクションアウトボックスパターンです。
し 画面は、結果がまだないとき「未判定」と表示します。担当は、結果を待たずに出荷の準備を始められます。
ほ 受注システムのコードを変更できないなら、AWS DMS の CDC で、データベースの変更を取り出す方法があります。
ほ Step Functions は、複数の処理を順番に実行するときに使います。1 つの処理なら、SQS と Lambda で足ります。
試 「結果は後でよい」「ピークのときに失われる」→ SQS のキューで受け止めます。
注 同じイベントが 2 回以上届くことがあります。注文番号で、処理済みかを確認します。'''),
 code=dict(title='|備考のある注文|だけを、SQS のキューに送る', sec='AWS CloudFormation ・ EventBridge と SQS', cap='備考のある注文だけをキューに入れ、Lambda 関数で処理するテンプレート', lang='yaml', src='''NewOrder:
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
    { maxReceiveCount: 5, deadLetterTargetArn: !Ref Dead } }
ReadNotes:
  Type: AWS::Lambda::EventSourceMapping
  Properties: { EventSourceArn: !GetAtt Notes.Arn,
    FunctionName: !Ref Fn,
    ScalingConfig: { MaximumConcurrency: 20 } }''', marks=[(9, 'anything-but', '備考が空の注文は対象外です。7 割の注文で、モデルの料金がかかりません。'), (15, 'maxReceiveCount', '5 回失敗すると、デッドレターキューに移します。ほかの注文の処理は続きます。'), (20, 'MaximumConcurrency', '同時実行の上限を 20 にし、モデルのクォータを超えないようにします。')], d='''し `VisibilityTimeout` は、Lambda 関数のタイムアウトの 6 倍以上が推奨です。ここでは 60 秒の 6 倍で 360 秒です。
し `ReportBatchItemFailures` を追加すると、失敗したメッセージだけを再試行します。ないと、1 件の失敗でも、まとめて渡したメッセージ（既定は 10 件）をすべて再試行します。
ほ `MaximumConcurrency` は、このキューからの実行だけの上限です。関数全体の上限は、予約された同時実行で設定します。
注 EventBridge から SQS に送るには、キューのポリシーで `events.amazonaws.com` からの送信を許可します。
注 `AWS::Events::Rule` は、classic のイベントバスの書き方です。2026 年 9 月からの新しいバスは、サブスクライバーで配信します。'''),
 table=dict(title='既存システムと生成 AI の|統合の方法|を比較する', cols=['統合の方法', '向く場面', '停止や変更の影響'], rows=[('イベント（EventBridge・SQS）', '結果は後でよい', '業務は続き、後から処理する'), ('同期の API（API Gateway）', 'その場で結果が必要', '画面がタイムアウトする'), ('データの同期（AWS DMS）', '社内データの検索', '前回までのデータを使う'), ('ファイル（Transfer Family・S3）', '夜間にまとめて処理', '次の回に処理する'), ('画面の自動操作（RPA）', 'システムに API がない', '画面の変更で動かなくなる')], hi=0, d='''し DMS の CDC は、元のデータベースの変更ログを読み取り、変更だけを複製先に反映します。
し AWS Transfer Family は、SFTP などで受け取ったファイルを、S3 か EFS に保存します。S3 のイベントから処理を始められます。
し RPA は、人の画面操作をソフトウェアで再現する方法です。画面の配置が変わると、操作に失敗します。
ほ Amazon AppFlow は、SaaS のデータを S3 などに同期するサービスです。コードを書かずに設定できます。
試 試験ガイドの例は「API による統合」「イベント駆動」「データの同期」の 3 つです。
注 同期の API を選ぶなら、タイムアウトしたときに画面に表示する内容を、先に決めます。'''),
 quiz=[('20 年使っている受注システムに、注文の備考を生成 AI で分類する機能を追加する。結果は数分後でよいが、モデルの応答が遅れても受注を止めてはいけない。どうするか。', [('注文のイベントを EventBridge に送信し、SQS と Lambda で非同期に分類する', '受注システムはイベントを送るだけなので、モデルの遅れの影響を受けません。'), ('API Gateway に分類の API を作り、受注の処理の中から同期で呼び出す', '分類の API の応答を待つので、モデルの遅れが受注の遅れになります。'), ('Step Functions の Express ワークフローを同期で実行し、完了してから注文を保存する', '同期の実行はワークフローの完了を待つので、モデルの遅れが受注の遅れになります。'), ('Bedrock のプロビジョンドスループットを購入し、受注の処理の中でモデルを呼び出す', '混雑の遅れは減りますが、モデルが停止すると受注も止まります。')], '既存システムへの影響を避けるなら、イベント駆動で疎結合にします。'), ('SQS のキューを読み取る Lambda 関数が、ときどき同じ注文を 2 回処理し、確認メールが 2 通届く。関数にエラーの記録はない。どう直すか。', [('注文番号で処理済みかを確認し、未処理の注文だけを処理する', 'EventBridge と SQS の標準キューは、同じメッセージを 2 回以上届けることがあります。受け取る側を冪等にします。'), ('可視性タイムアウトを、関数のタイムアウトより短くする', '処理の途中のメッセージがもう一度読み取られ、重複が増えます。'), ('関数の予約された同時実行を 1 にする', '同時に処理する数が減るだけで、2 回届いたメッセージは 2 回処理します。'), ('キューの maxReceiveCount を 1 にする', '失敗したメッセージを早く移す設定です。成功した処理の重複は防げません。')], '少なくとも 1 回届く仕組みでは、処理を冪等にします。')]),

dict(skill='2.3.2 2.3.1',
 t='|API Gateway|で、既存の画面に生成 AI の機能を追加する',
 wrong='チャットの画面を別に作る',
 right='既存の画面から API を呼び出す',
 need='店舗の担当が毎日使う画面の中で、生成 AI を使えるようにしたい',
 cmp='''
 u=users:店舗の担当 | w=ec2:接客システム | a+=apigw:下書きの API | l+=lambda:下書きの作成
 . | c-=ecs:別のチャットの画面 | . | b=bedrock:基盤モデル
 - u>w; u>c bad 利用率 6%; c>b
 + u>w 利用率 81%; w>a; a>l; l>b''',
 prob='チャットの画面が別にあり、1 件で 7 回のコピーと貼り付けが必要なため、利用率は 6% だった',
 key='「既存のアプリに生成 AI の機能を追加」→ API\xa0Gateway と Lambda で作った API',
 kw=('SaaS の Webhook を受け取り、生成 AI で処理したい', 'Webhook を処理する Lambda\xa0関数', '関数 URL で受け取り、署名を確認してキューに入れる'),
 d='''場 受注は止まらなくなりました。次は、店舗の担当の支援です。担当者向けに新しいチャットの画面を作りましたが、1 か月後の利用率は 6% でした。
場 「お客様の前で別の画面を開き、番号をコピーして、回答を貼り付ける時間はありません」と、担当は話しました。
し API Gateway が認証とスロットリングを行い、Lambda 関数が必要なデータを集めてモデルを呼び出します。
し 既存の画面が送るのは注文番号だけです。注文と会員の情報は、API の側で取得します。
ほ AWS Amplify で新しい画面を作る方法は、既存の画面がないときに向きます。
試 「マイクロサービスとの統合」→ API Gateway、「Webhook の処理」→ Lambda です。''',
 fig=dict(title='接客システムは |API|、社内チャットは |Webhook| で統合する', g='''
 u=users:店舗の担当 | c=ec2:Amazon EC2／接客システム | a=apigw:Amazon API Gateway／認証とスロットリング | l=lambda:AWS Lambda／下書きの作成 | d=dynamodb:Amazon DynamoDB／注文と会員
 . | . | . | b=bedrock:Amazon Bedrock／規則の検索と生成 | .
 s=ci-chat:社内チャット／Webhook を送信 | w=lambda:AWS Lambda／署名の確認 | q=sqs:Amazon SQS／質問のキュー | z=lambda:AWS Lambda／質問への回答 | .
 [region] * -s; [vendor 外部の SaaS] s
 u>c; c>a 1; a>l; l>d 2; l>b 3; s>w 4; w>q; q>z; z>b; z>s 5 dash 回答を投稿''', steps=['接客システムの画面に、ボタンを 1 つ追加します。API に送るのは注文番号だけです。', 'Lambda 関数が、注文と会員の情報を DynamoDB から取得します。担当はコピーしません。', 'Bedrock のナレッジベースで社内の規則を検索し、下書きと根拠を返します。送信は担当が行います。', '社内チャットの Webhook を受けた Lambda 関数は、署名を確認してキューに入れ、すぐに応答します。', '別の Lambda 関数が回答を作成し、社内チャットの API で投稿します。'], d='''し 画面には、下書きと、根拠にした規則へのリンクを表示します。担当が修正した量は、品質の指標になります。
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
    return {"statusCode": 202}               # 処理を待たずに応答''', marks=[(10, 'time.time()', '5 分より古いリクエストは拒否します。盗んだリクエストを再送するリプレイ攻撃を防ぎます。'), (14, 'compare_digest', '署名の一致を確認します。送信元になりすましたリクエストを拒否します。'), (18, '202', 'モデルの処理を待たずに「受付済み」を返します。送信元のタイムアウトと再送を防ぎます。')], d='''し 署名の作り方とヘッダーの名前は、送信元のサービスごとに違います。送信元の公式の説明に合わせます。
し `secret()` は、署名の計算に使うシークレットを、Secrets Manager から取得する関数です。コードには書きません。
し 関数 URL は、本文を Base64 でエンコードして渡すことがあります。署名を計算する前に、元の本文に戻します。
ほ 関数 URL は、Lambda だけで HTTPS エンドポイントを作れます。使用量プランや WAF が必要なら、API Gateway を使います。
注 関数 URL の認証を `NONE` にすると、だれでも呼び出せます。署名の確認を必ず行います。'''),
 table=dict(title='生成 AI の機能を|追加する場所|ごとに、統合の方法を選ぶ', cols=['追加する場所', '統合の方法', '例'], rows=[('毎日使う画面', 'API Gateway と Lambda', '返信の下書き'), ('社内チャット', 'Webhook と関数 URL', '社内の質問への回答'), ('業務のイベント', 'EventBridge', '苦情の登録時に要約'), ('電話', 'Amazon Connect Customer', '通話後の記録'), ('新しい画面', 'AWS Amplify', '分析専用のアプリ')], hi=0, d='''し Amazon Connect Customer（旧 Amazon Connect）は、通話の文字起こしや要約の機能を持つ、コンタクトセンターのサービスです。
し AWS Amplify は、Web アプリとモバイルアプリを構築し、公開するサービスです。
ほ 複数の画面で同じ機能を使うなら、画面ごとにモデルを呼び出さず、1 つの API を共有します。
試 試験ガイドの例は、API Gateway・Webhook の Lambda 関数・EventBridge の 3 つです。
注 新しい画面は、担当が別に開く必要があります。利用率を毎月確認します。'''),
 quiz=[('既存の接客アプリに、ボタンを押すと返信の下書きをその場で表示する機能を追加する。ほかのアプリからも、後で同じ機能を使う予定である。どう作るか。', [('下書きを作る API を API Gateway と Lambda で作り、各アプリから呼び出す', '認証と上限を 1 か所にまとめ、どのアプリからも同じ機能を使えます。'), ('EventBridge で下書きの依頼を配信し、結果を後から受け取る', '担当は画面で下書きを待っています。非同期の配信では、その場で表示できません。'), ('AWS Amplify で、下書きを作る専用の画面を新しく作る', '担当が別の画面を開き、コピーと貼り付けをする手間が残ります。'), ('接客アプリに IAM ユーザーのアクセスキーを入れ、モデルを直接呼び出す', 'アクセスキーが漏えいする危険があり、アプリごとに同じ処理を作ることになります。')], '複数のアプリで使う機能は、API にして共有します。'), ('外部サービスの Webhook を受け取り、モデルで要約する。処理に 40 秒かかり、送信元は 10 秒でタイムアウトして、同じリクエストを何度も送る。どう直すか。', [('署名を確認して SQS に入れ、すぐに 202\xa0を返し、要約は後で行う', '送信元を待たせず、再送も防げます。'), ('API Gateway の統合タイムアウトを 60\xa0秒に延ばす', '先にタイムアウトするのは送信元です。10 秒で切れることは変わりません。'), ('Lambda 関数のメモリを増やす', '時間の大半はモデルの応答を待つ時間なので、10 秒には収まりません。'), ('リクエストの ID を DynamoDB に記録し、2 回目からは無視する', '要約の重複は防げますが、送信元のタイムアウトと再送は続きます。')], 'Webhook は、受け付けと処理を分け、すぐに応答します。')]),

dict(skill='2.3.3',
 t='|IAM Identity Center|で、社員の権限を部門ごとに分ける',
 wrong='共有の ID と 1 つのロールで使う',
 right='社員の部門の属性で権限を決める',
 need='社員を会社の ID でサインインさせ、部門ごとに使えるデータとモデルを変えたい',
 cmp='''
 u=users:社員 | i+=idc:会社の ID | a=ecs:社内のアプリ | d=dynamodb:相談の記録
 . | . | . | t=cloudtrail:操作の記録
 - u>a 共有の ID; a>d bad 全員分; d>t bad 実行者は不明
 + u>i; i>a 部門; a>d 自部門だけ; d>t 本人の名前''',
 prob='ID とロールを全員で共有したため、だれでもすべての相談の記録を読め、退職者もサインインできた',
 key='「会社の ID でサインインし、部門ごとに権限を変える」→ IAM Identity Center と属性ベースのアクセスコントロール（ABAC）',
 kw=('お客様向けのアプリで、利用者をサインインさせたい', 'Amazon Cognito', '社員は IAM Identity Center、お客様は Amazon Cognito'),
 d='''場 店舗の担当の 81% が使うようになりました。監査の担当が「この会員の情報を見たのは、だれですか」と尋ねます。
場 記録の実行者は、4 万件すべてが `genai-app` でした。3 か月前に退職した人も、共有の ID でサインインできました。
し 会社の ID プロバイダーとは、SCIM で社員と部門の情報を同期し、SAML 2.0 でサインインを連携します。
し 部門の属性をセッションタグとして渡すと、IAM ポリシーの条件で使えます。
ほ Amazon Cognito は、お客様など、社外の利用者の認証に使います。
試 「ID フェデレーション」「ロールベースのアクセスコントロール（RBAC）」「最小権限」→ 試験ガイドの 2.3.3 の言葉です。''',
 fig=dict(title='社員の|部門の属性|を、セッションタグとしてロールに渡す', g='''
 . | . | . | r=role:IAM ロール／1 時間の認証情報 | .
 u=users:社員 | i=idc:IAM Identity Center／部門の属性 | . | a=ecs:Amazon ECS／社内のアプリ | d=dynamodb:Amazon DynamoDB／自部門の行だけ
 p=onprem:ID プロバイダー／社員の情報 | . | b=bedrock:Amazon Bedrock／自部門のモデルだけ | . | t=cloudtrail:AWS CloudTrail／実行者の記録
 [region] a d t b
 p>i 1; u>i 2; i>a; a>r 3; a>d 4; a>b 4; d>t 5 dash; b>t dash''', steps=['会社の ID プロバイダーの社員と部門の情報を、IAM Identity Center に同期します。', '社員は会社の ID でサインインします。退職者の ID を無効にすると、サインインできなくなります。', 'アプリは、部門をセッションタグに付けてロールを引き受けます。一時認証情報は 1 時間で失効します。', 'IAM ポリシーの条件で、同じ部門の行とモデルだけを許可します。', 'ロールのセッション名には社員の ID を使います。CloudTrail の記録から、実行者を確認できます。'], d='''し DynamoDB の項目の読み取りは、CloudTrail のデータイベントです。既定では記録されないので、証跡で有効にします。
し ロールの信頼ポリシーで、`sts:AssumeRole` と `sts:TagSession` の両方を許可します。`sts:TagSession` がないと、タグを渡せません。
し エージェントが動くときも、利用者本人の情報を渡します。本人とエージェントの両方に許可された操作だけを実行します。
ほ ロールベースのアクセスコントロール（RBAC）は、部門ごとにロールを作る方法です。60 の部門なら、60 個のロールの管理が必要です。
試 「部門が増えても、ポリシーを変更しない」→ 属性ベースのアクセスコントロール（ABAC）です。
注 利用者がタグの値を変更できると、権限を超えられます。属性の更新は、人事の担当だけに許可します。'''),
 code=dict(title='IAM ポリシーの条件で、|自部門の行とモデル|だけを許可する', sec='IAM ポリシー ・ 属性ベースのアクセスコントロール（ABAC）', cap='同じ部門の行と推論プロファイルだけを許可する IAM ポリシー', lang='json', src='''{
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
}''', marks=[(9, 'LeadingKeys', 'テーブルのパーティションキーが部門です。自分の部門の行だけを読めます。'), (10, 'PrincipalTag', 'ロールを引き受けるときに渡した、社員の部門です。部門が増えても、ポリシーは同じです。'), (18, 'ResourceTag', '自部門のタグが付いた推論プロファイルだけを使えます。コストも部門ごとに集計できます。')], d='''し 推論プロファイルを使うには、その先の基盤モデルへの許可も、別のステートメントで必要です。
し `Scan` は許可しません。`Scan` では `LeadingKeys` の条件が働かず、すべての行を読めるためです。
ほ データレイクの表を行や列の単位で制限するなら、AWS Lake Formation を使います。
試 「1 つのポリシーで」「部門が増えても」→ `aws:PrincipalTag` を条件に使うポリシーを選びます。
注 RAG では、ナレッジベースのメタデータフィルターにも、部門の条件を付けます。'''),
 table=dict(title='|利用者の種類|ごとに、認証の方法を選ぶ', cols=['利用者', 'サービス・機能', '要点'], rows=[('社員（会社の ID）', 'IAM Identity Center', '部門の属性を渡す'), ('お客様', 'Amazon Cognito', 'ユーザープールでサインイン'), ('AI エージェント', 'AgentCore Identity', '外部のサービスの認証情報を保管'), ('取引先の AWS アカウント', 'IAM ロールの引き受け', '外部 ID を信頼ポリシーに指定'), ('社内のサーバー', 'IAM Roles Anywhere', '証明書で一時認証情報を取得')], hi=0, d='''し AgentCore Identity は、エージェントに ID を割り当て、利用者の代わりに外部のサービスへ接続するトークンを管理します。
し IAM Roles Anywhere は、X.509 証明書を使い、AWS の外のサーバーに一時認証情報を渡します。
ほ Cognito のユーザープールはサインイン、ID プールは AWS の一時認証情報の取得に使います。
試 「取引先に権限を渡す」→ 外部 ID を付けた IAM ロールです。混乱した代理の問題を防ぎます。
注 アクセスキーを共有する選択肢は、どの場面でも誤りです。'''),
 quiz=[('社員が会社の ID で社内の生成 AI アプリにサインインし、自分の部門のデータだけを使えるようにしたい。部門は 60 あり、よく変わる。運用の負担が最も少ない方法はどれか。', [('IAM Identity Center で会社の ID と連携し、部門の属性をセッションタグにして、ポリシーの条件で比べる', '1 つのポリシーをすべての部門に適用でき、異動も属性の変更だけで済みます。'), ('部門ごとに IAM ロールとポリシーを作り、社員を割り当てる', '制限はできますが、部門が変わるたびに、ロールとポリシーの変更が必要です。'), ('Amazon Cognito のユーザープールに全社員を登録し、部門のグループを作る', '社員の ID を 2 か所で管理することになり、異動や退職の反映も漏れます。'), ('アプリの画面で部門を選ばせ、選んだ部門のデータだけを検索する', '社員がほかの部門も選べるので、アクセスを制限できません。')], '部門が多く、よく変わるなら、属性ベースのアクセスコントロールを使います。'), ('エージェントが、社内のすべてのデータを読めるロールで動いている。一般の社員が依頼すると、本人には権限のない情報も返ってくる。どう直すか。', [('本人の情報をエージェントに渡し、本人とエージェントの両方に許可されたデータだけを使わせる', 'エージェントを経由して、本人の権限を超えることを防げます。'), ('エージェントのロールの権限を、使うテーブルだけに減らす', '読める範囲は狭くなりますが、依頼した社員による違いは生まれません。'), ('「権限のない情報は見せない」とプロンプトに書く', 'プロンプトの指示は、毎回守られるとは限りません。'), ('Bedrock Guardrails で、機密の話題を拒否する', '話題や個人情報は検査できますが、社員ごとの権限は判定できません。')], 'エージェントは、利用者本人の権限の範囲で動かします。')]),

dict(skill='2.3.3 2.3.5',
 t='|SCP と VPC エンドポイント|で、使用するモデルと経路を制限する',
 wrong='どのモデルも、どこからでも使える',
 right='承認したモデルだけを社内から使う',
 need='承認したモデルだけを、社内のネットワークから使えるようにしたい',
 cmp='''
 l=lambda:社内のアプリ | n-=nat:インターネット経由 & p+=privatelink:VPC エンドポイント | m-=bedrock:31 のモデル & k+=bedrock:承認した 6 モデル | c=client:社外の端末
 s+=orgs:SCP の許可リスト | . | x+=bedrock:未承認のモデル! | .
 [vpc] l n p
 - l>n; n>m bad; c>m bad
 + l>p; p>k; p>x x; s>l dash; c>k x''',
 prob='全アカウントで 31 のモデルを自由に使え、利用条件を確認していない 9 つのモデルに、会員の相談を送っていた',
 key='「組織の全アカウントで、使えるモデルを制限」→ AWS Organizations のサービスコントロールポリシー（SCP）',
 kw=('VPC から、インターネットを通らずに Bedrock を呼び出したい', 'bedrock-runtime のインターフェイス VPC エンドポイント', 'ゲートウェイエンドポイントは、S3 と DynamoDB 専用'),
 d='''場 部門ごとに権限を分けました。請求書を見た法務の担当が「このモデルの提供元の利用条件は、確認しましたか」と尋ねます。
場 社内で使われたモデルは 31 でした。そのうち 9 つは、利用条件をだれも確認しないまま、会員の相談を処理していました。
し SCP は、組織のすべてのメンバーアカウントに適用されます。アカウントの管理者も、SCP を超える操作はできません。
し VPC エンドポイントを使うと、プライベートサブネットから、インターネットを通らずに Bedrock に接続できます。
ほ IAM ポリシーは、アカウントの管理者が変更できます。組織全体を制限するときは、SCP を使います。
試 「全アカウント」「管理者にも変更させない」→ SCP、「インターネットを通らない」→ AWS PrivateLink です。''',
 fig=dict(title='承認したモデルだけを、|VPC エンドポイント|経由で使わせる', g='''
 . | . | . | . | x=bedrock:Amazon Bedrock／未承認のモデル!
 h=users:法務の担当／利用条件の確認 | o=orgs:AWS Organizations／SCP の許可リスト | l=lambda:AWS Lambda／社内のアプリ | p=privatelink:VPC エンドポイント／bedrock-runtime | b=bedrock:Amazon Bedrock／承認した 6 モデル
 k=client:社外の端末／漏えいした認証情報! | . | . | . | .
 [acct メンバーアカウント] l p b x [region] l p b x [vpc] l p
 h>o 1; o>l 2 dash; l>p 3; p>b 4; p>x x; k>b x''', steps=['法務の担当が利用条件を確認します。承認したモデルを、SCP の許可リストに追加します。', 'SCP は、メンバーアカウントのすべてのロールに適用されます。アカウントの管理者も変更できません。', 'アプリは、VPC エンドポイントを通って Bedrock を呼び出します。通信はインターネットに出ません。', '承認した 6 つのモデルだけを使えます。SCP が、未承認のモデルと社外からの呼び出しを拒否します。'], d='''し SCP は権限を与えません。許可できる範囲の上限を決めます。実際の許可は IAM ポリシーで行います。
し エンドポイントは用途ごとに分かれます。推論は bedrock-runtime、管理の操作は bedrock、ナレッジベースの検索は bedrock-agent-runtime です。
し エンドポイントポリシーの `aws:PrincipalOrgID` の条件で、自社の組織のロールだけに限定できます。
ほ ゲートウェイエンドポイントは、S3 と DynamoDB 専用です。Bedrock にはインターフェイスエンドポイントを使います。
試 「使えないようにする」→ SCP。「使った後に見つける」→ CloudTrail や Config です。
注 SCP は、管理アカウントには適用されません。管理アカウントでは、アプリを動かしません。'''),
 code=dict(title='|承認していないモデル|と社外からの呼び出しを、SCP で拒否する', sec='AWS Organizations ・ サービスコントロールポリシー', cap='モデルの呼び出しを、承認したモデルと社内の経路だけに限定する SCP', lang='json', src='''{
  "Version": "2012-10-17",
  "Statement": [
    { "Sid": "OnlyReviewedModels",
      "Effect": "Deny",
      "Action": "bedrock:InvokeModel*",
      "NotResource": [
        "arn:aws:bedrock:*::foundation-model/amazon.nova-2-lite-v1:0",
        "arn:aws:bedrock:*::foundation-model/amazon.titan-embed-text-v2:0",
        "arn:aws:bedrock:*::foundation-model/anthropic.claude-haiku-4-5*",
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
}''', marks=[(7, 'NotResource', '一覧にないモデルを拒否します。新しいモデルは、承認するまで使えません。'), (11, 'inference-profile', '推論プロファイルを許可しても、その先のモデルが一覧になければ拒否されます。'), (16, 'SourceVpce', '社内の VPC エンドポイントを通らない呼び出しを拒否します。漏えいした認証情報も使えません。')], d='''し 承認した 6 つのモデルのうち、3 つを示しています。`anthropic.*` のように広く書くと、未承認の新しいモデルも使えます。
し ナレッジベースのサービスロールは、社内の VPC エンドポイントを通りません。`ArnNotLikeIfExists` で、2 つ目の拒否から除外します。
し `aws:ViaAWSService` は、AWS のサービスが利用者の代わりに行う呼び出しを除外する条件です。
ほ VPC エンドポイントが多いときは、`aws:SourceVpc` で VPC の単位にまとめて指定できます。
注 bedrock-mantle のエンドポイントの推論は、`bedrock-mantle:CreateInference` という別のアクションです。使うなら、これも拒否の対象に加えます。
注 `bedrock-kb-*` の名前のロールを作れる人は、経路の制限を避けられます。このロールの作成も、SCP で制限します。
注 本番の組織に適用する前に、検証用の OU で動作を確認します。'''),
 table=dict(title='モデルの利用の|制限方法|を、適用される範囲で選ぶ', cols=['制限の方法', '適用される範囲', '例'], rows=[('SCP', '組織のメンバーアカウント', '承認していないモデルを拒否'), ('IAM ポリシー', 'ロールごと', 'アプリごとにモデルを限定'), ('VPC エンドポイントポリシー', 'エンドポイントを通る通信', '自社のロールだけを許可'), ('IAM の条件キー（ガードレール）', 'モデルの呼び出し', 'ガードレールの指定を必須化'), ('生成 AI ゲートウェイ', 'ゲートウェイを通る通信', '上限とコストの管理')], hi=0, d='''し ガードレールの必須化は、IAM ポリシーの `bedrock:GuardrailIdentifier` の条件で行います。
ほ Organizations の Amazon Bedrock ポリシーを使うと、組織の全アカウントの推論に、同じガードレールを自動で適用できます。
試 「200 のアカウント」「一元的に」→ 1 つずつ設定する方法ではなく、SCP を選びます。
注 制限は重ねて使えます。どれか 1 つで拒否されると、ほかで許可されていても使えません。
注 SCP で広く拒否すると、既存のアプリが停止することがあります。先に CloudTrail で利用の状況を調べます。'''),
 quiz=[('200 のアカウントを持つ会社が、法務の承認した 5 つのモデル以外を、どのアカウントでも使えなくしたい。アカウントの管理者にも変更させない。どうするか。', [('AWS Organizations の SCP で、一覧にないモデルへの bedrock:InvokeModel* を拒否する', 'すべてのメンバーアカウントに適用され、各アカウントの管理者も変更できません。'), ('各アカウントの IAM ロールに、アクセス許可の境界を設定する', 'アカウントの管理者が境界を変更できます。200 のアカウントに、個別に設定する手間もかかります。'), ('VPC エンドポイントのポリシーで、承認したモデルだけを許可する', 'そのエンドポイントを通らない呼び出しには、適用されません。'), ('CloudTrail の記録を監視し、承認していないモデルの利用を通知する', '使った後の通知になり、使用そのものは止められません。')], '組織全体で使えるモデルを制限するのは、SCP です。'), ('VPC のプライベートサブネットの Lambda 関数から、Bedrock のモデルを呼び出す。通信をインターネットに出さない規則がある。どうするか。', [('bedrock-runtime のインターフェイス VPC エンドポイントを作る', 'AWS PrivateLink で、インターネットを通らずにモデルを呼び出せます。'), ('NAT ゲートウェイを作り、セキュリティグループで宛先を制限する', 'VPC の外のパブリックエンドポイントに接続する構成で、規則に合いません。'), ('bedrock のインターフェイス VPC エンドポイントだけを作る', 'モデルの一覧などの管理用の API のエンドポイントで、推論には使えません。'), ('Bedrock 用のゲートウェイエンドポイントを作り、ルートテーブルに追加する', 'ゲートウェイエンドポイントを使えるのは、S3 と DynamoDB だけです。')], 'VPC の中から Bedrock の推論を使うには、bedrock-runtime のインターフェイスエンドポイントを作ります。')]),

dict(skill='2.3.4',
 t='|AWS Outposts|で、外に出せない図面を工場で処理する',
 wrong='すべてのデータを東京で処理する',
 right='データのある場所で処理する',
 need='国や工場の外に出せないデータでも、生成 AI を使えるようにしたい',
 cmp='''
 e=users:欧州の会員 | x-=ecs:相談のアプリ & y+=ecs:相談のアプリ | t-=bedrock:基盤モデル & f+=bedrock:基盤モデル
 p=server:図面のサーバー | o+=outposts:小型モデル | .
 [region 東京リージョン] x t
 [region フランクフルトリージョン] y f
 [dc 工場] p o
 - e>x bad EU の外へ; p>x bad 工場の外へ; x>t
 + e>y EU の中; y>f; p>o 工場の中''',
 prob='EU の中で処理する契約なのに、欧州の会員の相談を東京で処理していた。工場の図面も、外に出せない',
 key='「データを建物の外に出せない」「AWS と同じ API」→ AWS Outposts と小型モデル',
 kw=('5G の端末に、超低遅延で結果を返したい', 'AWS\xa0Wavelength', '通信会社の 5G ネットワークの中で、EC2 を動かす'),
 d='''場 使えるモデルは 6 つになり、社外からの呼び出しも拒否しました。評判を聞いた欧州の子会社と国内の工場も、同じアプリを使い始めます。
場 3 か月後、欧州の法務から連絡が来ました。会員 210 万人の相談が、契約に反して EU の外で処理されていました。工場は、図面を外に出せないと言います。
し 欧州の会員のデータは、フランクフルトリージョンに保存し、EU の中の推論プロファイルで処理します。
し 図面を工場の外に出せないので、工場に設置した AWS Outposts の EC2 で小型モデルを動かします。
ほ AWS Local Zones は大都市の近く、AWS Wavelength は通信会社の 5G ネットワークの中で処理します。
試 「オンプレミスのデータ」「データレジデンシー」→ Outposts、「5G のエッジ」→ Wavelength です。''',
 fig=dict(title='データは移動せず、|CodePipeline| でプロンプトを配布する', g='''
 a=users:日本の会員 | x=ecs:Amazon ECS／相談のアプリ | c=codepipeline:AWS CodePipeline／設定の配布 | y=ecs:Amazon ECS／相談のアプリ | e=users:欧州の会員
 . | b=bedrock:Amazon Bedrock／jp. の推論プロファイル | . | f=bedrock:Amazon Bedrock／eu. の推論プロファイル | .
 . | g=server:図面のサーバー | o=outposts:AWS Outposts／小型モデル | . | .
 [region 東京リージョン] x b c; [region フランクフルトリージョン] y f; [dc 工場] g o
 a>x 1; x>b; e>y 2; y>f; g>o 3; c>x 4 dash; c>y dash; c>o dash''', steps=['日本の会員の相談は、東京リージョンで処理します。jp. の推論プロファイルは、日本の中だけで推論します。', '欧州の会員の相談は、フランクフルトリージョンで処理します。eu. の推論プロファイルは、EU の中で推論します。', '工場では小型モデルを、Outposts の EC2 で動かします。図面は工場の外に出ません。', '3 か所に配布するのは、プロンプトと設定だけです。会員のデータと図面は配布しません。'], d='''し CodePipeline は、デプロイなどのアクションを別のリージョンでも実行できます。リージョンごとに、アーティファクト用の S3 バケットが必要です。
し 暗号化に使う KMS キーも、データと同じリージョンに作ります。
し 本部には、個人を特定できない集計値だけを送ります。
ほ global. の推論プロファイルはコストが下がりますが、処理するリージョンを限定できません。
試 「複数の法域の規制に従う」→ リージョンごとに配置し、地理的クロスリージョン推論を使います。
注 API も、その地域のリージョンに作ります。東京の API を通すと、相談の本文が EU の外に出ます。
注 ガードレールの Standard ティアの評価は、東京では APAC のリージョンに分散されます。国内だけのガードレールプロファイルはありません。'''),
 code=dict(title='会員が|登録した国|から、推論に使うリージョンを決める', sec='Python ・ Amazon Bedrock の Converse API', cap='会員が登録した国から、使ってよいリージョンと推論プロファイルを選ぶコード', lang='python', src='''PLACE = {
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
    return r''', marks=[(9, 'None', '処理する場所を決めていない国は拒否します。既定のリージョンでは処理しません。'), (17, 'scope', 'jp. や eu. を付けて、推論する地域を限定します。global. は使いません。'), (19, 'audit', '処理したリージョンだけを記録します。相談の本文はログに残しません。')], d='''し `PLACE` の表は、法務の担当が管理します。国を追加するときは、この表だけを変更します。
し モデルによっては、jp. や eu. の推論プロファイルがありません。モデルカードで確認します。
ほ Route 53 の位置情報ルーティングは、利用者の現在地で振り分けます。旅行中の会員には使えません。
注 `audit` に渡す `user["id"]` も個人データです。記録は、その地域のリージョンに保存します。'''),
 table=dict(title='|データレジデンシー|の要件から、処理する場所を選ぶ', cols=['要件', '処理する場所', '使う機能'], rows=[('国・地域の中', 'その地域のリージョン', '地理的クロスリージョン推論'), ('特定の都市の中', 'AWS Local Zones', 'EC2 の小型モデル'), ('自社の建物の中', 'AWS Outposts', 'EC2 の小型モデル'), ('5G の端末に超低遅延', 'AWS Wavelength', 'EC2 の軽量な推論'), ('要件なし', '任意のリージョン', 'グローバルクロスリージョン推論')], hi=2, d='''し Outposts のラックは、AWS が設置と保守を行う機器です。EC2・EBS・S3 などを、リージョンと同じ API で使えます。
ほ 端末の中で推論する方法もあります。通信が切れても動きますが、使えるモデルは小さくなります。
試 「クラウドとオンプレミスの間の安全な経路」→ AWS Direct Connect か Site-to-Site VPN です。
注 Outposts で使えるサービスの一覧に、Bedrock はありません。公開されている小型モデルを EC2 で動かします。'''),
 quiz=[('製造会社では、設計図を工場の外に出せない。設計図について回答するエージェントを、AWS と同じ API と管理の方法で作りたい。どうするか。', [('AWS Outposts の EC2 で、小型の言語モデルとベクトル検索を動かす', '設計図もモデルも工場の中にあり、AWS と同じ API で管理できます。'), ('工場に近い AWS Local Zones の EC2 で、小型の言語モデルを動かす', 'Local Zones は、AWS が都市に置く施設です。設計図が工場の外に出ます。'), ('設計図を KMS キーで暗号化し、東京リージョンの Bedrock で処理する', '暗号化しても、設計図が工場の外に出ることは変わりません。'), ('AWS Direct Connect で工場と東京リージョンを接続し、Bedrock を呼び出す', '専用線を使っても、設計図は工場の外で処理されます。')], '建物の外に出せないデータは、AWS Outposts で処理します。'), ('欧州と日本に会員がいる。どちらの個人データも、その地域の外で処理してはいけない。エージェントのプロンプトと機能は同じにしたい。どうするか。', [('両方の地域に同じ構成をデプロイし、データはそれぞれに保存して、その地域の推論プロファイルを使う', 'コードとプロンプトだけを共有し、個人データは移動しません。'), ('東京リージョンだけにデプロイし、jp. の推論プロファイルを使う', '欧州の会員のデータが、日本で処理されます。'), ('両方の地域にデプロイし、S3 のクロスリージョンレプリケーションで会員のデータも共有する', '個人データが、地域の外に複製されます。'), ('両方の地域にデプロイし、global. の推論プロファイルで混雑を避ける', '地域の外のリージョンで推論されることがあります。')], '構成とプロンプトは共有し、データは地域の中で処理します。')]),

dict(skill='2.3.5',
 t='|CodePipeline|で、プロンプトとモデルの変更も検査する',
 wrong='プロンプトをコンソールで変更する',
 right='同じパイプラインで検査して公開する',
 need='プロンプト・モデル・ツールの変更も、コードと同じように検査して公開したい',
 cmp='''
 d=users:開発者 | p=codepipeline:公開の手順 | c-=codebuild:コードの検査 & g+=codebuild:検査と評価 | l=lambda:本番のアプリ
 . | m-=bedrock:Amazon Bedrock Prompt Management／直接変更 | . | w+=cloudwatch:品質とコスト
 - d>p コード; p>c; c>l; d>m bad; m>l bad 検査なし
 + d>p すべて; p>g; g>l; l>w''',
 prob='プロンプトの検査がなく、アクセスキーがモデルに送られていた。1 日のコストも 5 倍になった',
 key='「生成 AI のコンポーネントを継続的にテスト・デプロイ」→ CodePipeline と CodeBuild',
 kw=('コードと依存ライブラリの脆弱性を、継続的に検査したい', 'Amazon\xa0Inspector', 'Lambda 関数・コンテナイメージ・EC2 の脆弱性を検出する'),
 d='''場 データは、決めた地域の外に出なくなりました。アプリは 15 に増え、毎日だれかがプロンプトを変更します。
場 ある日、プロンプトの例の中に、社内システムのアクセスキーが見つかりました。9 日間、モデルに送られていました。
し CodePipeline が、変更のたびに同じ順序で検査を実行します。1 つでも不合格なら公開しません。
し CodeBuild で、シークレットの検査、ツールの定義の検査、評価データによるテストを実行します。
ほ Bedrock Prompt Management のバージョンだけでは、コードとプロンプトの組み合わせを元に戻せません。
試 「セキュリティスキャン」「ロールバックのサポート」「自動テスト」→ 試験ガイドの CI/CD の言葉です。''',
 fig=dict(title='|7 つの検査|に合格した変更だけを、CodeDeploy で公開する', g='''
 d=git:Git リポジトリ／コードとプロンプト | p=codepipeline:AWS CodePipeline／変更ごとに開始 | s=codebuild:AWS CodeBuild／静的な検査 | e=codebuild:AWS CodeBuild／評価データで比較 | .
 h=users:承認者 | m=codepipeline:手動承認／大きな変更だけ | f=cfn:AWS CloudFormation／関数の更新 | c=codedeploy:AWS CodeDeploy／10% から公開 | l=lambda:AWS Lambda／本番のアプリ
 . | . | . | . | w=cloudwatch:CloudWatch アラーム／品質とコスト
 [region] *
 d>p 1; p>s 2; s>e 3; e>m; h>m; m>f 4; f>c; c>l; l>w; w>c 5 bad''', steps=['コード・プロンプト・ツールの定義を、同じリポジトリで管理します。変更すると、パイプラインが始まります。', '最初の CodeBuild は、単体テスト・シークレット・ツールの定義の 3 つの検査を行います。', '評価データ 200 件・攻撃の例 40 件で、品質・安全性・コスト・応答時間の 4 つを本番と比べます。', '承認の後、CloudFormation が Lambda を更新し、CodeDeploy が 10% のリクエストを新しいバージョンに送ります。', 'アラームが発生した場合は、CodeDeploy がコードとプロンプトを一緒に前のバージョンに戻します。'], d='''し プロンプト・モデル ID・推論パラメータを、コードと一緒に 1 つのバージョンにします。まとめて元に戻せます。
し CodePipeline は、CloudFormation のアクションで Lambda 関数のエイリアスを更新します。CodeDeploy が、リクエストを少しずつ新しいバージョンに移します。
し 手動承認は、既定では 7 日で期限が切れ、失敗になります。
ほ CodePipeline の Lambda デプロイアクションでも、10% からの段階的な公開ができます。CloudFormation は使いません。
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
      - detect-secrets-hook $(find prompts src -type f)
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
  eval: { files: [ out/eval.xml ] }''', marks=[(10, 'prompts', 'プロンプトも、コードと同じようにシークレットを検査します。'), (17, 'baseline', '現在の本番のバージョンと、同じ評価データで比べます。'), (18, 'max-cost-ratio', '品質が上がっても、本番の 1.2 倍のコストを超えたら不合格にします。')], d='''し `detect-secrets-hook` は、オープンソースのツール detect-secrets のコマンドです。`checks` の 2 つは自作の検査です。
し `--max-p95-ms 6000` は、100 件のうち 95 件の応答が 6 秒以内に終わることを、合格の条件にします。
し `reports` に出力した結果は、CodeBuild のテストレポートで、前回の結果と比べられます。
ほ Amazon Bedrock Evaluations を使うと、評価を実行する環境を作らずに、モデルや RAG の品質を評価できます。
注 モデルの回答は毎回少し変わります。同じ質問を 3 回実行し、平均の点数で判定します。'''),
 table=dict(title='公開の前の|検査|を、見つかる問題と時間で比較する', cols=['検査', '見つかる問題', 'かかる時間'], rows=[('シークレットの検査', 'プロンプトに書いたアクセスキー', '数秒'), ('ツールの定義の検査', 'ツールを呼び出せなくなる変更', '数秒'), ('評価データによる品質の検査', '前のバージョンからの低下', '数分'), ('攻撃の例による安全性の検査', 'プロンプトインジェクション', '数分'), ('コストと応答時間の検査', '長くなったプロンプト', '評価と同時')], hi=2, d='''し 数秒で終わる検査から実行します。明らかな誤りのために、評価の料金を払わずに済みます。
し 合格の条件は「品質 90% 以上」「コスト 1.2 倍以内」のように、数値で決めます。
ほ 本番での A/B テストは、公開した後に、利用者の反応で比べる方法です。
試 「公開の前に、品質の低下を見つける」→ パイプラインの中の自動評価です。
注 攻撃の例には、新しく見つかった方法を追加し続けます。古い例だけでは、新しい攻撃を検出できません。'''),
 quiz=[('RAG のアプリで、コード・プロンプト・ナレッジベースの設定を変更する。品質の低下と安全の問題を公開の前に見つけ、問題があれば元に戻したい。どうするか。', [('すべてを Git で管理し、CodePipeline で検査・評価・段階的な公開・ロールバックを行う', 'どの変更も同じ検査を通り、まとめて前のバージョンに戻せます。'), ('コードは CodePipeline で検査し、プロンプトは Prompt Management のコンソールで公開する', 'プロンプトの変更が検査を通らず、公開の前に問題を見つけられません。'), ('本番で新旧のバージョンの A/B テストを行い、利用者の評価で判定する', '公開した後の比較なので、利用者が先に問題を見つけることになります。'), ('CloudWatch で品質とコストを監視し、問題があれば手作業で修正する', '公開した後に分かる方法です。元に戻すまでの時間も長くなります。')], 'コード・プロンプト・設定を、同じパイプラインで検査します。'), ('新しいプロンプトで、評価の点数は 90 から 91 に上がった。しかし、コストは 3 倍、応答時間は 2 倍になり、公開した後に分かった。パイプラインに何が必要だったか。', [('コストと応答時間にも合格の条件を決め、超えたら公開を停止する検査', '品質だけを確認すると、コストや応答時間の悪化を見落とします。'), ('評価データを 200 件から 500 件に増やし、品質を詳しく調べる検査', '品質の判定は正確になりますが、コストと応答時間の悪化は止められません。'), ('Amazon Inspector で、コードと依存ライブラリの脆弱性を調べる検査', '脆弱性の検査では、コストと応答時間を測りません。'), ('CodeDeploy で、10% のリクエストから段階的に公開する手順', '影響する利用者は減りますが、合格の条件がないと、そのまま全体に公開されます。')], '合格の条件には、品質・コスト・応答時間の 3 つを入れます。')]),

dict(skill='2.3.5 2.3.3',
 t='|生成 AI ゲートウェイ|で、全アプリの上限とコストを管理する',
 wrong='アプリがモデルを直接呼び出す',
 right='全社のゲートウェイを通して呼び出す',
 need='40 のアプリの上限・コスト・ログ・ガードレールを、1 か所で管理したい',
 cmp='''
 a=lambda:棚割りのアプリ | g+=apigw:ゲートウェイ | r+=lambda:上限を確認 | b=bedrock:基盤モデル
 c=lambda:ほかの 39 のアプリ | . | . | .
 - a>b bad 無限ループで、クォータを使い切る; c>b x
 + a>g; c>g; g>r; r>b''',
 prob='1 つのアプリの無限ループが、共通のクォータを使い切り、ほかの 39 のアプリも 3 時間停止した',
 key='「全社のモデルの利用と上限・コスト・ログを一元管理」→ 生成 AI ゲートウェイ',
 kw=('アプリごとに、1 日のリクエスト数の上限を設定したい', 'API Gateway の使用量プラン', 'API キーごとに回数を数える。トークン数や金額は数えない'),
 d='''場 パイプラインができ、アプリは 40 に増えました。金曜の午後、棚割りのアプリが無限ループに入りました。
場 モデルのクォータは、アカウントで共通です。40 のアプリが 3 時間止まり、原因のアプリを見つけるのに 1 時間かかりました。
し ゲートウェイは、アプリの認証・上限・モデルの選択・ガードレール・ログを、1 か所で受け持ちます。
し アプリは「small」「large」などの別名でモデルを指定します。モデルの入れ替えは、ゲートウェイの変更だけで済みます。
ほ 推論プロファイルのタグは、コストの集計に使えます。使いすぎを止めることはできません。
試 「一元化された抽象化レイヤー」「オブザーバビリティと制御」→ 生成 AI ゲートウェイです。''',
 fig=dict(title='|API Gateway と Lambda|で、認証・上限・ログを一元管理する', g='''
 a=lambda:AWS Lambda／店舗のアプリ | . | d=dynamodb:Amazon DynamoDB／アプリごとの上限 | .
 . | g=apigw:Amazon API Gateway／アプリの認証 | r=lambda:AWS Lambda／上限とモデルの選択 | b=bedrock:Amazon Bedrock／小型と大型のモデル
 k=ecs:Amazon ECS／本部のアプリ | . | w=cloudwatch:CloudWatch アラーム／使用額が 80% | n=sns:Amazon SNS／担当に通知
 [region] *
 a>g 1; k>g; g>r; r>d 2 both; r>b 3; r>w 4; w>n 5''', steps=['すべてのアプリは、ゲートウェイを通して Bedrock を呼び出します。アプリの名前は、認証の結果から取得します。', 'アプリごとに、1 日の金額と 1 分のトークン数の上限を確認します。超えたアプリだけに 429 を返します。', '「small」などの別名からモデルを決め、ガードレールを付けて呼び出します。', 'リクエスト数・トークン数・コストを、アプリごとに CloudWatch のメトリクスに記録します。', '使用額が上限の 80% に達すると、アラームが SNS でアプリの担当に通知します。'], d='''し 棚割りのアプリが無限ループに入っても、そのアプリだけが 429 エラーになります。ほかの 39 のアプリは動き続けます。
し 新しいアプリは、名前と上限を登録するだけで使えます。ログとガードレールは自動で付きます。
ほ 共通のライブラリを各アプリに配る方法もあります。バージョンが分かれ、使わないアプリも出てきます。
試 「チームごとの上限」「共通のガードレール」「モデルの入れ替え」がそろえば、ゲートウェイです。
注 ゲートウェイが停止すると、全アプリが影響を受けます。ECS などで作るときは、複数の AZ で動かします。'''),
 code=dict(title='アプリごとの 1 日の|金額の上限|を、DynamoDB で管理する', sec='Python ・ AWS Lambda と Amazon DynamoDB', cap='1 日の金額を確認し、別名からモデルを選ぶ、ゲートウェイの Lambda 関数', lang='python', src='''ALIAS = {"small": SMALL_ID, "large": LARGE_ID}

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
し `requestMetadata` に渡したアプリの名前は、モデル呼び出しのログに記録されます。後からアプリごとに検索できます。
ほ API Gateway の使用量プランは、リクエスト数の上限です。厳密には守られないことがあり、トークン数や金額は数えません。
注 モデルを直接呼び出すアプリには、上限が適用されません。SCP で、ゲートウェイのロール以外からの `InvokeModel*` を拒否できます。
注 Lambda の時刻は UTC です。`date.today()` の日付は、日本時間の午前 9 時に変わります。日本の 1 日で区切るなら、タイムゾーンを指定します。'''),
 table=dict(title='全社のモデル利用を|管理する方法|を、必要な機能で選ぶ', cols=['方法', '利点', '注意'], rows=[('API Gateway と Lambda', '規則を自由に実装できる', '自社で開発・運用する'), ('オープンソース（LiteLLM など）', '多くのモデルを同じ形式で呼び出せる', '更新と脆弱性の管理'), ('Amazon Bedrock Gateway', '上限とモデルの別名を設定できる', '2026 年 12 月時点でプレビュー'), ('推論プロファイルとタグ', 'コストを簡単に集計できる', '利用を停止できない'), ('アプリから直接呼び出す', '遅延が少ない', '全体の利用を把握できない')], hi=0, d='''し LiteLLM は、多くの提供元のモデルを同じ API の形式で呼び出す、オープンソースのゲートウェイです。ECS などで動かします。
し Bedrock Gateway は、呼び出し元のロールやチームのタグごとに、1 日の金額や 1 時間の回数の上限を設定できます。
ほ AgentCore Gateway は、主に、エージェントが使うツールを 1 つのエンドポイントで公開する機能です。
試 「運用の負担を減らす」という条件があれば、マネージドサービスの組み合わせを優先します。
注 プレビューの機能は、本番で使う前に、一般提供が始まっているかを確認します。'''),
 quiz=[('30 のチームが Bedrock を使う。チームごとの上限、コストの可視化、共通のガードレールが必要で、モデルの入れ替えはアプリを変更せずに行いたい。どうするか。', [('全社の生成 AI ゲートウェイを作り、認証・上限・ガードレール・ログを集約する', 'すべてのリクエストが 1 か所を通るので、設定の変更が 1 回で済みます。'), ('チームごとの推論プロファイルに、コスト配分タグを付ける', 'コストは集計できますが、上限を超えたチームを停止できません。'), ('アカウントをチームごとに分け、予算の超過を AWS Budgets で通知する', 'コストは分かれますが、ガードレールとモデルの設定は 30 か所に分かれます。'), ('共通のライブラリを作り、30 のチームのアプリに組み込む', 'バージョンが分かれ、モデルの入れ替えのたびに全チームのデプロイが必要です。')], '多くのチームの利用を一元管理するのは、生成 AI ゲートウェイです。'), ('全社のゲートウェイを通さず、Bedrock を直接呼び出すチームが残っている。ガードレールも上限も適用されない。どうするか。', [('SCP で、ゲートウェイのロール以外からの bedrock:InvokeModel* を拒否する', 'ゲートウェイを通る方法だけが残り、すべてのチームに上限とガードレールが適用されます。'), ('API Gateway の使用量プランで、チームごとのリクエスト数の上限を下げる', '使用量プランは、ゲートウェイを通る呼び出しだけに適用されます。'), ('Bedrock の VPC エンドポイントを、すべてのアカウントに作る', '通信の経路が変わるだけで、直接の呼び出しは続きます。'), ('モデル呼び出しのログ記録を有効にし、直接呼び出したチームに連絡する', '後から分かりますが、直接の呼び出しは止まりません。')], 'ゲートウェイの利用は、SCP で直接の呼び出しを拒否して徹底します。')])]
SERVICES = [('eventbridge', 'Amazon EventBridge', '既存システムのイベントの受け取りと配信'),
 ('apigw', 'Amazon API Gateway', 'API の公開と、全社のゲートウェイ'),
 ('idc', 'AWS IAM Identity Center', '会社の ID でのサインインと、部門の属性'),
 ('privatelink', 'AWS PrivateLink', 'Bedrock へのプライベートな接続'),
 ('orgs', 'AWS Organizations', 'SCP による、使えるモデルの制限'),
 ('outposts', 'AWS Outposts', '自社の建物の中での推論'),
 ('codepipeline', 'AWS CodePipeline', 'プロンプトとモデルの検査と公開'),
 ('bedrock', 'Amazon Bedrock Gateway', '上限とモデルの別名の管理（プレビュー）')]
SOURCES = ['https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html|EventBridge：イベントパターン',
 'https://aws.amazon.com/about-aws/whats-new/2026/09/eventbridge-relaunches-custom-event-buses/|EventBridge：新しいカスタムイベントバス（2026 年 9 月）',
 'https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html|Lambda：SQS のイベントソースマッピング',
 'https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html|Lambda：関数 URL',
 'https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html|API Gateway：使用量プランと API キー',
 'https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.html|IAM Identity Center：属性ベースのアクセスコントロール',
 'https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html|Organizations：サービスコントロールポリシー（SCP）',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.html|Bedrock：インターフェイス VPC エンドポイント',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/geographic-cross-region-inference.html|Bedrock：地理的クロスリージョン推論',
 'https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html|AWS Outposts とは',
 'https://docs.aws.amazon.com/codepipeline/latest/userguide/approvals.html|CodePipeline：手動承認アクション',
 'https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html|CodeBuild：buildspec の構文',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/gateway.html|Bedrock Gateway（プレビュー）',
 'https://aws.amazon.com/jp/blogs/news/amazon-bedrock-now-supports-japan-cross-region-inference/|Bedrock：日本国内のクロスリージョン推論（AWS ブログ）']
