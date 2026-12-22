# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その4（タスク 2.4：モデルの API の統合）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='aip-2d', task='2.4', title='モデルの API の統合', part_title='分野2 その4', task_ja='基盤モデルの API を、アプリケーションに統合する',
 hero=('待たせ方と、', '断られ方を設計する'), hero_sub='Amazon Bedrock Runtime・Amazon API Gateway・Amazon SQS・AWS Lambda・AWS Step Functions・AWS X-Ray・Amazon CloudWatch',
 intro='全社の入口ができ、40 の係がそこを通るようになりました。次は、呼び出し方そのものです。画面は 30 秒真っ白になり、混むと全員が一斉にやり直し、簡単な質問も難しい質問も同じモデルへ行きます。このデッキでは、同期と非同期の使い分け、要求の検査、少しずつ返す方法、再試行と流量、障害のときの代わり、道筋の記録、内容での振り分けを扱います。',
 how_title='呼び出しは、|受ける・返す・守る|で組み立てる',
 how=[('1. 受ける', 'blue', 'apigw:要求|形を確かめる -> ci-split:分ける|今か、後か', ['形の悪い要求は、入口で断ります。', '長い仕事は、受け付けだけ先に返します。', '急がないものは、列に入れます。']),
      ('2. 返す', 'purple', 'bedrock:生成|できた分から -> ci-chat:画面|少しずつ', ['最初の文字を、1 秒ほどで出します。', '途中で切れたら、切れたと伝えます。', '利用者が止めたら、生成も止めます。']),
      ('3. 守る', 'green', 'ci-loop:再試行|間隔を広げて -> ci-split:代わり|別の道', ['やり直してよい失敗だけを、やり直します。', '時間切れと回数の合計を決めます。', 'どこで遅れたかを、道筋で見ます。'])],
 how_note='API Gateway の REST API は、応答のストリーミングに対応しています（最長 15 分）。リージョンのエンドポイントでは 5 分、エッジ最適化では 30 秒、何も流れないと切れます。',
 goal='最初の文字まで、31 秒から 0.9 秒に', back='7 の間違いを直した構成',
 zones=[('受ける', 'blue', 1, ['①apigw:要求の検査|形・長さ', '②sqs:後で行う分|受付番号', '⑦ci-split:振り分け|内容と混み具合']),
        ('返す', 'purple', 1, ['③ci-chat:少しずつ返す|0.9 秒', '④ci-loop:つなぎ直す|途中から', '⑦bedrock:合うモデル|3 種類']),
        ('守る', 'green', 1, ['⑤ci-loop:再試行の決まり|上限つき', '⑥xray:道筋の記録|どこで遅いか', '⑤ci-warn:流量の上限|優先つき'])],
 links=['a>d', 'b>e', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループの、モデルの呼び出しの全体図です。左から、受ける、返す、守るしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('最初の 1 文字を早く、', 'やり直しは少なく'),
 rules=[('人が待つなら、少しずつ返す', '全体の時間が同じでも、最初の文字が早ければ待てる'), ('入力の誤りは、やり直さない', '混雑だけを、間隔を広げて、回数を決めてやり直す'), ('時間切れは、内側ほど短く', '外側が先に切れると、動き続ける処理にお金を払う')],
 next='次は「分野2 その5・アプリケーションの統合と開発の道具」（タスク 2.5）',
 terms={'同期の呼び出し': '結果が返るまで、つないだまま待つ呼び方', '非同期の呼び出し': '受け付けだけを先に返し、結果を後で受け取る呼び方', 'ストリーミング': '生成できた分から、少しずつ返す方法', 'SSE': 'サーバーから画面へ、出来事を続けて送る Web の方法', 'WebSocket': '画面とサーバーが、互いに送り合えるつなぎ方', '指数バックオフ': 'やり直すたびに、待つ時間を 2 倍ほどに広げること', 'ジッター': '待つ時間に、ばらつきを付けること', 'レート制限': '決めた時間の中で受ける要求の数を、制限すること', 'フォールバック': '使えないときに、別の方法に切り替えること', 'トレース': '1 つの要求が通った道筋と、かかった時間の記録'})
CASES = [
dict(skill='2.4.1', wrong='何でも受けてモデルに渡す', right='入口で形と長さを確かめる',
 need='形の悪い要求や長すぎる要求を、モデルを呼ぶ前に断りたい',
 L=[('apigw', '何でも通す', ''), ('lambda', '毎回動く', ''), ('ci-warn', '30 万文字の貼り付け', '')], Lc=['16% がむだな呼び出し', 'エラーは 500 だけ'],
 R=[('apigw', '① 入口で検査', ''), ('ci-check', '分かる断り方', ''), ('bedrock', '正しい要求だけ', '')], Rc=['むだ 0.3%', '利用者が自分で直せる'],
 prob='入口で何も確かめずに Lambda とモデルまで通していたため、要求の 16% が空や長すぎで失敗し、理由も返していなかった',
 key='「モデルを呼ぶ前に、要求の形を検査する」→ API Gateway のリクエスト検証（JSON スキーマのモデル）',
 kw=('Python・Java など、違う言語から同じ形で呼びたい', 'AWS SDK の Converse API', '形は入口、意味は Lambda、中身の安全はガードレールで'),
 story='全社の入口は、よく働いています。記録を見ると、6 件に 1 件が失敗でした。質問の欄が空のまま送られたもの。会議の記録を 30 万文字、丸ごと貼ったもの。どれも、入口を通り、Lambda を動かし、モデルに断られ、画面には「エラーが起きました」とだけ出ます。使う人は、同じものをもう一度送りました。',
 fig=dict(title='|3 つの門|で、早く断る',
  groups=[('n', '門', 1, 0, 3, 2)],
  nodes=dict(u=('users', '画面', '', 0, 1), a=('apigw', '1. 形', 'スキーマ', 1, 1), b=('lambda', '2. 意味', '長さ・権限', 2, 1), c=('shield', '3. 安全', 'ガードレール', 3, 1), z=('bedrock', 'モデル', '', 4, 1), e1=('ci-warn', '400', '「質問が空です」', 1, 2), e2=('ci-warn', '413', '「2 万文字まで」', 2, 2), e3=('ci-chat', '断りの文', '', 3, 2), k=('ci-list', 'トークンを数える', '', 2, 0), m=('cloudwatch', '断った理由の数', '', 1, 0), s=('ci-code', '同じ形の返事', '全部の言語で', 3, 0), h=('ci-tool', '画面でも先に', '', 0, 2)),
  edges=[('u', 'a', None, ''), ('a', 'b', 1, ''), ('a', 'e1', 2, 'bad'), ('b', 'c', None, ''), ('k', 'b', None, ''), ('b', 'e2', 3, 'bad'), ('c', 'z', 4, ''), ('c', 'e3', None, 'bad'), ('m', 'a', None, 'dash'), ('h', 'u', 5, 'dash')],
  steps=['入口で、必ず要る項目と型を確かめます。Lambda も動きません。', '断るときは、何が悪いかを返します。利用者が直せます。', '長さと権限は、Lambda で確かめます。', '中身の安全を確かめてから、モデルに渡します。', '同じ決まりを、画面でも先に見せます。送る前に気づけます。']),
 code=dict(title='|要求の形|を、入口で決める', sec='Amazon API Gateway ・ OpenAPI の定義', cap='質問の長さと用途を、Lambda の前で確かめるもの', lang='yaml',
  src='''x-amazon-apigateway-request-validators:
  body: { validateRequestBody: true,
          validateRequestParameters: true }
x-amazon-apigateway-gateway-responses:
  BAD_REQUEST_BODY:
    statusCode: 400
    responseTemplates:
      application/json: |
        {"message": "形が違います",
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
          use: { type: string, enum: [ rule, order ] } } } } } }''', marks=[(2, 'validateRequestBody', '本文の検査を有効にします。書いただけの形は、有効にしないと確かめません。'), (10, 'validationError', '何が悪いかを返します。「エラー」だけにしません。'), (20, 'maxLength', '長すぎるものを、モデルに渡す前に断ります。')]),
 table=dict(title='検査を、|どこで行うか|', cols=['確かめること', '場所', '断り方'], rows=[('必ず要る項目・型・長さ', 'API Gateway', '400 と理由'), ('本人・権限', 'オーソライザー', '401・403'), ('使いすぎ', '使用量プラン', '429'), ('意味・トークンの数', 'Lambda', '413・422 と直し方'), ('有害な内容', 'Bedrock Guardrails', '決めた文')], hi=0),
 quiz=[('API Gateway の後ろの Lambda が Bedrock を呼ぶ。必須の項目のない要求が多く、Lambda の費用とエラーが増えている。コードを変えずに減らすには、どうするか。',
  [('API Gateway でモデル（JSON スキーマ）を決め、リクエストの検証を有効にする', '形の合わない要求は、Lambda を動かさずに 400 で断られます。'), ('Lambda のメモリを増やす', 'むだな呼び出しは、減りません。'), ('Bedrock の再試行を増やす', '形の誤りは、何度でも失敗します。'), ('温度を下げる', '入力の検査とは、関係しません。')]),
  ('API Gateway に JSON スキーマを書いたのに、項目の足りない要求が、そのまま Lambda に届く。原因はどれか。',
  [('リクエストの検証（バリデーター）が、メソッドで有効になっていない', 'スキーマは、検証を有効にしたメソッドで使われます。'), ('Lambda の実行時間が短い', '届くかどうかとは、関係しません。'), ('モデルの提供元が違う', 'モデルの前の、入口の問題です。'), ('スキーマは、必ず Lambda の中に書くものだ', 'API Gateway の側で、検証できます。')])]),

dict(skill='2.4.1 2.4.3', wrong='長い仕事を画面で待たせる', right='受付番号を返し、後で渡す',
 need='数分かかる要約や大量の処理を、時間切れなしで確実に終えたい',
 L=[('ci-doc', '120 ページの要約', ''), ('apigw', '29 秒で切れる', ''), ('ci-loop', '5 回押される', '')], Lc=['5 倍の費用', '結果は届かない'],
 R=[('ci-check', '② 202 と番号', ''), ('sqs', '列で順番に', ''), ('sns', 'できたら知らせる', '')], Rc=['失敗 0.2%', '画面を閉じてもよい'],
 prob='120 ページの要約を同期で待たせていたため、29 秒で切れ、利用者が何度も押して、裏では同じ処理が 5 つ動いていた',
 key='「長い処理を、時間切れなしで。混雑も受け止める」→ API Gateway → SQS → Lambda（非同期）',
 kw=('違う言語のアプリから、仕事を列に入れたい', '言語ごとの AWS SDK ＋ Amazon SQS', '列の見えない時間は、処理の時間より長くする'),
 story='入口の門で、むだな呼び出しはほとんどなくなりました。法務の人が、120 ページの契約書の要約を頼みます。画面は回り続け、29 秒で消えました。もう一度。もう一度。5 回押して、あきらめます。そのころ裏側では、5 つの要約が、だれも待っていない画面のために、最後まで書き上げられていました。',
 fig=dict(title='|番号を渡して|、できたら知らせる',
  groups=[('n', '受け付け（1 秒）', 1, 0, 1, 2), ('n', '裏側（数分）', 2, 0, 3, 2)],
  nodes=dict(u=('users', '法務の人', '', 0, 1), a=('apigw', '受け付け', '202 と番号', 1, 1), h=('ci-key', '同じ文書か', '中身の印', 1, 0), s=('dynamodb', '状態の表', '待ち・中・済み', 1, 2), q=('sqs', '列', '', 2, 1), l=('lambda', '要約', '章ごとに分ける', 3, 1), b=('bedrock', 'モデル', '', 3, 0), d=('sqs', '失敗の列', '3 回の後', 2, 2), r=('s3', '結果', '', 4, 1), n=('sns', '知らせ', 'メール・画面', 4, 0), w=('cloudwatch', '列の長さ', '待ち時間の見込み', 2, 0), x=('ci-list', '進み具合', '7 / 12 章', 3, 2)),
  edges=[('u', 'a', None, ''), ('h', 'a', 1, ''), ('a', 's', None, ''), ('a', 'q', 2, ''), ('q', 'l', 3, ''), ('l', 'b', None, ''), ('q', 'd', None, 'bad'), ('l', 'r', 4, ''), ('r', 'n', None, ''), ('l', 'x', 5, '')],
  steps=['同じ文書がもう動いていれば、同じ番号を返します。5 回押しても 1 回分です。', '1 秒で「受け付けました」と番号を返します。', '列から、自分の速さで取り出します。モデルの上限を超えません。', '終わったら知らせます。画面は閉じていてかまいません。', '章ごとの進み具合を見せます。待つ人が安心します。']),
 code=dict(title='|受け付け|は 1 秒で返す', sec='Python ・ Lambda・DynamoDB・SQS', cap='同じ仕事をまとめ、列に入れて番号を返すもの', lang='python',
  src='''def accept(event, context):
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
        pass                             # もう動いている
    return {"statusCode": 202,
            "headers": {"Location": f"/jobs/{job}"},
            "body": json.dumps({"job": job})}''', marks=[(5, 'doc_etag', '同じ人・同じ文書・同じ頼みなら、同じ番号になります。'), (11, 'not_exists', '2 回目以降は、列に入れません。費用も 1 回分です。'), (18, 'Location', '画面は、この場所で進み具合を聞けます。')], note='列に入れる前に止まると、番号だけが残ります。実際には「待ち」のまま古くなった仕事を、定期的に入れ直します。'),
 table=dict(title='呼び方を、|かかる時間|で選ぶ', cols=['かかる時間', '呼び方', '返し方'], rows=[('数秒', '同期（Converse）', 'その場で'), ('数秒〜数分・人が待つ', 'ストリーミング', '少しずつ'), ('数分・待たなくてよい', '非同期（SQS）', '番号と知らせ'), ('数時間・大量', 'バッチ推論', 'S3 にまとめて'), ('途中で人の判断', 'Step Functions', '段ごとに')], hi=2),
 quiz=[('Web のアプリから、5 分かかる文書の分析を頼む。API Gateway と Lambda の同期の呼び出しは、時間切れになる。利用者は、待たずに後で結果を見られればよい。どうするか。',
  [('要求を SQS に入れて受付番号を返し、別の Lambda が処理して結果を保存・通知する', '入口の時間切れと関係なく、確実に終えられます。'), ('画面から、29 秒ごとに同じ要求を送り直す', '同じ処理が、いくつも動きます。'), ('モデルの答えを、短くする', '分析の中身が、足りなくなります。'), ('Lambda のメモリを最大にする', 'モデルの生成の時間は、変わりません。')]),
  ('SQS から Lambda で要約を行う。処理は 4 分、列の可視性タイムアウトは 30 秒である。同じ要約が何度も作られる。どう直すか。',
  [('可視性タイムアウトを、処理の時間より十分に長くする', '処理中のメッセージがもう一度見えて、別の Lambda が動くのを防ぎます。'), ('可視性タイムアウトを 0 秒にする', 'もっと早く、二重に処理されます。'), ('Lambda の同時の数を増やす', '二重の処理が、増えます。'), ('列をもう 1 つ作る', '同じことが、起きます。')])]),

dict(skill='2.4.2', wrong='全部できてから見せる', right='できた分から、すぐ見せる',
 need='長い答えでも、待っている人にすぐ反応を返したい',
 L=[('ci-chat', '質問', ''), ('ci-warn', '31 秒、真っ白', ''), ('users', '4 割が閉じる', '')], Lc=['離脱 41%', '最後まで書いてもむだ'],
 R=[('bedrock', '③ 少しずつ生成', ''), ('apigw', '流したまま渡す', ''), ('ci-chat', '0.9 秒で始まる', '')], Rc=['離脱 7%', '読みながら待てる'],
 prob='答えが全部できてから表示していたため、画面が 31 秒真っ白になり、4 割の利用者が待たずに閉じていた',
 key='「長い生成で、利用者に早く反応を返す」→ ConverseStream と、API Gateway・Lambda の応答ストリーミング',
 kw=('要約の全部をまとめて、後ろのプログラムで使う', 'ストリーミングは不要。Converse でよい', '途中のどこか 1 か所でもためると、少しずつ出ない'),
 story='長い要約は、後で届くようになりました。では、すぐに答えがほしい質問は、どうでしょう。係の答えは、平均 31 秒かかります。モデルは、最初の 1 秒でもう書き始めています。けれども画面は、最後の 1 文字が書かれるまで、真っ白でした。4 割の人は、書き終わる前に閉じています。',
 fig=dict(title='|どこにもためず|、流したまま届ける',
  groups=[('n', '流れる道', 0, 1, 4, 1)],
  nodes=dict(b=('bedrock', 'モデル', 'ConverseStream', 0, 1), l=('lambda', 'Lambda', '応答ストリーミング', 1, 1), a=('apigw', 'API Gateway', 'STREAM', 2, 1), c=('cloudfront', 'CloudFront', 'ためない', 3, 1), u=('ci-chat', '画面', '0.9 秒で最初の文字', 4, 1), g=('shield', 'ガードレール', '少しためて調べる', 1, 0), h=('ci-doc', '出典は最後に', '', 2, 0), e=('ci-warn', '途中の失敗', '印を送る', 2, 2), s=('ci-loop', '止めるボタン', '生成も止める', 4, 2), m=('cloudwatch', '最初の文字まで', '', 0, 0), t=('ci-list', '何も流れないと', '切れる', 3, 2), k=('ci-chat', '「調べています」', '先に出す', 4, 0)),
  edges=[('m', 'b', None, 'dash'), ('b', 'l', 1, ''), ('l', 'g', 2, ''), ('l', 'a', None, ''), ('a', 'c', 3, ''), ('c', 'u', None, ''), ('a', 'e', 4, 'bad'), ('u', 's', 5, ''), ('k', 'u', None, '')],
  steps=['モデルは、できた分から文字を返します。', 'ガードレールは、少しためてから調べて流すこともできます。', '入口も、ためずに流す設定にします。1 か所でもためると、効果がなくなります。', '途中で失敗したら、その印を送ります。画面は「途中までです」と出します。', '止めるボタンを押したら、モデルの生成も止めます。むだな費用がなくなります。']),
 code=dict(title='|できた分から|、画面へ送る', sec='Node.js ・ Lambda の応答ストリーミング', cap='モデルの出力を、SSE の形で流すもの', lang='javascript',
  src='''export const handler = awslambda.streamifyResponse(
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
    } catch (e) { send("error", { message: "途中で切れました" }); }
    finally { out.end(); }
  });''', marks=[(5, 'event-stream', 'SSE の形です。画面は、届いた順に文字を足します。'), (15, 'messageStop', '終わった理由も送ります。長さの上限で切れたことが分かります。'), (19, 'error', '始めた後は、状態コードを変えられません。失敗は、流れの中で伝えます。')]),
 table=dict(title='少しずつ返す方法を、|使い方|で選ぶ', cols=['方法', '向く使い方', '注意'], rows=[('REST API ＋ 応答ストリーミング', '今の API の認証や上限を使う', 'リージョンは 5 分、無音で切れる'), ('Lambda の関数 URL', '簡単な作り', '認証と上限を別に作る'), ('WebSocket API', '互いに送り合う・割り込む', 'つないだ状態の管理'), ('AWS AppSync の Events', '多くの画面に同じ内容', '配る形'), ('ためて返す', '後ろのプログラムで使う', '人が待つなら不向き')], hi=0),
 quiz=[('チャットの答えに 25 秒かかる。モデルは早く書き始めているのに、画面には最後にまとめて出る。Lambda は ConverseStream を使っている。何が足りないか。',
  [('Lambda の応答ストリーミングと、API Gateway の応答転送モード STREAM を設定する', '途中でためる所があると、最後にまとめて出ます。全部の段で流す必要があります。'), ('Lambda の実行時間の上限を延ばす', '出始める時間は、変わりません。'), ('答えの最大の長さを、2 倍にする', 'もっと長く、待たせます。'), ('Bedrock をバッチ推論にする', '対話には、使えません。')]),
  ('モデルの出力を JSON で受け取り、プログラムで合計を計算してデータベースに書く。だれも画面で待っていない。呼び方はどれがよいか。',
  [('Converse で全部を受け取ってから処理する', '全部そろわないと使えないので、少しずつ返す利点がありません。'), ('ConverseStream で 1 文字ずつ書き込む', '途中の JSON は、読めません。'), ('WebSocket を使う', '画面がないので、必要ありません。'), ('画面を作って、少しずつ見せる', 'だれも、見ません。')])]),

dict(skill='2.4.2 2.4.3', wrong='切れたら最初から書き直す', right='届いた所から続ける',
 need='電車の中でも、切れた続きから、割り込みもできる会話にしたい',
 L=[('ci-chat', '長い答えの途中', ''), ('ci-warn', 'トンネルで切断', ''), ('ci-loop', '最初から', '')], Lc=['二重の生成 18%', '話に割り込めない'],
 R=[('ci-list', '④ 番号つきで保存', ''), ('ci-loop', '続きから送る', ''), ('ci-warn', 'すぐ止められる', '')], Rc=['二重 0.4%', '止まるまで 0.3 秒'],
 prob='つなぎが切れると最初から生成し直していたため、移動中の店員の使い方では、生成の 18% が二重の費用になっていた',
 key='「利用者とモデルが、同時に送り合う・割り込む」→ WebSocket API、または双方向のストリーミング',
 kw=('音声で自然に会話し、途中で割り込みたい', '音声対音声のモデル ＋ InvokeModelWithBidirectionalStream', '一方向に文字を流すだけなら、SSE で足りる'),
 story='最初の文字は、0.9 秒で出るようになりました。喜んだのは、売り場を歩く店員です。倉庫に入ると、電波が切れます。戻ると、答えは最初から書き直されました。言い回しも変わっています。「さっきの続きが見たいのに」。止めるボタンも、押した後、しばらく文字が増え続けました。',
 fig=dict(title='|番号をつけて置き|、続きから渡す',
  groups=[('n', '生成', 0, 0, 1, 1), ('n', '届ける', 2, 0, 3, 2)],
  nodes=dict(b=('bedrock', 'モデル', '', 0, 1), w=('ecs', '生成の担当', '画面と切り離す', 1, 1), r=('elasticache', '番号つきの列', '1, 2, 3…', 2, 1), g=('apigw', 'WebSocket', '互いに送る', 3, 1), u=('users', '店員', '倉庫で切れる', 4, 1), c=('ci-loop', '「17 の次から」', '', 4, 0), s=('ci-warn', '止める', '0.3 秒', 4, 2), k=('dynamodb', 'つなぎの表', 'だれがどこに', 3, 0), x=('ci-check', '生成を止める', '', 1, 2), d=('s3', '最後は保存', '', 2, 0), t=('ci-list', '10 分で消す', '', 2, 2), l=('ci-list', '使った分だけ払う', '', 0, 2)),
  edges=[('b', 'w', None, ''), ('w', 'r', 1, ''), ('r', 'g', 2, ''), ('g', 'u', None, ''), ('c', 'u', 3, ''), ('g', 'k', None, ''), ('u', 's', 4, ''), ('x', 'w', 5, 'bad'), ('r', 'd', None, ''), ('x', 'l', None, '')],
  steps=['生成と、画面のつなぎを切り離します。画面が切れても、生成は続きます。', '文字のかたまりに番号を付け、短い時間だけ置いておきます。', 'つなぎ直した画面は「17 の次から」と頼みます。同じ文の続きが届きます。', '止めるボタンは、逆の向きの知らせです。つないだまま、送れます。', '生成の担当が、モデルの流れを閉じます。そこまでの分だけで済みます。']),
 code=dict(title='|続きから渡す|', sec='Python ・ Amazon ElastiCache（Valkey）のストリーム', cap='番号つきで置き、切れた所の次から読むもの', lang='python',
  src='''def produce(job, request):               # 生成の担当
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
        r["stream"].close()              # モデルの流れを閉じる
        kv.expire(key, 600)

def resume(job, last="0"):               # つなぎ直した画面
    while True:
        for _, rows in kv.xread({f"out:{job}": last}, block=5000):
            for last, f in rows:
                yield last, f            # 番号も一緒に送る''', marks=[(6, 'stop', '止める印を、かたまりごとに見ます。すぐに止まります。'), (14, 'close', '流れを閉じます。閉じないと、生成が続くことがあります。'), (19, 'last', '画面が最後に受け取った番号です。その次から渡します。')]),
 table=dict(title='会話のつなぎ方を、|やり取りの形|で選ぶ', cols=['形', 'つなぎ方', '例'], rows=[('一方向に、少しずつ', 'SSE（応答ストリーミング）', '文字の答え'), ('互いに・割り込む', 'WebSocket API', '共同の編集・止める'), ('声と声', '双方向のストリーミング', '電話の係'), ('切れても続ける', '番号つきの保存', '移動中の画面'), ('後で受け取る', '非同期と知らせ', '長い要約')], hi=1),
 quiz=[('声で話す係を作る。利用者が話している途中でも聞き取り、答えの途中で割り込めるようにしたい。どうするか。',
  [('音声に対応したモデルを、双方向のストリーミングの API で使う', '聞くことと話すことを同時に行え、割り込みに反応できます。'), ('録音が終わってから、Converse を 1 回呼ぶ', '話し終わるまで反応できず、割り込めません。'), ('バッチ推論で処理する', '会話には、使えません。'), ('答えを、全部作ってから再生する', '待ち時間が長く、割り込めません。')]),
  ('利用者が「止める」を押すと、画面の文字は止まるが、モデルの費用は最後まで生成した分がかかっている。どう直すか。',
  [('止める知らせを生成の側に届け、モデルのストリームを閉じる', '画面だけでなく、生成そのものを止める必要があります。'), ('画面の文字を消す', '生成は、続いています。'), ('最大の長さを 2 倍にする', '費用が、もっと増えます。'), ('再試行を増やす', '関係しません。')])]),

dict(skill='2.4.3', wrong='失敗したらすぐ全員で再試行', right='間隔を広げ、上限を決める',
 need='混んだときに、やり直しで混雑を広げず、大事な要求を通したい',
 L=[('ci-warn', '混雑', '1 分'), ('ci-loop', '4 段で 3 回ずつ', ''), ('ci-warn', '81 倍の要求', '')], Lc=['1 分の混雑が 47 分に', '全部の係が停止'],
 R=[('ci-list', '⑤ 失敗の種類', ''), ('ci-loop', '1 か所で、間隔を', ''), ('ci-split', '優先の順', '')], Rc=['回復まで 2 分', '客の分は通る'],
 prob='画面・入口・Lambda・SDK の 4 段がそれぞれ 3 回ずつやり直したため、1 回の頼みが最大 81 回になり、混雑が 47 分続いた',
 key='「ThrottlingException への正しい対応」→ 指数バックオフ＋ジッターを、AWS SDK の設定で',
 kw=('利用者やチームごとに、要求の数を制限したい', 'API Gateway の使用量プランとスロットリング', '429 は自分の上限、503 は相手の混雑。403 と 400 はやり直さない'),
 story='続きから読めるようになり、店員は倉庫でも使っています。年末の月曜、9 時。モデルが 1 分だけ混みました。SDK が 3 回やり直します。Lambda も、入口も、画面も、3 回ずつ。1 つの頼みが 81 になりました。1 分で終わるはずの混雑は、9 時 47 分まで続きます。押し寄せていたのは、自分たちでした。',
 fig=dict(title='|やり直してよいか|を、先に見分ける',
  groups=[('n', '1 か所だけで行う', 1, 0, 3, 2)],
  nodes=dict(q=('ci-agent', '係の要求', '優先の札つき', 0, 1), l=('ci-list', '流量の上限', '用途ごと', 1, 1), c=('bedrock', 'モデルを呼ぶ', '', 2, 1), a=('ci-warn', '400・403', 'やり直さない', 2, 0), b=('ci-loop', '429・503', '1・2・4 秒 ± ばらつき', 3, 1), t=('ci-list', '合計の時間', '20 秒まで', 3, 0), x=('ci-warn', '続くなら遮断', '30 秒休む', 3, 2), f=('ci-split', '代わりの道', '別リージョン', 4, 2), z=('ci-check', '返す', '', 4, 1), d=('sqs', '急がない分は後へ', '', 1, 2), u=('users', '「混んでいます」', '', 4, 0), k=('ci-list', '最大の長さを絞る', '', 1, 0)),
  edges=[('q', 'l', None, ''), ('l', 'c', 1, ''), ('l', 'd', 2, ''), ('k', 'l', None, ''), ('c', 'a', 3, 'bad'), ('c', 'b', 4, ''), ('t', 'b', None, ''), ('b', 'z', None, ''), ('b', 'x', None, 'bad'), ('x', 'f', 5, '')],
  steps=['自分の側で流量を抑えます。上限に当たる前に、並んで待ちます。', '混んだら、急がない用途を後に回します。', '入力や権限の誤りは、すぐに返します。何度やっても同じです。', '混雑だけを、間隔を広げ、ばらつきを付けてやり直します。1 か所だけで行います。', '続くなら、しばらく呼ばず、別のリージョンやモデルに切り替えます。']),
 code=dict(title='|やり直しの決まり|を、1 か所に', sec='Python ・ AWS SDK（boto3）の設定', cap='回数と時間の合計を決め、続く混雑は代わりへ渡すもの', lang='python',
  src='''from botocore.config import Config
from botocore.exceptions import ClientError, ReadTimeoutError

brt = boto3.client("bedrock-runtime", config=Config(
    connect_timeout=2, read_timeout=15,
    retries={"mode": "standard", "total_max_attempts": 3}))
BUSY = {"ThrottlingException", "ServiceUnavailableException",
        "ModelNotReadyException", "InternalServerException"}

def ask(req, context):
    if context.get_remaining_time_in_millis() < 20_000:
        raise Busy("残りの時間が足りません")
    try:
        return brt.converse(**req)
    except ReadTimeoutError:
        return ask_other_region(req)
    except ClientError as e:
        code = e.response["Error"]["Code"]
        if code in BUSY:
            return ask_other_region(req)   # 1 回だけ
        raise                              # 400・403 はそのまま''', marks=[(6, '3', '最初の 1 回を入れて 3 回です。間隔とばらつきは、SDK が付けます。'), (11, 'remaining', '残り時間を見ます。途中で切れる仕事を、始めません。'), (21, 'raise', '入力や権限の誤りは、やり直しません。')], note='画面・入口・Lambda の側の再試行は、止めておきます。モデルの最大の時間より読み取りの時間切れを短くすると、二重の生成になることもあります。'),
 table=dict(title='失敗の種類と、|正しい対応|', cols=['失敗', '意味', '対応'], rows=[('429 Throttling', '自分の上限に達した', '間隔を広げる・上限の引き上げ'), ('503', '相手が混んでいる', '間隔を広げる・別リージョン'), ('400 Validation', '入力の形が違う', '直す。やり直さない'), ('403 AccessDenied', '権限がない', '権限を直す'), ('読み取りの時間切れ', '生成が長い', '長さを絞る・ストリーミング')], hi=0),
 quiz=[('Lambda から Bedrock を呼ぶと、混む時間に ThrottlingException が出る。コードは、失敗するとすぐに 10 回くり返している。どう直すか。',
  [('AWS SDK の再試行で、指数バックオフとジッターを使い、回数の上限を決める', '待つ時間を広げてばらつかせるので、混雑を広げません。'), ('くり返しを 100 回にする', '混雑が、もっとひどくなります。'), ('失敗を無視して、空の答えを返す', '利用者に、答えが届きません。'), ('待つ時間を、全員ちょうど 1 秒にする', '全員が、同時に戻ってきます。')]),
  ('Bedrock の利用量は上限の 3 割なのに、429 が出る。答えは平均 200 トークンだが、maxTokens は 32,000 にしている。最初に直すのはどれか。',
  [('maxTokens を、実際に要る長さ（例：600）に下げる', '上限の計算では、受け付けのときに maxTokens の分を見込みで確保することがあります。'), ('上限の引き上げだけを申請する', 'むだな確保が、残ります。'), ('モデルを、大きくする', '上限の計算は、変わりません。'), ('要求を、2 回ずつ送る', '使う量が、増えます。')])]),

dict(skill='2.4.3 2.5.6', wrong='「遅い」としか分からない', right='道筋の記録で遅い所を見る',
 need='どの段で遅れたか、失敗したかを、1 つの要求ごとに知りたい',
 L=[('users', '「遅い」の声', ''), ('logs', '7 つのログを探す', ''), ('ci-warn', '時刻で照らし合わせ', '')], Lc=['原因まで 3 日', '犯人はモデルと思い込み'],
 R=[('xray', '⑥ 1 本の道筋', ''), ('ci-search', '検索が 8 秒', ''), ('cloudwatch', '段ごとの数字', '')], Rc=['原因まで 6 分', '直したのは索引'],
 prob='段ごとのログがばらばらで、遅い要求の原因を 3 日探し、モデルを替えたが、本当に遅かったのは検索の 8 秒だった',
 key='「サービスをまたいで、要求の道筋と遅れを見る」→ AWS X-Ray（OpenTelemetry で計測）',
 kw=('モデルの入力と出力の中身も、後で調べたい', 'Bedrock のモデル呼び出しのログ', '番号を最後まで運ぶ。本文の記録は、個人情報を伏せてから'),
 story='混雑は、すぐに収まるようになりました。火曜、「今日は遅い」という声が続きます。担当は、モデルが遅いに違いないと考え、速いモデルに替えました。変わりません。7 つのログを時刻で並べ、3 日後、見つけます。モデルは 2 秒。その前の検索が、8 秒待っていました。月曜に、索引の設定を変えた人がいたのです。',
 fig=dict(title='|1 つの番号|で、全部の段をつなぐ',
  groups=[('n', '1 つの要求（11.2 秒）', 0, 1, 4, 1)],
  nodes=dict(a=('apigw', '入口', '0.1 秒', 0, 1), l=('lambda', '準備', '0.4 秒', 1, 1), s=('ci-search', '検索', '8.3 秒', 2, 1), b=('bedrock', 'モデル', '最初の文字 0.8 秒', 3, 1), t=('ci-tool', '後処理', '0.3 秒', 4, 1), x=('xray', '1 本の道筋', '番号 1-67…', 2, 0), p=('ci-list', '札', '係・モデル・版', 1, 0), m=('cloudwatch', '段ごとの 95% 点', '', 3, 0), al=('sns', '検索が 2 秒超え', '', 4, 0), sm=('ci-list', '一部だけ記録', '遅い・失敗は全部', 0, 2), lg=('logs', '同じ番号のログ', '', 2, 2), u=('ci-list', 'トークンの数', '', 3, 2)),
  edges=[('a', 'l', None, ''), ('l', 's', 1, ''), ('s', 'b', None, ''), ('b', 't', None, ''), ('p', 'x', 2, ''), ('s', 'x', None, ''), ('x', 'm', 3, ''), ('m', 'al', 4, ''), ('s', 'lg', 5, ''), ('b', 'u', None, '')],
  steps=['入口で付けた番号を、最後の段まで運びます。', '係・モデル・指示の版を、札にして付けます。後で絞り込めます。', '段ごとの、遅いほうの 5% の時間を見ます。平均では隠れます。', '検索が 2 秒を超えたら、知らせます。', '道筋からログへ、同じ番号で飛びます。時刻で照らし合わせません。']),
 code=dict(title='|段と札|を付けて、記録する', sec='Python ・ OpenTelemetry（AWS Distro）', cap='検索と生成を別の段にし、最初の文字までの時間も残すもの', lang='python',
  src='''from opentelemetry import trace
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
            yield ev''', marks=[(5, 'search', '検索を、生成とは別の段にします。どちらが遅いかが、すぐ分かります。'), (12, 'version', '指示の版を付けます。版を替えた日からの変化が見えます。'), (17, 'ttft', '最初の文字までの時間です。利用者の体感に、いちばん近い数字です。')], note='質問の本文は、札に入れません。個人情報が、広い範囲に残るためです。'),
 table=dict(title='遅いときに、|どの数字で見分けるか|', cols=['遅い所', '見る数字', '直し方'], rows=[('検索', '検索の段の時間', '索引・件数・絞り込み'), ('最初の文字まで', '入力のトークン・TTFT', 'キャッシュ・短い指示'), ('書き終わるまで', '出力のトークン', '長さを絞る・小さいモデル'), ('手数が多い', '道具の段の数', '道具と計画を直す'), ('待ち行列', '断られた数・列の長さ', '上限・優先の順')], hi=0),
 quiz=[('RAG のアプリの応答が、時々とても遅い。API Gateway・Lambda・OpenSearch・Bedrock のどこで遅れているかを、要求ごとに見たい。どうするか。',
  [('AWS X-Ray でトレースし、検索と生成を別の区間として記録する', '1 つの要求の、段ごとの時間が分かります。'), ('Bedrock のモデルを、速いものに替える', '遅い所を、まだ確かめていません。'), ('CloudTrail で、操作の記録を見る', 'だれが操作したかの記録で、遅れの内訳は分かりません。'), ('Lambda のメモリを、最大にする', '原因が分からないまま、費用が増えます。')]),
  ('トレースでは、検索 0.3 秒、最初の文字まで 6.5 秒、その後の生成 1.2 秒だった。入力は 90,000 トークンで、毎回ほぼ同じ手引きが入っている。どう直すか。',
  [('同じ手引きの部分にプロンプトキャッシュを使い、要らない部分を減らす', '最初の文字までの時間は、入力の処理が大きく効きます。'), ('出力の最大の長さを減らす', '出力は、もう 1.2 秒です。'), ('検索の索引を作り直す', '検索は、0.3 秒です。'), ('Lambda の同時の数を増やす', '1 件の中の時間は、変わりません。')])]),

dict(skill='2.4.4', wrong='全部を同じモデルに送る', right='内容と混み具合で振り分ける',
 need='質問の種類・難しさ・混み具合に合わせて、行き先を変えたい',
 L=[('ci-chat', 'あいさつも難問も', ''), ('bedrock', '同じ大きなモデル', ''), ('ci-warn', '混むと全部遅い', '')], Lc=['73% は簡単な質問', '1 件 8.1 円'],
 R=[('ci-split', '⑦ 種類で分ける', ''), ('cloudwatch', '混み具合も見る', ''), ('ci-check', '3 つの行き先', '')], Rc=['1 件 2.0 円', '質の点は同じ'],
 prob='「営業時間は」から契約の相談まで同じ大きなモデルに送り、73% の簡単な質問にも 1 件 8.1 円を払っていた',
 key='「要求の内容で、専門のモデルに動的に振り分け」→ Step Functions（または Lambda）で分類してから分岐',
 kw=('今の待ち時間やエラーの数字を見て、行き先を変える', 'CloudWatch の指標を使う振り分け', '決まりで分けられるものは、モデルを使わず設定で'),
 story='遅い所は、すぐ分かるようになりました。道筋の記録を並べると、別のことに気づきます。「営業時間は？」という質問に、考える設定の大きなモデルが、19 秒かけて答えていました。同じ週、契約の複雑な相談も、同じモデルに並んでいます。100 件のうち 73 件は、だれでも答えられる質問でした。',
 fig=dict(title='|決まり → 小さい判定 → 今の数字|の順に',
  groups=[('n', '振り分け', 1, 0, 2, 2), ('n', '行き先', 3, 0, 3, 2)],
  nodes=dict(q=('ci-chat', '質問', '', 0, 1), r=('appconfig', '1. 決まり', '用途・長さ', 1, 1), c=('bedrock', '2. 種類を判定', '小さいモデル', 2, 1), n=('cloudwatch', '3. 今の数字', '混み・失敗', 2, 0), f=('dynamodb', 'よくある質問', 'モデルなし', 3, 0), s=('bedrock', '小さいモデル', '41%', 3, 1), l=('bedrock', '大きいモデル', '27%', 3, 2), z=('ci-check', '答え', '', 4, 1), up=('ci-loop', '合わなければ上へ', '', 4, 2), g=('ci-search', '毎週 200 件', '分け方の採点', 1, 2), d=('ci-list', '迷ったら大きい方', '', 2, 2), y=('ci-list', '1 件 2.0 円', '', 4, 0)),
  edges=[('q', 'r', 1, ''), ('r', 'c', 2, ''), ('n', 'c', 3, ''), ('c', 'f', None, ''), ('c', 's', None, ''), ('c', 'l', None, ''), ('s', 'z', None, ''), ('l', 'up', None, ''), ('c', 'd', 4, ''), ('g', 'r', 5, '')],
  steps=['用途や長さで決まるものは、設定の決まりだけで分けます。いちばん速く、確かです。', '残りは、小さなモデルが種類を判定します。', '行き先が混んでいれば、同じ力の別のモデルに替えます。', '迷ったら、大きいほうに送ります。間違えたときの損を小さくします。', '分け方そのものを、毎週 200 件で採点します。']),
 code=dict(title='|種類で分ける|流れ', sec='AWS Step Functions ・ Express ワークフロー', cap='小さなモデルの判定で、行き先を変えるもの', lang='json',
  src='''"Judge": {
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
  "Default": "Large" }''', marks=[(10, 'Large', '判定が失敗しても、止まりません。大きなモデルが答えます。'), (15, 'sure', '迷った質問は、大きいほうに送ります。'), (21, 'Default', '知らない種類が出ても、行き先があります。')]),
 table=dict(title='振り分け方を、|手がかり|で選ぶ', cols=['手がかり', '方法', '例'], rows=[('用途・利用者', '設定の決まり（固定）', '客は速いモデル'), ('質問の種類', '小さなモデルの判定', '契約は専門のモデル'), ('質問の難しさ（同じ系列の 2 つ）', 'Bedrock のプロンプトルーティング', '英語の質問'), ('今の混み具合・失敗', 'CloudWatch の数字', '別のモデルへ'), ('要求の形', 'API Gateway の変換', '見出しの値で分ける')], hi=1),
 quiz=[('医療の相談、請求の質問、あいさつを、それぞれ専門のモデル・一般のモデル・決まった返事に送りたい。種類は文を読まないと分からない。どうするか。',
  [('Step Functions などで、小さなモデルが種類を判定し、結果で行き先を分ける', '内容に合わせて、要求ごとに行き先を変えられます。'), ('曜日ごとに、モデルを変える', '内容と、関係しません。'), ('全部を、医療の専門のモデルに送る', '簡単な質問にも、費用と時間がかかります。'), ('利用者に、モデルの名前を選ばせる', '違いが分からず、間違えます。')]),
  ('2 つの同じ力のモデルを使う。片方の待ち時間が長くなったら、自動でもう片方に多く送りたい。アプリの公開はしたくない。どうするか。',
  [('CloudWatch の待ち時間の指標を見て、外の設定（AppConfig など）の割合を変え、振り分けがそれを読む', '今の数字に合わせて、公開なしで行き先を変えられます。'), ('毎朝、担当が手でコードを直す', '昼の変化に、間に合いません。'), ('いつも半分ずつに固定する', '遅いほうに、半分が残ります。'), ('遅いほうの再試行を増やす', 'もっと混みます。')])])]
SERVICES = [('bedrock', 'Bedrock Runtime（Converse）', '同じ形で、どのモデルも呼ぶ'), ('apigw', 'Amazon API Gateway', '要求の検査・上限・ストリーミング'), ('lambda', 'AWS Lambda', '応答ストリーミングと、振り分け'), ('sqs', 'Amazon SQS', '長い仕事を、後で確実に'), ('sfn', 'AWS Step Functions', '内容での動的な振り分け'), ('elasticache', 'Amazon ElastiCache', '続きから渡すための置き場'), ('xray', 'AWS X-Ray', '要求の道筋と、段ごとの時間'), ('cloudwatch', 'Amazon CloudWatch', '混み具合と、最初の文字まで')]
SOURCES = [D + x for x in ('bedrock/latest/userguide/conversation-inference.html|Bedrock：Converse API', 'apigateway/latest/developerguide/api-gateway-method-request-validation.html|API Gateway：リクエストの検証', 'apigateway/latest/developerguide/response-transfer-mode.html|API Gateway：応答のストリーミング', 'lambda/latest/dg/configuration-response-streaming.html|Lambda：応答のストリーミング', 'AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html|SQS：可視性タイムアウト', 'bedrock/latest/userguide/scaling-throughput-best-practices.html|Bedrock：流量と再試行', 'bedrock/latest/userguide/quotas-token-burndown.html|Bedrock：トークンの上限の数え方', 'boto3/latest/guide/retries.html|boto3：再試行の設定', 'xray/latest/devguide/aws-xray.html|AWS X-Ray とは', 'bedrock/latest/APIReference/API_runtime_InvokeModelWithBidirectionalStream.html|Bedrock：双方向のストリーミング')]
