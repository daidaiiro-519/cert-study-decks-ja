# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その4（タスク 2.4：モデルの API の統合）の原稿。"""
META = dict(gl_per=10,
 id='aip-2d',
 task='2.4',
 title='基盤モデルの API の統合',
 part_title='分野2 その4',
 task_ja='基盤モデルの API の統合を実装する',
 hero=('基盤モデルの', 'API の統合'),
 hero_sub='Amazon Bedrock・Amazon API Gateway・Amazon SQS・AWS Lambda・Amazon ElastiCache・AWS X-Ray・AWS Step Functions',
 intro='全社のゲートウェイができ、40 のアプリが使うようになりました。次は、モデルの API を呼び出す方法です。応答の遅さ・混雑の広がり・コストの課題を、7 つのケースで解決します。',
 how_title='モデルの API の統合は、|受付 → 応答 → 耐障害性|の順に設計する',
 how=[('1. 受付', 'blue', 'apigw:API Gateway|形式を検証 -> sqs:Amazon SQS|長い処理を保存', ['形式の誤ったリクエストは、モデルの前で拒否します。', '長い処理は、受付番号だけを先に返します。', '処理は、キューから順番に実行します。']), ('2. 応答', 'purple', 'bedrock:ConverseStream|生成した文字 -> client:画面|順に表示', ['生成した文字から、順に表示します。', '接続が切れても、続きから受け取れます。', '利用者が停止したら、モデルの生成も止めます。']), ('3. 耐障害性', 'green', 'sdk:AWS SDK|再試行 -> xray:AWS X-Ray|時間の記録', ['混雑のエラーだけを、間隔を広げて再試行します。', '遅い処理を、トレースで特定します。', '質問の種類に合わせて、モデルを選びます。'])],
 goal='最初の文字が 0.9 秒で表示され、混雑でも止まらない構成',
 back='7 つの間違いを直した構成',
 closing=('生成した文字から順に返し、', '再試行は 1 か所で行う'),
 rules=[('回答は、生成した文字から順に表示する', '完了までの時間が同じでも、最初の文字が早ければ待てる'), ('再試行するのは、混雑のエラーだけにする', 'SDK の 1 か所で、間隔を広げ、回数の上限を決めて行う'), ('遅い原因は、トレースで確認してから直す', '検索が遅いときは、モデルを変更しても速くならない')],
 next='次は「分野2 その5・アプリケーションの統合と開発ツール」（タスク 2.5）',
 terms={'同期の呼び出し': '結果が返るまで、接続したまま待つ呼び出し方', '非同期': '受付だけを先に返し、結果を後で受け取る呼び出し方', 'ストリーミング': '生成した部分から、順に返す方法', 'SSE': 'サーバーから画面に、イベントを順に送る Web の標準（Server-Sent Events）', 'WebSocket': '画面とサーバーが、1 つの接続で互いに送り合う通信の方法', '指数バックオフ': '再試行のたびに、待ち時間を 2 倍ほどに広げる方法', 'ジッター': '再試行の待ち時間を、ばらつかせること', 'スロットリング': '上限を超えたリクエストを、一時的に拒否すること', 'フォールバック': 'モデルが使えないときに、別のモデルや方法に切り替えること', 'トレース': '1 つのリクエストが通ったサービスと、かかった時間の記録'},
 d_how='''章 タスク 2.4 で問われるのは、同期・非同期の呼び出し、リアルタイムの応答、耐障害性、モデルのルーティングの 4 つです。
章 共通する考え方は「利用者を待たせない」「失敗を広げない」「質問に合うモデルを選ぶ」です。
読 左の列から順に検討します。右の列は、利用が増えて混雑が起きるようになってから効果が出る仕組みです。''',
 d_task='''章 リクエストを検証し、同期と非同期の呼び出しを使い分けます。
章 応答ストリーミングと WebSocket で、待っている利用者にすぐ反応を返します。
章 再試行・トレース・ルーティングで、混雑と遅延とコストを抑えます。
読 ケース 1・2 が受付、ケース 3・4 が応答、ケース 5・6 が耐障害性、ケース 7 がモデルのルーティングです。''',
 goal_g='''
 . | x=xray:AWS X-Ray／処理ごとの時間#6 | r=elasticache:Amazon ElastiCache／番号を付けた文字#4 | . | .
 u=client:アプリの画面 | a=apigw:Amazon API Gateway／検証とストリーミング#1,3 | l=lambda:AWS Lambda／SDK の再試行#5 | s=sfn:AWS Step Functions／質問の分類#7 | b=bedrock:Amazon Bedrock／小型と大型のモデル
 . | q=sqs:Amazon SQS／要約のキュー#2 | w=lambda:AWS Lambda／章ごとの要約 | . | .
 [region] * -u
 u>a both; a>l; l>s; s>b; a>q; q>w; w>b; l>r; a>x dash''',
 d_goal='''章 利用者が待つ回答と、後で受け取る要約を、API Gateway の後ろで 2 つに分けます。
章 再試行は Lambda 関数の SDK だけで行い、ほかの層では行いません。
読 中央の段がチャットの回答、下の段が長い文書の要約です。
読 上の段は、処理の時間を調べるトレースと、続きから再開するための保存です。''')
CASES = [
dict(skill='2.4.1',
 t='|API Gateway|のリクエスト検証で、不正な入力を拒否する',
 wrong='すべてのリクエストをモデルに送る',
 right='モデルの前で形式と長さを検証する',
 need='形式の誤ったリクエストと長すぎるリクエストを、モデルを呼び出す前に拒否したい',
 cmp='''
 u=client:アプリの画面 | a=apigw:全社のゲートウェイ | l=lambda:回答の作成 | b=bedrock:基盤モデル
 . | e+=ci-doc:400 と誤りの理由 | . | .
 - u>a; a>l; l>b bad 16% 失敗
 + u>a; a>l; l>b; a>e x 拒否''',
 prob='入力を確認せずにモデルまで送っていたため、リクエストの 16% が空の質問や長すぎる文で失敗し、画面には理由も表示されなかった',
 key='「モデルを呼び出す前に、リクエストの形式を検証する」→ API Gateway のリクエスト検証（JSON スキーマのモデル）',
 kw=('Python・Java・Node.js のアプリから、同じ形式でモデルを呼び出したい', '各言語の AWS SDK の Converse API', '形式は API Gateway、内容の安全は Bedrock Guardrails で検証する'),
 d='''場 全社のゲートウェイのログを調べると、およそ 6 件に 1 件のリクエストが失敗していました。
場 質問の欄が空のリクエストや、30 万文字の会議の記録を貼り付けたリクエストです。画面には「エラーが起きました」とだけ表示されます。
し API Gateway に、JSON スキーマで必須の項目・型・長さを定義します。合わないリクエストには 400 を返します。
し 拒否したリクエストでは、Lambda 関数もモデルも実行しません。
ほ Lambda 関数だけで検証する方法もあります。不正なリクエストでも、関数の実行料金がかかります。
試 「コードを変更せずに検証」「Lambda の実行を減らす」→ API Gateway のリクエスト検証です。''',
 fig=dict(title='モデルの前で、|形式・長さ・内容|を順に検証する', g='''
 u=client:アプリの画面／質問を送信 | a=apigw:Amazon API Gateway／形式の検証 | l=lambda:AWS Lambda／トークン数と権限 | g=bedrock:Amazon Bedrock Guardrails／内容の検査 | b=bedrock:Amazon Bedrock／基盤モデル
 . | w=cloudwatch:Amazon CloudWatch／拒否した件数 | . | . | .
 [region] * -u
 u>a 1 both; a>l 2; l>g 3; g>b 4; a>w 5''', steps=['質問の欄が空なら、API Gateway が 400 と誤りの理由を返します。Lambda 関数は実行しません。', '形式の正しいリクエストだけを Lambda 関数に渡し、トークン数と利用者の権限を確認します。', 'Bedrock Guardrails で、有害な内容や個人情報を検査します。', '3 つの検証に合格したリクエストだけを、モデルに送ります。', '拒否した件数を、理由ごとに記録します。急に増えたら、画面の不具合を疑います。'], d='''し Bedrock の CountTokens API を使うと、モデルを呼び出す前に、入力のトークン数を数えられます。料金はかかりません。
し 画面でも同じ規則で確認すると、利用者は送信の前に誤りに気づきます。画面の確認は省略できるので、API の側でも必ず検証します。
ほ AWS WAF は、攻撃の文字列や大量のリクエストを防ぐサービスです。質問の項目や長さは、リクエスト検証で確認します。
試 「形式の検証」→ API Gateway、「内容の安全」→ Bedrock Guardrails、と役割を分けて答えます。
注 誤りの理由には、社内のサーバー名やエラーの詳細を含めません。'''),
 code=dict(title='|質問の長さと用途|を、API Gateway で検証する', sec='Amazon API Gateway ・ OpenAPI の定義', cap='必須の項目・長さ・用途を検証する、OpenAPI の定義', lang='yaml', src='''x-amazon-apigateway-request-validators:
  body: { validateRequestBody: true,
          validateRequestParameters: true }
x-amazon-apigateway-gateway-responses:
  BAD_REQUEST_BODY:
    statusCode: 400
    responseTemplates:
      application/json: |
        {"message": "リクエストの形式が正しくありません",
         "why": "$context.error.validationErrorString"}
paths:
  /ask:
    post:
      x-amazon-apigateway-request-validator: body
      requestBody: { required: true, content: {
        application/json: { schema: {
          type: object, additionalProperties: false,
          required: [ question, use ],
          properties: {
          question: { type: string, minLength: 1, maxLength: 9000 },
          use: { type: string, enum: [ rule, order ] } } } } } }''', marks=[(2, 'validateRequestBody', '本文の検証を有効にします。スキーマを書いただけでは、検証されません。'), (10, 'validationError', 'どの項目が誤っているかを返します。利用者が自分で直せます。'), (20, 'maxLength', '9,000 文字を超える質問を、モデルに送る前に拒否します。')], d='''し `request-validators` で検証の種類を定義し、メソッドの `request-validator` で使う種類を指定します。
し `additionalProperties: false` は、スキーマにない項目を拒否する設定です。
ほ リクエスト検証は、REST API の機能です。HTTP API では使えません。
注 `maxLength` は文字数です。トークン数の確認は、Lambda 関数で行います。'''),
 table=dict(title='|検証する内容|ごとに、場所とエラーコードを決める', cols=['検証する内容', '検証する場所', '拒否するときの応答'], rows=[('必須の項目・型・長さ', 'API Gateway のリクエスト検証', '400 と理由'), ('利用者の認証と権限', 'API Gateway のオーソライザー', '401・403'), ('リクエスト数の上限', 'API Gateway の使用量プラン', '429'), ('トークン数', 'Lambda 関数', '413 と文字数の目安'), ('有害な内容・個人情報', 'Bedrock Guardrails', '定義した文')], hi=0, d='''し オーソライザーには、Amazon Cognito のユーザープールか、Lambda 関数を使えます。
し 使用量プランは、API キーごとに、1 秒あたりのリクエスト数と、1 日・1 週・1 か月の合計を制限します。
試 エラーコードの意味も問われます。400 は入力の誤り、401 は未認証、403 は権限の不足、429 は上限の超過です。
注 使用量プランの上限は、厳密には守られないことがあります。コストの管理には、AWS Budgets や自作の金額の上限を使います。'''),
 quiz=[('API Gateway の先の Lambda 関数が、Bedrock を呼び出している。必須の項目がないリクエストが多く、Lambda 関数のコストとエラーが増えている。関数のコードを変更せずに減らすには、どうするか。', [('API Gateway に JSON スキーマのモデルを定義し、リクエスト検証を有効にする', '形式の誤ったリクエストには、Lambda 関数を実行せずに 400 を返します。'), ('Lambda 関数のメモリを増やす', '不正なリクエストの件数は変わりません。'), ('Bedrock の呼び出しの再試行を増やす', '形式の誤りは、何度送っても失敗します。'), ('モデルの temperature を下げる', '生成のばらつきの設定で、入力の検証とは関係がありません。')], '形式の検証は API Gateway で行い、不正なリクエストでは Lambda 関数を実行しません。'), ('API Gateway に JSON スキーマのモデルを登録した。しかし、必須の項目がないリクエストが、そのまま Lambda 関数に届く。原因はどれか。', [('メソッドで、リクエストのバリデーターを有効にしていない', 'スキーマは、バリデーターを有効にしたメソッドだけで使われます。'), ('Lambda 関数のタイムアウトが短い', 'リクエストが届くかどうかには影響しません。'), ('基盤モデルの提供元を変更した', '検証は、モデルを呼び出す前に行います。'), ('JSON スキーマは、Lambda 関数の中でしか使えない', 'API Gateway でも、JSON スキーマで検証できます。')], 'スキーマの登録に加えて、メソッドでバリデーターを有効にします。')]),

dict(skill='2.4.1 2.4.3',
 t='|Amazon SQS|で、時間のかかる要約を非同期で処理する',
 wrong='長い要約の完了を画面で待つ',
 right='受付番号を返し、完了を通知する',
 need='数分かかる要約を、タイムアウトせずに確実に完了させたい',
 cmp='''
 u=users:法務の担当 | a=apigw:要約の API | q+=sqs:要約のキュー | l=lambda:要約の作成
 . | . | . | b=bedrock:基盤モデル
 - u>a 5 回送信; a>l bad 29 秒で切断; l>b
 + u>a both 受付番号; a>q; q>l; l>b''',
 prob='120 ページの要約の完了を画面で待つ作りにしたため、29 秒でタイムアウトし、担当が送り直した同じ処理が 5 つ動いていた',
 key='「長い処理をタイムアウトさせない」「混雑も受け止める」→ API Gateway・Amazon SQS・Lambda の非同期処理',
 kw=('異なる言語のアプリから、非同期の処理を依頼したい', '各言語の AWS SDK と Amazon SQS', '可視性タイムアウトは、処理にかかる時間より長く設定する'),
 d='''場 不正なリクエストは、16% から 0.3% に減りました。次に、法務の担当が 120 ページの契約書の要約を依頼します。
場 画面は 29 秒でタイムアウトになり、担当は 5 回送信してあきらめました。裏側では、5 つの要約が最後まで生成されていました。
し API は、リクエストを SQS のキューに入れ、202 と受付番号をすぐに返します。
し 別の Lambda 関数がキューから読み取り、要約を保存して、完了を通知します。
ほ 数秒で終わる処理は、同期の API で足ります。受付番号の管理も要りません。
試 「29 秒のタイムアウト」「結果は後でよい」→ SQS による非同期処理です。''',
 fig=dict(title='|受付番号|をすぐに返し、要約が完了したら通知する', g='''
 u=users:法務の担当／契約書の要約 | a=apigw:Amazon API Gateway／202 と受付番号 | p=lambda:AWS Lambda／受付 | d=dynamodb:Amazon DynamoDB／処理中の受付番号
 . | n=sns:Amazon SNS／完了の通知 | q=sqs:Amazon SQS／要約のキュー | x=sqs:Amazon SQS／デッドレターキュー
 . | r=s3:Amazon S3／要約の結果 | w=lambda:AWS Lambda／章ごとの要約 | b=bedrock:Amazon Bedrock／基盤モデル
 [region] * -u
 u>a 1 both; a>p; p>d 2; p>q 3; q>x bad; q>w 4; w>b; w>r 5; r>n; n>u''', steps=['担当が要約を依頼すると、1 秒で 202 と受付番号を返します。画面は閉じてもかまいません。', '同じ文書の要約が処理中なら、同じ受付番号を返します。5 回送信しても、処理は 1 回です。', 'リクエストは SQS のキューに入ります。3 回失敗したら、デッドレターキューに移します。', 'Lambda 関数が、モデルの上限を超えない速さで読み取り、章ごとに要約します。', '結果を S3 に保存すると、SNS が担当に完了を通知します。'], d='''し 受付番号は、利用者・文書・依頼の種類から計算したハッシュ値です。同じ依頼なら、同じ番号になります。
し SQS の可視性タイムアウトは、Lambda 関数のタイムアウトの 6 倍以上が推奨です。
ほ Step Functions は、途中に人の承認が入る処理や、多くの手順に分かれる処理に向きます。
試 「処理中のメッセージが、もう一度処理される」→ 可視性タイムアウトが、処理の時間より短い状態です。
注 1 回の Lambda 関数で終わらない長さの文書は、章ごとに分けて、並列に処理します。'''),
 code=dict(title='受付番号を計算し、|SQS のキュー|に入れる', sec='Python ・ Lambda・DynamoDB・SQS', cap='同じ依頼を 1 つにまとめ、202 と受付番号を返す Lambda 関数', lang='python', src='''def accept(event, context):
    user = event["requestContext"]["authorizer"]["sub"]
    body = json.loads(event["body"])
    job = hashlib.sha256(json.dumps(
        [user, body["doc_etag"], body["kind"]]
        ).encode()).hexdigest()[:24]
    try:
        jobs.put_item(
            Item={"job": job, "user": user, "state": "waiting",
                  "ttl": int(time.time()) + 7 * 86400},
            ConditionExpression="attribute_not_exists(job)")
        sqs.send_message(QueueUrl=QUEUE, MessageBody=json.dumps(
            {"job": job, "doc": body["doc"],
             "kind": body["kind"]}))
    except ddb.exceptions.ConditionalCheckFailedException:
        pass                             # 処理中の依頼がある
    return {"statusCode": 202,
            "headers": {"Location": f"/jobs/{job}"},
            "body": json.dumps({"job": job})}''', marks=[(5, 'doc_etag', '利用者・文書・依頼の種類が同じなら、同じ受付番号になります。'), (11, 'not_exists', '受付番号がすでにあれば、キューには入れません。料金も 1 回分です。'), (18, 'Location', '画面は、この URL で処理の状態を確認します。')], d='''し `attribute_not_exists` は、同じ番号の項目がない場合だけ書き込む条件です。同時に 2 回送信されても、成功するのは 1 回です。
し `ttl` は、7 日後に受付番号を自動で削除する設定です。
ほ SQS の FIFO キューも重複を除外しますが、対象は 5 分以内の再送だけです。
注 受付番号を書いた後に `send_message` が失敗すると、番号だけが残ります。「waiting」のままの番号を定期的に確認し、キューに入れ直します。'''),
 table=dict(title='モデルの呼び出し方を、|処理にかかる時間|で選ぶ', cols=['処理にかかる時間', '呼び出し方', '結果の受け取り方'], rows=[('数秒', '同期（Converse）', 'その場で受け取る'), ('数分以内、利用者が待つ', 'ストリーミング（ConverseStream）', '生成した文字から表示'), ('数分、待たなくてよい', '非同期（SQS と Lambda）', '受付番号と通知'), ('数時間、大量のデータ', 'バッチ推論', 'S3 に保存'), ('途中に人の承認が入る', 'Step Functions', '手順ごとに記録')], hi=2, d='''し バッチ推論は、S3 に置いた多数のリクエストをまとめて処理します。料金は、オンデマンドの半額です。
ほ ストリーミングを使っても、完了までの時間は短くなりません。最初の文字が早く表示されます。
試 「同期」「ストリーミング」「非同期」「バッチ」の 4 つは、待てる時間とデータの量で選びます。
注 API Gateway の統合のタイムアウトは、既定で 29 秒です。リージョンとプライベートの REST API では、上限の引き上げを申請できます。'''),
 quiz=[('Web アプリから、5 分かかる文書の分析を依頼する。API Gateway と Lambda の同期の呼び出しは、タイムアウトする。利用者は、後で結果を受け取れればよい。どうするか。', [('リクエストを SQS に入れて受付番号を返し、別の Lambda 関数が処理して、結果を保存・通知する', 'API の応答と処理を分けるので、処理に 5 分かかってもタイムアウトしません。'), ('画面から、29 秒ごとに同じリクエストを送り直す', '同じ処理がいくつも動き、コストが増えます。'), ('モデルの最大トークン数を減らす', '分析の結果が、途中で切れます。'), ('Lambda 関数のメモリを最大にする', 'モデルが生成する時間は変わりません。')], '時間のかかる処理は、受付と処理を SQS で分けます。'), ('Amazon ECS のタスクが、SQS のキューから依頼を読み取り、文書を要約する。処理は 4 分、キューの可視性タイムアウトは 30 秒である。同じ要約が何度も作られる。どう直すか。', [('可視性タイムアウトを、処理の時間より長くする', '処理中のメッセージが、別のタスクにもう一度渡されることを防ぎます。'), ('可視性タイムアウトを 0 秒にする', '処理中のメッセージが、すぐに別のタスクに渡されます。'), ('ECS のタスクの数を増やす', '同じメッセージを処理するタスクが、さらに増えます。'), ('キューをもう 1 つ作る', '可視性タイムアウトが短いままなので、同じことが起きます。')], '可視性タイムアウトは、処理にかかる時間より長く設定します。')]),

dict(skill='2.4.2',
 t='|応答ストリーミング|で、生成した文字から順に表示する',
 wrong='全文の生成が終わってから表示する',
 right='生成した文字から順に表示する',
 need='長い回答でも、待っている利用者にすぐ反応を返したい',
 cmp='''
 u=client:アプリの画面 | a=apigw:回答の API | l=lambda:回答の作成 | b=bedrock:基盤モデル
 - b>l 全文; l>a 全文; a>u bad 31 秒後
 + b>l 順に; l>a 順に; a>u 0.9 秒後''',
 prob='全文の生成が終わってから表示していたため、画面は 31 秒間変化せず、利用者の 41% が待たずに画面を閉じていた',
 key='「長い回答で、利用者にすぐ反応を返す」→ ConverseStream と、API Gateway・Lambda の応答ストリーミング',
 kw=('回答の全文をまとめて、後続のプログラムで使いたい', 'ストリーミングは不要。Converse を使う', '途中の 1 か所でも応答をためると、順に表示されない'),
 d='''場 長い要約は、後から通知で届くようになりました。一方、店舗の担当が使うチャットの回答は、平均 31 秒かかります。
場 モデルは 1 秒で生成を始めていますが、画面には全文ができるまで何も表示されません。
し ConverseStream は、生成した文字を小さな単位で順に返します。Lambda と API Gateway も、受け取った分をすぐに送ります。
し 完了までの時間は変わりませんが、最初の文字が 0.9 秒で表示されます。画面を閉じる利用者は 7% に減りました。
ほ 後続のプログラムが JSON を使う場合は、全文がそろう Converse が向きます。
試 「体感の待ち時間を短くする」「リアルタイムの表示」→ ストリーミングです。''',
 fig=dict(title='モデルから画面まで、|応答をためずに|順に送る', g='''
 u=client:アプリの画面／順に表示 | a=apigw:Amazon API Gateway／転送モード STREAM | l=lambda:AWS Lambda／応答ストリーミング | b=bedrock:Amazon Bedrock／ConverseStream
 . | . | w=cloudwatch:Amazon CloudWatch／最初の文字までの時間 | g=bedrock:Amazon Bedrock Guardrails／生成中の検査
 [region] * -u
 b>g 1 both; b>l 2; l>a 3; a>u 4; l>w 5''', steps=['ガードレールは、生成した文字を少しためて検査します。問題がなければ、順に返します。', 'モデルは、全文の完成を待たずに、生成した文字を順に返します。', 'Lambda の応答ストリーミングと、API Gateway の転送モード STREAM で、受け取った文字をすぐに送ります。', '画面は、届いた文字を順に追加します。最初の文字は 0.9 秒で表示されます。', '最初の文字までの時間を記録し、2 秒を超えたらアラームで知らせます。'], d='''し API Gateway の REST API で転送モードを `STREAM` にすると、29 秒を超える応答も送れます。1 回の応答は最長 15 分です。
し ガードレールの非同期モードは、検査の前に文字を返します。速くなりますが、不適切な文字が一瞬表示されることがあります。
ほ Lambda の関数 URL でもストリーミングできます。使用量プランと API キーの機能はありません。
試 「ConverseStream を使うのに、画面には最後にまとめて表示される」→ 応答を途中でためているサービスを探します。
注 ストリーミングの開始後は、ステータスコードを変更できません。途中の失敗は、イベントとして画面に送ります。'''),
 code=dict(title='生成した文字を、|SSE の形式|で画面に送る', sec='Node.js ・ Lambda の応答ストリーミング', cap='ConverseStream の応答を、Lambda の応答ストリーミングで送るコード（Node.js）', lang='javascript', src='''export const handler = awslambda.streamifyResponse(
  async (event, stream) => {
    const out = awslambda.HttpResponseStream.from(stream, {
      statusCode: 200,
      headers: { "content-type": "text/event-stream",
                 "cache-control": "no-store" } });
    const send = (type, data) =>
      out.write(`event: ${type}\\ndata: ${JSON.stringify(data)}\\n\\n`);
    try {
      const r = await bedrock.send(new ConverseStreamCommand(
        toRequest(JSON.parse(event.body))));
      for await (const ev of r.stream) {
        const text = ev.contentBlockDelta?.delta?.text;
        if (text) send("text", { text });
        if (ev.messageStop)
          send("stop", { why: ev.messageStop.stopReason });
        if (ev.metadata) send("usage", ev.metadata.usage);
      }
    } catch (e) { send("error", { message: "途中で停止しました" }); }
    finally { out.end(); }
  });''', marks=[(5, 'event-stream', 'SSE の形式です。画面は、届いた順に文字を追加します。'), (15, 'messageStop', '終了の理由も送ります。最大トークン数で途切れたことが分かります。'), (19, 'error', '開始した後は、ステータスコードを変更できません。失敗は、イベントとして送ります。')], d='''し SSE（Server-Sent Events）は、サーバーから画面に、1 つの HTTP 接続でイベントを順に送る方法です。
し `metadata` のイベントには、入力と出力のトークン数が入ります。アプリごとのコストの記録に使います。
ほ `streamifyResponse` は、Node.js のランタイムの機能です。Python では、カスタムランタイム（今の名前は bring your own language）か Lambda Web Adapter を使います。
注 利用者が画面を閉じたら、モデルのストリームも閉じます。閉じないと、生成が続き、料金がかかります。'''),
 table=dict(title='生成した文字を送る方法を、|画面の使い方|で選ぶ', cols=['方法', '向く場面', '注意'], rows=[('REST API の応答ストリーミング', '既存の API の認証と上限を使う', '5 分間送信がないと切断'), ('Lambda の関数 URL', '小さなアプリ', '使用量プランがない'), ('WebSocket API', '画面から停止や割り込みを送る', '接続の管理が必要'), ('AWS AppSync Events', '多くの画面に同じ内容を配信', 'チャンネルの設計が必要'), ('Converse（まとめて返す）', '後続のプログラムで使う', '利用者が待つ画面には不向き')], hi=0, d='''し AWS AppSync Events は、チャンネルを購読している多くの画面に、同じイベントを配信します。
ほ SSE は、サーバーから画面への一方向です。文字を順に表示するだけなら、SSE で足ります。
試 試験ガイドの例は「Bedrock のストリーミング API」「WebSocket か SSE」「API Gateway のチャンク転送」の 3 つです。
注 5 分の制限は、リージョンとプライベートのエンドポイントの値です。エッジ最適化エンドポイントでは 30 秒です。'''),
 quiz=[('チャットの回答に 25 秒かかる。モデルは 1 秒で生成を始めているのに、画面には最後にまとめて表示される。Lambda 関数は ConverseStream を使っている。何が足りないか。', [('Lambda の応答ストリーミングと、API Gateway の転送モード STREAM を設定する', '途中で応答をためると、最後にまとめて表示されます。すべてのサービスで順に送る必要があります。'), ('Lambda 関数のタイムアウトを延ばす', '最初の文字が表示される時間は変わりません。'), ('モデルの最大トークン数を 2 倍にする', '回答が長くなり、さらに時間がかかります。'), ('Bedrock のバッチ推論を使う', '会話の途中の回答には使えません。')], 'ストリーミングは、モデルから画面まで、すべての経路で有効にします。'), ('モデルの出力を JSON で受け取り、プログラムが合計を計算して、データベースに保存する。画面で待っている利用者はいない。どの呼び出し方がよいか。', [('Converse で、全文を受け取ってから処理する', '全体がそろわないと JSON を読めないので、順に受け取る利点がありません。'), ('ConverseStream で、1 文字ずつデータベースに保存する', '途中の JSON は、プログラムで読めません。'), ('WebSocket API を使う', '画面がないので、双方向の接続は不要です。'), ('画面を作り、生成中の文字を表示する', '見る利用者がいません。')], 'ストリーミングは、利用者が画面で待つときに使います。')]),

dict(skill='2.4.2 2.4.3',
 t='|WebSocket API と ElastiCache|で、続きから再開する',
 wrong='切断のたびに最初から生成し直す',
 right='保存した文字の続きから送る',
 need='接続が切れても続きから受け取れて、途中で停止もできる会話にしたい',
 cmp='''
 u=mobile:店舗の担当 | w+=apigw:WebSocket API | g=ecs:回答の生成
 . | r+=elasticache:番号を付けた文字 | b=bedrock:基盤モデル
 - u>g bad 切断のたびに最初から; g>b 再び生成
 + b>g 1 回だけ; g>r; r>w; w>u 続きから''',
 prob='接続が切れるたびに最初から生成し直したため、倉庫を移動する担当の利用では、生成の 18% が重複していた',
 key='「画面とサーバーが互いに送り合う」「途中で停止する」→ API Gateway の WebSocket API',
 kw=('音声で会話し、相手の話の途中で割り込みたい', '音声対音声のモデルと、双方向ストリーミングの API', '文字を画面に送るだけなら、SSE で足りる'),
 d='''場 最初の文字は 0.9 秒で表示されるようになりました。よく使うのは、スマートフォンを持って売り場と倉庫を移動する担当です。
場 倉庫で接続が切れると、回答は最初から生成し直され、文も変わりました。停止のボタンを押しても、生成は最後まで続きました。
し 生成の処理と、画面の接続を分けます。生成した文字に番号を付け、ElastiCache に保存します。
し 再接続した画面には、最後に受け取った番号の次から送ります。重複した生成は 0.4% に減りました。
ほ SSE は、画面への一方向です。停止や割り込みも同じ接続で送るなら、WebSocket を使います。
試 「双方向」「割り込み」→ WebSocket API です。音声の会話なら、双方向ストリーミングの API です。''',
 fig=dict(title='生成と接続を分け、|番号の続き|から送り直す', g='''
 u=mobile:店舗の担当／スマートフォン | w=apigw:Amazon API Gateway／WebSocket API | s=ecs:Amazon ECS／接続の管理
 . | . | r=elasticache:Amazon ElastiCache／番号を付けた文字
 . | b=bedrock:Amazon Bedrock／ConverseStream | g=ecs:Amazon ECS／回答の生成
 [region] * -u
 b>g 1; g>r 2; r>s 3; s>w; w>u 4 both; s>g 5''', steps=['生成のタスクが、モデルから文字を順に受け取ります。画面の接続が切れても、生成は続きます。', '受け取った文字に番号を付け、ElastiCache に 10 分間保存します。', '接続を管理するタスクが、保存した文字を番号の順に読み取ります。', '再接続した画面は、最後に受け取った番号を送ります。その次の文字から届きます。', '停止のボタンを押すと、生成のタスクがモデルのストリームを閉じます。'], d='''し WebSocket API は、接続ごとに ID を発行します。ID を DynamoDB に保存し、送り先の画面を特定します。
し WebSocket API の接続は最長 2 時間です。10 分間やり取りがないと切断されるので、再接続の処理が必ず必要です。
ほ 全文を S3 に保存するだけでは、生成の途中から再開できません。
試 「接続が切れても続ける」→ 生成の処理と、画面の接続を分けて設計します。
注 画面の表示を止めるだけでは、モデルの料金は止まりません。モデルのストリームを閉じます。'''),
 code=dict(title='保存した文字を、|受け取った番号の次|から送る', sec='Python ・ Amazon ElastiCache（Valkey）のストリーム', cap='ElastiCache（Valkey）のストリームに保存し、続きから読み取るコード', lang='python', src='''def produce(job, request):               # 生成のタスク
    key = f"out:{job}"
    r = brt.converse_stream(**request)
    try:
        for ev in r["stream"]:
            if kv.exists(f"stop:{job}"):
                kv.xadd(key, {"t": "stopped"}); break
            d = ev.get("contentBlockDelta", {}).get("delta", {})
            if d.get("text"):
                kv.xadd(key, {"t": "text", "v": d["text"]})
            if "messageStop" in ev:
                kv.xadd(key, {"t": "done"})
    finally:
        r["stream"].close()              # モデルのストリームを閉じる
        kv.expire(key, 600)

def resume(job, last="0"):               # 再接続した画面
    while True:
        for _, rows in kv.xread({f"out:{job}": last}, block=5000):
            for last, f in rows:
                yield last, f            # 番号も一緒に送る''', marks=[(6, 'stop', '停止のボタンが押されたかを、文字を受け取るたびに確認します。'), (14, 'close', 'モデルのストリームを閉じます。閉じないと、生成が続くことがあります。'), (19, 'last', '画面が最後に受け取った番号です。その次の文字から読み取ります。')], d='''し `xadd` は、ストリームに文字を追加し、番号を発行します。`xread` は、指定した番号より後の文字を読み取ります。
し `expire` で、600 秒後に自動で削除します。
ほ Kinesis Data Streams も、番号の順に読み直せます。大量のログの分析に向き、会話ごとの短い保存には ElastiCache が向きます。
注 会話の本文を保存するので、ElastiCache の転送時と保存時の暗号化を有効にします。'''),
 table=dict(title='画面との接続の方法を、|やり取りの形|で選ぶ', cols=['やり取りの形', '接続の方法', '例'], rows=[('画面に順に送る', 'SSE（応答ストリーミング）', 'チャットの回答'), ('双方向に送り合う', 'WebSocket API', '停止・共同編集'), ('音声で会話する', '双方向ストリーミングの API', '電話の音声エージェント'), ('切断しても続ける', 'ElastiCache に番号つきで保存', '移動中のスマートフォン'), ('後で受け取る', 'SQS と通知', '長い文書の要約')], hi=1, d='''し 双方向ストリーミングの API（InvokeModelWithBidirectionalStream）は、音声を送りながら、同時に音声の回答を受け取ります。Amazon Nova Sonic などが対応します。
ほ AWS AppSync のサブスクリプションも、WebSocket で変更を画面に送ります。GraphQL の API を使うアプリに向きます。
試 「話の途中で割り込む」→ 双方向ストリーミングです。録音が終わってから処理する方法では、割り込めません。
注 接続の方法を決める前に、利用者の回線と、待てる時間を確認します。'''),
 quiz=[('音声で会話するエージェントを作る。利用者が話している間も聞き取り、エージェントの回答の途中で割り込めるようにしたい。どうするか。', [('音声対音声のモデルを、双方向ストリーミングの API で使う', '音声の入力と出力を同時に扱えるので、割り込みにすぐ反応できます。'), ('録音が終わってから、Converse を 1 回呼び出す', '話し終わるまで反応できず、割り込めません。'), ('Bedrock のバッチ推論で処理する', '会話の途中の回答には使えません。'), ('回答の全文を生成してから、音声で再生する', '待ち時間が長く、途中で割り込めません。')], '音声の会話と割り込みには、InvokeModelWithBidirectionalStream を使います。'), ('利用者が停止のボタンを押すと、画面の文字は止まる。しかし、モデルの料金は、最後まで生成した分がかかっている。どう直すか。', [('停止を生成の処理に伝え、モデルのストリームを閉じる', '画面の表示だけでなく、モデルの生成を止める必要があります。'), ('画面に表示した文字を消す', 'モデルの生成は続いています。'), ('モデルの最大トークン数を 2 倍にする', '生成が長くなり、料金が増えます。'), ('失敗したときの再試行を増やす', '停止しても、生成が続くことは変わりません。')], '停止のボタンでは、画面の表示と一緒に、モデルのストリームも閉じます。')]),

dict(skill='2.4.3',
 t='|指数バックオフとジッター|で、混雑を広げずに再試行する',
 wrong='すべての層ですぐに再試行する',
 right='SDK だけで間隔を広げて再試行する',
 need='混雑したときに、再試行で混雑を広げず、重要なリクエストを処理したい',
 cmp='''
 u=client:アプリの画面 | a=apigw:ゲートウェイ | l=lambda:回答の作成 | b=bedrock:混雑したモデル
 - u>a bad 3 回; a>l bad 3 回; l>b bad 最大 81 回
 + u>a 1 回; a>l 1 回; l>b 最大 3 回''',
 prob='画面・ゲートウェイ・Lambda・SDK がそれぞれ 3 回ずつ再試行したため、1 回のリクエストが最大 81 回になり、混雑が 47 分続いた',
 key='「ThrottlingException に対応する」→ AWS SDK の再試行で、指数バックオフとジッターを使う',
 kw=('アプリごとに、リクエスト数を制限したい', 'API Gateway の使用量プランとスロットリング', '429 と 503 は再試行する。400 と 403 は再試行しない'),
 d='''場 続きから受け取れるようになり、利用がさらに増えました。年末の月曜の 9 時、モデルが 1 分間だけ混雑しました。
場 画面・ゲートウェイ・Lambda・SDK の 4 つの層が、3 回ずつ再試行します。3 を 4 回掛けて、最大 81 回です。混雑は 9 時 47 分まで続きました。
し 指数バックオフは、再試行のたびに待ち時間を 2 倍にします。ジッターは、待ち時間をばらつかせ、同時の再試行を防ぎます。
し 再試行は、モデルを呼び出す SDK の 1 か所だけで行います。回復までの時間は 2 分になりました。
ほ 上限の引き上げは、いつも足りないときの対応です。短い混雑には、再試行の設定で対応します。
試 「ThrottlingException が断続的に出る」→ 指数バックオフとジッターです。''',
 fig=dict(title='|混雑のエラー|だけを再試行し、続くなら別のモデルを使う', g='''
 u=client:アプリの画面／混雑の案内 | a=apigw:Amazon API Gateway／アプリごとの上限 | l=lambda:AWS Lambda／SDK の再試行 | b=bedrock:Amazon Bedrock／標準のモデル
 . | w=cloudwatch:Amazon CloudWatch／429 の件数 | q=sqs:Amazon SQS／急がない処理 | x=bedrock:Amazon Bedrock／代わりのモデル
 [region] * -u
 u>a 1; a>l; l>b 2; l>x 3; l>q 4; a>w 5''', steps=['アプリごとの上限で、1 つのアプリが全体の上限を使い切ることを防ぎます。', 'SDK は、429 と 503 のエラーだけを、間隔を広げながら再試行します。最初の 1 回を含めて 3 回までです。', '3 回とも失敗したら、代わりのモデルを 1 回だけ呼び出します（フォールバック）。', '急がない処理は、キューに入れて、混雑が収まってから実行します。', '429 の件数を監視します。毎日発生するなら、上限の引き上げを申請します。'], d='''し サーキットブレーカーは、失敗が続くときに呼び出しを一定の時間止め、回復してから再開する方法です。
し 400 と 403 のエラーは、入力や権限の誤りです。再試行せずに、すぐに画面へ返します。
ほ クロスリージョン推論は、混雑したときに、別のリージョンで処理します。モデルの指定を推論プロファイルに変えるだけで使えます。
試 「グレースフルデグラデーション」→ 代わりのモデルや簡単な回答で、機能を減らしてもサービスを続けることです。
注 タイムアウトは、画面・ゲートウェイ・Lambda・SDK の順に短くします。外側が先に切れると、結果を使わない生成に料金がかかります。'''),
 code=dict(title='再試行の|回数と時間の上限|を、SDK に設定する', sec='Python ・ AWS SDK（boto3）の設定', cap='SDK だけで再試行し、混雑が続くときは代わりのモデルを使うコード（boto3）', lang='python', src='''from botocore.config import Config
from botocore.exceptions import ClientError, ReadTimeoutError

brt = boto3.client("bedrock-runtime", config=Config(
    connect_timeout=2, read_timeout=15,
    retries={"mode": "standard", "total_max_attempts": 3}))
BUSY = {"ThrottlingException", "ServiceUnavailableException",
        "ModelNotReadyException", "InternalServerException"}

def ask(req, context):
    if context.get_remaining_time_in_millis() < 20_000:
        raise Busy("残り時間が足りません")
    try:
        return brt.converse(**req)
    except ReadTimeoutError:
        return ask_other_model(req)
    except ClientError as e:
        code = e.response["Error"]["Code"]
        if code in BUSY:
            return ask_other_model(req)   # 1 回だけ
        raise                              # 400・403 はそのまま''', marks=[(6, '3', '最初の 1 回を含めて 3 回です。待ち時間とばらつきは、SDK が計算します。'), (11, 'remaining', '残り時間を確認します。途中でタイムアウトする処理を、始めません。'), (21, 'raise', '入力や権限の誤りは、再試行せずにすぐ返します。')], d='''し boto3 の `standard` モードは、指数バックオフとジッターを自動で使います。
し `read_timeout` は、応答を待つ秒数です。モデルの生成より短いと、完了の前に切断し、料金だけがかかります。
ほ `adaptive` モードは、429 の発生に合わせて、クライアントの側で送信の速さも調整します。
注 画面・ゲートウェイ・Lambda の側の再試行は、無効にします。再試行の回数は、層の数だけ掛け算で増えます。'''),
 table=dict(title='|エラーの種類|ごとに、再試行するかを決める', cols=['エラー', '原因', '対応'], rows=[('429 ThrottlingException', 'アカウントの上限を超えた', '間隔を広げて再試行・上限の引き上げ'), ('503 ServiceUnavailable', 'モデルが混雑している', '間隔を広げて再試行・別のモデル'), ('400 ValidationException', '入力の形式が誤っている', '再試行しない。入力を直す'), ('403 AccessDenied', '権限がない', '再試行しない。IAM を直す'), ('読み取りのタイムアウト', '生成に時間がかかっている', 'ストリーミング・最大トークン数の削減')], hi=0, d='''し `maxTokens` は、リクエストの開始時に、1 分あたりのトークン数（TPM）の上限から差し引かれます。必要な長さまで下げると、429 が減ります。
ほ 429 は自分のアカウントの上限、503 はサービスの側の混雑です。503 では、上限を引き上げても解決しません。
試 「上限の 3 割しか使っていないのに 429 が出る」→ `maxTokens` が大きすぎることを疑います。
注 書き込みを伴うツールの呼び出しを再試行すると、二重に登録することがあります。処理を冪等にします。'''),
 quiz=[('Lambda 関数から Bedrock を呼び出すと、混雑する時間に ThrottlingException が出る。コードは、失敗するとすぐに 10 回繰り返している。どう直すか。', [('AWS SDK の再試行で、指数バックオフとジッターを使い、回数の上限を決める', '待ち時間を広げてばらつかせるので、混雑を広げません。'), ('繰り返しの回数を、100 回に増やす', 'リクエストが増え、混雑がひどくなります。'), ('エラーを無視して、空の回答を返す', '利用者に回答が届きません。'), ('すべてのリクエストを、ちょうど 1 秒待たせてから再試行する', 'すべてのリクエストが、同時に戻ってきます。')], 'ThrottlingException には、指数バックオフとジッターで対応します。'), ('Bedrock の利用量は上限の 3 割なのに、429 が出る。回答は平均 200 トークンだが、maxTokens は 32,000 に設定している。最初に直すのはどれか。', [('maxTokens を、必要な長さ（例：600）まで下げる', '上限の計算では、リクエストの開始時に maxTokens の分も差し引かれます。'), ('上限の引き上げだけを申請する', '使わないトークンを差し引く状態が残ります。'), ('より大きなモデルに変更する', '上限の計算の方法は変わりません。'), ('同じリクエストを 2 回ずつ送る', '使うトークン数が 2 倍になります。')], 'maxTokens は、実際に必要な長さに合わせて設定します。')]),

dict(skill='2.4.3 2.5.6',
 t='|AWS X-Ray|のトレースで、応答が遅い原因を特定する',
 wrong='サービスごとのログを見比べる',
 right='1 つのトレースで処理の時間を比べる',
 need='応答が遅いときに、どの処理で時間がかかったかを、リクエストごとに知りたい',
 cmp='''
 a=apigw:ゲートウェイ | l=lambda:回答の作成 | o=opensearch:社内規則の検索
 . | c-=logs:7 つの別々のログ & x+=xray:1 つのトレース | b=bedrock:回答の生成
 - a>l; l>o; l>b bad 原因と誤解; l>c
 + a>l; l>o 8.3 秒; l>b 2.0 秒; l>x''',
 prob='7 つのログを時刻で見比べ、原因を 3 日間調べてモデルを変更したが、本当に遅かったのは 8.3 秒かかる検索だった',
 key='「サービスをまたいで、リクエストの経路と遅延を可視化する」→ AWS X-Ray（OpenTelemetry で計測）',
 kw=('モデルの入力と出力の内容を、後で確認したい', 'Bedrock のモデル呼び出しのログ記録', 'トレース ID を、最後のサービスまで引き継ぐ'),
 d='''場 混雑は 2 分で収まるようになりました。火曜に「今日は回答が遅い」という連絡が続きます。
場 担当はモデルが遅いと考え、速いモデルに変更しましたが、変わりません。3 日後、前日のインデックスの変更で、検索に 8.3 秒かかっていたと分かりました。
し トレースは、1 つのリクエストが通ったサービスと、かかった時間の記録です。同じトレース ID で、すべての処理をつなぎます。
し 検索と生成を別のスパンとして記録すると、どちらが遅いかが 1 つの画面で分かります。原因の特定は 6 分で終わります。
ほ CloudWatch Logs は、遅い処理が分かった後で、その処理の詳しい内容を調べるときに使います。
試 「分散トレーシング」「サービスの境界をまたぐ可視化」→ AWS X-Ray です。''',
 fig=dict(title='|1 つのトレース ID|で、すべての処理の時間をつなぐ', g='''
 a=apigw:Amazon API Gateway／0.1 秒 | l=lambda:AWS Lambda／準備と後処理 0.8 秒 | o=opensearch:Amazon OpenSearch Service／検索 8.3 秒!
 m=cloudwatch:Amazon CloudWatch／p95 とアラーム | x=xray:AWS X-Ray／トレース | b=bedrock:Amazon Bedrock／生成 2.0 秒
 n=sns:Amazon SNS／担当に通知 | g=logs:CloudWatch Logs／同じ ID のログ | .
 [region] *
 a>l 1; l>o 2; l>b; l>x 3 dash; x>m 4; m>n; x>g 5''', steps=['API Gateway が付けたトレース ID を、最後のサービスまで引き継ぎます。', '検索と生成を、別のスパンとして記録します。この日は、検索に 8.3 秒かかっていました。', 'モデル名とプロンプトのバージョンを属性として記録し、後から絞り込めるようにします。', '処理ごとの p95 を CloudWatch で監視し、検索が 2 秒を超えたら担当に通知します。', 'トレース ID で、同じリクエストのログを開きます。時刻を見比べる必要はありません。'], d='''し p95 は、95% のリクエストが収まる時間です。平均では見えない、一部の遅いリクエストが分かります。
し OpenTelemetry は、トレースを記録する標準の仕様です。AWS Distro for OpenTelemetry（ADOT）で計測し、X-Ray に送ります。
ほ X-Ray SDK とデーモンは、2026 年 2 月 25 日にメンテナンスモードになりました。新しい計測には、OpenTelemetry を使います。
試 「検索 0.3 秒、最初の文字まで 6.5 秒」のように、トレースの数値から原因を選ぶ問題が出ます。
注 質問の本文は、属性に入れません。トレースを見る担当の全員に、個人情報が見えてしまいます。'''),
 code=dict(title='|検索と生成|を、別のスパンとして記録する', sec='Python ・ OpenTelemetry（AWS Distro）', cap='最初の文字までの時間とトークン数も記録する、OpenTelemetry のコード', lang='python', src='''from opentelemetry import trace
tracer = trace.get_tracer("rules-answer")

def answer(q, app):
    with tracer.start_as_current_span("search") as s:
        docs = search(q)
        s.set_attribute("docs.count", len(docs))

    with tracer.start_as_current_span("generate") as s:
        s.set_attribute("gen_ai.request.model", MODEL)
        s.set_attribute("app.name", app)
        s.set_attribute("prompt.version", PROMPT_VER)
        t0, first = time.monotonic(), None
        for ev in brt.converse_stream(**req(q, docs))["stream"]:
            if first is None and "contentBlockDelta" in ev:
                first = time.monotonic() - t0
                s.set_attribute("ttft_ms", int(first * 1000))
            if "metadata" in ev:
                s.set_attribute("gen_ai.usage.output_tokens",
                    ev["metadata"]["usage"]["outputTokens"])
            yield ev''', marks=[(5, 'search', '検索を、生成と別のスパンにします。どちらが遅いかが分かります。'), (12, 'version', 'プロンプトのバージョンを記録します。変更した日からの変化が分かります。'), (17, 'ttft', '最初の文字までの時間です。利用者が感じる速さに、最も近い指標です。')], d='''し スパンは、トレースの中の 1 つの処理です。名前・開始と終了の時刻・属性を持ちます。
し `gen_ai.` で始まる名前は、OpenTelemetry が決めた、生成 AI の共通の属性名です。
ほ Bedrock の CloudWatch メトリクスにも `TimeToFirstToken` があります。全体の傾向はメトリクス、リクエストごとの内訳はトレースで確認します。
注 すべてのリクエストを記録すると、料金が増えます。サンプリングルールで、記録する割合を決めます。'''),
 table=dict(title='応答が遅い原因を、|トレースの数値|で見分ける', cols=['遅い処理', '確認する数値', '対策'], rows=[('検索', '検索のスパンの時間', 'インデックス・件数・フィルターの見直し'), ('最初の文字まで', '入力のトークン数', 'プロンプトキャッシュ・短いプロンプト'), ('生成の完了まで', '出力のトークン数', '最大トークン数・小型モデル'), ('ツールの呼び出し', 'ツールのスパンの数', 'ツールの統合・プロンプトの見直し'), ('キューでの待ち時間', 'キューの長さと 429 の件数', '上限の引き上げ・優先順位')], hi=0, d='''し TTFT（Time To First Token）は、リクエストから最初のトークンが返るまでの時間です。
ほ 完了までの時間は、出力のトークン数でほぼ決まります。最初の文字までの時間は、入力のトークン数に影響されます。
試 「毎回同じ長い手引きを入力に含める」「最初の文字が遅い」→ プロンプトキャッシュです。
注 平均だけを見ると、一部の利用者の遅さを見落とします。p95 と p99 も確認します。'''),
 quiz=[('RAG のアプリの応答が、時々とても遅い。API Gateway・Lambda・OpenSearch・Bedrock のどこに時間がかかっているかを、リクエストごとに確認したい。どうするか。', [('AWS X-Ray でトレースし、検索と生成を別のスパンとして記録する', '1 つのリクエストの、処理ごとの時間が分かります。'), ('Bedrock のモデルを、速いものに変更する', 'どの処理が遅いかを、まだ確認していません。'), ('CloudTrail で、API の操作の記録を確認する', 'だれが操作したかの記録で、処理の時間の内訳は分かりません。'), ('Lambda 関数のメモリを最大にする', '原因が分からないまま、コストが増えます。')], 'サービスをまたぐ遅延の原因は、X-Ray のトレースで特定します。'), ('トレースでは、検索 0.3 秒、最初の文字まで 6.5 秒、その後の生成 1.2 秒だった。入力は 90,000 トークンで、毎回ほぼ同じ手引きが入っている。どう直すか。', [('同じ手引きの部分にプロンプトキャッシュを使い、不要な部分を減らす', '最初の文字までの時間は、入力の処理の量に大きく影響されます。'), ('出力の最大トークン数を減らす', '最初の文字が出た後の生成は、すでに 1.2 秒です。'), ('検索のインデックスを作り直す', '検索は 0.3 秒で終わっています。'), ('Lambda 関数の同時実行数を増やす', '1 件のリクエストの処理時間は変わりません。')], '毎回同じ長い入力には、プロンプトキャッシュを使います。')]),

dict(skill='2.4.4',
 t='|Step Functions|で、質問の種類に合うモデルに振り分ける',
 wrong='すべての質問を大型モデルに送る',
 right='質問の種類でモデルを選ぶ',
 need='質問の種類・難しさ・混雑の状況に合わせて、使うモデルを自動で選びたい',
 cmp='''
 u=client:アプリの画面 | s+=sfn:質問の分類 | l=bedrock:大型モデル
 . | m+=bedrock:小型モデル | .
 - u>l bad 1 件 8.1 円
 + u>s 平均 2.0 円; s>m; s>l''',
 prob='「営業時間は？」から契約の相談まで同じ大型モデルに送ったため、73% を占める簡単な質問にも、1 件 8.1 円かかっていた',
 key='「リクエストの内容に応じて、専門のモデルに動的に振り分ける」→ Step Functions で分類してから分岐する',
 kw=('応答時間やエラーの指標を見て、送り先のモデルを変えたい', 'CloudWatch のメトリクスを使うルーティング', '固定の規則で決まる振り分けは、アプリの設定で行う'),
 d='''場 遅い処理は、トレースですぐに分かるようになりました。トレースを見ると、「営業時間は？」という質問に、大型モデルが 19 秒かけて回答していました。
場 1 週間の質問を分類すると、73% は簡単な質問でした。契約の相談も、同じ大型モデルの順番を待っています。
し Step Functions のワークフローで、小型モデルが質問の種類を判定し、Choice ステートで送り先を選びます。
し 難しい質問だけを大型モデルに送ります。1 件の平均コストは、8.1 円から 2.0 円に下がりました。
ほ Bedrock のインテリジェントプロンプトルーティングは、同じモデルファミリーの 2 つのモデルから、自動で選ぶ機能です。
試 「コンテンツに基づく動的なルーティング」→ Step Functions、「静的なルーティング」→ アプリの設定です。''',
 fig=dict(title='質問の種類を判定し、|3 つの送り先|に振り分ける', g='''
 . | c=appconfig:AWS AppConfig／振り分けの規則 | w=cloudwatch:Amazon CloudWatch／応答時間とエラー | f=dynamodb:Amazon DynamoDB／よくある質問の回答
 u=client:アプリの画面／質問 | s=sfn:AWS Step Functions／分類と分岐 | . | m=bedrock:Amazon Bedrock／小型モデル
 . | j=bedrock:Amazon Bedrock／種類の判定 | . | l=bedrock:Amazon Bedrock／大型モデル
 [region] * -u
 u>s; c>s 1; s>j 2; s>f 3; s>m 4; s>l; w>c 5''', steps=['用途や長さで決まる質問は、AWS AppConfig に保存した規則だけで振り分けます。', '残りの質問は、小型モデルが種類を判定します。', 'よくある質問には、DynamoDB に保存した回答を返します。モデルは呼び出しません。', '簡単な質問は小型モデル、難しい質問は大型モデルに送ります。判定に迷ったら、大型モデルに送ります。', '応答時間やエラーが増えたら、アラームで規則を変更し、別のモデルに送ります。'], d='''し 種類を判定するモデルには、種類の名前と、確信があるかどうかだけを返させます。出力が短いので、速く安く判定できます。
し 毎週 200 件の質問を人が確認し、振り分けの間違いが多い種類から、規則とプロンプトを直します。
ほ 用途や利用者で決まる振り分けに、モデルの判定は要りません。規則のほうが速く、結果も一定です。
試 「メトリクスに基づくルーティング」→ CloudWatch の応答時間やエラー率で、送り先を変えます。
注 簡単な質問を大型モデルに送ってもコストが増えるだけですが、難しい質問を小型モデルに送ると、誤った回答が増えます。'''),
 code=dict(title='|質問の種類|で、送り先のモデルを選ぶ', sec='AWS Step Functions ・ Express ワークフロー', cap='判定の結果で分岐する、Step Functions のワークフロー定義', lang='json', src='''"Judge": {
  "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Parameters": { "FunctionName": "judge-kind",
                  "Payload.$": "$" },
  "ResultSelector": { "kind.$": "$.Payload.kind",
                      "sure.$": "$.Payload.sure" },
  "ResultPath": "$.judge",
  "Catch": [ { "ErrorEquals": [ "States.ALL" ],
               "ResultPath": null, "Next": "Large" } ],
  "Next": "Route" },
"Route": {
  "Type": "Choice",
  "Choices": [
    { "Variable": "$.judge.sure",
      "BooleanEquals": false, "Next": "Large" },
    { "Variable": "$.judge.kind",
      "StringEquals": "faq", "Next": "Faq" },
    { "Variable": "$.judge.kind",
      "StringEquals": "easy", "Next": "Small" } ],
  "Default": "Large" }''', marks=[(10, 'Large', '判定に失敗しても停止しません。大型モデルが回答します。'), (15, 'sure', '判定に確信がない質問は、大型モデルに送ります。'), (21, 'Default', '想定していない種類の質問にも、大型モデルが回答します。')], d='''し `Judge` は種類を判定する Lambda 関数を呼び出し、`Route` は判定の結果で次のステートを選びます。
し `Catch` は、エラーが起きたときに移る先のステートを指定します。
ほ Express ワークフローは、短い処理を大量に実行するときに使い、最長 5 分です。標準ワークフローは最長 1 年で、人の承認を待つ処理に向きます。
注 判定の時間も、応答時間に加わります。判定のプロンプトは短くし、出力も数トークンに抑えます。'''),
 table=dict(title='モデルの振り分けの方法を、|判断に使う情報|で選ぶ', cols=['判断に使う情報', '方法', '例'], rows=[('用途・利用者', 'アプリの設定（静的なルーティング）', 'お客様向けは速いモデル'), ('質問の種類', 'Step Functions と小型モデルの判定', '契約の相談は専門のモデル'), ('質問の難しさ', 'Bedrock のプロンプトルーティング', '同じファミリーの 2 つから選択'), ('応答時間・エラー率', 'CloudWatch のメトリクス', '混雑したら別のモデル'), ('ヘッダーなどの値', 'API Gateway のリクエスト変換', 'ヘッダーの値で送り先を変更')], hi=1, d='''し API Gateway のリクエスト変換は、ヘッダーや本文の値から、統合先に渡すリクエストを作る機能です。
ほ プロンプトルーティングは、回答の品質を予測して選びます。医療や法務などの専門のモデルへの振り分けには使えません。
試 「同じモデルファミリー」「コードを少なく」→ プロンプトルーティング、「専門のモデル」→ Step Functions です。
注 プロンプトルーティングは、英語のプロンプト向けに最適化されています。日本語で使う前に、品質を確認します。'''),
 quiz=[('医療の相談、請求の質問、あいさつを、それぞれ専門のモデル・一般のモデル・決まった返信に送りたい。質問の種類は、文を読まないと分からない。どうするか。', [('Step Functions で、小型モデルが種類を判定し、結果で送り先を分ける', '質問の内容に合わせて、リクエストごとに送り先を変えられます。'), ('曜日ごとに、使うモデルを変える', '質問の内容とは関係がありません。'), ('すべての質問を、医療の専門のモデルに送る', '簡単な質問にも、コストと時間がかかります。'), ('利用者に、モデルの名前を選んでもらう', '利用者はモデルの違いが分からず、選び間違えます。')], '内容に基づく動的なルーティングには、Step Functions を使います。'), ('同じ品質の 2 つのモデルを使っている。片方の応答時間が長くなったら、もう片方に多く送りたい。アプリの再デプロイはしたくない。どうするか。', [('CloudWatch の応答時間のアラームで、AWS AppConfig の割合を変更し、アプリがその値を読み取る', '現在の指標に合わせて、再デプロイせずに送り先を変えられます。'), ('毎朝、担当がコードを変更してデプロイする', '日中の変化に間に合いません。'), ('常に半分ずつ送る割合で固定する', '遅いモデルにも、半分のリクエストが送られます。'), ('遅いモデルの再試行を増やす', '遅いモデルが、さらに混雑します。')], 'メトリクスに基づくルーティングは、送り先の割合をアプリの外の設定に置きます。')])]
SERVICES = [('bedrock', 'Amazon Bedrock', 'Converse と ConverseStream による、共通の呼び出し方'),
 ('apigw', 'Amazon API Gateway', 'リクエストの検証・上限・応答ストリーミング'),
 ('lambda', 'AWS Lambda', '応答ストリーミングと、キューからの処理'),
 ('sqs', 'Amazon SQS', '時間のかかる処理の、非同期の実行'),
 ('elasticache', 'Amazon ElastiCache', '切断した画面に続きを送るための保存'),
 ('xray', 'AWS X-Ray', 'リクエストの経路と、処理ごとの時間の記録'),
 ('sfn', 'AWS Step Functions', '質問の内容に基づく、モデルの振り分け'),
 ('cloudwatch', 'Amazon CloudWatch', '応答時間・429 の件数の監視')]
SOURCES = ['https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html|Bedrock：Converse API',
 'https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-request-validation.html|API Gateway：リクエストの検証',
 'https://docs.aws.amazon.com/apigateway/latest/developerguide/response-transfer-mode.html|API Gateway：応答のストリーミング',
 'https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html|Lambda：応答のストリーミング',
 'https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html|SQS：可視性タイムアウト',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/scaling-throughput-best-practices.html|Bedrock：流量と再試行',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/quotas-token-burndown.html|Bedrock：トークンの上限の数え方',
 'https://docs.aws.amazon.com/boto3/latest/guide/retries.html|boto3：再試行の設定',
 'https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html|AWS X-Ray とは',
 'https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InvokeModelWithBidirectionalStream.html|Bedrock：双方向のストリーミング']
