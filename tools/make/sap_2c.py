# -*- coding: utf-8 -*-
"""SAP-C03 分野2 その3（タスク 2.3：複数アカウントのガバナンス）の原稿。"""
META = dict(id='sap-2c',
 task='2.3',
 title='複数アカウントの統制',
 part_title='分野2 その3',
 task_ja='複数アカウントのガバナンスを設計する',
 hero=('アカウントを増やしても、', '同じ規則を保つ'),
 hero_sub='AWS Organizations・AWS Control Tower・AWS CloudTrail・AWS RAM・AWS Config・AWS Security Hub CSPM・Amazon Inspector・AWS Systems Manager',
 intro='ID と暗号化の設定が決まりました。加工会社を含む 40 アカウントに同じコントロールを適用し、違反を自動で修復する方法を、7 つのケースで学びます。',
 how_title='ガバナンスは、|組織 → 集約 → 自動修復|の順に設計する',
 how=[('1. 組織', 'blue', 'orgs:OU|コントロールの単位 -> controltower:Account Factory|アカウントの作成', ['OU は、同じコントロールの単位で分けます。', 'アカウントは、初期設定済みで作成します。', 'SCP と RCP で、権限の上限を決めます。']), ('2. 集約', 'purple', 'cloudtrail:組織の証跡|全アカウントの操作 -> s3:Amazon S3|ログアーカイブ', ['操作のログを、1 つのバケットに保存します。', 'AI の入力と応答のログも、集約します。', 'ネットワークは、AWS RAM で共有します。']), ('3. 自動修復', 'green', 'config:AWS Config|違反を検出 -> ssm:Automation|設定を修正', ['設定の違反は、AWS Config で検出します。', '決まった違反は、Automation で修復します。', '更新は、Patch Manager で自動化します。'])],
 goal='コントロール付きのアカウントを、1 時間で作成できる構成',
 back='7 つの間違いを直した構成',
 closing=('OU ごとに設定を適用し、', '違反を自動で修復する'),
 rules=[('OU は、コントロールの単位で分ける', '部署ごとではなく、同じ SCP を適用する単位にする'), ('ログは、別のアカウントに保存する', '組織の証跡と、S3 Object Lock を使う'), ('検出と修復を分けて設計する', '検出は AWS Config、修復は Automation')],
 next='次は「分野2 その4・規制とデータの保護」（タスク 2.4）',
 terms={'ガードレールのトレース': 'ガードレールの評価の結果と、入力や応答をブロックした理由を、API の応答で確認できる情報', 'コントロール': 'OU のアカウントに適用する、セキュリティと運用のルール。予防・検出・プロアクティブの 3 種類がある', 'ガードレール': 'Control Tower ではコントロールの前の名前。Bedrock では、入力と応答を検査する Guardrails', '予防コントロール': 'SCP・RCP・宣言型ポリシーで、違反する操作や設定の変更を実行の前に拒否するコントロール', '検出コントロール': 'AWS Config ルールなどで、作成した後のリソースの違反を見つけるコントロール', 'プロアクティブコントロール': 'CloudFormation がリソースを作成する前に、設定を確認して違反を止めるコントロール', 'ベースライン': 'Control Tower が OU のアカウントに配布する、記録や権限の標準の設定', 'ブループリント': 'Account Factory で新しいアカウントに追加の設定を配布するための、登録済みのテンプレート', 'ドリフト': 'Control Tower や CloudFormation を使わない変更で、実際の設定が管理されている設定とずれた状態', 'Account Factory': 'コントロールと標準の設定を適用したアカウントを作成する、AWS Control Tower の機能', 'AFC': 'Account Factory Customization。作成するアカウントに、自社のテンプレートの設定も配布する機能', 'コンフォーマンスパック': 'AWS Config ルールと修復アクションを 1 つのテンプレートにまとめ、アカウントや組織に配布する単位', 'Config アグリゲータ': '複数のアカウントとリージョンの設定と評価の結果を、1 か所に集めて表示する AWS Config の機能', '宣言型ポリシー': 'サービスの設定そのものを組織の単位で決めて維持する、AWS Organizations のポリシーの種類', 'EC2 ポリシー': 'EC2・VPC・EBS の設定（AMI の公開のブロックなど）を組織で固定する、宣言型ポリシーの 1 つ', 'タグポリシー': 'タグのキーと値の表記を組織でそろえ、違反を報告する AWS Organizations のポリシー', 'バックアップポリシー': 'AWS Backup のプランを、OU やアカウントにまとめて配布する AWS Organizations のポリシー', 'FullAWSAccess': 'すべての操作を許可する既定の SCP。外すと、別の SCP で許可した操作だけが使える', '共有 VPC': 'AWS RAM でサブネットをほかのアカウントに共有し、同じネットワークを使わせる VPC', 'AZ ID': 'どのアカウントでも同じ物理的な場所を指す、アベイラビリティーゾーンの識別子（apne1-az4 など）', 'VPC IPAM': '組織の IP アドレスの範囲を計画し、VPC への割り当てと重複を管理する機能', 'VPC Lattice': 'VPC とアカウントをまたいで、サービスどうしの接続と認可を管理するサービス', 'OCSF': 'Open Cybersecurity Schema Framework。セキュリティのログの形式をそろえるオープンな標準', 'Security Lake': 'Amazon Security Lake。複数のサービスのセキュリティのログを OCSF 形式で S3 に集めるサービス', 'CloudTrail Lake': 'CloudTrail のイベントを保存して SQL で検索する機能。新規の受付は終了', '一元化ルール': 'CloudWatch Logs で、組織のアカウントのロググループを、1 つのアカウントに自動でコピーする設定', 'コンプライアンスモード': 'S3 Object Lock のモード。保持期間が終わるまで、ルートユーザーも削除・変更できない', 'CIS': 'Center for Internet Security。AWS の安全な設定の基準（CIS ベンチマーク）を公開する団体', 'CloudFormation Hooks': 'スタックやリソースの作成・更新・削除の前に、設定がルールに合うかを確認する機能', 'ハイブリッドアクティベーション': 'オンプレミスのサーバーを、Systems Manager のマネージドノードとして登録する設定'},
 d_how='''章 タスク 2.3 で問われるのは、組織の構造、ログと設定の集約、リソースの共有、SCP と RCP、コンプライアンスの監視、脆弱性の管理の 6 つです。
章 共通する考え方は、アカウントごとに設定せず、組織か OU の単位で設定することです。後から作るアカウントにも、自動で適用されます。
読 左の列はアカウントを作る前に決めること、中央の列は全アカウントから集める情報、右の列は検出した問題の直し方です。''',
 d_task='''章 AWS Organizations と AWS Control Tower で、アカウントの作成と初期設定を自動化します。
章 組織の証跡・Config アグリゲータ・Security Hub で、全アカウントの情報を専用のアカウントに集約します。
章 AWS Config ルールと Systems Manager で、設定の違反と脆弱性を修復します。
読 ケース 1・5 が組織のコントロール、ケース 2〜4 が集約と共有、ケース 6・7 が検出と修復です。''',
 goal_g='''
 f=controltower:Control Tower Account Factory／アカウントの作成#1 | o=orgs:AWS Organizations／SCP と RCP#5 | . | p=ssm:パッチポリシー／毎晩 2 時に適用#7 | .
 t=cloudtrail:CloudTrail 組織の証跡／操作の記録#2 | b=bedrock:Amazon Bedrock／返品の案内#3 | c=config:Config ルール／違反を自動で修復#6 | e=ec2:Amazon EC2／業務のサーバー#7 | r=ram:AWS RAM／サブネットを共有#4
 l=s3:S3 Object Lock／操作のログ#2 | w=logs:CloudWatch Logs／AI の入力と応答#3 | h=securityhub:AWS Security Hub CSPM／評価とスコア#6 | i=inspector:Amazon Inspector／脆弱性をスキャン#7 | .
 [acct 管理アカウント] f o p [acct 通販アカウント（本番 OU）] t b c e [acct ネットワークアカウント] r [acct ログアーカイブ] l w [acct 監査アカウント] h i
 f>o; o>b dash 上限; p>e; t>l; b>w; c>h; i>e; r>e dash''',
 d_goal='''章 上の段は管理アカウントです。Account Factory が作ったアカウントに、SCP・RCP とパッチポリシーを適用します。
章 中央の段は、本番 OU の通販アカウントです。操作のログ、AI の入力と応答、設定の違反を、それぞれ下の段のアカウントへ送ります。
章 下の段は、ログアーカイブアカウントと監査アカウントです。通販アカウントの管理者は、保存されたログを削除できません。
読 上の段は「作る前に決めること」、中央の段は「アカウントの中で動くこと」、下の段は「集約して確認すること」の順に読みます。
読 点線は、適用される設定です。SCP はアカウント全体の権限の上限になり、AWS RAM は共有 VPC のサブネットを EC2 に使わせます。
読 ほかのメンバーアカウントも同じ構成です。設定の違反の自動修復だけは、本番 OU の 12 アカウントから始めています。''',
 no=('ランタイム', 'リクエスト', 'リソース', 'エンドポイント', 'イメージ', 'エージェント', 'アタッチ', '実行環境', 'トークン', 'ソリューション', 'モニタリング', 'プロビジョニング', '回復力', 'デフォルト', 'ツール', 'インストール', 'パッケージ', 'ハッシュ', 'ベクトル', '埋め込み', 'Macie', 'Config', 'Systems Manager', 'Inspector', 'ロール'))
CASES = [
dict(skill='2.3.1',
 t='|Control Tower|で、コントロール付きのアカウントを作る',
 wrong='部署ごとの OU に手作業で作る',
 right='コントロールの単位で自動作成する',
 need='新しいアカウントを、必要なコントロールと設定を適用した状態で、1 日以内に用意したい',
 cmp='''
 u=users:アプリの担当者／作成を申請 | f+=controltower:Control Tower Account Factory／1 時間で作成 | c-=config:AWS Config／記録が未設定! & r+=config:AWS Config／自動で記録
 k-=doc:作成の手順書／86 項目で 3 週間 | p-=orgs:AWS Organizations／部署ごとの OU & q+=orgs:AWS Organizations／本番・開発などの OU | a=ecs:Amazon ECS／新しいアプリ
 [cloud] f c r p q a [acct 新しいアカウント] c r a
 - u>k; k>c bad; p>a dash
 + u>f; f>r; q>a dash SCP''',
 prob='新しいアカウントの準備に 3 週間かかり、CloudTrail や AWS Config の記録がないアカウントが 6 つ見つかった',
 key='「多数のアカウントを標準の設定で作成」「部門が自分で申請」→ AWS Control Tower の Account Factory',
 kw=('ログの集約と ID の管理が済んだ、マルチアカウント環境を短期間で構築したい', 'AWS Control Tower のランディングゾーン', 'ログアーカイブと監査のアカウントを構成する'),
 d='''場 ID と暗号化の設定が決まりました。次の課題は、その設定を 40 アカウントに同じように適用することです。
場 OU は会社の部署ごとに作っていたので、本番と開発に別の SCP を適用できません。新しいアカウントは、手順書を見ながら手作業で設定していました。
し Control Tower は、Organizations・IAM Identity Center・CloudTrail・AWS Config を組み合わせて、ランディングゾーンを構成します。
し コントロールは、OU の単位で有効にします。みなと商店は、セキュリティ・基盤・本番・開発・検証の 5 つの OU に分け直しました。
ほ Organizations の `CreateAccount` API は、アカウントを作るだけです。ログや AWS Config の設定は、自分で追加します。
試 「すでにある 50 アカウントも、同じコントロールで管理する」→ 既存の OU を Control Tower に登録します。アカウントの作り直しは要りません。
注 管理アカウントには SCP が効きません。組織の管理だけに使い、業務のリソースを作りません。''',
 fig=dict(title='|Account Factory|から、設定済みのアカウントを作る', g='''
 . | i=idc:IAM Identity Center／担当者を割り当て | . | r=role:IAM ロール／担当者の権限
 u=users:アプリの担当者／名前と OU を申請 | f=controltower:Control Tower Account Factory／作成を開始 | s=cfn:CloudFormation StackSets／ベースラインを配布 | c=config:AWS Config／設定を記録
 . | o=orgs:AWS Organizations／本番 OU とコントロール | . | a=ecs:Amazon ECS／新しいアプリ
 [acct 管理アカウント] f s i o [acct 新しいアカウント（本番 OU）] c r a
 u>f 1; f>o 2; f>s; s>c 3; f>i; i>r 4; o>a 5 dash 上限''', steps=['アプリの担当者が、アカウントの名前と、本番や開発などの OU を指定して申請します。', 'Account Factory が、AWS Organizations で指定の OU にアカウントを作成します。', 'CloudFormation StackSets が、ベースライン（AWS Config の記録など）を新しいアカウントに配布します。', 'IAM Identity Center が担当者を割り当て、新しいアカウントに IAM ロールを作ります。', '本番 OU で有効な予防コントロールが、新しいアカウントの操作の上限になります。'], d='''し ランディングゾーン 4.0 では、AWS Config や CloudTrail の統合は任意です。メンバーアカウントの記録は、OU ごとに AWS Config のベースラインを有効にして配布します。
し 自社の設定も加えるときは、Account Factory Customization（AFC）で、CloudFormation のテンプレートをブループリントとして登録します。
ほ Terraform でアカウントの申請と設定を管理する場合は、Account Factory for Terraform（AFT）を使います。申請は、Git リポジトリの変更として記録されます。
試 「侵害が疑われるアカウントを、すぐに隔離する」→ すべての操作を拒否する SCP をアタッチした、隔離用の OU に移動します。
注 Control Tower が作った SCP や IAM ロールを直接変更すると、ドリフトになります。変更は、Control Tower のコンソールか API で行います。'''),
 code=dict(title='|本番 OU| に、Control Tower のコントロールを適用する', sec='CloudFormation ・ AWS Control Tower', cap='本番 OU で、2 つのコントロールを有効にする CloudFormation テンプレート', lang='yaml', src='''NoRootKey:
  Type: AWS::ControlTower::EnabledControl
  Properties:
    TargetIdentifier: !Ref ProdOuArn
    ControlIdentifier: !Sub "arn:aws:controltower:${AWS::Region}:\\
      :control/AWS-GR_RESTRICT_ROOT_USER_ACCESS_KEYS"
EncryptEbs:
  Type: AWS::ControlTower::EnabledControl
  Properties:
    TargetIdentifier: !Ref ProdOuArn
    ControlIdentifier: !Sub "arn:aws:controltower:${AWS::Region}:\\
      :control/AWS-GR_ENCRYPTED_VOLUMES"''', marks=[(4, 'ProdOuArn', 'アカウントではなく OU を指定します。後から入るアカウントにも適用されます。'), (6, 'ROOT_USER_ACCESS_KEYS', '予防コントロールです。ルートユーザーのアクセスキーの作成を SCP で拒否します。'), (12, 'ENCRYPTED_VOLUMES', '検出コントロールです。暗号化していない EBS を AWS Config ルールで検出します。')], d='''し コントロールは、必須・強く推奨・選択的の 3 つに分類されます。この型で有効にするのは、強く推奨と選択的のコントロールです。
し 予防コントロールは、違反する操作を実行の前に拒否します。検出コントロールは操作を止めず、違反をダッシュボードに表示します。
ほ 同じ制限は、自分で書いた SCP と AWS Config ルールでも実現できます。その場合は、OU への適用と状態の確認も自分で管理します。
試 「コントロールの適用を、コードで管理する」→ `AWS::ControlTower::EnabledControl` か、API の `EnableControl` を使います。'''),
 table=dict(title='コントロールを、|評価する時点|で使い分ける', cols=['種類', '評価する時点', '実装する機能'], rows=[('予防（権限の上限）', 'API の操作のとき', 'SCP・RCP'), ('予防（設定の固定）', 'サービスの設定を変えるとき', 'EC2 ポリシーなどの宣言型ポリシー'), ('検出（リソースの設定）', 'リソースの作成・変更の後', 'AWS Config ルール'), ('検出（標準のチェック）', 'リソースの作成・変更の後', 'AWS Security Hub CSPM'), ('プロアクティブ', 'リソースの作成・変更の前', 'CloudFormation Hooks')], hi=0, d='''し 1 つの要件に、3 種類を組み合わせます。例えば EBS の暗号化は、作成の前に Hooks で確認し、既存のボリュームは AWS Config ルールで検出します。
ほ プロアクティブコントロールは、CloudFormation を使う変更だけを確認します。コンソールや CLI で作成したリソースは、検出コントロールで見つけます。
ほ EC2 ポリシーは、宣言型ポリシーの 1 つです。AMI の公開の禁止や IMDSv2 の既定を、アカウントの設定として固定します。
試 「違反したリソースが作られることを防ぐ」→ 予防かプロアクティブ、「既存のリソースの違反を見つける」→ 検出のコントロールです。'''),
 quiz=[('150 アカウントの会社が、毎月 10 アカウントを追加する。ログの集約・ID・基本のコントロールを適用した状態で、部門が自分で作成できるようにしたい。運用の負担が最も少ない方法はどれか。', [('AWS Control Tower を有効にし、Account Factory でアカウントを作成する', '集約・ID・コントロールを適用したアカウントを、標準の機能で作成できます。'), ('CreateAccount API と、CloudFormation StackSets の自動デプロイを組み合わせる', '設定の配布はできますが、申請の画面とコントロールの管理を自分で作り、保守します。'), ('AWS Service Catalog で、承認した VPC と EC2 のテンプレートを部門に公開する', 'アカウントの中に作るリソースの標準化です。アカウントそのものは作成しません。'), ('1 つのアカウントに部門ごとの VPC を作り、IAM ポリシーで権限を分ける', 'サービスのクォータと、障害や侵害の影響範囲を、部門ごとに分けられません。')], '標準の設定を適用したアカウントの作成は、Control Tower の Account Factory で自動化します。'), ('会社は、営業・物流などの 14 の部署ごとに OU を作っている。本番と開発に別の制限が必要になり、組織変更のたびにアカウントの移動も発生する。最も適切な改善はどれか。', [('OU を本番・開発・基盤などのコントロールの単位に作り直し、アカウントを移動する', 'SCP を OU に 1 回アタッチするだけで済み、組織変更の影響も受けません。'), ('各部署の OU の下に、本番と開発の子 OU を作る', '同じ SCP を 14 の部署ごとにアタッチします。組織変更での移動もなくなりません。'), ('OU を使わず、SCP を全アカウントに直接アタッチする', 'アカウントを追加するたびに設定が要り、アタッチの漏れが起きます。'), ('部署ごとの OU のまま、SCP の代わりに IAM ポリシーで制限する', 'アカウントの管理者が IAM ポリシーを変更できるため、権限の上限になりません。')], 'OU は部署ではなく、同じコントロールを適用するアカウントの単位で分けます。')]),

dict(skill='2.3.2',
 t='|組織の証跡|で、全アカウントの操作を 1 か所に記録する',
 wrong='アカウントごとに証跡を作る',
 right='組織の証跡を別アカウントに保存',
 need='侵入されても操作の記録を消されず、全アカウントのログを 1 か所で調査したい',
 cmp='''
 x=users:侵入者／漏れたキー | t-=cloudtrail:AWS CloudTrail／停止された! & o+=cloudtrail:CloudTrail 組織の証跡／停止できない | b-=s3:Amazon S3／ログも削除された! & l+=s3:S3 Object Lock／削除できない
 p=users:調査の担当者 | . | q+=athena:Amazon Athena／全アカウントを検索
 [acct 開発アカウント] t b [acct 開発アカウント] o [acct ログアーカイブアカウント] l q
 - x>t bad; t>b; p>b bad 記録がない
 + x>o x; o>l; q>l; p>q''',
 prob='40 のアカウントに証跡を別々に作ったため、侵入された開発アカウントでは、証跡の停止とログの削除で操作を調査できなかった',
 key='「メンバーアカウントが停止できない」「全アカウントの操作」→ CloudTrail の組織の証跡と、専用のアカウントの S3',
 kw=('ログファイルが、配信の後に変更されていないことを証明したい', 'CloudTrail のログファイルの整合性の検証', 'ダイジェストファイルのハッシュ値で確認する'),
 d='''場 新しいアカウントには、記録とコントロールが最初から設定されるようになりました。しかし、既存の開発アカウントに侵入されていたことが分かりました。
場 使われたのは、アクセスキーを廃止する前に漏れたキーです。侵入者は管理者の権限で CloudTrail を停止し、S3 のログも削除していました。
し 組織の証跡は、管理アカウントか委任管理者が作成します。メンバーアカウントの管理者は、証跡の停止・変更・削除ができません。
し 後から組織に加わったアカウントも、自動で記録の対象になります。
ほ CloudTrail Lake でもイベントを SQL で検索できますが、新規の受付は終了しました。新しい設計では、S3 のログを Athena で検索します。
試 「証跡の停止を、メンバーアカウントでも拒否したい」→ 組織の証跡がない場合は、`cloudtrail:StopLogging` を拒否する SCP を使います。
注 S3 Object Lock のログを KMS のキーで暗号化するときは、キーの削除も防ぎます。キーがないと、ログを読めません。''',
 fig=dict(title='|組織の証跡と Security Hub| で、ログと検出結果を集約する', g='''
 t=cloudtrail:AWS CloudTrail／操作を記録 | s=s3:S3 Object Lock／組織の証跡のログ | q=athena:Amazon Athena／SQL で検索 | . | p@4,0.5=users:調査の担当者
 c=config:AWS Config／設定を記録 | g=config:Config アグリゲータ／設定を集約 | . | . | .
 d=guardduty:Amazon GuardDuty／脅威を検出 | h=securityhub:AWS Security Hub／優先順位を付ける | e=eventbridge:EventBridge ルール／重大な検出結果 | n=sns:Amazon SNS／通知 | u=users:オンコール担当者
 [acct 各アカウント] t c d [acct ログアーカイブアカウント] s q [acct 監査アカウント] g h e n
 t>s 1; s>q 2; q>p; c>g 3; g>p; d>h 4; h>e 5; e>n; n>u''', steps=['組織の証跡が、各アカウントの操作を、ログアーカイブアカウントの S3 に保存します。', '調査の担当者が、Athena で全アカウントのログを 1 回の SQL で検索します。', 'Config アグリゲータが、全アカウントのリソースの設定を、監査アカウントに集約します。', 'AWS Security Hub が、GuardDuty などの検出結果を関連付けて、優先順位を付けます。', 'EventBridge ルールが重大な検出結果を選び、SNS からオンコール担当者に通知します。'], d='''し GuardDuty・Security Hub・AWS Config は、監査アカウントを委任管理者にします。管理アカウントにサインインせずに、全アカウントを管理できます。
し GuardDuty は、委任管理者の自動有効化（対象は `ALL`）か、AWS Organizations の宣言型ポリシーで、後から作るアカウントでも有効にします。
ほ AWS Security Hub は、検出結果を関連付けて優先順位を示します。標準のコントロールで設定をチェックするのは、別のサービスの AWS Security Hub CSPM です。
ほ VPC フローログや他社製品のログも同じ形式で保存する場合は、Amazon Security Lake を使います。
注 Config アグリゲータは、設定と準拠状況を表示するだけの機能です。集約先から、ルールの配布やリソースの変更はできません。'''),
 code=dict(title='|組織の証跡|を、ログアーカイブアカウントに保存する', sec='CloudFormation ・ AWS CloudTrail', cap='管理アカウントの証跡と、ログアーカイブアカウントのバケットを作る CloudFormation テンプレート', lang='yaml', src='''# 管理アカウントのスタック
OrgTrail:
  Type: AWS::CloudTrail::Trail
  Properties:
    TrailName: minato-org-trail
    IsOrganizationTrail: true
    IsMultiRegionTrail: true
    IncludeGlobalServiceEvents: true
    EnableLogFileValidation: true
    IsLogging: true
    S3BucketName: minato-log-archive
    KMSKeyId: !Ref LogKeyArn
# ログアーカイブアカウントのスタック
LogBucket:
  Type: AWS::S3::Bucket
  Properties:
    BucketName: minato-log-archive
    ObjectLockEnabled: true
    ObjectLockConfiguration:
      ObjectLockEnabled: Enabled
      Rule: { DefaultRetention: { Mode: COMPLIANCE, Years: 7 } }''', marks=[(6, 'IsOrganizationTrail: true', '組織の全アカウントを記録します。後から加わるアカウントも対象です。'), (9, 'EnableLogFileValidation: true', 'API の既定は無効です。ログの変更と削除を検証できるようにします。'), (21, 'COMPLIANCE', '7 年の保持期間が終わるまで、ルートユーザーも削除できません。')], d='''し バケットポリシーで `cloudtrail.amazonaws.com` に書き込みを許可し、`aws:SourceArn` の条件で自社の証跡に限定します。
し イベントセレクターを指定しない証跡は、管理イベントだけを記録します。S3 のオブジェクトの読み取りなどのデータイベントには、追加の設定と料金が要ります。
ほ ガバナンスモードは、`s3:BypassGovernanceRetention` の権限があれば解除できます。コンプライアンスモードは、解除も期間の短縮もできません。
試 「管理アカウントを使わずに、組織の証跡を管理する」→ CloudTrail の委任管理者を登録します。
注 `IsMultiRegionTrail` の既定は false です。false のままだと、使っていないリージョンでの不正な操作を記録できません。'''),
 table=dict(title='集約する情報ごとに、|使うサービス|を選ぶ', cols=['集約する情報', '使うサービスか機能', '集約先のアカウント'], rows=[('だれが、どの API を呼び出したか', 'CloudTrail の組織の証跡', 'ログアーカイブ（S3）'), ('リソースの設定と、変更の履歴', 'Config アグリゲータ', '監査'), ('脅威の検出結果', 'Amazon GuardDuty', '監査'), ('複数のサービスの検出結果と優先順位', 'AWS Security Hub', '監査'), ('VPC・DNS・他社製品のログ', 'Amazon Security Lake', 'ログアーカイブ（S3）')], hi=0, d='''し Security Lake は、ログを OCSF という共通の形式に変換し、S3 に保存します。Athena や他社の分析ツールで検索できます。
し AWS Config の料金は、記録した変更の数と、ルールの評価の数で決まります。変更の多い種類のリソースは、記録の頻度を 1 日 1 回にできます。
ほ アプリのログは、CloudWatch Logs の一元化ルールで、選んだロググループを別のアカウントにコピーします。
ほ Security Hub は検出結果を集約するサービスで、元のログは保存しません。ログの保存と検索には、Security Lake か S3 を使います。
試 「検出結果の原因を、関連する操作と通信の記録から分析する」→ Amazon Detective です。'''),
 quiz=[('メンバーアカウントの管理者が、CloudTrail の記録を停止したり、ログを削除したりできないようにしたい。今後追加するアカウントも対象にする。どうするか。', [('組織の証跡を作成し、別のアカウントの S3 に Object Lock 付きで保存する', 'メンバーアカウントは証跡を停止できず、ログも別のアカウントにあるので削除できません。'), ('CloudFormation StackSets で、全アカウントに同じ証跡を配布する', '新しいアカウントにも配布できますが、メンバーアカウントの管理者が証跡を停止できます。'), ('各アカウントの証跡の保存先のバケットで、バージョニングと MFA Delete を有効にする', 'ログの削除は防げますが、証跡の停止は防げません。'), ('AWS Config ルールで証跡の停止を検出し、SNS で通知する', '停止を検出できますが、停止している間の操作は記録されません。')], '全アカウントの操作は、組織の証跡で、別のアカウントに保存します。'), ('100 アカウントの VPC フローログ・DNS のクエリログ・他社のファイアウォールのログを、共通の形式で 1 年間保存し、SQL で調査したい。どうするか。', [('Amazon Security Lake を組織で有効にし、他社のログをカスタムソースとして取り込む', 'OCSF の形式に変換して S3 に保存するので、Athena でまとめて検索できます。'), ('AWS Security Hub を組織で有効にし、他社のファイアウォールと連携する', '検出結果を集約するサービスです。元のログは保存しません。'), ('CloudWatch Logs の一元化ルールで、全アカウントのログを 1 つのアカウントにコピーする', 'ロググループのコピーです。共通の形式には変換しません。'), ('CloudTrail の組織の証跡を、ログアーカイブアカウントの S3 に保存する', 'API の操作の記録です。VPC フローログと他社のログは含まれません。')], '複数の種類のセキュリティログを共通の形式で保存するときは、Security Lake を使います。')]),

dict(skill='2.3.2',
 t='|モデル呼び出しのログ記録|で、AI の入力と応答を保存する',
 wrong='CloudTrail だけで記録する',
 right='入力と応答の本文も記録する',
 need='全アカウントの生成 AI の入力と応答を保存し、苦情の原因と不正な利用を調査したい',
 cmp='''
 f=lambda:AWS Lambda／返品の案内 | b=bedrock:Amazon Bedrock／回答を生成 | t=cloudtrail:AWS CloudTrail／呼び出しの記録
 . | . | n-=tag:本文の記録なし／原因を確認できない! & w+=logs:CloudWatch Logs／入力と応答の本文
 [acct 通販アカウント] f b t n w
 f>b; b>t
 - b>n bad
 + b>w''',
 prob='自分のアカウントで Bedrock を呼び出す 5 つのアプリに本文の記録がなく、誤った返品の案内の原因を確認できなかった',
 key='「モデルの入力と応答の内容を保存・監査」→ Amazon Bedrock のモデル呼び出しのログ記録（CloudWatch Logs・S3）',
 kw=('だれが、いつ、どのモデルを呼び出したかを確認したい', 'CloudTrail の管理イベント', '入力と応答の本文は記録されない'),
 d='''場 操作の記録は、ログアーカイブアカウントに残るようになりました。次に、通販のお客様から、AI の返品の案内が誤っていたという苦情が届きました。
場 AI 共通アカウントを経由する 7 つのアプリは、ログ記録を有効にしています。返品の案内など 5 つのアプリは、自分のアカウントで Bedrock を直接呼び出していました。
し モデル呼び出しのログ記録は、既定では無効です。アカウントとリージョンごとに有効にし、入力・応答・トークン数・呼び出した IAM ロールを保存します。
し 保存先は、同じアカウント・同じリージョンの CloudWatch Logs と S3 です。片方だけの指定もできます。
ほ CloudTrail には `InvokeModel` や `Converse` の呼び出しが残ります。だれがどのモデルを使ったかは、CloudTrail で確認します。
試 「全アカウントの呼び出しに、同じガードレールを適用する」→ ログ記録ではなく、AWS Organizations の Amazon Bedrock ポリシーです。
注 対象は `bedrock-runtime` のエンドポイントです。`bedrock-mantle` の呼び出しは記録されません。''',
 fig=dict(title='CloudWatch Logs の|一元化ルール|で、AI のログを集約する', g='''
 . | t=cloudtrail:AWS CloudTrail／呼び出しの記録 | . | o=s3:Amazon S3／組織の証跡のログ | . | .
 f=lambda:AWS Lambda／返品の案内 | b=bedrock:Amazon Bedrock／回答を生成 | w=logs:CloudWatch Logs／入力と応答 | c=logs:CloudWatch Logs／マスクしたコピー | i=logs:CloudWatch Logs Insights／検索 | u=users:監査の担当者
 . | s=s3:Amazon S3／100 KB を超えた本文 | . | . | . | .
 [acct 通販アカウント] f b t w s [acct ログアーカイブアカウント] o c i
 f>b 1; b>t 2; t>o; b>w 3; b>s 4; w>c 5; c>i 6; i>u''', steps=['Lambda が Bedrock のモデルを呼び出し、返品の案内を生成します。', 'CloudTrail が、呼び出した IAM ロールとモデルを記録し、組織の証跡に保存します。', 'Bedrock が、入力・応答・トークン数を、同じアカウントの CloudWatch Logs に出力します。', '100 KB を超えた本文と画像は、Bedrock が同じリージョンの S3 バケットに保存します。', '一元化ルールが、データ保護ポリシーでマスクしたログを、ログアーカイブアカウントにコピーします。', '監査の担当者が、CloudWatch Logs Insights で、5 つのアプリのログをまとめて検索します。'], d='''し 一元化ルールは、管理アカウントか委任管理者が、CloudWatch で作成します。対象の OU とロググループ、コピー先のアカウントとリージョンを指定します。
し データ保護ポリシーは、メールアドレスなどをマネージドデータ識別子で検出します。日本の電話番号のように対応していない形式は、正規表現のカスタムデータ識別子で検出します。
ほ サブスクリプションフィルターでも、別のアカウントへ転送できます。Lambda や Firehose でログを加工する場合に使います。
試 「調査の担当者の 1 人だけに、元の値を見せる」→ 元のログがあるアカウントで、IAM ロールに `logs:Unmask` を許可します。コピー先では、元の値を表示できません。
注 一元化ルールは、既定ではマスクする前のログをコピーします。マスクした値をコピーするには、データ保護を引き継ぐ設定を有効にします。'''),
 code=dict(title='|モデル呼び出しのログ記録|を、2 つのリージョンで有効にする', sec='AWS CLI ・ Amazon Bedrock', cap='東京と大阪で、入力と応答のログ記録を有効にするスクリプト', lang='bash', src='''for r in ap-northeast-1 ap-northeast-3; do
  cat > logging.json <<EOF
{ "cloudWatchConfig": {
    "logGroupName": "/bedrock/invocations",
    "roleArn": "$LOG_ROLE_ARN",
    "largeDataDeliveryS3Config": {
      "bucketName": "minato-ai-large-$r" } },
  "textDataDeliveryEnabled": true,
  "imageDataDeliveryEnabled": true,
  "embeddingDataDeliveryEnabled": false }
EOF
  aws bedrock put-model-invocation-logging-configuration \\
    --region $r --logging-config file://logging.json
done''', marks=[(1, 'ap-northeast-1 ap-northeast-3', '設定はリージョンごとに 1 つです。使うリージョンのすべてで有効にします。'), (7, 'minato-ai-large-$r', '100 KB を超えた本文の保存先です。同じリージョンのバケットを指定します。'), (10, '"embeddingDataDeliveryEnabled": false', '埋め込みのベクトルは、苦情の調査に使わないので保存しません。')], d='''し `roleArn` は、Bedrock が CloudWatch Logs に書き込むための IAM ロールです。信頼ポリシーで `bedrock.amazonaws.com` を許可します。
し S3 に保存する場合は、バケットポリシーで Bedrock の書き込みを許可します。`aws:SourceAccount` の条件で、自分のアカウントに限定します。
ほ 長期間の保存だけが目的なら、`s3Config` で S3 に直接保存します。検索とアラームも使うなら、CloudWatch Logs を選びます。
試 「新しいアカウントでも、最初からログ記録を有効にする」→ この API を呼び出すカスタムリソースを、CloudFormation StackSets で OU に配布します。
注 動画と音声の保存は、`videoDataDeliveryEnabled` と `audioDataDeliveryEnabled` で、別に指定します。'''),
 table=dict(title='生成 AI の記録を、|確認したい内容|ごとに選ぶ', cols=['確認したい内容', '使う記録', '有効にする方法'], rows=[('入力と応答の本文、トークン数', 'モデル呼び出しのログ記録', 'リージョンごとに設定'), ('呼び出した IAM ロールとモデル', 'CloudTrail の管理イベント', '既定で記録される'), ('ガードレールがブロックした理由', 'ガードレールのトレース', 'API で trace を指定'), ('エージェントが使ったツールの順番', 'AgentCore Observability', 'CloudWatch でトレースを有効にする'), ('アプリごとのコスト', 'アプリケーション推論プロファイル', 'タグを付けて集計する')], hi=0, d='''し CloudWatch Logs に出力したログは、CloudWatch Logs Insights で検索できます。`identity.arn` で集計すると、IAM ロールごとのトークン数が分かります。
ほ CloudWatch のメトリクスでは、呼び出しの回数・レイテンシー・トークン数の合計を確認します。1 回ごとの内容は分かりません。
ほ エージェントやナレッジベースの呼び出しは、CloudTrail のデータイベントです。既定では記録されないので、証跡で有効にします。
試 「呼び出しが急に増えたら、すぐに通知する」→ ログ記録ではなく、メトリクスの `Invocations` に CloudWatch アラームを設定します。'''),
 quiz=[('規制の対象になる会社が、Bedrock のモデルの入力と応答を、7 年間、変更できない状態で保存する。東京と大阪の 2 つのリージョンで使っている。どうするか。', [('2 つのリージョンでモデル呼び出しのログ記録を有効にし、Object Lock を設定した S3 に保存する', '本文が残り、保持期間の間は変更も削除もできません。'), ('東京のリージョンでログ記録を有効にし、大阪の呼び出しも同じロググループに保存する', '設定はリージョンごとです。大阪の呼び出しは記録されません。'), ('CloudTrail の組織の証跡を、Object Lock を設定した S3 に保存する', '呼び出した事実は残りますが、入力と応答の本文は含まれません。'), ('Bedrock のガードレールで、すべての入力と応答を評価する', '有害な内容などをブロックする機能です。本文を 7 年間保存しません。')], '生成 AI の入力と応答は、使うリージョンごとにモデル呼び出しのログ記録で保存します。'), ('モデル呼び出しのログに、お客様のメールアドレスが含まれている。調査の担当者には値を見せずに、ログの検索を続けさせたい。どうするか。', [('CloudWatch Logs のデータ保護ポリシーで、メールアドレスをマスクする', 'ログを表示・検索するときに、該当する値がマスクされます。元の値は logs:Unmask の権限で見られます。'), ('ロググループを、AWS KMS のカスタマーマネージドキーで暗号化する', 'ログを読む権限がある担当者には、復号された値が表示されます。'), ('Amazon Macie で、ロググループの個人情報を検出する', 'Macie の対象は、S3 のオブジェクトです。CloudWatch Logs の値はマスクできません。'), ('ログ記録の設定で、テキストの保存を無効にする', 'メールアドレスは残りませんが、入力と応答の本文も残らず、調査できません。')], 'ログの個人情報は、CloudWatch Logs のデータ保護ポリシーでマスクします。')]),

dict(skill='2.3.3',
 t='|AWS RAM| のサブネット共有で、VPC の管理を一元化する',
 wrong='アプリごとに VPC を作る',
 right='共有 VPC のサブネットを使う',
 need='コストと権限はアカウントごとに分けたまま、VPC を 1 つのチームで管理したい',
 cmp='''
 e-=endpoint:インターフェイスエンドポイント／在庫の専用! & h+@0,0.5=endpoint:インターフェイスエンドポイント／2 アプリで共用 | a-=ecs:Amazon ECS／在庫アカウント & p+=ecs:Amazon ECS／在庫アカウント | t-@2,0.5=tgw:AWS Transit Gateway／接続が 2 つ! & u+@2,0.5=tgw:AWS Transit Gateway／接続は 1 つ
 f-=endpoint:インターフェイスエンドポイント／会計の専用! | b-=ecs:Amazon ECS／会計アカウント & q+=ecs:Amazon ECS／会計アカウント | .
 [vpc 在庫の VPC] a e [vpc 会計の VPC] b f [vpc 共有 VPC（AWS RAM で共有）] p q h
 - a>e; b>f; a>t; b>t
 + p>h; q>h; p>u; q>u''',
 prob='小さなアプリにも専用の VPC を作り、Transit Gateway の接続と VPC エンドポイントの固定のコストだけで、月 60 万円かかっていた',
 key='「アカウントは分けたまま、ネットワークを 1 つのチームで管理」→ AWS RAM によるサブネットの共有（共有 VPC）',
 kw=('各アカウントが自分の VPC を持ち、1 つの Transit Gateway に接続したい', 'AWS RAM で Transit Gateway を共有', 'アタッチメントは、各アカウントが作成する'),
 d='''場 記録は、ログアーカイブアカウントに集まりました。次の課題は、ネットワークの固定のコストです。
場 アカウントを作るたびに VPC も作っていたので、通信の少ないアプリにも、Transit Gateway の接続とインターフェイスエンドポイントの時間料金がかかっていました。
し VPC の所有者が AWS RAM でサブネットを共有すると、参加するアカウントは、そのサブネットに EC2・ECS・RDS などを作成できます。
し サブネット・ルートテーブル・エンドポイントを変更できるのは、所有者だけです。EC2 とセキュリティグループは、作成したアカウントが管理します。
ほ Transit Gateway の共有は、各アカウントが自分の VPC を持つ構成です。VPC ごとの接続とエンドポイントの料金は残ります。
試 「参加するアカウントの間の通信を制限する」→ 同じ VPC の中なので、自動では分離されません。セキュリティグループかネットワーク ACL で制限します。
注 本番と開発の通信を分けるため、共有 VPC も本番用と開発用の 2 つに分けます。''',
 fig=dict(title='|共有 VPC|のサブネットを、本番と開発の OU に共有する', g='''
 n=users:ネットワークチーム | . | r@2.5,0=ram:AWS RAM／OU にサブネットを共有 | . | .
 . | e=endpoint:インターフェイスエンドポイント／共用 | a=ecs:Amazon ECS／在庫アカウント | b=lambda:AWS Lambda／開発アカウント | f=endpoint:インターフェイスエンドポイント／共用
 s=servers:本社のサーバー | x=dx:AWS Direct Connect／専用線 | t@2.5,2=tgw:AWS Transit Gateway／接続のハブ | . | .
 [acct ネットワークアカウント] r e a b f t x [vpc 本番の共有 VPC] e a [vpc 開発の共有 VPC] b f [dc 本社データセンター] s
 n>r 1; r>a 2 dash; r>b 3 dash; a>e 4; b>f; a>t 5; b>t; t>x; x>s''', steps=['ネットワークチームが、共有 VPC・ルートテーブル・エンドポイントを作り、サブネットを共有します。', '本番 OU のアカウントは、本番の共有 VPC のサブネットに、ECS などを作成します。', '開発 OU のアカウントは、開発の共有 VPC のサブネットだけを使えます。', '各アプリは、共用のインターフェイスエンドポイントから、AWS のサービスに接続します。', '本社のサーバーへの通信は、VPC ごとに 1 つの Transit Gateway の接続と、Direct Connect を通ります。'], d='''し EC2 や ECS の料金は、作成したアカウントに請求されます。Transit Gateway の接続とエンドポイントの料金は、所有者に請求されます。
し AZ の名前（ap-northeast-1a など）は、アカウントごとに別の AZ を指すことがあります。配置をそろえるときは、AZ ID で確認します。
ほ CodeBuild のように、共有 VPC に対応しないサービスもあります。そのサービスを使うアカウントには、専用の VPC を残します。
注 共有 VPC の IP アドレスは、参加する全アカウントで使います。みなと商店グループは、開発の共有 VPC に 10.20.0.0/16 を割り当て、空きの数を監視します。
注 共有を停止しても、作成済みのリソースは動き続けます。新しいリソースは作成できなくなります。'''),
 code=dict(title='|本番 OU| に、共有 VPC のサブネットを共有する', sec='CloudFormation ・ AWS RAM', cap='ネットワークアカウントの 2 つのサブネットを、本番 OU に共有する CloudFormation テンプレート', lang='yaml', src='''ProdSubnets:
  Type: AWS::RAM::ResourceShare
  Properties:
    Name: prod-subnets
    AllowExternalPrincipals: false
    ResourceArns:
      - !Sub "arn:aws:ec2:ap-northeast-1:111122223333:subnet/${A}"
      - !Sub "arn:aws:ec2:ap-northeast-1:111122223333:subnet/${C}"
    Principals:
      - !Ref ProdOuArn
    Tags:
      - { Key: owner, Value: network-team }''', marks=[(5, 'AllowExternalPrincipals: false', '既定は true です。false で、組織の外のアカウントへの共有を禁止します。'), (10, 'ProdOuArn', 'OU を指定すると、後から入るアカウントもサブネットを使えます。')], d='''し OU に共有するには、先に管理アカウントで、AWS RAM と AWS Organizations の連携を有効にします。参加するアカウントの承認は要りません。
し 共有した相手ができる操作は、AWS RAM の管理アクセス許可で決まります。指定しない場合は、リソースの種類ごとの既定のアクセス許可を使います。
ほ VPC の単位では共有できません。必要なサブネットだけを選べるので、NAT ゲートウェイを置くパブリックサブネットは、共有しない構成にできます。
注 デフォルト VPC のサブネットは、共有できません。サブネットに付けたタグは、参加するアカウントには表示されません。'''),
 table=dict(title='|共有するリソース|ごとに、アカウント間の共有方法を選ぶ', cols=['共有するリソース', '共有する方法', '向いている場面'], rows=[('サブネット', 'AWS RAM（共有 VPC）', 'VPC を 1 つのチームで管理する'), ('Transit Gateway', 'AWS RAM', '各アカウントが自分の VPC を持つ'), ('重複しない CIDR', 'VPC IPAM のプールと AWS RAM', '新しい VPC に CIDR を割り当てる'), ('1 つの API かサービス', 'AWS PrivateLink・VPC Lattice', '相手の VPC 全体には接続しない'), ('コンテナイメージ', 'Amazon ECR のリポジトリポリシー', '組織のアカウントから取得する')], hi=0, d='''し S3 バケットや KMS キーは、AWS RAM ではなく、リソースベースのポリシーで、別のアカウントに許可します。
し Transit Gateway を共有すると、各アカウントが自分の VPC のアタッチメントを作成します。ルートテーブルは、所有者が管理します。
ほ PrivateLink は、1 つのサービスへの片方向の接続です。CIDR が重複する VPC の間でも使えます。
ほ VPC Lattice は、複数のサービスへの接続と認可を、サービスネットワークで管理します。
試 「自社の AMI を、別のアカウントの Auto Scaling で使う」→ AWS RAM ではなく、AMI の起動許可に、アカウント・OU・組織を追加します。'''),
 quiz=[('60 のアカウントに、小さな社内アプリが 1 つずつある。コストと権限はアカウントごとに分けたまま、VPC・ルート・エンドポイントの管理を 1 つのチームにまとめ、固定のコストを減らしたい。どうするか。', [('ネットワークアカウントの VPC のサブネットを、AWS RAM で OU に共有する', '各アカウントは共有サブネットにアプリを作成し、VPC は 1 つのチームが管理します。'), ('Transit Gateway を AWS RAM で共有し、60 の VPC を接続する', 'VPC とエンドポイントは 60 組のままで、接続の料金も VPC ごとにかかります。'), ('60 のアプリを 1 つのアカウントに移し、1 つの VPC で動かす', 'コストと権限を、アカウントごとに分ける条件に合いません。'), ('60 の VPC を、PrivateLink で 1 つの VPC に接続する', '1 つのサービスに接続する機能です。VPC とエンドポイントの数は減りません。')], 'アカウントを分けたままネットワークを一元管理するときは、AWS RAM でサブネットを共有します。'), ('AWS RAM で共有されたサブネットに、参加するアカウントが EC2 を起動すると失敗する。サブネットは表示され、IAM の権限も足りている。起動の設定では、VPC のデフォルトのセキュリティグループを選んでいる。どうするか。', [('参加するアカウントで新しいセキュリティグループを作成し、EC2 に指定する', 'デフォルトのセキュリティグループは所有者のリソースなので、参加するアカウントは使えません。'), ('参加するアカウントで、サブネットのルートテーブルを作成する', 'ルートテーブルは所有者が管理します。参加するアカウントは作成できません。'), ('参加するアカウントで、AWS RAM の共有の招待を承認する', 'サブネットが表示されているので、共有は完了しています。'), ('サブネットではなく、VPC を AWS RAM で共有し直す', '共有の単位はサブネットです。VPC そのものは共有できません。')], '共有サブネットに作るリソースには、自分のアカウントのセキュリティグループを指定します。')]),

dict(skill='2.3.4',
 t='|SCP と RCP|を、検証 OU から段階的に適用する',
 wrong='ルートに SCP をすぐ適用する',
 right='検証 OU で確認して適用を広げる',
 need='承認していないリージョンと危険な操作を拒否し、業務に必要な操作は続けたい',
 cmp='''
 p-@0,0.5=orgs:SCP／例外なしでルートに適用! & q+@0,0.5=orgs:SCP／例外を付けて検証 OU から | r@1,0.5=role:IAM ロール／アプリの担当者 | i=iam:AWS IAM／ロールの作成
 . | . | x=ec2:Amazon EC2／インスタンスの起動
 [region 海外のリージョン] x
 - p>r dash; r>i x; r>x x
 + q>r dash; r>i; r>x x''',
 prob='東京と大阪以外を拒否する SCP をルートにアタッチした直後から、39 アカウントで IAM ロールの作成と CloudFront の設定が失敗した',
 key='「承認したリージョンだけ」「管理者でも変更できない」→ aws:RequestedRegion の SCP と、グローバルサービスの例外',
 kw=('自社の KMS キーと SQS のキューを、組織の外のアカウントに使わせたくない', 'RCP を、組織のルートか OU にアタッチ', '外部のプリンシパルに、SCP は効かない'),
 d='''場 ネットワークは、共有 VPC にまとまりました。ところが、ケース 2 の侵入者が、使っていない海外のリージョンで EC2 を起動していたことも分かりました。
場 担当者が急いで SCP をルートにアタッチすると、今度は IAM や CloudFront の操作まで失敗しました。
し IAM・CloudFront・Route 53 などのグローバルサービスは、バージニア北部のリージョンの API を使います。`NotAction` に書いて、拒否の対象から除きます。
し 操作が成功するのは、ルート・OU・アカウントのすべての SCP で許可され、IAM ポリシーでも許可されている場合だけです。
ほ Control Tower にも、リージョン拒否コントロールがあります。OU の単位で有効にできます。
試 「SCP で許可した操作が、まだ失敗する」→ SCP は許可を与えません。IAM ポリシーの許可を確認します。
注 SCP は、管理アカウントと、サービスにリンクされたロールには効きません。''',
 fig=dict(title='SCP の適用を、|検証 OU → 本番 OU|の順に広げる', g='''
 b=users:基盤チーム／例外を決める | o=orgs:AWS Organizations／SCP と RCP | v=role:IAM ロール／自動テスト | t=cloudtrail:AWS CloudTrail／拒否の記録 | .
 . | . | p=role:IAM ロール／本番の管理者 | e=ec2:Amazon EC2／東京リージョン | .
 . | . | f=ec2:Amazon EC2／海外のリージョン | k=kms:AWS KMS／本番のキー | x=role:IAM ロール／外部の会社
 [org みなと商店グループの組織] o v t p e k f [ou 検証 OU] v t [ou 本番 OU] p e k f [acct 外部のアカウント] x
 b>o 1; o>v 2 dash; v>t 3; o>p 4 dash; p>e; p>f 5 x; x>k 6 x''', steps=['基盤チームが、使っているサービスとリージョンを調べ、例外を付けた SCP と RCP を作成します。', '最初は、3 アカウントの検証 OU だけに SCP と RCP をアタッチします。', '自動テストを実行し、CloudTrail に残った AccessDenied の操作を確認して、例外を直します。', '問題がなければ、開発 OU、本番 OU の順にアタッチします。', 'SCP が、本番の管理者でも、海外のリージョンでの EC2 の起動を拒否します。', 'RCP が、組織の外の IAM ロールから KMS キーを使うリクエストを拒否します。'], d='''し 使っているサービスは、IAM の「サービスの最終アクセス情報」で確認します。管理アカウントでは、組織や OU の単位で表示できます。
し S3 に適用済みの RCP は、KMS・SQS・Secrets Manager にも広げます。条件は、同じ `aws:PrincipalOrgID` です。
ほ IAM Access Analyzer のポリシーの検証は、SCP と RCP の文法の誤りを見つけます。業務の操作が拒否されるかどうかは、検証 OU で確認します。
試 「1 つのアカウントだけに、別のリージョンも使わせる」→ リージョンの一覧が違う SCP を付けた OU に移します。上の階層の拒否は、下の階層で取り消せません。
注 1 つのルート・OU・アカウントに直接アタッチできる SCP は 10 個、1 つの大きさは 10,240 文字までです。'''),
 code=dict(title='|リージョンを制限する SCP| に、例外を定義する', sec='SCP ・ AWS Organizations', cap='東京と大阪以外のリージョンの操作を拒否する SCP', lang='json', src='''{ "Version": "2012-10-17", "Statement": [ {
  "Sid": "DenyOtherRegions", "Effect": "Deny",
  "NotAction": [ "iam:*", "organizations:*", "sts:*", "kms:*",
    "route53:*", "cloudfront:*", "globalaccelerator:*", "acm:*",
    "waf:*", "wafv2:*", "shield:*", "support:*", "health:*",
    "budgets:*", "ce:*", "bedrock:InvokeModel*" ],
  "Resource": "*",
  "Condition": {
    "StringNotEquals": { "aws:RequestedRegion":
      [ "ap-northeast-1", "ap-northeast-3" ] },
    "ArnNotLike": { "aws:PrincipalArn":
      "arn:aws:iam::*:role/PlatformAdmin" } } },
{ "Sid": "DenyBedrockOtherRegions", "Effect": "Deny",
  "Action": "bedrock:InvokeModel*", "Resource": "*",
  "Condition": {
    "StringNotEquals": { "aws:RequestedRegion":
      [ "ap-northeast-1", "ap-northeast-3" ] },
    "ArnNotLike": { "bedrock:InferenceProfileArn":
      "arn:aws:bedrock:*:*:inference-profile/apac.*" } } }
] }''', marks=[(3, 'NotAction', 'ここに書いたサービスは拒否しません。バージニア北部の API を使うサービスです。'), (9, 'aws:RequestedRegion', 'リクエストの送り先のリージョンです。東京と大阪以外を拒否します。'), (18, 'bedrock:InferenceProfileArn', 'apac. の推論プロファイルは、送り先がほかのリージョンでも拒否しません。')], d='''し `kms:*` と `acm:*` は、CloudFront のキーと証明書をバージニア北部で使うための例外です。
し `aws:PrincipalArn` の例外は、基盤チームの緊急用のロールです。引き受けられる人を MFA と承認で制限します。
ほ 既定の FullAWSAccess を外し、使う操作だけを `Allow` で書く方法もあります。新しいサービスを使うたびに、SCP の変更が要ります。
試 「東京だけを許可した後、クロスリージョン推論が失敗する」→ 推論の送り先のリージョンも許可するか、推論プロファイルの例外を加えます。
注 Lambda@Edge の関数は、利用者に近いリージョンの CloudWatch Logs に書き込みます。海外からの利用がある通販アカウントでは、この書き込みも例外にします。'''),
 table=dict(title='AWS Organizations のポリシーを、|制御する対象|で選ぶ', cols=['制御する対象', '使うポリシー', '適用のしくみ'], rows=[('自社のユーザーとロールの操作', 'SCP', '許可の上限を決める'), ('自社のリソースへのアクセス', 'RCP', '外部のプリンシパルにも効く'), ('AMI の公開など、EC2 の設定', 'EC2 ポリシー（宣言型ポリシー）', 'サービスの設定を固定する'), ('生成 AI の入力と応答', 'Amazon Bedrock ポリシー', 'ガードレールを適用する'), ('タグのキーと値', 'タグポリシー', '表記をそろえ、違反を報告する')], hi=0, d='''し EC2 ポリシーでは、AMI とスナップショットの公開のブロック、VPC のパブリックアクセスのブロック、インスタンスメタデータの既定などを設定します。
ほ SCP は、API の操作を拒否します。EC2 ポリシーは設定そのものを決めるので、新しい API や機能が増えても設定が維持されます。
ほ バックアップポリシーは、AWS Backup のプランを配布します。AI サービスのオプトアウトポリシーは、AI サービスの改善にデータを使わせない設定です。
試 「変更を拒否した理由と問い合わせ先を、開発者に表示する」→ EC2 ポリシーのカスタムエラーメッセージです。
注 EC2 ポリシーを適用する前に、アカウントステータスレポートで、全アカウントの今の設定を確認します。'''),
 quiz=[('30 アカウントの会社が、承認した 2 つのリージョン以外の操作を、アカウントの管理者にもできないようにしたい。業務の停止は避ける必要がある。どうするか。', [('aws:RequestedRegion の SCP にグローバルサービスの例外を書き、検証用の OU から順に適用する', '管理者でも超えられない上限になり、影響を一部のアカウントで先に確認できます。'), ('同じ SCP を組織のルートに適用し、操作が失敗したアカウントを例外に加える', '全アカウントの業務に影響が出た後で直すので、停止を避ける条件に合いません。'), ('各アカウントの IAM ロールに、リージョンを制限するアクセス許可の境界を付ける', 'アカウントの管理者が、境界を外したり、境界のないロールを作ったりできます。'), ('AWS Config ルールで、承認していないリージョンのリソースを検出して削除する', '作成された後の検出です。操作そのものは拒否できません。')], 'SCP は、例外を決めて検証用の OU で確認してから、適用の範囲を広げます。'), ('開発 OU から既定の FullAWSAccess を外し、EC2 と S3 だけを許可する SCP をアタッチした。AdministratorAccess を持つ開発者が、DynamoDB のテーブルを作成できない。原因はどれか。', [('開発 OU の SCP が、DynamoDB の操作を許可していない', '操作には、SCP と IAM ポリシーの両方の許可が要ります。SCP にない操作は、管理者でも実行できません。'), ('開発者の IAM ロールに、DynamoDB を許可するポリシーがない', 'AdministratorAccess は、DynamoDB を含むすべての操作を許可しています。'), ('DynamoDB に、開発者を許可するリソースベースのポリシーがない', '同じアカウントの中の操作なので、IAM ポリシーの許可で足ります。'), ('変更した SCP が、開発 OU のアカウントにまだ反映されていない', '反映の前なら、FullAWSAccess が残っているので作成できます。')], 'SCP は権限の上限です。実行できるのは、SCP と IAM ポリシーの両方で許可された操作だけです。')]),

dict(skill='2.3.5',
 t='|AWS Config| の自動修復で、設定の違反を直す',
 wrong='年 1 回の監査で確認する',
 right='変更のたびに評価して修復する',
 need='設定の違反を全アカウントで継続して評価し、決まった違反は自動で修復したい',
 cmp='''
 d=users:開発者／22 番を公開 | g=sg:セキュリティグループ／全世界に公開 | c+=config:Config ルール／変更のたびに評価
 a-=users:監査の担当者／確認は年 1 回! | s+=ssm:Systems Manager Automation／公開のルールを削除 | .
 d>g
 - a>g bad
 + g>c; c>s; s>g''',
 prob='年 1 回の監査で、22 番ポートを全世界に公開したセキュリティグループなど 47 件の違反が見つかり、最も古い違反は 11 か月前だった',
 key='「設定の違反を継続して評価」「自動で修復」→ AWS Config ルールと、Systems Manager Automation の修復アクション',
 kw=('CIS などの標準に沿っているかを、全アカウントでチェックしたい', 'AWS Security Hub CSPM', '標準ごとのセキュリティスコアを表示'),
 d='''場 SCP と RCP で、危険な操作は拒否できるようになりました。残ったのは、SCP の条件では表せない設定の違反です。
場 SSH の許可は業務に必要なので、操作ごと拒否できません。22 番ポートを全世界に公開した場合だけを、違反とします。
し AWS Config は、リソースの設定の変更を記録するたびに、関係するルールで評価します。決まった間隔で評価するルールもあります。
し 修復は、止まると影響が大きい本番 OU の 12 アカウントから始めます。開発 OU では、評価の結果を表示するだけにします。
ほ Trusted Advisor も公開のポートを検出しますが、自社で決めたルールの評価と修復はできません。
試 「違反した設定を、だれがいつ変更したかを調べる」→ AWS Config の設定の履歴から、変更に対応する CloudTrail のイベントを確認します。
注 ルールの対象のリソースが、設定レコーダーの記録の対象に入っていないと、評価されません。''',
 fig=dict(title='設定の違反を、|AWS Config と Automation| で修復する', g='''
 d=users:開発者／22 番を公開 | g=sg:セキュリティグループ／全世界に公開 | c=config:Config ルール／変更を評価 | h=securityhub:AWS Security Hub CSPM／評価とスコア | .
 . | . | s=ssm:Systems Manager Automation／公開のルールを削除 | e=eventbridge:EventBridge ルール／重大な違反 | .
 . | . | r=role:IAM ロール／修復の権限 | n=sns:Amazon SNS／通知 | o=users:アカウントの担当者／影響を確認
 [acct 本番 OU のアカウント] g c s r [acct 監査アカウント] h e n
 d>g 1; g>c 2; c>s 3; s>g 4; r>s dash; c>h 5; h>e; e>n; n>o 6''', steps=['開発者が、セキュリティグループの 22 番ポートを全世界に公開します。', 'AWS Config が変更を記録し、Config ルールが非準拠と判定します。', '修復アクションが、違反したリソースの ID を渡して Automation ランブックを開始します。', 'ランブックが、修復用の IAM ロールの権限で、公開のルールを削除します。', 'Security Hub CSPM が、全アカウントの評価の結果を監査アカウントに集約します。', '自動で直すと業務に影響する違反は、EventBridge と SNS で担当者に通知します。'], d='''し 評価のルールは、組織のコンフォーマンスパックで全アカウントに配布します。修復付きのパックは、本番 OU 以外を除外して配布します。
し 修復用の IAM ロールは、全アカウントに同じ名前で、パックの配布の前に作成します。
ほ 図の Security Hub CSPM は、設定をチェックするサービスです。名前の似た AWS Security Hub は、脅威や脆弱性の検出結果も関連付けて、優先順位を示します。
試 「修復の前に、人の承認を入れる」→ ランブックに `aws:approve` のステップを加えます。承認がないと、既定では 7 日でタイムアウトします。
注 パックの配布では OU を選べず、除外するアカウントを指定します。新しい開発アカウントを作ったら、除外の一覧に加えます。'''),
 code=dict(title='Config ルールに、|自動修復のアクション|を設定する', sec='CloudFormation ・ AWS Config', cap='SSH の全世界への公開を検出し、公開のルールを削除する CloudFormation テンプレート', lang='yaml', src='''NoOpenSsh:
  Type: AWS::Config::ConfigRule
  Properties:
    ConfigRuleName: no-open-ssh
    Source: { Owner: AWS, SourceIdentifier: INCOMING_SSH_DISABLED }
FixOpenSsh:
  Type: AWS::Config::RemediationConfiguration
  Properties:
    ConfigRuleName: !Ref NoOpenSsh
    TargetType: SSM_DOCUMENT
    TargetId: AWS-DisablePublicAccessForSecurityGroup
    Automatic: true
    MaximumAutomaticAttempts: 3
    RetryAttemptSeconds: 60
    Parameters:
      GroupId: { ResourceValue: { Value: RESOURCE_ID } }
      AutomationAssumeRole:
        StaticValue: { Values: [ !GetAtt FixRole.Arn ] }''', marks=[(5, 'INCOMING_SSH_DISABLED', 'AWS が用意したマネージドルールです。22 番の全世界への公開を非準拠と判定します。'), (12, 'Automatic: true', '非準拠の判定の後、すぐに修復します。導入の前に、false の手動の修復で試します。'), (16, 'RESOURCE_ID', '非準拠のセキュリティグループの ID に置き換わり、ランブックに渡されます。')], d='''し `MaximumAutomaticAttempts` と `RetryAttemptSeconds` は、修復の繰り返しを防ぐ設定です。60 秒の間に 3 回失敗したリソースは、修復の例外に入ります。
ほ 自社だけのルールは、カスタムルールで作ります。Lambda 関数のほか、ポリシー言語の Guard でも条件を書けます。
試 「公開が必要なセキュリティグループ 1 つだけは、自動で直さない」→ 評価は続け、`PutRemediationExceptions` でそのリソースを修復から除きます。
注 コンフォーマンスパックのテンプレートでは、ロールの ARN に `!GetAtt` を使えません。ARN を文字列で書きます。'''),
 table=dict(title='コンプライアンスの監視を、|目的|で使い分ける', cols=['目的', '使う機能', '評価する対象'], rows=[('自社のルールで評価し、修復する', 'AWS Config ルールと修復アクション', '記録したリソースの設定'), ('ルールと修復をまとめて配布する', '組織のコンフォーマンスパック', '組織の全アカウント'), ('CIS などの標準でチェックする', 'AWS Security Hub CSPM', '標準のコントロール'), ('対応の優先順位を決める', 'AWS Security Hub', '脅威・脆弱性・設定の検出結果'), ('作成の前に確認する', 'CloudFormation Hooks', 'スタックのリソース')], hi=0, d='''し Security Hub CSPM の多くのコントロールは、AWS Config の記録を使います。AWS Config が無効なアカウントでは、評価できません。
ほ Config アグリゲータは、複数のアカウントとリージョンの評価の結果を 1 つの画面に表示します。ルールの配布と修復はできません。
試 「AWS のデータセンターの SOC レポートを、監査人に提出する」→ AWS Config ではなく、AWS Artifact から取得します。
注 Security Hub CSPM が作成した AWS Config ルールには、修復アクションを設定できません。EventBridge ルールから、Automation ランブックを開始します。'''),
 quiz=[('80 アカウントの金融グループが、社内で決めた 60 のルールによる設定の評価と修復を、全アカウントに適用したい。後から加わるアカウントにも、自動で適用する必要がある。どうするか。', [('ルールと修復をコンフォーマンスパックにまとめ、委任管理者から組織に配布する', '1 つのテンプレートを全アカウントに配布し、後から加わるアカウントにも適用します。'), ('Security Hub CSPM の中央設定で、CIS の標準を全アカウントで有効にする', '標準のコントロールによるチェックです。社内の 60 のルールの修復は含まれません。'), ('60 のルールの条件を SCP に書き、組織のルートにアタッチする', 'SCP は操作を拒否するだけです。既存のリソースの設定は、評価も修復もできません。'), ('監査アカウントに Config アグリゲータを作り、全アカウントの結果を集約する', '評価の結果を表示する機能です。各アカウントへのルールの配布はできません。')], '自社のルールと修復は、組織のコンフォーマンスパックで全アカウントに配布します。'), ('Config ルールに自動修復を設定した。公開されたセキュリティグループは「非準拠」と表示されるが、公開のルールは削除されない。最初に確認するものはどれか。', [('Automation の実行履歴と、修復に使う IAM ロールの権限', 'ランブックは、指定した IAM ロールの権限で動きます。権限が足りないと、途中で失敗します。'), ('AWS Config の設定レコーダーの状態と、記録するリソースの種類', '非準拠と判定できているので、変更は記録されています。'), ('Security Hub CSPM の標準と、コントロールの有効・無効の設定', 'AWS Config の修復アクションは、Security Hub CSPM がなくても動きます。'), ('Config アグリゲータの、集約元のアカウントとリージョン', '結果を集約して表示する機能です。各アカウントの修復には影響しません。')], '非準拠のまま直らないときは、Automation の実行履歴と、修復用の IAM ロールを確認します。')]),

dict(skill='2.3.6',
 t='|Inspector と Patch Manager|で、脆弱性の更新を自動化する',
 wrong='月 1 回、手作業で更新する',
 right='継続スキャンと自動のパッチ適用',
 need='EC2・コンテナ・Lambda の脆弱性を継続してスキャンし、重大な更新を 7 日以内に適用したい',
 cmp='''
 u-=users:運用の担当者／月 1 回の手作業! & v+=users:運用の担当者／承認の条件を設定 | e-=ec2:Amazon EC2／38 台が未更新! & f+=ec2:Amazon EC2／300 台に適用 | i+=inspector:Amazon Inspector／継続してスキャン
 . | c-=ecr:Amazon ECR／コンテナイメージ & p+=ssm:Patch Manager／毎晩 2 時に適用 | d+=ecr:Amazon ECR／コンテナイメージ
 - u>e bad; u>c x 対象外
 + v>p; p>f; i>f; i>d''',
 prob='月 1 回の手作業では作業が終わらず、EC2 300 台のうち 38 台で、重大な脆弱性の更新が 2 か月間適用されていなかった',
 key='「脆弱性を継続してスキャン」→ Amazon Inspector、「スケジュールと順番を決めて更新」→ Patch Manager のパッチポリシー',
 kw=('200 台の Windows と Linux に、OS ごとに承認したパッチだけを適用したい', 'Patch Manager のパッチベースライン', '自動承認までの日数と、拒否するパッチを指定'),
 d='''場 設定の違反は、自動で修復できるようになりました。最後の課題は、OS とライブラリの脆弱性です。
場 担当者は、月 1 回の休日に 300 台へ順番にログインして更新しています。コンテナイメージと Lambda 関数は、対象に入っていませんでした。
し Inspector は、ソフトウェアの一覧を脆弱性の情報と照合します。新しい CVE が公開されると、リソースに変更がなくても再評価します。
し 検出結果には、深刻度のほかに、修正の有無と、攻撃コードの有無が表示されます。
ほ GuardDuty は、不正な API の呼び出しなどの脅威を検出します。攻撃を受ける前に、既知の脆弱性を見つけるのは Inspector です。
試 「本番で使用中のイメージから直す」→ Inspector の検出結果で、そのイメージを使う ECS タスクと EKS の Pod の数を確認します。
注 Inspector は、検出するだけで更新しません。EC2 は Patch Manager で、コンテナと Lambda 関数は再作成と再デプロイで直します。''',
 fig=dict(title='|Inspector とパッチポリシー|で、検出とパッチ適用を自動化する', g='''
 p=ssm:パッチポリシー／毎晩 2 時に適用 | v=ec2:Amazon EC2／公開の 1 日後に承認 | h=securityhub:AWS Security Hub／優先順位を表示 | . | s=ecs:Amazon ECS／新しいイメージ
 . | e=ec2:Amazon EC2／公開の 3 日後に承認 | i=inspector:Amazon Inspector／継続してスキャン | . | c=ecr:Amazon ECR／コンテナイメージ
 . | . | . | r=eventbridge:EventBridge ルール／重大な検出結果 | b=codebuild:AWS CodeBuild／イメージを再作成
 [acct 管理アカウント] p [ou 検証 OU] v [ou 本番 OU] e [acct 監査アカウント] h i [acct 通販アカウント] s [acct 共通ツールアカウント] c b r
 i>e 1; i>c; i>h 2; p>v 3; p>e 4; i>r 5; r>b; b>c 6; c>s''', steps=['Inspector が、EC2 と ECR のイメージを継続してスキャンし、新しい CVE の公開後に再評価します。', 'Security Hub が、ほかの検出結果と関連付けて、先に直すリソースを示します。', 'パッチポリシーが、検証 OU の EC2 に、公開の 1 日後に承認したパッチを適用します。', '本番 OU の EC2 には、公開の 3 日後に承認したパッチを、毎晩 2 時に適用します。', 'EventBridge ルールが、イメージの重大な検出結果を受け取り、CodeBuild を開始します。', 'CodeBuild がイメージを再作成して ECR に push し、ECS の新しいデプロイを開始します。'], d='''し パッチポリシーは、検証 OU 用と、そのほかの OU 用の 2 つを作ります。開始時刻は UTC で指定するので、日本の 2 時は 17:00 です。
し Inspector の委任管理者は、監査アカウントです。自動有効化を設定し、後から加わるアカウントもスキャンの対象にします。
ほ メンテナンスウィンドウは、1 つのアカウントとリージョンの設定です。パッチの適用のほかに、停止やバックアップの処理も順番に実行できます。
試 「更新の後の再起動を、担当者が決めた時刻まで延ばす」→ `RebootOption` を `NoReboot` にします。再起動するまで、その EC2 は非準拠と表示されます。
注 パッチポリシーの対象は、Systems Manager のマネージドノードです。SSM Agent が動いていない EC2 や、権限のない EC2 には適用されません。'''),
 code=dict(title='|パッチベースライン|に、自動で承認する条件を定義する', sec='CloudFormation ・ AWS Systems Manager', cap='公開の 3 日後に自動で承認する、パッチベースラインのテンプレート', lang='yaml', src='''ProdBaseline:
  Type: AWS::SSM::PatchBaseline
  Properties:
    Name: prod-al2023
    OperatingSystem: AMAZON_LINUX_2023
    ApprovalRules:
      PatchRules:
        - ApproveAfterDays: 3
          ComplianceLevel: CRITICAL
          PatchFilterGroup:
            PatchFilters:
              - Key: CLASSIFICATION
                Values: [ Security ]
              - Key: SEVERITY
                Values: [ Critical, Important ]
    RejectedPatches: [ "kernel-6.1.99*" ]
    RejectedPatchesAction: BLOCK''', marks=[(8, 'ApproveAfterDays: 3', '公開の 3 日後に自動で承認します。検証 OU 用では 1 日にします。'), (9, 'ComplianceLevel: CRITICAL', '承認したパッチが未適用の EC2 を、重大な違反として表示します。'), (17, 'BLOCK', '不具合のあるバージョンを、依存パッケージとしてもインストールしません。')], d='''し AWS の定義済みのパッチベースラインは、Amazon Linux 2023 の重大なパッチを公開の 7 日後に承認します。3 日に縮めるには、カスタムで作ります。
し パッチベースラインは OS ごとに作ります。Windows と Linux では、分類と深刻度の値が違います。
ほ 特定のパッチだけを承認するときは、`ApprovedPatches` に CVE の ID やパッケージ名を書きます。`RejectedPatches` にも書くと、拒否が優先されます。
注 Inspector の検出結果は、パッチが適用されるまで残ります。承認を待つ 3 日間は、件数が減りません。'''),
 table=dict(title='脆弱性の更新の方法を、|実行環境|で選ぶ', cols=['実行環境', '検出する機能', '更新の方法'], rows=[('長期間動かす EC2', 'Amazon Inspector', 'Patch Manager のパッチポリシー'), ('Auto Scaling グループの EC2', 'Amazon Inspector', '更新済みの AMI に入れ替える'), ('コンテナ', 'Inspector の ECR スキャン', 'イメージを再作成してデプロイする'), ('Lambda 関数', 'Inspector の Lambda スキャン', 'ライブラリを更新して再デプロイする'), ('Amazon RDS', 'RDS の保留中のメンテナンス', 'メンテナンスウィンドウで適用する')], hi=0, d='''し Lambda のマネージドランタイムは、AWS が更新します。利用者が更新するのは、関数に含めたライブラリです。
し RDS のマルチ AZ では、OS の更新をスタンバイに先に適用し、フェイルオーバーの後に元のプライマリへ適用します。
ほ オンプレミスのサーバーは、ハイブリッドアクティベーションで Systems Manager に登録し、Patch Manager でパッチを適用します。
試 「起動テンプレートを新しい AMI に変えたのに、古い EC2 が残る」→ 変更は、新しく起動する EC2 だけに反映されます。インスタンスの更新で入れ替えます。'''),
 quiz=[('200 アカウントの会社が、EC2・コンテナイメージ・Lambda 関数を、新しい CVE が公開されるたびに再評価し、1 つのアカウントで結果を確認したい。運用の負担が最も少ない方法はどれか。', [('Amazon Inspector の委任管理者を指定し、全アカウントの自動有効化を設定する', '3 種類のリソースを継続してスキャンし、結果を委任管理者のアカウントで確認できます。'), ('パッチポリシーのスキャンを全アカウントに設定し、コンプライアンスを集約する', 'マネージドノードで未適用のパッチを調べる機能です。イメージと関数は対象外です。'), ('GuardDuty のランタイムモニタリングを、全アカウントで有効にする', '実行中の不審な動作を検出します。既知の脆弱性の一覧は作りません。'), ('AWS Config ルールで、承認した AMI とランタイムの使用を評価する', '設定の値を評価する機能です。新しい CVE の情報とは照合しません。')], 'EC2・イメージ・Lambda 関数の継続した脆弱性のスキャンには、Amazon Inspector を使います。'), ('Auto Scaling グループの EC2 に、毎晩 Patch Manager でパッチを適用している。昼に台数が増えると、更新されていない EC2 が起動する。起動にかかる時間は延ばせない。どうするか。', [('EC2 Image Builder で更新済みの AMI を定期的に作り、インスタンスの更新で入れ替える', '新しく起動する EC2 も、最初から更新済みです。起動の時間は変わりません。'), ('パッチポリシーのインストールの間隔を、1 日 1 回から 1 時間ごとに変更する', '次の適用までは、未更新の EC2 が動きます。再起動の回数も増えます。'), ('起動テンプレートのユーザーデータで、起動のたびに最新のパッチを適用する', '更新済みにはなりますが、適用と再起動の分だけ、起動の時間が延びます。'), ('Inspector の検出結果を EventBridge で受け取り、未更新の EC2 を終了する', '代わりの EC2 も同じ AMI から起動するため、未更新のままです。')], 'Auto Scaling の EC2 は、更新済みの AMI を作り、インスタンスの更新で入れ替えます。')])]
SERVICES = [('controltower', 'AWS Control Tower', 'ランディングゾーンを構成し、コントロール付きのアカウントを作成する'),
 ('orgs', 'AWS Organizations', 'OU・SCP・RCP・宣言型ポリシーで、全アカウントの上限と設定を決める'),
 ('cloudtrail', 'AWS CloudTrail', '組織の証跡で、全アカウントの操作を記録する'),
 ('ram', 'AWS RAM', '共有 VPC のサブネットを、OU のアカウントに共有する'),
 ('config', 'AWS Config', '設定の変更を記録し、ルールで評価して修復する'),
 ('securityhub', 'AWS Security Hub CSPM', '標準のコントロールで設定をチェックし、スコアを表示する'),
 ('inspector', 'Amazon Inspector', 'EC2・コンテナイメージ・Lambda 関数の脆弱性を継続してスキャンする'),
 ('ssm', 'AWS Systems Manager', 'Automation で設定を修復し、Patch Manager でパッチを適用する')]
SOURCES = ['https://docs.aws.amazon.com/controltower/latest/userguide/key-changes-lz-v4.html|AWS Control Tower：ランディングゾーン 4.0 の変更点',
 'https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html|AWS CloudTrail：組織の証跡の作成',
 'https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html|Amazon Bedrock：モデル呼び出しのログ記録',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs_Centralization.html|Amazon CloudWatch Logs：複数アカウントのログの一元化',
 'https://docs.aws.amazon.com/vpc/latest/userguide/vpc-sharing.html|Amazon VPC：サブネットの共有',
 'https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies.html|AWS Organizations：ポリシーの種類',
 'https://docs.aws.amazon.com/config/latest/developerguide/remediation.html|AWS Config：非準拠のリソースの修復',
 'https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html|Amazon Inspector の概要',
 'https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-policies.html|AWS Systems Manager：パッチポリシー']
