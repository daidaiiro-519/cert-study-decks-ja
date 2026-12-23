# -*- coding: utf-8 -*-
"""SAP-C03 分野3 その1（タスク 3.1：コンピューティングの費用の最適化）の原稿。"""
META = dict(id='sap-3a',
 task='3.1',
 title='計算の費用の設計',
 part_title='分野3 その1',
 task_ja='費用を最適化したコンピューティングを設計する',
 hero=('使い方に合わせて、', '買い方を変える'),
 hero_sub='AWS Compute Optimizer・AWS Graviton・AWS Step Functions・Savings Plans・スポットインスタンス・キャパシティ予約・AWS Batch・Amazon Bedrock',
 intro='セキュリティの構成が整い、次はコストです。月 7,000 万円のうち 4,200 万円を占める計算のコストを、大きさ・料金モデル・AI の推論の順に、7 つのケースで下げます。',
 how_title='計算のコストは、|大きさ → 料金モデル → AI の推論|の順に下げる',
 how=[('1. 大きさと種類', 'blue', 'computeoptimizer:Compute Optimizer|大きさを提案 -> asg:EC2 Auto Scaling|台数を増減', ['先に、使用量に合わせて大きさと台数を減らします。', 'CPU を Graviton に変え、料金を下げます。', '短い処理は、Express ワークフローで実行します。']), ('2. 料金モデル', 'purple', 'savingsplans:Savings Plans|常に使う分 -> spot:スポット|中断できる処理', ['常に使う分は、Savings Plans でコミットします。', '中断できる処理は、スポットで動かします。', '必ず起動する EC2 は、容量を予約します。']), ('3. AI の推論', 'green', 'bedrock:バッチ推論|急がない処理 -> elasticache:キャッシュ|同じ入力と回答', ['急がない推論は、バッチ推論で半額にします。', '同じ長い入力は、キャッシュから読み取ります。', '簡単な質問は、小型のモデルで回答します。'])],
 goal='EC2 を使用量に合わせて減らし、割引を適用した構成',
 back='7 つの間違いを直した構成',
 closing=('使用量に合わせて減らし、', '残りに割引を適用する'),
 rules=[('コミットメントは、大きさの見直しの後に買う', '余ったサーバーに、1 年や 3 年の支払いを続けない'), ('常時・変動・中断可能に分けて購入する', 'Savings Plans・オンデマンド・スポットを使い分ける'), ('AI の推論は、待てる時間で方式を選ぶ', '急がない処理は、バッチ推論か Flex ティアにする')],
 next='次は「分野3 その2・ネットワークの費用」（タスク 3.2）',
 terms={'ライトサイジング': '実際の使用量に合わせて、リソースの種類と大きさを変えること（適切なサイジング）', 'トークン': '基盤モデルが文章を分割して処理する単位。Bedrock の料金は、入力と出力のトークン数で決まる', 'インスタンスクラス': 'RDS や Aurora のデータベースの、CPU とメモリの大きさの種類（db.m8g.large など）', 'コミットメント': '1 年か 3 年の間、決めた額か量の利用を契約し、代わりに割引を受けること', '利用率': 'Savings Plans では、コミットした額のうち、実際に使った額の割合', 'パフォーマンスリスク': '提案された種類で、CPU やメモリなどが不足する可能性を示す、Compute Optimizer の値', '状態遷移': 'Step Functions のワークフローで、1 つのステップが完了すること。標準ワークフローの料金の単位', '標準ワークフロー': '最長 1 年の処理を 1 回だけ実行し、状態遷移の回数で課金する、Step Functions の種類', 'スケジュールされたスケーリング': '指定した日時に、Auto Scaling グループの最小・最大・希望する容量を変える機能', 'マルチアーキテクチャイメージ': 'x86 用と arm64 用のコンテナイメージを、1 つのタグにまとめたイメージ', 'Compute Savings Plans': 'EC2・Fargate・Lambda に、種類やリージョンに関係なく適用される Savings Plans', 'EC2 Instance Savings Plans': 'インスタンスファミリーとリージョンを固定し、EC2 だけに適用される Savings Plans', '配分戦略': '複数の種類と AZ の中から、起動するスポットインスタンスを選ぶ基準', 'ジョブキュー': 'AWS Batch で、送信されたジョブを、実行できるようになるまで保存する場所', 'コンピューティング環境': 'AWS Batch で、ジョブを実行する EC2 や Fargate の種類・台数・購入オプションを決めた設定', 'Capacity Blocks': '開始日と期間を指定して、機械学習用の GPU インスタンスの容量を予約する購入オプション', 'GB 秒': 'メモリの量（GB）と実行時間（秒）を掛けた、Lambda や Express ワークフローの料金の単位', 'ルーティング': 'ここでは、質問の難しさに合わせて、使うモデルを選ぶこと', 'オンデマンド': '契約の期間を決めず、使った時間や量だけ、割引のない料金を払う購入オプション', 'スポット': 'スポットインスタンス。EC2 の余剰の容量を使い、2 分前の通知で中断されることがある購入オプション', 'Express': 'Express ワークフロー。最長 5 分の短い処理を大量に実行する、Step Functions の種類', '重み': 'ここでは、ALB がターゲットグループごとに、リクエストを分ける割合', 'モデル蒸留': '大型のモデルの回答を使って、小型のモデルを学習させ、料金を下げる方法'},
 d_how='''章 タスク 3.1 で問われるのは、購入オプションの選択、コストを抑えるアーキテクチャ、適切なサイジングとスケーリング、AI の推論のコストの 4 つです。
章 先に使用量を減らし、残った量に割引を適用します。余った分まで 1 年や 3 年のコミットメントを購入すると、台数を減らしても支払いが続きます。
読 左の列から右の列へ進みます。中央の列でコミットする額は、左の列の見直しが終わった後の利用額で決めます。''',
 d_task='''章 Compute Optimizer と EC2 Auto Scaling で、EC2 の大きさと台数を使用量に合わせます。
章 Savings Plans・スポットインスタンス・キャパシティ予約を、処理の条件で使い分けます。
章 Amazon Bedrock のサービスティア・バッチ推論・プロンプトキャッシュで、AI の推論のコストを下げます。
読 ケース 1〜3 が大きさと種類、ケース 4・5 が料金モデル、ケース 6・7 が AI の推論です。''',
 goal_g='''
 . | c=computeoptimizer:AWS Compute Optimizer／大きさの提案#1 | p=savingsplans:Savings Plans／最低の利用額#4 | k=capres:キャパシティ予約／月末の決算#5 | .
 u=users:店舗とお客様 | l=alb:Application Load Balancer／振り分け | e=ec2:Amazon EC2／販売管理アプリ 2〜20 台#1,2 | b=batch:AWS Batch／夜間の画像処理 | s=spot:スポットインスタンス／複数の種類#5
 . | a=apigw:Amazon API Gateway／照会とチャット | x=sfn:AWS Step Functions／Express：在庫の照会#3 | v=s3:Amazon S3／レビュー 200 万件 | t=bedrock:バッチ推論／レビューの分類#6
 . | . | f=lambda:AWS Lambda／通販のチャット | m=bedrock:プロンプトキャッシュ／1 万トークンの規則#7 | .
 [acct 管理アカウント] c p [acct 会計アカウント] k [acct 通販アカウント] l e a x f [acct データアカウント] b s [acct AI 共通アカウント] v t m
 c>e dash; p>e dash 割引; p>k dash; u>l; l>e; u>a; a>x; a>f; f>m; b>s; v>t''',
 d_goal='''章 販売管理アプリの EC2 は、大きさと台数を見直してから Graviton に変え、最後に Savings Plans の割引を適用しました。
章 処理の条件で料金を分けました。中断できる画像処理はスポット、必ず動かす決算はキャパシティ予約、急がない分類はバッチ推論です。
読 上の段が、大きさの提案と割引と容量の予約です。中央の左が通販アカウントのアプリ、右が夜間のバッチ処理です。
読 下の右側が AI の推論です。チャットは規則をキャッシュし、レビューの分類は S3 からまとめて処理します。''',
 no=('分類', '標準', '環境', 'アーキテクチャ', '推論', 'リクエスト', 'リソース', 'イメージ', 'コスト', 'テスト', 'InstanceTypes', 'EXPRESS', '再購入'))
CASES = [
dict(skill='3.1.3',
 t='|Compute Optimizer|で、EC2 の大きさと台数を見直す',
 wrong='年末の最大の負荷で台数を固定する',
 right='実測で大きさを決め、台数を増減する',
 need='EC2 の大きさと台数を実際の使用量に合わせ、夜間と休日のコストも減らしたい',
 cmp='''
 u=users:社員と店舗 | l=alb:振り分け | e-=ec2:40 台で固定 & f+=ec2:2〜20 台で増減
 . | . | c+=computeoptimizer:大きさの提案
 - u>l; l>e bad CPU 9%
 + u>l; l>f CPU 50%; c>f dash''',
 prob='年末の最大の負荷に合わせた m5.4xlarge の 40 台が、夜間も休日も動き、CPU 使用率の平均は 9% だった',
 key='「使用率が低い」→ Compute Optimizer で大きさを見直す。「時刻が決まった負荷」→ スケジュールされたスケーリング',
 kw=('CPU 使用率を一定に保つように、台数を自動で増減したい', 'ターゲット追跡スケーリング', '目標値を決めると、台数は自動で計算される'),
 d='''場 セキュリティの構成が整いました。次に社長から、月 7,000 万円の AWS のコストを、3 割減らすように求められます。
場 経理は 3 年の Savings Plans を提案しました。しかし調べると、販売管理アプリの EC2 40 台は、ほとんど使われていません。
し Compute Optimizer は、既定で過去 14 日のメトリクスを分析します。期間は 32 日か 93 日に変更でき、93 日は有料です。
ほ Cost Optimization Hub は、大きさの見直しや Savings Plans などの提案を集約し、削減額で比較します。性能の詳しい分析は Compute Optimizer で行います。
試 「年末だけ負荷が高いアプリを、14 日の分析だけで小さくした」→ 年末に容量が不足します。分析の期間に入らない負荷は、別に見積もります。''',
 fig=dict(title='EC2 の|大きさを実測で決めて|から、台数を増減する', g='''
 b=users:基盤チーム | c=computeoptimizer:AWS Compute Optimizer／大きさの提案 | . | w=cloudwatch:Amazon CloudWatch／CPU とメモリ
 . | t=ec2:起動テンプレート／m5.2xlarge | g=asg:EC2 Auto Scaling／2〜20 台 | .
 u=users:社員と店舗 | l=alb:Application Load Balancer／振り分け | e=ec2:Amazon EC2／販売管理アプリ | .
 [acct 通販アカウント] * -b -u
 u>l; l>e; e>w 1; w>c 2; c>b; b>t 3; t>g; g>e 4; w>g 5''', steps=['CloudWatch エージェントが、メモリの使用率も送信します。EC2 の標準のメトリクスには、メモリがありません。', 'Compute Optimizer が 14 日のメトリクスを分析し、大きさの候補を最大 3 つ示します。', '基盤チームが 1 台で試し、起動テンプレートを m5.4xlarge から m5.2xlarge に変更します。', 'EC2 Auto Scaling が、台数の下限を 8 時 30 分に 6 台、23 時に 2 台に変更します。', '負荷が高い日は、CPU 使用率 50% を保つように、最大 20 台まで増やします。'], d='''し 提案にはパフォーマンスリスクが付きます。CPU やメモリなどが不足する時間の割合から計算した値で、低い候補から試します。
し スケーリングポリシーがない Auto Scaling グループには、種類と大きさを提案します。ポリシーがあると、新しい世代への変更が中心になります。
ほ 予測スケーリングは、既定では予測だけを行います（ForecastOnly）。精度を確認してから、台数も変える ForecastAndScale にします。
試 「起動に時間がかかり、急な負荷に間に合わない」→ 予測スケーリングか、初期化済みの EC2 を待機させるウォームプールです。
注 メモリのメトリクスがないと、Compute Optimizer はメモリを減らす提案を避けます。メモリが余っていることに気づけません。'''),
 code=dict(title='|時刻と CPU 使用率|で、EC2 の台数を増減する', sec='CloudFormation ・ Auto Scaling', cap='朝と夜に台数の下限を変え、CPU 使用率を 50% に保つテンプレート', lang='yaml', src='''MorningUp:
  Type: AWS::AutoScaling::ScheduledAction
  Properties:
    AutoScalingGroupName: !Ref SalesAsg
    Recurrence: "30 8 * * *"
    TimeZone: Asia/Tokyo
    MinSize: 6
NightDown:
  Type: AWS::AutoScaling::ScheduledAction
  Properties:
    { AutoScalingGroupName: !Ref SalesAsg, MinSize: 2,
      Recurrence: "0 23 * * *", TimeZone: Asia/Tokyo }
KeepCpu50:
  Type: AWS::AutoScaling::ScalingPolicy
  Properties:
    AutoScalingGroupName: !Ref SalesAsg
    PolicyType: TargetTrackingScaling
    TargetTrackingConfiguration:
      PredefinedMetricSpecification:
        { PredefinedMetricType: ASGAverageCPUUtilization }
      TargetValue: 50''', marks=[(7, 'MinSize: 6', '下限だけを変えます。負荷が高ければ、CPU の目標値に合わせてさらに増えます。'), (11, 'MinSize: 2', '23 時以降は 2 台まで減らし、2 つの AZ に 1 台ずつ配置します。'), (21, '50', '目標値が低いと台数が余り、高いと急な増加に対応できません。')], d='''し `Recurrence` は cron の形式です。`TimeZone` を省くと UTC になり、日本時間から 9 時間ずれます。
し ターゲット追跡スケーリングは、台数を増やすアラームと減らすアラームを、CloudWatch に自動で作成します。
ほ スケジュールで `DesiredCapacity` を決めると、その時点の負荷に関係なく台数が変わります。`MinSize` だけを変えると、負荷に応じた増減と両立します。
注 `DefaultInstanceWarmup` を設定しないと、起動した直後の EC2 の CPU 使用率も平均に入り、台数を増やしすぎることがあります。'''),
 table=dict(title='|負荷のパターン|ごとに、スケーリングの方法を選ぶ', cols=['負荷のパターン', '選ぶ方法', '設定の要点'], rows=[('CPU 使用率などを一定に保つ', 'ターゲット追跡スケーリング', '目標値を 1 つ決める'), ('開店や月末など、時刻が決まっている', 'スケジュールされたスケーリング', '時刻ごとに下限を変える'), ('毎日の周期があり、起動が遅い', '予測スケーリング', '予測の精度を確認してから有効にする'), ('しきい値を超えた大きさで、増やす台数を変える', 'ステップスケーリング', '超えた幅の段階ごとに台数を決める'), ('中断してよいコンテナのタスク', 'Fargate Spot', '通常の Fargate との割合を決める')], hi=1, d='''し Fargate Spot は、ECS のキャパシティープロバイダー戦略で使います。`base` で通常の Fargate の最低数を決め、残りを `weight` の割合で分けます。
し 1 つの Auto Scaling グループに複数のポリシーがあるときは、台数が最も多くなるポリシーの結果が使われます。
ほ ウォームプールは、初期化済みの EC2 を停止した状態で待機させます。停止中に料金がかかるのは、EBS ボリュームなどだけです。
試 「中断に対応できるステートレスなタスクを、サーバーを管理せずに安く実行する」→ Fargate Spot です。'''),
 quiz=[('300 アカウントの組織で、EC2・EBS・Lambda の大きさの過不足を調べたい。メモリを多く使うアプリの性能の低下は避けたい。最も少ない運用の負担で行うには、どうするか。', [('Compute Optimizer を組織全体で有効にし、CloudWatch エージェントでメモリも測定する', '全アカウントの使用量を分析し、大きさの候補とパフォーマンスリスクを示します。'), ('AWS Trusted Advisor のチェックで見つかった、使用率の低い EC2 をすべて停止する', '停止するとアプリが使えません。必要な大きさも、メモリの不足も分かりません。'), ('AWS Cost Explorer で EC2 のコストを比較し、高い順に 1 つ小さいサイズへ変更する', '金額だけでは、CPU やメモリが余っているかを判断できません。'), ('Cost Optimization Hub だけを有効にし、削減額の大きい提案から適用する', '提案を集約する機能です。大きさの分析には Compute Optimizer が要り、メモリも測定されません。')], '大きさの見直しは、メモリも含めた実測で判断します。'), ('社内の予約システムは、毎朝 9 時に利用が 10 倍になる。ターゲット追跡スケーリングを設定しているが、9 時から 15 分間は応答が遅い。EC2 の起動と初期化に 8 分かかる。コストの増加を抑えて解決するには、どうするか。', [('スケジュールされたスケーリングで、9 時より前に台数の下限を上げる', '利用が増える前に、起動が終わります。台数を増やすのは、必要な時間だけです。'), ('ターゲット追跡スケーリングの CPU 使用率の目標値を、90% に上げる', '台数を増やし始める時点が、さらに遅くなります。'), ('Auto Scaling グループの最小の台数を、終日 9 時の台数にする', '応答は速くなりますが、ほかの時間の台数が余ります。'), ('Auto Scaling グループのインスタンスの更新を、毎朝 9 時に実行する', '起動テンプレートの変更を、既存の EC2 に反映する機能です。台数は増えません。')], '時刻が決まった負荷には、必要になる前に台数を増やします。')]),

dict(skill='3.1.2',
 t='|AWS Graviton|への移行で、同じ処理のコストを下げる',
 wrong='7 年前の世代の x86 を使い続ける',
 right='変更の少ない順に Graviton へ移す',
 need='アプリの変更を最小にして、同じ処理の計算のコストを下げたい',
 cmp='''
 u=users:社員とお客様 | l=alb:振り分け | e-=ec2:m5 & f+=ec2:m8g
 . | t-=fargate:x86 のタスク & g+=fargate:arm64 のタスク | d-=rds:db.m5 & r+=rds:db.m8g
 - u>l; l>e; l>t; e>d
 + u>l; l>f; l>g; f>r''',
 prob='7 年前の世代の x86（m5）を使い続け、同じ処理に、新しい世代の Graviton の 1.6 倍のコストを払っていた',
 key='「Linux のコンテナ・Java や Python・RDS」＋「少ない変更でコストを下げる」→ Graviton（arm64）への移行',
 kw=('コードを変更せずに、RDS for MySQL のコストを下げたい', 'db.m8g などのインスタンスクラスに変更', '変更の適用時に、短い停止がある'),
 d='''場 販売管理アプリの EC2 は、m5.2xlarge の 2〜20 台に減りました。しかし m5 は、7 年前に選んだ x86 の世代です。
場 基盤チームは Graviton を検討しましたが、「動かないライブラリがあるかもしれない」と考え、RDS も通販サイトの Fargate も x86 のままです。
し Graviton のインスタンスは、同等の x86 のインスタンスより料金が最大 20% 低く、1 台で処理できる量も新しい世代ほど増えます。
ほ x86 専用のライブラリがあるアプリは、同じ x86 の新しい世代（m7i など）に変更します。1 台で処理できる量が増え、台数を減らせます。
試 Lambda 関数も対象です。アーキテクチャを arm64 に変更すると、実行時間の料金の単価が x86 より低くなります。''',
 fig=dict(title='x86 と arm64 の|両方のイメージ|を作り、段階的に切り替える', g='''
 . | . | x=ecs:Amazon ECS／x86 のタスク | . | .
 u=users:お客様 | l=alb:Application Load Balancer／重みで振り分け | w=cloudwatch:Amazon CloudWatch／応答時間とエラー | r=ecr:Amazon ECR／1 つのタグ | b=codebuild:AWS CodeBuild／2 種類のビルド
 . | . | a=ecs:Amazon ECS／arm64 のタスク | . | .
 [acct 通販アカウント] * -u
 u>l; l>x 3; l>a 4; b>r 1; r>x 2; r>a; x>w 5; a>w''', steps=['CodeBuild が、x86 用と arm64 用のイメージを作成し、1 つのタグで ECR に登録します。', 'ECS は、タスク定義の CPU アーキテクチャに合うイメージを、ECR から取得します。', 'ALB の重みで、通販サイトのリクエストの 90% を、これまでの x86 のタスクに送ります。', '残りの 10% を arm64 のタスクに送り、問題がなければ 50%、100% と増やします。', 'CloudWatch で、2 種類のタスクの応答時間と 5xx エラーを比較します。悪化したら、重みを戻します。'], d='''し Fargate では、タスク定義の `runtimePlatform` にある `cpuArchitecture` を `ARM64` にします。Windows のタスクは対象外です。
し ALB は、1 つのルールに複数のターゲットグループを指定できます。重みは 0〜999 で、x86 と arm64 の割合を変えます。
ほ 販売管理アプリのような EC2 のアプリは、arm64 の AMI を EC2 Image Builder で作成し、別の Auto Scaling グループで同じように切り替えます。
試 「arm64 のノードで、コンテナが exec format error で起動しない」→ イメージが x86 用だけです。マルチアーキテクチャイメージにします。'''),
 code=dict(title='x86 と arm64 の|マルチアーキテクチャイメージ|を作成する', sec='buildspec.yml ・ CodeBuild', cap='1 つのタグで、どちらの CPU でも動くイメージを ECR に登録するビルド仕様', lang='yaml', src='''version: 0.2
phases:
  pre_build:
    commands:
      - aws ecr get-login-password |
        docker login --username AWS --password-stdin $ECR
      - docker run --privileged --rm tonistiigi/binfmt --install arm64
      - docker buildx create --use --name multi
  build:
    commands:
      - docker buildx build
        --platform linux/amd64,linux/arm64
        --tag $ECR/shop:$CODEBUILD_RESOLVED_SOURCE_VERSION
        --push .''', marks=[(8, 'buildx', '複数の CPU アーキテクチャのイメージを作成する、Docker の機能です。'), (12, 'linux/arm64', 'Graviton 用のイメージです。実行する側の CPU に合うイメージが選ばれます。'), (13, 'VERSION', 'タグは 1 つなので、デプロイの設定を CPU ごとに分けません。')], d='''し CodeBuild で Docker のビルドを行うには、プロジェクトの環境で特権モード（`privilegedMode`）を有効にします。
し タグにはコミット ID が入ります。どのソースから作成したイメージかを、後で確認できます。
ほ x86 の環境で arm64 用をビルドすると、エミュレーションで時間がかかります。CodeBuild の Arm の環境で別にビルドし、マニフェストにまとめると速くなります。
注 x86 用にコンパイルされたライブラリを含むと、arm64 のビルドか起動に失敗します。arm64 に対応しているかを、先に確認します。'''),
 table=dict(title='Graviton への移行を、|変更が少ない順|に進める', cols=['移行する対象', '必要な作業', '順番'], rows=[('RDS・Aurora・ElastiCache・OpenSearch Service', 'インスタンスの種類を変更する', '1'), ('Lambda 関数（Python・Node.js・Java）', 'arm64 に変更し、ライブラリをテストする', '2'), ('ECS・EKS の Linux のコンテナ', 'マルチアーキテクチャイメージを作成する', '3'), ('Linux の EC2', 'arm64 の AMI を作成する', '4'), ('Windows Server・x86 専用の製品', 'x86 の新しい世代に変更する', '対象外')], hi=0, d='''し Aurora は、Graviton のリーダーを追加し、フェイルオーバーでライターに昇格させると、停止を短くできます。
し Compute Optimizer で CPU アーキテクチャに Graviton を選ぶと、Graviton の候補と、移行の手間（4 段階）が表示されます。
試 「コードの変更なしで、最も早く効果を出す」→ マネージドサービスのインスタンスの種類の変更です。
注 RDS のインスタンスクラスの変更は、既定では次のメンテナンスウィンドウに適用されます。「すぐに適用」を選ぶと、その時点で停止が起きます。'''),
 quiz=[('Java と Python のコンテナを、EKS の x86（m5）のマネージドノードグループで動かしている。データベースは Aurora PostgreSQL（db.r5）である。アプリのコードを変えずに、計算のコストを最も大きく下げたい。どうするか。', [('Aurora を db.r8g に変更し、マルチアーキテクチャイメージを作成して、m8g のノードグループに移す', 'Java と Python は arm64 でも動きます。変更するのは、主にビルドとノードの設定です。'), ('コンテナイメージは変えずに、ノードグループのインスタンスタイプを m8g に変更する', 'x86 用だけのイメージは、arm64 のノードで起動できません。'), ('ノードグループを、同じ大きさの x86 の新しい世代（m7i）に変更する', '1 台の性能は上がりますが、同等の Graviton より料金が高く、データベースのコストも変わりません。'), ('ノードグループを、同じ種類の Dedicated Hosts に移す', 'ソケット単位のライセンスを持ち込むための購入オプションです。料金は下がりません。')], 'Graviton に移すコンテナは、arm64 用のイメージを先に作成します。'), ('Python の Lambda 関数のアーキテクチャを、x86_64 から arm64 に変更した。起動時に「invalid ELF header」のエラーになる。原因はどれか。', [('デプロイパッケージに、x86 用にコンパイルされたライブラリが入っている', 'arm64 用のライブラリで、パッケージとレイヤーを作り直します。'), ('Python のランタイムが、arm64 に対応していない', '現在の Python のランタイムは、x86_64 と arm64 の両方に対応しています。'), ('arm64 では、関数のメモリが足りない', 'メモリの不足は、メモリの上限に達したことを示す別のエラーになります。'), ('以前のバージョンに、プロビジョニングされた同時実行を設定している', '起動を速くする設定です。ライブラリの形式のエラーは起きません。')], 'arm64 への変更では、コンパイル済みのライブラリも arm64 用にします。')]),

dict(skill='3.1.2',
 t='|Express ワークフロー|で、短い処理のコストを下げる',
 wrong='短い照会も標準ワークフローで実行する',
 right='処理の長さと回数で種類を選ぶ',
 need='1 日 800 万件の短い照会のコストを下げ、注文の処理は 1 回だけ実行したい',
 cmp='''
 u=client:店舗と通販の画面 | a=apigw:在庫の照会 | s-=sfn:標準ワークフロー & e+=sfn:Express
 . | . | d=dynamodb:在庫の表
 - u>a; a>s bad 9 遷移; s>d
 + u>a; a>e 2 秒; e>d''',
 prob='2 秒で終わる在庫の照会まで標準ワークフローで実行し、1 件につき 9 回の状態遷移の料金が、月 800 万円になった',
 key='「5 分以内・大量・再実行してもよい」→ Express ワークフロー。「長時間・1 回だけ・承認の待機」→ 標準ワークフロー',
 kw=('標準ワークフローの中の、短いステップの連続だけを安くしたい', '標準から Express を呼び出す（ネスト）', '全体は 1 回だけの実行のまま、遷移が減る'),
 d='''場 サーバーのコストは下がりました。次に高いのは、月 800 万円の Step Functions です。
場 注文の補償処理で便利だったので、画面を開くたびに動く在庫の照会にも、同じ標準ワークフローを使っていました。
し 標準ワークフローは、状態遷移の回数で課金されます。1 日 800 万件の照会では、1 か月に約 22 億回になります。
し Express は、実行の回数と、時間とメモリの量で課金されます。同じ件数の照会でも、料金は 20 分の 1 以下になります。
ほ 在庫の表を 1 回読むだけなら、API Gateway から DynamoDB を直接呼び出す統合も選べます。複数のステップや再試行が要るときに、ワークフローを使います。''',
 fig=dict(title='Step Functions の種類を、|照会と注文|で分ける', g='''
 . | . | x=sfn:AWS Step Functions／Express：在庫の照会 | d=dynamodb:Amazon DynamoDB／在庫の表
 u=client:店舗と通販の画面 | a=apigw:Amazon API Gateway／照会と注文 | . | g=logs:CloudWatch Logs／エラーの記録
 . | . | s=sfn:AWS Step Functions／標準：注文の処理 | l=lambda:AWS Lambda／決済の呼び出し
 [acct 通販アカウント] * -u
 u>a; a>x 1; x>d 2; x>g 3; a>s 4; s>l 5''', steps=['API Gateway が Express ワークフローを同期で実行し、照会の結果をその場で画面に返します。', 'Express は、Lambda 関数を使わずに DynamoDB を直接読み取ります。関数の料金がかかりません。', 'Express の実行履歴は CloudWatch Logs に出力します。件数が多いので、エラーだけを記録します。', '注文は、標準ワークフローのままです。1 件の注文は 1 回だけ実行され、最長 1 年まで続けられます。', '標準ワークフローが決済を呼び出します。各ステップの状態は保存され、失敗したステップから再実行できます。'], d='''し 同期の実行には `StartSyncExecution` を使います。Express は、同期なら最大 1 回、非同期なら 1 回以上実行されます。
し API Gateway から同期で実行する処理は、統合のタイムアウト（既定は 29 秒）より短く終わらせます。
ほ Express は、完了を待つ `.sync` と、コールバックを待つ `.waitForTaskToken` を使えません。承認や ECS タスクの完了を待つ処理は、標準にします。
試 「非同期の Express で、同じ通知が 2 回届いた」→ 1 回以上の実行だからです。処理をべき等にするか、標準に変更します。
注 種類は、作成後に変更できません。新しいステートマシンを作成し、呼び出し元を切り替えます。'''),
 code=dict(title='在庫の照会を、|Express ワークフロー|で定義する', sec='CloudFormation ・ Step Functions', cap='DynamoDB を直接読み取り、エラーだけを記録するステートマシンの定義', lang='yaml', src='''StockLookup:
  Type: AWS::StepFunctions::StateMachine
  Properties:
    StateMachineType: EXPRESS
    RoleArn: !GetAtt LookupRole.Arn
    LoggingConfiguration:
      Level: ERROR
      IncludeExecutionData: false
      Destinations:
        - CloudWatchLogsLogGroup: { LogGroupArn: !GetAtt Log.Arn }
    DefinitionString: |
      { "QueryLanguage": "JSONata", "StartAt": "GetStock",
        "States": { "GetStock": {
          "Type": "Task",
          "Resource": "arn:aws:states:::dynamodb:getItem",
          "Arguments": {
            "TableName": "stock",
            "Key": { "sku": { "S": "{% $states.input.sku %}" } } },
          "End": true } } }''', marks=[(4, 'EXPRESS', '省くと標準（STANDARD）になります。作成後は変更できません。'), (7, 'ERROR', 'ALL にすると、1 日 800 万件の履歴を記録し、ログの料金が増えます。'), (15, 'dynamodb:getItem', 'Lambda 関数を使わずに、DynamoDB の項目を読み取る統合です。')], d='''し `IncludeExecutionData: false` にすると、入力と出力の内容をログに残しません。個人情報がログに入ることも防げます。
し `QueryLanguage` を `JSONata` にすると、入力の値を `{% … %}` の式で取り出せます。
ほ 標準ワークフローの履歴は、設定しなくても残ります。Express は、ログを有効にしないと、実行の内容を後から確認できません。
注 実行ロールには、`dynamodb:GetItem` に加えて、CloudWatch Logs にログを配信する許可が必要です。'''),
 table=dict(title='Step Functions の標準と Express を、|保証と料金|で比較する', cols=['比較する点', '標準ワークフロー', 'Express ワークフロー'], rows=[('最長の実行時間', '1 年', '5 分'), ('実行の保証', '1 回だけ', '非同期は 1 回以上、同期は最大 1 回'), ('料金の単位', '状態遷移の回数', '実行の回数・時間・メモリ'), ('実行履歴', 'コンソールと API で確認', 'CloudWatch Logs に出力'), ('承認や完了の待機', '対応', '非対応')], hi=2, d='''し 標準の料金では、再試行も状態遷移に数えます。再試行が多いステップは、料金も増えます。
し Express の料金は、時間を 100 ミリ秒、メモリを 64 MB の単位に切り上げて計算します。
試 「料金を減らすために、標準の履歴を無効にする」は誤りです。履歴は無効にできず、料金は状態遷移の回数で決まります。
注 標準の実行履歴は、1 回の実行で 25,000 イベントまでです。長い繰り返しは、別の実行に分けます。'''),
 quiz=[('センサーから、毎秒 5,000 件のデータが届く。1 件ごとに 3 つの変換を順番に行い、2 秒で終わる。失敗した変換は再試行する。同じデータを 2 回処理しても、結果は変わらない。最も低いコストの方法はどれか。', [('Step Functions の Express ワークフローを、非同期で実行する', '短く大量で、再実行してもよい処理です。状態遷移の料金がかかりません。'), ('Step Functions の標準ワークフローを、1 件ごとに実行する', '1 件ごとに状態遷移の料金がかかり、毎秒 5,000 件では高額になります。'), ('Step Functions の標準ワークフローで、分散マップを使う', 'S3 などに保存済みの大量のデータを、並列に処理する機能です。届くたびに処理する用途には合いません。'), ('AWS Batch のジョブを、1 件ごとに送信する', 'コンテナの起動を待つ時間が、2 秒の処理より長くなります。')], '短く大量で、再実行してもよい処理は、Express ワークフローにします。'), ('商品画像を変換する Lambda 関数の料金が高い。メモリは 512 MB、実行時間は 8 秒で、CPU の処理が中心である。テストでは、1,769 MB にすると 2 秒で終わった。コードを変えずに、料金と実行時間の両方を減らすには、どうするか。', [('メモリを 1,769 MB に変更する', '1 回の GB 秒は、約 4.0 から約 3.5 に減ります。CPU の性能は、メモリに比例して増えます。'), ('メモリを 256 MB に変更する', 'CPU の性能も半分になり、実行時間が長くなります。'), ('プロビジョニングされた同時実行を設定する', '起動を速くする設定です。変換の時間は変わらず、確保した分の料金が加わります。'), ('予約された同時実行を設定する', '同時に実行する数の上限を決める設定です。1 回の時間と料金は変わりません。')], 'Lambda の料金は、メモリと実行時間の積で決まります。')]),

dict(skill='3.1.1',
 t='|Compute Savings Plans|で、常に使う分だけ割引を受ける',
 wrong='最大の利用量で 3 年の RI を購入する',
 right='最低の利用額だけをコミットする',
 need='EC2 と Fargate の割引を受けながら、2 年後に EKS へ移行できるようにしたい',
 cmp='''
 r-=ri:m5 だけに適用 & p+=savingsplans:最低の利用額 | . | e=ec2:m8g の販売管理アプリ
 . | . | f=fargate:通販サイト
 - r>e x 対象外; r>f x
 + p>e 割引; p>f''',
 prob='2 年前に、m5 を指定した 3 年の RI を最大の利用量で買った。Graviton への移行後は使えず、残り 1 年が無駄になった',
 key='「種類やリージョンの変更、Fargate・Lambda への移行の可能性がある」→ Compute Savings Plans',
 kw=('東京の m8g を 3 年使い続け、割引を最大にしたい', 'EC2 Instance Savings Plans', 'ファミリーとリージョンを固定し、最大 72% の割引'),
 d='''場 大きさと種類の見直しが終わり、割引を受ける段階です。前回は、m5 を指定した 3 年の RI を、最大の利用量で購入しました。
場 Graviton に移した今、その RI は使われていません。販売管理アプリには、2 年後に EKS と Fargate へ移す計画もあります。
し Savings Plans では、1 時間あたりの利用額を 1 年か 3 年コミットします。利用が少ない時間も、コミットした額が請求されます。
し 割引は、RI、EC2 Instance Savings Plans、Compute Savings Plans の順に適用されます。
ほ スタンダード RI は、リザーブドインスタンスマーケットプレイスで残りの期間を売却できます。コンバーティブル RI は売却できず、別の種類に交換します。''',
 fig=dict(title='|最低の利用額|をコミットし、全アカウントで割引を共有する', g='''
 . | h=costexplorer:AWS Cost Explorer／60 日の利用額 | p=savingsplans:Savings Plans／Compute、1 年 | e=ec2:Amazon EC2／販売管理アプリ
 m=users:基盤チーム | . | b=budgets:AWS Budgets／利用率 90% | f=fargate:AWS Fargate／通販サイト
 . | n=sns:Amazon SNS／利用率の低下 | . | k=eks:Amazon EKS／2 年後の移行先
 [acct 管理アカウント] h p b n [acct 通販アカウント] e f k
 m>h 1; h>p 2; p>e 3 割引; p>f; p>k 4 dash; p>b; b>n 5; n>m''', steps=['基盤チームが、大きさを見直した後の 60 日の利用額を確認し、最も少ない時間の額を調べます。', '最低の利用額の 7 割を、1 年の Compute Savings Plans でコミットします。残りは四半期ごとに追加します。', '割引は、全アカウントの EC2・Fargate・Lambda に適用されます。超えた分は、オンデマンドの料金です。', '1 年ごとに更新すれば、EKS の EC2 のノードや Fargate に移った後も、割引が適用されます。', 'AWS Budgets が、利用率が 90% を下回ると、SNS で基盤チームに通知します。'], d='''し 割引は、既定で組織の全アカウントに共有されます。共有を止めるほか、Cost Categories のグループごとに、優先や限定もできます。
し カバレッジは、対象の利用額のうち割引が適用された割合です。利用率と 2 つ合わせて見ると、不足と過剰を区別できます。
ほ Cost Explorer のレポートは、担当者が開いて確認します。AWS Budgets は、しきい値を下回ったときに通知します。
試 「利用率が 70% に下がった」→ コミットした額が多すぎます。追加の購入を止め、対象の利用を増やします。
注 Savings Plans は解約できません。1 時間 100 ドル以下なら、購入から 7 日以内で、同じ月の間だけ返品できます。'''),
 code=dict(title='|コミットする額と利用率|を、AWS CLI で確認する', sec='AWS CLI ・ Cost Explorer', cap='組織の 60 日の実績から、購入の提案と、購入後の利用率を取得するコマンド', lang='bash', src='''aws ce get-savings-plans-purchase-recommendation \\
  --savings-plans-type COMPUTE_SP \\
  --account-scope PAYER \\
  --term-in-years ONE_YEAR \\
  --payment-option NO_UPFRONT \\
  --lookback-period-in-days SIXTY_DAYS

# 購入後は、利用率とカバレッジを毎月確認する
aws ce get-savings-plans-utilization \\
  --time-period Start=2026-11-01,End=2026-12-01
aws ce get-savings-plans-coverage \\
  --time-period Start=2026-11-01,End=2026-12-01''', marks=[(3, 'PAYER', '組織全体の利用額で計算します。割引は、アカウントの間で共有されます。'), (6, 'SIXTY_DAYS', '台数を減らす前の期間が入ると、提案の額が多くなりすぎます。'), (9, 'utilization', '利用率は、コミットした額のうち使った割合です。90% を下回ったら見直します。')], d='''し 先に `start-savings-plans-purchase-recommendation-generation` を実行し、最新の利用額で提案を作成します。
し `--payment-option` は、前払いなし・一部前払い・全額前払いから選びます。前払いが多いほど、割引が大きくなります。
ほ コンソールの Savings Plans Purchase Analyzer では、コミットする額を変えて、利用率とカバレッジの変化を試算できます。
注 提案は、過去の利用額から計算します。予定している移行や停止は含まれないので、その分を自分で差し引きます。'''),
 table=dict(title='Savings Plans と RI を、|変更の可能性|で選ぶ', cols=['種類', '最大の割引', '固定される条件', '適する利用'], rows=[('Compute Savings Plans', '66%', '1 時間の利用額だけ', '種類やサービスが変わる利用'), ('EC2 Instance Savings Plans', '72%', 'ファミリーとリージョン', '種類を変えない EC2'), ('Database Savings Plans', '35%', '1 時間の利用額だけ（1 年）', 'Aurora・RDS・DynamoDB など'), ('SageMaker AI Savings Plans', '64%', '1 時間の利用額だけ', '学習・推論・ノートブック'), ('RDS などの RI', 'サービスで異なる', 'エンジンと種類', '構成を変えないデータベース')], hi=0, d='''し Database Savings Plans の対象は、第 7 世代以降のインスタンスと、Aurora serverless や DynamoDB などです。期間は 1 年だけです。
ほ ゾーンを指定した EC2 の RI は、割引に加えて、その AZ の容量も確保します。Savings Plans は、容量を確保しません。
試 「Fargate と Lambda にも割引を適用する」→ Compute Savings Plans だけです。EC2 Instance Savings Plans は EC2 だけに適用されます。
注 スポットインスタンスの利用には、Savings Plans も RI も適用されません。'''),
 quiz=[('ある会社は、EC2 を一年中使っている。来年、処理の一部を Fargate と Lambda に移し、大阪リージョンも使い始める。構成が変わっても、交換や買い直しの作業をせずに割引を続けたい。どの料金モデルを選ぶか。', [('Compute Savings Plans を、最低の利用額に合わせて購入する', 'サービス・種類・リージョンが変わっても、割引が自動で適用されます。'), ('EC2 Instance Savings Plans を、東京リージョンで購入する', '割引は大きくなりますが、Fargate・Lambda・大阪リージョンには適用されません。'), ('コンバーティブル RI を購入し、移行のたびに交換する', '別のインスタンスタイプに交換できますが、交換の作業が必要で、Fargate と Lambda には適用されません。'), ('オンデマンドキャパシティ予約を、東京と大阪で作成する', '起動できる容量を確保する機能です。割引はありません。')], 'サービスやリージョンが変わる可能性があるなら、Compute Savings Plans です。'), ('Compute Savings Plans の利用率は 100%、カバレッジは 45% である。残りはオンデマンドの EC2 で動く、中断できないアプリである。利用額は、月末の 3 日だけ 2 倍になるほかは、ほぼ一定である。コストを下げるには、どうするか。', [('ほぼ一定の利用額に合わせて、Compute Savings Plans を追加で購入する', 'コミットした分は使い切っています。割引のない、安定した利用が残っています。'), ('月末の利用額に合わせて、カバレッジが 100% になるまで追加で購入する', '月末のほかの日は、使わないコミットメントの支払いが続きます。'), ('利用率が 100% なので、コミットする額を減らす', '購入した Savings Plans は減額できません。いまは、コミットメントが足りない状態です。'), ('残りの EC2 を、スポットインスタンスに変更する', '割引は大きくなりますが、中断できないアプリには使えません。')], '利用率が高くカバレッジが低いときは、安定した利用の分を追加で購入します。')]),

dict(skill='3.1.1',
 t='夜間処理は|スポット|、月末の決算は|キャパシティ予約|で動かす',
 wrong='夜間処理も決算もオンデマンドで動かす',
 right='中断の可否で、購入オプションを選ぶ',
 need='夜間の画像処理のコストを下げ、月末の決算の EC2 は必ず起動したい',
 cmp='''
 b=batch:夜間の画像処理 | . | o-=ec2:オンデマンド & s+=spot:複数の種類
 g=eventbridge:月末の決算の開始 | r+=capres:決算の前に確保 | e=ec2:月末の決算
 - b>o 200 台; g>e x 容量不足
 + b>s 最大 90% 割引; g>r 作成; r>e 起動''',
 prob='月末の決算の日に、EC2 が容量不足のエラー（InsufficientInstanceCapacity）で起動せず、締めの処理が 6 時間遅れた',
 key='「中断してもよい処理」→ スポットインスタンス。「特定の AZ で必ず起動」→ オンデマンドキャパシティ予約（割引はない）',
 kw=('来月の 2 週間だけ、GPU のクラスターで学習したい', 'EC2 Capacity Blocks for ML', '開始日と期間を指定して、GPU の容量を予約する'),
 d='''場 常に使う分は、割引の料金になりました。残るのは、夜間の画像処理と月末の決算で、どちらもオンデマンドの EC2 で動かしています。
場 画像処理は、中断しても途中から再開できます。決算は決まった日に必ず終える必要がありますが、先月は EC2 を起動できませんでした。
し スポットインスタンスは、EC2 の余剰の容量を使います。AWS が容量を必要とすると、2 分前の通知の後に中断されます。
し オンデマンドの EC2 も、AZ に容量がないと起動に失敗します。キャパシティ予約は、作成した時点から容量を確保し続けます。
試 「月に 1 回、4 時間だけ動き、中断できない」→ スポットでも Savings Plans でもなく、オンデマンドです。''',
 fig=dict(title='|中断の可否|で、スポットとキャパシティ予約を使い分ける', g='''
 h=eventbridge:EventBridge Scheduler／毎晩 22 時 | b=batch:AWS Batch／画像処理のジョブ | s=spot:スポットインスタンス／c7g・m7g・r7g など | k=s3:Amazon S3／途中の結果
 j=eventbridge:EventBridge Scheduler／決算の 2 日前 | r=capres:キャパシティ予約／AZ を指定、3 日間 | c=ec2:Amazon EC2／月末の決算 | p=savingsplans:Savings Plans／Compute
 [acct データアカウント] h b s k [acct 会計アカウント] j r c [acct 管理アカウント] p
 h>b 1; b>s 2; s>k 3; j>r 4; r>c; p>c 5 dash 割引''', steps=['EventBridge Scheduler が、毎晩 22 時に画像処理のジョブを AWS Batch に送信します。', 'Batch が、複数の種類と AZ から、料金が低く、中断されにくいスポットを選んで起動します。', 'ジョブが途中の結果を S3 に保存します。中断したジョブは、Batch が再試行し、続きから処理します。', '決算の 2 日前に、EventBridge Scheduler が予約を作成します。決算の EC2 は、この容量で起動します。', '予約した容量の料金は、オンデマンドと同じです。Compute Savings Plans の割引を適用できます。'], d='''し 予約は、`EndDate` の日時に自動で終了します。それまでは、EC2 を起動していない時間も、オンデマンドと同じ料金がかかります。
し 既定の `open` では、種類・OS・AZ が同じほかの EC2 も予約を使います。決算だけで使うなら `targeted` にし、起動時に予約を指定します。
ほ 開始日を指定する予約は、5〜120 日前に申し込みます。多くは最低 14 日間の保持が条件なので、3 日間の決算には使いません。
試 「中断の前に、処理を退避したい」→ EventBridge で中断の通知を受け取ります。再調整の推奨は、2 分前の通知より早く届くことがあります。
注 予約の作成も、AZ に容量がないと失敗します。早めに作成し、失敗したら別の AZ で作り直します。'''),
 code=dict(title='Batch で、|中断されにくいスポット|を選んで起動する', sec='CloudFormation ・ AWS Batch', cap='複数の種類から起動し、中断したジョブだけを再試行するバッチ処理の定義', lang='yaml', src='''ImageSpot:
  Type: AWS::Batch::ComputeEnvironment
  Properties:
    Type: MANAGED
    ComputeResources:
      Type: SPOT
      AllocationStrategy: SPOT_PRICE_CAPACITY_OPTIMIZED
      MinvCpus: 0
      MaxvCpus: 800
      InstanceTypes: [ c7g, m7g, r7g, c8g, m8g ]
      Subnets: [ !Ref SubnetA, !Ref SubnetC, !Ref SubnetD ]
      SecurityGroupIds: [ !Ref BatchSg ]
      InstanceRole: !GetAtt BatchProfile.Arn
ImageJob:
  Type: AWS::Batch::JobDefinition
  Properties:
    Type: container  # コンテナの設定は省略
    RetryStrategy:
      Attempts: 5
      EvaluateOnExit: [ {OnStatusReason: "Host EC2*", Action: RETRY},
                        {OnReason: "*", Action: EXIT} ]''', marks=[(7, 'PRICE_CAPACITY', '料金と空き容量の両方で選びます。料金だけで選ぶと、中断が増えます。'), (10, 'InstanceTypes', '5 つのファミリーを指定し、1 つの種類の不足で止まることを防ぎます。'), (20, 'Host EC2*', 'スポットの中断で終了したジョブだけを、再試行します。')], d='''し `MinvCpus` を 0 にすると、ジョブがない時間は EC2 が 0 台になり、料金がかかりません。
し `Attempts` は 1〜10 回です。アプリの誤りによる失敗は `EXIT` にして、同じエラーを繰り返しません。
ほ スポットの容量が足りない日に備え、ジョブキューの 2 番目に、オンデマンドのコンピューティング環境を指定できます。環境は 3 つまでです。
注 途中の結果は、Batch が自動で保存する物ではありません。アプリが S3 に保存し、再開するときに読み取ります。'''),
 table=dict(title='EC2 の購入オプションを、|中断の可否と期間|で選ぶ', cols=['処理の条件', '購入オプション', '割引と容量'], rows=[('中断してもよく、再開できる', 'スポットインスタンス', '最大 90% の割引'), ('短い期間で、中断できない', 'オンデマンドインスタンス', '割引も容量の保証もない'), ('一年中、一定の量を使う', 'Savings Plans', '最大 72% の割引'), ('特定の AZ で必ず起動する', 'オンデマンドキャパシティ予約', '容量を確保し、割引はない'), ('ソケット単位のライセンスを持ち込む', 'Dedicated Hosts', '物理サーバーを専有する')], hi=0, d='''し Auto Scaling グループの混在インスタンスポリシーでは、オンデマンドの最低数と、超えた分のスポットの割合を指定できます。
ほ DynamoDB も、利用の量で選びます。一定の利用にはプロビジョニングモードとリザーブドキャパシティ、変動の大きい利用にはオンデマンドモードです。
ほ Dedicated Instances も専有のハードウェアで動きますが、ソケットやコアを指定できません。ライセンスの持ち込みには Dedicated Hosts を選びます。
試 「スポットの中断を減らしたい」→ 指定する種類と AZ を増やし、配分戦略を `price-capacity-optimized` にします。
注 データベースや、途中から再開できない処理には、スポットを使いません。'''),
 quiz=[('動画の変換を、毎晩 ECS on Fargate の 100 タスクで行い、6 時間以内に終える。タスクは、中断しても途中から再開できる。サーバーの管理は増やさず、空き容量の不足にも備えて、コストを下げたい。どうするか。', [('ECS のキャパシティープロバイダー戦略で、一部を Fargate、残りを Fargate Spot で実行する', 'Fargate Spot の割引を受けながら、空き容量がないときも Fargate のタスクが処理を進めます。'), ('すべてのタスクを、Fargate Spot だけで実行する', '空き容量がないと、代わりのタスクを起動できず、6 時間を超えるおそれがあります。'), ('EC2 のスポットインスタンスを Auto Scaling グループで起動し、ECS のタスクを実行する', '割引は受けられますが、EC2 の OS の更新などの管理が増えます。'), ('100 タスク分の Compute Savings Plans を、3 年のコミットメントで購入する', '1 日 6 時間だけの利用なので、残りの 18 時間は使わない額を支払います。')], '中断できるコンテナは、Fargate と Fargate Spot の割合を決めて実行します。'), ('DR のため、大阪リージョンの特定の AZ で、いつでも 50 台の EC2 を起動できるようにしたい。確保した容量は、ふだん検証環境で一年中使い、割引も受けたい。どうするか。', [('オンデマンドキャパシティ予約を作成し、Compute Savings Plans も購入する', '容量の確保と割引は、別の機能です。組み合わせると、両方の条件を満たします。'), ('50 台分の Compute Savings Plans だけを購入する', '割引だけの料金モデルです。起動できる容量は確保しません。'), ('大阪リージョンを範囲とする RI を、50 台分購入する', '割引は受けられますが、容量を確保するのは、AZ を指定した RI だけです。'), ('スポットインスタンスを 50 台起動し、中断したら起動し直す', '余剰の容量がなければ起動できません。容量の保証はありません。')], '容量はキャパシティ予約で確保し、割引は Savings Plans で受けます。')]),

dict(skill='3.1.4',
 t='|バッチ推論とサービスティア|で、推論のコストを下げる',
 wrong='急がない分類も Standard で処理する',
 right='待てる時間で推論の方式を選ぶ',
 need='チャットを速く保ちながら、翌日まででよいレビューの分類のコストを下げたい',
 cmp='''
 u=users:お客様 | c=lambda:通販のチャット | s-=bedrock:Standard ティア & p+=bedrock:Priority ティア
 . | r=lambda:レビューの分類 | t+=bedrock:バッチ推論／翌日まで
 - u>c; c>s bad 遅延; r>s 200 万件
 + u>c; c>p 優先; r>t 半額''',
 prob='レビュー 200 万件の分類を、日中に Standard ティアで呼び出し、チャットの応答が遅れ、分類のコストも月 900 万円になった',
 key='「翌日まででよい大量の処理」→ バッチ推論。「遅れてもよい」→ Flex ティア。「利用者が待つ」→ Priority ティア',
 kw=('止められない業務で、毎分一定の大量のトークンを処理したい', 'Bedrock の Reserved ティア', '1 か月か 3 か月、1 分あたりのトークン数を予約する'),
 d='''場 EC2 のコストは、見直しの前の半分になりました。次に増えているのは、生成 AI のコストです。
場 12 のアプリは、同じ Standard ティアでモデルを呼び出しています。レビューの分類は翌日まででよいのに、チャットと同じ料金です。
し バッチ推論の料金は、Standard の半額です。1 つのジョブに 100 件以上が必要で、処理は 24 時間以内が目安です。
し Flex は Standard の 50% 引き、Priority は 75% 増しの料金です。対応するティアは、モデルごとに違います。
ほ Flex は、同期の API で 1 件ずつ回答を返します。バッチ推論は、S3 のファイルをまとめて処理し、結果も S3 に出力します。
試 「バッチ推論とプロンプトキャッシュで、さらに安くする」は誤りです。バッチ推論では、プロンプトキャッシュを使えません。''',
 fig=dict(title='|待てる時間|に合わせて、推論の 3 つの方式を使い分ける', g='''
 u=users:お客様 | a=apigw:Amazon API Gateway／質問の受付 | c=lambda:AWS Lambda／通販のチャット | p=bedrock:Amazon Bedrock／Priority ティア | .
 . | h=eventbridge:EventBridge Scheduler／毎晩 | l=lambda:AWS Lambda／分類のジョブの登録 | b=bedrock:バッチ推論／レビューの分類 | o=s3:Amazon S3／レビューと結果
 m=users:社員 | g=apigw:Amazon API Gateway／要約の依頼 | s=lambda:AWS Lambda／社内の文書の要約 | f=bedrock:Amazon Bedrock／Flex ティア | w=cloudwatch:Amazon CloudWatch／処理したティア
 [acct 通販アカウント] a c h l [acct 社内共有アカウント] g s [acct AI 共通アカウント] p b f o w
 u>a; a>c; c>p 1; h>l; l>b 2; o>b 3 both; m>g; g>s; s>f 4; f>w 5''', steps=['お客様が回答を待つチャットは、Priority ティアで処理します。混雑時も、ほかのティアより先に処理されます。', '毎晩、Lambda 関数が、レビューの分類をバッチ推論のジョブとして登録します。', 'バッチ推論は、S3 の JSONL のファイルを読み取り、分類の結果を S3 に出力します。', '社内の文書の要約は、応答が遅くなってもよいので、Flex ティアで処理します。', 'CloudWatch のメトリクスのディメンション ResolvedServiceTier で、実際に処理されたティアを確認します。'], d='''し ティアは、Converse API の `serviceTier` で、リクエストごとに指定します。省くと Standard です。
し Priority・Standard・Flex は、モデルごとに同じクォータを共有します。Flex に変えても、1 分間に使えるトークン数は増えません。
ほ Reserved ティアは、予約した量を超えた分が、自動で Standard に移ります。利用するには、AWS のアカウントチームに申し込みます。
注 Flex に対応しないモデルに `flex` を指定すると、Standard には切り替わらず、`ValidationException` のエラーになります。
注 1 つのジョブの件数には、モデルごとの上限があります。200 万件の分類は、複数のジョブに分けます。'''),
 code=dict(title='|Flex ティアとバッチ推論|を、API で指定する', sec='Python ・ Amazon Bedrock', cap='要約は Flex ティアで呼び出し、分類はバッチ推論のジョブに登録するコード', lang='python', src='''runtime = boto3.client("bedrock-runtime")
res = runtime.converse(
    modelId=MODEL_ID,
    messages=messages,
    serviceTier={"type": "flex"})
print(res["serviceTier"]["type"], res["usage"])

bedrock = boto3.client("bedrock")
bedrock.create_model_invocation_job(
    jobName="review-2026-12-22",
    roleArn=ROLE_ARN,
    modelId=MODEL_ID,
    inputDataConfig={"s3InputDataConfig":
        {"s3Uri": "s3://minato-ai/reviews/in/"}},
    outputDataConfig={"s3OutputDataConfig":
        {"s3Uri": "s3://minato-ai/reviews/out/"}})''', marks=[(5, 'flex', 'priority・default・flex・reserved から選びます。省くと default（Standard）です。'), (6, 'usage', '入力と出力のトークン数です。アプリごとのコストの計算に使います。'), (14, 'in/', 'このフォルダーの JSONL の 1 行が、1 件のリクエストです。')], d='''し 応答の `serviceTier` には、処理したティアが入ります。アプリのログに残すと、リクエストごとに確認できます。
し `timeoutDurationInHours` は 24〜168 時間です。終わらないと状態が `Expired` などになるので、残りの件を次のジョブに入れます。
ほ ジョブの完了は、EventBridge のイベントで受け取れます。API で状態を繰り返し確認する処理は要りません。
注 `roleArn` のロールには、入力のファイルを読み取り、結果を書き込む S3 の許可が必要です。'''),
 table=dict(title='Bedrock の推論の方式を、|待てる時間と量|で選ぶ', cols=['方式', '料金', '適する処理'], rows=[('Reserved ティア', '1 か月か 3 か月の固定料金', '止められない、一定の大量の処理'), ('Priority ティア', 'Standard より高い', 'お客様が応答を待つ画面'), ('Standard ティア（既定）', '基準の料金', '一般の処理'), ('Flex ティア', 'Standard より低い', '遅れてもよい要約や評価'), ('バッチ推論', 'Standard の半額', '翌日まででよい大量の処理')], hi=4, d='''し SageMaker AI でも、待てる時間で選びます。すぐ応答する処理はリアルタイム推論、最大 1 時間の処理は非同期推論、まとめた処理はバッチ変換です。
し 非同期推論と、推論コンポーネントを使うリアルタイム推論は、リクエストがない間、インスタンスを 0 台まで減らせます。
ほ SageMaker AI Savings Plans は、一年中動かす学習や推論に適用します。Amazon Bedrock の利用には適用されません。
試 「スロットリングを減らしたい」→ Flex への変更では解決しません。クロスリージョン推論か、クォータの引き上げを選びます。'''),
 quiz=[('毎週、400 万件の商品説明を、Amazon Bedrock のモデルで作成する。商品ごとに入力は違う。結果は 3 日以内にそろえばよい。最も低いコストで行うには、どうするか。', [('入力を JSONL の形式で S3 に保存し、バッチ推論のジョブで処理する', 'Standard の半額で、まとめて処理できます。3 日の期限にも間に合います。'), ('Priority ティアを指定し、Lambda 関数から並列に呼び出す', '応答は速くなりますが、料金は Standard より高くなります。'), ('プロンプトキャッシュを有効にし、Standard ティアで 1 件ずつ呼び出す', '安くなるのは、共通の入力だけです。商品ごとの入力と出力は、Standard の料金のままです。'), ('Reserved ティアを 1 か月予約し、3 日間で処理する', '使わない日も、予約した容量の料金がかかります。')], '急がない大量の推論は、バッチ推論で半額にします。'), ('自社で学習したモデルを、SageMaker AI のリアルタイム推論で動かしている。開発用のエンドポイントは 1 日に数回しか使わないが、GPU のインスタンスが終日動いている。起動を待つ数分間は、応答できなくてもよい。どうするか。', [('推論コンポーネントを使い、コピー数とインスタンス数の最小を 0 にする', 'リクエストがない間は、GPU の料金がかかりません。使うときは、起動が終わってから再試行します。'), ('サーバーレス推論に変更し、同じ GPU のモデルを動かす', 'サーバーレス推論は、GPU に対応していません。'), ('マルチモデルエンドポイントに変更し、ほかのモデルと共有する', 'インスタンスを共有する機能です。リクエストがない間も、1 台以上が動き続けます。'), ('SageMaker AI Savings Plans を、GPU の利用額に合わせて購入する', '割引は受けられますが、使わない時間の料金もコミットすることになります。')], 'たまにしか使わないエンドポイントは、0 台まで減らせる方式にします。')]),

dict(skill='3.1.4',
 t='|プロンプトキャッシュ|と小型モデルで、チャットのコストを下げる',
 wrong='毎回、規則の全文を大型モデルに送る',
 right='キャッシュと小型モデルを組み合わせる',
 need='同じ 1 万トークンの規則を毎回送るチャットのコストを、品質を保って下げたい',
 cmp='''
 u=users:お客様 | f=lambda:通販のチャット | s+=bedrock:小型：規則をキャッシュ
 . | . | l-=bedrock:大型：規則の全文 & m+=bedrock:大型：規則をキャッシュ
 - u>f; f>l bad 全部の質問
 + u>f; f>s 簡単な質問; f>m 難しい質問''',
 prob='営業時間の質問にも、1 万トークンの規則の全文と大型のモデルを使い、チャットのコストが月 600 万円になった',
 key='「同じ長い入力を繰り返す」→ プロンプトキャッシュ。「簡単な質問が多い」→ 小型のモデルへのルーティング',
 kw=('言い回しは違うが、同じ意味の質問が多い', 'ElastiCache のセマンティックキャッシュ', 'モデルを呼び出さず、保存した回答を返す'),
 d='''場 レビューの分類は半額になりました。残る大きなコストは、月 600 万円の通販のチャットです。
場 返品と配送の規則を毎回モデルに送り、入力の 9 割は同じ文です。質問の 7 割は「営業時間は？」のような簡単な内容でした。
し 多くの Claude のモデルでは、キャッシュの読み取りの料金は通常の入力の 0.1 倍です。入力の 9 割を読み取れば、入力のコストは約 8 割下がります。
し 最初の書き込みは、通常の 1.25 倍の料金です。5 分以内に 1 回でも再利用すれば、キャッシュを使わないときより安くなります。
ほ インテリジェントプロンプトルーティングは、2 つのモデルから自動で選ぶ機能です。英語に最適化されているので、日本語のチャットではアプリで振り分けます。''',
 fig=dict(title='|簡単な質問は小型のモデル|で回答し、規則はキャッシュする', g='''
 u=users:お客様 | a=apigw:Amazon API Gateway／質問の受付 | f=lambda:AWS Lambda／チャット | s=bedrock:基盤モデル／小型：簡単な質問 | k=bedrock:プロンプトキャッシュ／1 万トークンの規則
 . | . | e=elasticache:Amazon ElastiCache／同じ意味の質問 | l=bedrock:基盤モデル／大型：難しい質問 | .
 . | . | . | w=cloudwatch:Amazon CloudWatch／キャッシュの利用量 | .
 [acct 通販アカウント] a f e [acct AI 共通アカウント] s l k w
 u>a; a>f 1; f>e 2 both; f>s 3; f>l 4; s>k; l>k 5; l>w 6''', steps=['お客様の質問は、API Gateway から、チャットの Lambda 関数に届きます。', '意味の近い質問が ElastiCache にあれば、保存した回答を返します。モデルは呼び出しません。', '新しい質問は、先に小型のモデルで処理します。7 割の簡単な質問は、ここで回答が終わります。', '小型のモデルが難しいと判定した質問だけを、Lambda 関数が大型のモデルに送ります。', '1 万トークンの規則はモデルごとにキャッシュされ、2 回目からは低い料金で読み取ります。', 'キャッシュから読み取ったトークン数を、CloudWatch で確認します。'], d='''し セマンティックキャッシュでは、質問を埋め込みモデルでベクトルに変換します。類似度のしきい値は、0.90〜0.95 から始めます。
し プロンプトキャッシュには、最小のトークン数があります。モデルにより 512〜4,096 トークンで、短い部分はキャッシュされません。
ほ 注文の状況のように、お客様ごとに違う回答は、セマンティックキャッシュに保存しません。ほかのお客様の情報を返すおそれがあります。
試 「クロスリージョン推論にしたら、キャッシュの書き込みが増えた」→ リージョンが変わると、そのリージョンのキャッシュに新しく書き込むためです。'''),
 code=dict(title='プロンプトの規則の後ろに、|キャッシュの区切り|を置く', sec='Python ・ Converse API', cap='変わらない規則だけをキャッシュし、質問を最後に置くコード', lang='python', src='''res = runtime.converse(
    modelId=MODEL_ID,
    system=[
        {"text": RULES},                     # 毎回同じ
        {"cachePoint": {"type": "default"}},
    ],
    messages=[{"role": "user",
               "content": [{"text": question}]}],  # 毎回違う
    inferenceConfig={"maxTokens": 400})

u = res["usage"]
log.info("read=%s write=%s input=%s",
         u.get("cacheReadInputTokens", 0),
         u.get("cacheWriteInputTokens", 0),
         u["inputTokens"])''', marks=[(4, 'RULES', '1 文字でも変わると、別のキャッシュになります。日付や名前は入れません。'), (5, 'cachePoint', 'この位置より前をキャッシュします。既定の 5 分は、読み取るたびに延びます。'), (13, 'cacheRead', '0 のままなら、キャッシュを読み取れていません。')], d='''し `cachePoint` に `"ttl": "1h"` を加えると、対応するモデルでは 1 時間保持します。書き込みの料金は、通常の入力の 2 倍です。
し 区切りは 4 つまでです。ツール・システムプロンプト・メッセージの順に処理され、前の部分が変わると、後ろのキャッシュも使えません。
ほ 対応するモデルでは、区切りを書かない暗黙的なキャッシュも働きますが、必ず読み取れるとは限りません。長い規則には区切りを書きます。
注 `inputTokens` には、キャッシュの読み取りと書き込みの分が入りません。入力のコストは、3 つの値から計算します。'''),
 table=dict(title='推論のコストを下げる方法を、|コストの原因|で選ぶ', cols=['コストの原因', '選ぶ方法', '効果'], rows=[('同じ長い規則や文書を毎回送る', 'プロンプトキャッシュ', '入力の料金が下がる'), ('同じ意味の質問が多い', 'セマンティックキャッシュ', 'モデルの呼び出しが減る'), ('簡単な質問にも大型のモデルを使う', '小型のモデルへのルーティング', '1 トークンの料金が下がる'), ('検索した文書を多く渡しすぎる', 'リランカーモデル', '上位の文書だけを渡せる'), ('大型のモデルの品質を安く使いたい', 'モデル蒸留', '小型のモデルの回答が正確になる')], hi=0, d='''し 出力の料金は、入力より高いモデルが多くあります。最大トークン数と、簡潔な出力形式を指定して減らします。
し モデル蒸留では、学習と、カスタムモデルの保存にも料金がかかります。質問の量が多い用途で使います。
ほ リランカーモデルは、検索した文書を、質問との関連度で並べ替えます。渡す文書を 20 件から 5 件に減らせば、入力のトークンも減ります。
注 小型のモデルに変える前に、同じ質問で回答の品質を比較します。料金だけで選ぶと、誤った案内が増えます。'''),
 quiz=[('契約の相談アプリは、同じ 2 万トークンの約款を毎回モデルに送る。質問は 1 分に 30 件あり、担当者はその場で回答を待つ。回答の品質を変えずに、入力のコストと応答時間を減らしたい。どうするか。', [('約款をプロンプトの先頭に置き、その直後にキャッシュの区切りを置く', '2 回目から、約款の部分は低い料金で読み取ります。処理も速くなります。'), ('質問を先頭、約款を最後に置き、約款の後ろにキャッシュの区切りを置く', '先頭の質問が毎回変わるので、キャッシュを読み取れません。'), ('約款と質問を S3 に保存し、バッチ推論で処理する', '料金は半額ですが、担当者はその場で回答を受け取れません。'), ('約款をナレッジベースに登録し、関連する条項だけをモデルに渡す', '入力は減りますが、検索から漏れた条項は回答に使われず、品質が変わるおそれがあります。')], '変わらない長い入力は先頭に置き、その直後にキャッシュの区切りを置きます。'), ('プロンプトキャッシュを設定した。リクエストは 1 分に 20 件ある。しかし、キャッシュの読み取りのトークン数は常に 0 で、書き込みのトークン数だけが増えている。原因はどれか。', [('キャッシュの区切りより前に、現在の時刻や利用者の名前が入っている', '区切りまでの内容が毎回変わるので、書き込みだけが繰り返されます。'), ('キャッシュする部分が、モデルの最小のトークン数より短い', '最小より短いと、書き込みも行われません。書き込みのトークン数も 0 になります。'), ('キャッシュの有効期間が、既定の 5 分になっている', '1 分に 20 件あれば、有効期間が切れる前に読み取れます。'), ('システムプロンプトの後ろに、毎回違う質問を置いている', '正しい配置です。区切りより後ろの内容は、キャッシュに影響しません。')], '毎回変わる内容は、キャッシュの区切りより後ろに置きます。')])]
SERVICES = [('computeoptimizer', 'AWS Compute Optimizer', '使用量のメトリクスから、EC2 や Lambda の適切な大きさを提案する'),
 ('asg', 'Amazon EC2 Auto Scaling', '時刻と CPU 使用率に合わせて、EC2 の台数を増減する'),
 ('savingsplans', 'Savings Plans', '1 時間の利用額をコミットし、EC2・Fargate・Lambda の割引を受ける'),
 ('spot', 'EC2 スポットインスタンス', '余剰の容量を大幅な割引で使い、中断してもよい処理を動かす'),
 ('capres', 'オンデマンドキャパシティ予約', '特定の AZ で、EC2 を必ず起動できる容量を確保する'),
 ('batch', 'AWS Batch', '夜間のバッチ処理を、複数の種類のスポットインスタンスで実行する'),
 ('sfn', 'AWS Step Functions', '長さと回数に合わせて、標準と Express のワークフローを使い分ける'),
 ('bedrock', 'Amazon Bedrock', 'サービスティア・バッチ推論・プロンプトキャッシュで、推論のコストを下げる')]
SOURCES = ['https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html|AWS Compute Optimizer の概要',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html|EC2 Auto Scaling：予測スケーリング',
 'https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html|Savings Plans の種類',
 'https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html|スポットインスタンスのベストプラクティス',
 'https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html|オンデマンドキャパシティ予約',
 'https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html|Step Functions：標準と Express',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html|Bedrock：サービスティア',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html|Bedrock：バッチ推論',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html|Bedrock：プロンプトキャッシュ']
