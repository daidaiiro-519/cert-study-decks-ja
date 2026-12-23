# -*- coding: utf-8 -*-
"""SAP-C03 分野2 その4（タスク 2.4：コンプライアンスとデータ保護）の原稿。"""
META = dict(id='sap-2d',
 task='2.4',
 title='規制とデータの保護',
 part_title='分野2 その4',
 task_ja='コンプライアンスとデータ保護のソリューションを設計する',
 hero=('規制の言葉を、', 'AWS の設定に変える'),
 hero_sub='Amazon Macie・S3 Object Lock・KMS の外部キーストア・Amazon Bedrock・AWS CloudTrail・AWS Artifact・AWS Config・脅威モデリング',
 intro='40 アカウントのコントロールがそろい、健康相談とカード決済を始めます。データの分類・保持・データレジデンシー・証拠の収集を、7 つのケースで学びます。',
 how_title='コンプライアンスは、|分類 → 制限 → 証明|の順に設計する',
 how=[('1. データの分類', 'blue', 'macie:Amazon Macie|個人情報を検出 -> s3:S3 Object Lock|取引を 7 年間保持', ['個人情報の保存場所を、Macie で調べます。', '分類のタグで、読み取りを制限します。', '保持するデータと消去するデータを分けます。']), ('2. 場所とキーの制限', 'purple', 'kms:外部キーストア|キーを AWS の外で保管 -> bedrock:推論プロファイル|jp. で国内に限定', ['復号のキーを、自社の HSM で保管します。', '保存・複製・推論を、東京と大阪に限ります。', '制限は、SCP でアカウント全体に適用します。']), ('3. 証跡と証拠', 'green', 'cloudtrail:データイベント|閲覧の記録 -> artifact:AWS Artifact|AWS の報告書', ['規制の対象のデータは、読み取りも記録します。', 'AWS の証拠と自社の証拠を、分けて集めます。', '残るリスクは、脅威モデリングで管理します。'])],
 goal='相談データを国内で処理し、監査の証拠を 3 日で集める構成',
 back='7 つの間違いを直した構成',
 closing=('規制の条件を設定にして、', '証拠を継続して集める'),
 rules=[('最初に、データを分類する', '保持・消去・閲覧の制限は、データの種類ごとに決める'), ('処理の場所も、国内に限定する', '保存だけでなく、複製と AI の推論も SCP で制限する'), ('AWS と自社の証拠を分ける', 'AWS は Artifact、自社は Config と CloudTrail')],
 next='次は「分野2 その5・生成 AI のガバナンス」（タスク 2.5）',
 terms={'外部キーストア': 'AWS の外のキー管理システムにあるキーを、AWS KMS のキーとして使うカスタムキーストア（XKS）', 'XKS': 'External Key Store。AWS の外で保管するキーを、AWS KMS から使うための外部キーストア', 'XKS プロキシ': 'AWS KMS のリクエストを受け取り、自社の HSM が使える形式に変換して中継するソフトウェア', 'キーマテリアル': '暗号化と復号の計算に使う、キーの実際の値', '二重暗号化': 'データを KMS のキーで暗号化し、その結果を外部のキーでもう一度暗号化する、外部キーストアの方式', 'コンフォーマンスパック': 'AWS Config ルールと修復アクションを 1 つのテンプレートにまとめ、アカウントや組織に配布する単位', 'データフロー図': 'システムの中で、データがどこから来て、どこで処理・保存されるかを表す図', '信頼境界': 'インターネットと API の間など、信頼できる度合いが変わる境目。通信の検証が必要になる', '責任共有モデル': 'クラウドの設備は AWS、クラウドの中の設定とデータは利用者が責任を持つ、という分担の考え方', 'SOC 2': 'セキュリティや可用性などの管理を、第三者が評価した監査報告書。AWS の分は AWS Artifact で入手できる', 'BAA': 'Business Associate Addendum。米国の医療情報の規則（HIPAA）に対応する、AWS との契約', 'マネージドデータ識別子': 'カード番号や認証情報などを検出するために、Amazon Macie が用意した条件', '機密データの自動検出': 'Macie が、各バケットから代表的なオブジェクトを選び、継続して分析する機能', '検出ジョブ': 'Macie で、選んだバケットのオブジェクトを、1 回だけか定期的に分析する処理', 'ダイジェストファイル': 'CloudTrail が毎時作る、署名付きのファイル。ログのハッシュ値を含み、変更や削除の検出に使う', 'AWS Nitro System': 'EC2 の基盤。AWS の担当者も、インスタンスの中のデータにアクセスできない設計になっている', 'Dedicated Local Zones': '特定の組織だけのために、指定された場所に AWS が構築して管理するインフラ', 'AWS European Sovereign Cloud': 'EU の中に設置され、ほかのリージョンから独立して運用される AWS のクラウド', 'リスクの受容': '対策をせずにリスクを残すと決め、責任者が承認して記録すること', '削除マーカー': 'バージョニングが有効な S3 で、バージョンを指定せずに削除したときに付く目印。元のバージョンは残る', 'NoncurrentVersionExpiration': 'S3 ライフサイクルで、最新ではなくなったバージョンを、指定した日数の後に削除する設定', 'レプリカ': 'KMS のマルチリージョンキーを複製して作る、別のリージョンのキー。同じキーマテリアルを持つ', 'サンプリング': 'Macie の検出ジョブで、対象のオブジェクトの一部だけを、指定した割合で選んで分析すること', 'アクセスコントロール': 'だれが、どのリソースに、どの操作をできるかを、ポリシーなどで制御すること', 'WORM': 'Write Once Read Many。1 回書き込んだデータを、期間が終わるまで変更も削除もできない保存の方式'},
 d_how='''章 タスク 2.4 で問われるのは、データの保護、データ主権、監査証跡、データレジデンシー、証拠の収集、リスク評価の 6 つです。
章 共通する考え方は、規制の文を 1 つずつ、AWS の設定と証拠に対応させることです。契約書の記載だけでは、設定の誤りを防げません。
読 左の列はデータごとに決めること、中央の列は場所とキーの条件、右の列は監査に提出する記録と証拠です。''',
 d_task='''章 Amazon Macie・S3 Object Lock・AWS KMS で、データの分類・保持・消去を設計します。
章 外部キーストアと推論プロファイルで、データ主権とデータレジデンシーの条件を満たします。
章 CloudTrail・AWS Artifact・AWS Config で、監査証跡と証拠を集めます。
読 ケース 1・2 がデータの保護、ケース 3・4 が場所とキーの制限、ケース 5・6 が証跡と証拠、ケース 7 がリスク評価です。''',
 goal_g='''
 u=users:お客様と相談員 | a=ecs:Amazon ECS／相談アプリ#7 | p=bedrock:推論プロファイル／jp. で要約#4 | . | o=orgs:SCP／東京と大阪だけ#4
 h=server:自社の HSM／復号のキー#3 | k=kms:AWS KMS／外部キーストア#3 | s=s3:Amazon S3／相談のファイル#4 | t=cloudtrail:CloudTrail 組織の証跡／データイベント#5 | n=s3:Amazon S3／会員の情報#2
 x=users:監査会社 | q=quick:AWS Quick Sight／準拠の一覧#6 | l=s3:S3 Object Lock／ログ・取引・証拠#2,5,6 | . | .
 . | . | f=artifact:AWS Artifact／AWS の報告書#6 | c=config:Config コンフォーマンスパック／規則ごとの評価#6 | m=macie:Amazon Macie／個人情報を検出#1
 [cloud] a p o k s t n q l c m f [acct 健康相談アカウント] a p k s t [acct 会員アカウント] n [acct 監査アカウント] f c m [dc 国内のデータセンター] h
 u>a; a>p; o>p dash; a>s; s>k; k>h; s>t; t>l; n>m; c>l; f>l; l>q; q>x''',
 d_goal='''章 上の 2 段は、健康相談アカウントです。相談アプリは、jp. の推論プロファイルで要約し、相談のファイルを国内の S3 に保存します。
章 復号のキーは、左の国内のデータセンターの HSM にあります。S3 のファイルを読むたびに、KMS が HSM に復号を依頼します。
章 会員の情報は、会員ごとのデータキーで暗号化します。退会のときは、そのキーを削除して読めなくします。
読 上の 2 段が「データの処理」、下の 2 段が「記録と証拠」です。閲覧の記録は、CloudTrail からログアーカイブアカウントの S3 Object Lock のバケットに送ります。
読 Config と AWS Artifact の証拠は、監査アカウントのバケットに集めます（図では、ログのバケットと 1 つにまとめています）。監査会社は、Quick Sight で確認します。''',
 gl_per=10,
 no=('クラスター', '環境', '分類', '準拠', '証明書', 'コンプライアンス', 'ガバナンス', 'アーキテクチャ', 'ISO', 'バケット', 'リクエスト', 'リソース'),
 names={'AWS Quick Sight': ('データをダッシュボードやグラフで可視化する、AWS Quick の BI 機能（旧 Amazon QuickSight）', 'https://aws.amazon.com/jp/quick/')})
CASES = [
dict(skill='2.4.1',
 t='|Amazon Macie|で、S3 の個人情報を検出して分類する',
 wrong='各部門の自己申告の台帳で管理する',
 right='Macie で検出し、タグで分類する',
 need='2,000 の S3 バケットから個人情報を検出し、分類に応じて閲覧を制限したい',
 cmp='''
 x-=ci-doc:2 年前の台帳 | s=s3:Amazon S3／会員のバケット | m+=macie:Amazon Macie／個人情報を検出
 a=users:分析の担当者 | d=s3:Amazon S3／開発用のバケット | f+=lambda:AWS Lambda／分類のタグ
 [cloud] s d m f
 - s>x 自己申告; a>d bad 名簿を閲覧
 + s>m; d>m; m>f EventBridge; f>d; a>d x 拒否''',
 prob='2 年前の台帳に記載のない開発用のバケットに、会員 4 万人の名簿のコピーがあり、分析の担当者の全員が閲覧できた',
 key='「S3 の機密データを自動で検出する」→ Amazon Macie。「分類に応じて制限する」→ オブジェクトのタグを使う条件',
 kw=('ログに出力された個人情報を、表示のときに隠したい', 'CloudWatch Logs のデータ保護ポリシー', 'Macie の対象は、S3 のオブジェクト'),
 d='''場 40 アカウントに、同じコントロールを適用しました。次は、健康相談とカード決済の事業を始めるための、規制への対応です。
場 最初の課題は、個人情報の保存場所です。台帳は各部門の自己申告で作られ、2,000 のバケットの中身と合っていませんでした。
し Macie の機密データの自動検出は、各バケットから代表的なオブジェクトを選び、継続して分析します。
し 会員番号や日本の電話番号は、マネージドデータ識別子にありません。正規表現で、カスタムデータ識別子を作ります。
ほ AWS Config は、暗号化や公開の設定を評価するサービスです。オブジェクトの中身は調べません。
試 「ETL の途中で、個人情報の列を検出して置き換える」→ AWS Glue の機密データの検出です。
注 カスタマーマネージドキーで暗号化したオブジェクトは、キーポリシーで Macie のロールに復号を許可しないと、分析できません。''',
 fig=dict(title='Macie の検出結果で|分類のタグ|を付け、RCP で閲覧を制限する', g='''
 r=orgs:RCP／pii のタグを制限 | s=s3:Amazon S3／会員のバケット | m=macie:Amazon Macie／機密データを検出 | . | .
 a=role:IAM ロール／分析の担当者 | d=s3:Amazon S3／開発用のバケット | f=lambda:AWS Lambda／分類のタグを付ける | e=eventbridge:EventBridge ルール／検出結果 | n=sns:Amazon SNS／通知
 . | . | . | . | o=users:バケットの所有者
 [cloud] r s m a d f e n [acct 会員アカウント] s [acct 開発アカウント] d [acct 監査アカウント] m f e n [acct データアカウント] a
 r>s dash; s>m 1; d>m; m>e 2; e>f 3; f>d; e>n 4; n>o; a>d 5 x''', steps=['Macie が、全アカウントのバケットから、会員番号や電話番号などの個人情報を検出します。', 'Macie の検出結果が、監査アカウントの EventBridge に届きます。', 'EventBridge ルールが Lambda 関数を実行し、対象のオブジェクトに class=pii のタグを付けます。', '同じ検出結果を、SNS でバケットの所有者に通知します。', '分析の担当者のロールに clearance=pii のタグがないと、RCP が読み取りを拒否します。'], d='''し 自動検出は、一部のオブジェクトだけを分析します。個人情報が見つかったバケットでは検出ジョブを実行し、すべてのオブジェクトを調べます。
し Lambda 関数は、バケットがあるアカウントの IAM ロールを引き受けて、`PutObjectTagging` を実行します。
ほ Macie の検出結果は 2 種類です。バケットの公開や暗号化の問題はポリシーの検出結果、中身の個人情報は機密データの検出結果に出ます。
試 「Macie・GuardDuty・Inspector の検出結果を関連付けて、優先順位を決める」→ AWS Security Hub です。
注 検出結果には、個人情報の値は含まれません。値のサンプルを表示するには、別の設定と権限が必要です。'''),
 code=dict(title='RCP で、|個人情報のタグ|が付いたオブジェクトの読み取りを制限する', sec='RCP ・ Amazon S3', cap='個人情報のタグが付いたオブジェクトを、許可したロールだけに読み取らせる RCP', lang='json', src='''{ "Version": "2012-10-17", "Statement": [ {
  "Sid": "PiiOnlyForApproved",
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::minato-*/*",
  "Condition": {
    "StringEquals": {
      "s3:ExistingObjectTag/class": "pii" },
    "StringNotEquals": {
      "aws:PrincipalTag/clearance": "pii" }
  }
} ] }''', marks=[(9, 'class', 'Lambda 関数が付けたタグです。pii のオブジェクトだけを制限します。'), (11, 'clearance', 'IAM ロールのタグです。値が pii ではないロールと、タグのないロールを拒否します。')], d='''し RCP は、許可を与えません。clearance のタグを付けたロールにも、IAM ポリシーで `s3:GetObject` を許可します。
し `StringNotEquals` は、タグのないロールにも一致します。タグを付け忘れたロールの読み取りは、拒否されます。
ほ 同じ文をバケットポリシーに書くと、Macie のサービスにリンクされたロールも拒否します。RCP は、このロールに影響しません。
試 「利用者がタグを変更して、制限を回避する」→ オブジェクトとロールのタグの変更を、SCP で管理者だけに限ります。'''),
 table=dict(title='個人情報を保護する機能を、|データの場所|で選ぶ', cols=['データの場所', '使う機能', '保護の方法'], rows=[('S3 のオブジェクト', 'Amazon Macie', '個人情報を検出する'), ('アプリのログ', 'CloudWatch Logs のデータ保護ポリシー', '表示のときにマスクする'), ('データレイクの表', 'AWS Lake Formation', '列と行の単位で許可する'), ('Amazon Redshift の表', '動的データマスキング', 'ロールごとに値を隠す'), ('生成 AI の入力と応答', 'Amazon Bedrock ガードレール', 'ブロックかマスクをする')], hi=0, d='''し CloudWatch Logs でマスクした値は、`logs:Unmask` を許可した IAM ロールだけが、元の値を表示できます。
し Lake Formation のデータフィルターは、行の条件と列の一覧を組み合わせて、Athena などのクエリに適用します。
ほ Amazon Comprehend は、文章の中の個人情報を検出する API です。S3 全体の継続した検査には、Macie が向きます。
注 SNS のメッセージデータ保護は、新規の受付が終了しています。SNS に送る前に、Lambda 関数でマスクします。'''),
 quiz=[('300 アカウントの S3 バケットに、クレジットカード番号と自社の会員番号が含まれるかを継続して調べ、結果を 1 つのアカウントで確認したい。運用の負担が最も少ない方法はどれか。', [('委任管理者から Macie を全アカウントで有効にし、会員番号のカスタムデータ識別子を登録する', 'カード番号はマネージドデータ識別子、会員番号はカスタムデータ識別子で検出し、結果を集約できます。'), ('Security Hub CSPM の S3 のコントロールを、全アカウントで有効にする', '公開や暗号化などの設定をチェックします。オブジェクトの中身は調べません。'), ('各アカウントで、機密データの検出を行う AWS Glue ジョブを作り、毎日実行する', '検出はできますが、300 アカウントのジョブの作成と運用が必要です。'), ('GuardDuty の S3 Protection を、組織の全アカウントで有効にする', '不審なアクセスを検出する機能です。保存されたカード番号は検出しません。')], 'S3 の機密データは Macie で検出し、独自の形式はカスタムデータ識別子で登録します。'), ('Macie の検出ジョブで、社内の 16 桁の伝票番号が、クレジットカード番号として大量に検出された。本物のカード番号の検出は続けたい。どうするか。', [('伝票番号の形式の正規表現を許可リストに登録し、検出ジョブに指定する', '許可リストに一致する文字列だけを、検出の対象から除外します。'), ('マネージドデータ識別子から、クレジットカード番号を除外する', '誤検出は減りますが、本物のカード番号も検出できなくなります。'), ('検出ジョブのサンプリングの割合を、100% から 10% に下げる', '分析するオブジェクトが減るだけです。伝票番号の誤検出は残ります。'), ('伝票番号を含むバケットを、検出ジョブの対象から除外する', 'そのバケットに本物のカード番号があっても、検出できません。')], '誤検出する文字列は、Macie の許可リストで除外します。')]),

dict(skill='2.4.1',
 t='|Object Lock とキーの削除|で、保持と消去を両立する',
 wrong='両方のデータに 7 年の保持を設定する',
 right='取引は保持し、会員は消去する',
 need='取引の記録は 7 年間変更させず、退会した会員の情報は 30 日以内に消去したい',
 cmp='''
 u=users:退会した会員 | a=ecs:Amazon ECS／会員アプリ | . | m-=s3:Amazon S3／会員の情報（7 年保持） & n+=s3:Amazon S3／会員の情報（暗号文）
 . | k+=dynamodb:Amazon DynamoDB／データキーを削除 | p=ecs:Amazon ECS／決済アプリ | r=s3:Amazon S3／取引の記録（7 年保持）
 [cloud] a k m n p r
 - u>a; a>m x 削除できない; p>r
 + u>a; a>k; a>n x 復号できない; p>r''',
 prob='取引と会員の両方のバケットに、コンプライアンスモードで 7 年の保持を設定したため、退会した会員の情報を削除できなかった',
 key='「ルートユーザーにも削除させない」→ コンプライアンスモード。「バックアップの中も消去する」→ 会員ごとのキーの削除',
 kw=('裁判の調査中で、いつまで保存するかが決まっていない', 'S3 Object Lock のリーガルホールド', '解除するまで削除できない。期間は不要'),
 d='''場 個人情報の保存場所が分かりました。会計の規則では取引の記録を 7 年間保持し、自社の規約では退会した会員の情報を 30 日以内に消去します。
場 担当者は、両方のバケットに同じ Object Lock を設定していました。会員から消去の依頼が届いても、管理者も削除できません。
し Object Lock の保持は、オブジェクトのバージョンごとに付きます。保持期間中は、バージョンを指定した削除が拒否されます。
し 会員の情報は、会員ごとのデータキーで暗号化します。退会のときにそのキーを削除すると、残ったコピーも復号できません。
試 「保持期間中のオブジェクトを削除したら、成功した」→ 削除マーカーが付いただけです。元のバージョンは残っています。
注 コンプライアンスモードの保持期間は、後から短縮できません。本番の前に、1 日の保持期間で試します。''',
 fig=dict(title='会員は|データキーの削除|で消去、取引は|Object Lock| で保持する', g='''
 u=users:会員／退会の申し込み | m=ecs:Amazon ECS／会員アプリ | w=sfn:AWS Step Functions／退会の処理 | t=dynamodb:Amazon DynamoDB／会員ごとのデータキー
 . | k=kms:AWS KMS／データキーを作成 | s=s3:Amazon S3／会員の情報 | b=backup:AWS Backup／会員の情報のコピー
 . | p=ecs:Amazon ECS／決済アプリ | r=s3:S3 Object Lock／取引の記録を保持 | g=s3gda:S3 Glacier Deep Archive／1 年後に移行
 [acct 会員アカウント] m w t k s b [acct 決済アカウント] p [acct ログアーカイブアカウント] r g
 u>m 1; m>w; w>t 2; m>k dash; w>s 3; s>b 4; p>r 5; r>g 6''', steps=['会員アプリが退会の申し込みを受け付け、Step Functions の処理を開始します。', 'Step Functions が、その会員のデータキーを DynamoDB の表から削除します。', '続けて、S3 にある会員の情報を、すべてのバージョンを含めて削除します。', 'AWS Backup に残ったコピーは、データキーがないので復号できません。', '決済アプリが、取引の記録に会員番号だけを付け、別のアカウントの S3 に保存します。', 'S3 ライフサイクルが、1 年後に低コストのストレージクラスへ移行します。保持は続きます。'], d='''し 会員アプリは、KMS の `GenerateDataKey` で会員ごとのデータキーを作り、暗号化したデータキーだけを DynamoDB に保存します。
し KMS キーは、全会員で 1 つです。会員ごとに KMS キーを作ると、キーの数だけ月額がかかり、削除に 7〜30 日の待機も必要です。
ほ DynamoDB の TTL は、期限の後の数日以内に削除する機能です。退会の処理では、`DeleteItem` ですぐに削除します。
試 「1 つの KMS キーで暗号化した全データを、すぐに使えなくする」→ `ScheduleKeyDeletion` ではなく、`DisableKey` を使います。
注 DynamoDB の表のバックアップにも、削除したデータキーが残ります。ポイントインタイムリカバリの期間を、30 日より短くします。'''),
 code=dict(title='|Object Lock| で、取引の記録に 7 年間の保持を設定する', sec='CloudFormation ・ Amazon S3', cap='7 年間の保持と、1 年後のストレージクラスの移行を設定する CloudFormation テンプレート', lang='yaml', src='''TaxRecords:
  Type: AWS::S3::Bucket
  Properties:
    BucketName: minato-tax-records
    ObjectLockEnabled: true
    VersioningConfiguration: { Status: Enabled }
    ObjectLockConfiguration:
      ObjectLockEnabled: Enabled
      Rule:
        DefaultRetention: { Mode: COMPLIANCE, Years: 7 }
    LifecycleConfiguration:
      Rules:
        - Id: archive-then-expire
          Status: Enabled
          Transitions:
            - { StorageClass: DEEP_ARCHIVE, TransitionInDays: 365 }
          ExpirationInDays: 2560
          NoncurrentVersionExpiration: { NoncurrentDays: 1 }''', marks=[(10, 'COMPLIANCE', '保持期間が終わるまで、ルートユーザーも削除と期間の短縮ができません。'), (16, 'DEEP_ARCHIVE', 'ストレージクラスを移行しても、Object Lock の保持は続きます。'), (18, 'NoncurrentVersionExpiration', '7 年後に削除マーカーが付き、最新でなくなった元のバージョンも削除します。')], d='''し `DefaultRetention` は、設定の後に保存したオブジェクトに付きます。保存済みのオブジェクトには、S3 バッチオペレーションで保持を設定します。
し S3 Glacier Deep Archive の最小の保存期間は 180 日で、標準の取り出しは 12 時間以内です。
ほ S3 バージョニングだけでは、権限のある利用者がバージョンを削除できます。Object Lock には、バージョニングが必須です。
注 保持期間中のオブジェクトがあるバケットは、削除できません。CloudFormation のスタックを削除しても、バケットは残ります。'''),
 table=dict(title='Object Lock とボールトロックを、|削除できない人|で選ぶ', cols=['機能', '削除できない人', '使う場面'], rows=[('Object Lock のコンプライアンスモード', 'ルートユーザーを含む全員', '規制で期間が決まった記録'), ('Object Lock のガバナンスモード', '特別な権限のない全員', '誤操作の防止、本番の前の試験'), ('Object Lock のリーガルホールド', '解除の権限のない全員', '裁判や調査で、期間が未定'), ('AWS Backup のボールトロック', '管理者を含む全員', '複数のサービスのバックアップ')], hi=0, d='''し ガバナンスモードは、`s3:BypassGovernanceRetention` の権限があれば解除できます。
し AWS Backup のボールトロックのコンプライアンスモードは、猶予期間（3 日以上）が終わると、だれも設定を変更できません。
ほ バケットポリシーで削除を拒否する方法は、ポリシーを変更できる管理者が解除できます。WORM の要件を満たしません。
試 「バックアップを、侵害されたアカウントから分離して保管する」→ AWS Backup の論理エアギャップボールトです。'''),
 quiz=[('金融機関が、取引の記録を S3 に 5 年間保存する。規制により、期間中は、管理者とルートユーザーも記録を変更・削除できないことが必要である。どうするか。', [('S3 Object Lock を有効にし、コンプライアンスモードで 5 年の保持を設定する', 'ルートユーザーも、保持期間中は削除と期間の短縮ができません。'), ('S3 Object Lock を有効にし、ガバナンスモードで 5 年の保持を設定する', 's3:BypassGovernanceRetention の権限を持つ管理者は、保持を解除できます。'), ('バケットポリシーで、全員の s3:DeleteObject を拒否する', '管理者がバケットポリシーを変更すると、削除できます。'), ('S3 バージョニングと MFA Delete を有効にする', 'ルートユーザーが MFA を使うと、バージョンを削除できます。')], '管理者にも削除させない要件では、コンプライアンスモードを選びます。'), ('会員の情報のコピーが、7 年分のバックアップに残っている。退会した会員の情報だけを、30 日以内に、すべてのコピーで読めなくしたい。バックアップの中身は書き換えられない。どうするか。', [('会員ごとのデータキーで暗号化して保存し、退会のときにその会員のデータキーを削除する', 'データキーがなければ、バックアップに残った暗号文も復号できません。'), ('全会員の情報を 1 つの KMS キーで暗号化し、退会のときにそのキーを削除する', '退会していない会員の情報も、すべて復号できなくなります。'), ('S3 ライフサイクルで、退会した会員のオブジェクトを 30 日後に削除する', 'S3 のオブジェクトは削除できますが、バックアップのコピーは読めるままです。'), ('AWS Backup の保持期間を、7 年から 30 日に変更する', '退会していない会員の、7 年分のバックアップも失います。')], '特定の利用者のデータだけを消去するには、キーを利用者ごとに分けます。')]),

dict(skill='2.4.2',
 t='|KMS の外部キーストア|で、復号のキーを AWS の外に置く',
 wrong='AWS KMS の標準のキーで暗号化する',
 right='自社の HSM のキーで暗号化する',
 need='「復号のキーを AWS の外に置き、自社で停止できる」という自治体の条件を満たしたい',
 cmp='''
 a=ecs:相談アプリ | s=s3:相談の記録 | k=kms:AWS KMS
 . | o+=users:停止の担当者 | x+=server:自社の HSM
 [cloud] a s k [dc 国内のデータセンター] o x
 - a>s; s>k bad キーは AWS の中
 + a>s; s>k 復号; k>x XKS プロキシ経由; o>x 停止''',
 prob='自治体の仕様書に「復号のキーは、クラウド事業者の外で保管する」とあり、AWS KMS の標準のキーでは入札の条件を満たせなかった',
 key='「キーを AWS の外で保管する」→ AWS KMS の外部キーストア（XKS）。可用性とレイテンシーは、自社の責任になる',
 kw=('専用の HSM が必要だが、AWS のデータセンターにあってもよい', 'AWS CloudHSM キーストア', '外部キーストアより、運用の負担が小さい'),
 d='''場 データごとの保持と消去が決まりました。次は、自治体から受託する健康相談の準備です。
場 仕様書には、データを国内に保存することと、復号のキーを AWS の外に置いて自社で停止できることが書かれていました。
し 外部キーストアの KMS キーを使うと、AWS KMS は、暗号化と復号のたびに AWS の外の XKS プロキシを呼び出します。
し S3 や EBS からは、標準の KMS キーと同じように使えます。相談アプリのコードは変わりません。
ほ キーマテリアルのインポートでは、自社で作ったキーが AWS KMS の中にも保存されます。「AWS の外で保管」を満たしません。
試 「外部キーストアのキーを、毎年自動で更新する」→ 自動キーローテーションは使えません。新しい KMS キーを作り、エイリアスを切り替えます。
注 自社の HSM か XKS プロキシが停止すると、相談の記録を復号できません。規制の条件があるデータだけに使います。''',
 fig=dict(title='KMS が復号のたびに、|データセンターの HSM| を呼び出す', g='''
 a=ecs:Amazon ECS／相談アプリ | s=s3:Amazon S3／相談の記録 | k=kms:AWS KMS／外部キーストア | e=privatelink:エンドポイントサービス／NLB に転送 | .
 . | . | l=cloudtrail:AWS CloudTrail／キーの使用の記録 | d=dx:AWS Direct Connect／専用線 | .
 . | . | o=users:停止の担当者 | x=server:XKS プロキシ／2 か所 | h=server:自社の HSM／2 か所
 [cloud] a s k e l d [acct 健康相談アカウント] a s k e l d [dc 国内のデータセンター] o x h
 a>s 1; s>k; k>e 2; e>d; d>x; x>h 3; k>l 4; o>x 5''', steps=['相談アプリが記録を読むと、S3 がデータキーの復号を AWS KMS に依頼します。', 'KMS が、エンドポイントサービスと専用線を通して、データセンターの XKS プロキシを呼び出します。', 'XKS プロキシが、自社の HSM に復号を依頼します。KMS は、応答を 250 ミリ秒まで待ちます。', 'KMS キーの使用は、CloudTrail に残ります。XKS プロキシのログと照合できます。', '停止の担当者が XKS プロキシで AWS の利用を止めると、新しい復号ができなくなります。'], d='''し KMS が暗号化した後に、自社の HSM でもう一度暗号化します。この二重暗号化により、片方のキーだけでは復号できません。
し HSM と XKS プロキシは、データセンター事業者の 2 か所に置きます。リージョンとの往復の時間は、35 ミリ秒以内が推奨です。
ほ XKS プロキシをインターネットに公開して、KMS から接続する方式もあります。構成は簡単ですが、公開のエンドポイントが必要です。
試 「専用線の障害のとき、S3 の読み取りも失敗した」→ XKS の可用性は自社の責任です。専用線と XKS プロキシを冗長化します。
注 自社の HSM のキーを失うと、データを復号できません。キーのバックアップは、自社で行います。'''),
 code=dict(title='|外部キーストア|を作成し、自社の HSM のキーを登録する', sec='AWS CLI ・ AWS KMS', cap='自社の HSM のキーを、KMS キーとして使えるようにする AWS CLI のコマンド', lang='bash', src='''aws kms create-custom-key-store \\
  --custom-key-store-name minato-xks \\
  --custom-key-store-type EXTERNAL_KEY_STORE \\
  --xks-proxy-connectivity VPC_ENDPOINT_SERVICE \\
  --xks-proxy-uri-endpoint https://xks.minato.example \\
  --xks-proxy-uri-path /kms/xks/v1 \\
  --xks-proxy-vpc-endpoint-service-name "$SERVICE_NAME" \\
  --xks-proxy-authentication-credential file://cred.json

aws kms connect-custom-key-store \\
  --custom-key-store-id "$STORE_ID"

aws kms create-key --origin EXTERNAL_KEY_STORE \\
  --custom-key-store-id "$STORE_ID" --xks-key-id minato-01''', marks=[(4, 'VPC_ENDPOINT_SERVICE', 'KMS から XKS プロキシへ、インターネットを通さずに接続します。'), (13, 'EXTERNAL_KEY_STORE', 'キーマテリアルが AWS の外にある、KMS キーを作成します。'), (14, 'xks-key-id', '自社の HSM にあるキーの ID です。キーの値は、AWS に送りません。')], d='''し `connect-custom-key-store` は非同期です。`describe-custom-key-stores` で `CONNECTED` を確認してから、KMS キーを作ります。
し `cred.json` は、KMS がリクエストに署名するための認証情報です。XKS プロキシにも同じ値を設定します。
ほ CloudHSM キーストアを作る場合は、種類に `AWS_CLOUDHSM` を指定し、CloudHSM クラスターの ID を渡します。
注 作成できるのは、対称暗号化の KMS キーだけです。非対称キー・HMAC キー・マルチリージョンキーには対応していません。'''),
 table=dict(title='データ主権の|仕様書の条件|から、AWS の機能を選ぶ', cols=['仕様書の条件', '使う機能', 'キーやデータの場所'], rows=[('クラウド事業者の外でキーを保管', 'KMS の外部キーストア', '自社の HSM'), ('自社だけが使う HSM', 'AWS CloudHSM', 'AWS のデータセンター'), ('自社の建物の中にデータを保存', 'AWS Outposts', '自社の建物'), ('自社だけが使う AWS の設備', 'AWS Dedicated Local Zones', '指定した場所'), ('EU の中で独立した運用', 'AWS European Sovereign Cloud', 'EU')], hi=0, d='''し S3 on Outposts を使うと、オブジェクトも自社の建物の中に保存できます。Outposts は、親のリージョンとの接続が必要です。
ほ AWS AI Factories は、自社のデータセンターに AI 用の AWS のインフラを置くサービスです。
試 「AWS の担当者が、処理中のデータにアクセスできないことを説明する」→ AWS Nitro System の設計と、AWS Artifact の報告書です。
試 「自社で作ったキーを使い、AWS での有効期限も決めたい」→ キーマテリアルのインポートです。'''),
 quiz=[('官公庁が、S3 と EBS の保管時の暗号化に使うキーを、国内の自社の HSM だけで保管するよう求めている。アプリの変更は避けたい。どうするか。', [('KMS の外部キーストアを作り、自社の HSM のキーを使う KMS キーで暗号化する', 'キーは自社の HSM に残り、S3 と EBS からは KMS キーとして使えます。'), ('自社の HSM で作ったキーマテリアルを、AWS KMS にインポートする', 'キーマテリアルが AWS KMS の中にも保存されるので、条件に合いません。'), ('AWS CloudHSM のクラスターを東京に作り、CloudHSM キーストアを使う', 'HSM は AWS のデータセンターにあり、自社の HSM だけでの保管になりません。'), ('AWS Encryption SDK で、S3 に保存する前にアプリで暗号化する', 'アプリの変更が必要です。EBS ボリュームの暗号化にも使えません。')], 'キーを AWS の外だけで保管する条件では、KMS の外部キーストアを選びます。'), ('外部キーストアのキーで暗号化した S3 オブジェクトの読み取りが、時々失敗する。CloudWatch の XksProxyLatency は、250 ミリ秒に近い。暗号化の条件を変えずに、失敗を減らすにはどうするか。', [('XKS プロキシと HSM の処理能力を増やし、S3 バケットキーで KMS の呼び出しを減らす', '応答が速くなり、呼び出しの回数も減ります。XKS プロキシの性能は、自社の責任です。'), ('AWS KMS のリクエストのクォータの引き上げを申請する', 'クォータの超過は、スロットリングのエラーです。XKS プロキシの遅さは変わりません。'), ('KMS を呼び出す SDK のタイムアウトを、5 秒に延ばす', '250 ミリ秒は、KMS が XKS プロキシの応答を待つ時間です。SDK では変更できません。'), ('KMS キーを、大阪にもレプリカがあるマルチリージョンキーに変更する', '外部キーストアのキーは、マルチリージョンキーにできません。')], '外部キーストアのレイテンシーと可用性は、自社で改善します。')]),

dict(skill='2.4.4',
 t='|jp. の推論プロファイル|で、相談の要約を国内で処理する',
 wrong='データの保存先だけを国内にする',
 right='推論と複製の場所も国内に限定する',
 need='健康相談のデータの保存・複製・生成 AI の処理を、すべて日本国内に限りたい',
 cmp='''
 a=ecs:Amazon ECS／相談アプリ | p-=bedrock:推論プロファイル／apac. & j+=bedrock:推論プロファイル／jp. | t=bedrock:Amazon Bedrock／東京のモデル
 . | c+=orgs:SCP／国内だけ | m-=bedrock:Amazon Bedrock／シドニーのモデル & n+=bedrock:Amazon Bedrock／大阪のモデル
 - a>p; p>t; p>m bad 海外で処理
 + a>j; j>t; j>n; c>j dash''',
 prob='相談の記録は東京に保存する設計だったが、要約に使う apac. の推論プロファイルは、シンガポールやシドニーでも処理する設定だった',
 key='「生成 AI の処理を日本国内に限る」→ jp. の推論プロファイルと、東京・大阪以外での推論を拒否する SCP',
 kw=('処理の場所の制約がなく、高いスループットと低いコストがほしい', 'global. の推論プロファイル', '世界の商用リージョンに分散する'),
 d='''場 復号のキーの条件を満たしました。仕様書のもう 1 つの条件は、データを国内で保存し、国内で処理することです。
場 公開前の確認で、相談の要約のアプリが、ほかの部門と同じ apac. の推論プロファイルを使っていると分かりました。
し 推論プロファイルは、リクエストを送るリージョンの一覧です。jp. は東京と大阪だけ、apac. は日本の外のリージョンも含みます。
し 組織の SCP は、apac. の推論を許可しています。健康相談アカウントには、国内だけを許可する SCP を追加します。
ほ 東京のモデル ID を直接指定すると、東京だけで処理します。国内に限定できますが、混雑のときに大阪へ分散できません。
試 「日本からのアクセスだけにコンテンツを配信する」→ CloudFront の地理的制限です。データを処理する場所は、変わりません。
注 バックアップ・ログ・スナップショットにも、相談の内容が含まれます。コピー先のリージョンも、国内に限ります。''',
 fig=dict(title='|jp. と SCP| で、相談の保存・複製・推論を国内に限定する', g='''
 . | y=bedrock:推論プロファイル／apac.（海外を含む） | . | o=orgs:SCP／東京と大阪だけを許可
 a=ecs:Amazon ECS／相談アプリ | p=bedrock:推論プロファイル／jp. | m=bedrock:Amazon Bedrock／東京のモデル | n=bedrock:Amazon Bedrock／大阪のモデル
 . | t@2,3.25=cloudtrail:AWS CloudTrail／処理したリージョン | . | .
 s=s3:Amazon S3／相談の記録 | . | . | r=s3:S3 レプリケーション／大阪のコピー
 [region 東京リージョン] y a p t m s [region 大阪リージョン] n r
 a>s 1; s>r 2 dash; a>p 3; p>m 4; p>n; a>y 5 x; o>y dash; p>t 6''', steps=['相談アプリが、相談の記録を東京リージョンの S3 に保存します。', 'S3 レプリケーションが、大阪リージョンのバケットだけに複製します。', '相談アプリが、jp. の推論プロファイルを指定して、Bedrock に要約をリクエストします。', 'Bedrock が、混雑に応じて、東京か大阪のモデルで処理します。', 'apac. のように海外のリージョンも使う推論は、SCP が拒否します。複製先の変更も拒否します。', '実際に処理したリージョンは、CloudTrail の inferenceRegion で確認します。'], d='''し 大阪のバケットは、大阪リージョンに作った外部キーストアの KMS キーで暗号化します。東京の KMS キーは、大阪では使えません。
し 推論のログ・メトリクス・料金は、呼び出し元の東京リージョンに記録されます。大阪で処理した分も、東京の CloudTrail で確認できます。
ほ AWS Control Tower にも、OU の単位でリージョンを拒否するコントロールがあります。推論や複製の条件は、自社の SCP に書きます。
試 「推論プロファイルだけを例外にして、ほかのサービスは東京に限る」→ SCP の条件に `bedrock:InferenceProfileArn` を使います。
注 SCP は、管理アカウントには効きません。相談のデータは、管理アカウントで扱いません。
注 Bedrock ガードレールの Standard ティアは、東京から使うと、シンガポールなどのリージョンでも検査します。日本国内だけのガードレールプロファイルはありません。'''),
 code=dict(title='海外での推論と、複製先の変更を、|SCP で拒否|する', sec='SCP ・ Amazon Bedrock', cap='健康相談アカウントで、国内以外の推論と、複製の設定の変更を拒否する SCP', lang='json', src='''{ "Version": "2012-10-17", "Statement": [
  { "Sid": "BedrockOnlyJapan",
    "Effect": "Deny",
    "Action": "bedrock:InvokeModel*",
    "Resource": "*",
    "Condition": { "StringNotEquals": { "aws:RequestedRegion":
      ["ap-northeast-1", "ap-northeast-3"] } } },
  { "Sid": "NoGlobalProfile",
    "Effect": "Deny",
    "Action": "bedrock:InvokeModel*",
    "Resource": "arn:aws:bedrock:*:*:inference-profile/global.*" },
  { "Sid": "NoReplicationChange",
    "Effect": "Deny",
    "Action": "s3:PutReplicationConfiguration",
    "Resource": "*",
    "Condition": { "ArnNotLike": { "aws:PrincipalArn":
      "arn:aws:iam::*:role/PlatformAdmin" } } }
] }''', marks=[(6, 'aws:RequestedRegion', '推論の送り先ごとに評価します。apac. が使う海外のリージョンも拒否します。'), (11, 'global.*', 'global. では、リージョンの値が unspecified です。プロファイルの名前でも拒否します。'), (14, 's3:PutReplicationConfiguration', '複製先を変更できるのは、基盤チームのロールだけです。')], d='''し `bedrock:InvokeModel*` は、ストリーミングの操作も含みます。Converse API の呼び出しも、`bedrock:InvokeModel` の権限で評価されます。
し リージョンの一覧には、呼び出し元の東京と、送り先の大阪の両方を書きます。
ほ IAM ポリシーの拒否は、そのポリシーを付けたロールだけに効きます。SCP は、アカウントの管理者とルートユーザーにも効きます。
注 SCP は許可を与えません。相談アプリのロールには、jp. のプロファイルと、東京・大阪の基盤モデルを使う許可が必要です。
注 この SCP の対象は推論だけです。ガードレールの検査の場所は制限しないので、国内では、クロスリージョン推論を設定しないガードレールを使います。'''),
 table=dict(title='推論の場所を、|推論プロファイルの接頭辞|で選ぶ', cols=['指定の方法', '処理する場所', '使う場面'], rows=[('モデル ID（直接の指定）', '呼び出したリージョンだけ', '1 つのリージョンに限る'), ('jp. の推論プロファイル', '東京と大阪', '国内に限り、混雑にも備える'), ('apac. の推論プロファイル', 'アジアパシフィックのリージョン', '地域の中での処理でよい'), ('global. の推論プロファイル', '世界の商用リージョン', '場所の制約がなく、コストを優先')], hi=1, d='''し 使える推論プロファイルは、モデルごとに違います。Bedrock のモデルカードで、リージョンとプロファイルの ID を確認します。
し global. の推論プロファイルの料金は、地域の推論プロファイルより約 10% 低くなります。
ほ アプリケーション推論プロファイルは、アプリごとのコストを集計するために作ります。処理する場所は、元にしたプロファイルと同じです。
試 「EU の中だけで処理する」→ eu. の推論プロファイルです。接頭辞は、処理する地域を表します。'''),
 quiz=[('日本の医療機関が、診療の記録を Amazon Bedrock で要約する。処理の場所を日本国内に限り、東京リージョンの混雑にも備えたい。どうするか。', [('jp. の推論プロファイルを使い、東京と大阪以外での推論を SCP で拒否する', 'リクエストは東京か大阪だけで処理され、混雑のときは 2 つに分散します。'), ('global. の推論プロファイルを使い、要約の結果を東京の S3 に保存する', '結果の保存は国内ですが、推論は海外のリージョンでも行われます。'), ('東京のモデル ID を指定し、エクスポネンシャルバックオフで再試行する', '国内で処理しますが、東京が混雑しても大阪へ分散できません。'), ('apac. の推論プロファイルを使い、VPC エンドポイントから呼び出す', '閉じたネットワークで接続できますが、推論は日本の外でも行われます。')], '日本国内で分散するときは、jp. の推論プロファイルと SCP を組み合わせます。'), ('組織の SCP が、東京以外のリージョンの操作を拒否している。jp. の推論プロファイルで Bedrock を呼び出すと、AccessDenied になる。東京のモデル ID の指定では成功する。どう直すか。', [('Bedrock の推論について、SCP で許可するリージョンに大阪を加える', '地理的な推論プロファイルでは、送り先のすべてのリージョンの許可が必要です。'), ('Bedrock の 1 分あたりのトークン数のクォータの引き上げを申請する', 'クォータの超過は、AccessDenied ではなくスロットリングのエラーになります。'), ('アプリの IAM ロールに、AdministratorAccess をアタッチする', 'SCP の拒否は、IAM ポリシーの許可より優先されます。'), ('global. の推論プロファイルに変更する', 'リージョンの値が unspecified になり、東京だけを許可する SCP に拒否されます。')], '推論プロファイルの送り先のリージョンは、すべて SCP で許可します。')]),

dict(skill='2.4.3',
 t='|CloudTrail のデータイベント|で、閲覧した人を記録する',
 wrong='管理イベントだけを記録する',
 right='相談のファイルの読み取りも記録する',
 need='相談のファイルを読んだ人と、AI エージェントの操作を、7 年間さかのぼって示したい',
 cmp='''
 u=role:相談員 | s=s3:相談のファイル | t-=cloudtrail:管理イベントだけ & v+=cloudtrail:データイベント
 g=agentcore:検索のエージェント | . | l+=s3:ログを 7 年保持
 - u>s; g>s; s>t x 閲覧の記録なし
 + u>s; g>s; s>v 閲覧を記録; v>l''',
 prob='監査で「この相談を閲覧した人はだれか」と質問されたが、CloudTrail には設定の変更の記録しかなく、回答できなかった',
 key='「S3 オブジェクトを読み取った人を記録する」「エージェントの呼び出しを記録する」→ CloudTrail のデータイベント',
 kw=('生成 AI に入力した文と、応答の本文を保存したい', 'Bedrock のモデル呼び出しのログ記録', 'CloudTrail に、応答の本文は残らない'),
 d='''場 推論の場所も国内に限定し、健康相談の事業を始めました。相談員と、過去の相談を検索する AI エージェントが、同じファイルを読みます。
場 最初の監査で、特定の相談を閲覧した人の一覧を求められました。組織の証跡はありましたが、閲覧は記録していませんでした。
し 証跡は、既定では管理イベントだけを記録します。S3 の `GetObject` などのデータイベントには、追加の設定と料金が必要です。
し Bedrock の `InvokeModel` と `Converse` は管理イベント、AgentCore Runtime の呼び出しはデータイベントとして記録されます。
ほ S3 のサーバーアクセスログにも読み取りが残りますが、すべての配信は保証されません。監査証跡には、CloudTrail を使います。
試 「CloudTrail Lake で検索する」→ 新規の受付は終了しています。新しい設計では、S3 のログを Athena で検索します。
注 データイベントは、設定する前の操作を、後から記録できません。''',
 fig=dict(title='組織の証跡で、|相談のファイルの閲覧|を記録して 7 年間保存する', g='''
 r=role:アクセス許可セット／相談員 | s=s3:Amazon S3／相談のファイル | t=cloudtrail:CloudTrail 組織の証跡／データイベント | l=s3:S3 Object Lock／ログを 7 年保持 | .
 b=bedrock:Amazon Bedrock／回答を生成 | g=agentcore:AgentCore Runtime／過去の相談を検索 | . | q=athena:Amazon Athena／SQL で検索 | u=users:監査の担当者
 [acct 健康相談アカウント] r s t g b [acct ログアーカイブ] l q
 r>s 1; g>s 2; g>b; s>t 3; g>t; t>l 4; l>q 5; q>u''', steps=['相談員が、本人の名前が付いたセッションで、相談のファイルを読みます。', 'AI エージェントは、専用の IAM ロールで相談のファイルを読み、Bedrock で回答を生成します。', '組織の証跡が、相談のバケットの読み書きと、エージェントの呼び出しを記録します。', 'ログを、別のアカウントに保存します。毎時のダイジェストファイルで、変更の有無を検証できます。', '監査の担当者が、相談のファイルと期間を指定し、閲覧した人を Athena で検索します。'], d='''し IAM Identity Center で引き受けたロールでは、ログの `userIdentity.arn` の最後に、利用者の名前が入ります。
し Athena では、CloudTrail のログの表を日付でパーティション分割し、スキャンする量を減らします。
ほ エージェントがどのツールをどの順番で使ったかは、AgentCore Observability のトレースで確認します。
試 「相談のファイルが普段と違う量で読み取られたら、検出する」→ GuardDuty の S3 Protection です。
注 共通の IAM ユーザーや、1 つのロールセッション名を全員で使うと、閲覧した本人を特定できません。'''),
 code=dict(title='組織の証跡に、|相談のデータイベント|を追加する', sec='CloudFormation ・ AWS CloudTrail', cap='相談のバケットの読み書きと、エージェントの呼び出しを記録する、証跡の設定の一部', lang='yaml', src='''AdvancedEventSelectors:
  - Name: management-events
    FieldSelectors:
      - { Field: eventCategory, Equals: [ Management ] }
  - Name: soudan-objects
    FieldSelectors:
      - { Field: eventCategory, Equals: [ Data ] }
      - { Field: resources.type, Equals: [ "AWS::S3::Object" ] }
      - Field: resources.ARN
        StartsWith: [ "arn:aws:s3:::minato-soudan/" ]
  - Name: agent-invocations
    FieldSelectors:
      - { Field: eventCategory, Equals: [ Data ] }
      - Field: resources.type
        Equals: [ "AWS::BedrockAgentCore::Runtime" ]''', marks=[(7, 'Data', 'データイベントの指定です。記録した件数に応じて、料金がかかります。'), (10, 'StartsWith', '相談のバケットだけを記録し、コストを抑えます。'), (15, 'AgentCore::Runtime', 'エージェントの呼び出しも、同じ証跡に記録します。')], d='''し 高度なイベントセレクターを設定すると、前の設定は上書きされます。管理イベントの記録も続けるため、最初の項目に書きます。
し 条件には、`readOnly` と `eventName` も使えます。読み取りだけを記録する場合は、`readOnly` に `true` を指定します。
ほ VPC エンドポイントを通った API の呼び出しを記録するには、ネットワークアクティビティイベントを使います。
注 ログを保存するバケットを、データイベントの対象に含めないでください。ログの書き込みが、新しいログを作り続けます。'''),
 table=dict(title='監査の質問に、|どの記録|で回答するかを決める', cols=['監査の質問', '確認する記録', '既定の状態'], rows=[('だれが設定を変更したか', 'CloudTrail の管理イベント', '90 日分だけ残る'), ('だれが S3 のファイルを読んだか', 'CloudTrail のデータイベント', '記録されない'), ('生成 AI が何と回答したか', 'Bedrock のモデル呼び出しのログ記録', '記録されない'), ('過去の設定はどうだったか', 'AWS Config の設定の履歴', '記録されない'), ('データベースで何を検索したか', 'Aurora の監査ログ', '記録されない')], hi=1, d='''し CloudTrail のイベント履歴では、証跡がなくても、過去 90 日の管理イベントを検索できます。
し AWS Config の設定の履歴は、既定で 7 年間（2,557 日）保持されます。
ほ Aurora PostgreSQL の監査ログは、pgAudit 拡張機能で有効にし、CloudWatch Logs に出力します。
試 「エージェントがツールに渡した引数と、結果を確認する」→ AgentCore Gateway のログです。既定では記録されません。'''),
 quiz=[('監査で、1 つの S3 バケットのオブジェクトを読み取った全員の一覧を、漏れなく提出する必要がある。ほかの 500 のバケットは対象外である。コストを抑えて記録するには、どうするか。', [('証跡の高度なイベントセレクターで、対象のバケットのデータイベントだけを記録する', '対象のバケットの読み取りだけが記録され、料金も必要な件数だけになります。'), ('証跡で、すべてのバケットの S3 データイベントを記録する', '一覧は作れますが、対象外の 500 のバケットの記録にも料金がかかります。'), ('証跡の管理イベントを、読み取りと書き込みの両方に設定する', '管理イベントには、オブジェクトの読み取りは含まれません。'), ('対象のバケットで、S3 のサーバーアクセスログを有効にする', 'すべてのリクエストの配信は保証されないので、漏れのない一覧になりません。')], 'オブジェクトを読み取った人は、対象を絞ったデータイベントで記録します。'), ('監査で、S3 に保存した CloudTrail のログが、配信の後に変更も削除もされていないことを証明する必要がある。どうするか。', [('ログファイルの整合性の検証を有効にし、validate-logs コマンドで確認する', '署名付きのダイジェストファイルで、ログの変更と削除を検出できます。'), ('ログのバケットを、カスタマーマネージドキーの SSE-KMS で暗号化する', '復号できる人を制限しますが、変更がないことの証明にはなりません。'), ('ログのバケットで、S3 バージョニングを有効にする', '前のバージョンは残りますが、配信されたときの内容と同じことは証明できません。'), ('AWS Config で、証跡とバケットの設定の変更を記録する', '設定の履歴です。ログファイルの中身の変更は分かりません。')], 'ログの改ざんの有無は、CloudTrail のログファイルの整合性の検証で証明します。')]),

dict(skill='2.4.5',
 t='|AWS Artifact と Config|で、監査の証拠を継続して集める',
 wrong='監査のたびに設定の画面を撮影する',
 right='Artifact と Config で証拠を集める',
 need='AWS の認証の報告書と、自社の設定の証拠を、監査会社にいつでも提出したい',
 cmp='''
 m-=users:監査の担当者／4 人が 2 か月 & c+=config:コンフォーマンスパック | e-=ci-doc:画面の写真／1,200 枚 & s+=s3:監査の証拠 | a=users:監査会社
 . | r+=artifact:AWS Artifact | .
 [cloud] c r s
 - m>e; e>a bad 当日の設定だけ
 + c>s; r>s AWS の報告書; s>a 3 日''',
 prob='年 1 回の監査の準備で、4 人が 2 か月かけて設定の画面を 1,200 枚撮影していたが、証明できるのは撮影した日の設定だけだった',
 key='「AWS の SOC レポートと ISO の認証」→ AWS Artifact。「自社の設定の証拠」→ Config コンフォーマンスパック',
 kw=('PCI DSS の標準に対する合否とスコアを、全アカウントで確認したい', 'AWS Security Hub CSPM', 'AWS の側の報告書は AWS Artifact'),
 d='''場 閲覧の記録は、7 年間残るようになりました。監査では、AWS のデータセンターの安全性と、自社の設定が規則に合うことの証拠も必要です。
場 監査の担当者 4 人は、40 アカウントの設定の画面を手作業で撮影し、規則の番号ごとに整理していました。
し 証拠は、責任共有モデルで分けます。データセンターなど AWS の責任の範囲は、AWS Artifact の報告書で示します。
し 自社の設定は、コンフォーマンスパックで継続して評価します。撮影がなくなり、準備は 3 日で終わりました。
ほ AWS Audit Manager も証拠を自動で集めるサービスですが、新規の受付は終了しています。
試 「取引先の質問票に、AWS の安全対策について回答する」→ AWS Artifact のコンプライアンスの問い合わせで、回答案を作れます。
注 AWS が PCI DSS に準拠していても、自社のシステムの準拠は証明できません。自社の範囲は、別に評価を受けます。''',
 fig=dict(title='Artifact と Config の|監査の証拠|を、1 つのバケットに集める', g='''
 d=users:監査の担当者 | a=artifact:AWS Artifact／SOC と ISO の報告書 | b=s3:S3 Object Lock／監査の証拠 | q=quick:AWS Quick Sight／準拠の一覧 | x=users:監査会社
 . | e=eventbridge:EventBridge Scheduler／毎月 1 日 | l=lambda:AWS Lambda／規則ごとに集計 | c=config:Config コンフォーマンスパック／自社の規則 | .
 . | . | . | h=securityhub:AWS Security Hub CSPM／PCI DSS の標準 | .
 [acct 監査アカウント] a b q e l c h
 d>a 1; a>b; e>l 2; c>l 3; h>l; l>b 4; b>q 5; q>x''', steps=['監査の担当者が、AWS Artifact から SOC と ISO の報告書を取得し、証拠のバケットに保存します。', 'EventBridge Scheduler が、毎月 1 日に Lambda 関数を実行します。', 'Lambda 関数が、AWS Config と Security Hub CSPM から、全アカウントの評価の結果を取得します。', 'Lambda 関数が、規則の番号ごとの集計を、変更できないバケットに保存します。', '監査会社は、Quick Sight の閲覧専用のダッシュボードで、期間全体の証拠を確認します。'], d='''し AWS Artifact では、BAA などの AWS との契約も管理します。組織の管理アカウントで同意すると、今後加わるアカウントにも適用されます。
し 社員教育の記録や委託先の契約書のように、AWS で評価できない証拠は、担当者が同じバケットに登録します。
ほ 図の Security Hub CSPM は、標準に沿って設定をチェックするサービスです。AWS Security Hub は、検出結果を関連付けて優先順位を示します。
試 「違反していた期間と、修正した日を示す」→ AWS Config のコンプライアンスの履歴です。
注 AWS の報告書には、利用規約があります。監査会社に渡せるかを、ダウンロードのときに確認します。'''),
 code=dict(title='規則ごとの Config ルールを、|組織の全アカウント|に配布する', sec='CloudFormation ・ AWS Config', cap='規則の番号を付けた 2 つの Config ルールを、組織に配布する CloudFormation テンプレート', lang='yaml', src='''KenkoPack:
  Type: AWS::Config::OrganizationConformancePack
  Properties:
    OrganizationConformancePackName: kenko-kisei
    DeliveryS3Bucket: awsconfigconforms-minato-audit
    ExcludedAccounts: [ "222233334444" ]
    TemplateBody: |
      Resources:
        Kisoku31Encryption:
          Type: AWS::Config::ConfigRule
          Properties:
            ConfigRuleName: kisoku-3-1-rds-encrypted
            Source:
              Owner: AWS
              SourceIdentifier: RDS_STORAGE_ENCRYPTED
        Kisoku42Trail:
          Type: AWS::Config::ConfigRule
          Properties:
            ConfigRuleName: kisoku-4-2-trail-enabled
            Source: { Owner: AWS, SourceIdentifier: CLOUD_TRAIL_ENABLED }''', marks=[(2, 'OrganizationConformancePack', '後から組織に加わるアカウントにも、自動で配布します。'), (5, 'awsconfigconforms', 'パックのテンプレートを置くバケットです。名前は、この文字列で始めます。'), (12, 'kisoku-3-1', '社内の規則の番号です。評価の結果を、規則ごとに集計できます。')], d='''し 配布できるのは、組織の管理アカウントか、AWS Config の委任管理者です。除外するアカウントは、`ExcludedAccounts` に書きます。
し AWS は、PCI DSS や NIST の項目に対応するサンプルのテンプレートを公開しています。自社の規則との差だけを変更します。
ほ Security Hub CSPM の標準のコントロールは、AWS が更新します。自社の規則の番号で集計するときは、コンフォーマンスパックを使います。
注 すべてのルールに準拠しても、法規制への準拠は保証されません。評価できるのは、ルールにした設定だけです。'''),
 table=dict(title='監査の証拠を、|責任の範囲|ごとに集める', cols=['証拠', '集める方法', '責任の範囲'], rows=[('データセンターと設備の管理', 'AWS Artifact の報告書', 'AWS'), ('自社のリソースの設定', 'Config コンフォーマンスパック', '自社'), ('PCI DSS などの標準との比較', 'AWS Security Hub CSPM', '自社'), ('操作と閲覧の記録', 'CloudTrail のログ', '自社'), ('Marketplace の製品の安全性', 'AWS Artifact のサードパーティーの報告書', '製品の販売元')], hi=1, d='''し 全アカウントの評価の結果は、監査アカウントの Config アグリゲータに集まります。集計の Lambda 関数は、ここから取得します。
ほ AWS Audit Manager をすでに使っている組織は、継続して使えます。新しい設計では、AWS Config と Security Hub CSPM を使います。
試 「責任の範囲はサービスで変わる」→ EC2 では、OS の更新も自社の責任です。S3 では、暗号化とアクセス許可の設定が自社の責任です。
注 AWS Artifact は無料ですが、AWS Config と Security Hub CSPM は、評価やチェックの件数で料金がかかります。'''),
 quiz=[('監査会社が、AWS の SOC 2 レポートと、自社の 60 アカウントの RDS がすべて暗号化されている証拠を求めている。どうするか。', [('SOC 2 は AWS Artifact から取得し、暗号化は Config コンフォーマンスパックの評価の結果を提出する', 'AWS の責任の範囲と、自社の責任の範囲の証拠を、それぞれ提出できます。'), ('SOC 2 と RDS の暗号化の証拠を、両方とも AWS Artifact から取得する', 'AWS Artifact にあるのは、AWS の側の報告書です。自社の RDS の設定は含まれません。'), ('SOC 2 は Security Hub CSPM で評価し、暗号化は AWS Config の評価の結果を提出する', 'Security Hub CSPM は、自社の設定をチェックします。AWS の SOC 2 レポートにはなりません。'), ('AWS Audit Manager を新しく有効にし、SOC 2 のフレームワークで両方の証拠を集める', '新規の受付は終了しています。AWS の SOC 2 レポートも含まれません。')], 'AWS の側の証拠は AWS Artifact、自社の設定の証拠は AWS Config から提出します。'), ('新しい決済会社が、PCI DSS の要件に対する設定の合否とスコアを、100 アカウントで継続して確認したい。運用の負担が最も少ない方法はどれか。', [('Security Hub CSPM の PCI DSS の標準を、組織の全アカウントで有効にする', 'AWS が更新するコントロールで評価し、スコアを 1 か所で確認できます。'), ('PCI DSS の要件ごとに Config のカスタムルールを作り、組織に配布する', '評価はできますが、100 アカウント分のルールの作成と更新を、自社で続けます。'), ('AWS Security Hub で、全アカウントの検出結果の優先順位を確認する', '脅威や脆弱性を関連付けるサービスです。標準の合否は、Security Hub CSPM で確認します。'), ('AWS Artifact の PCI DSS の報告書を、自社の評価の結果として使う', 'AWS の側の準拠の証明です。自社の設定の合否は分かりません。')], '業界の標準との比較は、Security Hub CSPM で行います。')]),

dict(skill='2.4.6',
 t='|脅威モデリング|で、設計の段階で脅威への対策を決める',
 wrong='公開の直前に侵入テストを行う',
 right='設計の段階で脅威と対策を決める',
 need='写真を送る新機能の脅威を設計の段階で見つけ、対策の優先順位を決めたい',
 cmp='''
 d=ci-doc:新機能の設計 | m+=ci-list:脅威モデル | .
 . | k=ci-code:開発（4 か月） | t=ci-check:侵入テスト
 [none]
 - d>k; k>t bad 重大 9 件
 + d>m 脅威を挙げる; m>k 対策を反映; k>t 重大 0 件''',
 prob='公開の 1 週間前の侵入テストで、他人の写真を閲覧できるなどの重大な問題が 9 件見つかり、公開が 2 か月遅れた',
 key='「設計の段階で、脅威と緩和策を体系的に決める」→ 脅威モデリング（データフロー図と STRIDE）',
 kw=('既存のワークロードの設計を、ベストプラクティスと比べたい', 'AWS Well-Architected Tool', '質問に答え、リスクの高い項目を一覧にする'),
 d='''場 監査の証拠の準備は、2 か月から 3 日になりました。最後は、健康相談に追加する、写真を送る機能です。
場 4 か月の開発の後の侵入テストで、URL の番号を変えると、他人の写真が表示されました。設計から直したため、公開は 2 か月遅れました。
し 脅威モデリングでは、4 つの質問に答えます。何を作るか、何が起こりうるか、どう対策するか、対策は十分か、の順です。
し 脅威は、STRIDE の 6 つの分類で挙げます。設計の図だけで始められるので、コードがなくても行えます。
ほ Amazon Inspector と GuardDuty は、動いている環境の脆弱性と脅威を検出します。設計の誤りは検出できません。
試 「脅威モデルをいつ更新するか」→ 機能・構成・扱うデータを変更するたびに見直します。
注 脅威モデリングを行っても、公開前の侵入テストは続けます。見落とした脅威と、実装の誤りを確認します。''',
 fig=dict(title='|信頼境界|を越える通信ごとに、脅威と対策を決める', g='''
 u=users:お客様／写真を送る | w=waf:AWS WAF／大量の送信を制限 | a=apigw:Amazon API Gateway／トークンの検証 | f=lambda:AWS Lambda／所有者の確認 | s=s3:Amazon S3／相談の写真
 . | . | c=cognito:Cognito ユーザープール／お客様の認証 | . | t=cloudtrail:AWS CloudTrail／閲覧の記録
 d=users:開発チーム | g=git:Git リポジトリ／脅威の一覧 | . | . | o=users:事業の責任者
 [cloud] w a f s c t [acct 健康相談アカウント] w a f s c t
 d>g 1; u>w 2; w>a; a>c 3; a>f; f>s 4; s>t 5; g>o 6''', steps=['開発チームが、データフロー図の信頼境界ごとに STRIDE で脅威を挙げ、一覧をリポジトリに保存します。', '大量の写真の送信（サービス拒否）は、AWS WAF のレートベースのルールで制限します。', '他人のアカウントの使用（なりすまし）は、Cognito のトークンの検証で防ぎます。', '他人の写真の閲覧（情報の漏えい）は、Lambda 関数が所有者の ID を確認して拒否します。', '相談員が閲覧を否定する場合（否認）に備え、S3 のデータイベントを記録します。', '対策しない脅威は、事業の責任者がリスクの受容を承認し、記録に残します。'], d='''し 写真の表示には、5 分で期限が切れる署名付き URL を使います。Lambda 関数が、トークンの `sub` と写真の所有者を比べてから発行します。
し 10 MB を超える写真は、アップロード用の署名付き URL で S3 に直接送ります。API Gateway のペイロードの上限は 10 MB です。
ほ AWS Continuum for penetration testing（旧 AWS Security Agent）は、設計書やコードから、STRIDE の脅威モデルを作れます。
ほ Threat Composer は、AWS が公開しているオープンソースのツールで、脅威と対策の文を決まった形式で記録できます。
試 「どこから脅威を挙げるか」→ インターネットと API の間など、データが信頼境界を越える通信から始めます。
注 脅威の一覧は、システムの弱点の一覧でもあります。リポジトリの閲覧を、担当者だけに限ります。'''),
 code=dict(title='脅威と対策の一覧を、|コードと同じリポジトリ|で管理する', sec='YAML ・ 脅威モデル', cap='脅威ごとに、点数・対策・テスト・承認を記録する YAML ファイル', lang='yaml', src='''system: soudan-photo
threats:
  - id: T1
    stride: InformationDisclosure
    text: 写真の URL を推測し、他人の写真を閲覧する
    score: { likelihood: 4, impact: 5 }
    response: mitigate
    controls: [ presigned-url-5min, owner-check ]
    test: tests/authz/other_user_photo.py
  - id: T2
    stride: DenialOfService
    text: 写真を大量に送り、受付の処理を停止させる
    score: { likelihood: 3, impact: 3 }
    response: mitigate
    controls: [ waf-rate-limit, max-10mb ]
  - id: T3
    stride: Tampering
    text: 撮影日時を変更した写真を送る
    score: { likelihood: 2, impact: 2 }
    response: accept
    approved_by: business-owner''', marks=[(6, 'score', '起こりやすさと影響の積が、大きい順に対策します。'), (9, 'test', '対策が有効なことを、変更のたびに自動テストで確認します。'), (20, 'accept', '対策しない脅威も残し、承認した人を記録します。')], d='''し T1 は 4 × 5 で 20 点、T2 は 9 点、T3 は 4 点です。点数が高い脅威が残っている間は、公開しません。
し 設計を変えるプルリクエストには、このファイルの変更も含めます。レビューで、新しい脅威がないかを確認します。
ほ CVSS は、見つかった脆弱性の深刻度の指標です。まだ実装がない設計の段階では、起こりやすさと影響で見積もります。
注 受容した脅威にも、見直しの期限を決めます。利用者の数や扱うデータが変わると、影響の点数も変わります。'''),
 table=dict(title='STRIDE の|6 つの分類|ごとに、AWS の対策を選ぶ', cols=['STRIDE の分類', '脅威の例', '主な対策'], rows=[('なりすまし（S）', '他人のアカウントでサインインする', 'Cognito・MFA・相互 TLS'), ('改ざん（T）', '注文の金額を変更する', 'KMS の署名・S3 Object Lock'), ('否認（R）', '操作したことを否定する', 'CloudTrail・個人ごとの ID'), ('情報の漏えい（I）', '他人の写真を閲覧する', 'アプリの認可・KMS・Macie'), ('サービス拒否（D）', '大量のリクエストを送る', 'AWS Shield・WAF・スロットリング'), ('権限の昇格（E）', '一般の利用者が管理者の操作をする', '最小権限・アクセス許可の境界')], hi=3, d='''し 1 つの脅威が、2 つ以上の分類に当てはまることもあります。分類を決めることより、脅威を漏れなく挙げることを優先します。
ほ MITRE ATT&CK は、実際の攻撃の戦術と手法を整理した知識ベースです。検出と対応の設計に使います。
試 「開発者が、自分より強い権限のロールを Lambda 関数に渡す」→ 権限の昇格です。`iam:PassRole` で渡せるロールを限定します。
注 保管時の暗号化だけでは、T1 の漏えいを防げません。復号の権限を持つアプリが、他人の写真を返すためです。'''),
 quiz=[('開発の後半に設計の問題が見つかり、手戻りが続いている。コードを書く前に、想定される攻撃と緩和策を体系的に決めたい。どうするか。', [('データフロー図を作り、信頼境界ごとに STRIDE で脅威を挙げて、緩和策と担当者を決める', '設計の図だけで始められ、6 つの分類で脅威の見落としを減らせます。'), ('CI/CD パイプラインに、Amazon Inspector のコードスキャンを追加する', '脆弱性を早く検出できますが、コードを書く前の設計の問題は見つかりません。'), ('GuardDuty を有効にし、検出された脅威を設計に反映する', '動いている環境の不審な動作を検出します。設計の段階では使えません。'), ('AWS WAF のマネージドルールを、公開するすべての API に適用する', '既知の Web の攻撃を防ぎますが、所有者の確認の漏れなどの設計の問題は残ります。')], '設計の段階では、データフロー図と STRIDE による脅威モデリングを行います。'), ('脅威モデリングで 30 の脅威が見つかった。公開までに、すべてを緩和する時間はない。適切な進め方はどれか。', [('起こりやすさと影響で順位を付けて緩和し、残すリスクは責任者が承認して記録する', '重大な脅威から減らし、残るリスクと承認した人も明確になります。'), ('短い時間で緩和できる脅威から対応し、残りは公開の後に検討する', '影響の大きい脅威が、承認も記録もないまま残ることがあります。'), ('CVSS の基本スコアが高い順に緩和し、残る脅威は次のリリースで再評価する', 'CVSS は、見つかった脆弱性の深刻度です。設計の脅威の起こりやすさは表せません。'), ('すべての脅威について、サイバー保険でリスクを移転する', '金銭の損失は補償されますが、個人情報の漏えいは防げません。')], 'リスクは、緩和・移転・回避・受容から選び、受容には責任者の承認が必要です。')])]
SERVICES = [('macie', 'Amazon Macie', 'S3 のオブジェクトから個人情報を検出する'),
 ('s3', 'Amazon S3 Object Lock', '取引の記録とログを、7 年間変更させない'),
 ('kms', 'AWS KMS', '外部キーストアで、自社の HSM のキーを使う'),
 ('bedrock', 'Amazon Bedrock', 'jp. の推論プロファイルで、推論を国内に限定する'),
 ('orgs', 'AWS Organizations', 'SCP と RCP で、推論の場所と個人情報の閲覧を制限する'),
 ('cloudtrail', 'AWS CloudTrail', 'データイベントで、相談のファイルの閲覧を記録する'),
 ('artifact', 'AWS Artifact', 'AWS の SOC と ISO の報告書を取得する'),
 ('config', 'AWS Config', 'コンフォーマンスパックで、自社の設定を規則ごとに評価する')]
SOURCES = ['https://docs.aws.amazon.com/macie/latest/user/mdis-reference-pii.html|Amazon Macie：個人情報のマネージドデータ識別子',
 'https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html|S3 Object Lock',
 'https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html|KMS：外部キーストア',
 'https://aws.amazon.com/blogs/machine-learning/securing-amazon-bedrock-cross-region-inference-geographic-and-global/|Bedrock：クロスリージョン推論と SCP',
 'https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html|CloudTrail：データイベント',
 'https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html|CloudTrail：ログファイルの整合性の検証',
 'https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html|AWS Artifact の概要',
 'https://docs.aws.amazon.com/config/latest/developerguide/conformance-packs.html|AWS Config：コンフォーマンスパック',
 'https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_securely_operate_threat_model.html|Well-Architected：脅威モデリング']
