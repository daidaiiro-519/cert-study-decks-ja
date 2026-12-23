"""SCS-C03 タスク 1.2 の原稿（内容だけ）。組み立ては scs_make.py。"""
from scs_make import *
D = Deck('scs-1b', '1.2', 'ロギング',
  title='SCS-C03 対策 分野1 その2・ロギング（物語つき網羅版）',
  task_ja='ロギングソリューションを設計し、実装する',
  task_en='Design and implement logging solutions')
D.items = [
 ('S1', 'Identify sources for log ingestion and storage based on requirements.', '要件に基づいてログの取り込みとストレージのソースを特定する', [1,2]),
 ('S2', 'Configure logging for AWS services and applications (for example, by configuring an AWS CloudTrail trail for an organization, by creating a dedicated Amazon CloudWatch logging account, by configuring the Amazon CloudWatch Logs agent).', 'AWS のサービスとアプリケーションのロギングを設定する（組織の AWS CloudTrail 証跡の設定、専用の Amazon CloudWatch ロギングアカウントの作成、Amazon CloudWatch Logs エージェントの設定など）', [3,4,5,6]),
 ('S3', 'Implement log storage and log data lakes (for example, Security Lake) and integrate with third-party security tools.', 'ログストレージとログデータレイク（Security Lake など）を実装し、サードパーティーのセキュリティツールと統合する', [7,8]),
 ('S4', 'Use AWS services to analyze logs (for example, CloudWatch Logs Insights, Amazon Athena, Security Hub findings).', 'AWS のサービスを使用してログを分析する（CloudWatch Logs Insights、Amazon Athena、Security Hub の検出結果など）', [9,10,11]),
 ('S5', 'Use AWS services to normalize, parse, and correlate logs (for example, Amazon OpenSearch Service, AWS Lambda, Amazon Managed Grafana).', 'AWS のサービスを使用してログの正規化、解析、関連付けを行う（Amazon OpenSearch Service、AWS Lambda、Amazon Managed Grafana など）', [12,13,14]),
 ('S6', 'Determine and configure appropriate log sources based on network design, threats, and attacks (for example, VPC Flow Logs, transit gateway flow logs, Amazon Route 53 Resolver logs).', 'ネットワーク設計、脅威、攻撃に基づいて適切なログソースを判断し、設定する（VPC フローログ、Transit Gateway フローログ、Amazon Route 53 Resolver ログなど）', [15,16,17]),
]
D.phases = [('保存するログと期間を決める', 1, 2), ('CloudTrail とログの収集を設定する', 3, 6), ('ログを改ざんから保護し、共有する', 7, 8), ('ログを検索・変換・分析する', 9, 14), ('VPC と DNS の通信を記録する', 15, 17)]

D.case(1, '', wrong='全ログを CloudWatch Logs に送る', right='ログの用途で保存先を選ぶ',
 when='アカウント 20・月 6 TB のログ',
 need='すぐに調べるログと、長く残すログを、合う費用で保存したい',
 prob='すべてのログを CloudWatch Logs に送信し、ほとんど検索しないログにも取り込みの料金がかかる',
 key='「長期保存・費用を最小に・まれに SQL で検索」→ S3 に出力し、Athena で検索',
 story='タスク1.1 で検出のしくみができ、次は調査に使うログです。運用担当は、VPC フローログや ALB のログも含めてすべて CloudWatch Logs に集め、月 6 TB の取り込みで費用が 4 倍になりました。',
 L=f('a ec2 アプリ|エラーログ 0,0; b vpcsvc VPC|フローログ 0,1; c cloudwatch CloudWatch Logs|6 TB を取り込み 1,0!; u users 運用担当|1 % だけ検索 2,0', 'a>c b>c! c>u'),
 R=f('a ec2 アプリ|エラーログ 0,0; b vpcsvc VPC|フローログ 0,1; c cloudwatch CloudWatch Logs|すぐに検索・通知 1,0; s s3 S3|長期の保存 1,1; u users 運用担当|用途で選ぶ 2,0; t athena Athena|必要なとき 2,1', 'a>c b>s c>u s>t'),
 mech=m('CloudWatch Logs と S3 の使い分け', 'a ec2 アプリ|エラー・認証 0,0; v vpcsvc VPC・ALB|量の多い通信ログ 0,1; t cloudtrail CloudTrail|API の記録 0,2; c cloudwatch CloudWatch Logs|検索・アラーム 2,0; s s3 S3|長期・大量 2,1; q athena Athena|SQL で検索 4,1; w users 運用担当|数分以内に対応 4,0; l s3 Security Lake|形式をそろえる 2,2; x onprem 監視センター|関連付け 4,2',
   'a>c:1 c>w v>s:2 s>q t>l:3 l>x:4', '通知用は CloudWatch Logs に送る｜エラーや認証の失敗は、アラームとライブテールを使える CloudWatch Logs に送信します。','量の多いログは S3 に出力する｜通信のログは、保存の料金が低い S3 に直接出力します。','共有するログは OCSF に変換する｜複数の製品で使うログは、Security Lake で OCSF にそろえます。','目的に合う保存先から読む｜担当者と監視センターは、それぞれの目的に合う保存先のログを読み取ります。'),
 table=t('ログの種類と、出力できる場所', 'ログ｜出力できる場所', '''CloudTrail の証跡｜S3・CloudWatch Logs
VPC フローログ｜CloudWatch Logs・S3・Firehose
Route 53 VPC Resolver クエリログ｜CloudWatch Logs・S3・Firehose
ELB のアクセスログ｜S3（標準の出力先）
AWS WAF のログ｜CloudWatch Logs・S3・Firehose''', 1, '要件は「誰が、何分以内に、どの方法で調べるか」「何年残すか」の順に読みます。数分以内の通知なら CloudWatch Logs、数年の保存と、まれな検索なら S3 と Athena が候補です。'),
 quiz=[q('みなと商店は、VPC フローログを 7 年間保存し、監査のときだけ SQL で検索したいと考えています。最も費用を抑えられる構成はどれですか。','フローログを S3 に出力し、ライフサイクルで低い料金のストレージクラスに移行して、Athena で検索する','S3 への直接の出力は保存の料金が低く、検索した分だけ Athena の料金がかかります','CloudWatch Logs に出力し、保持期間を 7 年にする｜検索しない期間も、取り込みと保存の料金が S3 より高くなります','OpenSearch Service のドメインに 7 年分を保存する｜検索を使わない間も、ドメインのインスタンスの料金がかかり続けます','EC2 に保存し、毎日スナップショットを作成する｜収集と保存のしくみを自分で保守する必要があり、SQL での検索もできません'),
  q('みなと商店は、アプリケーションの認証エラーが 5 分間に 10 件を超えたら通知を受けたいと考えています。ログの保存先として適切なものはどれですか。','CloudWatch Logs','メトリクスフィルターで件数を数え、アラームですぐに通知できます','S3 Glacier Deep Archive｜取り出しに時間がかかる長期保存用のクラスで、5 分ごとの検出には使えません','S3 と、毎日実行する Athena のクエリ｜検索が 1 日に 1 回のため、5 分ごとの検出の要件を満たしません','AWS Artifact｜AWS のコンプライアンスのレポートを入手するサービスで、アプリケーションのログは保存しません')])

D.case(2, '', wrong='保持期間が既定（無期限）のまま', right='保持期間とログクラスを設定する',
 when='ロググループ 400 個',
 need='必要な期間だけログを残し、使い方に合うログクラスで費用を抑えたい',
 prob='ロググループの保持期間が既定の「失効しない」のままで、保存量が毎月増え続ける',
 key='「CloudWatch Logs の保存の費用が増え続ける」→ 保持期間を設定し、検索だけのログは低頻度アクセスにする',
 story='ケース1 で CloudWatch Logs に送信するログを絞りました。しかし、ロググループは 400 個あり、保持期間を設定していないため、3 年前のデバッグログも残っていました。',
 L=f('l lambda 関数 150 個|自動で作成 0,0; c cloudwatch ロググループ|失効しない 1,0!; u users 運用担当|費用が増加 2,0!', 'l>c c>u!', '3 年前のデバッグログも残る', '個人情報を含むログも消えない'),
 R=f('l lambda 関数 150 個|作成 0,0; e eventbridge EventBridge|作成を検出 1,0; c cloudwatch ロググループ|30 日で失効 2,0; i cloudwatch 低頻度アクセス|検索だけのログ 2,1; f lambda 設定する関数|保持期間を付ける 1,1', 'l>e e>f f>i e>c'),
 mech=m('ロググループの保持期間を自動で設定する構成', 'l lambda 新しい関数|初回の実行 0,0; g cloudwatch ロググループ|作成 2,0; t cloudtrail CloudTrail|CreateLogGroup 4,0; e eventbridge EventBridge|イベントを一致 4,1; f lambda 設定する関数|PutRetentionPolicy 2,1; s s3 S3|先に書き出し 0,2; x cloudwatch 失効|期間の後に削除 2,2',
   'l>g:1 g>t:2 t>e e>f:3 f>x:4 x>s', 'ロググループが作成される｜Lambda などが、ロググループを保持期間のない状態で作成します。','CloudTrail が作成を記録する｜CloudTrail が CreateLogGroup の呼び出しを記録し、EventBridge に送信します。','Lambda が保持期間を設定する｜関数が PutRetentionPolicy で、決めた日数を設定します。','期間を過ぎたログを削除する｜期間を過ぎたログは削除されます。長期の保存が必要なログは S3 に出力しておきます。'),
 table=t('ログクラスの違い', '項目｜Standard｜低頻度アクセス', '''取り込みの料金｜標準｜Standard より低い
Logs Insights での検索｜できる｜できる
メトリクスフィルター｜使える｜使えない
サブスクリプションフィルター｜使える｜使えない
クラスの変更｜作成後は変更できない｜作成後は変更できない''', 2, '保持期間は 1 日から 10 年までの決められた値から選びます。既定は「失効しない」です。通知や転送に使うログは Standard、調査のときに検索するだけのログは低頻度アクセスを選びます。'),
 quiz=[q('みなと商店の CloudWatch Logs の保存量が毎月増えています。監査の要件は 90 日間の保存だけです。最も手間の少ない対応はどれですか。','ロググループの保持期間を 90 日に設定する','期間を過ぎたログが自動で削除され、保存の費用の増加が止まります','ロググループを毎月削除して作り直す｜手作業が続き、90 日以内のログも削除してしまいます','すべてのログを KMS キーで暗号化する｜内容の保護には役立ちますが、保存する量は減りません','CloudTrail の証跡を停止する｜アプリケーションのログの量は変わらず、API の記録も失われます'),
  q('みなと商店は、低頻度アクセスのロググループから、サブスクリプションフィルターで SIEM にログを送信しようとしましたが、設定できません。どうすべきですか。','Standard クラスのロググループを新しく作成し、そこにログを送信する','サブスクリプションフィルターは Standard クラスだけで使え、クラスは作成後に変更できません','ロググループのクラスを Standard に変更する｜既存のロググループのクラスは変更できません','保持期間を 10 年に延ばす｜保存の期間が変わるだけで、使える機能は増えません','ロググループに resource policy を追加する｜アクセス許可の問題ではなく、クラスが機能に対応していません')])

D.case(3, '', wrong='アカウントごとに証跡を作る', right='CloudTrail の組織の証跡を使う',
 when='アカウント 20・毎月 1 つ増加',
 need='全アカウントの API の記録を、メンバーが止められない形で残したい',
 prob='各アカウントの管理者が証跡を停止でき、新しいアカウントでは作成が漏れている',
 key='「全アカウント・新しいアカウントも・メンバーは変更できない」→ CloudTrail の組織の証跡',
 story='ログの保存先と期間が決まりました。次は API の記録です。証跡は各アカウントで作成していましたが、開発用のアカウントで管理者が証跡を停止し、2 週間の記録がありませんでした。',
 L=f('a iam 本番|証跡あり 0,0; b iam 開発|証跡を停止 1,0!; c iam 新規|証跡なし 2,0!', '', '2 週間の記録がない', '停止に気付くのも担当者しだい'),
 R=f('o orgs 管理アカウント|委任する 0,0; t cloudtrail 組織の証跡|全リージョン 1,0; s s3 ログアーカイブ|専用のアカウント 2,0; m iam メンバー 20|停止できない 1,1', 'o>t t>s m>t'),
 mech=m('組織の証跡をログアーカイブに保存する構成', 'm orgs 管理アカウント|委任管理者を登録 0,0; d cloudtrail セキュリティ用|委任管理者 0,1; t cloudtrail 組織の証跡|マルチリージョン 2,1; a iam 本番|自動で対象 2,0; n iam 新しいアカウント|参加と同時に対象 2,2; s s3 ログアーカイブ|S3 バケット 4,1; k kms KMS キー|暗号化 4,2',
   'm>d:1 d>t:2 a>t n>t:3 t>s:4 s>k', '委任管理者を登録する｜管理アカウントが、セキュリティ用のアカウントを委任管理者に登録します。','組織の証跡を 1 つ作成する｜組織の証跡を 1 つ作成すると、全メンバーに同じ証跡が作成されます。','新しいアカウントにも適用する｜組織に参加したアカウントも対象になります。メンバーは証跡を変更も停止もできません。','1 つの S3 バケットに保存する｜S3 バケットには AWSLogs/組織 ID/アカウント ID/ の下に保存されます。'),
 code=code('S3','組織の証跡のバケットポリシー','ログアーカイブのバケットに付ける、CloudTrail の書き込みだけを許可するポリシーの一部','json','''
{
  "Effect": "Allow",
  "Principal": {"Service": "cloudtrail.amazonaws.com"},
  "Action": "s3:PutObject",
  "Resource":
    "arn:aws:s3:::minato-logs/AWSLogs/o-a1b2c3d4e5/*",
  "Condition": {"StringEquals": {
    "s3:x-amz-acl": "bucket-owner-full-control",
    "aws:SourceArn":
      "arn:aws:cloudtrail:ap-northeast-1:111122223333:trail/org"
  }}
}''', (3,'CloudTrail のサービスだけが書き込めます。'), (6,'パスに組織 ID を入れて、全メンバーのログを許可します。'), (9,'証跡の ARN を指定し、ほかの証跡からの書き込みを防ぎます。')),
 table=t('組織の証跡の仕様', '項目｜仕様', '''作成できるアカウント｜管理アカウントか委任管理者
対象のリージョン｜コンソールで作成すると全リージョン
メンバーの操作｜見えるが、変更も停止もできない
ログの閲覧｜既定ではメンバーは読み取れない
バケットの場所｜専用のアカウントを推奨''', 2, 'バケットポリシーで許可するのは、s3:GetBucketAcl と s3:PutObject の 2 つです。aws:SourceArn の条件を付けると、他人の証跡がこのバケットに書き込むことを防げます。'),
 quiz=[q('みなと商店は、組織の既存と新規のすべてのアカウントで API の呼び出しを記録し、メンバーアカウントの管理者が記録を停止できないようにしたいと考えています。どの方法が適切ですか。','委任管理者のアカウントで、CloudTrail の組織の証跡を作成する','全アカウントに証跡が作成され、メンバーは変更も停止もできません','各アカウントで証跡を作成し、管理者に停止しないよう通知する｜管理者は権限があれば停止でき、新しいアカウントでは作成が漏れます','各アカウントの CloudTrail のイベント履歴を使用する｜過去 90 日の管理イベントだけが対象で、組織でまとめて長期に保存できません','VPC フローログを全アカウントで有効にする｜通信の記録で、API の呼び出しは記録されません'),
  q('みなと商店は、このバケットポリシーから aws:SourceArn の条件を削除しようとしています。どのような問題が起きますか。','ほかのアカウントの証跡からも、このバケットにログを書き込まれるおそれがある','CloudTrail のサービスを許可しているだけになり、どの証跡からのリクエストかを確認できなくなります','CloudTrail がログを暗号化しなくなる｜暗号化はバケットか証跡の KMS の設定で決まり、この条件とは関係ありません','組織の証跡が 1 つのリージョンだけの証跡に変わる｜対象のリージョンは証跡の設定で決まり、バケットポリシーでは変わりません','メンバーアカウントがログを読み取れるようになる｜このポリシーは書き込みだけを許可し、読み取りの許可は含みません')])

D.case(4, '', wrong='管理イベントだけを記録する', right='S3 のデータイベントを記録する',
 when='会員の画像 400 万件',
 need='誰が会員の画像を読み取ったかを、費用を抑えて記録したい',
 prob='証跡に GetObject の記録がなく、流出したオブジェクトと読み取った人が分からない',
 key='「S3 の GetObject・Lambda の Invoke を記録」→ データイベントを高度なイベントセレクターで絞る',
 story='組織の証跡で、設定の変更は全アカウントで残るようになりました。ところが、会員の画像が外部に出たとき、証跡には誰が画像を読み取ったかの記録がありませんでした。',
 L=f('u users 不明な利用者|画像を取得 0,0; s s3 会員の画像|GetObject 1,0; t cloudtrail 組織の証跡|記録なし 2,0!', 'u>s s>t!', '既定では管理イベントだけを記録する'),
 R=f('u users 利用者|画像を取得 0,0; s s3 会員の画像|GetObject 1,0; t cloudtrail 組織の証跡|データイベント 2,0; o s3 ほかのバケット|記録しない 1,1; a athena Athena|読み取りを検索 2,1', 'u>s s>t t>a'),
 mech=m('高度なイベントセレクターで記録を絞る流れ', 'g users 利用者|GetObject 0,0; p users 開発担当|PutBucketPolicy 0,2; s s3 会員の画像|重要なバケット 2,0; o s3 ほかの 79 個|対象外 2,1; t cloudtrail 組織の証跡|2 種類のイベント 4,1; b s3 バケットの設定|管理イベント 2,2',
   'g>s:1 s>t:2 p>b:3 b>t', '会員の画像を取得する｜利用者が、アプリケーションを通して会員の画像を取得します。','読み取りだけを記録する｜セレクターの条件に一致したバケットの読み取りだけを記録します。料金は記録した件数で決まります。','管理イベントも記録する｜バケットの設定の変更は、これまでどおり既定で記録されます。'),
 code=code('CloudTrail','データイベントを絞る','AWS CLI の put-event-selectors に渡す、高度なイベントセレクターの JSON','json','''
[{
  "Name": "会員の画像の読み取りだけを記録",
  "FieldSelectors": [
    {"Field": "eventCategory", "Equals": ["Data"]},
    {"Field": "resources.type",
     "Equals": ["AWS::S3::Object"]},
    {"Field": "readOnly", "Equals": ["true"]},
    {"Field": "resources.ARN",
     "StartsWith": ["arn:aws:s3:::minato-members/"]}
  ]
}]''', (4,'管理イベントではなく、データイベントを対象にします。'), (7,'書き込みを除き、読み取りだけを記録します。'), (9,'会員の画像のバケットだけに絞り、件数と料金を抑えます。')),
 table=t('CloudTrail のイベントの種類', '種類｜例｜既定の記録', '''管理イベント｜CreateBucket・ConsoleLogin｜記録する
データイベント｜GetObject・Invoke｜記録しない（追加料金）
ネットワークアクティビティ｜VPC エンドポイント経由の呼び出し｜記録しない（追加料金）
Insights イベント｜API の呼び出し数の異常｜記録しない（追加料金）''', 1, 'S3、Lambda、DynamoDB 以外のデータイベントは、高度なイベントセレクターだけで設定できます。eventName や resources.ARN で絞り込むと、必要な記録だけに料金を払えます。'),
 quiz=[q('みなと商店は、1 つの S3 バケットのオブジェクトを誰が取得したかを記録したいと考えています。組織の証跡はすでにあります。最も費用を抑える方法はどれですか。','証跡で、そのバケットのオブジェクトの読み取りだけを対象にしたデータイベントを有効にする','高度なイベントセレクターでバケットと読み取りに絞ると、記録する件数と料金を抑えられます','すべての S3 バケットのデータイベントを有効にする｜要件にない 79 個のバケットの記録にも料金がかかります','管理イベントの読み取りを有効にする｜GetObject はデータイベントのため、管理イベントの設定では記録されません','S3 バケットのバージョニングを有効にする｜オブジェクトの変更の履歴は残りますが、誰が読み取ったかは記録されません'),
  q('みなと商店は、このセレクターを適用しました。CloudTrail に記録される操作はどれですか。','minato-members のオブジェクトに対する GetObject','データイベントで、読み取りで、指定した ARN で始まるという 3 つの条件をすべて満たします','minato-members のオブジェクトに対する PutObject｜書き込みのため、readOnly が true という条件に一致しません','minato-shop のオブジェクトに対する GetObject｜ARN が minato-members で始まらないため、一致しません','minato-members の画像を CloudFront のキャッシュから配信した応答｜S3 にリクエストが届かないため、S3 のデータイベントは発生しません',
   code=code('CloudTrail','','','json','''
{"Field": "eventCategory", "Equals": ["Data"]},
{"Field": "readOnly", "Equals": ["true"]},
{"Field": "resources.ARN",
 "StartsWith": ["arn:aws:s3:::minato-members/"]}'''))])

D.case(5, '', wrong='アカウントごとにログを検索する', right='モニタリングアカウントでログを横断検索する',
 when='アカウント 20・障害の調査 2 時間',
 need='全アカウントのログとメトリクスを、1 つのアカウントで調べたい',
 prob='障害のたびに 20 アカウントにサインインし直し、ログの突き合わせに 2 時間かかる',
 key='「複数アカウントのログを 1 か所で検索・ログは移動しない」→ CloudWatch のクロスアカウントオブザーバビリティ',
 story='API の記録は組織の証跡で集まりました。しかし、アプリケーションのログは各アカウントの CloudWatch Logs にあり、注文の障害を調べるために、担当者は 20 個の画面を開きました。',
 L=f('u users 運用担当|順にサインイン 0,0!; a cloudwatch 注文|アカウント A 1,0; b cloudwatch 在庫|アカウント B 2,0; c cloudwatch 決済|アカウント C 1,1', 'u>a! a>b! u>c!'),
 R=f('a cloudwatch 注文|リンク 0,0; b cloudwatch 在庫|リンク 0,1; m cloudwatch モニタリングアカウント|シンク 1,0; u users 運用担当|1 つの画面 2,0; r cloudwatch 集約|別の場所に複製 1,1', 'a>m b>m m>u m>r'),
 mech=m('モニタリングアカウントのシンクとリンク', 'a cloudwatch 注文|ソースアカウント 0,0; b cloudwatch 在庫|ソースアカウント 0,1; n cloudwatch 新しいアカウント|自動でリンク 0,2; m cloudwatch モニタリングアカウント|シンク 2,1; u users 運用担当|横断で検索 4,0; g cloudwatch 集約用のロググループ|複製を保存 4,2',
   'a>m:1 b>m n>m:2 m>u:3 m>g:4', 'リンクをシンクにつなぐ｜ソースアカウントのリンクが、モニタリングアカウントのシンクにデータを共有します。','組織の全アカウントに広げる｜組織を対象にすると、新しいアカウントも CloudFormation で自動にリンクできます。','モニタリングアカウントで検索する｜モニタリングアカウントから、全アカウントのログとメトリクスを検索し、アラームも作成できます。','保存が必要なログは複製する｜別のアカウントやリージョンに保存したいログは、ログの集約のルールで複製します。'),
 table=t('ログを 1 か所で扱う 2 つの方法', '項目｜クロスアカウントオブザーバビリティ｜ログの集約', '''動作｜元の場所のまま共有する｜新しいログを複製する
範囲｜同じリージョンの中｜別のリージョンにも複製
対象｜ログ・メトリクス・トレース｜ロググループ
設定する場所｜シンクとリンク｜組織の管理者のルール
追加の料金｜ログとメトリクスは不要｜2 つ目以降の複製に必要''', 0, 'ソースアカウントで共有するため、ソース側でログを削除するとモニタリングアカウントからも見えなくなります。ログそのものを別のアカウントに残す要件なら、集約かサブスクリプションフィルターを選びます。'),
 quiz=[q('みなと商店は、同じリージョンにある 20 アカウントのロググループを、複製せずに 1 つのアカウントから検索したいと考えています。どの方法が適切ですか。','モニタリングアカウントにシンクを作成し、各アカウントからリンクする','クロスアカウントオブザーバビリティは、データを元の場所に置いたまま、横断で検索できます','各アカウントのログを、毎日 S3 に書き出してコピーする｜複製になり、書き出しが終わるまで検索できません','各アカウントに同じ名前の IAM ユーザーを作成する｜サインインの切り替えが続き、横断の検索もできません','全アカウントで CloudTrail Lake のイベントデータストアを作成する｜アプリケーションのログの横断検索のための機能ではなく、2026-05-31 以降は新規の受付も終了しています'),
  q('みなと商店は、監査のために、全アカウントのログの複製を大阪リージョンの専用アカウントにも残したいと考えています。どの機能が適切ですか。','CloudWatch Logs の集約のルールで、宛先のアカウントとリージョンに複製する','組織のルールで、新しく取り込まれたログを別のアカウントとリージョンに複製できます','クロスアカウントオブザーバビリティのリンクを大阪に作成する｜リンクは同じリージョンの中で共有する機能で、ログは複製しません','CloudWatch のダッシュボードを大阪に作成する｜表示するだけで、ログは保存されません','ロググループの保持期間を延ばす｜元のアカウントに残る期間が変わるだけで、別の場所には複製されません')])

D.case(6, '', wrong='EC2 にログインしてログを読む', right='EC2 のログをエージェントで収集する',
 when='EC2 120 台・自動で増減',
 need='EC2 の中のアプリケーションと OS のログを、終了した後も調べたい',
 prob='Auto Scaling でインスタンスが終了すると、中のログファイルも失われる',
 key='「EC2 の中のログファイル・メモリの使用率を送信」→ CloudWatch エージェントと、Parameter Store の設定',
 story='モニタリングアカウントからログを横断で調べられるようになりました。ところが、EC2 の中の認証ログは CloudWatch Logs に届いておらず、不正なサインインを調べる前にインスタンスが終了しました。',
 L=f('u users 運用担当|SSH で接続 0,0!; e ec2 EC2|/var/log/secure 1,0!; x asg Auto Scaling|台数を減らす 2,0', 'u>e! x>e', 'インスタンスと一緒にログが消える', '接続のためにポート 22 も開く'),
 R=f('p ssm Parameter Store|設定を保存 0,0; e ec2 EC2|エージェント 1,0; c cloudwatch CloudWatch Logs|終了後も残る 2,0; r iam IAM ロール|送信を許可 1,1', 'p>e e>c r>e'),
 mech=m('SSM でエージェントの設定を配布する構成', 'p ssm Parameter Store|エージェントの設定 0,0; s ssm State Manager|導入と起動 0,1; r iam インスタンスロール|送信の権限 0,2; e ec2 EC2 120 台|CloudWatch エージェント 2,1; v endpoint VPC エンドポイント|プライベートに送信 4,2; c cloudwatch CloudWatch Logs|/minato/os/secure 4,0',
   'p>e:1 s>e:2 r>e:3 e>v e>c:4', '設定の JSON を読み込む｜集めるファイルと送信先を、Parameter Store の JSON に 1 つだけ置きます。','State Manager で導入する｜State Manager の関連付けで、増えたインスタンスにも導入します。','ロールに書き込みを許可する｜インスタンスロールに CloudWatchAgentServerPolicy を付けます。','ログとメトリクスを送信する｜ログは数秒ごとに送信され、インスタンスが終了しても残ります。'),
 code=code('CloudWatch エージェント','エージェントの設定','Parameter Store に保存する、認証ログを CloudWatch Logs に送信する設定の JSON','json','''
{
  "logs": {"logs_collected": {"files": {
    "collect_list": [{
      "file_path": "/var/log/secure",
      "log_group_name": "/minato/os/secure",
      "log_stream_name": "{instance_id}",
      "retention_in_days": 90
    }]
  }}},
  "metrics": {"metrics_collected": {
    "mem": {"measurement": ["mem_used_percent"]}
  }}
}''', (4,'送信するファイルのパスです。ワイルドカードも使えます。'), (6,'インスタンスごとにログストリームを分けます。'), (7,'保持期間です。logs:PutRetentionPolicy の権限が必要です。'), (11,'EC2 の標準のメトリクスにはない、メモリの使用率を送信します。')),
 table=t('EC2 のログとメトリクスを集める方法', '項目｜方法', '''CPU・ネットワークの使用率｜標準のメトリクス（エージェント不要）
メモリ・ディスクの使用率｜CloudWatch エージェント
OS とアプリケーションのログ｜CloudWatch エージェント
多数の台数の設定の統一｜Parameter Store と State Manager
古い CloudWatch Logs エージェント｜統合された CloudWatch エージェントに移行''', 2, '試験ガイドの「CloudWatch Logs エージェント」は古い名前のソフトウェアで、いまはメトリクスとログの両方を送信する CloudWatch エージェントの使用が推奨されます。権限は CloudWatchAgentServerPolicy に含まれます。'),
 quiz=[q('みなと商店は、Auto Scaling グループの EC2 の OS のログを、インスタンスの終了後も検索したいと考えています。設定は全台で同じにします。どの方法が適切ですか。','CloudWatch エージェントの設定を Parameter Store に保存し、全台のエージェントで読み込む','ログは CloudWatch Logs に送信されて残り、設定も 1 か所で管理できます','終了の前に、担当者が SSH で接続してログをコピーする｜自動で終了するため間に合わず、手作業も続きます','EC2 の詳細モニタリングを有効にする｜メトリクスの間隔が 1 分になるだけで、OS のログは送信されません','VPC フローログを有効にする｜通信の記録だけで、OS の認証ログの内容は含まれません'),
  q('みなと商店は、EC2 のメモリの使用率でアラームを作成したいと考えていますが、CloudWatch にメトリクスがありません。何が必要ですか。','CloudWatch エージェントをインストールし、mem のメトリクスを設定する','メモリは OS の中の値のため、エージェントで送信する必要があります','EC2 の詳細モニタリングを有効にする｜標準のメトリクスの間隔が短くなりますが、メモリの項目は増えません','AWS Config の記録を有効にする｜リソースの設定の履歴で、メモリの使用率は記録しません','インスタンスタイプを変更する｜どのタイプでも、メモリの使用率は標準のメトリクスに含まれません')])

D.case(7, '', wrong='管理者がログを削除できる', right='S3 Object Lock でログを保護する',
 when='年 1 回の外部監査',
 need='記録を 1 年間、管理者でも変更や削除ができない状態で残したい',
 prob='ログのバケットの管理者が、オブジェクトの削除と上書きをできてしまう',
 key='「誰も・ルートユーザーも削除できない」→ S3 Object Lock のコンプライアンスモード',
 story='全アカウントの記録が集まりました。監査人からは「このログが変更されていないと、どう証明しますか」と質問され、バケットの管理者が削除できる状態だと分かりました。',
 L=f('t cloudtrail 組織の証跡|記録 0,0; s s3 ログのバケット|上書きできる 1,0!; a users 管理者|削除できる 2,0!', 't>s a>s!', '不正な操作の記録も消せる'),
 R=f('t cloudtrail 組織の証跡|ダイジェスト 0,0; s s3 ログのバケット|Object Lock 1,0; a users 管理者|削除は拒否 2,0; k kms KMS キー|読む人を分ける 1,1; v sdk ログの検証|変更を検出 0,1', 't>s a>s=拒否! k>s t>v'),
 mech=m('ログの改ざんを防止し、整合性を検証する構成', 't cloudtrail 組織の証跡|ログファイルの検証 0,0; l s3 ログファイル|1 年間ロック 2,0; d s3 ダイジェスト|1 時間ごと 2,2; a users 管理者|DeleteObject 4,0; v users 監査人|validate-logs 4,2',
   't>l:1 t>d:2 a>l:3! v>d:4', '保持期間を付けて保存する｜バケットの既定の保持期間で、保存したログを 1 年間変更できない状態にします。','署名付きのダイジェストを残す｜CloudTrail が、1 時間ごとにハッシュ値と署名のダイジェストを保存します。','ルートユーザーによる削除も拒否する｜コンプライアンスモードでは、ルートユーザーも期間中は削除できません。','validate-logs で検証する｜監査人は CLI の validate-logs で、変更と欠落がないことを確認します。'),
 table=t('S3 Object Lock の選び方', '項目｜効果', '''ガバナンスモード｜特別な権限があれば解除できる
コンプライアンスモード｜ルートユーザーも期間中は解除できない
リーガルホールド｜期間を決めず、解除するまで保持する
バージョニング｜Object Lock の前提
ログファイルの検証｜変更や削除を検出する（防止はしない）''', 1, 'Object Lock は変更を「防ぐ」設定、ログファイルの検証は変更を「検出する」機能です。監査では両方を組み合わせます。検証は、有効にしただけでは実行されず、validate-logs で確認します。'),
 quiz=[q('みなと商店は、CloudTrail のログを 1 年間、ルートユーザーも含めて誰も削除できない状態で保存する必要があります。どの設定を使用すべきですか。','S3 Object Lock のコンプライアンスモードで、保持期間を 1 年にする','期間中は、どのユーザーもオブジェクトのバージョンを削除できず、期間も短くできません','S3 Object Lock のガバナンスモードで、保持期間を 1 年にする｜s3:BypassGovernanceRetention の権限を持つ利用者は解除できます','S3 バージョニングだけを有効にする｜以前のバージョンは残りますが、権限があればバージョンも削除できます','CloudTrail のログファイルの検証を有効にする｜変更や削除を後から検出できますが、削除そのものは防げません'),
  q('監査人は、みなと商店の CloudTrail のログが、保存した後に変更されていないことを確認したいと考えています。証跡ではログファイルの検証が有効です。次に何をすべきですか。','AWS CLI の aws cloudtrail validate-logs を、期間を指定して実行する','ダイジェストの署名とハッシュ値をログファイルと比べ、変更・削除・欠落を報告します','何もしない。検証が有効なら、変更されたログは自動で復元される｜検証は検出のための機能で、ログを復元しません','S3 バケットの最終更新日時を目で確認する｜日時だけでは、内容が元のままであることを証明できません','GuardDuty の検出結果がないことを確認する｜脅威の検出のサービスで、ログファイルの変更は検証しません')])

D.case(8, '', wrong='SIEM に全バケットの読み取りを許可', right='SIEM に必要なログだけを共有する',
 when='社外の監視センターと連携',
 need='社外の SIEM に、必要なログだけを、安全に渡したい',
 prob='監視センターに長期のアクセスキーを渡し、すべてのログのバケットを読み取れる',
 key='「第三者の製品に、長期の認証情報なしでログを渡す」→ Security Lake のサブスクライバーと外部 ID',
 story='ログは改ざんできない形で残りました。社外の監視センターには、急いで IAM ユーザーのアクセスキーを渡していましたが、キーは 1 年間更新されず、範囲も全バケットでした。',
 L=f('b s3 ログのバケット|すべて 0,0; k iam IAM ユーザー|長期のキー 1,0!; x onprem 監視センター|SIEM 2,0!', 'b>k! k>x!', '必要のないログまで読める', 'キーが漏れても気付けない'),
 R=f('b s3 Security Lake|OCSF 0,0; s role サブスクライバー|ソースを限定 1,0; x onprem 監視センター|SIEM 2,0; q sqs SQS|新着を通知 1,1', 'b>s s>x b>q q>x'),
 mech=m('社外の SIEM に Security Lake のデータを渡す構成', 'c cloudtrail CloudTrail|AWS のソース 0,0; v vpcsvc VPC フローログ|AWS のソース 0,1; p onprem 社外のファイアウォール|カスタムソース 0,2; l s3 Security Lake|OCSF・Parquet 2,1; r role IAM ロール|外部 ID つき 4,0; q sqs SQS・HTTPS|新着の通知 4,1; x onprem 監視センター|SIEM 4,2',
   'c>l:1 v>l p>l:2 l>r:3 l>q:4 q>x', 'AWS のログを OCSF に変換する｜対応する AWS のログは、自動で OCSF と Parquet に変換して保存します。','社外の製品のログを追加する｜カスタムソースとして、OCSF と Parquet の形式で書き込みます。','読めるソースを限定する｜サブスクライバーごとに、読めるソースと、引き受けるロールの外部 ID を設定します。','新しいログを通知する｜新しいオブジェクトを SQS か HTTPS のエンドポイントに通知します。'),
 table=t('社外のツールにログを渡す方法', '要件｜方法', '''OCSF のログを S3 から取り込む｜Security Lake のデータアクセス
SQL で検索してもらう｜Security Lake のクエリアクセス
CloudWatch Logs をすぐに転送する｜サブスクリプションフィルターと Firehose
検出結果を送る｜Security Hub CSPM の統合・EventBridge
S3 の証跡を直接読む｜外部 ID つきの IAM ロール''', 0, 'Splunk や Datadog などへほぼリアルタイムに送信するなら、CloudWatch Logs のサブスクリプションフィルターから Firehose に渡し、失敗したデータを S3 に残します。長期のアクセスキーは渡しません。'),
 quiz=[q('みなと商店は、Security Lake の CloudTrail のデータだけを、社外の SIEM に取り込んでもらいたいと考えています。最も安全な方法はどれですか。','データアクセスのサブスクライバーを作成し、ソースを CloudTrail に限定して、外部 ID を設定する','必要なソースだけを、一時的な認証情報で読み取れるようになります','IAM ユーザーを作成し、アクセスキーをメールで渡す｜長期の認証情報が残り、漏えいしたときの影響も大きくなります','S3 バケットを公開し、URL を伝える｜誰でもログを読み取れる状態になります','管理アカウントのルートユーザーを共有する｜すべての操作ができる認証情報を、社外に渡すことになります'),
  q('みなと商店は、CloudWatch Logs のアプリケーションログを、社外の SIEM の HTTPS エンドポイントに、ほぼリアルタイムで送信したいと考えています。サーバーは管理しません。どの構成が適切ですか。','サブスクリプションフィルターから Amazon Data Firehose に送信し、HTTP エンドポイントを宛先にする','ログが届くたびに転送され、失敗したデータは S3 に保存できます','毎日 CloudWatch Logs を S3 に書き出し、SIEM から読み取る｜1 日ごとの処理になり、ほぼリアルタイムの要件を満たしません','EC2 にスクリプトを置き、GetLogEvents を繰り返す｜サーバーの保守が必要になり、取りこぼしの対策も自分で行います','CloudWatch のダッシュボードを SIEM の担当者と共有する｜画面で見られるだけで、ログのデータは送信されません')])

D.case(9, '', wrong='ログを 1 行ずつ画面で読む', right='CloudWatch Logs Insights で集計',
 when='夜間に認証エラー 4,000 件',
 need='どの送信元が認証に失敗しているかを、数分で知りたい',
 prob='CloudWatch Logs の画面でログを 1 行ずつ読み、原因の特定に半日かかる',
 key='「CloudWatch Logs を対話的に検索・集計・可視化」→ CloudWatch Logs Insights',
 story='社外との連携もできました。その夜、会員 API の認証エラーが 4,000 件起き、担当者はログストリームを順に開いて読み始めましたが、朝になっても送信元が分かりませんでした。',
 L=f('a apigw 会員 API|4,000 件のエラー 0,0; c cloudwatch ログストリーム|60 本 1,0; u users 担当者|目で確認 2,0!', 'a>c c>u!', '原因の特定に半日かかる'),
 R=f('a apigw 会員 API|4,000 件のエラー 0,0; c cloudwatch Logs Insights|集計のクエリ 1,0; u users 担当者|上位の送信元 2,0; d cloudwatch ダッシュボード|クエリを保存 1,1; w waf AWS WAF|送信元をブロック 2,1', 'a>c c>u c>d u>w'),
 mech=m('Logs Insights のクエリの処理の順番', 'g cloudwatch ロググループ|複数を選択 0,0; i cloudwatch Logs Insights|時間を指定 2,0; f cloudwatch filter|401 だけ 4,0; s cloudwatch stats|送信元ごとに集計 4,2; u users 担当者|上位 10 件 2,2; w waf AWS WAF|ブロック 0,2',
   'g>i:1 i>f:2 f>s:3 s>u:4 u>w', 'ロググループと時間を選ぶ｜ロググループと時間を選びます。料金は、読み取ったデータの量で決まります。','filter で 401 だけに絞る｜filter で状態コード 401 の行だけにします。','stats で IP ごとに数える｜stats で送信元 IP ごとの件数を数えます。','送信元を WAF でブロックする｜件数の多い送信元を確認し、AWS WAF のルールでブロックします。'),
 code=code('Logs Insights','失敗の多い送信元を調べる','CloudWatch Logs Insights で実行する、認証に失敗した送信元の上位 10 件を求めるクエリ','sql','''
fields @timestamp, ip, status, path
| filter status = 401
| stats count(*) as failures,
        count_distinct(path) as paths
  by ip
| sort failures desc
| limit 10''', (2,'認証に失敗した応答だけに絞ります。'), (3,'送信元ごとの失敗の数を数えます。'), (6,'失敗の多い順に並べます。')),
 table=t('ログを調べる方法を選ぶ', '方法｜向いている場面', '''Logs Insights｜CloudWatch Logs のログを対話的に集計する
ライブテール｜いま届くログをその場で見る
メトリクスフィルター｜決めた条件を数え続けて通知する
Athena｜S3 のログを SQL で検索する
OpenSearch Service｜全文検索と関連付けを続けて行う''', 0, 'Logs Insights は JSON の項目を自動で見つけるため、parse を使わずに検索できます。JSON でないログは、parse で項目を取り出します。VPC フローログ、Route 53、CloudTrail の項目も自動で認識します。'),
 quiz=[q('みなと商店は、CloudWatch Logs にある過去 3 時間のログから、エラーの多い送信元 IP の上位 10 件をすぐに調べたいと考えています。最も手間の少ない方法はどれですか。','CloudWatch Logs Insights で、filter と stats のクエリを実行する','ログを移動せずに、数分で絞り込みと集計ができます','ログを S3 に書き出し、Glue のクローラーと Athena で検索する｜書き出しと表の作成が必要で、すぐに調べる要件に合いません','メトリクスフィルターを作成する｜作成した後に届くログだけが対象で、過去 3 時間のログは数えません','OpenSearch Service のドメインを作成し、ログを取り込む｜ドメインの作成と取り込みの設定が必要で、1 回の調査には手間がかかります'),
  q('次の Logs Insights のクエリの結果として、正しいものはどれですか。','401 の応答が多い IP アドレスの、上位 10 件と件数','filter で 401 に絞り、ip ごとに数えて、多い順に 10 件を表示します','すべての応答の件数の合計｜filter で 401 だけに絞られ、ip ごとに分けて集計されます','401 の応答が古い順の 10 件のログ｜stats で集計しているため、1 行ごとのログは表示されません','401 を返した API のパスの一覧｜パスでは集計しておらず、結果にも含まれません',
   code=code('','','','sql','''
filter status = 401
| stats count(*) as failures by ip
| sort failures desc
| limit 10'''))])

D.case(10, '', wrong='毎回、全期間のログを読む', right='Athena のパーティション射影を使う',
 when='証跡 3 年分・12 TB',
 need='S3 の長期のログを、必要な日だけ読み取って SQL で調べたい',
 prob='Athena のクエリが毎回 12 TB を読み取り、1 回の調査に 60 ドルかかる',
 key='「S3 のログを SQL で・パーティションの追加を自動に」→ Athena のパーティション射影',
 story='直近のログは Logs Insights で調べられます。監査人の依頼で 1 年前の操作を調べるため、S3 の証跡を Athena で検索すると、日付で絞ったのに 3 年分のすべてを読み取りました。',
 L=f('s s3 証跡 3 年分|12 TB 0,0; a athena Athena|全件を読み取り 1,0!; u users 担当者|1 回 60 ドル 2,0!', 's>a! a>u!', '日付の条件があっても読む量は同じ'),
 R=f('s s3 証跡 3 年分|日付のパス 0,0; a athena Athena|1 日分を読み取り 1,0; u users 担当者|数秒で結果 2,0; g gluecatalog 表の設定|射影 1,1', 's>a a>u g>a'),
 mech=m('CloudTrail のログを Athena で検索する構成', 't cloudtrail 組織の証跡|毎日保存 0,0; s s3 ログアーカイブ|…/2026/12/21/ 2,0; g gluecatalog 表の設定|射影の範囲 2,2; a athena Athena|1 日分だけ 4,0; u users 担当者|SQL を実行 4,2',
   't>s:1 g>s:2 u>a:3 s>a:4', '年月日のパスに保存する｜CloudTrail は、アカウント・リージョン・年月日のパスに保存します。','日付の範囲を表に設定する｜表の設定に、日付の範囲とパスの形を書きます。新しい日の追加は不要です。','WHERE で日付を絞る｜SQL の WHERE に timestamp の条件を書きます。','一致した日だけを読む｜一致する日のオブジェクトだけを読み取るため、料金と時間が減ります。'),
 code=code('Athena','パーティション射影の設定','Athena の CREATE TABLE の最後に書く、CloudTrail のログの日付を自動で計算させる設定','sql','''
PARTITIONED BY (`timestamp` string)
LOCATION 's3://minato-logs/AWSLogs/…/'
TBLPROPERTIES (
 'projection.enabled'='true',
 'projection.timestamp.type'='date',
 'projection.timestamp.format'='yyyy/MM/dd',
 'projection.timestamp.range'='2024/01/01,NOW',
 'storage.location.template'=
   's3://minato-logs/AWSLogs/…/${timestamp}'
)''', (4,'射影を有効にし、パーティションの一覧の登録を不要にします。'), (7,'開始日から今日までを範囲にし、新しい日も自動で含めます。'), (9,'日付を入れると、読み取る S3 のパスになります。')),
 table=t('Athena で読み取る量を減らす', '方法｜効果', '''パーティション｜WHERE の日付に合うパスだけを読む
パーティション射影｜パーティションの追加の作業が不要になる
Parquet などの列形式｜必要な列だけを読む
ワークグループの上限｜1 回のクエリで読む量を制限する
結果の暗号化｜検索結果の S3 を保護する''', 1, 'Athena の料金は、読み取ったデータの量で決まります。CloudTrail のコンソールからも表を作成できますが、その表はパーティションがないため、大量のログでは射影を使った表を自分で作成します。'),
 quiz=[q('みなと商店の S3 には、日付のパスで CloudTrail のログが毎日追加されます。Athena で日付を指定して検索し、パーティションの追加の作業もなくしたいと考えています。どの方法が適切ですか。','表にパーティション射影を設定する','日付の範囲とパスの形から場所を計算するため、パーティションの登録が不要です','毎日 ALTER TABLE ADD PARTITION を手動で実行する｜検索の量は減りますが、追加の作業が毎日必要です','表を作り直し、LIMIT 10 を付けて検索する｜LIMIT は結果の行を減らすだけで、読み取る量は減らないことがあります','ログを 1 つの大きな JSON ファイルにまとめる｜日付で読む場所を絞れなくなり、読み取る量が増えます'),
  q('みなと商店の担当者は、パーティション射影の表で次の検索をしましたが、12 TB を読み取りました。原因はどれですか。','WHERE に、パーティションの列 timestamp の条件がない','射影は、パーティションの列の条件があるときに、読む場所を絞ります','eventname の値を大文字で書いていない｜値が違うと結果が変わりますが、読み取る量は変わりません','LIMIT を付けていない｜LIMIT を付けても、パーティションが絞られるわけではありません','S3 バケットが暗号化されている｜暗号化は、読み取るオブジェクトの範囲に影響しません',
   code=code('','','','sql','''
SELECT useridentity.arn, eventtime
FROM cloudtrail_logs
WHERE eventname = 'DeleteTrail' '''))])

D.case(11, '', wrong='検出結果を 1 件ずつ開く', right='インサイトで検出結果を集計する',
 when='検出結果 3,000 件',
 need='検出結果が集中しているリソースを見つけ、先に対応したい',
 prob='3,000 件の検出結果を新しい順に開き、同じインスタンスの問題だと気付けない',
 key='「検出結果をリソースやアカウントごとに集計」→ Security Hub CSPM のインサイト',
 story='ログの検索はできるようになりました。一方で、Security Hub CSPM の検出結果は 3,000 件あり、担当者が新しい順に開いていたため、1 台の EC2 に 40 件が集中していることに気付きませんでした。',
 L=f('h securityhub 検出結果|3,000 件 0,0; u users 担当者|新しい順に開く 1,0!; e ec2 EC2|40 件が集中 2,0!', 'h>u! u>e!', '同じ原因の結果を別々に対応する'),
 R=f('h securityhub 検出結果|3,000 件 0,0; i securityhub インサイト|リソース別 1,0; e ec2 EC2|最初に対応 2,0; d detective Detective|関係を調査 1,1', 'h>i i>e i>d'),
 mech=m('インサイトから Detective で調査する流れ', 'g guardduty GuardDuty|脅威 0,0; n inspector Inspector|脆弱性 0,1; c config 設定の評価|コントロール 0,2; h securityhub Security Hub CSPM|インサイト 2,1; e ec2 EC2 1 台|40 件 4,0; d detective Detective|時系列の関係 4,2',
   'g>h:1 n>h c>h h>e:2 h>d:3 d>e:4', '検出結果を同じ形式で受け取る｜各サービスの検出結果を、同じ形式で受け取ります。','リソースごとに件数を数える｜インサイトは、リソースなどの項目ごとに件数を集計し、多い順に表示します。','Detective で原因を調べる｜Detective で、同じ時間帯のサインインと通信の関係を確認します。','件数の多い EC2 から対応する｜脆弱性と不審な通信が重なるインスタンスから対応します。'),
 table=t('検出結果とログを分析する機能', '目的｜使う機能', '''検出結果が集中するリソースを探す｜Security Hub CSPM のインサイト
複数の検出結果から攻撃の経路を知る｜Security Hub の露出
原因と影響の範囲を時系列で調べる｜Amazon Detective
検出結果を SQL で長期に検索する｜S3 に出力して Athena
API の呼び出し数の異常に気付く｜CloudTrail Insights''', 0, 'マネージドインサイトは AWS が用意したもので、変更できません。「本番アカウントで重大度 High 以上をリソース ID ごとに」のように独自の条件を付けるには、カスタムインサイトを作成します。'),
 quiz=[q('みなと商店は、Security Hub CSPM の検出結果のうち、本番アカウントで最も件数の多いリソースを、いつでも一覧で確認したいと考えています。どの機能を使用すべきですか。','リソース ID でグループ化したカスタムインサイトを作成する','条件に合う検出結果を項目ごとに集計し、多い順に表示できます','自動化ルールを作成する｜検出結果の項目を更新する機能で、件数の集計は表示しません','GuardDuty の抑制ルールを作成する｜検出結果をアーカイブする機能で、集計はしません','AWS Config のアグリゲータを作成する｜設定と評価の結果を集める機能で、検出結果の件数は集計しません'),
  q('みなと商店の担当者は、1 台の EC2 への不審なサインインについて、前後の API の呼び出しと通信の関係を時系列で調べたいと考えています。どのサービスが適切ですか。','Amazon Detective','CloudTrail、VPC フローログ、GuardDuty の検出結果から関係のグラフを自動で作成し、時系列で調査できます','Amazon Inspector｜脆弱性を調べるサービスで、サインインの前後の動作は表示しません','AWS Trusted Advisor｜ベストプラクティスのチェックを行うサービスで、個別の調査には使いません','Amazon Macie｜S3 の機密データを検出するサービスで、EC2 の動作は調べません')])

D.case(12, '', wrong='形式の違うログをそのまま保存する', right='Lambda でログを正規化して保存',
 when='自社アプリ 6 種類のログ',
 need='アプリケーションごとに違う形式を、保存する前に同じ項目名にそろえたい',
 prob='日時と利用者の項目名がアプリごとに違い、個人情報もそのまま保存されている',
 key='「取り込みの途中で、ログを変換・マスク」→ Firehose のデータ変換（Lambda 関数）',
 story='AWS のログは Security Lake で形式がそろいます。しかし、自社の 6 種類のアプリケーションは、同じ利用者を user、uid、member と別の名前で記録し、メールアドレスもそのまま残していました。',
 L=f('a ecs 注文アプリ|user 0,0; b ecs 会員アプリ|uid 0,1; s s3 S3|項目名がばらばら 1,0!; u users 担当者|横断で検索できない 2,0!', 'a>s b>s s>u!'),
 R=f('a ecs 注文アプリ|user 0,0; b ecs 会員アプリ|uid 0,1; f firehose Firehose|まとめて処理 1,0; l lambda Lambda|変換とマスク 1,1; s s3 S3|同じ項目名 2,0', 'a>f b>f f>s l>f'),
 mech=m('Data Firehose と Lambda でログを変換する構成', 'c cloudwatch CloudWatch Logs|サブスクリプション 0,0; f firehose Firehose|バッファ 2,0; l lambda Lambda 関数|変換とマスク 2,2; s s3 S3|user_id にそろえる 4,0; e s3 エラーのプレフィックス|変換の失敗 4,2',
   'c>f:1 f>l:2 f>s:3 l>e:4 ', '圧縮されたログを受け取る｜サブスクリプションフィルターが、gzip で圧縮したログを Firehose に送信します。','項目名をそろえ、個人情報をマスクする｜関数がまとめて受け取り、項目名をそろえ、メールアドレスをマスクします。','変換したログを S3 に保存する｜結果が Ok のレコードを、Parquet などの形式で S3 に保存します。','変換の失敗も S3 に残す｜変換できなかったレコードは、別のプレフィックスに保存して後で調べます。'),
 code=code('Lambda','ログを変換する関数','Firehose から呼び出される Lambda 関数（Python）の、レコードを変換して返す部分','text','''
def handler(event, context):
    out = []
    for r in event["records"]:
        log = json.loads(base64.b64decode(r["data"]))
        log["user_id"] = log.pop("uid")
        log["email"] = "***"
        out.append({
            "recordId": r["recordId"],
            "result": "Ok",
            "data": encode(log)})
    return {"records": out}''', (5,'アプリごとに違う項目名を user_id にそろえます。'), (6,'メールアドレスを、保存する前にマスクします。'), (8,'受け取った recordId をそのまま返します。違うと失敗になります。'), (9,'Ok・Dropped・ProcessingFailed のどれかを返します。')),
 table=t('ログを正規化・解析する場所', '場所｜向いている場面', '''CloudWatch Logs の変換｜取り込むときに JSON などへそろえる
Firehose と Lambda 関数｜独自の形式の変換・マスク・除外
Security Lake｜対応する AWS のログを OCSF にする
Glue の ETL ジョブ｜S3 にためた大量のログをまとめて変換
Logs Insights の parse｜検索するときだけ項目を取り出す''', 1, 'Firehose に返す各レコードには recordId、result、data が必要です。どれかが欠けると変換の失敗として扱われます。個人情報は、保存した後ではなく、保存する前に除きます。'),
 quiz=[q('みなと商店は、ログを S3 に保存する前に、独自の形式の項目名をそろえ、メールアドレスをマスクしたいと考えています。サーバーは管理しません。どの方法が適切ですか。','Firehose のデータ変換を有効にし、Lambda 関数で変換する','配信の途中で各レコードを変換し、変換した結果だけを S3 に保存できます','S3 に保存した後、Macie で個人情報を検出する｜保存した後の検出で、マスクも項目名の変換も行いません','S3 バケットのデフォルトの暗号化を有効にする｜保存するデータは保護されますが、内容は変換されません','CloudWatch のメトリクスフィルターを作成する｜ログの件数を数える機能で、ログの内容は変更しません'),
  q('みなと商店の Firehose で、Lambda 関数は正常に終了していますが、すべてのレコードが変換の失敗として扱われます。関数は次の値を返しています。原因はどれですか。','受け取った recordId を返していない','Firehose は recordId で元のレコードと対応させるため、欠けると変換の失敗として扱います','result は小文字の ok にする必要がある｜正しい値は Ok で、この値は合っています','data は base64 にせずに返す必要がある｜変換したデータは base64 にして返す必要があり、この点は合っています','Lambda 関数に S3 への書き込みの権限がない｜S3 に書き込むのは Firehose で、関数の権限は関係ありません',
   code=code('','','','json','''
{"records": [
  {"result": "Ok", "data": "eyJ1c2VyX2lkIjoiNDIi..."}
]}'''))])

D.case(13, '', wrong='3 つのログを別々に検索する', right='OpenSearch の相関ルールを使う',
 when='夜間の攻撃を 3 つのログで調査',
 need='複数のログにまたがる攻撃の流れを、継続して検出したい',
 prob='WAF、OS、CloudTrail のログを別々に検索し、同じ攻撃だと分かるまで 1 日かかる',
 key='「全文検索・Sigma ルール・ログの関連付け」→ OpenSearch Service のセキュリティ分析',
 story='ログの項目名はそろいました。攻撃者は、WAF で止められた後、別の経路でサーバーに入り、API を呼び出していました。3 つのログを別々に調べたため、流れが分かったのは翌日でした。',
 L=f('w waf WAF のログ|検索 1 0,0; o ec2 OS のログ|検索 2 1,0; c cloudtrail CloudTrail|検索 3 2,0; u users 担当者|手作業で照合 1,1!', 'w>u! o>u! c>u!'),
 R=f('w waf WAF のログ|送信元 IP 0,0; c cloudtrail CloudTrail|同じ IP 0,1; o opensearch OpenSearch|検出器 1,0; u users 担当者|1 つの流れで見る 2,0; s sns 通知|アラート 2,1', 'w>o c>o o>u o>s'),
 mech=m('検出器と相関ルールでログを関連付ける流れ', 'w waf WAF|送信元 IP 0,0; e ec2 OS の認証|サインイン 0,1; c cloudtrail CloudTrail|API 0,2; o opensearch OpenSearch|検出器とルール 2,1; r opensearch 相関ルール|同じ IP を関連付け 4,1; s sns 通知|アラート 4,0; u users 担当者|グラフで確認 4,2',
   'w>o:1 e>o c>o o>r:2 r>s:3 r>u:4', 'ログをインデックスに取り込む｜OpenSearch Ingestion などで、ログの種類ごとのインデックスに保存します。','Sigma ルールで評価する｜検出器が、Sigma 形式のルールで一定の間隔ごとにログを調べます。','重大な検出結果をアラートにする｜一致した検出結果のうち、重大なものをアラートとして通知します。','同じ送信元の検出結果を関連付ける｜相関ルールで、送信元 IP などが同じ検出結果を 1 つの流れとして表示します。'),
 table=t('ログの分析基盤を選ぶ', 'サービス｜向いている場面', '''OpenSearch Service｜全文検索・ルールでの検出・関連付けを継続して行う
Athena｜S3 のログを、必要なときだけ SQL で検索する
Logs Insights｜CloudWatch Logs のログをすぐに調べる
Detective｜準備なしで、AWS のログの関係を調べる
Managed Grafana｜複数のデータソースを 1 つの画面で見る''', 0, 'セキュリティ分析は OpenSearch 2.5 以降で使えます。きめ細かなアクセスコントロールを使う既存のドメインでは、security_analytics_manager のロールに利用者を割り当てます。'),
 quiz=[q('みなと商店は、WAF、OS、CloudTrail のログを続けて取り込み、公開されている Sigma ルールで脅威を検出し、関連する結果を結び付けたいと考えています。どのサービスを使用すべきですか。','Amazon OpenSearch Service のセキュリティ分析','検出器が Sigma ルールでログを評価し、複数のログの検出結果を関連付けられます','Amazon Athena｜必要なときに SQL で検索するサービスで、ルールによる継続的な検出はしません','Amazon Inspector｜脆弱性を調べるサービスで、WAF や OS のログは分析しません','AWS CloudTrail のイベント履歴｜管理イベントだけを表示する機能で、WAF や OS のログは含みません'),
  q('みなと商店は、既存の OpenSearch Service のドメインでセキュリティ分析を使い始めましたが、管理者でない担当者が検出器を作成できません。ドメインでは、きめ細かなアクセスコントロールが有効です。どうすべきですか。','担当者を security_analytics_manager のロールに割り当てる','既存のドメインでは、このロールを作成して利用者を割り当てる必要があります','ドメインのインスタンスを増やす｜処理の性能は上がりますが、操作の権限は変わりません','検出器の間隔を長くする｜検出の頻度が変わるだけで、作成の権限の問題は解決しません','担当者にルートユーザーでサインインしてもらう｜ルートユーザーの日常的な利用は避けるべきで、最小権限にもなりません')])

D.case(14, '', wrong='3 つのツールを切り替えて見る', right='Managed Grafana で一元表示する',
 when='夜勤の担当者 3 人',
 need='CloudWatch、OpenSearch、Athena の結果を、社員の ID で 1 つの画面から見たい',
 prob='夜勤の担当者が 3 つのツールを切り替え、AWS コンソールの広い権限も持っている',
 key='「複数のデータソースを 1 つのダッシュボードに・SSO で利用」→ Amazon Managed Grafana',
 story='分析の基盤はそろいましたが、夜勤の担当者は CloudWatch、OpenSearch、Athena の画面を切り替えています。画面を見るためだけに、AWS コンソールの権限も渡していました。',
 L=f('u users 夜勤 3 人|コンソールの権限 0,0!; c cloudwatch CloudWatch|画面 1 1,0; o opensearch OpenSearch|画面 2 2,0; a athena Athena|画面 3 1,1', 'u>c! c>o! u>a!'),
 R=f('u users 夜勤 3 人|閲覧だけ 0,0; g cloudwatch Managed Grafana|1 つの画面 1,0; c cloudwatch CloudWatch|メトリクス 2,0; o opensearch OpenSearch|検出結果 2,1; i idc Identity Center|社員の ID 0,1', 'u>g g>c g>o i>g'),
 mech=m('Grafana のデータソースと認証の構成', 'u users 夜勤の担当者|Viewer 0,0; i idc IAM Identity Center|サインイン 0,2; g cloudwatch ワークスペース|Managed Grafana 2,1; c cloudwatch CloudWatch|メトリクスとログ 4,0; o opensearch OpenSearch|検出結果 4,1; a athena Athena|S3 のログ 4,2',
   'u>g:1 i>g:2 g>c:3 g>o g>a:4', '画面を開く｜担当者は、AWS コンソールを使わずにワークスペースの URL を開きます。','認証する｜IAM Identity Center か SAML 2.0 の ID で認証し、Viewer などの役割を割り当てます。','読み取る｜ワークスペースの IAM ロールが、データソースの読み取りだけを行います。','重ねて見る｜同じ時間軸で、メトリクスと検出結果とログを並べて比べます。'),
 table=t('ダッシュボードを選ぶ', 'サービス｜向いている場面', '''CloudWatch ダッシュボード｜CloudWatch のデータを AWS の中で見る
Managed Grafana｜複数のデータソースと、AWS の外の担当者
OpenSearch Dashboards｜OpenSearch のデータを検索して見る
Amazon Quick Sight｜経営向けの集計とレポート
Security Hub CSPM の概要｜セキュリティのスコアと検出結果を見る''', 1, 'Managed Grafana の認証は IAM Identity Center か SAML 2.0 です。利用者ごとに Admin・Editor・Viewer の役割を割り当てます。IAM ユーザーを作成する必要はありません。'),
 quiz=[q('みなと商店は、CloudWatch、OpenSearch Service、社外の監視ツールのデータを 1 つのダッシュボードで表示し、AWS コンソールの権限を持たない担当者にも見せたいと考えています。どのサービスが適切ですか。','Amazon Managed Grafana','複数のデータソースに対応し、IAM Identity Center か SAML の ID だけで利用できます','CloudWatch ダッシュボード｜CloudWatch のデータが中心で、社外の監視ツールのデータを並べて表示する用途には向きません','AWS Config のダッシュボード｜リソースの設定と準拠の状況を表示する画面で、メトリクスやログは表示しません','Amazon Detective｜セキュリティの調査のためのサービスで、独自のダッシュボードは作成できません'),
  q('みなと商店は、Managed Grafana のワークスペースで Athena のデータを表示しようとしましたが、アクセスが拒否されます。担当者のサインインは成功しています。最初に確認すべきことはどれですか。','ワークスペースの IAM ロールに、Athena と結果の S3 バケットを読み取る権限があるか','データソースの読み取りは、担当者ではなくワークスペースのロールで行われます','担当者に AdministratorAccess が付いているか｜担当者の IAM の権限は、データソースの読み取りに使われません','担当者の役割が Admin になっているか｜Grafana の中の操作の権限で、AWS のデータの読み取りの許可とは別です','CloudTrail の証跡が有効か｜操作の記録の設定で、Athena の読み取りの許可とは関係ありません')])

D.case(15, '', wrong='フローログを既定の形式で記録する', right='フローログに pkt-srcaddr を加える',
 when='NAT 経由で不審な送信',
 need='NAT ゲートウェイを通った通信の、送信元のサーバーを知りたい',
 prob='フローログには NAT ゲートウェイの IP しかなく、送信した EC2 が分からない',
 key='「中継の前の、本当の送信元 IP」→ フローログの pkt-srcaddr と pkt-dstaddr',
 story='画面が 1 つになり、不審な外部への送信に気付けるようになりました。ところが、VPC フローログの既定の形式では、NAT ゲートウェイの IP だけが表示され、送信した EC2 を特定できませんでした。',
 L=f('e ec2 EC2|送信元は不明 0,0!; n nat NAT ゲートウェイ|10.0.0.8 1,0; i internet 不審な宛先|外部 2,0; l cloudwatch フローログ|既定の形式 1,1!', 'e>n n>i n>l!'),
 R=f('e ec2 EC2|10.0.1.25 0,0; n nat NAT ゲートウェイ|10.0.0.8 1,0; i internet 不審な宛先|外部 2,0; l s3 フローログ|pkt-srcaddr つき 1,1; a athena Athena|送信元で集計 2,1', 'e>n n>i n>l l>a'),
 mech=m('NAT ゲートウェイ経由の送信元を特定する方法', 'e ec2 EC2|10.0.1.25 0,0; n nat NAT ゲートウェイ|ENI 10.0.0.8 2,0; i internet 不審な宛先|203.0.113.9 4,0; f vpcsvc フローログ|カスタム形式 2,1; s s3 S3|Parquet 2,2; a athena Athena|送信元で集計 4,2; g sg セキュリティグループ|宛先を制限 0,2',
   'e>n:1 n>i n>f:2 f>s s>a:3 a>g:4', 'NAT ゲートウェイが中継する｜EC2 の通信は、NAT ゲートウェイの ENI を通って外に出ます。','2 つの送信元 IP を記録する｜srcaddr は ENI の IP、pkt-srcaddr は元の EC2 の IP になります。','送信量を EC2 ごとに集計する｜pkt-srcaddr ごとに送信した量を集計し、10.0.1.25 を特定します。','EC2 の送信を制限する｜特定した EC2 のアウトバウンドを制限し、調査に進みます。'),
 code=code('VPC フローログ','カスタム形式のフローログ','AWS CLI で、中継前の IP と TCP のフラグを含むフローログを S3 に作成するコマンド','bash','''
aws ec2 create-flow-logs \\
  --resource-type VPC --resource-ids vpc-0a1b2c3d \\
  --traffic-type ALL --max-aggregation-interval 60 \\
  --log-destination-type s3 \\
  --log-destination arn:aws:s3:::minato-logs/flow/ \\
  --destination-options FileFormat=parquet \\
  --log-format '${srcaddr} ${dstaddr} ${pkt-srcaddr}
    ${pkt-dstaddr} ${dstport} ${action} ${bytes}
    ${tcp-flags} ${flow-direction} ${vpc-id}' ''', (3,'許可と拒否の両方を記録し、集計の間隔を 1 分にします。'), (6,'Parquet にすると、Athena で読み取る量が減ります。'), (7,'pkt-srcaddr を加え、中継の前の送信元を残します。')),
 table=t('フローログに記録されるもの・されないもの', '項目｜記録', '''許可した通信・拒否した通信｜記録する（ACCEPT・REJECT）
通信の内容（ペイロード）｜記録しない（Traffic Mirroring を使う）
Amazon の DNS サーバーへの問い合わせ｜記録しない（Resolver クエリログを使う）
169.254.169.254 への通信｜記録しない
作成した後の形式の変更｜できない（作り直す）''', 2, 'フローログはリアルタイムではなく、通信の内容も含みません。パケットの内容まで調べる要件なら、VPC Traffic Mirroring で複製して分析用のアプライアンスに送信します。'),
 quiz=[q('みなと商店は、NAT ゲートウェイを通って外部に大量のデータを送信した EC2 を、VPC フローログで特定したいと考えています。どの設定が必要ですか。','カスタム形式で pkt-srcaddr を含むフローログを作成する','NAT ゲートウェイの ENI の記録にも、中継の前の EC2 の IP が残ります','既定の形式のフローログで srcaddr を確認する｜NAT ゲートウェイの ENI では、srcaddr が ENI の IP になることがあり、元の EC2 を特定できません','拒否した通信だけを記録する｜外部への送信は許可された通信のため、記録に残りません','Route 53 のパブリックホストゾーンのクエリログを有効にする｜自社のドメインへの問い合わせの記録で、EC2 の送信は分かりません'),
  q('みなと商店は、不審な通信のパケットの内容を分析したいと考えています。VPC フローログには内容がありません。どの機能を使用すべきですか。','VPC Traffic Mirroring で、ENI の通信を分析用のアプライアンスに複製する','ペイロードを含むパケットを複製し、侵入検知などのツールで分析できます','フローログの集計の間隔を 1 分にする｜記録の間隔が短くなるだけで、パケットの内容は含まれません','CloudTrail のデータイベントを有効にする｜API の呼び出しの記録で、パケットの内容は記録しません','VPC Reachability Analyzer を実行する｜設定から到達できるかを調べる機能で、実際のパケットは見ません')])

D.case(16, '', wrong='VPC ごとにフローログを集める', right='Transit Gateway フローログを使う',
 when='VPC 14 個・店舗 3 店と接続',
 need='VPC と店舗の間を通る通信を、1 か所で記録したい',
 prob='14 個の VPC のフローログを突き合わせても、店舗との通信がどこで破棄されたか分からない',
 key='「VPC 間・オンプレミスとの通信を一元で記録」→ Transit Gateway フローログ',
 story='VPC の中の送信元は特定できました。みなと商店の VPC は 14 個に増え、Transit Gateway で 3 つの店舗ともつながっています。店舗との通信の調査では、VPC ごとの記録を照合していました。',
 L=f('v vpcsvc VPC 14 個|別々のログ 0,0; t tgw Transit Gateway|記録なし 1,0!; s onprem 店舗 3 店|通信が届かない 2,0; u users 担当者|14 個を照合 1,1!', 'v>t t>s! t>u!'),
 R=f('v vpcsvc VPC 14 個|アタッチメント 0,0; t tgw Transit Gateway|フローログ 1,0; s onprem 店舗 3 店|VPN 2,0; l s3 S3|1 か所に保存 1,1; a athena Athena|失われた理由 2,1', 'v>t t>s t>l l>a'),
 mech=m('Transit Gateway の通信を中央で記録する構成', 'v vpcsvc 注文の VPC|アタッチメント 0,0; w vpcsvc 在庫の VPC|アタッチメント 0,2; t tgw Transit Gateway|フローログ 2,1; s onprem 店舗|VPN 4,0; l s3 S3|ログアーカイブ 4,1; a athena Athena|理由で集計 4,2',
   'v>t:1 w>t t>s:2 t>l:3 l>a:4', '通信が Transit Gateway に集まる｜VPC と店舗の間の通信は、すべて Transit Gateway を通ります。','ルートテーブルで転送する｜ルートテーブルに従って、店舗の VPN に転送します。','フローログに記録する｜所有者のアカウントで作成したフローログが、送信元と宛先のアタッチメントを残します。','パケットの破棄の理由を見る｜ルートがない、ブラックホールなど、破棄の理由ごとのパケット数を確認します。'),
 table=t('通信の場所に合うログを選ぶ', '調べたい通信｜使うログ', '''ENI・サブネット・VPC の通信｜VPC フローログ
VPC 間・店舗との通信｜Transit Gateway フローログ
名前解決の問い合わせ｜Route 53 VPC Resolver クエリログ
Web のリクエストとブロック｜AWS WAF のログ・ALB のアクセスログ
ファイアウォールの判定｜Network Firewall のログ''', 1, 'Transit Gateway フローログを作成できるのは、Transit Gateway の所有者だけです。共有を受けたアカウントでは作成できません。出力先は CloudWatch Logs、S3、Firehose から選びます。'),
 quiz=[q('みなと商店は、14 個の VPC と店舗の間の通信について、ルートがないために失われたパケットを 1 か所で確認したいと考えています。どのログを有効にすべきですか。','Transit Gateway フローログ','アタッチメントの間の通信と、ルートがないなどの理由で失われたパケット数を記録します','各 VPC のフローログ｜14 個の記録を照合する必要があり、Transit Gateway で失われた理由は分かりません','Route 53 VPC Resolver クエリログ｜名前解決の問い合わせの記録で、転送の失敗は含みません','ALB のアクセスログ｜ロードバランサーが受けたリクエストの記録で、店舗との通信の経路は分かりません'),
  q('みなと商店の開発アカウントは、ネットワーク用アカウントから Transit Gateway の共有を受けています。開発アカウントで Transit Gateway フローログを作成できません。理由はどれですか。','フローログを作成できるのは、Transit Gateway を所有するアカウントだけのため','共有を受けたアカウントは接続できますが、フローログの作成は所有者が行います','VPC フローログを先に無効にする必要があるため｜2 つのログは独立していて、同時に使えます','S3 への出力に対応していないため｜S3 は対応している出力先の 1 つです','Transit Gateway が 1 つのリージョンにしかないため｜リージョンの数は、作成できるアカウントの条件とは関係ありません')])

D.case(17, '', wrong='DNS の通信を記録しない', right='Resolver のクエリログを記録する',
 when='マルウェアの疑い・外部の連絡',
 need='どのサーバーが、どのドメインを問い合わせたかを記録したい',
 prob='DNS の問い合わせはフローログに残らず、データの持ち出しに気付けない',
 key='「VPC の中からの DNS の問い合わせ・DNS トンネリング」→ Route 53 VPC Resolver クエリログ',
 story='通信の記録はそろいました。しかし、マルウェアは会員のデータを細かく分け、DNS の問い合わせに入れて外に送っていました。フローログには Amazon の DNS サーバーへの問い合わせが残りません。',
 L=f('e ec2 侵害された EC2|DNS で送信 0,0!; r r53 Resolver|そのまま解決 1,0; x internet 攻撃者のドメイン|データを受信 2,0!; l cloudwatch フローログ|記録なし 1,1!', 'e>r! r>x! r>l!'),
 R=f('e ec2 侵害された EC2|問い合わせ 0,0; r r53 Resolver|DNS Firewall 1,0; x internet 攻撃者のドメイン|届かない 2,0; l s3 クエリログ|送信元つき 1,1', 'e>r r>x=拒否! r>l'),
 mech=m('DNS のクエリログと DNS Firewall の構成', 'e ec2 EC2|10.0.1.25 0,0; r r53 VPC Resolver|10.0.0.2 2,0; f r53 DNS Firewall|ルールグループ 4,0; l cloudwatch クエリログ|名前と送信元 2,2; u users 担当者|原因を特定 0,2',
   'e>r:1 r>f:2 r>l:3 l>u:4 ', 'EC2 が Resolver に問い合わせる｜EC2 は、VPC の Resolver に名前を問い合わせます。','DNS Firewall が判定する｜DNS Firewall が、悪意のあるドメインの問い合わせをブロックします。','問い合わせの内容を記録する｜問い合わせた名前、種類、応答、送信元のインスタンス ID、ブロックの結果を残します。','侵害された EC2 を特定する｜長くて不規則なサブドメインへの大量の問い合わせから、侵害された EC2 を見つけます。'),
 table=t('DNS に関する 2 つのログ', '項目｜Resolver クエリログ｜パブリック DNS クエリログ', '''記録する問い合わせ｜VPC の中からのすべての問い合わせ｜自社の公開ドメインへの問い合わせ
使う目的｜侵害・データの持ち出しの調査｜利用の傾向・設定の確認
出力先｜CloudWatch Logs・S3・Firehose｜CloudWatch Logs
設定する単位｜VPC に関連付ける｜パブリックホストゾーン
記録されないもの｜キャッシュで応答したもの｜リゾルバーがキャッシュしたもの''', 0, 'GuardDuty は、クエリログを設定しなくても DNS によるデータの持ち出しを検出します。クエリログは、検出の後に「どのドメインを、いつ、何回」と調べるための証拠になります。'),
 quiz=[q('みなと商店は、VPC の中の EC2 が問い合わせたドメイン名を、送信元のインスタンスとともに記録したいと考えています。どのログを使用すべきですか。','Route 53 VPC Resolver クエリログ','VPC の中からの問い合わせの名前、応答、送信元のインスタンス ID を記録します','VPC フローログ｜Amazon の DNS サーバーへの通信は記録されず、ドメイン名も含まれません','Route 53 のパブリックホストゾーンのクエリログ｜自社の公開ドメインへの問い合わせが対象で、EC2 が問い合わせた外部のドメインは記録しません','CloudTrail の管理イベント｜API の呼び出しの記録で、DNS の問い合わせは含みません'),
  q('みなと商店のクエリログを調べると、1 台の EC2 が 1 時間に 9,000 回、「a8f3k2….example-bad.com」のような長いサブドメインを問い合わせていました。最も疑われることはどれですか。','DNS を使ったデータの持ち出し（DNS トンネリング）','データを細かく分けてサブドメインの名前に入れ、攻撃者のドメインの DNS サーバーに送信する攻撃の特徴です','DDoS 攻撃を受けている｜受信の通信が大量に増える攻撃で、内側からの問い合わせの増加とは特徴が違います','ACM の証明書の自動更新｜検証用の決まった名前を使うため、大量の不規則な名前の問い合わせにはなりません','Route 53 のヘルスチェックの動作｜ヘルスチェッカーは外部から接続するもので、EC2 から長いサブドメインを問い合わせません')])

G_ = 'https://docs.aws.amazon.com/'
D.src = [('SCS-C03 試験ガイド', GUIDE)] + [(a, G_ + b) for a, b in [
 ('CloudWatch Logs のログクラス','AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html'),
 ('CloudTrail の組織の証跡','awscloudtrail/latest/userguide/creating-trail-organization.html'),
 ('CloudTrail の S3 バケットポリシー','awscloudtrail/latest/userguide/create-s3-bucket-policy-for-cloudtrail.html'),
 ('CloudTrail のデータイベント','awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html'),
 ('CloudTrail のログファイルの検証','awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html'),
 ('CloudTrail Lake','awscloudtrail/latest/userguide/cloudtrail-lake.html'),
 ('クロスアカウントオブザーバビリティ','AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html'),
 ('CloudWatch Logs の集約','AmazonCloudWatch/latest/logs/CloudWatchLogs_Centralization.html'),
 ('CloudWatch エージェントの設定ファイル','AmazonCloudWatch/latest/monitoring/CloudWatch-Agent-Configuration-File-Details.html'),
 ('CloudWatch Logs のサブスクリプション','AmazonCloudWatch/latest/logs/Subscriptions.html'),
 ('CloudWatch Logs Insights','AmazonCloudWatch/latest/logs/AnalyzingLogData.html'),
 ('S3 Object Lock','AmazonS3/latest/userguide/object-lock.html'),
 ('Security Lake と社外の製品の統合','security-lake/latest/userguide/integrations-third-party.html'),
 ('Athena のパーティション射影と CloudTrail','athena/latest/ug/create-cloudtrail-table-partition-projection.html'),
 ('Security Hub CSPM のインサイト','securityhub/latest/userguide/securityhub-insights.html'),
 ('Firehose のデータ変換','firehose/latest/dev/data-transformation-status-model.html'),
 ('OpenSearch Service のセキュリティ分析','opensearch-service/latest/developerguide/security-analytics.html'),
 ('Amazon Managed Grafana','grafana/latest/userguide/what-is-Amazon-Managed-Service-Grafana.html'),
 ('VPC フローログ','vpc/latest/userguide/flow-logs.html'),
 ('Transit Gateway フローログ','vpc/latest/tgw/tgw-flow-logs.html'),
 ('Route 53 VPC Resolver クエリログ','Route53/latest/DeveloperGuide/resolver-query-logs.html'),
]]
D.checked = '2026-12-22'
D.h1 = ('必要なログを一元保管し、', 'Athena で分析する')
D.lead = 'CloudTrail・CloudWatch Logs・Security Lake・Athena・OpenSearch Service・VPC フローログ・Route 53 VPC Resolver'
D.zones = [('ログを出すもの', 0, 0, 1, 2), ('集めて保護', 2, 0, 3, 2), ('分析', 4, 0, 5, 2)]
D.arch = [
 A('ec','ec2','EC2 120 台',0,0,[6],'終了でログが消失','エージェントで送信'), A('cw','cloudwatch','CloudWatch Logs',1,0,[1,2],'全ログを無期限に保存','用途と期間で分ける'),
 A('ap','ecs','自社アプリ',0,1,[12],'ログ項目が不統一','保存前に変換'), A('ct','cloudtrail','CloudTrail',1,1,[3,4],'アカウントごとに作成','組織の証跡で記録'),
 A('vp','vpcsvc','VPC・店舗',0,2,[15,16],'本当の送信元が不明','フローログで特定'), A('rs','r53','Route 53 VPC Resolver',1,2,[17],'クエリ未記録','クエリを記録'),
 A('mo','cloudwatch','モニタリングアカウント',2,0,[5],'20 個の画面を確認','横断で検索'), A('in','cloudwatch','Logs Insights',3,0,[9],'ログを目で読む','クエリで集計'),
 A('ar','s3','ログアーカイブ',2,1,[7],'管理者が削除できる','Object Lock で保護'), A('at','athena','Athena',3,1,[10],'毎回 12 TB を読む','1 日分だけ読む'),
 A('sl','s3','Security Lake',2,2,[8],'アクセスキー共有','範囲を決めて共有'), A('os','opensearch','OpenSearch',3,2,[13],'ログを別々に検索','相関ルールで関連付け'),
 A('gr','cloudwatch','Managed Grafana',4,0,[14],'画面を切り替える','1 つの画面で表示'), A('us','users','セキュリティ担当',5,0,[],'',''),
 A('hb','securityhub','Security Hub CSPM',4,1,[11],'1 件ずつ開く','インサイトで集計'), A('xs','onprem','監視センター',4,2,[],'','')]
D.links = [('ec','cw'),('cw','mo'),('mo','in'),('ap','ct'),('ct','ar'),('ar','at'),('vp','rs'),('rs','sl'),('sl','os'),('in','gr'),('gr','us'),('at','hb'),('os','xs')]
D.links.remove(('ap','ct')); D.links.append(('ap','cw')); D.links.remove(('at','hb')); D.links.append(('hb','us'))
D.now_title = 'ログはあるが、調査に使えない'
D.now_note = 'みなと商店のいまのロギングの構成です。左がログを出すもの、中央が保存先、右が分析の画面です。赤い札は問題のある場所です。必要なログが記録されていない、終了や削除で失われる、検索に時間と費用がかかる、という 3 種類の問題があります。番号は、この問題を扱うケースの番号です。'
D.goal_title = 'ログを一元的に収集・保護し、調査に使えるようにする'
D.goal_note = 'タスク1.2の完成図です。左の EC2、アプリケーション、ネットワークから必要なログだけを記録し、中央のログアーカイブと Security Lake に、変更できない形で保存します。直近のログは Logs Insights、長期のログは Athena、攻撃の関連付けは OpenSearch で調べます。番号は、この章のケースの番号です。'
D.end_note = 'タスク1.2では、調べ方と保存の期間からログの保存先を決め、組織の証跡、データイベント、CloudWatch エージェントで必要な記録をそろえました。ログは Object Lock で保護し、Security Lake のサブスクライバーで社外と共有しました。分析では Logs Insights、Athena、OpenSearch、Managed Grafana を使い分け、ネットワークの調査のために VPC、Transit Gateway、Resolver のログを記録しました。'
D.svcs = [('cloudtrail','AWS CloudTrail','API の呼び出しを、組織の全アカウントで記録する'),('cloudwatch','Amazon CloudWatch Logs','ログを保存し、検索・通知・転送に使う'),('s3','Amazon S3','ログを長期に、変更できない形で保存する'),('s3','Amazon Security Lake','ログを OCSF にそろえ、社内外の利用者に共有する'),('athena','Amazon Athena','S3 のログを SQL で検索する'),('opensearch','Amazon OpenSearch Service','ログを全文検索し、ルールで検出して関連付ける'),
 ('cloudwatch','Amazon Managed Grafana','複数のデータソースを 1 つの画面に表示する'),('firehose','Amazon Data Firehose','ログを変換しながら、S3 や社外のツールに配信する'),('lambda','AWS Lambda','ログの項目名の変換やマスクを行う'),('vpcsvc','VPC フローログ','ENI を通る通信の送信元・宛先・結果を記録する'),('tgw','AWS Transit Gateway','VPC と店舗の間の通信を中継し、記録する'),('r53','Route 53 VPC Resolver','VPC の中からの DNS の問い合わせに答え、記録する')]
D.closing = [('API・OS・通信のログを記録する','組織の証跡・CloudWatch エージェント・VPC フローログ'),('ログを保護して共有する','S3 Object Lock・Security Lake'),('ログを検索して分析する','Logs Insights・Athena・OpenSearch Service')]
D.next = 'タスク 1.3 監視・ログ・アラートのトラブルシューティング'
D.terms = {'アーカイブ': '検出結果を、確認済みとして通常の一覧から外して保存すること', 'モニタリングアカウント': 'CloudWatch のクロスアカウントオブザーバビリティで、ほかのアカウントのログとメトリクスをまとめて見るためのアカウント'}
D.codelab = {(6, 11): 'mem_used_percent'}      # コードの説明の見出し。(ケース, 行) → 見出し
