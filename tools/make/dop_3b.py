# -*- coding: utf-8 -*-
"""DOP-C02 分野3 その2（タスク 3.2：ビジネスの要件を満たす拡張性）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-3b', task='3.2', title='拡張性', part_title='分野3 その2', task_ja='ビジネスの要件を満たす、拡張できるソリューションを実装する',
 hero=('10 倍の注文を、', 'いつもの速さで'), hero_sub='EC2 Auto Scaling・Amazon ECS・Amazon EKS・AWS Lambda・Amazon SQS・Amazon ElastiCache・Amazon CloudFront',
 intro='AZ が止まっても、注文は続くようになりました。次は、量の変化です。みなと商店グループの年末のセールでは、いつもの 10 倍の注文が 5 分で押し寄せます。このデッキでは、指標の選び方、先回りの増やし方、キャッシュ、疎結合、サーバーレス、コンテナ、世界への展開を扱います。',
 how_title='拡張は、|測る・増やす・減らす|の順に考える',
 how=[('1. 詰まりを測る', 'blue', 'cloudwatch:指標|1 台あたり -> ci-search:詰まり|どこか', ['増やすと下がる指標を選びます。', '先に詰まる部品を見つけます。', '下流の限界も確かめます。']),
      ('2. 増やす', 'purple', 'autoscaling:自動で|台数 -> sqs:ためる|波をならす', ['決まった波には、先回りします。', '急な波は、キューで受けます。', '起動の時間を短くします。']),
      ('3. 仕事を減らす', 'green', 'cloudfront:キャッシュ|入口 -> elasticache:キャッシュ|DB の前', ['同じ答えは、作り直しません。', '利用者の近くで返します。', '待たせてよい処理は、後に回します。'])],
 how_note='「スケーリングの問題」では、台数を増やす前に、どこが詰まっているかを読み取ります。データベースの接続の数や、外部の API の制限が原因なら、アプリの台数を増やすほど悪くなります。',
 goal='10 倍の波を、遅れ 0.4 秒で受ける', back='7 の間違いを直した構成',
 zones=[('入口', 'blue', 1, ['③cloudfront:CloudFront|9 割を返す', '⑤apigw:API Gateway|量の制限', '⑦r53:Route 53|近い国へ']),
        ('処理', 'purple', 1, ['②asg:EC2|先回りで増やす', '⑤lambda:Lambda|同時の数を制限', '⑥ecs:ECS・EKS|20 秒ごとに判断']),
        ('後ろ', 'green', 1, ['③elasticache:キャッシュ|DB の前', '④sqs:SQS|波をならす', '①ecs:ワーカー|待ちの数で増減'])],
 links=['a>d', 'b>e', 'd>g', 'e>h'],
 goal_note='みなと商店グループのセールの日の完成図です。左から、入口、処理、後ろのしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('台数の前に、', '詰まりを見る'),
 rules=[('増やすと下がる指標で動かす', '1 台あたりの仕事の量が、よい目安になる'), ('下流の限界を超えない', '同時の数に上限を付け、残りはキューで待たせる'), ('増やすより先に、仕事を減らす', 'キャッシュは、台数より速く効く')],
 next='次は「分野3 その3・自動の復旧」（タスク 3.3）',
 terms={'ターゲット追跡': '指標を目標の値に保つように、台数を自動で変える方式', '予測スケーリング': '過去の波を学んで、先に台数を増やす方式', 'ウォームプール': '初期化を済ませて待たせておく、EC2 の集まり', 'バックログ': 'まだ処理していない仕事の量', '疎結合': '片方が遅れても止まっても、もう片方に影響しにくいつながり方', '同時実行数': '同じ時に動いている、Lambda の実行の数', 'スロットリング': '決めた量を超えた要求を、断ること', 'HPA': 'Kubernetes で、Pod の数を自動で変えるしくみ', 'NodePool': 'Karpenter と EKS Auto Mode で、使えるノードの条件を決める設定', 'ホットキー': '要求が集中する、キャッシュやデータベースの 1 つのキー'})
CASES = [
dict(skill='3.2.K1 3.2.1', wrong='何でも CPU で増やす', right='仕事の量に比例する指標を使う',
 need='処理が遅れる前にワーカーを増やし、仕事がなくなれば減らしたい',
 L=[('sqs', '待ち 18 万件', ''), ('ecs', 'ワーカー', 'CPU 22%'), ('ci-warn', '増えない', '')], Lc=['外部の応答を待つだけ', '遅れは 3 時間'],
 R=[('sqs', '待ち', ''), ('cloudwatch', '① 1 台あたりの待ち', '目標 100 件'), ('ecs', '4 → 80', '')], Rc=['遅れは 2 分', '夜は 2 台'],
 prob='伝票のワーカーは外部の応答を待つので CPU が 22% のままで、18 万件がたまっても、台数が増えなかった',
 key='「キューの処理が遅れる」→ 1 台あたりのバックログ（待ちの数 ÷ 動いている数）でターゲット追跡',
 kw=('SQS のワーカーを増減する指標', 'ApproximateNumberOfMessages ÷ タスクの数', 'メモリの指標は、減っても下がらないアプリに向かない'),
 story='セールの日、注文は受けられましたが、伝票の印刷が 3 時間遅れました。キューには 18 万件がたまっているのに、ワーカーは 4 台のままです。伝票の会社の API を待つだけなので、CPU は 22% しか使っていませんでした。',
 fig=dict(title='|1 台あたりの待ち|で、数を決める',
  groups=[('n', '判断', 1, 0, 3, 0), ('vpc', '処理', 2, 1, 3, 2)],
  nodes=dict(o=('ecs', '注文', '', 0, 1), q=('sqs', 'キュー', '待ちの数', 1, 1), w=('ecs', 'ワーカー', '2〜80', 2, 1), x=('ci-tool', '伝票の会社', '毎秒 50 件まで', 4, 1), m=('cloudwatch', '計算した指標', '待ち ÷ 台数', 1, 0), a=('autoscaling', '自動の増減', '目標 100', 2, 0), l=('ci-list', '上限 80', '相手の制限から', 3, 0), d=('sqs', '失敗の置き場', '5 回失敗したら', 1, 2), p=('ci-check', '保護', '処理中は消さない', 2, 2), s=('ci-search', 'いちばん古い待ち', 'SLO は 5 分', 0, 0)),
  edges=[('o', 'q', None, ''), ('q', 'm', 1, ''), ('m', 'a', 2, ''), ('l', 'a', None, ''), ('a', 'w', 3, ''), ('q', 'w', None, ''), ('w', 'x', 4, ''), ('q', 'd', None, ''), ('w', 'p', 5, ''), ('m', 's', None, 'dash')],
  steps=['待ちの数と、動いているワーカーの数を使います。', '「1 台あたり 100 件」を目標にします。1 件 0.6 秒なら、60 秒で終わる量です。', '待ちが増えれば増やし、なくなれば 2 台まで減らします。', '伝票の会社の制限を超えないように、最大の数を決めます。', '処理の途中のワーカーは、減らす対象から外します。']),
 code=dict(title='|割り算した指標|で増減する', sec='AWS CloudFormation ・ Application Auto Scaling', cap='待ちの数を、動いているタスクの数で割るもの', lang='yaml',
  src='''Policy:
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
                    { Name: ServiceName, Value: slip } ] } } }''', marks=[(7, '100', '1 件にかかる時間と、許せる遅れから決めます。'), (9, '300', '減らすのは、ゆっくりにします。増減をくり返さないためです。'), (12, 'q / t', '指標の計算で割ります。割り算のための関数は、要りません。')]),
 table=dict(title='増減の指標を、|仕事の種類|で選ぶ', cols=['仕事', '向く指標', '向かない指標'], rows=[('計算が重い Web', 'CPU', '要求の合計'), ('待ちが多い Web', '1 台あたりの要求の数（ALB）', 'CPU'), ('キューの処理', '1 台あたりのバックログ', '待ちの合計'), ('接続を保つサーバー', '1 台あたりの接続の数', 'CPU'), ('Lambda の同時実行', 'プロビジョニングの使用率', '実行の合計')], hi=2),
 quiz=[('SQS のメッセージを処理する EC2 の Auto Scaling グループがある。処理は外部の API を待つ時間が長い。待ちが増えると、すぐに台数を増やしたい。どの指標を使うか。',
  [('待ちの数を、動いている台数で割った値で、ターゲット追跡にする', '台数を増やすと下がるので、必要な数が決まります。'), ('CPU の平均の使用率', '待つ時間が長い処理では、上がりません。'), ('待ちの数の合計を、そのまま目標の値にする', '台数と比例しないので、増やす数を決められません。'), ('ネットワークの受信の量', '仕事の量と、比例するとは限りません。')]),
  ('要求の合計（RequestCount）を指標に、目標 1,000 でターゲット追跡にした。昼に台数が最大まで増え続け、夜も減らない。CPU は 8% である。原因はどれか。',
  [('台数を増やしても合計は下がらないので、目標に届くまで増え続ける', '1 台あたりの数（ALBRequestCountPerTarget）を使います。'), ('クールダウンが短い', '短くても、目標に届けば止まります。'), ('ヘルスチェックの猶予が長い', '増え続ける原因にはなりません。'), ('最小の台数が小さい', '最大まで増えることとは、関係しません。')])]),

dict(skill='3.2.2', wrong='波が来てから増やす', right='先回りし、起動も短くする',
 need='毎日の決まった波と、日時の分かるセールで、最初の 1 分から応答を速く保ちたい',
 L=[('ec2', '起動 7 分', ''), ('autoscaling', '反応だけ', ''), ('ci-warn', '最初の 9 分', '失敗 18%')], Lc=['開始の瞬間が一番多い', '終わると余る'],
 R=[('autoscaling', '② 予測・予定', '前に増やす'), ('asg', '待機の台', '40 秒'), ('ci-check', '波に間に合う', '')], Rc=['失敗 0.1%', '余りは 1 時間だけ'],
 prob='セールの開始の瞬間に 10 倍の要求が来たが、EC2 の起動と初期化に 7 分かかり、最初の 9 分は 18% が失敗した',
 key='「くり返す波」→ 予測スケーリング。「日時の決まった波」→ スケジュール。「起動が遅い」→ ウォームプール・AMI',
 kw=('毎日同じ時間に増える。起動の初期化が長い', '予測スケーリング ＋ ウォームプール', '残りの急な変化は、ターゲット追跡に任せる'),
 story='ワーカーは、待ちの数で増えるようになりました。セールの反省会では、入口の Web も話題になりました。グラフを見ると、開始の瞬間に 10 倍になり、台数が追いついたのは 9 分後です。セールの日時は、1 か月前から決まっていたのにです。',
 fig=dict(title='|予定・予測・反応|を重ねる',
  groups=[('n', '増やす合図', 0, 0, 0, 2), ('vpc', 'Web の Auto Scaling グループ', 1, 0, 3, 2)],
  nodes=dict(s=('eventbridge', '予定', 'セールの 30 分前', 0, 0), p=('ci-search', '予測', '毎日の波', 0, 1), t=('cloudwatch', '反応', 'CPU 50%', 0, 2), g=('asg', '必要な数', 'いちばん大きい値', 1, 1), w=('ec2', '待機の台', '初期化ずみ・停止', 2, 0), i=('imagebuilder', '作り込んだ AMI', '', 2, 2), e=('ec2', '動く台', '12 → 120', 3, 1), a=('alb', 'ALB', '前もって容量を予約', 4, 1), l=('ci-loop', '起動の処理', '準備の完了を待つ', 3, 0), z=('ci-check', '終わったら減らす', '', 3, 2)),
  edges=[('s', 'g', 1, ''), ('p', 'g', None, ''), ('t', 'g', None, ''), ('g', 'e', 2, ''), ('w', 'l', 3, ''), ('l', 'e', None, ''), ('i', 'z', None, 'dash'), ('i', 'g', None, ''), ('e', 'a', 4, ''), ('e', 'z', 5, '')],
  steps=['日時の分かる波は予定で、毎日の波は予測で、先に増やします。', '3 つの合図が求める数のうち、いちばん大きい値になります。', '初期化を済ませて止めておいた台を起こすので、7 分が 40 秒になります。', 'ALB の容量も、大きな波の前に予約しておきます。', '波が過ぎたら、待機の数まで減らします。']),
 code=dict(title='|予定と待機|を設定する', sec='AWS CLI ・ EC2 Auto Scaling', cap='セールの日に先回りし、待機の台を持つもの', lang='bash',
  src='''# 1. セールの 30 分前に、最小の台数を増やす（終わりも決める）
aws autoscaling put-scheduled-update-group-action \\
  --auto-scaling-group-name web --time-zone Asia/Tokyo \\
  --scheduled-action-name sale-start \\
  --start-time 2027-01-02T09:30:00+09:00 --min-size 120
aws autoscaling put-scheduled-update-group-action \\
  --auto-scaling-group-name web --time-zone Asia/Tokyo \\
  --scheduled-action-name sale-end \\
  --start-time 2027-01-02T11:00:00+09:00 --min-size 12

# 2. 初期化ずみの台を、止めて待たせる
aws autoscaling put-warm-pool \\
  --auto-scaling-group-name web --min-size 40 \\
  --pool-state Stopped \\
  --instance-reuse-policy ReuseOnScaleIn=true

# 3. 毎日の波は、予測で増やす
aws autoscaling put-scaling-policy --policy-name daily \\
  --auto-scaling-group-name web \\
  --policy-type PredictiveScaling \\
  --predictive-scaling-configuration file://predict.json''', marks=[(5, 'min-size', '最小を増やすので、ほかの方式がさらに増やすこともできます。'), (14, 'Stopped', '止まっている間は、EBS などの料金だけです。'), (20, 'Predictive', '最初は ForecastOnly で、当たるかを見てから使います。')]),
 table=dict(title='増やし方を、|波の形|で選ぶ', cols=['波の形', '方式', '注意'], rows=[('日時が決まっている', 'スケジュール', '終わりの予定も作る'), ('毎日・毎週くり返す', '予測スケーリング', '2 週間ぶんほどの記録が要る'), ('急で読めない', 'ターゲット追跡', '起動の時間だけ遅れる'), ('段階で大きく変えたい', 'ステップスケーリング', '段の設計が要る'), ('起動が遅い', 'ウォームプール・AMI', '方式と組み合わせる')], hi=1),
 quiz=[('平日の 9 時に、要求が 6 倍になる。EC2 の初期化に 8 分かかり、9 時から 10 分間が遅い。くり返す波に自動で合わせ、費用も抑えたい。どうするか。',
  [('予測スケーリングを使い、残りの変化はターゲット追跡に任せる', '波を学んで先に増やし、外れた分は反応で補います。'), ('最大の台数を、1 日中動かす', '余る時間の費用が増えます。'), ('ターゲット追跡の目標を、10% にする', '反応なので、8 分の遅れが残り、台数も余ります。'), ('クールダウンを、0 秒にする', '起動の時間は、短くなりません。')]),
  ('起動のときに 6 分かけてソフトウェアを入れる EC2 がある。急な波に、1 分以内で台数を増やしたい。待っている間の費用も小さくしたい。どうするか。',
  [('ソフトウェアを入れた台を、停止の状態でウォームプールに置く', '止まっている間は計算の料金がかからず、起動だけで使えます。'), ('最小の台数を、最大と同じにする', '速いですが、ずっと料金がかかります。'), ('ユーザーデータで入れるソフトウェアを増やす', '起動が、さらに遅くなります。'), ('ステップスケーリングに変える', '増やす数の決め方で、初期化の時間は同じです。')])]),

dict(skill='3.2.2', wrong='読み取りも全部 DB に送る', right='キャッシュで仕事を減らす',
 need='同じ商品の情報を何度も読む波で、データベースを増やさずに速く返したい',
 L=[('ecs', 'アプリ 120 台', ''), ('aurora', 'DB', 'CPU 98%'), ('ci-warn', '人気の 1 商品', '')], Lc=['毎秒 9 万回の同じ問い', '注文まで遅い'],
 R=[('cloudfront', '③ 入口', '9 割'), ('elasticache', 'DB の前', '9% 分'), ('aurora', 'DB', 'CPU 31%')], Rc=['応答 0.9 → 0.05 秒', '期限と消し方を決める'],
 prob='人気の商品の画面で、同じ問い合わせが毎秒 9 万回データベースに届き、CPU が 98% になって注文まで遅れた',
 key='「同じ読み取りが集中」→ 全員に同じ答えは CloudFront、問い合わせの結果は ElastiCache、DynamoDB なら DAX',
 kw=('マイクロ秒の読み取り。アプリの変更は小さく。DynamoDB', 'DAX', '期限が同時に切れると、DB に殺到する。期限をばらす'),
 story='Web の台数は、波に間に合うようになりました。ところが次のセールで、今度はデータベースの CPU が 98% になりました。Web が 120 台に増えたぶん、同じ商品への問い合わせも増えたのです。増やすほど、後ろが苦しくなりました。',
 fig=dict(title='|手前で返す|ほど、後ろが楽になる',
  groups=[('vpc', 'VPC', 2, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '毎秒 9 万', 0, 1), c=('cloudfront', 'CloudFront', '9 割を返す', 1, 1), a=('ecs', 'アプリ', '毎秒 9,000', 2, 1), r=('elasticache', 'Valkey', '9 割を返す', 3, 1), d=('aurora', 'Aurora', '毎秒 900', 4, 1), rr=('aurora', '読み取り用', '自動で増減', 4, 0), k=('ci-key', 'キーの設計', '国・言語だけ', 1, 0), t=('ci-loop', '期限をばらす', '60 秒 ± 10', 3, 0), e=('eventbridge', '商品の変更', '', 4, 2), x=('lambda', '古い値を消す', '', 3, 2), i=('ci-tool', '入口の無効化', '', 1, 2)),
  edges=[('u', 'c', 1, ''), ('k', 'c', None, ''), ('c', 'a', None, ''), ('a', 'r', 2, ''), ('t', 'r', None, ''), ('r', 'd', 3, ''), ('d', 'rr', None, ''), ('d', 'e', None, ''), ('e', 'x', 4, ''), ('x', 'i', None, '')],
  steps=['全員に同じ画面は、利用者の近くで返します。', '入口に答えがない問い合わせは、メモリのキャッシュで返します。', 'キャッシュにないときだけ、データベースに聞きます。', '商品が変わったら、イベントで古い値を消します。期限だけに頼りません。']),
 code=dict(title='|ないときだけ|、DB に聞く', sec='Python ・ Valkey（キャッシュアサイド）', cap='期限をばらし、同じ問い合わせを 1 つにまとめるもの', lang='python',
  src='''import json, random, time
import valkey

kv = valkey.Valkey(host=HOST, port=6379, ssl=True)

def get_item(item_id):
    key = f"item:{item_id}"
    hit = kv.get(key)
    if hit:
        return json.loads(hit)

    # 聞きに行くのは 1 人だけ。ほかの人は少し待つ
    if kv.set(f"lock:{key}", "1", nx=True, ex=5):
        row = load_from_db(item_id)
        ttl = 60 + random.randint(-10, 10)
        kv.set(key, json.dumps(row), ex=ttl)
        kv.delete(f"lock:{key}")
        return row

    time.sleep(0.05)
    return get_item(item_id)''', marks=[(8, 'get', '先にキャッシュを見ます。あれば、すぐに返します。'), (13, 'nx=True', '1 人だけが鍵を取れます。期限が切れた瞬間の殺到を防ぎます。'), (15, 'random', '期限をばらし、多くのキーが同時に切れないようにします。')]),
 table=dict(title='キャッシュの場所を、|答えの種類|で選ぶ', cols=['答えの種類', '場所', '古くなったときの直し方'], rows=[('全員に同じ画面・画像', 'CloudFront', '期限・無効化・名前に版'), ('API の同じ答え', 'API Gateway・CloudFront', '期限'), ('問い合わせの結果・セッション', 'ElastiCache（Valkey）', '期限・イベントで削除'), ('DynamoDB の項目', 'DAX', '書き込みも DAX を通す'), ('消えては困る、速いデータ', 'MemoryDB', '正本として使う')], hi=2),
 quiz=[('Aurora の CPU が、同じ商品への読み取りで高い。商品の情報は 1 分古くてもよい。画面は客ごとに違う部分があり、丸ごとは入口で返せない。どうするか。',
  [('ElastiCache を置き、商品の問い合わせの結果を、期限つきで保存する', '同じ問い合わせの結果を、メモリから返せます。'), ('アプリの台数を増やす', 'データベースへの問い合わせが、さらに増えます。'), ('Aurora の保存の容量を増やす', '足りないのは CPU です。'), ('RDS Proxy を置く', '接続はまとめますが、同じ問い合わせの数は減りません。')]),
  ('キャッシュに、毎朝 6 時に 20 万件を、期限 1 時間で入れる。7 時ちょうどに毎日、データベースの負荷が急に上がる。どうするか。',
  [('期限に、キーごとに違う短い時間を足して、切れる時刻をばらす', '同時に切れて、一斉に聞き直すことが原因です。'), ('キャッシュのノードを大きくする', '容量の問題ではありません。'), ('期限を 30 分にする', '6 時半に、同じことが起きます。'), ('全部の期限をなくす', '価格などが、古いままになります。')])]),

dict(skill='3.2.K2', wrong='順番に呼んで全部を待つ', right='受け付けと処理を分ける',
 need='後ろの処理が遅れても止まっても、注文の受け付けだけは続けたい',
 L=[('ecs', '注文', '5 つを順に呼ぶ'), ('ci-warn', 'ポイントが遅い', ''), ('ecs', '全部が待つ', '')], Lc=['応答 6.2 秒', '1 つの失敗で全部失敗'],
 R=[('ecs', '注文', '保存して返す'), ('sns', '④ 出来事を配る', ''), ('sqs', '相手ごとのキュー', '')], Rc=['応答 0.3 秒', '遅れた分は後で'],
 prob='注文の中で在庫・伝票・ポイント・メール・分析を順に呼び、ポイントの遅れだけで注文の 3 割が時間切れになった',
 key='「1 つの出来事を、複数の処理に。互いに影響させない」→ SNS か EventBridge ＋ 相手ごとの SQS',
 kw=('同じメッセージを、複数のシステムで別々に処理', 'SNS のトピック ＋ SQS のキュー（ファンアウト）', '2 回届くことがあるので、処理は冪等に'),
 story='読み取りは軽くなりました。残った遅れは、注文の処理の中にありました。注文のボタンを押すと、5 つの処理を順番に呼びます。その日はポイントの処理だけが遅く、それを待つ注文の 3 割が、時間切れになりました。',
 fig=dict(title='|注文を保存したら|、すぐに返す',
  groups=[('n', '受け付け', 0, 0, 1, 2), ('n', 'それぞれの速さで処理', 3, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '0.3 秒で返る', 0, 0), o=('ecs', '注文', '', 0, 1), d=('dynamodb', '注文の表', '', 1, 1), s=('dynamodb', '変更の流れ', '書き忘れなし', 1, 2), t=('sns', '「注文できた」', '', 2, 1), q1=('sqs', '在庫', '', 3, 0), q2=('sqs', 'ポイント', '遅れても平気', 3, 1), q3=('sqs', 'メール', '', 3, 2), w1=('lambda', '在庫の処理', '', 4, 0), w2=('lambda', 'ポイントの処理', '冪等', 4, 1), w3=('lambda', 'メールの処理', '', 4, 2)),
  edges=[('u', 'o', 1, ''), ('o', 'd', None, ''), ('d', 's', 2, ''), ('s', 't', None, ''), ('t', 'q1', 3, ''), ('t', 'q2', None, ''), ('t', 'q3', None, ''), ('q1', 'w1', 4, ''), ('q2', 'w2', None, ''), ('q3', 'w3', None, '')],
  steps=['注文は、保存したらすぐに返します。', '保存の記録（ストリーム）から出来事を作るので、「保存したのに知らせていない」が起きません。', '同じ出来事を、相手ごとのキューに配ります。', 'それぞれの速さで処理します。止まっている間は、キューにたまるだけです。']),
 code=dict(title='|配って、別々にためる|', sec='AWS CloudFormation ・ Amazon SNS と Amazon SQS', cap='「注文できた」を、ポイントのキューに届けるもの', lang='yaml',
  src='''PointQueue:
  Type: AWS::SQS::Queue
  Properties:
    VisibilityTimeout: 180
    MessageRetentionPeriod: 1209600
    RedrivePolicy:
      { deadLetterTargetArn: !GetAtt PointDlq.Arn,
        maxReceiveCount: 5 }
PointSub:
  Type: AWS::SNS::Subscription
  Properties:
    { TopicArn: !Ref OrderPlaced, Protocol: sqs,
      Endpoint: !GetAtt PointQueue.Arn,
      RawMessageDelivery: true }
    FilterPolicy: { member: [ "true" ] }''', marks=[(4, '180', '関数の時間切れの 6 倍を目安にします。短いと、処理中にもう一度届きます。'), (8, '5', '5 回失敗したら、別の置き場に移します。'), (15, 'member', '会員の注文だけを届けます。相手の関数で捨てなくて済みます。')], note='SNS からの送信を許可する、キューのポリシーは省略しています。'),
 table=dict(title='つなぎ方を、|届け方|で選ぶ', cols=['サービス', '届け方', '向く場面'], rows=[('SQS', '1 つの処理が取り出す', '波をならす・やり直す'), ('SNS', '多くの相手にすぐ配る', 'ファンアウト'), ('EventBridge', '内容で振り分ける', '多くのサービス・別のアカウント'), ('Kinesis Data Streams', '順番に残し、何度も読む', '大量の記録・複数の読み手'), ('Step Functions', '順番と状態を持つ', '取り消しのある手順')], hi=1),
 quiz=[('注文の後に、在庫・配送・分析の 3 つが、同じ内容を別々に処理する。1 つが止まっても、ほかに影響させず、止まった分は後で処理したい。どうするか。',
  [('SNS のトピックから、処理ごとの SQS のキューに配る', 'それぞれのキューにたまるので、止まった処理だけが後で進みます。'), ('1 つの SQS のキューを、3 つの処理で読む', '1 つのメッセージは、1 つの処理にしか渡りません。'), ('注文のアプリから、3 つの API を順に呼ぶ', '1 つの遅れが、全部に広がります。'), ('SNS から 3 つの HTTP の入口に送り、キューは使わない', '再試行の期間を超えて止まると、失われます。')]),
  ('SQS から Lambda で処理すると、ときどき同じ注文のポイントが 2 回付く。関数のタイムアウトは 60 秒、可視性タイムアウトは 30 秒である。どうするか。',
  [('可視性タイムアウトを関数のタイムアウトの 6 倍以上にし、処理を冪等にする', '処理の途中で、もう一度届いていました。標準キューは、少なくとも 1 回の配信です。'), ('メッセージの保持の期間を短くする', '2 回届くことは、防げません。'), ('ショートポーリングにする', '取り出し方の違いで、重複は減りません。'), ('バッチの大きさを 10 にする', '1 回の時間が延び、さらに起きやすくなります。')])]),

dict(skill='3.2.K3 3.2.5', wrong='サーバーレスは無限と考える', right='同時の数と下流を守る',
 need='サーバーを持たずに波を受け、後ろのデータベースと、ほかの関数を守りたい',
 L=[('apigw', 'API', '制限なし'), ('lambda', '同時 3,000', ''), ('rds', '!接続の上限', '')], Lc=['ほかの関数も止まる', '最初の応答 4 秒'],
 R=[('apigw', '⑤ 量の制限', '利用者ごと'), ('lambda', '同時 400', '予約'), ('rdsproxy', 'RDS Proxy', '')], Rc=['決済の関数は別枠', '最初の応答 0.4 秒'],
 prob='クーポンの関数が 3,000 まで同時に動き、データベースの接続を使い切ったうえ、同じアカウントの決済の関数も止まった',
 key='「Lambda が下流を圧迫」→ 予約済み同時実行・SQS の最大の同時実行。「コールドスタート」→ プロビジョニング・SnapStart',
 kw=('1 つの関数が、アカウントの同時実行の枠を使い切る', '予約済み同時実行（上限にもなり、確保にもなる）', '前もって温めるのは、プロビジョニングされた同時実行'),
 story='注文が疎結合になり、新しいクーポンの機能は Lambda で作りました。配信した瞬間に、同時に 3,000 の関数が動き、データベースの接続を使い切りました。さらに、同じアカウントの決済の関数まで、枠がなくて断られました。',
 fig=dict(title='|入口・同時の数・接続|の 3 か所で守る',
  groups=[('acct2', '本番のアカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), g=('apigw', 'API Gateway', '毎秒 2,000 まで', 1, 1), f=('lambda', 'クーポン', '予約 400', 2, 1), p=('rdsproxy', 'RDS Proxy', '接続を使い回す', 3, 1), d=('aurora', 'Aurora', '接続 90', 4, 1), y=('lambda', '決済', '予約 800', 2, 0), pc=('ci-check', '温めておく', '開始前だけ 200', 3, 0), q=('sqs', '配信のキュー', '', 1, 2), w=('lambda', 'メール', 'キューから 50', 2, 2), m=('cloudwatch', '断られた数', '', 3, 2), k=('ci-key', '利用者ごとの枠', '', 1, 0)),
  edges=[('u', 'g', 1, ''), ('k', 'g', None, ''), ('g', 'f', 2, ''), ('f', 'p', 3, ''), ('p', 'd', None, ''), ('y', 'pc', 4, ''), ('g', 'q', None, ''), ('q', 'w', 5, ''), ('w', 'm', None, '')],
  steps=['入口で、全体と利用者ごとの量を制限します。超えた分には 429 を返します。', '関数ごとに枠を予約します。クーポンが増えても、決済の枠は残ります。', '接続をまとめ、データベースの上限を守ります。', '開始の前だけ、初期化ずみの環境を用意します。', 'キューから読む関数は、最大の同時実行を決めます。残りは、キューで待ちます。']),
 code=dict(title='|関数ごとの枠|を決める', sec='AWS SAM ・ サーバーレスのテンプレート', cap='クーポン・決済・メールの、同時の数を分けたもの', lang='yaml',
  src='''Coupon:
  Type: AWS::Serverless::Function
  Properties:
    { Handler: app.coupon, Runtime: python3.14, Timeout: 10,
      MemorySize: 1024, ReservedConcurrentExecutions: 400 }
Pay:
  Type: AWS::Serverless::Function
  Properties:
    { Handler: app.pay, Runtime: python3.14, Timeout: 15,
      MemorySize: 1769, ReservedConcurrentExecutions: 800,
      AutoPublishAlias: live }
    ProvisionedConcurrencyConfig:
      ProvisionedConcurrentExecutions: 50
Mail:
  Type: AWS::Serverless::Function
  Properties:
    { Handler: app.mail, Runtime: python3.14, Timeout: 30 }
    Events:
      Q: { Type: SQS, Properties: { Queue: !GetAtt MailQ.Arn,
        ScalingConfig: { MaximumConcurrency: 50 },
        FunctionResponseTypes: [ ReportBatchItemFailures ] } }''', marks=[(5, '400', 'この関数の上限です。同時に、ほかの関数に使われない枠になります。'), (13, '50', '初期化ずみの環境です。版かエイリアスに付けます。'), (20, 'Maximum', '超えた分はキューに残り、失敗として数えられません。')]),
 table=dict(title='同時の数の設定を、|目的|で選ぶ', cols=['目的', '設定', '超えたとき'], rows=[('上限を決める・枠を守る', '予約済み同時実行', '断られる（429）'), ('最初の応答を速く', 'プロビジョニング・SnapStart', '普通の実行になる'), ('SQS からの量を抑える', '最大の同時実行', 'キューで待つ'), ('SQS の処理を速く増やす', 'プロビジョニングモード', '決めた最大まで'), ('API の量を抑える', '使用量プラン・スロットリング', '429 を返す')], hi=0),
 quiz=[('SQS から読む Lambda が、外部の API を呼ぶ。API は、同時に 20 までしか受けない。予約済み同時実行を 20 にすると、断られたメッセージが、デッドレターキューに移ってしまう。どうするか。',
  [('イベントソースマッピングの最大の同時実行を 20 にする', '読み取る量が抑えられ、残りはキューで待ちます。'), ('予約済み同時実行を、1 にする', '断られる数が、さらに増えます。'), ('最大の受信回数を、1 にする', 'もっと早く、デッドレターキューに移ります。'), ('バッチの大きさを、1 にする', '同時に動く数は、抑えられません。')]),
  ('API Gateway の後ろの Lambda（Java）で、朝の最初の要求だけに 5 秒かかる。コードを大きく変えず、追加の費用もできるだけ抑えたい。どうするか。',
  [('SnapStart を有効にして、版を発行する', '初期化ずみの状態の写しから、起動します。'), ('予約済み同時実行を増やす', '枠の確保で、初期化は速くなりません。'), ('タイムアウトを、30 秒にする', '長く待てるだけです。'), ('1 日中、最大の数のプロビジョニングをする', '速くなりますが、費用が大きく増えます。')])]),

dict(skill='3.2.K4 3.2.3', wrong='コンテナだけを増やす', right='Pod とノードを両方で考える',
 need='コンテナのサービスを、波に合わせて数十秒で増やし、置く場所も足りるようにしたい',
 L=[('eks', 'Pod 40 個', ''), ('ci-warn', '22 個が Pending', ''), ('ec2', 'ノード 6 台', '固定')], Lc=['置く場所がない', '要求の値が未設定'],
 R=[('eks', '⑥ HPA', 'Pod'), ('eks', 'Auto Mode', 'ノード'), ('ecs', 'ECS', '20 秒ごと')], Rc=['Pending 40 秒', '夜はノード 3 台'],
 prob='EKS の Pod は 40 個に増えたが、ノードが 6 台のままで 22 個が置けず、画像の検索が 25 分遅れた',
 key='「Pod が Pending」→ ノードの自動の増減（Karpenter・EKS Auto Mode）＋ requests の設定',
 kw=('EKS で、サーバーの管理を減らして増減したい', 'EKS Auto Mode（または Fargate）', 'ECS なら Fargate・Managed Instances'),
 story='Lambda の枠は分けました。画像の検索は、買収した会社の EKS で動いています。セールの日、Pod の数は自動で増えましたが、22 個は「Pending」のままでした。Pod を置くサーバーが足りなかったのです。',
 fig=dict(title='|Pod の数とノードの数|を、別々に決める',
  groups=[('n', 'EKS：画像の検索', 1, 0, 4, 1), ('n', 'ECS：注文', 1, 2, 4, 2)],
  nodes=dict(u=('alb', 'ALB', '', 0, 1), h=('cloudwatch', 'HPA', '1 Pod の要求', 1, 0), p=('eks', 'Pod', '8 → 60', 2, 1), r=('ci-list', 'requests', '実測から', 1, 1), n=('ec2', 'ノード', '3 → 14', 3, 1), k=('eks', 'Auto Mode', '種類を選んで追加', 3, 0), z=('ci-check', 'まとめ直す', '余りを減らす', 4, 1), d=('ci-list', 'PDB・AZ の分散', '同時に消さない', 4, 0), e=('ecs', '20 秒の指標', '', 1, 2), f=('fargate', 'タスク', '12 → 120', 2, 2), c=('fargate', 'Fargate', 'ノードなし', 3, 2), s=('ecr', '小さなイメージ', 'SOCI で速く', 4, 2)),
  edges=[('u', 'r', None, ''), ('h', 'p', 1, ''), ('r', 'p', None, ''), ('p', 'n', 2, ''), ('k', 'n', 3, ''), ('n', 'z', 4, ''), ('d', 'z', None, ''), ('u', 'e', None, ''), ('e', 'f', 5, ''), ('f', 'c', None, ''), ('s', 'c', None, '')],
  steps=['HPA が、1 つの Pod あたりの要求の数を見て、Pod を増やします。', '要る CPU とメモリ（requests）から、置けるかが決まります。', '置けない Pod があると、合う種類のノードを自動で足します。', '空いたら、Pod を寄せてノードを減らします。', 'ECS は、20 秒の指標でタスクを増やします。Fargate なら、ノードは考えません。']),
 code=dict(title='|1 台あたりと、最小の数|を決める', sec='Kubernetes ・ HPA と PodDisruptionBudget', cap='画像の検索の Pod を、CPU で 8〜60 に増減するもの', lang='yaml',
  src='''apiVersion: autoscaling/v2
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
  selector: { matchLabels: { app: image-search } }''', marks=[(12, '60', 'requests に対する割合です。requests がないと、計算できません。'), (14, '300', '減らす前に 5 分待ち、増減をくり返さないようにします。'), (20, '80%', 'ノードを減らすときも、8 割は残します。')]),
 table=dict(title='コンテナの置き場所を、|任せる範囲|で選ぶ', cols=['選択肢', '増減の単位', '任せられること'], rows=[('ECS ＋ Fargate', 'タスク', 'サーバーの全部'), ('ECS Managed Instances', 'タスク', '種類を選びつつ、更新も任せる'), ('ECS ＋ EC2', 'タスクとサーバー', '容量プロバイダーで増減'), ('EKS Auto Mode', 'Pod', 'ノードの追加・更新'), ('EKS ＋ Karpenter', 'Pod', 'ノードの追加（更新は自分）')], hi=3),
 quiz=[('EKS で、波のときに Pod が Pending になる。イベントは「Insufficient cpu」である。ノードの種類の選択と更新も、AWS に任せたい。どうするか。',
  [('EKS Auto Mode を有効にし、Pod の requests を設定する', '置けない Pod に合わせて、ノードを自動で足します。'), ('HPA の最大の数を増やす', '置けない Pod が、さらに増えます。'), ('Pod の requests を消す', '詰め込みすぎて、互いに遅くなります。HPA の割合も計算できません。'), ('ALB のターゲットを増やす', '動いていない Pod は、要求を受けられません。')]),
  ('HPA を設定したが、Pod が増えない。次の表示が出る。何を直すか。',
  [('Metrics Server を入れ、コンテナの requests に CPU を設定する', '使った量と、割合の元になる値の、どちらかがありません。'), ('ノードを増やす', 'Pod を増やす判断が、まだできていません。'), ('最小の数を、0 にする', '判断の材料は、得られないままです。'), ('LoadBalancer の種類を変える', 'HPA の指標とは、関係しません。')], 'TARGETS: <unknown>/60%   REPLICAS: 8')]),

dict(skill='3.2.4', wrong='世界の要求を東京で受ける', right='近くのリージョンで返す',
 need='海外の利用者にも速く返し、同じ版を、安全に複数のリージョンへ出したい',
 L=[('users', '欧州・北米', ''), ('ecs', '東京だけ', ''), ('ci-warn', '応答 1.8 秒', '')], Lc=['往復 230 ミリ秒', '離脱 41%'],
 R=[('r53', '⑦ 近くへ', 'レイテンシー'), ('ecs', '3 リージョン', '同じ版'), ('dynamodb', '近くで読む', '')], Rc=['応答 0.35 秒', '1 リージョンずつ公開'],
 prob='越境の通販を始めたが、欧州からの応答が 1.8 秒かかり、買い物の途中で 41% が離れた',
 key='「世界の利用者の遅れを減らす」→ 静的は CloudFront、動的はレイテンシールーティング ＋ 近くのデータの複製',
 kw=('複数のリージョンのアプリに、いちばん速い所へ案内', 'Route 53 のレイテンシールーティング', '固定の IP・TCP や UDP なら Global Accelerator'),
 story='国内のセールは、10 倍の波でも 0.4 秒で返せるようになりました。社長は次に、欧州と北米での販売を決めました。ところが、欧州からは画面が出るまでに 1.8 秒かかります。1 つの画面で、東京との間を何度も往復していたのです。',
 fig=dict(title='|同じ版を、3 つの場所|に置く',
  groups=[('region', '東京', 2, 0, 4, 0), ('region2', 'フランクフルト', 2, 1, 4, 1), ('region2', 'バージニア北部', 2, 2, 4, 2)],
  nodes=dict(u=('users', '各国の客', '', 0, 1), r=('r53', 'Route 53', '遅れが小さい所', 1, 1), c=('cloudfront', 'CloudFront', '静的・API の入口', 0, 0), p=('codepipeline', 'パイプライン', '1 か所ずつ', 1, 2), a1=('ecs', '注文', '', 2, 0), a2=('ecs', '注文', '', 2, 1), a3=('ecs', '注文', '', 2, 2), d1=('dynamodb', '商品・カート', '', 3, 0), d2=('dynamodb', '同じ表', '', 3, 1), d3=('dynamodb', '同じ表', '', 3, 2), e2=('ecr', 'イメージの写し', '', 4, 1), g=('ci-key', '個人情報', '決めた国の中だけ', 4, 0), m=('cloudwatch', 'リージョンごとの SLO', '', 4, 2)),
  edges=[('u', 'c', None, ''), ('u', 'r', 1, ''), ('r', 'a1', None, ''), ('r', 'a2', 2, ''), ('r', 'a3', None, ''), ('a1', 'd1', None, ''), ('a2', 'd2', 3, ''), ('a3', 'd3', None, ''), ('d1', 'g', 4, ''), ('p', 'a3', 5, ''), ('d3', 'm', None, '')],
  steps=['画像などは、CloudFront が近くで返します。', '動く部分は、いちばん遅れの小さいリージョンに案内します。', '商品とカートは、そのリージョンの表で読み書きします。', '個人情報は、置いてよい国を決めます。全部は複製しません。', '公開は 1 つのリージョンずつ進め、指標が悪ければ止めます。']),
 code=dict(title='|リージョンごとの段階|で配る', sec='AWS CDK ・ TypeScript', cap='同じスタックを 3 か所に、順番に出すもの', lang='typescript',
  src='''const waves = [
  ["eu-central-1"],                     // 量の少ない所から
  ["us-east-1"],
  ["ap-northeast-1"],
];

for (const [i, regions] of waves.entries()) {
  const wave = pipeline.addWave(`wave-${i + 1}`);
  for (const region of regions) {
    const stage = new ShopStage(this, `prod-${region}`, {
      env: { account: PROD, region },
      imageDigest: props.imageDigest,   // どこでも同じ物
      latencyRecord: true,              // Route 53 に登録
    });
    wave.addStage(stage, {
      post: [new ShellStep("watch", {
        commands: [`./bin/check-slo.sh ${region} 30m`],
      })],
    });
  }
}''', marks=[(2, 'eu-central-1', '影響の小さいリージョンから始めます。'), (12, 'imageDigest', '同じイメージを使います。リージョンごとに作り直しません。'), (17, '30m', '30 分の指標がよければ、次のリージョンに進みます。')]),
 table=dict(title='世界への展開を、|減らしたい遅れ|で選ぶ', cols=['減らしたい遅れ', 'しくみ', '注意'], rows=[('画像・同じ内容', 'CloudFront', '期限の設計'), ('接続までの遅れ', 'Global Accelerator・CloudFront', '処理の場所は変わらない'), ('処理の往復', '複数のリージョン ＋ レイテンシー', '同じ版を保つ'), ('データの読み取り', 'グローバルテーブル・Global Database', '書く場所を決める'), ('国の決まり', '位置情報ルーティング', '複製の範囲も分ける')], hi=2),
 quiz=[('東京・フランクフルト・バージニア北部に、同じ API を置いた。利用者を、いちばん応答の速いリージョンに案内し、止まったリージョンは外したい。どうするか。',
  [('Route 53 のレイテンシーのレコードに、ヘルスチェックを付ける', '遅れの小さい所を答え、止まった所は外します。'), ('シンプルルーティングで、3 つの IP を返す', '近さと関係なく選ばれます。'), ('位置情報ルーティングだけを使う', '国で決まるので、いちばん速いとは限りません。'), ('加重ルーティングで、3 分の 1 ずつにする', '遠いリージョンにも、案内されます。')]),
  ('1 つのパイプラインで、3 つのリージョンに同時にデプロイした。設定の誤りで、世界中の注文が止まった。次から影響を小さくするには、どうするか。',
  [('リージョンごとに段階を分け、指標を確かめてから、次に進む', '誤りは、最初のリージョンだけで止まります。'), ('デプロイを、夜中に行う', 'どこかの国では昼なので、同じことが起きます。'), ('全リージョンのタスクを、2 倍にする', '同じ誤りが、2 倍の数に入ります。'), ('CloudFront のキャッシュの期限を長くする', '注文の処理は、キャッシュできません。')])])]
SERVICES = [('asg', 'EC2 Auto Scaling', '予定・予測・反応・ウォームプール'), ('ecs', 'Amazon ECS', 'タスクの数を、20 秒の指標で増減'), ('eks', 'Amazon EKS', 'HPA と Auto Mode で、Pod とノードを増減'), ('lambda', 'AWS Lambda', '同時の数を、関数ごとに決める'), ('sqs', 'Amazon SQS', '波をならし、やり直す'), ('elasticache', 'Amazon ElastiCache', '同じ問い合わせを、メモリで返す'), ('cloudfront', 'Amazon CloudFront', '利用者の近くで返す'), ('r53', 'Amazon Route 53', '遅れの小さいリージョンに案内')]
SOURCES = [D + x for x in ('autoscaling/ec2/userguide/as-using-sqs-queue.html|EC2 Auto Scaling：SQS に基づく増減', 'autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html|EC2 Auto Scaling：予測スケーリング', 'autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html|EC2 Auto Scaling：ウォームプール', 'AmazonECS/latest/developerguide/target-tracking-faster-auto-scaling.html|ECS：20 秒の指標での増減', 'eks/latest/userguide/automode.html|EKS Auto Mode', 'lambda/latest/dg/lambda-concurrency.html|Lambda：同時実行', 'lambda/latest/dg/services-sqs-scaling.html|Lambda：SQS の増減', 'AmazonElastiCache/latest/dg/Strategies.html|ElastiCache：キャッシュの方法', 'sns/latest/dg/sns-sqs-as-subscriber.html|SNS：SQS へのファンアウト', 'Route53/latest/DeveloperGuide/routing-policy-latency.html|Route 53：レイテンシールーティング')]
