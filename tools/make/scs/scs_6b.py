"""SCS-C03 タスク 6.2 の原稿（内容だけ）。組み立ては scs_make.py。"""
from scs_make import *
D = Deck('scs-6b', '6.2', '安全で一貫したデプロイ',
  title='SCS-C03 対策 分野6 その2・クラウドリソースの安全で一貫したデプロイ（物語つき網羅版）',
  task_ja='クラウドリソースのためのセキュアで一貫したデプロイ戦略を実装する',
  task_en='Implement a secure and consistent deployment strategy for cloud resources')
D.items = [
 ('S1', 'Use infrastructure as code (IaC) to deploy cloud resources consistently and securely across accounts (for example, CloudFormation stack sets, third-party IaC tools, CloudFormation Guard, cfn-lint).', 'Infrastructure as Code を使用して、クラウドリソースをアカウント間で一貫したセキュアな方法でデプロイする (CloudFormation スタックセット、サードパーティーの IaC ツール、CloudFormation Guard、cfn-lint など)', [1,2,3,4,5]),
 ('S2', 'Use tags to organize AWS resources into groups for management (for example, by grouping by department, cost center, environment).', 'タグを使用して、AWS リソースを管理用のグループに整理する (部門、コストセンター、環境別のグループ化など)', [6,7,8]),
 ('S3', 'Deploy and enforce policies and configurations from a central source (for example, AWS Firewall Manager).', '中央のソースからポリシーと設定をデプロイし、強制適用する (AWS Firewall Manager など)', [9,10]),
 ('S4', 'Securely share resources across AWS accounts (for example, AWS Service Catalog, AWS Resource Access Manager [AWS RAM]).', 'AWS アカウント間でリソースをセキュアな方法で共有する [AWS Service Catalog、AWS Resource Access Manager (AWS RAM) など]', [11,12,13]),
]
D.phases = [('コードでのデプロイ', 1, 5), ('タグでの整理', 6, 8), ('中央からの適用', 9, 10), ('安全な共有', 11, 13)]

D.case(1, '', wrong='手順書を見て手で設定', right='StackSets で組織に展開する',
 when='監視用のロールの確認',
 need='28 アカウントに、同じロールを漏れなく作りたい',
 prob='手で作ったロールの設定が、9 アカウントで違っていた',
 key='「組織のすべてのアカウントとリージョンに、同じリソースを展開」→ CloudFormation StackSets',
 story='監視センター用のロールは、手順書を見ながら手で作っていました。28 アカウントを確認すると、9 個で権限が違い、2 個では信頼する相手のアカウント番号が間違っていました。',
 L=f('m users 運用担当|手順書で作業 0,0; r role 監視のロール|9 個で違う 1,0!; a orgs 28 アカウント|2 個は別の相手 2,0!', 'm>r! r>a!'),
 R=f('t git テンプレート|1 つだけ 0,0; s cfn StackSets|組織に展開 1,0; a orgs 28 アカウント|すべて同じ 2,0; n orgs 新しいアカウント|自動で追加 1,1', 't>s s>a s>n'),
 mech=m('サービスマネージド型の StackSets の展開', 'g git テンプレート|レビュー済み 0,0; d cfn 委任管理者|StackSets を作る 2,0; o orgs 対象の OU|試験から順番 4,0; f cloudwatch 失敗の上限|超えると停止 4,2; n orgs 新しいアカウント|自動で展開 2,2; c config ドリフト|ずれを調べる 0,2',
   'g>d:1 d>o:2 o>f:3 f>n:4 n>c', 'コードにする｜テンプレートを Git に置き、変更をレビューします。','対象を決める｜OU とリージョンを選び、試験の OU から始めます。','失敗で止める｜失敗の上限を小さくすると、間違いが広がりません。','自動で追加する｜OU に入ったアカウントに、自動で展開します。'),
 code=code('AWS CloudFormation StackSets','監視のロールを組織に展開する','Workloads の OU の全アカウントに同じロールを作り、新しいアカウントにも自動で展開するテンプレート','yaml','''
MonitoringRole:
  Type: AWS::CloudFormation::StackSet
  Properties:
    StackSetName: monitoring-role
    PermissionModel: SERVICE_MANAGED
    CallAs: DELEGATED_ADMIN
    Capabilities: [CAPABILITY_NAMED_IAM]
    AutoDeployment:
      Enabled: true
      RetainStacksOnAccountRemoval: false
    OperationPreferences:
      FailureToleranceCount: 0
      MaxConcurrentCount: 1
    TemplateURL: !Ref RoleTemplateUrl''', (5,'Organizations と連携し、各アカウントのロールを自動で用意します。'), (9,'OU に入った新しいアカウントに、自動で展開します。対象の OU とリージョンは、StackInstancesGroup で指定します。'), (12,'1 つでも失敗すると、次のアカウントに進みません。')),
 table=t('StackSets の 2 つの権限の方法', '比べる点｜サービスマネージドとセルフマネージド', '''必要なロール｜前者は自動、後者は両方のアカウントに自分で作る
対象の指定｜前者は組織と OU、後者はアカウント番号
新しいアカウント｜前者は自動の展開、後者は手で追加
組織の外のアカウント｜前者は不可、後者は可
管理アカウント｜前者では展開されない。別のスタックで作る''', 2, '「スタックを残す」設定にすると、アカウントが OU を離れてもリソースは残ります。ただし、StackSets の管理からは外れます。監視のロールなど、離れた後に残してはいけない物は、削除の設定にします。'),
 quiz=[q('みなと商店は、Organizations の OU に入るすべてのアカウントに、同じ IAM ロールを自動で作ります。各アカウントで事前の作業はしません。どうすべきですか。','サービスマネージドの権限の StackSets で、OU を対象に自動デプロイを有効にする','必要なロールは自動で用意され、OU に入ったアカウントにも展開されます','セルフマネージドの権限の StackSets を使う｜各アカウントに、先に実行ロールを作る作業が必要です','AWS RAM で、IAM ロールを共有する｜IAM ロールは、RAM で共有できるリソースではありません','1 つのアカウントのスタックを、手でコピーする｜手の作業が残り、新しいアカウントで漏れます'),
  q('みなと商店は、組織のルートを対象にサービスマネージドの StackSets を展開しました。管理アカウントにだけ、リソースがありません。理由はどれですか。','サービスマネージドの StackSets は、管理アカウントには展開しない','管理アカウントにも必要な場合は、通常のスタックを別に作ります','管理アカウントでは、CloudFormation を使えない｜管理アカウントでも、通常のスタックは作れます','展開は、アカウントの名前の順番で終わる｜順番ではなく、対象に含まれないことが理由です','SCP が、管理アカウントでの作成を拒否した｜SCP は、管理アカウントには効きません')])

D.case(2, '', wrong='作ってから間違いに気付く', right='Guard と cfn-lint で検査する',
 when='テンプレートのレビューの負担',
 need='書き方の間違いと、危険な設定を、デプロイの前に見つけたい',
 prob='公開のバケットのテンプレートが、レビューを 3 回通過した',
 key='「テンプレートが自社のルールに合うかを、パイプラインで調べる」→ CloudFormation Guard',
 story='テンプレートのレビューは、人が目で見ていました。公開の S3 バケットの設定が、3 回もレビューを通りました。書き方の間違いでデプロイが失敗し、やり直すことも毎週ありました。',
 L=f('d git テンプレート|400 行 0,0; r users 人のレビュー|3 回見落とし 1,0!; s s3 公開のバケット|作られた 2,0!', 'd>r r>s!'),
 R=f('d git テンプレート|変更 0,0; l codebuild cfn-lint|書き方を確認 1,0; g codebuild Guard|ルールを確認 2,0; r users 人のレビュー|設計に集中 2,1', 'd>l l>g g>r'),
 mech=m('デプロイ前のテンプレートの検査の流れ', 'p git 変更を送る|プルリクエスト 0,0; l codebuild cfn-lint|正しく書けたか 2,0; g codebuild Guard|ルールに合うか 4,0; c cfn 変更セット|何が変わるか 4,2; a users 承認|削除と置換を確認 2,2; d cfn デプロイ|決めたロール 0,2',
   'p>l:1 l>g:2 g>c:3 c>a:4 a>d', '書き方を調べる｜cfn-lint が、型や項目名の間違いを見つけます。','ルールを調べる｜Guard が、暗号化などの自社のルールを確かめます。','変更を調べる｜変更セットで、追加、変更、置換、削除を確認します。','人が承認する｜データベースの置換など、影響の大きい変更を見ます。'),
 code=code('AWS CloudFormation Guard','公開のバケットを見つけるルール','すべての S3 バケットに、パブリックアクセスのブロックの 4 つの設定があるかを確かめるルール','text','''
let buckets = Resources.*[
  Type == 'AWS::S3::Bucket' ]

rule s3_no_public when %buckets !empty {
  %buckets.Properties
    .PublicAccessBlockConfiguration {
    BlockPublicAcls == true
    BlockPublicPolicy == true
    IgnorePublicAcls == true
    RestrictPublicBuckets == true
    <<公開は禁止。4 つとも true にする>>
  }
}''', (1,'テンプレートの中から、S3 バケットだけを選びます。'), (4,'バケットがあるときだけ、このルールを調べます。'), (11,'違反のときに表示する説明です。直し方を書きます。')),
 table=t('デプロイの前の確認のツール', 'ツール｜見つける物', '''cfn-lint｜書き方、項目名、値の間違い
CloudFormation Guard｜自社のルールへの違反
変更セット｜追加・変更・置換・削除されるリソース
IAM Access Analyzer のポリシーの検証｜IAM ポリシーの間違いと広い許可
コードのスキャン｜テンプレートに書かれたシークレット''', 1, 'Guard は、CloudFormation のテンプレートだけでなく、Terraform のプランの JSON も調べられます。AWS が公開しているルールの集まりから始め、自社のルールを加えると早く作れます。'),
 quiz=[q('みなと商店は、パイプラインで「すべての S3 バケットは KMS で暗号化する」という自社のルールを確かめます。違反なら、デプロイの前に止めます。どうすべきですか。','CloudFormation Guard のルールを書き、ビルドの段階で実行する','テンプレートの値をルールと比べ、違反があればビルドを失敗にできます','cfn-lint の標準の設定だけを実行する｜書き方の間違いは見つけますが、自社のルールの確認には足りません','Amazon Macie でバケットを調べる｜作られた後の、データの内容を調べるサービスです','デプロイの後に、Config ルールで調べる｜違反は見つかりますが、作られることは止められません'),
  q('みなと商店のテンプレートは、cfn-lint と Guard に合格しました。しかしデプロイすると、本番のデータベースが新しく作り直され、データが消えました。どの確認で防げましたか。','変更セットで、データベースの「置換」を確認してから承認する','変更セットは、実行の前に、置換や削除されるリソースを表示します','cfn-lint を、2 回実行する｜書き方は正しいため、何度実行しても見つかりません','Guard のルールで、暗号化を確認する｜暗号化の確認では、置換の影響は分かりません','CloudTrail で、デプロイの操作を記録する｜後で調べられますが、データの消失は防げません')])

D.case(3, '', wrong='パイプラインだけで確認', right='CloudFormation Hooks で強制する',
 when='パイプラインを通らないデプロイ',
 need='どこからデプロイしても、同じルールで止めたい',
 prob='急ぎの変更 5 件が、手元の端末から直接デプロイされた',
 key='「CloudFormation の操作のたびに、Guard のルールを強制」→ CloudFormation Hooks（Guard Hook）',
 story='パイプラインの確認は、よく動いていました。しかし急ぎの変更 5 件は、開発担当の手元の端末から直接デプロイされていました。パイプラインを通らなければ、確認も通りません。',
 L=f('p codepipeline パイプライン|Guard で確認 0,0; d device 手元の端末|直接デプロイ 1,0!; c cfn 本番|確認なし 2,0!', 'd>c!'),
 R=f('p codepipeline パイプライン|先に確認 0,0; h shield Guard Hook|必ず確認 1,0; c cfn 本番|合格だけ 2,0; d device 手元の端末|同じ確認 1,1', 'p>h h>c d>h'),
 mech=m('Guard Hook がデプロイを検査する流れ', 'r s3 ルールのファイル|バージョンを固定 0,0; h shield Guard Hook|全アカウントに 2,0; o cfn スタックの操作|作成・更新 4,0; j config 判定|違反なら停止 4,2; l s3 結果のログ|理由を確認 2,2; w users 直す|テンプレートを修正 0,2',
   'r>h:1 h>o:2 o>j:3 j>l:4 l>w', 'ルールを置く｜S3 に Guard のルールを置き、オブジェクトのバージョンを固定します。','フックを配る｜StackSets で、すべてのアカウントとリージョンに設定します。','操作の前に調べる｜どこから実行しても、CloudFormation がフックを呼び出します。','止めるか、警告する｜FAIL なら操作を止め、WARN なら続けて知らせます。'),
 code=code('AWS CloudFormation Hooks','Guard Hook を有効にする','S3 に置いた Guard のルールを、スタックとリソースの作成・更新のたびに確かめる設定','yaml','''
SecurityHook:
  Type: AWS::CloudFormation::GuardHook
  Properties:
    Alias: Minato::Security::Baseline
    HookStatus: ENABLED
    FailureMode: FAIL
    TargetOperations: [STACK, RESOURCE]
    TargetFilters:
      Actions: [CREATE, UPDATE]
    RuleLocation:
      Uri: s3://minato-rules/base.guard
      VersionId: !Ref RuleVersion
    LogBucket: minato-hook-logs
    ExecutionRole: !GetAtt HookRole.Arn''', (6,'違反があると、操作を止めます。最初は WARN で影響を調べます。'), (7,'スタックの全体と、リソースごとの両方で確かめます。'), (12,'ルールのファイルのバージョンを固定し、知らない変更を防ぎます。')),
 table=t('同じルールを、どこで確かめるか', '場所｜特徴', '''手元の端末｜最も早い。使うかどうかは担当者しだい
パイプライン｜変更のたびに確認。通らない方法もある
CloudFormation Hooks｜CloudFormation の操作すべてで強制
SCP｜どの方法でも、API の操作を拒否
AWS Config｜作られた後の違反と、後からの変更を検出''', 2, '早い段階の確認は、直す手間を減らします。後ろの段階の確認は、漏れを防ぎます。1 つを選ぶのではなく、重ねて使います。Hooks は、CloudFormation と Cloud Control API の操作だけが対象です。'),
 quiz=[q('みなと商店は、パイプラインでも手元の端末でも、CloudFormation のスタックを作るときに、必ず自社の Guard のルールで確認し、違反なら止めます。どうすべきですか。','Guard Hook を、失敗のモード FAIL で全アカウントに有効にする','CloudFormation の側で確認するため、どこから実行しても同じように止まります','開発担当に、Guard を手元で実行するよう頼む｜実行を忘れたり、省いたりすることを防げません','パイプラインの Guard の確認を、2 回にする｜パイプラインを通らないデプロイには効きません','AWS Config のコンフォーマンスパックを配る｜作られた後の検出で、作成は止まりません'),
  q('みなと商店は、新しい Guard Hook を本番に入れます。今あるスタックの更新を急に止めずに、違反の数を先に調べます。どうすべきですか。','失敗のモードを WARN にして結果を集め、直した後に FAIL に変える','操作を続けながら違反を記録でき、影響を調べてから強制できます','最初から FAIL にして、エラーを数える｜違反のあるスタックの更新が、すぐに止まります','フックを無効にして、影響を調べる｜確認が動かないため、結果を集められません','すべてのスタックを削除して、作り直す｜業務とデータに大きな影響があります')])

D.case(4, '', wrong='状態ファイルを端末に置く', right='Terraform の状態を S3 で保護する',
 when='かもめ食品の Terraform の引き継ぎ',
 need='Terraform も、CloudFormation と同じ安全さで使いたい',
 prob='状態ファイルが Git にあり、データベースのパスワードが読めた',
 key='「Terraform の状態を、暗号化とロックで安全に共有」→ S3 バックエンド',
 story='かもめ食品は、Terraform を使っていました。状態ファイルは Git のリポジトリにあり、中にはデータベースのパスワードがそのまま入っていました。担当者 2 人が同時に実行し、ネットワークの設定が壊れたこともあります。',
 L=f('t git 状態ファイル|パスワードあり 0,0!; u users 2 人が同時に|上書き 1,0!; v vpcsvc ネットワーク|設定が壊れた 2,0!', 't>u! u>v!'),
 R=f('g git コード|状態は置かない 0,0; p codebuild 実行環境|短い認証情報 1,0; v vpcsvc ネットワーク|決めた変更だけ 2,0; s s3 状態ファイル|暗号化とロック 1,1', 'g>p p>v s>p'),
 mech=m('Terraform の状態ファイルとロールの構成', 'g git プルリクエスト|コードの変更 0,0; r role 実行のロール|OIDC で取得 2,0; p codebuild terraform plan|差分を保存 4,0; c codebuild ルールの確認|Guard など 4,2; a users 承認|差分を見る 2,2; s s3 状態を更新|ロックする 0,2',
   'g>r:1 r>p:2 p>c:3 c>a:4 a>s', '変更を提案する｜コードだけを Git に置きます。','短い権限を使う｜OIDC でロールを引き受け、長く使うキーを持ちません。','差分を調べる｜プランを JSON にして、ルールに合うかを確かめます。','承認して適用する｜承認したプランだけを、1 つずつ適用します。'),
 code=code('Terraform','状態ファイルを S3 に保管する','Terraform の状態ファイルを、KMS で暗号化した S3 に置き、同時の実行を防ぐ設定','text','''
terraform {
  backend "s3" {
    bucket       = "minato-tfstate"
    key          = "network/prod.tfstate"
    region       = "ap-northeast-1"
    encrypt      = true
    kms_key_id   = "alias/tfstate"
    use_lockfile = true
  }
}''', (4,'環境とシステムごとに分け、1 つの失敗の影響を小さくします。'), (7,'自社のキーで暗号化し、読める人を限定します。'), (8,'実行の間はロックし、2 人の同時の変更を防ぎます。')),
 table=t('Terraform を安全に使う確認', '対象｜確認すること', '''状態ファイル｜暗号化・バージョニング・読める人の限定
シークレット｜コードに書かず、状態に残さない書き方を選ぶ
実行の権限｜環境ごとのロール・OIDC の短い認証情報
部品（モジュール）｜バージョンを固定し、出所を確かめる
手での変更｜定期的なプランで、ずれを見つける''', 0, '画面に表示しない「sensitive」の設定でも、状態ファイルには値が残ります。RDS のパスワードは Secrets Manager に任せる設定にすると、値が状態ファイルに入りません。'),
 quiz=[q('みなと商店は、Terraform の状態ファイルを、チームで安全に共有します。中には機密の値が入ることがあります。同時の実行も防ぎます。どうすべきですか。','KMS で暗号化した S3 をバックエンドにし、ロックとバージョニングを有効にする','保管中の値を守り、読む人を限定し、同時の変更も防げます','状態ファイルを、Git の非公開リポジトリに置く｜機密の値が履歴に残り、同時の実行も防げません','各担当者の端末に、状態ファイルを置く｜内容がばらばらになり、紛失や上書きが起きます','状態ファイルを、毎回削除する｜Terraform が今あるリソースを把握できなくなります'),
  q('みなと商店は、GitHub Actions から Terraform を実行します。AWS のアクセスキーを GitHub に保存しません。どうすべきですか。','IAM の OIDC プロバイダーを作り、リポジトリとブランチを限定したロールを引き受ける','実行のたびに短い認証情報を受け取るため、長く使うキーは不要です','アクセスキーを、Terraform の変数に書く｜コードや状態ファイルに、キーが残ります','ルートユーザーのキーを、毎日変更する｜ルートのキーは作るべきではなく、保存も必要です','実行環境の IP アドレスだけで許可する｜AWS の API には、認証情報での署名が必要です')])

D.case(5, '', wrong='急ぎの修正をコンソールで', right='ドリフト検出で変更を見つける',
 when='スタックの更新の失敗',
 need='手での変更を見つけ、大事なリソースを間違いから守りたい',
 prob='手で直した SG が、次のデプロイで元の危険な設定に戻った',
 key='「テンプレートと実際の設定の違いを見つける」→ CloudFormation のドリフト検出',
 story='夜中の障害で、担当者がコンソールから SG を直しました。翌週のデプロイで、テンプレートの古い設定に戻り、閉じたはずのポートが開きました。別の日には、スタックの削除でデータベースまで消えかけました。',
 L=f('u users 運用担当|画面で修正 0,0; s sg SG|テンプレートと違う 1,0!; d cfn 次のデプロイ|古い設定に戻る 2,0!', 'u>s! s>d!'),
 R=f('c config ドリフト検出|毎日確認 0,0; g git コードに反映|レビューする 1,0; d cfn デプロイ|同じ設定 2,0; p shield 保護|削除と置換を禁止 2,1', 'c>g g>d p>d'),
 mech=m('ドリフトを検出し、テンプレートに合わせる流れ', 'd config ドリフト検出|スタックを確認 0,0; w users 理由を調べる|CloudTrail で確認 2,0; f git コードを直す|正しい変更なら 4,0; r cfn 元に戻す|間違いなら更新 4,2; l iam 手の変更を減らす|読み取りだけ 2,2; p shield 保護の設定|大事なリソース 0,2',
   'd>w:1 w>f:2 f>r:3 r>l:4 l>p', '違いを見つける｜テンプレートと、実際の設定を比べます。','変えた人と理由を調べる｜CloudTrail で、いつ、誰が変えたかを確認します。','正しい方にそろえる｜必要な変更はコードに入れ、間違いは元に戻します。','手の変更を減らす｜本番の書き込みは、デプロイのロールだけにします。'),
 table=t('スタックの大事なリソースを守る設定', '設定｜防ぐ物', '''終了保護｜スタックの全体の削除
スタックポリシー｜更新での、決めたリソースの変更や置換
DeletionPolicy: Retain・Snapshot｜削除のときのデータの消失
UpdateReplacePolicy｜置換のときの、古いリソースのデータの消失
サービスロール｜担当者に、リソースを直接作る権限を渡さない''', 1, 'ドリフト検出は、違いを見つけるだけで、自動では直しません。対応していないリソースや項目もあります。StackSets でも、対象のアカウントをまとめて調べられます。'),
 quiz=[q('みなと商店は、CloudFormation で作った SG が、コンソールから変更されていないかを調べます。変更されていれば、期待する値と実際の値を比べます。どうすべきですか。','スタックのドリフト検出を実行する','テンプレートから期待する値と、実際の設定の違いを、リソースごとに表示します','変更セットを作成する｜新しいテンプレートで変わる内容の確認で、手での変更の発見が目的ではありません','cfn-lint を実行する｜テンプレートの書き方だけを調べ、実際のリソースは見ません','スタックを削除して、作り直す｜通信が止まり、違いの内容も分かりません'),
  q('みなと商店の開発担当は、CloudFormation でだけ本番のリソースを変更できるようにします。EC2 や RDS の直接の権限は渡しません。どうすべきですか。','CloudFormation のサービスロールを使い、担当者にはスタックの操作とそのロールの PassRole だけを許可する','リソースの作成は CloudFormation がサービスロールの権限で行います','担当者に AdministratorAccess を付け、注意する｜直接の変更ができ、権限も大きすぎます','担当者に、読み取りの権限だけを付ける｜スタックの更新もできなくなります','スタックに、終了保護を付ける｜スタックの削除は防ぎますが、直接の変更は防げません')])

D.case(6, '', wrong='好きな名前のタグを付ける', right='タグポリシーで表記を統一する',
 when='費用と所有者の調査',
 need='部門、費用の担当、環境で、リソースをまとめて見たい',
 prob='「env」「Env」「環境」など、同じ意味のタグが 14 種類あった',
 key='「組織でタグのキーの大文字と小文字、値をそろえる」→ タグポリシー',
 story='「この EC2 は誰の物ですか」と聞いても、誰も答えられません。タグは付いていましたが、「env」「Env」「環境」など、同じ意味の名前が 14 種類もありました。集計も、まとめての操作もできません。',
 L=f('u users 各チーム|自由に付ける 0,0; t ec2 タグ|14 種類の名前 1,0!; r cloudwatch 集計|できない 2,0!', 'u>t t>r!'),
 R=f('u users 各チーム|決めた名前 0,0; p orgs タグポリシー|キーと値を確認 1,0; t ec2 リソース|同じ名前 2,0; r config 違反の一覧|組織で確認 1,1', 'u>p p>t p>r'),
 mech=m('タグポリシーを組織に適用する流れ', 'd users キーを決める|用途から選ぶ 0,0; p orgs タグポリシー|OU に付ける 2,0; r config 違反の報告|今の状態 4,0; f lambda 直す|まとめて変更 4,2; e shield 強制する|違う値を拒否 2,2; c trustedadvisor 費用と操作|タグで集計 0,2',
   'd>p:1 p>r:2 r>f:3 f>e:4 e>c', 'キーを決める｜部門、コストセンター、環境、所有者、データの分類などを選びます。','組織に配る｜タグポリシーで、キーの書き方と値を決めます。','報告を見る｜違反のリソースを、組織全体で一覧にします。','直してから強制する｜対象のリソースの種類を選び、違う値の操作を拒否します。'),
 code=code('AWS Organizations','環境のタグのポリシー','Environment というタグのキーの書き方と値をそろえ、EC2 では違う値の操作を拒否するタグポリシー','json','''
{
  "tags": {
    "Environment": {
      "tag_key": {
        "@@assign": "Environment"},
      "tag_value": {
        "@@assign": ["prod", "stg", "dev"]},
      "enforced_for": {
        "@@assign": ["ec2:instance"]}
    }
  }
}''', (5,'キーの大文字と小文字を、この形にそろえます。'), (7,'使える値です。ほかの値は違反になります。'), (9,'EC2 で、違う値のタグを付ける操作を拒否します。最初は付けず、報告だけで始めます。')),
 table=t('タグの種類と使い道', 'タグ｜使い道', '''Environment（環境）｜本番と開発で、違う操作と保護をする
CostCenter（コストセンター）｜費用を部門ごとに集計する
Owner（所有者）｜違反や障害の連絡先が分かる
DataClass（データの分類）｜機密のデータの保護を決める
System（システム）｜関係するリソースをまとめる''', 0, 'タグには、個人情報やシークレットを入れません。多くの人と、請求のデータから見えるためです。コスト配分タグは、請求の側で有効にした後の費用から集計できます。'),
 quiz=[q('みなと商店は、組織のすべてのアカウントで、タグのキーを「Environment」にそろえ、値を 3 つに限定します。違反のリソースも一覧にします。どうすべきですか。','Organizations のタグポリシーを作り、OU に付ける','キーの書き方と値を組織で決め、違反を報告し、必要なら強制もできます','各チームに、メールで名前を知らせる｜守られたかを確認できず、違反も防げません','AWS Budgets で、費用の予算を作る｜費用の通知で、タグの書き方は決められません','CloudWatch のダッシュボードを作る｜メトリクスの表示で、タグの確認はできません'),
  q('みなと商店は、Environment を対象にタグポリシーの強制を有効にしました。それでも、タグがまったくない EC2 を作れます。理由はどれですか。','タグポリシーの enforced_for は、付いたタグの値を確かめ、タグがないことは拒否しない','タグを必須にするには、SCP や IaC の必須タグの確認を組み合わせます','タグポリシーは、管理アカウントだけに効く｜OU に付けると、メンバーアカウントに効きます','EC2 は、タグポリシーに対応していない｜EC2 のインスタンスは、強制の対象にできます','タグは、作成の 1 年後に確認される｜タグの操作のときに確認されます')])

D.case(7, '', wrong='後で付ければよい', right='SCP でタグ付けを必須にする',
 when='タグのないリソースの増加',
 need='タグのないリソースを、作れないようにしたい',
 prob='所有者の分からないリソースが、毎月 60 個増えた',
 key='「決めたタグがないリソースの作成を拒否」→ aws:RequestTag を使う SCP',
 story='タグの名前はそろいました。しかし、付けること自体を忘れます。「後で付ける」と言われたリソースが、毎月 60 個も増えていきました。',
 L=f('u users 開発担当|後で付ける 0,0; e ec2 タグなし|毎月 60 個 1,0!; o users 所有者|分からない 2,0!', 'u>e! e>o!'),
 R=f('u users 開発担当|作るときに付ける 0,0; h cfn IaC の確認|足りないと停止 1,0; e ec2 タグのあるリソース|作成できる 2,0; s shield SCP|直接の作成も拒否 1,1', 'u>h h>e s>e'),
 mech=m('タグの強制・検出・保護の構成', 't git 共通のタグ|スタックで付ける 0,0; h cfn 必須タグの確認|フックや Terraform 2,0; s shield SCP|タグなしを拒否 4,0; d iam 変更の制限|後から消せない 4,2; c config 残りを探す|required-tags 2,2; l lambda 直す|自動で補う 0,2',
   't>h:1 h>s:2 s>d:3 d>c:4 c>l', 'まとめて付ける｜スタックのタグは、対応するリソースに自動で付きます。','IaC で確かめる｜タグポリシーの必須のキーを、作る前に確認します。','直接の作成も拒否する｜SCP で、タグのないリクエストを拒否します。','消させない｜認可に使うタグは、変更と削除も制限します。'),
 code=code('AWS Organizations','タグのない EC2 を作らせない SCP','CostCenter のタグがない EC2 の起動を拒否し、起動した後の、このタグの削除も拒否します','json','''
[{
  "Effect": "Deny",
  "Action": "ec2:RunInstances",
  "Resource": "arn:aws:ec2:*:*:instance/*",
  "Condition": {"Null": {
    "aws:RequestTag/CostCenter": "true"}}
}, {
  "Effect": "Deny",
  "Action": "ec2:DeleteTags",
  "Resource": "arn:aws:ec2:*:*:instance/*",
  "Condition": {"ForAnyValue:StringEquals": {
    "aws:TagKeys": ["CostCenter"]}}
}]''', (4,'インスタンスだけを対象にします。「*」にすると、AMI やサブネットにもタグが必要になり、必ず失敗します。'), (6,'リクエストに CostCenter のタグがなければ、拒否します。'), (12,'このタグを消す操作を拒否します。')),
 table=t('タグを必須にする方法', '方法｜特徴', '''SCP の aws:RequestTag｜対応する API で、タグのない作成を拒否
タグポリシーの必須キー｜CloudFormation、Terraform、Pulumi で確認
CloudFormation Guard｜テンプレートのタグを、パイプラインで確認
Config の required-tags｜作られた後に、タグのないリソースを見つける
Tag Editor｜今あるリソースを探し、まとめてタグを付ける''', 1, 'CloudFormation の必須タグの確認は、AWS::TagPolicies::TaggingComplianceValidator のフックを有効にして使います。Terraform では、AWS プロバイダーの設定で有効にします。警告だけにするか、止めるかを選べます。'),
 quiz=[q('みなと商店は、どの方法でも、CostCenter のタグがない EC2 インスタンスの起動を拒否します。アカウントの管理者にも適用します。どうすべきですか。','aws:RequestTag/CostCenter が null の RunInstances を拒否する SCP を付ける','API のリクエストの時点で確かめるため、CLI でもコンソールでも拒否できます','AWS Config の required-tags を有効にする｜タグのないリソースは見つかりますが、起動は止まりません','コスト配分タグを有効にする｜費用の集計に使えるようになりますが、必須にはなりません','毎週、Tag Editor でタグを付ける｜後から付ける作業で、起動は防げません'),
  q('みなと商店は、次の SCP を付けました。正しいタグを付けても、EC2 を起動できません。原因はどれですか。','AMI など、タグを付けないリソースでも拒否される','Resource を instance の ARN に限定します','SCP では、Null の条件を使えない｜拒否の条件として使えます','RunInstances では、タグを付けられない｜起動のリクエストで、同時にタグを指定できます','CostCenter は、AWS の予約された名前である｜予約された接頭辞は aws: で、この名前は使えます',
   code=code('','','','json','''
{"Effect": "Deny", "Resource": "*",
 "Action": "ec2:RunInstances",
 "Condition": {"Null":
  {"aws:RequestTag/CostCenter": "true"}}}'''))])

D.case(8, '', wrong='サーバーの名前を手で並べる', right='リソースグループでまとめて操作',
 when='緊急のパッチの適用',
 need='環境ごとにリソースをまとめ、同じ操作を安全に行いたい',
 prob='手で作った一覧に 13 台の漏れがあり、パッチが当たらなかった',
 key='「環境や部門のタグでリソースをまとめ、一括で操作」→ AWS Resource Groups と Systems Manager',
 story='緊急のパッチを当てる日、担当者は表計算の一覧を使いました。Auto Scaling で増えた 13 台は、一覧にありません。開発の環境で試す前に、本番に当てた物もありました。',
 L=f('l users 手の一覧|先月の物 0,0; s ssm パッチ|一覧だけ 1,0!; e ec2 13 台|漏れた 2,0!', 'l>s s>e!'),
 R=f('g ec2 タグのグループ|自動で更新 0,0; s ssm パッチ|開発から本番へ 1,0; e ec2 すべての台|漏れなし 2,0; a cloudwatch 状態の確認|グループごと 1,1', 'g>s s>e s>a'),
 mech=m('タグベースのリソースグループの使い方', 't ec2 タグ|環境とシステム 0,0; g config リソースグループ|タグで検索 2,0; d ssm 開発で試す|Environment=dev 4,0; p ssm 本番に適用|少しずつ 4,2; r cloudwatch 結果|グループで見る 2,2; c trustedadvisor 費用|部門で集計 0,2',
   't>g:1 g>d:2 d>p:3 p>r:4 r>c', 'タグを付ける｜環境、システム、所有者のタグを使います。','グループを作る｜タグの条件に合うリソースが、自動で入ります。','開発で試す｜同じ手順を、先に開発のグループで試します。','本番に広げる｜同時に行う台数と、失敗の上限を決めます。'),
 table=t('タグを使うセキュリティの機能', '機能｜使い方', '''IAM の ABAC｜人とタグが同じリソースだけを許可
Systems Manager｜タグの対象に、パッチや設定を適用
AWS Backup｜タグの付いたリソースを、自動で保護
Firewall Manager｜タグの付いたリソースだけに、ポリシーを適用
GuardDuty・Security Hub の対応｜タグで重要度と連絡先を決める''', 1, 'タグを保護や権限の条件に使う場合、タグを変えられる人は、保護を外せる人と同じです。IAM と SCP で、タグの変更を限定します。'),
 quiz=[q('みなと商店は、本番と開発の EC2 を分けて、パッチを適用します。Auto Scaling で増えた台も、自動で対象にします。どうすべきですか。','Environment のタグでグループを作り、Systems Manager の対象に指定する','起動のときに付くタグで選ばれるため、台数が変わっても漏れません','インスタンス ID の一覧を、毎月更新する｜更新の間に増えた台が漏れます','すべての EC2 に、同時にパッチを適用する｜開発で試す前に、本番に影響が出ます','本番の EC2 を、手で 1 台ずつ更新する｜時間がかかり、漏れや違いも起きます'),
  q('みなと商店の AWS Backup は、Backup=true のタグで対象を選びます。開発担当が本番の DB のタグを消し、バックアップが止まりました。どう防ぐべきですか。','本番の DB で、このタグの変更と削除を SCP などで拒否し、担当のロールだけを例外にする','保護の条件になるタグは、保護の設定そのものと同じように守ります','タグの名前を、長くする｜名前を変えても、同じように削除できます','バックアップの保持期間を、短くする｜対象から外れる問題は解決しません','DB の Multi-AZ を有効にする｜障害への備えで、バックアップの代わりにはなりません')])

D.case(9, '', wrong='各チームが WAF を設定', right='Firewall Manager で WAF を適用',
 when='新しいサイトの公開',
 need='すべての公開サイトに、同じ WAF のルールを自動で付けたい',
 prob='公開中の ALB 31 台のうち 7 台に、WAF がなかった',
 key='「組織のすべての ALB と CloudFront に、WAF を強制」→ AWS Firewall Manager',
 story='WAF のルールは、とてもよくできました。しかし、付けるのは各チームの仕事です。公開中の ALB 31 台を調べると、7 台には付いていません。新しいサイトの公開日に、忘れられていました。',
 L=f('t users 各チーム|自分で付ける 0,0; w waf WAF|忘れる 1,0!; a alb 7 台の ALB|保護なし 2,0!', 't>w! w>a!'),
 R=f('f fwm Firewall Manager|組織のポリシー 0,0; w waf WAF|自動で付ける 1,0; a alb すべての ALB|新しい物も 2,0; s securityhub 違反の一覧|中央で確認 1,1', 'f>w w>a w>s'),
 mech=m('Firewall Manager の WAF ポリシーの構成', 'p fwm 管理者のアカウント|組織で委任 0,0; o orgs 対象を決める|OU・タグ・種類 2,0; r waf ルール|最初と最後 4,0; m config 違反を見つける|Config を使用 4,2; x fwm 自動で直す|WAF を付ける 2,2; t users 各チーム|自分のルールも追加 0,2',
   'p>o:1 o>r:2 r>m:3 m>x:4 x>t', '管理者を決める｜組織で、Firewall Manager の管理者のアカウントを指定します。','対象を決める｜アカウント、OU、リソースの種類、タグで選びます。','中央のルールを置く｜最初と最後のルールは、各チームでは変更できません。','自動で直す｜最初は違反の確認だけにし、その後に自動の修復を有効にします。'),
 table=t('Firewall Manager のポリシーの種類', '種類｜できること', '''AWS WAF｜ALB、CloudFront、API Gateway に共通のルール
Shield Advanced｜対象のリソースを、まとめて保護に入れる
セキュリティグループ｜共通の SG の適用・広い許可の監査・未使用の整理
ネットワーク ACL｜最初と最後のルールを、サブネットに適用
Network Firewall・DNS Firewall｜VPC に、同じ通信の制限を適用''', 0, '使う前に、3 つの準備が必要です。Organizations のすべての機能、Firewall Manager の管理者のアカウント、対象のアカウントとリージョンの AWS Config です。Config が動いていないアカウントでは、対象のリソースを見つけられません。'),
 quiz=[q('みなと商店は、組織の今ある ALB と、これから作る ALB のすべてに、同じ WAF のルールを付けます。各チームは、自分のルールも追加できます。どうすべきですか。','Firewall Manager の WAF ポリシーで、組織を対象にし、自動の修復を有効にする','新しいリソースも自動で対象になり、中央のルールの間に、チームのルールを置けます','WAF のルールを、RAM で共有する｜共有しても、ALB への適用は自動になりません','各チームに、テンプレートを配る｜使い忘れると、WAF のない ALB ができます','GuardDuty を、すべてのアカウントで有効にする｜脅威の検出で、WAF は付けられません'),
  q('みなと商店の Firewall Manager のポリシーは、27 アカウントで動いています。合併した 1 つのアカウントだけ、ALB が一覧に出ません。最初に確かめるべき物はどれですか。','そのアカウントとリージョンで、AWS Config が有効か','Firewall Manager は、Config の記録でリソースと違反を見つけます','ALB の証明書の期限｜期限は、対象のリソースを見つけることに影響しません','WAF のルールの数｜ルールの数で、アカウントの一覧は変わりません','そのアカウントの、ルートユーザーの MFA｜重要な設定ですが、リソースの発見には使いません')])

D.case(10, '', wrong='確認の日だけ SG を直す', right='Firewall Manager で SG を監査する',
 when='SG の 3 回目の確認',
 need='危険な SG の許可を、組織全体で見つけて直し続けたい',
 prob='直した SSH の全開放が、2 か月で 18 個に戻った',
 key='「組織の SG の広すぎる許可を監査し、自動で修復」→ Firewall Manager の SG のコンテンツ監査ポリシー',
 story='SG の全開放は、分野 3 で直しました。しかし、合併した会社も含めて確認すると、22 番ポートの全開放が 18 個に戻っていました。人の確認は、終わった瞬間から古くなります。',
 L=f('c users 年 1 回の確認|その日だけ 0,0; s sg SSH の全開放|18 個に増加 1,0!; e ec2 サーバー|外から届く 2,0!', 'c>s s>e!'),
 R=f('f fwm 監査ポリシー|いつも確認 0,0; s sg 違反の SG|ルールを削除 1,0; e ec2 サーバー|外から届かない 2,0; b sg 共通の SG|自動で付ける 1,1', 'f>s s>e b>e'),
 mech=m('SG の 3 種類のポリシー', 'a fwm 管理者のアカウント|ポリシーを作る 0,1; c sg 共通の SG|全部の EC2 に 2,0; x sg 内容の監査|広い許可を検出 2,1; u sg 使用の監査|未使用と重複 2,2; r fwm 自動で直す|違反を削除 4,1; n securityhub 結果|組織で確認 4,2',
   'a>c:1 a>x:2 x>r:3 a>u:4 r>n', '共通の物を付ける｜決めた SG を、対象の EC2 や ENI に付けます。','内容を調べる｜許可してよいルールと、禁止のルールで調べます。','違反を直す｜確認の期間の後に、自動の修復を有効にします。','使用を調べる｜使っていない SG と、重なっている SG を整理します。'),
 table=t('中央から設定を配る方法の選び方', '方法｜向いている物', '''Firewall Manager｜WAF、SG、ファイアウォールの適用と修復
StackSets｜ロールや通知など、どんなリソースでも作れる
Systems Manager State Manager｜サーバーの中の設定
Organizations のポリシー｜操作の上限とサービスの設定
Config のコンフォーマンスパック｜検出のルールと修復をまとめて配る''', 0, '内容の監査では、「22 番を 0.0.0.0/0 に許可してはいけない」などの、用意されたルールも使えます。自動の修復は、業務の通信を止めることもあります。違反の一覧を見て、必要な例外を決めてから有効にします。'),
 quiz=[q('みなと商店は、組織のすべての SG で、22 番ポートを 0.0.0.0/0 に許可するルールを見つけ、自動で削除します。新しいアカウントも対象です。どうすべきですか。','Firewall Manager の SG のコンテンツ監査ポリシーと、自動の修復を使う','中央の 1 つのポリシーで、違反の検出と修復を続けられます','Firewall Manager の、SG の使用の監査ポリシーを使う｜未使用と重複の SG を整理する機能で、許可の内容は調べません','VPC フローログを有効にする｜通信は記録されますが、SG は直りません','すべての SG を、1 つの SG に変える｜必要な通信の違いを表せず、許可が広くなります'),
  q('みなと商店は、共通の SG を全アカウントの EC2 に付けるポリシーを作りました。監視用のサーバーだけは除きます。最も管理の少ない方法はどれですか。','ポリシーの範囲で、監視用のタグが付いたリソースを除外する','タグで対象を決めると、同じポリシーの中で例外を表せます','監視用のサーバーを、別の組織に移す｜大きな変更で、ほかの一元管理も失います','ポリシーを作らず、手で SG を付ける｜漏れと違いが起き、続けて管理できません','監視用のサーバーの Config を停止する｜Config はアカウントの単位で、記録も失われます')])

D.case(11, '', wrong='開発者に管理者権限を渡す', right='Service Catalog で製品を提供する',
 when='新しい分析環境の申請',
 need='強い権限を渡さずに、安全な環境を自分で作れるようにしたい',
 prob='環境の申請に平均 9 日かかり、急ぐ人に管理者権限を渡した',
 key='「利用者に作成の権限を渡さず、承認した構成だけを起動」→ AWS Service Catalog の起動制約',
 story='分析の環境がほしい人は、申請して 9 日待ちます。待てない人には、管理者権限を渡していました。その結果、暗号化のないデータベースや、公開のノートブックが作られました。',
 L=f('u users 分析の担当|9 日待つ 0,0; i iam 管理者権限|何でも作れる 1,0!; r redshift 分析環境|暗号化なし 2,0!', 'u>i! i>r!'),
 R=f('u users 分析の担当|製品を選ぶ 0,0; c cfn Service Catalog|承認した構成 1,0; r redshift 分析環境|安全な設定 2,0; l role 起動のロール|作る権限 1,1', 'u>c c>r l>c'),
 mech=m('Service Catalog の起動制約の構成', 'a git 製品を作る|テンプレートとバージョン 0,0; p cfn ポートフォリオ|制約を付ける 2,0; s orgs 組織に共有|OU を選ぶ 4,0; u users 選んで起動|製品の権限だけ 4,2; r role 起動のロール|リソースを作る 2,2; v cloudtrail 記録|誰が作ったか 0,2',
   'a>p:1 p>s:2 s>u:3 u>r:4 r>v', '製品を作る｜CloudFormation や Terraform の構成を、バージョンを付けて登録します。','制約を付ける｜選べる値と、作るときのロールを決めます。','共有する｜ポートフォリオを OU に共有し、使う人を決めます。','起動する｜リソースは、利用者でなく起動のロールの権限で作られます。'),
 table=t('Service Catalog の制約', '制約｜決めること', '''起動制約｜リソースを作るときに使う IAM ロール
テンプレート制約｜選べる値（例：インスタンスの種類）
通知制約｜作成や変更を知らせる SNS のトピック
スタックセット制約｜展開するアカウントとリージョン
タグ更新制約｜作った後の、タグの変更を許可するか''', 0, '別のアカウントに共有したポートフォリオは、元の変更が自動で反映されます。起動のロールは、各アカウントに同じ名前で作り、ロールの名前で指定すると、それぞれのアカウントのロールが使われます。'),
 quiz=[q('みなと商店の分析の担当者は、承認された構成のデータベースを自分で作ります。RDS や KMS を作る権限は、担当者に渡しません。どうすべきですか。','Service Catalog の製品に起動制約を付け、専用の IAM ロールで作成する','担当者には製品を起動する権限だけを渡し、リソースの作成はロールの権限で行えます','担当者に、CloudFormation と RDS のすべての権限を渡す｜承認していない構成も作れるようになります','テンプレート制約だけを付ける｜選べる値は限定できますが、作成の権限は担当者にも必要です','AWS RAM で、RDS の作成の権限を共有する｜RAM はリソースの共有で、作成の権限は渡せません'),
  q('みなと商店は、Service Catalog のポートフォリオを OU に共有しました。使うアカウントで製品は見えますが、担当者が起動できません。IAM の権限は正しく設定しています。確かめるべき物はどれですか。','使うアカウントで、担当者のロールにポートフォリオのアクセスを与えたか','共有しても利用者の許可は引き継がれないため、使う側のアカウントで設定します','製品のテンプレートに、コメントがあるか｜コメントは、起動の権限に影響しません','担当者の端末に、cfn-lint があるか｜起動は AWS の中で行われ、端末のツールは不要です','元のアカウントの、ルートユーザーの MFA｜重要ですが、製品の起動の許可とは関係がありません')])

D.case(12, '', wrong='アカウントごとに複製', right='AWS RAM で組織内に共有する',
 when='ネットワークの整理',
 need='サブネットや Transit Gateway を、組織の中だけで共有したい',
 prob='間違った番号のアカウントに、Transit Gateway を共有していた',
 key='「VPC のサブネットを、別のアカウントと共有」→ AWS Resource Access Manager（AWS RAM）',
 story='アカウントが増えるたびに、同じようなネットワークを作っていました。Transit Gateway は RAM で共有していましたが、番号の 1 文字が違う、知らない会社のアカウントに招待を送っていました。',
 L=f('n tgw 共通のネットワーク|手で共有 0,0; w orgs 番号の間違い|知らない会社 1,0!; v vpcsvc 接続|外から届く 2,0!', 'n>w! w>v!'),
 R=f('n tgw 共通のネットワーク|1 つだけ 0,0; r orgs AWS RAM|OU に共有 1,0; v vpcsvc 28 アカウント|使うだけ 2,0; s shield SCP|組織の外を拒否 1,1', 'n>r r>v s>r'),
 mech=m('所有アカウントと参加アカウントの構成', 'e orgs 組織での共有|管理アカウント 0,0; s tgw 共有を作る|リソースと OU 2,0; p iam 管理されたアクセス許可|使える操作 4,0; u ec2 使うアカウント|招待は不要 4,2; o vpcsvc 所有者|設定を変更 2,2; x shield 外を禁止|SCP で拒否 0,2',
   'e>s:1 s>p:2 p>u:3 u>o:4 o>x', '組織での共有を有効にする｜組織の中では、招待と承認が不要になります。','相手を OU にする｜番号でなく OU を選ぶと、間違いを防げます。','操作を決める｜使う側ができる操作を、アクセス許可で決めます。','役割を分ける｜共有しても、リソースの所有者は変わりません。'),
 code=code('AWS Organizations','組織の外への RAM の共有を禁止する SCP','組織の外と共有できる設定での作成と変更、外からの招待の承認を、すべて拒否します','json','''
[{
  "Effect": "Deny",
  "Action": [
    "ram:CreateResourceShare",
    "ram:UpdateResourceShare"
  ],
  "Resource": "*",
  "Condition": {"Bool": {
    "ram:RequestedAllowsExternalPrincipals":
      "true"}}
}, {
  "Effect": "Deny",
  "Action": "ram:AcceptResourceShareInvitation",
  "Resource": "*"
}]''', (4,'共有の作成です。組織の外を許可する設定のときだけ、拒否します。'), (9,'「組織の外の相手を許可する」という設定を表します。'), (13,'外のアカウントからの共有の招待も、承認できなくします。組織の中の共有には、招待がないため影響しません。')),
 table=t('RAM で共有した VPC のサブネット', '役割｜できること', '''所有者｜VPC、ルートテーブル、NACL を管理
使う側｜共有のサブネットに、自分の EC2 や RDS を作る
使う側にできないこと｜ルートや、ほかのアカウントのリソースの変更
SG｜使う側は、自分の SG を作って管理
費用｜それぞれが、自分の作ったリソースの費用を払う''', 2, 'サブネットは、同じ組織の中だけで共有できます。Transit Gateway、Route 53 Resolver のルール、AWS Private CA、Aurora、Network Firewall のポリシーなども RAM で共有できます。'),
 quiz=[q('みなと商店は、ネットワークのチームが 1 つの VPC を管理し、各チームは自分のアカウントから、そのサブネットに EC2 を作ります。ルートテーブルは変更させません。どうすべきですか。','AWS RAM で、サブネットを OU に共有する','所有者がネットワークを管理し、使う側はサブネットに自分のリソースだけを作れます','VPC ピアリングで、各チームの VPC を接続する｜各チームが自分の VPC とルートを管理することになります','ネットワークのアカウントの管理者権限を、全員に渡す｜ルートテーブルも変更できるようになります','サブネットを、Service Catalog の製品にする｜製品から新しく作る仕組みで、今あるサブネットの共有ではありません'),
  q('みなと商店は、RAM の共有の相手を、組織の中だけに限定します。各アカウントの管理者が設定を変えても、外とは共有できないようにします。どうすべきですか。','ram:RequestedAllowsExternalPrincipals が true の共有を拒否する SCP を付ける','組織の外を許可する共有の作成と変更を、アカウントの管理者にも禁止できます','共有の名前に「社内用」と付ける｜名前では、外との共有を防げません','共有したリソースに、KMS の暗号化を使う｜データの保護で、共有の相手は制限しません','各アカウントで、RAM の使用を記録する｜共有した後に分かるだけで、防ぐことはできません')])

D.case(13, '', wrong='どの共有も同じ方法', right='リソースごとに共有方法を選ぶ',
 when='共有の方法の一覧作り',
 need='AMI、データ、ネットワークを、それぞれ最小の範囲で共有したい',
 prob='暗号化した AMI を共有したが、12 アカウントで起動できなかった',
 key='「暗号化した AMI を、別のアカウントで起動」→ AMI の共有と、カスタマーマネージドキーの許可',
 story='最後に、共有の方法を一覧にしました。標準の AMI を組織に共有すると、12 アカウントで起動に失敗しました。AMI は見えます。しかし、暗号化のキーを使う許可がなかったのです。',
 L=f('a ec2 標準の AMI|組織に共有 0,0; k kms キー|許可がない 1,0!; e ec2 12 アカウント|起動に失敗 2,0!', 'a>k! k>e!'),
 R=f('a ec2 標準の AMI|OU に共有 0,0; k kms 自社のキー|組織に許可 1,0; e ec2 28 アカウント|起動できる 2,0; x iam 外部の共有|毎日検出 1,1', 'a>k k>e k>x'),
 mech=m('暗号化した AMI を別アカウントと共有する構成', 'k config リソースの種類|方法を選ぶ 0,0; r orgs 相手を決める|OU か組織 2,0; e kms キーの許可|復号とグラント 4,0; i iam 相手の IAM|使う権限 4,2; a iam Access Analyzer|外部を見つける 2,2; d shield 終わったら消す|期限を決める 0,2',
   'k>r:1 r>e:2 e>i:3 i>a:4 a>d', '方法を選ぶ｜RAM、リソースポリシー、AMI の起動の許可などがあります。','相手を絞る｜アカウントの番号より、組織と OU を使います。','キーも許可する｜暗号化したリソースは、KMS のキーの許可も必要です。','使う側でも許可する｜使う側の IAM にも、操作の許可が必要です。'),
 table=t('リソースごとの共有の方法', '共有する物｜方法', '''サブネット・Transit Gateway・Private CA｜AWS RAM
S3・KMS・SQS・シークレット｜リソースポリシー
AMI・EBS スナップショット｜起動や作成の許可と、KMS のキーの許可
承認した構成の作り方｜AWS Service Catalog
データレイクの表｜Lake Formation（RAM を使う）''', 2, 'AWS マネージドキー（aws/ebs など）で暗号化した AMI やスナップショットは、別のアカウントに共有できません。カスタマーマネージドキーで暗号化した物を作り直して共有します。'),
 quiz=[q('みなと商店は、カスタマーマネージドキーで暗号化した AMI を、OU に共有しました。使うアカウントの EC2 は、起動してすぐに停止します。どうすべきですか。','KMS のキーポリシーと使う側の IAM で、復号とグラントの作成を許可する','AMI の許可に加えて、スナップショットを復号するキーの許可が必要です','AMI を、すべての AWS アカウントに公開する｜社内の内容が外に出て、暗号化した AMI は公開もできません','EC2 のインスタンスの種類を、大きくする｜性能の問題ではなく、キーの許可の問題です','使う側の SG で、443 番を許可する｜EBS の復号は、SG の許可とは関係がありません'),
  q('みなと商店は、次の 3 つを別のアカウントに共有します。組み合わせとして正しいものはどれですか。①Transit Gateway ②S3 バケットのデータ ③承認した Web サーバーの構成','①AWS RAM ②バケットポリシー ③AWS Service Catalog','ネットワークのリソース、データ、構成の作り方で、適した方法が違います','①バケットポリシー ②Service Catalog ③RAM｜Transit Gateway には、バケットポリシーを使えません','①Service Catalog ②RAM ③バケットポリシー｜Web サーバーの構成は、バケットポリシーでは配れません','①②③のすべてで、同じ IAM ユーザーを共有する｜長く使う認証情報の共有は、避けるべき方法です')])

G_ = 'https://docs.aws.amazon.com/'
D.src = [('SCS-C03 試験ガイド', GUIDE)] + [(a, G_ + b) for a, b in [
 ('StackSets と組織','AWSCloudFormation/latest/UserGuide/stacksets-orgs-associate-stackset-with-org.html'),
 ('StackSets の自動デプロイ','AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html'),
 ('Guard Hook','cloudformation-cli/latest/hooks-userguide/guard-hooks-activate-hooks.html'),
 ('タグポリシーの例','organizations/latest/userguide/orgs_manage_policies_example-tag-policies.html'),
 ('IaC での必須タグの確認','organizations/latest/userguide/enforce-required-tag-keys-iac.html'),
 ('Firewall Manager のポリシー','waf/latest/developerguide/create-policy.html'),
 ('Firewall Manager と Config','waf/latest/developerguide/enable-config.html'),
 ('SG のコンテンツ監査','waf/latest/developerguide/security-group-policies-audit.html'),
 ('ポートフォリオの共有','servicecatalog/latest/adminguide/catalogs_portfolios_sharing.html'),
 ('Service Catalog の制約','servicecatalog/latest/adminguide/portfoliomgmt-constraints.html'),
 ('RAM の SCP の例','ram/latest/userguide/security-scp.html'),
]]
D.checked = '2026-12-22'
D.h1 = ('CloudFormation・RAM・タグで、', '安全に一貫して展開する')
D.lead = 'CloudFormation StackSets・cfn-lint・CloudFormation Guard・CloudFormation Hooks・Terraform・タグポリシー・AWS Resource Groups・AWS Firewall Manager・AWS Service Catalog・AWS RAM'
D.zones = [('コードとデプロイ', 0, 0, 1, 2), ('タグと中央の適用', 2, 0, 3, 2), ('共有', 4, 0, 5, 2)]
D.arch = [
 A('ln','codebuild','テンプレート',0,0,[2],'目で確認','自動で確認'), A('st','cfn','監視のロール',1,0,[1,5],'手で作成','StackSets'),
 A('tf','git','Terraform',0,1,[4],'状態が Git に','S3 で保護'), A('hk','shield','デプロイ',1,1,[3],'直接もできる','フックで確認'),
 A('tg','ec2','タグ',2,0,[6,7],'14 種類','組織で統一'), A('rg','ssm','まとめての操作',3,0,[8],'手の一覧','タグで選ぶ'),
 A('fw','waf','WAF',2,1,[9],'7 台になし','自動で付ける'), A('sg','sg','SG',3,1,[10],'全開放が 18','自動で直す'),
 A('sc','redshift','分析の環境',4,0,[11],'管理者権限','製品を選ぶ'), A('ra','tgw','ネットワーク',5,0,[12],'外と共有','組織の中だけ'),
 A('am','kms','標準の AMI',4,1,[13],'キーの許可なし','キーも許可')]
D.links = [('ln','st'),('st','tg'),('tg','rg'),('rg','sc'),('sc','ra'),('tf','hk'),('hk','fw'),('fw','sg'),('sg','am')]
D.now_title = 'リソースの作り方が、アカウントで違う'
D.now_note = 'タスク6.2の始まりです。左はコードとデプロイ、中央はタグと中央からの適用、右はアカウントの間の共有です。手での作業が多く、同じはずの設定が違います。番号は、この問題を扱うケースの番号です。'
D.goal_title = 'IaC で、同じ設定を展開する'
D.goal_note = 'タスク6.2の完成図です。テンプレートは cfn-lint と Guard で調べ、StackSets で組織に配ります。デプロイのときも、フックで同じルールを確かめます。タグを組織でそろえ、操作の単位にします。WAF と SG は Firewall Manager で適用します。承認した構成は Service Catalog、ネットワークは RAM で、組織の中だけに共有します。'
D.end_note = 'タスク6.2では、安全で一貫したデプロイを学びました。リソースはコードで作り、書き方、ルール、変更の内容を、デプロイの前に調べます。StackSets は、OU の新しいアカウントにも同じリソースを作ります。タグはポリシーでそろえ、SCP で必須にします。Firewall Manager は、WAF や SG を中央から適用して直します。共有は、リソースに合う方法と、組織の中に限定する設定を選びます。'
D.svcs = [('cfn','CloudFormation StackSets','組織に同じリソースを展開する'),('codebuild','cfn-lint・Guard','テンプレートを自動で調べる'),('shield','CloudFormation Hooks','操作の直前にルールを強制する'),('git','Terraform','状態と権限を守って使う'),('orgs','タグポリシー','キーと値を組織でそろえる'),('config','AWS Resource Groups','タグでリソースをまとめる'),
 ('ssm','AWS Systems Manager','グループに同じ操作を行う'),('fwm','AWS Firewall Manager','WAF と SG を中央から適用する'),('redshift','AWS Service Catalog','承認した構成だけを起動させる'),('tgw','AWS RAM','ネットワークなどを共有する'),('kms','AWS KMS','暗号化したリソースの共有を許可する'),('iam','IAM Access Analyzer','組織の外との共有を見つける')]
D.closing = [('コードで作り、先に調べる','StackSets・Guard・Hooks'),('タグでまとめ、中央で守る','タグポリシー・Firewall Manager'),('範囲を絞って共有する','Service Catalog・AWS RAM')]
D.next = 'タスク 6.3 コンプライアンスの評価'
D.terms = {}
