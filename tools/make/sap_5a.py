# -*- coding: utf-8 -*-
"""SAP-C03 分野5 その1（タスク 5.1：デプロイの基盤）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='sap-5a', task='5.1', title='デプロイの基盤', part_title='分野5 その1', task_ja='自動デプロイのための、インフラストラクチャの管理を設計する',
 hero=('手で作らず、', 'コードから作る'), hero_sub='AWS CloudFormation・AWS CDK・CloudFormation Hooks・AWS Config・Secrets Manager・StackSets',
 intro='みなと商店グループは、大阪への切り替えの訓練で、手で変えた設定が原因の失敗を何度も経験しました。このデッキでは、インフラストラクチャをコードで管理する方法、決まりをコードにして違反を止める方法、40 のアカウントに同じものを配る方法を扱います。',
 how_title='基盤は、|書く・止める・配る|の 3 つで管理する',
 how=[('1. 書く', 'blue', 'ci-code:コード|Git に置く -> cfn:スタック|まとめて作る', ['構成は、テンプレートか CDK で書きます。', '変える前に、変更セットで差を見ます。', '手での変更は、差として見つけます。']),
      ('2. 止める', 'purple', 'ci-check:作る前|Hooks -> config:作った後|Config', ['決まりをコードにして、作る前に調べます。', '作った後の違反は、Config が見つけます。', '組織で禁止することは、SCP で止めます。']),
      ('3. 配る', 'green', 'orgs:組織|OU ごと -> cfn:StackSets|40 アカウント', ['同じ構成は、StackSets で配ります。', '少しずつ配り、失敗したら止めます。', '新しいアカウントにも、自動で入ります。'])],
 how_note='「作る前に防ぐ」のは Hooks・CDK の検査・SCP、「作った後に見つけて直す」のは Config です。問題文の「作成を防ぐ」「検出して修復する」の言葉で見分けます。',
 goal='コードだけで作り、違反を止める', back='7 の間違いを直した構成',
 zones=[('開発', 'blue', 1, ['①git:テンプレート|Git が正本', '②cdk:CDK の部品|共通の構成', '⑤secrets:シークレット|参照だけ書く']),
        ('検査と配布', 'purple', 1, ['③ci-check:Hooks|作る前に止める', '⑥cfn:StackSets|OU へ配る', '⑦ci-branch:スタックの分割|影響を小さく']),
        ('40 のアカウント', 'green', 1, ['④config:Config|違いを見つけて直す', '⑥orgs:共通の基盤|自動で入る', '⑦cfn:業務のスタック|東京と大阪'])],
 links=['a>d', 'b>e', 'd>g', 'e>h', 'f>i'],
 goal_note='みなと商店グループのデプロイの基盤の完成図です。左から、開発、検査と配布、40 のアカウントです。番号は、このあとのケースの番号と同じです。',
 closing=('コードを正本にし、', '決まりもコードにする'),
 rules=[('Git にない変更をなくす', '変更セットで差を見て、手での変更は見つけて戻す'), ('作る前に止め、作った後も見張る', 'Hooks と SCP で防ぎ、Config で見つけて直す'), ('小さく分けて、少しずつ配る', 'StackSets の失敗の許容数と順番で、影響を抑える')],
 next='次は「分野5 その2・CI/CD とデプロイ」（タスク 5.2）',
 terms={'ドリフト': 'テンプレートの内容と、実際の設定に違いが出た状態', '変更セット': 'CloudFormation が、変える前に、何が作られ・変わり・消えるかを示すもの', 'Policy as Code': '守る決まりをコードで書き、自動で調べるやり方', 'コンストラクト': 'AWS CDK の部品。安全な既定の設定をまとめて使い回せる', 'アスペクト': 'AWS CDK で、すべての部品を順に調べたり変えたりするしくみ', '動的な参照': 'テンプレートに値を書かず、デプロイのときに Secrets Manager などから読む書き方', 'サービスマネージド': 'StackSets が、組織の信頼を使って必要なロールを自動で用意する方法'})
CASES = [
dict(skill='5.1.1', wrong='コンソールの変更を放っておく', right='変更セットで差を見て戻す',
 need='テンプレートと実際の設定をそろえ、デプロイで緊急の変更を壊さないようにしたい',
 L=[('cfn', 'テンプレート', '古い値'), ('users', '手での変更', '緊急対応'), ('ci-warn', '次のデプロイ', '')], Lc=['緊急の設定が消える', '誰が変えたか不明'],
 R=[('git', 'Git', '正本'), ('cfn', '① 変更セット', '実際との差も見る'), ('ci-check', 'デプロイ', '')], Rc=['3 つの状態を比べる', '違いに毎日気付く'],
 prob='障害の対応で手で広げた接続の上限が、翌週のデプロイで元に戻り、同じ障害がもう一度起きた',
 key='「手での変更・ドリフト」→ ドリフトを考慮した変更セットで差を見てから、テンプレートを直す',
 kw=('テンプレートと実際の設定の違いを見つけて直す', 'ドリフトの検出・ドリフトを考慮した変更セット', '通常の変更セットは、前のテンプレートとの差だけ'),
 story='データの保護と障害の試験が終わりました。ふり返りで、障害の多くが「手で変えた設定」に関係していると分かりました。緊急のときにコンソールで変えた値が、次のデプロイで黙って元に戻っていたのです。',
 fig=dict(title='|3 つの状態|を比べてから、変更する',
  groups=[('acct', '業務アカウント', 2, 0, 4, 2)],
  nodes=dict(g=('git', '新しいテンプレート', 'Git', 0, 1), p=('users', 'レビュー', 'プルリクエスト', 1, 1), c=('cfn', '変更セット', 'ドリフトを考慮', 2, 1), o=('ci-file', '前のテンプレート', '最後のデプロイ', 2, 0), r=('rds', '実際の設定', '上限 500', 3, 0), u=('users', '緊急の変更', 'コンソール', 4, 0), s=('cfn', 'スタック', '更新', 3, 1), k=('ci-check', '正常の確認', 'アラーム', 4, 1), d=('eventbridge', '毎日の検出', 'ドリフト', 3, 2), n=('sns', 'チームに通知', '', 4, 2)),
  edges=[('g', 'p', 1, ''), ('p', 'c', 2, ''), ('o', 'c', None, ''), ('u', 'r', None, 'bad'), ('c', 's', 3, ''), ('s', 'k', 4, ''), ('d', 'n', 5, '')],
  steps=['構成は Git のテンプレートだけで変えます。', '変更セットが、新しい・前の・実際の 3 つを比べます。手で変えた値も見えます。', '残したい値は、テンプレートに書き足してから実行します。', '更新中にアラームが鳴ったら、自動で前の状態に戻します。', '毎日ドリフトを調べ、手での変更をチームに知らせます。']),
 code=dict(title='|実際との差|まで見る、変更セットを作る', sec='AWS CloudFormation ・ AWS CLI', cap='手での変更も含めた差を調べてから、実行するもの', lang='bash',
  src='''# 1. ドリフトを考慮した変更セットを作る
aws cloudformation create-change-set \\
  --stack-name zaiko --change-set-name rel-0412 \\
  --deployment-mode REVERT_DRIFT \\
  --template-body file://zaiko.yaml \\
  --capabilities CAPABILITY_NAMED_IAM

# 2. 何が変わるかを見る
aws cloudformation describe-change-set \\
  --stack-name zaiko --change-set-name rel-0412 \\
  --query 'Changes[].ResourceChange.[Action,
    LogicalResourceId,Replacement,ResourceDriftStatus]' \\
  --output table

# 3. 問題がなければ実行する
aws cloudformation execute-change-set \\
  --stack-name zaiko --change-set-name rel-0412''', marks=[(4, 'REVERT_DRIFT', '実際の設定も比べ、テンプレートの値にそろえます。'), (12, 'Replacement', 'True のものは、作り直しになります。データベースなら特に注意します。'), (12, 'DriftStatus', '手で変えられたものが分かります。')]),
 table=dict(title='スタックの更新は、|守りたいこと|で設定する', cols=['守りたいこと', '使う機能'], rows=[('何が変わるかを先に見る', '変更セット'), ('手での変更を見落とさない', 'ドリフトを考慮した変更セット'), ('データベースを消さない', 'DeletionPolicy: Retain・スタックポリシー'), ('スタックを誤って消さない', '削除保護'), ('更新中の異常で戻す', 'ロールバックのトリガー（アラーム）'), ('手で作ったものを取り込む', 'リソースのインポート・IaC ジェネレーター')], hi=1),
 quiz=[('運用の担当者が、CloudFormation で作ったセキュリティグループを、緊急のためコンソールで変えた。次の更新で、この変更が黙って消えるのを防ぎ、差を確かめてから直したい。どうするか。',
  [('ドリフトを考慮した変更セットを作り、残す変更はテンプレートに書いてから実行する', '実際の設定との差が、実行の前に分かります。'), ('通常の変更セットだけを作る', '前のテンプレートとの差だけで、手での変更は表れません。'), ('スタックを消して、作り直す', '停止とデータの損失の危険があります。'), ('テンプレートの管理をやめ、コンソールで変え続ける', '同じ構成を作り直せなくなります。')]),
  ('スタックの更新が失敗し、状態が UPDATE_ROLLBACK_FAILED になった。原因は、スタックの外で削除された SQS のキューである。業務は動いている。どう直すか。',
  [('ロールバックの続行を実行し（戻せないものは飛ばす）、その後に実際の差を見てテンプレートを直す', 'スタックを操作できる状態に戻してから、足りないものをそろえます。'), ('スタックを消して、作り直す', '動いている業務のリソースも消えます。'), ('同じ更新を、もう一度実行する', 'この状態では、更新を受け付けません。'), ('24 時間待つ', '自動では直りません。')])]),

dict(skill='5.1.1', wrong='テンプレートを写して増やす', right='CDK の共通の部品にする',
 need='28 のチームが、安全な既定の設定を持つ同じ構成を、少ないコードで作れるようにしたい',
 L=[('ci-file', '900 行のテンプレート', ''), ('ci-file', '28 個の写し', ''), ('ci-warn', '直し漏れ', '')], Lc=['暗号化のない写しが残る', '1 つの直しに 3 週間'],
 R=[('cdk', '② 共通の部品', '版を付けて配る'), ('ci-code', 'チームの 20 行', ''), ('cfn', 'CloudFormation', '')], Rc=['直しは版を上げるだけ', '試験も書ける'],
 prob='キューの暗号化の直しを 28 のテンプレートに写したが、6 つに漏れがあり、監査で指摘された',
 key='「プログラミング言語・使い回し・試験」→ AWS CDK のコンストラクトを、パッケージで配る',
 kw=('使い慣れた言語で書き、共通の構成を使い回す', 'AWS CDK（コンストラクト）', '宣言型のままなら、CloudFormation のモジュール'),
 story='変更は、Git と変更セットを通るようになりました。テンプレートを使うチームが増え、最初に作った 900 行の写しが 28 個になりました。1 つの写しに問題が見つかるたびに、28 個を直す必要があり、漏れも起きています。',
 fig=dict(title='|安全な既定|を部品にして、版を付けて配る',
  groups=[('acct', '共通の基盤アカウント', 0, 0, 1, 2), ('acct', '開発チーム（28）', 2, 0, 4, 2)],
  nodes=dict(c=('cdk', '共通の部品', 'キュー・関数・監視', 0, 0), t=('ci-check', '部品の試験', 'テンプレートを検査', 0, 1), a=('codeartifact', 'CodeArtifact', '版 2.4.0', 1, 1), n=('ci-doc', '変更の記録', '', 1, 2), app=('ci-code', 'チームのコード', '20 行', 2, 1), g=('ci-warn', '検査', 'cdk-nag', 2, 2), s=('cdk', 'cdk synth', 'テンプレートに変換', 3, 1), d=('cdk', 'cdk diff', '差を見る', 3, 0), f=('cfn', 'スタック', '', 4, 1)),
  edges=[('c', 't', None, ''), ('t', 'a', 1, ''), ('a', 'app', 2, ''), ('app', 's', 3, ''), ('g', 's', None, ''), ('s', 'f', 4, ''), ('s', 'd', None, '')],
  steps=['共通の部品には、暗号化・再試行・アラームを最初から入れ、試験をしてから公開します。', 'チームは、版を指定して部品を使います。直しは、版を上げるだけです。', '変換のときに、決まりに反する設定を調べます。', '最後は CloudFormation がデプロイします。変更セットや自動の巻き戻しも使えます。']),
 code=dict(title='|共通のキューの部品|を作る', sec='AWS CDK ・ TypeScript', cap='暗号化・失敗の置き場・アラームを、いつも一緒に作るもの', lang='typescript',
  src='''export interface SafeQueueProps { maxReceive?: number }

export class SafeQueue extends Construct {
  readonly queue: sqs.Queue;
  constructor(scope: Construct, id: string, p: SafeQueueProps = {}) {
    super(scope, id);
    const dlq = new sqs.Queue(this, "Dlq", {
      enforceSSL: true, retentionPeriod: Duration.days(14) });
    this.queue = new sqs.Queue(this, "Queue", {
      encryption: sqs.QueueEncryption.KMS_MANAGED,
      enforceSSL: true,
      deadLetterQueue: { queue: dlq,
        maxReceiveCount: p.maxReceive ?? 5 },
    });
    dlq.metricApproximateNumberOfMessagesVisible()
      .createAlarm(this, "DlqAlarm",
        { threshold: 1, evaluationPeriods: 1 });
  }
}''', marks=[(8, 'enforceSSL', '暗号化されていない通信を拒否します。'), (12, 'deadLetterQueue', '失敗したメッセージの置き場を、忘れずに作ります。'), (16, 'createAlarm', '監視も部品に含めます。')]),
 table=dict(title='IaC の道具を、|書き方と使い回し|で選ぶ', cols=['道具', '書き方', '向く場面'], rows=[('CloudFormation', '宣言型（YAML・JSON）', '小さく、変化の少ない構成'), ('AWS CDK', 'TypeScript・Python・Java など', '条件やくり返し・共通の部品'), ('AWS SAM', '宣言型（短い書き方）', 'サーバーレスと手元の試験'), ('Terraform', '宣言型（HCL）', '複数のクラウド'), ('AWS CLI のスクリプト', '命令型', '1 回だけの作業。状態の管理なし')], hi=1),
 quiz=[('Python が得意な 15 の開発チームが、社内の決まりに合う VPC・ECS・監視の構成を、短いコードで作りたい。決まりが変わったら、各チームは版を上げるだけにしたい。どうするか。',
  [('AWS CDK で共通のコンストラクトを作り、CodeArtifact で版を付けて配る', '使い慣れた言語で使え、変更は版の更新で広がります。'), ('CloudFormation のテンプレートを、Wiki に載せる', '写しが増え、変更が届きません。'), ('AWS CLI のシェルスクリプトを配る', '差の管理や、失敗のときの巻き戻しがありません。'), ('完成した環境の AMI を配る', 'VPC や ECS の構成は、AMI に入りません。')]),
  ('CDK のコードで、部品の名前（ID）を分かりやすく変えたところ、cdk diff に「RDS のデータベースが作り直し」と出た。データを保ったまま名前を変えるには、どうするか。',
  [('CDK のリファクタリングの機能（スタックのリファクタリング）で、論理 ID だけを移す', '論理 ID が変わると別のものと見なされます。リファクタリングなら、作り直さずに移せます。'), ('そのままデプロイする', '新しい空のデータベースが作られ、元のものは消える可能性があります。'), ('データベースのインスタンスを大きくする', '論理 ID の問題とは関係がありません。'), ('cdk destroy の後に、デプロイする', '全部が消えます。')])]),

dict(skill='5.1.2', wrong='レビューで違反を見つける', right='作る前に Hooks で止める',
 need='暗号化のないデータベースや公開の設定を、どの道具から作っても、作る前に止めたい',
 L=[('users', '人のレビュー', '週 90 件'), ('ci-warn', '見落とし', ''), ('rds', '暗号化なし', '本番')], Lc=['後からは作り直し', '道具ごとに検査が違う'],
 R=[('ci-code', '決まりのコード', 'Guard'), ('ci-check', '③ Hooks', '作る前に検査'), ('rds', '正しいものだけ', '')], Rc=['CDK も SAM も対象', '理由を開発者に返す'],
 prob='暗号化のない RDS がレビューを通り、後から有効にできないため、作り直しに 2 晩かかった',
 key='「作成の前に検証して止める」→ CloudFormation Hooks（Guard・Lambda・管理された制御）',
 kw=('テンプレートの決まりを、作る前に強制する', 'CloudFormation Hooks', '作った後に見つけるのは AWS Config'),
 story='共通の部品で、多くの構成が安全になりました。しかし、部品を使わないチームもあります。人のレビューは週に 90 件あり、暗号化のない RDS を見落としました。RDS の暗号化は後から付けられず、作り直しになりました。',
 fig=dict(title='|手元・パイプライン・作る前|の 3 回調べる',
  groups=[('acct', '各アカウント', 2, 0, 4, 2)],
  nodes=dict(d=('ci-code', '開発者', 'CDK・YAML', 0, 1), n=('ci-check', '手元の検査', 'cdk-nag・cfn-lint', 0, 0), p=('codebuild', 'パイプライン', '同じ決まり', 1, 1), r=('s3', '決まりのファイル', 'Guard', 1, 0), c=('cfn', 'CloudFormation', '変更セット', 2, 1), h=('ci-check', 'Hooks', '作る前', 3, 1), ok=('rds', '作成', '暗号化あり', 4, 0), ng=('ci-warn', '中止', '理由を表示', 4, 2), scp=('orgs', 'SCP', '最後の守り', 3, 2)),
  edges=[('d', 'n', 1, ''), ('d', 'p', None, ''), ('p', 'c', 2, ''), ('c', 'h', 3, ''), ('h', 'ok', 4, ''), ('h', 'ng', None, 'bad'), ('r', 'p', None, '')],
  steps=['開発者は、手元で同じ決まりを試せます。早いほど、直しが簡単です。', 'パイプラインでも同じ決まりを調べます。', 'Hooks は、CloudFormation がリソースを作る直前に動きます。CDK や SAM から作っても通ります。', '違反があれば中止し、理由を返します。最初は警告のモードで始めます。CLI での直接の作成は、SCP で止めます。']),
 code=dict(title='|暗号化の決まり|を、コードで書く', sec='AWS CloudFormation Guard の規則と Hook', cap='暗号化と、公開の禁止を調べ、違反なら作成を止めるもの', lang='yaml',
  src='''# rules.guard（S3 に置く）
#  rule rds_safe when Resources.*[ Type ==
#      "AWS::RDS::DBInstance" ] {
#    ...Properties.StorageEncrypted == true
#      <<保管の暗号化が必要です>>
#    ...Properties.PubliclyAccessible != true
#  }
SafeHook:
  Type: AWS::CloudFormation::GuardHook
  Properties:
    Alias: Minato::Safe::Rds
    ExecutionRole: !GetAtt HookRole.Arn
    TargetOperations: [ RESOURCE, CHANGE_SET ]
    FailureMode: FAIL
    HookStatus: ENABLED
    LogBucket: !Ref HookLogs
    RuleLocation: { Uri: !Sub "s3://${Rules}/rules.guard" }
    StackFilters:
      FilteringCriteria: ALL
      StackNames: { Exclude: [ !Ref AWS::StackName ] }''', marks=[(13, 'CHANGE_SET', '変更セットを作った時点でも、違反が分かります。'), (14, 'FAIL', '違反なら中止します。最初は WARN で影響を調べます。'), (20, 'Exclude', 'この Hook 自身のスタックは除きます。直せなくなるのを防ぎます。')]),
 table=dict(title='決まりの守り方は、|時期と対象|で選ぶ', cols=['時期', '道具', '対象'], rows=[('書くとき', 'CDK のアスペクト・cdk-nag', 'CDK のコード'), ('作る前', 'CloudFormation Hooks', 'CloudFormation・CDK・SAM'), ('API の呼び出し', 'SCP・RCP', 'すべての作り方'), ('サービスの設定', '宣言型ポリシー', 'EC2 などの既定の設定'), ('作った後', 'AWS Config のルール', '既にあるもの全部')], hi=1),
 quiz=[('全アカウントで、暗号化のない EBS と RDS を CloudFormation で作ろうとしたとき、作成の前に止め、開発者に理由を示したい。CDK を使うチームもある。どうするか。',
  [('CloudFormation Hooks に決まりを登録し、StackSets で全アカウントに配る', 'CDK も CloudFormation を通るため、同じ検査が働きます。'), ('AWS Config のルールで調べる', '作った後に見つけるため、作成は防げません。'), ('CDK のアスペクトだけで調べる', 'CDK を使わないチームには、効きません。'), ('Trusted Advisor の結果を、毎週見る', '作った後の確認で、止めることはできません。')]),
  ('Hooks を「失敗」のモードで全アカウントに入れたところ、既存のスタックの小さな更新まで止まり、業務に影響した。どう進めるべきだったか。',
  [('まず警告のモードで入れ、違反の一覧を直してから、OU ごとに失敗のモードに変える', '影響を調べてから、少しずつ強制します。'), ('Hooks をやめ、レビューだけに戻す', '見落としが、また起こります。'), ('全員に、Hooks を無効にする権限を与える', '決まりが守られなくなります。'), ('違反するリソースを、すぐに消す', '動いている業務が止まります。')])]),

dict(skill='5.1.2', wrong='違反の一覧を手で直す', right='Config で見つけて自動で直す',
 need='既にある設定の違反と手での変更を見つけ、安全なものは自動で直したい',
 L=[('ci-list', '違反の一覧', '月 340 件'), ('users', '手で修正', '平均 19 日'), ('ci-warn', 'また同じ違反', '')], Lc=['公開のまま 19 日', '直しても戻る'],
 R=[('config', '④ Config のルール', '変更のたびに'), ('ssm', '自動の修復', '安全なもの'), ('ci-check', '平均 4 分', '')], Rc=['危ないものは承認の後', '記録が残る'],
 prob='検証用のセキュリティグループで SSH が全世界に公開され、直すまでの 19 日間に 11 万回の接続の試みがあった',
 key='「作った後の違反を検出し、自動で修復」→ Config のルール ＋ Systems Manager の修復',
 kw=('既にあるリソースの違反を、続けて調べて直す', 'AWS Config ＋ SSM Automation の修復', '防ぐのではなく、見つけて直す'),
 story='新しい構成は、作る前に止まるようになりました。けれども、Hooks より前に作ったものや、コンソールで変えられたものが残っています。月に 340 件の違反が見つかり、担当者が手で直すまでに平均 19 日かかっていました。',
 fig=dict(title='|危なさ|で、自動と承認を分ける',
  groups=[('sec', '監査アカウント', 3, 0, 4, 2), ('acct', '各アカウント', 0, 0, 2, 2)],
  nodes=dict(sg=('sg', '設定の変更', 'SSH を公開', 0, 1), c=('config', 'Config', 'ルールの評価', 1, 1), pk=('orgs', '適合パック', '組織で配る', 1, 0), a=('ssm', '自動の修復', '規則を消す', 2, 0), ap=('users', '承認の後', 'DB・IAM', 2, 2), ag=('config', 'アグリゲーター', '全体の一覧', 3, 1), h=('securityhub', 'Security Hub CSPM', '点数', 4, 1), e=('ci-list', '例外の台帳', '期限つき', 3, 2), t=('git', 'テンプレートを直す', '根本の直し', 3, 0)),
  edges=[('sg', 'c', 1, ''), ('pk', 'c', None, ''), ('c', 'a', 2, ''), ('c', 'ap', 3, ''), ('c', 'ag', 4, ''), ('ag', 'h', None, ''), ('a', 't', 5, 'dash')],
  steps=['設定が変わると、数分でルールが評価します。', '公開の SSH のように、直しても業務に影響しにくいものは、すぐに自動で直します。', 'データベースや権限の変更は、担当者が承認してから直します。', '結果は、監査アカウントに集めます。期限つきの例外も管理します。', '同じ違反がくり返すときは、元のテンプレートを直します。']),
 code=dict(title='|公開の SSH|を、自動で閉じる', sec='AWS Config ・ CloudFormation', cap='SSH の公開を見つけたら、SSM の手順で規則を消すもの', lang='yaml',
  src='''NoPublicSsh:
  Type: AWS::Config::ConfigRule
  Properties:
    ConfigRuleName: no-public-ssh
    Source: { Owner: AWS, SourceIdentifier: INCOMING_SSH_DISABLED }
    Scope:
      ComplianceResourceTypes: [ AWS::EC2::SecurityGroup ]
FixPublicSsh:
  Type: AWS::Config::RemediationConfiguration
  Properties:
    ConfigRuleName: !Ref NoPublicSsh
    TargetType: SSM_DOCUMENT
    TargetId: AWS-DisablePublicAccessForSecurityGroup
    Automatic: true
    MaximumAutomaticAttempts: 3
    RetryAttemptSeconds: 60
    Parameters:
      GroupId: { ResourceValue: { Value: RESOURCE_ID } }
      AutomationAssumeRole:
        StaticValue: { Values: [ !GetAtt FixRole.Arn ] }''', marks=[(5, 'INCOMING_SSH', 'AWS が用意したルールです。'), (14, 'Automatic: true', '人を待たずに直します。影響の大きいものは false にします。'), (18, 'RESOURCE_ID', '違反したセキュリティグループの ID が入ります。')]),
 table=dict(title='修復の方法は、|影響の大きさ|で分ける', cols=['違反', '直し方', '理由'], rows=[('SSH の公開', '自動', '直しても業務に影響しにくい'), ('S3 の公開', '自動（例外の台帳を除く）', '漏えいの危険が高い'), ('タグの不足', '通知し、7 日後に既定の値', '急がない'), ('暗号化のない RDS', '承認の後に作り直し', '停止を伴う'), ('広すぎる IAM の権限', '承認の後に置き換え', '業務が止まる可能性')], hi=0),
 quiz=[('80 のアカウントで、セキュリティグループの SSH の全世界への公開を見つけ、数分で自動で閉じたい。結果は、1 か所で見たい。どうするか。',
  [('Config のルールと SSM Automation の修復を組織に配り、アグリゲーターで集める', '変更のたびに評価され、修復と一覧がそろいます。'), ('CloudFormation Hooks だけを配る', 'コンソールでの変更や、既にあるものには効きません。'), ('GuardDuty の検出を、担当者がメールで受け取る', '攻撃の兆しの検出で、設定の自動の修復ではありません。'), ('SCP で、すべてのセキュリティグループの変更を禁止する', '業務の変更もできず、既にある公開も残ります。')]),
  ('Config の自動の修復で、公開の規則を消しても、毎晩 2 時に同じ違反が戻る。CloudTrail には、CloudFormation による変更が記録されている。どう直すか。',
  [('夜間のデプロイのテンプレートに公開の規則が書かれているため、テンプレートを直す', '正本が違反していると、修復のたびに戻ります。'), ('修復の回数の上限を増やす', '毎晩、同じことをくり返します。'), ('CloudTrail を止める', '記録がなくなるだけで、違反は続きます。'), ('Config のルールを外す', '公開の設定が残ります。')])]),

dict(skill='5.1.3', wrong='パスワードをコードに書く', right='参照だけを書く',
 need='テンプレートとパイプラインから秘密の値をなくし、定期的に自動で変えたい',
 L=[('git', 'リポジトリ', 'パスワード'), ('ci-warn', '履歴に残る', ''), ('users', '120 人が読める', '')], Lc=['消しても履歴に残る', '変えると全部が止まる'],
 R=[('secrets', '⑤ Secrets Manager', '自動の変更'), ('cfn', '参照だけ', ''), ('ecs', 'アプリ', '起動のときに読む')], Rc=['値は誰も見ない', '30 日ごとに変わる'],
 prob='公開の設定を誤ったリポジトリから、4 年前にコミットした本番のデータベースのパスワードが見つかった',
 key='「コードに秘密を書かない・自動で変える」→ Secrets Manager ＋ 動的な参照',
 kw=('データベースのパスワードを、自動で変えたい', 'AWS Secrets Manager', '変えない設定の値なら Parameter Store'),
 story='設定の違反は、すぐに直るようになりました。次は、コードの中身です。構成をすべて Git に置いたため、昔のテンプレートに書かれたパスワードも、履歴に残っていました。120 人が読める場所です。',
 fig=dict(title='値は|作るときも、使うときも|見せない',
  groups=[('acct', '業務アカウント', 1, 0, 4, 2)],
  nodes=dict(g=('git', 'テンプレート', '参照だけ', 0, 1), sc=('ci-search', '秘密の検査', 'コミットの前', 0, 0), c=('cfn', 'CloudFormation', '値を作らせる', 1, 1), s=('secrets', 'Secrets Manager', 'ランダムな値', 2, 1), k=('kms', 'KMS のキー', '', 2, 0), r=('ci-loop', '自動の変更', '30 日ごと', 2, 2), d=('aurora', 'Aurora', '', 3, 2), e=('ecs', 'アプリ', 'ロールで読む', 3, 1), p=('ssm', 'Parameter Store', '接続先・設定', 3, 0), t=('cloudtrail', '読んだ記録', '', 4, 1)),
  edges=[('sc', 'g', 1, ''), ('g', 'c', None, ''), ('c', 's', 2, ''), ('s', 'e', 3, ''), ('r', 'd', 4, ''), ('p', 'e', None, ''), ('e', 't', 5, '')],
  steps=['コミットの前とパイプラインで、秘密の値がないかを調べます。', 'パスワードは人が決めず、Secrets Manager がランダムに作ります。', 'アプリは、タスクのロールで起動のときに読みます。', '30 日ごとに、データベースとシークレットの両方を変えます。', '誰がいつ読んだかが、CloudTrail に残ります。']),
 code=dict(title='|値を書かずに|データベースを作る', sec='AWS CloudFormation', cap='パスワードを AWS に作らせ、アプリには参照だけを渡すもの', lang='yaml',
  src='''Db:
  Type: AWS::RDS::DBCluster
  Properties:
    Engine: aurora-postgresql
    MasterUsername: dbadmin
    ManageMasterUserPassword: true
    MasterUserSecret: { KmsKeyId: !Ref SecretKey }
    StorageEncrypted: true
Task:
  Type: AWS::ECS::TaskDefinition
  Properties:
    ExecutionRoleArn: !GetAtt ExecRole.Arn
    ContainerDefinitions:
      - Name: app
        Image: !Ref ImageUri
        Secrets:
          - Name: DB_SECRET
            ValueFrom: !GetAtt Db.MasterUserSecret.SecretArn
        Environment:
          - { Name: DB_HOST, Value: !GetAtt Db.Endpoint.Address }''', marks=[(6, 'ManageMaster', 'パスワードの作成と定期の変更を、RDS と Secrets Manager に任せます。'), (17, 'ValueFrom', '値ではなく、シークレットの ARN だけを書きます。'), (20, 'DB_HOST', '秘密でない値は、普通の環境変数で渡します。')]),
 table=dict(title='設定の値の置き場所を、|秘密か・変わるか|で選ぶ', cols=['値', '置き場所', '理由'], rows=[('データベースのパスワード', 'Secrets Manager', '自動で変えられる'), ('外の会社の API キー', 'Secrets Manager', '別のアカウント・リージョンにも置ける'), ('接続先・大きさの設定', 'Parameter Store（標準）', '無料で使える'), ('動作中に切り替える機能', 'AWS AppConfig', '少しずつ広げ、戻せる'), ('AWS への権限', 'IAM ロール', '長く使うキーを持たない')], hi=0),
 quiz=[('CloudFormation で作る RDS のパスワードを、テンプレートにもパラメータにも残さず、30 日ごとに自動で変えたい。どうするか。',
  [('ManageMasterUserPassword を有効にし、Secrets Manager に管理させる', '値は誰にも表示されず、変更も自動です。'), ('NoEcho のパラメータで、毎回入力する', '表示は隠れますが、人が値を知り、自動の変更もありません。'), ('Parameter Store の String に置く', '暗号化されず、自動の変更もありません。'), ('テンプレートを暗号化して、S3 に置く', '復号できる人が値を見られ、変更も手作業です。')]),
  ('シークレットの自動の変更を有効にした直後から、ECS のアプリの一部でデータベースの認証が失敗する。タスクは、起動のときだけシークレットを読んでいる。どう直すか。',
  [('認証に失敗したらシークレットを読み直すようにし、2 人の利用者を交互に変える方法も使う', '古い値を持つタスクが残るためです。交互なら、前の利用者もしばらく使えます。'), ('自動の変更を止める', '同じパスワードを使い続けることになります。'), ('タスクのメモリを増やす', '値が古いことは変わりません。'), ('パスワードを、イメージに入れる', '漏えいし、変更のたびに作り直しが必要です。')])]),

dict(skill='5.1.4', wrong='アカウントごとに手で配る', right='StackSets で OU に配る',
 need='監査のロールや監視の設定を、40 のアカウントと 2 つのリージョンに同じ形で配りたい',
 L=[('users', '手順書', '40 回'), ('ci-warn', '抜け', '7 アカウント'), ('ci-warn', '全部で失敗', '')], Lc=['新しいアカウントを忘れる', '間違いも一度に広がる'],
 R=[('orgs', '⑥ OU を指定', ''), ('cfn', 'StackSets', '5 つずつ'), ('ci-check', '自動で追加', '')], Rc=['失敗が 1 つで止まる', '外れたら自動で削除'],
 prob='全アカウントに一度に配ったログの設定に誤りがあり、40 のアカウントの監視が 2 時間止まった',
 key='「複数アカウント・複数リージョンに同じ構成」→ StackSets（サービスマネージド・自動デプロイ）',
 kw=('組織の全アカウントへ、同じスタックを配る', 'CloudFormation StackSets', '同時の数と、失敗の許容数を小さく始める'),
 story='秘密の値もなくなりました。監視の設定や監査のロールのように、全部のアカウントに要るものがあります。スクリプトで 40 のアカウントに一度に配ったところ、誤った設定も一度に広がり、監視が 2 時間止まりました。',
 fig=dict(title='|検証・少数・全体|の順に広げる',
  groups=[('acct2', '委任されたアカウント', 0, 0, 1, 2), ('acct', '組織の OU', 2, 0, 4, 2)],
  nodes=dict(g=('git', 'テンプレート', '', 0, 1), s=('cfn', 'StackSets', '配布の設定', 1, 1), d=('ci-list', '依存の順番', '先にロール', 1, 0), t=('ci-check', '検証の OU', '3 アカウント', 2, 0), p=('orgs', '本番の OU', '37 アカウント', 2, 1), n=('orgs', '新しいアカウント', '自動で入る', 2, 2), a=('ci-check', '東京', '先', 3, 1), b=('ci-check', '大阪', '後', 4, 1), x=('ci-warn', '失敗 1 つで中止', '', 3, 0), c=('cloudwatch', '結果の確認', '', 4, 0)),
  edges=[('g', 's', None, ''), ('s', 't', 1, ''), ('s', 'p', 2, ''), ('s', 'n', 4, ''), ('p', 'a', None, ''), ('a', 'b', 3, ''), ('x', 'a', None, 'dash')],
  steps=['最初は、検証の OU だけに配ります。', '本番の OU には、5 つずつ配ります。1 つでも失敗したら、残りを止めます。', 'リージョンは、東京が終わってから大阪に進みます。', 'OU に新しいアカウントが入ると、自動で配ります。外れたときの動きも決めておきます。']),
 code=dict(title='|少しずつ配る設定|を書く', sec='CloudFormation StackSets ・ YAML', cap='監視の設定を、OU の全アカウントと 2 つのリージョンに配るもの', lang='yaml',
  src='''BaselineMonitoring:
  Type: AWS::CloudFormation::StackSet
  Properties:
    StackSetName: baseline-monitoring
    PermissionModel: SERVICE_MANAGED
    CallAs: DELEGATED_ADMIN
    AutoDeployment:
      Enabled: true
      RetainStacksOnAccountRemoval: false
    ManagedExecution: { Active: true }
    Capabilities: [ CAPABILITY_NAMED_IAM ]
    TemplateURL: !Ref TemplateUrl
    StackInstancesGroup:
      - DeploymentTargets: { OrganizationalUnitIds: [ !Ref ProdOu ] }
        Regions: [ ap-northeast-1, ap-northeast-3 ]
    OperationPreferences:
      RegionConcurrencyType: SEQUENTIAL
      MaxConcurrentCount: 5
      FailureToleranceCount: 0''', marks=[(6, 'DELEGATED_ADMIN', '管理アカウントを使わずに配れます。'), (8, 'Enabled: true', '新しいアカウントにも、自動で配ります。'), (19, 'FailureTolerance', '1 つ失敗したら、残りには配りません。')]),
 table=dict(title='アカウントに配る方法を、|配るもの|で選ぶ', cols=['配るもの', '選ぶもの'], rows=[('共通の基盤（ロール・監視）', 'CloudFormation StackSets'), ('アカウントを作ったときの標準の構成', 'Control Tower のカスタマイズ（AFC・CfCT）'), ('チームが自分で選んで作る構成', 'AWS Service Catalog'), ('業務のアプリ', 'CodePipeline・CDK Pipelines'), ('禁止の決まり', 'SCP・宣言型ポリシー')], hi=0),
 quiz=[('組織の本番の OU の全アカウントに、IAM ロールと EventBridge の規則を配る。新しいアカウントにも自動で入れ、管理アカウントは使いたくない。どうするか。',
  [('委任された管理者のアカウントから、サービスマネージドの StackSets を OU に配り、自動デプロイを有効にする', 'ロールの準備も自動で、OU への出入りに合わせて配られます。'), ('各アカウントの担当者に、テンプレートを送る', '抜けや、版の違いが起こります。'), ('セルフマネージドの StackSets を使い、アカウントの一覧を手で直す', '各アカウントのロールの準備と、一覧の更新が必要です。'), ('AWS RAM で、IAM ロールを共有する', 'IAM ロールは、RAM で共有できません。')]),
  ('2 つの StackSets がある。「監視」は「共通ロール」が作るロールを使う。新しいアカウントが OU に入ると、「監視」が先に配られて失敗することがある。どう直すか。',
  [('自動デプロイの依存関係の設定で、「共通ロール」を先に配るようにする', '自動デプロイの順番を、StackSets の間で決められます。'), ('失敗の許容数を増やす', '失敗したままのアカウントが残ります。'), ('同時に配る数を増やす', '順番は決まりません。'), ('自動デプロイをやめる', '新しいアカウントへの配布が、手作業になります。')])]),

dict(skill='5.1.4', wrong='1 つの大きなスタックにする', right='寿命と担当で分ける',
 need='ネットワーク・データ・アプリを安全に別々に更新し、大阪にも同じものを作りたい',
 L=[('cfn', '1 つのスタック', '430 リソース'), ('ci-warn', 'アプリの更新', '50 分'), ('ci-warn', 'DB も対象', '')], Lc=['上限の 500 に近い', '失敗の影響が全体に'],
 R=[('cfn', '⑦ ネットワーク', '年に数回'), ('cfn', 'データ', '月 1 回'), ('cfn', 'アプリ', '毎日')], Rc=['更新は 6 分', 'DB は対象の外'],
 prob='アプリの小さな更新が失敗して巻き戻るとき、同じスタックのデータベースの設定も変わり、再起動した',
 key='「更新の頻度・担当が違う」→ スタックを分け、出力やパラメータでつなぐ',
 kw=('大きなスタックを、データを消さずに分けたい', 'スタックのリファクタリング', '共有の値は Parameter Store か ImportValue'),
 story='基盤の配布も安定しました。最後に残ったのが、在庫のアプリの大きなスタックです。ネットワークからデータベースまで 430 のリソースが入り、1 行の変更でも 50 分かかります。失敗して戻るとき、データベースまで再起動しました。',
 fig=dict(title='|変わる速さ|で 3 つに分け、2 つのリージョンに作る',
  groups=[('region', '東京', 1, 0, 2, 2), ('region2', '大阪', 3, 0, 4, 2)],
  nodes=dict(a=('cdk', 'CDK のコード', '1 つ', 0, 1), n=('cfn', 'ネットワーク', 'VPC', 1, 0), d=('cfn', 'データ', '削除保護', 1, 1), p=('cfn', 'アプリ', '毎日', 1, 2), sn=('ssm', '共有の値', 'サブネットの ID', 2, 0), k=('ci-key', 'スタックポリシー', 'DB の置換を禁止', 2, 1), n2=('cfn', 'ネットワーク', '', 3, 0), d2=('cfn', 'データ', '複製', 3, 1), p2=('cfn', 'アプリ', '', 3, 2), v=('ci-check', '違いの確認', '毎週', 4, 1)),
  edges=[('a', 'n', 1, ''), ('a', 'd', None, ''), ('a', 'p', None, ''), ('n', 'sn', 2, ''), ('d', 'k', 3, ''), ('d2', 'v', 4, ''), ('sn', 'n2', None, 'dash')],
  steps=['変わる速さと担当で、3 つのスタックに分けます。', 'ネットワークの ID などは、Parameter Store に書き、ほかのスタックが読みます。', 'データのスタックには、削除保護と、置き換えの禁止を付けます。', '同じコードから大阪にも作ります。リージョンごとの違いは、設定のファイルだけに置きます。']),
 code=dict(title='|同じコード|で、2 つのリージョンに作る', sec='AWS CDK ・ TypeScript', cap='3 つのスタックを、東京と大阪に作るもの', lang='typescript',
  src='''const app = new App();
const sites = [
  { name: "tokyo", region: "ap-northeast-1", tasks: 24 },
  { name: "osaka", region: "ap-northeast-3", tasks: 6 },
];
for (const s of sites) {
  const env = { account: "111122223333", region: s.region };
  const net = new NetworkStack(app, `net-${s.name}`, { env });
  const data = new DataStack(app, `data-${s.name}`, {
    env, vpc: net.vpc,
    terminationProtection: true,
    primary: s.name === "tokyo",
  });
  new AppStack(app, `app-${s.name}`, {
    env, vpc: net.vpc, table: data.table, tasks: s.tasks,
  });
}
Aspects.of(app).add(new AwsSolutionsChecks());''', marks=[(4, 'tasks: 6', '違いは、この表だけに置きます。'), (11, 'termination', 'データのスタックを、誤って消せなくします。'), (18, 'Aspects', 'すべての部品に、決まりの検査をかけます。')]),
 table=dict(title='スタックどうしのつなぎ方を、|強さ|で選ぶ', cols=['つなぎ方', 'つながり', '向く場面'], rows=[('Export と ImportValue', '強い（使用中は変えられない）', '変わらない値'), ('Parameter Store', '弱い', '担当やアカウントが違う'), ('ネストしたスタック', '親が全体を更新', '部品の使い回し'), ('CDK のスタック間の参照', '自動で Export', '同じアプリの中'), ('スタックのリファクタリング', '持ち主を移す', '後から分ける・名前を変える')], hi=4),
 quiz=[('480 のリソースを持つ 1 つのスタックを、ネットワーク・データ・アプリの 3 つに分けたい。動いているデータベースを作り直さず、停止もなくしたい。どうするか。',
  [('CloudFormation のスタックのリファクタリングで、リソースの持ち主を新しいスタックに移す', '実際のリソースを変えずに、スタックの間で移せます。'), ('新しいスタックを作り、古いスタックを消す', 'データベースが作り直しになり、データの移行が必要です。'), ('リソースの上限の引き上げを、頼む', '分けることにならず、更新の遅さも残ります。'), ('テンプレートからデータベースを消して更新する', 'DeletionPolicy がなければ、データベースが消えます。')]),
  ('ネットワークのスタックで Export したサブネットの ID を変えようとすると、「別のスタックが使用中」と失敗する。チームごとに自由に更新したい。どうするか。',
  [('値を Parameter Store に書き、使う側がデプロイのときに読む形に変える', '使用中でも値を更新でき、使う側は自分の時期に取り込めます。'), ('使う側のスタックを、すべて消してから更新する', '業務が止まります。'), ('サブネットの ID を、各テンプレートに直接書く', '変更のたびに、すべてを直す必要があります。'), ('全部を、1 つのスタックに戻す', '更新の遅さと影響の広さが戻ります。')])]),
]
SERVICES = [('cfn', 'AWS CloudFormation', 'テンプレートから、まとめて作り・変え・戻す'), ('cdk', 'AWS CDK', 'プログラミング言語で、共通の部品を使って書く'), ('ci-check', 'CloudFormation Hooks', '作る前に、決まりを調べて止める'), ('config', 'AWS Config', '作った後の違反を見つけ、修復につなぐ'), ('secrets', 'AWS Secrets Manager', '秘密の値を作り、定期的に変える'), ('ssm', 'Parameter Store・Automation', '設定の値の共有と、修復の実行'), ('cfn', 'CloudFormation StackSets', '多数のアカウントとリージョンに配る'), ('codeartifact', 'AWS CodeArtifact', '社内の部品を、版を付けて配る')]
SOURCES = [D + x for x in ('AWSCloudFormation/latest/UserGuide/drift-aware-change-sets.html|CloudFormation：ドリフトを考慮した変更セット', 'cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html|CloudFormation Hooks の概要', 'AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-guardhook.html|Guard Hook の設定', 'AWSCloudFormation/latest/UserGuide/stack-refactoring.html|スタックのリファクタリング', 'AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html|StackSets の概要', 'cdk/v2/guide/home.html|AWS CDK の概要', 'config/latest/developerguide/remediation.html|AWS Config：修復', 'AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html|Aurora と Secrets Manager', 'secretsmanager/latest/userguide/rotating-secrets.html|シークレットのローテーション')] + ['https://aws.amazon.com/about-aws/whats-new/2026/11/cloudformation-cdk-proactive-controls/|CloudFormation・CDK の管理された事前の制御']
