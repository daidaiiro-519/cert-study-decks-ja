# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その5（タスク 2.5：アプリケーションの統合と開発の道具）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='aip-2e', task='2.5', title='アプリケーションの統合と開発の道具', part_title='分野2 その5', task_ja='アプリケーションの統合のパターンと、開発の道具を使う',
 hero=('使う人にも、', '作る人にも使いやすく'), hero_sub='AWS Amplify・Amazon Bedrock Flows・Amazon Quick・Kiro・Strands Agents・AWS Step Functions・CloudWatch Logs Insights',
 intro='呼び出し方は整いました。けれども、使うのは一部の部署だけです。店の人は画面に入れず、企画の人は開発の順番を待ち、開発の人は同じコードを書いています。このデッキでは、生成 AI 向けの API、画面の部品、ノーコードの入口、業務システムの強化、開発の道具、設計パターンの組み合わせ、調査の速め方を扱います。',
 how_title='広げるしくみは、|使う・作る・直す|の 3 つ',
 how=[('1. 使う', 'blue', 'amplify:画面の部品|すぐ使える -> users:現場|店・企画', ['生成 AI 向けの部品で、画面を作ります。', 'API の約束を、1 つの文書にします。', '企画の人は、つなぐだけで作れます。']),
      ('2. 作る', 'purple', 'kiro:仕様から|要件・設計 -> ci-code:コード|テストつき', ['仕様を先に書き、コードとテストを作ります。', '型の決まった設計を、組み合わせます。', '業務の流れに、小さく足します。']),
      ('3. 直す', 'green', 'logs:記録|同じ質問で探す -> ci-search:原因|6 分で', ['よく使う調べ方を、保存しておきます。', '入力・出力・道筋を、番号でつなぎます。', '直した例を、テストに足します。'])],
 how_note='試験ガイドには Amazon Q Developer の名前が出ます。IDE のプラグインは、2026 年 5 月に新規の受付を終え、2027 年 4 月 30 日にサポートを終えます。後継は Kiro です。AWS の画面の中の Amazon Q は続きます。',
 goal='使う部署が、6 から 31 に', back='7 の間違いを直した構成',
 zones=[('使う', 'blue', 1, ['①apigw:生成 AI の API|長さ・時間切れ', '②amplify:画面の部品|店の画面', '③ci-split:つなぐだけ|企画の人が作る']),
        ('作る', 'purple', 1, ['④sfn:業務の流れ|書類・顧客', '⑤kiro:仕様から開発|テストも', '⑥ci-agent:設計パターン|組み合わせ']),
        ('直す', 'green', 1, ['⑦logs:保存した質問|すぐ探せる', '⑦xray:道筋|どの段か', '⑦ci-check:例を足す|同じ失敗を防ぐ'])],
 links=['a>d', 'b>e', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループの、生成 AI の開発と利用の全体図です。左から、使う、作る、直すしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('作れる人を増やし、', '守りは 1 つに'),
 rules=[('長さの上限は、設計で扱う', '入る量を数え、切れたら続きを頼む。エラーにしない'), ('業務の流れに、小さく足す', '読み取り・下書きをモデルに、決定と計算は決まりと人に'), ('決まった手順なら、連鎖で足りる', '次の手を実行中に決めるときだけ、エージェントにする')],
 next='次は「分野3 その1・入力と出力の安全」（タスク 3.1）',
 terms={'AWS Amplify': '画面と、その裏側をまとめて作り、公開するサービス', 'OpenAPI': 'API の形を書く、共通の書式', 'ノーコード': 'プログラムを書かずに、画面の操作で作ること', 'Amazon Bedrock Flows': 'プロンプトやナレッジベースを、図でつないで動かす機能', 'Amazon Quick': '社内のデータへの質問や、作業の自動化を行うサービス', 'Kiro': '仕様を書くところから進める、AWS の AI 開発環境', 'リファクタリング': '動きを変えずに、コードの作りを整えること', 'プロンプトの連鎖': '1 つの仕事を分け、前の答えを次の指示に渡すこと', 'Strands Agents': 'エージェントを作る、AWS のオープンソースの開発キット', 'CloudWatch Logs Insights': 'ログを、質問の文で検索・集計する機能'})
CASES = [
dict(skill='2.5.1', wrong='普通の API と同じ約束で出す', right='長さと時間の約束を足す',
 need='長い入力や、途中で切れた答えを、正しく扱える API にしたい',
 L=[('apigw', '普通の API', ''), ('ci-warn', '長くて失敗', '400'), ('ci-doc', '途中で切れた文', '')], Lc=['切れた文を送信 38 件', '原因が分からない'],
 R=[('ci-list', '① 先に数える', ''), ('ci-loop', '続きを頼む', ''), ('ci-check', '終わり方を返す', '')], Rc=['切れたまま 0 件', '長い文書も通る'],
 prob='答えが長さの上限で切れても「成功」と返す API だったため、店長あての案内が、文の途中で切れたまま 38 店に送られた',
 key='「答えが途中で切れる」→ 停止の理由（stopReason）が max_tokens かを確かめ、長さを直すか、続きを頼む',
 kw=('送る前に、入力のトークン数を知りたい', 'CountTokens API（対応するモデル）', '成功の返事でも、停止の理由は必ず見る'),
 story='振り分けまで整い、API を使う係が増えました。月曜、38 の店に案内が届きます。「今週の特売は、りんご、みかん、それから」。続きがありません。API は「200 成功」と返していました。長さの上限で切れたことは、返事の中の小さな項目にだけ書かれています。だれも、見ていませんでした。',
 fig=dict(title='|数える・返す・続ける|',
  groups=[('n', '生成 AI の API', 1, 0, 3, 2)],
  nodes=dict(q=('ci-doc', '長い依頼', '', 0, 1), c=('ci-list', '数える', 'CountTokens', 1, 1), m=('bedrock', '生成', '', 2, 1), s=('ci-search', '終わり方', '4 種類', 3, 1), z=('ci-check', '完了と返す', '', 4, 1), sp=('ci-split', '分ける・要約', '入りきらない', 1, 2), k=('ci-loop', '続きを頼む', '2 回まで', 3, 2), b=('ci-list', '答えの分を残す', '', 1, 0), t=('ci-list', '時間の予算', '25 秒', 2, 0), x=('ci-warn', '「途中までです」', '', 4, 2), g=('shield', '止めた理由', 'ガードレール', 3, 0), u=('ci-list', '使った量も返す', '', 4, 0)),
  edges=[('q', 'c', None, ''), ('b', 'c', 1, ''), ('c', 'sp', 2, 'bad'), ('c', 'm', None, ''), ('t', 'm', None, ''), ('m', 's', 3, ''), ('s', 'z', None, ''), ('s', 'g', None, ''), ('s', 'k', 4, 'bad'), ('k', 'x', 5, 'bad'), ('z', 'u', None, '')],
  steps=['送る前に数えます。答えの分の空きも、残しておきます。', '入りきらなければ、分けるか、要約してから入れます。', '終わった理由を必ず見ます。「言い切った」「長さで切れた」「止められた」は違います。', '長さで切れたら、続きを頼みます。回数は決めておきます。', 'それでも足りなければ、途中だと伝えます。成功に見せません。']),
 code=dict(title='|終わり方|を、必ず確かめる', sec='Python ・ Amazon Bedrock の Converse', cap='入力を数え、切れたら続きを頼み、理由を返すもの', lang='python',
  src='''LIMIT, ROOM = 200_000, 3_000      # モデルの上限と、答えの分

def generate(messages, more=2):
    n = brt.count_tokens(modelId=MODEL, input={
        "converse": {"messages": messages}})["inputTokens"]
    if n + ROOM > LIMIT:
        raise TooLong(n)                 # 分けて頼む側へ
    text, msgs = "", list(messages)
    for _ in range(more + 1):
        r = brt.converse(modelId=MODEL, messages=msgs,
                         inferenceConfig={"maxTokens": ROOM})
        out = r["output"]["message"]
        text += "".join(c.get("text", "") for c in out["content"])
        why = r["stopReason"]
        if why != "max_tokens":
            break
        msgs += [out, {"role": "user", "content": [
            {"text": "途中で切れました。続きだけを書いてください。"}]}]
    return {"text": text, "complete": why == "end_turn",
            "why": why}''', marks=[(4, 'count_tokens', '文字の数からの見込みでなく、モデルの数え方で数えます。'), (15, 'max_tokens', '長さで切れたときだけ、続きを頼みます。'), (19, 'complete', '言い切ったかどうかを返します。呼ぶ側が、送ってよいか決められます。')], note='数える API は、使えるモデルとリージョンを確かめてください。続きを頼む方法は、JSON の出力には向きません。長さを増やすか、項目を分けます。'),
 table=dict(title='|停止の理由|と、次にすること', cols=['stopReason', '意味', '次にすること'], rows=[('end_turn', '言い切った', 'そのまま使う'), ('max_tokens', '長さの上限で切れた', '続きを頼む・上限を直す'), ('tool_use', '道具を使いたい', '道具を動かし、結果を返す'), ('guardrail_intervened', 'ガードレールが止めた', '決めた文を出す'), ('stop_sequence', '決めた印で止まった', '印の前までを使う')], hi=1),
 quiz=[('Bedrock の答えが、ときどき文の途中で終わる。API のエラーは出ていない。最初に確かめるのはどれか。',
  [('返事の stopReason が max_tokens になっていないか', '長さの上限で切れると、エラーでなく、停止の理由で分かります。'), ('IAM の権限が足りているか', '足りなければ、エラーになります。'), ('リージョンが東京か', '文の長さとは、関係しません。'), ('温度が 0 か', '表現のばらつきの設定です。')]),
  ('利用者が貼り付ける文書の長さは、まちまちである。モデルの入力の上限を超えるエラーを、送る前に防ぎたい。どうするか。',
  [('CountTokens で数え、超えるときは分割か要約をしてから送る', 'モデルと同じ数え方なので、確かに防げます。'), ('文字数が 1,000 を超えたら、いつも断る', '入るはずの文書まで、断ります。'), ('エラーが出るまで、再試行する', '何度送っても、同じ長さです。'), ('答えの最大の長さを、最大にする', '入力の空きが、もっと減ります。')])]),

dict(skill='2.5.2', wrong='会話の画面を一から作る', right='できている部品を使う',
 need='現場の人が使える会話の画面を、少ない手間で早く出したい',
 L=[('ci-code', '手作りの画面', '3 か月'), ('ci-warn', '再接続も履歴も', ''), ('users', '読み上げに未対応', '')], Lc=['店の画面が遅れる', '使えない人がいる'],
 R=[('amplify', '② 部品と裏側', ''), ('cognito', '本人の確認', ''), ('ci-chat', '9 日で公開', '')], Rc=['312 店で使う', '読み上げにも対応'],
 prob='会話の画面・履歴・少しずつの表示・ログインを全部手作りしていたため、3 か月たっても店に出せず、読み上げにも対応していなかった',
 key='「Web やモバイルの開発者が、AI の画面を早く作る」→ AWS Amplify の AI の部品（UI コンポーネント）',
 kw=('モデルの答えの中に、商品の部品を出したい', '応答コンポーネント（データで画面の部品を出す）', '出典・止める・直す・人へ、の 4 つを画面に置く'),
 story='API は、切れたときも正直に伝えるようになりました。次は、店の人の画面です。開発の 2 人が、会話の画面を一から作り始めます。少しずつの表示。履歴。つなぎ直し。ログイン。3 か月後、まだ完成しません。試した店員の 1 人が言いました。「画面の読み上げを使うと、何も聞こえません」。',
 fig=dict(title='|画面の部品|と裏側を、1 つの定義から',
  groups=[('n', 'AWS Amplify', 1, 0, 3, 2)],
  nodes=dict(u=('users', '店の人', '', 0, 1), a=('amplify', '会話の部品', '履歴・少しずつ', 1, 1), s=('appsync', 'つなぐ API', 'リアルタイム', 2, 1), l=('lambda', '会話の処理', '', 3, 1), b=('bedrock', 'モデル', '', 4, 1), c=('cognito', '本人の確認', '', 1, 0), d=('dynamodb', '会話の履歴', '本人だけ', 2, 2), t=('ci-tool', '在庫を調べる', '本人の権限で', 3, 2), r=('ci-cube', '商品の部品', '写真・在庫', 1, 2), h=('ci-chat', '人につなぐ', '', 0, 2), k=('ci-list', '出典・止める', '', 0, 0), g=('shield', 'ガードレール', '', 4, 0)),
  edges=[('u', 'a', None, ''), ('c', 'a', 1, ''), ('a', 's', 2, ''), ('s', 'l', None, ''), ('l', 'b', None, ''), ('s', 'd', 3, ''), ('l', 't', 4, ''), ('a', 'r', 5, ''), ('g', 'b', None, ''), ('u', 'h', None, '')],
  steps=['ログインした人だけが使えます。', '会話の画面は、できている部品です。少しずつの表示と、つなぎ直しが入っています。', '履歴は、本人だけが読めます。', '在庫を調べる道具も、本人の権限で動きます。', '答えの中に、文だけでなく、商品の写真や在庫の部品を出せます。']),
 code=dict(title='|会話の定義|から、画面と裏側を作る', sec='TypeScript ・ AWS Amplify（AI kit）', cap='会話の決まりと使える道具を書き、本人だけに許すもの', lang='typescript',
  src='''// amplify/data/resource.ts
const schema = a.schema({
  Stock: a.model({ sku: a.string(), count: a.integer() })
    .authorization(allow => [allow.authenticated().to(["read"])]),

  shopChat: a.conversation({
    aiModel: { resourcePath: MODEL_ID },
    systemPrompt: "店の人の質問に、規則と在庫をもとに答えます。",
    tools: [ a.ai.dataTool({
      name: "stock_search",
      description: "商品番号から、在庫の数を調べる",
      model: a.ref("Stock"), modelOperation: "list" }) ],
  }).authorization(allow => allow.owner()),
});

// 画面の側
const [{ data: { messages }, isLoading }, send] =
  useAIConversation("shopChat");
return <AIConversation messages={messages}
         isLoading={isLoading} handleSendMessage={send}
         responseComponents={{ StockCard }} />;''', marks=[(9, 'dataTool', 'モデルが、在庫の表を調べられます。読む権限は、使う人のものです。'), (13, 'owner', '会話は、本人だけが読めます。'), (21, 'StockCard', '答えの中に、在庫の部品を出せます。')]),
 table=dict(title='入口の画面を、|使う人|で選ぶ', cols=['使う人', '方法', '手間'], rows=[('自社の Web・アプリの利用者', 'AWS Amplify の部品', '中'), ('社員（社内の文書に質問）', 'Amazon Quick', '小'), ('いつものチャット', 'チャットへの連携', '小'), ('業務の画面の中', '今の画面にボタン（API）', '小〜中'), ('ほかの会社の開発者', 'OpenAPI の文書つき API', '中')], hi=0),
 quiz=[('React の Web アプリに、履歴と少しずつの表示がある AI の会話を、少ない開発で足したい。ログインは Cognito である。どうするか。',
  [('AWS Amplify の AI の会話の機能と、画面のコンポーネントを使う', '履歴・表示・本人の確認が、まとめて用意されています。'), ('会話の画面を、すべて手で作る', '同じ機能を、作り直すことになります。'), ('EC2 に、チャットのサーバーを立てる', '運用の手間が、増えます。'), ('Bedrock のコンソールを、利用者に開いてもらう', '社内の画面を、利用者に渡すことになります。')]),
  ('全社員が、社内の規程や売上のデータに質問できるようにしたい。開発の人は付けられない。どうするか。',
  [('Amazon Quick で、社内のデータにつなぎ、本人の権限で使ってもらう', '作らずに、社内のデータへの質問の入口を用意できます。'), ('Amplify で、画面を一から作る', '開発の人が、必要です。'), ('SageMaker AI で、モデルを学習する', '質問の入口には、なりません。'), ('S3 のファイルを、全員に配る', '探す手間が残り、権限も守れません。')])]),

dict(skill='2.5.2 2.5.5', wrong='小さな変更も開発が作る', right='つなぐ道具を企画に渡す',
 need='企画の人が、守りの中で、自分で流れを作って試したい',
 L=[('users', '企画の 43 件', ''), ('ci-list', '開発の順番待ち', '11 週'), ('ci-warn', '個人の道具で代用', '')], Lc=['古くなって不要に', '守りの外で使う'],
 R=[('ci-split', '③ 図でつなぐ', ''), ('shield', '守りは入ったまま', ''), ('ci-check', '半日で試す', '')], Rc=['自分で 29 件', '公開は検査の後'],
 prob='企画の小さな依頼まで開発が作っていたため、43 件が平均 11 週待ち、待てない人が個人の外部サービスに商品情報を入れていた',
 key='「プロンプトやナレッジベースを、コードなしで図でつなぐ」→ Amazon Bedrock Flows',
 kw=('違うチームが、API の形を先に決めて同時に作りたい', 'OpenAPI の定義を先に書く（API ファースト）', '作るのは自由に、公開は同じ検査を通す'),
 story='店の画面は、9 日で出ました。すると、企画の人から依頼が続きます。「季節の案内文を 3 つ出してほしい」「書き出しだけ変えたい」。どれも小さな変更です。43 件が並び、待ち時間は 11 週。夏の案内の順番が来たのは、秋でした。待てなかった人は、自分の外部サービスに、まだ発表前の商品名を貼っています。',
 fig=dict(title='|企画が作り|、同じ検査で公開',
  groups=[('n', '企画の人が作る（Bedrock Flows）', 0, 0, 3, 1)],
  nodes=dict(i=('ci-doc', '商品の情報', '', 0, 1), p=('bedrock', '案内を 3 つ', 'プロンプト', 1, 1), c=('ci-split', '条件', '酒・薬か', 2, 1), o=('ci-check', '下書き', '', 3, 1), kb=('ci-search', '書き方の決まり', 'ナレッジベース', 1, 0), l=('lambda', '法令の確認', '開発が用意', 2, 0), g=('shield', 'ガードレール', '外せない', 0, 0), t=('ci-list', '例で試す', '20 件', 3, 0), v=('ci-branch', '版', '変えられない', 3, 2), a=('ci-key', '公開の承認', '', 4, 2), z=('users', '全店', '別名で呼ぶ', 4, 1), y=('ci-doc', 'OpenAPI の文書', '', 2, 2)),
  edges=[('i', 'p', None, ''), ('kb', 'p', 1, ''), ('p', 'c', None, ''), ('c', 'l', 2, 'bad'), ('c', 'o', None, ''), ('o', 'v', 3, ''), ('t', 'o', None, ''), ('v', 'a', 4, ''), ('a', 'z', None, ''), ('y', 'v', 5, 'dash')],
  steps=['部品を線でつなぎます。書き方の決まりは、ナレッジベースから入ります。', '酒や薬は、開発が用意した確認の部品を通します。', '試した流れを、版にします。版は後から変わりません。', '公開は、同じ検査と承認を通します。作る自由と、出す責任を分けます。', 'ほかの係が呼べるように、形を OpenAPI に書きます。']),
 code=dict(title='つないだ流れを、|1 つの API|で呼ぶ', sec='Python ・ Amazon Bedrock Flows', cap='企画の人が作った流れを、別名で動かすもの', lang='python',
  src='''ag = boto3.client("bedrock-agent-runtime")

def run_flow(item):
    r = ag.invoke_flow(
        flowIdentifier="season-notice",
        flowAliasIdentifier="live",        # 承認した版を指す
        enableTrace=True,
        inputs=[{ "nodeName": "FlowInputNode",
                  "nodeOutputName": "document",
                  "content": { "document": item } }])
    drafts = {}
    for ev in r["responseStream"]:
        if "flowOutputEvent" in ev:
            e = ev["flowOutputEvent"]
            drafts[e["nodeName"]] = e["content"]["document"]
        if "flowCompletionEvent" in ev:
            why = ev["flowCompletionEvent"]["completionReason"]
            if why != "SUCCESS":
                raise RuntimeError(why)
    return drafts''', marks=[(6, 'live', '別名を呼びます。版を替えても、呼ぶ側は変わりません。'), (7, 'enableTrace', 'どの部品で何が起きたかを、後で見られます。'), (18, 'SUCCESS', '最後まで終わったかを確かめます。')], note='flowIdentifier と別名には、実際には ID か ARN を入れます。'),
 table=dict(title='作り方を、|作る人と複雑さ|で選ぶ', cols=['作る人・仕事', '道具', '向かないこと'], rows=[('企画：文と検索をつなぐ', 'Bedrock Flows', '長く続く処理'), ('社員：毎日の作業の自動化', 'Amazon Quick', '社外の利用者'), ('業務：承認や待ちがある', 'Step Functions', '次の手をモデルが決める'), ('開発：次の手が変わる', 'Strands Agents', '決まった手順だけの仕事'), ('試すだけ', 'Bedrock の画面', '本番')], hi=0),
 quiz=[('マーケティングの担当が、プロンプト・ナレッジベース・条件の分岐を、コードを書かずにつないで試したい。どれを使うか。',
  [('Amazon Bedrock Flows', '画面の図で部品をつなぎ、版と別名で公開できます。'), ('AWS CDK', 'プログラムで書く、構築の道具です。'), ('Amazon SageMaker の学習ジョブ', 'モデルの学習のためのものです。'), ('AWS CodeBuild', 'コードを組み立てて、試験する道具です。')]),
  ('画面のチームと、生成 AI の API のチームが、同時に開発を始めたい。形の食い違いを防ぐには、どうするか。',
  [('OpenAPI で、要求と返事の形を先に決め、そこから見本の返事とクライアントを作る', '約束が 1 つなので、別々に進めても合います。'), ('API が完成してから、画面を始める', '同時に、進められません。'), ('形は口頭で決め、最後に合わせる', '食い違いが、最後に見つかります。'), ('画面が、モデルを直接呼ぶ', '守りと上限を、通りません。')])]),

dict(skill='2.5.3', wrong='業務をまるごとモデルに渡す', right='読む・書く所だけを任せる',
 need='顧客対応や書類の処理を、正しさを保ったまま速くしたい',
 L=[('ci-doc', '請求書の束', ''), ('bedrock', '読む・計算・支払い', ''), ('ci-warn', '桁違いの支払い', '')], Lc=['二重払い 7 件', 'なぜその額か不明'],
 R=[('bedrock', '④ 読み取りだけ', ''), ('lambda', '計算と照合', ''), ('users', '合わない分は人', '')], Rc=['86% が自動', '誤払い 0 件'],
 prob='請求書の読み取りから計算・支払いの判断まで、1 つの指示でモデルに任せたため、桁の違う支払いと二重払いが 7 件起きた',
 key='「書類の処理の流れを、段ごとに・人の確認つきで」→ Step Functions ＋ モデル（読み取り）＋ Lambda（照合）',
 kw=('問い合わせの要約や返信の下書きを、CRM に足したい', 'Lambda ＋ Bedrock を、CRM の出来事から呼ぶ', '計算・照合・支払いは、決まったプログラムで'),
 story='企画の人は、自分で流れを作っています。次は、経理でした。請求書が毎月 4,200 枚届きます。「読んで、計算して、支払ってよいか決めて」。1 つの指示で、全部を頼みました。ほとんどは合っています。けれども、7 件の支払いが違いました。一、十、百。1 つの丸を、モデルは読み落としていたのです。',
 fig=dict(title='|読むのはモデル、決めるのは決まり|',
  groups=[('n', 'AWS Step Functions', 1, 0, 3, 2)],
  nodes=dict(d=('s3', '請求書', '4,200 枚', 0, 1), r=('bedrock', '読み取る', '画像 → JSON', 1, 1), c=('lambda', '足し算・照合', '発注の記録と', 2, 1), p=('ci-split', '合うか', '', 3, 1), z=('ci-check', '支払いの予定へ', '86%', 4, 1), s=('ci-code', '項目の形', '根拠の場所も', 1, 0), dup=('dynamodb', '二重の番号', '', 2, 0), h=('users', '経理の人', '違う所に印', 3, 2), k=('ci-list', '直した記録', '見本に足す', 2, 2), cr=('ci-chat', '顧客対応にも', '要約と下書き', 0, 2), m=('cloudwatch', '人に回る割合', '', 4, 2), tr=('ci-list', '判断の記録', '', 3, 0)),
  edges=[('d', 'r', None, ''), ('s', 'r', 1, ''), ('r', 'c', 2, ''), ('dup', 'c', None, ''), ('c', 'p', 3, ''), ('p', 'z', None, ''), ('p', 'h', 4, 'bad'), ('p', 'tr', None, ''), ('h', 'k', 5, ''), ('h', 'm', None, '')],
  steps=['決めた形で読み取ります。書類のどこに書いてあったかも、返させます。', '足し算と、発注の記録との照合は、プログラムで行います。', '合えば進み、合わなければ止まります。モデルの「たぶん」では進みません。', '人には、違う所だけを見せます。全部を読み直しません。', '直した内容を、次の見本とテストに足します。']),
 code=dict(title='読み取りの後に、|照合と人|を置く', sec='AWS Step Functions ・ 書類の処理', cap='読む・照合する・分ける・人を待つ、の流れ', lang='json',
  src='''"Read": { "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Parameters": { "FunctionName": "read-invoice",
                  "Payload.$": "$" },
  "ResultSelector": { "v.$": "$.Payload" },
  "ResultPath": "$.read", "Next": "Check" },
"Check": { "Type": "Task",
  "Resource": "arn:aws:states:::lambda:invoke",
  "Parameters": { "FunctionName": "check-against-order",
                  "Payload.$": "$.read.v" },
  "ResultSelector": { "ok.$": "$.Payload.ok" },
  "ResultPath": "$.check", "Next": "Same?" },
"Same?": { "Type": "Choice", "Choices": [ {
    "Variable": "$.check.ok", "BooleanEquals": true,
    "Next": "Schedule" } ], "Default": "Person" },
"Person": { "Type": "Task",
  "Resource":
    "arn:aws:states:::sqs:sendMessage.waitForTaskToken",
  "Parameters": { "QueueUrl": "${Queue}", "MessageBody": {
      "token.$": "$$.Task.Token", "item.$": "$" } },
  "TimeoutSeconds": 259200, "Next": "Schedule" }''', marks=[(9, 'check', '足し算と照合は、モデルでなくプログラムです。'), (15, 'Default', '合わないものは、すべて人に回ります。'), (18, 'TaskToken', '人が答えるまで、流れが止まって待ちます。')]),
 table=dict(title='業務を、|モデルに任せる所|と任せない所に', cols=['業務', '任せる', '任せない'], rows=[('請求書', '読み取り・項目の抜き出し', '計算・照合・支払い'), ('顧客対応（CRM）', '要約・下書き・分類', '返金の決定・送信'), ('契約書', '条項の比べ・要点', '法律の判断'), ('社内の質問', '探して、出典つきで答える', '人事の決定'), ('週の報告', '文章にする', '数字の集計')], hi=0),
 quiz=[('請求書の処理を自動にする。読み取り、発注との照合、金額が合わないときの人の確認、後からの説明が必要である。どうするか。',
  [('Step Functions で段を分け、読み取りはモデル、照合は Lambda、合わないものは人の確認を待つ', '段ごとに記録が残り、決まりで照合できます。'), ('1 つのプロンプトで、支払いまで全部決めさせる', '計算の誤りを止められず、説明もできません。'), ('全部を、人が手で入力する', '自動に、なりません。'), ('照合を、もう 1 つのモデルに「合っていますか」と聞く', '足し算と照合は、プログラムが確かです。')]),
  ('顧客管理のシステム（CRM）で、担当が問い合わせの長い履歴を読むのに時間がかかる。CRM は変えずに速くしたい。どうするか。',
  [('問い合わせの出来事をきっかけに Lambda が Bedrock で要約し、CRM の API で要約の欄に書く', '今の画面のまま、読む時間を減らせます。'), ('CRM を、作り直す', '変えたくない、という条件に合いません。'), ('担当に、別の画面へ写してもらう', '手間が増え、情報も外に出ます。'), ('履歴を、短く消す', '必要な記録が、なくなります。')])]),

dict(skill='2.5.4', wrong='コードをその場で頼んで貼る', right='仕様とテストから作る',
 need='開発を速くしながら、品質と決まりを守りたい',
 L=[('ci-chat', '「作って」', ''), ('ci-code', '貼り付け', ''), ('ci-warn', '古い書き方・鍵入り', '')], Lc=['直しに 2 倍の時間', 'テストなし 71%'],
 R=[('ci-doc', '⑤ 仕様を先に', ''), ('kiro', '決まりを読む', ''), ('ci-check', 'テストつき', '')], Rc=['作る時間 45% 減', '戻し 1 件'],
 prob='思いつきの頼み方でコードを作って貼っていたため、会社の決まりと違う書き方や、テストのないコードが増え、直しに倍の時間がかかった',
 key='「仕様から、設計・コード・テストまで。会社の決まりも守らせたい」→ Kiro（仕様・ステアリング・フック）',
 kw=('古い Java を、新しい版に上げたい', 'AWS Transform（または Kiro）で移行を助ける', '作ったコードも、人のコードと同じ検査を通す'),
 story='経理の流れは、正しく動いています。作る仕事が増え、開発の 9 人は、AI にコードを頼むようになりました。「再試行の処理を作って」。貼り付けると、動きます。けれども 3 週間後、同じ処理が 5 とおり見つかりました。1 つには鍵が書かれ、2 つは古い書き方です。直す時間が、書く時間を超えていました。',
 fig=dict(title='|仕様 → 設計 → 作業 → 検査|',
  groups=[('n', 'Kiro（開発の環境）', 1, 0, 3, 2)],
  nodes=dict(q=('users', '開発の人', '', 0, 1), r=('ci-doc', '1. 要件', 'いつ・何を', 1, 1), d=('ci-list', '2. 設計と作業', '人が確かめる', 2, 1), c=('ci-code', '3. コードとテスト', '', 3, 1), p=('codepipeline', '公開の流れ', '7 つの検査', 4, 1), s=('ci-key', '会社の決まり', 'ステアリング', 1, 0), m=('ci-tool', 'AWS の文書', 'MCP', 2, 0), h=('ci-loop', '保存のたびに', 'フックで試験', 3, 0), t=('awstransform', '古いコード', '版を上げる', 2, 2), w=('ci-check', '人が読む', '', 3, 2), k=('ci-warn', '鍵を入れない', '', 4, 0), u=('ci-list', '戻しの数を見る', '', 4, 2)),
  edges=[('q', 'r', None, ''), ('s', 'r', 1, ''), ('r', 'd', 2, ''), ('m', 'd', 3, ''), ('d', 'c', None, ''), ('h', 'c', 4, ''), ('c', 'w', None, ''), ('c', 'p', 5, ''), ('k', 'p', None, ''), ('p', 'u', None, '')],
  steps=['会社の決まりを、ファイルに書いて置きます。毎回、頼み文に書きません。', '要件と設計を先に作り、人が確かめます。直すなら、ここがいちばん安いです。', 'AWS の新しい文書を読ませます。古い書き方が減ります。', '保存のたびに、形の検査とテストが動きます。', '人のコードと同じ検査を通します。AI が作ったものを、特別に扱いません。']),
 code=dict(title='|会社の決まり|を、開発の環境に渡す', sec='Kiro のステアリング ・ .kiro/steering/genai.md', cap='生成 AI のコードで、いつも守らせること', lang='yaml',
  src='''---
inclusion: fileMatch
fileMatchPattern: "src/genai/**/*.py"
---
# 生成 AI のコードの決まり

- モデルは `common.gateway.ask()` で呼ぶ。
  boto3 の bedrock-runtime を、直接作らない。
- モデルの ID を、コードに書かない。別名（small, large）を使う。
- 再試行は common の設定だけ。自分でくり返しを書かない。
- `stopReason` を必ず確かめる。
- 鍵・個人情報・実際の会話を、コードとテストに書かない。

## テスト
- モデルの返事は、記録した見本で置き換える。
- 上限で切れた、断られた、時間切れ、の 3 つを必ず試す。
- 質の評価は `eval/` に例を足す。文の完全一致で比べない。

## 見本
#[[file:src/genai/order/draft.py]]''', marks=[(3, 'src/genai', '生成 AI のコードを触るときだけ、読み込まれます。'), (7, 'gateway', '全社の入口を通す決まりです。5 とおりの書き方がなくなります。'), (15, '見本で', 'テストのたびに、モデルを呼びません。速く、結果も変わりません。')]),
 table=dict(title='開発の仕事を、|道具|で速くする', cols=['仕事', '道具', '確かめること'], rows=[('新しい機能', 'Kiro の仕様（要件・設計・作業）', '人が設計を読む'), ('小さな直し・整理', 'Kiro のチャット', 'テストが先にある'), ('版上げ・移行', 'AWS Transform', '動きが同じ'), ('テストを足す', 'Kiro・フック', '失敗の場合も試す'), ('AWS の画面での調査', 'コンソールの Amazon Q', '根拠のログ')], hi=0),
 quiz=[('開発チームが、AI でコードを作っている。人によって書き方が違い、会社の決まりも守られない。頼み文に毎回書くのは、続かない。どうするか。',
  [('Kiro のステアリングのファイルに決まりを書き、リポジトリで共有する', '全員の環境で、いつも同じ決まりが読み込まれます。'), ('AI の利用を、禁止する', '速さの利点を、なくします。'), ('各自が、好きな頼み文を使う', '今の困りごとが、続きます。'), ('公開した後に、まとめて直す', '直しの手間が、増えます。')]),
  ('生成 AI を呼ぶコードの単体テストが、毎回モデルを呼ぶため、遅く、結果も変わって失敗する。どう直すか。',
  [('モデルの返事を、記録した見本に置き換え、質は別の評価で確かめる', 'コードの動きと、答えの質を、分けて確かめられます。'), ('テストを、なくす', '壊れても、気づけません。'), ('文が完全に同じになるまで、くり返す', '時間と費用が、かかります。'), ('もっと大きなモデルを使う', '遅さとばらつきは、残ります。')])]),

dict(skill='2.5.5', wrong='何でも 1 つの大きな係に', right='仕事の形で型を選ぶ',
 need='仕事に合う設計パターンを選び、必要な所だけを賢くしたい',
 L=[('ci-agent', '道具 41 個の係', ''), ('ci-loop', '平均 23 手', ''), ('ci-warn', '同じ手順でも毎回違う', '')], Lc=['1 件 64 円・3 分', '再現できない'],
 R=[('ci-list', '⑥ 決まりは連鎖', ''), ('ci-split', '並べて見る', ''), ('ci-agent', '迷う所だけ係', '')], Rc=['1 件 9 円・22 秒', '同じ道を通る'],
 prob='手順の決まった仕事まで、道具 41 個の 1 つのエージェントに任せたため、毎回道順が変わり、1 件 64 円・3 分かかっていた',
 key='「手順が決まっている多段の処理」→ プロンプトの連鎖（Bedrock Flows か Step Functions）。エージェントは要らない',
 kw=('専門の係を複数使い、質問に合う係へ渡したい', 'Strands Agents や Agent Squad での協調', '型の順：1 回 → 連鎖 → 振り分け → 並列 → エージェント'),
 story='決まりが行き渡り、開発は速くなりました。勢いに乗って、商品の案内を作る「何でもできる係」が生まれます。道具は 41 個。同じ商品を 2 回頼むと、1 回目は 12 手、2 回目は 34 手。できる文も違います。担当が仕事を書き出すと、手順は、いつも同じ 4 つでした。考える必要は、ほとんどなかったのです。',
 fig=dict(title='|型を重ねる|：連鎖＋並列＋評価',
  groups=[('n', '決まった道（Step Functions）', 0, 0, 3, 2)],
  nodes=dict(i=('ci-doc', '商品の情報', '', 0, 1), f=('bedrock', '1. 事実を抜く', '小さいモデル', 1, 1), w=('bedrock', '2. 書く', '大きいモデル', 2, 1), e=('ci-check', '3. 確かめる', '決まり＋採点', 3, 1), z=('users', '担当が選ぶ', '', 4, 1), a=('ci-split', '並べて：法令', '', 2, 0), b=('ci-split', '並べて：表現', '', 3, 0), g=('ci-warn', '事実が足りない', '止まる', 1, 2), r=('ci-loop', '直しは 2 回まで', '', 3, 2), ag=('ci-agent', '調べものだけ係', '道具 4 個', 1, 0), c=('ci-list', '1 件 9 円', '', 4, 0), h=('ci-search', '例外は人へ', '', 4, 2)),
  edges=[('i', 'f', None, ''), ('ag', 'f', 1, ''), ('f', 'g', 2, 'bad'), ('f', 'w', None, ''), ('a', 'b', 3, 'dash'), ('b', 'e', None, ''), ('w', 'e', None, ''), ('e', 'r', 4, 'bad'), ('e', 'z', 5, ''), ('r', 'h', None, 'bad')],
  steps=['次の手が決まらない「調べもの」だけを、小さな係に任せます。', '段の間に、門を置きます。事実が足りなければ、書き始めません。', '法令と表現は、互いに関係しないので、並べて確かめます。', '直しは 2 回までです。止まる条件を決めます。', '最後は、担当が選びます。']),
 code=dict(title='|連鎖・門・並列|を、組み合わせる', sec='Python ・ Strands Agents と普通の関数', cap='決まった道はプログラムで、調べものだけを係に任せるもの', lang='python',
  src='''from strands import Agent
finder = Agent(model=SMALL, tools=[search_spec, ask_maker],
               system_prompt="足りない事実だけを調べる。")

def make_notice(item):
    facts = ask(SMALL, "extract_facts", item, schema=FACTS)
    if facts["missing"]:
        found = str(finder(f"調べる項目: {facts['missing']}"))
        facts = ask(SMALL, "merge", facts, found, schema=FACTS)
    if facts["missing"]:
        return to_person(item, facts["missing"])       # 門
    text = ask(LARGE, "write", facts)
    for _ in range(3):
        with ThreadPoolExecutor() as ex:
            found = ex.map(lambda check: check(text, facts),
                           (check_law, check_style, check_facts))
            notes = [n for n in found if n]
        if not notes:
            return {"text": text, "ok": True}
        text = ask(LARGE, "revise", text, notes)
    return to_person(item, notes)''', marks=[(2, 'finder', '係に任せるのは、調べものだけです。道具も 2 つに絞ります。'), (11, 'to_person', '事実がそろわなければ、書かずに人へ渡します。'), (14, 'Executor', '3 つの確認を、同時に行います。待ち時間が短くなります。')]),
 table=dict(title='|仕事の形|で選ぶ、5 つの型', cols=['仕事の形', '型', '例'], rows=[('段が決まっている', 'プロンプトの連鎖', '抜き出す → 書く'), ('種類で行き先が違う', '振り分け', '返品・配送・在庫'), ('互いに関係しない', '並列', '法令と表現の確認'), ('基準がはっきり', '書く係と確かめる係', '翻訳・案内文'), ('次の手が決まらない', 'エージェント', '原因の調べもの')], hi=0),
 quiz=[('契約書から、要点を抜き、危ない条項を調べ、要約を書く。順番はいつも同じで、段ごとに結果を確かめたい。どうするか。',
  [('プロンプトの連鎖にし、段の間に検査を置く（Bedrock Flows か Step Functions）', '同じ道を通り、どこで間違えたかも分かります。'), ('道具を 40 個持つ、1 つのエージェントに任せる', '道順が毎回変わり、確かめにくくなります。'), ('1 つの長いプロンプトに、全部を書く', '段ごとの確認が、できません。'), ('モデルを、新しく学習する', '手順の組み立ては、解決しません。')]),
  ('エージェントが、専門の違う 4 つの係に仕事を分け、結果をまとめる。AWS のオープンソースの開発キットで作りたい。どれが合うか。',
  [('Strands Agents の、複数エージェントの協調の型（まとめ役と専門の係）', 'まとめ役が、係を道具として呼ぶ形などを作れます。'), ('Amazon Rekognition', '画像や動画を調べるサービスです。'), ('AWS Glue のクローラー', 'データの表を見つける機能です。'), ('Amazon SNS のトピックだけ', '知らせは送れますが、結果をまとめる役がいません。')])]),

dict(skill='2.5.6 2.4.3', wrong='毎回、違う探し方で調べる', right='決めた質問で、すぐ絞る',
 need='生成 AI の不具合を、だれが当番でも速く調べたい',
 L=[('users', '当番ごとの調べ方', ''), ('logs', 'ログを目で読む', ''), ('ci-warn', '同じ原因を 4 回', '')], Lc=['平均 3 時間 40 分', '詳しい人だけ'],
 R=[('ci-search', '⑦ 保存した質問', ''), ('xray', '番号で道筋へ', ''), ('ci-check', '例をテストに', '')], Rc=['平均 14 分', 'だれでも同じ順'],
 prob='当番ごとに調べ方が違い、入力と出力の記録も残していなかったため、1 件の調査に平均 3 時間 40 分かかり、同じ原因を 4 回調べていた',
 key='「プロンプトと応答を、検索・集計して調べる」→ モデル呼び出しのログ ＋ CloudWatch Logs Insights',
 kw=('AWS のエラーの意味や、設定の誤りを早く知りたい', 'コンソールの Amazon Q（よくある誤りのパターン）', '順番：数字 → 道筋 → 入力と出力 → 再現 → 例を足す'),
 story='型を選ぶようになり、係は 31 の部署で動いています。夜、電話が鳴りました。「答えが途中で英語になる」。当番は、ログを上から読み始めます。朝になって、原因が分かりました。先月、別の当番が 5 時間かけて見つけたものと、同じ原因です。その記録は、本人のメモにだけ残っていました。',
 fig=dict(title='|数字 → 道筋 → 中身 → 例|の順に',
  groups=[('n', '調べる順番', 0, 1, 3, 1)],
  nodes=dict(a=('cloudwatch', '1. 数字', 'いつ・どのモデル', 0, 1), t=('xray', '2. 道筋', 'どの段', 1, 1), l=('logs', '3. 入力と出力', '保存した質問', 2, 1), r=('ci-loop', '4. 同じ入力で再現', '設定も同じ', 3, 1), z=('ci-check', '5. 例をテストに', '', 4, 1), m=('bedrock', '呼び出しのログ', '有効にする', 2, 0), p=('ci-key', '個人情報は伏せる', '', 1, 0), q=('ci-list', '12 の質問', 'だれでも使う', 2, 2), n=('ci-chat', 'Amazon Q に聞く', 'エラーの意味', 1, 2), k=('ci-doc', '原因の一覧', '', 4, 2), v=('ci-branch', '指示の版', '変えた日と重ねる', 3, 0), s=('sns', '当番へ', 'リンクつき', 0, 0)),
  edges=[('s', 'a', None, ''), ('a', 't', 1, ''), ('t', 'l', 2, ''), ('m', 'l', None, ''), ('p', 'm', None, ''), ('q', 'l', 3, ''), ('n', 't', None, 'dash'), ('l', 'r', None, ''), ('v', 'r', 4, ''), ('r', 'z', 5, ''), ('z', 'k', None, '')],
  steps=['まず数字で、いつから、どのモデルかを絞ります。', '道筋で、どの段かを決めます。', '保存した 12 の質問から選びます。書き方を覚えなくてかまいません。', '同じ入力・同じ版で、もう一度起こします。版を変えた日とも重ねます。', '直したら、その例をテストに足します。5 回目は、起きません。']),
 code=dict(title='|よく使う質問|を、保存しておく', sec='CloudWatch Logs Insights ・ モデル呼び出しのログ', cap='長さで切れた呼び出しを、係ごとに数えるもの', lang='sql',
  src='''-- 1. 長さの上限で切れた呼び出し（係ごと）
fields @timestamp, requestId, modelId
| filter output.outputBodyJson.stopReason = "max_tokens"
| stats count(*) as cut,
        avg(output.outputTokenCount) as out_avg
    by requestMetadata.app, modelId
| sort cut desc

-- 2. 入力が、急に長くなった時刻
stats pct(input.inputTokenCount, 95) as p95,
      sum(input.inputTokenCount) as total
    by bin(15m), requestMetadata.app
| sort p95 desc
| limit 20

-- 3. 1 つの要求の、入力と出力
fields @timestamp, input.inputBodyJson.messages.0.content.0.text,
       output.outputBodyJson.output.message.content.0.text
| filter requestId = "ここに要求の番号"''', marks=[(3, 'stopReason', '「途中で切れた」という声は、まずこれで数えます。'), (6, 'app', '呼ぶときに requestMetadata で付けた、係の名前です。'), (18, 'requestId', '道筋で見つけた番号を入れます。その 1 件の中身が見えます。')], note='質問は 1 つずつ実行します。少しずつ返す呼び出しや、大きな本文では、項目の入り方が違うことがあります。本文のログは、読める人を絞ります。'),
 table=dict(title='症状から、|最初に見る所|', cols=['症状', '最初に見る所', 'よくある原因'], rows=[('途中で切れる', 'stopReason', '長さの上限'), ('急に質が落ちた', '指示とモデルの版の日付', '版の変更・文書の更新'), ('ときどき失敗', '断られた数（429）', '上限・再試行'), ('違う答え・作り話', '検索で入った文書', '検索の外れ'), ('費用が増えた', '係ごとの入力の長さ', '履歴のため込み')], hi=1),
 quiz=[('Bedrock を使うアプリで、特定の日から答えの質が落ちた。そのときのプロンプトと応答を検索し、傾向を集計したい。どうするか。',
  [('モデル呼び出しのログを CloudWatch Logs に送り、Logs Insights で検索・集計する', '入力と出力の本文まで、質問の文で調べられます。'), ('CloudTrail で、プロンプトの本文を読む', 'API の操作の記録で、本文の分析には向きません。'), ('Lambda のメモリの使用量を見る', '答えの中身は、分かりません。'), ('AWS Config の履歴を見る', '資源の設定の記録です。')]),
  ('複数の Lambda とモデルを通る生成 AI アプリで、ある 1 件の失敗を調べたい。当番が、段をまたいで追えるようにするには、どうするか。',
  [('X-Ray のトレースの番号を全部の段とログに付け、番号で道筋から本文のログへ移れるようにする', '1 件の失敗を、最初から最後まで追えます。'), ('段ごとに、別々の番号を付ける', 'つながりが、分かりません。'), ('時刻だけで、ログを並べる', '同じ時刻の別の要求が、混ざります。'), ('失敗したら、すぐにモデルを替える', '原因が、分からないままです。')])])]
SERVICES = [('amplify', 'AWS Amplify', '会話の画面と裏側を、まとめて作る'), ('bedrock', 'Amazon Bedrock Flows', 'コードなしで、図でつなぐ'), ('amazonq', 'Amazon Quick・Amazon Q', '社内の質問の入口と、画面での調査'), ('kiro', 'Kiro', '仕様からコードとテストを作る'), ('ci-agent', 'Strands Agents', 'エージェントを作る開発キット'), ('sfn', 'AWS Step Functions', '業務の段と、人の確認'), ('awstransform', 'AWS Transform', '古いコードの移行を助ける'), ('logs', 'CloudWatch Logs Insights', 'プロンプトと応答を検索する')]
SOURCES = [D + x for x in ('bedrock/latest/userguide/count-tokens.html|Bedrock：トークンを数える', 'bedrock/latest/userguide/conversation-inference.html|Bedrock：Converse API と停止の理由', 'bedrock/latest/userguide/flows.html|Bedrock：Flows', 'decision-guides/latest/decision-guides/genai-guide.html|生成 AI のサービスの選び方', 'amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html|Amazon Q Developer：IDE プラグインの終了', 'step-functions/latest/dg/connect-to-resource.html|Step Functions：人の応答を待つ', 'AmazonCloudWatch/latest/monitoring/model-invocations.html|CloudWatch：モデルの呼び出し', 'AmazonCloudWatch/latest/logs/AnalyzingLogData.html|CloudWatch Logs Insights')] + ['https://docs.amplify.aws/react/ai/conversation/ai-conversation/|Amplify：AI の会話の部品', 'https://kiro.dev/docs/steering/|Kiro：ステアリング']
