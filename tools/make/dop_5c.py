# -*- coding: utf-8 -*-
"""DOP-C02 分野5 その3（タスク 5.3：システムとアプリの失敗の調査）の原稿。"""
META = dict(gl_per=10,
 id='dop-5c',
 task='5.3',
 title='失敗の原因調査',
 part_title='分野5 その3',
 task_ja='システムとアプリケーションの失敗を調べ、原因を取り除く',
 hero=('最初の失敗を探し、', '元の原因を直す'),
 hero_sub='Amazon CloudWatch・AWS X-Ray・AWS Health・AWS CodePipeline・AWS CodeDeploy・AWS CloudFormation・Amazon ECS・Amazon EKS',
 intro='変更による障害は、年 2 件に減りました。残る課題は、復旧時間の 7 割を占める原因の調査です。平均 58 分かかる調査を、7 つのケースで短縮します。',
 how_title='障害の調査は、|範囲 → 原因 → 再発防止|の順に進める',
 how=[('1. 範囲の絞り込み', 'blue', 'synthetics:Synthetics|利用者の操作 -> health:AWS Health|AWS の障害', ['利用者に影響があるかを、canary で確認します。', 'AWS の障害か、自社の変更かを分けます。', '直前のデプロイの時刻と比較します。']), ('2. 原因の特定', 'purple', 'logs:CloudWatch Logs|最初の失敗 -> cloudtrail:AWS CloudTrail|拒否された操作', ['サービスのイベントを、時刻の順に読みます。', '最初に失敗した処理の、エラーの全文を読みます。', '後の失敗の多くは、最初の失敗の結果です。']), ('3. 再発防止', 'green', 'ssm:OpsCenter|担当者と期限 -> codepipeline:CodePipeline|修正と検査', ['「なぜ」を 5 回くり返し、根本原因を見つけます。', '修正の作業を、担当者と期限を付けて管理します。', '同じ誤りを、パイプラインで検査します。'])],
 goal='原因の調査を、58 分から 9 分に短縮した構成',
 back='7 つの間違いを直した構成',
 closing=('最初の失敗を読み、', '根本原因を直す'),
 rules=[('最初に失敗したイベントを読む', '後に続く失敗の多くは、最初の失敗の結果'), ('再実行の前に、失敗の記録を保存する', '停止した ECS タスクの情報は、約 1 時間で消える'), ('原因を直した後に、再発を防ぐ検査を足す', 'テンプレートとパイプラインで、自動で検査する')],
 next='次は「分野6 その1・ID とアクセス管理」（タスク 6.1）',
 terms={'バックグラウンド': 'シェルから切り離して実行し、スクリプトが終了した後も処理を続ける実行方法', 'ライフサイクルイベント': 'CodeDeploy のデプロイで、順番に実行される処理の単位（ApplicationStop・Install など）', 'canary': 'CloudWatch Synthetics で、利用者と同じ操作を定期的に実行し、画面や API を確認するスクリプト', 'HAR': 'ブラウザの通信ごとの URL・応答・時間を記録したファイル（HTTP Archive）', '根本原因分析': '「なぜ」をくり返して、障害を起こした最初の原因を見つける分析', 'Five Whys': '「なぜ」を 5 回くり返して、根本原因を見つける分析の方法', 'インシデントレポート': 'CloudWatch investigations の調査から、時系列・影響・原因・再発防止の作業をまとめる報告書', '仮説': 'CloudWatch investigations が示す、原因の候補。担当者が採用するかを決める', '調査グループ': 'CloudWatch investigations の調査に使うロール・保持期間・暗号化をまとめた設定', 'OpsCenter': 'Systems Manager の機能。運用の問題を OpsItem として記録し、担当者と状態を管理する', '指数バックオフ': '再試行のたびに、待ち時間を約 2 倍に広げる方法', 'ジッター': '再試行の待ち時間をランダムにずらし、同じ時刻への集中を防ぐ方法', 'アーティファクト': 'ステージの間で渡すファイル。CodePipeline は S3 バケットに保存する', 'リビジョン': 'CodeDeploy が配布する、アプリのファイルと AppSpec ファイルをまとめたもの', 'ApplicationStop': 'CodeDeploy で、動いているアプリを停止するイベント。前回成功したリビジョンのスクリプトを使う', 'grant': 'KMS キーの使用を、特定のロールやサービスに許可する設定', 'UPDATE_ROLLBACK_FAILED': 'スタックの更新に失敗し、元に戻す処理にも失敗した状態', '137': 'コンテナが SIGKILL で強制終了されたことを示す終了コード。多くはメモリ不足で起きる', 'タスク実行ロール': 'ECS がイメージの取得、シークレットの取得、ログの送信に使う IAM ロール', 'CrashLoopBackOff': 'Pod のコンテナが起動直後の終了をくり返し、再起動まで待っている状態', 'Pending': 'Pod の配置先のノードが決まらないか、起動の準備が終わっていない状態', 'サーキットブレーカー': '失敗が続く呼び出し先への通信を一時的に止め、呼び出し元を守る仕組み'},
 d_how='''章 タスク 5.3 で問われるのは、失敗したデプロイの分析と、失敗したプロセス（Auto Scaling・ECS・EKS）の分析です。
章 どのサービスでも、失敗の理由は、そのサービスのイベントに記録されます。どの画面と API で読むかを、サービスごとに覚えます。
読 左の列から順に進めます。範囲を絞る前にログを読み始めると、関係のないサービスを調べて時間がかかります。''',
 d_task='''章 CloudWatch・X-Ray・AWS Health で、障害の範囲と原因を絞り込みます。
章 CodePipeline・CodeBuild・CodeDeploy・CloudFormation の、失敗したデプロイを分析します。
章 Auto Scaling・ECS・EKS で、起動しない理由と停止した理由を調べます。
読 ケース 1 が範囲の絞り込み、ケース 2 が根本原因分析です。ケース 3〜5 がデプロイの失敗、ケース 6・7 がプロセスの失敗です。''',
 goal_g='''
 o=users:オンコール担当者 | n=sns:Amazon SNS／障害の通知 | w=cloudwatch:CloudWatch アラーム／失敗の検知 | i=cloudwatch:CloudWatch investigations／原因の候補#2 | t=ssm:OpsCenter／再発防止の作業#2
 . | c=synthetics:CloudWatch Synthetics／画面の canary#1 | l=logs:Amazon CloudWatch Logs／失敗のログ#4,7 | b=eventbridge:Amazon EventBridge／失敗のイベント#6,7 | h=health:AWS Health／AWS の障害#1
 s=server:店舗のサーバー | d=codedeploy:AWS CodeDeploy／店舗へのデプロイ#4 | p=codepipeline:AWS CodePipeline／デプロイ#3 | k=kms:AWS KMS／アーティファクトと AMI#3,6 | .
 . | . | f=cfn:AWS CloudFormation／配送のスタック#5 | a=asg:Auto Scaling グループ／さざなみ雑貨のサイト#6 | e=ecs:Amazon ECS／在庫の引き当て#7
 [cloud] n w i t h c l b d p k f a e [acct 運用アカウント] n w i t h c l b [acct ツールアカウント] d p k [acct 本番のアカウント] f a e
 n>o; w>n; c>w; l>w; w>i; i>t; b>l; h>b; p>d; d>s; p>f; k>a; e>b; a>b''',
 d_goal='''章 AWS の障害・起動の失敗・タスクの停止は、EventBridge が受け取り、CloudWatch Logs に保存します。canary の失敗とログの件数は、CloudWatch アラームが検知します。
章 アラームが investigations の調査を始め、原因の候補を示します。担当者は候補を確認し、再発防止の作業を OpsCenter で管理します。
読 上の 2 段が、障害の記録と通知を集める運用アカウントです。下の 2 段が、デプロイするツールアカウントと、アプリの動く本番のアカウントです。
読 左端は AWS の外にあるオンコール担当者と店舗のサーバーです。サーバーのスクリプトのログも、CloudWatch Logs に送ります。''',
 no=('環境', '分類', '範囲', '接続', 'HAR ファイル', 'プレフィックス'))
CASES = [
dict(skill='5.3.K2 5.3.K1 5.3.1',
 t='|canary と AWS Health|で、障害の範囲を絞り込む',
 wrong='社内の画面で開いて確認する',
 right='canary・Health・変更履歴を確認する',
 need='「画面が開かない」という連絡から数分で、原因の範囲を絞り込みたい',
 cmp='''
 u=users:店舗の担当者 | f=cloudfront:会計の画面 | s=s3:画面のファイル | p=codepipeline:直前のデプロイ
 o=users:オンコール担当者 | c+=synthetics:画面の canary | . | h+=health:AWS Health／AWS の障害
 - u>f bad 404; f>s; p>s; o>f 正常に表示
 + u>f bad 404; f>s; p>s; c>f; o>c; o>h; o>p''',
 prob='社内の PC では正常に表示されたため様子を見たが、52 分後に、直前のデプロイが原因と分かった',
 key='「デプロイの後、利用者の操作が失敗する」→ Synthetics の canary が保存したスクリーンショット・HAR・ログ',
 kw=('自社のリソースが、AWS の障害の影響を受けているか確認したい', 'AWS Health の、アカウントのイベント', '公開の「サービスの状態」では、自社への影響は分からない'),
 d='''場 変更が原因の障害は、年 2 件に減りました。その 1 件が起きます。会計の画面をデプロイした後、店舗から「画面が開かない」と連絡が来ました。
場 本社の PC には前のファイルのキャッシュが残っていて、画面は正常に開きました。様子を見ている間に、52 分が過ぎました。
し canary は、Lambda の上でブラウザを起動して画面を操作します。利用者の PC に残ったキャッシュの影響を受けません。
ほ Route 53 のヘルスチェックは、URL の応答を確認します。ログインやボタンの操作までは確認できません。
試 「外部だけで失敗し、社内では正常」→ DNS・証明書・CDN・AWS WAF のように、利用者と画面の間にある設定を先に調べます。''',
 fig=dict(title='|canary・Health・デプロイの履歴|から、原因の範囲を絞り込む', g='''
 u=users:店舗の担当者 | f=cloudfront:Amazon CloudFront／古い index.html | s=s3:Amazon S3／会計の画面のファイル | p=codepipeline:AWS CodePipeline／14:02 のデプロイ | .
 . | c=synthetics:CloudWatch Synthetics／5 分ごとの canary | w=cloudwatch:CloudWatch アラーム／成功率 | n=sns:Amazon SNS／通知 | o=users:オンコール担当者
 . | e=s3:Amazon S3／スクリーンショットと HAR | . | h=health:AWS Health／影響するイベント | .
 u>f; f>s; p>s; c>f 1; c>w; w>n 2; n>o; c>e; o>e 3; o>h 4; o>p 5''', steps=['canary が、5 分ごとに会計の画面を操作します。失敗すると、スクリーンショットと HAR を S3 に保存します。', '成功率が下がると、CloudWatch アラームが、SNS でオンコール担当者に通知します。', '担当者が HAR を開き、デプロイで削除された JavaScript のファイルが 404 になっていると確認します。', 'AWS Health で、自社に影響する AWS の障害がないことを確認します。', '失敗の始まりと 14:02 のデプロイの時刻が一致するので、前の実行にロールバックします。'], d='''し canary の結果は、CloudWatchSynthetics の名前空間に SuccessPercent などのメトリクスで記録され、アラームに使えます。
し V2 のパイプラインでは、ステージを、前に成功した実行にロールバックできます。原因の詳しい調査は、復旧の後に行います。
ほ X-Ray のトレースは、サーバー側の処理の時間と失敗を示します。画面のファイルの 404 は、HAR か CloudFront のログで見つけます。
試 「デプロイの直後に失敗を検知し、自動で戻す」→ デプロイの後に canary を実行し、アラームでロールバックします。
注 古い index.html のキャッシュが残っている間に、前の JavaScript のファイルを削除すると、404 になります。'''),
 code=dict(title='|canary の失敗の証拠|と、AWS Health のイベントを取得する', sec='AWS CLI ・ Synthetics と Health', cap='失敗した実行の理由・AWS の障害・直前のデプロイを表示するコマンド', lang='bash', src='''# 1. 失敗した実行と、その理由
aws synthetics get-canary-runs --name accounting-web \\
  --max-results 5 \\
  --query 'CanaryRuns[?Status.State==`FAILED`].{
     at: Timeline.Started, why: Status.StateReason,
     files: ArtifactS3Location}'

# 2. スクリーンショット・HAR・ログのダウンロード
aws s3 cp --recursive "s3://$FILES" ./evidence/

# 3. 自社のアカウントに影響する、未解決のイベント
aws health describe-events --region us-east-1 \\
  --filter 'eventTypeCategories=issue,eventStatusCodes=open'

# 4. 直前のデプロイ
aws codepipeline list-pipeline-executions \\
  --pipeline-name accounting-web --max-items 3 \\
  --query 'pipelineExecutionSummaries[].[startTime,status]' ''', marks=[(5, 'StateReason', 'タイムアウトか、画面の要素が見つからないのかが分かります。'), (9, 'evidence', 'スクリーンショットで、利用者に表示された画面を確認します。'), (12, 'health', 'この API には、Business Support+ 以上のサポートプランが必要です。')], d='''し canary の実行のデータは、成功も失敗も、既定で 31 日間保持されます。期間は canary ごとに変更できます。
し 組織全体のイベントは、組織ビューを有効にして、`describe-events-for-organization` で取得します。
ほ AWS Health Dashboard は、サポートプランに関係なく使えます。プランが必要なのは API です。
注 サポートプランのないアカウントで Health の API を呼び出すと、SubscriptionRequiredException になります。'''),
 table=dict(title='障害の|見え方|から、最初に調べる場所を決める', cols=['障害の見え方', '疑う場所', '確認するデータ'], rows=[('外部だけ失敗し、社内では正常', 'DNS・証明書・CDN・AWS WAF', 'canary・CloudFront のログ'), ('1 つの AZ だけ失敗', 'AZ の障害・配置の偏り', 'AZ ごとのメトリクス・AWS Health'), ('デプロイの直後から失敗', '変更したリソース', 'パイプラインの履歴・AWS Config'), ('時間とともに悪化', 'メモリ・ディスク・接続の数', '数日分のメトリクスのグラフ'), ('決まった時刻に失敗', 'スケジュールの処理・期限切れ', 'スケジュールの一覧・証明書')], hi=2, d='''し CloudWatch のグラフに、デプロイの時刻を縦の注釈で表示すると、失敗の始まりと比較できます。
ほ AWS Config は「何が、いつ、どう変わったか」、CloudTrail は「だれが、どの API で変えたか」を記録します。
試 「1 つの AZ だけで失敗」→ ARC のゾーンシフトで、その AZ へのトラフィックを止めてから、原因を調べます。
注 複数の見え方が重なることもあります。1 つずつ確認し、合わない場所を対象から外します。'''),
 quiz=[('Web アプリの新しいバージョンをデプロイした後、CloudWatch Synthetics の canary が失敗し始めた。画面のどの操作が、なぜ失敗したかを、最も早く知りたい。どうするか。', [('失敗した実行のスクリーンショット・HAR ファイル・ログを確認する', '利用者に見えた画面と、失敗した通信の URL とステータスコードが分かります。'), ('CloudWatch RUM のデータで、エラーのあるページを探す', '実際の利用者のデータを集める機能です。canary が失敗した操作の証拠は、canary の実行に残ります。'), ('X-Ray のトレースマップで、遅いサービスを探す', 'サーバー側の処理を調べる機能です。画面の要素の誤りや、静的なファイルの 404 は見つかりません。'), ('Route 53 のヘルスチェックを、同じ URL に追加する', 'URL が応答するかだけを確認します。どの操作が失敗したかは分かりません。')], 'canary は、失敗した実行の証拠を S3 に保存しています。'), ('Amazon RDS の応答が、急に遅くなった。自社では何も変更していない。AWS の障害が自社の DB インスタンスに影響しているかを、最も早く確認する方法はどれか。', [('AWS Health Dashboard で、アカウントのイベントを確認する', '自社のアカウントに影響するイベントと、影響を受けるリソースが表示されます。'), ('AWS Health Dashboard の、公開の「サービスの状態」を確認する', '全利用者向けの情報です。自社の DB インスタンスが影響を受けているかは分かりません。'), ('AWS Config で、DB インスタンスの設定の履歴を確認する', '自社の設定の変更を調べる機能です。AWS の障害は記録されません。'), ('CloudTrail で、DB インスタンスに対する API の呼び出しを検索する', 'API を呼び出した記録です。AWS の設備の障害は分かりません。')], 'AWS の障害と自社の変更は、AWS Health のアカウントのイベントで分けます。')]),

dict(skill='5.3.K3 5.3.K1 5.3.K2',
 t='|CloudWatch investigations|で、根本原因を分析する',
 wrong='報告書に「注意する」と書いて終える',
 right='なぜを 5 回くり返し、設定を直す',
 need='同じ障害をくり返さないように、根本原因を見つけて直したい',
 cmp='''
 f=lambda:配送と会計の関数 | d=aurora:注文の DB | w=cloudwatch:CloudWatch アラーム／DB の接続数
 g+=ci-code:共通テンプレート／再試行の設定 | y+=ci-list:なぜを 5 回／根本原因 | r-=ci-doc:報告書／「注意する」 & i+=cloudwatch:CloudWatch investigations／原因の候補
 - f>d bad 枯渇 3 回; d>w dash; w>r
 + f>d; d>w dash; w>i; i>y; y>g; g>f 修正''',
 prob='DB の接続の枯渇が 3 回起きた。報告書は毎回「設定を注意して確認する」で終わり、設定は変わっていなかった',
 key='「メトリクス・ログ・変更をまとめて、原因の候補を示す」→ CloudWatch investigations とインシデントレポート',
 kw=('運用の問題を 1 か所で管理し、関連情報とランブックを付けたい', 'Systems Manager OpsCenter の OpsItem', 'Incident Manager は、新規の受付を終了（2025-11-07）'),
 d='''場 障害の範囲は、4 分で絞り込めるようになりました。次は「なぜ起きたか」です。過去の報告書に、同じ DB の接続の枯渇が 3 回ありました。
場 どの報告書も、2 週間かけて書かれ、「注意する」で終わっています。原因の設定は残り、4 回目が起きるおそれがあります。
し CloudWatch アラームのアクションに調査グループを指定すると、アラームが発生した時点で、調査が自動で始まります。
ほ AWS Ops Agent（旧 AWS DevOps Agent）も、障害を自動で調べます。AWS の外の環境や、コードの変更も対象にできます。
試 「担当者の誤り」を原因とする選択肢は不正解です。誤りを防げなかった設定や検査を直します。''',
 fig=dict(title='|なぜを 5 回|くり返し、共通テンプレートの設定を直す', g='''
 o=users:オンコール担当者 | i=cloudwatch:CloudWatch investigations／原因の候補 | w=cloudwatch:CloudWatch アラーム／接続数 | d=aurora:Amazon Aurora／接続数の上限! | f=lambda:AWS Lambda／配送と会計の関数
 . | t=ssm:OpsCenter／担当者と期限 | l=logs:Amazon CloudWatch Logs／接続のエラー | x=xray:AWS X-Ray／DB の待ち 9 秒 | .
 g=git:Git リポジトリ／共通テンプレート | p=codepipeline:AWS CodePipeline／設定の検査 | . | . | .
 [cloud] f d w i x l p t
 f>d bad; d>w dash; w>i 1; x>i dash; l>i dash; i>o 2; o>t 3; t>g 4; g>p; p>f 5''', steps=['接続数のアラームが調査を始めます。investigations が、同じ時刻のトレースとログから原因の候補を示します。', '担当者が候補を採用し、インシデントレポートを作ります。なぜを 5 回くり返し、テンプレートが原因と特定します。', '修正の作業を OpsItem に登録し、担当者と期限を決めます。', '開発チームが、再試行を指数バックオフとジッターに変え、RDS Proxy 経由の接続にします。', 'パイプラインが、固定間隔の再試行を検査で拒否し、直した設定を全関数にデプロイします。'], d='''し インシデントレポートを作るには、採用した仮説が 1 つ以上必要です。なぜの分析は、レポートの「Guide Me」から対話で進めます。
し CloudWatch アラームのアクションには、OpsItem の作成も指定できます。アラームごとに、問題が自動で登録されます。
ほ Systems Manager Incident Manager は、新規の受付が終了しています。既存の利用者は使い続けられますが、機能は追加されません。
注 調査を終了すると、レポートの事実を編集できません。外部の会社の障害など、AWS にない情報は、終了の前に追加します。'''),
 code=dict(title='|多いエラーと始まりの時刻|を、Logs Insights で調べる', sec='CloudWatch Logs Insights ・ クエリ', cap='エラーの種類・始まった時刻・1 つのリクエストの流れを調べる 3 つのクエリ', lang='sql', src='''# 1. 多いエラーの種類
filter level = "ERROR"
| pattern @message
| sort @sampleCount desc
| limit 10

# 2. エラーが始まった時刻と、アプリのバージョン
filter @message like /too many connections/
| stats count(*) as n, min(@timestamp) as first
    by bin(1m), version
| sort first asc
| limit 20

# 3. 1 つのリクエストの、始めから終わりまで
filter traceId = "1-6948a1f0-4d2c9b7e0a13"
| fields @timestamp, service, level, msg, waitMs
| sort @timestamp asc''', marks=[(3, 'pattern', '似たログを 1 つのパターンにまとめ、数万行を数行で表示します。'), (10, 'version', 'バージョンごとに分けると、デプロイとの関係が分かります。'), (15, 'traceId', '遅いリクエストのトレース ID で、全サービスのログを検索します。')], d='''し `pattern` は、変わる部分を `<*>` に置き換えて、同じ形のログの件数を数えます。
し トレース ID での検索には、アプリがログに `traceId` を出力している必要があります。構造化ログ（JSON）にすると、項目名で検索できます。
ほ メトリクスフィルターは、決めた文字列をこれから数える機能です。過去のログの調査には、Logs Insights を使います。
注 Logs Insights は、スキャンしたデータの量で課金されます。時間の範囲を、障害の前後に絞ります。'''),
 table=dict(title='|「なぜ」を 5 回|くり返し、直す設定を見つける', cols=['なぜ', '理由', 'ここで止めたときの対策'], rows=[('1. なぜ失敗したか', 'DB の接続数が上限に達した', '接続数の上限を上げるだけ'), ('2. なぜ上限に達したか', '関数の同時実行数が 60 倍に増えた', '同時実行数を制限するだけ'), ('3. なぜ増えたか', '同じ間隔の再試行が重なった', '1 つの関数だけを直す'), ('4. なぜ同じ間隔か', '共通テンプレートの値を使っていた', '「注意する」と書く'), ('5. なぜ残っていたか', 'テンプレートの検査がなかった', '値を直し、検査を追加する')], hi=4, d='''し 最後の「なぜ」は、担当者の行動ではなく、テンプレート・検査・承認のように、変更できる仕組みで終えます。
し 1 つの障害に、原因が 2 つ以上あることもあります。候補ごとに「なぜ」を分けて調べます。
ほ 接続数の上限を上げる対策は、応急の処置です。再試行が重なれば、新しい上限にも達します。
試 「復旧を急ぐ」と「再発を防ぐ」のどちらを問われているかで、選ぶ対策が変わります。急ぐときは、先にロールバックします。'''),
 quiz=[('障害の後、関連するメトリクス・ログ・変更のイベントを集め、原因の候補と、時系列のある報告書を作りたい。運用の負担を最も少なくするには、どうするか。', [('CloudWatch investigations で調査し、採用した仮説からインシデントレポートを生成する', '関連するデータと原因の候補を自動で示し、時系列と再発防止の作業を報告書にまとめます。'), ('CloudWatch ダッシュボードに、関連するメトリクスとログのウィジェットを並べる', 'データを一緒に表示できますが、原因の候補と報告書は、担当者が作ります。'), ('Systems Manager Incident Manager で、対応プランとインシデント後の分析を設定する', '新規の受付が終了しています。新しく使い始める設計には選べません。'), ('AWS Trusted Advisor の結果を、EventBridge で OpsCenter に登録する', 'ベストプラクティスとの差を示す機能です。起きた障害の経過は分かりません。')], '原因の候補と報告書は、CloudWatch investigations で作成します。'), ('X-Ray のトレースマップで、注文のサービスの応答が遅い。注文のサービスから呼び出す DynamoDB は 8 ミリ秒、外部の配送 API は 9 秒だった。注文のサービスを安定させるには、どうするか。', [('配送 API の呼び出しに短いタイムアウトとサーキットブレーカーを設定する', '遅いのは外部の API です。長く待たずに、注文の処理を続けられます。'), ('DynamoDB の前に、DynamoDB Accelerator（DAX）を配置する', '読み取りは 8 ミリ秒で、遅い原因ではありません。'), ('注文のサービスを、ターゲット追跡スケーリングで増やす', '1 つのリクエストが外部の API を 9 秒待つことは変わりません。'), ('配送 API の呼び出しの、再試行の回数を増やす', '遅い API へのリクエストがさらに増え、待ち時間も長くなります。')], 'トレースで遅い呼び出しを見つけ、その呼び出し先に合う対策を選びます。')]),

dict(skill='5.3.1',
 t='クロスアカウントの Access Denied を、|CloudTrail|で調べる',
 wrong='失敗したデプロイを再実行する',
 right='拒否された操作を調べ、許可する',
 need='別のアカウントへのデプロイの失敗を、再実行をくり返さずに直したい',
 cmp='''
 p=codepipeline:倉庫のデプロイ | s=s3:アーティファクト | k-=kms:倉庫の許可なし & m+=kms:倉庫の許可を追加
 . | r=role:倉庫のロール | c+=cfn:倉庫のスタック
 [acct ツールアカウント] p s k m [acct 倉庫用アカウント] r c
 - p>r 再実行 11 回; r>s; r>k x
 + p>r; r>s; r>m; r>c''',
 prob='倉庫用アカウントへのデプロイが Access Denied で失敗し、11 回再実行した。原因は、KMS キーの許可の不足だった',
 key='「別のアカウントへのデプロイで Access Denied」→ ロールの信頼ポリシー・S3 のバケットポリシー・KMS のキーポリシー',
 kw=('ビルドを一時停止して、コンテナの中の状態を調べたい', 'CodeBuild のブレークポイントと Session Manager', 'デバッグセッションを有効にしてビルドを開始する'),
 d='''場 共通テンプレートを直し、接続の枯渇は起きなくなりました。次は、倉庫用アカウントに初めてデプロイする日です。
場 デプロイは「Access Denied」で失敗しました。11 回再実行しても、毎回同じアクションで止まり、半日が過ぎました。
し 許可が要る場所は 4 つです。パイプラインのロールの sts:AssumeRole、倉庫のロールの信頼ポリシー、バケットポリシー、キーポリシーです。
ほ AWS マネージドキー（aws/s3）のキーポリシーは変更できません。別のアカウントで復号するには、カスタマーマネージドキーが必要です。
試 「同じアカウントでは成功し、別のアカウントで失敗」→ 相手のアカウントを許可していない、リソース側のポリシーを疑います。''',
 fig=dict(title='|ロール・バケット・KMS キー|の許可を、順に確認する', g='''
 b=codebuild:AWS CodeBuild／ビルドは成功 | s=s3:Amazon S3／アーティファクト | k=kms:AWS KMS／キーポリシー! | t=cloudtrail:AWS CloudTrail／kms:Decrypt の拒否
 p=codepipeline:AWS CodePipeline／倉庫のデプロイ | . | . | .
 . | r=role:IAM ロール／倉庫のデプロイ用 | c=cfn:AWS CloudFormation／倉庫のスタック | e=ecs:Amazon ECS／倉庫のアプリ
 [acct ツールアカウント] b s k t p [acct 倉庫用アカウント] r c e
 b>s; p>r 1; r>s 2; r>k 3 bad; k>t 4 dash; r>c 5; c>e''', steps=['CodePipeline のサービスロールが、倉庫用アカウントのロールを引き受けます。信頼ポリシーは正しい設定でした。', '倉庫のロールが、S3 からアーティファクトを取得します。バケットポリシーは許可していました。', 'アーティファクトを復号できず、Access Denied になります。', 'CloudTrail に、kms:Decrypt の拒否と、拒否されたロールの名前が記録されます。', 'キーポリシーに倉庫のロールを追加すると、CloudFormation がスタックを作成します。'], d='''し 倉庫のロールの IAM ポリシーにも kms:Decrypt の許可が要ります。別のアカウントのキーは、キーポリシーと IAM ポリシーの両方で許可します。
し CloudFormation にサービスロールを使うときは、倉庫のロールに、そのロールを渡す iam:PassRole も必要です。
ほ ビルドが失敗したときは、CodeBuild のフェーズの詳細で、失敗したコマンドと終了コードを確認します。
注 パイプラインの暗号化キーは、キーの ARN で指定します。エイリアスは、作成したアカウントの中だけで有効です。'''),
 code=dict(title='CodePipeline の|失敗したアクションと、拒否された操作|を表示する', sec='AWS CLI ・ AWS CodePipeline', cap='アクションのエラーと KMS の拒否を表示し、ビルドのコンテナに接続するコマンド', lang='bash', src='''# 1. 失敗したアクションと、エラーの全文
aws codepipeline list-action-executions \\
  --pipeline-name warehouse --max-results 20 \\
  --query 'actionExecutionDetails[?status==`Failed`].{
     stage: stageName, action: actionName,
     why: output.executionResult.externalExecutionSummary}'

# 2. 拒否された KMS の復号（CloudTrail のイベント履歴）
aws cloudtrail lookup-events --max-results 50 \\
  --lookup-attributes AttributeKey=EventName,AttributeValue=Decrypt \\
  --query 'Events[?contains(CloudTrailEvent, `AccessDenied`)]
     .CloudTrailEvent'

# 3. ビルドを一時停止して、コンテナに接続する
#    （buildspec に codebuild-breakpoint を書いておく）
aws codebuild start-build --project-name warehouse \\
  --debug-session-enabled
aws codebuild batch-get-builds --ids "$NEW_BUILD_ID" \\
  --query 'builds[0].debugSession.sessionTarget' ''', marks=[(6, 'Summary', 'デプロイ先のサービスが返したエラーの文です。失敗の理由が書かれています。'), (11, 'AccessDenied', '拒否されたロールと、対象のキーの ARN が分かります。'), (15, 'breakpoint', 'ここで一時停止します。調査の後は、codebuild-resume で再開します。')], d='''し Session Manager で接続するには、CodeBuild のサービスロールに ssmmessages の 4 つのアクションの許可が必要です。
し CodePipeline のアクションの実行の履歴は、最長 12 か月保持されます。
し 別のアカウントのキーを使う操作は、呼び出し元とキーの所有者の、両方のアカウントの CloudTrail に記録されます。
ほ `lookup-events` で検索できるのは、1 つのリージョンの過去 90 日の管理イベントです。それより前は、証跡のログを Athena で検索します。
注 ブレークポイントで停止している間も、ビルドの料金がかかります。Windows の環境では、この機能を使えません。'''),
 table=dict(title='|パイプラインのエラー|から、原因と直す設定を見つける', cols=['エラー・見え方', 'よくある原因', '直す設定'], rows=[('Access Denied（別のアカウント）', 'S3・KMS・ロールの許可の不足', 'バケット・キー・信頼のポリシー'), ('Docker デーモンに接続できない', '特権モードが無効', 'CodeBuild の環境の特権モード'), ('依存パッケージの取得でタイムアウト', 'VPC からインターネットへの経路がない', 'プライベートサブネットと NAT'), ('ソースのステージが始まらない', '接続の状態が「保留中」', 'CodeConnections の接続の承認'), ('YAML_FILE_ERROR', 'buildspec の書式か場所の誤り', 'ファイル名・場所・インデント')], hi=0, d='''し CodeConnections の接続は、CLI や CloudFormation で作ると「保留中」になります。コンソールで承認すると、使えるようになります。
し 特権モードは、CodeBuild の中で Docker イメージをビルドするときに必要な設定です。既定は無効です。
試 「CodeBuild を VPC に接続した後だけ失敗する」→ 権限でなく、経路の問題です。NAT ゲートウェイか VPC エンドポイントを確認します。
注 プロジェクトの環境変数に、パスワードを平文で書いて調べてはいけません。値がコンソールとログに残ります。'''),
 quiz=[('CodePipeline が、別のアカウントの CloudFormation にデプロイするアクションで、Access Denied になる。アーティファクトは、AWS マネージドキー（aws/s3）で暗号化している。相手のロールの信頼ポリシーと、バケットポリシーは正しい。どうするか。', [('カスタマーマネージドキーに変更し、キーポリシーで相手のロールを許可する', 'カスタマーマネージドキーなら、別のアカウントのロールに復号を許可できます。'), ('相手のロールの IAM ポリシーに、aws/s3 キーへの kms:Decrypt を追加する', 'AWS マネージドキーは、別のアカウントからは使えません。キーの側の許可も必要です。'), ('aws/s3 キーのキーポリシーに、相手のアカウントを追加する', 'AWS マネージドキーのキーポリシーは、変更できません。'), ('バケットポリシーで、相手のアカウントに s3:* を許可する', 'オブジェクトを取得する許可は、すでにあります。復号の許可は変わりません。')], 'クロスアカウントのアーティファクトには、カスタマーマネージドキーを使います。'), ('CodeBuild のプロジェクトを VPC に接続すると、npm のパッケージの取得がタイムアウトするようになった。サブネットは、インターネットゲートウェイへのルートがあるパブリックサブネットである。どうするか。', [('プライベートサブネットに変更し、NAT ゲートウェイへのルートを設定する', 'CodeBuild のネットワークインターフェイスにはパブリック IP が付かないため、NAT が必要です。'), ('セキュリティグループのインバウンドで、443 番ポートを許可する', '外部への通信は、アウトバウンドのルールで決まります。インバウンドは関係しません。'), ('プロジェクトの環境で、特権モードを有効にする', 'Docker デーモンを使うための設定です。インターネットへの経路は変わりません。'), ('S3 のゲートウェイエンドポイントを、ルートテーブルに追加する', 'S3 への経路です。外部の npm のレジストリには接続できません。')], 'VPC に接続した CodeBuild は、NAT ゲートウェイを通ってインターネットに接続します。')]),

dict(skill='5.3.1',
 t='|ライフサイクルイベント|で、CodeDeploy の失敗を調べる',
 wrong='全体のエラーだけを見て修正する',
 right='失敗したイベントを 1 台ずつ確認する',
 need='CodeDeploy の失敗が、どのサーバーの、どのイベントで起きたかを知りたい',
 cmp='''
 u=users:基盤チーム | d=codedeploy:店舗へのデプロイ | s=s3:新しいリビジョン
 . | a=server:店舗のサーバー | e+=ci-list:ApplicationStop／失敗を記録
 [cloud] d s [dc 店舗] a e
 - u>d; s>d; d>a bad 6 回失敗
 + u>d; s>d; d>a; a>e''',
 prob='「失敗したインスタンスが多すぎる」というエラーだけを見て、新しいリビジョンを 6 回修正した。原因は前のリビジョンだった',
 key='「ApplicationStop で失敗する」→ 前のリビジョンのスクリプトが原因。失敗を無視する設定でデプロイする',
 kw=('Install で、ファイルが「already exists」と表示されて失敗する', 'file-exists-behavior を OVERWRITE にする', '既定の DISALLOW では、デプロイが失敗する'),
 d='''場 倉庫用アカウントへのデプロイは、キーポリシーを直して成功しました。次は、店舗のサーバー 380 台への CodeDeploy が失敗します。
場 基盤チームは新しいリビジョンを 6 回修正しました。しかし、新しいリビジョンのスクリプトは、1 回も実行されていませんでした。
し CodeDeploy は、ApplicationStop だけ、前回成功したリビジョンのスクリプトを実行します。新しいリビジョンを直しても、結果は同じです。
ほ すべてのイベントが Skipped なら、スクリプトの前の問題です。エージェント・権限・通信経路を調べます。
試 「最初のデプロイでは成功し、2 回目から失敗する」→ ApplicationStop は、最初のデプロイでは実行されません。''',
 fig=dict(title='|前のリビジョン|の ApplicationStop の失敗を見つける', g='''
 u=users:基盤チーム | c=codedeploy:AWS CodeDeploy／イベントの結果 | s=s3:Amazon S3／新しいリビジョン | l=logs:Amazon CloudWatch Logs／スクリプトのログ
 a=codedeploy:CodeDeploy エージェント／店舗のサーバー | x=ci-tool:ApplicationStop／前のリビジョン! | i=ci-file:Install／新しいリビジョン | v=ci-check:ValidateService／応答の確認
 [cloud] c s l [dc 店舗] a x i v
 u>c 1; a>c both; a>x 2 bad; x>i 3; s>i; i>v 4; v>l 5''', steps=['基盤チームが、失敗したデプロイから 1 台を選び、ライフサイクルイベントの結果を開きます。', '失敗は ApplicationStop でした。前のリビジョンのスクリプトが、存在しないサービスを停止しようとしていました。', '失敗を無視する設定でデプロイすると、新しいリビジョンの配布に進みます。', 'アプリを起動した後、ValidateService のスクリプトで、応答を確認します。', 'CloudWatch エージェントが、CodeDeploy とスクリプトのログを CloudWatch Logs に送信します。'], d='''し オンプレミスのサーバーは、CodeDeploy に登録し、タグでデプロイグループに入れます。エージェントが、CodeDeploy に接続して処理を受け取ります。
し イベントの順番は、ApplicationStop → DownloadBundle → BeforeInstall → Install → AfterInstall → ApplicationStart → ValidateService です。
ほ ロードバランサーを使うデプロイでは、BlockTraffic と AllowTraffic が加わります。店舗のサーバーでは使いません。
試 「スクリプトが見つからない・実行できない」→ エラーコードの ScriptMissing と ScriptNotExecutable で見分けます。
注 失敗の無視は、今回のデプロイだけで使います。新しいリビジョンには、正しい停止のスクリプトを入れます。'''),
 code=dict(title='|失敗したイベント|を表示し、ApplicationStop の失敗を無視する', sec='AWS CLI ・ AWS CodeDeploy', cap='失敗したサーバーのイベントとログを表示し、もう一度デプロイするコマンド', lang='bash', src='''# 1. 失敗したサーバーを探し、失敗したイベントを表示する
for t in $(aws deploy list-deployment-targets \\
    --deployment-id "$D" --query 'targetIds[]' --output text \\
    --target-filters TargetStatus=Failed); do
  aws deploy get-deployment-target --deployment-id "$D" \\
    --target-id "$t" --query 'deploymentTarget.instanceTarget.
      lifecycleEvents[?status==`Failed`].[lifecycleEventName,
      diagnostics.errorCode, diagnostics.logTail]'
done

# 2. サーバーの中で、ログの全文を読む
less /var/log/aws/codedeploy-agent/codedeploy-agent.log
less /opt/codedeploy-agent/deployment-root/*/"$D"/logs/scripts.log

# 3. ApplicationStop の失敗を無視して、デプロイする
aws deploy create-deployment --application-name store-app \\
  --deployment-group-name stores \\
  --s3-location bucket=minato-rel,key=store-88.zip,bundleType=zip \\
  --ignore-application-stop-failures''', marks=[(8, 'logTail', 'スクリプトの出力の末尾を、最大 4 KB まで表示します。'), (12, 'agent.log', 'すべてのイベントが Skipped のときは、エージェントのログを読みます。'), (19, 'ignore', 'ApplicationStop が失敗しても、次のイベントに進みます。')], d='''し `scripts.log` には、各イベントのスクリプトの標準出力と標準エラーが残ります。
し この設定は、BeforeBlockTraffic と AfterBlockTraffic の失敗も無視します。どちらも、前のリビジョンのスクリプトを使うイベントです。
ほ `--file-exists-behavior` は、Install でのファイルの重複の扱いを決める設定です。スクリプトの失敗には効きません。
注 Auto Scaling グループのインスタンスは、失敗すると終了されることがあります。ログは CloudWatch Logs に送っておきます。'''),
 table=dict(title='CodeDeploy の|失敗したイベント|から、原因と対処を見つける', cols=['イベントの結果', 'よくある原因', '対処'], rows=[('すべてのイベントが Skipped', 'エージェントの停止・権限・通信', 'エージェントと IAM の権限'), ('ApplicationStop が失敗', '前のリビジョンのスクリプト', '失敗を無視してデプロイ'), ('Install で「already exists」', '手作業で置いたファイル', 'file-exists-behavior の指定'), ('ApplicationStart がタイムアウト', 'スクリプトが終了しない', 'アプリをバックグラウンドで起動'), ('AllowTraffic が失敗', 'ヘルスチェックに不合格', 'ターゲットグループの設定')], hi=1, d='''し イベントのタイムアウトは、AppSpec ファイルの `timeout` で決めます。1 つのイベントの上限は 1 時間です。
し AllowTraffic にはスクリプトがなく、ログにエラーが出ません。ELB のターゲットの状態と、異常の理由を確認します。
ほ OVERWRITE はリビジョンのファイルで上書きし、RETAIN はサーバーのファイルを残します。
注 アプリを起動するスクリプトは、出力をファイルに向けて、すぐに終了させます。終了しないと、CodeDeploy が完了を待ち続けます。'''),
 quiz=[('EC2 への CodeDeploy のデプロイが、ApplicationStop で失敗する。新しいリビジョンの停止のスクリプトを修正しても、同じエラーになる。どうするか。', [('ApplicationStop の失敗を無視する設定で、修正したリビジョンをデプロイする', 'ApplicationStop は、前回成功したリビジョンのスクリプトを使います。次からは、修正したスクリプトが使われます。'), ('新しいリビジョンの AppSpec ファイルから、ApplicationStop を削除する', '実行されるのは、前回成功したリビジョンのスクリプトです。新しいリビジョンの変更は使われません。'), ('file-exists-behavior を OVERWRITE にしてデプロイする', 'Install でファイルが重複したときの設定です。スクリプトの失敗には影響しません。'), ('デプロイ設定を CodeDeployDefault.AllAtOnce に変更する', '同時にデプロイする台数が変わるだけで、各インスタンスの失敗は残ります。')], 'ApplicationStop は、前回成功したリビジョンのスクリプトで実行されます。'), ('CodeDeploy のデプロイが、Install で「specified file already exists at this location」と表示されて失敗する。担当者が、設定ファイルを手作業で置いていた。リビジョンのファイルを使ってデプロイするには、どうするか。', [('file-exists-behavior を OVERWRITE にしてデプロイする', '手作業で置いたファイルを、リビジョンのファイルで上書きします。'), ('file-exists-behavior を RETAIN にしてデプロイする', 'デプロイは成功しますが、手作業で置いたファイルが残ります。'), ('ApplicationStop の失敗を無視する設定でデプロイする', '停止のスクリプトの失敗だけを無視します。Install の失敗は残ります。'), ('自動ロールバックを有効にして、もう一度デプロイする', '失敗した後の動作の設定です。ファイルの重複は解決しません。')], '手作業で置いたファイルの扱いは、file-exists-behavior で決めます。')]),

dict(skill='5.3.1 5.3.K3',
 t='|スタックイベント|で、CloudFormation の失敗を調べる',
 wrong='一覧の上から順にエラーを直す',
 right='最初の失敗を調べ、ロールバックを続行',
 need='更新が失敗した理由を見つけ、停止したスタックを安全に操作できる状態に戻したい',
 cmp='''
 u=users:基盤チーム | c=cfn:配送のスタック | q=sqs:削除されたキュー
 . | e-=ci-list:赤い 37 行／上から確認 & f+=ci-search:最初の FAILED／権限の不足 | .
 - u>c 更新; c>q bad 戻せない; c>e
 + u>c 続行; c>f; c>q''',
 prob='更新が失敗し、手作業で削除されたキューのためにロールバックも失敗して、スタックを 4 時間操作できなかった',
 key='「UPDATE_ROLLBACK_FAILED」→ 原因を直してから ContinueUpdateRollback（直せないリソースだけスキップする）',
 kw=('「Resource creation cancelled」が何行も表示される', '最初に FAILED になったリソースの理由を読む', '取り消しは、ほかのリソースの失敗の結果'),
 d='''場 店舗へのデプロイは成功しました。次は、ケース 2 で直した共通テンプレートを、配送のスタックに適用します。
場 更新は失敗し、赤い行が 37 行並びました。36 行は、ほかの失敗で取り消された行です。続いて、ロールバックにも失敗しました。
し 失敗すると、CloudFormation は処理中のリソースを取り消し、前の状態へのロールバックを自動で始めます。
ほ CREATE_FAILED のリソースを残して調べたいときは、ロールバックを無効にして実行します（disable-rollback）。
試 「ROLLBACK_COMPLETE のスタックを更新できない」→ 最初の作成に失敗した状態です。スタックを削除して、作り直します。''',
 fig=dict(title='最初の FAILED を調べ、スタックの|ロールバックを続行|する', g='''
 u=users:基盤チーム | c=cfn:AWS CloudFormation／配送のスタック | r=role:IAM ロール／スタックのサービスロール! | p=rdsproxy:Amazon RDS Proxy／作成に失敗
 . | e=ci-list:スタックイベント／FAILED だけを表示 | . | .
 . | . | . | q=sqs:Amazon SQS／手作業で削除!
 u>c 5; c>r 1; r>p bad x; c>e 2; c>q 3 bad; u>q 4''', steps=['更新で RDS Proxy を作成しますが、サービスロールに rds:CreateDBProxy の許可がなく、失敗します。', '失敗のイベントだけを表示し、最初に FAILED になった RDS Proxy の理由を読みます。', 'ロールバックが、更新の途中に手作業で削除されたキューを戻せず、UPDATE_ROLLBACK_FAILED になります。', '基盤チームが、同じ名前と設定のキューを、手作業で作成します。', 'ロールバックを続行し、前の状態に戻します。その後、許可を追加して、もう一度更新します。'], d='''し スタックイベントは、オペレーション ID ごとにまとまります。今回の更新とロールバックを、別の操作として確認できます。
し SQS のキューは、削除してから 60 秒以上待たないと、同じ名前で作成できません。
ほ ドリフト検出は、手作業の変更を見つける機能です。更新の前に実行すると、削除されたリソースに気付けます。
試 「変更セットの作成で失敗する」→ プロパティの誤りや、既存のリソースとの名前の重複を、デプロイの前に検証した結果です。
注 RDS Proxy の作成には、プロキシがシークレットを読むロールを渡す、iam:PassRole の許可も必要です。'''),
 code=dict(title='スタックの|失敗のイベントだけ|を表示し、ロールバックを続行する', sec='AWS CLI ・ AWS CloudFormation', cap='最初の失敗の理由を表示し、停止したロールバックを続行するコマンド', lang='bash', src='''# 1. 失敗のイベントだけを表示する
aws cloudformation describe-events --stack-name delivery \\
  --filters FailedEvents=true \\
  --query 'OperationEvents[].[Timestamp, LogicalResourceId,
     ResourceStatusReason]' --output table

# 2. 原因を直してから、ロールバックを続行する
aws cloudformation continue-update-rollback \\
  --stack-name delivery

# 3. 直せないリソースだけをスキップする（最後の手段）
aws cloudformation continue-update-rollback \\
  --stack-name delivery --resources-to-skip OldQueue

# 4. 検証環境では、失敗した時点で停止して調べる
aws cloudformation deploy --stack-name delivery-dev \\
  --template-file delivery.yaml --disable-rollback \\
  --capabilities CAPABILITY_IAM''', marks=[(3, 'FailedEvents', '進行中のイベントを除き、失敗のイベントだけを返します。'), (8, 'continue', '原因が残っていると、また失敗します。先に直してから実行します。'), (13, 'OldQueue', 'スキップしたリソースは、実際の状態とテンプレートが一致しなくなります。')], d='''し コンソールのスタックイベントで「根本原因を検出」を選ぶと、失敗の原因と考えられるイベントが示されます。
し スキップしたリソースは UPDATE_COMPLETE として扱われます。次の更新の前に、テンプレートか実際の設定を直して一致させます。
ほ ネストされたスタックの失敗では、親のスタックに対してロールバックの続行を実行します。
注 本番で `--disable-rollback` を使うと、失敗した途中の状態が残ります。調査のための検証環境で使います。'''),
 table=dict(title='|スタックの状態|から、次の操作を決める', cols=['スタックの状態', '意味', '次の操作'], rows=[('ROLLBACK_COMPLETE', '最初の作成に失敗した', '原因を直し、削除して再作成'), ('UPDATE_ROLLBACK_COMPLETE', '更新に失敗し、前の状態に戻った', '原因を直し、もう一度更新'), ('UPDATE_ROLLBACK_FAILED', '前の状態に戻す処理も失敗した', '原因を直し、ロールバックを続行'), ('DELETE_FAILED', '削除できないリソースがある', '中身・参照・保護を外して削除'), ('UPDATE_FAILED', 'ロールバックせずに停止した', '直して更新するか、ロールバック')], hi=2, d='''し DELETE_FAILED の多くは、空でない S3 バケットや、ほかから参照されているセキュリティグループが原因です。
し DELETE_FAILED のスタックは、削除できないリソースを残す指定（retain-resources）で削除できます。
ほ 削除保護が有効なスタックの削除は失敗しますが、DELETE_FAILED にはならず、スタックの状態は変わりません。
試 「インスタンスからの成功のシグナルが届かない」→ ユーザーデータの失敗か、CloudFormation への通信経路を調べます。'''),
 quiz=[('CloudFormation のスタックが UPDATE_ROLLBACK_FAILED になった。原因は、スタックが作成した SQS キューが、手作業で削除されたことである。スタックの DB を残したまま、更新できる状態に戻したい。どうするか。', [('同じ名前と設定のキューを作成し、ContinueUpdateRollback を実行する', 'ロールバックが完了し、更新できる UPDATE_ROLLBACK_COMPLETE に戻ります。'), ('キューを除いたテンプレートで、スタックをもう一度更新する', 'UPDATE_ROLLBACK_FAILED のスタックは、更新できません。先にロールバックを続行します。'), ('ドリフト検出を実行し、削除されたキューを元に戻す', 'ドリフト検出は、違いを表示するだけです。リソースは作成しません。'), ('DB に DeletionPolicy: Retain を設定し、スタックを削除して作り直す', 'DeletionPolicy の設定にはスタックの更新が必要で、この状態では実行できません。')], '原因を直してから、ContinueUpdateRollback で前の状態に戻します。'), ('CloudFormation でスタックを作成すると失敗し、10 個のリソースに「Resource creation cancelled」と表示された。原因を最も早く見つけるには、どうするか。', [('失敗のイベントだけを表示し、最初に CREATE_FAILED になったリソースの理由を読む', '取り消しは、最初の失敗の結果です。本当の理由は、最初のリソースに記録されます。'), ('取り消された 10 個のリソースの、サービスクォータを確認する', '取り消されたリソースに、失敗の原因はありません。'), ('変更セットを作成し、変更されるリソースを確認する', 'これから変わる内容の一覧です。起きた失敗の理由は表示されません。'), ('スタックのタイムアウトを延長し、もう一度作成する', '同じ理由で失敗します。取り消しは、時間の不足では起きていません。')], '「cancelled」の行ではなく、最初に失敗したリソースの理由を読みます。')]),

dict(skill='5.3.2 5.3.K1',
 t='|スケーリングアクティビティ|で、EC2 の起動の失敗を調べる',
 wrong='最大の台数だけを増やす',
 right='起動の失敗の理由を確認する',
 need='Auto Scaling で EC2 が増えない理由を見つけ、セールの混雑の間に直したい',
 cmp='''
 . | w=cloudwatch:CloudWatch アラーム／CPU 94% | g=asg:Auto Scaling グループ | e=ec2:さざなみ雑貨
 o=users:オンコール担当者 | . | a+=ci-list:アクティビティ／失敗の理由 | k+=kms:grant を作成
 [cloud] w g e a k
 - w>g; g>e bad 起動に失敗; o>g 最大 30 → 90
 + w>g; g>e; g>a; o>a 理由を確認; k>e 復号を許可''',
 prob='セール中に EC2 が 1 台も増えず、最大を 90 台にしても同じだった。AMI の KMS キーを使う許可が不足していた',
 key='「希望する容量は増えたが、EC2 が起動直後に終了する」→ スケーリングアクティビティの理由（KMS・容量・クォータ）',
 kw=('別のアカウントのキーで暗号化した AMI の EC2 が起動しない', 'サービスにリンクされたロールへの KMS の grant', '「容量の不足」なら、タイプと AZ を増やす'),
 d='''場 スタックの失敗も、最初の理由を 3 分で見つけられるようになりました。次は、さざなみ雑貨の通販サイトの、冬のセールの初日です。
場 CPU は 94% ですが、EC2 は 26 台のままです。最大を 30 台から 90 台にしても増えず、70 分の間に起動は 212 回失敗していました。
し 希望する容量・実際の台数・失敗の記録は、別の場所にあります。希望する容量だけが増えていれば、起動の段階の失敗です。
ほ スケーリングポリシーの問題なら、希望する容量も増えません。アラームの状態と、停止中のプロセスを確認します。
試 「手動で希望する容量を増やしても、EC2 が増えない」→ ポリシーではなく、起動の失敗を調べます。''',
 fig=dict(title='起動の失敗の理由から、|KMS キーの許可|の不足を見つける', g='''
 o=users:オンコール担当者 | w=cloudwatch:CloudWatch アラーム／CPU 94% | g=asg:Auto Scaling グループ／希望する容量 30 | e=ec2:Amazon EC2／起動直後に終了!
 . | n=sns:Amazon SNS／通知 | b=eventbridge:Amazon EventBridge／起動の失敗 | r=role:IAM ロール／サービスにリンクされたロール
 . | . | m=imagebuilder:EC2 Image Builder／暗号化した AMI | k=kms:AWS KMS／AMI のキー
 [acct さざなみ雑貨のアカウント] w g e n b r [acct ツールアカウント] m k
 w>g 1; m>k 2; g>e 3 bad; g>r dash; r>k 4; g>b 5; b>n; n>o''', steps=['アラームでスケーリングポリシーが動き、希望する容量が 26 台から 30 台に増えます。', '起動テンプレートの AMI は、ツールアカウントの KMS キーで暗号化されています。', 'EBS ボリュームを復号できず、EC2 が起動直後に終了します。理由はアクティビティに記録されます。', 'キーポリシーでアカウントを許可し、サービスにリンクされたロールへの grant を作成します。', '起動の失敗のイベントを EventBridge で受け取り、SNS で担当者に通知します。'], d='''し サービスにリンクされたロールのポリシーは変更できません。別のアカウントのキーの許可は、grant で追加します。
し 確認する順番は、アラームの状態 → 希望する容量 → スケーリングアクティビティ → ヘルスチェックです。
ほ インスタンスプロファイルのロールは、起動した後のアプリが使います。起動するときの復号には使われません。
試 「同じアカウントのカスタマーマネージドキー」なら、grant でなく、キーポリシーでこのロールを直接許可できます。
注 新しい AMI に変えた日に、1 台起動するテストを行います。セールの日に初めて失敗することを防げます。'''),
 code=dict(title='EC2 の|起動の失敗の理由|を表示し、KMS の grant を作成する', sec='AWS CLI ・ EC2 Auto Scaling', cap='起動の失敗の理由を一覧にし、サービスにリンクされたロールにキーの使用を許可するコマンド', lang='bash', src='''# 1. 失敗した起動の理由
aws autoscaling describe-scaling-activities \\
  --auto-scaling-group-name sazanami-web --max-items 100 \\
  --query 'Activities[?StatusCode==`Failed`||StatusCode==`Cancelled`]
     .[StartTime, StatusMessage]' --output text | sort -u

# 2. 起動直後に終了したインスタンスの理由
aws ec2 describe-instances --instance-ids "$ID" \\
  --query 'Reservations[].Instances[].StateReason.Message'

# 3. ツールアカウントのキーを、Auto Scaling に許可する
aws kms create-grant --key-id "$KEY_ARN" \\
  --region ap-northeast-1 \\
  --grantee-principal "arn:aws:iam::111122223333:role/\\
aws-service-role/autoscaling.amazonaws.com/\\
AWSServiceRoleForAutoScaling" \\
  --operations Encrypt Decrypt ReEncryptFrom ReEncryptTo \\
    GenerateDataKey GenerateDataKeyWithoutPlaintext \\
    DescribeKey CreateGrant''', marks=[(5, 'StatusMessage', '容量・クォータ・権限・AMI のどれが原因かが、文で書かれています。'), (9, 'StateReason', 'Client.InternalError の多くは、EBS ボリュームの復号の失敗です。'), (16, 'AWSService', 'EC2 を起動するのは、担当者ではなく、このロールです。')], d='''し スケーリングアクティビティで取得できるのは、過去 6 週間の記録です。長く残すには、EventBridge から CloudWatch Logs に送ります。
し grant は、Auto Scaling グループのあるアカウントから作成します。先に、キーポリシーでそのアカウントに kms:CreateGrant を許可します。
ほ キーポリシーは、キーの利用者を長く管理する設定です。grant は、AWS のサービスに使用を委任するときに使います。
注 サービスにリンクされたロールを削除して作り直すと、grant は効かなくなります。もう一度、作成します。'''),
 table=dict(title='EC2 が増えない理由を、|失敗した段階|から見つける', cols=['失敗した段階', 'よくある原因', '対処'], rows=[('アラームが ALARM にならない', 'データの欠落・期間が長い', '欠落データの扱いと期間の見直し'), ('希望する容量が増えない', '最大の台数・停止中のプロセス', '最大を増やし、プロセスを再開'), ('起動に失敗（容量の不足）', 'InsufficientInstanceCapacity', 'インスタンスタイプと AZ の追加'), ('起動に失敗（クォータ）', 'VcpuLimitExceeded', 'Service Quotas で引き上げを申請'), ('起動直後に終了', 'KMS キーの許可の不足', 'キーポリシーと grant')], hi=4, d='''し 停止中のプロセスは、`describe-auto-scaling-groups` の SuspendedProcesses で確認します。Launch が停止していると、1 台も起動しません。
し 容量の不足は AWS 側の空きの問題で、クォータの超過は自社のアカウントの上限の問題です。対処が違います。
ほ 起動した後に、ヘルスチェックの不合格で終了することもあります。ヘルスチェックの猶予期間を、アプリの起動の時間より長くします。
試 「セールの日に、必ず起動したい」→ オンデマンドキャパシティ予約で、事前に容量を確保します。'''),
 quiz=[('Auto Scaling グループの起動テンプレートを、別のアカウントのカスタマーマネージドキーで暗号化した AMI に変更した。AMI は共有済みだが、EC2 が起動直後に終了し、「Client.InternalError」と表示される。どうするか。', [('キーポリシーでこのアカウントを許可し、サービスにリンクされたロールへの grant を作成する', 'Auto Scaling が EC2 を起動するときに、EBS ボリュームを復号できるようになります。'), ('インスタンスプロファイルのロールに、kms:Decrypt を許可する', '起動した後のアプリが使うロールです。起動するときの EBS の復号には使われません。'), ('サービスにリンクされたロールに、kms:Decrypt の IAM ポリシーを追加する', 'サービスにリンクされたロールのポリシーは変更できません。grant で許可します。'), ('Auto Scaling グループの、ヘルスチェックの猶予期間を延長する', '起動した後の判定を待つ設定です。起動そのものの失敗は直りません。')], '別のアカウントのキーは、キーポリシーと grant の両方で許可します。'), ('Auto Scaling グループのスケールアウトで、1 つの AZ に「InsufficientInstanceCapacity」が時々表示される。使用しているのは m7i.large だけである。スケールアウトの失敗を減らすには、どうするか。', [('混合インスタンスポリシーでタイプを増やし、AZ も 3 つに増やす', '選べる容量の組み合わせが増え、空きのあるタイプと AZ で起動できます。'), ('Service Quotas で、オンデマンドインスタンスの vCPU の上限を引き上げる', '自社の上限を超えたときの対処です。このエラーは、AWS 側の容量の不足を示します。'), ('予測スケーリングを有効にし、混雑の前に起動を始める', '起動の時刻は早くなりますが、1 つのタイプと AZ の容量に頼ることは変わりません。'), ('スケーリングポリシーのクールダウンを 0 秒にする', '次のスケーリングまでの時間が短くなるだけで、容量の不足は解決しません。')], '容量の不足には、インスタンスタイプと AZ の種類を増やして対処します。')]),

dict(skill='5.3.2 5.3.K1',
 t='|停止理由と終了コード|で、ECS タスクの停止を調べる',
 wrong='タスクの再起動だけで復旧とする',
 right='停止のイベントを保存して調べる',
 need='コンテナが何度も停止する理由を、記録が消える前に集めて直したい',
 cmp='''
 . | t=ecs:在庫の引き当て | b+=eventbridge:停止のイベント
 o=users:在庫の開発チーム | . | l+=logs:停止理由を保存
 - o>t bad 朝には記録なし
 + t>b; b>l; o>l 終了コード 137''',
 prob='夜の間に、在庫の引き当てのタスクが 42 回停止して再起動した。朝には停止したタスクの情報が消え、理由が分からなかった',
 key='「終了コード 137」→ メモリ不足（OutOfMemory）か、強制終了。タスクのメモリの上限と使用量を確認する',
 kw=('EKS の Pod が Pending のまま起動しない', 'kubectl describe pod で、Pod のイベントを確認', '原因は、CPU・IP アドレス・ボリューム・taint など'),
 d='''場 起動の失敗は、アクティビティで 2 分で分かるようになりました。最後はコンテナです。朝、在庫の引き当ては正常に動いています。
場 しかし、夜の間に 42 回停止していました。停止の通知は注文の API だけが対象で、在庫の引き当てには設定されていませんでした。
し ECS のコンソールと API に停止したタスクが表示されるのは、約 1 時間です。消えると、停止理由も終了コードも確認できません。
ほ アプリのログには、強制終了の理由が残りません。停止理由は、ECS のイベントで確認します。
試 「タスクが起動と停止をくり返す」→ 停止コードと終了コードを確認します。必要なタスク数の変更では直りません。''',
 fig=dict(title='ECS の|停止のイベント|を保存し、終了コードから原因を特定する', g='''
 e=ecs:Amazon ECS／在庫の引き当て! | b=eventbridge:EventBridge ルール／STOPPED のタスク | l=logs:Amazon CloudWatch Logs／停止理由を 90 日保存 | q=cloudwatch:CloudWatch Logs Insights／終了コードごとの件数 | o=users:在庫の開発チーム
 . | c=cloudwatch:Container Insights／メモリの使用率 | a=cloudwatch:CloudWatch アラーム／停止の回数 | n=sns:Amazon SNS／通知 | .
 e>b 1; b>l 2; q>l; o>q 3; e>c 4 dash; l>a; a>n 5; n>o''', steps=['タスクが停止すると、ECS が、停止理由と終了コードを含むイベントを EventBridge に送ります。', 'ルールが、STOPPED のイベントだけを CloudWatch Logs に送り、90 日間保存します。', '開発チームが、Logs Insights で終了コードごとに数えます。42 回とも 137 でした。', 'Container Insights で、使用量が上限の 512 MB に達していると確認し、タスク定義の上限を 1,024 MB にします。', '停止が続くとアラームが発生し、SNS で開発チームに通知します。'], d='''し ECS のコンソールの「イベントキャプチャ」を有効にすると、EventBridge ルールとロググループが自動で作成されます。
し 終了コードは、0 が正常、1 がアプリのエラー、137 が SIGKILL、143 が SIGTERM での終了です。
ほ 停止の処理が stopTimeout（既定 30 秒）を超えたときも、SIGKILL で 137 になります。停止理由の文で、メモリ不足と見分けます。
試 「メモリの使用量が、時間とともに増え続ける」→ メモリリークです。上限を増やしても、停止までの時間が延びるだけです。
注 EventBridge からログを書き込むには、それを許可する CloudWatch Logs のリソースポリシーが必要です。'''),
 code=dict(title='ECS の|停止理由|と、EKS の|前のコンテナのログ|を表示する', sec='AWS CLI と kubectl ・ ECS と EKS', cap='ECS のタスクの停止理由と、EKS の Pod のイベントとログを表示するコマンド', lang='bash', src='''# ECS：停止したタスクの理由（停止から約 1 時間以内）
T=$(aws ecs list-tasks --cluster prod --service-name stock \\
  --desired-status STOPPED --query 'taskArns' --output text)
aws ecs describe-tasks --cluster prod --tasks $T \\
  --query 'tasks[].{code: stopCode, why: stoppedReason,
     exit: containers[].exitCode, detail: containers[].reason}'

# ECS：サービスのイベント
aws ecs describe-services --cluster prod --services stock \\
  --query 'services[0].events[:5].message'

# EKS：Pod のイベントと、前のコンテナのログ
kubectl -n search get pods
kubectl -n search describe pod search-7c9f | tail -20
kubectl -n search logs search-7c9f --previous --tail 50

# EKS：調査用のコンテナを、Pod に追加する
kubectl -n search debug search-7c9f -it --image busybox \\
  --target app''', marks=[(5, 'stoppedReason', 'ヘルスチェックの失敗、イメージの取得の失敗などの理由が分かります。'), (6, 'exitCode', '137 は強制終了です。reason の OutOfMemory と合わせて判断します。'), (15, 'previous', '再起動する前の、停止したコンテナのログを表示します。')], d='''し 停止コードは種類を示します。TaskFailedToStart は起動の失敗、EssentialContainerExited は必須のコンテナの終了です。
し サービスのイベントには、タスクを配置できない理由や、ロードバランサーのヘルスチェックの失敗が記録されます。
ほ 実行中の ECS のコンテナに接続するには、ECS Exec を使います。停止したタスクには接続できません。
注 `--previous` で表示できるのは、同じ Pod の中で再起動した場合だけです。Pod が作り直されると、集めたログを検索します。'''),
 table=dict(title='|コンテナのエラー|から、原因と対処を見つける', cols=['エラー・状態', 'よくある原因', '対処'], rows=[('OutOfMemory・137', 'メモリの上限を超えた', '上限を増やし、リークを調べる'), ('CannotPullContainerError', 'ECR への経路・権限・タグの誤り', '経路とタスク実行ロールの確認'), ('ResourceInitializationError', 'シークレットを取得できない', 'タスク実行ロールと経路の確認'), ('CrashLoopBackOff（EKS）', 'アプリが起動直後に終了する', '前のコンテナのログを確認'), ('Pending（EKS）', 'CPU・IP・ボリュームの不足', 'ノード・サブネット・AZ の確認')], hi=0, d='''し イメージの取得とシークレットの取得には、タスク実行ロールを使います。アプリが S3 などを呼び出すときは、タスクロールを使います。
し EKS で「IP アドレスの不足」の場合は、サブネットを追加するか、VPC CNI のプレフィックス委任を有効にします。
ほ エラーに「i/o timeout」とあれば経路、「AccessDenied」とあれば権限の問題です。
試 「起動の遅いアプリが、ヘルスチェックで停止される」→ ECS サービスの、ヘルスチェックの猶予期間を延長します。
注 EBS ボリュームは、同じ AZ のノードだけで使えます。別の AZ に配置された Pod は、Pending のままになります。'''),
 quiz=[('プライベートサブネットの Fargate のタスクが、「CannotPullContainerError … i/o timeout」で停止する。社内の規則で、NAT ゲートウェイは使えない。Amazon ECR のイメージを取得するには、どうするか。', [('ECR（api と dkr）のインターフェイスエンドポイントと、S3 のゲートウェイエンドポイントを作成する', 'イメージのレイヤーは S3 に保存されているので、S3 への経路も必要です。'), ('タスク実行ロールに、AmazonECSTaskExecutionRolePolicy を付ける', '権限の不足なら AccessDenied になります。i/o timeout は、経路がないことを示します。'), ('ECR（api と dkr）のインターフェイスエンドポイントだけを作成する', 'レイヤーを S3 から取得できず、イメージの取得は完了しません。'), ('タスクのネットワーク設定で、パブリック IP の自動割り当てを有効にする', 'プライベートサブネットにはインターネットゲートウェイへのルートがなく、接続できません。')], 'NAT を使わない場合は、ECR と S3 のエンドポイントを両方作成します。'), ('Amazon EKS の Pod が Pending のままである。Pod のイベントに「0/6 nodes are available: 6 Insufficient cpu」とある。ノードの数は固定である。今後の負荷の増加にも、自動で対応したい。どうするか。', [('EKS Auto Mode か Karpenter で、必要なノードを自動で追加する', 'Pod の CPU のリクエストに合うノードが追加され、Pod を配置できます。'), ('Horizontal Pod Autoscaler で、Pod の数を自動で増やす', 'Pod が増えても、配置できるノードがありません。Pending の Pod が増えます。'), ('VPC CNI のプレフィックス委任を有効にする', 'Pod の IP アドレスの不足に使う設定です。CPU の不足は解決しません。'), ('Pod の Liveness probe の猶予時間を延長する', '起動したコンテナの確認の設定です。まだノードに配置されていない Pod には影響しません。')], '「Insufficient cpu」は、ノードを自動で追加するしくみで解決します。')])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', 'canary・ログ・調査の機能で、障害の証拠と原因の候補を集めます'),
 ('xray', 'AWS X-Ray', '1 つのリクエストの中で、遅いサービスを見つけます'),
 ('health', 'AWS Health', '自社に影響する AWS の障害を確認します'),
 ('codepipeline', 'AWS CodePipeline', '失敗したアクションと、そのエラーの文を表示します'),
 ('codedeploy', 'AWS CodeDeploy', 'サーバーごとに、失敗したライフサイクルイベントを記録します'),
 ('cfn', 'AWS CloudFormation', '最初の失敗の理由を示し、ロールバックを続行します'),
 ('asg', 'Amazon EC2 Auto Scaling', '起動の失敗の理由を、アクティビティに記録します'),
 ('ecs', 'Amazon ECS・Amazon EKS', '停止理由・終了コード・Pod のイベントを示します')]
SOURCES = ['https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Troubleshoot.html|CloudWatch Synthetics：失敗した canary のトラブルシューティング',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-IncidentReports-Generate.html|CloudWatch investigations：インシデントレポートの生成',
 'https://docs.aws.amazon.com/incident-manager/latest/userguide/incident-manager-availability-change.html|Systems Manager Incident Manager：新規の受付の終了',
 'https://docs.aws.amazon.com/health/latest/ug/health-api.html|AWS Health：API とサポートプラン',
 'https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html|CodePipeline：別のアカウントのリソースを使うパイプライン',
 'https://docs.aws.amazon.com/codedeploy/latest/userguide/troubleshooting-deployments.html|CodeDeploy：EC2/オンプレミスのデプロイのトラブルシューティング',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/troubleshooting.html|CloudFormation：トラブルシューティング',
 'https://docs.aws.amazon.com/autoscaling/ec2/userguide/key-policy-requirements-EBS-encryption.html|EC2 Auto Scaling：暗号化したボリュームの KMS キーポリシー',
 'https://docs.aws.amazon.com/AmazonECS/latest/developerguide/stopped-task-errors.html|Amazon ECS：停止したタスクのエラー']
