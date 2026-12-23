# -*- coding: utf-8 -*-
"""DOP-C02 分野4 その1（タスク 4.1：ログとメトリクスの収集・集約・保管）の原稿。"""
META = dict(gl_per=10,
 id='dop-4a',
 task='4.1',
 title='ログとメトリクスの収集',
 part_title='分野4 その1',
 task_ja='ログとメトリクスの収集・集約・保管を設定する',
 hero=('止まった理由を、', '記録から読める'),
 hero_sub='Amazon CloudWatch・CloudWatch Logs・CloudWatch エージェント・Kinesis Data Streams・Amazon Data Firehose・Amazon S3・AWS KMS',
 intro='障害から自動で復旧するようになりましたが、原因を調べる記録がありません。65 のアカウントに分かれたログとメトリクスを収集し、安全に保存します。',
 how_title='ログとメトリクスは、|収集 → 処理 → 保管|の順に設計する',
 how=[('1. 収集', 'blue', 'ec2:Amazon EC2|エージェントで送信 -> cloudwatch:Amazon CloudWatch|メトリクスとログ', ['注文の成功率を、独自のメトリクスにします。', 'メモリとディスクは、エージェントで送ります。', '収集する間隔は、検知したい速さで決めます。']), ('2. 処理', 'purple', 'logs:CloudWatch Logs|ログを配信 -> kinesis:Kinesis Data Streams|数秒で検知', ['ログの失敗の件数を、メトリクスに変換します。', '必要な行だけを、リアルタイムに配信します。', '原因の調査には、Logs Insights を使います。']), ('3. 保管', 'green', 's3:Amazon S3|7 年間の保管 -> kms:AWS KMS|キーで暗号化', ['ロググループに、保持期間を設定します。', '長期の保管は、低コストの S3 に移します。', '元の値の閲覧と、削除の権限を制限します。'])],
 goal='1 つの注文のログを、2 分で追跡できる構成',
 back='7 つの間違いを直した構成',
 closing=('ログとメトリクスを集め、', '保持期間と権限を決める'),
 rules=[('利用者への影響をメトリクスにする', 'CPU の平均では、カード払いの失敗に気付けない'), ('ロググループの保持期間を決める', '既定は無期限で、保管のコストが増え続ける'), ('元の値の閲覧と、削除の権限を絞る', '閲覧は logs:Unmask、削除は Object Lock で制御')],
 next='次は「分野4 その2・監視と分析」（タスク 4.2）',
 terms={'標準メトリクス': 'AWS のサービスが、設定なしで CloudWatch に送信するメトリクス。EC2 の CPU 使用率など', '成功率': '注文の合計のうち、成功した注文の割合。メトリクスの計算式で計算する', 'メトリクスの計算式': '複数のメトリクスから、割合や合計を計算して、アラームやグラフに使う CloudWatch の機能', 'オンコール担当者': '通知を受けて、障害に対応する順番の担当者', '運用アカウント': '監視と AWS Health の通知をまとめて扱う、みなと商店グループの AWS アカウント', 'ログアーカイブアカウント': '全アカウントのログを長期保管する、専用の AWS アカウント', '監視製品': 'AWS の外で、メトリクスやログの表示と通知を行う、ほかの会社のサービス', 'ハイブリッドアクティベーション': 'オンプレミスのサーバーを、IAM ロールとともに Systems Manager に登録する仕組み', 'procstat': 'CloudWatch エージェントで、プロセスの数や CPU 使用率を収集するプラグイン', 'Fluent Bit': 'コンテナなどのログを収集し、複数の宛先に送る、オープンソースのソフトウェア', 'FireLens': 'ECS のコンテナのログを、Fluent Bit などで複数の宛先に送る機能', 'awslogs': 'コンテナの標準出力を、CloudWatch Logs に送る ECS のログドライバー', 'OTLP': 'OpenTelemetry のメトリクス・ログ・トレースを送信するプロトコル', 'ログアラーム': 'Logs Insights のクエリを定期的に実行し、結果をしきい値と比べる CloudWatch アラーム', 'notBreaching': 'アラームの欠落データを、しきい値の範囲内（正常）として扱う設定', 'フィルターパターン': 'ログの行から、語句や JSON の項目の値で、必要な行を選ぶための記法', 'タイムアウト': '決めた時間内に応答がなく、処理を打ち切ること', 'gzip': 'データを圧縮するファイル形式。サブスクリプションフィルターの配信に使われる', '送信先': 'CloudWatch Logs で、別のアカウントのストリームなどへの配信を受け付けるリソース', 'IP セット': 'AWS WAF のルールで参照する、IP アドレスの一覧', 'バッファ': 'データを配信する前に、決めた時間か量になるまでためること', 'フィールドインデックス': 'よく検索するログの項目を登録し、クエリが読み取るログの量を減らす機能', '保持ポリシー': 'ロググループの保持期間を、アカウント単位でまとめて設定するポリシー', 'S3 ライフサイクル': '日数の条件で、オブジェクトを別のストレージクラスに移行・削除する S3 の設定', 'Deep Archive': 'S3 Glacier Deep Archive。取り出しに 12 時間ほどかかる、S3 で最も低コストのストレージクラス', '注文番号': '1 件の注文を特定する番号。各サービスのログに、同じ番号を記録する', 'logs:Unmask': 'CloudWatch Logs で、マスクされた元の値の表示を許可する IAM のアクション', 'カスタムデータ識別子': 'データ保護ポリシーで、独自の機密データのパターンを、正規表現で定義する設定', '一元化ルール': '組織のアカウントのログを、1 つのアカウントにコピーする CloudWatch の設定', '検出ジョブ': 'Macie で、指定した S3 バケットの機密データを、1 回または定期的に検出するジョブ', '標準出力': 'プログラムが、実行の結果やログを書き出す既定の出力先（stdout）', '削除保護': '無効にするまで、ロググループの削除を拒否する CloudWatch Logs の設定'},
 d_how='''章 タスク 4.1 で問われるのは、メトリクスの収集、ログからのメトリクスの作成、リアルタイムの配信、保持期間、検索、暗号化です。
章 共通する考え方は「何を検知したいかを先に決め、必要なメトリクスとログだけを集める」です。
読 左の列から順に設計します。中央の列は、収集したログを、検知と調査に使う段階です。
読 右の列の保持期間は、収集を始める前に決めます。CloudWatch Logs の既定は無期限で、コストが増え続けます。''',
 d_task='''章 カスタムメトリクスと CloudWatch エージェントで、標準では収集されない値を集めます。
章 メトリクスフィルター・サブスクリプションフィルター・メトリクスストリームで、ログとメトリクスを処理し、配信します。
章 保持期間・S3 ライフサイクル・KMS で、ログを低コストで安全に保存します。
読 ケース 1・2 が収集、ケース 3〜5 が処理と配信、ケース 6 が保管と検索、ケース 7 が保護です。''',
 goal_g='''
 a=ecs:Amazon ECS／注文の API | m=cloudwatch:Amazon CloudWatch／カスタムメトリクス#1,3 | s=cloudwatch:CloudWatch メトリクスストリーム／4 つの名前空間#5 | h=firehose:Amazon Data Firehose／外部への配信 | x=server:外部の監視製品
 e=ec2:Amazon EC2／店舗連携とエージェント#2 | l=logs:Amazon CloudWatch Logs／保持 30 日・マスク#6,7 | k=kinesis:Amazon Kinesis Data Streams／失敗の行だけ#4 | d=lambda:AWS Lambda／不正ログインの検知 | .
 i=logs:CloudWatch Logs Insights／注文番号で検索#6 | f=firehose:Amazon Data Firehose／長期保管 | w=cloudwatch:CloudWatch アラーム／成功率と失敗の件数 | n=sns:Amazon SNS／重大な通知 | u=users:オンコール担当者
 t=athena:Amazon Athena／過去のログを検索 | b=s3:S3 Object Lock／7 年間の保管#7 | . | . | .
 [acct 本番アカウント] a m e l i f [acct 運用アカウント] s h k d w n [acct ログアーカイブアカウント] t b [vendor 監視製品の会社] x
 a>m; e>l; l>m dash; m>s; s>h; h>x; l>k; k>d; d>n; m>w; w>n; n>u; i>l; l>f; f>b; t>b''',
 d_goal='''章 注文の成功率が下がると、2 分で通知が届きます。担当者は、Logs Insights で注文番号を検索し、2 分で原因のログを見つけます。
章 ログは 30 日だけ CloudWatch Logs に残し、その後は S3 で 7 年間保管します。電話番号はマスクされ、保管中のログは削除できません。
読 左の列が収集と検索、中央の 2 列が配信・検知・通知です。下の段の S3 が、別のアカウントでの長期保管です。
読 運用アカウントは、クロスアカウントオブザーバビリティで、各アカウントのメトリクスを参照します。
読 注文の API のログと、エージェントのメトリクスの線は、図では省きました。''',
 names={'CloudWatch Logs の送信先': ('サブスクリプションフィルターで、別のアカウントのストリームにログを配信するためのリソース', 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html'), 'CloudWatch Logs の保持ポリシー': ('アカウントのロググループの保持期間を、まとめて設定するポリシー', 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html')},
 no=['バックアップ', 'コンテナ', 'デバッグ', '項目', 'データ', 'カード', '復旧', 'サーバー', 'ドライバー', 'クラスター', '平均', '合計'])
CASES = [
dict(skill='4.1.K1 4.1.K2',
 t='|CloudWatch カスタムメトリクス|で、注文の成功率を監視する',
 wrong='EC2 の CPU の平均だけを監視する',
 right='注文の成功率をメトリクスにする',
 need='利用者への影響を、お客様からの電話より先に検知したい',
 cmp='''
 u=users:お客様 | e=ec2:Amazon EC2／通販の Web | a=ecs:Amazon ECS／注文の API
 o=users:オンコール担当者 | s+=sns:Amazon SNS／重大な通知 | m-=cloudwatch:Amazon CloudWatch／CPU の 5 分平均 & c+=cloudwatch:Amazon CloudWatch／成功率のアラーム
 - u>e; e>a bad カード払い失敗; e>m; u>o bad 32 分後に電話
 + u>e; e>a; a>c 10 秒ごと; c>s; s>o 2 分で通知''',
 prob='監視していたのは EC2 の CPU の 5 分平均だけだった。カード払いの失敗が 32 分続いても、画面は正常のままだった',
 key='「独自の数値」「1 分より短い間隔」→ カスタムメトリクス（高解像度は 1 秒から）。応答時間は、平均でなく p99 で監視する',
 kw=('EC2 の CPU を、1 分ごとに確認したい', '詳細モニタリングを有効にする', '既定は 5 分ごと。メモリとディスクは対象外'),
 d='''場 障害からの復旧は自動になりました。しかし、カード払いの注文だけが 32 分間失敗し、お客様からの電話で気付きました。
場 支払いの前で終わる canary も、ALB のヘルスチェックも正常でした。担当者の画面にあるのは、CPU の平均だけです。
し カスタムメトリクスの解像度は、既定では 60 秒です。`StorageResolution` を 1 にすると高解像度になり、10 秒・20 秒・30 秒の期間でアラームを評価できます。
ほ canary は、外部から決まった操作を行います。カードの種類ごとの失敗は、実際の注文の結果を数えないと分かりません。
試 「CPU は正常なのに、利用者のエラーが増えた」→ リソースの使用率でなく、成功率や p99 をアラームの対象にします。
注 60 秒より短い間隔のデータは 3 時間しか残りません。その後は、1 分ごとに集計した値を確認します。''',
 fig=dict(title='|注文の成功率|の低下を、2 分でオンコール担当者に通知する', g='''
 b=alb:Application Load Balancer／5xx と応答時間 | . | g=cloudwatch:CloudWatch ダッシュボード／全体の画面 | . | .
 a=ecs:Amazon ECS／注文の API | m=cloudwatch:Amazon CloudWatch／名前空間 Minato/Order | w=cloudwatch:CloudWatch アラーム／成功率 99% 未満 | s=sns:Amazon SNS／重大な通知 | o=users:オンコール担当者
 d=aurora:Amazon Aurora／接続数と遅延 | . | . | . | .
 [region] * -o
 a>m 1 10 秒ごと; b>m 2 dash; d>m dash; m>w 3; w>s 4; s>o; m>g 5''', steps=['注文の API が、支払い方法ごとの成功と失敗の件数を、10 秒ごとに PutMetricData で送信します。', 'ALB と Aurora の標準メトリクスは自動で届きます。原因がある層を絞るために使います。', 'アラームは、メトリクスの計算式で「成功 ÷ 合計」を計算し、1 分ごとに評価します。', '2 回続けて 99% を下回ると、SNS がオンコール担当者に通知します。', 'ダッシュボードで、支払い方法ごとの成功率と p99 を比較します。'], d='''し 平均の応答時間では、遅い 1% のリクエストが隠れます。p99 は、99% のリクエストがその値以下で完了したことを表します。
し アラームは「評価期間 5 回のうち 3 回」のように、超えた回数でも設定できます。短い変動だけでは、通知しなくなります。
ほ OpenTelemetry の SDK で計装すると、同じ値を CloudWatch にも外部の監視製品にも送れます。PutMetricData は、CloudWatch だけに送る API です。
試 「注文の件数が少ない夜間に、1 件の失敗でアラームが発生する」→ 件数の下限を、計算式の条件に加えます。
注 PutMetricData の呼び出しは、件数で課金されます。1 件ごとに送らず、10 秒分をまとめて送ります。'''),
 code=dict(title='|注文の成功と失敗の件数|を、高解像度で送信する', sec='Python ・ Amazon CloudWatch', cap='支払い方法ごとの成功・失敗の件数と応答時間を、10 秒ごとに送信するコード', lang='python', src='''import boto3

cw = boto3.client("cloudwatch")

def send(ok, ng, latencies_ms, pay):
    dims = [{"Name": "PaymentMethod", "Value": pay},
            {"Name": "Env", "Value": "prod"}]
    cw.put_metric_data(
        Namespace="Minato/Order",
        MetricData=[
            {"MetricName": "Placed", "Dimensions": dims,
             "Value": ok, "Unit": "Count", "StorageResolution": 1},
            {"MetricName": "Failed", "Dimensions": dims,
             "Value": ng, "Unit": "Count", "StorageResolution": 1},
            {"MetricName": "Latency", "Dimensions": dims,
             "Values": latencies_ms, "Unit": "Milliseconds"},
        ])

send(ok=25, ng=2, latencies_ms=[180, 210, 950], pay="card")''', marks=[(6, 'PaymentMethod', '支払い方法で分類します。会員番号のように種類の多い値は使いません。'), (12, 'StorageResolution', '1 を指定すると高解像度です。省略すると 60 秒になります。'), (16, 'Values', '1 件ごとの応答時間を配列で送るので、p99 を計算できます。')], d='''し `Values` の配列には、1 回に 150 種類までの値を入れられます。同じ値が何度も出るときは、`Counts` に回数を指定します。
し `Placed` は成功した注文、`Failed` は失敗した注文の件数です。成功率は、`Placed` を 2 つの合計で割って計算します。
し 送信には、IAM ロールに `cloudwatch:PutMetricData` の許可が必要です。`cloudwatch:namespace` の条件キーで、書き込める名前空間を限定できます。
ほ 埋め込みメトリクスフォーマット（EMF）なら、ログに書くだけで済みます。注文番号などの詳細も、同じログに残せます。
注 名前空間を `AWS/` で始めることはできません。`AWS/` は、AWS のサービスが使う名前です。'''),
 table=dict(title='CloudWatch メトリクスの|5 つの要素|と、設定の例', cols=['要素', '意味', '例'], rows=[('名前空間', 'メトリクスを分けるグループ', 'AWS/ApplicationELB・Minato/Order'), ('ディメンション', '分類の名前と値の組（30 個まで）', 'InstanceId・PaymentMethod'), ('解像度', '記録する間隔の細かさ', '標準は 60 秒・高解像度は 1 秒'), ('統計', '期間の中の値の集計方法', 'Sum・Average・p99'), ('保存期間', '間隔ごとに決まった期間', '1 分ごとは 15 日・1 時間ごとは 15 か月')], hi=1, d='''し 1 分ごとのデータは、15 日を過ぎると 5 分ごとに集計され、63 日まで残ります。その後は、1 時間ごとの値が 455 日（15 か月）まで残ります。
し ディメンションの組み合わせが 1 つでも違うと、別のメトリクスになります。アラームにも、送信したときと同じ組み合わせを指定します。
試 「2 年前と比較したい」→ CloudWatch には 15 か月までしか残りません。メトリクスストリームで S3 に保存します。
注 メトリクスの保存期間は変更できません。変更できるのは、ログの保持期間です。'''),
 quiz=[('Amazon EC2 で動くアプリの処理件数が、20 秒ほど急増して失敗が起きる。CloudWatch の標準メトリクスのグラフには表れない。処理件数の急増を、30 秒以内にアラームで検知したい。どうするか。', [('処理件数を高解像度のカスタムメトリクスとして送信し、期間が 10 秒のアラームを作成する', '1 秒間隔まで記録でき、10 秒ごとにしきい値を評価できます。'), ('EC2 の詳細モニタリングを有効にし、CPU 使用率のアラームを作成する', '間隔は 1 分までしか短くなりません。アプリの処理件数も収集されません。'), ('標準メトリクスのまま、アラームの期間を 10 秒に設定する', '元のデータの間隔は変わりません。値が届かず、INSUFFICIENT_DATA になりやすくなります。'), ('CloudWatch ダッシュボードの自動更新を、10 秒ごとに設定する', '画面の表示を更新する間隔の設定です。収集する間隔は変わりません。')], '1 分より短い間隔は、高解像度のカスタムメトリクスで収集します。'), ('会員ごとの応答時間を調べるため、カスタムメトリクスのディメンションに会員番号を加えた。翌月、Amazon CloudWatch の料金が 40 倍になった。会員ごとの調査を続けながら、料金を下げるには、どうするか。', [('ディメンションから会員番号を外し、会員番号はログに記録して Logs Insights で集計する', 'ディメンションの値の組み合わせごとに課金されます。種類の多い値は、ログで調べます。'), ('カスタムメトリクスの解像度を、1 秒から 60 秒に変更する', '会員ごとのメトリクスの数は変わらないので、料金の原因が残ります。'), ('会員番号ごとに、名前空間を分けて送信する', '名前空間を分けても、メトリクスの数は減りません。'), ('メトリクスの保存期間を、15 か月から 15 日に短縮する', '保存期間は CloudWatch が決めていて、変更できません。')], 'ディメンションには、支払い方法のように種類の少ない値を使います。')]),

dict(skill='4.1.4 4.1.K5',
 t='|CloudWatch エージェント|で、メモリとディスクを監視する',
 wrong='標準メトリクスだけで原因を調べる',
 right='CloudWatch エージェントで収集する',
 need='EC2 と店舗のサーバーのメモリ・ディスク・ログを、長期の認証情報を置かずに収集したい',
 cmp='''
 u-=users:担当者 | e=ec2:Amazon EC2／店舗連携の 84 台 | m-=cloudwatch:Amazon CloudWatch／CPU と通信だけ & c+=cloudwatch:Amazon CloudWatch／メモリとディスク
 . | p+=ssm:Parameter Store／エージェントの設定 | r+=role:IAM ロール／送信の権限
 - u>e bad ログインして確認; e>m
 + e>c 送信; p>e 設定; r>e''',
 prob='EC2 の標準メトリクスは正常だったが、店舗連携の 12 台でディスクが満杯になり、書き込みに失敗していた',
 key='「EC2 のメモリとディスクの使用率を監視する」→ CloudWatch エージェントと、送信を許可する IAM ロール',
 kw=('多数のサーバーに、エージェントを導入したい', 'Systems Manager の State Manager と Parameter Store', 'オンプレミスは、ハイブリッドアクティベーションで登録'),
 d='''場 注文の成功率を監視して、失敗に 2 分で気付けるようになりました。翌朝、今度は店舗連携の EC2 の 12 台で、書き込みのエラーが見つかりました。
場 CPU も通信量も正常です。担当者が 1 台ずつログインして調べると、ディスクが満杯でした。
し EC2 の標準メトリクスは、OS の外側から測った値です。メモリとディスクの使用率は OS の中の情報なので、エージェントが必要です。
ほ EC2 のステータスチェックは、ハードウェアや OS の起動の異常を検出します。ディスクの空きが足りない状態は検出しません。
試 「プロセスの停止を検知する」→ エージェントの procstat でプロセスの数を収集し、0 になったらアラームで通知します。
注 エージェントのメトリクスはカスタムメトリクスとして課金されます。収集する項目は、アラームか調査に使う物に絞ります。''',
 fig=dict(title='|1 つの設定|で、EC2 と店舗のサーバーのメトリクスを収集する', g='''
 . | p=ssm:Parameter Store／エージェントの設定 | . | l=logs:Amazon CloudWatch Logs／アプリのログ | n=sns:Amazon SNS／担当者に通知
 s=ssm:State Manager／エージェントの導入 | e=ec2:Amazon EC2／店舗連携の 84 台 | v=endpoint:VPC エンドポイント／プライベート接続 | m=cloudwatch:Amazon CloudWatch／名前空間 CWAgent | a=cloudwatch:CloudWatch アラーム／空き 10% 未満
 o=server:店舗のサーバー | . | . | . | .
 [region] * -o [vpc] e v [dc 店舗] o
 s>e 1; s>o; p>e 2; e>v 3; v>m; v>l; o>m 4; m>a 5; a>n''', steps=['State Manager が、84 台の EC2 と店舗のサーバーに、CloudWatch エージェントを導入します。', 'エージェントは、Parameter Store の 1 つの設定を読み取り、全台で同じ値を収集します。', 'EC2 は、IAM ロールの権限で、VPC エンドポイントを経由してメトリクスとログを送信します。', '店舗のサーバーは、Systems Manager に登録したときの IAM ロールの一時認証情報で送信します。', 'ディスクの空きが 10% を下回ると、アラームが SNS で担当者に通知します。'], d='''し State Manager の関連付けは、設定した間隔で繰り返し適用されます。後から追加した EC2 にも、タグが一致すればエージェントが導入されます。
し VPC エンドポイントは、メトリクス用の `monitoring` とログ用の `logs` の 2 つを作成します。
し 店舗のサーバーでは、SSM Agent が更新する一時認証情報を、エージェントの共通設定ファイルで参照します。
ほ Run Command は、1 回だけ実行するときに使います。導入した状態を保つには、State Manager を使います。
試 「プライベートサブネットの EC2 だけ、メトリクスが届かない」→ `monitoring` の VPC エンドポイントか、NAT ゲートウェイを確認します。'''),
 code=dict(title='CloudWatch エージェントの設定で、|収集する値とログ|を指定する', sec='JSON ・ CloudWatch エージェント', cap='メモリ・ディスク・プロセスの数と、店舗連携のログを収集する設定ファイル', lang='json', src='''{
  "agent": { "metrics_collection_interval": 60 },
  "metrics": {
    "namespace": "CWAgent",
    "append_dimensions": { "InstanceId": "${aws:InstanceId}" },
    "aggregation_dimensions": [ ["InstanceId"] ],
    "metrics_collected": {
      "mem": { "measurement": ["mem_used_percent"] },
      "disk": { "measurement": ["used_percent"],
                "resources": ["/", "/data"] },
      "procstat": [ { "exe": "store-link",
                      "measurement": ["pid_count"] } ]
    } },
  "logs": { "logs_collected": { "files": { "collect_list": [
    { "file_path": "/var/log/store-link/app.json",
      "log_group_name": "/minato/prod/store-link",
      "log_stream_name": "{instance_id}" } ] } } }
}''', marks=[(8, 'mem_used_percent', 'メモリの使用率です。EC2 の標準メトリクスにはありません。'), (11, 'procstat', 'store-link のプロセスの数を収集します。0 なら停止しています。'), (16, 'log_group_name', 'ログの宛先です。ロググループがなければ、自動で作成されます。')], d='''し `aggregation_dimensions` を指定すると、マウントポイントごとの値に加えて、インスタンスごとに集計した値も送信されます。
し 設定ファイルは、ウィザード（amazon-cloudwatch-agent-config-wizard）で作成し、そのまま Parameter Store に保存できます。
ほ `collectd` や `statsd` の設定を加えると、アプリが送る独自の値も、同じエージェントで収集できます。
注 この設定には、ログの保持期間がありません。自動で作成されたロググループは無期限になるので、`retention_in_days` か、保持ポリシーで設定します。'''),
 table=dict(title='ログとメトリクスを収集する|ソフトウェア|を、役割で選ぶ', cols=['ソフトウェア', '役割', '必要な権限'], rows=[('CloudWatch エージェント', 'メトリクス・ログ・トレースの送信', 'CloudWatchAgentServerPolicy'), ('SSM Agent', 'Systems Manager の操作の実行', 'AmazonSSMManagedInstanceCore'), ('ADOT コレクター', 'OpenTelemetry 形式での収集と送信', '宛先のサービスへの書き込み'), ('Fluent Bit（FireLens）', 'コンテナのログの振り分け', 'ECS のタスクロール'), ('awslogs ログドライバー', 'コンテナの標準出力の送信', 'ECS のタスク実行ロール')], hi=0, d='''し CloudWatchAgentServerPolicy には、PutMetricData とログの書き込みに加えて、名前が `AmazonCloudWatch-` で始まるパラメータの読み取りが含まれます。
し Parameter Store に設定を保存する管理者には、書き込みもできる CloudWatchAgentAdminPolicy を付けます。サーバーには付けません。
ほ FireLens は、1 つのログを CloudWatch Logs と S3 に分けて送るときに選びます。CloudWatch Logs だけなら、awslogs で足ります。
試 「ECS のタスクが、ログの設定の後に起動しなくなった」→ タスク実行ロールの、ログの権限の不足を疑います。'''),
 quiz=[('200 台の Amazon EC2 のメモリ使用率を、Amazon CloudWatch で監視したい。エージェントの設定は 1 か所で管理し、認証情報はサーバーに保存しない。後から追加する EC2 も対象にする。どうするか。', [('State Manager で、Parameter Store の設定を使う CloudWatch エージェントを導入し、IAM ロールで送信する', '設定と導入を 1 か所で管理できます。送信には、IAM ロールの一時認証情報を使います。'), ('起動テンプレートで、詳細モニタリングを有効にする', '間隔が 1 分になるだけです。メモリ使用率は収集されません。'), ('Systems Manager Inventory を有効にし、全台の情報を収集する', 'インストール済みのソフトウェアなどの構成情報を集める機能です。メモリ使用率の推移は分かりません。'), ('AWS Compute Optimizer を有効にし、メモリの推奨値を確認する', 'インスタンスタイプの推奨を示すサービスです。メモリの値は、エージェントが送ったメトリクスを使います。')], 'OS の中の値は、CloudWatch エージェントで収集します。'), ('EC2 に CloudWatch エージェントを導入した。メトリクスは届くが、ログが届かない。エージェントのログに、logs:PutLogEvents の AccessDeniedException が記録されている。どうするか。', [('EC2 の IAM ロールに、logs:CreateLogStream と logs:PutLogEvents などを許可する', 'メトリクスの cloudwatch:PutMetricData とは別に、ログの書き込みの許可が必要です。'), ('VPC に、CloudWatch Logs の VPC エンドポイントを作成する', '接続できない場合のエラーはタイムアウトです。この例では、接続した後に拒否されています。'), ('ロググループの KMS のキーポリシーで、EC2 の IAM ロールを許可する', 'キーを使うのは CloudWatch Logs です。EC2 のロールへの許可は不要です。'), ('IAM ロールに、AmazonSSMManagedInstanceCore を追加する', 'SSM Agent が Systems Manager と通信するための権限です。ログの書き込みは含まれません。')], 'メトリクスとログでは、必要な IAM の許可が異なります。')]),

dict(skill='4.1.2',
 t='|メトリクスフィルター|で、ログの失敗の件数を監視する',
 wrong='翌朝にログを検索して失敗を数える',
 right='メトリクスフィルターで件数を数える',
 need='アプリのコードを変更せずに、ログに出る失敗が増えたら、すぐに通知したい',
 cmp='''
 u=users:担当者 | l=logs:Amazon CloudWatch Logs／決済のログ | m+=logs:メトリクスフィルター／失敗の行を数える
 . | n+=sns:Amazon SNS／重大な通知 | a+=cloudwatch:CloudWatch アラーム／5 分で 20 件超
 - u>l bad 9 時間後に検索
 + l>m; m>a; a>n; n>u''',
 prob='決済会社との通信のタイムアウトが、夜間に 4,100 行もログに記録された。だれも気付かず、見つけたのは 9 時間後だった',
 key='「ログの語句の件数で、アラームを発生させる」「コードは変更しない」→ メトリクスフィルターと CloudWatch アラーム',
 kw=('ログに詳細を残しながら、アプリから独自の数値も記録したい', '埋め込みメトリクスフォーマット（EMF）', 'ログから非同期で抽出され、API の呼び出しは不要'),
 d='''場 ディスクの空きが足りなくなる前に、通知が届くようになりました。集めたログを確認した担当者が、夜間のタイムアウト 4,100 行に気付きます。
場 どれも再試行で成功していたため、注文の成功率は下がっていませんでした。しかし、決済会社の障害の前兆です。
し メトリクスフィルターは、作成した後に届いたログだけを数えます。過去のログの件数は、Logs Insights で集計します。
ほ Lambda 関数でログを集計する方法もありますが、コードの開発と運用が必要です。件数を数えるだけなら、フィルターで足ります。
試 「ERROR の割合でアラームを発生させる」→ 2 つのメトリクスフィルターの値から、メトリクスの計算式で割合を計算します。
注 1 つのロググループに作成できるメトリクスフィルターは、100 個までです。''',
 fig=dict(title='|タイムアウトの行|を数え、5 分で 20 件を超えたら通知する', g='''
 f=lambda:AWS Lambda／決済 | l=logs:Amazon CloudWatch Logs／JSON のログ | p=logs:メトリクスフィルター／PAY_TIMEOUT の行 | m=cloudwatch:Amazon CloudWatch／決済会社ごとの件数 | a=cloudwatch:CloudWatch アラーム／5 分で 20 件超
 g=lambda:AWS Lambda／配送の新しい関数 | e=logs:Amazon CloudWatch Logs／EMF のログ | . | . | n=sns:Amazon SNS／重大な通知
 . | . | . | . | o=users:担当者
 [region] * -o
 f>l 1; l>p 2; p>m 3; m>a 4; a>n; n>o; g>e 5; e>m''', steps=['決済の Lambda 関数は、1 件の処理を 1 行の JSON でログに書いています。コードは変更しません。', 'メトリクスフィルターが、type の値が PAY_TIMEOUT の行だけを抽出します。', '1 行を 1 件と数え、決済会社のディメンションを付けて、メトリクスに記録します。', '5 分間の合計が 20 件を超えると、アラームが SNS で担当者に通知します。', '新しく作る配送の関数は、EMF の JSON を書きます。フィルターを作らなくても、メトリクスになります。'], d='''し フィルターパターンは、作成の前に、実際のログの行でテストできます。コンソールの「パターンをテスト」か、TestMetricFilter API を使います。
し EMF では、ログの `_aws` という項目に、名前空間・ディメンション・メトリクスの名前を書きます。Powertools for AWS Lambda を使うと、この形式で出力できます。
ほ ログアラームは、Logs Insights のクエリの結果で通知します。通知にログの行も含められますが、クエリを定期的に実行する間隔の分だけ遅くなります。
試 「1 分以内に検知」「単純な語句の一致」→ メトリクスフィルターです。「複数の項目の集計」→ ログアラームです。'''),
 code=dict(title='|メトリクスフィルターとアラーム|を CloudFormation で定義する', sec='CloudFormation ・ CloudWatch Logs', cap='決済のタイムアウトを決済会社ごとに数え、5 分で 20 件を超えたら通知するテンプレート', lang='yaml', src='''PayTimeout:
  Type: AWS::Logs::MetricFilter
  Properties:
    LogGroupName: /aws/lambda/payment
    FilterPattern: '{ ($.type = "PAY_TIMEOUT") && ($.ms > 3000) }'
    MetricTransformations:
      - MetricNamespace: Minato/Payment
        MetricName: PayTimeout
        MetricValue: "1"
        Unit: Count
        Dimensions: [ { Key: Provider, Value: $.provider } ]
PayTimeoutAlarm:
  Type: AWS::CloudWatch::Alarm
  Properties:
    { Namespace: Minato/Payment, MetricName: PayTimeout,
      Dimensions: [ { Name: Provider, Value: card-a } ],
      Statistic: Sum, Period: 300, EvaluationPeriods: 1,
      Threshold: 20, TreatMissingData: notBreaching,
      ComparisonOperator: GreaterThanThreshold,
      AlarmActions: [ !Ref OnCallTopic ] }''', marks=[(5, 'FilterPattern', 'JSON の項目の値で行を選びます。語句だけなら、ERROR のように書きます。'), (9, '"1"', '1 行を 1 件と数えます。$.ms と書くと、応答時間の値を記録できます。'), (18, 'notBreaching', '失敗がない時間は値が届きません。値がない状態を、正常として扱います。')], d='''し ディメンションは 3 つまで指定できます。値は、ログの項目（`$.provider` など）から取り出します。
し 欠落データの扱いを指定しない場合の既定は `missing` です。値がない期間が続くと、INSUFFICIENT_DATA になります。
ほ `?ERROR ?Timeout`（どちらかを含む行）のようなパターンは、JSON でないログにも使えます。スペース区切りのログは、`[ip, user, status=5*]` のように列で指定します。
注 IP アドレスやリクエスト ID を、ディメンションにしてはいけません。1 時間に 1,000 種類を超えると、フィルターが無効になることがあります。'''),
 table=dict(title='ログの内容で通知する|4 つの方法|の選び方', cols=['方法', 'アプリの変更', '向く場面'], rows=[('メトリクスフィルター', '不要', '既存のログの、語句や値の件数で通知する'), ('埋め込みメトリクスフォーマット', '必要', '詳細なログと数値を、1 回の出力で残す'), ('PutMetricData', '必要', 'ログを残さず、数値だけを送信する'), ('ログアラーム', '不要', 'クエリの集計結果で通知し、ログの行も添える')], hi=0, d='''し EMF のログは、通常のログと同じ取り込み料金と、カスタムメトリクスの料金がかかります。PutMetricData の呼び出しの料金はかかりません。
ほ PutMetricData は同期の API なので、Lambda 関数の実行時間が延びます。EMF は標準出力に書くだけです。
試 「Lambda 関数の応答時間を増やさずに、カスタムメトリクスを記録する」→ EMF です。
注 メトリクスフィルターも EMF も、ログクラスが標準のロググループだけで使えます。Essentials では使えません。'''),
 quiz=[('既存のアプリが、在庫切れのたびに、CloudWatch Logs に「OutOfStock」と書き込む。アプリのコードは変更できない。5 分間に 50 件を超えたら、担当者に通知したい。運用の負担が最も少ない方法はどれか。', [('メトリクスフィルターで件数を数え、CloudWatch アラームから Amazon SNS に通知する', '設定だけで、件数のメトリクスと通知を作成できます。'), ('サブスクリプションフィルターで Lambda に送り、DynamoDB で件数を数えて通知する', '通知はできますが、関数とテーブルの開発と運用が必要です。'), ('アプリに埋め込みメトリクスフォーマットを組み込み、件数をメトリクスにする', 'アプリのコードの変更が必要です。'), ('ログを S3 に定期的にエクスポートし、Amazon Athena で件数を集計する', 'エクスポートと集計に時間がかかり、5 分ごとの検知に間に合いません。')], '既存のログの件数での通知は、メトリクスフィルターとアラームで作成します。'), ('メトリクスフィルターで失敗の件数を数え、決済会社ごとのディメンションを付けている。失敗がない夜間は、アラームが INSUFFICIENT_DATA になる。夜間も OK の状態にするには、どうするか。', [('アラームの欠落データの扱いを、notBreaching に設定する', '値が届かない期間を、しきい値の範囲内として扱います。'), ('メトリクスフィルターの defaultValue を、0 に設定する', 'ディメンションを付けたメトリクスフィルターには、defaultValue を設定できません。'), ('アラームの条件を、「評価期間 5 回のうち 3 回」に変更する', '短い変動での通知を減らす設定です。値がない期間の扱いは変わりません。'), ('ロググループの保持期間を、30 日から 90 日に延ばす', 'ログを残す期間の設定です。メトリクスの値は増えません。')], '失敗の件数のように値が届かない時間があるメトリクスでは、欠落データの扱いを設定します。')]),

dict(skill='4.1.K3 4.1.6',
 t='|サブスクリプションフィルター|で、ログをリアルタイムに処理する',
 wrong='1 時間ごとに S3 にエクスポートする',
 right='ログを届いた時点で Kinesis に送る',
 need='不正ログインを数秒で検知し、複数のアカウントのログを 1 か所で処理したい',
 cmp='''
 e=ec2:Amazon EC2／会員の API | l=logs:Amazon CloudWatch Logs／ログインの記録 | s-=s3:Amazon S3／エクスポート先 & k+=kinesis:Amazon Kinesis Data Streams／失敗の行だけ
 . | . | d=lambda:AWS Lambda／不正ログインの検知
 - e>l; l>s bad 1 時間ごと; s>d bad 70 分後
 + e>l; l>k 配信; k>d 6 秒後''',
 prob='盗まれたパスワードによる不正ログインが 18 分間続いた。ログのエクスポートは 1 時間ごとで、検知したのは終わった後だった',
 key='「ログをリアルタイムに処理する」→ サブスクリプションフィルターと、Kinesis Data Streams・Lambda・Data Firehose',
 kw=('別のアカウントに、ログを配信したい', '送信先（destination）と、送信元の許可', '保管が目的なら、一元化ルールを使う'),
 d='''場 ログの失敗の件数で通知できるようになった翌週、多くの会員のアカウントに、同じ IP アドレスから不正にログインされました。
場 ログインの失敗は、会員の API が CloudWatch Logs に記録していました。しかし、検知の処理は 1 時間ごとのエクスポートを待っていました。
し S3 へのエクスポートは、1 つのアカウントで同時に 1 つしか実行できません。定期的な保管には、AWS もサブスクリプションを推奨しています。
ほ メトリクスフィルターで分かるのは、失敗の件数だけです。どの IP アドレスからの失敗かを調べるには、ログの行そのものを配信します。
試 「1 つのロググループのログを、3 つのチームが別々に処理する」→ Kinesis Data Streams に配信し、それぞれのコンシューマーが読み取ります。
注 1 つのロググループに作成できるサブスクリプションフィルターは、5 個までです。''',
 fig=dict(title='|ログインの失敗の行だけ|を、運用アカウントに配信する', g='''
 e=ec2:Amazon EC2／会員の API | t=logs:CloudWatch Logs の送信先／組織からの配信を許可 | k=kinesis:Amazon Kinesis Data Streams／24 時間保持 | l=lambda:AWS Lambda／不正ログインの検知
 a=logs:Amazon CloudWatch Logs／ログインの記録 | . | h=firehose:Amazon Data Firehose／まとめて配信 | n=sns:Amazon SNS／担当者に通知
 f=logs:サブスクリプションフィルター／失敗の行だけ | . | s=s3:Amazon S3／ログの保管 | .
 [acct 本番アカウント] e a f [acct 運用アカウント] t k l h n [acct ログアーカイブアカウント] s
 e>a 1; a>f; f>t 2; t>k 3; k>l 4; l>n 5; k>h 6; h>s''', steps=['会員の API が、ログインの成功と失敗を CloudWatch Logs に記録します。', 'サブスクリプションフィルターが失敗の行だけを選び、運用アカウントの送信先に配信します。', '送信先は、同じ組織のアカウントからの配信だけを受け付け、Kinesis Data Streams に書き込みます。', 'Lambda 関数がストリームを読み取り、IP アドレスごとの失敗の回数を数えます。', '1 分間に 50 回に達したら、SNS でオンコール担当者に通知します。', 'Firehose も同じストリームを読み取り、ログアーカイブアカウントの S3 に保存します。'], d='''し 送信先には、書き込み用の IAM ロールと、配信を許可する相手のアクセスポリシーを設定します。`aws:PrincipalOrgID` で、組織全体を許可できます。
し Kinesis Data Streams の保持期間は、既定で 24 時間、最長で 365 日です。処理が止まっても、保持期間内なら読み直せます。
ほ Data Firehose は、S3 などへの配信に使います。複数のコンシューマーが同じデータを読み直すことはできません。
ほ 遮断まで自動にする場合は、Lambda 関数が AWS WAF の IP セットを更新します。
試 「別のアカウントに配信できない」→ 送信先のアクセスポリシーで、送信元のアカウントが許可されているかを確認します。'''),
 code=dict(title='|圧縮されたログ|を展開し、IP アドレスごとの失敗を数える', sec='Python ・ AWS Lambda', cap='Kinesis Data Streams からログを読み取り、1 分間に 50 回失敗した IP アドレスを通知する関数', lang='python', src='''import base64, gzip, json

LIMIT = 50              # 1 分間の失敗の回数

def handler(event, context):
    seen = event.get("state") or {}
    for rec in event["Records"]:
        k = rec["kinesis"]
        try:
            body = json.loads(gzip.decompress(base64.b64decode(k["data"])))
            if body["messageType"] != "DATA_MESSAGE":
                continue    # 接続を確認するメッセージ
            for ev in body["logEvents"]:
                ip = json.loads(ev["message"])["ip"]
                seen[ip] = seen.get(ip, 0) + 1
                if seen[ip] == LIMIT:
                    notify(ip)
        except (ValueError, KeyError):
            failed = [{"itemIdentifier": k["sequenceNumber"]}]
            return {"state": seen, "batchItemFailures": failed}
    return {"state": seen, "batchItemFailures": []}''', marks=[(6, 'state', '前の呼び出しまでの集計です。60 秒のタンブリングウィンドウで引き継ぎます。'), (11, 'DATA_MESSAGE', '接続の確認用の CONTROL_MESSAGE は、処理せずに飛ばします。'), (20, 'batchItemFailures', '失敗したレコードから再試行します。成功した分は繰り返しません。')], d='''し 1 つのレコードに、複数のログの行が gzip で圧縮されて入ります。Kinesis のデータは Base64 なので、2 段階で元に戻します。
し イベントソースマッピングで、`TumblingWindowInSeconds` を 60、`FunctionResponseTypes` を ReportBatchItemFailures に設定します。
ほ Lambda に直接配信する場合は、`event["awslogs"]["data"]` に同じ形式のデータが入ります。
注 集計はシャードごとです。同じ IP アドレスの行が別のシャードに分かれるときは、DynamoDB に回数を記録して合計します。
注 形式の誤ったレコードを何度も再試行しないように、`MaximumRetryAttempts` と、失敗時の宛先を設定します。'''),
 table=dict(title='サブスクリプションフィルターの|配信先|を、使い道で選ぶ', cols=['配信先', '向く使い道', '特徴と注意'], rows=[('AWS Lambda', '件数の少ないログの加工と通知', '同時実行数の上限に注意する'), ('Kinesis Data Streams', '複数のコンシューマーでの処理', '保持期間内なら読み直せる'), ('Data Firehose', 'S3・外部の監視製品への保存', '決めた時間か量ごとに、まとめて配信'), ('OpenSearch Service', '全文検索とダッシュボード', 'クラスターの料金がかかる'), ('S3 へのエクスポート（参考）', '過去のログを 1 回だけ出力', '対象にできるまで最大 12 時間')], hi=1, d='''し コンソールで OpenSearch Service を選ぶと、ログを書き込む Lambda 関数が自動で作成されます。
し 新しい配信先として、OTLP に対応した外部の監視製品の HTTPS エンドポイントに、直接配信することもできます。
ほ Kinesis Data Streams の処理量は、オンデマンドモードなら自動で調整されます。プロビジョニングモードでは、シャードの数を決めます。
試 「アカウント内のすべてのロググループを、同じ宛先に配信する」→ アカウント単位のサブスクリプションフィルターです。1 アカウントに 1 つ作成できます。'''),
 quiz=[('Amazon CloudWatch Logs のログを、数秒以内に、別のアカウントの 3 つのアプリで処理したい。1 つのアプリが停止しても、復旧した後に、停止中のログを処理できるようにしたい。どうするか。', [('サブスクリプションフィルターで Kinesis Data Streams に配信し、3 つのアプリが読み取る', '保持期間内なら、アプリごとに読み直せます。'), ('サブスクリプションフィルターで Data Firehose に配信し、S3 のファイルを 3 つのアプリが読み取る', 'ファイルにまとめる時間がかかり、数秒以内に処理できません。'), ('サブスクリプションフィルターで、3 つのアプリの Lambda 関数に直接配信する', '別のアカウントの Lambda 関数には、直接配信できません。'), ('S3 へのエクスポートを、EventBridge Scheduler で 1 分ごとに実行する', '同時に 1 つしか実行できず、最新のログの出力にも時間がかかります。')], '複数のアプリが読み直せる配信先は、Kinesis Data Streams です。'), ('コストを下げるため、先月、1 つのロググループを別のログクラスで作り直した。このロググループにだけ、サブスクリプションフィルターを作成できない。原因と対応はどれか。', [('ログクラスが Essentials（旧 低頻度アクセス）である。標準のログクラスで作り直す', 'Essentials では、サブスクリプションフィルターもメトリクスフィルターも使えません。'), ('ロググループの保持期間が短すぎる。30 日以上に延ばす', '保持期間の長さは、サブスクリプションフィルターの作成に影響しません。'), ('ロググループを KMS キーで暗号化している。既定の暗号化に戻す', 'カスタマーマネージドキーで暗号化していても、サブスクリプションフィルターを使えます。'), ('ログクラスが Essentials である。設定の変更で、標準のログクラスに戻す', '原因は正しいですが、ログクラスは作成した後に変更できません。')], 'リアルタイムの配信や検知に使うログは、標準のログクラスで作成します。')]),

dict(skill='4.1.3',
 t='|メトリクスストリーム|で、外部の監視製品に継続して送信する',
 wrong='GetMetricData で定期的に取得する',
 right='メトリクスストリームで継続して送る',
 need='CloudWatch のメトリクスを、外部の監視製品と S3 に、少ない遅延で継続して送信したい',
 cmp='''
 m=cloudwatch:Amazon CloudWatch／65 アカウントの値 | . | x=server:外部の監視製品
 s+=cloudwatch:CloudWatch メトリクスストリーム／更新された値を送信 | h+=firehose:Amazon Data Firehose／継続して配信 | .
 [vendor 監視製品の会社] x
 - x>m bad 月 4 億回の取得
 + m>s; s>h; h>x''',
 prob='外部の監視製品が GetMetricData を月に 4 億回呼び出した。スロットリングで値が欠け、コストも月 180 万円に増えた',
 key='「メトリクスを、ほぼリアルタイムで継続して AWS の外に送る」→ CloudWatch メトリクスストリームと Data Firehose',
 kw=('複数のアカウントのメトリクスを、1 つの画面で確認したい', 'CloudWatch のクロスアカウントオブザーバビリティ', '外部へのコピーは不要。シンクとリンクで接続する'),
 d='''場 不正ログインは 6 秒で検知できるようになりました。次の課題は、買収したさざなみ雑貨が使っている、外部の監視製品です。
場 この製品は、5 分ごとに全アカウントのメトリクスを取得します。アカウントが 65 に増え、API の呼び出しが月 4 億回になりました。
し メトリクスストリームは、更新されたメトリクスを Data Firehose に送り続けます。配信までの遅延は、通常 2〜3 分です。
ほ GetMetricData は、必要なメトリクスを、必要なときに取得する API です。1 回で 500 個まで取得でき、取得した数で課金されます。
試 「メトリクスを S3 に保存し、ほかのデータと合わせて分析する」→ これもメトリクスストリームと Data Firehose です。
注 ストリームは、更新されたメトリクスの数で課金されます。すべてではなく、必要な名前空間だけを選びます。''',
 fig=dict(title='メトリクスを|別々のストリーム|で、監視製品と S3 に送信する', g='''
 m=cloudwatch:Amazon CloudWatch／各アカウントの値 | o=cloudwatch:Amazon CloudWatch／値をまとめて参照 | s=cloudwatch:CloudWatch メトリクスストリーム／OpenTelemetry 形式 | h=firehose:Amazon Data Firehose／HTTP エンドポイント | x=server:外部の監視製品
 . | . | j=cloudwatch:CloudWatch メトリクスストリーム／JSON 形式 | p=firehose:Amazon Data Firehose／Parquet に変換 | .
 . | . | t=athena:Amazon Athena／前年と比較 | b=s3:Amazon S3／長期保存 | .
 [acct 各アカウント] m [acct 運用アカウント] o s j h p t b [vendor 監視製品の会社] x
 m>o 1; o>s 2; o>j; s>h 3; h>x 4; j>p 5; p>b; t>b 6''', steps=['クロスアカウントオブザーバビリティで、各アカウントのメトリクスを運用アカウントから参照します。', 'ストリームは、名前空間を 4 つに絞ります。各アカウントのメトリクスも対象に含めます。', '新しい値が届くたびに、ストリームが同じアカウントの Data Firehose に送信します。', 'Firehose が、監視製品の HTTP エンドポイントに配信します。失敗したデータは S3 に残します。', 'もう 1 つのストリームは JSON 形式で送り、Firehose が Parquet に変換して S3 に保存します。', 'CloudWatch の保存期間の 15 か月を超える比較は、Athena で S3 のデータを検索します。'], d='''し ストリームと Firehose は、同じアカウントに作成します。モニタリングアカウントに作成すると、ソースアカウントのメトリクスもまとめて送信できます。
し 1 つの Firehose ストリームの配信先は 1 つです。監視製品と S3 で形式を変えるため、ストリームも 2 つに分けています。
ほ さざなみ雑貨の製品をやめる場合は、Amazon Managed Grafana で、CloudWatch のメトリクスを直接表示できます。
試 「監視製品の障害の間のメトリクスを失いたくない」→ Firehose の再試行の期間と、失敗したデータの S3 へのバックアップを設定します。
注 クロスアカウントオブザーバビリティは、リージョンごとに設定します。大阪のメトリクスには、大阪でも同じ設定が必要です。'''),
 code=dict(title='送信する|名前空間と統計|を選んで、メトリクスストリームを作成する', sec='CloudFormation ・ Amazon CloudWatch', cap='4 つの名前空間のメトリクスを、p99 も加えて Data Firehose に送信するテンプレート', lang='yaml', src='''Stream:
  Type: AWS::CloudWatch::MetricStream
  Properties:
    Name: to-monitoring-product
    FirehoseArn: !GetAtt Delivery.Arn
    RoleArn: !GetAtt StreamRole.Arn
    OutputFormat: opentelemetry1.0
    IncludeLinkedAccountsMetrics: true
    IncludeFilters:
      - Namespace: AWS/ApplicationELB
      - Namespace: AWS/ECS
      - Namespace: AWS/RDS
        MetricNames: [ CPUUtilization, DatabaseConnections ]
      - Namespace: Minato/Order
    StatisticsConfigurations:
      - IncludeMetrics:
          - Namespace: AWS/ApplicationELB
            MetricName: TargetResponseTime
        AdditionalStatistics: [ p99 ]''', marks=[(7, 'opentelemetry1.0', '監視製品が受け取れる形式を選びます。JSON も選べます。'), (8, 'IncludeLinked', 'リンクしたソースアカウントのメトリクスも、一緒に送信します。'), (19, 'p99', '既定の統計は、最小・最大・合計・件数だけです。p99 は追加が必要です。')], d='''し `RoleArn` のロールには、`firehose:PutRecord` と `firehose:PutRecordBatch` を許可します。
し `ExcludeFilters` を使うと、指定した名前空間を除いたすべてを送信できます。`IncludeFilters` と同時には使えません。
ほ OpenTelemetry 形式で追加できる統計は、p95 や p99 のようなパーセンタイルです。トリム平均などを送るときは、JSON 形式を選びます。
注 追加の統計を送ると、料金が増えます。応答時間のように、p99 が必要なメトリクスだけに指定します。'''),
 table=dict(title='CloudWatch メトリクスの|送信と参照の方法|を、目的で選ぶ', cols=['目的', '方法', '特徴'], rows=[('外部の監視製品や S3 に、継続して送る', 'メトリクスストリーム', '遅延は通常 2〜3 分'), ('少数の値を、必要なときに取得する', 'GetMetricData', '取得したメトリクスの数で課金'), ('複数のアカウントを 1 つの画面で見る', 'クロスアカウントオブザーバビリティ', 'データをコピーしない'), ('コンテナの Prometheus 形式の値を集める', 'Managed Service for Prometheus', 'PromQL で検索する'), ('アプリの OpenTelemetry の値を送る', 'CloudWatch の OTLP エンドポイント', '計装を変えずに送信できる')], hi=0, d='''し クロスアカウントオブザーバビリティでは、モニタリングアカウントにシンク、ソースアカウントにリンクを作成します。
し 1 つのソースアカウントから、5 つのモニタリングアカウントまで接続できます。
ほ ダッシュボードの共有は、AWS のアカウントを持たない人に画面を見せる機能です。メトリクスのデータは渡しません。
試 「コンテナの監視で、PromQL のクエリとアラートのルールを使い続けたい」→ Amazon Managed Service for Prometheus です。
注 GetMetricData は、取得する回数を減らすと料金が下がりますが、その分だけ検知が遅れます。'''),
 quiz=[('Amazon CloudWatch のメトリクスを、ほぼリアルタイムで Amazon S3 に保存し、売上のデータと合わせて分析したい。コードの開発と運用はしたくない。どうするか。', [('メトリクスストリームを作成し、Amazon Data Firehose から S3 に配信する', '新しい値が継続して S3 に届きます。コードは不要です。'), ('EventBridge Scheduler で Lambda 関数を起動し、GetMetricData の結果を S3 に保存する', '関数の開発と運用が必要です。メトリクスが増えると、API の上限も超えやすくなります。'), ('CloudWatch Logs の S3 へのエクスポートを、定期的に実行する', 'ログのための機能です。メトリクスは出力できません。'), ('クロスアカウントオブザーバビリティで、分析用のアカウントから参照する', 'CloudWatch の画面から参照する機能です。データは S3 に保存されません。')], 'メトリクスの継続した送信は、メトリクスストリームと Data Firehose を使います。'), ('CloudWatch メトリクスストリームで、外部の監視製品にメトリクスを送信している。Application Load Balancer の応答時間に、p99 の値がない。最小・最大・合計・件数は届いている。どうするか。', [('ストリームの統計の設定で、応答時間のメトリクスに p99 を追加する', '既定の 4 つ以外の統計は、メトリクスごとに指定した場合だけ送信されます。'), ('ALB のアクセスログを有効にし、応答時間を監視製品に送信する', '応答時間は分かりますが、別の配信と集計が必要です。ストリームの設定だけで足ります。'), ('ストリームの出力形式を、OpenTelemetry から JSON に変更する', 'どちらの形式でも、p99 は統計の設定に追加しないと送信されません。'), ('Data Firehose のバッファの時間を、300 秒から 60 秒に短縮する', '届くまでの時間が短くなるだけです。送信される統計は増えません。')], 'メトリクスストリームで p99 を送るには、追加の統計に指定します。')]),

dict(skill='4.1.5 4.1.7',
 t='|保持期間|で保管のコストを下げ、|Logs Insights| で検索する',
 wrong='無期限で保持し、1 行ずつ目で探す',
 right='30 日で期限切れにし、クエリで探す',
 need='直近のログはすぐに検索し、古いログは低コストで保管し、不要なログは削除したい',
 cmp='''
 u=users:担当者 | i+=logs:CloudWatch Logs Insights／注文番号で検索 | l-=logs:Amazon CloudWatch Logs／無期限で保持 & r+=logs:Amazon CloudWatch Logs／30 日で期限切れ
 . | s+=s3:Amazon S3／7 年間の保管 | f+=firehose:Amazon Data Firehose／継続して配信
 - u>l bad 1 件に 3 時間
 + u>i 2 分; i>r; r>f; f>s''',
 prob='412 のロググループがすべて無期限で、コストは月 310 万円だった。注文 1 件のログを探すのにも、3 時間かかった',
 key='「ログの保管のコストを下げる」「直近のログだけを検索する」→ ロググループの保持期間と、S3 ライフサイクル',
 kw=('デバッグ用のログを低い料金で取り込み、たまに検索したい', 'ログクラスの Essentials（旧 低頻度アクセス）', 'メトリクスフィルターと配信には使えない'),
 d='''場 メトリクスの送信のコストを見直した後、経理から、ログのコストについて質問がありました。月 310 万円のうち、多くが 1 年以上前のログの保管です。
場 注文の問い合わせでは、担当者がサービスごとにロググループを開き、1 件のログを探すのに 3 時間かけていました。
し ロググループの保持期間は、既定では無期限です。1 日から 3,653 日（10 年）までの、決まった日数から選びます。
ほ S3 Intelligent-Tiering のように、CloudWatch Logs にも、アクセスの頻度で保存の料金を下げる設定があります。長期の保管を CloudWatch Logs に残す場合に選びます。
試 「検索はしないが、監査のために 7 年間残す」→ S3 に配信し、S3 Glacier Deep Archive に移行します。
注 保持期間を 30 日に短くすると、30 日より前のログは削除されます。残すログは、先に S3 にエクスポートします。''',
 fig=dict(title='|30 日|は CloudWatch Logs で検索し、その後は S3 で保管する', g='''
 . | a=ecs:Amazon ECS／注文の API | p=logs:CloudWatch Logs の保持ポリシー／すべて 30 日 | . | .
 u=users:担当者 | i=logs:CloudWatch Logs Insights／注文番号で検索 | l=logs:Amazon CloudWatch Logs／412 のロググループ | t=athena:Amazon Athena／過去のログを検索 | .
 . | . | f=firehose:Amazon Data Firehose／必要なログだけ | s=s3:Amazon S3／90 日 | g=glacier:7 年で削除
 [acct 本番アカウント] i p a l f [acct ログアーカイブアカウント] t s g
 a>l 1; u>i 2; i>l; p>l 3 dash; l>f 4; f>s; t>s 5; s>g 6''', steps=['注文・決済・在庫・配送のサービスは、同じ注文番号を付けた JSON のログを書きます。', '担当者は、Logs Insights で注文番号を検索します。関連するログが、時刻の順に並びます。', 'アカウント単位の保持ポリシーが、すべてのロググループの保持期間を 30 日にそろえます。', '長期の保管が必要なログだけを、サブスクリプションフィルターと Firehose で S3 に配信します。', '30 日より前のログは、Athena で S3 のデータを SQL で検索します。', '90 日が過ぎたログは S3 Glacier Deep Archive に移行し、7 年で削除します。'], d='''し アカウント単位の保持ポリシーは、2026 年 11 月に追加された設定です。ロググループごとの設定より優先され、新しいロググループにも適用されます。
し 名前の先頭が一致するロググループだけに、別の期間を設定できます。複数のポリシーが一致すると、最も長い期間になります。
ほ AWS Config のマネージドルール（cw-loggroup-retention-period-check）は、期間が短すぎるロググループを検出します。無期限は準拠と判定されます。
試 「S3 の 5 年前のログを、12 時間以内に取り出せればよい」→ S3 Glacier Deep Archive の標準の取り出しです。
注 期限切れのログが実際に削除されるまでに、最大で 72 時間ほどかかります。その間の保管の料金はかかりません。'''),
 code=dict(title='|注文の追跡と失敗の集計|を、Logs Insights のクエリで行う', sec='Logs Insights QL ・ CloudWatch Logs', cap='1 件の注文の追跡、失敗の多い API の集計、JSON でないログの集計を行う、3 つのクエリ', lang='sql', src='''# 1. 1 件の注文を、複数のサービスのログで追跡する
fields @timestamp, @log, service, msg, ms
| filterIndex orderId = "A-20261222-0417"
| sort @timestamp asc
| limit 200

# 2. 失敗の多い API を、5 分ごとに集計する
filter status >= 500
| stats count(*) as errors,
        pct(ms, 99) as p99 by path, bin(5m)
| sort errors desc
| limit 20

# 3. JSON でないログから、値を抽出する
filter @message like /timeout/
| parse @message "provider=* took=*ms" as provider, took
| stats count(*) as n, max(took) as worst by provider
| sort n desc''', marks=[(3, 'filterIndex', 'フィールドインデックスを使い、一致しないログの読み取りを省きます。'), (10, 'pct', 'p99 の応答時間です。bin(5m) で、いつから遅くなったかが分かります。'), (16, 'parse', '文の * の位置から値を取り出し、provider と took の名前を付けます。')], d='''し フィールドインデックスは、ポリシーで 20 個までの項目を登録します。ログクラスが標準のロググループだけで使えます。
し クエリの料金は、読み取ったログの量で決まります。期間とロググループを絞り、インデックスを使うと下がります。
ほ フィルターパターンの検索（FilterLogEvents）は、語句に一致する行を返すだけです。集計や並べ替えには、Logs Insights を使います。
ほ 届いたログをその場で確認するときは、Live Tail を使います。デプロイの直後の確認に向きます。
注 クエリは 1 つずつ実行します。終わらないクエリは、60 分でタイムアウトします。'''),
 table=dict(title='ログの|保管場所|を、検索する頻度で選ぶ', cols=['検索する頻度', '保管場所', '検索の方法'], rows=[('毎日検索し、アラームにも使う', 'CloudWatch Logs（標準）', 'Logs Insights・Live Tail'), ('たまに検索する', 'CloudWatch Logs（Essentials）', 'Logs Insights'), ('月に数回、ほかのデータと合わせる', 'S3 標準・S3 標準 - IA', 'Athena'), ('監査のときだけ取り出す', 'S3 Glacier Deep Archive', '復元した後に Athena'), ('検索も保管も不要', '送信しない', 'なし')], hi=0, d='''し Essentials で下がるのは、取り込みの料金だけです。保管と、Logs Insights のクエリの料金は、標準と同じです。
し Firehose は、CloudWatch Logs の圧縮を展開し、ログの本文だけを取り出して S3 に保存できます。Athena で検索しやすい形になります。
ほ S3 標準 - IA に移行できるのは、S3 標準に 30 日以上置いた後です。Deep Archive の最低保管期間は、180 日です。
試 「VPC フローログを、低コストで長期間保管する」→ CloudWatch Logs を経由せず、S3 に直接配信します。'''),
 quiz=[('AWS Lambda のログを、30 日間は Amazon CloudWatch で検索し、その後は 5 年間、最も低いコストで保管したい。取り出しは年に 1 回で、12 時間待てる。どうするか。', [('ログを Data Firehose で S3 に配信し、S3 Glacier Deep Archive に移行する。ロググループの保持期間は 30 日にする', '検索する期間と、低コストで保管する期間を分けられます。'), ('ロググループの保持期間を、1,827 日（5 年）に設定する', '保存はできますが、S3 Glacier Deep Archive より保管のコストが高くなります。'), ('ロググループを、ログクラスの Essentials で作り直し、保持期間を 5 年にする', '下がるのは取り込みの料金だけです。保管の料金は標準と同じです。'), ('ログを Data Firehose で S3 に配信し、S3 標準 - IA に移行する。ロググループの保持期間は 30 日にする', '年に 1 回で 12 時間待てるなら、S3 Glacier Deep Archive のほうが低コストです。')], '検索する 30 日は CloudWatch Logs、長期の保管は S3 Glacier に分けます。'), ('CloudWatch Logs Insights で、直近 1 時間にタイムアウトが多かった Lambda 関数を、多い順に 10 個表示したい。どのクエリを使うか。', [('filter @message like /Task timed out/ | stats count(*) as n by @log | sort n desc | limit 10', 'タイムアウトの行を絞り、ロググループごとに数えて、多い順に並べます。'), ('filter @message like /Task timed out/ | stats count(*) as n by bin(1h) | sort n desc | limit 10', '時間ごとの件数になります。どの関数で多いかは分かりません。'), ('stats count(*) as n by @log | sort n desc | limit 10', 'タイムアウトで絞っていないので、ログの行が多い順になります。'), ('filter @message like /Task timed out/ | sort @timestamp desc | limit 10', '最新の 10 行が並ぶだけです。関数ごとの件数は集計されません。')], 'filter で絞り、stats で数え、sort と limit で上位を表示します。')]),

dict(skill='4.1.1 4.1.8 4.1.K4 4.1.K5',
 t='|KMS・データ保護ポリシー・Object Lock| でログを保護する',
 wrong='全開発者に閲覧と削除を許可する',
 right='マスクし、閲覧と削除の権限を絞る',
 need='ログの個人情報を保護し、保管期間が終わるまで、管理者でもログを削除できないようにしたい',
 cmp='''
 d=users:開発者 140 人 | l-=logs:Amazon CloudWatch Logs／電話番号が見える & m+=logs:Amazon CloudWatch Logs／電話番号をマスク | k+=kms:AWS KMS／ログ用のキー
 o+=users:許可した 6 人 | f+=firehose:Amazon Data Firehose／継続して配信 | s+=s3:S3 Object Lock／7 年間の保管
 - d>l bad 閲覧と削除
 + d>m マスクした値; o>m; m>k; m>f; f>s''',
 prob='デバッグ用のログに、会員の電話番号が 21 万件あった。開発者 140 人が閲覧でき、ロググループの削除もできた',
 key='「ログの個人情報を隠す」「一部の担当者だけが元の値を見る」→ データ保護ポリシーと、logs:Unmask の許可',
 kw=('ログを自社のキーで暗号化し、キーの使用も記録したい', 'ロググループに KMS のキーを関連付ける', 'キーポリシーで、logs のサービスを許可する'),
 d='''場 Logs Insights で、注文のログを 2 分で探せるようになりました。しかし、電話番号でも検索でき、21 万件が見つかります。
場 開発者が、デバッグのために会員の情報をログに書いていました。本番のログを見られる 140 人の全員が、ロググループの削除もできます。
し データ保護ポリシーは、ログを取り込むときに機密データを検出し、`*` に置き換えて表示します。Logs Insights やサブスクリプションフィルターの結果も、マスクされます。
ほ KMS での暗号化では、ログを閲覧する権限のある人に、元の値が見えます。個人情報を隠すには、データ保護ポリシーが必要です。
試 「CloudWatch Logs に送る前に暗号化し、AWS にも平文を渡さない」→ アプリの中でのクライアント側の暗号化です。暗号化した値は検索できません。
注 マスクされるのは、ポリシーを設定した後に取り込んだログだけです。すでにある 21 万件は、保持期間の 30 日で削除されるのを待つか、ログストリームを削除します。''',
 fig=dict(title='ログの|書き込み・閲覧・削除|の権限を、別のロールに分ける', g='''
 d=users:開発者 140 人 | k=kms:AWS KMS／ログ用のキー | c=cloudtrail:AWS CloudTrail／元の値の閲覧を記録 | .
 v=users:許可した 6 人 | l=logs:Amazon CloudWatch Logs／マスクと削除保護 | f=firehose:Amazon Data Firehose／継続して配信 | s=s3:S3 Object Lock／7 年間の保管
 . | a=ecs:Amazon ECS／注文の API | . | .
 [acct 本番アカウント] k c l f a [acct ログアーカイブアカウント] s
 a>l 1; l>k 2; d>l 3; v>l 4; l>c dash; l>f 5; f>s''', steps=['注文の API のロールには、ログの書き込みだけを許可します。通信は TLS で暗号化されます。', 'CloudWatch Logs が、カスタマーマネージドキーでログを暗号化します。使用はキーポリシーで許可します。', '開発者には閲覧だけを許可します。電話番号は、データ保護ポリシーでマスクされて表示されます。', 'logs:Unmask を許可した 6 人だけが、元の値を表示できます。操作は CloudTrail に記録されます。', 'マスクしたログを別のアカウントの S3 に保管し、7 年間は削除できないようにします。'], d='''し 電話番号のマネージドデータ識別子は、日本の番号に対応していません。正規表現でカスタムデータ識別子を作成します。1 つのポリシーに、既定で 10 個まで登録できます。
し ロググループの削除保護を有効にすると、無効に戻すまで削除できません。無効にする操作は、SCP で管理者にも禁止します。
し S3 Object Lock のコンプライアンスモードでは、保持期間が終わるまで、ルートユーザーもオブジェクトを削除できません。
ほ 一元化ルールは、組織のロググループを 1 つのアカウントにコピーする機能です。既定ではマスクする前のログがコピーされるので、マスクを適用する設定が必要です。
試 「メトリクスも自社のキーで暗号化したい」→ `AssociateDatasetKmsKey` API で、メトリクスのデータセットに、対称のカスタマーマネージドキーを関連付けます。'''),
 code=dict(title='|ログ用の KMS キー|を作成し、ロググループに関連付ける', sec='CloudFormation ・ AWS KMS', cap='1 つのロググループだけに使えるキーと、削除保護を有効にしたロググループのテンプレート', lang='yaml', src='''LogKey:
  Type: AWS::KMS::Key
  Properties:
    EnableKeyRotation: true
    KeyPolicy: { Version: "2012-10-17", Statement: [
      { Sid: Admin, Effect: Allow, Action: "kms:*", Resource: "*",
        Principal: { AWS: !Ref KeyAdminArn } },
      { Sid: Logs, Effect: Allow, Resource: "*",
        Principal: { Service: logs.ap-northeast-1.amazonaws.com },
        Action: [ "kms:Encrypt*", "kms:Decrypt*", "kms:ReEncrypt*",
          "kms:GenerateDataKey*", "kms:Describe*" ],
        Condition: { ArnEquals: {
          "kms:EncryptionContext:aws:logs:arn": !Sub
"arn:aws:logs:${AWS::Region}:${AWS::AccountId}:log-group:/order" }}}]}
OrderLog:
  Type: AWS::Logs::LogGroup
  Properties:
    LogGroupName: /order
    RetentionInDays: 30
    KmsKeyId: !GetAtt LogKey.Arn
    DeletionProtectionEnabled: true''', marks=[(9, 'logs.ap-northeast-1', 'キーの使用を許可する相手です。リージョンごとのサービス名を書きます。'), (13, 'EncryptionContext', 'このロググループの暗号化と復号だけに、キーの使用を限定します。'), (20, 'KmsKeyId', '関連付けた後に取り込むログを、このキーで暗号化します。')], d='''し 既存のロググループには、AssociateKmsKey API でキーを関連付けます。反映まで、最大で 5 分かかります。
し 使えるのは、同じリージョンの対称キーだけです。非対称キーは使えません。
ほ キーを関連付けないロググループも、CloudWatch Logs が管理するキーで暗号化されています。自社のキーが必要なのは、使用の記録や無効化を管理したいときです。
注 キーを削除すると、そのキーで暗号化したログは読めなくなります。保持期間が終わるまで、キーを残します。
注 Logs Insights のクエリの結果は、別に暗号化されます。自社のキーを使うには、クエリの結果にもキーを関連付けます。'''),
 table=dict(title='ログの保護の方法を、|保護する対象|で選ぶ', cols=['保護する対象', '方法', '要点'], rows=[('転送中のログ', 'TLS・VPC エンドポイント', 'AWS の API は TLS で通信する'), ('保管中のログ', 'KMS のカスタマーマネージドキー', 'キーポリシーで logs を許可する'), ('ログの中の個人情報', 'データ保護ポリシー', '元の値の表示には logs:Unmask が必要'), ('AWS に渡す前の機密データ', 'クライアント側の暗号化', '暗号化した値は検索できない'), ('保管したログの削除', '別のアカウントと S3 Object Lock', '保持期間が終わるまで削除できない')], hi=2, d='''し データ保護ポリシーは、アカウント単位でも設定できます。ロググループのポリシーと両方あるときは、両方の対象がマスクされます。
し 検出の結果は、別のロググループ・S3・Firehose に送信できます。マスクした件数は、LogEventsWithFindings のメトリクスで確認できます。
ほ Amazon Macie は、S3 のオブジェクトから機密データを検出するサービスです。CloudWatch Logs は対象外です。
試 「ログを書くアプリの修正に 3 か月かかる。それまで個人情報を隠したい」→ データ保護ポリシーです。
注 マスクは、ログに書いてよい理由にはなりません。アプリの修正も並行して進めます。'''),
 quiz=[('Amazon CloudWatch Logs のロググループに、カスタマーマネージドキーを関連付けようとすると、キーが存在しないか、使用を許可されていないというエラーになる。キーは同じリージョンにあり、有効である。どうするか。', [('キーポリシーで、logs のサービスプリンシパルに暗号化と復号を許可する', 'CloudWatch Logs がキーを使えるようになり、関連付けに成功します。'), ('ログを書き込む IAM ロールに、kms:Decrypt を許可する', 'ログを暗号化するのは CloudWatch Logs です。書き込むロールへの許可では解決しません。'), ('キーをマルチリージョンキーで作り直し、別のリージョンに複製する', 'キーは同じリージョンにあります。複製しても、許可の不足は変わりません。'), ('RSA の非対称キーを作成し、ロググループに関連付ける', 'CloudWatch Logs が使えるのは、対称キーだけです。')], 'ロググループのキーには、logs のサービスプリンシパルを許可するキーポリシーが必要です。'), ('アプリケーションのログに、メールアドレスが混ざることがある。開発者は障害の調査でログを閲覧する。アプリはすぐに修正できない。最も少ない運用の負担で、開発者にメールアドレスを見せないようにするには、どうするか。', [('ロググループにデータ保護ポリシーを設定し、logs:Unmask を限られた担当者だけに許可する', 'メールアドレスは自動で検出され、マスクされて表示されます。ほかの内容は閲覧できます。'), ('ロググループをカスタマーマネージドキーで暗号化し、開発者に復号を許可しない', '復号するのは CloudWatch Logs です。閲覧の権限がある開発者には、平文で表示されます。'), ('サブスクリプションフィルターで Lambda に送り、置き換えたログを別のロググループに書く', '関数の開発と運用が必要です。元のロググループには、平文が残ります。'), ('Amazon Macie で機密データの検出ジョブを作成し、ロググループを調べる', 'Macie の対象は S3 のオブジェクトです。CloudWatch Logs は調べられません。')], 'ログの中の個人情報は、データ保護ポリシーでマスクします。')])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', 'メトリクスの収集とアラーム、ストリームでの送信'),
 ('logs', 'Amazon CloudWatch Logs', 'ログの保存・検索・マスクと、件数の抽出'),
 ('ssm', 'AWS Systems Manager', 'CloudWatch エージェントの設定と導入'),
 ('kinesis', 'Amazon Kinesis Data Streams', '複数のアプリに、ログをリアルタイムに配信'),
 ('firehose', 'Amazon Data Firehose', 'S3 と外部の監視製品への継続した配信'),
 ('s3', 'Amazon S3', 'ログの長期保管と、削除の防止'),
 ('opensearch', 'Amazon OpenSearch Service', 'ログの全文検索とダッシュボード'),
 ('kms', 'AWS KMS', 'ロググループを暗号化するキーの管理')]
SOURCES = ['https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html|CloudWatch：メトリクスの概念',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Install-CloudWatch-Agent.html|CloudWatch エージェント',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/MonitoringLogData.html|CloudWatch Logs：メトリクスフィルター',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/SubscriptionFilters.html|CloudWatch Logs：サブスクリプションフィルター',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html|CloudWatch：メトリクスストリーム',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html|CloudWatch Logs：ログクラス',
 'https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-log-retention/|CloudWatch Logs：アカウント単位の保持ポリシー',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html|CloudWatch Logs：KMS での暗号化',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html|CloudWatch Logs：機密データのマスク']
