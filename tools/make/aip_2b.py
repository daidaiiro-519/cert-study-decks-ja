# -*- coding: utf-8 -*-
"""AIP-C01 分野2 その2（タスク 2.2：モデルのデプロイ）の原稿。"""
META = dict(gl_per=10,
 id='aip-2b',
 task='2.2',
 title='モデルのデプロイ',
 part_title='分野2 その2',
 task_ja='基盤モデルのデプロイ戦略を実装する',
 hero=('基盤モデルの', 'デプロイ戦略'),
 hero_sub='Amazon Bedrock・AWS Lambda・Amazon SageMaker AI・LMI コンテナ・Application Auto Scaling・Amazon CloudWatch',
 intro='発注のエージェントは 380 店に広がり、朝 6 時に一斉に動きます。独自のモデルを動かす計画もあります。料金の選び方から自動スケーリングまでを、7 つのケースで学びます。',
 how_title='モデルのデプロイは、|使用量 → 実行場所 → 小型化|の順に決める',
 how=[('1. 使用量', 'blue', 'cloudwatch:使用量|1 分ごとに集計 -> bedrock:Amazon Bedrock|料金の形を選ぶ', ['最初は、オンデマンドで始めます。', '一定の量が続くなら、予約を検討します。', '急がない処理は、料金の低いティアに移します。']), ('2. 実行場所', 'purple', 'sagemaker:SageMaker AI|独自のモデル -> ec2:GPU|メモリで選ぶ', ['Bedrock にないモデルだけを、自分で動かします。', '重みと同時実行数から、GPU メモリを見積もります。', '起動にかかる時間を、先に測ります。']), ('3. 小型化', 'green', 'bedrock:大型モデル|教師 -> bedrock:小型モデル|生徒', ['決まった処理は、蒸留した小型モデルに移します。', '検証に合格しない分だけを、大型モデルに渡します。', '使わない時間は、0 台にします。'])],
 goal='推論のコストが、4 分の 1 になった構成',
 back='7 つの間違いを直した構成',
 closing=('オンデマンドで始め、', '使用量を見て予約を決める'),
 rules=[('いつも使う量だけを予約する', 'ピークに合わせて予約すると、使わない分にも料金がかかる'), ('LLM は、GPU メモリと起動時間で設計する', 'CPU 使用率で自動スケーリングしても、混雑に間に合わない'), ('決まった処理は、小型モデルに蒸留する', '大型モデルは、小型モデルを学習させる教師として使う')],
 next='次は「分野2 その3・エンタープライズ統合」（タスク 2.3）',
 terms={'教師のモデル': '蒸留で、手本の回答を作る大型モデル', '生徒のモデル': '蒸留で、教師の回答を学習する小型モデル', 'オンデマンド推論': '使ったトークンの分だけ払う、予約のない使い方', 'プロビジョンドスループット': 'モデルの処理能力を、時間単位の料金で確保する方法', 'Reserved ティア': '1 分あたりのトークン数を、1 か月か 3 か月の契約で確保するサービスティア', 'Flex ティア': '遅延を許容できるリクエストを、低い料金で処理するサービスティア', 'LMI コンテナ': 'SageMaker AI で大型モデルを動かすための、AWS が用意したコンテナ（Large Model Inference）', 'KV キャッシュ': '生成の途中の計算結果を保持する、GPU メモリの領域', '連続バッチ処理': '終わったリクエストから順に入れ替えて、GPU を空けずに使う方法', '量子化': 'モデルの重みの精度を下げて、必要なメモリを減らすこと', '蒸留': '大型モデルの回答で、小型モデルを学習させること', '推論コンポーネント': 'SageMaker AI のエンドポイントで、モデルごとにコピーの数を設定する単位', 'モデルカスケード': '小型モデルから順に処理し、必要なときだけ大型モデルに渡す構成', 'コールドスタート': '停止した状態から、応答できるようになるまでの待ち時間'},
 d_how='''章 タスク 2.2 で問われるのは、使い方に合うデプロイ、LLM に固有のメモリと起動の課題、コストと性能を両立する最適化の 3 つです。
章 最初は Bedrock のオンデマンドで始め、使用量と要件が決まってから、別の方法に移します。
読 左の列から順に検討します。右の列は、処理の内容が決まってから行う最適化です。''',
 d_task='''章 使用量の形と急ぎの度合いで、Bedrock の料金の形を選びます。
章 SageMaker AI で大型モデルを動かし、同時実行数で自動スケーリングします。
章 蒸留と 0 台へのスケールインで、推論のコストを減らします。
読 ケース 1・2 が Bedrock の使い方、ケース 3〜5 が SageMaker AI、ケース 6・7 がコストの最適化です。''',
 goal_g='''
 u=users:お客様 | l=lambda:AWS Lambda／用途ごとにティアを選択#2 | r=bedrock:Amazon Bedrock／予約とオンデマンド#1 | .
 . | . | s=bedrock:Amazon Bedrock／蒸留した小型モデル#6 | c=cloudwatch:Amazon CloudWatch／使用量と同時実行数
 w=users:店舗の担当 | q=sqs:Amazon SQS／起動までのキュー#7 | e=sagemaker:Amazon SageMaker AI／独自のモデル#3,4 | a=autoscaling:Application Auto Scaling／台数の増減#5
 [region] *
 u>l; l>r; l>s 伝票; w>q; q>e; r>c dash; c>a; a>e''',
 d_goal='''章 お客様の会話と伝票の処理は Bedrock で、独自のモデルだけを SageMaker AI で動かします。
章 共通の Lambda 関数が、用途ごとにモデルとサービスティアを選びます。
読 ①②⑥が Bedrock の使い方、③④⑤⑦が SageMaker AI の使い方です。
読 右の列は、使用量を監視し、台数を変える仕組みです。''')
CASES = [
dict(skill='2.2.1',
 t='|Bedrock の予約とオンデマンド|を、使用量で分ける',
 wrong='ピークに合わせて予約する',
 right='いつも使う量だけを予約する',
 need='利用が朝に集中しても、スロットリングを避け、コストも抑えたい',
 cmp='''
 a=agentcore:380 店のエージェント | l=lambda:呼び出しの共通処理 | p-=bedrock:ピークの量を予約 & r+=bedrock:いつも使う量を予約
 . | . | o+=bedrock:オンデマンド
 - a>l; l>p bad 使用率 11%
 + a>l; l>r 78%; l>o ピーク''',
 prob='朝 6 時のピークに合わせて 1 日中予約したため、使用率は 11% で、月 620 万円を払っていた',
 key='「使用量が予測できない」→ オンデマンド。「一定の量が続き、確実に確保したい」→ 予約',
 kw=('カスタマイズしたモデルを、決まった量で確実に動かしたい', 'プロビジョンドスループット', 'オンデマンドは、Lambda から API を呼び出すだけで始められる'),
 d='''場 発注のエージェントは、朝 6 時に 380 店で一斉に動きます。初日は、1 割の店でスロットリングが発生しました。
場 担当は、6 時の使用量を 24 時間分予約しました。7 時からの使用量はほとんど 0 で、請求は月 620 万円になりました。
し オンデマンドは、使ったトークンの分だけの料金です。使用量の予測は不要です。
し Reserved ティアは、1 分あたりのトークン数を、1 か月か 3 か月の契約で確保します。
ほ プロビジョンドスループットは、モデルユニットを時間単位で確保します。カスタマイズしたモデルにも使います。
試 試験ガイドの例は、Lambda のオンデマンド呼び出し、プロビジョンドスループット、SageMaker AI エンドポイントです。''',
 fig=dict(title='|いつも使う量は予約|、|ピークはオンデマンド|で処理する', g='''
 e=eventbridge:Amazon EventBridge／開始の時刻を分散 | a=agentcore:AgentCore Runtime／発注のエージェント（380 店） | r=bedrock:Amazon Bedrock／Reserved ティア | c=cloudwatch:Amazon CloudWatch／1 分ごとの使用量
 . | . | o=bedrock:Amazon Bedrock／オンデマンド | .
 . | s=s3:Amazon S3／夜間の集計データ | b=bedrock:Amazon Bedrock／バッチ推論 | .
 [region] *
 r>c 1 dash; a>r 2; r>o 3; s>b 4; e>a 5''', steps=['1 分ごとの入力と出力のトークン数を、2 週間分集計します。', 'いつも使う量だけを、Reserved ティアで確保します。', '確保した量を超えた分は、自動でオンデマンド（Standard ティア）に移ります。', '翌朝まででよい集計は、バッチ推論に移します。料金はオンデマンドの半額です。', '開始の時刻を店ごとに 15 分の範囲で分散し、ピークを下げます。'], d='''し Reserved ティアの契約は、1 分あたり入力 100,000 トークン・出力 10,000 トークンからです。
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
    print(f"{p:3}% 点  予約 {cap:8.0f}/分  使用率 {rate:.0%}")''', marks=[(8, '60', '1 分ごとに集計します。予約の量も、1 分あたりで決まるためです。'), (11, '0', '呼び出しのない分は、値がありません。0 を補わないと、使用量を多く見積もります。'), (17, 'minimum', '予約の中に収まる量です。使用率が 60〜70% より低いなら、予約を小さくします。')], d='''し `percentile` の 50% 点は、半分の時間がその量以下という意味です。低い点ほど、使用率は高くなります。
し 入力のトークン数も、同じ方法で計算します。予約の量は、入力と出力を別々に指定します。
ほ 1 回で取得できるデータの数には上限があります。2 週間分は、期間を分けて取得します。
注 1 分ごとのデータは、15 日間だけ保存されます。長い期間を見るなら、S3 に書き出しておきます。'''),
 table=dict(title='|使用量の形|ごとに、Bedrock の料金を選ぶ', cols=['使い方', '料金', '向く使用量'], rows=[('オンデマンド（Standard）', '使ったトークンの分', '予測できない・ピークがある'), ('Reserved ティア', '確保した量（1 か月・3 か月）', '継続する・停止できない'), ('プロビジョンドスループット', 'モデルユニットの時間', 'カスタマイズしたモデル'), ('バッチ推論', 'オンデマンドの半額', '翌日まで待てる'), ('クロスリージョン推論', '使ったトークンの分', 'ピークを複数のリージョンで処理')], hi=0, d='''し プロビジョンドスループットは、契約なし・1 か月・6 か月から選びます。長い契約ほど、料金が下がります。
ほ バッチ推論は、結果をまとめて S3 に保存します。会話のように、その場で返す処理には使えません。
試 「使用量が不明」「サーバーを管理しない」→ オンデマンドです。
注 プロビジョンドスループットに対応するモデルは限られます。モデルカードで確認します。'''),
 quiz=[('新しい生成 AI の機能を公開する。使用量は予測できない。サーバーは管理したくない。最初のデプロイの方法はどれか。', [('Lambda から、Amazon Bedrock をオンデマンドで呼び出す', '使った分だけの料金で、使用量の予測が不要です。'), ('6 か月のプロビジョンドスループットを契約する', '使わなくても、料金がかかります。'), ('GPU のインスタンスを 10 台、常に動かす', 'コストも運用の負担も大きくなります。'), ('バッチ推論だけを使う', 'その場で応答できません。')], '使用量が分からない段階では、オンデマンドで始めます。'), ('1 分あたりの使用量は、平日の日中はいつも 40 万トークンで、月に数回だけ 200 万になる。遅れは許されない。コスト効率が最も高い方法はどれか。', [('40 万までを予約し、超える分はオンデマンドで処理する', 'いつも使う分だけを確保し、ピークには使った分だけ払います。'), ('200 万を、常に予約する', 'ほとんどの時間、8 割が使われません。'), ('全部を、バッチ推論にする', '遅れが許されません。'), ('40 万を超えたら拒否する', '月に数回、仕事が止まります。')], 'いつも使う量は予約し、ピークはオンデマンドで処理します。')]),

dict(skill='2.2.1 2.2.3',
 t='|Bedrock のサービスティア|を、許容できる遅延で選ぶ',
 wrong='すべての処理を同じティアで行う',
 right='許容できる遅延でティアを分ける',
 need='お客様を待たせずに、バックグラウンドの処理のコストも下げたい',
 cmp='''
 u=users:お客様 | l=lambda:チャット | s-=bedrock:Standard ティア & p+=bedrock:Priority ティア
 . | w=lambda:商品説明の作り直し | b+=bedrock:バッチ推論
 - u>l; l>s bad 9 秒待ち; w>s bad 4 万件
 + u>l; l>p 1.6 秒; w>b 半額''',
 prob='夕方に始めた商品説明 4 万件の作り直しが、お客様のチャットと同じ上限を使い、チャットが 9 秒待たされた',
 key='「お客様向けを優先、急がない処理は安く」→ サービスティア（Priority・Flex）とバッチ推論',
 kw=('数分の遅れは許容でき、1 件ずつ結果がほしい', 'Flex ティア', 'バッチ推論は、まとめた結果を S3 で受け取る'),
 d='''場 予約とオンデマンドの組み合わせで、発注のコストは 3 分の 1 になりました。12 月、商品部門が 4 万件の商品説明を作り直します。
場 開始した夕方 5 時は、問い合わせが最も多い時間でした。急がない 4 万件が上限を使い、チャットの待ち時間は 9 秒になりました。
し Priority ティアは、ほかのティアより先に処理されます。料金は Standard より高くなります。
し Flex ティアは、遅延を許容する代わりに、Standard より低い料金で処理されます。
ほ バッチ推論はオンデマンドの半額ですが、結果は 1 件ずつではなく、まとめて受け取ります。
試 「人が待つ」→ Priority か Standard、「数分待てる」→ Flex、「翌日でよい」→ バッチ推論です。''',
 fig=dict(title='|人が待つかどうか|で、サービスティアを選ぶ', g='''
 u=users:お客様 | l=lambda:AWS Lambda／チャット | p=bedrock:Amazon Bedrock／Priority ティア | c=cloudwatch:Amazon CloudWatch／用途ごとの待ち時間
 . | a=agentcore:AgentCore Runtime／発注のエージェント（数分待てる） | f=bedrock:Amazon Bedrock／Flex ティア | .
 . | s=s3:Amazon S3／商品説明 4 万件 | b=bedrock:Amazon Bedrock／バッチ推論 | o=s3:Amazon S3／翌朝の結果
 [region] *
 u>l; l>p 1; a>f 2; s>b 3; b>o; p>c 4; f>c 5''', steps=['人が待つチャットは、Priority ティアで優先して処理します。', '数分待てるバックグラウンドの処理は、Flex ティアでコストを下げます。', '翌朝まででよい 4 万件は、バッチ推論でまとめて処理します。', '用途ごとに、待ち時間とスロットリングの回数を監視します。', 'コストも用途ごとに集計します。高いティアの使いすぎが分かります。'], d='''し ティアは、リクエストごとに `serviceTier` で指定します。指定しなければ Standard です。
し Priority・Standard・Flex は、同じモデルのオンデマンドの上限を共有します。Reserved の上限は別です。
ほ バッチ推論のジョブには、オンデマンドとは別の上限があります。大量の処理を移すと、チャットに余裕ができます。
試 「同じモデルを、リアルタイムと大量の処理で使う」→ 処理の方法を分ける問題です。
注 ティアに対応するモデルは限られます。モデルカードで確認します。'''),
 code=dict(title='|用途ごとの表|で、ティアとタイムアウトを決める', sec='Python ・ Amazon Bedrock（Converse API）', cap='用途の名前から、サービスティアと待ち時間の上限を選ぶコード', lang='python', src='''PLAN = {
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
    return r''', marks=[(4, 'flex', '急がない処理は、料金の低いティアです。タイムアウトも長くします。'), (15, 'serviceTier', 'リクエストごとにティアを指定できます。'), (16, 'requestMetadata', '用途の名前をログに残します。用途ごとにコストを集計できます。')], d='''し `requestMetadata` は、モデル呼び出しのログに記録されます。ログの記録を有効にしてから使います。
し 実際に処理されたティアは、応答と CloudWatch の `ResolvedServiceTier` で確認できます。
ほ コストの配分には、アプリケーション推論プロファイルにタグを付ける方法もあります。
注 再試行の回数を増やしすぎると、混雑したときのリクエストがさらに増えます。'''),
 table=dict(title='|許容できる待ち時間|ごとに、処理の方法を選ぶ', cols=['待てる時間', '処理の方法', '例'], rows=[('数秒（人が待つ）', 'Priority ティア', 'お客様のチャット'), ('数十秒', 'Standard ティア', '社内の Q&A'), ('数分', 'Flex ティア', 'エージェントの評価・要約'), ('翌日まで', 'バッチ推論', '4 万件の商品説明'), ('停止できない', 'Reserved ティア', '毎朝の発注')], hi=2, d='''し Reserved ティアは、99.5% の稼働率を目標にしています。停止できない業務に使います。
ほ ストリーミングを使うと、最初の文字が出るまでの時間を短くできます。ティアと組み合わせられます。
試 「1 件ずつ結果を見て次を決める」なら、バッチ推論は合いません。Flex ティアです。
注 Priority は追加の料金がかかります。全部を Priority にすると、優先の効果がなくなります。'''),
 quiz=[('同じモデルを、お客様のチャットと、夜でもよい 10 万件の分類で使う。昼に分類を実行すると、チャットでスロットリングが発生する。コストも下げたい。どうするか。', [('分類はバッチ推論に移し、チャットは Priority などのティアで処理する', '急がない分をまとめて安く処理し、お客様の分を優先できます。'), ('両方の再試行を増やす', '混雑がさらにひどくなります。'), ('チャットを、バッチ推論にする', 'お客様が待てません。'), ('分類のプロンプトを長くする', '使用量が増えます。')], 'リアルタイムと大量の処理は、ティアとバッチ推論で分けます。'), ('エージェントの評価を、日中に少しずつ実行する。1 件ずつ結果を見て次を決めるので、バッチ推論は使えない。数分の遅れは許容できる。コストを下げるには、どうするか。', [('serviceTier に flex を指定して呼び出す', '1 件ずつ結果が返り、Standard より低い料金で処理できます。'), ('serviceTier に priority を指定する', 'コストが上がります。'), ('バッチ推論にまとめる', '結果を見て次を決められません。'), ('プロビジョンドスループットを契約する', '少ない使用量には割高です。')], '数分の遅れを許容できる処理は、Flex ティアで安くなります。')]),

dict(skill='2.2.1',
 t='|SageMaker AI|で、独自のモデルだけを動かす',
 wrong='すべてのモデルを自社の GPU で動かす',
 right='Bedrock にないモデルだけを動かす',
 need='独自に調整したモデルと公開モデルを、適した場所で動かしたい',
 cmp='''
 u=users:社員 | l=lambda:共通の入口 | e-=sagemaker:6 つのモデル & b+=bedrock:公開モデル 5 つ
 . | . | s+=sagemaker:独自のモデル 1 つ
 - u>l; l>e bad 空き 70%
 + u>l; l>b; l>s''',
 prob='6 つのモデルを自社の GPU で動かしたため、運用に 3 人が必要で、GPU は 70% の時間が空いていた',
 key='「独自の重み・特別なライブラリ・インスタンスの選択」→ Amazon SageMaker AI のエンドポイント',
 kw=('オープンなモデルを自社で調整し、サーバーレスで動かしたい', 'Bedrock の Custom Model Import（対応する形式を確認）', 'Bedrock と SageMaker AI を、同じ入口の後ろに置く'),
 d='''場 ティアを分けて、お客様の待ち時間は 1.6 秒になりました。一方、研究部門は 6 つのモデルを自社の GPU で動かしています。
場 3 人が毎週の更新と夜間の障害に対応していました。6 つのうち 5 つは、Bedrock でも使えるモデルでした。
し Bedrock にあるモデルは、そのまま API で使います。インスタンスの運用は不要です。
し 独自の構造のモデルや、特別なライブラリが必要なモデルだけを、SageMaker AI のエンドポイントで動かします。
ほ Custom Model Import は、対応するアーキテクチャの重みを取り込み、Bedrock の API から使う機能です。
試 「VPC の中で」「インスタンスの種類を選ぶ」「独自のコンテナ」→ SageMaker AI のエンドポイントです。''',
 fig=dict(title='|共通の Lambda 関数|から、3 つの実行場所を呼び分ける', g='''
 u=users:社員 | l=lambda:AWS Lambda／共通の入口 | b=bedrock:Amazon Bedrock／公開モデル 5 つ | .
 . | . | i=bedrock:Amazon Bedrock Custom Model Import／対応する形式の重み | s=s3:Amazon S3／モデルの重み
 . | . | e=sagemaker:Amazon SageMaker AI／独自のモデル | .
 [region] * -u; [vpc] e
 u>l 1; l>b 2; l>i 3; l>e 4; s>i; s>e 5''', steps=['利用する側は、用途の名前だけを指定します。モデルの実行場所は意識しません。', 'Bedrock にある 5 つのモデルは、そのまま使います。', '自社で調整した重みでも、対応する形式なら Custom Model Import で取り込めます。', '独自の構造のモデルだけを、VPC の中の SageMaker AI エンドポイントで動かします。', '重みは S3 に置き、エンドポイントの起動のときに読み込みます。'], d='''し 検討の順番は、Bedrock のモデル → Custom Model Import → SageMaker JumpStart → 独自のコンテナです。
し 共通の入口があると、モデルを別の場所に移しても、アプリの変更は不要です。
ほ SageMaker JumpStart は、公開モデルを、選んだインスタンスにデプロイする機能です。
試 「運用の負担が最も少ない」→ Bedrock。「ハイブリッドの構成」→ Bedrock と SageMaker AI の組み合わせです。
注 インターネットに出られない VPC から重みを読み込むには、S3 の VPC エンドポイントが必要です。'''),
 code=dict(title='|独自のモデル|を、VPC の中のエンドポイントで動かす', sec='Python ・ Amazon SageMaker AI', cap='自社の重みと LMI コンテナで、SageMaker AI のエンドポイントを作るコード', lang='python', src='''sm.create_model(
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
                   EndpointConfigName="tana-v4")''', marks=[(8, 'None', '圧縮せずに置きます。大型モデルは、展開に時間がかかるためです。'), (11, 'Isolation', 'コンテナから外部への通信を禁止します。重みの持ち出しを防ぎます。'), (18, '2', '2 台以上にすると、複数のアベイラビリティーゾーンに分散されます。')], d='''し モデル・エンドポイント設定・エンドポイントの 3 つに分かれています。設定だけを作り直して切り替えられます。
し `ContainerStartupHealthCheckTimeoutInSeconds` は、起動の確認を待つ秒数です。大型モデルでは長くします。
ほ SageMaker Python SDK を使うと、同じ内容を短く書けます。
注 GPU のインスタンスには、アカウントごとの上限があります。必要な台数を、前もって申請します。'''),
 table=dict(title='|自由度と運用の負担|で、モデルの実行場所を選ぶ', cols=['実行場所', '選べる範囲', '運用の負担'], rows=[('Amazon Bedrock', 'モデル・サービスティア', 'ほぼなし'), ('Bedrock Custom Model Import', '対応する形式の、自社の重み', '少ない'), ('SageMaker JumpStart', '公開モデルと GPU の種類', '中程度'), ('SageMaker AI（独自のコンテナ）', '重み・ライブラリ・GPU', '多い'), ('Amazon EC2・Amazon EKS', 'すべて', '非常に多い')], hi=0, d='''し 下に行くほど自由度は上がり、更新・監視・障害の対応も増えます。
ほ Custom Model Import の料金は、動いているモデルのコピーの数と時間で決まります。
試 「サーバーを管理したくない」とあれば、EC2 と EKS は外れます。
注 公開モデルには、商用利用に条件がある物もあります。ライセンスを確認してから使います。'''),
 quiz=[('研究チームが、独自の構造のモデルを動かしたい。GPU の種類も選び、VPC から外に出さない規則もある。サーバーの運用は減らしたい。どうするか。', [('独自のコンテナで、Amazon SageMaker AI のエンドポイントにデプロイする', '重み・ライブラリ・GPU を選べ、VPC とネットワークの隔離も使えます。'), ('Bedrock のオンデマンドで、似たモデルを使う', '独自の構造のモデルは動きません。'), ('Lambda に、重みを入れて動かす', 'GPU がなく、大きさの上限も超えます。'), ('API Gateway に、モデルを置く', 'API の入口で、モデルは動かせません。')], '独自のコンテナと GPU の選択が必要なら、SageMaker AI のエンドポイントです。'), ('公開の Llama 系のモデルを、自社で調整した。使用量は少なく不規則で、サーバーは管理したくない。対応するアーキテクチャとリージョンであることは確認した。どうするか。', [('Bedrock の Custom Model Import で取り込む', '自社の重みを取り込み、動いた分の料金で、Bedrock の API から使えます。'), ('GPU のインスタンスを、24 時間動かす', '少ない使用量には割高です。'), ('調整をやめ、毎回長い例を入れる', 'コストが増え、同じ品質になるとは限りません。'), ('Amazon Comprehend に登録する', '生成モデルを取り込むサービスではありません。')], '自社で調整したモデルをサーバーレスで動かすのは、Custom Model Import です。')]),

dict(skill='2.2.2',
 t='|LMI コンテナ|で、大型モデルをメモリ不足なく動かす',
 wrong='従来の ML と同じ設定で動かす',
 right='メモリと起動時間を計算して動かす',
 need='大型モデルを、メモリ不足や起動のタイムアウトなしで動かしたい',
 cmp='''
 s=s3:重み 140 GB | n+=doc:量子化した重み／35 GB | e=sagemaker:GPU 96 GB
 . | t+=tag:起動の待ち時間／1,200 秒 | .
 - s>e bad メモリ不足
 + s>n; n>e; t>e''',
 prob='140 GB のモデルを 96 GB の GPU で動かそうとし、起動の待ち時間も既定のままで、4 日間動かせなかった',
 key='「LLM のコンテナが、メモリ不足・起動のタイムアウトになる」→ 量子化・GPU の分割と、待ち時間の延長',
 kw=('大型モデルを、複数の GPU に分けて動かしたい', 'LMI コンテナのテンソル並列', '必要なメモリ＝重み ＋ KV キャッシュ（長さ × 同時実行数）'),
 d='''場 5 つのモデルを Bedrock に移し、運用は楽になりました。残る 1 つは、棚の写真から陳列を提案する、独自の大型モデルです。
場 担当は、以前の需要予測のモデルと同じ手順で動かしました。需要予測のモデルは 40 MB、今回は 140 GB です。
し GPU メモリには、重みのほかに、生成の途中の計算を保持する KV キャッシュが必要です。
し LMI コンテナは、量子化・テンソル並列・連続バッチ処理を、設定だけで使えます。
ほ インスタンスの CPU やメインメモリを増やしても、GPU メモリは増えません。
試 試験ガイドの例は、メモリ・GPU 使用率・トークンの処理に最適化したコンテナと、モデルの読み込みの方法です。''',
 fig=dict(title='|重みと KV キャッシュ|から、GPU を決める', g='''
 s=s3:Amazon S3／重み 140 GB | n=sagemaker:Amazon SageMaker AI／量子化と評価 | p=s3:Amazon S3／重み 35 GB | .
 . | c=cloudwatch:Amazon CloudWatch／起動のログ | e=sagemaker:SageMaker エンドポイント／GPU 96 GB | u=users:店舗の担当
 [region] *
 s>n 1; n>p 2; p>e 3; e>c 4; u>e 5''', steps=['140 GB の重みを、4 ビットに量子化します。正確さの差は、評価データで測ります。', '量子化した 35 GB の重みを、圧縮せずに S3 に保存します。', 'エンドポイントの起動で、重みを GPU に読み込みます。最大 20 分かかります。', '起動のログを確認し、待ち時間を 1,200 秒に延ばします。既定では、途中で停止されます。', '1 件の長さを 8,192 トークン、同時実行数を 16 に制限し、KV キャッシュを収めます。'], d='''し 700 億パラメータのモデルは、16 ビットなら約 140 GB、4 ビットなら約 35 GB です。
し KV キャッシュは、コンテキストの長さと同時実行数に比例します。長さを 4 倍にすると、4 倍必要です。
ほ 量子化で正確さが足りなければ、複数の GPU に重みを分けるテンソル並列を使います。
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

ENV = {"HF_MODEL_ID": "/opt/ml/model",
       "OPTION_QUANTIZE": "awq",
       "OPTION_MAX_MODEL_LEN": "8192",
       "OPTION_MAX_ROLLING_BATCH_SIZE": "16",
       "OPTION_TENSOR_PARALLEL_DEGREE": "max",
       "OPTION_MODEL_LOADING_TIMEOUT": "1200"}''', marks=[(3, 'bits', '16 ビットなら 140 GB、4 ビットなら 35 GB です。'), (5, 'users', '同時実行数と長さに比例します。長さを 4 倍にすると、4 倍必要です。'), (17, '8192', '使う長さに制限します。モデルの最大値のままでは、メモリが足りません。')], d='''し 最後の 1.15 は、実行に必要なメモリの余裕です。実際の使用量は、動かして確認します。
し `OPTION_TENSOR_PARALLEL_DEGREE` の `max` は、インスタンスのすべての GPU に重みを分けます。
ほ GPU メモリが余るなら、同時実行数を増やします。1 台あたりの処理量が増え、コストが下がります。
注 設定の名前は、コンテナのバージョンで変わります。使うバージョンの文書で確認します。'''),
 table=dict(title='|LLM が動かない原因|ごとに、直し方を選ぶ', cols=['症状', '原因', '直し方'], rows=[('起動でメモリ不足', '重みが GPU に収まらない', '量子化・複数の GPU に分割'), ('実行中にメモリ不足', 'KV キャッシュの不足', '長さと同時実行数を制限'), ('起動のタイムアウト', '重みの読み込みが長い', '待ち時間を延長・圧縮しない'), ('ディスクの容量不足', 'ボリュームが小さい', 'VolumeSizeInGB を増やす'), ('動くが、処理量が少ない', '1 件ずつ処理している', '連続バッチ処理')], hi=2, d='''し 原因は、CloudWatch Logs にあるコンテナのログで調べます。どの段階で停止したかを確認します。
ほ GPU メモリの使用率は、CloudWatch のメトリクスにも記録されます。KV キャッシュの余裕を確認できます。
試 「ヘルスチェックに失敗」で、ログが読み込みの途中 → 起動の待ち時間の延長です。
注 起動に時間がかかるモデルは、急なスケールアウトに間に合いません。台数に余裕を持たせます。'''),
 quiz=[('SageMaker AI に 60 GB の LLM をデプロイすると、エンドポイントの作成が「ヘルスチェックに失敗」で止まる。ログでは、モデルの読み込みの途中だった。どうするか。', [('ContainerStartupHealthCheckTimeoutInSeconds を延ばし、必要なら読み込みの時間とボリュームも増やす', '読み込みが終わる前に、ヘルスチェックの時間を過ぎています。'), ('インスタンスの数を増やす', 'どのインスタンスも、同じ段階で止まります。'), ('温度を下げる', '起動とは関係ありません。'), ('エンドポイントの名前を変える', '読み込みの時間は変わりません。')], '大型モデルは、起動のヘルスチェックの待ち時間を延ばします。'), ('LLM のエンドポイントは、1 人では動くが、20 人が長い文書を送るとメモリ不足になる。重みは GPU の半分に収まっている。原因と直し方はどれか。', [('長さと同時実行数に比例する KV キャッシュが足りない。どちらかを制限するか、GPU を増やす', '生成の途中の計算を保持する領域が、同時実行数の分だけ必要です。'), ('重みが壊れている。モデルを置き直す', '1 人では動いています。'), ('Lambda のメモリが足りない', 'GPU メモリの問題です。'), ('S3 の容量が足りない', '実行中のメモリとは関係ありません。')], '実行中のメモリ不足は、KV キャッシュを疑います。')]),

dict(skill='2.2.2 2.2.1',
 t='|SageMaker AI の自動スケーリング|を、同時実行数で行う',
 wrong='CPU 使用率で台数を増やす',
 right='同時実行数で台数を増やす',
 need='同時に使う人が増えても、待たせずに GPU を使い切りたい',
 cmp='''
 u=users:90 店の担当 | e=sagemaker:エンドポイント | m=cloudwatch:メトリクス
 . | c-=autoscaling:CPU 使用率 70% & a+=autoscaling:同時実行数 12 | .
 - u>e bad 4 分待ち; e>m; m>c 12%; c>e bad
 + u>e 3 秒; e>m; m>a; a>e''',
 prob='1 件ずつ処理し、CPU 使用率で台数を決めていたため、CPU は 12% のままで、90 人が最長 4 分待った',
 key='「LLM のエンドポイントを、混雑に合わせて増やす」→ 1 台あたりの同時実行数でターゲット追跡',
 kw=('同じ GPU で、より多くのリクエストを処理したい', '連続バッチ処理（LMI コンテナの標準機能）', '監視するのは、最初のトークンまでの時間と、1 秒あたりのトークン数'),
 d='''場 大型モデルは、1 台の GPU で動きました。陳列を見直す火曜の朝、90 店の担当が同時に写真を送り、応答が止まりました。
場 自動スケーリングの条件は CPU 使用率 70% でした。CPU は 12% のままで、GPU は 1 件ずつしか処理していませんでした。
し 連続バッチ処理は、複数のリクエストを同じ GPU で同時に進め、終わった分から次を入れます。
し ターゲット追跡は、1 台あたりの同時実行数が目標に近づくように、台数を変えます。
ほ GPU 使用率も参考になりますが、待っているリクエストの数は分かりません。
試 「CPU 使用率は低いのに遅い」「LLM のスケーリング」→ 同時実行数のメトリクスです。''',
 fig=dict(title='|同時実行数 12|を目標に、インスタンスを追加する', g='''
 u=users:90 店の担当 | l=lambda:AWS Lambda | g=sagemaker:SageMaker エンドポイント／インスタンス 1・2（各 16 件） | h=sagemaker:SageMaker エンドポイント／インスタンス 3〜8（自動追加）
 . | . | c=cloudwatch:Amazon CloudWatch／同時実行数 | a=autoscaling:Application Auto Scaling／目標は 12
 . | . | . | t=tag:スケジュール／火曜 7 時 30 分に 6 台
 [region] * -u; [box SageMaker AI エンドポイント] g h
 u>l; l>g 1; g>c 2; c>a 3; a>h 4; t>a 5''', steps=['連続バッチ処理で、1 台が 16 件を同時に処理します。終わった分から、次を入れます。', '1 台あたりの同時実行数を、10 秒ごとに記録します。', '目標の 12 を超えた状態が続くと、台数を増やします。', '新しいインスタンスは、数分後に使えます。目標は、上限の 16 より低くします。', '混雑が分かっている火曜の朝は、スケジュールで先に増やします。'], d='''し 同時実行数は、処理中と待機中のリクエストの合計です。待ち行列が伸びると、すぐに増えます。
し 高解像度のメトリクスは 10 秒ごとです。1 分ごとのメトリクスより、早く反応します。
ほ サーバーレス推論は GPU に対応していません。LLM には、リアルタイムか非同期のエンドポイントを使います。
試 1 分あたりの呼び出し数は、処理時間がそろったモデル向けです。LLM は、1 件ごとの処理時間が大きく違います。
注 スケールインのクールダウンは長めにします。減らした直後に混雑すると、また起動を待つためです。'''),
 code=dict(title='|同時実行数のターゲット追跡|を設定する', sec='Python ・ Application Auto Scaling', cap='1 台あたりの同時実行数 12 を目標に、2〜8 台で増減させるコード', lang='python', src='''RES = "endpoint/tana/variant/main"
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
    ScalableTargetAction={"MinCapacity": 6})''', marks=[(11, '12.0', '1 台の上限は 16 件です。12 件で増やし始めると、追加が間に合います。'), (14, 'Concurrent', '処理中と待機中のリクエストの数です。10 秒ごとに評価します。'), (20, '30 7', '火曜 8 時の作業の前に、先に増やします。')], d='''し `MinCapacity` は 2 です。1 台が故障しても、もう 1 台で応答できます。
し `ScaleOutCooldown` は、台数を増やした後に、次の判断を待つ秒数です。起動の時間に合わせます。
ほ 推論コンポーネントを使うと、1 台に複数のモデルを置き、モデルごとにコピーの数を変えられます。
注 スケジュールの時刻は `Timezone` で指定します。省略すると、UTC として評価されます。'''),
 table=dict(title='LLM の混雑を判断する、|メトリクスの選び方|', cols=['メトリクス', '分かること', '使い方'], rows=[('同時実行数', '処理能力が足りるか', '自動スケーリングの目標'), ('最初のトークンまでの時間', '待ち時間の長さ', '利用者の体感の監視'), ('1 秒あたりのトークン数', 'GPU の処理量', '台数の見積もり'), ('GPU メモリ使用率', '同時実行数を増やせるか', '設定の調整'), ('CPU 使用率', 'LLM の混雑は分からない', '使わない')], hi=0, d='''し 利用者の体感は、最初のトークンまでの時間と、その後の生成の速さに分けて測ります。
ほ 目標の値は、負荷テストで決めます。遅くならない同時実行数を測り、その 70〜80% にします。
試 「自動スケーリングが動かない」とあれば、最初にメトリクスの選び方を確認します。
注 平均だけを見ると、一部の長い待ち時間を見落とします。95 パーセンタイルも確認します。'''),
 quiz=[('SageMaker AI にデプロイした LLM が、混雑すると遅い。自動スケーリングは CPU 使用率 70% で設定され、CPU は 15% のままである。どう直すか。', [('1 台あたりの同時実行数のメトリクスで、ターゲット追跡にする', 'LLM の混雑は GPU の待ちに現れるので、同時実行数で判断します。'), ('CPU の目標を 10% に下げる', '混雑と関係なく、いつも増えたままになります。'), ('手作業で、毎日台数を変える', '急な混雑に間に合いません。'), ('最大の台数を 1 にする', 'さらに待たせます。')], 'LLM のエンドポイントは、同時実行数で自動スケーリングします。'), ('GPU 使用率は低いのに、LLM の待ち行列が長い。1 人の応答が終わるまで、次の人の処理が始まらない。どうするか。', [('連続バッチ処理に対応したコンテナ（LMI など）を使い、複数のリクエストを同時に処理する', '終わった分から入れ替えるので、GPU を空けずに使えます。'), ('GPU を、もっと大きくする', '1 件ずつの処理は変わりません。'), ('応答の最大の長さを 2 倍にする', '待ち行列がさらに長くなります。'), ('同時実行数の上限を 1 にする', '今と同じです。')], 'GPU を効率よく使うには、連続バッチ処理を使います。')]),

dict(skill='2.2.3',
 t='|Bedrock Model Distillation|で、小型モデルに移す',
 wrong='大型モデルを使い続ける',
 right='蒸留した小型モデルに移す',
 need='決まった処理を、同じ品質のまま、より安く、速くしたい',
 cmp='''
 s=s3:伝票 1 日 9 万件 | b-=bedrock:大型モデル & m+=bedrock:小型モデル（生徒） | d=dynamodb:読み取り結果
 . | t+=bedrock:大型モデル（教師） | .
 - s>b; b>d bad 月 380 万円
 + s>m; t>m; m>d 月 46 万円''',
 prob='伝票の読み取りという決まった処理に、大型モデルと長いプロンプトを使い続け、月 380 万円かかっていた',
 key='「大型モデルの品質を、小さく安いモデルで」→ Amazon Bedrock Model Distillation（蒸留）',
 kw=('簡単な処理は小型モデル、難しい処理だけ大型モデルにしたい', 'モデルカスケード', '蒸留の前に、小型モデルとプロンプトの改善で足りるかを試す'),
 d='''場 自動スケーリングが動くようになりました。コストの表で次に大きいのは、伝票の読み取りです。
場 大型モデルの正解率は 96% ですが、処理の内容は 1 年間同じです。日付・店・金額・品名を、毎日 9 万件、長いプロンプトで読み取っていました。
し 蒸留は、教師の大型モデルが付けた回答で、生徒の小型モデルを学習させます。人が正解を書く作業が減ります。
し モデルカスケードは、最初に小型モデルで処理し、検証に合格しなかった分だけを大型モデルに渡します。
ほ ファインチューニングは、正解付きのデータを自分で用意します。教師のモデルでも正確さが足りないときの方法です。
試 試験ガイドの例は、適切なモデルの選択、特定の処理への小型モデル、モデルカスケードです。''',
 fig=dict(title='|小型モデル|で処理し、不合格の分だけを大型モデルで処理する', g='''
 p=s3:Amazon S3／実際の伝票 8,000 件 | t=bedrock:大型モデル（教師）が回答を作成 | j=bedrock:Amazon Bedrock Model Distillation／小型モデルの学習 | .
 s=s3:Amazon S3／毎日の伝票 9 万件 | m=bedrock:小型モデル（生徒）で 1 件 0.6 秒 | c=lambda:AWS Lambda／合計の検算 | d=dynamodb:Amazon DynamoDB／読み取り結果
 . | . | b=bedrock:大型モデル（不合格の 6%） | .
 [region] *
 p>t; t>j 1; j>m 2; s>m 3; m>c; c>d 4; c>b 5 bad; b>d''', steps=['実際の伝票 8,000 件に、教師のモデルが回答を付け、生徒のモデルを学習させます。', '学習に使っていない 500 件で評価し、合格したモデルを本番で使います。', '毎日の伝票は、小型モデルで処理します。1 件 0.6 秒です。', '明細の合計と請求額が一致した 94% は、そのまま登録します。', '一致しない 6% だけを、大型モデルで処理し直します。'], d='''し 教師と生徒には、使えるモデルの組み合わせとリージョンが決まっています。対応表で確認します。
し 検算に使えるのは、合計や日付のように、コードで正しさを確認できる項目です。
ほ モデルが書く確信度は、正しさと一致しないことがあります。切り替えの条件には使いません。
試 「正解のデータが少ない」「大型モデルの品質は十分」「コストを下げたい」→ 蒸留です。
注 伝票の形式が変わると、正解率が下がります。不合格の割合を監視し、増えたら学習し直します。'''),
 code=dict(title='|蒸留のジョブ|を作り、カスケードで呼び出す', sec='Python ・ Amazon Bedrock のモデルのカスタマイズ', cap='教師と生徒のモデルを指定し、検算の結果で大型モデルに切り替えるコード', lang='python', src='''br.create_model_customization_job(
    jobName="slip-2026-12",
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

def read_slip(img):                      # 毎日の処理
    for model, name in ((SMALL, "小型"), (LARGE, "大型")):
        x = extract(img, model)
        if x and sum(r["yen"] for r in x["rows"]) == x["total"]:
            return x, name
    return to_human(img), "人"''', marks=[(6, 'DISTILLATION', '教師が作った回答で、生徒を学習させる指定です。'), (8, 'prompts', '本番の入力と、同じ形式のデータを用意します。'), (18, 'total', 'モデルの確信度ではなく、検算の結果で切り替えます。')], d='''し 学習のデータは、実際のプロンプトを集めるだけで始められます。モデル呼び出しのログからも作れます。
し `maxResponseLengthForInference` は、教師の回答の長さの上限です。必要な長さに制限します。
ほ 大型モデルでも検算が合わない伝票は、人に渡します。印刷がかすれた伝票などです。
注 教師の誤りも、生徒に引き継がれます。学習の前に、教師の回答を抜き取りで確認します。'''),
 table=dict(title='推論のコストを下げる方法を、|試す順番|で選ぶ', cols=['順番', '方法', '向く場面'], rows=[('1', '小型モデル＋プロンプトの改善', '最初に試す'), ('2', 'モデルカスケード', 'コードで合否を判定できる'), ('3', '蒸留', '同じ処理が大量に続く'), ('4', 'ファインチューニング', '教師のモデルでも足りない'), ('5', '量子化して自社で運用', '使用量が非常に多い')], hi=2, d='''し 上から順に試します。下に行くほど、準備の時間と運用の負担が増えます。
ほ プロンプトキャッシュとバッチ推論は、モデルを変えずにコストを下げる方法です。先に検討します。
試 「日常的な簡単な質問」と「複雑な質問」が混ざる → モデルカスケードです。
注 1 件あたりの料金だけでなく、誤りを直す人の時間も含めて比べます。'''),
 quiz=[('問い合わせの要約に、大型モデルを使っている。品質はよいが、件数が多くコストが高い。正解のデータは少ない。品質を保ってコストを下げるには、どうするか。', [('Bedrock Model Distillation で、大型モデルを教師にして、小型モデルを学習させる', '教師の回答で学習するので、正解のデータが少なくても始められます。'), ('小型モデルを、最初から学習させる', '大量のデータとコストが必要です。'), ('大型モデルを、2 回ずつ呼び出す', 'コストが 2 倍になります。'), ('要約の文字数を、10 分の 1 にする', '品質を保てません。')], '正解のデータが少なく、大型モデルの品質が十分なら、蒸留です。'), ('請求書の読み取りを、小型モデルから順に試す構成にしたい。どの条件で、大型モデルに渡すのがよいか。', [('明細の合計と請求額が合わない、必須の項目が空、などのコードの検証に不合格だったとき', '確実な基準なので、誤りを見逃しにくくなります。'), ('モデルが「確信がある」と書かなかったとき', '確信度の文は、正しさと一致しないことがあります。'), ('いつも、両方のモデルに渡す', 'コストが下がりません。'), ('曜日で決める', '処理の難しさと関係ありません。')], 'カスケードの切り替えは、コードで検証できる条件で決めます。')]),

dict(skill='2.2.3 2.2.2',
 t='|推論コンポーネント|で、使わない時間を 0 台にする',
 wrong='使わない時間も 2 台動かす',
 right='0 台に減らし、使う前に起動する',
 need='週に数時間しか使わないモデルの料金を、使う時間の分だけにしたい',
 cmp='''
 u=users:店舗の担当 | q+=sqs:起動までのキュー | e=sagemaker:エンドポイント
 . | . | s+=autoscaling:火曜の朝に起動
 - u>e bad 96% は未使用
 + u>q; q>e; s>e''',
 prob='週に 6 時間しか使わないモデルを 24 時間 2 台で動かし、コストの 96% が使わない時間にかかっていた',
 key='「使わない時間は 0 台に」→ SageMaker AI の推論コンポーネントのスケールイン、または非同期推論',
 kw=('入力が大きく処理に数分かかり、結果は後でよい', 'SageMaker AI の非同期推論', '0 台からの起動は数分かかる。人が待つ用途には使わない'),
 d='''場 伝票の処理のコストは、8 分の 1 になりました。最後は、陳列を提案するモデルです。使うのは火曜の朝と月末の 2 日だけです。
場 担当が手作業で停止していましたが、ある火曜に起動を忘れ、90 店の担当が 20 分待ちました。
し 推論コンポーネントは、モデルごとにコピーの数を設定する単位です。最小を 0 にすると、インスタンスも 0 台になります。
し 0 台のときに届いたリクエストはエラーになります。SQS のキューに入れ、起動した後に処理します。
ほ 非同期推論も 0 台まで減らせます。入力は 1 GB、処理時間は 1 時間までです。
試 「断続的な使用」「GPU」「コストを最小に」→ 0 台へのスケールインです。''',
 fig=dict(title='|スケジュールとアラーム|で、0 台から起動する', g='''
 u=users:店舗の担当 | q=sqs:Amazon SQS／起動までのキュー | l=lambda:AWS Lambda／キューの処理 | e=sagemaker:SageMaker 推論コンポーネント／1 つのエンドポイントに配置 | c=cloudwatch:Amazon CloudWatch／0 台への呼び出し
 . | . | . | a=autoscaling:Application Auto Scaling／0〜6 で増減 | .
 [region] *
 a>e 1; u>q 2; q>l; l>e 3; e>c 4; c>a 5''', steps=['火曜の 7 時 30 分に、スケジュールで起動します。使えるまで数分かかります。', 'リクエストは、SQS のキューに入れます。起動の途中でもエラーになりません。', '起動が終わったら、キューの順に処理します。', '予定外のリクエストが 0 台のときに届くと、CloudWatch に記録されます。', 'アラームがステップスケーリングを実行し、1 つ起動します。'], d='''し エンドポイント設定の `ManagedInstanceScaling` で、`MinInstanceCount` を 0 にします。
し `NoCapacityInvocationFailures` は、0 台のときに届いたリクエストの数です。起動のアラームに使います。
ほ 対応する形式のモデルなら、Bedrock の Custom Model Import でも、使わない時間の料金をなくせます。
試 「0 台から増えない」→ ステップスケーリングと、`NoCapacityInvocationFailures` のアラームが必要です。
注 使いたい時刻に、GPU の空きがないことがあります。重要な日は、早めに起動します。'''),
 code=dict(title='|0 台のときのリクエスト|を検知し、起動する', sec='Python ・ 推論コンポーネントと CloudWatch', cap='最小を 0 にし、リクエストが届いたら 1 つ起動する設定のコード', lang='python', src='''RES = "inference-component/tana-v4"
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
    AlarmActions=[wake["PolicyARN"]])''', marks=[(5, 'MinCapacity=0', 'コピーの数を 0 まで減らせます。推論コンポーネントで使える設定です。'), (16, 'NoCapacity', '0 台のときに届いたリクエストの数です。'), (21, 'PolicyARN', 'アラームが、ステップスケーリングのポリシーを実行します。')], d='''し 1 つ以上のときの増減は、ターゲット追跡のポリシーを別に作ります。このコードは、0 から 1 にする部分です。
し `ChangeInCapacity` は、今の数に加える数を指定します。ここでは 1 つ増やします。
ほ アラームの期間を短くすると早く起動しますが、1 件の誤ったリクエストでも料金が発生します。
注 エンドポイントの側の最小も 0 にします。1 のままだと、インスタンスの料金がかかり続けます。'''),
 table=dict(title='|使用頻度の低いモデル|の、デプロイの方法を選ぶ', cols=['方法', '待ち時間', '向く場面'], rows=[('Custom Model Import', '使わない期間の後は、最初だけ長い', '対応する形式・不規則な使用'), ('推論コンポーネント（0 台）', '起動に数分', '使う曜日や時間が決まっている'), ('非同期推論', '数分〜（キューで待つ）', '大きな入力・結果は後でよい'), ('バッチ変換', '数十分', '決まったデータをまとめて処理'), ('常に 1 台以上', 'なし', '人が待つ')], hi=1, d='''し 使用時間が短いほど、0 台にする効果が大きくなります。先に、1 週間の使用時間を記録します。
ほ 非同期推論は、完了を SNS で通知できます。結果は S3 に保存されます。
試 「400 MB の動画」「処理に 8 分」「後で受け取る」→ 非同期推論です。
注 0 台にしても、S3 に置いた重みの料金は残ります。不要なモデルは削除します。'''),
 quiz=[('社内のツールが、SageMaker AI の GPU のモデルを平日の日中だけ使う。夜と週末の料金をなくしたい。朝の最初の数分は、キューで待てる。どうするか。', [('推論コンポーネントで最小を 0 にし、朝のスケジュールと、リクエストのアラームで起動する', '使わない時間はインスタンスが 0 台になり、必要になる前に起動できます。'), ('常に 1 台を残す', '夜と週末の料金が残ります。'), ('CPU 使用率で増減する', '0 台のときは、メトリクスが記録されません。'), ('エンドポイントを、もう 1 つ作る', 'コストが 2 倍になります。')], '使わない時間を 0 台にできるのは、推論コンポーネントのエンドポイントです。'), ('1 件の入力が 400 MB の動画で、処理に 8 分かかる。1 日に数十件で、結果は後で受け取れればよい。使わない間のコストは抑えたい。どうするか。', [('SageMaker AI の非同期推論を使い、0 台まで減らす設定にする', '大きな入力を S3 で受け取り、キューに入れて処理し、使わない間は減らせます。'), ('リアルタイム推論を使う', '入力の大きさと時間の上限を超えます。'), ('サーバーレス推論を使う', '大きな入力と GPU には対応していません。'), ('Lambda で、同期で待つ', '長い処理と大きな入力に合いません。')], '大きな入力と長い処理で、結果を後で受け取るなら、非同期推論です。')])]
SERVICES = [('bedrock', 'Amazon Bedrock', 'オンデマンド・予約・サービスティア・バッチ推論'),
 ('lambda', 'AWS Lambda', 'モデルを呼び出す共通の入口'),
 ('sagemaker', 'Amazon SageMaker AI', '独自のモデルを、選んだ GPU で動かす'),
 ('ci-tool', 'LMI コンテナ', '大型モデルの量子化・分割・連続バッチ処理'),
 ('bedrock', 'Bedrock Model Distillation', '大型モデルの回答で、小型モデルを学習させる'),
 ('autoscaling', 'Application Auto Scaling', '同時実行数とスケジュールで、台数を変える'),
 ('sqs', 'Amazon SQS', '起動を待つリクエストのキュー'),
 ('cloudwatch', 'Amazon CloudWatch', 'トークン数・同時実行数・待ち時間の監視')]
SOURCES = ['https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html|Bedrock：サービスティア',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html|Bedrock：プロビジョンドスループット',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/capacity-limits-cost-optimization.html|Bedrock：容量と性能',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html|Bedrock：バッチ推論',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html|Bedrock：Custom Model Import',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/large-model-inference-hosting.html|SageMaker AI：大きなモデルの設定',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/endpoint-auto-scaling.html|SageMaker AI：自動スケーリング',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/endpoint-auto-scaling-zero-instances.html|SageMaker AI：0 台へのスケール',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/async-inference.html|SageMaker AI：非同期推論',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation-supported.html|Bedrock：蒸留の対応モデル']
