# -*- coding: utf-8 -*-
"""DOP-C02 分野3 その2（タスク 3.2：ビジネスの要件を満たす拡張性）の原稿。"""
META = dict(gl_per=10,
 id='dop-3b',
 task='3.2',
 title='拡張性',
 part_title='分野3 その2',
 task_ja='ビジネスの要件を満たす、拡張できるソリューションを実装する',
 hero=('10 倍の注文を、', 'いつもの速さで'),
 hero_sub='Amazon EC2 Auto Scaling・Amazon ECS・Amazon EKS・AWS Lambda・Amazon SQS・Amazon ElastiCache・Amazon CloudFront',
 intro='AZ の障害でも、注文は続くようになりました。次は、通常の 10 倍の負荷になる年末のセールです。負荷に応じたスケーリングを、7 つのケースで学びます。',
 how_title='負荷への対応は、|測定 → スケーリング → 負荷の削減|の順に設計する',
 how=[('1. 測定', 'blue', 'cloudwatch:Amazon CloudWatch|1 タスクの件数 -> ecs:Amazon ECS|タスク数の増減', ['増やすと下がるメトリクスを選びます。', '起動と初期化の時間を測ります。', '呼び出し先の上限を確認します。']), ('2. スケーリング', 'purple', 'asg:Auto Scaling グループ|事前の増加 -> lambda:AWS Lambda|同時実行の予約', ['日時の決まった負荷には、事前に増やします。', 'EKS では、Pod とノードの両方を増やします。', 'Lambda は、関数ごとに上限を決めます。']), ('3. 負荷の削減', 'green', 'cloudfront:Amazon CloudFront|キャッシュ -> sqs:Amazon SQS|後で処理', ['同じ内容は、キャッシュから返します。', '待てる処理は、キューに入れます。', '海外には、近いリージョンから応答します。'])],
 goal='通常の 10 倍の負荷でも、0.4 秒で応答できる構成',
 back='7 つの間違いを直した構成',
 closing=('混雑の前に台数を増やし、', '読み取りはキャッシュする'),
 rules=[('1 台あたりのメトリクスで増減する', '合計の値は、台数を増やしても下がらない'), ('呼び出し先の上限を超えない', '同時実行数を制限し、残りはキューで待たせる'), ('台数を増やす前に、読み取りを減らす', 'キャッシュで、DB に届く処理を減らす')],
 next='次は「分野3 その3・自動の復旧」（タスク 3.3）',
 terms={'マネージドインスタンス': 'ECS や Lambda で、AWS が起動・更新・終了を管理する EC2 インスタンス', 'バックログ': 'まだ処理していない仕事の量。ここでは、キューの件数を実行中のタスク数で割った値で測る', 'ターゲット追跡': 'メトリクスを目標値に保つように、台数やタスク数を自動で増減する方法', '予測スケーリング': '過去のメトリクスから負荷を予測し、増える前に台数を増やす方法', 'スケジュールされたスケーリング': '決めた日時に、最小・最大・希望の台数を変更する方法', 'ステップスケーリング': 'しきい値を超えた量に応じて、増減する数を段階ごとに決める方法', 'ワーカー': 'キューからメッセージを取り出して処理するアプリ。ここでは ECS のタスク', '初期化': '起動した後、ソフトウェアの準備やデータの読み込みを終えて、処理を始められる状態にすること', 'キャッシュアサイド': 'アプリが先にキャッシュを確認し、値がない場合だけデータベースから読み取って保存する方法', 'ヒット率': '読み取りのうち、キャッシュから返せた割合', 'ロック': '複数の処理が同時に同じ作業をしないように、1 つの処理だけに実行を許可する仕組み', '疎結合': '一方が遅れても停止しても、もう一方が処理を続けられるつなぎ方', 'ファンアウト': '1 つのイベントを、複数の処理に同時に配信すること', 'べき等': '同じ処理を 2 回実行しても、結果が 1 回のときと同じになる性質', '受付の記録': '注文を受け付けたことを示す、DynamoDB の項目。注文の本体は Aurora に登録する', '同時実行数': '同じ時点で処理を実行している、Lambda の実行環境の数', '予約された同時実行': 'Lambda 関数ごとに、同時実行数の上限を決めて確保する設定', 'プロビジョニングされた同時実行': '指定した数の実行環境を事前に初期化し、最初の応答を速くする Lambda の設定', 'スロットリング': '上限を超えたリクエストや呼び出しを、一時的に拒否すること', 'Pending': 'Pod を配置できるノードがなく、起動を待っている状態', 'requests': 'Pod が必要とする CPU とメモリの量を指定する、マニフェストの項目', 'PodDisruptionBudget': 'ノードの入れ替えなどの計画的な停止で、同時に停止する Pod の数を制限する Kubernetes の設定', 'Metrics Server': 'Pod とノードの CPU とメモリの使用量を集め、HPA に渡す Kubernetes のコンポーネント', 'HPA': 'Horizontal Pod Autoscaler。CPU 使用率などに合わせて、Pod の数を増減する Kubernetes の機能', 'レイテンシーに基づくルーティング': 'お客様から見て、応答までの時間が最も短いリージョンを返す Route 53 の方法', 'レイテンシーレコード': 'レイテンシーに基づくルーティングで、リージョンごとに作成する DNS のレコード', 'オリジン': 'CloudFront が、キャッシュにない内容を取得する先のサーバー', 'グローバルテーブル': '複数のリージョンに複製し、どのリージョンでも読み書きできる DynamoDB のテーブル'},
 d_how='''章 タスク 3.2 で問われるのは、メトリクスの選択、Auto Scaling とキャッシュ、疎結合、サーバーレス、コンテナ、マルチリージョンです。
章 共通する考え方は「処理の量に比例する値で増やす」「呼び出し先の上限を超えない」「増やす前に、処理の量を減らす」の 3 つです。
読 左の列で、増やす基準と上限を決めます。中央の列は台数を増やす方法、右の列は、サーバーやデータベースに届く処理を減らす方法です。''',
 d_task='''章 スケーリングの問題の原因を、メトリクス・起動時間・呼び出し先の上限から特定します。
章 EC2・ECS・EKS・Lambda のスケーリングの設定を使い分けます。
章 キャッシュ・キュー・リージョンの追加で、1 か所に集中する負荷を分散します。
読 ケース 1 がメトリクス、ケース 2 が EC2、ケース 3 がキャッシュ、ケース 4 が疎結合、ケース 5 が Lambda、ケース 6 が EKS と ECS、ケース 7 がマルチリージョンです。''',
 goal_g='''
 u=users:お客様 | . | c=cloudfront:Amazon CloudFront／画面のキャッシュ#3 | r=r53:Amazon Route 53／レイテンシー#7 | x=ecs:Amazon ECS／海外の通販#7
 . | k=eks:Amazon EKS／さざなみの検索#6 | e=asg:Auto Scaling グループ／通販の Web#2 | h=elasticache:Amazon ElastiCache／商品の情報#3 | a=aurora:Amazon Aurora／注文の DB
 . | l=lambda:AWS Lambda／決済とクーポン#5 | o=ecs:Amazon ECS／注文の API#6 | d=dynamodb:Amazon DynamoDB／受付の記録#4 | .
 . | w=ecs:Amazon ECS／伝票のワーカー#1 | q=sqs:Amazon SQS／処理ごとのキュー#1,4 | s=sns:Amazon SNS／注文のイベント#4 | f=lambda:AWS Lambda／イベントの発行#4
 [region] k e h a l o d w q s f [region 海外の 2 リージョン] x
 u>c; c>r dash; c>x; u>k; c>e; e>h; e>a; e>o; o>l; o>d; d>f; f>s; s>q; q>w''',
 d_goal='''章 通常は毎秒 900 件、セールは毎秒 9,000 件のリクエストに、同じ構成で応答します。増える量に合わせて、台数・同時実行数・キューの長さが変わります。
読 上の段が CloudFront と、フランクフルト・バージニア北部のリージョンです。2 段目は商品を表示する Web とキャッシュ、3 段目は注文の受付です。
読 下の段は、右から左に進みます。受付の記録から Lambda 関数がイベントを発行し、SNS・SQS を通って、伝票などの処理に届きます。
読 左の列の EKS は、さざなみ雑貨の画像の検索です。通販の注文とは別のクラスターで、Pod とノードを増減します。''',
 no=('予測', 'スケジュール', '環境', 'バージョン', 'ローリング', 'コピー', '項目'))
CASES = [
dict(skill='3.2.K1 3.2.1',
 t='|ターゲット追跡|で、キューの件数に応じてタスクを増減する',
 wrong='CPU 使用率だけでタスクを増減する',
 right='1 タスクあたりの件数で増減する',
 need='キューの処理が遅れる前にタスクを増やし、処理が終わったら減らしたい',
 cmp='''
 q=sqs:Amazon SQS／伝票のキュー | w=ecs:Amazon ECS／伝票のワーカー | x=server:伝票会社の API
 m-=cloudwatch:Amazon CloudWatch／CPU 使用率 22% & n+=cloudwatch:Amazon CloudWatch／1 タスクの件数 | a=autoscaling:Application Auto Scaling／タスク数の計算 | .
 [vendor 伝票会社] x
 - q>w bad 18 万件; w>x; m>a; a>w bad 4 のまま
 + q>w; w>x; q>n; n>a; a>w 最大 80''',
 prob='伝票のワーカーは外部の API の応答を待つだけで、CPU 使用率は 22% だった。キューに 18 万件がたまっても、4 タスクのままだった',
 key='「キューの処理が遅れる」「CPU 使用率は低い」→ 1 タスクあたりのバックログ（件数 ÷ タスク数）で、ターゲット追跡',
 kw=('ALB の後ろの Web。応答待ちが長く、CPU 使用率は低い', 'ALBRequestCountPerTarget で追跡', 'RequestCount の合計は、台数を増やしても下がらない'),
 d='''場 前のデッキで、1 つの AZ が止まっても注文は続くようになりました。12 月に数回ある年末のセールでは、注文が 1 分 160 件から 1,600 件に増えます。
場 1 回目のセールで、注文は受け付けましたが、伝票のキューに 18 万件が残りました。ワーカーは 4 タスクのままで、1 分に 400 件しか処理できません。
し SQS の `ApproximateNumberOfMessagesVisible` を、実行中のタスク数で割った値がバックログです。
し 1 件の処理は 0.6 秒なので、目標を 100 件にすると、たまった分を 60 秒で処理できます。
ほ Lambda で処理する場合、この設定は不要です。Lambda が、キューの件数に応じて同時実行数を増やします。
試 「メモリ使用率で増減したら、減らなくなった」→ 処理が終わってもメモリを解放しないアプリです。処理の量に比例するメトリクスに変更します。''',
 fig=dict(title='|1 タスクあたりの件数|から、必要なタスク数を計算する', g='''
 . | d=sqs:デッドレターキュー／5 回失敗した伝票 | . | .
 o=ecs:Amazon ECS／注文の API | q=sqs:Amazon SQS／伝票のキュー | w=ecs:Amazon ECS／伝票のワーカー 4〜80 | x=server:伝票会社の API
 . | m=cloudwatch:CloudWatch アラーム／件数 ÷ タスク数 | a=autoscaling:Application Auto Scaling／目標は 100 件 | .
 [region] o q d w m a [vendor 伝票会社] x
 o>q 1; q>d dash; q>w; q>m 2 dash; w>m dash; m>a 3; a>w 4; w>x 5''', steps=['注文の API が、伝票の依頼を SQS のキューに入れます。セールでは 1 分に 1,600 件です。', 'CloudWatch が、キューの件数を実行中のタスク数で割り、1 タスクあたりの件数を計算します。', '目標の 100 件を超えると、ターゲット追跡が作成したアラームが、Application Auto Scaling を起動します。', 'Application Auto Scaling が、ECS のタスクを 4〜80 の範囲で増減します。', '80 タスクは毎秒 133 件を送ります。伝票会社の上限の毎秒 150 件を超えません。'], d='''し タスク数のメトリクス `RunningTaskCount` は、クラスターで Container Insights を有効にした場合だけ記録されます。無効のままでは、スケーリングしません。
し 処理中のタスクを縮小で停止させないように、アプリがタスクのスケールイン保護を有効にします。既定は 2 時間で、1 分〜48 時間を指定できます。
ほ EC2 の Auto Scaling グループでも、件数をインスタンス数で割って追跡できます。処理中のインスタンスは、インスタンスのスケールイン保護で残します。
試 「タスクを増やすほど、呼び出し先のエラーが増える」→ 最大タスク数が、呼び出し先の上限を超えています。最大タスク数を下げます。
注 最小を 0 タスクにすると、割り算の値が得られず、増やせないことがあります。ここでは、最小を 4 タスクにしています。'''),
 code=dict(title='|1 タスクあたりの件数|を保つスケーリングポリシーを定義する', sec='YAML ・ CloudFormation', cap='キューの件数を実行中のタスク数で割り、目標の 100 件に保つスケーリングポリシー', lang='yaml', src='''Policy:
  Type: AWS::ApplicationAutoScaling::ScalingPolicy
  Properties:
    { PolicyName: backlog, PolicyType: TargetTrackingScaling,
      ScalingTargetId: !Ref Target }
    TargetTrackingScalingPolicyConfiguration:
      TargetValue: 100
      ScaleOutCooldown: 30
      ScaleInCooldown: 300
      CustomizedMetricSpecification:
        Metrics:
          - { Id: b, Expression: "q / t", ReturnData: true }
          - { Id: q, ReturnData: false, MetricStat: { Stat: Average,
              Metric: { Namespace: AWS/SQS,
                MetricName: ApproximateNumberOfMessagesVisible,
                Dimensions: [ { Name: QueueName, Value: slip } ] } } }
          - { Id: t, ReturnData: false, MetricStat: { Stat: Average,
              Metric: { Namespace: ECS/ContainerInsights,
                MetricName: RunningTaskCount, Dimensions:
                  [ { Name: ClusterName, Value: shop },
                    { Name: ServiceName, Value: slip } ] } } }''', marks=[(7, '100', '1 件の処理時間と、許容できる遅れから決めます。'), (9, '300', '減らした後は 5 分待ち、増減のくり返しを防ぎます。'), (12, 'q / t', 'メトリクスの計算式で割ります。計算用の Lambda 関数は不要です。')], d='''し 最小の 4 と最大の 80 は、`Target` に書く `ScalableTarget` のリソースで指定します。
し ECS のクールダウンの既定は、スケールアウトもスケールインも 300 秒です。ここでは、増やす側だけを 30 秒に短くしています。
し `ReturnData` を true にするのは、計算式の 1 つだけです。元の 2 つのメトリクスは false にします。
ほ 計算した値をカスタムメトリクスとして送信する方法もあります。計算式なら、値を送信するプログラムを管理せずに済みます。
注 ターゲット追跡が作成した CloudWatch アラームは、手動で変更や削除をしません。ポリシーを削除すると、アラームも削除されます。'''),
 table=dict(title='処理の種類ごとに、|スケーリングのメトリクス|を選ぶ', cols=['処理の種類', '適したメトリクス', '適さないメトリクス'], rows=[('計算の多い Web', 'CPU 使用率', 'リクエスト数の合計'), ('応答待ちの多い Web', '1 台あたりのリクエスト数（ALB）', 'CPU 使用率'), ('キューの処理', '1 タスクあたりのバックログ', 'キューの件数の合計'), ('接続を維持するサーバー', '1 台あたりの接続数', 'CPU 使用率'), ('Lambda の事前の初期化', 'プロビジョニングされた同時実行の使用率', '呼び出し回数の合計')], hi=2, d='''し 1 台あたりのリクエスト数は、ECS サービスでも使えます。スケーリングポリシーの `ResourceLabel` に、ALB とターゲットグループを指定します。
し 1 つの対象に複数のポリシーを設定すると、結果の台数が最も多いポリシーを採用します。CPU とリクエスト数を組み合わせられます。
ほ Aurora のリーダーも、CPU 使用率か接続数の平均を使い、Application Auto Scaling で台数を増減できます。
試 メトリクスは「台数を 2 倍にすると、値が半分になるか」で判断します。合計の値は、台数を増やしても下がりません。'''),
 quiz=[('Amazon ECS のワーカーが、SQS のメッセージを処理する。処理時間のほとんどは外部の API の応答待ちで、CPU 使用率は 20% 前後である。増える時刻は決まっていない。増えた分を 1 分以内に処理し、運用の負担も抑えたい。どうするか。', [('メトリクスの計算式で 1 タスクあたりの件数を求め、ターゲット追跡に使う', 'タスクを増やすと値が下がるので、必要なタスク数を計算できます。'), ('CPU 使用率の目標を 50% から 15% に下げ、ターゲット追跡に使う', '応答待ちの CPU 使用率は、キューの件数が増えても変わりません。'), ('キューの件数の合計を、そのままターゲット追跡の目標値にする', '合計はタスク数に比例しません。必要な数を超えて増えることがあります。'), ('スケジュールされたスケーリングで、毎日同じ時刻にタスクを増やす', '増える時刻が決まっていない負荷には、対応できません。')], 'キューの処理は、1 タスクあたりのバックログで増減します。'), ('EC2 の Auto Scaling グループに、ALB の RequestCount を使う、目標値 1,000 のターゲット追跡を設定した。昼に最大の台数まで増え、CPU 使用率が 8% になっても減らない。原因はどれか。', [('RequestCount は合計の値で、台数を増やしても下がらない', '1 台あたりの値の ALBRequestCountPerTarget を使います。'), ('インスタンスのウォームアップの時間が短い', '一時的に増やしすぎる原因です。最大の台数のまま減らない原因ではありません。'), ('ヘルスチェックの猶予期間が長い', '異常の判定を始めるまでの時間です。台数の計算には使いません。'), ('起動テンプレートのインスタンスタイプが小さい', '1 台の処理能力の問題です。その場合は、CPU 使用率が高くなります。')], 'ターゲット追跡には、台数を増やすと下がるメトリクスを使います。')]),

dict(skill='3.2.2',
 t='|スケジュールと予測スケーリング|で、EC2 を事前に増やす',
 wrong='リクエストが増えてから起動する',
 right='開始の 30 分前に 120 台にする',
 need='開始時刻が決まっているセールで、最初の 1 分からリクエストに応答したい',
 cmp='''
 u=users:お客様 | b=alb:Application Load Balancer／振り分け | g=asg:Auto Scaling グループ／通販の Web
 . | m-=cloudwatch:CloudWatch アラーム／CPU 使用率 & s+=tag:スケジュール／開始の 30 分前 | p+=ec2:Amazon EC2／ウォームプール
 - u>b 10 倍; b>g bad 18% 失敗; m>g 起動に 7 分
 + u>b 10 倍; b>g; s>g 120 台; p>g 40 秒''',
 prob='セールの開始と同時にリクエストが 10 倍になったが、EC2 の起動と初期化に 7 分かかり、その間のリクエストの 18% が失敗した',
 key='「日時が決まっている」→ スケジュール。「毎日くり返す」→ 予測スケーリング。「初期化が長い」→ ウォームプール',
 kw=('台数を変えずに、予測が合うかを先に確かめたい', '予測スケーリングの ForecastOnly', '合うと確認したら、ForecastAndScale に変更する'),
 d='''場 伝票のワーカーは、1 タスクあたりの件数に応じて、4 タスクから 80 タスクまで増えるようになりました。
場 同じセールでは、通販の Web にも問題がありました。10 時の開始と同時に、リクエストが毎秒 900 件から 9,000 件に増え、18% が失敗しました。
し ターゲット追跡は、CPU 使用率が上がってから起動を始めます。起動に 7 分かかる EC2 では、開始の瞬間に間に合いません。
し スケジュールで、開始の 30 分前に最小の台数を 120 台にします。平日の朝の増加は、予測スケーリングで事前に増やします。
ほ 数十秒で起動するコンテナなら、事前に増やさず、ターゲット追跡だけで間に合うことがあります。
試 「過去に例のない大きなイベント」→ スケジュールです。予測スケーリングは、過去のデータにない増加を予測できません。''',
 fig=dict(title='EC2 の台数を、|スケジュール・予測・ターゲット追跡|で決める', g='''
 s=tag:スケジュール／開始の 30 分前 | . | i=imagebuilder:EC2 Image Builder／初期化済みの AMI | . | .
 p=tag:予測スケーリング／平日の朝 | g=asg:Auto Scaling グループ／最も多い台数を採用 | e=ec2:Amazon EC2／通販の Web 12〜120 台 | b=alb:Application Load Balancer／LCU の予約 | u=users:お客様
 t=cloudwatch:CloudWatch アラーム／CPU 使用率 50% | . | w=ec2:Amazon EC2／ウォームプール 40 台 | . | .
 [region] s p t g i e w b
 s>g 1; p>g 2; t>g 3; g>e 4; w>e 5; i>e dash; u>b 6; b>e''', steps=['セールの 30 分前に、スケジュールで最小の台数を 120 台にします。', '平日の朝の増加は、予測スケーリングが過去のメトリクスから予測し、事前に増やします。', '予測が外れた分は、CPU 使用率 50% のターゲット追跡で増やします。', 'Auto Scaling グループが、3 つの結果のうち最も多い台数まで、EC2 を起動します。', '停止中の初期化済みの EC2 を、ウォームプールから先に使います。7 分が 40 秒になります。', 'ALB は、予約した処理能力で、開始直後の毎秒 9,000 件を受け付けます。'], d='''し 予測スケーリングは、過去 14 日間のデータから、次の 48 時間を 1 時間ごとに予測します。開始には、24 時間以上のデータが必要です。
し 予測スケーリングは、台数を減らしません。負荷が減ったときは、ターゲット追跡が減らします。
ほ ウォームプールの代わりに、ソフトウェアを AMI に入れておく方法もあります。起動時のインストールの時間をなくせます。
試 「起動した直後の EC2 が、準備の途中でリクエストを受けて失敗する」→ 起動のライフサイクルフックで、準備が終わるまで待機させます。
注 ALB も負荷に応じて拡張しますが、急に何倍にも増えると間に合わないことがあります。LCU の予約で、最小の処理能力を確保します。予約した分は料金がかかります。'''),
 code=dict(title='|スケジュール・ウォームプール・予測|を設定する', sec='AWS CLI ・ Auto Scaling', cap='2 回目のセールに合わせて、EC2 の台数を事前に増やすコマンド', lang='bash', src='''# 1. セールの 30 分前（日本時間 9:30）に、最小の台数を 120 台にする
aws autoscaling put-scheduled-update-group-action \\
  --auto-scaling-group-name web --scheduled-action-name sale-start \\
  --start-time 2026-12-12T00:30:00Z --min-size 120
# 2. セールの終了後（日本時間 22:00）に、最小の台数を 12 台に戻す
aws autoscaling put-scheduled-update-group-action \\
  --auto-scaling-group-name web --scheduled-action-name sale-end \\
  --start-time 2026-12-12T13:00:00Z --min-size 12

# 3. 初期化済みのインスタンスを、停止状態で待機させる
aws autoscaling put-warm-pool \\
  --auto-scaling-group-name web --min-size 40 --pool-state Stopped \\
  --instance-reuse-policy ReuseOnScaleIn=true

# 4. 平日の朝の増加は、予測スケーリングで事前に増やす
aws autoscaling put-scaling-policy --policy-name weekday-morning \\
  --auto-scaling-group-name web --policy-type PredictiveScaling \\
  --predictive-scaling-configuration file://predict.json''', marks=[(4, 'min-size', '最小の台数だけを変えます。負荷がさらに増えれば、ターゲット追跡で増やせます。'), (12, 'Stopped', '停止中は、EBS ボリュームと Elastic IP アドレスの料金だけがかかります。'), (17, 'PredictiveScaling', '使うメトリクス・目標値・モードは、JSON のファイルで指定します。')], d='''し `--start-time` は UTC で指定します。毎週くり返すときは、`--recurrence` に cron 式を書き、`--time-zone` でタイムゾーンを指定します。
し 予測より早く起動する時間は、JSON の `SchedulingBufferTime` で指定します。既定は 300 秒で、60 分より短い値にします。
し スケールインで減らすインスタンスは、既定では終了されます。`ReuseOnScaleIn` を true にすると、ウォームプールに戻して再利用します。
ほ 状態を `Hibernated` にすると、メモリの内容を EBS に保存して停止します。アプリの起動にも時間がかかる場合に向きます。
注 終了側のスケジュールを作らないと、最小の台数が 120 台のまま残り、セールの後も料金がかかります。'''),
 table=dict(title='負荷の増え方ごとに、|EC2 のスケーリングの方法|を選ぶ', cols=['負荷の増え方', 'スケーリングの方法', '注意'], rows=[('日時が決まっている', 'スケジュールされたスケーリング', '終了側のスケジュールも作る'), ('毎日・毎週くり返す', '予測スケーリング', '2 週間分のデータがあると正確'), ('予測できない', 'ターゲット追跡', '起動の時間だけ遅れる'), ('超えた量で増やす数を変える', 'ステップスケーリング', '段階ごとの設計が必要'), ('EC2 の初期化が長い', 'ウォームプール', 'ほかの方法と組み合わせる')], hi=0, d='''し ターゲット追跡とステップスケーリングは、動的なスケーリングです。CloudWatch アラームをきっかけに、台数を増減します。
し グループに既定のインスタンスのウォームアップを設定すると、起動直後のインスタンスのメトリクスを集計から外し、増やしすぎを防ぎます。
ほ シンプルスケーリングは、クールダウンが終わるまで次の増減を待ちます。新しい設計では、ターゲット追跡かステップスケーリングを選びます。
試 「平日の朝に増えるが、曜日で量が違う」→ 予測スケーリングです。スケジュールでは、曜日ごとの台数を自分で決めて見直します。'''),
 quiz=[('平日の 9 時に、Web のリクエストが約 6 倍に増える。増える量は曜日で違う。EC2 の初期化に 8 分かかり、9 時から 10 分間の応答が遅い。コストと運用の負担を抑えて解決するには、どうするか。', [('予測スケーリングを ForecastAndScale で設定し、ターゲット追跡と組み合わせる', '過去のデータから曜日ごとの台数を予測し、9 時の前に起動します。'), ('スケジュールされたスケーリングで、平日の 8 時 45 分に最大の台数にする', '量が曜日で違うので、台数が余ります。変化のたびに見直しも必要です。'), ('ターゲット追跡の CPU 使用率の目標を、50% から 20% に下げる', '増えてから起動するので、8 分の遅れが残ります。台数も常に多くなります。'), ('リザーブドインスタンスを購入し、最大の台数を 1 日中動かす', '遅れはなくなりますが、負荷の少ない時間のコストが増えます。')], 'くり返す負荷は予測スケーリング、外れた分はターゲット追跡で増やします。'), ('EC2 の Auto Scaling グループで、起動のたびに 6 分かけてデータを読み込む。予測できない急な増加に 1 分以内で対応し、待機中のコストも抑えたい。どうするか。', [('ウォームプールを作成し、初期化済みのインスタンスを停止状態で待機させる', '停止中はインスタンスの料金がかからず、起動するだけで使えます。'), ('ウォームプールを作成し、インスタンスを実行中の状態で待機させる', '1 分以内に対応できますが、待機中もインスタンスの料金がかかります。'), ('予測スケーリングの SchedulingBufferTime を、10 分に延ばす', '予測した時刻より早く起動する設定です。予測できない増加には使えません。'), ('起動のライフサイクルフックで、データの読み込みが終わるまで待機させる', '準備前にリクエストを受けることは防げますが、6 分の時間は変わりません。')], '初期化が長く、増加を予測できないときは、ウォームプールを使います。')]),

dict(skill='3.2.2',
 t='|CloudFront と ElastiCache|で、DB の読み取りを減らす',
 wrong='すべての読み取りを DB に送る',
 right='画面と商品の情報をキャッシュする',
 need='同じ商品の情報を、データベースを増やさずに、多くのお客様に短い時間で返したい',
 cmp='''
 u=users:お客様 | c+=cloudfront:Amazon CloudFront／画面のキャッシュ | w=asg:Auto Scaling グループ／通販の Web
 . | h+=elasticache:Amazon ElastiCache／商品の情報 | d=aurora:Amazon Aurora／注文の DB
 - u>w 毎秒 9,000; w>d bad 毎秒 9 万回
 + u>c; c>w 毎秒 900; w>h; w>d 毎秒 900 回''',
 prob='人気の商品の画面から、同じ問い合わせが毎秒 9 万回データベースに届いた。CPU 使用率が 98% になり、注文の登録も遅れた',
 key='「同じ読み取りが集中する」→ 全員に同じ画面は CloudFront、データベースの問い合わせの結果は ElastiCache',
 kw=('DynamoDB の読み取りを、コードをほとんど変えずにマイクロ秒にする', 'DynamoDB Accelerator（DAX）', 'DynamoDB 専用。Aurora の問い合わせには使えない'),
 d='''場 2 回目のセールは 120 台で始まり、リクエストの失敗は 18% から 0.1% に減りました。
場 しかし、Web の台数が増えた分、データベースへの問い合わせも増えました。1 つの画面で 10 回問い合わせるので、毎秒 9,000 件の表示が毎秒 9 万回になります。
し CloudFront が画面の 90% を返し、Web に届くのは毎秒 900 件です。ElastiCache が残りの問い合わせの 90% を返し、Aurora に届くのは毎秒 900 回です。
ほ Aurora のリーダーを増やしても、読み取りは分散できます。ただし、同じ問い合わせを何度も実行し、コストも台数の分だけ増えます。
試 「接続数が上限に達した」→ RDS Proxy、「同じ問い合わせで CPU 使用率が高い」→ ElastiCache、と症状で選びます。''',
 fig=dict(title='|CloudFront と ElastiCache|で、読み取りの 99% を返す', g='''
 u=users:お客様／毎秒 9,000 件 | c=cloudfront:Amazon CloudFront／90% を返す | w=asg:Auto Scaling グループ／通販の Web | h=elasticache:Amazon ElastiCache／90% を返す
 . | k=doc:キャッシュポリシー／TTL 60 秒 | d=aurora:Amazon Aurora／注文の DB | x=lambda:AWS Lambda／価格の更新
 [region] w h d x [vpc] w h d x
 k>c dash; u>c 1; c>w 2; w>h 3; w>d 4; x>d 5; x>h''', steps=['全員に同じ画面と画像は、お客様に近い CloudFront のエッジロケーションから返します。', 'キャッシュにない画面だけが、Web に届きます。毎秒 9,000 件のうち、900 件です。', 'Web は、商品の情報を ElastiCache から読み取ります。1 画面で 10 回、毎秒 9,000 回です。', 'ElastiCache にない 10% だけを Aurora から読み取り、結果を ElastiCache に保存します。', '価格を更新する Lambda 関数は、Aurora を更新した後に、ElastiCache の古い値を削除します。'], d='''し キャッシュポリシーで、キャッシュキーに含めるヘッダー・Cookie・クエリ文字列を決めます。種類が増えるほど、ヒット率は下がります。
し 効果は、ElastiCache の `CacheHits` と `CacheMisses`、CloudFront の追加のメトリクスのキャッシュヒット率で確認します。
ほ ライトスルーは、データベースの更新と同時にキャッシュも更新する方法です。値は常に新しいですが、読まれない値も保存します。
試 「価格を変更したのに、古い価格が表示される」→ TTL が切れるのを待っている状態です。更新の処理で、キャッシュを削除します。
注 会員ごとの内容は、CloudFront でキャッシュしません。ほかの会員に表示されるおそれがあります。'''),
 code=dict(title='ElastiCache を先に確認する、|キャッシュアサイド|を実装する', sec='Python ・ Valkey', cap='キャッシュを先に確認し、値がない場合だけ Aurora から読み取る関数', lang='python', src='''import json, os, random, time
import valkey

cache = valkey.Valkey(host=os.environ["CACHE_HOST"], port=6379, ssl=True)

def get_item(item_id):
    key = f"item:{item_id}"
    while True:
        hit = cache.get(key)
        if hit:
            return json.loads(hit)
        # 1 つの処理だけが、データベースから読み取る
        if cache.set(f"lock:{key}", "1", nx=True, ex=5):
            row = load_from_db(item_id)
            ttl = 60 + random.randint(-10, 10)
            cache.set(key, json.dumps(row), ex=ttl)
            cache.delete(f"lock:{key}")
            return row
        time.sleep(0.05)   # ほかの処理が保存するのを待つ''', marks=[(9, 'get', '先に ElastiCache を確認します。値があれば、データベースは使いません。'), (13, 'nx=True', 'ロックを取得できるのは 1 つだけです。TTL が切れた直後の集中を防ぎます。'), (15, 'random', 'TTL をずらし、多くのキーが同時に期限切れになることを防ぎます。')], d='''し `ex` は TTL の秒数です。60 秒を基準に、50〜70 秒の範囲でランダムにします。
し ロックにも 5 秒の期限を付けます。読み取り中の処理が異常終了しても、5 秒後に別の処理が読み取れます。
ほ ElastiCache Serverless を選ぶと、ノードの種類と数の設計は不要です。ノードベースのクラスターでは、シャードとレプリカの数を設計します。
注 ElastiCache が応答しない場合の処理も必要です。タイムアウトを短くし、データベースに同時に届く読み取りの数を制限します。'''),
 table=dict(title='データの種類ごとに、|キャッシュのサービス|を選ぶ', cols=['データの種類', 'キャッシュのサービス', '古い値の更新方法'], rows=[('全員に同じ画面・画像', 'CloudFront', 'TTL・キャッシュの無効化'), ('API の同じ応答', 'API Gateway のキャッシュ', 'TTL'), ('DB の問い合わせの結果', 'ElastiCache', 'TTL・更新時に削除'), ('DynamoDB の項目', 'DAX・ElastiCache Serverless', 'キャッシュを通して書き込む'), ('高速に読み書きする永続データ', 'MemoryDB', 'データベースとして使う')], hi=2, d='''し API Gateway のキャッシュは、REST API のステージごとに有効にします。TTL の既定は 300 秒で、最大は 3,600 秒です。
し MemoryDB は、書き込みを複数の AZ のトランザクションログに保存します。ノードが停止しても、データは失われません。
ほ DynamoDB のキャッシュには、2026 年 11 月から ElastiCache Serverless for Valkey も使えます。DAX と違い、ノードの管理が不要です。
試 「更新した画像を、キャッシュの無効化を待たずに表示したい」→ ファイル名にバージョンを付けます。'''),
 quiz=[('Web アプリが、Aurora から商品の情報を読み取る。同じ商品への問い合わせが集中し、CPU 使用率が 90% を超えた。商品の情報は 1 分前の内容でもよいが、画面には会員ごとの情報が入る。応答を速くし、データベースの負荷を減らすには、どうするか。', [('商品の問い合わせの結果を、60 秒の TTL で ElastiCache に保存する', '同じ問い合わせの結果をメモリから返すので、Aurora の負荷が下がります。'), ('CloudFront で、画面全体を 60 秒間キャッシュする', '会員ごとの情報が、別の会員に表示されるおそれがあります。'), ('RDS Proxy を使い、データベースの接続を再利用する', '接続数は減りますが、同じ問い合わせの数は変わりません。'), ('DynamoDB Accelerator（DAX）を、Aurora の前に置く', 'DAX は DynamoDB 専用のキャッシュです。Aurora には使えません。')], 'データベースの同じ問い合わせの結果は、ElastiCache に保存します。'), ('毎朝 6 時に、20 万件の商品の情報を、TTL 1 時間で ElastiCache に保存する。毎日 7 時ちょうどに、データベースの負荷が急に上がる。どう直すか。', [('TTL に、キーごとに違うランダムな秒数を加える', '期限切れの時刻が分散し、データベースへの読み取りが集中しません。'), ('すべてのキーの TTL を、1 時間から 30 分に変更する', '6 時 30 分に、同じ集中が起きます。集中する回数も増えます。'), ('ElastiCache のレプリカを増やし、読み取りを分散する', 'キャッシュの読み取りは速くなりますが、期限切れの集中は変わりません。'), ('ElastiCache のノードを、メモリの大きい種類に変更する', '原因は同時の期限切れです。メモリの不足ではありません。')], 'TTL をキーごとにずらし、期限切れの集中を防ぎます。')]),

dict(skill='3.2.K2',
 t='|SNS と SQS のファンアウト|で、注文の受付と処理を分離する',
 wrong='5 つの処理を順に呼び出して待つ',
 right='受付を保存し、処理はキューで行う',
 need='後続の処理が遅れても止まっても、注文の受付を続けたい',
 cmp='''
 u=users:お客様 | o=ecs:Amazon ECS／注文の API | d+=dynamodb:Amazon DynamoDB／受付の記録 | f+=lambda:AWS Lambda／イベントの発行
 . | . | . | n+=sns:Amazon SNS／注文のイベント
 . | p=lambda:AWS Lambda／ポイントなどの処理 | q+=sqs:Amazon SQS／処理ごとのキュー | .
 - u>o; o>p bad 順に 6.2 秒
 + u>o; o>d; d>f; f>n; n>q; q>p''',
 prob='注文の API が在庫・配送・ポイント・メール・分析を順に呼び出していた。ポイントの処理の遅れで、注文の 3 割がタイムアウトした',
 key='「1 つのイベントを複数の処理に渡し、互いに影響させない」→ SNS のトピックと、処理ごとの SQS のキュー',
 kw=('複数の処理に配信し、注文ごとに順番どおりに処理したい', 'SNS FIFO トピックと SQS FIFO キュー', 'メッセージグループ ID が同じものは、順番を守る'),
 d='''場 キャッシュを追加すると、データベースの CPU 使用率は 98% から 31% に下がりました。それでも、注文の完了に 6.2 秒かかります。
場 注文の API は、5 つの処理を順に呼び出し、すべての完了を待ちます。この日はポイントの処理だけが遅く、注文の 3 割がタイムアウトしました。
し 受付の記録を DynamoDB に保存したら、すぐに応答します。残りの処理は、それぞれのキューから後で行うので、応答は 0.3 秒になりました。
ほ Amazon EventBridge も、1 つのイベントを複数のターゲットに配信できます。イベントの内容での振り分けや、SaaS との連携に向きます。
試 「呼び出しの結果が、すぐに必要な処理」→ 決済の承認などは、同期で呼び出します。非同期にするのは、完了を待たなくてよい処理だけです。''',
 fig=dict(title='受付の記録を保存し、|処理ごとのキュー|にイベントを配信する', g='''
 u=users:お客様 | o=ecs:Amazon ECS／注文の API | d=dynamodb:Amazon DynamoDB／受付の記録 | f=lambda:AWS Lambda／イベントの発行 | s=sns:Amazon SNS／注文のイベント
 . | a=aurora:Amazon Aurora／注文の本体 | w1=lambda:AWS Lambda／注文の登録 | q1=sqs:Amazon SQS／登録のキュー | .
 . | . | w2=lambda:AWS Lambda／ポイントの付与 | q2=sqs:Amazon SQS／ポイントのキュー | .
 [region] * -u
 u>o 1; o>d; d>f 2; f>s 3; s>q1 4; s>q2; q1>w1 5; q2>w2; w1>a''', steps=['注文の API は、受付の記録を DynamoDB に保存し、0.3 秒で受付番号を返します。', 'DynamoDB Streams が、保存された記録を Lambda 関数に渡します。', 'Lambda 関数が、注文のイベントを SNS のトピックに発行します。', 'SNS が、同じイベントを処理ごとのキューに配信します。在庫・配送・メール・分析のキューもあります。', '処理ごとの Lambda 関数が、キューから読み取ります。ポイントの処理が止まっても、注文の登録は続きます。'], d='''し Streams の記録は 24 時間保存されます。発行の関数が停止しても、24 時間以内に復旧すれば、続きから発行できます。
し 標準キューは、同じメッセージを 2 回以上配信することがあります。注文番号を記録し、処理済みなら何もしない、べき等な処理にします。
ほ Aurora に直接保存する場合は、注文とイベントを同じトランザクションで保存する、トランザクションアウトボックスパターンを使います。
試 「データの保存とイベントの発行の、片方だけが成功する」→ 保存の記録からイベントを作る、DynamoDB Streams を使います。
注 1 つのシャードを同時に読み取る処理は、2 つまでが推奨です。配信先が多いときは、1 つの関数で読み取り、SNS で配信します。'''),
 code=dict(title='|会員の注文だけ|を、ポイントのキューに配信する', sec='YAML ・ CloudFormation', cap='ポイントのキューと、SNS のトピックからの配信の条件を定義したテンプレート', lang='yaml', src='''PointQueue:
  Type: AWS::SQS::Queue
  Properties:
    VisibilityTimeout: 180
    MessageRetentionPeriod: 1209600
    RedrivePolicy:
      deadLetterTargetArn: !GetAtt PointDlq.Arn
      maxReceiveCount: 5
PointSubscription:
  Type: AWS::SNS::Subscription
  Properties:
    TopicArn: !Ref OrderAccepted
    Protocol: sqs
    Endpoint: !GetAtt PointQueue.Arn
    RawMessageDelivery: true
    FilterPolicyScope: MessageAttributes
    FilterPolicy:
      member: ["true"]''', marks=[(4, '180', '関数のタイムアウト 30 秒の 6 倍です。短いと、処理中に再び配信されます。'), (8, '5', '5 回失敗したメッセージを、デッドレターキューに移します。'), (18, 'member', '会員の注文だけを配信します。ほかの注文では、関数を実行しません。')], d='''し `MessageRetentionPeriod` は、メッセージを保存する秒数です。既定は 4 日で、ここでは最長の 14 日を指定しています。
し `RawMessageDelivery` を true にすると、SNS が追加する JSON の項目がなくなり、発行した本文だけがキューに届きます。
ほ 既定では、メッセージの属性でフィルタリングします。`FilterPolicyScope` を `MessageBody` にすると、本文の項目で絞り込めます。
試 「SNS に発行したメッセージが、SQS に届かない」→ キューポリシーで、SNS のトピックからの `sqs:SendMessage` を許可していません。
注 上のテンプレートでは、SNS からの送信を許可するキューポリシーと、`PointDlq` の定義を省略しています。'''),
 table=dict(title='メッセージの配信方法で、|疎結合に使うサービス|を選ぶ', cols=['サービス', '配信の方法', '適した場面'], rows=[('Amazon SQS', '1 つの処理だけが受け取る', '急な増加の吸収・再試行'), ('Amazon SNS', '全サブスクライバーに配信', 'ファンアウト'), ('Amazon EventBridge', '内容に合うターゲットに配信', 'AWS サービスや SaaS の連携'), ('Kinesis Data Streams', '順番に保存し、複数の処理が読む', '大量の記録のリアルタイム分析'), ('AWS Step Functions', '状態を管理し、順番に実行', '分岐・承認・取り消しの処理')], hi=1, d='''し Kinesis Data Streams のレコードは既定で 24 時間、最長 365 日保存できます。SQS のメッセージは最長 14 日です。
ほ SNS から HTTP のエンドポイントに直接配信すると、再試行が終わったメッセージは失われます。SQS を間に置くと、処理が再開するまで残ります。
試 「後から追加した処理でも、過去のデータを読み直したい」→ Kinesis Data Streams です。SQS では、処理したメッセージを削除します。
注 SNS と SQS は、組み合わせて使います。SNS だけでは、停止中の処理のためにメッセージを保存しておけません。'''),
 quiz=[('注文が確定すると、在庫・配送・分析の 3 つのシステムが、同じ内容を別々に処理する。1 つのシステムが数時間停止しても、ほかに影響させず、復旧後に残りの注文を処理したい。どうするか。', [('SNS のトピックに発行し、システムごとの SQS のキューに配信する', '停止したシステムのキューだけにメッセージが残り、復旧後に処理できます。'), ('1 つの SQS の標準キューに入れ、3 つのシステムが読み取る', '1 つのメッセージは 1 つのシステムだけが受け取り、残りの 2 つには届きません。'), ('SNS のトピックから、3 つのシステムの HTTPS エンドポイントに直接配信する', '数時間の停止では再試行が終わり、メッセージが失われます。'), ('Step Functions で、3 つのシステムの処理を順番に実行する', '1 つのシステムが停止すると、後のシステムの処理も進みません。')], '互いに影響させない複数の処理には、SNS と、処理ごとの SQS を使います。'), ('Lambda 関数が SQS の標準キューから読み取り、ポイントを付与する。関数のタイムアウトは 60 秒、可視性タイムアウトは 30 秒である。同じ注文のポイントが 2 回付くことがある。どう直すか（2 つ選ぶ）。', [('可視性タイムアウトを、関数のタイムアウトの 6 倍の 360 秒にする', '処理中のメッセージが、別の実行に再び配信されることを防ぎます。', True), ('処理済みの注文番号を記録し、処理をべき等にする', '標準キューは、同じメッセージを 2 回以上配信することがあります。', True), ('ロングポーリングを有効にし、待機時間を 20 秒にする', '空の受信を減らす設定です。処理中のメッセージの再配信は防げません。'), ('バッチサイズを、1 件から 10 件に増やす', '1 回の処理時間が長くなり、可視性タイムアウトを超えやすくなります。')], '可視性タイムアウトを長くし、処理をべき等にします。')]),

dict(skill='3.2.K3 3.2.5',
 t='|予約された同時実行|で、Lambda と DB の過負荷を防ぐ',
 wrong='Lambda の同時実行数を制限しない',
 right='関数ごとに同時実行数を予約する',
 need='サーバーレスで急な負荷に対応し、データベースとほかの関数への影響を防ぎたい',
 cmp='''
 u=users:お客様 | g=apigw:Amazon API Gateway／クーポンの API | c=lambda:AWS Lambda／クーポン | x+=rdsproxy:Amazon RDS Proxy／接続の再利用
 . | o=ecs:Amazon ECS／注文の API | p=lambda:AWS Lambda／決済 | d=aurora:Amazon Aurora／注文の DB
 - u>g; g>c 同時 3,000; c>d bad 接続の上限; o>p x
 + u>g; g>c 予約 400; c>x; x>d; o>p 予約 800''',
 prob='クーポンの関数が 3,000 まで同時に動き、データベースの接続を使い切った。同じアカウントの決済の関数も、スロットリングされた',
 key='「Lambda がほかの関数の同時実行数を使い切る」→ 予約された同時実行。「接続が多すぎる」→ RDS Proxy',
 kw=('最初の応答だけが遅い関数で、常に短い応答時間が必要', 'プロビジョニングされた同時実行', '予約された同時実行では、初期化は速くならない'),
 d='''場 注文の応答は 6.2 秒から 0.3 秒になりました。3 回目のセールでは、API Gateway と Lambda で作ったクーポンの機能を公開しました。
場 クーポンを配った直後に、その関数がアカウントの上限の 3,000 まで動きました。データベースの接続がなくなり、決済の関数も 429 エラーになりました。
し 同時実行数の上限は、同じリージョンの全関数で共有します。既定は 1,000 で、この会社は 3,000 に引き上げています。
し 予約した数は、その関数の上限になり、ほかの関数には使われません。予約に追加料金はかかりません。
ほ API Gateway のスロットリングは 1 秒あたりのリクエスト数、Lambda の予約は同時に動く数を制限します。
試 「特定の関数の実行を、すぐに止めたい」→ 予約された同時実行を 0 にします。''',
 fig=dict(title='リクエスト・同時実行・DB 接続の|上限|を設定する', g='''
 u=users:お客様 | g=apigw:Amazon API Gateway／毎秒 2,000 件まで | c=lambda:AWS Lambda／クーポン（予約 400） | x=rdsproxy:Amazon RDS Proxy／接続の再利用 | d=aurora:Amazon Aurora／注文の DB
 . | o=ecs:Amazon ECS／注文の API | p=lambda:AWS Lambda／決済（予約 800） | t=cloudwatch:CloudWatch アラーム／スロットリング | .
 . | q=sqs:Amazon SQS／メールのキュー | l=lambda:AWS Lambda／メール（最大 50） | e=ses:Amazon SES／メールの送信 | .
 [region] * -u
 u>g 1; g>c 2; c>x 3; x>d; o>p 4; q>l 5; l>e; p>t dash''', steps=['API Gateway が、リクエストを毎秒 2,000 件に制限します。超えた分には 429 を返します。', 'クーポンの関数は、同時に 400 まで動きます。クーポンの急増は、ほかの関数に影響しません。', 'RDS Proxy が、400 の実行環境からの接続を再利用し、Aurora への接続を 90 に抑えます。', '決済の関数には 800 を予約します。このうち 200 は、セールの開始前に初期化します。', 'メールの関数は、SQS の最大同時実行数を 50 にします。残りのメッセージはキューで待ちます。'], d='''し 必要な同時実行数は「1 秒あたりのリクエスト数 × 平均の実行時間（秒）」です。毎秒 2,000 件で 0.2 秒なら、400 になります。
し 予約の合計は、アカウントの上限より 100 少ない数までです。上限が 3,000 なら、2,900 まで予約できます。
し 1 つの関数の同時実行数は、10 秒ごとに 1,000 まで増えます。より急な増加では、一部がスロットリングされます。
試 「Lambda 関数から接続すると、データベースが Too many connections のエラーを返す」→ RDS Proxy です。
注 RDS Proxy の `MaxConnectionsPercent` は、データベースの最大接続数のうち、プロキシが使える割合です。ほかのアプリの分を残します。'''),
 code=dict(title='クーポン・決済・メールの|同時実行数|を、関数ごとに設定する', sec='YAML ・ AWS SAM', cap='3 つの Lambda 関数に、別々の同時実行の設定をするテンプレート（コードとランタイムの指定は省略）', lang='yaml', src='''Coupon:
  Type: AWS::Serverless::Function
  Properties:
    ReservedConcurrentExecutions: 400
Payment:
  Type: AWS::Serverless::Function
  Properties:
    ReservedConcurrentExecutions: 800
    AutoPublishAlias: live
    ProvisionedConcurrencyConfig:
      ProvisionedConcurrentExecutions: 200
Mail:
  Type: AWS::Serverless::Function
  Properties:
    Events:
      Queue:
        Type: SQS
        Properties:
          Queue: !GetAtt MailQueue.Arn
          ScalingConfig: { MaximumConcurrency: 50 }
          FunctionResponseTypes: [ReportBatchItemFailures]''', marks=[(4, '400', 'クーポンの関数の上限です。この 400 は、ほかの関数には使われません。'), (11, '200', '200 の実行環境を事前に初期化し、最初の応答を速くします。'), (20, 'MaximumConcurrency', '50 を超える分は、スロットリングされずにキューに残ります。')], d='''し プロビジョニングされた同時実行は、バージョンかエイリアスに設定します。`AutoPublishAlias` が、デプロイのたびに新しいバージョンを `live` に設定します。
し 事前に初期化した 200 は、予約の 800 に含まれます。200 を超えた分は、通常の実行環境で処理します。
し `ReportBatchItemFailures` は、失敗したメッセージだけをキューに戻す設定です。成功した分は、再処理しません。
ほ SnapStart は、初期化後のスナップショットから起動する機能です。Java・Python・.NET で使え、プロビジョニングされた同時実行とは併用できません。
注 プロビジョニングされた同時実行は、呼び出しがなくても料金がかかります。Application Auto Scaling のスケジュールで、セールの前だけ増やします。'''),
 table=dict(title='|同時実行数とリクエスト数|の設定を、目的で選ぶ', cols=['目的', '設定', '上限を超えたとき'], rows=[('関数の上限を決めて確保する', '予約された同時実行', 'スロットリング（429）'), ('初期化を事前に終える', 'プロビジョニングされた同時実行', '通常の実行環境で処理'), ('初期化の時間を短くする', 'SnapStart', '上限を決める設定ではない'), ('SQS からの呼び出しを制限する', 'SQS の最大同時実行数', 'キューで待つ'), ('API のリクエスト数を制限する', 'API Gateway のスロットリング', '429 を返す')], hi=0, d='''し SQS の最大同時実行数は、イベントソースマッピングごとに 2〜1,000 で指定します。
し API Gateway のスロットリングには、1 秒あたりのレートと、短い時間だけ超えられるバーストの 2 つの値があります。
ほ SQS のイベントソースマッピングのプロビジョニングモードは、キューを読み取るポーラーを常に確保します。急に増えるキューの処理を早く始められます。
試 「API の利用者ごとに、リクエスト数の上限を変えたい」→ 使用量プランと API キーです。ただし、厳密な制限や認証には使いません。'''),
 quiz=[('Lambda 関数が SQS から読み取り、外部の API を呼び出す。API は、同時に 20 までしか受け付けない。予約された同時実行を 20 にすると、処理していないメッセージまでデッドレターキューに移った。どう直すか。', [('イベントソースマッピングの最大同時実行数を、20 にする', 'Lambda の呼び出しを 20 までに抑えるので、残りはキューで待ちます。'), ('キューの最大受信数を、5 から 100 に増やす', '移動は遅くなりますが、スロットリングと再配信がくり返されます。'), ('イベントソースマッピングのバッチサイズを、1 にする', '1 回に渡す件数の設定です。同時に動く関数の数は制限できません。'), ('関数に、プロビジョニングされた同時実行を 20 設定する', '事前に初期化する数です。呼び出しを 20 までに抑える設定ではありません。')], 'SQS から呼び出す関数は、最大同時実行数で制限します。'), ('API Gateway から呼び出す Java 21 の Lambda 関数がある。しばらく使われなかった後の最初の応答に、5 秒かかる。コードの変更とコストを最小限にして、初期化の時間を短くするには、どうするか。', [('SnapStart を有効にし、新しいバージョンを発行する', '初期化後のスナップショットから起動するので、初期化の時間が短くなります。'), ('最大のリクエスト数に合わせ、プロビジョニングされた同時実行を 1 日中設定する', '応答は速くなりますが、リクエストのない時間にも料金がかかります。'), ('予約された同時実行を設定する', '同時実行数を確保する設定です。初期化の時間は変わりません。'), ('EventBridge Scheduler で、5 分ごとに関数を呼び出す', '1 つの実行環境は維持できますが、同時に来たほかのリクエストは遅いままです。')], 'Java の初期化の時間は、SnapStart で短くします。')]),

dict(skill='3.2.K4 3.2.3',
 t='|HPA と EKS Auto Mode|で、Pod とノードを自動で増やす',
 wrong='Pod だけを増やし、ノードは固定する',
 right='Pod とノードの両方を自動で増やす',
 need='コンテナの数と、コンテナを実行するノードの数を、負荷に合わせて増やしたい',
 cmp='''
 b=alb:Application Load Balancer／振り分け | p=eks:Amazon EKS／画像の検索の Pod | h=eks:HPA／CPU 使用率 60%
 . | n=ec2:Amazon EC2／ノード | a-=asg:Auto Scaling グループ／6 台で固定 & c+=eks:EKS Auto Mode／ノードの追加
 - b>p; h>p 40 個; p>n bad 22 個が Pending; a>n
 + b>p; h>p 40 個; p>n 全部を配置; c>n 14 台''',
 prob='HPA で Pod は 40 個に増えたが、ノードは 6 台のままだった。22 個の Pod が Pending になり、画像の検索が 25 分間遅れた',
 key='「Pod が Pending のまま」「Insufficient cpu」→ ノードの自動スケーリング（EKS Auto Mode・Karpenter）',
 kw=('ECS のタスクを配置する EC2 が足りず、タスク数が増えない', 'キャパシティープロバイダーのマネージドスケーリング', 'タスクに必要な分だけ、Auto Scaling グループを増やす'),
 d='''場 関数ごとに同時実行数を予約した後のセールでは、決済のエラーは出ていません。
場 同じ日に、買収したさざなみ雑貨の通販サイトもセールを行いました。EKS で動く画像の検索は、Pod が 40 個に増えましたが、22 個は Pending のままでした。
し HPA が増やすのは、Pod の数だけです。Pod の `requests` に合う空きがノードにないと、Pod は Pending のままです。
し EKS Auto Mode は、配置できない Pod に合う EC2 インスタンスを起動します。Pending の時間は 40 秒になりました。
ほ Karpenter を自分でインストールしても、ノードを追加できます。その場合は、Karpenter の更新と設定を利用者が行います。
試 「Pod はすべて Running だが、応答が遅い」→ ノードは足りています。HPA の目標値を下げるか、最大の Pod 数を増やします。''',
 fig=dict(title='|HPA は Pod、EKS Auto Mode はノード|を増減する', g='''
 b=alb:Application Load Balancer／画像の検索 | p=eks:Amazon EKS／画像の検索の Pod 8〜60 | n=ec2:Amazon EC2／ノード 3〜14 台 | a=eks:EKS Auto Mode／ノードの管理
 . | h=eks:HPA／CPU 使用率 60% | . | .
 w=cloudwatch:Amazon CloudWatch／20 秒のメトリクス | s=autoscaling:Application Auto Scaling／CPU 使用率 60% | e=ecs:Amazon ECS／注文の API 60〜600 | f=fargate:AWS Fargate／タスクの実行環境
 [acct さざなみ雑貨のアカウント] b p n h a [acct 本番アカウント] w s e f
 b>p; h>p 1; p>n 2; p>a 3 dash; a>n 4; w>s 5; s>e 6; e>f''', steps=['HPA が、Pod の CPU 使用率の平均を確認し、目標の 60% を超えると Pod を増やします。', 'Kubernetes が、requests に合う空きのあるノードに Pod を配置します。', '空きのあるノードがない Pod は、Pending になります。EKS Auto Mode が、この Pod を検出します。', 'EKS Auto Mode が、必要な CPU とメモリに合う EC2 を選び、ノードとして追加します。', '注文の API の CPU 使用率は 20 秒ごとに記録され、60% を超えると、CloudWatch アラームが通知します。', 'Application Auto Scaling が、ECS のタスクを 60 から 600 まで増やします。Fargate では、ノードは不要です。'], d='''し `requests` は、Pod が必要とする CPU とメモリの量です。Pod の配置とノードの追加は、実際の使用量ではなく、この値で判断します。
し 注文の API の 20 秒のメトリクスは、ECS サービスで高解像度メトリクスを有効にすると使えます。CloudWatch の料金が追加でかかります。
ほ Cluster Autoscaler は、Auto Scaling グループの台数を変更します。EKS Auto Mode と Karpenter は、グループを使わずに EC2 を起動します。
試 「Fargate のタスクの起動が、大きなイメージの取得で遅い」→ SOCI インデックスを作成し、イメージ全体の取得を待たずに起動します。
注 EKS Auto Mode のノードは、最長 21 日で入れ替わります。SSH とセッションマネージャーでは接続できません。'''),
 code=dict(title='画像の検索の |Pod を、CPU 使用率で|増減する', sec='YAML ・ Kubernetes', cap='Pod を 8〜60 個に増減する HPA と、同時に停止する Pod を制限する PodDisruptionBudget', lang='yaml', src='''apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata: { name: image-search }
spec:
  scaleTargetRef:
    { apiVersion: apps/v1, kind: Deployment, name: image-search }
  minReplicas: 8
  maxReplicas: 60
  metrics:
    - type: Resource
      resource: { name: cpu,
        target: { type: Utilization, averageUtilization: 60 } }
  behavior:
    scaleDown: { stabilizationWindowSeconds: 300 }
---
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata: { name: image-search }
spec:
  minAvailable: "80%"
  selector: { matchLabels: { app: image-search } }''', marks=[(12, '60', 'requests に対する使用率です。requests がないと計算できません。'), (14, '300', '5 分間の最大の値を使って減らし、増減のくり返しを防ぎます。'), (20, '80%', 'ノードを減らすときも、Pod の 80% は動かし続けます。')], d='''し 必要な Pod の数は「今の数 × 今の値 ÷ 目標値」を切り上げた数です。20 個で使用率が 90% なら、30 個になります。
し HPA は、既定で 15 秒ごとに計算します。目標値との差が 10% 以内なら、Pod の数を変えません。
ほ VPA（Vertical Pod Autoscaler）は、Pod の数ではなく `requests` の値を調整します。同じ CPU のメトリクスで、HPA と併用しません。
注 PodDisruptionBudget が守るのは、ノードの入れ替えなどの計画的な停止です。ノードの障害による停止は防げません。'''),
 table=dict(title='コンテナの実行環境を、|AWS が管理する範囲|で選ぶ', cols=['実行環境', '増減を設定する対象', 'AWS が管理する範囲'], rows=[('ECS と Fargate', 'タスク', 'サーバーのすべて'), ('ECS マネージドインスタンス', 'タスク', 'EC2 の起動・更新・終了'), ('ECS と EC2', 'タスクと EC2', 'ECS のコントロールプレーン'), ('EKS Auto Mode', 'Pod', 'ノードの追加・更新・削除'), ('EKS と Karpenter', 'Pod とノードの条件', 'EKS のコントロールプレーン')], hi=3, d='''し ECS マネージドインスタンスでは、GPU などのインスタンスタイプの条件を指定できます。EC2 の起動とパッチの適用は、AWS が行います。
ほ EKS でも Fargate を使えます。Pod ごとに専用の実行環境が割り当てられますが、DaemonSet は使えません。
試 「既存の Kubernetes のマニフェストを使う」→ EKS、「Kubernetes は不要で、運用の負担を最も少なくする」→ ECS と Fargate です。
注 EKS Auto Mode では、EC2 の料金に加えて、Auto Mode が管理するインスタンスの料金がかかります。'''),
 quiz=[('Amazon EKS で負荷が増えると、Pod が Pending になり、イベントに「Insufficient cpu」と表示される。Pod には requests を設定している。ノードの種類の選択と OS の更新も AWS に管理させたい。どうするか。', [('EKS Auto Mode を有効にし、ノードの追加と更新を AWS に管理させる', '配置できない Pod に合うノードを自動で追加し、OS の更新も AWS が行います。'), ('HPA の maxReplicas を増やす', 'Pod の数だけが増えます。ノードの CPU が足りないので、Pending の Pod も増えます。'), ('Cluster Autoscaler をインストールし、マネージド型ノードグループを増やす', 'ノードは増えますが、種類の選択と更新の開始は利用者が行います。'), ('Vertical Pod Autoscaler で、requests の値を増やす', '1 つの Pod に必要な CPU が増え、さらに配置しにくくなります。')], 'Pending の Pod は、ノードを自動で追加して解決します。'), ('CPU 使用率 60% を目標に HPA を設定したが、負荷が増えても Pod が増えない。kubectl get hpa の TARGETS の列には、使用率ではなく「unknown」と表示される。原因はどれか。', [('Metrics Server がないか、コンテナの requests に CPU を設定していない', '使用率の計算には、Metrics Server の使用量と requests の両方が必要です。'), ('ノードに空きがなく、新しい Pod を配置できない', 'その場合は、使用率が表示され、増えた Pod が Pending になります。'), ('stabilizationWindowSeconds を、減らす側だけ 300 秒にしている', '減らすときに待つ時間です。使用率の計算には影響しません。'), ('PodDisruptionBudget の minAvailable を、80% にしている', '計画的な停止で残す割合です。使用率の計算と Pod の追加には影響しません。')], 'HPA の使用率は、Metrics Server と requests から計算します。')]),

dict(skill='3.2.4',
 t='|レイテンシーに基づくルーティング|で、海外の応答を速くする',
 wrong='海外のリクエストも東京で処理する',
 right='お客様に近いリージョンで処理する',
 need='海外のお客様にも短い時間で応答し、3 つのリージョンに同じバージョンをデプロイしたい',
 cmp='''
 u=users:欧州のお客様 | r=r53:Amazon Route 53／名前解決 | f+=alb:Application Load Balancer／ECS の通販のアプリ
 j=users:日本のお客様 | . | t=alb:Application Load Balancer／ECS の通販のアプリ
 [region フランクフルト] f [region 東京リージョン] t
 - u>r; j>r; r>t bad 1.8 秒
 + u>r; j>r; r>f 0.35 秒; r>t''',
 prob='海外の通販を始めたが、欧州からの応答に 1.8 秒かかり、買い物の途中で 41% のお客様が離脱した',
 key='「世界のお客様への応答を速くする」→ 静的な内容は CloudFront、動的な処理は複数リージョンとレイテンシーに基づくルーティング',
 kw=('TCP や UDP のアプリを、固定の IP アドレスで世界に公開する', 'AWS Global Accelerator', 'DNS のキャッシュの影響を受けずに、リージョンを切り替える'),
 d='''場 年末のセールは、10 倍の負荷でも 0.4 秒で応答できました。次に、欧州と北米のお客様に向けた、海外の通販を始めました。
場 しかし、欧州からの表示に 1.8 秒かかります。東京との往復に 230 ミリ秒かかり、1 つの画面で何度も往復していました。
し フランクフルトとバージニア北部にも、通販のアプリとデータを配置します。欧州からの応答は 0.35 秒になりました。
し レイテンシーレコードは、同じ名前でリージョンごとに作成します。Route 53 は、応答までの時間が最も短いリージョンを返します。
ほ 位置情報ルーティングは、お客様の国や大陸で接続先を決めます。国ごとに表示や処理する場所を変える場合に使います。
試 「遅いのは画像だけ」→ リージョンを増やさず、CloudFront で解決します。''',
 fig=dict(title='|3 つのリージョン|で処理し、1 リージョンずつデプロイする', g='''
 u=users:欧州のお客様 | c=cloudfront:Amazon CloudFront／静的な内容 | a1=ecs:Amazon ECS／ALB と通販のアプリ | d1=dynamodb:DynamoDB グローバルテーブル／商品とカート
 . | r=r53:Amazon Route 53／レイテンシーレコード | a2=ecs:Amazon ECS／ALB と通販のアプリ | d2=dynamodb:DynamoDB グローバルテーブル／商品とカート
 . | p=codepipeline:AWS CodePipeline／順番にデプロイ | a3=ecs:Amazon ECS／ALB と通販のアプリ | d3=dynamodb:DynamoDB グローバルテーブル／商品とカート
 [region フランクフルトリージョン] a1 d1 [region バージニア北部リージョン] a2 d2 [region 東京リージョン] a3 d3
 u>c 1; c>r 2 dash; c>a1 3; a1>d1; a2>d2; a3>d3; d1>d2 4 dash 複製; d2>d3 dash; p>a3 5 dash; p>a2 dash; p>a1 dash''', steps=['画像などの静的な内容は、CloudFront がお客様に近いエッジロケーションから返します。', '動的なリクエストでは、CloudFront がオリジンの名前を Route 53 に問い合わせます。', '最も速いフランクフルトの ALB にリクエストが届き、ECS が処理します。', '商品の表示用のコピーとカートは、グローバルテーブルで 3 つのリージョンに複製します。', 'CodePipeline が、フランクフルト・バージニア北部・東京の順に、確認しながらデプロイします。'], d='''し ALB を指すレイテンシーレコードで「ターゲットの正常性の評価」を有効にすると、異常なリージョンを返しません。
し グローバルテーブルは、どのリージョンでも書き込めます。既定では、同じ項目を同時に更新すると、最後の書き込みが残ります。
ほ Aurora Global Database の書き込みは、プライマリの東京で処理します。海外のリージョンで速くなるのは、読み取りだけです。
試 「EU のお客様の個人情報を、EU の外に保存しない」→ グローバルテーブルに入れず、フランクフルトだけの表に保存します。
注 使えるリージョンを SCP で制限している組織では、許可するリージョンに、フランクフルトとバージニア北部を追加します。'''),
 code=dict(title='同じスタックを、|1 リージョンずつ|デプロイする', sec='TypeScript ・ AWS CDK', cap='CDK Pipelines で、メトリクスを確認しながら、順番にデプロイするコード', lang='typescript', src='''// お客様の少ないリージョンから、順番にデプロイする
const regions = ["eu-central-1", "us-east-1", "ap-northeast-1"];

for (const region of regions) {
  const stage = new ShopStage(this, `prod-${region}`, {
    env: { account: PROD, region },
    imageDigest: props.imageDigest,
    latencyRecord: true,
  });
  pipeline.addStage(stage, {
    post: [new ShellStep(`check-${region}`, {
      commands: [`./bin/check-slo.sh ${region} 30m`],
    })],
  });
}''', marks=[(2, 'eu-central-1', '始めたばかりのフランクフルトを最初にし、誤りの影響を小さくします。'), (7, 'imageDigest', '3 つのリージョンで同じイメージを使います。ビルドは 1 回だけです。'), (12, '30m', '30 分間のエラー率と応答時間を確認してから、次のリージョンに進みます。')], d='''し `pipeline.addStage` で追加したステージは、順番に実行されます。並列に実行するときは、`addWave` で 1 つのウェーブにまとめます。
し `post` の確認が失敗すると、パイプラインが止まります。次のリージョンには、前のバージョンが残ります。
ほ イメージは、ECR のクロスリージョンレプリケーションで、各リージョンのリポジトリに複製します。ダイジェストは変わりません。
注 新しいリージョンにデプロイする前に、そのリージョンで CDK のブートストラップを実行します。'''),
 table=dict(title='海外展開の課題ごとに、|使うサービス|を選ぶ', cols=['課題', '使うサービス', '注意'], rows=[('画像などの表示が遅い', 'CloudFront', 'TTL の設計が必要'), ('接続の確立が遅い', 'Global Accelerator・CloudFront', '処理する場所は変わらない'), ('アプリとの往復が多い', '複数リージョンと Route 53', '同じバージョンに保つ'), ('データの読み取りが遅い', 'グローバルテーブル・Aurora Global Database', '複製の遅れがある'), ('国の規制で、処理する場所が決まる', 'Route 53 の位置情報ルーティング', 'データの複製の範囲も分ける')], hi=2, d='''し Global Accelerator は、2 つの固定の IP アドレスで受け付け、AWS のネットワークを通って、近い正常なエンドポイントに送ります。
し Aurora Global Database の複製の遅れは、通常 1 秒未満です。
ほ DNS の回答は、TTL の間キャッシュされます。切り替えをすぐに反映したいときは、Route 53 より Global Accelerator が向きます。
試 「新しいリージョンに、リクエストの 10% だけを送りたい」→ 加重ルーティングか、Global Accelerator のトラフィックダイヤルです。'''),
 quiz=[('東京・フランクフルト・バージニア北部で、同じ API を ALB で公開している。お客様を最も応答の速いリージョンに接続し、障害が起きたリージョンは自動で外したい。どうするか。', [('Route 53 のレイテンシーレコードを作成し、ターゲットの正常性の評価を有効にする', '最も速いリージョンを返し、異常なリージョンは回答から外します。'), ('Route 53 の位置情報レコードを、大陸ごとに作成する', '国や大陸で決まるので、最も応答の速いリージョンとは限りません。'), ('Route 53 の加重レコードを、同じ重みで 3 つ作成する', '3 分の 1 ずつ振り分けるので、遠いリージョンにも接続します。'), ('CloudFront のオリジンに東京の ALB だけを設定し、エッジで接続を受け付ける', '接続の確立は速くなりますが、東京までの往復が残ります。障害でも切り替わりません。')], '最も速いリージョンへの接続は、レイテンシーに基づくルーティングです。'), ('1 つのパイプラインが、3 つのリージョンの注文の API に、並列でデプロイする。設定の誤りで、すべてのリージョンの注文が止まった。次から影響を小さくするには、どうするか。', [('リージョンごとにステージを分け、アラームを確認してから次に進む', '誤りの影響は、最初のリージョンだけで止まります。'), ('デプロイの前に、手動承認のアクションを 1 つ追加する', '承認の後は 3 つのリージョンに同時に進むので、影響の範囲は変わりません。'), ('各リージョンのデプロイを、ローリング更新に変更する', 'タスクは順に入れ替わりますが、3 つのリージョンで同時に進みます。'), ('Route 53 のヘルスチェックで、異常なリージョンを外す', '3 つのリージョンが同時に止まるので、接続できるリージョンが残りません。')], '複数リージョンへのデプロイは、1 リージョンずつ進めます。')])]
SERVICES = [('asg', 'Amazon EC2 Auto Scaling', 'スケジュール・予測・ターゲット追跡で、EC2 の台数を増減する'),
 ('autoscaling', 'Application Auto Scaling', '1 タスクあたりの件数で、ECS のタスク数を増減する'),
 ('eks', 'Amazon EKS', 'HPA で Pod を、EKS Auto Mode でノードを増減する'),
 ('lambda', 'AWS Lambda', '関数ごとに同時実行数を予約する'),
 ('sqs', 'Amazon SQS', '処理ごとのキューで、急な増加と停止の影響を防ぐ'),
 ('elasticache', 'Amazon ElastiCache', '商品の問い合わせの結果を、メモリから返す'),
 ('cloudfront', 'Amazon CloudFront', '全員に同じ画面を、お客様に近い場所から返す'),
 ('r53', 'Amazon Route 53', '最も応答の速いリージョンに接続する')]
SOURCES = ['https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-autoscaling-queue.html|Amazon ECS：キューのバックログに基づくスケーリング',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/predictive-scaling-policy-overview.html|EC2 Auto Scaling：予測スケーリングの仕組み',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html|EC2 Auto Scaling：ウォームプール',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/target-tracking-faster-auto-scaling.html|Amazon ECS：高解像度メトリクスによるスケーリング',
 'https://docs.aws.amazon.com/eks/latest/userguide/automode.html|Amazon EKS：EKS Auto Mode',
 'https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html|AWS Lambda：SQS のイベントソースマッピングのスケーリング',
 'https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html|Amazon ElastiCache：キャッシュ戦略',
 'https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html|Amazon SNS：SQS キューへのファンアウト',
 'https://aws.amazon.com/blogs/networking-and-content-delivery/latency-based-routing-leveraging-amazon-cloudfront-for-a-multi-region-active-active-architecture/|AWS ブログ：CloudFront とレイテンシーに基づくルーティング']
