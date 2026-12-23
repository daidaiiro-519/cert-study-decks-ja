# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その5（タスク 2.5：アプリケーションの統合と開発の道具）の原稿。"""
META = dict(gl_per=10,
 id='aip-2e',
 task='2.5',
 title='アプリケーションの統合と開発の道具',
 part_title='分野2 その5',
 task_ja='アプリケーションの統合のパターンと、開発の道具を使う',
 hero=('使う人にも、', '作る人にも使いやすく'),
 hero_sub='AWS Amplify・Amazon Bedrock Flows・Strands Agents・AWS Step Functions・Kiro・CloudWatch Logs Insights',
 intro='40 のアプリは安定しましたが、使う部門は 12 だけです。画面・ノーコード・業務システム・開発ツールを整え、31 の部門に広げる方法を、7 つのケースで学びます。',
 how_title='アプリの統合は、|API と画面 → 業務の処理 → 開発と運用|の順に設計する',
 how=[('1. API と画面', 'blue', 'amplify:AWS Amplify|会話の画面 -> bedrock:Amazon Bedrock|回答と終了の理由', ['回答が途中で切れていないかを確認します。', '会話の画面は、AI 用のコンポーネントで作ります。', '別のチームには、OpenAPI の定義を渡します。']), ('2. 業務の処理', 'purple', 'sfn:Step Functions|手順の管理 -> lambda:AWS Lambda|計算と照合', ['企画の担当は、ノードをつないでフローを作ります。', '読み取りはモデル、計算は Lambda で行います。', '照合で合わない請求書は、担当が確認します。']), ('3. 開発と運用', 'green', 'kiro:Kiro|規約に沿うコード -> codepipeline:CodePipeline|7 つの検査', ['生成するコードに、社内の規約を適用します。', '手順が決まった処理は、プロンプトチェーンにします。', '保存したクエリで、原因を絞り込みます。'])],
 goal='生成 AI を使う部門が、12 から 31 に増えた構成',
 back='7 つの間違いを直した構成',
 closing=('計算は Lambda で行い、', '文章はモデルが作成する'),
 rules=[('stopReason を確認して、回答を返す', '200 の応答でも、途中で切れていることがある'), ('会員向けの画面は、AWS Amplify で作る', '社員が社内のデータに質問するなら、AWS Quick'), ('決まった手順は、プロンプトチェーンにする', '次の手順が結果で変わるなら、エージェントにする')],
 next='次は「分野3 その1・入力と出力の安全」（タスク 3.1）',
 terms={'stopReason': '生成が終わった理由を示す、Converse API の応答の項目', '最大トークン数': '1 回の応答で生成するトークン数の上限（maxTokens）', 'コンテキストウィンドウ': 'モデルが 1 回に扱える、入力と出力のトークン数の上限', 'AppSync': 'GraphQL の API を作り、データの変更を画面にリアルタイムで通知するサービス', 'OpenAPI': 'API のパス・リクエスト・応答の形式を記述する、標準の仕様', 'モック': '開発やテストで、本物の代わりに決まった応答を返すもの', 'Bedrock Flows': 'プロンプトや条件などのノードを画面でつなぐ、ノーコードの機能', 'Quick Flows': 'AWS Quick の機能。社員が、自分の定型作業を自動化するフローを作る', 'スキーマレジストリ': 'Amazon EventBridge の機能。イベントの形式（スキーマ）を保存して共有する', 'ノード': 'フローの中の 1 つの処理。プロンプト・条件・Lambda 関数など', 'エイリアス': '公開するバージョンを指す名前。切り替えても、呼び出す側の変更は不要', 'ブループリント': 'Bedrock Data Automation で、取り出す項目と形式を定義する設定', '信頼度': '抽出した値が正しい可能性を示す数値', 'スペック': 'Kiro で、要件・設計・タスクを順に決めてからコードを作る方法', 'ステアリング': '社内の規約などを Kiro に伝える、Markdown のファイル', 'フック': 'ファイルの保存などをきっかけに、Kiro が自動で実行する処理', 'プロンプトチェーン': '処理を小さな手順に分け、前の出力を次のプロンプトに渡す設計', 'requestMetadata': 'モデル呼び出しのログに残せる、アプリの名前などの情報', 'Step Functions': 'AWS Step Functions。複数の処理の順番・分岐・再試行・待機を、ワークフローとして管理するサービス', 'ゲートウェイ': '全アプリのモデルの呼び出しを受け、認証・上限・記録をまとめて管理する API（タスク 2.3 で作成）', 'リファクタリング': '動作を変えずに、コードの構造を整理すること', 'ルーティング': '入力を分類し、合う処理や専門のエージェントに渡す設計', 'AWS Agent Squad': '会話を分類し、専門のエージェントに渡すオープンソースのフレームワーク', 'AWS Transform custom': '多くのリポジトリのコードに、同じ変換を繰り返し適用する機能', 'AWS assistant': 'コンソールで、質問への回答やエラーの診断を行う AI アシスタント（コンソールの旧 Amazon Q Developer）', 'Strands Agents': 'AWS が公開している、エージェントを作るオープンソースの SDK', 'Bedrock Data Automation': '文書・画像・音声・動画から、決めた項目や要約を取り出す Amazon Bedrock の機能', 'Textract': 'Amazon Textract。文書の画像から、文字・表・フォームの項目を抽出するサービス', 'S3': 'Amazon S3。データをオブジェクトとして保存するストレージサービス', 'DynamoDB': 'Amazon DynamoDB。キーを指定して、データをすばやく読み書きする NoSQL データベース', 'Lambda': 'AWS Lambda。サーバーを管理せずに、コードを実行するサービス', 'Lambda 関数': 'AWS Lambda で実行するコード。イベントや API の呼び出しで起動する', 'API Gateway': 'Amazon API Gateway。API を公開し、認証・検証・上限の管理を行うサービス', 'EventBridge': 'Amazon EventBridge。イベントを受け取り、ルールに合う宛先に送るサービス', 'RDS': 'Amazon RDS。マネージドのリレーショナルデータベースのサービス', 'Athena': 'Amazon Athena。S3 のデータを、標準の SQL で分析するサーバーレスのクエリサービス', 'IAM': 'AWS Identity and Access Management。AWS のリソースへのアクセスを、認証と認可で制御するサービス', 'CloudTrail': 'AWS CloudTrail。だれが・いつ・どの API を呼び出したかを記録するサービス', 'CloudWatch Logs': 'アプリケーションや AWS のサービスのログを、保存して検索する CloudWatch の機能', 'CloudWatch Logs Insights': 'CloudWatch Logs のログを、クエリで検索・集計する機能', 'Logs Insights': 'CloudWatch Logs Insights。CloudWatch Logs のログを、クエリで検索・集計する機能', 'アラーム': 'CloudWatch で、メトリクスがしきい値を超えると状態が変わり、通知などの操作を実行する機能', '証跡': 'CloudTrail のイベントを、S3 バケットなどに継続して配信する設定', 'コンソール': 'AWS マネジメントコンソール。ブラウザで AWS を操作する画面', 'Converse': 'Bedrock で、どのモデルも同じ形式で呼び出せる、会話用の API', 'InvokeModel': 'Bedrock で、基盤モデルを呼び出す API。リクエストの形式は、モデルごとに違う', 'FM': '基盤モデル（Foundation Model）の略。大量のデータで事前に学習し、多くの用途に使えるモデル', '基盤モデル': '大量のデータで事前に学習し、多くの用途に使える AI のモデル', 'guardrail_intervened': 'ガードレールが介入したことを示す、stopReason の値', 'ストリーミング': '生成した部分から、順に返す方法', 'InvocationThrottles': 'Amazon Bedrock のメトリクス。スロットリングされたリクエストの数', 'スロットリング': '上限を超えたリクエストを、一時的に拒否すること', '429': '上限を超えたリクエストに返す、HTTP のステータスコード（Too Many Requests）', 'クォータ': 'アカウントやリージョンごとに決まっている、リソースの数やリクエストの上限', 'ステータスコード': 'HTTP の応答の結果を示す、3 桁の番号。200 は成功を示す', 'リクエスト': 'クライアントがサービスに送る、処理の依頼', '再試行': '失敗した処理を、もう一度実行すること', 'ステートマシン': 'Step Functions で、ステートの順番と条件を定義したもの。JSON 形式の Amazon States Language で書く', 'ステート': 'ステートマシンの 1 つのステップ。Task・Choice・Parallel などの種類がある', 'タスクトークン': '待機中のタスクに Step Functions が発行する文字列。結果と一緒に返すと、次に進む', 'イベント': 'システムで起きた変化や操作を知らせるデータ', 'クエリ': 'データを検索・集計するための問い合わせの文', '正規表現': '一致させたい文字の並びを、記号で表す書き方', '単体テスト': '関数などの小さな単位ごとに、動作を確認するテスト', 'Git': 'ファイルの変更の履歴を管理する、バージョン管理システム', 'リポジトリ': 'Git で、ファイルと変更の履歴を保存する場所', 'オープンソース': 'ソースコードが公開され、ライセンスの条件に従って自由に使えるソフトウェア', 'SaaS': 'インターネット経由で利用する、ソフトウェアのサービス', 'メタデータ': 'モデルの呼び出しに付ける、アプリの名前やプロンプトのバージョンなどの情報'},
 d_how='''章 タスク 2.5 で問われるのは、API・利用者の画面・業務システム・開発ツール・設計パターン・調査の 6 つです。
章 共通する考え方は「読み取りと文章はモデル、計算と手順の管理はプログラム」です。
読 左の列から順に検討します。右の列は、作る人と使う部門が増えてから効果が出ます。''',
 d_task='''章 生成 AI 用の API・会話の画面・ノーコードのフローを、用途に合わせて選びます。
章 CRM や文書の処理に生成 AI を組み込み、判断をどこで行うかを決めます。
章 Kiro などの開発ツールと、エージェントの設計パターンを選び分けます。
読 ケース 1・2 が「API と画面」、3・4 が「業務の処理」、5〜7 が「開発と運用」です。''',
 goal_g='''
 u=client:会員の画面／買い物の相談 | m=amplify:AWS Amplify／会話の画面と API#2 | . | b=bedrock:Amazon Bedrock／基盤モデル | q=logs:CloudWatch Logs Insights／保存したクエリ#7
 e=users:企画の担当 | f=bedrock:Amazon Bedrock Flows／案内文のフロー#3 | g=apigw:Amazon API Gateway／全社のゲートウェイ | c=lambda:AWS Lambda／終了の理由を確認#1 | x=xray:AWS X-Ray／処理ごとのトレース#7
 k=kiro:Kiro／規約に沿うコード#5 | p=codepipeline:AWS CodePipeline／7 つの検査#5 | t=sfn:AWS Step Functions／商品の案内#6 | . | .
 h=users:経理の担当／不一致を確認 | w=ecs:Amazon ECS／確認の画面#4 | n=sfn:AWS Step Functions／請求書の照合#4 | r=bedrock:Amazon Bedrock Data Automation／請求書の読み取り#4 | .
 [dc 開発者の PC] k [region 東京リージョン] m b q f g c x p t [region フランクフルトリージョン] w n r
 u>m; m>b; e>f; f>b; t>g; g>c; c>b; b>q; c>x dash; k>p; p>f dash; p>t dash; p>n dash; n>r both; h>w both; w>n both''',
 d_goal='''章 会員・企画・経理・開発が使う機能は、どれも同じ 7 つの検査に合格してから公開されます。
章 計算・照合・手順の管理は、Lambda と Step Functions が行います。モデルは、読み取りと文章の作成に使います。
読 左の列が使う人と開発者の PC、右の列が不具合の調査です。「ケース1」などのラベルは、その部分を直したケースです。
読 CodePipeline から出る点線は、検査に合格したフローとコードの公開です。会員の画面も、同じ検査を通します。
読 下の段は、欧州の子会社の請求書の処理です。フランクフルトリージョンで動かし、合わない分を経理の担当が確認します。''',
 d_back='''章 7 つのケースで直した設計を、1 つの構成図で振り返ります。ケース 1 から順に、間違いと正しい設計を言えるかを確かめてください。
章 モデルを呼び出す経路は 3 つです。会員の画面は Amplify、案内文は Bedrock Flows、商品の案内は全社のゲートウェイから呼び出します。
読 図の上半分が回答を作る処理、下半分が開発・公開と、請求書の処理です。
読 不具合は、右の列の X-Ray で失敗した処理を特定し、Logs Insights で本文を確認します。''',
 no=['Agents', 'Automation', 'Transform', 'シーケンス', 'ドラフト', '環境', '調査', 'バージョン', 'タスク', '分類', 'Flows', 'メッセージ', 'ガバナンス', 'コンプライアンス', 'トラブルシューティング', '機械学習', 'UI', 'ワークロード', 'リソース'],
 names={'CountTokens API': ('モデルを呼び出す前に、入力のトークン数を数える Bedrock の API。料金はかからない', 'https://docs.aws.amazon.com/bedrock/latest/userguide/count-tokens.html')})
CASES = [
dict(skill='2.5.1',
 t='|CountTokens と stopReason|で、回答の途切れを防ぐ',
 wrong='途切れた回答を成功として返す',
 right='stopReason を確認してから返す',
 need='長い入力と、途中で終わった回答を正しく扱う API にしたい',
 cmp='''
 b=bedrock:基盤モデル | l=lambda:回答の API | a=ecs:案内の配信
 . | c+=bedrock:CountTokens API／入力の長さを確認 | .
 . | . | s=users:38 店の担当
 - b>l 最大トークン数で終了; l>a bad 200 で返す; a>s bad 途中までの文
 + b>l both 続きを生成; l>c both; l>a 終了の理由も返す; a>s 全文だけ''',
 prob='最大トークン数で途切れた回答を、API が 200 で返していた。店舗向けの案内が、文の途中で終わったまま 38 店に届いた',
 key='「回答が文の途中で終わる」「エラーは出ていない」→ 応答の stopReason が max_tokens かを確認する',
 kw=('大きなモデルの応答を待つ間に、SDK がタイムアウトする', 'SDK の読み取りタイムアウトを延ばす', 'boto3 の既定は 60 秒。延ばさずに再試行すると、同じ生成を繰り返す'),
 d='''場 前のタスク（2.4）で、チャット用に最大トークン数を 600 まで下げました。長い案内を作るアプリにも、同じ設定を使っていました。
場 月曜の朝、38 店に「今週の特売は、りんご、みかん、それから」という案内が届きました。API の応答は 200 で、エラーの記録はありません。
し 最大トークン数に達すると、モデルは生成を途中で止めます。エラーではなく、応答の `stopReason` が `max_tokens` になります。
し API は `stopReason` を確認し、続きを生成するか、途中であることを呼び出し元に伝えます。
ほ 最大トークン数を大きくするだけでは、さらに長い案内で同じことが起きます。上限は残し、途切れたときの処理を実装します。
試 「JSON の回答が、ときどき解析エラーになる」→ 最大トークン数で途切れていないか、`stopReason` を確認します。''',
 fig=dict(title='入力のトークン数と|終了の理由|を確認して、回答を返す', g='''
 . | . | . | c=bedrock:CountTokens API／入力のトークン数 | .
 s=users:店舗の担当／案内を受け取る | a=ecs:Amazon ECS／案内の配信 | g=apigw:Amazon API Gateway／全社のゲートウェイ | l=lambda:AWS Lambda／長さと終了の理由を確認 | b=bedrock:Converse API／回答の生成
 . | . | . | w=cloudwatch:Amazon CloudWatch／途切れた件数 | r=tag:stopReason／max_tokens なら続きを生成
 [region] * -s
 a>g 1 both; g>l both; l>c 2 both; l>b 3 both; b>r 4; a>s 5; l>w 6''', steps=['配信のアプリが、案内の条件をゲートウェイに送ります。画面で待つ人はいないので、全文をまとめて受け取ります。', 'Lambda 関数が、CountTokens で入力の長さを数えます。モデルの上限を超えるなら、生成せずに 413 を返します。', 'Converse で案内文を生成します。最大トークン数は、案内の用途に合わせて 1,500 にします。', '応答の stopReason を確認します。max_tokens なら、続きを 2 回まで生成してつなぎます。', '全文がそろった案内だけを、店舗に送ります。途中で終わった案内は、配信の担当が確認します。', 'Lambda 関数が、途切れた件数を用途ごとに記録します。増えたら、最大トークン数を見直します。'], d='''し CountTokens は料金がかからず、課金される入力トークン数と同じ数を返します。数え方はモデルごとに違います。
し 続きの生成は 2 回までです。1 回のリクエストの中で繰り返すので、API Gateway の統合のタイムアウトに収まる回数にします。
し 途切れた件数は、Bedrock の標準のメトリクスにはありません。Lambda 関数が、CloudWatch のカスタムメトリクスとして記録します。
ほ 利用者が画面で待つ回答なら、API Gateway の応答のストリーミングを使います。終了の理由は、本文の後の `messageStop` イベントで届きます。
試 2.5.1 の例は、ストリーミングに対応した API、トークンの上限の管理、モデルのタイムアウトの再試行の 3 つです。
注 応答が遅いモデルでは、SDK が先にタイムアウトします（boto3 は既定で 60 秒）。再試行の前に、読み取りタイムアウトを延ばします。'''),
 code=dict(title='|stopReason| を確認し、途切れた回答の続きを生成する', sec='Python ・ Amazon Bedrock', cap='入力のトークン数を数え、途切れたら続きを生成するコード（boto3）', lang='python', src='''MAX_OUTPUT = 1_500                    # この用途の最大トークン数

def generate(messages, context_window, more=2):
    n = brt.count_tokens(modelId=MODEL, input={
        "converse": {"messages": messages}})["inputTokens"]
    if n + MAX_OUTPUT > context_window:
        raise TooLong(n)              # 413 を返し、文書の分割を案内する
    text, msgs = "", list(messages)
    for _ in range(more + 1):
        r = brt.converse(modelId=MODEL, messages=msgs,
                         inferenceConfig={"maxTokens": MAX_OUTPUT},
                         requestMetadata={"app": "store-notice",
                                          "prompt_version": VERSION})
        out = r["output"]["message"]
        text += "".join(c.get("text", "") for c in out["content"])
        if r["stopReason"] != "max_tokens":
            break
        msgs += [out, {"role": "user", "content": [
            {"text": "途中で終わりました。続きだけを出力してください。"}]}]
    return {"text": text, "complete": r["stopReason"] == "end_turn",
            "stopReason": r["stopReason"]}''', marks=[(4, 'count_tokens', 'モデルと同じ方法で数えます。文字数からの見積もりより正確です。'), (16, 'max_tokens', '最大トークン数で途切れたときだけ、続きを生成します。'), (20, 'complete', '最後まで生成できたかを返します。呼び出し元は、送ってよいかを判断できます。')], d='''し `count_tokens` には、`system` と `toolConfig` も渡せます。実際の呼び出しと同じ内容を渡して数えます。
し 続きを生成するときは、途中までの回答を会話に加えます。モデルは、その続きから生成します。
ほ JSON の出力では、続きをつなぐと形式が崩れることがあります。項目を分けて、1 回の出力を短くします。
注 CountTokens に対応していないモデルもあります。モデルカードで確認し、`bedrock:CountTokens` の権限を付けます。'''),
 table=dict(title='|stopReason の値|ごとに、次の処理を決める', cols=['stopReason の値', '意味', '次の処理'], rows=[('end_turn', '最後まで生成した', 'そのまま返す'), ('max_tokens', '最大トークン数に達した', '続きを生成するか、途中だと伝える'), ('tool_use', 'ツールの実行を求めている', 'ツールを実行し、結果を渡す'), ('guardrail_intervened', 'ガードレールが介入した', '設定したメッセージを表示する'), ('stop_sequence', '停止シーケンスを生成した', '正常な終了として、そのまま返す')], hi=1, d='''し `stopReason` は全部で 9 種類あります。表は、アプリでよく扱う 5 つです。
し `model_context_window_exceeded` は、入力と出力の合計がコンテキストウィンドウに達した場合です。会話の履歴を減らします。
ほ 429 や 503 は、回答が返らないエラーです。`stopReason` ではなく、SDK の再試行で対応します。
試 「本文がなく、ツールの名前と引数だけが返る」→ `tool_use` です。ツールの結果を渡して、もう一度 Converse を呼び出します。'''),
 quiz=[('Lambda 関数が Amazon Bedrock の Converse API で店舗向けの案内を生成し、アプリが配信している。長い案内だけが、文の途中で終わったまま配信された。応答は 200 で、エラーの記録はない。途切れた案内の配信を防ぐには、どうするか。', [('応答の stopReason を確認し、max_tokens なら続きを生成してから返す', '最大トークン数に達したことは、エラーではなく stopReason で分かります。全文がそろうまで、配信のアプリに渡しません。'), ('ConverseStream API に変更し、生成した文字から順に返す', '文字の届き方が変わるだけです。最大トークン数に達すると、同じ所で終わります。'), ('AWS SDK の再試行の回数を増やす', '応答は 200 です。SDK は成功と判断し、再試行しません。'), ('Lambda 関数のタイムアウトを延ばす', 'タイムアウトしたなら、200 は返りません。モデルが最大トークン数で生成を終えています。')], '200 の応答でも、stopReason で終了の理由を確認します。'), ('利用者が貼り付ける文書の長さは、数百字から数十万字までさまざまである。モデルの入力の上限を超える文書を、推論の料金をかけずに、送る前に正確に見つけたい。どうするか。', [('CountTokens API で入力のトークン数を数え、超える文書は分割してから送る', 'モデルと同じ方法で数えられ、料金もかかりません。'), ('文字数に決まった係数を掛けて、トークン数を見積もる', '1 文字あたりのトークン数は、言語とモデルで変わります。上限に近い文書で、判定を誤ります。'), ('Converse API を呼び出し、応答の usage.inputTokens を確認する', '推論の料金がかかります。上限を超える入力はエラーになり、usage も返りません。'), ('最大トークン数（maxTokens）を、モデルの最大値に変更する', '出力の上限の設定です。入力が長すぎるかどうかは分かりません。')], '入力の長さは、CountTokens で呼び出しの前に確認します。')]),

dict(skill='2.5.2',
 t='|AWS Amplify|で、会員向けの会話の画面を作る',
 wrong='画面と履歴をすべて手作りする',
 right='Amplify のコンポーネントを使う',
 need='会員が買い物の相談をする画面を、少ない開発で早く公開したい',
 cmp='''
 u=mobile:会員 | w-=ecs:手作りの画面とサーバー & s+=appsync:会話の API | l+=lambda:会話の処理
 . | a+=amplify:会話の画面を配信 | b=bedrock:基盤モデル
 - u>w bad 読み上げに未対応; w>b 接続も自作
 + a>u 9 日で公開; u>s 質問; s>l; l>b''',
 prob='手作りした会話の画面は、3 か月たっても履歴とサインインが完成せず、スクリーンリーダーの読み上げにも対応していなかった',
 key='「少ない開発で、AI の会話の画面を作る」→ AWS Amplify の宣言型の UI コンポーネント',
 kw=('モデルの回答の中に、商品のカードを表示したい', 'Amplify の応答コンポーネント（response components）', 'モデルが返すのは、コンポーネントの名前と値だけ'),
 d='''場 途切れた案内は 0 件になりました。次は、会員が「買い物の相談」をする画面です。開発の 2 人が、画面のコードをすべて手作りします。
場 3 か月たっても、順次表示・再接続・履歴・サインインが完成しません。先行公開では、スクリーンリーダーを使う会員が回答を聞けませんでした。
し Amplify AI kit は、会話のルートを 1 つ定義すると、AppSync の API・Lambda 関数・履歴の保存先を作ります。
し 画面には、用意された `AIConversation` コンポーネントを置きます。公開まで 9 日でした。
ほ 社員が社内のデータに質問するだけなら、画面を開発せずに AWS Quick を使えます。
試 「1 つの API で必要なデータだけを取得し、変更を画面にリアルタイムで通知する」→ AWS AppSync（GraphQL）です。''',
 fig=dict(title='|Amplify の 1 つの定義|から、会話の画面・API・履歴を作る', g='''
 . | h=amplify:AWS Amplify／画面の配信 | d=dynamodb:Amazon DynamoDB／会話の履歴 | . | .
 u=client:会員の画面／会話のコンポーネント | . | s=appsync:AWS AppSync／会話の API | l=lambda:AWS Lambda／会話の処理 | b=bedrock:Amazon Bedrock／Converse API
 . | c=cognito:Amazon Cognito／会員のサインイン | p=dynamodb:Amazon DynamoDB／商品と在庫 | . | .
 [region] * -u [box Amplify の定義から作る範囲] h s c d l p
 h>u; u>c 1; u>s 2 both; s>d 3; s>l both; l>b 4 both; s>p 5''', steps=['会員は Cognito でサインインします。画面は、会員のアクセストークンで API を呼び出します。', '画面が質問を AppSync に送ります。生成した文字も、AppSync から画面に順に届きます。', 'AppSync が会話を DynamoDB に保存し、Lambda 関数を起動します。履歴は、本人だけが読めます。', 'Lambda 関数が、Converse API で回答を生成します。', 'モデルが在庫の確認を求めると、Lambda 関数が会員の権限で AppSync に問い合わせ、商品の表を調べます。'], d='''し 会話のルートは、複数ターンの会話を非同期に処理します。要約などの 1 回の生成には、同期の生成のルートを使います。
し Amplify UI のコンポーネントは、アクセシビリティの標準の WCAG と WAI-ARIA に沿って作られています。
ほ 見た目を自由に作りたいときは、`useAIConversation` で会話のデータだけを受け取り、画面を自分で作ります。
試 「画面とバックエンドを 1 つのコードで定義」→ Amplify です。API だけなら、AppSync か API Gateway を使います。
注 この Lambda 関数は、全社のゲートウェイを通りません。直接の呼び出しを拒否する SCP の例外に、この関数のロールだけを登録します。'''),
 code=dict(title='|Amplify の会話のルート|とツールを定義し、画面に表示する', sec='TypeScript ・ AWS Amplify', cap='会話の API・商品を調べるツール・画面を定義するコード（Amplify AI kit）', lang='typescript', src='''// amplify/data/resource.ts（バックエンドの定義）
const schema = a.schema({
  Product: a.model({ name: a.string(), stock: a.integer() })
    .authorization(allow => [allow.authenticated().to(["read"])]),

  shoppingChat: a.conversation({
    aiModel: { resourcePath: MODEL_ID },
    systemPrompt: "会員の買い物の相談に、商品の表をもとに回答します。",
    tools: [ a.ai.dataTool({
      name: "search_products",
      description: "商品の名前と在庫を調べる",
      model: a.ref("Product"), modelOperation: "list" }) ],
  }).authorization(allow => allow.owner()),
});

// 画面（React）
const [{ data: { messages }, isLoading }, send] =
  useAIConversation("shoppingChat");
return <AIConversation messages={messages} isLoading={isLoading}
         handleSendMessage={send}
         responseComponents={{ ProductCard }} />;''', marks=[(9, 'dataTool', 'モデルが商品の表を調べるツールです。会員の権限で読み取ります。'), (13, 'owner', '会話の履歴は、作成した本人だけが読めます。'), (21, 'ProductCard', '回答の中に、商品のカードを表示します。')], d='''し `dataTool` で表に対して使える操作は `list` だけです。モデルが商品の表を書き換えることはありません。
し `ProductCard` には、説明・React のコンポーネント・props の形式を書きます。モデルは、表示するカードと値を選びます。
ほ `AIConversation` は React と Next.js 用です。Angular や Vue では、クライアントのライブラリで会話を受け取り、画面を作ります。
注 回答に Markdown が含まれても、整形されません。整形の方法を `messageRenderer` で指定します。'''),
 table=dict(title='生成 AI の画面の作り方を、|使う人|に合わせて選ぶ', cols=['使う人', '作り方', '必要な開発'], rows=[('自社の Web アプリの会員', 'AWS Amplify のコンポーネント', '画面とツールの定義'), ('社内のデータに質問する社員', 'AWS Quick', '接続の設定だけ'), ('業務システムを使う担当', '既存の画面から API を呼び出す', 'ボタンと呼び出し処理'), ('コードを書かない企画の担当', 'Amazon Bedrock Flows', 'フローの作成'), ('API を使う別のチーム', 'OpenAPI の定義と API', '定義とモックの応答')], hi=0, d='''し AWS Quick は、社内の文書と売上などのデータに質問し、定型の作業を自動化するサービスです。会社の ID でのシングルサインオンに対応します。
し AWS Quick は、2026 年 11 月に Amazon Quick から名前が変わりました。試験ガイドには、前の名前で載っています。
ほ Amazon Q Business も社内の文書に質問するサービスですが、2026-07-31 に新規の受付を終了しました。新しく導入するなら AWS Quick です。
試 「社員向け」「開発者を割り当てられない」→ AWS Quick、「自社のアプリの利用者」→ Amplify です。'''),
 quiz=[('React で作った会員向けの Web アプリに、生成 AI との会話の画面を追加する。会話の履歴、回答の順次表示、Amazon Cognito のサインインが必要である。フロントエンドの開発者 2 人で、早く公開したい。どうするか。', [('AWS Amplify で会話のルートを定義し、AI 用の UI コンポーネントを画面に置く', 'API・履歴の保存・サインインとの連携が、1 つの定義から作られます。'), ('Amazon ECS で WebSocket のサーバーを動かし、履歴と再接続の処理を実装する', '同じ機能を自分で開発し、運用も続けることになります。'), ('Amazon Lex のボットを作り、会話の流れとスロットを定義する', '用件と聞き取る項目が決まった会話に向きます。自由な相談には、流れの定義が増え続けます。'), ('AWS Quick のチャットを、会員に公開する', 'Quick に登録したユーザーが使うサービスです。社員向けで、多数の会員に公開する用途には向きません。')], '自社の Web アプリの会話の画面は、AWS Amplify のコンポーネントで作ります。'), ('従業員 5,000 人が、社内規程の文書と売上のデータに、自然言語で質問できるようにしたい。開発者は割り当てられない。新しく導入するサービスとして、どれを選ぶか。', [('AWS Quick で社内のデータに接続し、社員に使ってもらう', '文書と業務のデータへの質問と、作業の自動化を、開発せずに始められます。'), ('Amazon Q Business のアプリケーションを作成する', '2026-07-31 に新規の受付を終了しました。似た機能には、AWS Quick が推奨されています。'), ('AWS Amplify で、会話の画面を開発する', '画面とツールを開発する担当が必要です。'), ('AWS assistant（コンソールの旧 Amazon Q Developer）を、全社員に使ってもらう', 'AWS のリソースとサービスについての質問に答える機能です。社内規程や売上のデータは調べられません。')], '社員が社内のデータに質問する画面は、AWS Quick で用意します。')]),

dict(skill='2.5.2 2.5.5',
 t='|Bedrock Flows|で、企画の担当が案内文のフローを作る',
 wrong='小さな変更も開発が担当する',
 right='企画がフローを作り、検査して公開する',
 need='コードを書かない担当も、社内の検査を守って生成 AI の処理を作りたい',
 cmp='''
 p=users:企画の担当 | d-=users:開発チーム | l-=lambda:案内文のアプリ & f+=bedrock:Amazon Bedrock Flows／案内文のフロー
 . | x-=internet:外部の AI サービス | c+=codepipeline:7 つの検査と承認
 - p>d bad 11 週待ち; d>l; p>x bad 商品名を入力
 + p>f 半日で作成; f>c both 検査して公開''',
 prob='開発への依頼 43 件が、平均 11 週待っていた。待てない企画の担当が、外部の AI サービスに発表前の商品名を入力した',
 key='「コードを書かずに、プロンプト・ナレッジベース・条件をつなぐ」→ Amazon Bedrock Flows',
 kw=('画面と API のチームが、同時に開発を始めたい', 'OpenAPI の定義を先に決める（API ファースト）', '同じ定義から、モックの応答とクライアントのコードを作る'),
 d='''場 会話の画面が 9 日で公開され、企画の担当からの依頼が増えました。「案内文を 3 案出したい」「書き出しを変えたい」など、小さな変更が 43 件です。
場 順番待ちは平均 11 週です。夏の案内を作るのが秋になり、待てない担当は、個人で使う外部サービスに発表前の商品名を入力しました。
し Bedrock Flows は、プロンプト・ナレッジベース・条件・Lambda 関数のノードを画面でつなぎ、処理の順番を作る機能です。
し 43 件のうち 29 件は、企画の担当が自分で作りました。作成とテストにかかる時間は、1 件に半日です。
ほ 人の承認を数日待つ処理や、支払いを伴う処理は、Step Functions で作ります。
試 試験ガイドには、前の名前の Amazon Bedrock Prompt Flows で載っています。「ノーコードのワークフロービルダー」も、Bedrock Flows を指します。''',
 fig=dict(title='企画の担当が作ったフローを、|アプリと同じ検査|で公開する', g='''
 p=users:企画の担当／画面で作成 | k=bedrock:ナレッジベースノード／書き方の規則 | m=bedrock:プロンプトノード／案内文を 3 案 | c=ci-split:条件ノード／酒か薬の案内か | l=lambda:Lambda 関数ノード／法令の表示の確認
 . | v=tag:フローのバージョン／変更できない | q=codepipeline:AWS CodePipeline／7 つの検査と承認 | a=tag:エイリアス live／公開するバージョン | e=ecs:Amazon ECS／案内の配信
 [region] * -p [box Amazon Bedrock Flows] k m c l
 p>k 1; k>m 2; m>c; c>l 3; p>v 4; v>q; q>a 5; e>a 6''', steps=['企画の担当が、コンソールの画面でノードをつなぎます。20 件の例で試し、ノードごとの入出力を確認します。', 'ナレッジベースから書き方の規則を検索し、プロンプトノードが案内文を 3 案作ります。', '酒と薬の案内だけ、開発チームが用意した Lambda 関数で、法令の表示を確認します。', '試し終えたら、企画の担当がフローのバージョンを作り、公開を申請します。作ったバージョンは変更できません。', 'パイプラインが 7 つの検査を実行します。承認されると、エイリアスが指すバージョンを切り替えます。', '配信のアプリは、エイリアスを指定してフローを呼び出します。'], d='''し プロンプトノードとナレッジベースノードには、ガードレールを設定できます。設定の有無を、検査の項目に加えます。
し フローは、API や AWS CDK でも作成・更新できます。定義を Git に保存し、パイプラインで本番に公開します。
ほ タスク 1.6 の苦情の返信は、開発チームが作ったフローです。ここでは作る人が企画の担当に変わりますが、公開の検査は同じです。
試 「問題があれば、すぐに前の処理に戻す」→ エイリアスが指すバージョンを、前のバージョンに切り替えます。
注 フローも、全社のゲートウェイを通りません。ケース 2 と同じように、フローのサービスロールを SCP の例外に登録します。'''),
 code=dict(title='公開したフローを、|エイリアス|を指定して呼び出す', sec='Python ・ Amazon Bedrock Flows', cap='企画が作ったフローを実行し、出力ノードごとの結果を受け取るコード（boto3）', lang='python', src='''agent = boto3.client("bedrock-agent-runtime")

def run_flow(item):
    r = agent.invoke_flow(
        flowIdentifier=FLOW_ID,
        flowAliasIdentifier=LIVE_ALIAS_ID,   # 承認したバージョンを指す
        enableTrace=True,
        inputs=[{ "nodeName": "FlowInputNode",
                  "nodeOutputName": "document",
                  "content": { "document": item } }])
    drafts = {}
    for event in r["responseStream"]:
        if "flowOutputEvent" in event:
            out = event["flowOutputEvent"]
            drafts[out["nodeName"]] = out["content"]["document"]
        if "flowCompletionEvent" in event:
            reason = event["flowCompletionEvent"]["completionReason"]
            if reason != "SUCCESS":
                raise RuntimeError(reason)
    return drafts''', marks=[(6, 'LIVE_ALIAS_ID', 'エイリアスを指定します。バージョンを切り替えても、アプリは変更しません。'), (7, 'enableTrace', 'ノードごとの入力と出力を、応答の中で確認できます。'), (18, 'SUCCESS', '最後のノードまで実行できたかを確認します。')], d='''し 応答はイベントのストリームで届きます。`flowOutputEvent` が出力、`flowTraceEvent` がノードごとのトレースです。
し `completionReason` が `INPUT_REQUIRED` なら、フローは追加の入力を待っています。
ほ `invoke_flow` は、フローが終わるまで接続を保ちます。何分もかかる処理には、非同期の `start_flow_execution`（プレビュー）を使います。
注 フローとエイリアスは、名前ではなく、ID か ARN で指定します。'''),
 table=dict(title='生成 AI の処理を作るサービスを、|作る人と特徴|で選ぶ', cols=['作る人と処理の特徴', '使うサービス', '向かない処理'], rows=[('企画：プロンプトと検索をつなぐ', 'Amazon Bedrock Flows', '数日の承認を待つ処理'), ('社員：自分の定型作業を自動化する', 'AWS Quick の Quick Flows', '会員向けのアプリ'), ('開発：承認や再試行がある業務', 'AWS Step Functions', '次の手順をモデルが決める処理'), ('開発：次の手順をモデルが決める', 'Strands Agents', '手順が決まった処理'), ('開発：1 つのプロンプトを試す', 'Bedrock のプレイグラウンド', '本番での利用')], hi=0, d='''し Quick Flows は、自然言語の説明から、定型の作業を自動化するフローを作る機能です。AWS Quick に含まれます。
し OpenAPI の定義は、API Gateway にインポートできます。モック統合を設定すると、バックエンドが完成する前でも、決まった応答を返せます。
ほ 名前の似た Bedrock Flows と Quick Flows は、使う場所で区別します。アプリから呼び出すなら Bedrock Flows です。
試 「公開したフローを、毎朝自動で実行する」→ Amazon EventBridge Scheduler で Lambda 関数を起動し、フローを呼び出します。'''),
 quiz=[('マーケティングの担当が、プロンプトの実行、社内の規則の検索、条件の分岐を組み合わせた処理を、コードを書かずに作りたい。完成した処理は、アプリから API で呼び出す。どれを使うか。', [('Amazon Bedrock Flows', '画面でノードをつないで作り、エイリアスを指定して API で呼び出せます。'), ('AWS Step Functions', '各ステートで呼び出す API の引数と、入出力の加工を、開発者が設計します。承認や再試行がある業務に向きます。'), ('AWS Quick の Quick Flows', '社員が AWS Quick の中で使う、作業の自動化の機能です。自社のアプリに組み込む処理には向きません。'), ('Amazon SageMaker Pipelines', 'データの処理・学習・評価など、機械学習の手順を自動化する機能です。')], 'コードを書かずにプロンプトと検索をつなぐなら、Bedrock Flows です。'), ('画面のチームと、生成 AI の API のチームが、同時に開発を始める。リクエストと応答の形式の食い違いを、早く見つけたい。どうするか。', [('OpenAPI で API の形式を先に定義し、同じ定義からモックの応答とクライアントのコードを作る', '2 つのチームが同じ定義を使うので、API の完成を待たずに開発できます。'), ('API を Amazon API Gateway にデプロイし、生成した SDK を画面のチームに渡す', 'SDK の生成には、デプロイした API が必要です。API ができるまで、画面の開発を始められません。'), ('Amazon API Gateway で、リクエストの検証を有効にする', '動いている API で、形式の違うリクエストを拒否する機能です。食い違いは、API の公開後に見つかります。'), ('Amazon EventBridge スキーマレジストリに、データの形式を登録する', 'イベントの形式を管理する機能です。API のモックの応答や、API を呼び出すコードは作れません。')], 'API ファーストでは、OpenAPI の定義を先に決め、両方のチームが使います。')]),

dict(skill='2.5.3',
 t='|Step Functions|で、請求書の読み取りと照合を分ける',
 wrong='支払いの判断もモデルで行う',
 right='読み取りはモデル、照合は Lambda',
 need='請求書の処理を自動化し、金額の誤りと二重払いを防ぎたい',
 cmp='''
 s=s3:請求書 | x-=lambda:1 つのプロンプトで処理 & r+=bedrock:Amazon Bedrock Data Automation／項目の読み取り | m-=bedrock:読み取りと支払いの判断 & l+=lambda:計算と照合
 h+=users:経理の担当 | . | k=server:会計システム
 [sfn] r l
 - s>x; x>m both; x>k bad 誤払い 7 件
 + s>r; r>l; l>k 一致; l>h 不一致''',
 prob='請求書の読み取りから支払いの判断までを、1 つのプロンプトで処理した。桁の違う支払いと二重払いが、合わせて 7 件起きた',
 key='「書類の処理を自動化し、合わない分は人が確認する」→ Step Functions ＋ Bedrock Data Automation ＋ Lambda の照合',
 kw=('CRM の画面を変えずに、問い合わせの要約を表示したい', 'CRM のイベントで Lambda を起動し、Bedrock で要約する', '要約は CRM の API で書き込む。返金の決定は担当が行う'),
 d='''場 企画の担当に続いて、欧州の子会社の経理も自動化を始めました。英語やドイツ語の請求書、月 4,200 枚の読み取りから支払いの判断までを、1 つのプロンプトで処理します。
場 ほとんどは正しい結果でしたが、7 件を誤って支払いました。モデルが金額の 0 を 1 つ読み落とし、支払い済みの請求書も確認していませんでした。
し 書類から項目を読み取るのは Bedrock Data Automation、合計の計算と発注との照合は Lambda 関数です。
し 86% は自動で支払いの予定に入り、残りは経理の担当が確認します。誤った支払いは 0 件になりました。
ほ Amazon Textract にも、請求書の項目を抽出する API があります。Bedrock Data Automation は、画像・音声・動画も同じ API で扱えます。
試 「同じ請求書が 2 回届いても、支払いは 1 回にする」→ 請求書番号をキーに、DynamoDB の条件付き書き込みで登録します。''',
 fig=dict(title='請求書の読み取りはモデル、|計算と照合は Lambda| で行う', g='''
 s=s3:Amazon S3／請求書 4,200 枚 | r=bedrock:Amazon Bedrock Data Automation／項目の読み取り | l=lambda:AWS Lambda／合計の計算と照合 | c=ci-split:Choice ステート／一致したか | p=lambda:AWS Lambda／支払いの予定を登録 | k=server:会計システム
 e=eventbridge:Amazon EventBridge／ワークフローの開始 | . | d=dynamodb:Amazon DynamoDB／発注と支払いの記録 | q=sqs:Amazon SQS／確認の依頼 | w=ecs:Amazon ECS／確認の画面 | h=users:経理の担当
 [region フランクフルトリージョン] * -k -h [sfn] r l c p
 s>e 1; e>r; s>r 2; r>l; l>d 3 both; l>c; c>p 4; p>k; c>q 5; q>w; w>h both; w>p 6''', steps=['請求書が S3 に届くと、EventBridge のルールがワークフローを開始します。', 'Bedrock Data Automation が、ブループリントで定義した項目を読み取り、信頼度と一緒に返します。', 'Lambda 関数が合計を計算し直し、発注の記録と、支払い済みの請求書番号を照合します。', '一致した請求書だけを、会計システムの支払いの予定に登録します。', '不一致か信頼度の低い請求書は、SQS を通して確認の画面に表示します。ワークフローは回答を待ちます。', '経理の担当が承認すると、画面のアプリが SendTaskSuccess を呼び出し、ワークフローが再開します。'], d='''し 非同期の `InvokeDataAutomationAsync` は、結果を S3 に保存し、完了を EventBridge で通知します。10 ページまでの文書なら、同期の API も使えます。
し 信頼度のしきい値は、自社の請求書で試して決めます。低くするほど、人の確認は減り、誤りは増えます。
し Bedrock Data Automation の文書は、英語・ドイツ語・フランス語など 6 つの言語が対象です。日本語の請求書は、マルチモーダルモデルで読み取ります。
ほ Amazon A2I も人の確認に使えましたが、新規の受付を終了しました。新しい設計では、Step Functions のコールバックを使います。
試 2.5.3 の例は、CRM の強化に Lambda、文書の処理に Step Functions、データの自動処理に Bedrock Data Automation です。
注 Bedrock Data Automation は、使えるリージョンも限られます。設計の前に、リージョンと言語を公式の一覧で確認します。'''),
 code=dict(title='|Step Functions| は照合の結果で分岐し、担当の回答を待つ', sec='Amazon States Language ・ AWS Step Functions', cap='読み取り・照合・分岐・人の確認を定義したステートマシンの一部', lang='json', src='''"Extract": { "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Parameters": { "FunctionName": "extract-invoice",
                  "Payload.$": "$" },
  "ResultSelector": { "fields.$": "$.Payload" },
  "ResultPath": "$.invoice", "Next": "Check" },
"Check": { "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Parameters": { "FunctionName": "check-against-order",
                  "Payload.$": "$.invoice.fields" },
  "ResultSelector": { "matched.$": "$.Payload.matched" },
  "ResultPath": "$.check", "Next": "Matched?" },
"Matched?": { "Type": "Choice", "Choices": [ {
    "Variable": "$.check.matched", "BooleanEquals": true,
    "Next": "SchedulePayment" } ], "Default": "AskAccounting" },
"AskAccounting": { "Type": "Task",
  "Resource": "arn:aws:states:::sqs:sendMessage.waitForTaskToken",
  "Parameters": { "QueueUrl": "${Queue}", "MessageBody": {
      "token.$": "$$.Task.Token", "invoice.$": "$" } },
  "TimeoutSeconds": 259200, "Next": "SchedulePayment" }''', marks=[(9, 'check-against-order', '計算と照合は、モデルではなく Lambda 関数で行います。'), (15, 'Default', '一致しない請求書は、すべて経理の担当に回します。'), (17, 'waitForTaskToken', 'タスクトークン付きの回答が届くまで、次に進みません。')], d='''し 確認の画面は、キューのメッセージにあるタスクトークンを付けて回答します。差し戻しでは `SendTaskFailure` を呼び出します。
し `TimeoutSeconds` は 3 日です。過ぎるとエラーになるので、`Catch` で経理の責任者に通知します。
ほ Express ワークフローでは、タスクトークンで待てません。標準ワークフローなら最長 1 年待つことができ、待つ時間に料金はかかりません。
注 `extract-invoice` は、Bedrock Data Automation の同期の API を呼び出し、必要な項目だけを返す関数です。'''),
 table=dict(title='業務ごとに、|モデルで行う処理|を決める', cols=['業務', 'モデルで行う処理', 'プログラムか人が行う処理'], rows=[('請求書の処理', '項目の読み取り', '計算・照合・支払い'), ('CRM の問い合わせ対応', '要約・分類・返信のドラフト', '返金の決定・送信'), ('契約書の確認', '条項の比較・要点の抽出', '法律上の判断'), ('社内規則の質問', '検索と、出典付きの回答', '例外の承認'), ('週次の報告', '文章の作成', '数値の集計')], hi=0, d='''し CRM の例では、問い合わせの更新のイベントを EventBridge で受け取り、Lambda 関数を起動します。要約は、CRM の API で書き込みます。
ほ CRM のデータを定期的に S3 や Amazon Redshift に取り込むなら、Amazon AppFlow を使います。更新のたびの要約には、イベントが向きます。
試 「計算の誤り」「なぜその金額になったかを説明できない」→ 計算と判断を、モデルから Lambda に移します。
注 モデルに「合計は正しいですか」と確認させても、正確さは保証されません。同じ計算をプログラムで行います。'''),
 quiz=[('取引先ごとに書式が違う英語の請求書を、毎月 4,000 枚処理する。項目の読み取り、発注データとの照合、合わないときの人の確認、手順ごとの記録が必要である。サーバーの運用は避けたい。どうするか。', [('Step Functions で手順を分け、Bedrock Data Automation で読み取り、Lambda で照合し、不一致はコールバックで人の回答を待つ', '計算は毎回同じ結果になり、手順ごとの入力と出力も残ります。'), ('Amazon Bedrock Flows で、読み取り・計算・支払いの判断のプロンプトノードをつなぐ', '計算もモデルが行うので、誤りが残ります。人の確認を数日待つ処理にも向きません。'), ('Step Functions で手順を分け、合計と照合の結果を、別の基盤モデルに確認させる', 'モデルの確認では、計算の正確さは保証されません。人が確認する手順もありません。'), ('Amazon Textract で項目を抽出し、Amazon EC2 のプログラムで、照合と手順を管理する', '読み取りと照合はできますが、サーバーの運用が必要です。')], '読み取りはモデル、計算と照合はプログラム、不一致は人が確認します。'), ('SaaS の CRM で、担当が問い合わせの長い履歴を読むのに時間がかかる。履歴は 1 日に何度も増える。CRM の画面は変更できないが、イベントの通知と API は使える。担当に最新の要約を見せるには、どうするか。', [('更新のイベントで Lambda 関数を起動し、Bedrock で要約して、CRM の API で要約の欄に書き込む', '担当は、今までと同じ CRM の画面で要約を読めます。'), ('要約を表示する画面を AWS Amplify で作り、担当に使ってもらう', '担当が 2 つの画面を切り替えて使うことになります。'), ('Amazon AppFlow で履歴を Amazon S3 に取り込み、Amazon Athena で検索する', '検索と集計の方法です。要約は作られず、CRM の画面にも表示されません。'), ('Bedrock のバッチ推論で、全件の要約を毎晩まとめて作る', '日中に増えた履歴が、翌日まで要約に入りません。')], '既存の業務システムは、イベント・Lambda・API で強化します。')]),

dict(skill='2.5.4',
 t='|Kiro|のスペックとステアリングで、規約に沿うコードを作る',
 wrong='AI のコードをそのまま使う',
 right='Kiro に規約を渡して作り、検査する',
 need='生成 AI でコードを速く作り、社内の規約とテストも守りたい',
 cmp='''
 u=users:開発者 | c-=ci-chat:AI のチャット & k+=kiro:スペックから生成 | g-=git:アプリのコード／再試行が 5 とおり & h+=git:アプリのコード／再試行は共通 | p+=codepipeline:7 つの検査
 . | s+=ci-doc:ステアリング／社内の規約 | . | .
 [none] [box 開発者の PC] c k s [cloud] p
 - u>c 依頼; c>g bad
 + u>k 要件; s>k; k>h; h>p''',
 prob='AI が作ったコードをそのまま使った。再試行の書き方が 5 とおりに増え、1 つにはアクセスキーが入り、71% にはテストがなかった',
 key='「仕様から設計・コード・テストを作る」「規約を毎回守らせる」→ Kiro のスペックとステアリング',
 kw=('多くの Java アプリを、新しいバージョンに更新したい', 'AWS Transform custom', '同じ変換を、多くのリポジトリに繰り返し適用する'),
 d='''場 誤った支払いは 0 件になり、開発の依頼が増えました。開発の 9 人は、AI のチャットに「再試行の処理を作って」と頼み、出力を貼り付けます。
場 3 週間後、1 か所にまとめた再試行が 5 とおりに増え、1 つにはアクセスキーがありました。新しいリポジトリは、7 つの検査につないでいませんでした。
し Kiro は、AWS の AI 開発環境です。スペックで要件・設計・タスクを順に作り、開発者が確認してからコードを生成します。
し すべてのリポジトリを、7 つの検査につなぎました。開発の時間は 45% 減り、レビューでの差し戻しは 1 件になりました。
ほ 試験ガイドの例は Amazon Q Developer です。IDE プラグインは 2027-04-30 に終了し、後継は Kiro です。
試 「コードの生成とリファクタリング」→ Amazon Q Developer と Kiro のうち、選択肢にあるほうを選びます。''',
 fig=dict(title='Kiro で、|要件 → 設計 → コード → 検査|の順に開発する', g='''
 . | q=ci-doc:スペック／要件・設計・タスク | . | . | .
 u=users:開発者／内容を確認 | k=kiro:Kiro／コードの生成 | c=ci-code:コードとテスト | g=git:Git リポジトリ／レビュー | p=codepipeline:AWS CodePipeline／7 つの検査
 . | s=ci-doc:ステアリング／社内の規約 | h=ci-loop:フック／保存時の検査 | . | .
 [none] [box 開発者の PC] q s k c h [cloud] p
 u>k 1; k>q 2 both; s>k 3; k>c; c>h 4 both; c>g 5; g>p''', steps=['開発者が、作りたい機能を自然言語で説明します。', 'Kiro がスペックに要件・設計・タスクを書き、開発者が 1 つずつ確認します。', '生成 AI のコードを扱うたびに、ステアリングの規約を読み込みます。再試行の書き方が統一されます。', 'ファイルを保存すると、フックが静的解析と単体テストを実行します。', 'Git に送ったコードは、人が書いたコードと同じように、レビューと 7 つの検査に合格してから公開します。'], d='''し スペックは、`requirements.md`・`design.md`・`tasks.md` の 3 つのファイルです。Git に保存し、設計のレビューに使えます。
し AWS のドキュメントを検索する MCP サーバーを追加すると、新しい SDK の書き方を参照できます。
ほ フックには、コマンドを実行する種類と、AI に確認させる種類があります。毎回同じ結果が要る検査には、コマンドを使います。
試 「コードを書く前に、要件の漏れを見つける」→ スペックです。「規約を毎回プロンプトに書く手間を省く」→ ステアリングです。
注 ステアリングは、必ず守られるとは限りません。アクセスキーは、パイプラインのシークレットの検査で止めます。'''),
 code=dict(title='|社内の規約|を、Kiro のステアリングに書く', sec='Markdown ・ .kiro/steering/genai.md', cap='生成 AI を呼び出すコードに適用する規約（ステアリングのファイル）', lang='yaml', src='''---
inclusion: fileMatch
fileMatchPattern: "src/genai/**/*.py"
---
# 生成 AI を呼び出すコードの規約

- モデルは `common.gateway.ask()` で呼び出す。
  boto3 の `bedrock-runtime` のクライアントを、直接作らない。
- モデル ID を書かず、別名（small、large）を使う。
- 再試行は common の設定だけを使い、自分でループを書かない。
- `stopReason` を確認してから、回答を返す。
- アクセスキー・個人情報・実際の会話を、コードとテストに書かない。

## テスト
- モデルの応答は、記録した例を使ってモックにする。
- 途切れた回答・ガードレールの介入・タイムアウトを必ず試す。
- 回答の品質は `eval/` の評価データで確認し、文の完全一致で比べない。

## 実装の例
#[[file:src/genai/order/draft.py]]''', marks=[(3, 'src/genai', 'このパターンに合うファイルを扱うときだけ、読み込まれます。'), (7, 'gateway', '全社のゲートウェイを通します。再試行の設定も、共通になります。'), (15, 'モック', 'テストでモデルを呼び出しません。速く、結果も変わりません。')], d='''し `inclusion` を省略すると `always` になり、毎回読み込まれます。規約が増えたら、`fileMatch` で対象を絞ります。
し リポジトリの `.kiro/steering/` に置くと、全員に同じ規約が適用されます。
ほ `AGENTS.md` に書いた内容も使われます。ただし、読み込む条件は選べず、常に読み込まれます。
注 作成したカスタムエージェントには、ステアリングが自動で入りません。エージェントの `resources` に追加します。'''),
 table=dict(title='開発の作業ごとに、|Kiro などのサービス|を選ぶ', cols=['開発の作業', '使うサービスと機能', '人が確認する内容'], rows=[('新しい機能を作る', 'Kiro のスペック', '要件と設計'), ('リファクタリングする', 'Kiro のチャット', '既存のテストに合格するか'), ('古い Java のバージョンを更新する', 'AWS Transform custom', '更新の前後で動作が同じか'), ('単体テストを追加する', 'Kiro のフック', 'エラーの場合のテストがあるか'), ('コンソールでエラーを調べる', 'AWS assistant', '根拠として示されたログ')], hi=0, d='''し 遅い処理の改善にも Kiro を使えます。X-Ray などで測った時間を渡し、変更の前後で同じ測定をします。
ほ Amazon Q Developer の IDE プラグインは、2026-05-15 に新規の登録を停止しました。新しく選ぶなら Kiro です。
ほ コンソールの Amazon Q Developer は、AWS assistant に名前が変わりました。こちらは続けて使えます。
試 2.5.4 の例は、コードの生成とリファクタリング、API のコード提案、AI コンポーネントのテスト、パフォーマンスの最適化です。'''),
 quiz=[('開発チームが、生成 AI でコードを作っている。開発者ごとに書き方が違い、社内のセキュリティの規約も守られない。毎回のプロンプトに規約を書く運用は、長く続かなかった。どうするか。', [('Kiro のステアリングファイルに規約を書き、Git リポジトリで共有する', '全員の開発環境で、同じ規約が自動で読み込まれます。'), ('Kiro のスペックに、機能ごとに規約を書く', 'スペックは、1 つの機能の要件・設計・タスクを書く文書です。機能を作るたびに、規約を書き直すことになります。'), ('AWS Transform custom で、全リポジトリのコードを毎晩変換する', '既存のコードの更新に使う機能です。新しいコードを書くときの規約は伝わりません。'), ('Amazon Bedrock Guardrails の拒否トピックに、規約に反する書き方を登録する', '会話の話題を制限する機能です。コードの書き方の規約には使えません。')], '毎回守らせる規約は、ステアリングのファイルに書き、リポジトリで共有します。'), ('生成 AI を呼び出す関数の単体テストが、毎回モデルを呼び出している。実行に時間がかかり、回答の文が変わるたびに失敗する。どう直すか。', [('モデルの応答をモックに置き換え、回答の品質は別の評価データで確認する', 'コードの動作と回答の品質を、分けて確認できます。'), ('temperature を 0 にして、文の完全一致で比べる', 'ばらつきは減りますが、毎回同じ文になる保証はありません。'), ('プロンプトキャッシュを使い、モデルの応答を速くする', '入力の処理は速くなりますが、毎回モデルを呼び出します。回答の文も変わります。'), ('単体テストの代わりに、Amazon Bedrock Evaluations のジョブを毎回実行する', '回答の品質を評価する機能です。エラーの処理など、コードの動作は確認できません。')], '単体テストはモックで行い、回答の品質は評価データで確認します。')]),

dict(skill='2.5.5',
 t='|プロンプトチェーン|で、手順が決まった処理を実行する',
 wrong='すべてをエージェントで処理する',
 right='プロンプトチェーンで順に処理する',
 need='商品の案内を、低いコストで、毎回同じ手順で作りたい',
 cmp='''
 i=s3:商品の情報 | g-=ci-agent:エージェント／ツール 41 個 & p+=sfn:決まった 4 つの手順 | b=bedrock:基盤モデル
 . | o=users:企画の担当 | .
 - i>g; g>b both bad 平均 23 回; g>o 64 円・3 分
 + i>p; p>b both 手順ごと; p>o 9 円・22 秒''',
 prob='手順が決まっている案内の作成に、ツール 41 個のエージェントを使った。平均 23 回モデルを呼び出し、1 件に 64 円と 3 分かかった',
 key='「順番が決まっている」「前の出力を次の入力に使う」→ プロンプトチェーン（Bedrock Flows か Step Functions）',
 kw=('質問に合う専門のエージェントに、会話を振り分けたい', 'AWS Agent Squad', '分類器が、会話の履歴とエージェントの説明から 1 つを選ぶ'),
 d='''場 規約に沿うコードを速く作れるようになり、商品の案内を作るエージェントも開発しました。社内の API を、41 個のツールとしてつないでいます。
場 同じ商品を 2 回頼むと、1 回目は 12 回、2 回目は 34 回モデルを呼び出し、文も違います。作業を書き出すと、手順はいつも同じ 4 つでした。
し プロンプトチェーンは、処理を小さな手順に分け、前の出力を次のプロンプトに渡す設計です。手順の間で、結果を検証できます。
し 次の手順をモデルに考えさせないので、呼び出しの回数が減り、1 件 9 円・22 秒になりました。
ほ 結果によって次の手順が変わる調査には、エージェントが向きます。
試 「1 つの長いプロンプトで、後半の条件が守られない」→ 手順ごとにプロンプトを分け、プロンプトチェーンにします。''',
 fig=dict(title='商品の案内を、|抽出 → 作成 → 確認 → 修正|の順に作る', g='''
 . | a=ci-agent:Strands Agents／足りない事実の調査 | . | c1=lambda:AWS Lambda／法令と事実の確認 | . | .
 i=s3:Amazon S3／商品の情報 | e=lambda:AWS Lambda／事実の抽出 | w=bedrock:Amazon Bedrock／案内文の作成 | r=ci-loop:修正／2 回まで | j=ci-split:Choice ステート／合格か | o=users:企画の担当／案を選ぶ
 . | . | . | c2=bedrock:Amazon Bedrock／表現の確認 | . | .
 [region] * -o [sfn] a e w c1 c2 r j
 i>e 1; e>a 2 both; e>w 3; w>c1 4; w>c2; c1>j; c2>j; j>r 5; r>w; j>o 6''', steps=['Lambda 関数が小型のモデルを使い、商品の情報から案内に使う事実だけを、JSON で取り出します。', '足りない項目があるときだけ、ツール 2 個のエージェントが調べます。', '事実がそろったら、全社のゲートウェイを通して、大型のモデルで案内文を作ります。そろわなければ、担当に返します。', 'Parallel ステートで同時に確認します。法令と事実は Lambda 関数、表現はモデルが確認します。', '不合格なら、指摘をプロンプトに加えて修正します。修正は 2 回までです。', '合格した案から、企画の担当が 1 つを選びます。'], d='''し Step Functions は、Lambda 関数なしで Bedrock を呼び出せます。この会社では、上限と記録のために全社のゲートウェイを通します。
し 手順ごとに、必要な大きさのモデルを選べます。抽出は小型、文章の作成は大型のモデルです。
ほ 同じチェーンは Bedrock Flows でも作れます。全社のゲートウェイを通し、手順をコードで管理するので、ここでは Step Functions を使います。
試 「どの手順で誤ったかを特定したい」→ 手順を分け、それぞれの入力と出力を記録します。
注 修正の回数に上限がないと、合格するまで繰り返し、コストが増え続けます。'''),
 code=dict(title='|足りない事実の調査|だけに、エージェントを使う', sec='Python ・ Strands Agents', cap='事実を取り出し、足りない項目だけをエージェントが調べる関数', lang='python', src='''from strands import Agent, tool
from common import gateway

@tool
def search_spec(sku: str, item: str) -> str:
    """商品の仕様書から、項目の値と出典を返す。"""
    return spec_index.search(sku, item)

def handler(event, context):                  # 手順 1：事実の抽出
    facts = gateway.ask("small", "extract_facts", event, schema=FACTS)
    if not facts["missing"]:
        return {"ok": True, "facts": facts}   # エージェントは使わない

    finder = Agent(model=gateway.model("small"),
                   tools=[search_spec, ask_maker],
                   system_prompt="足りない項目だけを調べる。推測で書かない。")
    found = finder(f"商品 {event['sku']} の {facts['missing']} を調べる。")
    facts = gateway.ask("small", "merge", [facts, str(found)],
                        schema=FACTS)
    return {"ok": not facts["missing"], "facts": facts}''', marks=[(12, 'エージェントは使わない', '事実がそろっていれば、モデルの呼び出しは 1 回で終わります。'), (15, 'tools', 'ツールを 2 個に絞ります。モデルが選び間違えにくくなります。'), (20, 'ok', '事実がそろったかを返します。そろわなければ、案内文を作らずに担当へ返します。')], d='''し Strands Agents は、モデル・ツール・プロンプトを渡すだけでエージェントを作れる、オープンソースの SDK です。
し 関数に `@tool` を付けると、関数の説明と引数の型から、ツールの定義が作られます。
し `common.gateway` は社内の共通の関数です。エージェントの呼び出しも、全社のゲートウェイを通します。
ほ LangGraph などのフレームワークも使えます。試験ガイドは、Strands Agents と AWS Agent Squad を例に挙げています。
注 エージェントには、ターン数やトークン数の上限を設定します。調査が終わらないときに、担当へ回せます。'''),
 table=dict(title='処理の特徴に合わせて、|エージェントの設計パターン|を選ぶ', cols=['処理の特徴', '設計パターン', '例'], rows=[('順番が決まっている', 'プロンプトチェーン', '抽出 → 作成'), ('種類によって担当が違う', 'ルーティング', '返品・配送・在庫の質問'), ('互いに影響しない', '並列化', '法令と表現の確認'), ('合格の基準が決まっている', '評価と修正の繰り返し', '翻訳・案内文'), ('次の手順が結果で変わる', 'エージェント', '障害の原因の調査')], hi=0, d='''し パターンは組み合わせられます。この例は、チェーンの中に、並列化と、評価と修正の繰り返しを入れています。
ほ AWS Agent Squad は、会話を分類し、合うエージェントに渡すフレームワークです。ルーティングのパターンに当たります。
ほ Strands Agents では、まとめ役のエージェントが、専門のエージェントをツールとして呼び出すこともできます。
試 2.5.5 の例の「Step Functions でエージェントの設計パターンを管理」とは、分岐・並列・繰り返し・人の承認を、ステートで定義することです。'''),
 quiz=[('法務部が、契約書から要点を抽出し、その要点からリスクのある条項を調べ、最後に要約を作る。順番は毎回同じで、手順ごとに結果を検証してから次に進みたい。コストも抑えたい。どうするか。', [('Step Functions でプロンプトチェーンを作り、手順の間に検証を入れる', '毎回同じ手順で動き、誤りが起きた手順も特定できます。'), ('Strands Agents のエージェントに、3 つの作業をツールとして渡す', 'ツールを使う順番を、モデルが決めます。順番が変わることがあり、モデルの呼び出しも増えます。'), ('1 つのプロンプトに 3 つの作業を書き、構造化出力で結果を受け取る', '結果の形式はそろいますが、途中の結果を検証してから次に進めません。'), ('Step Functions の Parallel ステートで、3 つの作業を同時に実行する', '条項の確認と要約には、前の作業の結果が必要です。同時には実行できません。')], '順番が決まった処理は、プロンプトチェーンにして、手順の間で検証します。'), ('会話の画面は 1 つで、返品・配送・商品の 3 つの専門エージェントがある。質問の内容と会話の履歴から、担当するエージェントを選ぶ処理を、オープンソースのフレームワークで作りたい。どれを使うか。', [('AWS Agent Squad', '分類器が、エージェントの説明と会話の履歴から、担当する 1 つを選びます。'), ('Step Functions の Parallel ステート', '3 つを同時に実行するステートです。担当する 1 つを選ぶ処理ではありません。'), ('Bedrock のインテリジェントプロンプトルーティング', '同じモデルファミリーの中から、モデルを選ぶ機能です。エージェントは選びません。'), ('Amazon EventBridge のルール', 'イベントの項目の値で送り先を決めます。会話の意味や履歴では選べません。')], '会話を分類して専門のエージェントに渡すのは、AWS Agent Squad です。')]),

dict(skill='2.5.6 2.4.3',
 t='|CloudWatch Logs Insights|で、プロンプトと回答を検索する',
 wrong='ログを 1 件ずつ目で読む',
 right='Logs Insights のクエリで絞り込む',
 need='生成 AI の不具合を、どのオンコール担当者でも早く調べたい',
 cmp='''
 o=users:オンコール担当者 | l=logs:呼び出しのログ | b=bedrock:基盤モデル
 . | q+=ci-search:12 の保存したクエリ | .
 - b>l; o>l bad 3 時間 40 分
 + b>l; o>q 14 分; q>l 検索と集計''',
 prob='ログを 1 件ずつ読み、調べ方も人によって違った。調査に平均 3 時間 40 分かかり、同じ原因を 4 回調べていた',
 key='「プロンプトと回答を検索・集計して、不具合を調べる」→ モデル呼び出しのログ記録と CloudWatch Logs Insights',
 kw=('コンソールに出た AWS のエラーの原因と、直し方を知りたい', 'AWS assistant のエラーの診断（コンソールの旧 Amazon Q）', 'IAM の権限エラーや、Lambda などの一般的なエラーに対応する'),
 d='''場 設計のパターンがそろい、生成 AI を使う部門は 31、エージェントも 31 になりました。ある夜「回答に社内の商品コードが出る」と連絡が入ります。
場 オンコール担当者は、ログを上から読み、朝に原因を見つけました。先月、別の担当が 5 時間かけて見つけた原因と同じです。記録は、本人のメモにだけありました。
し モデル呼び出しのログには、入力と出力の本文・モデル ID・トークン数・リクエスト ID が、JSON で残ります。
し Logs Insights は、このログをクエリで検索・集計します。12 のクエリを保存して共有し、調査は平均 14 分になりました。
ほ AWS CloudTrail は、だれがいつ API を呼び出したかの記録です。プロンプトの本文は残りません。
試 「どの変更の後に、品質が下がったか」→ 呼び出しにプロンプトのバージョンを付け、ログをバージョンごとに集計します。''',
 fig=dict(title='不具合の原因を、|アラーム → トレース → ログ|の順に絞り込む', g='''
 . | n=sns:Amazon SNS／アラームの通知 | w=cloudwatch:CloudWatch アラーム／エラーと遅延 | .
 o=users:オンコール担当者 | x=xray:AWS X-Ray／失敗した処理 | a=lambda:AWS Lambda／アプリとエージェント | b=bedrock:Amazon Bedrock／基盤モデル
 . | q=logs:CloudWatch Logs Insights／12 の保存したクエリ | l=bedrock:モデル呼び出しのログ記録／入力と出力の本文 | e=ci-list:評価データ／再発を防ぐテスト
 [region] * -o
 a>b; a>w dash; a>x dash; b>l 1 dash; w>n dash; n>o 2 dash; x>o 3; l>q; q>o 4; l>e 5''', steps=['タスク 1.1 で有効にしたモデル呼び出しのログ記録が、入力と出力の本文を CloudWatch Logs に保存します。', 'アラームの通知で、エラーが起きた時刻とアプリを確認します。', 'トレースで、検索・モデル・ツールのどの処理で起きたかを特定し、リクエスト ID を取得します。', 'リクエスト ID を保存したクエリに入れ、プロンプトと回答の本文を表示します。', '同じ入力とプロンプトのバージョンで再現します。直したら、評価データに加えます。'], d='''し 記録の対象は `bedrock-runtime` の呼び出しです。同じ API でも、`bedrock-mantle` のエンドポイントの呼び出しは記録されません。
し CloudWatch Logs に残る本文は 100 KB までです。S3 バケットを指定すると、超える本文はそこに保存されます。
し 商品コードの混入は、エラーにならないのでアラームでは見つかりません。連絡のあった時刻とアプリから、ログを直接検索します。
ほ CloudWatch investigations は、AI エージェントがメトリクス・ログ・トレースを調べ、原因の仮説を示す機能です。
試 「1 件のリクエストが、どのサービスで失敗したか」→ X-Ray、「同じ失敗が何件あるか」→ Logs Insights です。
注 ログ記録は、初期設定では無効です。有効にする前の呼び出しは、後から調べられません。
注 X-Ray の SDK とデーモンは、メンテナンスモードです。新しいアプリの計測には、OpenTelemetry を使います。'''),
 code=dict(title='よく使う 3 つのクエリを、|Logs Insights| に保存する', sec='Logs Insights QL ・ モデル呼び出しのログ', cap='商品コードの混入・途切れた回答・1 件の本文を調べるクエリ', lang='sql', src='''# 1. 社内の商品コードが出た回答を、プロンプトのバージョンごとに数える
fields output.outputBodyJson.output.message.content.0.text as answer
| filter answer like /MK-[0-9]{6}/
| stats count(*) as hits, min(@timestamp) as first_seen
    by requestMetadata.app, requestMetadata.prompt_version
| sort hits desc

# 2. 最大トークン数で途切れた回答を、アプリごとに数える
filter output.outputBodyJson.stopReason = "max_tokens"
| stats count(*) as truncated, avg(output.outputTokenCount) as tokens
    by requestMetadata.app, modelId
| sort truncated desc

# 3. 1 件のリクエストの、プロンプトと回答を表示する
fields @timestamp, modelId,
       input.inputBodyJson.messages.0.content.0.text as prompt,
       output.outputBodyJson.output.message.content.0.text as answer
| filter requestId = "{{request_id}}"''', marks=[(3, 'like', '回答の本文を、正規表現で検索します。商品コードの形式の文字だけが対象です。'), (5, 'prompt_version', '呼び出しに付けたバージョンです。どの変更の後に起きたかが分かります。'), (18, 'request_id', '実行するときに、トレースで見つけたリクエスト ID を入力します。')], d='''し `requestMetadata` は、Converse などの呼び出しに付ける任意のキーと値です。アプリの名前とプロンプトのバージョンを入れます。
し `{{request_id}}` は、保存したクエリのパラメータです。クエリを書き直さずに、値だけを変えて実行できます。
ほ Logs Insights は、OpenSearch の PPL と SQL でも書けます。パラメータは、Logs Insights QL だけの機能です。
注 3 つのクエリは 1 つずつ実行します。本文の項目の名前は、呼び出しに使う API とモデルによって違います。'''),
 table=dict(title='生成 AI の不具合の症状から、|最初に確認するデータ|を選ぶ', cols=['症状', '最初に確認するデータ', 'よくある原因'], rows=[('回答が途中で切れる', '応答の stopReason', '最大トークン数の不足'), ('ある日から品質が下がった', 'プロンプトのバージョンと公開日', 'プロンプト・モデル・文書の変更'), ('ときどき失敗する', '429 と 5xx の件数', 'クォータの超過'), ('事実と違う回答をする', '検索で取得したチャンク', '正しい文書が検索されていない'), ('コストが増えた', 'アプリごとの入力トークン数', '会話の履歴の送りすぎ')], hi=1, d='''し 原因と使ったクエリは、共有の一覧に残します。次のオンコール担当者は、症状から同じクエリを選べます。
ほ 2.5.6 の例に、Amazon Q Developer で生成 AI のエラーのパターンを見つける方法があります。今のコンソールでは、AWS assistant がエラーを診断します。
ほ AWS assistant の診断は、AWS のエラーの調査に使います。回答の質が下がった原因は、ログの本文で調べます。
注 ログの本文には、個人情報が含まれることがあります。読める人の制限とマスクは、タスク 3.2 で扱います。'''),
 quiz=[('Bedrock を使うアプリで、回答の品質が下がった時期と原因を調べたい。プロンプトと回答の本文を検索し、プロンプトのバージョンごとに集計する。運用の負担を最も少なくするには、どうするか。', [('モデル呼び出しのログを CloudWatch Logs に保存し、Logs Insights のクエリで集計する', '本文と、呼び出しに付けたメタデータを、サーバーなしで検索・集計できます。'), ('AWS CloudTrail の証跡で、InvokeModel のイベントを検索する', '呼び出した人と時刻の記録です。プロンプトと回答の本文は残りません。'), ('AWS X-Ray のトレースで、応答の遅い処理を探す', '処理の時間とエラーを調べる方法です。回答の内容は集計できません。'), ('Lambda 関数で本文を Amazon RDS に保存し、SQL で集計する', '同じ集計はできますが、関数とデータベースの運用が増えます。')], '本文の検索と集計は、モデル呼び出しのログと Logs Insights で行います。'), ('API Gateway、2 つの Lambda 関数、Bedrock を通るアプリで、1 件のリクエストだけが失敗した。失敗した処理と、そのときの本文を、オンコール担当者が順に調べられるようにしたい。どうするか。', [('X-Ray のトレース ID を全サービスに引き継ぎ、アプリのログにも同じ ID を記録する', 'トレースで失敗した処理を見つけ、同じ ID でログを検索できます。'), ('CloudWatch のメトリクスで、サービスごとのエラーの数を比べる', 'エラーの多いサービスは分かりますが、1 件のリクエストは追えません。'), ('モデル呼び出しのログだけを有効にし、Logs Insights で検索する', '記録されるのは Bedrock の呼び出しだけです。API Gateway や Lambda で失敗したリクエストは残りません。'), ('AWS CloudTrail のイベント履歴で、API の呼び出しを検索する', 'だれがどの API を呼び出したかの記録です。リクエストの流れと本文は分かりません。')], '1 件のリクエストは、トレース ID で全サービスのログと結び付けます。')])]
SERVICES = [('amplify', 'AWS Amplify', '会話の画面・API・履歴を 1 つの定義で作る'),
 ('bedrock', 'Amazon Bedrock Flows', 'プロンプトと検索を、コードを書かずにつなぐ'),
 ('bedrock', 'Amazon Bedrock Data Automation', '書類から項目と信頼度を取り出す'),
 ('sfn', 'AWS Step Functions', '読み取り・照合・人の確認の順番を管理する'),
 ('kiro', 'Kiro', 'スペックと規約から、コードとテストを作る'),
 ('ci-agent', 'Strands Agents', 'エージェントを作る（会話の振り分けは AWS Agent Squad）'),
 ('quick', 'AWS Quick', '社員が社内のデータに質問し、定型の作業を自動化する'),
 ('logs', 'CloudWatch Logs Insights', 'プロンプトと回答のログを検索・集計する')]
SOURCES = ['https://docs.aws.amazon.com/bedrock/latest/userguide/count-tokens.html|Bedrock：CountTokens',
 'https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html|Bedrock：Converse API と stopReason',
 'https://docs.amplify.aws/react/ai/conversation/|AWS Amplify：会話のルートとコンポーネント',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/flows.html|Bedrock：Bedrock Flows',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/bda.html|Bedrock：Bedrock Data Automation',
 'https://kiro.dev/docs/steering/|Kiro：ステアリング',
 'https://aws.amazon.com/blogs/devops/amazon-q-developer-end-of-support-announcement/|Amazon Q Developer の終了と Kiro への移行',
 'https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html|Amazon Q Business の新規受付の終了',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html|Bedrock：モデル呼び出しのログ記録']
