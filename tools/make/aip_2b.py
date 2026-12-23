# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その2（タスク 2.2：モデルのデプロイ）の原稿。"""
META = dict(gl_per=10,
 id='aip-2b',
 task='2.2',
 title='モデルのデプロイ',
 part_title='分野2 その2',
 task_ja='基盤モデルのデプロイ戦略を実装する',
 hero=('基盤モデルの', 'デプロイ戦略'),
 hero_sub='Amazon Bedrock・AWS Lambda・Amazon\xa0SageMaker\xa0AI・LMI\xa0コンテナ・Application\xa0Auto\xa0Scaling・Amazon\xa0CloudWatch',
 intro='発注のエージェントは 380 店に広がり、朝 6 時に一斉に動きます。研究部門は、独自のモデルも動かしています。料金の選び方から自動スケーリングまでを、7 つのケースで学びます。',
 how_title='モデルのデプロイは、|使用量 → 実行場所 → 小型化|の順に決める',
 how=[('1. 使用量', 'blue', 'cloudwatch:CloudWatch|1 分ごとの使用量 -> bedrock:Amazon Bedrock|予約とティアを選ぶ', ['最初は、オンデマンドで始めます。', '一定の量が続くなら、予約を検討します。', '急がない処理は、料金の低いティアに移します。']), ('2. 実行場所', 'purple', 'sagemaker:SageMaker AI|独自のモデル -> ec2:GPU|メモリで選ぶ', ['Bedrock にないモデルだけを、自社で動かします。', '重みと同時実行数から、GPU メモリを見積もります。', '起動にかかる時間を、先に測ります。']), ('3. 小型化', 'green', 'bedrock:大型モデル|教師 -> bedrock:小型モデル|生徒', ['決まった処理は、蒸留した小型モデルに移します。', '検証に合格しない分だけを、大型モデルに渡します。', '使わない時間は、インスタンスを 0 台にします。'])],
 goal='推論のコストが、4 分の 1 になった構成',
 back='7 つの間違いを直した構成',
 closing=('オンデマンドで始め、', '使用量を見て予約を決める'),
 rules=[('いつも使う量だけを予約する', 'ピークに合わせて予約すると、使わない分にも料金がかかる'), ('LLM は、GPU メモリと同時実行数で設計する', 'CPU 使用率で自動スケーリングしても、台数が増えない'), ('決まった処理は、小型モデルに蒸留する', '大型モデルは、小型モデルを学習させる教師として使う')],
 next='次は「分野2 その3・エンタープライズ統合」（タスク 2.3）',
 terms={'S3': 'Amazon S3。データをオブジェクトとして保存するストレージサービス', 'SQS': 'Amazon SQS。処理する側が受け取るまで、メッセージを保存するキューのサービス', 'SageMaker AI': 'Amazon SageMaker AI。機械学習のモデルの学習・デプロイ・推論を行うサービス', 'Lambda': 'AWS Lambda。サーバーを管理せずに、コードを実行するサービス', 'スケーリング': '負荷に応じて、台数や処理能力を増減すること', 'デプロイ': 'モデルやアプリケーションを AWS に配置し、利用できる状態にすること', 'サーバーレス': 'サーバーの用意と管理は AWS が行い、使った分だけ料金を払う方式', 'コンテナ': 'アプリケーションと必要なライブラリをまとめて、どの環境でも同じように動かせる実行の単位', 'Standard ティア': '既定のサービスティア。使ったトークンの分を、オンデマンドの標準の料金で払う', 'Priority ティア': 'ほかのティアより先に処理し、待ち時間を短くするサービスティア。料金は Standard より高い', 'Flex ティア': '遅延を許容できるリクエストを、低い料金で処理するサービスティア', 'Reserved ティア': '1 分あたりのトークン数を、1 か月か 3 か月の契約で確保するサービスティア', 'プロビジョンドスループット': 'モデルの処理能力を、モデルユニットの単位で確保し、時間単位の料金で使う方法', 'バッチ変換': 'S3 に置いた大量のデータを、1 つのジョブでまとめて推論する、SageMaker AI の機能', 'バッチ推論': 'S3 に置いた多数のリクエストを、1 つのジョブでまとめて処理する Bedrock の機能', 'Custom Model Import': '自社で調整した重みを取り込み、Bedrock の API から呼び出す機能', 'アーキテクチャ': 'モデルの構造の種類（Llama や Mistral など）', 'エンドポイント': 'SageMaker AI で、モデルをデプロイし、推論のリクエストを受け付けるリソース', 'GPU': '大量の計算を並列に行うプロセッサ。LLM の重みは、GPU 専用のメモリに読み込む', 'LMI コンテナ': 'SageMaker AI で大型モデルを動かすための、AWS が用意したコンテナ（Large Model Inference）', 'KV キャッシュ': '生成の途中の計算結果を保持する、GPU メモリの領域', 'テンソル並列': '1 つのモデルの重みを、複数の GPU に分けて同時に計算する方法', '量子化': 'モデルの重みの精度を下げて、必要なメモリを減らすこと', '連続バッチ処理': '終わったリクエストから順に入れ替えて、GPU を空けずに使う方法', '同時実行数': '処理しているリクエストと、待機しているリクエストの数の合計', 'Application Auto Scaling': 'SageMaker AI や ECS などの台数を、メトリクスやスケジュールに応じて自動で増減するサービス', '推論コンポーネント': 'SageMaker AI のエンドポイントで、モデルごとにコピーの数を設定する単位', '非同期推論': 'リクエストをキューに入れて処理し、結果を S3 に保存する、SageMaker AI の推論の方式', '蒸留': '大型モデルの回答で小型モデルを学習させること', 'ストリーミング': 'モデルの回答を、生成した部分から順に返す方法', 'MinCapacity': '自動スケーリングで減らせる、最小の台数やコピーの数', 'クロスリージョン推論': 'リクエストを複数のリージョンに振り分けて、ピークを処理しやすくする Bedrock の機能', '教師モデル': '蒸留で、手本の回答を作る大型モデル', '生徒モデル': '蒸留で、教師モデルの回答を学習する小型モデル', 'モデルカスケード': '小型モデルから順に処理し、必要なときだけ大型モデルに渡す構成', 'キュー': 'メッセージを一時的に保存し、受信側が後で取り出す仕組み', 'ディスク': 'インスタンスに付ける、長期保存用のストレージ。重みは、ここから GPU メモリに読み込む', 'スロットリング': '上限を超えたリクエストを、サービスが拒否すること（429 エラー）'},
 d_how='''章 タスク 2.2 で問われるのは、使い方に合うデプロイ、LLM に固有のメモリと起動の課題、コストと性能を両立する最適化の 3 つです。
章 最初は Bedrock のオンデマンドで始め、使用量と要件が決まってから、別の方法に移します。
読 左の列から順に検討します。右の列は、処理の内容が決まってから行う最適化です。''',
 d_task='''章 使用量のパターンと許容できる遅延で、Bedrock の予約とサービスティアを選びます。
章 SageMaker AI で大型モデルを動かし、同時実行数で自動スケーリングします。
章 蒸留と 0 台へのスケールインで、推論のコストを減らします。
読 ケース 1・2 が Bedrock の使い方、ケース 3〜5 が SageMaker AI、ケース 6・7 がコストの最適化です。''',
 goal_g='''
 . | a=agentcore:AgentCore Runtime／発注のエージェント | r=bedrock:Amazon Bedrock／Reserved ティアとオンデマンド#1 | . | c=cloudwatch:Amazon CloudWatch／使用量と同時実行数
 u=users:お客様 | l=lambda:AWS Lambda／用途ごとにティアを選択 | p=bedrock:Amazon Bedrock／サービスティア・バッチ推論#2 | . | s=autoscaling:Application Auto Scaling／台数の増減#5
 . | x=lambda:AWS Lambda／伝票の抽出と検算 | m=bedrock:Amazon Bedrock／蒸留した小型モデル#6 | . | .
 w=users:店舗の担当 | y=lambda:AWS Lambda／リクエストの受付 | q=sqs:Amazon SQS／起動までのキュー#7 | k=lambda:AWS Lambda／キューの処理 | e=sagemaker:SageMaker 推論コンポーネント／独自の大型モデル#3,4
 [region] * -u -w
 a>r; u>l; l>p; x>m both; w>y; y>q; q>k; k>e; r>c dash 使用量; e>c; c>s; s>e''',
 d_goal='''章 発注・お客様の会話・伝票は Bedrock で処理し、独自のモデルだけを SageMaker AI で動かします。
章 陳列のモデルは、使わない時間に 0 台まで減らします。起動するまで、リクエストは SQS のキューに残ります。
読 上の 3 つの流れが Bedrock、いちばん下の流れが SageMaker AI を使う構成です。
読 右の列は、同時実行数を監視し、台数を増減させる仕組みです。''',
 no=['Standard', 'Flex', 'Priority', 'Custom', '予測', 'ポリシー', 'テンソル', 'プロビジョンド', '非同期'])
CASES = [
dict(skill='2.2.1',
 t='|Bedrock の予約とオンデマンド|を、使用量で分ける',
 wrong='ピークに合わせて予約する',
 right='いつも使う量だけを予約する',
 need='利用が朝に集中しても、スロットリングを避け、コストも抑えたい',
 cmp='''
 a=agentcore:発注のエージェント（380 店） | p-=bedrock:ピークの量を予約 & r+=bedrock:いつも使う量を予約 | c=cloudwatch:1 分ごとの使用量
 . | o+=bedrock:オンデマンド | .
 - a>p bad; p>c 使用率 11%
 + a>r; r>c 使用率 78%; r>o 超えた分''',
 prob='朝 6 時のピークの量を 24 時間分予約したため、使用率は 11% で、月 620 万円かかっていた',
 key='「一定の量が続く」→ Reserved ティアで予約。「予測できない・一時的に増える」→ オンデマンド',
 kw=('カスタマイズしたモデルを、決まった量で確実に動かしたい', 'プロビジョンドスループット', 'モデルユニットの数と期間で、処理能力を確保する'),
 d='''場 発注のエージェントは、朝 6 時に 380 店で一斉に動きます。初日は、1 割の店でスロットリングが発生しました。
場 担当は、6 時の使用量を 24 時間分予約しました。しかし 7 時からは、その 1 割も使わず、請求は月 620 万円でした。
し オンデマンドは、使ったトークンの分だけの料金です。使用量の予測は不要です。
し Reserved ティアは、1 分あたりのトークン数を、1 か月か 3 か月の契約で確保します。
ほ プロビジョンドスループットは、モデルユニットを時間単位で確保します。カスタマイズしたモデルにも使います。
試 試験ガイドの例は、Lambda からのオンデマンド呼び出し、プロビジョンドスループット、SageMaker AI を使うハイブリッドです。''',
 fig=dict(title='|Reserved ティアとオンデマンド|で、朝のピークを処理する', g='''
 e=eventbridge:EventBridge Scheduler／15 分の間に分散 | f=sfn:AWS Step Functions／発注のワークフロー | a=agentcore:AgentCore Runtime／発注のエージェント（380 店） | r=bedrock:Amazon Bedrock／Reserved ティア | c=cloudwatch:Amazon CloudWatch／1 分ごとのトークン数
 . | . | . | o=bedrock:Amazon Bedrock／オンデマンド（Standard） | .
 . | . | s=s3:Amazon S3／1 日の売上データ | b=bedrock:Amazon Bedrock／バッチ推論 | d=s3:Amazon S3／売上の要約
 [region] *
 e>f 1; f>a; a>r 2; r>o 3; r>c 4 dash; s>b 5; b>d''', steps=['EventBridge Scheduler の柔軟な時間枠で、店ごとの開始を 15 分の間に分散し、ピークを下げます。', 'いつも使う量は、Reserved ティアで確保した分で処理します。', '確保した量を超えた分は、オンデマンド（Standard ティア）に自動で移ります。', '1 分ごとの入力と出力のトークン数を 2 週間分集計して、次に予約する量を計算します。', '翌朝まででよい売上の要約は、料金が半額のバッチ推論に移します。'], d='''し Reserved ティアの契約は、1 分あたり入力 100,000 トークン・出力 10,000 トークンからです。
し 予約の量は、平均ではなく、1 分ごとの分布で決めます。平均だけでは、朝のピークが分かりません。
ほ クロスリージョン推論は、複数のリージョンに振り分けて、ピークを処理しやすくします。予約ではありません。
試 「予測できない」「断続的」→ オンデマンド。「安定した大量の処理」→ 予約です。
注 契約の期間中は、使わなくても料金がかかります。最初の 1 か月は、小さめの量で契約します。'''),
 code=dict(title='|いつも使う量|を、CloudWatch のメトリクスで計算する', sec='Python ・ Amazon CloudWatch', cap='1 分ごとのトークン数から、予約の量と使用率を計算するコード', lang='python', src='''def per_minute(metric):
    r = cw.get_metric_data(StartTime=START, EndTime=END,
        MetricDataQueries=[{"Id": "m", "MetricStat": {
            "Metric": {"Namespace": "AWS/Bedrock",
                "MetricName": metric,
                "Dimensions": [{"Name": "ModelId",
                                "Value": MODEL}]},
            "Period": 60, "Stat": "Sum"}}])
    return np.array(r["MetricDataResults"][0]["Values"])

# 値のない分は 0 として、2 週間のすべての分で計算
v = per_minute("OutputTokenCount")
use = np.zeros(14 * 24 * 60); use[:len(v)] = v

for p in (50, 80, 95, 100):
    cap = np.percentile(use, p)
    used = np.minimum(use, cap).sum()
    rate = used / (cap * len(use)) if cap else 0
    print(f"{p:3}% 点  予約 {cap:8.0f}/分  使用率 {rate:.0%}")''', marks=[(8, '60', '1 分ごとに集計します。予約の量も、1 分あたりで決まるためです。'), (11, '0', '呼び出しのない分は、値がありません。0 を補わないと、使用量を多く見積もります。'), (17, 'minimum', '予約した量に収まるトークン数です。使用率が低い候補は、予約の量が多すぎます。')], d='''し `percentile` の 50% 点は、半分の時間がその量以下という意味です。低い点ほど、使用率は高くなります。
し 入力のトークン数も、同じ方法で計算します。予約の量は、入力と出力を別々に指定します。
ほ `GetMetricStatistics` は 1 回に 1,440 件までです。`GetMetricData` なら、2 週間分を 1 回で取得できます。
注 1 分ごとのデータは、15 日間だけ保存されます。長い期間を見るなら、S3 に書き出しておきます。'''),
 table=dict(title='|使用量のパターン|ごとに、Bedrock の使い方を選ぶ', cols=['使い方', '料金', '向く場面'], rows=[('オンデマンド（Standard ティア）', '使ったトークンの分', '予測できない・ピークがある'), ('Reserved ティア', '確保した量と期間', '一定の量が続く・停止できない'), ('プロビジョンドスループット', 'モデルユニット × 時間', 'カスタマイズしたモデル'), ('バッチ推論', 'オンデマンドの半額', '翌日まで待てる'), ('クロスリージョン推論', '使ったトークンの分', 'ピークを別のリージョンで処理')], hi=(0, 1), d='''し プロビジョンドスループットは、契約なし・1 か月・6 か月から選びます。長い契約ほど、料金が下がります。
ほ バッチ推論は、結果をまとめて S3 に保存します。会話のように、その場で返す処理には使えません。
試 「使用量が不明」「サーバーを管理しない」→ オンデマンドです。
注 プロビジョンドスループットに対応するモデルは限られます。モデルカードで確認します。'''),
 quiz=[('商品の質問に答えるチャットを、新しく公開する。回答は、その場で画面に表示する。使用量は予測できず、サーバーは管理したくない。最初に選ぶ方法はどれか。', [('Lambda から、Amazon Bedrock をオンデマンドで呼び出す', '使った分だけの料金で、使用量の予測もサーバーの管理も不要です。'), ('Bedrock のプロビジョンドスループットを、6 か月契約する', '使用量が少なくても、確保した分の料金がかかり続けます。'), ('Bedrock のバッチ推論で、1 時間ごとにまとめて処理する', '結果は S3 にまとめて保存されるので、その場で表示できません。'), ('SageMaker AI のエンドポイントを、GPU\xa0のインスタンス 2\xa0台で動かす', '使わない時間も料金がかかり、台数の管理も必要です。')], '使用量が分からない段階では、オンデマンドで始めます。'), ('1 分あたりの使用量は、昼も夜も 40 万トークンを下回らず、月に数回だけ 200\xa0万トークンまで増える。遅延は許容できない。コスト効率が最も高い方法はどれか。', [('40 万トークンを Reserved ティアで予約し、超える分はオンデマンドで処理する', 'いつも使う分だけを確保し、ピークには使った分だけ払います。'), ('200 万トークンを、Reserved ティアで予約する', 'ほとんどの時間、確保した量の 8 割が使われません。'), ('すべての処理を、バッチ推論に移す', '料金は半額ですが、その場で応答できません。'), ('すべての処理を、Flex ティアで呼び出す', '料金は下がりますが、応答の遅れを許容できる処理向けです。')], 'いつも使う量は予約し、ピークはオンデマンドで処理します。')]),

dict(skill='2.2.1 2.2.3',
 t='|Bedrock のサービスティア|を、許容できる遅延で選ぶ',
 wrong='すべての処理を同じティアで行う',
 right='許容できる遅延でティアを分ける',
 need='お客様を待たせずに、バックグラウンドの処理のコストも下げたい',
 cmp='''
 u=users:お客様 | l=lambda:チャット | s-=bedrock:Standard ティア & p+=bedrock:Priority ティア
 . | w=lambda:商品説明の作り直し | b+=bedrock:バッチ推論
 - u>l; l>s bad 待ち 9 秒; w>s bad 4 万件
 + u>l; l>p 待ち 1.6 秒; w>b 半額''',
 prob='夕方に始めた商品説明 4 万件の作り直しが、お客様のチャットと同じ上限を使い、チャットの待ち時間が 9\xa0秒になった',
 key='「お客様向けを優先、急がない処理は安く」→ サービスティア（Priority・Flex）とバッチ推論',
 kw=('数分の遅れは許容でき、1\xa0件ずつ結果がほしい', 'Flex ティア', 'バッチ推論は、まとめた結果を S3 で受け取る'),
 d='''場 予約とオンデマンドの組み合わせで、発注のコストは 3 分の 1 になりました。12 月、商品部門が 4 万件の商品説明を作り直します。
場 開始した夕方 5 時は、問い合わせが最も多い時間でした。急がない 4 万件が上限の大部分を使い、チャットの待ち時間は 9 秒になりました。
し Priority ティアは、ほかのティアより先に処理されます。料金は Standard ティアより高くなります。
し Flex ティアは、遅延を許容する代わりに、Standard ティアより低い料金で処理されます。
ほ バッチ推論はオンデマンドの半額ですが、結果は 1 件ずつではなく、まとめて受け取ります。
試 「人が待つ」→ Priority ティア、「数分待てる」→ Flex ティア、「翌日でよい」→ バッチ推論です。''',
 fig=dict(title='|人が待つかどうか|で、サービスティアを選ぶ', g='''
 u=users:お客様 | l=lambda:AWS Lambda／チャット | p=bedrock:Amazon Bedrock／Priority ティア | c=cloudwatch:Amazon CloudWatch／ティアごとの待ち時間
 . | a=lambda:AWS Lambda／エージェントの評価 | f=bedrock:Amazon Bedrock／Flex ティア | .
 . | s=s3:Amazon S3／商品説明 4 万件 | b=bedrock:Amazon Bedrock／バッチ推論 | o=s3:Amazon S3／翌朝の結果
 [region] *
 u>l; l>p 1; a>f 2; s>b 3; b>o 4; p>c 5; f>c''', steps=['人が待つチャットは、Priority ティアで優先して処理します。', '数分は待てるエージェントの評価は、Flex ティアでコストを下げます。', '翌朝まででよい商品説明 4 万件は、バッチ推論でまとめて処理します。', 'バッチ推論のジョブが終わると、結果がまとめて S3 に保存されます。', 'ティアごとの待ち時間とスロットリングの回数を、CloudWatch で監視します。'], d='''し ティアは、リクエストごとに `serviceTier` で指定します。指定しなければ Standard ティアです。
し Priority・Standard・Flex は、同じモデルのオンデマンドの上限を共有します。Reserved の上限は別です。
ほ バッチ推論のジョブには、オンデマンドとは別の上限があります。大量の処理を移すと、チャットに余裕ができます。
試 「同じモデルを、リアルタイムと大量の処理で使う」→ 処理の方法を分ける問題です。
注 ティアに対応するモデルは限られます。モデルカードで確認します。'''),
 code=dict(title='|用途ごと|に、Bedrock のティアとタイムアウトを決める', sec='Python ・ Amazon Bedrock（Converse API）', cap='用途の名前から、サービスティアと待ち時間の上限を選ぶコード', lang='python', src='''PLAN = {
    "chat":     {"tier": "priority", "wait": 20,  "tries": 2},
    "ordering": {"tier": "reserved", "wait": 60,  "tries": 3},
    "evaluate": {"tier": "flex",     "wait": 600, "tries": 6}}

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
    return r''', marks=[(4, 'flex', '急がない処理には、料金の低いティアを使います。タイムアウトも長くします。'), (15, 'serviceTier', 'リクエストごとにティアを指定できます。'), (16, 'requestMetadata', '用途の名前をログに残します。用途ごとにコストを集計できます。')], d='''し `requestMetadata` は、モデル呼び出しのログに記録されます。ログの記録を有効にしてから使います。
し 実際に処理されたティアは、応答と CloudWatch の `ResolvedServiceTier` で確認できます。
ほ コストの配分には、アプリケーション推論プロファイルにタグを付ける方法もあります。
注 再試行の回数を増やしすぎると、混雑したときのリクエストがさらに増えます。'''),
 table=dict(title='|待てる時間|ごとに、Bedrock の処理の方法を選ぶ', cols=['待てる時間', '処理の方法', '例'], rows=[('待てない（停止できない業務）', 'Reserved ティア', '毎朝の発注'), ('数秒（人が待つ）', 'Priority ティア', 'お客様のチャット'), ('数十秒', 'Standard ティア', '社内の Q&A'), ('数分', 'Flex ティア', 'エージェントの評価・要約'), ('翌日まで', 'バッチ推論', '商品説明 4 万件')], hi=(1, 4), d='''し Reserved ティアは、99.5% の稼働率を目標にしています。停止できない業務に使います。
ほ ストリーミングを使うと、最初の文字が出るまでの時間を短くできます。ティアと組み合わせられます。
試 「1 件ずつ結果を見て次を決める」なら、バッチ推論は合いません。Flex ティアです。
注 Priority ティアは追加の料金がかかります。すべての処理に使うと、優先の効果がなくなります。'''),
 quiz=[('同じモデルを、お客様のチャットと、夜でもよい 10 万件の分類で使う。昼に分類を実行すると、チャットでスロットリングが発生する。コストも下げたい。どうするか。', [('分類はバッチ推論に移し、チャットは Priority ティアで処理する', '急がない分を別の上限で安く処理し、お客様の分を優先できます。'), ('分類を Flex ティアに変え、昼のまま実行する', '料金は下がりますが、チャットと同じ上限を使い続けます。'), ('分類を Priority ティアに変え、早く終わらせる', '料金が上がり、チャットと同じ上限も使い続けます。'), ('両方の再試行の回数を増やす', '混雑したときのリクエストが増え、スロットリングが悪化します。')], 'リアルタイムと大量の処理は、ティアとバッチ推論で分けます。'), ('エージェントの評価を、日中に少しずつ実行する。1 件の結果を見て、次に評価する内容を決める。数分の遅れは許容できる。コストを下げるには、どうするか。', [('serviceTier に flex を指定して呼び出す', '1 件ずつ結果が返り、Standard ティアより低い料金で処理できます。'), ('バッチ推論のジョブにまとめる', '料金は半額ですが、結果を 1 件ずつ見て次を決められません。'), ('serviceTier に priority を指定して呼び出す', '早く処理されますが、料金は上がります。'), ('プロビジョンドスループットを契約する', '日中に少しずつ使うだけでは、確保した量の大半が使われません。')], '数分の遅れを許容できる処理は、Flex ティアで安くなります。')]),

dict(skill='2.2.1',
 t='|SageMaker AI|で、独自のモデルだけを動かす',
 wrong='全モデルを EC2 の GPU で動かす',
 right='Bedrock にないモデルだけを動かす',
 need='独自に調整したモデルと公開モデルを、適した場所で動かしたい',
 cmp='''
 u=users:社員 | l=lambda:用途ごとに呼び分け | e-=ec2:6 つのモデル（GPU） & b+=bedrock:5 つのモデル
 . | . | s+=sagemaker:独自のモデル 1 つ
 - u>l; l>e bad 空き 70%
 + u>l; l>b; l>s''',
 prob='6 つのモデルを EC2 の GPU で動かしたため、運用に 3 人が必要で、GPU は 70% の時間が空いていた',
 key='「独自の重み・特別なライブラリ・インスタンスの選択」→ Amazon SageMaker AI のエンドポイント',
 kw=('オープンなモデルを自社で調整し、サーバーレスで動かしたい', 'Bedrock の Custom Model Import（対応する形式を確認）', '自社の重みを取り込み、Bedrock の API から呼び出す'),
 d='''場 ティアを分けて、お客様の待ち時間は 1.6 秒になりました。一方、研究部門は、6 つのモデルを EC2 の GPU で動かしています。
場 3 人が毎週の更新と夜間の障害に対応していました。6 つのうち 5 つは、Bedrock でも動かせるモデルでした。
し Bedrock にあるモデルは、そのまま API で使います。インスタンスの運用は不要です。
し 独自の構造のモデルや、特別なライブラリが必要なモデルだけを、SageMaker AI のエンドポイントで動かします。
ほ Custom Model Import は、対応するアーキテクチャの重みを取り込み、Bedrock の API から使う機能です。
試 「VPC の中で」「インスタンスの種類を選ぶ」「独自のコンテナ」→ SageMaker AI のエンドポイントです。''',
 fig=dict(title='|Bedrock と SageMaker AI|を、Lambda 関数で呼び分ける', g='''
 u=users:社員 | l=lambda:AWS Lambda／用途ごとに呼び分け | b=bedrock:Amazon Bedrock／公開モデル 4 つ | .
 . | . | i=bedrock:Amazon Bedrock Custom Model Import／自社で調整した重み 1 つ | s=s3:Amazon S3／モデルの重み
 . | . | e=sagemaker:SageMaker エンドポイント／独自のモデル 1 つ | g=endpoint:ゲートウェイエンドポイント／S3 への経路
 [region] * -u; [vpc] e g
 u>l 1; l>b 2; l>i 3; l>e 4; s>i; s>g 5; g>e''', steps=['利用する側は、用途の名前だけを指定します。モデルの場所は指定しません。', 'Bedrock にある 4 つのモデルは、API でそのまま呼び出します。', '自社で調整した重みは、形式が対応していれば、Custom Model Import で取り込みます。', '取り込めない構造のモデルだけを、SageMaker AI で動かします。', '重みは S3 に置き、VPC のゲートウェイエンドポイントを経由して取得します。'], d='''し 呼び出しを 1 つの Lambda 関数にまとめると、モデルを別の場所に移しても、アプリの変更は不要です。
ほ 検討の順番は、Bedrock のモデル → Custom Model Import → SageMaker JumpStart → 独自のコンテナです。
ほ SageMaker JumpStart は、公開モデルを、選んだインスタンスにデプロイする機能です。
試 「運用の負担が最も少ない」→ Bedrock。「ハイブリッドの構成」→ Bedrock と SageMaker AI の組み合わせです。
注 インターネットに出られない VPC では、S3 の VPC エンドポイントがないと、重みを読み込めません。'''),
 code=dict(title='|独自のモデル|を、VPC に接続したエンドポイントで動かす', sec='Python ・ Amazon SageMaker AI', cap='自社の重みと独自のコンテナで、SageMaker AI のエンドポイントを作るコード', lang='python', src='''
sm.create_model(
    ModelName="tana-v4", ExecutionRoleArn=ROLE,
    PrimaryContainer={
        "Image": IMAGE,                      # 独自のコンテナ
        "ModelDataSource": {"S3DataSource": {
            "S3Uri": "s3://minato-models/tana/v4/",
            "S3DataType": "S3Prefix",
            "CompressionType": "None"}}},
    VpcConfig={"Subnets": SUBNETS, "SecurityGroupIds": SG},
    EnableNetworkIsolation=True)

sm.create_endpoint_config(
    EndpointConfigName="tana-v4",
    ProductionVariants=[{
        "VariantName": "main", "ModelName": "tana-v4",
        "InstanceType": "ml.g6.12xlarge",    # GPU 24 GB × 4
        "InitialInstanceCount": 2}])
sm.create_endpoint(EndpointName="tana",
                   EndpointConfigName="tana-v4")''', marks=[(8, 'None', '圧縮せずに置きます。大型モデルは、展開に時間がかかるためです。'), (10, 'Isolation', 'コンテナから外部への通信を禁止します。重みの持ち出しを防ぎます。'), (17, '2', '2 台以上にすると、複数のアベイラビリティーゾーンに分散されます。')], d='''し モデル・エンドポイント設定・エンドポイントの 3 つに分かれています。設定だけを作り直して切り替えられます。
し `VpcConfig` のサブネットは、2 つ以上のアベイラビリティーゾーンから選びます。
ほ SageMaker Python SDK を使うと、同じ内容を短く書けます。
注 GPU のインスタンスには、アカウントごとの上限があります。必要な台数を、前もって申請します。'''),
 table=dict(title='|自由度と運用の負担|で、モデルの実行場所を選ぶ', cols=['実行場所', '選べる範囲', '運用の負担'], rows=[('Amazon Bedrock', 'モデル・サービスティア', 'ほぼなし'), ('Bedrock Custom Model Import', '対応する形式の、自社の重み', '少ない'), ('SageMaker JumpStart', '公開モデルと GPU の種類', '中程度'), ('SageMaker AI（独自のコンテナ）', '重み・ライブラリ・GPU', '多い'), ('Amazon EC2・Amazon EKS', 'すべて', '非常に多い')], hi=3, d='''し 下に行くほど自由度は上がり、更新・監視・障害の対応も増えます。
ほ Custom Model Import の料金は、動いているモデルのコピーの数と時間で決まります。時間は 5 分単位です。
試 「サーバーを管理したくない」とあれば、EC2 と EKS は外れます。
注 公開モデルの中には、商用利用に条件があるモデルもあります。ライセンスを確認してから使います。'''),
 quiz=[('研究チームが、独自の構造の LLM を動かす。特別なライブラリを使い、GPU の種類も選びたい。VPC にも接続する。運用の負担が最も少ない方法はどれか。', [('独自のコンテナを、VPC に接続した SageMaker AI のエンドポイントで動かす', '重み・ライブラリ・GPU を選べ、インスタンスの運用は SageMaker AI が行います。'), ('Custom Model Import で、重みを Bedrock に取り込む', '対応するアーキテクチャだけで、ライブラリと GPU は選べません。'), ('EC2 の GPU インスタンスで、独自のコンテナを動かす', '動かせますが、OS の更新・障害の対応・増減の仕組みも自社で運用します。'), ('SageMaker AI のサーバーレス推論に、モデルをデプロイする', 'GPU に対応していないため、GPU の種類を選べません。')], '独自のコンテナと GPU の選択が必要なら、SageMaker AI のエンドポイントです。'), ('公開の Llama 系のモデルを、自社で調整した。使用量は少なく不規則で、サーバーは管理したくない。対応するアーキテクチャとリージョンであることは確認した。どうするか。', [('Bedrock の Custom Model Import で取り込む', '自社の重みを取り込み、動いた分の料金で、Bedrock の API から使えます。'), ('SageMaker AI のエンドポイントを、GPU のインスタンス 1 台で動かす', '使わない時間も料金がかかり、インスタンスの種類と台数の管理も必要です。'), ('SageMaker JumpStart で、同じ系統の Llama をデプロイする', '選んだインスタンスの料金が、使わない時間もかかります。'), ('調整前の Llama をオンデマンドで呼び出し、毎回長い例を入れる', '調整した重みを使えず、毎回のトークンのコストも増えます。')], '自社で調整したモデルをサーバーレスで動かすのは、Custom Model Import です。')]),

dict(skill='2.2.2',
 t='|LMI コンテナ|で、大型モデルをメモリ不足なく動かす',
 wrong='従来の ML と同じ設定で動かす',
 right='メモリと起動時間を計算して動かす',
 need='大型モデルを、メモリ不足や起動のタイムアウトなしで動かしたい',
 cmp='''
 s-=s3:重み 140 GB（16 ビット） & q+=s3:重み 35 GB（4 ビット） | . | e-=sagemaker:SageMaker エンドポイント／従来のコンテナ・GPU 96 GB & l+=sagemaker:SageMaker エンドポイント／LMI コンテナ・GPU 96 GB
 . | . | t-=tag:起動の待ち時間／既定のまま & w+=tag:起動の待ち時間／1,200 秒
 - s>e bad メモリ不足; t>e bad タイムアウト
 + q>l 必要なメモリ 90 GB; w>l dash''',
 prob='140\xa0GB の重みが 96\xa0GB の GPU に収まらず、起動の待ち時間も既定のままだったため、4\xa0日間動かせなかった',
 key='「LLM のコンテナが、メモリ不足・起動のタイムアウトになる」→ 量子化・複数の GPU への分割と、待ち時間の延長',
 kw=('大型モデルを、複数の GPU に分けて動かしたい', 'LMI コンテナのテンソル並列', '1\xa0つの GPU に収まらない重みを、分けて読み込む'),
 d='''場 5 つのモデルを Bedrock に移し、運用は楽になりました。残る 1 つは、棚の写真から陳列を提案する、独自の大型モデルです。
場 担当は、以前の需要予測のモデルと同じ手順で動かしました。需要予測のモデルは 40 MB、今回は 140 GB です。
し GPU メモリには、重みのほかに、生成の途中の計算を保持する KV キャッシュが必要です。
し LMI コンテナは、量子化・テンソル並列・連続バッチ処理を、設定だけで使えます。
ほ インスタンスの CPU やメインメモリを増やしても、GPU メモリは増えません。
試 試験ガイドの例は、メモリ・GPU 使用率・トークンの処理に最適化したコンテナと、モデルの読み込みの方法です。''',
 fig=dict(title='|重みと KV キャッシュ|から、必要な GPU を決める', g='''
 . | s=s3:Amazon S3／重み 140 GB | n=sagemaker:Amazon SageMaker AI／量子化と評価 | p=s3:Amazon S3／重み 35 GB | .
 u=users:店舗の担当 | f=lambda:AWS Lambda／陳列の提案 | . | e=sagemaker:SageMaker エンドポイント／LMI コンテナ・GPU 96 GB | c=logs:Amazon CloudWatch Logs／起動のログ
 . | . | . | k=tag:KV キャッシュ／43 GB（長さ × 同時実行数） | .
 [region] * -u
 s>n 1; n>p 2; k>e 3 dash; p>e 4; e>c 5; u>f; f>e''', steps=['140 GB の重みを 4 ビットに量子化し、正確さの差を、評価データで測ります。', '量子化した重みは 35 GB です。S3 に、圧縮せずに保存します。', 'KV キャッシュは 43 GB です。重みと余裕を足すと 90 GB で、96 GB の GPU に収まります。', 'エンドポイントは、起動のときに重みを GPU に読み込みます。約 10 分です。', '起動のログで時間を確認し、ヘルスチェックを 1,200 秒まで待つ設定にします。'], d='''し KV キャッシュの 43 GB は、長さ 8,192 トークン、同時実行数 16 の設定で計算した値です。余裕は 15% です。
し `ml.g6.12xlarge` には、24 GB の GPU が 4 つあります。テンソル並列で、重みを 4 つに分けます。
ほ 量子化で正確さが足りなければ、GPU メモリの合計がもっと大きいインスタンスを選びます。
試 「1 人では動くが、同時に使うとメモリ不足」→ KV キャッシュの不足です。
注 重みを S3 に圧縮して置くと、展開の時間だけ起動が遅くなります。'''),
 code=dict(title='|必要な GPU メモリ|を、デプロイの前に見積もる', sec='Python ・ 見積もりの計算と、LMI コンテナの設定', cap='重みと KV キャッシュの大きさを計算し、LMI コンテナを設定するコード', lang='python', src='''def need_gb(params_b, bits, layers, kv_heads, head_dim,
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

ENV = {"OPTION_MAX_MODEL_LEN": "8192",
       "OPTION_MAX_ROLLING_BATCH_SIZE": "16",
       "OPTION_TENSOR_PARALLEL_DEGREE": "max"}
VARIANT = {"InstanceType": "ml.g6.12xlarge",      # GPU 24 GB × 4
           "ContainerStartupHealthCheckTimeoutInSeconds": 1200}''', marks=[(5, 'users', '同時実行数です。長さとの積に比例して、KV キャッシュが増えます。'), (15, '8192', '使う長さに制限します。モデルの最大値のままでは、メモリが足りません。'), (19, '1200', '起動のヘルスチェックを待つ秒数です。3,600 秒まで延ばせます。')], d='''し 計算の結果は、上から約 210 GB・90 GB・238 GB です。96 GB の GPU に収まるのは、2 つ目だけです。
し `1.15` は、実行に必要なメモリの余裕です。実際の使用量は、動かして確認します。
し 量子化済みの重みは、コンテナが自動で判別します。量子化の設定を足す必要はありません。
し GPU メモリが余るなら、同時実行数を増やします。1 台あたりの処理量が増え、コストが下がります。
注 設定の名前は、コンテナのバージョンで変わります。使うバージョンの文書で確認します。'''),
 table=dict(title='|LLM が動かない原因|ごとに、直し方を選ぶ', cols=['症状', '原因', '直し方'], rows=[('起動でメモリ不足', '重みが GPU に収まらない', '量子化・複数の GPU に分割'), ('実行中にメモリ不足', 'KV キャッシュの不足', '長さと同時実行数を制限'), ('起動のタイムアウト', '重みの読み込みに時間がかかる', '待ち時間を延ばす'), ('ディスクの容量不足', 'ボリュームが小さい', 'VolumeSizeInGB を増やす'), ('動くが、処理量が少ない', '1 件ずつ処理している', '連続バッチ処理')], hi=2, d='''し 原因は、CloudWatch Logs にあるコンテナのログで調べます。どの段階で停止したかを確認します。
ほ 台数を増やしても、メモリ不足は直りません。どのインスタンスも、モデルの全体を読み込むためです。
試 「ヘルスチェックに失敗」で、ログが読み込みの途中 → 起動の待ち時間の延長です。
注 起動に時間がかかるモデルは、急なスケールアウトに間に合いません。台数に余裕を持たせます。'''),
 quiz=[('60 GB の LLM を SageMaker AI にデプロイすると、「ヘルスチェックに失敗」で止まる。ログでは、モデルの読み込みの途中だった。どうするか。', [('起動のタイムアウトを延ばす', '読み込みが終わる前に、ヘルスチェックを待つ時間を過ぎています。'), ('インスタンスの数を増やす', 'どのインスタンスも、同じ読み込みの途中で止まります。'), ('重みを圧縮して、S3 に置き直す', '展開の時間が加わり、起動がさらに遅くなります。'), ('VolumeSizeInGB の値を増やす', 'ディスクの容量不足への対応です。待ち時間は変わりません。')], '大型モデルは、起動のヘルスチェックの待ち時間を延ばします。'), ('LLM のエンドポイントは、1 人では動くが、20 人が長い文書を送るとメモリ不足になる。重みは GPU メモリの半分に収まっている。原因と直し方はどれか。', [('KV キャッシュが足りない。長さか同時実行数を制限するか、GPU メモリを増やす', '生成の途中の計算を保持する領域が、長さと同時実行数に比例して増えます。'), ('メインメモリが足りない。CPU とメモリの多いインスタンスに変える', 'メインメモリを増やしても、GPU メモリは増えません。'), ('読み込みの時間が足りない。起動のタイムアウトを延ばす', '起動は終わっています。実行中のメモリ不足は直りません。'), ('ディスクが足りない。VolumeSizeInGB の値を増やす', 'ディスクは重みの保存に使います。KV キャッシュは GPU メモリに置きます。')], '実行中のメモリ不足は、KV キャッシュを疑います。')]),

dict(skill='2.2.2 2.2.1',
 t='|SageMaker AI の自動スケーリング|を、同時実行数で行う',
 wrong='CPU 使用率で台数を増やす',
 right='同時実行数で台数を増やす',
 need='同時に使う人が増えても、待たせずに、GPU を無駄なく使いたい',
 cmp='''
 l=lambda:90 店の写真を処理 | e=sagemaker:SageMaker エンドポイント／陳列のモデル | m-=cloudwatch:CPU 使用率 & n+=cloudwatch:同時実行数
 . | c-=autoscaling:Application Auto Scaling／70% を超えたら追加 & a+=autoscaling:Application Auto Scaling／12 件を超えたら追加 | .
 - l>e bad 最長 4 分; e>m; m>c bad 12% のまま
 + l>e 3 秒; e>n; n>a; a>e''',
 prob='GPU の処理が混雑しても CPU 使用率は 12% のままで、台数が増えず、90\xa0人が最長 4\xa0分待った',
 key='「LLM のエンドポイントを、混雑に合わせて増やす」→ 1 台あたりの同時実行数でターゲット追跡',
 kw=('同じ GPU で、より多くのリクエストを処理したい', 'LMI コンテナの連続バッチ処理', '終わった分から次を入れて、GPU を空けずに使う'),
 d='''場 大型モデルは、GPU のインスタンス 1 台で動きました。陳列を見直す火曜の朝、90 店の担当が同時に写真を送り、応答が止まりました。
場 自動スケーリングの条件は CPU 使用率 70% でした。CPU は 12% のままで、GPU は 1 件ずつしか処理していませんでした。
し 連続バッチ処理は、複数のリクエストを同じ GPU で同時に進め、終わった分から次を入れます。
し ターゲット追跡は、1 台あたりの同時実行数が目標に近づくように、台数を変えます。
ほ GPU 使用率も参考になりますが、待っているリクエストの数は分かりません。
試 「CPU 使用率は低いのに遅い」「LLM のスケーリング」→ 同時実行数のメトリクスです。''',
 fig=dict(title='|同時実行数 12|を目標に、インスタンスを追加する', g='''
 u=users:90 店の担当 | l=lambda:AWS Lambda／陳列の提案 | g=sagemaker:1・2 台目（各 16 件） | h=sagemaker:3〜8 台目（追加分） | .
 . | . | c=cloudwatch:Amazon CloudWatch／同時実行数 | a=autoscaling:Application Auto Scaling／目標は 12 | t=tag:スケジュール／火曜の朝に 6 台
 [region] * -u; [box SageMaker エンドポイント] g h
 u>l; l>g 1; g>c 2; c>a 3; a>h 4; t>a 5''', steps=['連続バッチ処理で、1 台が最大 16 件を同時に処理し、空いた分に次を入れます。', 'エンドポイントは、1 台あたりの同時実行数を、10 秒ごとに CloudWatch に記録します。', '目標の 12 を超えた状態が続くと、インスタンスを追加します。', '追加した分は、約 10 分後に使えます。そのため、上限の 16 件より少ない 12 件を目標にします。', '混雑が分かっている火曜の朝は、スケジュールで先に 6 台に増やします。'], d='''し 同時実行数は、処理中と待機中のリクエストの合計です。待機中のリクエストが増えると、すぐに値が上がります。
し 高解像度のメトリクスは 10 秒ごとです。1 分ごとのメトリクスより、早く反応します。
ほ サーバーレス推論は GPU に対応していません。LLM には、リアルタイムか非同期のエンドポイントを使います。
試 「1 件ごとの処理時間が大きく違う」→ 1 分あたりの呼び出し数ではなく、同時実行数で増減させます。
注 スケールインのクールダウンは長めにします。減らした直後に混雑すると、また起動を待つためです。'''),
 code=dict(title='|同時実行数のターゲット追跡|を、エンドポイントに設定する', sec='Python ・ Application Auto Scaling', cap='1 台あたりの同時実行数 12 を目標に、2〜8 台で増減させるコード', lang='python', src='''
KEY = {"ServiceNamespace": "sagemaker",
       "ResourceId": "endpoint/tana/variant/main",
       "ScalableDimension": "sagemaker:variant:DesiredInstanceCount"}
METRIC = "SageMakerVariantConcurrentRequestsPerModelHighResolution"

aas.register_scalable_target(**KEY, MinCapacity=2, MaxCapacity=8)
aas.put_scaling_policy(
    **KEY, PolicyName="concurrency", PolicyType="TargetTrackingScaling",
    TargetTrackingScalingPolicyConfiguration={
        "TargetValue": 12.0,
        "PredefinedMetricSpecification": {
            "PredefinedMetricType": METRIC},
        "ScaleOutCooldown": 600, "ScaleInCooldown": 900})

for name, at, low in (("tana-open", "cron(30 7 ? * TUE *)", 6),
                      ("tana-close", "cron(0 12 ? * TUE *)", 2)):
    aas.put_scheduled_action(
        **KEY, ScheduledActionName=name, Schedule=at,
        Timezone="Asia/Tokyo",
        ScalableTargetAction={"MinCapacity": low})''', marks=[(4, 'Concurrent', '処理中と待機中のリクエストの合計です。10 秒ごとに記録されます。'), (10, '12.0', '1 台の上限は 16 件です。上限になる前に、台数を増やし始めます。'), (15, '30 7', '火曜の 7 時 30 分に、最小の台数を 6 に上げます。12 時に 2 に戻します。')], d='''し `MinCapacity` は 2 です。1 台が故障しても、もう 1 台で応答できます。
し `ScaleOutCooldown` は、台数を増やした後に、次の判断を待つ秒数です。起動の時間に合わせます。
ほ 推論コンポーネントを使うと、1 台に複数のモデルを置き、モデルごとにコピーの数を変えられます。
注 スケジュールの時刻は `Timezone` で指定します。省略すると、UTC として評価されます。'''),
 table=dict(title='LLM の混雑を判断する、|メトリクスの選び方|', cols=['メトリクス', '分かること', '使い方'], rows=[('同時実行数', '処理能力が足りるか', '自動スケーリングの目標'), ('最初のトークンまでの時間', '待ち時間の長さ', '応答の速さの監視'), ('1 秒あたりのトークン数', 'GPU の処理量', '必要な台数の見積もり'), ('GPU 使用率', 'GPU が動いている割合', '効率の確認'), ('CPU 使用率', 'LLM の混雑は分からない', '使わない')], hi=0, d='''し 応答の速さは、最初のトークンまでの時間と、その後の生成の速さに分けて測ります。
し 目標の値は、負荷テストで決めます。応答が遅くならない同時実行数を測り、その 70〜80% を目安にします。
試 「自動スケーリングが動かない」とあれば、最初にメトリクスの選び方を確認します。
注 平均だけを見ると、一部の長い待ち時間を見落とします。95 パーセンタイルも確認します。'''),
 quiz=[('SageMaker AI にデプロイした LLM が、混雑すると遅い。自動スケーリングは CPU 使用率 70% で設定され、CPU 使用率は 15% のままである。どう直すか。', [('1 台あたりの同時実行数のメトリクスで、ターゲット追跡にする', 'LLM の計算は GPU で行うため、混雑は CPU ではなく、同時実行数に現れます。'), ('CPU 使用率の目標を、10% に下げる', '混雑していない時間も台数が増え、混雑に合わせた増減になりません。'), ('CPU の多いインスタンスに変える', 'LLM の計算は GPU で行うため、速くなりません。'), ('サーバーレス推論のエンドポイントに変える', 'GPU に対応していないため、GPU が必要な LLM は動かせません。')], 'LLM のエンドポイントは、同時実行数で自動スケーリングします。'), ('LLM のエンドポイントで、GPU 使用率は低いのに、待機中のリクエストが多い。1\xa0人の応答が終わるまで、次の人の処理が始まらない。コストを増やさずに処理量を増やすには、どうするか。', [('LMI コンテナの連続バッチ処理を使う', '終わった分から入れ替えるので、GPU を空けずに使えます。'), ('GPU メモリの大きいインスタンスに変える', 'コストが増え、1 件ずつ処理する動きも変わりません。'), ('インスタンスを 2 台に増やす', '処理量は増えますが、コストも 2 倍になります。'), ('ストリーミングで、最初の文字を早く返す', '処理中の人は早く読めますが、次の人の処理は始まりません。')], 'GPU を効率よく使うには、連続バッチ処理を使います。')]),

dict(skill='2.2.3',
 t='|Model Distillation|で、決まった処理を小型モデルに移す',
 wrong='大型モデルを使い続ける',
 right='蒸留した小型モデルに移す',
 need='決まった処理を、同じ品質のまま、より安く、速くしたい',
 cmp='''
 s=s3:伝票 1 日 9 万件 | l=lambda:項目の抽出 | b-=bedrock:大型モデル（月 380 万円） & m+=bedrock:小型モデル（月 46 万円）
 . | d=dynamodb:抽出した項目 | t+=bedrock:大型モデル（教師）
 - s>l; l>b bad; l>d
 + s>l; l>m; t>m 学習; l>d''',
 prob='伝票の項目を抽出する決まった処理に、大型モデルと長いプロンプトを使い続け、月\xa0380\xa0万円かかっていた',
 key='「大型モデルの品質を、小さく安いモデルで」→ Amazon Bedrock Model Distillation（蒸留）',
 kw=('簡単な処理は小型モデル、難しい処理だけ大型モデルにしたい', 'モデルカスケード', '小型モデルから順に処理し、不合格の分だけを大型モデルに渡す'),
 d='''場 自動スケーリングが動くようになりました。コストの表で次に大きいのは、伝票から項目を抽出する処理です。
場 大型モデルの正解率は 96% ですが、処理の内容は 1 年間同じです。日付・店・金額・品名を、毎日 9 万件、長いプロンプトで抽出していました。
し 蒸留は、教師モデルの回答で、生徒モデルを学習させます。人が正解を書く作業が減ります。
し モデルカスケードは、最初に小型モデルで処理し、検証に合格しなかった分だけを大型モデルに渡します。
ほ ファインチューニングは、正解付きのデータを自分で用意します。教師モデルでも正確さが足りないときの方法です。
試 試験ガイドの例は、適切なモデルの選択、特定の処理への小型モデル、モデルカスケードです。''',
 fig=dict(title='|蒸留した小型モデル|で処理し、不合格の分だけ大型モデルに渡す', g='''
 p=s3:Amazon S3／プロンプト 8,000 件 | . | s=s3:Amazon S3／毎日の伝票 9 万件 | .
 j=bedrock:Amazon Bedrock Model Distillation／小型モデルの学習 | m=bedrock:Amazon Bedrock／蒸留した小型モデル | l=lambda:AWS Lambda／抽出と検算 | d=dynamodb:Amazon DynamoDB／抽出した項目
 t=bedrock:Amazon Bedrock／大型モデル（教師） | . | b=bedrock:Amazon Bedrock／大型モデル（不合格の 6%） | .
 [region] *
 p>j 1; t>j 2 回答; j>m 3; s>l; l>m 4 both; l>b 5 both; l>d 6''', steps=['実際の伝票から作ったプロンプト 8,000 件を、蒸留のジョブに渡します。', 'ジョブの中で、教師モデルが回答を作り、その回答で小型モデルを学習させます。', '学習に使っていない 500 件で評価し、合格した小型モデルを本番で使います。', '毎日の伝票から、小型モデルで項目を抽出し、明細の合計と請求額を比べます。', '合計が一致しない 6% の伝票だけを、大型モデルで処理し直します。', '検算に合格した結果だけを、DynamoDB に登録します。'], d='''し 教師と生徒には、使えるモデルの組み合わせとリージョンが決まっています。対応表で確認します。
し 蒸留したモデルは、カスタムモデルのオンデマンドデプロイか、プロビジョンドスループットで呼び出します。
ほ モデルが答えた確信度は、実際の正確さと一致しないことがあります。切り替えの条件には使いません。
試 「正解のデータが少ない」「大型モデルの品質は十分」「コストを下げたい」→ 蒸留です。
注 伝票の形式が変わると、正解率が下がります。不合格の割合を監視し、増えたら学習し直します。'''),
 code=dict(title='|蒸留のジョブ|を作り、カスケードで呼び出す', sec='Python ・ Amazon Bedrock のモデルのカスタマイズ', cap='教師と生徒のモデルを指定し、検算の結果で大型モデルに切り替えるコード', lang='python', src='''br.create_model_customization_job(
    jobName="slip-distill-v1",
    customModelName="slip-small-v1",
    roleArn=ROLE,
    baseModelIdentifier=STUDENT,         # 小型モデル
    customizationType="DISTILLATION",
    trainingDataConfig={
        "s3Uri": "s3://minato-train/slip/prompts.jsonl"},
    outputDataConfig={"s3Uri": "s3://minato-train/out/"},
    customizationConfig={"distillationConfig": {
        "teacherModelConfig": {
            "teacherModelIdentifier": TEACHER,
            "maxResponseLengthForInference": 800}}})

def read_slip(text):                     # 毎日の処理
    for model, name in ((SMALL, "小型"), (LARGE, "大型")):
        x = extract(text, model)
        if x and sum(r["yen"] for r in x["rows"]) == x["total"]:
            return x, name
    return to_human(text), "人"''', marks=[(6, 'DISTILLATION', '教師モデルの回答で、生徒モデルを学習させる指定です。'), (8, 'prompts', '本番の入力と、同じ形式のプロンプトを用意します。'), (18, 'total', 'モデルの確信度ではなく、検算の結果で切り替えます。')], d='''し 学習のデータは、実際のプロンプトを集めるだけで始められます。モデル呼び出しのログからも作れます。
し `maxResponseLengthForInference` は、教師モデルの回答の長さの上限です。必要な長さに制限します。
し 入力の `text` は、伝票の画像から文字を取り出した結果です。文字の取り出しには、Amazon Textract などを使います。
し 大型モデルでも検算が合わない伝票は、人が確認します。文字が欠けた伝票などです。
注 教師モデルの誤りも、生徒モデルに引き継がれます。ジョブの前に、一部を回答させて確認します。'''),
 table=dict(title='推論のコストを下げる方法を、|試す順番|で選ぶ', cols=['順番', '方法', '向く場面'], rows=[('1', '小型モデル＋プロンプトの改善', '処理が簡単・回答の形が決まっている'), ('2', 'モデルカスケード', 'コードで合否を判定できる'), ('3', '蒸留', '同じ処理が大量に続く'), ('4', 'ファインチューニング', '教師モデルの正確さが足りない'), ('5', '量子化して自社で運用', '使用量が非常に多い')], hi=2, d='''し 上から順に試します。下に行くほど、準備の時間と運用の負担が増えます。
ほ プロンプトキャッシュとバッチ推論は、モデルを変えずにコストを下げる方法です。先に検討します。
試 「簡単な質問が多く、難しい質問が少し混ざる」→ モデルカスケードです。
注 1 件あたりの料金だけでなく、誤りを直す人の時間も含めて比べます。'''),
 quiz=[('問い合わせの要約に、大型モデルを使っている。品質は十分だが、件数が多くコストが高い。小型モデルでは品質が足りず、正解のデータも少ない。どうするか。', [('Bedrock Model Distillation で、小型モデルを学習させる', '大型モデルの回答で学習するので、正解のデータが少なくても始められます。'), ('正解付きのデータを数万件作り、小型モデルをファインチューニングする', '方法としては可能ですが、正解を作るのに時間がかかります。'), ('大型モデルを、Priority ティアで呼び出す', '待ち時間は短くなりますが、料金は上がります。'), ('小型モデルに変え、要約を短くする', 'コストは下がりますが、品質は足りないままです。')], '正解のデータが少なく、大型モデルの品質が十分なら、蒸留です。'), ('請求書の項目を、小型モデルから順に試して抽出する構成にしたい。どの条件で、大型モデルに渡すのがよいか。', [('明細の合計と請求額が合わないなど、コードの検証に不合格だったとき', '計算で確かめられる基準なので、誤りを見逃しにくくなります。'), ('モデルが答えた確信度が低いとき', '確信度の値は、実際の正確さと一致しないことがあります。'), ('すべての請求書を両方のモデルで処理し、結果が違うとき', '大型モデルを全件に使うので、コストが下がりません。'), ('小型モデルの応答が 5\xa0秒を超えたとき', '応答の時間では、内容の誤りは分かりません。')], 'カスケードの切り替えは、コードで検証できる条件で決めます。')]),

dict(skill='2.2.3 2.2.2',
 t='|推論コンポーネント|で、使わない時間は 0 台にする',
 wrong='使わない時間も 2 台動かす',
 right='0 台に減らし、使う前に起動する',
 need='週に数時間しか使わないモデルの料金を、使う時間の分だけにしたい',
 cmp='''
 l=lambda:リクエストの受付 | . | e-=sagemaker:SageMaker エンドポイント／常に 2 台 & i+=sagemaker:SageMaker 推論コンポーネント／最小 0 台
 q+=sqs:起動までのキュー | w+=lambda:キューの処理 | a+=autoscaling:Application Auto Scaling／火曜の朝に起動
 - l>e bad 96% は未使用
 + l>q; q>w; w>i; a>i''',
 prob='週に 6 時間しか使わないモデルを 24 時間 2 台で動かし、コストの 96% が使わない時間にかかっていた',
 key='「使わない時間は 0 台に」→ SageMaker AI の推論コンポーネントのスケールイン、または非同期推論',
 kw=('入力が大きく処理に数分かかり、結果は後でよい', 'SageMaker AI の非同期推論', 'リクエストをキューに入れて処理し、結果を S3 に保存する'),
 d='''場 伝票の処理のコストは、8 分の 1 になりました。最後は、陳列を提案するモデルです。使うのは、毎週火曜の朝と、月末の 2 日間だけです。
場 以前は手作業で停止していましたが、起動を忘れた火曜に、90 店の担当が 20 分待ちました。それから、常に 2 台を動かしています。
し 推論コンポーネントは、モデルごとにコピーの数を設定する単位です。最小を 0 にすると、インスタンスも 0 台になります。
し 0 台のときに呼び出すと、エラーになります。リクエストを SQS のキューに残し、起動した後に処理します。
ほ 非同期推論も 0 台まで減らせます。入力は 1 GB、処理時間は 1 時間までです。
試 「断続的な使用」「GPU」「コストを最小に」→ 0 台へのスケールインです。''',
 fig=dict(title='|スケジュールとアラーム|で、モデルを 0 台から起動する', g='''
 . | . | . | . | c=cloudwatch:CloudWatch アラーム／0 台のときの失敗
 u=users:店舗の担当 | l=lambda:AWS Lambda／リクエストの受付 | q=sqs:Amazon SQS／起動までのキュー | w=lambda:AWS Lambda／キューの処理 | i=sagemaker:SageMaker 推論コンポーネント／陳列のモデル
 . | . | . | t=tag:スケジュール／火曜 7 時 30 分 | a=autoscaling:Application Auto Scaling／コピー 0〜8
 [region] * -u
 t>a; a>i 1; u>l; l>q 2; q>w; w>i 3; i>c 4; c>a 5''', steps=['火曜の 7 時 30 分に、スケジュールで起動します。約 10 分で使えます。', '写真のリクエストは、SQS のキューに保存し、起動が終わるまで残します。', 'Lambda がリクエストを取り出し、モデルを呼び出します。0 台のときは失敗し、キューに戻ります。', '0 台のときの呼び出しの失敗は、CloudWatch に記録されます。', 'アラームが、ステップスケーリングで 1 つ起動します。'], d='''し 写真は S3 に置き、キューのメッセージには、写真の保存場所だけを入れます。
し エンドポイント設定の `ManagedInstanceScaling` で、`MinInstanceCount` を 0 にします。
し リクエストのない時間が続くと、先にモデルのコピーが 0 になり、その後でインスタンスが 0 台になります。
ほ 対応する形式のモデルなら、Bedrock の Custom Model Import でも、使わない時間の料金をなくせます。
試 「0 台から増えない」→ ステップスケーリングと、`NoCapacityInvocationFailures` のアラームが必要です。
注 SQS の可視性タイムアウトと最大受信数は、起動の約 10 分より長く再試行が続く値にします。
注 使いたい時刻に、GPU の空きがないことがあります。重要な日は、早めに起動します。'''),
 code=dict(title='|0 台のときのリクエスト|を検知し、モデルを起動する', sec='Python ・ 推論コンポーネントと CloudWatch', cap='最小を 0 にし、リクエストが届いたら 1 つ起動する設定のコード', lang='python', src='''RES = "inference-component/tana-v4"
DIM = "sagemaker:inference-component:DesiredCopyCount"
aas.register_scalable_target(
    ServiceNamespace="sagemaker", ResourceId=RES,
    ScalableDimension=DIM, MinCapacity=0, MaxCapacity=8)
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
    AlarmActions=[wake["PolicyARN"]])''', marks=[(5, 'MinCapacity=0', 'コピーの数を 0 まで減らせます。推論コンポーネントで使える設定です。'), (16, 'NoCapacity', '0 台のときの、呼び出しの失敗の数です。'), (21, 'PolicyARN', 'アラームが、ステップスケーリングのポリシーを実行します。')], d='''し 1 つ以上のときの増減は、ターゲット追跡のポリシーを別に作ります。このコードは、0 から 1 にする部分です。
し `ChangeInCapacity` は、今の数に加える数を指定します。ここでは 1 つ増やします。
ほ ターゲット追跡だけでは、0 台から増えません。0 から 1 への起動には、ステップスケーリングを使います。
注 この設定では、誤ったリクエストが 1 件届いても起動し、その分の料金がかかります。
注 エンドポイントの側の最小も 0 にします。1 のままだと、インスタンスの料金がかかり続けます。'''),
 table=dict(title='|使用頻度の低いモデル|の、デプロイの方法を選ぶ', cols=['方法', '待ち時間', '向く場面'], rows=[('Custom Model Import', '最初の呼び出しだけ長い', '対応する形式・不規則な使用'), ('推論コンポーネント（0 台）', '起動に数分以上', '使う時間が決まっている'), ('非同期推論', '数分〜（キューで待つ）', '大きな入力・結果は後でよい'), ('バッチ変換', 'ジョブが終わるまで', '大量のデータを一括で処理'), ('常に 1 台以上', '短い', '人が待つ')], hi=1, d='''し 使用時間が短いほど、0 台にする効果が大きくなります。先に、1 週間の使用時間を記録します。
ほ Custom Model Import は、モデルの準備が終わるまで `ModelNotReadyException` を返します。AWS SDK が自動で再試行します。
ほ 非同期推論は、完了を SNS で通知できます。結果は S3 に保存されます。
試 「入力が数百 MB」「処理に数分」「結果は後でよい」→ 非同期推論です。
注 0 台にしても、S3 に置いた重みの料金は残ります。不要なモデルは削除します。'''),
 quiz=[('社内のアプリが、SageMaker AI の GPU のモデルを平日の日中だけ使う。夜と週末の料金をなくしたい。朝の最初のリクエストは、起動が終わるまで待てる。どうするか。', [('推論コンポーネントで最小を 0 にし、朝のスケジュールと、リクエストのアラームで起動する', '使わない時間はインスタンスが 0 台になり、必要になる前に起動できます。'), ('最小を 1 台にして、同時実行数のターゲット追跡で増減させる', '混雑には対応できますが、夜と週末も 1 台分の料金がかかります。'), ('最小を 0 にして、CPU 使用率のターゲット追跡だけを設定する', '0 台から増やすには、ステップスケーリングとアラームも必要です。'), ('サーバーレス推論のエンドポイントに変える', '使わない時間の料金はなくなりますが、GPU に対応していません。')], '0 台まで減らすのは推論コンポーネント、起動はスケジュールとアラームです。'), ('1 件の入力が 400 MB の動画で、処理に 8 分かかる。1 日に数十件で、結果は後で受け取れればよい。使わない間のコストは抑えたい。どうするか。', [('SageMaker AI の非同期推論を使い、0\xa0台まで減らす設定にする', '大きな入力を S3 で受け取り、キューに入れて処理し、使わない間は減らせます。'), ('リアルタイム推論のエンドポイントを、最小\xa01\xa0台で動かす', '入力の大きさと処理時間の上限を超え、使わない間の料金もかかります。'), ('サーバーレス推論のエンドポイントで動かす', '大きな入力と、数分かかる処理には対応していません。'), ('Lambda 関数の中でモデルを動かし、同期で呼び出す', '大きな入力を渡せず、GPU も使えません。')], '大きな入力と長い処理で、結果を後で受け取るなら、非同期推論です。')])]
SERVICES = [('bedrock', 'Amazon Bedrock', 'オンデマンド・予約・サービスティア・バッチ推論'),
 ('lambda', 'AWS Lambda', '用途ごとに、モデルとティアを選んで呼び出す'),
 ('sagemaker', 'Amazon SageMaker AI', '独自のモデルを、選んだ GPU で動かす'),
 ('ci-tool', 'LMI コンテナ', '大型モデルの量子化・分割・連続バッチ処理'),
 ('bedrock', 'Bedrock Model Distillation', '大型モデルの回答で、小型モデルを学習させる'),
 ('autoscaling', 'Application Auto Scaling', '同時実行数とスケジュールで、台数を変える'),
 ('sqs', 'Amazon SQS', '起動を待つリクエストを保存するキュー'),
 ('cloudwatch', 'Amazon CloudWatch', 'トークン数・同時実行数・待ち時間の監視')]
SOURCES = ['https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html|Bedrock：サービスティア',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html|Bedrock：プロビジョンドスループット',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html|Bedrock：バッチ推論',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/capacity-limits-cost-optimization.html|Bedrock：容量・上限・コストの最適化',
 'https://docs.aws.amazon.com/scheduler/latest/UserGuide/managing-schedule-flexible-time-windows.html|EventBridge Scheduler：柔軟な時間枠',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html|Bedrock：Custom Model Import',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/large-model-inference-hosting.html|SageMaker AI：大型モデルの推論の設定',
 'https://github.com/deepjavalibrary/djl-serving/blob/master/serving/docs/lmi/deployment_guide/configurations.md|LMI コンテナ：設定の一覧',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/endpoint-auto-scaling.html|SageMaker AI：自動スケーリング',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation-supported.html|Bedrock：蒸留に対応するモデル',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/deploy-custom-model-on-demand.html|Bedrock：カスタムモデルのオンデマンドデプロイ',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/endpoint-auto-scaling-zero-instances.html|SageMaker AI：0 台へのスケールイン',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/async-inference.html|SageMaker AI：非同期推論']
