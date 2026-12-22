# -*- coding: utf-8 -*-
"""DOP-C02 分野5 その3（タスク 5.3：システムとアプリの失敗の調査）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-5c', task='5.3', title='失敗の原因調査', part_title='分野5 その3', task_ja='システムとアプリケーションの失敗を調べ、原因を取り除く',
 hero=('最初の失敗を探し、', '元の原因を直す'), hero_sub='Amazon CloudWatch・AWS X-Ray・AWS Health・AWS CodePipeline・AWS CodeDeploy・AWS CloudFormation・Amazon ECS・Amazon EKS',
 intro='変更は、小さく広げ、戻せるようになりました。それでも、失敗はなくなりません。みなと商店グループでは、障害の復旧までの時間の 7 割が「原因を探す時間」です。このデッキでは、切り分けの順番、根本原因の分析、そしてパイプライン、CodeDeploy、CloudFormation、Auto Scaling、ECS と EKS の失敗の読み方を扱います。',
 how_title='調べる順番は、|どこ・何・なぜ|',
 how=[('1. どこで', 'blue', 'synthetics:外から|利用者の側 -> health:AWS か|自分か', ['利用者に影響があるかを、先に確かめます。', 'AWS の側か、自分の側かを分けます。', '直前の変更を、並べて見ます。']),
      ('2. 何が', 'purple', 'xray:トレース|遅い所 -> logs:ログ|最初の失敗', ['1 つの要求で、どこが失敗したかを見ます。', 'いちばん最初の失敗の文を探します。', '後ろの失敗は、結果のことが多いです。']),
      ('3. なぜ', 'green', 'ci-search:なぜを重ねる|5 回 -> ci-check:直す|テストも', ['「人の間違い」で止めずに、理由を重ねます。', '直したことを、テストで守ります。', '同じ失敗の数を、毎月数えます。'])],
 how_note='失敗の文を読む場所は、サービスごとに決まっています。CloudFormation はスタックのイベント、CodeDeploy はライフサイクルイベントのログ、Auto Scaling はアクティビティ、ECS は停止の理由、EKS は Pod のイベントです。',
 goal='原因を探す時間、58 分から 9 分', back='7 の間違いを直した構成',
 zones=[('切り分ける', 'blue', 1, ['①synthetics:Synthetics|外から確かめる', '①health:AWS Health|AWS の側か', '②cloudwatch:CloudWatch|調査と報告']),
        ('公開の失敗', 'purple', 1, ['③codepipeline:CodePipeline|権限と経路', '④codedeploy:CodeDeploy|どの段か', '⑤cfn:CloudFormation|最初の失敗']),
        ('動かす所の失敗', 'green', 1, ['⑥asg:Auto Scaling|増えない理由', '⑦ecs:ECS|止まった理由', '⑦eks:EKS|待つ理由'])],
 links=['a>d', 'b>e', 'c>f', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループの原因調査の全体図です。左から、切り分け、公開の失敗、動かす所の失敗です。番号は、このあとのケースの番号と同じです。',
 closing=('失敗の文を、', '最後まで読む'),
 rules=[('最初の失敗を探す', '一覧の一番上は、結果であることが多い'), ('やり直す前に、記録を残す', '消えた台や止まったタスクからは、もう調べられない'), ('直したら、同じ失敗を防ぐ検査を足す', '次の人が、同じ所で止まらないようにする')],
 next='次は「分野6 その1・ID とアクセス管理」（タスク 6.1）',
 terms={'根本原因分析': '表に出た問題ではなく、元の理由を見つける分析', '切り分け': '原因のある範囲を、順にせまくしていく調べ方', 'ライフサイクルイベント': 'CodeDeploy が、1 台ごとに順に行う段', 'スケーリングアクティビティ': 'Auto Scaling が台を増減した記録と、その成否', '停止コード': 'ECS のタスクが止まった種類を示す値', '終了コード': 'コンテナの中のプログラムが終わるときに返す番号', 'OpsItem': 'Systems Manager OpsCenter で管理する、運用の 1 件の問題', 'ロールバック失敗': 'CloudFormation が、元の状態に戻すことにも失敗した状態', 'ブレークポイント': 'CodeBuild のビルドを途中で止め、中に入って調べる機能', 'HAR ファイル': '画面を開いたときの、通信の記録を残したファイル'})
CASES = [
dict(skill='5.3.K2 5.3.K1 5.3.1', wrong='自分の画面で開いて確かめる', right='3 つの向きから切り分ける',
 need='「つながらない」と言われたとき、どこの問題かを、数分で絞りたい',
 L=[('users', '「開けない」', ''), ('ci-check', '社内では開く', ''), ('ci-warn', '様子を見る', '')], Lc=['52 分後に気付く', '原因は公開した設定'],
 R=[('synthetics', '① 外から', ''), ('health', 'AWS の側', ''), ('codepipeline', '直前の変更', '')], Rc=['4 分で範囲を特定', '画面の写しが残る'],
 prob='「会計の画面が開かない」という問い合わせに、社内では開くので様子を見たが、52 分後に、公開した設定が原因と分かった',
 key='「デプロイの後、利用者の操作が失敗。証拠は？」→ Synthetics canary の画面の写し・HAR・ログを見る',
 kw=('自分のアカウントのリソースが、AWS の障害の影響を受けているか', 'AWS Health（アカウントのイベント）', '公開の状況だけでは、自分への影響は分からない'),
 story='変更が原因の障害は、年 2 件まで減りました。その 1 件が、今日起きます。「会計の画面が開かない」という問い合わせです。社内で開くと、問題はありません。様子を見ることにして、52 分がたちました。社内の端末には、古いファイルが残っていたのです。',
 fig=dict(title='|3 つの問い|を、同時に確かめる',
  groups=[('n', '最初の 5 分', 1, 0, 3, 2)],
  nodes=dict(u=('users', '問い合わせ', '', 0, 1), a=('synthetics', '外から動くか', '操作のとおり', 1, 0), b=('health', 'AWS の側か', '自分への影響', 1, 1), c=('codepipeline', '何を変えたか', '直前の 2 時間', 1, 2), a1=('ci-file', '画面の写し', 'HAR も', 2, 0), b1=('ci-check', '影響なし', '', 2, 1), c1=('ci-list', '14 時 02 分', '設定の公開', 2, 2), x=('ci-search', '会計のファイルが 404', '', 3, 0), y=('cloudfront', '古い参照', '', 3, 1), z=('ci-loop', '公開を戻す', '', 3, 2), r=('ci-check', '3 分で回復', '', 4, 2), t=('synthetics', '公開の後に確認', '次から', 4, 0)),
  edges=[('u', 'a', None, ''), ('u', 'b', 1, ''), ('u', 'c', None, ''), ('a', 'a1', 2, ''), ('b', 'b1', None, ''), ('c', 'c1', 3, ''), ('a1', 'x', None, ''), ('c1', 'z', 4, ''), ('z', 'r', None, ''), ('x', 't', 5, ''), ('x', 'y', None, '')],
  steps=['外から動くか、AWS の側か、何を変えたかを、同時に見ます。', 'canary の失敗の写しで、足りないファイルが分かります。', '始まりの時刻と、直前の公開を重ねます。', '疑わしい変更は、原因が分かる前でも戻します。まず、回復を急ぎます。', '次からは、公開の後に canary が確かめ、失敗したら自動で戻します。']),
 code=dict(title='|失敗した回の証拠|を集める', sec='AWS CLI ・ CloudWatch Synthetics と AWS Health', cap='canary の失敗の理由と、自分への影響を調べるもの', lang='bash',
  src='''# 1. 失敗した回と、その理由
aws synthetics get-canary-runs --name checkout-flow \\
  --max-results 5 \\
  --query 'CanaryRuns[?Status.State==`FAILED`].{
     at: Timeline.Started, why: Status.StateReason,
     files: ArtifactS3Location}'

# 2. 画面の写し・HAR・ログを手元に写す
aws s3 cp --recursive "s3://$FILES" ./evidence/

# 3. 自分に影響する、続いている障害があるか
aws health describe-events --region us-east-1 \\
  --filter 'eventTypeCategories=issue,eventStatusCodes=open'

# 4. 直前に変わった設定
aws cloudtrail lookup-events --start-time "$FROM" \\
  --lookup-attributes \\
    AttributeKey=EventSource,AttributeValue=cloudfront.amazonaws.com''', marks=[(5, 'StateReason', '時間切れか、要素が見つからないのかが分かります。'), (9, 'evidence', '画面の写しで、利用者に見えたものを確かめます。'), (12, 'health', 'この API は、ビジネス以上のサポート契約が必要です。画面は、だれでも使えます。')]),
 table=dict(title='「失敗している」を、|見え方|で切り分ける', cols=['見え方', '疑う場所', '見るもの'], rows=[('外だけ失敗、中は動く', 'DNS・証明書・CDN・WAF', 'canary・CloudFront のログ'), ('1 つの AZ だけ失敗', 'AZ の障害・配置の偏り', 'AZ ごとの数値・Health'), ('公開の直後から失敗', '変更したもの', 'パイプラインの履歴・Config'), ('だんだん悪くなる', '容量・メモリ・接続の数', '長い期間のグラフ'), ('決まった時刻に失敗', '予定の処理・期限切れ', '予定の一覧・証明書')], hi=0),
 quiz=[('新しい版の公開の後、CloudWatch Synthetics の canary が失敗し始めた。画面のどの部分が、なぜ動かないかを、すばやく知りたい。どうするか。',
  [('失敗した回の画面の写し、HAR ファイル、ログを確かめる', '利用者の見え方と、失敗した通信が分かります。'), ('EC2 の CPU の使用率を見る', '画面の、どこが失敗したかは分かりません。'), ('canary の間隔を、1 分から 1 時間に延ばす', '気付くのが、遅くなるだけです。'), ('canary を消して、作り直す', '失敗の証拠を、使わないことになります。')]),
  ('RDS の応答が、急に悪くなった。自分の変更はない。AWS の障害が、自分の DB に影響しているかを、いちばん早く確かめる方法はどれか。',
  [('AWS Health Dashboard の、自分のアカウントのイベントを見る', '影響を受けている自分のリソースが、示されます。'), ('DB を別のリージョンに移す', '原因が分かる前の、大きな変更です。'), ('AWS Config の履歴を見る', '自分の側の設定の変化で、AWS の障害は出ません。'), ('CloudTrail で、DescribeDBInstances を探す', '呼び出しの記録で、障害の情報ではありません。')])]),

dict(skill='5.3.K3 5.3.K1 5.3.K2', wrong='「人の間違い」で終える', right='なぜを重ね、しくみを直す',
 need='同じ障害をくり返さないように、元の原因まで調べて、直したい',
 L=[('ci-file', '報告書', '「注意する」'), ('ci-loop', '3 回目', ''), ('ci-warn', '同じ原因', '')], Lc=['2 週間かけて作成', '直した所は 0'],
 R=[('cloudwatch', '② 調査を記録', ''), ('ci-search', 'なぜを 5 回', ''), ('ssm', '直す仕事に', '')], Rc=['報告は当日', '再発 0 件'],
 prob='DB の接続があふれる障害が 3 回起き、報告書は毎回「設定を注意して確認する」で終わり、しくみは変わっていなかった',
 key='「数値・ログ・変更をまとめて、原因の候補を出す」→ CloudWatch investigations ＋ インシデントレポート',
 kw=('運用の問題を 1 か所で管理し、関係する情報と手順を付けたい', 'Systems Manager OpsCenter の OpsItem', 'Incident Manager は、新規の受付を終了（2025-11-07）'),
 story='どこの問題かは、すぐに分かるようになりました。次は「なぜ」です。過去の報告書を並べると、同じ「接続のあふれ」が 3 回ありました。3 回とも、最後の行は「今後は注意して確認する」です。読んだ人は、みな注意していました。それでも、4 回目が起きます。',
 fig=dict(title='|なぜを重ねて|、しくみに届く',
  groups=[('n', '調べる', 0, 0, 1, 2), ('n', 'なぜを重ねる', 2, 0, 3, 2)],
  nodes=dict(a=('cloudwatch', 'アラーム', '決済の失敗', 0, 0), i=('cloudwatch', '調査', '候補を出す', 1, 1), x=('xray', 'トレース', 'DB の待ち 9 秒', 0, 1), l=('logs', 'ログの型', '接続が多すぎる', 0, 2), w1=('ci-chat', '1. 接続が一杯', '', 2, 0), w2=('ci-chat', '2. 関数が急に増えた', '', 2, 1), w3=('ci-chat', '3. 再試行が重なった', '', 2, 2), w4=('ci-chat', '4. 待ち時間が同じ', '', 3, 2), w5=('ci-warn', '5. ひな形の値', '元の原因', 3, 1), t=('ssm', 'OpsItem', '担当と期限', 4, 1), f=('ci-branch', 'ひな形を直す', '', 4, 0), k=('fis', '同じ失敗を試す', '', 4, 2), r=('ci-doc', '報告書', '時刻つき', 3, 0)),
  edges=[('a', 'i', None, ''), ('x', 'i', 1, ''), ('l', 'i', None, ''), ('i', 'w2', None, ''), ('w1', 'w2', 2, ''), ('w2', 'w3', None, ''), ('w3', 'w4', 3, ''), ('w4', 'w5', None, ''), ('w5', 'r', None, ''), ('w5', 't', 4, ''), ('t', 'f', None, ''), ('t', 'k', 5, '')],
  steps=['数値・トレース・ログを、同じ時刻で並べます。候補は調査の機能が出し、人が確かめます。', '接続が一杯になったのは、関数が急に増えたからでした。', '増えたのは、全部の関数が同じ間隔で再試行したからです。', 'その値は、ひな形に書かれていました。ここを直せば、全部の関数が直ります。', '同じ失敗をわざと起こし、直ったことを確かめます。']),
 code=dict(title='|多い失敗と、始まり|を調べる', sec='CloudWatch Logs Insights ・ 3 つの問い合わせ', cap='失敗の型、始まった時刻、1 つの要求の流れを出すもの', lang='sql',
  src='''# 1. どの型の失敗が多いか
filter level = "ERROR"
| pattern @message
| sort @sampleCount desc
| limit 10

# 2. いつ、どの版から始まったか
filter @message like /too many connections/
| stats count(*) as n, min(@timestamp) as first
    by bin(1m), version
| sort first asc
| limit 20

# 3. 1 つの要求を、最初から最後まで
filter traceId = "1-6948a1f0-4d2c9b7e0a13"
| fields @timestamp, service, level, msg, waitMs
| sort @timestamp asc''', marks=[(3, 'pattern', '似た文を 1 つの型にまとめます。数万行を、数行で見られます。'), (10, 'version', '版ごとに分けると、公開との関係が見えます。'), (15, 'traceId', 'X-Ray の遅い要求の番号で、全部のサービスのログを並べます。')]),
 table=dict(title='なぜを重ね、|直す所|を変える', cols=['なぜ', '答え', 'ここで止めると'], rows=[('1. なぜ失敗したか', 'DB の接続が一杯だった', '接続の上限を上げるだけ'), ('2. なぜ一杯に', '関数が 60 倍に増えた', '関数の数をしぼるだけ'), ('3. なぜ増えた', '同じ間隔の再試行が重なった', '1 つの関数だけを直す'), ('4. なぜ同じ間隔', 'ひな形の値を使っていた', '「注意する」と書く'), ('5. なぜ気付かない', 'ひな形の検査がなかった', 'ひな形と検査を直す')], hi=4),
 quiz=[('障害の後、関係するメトリクス、ログ、変更のイベントを集め、原因の候補と時刻の順の記録を、すばやく作りたい。運用の手間は少なくしたい。どうするか。',
  [('CloudWatch investigations で調査を始め、結果からインシデントレポートを作る', '関係する信号と変更を集め、時刻つきの報告にできます。'), ('全部のログを S3 に写し、表計算で調べる', '時間がかかり、数値や変更と並べにくいです。'), ('Trusted Advisor の結果をまとめる', '改善の候補で、障害の経過は分かりません。'), ('アラームの数を増やす', '起きた障害の原因は、分かりません。')]),
  ('X-Ray のサービスマップで、注文のサービスの応答が遅い。注文から呼ぶ DynamoDB は 8 ミリ秒、外部の配送 API は 9 秒だった。次に行うことはどれか。',
  [('配送 API の呼び出しに、短い待ち時間とサーキットブレーカーを入れ、注文と切り離す', '遅い所は外部です。待ち続けない作りに直します。'), ('DynamoDB の容量を増やす', '8 ミリ秒で、遅くありません。'), ('注文の台数を 2 倍にする', '待つ時間は、変わりません。'), ('X-Ray の取る割合を下げる', '調べにくくなるだけです。')])]),

dict(skill='5.3.1', wrong='失敗したら再実行する', right='失敗の段と、権限の境目を見る',
 need='パイプラインの失敗を、何度もやり直さずに、理由を見つけて直したい',
 L=[('codepipeline', '失敗', ''), ('ci-loop', '再実行 11 回', ''), ('ci-warn', '同じ失敗', '')], Lc=['半日止まる', '文は読んでいない'],
 R=[('ci-search', '③ 失敗の段', ''), ('iam', '3 つの許可', ''), ('codebuild', '中に入る', '')], Rc=['12 分で解決', '同じ種類は検査'],
 prob='本番のアカウントへの公開が「Access Denied」で失敗し、11 回やり直した。原因は、成果物の KMS キーの許可だった',
 key='「別アカウントへの公開で Access Denied」→ 引き受ける役割・S3 のバケットポリシー・KMS のキーポリシー',
 kw=('ビルドの中の状態を、止めて調べたい', 'CodeBuild のブレークポイントと Session Manager', '別のアカウントには、カスタマーマネージドキーが必要'),
 story='なぜを重ねる習慣は、公開の失敗にも役立ちました。新しい倉庫のアカウントに、初めて公開する日です。パイプラインは「Access Denied」で止まります。「もう 1 回」を 11 回くり返しました。毎回、同じ場所で、同じ理由で止まっていました。',
 fig=dict(title='|3 つの許可|が、全部そろって通る',
  groups=[('acct', '開発のアカウント', 0, 0, 2, 2), ('acct2', '倉庫のアカウント', 3, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', '失敗の段', 0, 1), b=('codebuild', 'ビルド', '成功', 0, 0), l=('logs', '失敗の文', '全文', 0, 2), s=('s3', '成果物', 'バケットポリシー', 1, 1), k=('kms', 'キー', 'キーポリシー', 2, 1), a=('ci-check', '2. 読める', '', 1, 0), c=('ci-warn', '3. 復号できない', '', 2, 0), t=('cloudtrail', '断られた操作', 'kms:Decrypt', 2, 2), r=('role', '1. 引き受ける役割', '', 3, 1), d=('cfn', '公開', '', 4, 1), g=('role', '公開の役割', 'PassRole', 4, 0), v=('ci-check', '先に確かめる', '試験の段', 3, 2)),
  edges=[('b', 'p', None, ''), ('p', 'l', 1, ''), ('p', 's', None, ''), ('s', 'a', None, ''), ('s', 'k', 2, ''), ('k', 'c', None, 'bad'), ('k', 't', 3, ''), ('k', 'r', 4, ''), ('r', 'd', 5, ''), ('d', 'g', None, '')],
  steps=['まず、失敗した段の文を、最後まで読みます。', '倉庫の役割が、成果物のバケットを読めるかを見ます。', 'CloudTrail で、断られた操作を探します。kms:Decrypt でした。', 'キーポリシーで、倉庫の役割に復号を許可します。', '役割は、公開の役割を渡す許可（PassRole）も必要です。']),
 code=dict(title='|失敗の段と理由|を取り出す', sec='AWS CLI ・ CodePipeline と CodeBuild', cap='失敗した動作の文を出し、必要ならビルドの中に入るもの', lang='bash',
  src='''# 1. 失敗した動作と、その文
aws codepipeline list-action-executions \\
  --pipeline-name depot --max-results 20 \\
  --query 'actionExecutionDetails[?status==`Failed`].{
     stage: stageName, action: actionName,
     why: output.executionResult.externalExecutionSummary}'

# 2. ビルドの、失敗した段と理由
aws codebuild batch-get-builds --ids "$BUILD_ID" \\
  --query 'builds[0].phases[?phaseStatus==`FAILED`].
     [phaseType, contexts[0].message]' --output text

# 3. 止めて、中に入って調べる
#    （buildspec に codebuild-breakpoint と書いておく）
aws codebuild start-build --project-name depot \\
  --debug-session-enabled
aws codebuild batch-get-builds --ids "$NEW_BUILD_ID" \\
  --query 'builds[0].debugSession.sessionTarget' ''', marks=[(6, 'Summary', '赤い印だけでなく、相手のサービスが返した文を読みます。'), (11, 'message', 'どの命令が、どの終了コードで失敗したかが出ます。'), (14, 'breakpoint', 'ここで止まり、Session Manager で中に入れます。調べ終えたら codebuild-resume で続けます。')]),
 table=dict(title='パイプラインの失敗を、|出る文|で引く', cols=['出る文・見え方', 'よくある理由', '直す所'], rows=[('Access Denied（別アカウント）', 'S3・KMS・役割のどれか', 'バケット・キー・信頼のポリシー'), ('Docker につながらない', '特権モードがない', 'CodeBuild の環境'), ('依存の取得で時間切れ', 'VPC の中で外に出られない', 'プライベートサブネットと NAT'), ('取得の段が始まらない', '接続が「保留中」', 'CodeConnections の承認'), ('YAML_FILE_ERROR', 'buildspec の形か場所', 'ファイルの名前と字下げ')], hi=0),
 quiz=[('CodePipeline が、別のアカウントの CloudFormation に公開する段で失敗する。成果物は、AWS マネージドキー（aws/s3）で暗号化している。相手の役割とバケットポリシーは正しい。どうするか。',
  [('カスタマーマネージドキーに変え、キーポリシーで相手の役割に使用を許可する', 'AWS マネージドキーのポリシーは変えられず、別のアカウントに許可できません。'), ('相手の役割に、管理者の権限を付ける', 'キーの側の許可がないので、まだ失敗します。'), ('パイプラインを、何度か再実行する', '同じ理由で失敗します。'), ('成果物のバケットを、公開にする', '復号の許可は変わらず、情報が漏れます。')]),
  ('CodeBuild を VPC につないだら、npm の取得が時間切れになった。つなぐ前は成功していた。サブネットはパブリックである。どうするか。',
  [('プライベートサブネットに変え、NAT ゲートウェイへのルートを付ける', 'ビルドには公開の IP が付かないので、NAT が必要です。'), ('ビルドのタイムアウトを、8 時間にする', '経路がないので、待っても取れません。'), ('特権モードを有効にする', 'Docker のための設定で、通信とは関係しません。'), ('パブリックサブネットを増やす', '公開の IP が付かないので、同じです。')])]),

dict(skill='5.3.1', wrong='最後の文だけを読む', right='台ごとの失敗した段を読む',
 need='CodeDeploy の失敗が、どの台の、どの段で起きたかを知り、正しい所を直したい',
 L=[('codedeploy', '「台が足りない」', ''), ('ec2', '台を増やす', ''), ('ci-warn', 'また失敗', '')], Lc=['新しい版を 6 回修正', '原因は前の版'],
 R=[('ci-list', '④ 段の一覧', ''), ('ci-file', 'スクリプトのログ', ''), ('ci-check', '正しい所を直す', '')], Rc=['9 分で特定', '前の版の問題も直る'],
 prob='「失敗した台が多すぎる」という文を見て新しい版を 6 回直したが、止まっていたのは、前の版の停止のスクリプトだった',
 key='「ApplicationStop で失敗」→ 前の版のスクリプトの問題。無視する指定で通し、次の版で直す',
 kw=('CodeDeploy の失敗の理由を知りたい', 'ライフサイクルイベントの状態と、スクリプトのログ', '全部の段が Skipped なら、エージェントか権限'),
 story='パイプラインの失敗は、文を読めば直せるようになりました。店舗の古いサーバーへの公開が、また失敗します。文には「失敗した台が多すぎるか、正常な台が少なすぎます」とあります。新しい版を 6 回直しました。しかし、新しい版は、一度も動いていませんでした。',
 fig=dict(title='|段の順番|と、使われる版',
  groups=[('n', '1 台の中の段', 1, 0, 3, 2)],
  nodes=dict(d=('codedeploy', '公開', '失敗', 0, 1), a=('ec2', 'エージェント', '動いているか', 0, 0), s1=('ci-warn', '停止', '前の版を使う', 1, 0), s2=('ci-file', '取得', '新しい版', 1, 1), s3=('ci-tool', '入れる前', '', 1, 2), s4=('ci-file', '置く', '同じ名前に注意', 2, 2), s5=('ci-tool', '入れた後', '', 2, 1), s6=('ci-check', '開始', '時間切れに注意', 2, 0), s7=('ci-search', '確認', '応答を見る', 3, 0), l=('logs', 'スクリプトのログ', '', 3, 1), g=('ci-loop', '前の版に戻す', '', 3, 2), i=('ci-list', '台ごとの結果', '', 0, 2), c=('cloudwatch', '集めて残す', '', 4, 1), n=('alb', '受け付けを再開', '', 4, 0)),
  edges=[('a', 'd', None, ''), ('d', 'i', 1, ''), ('d', 's1', None, ''), ('s1', 's2', 2, 'bad'), ('s2', 's3', None, ''), ('s3', 's4', 3, ''), ('s4', 's5', None, ''), ('s5', 's6', None, ''), ('s6', 's7', 4, ''), ('s7', 'n', None, ''), ('s7', 'l', None, ''), ('l', 'c', 5, '')],
  steps=['全体の文ではなく、1 台ずつの結果を開きます。', '「停止」は、前に成功した版のスクリプトを使います。新しい版では直せません。', '「置く」は、CodeDeploy が置いていない同じ名前のファイルがあると失敗します。', '「確認」が失敗したときは、アプリの起動の問題です。', 'ログを CloudWatch に集め、台がなくなっても読めるようにします。']),
 code=dict(title='|失敗した台と段|を取り出す', sec='AWS CLI ・ AWS CodeDeploy', cap='失敗した段の文を出し、前の版の停止を飛ばすもの', lang='bash',
  src='''# 1. 失敗した台を探し、段ごとの結果を見る
for t in $(aws deploy list-deployment-targets \\
    --deployment-id "$D" --query 'targetIds[]' --output text \\
    --target-filters TargetStatus=Failed); do
  aws deploy get-deployment-target --deployment-id "$D" \\
    --target-id "$t" --query 'deploymentTarget.instanceTarget.
      lifecycleEvents[?status==`Failed`].[lifecycleEventName,
      diagnostics.errorCode, diagnostics.logTail]'
done

# 2. 台の中で、全部のログを読む
less /var/log/aws/codedeploy-agent/codedeploy-agent.log
less /opt/codedeploy-agent/deployment-root/*/"$D"/logs/scripts.log

# 3. 前の版の停止の失敗を飛ばして、公開する
aws deploy create-deployment --application-name pos \\
  --deployment-group-name stores \\
  --s3-location bucket=minato-rel,key=pos-88.zip,bundleType=zip \\
  --ignore-application-stop-failures''', marks=[(8, 'logTail', 'スクリプトの出力の最後の部分です。足りなければ、台のログを読みます。'), (12, 'agent.log', '全部の段が飛ばされたときは、こちらを見ます。'), (19, 'ignore', '前の版の「停止」と、その前後の段の失敗を飛ばします。直した版が入れば、次からは不要です。')]),
 table=dict(title='CodeDeploy の失敗を、|段|で引く', cols=['見え方', 'よくある理由', '直し方'], rows=[('全部の段が Skipped', 'エージェントの停止・権限・通信', 'インスタンスの役割と経路'), ('ApplicationStop で失敗', '前の版のスクリプト', '失敗を無視する指定'), ('Install で「既にある」', '手で置いたファイル', 'file_exists_behavior を決める'), ('ApplicationStart で時間切れ', '前面で動き続ける', '後ろで起動し、出力を分ける'), ('AllowTraffic で失敗', 'ヘルスチェックが通らない', 'ターゲットグループの設定')], hi=1),
 quiz=[('EC2 への CodeDeploy の公開が、ApplicationStop で失敗する。新しい版のスクリプトを直しても、変わらない。どうするか。',
  [('ApplicationStop の失敗を無視する指定で公開し、直したスクリプトの入った版を入れる', 'この段は、前に成功した版のスクリプトを使います。'), ('台の数を増やす', '新しい台は動いても、今の台は失敗したままです。'), ('appspec.yml の名前を変える', '読めなくなり、別の失敗になります。'), ('公開の設定を AllAtOnce に変える', '同時に行う数が変わるだけで、段の失敗は残ります。')]),
  ('CodeDeploy の公開で、1 台だけ、全部のライフサイクルイベントが「Skipped」になり、時間切れで失敗した。最初に確かめるものはどれか。',
  [('その台の CodeDeploy エージェントの状態、インスタンスプロファイル、CodeDeploy と S3 への通信', '指示を受け取れていないときの見え方です。'), ('AfterInstall のスクリプト', 'そこまで、進んでいません。'), ('ターゲットグループの重み', '台の中の段が始まらない理由には、なりません。'), ('CloudFormation のドリフト', '公開の指示の受け取りとは、関係しません。')])]),

dict(skill='5.3.1 5.3.K3', wrong='一番上の失敗を直す', right='時刻の順で最初の失敗を直す',
 need='CloudFormation の失敗の理由を見つけ、戻れなくなったスタックも安全に直したい',
 L=[('cfn', '「取り消し」37 行', ''), ('ci-warn', '上から直す', ''), ('ci-warn', '戻すのも失敗', '')], Lc=['4 時間止まる', '更新も削除もできない'],
 R=[('ci-search', '⑤ 最初の失敗', ''), ('ci-loop', '戻す続き', ''), ('ci-check', '事前の検査', '')], Rc=['3 分で理由', 'データは無事'],
 prob='更新が失敗し、手で消したキューのせいで元に戻すことにも失敗して、スタックが 4 時間、何もできない状態になった',
 key='「UPDATE_ROLLBACK_FAILED」→ 理由を直してから ContinueUpdateRollback（直せない物だけ、飛ばす）',
 kw=('Resource creation cancelled という文が並ぶ', 'ほかのリソースの失敗の結果。最初の FAILED を探す', 'CREATE_FAILED のまま調べたいときは、ロールバックを止める指定'),
 story='公開の段も読めるようになりました。次の失敗は、スタックの更新です。画面には赤い行が 37 行並びます。上から順に直しても、また失敗しました。上の 36 行は「ほかが失敗したので、取り消した」という文だったのです。そのうえ、戻すことにも失敗します。',
 fig=dict(title='|古い順|に読み、戻す続きを行う',
  groups=[('sf', 'スタックの更新', 1, 0, 3, 2)],
  nodes=dict(u=('cfn', '更新', '14:02', 0, 1), e1=('ci-warn', '14:03 失敗', '役割の権限がない', 1, 1), e2=('ci-list', '14:03 取り消し', '36 行', 1, 0), r=('ci-loop', '14:04 戻す', '', 2, 1), q=('sqs', 'キューがない', '手で消した', 2, 2), f=('ci-warn', '戻せない', 'ROLLBACK_FAILED', 3, 1), m=('sqs', '同じ名前で作る', '', 3, 2), c=('cfn', '戻す続き', '', 4, 1), s=('ci-check', '正常な状態', '', 4, 0), v=('ci-check', '事前の検証', '次から', 0, 0), d=('ci-search', 'ドリフトの検出', '次から', 0, 2), n=('ci-doc', '飛ばす', '最後の手段', 4, 2)),
  edges=[('u', 'e1', 1, ''), ('e1', 'e2', None, ''), ('e1', 'r', 2, ''), ('r', 'q', None, 'bad'), ('r', 'f', 3, ''), ('q', 'm', None, ''), ('f', 'c', 4, ''), ('c', 's', 5, ''), ('v', 'u', None, ''), ('d', 'u', None, '')],
  steps=['時刻の順に見て、最初の FAILED を探します。', '本当の理由は、役割に権限が 1 つ足りないことでした。', '戻すときに、手で消されたキューが見つからず、失敗しました。', '同じ名前のキューを作ってから、戻す続きを行います。', '正常に戻ってから、権限を直して、もう一度更新します。']),
 code=dict(title='|最初の失敗|だけを出し、続きから戻す', sec='AWS CLI ・ AWS CloudFormation', cap='本当の理由を出し、止まったロールバックを進めるもの', lang='bash',
  src='''# 1. 古い順に、取り消し以外の失敗を出す
aws cloudformation describe-stack-events --stack-name orders \\
  --query 'reverse(StackEvents[?
     contains(ResourceStatus, `FAILED`) &&
     !contains(ResourceStatusReason, `cancelled`)]
     .[Timestamp, LogicalResourceId, ResourceStatusReason])' \\
  --output table

# 2. 理由を直してから、戻す続きを行う
aws cloudformation continue-update-rollback --stack-name orders

# 3. どうしても直せない物だけを、飛ばす（最後の手段）
aws cloudformation continue-update-rollback --stack-name orders \\
  --resources-to-skip OldQueue

# 4. 開発では、失敗した所で止めて調べる
aws cloudformation deploy --stack-name orders-dev \\
  --template-file orders.yaml --disable-rollback \\
  --capabilities CAPABILITY_IAM''', marks=[(5, 'cancelled', 'ほかの失敗に巻き込まれた行を除きます。'), (10, 'continue', '理由が残っていると、また失敗します。先に直します。'), (14, 'OldQueue', '飛ばした物は、実際とテンプレートが合わなくなります。後で必ず合わせます。')]),
 table=dict(title='スタックの状態と、|次の動き|', cols=['状態', '意味', '次の動き'], rows=[('ROLLBACK_COMPLETE', '最初の作成に失敗した', '理由を直し、消して作り直す'), ('UPDATE_ROLLBACK_COMPLETE', '前の状態に戻った', '理由を直して、もう一度更新'), ('UPDATE_ROLLBACK_FAILED', '戻すことにも失敗', '直して、戻す続きを行う'), ('DELETE_FAILED', '消せない物がある', '中身・参照・保護を外す'), ('UPDATE_FAILED', '止めて調べている', '直して続けるか、戻す')], hi=2),
 quiz=[('CloudFormation のスタックが UPDATE_ROLLBACK_FAILED になった。原因は、スタックの作った SQS キューが、手で消されていたことだった。データを失わずに、更新できる状態に戻したい。どうするか。',
  [('同じ名前のキューを作り、ContinueUpdateRollback を実行する', '戻す処理が続き、更新できる状態になります。'), ('スタックを消して、作り直す', 'DB などのデータを失うおそれがあります。'), ('もう一度、同じ更新を実行する', 'この状態では、更新できません。'), ('スタックのポリシーで、キューの更新を拒否する', '今の失敗は、直りません。')]),
  ('スタックの作成が失敗し、10 個のリソースに「Resource creation cancelled」と出ている。原因を見つけるには、どうするか。',
  [('時刻の順に並べ、最初に CREATE_FAILED になったリソースの理由を読む', '取り消しは、最初の失敗の結果です。'), ('10 個のリソースの設定を、順に直す', '結果の行なので、直す所がありません。'), ('タイムアウトを延ばして、もう一度作る', '同じ理由で、失敗します。'), ('別のリージョンで作る', '理由が分からないままです。')])]),

dict(skill='5.3.2 5.3.K1', wrong='最大の台数だけを上げる', right='アクティビティの理由を読む',
 need='台が増えないとき、その理由を見つけて、混雑の前に増やせるようにしたい',
 L=[('cloudwatch', 'CPU 94%', ''), ('asg', '最大 30 → 90', ''), ('ec2', '!1 台も増えない', '')], Lc=['セール中の 70 分', '失敗は 212 回'],
 R=[('ci-list', '⑥ 失敗の理由', ''), ('kms', 'キーの許可', ''), ('ci-check', '毎週の起動試験', '')], Rc=['理由は 2 分で判明', '当日の失敗 0 回'],
 prob='セール中に台が 1 台も増えず、最大の台数を 90 に上げても同じだった。新しい AMI の暗号化のキーを使う許可がなかった',
 key='「希望の台数は増えたが、台が起動してすぐ終了」→ スケーリングアクティビティの理由を見る（KMS・容量・上限）',
 kw=('カスタマーマネージドキーで暗号化した AMI の台が起動しない', 'サービスリンクロールに、キーの使用と許可の付与を許す', '容量が足りないなら、種類と AZ を増やす'),
 story='公開の失敗は、もう怖くありません。冬のセールの初日です。CPU は 94% なのに、台が増えません。担当は、最大の台数を 30 から 90 に上げました。それでも、1 台も増えません。Auto Scaling は、裏で 212 回起動に失敗していました。だれも、その記録を見ていませんでした。',
 fig=dict(title='|どこで止まったか|を、順に見る',
  groups=[('n', '台が増えるまで', 1, 0, 3, 2)],
  nodes=dict(m=('cloudwatch', '1. アラーム', '鳴ったか', 0, 1), p=('asg', '2. ポリシー', '希望は増えたか', 1, 1), a=('ci-list', '3. アクティビティ', '起動の成否', 2, 1), r1=('kms', 'キーの許可', '今回の理由', 2, 0), r2=('ec2', '容量・上限', 'ほかの理由', 2, 2), h=('alb', '4. ヘルスチェック', '残れたか', 3, 1), g=('role', 'サービスリンクロール', '許可を足す', 3, 0), f=('spot', '種類を増やす', '予約も', 3, 2), e=('eventbridge', '起動の失敗', 'すぐ通知', 4, 1), t=('ci-loop', '毎週 1 台増やす', '試験', 4, 0), q=('cloudwatch', '上限の 80%', '通知', 4, 2), s=('ci-warn', '止めた処理', 'Suspended', 1, 2), mx=('ci-list', '最大の台数', '', 1, 0)),
  edges=[('m', 'p', 1, ''), ('p', 'mx', None, ''), ('p', 's', None, ''), ('p', 'a', 2, ''), ('a', 'r1', 3, 'bad'), ('a', 'r2', None, ''), ('r1', 'g', 4, ''), ('r2', 'f', None, ''), ('a', 'h', None, ''), ('h', 'e', 5, ''), ('g', 't', None, ''), ('f', 'q', None, '')],
  steps=['アラームが鳴ったか、希望の台数が増えたかを見ます。', '希望は増えていたので、次に起動の記録を見ます。', '「キーを使えない」という理由で、起動してすぐ終了していました。', 'Auto Scaling の役割に、キーを使う許可を足します。', '起動の失敗はすぐに通知し、毎週 1 台増やして、動くことを確かめます。']),
 code=dict(title='|起動の失敗の理由|を数える', sec='AWS CLI ・ EC2 Auto Scaling と AWS KMS', cap='失敗の文を集め、キーの許可を足すもの', lang='bash',
  src='''# 1. 失敗した起動の理由
aws autoscaling describe-scaling-activities \\
  --auto-scaling-group-name checkout --max-items 100 \\
  --query 'Activities[?StatusCode==`Failed`||StatusCode==`Cancelled`]
     .[StartTime, StatusMessage]' --output text | sort -u

# 2. 起動してすぐ終わった台の理由
aws ec2 describe-instances --instance-ids "$ID" \\
  --query 'Reservations[].Instances[].StateReason.Message'

# 3. AMI のあるアカウントのキーを使えるようにする
aws kms create-grant --key-id "$KEY_ARN" \\
  --region ap-northeast-1 \\
  --grantee-principal "arn:aws:iam::111122223333:role/\\
aws-service-role/autoscaling.amazonaws.com/\\
AWSServiceRoleForAutoScaling" \\
  --operations Encrypt Decrypt ReEncryptFrom ReEncryptTo \\
    GenerateDataKey GenerateDataKeyWithoutPlaintext \\
    DescribeKey CreateGrant''', marks=[(5, 'StatusMessage', '容量・上限・権限・AMI のどれかが、文で分かります。'), (9, 'StateReason', 'Client.InternalError なら、多くはディスクの復号の失敗です。'), (16, 'AWSService', '台を起動するのは、このサービスリンクロールです。自分の権限ではありません。')]),
 table=dict(title='台が増えない理由を、|止まった所|で引く', cols=['止まった所', 'よくある理由', '直し方'], rows=[('アラームが鳴らない', '数値がない・期間が長い', '欠けたデータの扱いと期間'), ('希望が増えない', '最大の台数・止めた処理', '最大を上げ、処理を再開'), ('起動が失敗する', 'InsufficientInstanceCapacity', '種類・AZ を増やし、予約'), ('起動が失敗する', 'vCPU の上限', 'Service Quotas で引き上げ'), ('すぐ終了する', 'KMS・ヘルスチェック', '許可と、猶予期間')], hi=4),
 quiz=[('Auto Scaling グループの起動テンプレートを、別のアカウントのカスタマーマネージドキーで暗号化した AMI に変えた。台が起動してすぐに終了し、「Client.InternalError」と出る。どうするか。',
  [('キーポリシーと grant で、Auto Scaling のサービスリンクロールにキーの使用を許可する', '台を起動する役割が、ディスクを復号できるようになります。'), ('インスタンスプロファイルに、KMS の権限を付ける', '起動する前の復号には、使われません。'), ('インスタンスの種類を、大きくする', '容量の問題では、ありません。'), ('猶予期間を延ばす', '起動そのものが、失敗しています。')]),
  ('スケールアウトのとき、「InsufficientInstanceCapacity」が、1 つの AZ で時々出る。種類は m7i.large だけを使っている。どう直すか。',
  [('混合インスタンスポリシーで種類を増やし、AZ も 3 つにする', '選べる容量の組み合わせが増えます。'), ('Service Quotas で、vCPU の上限を上げる', '自分の上限ではなく、AWS の側の空きの問題です。'), ('スケーリングポリシーのクールダウンを、0 にする', '同じ失敗が、早くくり返されます。'), ('起動テンプレートの AMI を変える', '空きの容量は、変わりません。')])]),

dict(skill='5.3.2 5.3.K1', wrong='消えたコンテナを待つ', right='止まった理由を残して読む',
 need='コンテナがくり返し止まる理由を、消える前に集めて、正しく直したい',
 L=[('ecs', '止まる・始まる', ''), ('ci-loop', '9 時間', ''), ('ci-warn', '記録は 1 時間で消える', '')], Lc=['「不安定」で終わる', 'メモリは 512 MB'],
 R=[('eventbridge', '⑦ 理由を保存', ''), ('ci-list', '終了コード', ''), ('ci-check', '直す所', '')], Rc=['137 が 42 回', '翌日から 0 回'],
 prob='夜の間、在庫のタスクが 42 回止まっては始まっていたが、朝には止まったタスクの情報が消えていて、理由が分からなかった',
 key='「終了コード 137」→ メモリ不足（OutOfMemory）か強制の終了。タスクのメモリと使う量を見る',
 kw=('Pod が Pending のまま', 'Pod のイベントを見る（容量・ボリューム・taint・IP）', 'CrashLoopBackOff は、前のコンテナのログを見る'),
 story='台の増えない理由も、読めるようになりました。最後は、コンテナです。朝、在庫のサービスは動いています。ただ、記録を見ると、夜の間に 42 回も止まっていました。止まったタスクを開こうとすると、もうありません。コンテナは、理由も一緒に消えていくのです。',
 fig=dict(title='|消える前|に、理由を集める',
  groups=[('sf', 'ECS', 0, 0, 1, 2), ('n', '理由で分ける', 2, 0, 3, 2)],
  nodes=dict(t=('ecs', '止まったタスク', '1 時間で消える', 0, 1), l=('logs', 'アプリのログ', '', 0, 0), k=('eks', 'EKS の Pod', 'イベント', 0, 2), e=('eventbridge', '停止のイベント', '', 1, 1), s=('logs', '理由の保存', '90 日', 1, 0), c=('cloudwatch', 'Container Insights', 'メモリの山', 1, 2), a=('ci-warn', '137', 'メモリ不足', 2, 0), b=('ci-warn', '取得の失敗', 'ECR・通信', 2, 1), d=('ci-warn', '検査の失敗', '起動が遅い', 2, 2), a1=('ci-check', 'メモリを直す', '漏れも調べる', 3, 0), b1=('endpoint', '経路と役割', '', 3, 1), d1=('ci-check', '猶予の時間', '', 3, 2), z=('ci-list', '毎朝の集計', '', 4, 1), v=('ecr', 'タグでなく番号', '', 4, 2), g=('ci-loop', '自動で戻す', '公開の失敗', 4, 0)),
  edges=[('t', 'e', 1, ''), ('l', 's', None, ''), ('e', 's', None, ''), ('k', 'c', None, ''), ('e', 'b', 2, ''), ('e', 'a', None, ''), ('e', 'd', None, ''), ('a', 'a1', 3, ''), ('b', 'b1', None, ''), ('d', 'd1', 4, ''), ('b1', 'z', 5, ''), ('d1', 'v', None, ''), ('a1', 'g', None, '')],
  steps=['タスクが止まったイベントを受け、理由と終了コードを残します。', '理由を、種類で分けます。', '137 は、メモリ不足でした。数値の山と、増え続けていないかを見ます。', '起動が遅いなら、ヘルスチェックの猶予の時間を延ばします。', '毎朝、止まった数を理由ごとに数えます。動いていても、気付けます。']),
 code=dict(title='|止まった理由|を読む', sec='AWS CLI と kubectl ・ ECS と EKS', cap='ECS と EKS で、止まった理由と前のログを出すもの', lang='bash',
  src='''# ECS：止まったタスクの理由（約 1 時間のうちに）
T=$(aws ecs list-tasks --cluster prod --service-name stock \\
  --desired-status STOPPED --query 'taskArns' --output text)
aws ecs describe-tasks --cluster prod --tasks $T \\
  --query 'tasks[].{code: stopCode, why: stoppedReason,
     exit: containers[].exitCode, detail: containers[].reason}'

# ECS：サービスの側の出来事
aws ecs describe-services --cluster prod --services stock \\
  --query 'services[0].events[:5].message'

# EKS：Pod のイベントと、前のコンテナのログ
kubectl -n stock get pods
kubectl -n stock describe pod stock-7c9f | tail -20
kubectl -n stock logs stock-7c9f --previous --tail 50

# EKS：中に道具がなくても調べる
kubectl -n stock debug stock-7c9f -it --image busybox \\
  --target app''', marks=[(5, 'stoppedReason', 'ヘルスチェック、取得の失敗、主なコンテナの終了などが分かります。'), (6, 'exitCode', '0 は正常、1 はアプリのエラー、137 は強制の終了です。'), (15, 'previous', '今のコンテナではなく、落ちた前のコンテナのログを出します。')]),
 table=dict(title='コンテナの失敗を、|出る文|で引く', cols=['出る文', 'よくある理由', '直し方'], rows=[('OutOfMemory・137', 'メモリの上限を超えた', '上限を上げ、漏れを調べる'), ('CannotPullContainerError', 'ECR への経路・実行ロール・タグ', 'NAT かエンドポイント、権限'), ('ResourceInitializationError', 'シークレットを取れない', '実行ロールと、通信の経路'), ('CrashLoopBackOff', 'アプリが起動直後に落ちる', '前のログ・設定・依存'), ('Pending（Pod）', 'CPU・IP・ボリュームの不足', 'ノード・サブネット・AZ')], hi=0),
 quiz=[('プライベートサブネットの Fargate のタスクが「CannotPullContainerError … i/o timeout」で止まる。NAT ゲートウェイは使わない決まりである。どうするか。',
  [('ECR（api と dkr）と CloudWatch Logs のインターフェイスエンドポイント、S3 のゲートウェイエンドポイントを作る', 'イメージの層は S3 にあるので、S3 への経路も必要です。'), ('タスクロールに、ECR の権限を付ける', '取得に使うのは実行ロールで、今回は時間切れなので経路の問題です。'), ('タスクのメモリを増やす', 'コンテナは、まだ始まっていません。'), ('ECR のリポジトリを公開にする', '経路がないので、変わりません。')]),
  ('EKS の Pod が Pending のままである。イベントには「0/6 nodes are available: 6 Insufficient cpu」とある。ノードを自動で増やすしくみはない。どうするか。',
  [('Karpenter か EKS Auto Mode でノードを自動で増やし、Pod の requests が正しいかも確かめる', '置ける場所ができ、多すぎる要求も直せます。'), ('Horizontal Pod Autoscaler を入れる', 'Pod が増え、置けない Pod も増えます。'), ('Pod を消して、待つ', 'CPU の空きは、増えません。'), ('コンテナのイメージを小さくする', '取得は速くなりますが、CPU の要求は同じです。')])])]
SERVICES = [('cloudwatch', 'Amazon CloudWatch', '数値・ログ・調査・報告'), ('xray', 'AWS X-Ray', '1 つの要求の、遅い所'), ('health', 'AWS Health', 'AWS の側の障害と、自分への影響'), ('codepipeline', 'AWS CodePipeline', '失敗した段と、その文'), ('codedeploy', 'AWS CodeDeploy', '台ごとの、失敗した段'), ('cfn', 'AWS CloudFormation', '最初の失敗と、戻す続き'), ('asg', 'Amazon EC2 Auto Scaling', '起動の失敗の理由'), ('ecs', 'Amazon ECS・Amazon EKS', '止まった理由と終了コード')]
SOURCES = [D + x for x in ('AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Troubleshoot.html|CloudWatch Synthetics：失敗した canary の調査', 'AmazonCloudWatch/latest/monitoring/Investigations.html|CloudWatch investigations', 'AmazonCloudWatch/latest/monitoring/incident-report-5whys.html|CloudWatch：レポートでの 5 回のなぜ', 'systems-manager/latest/userguide/OpsCenter.html|Systems Manager：OpsCenter', 'codebuild/latest/userguide/session-manager.html|CodeBuild：止めて中を調べる', 'codedeploy/latest/userguide/troubleshooting-deployments.html|CodeDeploy：公開の失敗の調査', 'AWSCloudFormation/latest/UserGuide/troubleshooting.html|CloudFormation：失敗の調査', 'autoscaling/ec2/userguide/CHAP_Troubleshooting.html|Auto Scaling：失敗の調査', 'AmazonECS/latest/developerguide/stopped-task-errors.html|ECS：止まったタスクのエラー', 'eks/latest/userguide/troubleshooting.html|EKS：失敗の調査')]
