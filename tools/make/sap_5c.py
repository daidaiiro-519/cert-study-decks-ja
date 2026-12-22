# -*- coding: utf-8 -*-
"""SAP-C03 分野5 その3（タスク 5.3：オブザーバビリティ）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='sap-5c', task='5.3', title='オブザーバビリティ', part_title='分野5 その3', task_ja='監視・ログ・オブザーバビリティの方法を設計する',
 hero=('遅い場所が、', 'すぐに分かる'), hero_sub='Amazon CloudWatch・OpenTelemetry・Container Insights・Application Signals・CloudWatch RUM・Synthetics',
 intro='公開は 1 日に何度もできるようになり、部品も増えました。その分、「遅い」と言われたときに、どこが原因かを探すのが難しくなっています。このデッキでは、指標・ログ・トレースをつなぐ方法と、お客様から見た品質を数字で守る方法を扱います。',
 how_title='監視は、|集める・つなぐ・知らせる|で作る',
 how=[('1. 集める', 'blue', 'otel:計装|標準の形 -> cloudwatch:CloudWatch|1 か所に', ['アプリは、OpenTelemetry で計装します。', '指標・ログ・トレースを集めます。', '40 のアカウント分も、1 か所で見ます。']),
      ('2. つなぐ', 'purple', 'xray:トレース|1 つの要求 -> logs:ログ|同じ番号', ['1 つの要求を、部品をまたいで追います。', 'ログにも、同じ番号を入れます。', 'コンテナや AI の指標とも重ねます。']),
      ('3. 知らせる', 'green', 'rum:利用者|体験の数字 -> sns:アラーム|SLO で判断', ['お客様の体験を、数字にします。', '目標（SLO）が危ないときだけ、起こします。', '通知には、次に行うことを付けます。'])],
 how_note='「どの部品が遅いか」はトレース、「何が起きたか」はログ、「いつから・どれくらいか」は指標です。「利用者の実際の体験」は RUM、「利用者がいない時間も確かめる」は Synthetics です。',
 goal='原因が 5 分で分かる', back='7 の間違いを直した構成',
 zones=[('アプリ', 'blue', 1, ['①otel:計装|指標・ログ・トレース', '②eks:コンテナ|EKS と ECS', '⑤bedrock:AI の機能|品質と速さ']),
        ('監視アカウント', 'purple', 1, ['③logs:ログの集約|40 アカウント', '①xray:トレース|1 つの要求を追う', '⑦cloudwatch:SLO|残りの予算']),
        ('人と画面', 'green', 1, ['④sns:通知|重さで分ける', '⑥rum:お客様の体験|RUM', '⑥synthetics:外からの確認|1 分ごと'])],
 links=['a>e', 'b>d', 'f>g'],
 goal_note='みなと商店グループのオブザーバビリティの完成図です。左から、アプリ、監視アカウント、人が見る画面です。番号は、このあとのケースの番号と同じです。',
 closing=('つないで探し、', 'お客様の数字で知らせる'),
 rules=[('1 つの番号で、全部をつなぐ', 'トレースの番号を、ログにも入れる'), ('原因ではなく、影響で知らせる', 'CPU ではなく、お客様の失敗と遅れで起こす'), ('集めるだけで、終わらせない', '目標・持ち主・次の行動を、通知に付ける')],
 next='次は「分野5 その4・運用の自動化」（タスク 5.4）',
 terms={'オブザーバビリティ': '外から見えるデータで、中で何が起きているかを調べられる性質', '計装': 'アプリに、指標・ログ・トレースを出すしくみを入れること', 'スパン': 'トレースの中の 1 つの処理。始まりと終わりの時刻を持つ', 'OpenTelemetry': '指標・ログ・トレースの出し方の標準。特定の製品に頼らない', 'SLI': 'サービスの品質を表す、測った数字', 'SLO': 'SLI の目標。例：28 日間で 99.9% の注文が成功する', 'エラーバジェット': 'SLO を守りながら、失敗してもよい量', 'バーンレート': 'エラーバジェットを使う速さ。1 なら、期間の終わりにちょうど使い切る', 'モデルドリフト': '時間がたって入力の傾向などが変わり、モデルの予測が合わなくなること', 'Canary': 'CloudWatch Synthetics で、決めた操作を定期的に行うプログラム'})
CASES = [
dict(skill='5.3.1', wrong='部品ごとに別々に見る', right='1 つの要求を通して追う',
 need='14 の部品を通る注文が遅いとき、どこが原因かを数分で見つけたい',
 L=[('logs', '14 のログ', '時刻で探す'), ('users', '5 チームの会議', ''), ('ci-warn', '原因の特定', '3 時間')], Lc=['要求のつながりがない', '形式がばらばら'],
 R=[('otel', '① OpenTelemetry', '同じ計装'), ('xray', 'トレース', '1 本につながる'), ('ci-check', '4 分', '')], Rc=['遅い部品が分かる', 'ログにもすぐ移れる'],
 prob='「注文が遅い」という連絡で 5 チームが集まり、在庫の照会が原因と分かるまでに 3 時間かかった',
 key='「部品をまたいで原因を追う・標準の計装」→ OpenTelemetry（ADOT）＋ X-Ray のトレース',
 kw=('分散したアプリの、遅い場所を見つける', '分散トレース（OpenTelemetry・X-Ray）', 'X-Ray SDK は保守のみ。新しい計装は OpenTelemetry'),
 story='カナリアデプロイで、公開の失敗はすぐに戻るようになりました。次に多いのが、「何となく遅い」という連絡です。通販の注文は 14 の部品を通ります。各チームは自分の部品のログだけを見て、「うちは正常です」と答えました。',
 fig=dict(title='|トレースの番号|で、指標とログをつなぐ',
  groups=[('acct', '通販アカウント', 1, 0, 3, 2), ('acct2', '監視アカウント', 4, 0, 4, 2)],
  nodes=dict(u=('users', 'お客様', '', 0, 1), a=('apigw', 'API', '番号を作る', 1, 1), o=('ecs', '注文', 'ADOT', 2, 1), z=('lambda', '在庫', '遅い：2.8 秒', 3, 0), p=('ecs', '決済', '0.2 秒', 3, 2), d=('dynamodb', '在庫の表', '全件の読み取り', 2, 0), c=('otel', 'コレクター', '同じ形で送る', 3, 1), x=('xray', 'トレース', '', 4, 0), l=('logs', 'ログ', '同じ番号', 4, 1), m=('cloudwatch', '指標', '', 4, 2)),
  edges=[('u', 'a', 1, ''), ('a', 'o', 2, ''), ('o', 'z', None, ''), ('o', 'p', None, ''), ('o', 'c', None, ''), ('z', 'd', None, 'bad'), ('c', 'l', 4, ''), ('z', 'x', 3, '')],
  steps=['入口で、要求ごとにトレースの番号を付けます。', '番号は、部品から部品へ引き継がれます。言語が違っても、同じ標準で伝わります。', 'トレースを見ると、在庫の表の読み取りだけが 2.8 秒と分かります。', '同じ番号のログに移り、そのときの条件を調べます。']),
 code=dict(title='|注文の番号と結果|を、スパンに入れる', sec='OpenTelemetry ・ Python', cap='在庫の確認を 1 つのスパンにし、後で検索できる値を付けるもの', lang='python',
  src='''from opentelemetry import trace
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

# HTTP・AWS SDK・DB の呼び出しは、自動の計装で記録される''', marks=[(7, 'start_as_current', 'この処理の始まりと終わりが、1 つのスパンになります。'), (8, 'order.id', '注文の番号から、トレースを探せます。個人の情報は入れません。'), (16, 'ERROR', '失敗したスパンとして、一覧に出ます。')]),
 table=dict(title='3 つのデータは、|答えられる質問|が違う', cols=['質問', '見るもの', 'サービス'], rows=[('いつから、どれくらい悪いか', '指標', 'CloudWatch メトリクス'), ('どの部品が遅いか', 'トレース', 'X-Ray・Transaction Search'), ('そのとき何が起きたか', 'ログ', 'CloudWatch Logs Insights'), ('サービスのつながりと正常性', '3 つの組み合わせ', 'Application Signals'), ('AI と人が一緒に調べたい', '全部', 'CloudWatch Omni・AWS DevOps Agent')], hi=1),
 quiz=[('Java・Python・Go の 20 のマイクロサービスがある。特定の製品に頼らない標準の計装で、要求の経路と遅い場所を見たい。コードの変更は少なくしたい。どうするか。',
  [('AWS Distro for OpenTelemetry の自動の計装を入れ、トレースを X-Ray と CloudWatch に送る', '標準の形で、多くのライブラリーは変更なしで記録できます。'), ('各サービスに、X-Ray SDK を新しく組み込む', 'X-Ray SDK は 2026 年 2 月から保守のみで、新しい計装には OpenTelemetry が勧められています。'), ('全サービスのログを、時刻で並べて比べる', '同時の要求が混ざり、つながりが分かりません。'), ('VPC フローログで、通信の時間を見る', 'アプリの処理の中身は分かりません。')]),
  ('トレースを有効にしたが、「注文」と「メール送信」が別のトレースになり、つながらない。間には SQS がある。最も考えられる原因はどれか。',
  [('メッセージを送る側と受ける側で、トレースの番号を引き継いでいない', '属性に入れて渡し、受ける側で読む計装が要ります。'), ('SQS のメッセージの保持の期間が短い', '番号の引き継ぎとは関係がありません。'), ('CloudWatch のアラームがない', 'アラームは、トレースをつなぎません。'), ('Lambda のメモリが足りない', '処理が遅くなっても、番号は消えません。')])]),

dict(skill='5.3.2', wrong='ノードの CPU だけを見る', right='コンテナの中まで見る',
 need='EKS と ECS で、どのコンテナが資源を使い、なぜ再起動するのかを知りたい',
 L=[('ec2', 'ノードの CPU', '40%'), ('eks', 'ポッド', '中が見えない'), ('ci-warn', '再起動', '1 日 90 回')], Lc=['平均に隠れる', '消えたポッドは追えない'],
 R=[('eks', 'クラスター', ''), ('cloudwatch', '② Container Insights', 'コンテナごと'), ('ci-check', '原因', 'メモリの上限')], Rc=['再起動の理由が残る', '持ち主のチームに届く'],
 prob='配送のポッドが 1 日に 90 回再起動していたのに、ノードの CPU は 40% で「正常」と判断されていた',
 key='「コンテナ・ポッド・タスクごとの監視」→ CloudWatch Container Insights',
 kw=('EKS・ECS の、コンテナの指標とログを集める', 'Container Insights（拡張されたオブザーバビリティ）', 'Prometheus の資産を使うなら AMP と Grafana'),
 story='トレースで、アプリの遅い場所は見つかるようになりました。次の問題は、コンテナの土台です。配送のポッドが何度も再起動していましたが、監視の画面にはノードの CPU しかなく、40% の「正常」が表示されていました。',
 fig=dict(title='|クラスターからコンテナ|まで、順に絞る',
  groups=[('acct', '物流アカウント', 0, 0, 2, 2), ('acct2', '監視アカウント', 3, 0, 4, 2)],
  nodes=dict(e=('eks', 'EKS', 'アドオン 1 つ', 0, 0), s=('ecs', 'ECS', '設定を有効に', 0, 2), a=('otel', '収集の部品', '30 秒ごと', 1, 1), k=('ci-list', '再起動の理由', 'OOMKilled', 1, 0), g=('ci-tool', 'GPU・ネットワーク', '', 1, 2), l=('logs', 'コンテナのログ', 'JSON', 2, 2), c=('cloudwatch', 'Container Insights', '', 3, 1), p=('prometheus', 'PromQL', '同じ書き方', 3, 0), w=('ci-warn', 'アラーム', 'チームごと', 4, 1), d=('grafana', 'Grafana', '好みで', 4, 0)),
  edges=[('e', 'a', 1, ''), ('s', 'a', None, ''), ('a', 'c', 2, ''), ('k', 'a', None, ''), ('l', 'c', None, ''), ('c', 'w', 4, ''), ('c', 'p', 3, ''), ('p', 'd', None, '')],
  steps=['EKS はアドオン、ECS はクラスターの設定で、集める部品が動きます。', 'クラスター・ノード・ポッド・コンテナの単位で、CPU・メモリ・再起動の回数を記録します。', '広く使われる PromQL の書き方で、調べることもできます。', '名前空間やチームのラベルで分け、持ち主にだけ知らせます。']),
 code=dict(title='|1 つのアドオン|で、集め始める', sec='Amazon EKS と Amazon ECS ・ AWS CLI', cap='EKS は OpenTelemetry の Container Insights、ECS は拡張の設定を有効にするもの', lang='bash',
  src='''# EKS：アドオンを入れ、OpenTelemetry の方式を有効にする
aws eks create-addon --cluster-name haiso \\
  --addon-name amazon-cloudwatch-observability \\
  --configuration-values \\
    '{"otelContainerInsights":{"enabled":true}}'

# ECS：コンテナの単位まで集める
aws ecs update-cluster-settings --cluster shop \\
  --settings name=containerInsights,value=enhanced

# 調べる（PromQL）：メモリの上限に近いポッド
#   max by (pod) (container_memory_working_set_bytes
#     / container_spec_memory_limit_bytes) > 0.9

# 調べる（PromQL）：1 時間の再起動の回数
#   sum by (pod) (
#     increase(kube_pod_container_status_restarts_total[1h])
#   ) > 3''', marks=[(5, 'otel', 'OpenTelemetry の方式です。元の指標の名前のまま集めます。'), (9, 'enhanced', 'ECS のタスクとコンテナの単位まで見えます。'), (12, '0.9', '平均ではなく、上限に対する割合で見ます。')]),
 table=dict(title='コンテナの異常を、|見える形|から判断する', cols=['見える形', '考えられる原因', '直し方'], rows=[('OOMKilled で再起動', 'メモリの上限が小さい・漏れ', '上限の見直し・アプリの修正'), ('CrashLoopBackOff', '起動の設定・接続の失敗', '前のコンテナのログを見る'), ('Pending のまま', 'ノードの空きがない', 'Karpenter・要求値の見直し'), ('CPU のスロットリング', 'CPU の上限が小さい', '上限を外す・上げる'), ('ECS のタスクの入れ替わり', 'ヘルスチェックの失敗', '猶予の時間・応答の速さ')], hi=0),
 quiz=[('複数の EKS クラスターで、ポッドごとの CPU・メモリ・再起動の回数を集め、CloudWatch でアラームを作りたい。収集のしくみの管理は、少なくしたい。どうするか。',
  [('CloudWatch オブザーバビリティのアドオンを入れ、Container Insights を有効にする', 'AWS が管理するアドオンで、必要な指標とログが集まります。'), ('ノードの EC2 の標準の指標だけを使う', 'ポッドごとの値も、メモリの使用量も分かりません。'), ('各ポッドで、top の結果をファイルに書く', '消えたポッドの記録が残らず、集めるしくみも要ります。'), ('CloudTrail で、ポッドの使用量を見る', 'API の呼び出しの記録で、資源の使用量は入りません。')]),
  ('ECS のタスクが、起動から 40 秒ほどで何度も入れ替わる。アプリの起動には 60 秒かかり、ALB のヘルスチェックに失敗している。メモリと CPU には余裕がある。どう直すか。',
  [('ヘルスチェックの猶予の時間を 60 秒より長くし、起動の時間も短くする', '準備ができる前に異常と判断され、入れ替えられています。'), ('タスクの数を 2 倍にする', '増やした分も、同じように入れ替わります。'), ('タスクのメモリを増やす', '余裕があり、原因ではありません。'), ('ALB を NLB に変える', '起動の前の判断という問題は、残ります。')])]),

dict(skill='5.3.3', wrong='アカウントごとにログを探す', right='監視アカウントに集める',
 need='40 のアカウントのログを 1 か所で調べ、7 年の保存も安く行いたい',
 L=[('users', '40 回のサインイン', ''), ('logs', '保存は無期限', '月 280 万円'), ('ci-warn', '足りないログ', '')], Lc=['またがる調査ができない', '本人が消せる場所にある'],
 R=[('logs', '各アカウント', '30 日'), ('logs', '③ 監視アカウント', '自動の集約'), ('s3', 'S3', '7 年・安く')], Rc=['1 回の検索で済む', '新しいアカウントも入る'],
 prob='不審なアクセスの調査で 40 のアカウントに順に入り、2 日後に見ると、必要なログは既に消えていた',
 key='「多数のアカウントのログを 1 か所に」→ CloudWatch のログの集約（またはサブスクリプション）＋ S3 のアーカイブ',
 kw=('組織のログを 1 つのアカウントに集めて調べる', 'CloudWatch Logs の集約のルール', 'ほかの製品に送るなら、サブスクリプション ＋ Firehose'),
 story='コンテナの中も見えるようになりました。次は、セキュリティの担当者からの相談です。不審なアクセスを調べるのに、40 のアカウントに 1 つずつ入っています。ログの保存の期間もばらばらで、無期限のものと 3 日で消えるものがありました。',
 fig=dict(title='|調べる・送る・残す|で、行き先を分ける',
  groups=[('acct', '各アカウント（40）', 0, 0, 1, 2), ('acct2', '監視アカウント', 2, 0, 3, 2), ('sec', 'ログの保管', 4, 0, 4, 2)],
  nodes=dict(a=('logs', 'アプリのログ', '30 日', 0, 0), t=('cloudtrail', 'CloudTrail', '', 0, 1), v=('vpcsvc', 'フローログ', '量が多い', 0, 2), r=('orgs', '集約のルール', '組織・種類', 1, 0), f=('firehose', 'Firehose', '圧縮・変換', 1, 2), c=('logs', '集めたログ', '90 日', 2, 0), i=('ci-search', 'Logs Insights', 'まとめて検索', 3, 0), o=('cloudwatch', 'クロスアカウント', '元の画面も見る', 2, 1), h=('athena', 'Athena', '古いログ', 3, 2), s=('s3', 'S3', '7 年・ロック', 4, 1), g=('glacier', 'Deep Archive', '1 年の後', 4, 2)),
  edges=[('a', 'r', None, ''), ('r', 'c', 1, ''), ('c', 'i', 2, ''), ('v', 'f', 3, ''), ('f', 'h', None, ''), ('h', 's', 4, ''), ('s', 'g', 5, '')],
  steps=['集約のルールが、選んだログを監視アカウントに写します。OU に入った新しいアカウントも対象です。', '1 回の検索で、40 のアカウントのログを調べられます。', '量の多いフローログは、Firehose か直接の配信で S3 に送ります。', '古いログは、S3 のまま Athena で調べます。', '1 年を過ぎたら最も安いクラスに移し、7 年は消せないようにします。']),
 code=dict(title='|組織のログ|を集めるルールを作る', sec='Amazon CloudWatch ・ AWS CLI', cap='本番の OU のログを、監視アカウントに集めるもの', lang='bash',
  src='''cat > rule.json <<'JSON'
{ "Source": {
    "Regions": [ "ap-northeast-1", "ap-northeast-3" ],
    "Scope": "OrganizationId = 'o-abc123example'",
    "SourceLogsConfiguration": {
      "LogGroupSelectionCriteria":
        "LogGroupName LIKE '/minato/%'",
      "EncryptedLogGroupStrategy": "ALLOW" } },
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
  --rule-name minato-logs --rule file://rule.json''', marks=[(4, 'Scope', '組織の全体が対象です。新しいアカウントも入ります。'), (7, '/minato/%', '集めるロググループを名前で選びます。種類（CloudTrail など）でも選べます。'), (11, '444455556666', '監視専用のアカウントです。')]),
 table=dict(title='ログの集め方を、|使い道|で選ぶ', cols=['使い道', '方法'], rows=[('CloudWatch の中で、まとめて調べる', 'ログの集約のルール'), ('写さずに、元のログを見る', 'クロスアカウントオブザーバビリティ（最大 10 万アカウント）'), ('外の製品や独自の処理に、すぐ送る', 'サブスクリプションフィルター ＋ Kinesis・Firehose'), ('長く安く残す', 'S3 への配信 ＋ ライフサイクル'), ('セキュリティのログを同じ形にする', 'Amazon Security Lake')], hi=0),
 quiz=[('100 のアカウントのログを、すぐに外の分析の製品へ送りたい。途中で圧縮と形の変換を行い、送れなかったものは S3 に残したい。サーバーの管理はしたくない。どうするか。',
  [('各ロググループのサブスクリプションフィルターから、中央のアカウントの Firehose に送る', '変換・圧縮・失敗時の S3 への保存が、管理なしで行えます。'), ('毎晩、ログを S3 にエクスポートする', '1 日 1 回で、すぐに送る要件を満たしません。'), ('EC2 に、ログの転送のサーバーを立てる', 'サーバーの管理が必要です。'), ('各アカウントの画面を、担当者に見せる', '外の製品に送ることになりません。')]),
  ('ログの集約を始めたら、CloudWatch の費用が 2 倍近くになった。調べると、開発の環境の DEBUG のログも、すべて集めていた。どう直すか。',
  [('集約の対象を本番と必要な種類に絞り、保持の期間も決める。元のアカウントの保持は短くする', '写した分にも、保存と、2 つ目からの写しの費用がかかります。'), ('集約をやめ、40 のアカウントに入って調べる', '調査の問題が戻ります。'), ('監視アカウントのログを、毎日手で消す', '取り込みの費用は減らず、必要なログも失います。'), ('すべてのログを Deep Archive に直接入れる', 'すぐに調べられなくなります。')])]),

dict(skill='5.3.4', wrong='すべての異常を全員に送る', right='影響と持ち主で分ける',
 need='1 日 700 件の通知を減らし、お客様に影響するものだけを、担当者にすぐ届けたい',
 L=[('cloudwatch', '1,400 のアラーム', ''), ('sns', '全員のメール', '1 日 700 件'), ('ci-warn', '本物を見逃す', '')], Lc=['一瞬の CPU でも鳴る', '誰の担当か不明'],
 R=[('cloudwatch', '④ 複合アラーム', '条件を組み合わせ'), ('sns', '重さで分ける', ''), ('users', '担当者', '1 日 3 件')], Rc=['保守中は止まる', '手順のリンクつき'],
 prob='注文が止まったことを知らせるメールが、1 日 700 件の通知に埋もれ、気付くまでに 52 分かかった',
 key='「通知が多すぎる」→ 複合アラームでまとめ、影響の大きさで行き先を分ける',
 kw=('関係する複数のアラームを、1 つの通知にまとめる', 'CloudWatch 複合アラーム', '決まった値がないなら異常検出、欠測は missing の扱い'),
 story='ログは 1 か所で調べられるようになりました。監視が増えるたびにアラームも増え、1,400 個になりました。毎日 700 件のメールが届き、担当者は読まなくなりました。注文が止まったときの通知も、その中にありました。',
 fig=dict(title='|まとめる・分ける・動かす|で、通知を減らす',
  groups=[('acct2', '監視アカウント', 0, 0, 3, 2)],
  nodes=dict(a=('cloudwatch', '注文の失敗', '5% 超', 0, 0), b=('cloudwatch', '応答の遅れ', 'p99', 0, 1), c=('cloudwatch', 'CPU・ディスク', '参考', 0, 2), m=('ci-list', '保守の時間', '止める', 1, 2), k=('cloudwatch', '複合アラーム', 'お客様に影響', 1, 1), s=('sns', '緊急', '', 2, 0), t=('sns', '翌朝でよい', '', 2, 2), o=('ssm', 'OpsItem', '記録と手順', 2, 1), r=('ssm', '自動の対応', 'ランブック', 3, 1), p=('users', '当番', '電話・チャット', 4, 0), q=('ci-chat', 'チーム', 'チャット', 4, 2)),
  edges=[('a', 'k', None, ''), ('b', 'k', 1, ''), ('m', 'k', 2, 'dash'), ('k', 's', 3, ''), ('k', 'o', None, ''), ('o', 'r', 4, ''), ('s', 'p', None, ''), ('c', 't', None, 'dash'), ('t', 'q', 5, '')],
  steps=['お客様への影響を表すアラームを、1 つの複合アラームにまとめます。', '予定した保守の間は、通知を止めます。', '影響があるときだけ、当番に電話とチャットで知らせます。', '同時に OpsItem を作り、手順を付けます。決まった直し方なら、自動で実行します。', 'CPU やディスクは、翌朝に見るチャットへ送ります。']),
 code=dict(title='|影響があり、保守中でない|ときだけ鳴らす', sec='Amazon CloudWatch ・ CloudFormation', cap='2 つの条件をまとめ、保守の間は止める複合アラーム', lang='yaml',
  src='''OrderErrors:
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
    ActionsSuppressorExtensionPeriod: 120''', marks=[(10, '3', '5 回のうち 3 回で鳴ります。一瞬の値では鳴りません。'), (13, 'breaching', '数字が届かないことも、異常と見なします。'), (19, 'Suppressor', '保守のアラームが鳴っている間は、通知しません。')]),
 table=dict(title='アラームの種類を、|値の動き|で選ぶ', cols=['値の動き', '選ぶもの'], rows=[('上限が決まっている', '静的なしきい値'), ('時間帯や曜日で変わる', '異常検出'), ('複数の条件で判断する', '複合アラーム'), ('多数の対象を 1 つで見る', 'Metrics Insights のクエリのアラーム'), ('割合や差で見る', 'メトリクスの数式'), ('ログの中の言葉', 'メトリクスフィルター・ログのアラーム')], hi=2),
 quiz=[('1 つの障害で、CPU・応答の時間・エラー率・キューの長さのアラームが同時に鳴り、40 通のメールが届く。お客様に影響するときに 1 通だけにし、毎週の保守の間は止めたい。どうするか。',
  [('複合アラームでまとめ、保守を表すアラームを抑制の条件に使う', '子のアラームは残したまま、通知を 1 つにできます。'), ('すべてのしきい値を 2 倍にする', '本当の障害にも気付きにくくなります。'), ('SNS の配信を、1 日 1 回にまとめる', '緊急の対応が遅れます。'), ('エラー率以外のアラームを、すべて消す', '原因を調べる材料がなくなります。')]),
  ('夜間に注文のバッチが止まっていたのに、「失敗件数 > 0」のアラームは鳴らなかった。状態は「データ不足」だった。どう直すか。',
  [('欠測を異常と見なす設定にするか、「成功の件数が 1 未満」で鳴らす', '動いていないと、失敗の件数も送られません。'), ('評価の期間を長くする', 'データがなければ、長くしても鳴りません。'), ('しきい値を 0 から 1 に変える', 'データがないことは変わりません。'), ('SNS の宛先を増やす', 'アラームが鳴っていないため、届きません。')])]),

dict(skill='5.3.5', wrong='AI の応答のエラーだけを見る', right='品質・速さ・傾向も見る',
 need='AI の答えの質、最初の文字までの時間、需要予測のずれを、続けて監視したい',
 L=[('bedrock', '問い合わせの AI', 'エラー 0%'), ('ci-warn', '答えが悪くなる', ''), ('ci-warn', '気付くのは 3 週間後', '')], Lc=['200 なら正常と判断', '予測のずれも不明'],
 R=[('bedrock', 'AI の機能', ''), ('cloudwatch', '⑤ 4 種類の指標', '質・速さ・費用・傾向'), ('ci-warn', 'アラーム', '')], Rc=['続けて採点する', '学習し直す時期が分かる'],
 prob='検索の文書が古くなり、AI の答えの正しさが 91% から 68% に下がったが、エラーはなく、3 週間気付かなかった',
 key='「AI/ML の性能・遅延・ドリフトの監視」→ CloudWatch（生成 AI）＋ AgentCore Evaluations ＋ SageMaker Model Monitor',
 kw=('エラーは出ないが、予測や答えの質が下がる', '品質の指標とドリフトの監視', '遅延は TimeToFirstToken と InvocationLatency'),
 story='通知は 1 日 3 件になりました。そのころ、AI の答えについての苦情が、静かに増えていました。エラーは 0% で、アラームは 1 つも鳴っていません。発注を助ける需要予測も、少しずつ外れるようになっていました。',
 fig=dict(title='|速さ・費用・品質・ずれ|を、別々に測る',
  groups=[('acct', '業務アカウント', 0, 0, 2, 2), ('acct2', '監視アカウント', 3, 0, 4, 2)],
  nodes=dict(b=('bedrock', 'Bedrock', '問い合わせの AI', 0, 0), g=('agentcore', 'エージェント', '返品の手続き', 0, 1), s=('sagemaker', '需要予測', '毎日', 0, 2), t=('cloudwatch', '速さと量', 'TTFT・トークン', 1, 0), o=('otel', 'エージェントの記録', '道具・手順', 1, 1), d=('sagemaker', 'Model Monitor', '入力と予測のずれ', 1, 2), e=('agentcore', '続けて採点', '5% を抽出', 2, 1), c=('cloudwatch', '1 つの画面', '', 3, 1), a=('ci-warn', 'アラーム', '', 4, 0), r=('ci-loop', '学習し直す', 'パイプライン', 4, 2), h=('users', '人の確認', '低い点の答え', 4, 1)),
  edges=[('b', 't', 1, ''), ('g', 'o', 2, ''), ('o', 'e', None, ''), ('s', 'd', 3, ''), ('t', 'c', None, ''), ('e', 'c', None, ''), ('d', 'c', None, ''), ('c', 'a', None, ''), ('c', 'h', 4, ''), ('c', 'r', 5, '')],
  steps=['最初の文字までの時間、トークンの量、制限された回数を見ます。', 'エージェントは、どの道具を、どの順番で使ったかを記録します。本番の一部を選び、続けて採点します。', '需要予測は、学習したときと今の入力の違い、予測と実績の違いを毎日比べます。', '点の低い答えは、人が見て、評価の質問に足します。', 'ずれが基準を超えたら、新しいデータで学習し直します。']),
 code=dict(title='|最初の文字までの時間と、品質|にアラームを付ける', sec='Amazon CloudWatch ・ CloudFormation', cap='応答の速さと、続けて採点した点数の低下を見つけるもの', lang='yaml',
  src='''SlowFirstToken:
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
    ComparisonOperator: LessThanThreshold''', marks=[(5, 'TimeToFirstToken', '利用者が「遅い」と感じるのは、全部が終わる時間より、始まるまでの時間です。'), (7, 'p90', '平均では、遅い人が隠れます。'), (16, 'Correctness', '続けて採点した点数を、自分の指標として送ります。')]),
 table=dict(title='AI の異常を、|見える形|から判断する', cols=['見える形', '見る指標', '直し方'], rows=[('答えが始まるまで遅い', 'TimeToFirstToken', 'プロンプトのキャッシュ・短い入力'), ('途中で失敗する', 'InvocationThrottles・クォータの使用量', 'クロスリージョン推論・上限の引き上げ'), ('答えが間違う', '正確さ・根拠への忠実さの点数', '文書の更新・プロンプトの見直し'), ('エージェントが違う道具を使う', '道具の選び方の点数・トレース', '道具の説明の見直し'), ('予測が実績とずれる', 'データの品質・モデルの品質', '新しいデータで学習し直す')], hi=2),
 quiz=[('SageMaker AI のエンドポイントの需要予測が、公開から 4 か月で実績と合わなくなった。エラーも遅れもない。入力の傾向の変化と精度の低下を、自動で見つけたい。どうするか。',
  [('Model Monitor で、入力の分布と、実績を使ったモデルの品質を定期的に調べ、アラームを付ける', '学習のときの基準と比べ、ずれを見つけます。'), ('エンドポイントのインスタンスを増やす', '速さの問題ではありません。'), ('CloudWatch で、5xx エラーだけを見る', 'エラーは出ていないため、気付けません。'), ('毎日、同じデータで学習し直す', '変化は反映されず、費用だけがかかります。')]),
  ('Bedrock の AI の答えが始まるまで 6 秒かかる。TimeToFirstToken が高く、制限のエラーはない。毎回、同じ 2 万トークンの社内規則を先頭に入れている。最初に試すことはどれか。',
  [('同じ部分にプロンプトキャッシュを使い、応答はストリーミングで返す', '毎回読み直す処理が減り、最初の文字が早く出ます。'), ('出力の最大のトークン数を増やす', '始まりの時間は短くなりません。'), ('温度（temperature）を 0 にする', '答えの揺れは減りますが、速さは変わりません。'), ('アプリの Lambda のメモリを増やす', 'モデルの中の処理の時間は変わりません。')])]),

dict(skill='5.3.6', wrong='サーバーの数字だけで判断する', right='お客様の画面から測る',
 need='端末・地域ごとの実際の体験を知り、お客様がいない時間の故障にも先に気付きたい',
 L=[('ecs', 'サーバー', '0.2 秒・正常'), ('ci-warn', 'お客様の画面', '9 秒'), ('users', '電話で知る', '')], Lc=['外の部品の遅れが見えない', '夜間の故障に朝気付く'],
 R=[('rum', '⑥ RUM', '実際の体験'), ('synthetics', 'Synthetics', '1 分ごとの操作'), ('ci-check', '先に気付く', '')], Rc=['端末ごとに分かる', '注文の流れを試す'],
 prob='広告の部品の更新で、古いスマートフォンだけ「購入」のボタンが動かず、6 時間で 3,400 件の注文を失った',
 key='「実際の利用者の体験」→ CloudWatch RUM、「利用者がいなくても確かめる」→ CloudWatch Synthetics',
 kw=('ブラウザーのエラーや表示の速さを、端末ごとに知る', 'CloudWatch RUM', '決まった操作を定期的に試すなら Synthetics'),
 story='AI の品質も見えるようになりました。それでも、お客様からの電話で初めて知る障害が残っています。先週は、サーバーの数字がすべて正常なのに、一部のスマートフォンで「購入」のボタンが動きませんでした。',
 fig=dict(title='|実際の人と、決まった操作|の両方で見る',
  groups=[('acct', '通販アカウント', 2, 0, 3, 2)],
  nodes=dict(u=('users', 'お客様', '端末・地域', 0, 0), s=('synthetics', '注文の Canary', '3 か所から 1 分ごと', 0, 2), b=('device', 'ブラウザー', '小さな部品', 1, 0), cf=('cloudfront', 'CloudFront', '', 1, 1), a=('ecs', '注文のアプリ', '', 2, 1), r=('rum', 'CloudWatch RUM', '速さ・エラー', 2, 0), sc=('s3', '画面の写真', '失敗のとき', 2, 2), x=('xray', 'トレース', 'サーバーまで', 3, 1), al=('ci-warn', 'アラーム', '2 か所で失敗', 3, 2), d=('cloudwatch', '画面', '端末ごと', 4, 0), o=('users', '当番', '', 4, 2)),
  edges=[('u', 'b', None, ''), ('b', 'r', 1, ''), ('r', 'd', 2, ''), ('b', 'cf', None, ''), ('cf', 'a', None, ''), ('a', 'x', 3, ''), ('s', 'sc', 4, ''), ('sc', 'al', None, ''), ('al', 'o', 5, '')],
  steps=['ページに入れた小さな部品が、表示の速さと、画面のエラーを送ります。', '端末・ブラウザー・地域ごとに比べられます。', '同じ番号で、サーバーのトレースにもつながります。', '別に、決まった注文の操作を 1 分ごとに試します。失敗したときの画面の写真も残ります。', '2 か所以上で失敗したら、当番を呼びます。1 か所だけの回線の問題では、呼びません。']),
 code=dict(title='|注文の操作|を、1 分ごとに試す', sec='CloudWatch Synthetics ・ Node.js（Playwright）', cap='商品を選び、確認の画面まで進めるかを試すもの', lang='javascript',
  src='''import { synthetics } from "@aws/synthetics-playwright";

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
};''', marks=[(8, 'test-001', '試験用の商品です。本当の在庫や売上に影響させません。'), (12, 'executeStep', '段階ごとに、時間と画面の写真が残ります。'), (15, '5000', '5 秒で出なければ失敗です。')]),
 table=dict(title='体験の見方を、|知りたいこと|で選ぶ', cols=['知りたいこと', '選ぶもの', '注意'], rows=[('実際の人の速さとエラー', 'CloudWatch RUM', '人がいないとデータもない'), ('夜間も含め、動くか', 'CloudWatch Synthetics', '決めた操作だけ'), ('どの地域の回線が悪いか', 'Internet Monitor', '都市と通信会社の単位'), ('本社から AWS への回線', 'Network Synthetic Monitor', '遅れとパケットの損失'), ('サーバーの中の原因', 'Application Signals・X-Ray', '体験の数字とつなぐ')], hi=0),
 quiz=[('サーバーの応答は速いのに、一部のお客様が「ページが遅い」と言う。どの端末・ブラウザー・地域で遅いか、JavaScript のエラーがあるかを、実際の利用から知りたい。どうするか。',
  [('CloudWatch RUM を、ページに入れる', '実際のブラウザーから、速さとエラーが端末や地域ごとに集まります。'), ('CloudWatch Synthetics で、1 分ごとにページを開く', '決めた環境からの確認で、実際の端末の違いは分かりません。'), ('ALB のアクセスログを調べる', 'ブラウザーの中の表示の時間やエラーは、記録されません。'), ('ECS の Container Insights を見る', 'サーバーの側の数字です。')]),
  ('Synthetics の Canary が、毎日 3 時ごろに 1 回だけ失敗し、当番が起こされる。画面の写真は正常で、1 か所からの確認だけが時間切れになっている。どう直すか。',
  [('複数の場所から確かめ、2 か所以上で続けて失敗したときだけ鳴らす', '1 か所の一時的な回線の問題を、障害と分けられます。'), ('Canary を止める', '夜間の本当の故障に気付けなくなります。'), ('アプリの台数を増やす', 'アプリは正常で、原因ではありません。'), ('当番を 2 人にする', '起こされる回数は変わりません。')])]),

dict(skill='5.3.7', wrong='100% を目標にする', right='SLO と残りの予算で決める',
 need='お客様に必要な品質を数字で決め、公開を続けるか止めるかを、同じ基準で判断したい',
 L=[('users', '「絶対に止めるな」', ''), ('ci-warn', '新機能か安定か', '毎回の議論'), ('cloudwatch', 'CPU のアラーム', '')], Lc=['基準がなく決まらない', '小さな失敗でも起こす'],
 R=[('ci-list', '注文の成功 99.9%', '28 日'), ('cloudwatch', '⑦ 残りの予算', '自動で計算'), ('ci-check', '進む・止める', '')], Rc=['速く減るときだけ起こす', '開発と運用が同じ数字'],
 prob='開発は公開を急ぎ、運用は止めたがり、判断の基準がないまま、同じ会議が 6 週間続いた',
 key='「測れる目標とアラート」→ CloudWatch Application Signals の SLO ＋ バーンレートのアラーム',
 kw=('サービスの目標を決め、守れそうかを自動で見る', 'Application Signals の SLO', '速く減るときは緊急、ゆっくりなら翌朝'),
 story='お客様の体験が、数字で見えるようになりました。最後に残ったのは、その数字をどう使うかです。経営会議は「絶対に止めるな」と言い、開発は「公開を続けたい」と言います。どちらも正しく、決める基準がありませんでした。',
 fig=dict(title='|使ってよい失敗の量|で、公開と通知を決める',
  groups=[('acct2', '監視アカウント', 1, 0, 3, 2)],
  nodes=dict(a=('ecs', '注文のサービス', '自動で発見', 0, 1), s=('cloudwatch', 'SLI', '成功した注文の割合', 1, 1), g=('ci-list', 'SLO', '99.9%・28 日', 2, 1), e=('ci-doc', '残りの予算', '62%', 3, 1), f=('ci-warn', '速い消費', '13.4 倍', 3, 0), w=('ci-list', '遅い消費', '1 倍', 3, 2), p=('users', '当番', 'すぐに', 4, 0), t=('ci-list', '翌日の課題', '', 4, 2), d=('codepipeline', '公開の判断', '残り 10% で停止', 4, 1), x=('ci-list', '保守の時間', '計算から除く', 2, 0)),
  edges=[('a', 's', 1, ''), ('s', 'g', 2, ''), ('x', 'g', None, 'dash'), ('g', 'e', None, ''), ('e', 'f', None, ''), ('e', 'w', None, ''), ('f', 'p', 3, ''), ('w', 't', 4, ''), ('e', 'd', 5, '')],
  steps=['Application Signals がサービスを見つけ、成功の割合と応答の時間を集めます。', 'お客様に必要な目標を決めます。28 日で 99.9% なら、1,000 件に 1 件は失敗してもよい計算です。', '予算を速く使い始めたら、すぐに当番を呼びます。', 'ゆっくり減っているときは、翌日の課題にします。', '残りが 10% を切ったら、新機能の公開を止め、安定の作業を優先します。']),
 code=dict(title='|99.9% の目標|と、使う速さを決める', sec='CloudWatch Application Signals ・ CloudFormation', cap='注文の成功の SLO と、1 時間のバーンレートのアラーム', lang='yaml',
  src='''OrderSlo:
  Type: AWS::ApplicationSignals::ServiceLevelObjective
  Properties:
    Name: order-success
    RequestBasedSli:
      RequestBasedSliMetric:
        KeyAttributes: { Type: Service, Name: order,
                         Environment: "ecs:shop" }
        OperationName: "POST /orders"
        MetricType: AVAILABILITY
    Goal:
      AttainmentGoal: 99.9
      WarningThreshold: 30
      Interval:
        RollingInterval: { DurationUnit: DAY, Duration: 28 }
    BurnRateConfigurations:
      - { LookBackWindowMinutes: 60 }
      - { LookBackWindowMinutes: 5 }
# 60 分と 5 分の両方が 13.4 を超えたら、当番を呼ぶ
#   （28 日の予算の 2% を、1 時間で使う速さ）''', marks=[(5, 'RequestBased', '時間ではなく、要求の数で数えます。夜間の少ない失敗が大きく出ません。'), (12, '99.9', '100% にはしません。お客様に必要な値を、業務の責任者と決めます。'), (17, '60', '長い時間と短い時間の両方で見ると、直った後にすぐ止まります。')]),
 table=dict(title='残りの予算で、|次の行動|を決める', cols=['状態', '使う速さの例', '行動'], rows=[('急な障害', '1 時間で 2% を使う', 'すぐに当番を呼ぶ'), ('続く不調', '6 時間で 5% を使う', '勤務時間なら呼ぶ・夜は翌朝'), ('ゆっくり減る', '3 日で 10% を使う', '課題にして直す'), ('残り 10% 未満', '—', '新機能の公開を止める'), ('予算が多く残る', '—', '公開を増やす・試験を進める')], hi=0),
 quiz=[('注文のサービスで、28 日の 99.9% の成功を目標にする。目標を守れなくなりそうなときだけ、早く知らせたい。計算のしくみは自作したくない。どうするか。',
  [('Application Signals で SLO を作り、長短 2 つの時間のバーンレートにアラームを付ける', '残りの予算と使う速さが、自動で計算されます。'), ('失敗が 1 件でもあれば、当番を呼ぶ', '目標の中の失敗でも起こされ、疲れて見逃します。'), ('月末に、成功の割合を集計する', '守れなかったことが、後から分かるだけです。'), ('CPU が 80% を超えたら、当番を呼ぶ', 'お客様の失敗とは、つながらないことがあります。')]),
  ('応答の時間の SLO を「平均 300 ミリ秒以下」にしたところ、達成しているのに「遅い」という苦情が多い。調べると、3% の要求が 8 秒以上かかっている。どう直すか。',
  [('「99% の要求が 1 秒以内」のように、要求の割合で目標を決める', '平均では、一部の遅い要求が隠れます。'), ('平均の目標を 250 ミリ秒に下げる', '遅い 3% は、見えないままです。'), ('SLO の期間を 1 年に延ばす', 'さらに見えにくくなります。'), ('苦情の窓口を増やす', '遅さの原因も、目標も変わりません。')])]),
]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', '指標・ログ・アラームを集める中心'), ('otel', 'AWS Distro for OpenTelemetry', '標準の形で、アプリを計装する'), ('xray', 'AWS X-Ray', '1 つの要求を、部品をまたいで追う'), ('eks', 'Container Insights', 'EKS・ECS のコンテナの単位まで見る'), ('rum', 'CloudWatch RUM', '実際の利用者の速さとエラー'), ('synthetics', 'CloudWatch Synthetics', '決めた操作を、定期的に試す'), ('sagemaker', 'SageMaker Model Monitor', '入力と予測のずれを見つける'), ('cloudwatch', 'Application Signals', 'サービスの一覧と SLO')]
SOURCES = [D + x for x in ('xray/latest/devguide/xray-sdk-migration.html|X-Ray SDK から OpenTelemetry への移行', 'AmazonCloudWatch/latest/monitoring/container-insights-eks-otel.html|OpenTelemetry の Container Insights', 'AmazonCloudWatch/latest/logs/CloudWatchLogs_Centralization.html|CloudWatch Logs の集約', 'AmazonCloudWatch/latest/monitoring/Create_Composite_Alarm.html|複合アラーム', 'bedrock/latest/userguide/monitoring-runtime-metrics.html|Bedrock の指標', 'sagemaker/latest/dg/model-monitor.html|SageMaker Model Monitor', 'AmazonCloudWatch/latest/monitoring/CloudWatch-RUM.html|CloudWatch RUM', 'AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html|CloudWatch Synthetics', 'AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html|SLO')] + ['https://aws.amazon.com/blogs/mt/introducing-amazon-cloudwatch-omni-observability-for-the-ai-era/|Amazon CloudWatch Omni']
