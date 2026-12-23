# -*- coding: utf-8 -*-
"""SAP-C03 分野5 その4（タスク 5.4：運用の自動化）の原稿。"""
META = dict(gl_per=10,
 id='sap-5d',
 task='5.4',
 title='運用の自動化',
 part_title='分野5 その4',
 task_ja='運用の自動化と改善の方法を設計する',
 hero=('人が起きる前に、', '直しておく'),
 hero_sub='Service Quotas・Amazon CloudWatch・Amazon EC2 Auto Scaling・Amazon SQS・AWS Lambda・Amazon EventBridge・AWS Systems Manager',
 intro='異常に 5 分で気付けるようになり、年末セールまで 2 か月です。クォータ・再試行・スケーリング・パッチ・障害対応の自動化を、7 つのケースで学びます。',
 how_title='運用の自動化は、|容量計画 → 自動復旧 → ランブック|の順に設計する',
 how=[('1. 容量計画', 'blue', 'cloudwatch:CloudWatch|クォータの使用率 -> asg:Auto Scaling|事前に増やす', ['クォータの使用率を、80% で通知します。', '負荷のパターンで、スケーリングの方法を選びます。', '毎朝の増加の前に、台数を増やします。']), ('2. 自動復旧', 'purple', 'alb:ヘルスチェック|アプリの異常 -> asg:Auto Scaling|入れ替え', ['異常な EC2 を、自動で入れ替えます。', '再試行の間隔を広げ、失敗が続けば呼び出しを止めます。', '失敗した処理は、キューに残します。']), ('3. ランブック', 'green', 'eventbridge:EventBridge|アラームを検知 -> ssm:Automation|手順を実行', ['障害対応の手順を、コードで定義します。', '同時に変更する数と、回数を制限します。', '影響のある操作の前に、人が承認します。'])],
 goal='障害の対応を、ランブックで 6 分に短縮した構成',
 back='7 つの間違いを直した構成',
 closing=('上限と負荷に事前に備え、', 'ランブックで復旧する'),
 rules=[('クォータの使用率は、80% で通知する', '引き上げは、セールの数週間前にリクエストする'), ('異常な EC2 は、自動で入れ替える', 'ELB のヘルスチェックを Auto Scaling で使う'), ('自動の修復には、制限と承認を付ける', '回数・同時実行の数・承認で、影響を抑える')],
 next='SAP-C03 の全 5 分野が終わりました。索引から、苦手なケースに戻って復習してください。',
 terms={'自動管理': 'Service Quotas で、クォータの使用率を自動で確認し、通知と引き上げを行う機能', '使用率': 'クォータや CPU などの上限に対して、実際に使っている量の割合', '使用量メトリクス': 'リソースの使用量を、CloudWatch の AWS/Usage 名前空間に記録するメトリクス', '負荷テスト': '本番と同じ量のリクエストを送り、応答時間と上限に達するリソースを確認するテスト', 'バルクヘッドパターン': 'リソースを用途ごとに分け、1 つの障害の影響を全体に広げない設計パターン', 'レート制限': '一定の時間に受け付けるリクエストの数を制限し、超えた分を拒否すること', 'スケジュールされたスケーリング': '指定した日時に、最小・最大・希望の台数を変更する Auto Scaling の機能', 'ステータスチェック': 'EC2 のハードウェア・ネットワーク・OS の状態を、AWS が 1 分ごとに確認する機能', '自動復旧': 'EC2 の基盤に障害が起きたとき、同じインスタンスを正常なハードウェアに移す機能', 'リドライブ': 'デッドレターキューのメッセージを、元のキューか別のキューに戻して再処理する機能', '部分的なバッチ応答': '1 回に受け取ったメッセージのうち、失敗した分だけを再試行させる、Lambda の応答の形式', '失敗時の送信先': 'Lambda の処理が失敗したときに、イベントとエラーの内容を送る先（SQS・S3 など）', 'オンコール担当者': '勤務時間の外にも、障害の通知を受けて対応する担当者', 'OpsCenter': '運用上の問題を OpsItem として記録し、調査と解決を管理する Systems Manager の機能', 'Ops Agent': '障害の原因の調査と復旧策の提案を行う AWS の AI エージェント（旧 AWS DevOps Agent）', 'LCU': 'ALB の使用量の単位（Load Balancer Capacity Unit）。新しい接続の数や処理したデータの量で決まる', '組織ビュー': 'AWS Health で、組織の全アカウントのイベントを 1 か所に集約して表示する機能', 'リソースデータの同期': 'Systems Manager のインベントリとパッチの適用状況を、S3 のバケットに集約する機能'},
 d_how='''章 タスク 5.4 で問われるのは、容量計画と正常性の監視、制限付きの自動修復、スケーリングポリシー、障害からの自動復旧、ランブックの 5 つです。
章 共通する考え方は、担当者が気付いて対応する前に、システムが自動で対応することです。自動の処理には、回数・同時実行の数・承認の制限を付けます。
読 左の列は負荷が増える前、中央の列は障害が起きた直後、右の列は担当者の判断が必要な対応です。''',
 d_task='''章 Service Quotas と CloudWatch で、リソースの上限に達する前に対応します。
章 Auto Scaling・Amazon SQS・再試行の制限で、障害の影響を抑えて自動で復旧します。
章 AWS Systems Manager で、パッチの適用と障害対応を自動化します。
読 ケース 1・3 が容量計画とスケーリング、ケース 2・4・5 が障害の拡大の防止と自動復旧、ケース 6・7 が運用作業の自動化です。''',
 goal_g='''
 a=cloudwatch:CloudWatch アラーム／注文の遅延 | b=eventbridge:EventBridge ルール／アラームを検知#7 | r=ssm:Systems Manager Automation／共有のランブック#7 | o=ecs:Amazon ECS／注文と決済#2 | v=server:決済会社の API
 s=s3:Amazon S3／加盟店の売上 | q=sqs:Amazon SQS／デッドレターキュー付き#5 | f=lambda:AWS Lambda／取り込み | m=cloudwatch:CloudWatch アラーム／クォータの使用率#1 | .
 l=alb:Application Load Balancer／ヘルスチェック#4 | g=asg:Auto Scaling グループ／出荷管理アプリ#3,4 | e=ec2:Amazon EC2／残りの 90 台#6 | p=ssm:パッチポリシー／10% ずつ適用#6 | .
 [acct 通販アカウント] a b r o [acct 監視アカウント] m [acct 受発注アカウント] s q f [acct 物流アカウント] l g e [acct 管理アカウント] p
 a>b; b>r; r>o; o>v; o>m dash; s>q; q>f; l>g; p>e''',
 d_goal='''章 上の段は、障害対応の自動化です。注文の遅延のアラームが発生すると、ランブックが承認の後に、注文のタスクを入れ替えます。
章 決済会社の障害が続く間は、サーキットブレーカーが呼び出しを止めます。注文の受付は続きます。
読 中央の段の左が売上の取り込みで、失敗したメッセージはデッドレターキューに残ります。右の監視アカウントは、通販アカウントのクォータの使用率を確認します。
読 注文のサービスと決済会社の間にある決済の関数（Lambda）は、図では省略しています。
読 下の段は、物流アカウントの EC2 です。出荷管理アプリは台数の増加と入れ替えを自動で行い、残りの 90 台には、管理アカウントのパッチポリシーを適用します。''',
 no=('リクエスト', '環境', '分類', 'アカウント', 'バージョン', '予測', '回復', 'レート', '履歴', 'Threshold', 'ベースライン'),
 names={'予測スケーリング': ('過去の負荷の履歴から需要を予測し、事前に台数を増やす Auto Scaling のポリシー', 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html'), 'ターゲット追跡スケーリング': ('メトリクスを目標値に保つように、台数を増減する Auto Scaling のポリシー', 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html'), 'スケジュールされたスケーリング': ('指定した日時に、最小・最大・希望の台数を変更する Auto Scaling の機能', 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scheduled-scaling.html'), 'ウォームプール': ('初期化を終えたインスタンスを待機させ、スケールアウトの時間を短くする機能', 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html')})
CASES = [
dict(skill='5.4.1',
 t='|Service Quotas| のクォータを監視し、達する前に引き上げる',
 wrong='上限に達してから引き上げる',
 right='使用率 80% で通知し、引き上げる',
 need='年末セールの 3 倍の負荷でも、クォータに達せずにタスクを増やしたい',
 cmp='''
 u=users:お客様／負荷が 3 倍 | e=ecs:Amazon ECS／通販のタスク | q=ci-list:Service Quotas／Fargate の vCPU
 p+=users:基盤チーム | n+=sns:Amazon SNS／通知 | a+=cloudwatch:CloudWatch アラーム／使用率 80%
 - u>e; e>q bad 上限に到達
 + u>e; e>q; q>a; a>n; n>p''',
 prob='去年の年末セールで Fargate の vCPU のクォータに達し、タスクを増やせないまま、70 分間、注文の 4 割が失敗した',
 key='「クォータに達する前に通知する」→ Service Quotas と、使用量メトリクスの CloudWatch アラーム',
 kw=('新しく作るアカウントでも、クォータの引き上げを自動で申請したい', 'Service Quotas のリクエストテンプレート', '既存のアカウントには適用されない'),
 d='''場 前のデッキで、異常には 5 分で気付けるようになりました。年末セールまで、あと 2 か月です。
場 去年のセールの記録を調べると、ECS のイベントに、vCPU の上限を超えたというエラーが残っていました。タスクの起動に失敗し、台数が増えていません。
し クォータは、アカウントとリージョンごとに決まります。Fargate の使用量は、CloudWatch の AWS/Usage 名前空間に記録されます。
し Service Quotas の自動管理は、使用率が 80% と 95% に達すると通知します。設定すると、対応するクォータを自動で引き上げます。
ほ AWS Trusted Advisor も、使用率が 80% を超えたクォータを表示します。しきい値や通知先を自分で決めるときは、CloudWatch アラームを使います。
試 「セールの日に、必要な台数の EC2 を確実に起動したい」→ オンデマンドキャパシティ予約です。クォータの引き上げは、空き容量を保証しません。''',
 fig=dict(title='クォータの使用率を監視し、|セールの前に引き上げる|', g='''
 u=users:基盤チーム | q=ci-list:Service Quotas／Fargate の vCPU | e=ecs:Amazon ECS／通販のタスク | .
 . | n=sns:Amazon SNS／通知 | a=cloudwatch:CloudWatch アラーム／使用率 80% | c=cloudwatch:Amazon CloudWatch／使用量メトリクス
 . | b=eventbridge:EventBridge ルール／組織のイベント | h=health:AWS Health／予定された変更 | .
 [acct 通販アカウント] q e [acct 監視アカウント] n a c b h
 q>e dash 上限; e>c 1; c>a 2; a>n 3; n>u; u>q 4; h>b 5; b>n''', steps=['通販のタスクが使う vCPU の量を、監視アカウントの CloudWatch で確認します。', 'アラームが、使用量を現在のクォータと比べ、使用率が 80% を超えるとアラーム状態になります。', 'Amazon SNS が基盤チームに通知します。引き上げの承認を待つ時間が残ります。', '基盤チームは、負荷テストで 3 倍の負荷に必要な vCPU を測り、引き上げをリクエストします。', 'AWS Health の予定された変更も、EventBridge ルールが受け取り、同じ通知先に送ります。'], d='''し 負荷テストでは、vCPU のほかに、サブネットの IP アドレス・データベースの接続数・Lambda の同時実行数の最大値も記録します。
し 監視アカウントは、クロスアカウントオブザーバビリティで、ほかのアカウントの使用量メトリクスを参照します。
ほ AWS Health は、AWS 側の障害と予定された変更を通知します。自社のアプリの異常は、CloudWatch アラームで検出します。
試 「全アカウントの AWS Health のイベントを 1 か所で受け取る」→ 組織ビューを有効にし、委任管理者のアカウントに EventBridge ルールを作ります。
注 大阪リージョンのクォータは、東京とは別です。フェイルオーバーの後もセールの負荷を受けられるように、両方で引き上げます。'''),
 code=dict(title='|Fargate の vCPU の使用率|を、80% で通知する', sec='CloudFormation ・ CloudWatch', cap='Fargate の vCPU の使用量を、現在のクォータと比べるアラームのテンプレート', lang='yaml', src='''
FargateQuotaAlarm:
  Type: AWS::CloudWatch::Alarm
  Properties:
    AlarmName: shop-fargate-vcpu-80
    ComparisonOperator: GreaterThanThreshold
    Threshold: 80
    EvaluationPeriods: 1
    AlarmActions: [ !Ref CapacityTopic ]
    Metrics:
      - { Id: pct, Expression: "u/SERVICE_QUOTA(u)*100" }
      - Id: u
        AccountId: !Ref ShopAccountId
        ReturnData: false
        MetricStat:
          Stat: Maximum
          Period: 300
          Metric: { Namespace: AWS/Usage, MetricName: ResourceCount,
            Dimensions: [ { Name: Service, Value: Fargate },
              { Name: Type, Value: Resource },
              { Name: Resource, Value: vCPU },
              { Name: Class, Value: Standard/OnDemand } ] }
''', marks=[(6, 'Threshold: 80', '100% に達する前に通知し、引き上げを待つ時間を残します。'), (10, 'SERVICE_QUOTA', '現在のクォータを返す関数です。引き上げた後も、式の変更は不要です。'), (12, 'AccountId', '監視アカウントから、通販アカウントの使用量を参照します。')], d='''し 使用量メトリクスのあるクォータは一部です。`GetServiceQuota` の応答の `UsageMetric` で、名前空間とディメンションを確認できます。
し Fargate Spot のクォータは、オンデマンドとは別です。`Class` を `Standard/Spot` にしたアラームを、もう 1 つ作ります。
ほ Service Quotas のコンソールでも、同じアラームを作れます。テンプレートにすると、StackSets で複数のアカウントに配布できます。
注 使用量メトリクスのないクォータは、Lambda 関数でリソースの数を取得し、カスタムメトリクスとして記録します。'''),
 table=dict(title='セールの前に、|上限に達しやすいリソース|を確認する', cols=['リソース', '確認する値', '事前の対応'], rows=[('Fargate・EC2', 'vCPU のクォータの使用率', 'クォータの引き上げ'), ('AWS Lambda', '同時実行数', 'クォータの引き上げと、予約された同時実行'), ('サブネット', '利用可能な IP アドレスの数', 'セカンダリ CIDR とサブネットの追加'), ('Amazon RDS', '接続数と IOPS', 'RDS Proxy・インスタンスクラスの変更'), ('Application Load Balancer', 'LCU の使用量', 'LCU の予約')], hi=0, d='''し Fargate のタスクは、1 つずつ IP アドレスを使います。デプロイ中は新旧のタスクが同時に動くので、その分も計算します。
し LCU の予約は、ALB が処理できる最小の容量を事前に確保する設定です。急増する時刻が分かっている場合に使います。
ほ Amazon SQS で処理を分離できる機能は、キューに保存して後で処理します。データベースの容量をピークに合わせる必要がありません。
試 「Lambda 関数の急増で、データベースの接続数が上限に達する」→ RDS Proxy で、データベースへの接続を共有します。'''),
 quiz=[('ある企業は、60 のアカウントで Amazon EC2 と AWS Lambda を使っている。クォータの使用率が 80% を超えたら、中央の運用チームに通知したい。使用量を取得するコードは作らない。どうするか。', [('監視アカウントから各アカウントの使用量メトリクスを参照し、CloudWatch アラームで通知する', 'SERVICE_QUOTA 関数で使用率を計算できるので、使用量を取得するコードは不要です。'), ('AWS Trusted Advisor のサービスの制限のチェックを、担当者が毎週確認する', '急な増加に気付けません。60 のアカウントを確認する作業も残ります。'), ('AWS Budgets で使用量の予算を作り、予算の 80% で通知する', '自分で決めた予算と比べる機能です。クォータに対する使用率は計算しません。'), ('AWS CloudTrail のログから、起動に失敗した API の呼び出しを検出して通知する', 'クォータに達した後の検出です。使用率が 80% の時点では通知できません。')], 'クォータの使用率は、使用量メトリクスと SERVICE_QUOTA 関数で監視します。'), ('負荷テストで、Fargate で動く Amazon ECS のタスクを 3 倍に増やした。途中から、サブネットの IP アドレスが足りないというエラーで、起動に失敗する。vCPU のクォータには余裕がある。どう直すか。', [('VPC にセカンダリ CIDR を追加し、大きなサブネットを作って ECS サービスに設定する', 'Fargate のタスクは 1 つずつ IP アドレスを使うので、サブネットの追加が必要です。'), ('Service Quotas で、Fargate の vCPU のクォータを引き上げる', 'vCPU には余裕があります。IP アドレスの数は増えません。'), ('ECS サービスの起動タイプを、awsvpc ネットワークモードの EC2 に変更する', 'awsvpc モードでは、EC2 でもタスクごとに IP アドレスを使います。'), ('VPC に、リージョン NAT ゲートウェイを追加する', '外部への通信のためのリソースです。タスクに割り当てる IP アドレスは増えません。')], '負荷テストでは、クォータのほかに、サブネットの IP アドレスの残りも確認します。')]),

dict(skill='5.4.2',
 t='|サーキットブレーカー|と再試行の制限で、障害の拡大を防ぐ',
 wrong='失敗したら、すぐに何度も再試行する',
 right='再試行を分散し、失敗が続けば止める',
 need='決済会社の応答が遅くなっても、商品の表示と注文の受付を続けたい',
 cmp='''
 u=users:お客様 | o=ecs:Amazon ECS／注文のサービス | p-=ecs:Amazon ECS／すぐに 5 回再試行! & p2+=ecs:Amazon ECS／サーキットブレーカー | .
 . | q+=sqs:Amazon SQS／後で決済する注文 | l=lambda:AWS Lambda／決済の関数 | v=server:決済会社の API
 [cloud] o p p2 q l
 - u>o; o>p; p>l bad; l>v bad 6 倍
 + u>o; o>p2; o>q; p2>l; l>v''',
 prob='負荷テストで決済会社の応答を 2 分遅らせると、すぐの再試行が 6 倍の負荷になり、通販のサイト全体が 48 分間停止した',
 key='「障害の連鎖を防ぐ」→ ジッター付きのエクスポネンシャルバックオフ、サーキットブレーカー、バルクヘッド',
 kw=('API の一部の利用者が大量のリクエストを送り、ほかの利用者に影響する', 'API Gateway の使用量プラン', '利用者の API キーごとにレート制限を設定'),
 d='''場 クォータの引き上げが終わり、年末セールと同じ量の負荷でテストを始めました。タスクの数は足りています。
場 決済会社の応答を 2 分だけ遅らせると、応答を待つスレッドが増え続け、決済と関係のない商品の画面まで表示されなくなりました。
し すぐに 5 回再試行すると、1 件の処理が最大 6 回のリクエストになります。バックオフで間隔を広げ、ジッターで再試行の時刻を分散します。
し サーキットブレーカーは、失敗が続くと呼び出しを止めます。一定の時間の後に試しに呼び出し、成功すれば再開します。
ほ タイムアウトを短くすると、1 回の待ち時間は減ります。ただし、回復していない相手への呼び出しは続くので、両方を組み合わせます。
試 「再試行で、同じ注文が 2 回決済される」→ サーキットブレーカーでは防げません。べき等性キーを付けた API にします。''',
 fig=dict(title='|レート制限・バルクヘッド・遮断|で、決済の遅延の影響を抑える', g='''
 u=users:お客様 | a=apigw:Amazon API Gateway／レート制限 | w=ecs:Amazon ECS／商品のサービス | . | .
 . | o=ecs:Amazon ECS／注文のサービス | p=ecs:Amazon ECS／決済のサービス | l=lambda:AWS Lambda／決済の関数 | v=server:決済会社の API
 . | q=sqs:Amazon SQS／後で決済する注文 | . | . | .
 [acct 通販アカウント] a w o p l q
 u>a 1; a>w; a>o 2; o>p; p>l 3; l>v; o>q 4; q>p 5''', steps=['API Gateway が、受け付けるリクエストを毎秒 2,000 件に制限し、超えた分には 429 を返します。', '商品と注文は、別の ECS サービスで動きます。決済が遅れても、商品の画面は表示できます。', '決済のサービスは、間隔を広げて再試行し、5 回続けて失敗すると 30 秒間呼び出しを止めます。', '呼び出しを止めている間、注文のサービスは注文を受け付け、決済の依頼を SQS に保存します。', '決済会社が回復すると、決済のサービスがキューから依頼を読み取り、決済します。'], d='''し API Gateway のスロットリングは、1 秒あたりのリクエスト数（レート）と、短い時間の超過を許すバースト容量の 2 つで設定します。
し サービスを分けて障害の影響を限定する設計が、バルクヘッドパターンです。スレッドプールや接続プールを分ける方法もあります。
ほ ECS Service Connect は、失敗の続くタスクを接続先から外します。社外の API への呼び出しは、アプリに実装したサーキットブレーカーで止めます。
試 「障害の影響を、一部の利用者だけに抑える」→ 利用者のグループごとに環境を分ける、セルベースアーキテクチャです。
注 この構成では、サーキットブレーカーの状態をタスクごとに持ちます。全タスクで同時に止めるには、DynamoDB などに状態を保存します。'''),
 code=dict(title='|サーキットブレーカー|で、失敗が続く呼び出しを止める', sec='Python ・ Amazon ECS', cap='5 回続けて失敗すると呼び出しを止め、30 秒後にもう一度試すクラス', lang='python', src='''class Breaker:
    def __init__(self, limit=5, wait=30):
        self.limit, self.wait = limit, wait
        self.fails, self.opened = 0, None

    def call(self, fn):
        if self.opened and time.monotonic() - self.opened < self.wait:
            raise ServiceUnavailable("決済の呼び出しを停止中")
        try:
            result = retry(fn)
        except TransientError:
            self.fails += 1
            if self.fails >= self.limit:
                self.opened = time.monotonic()
            raise
        self.fails, self.opened = 0, None
        return result

def pause(n, base=0.2, cap=5):   # n 回目の再試行までの秒数
    return random.uniform(0, min(cap, base * 2 ** n))''', marks=[(8, 'raise ServiceUnavailable', '決済会社を呼び出さずにすぐ失敗を返し、スレッドを解放します。'), (13, 'self.limit', '失敗が 5 回続くと、その時刻を記録し、30 秒間呼び出しを止めます。'), (20, 'random.uniform', '待ち時間をランダムにし、再試行の時刻を分散します（ジッター）。')], d='''し 状態は 3 つあります。通常の Closed、呼び出しを止める Open、試しに呼び出す Half-Open です。30 秒後の最初の呼び出しが、Half-Open に当たります。
し 待ち時間の上限は、0.2 秒から 2 倍ずつ広がり、5 秒で止まります。実際の待ち時間は、0 秒からその上限までのランダムな値です。
ほ Step Functions では、Retry に `BackoffRate` と `JitterStrategy` を指定すると、コードを書かずに同じ再試行を設定できます。
注 入力の誤り（400 など）は、再試行しても成功しません。`TransientError` は、タイムアウト・429・500 番台のエラーだけで発生させます。'''),
 table=dict(title='障害の拡大を防ぐ設計を、|起きている現象|で選ぶ', cols=['起きている現象', '設計パターン', 'AWS での実装'], rows=[('一時的に失敗する', 'エクスポネンシャルバックオフとジッター', 'AWS SDK・Step Functions の Retry'), ('失敗が続く', 'サーキットブレーカー', 'アプリのコードと DynamoDB'), ('一部の利用者が大量に送る', 'レート制限', 'API Gateway・AWS WAF'), ('1 つの機能がリソースを独占する', 'バルクヘッドパターン', '別の ECS サービス・予約された同時実行'), ('自動の修復が多くの対象を同時に変える', '同時に処理する数の制限と承認', 'Systems Manager のレート制御')], hi=1, d='''し AWS SDK の standard モードは、ジッター付きのバックオフを使い、最初の呼び出しを含めて 3 回まで試します。
し Systems Manager のレート制御では、同時に実行する対象の数（MaxConcurrency）と、中止するエラーの数（MaxErrors）を指定します。
ほ 一時的に処理が追い付かないだけなら、呼び出しを止める必要はありません。SQS に保存し、処理できる速さで読み取ります。
試 「ECS のデプロイサーキットブレーカー」は、失敗したデプロイを止めてロールバックする機能です。サービスの間の呼び出しは止めません。'''),
 quiz=[('AWS Lambda の関数が、社外の在庫照会 API を呼び出している。API が一時的に 503 を返すと、すべての実行が同時に再試行し、API の回復が遅れる。どう直すか。', [('ジッター付きのエクスポネンシャルバックオフで再試行し、回数に上限を設定する', '再試行の時刻が分散し、相手の API が回復する時間を確保できます。'), ('再試行の間隔を 1 秒に固定し、回数の上限を 10 回に増やす', 'すべての実行の間隔が同じなので、再試行がまた同時に集中します。'), ('関数のタイムアウトを、上限の 30 分に延ばす', '応答を待つ実行が増え、同時実行数の上限に近付きます。再試行の集中も残ります。'), ('関数に、プロビジョニングされた同時実行を設定する', 'コールドスタートを防ぐ設定です。API へのリクエストは分散しません。')], '再試行は、間隔を広げてジッターで分散し、回数に上限を設定します。'), ('Amazon ECS で動く注文のサービスが、社外の決済 API の障害で 20 分間応答を待ち、スレッドが不足して商品の検索も停止した。再試行には、エクスポネンシャルバックオフを使っている。API の障害の間も注文を受け付けるには、どうするか。', [('サーキットブレーカーで API の呼び出しを止め、決済の依頼を Amazon SQS に保存する', '応答を待つスレッドがなくなり、ほかの処理を続けられます。決済は回復の後に行います。'), ('再試行の回数の上限を、3 回から 10 回に増やす', '1 件の処理が待つ時間が延び、スレッドがさらに不足します。'), ('ECS サービスで、デプロイサーキットブレーカーを有効にする', '失敗したデプロイを止める機能です。社外の API の呼び出しは止めません。'), ('Application Load Balancer のスティッキーセッションを有効にする', '同じ利用者を同じタスクに送る設定です。応答を待つスレッドは減りません。')], '一時的な失敗は再試行し、続く失敗はサーキットブレーカーで止めます。')]),

dict(skill='5.4.3',
 t='|予測スケーリング|で、毎朝 8 時の増加の前に台数を増やす',
 wrong='CPU が 80% を超えてから増やす',
 right='負荷を予測し、8 時の前に増やす',
 need='毎朝 8 時に 5 倍になる負荷に遅れずに台数を増やし、夜は減らしたい',
 cmp='''
 o=ecs:Amazon ECS／受発注サービス | l=alb:Application Load Balancer／出荷の依頼 | g=asg:Auto Scaling グループ／出荷管理アプリ
 . | a-=cloudwatch:CloudWatch アラーム／CPU 80% & p+=autoscaling:予測スケーリング／7 時 50 分に起動 | w+=ec2:ウォームプール／初期化済みの EC2
 [acct 受発注アカウント] o [acct 物流アカウント] l g a p w
 - o>l; l>g bad 15 分不足; a>g dash
 + o>l; l>g; p>g; w>g''',
 prob='毎朝 8 時に注文が 5 倍になり、出荷管理アプリの EC2 が増えるまでの 15 分間、出荷の依頼の 2% が失敗していた',
 key='「毎日繰り返す増加の前に増やす」→ 予測スケーリング、「目標値を保つ」→ ターゲット追跡スケーリング',
 kw=('日時の決まったセールの間だけ、最小の台数を増やしたい', 'スケジュールされたスケーリング', '履歴にない増加は、予測スケーリングでは分からない'),
 d='''場 決済会社の応答が遅くなっても、通販のサイトは停止しなくなりました。次の問題は、本社から移した出荷管理アプリです。
場 加盟店 2,000 店の注文は、朝 8 時に集中します。CPU 使用率のアラームで 1 台ずつ増やしますが、EC2 の起動とアプリの初期化に 6 分かかります。
し 予測スケーリングは、過去 14 日までの履歴から、48 時間先までの負荷を 1 時間ごとに予測します。24 時間の履歴があれば始められます。
し 予測スケーリングは台数を増やすだけで、減らしません。夜に減らすのは、ターゲット追跡スケーリングです。
ほ ステップスケーリングは、しきい値の超過の大きさで、増やす台数を変えます。超えた後に動くので、6 分の初期化には間に合いません。
試 「ECS のタスクも、毎日の増加の前に増やしたい」→ Application Auto Scaling の予測スケーリングです。''',
 fig=dict(title='|予測スケーリングとウォームプール|で、8 時の前に台数を増やす', g='''
 . | c=cloudwatch:Amazon CloudWatch／14 日分の履歴 | p=autoscaling:予測スケーリング／毎朝の増加 | s=autoscaling:スケジュールされたスケーリング／年末セールの日
 o=ecs:Amazon ECS／受発注サービス | l=alb:Application Load Balancer／出荷の依頼 | g=asg:Auto Scaling グループ／4〜24 台 | .
 . | . | t=autoscaling:ターゲット追跡スケーリング／1 台 1,000 件 | w=ec2:ウォームプール／停止中の 8 台
 [acct 受発注アカウント] o [acct 物流アカウント] c p s l g w t
 o>l; l>g; c>p 1; p>g 2; s>g 3; t>g 4; w>g 5''', steps=['予測スケーリングは、CloudWatch の 14 日分の CPU 使用率から、1 時間ごとの負荷を予測します。', '8 時に必要な台数を計算し、10 分前の 7 時 50 分に EC2 の起動を始めます。', '年末セールの日は、スケジュールされたスケーリングで、最小の台数を 4 台から 12 台に変更します。', '予測と実際の差は、ターゲット追跡スケーリングが、1 台あたり 1,000 件のリクエストを保つように調整します。', 'ウォームプールで初期化済みの EC2 を待機させ、起動の時間を 6 分から 1 分に短縮します。'], d='''し 複数のスケーリングポリシーを設定すると、計算した台数が最も多いポリシーの結果が使われます。
し ウォームプールの既定の状態は Stopped です。停止中の EC2 には、EBS ボリュームと Elastic IP アドレスの料金だけがかかります。
ほ 最小の台数を 8 時のピークに合わせると、遅れはなくなります。ただし、夜も同じ台数の料金がかかります。
試 「スケールインで、処理中の EC2 が終了する」→ ライフサイクルフックか、スケールイン保護を使います。
注 初期化の長いアプリでは、インスタンスのウォームアップも設定します。準備中の EC2 を平均から除き、増やしすぎを防ぎます。'''),
 code=dict(title='|予測スケーリングとターゲット追跡|を、同じグループに設定する', sec='CloudFormation ・ EC2 Auto Scaling', cap='毎朝の増加を予測して事前に増やし、残りをリクエスト数で調整するテンプレート', lang='yaml', src='''Predict:
  Type: AWS::AutoScaling::ScalingPolicy
  Properties:
    AutoScalingGroupName: !Ref ShippingAsg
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
    AutoScalingGroupName: !Ref ShippingAsg
    PolicyType: TargetTrackingScaling
    TargetTrackingConfiguration:
      TargetValue: 1000
      PredefinedMetricSpecification: { ResourceLabel: !Ref AlbLabel,
        PredefinedMetricType: ALBRequestCountPerTarget }''', marks=[(7, 'ForecastAndScale', '予測のとおりに台数を増やします。既定の ForecastOnly は、予測だけを行います。'), (8, '600', '予測した時刻の 10 分前に起動を始めます。既定は 300 秒です。'), (21, 'ALBRequestCountPerTarget', '1 台あたりのリクエスト数です。CPU 使用率より早く、増加が分かります。')], d='''し 最初は `ForecastOnly` で動かし、予測と実際の負荷をコンソールで比べてから、`ForecastAndScale` に変更します。
し `MaxCapacityBreachBehavior` の既定は `HonorMaxCapacity` です。予測が最大の台数を超えても、最大を超えて増やしません。
ほ `ALBRequestCountPerTarget` は、1 件の処理時間が同じくらいのアプリに向きます。処理時間の差が大きいときは、CPU 使用率を使います。
注 `ResourceLabel` には、ALB とターゲットグループの ARN の末尾をつないだ文字列を書きます。誤ると、ポリシーを作成できません。'''),
 table=dict(title='スケーリングの方法を、|負荷のパターン|で選ぶ', cols=['負荷のパターン', 'スケーリングの方法', '設定の例'], rows=[('毎日・毎週繰り返す', '予測スケーリング', '過去の CPU 使用率から予測'), ('日時が決まっている', 'スケジュールされたスケーリング', 'セールの日の最小を 12 台'), ('緩やかに変わる', 'ターゲット追跡スケーリング', '1 台 1,000 件を維持'), ('急に大きく増える', 'ステップスケーリング', '超過の大きさで 2 台か 6 台を追加'), ('キューに処理がたまる', 'ターゲット追跡スケーリング', '1 台あたりの待ち件数を維持')], hi=0, d='''し ターゲット追跡スケーリングは、必要な CloudWatch アラームを自動で作成します。このアラームは、手動で編集しません。
し キューの待ち件数の目標は、「許容する待ち時間 ÷ 1 件の処理時間」で計算します。1 分まで待てて 1 件 0.5 秒なら、1 台 120 件です。
ほ Kubernetes では、Pod の数を HPA、ノードの数を Karpenter で増減します。キューの長さで Pod を増やすときは、KEDA を使います。
試 「中断できるバッチのコストを下げる」→ 混合インスタンスグループで、スポットインスタンスの割合を増やします。'''),
 quiz=[('EC2 の Auto Scaling グループで動く業務アプリは、平日の 9 時に、毎日同じように負荷が増える。インスタンスの初期化に 8 分かかり、毎朝、応答が遅くなる。夜間の余分なコストは避けたい。どうするか。', [('予測スケーリングで初期化の時間だけ早く起動し、日中はターゲット追跡スケーリングで調整する', '毎日繰り返す増加を予測し、9 時の前に初期化を終えられます。'), ('ターゲット追跡スケーリングの CPU 使用率の目標を、70% から 50% に下げる', '9 時に負荷が増えてから起動するので、8 分の初期化に間に合いません。'), ('Auto Scaling グループの最小の台数を、9 時のピークに必要な台数にする', '応答は遅くなりませんが、夜間も同じ台数の料金がかかります。'), ('簡易スケーリングのクールダウンを、300 秒から 60 秒に短くする', '2 回目からの増加が早くなるだけです。最初の 8 分は、台数が不足したままです。')], '毎日繰り返す負荷は、予測スケーリングで事前に台数を増やします。'), ('Amazon SQS のキューを処理する ECS サービスを、CPU 使用率 60% のターゲット追跡スケーリングで増減している。待っているメッセージは 20 万件だが、CPU 使用率は 25% で、タスクが増えない。処理の大半は、外部の API の応答を待つ時間である。どう直すか。', [('1 タスクあたりの待ち件数をメトリクスにして、ターゲット追跡スケーリングに使う', '処理の遅れを表す値で増減するので、CPU 使用率が低くてもタスクが増えます。'), ('CPU 使用率の目標を、60% から 90% に上げる', '目標が上がると、タスクはさらに増えにくくなります。'), ('タスクに割り当てる CPU を 2 倍にする', 'CPU 使用率がさらに下がり、タスクは増えません。'), ('キューの可視性タイムアウトを短くする', '処理中のメッセージが、ほかのタスクにも渡されます。タスクは増えません。')], '待ち時間の長い処理は、CPU 使用率ではなく、待ち件数でスケーリングします。')]),

dict(skill='5.4.4',
 t='|ELB のヘルスチェック|で、応答しない EC2 を自動で入れ替える',
 wrong='EC2 のステータスチェックだけを使う',
 right='ELB のヘルスチェックで入れ替える',
 need='アプリが応答しなくなった EC2 を、担当者を呼び出さずに数分で復旧したい',
 cmp='''
 u-=users:オンコール担当者 | e=ec2:Amazon EC2／応答しないアプリ! | l=alb:Application Load Balancer／出荷の依頼
 . | n+=ec2:Amazon EC2／新しいインスタンス | g=asg:Auto Scaling グループ／出荷管理アプリ
 - u>e bad 再起動; l>e bad; g>e dash 正常
 + l>e x; l>g 異常; g>n 起動''',
 prob='アプリが応答しなくても EC2 のステータスチェックは正常で、オンコール担当者が月に 11 回、夜中に再起動していた',
 key='「応答しない EC2 を自動で入れ替える」→ Auto Scaling グループで ELB のヘルスチェックを有効にする',
 kw=('ハードウェアの障害を、インスタンス ID を変えずに復旧したい', 'EC2 の自動復旧', 'システムステータスチェックの失敗が対象'),
 d='''場 朝 8 時の台数は、足りるようになりました。それでも、オンコール担当者は、月に 11 回、夜中に呼び出されています。
場 出荷管理アプリの処理が止まり、エラーも記録せずに応答しなくなります。再起動すると直るので、原因は調べられていません。
し EC2 のステータスチェックは、ハードウェア・ネットワーク・OS の状態を確認します。アプリの応答は確認しません。
し Auto Scaling グループは、既定では ELB のヘルスチェックの結果を使いません。グループの設定で有効にします。
ほ ALB だけでも、異常な EC2 にリクエストを送らなくなります。ただし台数は減ったままで、入れ替えは Auto Scaling グループが行います。
試 「応答しないコンテナを置き換える」→ ECS サービスは、ヘルスチェックに失敗したタスクを停止し、新しいタスクを起動します。''',
 fig=dict(title='異常な EC2 を入れ替え、|終了の前にログを保存|する', g='''
 u=users:オンコール担当者 | n=sns:Amazon SNS／通知 | c=cloudwatch:CloudWatch アラーム／異常な台数 | . | s=s3:Amazon S3／調査用のログ
 . | . | l=alb:Application Load Balancer／10 秒ごとに確認 | a=ec2:Amazon EC2／応答しないアプリ! | .
 . | m=ec2:Amazon EC2／新しいインスタンス | g=asg:Auto Scaling グループ／出荷管理アプリ | e=eventbridge:EventBridge ルール／終了の一時停止 | r=ssm:Systems Manager Automation／ログの取得
 [acct 物流アカウント] n c l a r m g e s
 l>a 1 x; l>g 2; g>m; g>e 3; e>r; r>a; r>s 4; l>c 5; c>n; n>u''', steps=['ALB が、10 秒ごとに /health を確認します。3 回続けて失敗した EC2 を、異常と判定します。', 'Auto Scaling グループが判定を受け取り、新しい EC2 を起動してから、異常な EC2 を終了します。', 'ライフサイクルフックが終了を一時停止し、EventBridge ルールがランブックを開始します。', 'Automation が EC2 からログを取得し、S3 に保存します。保存の後に、終了を再開します。', '入れ替えの後も異常な EC2 が残るときだけ、アラームがオンコール担当者に通知します。'], d='''し ヘルスチェックの猶予期間は、起動の後に判定を始めるまでの時間です。API の既定は 0 秒なので、アプリの初期化より長くします。
し ライフサイクルフックの待ち時間は、既定で 1 時間、範囲は 30 秒〜2 時間です。`CompleteLifecycleAction` を呼び出すと、すぐに再開します。
ほ ログを常に CloudWatch Logs に送信していれば、アプリのログの取得は不要です。メモリの状態など、停止すると消える情報だけを取得します。
試 「起動した直後の EC2 が、終了と起動を繰り返す」→ 猶予期間が、アプリの初期化の時間より短い状態です。
注 入れ替えると、EC2 のローカルのデータは失われます。セッションやファイルは、ElastiCache・DynamoDB・Amazon EFS などに保存します。'''),
 code=dict(title='|ELB のヘルスチェック|を有効にし、終了の前に 5 分待つ', sec='CloudFormation ・ EC2 Auto Scaling', cap='応答しない EC2 を入れ替え、終了の前にログを取得する時間を確保するテンプレート', lang='yaml', src='''ShippingAsg:
  Type: AWS::AutoScaling::AutoScalingGroup
  Properties:
    MinSize: "4"
    MaxSize: "24"
    VPCZoneIdentifier: !Ref PrivateSubnets3Az
    TargetGroupARNs: [ !Ref ShippingTargets ]
    HealthCheckType: ELB,EBS
    HealthCheckGracePeriod: 420
    LaunchTemplate:
      LaunchTemplateId: !Ref Template
      Version: !GetAtt Template.LatestVersionNumber
    InstanceMaintenancePolicy:
      { MinHealthyPercentage: 100, MaxHealthyPercentage: 120 }
SaveLogs:
  Type: AWS::AutoScaling::LifecycleHook
  Properties:
    AutoScalingGroupName: !Ref ShippingAsg
    LifecycleTransition: autoscaling:EC2_INSTANCE_TERMINATING
    HeartbeatTimeout: 300
    DefaultResult: CONTINUE''', marks=[(8, 'ELB,EBS', 'ALB の判定と EBS ボリュームの異常も、入れ替えの条件に加えます。'), (9, '420', '初期化の 6 分より長い 7 分間は、ヘルスチェックに失敗しても終了しません。'), (14, 'MinHealthyPercentage: 100', '新しい EC2 が正常になってから、異常な EC2 を終了します。')], d='''し EC2 のヘルスチェックは無効にできません。`ELB,EBS` と書いても、EC2 のステータスチェックの確認は続きます。
し `DefaultResult` は、待ち時間を過ぎたときの動作です。終了のフックでは、`CONTINUE` でも `ABANDON` でも EC2 は終了します。
ほ 最小を 90%、最大を 100% にすると、終了してから新しい EC2 を起動します。追加の台数は不要ですが、一時的に台数が減ります。
注 新しい起動テンプレートを反映するのは、これから起動する EC2 だけです。動作中の EC2 は、インスタンスの更新で入れ替えます。'''),
 table=dict(title='自動復旧の方法を、|障害が起きたリソース|で選ぶ', cols=['障害が起きたリソース', '検出する方法', '復旧する方法'], rows=[('EC2 のハードウェア', 'システムステータスチェック', '自動復旧'), ('EC2 で動くアプリ', 'ELB のヘルスチェック', 'Auto Scaling グループの入れ替え'), ('ECS のタスク', 'ELB・コンテナのヘルスチェック', 'ECS サービスのタスクの置き換え'), ('EKS の Pod', 'liveness probe', 'コンテナの再起動'), ('RDS のプライマリ', 'RDS の監視', 'マルチ AZ のフェイルオーバー')], hi=1, d='''し EKS で readiness probe に失敗した Pod は、再起動されず、Service の振り分けから外れます。
し EC2 の自動復旧は、対応するインスタンスタイプでは、既定で有効です。インスタンス ID と IP アドレスは変わりません。
ほ Lambda 関数には、ヘルスチェックも入れ替えもありません。失敗した呼び出しの再試行と、デッドレターキューで復旧します。
試 「1 つのアベイラビリティーゾーンだけで、応答が遅い」→ Amazon Application Recovery Controller のゾーンオートシフトで、振り分けから外します。'''),
 quiz=[('ALB のターゲットである Auto Scaling グループで、アプリが 500 エラーを返し続ける EC2 インスタンスが、入れ替えられずに残る。EC2 のステータスチェックは正常である。異常なインスタンスを自動で入れ替えるには、どうするか。', [('Auto Scaling グループのヘルスチェックの種類に、ELB を追加する', 'ALB が異常と判定したインスタンスも、入れ替えの対象になります。'), ('ステータスチェックの失敗でインスタンスを復旧する、CloudWatch アラームを作成する', 'ステータスチェックは正常なので、アラームは動きません。'), ('ALB のターゲットグループで、登録解除の遅延を短くする', '登録の解除を完了するまでの時間の設定です。インスタンスは入れ替えられません。'), ('Auto Scaling グループに、ターゲット追跡スケーリングポリシーを追加する', '負荷に合わせて台数を変える設定です。異常なインスタンスは残ります。')], 'アプリの異常で入れ替えるには、Auto Scaling グループで ELB のヘルスチェックを有効にします。'), ('ALB のヘルスチェックのパスで、データベースへの接続も確認している。データベースの応答が 1 分間遅くなると、Auto Scaling グループのすべてのインスタンスが異常と判定されて入れ替わり、停止が 25 分に延びた。どう直すか。', [('ヘルスチェックではアプリの応答だけを確認し、データベースは別のアラームで監視する', '共通の依存先の遅延ではインスタンスを入れ替えないので、停止が延びません。'), ('ヘルスチェックの猶予期間を、300 秒から 600 秒に延ばす', '起動した直後だけに効く設定です。動作中のインスタンスは入れ替わります。'), ('Auto Scaling グループの最小の台数を 2 倍にする', 'すべてが同じデータベースを使うので、増やした分も異常と判定されます。'), ('ヘルスチェックの間隔を、30 秒から 10 秒に短くする', '異常の判定が早くなり、短い遅延でも入れ替えが始まります。')], '入れ替えに使うヘルスチェックには、共通の依存先の確認を含めません。')]),

dict(skill='5.4.4',
 t='|デッドレターキュー|で、失敗した売上の取り込みを再実行する',
 wrong='3 回失敗したイベントを破棄する',
 right='デッドレターキューに残して再実行',
 need='一時的な失敗は自動で再試行し、直らない失敗は、原因を直した後に再実行したい',
 cmp='''
 s=s3:Amazon S3／売上のファイル | q+=sqs:Amazon SQS／取り込みのキュー | l=lambda:AWS Lambda／取り込み | d=aurora:Amazon Aurora／加盟店の支払い
 . | x+=sqs:デッドレターキュー／5 回失敗 | t-=tag:イベントを破棄! | .
 - s>l; l>d bad; l>t bad 3 回失敗
 + s>q; q>l; l>d; q>x''',
 prob='加盟店の売上のファイルの取り込みが 3 回失敗すると、イベントが破棄され、月末の支払いで 140 店分の不足が見つかった',
 key='「失敗した処理を失わない」→ Amazon SQS のキューで受け、デッドレターキューとリドライブを設定する',
 kw=('Kinesis の 1 件の不正なレコードで、同じシャードの処理が止まる', '再試行の上限とバッチの分割、失敗時の送信先', '既定では、保持期間が過ぎるまで再試行を続ける'),
 d='''場 応答しない EC2 は、自動で入れ替わるようになりました。次は、加盟店 2,000 店が送る、売上のファイルの取り込みです。
場 S3 のイベントで Lambda 関数を直接呼び出していました。データベースの障害で 3 回失敗したイベントは、記録も残らずに破棄されました。
し S3 からの呼び出しは非同期です。関数がエラーを返すと、Lambda は既定で 2 回再試行し、その後にイベントを破棄します。
し SQS のメッセージは、処理に成功して削除されるまで残ります。保持期間は既定で 4 日、最長 14 日です。
ほ 非同期の呼び出しのままでも、失敗時の送信先を設定すると、イベントを残せます。ただし、再実行の処理は自分で作ります。
試 「デッドレターキューのメッセージが、調査の前に消える」→ 標準キューの保持期間は、最初に送信した時刻から数えます。元のキューより長く設定します。''',
 fig=dict(title='失敗したメッセージを、|デッドレターキューから再実行|する', g='''
 u=users:加盟店／売上を送信 | s=s3:Amazon S3／売上のファイル | q=sqs:Amazon SQS／取り込みのキュー | l=lambda:AWS Lambda／取り込み | d=aurora:Amazon Aurora／加盟店の支払い
 . | . | x=sqs:デッドレターキュー／5 回失敗 | i=dynamodb:Amazon DynamoDB／処理済みのファイル | .
 o=users:運用の担当者 | n=sns:Amazon SNS／通知 | a=cloudwatch:CloudWatch アラーム／1 件以上 | . | .
 [acct 受発注アカウント] s q l d x i n a
 u>s; s>q 1; q>l; l>i 2; l>d 3; q>x 4 bad; x>a; a>n; n>o; o>x 5''', steps=['S3 のイベントを SQS のキューに保存します。データベースの障害の間も、メッセージは失われません。', '関数は、処理済みのファイルかを DynamoDB で確認します。2 回届いても、処理は 1 回です。', '関数が、売上を支払いのデータベースに保存します。10 件のうち失敗したメッセージだけを、キューに戻します。', '5 回失敗したメッセージは、デッドレターキューに移動します。1 件でもあれば通知します。', '担当者が原因を直し、リドライブで元のキューに戻すと、関数がもう一度処理します。'], d='''し 関数のタイムアウトは 1 分、可視性タイムアウトは 6 分です。可視性タイムアウトは、関数のタイムアウトの 6 倍以上が推奨されています。
し リドライブの API は `StartMessageMoveTask` です。1 秒あたりの件数を指定し、復旧した直後のデータベースの負荷を抑えます。
ほ 手順ごとの再試行と補償が必要な処理は、Step Functions で作ります。1 つの関数で終わる取り込みなら、SQS で足ります。
試 「失敗の原因を直した後、数千件を順番に再処理する」→ SQS のリドライブです。メッセージを読み取って送り直すコードは不要です。
注 失敗が 0 件でも、ファイルが届いていないことがあります。届いた店の数を、毎日、加盟店 2,000 店と照合します。'''),
 code=dict(title='|部分的なバッチ応答|で、失敗したメッセージだけを再試行する', sec='Python ・ AWS Lambda', cap='処理済みのファイルを除き、失敗したメッセージの ID だけを返す関数（Powertools）', lang='python', src='''
from aws_lambda_powertools.utilities.batch import (
    BatchProcessor, EventType, process_partial_response)
from aws_lambda_powertools.utilities.idempotency import (
    DynamoDBPersistenceLayer, IdempotencyConfig,
    idempotent_function)

processor = BatchProcessor(event_type=EventType.SQS)
store = DynamoDBPersistenceLayer(table_name="sales-import-done")
config = IdempotencyConfig(event_key_jmespath=
    "powertools_json(body).Records[0].s3.object.[key, eTag]")

@idempotent_function(data_keyword_argument="record",
    persistence_store=store, config=config)
def import_file(record):
    load_sales(record["body"])

def handler(event, context):
    config.register_lambda_context(context)
    return process_partial_response(event=event,
        record_handler=lambda r: import_file(record=r.raw_event),
        processor=processor, context=context)
''', marks=[(10, 'key, eTag', 'ファイルの名前と内容が同じなら、2 回目は処理しません。'), (15, 'load_sales', '例外が発生すると、このメッセージだけを失敗として扱います。'), (19, 'process_partial_response', '失敗したメッセージの ID だけを返します。成功した分は削除されます。')], d='''し イベントソースマッピングの `FunctionResponseTypes` に、`ReportBatchItemFailures` を設定します。設定しないと、返した ID は使われません。
し べき等性の記録は、既定で 1 時間後に期限が切れます。長く防ぐときは `expires_after_seconds` を変更します。
ほ キーに `messageId` を使うと、重複を除けない場合があります。リドライブしたメッセージや、S3 が 2 回送ったイベントは、ID が変わります。
注 処理の途中で関数がタイムアウトすると、10 件すべてが再試行されます。1 件ずつの処理時間を測り、バッチの件数を決めます。'''),
 table=dict(title='Lambda の失敗時の動作を、|呼び出しの種類|ごとに確認する', cols=['呼び出しの種類', '既定の再試行', '失敗したイベントの保存先'], rows=[('同期（API Gateway など）', 'なし。呼び出し元が再試行する', 'なし'), ('非同期（S3・SNS・EventBridge）', '2 回', '失敗時の送信先・DLQ'), ('SQS', '可視性タイムアウトの後に再試行', 'キューのデッドレターキュー'), ('Kinesis・DynamoDB Streams', '保持期間が過ぎるまで', '失敗時の送信先')], hi=2, d='''し 非同期の再試行は 0〜2 回、イベントを保持する時間は 60 秒〜6 時間で設定します。
し ストリームでは、再試行の回数・レコードの経過時間・バッチの分割を設定し、不正なレコードを切り離します。
ほ 関数の DLQ に残るのは、イベントだけです。失敗時の送信先には、エラーの内容も一緒に保存されます。
試 「関数に DLQ を設定したのに、SQS の失敗したメッセージが入らない」→ 関数の DLQ は、非同期の呼び出し用です。元のキューに `RedrivePolicy` を設定します。'''),
 quiz=[('Amazon S3 のイベントで起動する Lambda 関数が、データベースの 10 分間の障害で失敗し、イベントが失われた。障害の後に自動で処理を再開し、直らないイベントは調査のために残したい。どうするか。', [('S3 のイベントを Amazon SQS に送り、関数をキューから起動する。デッドレターキューも設定する', '障害の間はキューで待ち、直らないメッセージはデッドレターキューに残ります。'), ('関数の非同期の呼び出しで、再試行の回数を 2 回に設定する', '2 回は既定の値です。数分で再試行が終わり、10 分の障害ではイベントが破棄されます。'), ('S3 バケットのバージョニングを有効にする', 'ファイルは残りますが、どのイベントが未処理かは分からず、処理も再開しません。'), ('関数のタイムアウトを 30 分に延ばし、関数の中で再試行を続ける', '待つ間も料金がかかり、同時実行を使い続けます。直らないイベントも残りません。')], '失敗を残すには、SQS で受け、デッドレターキューを設定します。'), ('SQS のメッセージを 10 件ずつ処理する Lambda 関数が、batchItemFailures で、失敗したメッセージの ID を返している。しかし、失敗したメッセージは再試行されず、キューから消える。原因はどれか。', [('イベントソースマッピングで、ReportBatchItemFailures を有効にしていない', '返した ID が使われず、バッチの全体が成功と判断されて、10 件すべてが削除されます。'), ('キューの maxReceiveCount を、5 に設定している', '5 回まで再試行し、その後はデッドレターキューに移動します。すぐには消えません。'), ('可視性タイムアウトを、関数のタイムアウトより長くしている', '推奨される設定です。失敗したメッセージは、時間が過ぎると再試行されます。'), ('FIFO キューではなく、標準キューを使っている', '順序と重複の扱いの違いです。失敗したメッセージが消える原因ではありません。')], '部分的なバッチ応答は、イベントソースマッピングの設定も必要です。')]),

dict(skill='5.4.5',
 t='|パッチポリシー|で、EC2 90 台のパッチを 10% ずつ適用する',
 wrong='SSH で接続し、全台を同時に更新',
 right='10% ずつ適用し、失敗 2% で中止',
 need='本社から移した EC2 90 台に、業務を止めずにパッチを適用し、適用の状況を確認したい',
 cmp='''
 u=users:運用の担当者 | . | e-=ec2:Amazon EC2／90 台が同時に再起動! & g+=ec2:Amazon EC2／9 台ずつ更新
 . | p+=ssm:パッチポリシー／毎晩 2 時 | f+=ec2:Amazon EC2／81 台は稼働
 - u>e bad SSH で更新
 + u>p; p>g 10%; p>f dash 待機''',
 prob='緊急のパッチを SSH で適用したとき、90 台を同時に再起動し、倉庫の作業が 35 分間停止した。23 台は更新から漏れていた',
 key='「多数のサーバーに、台数を制限してパッチを適用する」→ パッチポリシーと、同時実行数・エラーのしきい値',
 kw=('1 つのアカウントで、パッチの前にアプリの停止とバックアップも実行したい', 'Systems Manager のメンテナンスウィンドウ', '複数の処理を、決めた時間帯に順番に実行する'),
 d='''場 失敗した処理も、デッドレターキューに残るようになりました。次は、EC2 のパッチの適用です。
場 本社から移した EC2 のうち 90 台は、Systems Manager の権限がなく、毎晩 2 時のパッチポリシーの対象外でした。担当者が SSH で更新しています。
し 対象にするには、SSM Agent と、インスタンスプロファイルの AmazonSSMManagedInstanceCore と、Systems Manager への通信経路が必要です。
し 同時実行数を 10% にすると、90 台を 9 台ずつ更新します。エラーのしきい値を 2% にすると、超えた時点で残りの適用を中止します。
ほ Amazon Inspector と AWS Config は、更新されていない EC2 を検出します。パッチを適用するのは Patch Manager です。
試 「踏み台サーバーと SSH のポートをなくす」→ Session Manager で接続します。インバウンドのポートも、SSH キーの管理も不要です。''',
 fig=dict(title='|検証 OU で確認|してから、本番の EC2 を 10% ずつ更新する', g='''
 . | v=ec2:Amazon EC2／検証用の EC2 | . | .
 p=ssm:パッチポリシー／毎晩 2 時 | e=ec2:Amazon EC2／最初の 9 台 | w=ec2:Amazon EC2／残りの 81 台 | r=s3:Amazon S3／適用の状況
 b=imagebuilder:EC2 Image Builder／更新済みの AMI | g=asg:Auto Scaling グループ／出荷管理アプリ | . | .
 [acct 管理アカウント] p [ou 検証 OU] v [acct 物流アカウント（本番 OU）] e w g [acct 共通ツールアカウント] b [acct 運用アカウント] r
 p>v 1; p>e 2; e>w 3 次の 9 台; w>r 4; b>g 5''', steps=['パッチポリシーが、検証 OU の EC2 に、公開の 1 日後に承認したパッチを適用します。', '本番 OU の EC2 には、公開の 3 日後に承認したパッチを、毎晩 2 時に 10% ずつ適用します。', '再起動が終わると、次の 9 台に進みます。失敗が 2% を超えると、残りの適用を中止します。', 'リソースデータの同期で適用の状況を S3 に集約し、更新されていない EC2 を毎週確認します。', 'Auto Scaling グループは、EC2 Image Builder で作った更新済みの AMI に入れ替えます。'], d='''し 閉じた VPC では、Systems Manager のインターフェイスエンドポイントと、Amazon S3 のゲートウェイエンドポイントを作ります。
し `RebootOption` の既定は RebootIfNeeded です。NoReboot にすると、次の再起動まで非準拠と表示されます。
ほ インスタンスの更新は、起動テンプレートの AMI を変えた後に、グループの EC2 を段階的に入れ替えます。動作中の OS は更新しません。
試 「年末セールの間は更新を止め、未適用の EC2 の確認は続けたい」→ パッチポリシーの操作を、スキャンだけに変更します。
注 異なるパッチベースラインで別のスキャンも実行すると、準拠の結果が最後のスキャンで上書きされます。スキャンは 1 つにまとめます。'''),
 code=dict(title='|同時に更新する割合|を、パッチポリシーに設定する', sec='CloudFormation ・ Systems Manager', cap='本番 OU に毎晩 2 時、10% ずつパッチを適用する、Quick Setup のテンプレート', lang='yaml', src='''
ProdPatchPolicy:
  Type: AWS::SSMQuickSetup::ConfigurationManager
  Properties:
    Name: prod-patch-policy
    ConfigurationDefinitions:
      - Type: AWSQuickSetupType-PatchPolicy
        Parameters:
          PatchPolicyName: prod-patch-policy
          SelectedPatchBaselines: !Ref BaselineJson
          ConfigurationOptionsPatchOperation: ScanAndInstall
          # UTC で指定（日本時間の 1 時にスキャン、2 時に適用）
          ConfigurationOptionsScanValue: cron(0 16 * * ? *)
          ConfigurationOptionsInstallValue: cron(0 17 * * ? *)
          RebootOption: RebootIfNeeded
          RateControlConcurrency: 10%
          RateControlErrorThreshold: 2%
          TargetOrganizationalUnits: !Ref ProdOuId
          TargetRegions: ap-northeast-1
''', marks=[(10, 'ScanAndInstall', '既定の Scan は確認だけです。適用するには、この値を指定します。'), (15, '10%', '同時に更新する割合です。残りの 90% は、業務を続けます。'), (16, '2%', '失敗した割合がこの値を超えると、残りの適用を中止します。')], d='''し スケジュールは UTC で指定します。17:00 は、日本時間の翌日の 2 時です。
し `SelectedPatchBaselines` には、OS ごとのパッチベースラインの ID と名前を、JSON で指定します。
ほ メンテナンスウィンドウでは、タスクの `MaxConcurrency` と `MaxErrors` が同じ役割です。1 つのアカウントとリージョンだけが対象です。
注 `TargetRegions` にないリージョンの EC2 には適用されません。DR で大阪に起動した EC2 を更新するには、`ap-northeast-3` も追加します。'''),
 table=dict(title='Systems Manager の機能を、|実行する作業|で選ぶ', cols=['実行する作業', '選ぶ機能', '特徴'], rows=[('組織の EC2 にパッチを適用する', 'パッチポリシー', 'OU とリージョンを一括で指定'), ('決めた時間帯に、複数の処理を行う', 'メンテナンスウィンドウ', '1 アカウント・1 リージョン'), ('1 つのコマンドを多数の EC2 で行う', 'Run Command', '同時実行数を制限'), ('EC2 の設定を同じ状態に保つ', 'State Manager', 'スケジュールで繰り返し適用'), ('承認や分岐のある手順を行う', 'Automation', 'AWS の API も呼び出せる')], hi=0, d='''し Run Command は、EC2 の OS の中でコマンドを実行します。Automation は、EC2 の停止やスナップショットの作成などの API も呼び出します。
し State Manager の関連付けは、後から加わったマネージドノードにも、条件が合えば自動で適用されます。
ほ OS の中を対話しながら調べるときは、Session Manager を使います。操作のログを、S3 か CloudWatch Logs に保存できます。
試 「すべての EC2 に CloudWatch エージェントを入れ、設定を維持する」→ State Manager です。1 回だけなら、Run Command で足ります。'''),
 quiz=[('40 のアカウントの EC2 に、同じ基準でパッチを適用する。同時に更新する台数を制限し、失敗が増えたら中止したい。新しく作るアカウントにも、自動で適用する必要がある。運用の負担が最も少ない方法はどれか。', [('Systems Manager のパッチポリシーを組織に適用し、同時実行数とエラーのしきい値を設定する', 'OU を対象にするので、新しいアカウントにも同じ設定が適用されます。'), ('各アカウントに、AWS-RunPatchBaseline を実行するメンテナンスウィンドウを作る', '台数は制限できますが、アカウントとリージョンごとに作成と管理が必要です。'), ('Amazon Inspector を組織で有効にし、重大な検出結果を EventBridge で通知する', '脆弱性の検出と通知を行う構成です。パッチは適用されません。'), ('EC2 Image Builder で更新済みの AMI を作り、全アカウントに共有する', '動作中の EC2 は更新されません。入れ替える処理が、アカウントごとに必要です。')], '組織全体のパッチの適用は、パッチポリシーで設定します。'), ('プライベートサブネットの EC2 20 台が、Systems Manager のマネージドノードとして表示されない。SSM Agent は動いており、インスタンスプロファイルには AmazonSSMManagedInstanceCore がある。サブネットからインターネットへの経路はない。どう直すか。', [('VPC に、Systems Manager のインターフェイスエンドポイントを作る', 'SSM Agent が、インターネットを通らずに Systems Manager に接続できます。'), ('EC2 のセキュリティグループで、インバウンドの 443 番ポートを許可する', 'SSM Agent の側から接続します。EC2 へのインバウンドの許可は不要です。'), ('インスタンスプロファイルに、AmazonSSMFullAccess を追加する', '権限は足りています。Systems Manager への通信経路がない問題は残ります。'), ('カスタムのパッチベースラインを、既定のベースラインに設定する', '承認するパッチの条件です。接続できていない EC2 には適用されません。')], 'マネージドノードには、SSM Agent・権限・通信経路の 3 つが必要です。')]),

dict(skill='5.4.5',
 t='|Automation ランブック|で、障害対応の手順を自動化する',
 wrong='手順書を見ながら手動で対応する',
 right='ランブックを承認の後に実行する',
 need='よく起きる障害の対応を、承認と実行の記録を残しながら自動化したい',
 cmp='''
 u=users:オンコール担当者 | n=sns:Amazon SNS／通知 | b+=eventbridge:EventBridge ルール／アラームを検知 | a=cloudwatch:CloudWatch アラーム／注文の遅延
 . | k-=elasticache:Amazon ElastiCache／本番を誤って削除! | r+=ssm:AWS Systems Manager／ランブック | t=ecs:Amazon ECS／注文のタスク
 t>a dash
 - a>n; n>u; u>k bad
 + a>b; b>r; r>n 承認の依頼; n>u; r>t''',
 prob='オンコール担当者が 38 ページの手順書の接続先を読み違え、本番の ElastiCache のキャッシュを削除し、応答が 20 分間遅れた',
 key='「アラームから復旧の手順を自動で実行する」→ EventBridge ルールと、Systems Manager Automation のランブック',
 kw=('原因の分からない障害で、メトリクスとログから原因を特定したい', 'AWS Ops Agent（旧 AWS DevOps Agent）', '決まった手順の実行は、Automation で行う'),
 d='''場 パッチの適用も自動になりました。残る手作業は夜中の障害対応で、1 件に平均 34 分かかります。
場 よく起きる 6 種類の障害が、対応の 8 割を占めています。手順は決まっていますが、接続先は担当者が手で入力していました。
し ランブックは、実行する操作と順番を定義した文書です。入力できる値を制限し、途中に承認のステップを入れられます。
し 実行のたびに、入力した値・承認した担当者・各ステップの結果が、履歴に残ります。障害の後の振り返りに使えます。
ほ AWS Lambda でも復旧の操作を自動化できます。ただし、承認を待つ処理と履歴の画面は、自分で開発します。
試 「AWS Config の違反を、承認なしで自動で直す」→ Config ルールの修復アクションに、同じ Automation ランブックを指定します。''',
 fig=dict(title='|診断・承認・復旧・確認|を、1 つのランブックで実行する', g='''
 . | n=sns:Amazon SNS／承認の依頼 | a=cloudwatch:CloudWatch アラーム／注文の遅延 | e=eventbridge:EventBridge ルール／アラームを検知 | l=lambda:AWS Lambda／Webhook を送信
 u=users:オンコール担当者 | . | r=ssm:Systems Manager Automation／共有のランブック | . | d=devopsagent:AWS Ops Agent／原因の調査
 . | o=ssm:OpsCenter／対応の記録 | t=ecs:Amazon ECS／注文のタスク | . | .
 [acct 通販アカウント] n a e r o t [acct 運用アカウント] l d
 a>e; e>r 1; r>o 2; e>l 3; l>d; r>n 4; n>u; u>r 承認; r>t 5''', steps=['アラームの状態が変わると、EventBridge ルールが、障害の種類に合うランブックを開始します。', 'ランブックは最初に状態を調べ、結果を OpsCenter に記録します。変更しないので、承認は不要です。', '決まった手順のない障害では、Lambda 関数が Webhook を送り、AWS Ops Agent が原因を調査します。', '業務に影響する操作の前に、SNS で承認を依頼します。承認されるまで、次に進みません。', '注文のタスクを入れ替え、アラームが OK に戻るかを確認します。戻らなければ、失敗で終了します。'], d='''し ランブックは運用アカウントで管理し、各アカウントに共有します。共有できるのは、同じリージョンの最大 1,000 アカウントです。
し 最初のステップで `DescribeAutomationExecutions` を呼び出し、直近の 1 時間に 2 回実行していれば停止します。繰り返しの実行を防ぐ設定です。
ほ AWS Ops Agent は、原因と復旧策を示します。リソースを変更する操作は既定で無効で、有効にしても実行の前に承認が必要です。
試 「複数のアカウントで、同じランブックを一括で実行する」→ Automation の実行で、対象のアカウントとリージョン（TargetLocations）を指定します。
注 Systems Manager Incident Manager は、2025-11-07 に新規の受付を終了しました。オンコールの呼び出しには、PagerDuty などを使います。'''),
 code=dict(title='|承認のステップ|の後に、ECS のタスクを入れ替える', sec='YAML ・ Systems Manager', cap='承認の後に ECS のタスクを入れ替え、アラームが OK に戻るまで待つランブック', lang='yaml', src='''schemaVersion: "0.3"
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
      PropertySelector: "$.MetricAlarms[0].StateValue" }''', marks=[(5, 'allowedValues', '入力できるサービスを 2 つに制限し、接続先の誤りを防ぎます。'), (8, 'aws:approve', '担当者の承認を待ちます。15 分以内に承認がなければ、失敗で終了します。'), (18, '600', '10 分以内に OK に戻らなければ、ランブックを失敗で終了します。')], d='''し `aws:approve` の待ち時間は、既定で 7 日、最長 30 日です。`MinRequiredApprovals` で、必要な承認の数を指定できます。
し 承認の依頼に使う SNS トピックの名前は、`Automation` で始める必要があります。
ほ `aws:executeAwsApi` は、AWS の API を 1 回呼び出します。条件で分けるときは `aws:branch`、値の計算には `aws:executeScript` を使います。
注 `assumeRole` のロールには、手順で使う API だけを許可します。実行した担当者は、このロールの権限で操作できるためです。'''),
 table=dict(title='障害対応に使う機能を、|対応の段階|で選ぶ', cols=['対応の段階', '選ぶ機能', '特徴'], rows=[('決まった復旧の手順を実行する', 'Systems Manager Automation', '承認とレート制御を設定できる'), ('問題の状況と担当者を記録する', 'OpsCenter の OpsItem', '重複した問題を 1 件にまとめる'), ('原因を調査する', 'AWS Ops Agent', 'メトリクス・ログ・変更を関連付ける'), ('複数のサービスの処理をつなぐ', 'AWS Step Functions', '分岐・並列・再試行を定義する'), ('オンコール担当者を呼び出す', 'PagerDuty などの製品', 'Incident Manager は新規の受付を終了')], hi=0, d='''し OpsItem には、関連するランブックを登録できます。担当者は、OpsItem の画面からランブックを実行できます。
し EventBridge ルールのターゲットには、Automation のほかに、SNS・Lambda 関数・Step Functions も指定できます。
ほ CloudWatch アラームのアクションでも、EC2 の再起動や OpsItem の作成ができます。複数の手順や承認が必要なら、Automation を使います。
試 「AWS の障害の影響を、自社のリソースごとに確認する」→ AWS Health です。イベントを EventBridge ルールで受け取り、対応を開始します。'''),
 quiz=[('CloudWatch アラームが発生したら、診断の情報を集め、担当者が承認した後に、決まった復旧の操作を実行したい。入力できる値を制限し、実行の履歴も残す。開発する量を最も少なくするには、どうするか。', [('EventBridge ルールから、aws:approve を含む Automation のランブックを開始する', '診断・承認・実行・履歴を、1 つのランブックで管理できます。入力の値も制限できます。'), ('CloudWatch アラームから Lambda 関数を呼び出し、復旧の操作を実行する', '承認を待つ処理と、実行の履歴を確認する仕組みを、自分で開発する必要があります。'), ('Systems Manager の State Manager に、復旧の操作を関連付けとして登録する', '設定をスケジュールで適用する機能です。アラームの発生に合わせて開始しません。'), ('EventBridge ルールから SNS に通知し、担当者が Session Manager で接続して操作する', '操作は手動のままです。入力の誤りを防げません。')], '決まった復旧の手順は、承認を含む Automation ランブックにします。'), ('Automation のランブックが、応答の遅延のアラームで ECS のタスクを入れ替える。データベースの障害のとき、5 分ごとに実行されてデータベースへの接続が集中し、復旧が遅れた。どう直すか。', [('1 時間の実行回数を制限し、データベースのアラームの発生中は担当者に引き継ぐ', '入れ替えで直らない原因のときに、修復が負荷を増やすことを防ぎます。'), ('ランブックのレート制御で、MaxConcurrency を 1 に設定する', '1 回の実行で、同時に処理する対象の数です。5 分ごとの繰り返しは止まりません。'), ('アラームのしきい値を下げ、応答の遅延を早く検出する', 'ランブックが、さらに頻繁に実行されます。'), ('ランブックの assumeRole のロールに、データベースを再起動する権限を追加する', '権限を増やしても、手順は変わりません。タスクの入れ替えを繰り返します。')], '自動の修復には、実行の条件と回数の上限を設定します。')])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', 'クォータの使用率とアプリの遅延を、アラームで検出する'),
 ('asg', 'Amazon EC2 Auto Scaling', '負荷を予測して台数を増やし、異常な EC2 を入れ替える'),
 ('alb', 'Elastic Load Balancing', 'ヘルスチェックで、アプリが応答しない EC2 を判定する'),
 ('sqs', 'Amazon SQS', '取り込みの依頼と、失敗した処理のメッセージを保存する'),
 ('lambda', 'AWS Lambda', '売上のファイルを取り込み、失敗した分だけを再試行する'),
 ('eventbridge', 'Amazon EventBridge', 'アラームの状態の変化を受け取り、ランブックを開始する'),
 ('ssm', 'AWS Systems Manager', 'パッチの適用と、承認付きの障害対応を自動で実行する'),
 ('devopsagent', 'AWS Ops Agent（旧 AWS DevOps Agent）', '決まった手順のない障害の原因を調査する')]
SOURCES = ['https://docs.aws.amazon.com/servicequotas/latest/userguide/configure-cloudwatch.html|Service Quotas と CloudWatch アラーム',
 'https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/circuit-breaker.html|サーキットブレーカーパターン',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html|EC2 Auto Scaling の予測スケーリング',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html|Auto Scaling グループのヘルスチェック',
 'https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html|Lambda の非同期の呼び出しのエラー処理',
 'https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html|Lambda の SQS イベントソースのエラー処理',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-policies.html|Patch Manager のパッチポリシー',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/automation-action-approve.html|Automation の aws:approve アクション',
 'https://docs.aws.amazon.com/devopsagent/latest/userguide/whats-new.html|AWS Ops Agent の更新情報']
