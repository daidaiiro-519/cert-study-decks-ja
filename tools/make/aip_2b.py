# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その2（タスク 2.2：モデルのデプロイ）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='aip-2b', task='2.2', title='モデルのデプロイ', part_title='分野2 その2', task_ja='基盤モデルの、デプロイの方法を決める',
 hero=('使う量と形で、', '置き方を決める'), hero_sub='Amazon Bedrock・AWS Lambda・Amazon SageMaker AI・LMI コンテナー・Bedrock Model Distillation・Application Auto Scaling・Amazon CloudWatch',
 intro='発注の係は、全国の 380 店で使われ始めました。朝 6 時に 380 店が一斉に動き、昼は静かです。同じころ、本部では、自社で調整したモデルを動かす話も進んでいます。このデッキでは、オンデマンドと予約の選び方、急ぎ具合での分け方、SageMaker AI を使う場面、大きなモデルのメモリと起動、同時の処理、小さなモデルへの移し替え、使わない時間の止め方を扱います。',
 how_title='置き方は、|任せる・合わせる・縮める|で決める',
 how=[('1. 任せる', 'blue', 'bedrock:Bedrock|サーバーなし -> ci-list:料金の形|3 つから', ['まず、使った分だけで始めます。', '量が続くなら、予約の形を比べます。', '急がない分は、安い枠に回します。']),
      ('2. 合わせる', 'purple', 'sagemaker:SageMaker AI|自分のモデル -> ec2:GPU|メモリで選ぶ', ['任せる所にないモデルだけを置きます。', '重みと同時の数から、メモリを計算します。', '起動の時間を、先に測っておきます。']),
      ('3. 縮める', 'green', 'bedrock:大きい|先生 -> ci-check:小さい|仕事に絞る', ['仕事に合う、小さなモデルに教えます。', '簡単なものから順に試します。', '使わない時間は、0 台にします。'])],
 how_note='Bedrock のオンデマンドには、急ぎ具合で選ぶ Priority・Standard・Flex のほかに、量を予約する Reserved と、まとめて処理するバッチ推論があります。使えるモデルとリージョンは、それぞれ違います。',
 goal='推論の費用が、月 4 分の 1 に', back='7 の間違いを直した構成',
 zones=[('任せる', 'blue', 1, ['①bedrock:オンデマンド|まず始める', '①ci-list:予約の量|続く分だけ', '②ci-split:急ぎ具合|4 つの枠']),
        ('合わせる', 'purple', 1, ['③sagemaker:自分のモデル|要る時だけ', '④ec2:メモリの計算|量子化', '⑤ci-loop:同時の処理|まとめて']),
        ('縮める', 'green', 1, ['⑥bedrock:蒸留|先生と生徒', '⑥ci-split:順に試す|小さい方から', '⑦autoscaling:0 台まで|夜は止める'])],
 links=['a>d', 'b>e', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループの、モデルの置き方の全体図です。左から、任せる、合わせる、縮めるしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('任せて始め、', '数字で移す'),
 rules=[('続く量だけを、予約する', '波の上の部分まで予約すると、使わない分に払う'), ('LLM は、メモリと起動の時間で決まる', 'CPU の使用率で台数を増やしても、間に合わない'), ('大きいモデルは、先生として使う', '決まった仕事なら、小さなモデルに教えて置き換える')],
 next='次は「分野2 その3・企業のシステムとの統合」（タスク 2.3）',
 terms={'オンデマンド': '使ったトークンの分だけ払う、予約のない使い方', 'プロビジョンドスループット': '1 分に処理できる量を、時間の料金で買うこと', 'Reserved の枠': 'トークンの量を、1 か月か 3 か月の約束で確保する枠', 'Flex の枠': '急がない要求を、低い料金で処理する枠', 'LMI コンテナー': 'SageMaker AI で、大きなモデルを動かすための用意されたコンテナー', 'KV キャッシュ': '生成の途中の計算を取っておく、GPU のメモリの領域', '連続バッチ処理': '終わった要求から入れ替えて、GPU を空けずに使う方法', '量子化（重み）': '重みの数字を粗くして、使うメモリを減らすこと', '蒸留': '大きなモデルの答えで、小さなモデルを学習させること', 'コールドスタート': '止まっている所から、応答できるまでの待ち時間'})
CASES = [
dict(skill='2.2.1', wrong='一番多い時に合わせて予約', right='続く分は予約、波は使った分',
 need='朝だけ集中する使い方で、断られず、払いすぎない置き方にしたい',
 L=[('ci-list', '朝 6 時の量', ''), ('bedrock', '全部を予約', ''), ('ci-warn', '昼と夜は空き', '')], Lc=['使用率 11%', '月 620 万円'],
 R=[('ci-list', '① 続く分だけ予約', ''), ('bedrock', '波は使った分', ''), ('ci-check', '断られない', '')], Rc=['使用率 78%', '月 210 万円'],
 prob='朝 6 時の最も多い量に合わせて 1 日中の処理量を予約したため、使用率は 11% で、月 620 万円を払っていた',
 key='「量が読めない・始めたばかり」→ オンデマンド。「一定の量が続き、必ず確保したい」→ 予約の形',
 kw=('Bedrock で調整したモデルを、決まった量で確実に動かす', 'プロビジョンドスループット', 'オンデマンドは、Lambda から呼ぶだけで始められる'),
 story='発注の係は、朝 6 時に 380 店で一斉に動きます。初日、1 割の店が断られました。担当は急いで、6 時の量を 24 時間分、予約します。断られることは、なくなりました。月末の請求は 620 万円。グラフを見ると、7 時からは、ほとんど真っ平らでした。',
 fig=dict(title='|底は予約|、|波は使った分|',
  groups=[('n', '1 日の量の形', 1, 0, 1, 2), ('n', '置き方', 2, 0, 2, 2)],
  nodes=dict(m=('cloudwatch', '1 分ごとの量', '4 週間', 0, 1), a=('ci-list', '底', 'いつもある量', 1, 0), b=('ci-list', '波', '朝 6 時', 1, 1), c=('ci-list', '急がない量', '夜の集計', 1, 2), r=('bedrock', '予約の枠', '底の 9 割', 2, 0), o=('bedrock', 'オンデマンド', '使った分', 2, 1), t=('bedrock', 'バッチ推論', '半額の目安', 2, 2), x=('ci-split', '超えた分は', 'オンデマンドへ', 3, 0), q=('sqs', '店の順を散らす', '15 分に分ける', 3, 1), k=('ci-list', '1 か月で見直す', '', 3, 2), z=('ci-check', '月 210 万円', '断られ 0.1%', 4, 1)),
  edges=[('m', 'a', None, ''), ('m', 'b', 1, ''), ('m', 'c', None, ''), ('a', 'r', 2, ''), ('b', 'o', 3, ''), ('c', 't', 4, ''), ('r', 'x', None, ''), ('o', 'q', 5, ''), ('q', 'z', None, ''), ('t', 'k', None, '')],
  steps=['1 分ごとの入力と出力のトークンを、4 週間見ます。', 'いつもある量だけを、予約で確保します。使い切れる分だけです。', '波の部分は、使った分だけのオンデマンドにします。', '急がない量は、バッチ推論に回します。', '波は散らせます。6 時ちょうどの必要はないので、店ごとに 15 分に分けます。']),
 code=dict(title='|底の量|を、数字で決める', sec='Python ・ Amazon CloudWatch', cap='予約する量と、使い切れる割合を計算するもの', lang='python',
  src='''def per_minute(metric):
    r = cw.get_metric_data(StartTime=START, EndTime=END,
        MetricDataQueries=[{"Id": "m", "MetricStat": {
            "Metric": {"Namespace": "AWS/Bedrock",
                "MetricName": metric,
                "Dimensions": [{"Name": "ModelId",
                                "Value": MODEL}]},
            "Period": 60, "Stat": "Sum"}}])
    return np.array(r["MetricDataResults"][0]["Values"])

# 値のない分は 0 として、4 週間の全部の分で考える
v = per_minute("OutputTokenCount")
use = np.zeros(28 * 24 * 60); use[:len(v)] = v

for p in (50, 80, 95, 100):
    cap = np.percentile(use, p)
    used = np.minimum(use, cap).sum()
    rate = used / (cap * len(use)) if cap else 0
    print(f"{p:3}% 点  予約 {cap:8.0f}/分  使用率 {rate:.0%}")''', marks=[(8, '60', '1 分ごとに見ます。予約の量も、1 分あたりで決まるからです。'), (11, '0', '呼び出しのない分は、値がありません。0 を足さないと、量を大きく見積もります。'), (17, 'minimum', '予約の中に収まる量です。使用率が 6〜7 割を切るなら、予約は小さくします。')], note='get_metric_data は、1 回で返る点の数に上限があります。実際には、期間を分けて集めます。'),
 table=dict(title='Bedrock の使い方を、|量の形|で選ぶ', cols=['使い方', '料金', '向く量'], rows=[('オンデマンド', 'トークンの分', '読めない・波がある'), ('Reserved の枠', '確保した量（1 か月・3 か月）', '続く・止められない'), ('プロビジョンドスループット', 'モデルユニットの時間', '調整したモデル・決まった量'), ('バッチ推論', 'オンデマンドの半額', '翌日でよい'), ('クロスリージョン推論', 'オンデマンドと同じ考え方', '波を広く受ける')], hi=0),
 quiz=[('新しい生成 AI の機能を公開する。どれだけ使われるか分からない。サーバーは管理したくない。最初の置き方はどれか。',
  [('Lambda から、Amazon Bedrock をオンデマンドで呼ぶ', '使った分だけの料金で、量の予測が要りません。'), ('6 か月のプロビジョンドスループットを買う', '使われなくても、料金がかかります。'), ('GPU のインスタンスを 10 台、常に動かす', '費用も管理も、大きくなります。'), ('バッチ推論だけを使う', 'その場で返事ができません。')]),
  ('1 分あたりの量を見ると、平日の日中はいつも 40 万トークンで、月に数回だけ 200 万になる。遅れは許されない。最も費用に合う置き方はどれか。',
  [('40 万までを予約し、超える分はオンデマンドで受ける', 'いつも使う分だけを確保し、波には使った分だけ払います。'), ('200 万を、常に予約する', 'ほとんどの時間、8 割が空きます。'), ('全部を、バッチ推論にする', '遅れが許されません。'), ('40 万を超えたら断る', '月に数回、仕事が止まります。')])]),

dict(skill='2.2.1 2.2.3', wrong='全部を同じ速さで処理する', right='急ぎ具合で枠を分ける',
 need='客を待たせず、裏側の仕事の費用も下げたい',
 L=[('bedrock', '全部を標準で', ''), ('ci-warn', '裏側が先を取る', ''), ('ci-chat', '客が待つ', '')], Lc=['客の待ち 9 秒', '裏側も同じ料金'],
 R=[('ci-split', '② 4 つの枠', ''), ('ci-chat', '客を先に', ''), ('ci-list', '裏側は安く', '')], Rc=['客の待ち 1.6 秒', '裏側は半額'],
 prob='夕方の商品の説明の作り直しが、客のチャットと同じ枠で動いて上限を使い、客が 9 秒待たされていた',
 key='「客向けは先に、急がない分は安く」→ サービスティア（Priority・Flex）とバッチ推論',
 kw=('数分の遅れは許せるが、1 件ずつその場で返してほしい', 'Flex の枠', 'バッチ推論は、結果をまとめて S3 で受け取る'),
 story='予約と使った分の組み合わせで、費用は 3 分の 1 になりました。12 月、商品の部門が、説明文を 4 万件作り直します。夕方の 5 時に始めました。ちょうど、客がいちばん問い合わせる時間です。客のチャットは 9 秒。だれも急いでいない 4 万件が、列の先頭にいたのです。',
 fig=dict(title='|だれが待っているか|で、枠を選ぶ',
  groups=[('n', 'Bedrock の枠', 2, 0, 2, 2)],
  nodes=dict(a=('ci-chat', '客のチャット', '人が待つ', 0, 0), b=('ci-agent', '発注の係', '数十秒は可', 0, 1), c=('ci-list', '説明の作り直し', '明日の朝まで', 0, 2), r=('lambda', '枠を決める入口', '用途の名前で', 1, 1), p=('bedrock', 'Priority', '先に処理・高い', 2, 0), f=('bedrock', 'Flex', '後回し・安い', 2, 1), t=('bedrock', 'バッチ推論', 'まとめて', 2, 2), l=('ci-list', '用途ごとの上限', '', 1, 0), w=('cloudwatch', '待ち時間', '用途ごと', 3, 0), n=('ci-loop', '混んだら待つ', '数分まで', 3, 1), s=('s3', '結果', '', 3, 2), y=('ci-list', '費用も用途ごと', '', 4, 1)),
  edges=[('a', 'l', None, ''), ('l', 'p', 1, ''), ('b', 'r', None, ''), ('r', 'f', 2, ''), ('c', 't', 3, ''), ('p', 'w', 4, ''), ('f', 'n', None, ''), ('t', 's', None, ''), ('n', 'y', 5, '')],
  steps=['人が待っているものは、Priority で先に処理します。', '少し待てる係の裏側は、Flex で費用を下げます。', '明日でよい 4 万件は、バッチ推論でまとめて処理します。', '用途ごとに、待ち時間と断られた数を見ます。', '費用も用途ごとに分けて見ます。高い枠を使いすぎていないかが分かります。']),
 code=dict(title='|用途の名前|で、枠を選ぶ', sec='Python ・ Amazon Bedrock（Converse API）', cap='枠と待つ時間を、1 つの表で決めるもの', lang='python',
  src='''PLAN = {
    "chat":     {"tier": "priority", "wait": 20,  "tries": 2},
    "ordering": {"tier": "default",  "wait": 60,  "tries": 3},
    "enrich":   {"tier": "flex",     "wait": 600, "tries": 6}}

CLIENT = {use: boto3.client("bedrock-runtime", config=Config(
            read_timeout=p["wait"],
            retries={"mode": "adaptive",
                     "total_max_attempts": p["tries"]}))
          for use, p in PLAN.items()}

def ask(use, messages):
    r = CLIENT[use].converse(
        modelId=conf(use)["modelId"], messages=messages,
        serviceTier={"type": PLAN[use]["tier"]},
        requestMetadata={"use": use})
    log(use=use, tier=PLAN[use]["tier"],
        ms=r["metrics"]["latencyMs"], **r["usage"])
    return r''', marks=[(4, 'flex', '急がない仕事は、低い料金の枠です。長く待てるようにします。'), (15, 'serviceTier', '要求ごとに枠を選べます。書かないと標準です。'), (16, 'requestMetadata', '用途の名前を記録に残します。後で費用を分けられます。')], note='枠を選べるモデルは、モデルカードで確かめます。オンデマンドの上限は、priority・default・flex で共通です。'),
 table=dict(title='枠を、|待てる時間|で選ぶ', cols=['待てる時間', '枠', '例'], rows=[('数秒（人が待つ）', 'Priority', '客のチャット'), ('数十秒', 'Standard', '社内の係'), ('数分', 'Flex', 'エージェントの裏側・評価'), ('明日まで', 'バッチ推論', '4 万件の説明文'), ('必ず、いつでも', 'Reserved', '止められない業務')], hi=2),
 quiz=[('同じモデルを、客のチャットと、夜でもよい 10 万件の分類で使う。昼に分類を流すと、チャットが断られる。費用も下げたい。どうするか。',
  [('分類はバッチ推論に回し、チャットは Priority などの枠で処理する', '急がない分をまとめて安く処理し、客の分を先に進めます。'), ('両方の再試行を、増やす', '混雑が、もっとひどくなります。'), ('チャットを、バッチ推論にする', '客が、待てません。'), ('分類の指示を長くする', '使う量が、増えます。')]),
  ('エージェントの評価を、日中に少しずつ流す。1 件ずつ結果を見て次を決めるので、バッチには向かない。数分の遅れは許せる。費用を下げるには、どうするか。',
  [('serviceTier に flex を指定して呼ぶ', '1 件ずつ返り、標準より低い料金で処理できます。'), ('serviceTier に priority を指定する', '費用が、上がります。'), ('バッチ推論にまとめる', '結果を見て次を決められません。'), ('プロビジョンドスループットを買う', '少しの量には、割高です。')])]),

dict(skill='2.2.1', wrong='全部を自分のサーバーに置く', right='任せられない物だけ置く',
 need='自分で調整したモデルと、公開のモデルを、合う場所で動かしたい',
 L=[('ec2', '6 つのモデル', ''), ('users', '運用に 3 人', ''), ('ci-warn', '更新が遅れる', '')], Lc=['GPU の空き 70%', '障害は自分で対応'],
 R=[('bedrock', '③ 5 つは任せる', ''), ('sagemaker', '1 つだけ置く', ''), ('ci-check', '同じ入口', '')], Rc=['運用は 0.5 人', '費用は 3 分の 1'],
 prob='6 つのモデルを全部自分の GPU で動かしていたため、運用に 3 人かかり、70% の時間は空いていた',
 key='「独自の重み・特別なライブラリ・サーバーの種類を選びたい」→ Amazon SageMaker AI のエンドポイント',
 kw=('オープンなモデルを自分で調整し、サーバーなしで動かしたい', 'Bedrock の Custom Model Import（対応の形を確かめる）', '任せる所と自分の所を、同じ入口の後ろに置く'),
 story='枠を分けて、客は待たなくなりました。本部の研究の担当には、別の悩みがあります。6 つのモデルを、自分たちの GPU で動かしているのです。「自由にできるから」と始めました。今では 3 人が、毎週の更新と、夜中の障害の対応に追われています。6 つのうち 5 つは、Bedrock にもありました。',
 fig=dict(title='|任せられるか|を、上から順に確かめる',
  groups=[('n', '確かめる順', 1, 0, 1, 2), ('n', '置き場', 2, 0, 3, 2)],
  nodes=dict(m=('ci-list', '6 つのモデル', '', 0, 1), a=('ci-check', 'Bedrock にある？', '', 1, 0), b=('ci-check', '取り込める形？', '', 1, 1), c=('ci-check', '特別な部品が要る？', '', 1, 2), r1=('bedrock', 'Bedrock', '5 つ', 2, 0), r2=('bedrock', 'Import', '対応の形', 2, 1), r3=('sagemaker', 'SageMaker AI', '1 つ', 2, 2), s1=('ci-list', '使った分', '', 3, 0), s2=('ci-list', '動いた時間', '', 3, 1), s3=('ec2', 'GPU を選ぶ', '', 3, 2), g=('lambda', '同じ入口', '用途の名前で', 4, 1), v=('ci-key', 'VPC の中だけ', '', 4, 2), k=('ci-loop', '半年で見直す', '', 4, 0)),
  edges=[('m', 'a', 1, ''), ('m', 'b', None, ''), ('m', 'c', None, ''), ('a', 'r1', 2, ''), ('b', 'r2', 3, ''), ('c', 'r3', 4, ''), ('r1', 's1', None, ''), ('r2', 's2', None, ''), ('r3', 's3', None, ''), ('s2', 'g', 5, ''), ('s1', 'k', None, ''), ('s3', 'v', None, '')],
  steps=['1 つずつ、上から順に確かめます。', 'Bedrock にあるモデルは、そのまま使います。運用が要りません。', '自分で調整した重みでも、対応の形なら取り込めます。', '特別な部品や、独自の作りのモデルだけを、SageMaker AI に置きます。', '使う側からは、どこにあるかを見せません。後で移しても、アプリは変わりません。']),
 code=dict(title='|独自のモデル|を、エンドポイントに置く', sec='Python ・ Amazon SageMaker AI', cap='自分の重みを、VPC の中のエンドポイントで動かすもの', lang='python',
  src='''sm.create_model(
    ModelName="tana-v4", ExecutionRoleArn=ROLE,
    PrimaryContainer={
        "Image": LMI_IMAGE,
        "ModelDataSource": {"S3DataSource": {
            "S3Uri": "s3://minato-models/tana/v4/",
            "S3DataType": "S3Prefix",
            "CompressionType": "None"}},
        "Environment": {"OPTION_MAX_MODEL_LEN": "8192"}},
    VpcConfig={"Subnets": SUBNETS, "SecurityGroupIds": SG},
    EnableNetworkIsolation=True)

sm.create_endpoint_config(
    EndpointConfigName="tana-v4",
    ProductionVariants=[{
        "VariantName": "main", "ModelName": "tana-v4",
        "InstanceType": "ml.g6.2xlarge",
        "InitialInstanceCount": 2,
        "ContainerStartupHealthCheckTimeoutInSeconds": 1200}])
sm.create_endpoint(EndpointName="tana",
                   EndpointConfigName="tana-v4")''', marks=[(8, 'None', '圧縮しないまま置きます。大きなモデルは、展開の時間がむだになります。'), (11, 'Isolation', 'コンテナーから外への通信を止めます。重みが持ち出されません。'), (18, '2', '2 台にして、2 つのアベイラビリティーゾーンに分けます。')]),
 table=dict(title='モデルの置き場を、|自由さと手間|で選ぶ', cols=['置き場', '自由にできること', '手間'], rows=[('Amazon Bedrock', 'モデル・枠を選ぶ', 'ほぼなし'), ('Bedrock の Custom Model Import', '対応の形の、自分の重み', '少ない'), ('SageMaker JumpStart', '公開のモデルを、選んだ GPU で', '中くらい'), ('SageMaker AI（独自）', '重み・部品・GPU の全部', '多い'), ('EC2・EKS に自分で', '全部', 'とても多い')], hi=0),
 quiz=[('研究のチームが、独自の作りの部品を使うモデルを動かしたい。GPU の種類も選び、VPC から外に出さない決まりもある。サーバーの管理は減らしたい。どうするか。',
  [('独自のコンテナーで、Amazon SageMaker AI のエンドポイントに置く', '重み・部品・GPU を選べ、VPC とネットワークの隔離も使えます。'), ('Bedrock のオンデマンドで、似たモデルを使う', '独自の作りのモデルは、動きません。'), ('Lambda に、重みを入れて動かす', 'GPU がなく、大きさの上限も超えます。'), ('API Gateway に、モデルを置く', '入口で、モデルは動かせません。')]),
  ('公開の Llama 系のモデルを、自分で調整した。量は少なく不規則で、サーバーは管理したくない。対応の作りとリージョンであることは確かめた。どうするか。',
  [('Bedrock の Custom Model Import で取り込む', '自分の重みを取り込み、動いた分の料金で、同じ API から呼べます。'), ('GPU のインスタンスを、24 時間動かす', '少ない量には、割高です。'), ('調整をやめ、毎回長い例を入れる', '費用が増え、同じ質になるとは限りません。'), ('Amazon Comprehend に登録する', '生成のモデルを、取り込む所ではありません。')])]),

dict(skill='2.2.2', wrong='普通の ML と同じ設定で置く', right='メモリと起動を計算して置く',
 need='大きなモデルを、メモリ不足や時間切れなしで動かしたい',
 L=[('sagemaker', '140 GB の重み', ''), ('ec2', 'メモリ 96 GB', ''), ('ci-warn', '!メモリ不足', '')], Lc=['起動も時間切れ', '4 日間、動かない'],
 R=[('ci-code', '④ 先に計算', ''), ('ci-file', '量子化で 1/4', ''), ('ci-loop', '起動は 20 分待つ', '')], Rc=['1 回で動く', 'GPU は 4 → 1 台'],
 prob='140 GB のモデルを 96 GB の GPU に置き、起動の確かめも標準の時間のままだったため、4 日間動かせなかった',
 key='「LLM のコンテナーが、メモリ不足・起動の時間切れになる」→ 量子化・GPU の分割と、起動の待ち時間の延長',
 kw=('大きなモデルを、複数の GPU に分けて動かす', 'LMI コンテナーのテンソル並列', 'メモリ＝重み ＋ KV キャッシュ（文脈の長さ × 同時の数）'),
 story='5 つのモデルを Bedrock に移し、運用は楽になりました。残った 1 つは、棚の写真から並べ方を考える、独自の大きなモデルです。担当は、前に作った需要予測のモデルと同じ手順で置きました。「メモリ不足」。GPU を増やすと「起動の時間切れ」。需要予測のモデルは 40 MB、これは 140 GB でした。',
 fig=dict(title='|重み＋作業の場所|で、GPU を決める',
  groups=[('n', '必要なメモリ', 1, 0, 1, 2), ('n', '起動の順', 3, 0, 3, 2)],
  nodes=dict(m=('sagemaker', '700 億の重み', '', 0, 1), w=('ci-file', '重み', '140 → 35 GB', 1, 0), k=('ci-list', 'KV キャッシュ', '長さ × 同時の数', 1, 1), o=('ci-list', 'そのほか', '1〜2 割', 1, 2), g=('ec2', 'GPU 96 GB', '1 台で足りる', 2, 1), q=('ci-check', '正しさは？', '1 点以内', 2, 0), n=('ec2', '足りなければ分割', '2・4・8 枚', 2, 2), s1=('s3', '読み込む', '圧縮しない', 3, 0), s2=('ci-loop', '準備', '数分〜20 分', 3, 1), s3=('ci-check', '試しの 1 件', '', 3, 2), z=('ci-check', '応答を始める', '', 4, 1), t=('ci-list', '待ち時間を延ばす', '1,200 秒', 4, 0)),
  edges=[('m', 'w', None, ''), ('m', 'k', 1, ''), ('m', 'o', None, ''), ('w', 'q', 2, ''), ('k', 'g', 3, ''), ('o', 'n', None, 'dash'), ('g', 's2', 4, ''), ('s1', 't', None, ''), ('s1', 's2', None, ''), ('s2', 's3', None, ''), ('s2', 'z', 5, '')],
  steps=['重みと、途中の計算を置く場所（KV キャッシュ）を足して、メモリを見積もります。', '重みを粗くして小さくします。正しさの差を、必ず測ります。', '文脈の長さと、同時の数を決めると、KV キャッシュの大きさが決まります。', '大きなファイルを読むので、起動に何分もかかります。', '起動の確かめの時間を延ばします。標準のままだと、途中で止められます。']),
 code=dict(title='|メモリの見積もり|を、置く前に', sec='Python ・ 見積もりの計算と、LMI コンテナーの設定', cap='重みと KV キャッシュから、必要な GPU を決めるもの', lang='python',
  src='''def need_gb(params_b, bits, layers, kv_heads, head_dim,
            ctx, users):
    weights = params_b * bits / 8                 # GB
    kv = (2 * layers * kv_heads * head_dim * 2    # 16 ビット
          * ctx * users) / 1e9
    return weights, kv, (weights + kv) * 1.15

# 700 億・80 層・KV ヘッド 8・128 次元
for bits, ctx, users in [(16, 8192, 16), (4, 8192, 16),
                         (4, 32768, 16)]:
    w, kv, total = need_gb(70, bits, 80, 8, 128, ctx, users)
    print(f"{bits:2} ビット 長さ {ctx:5}  重み {w:4.0f}"
          f"  KV {kv:4.0f}  合計 {total:4.0f} GB")

ENV = {"HF_MODEL_ID": "/opt/ml/model",
       "OPTION_QUANTIZE": "awq",
       "OPTION_MAX_MODEL_LEN": "8192",
       "OPTION_MAX_ROLLING_BATCH_SIZE": "16",
       "OPTION_TENSOR_PARALLEL_DEGREE": "max",
       "OPTION_MODEL_LOADING_TIMEOUT": "1200"}''', marks=[(3, 'bits', '16 ビットなら 140 GB、4 ビットなら 35 GB です。'), (5, 'users', '同時の数と長さに、そのまま比例します。長さを 4 倍にすると、4 倍です。'), (17, '8192', '使う長さに絞ります。モデルの最大のままだと、メモリが足りません。')], note='計算は目安です。設定の名前は、コンテナーの版で違うので、使う版の説明で確かめます。'),
 table=dict(title='LLM が動かないとき、|何を直すか|', cols=['様子', '原因', '直し方'], rows=[('起動でメモリ不足', '重みが入らない', '量子化・GPU の分割'), ('動いてからメモリ不足', 'KV キャッシュ', '長さと同時の数を絞る'), ('起動の時間切れ', '読み込みが長い', '確かめの時間・圧縮しない'), ('ディスクが足りない', 'ボリュームが小さい', 'VolumeSizeInGB を増やす'), ('動くが遅い', '1 件ずつ処理', '連続バッチ処理')], hi=2),
 quiz=[('SageMaker AI に 60 GB の LLM を置くと、エンドポイントの作成が「ヘルスチェックに失敗」で止まる。ログでは、モデルの読み込みの途中だった。どうするか。',
  [('ContainerStartupHealthCheckTimeoutInSeconds を延ばし、必要なら読み込みの時間とボリュームも増やす', '読み込みが終わる前に、確かめの時間が切れています。'), ('インスタンスの数を増やす', 'どの台も、同じ所で止まります。'), ('温度を下げる', '起動とは、関係しません。'), ('エンドポイントの名前を変える', '読み込みの時間は、変わりません。')]),
  ('LLM のエンドポイントは、1 人では動くが、20 人が長い文書を送るとメモリ不足になる。重みは GPU の半分に収まっている。原因と直し方はどれか。',
  [('長さと同時の数に比例する KV キャッシュが足りない。最大の長さと同時の数を絞るか、GPU を増やす', '生成の途中の計算を置く場所が、人数の分だけ要ります。'), ('重みが壊れている。モデルを置き直す', '1 人では、動いています。'), ('Lambda のメモリが足りない', 'GPU のメモリの問題です。'), ('S3 の容量が足りない', '動いている間のメモリとは、関係しません。')])]),

dict(skill='2.2.2 2.2.1', wrong='CPU の使用率で台数を増やす', right='同時の数とトークンで見る',
 need='多くの人が同時に使っても、待たせずに GPU を使い切りたい',
 L=[('ec2', '1 件ずつ処理', ''), ('cloudwatch', 'CPU は 12%', ''), ('ci-warn', '列は 90 人', '')], Lc=['最後の人は 4 分', '台数は増えない'],
 R=[('ci-loop', '⑤ 入れ替えて処理', ''), ('cloudwatch', '同時の数', ''), ('autoscaling', '先に増やす', '')], Rc=['1 秒の生成 23 倍', '待ちは 3 秒'],
 prob='1 件ずつ順に処理し、CPU の使用率で台数を決めていたため、CPU は 12% のまま、90 人が列に並んで最長 4 分待った',
 key='「LLM のエンドポイントを、混み具合に合わせて増やす」→ 1 台あたりの同時の要求の数でターゲット追跡',
 kw=('同じ GPU で、より多くの人をさばきたい', '連続バッチ処理（LMI コンテナーの標準）', '見る数字は、最初の文字までの時間と、1 秒のトークン数'),
 story='モデルは、1 台の GPU で動きました。棚割りの日、90 店の担当が同時に写真を送ります。画面は固まりました。台数は、CPU が 70% を超えたら増える設定です。CPU は 12%。忙しいのは GPU で、しかも GPU も、1 人の返事を書き終えるまで、次の人を待たせていました。',
 fig=dict(title='|終わった席から、次の人|を入れる',
  groups=[('sf', 'エンドポイント', 1, 0, 3, 2)],
  nodes=dict(u=('users', '90 人', '', 0, 1), q=('ci-list', '並ぶ', '', 1, 1), g=('ec2', 'GPU', '16 の席', 2, 1), s1=('ci-check', '短い返事が終わる', '', 2, 0), s2=('ci-loop', 'すぐ次の人', '', 1, 0), l=('ci-doc', '長い返事', '続けて生成', 2, 2), g2=('ec2', '2 台目', '', 3, 1), m=('cloudwatch', '同時の数', '1 台 12 を目標', 3, 0), z=('ci-chat', '1 文字ずつ返す', '', 4, 1), a=('autoscaling', '朝は先に増やす', '予定で', 4, 0), t=('ci-list', '返事の長さの上限', '', 1, 2), k=('ci-warn', '増えるまで数分', '余裕を持つ', 3, 2)),
  edges=[('u', 'q', None, ''), ('q', 'g', 1, ''), ('g', 's1', 2, ''), ('s1', 's2', None, ''), ('g', 'l', None, ''), ('g', 'g2', 3, ''), ('m', 'g2', None, ''), ('a', 'm', 4, ''), ('g2', 'z', None, ''), ('g2', 'k', 5, 'dash')],
  steps=['16 人分を、同じ GPU で一緒に進めます。', '短い返事が終わった席に、すぐ次の人を入れます。長い返事を待ちません。', '1 台あたりの同時の数が 12 を超えたら、2 台目を足します。', '棚割りの日の朝は、予定で先に増やしておきます。', '新しい台が使えるまで数分かかります。目標は、席の数より低くします。']),
 code=dict(title='|同時の数|で、台数を決める', sec='Python ・ Application Auto Scaling', cap='1 台あたりの同時の要求を、目標に保つもの', lang='python',
  src='''RES = "endpoint/tana/variant/main"
DIM = "sagemaker:variant:DesiredInstanceCount"
aas.register_scalable_target(
    ServiceNamespace="sagemaker", ResourceId=RES,
    ScalableDimension=DIM, MinCapacity=2, MaxCapacity=8)
aas.put_scaling_policy(
    PolicyName="concurrency", PolicyType="TargetTrackingScaling",
    ServiceNamespace="sagemaker", ResourceId=RES,
    ScalableDimension=DIM,
    TargetTrackingScalingPolicyConfiguration={
        "TargetValue": 12.0,
        "PredefinedMetricSpecification": {
            "PredefinedMetricType":
  "SageMakerVariantConcurrentRequestsPerModelHighResolution"},
        "ScaleOutCooldown": 180, "ScaleInCooldown": 900})

aas.put_scheduled_action(
    ScheduledActionName="tana-day", ServiceNamespace="sagemaker",
    ResourceId=RES, ScalableDimension=DIM, Timezone="Asia/Tokyo",
    Schedule="cron(30 7 ? * TUE *)",
    ScalableTargetAction={"MinCapacity": 6})''', marks=[(11, '12.0', '席は 16 です。12 で増やし始めると、足す間の余裕が残ります。'), (14, 'Concurrent', '今、処理中と待っている数です。10 秒ごとに見る、細かい指標です。'), (20, '30 7', '火曜の 8 時の棚割りの前に、先に増やします。')]),
 table=dict(title='LLM の混み具合を、|どの数字で見るか|', cols=['数字', '分かること', '使い方'], rows=[('同時の要求の数', '席が足りるか', '台数を増やす合図'), ('最初の文字までの時間', '列の長さ', '利用者の体感'), ('1 秒のトークン数', 'GPU の働き', '台数の見積もり'), ('GPU メモリの使用率', '席を増やせるか', '設定の調整'), ('CPU の使用率', 'ほとんど分からない', '使わない')], hi=0),
 quiz=[('SageMaker AI に置いた LLM が、混むと遅い。自動スケーリングは CPU の使用率 70% で設定され、CPU は 15% のままである。どう直すか。',
  [('1 台あたりの同時の要求の数の指標で、ターゲット追跡にする', 'LLM の忙しさは GPU の待ちに出るので、同時の数が合図になります。'), ('CPU の目標を 10% に下げる', '混み具合と合わず、いつも増えたままになります。'), ('手で、毎日台数を変える', '急な混雑に、間に合いません。'), ('最大の台数を 1 にする', 'もっと待たせます。')]),
  ('GPU の使用率は低いのに、LLM の列が長い。1 人の返事が終わるまで、次の人の処理が始まらない。どうするか。',
  [('連続バッチ処理に対応したコンテナー（LMI など）を使い、複数の人を一緒に処理する', '終わった席から入れ替えるので、GPU を空けずに使えます。'), ('GPU を、もっと大きくする', '1 人ずつの処理は、変わりません。'), ('返事の最大の長さを 2 倍にする', '列が、もっと長くなります。'), ('同時の数の上限を 1 にする', '今と、同じです。')])]),

dict(skill='2.2.3', wrong='大きなモデルを使い続ける', right='小さなモデルに教えて移す',
 need='決まった仕事を、同じ質のまま、もっと安く速くしたい',
 L=[('bedrock', '大きなモデル', ''), ('ci-list', '日に 9 万件', ''), ('ci-warn', '指示も長い', '')], Lc=['月 380 万円', '1 件 3.4 秒'],
 R=[('bedrock', '⑥ 先生の答え', ''), ('bedrock', '小さなモデルに', ''), ('ci-split', '難しい物は上へ', '')], Rc=['月 46 万円', '1 件 0.6 秒'],
 prob='伝票の読み取りという決まった仕事に、大きなモデルと長い指示を使い続け、月 380 万円と 1 件 3.4 秒がかかっていた',
 key='「大きなモデルの質を、小さく安いモデルで」→ Amazon Bedrock Model Distillation（蒸留）',
 kw=('簡単な要求から順に、小さいモデルで試したい', 'モデルカスケード（自信が低いときだけ上へ）', '教える前に、小さなモデル＋よい指示で足りないかを試す'),
 story='混み具合に合わせて、台数が動くようになりました。費用の表で次に大きいのは、伝票の読み取りです。大きなモデルは、よく働きます。96 点。ただ、仕事は 1 年間ずっと同じです。日付、店、金額、品名。毎日 9 万回、同じ長い説明を、いちばん賢い先生に読ませていました。',
 fig=dict(title='|先生の答えで教え|、|外れだけ先生に|',
  groups=[('n', '教える（1 回）', 0, 0, 2, 0), ('n', '毎日', 0, 1, 3, 2)],
  nodes=dict(l=('s3', '実際の伝票', '8,000 件', 0, 0), t=('bedrock', '先生の答え', '大きいモデル', 1, 0), s=('bedrock', '生徒を学習', '蒸留', 2, 0), e=('ci-search', '別の 500 件', '95.4 点', 3, 0), d=('ci-file', '伝票', '日に 9 万', 0, 1), m=('bedrock', '小さいモデル', '0.6 秒', 1, 1), c=('ci-check', 'コードで検算', '合計・日付', 2, 1), z=('ci-doc', '登録', '94%', 3, 1), u=('bedrock', '大きいモデル', '6%', 2, 2), h=('users', '人', '0.4%', 3, 2), n=('ci-loop', '外れを集める', '次の教材', 4, 1)),
  edges=[('l', 't', None, ''), ('t', 's', 1, ''), ('s', 'e', 2, ''), ('d', 'm', None, ''), ('m', 'c', 3, ''), ('c', 'z', None, ''), ('c', 'u', 4, 'bad'), ('u', 'h', None, ''), ('z', 'n', 5, '')],
  steps=['実際の伝票に、先生（大きなモデル）が答えを付けます。それで、生徒（小さなモデル）を学習させます。', '学習に使っていない 500 件で、合格を確かめます。', '毎日の伝票は、生徒が読みます。', '合計が合わないものだけを、先生に回します。', '外れを集め、次の学習の教材にします。']),
 code=dict(title='|蒸留のジョブ|を作る', sec='Python ・ Amazon Bedrock のモデルのカスタマイズ', cap='先生と生徒を選び、実際の入力で学習させるもの', lang='python',
  src='''br.create_model_customization_job(
    jobName="slip-2026-12",
    customModelName="slip-small-v1",
    roleArn=ROLE,
    baseModelIdentifier=STUDENT,         # 小さいモデル
    customizationType="DISTILLATION",
    trainingDataConfig={
        "s3Uri": "s3://minato-train/slip/prompts.jsonl"},
    outputDataConfig={"s3Uri": "s3://minato-train/out/"},
    customizationConfig={"distillationConfig": {
        "teacherModelConfig": {
            "teacherModelIdentifier": TEACHER,
            "maxResponseLengthForInference": 800}}})

def read_slip(img):                      # 毎日の流れ
    for model, name in ((SMALL, "生徒"), (LARGE, "先生")):
        x = extract(img, model)
        if x and sum(r["yen"] for r in x["rows"]) == x["total"]:
            return x, name
    return to_human(img), "人"''', marks=[(6, 'DISTILLATION', '先生が答えを作り、それで生徒を学習させます。自分で答えを書く手間が減ります。'), (8, 'prompts', '実際に使う入力と、同じ形のものを集めます。'), (18, 'total', '自信でなく、検算で決めます。合わなければ、上のモデルに渡します。')], note='先生と生徒に選べるモデルの組と、リージョンは決まっています。作る前に、対応表で確かめます。'),
 table=dict(title='費用を下げる方法を、|試す順|に', cols=['順', '方法', '目安'], rows=[('1', '小さなモデル＋よい指示', '数日で試せる'), ('2', '検算して、外れだけ上へ', 'コードで判定できる仕事'), ('3', '蒸留', '同じ仕事が大量に続く'), ('4', '正解つきのファインチューニング', '先生でも足りないとき'), ('5', '自分のサーバーで量子化', 'とても大きな量')], hi=2),
 quiz=[('問い合わせの要約に、大きなモデルを使っている。質はよいが、量が多く費用が高い。正解のデータは少ない。質を保って安くするには、どうするか。',
  [('Bedrock Model Distillation で、大きなモデルを先生にして、小さなモデルを学習させる', '先生の答えを教材に使うので、正解のデータが少なくても始められます。'), ('小さなモデルを、一から学習する', '大量のデータと費用が必要です。'), ('大きなモデルを、2 回ずつ呼ぶ', '費用が、2 倍になります。'), ('要約の文字の数を、10 分の 1 にする', '質が、保てません。')]),
  ('請求書の読み取りを、小さなモデルから順に試す形にしたい。どの条件で、上のモデルに渡すのがよいか。',
  [('明細の合計と請求額が合わない、必要な項目が空、などのコードの検査に落ちたとき', '確かな基準なので、間違いを見逃しにくくなります。'), ('モデルが「自信がある」と書かなかったとき', '自信の文は、正しさと合わないことがあります。'), ('いつも、両方のモデルに渡す', '安くなりません。'), ('曜日で決める', '難しさと、関係しません。')])]),

dict(skill='2.2.3 2.2.2', wrong='使わない夜も動かし続ける', right='0 台まで減らし、待ちを隠す',
 need='週に数回しか使わないモデルを、使う時間の分だけの費用にしたい',
 L=[('sagemaker', '24 時間 2 台', ''), ('ci-list', '使うのは週 6 時間', ''), ('ci-warn', '96% は空き', '')], Lc=['月 74 万円', '1 件あたり 900 円'],
 R=[('autoscaling', '⑦ 0 台まで', ''), ('sqs', '待つ間は列に', ''), ('ci-loop', '先に起こす', '')], Rc=['月 9 万円', '待ちは見せない'],
 prob='週に 6 時間しか使わない棚割りのモデルを 24 時間 2 台で動かし、費用の 96% が空いた時間に消えていた',
 key='「使わない時間は 0 台に」→ SageMaker AI の推論コンポーネントの 0 へのスケールイン、または非同期推論',
 kw=('大きな入力・数分の処理で、結果は後でよい', 'SageMaker AI の非同期推論', '0 台からの起動は数分。客を待たせる用途には使わない'),
 story='伝票の費用は、8 分の 1 になりました。残るのは、棚割りのモデルです。使うのは火曜の朝と、月末の 2 日だけ。それでも、GPU の 2 台は、日曜の夜中も動いています。担当は手で止めていました。ある火曜、起こすのを忘れます。90 店の担当が、20 分待ちました。',
 fig=dict(title='|寝かせて、先に起こす|',
  groups=[('sf', 'エンドポイント', 2, 0, 3, 1)],
  nodes=dict(u=('users', '店の担当', '', 0, 1), q=('sqs', '列に並べる', '', 1, 1), z=('ci-list', '0 台', '夜・ほかの曜日', 2, 0), o=('ec2', '2〜6 台', '', 2, 1), s=('ci-loop', '起きる', '5〜6 分', 3, 0), w=('ci-check', '試しの 1 件', '', 3, 1), a=('eventbridge', '火曜 7 時 30 分', '先に起こす', 1, 0), n=('ci-chat', '「準備中です」', '', 0, 2), m=('cloudwatch', '来たのに 0 台', '合図', 1, 2), r=('s3', '結果', '', 4, 1), y=('ci-list', '月 9 万円', '', 4, 0), k=('bedrock', '代わり', '簡単な答え', 2, 2)),
  edges=[('u', 'q', None, ''), ('a', 'z', 1, ''), ('z', 's', 2, ''), ('s', 'w', 3, ''), ('q', 'o', 4, ''), ('o', 'w', None, ''), ('w', 'r', None, ''), ('q', 'm', 5, ''), ('m', 'k', None, 'dash'), ('u', 'n', None, 'dash')],
  steps=['使う日の 30 分前に、予定で起こします。', '0 台から使えるまで、数分かかります。モデルの大きさで変わります。', '試しの 1 件が通ってから、使えることにします。', '要求は列に入れます。準備の間も、失敗になりません。', '予定の外で来たら、合図で起こします。待てない人には、代わりの簡単な答えを返します。']),
 code=dict(title='|0 台から起こす|合図', sec='Python ・ 推論コンポーネントと CloudWatch', cap='要求が来たのに 0 台のとき、1 つ起こすもの', lang='python',
  src='''RES = "inference-component/tana-v4"
DIM = "sagemaker:inference-component:DesiredCopyCount"
aas.register_scalable_target(
    ServiceNamespace="sagemaker", ResourceId=RES,
    ScalableDimension=DIM, MinCapacity=0, MaxCapacity=6)
wake = aas.put_scaling_policy(
    PolicyName="wake", PolicyType="StepScaling",
    ServiceNamespace="sagemaker", ResourceId=RES,
    ScalableDimension=DIM,
    StepScalingPolicyConfiguration={
        "AdjustmentType": "ChangeInCapacity", "Cooldown": 60,
        "StepAdjustments": [{"MetricIntervalLowerBound": 0,
                             "ScalingAdjustment": 1}]})
cw.put_metric_alarm(
    AlarmName="tana-asleep", Namespace="AWS/SageMaker",
    MetricName="NoCapacityInvocationFailures",
    Dimensions=[{"Name": "InferenceComponentName",
                 "Value": "tana-v4"}],
    Statistic="Maximum", Period=30, EvaluationPeriods=1,
    Threshold=1, ComparisonOperator="GreaterThanOrEqualToThreshold",
    AlarmActions=[wake["PolicyARN"]])''', marks=[(5, 'MinCapacity=0', '0 まで減らせます。推論コンポーネントで使えます。'), (16, 'NoCapacity', '来たのに動く台がない、という数字です。起こす合図にします。'), (21, 'PolicyARN', '合図が鳴ると、1 つ起こします。数分後に使えます。')], note='エンドポイントの側でも、ManagedInstanceScaling の MinInstanceCount を 0 にします。'),
 table=dict(title='使う時間が短いモデルの、|置き方|', cols=['置き方', '待つ時間', '向く場面'], rows=[('Bedrock に取り込む', '間が空くと、最初だけ待つ', '対応の形・不規則'), ('0 台まで減らす', '数分', '曜日や時間が決まっている'), ('非同期推論', '数分〜（列に入る）', '大きな入力・後で受け取る'), ('バッチ変換', '数十分', '決まったデータをまとめて'), ('常に 1 台', 'なし', '客が待つ')], hi=1),
 quiz=[('社内の道具が、SageMaker AI の GPU のモデルを平日の日中だけ使う。夜と週末の料金をなくしたい。朝の最初の数分は、列で待てる。どうするか。',
  [('推論コンポーネントで最小を 0 にし、朝の予定と、来たときの合図で起こす', '使わない時間はインスタンスが 0 になり、要る前に起こせます。'), ('常に 1 台を残す', '夜と週末の料金が、残ります。'), ('CPU の使用率で増減する', '0 台のときは、数字が出ません。'), ('エンドポイントを、もう 1 つ作る', '費用が、2 倍になります。')]),
  ('1 件の入力が 400 MB の動画で、処理に 8 分かかる。1 日に数十件で、結果は後で受け取れればよい。使わない間の費用は抑えたい。どうするか。',
  [('SageMaker AI の非同期推論を使い、0 台まで減らす設定にする', '大きな入力を S3 で受け取り、列に入れて処理し、要らない間は減らせます。'), ('リアルタイム推論を使う', '入力の大きさと時間の上限に、合いません。'), ('サーバーレス推論を使う', '大きな入力と GPU には、向きません。'), ('Lambda で、同期で待つ', '長い処理と大きな入力に、合いません。')])])]
SERVICES = [('bedrock', 'Amazon Bedrock', 'オンデマンド・予約・バッチ'), ('lambda', 'AWS Lambda', 'サーバーなしで、モデルを呼ぶ'), ('sagemaker', 'Amazon SageMaker AI', '自分のモデルを、選んだ GPU で'), ('ci-tool', 'LMI コンテナー', '大きなモデルを動かす部品'), ('bedrock', 'Bedrock Model Distillation', '先生のモデルで、小さなモデルを育てる'), ('autoscaling', 'Application Auto Scaling', '同時の数で、台数を変える'), ('sqs', 'Amazon SQS', '起きるまでの要求を受ける'), ('cloudwatch', 'Amazon CloudWatch', 'トークンと、待ち時間')]
SOURCES = [D + x for x in ('bedrock/latest/userguide/service-tiers-inference.html|Bedrock：サービスティア', 'bedrock/latest/userguide/prov-throughput.html|Bedrock：プロビジョンドスループット', 'bedrock/latest/userguide/capacity-limits-cost-optimization.html|Bedrock：容量と性能', 'bedrock/latest/userguide/batch-inference.html|Bedrock：バッチ推論', 'bedrock/latest/userguide/model-customization-import-model.html|Bedrock：Custom Model Import', 'sagemaker/latest/dg/large-model-inference-hosting.html|SageMaker AI：大きなモデルの設定', 'sagemaker/latest/dg/endpoint-auto-scaling.html|SageMaker AI：自動スケーリング', 'sagemaker/latest/dg/endpoint-auto-scaling-zero-instances.html|SageMaker AI：0 台へのスケール', 'sagemaker/latest/dg/async-inference.html|SageMaker AI：非同期推論', 'bedrock/latest/userguide/model-distillation-supported.html|Bedrock：蒸留の対応モデル')]
