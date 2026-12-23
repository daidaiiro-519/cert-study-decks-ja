# -*- coding: utf-8 -*-
"""DOP-C02 分野6 その3（タスク 6.3：セキュリティの監視と監査）の原稿。"""
META = dict(gl_per=10,
 id='dop-6c',
 task='6.3',
 title='監視と監査',
 part_title='分野6 その3',
 task_ja='セキュリティの監視と監査の方法を実装する',
 hero=('記録を守り、', '重い順に動く'),
 hero_sub='AWS CloudTrail・AWS Config・AWS Security Hub・Amazon Inspector・Amazon GuardDuty・Amazon Security Lake・Amazon Detective',
 intro='エンドポイントとデータの保護は、自動になりました。最後は監視と監査です。1 日 3,200 件の検出結果から侵入を早く見つけ、影響の範囲まで調査します。',
 how_title='監視と監査は、|記録 → 検出 → 調査|の順に設計する',
 how=[('1. 記録と評価', 'blue', 'cloudtrail:AWS CloudTrail|操作を記録 -> config:AWS Config|設定を評価', ['全アカウントの操作を、1 か所に記録します。', 'ログの削除と改ざんを防ぎます。', '設定が基準に準拠しているかを毎日評価します。']), ('2. 検出と通知', 'purple', 'guardduty:GuardDuty|脅威を検出 -> securityhub:Security Hub|優先順位', ['悪用されやすい脆弱性から修正します。', '関連する検出を、1 件の攻撃にまとめます。', '重大な検出結果だけを、担当者に通知します。']), ('3. 調査', 'green', 'athena:Amazon Athena|ログを検索 -> detective:Amazon Detective|範囲を特定', ['調査の質問から、保存するログを決めます。', '侵入の経路と、影響の範囲を特定します。', '攻撃者が追加した認証情報も削除します。'])],
 goal='侵入に気付くまでの時間を、19 日から 4 分にした構成',
 back='7 つの間違いを直した構成',
 closing=('監査ログを保護し、', '侵入の範囲まで調べる'),
 rules=[('監査ログは、別のアカウントに保存する', '組織の証跡と Object Lock で、停止と削除を防ぐ'), ('検出結果は、関連付けて優先順位を決める', '外部からの到達性・悪用の有無・攻撃の段階で判断する'), ('侵入の対応は、範囲を特定してから終える', '攻撃者が追加したキーと関数も、調べて削除する')],
 next='DOP-C02 の全 6 分野が終わりました。索引から、苦手なケースに戻って復習してください。',
 terms={'ダイジェストファイル': 'CloudTrail が 1 時間ごとに作成する、ログファイルのハッシュ値を記録して署名したファイル', 'コンフォーマンスパック': 'AWS Config のルールと修復アクションを、1 つのテンプレートにまとめて配布する単位', 'AWS Assurance': 'AWS のリソースから監査の証拠を継続的に集め、SOC 2 などのフレームワークに対応付けるサービス', '露出の検出結果': '脆弱性・設定・到達性を関連付け、攻撃の経路になるリソースを示す Security Hub の検出結果', 'Essentials プラン': 'Security Hub CSPM と Inspector を含み、露出の検出結果を使える Security Hub の有料プラン', '到達性': 'インターネットなどの外部から、リソースのポートまで通信が届くかどうか', 'CVSS': '脆弱性の深刻さを 0〜10 の数値で表す、共通の評価方法（Common Vulnerability Scoring System）', 'EPSS': '脆弱性が今後 30 日以内に悪用される確率を推定した値（Exploit Prediction Scoring System）', '拡張スキャン': 'ECR のイメージを Amazon Inspector でスキャンする設定。OS と言語のパッケージが対象', '外部アクセスアナライザー': '組織やアカウントの外部に許可したリソースを検出する、IAM Access Analyzer の機能', 'S3 Protection': 'S3 のデータイベントを分析し、不審な読み取りや削除を検出する GuardDuty の保護プラン', '拡張脅威検出': '複数のイベントと検出結果を関連付け、攻撃シーケンスとして検出する GuardDuty の機能', 'シグナル': 'GuardDuty が関連付けに使う、API の操作や検出結果などの 1 つ 1 つのイベント', 'MITRE ATT&CK': '攻撃者の戦術と手法を分類した、公開の知識ベース', '抑制ルール': '条件に一致する検出結果を、自動でアーカイブして通知の対象から外すルール', 'ワークフローステータス': '検出結果への対応の状況。NEW・NOTIFIED・SUPPRESSED・RESOLVED の 4 つ', 'カスタムアクション': '選択した検出結果を、担当者の操作で EventBridge に送信する Security Hub CSPM の機能', 'OCSF': 'セキュリティのログと検出結果の項目をそろえる、公開の標準（Open Cybersecurity Schema Framework）', 'Security Lake': 'Amazon Security Lake。セキュリティのログを OCSF に変換し、自社の S3 に集約するサービス', 'クエリログ': 'Route 53 VPC Resolver に届いた、VPC の中からの DNS の問い合わせと応答の記録', 'ログアーカイブアカウント': '全アカウントのログを保存する専用のアカウント。閲覧と変更の権限を限定する', '監査アカウント': 'セキュリティサービスの委任管理者として、全アカウントの検出結果を集めるアカウント', 'セッションの取り消し': '指定の時刻より前に発行された、IAM ロールの一時認証情報をすべて拒否する操作', '封じ込め': '侵入の影響が広がらないように、対象のリソースと認証情報を隔離する段階'},
 d_how='''章 タスク 6.3 で問われるのは、監査の記録、脆弱性と脅威の検出、異常の通知、ログの設定、ログと検出結果の分析の 5 つです。
章 共通する考え方は「ログを変更できない場所に保存する」「検出結果を関連付けて、優先順位を決める」です。
読 左の列から順に検討します。左の記録がないと、右の調査で侵入の経路と範囲を特定できません。''',
 d_task='''章 組織の証跡と AWS Config で、操作と設定を記録し、監査の証拠を残します。
章 Inspector と GuardDuty の検出結果を Security Hub に集め、優先順位を決めて通知します。
章 必要なログを Security Lake に集め、Detective と Athena で侵入を調査します。
読 ケース 1・2 が記録と評価、ケース 3〜5 が検出と通知、ケース 6・7 がログと調査です。''',
 goal_g='''
 p=config:Config コンフォーマンスパック／毎日の評価#2 | . | h=securityhub:AWS Security Hub／優先順位と集約#3,5 | v=eventbridge:EventBridge ルール／重大を選択#5 | .
 e=ec2:Amazon EC2／本番のサーバー | i=inspector:Amazon Inspector／脆弱性の検出#3 | . | n=sns:Amazon SNS／重大のトピック#5 | u=users:オンコール担当者
 f=vpcsvc:VPC フローログ／通信の記録#6 | g=guardduty:Amazon GuardDuty／攻撃シーケンス#4 | d=detective:Amazon Detective／範囲の調査#7 | . | .
 t=cloudtrail:CloudTrail 組織の証跡／操作の記録#1 | b=s3:S3 Object Lock／7 年間の保持#1 | y=ci-cube:Amazon Security Lake／OCSF に変換#6 | . | .
 [cloud] p e f t h v i n g d b y [acct 65 のアカウント] p e f [acct 監査アカウント] h v i n g d [acct 管理アカウント] t [acct ログアーカイブアカウント] b y
 p>h; e>i; i>h; g>h; h>v; v>n; n>u; f>g; g>d; t>b; f>y; y>d''',
 d_goal='''章 操作・設定・通信を全アカウントから記録し、監査アカウントで検出・通知・調査を行います。
章 監査ログは、ログアーカイブアカウントに分けて保存します。侵入されたアカウントの管理者も、削除できません。
読 左の列が 65 アカウントのリソースと、管理アカウントの証跡です。中央と右が、監査アカウントのサービスです。
読 Security Hub に集めた検出結果のうち、重大な物だけがオンコール担当者に届きます。下の段は、ログの保存先です。''',
 no=('環境', 'サンプル', 'アカウント', 'リージョン', 'テンプレート', 'インサイト', 'アーカイブ', 'バケット', 'サブスクライバー'))
CASES = [
dict(skill='6.3.K1 6.3.1 6.3.3',
 t='|組織の証跡と S3 Object Lock|で、監査ログを保護する',
 wrong='ログを同じアカウントに保存する',
 right='別のアカウントで削除を防止する',
 need='全アカウントのログを、管理者も削除できない状態で保存し、改ざんがないことを証明したい',
 cmp='''
 . | e=s3:会員のデータ | t-=cloudtrail:アカウントごとの証跡 & o+=cloudtrail:CloudTrail 組織の証跡／データイベント
 u=client:攻撃者役の端末 | . | b-=s3:同じアカウントのログ & l+=s3:S3 Object Lock／別アカウントに 7 年間
 [cloud] e t o b l
 - e>t; t>b; u>b bad 削除
 + e>o; o>l; u>l x 拒否''',
 prob='S3 のデータイベントのログを、各アカウントに保存していた。侵入の訓練で管理者の権限を取られ、ログを削除された。9 アカウントは停止中だった',
 key='「管理者もログを削除できない」→ 組織の証跡と、ログアーカイブアカウントの S3 Object Lock',
 kw=('ログファイルが改ざんされていないことを証明したい', 'CloudTrail のログファイルの整合性の検証', '署名付きのダイジェストファイルと照合する'),
 d='''場 エンドポイントとデータの保護は、自動になりました。次に、外部の専門家に依頼して、侵入の訓練を行います。
場 攻撃者役は、テスト用アカウントの管理者の権限を取得し、最初にデータイベントのログを削除しました。管理イベントは、組織の証跡に残りました。
し 組織の証跡にデータイベントを追加します。メンバーアカウントは、組織の証跡を停止も変更もできません。
し Object Lock のコンプライアンスモードでは、保持期間の中は、ルートユーザーもログを削除できません。
ほ ガバナンスモードは、s3:BypassGovernanceRetention の権限があれば削除できます。
試 「変更した人を過去 90 日から調べる」だけなら、証跡は不要です。CloudTrail のイベント履歴を使います。
注 CloudTrail Lake は、2026 年 5 月 31 日に新規の受付を終了しました。新しい設計では、S3 と Athena を使います。''',
 fig=dict(title='ログを|別のアカウント|に保存し、改ざんの有無を毎日検証する', g='''
 p=s3:Amazon S3／個人情報のバケット | t=cloudtrail:CloudTrail 組織の証跡／2 種類のイベント | b=s3:S3 Object Lock／7 年間の保持 | k=kms:AWS KMS／ログ用のキー | .
 e=ec2:Amazon EC2／設定の変更 | . | d=ci-file:ダイジェストファイル／1 時間ごとに署名 | . | .
 . | c=eventbridge:EventBridge Scheduler／毎日開始 | v=codebuild:AWS CodeBuild／validate-logs | n=sns:Amazon SNS／検証の失敗 | u=users:セキュリティ担当
 [cloud] p e t k b d n v c [acct 65 のアカウント] p e [acct 管理アカウント] t [acct ログアーカイブアカウント] k b d [acct 監査アカウント] n v c
 p>t 1; e>t; t>b 2; k>b dash; t>d 3; c>v 4; d>v; v>n 5; n>u''', steps=['組織の証跡が、全アカウントの管理イベントと、個人情報のバケットのデータイベントを記録します。', 'ログアーカイブアカウントの S3 に保存します。Object Lock が、7 年間の削除を防ぎます。', 'CloudTrail が、ログのハッシュ値に署名したダイジェストファイルを、1 時間ごとに保存します。', 'EventBridge Scheduler が毎日 CodeBuild を開始し、ログとダイジェストファイルを照合します。', 'ログの欠落か変更が見つかると、CodeBuild が SNS に発行し、セキュリティ担当に通知します。'], d='''し 検証には、AWS CLI の `cloudtrail validate-logs` を使います。組織の証跡では、`--account-id` でアカウントを 1 つずつ指定します。
し CodeBuild のロールには、ログの読み取りと、ログ用の KMS キーの復号の権限が必要です。
ほ CloudTrail Insights は、API の呼び出し数とエラー率の急な変化を検出します。ログの改ざんは検証しません。
試 「証跡は有効なのに、S3 の GetObject が記録されない」→ データイベントは既定で無効です。証跡に追加します。
注 Object Lock の既定の保持期間は、設定した後のオブジェクトだけに適用されます。以前のログには、別に設定します。'''),
 code=dict(title='個人情報のバケットの|データイベント|を、証跡に追加する', sec='CloudFormation ・ AWS CloudTrail', cap='全アカウントの管理イベントと、個人情報のバケットの操作を記録する、組織の証跡の定義', lang='yaml', src='''OrgTrail:
  Type: AWS::CloudTrail::Trail
  Properties:
    TrailName: org-trail
    IsLogging: true
    IsOrganizationTrail: true
    IsMultiRegionTrail: true
    EnableLogFileValidation: true
    S3BucketName: minato-org-trail
    KMSKeyId: !Ref TrailKeyArn
    AdvancedEventSelectors:
      - Name: 管理イベント
        FieldSelectors:
          - { Field: eventCategory, Equals: [ Management ] }
      - Name: 個人情報のバケットの操作
        FieldSelectors:
          - { Field: eventCategory, Equals: [ Data ] }
          - { Field: resources.type, Equals: [ "AWS::S3::Object" ] }
          - Field: resources.ARN
            StartsWith: [ "arn:aws:s3:::minato-pii-" ]''', marks=[(6, 'Organization', '組織に参加した新しいアカウントも、自動で記録の対象になります。'), (8, 'Validation', '1 時間ごとに、ダイジェストファイルを作成します。既定は無効です。'), (20, 'minato-pii', 'この名前で始まるバケットだけを記録し、データイベントの料金を抑えます。')], d='''し 1 つのセレクターの中の条件は、すべて満たす必要があります。複数のセレクターは、どれかに一致すれば記録します。
し `readOnly` の条件を追加すると、読み取りか書き込みの一方だけを記録できます。
ほ 基本のイベントセレクターでも、S3・Lambda・DynamoDB のデータイベントを記録できます。操作の名前では選べません。
注 バケットポリシーで、CloudTrail からの書き込みを許可します。`aws:SourceArn` の条件で、自社の証跡に限定します。'''),
 table=dict(title='CloudTrail のイベントを、|種類と既定の設定|で整理する', cols=['種類', '記録する操作の例', '既定の設定'], rows=[('管理イベント', 'RunInstances・CreateRole', '記録する（1 つ目の証跡は無料）'), ('データイベント', 'S3 の GetObject・Lambda の Invoke', '記録しない（有料）'), ('ネットワークアクティビティ', 'VPC エンドポイント経由の呼び出し', '記録しない（有料）'), ('Insights', '呼び出し数やエラー率の急な増加', '記録しない（有料）')], hi=1, d='''し イベント履歴は、証跡がなくても、過去 90 日の管理イベントを表示します。データイベントは表示しません。
ほ S3 のサーバーアクセスログも、オブジェクトへのアクセスを記録します。ただし、すべてのリクエストの記録は保証されません。
試 「Lambda 関数を呼び出した IAM ロールを調べる」「DynamoDB の項目を読み取った人を調べる」→ どちらもデータイベントです。
注 同じ管理イベントを 2 つ目の証跡にも記録すると、料金がかかります。組織の証跡に統合し、各アカウントの証跡を削除します。'''),
 quiz=[('組織の 65 アカウントで、API の操作を 7 年間保存する。メンバーアカウントの管理者にも、記録の停止とログの削除をさせない。ログが改ざんされていないことも証明する。どうするか。', [('組織の証跡で整合性の検証を有効にし、別のアカウントの Object Lock のバケットに保存する', '停止・削除・改ざんのすべてに対応します。新しいアカウントも自動で対象になります。'), ('各アカウントに証跡を作成し、ログ用のバケットで MFA Delete を有効にする', 'アカウントの管理者が、証跡の記録を停止できます。'), ('組織の証跡のログを CloudWatch Logs に送り、保持期間を 7 年に設定する', 'ログの改ざんがないことを、署名で証明する機能がありません。'), ('AWS Config のアグリゲータで、全アカウントの設定の履歴を集約する', 'リソースの設定の履歴です。すべての API の操作は残りません。')], '組織の証跡・別のアカウントの Object Lock・整合性の検証を組み合わせます。'), ('組織の証跡で、全アカウントの操作を記録している。個人情報のファイルを読み取った人を調べたが、S3 の GetObject が 1 件も記録されていない。原因はどれか。', [('証跡で、S3 のデータイベントを有効にしていない', 'データイベントは既定で無効です。有効にした後の操作から記録されます。'), ('証跡で、ログファイルの整合性の検証を有効にしていない', 'ログの改ざんを検証する設定です。記録するイベントの種類は変わりません。'), ('証跡が、1 つのリージョンだけを対象にしている', '全リージョンに変更しても、データイベントは追加されません。'), ('S3 バケットで、バージョニングを有効にしていない', '以前のバージョンを残す設定です。読み取りの記録は残りません。')], 'S3 のオブジェクトの読み書きは、データイベントとして記録します。')]),

dict(skill='6.3.1 6.3.K1',
 t='|Config と Security Hub CSPM|で、設定を毎日評価する',
 wrong='監査の前に手作業で証拠を集める',
 right='毎日評価し、結果を証拠として残す',
 need='設定が社内の基準に準拠しているかを毎日評価し、監査の証拠をすぐに提出したい',
 cmp='''
 . | d=rds:65 アカウントの DB | p+=config:毎日の評価 | e+=eventbridge:評価の結果
 u=users:監査の担当 | . | b+=s3:1 年分の証拠 | f+=firehose:S3 に配信
 [cloud] d p e b f
 - u>d bad 7 週間
 + d>p; p>e; e>f; f>b; u>b 2 日''',
 prob='監査の証拠を、6 人が 7 週間かけて手作業で集めた。しかし、監査の翌月に、暗号化していない DB が 14 個見つかった',
 key='「基準への準拠を継続して評価する」→ Config のコンフォーマンスパックと、Security Hub CSPM の標準',
 kw=('AWS のデータセンターの管理について、監査人に証拠を提出したい', 'AWS Artifact の SOC レポート', '第三者の監査人が、AWS の側の管理を評価したレポート'),
 d='''場 監査ログは、だれも削除できなくなりました。次は、年 1 回の監査です。6 人が 7 週間、設定の画面を保存し続けました。
場 監査には合格しましたが、翌月に、暗号化していない DB が 14 個見つかります。画面が示すのは、保存した日の設定だけでした。
し コンフォーマンスパックは、Config のルールをまとめて全アカウントに配布します。設定の変更のときか、最長 24 時間ごとに評価します。
ほ Audit Manager は、証拠を自動で集めるサービスですが、2026 年 4 月 30 日に新規の受付を終了しました。
ほ 2026 年 12 月に、AWS Assurance の提供が始まりました。証拠を継続的に集め、SOC 2 などのフレームワークに対応付けます。
試 「CIS や PCI DSS の標準で評価する」→ Security Hub CSPM、「自社のルールで評価する」→ Config のルールです。''',
 fig=dict(title='65 アカウントの|評価の結果|を集約し、S3 に証拠を残す', g='''
 p=config:Config コンフォーマンスパック／自社の 42 のルール | h=securityhub:AWS Security Hub CSPM／結果の集約 | e=eventbridge:EventBridge ルール／評価の結果 | n=sns:Amazon SNS／違反の通知 | t=users:担当チーム
 c=config:AWS Config／設定の記録 | . | f=firehose:Amazon Data Firehose／S3 に配信 | a=athena:Amazon Athena／期間で検索 | u=users:監査の担当
 s=securityhub:AWS Security Hub CSPM／標準のコントロール | . | b=s3:Amazon S3／1 年分の証拠 | g=gluecatalog:AWS Glue Data Catalog／結果のテーブル | .
 [cloud] p c s h e n f a b g [acct 65 のアカウント] p c s [acct 監査アカウント] h e n f a [acct ログアーカイブアカウント] b g
 c>p 1; c>s 2; p>h 3; s>h; h>e; e>n 4; n>t; e>f 5; f>b; b>a 6; g>a dash; a>u''', steps=['AWS Config の設定の記録を、コンフォーマンスパックの 42 のルールで評価します。', 'Security Hub CSPM が、CIS や PCI DSS などの標準のコントロールで評価します。', 'すべての評価の結果を、監査アカウントの Security Hub CSPM に集約します。', 'EventBridge ルールが違反を選び、SNS で担当チームに通知します。その日のうちに修正します。', 'すべての結果を、Data Firehose がログアーカイブアカウントの S3 に保存します。', '監査の担当が、Athena で 1 年分の結果を検索します。準備は 7 週間から 2 日になりました。'], d='''し アーカイブされたコントロールの検出結果は、30 日後に削除されます。1 年分を残すには、S3 への保存が必要です。
し Security Hub CSPM のコントロールの多くは、AWS Config の記録を使います。全アカウントとリージョンで、記録を有効にします。
ほ Config アグリゲータでも、評価の結果を 1 つのアカウントに集約して表示できます。標準ごとのスコアは表示しません。
試 「違反を自動で修正する」→ Config ルールの修復アクションです。Systems Manager Automation のランブックを実行します。
注 暗号化していない RDS の DB は、後から暗号化を有効にできません。スナップショットを暗号化してコピーし、復元します。'''),
 code=dict(title='|コンフォーマンスパック|を、組織の全アカウントに配布する', sec='CloudFormation ・ AWS Config', cap='暗号化していない DB と、90 日を超えたアクセスキーを評価する、組織のコンフォーマンスパックの定義', lang='yaml', src='''OrgPack:
  Type: AWS::Config::OrganizationConformancePack
  Properties:
    OrganizationConformancePackName: minato-baseline
    DeliveryS3Bucket: awsconfigconforms-minato-template
    ExcludedAccounts: [ "999900001111" ]
    ConformancePackInputParameters:
      - { ParameterName: MaxKeyAge, ParameterValue: "90" }
    TemplateBody: |
      Parameters: { MaxKeyAge: { Type: String } }
      Resources:
        RdsEncrypted:
          Type: AWS::Config::ConfigRule
          Properties: { ConfigRuleName: rds-encrypted, Source:
            { Owner: AWS, SourceIdentifier: RDS_STORAGE_ENCRYPTED } }
        KeysRotated:
          Type: AWS::Config::ConfigRule
          Properties: { ConfigRuleName: keys-rotated,
            InputParameters: { maxAccessKeyAge: !Ref MaxKeyAge },
            Source: { Owner: AWS,
              SourceIdentifier: ACCESS_KEYS_ROTATED } }''', marks=[(5, 'awsconfigconforms', 'テンプレートの保存先です。バケット名は、この文字列で始めます。'), (6, 'Excluded', '評価から除外するアカウントです。理由と期限を別に記録します。'), (15, 'RDS_STORAGE', 'AWS のマネージドルールの名前です。暗号化のない DB を違反と評価します。')], d='''し 作成できるのは、管理アカウントか委任管理者です。メンバーアカウントは、配布されたルールを変更できません。
し 評価の結果から、準拠の割合を示すスコアが、パックごとに計算されます。
ほ スタックセットでも Config ルールを配布できます。その場合、パックごとのスコアは表示されません。
試 「違反の修復も一緒に配布する」→ 修復アクションを、パックのテンプレートに含めます。配布した後のルールには追加できません。
注 `DeliveryS3Bucket` に保存されるのは、テンプレートだけです。評価の結果は保存されません。'''),
 table=dict(title='|監査で証明する内容|ごとに、使うサービスを選ぶ', cols=['証明する内容', 'サービス', '証拠になる情報'], rows=[('社内の基準への準拠', 'AWS Config のルール', 'ルールごとの評価の結果'), ('業界の標準への準拠', 'Security Hub CSPM', 'CIS・PCI DSS・NIST のスコア'), ('API の操作の履歴', 'AWS CloudTrail', '実行者・時刻・接続元'), ('テンプレートとの一致', 'CloudFormation のドリフト検出', '手動で変更された設定'), ('AWS の側の管理', 'AWS Artifact', 'SOC・ISO のレポート')], hi=0, d='''し ドリフト検出は、スタックの定義と実際の設定を比較します。Config のマネージドルールを使うと、定期的に評価できます。
し Security Hub CSPM のスコアは、評価したコントロールのうち、合格した割合です。
ほ IAM Access Analyzer は、外部に許可したリソースと、使っていない権限を検出します。暗号化などの設定は評価しません。
試 「AWS にないルールで評価する」→ Config のカスタムルールです。Guard の構文か、Lambda 関数で作成します。
注 責任共有モデルでは、データセンターは AWS、リソースの設定は利用者の責任です。両方の証拠を分けて提出します。'''),
 quiz=[('組織の 65 アカウントが、CIS AWS Foundations Benchmark に準拠しているかを継続して評価する。スコアと違反したリソースを 1 つのアカウントで確認したい。運用の負担が最も少ない方法はどれか。', [('Security Hub CSPM を組織で有効にし、中央設定で CIS の標準を有効にする', '用意されたコントロールで評価し、結果を委任管理者のアカウントに集約します。'), ('CIS の項目ごとに Config のカスタムルールを作成し、アグリゲータで集約する', '評価できますが、ルールの作成と更新を自社で続ける必要があります。'), ('Amazon Inspector の CIS スキャンを、全アカウントで有効にする', 'EC2 の OS の設定を評価する機能です。AWS アカウントの設定は対象外です。'), ('AWS Artifact から、CIS に関するレポートをダウンロードする', 'AWS の側の準拠を示すレポートです。自社のリソースは評価しません。')], '業界の標準への準拠は、Security Hub CSPM の標準で継続して評価します。'), ('監査人から、過去 1 年間の評価の結果を求められた。Security Hub CSPM を確認すると、半年前に削除したリソースの検出結果が残っていない。今後、1 年分を残すには、どうするか。', [('EventBridge ルールで検出結果を選び、Data Firehose で S3 に保存する', 'アーカイブされたコントロールの検出結果は、30 日後に削除されます。S3 なら 1 年間残せます。'), ('クロスリージョン集約を設定し、検出結果を 1 つのリージョンに集める', '確認する場所が 1 つになる設定です。保存の期間は延びません。'), ('検出結果のワークフローステータスを、RESOLVED に変更する', '対応の状況を示す項目です。保存の期間は延びません。'), ('コンフォーマンスパックの DeliveryS3Bucket に、S3 バケットを指定する', 'テンプレートの保存先です。評価の結果は保存されません。')], '検出結果を長期間残すには、EventBridge と Data Firehose で S3 に保存します。')]),

dict(skill='6.3.K2 6.3.4',
 t='|Security Hub の露出の検出結果|で、修正の順番を決める',
 wrong='CVSS スコアの高い順に修正する',
 right='到達性と悪用の有無で優先する',
 need='41,000 件の脆弱性から、実際に攻撃される可能性の高い脆弱性を選び、先に修正したい',
 cmp='''
 i=inspector:脆弱性 41,000 件 | h+=securityhub:AWS Security Hub／露出 68 件 | u=users:担当チーム
 m+=macie:機密データの検出 | t-=ec2:社内のテスト用 & e+=ec2:外部に公開した API | .
 [cloud] i h m t e
 - i>u bad スコア順; u>t 先に修正
 + i>h; m>h; h>u; u>e 先に修正''',
 prob='41,000 件の脆弱性を、CVSS スコアの順に修正していた。スコアは中程度でも、実際に攻撃に使われている 1 件が、5 か月残っていた',
 key='「外部から到達でき、悪用されている脆弱性を優先する」→ Security Hub の露出の検出結果',
 kw=('ECR のイメージを、新しい CVE の公開のたびに再スキャンしたい', 'ECR の拡張スキャン（Amazon Inspector）', '基本スキャンは、プッシュのときか手動で実行する'),
 d='''場 設定の違反は、当日に修正されるようになりました。次は、ソフトウェアの脆弱性です。通知の対象は「重大」だけで、残りの一覧は 41,000 件あります。
場 担当者は、スコアの高い順に月 600 件を修正していました。会員の API で攻撃に使われている 1 件は、9,400 番目でした。
し 露出の検出結果は、脆弱性・設定の違反・外部からの到達性・機密データを、リソースの関係から関連付けます。
ほ Inspector のスコアは、CVSS スコアを、到達性と悪用の情報で調整した値です。機密データや IAM の権限は考慮しません。
試 「公開された後で、すぐにパッチを適用できない」→ AWS WAF のルールや SG の制限で、外部からの到達を先に防ぎます。''',
 fig=dict(title='脆弱性・設定・機密データを関連付け、|68 件|に絞る', g='''
 e=ec2:Amazon EC2／会員の API など | i=inspector:Amazon Inspector／脆弱性と到達性 | . | p=ssm:Patch Manager／OS のパッチ | .
 r=ecr:Amazon ECR／コンテナイメージ | c=securityhub:AWS Security Hub CSPM／設定の違反 | h=securityhub:AWS Security Hub／露出の検出結果 | . | u=users:担当チーム
 s=s3:Amazon S3／会員のデータ | m=macie:Amazon Macie／機密データの検出 | . | x=codepipeline:AWS CodePipeline／イメージの再ビルド | .
 [cloud] e r s i c m h p x [acct 65 のアカウント] e r s [acct 監査アカウント] i c m h
 e>i 1; r>i; s>m 2; s>c; i>h 3; c>h; m>h; h>u 4; u>p 5; u>x''', steps=['Inspector が、EC2 と ECR のイメージの脆弱性と、インターネットから到達できるポートを検出します。', 'Macie が機密データのあるバケットを、Security Hub CSPM が設定の違反を検出します。', 'Security Hub がリソースの関係を分析し、68 件の露出の検出結果にまとめます。', '担当チームが、重大度の高い順に対応します。「重大」は 2 日以内に修正します。', 'OS は Patch Manager、ライブラリは再ビルドで修正します。修正後、検出結果は自動で終了します。'], d='''し 露出の重大度は、見つけやすさ、悪用のしやすさ、悪用の可能性（EPSS など）、公開された攻撃コードの有無、影響の大きさで決まります。
し 露出の検出結果には、Security Hub の Essentials プランが必要です。Security Hub CSPM と Inspector の機能を含みます。
ほ Security Hub CSPM は、リソースの設定を、コントロールごとに 1 つずつ評価します。複数の問題の組み合わせは分析しません。
試 「修正しないと決めた脆弱性を、一覧から除く」→ Inspector の抑制ルールです。検出結果は削除されず、非表示になります。
注 Macie は、Essentials プランで自動では有効になりません。機密データを考慮するには、別に有効にします。'''),
 code=dict(title='攻撃コードがあり、|外部から到達できる EC2|を検索する', sec='AWS CLI ・ Amazon Inspector', cap='攻撃コードが公開された脆弱性と、インターネットから到達できるポートを一覧にするコマンド', lang='bash', src='''# 1. 攻撃コードが公開され、修正バージョンがある脆弱性を検索する
aws inspector2 list-findings --filter-criteria '{
    "findingStatus":[{"comparison":"EQUALS","value":"ACTIVE"}],
    "resourceType":[{"comparison":"EQUALS","value":"AWS_EC2_INSTANCE"}],
    "exploitAvailable":[{"comparison":"EQUALS","value":"YES"}],
    "fixAvailable":[{"comparison":"EQUALS","value":"YES"}],
    "epssScore":[{"lowerInclusive":0.1}]}' \\
  --sort-criteria field=EPSS_SCORE,sortOrder=DESC \\
  --query 'findings[].[resources[0].id,
    packageVulnerabilityDetails.vulnerabilityId,epss.score]' \\
  --output table

# 2. インターネットから到達できるポートがある EC2 を検索する
aws inspector2 list-findings --filter-criteria '{
    "findingStatus":[{"comparison":"EQUALS","value":"ACTIVE"}],
    "findingType":[{"comparison":"EQUALS",
      "value":"NETWORK_REACHABILITY"}]}' \\
  --query 'findings[].[resources[0].id,
    networkReachabilityDetails.openPortRange.begin]' \\
  --output table''', marks=[(5, 'exploitAvailable', '攻撃コードが公開された脆弱性だけを選びます。'), (8, 'EPSS_SCORE', '30 日以内に悪用される確率の推定値です。高い順に表示します。'), (17, 'NETWORK_REACHABILITY', '1 と 2 の両方にあるインスタンスを、最初に修正します。')], d='''し `fixAvailable` が NO の脆弱性には、修正バージョンがありません。通信の制限か、パッケージの削除で対応します。
し 委任管理者のアカウントで実行すると、メンバーアカウントの検出結果も含みます。
ほ Security Hub の露出の検出結果は、この 2 つの照合に加えて、IAM の権限と機密データも自動で関連付けます。
試 「重大な脆弱性のあるイメージを、デプロイの前に止める」→ CodePipeline の Inspector のアクションで、件数のしきい値を設定します。
注 到達性の検出の対象は、EC2 だけです。コンテナと Lambda 関数は、公開の設定を別に確認します。'''),
 table=dict(title='脆弱性と設定の問題を、|検出の対象|ごとのサービスで調べる', cols=['検出の対象', 'サービス', '検出する問題'], rows=[('OS とパッケージ', 'Amazon Inspector', '公開された脆弱性（CVE）'), ('自社のコードと IaC', 'Inspector のコードセキュリティ', '危険な実装と依存関係'), ('AWS リソースの設定', 'Security Hub CSPM・Config', '公開や暗号化なしなどの違反'), ('外部との共有と権限', 'IAM Access Analyzer', '外部アクセスと未使用の権限'), ('複数の問題の組み合わせ', 'AWS Security Hub', '攻撃の経路になる露出')], hi=4, d='''し Inspector の対象は、EC2・ECR のイメージ・Lambda 関数・コードリポジトリです。RDS などのマネージドサービスは対象外です。
ほ GuardDuty は、発生した脅威を検出します。攻撃の前に修正する問題は、この表のサービスで検出します。
ほ AWS Continuum for penetration testing（旧 AWS Security Agent）は、動作中のアプリに侵入テストを行うサービスです。
試 「使っているパッケージの一覧（SBOM）を出力する」→ Amazon Inspector です。CycloneDX か SPDX の形式で、S3 に保存します。'''),
 quiz=[('65 アカウントで Inspector を有効にし、41,000 件の脆弱性が見つかった。修正できる人数は限られる。インターネットから到達でき、機密データに接続できるリソースを、自動で優先したい。どうするか。', [('Security Hub の露出の検出結果を使い、重大度の高い順に修正する', '脆弱性・到達性・機密データを関連付けて、優先順位を示します。'), ('Inspector の検出結果を、CVSS の基本スコアの順に修正する', '到達性を考慮しません。外部から到達できないサーバーが先になることがあります。'), ('Security Hub CSPM のスコアが低いアカウントから修正する', '標準への準拠の割合です。脆弱性の悪用のしやすさは示しません。'), ('Patch Manager で、重大度が「重大」のパッチだけを適用する', '中程度のスコアで悪用されている脆弱性と、アプリのライブラリが残ります。')], '到達性・悪用の有無・機密データを組み合わせて、修正の順番を決めます。'), ('S3 バケット・KMS キー・IAM ロールのうち、組織の外部のアカウントに許可しているリソースを、65 アカウントから継続して検出したい。どうするか。', [('IAM Access Analyzer の外部アクセスアナライザーを、組織の単位で作成する', 'リソースベースのポリシーを分析し、組織の外部に許可したリソースを検出します。'), ('Amazon Inspector を、委任管理者から組織全体で有効にする', 'ソフトウェアの脆弱性と、EC2 のポートの到達性を検出します。ポリシーは分析しません。'), ('Amazon Macie の自動機密データ検出を、組織全体で有効にする', '対象は S3 だけです。KMS キーと IAM ロールの許可は検出しません。'), ('Amazon GuardDuty の S3 Protection を、組織全体で有効にする', '不審なデータの操作を検出します。外部に許可しただけのリソースは対象外です。')], '外部に許可したリソースは、IAM Access Analyzer で検出します。')]),

dict(skill='6.3.K3 6.3.K2',
 t='|GuardDuty の攻撃シーケンス|で、侵入を早く検出する',
 wrong='重大度の低い検出を個別に閉じる',
 right='関連する検出を 1 件にまとめる',
 need='複数の小さな異常を、1 つの攻撃として早く検出したい',
 cmp='''
 k=iam:AWS IAM／漏えいしたキー | g-=guardduty:「低」の検出 4 件 & s+=guardduty:攻撃シーケンス 1 件 | . | u=users:オンコール担当者
 b=s3:会員のデータ | e+=eventbridge:「重大」を選択 | n+=sns:重大の通知 | .
 [cloud] k g s e b n
 - k>g; k>b bad; g>u bad 個別に閉じる
 + k>s; b>s; s>e; e>n; n>u''',
 prob='漏えいしたアクセスキーによる侵入で、GuardDuty が検出した「低」の 4 件を、別々の担当者が閉じていた。気付くまで 19 日かかった',
 key='「複数のイベントを、1 つの攻撃として検出する」→ GuardDuty の拡張脅威検出（攻撃シーケンス）',
 kw=('EC2 のロールの一時認証情報が、AWS の外部で使われた', 'GuardDuty の基本の脅威検出', '証跡やフローログを設定しなくても検出できる'),
 d='''場 脆弱性は、優先順位の順に修正されるようになりました。次に、ビルドの環境変数からアクセスキーが漏えいした事故を振り返ります。
場 GuardDuty は、そのキーによる異常な操作を 4 件検出していました。重大度は「低」で、「高」以上だけを送る通知の対象外でした。
し 攻撃シーケンスは、24 時間の範囲のイベントと検出結果を関連付けます。重大度は、すべて「重大」です。
し 当時は S3 Protection が無効で、データの読み取りを分析していませんでした。S3 を含む攻撃シーケンスには、S3 Protection が必要です。
ほ Amazon Detective は、検出の後に、原因と範囲を調査するサービスです。新しい攻撃の検出には使いません。
試 「拡張脅威検出を有効にする」→ 操作は不要です。GuardDuty を有効にすると、追加料金なしで動作します。''',
 fig=dict(title='攻撃を|1 件の「重大」|にまとめ、キーを自動で無効にする', g='''
 k=iam:AWS IAM／漏えいしたキー | . | x=sfn:AWS Step Functions／キーの無効化 | . | .
 t=cloudtrail:AWS CloudTrail／管理イベント | g=guardduty:Amazon GuardDuty／攻撃シーケンス | e=eventbridge:EventBridge ルール／「重大」を選択 | n=sns:Amazon SNS／重大のトピック | u=users:オンコール担当者
 s=s3:Amazon S3／データイベント | . | . | . | .
 [cloud] k t s x g e n [acct 65 のアカウント] k t s [acct 監査アカウント] x g e n
 t>g 1; s>g 2; g>e 3; e>n 4; n>u; e>x 5; x>k''', steps=['GuardDuty が、管理イベント・VPC フローログ・DNS のログを、自動で取得して分析します。', 'S3 Protection を全アカウントで有効にし、S3 オブジェクトの読み取りも分析します。', '関連するイベントを 1 件の攻撃シーケンスにまとめ、EventBridge に送信します。', 'SNS が、オンコール担当者に SMS を送ります。訓練では、4 分で通知が届きました。', 'Step Functions が、対象アカウントのロールを引き受け、漏えいしたキーを無効にします。'], d='''し 関連付けの対象には、単独では脅威と判断しない弱いシグナルも含みます。結果には、MITRE ATT&CK の戦術の名前と時系列が付きます。
し 検出結果の更新を EventBridge に送る間隔は、既定で 6 時間です。15 分か 1 時間に変更できます。
試 「コンテナの中の不審なプロセスを検出する」→ GuardDuty の Runtime Monitoring です。
注 抑制ルールで自動的にアーカイブした検出結果は、攻撃シーケンスの関連付けに使われません。ルールの条件を広くしすぎないようにします。
注 キーを無効にしても、そのキーで引き受けたロールの一時認証情報は、有効期限まで使えます。ロールのセッションも取り消します。'''),
 code=dict(title='|S3 Protection|を、組織の全アカウントで有効にする', sec='AWS CLI ・ Amazon GuardDuty', cap='監査アカウントで、保護プランの自動有効化と、サンプルの検出結果の作成を行うコマンド', lang='bash', src='''# 1. 既存と新規の全アカウントで、保護プランを有効にする
aws guardduty update-organization-configuration \\
  --detector-id "$DETECTOR" \\
  --auto-enable-organization-members ALL \\
  --features '[
    {"Name":"S3_DATA_EVENTS","AutoEnable":"ALL"},
    {"Name":"EKS_AUDIT_LOGS","AutoEnable":"ALL"},
    {"Name":"RUNTIME_MONITORING","AutoEnable":"ALL"}]'

# 2. 重大度が「高」以上の検出結果を、重大度の順に表示する
aws guardduty list-findings --detector-id "$DETECTOR" \\
  --finding-criteria '{"Criterion":{
    "severity":{"GreaterThanOrEqual":7},
    "service.archived":{"Equals":["false"]}}}' \\
  --sort-criteria AttributeName=severity,OrderBy=DESC

# 3. サンプルの検出結果を作成し、通知が届くかを確認する
aws guardduty create-sample-findings \\
  --detector-id "$DETECTOR" \\
  --finding-types "AttackSequence:S3/CompromisedData"''', marks=[(6, 'S3_DATA_EVENTS', 'S3 Protection の機能の名前です。証跡のデータイベントの設定は不要です。'), (13, '7', '7.0 以上が「高」、9.0 以上が「重大」です。'), (18, 'sample', '検出から通知までの動作を、毎月の訓練で確認します。')], d='''し Runtime Monitoring には、セキュリティエージェントが必要です。エージェントの自動管理は、`AdditionalConfiguration` で別に有効にします。
し 保護プランは、リージョンごとに設定します。DR 用の大阪リージョンでも、同じコマンドを実行します。
ほ 証跡のデータイベントは、自社の調査のための記録です。GuardDuty は、別に取得したイベントを分析し、ログは保存しません。
注 サンプルの検出結果も、EventBridge に送信されます。Step Functions の最初のステップでサンプルかどうかを確認します。'''),
 table=dict(title='クラウドの|一般的な脅威|ごとに、検出と対策を決める', cols=['脅威', '検出するサービス', '対策'], rows=[('漏えいしたアクセスキー', 'GuardDuty（異常な API の操作）', 'IAM ロールの一時認証情報に変更'), ('公開された S3 バケット', 'IAM Access Analyzer・Config', 'ブロックパブリックアクセス'), ('暗号化しない Web の通信', 'Security Hub CSPM・Config', 'HTTPS へのリダイレクト'), ('暗号資産のマイニング', 'GuardDuty（不審な通信先）', 'SCP でリージョンを制限'), ('データの削除と脅迫', 'GuardDuty（S3 の異常な操作）', '論理エアギャップボールト')], hi=0, d='''し S3 の新しいオブジェクトは、2023 年 1 月から、既定で SSE-S3 により暗号化されます。基準で KMS キーを求める場合は、Config で評価します。
ほ GuardDuty は、公開されたバケットへの設定の変更を検出します。すでに公開されているバケットの一覧は、IAM Access Analyzer で確認します。
試 「アクセスキーが公開のリポジトリに見つかった」→ キーを無効にし、CloudTrail で使用の履歴を調べ、認証情報を交換します。
注 キーを先に削除すると、無効にしたときの影響を確認できず、元に戻せません。無効にしてから削除します。'''),
 quiz=[('認証情報の侵害から S3 のデータの持ち出しまでを、1 件の「重大」の検出結果として受け取りたい。65 アカウントで GuardDuty を有効にしているが、保護プランは使っていない。運用の負担が最も少ない方法はどれか。', [('GuardDuty の S3 Protection を、組織の全アカウントで有効にする', '拡張脅威検出は自動で動作します。S3 を含む攻撃シーケンスには、S3 Protection が必要です。'), ('検出結果を EventBridge で Lambda 関数に送り、同じ IAM ユーザーの検出をまとめる', '関連付けの処理を、自社で開発して運用する必要があります。'), ('Amazon Macie の自動機密データ検出を、全アカウントで有効にする', '機密データの場所を検出します。攻撃者の操作は検出しません。'), ('Amazon Detective を、全アカウントで有効にする', '検出の後の調査に使います。攻撃を「重大」として通知する機能ではありません。')], 'S3 を含む攻撃シーケンスを検出するには、S3 Protection を有効にします。'), ('GuardDuty が、UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.OutsideAWS を検出した。被害を止めるために、最初に行うことはどれか。', [('EC2 のロールのアクティブなセッションを取り消し、インスタンスを隔離する', 'EC2 のロールの一時認証情報が、AWS の外部で使われています。取り消すと拒否されます。'), ('検出結果にある IAM ユーザーのアクセスキーを無効にする', '名前に IAMUser とありますが、使われたのは EC2 のロールの一時認証情報です。'), ('インスタンスを終了し、新しいインスタンスに入れ替える', '盗まれた一時認証情報は、有効期限まで外部で使えます。'), ('セキュリティグループで、インスタンスの送信を拒否する', '外部からの API の呼び出しは、このインスタンスを経由しません。')], '盗まれた一時認証情報は、ロールのセッションの取り消しで無効にします。')]),

dict(skill='6.3.2',
 t='|自動化ルールと EventBridge|で、重大な検出だけを通知する',
 wrong='全件を 1 つのチャンネルに送る',
 right='重大度と担当ごとに通知を分ける',
 need='重大な検出結果を、最初の対応と一緒に、担当者へすぐに通知したい',
 cmp='''
 h=securityhub:AWS Security Hub CSPM／1 日 3,200 件 | e-=eventbridge:全件を送信 & r+=eventbridge:重大度で分類 | n-=sns:1 つのトピック & m+=sns:重大のトピック | u=users:セキュリティ担当
 a+=tag:自動化ルール | . | t+=sns:チームのトピック | w+=users:担当チーム
 [cloud] h e r n m a t
 - h>e; e>n; n>u bad 40 件だけ
 + a>h; h>r; r>m; r>t; m>u; t>w''',
 prob='1 日 3,200 件の検出結果を、1 つのチャンネルに送っていた。重大な 1 件が埋もれ、3 日間だれも気付かなかった',
 key='「重大な検出結果だけを、担当者に通知する」→ Security Hub CSPM の自動化ルールと、EventBridge・SNS',
 kw=('ルートユーザーのサインインを、すぐに通知したい', 'CloudTrail 経由の EventBridge ルールと SNS', 'サインインのイベントは、バージニア北部に届くことがある'),
 d='''場 GuardDuty は、攻撃を 1 件にまとめるようになりました。しかし、Inspector・Macie・Config の結果も含めた 3,200 件が、1 つのチャンネルに届きます。
場 担当者が確認できるのは、1 日 40 件です。DB のスナップショットが公開されたという検出結果に、3 日間気付きませんでした。
し 自動化ルールは、アカウント ID などの条件に一致した検出結果の、重大度やワークフローステータスを自動で変更します。
し ルールは 100 個まで作成でき、番号の小さい順に適用されます。EventBridge のルールより先に動作します。
ほ GuardDuty の抑制ルールの対象は、GuardDuty の検出結果だけです。
試 「検出結果から、Jira のチケットを自動で作成する」→ AWS Security Hub の自動化ルールです。Jira と ServiceNow に送信できます。''',
 fig=dict(title='通知を|重大度と担当チーム|で分け、1 日 11 件に減らす', g='''
 g=guardduty:Amazon GuardDuty／脅威 | r=tag:自動化ルール／重大度の変更と抑制 | c=eventbridge:EventBridge ルール／重大 | p=sns:Amazon SNS／重大のトピック | o=users:オンコール担当者
 i=inspector:Amazon Inspector／脆弱性 | h=securityhub:AWS Security Hub CSPM／検出結果の集約 | w=tag:インサイト／「中」と「低」を集計 | . | .
 m=macie:Amazon Macie／機密データ | . | e=eventbridge:EventBridge ルール／高 | q=sns:Amazon SNS／チームのトピック | t=users:担当チーム
 [cloud] g i m r h c w e p q [acct 監査アカウント] g i m r h c w e p q
 g>h 1; i>h; m>h; r>h 2; h>c 3; c>p; p>o; h>e 4; e>q; q>t; h>w 5''', steps=['GuardDuty・Inspector・Macie の検出結果を、監査アカウントの Security Hub CSPM に集約します。', '自動化ルールが、本番の重大度を上げ、テスト用を下げ、確認済みの検出結果を抑制します。', 'EventBridge ルールが「重大」を選び、SNS がオンコール担当者に SMS を送ります。', '「高」の検出結果は、アカウント ID で担当チームを判定し、チームのトピックに送ります。', '「中」と「低」は通知しません。毎週、インサイトで件数の多いリソースから確認します。'], d='''し コントロールの重大度は、リソースの重要性を考慮しません。本番かテスト用かは、自動化ルールで反映します。
し 重大度は、CRITICAL・HIGH・MEDIUM・LOW・INFORMATIONAL の 5 つです。
ほ EventBridge だけでも通知先は分けられます。ただし、Security Hub CSPM の一覧に表示される重大度は変わりません。
試 「担当者が選んだ検出結果だけを、対応のワークフローに送る」→ カスタムアクションと EventBridge ルールです。
注 カスタマーマネージドキーで暗号化した SNS トピックでは、キーポリシーで EventBridge に使用を許可します。許可がないと、通知は届きません。'''),
 code=dict(title='重大な検出結果に、|最初の対応|を付けて通知する', sec='CloudFormation ・ Amazon EventBridge', cap='重大で未対応の検出結果を選び、読みやすい文に変換して SNS に送る、EventBridge ルールの定義', lang='yaml', src='''Critical:
  Type: AWS::Events::Rule
  Properties:
    EventPattern:
      source: [ aws.securityhub ]
      detail-type: [ Security Hub Findings - Imported ]
      detail:
        findings:
          Severity: { Label: [ CRITICAL ] }
          Workflow: { Status: [ NEW ] }
          RecordState: [ ACTIVE ]
    Targets:
      - Id: oncall
        Arn: !Ref OnCallTopic
        InputTransformer:
          InputPathsMap: { t: "$.detail.findings[0].Title",
            a: "$.detail.findings[0].AwsAccountId",
            r: "$.detail.findings[0].Resources[0].Id" }
          InputTemplate: |
            "重大：<t>（アカウント <a>、対象 <r>）"
            "最初の対応：ランブック SEC-01 で、対象を隔離する"''', marks=[(10, 'NEW', '未対応の検出結果だけを選びます。対応を始めたら NOTIFIED に変更します。'), (16, 'InputPaths', '検出結果の JSON から、題・アカウント・リソースを取り出します。'), (21, '最初の対応', '担当者が、通知を読んで最初の作業を始められます。')], d='''し Security Hub CSPM は、検出結果の作成と更新のたびに、`Security Hub Findings - Imported` のイベントを送信します。
し SNS のトピックポリシーで、`events.amazonaws.com` からの `sns:Publish` を許可します。
ほ AWS Security Hub のイベントは `Findings Imported V2` で、形式は OCSF です。項目の名前が違うので、イベントパターンも変わります。
試 「ルールは一致しているのに、通知が届かない」→ `FailedInvocations` のメトリクスと、トピックポリシーを確認します。'''),
 table=dict(title='|異常なイベント|ごとに、検知と通知の方法を決める', cols=['イベント', '検知の方法', '通知と対応'], rows=[('重大な検出結果', 'Security Hub CSPM と EventBridge', 'SNS の SMS'), ('ルートユーザーのサインイン', 'CloudTrail 経由の EventBridge', 'SNS の SMS'), ('拒否された API の急な増加', 'メトリクスフィルター', 'CloudWatch アラームと SNS'), ('コストの急な増加', 'Cost Anomaly Detection', 'SNS かメール'), ('設定の違反', 'Config ルールと EventBridge', '自動修復と、チームへの通知')], hi=0, d='''し メトリクスフィルターは、CloudWatch Logs に送った証跡のログから、`AccessDenied` などのエラーを数えます。
し 件数のしきい値を決められない場合は、CloudWatch の異常検出を使います。過去の値から、通常の範囲を計算します。
ほ CloudTrail Insights も、API の呼び出し数とエラー率の異常を検出します。アプリのログは対象外です。
試 「5 分間に 3 回のサインインの失敗を通知する」→ メトリクスフィルターとアラームです。EventBridge ルールは、イベントを 1 件ずつ判定します。'''),
 quiz=[('65 アカウントの検出結果を、Security Hub CSPM に集約している。テスト用アカウントは重大度を下げ、決済の本番アカウントは上げたい。コードを書かずに、自動で変更するには、どうするか。', [('Security Hub CSPM の自動化ルールで、アカウント ID の条件と重大度を設定する', '検出結果の作成と更新のときに、重大度などの項目を自動で変更します。'), ('EventBridge の入力トランスフォーマーで、通知の重大度を書き換える', '通知の文だけが変わります。Security Hub CSPM の検出結果は変わりません。'), ('GuardDuty の抑制ルールで、テスト用アカウントの検出結果をアーカイブする', '対象は GuardDuty の検出結果だけです。本番の重大度も上げられません。'), ('カスタムアクションを作成し、EventBridge から Lambda 関数を呼び出す', '担当者の操作と、関数のコードが必要です。')], '検出結果の重大度は、Security Hub CSPM の自動化ルールで変更します。'), ('EventBridge ルールが、Security Hub CSPM の「重大」の検出結果を SNS に送る。対応中の同じ検出結果が、更新のたびに何度も通知される。未対応の検出結果だけを通知するには、どうするか。', [('ワークフローステータスが NEW の検出結果だけを選び、対応を始めたら NOTIFIED に変更する', '対応中の検出結果の更新は、ルールの条件に一致しなくなります。'), ('SNS のサブスクリプションフィルターポリシーで、「重大」だけを選ぶ', '重大度は、すでにルールで選んでいます。更新のたびの通知は減りません。'), ('EventBridge ルールのターゲットで、再試行の回数を 0 回に設定する', '送信に失敗したときの設定です。更新は、別のイベントとして届きます。'), ('RecordState が ACTIVE の検出結果だけを選ぶ', '対応中の検出結果も ACTIVE なので、更新のたびに通知されます。')], '未対応かどうかは、ワークフローステータスで判定します。')]),

dict(skill='6.3.3 6.3.K1',
 t='|VPC Resolver のクエリログ|で、通信先の名前を記録する',
 wrong='フローログだけを 2 年間保存する',
 right='調査の質問から、ログを選ぶ',
 need='侵入の調査に必要なログを残し、ログのコストも減らしたい',
 cmp='''
 f=vpcsvc:VPC フローログ | s-=s3:すべてを 2 年間保存 & y+=ci-cube:Amazon Security Lake／OCSF に変換 | a=athena:Amazon Athena／調査のクエリ
 d+=r53:Route 53 VPC Resolver／クエリログ | . | .
 - f>s 月 410 万円; s>a bad IP だけ
 + f>y 本番だけ; d>y; y>a 名前も検索''',
 prob='すべての VPC フローログを S3 に 2 年間保存し、月 410 万円かかっていた。DNS のクエリログはなく、送信先のドメイン名が分からなかった',
 key='「EC2 が、どのドメイン名を問い合わせたかを調べる」→ Route 53 VPC Resolver のクエリログ',
 kw=('通信の中身（パケット）まで調査したい', 'VPC トラフィックミラーリング', 'フローログに残るのは、IP アドレス・ポート・通信量など'),
 d='''場 重大な検出結果は、担当者に届くようになりました。次の訓練で、「この EC2 は、どこにデータを送信したか」を調べます。
場 フローログは 2 年分ありますが、分かるのは IP アドレスだけです。許可した通信も含む DNS のクエリログは、ありませんでした。
し クエリログには、問い合わせたドメイン名・応答・送信元のインスタンス ID が残ります。
し 調査の質問を先に書き出し、回答に必要なログを選びます。フローログは本番だけを対象にし、月 96 万円になりました。
ほ Network Firewall のアラートログには、拒否かアラートのルールに一致した通信だけが残ります。
試 「自社の公開ドメインへの問い合わせを記録する」→ Route 53 のパブリックホストゾーンのクエリログです。VPC からの問い合わせは対象外です。''',
 fig=dict(title='ログを |OCSF と Parquet| に変換し、1 つのクエリで調べる', g='''
 f=vpcsvc:VPC フローログ／本番のアカウント | . | b=s3:Amazon S3／1 年間の保存 | . | .
 d=r53:Route 53 VPC Resolver／DNS のクエリログ | y=ci-cube:Amazon Security Lake／ログの収集と変換 | . | a=athena:Amazon Athena／SQL で検索 | u=users:セキュリティ担当
 k=eks:Amazon EKS／監査ログ | . | g=gluecatalog:AWS Glue Data Catalog／ログのテーブル | . | .
 [cloud] f d k y b g a [acct 65 のアカウント] f d k [acct ログアーカイブアカウント] y b g [acct 監査アカウント] a
 f>y 1; d>y 2; k>y; y>b 3; y>g; b>a 4; g>a; a>u 5''', steps=['Security Lake が、本番のアカウントの VPC フローログを直接収集します。', 'DNS のクエリログと EKS の監査ログは、全アカウントから収集します。', 'Security Lake がログを OCSF の形式に変換し、Parquet で S3 に保存して、テーブルを更新します。', '監査アカウントの Athena が、共有されたテーブルを使い、指定した日付のログだけを読み取ります。', '担当者が、EC2 の問い合わせたドメイン名と通信量を、1 つのクエリで調べます。'], d='''し Security Lake は、フローログやクエリログを独自に収集します。VPC でフローログを設定する必要はありません。
し 監査アカウントを、クエリアクセスのサブスクライバーに登録します。AWS Lake Formation が、テーブルを共有します。
ほ フローログを S3 に直接出力する方法でも、Parquet を選べます。OCSF への変換は、自社で行います。
試 「NAT ゲートウェイを通る通信の、元の送信元を調べる」→ フローログのカスタム形式に、`pkt-srcaddr` を追加します。
注 VPC Resolver がキャッシュから応答した問い合わせは、クエリログに残りません。
注 以前のフローログの出力の設定は、削除します。残すと、両方の収集に料金がかかります。'''),
 code=dict(title='アカウントとログの種類を選び、|Security Lake| で収集する', sec='CloudFormation ・ Amazon Security Lake', cap='フローログは本番だけ、DNS のクエリログは全アカウントから収集する、Security Lake の定義', lang='yaml', src='''Lake:
  Type: AWS::SecurityLake::DataLake
  Properties:
    MetaStoreManagerRoleArn: !GetAtt MetaStoreRole.Arn
    LifecycleConfiguration: { Expiration: { Days: 365 },
      Transitions: [ { Days: 30, StorageClass: GLACIER_IR } ] }
FlowLogs:
  Type: AWS::SecurityLake::AwsLogSource
  Properties:
    DataLakeArn: !GetAtt Lake.Arn
    SourceName: VPC_FLOW
    SourceVersion: "2.0"
    Accounts: !Ref ProductionAccounts
DnsLogs:
  Type: AWS::SecurityLake::AwsLogSource
  DependsOn: FlowLogs
  Properties:
    DataLakeArn: !GetAtt Lake.Arn
    SourceName: ROUTE53
    SourceVersion: "2.0"
    Accounts: !Ref AllAccounts''', marks=[(6, 'GLACIER_IR', '30 日後に移行します。Athena でそのまま検索できるストレージクラスです。'), (13, 'Production', '本番のアカウントだけを指定し、フローログの量を減らします。'), (19, 'ROUTE53', 'VPC Resolver のクエリログです。問い合わせたドメイン名が残ります。')], d='''し `MetaStoreManagerRoleArn` は、新しいログのパーティションを Glue Data Catalog に追加するためのロールです。
し ログの種類には、CloudTrail・EKS の監査ログ・AWS WAF・Security Hub CSPM の検出結果も指定できます。
ほ CloudTrail の管理イベントを収集するには、読み取りと書き込みの管理イベントを記録する、組織の証跡が必要です。
試 「他社の製品や、自社のアプリのログも一緒に検索する」→ OCSF に変換し、カスタムソースとして追加します。
注 S3 Glacier Flexible Retrieval と Deep Archive に移行したログは、復元するまで Athena で検索できません。'''),
 table=dict(title='|調査の質問|ごとに、有効にするログを選ぶ', cols=['調査の質問', '必要なログ', '記録されない情報'], rows=[('通信した IP アドレスと通信量', 'VPC フローログ', 'ドメイン名と通信の中身'), ('問い合わせたドメイン名', 'VPC Resolver のクエリログ', '実際の通信の量'), ('届いたリクエストの URL', 'ALB・CloudFront・WAF のログ', 'VPC の中の通信'), ('Kubernetes の API の操作', 'EKS の監査ログ', 'コンテナの中のプロセス'), ('アプリの処理とエラー', 'CloudWatch Logs のアプリのログ', 'AWS の API の操作')], hi=1, d='''し フローログの集約間隔は、1 分か 10 分です。Nitro のインスタンスでは、設定にかかわらず 1 分以内です。
し EKS の監査ログは、既定では CloudWatch Logs に出力されません。クラスターごとに `audit` を有効にします。
ほ フローログの保存先は、CloudWatch Logs・S3・Data Firehose です。短期間の検索は CloudWatch Logs、長期間の保存は S3 が向きます。
試 「フローログに記録されない通信はどれか」→ Amazon の DNS サーバー、インスタンスメタデータ、DHCP への通信です。
注 アプリのログに、個人情報を出力しません。CloudWatch Logs のデータ保護ポリシーでも、マスクできます。'''),
 quiz=[('VPC の EC2 が、どのドメイン名を問い合わせたかを、後からインスタンスごとに調べたい。拒否した通信だけでなく、許可した通信も対象にする。どのログを有効にするか。', [('Route 53 VPC Resolver のクエリログ', '問い合わせたドメイン名・応答・送信元のインスタンス ID が残ります。'), ('VPC フローログ', 'IP アドレス・ポート・通信量は残りますが、ドメイン名は残りません。'), ('Route 53 のパブリックホストゾーンのクエリログ', 'インターネットから、自社のドメインへの問い合わせの記録です。'), ('AWS Network Firewall のアラートログ', '拒否かアラートのルールに一致した通信だけが残ります。')], 'VPC の中からの DNS の問い合わせは、VPC Resolver のクエリログに残します。'), ('65 アカウントの VPC フローログを、テキスト形式で S3 に保存し、Athena で毎日検索している。スキャンの料金と検索の時間を減らしたい。どうするか。', [('Parquet で出力し、日付のパーティションをクエリの条件に指定する', '必要な列と日付だけを読み取るので、スキャンする量が減ります。'), ('Athena のワークグループで、クエリごとのスキャン量の上限を設定する', '上限を超えたクエリを停止する機能です。検索の結果が得られなくなります。'), ('フローログの最大集約間隔を、10 分から 1 分に変更する', '記録の件数が増え、スキャンする量も増えます。'), ('S3 ライフサイクルで、ログを S3 Glacier Flexible Retrieval に移行する', '保存の料金は減りますが、復元するまで Athena で検索できません。')], 'Athena の料金は、Parquet とパーティションで、スキャン量を減らして抑えます。')]),

dict(skill='6.3.4 6.3.K3',
 t='|Amazon Detective|で、侵入の経路と影響の範囲を特定する',
 wrong='検出された EC2 だけを作り直す',
 right='経路と範囲を特定して排除する',
 need='侵入の経路と影響の範囲を調べ、攻撃者が残した認証情報もすべて排除したい',
 cmp='''
 a=client:攻撃者の端末 | e=ec2:侵入された EC2 | l=lambda:追加された関数
 . | k=iam:AWS IAM／追加されたキー | d+=detective:Amazon Detective／範囲の特定
 [cloud] e l k d
 - a>e x 作り直し; a>k bad 9 日後; k>l bad
 + a>e x; a>k x 削除; d>k; d>l''',
 prob='侵入された EC2 を 1 台だけ作り直し、対応を終えた。攻撃者が追加したアクセスキーと Lambda 関数が残り、9 日後に再び侵入された',
 key='「検出結果から、関係するロール・IP アドレス・過去の動作を調査する」→ Amazon Detective',
 kw=('3 年前からの CloudTrail のログを、SQL で検索したい', 'S3 の組織の証跡と、Amazon Athena', 'Detective が保持するデータは、最長 1 年分'),
 d='''場 調査に必要なログもそろいました。その後、会員の API の EC2 に侵入されましたが、4 分で検出できました。
場 担当者は、その 1 台を作り直して対応を終えました。しかし 9 日後、同じ攻撃者が、前に追加したアクセスキーで再び侵入しました。
し Detective は、CloudTrail・VPC フローログ・GuardDuty の検出結果などを自動で関連付け、最長 1 年分の動作をグラフで表示します。
し 検出の時刻から過去に戻って経路を、その後の操作から範囲を調べます。2 回目の侵入では、3 時間で範囲を確定しました。
ほ GuardDuty は脅威の検出、Security Hub は優先順位の決定、Detective は検出の後の調査に使います。
試 「IAM ロールが侵害されたかを、自動で分析する」→ Detective の調査（Investigations）です。侵害の兆候を一覧にします。''',
 fig=dict(title='侵入の|経路と範囲|を特定してから、一度に排除する', g='''
 . | g=guardduty:Amazon GuardDuty／重大の検出結果 | . | e=ec2:Amazon EC2／侵入された 1 台 | .
 u=users:セキュリティ担当 | d=detective:Amazon Detective／関係と動作 | . | r=role:IAM ロール／会員の API 用 | k=iam:AWS IAM／追加されたキー
 . | a=athena:Amazon Athena／時系列の表 | x=sfn:AWS Step Functions／一度に排除 | . | l=lambda:AWS Lambda／追加された関数
 [cloud] g d a x e k r l [acct 監査アカウント] g d a x [acct 本番アカウント] e k r l
 u>d; g>d 1; d>r 2; e>r 3 bad; r>k bad; r>l bad; u>a 4; x>l 5''', steps=['GuardDuty の検出結果を Detective で開き、関係する EC2・ロール・IP アドレスを表示します。', 'ロールの過去の動作から侵入の時刻を、Inspector の検出結果から悪用された脆弱性を特定します。', '攻撃者は、EC2 から盗んだロールの一時認証情報で、アクセスキーと Lambda 関数を追加していました。', 'Athena で組織の証跡を検索し、全アカウントの操作を時系列の表にまとめます。', 'Step Functions が、ロールのセッションを取り消し、追加されたキーと関数を一度に削除します。'], d='''し ロールのセッションを取り消すと、`AWSRevokeOlderSessions` のポリシーが付きます。取り消しより前に発行された一時認証情報だけを拒否します。
し 会員の API の正規の EC2 は、新しい一時認証情報を取得すると、処理を再開できます。
ほ Athena の検索には、SQL と調べる条件が必要です。Detective は、検出結果を選ぶと、関係するリソースを表示します。
試 「侵入された EC2 を、証拠として残す」→ Auto Scaling グループから切り離し、隔離用の SG に変更して、スナップショットを作成します。
注 脆弱性を修正しないと、同じ経路で再び侵入されます。同じ脆弱性のある EC2 も、Inspector で調べて修正します。'''),
 code=dict(title='盗まれたロールの操作を、|時系列|で検索する', sec='SQL ・ Amazon Athena', cap='盗まれた一時認証情報による操作と、その後に追加されたリソースを検索するクエリ', lang='sql', src='''-- 1. 盗まれた一時認証情報による操作を、時刻の順に表示する
SELECT eventtime, recipientaccountid, eventname,
       sourceipaddress, errorcode
FROM   security.cloudtrail_org
WHERE  day BETWEEN '2026/12/13' AND '2026/12/22'
  AND  useridentity.sessioncontext.sessionissuer.arn
       = 'arn:aws:iam::111122223333:role/member-api'
  AND  sourceipaddress NOT LIKE '10.%'
ORDER  BY eventtime;

-- 2. 同じ IP アドレスから追加・変更されたリソースを検索する
SELECT eventtime, recipientaccountid, eventname,
       useridentity.arn AS who, requestparameters
FROM   security.cloudtrail_org
WHERE  day BETWEEN '2026/12/13' AND '2026/12/22'
  AND  errorcode IS NULL
  AND  sourceipaddress IN ('198.51.100.7', '203.0.113.24')
  AND  regexp_like(eventname, '^(Create|Put|Attach|Update|Add)')
ORDER  BY eventtime;''', marks=[(5, 'day', 'パーティションの列です。指定しないと、保存したログをすべて読み取ります。'), (6, 'sessionissuer', 'セッション名は毎回変わるので、元の IAM ロールの ARN で検索します。'), (17, 'sourceip', '1 で見つけた IP アドレスを指定し、別の認証情報による操作も調べます。')], d='''し 1 つ目のクエリは、VPC エンドポイント経由の正規の呼び出しを除くために、社内の IP アドレスを対象から外します。
し 新しい IP アドレスが見つかったら、2 つ目の条件に追加し、見つからなくなるまで繰り返します。
ほ 直近の操作なら、CloudWatch Logs Insights でも検索できます。対象は、ロググループの保持期間の中のログです。
試 「AssumeRole で移動した先の操作を追跡する」→ AssumeRole の応答にあるアクセスキー ID で、次の操作を検索します。
注 S3 の `GetObject` は、データイベントを記録している場合だけ検索できます。読み取られたファイルの特定に必要です。'''),
 table=dict(title='侵入への対応を、|検出から復旧まで|の段階で整理する', cols=['段階', '作業', '使うサービス'], rows=[('検出', '攻撃シーケンスを受信', 'GuardDuty・EventBridge'), ('封じ込め', 'EC2 とセッションの隔離', 'IAM・セキュリティグループ'), ('調査', '経路と範囲の特定', 'Detective・Athena'), ('排除', '追加されたキーと関数の削除', 'IAM・Lambda・Inspector'), ('復旧', '修正済みの AMI で入れ替え', 'EC2 Auto Scaling')], hi=2, d='''し 封じ込めは、調査が終わる前に行います。証拠を残すため、EC2 は終了せずに隔離します。
し 排除は、範囲を確定してから一度に行います。一部だけを削除すると、残った認証情報で再び侵入されます。
ほ AWS Security Incident Response は、検出結果のトリアージと、AWS の専門チームの支援を提供するサービスです。
試 「SG を変更しても、攻撃者の接続が切れない」→ 追跡中の既存の接続は残ります。ネットワーク ACL でも通信を拒否します。
注 復旧の後も、追加されたキーと同じ名前や IP アドレスによる操作を、一定の期間は監視します。'''),
 quiz=[('GuardDuty の検出結果ごとに、関係する IAM ロール・IP アドレス・EC2 の過去の動作を、グラフで調査できるようにしたい。ログの収集や結合の処理は作りたくない。どうするか。', [('Amazon Detective を組織で有効にし、検出結果に関係するリソースの動作を表示する', 'ログと検出結果を自動で関連付け、最長 1 年分の動作を表示します。'), ('CloudTrail のログを OpenSearch Service に送り、ダッシュボードを作成する', 'ログの収集と結合の処理を、自社で作成する必要があります。'), ('AWS Config の高度なクエリで、リソースの関係を検索する', '設定の情報だけです。API の操作と通信の履歴は含みません。'), ('Security Hub CSPM のインサイトで、検出結果をリソースごとに集計する', '検出結果の件数の集計です。検出の前後の動作は分かりません。')], '検出結果の原因と範囲の調査には、Amazon Detective を使います。'), ('侵入された EC2 を作り直し、EC2 のロールのアクティブなセッションも取り消した。9 日後、同じ攻撃者の IP アドレスから、IAM ユーザーによる API の呼び出しが見つかった。原因はどれか。', [('攻撃者が侵入中に作成した、IAM ユーザーのアクセスキーが残っている', '長期の認証情報は、ロールのセッションを取り消しても無効になりません。'), ('取り消しの前に発行された、ロールの一時認証情報が使われている', '取り消しで付いたポリシーが拒否します。IAM ユーザーの操作にもなりません。'), ('作り直した EC2 で、IMDSv1 を許可している', '取得されるのは、ロールの一時認証情報です。IAM ユーザーの認証情報ではありません。'), ('GuardDuty の以前の検出結果を、アーカイブしていない', '検出結果の表示の状態です。認証情報の有効と無効には影響しません。')], '侵入の対応では、攻撃者が追加した長期の認証情報も調べて削除します。')])]
SERVICES = [('cloudtrail', 'AWS CloudTrail', '全アカウントの API の操作を記録する'),
 ('config', 'AWS Config', '設定が基準に準拠しているかを評価する'),
 ('securityhub', 'AWS Security Hub CSPM', '標準で設定をチェックし、検出結果を集約する'),
 ('securityhub', 'AWS Security Hub', '検出結果を関連付けて、優先順位を示す'),
 ('inspector', 'Amazon Inspector', 'ソフトウェアの脆弱性を検出する'),
 ('guardduty', 'Amazon GuardDuty', '脅威と一連の攻撃を検出する'),
 ('detective', 'Amazon Detective', '侵入の経路と影響の範囲を調査する'),
 ('athena', 'Amazon Athena', 'S3 に保存したログを SQL で検索する')]
SOURCES = ['https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html|CloudTrail：組織の証跡',
 'https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html|CloudTrail Lake：提供の変更',
 'https://docs.aws.amazon.com/securityhub/latest/userguide/controls-findings-create-update.html|Security Hub CSPM：コントロールの検出結果',
 'https://aws.amazon.com/blogs/security/how-to-prioritize-security-risks-using-aws-security-hub-exposure-findings/|Security Hub：露出の検出結果による優先順位',
 'https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html|GuardDuty：拡張脅威検出',
 'https://aws.amazon.com/blogs/security/streamline-security-response-at-scale-with-aws-security-hub-automation/|Security Hub：自動化ルールと EventBridge',
 'https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html|Security Lake：AWS のサービスからの収集',
 'https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-query-logs.html|Route 53 VPC Resolver：クエリログ',
 'https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html|Amazon Detective：概要']
