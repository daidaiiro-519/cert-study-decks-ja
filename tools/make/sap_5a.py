# -*- coding: utf-8 -*-
"""SAP-C03 分野5 その1（タスク 5.1：デプロイの基盤）の原稿。"""
META = dict(gl_per=10,
 id='sap-5a',
 task='5.1',
 title='デプロイの基盤',
 part_title='分野5 その1',
 task_ja='自動デプロイのための、インフラストラクチャの管理を設計する',
 hero=('手で作らず、', 'コードから作る'),
 hero_sub='AWS CloudFormation・AWS CDK・CloudFormation Hooks・AWS Config・AWS Secrets Manager・CloudFormation StackSets・AWS CodeArtifact',
 intro='障害対応の訓練では、失敗の多くが手作業の設定変更によるものでした。28 の開発チームの構成をコードで作成・配布・修復する方法を、7 つのケースで学びます。',
 how_title='Infrastructure as Code は、|作成 → 検証 → 配布|の順に設計する',
 how=[('1. コードで作成', 'blue', 'cdk:AWS CDK|コードで定義 -> cfn:CloudFormation|スタックを作成', ['構成は、テンプレートか CDK のコードで定義します。', '更新の前に、変更セットで実際の設定との差を確認します。', 'パスワードは書かず、シークレットの ARN を参照します。']), ('2. 検証と修復', 'purple', 'cfn:Hooks|作成の前に検証 -> config:AWS Config|作成の後に修復', ['社内のルールを、Guard などのコードで定義します。', '違反するリソースは、Hooks が作成の前に止めます。', '既存のリソースの違反は、AWS Config が修復します。']), ('3. 配布と分割', 'green', 'cfn:StackSets|OU ごとに配布 -> cloudwatch:監視の設定|39 アカウント', ['全アカウント共通の設定は、StackSets で配布します。', '検証 OU で確認してから、ほかの OU に配布します。', 'アプリのスタックは、更新の頻度と担当で分割します。'])],
 goal='40 アカウントの設定を、コードで配布して修復できる構成',
 back='7 つの間違いを直した構成',
 closing=('設定はコードから変更し、', '作成の前後で検証する'),
 rules=[('更新の前に、実際の設定との差を確認する', 'ドリフト対応の変更セットで、上書きされる値を調べる'), ('違反は、作成の前と後の両方で検証する', 'Hooks で作成を止め、AWS Config で検出して修復する'), ('共通の設定は、検証 OU から順に配布する', 'StackSets の失敗の許容数で、影響範囲を小さくする')],
 next='次は「分野5 その2・CI/CD とデプロイ」（タスク 5.2）',
 terms={'ドリフト': 'スタックのリソースが CloudFormation の外で変更され、テンプレートと実際の設定が違う状態', '変更セット': '更新で作成・変更・削除されるリソースを、実行の前に一覧で示す CloudFormation の機能', 'ドリフト対応の変更セット': '新しいテンプレート・前回のテンプレート・実際の設定の 3 つを比較する変更セット', 'Policy as code': '設定のルールをコードで定義し、自動で検証・強制する方法', 'コンストラクト': 'AWS CDK で、複数のリソースと設定を 1 つにまとめて再利用する単位', '共通コンストラクト': '暗号化や監視などの標準の設定を含み、全チームで再利用する CDK のコンストラクト', 'アスペクト': 'AWS CDK で、スタックに含まれるすべてのコンストラクトに、検証や変更を適用する機能', 'cdk-nag': 'AWS CDK のアスペクトを使い、セキュリティなどのルールへの違反を調べるオープンソースのツール', '論理 ID': 'テンプレートの中でリソースを識別する名前。変わると、CloudFormation は別のリソースと判断する', 'Guard': 'JSON や YAML の設定を検証するルールを書く、オープンソースの言語とツール（AWS CloudFormation Guard）', '動的な参照': 'テンプレートに値を書かず、デプロイのときに Secrets Manager や Parameter Store から取得する書き方', 'マネージドローテーション': 'Lambda 関数を使わず、サービスがシークレットとデータベースの両方のパスワードを変更する機能', 'シークレットスキャン': 'リポジトリの内容と履歴を調べ、パスワードやキーなどの文字列を見つけること', 'スタックセット': 'StackSets で、複数のアカウントとリージョンに同じスタックを作成するための定義', 'サービスマネージド': 'StackSets のアクセス許可の種類。必要な IAM ロールを、AWS Organizations と連携して自動で作成する', 'セルフマネージド': 'StackSets のアクセス許可の種類。配布元と配布先の IAM ロールを、自分で作成する', '委任管理者': '管理アカウントの代わりに、組織全体の設定や配布を行うよう指定したメンバーアカウント', 'SSE-KMS': 'AWS KMS キーによるサーバー側の暗号化。キーポリシーと CloudTrail で、キーの使用を制御・記録できる', 'レジストリ': 'CloudFormation レジストリ。モジュールや Hooks などの拡張機能を登録し、アカウントとリージョンごとに管理する', 'スタックリファクタリング': 'リソースを作り直さずに、別のスタックへ移したり、論理 ID を変えたりする CloudFormation の機能', 'スタックポリシー': 'スタックの更新で、指定したリソースの変更・置き換え・削除を拒否するポリシー'},
 d_how='''章 タスク 5.1 で問われるのは、宣言型と命令型の Infrastructure as Code、Policy as code、シークレットの管理、マルチアカウントへの配布の 4 つです。
章 共通する考え方は「変更はコードから行う」「違反は作成の前と後で検証する」「配布の影響範囲を小さくする」です。
読 左の列は 1 つのチームでも必要な内容です。中央と右の列は、チームとアカウントが増えたときに必要になります。''',
 d_task='''章 CloudFormation の変更セットと、AWS CDK の共通コンストラクトで、28 チームの構成をコードにします。
章 CloudFormation Hooks・AWS Config・Secrets Manager で、設定の違反とパスワードの漏えいを防ぎます。
章 StackSets とスタックの分割で、配布と更新の失敗の影響を小さくします。
読 ケース 1・2・5 がコードでの作成、ケース 3・4 が検証と修復、ケース 6・7 が配布と分割です。''',
 goal_g='''
 . | . | a=codeartifact:AWS CodeArtifact／共通コンストラクト#2 | t=cfn:CloudFormation StackSets／監視の設定を配布#6 | .
 u=users:開発チーム／28 チーム | k=cdk:AWS CDK／チームのコード | v=cfn:CloudFormation 変更セット／実際の設定と比較#1 | c=cfn:AWS CloudFormation／3 つのスタック#7 | r=aurora:Amazon Aurora／データのスタック
 . | . | h=cfn:CloudFormation Hooks／Guard ルールで検証#3 | e=ecs:Amazon ECS／アプリのスタック | s=secrets:AWS Secrets Manager／DB のパスワード#5
 . | . | m=ssm:Systems Manager Automation／違反を修復 | g=config:Config ルール／設定を評価#4 | .
 [cloud] a t v c r h e s m g [acct 共通ツールアカウント] a t [acct 業務のアカウント] v c r h e s m g
 u>k; a>k; k>v; v>c; v>h; c>e; c>r; r>s; e>s; t>c dash; e>g; g>m''',
 d_goal='''章 開発チームは、共通コンストラクトを使った CDK のコードから、変更セットで差を確認してデプロイします。
章 違反するリソースは、作成の前に Hooks が止めます。作成の後の違反は、AWS Config が検出して修復します。
読 上の段が、組織全体に配布する共通ツールアカウントです。下が、配布とデプロイの対象になる業務のアカウントです。
読 業務のアカウントは、上の段が変更セットとスタック、中央の段が作成前の検証とシークレット、下の段が作成後の修復です。''',
 no=('環境', '分類', 'バージョン', '検証', 'アカウント', 'タグ', 'タイミング', '同時実行', '実行ロール'))
CASES = [
dict(skill='5.1.1',
 t='|変更セット|で、手作業で変更した設定との差を確認する',
 wrong='手作業の変更を確認せずに更新する',
 right='変更セットで実際の設定と比較する',
 need='障害のときにコンソールで変更した設定を、次のデプロイで元に戻さないようにしたい',
 cmp='''
 g=git:Git リポジトリ／在庫のテンプレート | c-=cfn:AWS CloudFormation／そのまま更新 & s+=cfn:CloudFormation 変更セット／実際の設定と比較 | p=rdsproxy:Amazon RDS Proxy／接続の上限
 o=users:運用の担当者／コンソールで変更 | . | .
 [cloud] c s p
 - g>c 50%; c>p bad 50% に戻る; o>p 90%
 + g>s 90% に修正; s>p 90% のまま; o>p 90%''',
 prob='障害の対応で 90% に上げた接続の上限が、翌週のデプロイでテンプレートの 50% に戻り、同じ接続エラーがもう一度起きた',
 key='「コンソールでの変更」「次の更新で上書きしない」→ ドリフト対応の変更セットで差を確認し、テンプレートを修正',
 kw=('どのリソースの設定が、テンプレートと違うかを定期的に調べたい', 'CloudFormation のドリフト検出', '次の更新での変更は、変更セットで確認'),
 d='''場 データの保護と復旧の訓練が終わりました。訓練の記録を調べると、失敗の多くは手作業の設定変更が原因でした。
場 在庫のアプリでは、障害の夜に RDS Proxy の接続の上限を 90% に上げました。テンプレートは 50% のままで、翌週に別の設定と一緒に上書きされました。
し 通常の変更セットは、前回のテンプレートとの差だけを表示します。コンソールでの変更は表示しません。
し `REVERT_DRIFT` を指定した変更セットは、実際の設定とも比較します。実行すると、実際の設定をテンプレートの値にそろえます。
ほ ドリフト検出は、今の設定の違いを調べるだけです。次の更新で上書きされる値は、変更セットで確認します。
試 「スタックの外で削除されたリソースを、次の更新で作り直す」→ ドリフト対応の変更セットです。''',
 fig=dict(title='新旧のテンプレートと|実際の設定|を、変更セットで比較する', g='''
 o=users:運用の担当者／コンソールで変更 | . | . | . | .
 d=users:開発チーム／テンプレートを修正 | g=git:Git リポジトリ／在庫のテンプレート | s=cfn:CloudFormation 変更セット／実際の設定と比較 | c=cfn:AWS CloudFormation／在庫のスタック | p=rdsproxy:Amazon RDS Proxy／接続の上限
 . | . | n=sns:Amazon SNS／通知 | v=eventbridge:EventBridge ルール／非準拠を検知 | x=config:Config ルール／ドリフトを検出
 [cloud] s c p n v x [acct 在庫アカウント] s c p n v x
 o>p 1; d>g 2; g>s 3; s>c 4; c>p; p>x 5; x>v; v>n; n>d''', steps=['運用の担当者が、障害の対応で、接続の上限を 50% から 90% にコンソールで変更します。', '翌週、開発チームが別の設定を変更し、新しいテンプレートを Git に登録します。', '変更セットが実際の設定との差を表示します。残す 90% をテンプレートに書き、変更セットを作り直します。', '確認の済んだ変更セットを実行し、CloudFormation がリソースを更新します。', 'Config ルールがドリフトを毎日検出し、EventBridge と SNS で開発チームに通知します。'], d='''し 毎日の検出には、マネージドルール `cloudformation-stack-drift-detection-check` を使います。スタックごとに、準拠と非準拠を判定します。
し ドリフト検出が比較するのは、テンプレートに明示した値だけです。書いていないプロパティの変更は、検出されません。
し ドリフト対応の変更セットは、実行の途中で失敗すると、デプロイの前の実際の設定に戻します。
ほ AWS Config の設定の履歴は、リソースの変更を時系列で示します。テンプレートとの違いは、ドリフト検出で調べます。
試 「だれがコンソールで設定を変更したか」→ CloudTrail のイベント履歴で、IAM プリンシパルと時刻を確認します。'''),
 code=dict(title='|ドリフト対応の変更セット|を作成し、差を確認して実行する', sec='AWS CLI ・ CloudFormation', cap='コンソールでの変更も含めた差を表示し、確認の後に実行するコマンド', lang='bash', src='''# 1. ドリフト対応の変更セットを作成する
aws cloudformation create-change-set \\
  --stack-name zaiko --change-set-name rel-0412 \\
  --deployment-mode REVERT_DRIFT \\
  --template-body file://zaiko.yaml \\
  --capabilities CAPABILITY_NAMED_IAM

# 2. 変更されるリソースと、ドリフトの状態を表示する
aws cloudformation describe-change-set \\
  --stack-name zaiko --change-set-name rel-0412 \\
  --query 'Changes[].ResourceChange.[Action,Replacement,
    LogicalResourceId,ResourceDriftStatus]' \\
  --output table

# 3. 差を確認した後に、変更セットを実行する
aws cloudformation execute-change-set \\
  --stack-name zaiko --change-set-name rel-0412''', marks=[(4, 'REVERT_DRIFT', '実際の設定とも比較します。省略すると、テンプレートどうしの比較だけです。'), (11, 'Replacement', 'True は置き換えです。DB なら、新しい空の DB が作成されます。'), (12, 'ResourceDriftStatus', 'MODIFIED は、スタックの外で変更されたリソースです。')], d='''し `ResourceDriftStatus` には、`IN_SYNC`（一致）・`DELETED`（外で削除）・`UNSUPPORTED`（比較に未対応）もあります。
し `Replacement` は `True`・`False`・`Conditional` の 3 つです。`Conditional` は、実行するまで置き換えになるかが確定しません。
ほ `aws cloudformation deploy` は、変更セットの作成と実行を続けて行います。確認を挟むときは `--no-execute-changeset` を付けます。
注 `CAPABILITY_NAMED_IAM` は、名前を付けた IAM リソースを作るテンプレートに必要です。付けないと、エラーになります。'''),
 table=dict(title='スタックを保護する機能を、|防ぎたい失敗|で選ぶ', cols=['防ぎたい失敗', '使う機能', '動作'], rows=[('コンソールでの変更の上書き', 'ドリフト対応の変更セット', '実際の設定との差を表示'), ('更新による DB の置き換え・削除', 'スタックポリシー', '対象のリソースの更新を拒否'), ('誤操作によるスタックの削除', '削除保護', 'スタックの削除を拒否'), ('更新の後のエラーの増加', 'ロールバックトリガー', 'アラームで元の状態に戻す'), ('コンソールで作成したリソースの管理漏れ', 'IaC ジェネレーター・インポート', 'テンプレートの作成と取り込み')], hi=0, d='''し ロールバックトリガーには、CloudWatch アラームを 5 個まで指定できます。更新の後の監視時間は 0〜180 分で、既定は 0 分です。
し スタックポリシーを設定すると、許可を書いていないリソースの更新は、すべて拒否されます。
ほ `DeletionPolicy: Retain` は、スタックやテンプレートからリソースが消えても、実物を残す設定です。置き換えで元のリソースを残すのは `UpdateReplacePolicy` です。
試 「コンソールで作成した VPC を、停止せずにコードの管理に移す」→ IaC ジェネレーターでテンプレートを作り、インポートします。'''),
 quiz=[('運用チームが障害の対応中に、CloudFormation で作成したセキュリティグループに、コンソールからルールを追加した。開発チームは来週、別の変更でこのスタックを更新する。ほかのリソースの更新は止めずに、追加したルールが消えることを防ぎたい。どうするか。', [('デプロイモードに REVERT_DRIFT を指定した変更セットで差を調べ、テンプレートを直す', '前回のテンプレートに加えて実際の設定とも比較し、消えるルールを実行の前に表示します。'), ('通常の変更セットを作成し、Replacement の値を確認する', '前回のテンプレートとの差だけを表示します。コンソールで追加したルールは表示しません。'), ('スタックポリシーで、セキュリティグループの更新を拒否する', 'テンプレートにルールがないままなので、更新を許可したときに、追加したルールが消えます。'), ('スタックの更新が終わってから、ドリフト検出を実行する', '更新で上書きされた後では、追加したルールは残っていません。')], 'コンソールでの変更は、ドリフト対応の変更セットで、更新の前に確認します。'), ('スタックの更新が失敗し、状態が UPDATE_ROLLBACK_FAILED になった。原因は、スタックに含まれる SQS のキューが、コンソールから削除されていたことである。ほかのリソースは稼働している。最初に行う対応はどれか。', [('キューをスキップする指定で、ロールバックの続行（ContinueUpdateRollback）を実行する', 'UPDATE_ROLLBACK_COMPLETE に戻り、更新できるようになります。キューは、ドリフト対応の変更セットで作り直します。'), ('CancelUpdateStack を実行し、更新を取り消す', '取り消せるのは UPDATE_IN_PROGRESS のスタックだけです。'), ('修正したテンプレートで、スタックをもう一度更新する', 'UPDATE_ROLLBACK_FAILED の状態では、更新を受け付けません。'), ('スタックを削除し、同じテンプレートから作成し直す', '稼働しているほかのリソースも削除され、業務が停止します。')], 'ロールバックに失敗したスタックは、ロールバックの続行で更新できる状態に戻します。')]),

dict(skill='5.1.1',
 t='|AWS CDK のコンストラクト|で、標準の構成を再利用する',
 wrong='テンプレートをコピーして使う',
 right='CDK の共通コンストラクトを使う',
 need='28 の開発チームが、暗号化と監視を含む標準の構成を、短いコードで作れるようにしたい',
 cmp='''
 u=users:開発チーム／28 チーム | t-=doc:テンプレートのコピー／28 個 & k+=cdk:AWS CDK／各チームのコード | c=cfn:AWS CloudFormation／スタックを更新
 . | a+=codeartifact:AWS CodeArtifact／共通コンストラクト | q=sqs:Amazon SQS／注文などのキュー
 - u>t 手で修正; t>c; c>q bad 6 つで漏れ
 + u>k; a>k 2.4.0; k>c; c>q 全部に適用''',
 prob='キューの暗号化を SSE-KMS に変える修正を、28 個のテンプレートのコピーに手作業で入れたが、6 つに漏れがあり、監査で指摘された',
 key='「使い慣れたプログラミング言語」「標準の構成を再利用」→ AWS CDK の共通コンストラクトを CodeArtifact で配布',
 kw=('YAML のテンプレートのまま、共通の構成を再利用したい', 'CloudFormation のモジュール', 'レジストリに登録し、テンプレートから参照'),
 d='''場 設定の変更は、すべて Git と変更セットを通るようになりました。社内システムの 16 チームが加わり、開発チームは 28 に増えました。
場 各チームは、最初に作った 900 行のテンプレートをコピーして使っています。1 つの修正を、28 個すべてに入れるまでに 3 週間かかりました。
し CDK のコードは、`cdk synth` で CloudFormation のテンプレートに変換されます。デプロイとロールバックは、CloudFormation が行います。
し 共通コンストラクトを新しいバージョンにすると、各チームは依存関係のバージョンを上げるだけで修正を取り込めます。
ほ Service Catalog は、承認済みの製品を選んで起動するサービスです。コードの中で構成を組み合わせるなら、CDK を選びます。
試 「条件や繰り返しで、多数のリソースを定義する」→ プログラミング言語で書ける AWS CDK です。''',
 fig=dict(title='|共通コンストラクト|をテストし、バージョンを付けて配布する', g='''
 p=users:基盤チーム／コンストラクトを開発 | g=git:Git リポジトリ／共通コンストラクト | b=codebuild:AWS CodeBuild／単体テスト | a=codeartifact:AWS CodeArtifact／バージョン 2.4.0 | .
 u=users:開発チーム／20 行のコード | k=cdk:AWS CDK／cdk synth と cdk-nag | . | c=cfn:AWS CloudFormation／チームのスタック | q=sqs:Amazon SQS／暗号化と DLQ
 [cloud] b a c q [acct 共通ツールアカウント] b a [acct 開発チームのアカウント] c q
 p>g; g>b 1; b>a 2; a>k 3; u>k; k>c 4; c>q 5''', steps=['基盤チームが共通コンストラクトを変更すると、CodeBuild が単体テストを実行します。', 'テストに合格したパッケージを、バージョンを付けて CodeArtifact に公開します。', '開発チームは、バージョンを指定してパッケージを取得し、20 行のコードで使います。', 'cdk synth がテンプレートに変換し、cdk-nag が違反を調べた後、CloudFormation がデプロイします。', '暗号化・デッドレターキュー・アラームを設定したキューが、毎回作成されます。'], d='''し 単体テストでは、`aws-cdk-lib/assertions` を使います。変換したテンプレートに、暗号化などの設定が含まれることを確認します。
し `cdk diff` は、デプロイ済みのスタックとの差を表示します。`cdk deploy` は、変更セットを作成して実行します。
し CDK を使う前に、アカウントとリージョンごとに `cdk bootstrap` を実行します。アーティファクト用の S3 バケットと IAM ロールが作成されます。
ほ Amazon ECR は、コンテナイメージを保存するサービスです。npm や PyPI のパッケージは、CodeArtifact に保存します。
試 「開発者の端末と CI で、社内のパッケージを取得させたい」→ CodeArtifact と、IAM で取得する一時的な認証トークンです。'''),
 code=dict(title='暗号化と監視を含む、|共通のキューのコンストラクト|を作る', sec='TypeScript ・ AWS CDK', cap='暗号化・デッドレターキュー・アラームを、1 つにまとめたコンストラクト', lang='typescript', src='''export interface SafeQueueProps { maxReceive?: number }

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
}''', marks=[(10, 'KMS_MANAGED', 'キューを SSE-KMS で暗号化します。各チームのコードには書きません。'), (12, 'deadLetterQueue', '5 回処理に失敗したメッセージを、デッドレターキューに移します。'), (16, 'createAlarm', 'デッドレターキューに 1 件でも届くと、アラームになります。')], d='''し 各チームは `new SafeQueue(this, "Orders")` の 1 行で使います。変更できる設定は、`SafeQueueProps` に定義した項目だけです。
し コンストラクトには 3 つのレベルがあります。L1 は CloudFormation のリソースと 1 対 1、L2 は既定の設定付き、L3 は複数のリソースの組み合わせです。
ほ `enforceSSL` は、HTTPS でないリクエストを拒否するキューポリシーを追加します。これは、転送中の暗号化の設定です。
注 `KMS_MANAGED` は AWS マネージドキーを使います。別のアカウントから送受信するキューには、カスタマーマネージドキーが必要です。'''),
 table=dict(title='|IaC のツール|を、書き方と用途で選ぶ', cols=['ツール', '書き方', '向く用途'], rows=[('AWS CloudFormation', '宣言型（YAML・JSON）', '変化の少ない構成'), ('AWS CDK', '命令型の言語（TypeScript・Python など）', '条件・繰り返し・共通の構成の再利用'), ('AWS SAM', '宣言型（短い構文）', 'サーバーレスと、手元での実行'), ('Terraform', '宣言型（HCL）', '複数のクラウド'), ('AWS CLI のスクリプト', '命令型', '1 回だけの作業')], hi=1, d='''し CDK は命令型の言語で書きますが、変換後のテンプレートは宣言型です。状態の管理とロールバックは、CloudFormation と同じです。
ほ Terraform は、状態ファイルで実際のリソースと対応させます。S3 などに保存し、ロックをかけて同時の変更を防ぎます。
ほ CLI のスクリプトは、リソースの状態を管理しません。途中で失敗すると、作成済みのリソースを自分で確認して戻します。
試 「既存の CloudFormation のテンプレートを、CDK に移したい」→ `cdk migrate` で、CDK のアプリを生成します。'''),
 quiz=[('Python に慣れた 15 の開発チームが、社内の標準に合う VPC・ECS・監視の構成を、少ないコードで作りたい。環境の数に応じた繰り返しも必要である。標準が変わったら、各チームは依存関係のバージョンを上げるだけにしたい。どうするか。', [('AWS CDK で共通のコンストラクトを作り、AWS CodeArtifact でバージョンを付けて配布する', 'Python で条件や繰り返しを書け、標準の変更はパッケージの新しいバージョンで配布できます。'), ('AWS Service Catalog で、標準の構成を製品として公開する', '完成した構成を選んで起動するサービスです。チームのコードの中で組み合わせられません。'), ('CloudFormation のモジュールをレジストリに登録し、YAML から参照する', '再利用はできますが、Python のコードでは書けません。'), ('標準の構成を AWS SAM のテンプレートにまとめ、チームごとに編集して使う', 'テンプレートのコピーが増え、標準の変更をチームごとに手作業で反映することになります。')], 'プログラミング言語で標準の構成を再利用するときは、CDK のコンストラクトを使います。'), ('CDK のコードで、RDS の DB を定義したコンストラクトの ID を分かりやすい名前に変えた。cdk diff を実行すると、DB が置き換えになると表示された。DB を作り直さずに、コードを変更するには、どうするか。', [('overrideLogicalId で、DB の論理 ID を変更前の値に固定する', '論理 ID が同じなら、CloudFormation は同じリソースと判断し、DB を作り直しません。'), ('DB の removalPolicy を RETAIN にして、デプロイする', '元の DB は残りますが、新しい空の DB が作成され、アプリはそちらに接続します。'), ('スタックの削除保護を有効にして、デプロイする', 'スタックの削除を防ぐ設定です。更新によるリソースの置き換えは防げません。'), ('変更の前にスナップショットを取得し、デプロイの後に復元する', '復元でさらに別の DB が作られ、切り替えの停止とデータの差が発生します。')], 'コンストラクトの ID を変えると論理 ID も変わり、リソースの置き換えになります。')]),

dict(skill='5.1.2',
 t='|CloudFormation Hooks|で、違反するリソースの作成を止める',
 wrong='人のレビューで違反を見つける',
 right='Hooks で作成前に検証して止める',
 need='暗号化のない DB や公開の設定を、どの IaC ツールを使うチームでも、作成の前に止めたい',
 cmp='''
 u=users:開発チーム／週 90 件の変更 | c=cfn:AWS CloudFormation／スタックを更新 | d=rds:Amazon RDS／DB インスタンス
 v-=users:レビューの担当者／目視で確認 | h+=cfn:CloudFormation Hooks／Guard ルールで検証 | .
 [cloud] c d h
 - u>v 依頼; v>c 承認; c>d bad 暗号化なし
 + u>c; c>h both 作成の前; c>d 暗号化あり''',
 prob='共通コンストラクトを使わないチームの、暗号化のない RDS がレビューで見落とされた。後から有効にできず、作り直しに 2 晩かかった',
 key='「作成の前に検証して止める」「CDK でも SAM でも」→ CloudFormation Hooks（Guard か Lambda で検証）',
 kw=('既存のリソースも含めて、設定の違反を継続して検出したい', 'AWS Config ルール', '作成の前に止めるのではなく、変更の後に評価'),
 d='''場 共通コンストラクトを使うチームの構成は、暗号化と監視がそろいました。一方、YAML で書くチームや、SAM を使うチームもあります。
場 レビューは週 90 件あり、担当者は 3 人です。`StorageEncrypted` の書き忘れを見落とし、本番の DB が暗号化なしで作成されました。
し Hooks は、CloudFormation がリソースを作成・更新・削除する直前に、ルールを実行します。違反があれば、操作を中止します。
し CDK と SAM も CloudFormation でデプロイするので、1 つの Hook で検証できます。
ほ cdk-nag は、CDK のコードだけを調べます。開発者が警告を抑制できるので、強制には Hooks を使います。
試 「Terraform で作るリソースも検証する」→ Hooks の対象に Cloud Control API を加え、AWS Cloud Control プロバイダーを使います。''',
 fig=dict(title='|Guard ルール|を、CodeBuild と Hooks の両方で実行する', g='''
 u=users:開発チーム／CDK・SAM・YAML | b=codebuild:AWS CodeBuild／Guard で検査 | c=cfn:AWS CloudFormation／チームのスタック | d=rds:Amazon RDS／暗号化あり | o=orgs:SCP／暗号化なしの作成を拒否
 . | r=s3:Amazon S3／Guard ルール | h=cfn:CloudFormation Hooks／作成の直前に検証 | . | .
 [cloud] b c d r h o [acct 共通ツールアカウント] b r [acct 開発チームのアカウント] c h d
 u>b 1; r>b dash; b>c 2; r>h dash; c>h 3 both; c>d 4; o>d 5 dash''', steps=['開発チームがコードを変更すると、CodeBuild が、S3 に保存した Guard ルールで検査します。', '検査に合格した変更だけを、CloudFormation でデプロイします。', 'Hooks が作成の直前に同じルールで検証し、違反があれば中止して、理由を返します。', '検証に合格すると、CloudFormation が、暗号化を有効にした DB を作成します。', 'コンソールや CLI での直接の作成は、Hooks を通りません。SCP が暗号化なしの作成を拒否します。'], d='''し Hook は、アカウントとリージョンごとに有効にします。全アカウントへの配布には、StackSets を使います。
し SCP では、`rds:CreateDBInstance` を、条件キー `rds:StorageEncrypted` が `false` のときに拒否します。
し AWS が管理するプロアクティブコントロールも選べます。使用中のリソースの削除を確認するものは、既定で警告（Warn）として有効です。
ほ Lambda フックは、外部の台帳との照合など、Guard で書けない検証に使います。設定の値だけなら、コードの保守が要らない Guard フックで足ります。
注 SCP は権限の上限を決めるだけで、アクセスは許可しません。管理アカウントには適用されません。'''),
 code=dict(title='RDS の暗号化を検証する、|Guard フック|を定義する', sec='Guard と YAML ・ CloudFormation Hooks', cap='暗号化を有効にしていない DB インスタンスの作成を中止する、Guard ルールとテンプレート', lang='yaml', src='''# rules.guard（Amazon S3 に保存する Guard ルール）
#  let dbs = Resources.*[ Type == 'AWS::RDS::DBInstance'
#                         Properties.DBClusterIdentifier !exists ]
#  rule rds_encrypted when %dbs !empty {
#    %dbs.Properties.StorageEncrypted == true
#      <<DB インスタンスの暗号化を有効にしてください>>
#  }
RdsEncryptionHook:
  Type: AWS::CloudFormation::GuardHook
  Properties:
    Alias: Minato::Rds::Encryption
    ExecutionRole: !GetAtt HookRole.Arn
    RuleLocation: { Uri: !Sub "s3://${Rules}/rules.guard" }
    TargetOperations: [ RESOURCE, CHANGE_SET ]
    FailureMode: FAIL
    HookStatus: ENABLED
    LogBucket: !Ref HookLogs
    StackFilters:
      FilteringCriteria: ALL
      StackNames: { Exclude: [ !Ref AWS::StackName ] }''', marks=[(5, 'StorageEncrypted', '値が false の場合も、書き忘れの場合も、違反と判定します。'), (14, 'CHANGE_SET', '変更セットの作成のときにも検証し、実行の前に違反を知らせます。'), (15, 'FAIL', '違反があれば中止します。WARN にすると、警告を表示して続行します。')], d='''し `DBClusterIdentifier !exists` は、Aurora の DB インスタンスを除く条件です。Aurora の暗号化は、DB クラスターの側で設定します。
し `TargetOperations` には、`STACK`（テンプレート全体）と `CLOUD_CONTROL`（Cloud Control API）も指定できます。
し `HookStatus` と `FailureMode` は必須です。`HookStatus` が `DISABLED` の間は、Hook は実行されません。
注 `Exclude` で、この Hook 自身のスタックを除きます。ルールを誤ったときに、修正の更新まで止まることを防ぎます。'''),
 table=dict(title='|Policy as code| の機能を、検証する時点で選ぶ', cols=['検証する時点', '使う機能', '対象'], rows=[('テンプレートへの変換', 'CDK のアスペクト（cdk-nag）', 'CDK のコード'), ('リソースの作成・更新の直前', 'CloudFormation Hooks', 'CloudFormation・CDK・SAM'), ('API の呼び出し', 'SCP・RCP', '作成の方法を問わず、すべての操作'), ('サービスの設定の変更', 'EC2 ポリシー（宣言型ポリシー）', 'AMI の公開や IMDS の既定など'), ('リソースの作成・変更の後', 'AWS Config ルール', '既存のリソースも含む')], hi=1, d='''し アスペクトは、スタックのすべてのコンストラクトを順に調べます。タグの追加のように、設定を変更する使い方もできます。
ほ EC2 ポリシーは、設定そのものを固定します。SCP と違い、サービスに新しい API が増えても、ポリシーを書き直さずに維持できます。
ほ AWS Config のプロアクティブ評価は、`StartResourceEvaluation` を呼び出したときに評価するだけです。スタックの作成は止めません。
試 「検証と強制に加えて、ドリフトも修正する」→ Hooks と AWS Config の自動修復を組み合わせます。'''),
 quiz=[('60 のアカウントで、暗号化のない EBS ボリュームと RDS を、CloudFormation で作成する前に止め、開発者に直し方を示したい。CDK を使うチームと、YAML を書くチームがある。運用の負担が最も少ない方法はどれか。', [('Guard ルールの CloudFormation Hook を、StackSets で全アカウントに配布する', 'CDK も CloudFormation でデプロイするので、同じ Hook が作成の前に検証し、理由を返します。'), ('AWS Config ルールのプロアクティブ評価を有効にする', 'API で依頼した設定を評価するだけです。スタックの作成は止まりません。'), ('全チームの CDK のコードに、cdk-nag のアスペクトを追加する', 'CDK のコードだけが対象です。YAML のテンプレートは検査できません。'), ('スタックポリシーで、EBS と RDS の更新を拒否する', '既存のスタックのリソースを保護する機能です。新しいリソースの暗号化は検証しません。')], 'ツールが違っても、CloudFormation でデプロイするリソースは Hooks で検証できます。'), ('暗号化を検証する Hook を、FailureMode を FAIL にして全アカウントに配布した。すると、以前から違反のあるスタックの小さな更新まで失敗し、業務に影響した。どのように導入すべきだったか。', [('WARN で配布して違反の件数を調べ、修正が済んだ OU から順に FAIL に変える', '更新を止めずに違反を記録できます。影響を確認してから、強制に切り替えます。'), ('FAIL のまま、OU ごとに順に配布する', '影響する範囲は狭くなりますが、違反のあるスタックの更新は、配布した OU で失敗します。'), ('StackFilters で、既存のスタックをすべて対象から除く', '更新は止まりませんが、既存のスタックに加わる新しい違反も見逃します。'), ('各チームに、Hook を無効にする権限を付与する', '違反を修正せずにデプロイできるので、ルールを強制できません。')], '新しいルールは、WARN で影響を調べてから FAIL に切り替えます。')]),

dict(skill='5.1.2',
 t='|AWS Config の自動修復|で、全 OU の設定の違反を直す',
 wrong='開発 OU の違反は表示だけにする',
 right='全 OU で違反を自動で修復する',
 need='既存のリソースとコンソールでの変更による違反を、全アカウントで検出し、数分で修復したい',
 cmp='''
 k=config:Config コンフォーマンスパック／修復付き | b=ssm:Systems Manager Automation／本番 OU で修復 | g=sg:セキュリティグループ／本番のアプリ
 . | c-=config:Config ルール／違反を表示するだけ & s+=ssm:Systems Manager Automation／開発 OU でも修復 | h=sg:セキュリティグループ／SSH を公開
 [cloud] k b g c s h [ou 本番 OU] b g [ou 開発 OU] c s h
 - k>b; b>g; c>h bad 19 日間公開
 + k>b; k>s; b>g; s>h 平均 4 分''',
 prob='開発 OU の 12 アカウントは自動修復の対象外で、SSH を全世界に公開した設定が 19 日間残り、11 万回の接続の試みを受けた',
 key='「既存のリソースの違反」「コンソールでの変更」「自動で修復」→ AWS Config ルールと Systems Manager Automation',
 kw=('ルールと修復を、組織の全アカウントにまとめて配布したい', '組織のコンフォーマンスパック', '管理アカウントか委任管理者から配布'),
 d='''場 新しい違反は、Hooks が作成の前に止めるようになりました。しかし、コンソールでの変更と、Hooks の導入前に作ったリソースは対象外です。
場 自動修復は、本番 OU だけに導入していました。開発 OU では違反を表示するだけで、月 340 件の違反は、修正まで平均 19 日かかっていました。
し AWS Config は、リソースの設定が変わるたびにルールで評価します。違反があれば、修復アクションの Automation ランブックを実行します。
し Hooks は CloudFormation の操作だけを検証します。AWS Config は、作成の方法に関係なく、記録したリソースを評価します。
ほ GuardDuty は、公開されたポートへの攻撃などの脅威を検出します。セキュリティグループの設定は修復しません。
試 「違反したリソースの作成を防ぐ」→ Hooks か SCP、「作成済みのリソースを直す」→ AWS Config の修復、と区別します。''',
 fig=dict(title='Config の違反を、|自動の修復と承認後の修復|に分ける', g='''
 . | . | p=config:Config コンフォーマンスパック／ルールと修復 | a=config:Config アグリゲータ／全アカウントの結果 | .
 d=users:開発者／コンソールで変更 | g=sg:セキュリティグループ／SSH を公開 | c=config:Config ルール／変更を評価 | q=ssm:Systems Manager Automation／承認を待つ | .
 . | . | s=ssm:Systems Manager Automation／公開のルールを削除 | n=sns:Amazon SNS／承認の依頼 | o=users:アカウントの担当者／DB と IAM を確認
 [cloud] p a g c q s n [acct 監査アカウント] p a [acct 開発 OU のアカウント] g c q s n
 p>c 1; d>g; g>c 2; c>s 3; s>g; c>q 4; q>n; n>o; o>q 承認; c>a 5 dash''', steps=['監査アカウントから、組織のコンフォーマンスパックで、ルールと修復アクションを全 OU に配布します。', 'コンソールで SSH を全世界に公開すると、Config ルールが変更を評価し、非準拠と判定します。', '業務への影響が小さい違反は、Automation ランブックが、公開のルールをすぐに削除します。', 'DB や IAM の違反では、ランブックが SNS で承認を依頼し、承認の後に修復します。', '全アカウントの評価の結果を、監査アカウントの Config アグリゲータに集約します。'], d='''し 監査アカウントは、AWS Config の委任管理者です。管理アカウントを使わずに、組織のコンフォーマンスパックを配布できます。
し 承認のステップは `aws:approve` です。必要な承認の人数と、承認できる IAM プリンシパルを指定します。
ほ Security Hub CSPM は、標準のコントロールで設定をチェックし、スコアを示します。修復には、EventBridge ルールから Automation を開始する設定が要ります。
試 「自動修復の後に、同じ違反が毎日発生する」→ テンプレートに違反の設定が残っています。リソースではなく、コードを直します。
注 期限付きの例外は `PutRemediationExceptions` で登録します。`ExpirationTime` を過ぎると、また修復の対象になります。'''),
 code=dict(title='ルールと修復を、|組織のコンフォーマンスパック|で配布する', sec='YAML ・ AWS Config', cap='SSH の公開を検出して閉じるルールと修復を、組織の全アカウントに配布するテンプレート', lang='yaml', src='''SshFixPack:
  Type: AWS::Config::OrganizationConformancePack
  Properties:
    OrganizationConformancePackName: ssh-auto-fix
    TemplateBody: |
      Resources:
        NoPublicSsh:
          Type: AWS::Config::ConfigRule
          Properties:
            ConfigRuleName: no-public-ssh
            Source: { Owner: AWS,
              SourceIdentifier: INCOMING_SSH_DISABLED }
        FixPublicSsh:
          Type: AWS::Config::RemediationConfiguration
          DependsOn: NoPublicSsh
          Properties:
            ConfigRuleName: no-public-ssh
            TargetType: SSM_DOCUMENT
            TargetId: AWS-DisablePublicAccessForSecurityGroup
            Automatic: true
            Parameters: {GroupId: {ResourceValue: {Value: RESOURCE_ID}}}''', marks=[(2, 'OrganizationConformancePack', '組織の全アカウントに配布します。後から加わるアカウントも対象です。'), (12, 'INCOMING_SSH_DISABLED', '22 番ポートの全世界への公開を、非準拠と判定するマネージドルールです。'), (19, 'AWS-DisablePublicAccess', '公開のルールを削除する、AWS が用意したランブックです。')], d='''し コードでは、修復用の IAM ロールを指定する `AutomationAssumeRole` を省略しています。同じ名前のロールを、先に StackSets で全アカウントに作成しておきます。
し 前は `ExcludedAccounts` で、本番 OU 以外のアカウントを除外していました。この指定を消すと、配布の対象が全 OU に広がります。
ほ 1 つのアカウントだけなら、`AWS::Config::ConfigRule` と `RemediationConfiguration` を、通常のスタックで作成します。
注 組織のコンフォーマンスパックで作ったルールの修復は、アカウントごとに変更できません。パックのテンプレートを直して、配布し直します。'''),
 table=dict(title='違反の修復方法を、|業務への影響|で決める', cols=['違反', '修復の方法', '理由'], rows=[('SSH の全世界への公開', '自動で修復', '閉じても業務への影響が小さい'), ('S3 バケットの公開', '自動で修復（例外を除く）', '情報漏えいのリスクが高い'), ('必須のタグの不足', '通知し、7 日後に既定値を追加', '緊急ではない'), ('暗号化のない RDS', '承認の後に、暗号化した DB へ移行', 'DB の停止を伴う'), ('広すぎる IAM ポリシー', '承認の後に置き換え', '必要な操作まで止まる可能性')], hi=0, d='''し RDS は、暗号化したスナップショットのコピーから復元すると、暗号化した DB になります。接続先が変わるので、計画した停止が必要です。
し IAM ポリシーは、IAM Access Analyzer で CloudTrail の履歴から生成し、使った操作だけに絞ります。
ほ S3 の公開は、アカウント単位のブロックパブリックアクセスでも防げます。公開が必要なバケットは、CloudFront 経由にします。
試 「修復の前に、担当者の確認を必須にする」→ `Automatic: false` の手動の修復か、承認のステップを含むランブックです。'''),
 quiz=[('120 のアカウントで、開発者がコンソールから、セキュリティグループの SSH を全世界に公開することがある。すでに公開されている設定も含めて検出し、数分で閉じたい。そのほかの変更は、開発者に許可する。運用の負担が最も少ない方法はどれか。', [('Config ルールと Automation の修復アクションを、組織のコンフォーマンスパックで配布する', '既存の設定も変更後の設定も評価し、公開のルールだけを自動で削除します。'), ('Guard ルールの CloudFormation Hook を、全アカウントに配布する', 'CloudFormation の操作だけが対象です。コンソールでの変更と既存の設定は検証しません。'), ('SCP で、セキュリティグループの受信ルールの追加を拒否する', '必要な変更もできなくなります。すでに公開されている設定も残ります。'), ('Security Hub CSPM の標準を、全アカウントで有効にする', '違反の検出とスコアの表示はできますが、修復の仕組みを別に作る必要があります。')], '既存のリソースの違反は、Config ルールで検出し、Automation で修復します。'), ('Config の自動修復が、セキュリティグループの公開のルールを削除している。しかし、毎晩 2 時のデプロイの後に、同じルールが戻る。CloudTrail には、CloudFormation による変更が記録されている。どう直すか。', [('テンプレートから公開のルールを削除し、スタックを更新する', 'テンプレートに違反の設定が残っているので、デプロイのたびに作り直されます。'), ('MaximumAutomaticAttempts を増やし、修復の回数の上限を上げる', '修復に失敗したときの上限です。修復は成功しており、翌晩にまた戻ります。'), ('PutRemediationExceptions で、このセキュリティグループを修復から除く', '修復が行われなくなり、SSH が公開されたままになります。'), ('スタックポリシーで、セキュリティグループの更新を拒否する', 'ほかの必要な変更もできなくなります。テンプレートの違反も残ります。')], '修復した違反が戻るときは、リソースを作成しているテンプレートを直します。')]),

dict(skill='5.1.3',
 t='|Secrets Manager|で、テンプレートからパスワードをなくす',
 wrong='パスワードをテンプレートに書く',
 right='シークレットの ARN を参照する',
 need='テンプレートと Git の履歴にパスワードを残さず、自動でローテーションしたい',
 cmp='''
 g=git:Git リポジトリ／テンプレート | c=cfn:AWS CloudFormation／スタックを作成 | a=aurora:Amazon Aurora／商品のデータベース
 u-=users:社員／120 人が閲覧できる | s+=secrets:AWS Secrets Manager／7 日ごとに変更 | e=ecs:Amazon ECS／商品サービス
 [cloud] c a s e
 - g>c bad パスワード; c>a; u>g bad 閲覧; e>a
 + g>c 値なし; c>a; e>s 取得; e>a''',
 prob='4 年前にコミットした商品のデータベースのパスワードが Git の履歴に残り、リポジトリを読める 120 人が本番に接続できる状態だった',
 key='「コードに認証情報を残さない」「自動でローテーション」→ Secrets Manager とマネージドローテーション',
 kw=('接続先の URL などの設定値を、追加料金なしで保存したい', 'Parameter Store（標準パラメータ）', '自動のローテーションが不要な値に向く'),
 d='''場 設定の違反は、平均 4 分で修復されるようになりました。次に、Git に集めたテンプレートの内容を調べます。
場 今のテンプレートからパスワードを消しても、過去のコミットには残っていました。商品のデータベースのパスワードは、4 年間変わっていません。
し `ManageMasterUserPassword` を有効にすると、Aurora がパスワードを生成し、Secrets Manager に保存します。既定では 7 日ごとにローテーションします。
ほ `NoEcho` のパラメータは、コンソールの表示を隠すだけです。値を入力する人がパスワードを知り、ローテーションも手作業です。
試 「Git の履歴にパスワードが見つかった」→ 最初に、パスワードを変更して無効にします。履歴の削除は、その後です。
注 Aurora Global Database のクラスターでは、この機能を使えません。Lambda 関数でローテーションするシークレットを使います。''',
 fig=dict(title='アプリが|タスクロールの権限|で、シークレットを取得する', g='''
 d=users:開発者／コミット | g=git:Git リポジトリ／シークレットスキャン | c=cfn:AWS CloudFormation／商品のスタック | a=aurora:Amazon Aurora／商品のデータベース | .
 . | . | e=ecs:Amazon ECS／商品サービス | s=secrets:AWS Secrets Manager／DB のパスワード | k=kms:AWS KMS／カスタマーマネージドキー
 . | . | p=ssm:Parameter Store／接続先と設定値 | t=cloudtrail:AWS CloudTrail／取得の記録 | .
 [cloud] c a e s k p t [acct 通販アカウント] c a e s k p t
 d>g 1; g>c 2; c>a; a>s 3 both; e>s 4; e>p; s>k dash; s>t 5 dash''', steps=['コミットのたびにシークレットスキャンを実行し、パスワードやキーを含む変更を拒否します。', 'テンプレートには値を書かず、Aurora にパスワードの管理を有効にする設定だけを書きます。', 'Aurora が生成したパスワードを Secrets Manager に保存し、7 日ごとに両方を変更します。', '商品サービスは、タスクロールの権限で、シークレットと Parameter Store の設定値を取得します。', 'だれが、いつシークレットを取得したかが、CloudTrail に記録されます。'], d='''し 取得には、シークレットへの `secretsmanager:GetSecretValue` と、カスタマーマネージドキーへの `kms:Decrypt` の両方の許可が必要です。
し Secrets Manager のキャッシュ用クライアントを使うと、取得の回数とレイテンシーを減らせます。認証に失敗したら、取得し直します。
ほ IAM データベース認証は、パスワードの代わりに 15 分間有効なトークンで接続します。対応するエンジンなら、シークレットの保存も不要です。
試 「別のアカウントから、シークレットを取得する」→ シークレットのリソースポリシーと、カスタマーマネージドキーのキーポリシーの両方で許可します。
注 この例は、マスターユーザーのシークレットで示しています。アプリには、必要な表だけを使えるユーザーを別に作り、そのシークレットを渡すほうが安全です。'''),
 code=dict(title='パスワードを書かずに、|Aurora と ECS のタスク|を定義する', sec='YAML ・ AWS CloudFormation', cap='Aurora にパスワードを管理させ、アプリにはシークレットの ARN だけを渡すテンプレート', lang='yaml', src='''Db:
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
    TaskRoleArn: !GetAtt AppRole.Arn
    ContainerDefinitions:
      - Name: app
        Image: !Ref ImageUri
        Environment:
          - Name: DB_SECRET_ARN
            Value: !GetAtt Db.MasterUserSecret.SecretArn
          - Name: DB_HOST
            Value: !GetAtt Db.Endpoint.Address''', marks=[(6, 'ManageMasterUserPassword', 'パスワードの生成・保存・ローテーションを、Aurora が行います。'), (12, 'TaskRoleArn', 'アプリがシークレットを取得するときに使う IAM ロールです。'), (18, 'SecretArn', '値ではなく ARN を渡します。アプリは、接続のときに値を取得します。')], d='''し `MasterUserPassword` と `ManageMasterUserPassword` は、同時に指定できません。
し ローテーションの間隔は、シークレットの `RotationRules` で変更できます。Lambda 関数の作成は要りません。
ほ ECS の `Secrets` は、タスクの起動のときに、値を環境変数に設定します。ローテーションの後も、稼働中のタスクは古い値のままです。
ほ `{{resolve:secretsmanager:…}}` は、デプロイのときに値を取得する、動的な参照です。シークレットだけが変わっても、リソースの値は更新されません。'''),
 table=dict(title='設定値の保存先を、|機密性とローテーション|で選ぶ', cols=['値', '保存先', '理由'], rows=[('DB のパスワード', 'AWS Secrets Manager', '自動でローテーションできる'), ('外部サービスの API キー', 'AWS Secrets Manager', '別のリージョンに複製できる'), ('接続先・サイズの設定', 'Parameter Store（標準）', '追加料金がない'), ('稼働中に切り替える機能', 'AWS AppConfig', '段階的に反映し、元に戻せる'), ('AWS の API を使う権限', 'IAM ロール', '長期のアクセスキーが不要')], hi=0, d='''し Parameter Store の標準パラメータは、1 つの値が 4 KB まで、1 リージョンに 10,000 件までです。暗号化するときは SecureString にします。
ほ Secrets Manager は、シークレットの数と API の呼び出しの回数に料金がかかります。機密でない設定値は、Parameter Store に保存します。
試 「API キーを 90 日ごとに自動で変更する」→ ローテーション用の Lambda 関数を設定した Secrets Manager です。
注 標準パラメータは、別のアカウントと共有できません。共有するときは、アドバンストパラメータと AWS RAM を使います。'''),
 quiz=[('CloudFormation で Amazon RDS の DB を作成する。マスターユーザーのパスワードを、テンプレートにもパラメータにも残さず、定期的に自動で変更したい。Lambda 関数は管理したくない。どうするか。', [('ManageMasterUserPassword を有効にし、Secrets Manager で管理する', 'RDS がパスワードを生成し、Lambda 関数なしでローテーションします。'), ('NoEcho を指定したパラメータで、デプロイのたびに入力する', '表示は隠れますが、入力する人がパスワードを知ります。自動の変更もできません。'), ('Parameter Store の SecureString に保存し、動的な参照で読み取る', '暗号化して保存できますが、自動でローテーションする機能はありません。'), ('Secrets Manager に保存し、ローテーション用の Lambda 関数を設定する', '自動で変更できますが、Lambda 関数の管理が必要です。')], 'RDS と Aurora のマスターユーザーのパスワードは、マネージドローテーションで管理します。'), ('Aurora のパスワードの自動ローテーションを有効にした。その日の夜から、一部の ECS タスクでデータベースの認証が失敗する。パスワードは、タスク定義の secrets で環境変数に設定している。タスクを起動し直すと、エラーは消える。恒久的な対策はどれか。', [('アプリが接続のときにシークレットを取得し、認証に失敗したら取得し直す', '環境変数は起動のときの値のままです。接続のときに取得すれば、変更後の値を使えます。'), ('ローテーションの間隔を、7 日から 30 日に延ばす', '失敗の回数は減りますが、ローテーションのたびに同じエラーが起きます。'), ('参照先を、Parameter Store の SecureString に変更する', '環境変数に設定されるのは、同じように起動のときだけです。'), ('ECS のデプロイサーキットブレーカーを有効にする', '失敗したデプロイを戻す機能です。稼働中のタスクの環境変数は変わりません。')], 'ローテーションするシークレットは、起動のときではなく、接続のときに取得します。')]),

dict(skill='5.1.4',
 t='|CloudFormation StackSets|で、監視の設定を順に配布する',
 wrong='全アカウントに同時に配布する',
 right='検証 OU から順に配布する',
 need='監視の設定を、多数のアカウントと 2 つのリージョンに、影響範囲を抑えて配布したい',
 cmp='''
 u=users:基盤チーム／アラームの設定 | x-=cloudshell:AWS CloudShell／同時に実行 & s+=cfn:CloudFormation StackSets／段階的に配布 | t=cloudwatch:CloudWatch アラーム／3 アカウント
 . | . | p=cloudwatch:CloudWatch アラーム／36 アカウント
 [cloud] x s t p [ou 検証 OU] t [ou ほかの OU] p
 - u>x; x>t bad; x>p bad 同時
 + u>s; s>t 最初; s>p 確認後''',
 prob='スクリプトで 40 のアカウントに監視の設定を同時に配布したところ、設定の誤りで、すべてのアカウントの監視が 2 時間止まった',
 key='「多数のアカウントとリージョンに同じ構成」「新しいアカウントにも自動で」→ サービスマネージドの StackSets',
 kw=('1 つのアカウントで失敗したら、残りへの配布を止めたい', 'FailureToleranceCount を 0 にする', '同じリージョンの残りと、次のリージョンが止まる'),
 d='''場 パスワードはテンプレートからなくなりました。次は、監視の設定のように、全アカウントに必要なリソースの配布です。
場 StackSets は、新しいアカウントの初期設定だけに使っていました。監視の設定は、スクリプトで全アカウントに同時に配布していました。
し サービスマネージドのスタックセットは、OU を指定して配布します。必要な IAM ロールは、AWS Organizations と連携して自動で作成されます。
し 自動デプロイを有効にすると、OU に加わったアカウントにも配布します。OU から外れたときに、スタックを残すかどうかも選べます。
ほ Service Catalog は、利用者が必要なときに製品を起動するサービスです。全アカウントに必ず配布するなら、StackSets を選びます。
注 サービスマネージドのスタックセットは、管理アカウントには配布しません。管理アカウントの監視は、通常のスタックで設定します。''',
 fig=dict(title='|検証 OU・東京・大阪|の順に、監視の設定を配布する', g='''
 u=users:基盤チーム／テンプレートを変更 | s=cfn:CloudFormation StackSets／委任管理者から配布 | t=cloudwatch:CloudWatch アラーム／検証の 3 アカウント | .
 . | . | a=cloudwatch:CloudWatch アラーム／東京リージョン | b=cloudwatch:CloudWatch アラーム／大阪リージョン
 . | o=orgs:AWS Organizations／アカウントの追加 | n=cloudwatch:CloudWatch アラーム／追加したアカウント | .
 [cloud] s o t a b n [acct 共通ツールアカウント] s [acct 管理アカウント] o [ou 検証 OU] t [ou ほかの 4 つの OU（36 アカウント）] a b n
 u>s 1; s>t 2; s>a 3; a>b 4 dash; o>s 5 dash; s>n''', steps=['委任管理者の共通ツールアカウントで、監視の設定のテンプレートからスタックセットを作成します。', '最初に検証 OU の 3 アカウントに配布し、アラームが正しく動作することを確認します。', 'ほかの OU の 36 アカウントに、東京リージョンから、5 アカウントずつ同時に配布します。', '東京リージョンの配布がすべて成功した後に、大阪リージョンに配布します。', '組織の OU にアカウントを追加すると、自動デプロイが同じスタックを作成します。'], d='''し 同時に配布するアカウントの数は、既定で 1 です。失敗の許容数の既定は 0 で、1 つ失敗すると、そのリージョンの配布を止めます。
し 既定の `STRICT_FAILURE_TOLERANCE` では、同時に配布できるのは「許容数＋1」までです。許容数が 0 なら、1 アカウントずつになります。
ほ 新しいアカウントを作るときの標準の構成は、Control Tower の Account Factory Customization（AFC）でも配布できます。
試 「管理アカウントを使わずに、組織全体に配布する」→ メンバーアカウントを StackSets の委任管理者に登録します。
注 テンプレートを更新するときも、最初は検証 OU だけを指定します。未更新のアカウントは、状態が OUTDATED と表示されます。'''),
 code=dict(title='スタックセットを作り、|検証 OU から順に配布|する', sec='AWS CLI ・ CloudFormation StackSets', cap='監視の設定を、検証 OU で確認した後に、ほかの OU の 2 つのリージョンに配布するコマンド', lang='yaml', src='''# 1. 委任管理者のアカウントで、スタックセットを作成する
aws cloudformation create-stack-set --call-as DELEGATED_ADMIN \\
  --stack-set-name monitoring --template-url "$TEMPLATE_URL" \\
  --permission-model SERVICE_MANAGED \\
  --auto-deployment Enabled=true,RetainStacksOnAccountRemoval=false

# 2. 検証 OU の 3 アカウントに配布する
aws cloudformation create-stack-instances --call-as DELEGATED_ADMIN \\
  --stack-set-name monitoring \\
  --deployment-targets OrganizationalUnitIds="$TEST_OU" \\
  --regions ap-northeast-1 ap-northeast-3

# 3. アラームの動作を確認した後、ほかの OU に配布する
aws cloudformation create-stack-instances --call-as DELEGATED_ADMIN \\
  --stack-set-name monitoring \\
  --deployment-targets OrganizationalUnitIds="$OTHER_OUS" \\
  --regions ap-northeast-1 ap-northeast-3 \\
  --operation-preferences RegionConcurrencyType=SEQUENTIAL,\\
RegionOrder=ap-northeast-1,ap-northeast-3,MaxConcurrentCount=5,\\
FailureToleranceCount=0,ConcurrencyMode=SOFT_FAILURE_TOLERANCE''', marks=[(4, 'SERVICE_MANAGED', '各アカウントの IAM ロールを自動で用意します。OU を指定して配布できます。'), (5, 'Enabled=true', 'OU に加わったアカウントにも、同じスタックを自動で作成します。'), (20, 'FailureToleranceCount=0', '1 つでも失敗したら、残りのアカウントと大阪への配布を止めます。')], d='''し `SOFT_FAILURE_TOLERANCE` では、許容数が 0 でも 5 アカウントを同時に処理します。止まるまでに、最大 5 アカウントで失敗する可能性があります。
し `ManagedExecution` を有効にすると、競合しない操作を同時に実行し、競合する操作は順番を待ちます。
ほ CloudFormation のテンプレートでも、`AWS::CloudFormation::StackSet` で定義できます。OU の間の順番は、別々の更新に分けて制御します。
注 同時の数や失敗の許容数の設定は、自動デプロイには適用されません。'''),
 table=dict(title='マルチアカウントへの配布方法を、|配布する内容|で選ぶ', cols=['配布する内容', '使うサービス', '配布のタイミング'], rows=[('監視・監査用ロールなどの共通の設定', 'CloudFormation StackSets', '変更のとき・アカウントの追加のとき'), ('新しいアカウントの標準の構成', 'Control Tower の AFC', 'アカウントの作成のとき'), ('承認済みの構成の選択', 'AWS Service Catalog', '利用者が起動したとき'), ('業務のアプリ', 'AWS CodePipeline', 'コードの変更のとき'), ('権限の上限と設定の固定', 'SCP・宣言型ポリシー', 'OU へのアタッチのとき')], hi=0, d='''し CfCT（Customizations for AWS Control Tower）は、CloudFormation のテンプレートと SCP を、パイプラインで OU に配布するソリューションです。
ほ 起動したユーザーの権限ではなく、決めた IAM ロールで作成させるときは、Service Catalog の起動制約を使います。
試 「各アカウントの担当者が、承認済みの構成だけを自分で作成する」→ Service Catalog のポートフォリオを、組織に共有します。
注 サービスマネージドのスタックセットで、ネストされたスタックか、SAM などのマクロを使うときは、カスタムの実行ロールのテンプレートを指定します。'''),
 quiz=[('組織の本番 OU にある 50 のアカウントに、監査用の IAM ロールと EventBridge ルールを配布する。後から加わるアカウントにも自動で配布し、日常の作業で管理アカウントは使いたくない。運用の負担が最も少ない方法はどれか。', [('委任管理者から、サービスマネージドのスタックセットを OU に配布し、自動デプロイを有効にする', '必要なロールの作成も、OU に加わったアカウントへの配布も自動で行います。'), ('セルフマネージドのスタックセットで、アカウント ID の一覧を指定して配布する', '全アカウントでの実行ロールの準備と、一覧の更新を自分で行う必要があります。'), ('Service Catalog の製品として公開し、各アカウントの担当者に起動を依頼する', '担当者が起動するまで作成されず、配布の漏れが起こります。'), ('監査用の IAM ロールを、AWS RAM で組織に共有する', 'AWS RAM で共有できるリソースに、IAM ロールは含まれません。')], '組織の共通の設定は、サービスマネージドの StackSets と自動デプロイで配布します。'), ('「監視」と「共通ロール」の 2 つのスタックセットを、自動デプロイで配布している。「監視」は、「共通ロール」が作る IAM ロールを使う。新しいアカウントが OU に加わると、「監視」が先に始まり、失敗することがある。どう直すか。', [('「監視」の自動デプロイに、「共通ロール」への依存関係（DependsOn）を設定する', '「共通ロール」の配布が成功した後に、「監視」の配布が始まります。'), ('「監視」の FailureToleranceCount を増やす', '操作設定は自動デプロイに適用されません。配布の順番も変わりません。'), ('ManagedExecution を有効にする', '競合する操作の実行を調整する機能です。スタックセットの依存関係は考慮しません。'), ('「監視」のリージョンの同時実行を SEQUENTIAL にする', '1 つのスタックセットの中で、リージョンを順に処理する設定です。')], 'スタックセットの間の順番は、自動デプロイの依存関係で決めます。')]),

dict(skill='5.1.4',
 t='|スタックリファクタリング|で、1 つのスタックを 3 つに分ける',
 wrong='430 リソースを 1 つのスタックに作る',
 right='更新の頻度でスタックを分ける',
 need='DB を作り直さずに、ネットワーク・データ・アプリを、別々に更新できるようにしたい',
 cmp='''
 p+=cfn:AWS CloudFormation／アプリのスタック | x-=cfn:AWS CloudFormation／430 リソース & n+=cfn:AWS CloudFormation／ネットワークのスタック | d+=cfn:AWS CloudFormation／データのスタック
 e=ecs:Amazon ECS／在庫のアプリ | v=vpcsvc:Amazon VPC／サブネット | a=aurora:Amazon Aurora／在庫のデータベース
 - x>e 毎日; x>v; x>a bad 再起動
 + p>e 毎日; n>v 年に数回; d>a 月 1 回''',
 prob='在庫のアプリの 430 リソースが 1 つのスタックにあり、更新に 50 分かかる。失敗してロールバックしたとき、DB も再起動した',
 key='「更新の頻度と担当が違う」「リソースを作り直さずに分割」→ スタックの分割と、スタックリファクタリング',
 kw=('別のチームが管理するスタックに、サブネットの ID を渡したい', 'Parameter Store に保存して参照する', 'ImportValue で参照中の値は、変更できない'),
 d='''場 共通の設定は、検証 OU から順に配布されるようになりました。最後の課題は、在庫のアプリの大きなスタックです。
場 アプリの更新が失敗し、スタック全体がロールバックしました。同時に変更していた DB のパラメータも元に戻り、DB が再起動しました。
し 1 つのテンプレートに書けるリソースは 500 個までです。更新の失敗の影響も、スタックの単位で広がります。
し ネットワークは年に数回、データは月 1 回、アプリは毎日更新します。別のスタックにすると、アプリの更新は 50 分から 6 分になります。
ほ ネストされたスタックは、親のスタックから、まとめて更新します。別々のチームが別の時期に更新するなら、独立したスタックに分けます。
試 「DB の定義を、誤ってテンプレートから削除しても残す」→ `DeletionPolicy: Retain` とスタックポリシーです。''',
 fig=dict(title='|更新の頻度|で 3 つに分けたスタックを、2 つのリージョンに作る', g='''
 . | v=cfn:AWS CloudFormation／ネットワークのスタック | p=ssm:Parameter Store／サブネットの ID
 . | w=cfn:AWS CloudFormation／アプリのスタック | e=ecs:Amazon ECS／6 タスク
 k=cdk:AWS CDK／在庫のアプリのコード | d=cfn:AWS CloudFormation／データのスタック | a=aurora:Aurora Global Database／プライマリ
 . | x=cfn:AWS CloudFormation／同じ 3 つのスタック | b=aurora:Aurora Global Database／セカンダリ
 [cloud] v p w e d a x b [region 東京リージョン] v p w e d a [region 大阪リージョン] x b
 k>v 1; k>w,d; v>p 2; p>e dash 参照; w>e; d>a 3; k>x 4; x>b; a>b dash 複製''', steps=['1 つの CDK アプリから、ネットワーク・アプリ・データの 3 つのスタックを、別々にデプロイします。', 'ネットワークのスタックが、サブネットなどの ID を Parameter Store に保存し、ほかの 2 つが参照します。', 'データのスタックは、削除保護を有効にし、DB の置き換えをスタックポリシーで拒否します。', '同じコードから、大阪リージョンにも作成します。通常は DB だけを複製し、タスクは 0 です。'], d='''し スタックリファクタリングは、移動元と移動先のテンプレートを指定して実行します。リソースの追加・削除・設定の変更は、同時にできません。
し スタックポリシーがあるスタックは、リファクタリングできません。データのスタックのポリシーは、分割の後に設定します。
し 大阪リージョンの構成は、パイロットライトです。切り替えのときに、アプリのスタックでタスクの数を増やします。
ほ StackSets は、同じテンプレートを多数のアカウントに配布します。リージョンごとに設定が違う 1 つのアプリには、CDK のスタックが向きます。
試 「2 つのリージョンの構成に、違いがないことを確認する」→ 同じコードからデプロイし、ドリフト検出を定期的に実行します。
注 グローバルな IAM ロールに固定の名前を付けると、2 つ目のリージョンで名前が重複し、作成に失敗します。'''),
 code=dict(title='3 つのスタックを、|東京と大阪のリージョン|に定義する', sec='TypeScript ・ AWS CDK', cap='リージョンごとの違いを 1 か所にまとめ、3 つのスタックを 2 つのリージョンに定義するコード', lang='typescript', src='''const app = new App();
const sites = [
  { name: "tokyo", region: "ap-northeast-1", tasks: 6 },
  { name: "osaka", region: "ap-northeast-3", tasks: 0 },
];
for (const s of sites) {
  const env = { account: "111122223333", region: s.region };
  const paramPath = "/zaiko/network";  // Parameter Store のパス
  const net = new NetworkStack(app, `net-${s.name}`, { env, paramPath });
  const data = new DataStack(app, `data-${s.name}`, {
    env, paramPath,
    primary: s.name === "tokyo",
    terminationProtection: true,
  });
  const web = new AppStack(app, `app-${s.name}`, {
    env, paramPath, tasks: s.tasks,
  });
  data.addStackDependency(net);
  web.addStackDependency(data);
}
Aspects.of(app).add(new AwsSolutionsChecks());''', marks=[(4, 'tasks: 0', 'リージョンごとの違いは、この一覧だけに書きます。大阪は通常 0 タスクです。'), (13, 'terminationProtection', 'データのスタックの削除を拒否します。DB の誤った削除を防ぎます。'), (21, 'AwsSolutionsChecks', 'cdk-nag のアスペクトです。すべてのスタックを、変換のときに検査します。')], d='''し `addStackDependency` は、デプロイの順番を決めます。ネットワーク・データ・アプリの順に作成されます。
し `cdk deploy "app-*"` のように、スタックを選んでデプロイできます。先に必要なスタックも含まれるので、除くときは `--exclusively` を付けます。
ほ `vpc: net.vpc` のように、スタックの間でオブジェクトを渡すと、CDK が Export と ImportValue を自動で作ります。
注 `terminationProtection` が防ぐのは、スタックの削除だけです。更新による DB の置き換えは、スタックポリシーで拒否します。'''),
 table=dict(title='スタックの間で値を渡す方法を、|更新の独立性|で選ぶ', cols=['方法', '参照中の値の変更', '向く用途'], rows=[('Parameter Store に保存', '変更できる', '担当やアカウントが違うスタック'), ('Export と ImportValue', '変更・削除できない', '変わらない値の共有'), ('ネストされたスタックの出力', '親のスタックから更新する', '同じ構成のテンプレートの再利用'), ('CDK のスタックの間の参照', 'Export と同じ', '1 つの CDK アプリの中')], hi=0, d='''し Parameter Store の値を使う側は、次にデプロイしたときに、新しい値を取り込みます。
し Export の名前は、1 つのアカウントのリージョンの中で一意です。別のアカウントやリージョンからは、ImportValue で参照できません。
ほ 同じサブネットを、複数のアカウントで使うときは、ID を渡すだけでは足りません。AWS RAM でサブネットを共有します。
試 「参照中の Export を変更できず、更新が失敗する」→ 参照する側を Parameter Store に切り替えてから、Export を削除します。'''),
 quiz=[('480 のリソースを含む 1 つの CloudFormation スタックを、ネットワーク・データ・アプリの 3 つに分けたい。稼働中の RDS の DB を作り直さず、停止も避けたい。どうするか。', [('スタックリファクタリングで、リソースを新しいスタックに移す', '実際のリソースを変更せずに、所属するスタックだけを変えられます。'), ('ネットワーク・データ・アプリを、ネストされたスタックに書き換えて更新する', '子スタックに新しい DB が作られ、親スタックの DB は削除の対象になります。'), ('DB に DeletionPolicy: Retain を付けて外し、新しいスタックに同じ定義を書く', '元の DB は残りますが、新しいスタックは別の DB を作成します。インポートの操作が必要です。'), ('DB のスナップショットを取得し、新しいスタックで復元する', 'データは移せますが、新しい DB への切り替えのときに停止が発生します。')], '稼働中のリソースを別のスタックに移すときは、スタックリファクタリングを使います。'), ('ネットワークのスタックが Export したサブネットの ID を、6 つのアプリのスタックが ImportValue で参照している。サブネットを変更しようとすると、Export が使用中のため更新が失敗する。各チームが別々の時期に更新できるようにするには、どうするか。', [('ID を Parameter Store に保存し、アプリのスタックがデプロイのときに参照する', '参照中でも値を更新でき、各チームは自分のデプロイのときに新しい値を取り込みます。'), ('アプリのスタックを、ネットワークのスタックのネストされたスタックにする', '親のスタックからまとめて更新するので、チームごとの時期に更新できません。'), ('アプリのスタックを CDK で書き直し、スタックの間の参照で ID を渡す', '既定では、Export と ImportValue が自動で作られ、同じエラーになります。'), ('アプリのスタックのリソースに、DependsOn を追加する', '1 つのテンプレートの中での作成の順番を決める設定です。Export の制限は変わりません。')], '更新の時期が違うスタックの間では、Parameter Store で値を渡します。')])]
SERVICES = [('cfn', 'AWS CloudFormation', 'テンプレートからリソースを作成・更新し、失敗したら元に戻す'),
 ('cdk', 'AWS CDK', 'プログラミング言語で構成を定義し、共通コンストラクトを再利用する'),
 ('cfn', 'CloudFormation Hooks', 'リソースの作成の直前に、ルールへの違反を検証して止める'),
 ('config', 'AWS Config', '既存のリソースの違反を検出し、修復アクションを開始する'),
 ('secrets', 'AWS Secrets Manager', 'データベースのパスワードを保存し、自動でローテーションする'),
 ('ssm', 'AWS Systems Manager', 'Parameter Store で値を共有し、Automation で違反を修復する'),
 ('cfn', 'CloudFormation StackSets', '多数のアカウントとリージョンに、同じスタックを配布する'),
 ('codeartifact', 'AWS CodeArtifact', '共通コンストラクトのパッケージを、バージョンを付けて配布する')]
SOURCES = ['https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/drift-aware-change-sets.html|CloudFormation：ドリフト対応の変更セット',
 'https://docs.aws.amazon.com/cdk/v2/guide/home.html|AWS CDK の概要',
 'https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html|CloudFormation Hooks の概要',
 'https://aws.amazon.com/about-aws/whats-new/2026/11/cloudformation-cdk-proactive-controls/|CloudFormation・CDK のマネージドのプロアクティブコントロール',
 'https://docs.aws.amazon.com/config/latest/developerguide/remediation.html|AWS Config：非準拠のリソースの修復',
 'https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-secrets-manager.html|Aurora と Secrets Manager によるパスワード管理',
 'https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_managed.html|Secrets Manager：マネージドローテーション',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html|CloudFormation StackSets の概要',
 'https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-refactoring.html|CloudFormation：スタックリファクタリング']
