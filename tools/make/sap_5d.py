# -*- coding: utf-8 -*-
"""SAP-C03 分野5 その4（タスク 5.4：運用の自動化）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='sap-5d', task='5.4', title='運用の自動化', part_title='分野5 その4', task_ja='運用の自動化と改善の方法を設計する',
 hero=('人が起きる前に、', '直しておく'), hero_sub='Amazon EC2 Auto Scaling・AWS Systems Manager・Amazon EventBridge・Service Quotas・Amazon SQS・AWS Lambda',
 intro='異常はすぐに見つかるようになりました。最後は、見つけた後の行動です。このデッキでは、足りなくなる前に増やすこと、壊れたものを自動で入れ替えること、直すしくみが被害を広げないようにすることを扱います。みなと商店グループの SAP の物語も、ここで完成します。',
 how_title='運用は、|先に備える・自動で戻す・安全に直す|',
 how=[('1. 先に備える', 'blue', 'cloudwatch:量の予測|上限まで何日か -> asg:増減|来る前に増やす', ['使う量と上限を、いつも比べます。', '負荷の形に合う増やし方を選びます。', 'クォータも、先に上げておきます。']),
      ('2. 自動で戻す', 'purple', 'ci-check:ヘルスチェック|異常を外す -> ci-loop:入れ替え|新しいもの', ['壊れたものは、直さずに入れ替えます。', '失敗した処理は、間隔を空けてやり直します。', 'だめなものは、別の場所に取り分けます。']),
      ('3. 安全に直す', 'green', 'ssm:ランブック|手順をコードに -> ci-warn:制限|数と速さ', ['手順書を、実行できる形にします。', '一度に直す数と、回数を制限します。', '危ない操作の前には、人が承認します。'])],
 how_note='「予測できる」なら予定か予測のスケーリング、「すぐに合わせる」ならターゲット追跡です。「一時的な失敗」は間隔を空けた再試行、「続く失敗」はサーキットブレーカーで止めます。',
 goal='人の作業を減らし、安全に直す', back='7 の間違いを直した構成',
 zones=[('負荷と上限', 'blue', 1, ['①cloudwatch:量の予測|クォータの監視', '③asg:自動の増減|予測と追跡', '②ci-warn:流れの制限|過負荷を防ぐ']),
        ('アプリ', 'purple', 1, ['④ecs:自動の入れ替え|ヘルスチェック', '⑤sqs:失敗した処理|再試行と取り分け', '②ci-branch:サーキットブレーカー|遅い相手を切る']),
        ('運用アカウント', 'green', 1, ['⑦eventbridge:対応の開始|イベントから', '⑥ssm:パッチ|少しずつ', '⑦ssm:ランブック|承認と記録'])],
 links=['b>d', 'c>f', 'd>g', 'e>i'],
 goal_note='みなと商店グループの運用の自動化の完成図です。左から、負荷と上限、アプリ、運用アカウントです。番号は、このあとのケースの番号と同じです。',
 closing=('先に備えて、', '安全に直す'),
 rules=[('増やす前に、上限を確かめる', 'クォータ・IP アドレス・接続の数も、一緒に見る'), ('直すより、入れ替える', '正常かを正しく調べ、異常なものは作り直す'), ('自動の修復にも、止める条件を付ける', '数・速さ・承認で、被害が広がるのを防ぐ')],
 next='SAP-C03 の全 5 分野が終わりました。索引から、苦手なケースに戻って復習してください。',
 terms={'サービスクォータ': 'AWS のアカウントごとに決まっている、使える量の上限', 'ターゲット追跡スケーリング': '目標の値（例：CPU 50%）を保つように、台数を自動で変える方法', '予測スケーリング': '過去の動きから必要な量を予測し、前もって増やす方法', 'ウォームプール': '起動の準備を終えたインスタンスを、止めて待たせておくしくみ', 'サーキットブレーカー': '失敗が続く相手への呼び出しを、しばらく止めるしくみ', 'バルクヘッド': '使う資源を分け、1 つの問題が全体に広がらないようにする設計', 'エクスポネンシャルバックオフ': '再試行の間隔を、1 秒・2 秒・4 秒のように広げる方法', 'ジッター': '再試行の時刻をばらばらにずらすこと', 'べき等': '同じ処理を何度行っても、結果が 1 回と同じになる性質', 'ランブック': '運用の作業の手順。Systems Manager では自動で実行できる', 'デッドレターキュー': '何度も失敗したメッセージを、取り分けておくキュー'})
CASES = [
dict(skill='5.4.1', wrong='止まってから上限を知る', right='上限まで何日かを見る',
 need='年末のセールまでに、クォータ・IP アドレス・接続の数が足りるかを確かめ、先に備えたい',
 L=[('ecs', '負荷が 3 倍', ''), ('ci-warn', '上限', '起動できない'), ('users', '申請', '夜中')], Lc=['上限を誰も見ていない', '承認まで待つ'],
 R=[('cloudwatch', '① 使用率', '80% で知らせる'), ('ci-list', '予測', '3 か月先'), ('ci-check', '先に引き上げ', '')], Rc=['40 アカウント分を一覧', '自動の申請もできる'],
 prob='去年のセールで、Fargate の vCPU の上限に達し、タスクを増やせないまま 70 分、注文の 4 割が失敗した',
 key='「上限に近付いたら知らせる・計画する」→ Service Quotas ＋ CloudWatch アラーム ＋ EventBridge',
 kw=('クォータの使用率を見張り、達する前に引き上げる', 'Service Quotas と CloudWatch アラーム', 'AWS 側の予定と障害は AWS Health'),
 story='監視がそろい、異常には 5 分で気付けるようになりました。年末のセールまで、あと 2 か月です。去年は、負荷が増えたときに Fargate の上限に達しました。監視には「タスクが起動できない」と出ていましたが、その場でできることはありませんでした。',
 fig=dict(title='|使用率・予測・申請|を、毎週くり返す',
  groups=[('acct', '40 のアカウント', 0, 0, 0, 2), ('acct2', '運用アカウント', 1, 0, 4, 2)],
  nodes=dict(q=('ci-list', 'クォータ', '使用率', 0, 0), i=('subnet', 'IP アドレス', 'サブネットの残り', 0, 1), c=('aurora', '接続の数', '', 0, 2), w=('cloudwatch', '1 つの画面', '80% で鳴る', 1, 1), f=('ci-search', '予測', 'セールの 3 倍', 2, 1), a=('ci-check', '引き上げの申請', '自動・手動', 3, 0), l=('ecs', '負荷の試験', '本番の量', 3, 2), h=('health', 'AWS Health', '保守と障害', 1, 0), e=('eventbridge', 'EventBridge', '', 2, 0), o=('ssm', 'OpsItem', '期限と担当', 3, 1), m=('ci-doc', '準備の表', '毎週', 4, 1)),
  edges=[('q', 'w', 1, ''), ('i', 'w', None, ''), ('c', 'w', None, ''), ('w', 'f', 2, ''), ('f', 'a', 3, ''), ('f', 'l', 4, ''), ('f', 'o', None, ''), ('h', 'e', 5, ''), ('o', 'm', None, '')],
  steps=['クォータの使用率だけでなく、IP アドレスの残りと、データベースの接続の数も集めます。', '去年の伸びとセールの計画から、いつ上限に達するかを予測します。', '足りないものは、数週間前に引き上げを申請します。', '本番と同じ量の負荷をかけ、次に詰まる所を見つけます。', 'AWS Health の予定された保守も、同じ流れで担当者に届けます。']),
 code=dict(title='|使用率 80%|で知らせる', sec='Amazon CloudWatch ・ CloudFormation', cap='Fargate の vCPU の使用量を、上限と比べるアラーム', lang='yaml',
  src='''FargateQuotaAlarm:
  Type: AWS::CloudWatch::Alarm
  Properties:
    AlarmName: fargate-vcpu-80
    ComparisonOperator: GreaterThanThreshold
    Threshold: 80
    EvaluationPeriods: 1
    AlarmActions: [ !Ref CapacityTopic ]
    Metrics:
      - { Id: pct, Label: use, Expression: "u/SERVICE_QUOTA(u)*100" }
      - Id: u
        ReturnData: false
        MetricStat:
          Period: 300
          Stat: Maximum
          Metric:
            Namespace: AWS/Usage
            MetricName: ResourceCount
            Dimensions: !Ref FargateVcpuDims
# 引き上げ：aws service-quotas
#   request-service-quota-increase（数日前ではなく数週間前に）''', marks=[(6, '80', '100% になる前に、申請の時間を残します。'), (10, 'SERVICE_QUOTA', '今の上限の値を、自動で読み取る関数です。'), (17, 'AWS/Usage', 'AWS が、使用量を指標として送っています。')]),
 table=dict(title='セールの前に、|詰まりやすい所|を確かめる', cols=['詰まる所', '見る値', '備え'], rows=[('コンテナ・EC2', 'vCPU のクォータ', '引き上げ・キャパシティの予約'), ('Lambda', '同時実行の数', '引き上げ・予約済み同時実行'), ('サブネット', '残りの IP アドレス', 'サブネットの追加・IPv6'), ('データベース', '接続の数・IOPS', 'RDS Proxy・大きさの変更'), ('外の会社の API', '1 秒の回数', 'キューで速さを合わせる'), ('ALB・DynamoDB', '急な増加', '事前のウォームアップ・LCU の予約')], hi=0),
 quiz=[('60 のアカウントで、EC2 と Lambda のクォータの使用率が 80% を超えたら、中央の運用チームに知らせ、必要なら引き上げを申請したい。自作は少なくしたい。どうするか。',
  [('Service Quotas と CloudWatch の使用量の指標でアラームを作り、クロスアカウントで監視アカウントに集める', '上限と使用量の比較が用意されていて、組織の一覧も作れます。'), ('毎月、担当者が 60 のアカウントの画面を確かめる', '急な増加に気付けません。'), ('起動の失敗を CloudTrail で見つけてから申請する', '既に上限に達した後です。'), ('AWS Budgets で、費用が増えたら知らせる', '費用の増加と、クォータの使用率は違います。')]),
  ('負荷の試験で ECS のタスクを 3 倍に増やすと、途中から「IP アドレスが足りない」と起動に失敗した。vCPU のクォータには余裕がある。どう直すか。',
  [('VPC にセカンダリの CIDR と大きなサブネットを足し、サービスで使うようにする', 'awsvpc のタスクは、1 つずつ IP アドレスを使います。'), ('vCPU のクォータを、さらに上げる', '余裕があり、原因ではありません。'), ('タスクのメモリを減らす', '使う IP アドレスの数は変わりません。'), ('セキュリティグループを増やす', 'IP アドレスは増えません。')])]),

dict(skill='5.4.2', wrong='失敗したらすぐにやり直す', right='間隔を空け、続くなら止める',
 need='1 つの部品の遅れや、自動の修復の間違いが、全体に広がらないようにしたい',
 L=[('ecs', 'アプリ', 'すぐに 5 回'), ('ci-warn', '決済の会社', '過負荷'), ('ci-warn', '全体が停止', '')], Lc=['再試行で 6 倍の負荷', 'スレッドが全部待つ'],
 R=[('ecs', '② 間隔を広げる', 'ジッター'), ('ci-branch', 'ブレーカー', '続くなら止める'), ('ci-check', 'ほかは正常', '')], Rc=['回復を待てる', '資源を分けておく'],
 prob='決済の会社が 2 分遅れただけなのに、再試行が 6 倍の負荷になり、通販の全体が 48 分止まった',
 key='「連鎖する障害を防ぐ」→ バックオフとジッター・サーキットブレーカー・バルクヘッド・流量の制限',
 kw=('一時的な失敗でやり直しが集中するのを防ぐ', 'エクスポネンシャルバックオフ ＋ ジッター', '続く失敗は、サーキットブレーカーで止める'),
 story='上限の準備が整いました。負荷の試験をすると、別の弱い所が見つかりました。決済の会社の応答を 2 分だけ遅くしたところ、アプリがすぐに何度もやり直し、決済と関係のない商品の画面まで開かなくなりました。',
 fig=dict(title='|4 つの制限|で、広がりを止める',
  groups=[('acct', '通販アカウント', 1, 0, 3, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), g=('apigw', '流量の制限', '1 秒 2,000 件', 1, 1), a=('ecs', '商品の画面', '専用の資源', 2, 0), o=('ecs', '注文', '専用の資源', 2, 1), b=('ci-branch', 'ブレーカー', '5 回で開く', 3, 1), p=('ci-warn', '決済の会社', '遅い', 4, 1), q=('sqs', '後で決済', 'キュー', 3, 2), t=('ci-loop', '再試行', '1・2・4 秒', 3, 0), r=('ssm', '自動の修復', '1 時間に 2 回まで', 2, 2)),
  edges=[('u', 'g', 1, ''), ('g', 'a', None, ''), ('g', 'o', 2, ''), ('o', 'b', None, ''), ('t', 'b', 3, ''), ('b', 'p', None, 'bad'), ('b', 'q', 4, ''), ('r', 'o', 5, 'dash')],
  steps=['入口で、受け付ける量を制限します。超えた分は、すぐに 429 を返します。', '商品の画面と注文で、使う資源を分けます（バルクヘッド）。片方が詰まっても、もう片方は動きます。', '一時的な失敗は、間隔を広げ、時刻をずらしてやり直します。', '失敗が続けば呼び出しを止め、注文は受けて、決済を後で行います。', '自動の修復にも、回数の上限を付けます。']),
 code=dict(title='|止める・待つ・試す|を、1 つにまとめる', sec='サーキットブレーカーと再試行 ・ Python', cap='続く失敗では呼び出しを止め、30 秒後に 1 回だけ試すもの', lang='python',
  src='''class Breaker:
    def __init__(self, limit=5, wait=30):
        self.limit, self.wait = limit, wait
        self.fails, self.opened = 0, None

    def call(self, fn):
        if self.opened and time.monotonic() - self.opened < self.wait:
            raise ServiceUnavailable("決済は休止中")
        try:
            result = retry(fn)
        except TransientError:
            self.fails += 1
            if self.fails >= self.limit:
                self.opened = time.monotonic()
            raise
        self.fails, self.opened = 0, None
        return result

def pause(n, base=0.2, cap=5):   # retry が n 回目に待つ秒数
    return random.uniform(0, min(cap, base * 2 ** n))''', marks=[(8, 'raise', '待たずにすぐ失敗を返し、スレッドを空けます。'), (13, 'limit', '5 回続けて失敗したら、30 秒止めます。'), (20, 'uniform', '時刻をばらばらにし、一斉のやり直しを防ぎます。')]),
 table=dict(title='守り方を、|起きていること|で選ぶ', cols=['起きていること', '守り方', 'AWS での例'], rows=[('一瞬の失敗', '間隔を空けた再試行', 'AWS SDK の標準・Step Functions の Retry'), ('続く失敗', 'サーキットブレーカー', 'Lambda ＋ DynamoDB・ECS Service Connect'), ('1 人の客の大量の要求', '流量の制限', 'API Gateway・AWS WAF のレートルール'), ('1 つの機能が資源を独占', 'バルクヘッド', 'Lambda の予約済み同時実行・別のサービス'), ('処理が追い付かない', 'キューで受ける', 'SQS'), ('修復が暴走する', '回数と範囲の上限', 'SSM のレート制御・承認')], hi=1),
 quiz=[('Lambda が外の会社の API を呼ぶ。相手が一時的に 503 を返すと、すべての Lambda が同時にやり直し、相手の回復が遅れる。どう直すか。',
  [('再試行の間隔を指数的に広げ、ジッターでずらし、回数の上限も決める', 'やり直しが散らばり、相手が回復する時間ができます。'), ('失敗したら、すぐに 10 回やり直す', '相手の負荷が、さらに増えます。'), ('Lambda のタイムアウトを 30 分に延ばす', '待つ実行が増え、同時実行の枠を使い切ります。'), ('Lambda の同時実行の数を増やす', '相手への負荷が増えます。')]),
  ('1 つの Lambda 関数（画像の変換）への大量のアップロードで、同じアカウントの注文の Lambda まで「同時実行の制限」で失敗した。注文を守るには、どうするか。',
  [('注文の関数に予約済み同時実行を設定し、画像の関数にも上限を付ける', 'アカウントの枠を分け、互いに影響しないようにします。'), ('注文の関数のメモリを増やす', '同時実行の枠は増えません。'), ('画像の関数のタイムアウトを延ばす', '枠を使う時間が、さらに長くなります。'), ('注文の関数の再試行の回数を減らす', '枠が空かないため、失敗が増えます。')])]),

dict(skill='5.4.3', wrong='CPU が 80% になってから増やす', right='負荷の形で増やし方を選ぶ',
 need='毎朝 8 時とセールの急な増加に、遅れずに合わせ、夜は台数を減らしたい',
 L=[('cloudwatch', 'CPU 80%', '5 分後'), ('asg', '1 台ずつ', '起動に 6 分'), ('ci-warn', '8 時の遅れ', '')], Lc=['毎朝 15 分遅い', '減らすのも遅い'],
 R=[('asg', '③ 予測', '7:45 に増やす'), ('asg', 'ターゲット追跡', '細かく合わせる'), ('ci-check', '遅れなし', '')], Rc=['セールは予定で', '夜は 4 台'],
 prob='毎朝 8 時に注文が 5 倍になり、台数が追い付くまでの 15 分間、毎日 2% の注文が失敗していた',
 key='「くり返す負荷の形」→ 予測スケーリング、「目標の値を保つ」→ ターゲット追跡スケーリング',
 kw=('決まった時刻の前に、台数を増やしておきたい', '予測スケーリング・スケジュールスケーリング', '日々の揺れは、ターゲット追跡で合わせる'),
 story='障害は広がらなくなりました。次は、毎日の小さな失敗です。加盟店が 8 時に一斉に注文を入れるため、毎朝 15 分だけ遅くなります。CPU が 80% になってから 1 台ずつ増やす設定で、起動には 6 分かかっていました。',
 fig=dict(title='|予測・予定・追跡|を重ねて使う',
  groups=[('acct', '物流アカウント', 0, 0, 4, 2)],
  nodes=dict(h=('cloudwatch', '14 日の記録', '毎朝 5 倍', 0, 0), p=('asg', '予測', '毎日の形', 1, 0), s=('eventbridge', '予定', 'セールの日', 1, 1), t=('asg', 'ターゲット追跡', '1 台 1,000 件', 1, 2), g=('asg', 'Auto Scaling グループ', '4〜60 台', 2, 1), w=('ec2', 'ウォームプール', '準備済み', 3, 0), l=('alb', 'ALB', '要求の数', 3, 1), q=('sqs', 'バッチの台数', 'キューの長さ', 3, 2), n=('ci-check', '夜は 4 台', 'ゆっくり減らす', 4, 1)),
  edges=[('h', 'p', 1, ''), ('p', 'g', None, ''), ('s', 'g', 2, ''), ('t', 'g', 3, ''), ('g', 'w', 4, ''), ('g', 'l', None, ''), ('g', 'q', 5, ''), ('l', 'n', None, '')],
  steps=['過去の記録から、毎朝の増加を予測し、8 時の前に増やします。', 'セールのように初めての予定は、日時を決めて最小の台数を上げます。', '残りの揺れは、1 台あたりの要求の数を保つように、自動で合わせます。', '起動に時間がかかるものは、準備済みの台を止めて待たせます。', 'キューを処理する台は、CPU ではなく、1 台あたりの待ちの件数で増やします。']),
 code=dict(title='|予測と追跡|を、一緒に設定する', sec='Amazon EC2 Auto Scaling ・ CloudFormation', cap='毎朝の形を予測して先に増やし、残りを要求の数で合わせるもの', lang='yaml',
  src='''Predict:
  Type: AWS::AutoScaling::ScalingPolicy
  Properties:
    AutoScalingGroupName: !Ref OrderAsg
    PolicyType: PredictiveScaling
    PredictiveScalingConfiguration:
      Mode: ForecastAndScale
      SchedulingBufferTime: 600
      MetricSpecifications:
        - TargetValue: 50
          PredefinedMetricPairSpecification:
            PredefinedMetricType: ASGCPUUtilization
Track:
  Type: AWS::AutoScaling::ScalingPolicy
  Properties:
    AutoScalingGroupName: !Ref OrderAsg
    PolicyType: TargetTrackingScaling
    TargetTrackingConfiguration:
      TargetValue: 1000
      PredefinedMetricSpecification: { ResourceLabel: !Ref AlbLabel,
        PredefinedMetricType: ALBRequestCountPerTarget }''', marks=[(7, 'ForecastAndScale', '最初は ForecastOnly で、予測が合うかを確かめます。'), (8, '600', '必要な時刻の 10 分前に、起動を始めます。'), (21, 'RequestCount', 'CPU より早く、負荷の増加が表れます。')]),
 table=dict(title='増やし方を、|負荷の形|で選ぶ', cols=['負荷の形', '選ぶもの'], rows=[('毎日・毎週くり返す', '予測スケーリング'), ('日時が決まった催し', 'スケジュールスケーリング'), ('なだらかに変わる', 'ターゲット追跡スケーリング'), ('急に大きく増える', 'ステップスケーリング・ウォームプール'), ('キューにたまる処理', '1 台あたりの待ちの件数で追跡'), ('Kubernetes のポッドとノード', 'HPA・KEDA ＋ Karpenter')], hi=0),
 quiz=[('EC2 の Auto Scaling グループが、平日の 9 時に毎日同じように負荷が増える。インスタンスの準備に 8 分かかり、毎朝遅れが出る。過剰な台数は持ちたくない。どうするか。',
  [('予測スケーリングを有効にし、起動の準備の時間を考えて前もって増やす。日中の揺れはターゲット追跡で合わせる', 'くり返す形を学び、必要な時刻の前に起動します。'), ('CPU のしきい値を 80% から 70% に下げる', '少し早くなっても、8 分の準備には間に合いません。'), ('最小の台数を、いつも最大と同じにする', '遅れはなくなりますが、費用が高くなります。'), ('クールダウンの時間を延ばす', '次の増加が、さらに遅くなります。')]),
  ('SQS を処理する ECS のサービスを、CPU 60% のターゲット追跡で増減している。待ちが 20 万件あるのに、CPU は 25% でタスクが増えない。処理は、外の API の応答を待つ時間がほとんどである。どう直すか。',
  [('1 タスクあたりの待ちの件数を指標にして、ターゲット追跡を行う', '待つ時間が長い処理では、CPU は忙しさを表しません。'), ('CPU の目標を 90% に上げる', 'ますます増えません。'), ('タスクの CPU を 2 倍にする', '使用率がさらに下がり、増えません。'), ('SQS の可視性タイムアウトを短くする', '同じメッセージが重なって処理されます。')])]),

dict(skill='5.4.4', wrong='人が夜中に再起動する', right='異常なものを自動で入れ替える',
 need='応答しなくなったサーバーやコンテナを、人を起こさずに数分で正常に戻したい',
 L=[('ec2', '固まったアプリ', ''), ('ci-check', 'EC2 の確認', '「正常」'), ('users', '夜中の再起動', '月 11 回')], Lc=['アプリの異常が見えない', '原因の記録も消える'],
 R=[('alb', '④ ヘルスチェック', '/health'), ('asg', '入れ替え', '3 分'), ('ci-doc', '記録を保存', '')], Rc=['誰も起きない', '後で原因を調べられる'],
 prob='アプリが固まっても EC2 の確認は「正常」のままで、当番が月に 11 回、夜中に再起動していた',
 key='「異常なものを自動で置き換える」→ ELB のヘルスチェックを Auto Scaling・ECS で使う',
 kw=('アプリの応答がない EC2 を、自動で入れ替える', 'Auto Scaling の ELB ヘルスチェック', 'EC2 の確認だけでは、アプリの異常は分からない'),
 story='台数は、負荷に合わせて増減するようになりました。それでも当番は、月に 11 回、夜中に起こされています。発注のアプリがときどき固まり、再起動すると直るためです。Auto Scaling はありますが、「正常」と判断していました。',
 fig=dict(title='|外して、残して、入れ替える|',
  groups=[('acct', '物流アカウント', 0, 0, 4, 2)],
  nodes=dict(l=('alb', 'ALB', '10 秒ごと', 0, 1), a=('ec2', '正常な台', '', 1, 0), b=('ec2', '固まった台', '3 回失敗', 1, 2), g=('asg', 'Auto Scaling', 'ELB の結果を使う', 2, 1), h=('ci-list', 'ライフサイクルフック', '最大 5 分', 2, 2), s=('s3', '記録', 'ログ・スレッド', 3, 2), n=('ec2', '新しい台', '同じ AMI', 3, 0), w=('ci-warn', '続くとき', '1 時間に 3 台', 3, 1), o=('ci-list', '原因の調査', '翌朝', 4, 2), p=('users', '当番', '', 4, 1)),
  edges=[('l', 'a', None, ''), ('l', 'b', 1, 'bad'), ('b', 'h', 3, ''), ('g', 'h', None, ''), ('h', 's', None, ''), ('g', 'n', 2, ''), ('g', 'w', 5, ''), ('w', 'p', None, ''), ('s', 'o', 4, '')],
  steps=['ALB が、アプリの /health を 10 秒ごとに確かめます。', 'Auto Scaling が ALB の結果を使い、異常な台を新しい台に入れ替えます。', '消す前に、ライフサイクルフックでログと状態を S3 に写します。', '原因は、翌朝に調べます。', '入れ替えが続くときは、別の原因です。このときだけ当番を呼びます。']),
 code=dict(title='|アプリの状態|で判断し、消す前に残す', sec='Amazon EC2 Auto Scaling ・ CloudFormation', cap='ELB のヘルスチェックを使い、終了の前に記録を写すもの', lang='yaml',
  src='''HacchuAsg:
  Type: AWS::AutoScaling::AutoScalingGroup
  Properties:
    MinSize: "4"
    MaxSize: "60"
    VPCZoneIdentifier: !Ref PrivateSubnets3Az
    TargetGroupARNs: [ !Ref HacchuTargets ]
    HealthCheckType: ELB,EBS
    HealthCheckGracePeriod: 180
    LaunchTemplate:
      LaunchTemplateId: !Ref Template
      Version: !GetAtt Template.LatestVersionNumber
    InstanceMaintenancePolicy:
      { MinHealthyPercentage: 100, MaxHealthyPercentage: 120 }
SaveLogs:
  Type: AWS::AutoScaling::LifecycleHook
  Properties:
    AutoScalingGroupName: !Ref HacchuAsg
    LifecycleTransition: autoscaling:EC2_INSTANCE_TERMINATING
    HeartbeatTimeout: 300
    DefaultResult: CONTINUE''', marks=[(8, 'ELB,EBS', 'アプリの応答と、ディスクの異常でも入れ替えます。'), (9, '180', '起動の準備の間は、異常と判断しません。'), (14, '100', '新しい台が正常になってから、古い台を消します。')]),
 table=dict(title='自動の復旧を、|壊れるもの|で選ぶ', cols=['壊れるもの', '見つけ方', '戻し方'], rows=[('EC2 の土台', 'EC2 のステータスチェック', '自動復旧（同じ ID のまま）'), ('EC2 のアプリ', 'ELB のヘルスチェック', 'Auto Scaling で入れ替え'), ('ECS のタスク', 'コンテナ・ELB のヘルスチェック', 'サービスが新しいタスクを起動'), ('Kubernetes のポッド', 'liveness・readiness', '再起動・振り分けから外す'), ('Lambda の処理', '実行の失敗', '再試行・失敗時の送信先'), ('RDS のデータベース', 'RDS の監視', 'Multi-AZ の切り替え')], hi=1),
 quiz=[('ALB の後ろの Auto Scaling グループで、アプリが 500 エラーを返し続ける EC2 が、入れ替えられずに残る。EC2 のステータスチェックは正常である。どう直すか。',
  [('Auto Scaling グループのヘルスチェックに ELB を加え、アプリの状態を返すパスを確かめる', 'ALB が異常と判断した台も、入れ替えの対象になります。'), ('EC2 の自動復旧のアラームを作る', '土台の異常のためのもので、アプリの 500 エラーでは動きません。'), ('ALB のスティッキーセッションを有効にする', '同じ異常な台に、送り続けることになります。'), ('グループの最大の台数を増やす', '異常な台は残ります。')]),
  ('ヘルスチェックの /health でデータベースにも問い合わせるようにした。データベースが 1 分遅くなったとき、全部の台が異常と判断されて入れ替えが始まり、停止が 25 分に延びた。どう直すか。',
  [('入れ替えに使う確認は、その台だけで分かることに絞り、データベースの状態は別の監視で見る', '共通の相手の遅れで台を入れ替えても、直りません。'), ('ヘルスチェックの間隔を 5 秒に短くする', '入れ替えが、さらに早く始まります。'), ('台数を 2 倍にする', '全部が同じように異常と判断されます。'), ('データベースの確認の時間切れを 1 秒にする', 'さらに異常と判断されやすくなります。')])]),

dict(skill='5.4.4', wrong='失敗した処理を捨てる', right='やり直し、だめなら取り分ける',
 need='一時的な失敗は自動でやり直し、直らない処理は失わずに、後でまとめて直したい',
 L=[('s3', 'ファイル', ''), ('lambda', '取り込み', '3 回失敗'), ('ci-warn', '消える', '記録なし')], Lc=['何が失敗したか不明', '重なって処理される'],
 R=[('sqs', 'キュー', ''), ('lambda', '⑤ 取り込み', '部分の失敗'), ('sqs', '取り分け', '14 日')], Rc=['直して流し直せる', '2 回来ても 1 回の結果'],
 prob='加盟店の売上のファイルの取り込みが 3 回失敗して消え、月末の支払いで 140 店舗分の不足が見つかった',
 key='「失敗したイベントを失わない」→ 再試行の回数 ＋ デッドレターキュー・失敗時の送信先 ＋ べき等',
 kw=('Lambda の非同期の失敗を、後で処理し直したい', '失敗時の送信先・デッドレターキュー', 'SQS のバッチは、部分的なバッチ応答を使う'),
 story='サーバーは、自分で入れ替わるようになりました。次は、処理の失敗です。加盟店が送る売上のファイルは、Lambda が取り込みます。月末に、140 店舗の売上が足りないと分かりました。失敗した処理が、3 回目の後に消えていたのです。',
 fig=dict(title='|やり直す・取り分ける・流し直す|',
  groups=[('acct', '加盟店アカウント', 0, 0, 4, 2)],
  nodes=dict(s=('s3', '売上のファイル', '', 0, 1), q=('sqs', 'キュー', '待ち時間 6 分', 1, 1), l=('lambda', '取り込み', '10 件ずつ', 2, 1), i=('dynamodb', '処理済みの表', '番号で確認', 2, 0), d=('aurora', '売上', '', 3, 1), x=('sqs', '取り分け', '3 回失敗', 2, 2), a=('ci-warn', 'アラーム', '1 件でも', 3, 2), f=('ci-code', '原因を直す', '', 4, 2), r=('ci-loop', '流し直す', 'redrive', 4, 1), c=('ci-check', '毎日の照合', '店舗の数', 3, 0)),
  edges=[('s', 'q', 1, ''), ('q', 'l', None, ''), ('l', 'i', 2, ''), ('l', 'd', None, ''), ('l', 'x', 3, 'bad'), ('x', 'a', 4, ''), ('a', 'f', None, ''), ('f', 'r', 5, ''), ('d', 'c', None, '')],
  steps=['ファイルの通知を、直接ではなく、キューで受けます。', '処理の前に、番号を表で確かめます。同じものが 2 回来ても、結果は 1 回分です。', '10 件のうち失敗したものだけをやり直し、3 回失敗したら取り分けます。', '取り分けたものが 1 件でもあれば、知らせます。', '原因を直した後に、元のキューに流し直します。毎日、店舗の数も照合します。']),
 code=dict(title='|失敗したものだけ|を、やり直す', sec='AWS Lambda ・ Python（Powertools）', cap='2 回目の処理を防ぎ、失敗したメッセージの番号だけを返すもの', lang='python',
  src='''from aws_lambda_powertools.utilities.batch import (
    BatchProcessor, EventType, process_partial_response)
from aws_lambda_powertools.utilities.idempotency import (
    DynamoDBPersistenceLayer, IdempotencyConfig,
    idempotent_function)

processor = BatchProcessor(event_type=EventType.SQS)
store = DynamoDBPersistenceLayer(table_name="uriage-done")
config = IdempotencyConfig(event_key_jmespath="messageId")

@idempotent_function(data_keyword_argument="record",
    persistence_store=store, config=config)
def import_file(record):
    load_sales(record["body"])

def handler(event, context):
    config.register_lambda_context(context)
    return process_partial_response(event=event,
        record_handler=lambda r: import_file(record=r.raw_event),
        processor=processor, context=context)''', marks=[(9, 'messageId', 'この番号が処理済みなら、もう一度は行いません。'), (14, 'load_sales', '失敗すると、このメッセージだけがキューに戻ります。'), (18, 'partial', '成功した 9 件は、やり直しません。')]),
 table=dict(title='Lambda の失敗の扱いは、|呼び出し方|で変わる', cols=['呼び出し方', 'やり直し', '取り分ける場所'], rows=[('同期（API Gateway など）', '呼んだ側が行う', 'なし。エラーを返す'), ('非同期（S3・SNS・EventBridge）', '既定で 2 回', '失敗時の送信先・DLQ'), ('SQS', '可視性タイムアウトの後', 'キューの DLQ（maxReceiveCount）'), ('Kinesis・DynamoDB ストリーム', '成功か期限まで。後ろが止まる', '回数の上限・分割・失敗時の送信先'), ('Step Functions', 'Retry で決める', 'Catch の行き先')], hi=2),
 quiz=[('S3 の通知で動く Lambda が、一時的なデータベースの障害で失敗し、イベントが失われた。失敗したイベントを残し、直した後に処理し直したい。変更は少なくしたい。どうするか。',
  [('S3 の通知を SQS で受け、デッドレターキューを付けて、直した後に流し直す', '障害の間はキューに残り、だめなものも取り分けられます。'), ('Lambda のメモリを増やす', 'データベースの障害には効きません。'), ('S3 のバケットのバージョニングを有効にする', 'ファイルは残りますが、失敗したイベントの一覧は残りません。'), ('Lambda の中で、成功するまで無限にやり直す', '15 分で止まり、枠と費用も使い続けます。')]),
  ('Kinesis Data Streams を処理する Lambda が、壊れた 1 件のレコードで失敗し続け、同じシャードの後ろの処理が 6 時間止まった。どう直すか。',
  [('再試行の回数の上限とバッチの分割を設定し、だめなレコードを失敗時の送信先に送る', '壊れたものを取り分け、後ろの処理を進められます。'), ('シャードの数を 2 倍にする', '壊れたレコードのあるシャードは、止まったままです。'), ('ストリームの保持の期間を延ばす', '失敗し続ける時間が、長くなります。'), ('Lambda のタイムアウトを延ばす', '壊れたレコードは、何度でも失敗します。')])]),

dict(skill='5.4.5', wrong='サーバーに入って手で更新する', right='パッチを少しずつ自動で当てる',
 need='残った 90 台の EC2 と店舗の機器に、停止を抑えて毎月パッチを当て、結果を報告したい',
 L=[('users', 'SSH で更新', '90 台'), ('ci-warn', '当て忘れ', '23 台'), ('ci-warn', '全台が再起動', '')], Lc=['記録がない', '同時に止まる'],
 R=[('ssm', '⑥ パッチポリシー', '検証から順に'), ('ssm', '10% ずつ', '失敗 2% で中止'), ('ci-doc', '準拠の報告', '')], Rc=['SSH は要らない', 'コンテナは作り直す'],
 prob='緊急のパッチを手で当てたとき、全部の台を同時に再起動し、倉庫の作業が 35 分止まった',
 key='「多数のサーバーに、計画してパッチを当てる」→ Systems Manager Patch Manager ＋ レート制御',
 kw=('EC2 と社内のサーバーに、同じ基準でパッチを当てる', 'Systems Manager Patch Manager（パッチポリシー）', '作り直せるものは、新しい AMI に入れ替える'),
 story='処理の失敗も、失われなくなりました。残る手作業の中で一番多いのが、パッチです。そのまま移した 90 台の EC2 と、店舗にある機器に、担当者が SSH で入って更新しています。先月は、全部を同時に再起動してしまいました。',
 fig=dict(title='|検証・一部・全体|の順に、数を絞って当てる',
  groups=[('acct2', '運用アカウント', 0, 0, 1, 2), ('acct', '各アカウント', 2, 0, 3, 2)],
  nodes=dict(b=('ci-list', '基準', '重大は 3 日後', 0, 0), p=('ssm', 'パッチポリシー', '組織に配る', 0, 1), c=('ci-list', '止める日', '月末・セール', 0, 2), r=('ssm', '速さの制限', '10%・失敗 2%', 1, 1), d=('ec2', '検証の台', '第 2 火曜', 2, 0), e=('ec2', '本番の台', 'AZ ごと', 2, 1), s=('device', '店舗の機器', 'ハイブリッド', 2, 2), t=('ebs', '前の控え', '自動', 3, 0), a=('imagebuilder', '新しい AMI', '入れ替えられる台', 3, 2), m=('ci-doc', '準拠の報告', '毎週', 4, 1)),
  edges=[('b', 'p', None, ''), ('p', 'r', 1, ''), ('r', 'd', 2, ''), ('r', 'e', 3, ''), ('r', 's', None, ''), ('d', 't', None, ''), ('e', 'm', 5, ''), ('s', 'a', 4, 'dash')],
  steps=['重大なパッチは公開の 3 日後に自動で承認する、という基準を作り、組織に配ります。', '最初に検証の台に当て、問題がないかを 1 週間見ます。', '本番は 10% ずつ進めます。2% を超えて失敗したら、残りを止めます。', '作り直せる台は、パッチ済みの新しい AMI に入れ替えます。その場での更新より確実です。', '当たっていない台の一覧を、毎週報告します。月末とセールの間は、カレンダーで止めます。']),
 code=dict(title='|一度に当てる数|を決める', sec='AWS Systems Manager ・ CloudFormation', cap='毎週日曜の 2 時に、10% ずつパッチを当てるもの', lang='yaml',
  src='''SundayWindow:
  Type: AWS::SSM::MaintenanceWindow
  Properties:
    Name: prod-patch
    Schedule: cron(0 2 ? * SUN *)
    ScheduleTimezone: Asia/Tokyo
    Duration: 3
    Cutoff: 1
    AllowUnassociatedTargets: false
PatchTask:
  Type: AWS::SSM::MaintenanceWindowTask
  Properties:
    WindowId: !Ref SundayWindow
    TaskType: RUN_COMMAND
    TaskArn: AWS-RunPatchBaseline
    Priority: 1
    MaxConcurrency: 10%
    MaxErrors: 2%
    Targets: [ { Key: WindowTargetIds, Values: [ !Ref ProdA ] } ]
    TaskInvocationParameters: { MaintenanceWindowRunCommandParameters:
      { Parameters: { Operation: [ Install ] } } }''', marks=[(8, 'Cutoff', '終わりの 1 時間前からは、新しい台を始めません。'), (17, '10%', '同時に当てる台の数です。残りの 90% が業務を続けます。'), (18, '2%', '失敗がこれを超えたら、残りには当てません。')]),
 table=dict(title='更新の方法を、|作り直せるか|で選ぶ', cols=['対象', '更新の方法'], rows=[('長く動かす EC2・社内のサーバー', 'Patch Manager'), ('Auto Scaling の EC2', 'Image Builder の新しい AMI ＋ インスタンスの更新'), ('コンテナ', 'ベースイメージを更新して、作り直す'), ('Lambda', 'マネージドランタイムは AWS が更新'), ('RDS・Aurora', 'メンテナンスウィンドウ・ブルー/グリーン'), ('急ぎの 1 つの設定変更', 'Run Command・Automation')], hi=0),
 quiz=[('60 のアカウントの EC2 と、本社のサーバー 200 台に、同じ基準で毎月パッチを当てる。一度に当てる数を絞り、失敗が増えたら止め、準拠の状況も報告したい。SSH は使わない。どうするか。',
  [('Systems Manager のパッチポリシーを組織に配り、同時実行と失敗の上限を設定する', '本社のサーバーもハイブリッドの登録で対象にでき、報告も作れます。'), ('各サーバーの cron で、毎晩 yum update を行う', '数の制限も、報告もありません。'), ('Inspector の検出だけを、毎月見る', '脆弱性は分かりますが、パッチは当たりません。'), ('AWS Config のルールで、古いサーバーを止める', '業務が止まります。')]),
  ('Patch Manager の報告に、20 台が「管理されていない」と出て、対象に入らない。SSM エージェントは入っているが、プライベートサブネットにあり、NAT もない。どう直すか。',
  [('Systems Manager の VPC エンドポイントを作り、インスタンスのロールに必要な権限も付ける', 'エージェントがサービスに接続できないと、管理の対象になりません。'), ('インスタンスを大きくする', '接続の問題は残ります。'), ('SSH のポートを開ける', 'Systems Manager は、受け側のポートを使いません。'), ('パッチの基準を変える', '管理されていない台には、届きません。')])]),

dict(skill='5.4.5', wrong='手順書を見ながら対応する', right='検知から記録までつなぐ',
 need='よく起きる障害の対応を、承認と記録つきで自動で実行し、原因の調査も早くしたい',
 L=[('ci-doc', '手順書', '38 ページ'), ('users', '当番', '手で実行'), ('ci-warn', '別の環境で実行', '')], Lc=['人により手順が違う', '記録が残らない'],
 R=[('eventbridge', 'イベント', ''), ('ssm', '⑦ ランブック', '診断・承認・実行'), ('ci-doc', '記録', '')], Rc=['平均 34 分が 6 分に', 'ふり返りにも使える'],
 prob='眠い当番が手順書の接続先を読み違え、検証用のつもりで本番のキャッシュを消し、応答が 20 分遅れた',
 key='「対応の手順を自動で実行」→ EventBridge ＋ Systems Manager Automation（承認・上限つき）',
 kw=('アラームから、決まった直し方を自動で実行', 'Systems Manager Automation のランブック', '原因が分からない障害の調査は AWS DevOps Agent'),
 story='パッチも自動になりました。最後に残ったのは、障害の対応です。38 ページの手順書がありますが、夜中に読みながら実行するのは危険でした。よく起きる 6 つの障害で、対応の 8 割を占めています。',
 fig=dict(title='|診断・判断・実行・確認|を、1 本にする',
  groups=[('acct2', '運用アカウント', 1, 0, 3, 2), ('acct', '業務アカウント', 4, 0, 4, 2)],
  nodes=dict(a=('ci-warn', 'アラーム', '注文の遅れ', 0, 1), e=('eventbridge', 'EventBridge', '種類で分ける', 1, 1), o=('ssm', 'OpsItem', '記録の場所', 1, 0), d=('devopsagent', 'DevOps Agent', '原因の調査', 1, 2), r=('ssm', 'ランブック', '診断から', 2, 1), h=('users', '承認', 'チャットで', 3, 0), x=('ssm', '実行', '1 時間に 2 回まで', 3, 1), t=('ecs', '対象', 'タスクの入れ替え', 4, 1), c=('ci-check', '戻ったか', 'アラームの確認', 4, 2), p=('ci-doc', 'ふり返り', '直す課題', 4, 0)),
  edges=[('a', 'e', 1, ''), ('e', 'o', None, ''), ('e', 'd', 3, ''), ('e', 'r', 2, ''), ('r', 'x', None, ''), ('h', 'x', 4, ''), ('x', 't', None, ''), ('t', 'c', 5, '')],
  steps=['アラームが鳴ると、EventBridge が種類を見て、対応するランブックを選びます。', '最初に診断を行い、結果を OpsItem に書きます。読むだけの操作なので、承認は要りません。', '決まった型にない障害は、AWS DevOps Agent が、指標・ログ・変更の履歴から原因の候補を出します。', '業務に影響する操作の前には、チャットで承認を求めます。', '直ったことを確かめ、だめなら人に引き継ぎます。記録は、ふり返りで使います。']),
 code=dict(title='|承認してから入れ替える|手順を書く', sec='AWS Systems Manager ・ Automation', cap='今の状態を調べ、承認の後にタスクを入れ替え、回復を確かめるもの', lang='yaml',
  src='''schemaVersion: "0.3"
assumeRole: "{{ AutomationAssumeRole }}"
parameters:
  AutomationAssumeRole: { type: String }
  Service: { type: String, allowedValues: [ order, stock ] }
mainSteps:
  - name: Approve
    action: aws:approve
    timeoutSeconds: 900
    inputs: { NotificationArn: "{{ ssm:/ops/topic }}",
              Approvers: [ "arn:aws:iam::111122223333:role/OnCall" ] }
  - name: Replace
    action: aws:executeAwsApi
    inputs: { Service: ecs, Api: UpdateService, cluster: shop,
              service: "{{ Service }}", forceNewDeployment: true }
  - name: Recovered
    action: aws:waitForAwsResourceProperty
    timeoutSeconds: 600
    inputs: { Service: cloudwatch, Api: DescribeAlarms,
      AlarmNames: [ "{{ Service }}-slow" ], DesiredValues: [ OK ],
      PropertySelector: "$.MetricAlarms[0].StateValue" }''', marks=[(5, 'allowedValues', '決めたサービスしか選べません。接続先の間違いを防ぎます。'), (8, 'aws:approve', '15 分以内に承認がなければ、中止します。'), (18, '600', '10 分で回復しなければ失敗になり、人に引き継ぎます。')]),
 table=dict(title='対応の道具を、|役割|で選ぶ', cols=['役割', '選ぶもの', '注意'], rows=[('手順を自動で実行', 'Systems Manager Automation', '承認・速さの制限を付ける'), ('出来事をまとめて管理', 'OpsCenter の OpsItem', '重複をまとめる'), ('原因を調べる', 'AWS DevOps Agent', '指標・ログ・変更をまとめて見る'), ('複数のサービスの長い流れ', 'Step Functions', '分岐・待ち・再試行'), ('当番の呼び出しと交代', 'PagerDuty などの外の製品', 'Incident Manager は 2025-11-07 から新規の受け付けを終了')], hi=0),
 quiz=[('CloudWatch アラームが鳴ったら、診断の情報を集め、担当者が承認した後に、決まった直し方を実行したい。実行の記録を残し、入れられる値も制限したい。どうするか。',
  [('EventBridge から Systems Manager Automation のランブックを始め、aws:approve と入力の制限を入れる', '診断・承認・実行・記録が、1 つの手順になります。'), ('手順書を Wiki に置き、当番が手で実行する', '間違いと、記録の漏れが起こります。'), ('Lambda に管理者の権限を付け、承認なしで直す', '間違った操作が、すぐに全体に広がります。'), ('アラームのメールに、直すコマンドを書く', '写し間違いが起こり、承認も残りません。')]),
  ('タスクの入れ替えを自動で行うランブックが、データベースの障害のときに 5 分ごとに動き続け、復旧を遅らせた。どう直すか。',
  [('始める条件にデータベースの状態を加え、1 時間の回数に上限を付け、超えたら人に引き継ぐ', '直せない原因のときに、修復が負荷を増やすのを防ぎます。'), ('ランブックの間隔を 1 分に縮める', '負荷が、さらに増えます。'), ('アラームのしきい値を下げる', 'もっと頻繁に動きます。'), ('自動の対応を、すべてやめる', 'よく起きる障害の対応が、また手作業に戻ります。')])]),
]
SERVICES = [('asg', 'Amazon EC2 Auto Scaling', '予測・予定・追跡で増減し、異常な台を入れ替える'), ('ssm', 'AWS Systems Manager', 'パッチ・ランブック・OpsItem'), ('eventbridge', 'Amazon EventBridge', 'イベントから、対応を始める'), ('health', 'AWS Health', 'AWS 側の障害と、予定された保守'), ('sqs', 'Amazon SQS', '処理を受け止め、失敗を取り分ける'), ('lambda', 'AWS Lambda', '再試行・送信先・同時実行の予約'), ('imagebuilder', 'EC2 Image Builder', 'パッチ済みの AMI を、自動で作る'), ('devopsagent', 'AWS DevOps Agent', '障害の原因を、自動で調べる')]
SOURCES = [D + x for x in ('servicequotas/latest/userguide/configure-cloudwatch.html|Service Quotas と CloudWatch アラーム', 'autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html|予測スケーリング', 'autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html|Auto Scaling のヘルスチェック', 'autoscaling/ec2/userguide/as-using-sqs-queue.html|SQS の件数によるスケーリング', 'prescriptive-guidance/latest/cloud-design-patterns/circuit-breaker.html|サーキットブレーカーパターン', 'lambda/latest/dg/invocation-async-error-handling.html|Lambda：非同期の失敗の扱い', 'lambda/latest/dg/services-sqs-errorhandling.html|Lambda と SQS：エラーの扱い', 'systems-manager/latest/userguide/patch-manager.html|Patch Manager', 'systems-manager/latest/userguide/systems-manager-automation.html|Systems Manager Automation')] + ['https://aws.amazon.com/blogs/mt/announcing-general-availability-of-aws-devops-agent/|AWS DevOps Agent の一般提供']
