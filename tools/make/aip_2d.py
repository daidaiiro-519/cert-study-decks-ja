# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その4（タスク 2.4：モデルの API の統合）の原稿。"""
META = dict(gl_per=10,
 id='aip-2d',
 task='2.4',
 title='基盤モデルの API の統合',
 part_title='分野2 その4',
 task_ja='基盤モデルの API の統合を実装する',
 hero=('基盤モデルの', 'API の統合'),
 hero_sub='Amazon Bedrock・Amazon API Gateway・Amazon SQS・AWS Lambda・AWS X-Ray・AWS Step Functions・Amazon ElastiCache',
 intro='全社のゲートウェイができ、40 のアプリが使うようになりました。次は、モデルの API を呼び出す方法です。応答の遅さ・混雑の広がり・コストの課題を、7 つのケースで解決します。',
 how_title='モデルの API の統合は、|受付 → 応答 → 耐障害性|の順に設計する',
 how=[('1. 受付', 'blue', 'apigw:API Gateway|形式を検証 -> sqs:Amazon SQS|要約の依頼を保存', ['形式の誤りは、モデルを呼び出す前に拒否します。', '長い処理は、受付番号だけを先に返します。', '処理は、モデルの上限を超えない速さで進めます。']), ('2. 応答', 'purple', 'bedrock:ConverseStream|生成した文字 -> client:画面|順に表示', ['生成した文字から、順に表示します。', '接続が切れても、続きから受け取れます。', '利用者が停止したら、モデルの生成も止めます。']), ('3. 耐障害性', 'green', 'lambda:AWS Lambda|SDK で再試行 -> xray:AWS X-Ray|時間を記録', ['混雑のエラーだけを、間隔を広げて再試行します。', '遅い処理を、トレースで特定します。', '質問の種類に合わせて、モデルを選びます。'])],
 goal='最初の文字が 0.9 秒で表示され、混雑でも止まらない構成',
 back='7 つの間違いを直した構成',
 closing=('生成した文字から順に返し、', '再試行は 1 か所で行う'),
 rules=[('回答は、生成した文字から順に表示する', '完了までの時間が同じでも、最初の文字が早ければ待てる'), ('再試行するのは、混雑のエラーだけにする', 'SDK の 1 か所で、間隔を広げ、回数の上限を決めて行う'), ('遅い原因は、トレースで確認してから直す', '検索が遅いときは、モデルを変更しても速くならない')],
 next='次は「分野2 その5・アプリケーションの統合と開発ツール」（タスク 2.5）',
 terms={'非同期': '受付だけを先に返し、結果を後で受け取る呼び出し方', 'ストリーミング': '生成した部分から、順に返す方法', 'SSE': 'サーバーから画面に、イベントを順に送る Web の標準（Server-Sent Events）', '双方向ストリーミング': '入力を送りながら、同時に出力を受け取る方法。音声の会話で使う', '指数バックオフ': '再試行のたびに、待ち時間を約 2 倍に広げる方法', 'スロットリング': '上限を超えたリクエストを、一時的に拒否すること', 'フォールバック': 'モデルが使えないときに、別のモデルや方法に切り替えること', 'ルーティング': '質問の内容や条件に合わせて、リクエストの送り先を選ぶこと。ここでは、使うモデルを選ぶこと', 'ゲートウェイ': '全アプリの API の呼び出しを 1 か所で受け付け、認証・上限・記録を行う構成', 'ThrottlingException': '上限を超えたリクエストが拒否されたときのエラー（HTTP 429）', 'バリデーター': 'API Gateway で、リクエストの本文やパラメータを検証する設定', '可視性タイムアウト': 'SQS で、受信したメッセージを、ほかの受信側に渡さない時間', 'イベント': 'ストリーミングで順に届く、1 つ分のデータ。文字・終了・トークン数などの種類がある', 'API Gateway': 'Amazon API Gateway。API を公開し、認証・検証・上限の管理を行うサービス', 'SQS': 'Amazon SQS。メッセージをキューに保存し、送信側と受信側の処理を分離するサービス', 'キュー': 'SQS で、受信側が取り出すまでメッセージを保存しておく場所', '429': '上限を超えたリクエストに返す、HTTP のステータスコード（Too Many Requests）', 'プロンプトキャッシュ': '入力の先頭にある同じ部分を保存し、次のリクエストで処理を省く、Bedrock の機能', 'インテリジェントプロンプトルーティング': '質問ごとに、同じモデルファミリーの 2 つのモデルから自動で選ぶ、Bedrock の機能', 'Step Functions': 'AWS Step Functions。複数の処理を、順番・分岐・再試行を定義したワークフローとして実行するサービス', 'API キー': 'API Gateway で、呼び出し元のアプリを識別するための文字列', '使用量プラン': 'API Gateway で、リクエスト数の上限を、API キーごとに決める設定', 'スキーマ': 'JSON の項目の名前・型・必須かどうかを決めた定義', 'ElastiCache': 'Amazon ElastiCache。データをメモリに保存し、高速に読み書きするサービス', 'ストリーム': '順に追加され、順に読み取るデータの列。モデルの応答のほか、Valkey のデータ型の名前にも使う', 'ジッター': '再試行までの待ち時間をランダムにずらし、再試行が同時に集中することを防ぐ方法', 'サービスクォータ': 'アカウントやリージョンごとに決まる、リソースの数や使用量の上限。引き上げを申請できる物もある', 'OpenSearch': 'Amazon OpenSearch Service。文章を、キーワードやベクトルで検索するサービス'},
 d_how='''章 タスク 2.4 で問われるのは、同期・非同期の呼び出し、リアルタイムの応答、耐障害性、モデルのルーティングの 4 つです。
章 共通する考え方は「利用者を待たせない」「失敗を広げない」「質問に合うモデルを選ぶ」です。
読 左の列から順に検討します。右の列の仕組みは、利用が増え、混雑が起き始めたときに必要です。''',
 d_task='''章 リクエストを検証し、同期と非同期の呼び出しを使い分けます。
章 応答ストリーミングと WebSocket で、待っている利用者にすぐ反応を返します。
章 再試行・トレース・ルーティングで、混雑と遅延とコストを抑えます。
読 ケース 1・2 が受付、ケース 3・4 が応答、ケース 5・6 が耐障害性、ケース 7 がモデルのルーティングです。''',
 goal_g='''
 . | . | q=sqs:Amazon SQS／要約のキュー#2 | p=lambda:AWS Lambda／章ごとの要約 | b=bedrock:Amazon Bedrock／小型と大型のモデル
 u=client:アプリの画面 | a=apigw:Amazon API Gateway／REST と WebSocket#1,3,4 | c=lambda:AWS Lambda／受付と送信 | r=elasticache:Amazon ElastiCache／番号を付けた文字#4 | g=lambda:AWS Lambda／生成と SDK の再試行#5
 . | x=xray:AWS X-Ray／処理ごとの時間#6 | s=sfn:AWS Step Functions／質問の分類#7 | . | .
 [region] * -u [vpc] c r g
 u>a both; a>c both; c>q; q>p; p>b; r>c; c>s; s>g; g>r; g>b; a>x dash''',
 d_goal='''章 長い要約は後で通知し、チャットの回答は生成した文字から送ります。受付の Lambda 関数が、2 つに振り分けます。
章 再試行は、モデルを呼び出す Lambda 関数の SDK だけで行います。ほかの層では行いません。
読 上の段が、長い文書の要約です。中央の段がチャットの回答で、下の段の Step Functions が質問を分類します。
読 生成した文字は、ElastiCache に保存してから画面に送ります。接続が切れても、続きから送れます。''',
 no=('分類', '同時実行', '同時実行数', 'バージョン', 'Large', 'コンプライアンス', 'ガバナンス', 'トラブルシューティング', 'アカウント', 'judge', '予測', '関連付け', '実行環境', 'プロキシ統合', 'プロキシ', '環境', 'Polly', 'Transcribe', 'URL', 'ステータスコード'))
CASES = [
dict(skill='2.4.1',
 t='|API Gateway|のリクエスト検証で、不正な入力を拒否する',
 wrong='すべてのリクエストをモデルに送る',
 right='API Gateway で形式と長さを検証する',
 need='形式の誤ったリクエストと長すぎるリクエストを、モデルを呼び出す前に拒否したい',
 cmp='''
 u=client:アプリの画面 | a-=apigw:検証なし & v+=apigw:リクエスト検証 | l=lambda:回答の作成 | b=bedrock:基盤モデル
 - u>a; a>l; l>b bad 16% 失敗
 + u>v; v>l; l>b; v>u 400 と理由''',
 prob='入力を確認せずにモデルまで送っていたため、リクエストの 16% が空の質問や長すぎる文で失敗し、画面には理由も表示されなかった',
 key='「モデルを呼び出す前に、リクエストの形式を検証する」→ API Gateway のリクエスト検証（JSON スキーマで定義）',
 kw=('Python・Java・Node.js のアプリから、同じ形式でモデルを呼び出したい', '各言語の AWS SDK の Converse API', '実行環境やモデルが変わっても、リクエストの形式は同じ'),
 d='''場 全社のゲートウェイのログを調べると、およそ 6 件に 1 件のリクエストが失敗していました。
場 質問の欄が空のリクエストや、30 万文字の会議の記録を貼り付けたリクエストです。画面には「エラーが起きました」とだけ表示されます。
し API Gateway に、JSON スキーマで必須の項目・型・長さを定義します。合わないリクエストには 400 を返します。
し 拒否したリクエストでは、Lambda 関数もモデルも呼び出しません。
ほ Lambda 関数の中で検証すると、不正なリクエストでも関数が実行され、料金がかかります。
試 「コードを変更せずに検証」「Lambda の実行を減らす」→ API Gateway のリクエスト検証です。''',
 fig=dict(title='モデルを呼び出す前に、|形式・トークン数・内容|を検証する', g='''
 u=client:アプリの画面／質問を送信 | a=apigw:Amazon API Gateway／形式の検証 | l=lambda:AWS Lambda／トークン数の確認 | g=bedrock:Amazon Bedrock Guardrails／内容の検査 | b=bedrock:Amazon Bedrock／基盤モデル
 . | w=cloudwatch:Amazon CloudWatch／拒否した件数と理由 | . | . | .
 [region] * -u
 u>a 1 both; a>l 2; l>g 3; g>b 4; a>w 5''', steps=['質問の欄が空なら、API Gateway が 400 と誤りの理由を返します。Lambda 関数は実行しません。', '形式の正しいリクエストだけを Lambda 関数に渡し、トークン数が上限以内かを確認します。', 'Bedrock Guardrails で、有害な内容や個人情報を検査します。', '3 つの検証に合格したリクエストだけを、モデルに送ります。', '拒否した件数と理由を記録します。急に増えたら、画面の不具合を疑います。'], d='''し Bedrock の CountTokens API を使うと、モデルを呼び出す前に、入力のトークン数を数えられます。料金はかかりません。
し 画面でも同じ規則で検証すると、利用者は送信の前に誤りに気づきます。画面の検証は回避できるので、API の側でも必ず検証します。
し 拒否した理由は、アクセスログに `$context.error.validationErrorString` を出力すると残ります。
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
          use: { type: string, enum: [ rule, order ] } } } } } }''', marks=[(2, 'validateRequestBody', '本文の検証を有効にします。スキーマを書いただけでは、検証されません。'), (10, 'validationErrorString', 'どの項目が誤っているかを返します。利用者が自分で直せます。'), (20, 'maxLength', '9,000 文字を超える質問を、モデルに送る前に拒否します。')], d='''し `request-validators` で検証の種類を定義し、メソッドの `request-validator` で使う種類を指定します。
し `additionalProperties: false` は、スキーマにない項目を拒否する設定です。
ほ HTTP API には、リクエスト検証の機能がありません。検証が必要なら、REST API を選びます。
注 `maxLength` は文字数です。トークン数の確認は、Lambda 関数で行います。'''),
 table=dict(title='|検証する内容|ごとに、場所とエラーコードを決める', cols=['検証する内容', '検証する場所', '拒否するときの応答'], rows=[('必須の項目・型・長さ', 'API Gateway のリクエスト検証', '400 と理由'), ('利用者の認証と権限', 'API Gateway のオーソライザー', '401・403'), ('リクエスト数の上限', 'API Gateway の使用量プラン', '429'), ('トークン数', 'Lambda 関数', '413 と文字数の目安'), ('有害な内容・個人情報', 'Bedrock Guardrails', '設定したブロックメッセージ')], hi=0, d='''し オーソライザーには、Amazon Cognito のユーザープールか、Lambda 関数を使えます。
し 使用量プランは、API キーごとに、1 秒あたりのリクエスト数と、1 日・1 週・1 か月の合計を制限します。
試 エラーコードの意味も問われます。400 は入力の誤り、401 は未認証、403 は権限の不足、429 は上限の超過です。
注 使用量プランの上限は、厳密には守られないことがあります。コストは、AWS Budgets やアプリごとの金額の上限で管理します。'''),
 quiz=[('API Gateway の先の Lambda 関数が、Bedrock を呼び出している。必須の項目がないリクエストが多く、関数の実行料金とエラーが増えている。関数のコードを変更せずに、この 2 つを減らすには、どうするか。', [('API Gateway に JSON スキーマのモデルを定義し、リクエスト検証を有効にする', '形式の誤ったリクエストには、Lambda 関数を実行せずに 400 を返します。'), ('Lambda 関数の先頭で必須の項目を確認し、なければ 400 を返す', 'コードの変更が必要です。不正なリクエストでも、関数の実行料金がかかります。'), ('AWS WAF を関連付け、本文のサイズが大きいリクエストを拒否する', 'サイズだけを確認します。必須の項目がないリクエストは拒否できません。'), ('Bedrock Guardrails を、モデルの呼び出しに関連付ける', '内容の安全を検査する機能です。必須の項目は確認できず、関数も実行されます。')], '形式の検証は API Gateway で行い、不正なリクエストでは Lambda 関数を実行しません。'), ('API Gateway に JSON スキーマのモデルを登録した。しかし、必須の項目がないリクエストが、そのまま Lambda 関数に届く。原因はどれか。', [('メソッドで、リクエストのバリデーターを有効にしていない', 'スキーマは、バリデーターを有効にしたメソッドだけで使われます。'), ('検証に失敗したときの、ゲートウェイレスポンスを定義していない', '応答の文を変えるための設定です。定義しなくても、既定の 400 が返ります。'), ('Lambda プロキシ統合を使っている', '検証の妨げになりません。リクエスト検証は、統合の前に行われます。'), ('使用量プランに、API のステージを関連付けていない', 'リクエスト数の上限の設定です。形式の検証には影響しません。')], 'スキーマの登録に加えて、メソッドでバリデーターを有効にします。')]),

dict(skill='2.4.1 2.4.3',
 t='|Amazon SQS|で、時間のかかる要約を非同期で処理する',
 wrong='長い要約の完了を画面で待つ',
 right='依頼を SQS に入れ、完了を通知する',
 need='数分かかる要約を、タイムアウトさせずに、確実に完了させたい',
 cmp='''
 u=users:法務の担当 | a=apigw:要約の API | q+=sqs:要約のキュー | .
 . | n+=sns:完了の通知 | l=lambda:要約の作成 | b=bedrock:基盤モデル
 - u>a 5 回送信; a>l bad 29 秒で切断; l>b
 + u>a both 受付番号; a>q; q>l; l>b; l>n; n>u 完了を通知''',
 prob='120 ページの契約書の要約を画面で待つ作りにしたため、29 秒でタイムアウトし、送り直した分も含めて 5 つの処理が動いていた',
 key='「長い処理をタイムアウトさせない」「急な増加を吸収する」→ API Gateway・Amazon SQS・Lambda の非同期処理',
 kw=('異なる言語のアプリから、非同期の処理を依頼したい', '各言語の AWS SDK と Amazon SQS', 'キューを挟むと、送信側と受信側の言語が違ってもよい'),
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
 u>a 1 both; a>p; p>d 2; p>q 3; q>x bad; q>w 4; w>b; w>r 5; r>n; n>u''', steps=['要約を依頼すると、すぐに 202 と受付番号が返ります。画面は閉じてもかまいません。', '同じ文書の要約が処理中なら、同じ受付番号を返します。5 回送信しても、処理は 1 回です。', 'リクエストは SQS のキューに入ります。5 回失敗すると、デッドレターキューに移動します。', 'Lambda 関数が、モデルの上限を守る速さで読み取り、章ごとに要約します。', '結果を S3 に保存すると、完了の通知が SNS から担当に届きます。'], d='''し 受付番号は、利用者・文書・依頼の種類から計算したハッシュ値です。同じ依頼なら、同じ番号になります。
し 可視性タイムアウトは関数のタイムアウトの 6 倍以上、デッドレターキューに移すまでの受信は 5 回以上が推奨です。
し Lambda は、イベントソースマッピングで SQS から読み取ります。その最大同時実行数を制限し、モデルの上限を守ります。
ほ Step Functions は、途中に人の承認が入る処理や、多くの手順に分かれる処理に向きます。
試 「処理中のメッセージが、もう一度処理される」→ 可視性タイムアウトが、処理の時間より短い状態です。
注 Lambda 関数のタイムアウトは、最長 30 分です。終わらない長さの文書は、章ごとに分けて並列に処理します。'''),
 code=dict(title='受付番号を計算し、|依頼を SQS のキュー|に入れる', sec='Python ・ Lambda・DynamoDB・SQS', cap='同じ依頼を 1 つにまとめ、202 と受付番号を返す Lambda 関数', lang='python', src='''def accept(event, context):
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
            "body": json.dumps({"job": job})}''', marks=[(5, 'doc_etag', '利用者・文書・依頼の種類が同じなら、同じ受付番号になります。'), (11, 'attribute_not_exists', '受付番号がすでにあれば、キューには入れません。料金も 1 回分です。'), (18, 'Location', '画面は、この URL で処理の状態を確認します。')], d='''し `attribute_not_exists` は、同じ番号の項目がない場合だけ書き込む条件です。同時に 2 回送信されても、成功するのは 1 回です。
し `ttl` は、7 日を過ぎた受付番号を自動で削除する設定です。
ほ SQS の FIFO キューも重複を除外しますが、対象は 5 分以内の再送だけです。
注 受付番号を書いた後に `send_message` が失敗すると、番号だけが残ります。「waiting」のままの番号を定期的に確認し、キューに入れ直します。'''),
 table=dict(title='モデルの呼び出し方を、|処理の時間と条件|で選ぶ', cols=['処理の時間と条件', '呼び出し方', '結果の受け取り方'], rows=[('数秒', '同期（Converse）', 'その場で受け取る'), ('数分以内、利用者が待つ', 'ストリーミング（ConverseStream）', '生成した文字から表示'), ('数分、待たなくてよい', '非同期（SQS と Lambda）', '受付番号と通知'), ('数時間、大量のデータ', 'バッチ推論', 'S3 に保存'), ('途中に人の承認が入る', 'Step Functions', '承認の後に通知')], hi=2, d='''し バッチ推論は、S3 に置いた多数のリクエストをまとめて処理します。料金は、オンデマンドの半額です。
ほ ストリーミングを使っても、完了までの時間は短くなりません。最初の文字が早く表示されます。
試 「同期」「ストリーミング」「非同期」「バッチ」の 4 つは、待てる時間とデータの量で選びます。
注 API Gateway の統合のタイムアウトは、既定で 29 秒です。リージョンとプライベートの REST API では、上限の引き上げを申請できます。'''),
 quiz=[('Web アプリから、5 分かかる文書の分析を依頼する。API Gateway と Lambda の同期の呼び出しは、タイムアウトする。利用者は、画面を閉じても、後で結果を受け取れるようにしたい。どうするか。', [('SQS に入れて受付番号を返し、別の Lambda 関数が処理して、完了を通知する', 'API の応答と処理を分けるので、処理に 5 分かかってもタイムアウトしません。'), ('API Gateway の統合のタイムアウトを、5 分に引き上げる', '結果が返るまで接続を保つ必要があります。画面を閉じると受け取れません。'), ('Lambda 関数に、プロビジョニングされた同時実行を設定する', '関数の起動を速くする設定です。分析にかかる 5 分は変わりません。'), ('Lambda の応答ストリーミングで、分析の結果を順に返す', '画面を開いて待つ利用者に向く方法です。画面を閉じると受け取れません。')], '時間のかかる処理は、受付と処理を SQS で分けます。'), ('Amazon ECS のタスクが、SQS のキューから依頼を読み取り、文書を要約する。処理は 4 分、キューの可視性タイムアウトは 30 秒である。同じ要約が何度も作られる。どう直すか。', [('可視性タイムアウトを、処理の時間より長くする', '処理中のメッセージが、別のタスクにもう一度渡されることを防ぎます。'), ('ロングポーリングの待ち時間を、20 秒に設定する', '空の受信を減らす設定です。処理中のメッセージが再び渡されることは防げません。'), ('デッドレターキューを設定する', '何度も失敗したメッセージを移す設定です。30 秒でほかのタスクに渡る原因は残ります。'), ('キューを FIFO キューに変更する', '5 分以内の重複した送信を除く機能です。可視性タイムアウトが切れれば、また渡されます。')], '可視性タイムアウトは、処理にかかる時間より長く設定します。')]),

dict(skill='2.4.2',
 t='|応答ストリーミング|で、生成した文字から順に表示する',
 wrong='全文の生成が終わってから表示する',
 right='応答ストリーミングで順に表示する',
 need='長い回答でも、待っている利用者にすぐ反応を返したい',
 cmp='''
 u=client:アプリの画面 | a-=apigw:転送モード BUFFERED & s+=apigw:転送モード STREAM | l-=lambda:まとめて返す & r+=lambda:応答ストリーミング
 . | . | b-=bedrock:Converse & c+=bedrock:ConverseStream
 - b>l 全文; l>a 全文; a>u bad 31 秒後
 + c>r 順に; r>s 順に; s>u 0.9 秒後''',
 prob='全文の生成が終わってから表示していたため、画面は 31 秒間変化せず、利用者の 41% が待たずに画面を閉じていた',
 key='「長い回答で、利用者にすぐ反応を返す」→ ConverseStream と、API Gateway・Lambda の応答ストリーミング',
 kw=('回答の全文をまとめて、後続のプログラムで使いたい', 'ストリーミングは不要。Converse を使う', 'JSON は、全文がそろってから解析する'),
 d='''場 長い要約は、完了の通知が届くようになりました。一方、店舗の担当が使うチャットの回答は、平均 31 秒かかります。
場 統合のタイムアウトは、60 秒に引き上げてあります。それでも、全文ができるまで、画面には何も表示されません。
し ConverseStream は、生成した文字を小さな単位で順に返します。Lambda と API Gateway も、受け取った分をすぐに送ります。
し 完了までの時間は変わりませんが、最初の文字が 0.9 秒で表示されます。画面を閉じる利用者は 7% に減りました。
ほ 後続のプログラムが JSON を使う場合は、全文がそろう Converse が向きます。
試 「体感の待ち時間を短くする」「リアルタイムの表示」→ ストリーミングです。''',
 fig=dict(title='モデルから画面まで、|応答をためずに|順に送る', g='''
 u=client:アプリの画面／順に表示 | a=apigw:Amazon API Gateway／転送モード STREAM | l=lambda:AWS Lambda／応答ストリーミング | g=bedrock:Amazon Bedrock Guardrails／生成中の検査 | b=bedrock:Amazon Bedrock／ConverseStream
 . | . | w=cloudwatch:Amazon CloudWatch／最初の文字までの時間 | . | .
 [region] * -u
 b>g 1; g>l 2; l>a 3; a>u 4; l>w 5''', steps=['モデルは、生成した文字から順に返し、全文の完成を待ちません。', 'ガードレールは、文字を少しためてから検査し、問題がなければ順に返します。', 'Lambda の応答ストリーミングと、API Gateway の転送モード STREAM で、受け取った文字をすぐに送ります。', '画面は、届いた文字を順に追加します。最初の文字は 0.9 秒で表示されます。', '最初の文字までの時間を記録し、2 秒を超えたらアラームで知らせます。'], d='''し API Gateway の REST API で転送モードを `STREAM` にすると、29 秒を超える応答も送れます。1 回の応答は最長 15 分です。
し ガードレールの非同期モードは、検査の前に文字を返します。速くなりますが、不適切な内容が一瞬表示されることがあります。
ほ Lambda の関数 URL は、関数に HTTPS の URL を直接付ける機能です。ストリーミングできますが、使用量プランと API キーはありません。
試 「ConverseStream を使うのに、画面には最後にまとめて表示される」→ 応答を途中でためているサービスを探します。
注 ストリーミングの開始後は、ステータスコードを変更できません。途中の失敗は、イベントとして画面に送ります。'''),
 code=dict(title='生成した文字を、|SSE の形式|で画面に送る', sec='Node.js ・ Lambda の応答ストリーミング', cap='ConverseStream の応答を、Lambda から順に送るコード（Node.js）', lang='javascript', src='''export const handler = awslambda.streamifyResponse(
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
    } catch (e) { send("error", { message: "生成に失敗しました" }); }
    finally { out.end(); }
  });''', marks=[(5, 'event-stream', 'SSE の形式です。画面は、届いた順に文字を追加します。'), (15, 'messageStop', '終了の理由も送ります。最大トークン数で途切れたことが分かります。'), (19, 'error', '開始した後は、ステータスコードを変更できません。失敗は、イベントとして送ります。')], d='''し SSE（Server-Sent Events）は、サーバーから画面に、1 つの HTTP 接続でイベントを順に送る方法です。
し `metadata` のイベントには、入力と出力のトークン数が入ります。アプリごとのコストの記録に使います。
ほ `streamifyResponse` は、Node.js のランタイムの機能です。Python では、カスタムランタイムか Lambda Web Adapter を使います。
注 利用者が停止を選んだら、モデルのストリームを閉じます。閉じないと、生成が続き、料金がかかります。'''),
 table=dict(title='回答を返す方法を、|使う場面|で選ぶ', cols=['方法', '使う場面', '注意'], rows=[('REST API の応答ストリーミング', '既存の認証と上限を使う', '5 分間無通信だと切断'), ('Lambda の関数 URL', '小さなアプリ', '使用量プランがない'), ('WebSocket API', '画面から停止も送る', '接続の管理が必要'), ('AWS AppSync Events', '多くの画面に同時に配信', 'チャンネルの設計が必要'), ('Converse（まとめて返す）', '後続のプログラムで使う', '画面で待つ人には不向き')], hi=0, d='''し AWS AppSync Events は、チャンネルを購読している多くの画面に、同じイベントを配信します。
ほ SSE は、サーバーから画面への一方向です。文字を順に表示するだけなら、SSE で足ります。
試 試験ガイドの例は「Bedrock のストリーミング API」「WebSocket か SSE」「API Gateway のチャンク転送」の 3 つです。
試 チャンク転送は、応答の全体の長さを決めずに、できた部分から小さく分けて送る、HTTP の方法です。
注 5 分の制限は、リージョンとプライベートのエンドポイントの値です。エッジ最適化エンドポイントでは 30 秒です。'''),
 quiz=[('チャットの回答に 25 秒かかる。モデルは 1 秒で生成を始めているのに、画面には最後にまとめて表示される。Lambda 関数は ConverseStream を使っている。どう直すか。', [('Lambda の応答ストリーミングと、API Gateway の転送モード STREAM を設定する', '途中で応答をためると、最後にまとめて表示されます。すべてのサービスで順に送る必要があります。'), ('モデルの呼び出しを、ConverseStream から Converse に変更する', '全文がそろうまで応答を返さないので、表示が早くなりません。'), ('API Gateway のキャッシュを有効にする', '同じリクエストへの応答を再利用する機能です。新しい質問の表示は早くなりません。'), ('Lambda 関数に、プロビジョニングされた同時実行を設定する', '関数の起動を速くする設定です。応答をためて返すことは変わりません。')], 'ストリーミングは、モデルから画面まで、すべての経路で有効にします。'), ('モデルの出力を JSON で受け取り、プログラムが合計を計算して、データベースに保存する。画面で待っている利用者はいない。どの呼び出し方がよいか。', [('Converse で、全文を受け取ってから処理する', '全体がそろわないと JSON を解析できないので、順に受け取る利点がありません。'), ('ConverseStream で受け取り、SSE で送る', '画面で待つ利用者がいないので、順に送る意味がありません。'), ('ConverseStream で、届いた文字から順に保存する', '途中までの JSON を解析できず、合計も計算できません。'), ('双方向ストリーミングの API を使う', '音声の会話のように、入力と出力を同時に扱う場面の API です。')], 'ストリーミングは、利用者が画面で待つときに使います。')]),

dict(skill='2.4.2 2.4.3',
 t='|WebSocket API と ElastiCache|で、回答を続きから送る',
 wrong='切断のたびに最初から生成し直す',
 right='ElastiCache に保存した続きを送る',
 need='接続が切れても回答を続きから受け取れて、途中で停止もできるようにしたい',
 cmp='''
 u=mobile:店舗の担当 | w-=apigw:REST API & s+=apigw:WebSocket API | l=lambda:回答の生成 | b=bedrock:基盤モデル
 . | . | r+=elasticache:番号を付けた文字 | .
 - u>w; w>l; l>b bad 再び生成
 + u>s both; s>l both; l>b 1 回だけ; l>r both 続きを読む''',
 prob='接続が切れるたびに最初から生成し直したため、倉庫を移動する担当の利用では、生成の 18% が重複していた',
 key='「双方向の通信」「切断しても続きから」→ API Gateway の WebSocket API と、ElastiCache への保存',
 kw=('音声で会話し、相手の話の途中で割り込みたい', '双方向ストリーミングの API と、音声対音声のモデル', '文字を画面に送るだけなら、SSE で足りる'),
 d='''場 最初の文字は 0.9 秒で表示されるようになりました。よく使うのは、スマートフォンを持って売り場と倉庫を移動する担当です。
場 倉庫で接続が切れると、回答は最初から生成し直され、文も変わりました。停止のボタンを押しても、生成は最後まで続きました。
し 生成の処理と、画面の接続を分けます。生成した文字に番号を付け、ElastiCache に保存します。
し 再接続した画面には、最後に受け取った番号の次から送ります。重複した生成は 0.4% に減りました。
ほ SSE は、画面への一方向です。停止や割り込みも同じ接続で送るなら、WebSocket を使います。
試 「双方向」「割り込み」→ WebSocket API です。音声の会話なら、双方向ストリーミングの API です。''',
 fig=dict(title='モデルの生成と画面の接続を分け、|続きの文字|から送る', g='''
 u=mobile:店舗の担当／スマートフォン | w=apigw:Amazon API Gateway／WebSocket API | c=lambda:AWS Lambda／受付と送信 | g=lambda:AWS Lambda／回答の生成 | b=bedrock:Amazon Bedrock／ConverseStream
 . | . | r@2.5=elasticache:Amazon ElastiCache／番号を付けた文字 | . | .
 [region] * -u [vpc] c g r
 u>w 1 both; w>c both; c>g 2 dash; b>g 3; g>r 4 both; r>c 5 both''', steps=['画面は、質問・停止・最後に受け取った番号を、1 つの WebSocket の接続で送ります。', '受付の関数は、生成の関数を非同期で実行します。画面の接続が切れても、生成は続きます。', '生成の関数は、ConverseStream で文字を順に受け取ります。', '文字に番号を付け、ElastiCache に 10 分間保存します。停止の印があれば、モデルのストリームを閉じます。', '受付の関数は、最後の番号の次から順に読み取り、画面に送ります。'], d='''し WebSocket API の接続は最長 2 時間です。10 分間やり取りがないと切断されるので、再接続の処理が必ず必要です。
し 受付の関数は、接続 ID を指定して `@connections` の API を呼び出し、文字を画面に送ります。
し Lambda 関数は、ElastiCache と同じ VPC に接続します。VPC の外の Bedrock には、VPC エンドポイントを通って接続します。
ほ 全文を S3 に保存するだけでは、生成の途中から再開できません。
試 「接続が切れても続ける」→ 生成の処理と、画面の接続を分けて設計します。
注 画面の表示を止めるだけでは、モデルの料金は止まりません。モデルのストリームを閉じます。
注 WebSocket API の統合のタイムアウトは、最長 29 秒です。文字を送り続ける関数は、非同期で呼び出します。'''),
 code=dict(title='文字を |ElastiCache に保存|し、続きの番号から読み取る', sec='Python ・ Amazon ElastiCache（Valkey）のストリーム', cap='ElastiCache（Valkey）のストリームに保存し、続きから読み取るコード', lang='python', src='''def produce(job, request):               # 生成の関数
    key = f"out:{job}"
    r = brt.converse_stream(**request)
    try:
        for ev in r["stream"]:
            if kv.exists(f"stop:{job}"): break
            d = ev.get("contentBlockDelta", {}).get("delta", {})
            if d.get("text"):
                kv.xadd(key, {"t": "text", "v": d["text"]})
    finally:
        r["stream"].close()              # モデルのストリームを閉じる
        kv.xadd(key, {"t": "end"})
        kv.expire(key, 600)

def resume(job, last="0"):               # 再接続した画面
    while True:
        for _, rows in kv.xread({f"out:{job}": last}, block=5000):
            for last, f in rows:
                yield last, f            # 番号も一緒に送る
                if f["t"] == "end": return''', marks=[(6, 'stop', '停止のボタンが押されたかを、文字を受け取るたびに確認します。'), (11, 'close', 'モデルのストリームを閉じます。閉じないと、生成が続くことがあります。'), (17, 'last', '画面が最後に受け取った番号です。その次の文字から読み取ります。')], d='''し `xadd` は、ストリームに文字を追加し、番号を発行します。`xread` は、指定した番号より後の文字を読み取ります。
し `expire` で、600 秒後に自動で削除します。
ほ Kinesis Data Streams も、番号の順に読み直せます。大量のログの分析に向き、会話ごとの短い保存には ElastiCache が向きます。
注 会話の本文を保存するので、ElastiCache の転送時と保存時の暗号化を有効にします。'''),
 table=dict(title='画面との接続の方法を、|やり取りの形|で選ぶ', cols=['やり取りの形', '接続の方法', '例'], rows=[('画面に順に送る', 'SSE（応答ストリーミング）', 'チャットの回答'), ('双方向に送受信する', 'WebSocket API', '停止・共同編集'), ('音声で会話する', '双方向ストリーミングの API', '電話の音声エージェント'), ('切断しても続ける', 'ElastiCache に番号付きで保存', '移動中のスマートフォン'), ('後で受け取る', 'SQS と通知', '長い文書の要約')], hi=1, d='''し 双方向ストリーミングの API（InvokeModelWithBidirectionalStream）は、音声を送りながら、同時に音声の回答を受け取ります。Amazon Nova Sonic などが対応します。
ほ AWS AppSync のサブスクリプションも、WebSocket で変更を画面に送ります。GraphQL の API を使うアプリに向きます。
試 「話の途中で割り込む」→ 双方向ストリーミングです。録音が終わってから処理する方法では、割り込めません。
注 双方向ストリーミングの応答は、8 分で終わります。長い会話では、接続を更新する処理が必要です。'''),
 quiz=[('音声で会話するエージェントを作る。利用者が話している間も聞き取り、エージェントの回答の途中で割り込めるようにしたい。どうするか。', [('音声対音声のモデルを、双方向ストリーミングの API で使う', '音声の入力と出力を同時に扱えるので、割り込みにすぐ反応できます。'), ('Amazon Transcribe・ConverseStream・Amazon Polly を、順番に呼び出す', '聞き取り・生成・読み上げの待ち時間が重なります。割り込みの処理も、自分で作る必要があります。'), ('生成した音声を、SSE で順に画面に送る', 'サーバーから画面への一方向です。話している途中の音声は送れません。'), ('録音した音声を Converse に渡し、回答の全文を読み上げる', '話し終わるまで処理が始まらず、回答の途中で割り込めません。')], '音声の会話と割り込みには、InvokeModelWithBidirectionalStream を使います。'), ('利用者が停止のボタンを押すと、画面の文字は止まる。しかし、モデルの料金は、最後まで生成した分がかかっている。どう直すか。', [('停止を生成の処理に伝え、モデルのストリームを閉じる', '画面の表示だけでなく、モデルの生成を止める必要があります。'), ('停止のボタンで、画面の WebSocket の接続を切断する', '画面の接続が切れるだけです。別の関数で動く生成は、最後まで続きます。'), ('モデルの最大トークン数を小さくする', '停止しない利用者の回答も、途中で切ってしまいます。'), ('停止のボタンで、ElastiCache に保存した文字を削除する', '保存した文字が消えるだけで、モデルの生成は続きます。')], '停止のボタンでは、画面の表示と一緒に、モデルのストリームも閉じます。')]),

dict(skill='2.4.3',
 t='|指数バックオフとジッター|で、混雑を広げずに再試行する',
 wrong='すべての層ですぐに再試行する',
 right='SDK だけで間隔を広げて再試行する',
 need='混雑したときに、再試行で混雑を広げず、重要なリクエストを処理したい',
 cmp='''
 u=client:アプリの画面 | a=apigw:全社のゲートウェイ | l-=lambda:コードと SDK で再試行 & m+=lambda:SDK で再試行 | b=bedrock:混雑したモデル
 - u>a bad 3 回; a>l 3 回; l>b bad 27 回
 + u>a 1 回; a>m 1 回; m>b 3 回''',
 prob='画面・Lambda 関数のコード・SDK の 3 つの層で再試行したため、1 つの質問が最大 27 回の呼び出しになり、混雑が 47 分続いた',
 key='「ThrottlingException に対応する」→ AWS SDK の再試行で、指数バックオフとジッターを使う',
 kw=('アプリごとに、リクエスト数を制限したい', 'API Gateway の使用量プランとスロットリング', 'アプリごとに発行した API キーに、上限を決める'),
 d='''場 続きから受け取れるようになり、利用がさらに増えました。年末の月曜の 9 時、モデルが 1 分間だけ混雑しました。
場 画面・Lambda 関数のコード・SDK の 3 つの層が、3 回ずつ呼び出します。3 を 3 回掛けて、最大 27 回です。混雑は 9 時 47 分まで続きました。
し 指数バックオフは、再試行のたびに待ち時間を 2 倍にします。ジッターは、待ち時間をばらつかせ、同時の再試行を防ぎます。
し 再試行は、モデルを呼び出す SDK の 1 か所だけで行います。回復までの時間は 2 分になりました。
ほ 上限の引き上げは、いつも足りないときの対応です。短い混雑には、再試行の設定で対応します。
試 「ThrottlingException が断続的に出る」→ 指数バックオフとジッターです。''',
 fig=dict(title='|混雑のエラー|だけを再試行し、失敗が続けば別のモデルを使う', g='''
 . | . | q=sqs:Amazon SQS／急がない処理 | . | .
 u=client:アプリの画面／質問を送信 | a=apigw:Amazon API Gateway／アプリごとの上限 | l=lambda:AWS Lambda／SDK の再試行 | b=bedrock:Amazon Bedrock／標準のモデル | w=cloudwatch:Amazon CloudWatch／429 の件数
 . | . | . | x=bedrock:Amazon Bedrock／代わりのモデル | .
 [region] * -u
 u>a 1; a>l; l>b 2; l>x 3; l>q 4; b>w 5''', steps=['アプリごとの上限で、1 つのアプリが全体の上限を使い切ることを防ぎます。', 'SDK は、429 や 503 などの混雑のエラーだけを再試行します。間隔を広げ、最初の 1 回を含めて 3 回まで試します。', '3 回とも失敗したら、代わりのモデルを 1 回だけ呼び出します（フォールバック）。', '急がない処理は、キューに入れます。混雑が収まってから実行します。', '429 の件数を監視します。毎日起きるなら、上限の引き上げを申請します。'], d='''し サーキットブレーカーは、失敗が続くときに呼び出しを一定の時間止め、回復してから再開する方法です。
し 400 と 403 のエラーは、入力や権限の誤りです。再試行せずに、すぐに画面へ返します。
ほ クロスリージョン推論は、混雑したときに、別のリージョンで処理します。モデル ID の代わりに、推論プロファイルを指定すると使えます。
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
    if context.get_remaining_time_in_millis() < 60_000:
        raise Busy("残り時間が足りません")
    try:
        return brt.converse_stream(**req)
    except ReadTimeoutError:
        return ask_other_model(req)
    except ClientError as e:
        code = e.response["Error"]["Code"]
        if code in BUSY:
            return ask_other_model(req)   # 1 回だけ
        raise                              # 400・403 はそのまま''', marks=[(6, 'total_max_attempts', '最初の 1 回を含めて 3 回です。待ち時間とばらつきは、SDK が計算します。'), (11, 'get_remaining_time_in_millis', '残り時間を確認します。途中でタイムアウトする処理を、始めません。'), (21, 'raise', '入力や権限の誤りは、再試行せずにすぐ返します。')], d='''し boto3 の `standard` モードは、指数バックオフとジッターを自動で使います。
し `read_timeout` は、次のデータが届くまで待つ秒数です。全文を待つ Converse では、生成より短いと途中で切断し、料金だけがかかります。
ほ `adaptive` モードは、429 の発生に合わせて、クライアントの側で送信の速さも調整します。
注 画面と Lambda 関数のコードの再試行は、無効にします。呼び出しの回数は、層の数だけ掛け算で増えます。'''),
 table=dict(title='|エラーの種類|ごとに、再試行するかを決める', cols=['エラー', '原因', '対応'], rows=[('429 ThrottlingException', '上限の超過', '間隔を広げて再試行・上限の引き上げ'), ('503 ServiceUnavailable', 'モデルの混雑', '間隔を広げて再試行・別のモデル'), ('400 ValidationException', '入力の形式の誤り', '再試行しない。入力を直す'), ('403 AccessDenied', '権限の不足', '再試行しない。権限を追加'), ('読み取りのタイムアウト', '長い回答の生成', 'ストリーミングに変更')], hi=0, d='''し `maxTokens` は、リクエストの開始時に、1 分あたりのトークン数（TPM）の上限から差し引かれます。チャットでは 600 まで下げ、429 を減らしました。
ほ 429 は自分のアカウントの上限、503 はサービスの側の混雑です。503 では、上限を引き上げても解決しません。
試 「上限の 3 割しか使っていないのに 429 が出る」→ `maxTokens` が大きすぎることを疑います。
注 書き込みを伴う処理を再試行すると、二重に登録することがあります。何度実行しても結果が同じになる、冪等な処理にします。'''),
 quiz=[('Lambda 関数から Bedrock を呼び出すと、混雑する時間に ThrottlingException が出る。関数のコードは、失敗すると、待たずに最大 10 回呼び出し直す。どう直すか。', [('AWS SDK の再試行で、指数バックオフとジッターを使い、回数の上限を決める', '待ち時間を広げてばらつかせるので、混雑を広げません。'), ('失敗したら、1 秒の固定の間隔で再試行する', '多くのリクエストが同じ間隔で戻るので、混雑が繰り返されます。'), ('アプリの画面にも、再試行の処理を追加する', '画面と関数の再試行が掛け算になり、リクエストがさらに増えます。'), ('サービスクォータの引き上げを申請し、コードは変更しない', '承認されるまで混雑が続きます。すぐに繰り返すコードも残ります。')], 'ThrottlingException には、指数バックオフとジッターで対応します。'), ('Bedrock の利用量は上限の 3 割なのに、429 が出る。回答は平均 200 トークンだが、maxTokens は 32,000 に設定している。最初に直すのはどれか。', [('maxTokens を、必要な長さ（例：600）まで下げる', '上限の計算では、リクエストの開始時に maxTokens の分も差し引かれます。'), ('SDK の再試行の回数を増やす', '再試行のたびに maxTokens の分が差し引かれ、上限に達しやすくなります。'), ('入力にプロンプトキャッシュを使う', '同じ入力の処理を減らす機能です。差し引かれる maxTokens は変わりません。'), ('トークン数の上限の引き上げを申請する', '使わないトークンを差し引く状態が残ります。')], 'maxTokens は、実際に必要な長さに合わせて設定します。')]),

dict(skill='2.4.3 2.5.6',
 t='|AWS X-Ray|のトレースで、応答が遅い原因を特定する',
 wrong='サービスごとのログを突き合わせる',
 right='X-Ray のトレースで時間を比べる',
 need='応答が遅いときに、どの処理で時間がかかったかを、リクエストごとに知りたい',
 cmp='''
 . | l=lambda:回答の作成 | o=opensearch:社内規則の検索
 u=users:運用の担当 | c-=logs:7 つの別々のログ & x+=xray:1 つのトレース | b=bedrock:回答の生成
 - l>o; l>b; l>c dash; u>c bad 3 日
 + l>o 8.3 秒; l>b 2.0 秒; l>x dash; u>x 6 分''',
 prob='7 つのログを時刻で突き合わせ、原因を 3 日間調べてモデルを変更したが、本当に遅かったのは 8.3 秒かかる検索だった',
 key='「サービスをまたいで、リクエストの経路と遅延を可視化する」→ AWS X-Ray（OpenTelemetry で計測）',
 kw=('モデルの入力と出力の内容を、後で確認したい', 'Bedrock のモデル呼び出しのログ記録', 'X-Ray は時間の内訳、呼び出しのログは本文を記録する'),
 d='''場 混雑は 2 分で収まるようになりました。火曜に「今日は回答が遅い」という連絡が続きます。
場 担当はモデルが遅いと考え、速いモデルに変更しましたが、変わりません。3 日後、月曜のインデックスの変更で、検索に 8.3 秒かかっていたと分かりました。
し トレースは、1 つのリクエストが通ったサービスと、かかった時間の記録です。同じトレース ID で、すべての処理をつなぎます。
し 検索と生成を別のスパンとして記録すると、どちらが遅いかが 1 つの画面で分かります。原因は 6 分で特定できるようになりました。
ほ CloudWatch Logs は、遅い処理が分かった後で、その処理の詳しい内容を調べるときに使います。
試 「分散トレーシング」「サービスの境界をまたぐ可視化」→ AWS X-Ray です。''',
 fig=dict(title='|1 つのトレース ID|で、処理ごとの時間を記録する', g='''
 . | x=xray:AWS X-Ray／トレース | o=opensearch:Amazon OpenSearch Service／検索 8.3 秒!
 a=apigw:Amazon API Gateway／0.1 秒 | l=lambda:AWS Lambda／準備と後処理 0.8 秒 | .
 n=sns:Amazon SNS／担当に通知 | m=cloudwatch:Amazon CloudWatch／ログと p95 | b=bedrock:Amazon Bedrock／生成 2.0 秒
 [region] *
 a>l 1; l>o 2; l>b; l>x 3 dash; l>m 4; m>n 5''', steps=['API Gateway がトレース ID を付け、最後のサービスまで引き継ぎます。', '検索と生成を、別のスパンに記録します。この日の検索は、8.3 秒でした。', 'モデル名とプロンプトのバージョンも属性として記録し、後から絞り込めるようにします。', 'ログにも同じトレース ID を記録します。検索の時間は、メトリクスで監視します。', '検索の p95 が 2 秒を超えると、担当に SNS で通知します。'], d='''し p95 は、95% のリクエストが収まる時間です。平均では見えない、一部の遅いリクエストが分かります。
し OpenTelemetry は、トレースを記録する標準の仕様です。AWS Distro for OpenTelemetry（ADOT）で計測し、X-Ray に送ります。
ほ X-Ray SDK とデーモンは、2026 年 2 月 25 日にメンテナンスモードになりました。新しい計測には、OpenTelemetry を使います。
試 「検索 0.3 秒、最初の文字まで 6.5 秒」のように、トレースの数値から原因を選ぶ問題が出ます。
注 質問の本文は、属性に入れません。トレースを見る担当の全員に、個人情報が見えてしまいます。'''),
 code=dict(title='OpenTelemetry で、|検索と生成|を別のスパンに記録する', sec='Python ・ OpenTelemetry（AWS Distro）', cap='最初の文字までの時間とトークン数も記録する、OpenTelemetry のコード', lang='python', src='''from opentelemetry import trace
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
            yield ev''', marks=[(5, 'search', '検索を、生成と別のスパンにします。どちらが遅いかが分かります。'), (12, 'prompt.version', 'プロンプトのバージョンを記録します。変更した日からの変化が分かります。'), (17, 'ttft_ms', '最初の文字までの時間です。利用者が感じる速さに、最も近い指標です。')], d='''し スパンは、トレースの中の 1 つの処理です。名前・開始と終了の時刻・属性を持ちます。
し `gen_ai.` で始まる名前は、OpenTelemetry が決めた、生成 AI の共通の属性名です。
ほ Bedrock の CloudWatch メトリクスにも `TimeToFirstToken` があります。全体の傾向はメトリクス、リクエストごとの内訳はトレースで確認します。
注 すべてのリクエストを記録すると、料金が増えます。サンプリングルールで、記録する割合を決めます。'''),
 table=dict(title='応答が遅い原因を、|トレースとメトリクス|で見分ける', cols=['遅い処理', '確認する数値', '対策'], rows=[('検索', '検索のスパンの時間', 'インデックス・件数・フィルターの見直し'), ('最初の文字まで', '入力のトークン数', 'プロンプトキャッシュ・短いプロンプト'), ('生成の完了まで', '出力のトークン数', '最大トークン数の削減・小型モデル'), ('ツールの呼び出し', 'ツールのスパンの数', 'ツールの統合・プロンプトの見直し'), ('キューでの待ち時間', 'キューの長さと 429 の件数', '上限の引き上げ・優先順位の設定')], hi=0, d='''し TTFT（Time To First Token）は、リクエストから最初のトークンが返るまでの時間です。
し プロンプトキャッシュは、入力の先頭にある同じ部分を保存し、次から処理を省きます。最初の文字が早く返り、入力の料金も下がります。
ほ 完了までの時間は、出力のトークン数でほぼ決まります。最初の文字までの時間は、入力のトークン数に影響されます。
試 「毎回同じ長い手引きを入力に含める」「最初の文字が遅い」→ プロンプトキャッシュです。
注 平均だけを見ると、一部の利用者の遅さを見落とします。p95 と p99 も確認します。'''),
 quiz=[('RAG のアプリの応答が、時々とても遅い。API Gateway・Lambda・OpenSearch・Bedrock のどこに時間がかかっているかを、リクエストごとに確認したい。どうするか。', [('AWS X-Ray でトレースし、検索と生成を別のスパンとして記録する', '1 つのリクエストの、処理ごとの時間が分かります。'), ('CloudWatch で、サービスごとの平均の応答時間を並べて表示する', '全体の傾向が分かるだけで、1 つのリクエストの内訳は分かりません。'), ('Bedrock のモデル呼び出しのログ記録を有効にする', 'モデルの入力と出力の記録です。検索や API Gateway の時間は分かりません。'), ('CloudTrail で、API の操作の記録を確認する', 'だれが操作したかの記録で、処理の時間の内訳は分かりません。')], 'サービスをまたぐ遅延の原因は、X-Ray のトレースで特定します。'), ('トレースでは、検索 0.3 秒、最初の文字まで 6.5 秒、その後の生成 1.2 秒だった。入力は 90,000 トークンで、毎回ほぼ同じ手引きが入っている。最初の文字を早く返すには、どうするか。', [('同じ手引きの部分にプロンプトキャッシュを使い、不要な部分を減らす', '最初の文字までの時間は、入力の処理の量に大きく影響されます。'), ('出力の最大トークン数を減らす', '最初の文字が出た後の時間を短くします。その時間は、すでに 1.2 秒です。'), ('検索のインデックスを作り直す', '検索の時間を短くします。検索は、すでに 0.3 秒です。'), ('Lambda 関数の同時実行数を増やす', '同時に処理できる件数を増やします。1 件の処理時間は変わりません。')], '毎回同じ長い入力には、プロンプトキャッシュを使います。')]),

dict(skill='2.4.4',
 t='|Step Functions|で、質問の種類に合うモデルに振り分ける',
 wrong='すべての質問を大型モデルに送る',
 right='Step Functions で質問を振り分ける',
 need='質問の種類・難しさ・混雑の状況に合わせて、使うモデルを自動で選びたい',
 cmp='''
 u=client:アプリの画面 | a=apigw:全社のゲートウェイ | . | b=bedrock:大型モデル
 . | s+=sfn:質問の分類 | l=lambda:回答の生成 | m+=bedrock:小型モデル
 - u>a; a>l; l>b bad 8.1 円
 + u>a; a>s; s>l; l>b 27%; l>m 73%''',
 prob='「営業時間は？」から契約の相談まで同じ大型モデルに送ったため、73% を占める簡単な質問にも、1 件 8.1 円かかっていた',
 key='「リクエストの内容に応じて、専門のモデルに動的に振り分ける」→ Step Functions で分類してから分岐する',
 kw=('応答時間やエラーの指標を見て、送り先のモデルを変えたい', 'CloudWatch のメトリクスを使うルーティング', '固定の規則で決まる振り分けは、アプリの設定で行う'),
 d='''場 遅い処理は、トレースですぐに分かるようになりました。トレースを見ると、「営業時間は？」という質問に、大型モデルが 19 秒かけて回答していました。
場 1 週間の質問を分類すると、73% は簡単な質問でした。契約の相談も、同じ大型モデルの順番を待っています。
し Step Functions のワークフローで、小型モデルが質問の種類を判定し、Choice ステートで送り先を選びます。
し 難しい質問だけを大型モデルに送ります。1 件の平均コストは、8.1 円から 2.7 円に下がりました。
ほ Bedrock のインテリジェントプロンプトルーティングは、同じモデルファミリーの 2 つのモデルから、自動で選ぶ機能です。
試 「コンテンツに基づく動的なルーティング」→ Step Functions、「静的なルーティング」→ アプリの設定です。''',
 fig=dict(title='質問の種類を判定し、|3 つの送り先|に振り分ける', g='''
 w=cloudwatch:CloudWatch アラーム／応答時間とエラー率 | k=lambda:AWS Lambda／規則の変更 | p=appconfig:AWS AppConfig／振り分けの規則 | j=lambda:AWS Lambda／種類の判定 | m=bedrock:Amazon Bedrock／小型モデル
 a=apigw:Amazon API Gateway／全社のゲートウェイ | c=lambda:AWS Lambda／受付と送信 | . | s=sfn:AWS Step Functions／分類と分岐 | g=lambda:AWS Lambda／回答の生成
 . | . | . | f=dynamodb:Amazon DynamoDB／よくある質問の回答 | l=bedrock:Amazon Bedrock／大型モデル
 [region] *
 a>c; c>s; p>j 1 dash; s>j both; j>m 2; s>f 3; s>g 4; g>m; g>l; w>k 5; k>p''', steps=['用途や長さで決まる質問の送り先は、AWS AppConfig の規則で選びます。', '規則で決まらない質問は、小型モデルが種類を判定します。', 'よくある質問には、DynamoDB に保存した回答を返します。この場合、モデルは使いません。', '簡単な質問は小型モデル、難しい質問は大型モデルで回答を生成します。判定に迷ったら、大型モデルを使います。', '応答時間やエラー率が上がったら、アラームから Lambda 関数を実行し、規則を変更します。'], d='''し 種類を判定するモデルには、種類の名前と、確信があるかどうかだけを返させます。出力が短いので、速く安く判定できます。
ほ 用途や利用者で決まる振り分けに、モデルの判定は要りません。規則のほうが速く、結果も一定です。
試 「メトリクスに基づくルーティング」→ CloudWatch の応答時間やエラー率で、送り先を変えます。
注 Step Functions がモデルを直接呼び出すと、全文がそろってから返ります。順に表示するため、生成の関数が ConverseStream を使います。
注 簡単な質問を大型モデルに送ってもコストが増えるだけですが、難しい質問を小型モデルに送ると、誤った回答が増えます。'''),
 code=dict(title='Choice ステートで、|質問の種類|ごとに送り先を選ぶ', sec='AWS Step Functions ・ Express ワークフロー', cap='判定の結果で分岐する、Step Functions のワークフロー定義', lang='json', src='''"Judge": {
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
  "Default": "Large" }''', marks=[(9, 'Catch', '判定に失敗しても停止しません。大型モデルが回答します。'), (15, 'judge.sure', '判定に確信がない質問は、大型モデルに送ります。'), (21, 'Default', '想定していない種類の質問にも、大型モデルが回答します。')], d='''し `Judge` は種類を判定する Lambda 関数を呼び出し、`Route` は判定の結果で次のステートを選びます。
し `Catch` は、エラーが起きたときに移る先のステートを指定します。
ほ Express ワークフローは、短い処理を大量に実行するときに使い、最長 5 分です。標準ワークフローは最長 1 年で、人の承認を待つ処理に向きます。
注 判定の時間も、応答時間に加わります。判定のプロンプトは短くし、出力も数トークンに抑えます。'''),
 table=dict(title='質問を振り分ける方法を、|判断に使う情報|で選ぶ', cols=['判断に使う情報', '方法', '例'], rows=[('用途・利用者', 'アプリの設定（静的なルーティング）', 'お客様向けは速いモデル'), ('質問の種類', 'Step Functions と小型モデル', '契約の相談は専門のモデル'), ('質問の難しさ', 'インテリジェントプロンプトルーティング', '同じファミリーの 2 モデル'), ('応答時間・エラー率', 'CloudWatch のメトリクス', '混雑したら別のモデル'), ('ヘッダーなどの値', 'API Gateway のリクエスト変換', 'ヘッダーの値で送り先を変更')], hi=1, d='''し API Gateway のリクエスト変換は、ヘッダーや本文の値から、統合先に渡すリクエストを作る機能です。
ほ Bedrock のインテリジェントプロンプトルーティングは、回答の品質を予測して選びます。医療や法務などの専門のモデルへの振り分けには使えません。
試 「同じモデルファミリー」「コードを少なく」→ プロンプトルーティング、「専門のモデル」→ Step Functions です。
注 プロンプトルーティングは、英語のプロンプト向けに最適化されています。日本語で使う前に、品質を確認します。'''),
 quiz=[('医療の相談は専門のモデル、請求の質問は一般のモデルに送り、あいさつには決まった文を返したい。質問の種類は、本文を読まないと分からない。どうするか。', [('Step Functions で、小型モデルが種類を判定し、結果で送り先を分ける', '質問の内容に合わせて、リクエストごとに送り先を変えられます。'), ('Bedrock のインテリジェントプロンプトルーティングを使う', '同じモデルファミリーの 2 つのモデルから選ぶ機能です。専門のモデルや決まった文には振り分けられません。'), ('API Gateway のリクエスト変換で、ヘッダーの値から送り先を決める', 'ヘッダーの値だけで決めます。本文を読まないと分からない質問の種類は、判断できません。'), ('AWS AppConfig に、利用者ごとの送り先を設定する', '利用者ごとに送り先を決めます。同じ利用者が送る相談とあいさつを、分けられません。')], '内容に基づく動的なルーティングには、Step Functions を使います。'), ('同じ品質の 2 つのモデルを使っている。片方の応答時間が長くなったら、アプリを再デプロイせずに、もう片方の割合を自動で増やしたい。どうするか。', [('CloudWatch アラームから Lambda 関数を実行し、AWS AppConfig に保存した割合を変更する', 'アプリは新しい割合を読み取るので、再デプロイせずに、今の指標に合わせて送り先を変えられます。'), ('Step Functions で質問の種類を判定し、送り先を分ける', '質問の内容で分ける方法です。応答時間が変わっても、送り先は変わりません。'), ('割合を Lambda 関数の環境変数に保存し、担当が変更する', '人が気づいてから変更するので、応答時間の変化に間に合いません。'), ('Bedrock のインテリジェントプロンプトルーティングを使う', '回答の品質の予測で選ぶ機能です。応答時間は、選ぶ条件に入りません。')], 'メトリクスに基づくルーティングは、送り先の割合をアプリの外の設定に置きます。')])]
SERVICES = [('bedrock', 'Amazon Bedrock', 'Converse と ConverseStream による、共通の呼び出し方'),
 ('apigw', 'Amazon API Gateway', 'リクエストの検証・上限・応答ストリーミング'),
 ('lambda', 'AWS Lambda', '応答ストリーミングと、キューからの処理'),
 ('sqs', 'Amazon SQS', '長い処理の依頼の保存と、非同期の実行'),
 ('elasticache', 'Amazon ElastiCache', '切断した画面に続きを送るための保存'),
 ('xray', 'AWS X-Ray', 'リクエストの経路と、処理ごとの時間の記録'),
 ('sfn', 'AWS Step Functions', '質問の内容に基づく、モデルの振り分け'),
 ('cloudwatch', 'Amazon CloudWatch', '応答時間・429 の件数の監視')]
SOURCES = ['https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html|Bedrock：Converse API',
 'https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-request-validation.html|API Gateway：リクエストの検証',
 'https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html|Lambda：Amazon SQS のキューからの呼び出し',
 'https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html|SQS：可視性タイムアウト',
 'https://docs.aws.amazon.com/apigateway/latest/developerguide/response-transfer-mode.html|API Gateway：応答のストリーミング',
 'https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html|Lambda：応答のストリーミング',
 'https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-execution-service-websocket-limits-table.html|API Gateway：WebSocket API のクォータ',
 'https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InvokeModelWithBidirectionalStream.html|Bedrock：双方向ストリーミング',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/scaling-throughput-best-practices.html|Bedrock：スループットと再試行',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/quotas-token-burndown.html|Bedrock：トークンの上限の数え方',
 'https://docs.aws.amazon.com/boto3/latest/guide/retries.html|boto3：再試行の設定',
 'https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway-errors.html|Lambda：API Gateway からの呼び出しのエラー',
 'https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html|AWS X-Ray とは',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-routing.html|Bedrock：インテリジェントプロンプトルーティング']
