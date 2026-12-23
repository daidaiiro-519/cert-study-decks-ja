# -*- coding: utf-8 -*-
"""SAP-C03 分野5 その3（タスク 5.3：オブザーバビリティ）の原稿。"""
META = dict(gl_per=10,
 id='sap-5c',
 task='5.3',
 title='オブザーバビリティ',
 part_title='分野5 その3',
 task_ja='監視・ログ・オブザーバビリティの方法を設計する',
 hero=('遅い場所が、', 'すぐに分かる'),
 hero_sub='Amazon CloudWatch・AWS X-Ray・AWS Distro for OpenTelemetry・Container Insights・Application Signals・CloudWatch RUM・CloudWatch Synthetics',
 intro='1 日に何度も公開できますが、遅延の原因の特定に 3 時間かかります。分散トレース・ログ・通知・AI の品質・SLO の設計を、7 つのケースで学びます。',
 how_title='モニタリングは、|収集 → 検知 → 目標|の順に設計する',
 how=[('1. 収集', 'blue', 'otel:OpenTelemetry|アプリを計装 -> cloudwatch:CloudWatch|3 つのデータ', ['トレース ID で、サービス間の処理を追跡します。', 'コンテナの単位で、メモリと再起動を記録します。', '40 アカウントのログを、1 か所に集約します。']), ('2. 検知', 'purple', 'cloudwatch:複合アラーム|影響を判定 -> sns:Amazon SNS|担当者に通知', ['お客様への影響があるときだけ、通知します。', 'AI の正解率とドリフトを、毎日測定します。', '影響のないアラームは、翌朝に確認します。']), ('3. 目標', 'green', 'rum:CloudWatch RUM|実際の画面 -> cloudwatch:SLO|目標と比較', ['画面の速さとエラーを、端末ごとに測ります。', '夜間は、カナリアが購入の操作を試します。', '公開の可否は、エラーバジェットで決めます。'])],
 goal='注文の遅延の原因を、5 分以内に特定できる構成',
 back='7 つの間違いを直した構成',
 closing=('トレースで原因を特定し、', 'SLO で公開を判断する'),
 rules=[('トレース ID を、ログにも出力する', '遅い処理から、そのときのログをすぐに開ける'), ('お客様への影響を条件に通知する', 'CPU などの原因の値は、翌朝に各チームが確認する'), ('SLO とエラーバジェットを決める', '公開の継続と停止を、同じ数値で判断する')],
 next='次は「分野5 その4・運用の自動化」（タスク 5.4）',
 terms={'ドリフト': '時間の経過で、入力データの傾向や正解との関係が学習時から変わり、モデルの予測がずれること', 'トランザクション': '利用者の一連の操作（商品の選択から購入まで）を、1 つの単位として扱ったもの', '合成トランザクション': 'スクリプトが利用者の操作を再現し、画面や API が動くかを定期的に確認する監視の方法', 'リアルユーザーモニタリング': '実際の利用者のブラウザやアプリから、表示の速さとエラーを収集する監視の方法（RUM）', 'RUM': 'リアルユーザーモニタリング。実際の利用者の画面から、速さとエラーを収集する監視の方法', 'カナリア': 'CloudWatch Synthetics が定期的に実行する、利用者の操作を再現したスクリプト', 'カナリアデプロイ': '一部の利用者だけに新しいバージョンを公開し、問題がなければ全体に広げる公開の方法', '分散トレース': '複数のサービスを通る 1 つのリクエストを、処理の順番と時間の記録として追跡する方法', 'トレース ID': '1 つのリクエストの全部の処理に共通で付ける番号。サービス間は HTTP ヘッダーで渡す', 'コレクター': '各サービスからトレースとメトリクスを受け取り、変換して X-Ray などに送るソフトウェア', '自動計装': 'アプリのコードを変更せずに、HTTP・AWS SDK・データベースの呼び出しを記録する計装の方法', 'Transaction Search': 'X-Ray に送ったスパンを CloudWatch Logs に保存し、属性の値で検索できる機能', 'Application Signals': 'CloudWatch Application Signals。サービスの一覧・正常性・SLO を自動で表示する機能', 'Container Insights': 'ECS と EKS の CPU・メモリ・再起動の回数を、コンテナの単位まで集計する CloudWatch の機能', 'アドオン': 'EKS のクラスターに追加するソフトウェアを、AWS がバージョンまで管理して提供する機能', 'OOMKilled': 'メモリの上限を超えたコンテナが、強制的に終了されたことを示す Kubernetes の状態', 'CrashLoopBackOff': 'コンテナが起動の直後に終了し、Kubernetes が間隔を広げながら再起動を繰り返している状態', 'Fluent Bit': 'コンテナのログを収集し、CloudWatch Logs などに送信する、オープンソースの軽量なソフトウェア', '一元化ルール': 'CloudWatch Logs で、組織のアカウントのロググループを、1 つのアカウントに自動でコピーする設定', 'クロスアカウントオブザーバビリティ': 'ほかのアカウントのメトリクス・ログ・トレースを、監視アカウントから参照する CloudWatch の機能', 'Security Lake': 'Amazon Security Lake。セキュリティのログを OCSF 形式で S3 に集めるサービス', 'OCSF': 'Open Cybersecurity Schema Framework。セキュリティのログの形式をそろえるオープンな標準', '欠落データ': 'アラームの評価のときに、メトリクスの値が届いていない期間のデータ', '猶予期間': 'タスクの起動の直後に、失敗したヘルスチェックの結果を無視する時間', '正解率': '正解付きの質問のうち、AI の回答が正解と一致したと評価された割合', 'Data Capture': 'SageMaker AI のエンドポイントの入力と予測を、S3 に自動で保存する機能', 'AgentCore Evaluations': 'エージェントの回答の正確さやツールの選択を、評価器で採点する Amazon Bedrock AgentCore の機能', 'Internet Monitor': 'CloudWatch Internet Monitor。インターネットの障害の影響を、都市と通信会社の単位で示す機能', 'SLI': 'サービスレベル指標。成功したリクエストの割合など、サービスの品質を表す測定値', 'エラーバジェット': 'SLO を達成しながら許容できる失敗の量。目標が 99.9% なら、残りの 0.1% の分', 'OpsCenter': 'Systems Manager の機能。運用の問題を OpsItem として記録し、関連するランブックを示す'},
 d_how='''章 タスク 5.3 で問われるのは、標準の計装、コンテナ、ログの集約、アラート、AI と ML、ユーザー体験、SLO の 7 つです。
章 共通する考え方は、サーバーの状態ではなく、お客様への影響から調べ始めることです。
読 左の列は収集するデータ、中央の列は通知の条件、右の列はお客様の体験を測る方法と目標です。左から順に整えます。''',
 d_task='''章 OpenTelemetry と AWS X-Ray で、複数のサービスにまたがる処理を追跡します。
章 Container Insights と CloudWatch Logs で、コンテナと 40 アカウントのログを調べます。
章 複合アラーム・SLO・バーンレートで、対応が必要な障害だけを通知します。
読 ケース 1〜3 が収集、ケース 4・5 が検知、ケース 6・7 がユーザー体験と SLO です。''',
 goal_g='''
 . | y=synthetics:CloudWatch Synthetics／購入の操作#6 | x=xray:AWS X-Ray／処理ごとの時間#1 | o=cloudwatch:CloudWatch Application Signals／注文の SLO#7 | .
 u=users:お客様 | a=ecs:Amazon ECS／通販の 14 サービス#1 | l=logs:CloudWatch Logs／40 アカウントのログ#3 | k=cloudwatch:CloudWatch 複合アラーム／影響と SLO の判定#4 | .
 . | r=rum:CloudWatch RUM／画面の速さとエラー#6 | f=firehose:Amazon Data Firehose／圧縮 | s=sns:Amazon SNS／緊急の通知#4 | w=users:オンコール担当者
 . | b=bedrock:Amazon Bedrock／問い合わせの AI#5 | h=eks:Amazon EKS／配送クラスター#2 | g=s3:Amazon S3／7 年の保存#3 | .
 [acct 通販アカウント] y a r [acct 監視アカウント] x o k s l f [acct AI 共通アカウント] b [acct 加工会社アカウント] h [acct ログアーカイブアカウント] g
 u>a; u>r dash; y>a; a>x; a>l; x>o; o>k; k>s; s>w; h>l; b>l; l>f; f>g''',
 d_goal='''章 中央の監視アカウントに、各アカウントのトレース・メトリクス・ログを集めます。担当者は、1 つのアカウントだけで調査できます。
章 担当者に緊急で通知する条件は 2 つです。注文の失敗などのお客様への影響と、エラーバジェットの急な消費を、複合アラームで判定します。
読 左の列と、下の段の Bedrock・EKS が監視の対象です。中央の枠が監視アカウント、右端が通知を受けるオンコール担当者です。
読 下の段の右は、ログアーカイブアカウントの S3 です。監視アカウントのログを、Firehose が圧縮して保存します。
読 需要予測のドリフトの監視と、公開を止める Lambda 関数は、図では省略しています。ケース 5 とケース 7 の構成図で確認します。''',
 no=('環境', 'リソース', 'リクエスト', 'エンドポイント', 'エージェント', 'ツール', '実行環境', 'ソリューション', 'インストール', 'パッケージ', 'ベクトル', 'バージョン', 'ロール', 'コンピューティング', 'ソースアカウント', 'データポイント', 'イメージ', 'ID', 'ENABLED'))
CASES = [
dict(skill='5.3.1',
 t='|AWS X-Ray|の分散トレースで、遅いサービスを特定する',
 wrong='サービスごとのログを時刻で照合する',
 right='分散トレースで処理時間を追跡する',
 need='14 のサービスを通る注文が遅いとき、原因のサービスを数分で特定したい',
 cmp='''
 u=users:お客様 | o=ecs:Amazon ECS／注文サービス | z=ecs:Amazon ECS／在庫サービス
 e=users:開発チーム | l-=logs:CloudWatch Logs／サービスごとのログ & x+=xray:AWS X-Ray／1 本のトレース | d=dynamodb:Amazon DynamoDB／在庫の表
 [acct 通販アカウント] o z l x d
 - u>o; o>z; z>d; o>l; e>l bad 3 時間
 + u>o; o>z; z>d; o>x dash; e>x 4 分''',
 prob='「注文が遅い」という連絡で 5 チームがログを照合し、在庫の照会が原因だと特定するまでに 3 時間かかった',
 key='「複数のサービスにまたがる遅延の原因」「ベンダーに依存しない計装」→ OpenTelemetry（ADOT）と AWS X-Ray',
 kw=('X-Ray SDK で計装したアプリを、今後の新機能も使えるように更新したい', 'OpenTelemetry（ADOT）への移行', 'X-Ray の SDK とデーモンはメンテナンスモード'),
 d='''場 カナリアデプロイで、公開の失敗は数秒で元に戻せるようになりました。次に多い問い合わせが「注文が遅い」です。
場 通販の注文は、1 回で 14 のサービスを通ります。各チームは自分のログだけを確認し、「自分のサービスは正常」と答えました。
し 計装したサービスは、トレース ID を HTTP ヘッダー（W3C の `traceparent` か `X-Amzn-Trace-Id`）で次のサービスに渡します。
し X-Ray の既定のサンプリングは、1 秒ごとに最初の 1 件と、残りの 5% です。注文の API だけ割合を上げるルールも作れます。
ほ CloudWatch Logs Insights は、条件に合うログの検索に向きます。サービス間の呼び出しの順番と時間は、トレースで確認します。
試 「サービスの呼び出し関係を図で表示し、エラーの多いサービスを探す」→ X-Ray のトレースマップです。''',
 fig=dict(title='|トレース ID|で、遅い処理とログを関連付ける', g='''
 u=users:お客様／注文 | b=alb:Application Load Balancer／受付 | o=ecs:Amazon ECS／注文サービス | z=ecs:Amazon ECS／在庫サービス | d=dynamodb:Amazon DynamoDB／在庫の表を全件読み取り!
 e=users:開発チーム／原因の調査 | x=xray:AWS X-Ray／トレース | c=otel:AWS Distro for OpenTelemetry／コレクター | . | .
 . | . | l=logs:CloudWatch Logs／トレース ID 付きのログ | . | .
 [acct 通販アカウント] b o z d x c l
 u>b 1; b>o; o>z 2; z>d 3 bad 2.8 秒; o>c 4; z>c; c>x; c>l; e>x 5''', steps=['ALB が、注文のリクエストに `X-Amzn-Trace-Id` ヘッダーを追加します。', '注文サービスは、在庫サービスを呼び出すときに、同じトレース ID をヘッダーで渡します。', '在庫サービスが、在庫の表を全件読み取っています（Scan）。この処理だけで 2.8 秒かかります。', '各サービスの ADOT コレクターが、スパンを X-Ray に、ログを CloudWatch Logs に送ります。', '開発チームは X-Ray で遅いスパンを開き、同じトレース ID のログから条件を調べます。'], d='''し ECS では、ADOT のコレクターを、アプリと同じタスクのサイドカーコンテナとして動かします。
し Transaction Search を有効にすると、スパンは CloudWatch Logs の `aws/spans` に保存されます。注文番号などの属性で検索できます。
ほ 在庫の表の遅延は、サーバーを増やしても直りません。商品 ID をキーにした Query に変更し、必要な項目だけを読み取ります。
試 「一部の利用者だけが遅い」→ 平均の応答時間ではなく、p99 とトレースの属性で、遅いリクエストの共通点を調べます。
注 トレース ID は、アプリがログに出力しなければ残りません。ログの形式を JSON にそろえ、`trace_id` の項目を追加します。'''),
 code=dict(title='|注文番号と欠品の有無|を、スパンに記録する', sec='Python ・ OpenTelemetry', cap='在庫の確保を 1 つのスパンにし、検索に使う属性を付けるコード', lang='python', src='''from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode

tracer = trace.get_tracer("shop.order")

def reserve(order, stock):
    with tracer.start_as_current_span("reserve-stock") as span:
        span.set_attribute("order.id", order.id)
        span.set_attribute("order.items", len(order.items))
        try:
            result = stock.reserve(order.items)
            span.set_attribute("stock.shortage", result.shortage)
            return result
        except Exception as e:
            span.record_exception(e)
            span.set_status(Status(StatusCode.ERROR))
            raise

# HTTP・AWS SDK・DB の呼び出しは、自動計装で記録される''', marks=[(7, 'start_as_current', 'この処理の開始と終了の時刻が、1 つのスパンになります。'), (8, 'order.id', '注文番号からトレースを検索できます。氏名や住所は記録しません。'), (16, 'ERROR', '失敗したスパンとして記録し、エラーのトレースだけを検索できます。')], d='''し `tracer` の名前には、計装したモジュールの名前を付けます。どのコードが作ったスパンかを区別できます。
し 自動計装は、`opentelemetry-instrument` コマンドでアプリを起動して有効にします。HTTP や AWS SDK の呼び出しが記録されます。
ほ 業務の値（注文番号、商品の数）は、自動計装では記録されません。このコードのように、手動で属性を追加します。
注 スパンの属性は、トレースを閲覧できる全員に見えます。個人情報やトークンを入れないように、レビューで確認します。'''),
 table=dict(title='メトリクス・トレース・ログを、|調べたいこと|で使い分ける', cols=['調べたいこと', '使うデータ', 'サービスと機能'], rows=[('いつから、どのくらい遅いか', 'メトリクス', 'CloudWatch メトリクス'), ('どのサービスの処理が遅いか', 'トレース', 'X-Ray・Transaction Search'), ('エラーのときの入力と状態', 'ログ', 'CloudWatch Logs Insights'), ('サービスの依存関係と正常性', '3 つの組み合わせ', 'Application Signals'), ('障害の原因の候補', '3 つとデプロイの履歴', 'AWS Ops Agent（旧 AWS DevOps Agent）')], hi=1, d='''し 調査は、メトリクスで異常の時刻を確認し、トレースでサービスを絞り、ログで原因を特定する順に進めます。
ほ AWS Ops Agent は、AI がメトリクス・ログ・デプロイの履歴を調べ、原因の候補と対応の案を示すサービスです。
ほ CloudWatch Omni は、アプリと AI エージェントのデータを 1 つの画面で調べる、2026 年 9 月に発表された機能です。
試 「コードを変更した時刻と、遅延が始まった時刻の関係を調べる」→ デプロイの履歴とメトリクスを同じ時間軸で比較します。'''),
 quiz=[('Java・Python・Go の 20 のマイクロサービスがある。ベンダーに依存しない標準の計装で、リクエストの経路と処理時間を記録したい。アプリのコードの変更は、最小限にする。どうするか。', [('AWS Distro for OpenTelemetry の自動計装を導入し、トレースを AWS X-Ray に送る', '標準の形式で計装でき、HTTP や AWS SDK の呼び出しは、コードを変更せずに記録できます。'), ('各サービスに X-Ray SDK を組み込み、X-Ray デーモンでトレースを送る', 'X-Ray 専用の計装です。SDK とデーモンはメンテナンスモードで、OpenTelemetry への移行が推奨されています。'), ('全サービスのログを CloudWatch Logs に送り、Logs Insights で時刻順に検索する', '同時に処理したリクエストのログが混ざり、1 つのリクエストの経路を特定できません。'), ('Container Insights を有効にし、サービスごとの CPU とメモリを比較する', 'リソースの使用量のデータです。リクエストの経路と、呼び出しごとの時間は分かりません。')], 'サービスをまたぐ処理は、OpenTelemetry で計装し、分散トレースで追跡します。'), ('注文サービスは、SQS を経由してメール送信のサービスに処理を渡す。どちらのトレースも X-Ray に届くが、1 本につながらず、別のトレースになる。原因はどれか。', [('SQS のメッセージで、トレースのコンテキストを引き継いでいない', '送信側がメッセージの属性（`AWSTraceHeader` など）に入れ、受信側が読み取る必要があります。'), ('X-Ray のサンプリングルールの割合が低い', '割合が低いと、記録される件数が減ります。両方のトレースが届いているので、原因ではありません。'), ('SQS の可視性タイムアウトが、メール送信の処理時間より短い', '同じメッセージが、もう一度処理される原因です。トレースの引き継ぎには影響しません。'), ('メール送信のサービスのロールに、X-Ray への書き込みの権限がない', '権限がなければ、メール送信のトレースは X-Ray に届きません。')], '非同期の処理では、メッセージの属性でトレースのコンテキストを渡します。')]),

dict(skill='5.3.2',
 t='|Container Insights|で、Pod の再起動の原因を特定する',
 wrong='ノードの CPU 使用率だけを監視する',
 right='Pod とコンテナの単位で監視する',
 need='EKS と ECS で、メモリを使い切ったコンテナと、再起動の原因を特定したい',
 cmp='''
 n=ec2:Amazon EC2／ノード | m-=cloudwatch:Amazon CloudWatch／CPU 40% & i+=cloudwatch:Container Insights／メモリが上限 | w=users:加工会社の開発チーム
 c=ci-cube:配送の Pod／1 日 90 回再起動! | . | .
 [acct 加工会社アカウント] n c m i [box 配送クラスター（EKS）] n c
 - n>m; c>m x 収集しない; m>w bad 正常と判断
 + n>i; c>i; i>w 上限の不足''',
 prob='配送クラスターの Pod が 1 日に 90 回再起動していたが、監視はノードの CPU（40%）だけだったので、正常と判断していた',
 key='「Pod・タスク・コンテナごとの CPU とメモリ」「再起動の回数」→ CloudWatch Container Insights',
 kw=('Prometheus のメトリクスと PromQL を、サーバーを管理せずに使い続けたい', 'Amazon Managed Service for Prometheus', '可視化には Amazon Managed Grafana を使う'),
 d='''場 分散トレースで、遅いサービスは 4 分で特定できるようになりました。次は、加工会社が管理する配送クラスター（EKS）です。
場 配送状況の更新がときどき遅れます。Pod は 1 日に 90 回再起動していましたが、監視画面にあるのは EC2 ノードの CPU だけでした。
し EKS では、CloudWatch Observability アドオンが、各ノードにエージェントを配置します。OpenTelemetry 方式の収集は 30 秒間隔です。
し 再起動の回数・メモリの使用量・上限に対する割合を、クラスター、名前空間、Pod、コンテナの順に絞って表示します。
ほ EC2 の標準のメトリクスには、メモリの使用率も、Pod ごとの値もありません。CloudWatch エージェントなどでの収集が必要です。
試 「ECS のタスクとコンテナの単位で確認する」→ オブザーバビリティが強化された Container Insights（`enhanced`）です。''',
 fig=dict(title='|Container Insights とログ|で、再起動の理由を確認する', g='''
 c=ci-cube:配送の Pod／メモリの上限 512 MiB | a=cloudwatch:CloudWatch エージェント／30 秒ごとに収集 | i=cloudwatch:Container Insights／Pod ごとのメモリと再起動 | w=cloudwatch:CloudWatch アラーム／1 時間に 3 回超 | .
 . | f=ci-tool:Fluent Bit／コンテナのログ | l=logs:CloudWatch Logs／終了した Pod のログ | s=sns:Amazon SNS／チームのトピック | t=users:配送の開発チーム
 [acct 加工会社アカウント] c a f i l w s [box 配送クラスター（EKS）] c a f
 c>a 1; a>i 2; c>f; f>l 3; i>w 4; w>s; s>t; i>l 5 dash''', steps=['各ノードの CloudWatch エージェントが、Pod とコンテナの CPU・メモリ・再起動の回数を収集します。', '開発チームは Container Insights で配送の名前空間を選び、メモリが上限の 512 MiB に達した Pod を見つけます。', 'Fluent Bit が、コンテナのログを CloudWatch Logs に送ります。終了した Pod のログも残ります。', '再起動が 1 時間に 3 回を超えると、アラームが SNS を通じて配送の開発チームに通知します。', '開発チームは、再起動の理由（OOMKilled）と直前のログを確認し、メモリの上限を 768 MiB に変更します。'], d='''し Pod の `limits` を超えてメモリを使うと、コンテナは強制的に終了されます。CPU は上限を超えても終了せず、処理が遅くなります。
し ログは、`/aws/containerinsights/クラスター名/application` などのロググループに分かれて保存されます。
ほ `kubectl logs --previous` でも、直前のコンテナのログを確認できます。ただし、Pod が削除されると表示できません。
試 「メモリの上限を上げても、同じ間隔で再起動が続く」→ メモリリークを疑い、使用量が増え続けていないかをグラフで確認します。
注 担当のチームは、名前空間で決めます。全部のアラームを基盤チームに送ると、対応が遅れます。'''),
 code=dict(title='EKS と ECS で、|Container Insights| を有効にする', sec='AWS CLI ・ Amazon EKS ・ ECS', cap='EKS は OpenTelemetry 方式、ECS はコンテナの単位の収集を有効にするコマンド', lang='bash', src='''# EKS：アドオンを追加し、OpenTelemetry 方式で収集する
aws eks create-addon --cluster-name haiso \\
  --addon-name amazon-cloudwatch-observability \\
  --configuration-values \\
    '{"otelContainerInsights":{"enabled":true}}'

# ECS：タスクとコンテナの単位まで収集する
aws ecs update-cluster-settings --cluster shop \\
  --settings name=containerInsights,value=enhanced

# PromQL：1 時間に 3 回を超えて再起動した名前空間
#   sum by (k8s_namespace_name) (
#     increase(kube_pod_container_status_restarts_total[1h])
#   ) > 3''', marks=[(5, 'otelContainerInsights', 'OpenTelemetry 方式です。収集した値は、PromQL で検索できます。'), (9, 'enhanced', 'タスクとコンテナの単位の値も収集します。`enabled` より細かい設定です。'), (12, 'k8s_namespace_name', '名前空間ごとに集計し、担当のチームに通知します。')], d='''し アドオンには、メトリクスとログを送信する IAM の権限が必要です。EKS Pod Identity で、エージェントのロールを関連付けます。
し OpenTelemetry 方式は、アドオンのバージョン 6.2.0 以降で使えます。EC2 と Fargate の ECS は、クラスターの設定だけで収集が始まります。
ほ アカウントの設定（`put-account-setting-default`）で有効にすると、後から作る ECS のクラスターも対象になります。
注 Container Insights は、収集する量に応じて料金がかかります。検証用のクラスターでは、`enabled` か無効を選びます。'''),
 table=dict(title='コンテナの異常を、|表示される状態|から切り分ける', cols=['表示される状態', '考えられる原因', '対応'], rows=[('OOMKilled で再起動', 'メモリの上限の不足・メモリリーク', '上限の引き上げ・アプリの修正'), ('CrashLoopBackOff', '起動の設定や接続の失敗', '直前のコンテナのログを確認'), ('Pending のまま', 'ノードの空きの不足', 'ノードの追加・要求値の見直し'), ('CPU のスロットリング', 'CPU の上限の不足', 'CPU の上限の引き上げ'), ('ECS タスクの入れ替わり', 'ヘルスチェックの失敗', '猶予期間の延長・起動の短縮')], hi=0, d='''し Kubernetes の要求値（requests）は、Pod を配置するノードを選ぶときに使います。上限（limits）は、実行中の使用量を制限します。
し 要求値が実際の使用量より大きすぎると、ノードに空きがあっても配置できず、Pending になります。
ほ 終了コードも手がかりです。137 はメモリ不足などでの強制終了、1 はアプリのエラーでの終了を示します。
試 「Fargate の ECS タスクが、メモリ不足で停止する」→ 停止の理由は、タスクの `stoppedReason` で確認します。'''),
 quiz=[('複数の EKS クラスターで、Pod ごとの CPU・メモリ・再起動の回数を収集し、CloudWatch のアラームを設定したい。収集用のソフトウェアの管理は、最小限にする。どうするか。', [('CloudWatch Observability アドオンを導入し、Container Insights を有効にする', 'アドオンのバージョンは AWS が管理します。Pod のメトリクスとログが、CloudWatch に集まります。'), ('ノードの EC2 で詳細モニタリングを有効にし、1 分間隔で収集する', 'ノードの CPU などの値です。Pod ごとの値も、メモリの使用量も収集できません。'), ('各クラスターに Prometheus と Grafana を構築し、Pod のメトリクスを収集する', '収集はできますが、サーバーの更新と保存先の管理が必要です。'), ('EKS のコントロールプレーンのログを、CloudWatch Logs に送る', 'API サーバーの監査などのログです。Pod のリソースの使用量は記録されません。')], 'Pod とコンテナの監視は、Container Insights を使います。'), ('ECS サービスのタスクが、起動から約 40 秒で停止し、入れ替わり続ける。アプリの起動には 60 秒かかり、ALB のヘルスチェックに失敗している。CPU とメモリには余裕がある。どうするか。', [('ECS サービスのヘルスチェックの猶予期間を、60 秒より長く設定する', '起動が終わる前の失敗を無視します。既定値は 0 秒なので、起動中のタスクも停止されます。'), ('ターゲットグループの登録解除の遅延を、60 秒より長く設定する', '停止するタスクで、処理中のリクエストを待つ設定です。起動中の判定は変わりません。'), ('タスク定義の `stopTimeout` を、60 秒より長く設定する', 'コンテナの終了の処理を待つ時間です。起動の時間には影響しません。'), ('サービスの最小ヘルス率を 100% に設定する', 'デプロイ中に維持するタスクの割合です。ヘルスチェックの失敗は防げません。')], '起動に時間がかかるタスクには、ヘルスチェックの猶予期間を設定します。')]),

dict(skill='5.3.3',
 t='|CloudWatch Logs| で、40 アカウントのログを集約する',
 wrong='各アカウントで個別にログを検索する',
 right='監視アカウントに集約して検索する',
 need='40 アカウントのログを 1 か所で検索し、7 年間、低コストで保存したい',
 cmp='''
 a=logs:CloudWatch Logs／通販のログ（30 日） | m+=logs:CloudWatch Logs／集約したログ | e=users:セキュリティの担当者
 b=logs:CloudWatch Logs／会員のログ（30 日） | s+=s3:Amazon S3／7 年の保存 | .
 [cloud] a b m s [acct 各アカウント（40）] a b
 - e>a bad 40 回サインイン; e>b bad
 + a>m; b>m; e>m 1 回で検索; m>s Firehose''',
 prob='不審なアクセスの調査で 40 アカウントに順にサインインするうちに 2 日かかり、30 日の保持期間を過ぎたログは消えていた',
 key='「多数のアカウントのログを 1 か所で検索」「長期間、低コストで保存」→ ログの一元化ルールと、S3 へのアーカイブ',
 kw=('全アカウントのログを、リアルタイムで他社の分析ツールに送信したい', 'サブスクリプションフィルターと Firehose', '一元化ルールは、CloudWatch Logs の間のコピー'),
 d='''場 コンテナの再起動の原因も記録されるようになりました。次は、会員情報への不審なアクセスの調査です。
場 API の操作の記録は、組織の証跡で集約済みです。ところが、アプリのログは 40 アカウントに分かれ、30 日で消えていました。
し 一元化ルールは、管理アカウントか委任管理者が作成します。コピーするのは、ルールを作った後に届いたログだけです。
し コピーしたログには、元のアカウントとリージョンを示す `@aws.account` と `@aws.region` が付きます。
ほ クロスアカウントオブザーバビリティは、ログをコピーせずに、元のアカウントのデータを監視アカウントから参照します。元のログが消えると、参照できません。
試 「元のアカウントの管理者にも、ログを削除させない」→ 別のアカウントの S3 に保存し、S3 Object Lock を設定します。''',
 fig=dict(title='ログを|監視アカウントで検索し、S3 で長期保存|する', g='''
 . | a1=logs:CloudWatch Logs／通販のログ（30 日） | a2=logs:CloudWatch Logs／会員のログ（30 日） | a3=logs:CloudWatch Logs／配送のログ（30 日）
 e=users:セキュリティの担当者 | c=logs:CloudWatch Logs／集約したログ（90 日） | f=firehose:Amazon Data Firehose／圧縮 | .
 . | h=athena:Amazon Athena／古いログの検索 | s=s3:Amazon S3／Object Lock で 7 年 | g=glacier:S3 Glacier ストレージクラス／Deep Archive
 [acct 各アカウント（40）] a1 a2 a3 [acct 監視アカウント] c f [acct ログアーカイブアカウント] h s g
 a1>c 1; a2>c; a3>c; e>c 2; c>f 3; f>s; e>h 4; h>s; s>g 5''', steps=['一元化ルールが、40 アカウントの新しいログを、監視アカウントのロググループに自動でコピーします。', 'セキュリティの担当者は、Logs Insights で、40 アカウントのログを 1 回で検索します。', 'サブスクリプションフィルターが Firehose にログを送り、圧縮して S3 に保存します。', '90 日より前のログは、S3 に保存したまま、Athena の SQL で検索します。', '1 年後に、S3 ライフサイクルで Deep Archive に移します。Object Lock により、7 年間は削除できません。'], d='''し サブスクリプションフィルターは、1 つのロググループに 5 つまで設定できます。`emitSystemFields` を指定すると、元のアカウントの ID も送ります。
し ロググループの保持期間は、設定しなければ無期限です。集約先のロググループにも、90 日の保持期間を設定します。
ほ VPC フローログは量が多いので、CloudWatch Logs を通さず、S3 に直接配信します。検索には Athena を使います。
試 「東京リージョンの障害のときも、集約したログを検索する」→ 一元化ルールに、バックアップのリージョンを設定します。
注 Deep Archive のログは、復元するまで Athena で検索できません。復元には 12〜48 時間かかります。'''),
 code=dict(title='組織のログの|一元化ルール|を作成する', sec='AWS CLI ・ CloudWatch Logs', cap='組織の全アカウントのログを、監視アカウントにコピーするルール', lang='bash', src='''cat > rule.json <<'JSON'
{ "Source": {
    "Regions": [ "ap-northeast-1", "ap-northeast-3" ],
    "Scope": "OrganizationId = 'o-abc123example'",
    "SourceLogsConfiguration": {
      "LogGroupSelectionCriteria": "LogGroupName LIKE '/minato/%'",
      "EncryptedLogGroupStrategy": "ALLOW",
      "CentralizeWithDataProtection": "ENABLED" } },
  "Destination": {
    "Region": "ap-northeast-1",
    "Account": "444455556666",
    "DestinationLogsConfiguration": {
      "LogsEncryptionConfiguration": {
        "EncryptionStrategy": "CUSTOMER_MANAGED",
        "KmsKeyArn": "arn:aws:kms:…:key/…" } } } }
JSON
aws observabilityadmin \\
  create-centralization-rule-for-organization \\
  --rule-name minato-logs --rule file://rule.json''', marks=[(4, 'OrganizationId', '組織の全体が対象です。後から作るアカウントのログもコピーします。'), (6, '/minato/%', 'コピーするロググループを、名前で選びます。'), (8, 'ENABLED', 'データ保護ポリシーで、個人情報をマスクした値をコピーします。')], d='''し `CentralizeWithDataProtection` を指定しないと、マスクする前のログがコピーされます。有効にすると、集約先では元の値を表示できません。
し `Scope` には、OU の ID やアカウントの ID も指定できます。最初は検証 OU だけで試します。
ほ ルールの作成は、CloudWatch のコンソールでもできます。監視アカウントを委任管理者に登録すると、管理アカウントを使わずに変更できます。
注 1 つ目のコピーは、取り込みの料金がかかりません。集約先での保存は有料です。2 つ目からのコピーは、1 GB ごとに料金がかかります。'''),
 table=dict(title='ログの集約方法を、|使う目的|で選ぶ', cols=['目的', '方法'], rows=[('CloudWatch Logs の中で、まとめて検索する', '一元化ルール（ログをコピー）'), ('コピーせずに、元のアカウントのログを参照する', 'クロスアカウントオブザーバビリティ'), ('他社のツールに、リアルタイムで送信する', 'サブスクリプションフィルターと Firehose'), ('VPC フローログを、低コストで保存する', 'S3 への直接配信と Athena'), ('セキュリティのログを、共通の形式（OCSF）で保存する', 'Amazon Security Lake')], hi=0, d='''し クロスアカウントオブザーバビリティは、1 つの監視アカウントに 10 万のアカウントまで関連付けられます。対象は、同じリージョンの中だけです。
し みなと商店は、メトリクスとトレースを参照の方法で、アプリのログを一元化ルールで、監視アカウントに集めます。
ほ 送信先が Kinesis Data Streams なら独自の処理、Firehose なら S3 や他社のツールへの配信に向きます。
試 「1 時間に 1 回の集計でよく、コストを最小にする」→ リアルタイムの配信ではなく、S3 に保存したログを Athena で集計します。'''),
 quiz=[('100 アカウントのログを、他社の分析ツールの HTTP エンドポイントに、ほぼリアルタイムで送りたい。送信の前に圧縮と形式の変換を行い、失敗したログは S3 に残す。サーバーは管理しない。どうするか。', [('サブスクリプションフィルターから、中央のアカウントの Amazon Data Firehose に送信する', '変換・圧縮・HTTP エンドポイントへの配信・失敗したデータの S3 への保存を、サーバーなしで行えます。'), ('一元化ルールで、中央のアカウントのロググループにコピーする', 'CloudWatch Logs の間のコピーです。他社のツールへの配信は、別に必要です。'), ('`CreateExportTask` を定期的に実行し、ログを S3 にエクスポートする', 'まとめて書き出す方法なので、リアルタイムの要件を満たしません。'), ('クロスアカウントオブザーバビリティで、中央のアカウントから参照する', '参照する権限を共有する機能です。ログは、他社のツールに送信されません。')], 'ログを外部にリアルタイムで送るときは、サブスクリプションフィルターと Firehose を使います。'), ('一元化ルールを作成すると、CloudWatch Logs の保存のコストが 2 倍近くになった。集約先には、開発環境の DEBUG のログも入り、保持期間は設定していない。検索に使うのは、本番の 90 日分だけである。どうするか。', [('ルールの対象を本番のロググループに絞り、集約先の保持期間を 90 日に設定する', '不要なログのコピーを止め、90 日を過ぎたログを自動で削除します。'), ('集約先のロググループに、メトリクスフィルターを設定する', 'ログの件数を数える機能です。コピーと保存の量は減りません。'), ('集約先のロググループを、カスタマーマネージドキーで暗号化する', '保護の設定です。保存の量は変わらず、KMS の料金が加わります。'), ('一元化ルールに、バックアップのリージョンを追加する', '2 つ目のコピーになるので、コピーと保存のコストが増えます。')], '集約するログの範囲と、集約先の保持期間を決めてから、一元化ルールを作成します。')]),

dict(skill='5.3.4',
 t='|CloudWatch 複合アラーム|で、通知を 1 日 3 件に減らす',
 wrong='すべてのアラームを全員に通知する',
 right='お客様への影響があるときに通知する',
 need='1 日 700 件の通知を減らし、お客様に影響する障害だけを、担当者にすぐ通知したい',
 cmp='''
 a=cloudwatch:CloudWatch アラーム／注文の失敗 | k+=cloudwatch:CloudWatch 複合アラーム／影響の判定 | s=sns:Amazon SNS／緊急の通知 | w=users:オンコール担当者
 b=cloudwatch:CloudWatch アラーム／CPU など | . | t+=sns:Amazon SNS／翌朝の確認 | v+=users:各チーム
 [acct 監視アカウント] a b k s t
 - a>s; b>s bad; s>w bad 700 件
 + a>k; k>s; s>w 3 件; b>t; t>v''',
 prob='注文の停止を知らせるメールが、1 日 700 件の通知に埋もれ、担当者が気付くまでに 52 分かかった',
 key='「1 つの障害で多くのアラームが通知される」「メンテナンス中は通知しない」→ CloudWatch 複合アラーム',
 kw=('時間帯や曜日で変わる注文数の、急な減少を検出したい', 'CloudWatch 異常検出のアラーム', 'しきい値を固定できないメトリクスに使う'),
 d='''場 アプリのログは 1 か所で検索できるようになりました。一方、監視の対象が増えるたびに、アラームも 1,400 個まで増えました。
場 全員に 1 日 700 件のメールが届き、担当者は読まなくなりました。その中に、注文の停止の通知もありました。
し 複合アラームは、ほかのアラームの状態を AND・OR・NOT で組み合わせます。1 つの式で参照できるアラームは 100 個までです。
し 通知のアクションは、複合アラームだけに設定します。元のアラームは残し、原因を調べるときに状態を確認します。
ほ SNS のサブスクリプションフィルターポリシーは、メッセージの内容で配信先を選びます。複数のアラームの関係は判定できません。
試 「増減する数百台の EC2 を、1 つのアラームで監視する」→ CloudWatch Metrics Insights のクエリを使うアラームです。''',
 fig=dict(title='|複合アラーム|で、緊急の通知と翌朝の確認を分ける', g='''
 a=cloudwatch:CloudWatch アラーム／注文の失敗率 5% 超 | k=cloudwatch:CloudWatch 複合アラーム／お客様への影響 | s=sns:Amazon SNS／緊急 | w=users:オンコール担当者／SMS
 b=cloudwatch:CloudWatch アラーム／応答時間の p99 | m=cloudwatch:CloudWatch アラーム／メンテナンス中 | o=ssm:OpsCenter／記録とランブック | .
 c=cloudwatch:CloudWatch アラーム／CPU・ディスク | . | t=sns:Amazon SNS／翌朝の確認 | v=users:各チーム／メール
 [acct 監視アカウント] a b c k m s o t
 a>k 1; b>k; m>k 2 dash 抑制; k>s 3; s>w; k>o 4; c>t 5; t>v''', steps=['注文の失敗率と応答時間のアラームを、「お客様への影響」という複合アラームで参照します。', 'メンテナンス中のアラームが発生している間は、複合アラームのアクションを実行しません。', '影響があるときだけ、緊急の SNS トピックが、オンコール担当者に SMS で通知します。', '同時に、OpsCenter に OpsItem を作成します。担当者は、関連するランブックで対応します。', 'CPU とディスクのアラームは、別の SNS トピックから各チームに送り、翌朝に確認します。'], d='''し 監視アカウントのアラームは、クロスアカウントオブザーバビリティで共有した、ほかのアカウントのメトリクスを参照できます。
し メンテナンスの開始時に、カスタムメトリクスへ 1 を送信します。この値を監視するアラームが、通知を抑制します。
ほ Systems Manager Incident Manager は、担当者の呼び出しとエスカレーションの機能です。新規の受付は終了しています。
試 「決まった障害は、担当者を待たずに復旧する」→ EventBridge ルールがアラームの状態の変化を受け、Automation ランブックを実行します。
注 複合アラームと、式で参照するアラームは、同じアカウントの同じリージョンに作成します。'''),
 code=dict(title='|メンテナンス中の通知|を抑制する複合アラーム', sec='CloudFormation ・ CloudWatch', cap='2 つのアラームを組み合わせ、メンテナンス中は通知しない CloudFormation テンプレート', lang='yaml', src='''OrderErrors:
  Type: AWS::CloudWatch::Alarm
  Properties:
    AlarmName: order-errors
    Namespace: Minato/Shop
    MetricName: OrderFailureRate
    Statistic: Average
    Period: 60
    EvaluationPeriods: 5
    DatapointsToAlarm: 3
    Threshold: 5
    ComparisonOperator: GreaterThanThreshold
    TreatMissingData: breaching
CustomerImpact:
  Type: AWS::CloudWatch::CompositeAlarm
  Properties:
    AlarmName: customer-impact
    AlarmRule: ALARM("order-errors") OR ALARM("order-slow")
    ActionsSuppressor: maintenance-window
    ActionsSuppressorWaitPeriod: 60
    ActionsSuppressorExtensionPeriod: 120''', marks=[(10, 'DatapointsToAlarm', '5 分のうち 3 分で超えると、アラームになります。一瞬の値では通知しません。'), (13, 'breaching', 'メトリクスが届かないときも、しきい値の超過として扱います。'), (19, 'ActionsSuppressor', 'このアラームが発生している間は、通知しません。')], d='''し `ActionsSuppressorWaitPeriod` は、抑制用のアラームが発生するのを待つ最大の時間です。ここでは 60 秒です。
し `ActionsSuppressorExtensionPeriod` は、抑制用のアラームが解除された後に待つ最大の時間です。再起動の直後の通知を防ぎます。
ほ 欠落データの扱いは、missing（既定）・notBreaching・breaching・ignore の 4 つです。missing では「データ不足」の状態になります。
注 `AlarmActions` に SNS トピックを指定しないと、状態が変わるだけで通知されません。ここでは、行数の都合で省略しています。'''),
 table=dict(title='アラームの種類を、|メトリクスの変化|で選ぶ', cols=['メトリクスの変化', 'アラームの種類'], rows=[('上限の値が決まっている', '静的しきい値'), ('時間帯や曜日で変わる', '異常検出'), ('複数の条件で判断する', '複合アラーム'), ('対象のリソースの数が増減する', 'Metrics Insights のクエリのアラーム'), ('ログの語句の件数で判断する', 'メトリクスフィルター・ログのクエリのアラーム')], hi=2, d='''し 異常検出は、最大 2 週間のメトリクスから、1 時間・1 日・1 週間の周期を学習します。デプロイや障害の期間は、学習から除けます。
し 失敗の件数ではなく「失敗 ÷ 全体」の割合で判断するときは、メトリクスの数式を使います。夜間の少ないアクセスでも同じ基準で比べられます。
試 「サーバーの台数が変わるたびに、アラームを作り直している」→ タグなどで対象を選ぶ、Metrics Insights のアラームに変更します。
注 アラームには、担当のチームと最初に行う対応を書きます。対応が決まっていないアラームは、通知の対象から外します。'''),
 quiz=[('1 つの障害で、CPU・応答時間・エラー率・キューの長さのアラームが同時に発生し、40 通のメールが届く。お客様に影響するときに 1 通だけ通知し、毎週のメンテナンス中は通知を止めたい。どうするか。', [('複合アラームで参照し、メンテナンス用のアラームを、アクションの抑制に指定する', '元のアラームを残したまま、通知を 1 つにできます。メンテナンス中は、自動で通知しません。'), ('それぞれのアラームを、CloudWatch 異常検出のアラームに変更する', 'しきい値の決め方が変わるだけです。同じ障害で、別々の通知が届きます。'), ('SNS の FIFO トピックに変更し、重複したメッセージを除く', '内容が違う 40 件のメッセージは、重複として除かれません。'), ('SNS のサブスクリプションフィルターポリシーで、エラー率のアラームだけを配信する', '通知は減りますが、応答の遅延を通知できません。メンテナンス中の通知も止まりません。')], '通知の条件の組み合わせと抑制は、複合アラームに設定します。'), ('5 分ごとのバッチ処理が、処理の終わりに「失敗の件数」をカスタムメトリクスとして送信する。バッチが夜間に停止したが、「失敗の件数 > 0」のアラームは発生せず、状態は「データ不足」だった。どうするか。', [('欠落データを、しきい値の超過（breaching）として扱う設定に変更する', '停止するとメトリクスも届きません。値が届かないことを、異常として検出します。'), ('アラームのしきい値を、「失敗の件数 > 0」から「>= 0」に変更する', '正常な 0 件でも発生します。値が届かないときは、データ不足のままです。'), ('アラームの評価期間を、5 分から 15 分に延ばす', '判定に使う時間が長くなるだけです。値がなければ、データ不足のままです。'), ('カスタムメトリクスを、1 秒単位の高解像度で送信する', '停止したバッチは、どの解像度でも値を送信しません。')], '処理の停止を検出するアラームは、欠落データの扱いを breaching にします。')]),

dict(skill='5.3.5',
 t='|CloudWatch| で、AI の正解率とドリフトを監視する',
 wrong='AI の応答エラーだけを監視する',
 right='正解率・TTFT・ドリフトを監視する',
 need='生成 AI の回答の正解率と速さ、需要予測のモデルのドリフトを、継続して監視したい',
 cmp='''
 a=bedrock:Amazon Bedrock／問い合わせの AI | m-=cloudwatch:CloudWatch アラーム／エラー率だけ & n+=cloudwatch:CloudWatch アラーム／正解率と TTFT | s=sns:Amazon SNS／通知 | w=users:AI の担当者
 . | j+=lambda:AWS Lambda／毎晩の採点 | . | .
 [acct AI 共通アカウント] a m n j s
 - a>m; m>s x; s>w
 + a>n; j>a; j>n; n>s; s>w''',
 prob='検索に使う文書が古くなり、回答の正解率が 91% から 68% に下がったが、エラー率は 0% で、3 週間気付かなかった',
 key='「エラーはないのに、回答や予測の精度が下がる」→ 精度の測定結果を CloudWatch のカスタムメトリクスに送信し、アラームを設定する',
 kw=('AI エージェントのツールの選択の正確さを、本番で継続して採点したい', 'AgentCore Evaluations のオンライン評価', '本番のトレースを抽出し、評価器が採点する'),
 d='''場 通知は 1 日 3 件になり、注文の停止にはすぐに気付けます。そのころ、問い合わせの AI への苦情が増えていました。
場 配送料を改定した後、ナレッジベースの同期が失敗し、AI は古い配送料を回答していました。公開前の 300 問の評価には合格していました。
し Bedrock は、TimeToFirstToken・InvocationLatency・InvocationThrottles などを `AWS/Bedrock` に自動で送信します。回答の正確さは含まれません。
ほ 忠実性（Faithfulness）は、検索した文書に沿った回答かを測ります。文書が古くても高い点になるので、最新の正解との比較も必要です。
試 「入力の分布が変わった」→ データドリフト、「入力と正解の関係が変わった」→ コンセプトドリフトです。''',
 fig=dict(title='|毎晩の採点と分布の比較|で、AI の精度の低下を検出する', g='''
 . | b=bedrock:Amazon Bedrock／問い合わせの AI | j=lambda:AWS Lambda／300 問を採点 | t=eventbridge:EventBridge Scheduler／毎晩 | .
 . | . | m=cloudwatch:Amazon CloudWatch／メトリクス | w=cloudwatch:CloudWatch アラーム／基準との比較 | .
 e=sagemaker:SageMaker エンドポイント／需要予測 | d=s3:Amazon S3／入力と予測の記録 | v=sagemaker:SageMaker Pipelines／分布の比較 | s=sns:Amazon SNS／通知 | p=users:AI の担当者
 [acct AI 共通アカウント] b j t m w e d v s
 t>j 1; j>b; j>m 2; b>m 3; e>d; d>v 4; v>m; m>w 5; w>s; s>p''', steps=['EventBridge Scheduler が毎晩 Lambda 関数を実行し、関数が正解付きの 300 問を本番の AI に質問します。', 'Lambda 関数は、評価用のモデルに回答と正解を比較させ、正解率を CloudWatch に送信します。', 'Bedrock は、最初のトークンまでの時間（TTFT）とスロットリングの回数を、自動で送信します。', 'SageMaker Pipelines が、S3 に保存した需要予測の入力を、学習データの分布と毎日比較します。', '正解率・TTFT・ドリフトが基準を外れると、アラームが SNS を通じて担当者に通知します。'], d='''し エンドポイントの Data Capture が、入力と予測を S3 に保存します。分布の差は、オープンソースの Evidently で計算します。
し 予測と実績の誤差も、売上の実績が届いた後に計算します。入力の分布だけでは、精度が下がったかを判断できません。
ほ SageMaker Model Monitor は、ドリフトを検出するマネージドの機能ですが、新規の受付は終了しました。すでに使っているアカウントは、継続して使えます。
試 「AI エージェントの性能」→ タスクの成功率、ツールの呼び出しのエラー、レイテンシーを、トレースと一緒に監視します。
注 300 問の正解は、料金や規則を改定するたびに更新します。更新しないと、正しい回答を不正解と判定します。'''),
 code=dict(title='|TTFT と正解率|に、アラームを設定する', sec='CloudFormation ・ CloudWatch', cap='応答の開始の遅れと、正解率の低下を検出する CloudFormation テンプレート', lang='yaml', src='''SlowFirstToken:
  Type: AWS::CloudWatch::Alarm
  Properties:
    Namespace: AWS/Bedrock
    MetricName: TimeToFirstToken
    Dimensions: [ { Name: ModelId, Value: !Ref ModelId } ]
    ExtendedStatistic: p90
    Period: 300
    EvaluationPeriods: 3
    Threshold: 2000
    ComparisonOperator: GreaterThanThreshold
LowQuality:
  Type: AWS::CloudWatch::Alarm
  Properties:
    Namespace: Minato/Ai
    MetricName: CorrectnessScore
    Statistic: Average
    Period: 86400
    EvaluationPeriods: 2
    Threshold: 0.85
    ComparisonOperator: LessThanThreshold''', marks=[(5, 'TimeToFirstToken', '最初のトークンまでの時間です。ストリーミングの API だけで記録されます。'), (7, 'p90', '10 件に 1 件が 2 秒を超えると検出します。平均では、一部の遅延が隠れます。'), (16, 'CorrectnessScore', '採点の Lambda 関数が送信する、カスタムメトリクスです。')], d='''し `ModelId` のディメンションで、モデルごとに分けます。別のモデルに変更したときは、アラームの値も変更します。
し 正解率は、1 日 1 回の値が 2 日続けて 0.85 を下回ると検出します。0.85 は、公開前の評価の合格の基準と同じ値です。
ほ 入力の長さが時間帯で変わるアプリでは、TTFT に固定のしきい値ではなく、異常検出を使います。
注 採点の Lambda 関数が失敗すると、正解率が届きません。`TreatMissingData` を breaching にして、採点の停止も検出します。'''),
 table=dict(title='AI の異常を、|表示される現象|から切り分ける', cols=['現象', '確認するメトリクス', '対応'], rows=[('回答の表示が始まるまで遅い', 'TimeToFirstToken', 'プロンプトキャッシュの利用'), ('リクエストが拒否される', 'InvocationThrottles', 'クロスリージョン推論の利用'), ('回答の内容が誤っている', '正解率（カスタムメトリクス）', '文書の同期・プロンプトの修正'), ('エージェントが誤ったツールを選ぶ', 'ツールの選択の正確さ', 'ツールの説明の修正'), ('予測が実績とずれる', '入力の分布・予測の誤差', '新しいデータで再トレーニング')], hi=2, d='''し ツールの選択の正確さは、AgentCore Evaluations の `Builtin.ToolSelectionAccuracy` で採点します。結果は CloudWatch に届きます。
し トークンのクォータに近づいたことは、`EstimatedTPMQuotaUsage` で確認できます。拒否が始まる前に、アラームで検出します。
ほ InvocationLatency は、最後のトークンまでの時間です。長い回答ほど大きくなるので、体感の速さは TTFT で測ります。
試 「正解率は変わらないが、コストだけが増えた」→ 入力と出力のトークン数（InputTokenCount・OutputTokenCount）を確認します。'''),
 quiz=[('SageMaker AI のエンドポイントで動く需要予測が、公開から 4 か月で実績と合わなくなった。エラーもレイテンシーの増加もない。入力の傾向の変化を、自動で検出したい。どうするか。', [('Data Capture で保存した入力を、学習データの分布と定期的に比較し、差をアラームで検出する', '入力の傾向の変化（ドリフト）を数値にし、再トレーニングの時期を判断できます。'), ('エンドポイントの `Invocation5XXErrors` と `ModelLatency` に、アラームを設定する', 'エラーと遅延の監視です。どちらも正常なので、精度の低下を検出できません。'), ('エンドポイントの `Invocations` に、CloudWatch 異常検出のアラームを設定する', 'リクエストの数の変化を検出します。入力の値の分布は分かりません。'), ('シャドーテストで、本番と新しいモデルのレイテンシーを比較する', '新しいモデルを公開する前の確認です。本番の入力の変化は検出できません。')], 'ドリフトは、学習データと本番の入力の分布を比較して検出します。'), ('Amazon Bedrock を使うチャットで、回答の表示が始まるまで 6 秒かかる。TimeToFirstToken が高く、スロットリングはない。毎回、同じ 2 万トークンの社内規則をプロンプトの先頭に入れている。最初に行うことはどれか。', [('社内規則の部分に、プロンプトキャッシュを設定する', '同じ入力の処理を省けるので、最初のトークンまでの時間が短くなります。'), ('推論パラメータの、最大の出力トークン数を小さくする', '回答の長さの上限です。最初のトークンが届くまでの時間は変わりません。'), ('クロスリージョン推論プロファイルに変更する', 'スロットリングを減らす方法です。拒否は起きていないので、原因ではありません。'), ('アプリの Lambda 関数に、プロビジョニングされた同時実行を設定する', '関数の起動を速くします。TimeToFirstToken は Bedrock の処理時間なので、変わりません。')], '長い入力の繰り返しで TTFT が高いときは、プロンプトキャッシュを使います。')]),

dict(skill='5.3.6',
 t='|CloudWatch RUM と Synthetics| で、お客様の画面を監視する',
 wrong='サーバーのメトリクスだけで判断する',
 right='実際の画面とカナリアで監視する',
 need='端末ごとの表示の速さとエラーを把握し、夜間の障害も、お客様より先に検出したい',
 cmp='''
 u=users:お客様／古いスマートフォン | a=ecs:Amazon ECS／通販サイト | m-=cloudwatch:Amazon CloudWatch／応答 0.2 秒で正常 & y+=synthetics:CloudWatch Synthetics／1 分ごとの操作
 . | r+=rum:CloudWatch RUM／画面のエラー | .
 [acct 通販アカウント] a r m y
 - u>a bad 購入できない; a>m
 + u>a; u>r dash; y>a''',
 prob='広告のスクリプトを更新した後、古いスマートフォンで購入のボタンが動かず、6 時間で 3,400 件の注文を失った',
 key='「実際の利用者の端末ごとの速さ」→ CloudWatch RUM、「利用者がいない時間も操作を確認」→ CloudWatch Synthetics',
 kw=('特定の地域や通信会社だけで、サイトの応答が遅くなる原因を調べたい', 'CloudWatch Internet Monitor', '都市と通信会社の単位で、回線の問題を検出'),
 d='''場 AI の正解率も監視できるようになりました。それでも、お客様からの電話で初めて分かる障害が残っています。
場 先週は、サーバーのエラー率も応答時間も正常でした。ところが、古いスマートフォンでは、購入のボタンを押しても反応しませんでした。
し RUM は、ページに埋め込んだ JavaScript から、表示の時間とエラーを収集します。対象は、既定ではセッションの 10% です。
し Synthetics のカナリアは、Node.js か Python などのスクリプトを、1 分〜1 時間の間隔か cron で実行します。
ほ AWS Device Farm は、公開する前に実機でテストするサービスです。公開した後の実際の利用は、RUM で測ります。
試 「iOS や Android のアプリの、起動の速さとクラッシュを調べる」→ RUM はモバイルアプリにも対応しています。''',
 fig=dict(title='|RUM とカナリア|の両方で、購入の手順を監視する', g='''
 u=users:お客様／ブラウザ | c=cloudfront:Amazon CloudFront／画面の配信 | a=ecs:Amazon ECS／注文サービス | x=xray:AWS X-Ray／トレース
 . | r=rum:CloudWatch RUM／端末ごとの速さ | y=synthetics:CloudWatch Synthetics／東京と大阪から 1 分ごと | g=s3:Amazon S3／スクリーンショット
 w=users:オンコール担当者 | s=sns:Amazon SNS／緊急 | k=cloudwatch:CloudWatch アラーム／2 か所で失敗 | .
 [acct 通販アカウント] c a x r y g s k
 u>c 1; c>a; u>r 2 dash; a>x 3; y>c 4; y>g; y>k 5; k>s; s>w''', steps=['お客様のブラウザが、RUM の JavaScript を埋め込んだ画面を読み込みます。', 'RUM が、表示の時間と JavaScript のエラーを、端末・ブラウザ・地域ごとに集計します。', '画面から送ったリクエストのトレース ID で、サーバーの処理時間を X-Ray で確認します。', 'カナリアが東京と大阪から 1 分ごとに、商品を選んで注文の確認画面まで進みます。', '2 か所とも失敗したときだけ、アラームが SNS を通じてオンコール担当者に通知します。'], d='''し マルチロケーションのカナリアは、1 つのリージョンで作成すると、ほかのリージョンに複製されます。結果は、作成したリージョンに集まります。
し RUM の設定で X-Ray を有効にすると、画面のリクエストにトレースのヘッダーが付きます。画面からサーバーまでを、1 本のトレースで確認できます。
ほ Route 53 ヘルスチェックは、1 つの URL の応答を確認します。複数の画面にまたがる購入の操作は、カナリアで確認します。
試 「インターネットに公開していない社内の画面を監視する」→ VPC の中で実行するカナリアです。
注 カナリアは、テスト用の商品を使い、注文の確定の前で止めます。本番の在庫と売上に影響を与えません。'''),
 code=dict(title='購入の操作を再現する、|カナリア|のスクリプト', sec='Node.js ・ CloudWatch Synthetics', cap='商品をカートに入れ、注文の確認画面が表示されるかを確認するスクリプト（Playwright）', lang='javascript', src='''import { synthetics } from "@aws/synthetics-playwright";

export const handler = async () => {
  const browser = await synthetics.launch();
  const page = await synthetics.newPage(browser);
  try {
    await synthetics.executeStep("商品を開く", async () => {
      await page.goto("https://shop.example.com/items/test-001");
      await page.getByRole("button", { name: "カートに入れる" })
        .click();
    });
    await synthetics.executeStep("注文の確認へ進む", async () => {
      await page.getByRole("link", { name: "購入" }).click();
      await page.getByText("ご注文内容の確認")
        .waitFor({ timeout: 5000 });
    });
  } finally {
    await synthetics.close();
  }
};''', marks=[(8, 'test-001', 'テスト用の商品です。本番の在庫と売上に影響を与えません。'), (12, 'executeStep', '手順ごとに、所要時間とスクリーンショットを記録します。'), (15, '5000', '5 秒以内に確認画面が表示されなければ、失敗と判定します。')], d='''し カナリアの成功の割合は、`SuccessPercent` のメトリクスとして記録されます。アラームは、この値に設定します。
し 実行の結果は、既定で 31 日間保持されます。スクリーンショットは、カナリアの作成時に指定した S3 のバケットに保存されます。
ほ API だけを確認するなら、画面を操作しない API 用のカナリアを使います。ブラウザを起動しないので、短い時間で終わります。
注 ログインのパスワードは、スクリプトに書きません。Secrets Manager に保存し、カナリアのロールで読み取ります。'''),
 table=dict(title='ユーザー体験の監視方法を、|調べたいこと|で選ぶ', cols=['調べたいこと', '使う機能', '制限'], rows=[('実際の利用者の速さとエラー', 'CloudWatch RUM', '利用者がいないと記録がない'), ('夜間を含む、操作の成否', 'CloudWatch Synthetics', '決めた操作だけを確認'), ('インターネットの障害の影響', 'Internet Monitor', '都市と通信会社の単位'), ('社内の拠点から AWS への接続', 'Network Synthetic Monitor', '遅延とパケットの損失だけ'), ('サーバーの処理の遅延', 'X-Ray・Application Signals', '画面の表示時間は含まない')], hi=0, d='''し RUM と Synthetics は、組み合わせて使います。リアルユーザーモニタリングで端末ごとの問題を見つけ、合成トランザクションで夜間の停止を検出します。
し Network Synthetic Monitor は、AWS のサブネットから、倉庫などの社内の IP アドレスへ、定期的にパケットを送って測定します。
ほ ALB のアクセスログには、サーバーの応答時間が残ります。ブラウザでの描画の時間と、JavaScript のエラーは記録されません。
試 「画面の表示は遅いが、サーバーの応答は速い」→ RUM で、読み込みに時間がかかる外部のスクリプトを探します。'''),
 quiz=[('サーバーの応答は速いが、一部のお客様から「ページが遅い」と連絡がある。どの端末・ブラウザ・地域で遅いか、JavaScript のエラーがあるかを、実際の利用から調べたい。どうするか。', [('CloudWatch RUM のスクリプトを、ページに埋め込む', '実際のブラウザから、表示の時間とエラーを収集し、端末や地域ごとに比較できます。'), ('CloudWatch Synthetics のカナリアで、1 分ごとにページを開く', '決めた環境からの確認です。お客様の端末ごとの違いは分かりません。'), ('ALB のアクセスログを S3 に保存し、Athena で応答時間を集計する', 'サーバーの応答時間です。ブラウザでの表示の時間と、JavaScript のエラーは残りません。'), ('X-Ray のトレースで、応答の遅いサービスを特定する', 'サーバーの処理の時間です。サーバーの応答が速いので、原因は見つかりません。')], '実際の利用者の画面は、CloudWatch RUM で測定します。'), ('1 つのリージョンで動くカナリアが、週に数回、夜間に 1 回だけタイムアウトし、オンコール担当者に通知される。スクリーンショットもサーバーのメトリクスも正常である。本当の障害の検出は遅らせずに、不要な通知を減らしたい。どうするか。', [('複数のリージョンでカナリアを実行し、2 か所以上で失敗したときにアラームを発生させる', '1 か所の一時的な回線の問題と、サイトの障害を区別できます。確認の間隔は変わりません。'), ('カナリアの実行の間隔を、1 分から 30 分に延ばす', '通知は減りますが、本当の障害の検出が最大で 30 分遅れます。'), ('カナリアのスクリーンショットの保存を無効にする', '記録がなくなるだけです。タイムアウトの判定と通知は変わりません。'), ('CloudWatch RUM のサンプリングの割合を、10% から 100% に上げる', '実際の利用者の記録が増えます。カナリアの失敗の通知は減りません。')], 'カナリアは複数の場所で実行し、同時に失敗したときに通知します。')]),

dict(skill='5.3.7',
 t='|Application Signals| の SLO で、公開の可否を判断する',
 wrong='100% の成功を目標にする',
 right='SLO とエラーバジェットで判断する',
 need='新機能の公開を続けるか、安定性の改善を優先するかを、同じ数値で判断したい',
 cmp='''
 a=ecs:Amazon ECS／注文サービス | m-=cloudwatch:Amazon CloudWatch／CPU のアラーム & o+=cloudwatch:CloudWatch Application Signals／成功率 99.9% の SLO | p=codepipeline:AWS CodePipeline／新機能の公開 | .
 k+=cloudwatch:CloudWatch アラーム／予算の残り 10% | . | v+=lambda:AWS Lambda／公開を止める | w-=users:開発と運用
 [cloud] a m o p k v
 - a>m; m>w bad 6 週間の議論; w>p
 + a>o; o>k; k>v; v>p''',
 prob='「絶対に止めない」が目標だったので、公開を続けるか止めるかを判断できず、開発と運用の会議が 6 週間続いた',
 key='「測定できるサービスの目標」「目標を達成できなくなる前に通知」→ Application Signals の SLO と、バーンレートのアラーム',
 kw=('公開の頻度を決めるために、許容できる失敗の量を数値で示したい', 'SLO から計算するエラーバジェット', '99.9% の目標なら、0.1% の失敗を許容する'),
 d='''場 画面の速さと購入の成否が、数値で分かるようになりました。最後の課題は、その数値で、公開を続けるかどうかを判断することです。
場 経営会議の目標は「絶対に止めない」でした。運用は小さな失敗でも公開を止めようとし、開発は公開を続けたいと主張しました。
し 注文は 1 日 6 万件なので、28 日で 168 万件です。目標が 99.9% なら、エラーバジェットは 1,680 件です。
し Application Signals の SLO は、可用性かレイテンシーを SLI にします。リクエストの数と、期間の 2 つの計算方法があります。
ほ SLA は、守れないと返金などが生じる、お客様との契約です。SLO は社内の目標なので、SLA より厳しい値にします。
試 「予定したメンテナンスを、目標の計算から除く」→ SLO に、除外する時間枠を設定します。''',
 fig=dict(title='|エラーバジェットの消費|で、通知と公開の停止を決める', g='''
 . | . | f=cloudwatch:CloudWatch 複合アラーム／急な消費 | s=sns:Amazon SNS／緊急 | w=users:オンコール担当者
 a=ecs:Amazon ECS／注文サービス | o=cloudwatch:CloudWatch Application Signals／注文の SLO | l=cloudwatch:CloudWatch アラーム／緩やかな消費 | k=ssm:OpsCenter／翌営業日に対応 | .
 p=codepipeline:AWS CodePipeline／本番ステージ | v=lambda:AWS Lambda／移行を無効にする | r=cloudwatch:CloudWatch アラーム／残り 10% | . | .
 [acct 通販アカウント] a [acct 監視アカウント] f s o l k v r [acct 共通ツールアカウント] p
 a>o 1; o>f 2; f>s; s>w; o>l 3; l>k; o>r 4; r>v; v>p 5''', steps=['Application Signals が、注文の API の成功率を集計し、28 日間で 99.9% の SLO と比較します。', '1 時間と 5 分のバーンレートが両方とも 13.4 を超えると、複合アラームが SNS を通じて担当者に通知します。', '緩やかに消費しているときは、アラームが OpsItem を作成し、担当者が翌営業日に対応します。', 'エラーバジェットの残りが 10% を下回ると、アラームが Lambda 関数を呼び出します。', 'Lambda 関数が共通ツールアカウントのロールを引き受け、CodePipeline の本番ステージへの移行を無効にします。'], d='''し 28 日は 672 時間です。1 時間で予算の 2% を消費する速さは、2% × 672 = 13.4 倍です。
し 5 分の時間枠も条件に加えると、障害が直った後、アラームがすぐに解除されます。
し 公開の停止には、CodePipeline の `DisableStageTransition` を使います。エラーバジェットが回復したら、移行を有効に戻します。
ほ SLO は、決済会社の API のような依存先にも設定できます。自社のサービスの失敗と、依存先の失敗を分けて判断できます。
注 残りが 10% を下回っても、障害の修正の公開は続けます。止めるのは新機能の公開だけです。'''),
 code=dict(title='注文の API に、|99.9% の SLO| を定義する', sec='CloudFormation ・ Application Signals', cap='リクエストの成功率の SLO と、2 つの時間枠のバーンレートを定義したテンプレート', lang='yaml', src='''OrderSlo:
  Type: AWS::ApplicationSignals::ServiceLevelObjective
  Properties:
    Name: order-success
    RequestBasedSli:
      RequestBasedSliMetric:
        KeyAttributes: { Type: Service, Name: order,
          Environment: "ecs:shop", AwsAccountId: "111122223333" }
        OperationName: "POST /orders"
        MetricType: AVAILABILITY
    Goal:
      AttainmentGoal: 99.9
      WarningThreshold: 10
      Interval:
        RollingInterval: { DurationUnit: DAY, Duration: 28 }
    BurnRateConfigurations:
      - { LookBackWindowMinutes: 60 }
      - { LookBackWindowMinutes: 5 }''', marks=[(5, 'RequestBasedSli', 'リクエストの数で計算します。夜間の少ない失敗が、大きく評価されません。'), (13, 'WarningThreshold', 'エラーバジェットの残りが 10% になると、警告の状態になります。'), (17, 'LookBackWindowMinutes', '直近の 1 時間で、バーンレートを計算します。5 分の時間枠も使います。')], d='''し `Interval` を省略すると、直近 7 日間の SLO になります。`WarningThreshold` の既定値は 50% です。
し `MetricType` を `LATENCY` にすると、応答時間の SLO になります。「1 秒以内に応答したリクエストの割合」のように定義します。
ほ 期間で計算する SLO（`Sli`）は、基準を満たした時間の割合を測ります。リクエストの少ない社内システムに向きます。
注 バーンレートは、メトリクスとして記録されるだけです。通知には、このメトリクスを使うアラームを別に作成します。'''),
 table=dict(title='|バーンレート|で、通知の方法と対応を決める', cols=['エラーバジェットの消費', 'バーンレート', '対応'], rows=[('1 時間で 2% を消費', '13.4', 'オンコール担当者にすぐ通知'), ('6 時間で 5% を消費', '5.6', '営業時間に通知'), ('3 日で 10% を消費', '0.93', 'OpsItem を作成し、原因を調査'), ('残りが 10% 未満', '—', '新機能の公開を停止'), ('期間の終わりに多く残る', '1 未満', '公開の頻度を増やす')], hi=0, d='''し バーンレートは「実際の失敗率 ÷ 許容する失敗率」です。目標が 99.9% で失敗率が 1.34% なら、13.4 になります。
し バーンレートが 1 なら、期間の終わりにエラーバジェットをちょうど使い切ります。
試 「短い時間枠だけのアラームが、一瞬の失敗で何度も発生する」→ 長い時間枠のアラームと AND で組み合わせます。
注 エラーバジェットがいつも多く残るなら、目標が緩いか、公開に慎重すぎる可能性があります。3 か月ごとに目標を見直します。'''),
 quiz=[('注文のサービスで、「28 日間で 99.9% のリクエストが成功する」という目標を決めた。目標を達成できなくなる前に、早く通知したい。計算の仕組みは、自社で開発しない。どうするか。', [('Application Signals の SLO を作成し、長短 2 つの時間枠のバーンレートにアラームを設定する', 'エラーバジェットの消費の速さを自動で計算し、使い切る前に通知できます。'), ('Application Signals の SLO を作成し、達成率が 99.9% を下回ったときに通知する', '通知が届くのは、目標を達成できなくなった後です。'), ('5xx エラーが 1 件以上になったときに、アラームを発生させる', '目標の範囲内の失敗でも通知され、担当者の負担が増えます。'), ('ECS サービスの CPU 使用率に、CloudWatch 異常検出のアラームを設定する', 'CPU の変化は、リクエストの成功率と一致しません。目標の達成の見込みも分かりません。')], '目標を達成できなくなる前の通知には、バーンレートのアラームを使います。'), ('応答時間の SLO を「平均 300 ミリ秒以下」に設定した。達成しているのに、「遅い」という苦情が多い。調べると、リクエストの 3% が 8 秒以上かかっている。どうするか。', [('「99% のリクエストが 1 秒以内に応答する」のように、割合で目標を決める', '一部の遅いリクエストが、達成率に反映されます。'), ('平均の目標を、300 ミリ秒から 250 ミリ秒に下げる', '平均では、3% の遅いリクエストがほかの速いリクエストに隠れたままです。'), ('SLO の期間を、28 日から 7 日に短くする', '評価の期間が変わるだけです。平均を使う限り、遅い 3% は分かりません。'), ('SLI を、応答時間から可用性（エラーのない割合）に変更する', '8 秒かかっても、成功した応答は「正常」と数えられます。遅延は分かりません。')], '応答時間の SLO は、平均ではなく、基準を満たしたリクエストの割合で決めます。')])]
SERVICES = [('otel', 'AWS Distro for OpenTelemetry', '標準の方法でアプリを計装し、トレースを送る'),
 ('xray', 'AWS X-Ray', '複数のサービスを通る処理の順番と時間を記録する'),
 ('cloudwatch', 'CloudWatch Container Insights', 'Pod・タスク・コンテナの単位で監視する'),
 ('logs', 'Amazon CloudWatch Logs', '40 アカウントのログを、一元化ルールで集約する'),
 ('cloudwatch', 'CloudWatch 複合アラーム', 'アラームを組み合わせ、影響があるときに通知する'),
 ('rum', 'CloudWatch RUM', '実際の利用者の画面の速さとエラーを収集する'),
 ('synthetics', 'CloudWatch Synthetics', '購入の操作を定期的に実行し、障害を検出する'),
 ('cloudwatch', 'CloudWatch Application Signals', 'SLO とエラーバジェットを自動で計算する')]
SOURCES = ['https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html|X-Ray SDK から OpenTelemetry への移行',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/container-insights-eks-otel.html|OpenTelemetry 方式の Container Insights',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs_Centralization.html|CloudWatch Logs の一元化ルール',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Composite_Alarm.html|CloudWatch 複合アラーム',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring-runtime-metrics.html|Amazon Bedrock のメトリクス',
 'https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-availability-change.html|SageMaker Model Monitor の提供状況の変更',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM.html|CloudWatch RUM',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html|CloudWatch Synthetics',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html|Application Signals の SLO']
