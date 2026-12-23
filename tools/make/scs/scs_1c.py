"""SCS-C03 タスク 1.3 の原稿（内容だけ）。組み立ては scs_make.py。"""
from scs_make import *
D = Deck('scs-1c', '1.3', 'トラブルシューティング',
  title='SCS-C03 対策 分野1 その3・監視とログのトラブルシューティング（物語つき網羅版）',
  task_ja='セキュリティモニタリング、ロギング、アラートソリューションをトラブルシューティングする',
  task_en='Troubleshoot security monitoring, logging, and alerting solutions')
D.items = [
 ('S1', 'Analyze the functionality, permissions, and configuration of resources (for example, Lambda function logging, Amazon API Gateway logging, health checks, Amazon CloudFront logging).', 'リソースの機能、アクセス許可、設定を分析する（Lambda 関数ロギング、Amazon API Gateway ロギング、ヘルスチェック、Amazon CloudFront ロギングなど）', [1,2,3,4,5,6,7]),
 ('S2', 'Remediate misconfiguration of resources (for example, by troubleshooting CloudWatch Agent configurations, troubleshooting missing logs).', 'リソースの設定ミスを修正する（CloudWatch Agent 設定のトラブルシューティング、不足しているログのトラブルシューティングなど）', [6,7,8,9,10,11,12,13,14]),
]
D.phases = [('Lambda・API Gateway・CloudFront のログと、Route 53 のヘルスチェックを直す', 1, 4), ('CloudTrail・VPC フローログ・ALB のログの配信を直す', 5, 7), ('CloudWatch Logs への送信・暗号化・転送を直す', 8, 11), ('EventBridge の通知とアラームを直し、AWS Config の停止を検出する', 12, 14)]

D.case(1, '', wrong='Lambda のコードだけを調べる', right='Lambda の実行ロールを確認する',
 when='ログと通知の月 1 回の確認を開始',
 need='Lambda 関数のログが 1 行もない原因を見つけて直したい',
 prob='関数の実行は成功しているのにログがなく、開発担当がコードに print を追加し続けている',
 key='「関数は動くが、CloudWatch Logs にログがない」→ 実行ロールの logs の権限を確認する',
 story='タスク1.2 で、ログの収集と保存の構成が完成しました。みなと商店は月に 1 回、ログと通知が本当に届くかを確認することにしました。最初の確認で、会員情報を更新する Lambda 関数のログがないことが分かりました。',
 L=f('d users 開発担当|コードを修正 0,0; l lambda 会員の関数|成功している 1,0; c cloudwatch CloudWatch Logs|ログがない 2,0!', 'd>l l>c!', 'コードには問題がない'),
 R=f('l lambda 会員の関数|出力する 0,0; r iam 実行ロール|logs の許可 1,0; c cloudwatch CloudWatch Logs|届く 2,0; m cloudwatch Invocations|実行の回数 0,1', 'l>r r>c l>m'),
 mech=m('Lambda のログが CloudWatch Logs に届く条件', 'm cloudwatch メトリクス|Invocations 0,0; l lambda 会員の関数|出力 2,0; r iam 実行ロール|logs の 3 つの操作 4,0; g cloudwatch ロググループ|/aws/lambda/member 4,2; k kms KMS キー|キーポリシー 2,2',
   'm>l:1 l>r:2 r>g:3 g>k:4', 'Invocations で実行を確認する｜Invocations が 0 なら、ログの問題ではなく、関数が呼び出されていません。','実行ロールの権限を確認する｜CreateLogGroup、CreateLogStream、PutLogEvents の許可を確認します。','出力先のロググループを確認する｜関数の設定で、別のロググループを出力先に指定していないかを確認します。','KMS のキーポリシーを確認する｜KMS キーで暗号化したロググループでは、キーポリシーの許可も確認します。'),
 code=code('IAM','実行ロールのログの権限','Lambda の実行ロールに付ける、ログの書き込みを許可するポリシー','json','''
{
  "Effect": "Allow",
  "Action": [
    "logs:CreateLogGroup",
    "logs:CreateLogStream",
    "logs:PutLogEvents"
  ],
  "Resource":
    "arn:aws:logs:ap-northeast-1:111122223333:*"
}''', (4,'ロググループがないときに、最初の実行で作成します。'), (6,'ログの行を書き込みます。ロググループを事前に作成していなければ、3 つの操作の許可がすべて必要です。'), (9,'ARN のアカウント ID かリージョンが違うと、許可されません。')),
 table=t('Lambda のログがないときの確認', '症状｜確認すること', '''ログがまったくない｜実行ロールの logs の権限
Invocations も 0 のまま｜呼び出し元の設定とリソースベースのポリシー
ログが数分遅れて届く｜配信の遅延（5〜10 分かかることがある）
ログの一部の行だけがない｜ログレベルの設定・関数の強制終了
既定の名前のロググループにない｜出力先に指定したロググループの名前''', 0, 'AWS 管理ポリシー AWSLambdaBasicExecutionRole には、ログの書き込みに必要な 3 つの操作の許可が含まれます。独自のポリシーに置き換えたときに、ログの権限が抜けることがよくあります。'),
 quiz=[q('みなと商店の Lambda 関数は正常に応答していますが、CloudWatch Logs にロググループが作成されません。Invocations のメトリクスは増えています。原因として最も考えられるものはどれですか。','実行ロールに logs:CreateLogGroup などの権限がない','実行ロールに権限がないと、関数の処理は成功しても、ログの書き込みだけが拒否されます','関数のタイムアウトが短すぎる｜タイムアウトすればエラーになり、応答も正常になりません','関数に関数 URL が設定されていない｜呼び出し方の設定で、ログの書き込みには影響しません','CloudTrail のデータイベントが無効になっている｜API の呼び出しの記録の設定で、関数のログの出力とは関係ありません'),
  q('みなと商店は、最小権限にするため、Lambda の実行ロールから AWSLambdaBasicExecutionRole を外し、S3 の読み取りだけを許可しました。関数の動作はどうなりますか。','関数は S3 を読み取れるが、CloudWatch Logs にログが書き込まれなくなる','このポリシーには、ログの書き込みに必要な 3 つの操作の許可が含まれています','関数を呼び出せなくなる｜呼び出しの許可は、呼び出し元の権限とリソースベースのポリシーで決まります','関数のメトリクスも送信されなくなる｜Invocations などのメトリクスは、実行ロールの権限なしで送信されます','S3 の読み取りも拒否される｜S3 の読み取りは新しいポリシーで許可されているため、続けられます')])

D.case(2, '', wrong='API Gateway のステージの設定だけを直す', right='API Gateway にログ用ロールを設定する',
 when='ログと通知の確認の 2 日目',
 need='API Gateway の呼び出しと認証の失敗を、ログで確認したい',
 prob='ステージでログを有効にしようとすると、ロールがないというエラーで保存できない',
 key='「API Gateway のログを有効にできない」→ アカウント設定の CloudWatch ログのロール ARN',
 story='Lambda のログは届くようになりました。次は、その関数を呼び出す会員 API のログです。担当者は大阪リージョンのステージで実行ログを有効にしようとしましたが、東京リージョンと同じ設定なのに保存できませんでした。',
 L=f('u users 運用担当|ステージを変更 0,0; g apigw 会員 API|大阪 1,0!; c cloudwatch CloudWatch Logs|届かない 2,0!', 'u>g! g>c!', 'ロール ARN の設定がないというエラー'),
 R=f('u users 運用担当|リージョンごとに設定 0,0; g apigw アカウント設定|ロール ARN 1,0; c cloudwatch CloudWatch Logs|2 種類のログ 2,0; r iam IAM ロール|apigateway を信頼 1,1', 'u>g g>c r>g'),
 mech=m('API Gateway の実行ログに必要な 2 つの設定', 'r iam IAM ロール|PushToCloudWatchLogs 0,0; a apigw アカウント設定|cloudWatchRoleArn 2,0; s apigw ステージ|ログレベル・形式 2,2; e cloudwatch 実行ログ|処理の詳細 4,0; x cloudwatch アクセスログ|誰が・いつ 4,2; u users 運用担当|リージョンごと 0,2',
   'r>a:1 a>s:2 s>e:3 s>x:4 u>s', 'ログを書き込むロールを作成する｜API Gateway が引き受けられるロールに、ログの書き込みのポリシーを付けます。','リージョンごとにロール ARN を設定する｜ロール ARN は、アカウントとリージョンごとに 1 回設定します。','実行ログでエラーを調べる｜ログレベル（エラーか INFO）を選びます。オーソライザーや統合の処理を調べるときに使います。','アクセスログを監査用に出力する｜送信元 IP や状態コードなど、必要な項目を JSON で指定して出力します。'),
 table=t('API Gateway の 2 つのログ', '項目｜実行ログ｜アクセスログ', '''内容｜1 リクエストの処理の詳しい記録｜1 リクエストにつき 1 行の記録
形式｜API Gateway が決める｜$context の変数で自分で決める
ロググループ｜自動で作成される｜自分で作成して指定する
向いている用途｜エラーの原因の調査｜監査・傾向の分析
有効化｜ステージごと｜ステージごと''', 3, '2 つのログは独立していて、片方だけでも有効にできます。データトレースを有効にするとリクエストと応答の本文も記録されるため、個人情報を扱う本番環境では有効にしません。'),
 quiz=[q('みなと商店は、大阪リージョンの API Gateway のステージで CloudWatch Logs への出力を有効にしようとしましたが、ロール ARN がアカウント設定にないというエラーになります。東京リージョンでは正常に動作しています。どうすべきですか。','大阪リージョンのアカウント設定に、IAM ロールの ARN を設定する','ロール ARN はリージョンごとの設定のため、東京の設定は大阪には適用されません','API のリソースポリシーで logs.amazonaws.com を許可する｜API の呼び出しを許可するポリシーで、ログには使われません','Lambda の実行ロールに apigateway の権限を追加する｜関数の権限で、API Gateway のログの出力には影響しません','大阪リージョンで CloudTrail の証跡を作成する｜API の管理操作の記録で、ステージのログの出力とは別の機能です'),
  q('みなと商店は、API の利用者ごとの送信元 IP、呼び出した時刻、状態コードだけを、指定した形式で監査用に記録したいと考えています。どのログを使用すべきですか。','API Gateway のアクセスログ','$context の変数を使い、必要な項目だけを 1 リクエスト 1 行で出力できます','API Gateway の実行ログ｜処理の詳細が決まった形式で出力され、監査に不要な情報も含まれます','VPC フローログ｜IP とポートの記録で、API の状態コードは含まれません','X-Ray のトレース｜処理時間の分析のための記録で、すべてのリクエストを監査用に残す機能ではありません')])

D.case(3, '', wrong='ALB への接続を CloudFront だけに許可する', right='Route 53 のヘルスチェッカーの接続も許可する',
 when='セキュリティグループを変更した直後',
 need='サイトは動いているのに、ヘルスチェックが異常になる原因を直したい',
 prob='ALB への接続を CloudFront だけに許可したため、Route 53 のヘルスチェッカーの接続が拒否された',
 key='「サイトは見えるが、Route 53 のヘルスチェックが異常」→ ヘルスチェッカーの IP 範囲を許可する',
 story='API Gateway のログも届くようになりました。その翌日、ALB のセキュリティグループを変更し、CloudFront からの接続だけを許可しました。すると、サイトは表示できるのに、Route 53 のヘルスチェックが異常になり、待機用のサイトに切り替わりました。',
 L=f('h r53 ヘルスチェッカー|世界の拠点 0,0; s sg SG|CloudFront だけ許可 1,0!; a alb ALB|動作中 2,0; f cloudfront CloudFront|許可 1,1', 'h>s! f>s s>a'),
 R=f('h r53 ヘルスチェッカー|世界の拠点 0,0; s sg SG|2 つのリスト 1,0; a alb ALB|正常 2,0; p vpcsvc プレフィックスリスト|AWS が更新 1,1', 'h>s s>a p>s'),
 mech=m('Route 53 ヘルスチェックの失敗を調べる順番', 'r r53 ヘルスチェッカー|複数の拠点 0,0; s sg セキュリティグループ|接続を許可 2,0; a alb ALB|TLS と応答 4,0; w ec2 /health|2 秒以内に 200 4,2; c cloudwatch チェックの状態|失敗の理由 0,2; u users 運用担当|理由を読む 2,2',
   'r>s:1 s>a:2 a>w:3 r>c c>u:4', 'TCP で接続できるかを確認する｜4 秒以内に接続できるように、セキュリティグループでヘルスチェッカーの IP 範囲を許可します。','応答の状態コードを確認する｜接続から 2 秒以内に、2xx か 3xx の状態コードを返す必要があります。','本文の文字列を確認する｜文字列一致のヘルスチェックでは、本文の先頭 5,120 バイトに、指定した文字列が必要です。','失敗の理由をコンソールで見る｜Route 53 のコンソールに、ヘルスチェッカーごとのタイムアウトや状態コードが表示されます。'),
 table=t('ヘルスチェックの失敗の理由と対応', '表示される理由｜対応', '''接続のタイムアウト｜セキュリティグループとネットワーク ACL を確認する
状態コード 403｜AWS WAF のルールがヘルスチェッカーを拒否していないかを確認する
状態コード 404・5xx｜ヘルスチェックのパスと、アプリケーションの状態を確認する
文字列が見つからない｜文字列を本文の先頭 5,120 バイトに置き、リダイレクトしないパスを指定する
TLS のエラー｜SNI の設定と、対応する TLS のバージョンを確認する''', 0, 'ヘルスチェッカーの IP 範囲は、ip-ranges.json の ROUTE53_HEALTHCHECKS か、AWS マネージドプレフィックスリストで確認できます。301 は 3xx のため正常と判定されますが、転送先の状態は確認されません。'),
 quiz=[q('みなと商店は、ALB のセキュリティグループで許可する送信元を、CloudFront のプレフィックスリストだけに変更しました。その後、サイトは表示できますが、ALB を対象にした Route 53 のヘルスチェックが異常になりました。どうすべきですか。','セキュリティグループで、Route 53 のヘルスチェッカーの IP 範囲からの受信を許可する','ヘルスチェッカーは CloudFront を通らずに接続するため、別に許可が必要です','ヘルスチェックの失敗のしきい値を 10 に増やす｜接続が拒否され続けるため、判定が遅れるだけです','ALB の証明書を更新する｜サイトは表示できており、証明書の期限はヘルスチェックでは検証されません','Route 53 のレコードの TTL を短くする｜切り替えが反映されるまでの時間が変わるだけで、接続の拒否は解消しません'),
  q('みなと商店の Route 53 のヘルスチェックは、一部の拠点のヘルスチェッカーだけで状態コード 403 になります。サイトの前には AWS WAF があり、国ごとの制限を追加したばかりです。原因として最も考えられるものはどれですか。','WAF のルールが、許可していない国にあるヘルスチェッカーのリクエストをブロックしている','ヘルスチェッカーは複数の国からリクエストを送信するため、国ごとの制限に一致します','セキュリティグループがヘルスチェッカーを拒否している｜拒否されると接続のタイムアウトになり、403 の応答は返りません','DNS のレコードが誤っている｜名前の誤りなら、すべての拠点で失敗し、403 にもなりません','ヘルスチェックの間隔が短すぎる｜間隔はリクエストの頻度を決めるだけで、国ごとに結果は変わりません')])

D.case(4, '', wrong='CloudFront の従来の標準ログで配信する', right='CloudFront の標準ログ v2 で配信する',
 when='CloudFront のログの確認',
 need='CloudFront のアクセスログを、ログアーカイブの S3 に確実に届けたい',
 prob='新しいバケットは ACL が無効のため、CloudFront の従来の標準ログが配信されない',
 key='「CloudFront の標準ログが S3 に届かない」→ ACL の有効化か、標準ログ v2 への移行',
 story='ヘルスチェックは正常に戻りました。CloudFront のログの確認では、ログの保存先を新しいバケットに変えた日から、ログファイルが 1 つも届いていないことが分かりました。',
 L=f('c cloudfront CloudFront|従来の標準ログ 0,0; b s3 新しいバケット|ACL が無効 1,0!; u users 担当者|ログがない 2,0!', 'c>b! b>u!', 'バケット所有者の強制が既定の設定'),
 R=f('c cloudfront CloudFront|標準ログ v2 0,0; b s3 ログアーカイブ|ACL は無効のまま 1,0; a athena Athena|日付で検索 2,0; p iam バケットポリシー|delivery.logs を許可 1,1', 'c>b b>a p>b'),
 mech=m('CloudFront の標準ログ（v2）の配信の構成', 'd cloudfront ディストリビューション|ACCESS_LOGS 0,0; s cloudwatch 配信元|us-east-1 で作成 2,0; t cloudwatch 配信先|S3・Logs・Firehose 4,0; b s3 ログアーカイブ|パスの許可 4,2; k kms KMS キー|delivery.logs を許可 2,2; r kinesis リアルタイムログ|数秒で届く 0,2',
   'd>s:1 s>t:2 t>b:3 k>b:4 d>r', '標準ログの配信元を作成する｜API で作成するときは us-east-1 を指定し、ディストリビューションごとに 1 つ作成します。','ログの配信先と形式を選ぶ｜配信先を S3・CloudWatch Logs・Firehose から選び、形式も決めます。','バケットポリシーで書き込みを許可する｜delivery.logs.amazonaws.com に、保存するパスへの書き込みを許可します。','キーポリシーで暗号化を許可する｜カスタマーマネージドキーを使うときは、delivery.logs.amazonaws.com にキーの使用も許可します。'),
 table=t('CloudFront のログの種類', '項目｜従来の標準ログ｜標準ログ v2｜リアルタイムログ', '''配信先｜S3 だけ｜S3・CloudWatch Logs・Firehose｜Kinesis Data Streams
バケットの ACL｜有効にする｜不要｜対象外
届くまでの時間｜遅れることがある｜遅れることがある｜数秒
記録する項目の選択｜できない｜できる｜できる''', 1, '標準ログ v2 で保存先のパスを変えたら、バケットポリシーの Resource も同じパスに変更します。標準ログはすべてのリクエストを必ず記録する保証がなく、課金や監査の正確な件数には使いません。'),
 quiz=[q('みなと商店が、CloudFront の従来の標準ログの保存先を、新しく作成した S3 バケットに変更しようとしたところ、エラーになりました。バケットの S3 オブジェクト所有権は「バケット所有者の強制」に設定されています。ACL を使わずに解決する方法はどれですか。','標準ログ v2 を使用し、バケットポリシーで delivery.logs.amazonaws.com の書き込みを許可する','v2 は ACL を使わずに、バケットポリシーの許可で配信できます','バケットを公開して、CloudFront の書き込みを許可する｜公開すると第三者に読み取られる危険が増えるだけで、ACL が無効なことは変わりません','CloudFront の OAC に s3:PutObject を許可する｜OAC は CloudFront がオリジンに接続するときの設定で、ログの配信には使われません','バケットのバージョニングを有効にする｜オブジェクトの以前のバージョンを残す設定で、書き込みの許可には影響しません'),
  q('みなと商店は、標準ログ v2 の保存先のパスを AWSLogs/ から cf-logs/ に変更しました。その後、ログが S3 に届きません。ログの配信の設定は有効のままです。最初に確認すべきことはどれですか。','バケットポリシーの Resource が、新しいパス cf-logs/* を許可しているか','パスを既定から変更したときは、バケットポリシーのパスも合わせる必要があります','ディストリビューションのキャッシュの TTL が長すぎないか｜コンテンツのキャッシュの期間で、ログの配信には影響しません','CloudFront の証明書が us-east-1 にあるか｜HTTPS の設定で、ログの保存のパスとは関係ありません','オリジンの S3 バケットに OAC の許可があるか｜コンテンツの取得の許可で、ログの書き込みの許可とは別です')])

D.case(5, '', wrong='CloudTrail の証跡を作り直す', right='CloudTrail のバケットポリシーを修正する',
 when='ログアーカイブのパスを変更した翌日',
 need='CloudTrail の配信エラーの原因を直し、届いていないログも受け取りたい',
 prob='証跡のプレフィックスを変えたのにバケットポリシーが古いパスのままで、CloudTrail の書き込みが拒否されている',
 key='「証跡は有効だが、S3 に新しいログがない」→ バケットポリシーのプレフィックスと条件',
 story='CloudFront のログも届くようになりました。前日にログアーカイブのパスを整理したとき、CloudTrail の証跡のプレフィックスも org に変更していました。証跡は「ログ記録中」と表示されているのに、S3 に新しいログファイルがありません。',
 L=f('t cloudtrail 組織の証跡|プレフィックス org 0,0; s s3 ログアーカイブ|古いパスだけ許可 1,0!; u users 担当者|証跡を削除 2,0!', 't>s! u>s!', '削除すると、再試行の配信も失われる'),
 R=f('t cloudtrail 組織の証跡|最大 30 日再試行 0,0; s s3 ログアーカイブ|org/AWSLogs を許可 1,0; u users 担当者|失われずに受信 2,0; e eventbridge 配信の監視|LatestDeliveryError 0,1', 't>s s>u t>e'),
 mech=m('CloudTrail が S3 に配信できるかの確認の流れ', 't cloudtrail 組織の証跡|get-trail-status 0,0; b s3 バケットポリシー|パスと条件 2,0; k kms KMS キー|キーポリシー 4,0; o s3 ログアーカイブ|再試行で届く 4,2; r config リクエスタ支払い|無効にする 2,2; a cloudwatch アラーム|配信の失敗 0,2',
   't>b:1 b>k:2 k>o:3 t>a:4 r>o', 'バケットポリシーを確認する｜GetBucketAcl と PutObject の許可、パス、aws:SourceArn が、証跡の設定に合っているかを確認します。','KMS のキーポリシーを確認する｜証跡の KMS キーで、CloudTrail に GenerateDataKey を許可します。','CloudTrail の再試行を待つ｜CloudTrail は、失敗した配信を最大 30 日間再試行します。ポリシーを直すと、届いていないログも届きます。','配信エラーを検出して通知する｜get-trail-status の LatestDeliveryError を定期的に確認し、エラーがあれば通知します。'),
 code=code('CloudTrail','配信のエラーを確認する','AWS CLI で証跡の状態を確認したときの、応答の JSON の一部','json','''
{
  "IsLogging": true,
  "LatestDeliveryError": "AccessDenied",
  "LatestDeliveryTime": "2026-12-20T09:05:11Z",
  "LatestDeliveryAttemptTime": "2026-12-22T01:10:32Z",
  "LatestNotificationError": "",
  "LatestDigestDeliveryError": "AccessDenied"
}''', (2,'証跡はログを記録中です。この値だけでは、S3 への配信が成功したかは分かりません。'), (3,'S3 への書き込みが拒否されています。'), (4,'配信が最後に成功した時刻です。この後のログは届いていません。')),
 table=t('CloudTrail のログが S3 にない原因', '原因｜直し方', '''プレフィックスの不一致｜Resource を「プレフィックス/AWSLogs/…」に合わせる
aws:SourceArn の不一致｜新しい証跡の ARN に変更する
KMS キーの許可がない｜キーポリシーで cloudtrail.amazonaws.com を許可する
リクエスタ支払いが有効｜ログのバケットでは無効にする
リージョン別のアカウント ID を許可する古いポリシー｜サービスプリンシパルを許可する形に変更する''', 0, 'S3 のブロックパブリックアクセスは、CloudTrail の配信に影響しません。原因が分からないときは、CloudTrail のコンソールが作成するポリシーと比べます。'),
 quiz=[q('みなと商店の証跡は「ログ記録中」ですが、S3 に新しいログがありません。証跡の状態は次のとおりです。最初に確認すべきことはどれですか。','S3 バケットポリシーが、証跡のプレフィックスのパスへの書き込みを許可しているか','AccessDenied は、CloudTrail の S3 への書き込みが拒否されたことを示します','証跡がマルチリージョンになっているか｜記録の対象にするリージョンの設定で、書き込みの拒否の原因にはなりません','CloudTrail のイベント履歴が 90 日を超えているか｜イベント履歴は証跡と別の機能で、S3 への配信には影響しません','S3 バケットの容量が上限に達しているか｜S3 バケットに保存できる総量の上限はなく、エラーの内容とも一致しません',
   code=code('','','','json','''
{"IsLogging": true,
 "LatestDeliveryError": "AccessDenied",
 "LatestDeliveryTime": "2026-12-20T09:05:11Z"}''')),
  q('みなと商店は、バケットポリシーの誤りで CloudTrail のログが 2 日間 S3 に届いていないことに気付きました。証跡は残っています。どうすべきですか。','バケットポリシーを直し、CloudTrail の再試行でログが届くのを待つ','CloudTrail は、配信に失敗したログを最大 30 日間再試行します','証跡を削除して、同じ名前で作成し直す｜配信を待っているログを受け取れなくなるおそれがあります','2 日間のログを、VPC フローログから復元する｜通信の記録から API の呼び出しは復元できません','ログファイルの検証を無効にする｜検証はログファイルの変更を検出する機能で、配信の拒否とは関係ありません')])

D.case(6, '', wrong='VPC フローログを何度も作り直す', right='VPC フローログの配信エラーを確認する',
 when='新しい VPC を 3 個追加',
 need='VPC フローログが届かない原因を、フローログの状態から判断したい',
 prob='フローログを作り直しても届かず、エラーの内容を誰も確認していない',
 key='「フローログが Access error」→ IAM ロールの権限と、vpc-flow-logs を許可する信頼ポリシー',
 story='CloudTrail の配信は回復しました。新しく追加した 3 個の VPC では、フローログを有効にしたのに記録がありません。担当者は、原因を調べずにフローログを 4 回作り直していました。',
 L=f('v vpcsvc 新しい VPC|3 個 0,0; f vpcsvc フローログ|4 回作り直す 1,0!; c cloudwatch CloudWatch Logs|記録がない 2,0!', 'v>f f>c!', '状態のエラーを確認していない'),
 R=f('v vpcsvc 新しい VPC|3 個 0,0; f vpcsvc フローログ|Access error を確認 1,0; c cloudwatch CloudWatch Logs|届く 2,0; r iam IAM ロール|信頼ポリシーを修正 1,1', 'v>f f>c r>f'),
 mech=m('VPC フローログの配信エラーから原因を調べる流れ', 'f vpcsvc フローログの状態|describe-flow-logs 0,1; r iam IAM ロール|Access error 2,0; q cloudwatch 量の上限|Rate limited 2,1; n ec2 通信がない|エラーなし 2,2; c cloudwatch ロググループ|届く 4,0; s s3 S3 に変更|量に対応 4,1; w users 運用担当|10 分以上待つ 4,2',
   'f>r:1 r>c f>q:2 q>s:3 f>n n>w:4', 'Access error なら IAM ロールを直す｜ロールに書き込みの権限があるか、フローログのサービスを信頼しているかを確認します。','Rate limited は上限の超過を示す｜CloudWatch Logs の取り込みの上限を超えると、この状態になります。','ログ量の多い VPC は S3 に出力する｜ログ量が多いときは、S3 への出力が CloudWatch Logs より適しています。','エラーがなければ通信を待つ｜ロググループは、最初の通信が記録されるまで作成されません。'),
 code=code('IAM','フローログのロールの信頼ポリシー','フローログのサービスだけがロールを引き受けられるようにする信頼ポリシー','json','''
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "Service": "vpc-flow-logs.amazonaws.com"
    },
    "Action": "sts:AssumeRole",
    "Condition": {"StringEquals": {
      "aws:SourceAccount": "111122223333"
    }}
  }]
}''', (6,'ec2.amazonaws.com のままだと、Access error になります。'), (8,'フローログのサービスが、ロールを引き受けることを許可します。'), (10,'自分のアカウントのフローログからの利用だけに限定します。')),
 table=t('フローログのエラーと原因', '表示｜原因と対応', '''Access error｜ロールの権限か信頼ポリシーが誤っている
Rate limited｜CloudWatch Logs の取り込みの上限を超えた
LogDestinationNotFoundException｜バケットの ARN かポリシーが誤っている
バケットポリシーのサイズの超過｜Resource をバケット全体にまとめる
SKIPDATA の記録｜内部の制限などで、一部を記録できなかった''', 0, 'S3 に出力するフローログは、IAM ロールではなくバケットポリシーで許可します。SSE-KMS のバケットでは、既定の暗号化にキー ID ではなくキーの ARN を指定します。'),
 quiz=[q('みなと商店の VPC フローログの状態に「Access error」と表示され、CloudWatch Logs に記録がありません。ロールには logs:PutLogEvents などの権限があります。次に確認すべきことはどれですか。','ロールの信頼ポリシーで、vpc-flow-logs.amazonaws.com が許可されているか','権限があっても、サービスがロールを引き受けられなければ書き込めません','VPC にインターネットゲートウェイがあるか｜フローログの配信は VPC の経路を使わないため、関係ありません','セキュリティグループが 443 番のアウトバウンドを許可しているか｜フローログは VPC の外で収集され、セキュリティグループの影響を受けません','フローログの集計の間隔が 1 分か｜記録の細かさの設定で、Access error の原因にはなりません'),
  q('みなと商店は、作成したばかりの VPC でフローログを有効にしました。状態は有効でエラーもありませんが、5 分たってもロググループが作成されません。VPC にはまだリソースがありません。どう判断すべきですか。','記録する通信がないため、通信が発生するまで待つ','ロググループは、最初の通信が記録されたときに作成されます','IAM ロールの権限が不足している｜権限の問題なら、状態に Access error が表示されます','フローログの形式が誤っている｜形式の誤りなら、作成のときにエラーになります','リージョンがフローログに対応していない｜対応していなければ作成できず、有効にもなりません')])

D.case(7, '', wrong='ALB のログを SSE-KMS のバケットに送る', right='ALB のログを SSE-S3 のバケットに保存する',
 when='すべてのバケットを SSE-KMS に統一',
 need='ALB のアクセスログを、暗号化した S3 バケットに保存したい',
 prob='ログのバケットの既定の暗号化を SSE-KMS に変えてから、ALB のアクセスログが届かない',
 key='「ALB のアクセスログが Access Denied」→ SSE-S3 の暗号化と、logdelivery への許可',
 story='VPC フローログも届くようになりました。セキュリティ担当は、すべてのバケットの既定の暗号化を SSE-KMS に統一しました。すると、ALB のアクセスログだけが、その日から届かなくなりました。',
 L=f('a alb ALB|アクセスログ 0,0; b s3 ログのバケット|SSE-KMS 1,0!; u users 担当者|攻撃を調べられない 2,0!', 'a>b! b>u!', 'ALB のアクセスログは SSE-S3 だけに対応'),
 R=f('a alb ALB|アクセスログ 0,0; b s3 ALB 用のバケット|SSE-S3 1,0; t athena Athena|攻撃を調査 2,0; p iam バケットポリシー|logdelivery を許可 1,1', 'a>b b>t p>b'),
 mech=m('ALB のアクセスログの配信に必要な条件', 'a alb ALB|同じリージョン 0,0; b s3 ALB 用のバケット|SSE-S3 2,0; c cloudtrail CloudTrail|証跡 0,2; k s3 証跡のバケット|SSE-KMS 2,2; t athena Athena|まとめて検索 4,0; y kms KMS キー|サービスを許可 4,2',
   'a>b:1 b>t:2 c>k:3 k>y:4', 'ALB のログを SSE-S3 で保存する｜ALB と同じリージョンにある、SSE-S3 で暗号化したバケットを使います。','Athena でログを検索する｜保存したログから、送信元 IP や状態コードを SQL で検索します。','証跡のログを SSE-KMS で保存する｜CloudTrail のように SSE-KMS に対応するログは、別のバケットに保存します。','キーポリシーで CloudTrail を許可する｜ログを書き込むサービスに、kms:GenerateDataKey を許可します。'),
 code=code('S3','ALB のログのバケットポリシー','ALB のアクセスログの書き込みを許可する、バケットポリシーの一部','json','''
{
  "Effect": "Allow",
  "Principal": {
    "Service":
      "logdelivery.elasticloadbalancing.amazonaws.com"
  },
  "Action": "s3:PutObject",
  "Resource":
    "arn:aws:s3:::minato-alb/AWSLogs/111122223333/*"
}''', (5,'ログを配信するサービスを許可します。リージョン別のアカウント ID を許可する以前の方法に代わる、推奨の方法です。'), (9,'ALB があるアカウントの ID をパスに書きます。ワイルドカードにはしません。')),
 table=t('S3 に保存するログと暗号化', 'ログ｜使える暗号化｜許可するサービス（.amazonaws.com は省略）', '''ALB のアクセスログ｜SSE-S3 だけ｜logdelivery.elasticloadbalancing
CloudTrail｜SSE-S3・SSE-KMS｜cloudtrail
VPC フローログ｜SSE-S3・SSE-KMS｜delivery.logs
CloudFront（標準ログ）｜SSE-S3・SSE-KMS｜delivery.logs（v2）
S3 サーバーアクセスログ｜SSE-S3 だけ｜logging.s3''', 0, 'SSE-KMS を使うときは、AWS マネージドキーではなくカスタマーマネージドキーを選びます。AWS マネージドキーのキーポリシーは変更できず、ログのサービスを許可できないためです。'),
 quiz=[q('みなと商店は、ALB のアクセスログの保存先のバケットの既定の暗号化を、SSE-S3 から SSE-KMS に変更しました。それ以降、アクセスログが届きません。どうすべきですか。','バケットの既定の暗号化を SSE-S3 に戻す','ALB のアクセスログは、SSE-S3 で暗号化したバケットだけに対応しています','KMS キーのキーポリシーで ALB のロールを許可する｜ALB のアクセスログは SSE-KMS に対応していないため、許可しても届きません','ALB に IAM ロールを付ける｜ALB には、ログの配信のために付けるロールの設定がありません','バケットを ALB と別のリージョンに移す｜バケットは ALB と同じリージョンにある必要があり、移すと配信できません'),
  q('みなと商店は、SSE-KMS で暗号化した S3 バケットに VPC フローログを出力しようとしていますが、配信に失敗します。暗号化には、AWS マネージドキーの aws/s3 を使用しています。どうすべきですか。','カスタマーマネージドキーに変え、キーポリシーで delivery.logs を許可する','AWS マネージドキーのキーポリシーは変更できず、ログの配信のサービスを許可できません','aws/s3 のキーポリシーに delivery.logs.amazonaws.com を追加する｜AWS マネージドキーのキーポリシーは、利用者が変更できません','フローログの IAM ロールに kms:Decrypt を追加する｜S3 への出力では IAM ロールを使わず、キーポリシーの許可が必要です','バケットの公開を許可する｜KMS キーの許可は変わらず、ログが公開される危険が増えます')])

D.case(8, '', wrong='CloudWatch エージェントを再インストールする', right='CloudWatch エージェントの設定を反映する',
 when='EC2 のログの確認',
 need='CloudWatch エージェントで送信するログが届かない原因を、順に確認したい',
 prob='設定ファイルを変えたのに反映されず、CloudWatch エージェントを何度も再インストールしている',
 key='「エージェントの設定を変えたが、反映されない」→ fetch-config で読み込み直し、再起動する',
 story='S3 に保存するログは、すべて届くようになりました。次は EC2 のログです。運用担当は、エージェントの設定ファイルに新しいアプリケーションのログを追加しましたが、30 台から届きません。設定ファイルを書き換えただけで、エージェントは古い設定のまま動いていました。',
 L=f('u users 運用担当|再インストール 0,0!; e ec2 EC2 30 台|古い設定で動作 1,0!; c cloudwatch CloudWatch Logs|新しいログがない 2,0!', 'u>e! e>c!'),
 R=f('p ssm Parameter Store|設定を修正 0,0; e ec2 EC2 30 台|fetch-config 1,0; c cloudwatch CloudWatch Logs|届く 2,0; r ssm Run Command|全台に実行 1,1', 'p>e e>c r>e'),
 mech=m('EC2 のログが届くまでの 5 つの確認点', 's ec2 エージェント|status は running か 0,0; f ec2 設定の検証|validation.log 2,0; p ec2 ファイルの権限|root で読む 4,0; r iam インスタンスロール|ServerPolicy 4,2; n endpoint 接続先|リージョンと 443 2,2; c cloudwatch CloudWatch Logs|届く 0,2',
   's>f:1 f>p:2 p>r:3 r>n:4 n>c', 'エージェントの設定を読み込み直す｜status で動作を確認し、fetch-config で読み込みます。設定の誤りは configuration-validation.log に出力されます。','対象ログの読み取り権限を確認する｜エージェントの実行ユーザーが、対象のログファイルを読めるかを確認します。','IAM ロールの権限を確認する｜インスタンスロールに、CloudWatchAgentServerPolicy が付いているかを確認します。','送信先のロググループを確認する｜設定ファイルに書いたリージョンとロググループ名が正しいかを確認します。'),
 code=code('CloudWatch エージェント','状態の確認と、設定の読み込み','EC2 の中で、エージェントの状態を確認し、設定を読み込んで再起動するコマンド','bash','''
# 1. 動いているかを確認する
sudo amazon-cloudwatch-agent-ctl -m ec2 -a status

# 2. Parameter Store の設定を読み込み、再起動する
sudo amazon-cloudwatch-agent-ctl -m ec2 \\
  -a fetch-config -c ssm:minato-agent-config -s

# 3. エラーを確認する
sudo tail -n 50 /opt/aws/amazon-cloudwatch-agent/\\
logs/amazon-cloudwatch-agent.log''', (2,'status が stopped なら、起動に失敗した原因を調べます。'), (6,'-c で設定の保存場所を、-s で読み込み後の再起動を指定します。設定がファイルにあるときは file: と書きます。'), (9,'AccessDenied や接続の失敗は、このログに出力されます。')),
 table=t('CloudWatch エージェントの症状と原因', '症状｜原因と対応', '''設定の変更が反映されない｜fetch-config と -s で読み込み直す
エージェントが起動しない｜設定の JSON の誤り（configuration-validation.log を確認）
AccessDeniedException｜インスタンスロールの権限の不足
メトリクスが見つからない｜名前空間 CWAgent と、送信先のリージョンを確認する
コンテナで認証情報を取得できない｜IMDSv2 のホップ数の上限を 2 にする''', 0, '設定で retention_in_days を指定すると、logs:PutRetentionPolicy の権限も必要です。run_as_user を変えたときは、そのユーザーがログファイルを読めるかを確認します。'),
 quiz=[q('みなと商店の運用担当は、CloudWatch エージェントの設定ファイルに新しいログを追加しましたが、CloudWatch Logs に届きません。以前から設定していたログは届いています。次に何をすべきですか。','amazon-cloudwatch-agent-ctl の fetch-config で設定を読み込み、エージェントを再起動する','設定ファイルを書き換えただけでは、動作中のエージェントに反映されません','インスタンスロールに AdministratorAccess を付ける｜以前から設定していたログは届いているため、権限の不足ではなく、最小権限にも反します','VPC エンドポイントを作成する｜ほかのログは送信できているため、経路の問題ではありません','ロググループを手動で削除する｜既存のログが失われるだけで、新しい設定は読み込まれません'),
  q('みなと商店の EC2 で、CloudWatch エージェントのログに次の行がありました。どのように修正すべきですか。','インスタンスロールに CloudWatchAgentServerPolicy を付ける','PutLogEvents が許可されていないため、エージェント用のポリシーで許可します','EC2 のセキュリティグループで 443 番の受信を許可する｜送信先に接続した後に、権限の不足で拒否されているため、受信の設定は関係ありません','エージェントを最新のバージョンに更新する｜バージョンの問題ではなく、許可のエラーが表示されています','ロググループの保持期間を延ばす｜保存の日数の設定で、書き込みの許可は変わりません',
   code=code('','','','text','''
E! AccessDeniedException: User:
 arn:aws:sts::111122223333:assumed-role/minato-ec2/i-0abc
 is not authorized to perform: logs:PutLogEvents'''))])

D.case(9, '', wrong='NAT ゲートウェイでログを送る', right='VPC エンドポイントでログを送る',
 when='決済用のプライベートサブネットの確認',
 need='インターネットに接続できないサブネットから、CloudWatch Logs にログを送信したい',
 prob='VPC エンドポイントを作成したのに、エージェントの接続がタイムアウトする',
 key='「プライベートサブネットのエージェントがタイムアウト」→ logs と monitoring のエンドポイントと、443 の受信の許可',
 story='ほとんどの EC2 からログが届くようになりました。残ったのは、インターネットに接続できない、決済用のプライベートサブネットです。CloudWatch Logs のエンドポイントは作成済みですが、接続がタイムアウトしていました。',
 L=f('e ec2 決済の EC2|プライベートサブネット 0,0; n nat NAT を追加|外への経路 1,0!; c cloudwatch CloudWatch Logs|届くが要件に違反 2,0!', 'e>n! n>c!', '決済の環境から外に出る経路ができる'),
 R=f('e ec2 決済の EC2|プライベートサブネット 0,0; v endpoint エンドポイント|プライベート DNS 1,0; c cloudwatch CloudWatch Logs|届く 2,0; s sg SG|443 を許可 1,1', 'e>v v>c s>v'),
 mech=m('プライベートサブネットからログを送信する構成', 'e ec2 決済の EC2|エージェント 0,1; d r53 名前解決|プライベート IP か 2,0; l endpoint logs|ログの送信 2,1; m endpoint monitoring|メトリクスの送信 2,2; g sg SG|443 の受信 4,0; p iam ポリシー|操作を許可 4,1; c cloudwatch CloudWatch|届く 4,2',
   'e>d:1 d>g:2 e>l:3 l>p e>m:4 m>c', 'DNS の名前解決を確認する｜プライベート DNS が有効なら、logs のホスト名がプライベート IP アドレスに解決されます。','443 番ポートの受信を許可する｜エンドポイントのセキュリティグループで、EC2 からの受信を許可します。','logs エンドポイントでログを送る｜エンドポイントポリシーが、ログの書き込みを許可しているかを確認します。','monitoring でメトリクスを送る｜メトリクスには、logs とは別に、monitoring のエンドポイントが必要です。'),
 table=t('プライベートサブネットに必要なエンドポイント', '目的｜エンドポイント', '''ログの送信｜logs（インターフェイス）
メトリクスの送信｜monitoring（インターフェイス）
Parameter Store からの設定の取得｜ssm（インターフェイス）
Session Manager での接続｜ssm・ssmmessages
エージェントのパッケージの取得｜S3（ゲートウェイ）''', 0, '名前解決の確認には nslookup、接続の確認には curl -v https://logs.ap-northeast-1.amazonaws.com を使います。パブリック IP が返るときは、プライベート DNS か VPC の DNS の設定が無効です。'),
 quiz=[q('みなと商店のプライベートサブネットの EC2 から、CloudWatch Logs への送信がタイムアウトします。logs のインターフェイスエンドポイントは作成済みで、ホスト名はプライベート IP に解決されます。次に確認すべきことはどれですか。','エンドポイントのセキュリティグループが、EC2 からの 443 の受信を許可しているか','名前解決は正しいため、エンドポイントに届く通信が拒否されている可能性があります','NAT ゲートウェイのルートがあるか｜エンドポイントへの通信は VPC の中で完結し、NAT ゲートウェイは不要です','EC2 にパブリック IP アドレスがあるか｜プライベートな接続では、パブリック IP は不要です','CloudWatch Logs のロググループが存在するか｜ロググループの不足なら、タイムアウトではなくエラーの応答が返ります'),
  q('みなと商店のプライベートサブネットの EC2 から、ログは届きますが、メモリの使用率のメトリクスが届きません。VPC には logs、ssm、S3 のエンドポイントがあります。何を追加すべきですか。','monitoring のインターフェイスエンドポイント','メトリクスは、CloudWatch Logs とは別の monitoring のエンドポイントに送信されます','events のインターフェイスエンドポイント｜EventBridge への送信に使うもので、メトリクスの送信には使いません','DynamoDB のゲートウェイエンドポイント｜DynamoDB への接続のためのもので、CloudWatch には使いません','logs のエンドポイントをもう 1 つ｜ログはすでに届いており、メトリクスの送信先とは別です')])

D.case(10, '', wrong='キーポリシーを変えずにログを暗号化する', right='キーポリシーで CloudWatch Logs を許可する',
 when='ロググループを KMS で暗号化',
 need='ロググループをカスタマーマネージドキーで暗号化し、過去のログも読めるようにしたい',
 prob='新しいキーをロググループに関連付けようとすると、キーを使えないというエラーになる',
 key='「ロググループに KMS キーを関連付けられない」→ キーポリシーで logs のサービスを許可する',
 story='すべての EC2 のログが届くようになりました。監査の要件で、ロググループもカスタマーマネージドキーで暗号化します。ところが、新しいキーを関連付けると失敗し、古いキーを無効にした別のロググループでは、過去のログを読めなくなりました。',
 L=f('u users 担当者|キーを関連付け 0,0; k kms KMS キー|ログの許可なし 1,0!; c cloudwatch ロググループ|失敗・読めない 2,0!', 'u>k! k>c!', '古いキーを無効にすると過去のログも読めない'),
 R=f('u users 担当者|キーを関連付け 0,0; k kms KMS キー|logs を許可 1,0; c cloudwatch ロググループ|暗号化 2,0; o kms 古いキー|有効のまま残す 1,1', 'u>k k>c o>c'),
 mech=m('暗号化したロググループと KMS キーの関係', 'p iam キーポリシー|logs.リージョン 0,0; k kms 新しいキー|対称キー 2,0; g cloudwatch 新しいログ|新しいキーで暗号化 4,0; o kms 古いキー|無効にしない 2,2; h cloudwatch 過去のログ|古いキーで復号 4,2; u users 担当者|5 分ほど待つ 0,2',
   'p>k:1 k>g:2 o>h:3 u>o:4', 'キーポリシーで暗号化を許可する｜logs.ap-northeast-1.amazonaws.com に、暗号化と復号の操作を許可します。','ロググループにキーを関連付ける｜関連付けた後に届くログから、新しいキーで暗号化されます。','過去のログ用に古いキーを残す｜過去のログは古いキーで暗号化されたままのため、復号に古いキーが必要です。','キーの変更の反映を待つ｜キーを変更してから反映されるまで、5 分ほどかかることがあります。'),
 code=code('KMS','ロググループ用のキーポリシー','CloudWatch Logs に、特定のロググループの暗号化と復号だけを許可する、キーポリシーの一部','json','''
{
  "Effect": "Allow",
  "Principal": {"Service":
    "logs.ap-northeast-1.amazonaws.com"},
  "Action": ["kms:Encrypt", "kms:Decrypt",
    "kms:ReEncrypt*", "kms:GenerateDataKey*",
    "kms:Describe*"],
  "Resource": "*",
  "Condition": {"ArnEquals": {
    "kms:EncryptionContext:aws:logs:arn":
     "arn:aws:logs:ap-northeast-1:111122223333:log-group:pay"
  }}
}''', (4,'リージョン名を含むサービスプリンシパルです。ロググループのリージョンと違うと、許可されません。'), (5,'暗号化と復号の両方の操作を許可します。'), (10,'暗号化コンテキストで、対象のロググループを限定します。')),
 table=t('ロググループの暗号化の仕様', '項目｜仕様', '''使えるキー｜対称の KMS キーだけ
関連付ける前のログ｜以前の方法で暗号化されたまま
キーを無効にしたとき｜そのキーで暗号化したログを読めない
ログを検索する利用者｜kms:Decrypt の権限も必要
キーの関連付けを解除したとき｜以後のログは、CloudWatch Logs の既定の方法で暗号化''', 2, 'キーの削除は、過去のログの保持期間が終わってからスケジュールします。「急にログが読めなくなった」という問題では、キーの無効化・削除のスケジュール・キーポリシーの変更を確認します。'),
 quiz=[q('みなと商店は、カスタマーマネージドキーをロググループに関連付けようとしましたが、「指定されたキーは存在しないか、CloudWatch Logs で使用できない」というエラーになります。キーは同じリージョンの有効な対称キーです。どうすべきですか。','キーポリシーで、logs.リージョン名.amazonaws.com に暗号化と復号の操作を許可する','CloudWatch Logs がキーを使えるように、サービスプリンシパルを許可する必要があります','担当者の IAM ポリシーに logs:PutLogEvents を追加する｜ログの書き込みの権限で、キーの使用の許可にはなりません','キーを非対称キーで作り直す｜CloudWatch Logs は対称キーだけに対応しています','キーの自動ローテーションを有効にする｜キーマテリアルを更新する設定で、キーの使用の許可は変わりません'),
  q('みなと商店は、ロググループの KMS キーを新しいキーに変え、古いキーを無効にしました。その後、先月のログを検索できません。どうすべきですか。','古いキーを有効に戻し、先月のログの保持期間が終わるまで残す','先月のログは古いキーで暗号化されているため、復号に古いキーが必要です','ロググループに新しいキーをもう一度関連付ける｜過去のログは暗号化し直されず、読めないままです','先月のログを、新しいキーで上書きする｜CloudWatch Logs の保存済みのログは、利用者が上書きできません','ログの検索に Logs Insights ではなくライブテールを使う｜新しく届くログを見る機能で、過去のログの復号はできません')])

D.case(11, '', wrong='ログの送信側の IAM ポリシーだけを直す', right='ログの送信先のポリシーで組織を許可する',
 when='ログの転送先をログ用アカウントに変更',
 need='すべてのアカウントのログを、ログ用アカウントの Kinesis に転送したい',
 prob='新しいアカウントだけ、サブスクリプションフィルターの作成が拒否される',
 key='「別アカウントへのサブスクリプションが AccessDenied」→ 送信先のアクセスポリシー',
 story='暗号化したログも読めるようになりました。監視センターへの転送のため、各アカウントのログをログ用アカウントの Kinesis に送っています。先月追加したアカウントだけ、サブスクリプションフィルターを作成できませんでした。',
 L=f('n cloudwatch 新しいアカウント|フィルターを作成 0,0; d cloudwatch 送信先|許可の一覧にない 1,0!; k kinesis Kinesis|届かない 2,0!', 'n>d! d>k!', '送信側の IAM ポリシーは正しい'),
 R=f('n cloudwatch 新しいアカウント|フィルターを作成 0,0; d cloudwatch 送信先|組織 ID で許可 1,0; k kinesis Kinesis|届く 2,0; r iam ロール|logs から引き受け 1,1', 'n>d d>k r>d'),
 mech=m('クロスアカウントのサブスクリプションの構成', 'a cloudwatch 注文のアカウント|フィルター 0,0; n cloudwatch 新しいアカウント|フィルター 0,2; d cloudwatch 送信先|アクセスポリシー 2,1; r iam ロール|kinesis:PutRecord 2,2; k kinesis Kinesis|ログ用アカウント 4,1; x onprem 監視センター|SIEM 4,2; o orgs 組織 ID|aws:PrincipalOrgID 2,0',
   'a>d:1 n>d o>d:2 r>d:3 d>k:4 k>x', 'サブスクリプションフィルターを作る｜送信側のロググループで、送信先の ARN を指定します。','アクセスポリシーで組織を許可する｜送信先のアクセスポリシーに組織 ID を書くと、新しいアカウントも許可されます。','送信先のロールに書き込みを許可する｜CloudWatch Logs は、このロールを引き受けて Kinesis に書き込みます。','Kinesis にログを転送する｜フィルターに一致したログは、gzip 形式で圧縮されて届きます。'),
 code=code('CloudWatch Logs','送信先のアクセスポリシー','ログ用アカウントの送信先に付ける、サブスクリプションフィルターの登録を許可するポリシーの一部','json','''
{
  "Effect": "Allow",
  "Principal": "*",
  "Action": "logs:PutSubscriptionFilter",
  "Resource":
  "arn:aws:logs:ap-northeast-1:444455556666:destination:siem",
  "Condition": {"StringEquals": {
    "aws:PrincipalOrgID": ["o-a1b2c3d4e5"]
  }}
}''', (4,'サブスクリプションフィルターの登録を許可する操作です。'), (5,'ログ用アカウントにある送信先の ARN です。'), (8,'組織の中のアカウントだけに限定します。')),
 table=t('転送されないときの確認', '症状｜確認すること', '''フィルターの作成が拒否される｜送信先のアクセスポリシー
作成できるが、ログが届かない｜送信先のロールの権限と信頼ポリシー
一部のログだけ届く｜フィルターパターンが一致しているか
ログが遅れる・失われる｜Kinesis のシャードの数とスロットリング
サブスクリプションを設定できない｜ログクラスが Standard かどうか''', 0, '送信に失敗したログは、最大 24 時間再試行されます。DeliveryErrors と DeliveryThrottling のメトリクスで失敗を監視します。転送先の Lambda 関数が転送元のロググループに出力すると、転送が無限に続くため注意します。'),
 quiz=[q('みなと商店の新しいアカウントで、ログ用アカウントの送信先を指定したサブスクリプションフィルターを作成すると、拒否されます。既存のアカウントでは作成できます。今後アカウントが増えても対応できる方法はどれですか。','送信先のアクセスポリシーを、aws:PrincipalOrgID の条件で組織全体を許可する形に変更する','新しいアカウントが組織に参加すると、ポリシーを変更しなくても登録できます','新しいアカウントの Kinesis のシャードを増やす｜登録の許可の問題で、処理の量とは関係ありません','ログ用アカウントのルートユーザーのアクセスキーを各アカウントに配る｜長期で強力な認証情報を共有することになり、避けるべき方法です','送信側のロググループの保持期間を延ばす｜ログの保存の日数が変わるだけで、登録の許可は変わりません'),
  q('みなと商店は、別のアカウントへのサブスクリプションフィルターを作成できましたが、Kinesis にレコードが 1 件も届きません。ログは出力され、フィルターパターンは空です。最初に確認すべきことはどれですか。','送信先に設定したロールの、kinesis:PutRecord の権限と信頼ポリシー','CloudWatch Logs は、このロールを引き受けて Kinesis に書き込みます','送信側のロググループの名前の長さ｜名前の長さは、転送の動作に影響しません','ロググループのメトリクスフィルターの数｜件数を数える別の機能で、転送には影響しません','送信側のアカウントの CloudTrail の証跡｜API の記録の設定で、ログの転送とは関係ありません')])

D.case(12, '', wrong='SNS のメール設定だけを調べる', right='SNS と KMS のポリシーを修正する',
 when='SNS トピックを暗号化した週',
 need='EventBridge のルールに一致した GuardDuty の検出結果を、必ず通知したい',
 prob='SNS トピックを KMS で暗号化した後、イベントはルールに一致しているのに、通知が届かない',
 key='「ルールに一致するが、SNS に届かない」→ トピックポリシーと、KMS キーポリシーの events の許可',
 story='ログの転送も直りました。最後は、通知とアラームの確認です。先週 SNS トピックを暗号化してから、GuardDuty のテストの検出結果が誰にも届いていませんでした。担当者はメールの受信設定だけを調べていました。',
 L=f('g guardduty GuardDuty|テストの検出結果 0,0; e eventbridge EventBridge|一致している 1,0; s sns 暗号化した SNS|許可がない 2,0!', 'g>e e>s!', 'メールの設定には問題がない'),
 R=f('g guardduty GuardDuty|検出結果 0,0; e eventbridge EventBridge|一致 1,0; s sns 暗号化した SNS|届く 2,0; k kms KMS キー|events を許可 2,1; q sqs 失敗の保管|デッドレターキュー 1,1', 'g>e e>s k>s e>q'),
 mech=m('EventBridge から暗号化した SNS に届く条件', 'g guardduty GuardDuty|検出結果 0,0; r eventbridge ルール|TriggeredRules 2,0; f cloudwatch 呼び出しの失敗|FailedInvocations 2,2; t sns SNS トピック|トピックポリシー 4,0; k kms KMS キー|キーポリシー 4,2; d sqs デッドレターキュー|失敗を保管 0,2',
   'g>r:1 r>t:2 k>t:3 r>f:4 f>d', 'ルールに一致した回数を確認する｜TriggeredRules が増えなければ、イベントパターンが間違っています。','トピックポリシーで送信を許可する｜events.amazonaws.com に、SNS トピックへの sns:Publish を許可します。','キーポリシーで暗号化を許可する｜トピックの KMS キーで、events.amazonaws.com に Decrypt と GenerateDataKey を許可します。','失敗したイベントを SQS に保存する｜FailedInvocations を監視し、失敗したイベントはデッドレターキューに保存します。'),
 code=code('KMS','暗号化したトピックのキーポリシー','EventBridge が、暗号化した SNS トピックに送信できるようにする、キーポリシーの一部','json','''
{
  "Sid": "AllowEventBridge",
  "Effect": "Allow",
  "Principal": {
    "Service": "events.amazonaws.com"
  },
  "Action": [
    "kms:Decrypt",
    "kms:GenerateDataKey"
  ],
  "Resource": "*"
}''', (5,'EventBridge のサービスを許可します。CloudWatch アラームなら cloudwatch.amazonaws.com です。'), (8,'暗号化したトピックに送信するには、この 2 つの操作の許可が必要です。')),
 table=t('アラートが届かないときに見る場所', '段階｜確認すること', '''イベントがルールに一致したか｜TriggeredRules・イベントパターン
ターゲットに渡せたか｜FailedInvocations・デッドレターキュー
Lambda 関数を呼び出せたか｜関数のリソースベースのポリシー
SNS が受け取れたか｜トピックポリシー・KMS のキーポリシー
受信者に届いたか｜サブスクリプションの確認・フィルターポリシー''', 3, 'SNS の AWS マネージドキー alias/aws/sns は、キーポリシーを変更できません。EventBridge や CloudWatch アラームから暗号化したトピックに送信するには、カスタマーマネージドキーを使います。'),
 quiz=[q('みなと商店は、SNS トピックをカスタマーマネージドキーで暗号化しました。その後、イベントは EventBridge のルールに一致していますが、トピックに通知が届きません。トピックポリシーは events.amazonaws.com を許可しています。どうすべきですか。','KMS のキーポリシーで、events.amazonaws.com にキーの使用を許可する','暗号化したトピックに送信するには、kms:Decrypt と kms:GenerateDataKey の許可も必要です','EventBridge のルールをもう 1 つ作成する｜キーの許可がないことは変わらないため、2 つ目のルールからも届きません','サブスクリプションのプロトコルを SMS に変更する｜トピックに届く前に失敗しているため、受信の方法を変えても解決しません','GuardDuty の抑制ルールを削除する｜ルールに一致しているため、検出結果は EventBridge に届いています'),
  q('みなと商店は、EventBridge のルールから Lambda 関数を呼び出す構成を CLI で作成しました。TriggeredRules と FailedInvocations が同じ数だけ増えます。原因として最も考えられるものはどれですか。','関数のリソースベースのポリシーで、events.amazonaws.com からの呼び出しを許可していない','コンソールでは許可が自動で追加されますが、CLI では add-permission で追加する必要があります','イベントパターンが間違っている｜間違っていれば一致せず、TriggeredRules は増えません','関数の実行ロールに events の権限がない｜実行ロールは関数が使う権限で、呼び出しの許可には使われません','関数のメモリが不足している｜関数は呼び出されてから失敗するため、呼び出しの失敗にはなりません')])

D.case(13, '', wrong='アラームのしきい値だけを下げる', right='アラームのディメンションを修正する',
 when='アラーム 60 個の確認',
 need='一度も ALARM 状態にならないアラームを、正しく動作させたい',
 prob='アラームが INSUFFICIENT_DATA のままで、しきい値を下げても変わらない',
 key='「アラームが INSUFFICIENT_DATA のまま」→ アラームの名前空間・ディメンション・期間をメトリクスに合わせる',
 story='通知の経路は直りました。アラームを 1 つずつ試すと、8 個は INSUFFICIENT_DATA のまま変わりません。担当者はしきい値を下げていましたが、アラームは存在しないメトリクスを評価していました。',
 L=f('m cloudwatch メトリクス|AutoScalingGroup 別 0,0; a cloudwatch アラーム|InstanceId を指定 1,0!; u users 担当者|しきい値を下げる 2,0!', 'm>a! u>a!', '終了した EC2 の ID を見ている'),
 R=f('m cloudwatch メトリクス|AutoScalingGroup 別 0,0; a cloudwatch アラーム|同じ条件で指定 1,0; s sns SNS|通知 2,0; t sdk テスト|SetAlarmState 1,1', 'm>a a>s t>a'),
 mech=m('メトリクスの名前空間とディメンションの照合', 'f cloudwatch メトリクスフィルター|既定値と条件 0,0; n cloudwatch 名前空間|CloudTrailMetrics 2,0; d cloudwatch ディメンション|組み合わせも同じ 4,0; p cloudwatch 期間と統計|60 秒・合計 4,2; a cloudwatch アラーム|OK か ALARM 2,2; t sdk SetAlarmState|通知を試す 0,2',
   'f>n:1 n>d:2 d>p:3 p>a t>a:4', 'メトリクスフィルターを確認する｜フィルターパターンが実際のログに一致し、メトリクスが作成されているかを確認します。','名前とディメンションを合わせる｜名前空間とメトリクス名、ディメンションの組み合わせを完全に一致させます。','アラームの期間を合わせる｜アラームの期間がデータの届く間隔より短いと、データが足りなくなります。','SetAlarmState で通知を試す｜アラームを一時的に ALARM 状態にして、通知が届くかを確認します。'),
 table=t('アラームが期待どおりに動かない原因', '症状｜原因と対応', '''ずっと INSUFFICIENT_DATA｜名前空間・ディメンションの不一致
ときどき INSUFFICIENT_DATA｜期間が短い・データが途切れる
しきい値を超えても ALARM にならない｜評価期間・統計（平均か合計か）
ALARM だが通知がない｜アクションの有効化・トピックの許可
メトリクスフィルターの値が 0｜パターンの誤り・作成前のログは対象外''', 0, 'メトリクスは、ディメンションの組み合わせごとに区別されます。InstanceId だけのメトリクスと、InstanceId と AutoScalingGroupName の両方を持つメトリクスは、別のメトリクスです。'),
 quiz=[q('みなと商店のアラームは、作成してからずっと INSUFFICIENT_DATA です。CloudWatch の画面では、同じ名前のメトリクスに値があります。最初に確認すべきことはどれですか。','アラームの名前空間とディメンションが、値のあるメトリクスと完全に一致しているか','ディメンションが 1 つでも違うと、データのない別のメトリクスを評価します','しきい値が高すぎないか｜しきい値の問題なら、データを評価して OK になります','SNS トピックのサブスクリプションが確認済みか｜通知の配信の問題で、アラームの状態には影響しません','アラームのアクションが有効か｜アクションの設定で、データの不足の状態とは関係ありません'),
  q('みなと商店は、コンソールのサインインの失敗を数えるメトリクスフィルターを作成しました。テストで 5 回サインインに失敗しても、値が 0 のままです。フィルターパターンは次のとおりです。原因はどれですか。','エラーメッセージの文字列が、実際のログの値と一致していない','CloudTrail の実際の値は Failed authentication で、文字列は完全に一致する必要があります','eventName を条件に使えない｜JSON のログでは、項目名を指定した条件を書けます','メトリクスに独自の名前空間を使っている｜独自の名前空間を使えるため、値が 0 の原因にはなりません','ロググループの保持期間が長すぎる｜保存の日数の設定で、数える条件には影響しません',
   code=code('','','','text','''
{ ($.eventName = "ConsoleLogin") &&
  ($.errorMessage = "Login failed") }'''))])

D.case(14, '', wrong='Config の評価がない状態を正常と判断する', right='Config の記録の停止を検出する',
 when='ログと通知の確認を自動化',
 need='AWS Config や GuardDuty の停止を、自動で検出したい',
 prob='AWS Config の記録が止まったアカウントで、評価がないことを正常と判断していた',
 key='「検出サービスや記録の停止を検出して元に戻す」→ EventBridge で停止を検出し、SCP で停止を禁止する',
 story='月に 1 回の確認で、たくさんの問題を直しました。最後に、開発アカウントで AWS Config の記録が 3 週間止まっていたことが分かりました。担当者は、検出結果が 0 件だったため、問題がないと判断していました。',
 L=f('c config AWS Config|記録が停止 0,0!; h securityhub Security Hub CSPM|結果が更新されない 1,0!; u users 担当者|正常だと判断 2,0!', 'c>h! h>u!', '停止に気付くのは月 1 回の確認だけ'),
 R=f('c cloudtrail CloudTrail|StopConfiguration 0,0; e eventbridge EventBridge|停止を検出 1,0; s sns SNS|すぐに通知 2,0; f ssm Automation|記録を再開 2,1; o orgs SCP|停止を禁止 0,1', 'c>e e>s e>f o>c'),
 mech=m('検出サービスの停止を防止し、通知する構成', 'o orgs SCP|停止の操作を拒否 0,0; i iam 例外のロール|変更できる 0,2; t cloudtrail CloudTrail|停止の API 2,0; e eventbridge EventBridge|イベントを一致 4,0; s sns SNS|担当者に通知 4,2; a ssm Automation|記録を再開 2,2',
   'o>t:1 i>t t>e:2 e>s:3 s>a:4', 'SCP で記録や証跡の停止を拒否する｜管理用のロール以外による、記録や証跡の停止と削除の操作を拒否します。','EventBridge で停止を検出する｜StopConfigurationRecorder や StopLogging、DeleteDetector の呼び出しに、ルールを一致させます。','SNS で担当者に通知する｜重大な変更として、すぐにセキュリティ担当へ通知します。','Automation で記録を再開する｜ランブックで記録を再開し、停止していた期間を記録します。'),
 code=code('EventBridge','検出の停止に気付くルール','AWS Config・CloudTrail・GuardDuty を停止する API の呼び出しに一致する、EventBridge のイベントパターン','json','''
{
  "source": ["aws.config", "aws.cloudtrail",
             "aws.guardduty"],
  "detail-type": ["AWS API Call via CloudTrail"],
  "detail": {
    "eventName": [
      "StopConfigurationRecorder",
      "DeleteConfigurationRecorder",
      "StopLogging", "DeleteTrail",
      "DeleteDetector",
      "DisassociateFromAdministratorAccount"
    ]
  }
}''', (4,'CloudTrail が記録した API の呼び出しを受け取ります。'), (7,'AWS Config の記録を停止する API です。'), (9,'CloudTrail の証跡を停止・削除する API です。'), (10,'GuardDuty を無効にする API です。')),
 table=t('検出そのものが止まる原因', '症状｜確認すること', '''Config の評価が古い｜記録の状態・記録するリソースの種類
Security Hub CSPM のコントロールが「データなし」｜Config の記録
GuardDuty の検出結果がない｜リージョンと保護プランの有効化
Inspector の結果がない｜SSM エージェント・スキャンの対象
Macie の結果がない｜バケットの KMS キーの許可''', 0, '「検出結果がない」には、問題がない場合と、検出していない場合の 2 つがあります。GuardDuty の「サンプル検出結果の生成」を使うと、通知の経路まで定期的に試せます。'),
 quiz=[q('みなと商店は、メンバーアカウントの管理者が CloudTrail や AWS Config の記録を停止することを、組織全体で防ぎたいと考えています。どの方法が適切ですか。','SCP で、管理用のロール以外による停止と削除の操作を拒否する','SCP は、メンバーアカウントのルートユーザーも含めて、使える権限の上限を決めます','各アカウントの管理者に、停止しないように通知する｜操作を技術的に防げず、誤操作も起きます','各アカウントの IAM ユーザーに MFA を設定する｜本人の確認は強くなりますが、停止の操作はできてしまいます','CloudWatch のダッシュボードで記録の状態を表示する｜状態を見られるだけで、停止は防げません'),
  q('みなと商店の Security Hub CSPM で、あるアカウントの多くのコントロールが「データなし」と表示されます。ほかのアカウントは正常です。最初に確認すべきことはどれですか。','そのアカウントとリージョンの、AWS Config の記録の状態と、記録するリソースの種類','多くのコントロールは AWS Config のルールで評価されるため、記録がないと結果も出ません','そのアカウントの GuardDuty の重大度のしきい値｜脅威の検出の設定で、コントロールの評価とは関係ありません','そのアカウントの S3 バケットの数｜リソースの数の問題ではなく、評価そのものが行われていません','Security Hub CSPM のホームリージョンの名前｜ほかのアカウントの結果は正常に集まっているため、集約の設定は原因ではありません')])

G_ = 'https://docs.aws.amazon.com/'
D.src = [('SCS-C03 試験ガイド', GUIDE)] + [(a, G_ + b) for a, b in [
 ('Lambda のログ','lambda/latest/dg/monitoring-cloudwatchlogs.html'),
 ('API Gateway のログの設定','apigateway/latest/developerguide/set-up-logging.html'),
 ('Route 53 ヘルスチェックの判定','Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html'),
 ('ヘルスチェッカーの IP 範囲','Route53/latest/DeveloperGuide/dns-failover-router-firewall-rules.html'),
 ('CloudFront の標準ログ v2','AmazonCloudFront/latest/DeveloperGuide/standard-logging.html'),
 ('CloudFront の従来の標準ログ','AmazonCloudFront/latest/DeveloperGuide/standard-logging-legacy-s3.html'),
 ('CloudTrail の S3 バケットポリシー','awscloudtrail/latest/userguide/create-s3-bucket-policy-for-cloudtrail.html'),
 ('VPC フローログのトラブルシューティング','vpc/latest/userguide/flow-logs-troubleshooting.html'),
 ('ALB のアクセスログの有効化','elasticloadbalancing/latest/application/enable-access-logging.html'),
 ('CloudWatch エージェントのトラブルシューティング','AmazonCloudWatch/latest/monitoring/troubleshooting-CloudWatch-Agent.html'),
 ('ロググループの KMS での暗号化','AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html'),
 ('アカウントをまたぐサブスクリプション','AmazonCloudWatch/latest/logs/CreateDestination.html'),
 ('EventBridge のトラブルシューティング','eventbridge/latest/userguide/eb-troubleshooting.html'),
 ('CloudTrail のイベントのアラーム','awscloudtrail/latest/userguide/cloudwatch-alarms-for-cloudtrail.html'),
 ('CloudWatch アラームと欠落データ','AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html'),
 ('Security Hub CSPM とは','securityhub/latest/userguide/what-is-securityhub.html'),
]]
D.checked = '2026-12-22'
D.h1 = ('ログと通知が届かない原因を、', '権限と設定から特定する')
D.lead = 'Lambda・API Gateway・CloudFront・CloudTrail・VPC フローログ・CloudWatch エージェント・EventBridge・KMS'
D.zones = [('ログを出すもの', 0, 0, 1, 2), ('保存先', 2, 0, 3, 2), ('通知', 4, 0, 5, 2)]
D.arch = [
 A('hc','r53','ヘルスチェック',0,0,[3],'接続を拒否され異常','IP 範囲を許可'), A('cf','cloudfront','CloudFront',1,0,[4],'S3 への配信に失敗','標準ログ v2 で配信'),
 A('ag','apigw','会員 API',0,1,[2],'ログ用ロールが未設定','ログ用ロールを設定'), A('la','lambda','Lambda 関数',1,1,[1],'ログの権限がない','実行ロールを修正'),
 A('ec','ec2','EC2・決済用',0,2,[8,9],'ログを送信できない','エージェントとエンドポイントを修正'), A('vp','vpcsvc','新しい VPC',1,2,[6],'Access error','信頼ポリシーを修正'),
 A('s3','s3','ログアーカイブ',2,0,[5,7],'書き込みを拒否','ポリシーと暗号化を修正'), A('ct','cloudtrail','CloudTrail',3,0,[],'',''),
 A('cw','cloudwatch','CloudWatch Logs',2,1,[10],'KMS キーの許可がない','キーポリシーで許可'), A('ds','kinesis','ログ用アカウント',3,1,[11],'転送を拒否','組織 ID で許可'),
 A('cg','config','AWS Config',2,2,[14],'記録が停止','停止を検出して再開'), A('al','cloudwatch','アラーム',3,2,[13],'データ不足のまま','ディメンションを修正'),
 A('eb','eventbridge','EventBridge・SNS',4,1,[12],'暗号化した SNS に届かない','キーポリシーで許可'), A('us','users','セキュリティ担当',5,1,[],'','')]
D.links = [('hc','cf'),('cf','s3'),('ct','s3'),('ag','la'),('la','cw'),('ec','cw'),('vp','cw'),('cw','ds'),('cg','al'),('al','eb'),('eb','us')]
D.links.remove(('ec','cw'))
D.links.append(('ec','vp'))
D.now_title = '権限と設定の誤りで、ログと通知が届かない'
D.now_note = 'みなと商店の月 1 回の確認で見つかった問題の一覧です。ログを出力するサービス、ログの保存先の S3 と CloudWatch Logs、EventBridge からの通知に、権限か設定の誤りがあります。原因の多くは、IAM ロール、リソースベースのポリシー、KMS のキーポリシーの許可の不足と、パスや名前の不一致です。「ケース1」などの札は、その問題を扱うケースの番号です。'
D.goal_title = '権限と設定を直し、ログと通知が届くようにする'
D.goal_note = 'タスク1.3の完成図です。各サービスのログは、正しいロールとポリシーで、S3 と CloudWatch Logs に届きます。暗号化したロググループと SNS トピックでは、キーポリシーで AWS のサービスにキーの使用を許可しています。AWS Config などの記録の停止は、EventBridge が検出し、セキュリティ担当に通知します。'
D.end_note = 'タスク1.3では、ログや通知が届かない原因を、動作、IAM ロールの権限、リソースベースのポリシー、KMS のキーポリシー、名前とパスの順に確認しました。原因は、Lambda では実行ロール、API Gateway ではアカウント設定、CloudFront と CloudTrail ではバケットへの書き込みの許可、VPC フローログでは信頼ポリシーでした。CloudWatch エージェントでは設定の読み込みと VPC エンドポイント、SNS の通知ではトピックポリシーとキーポリシー、アラームではディメンションを直しました。最後に、AWS Config などの記録の停止を、EventBridge が自動で検出するようにしました。'
D.svcs = [('lambda','AWS Lambda','実行ロールの権限で、CloudWatch Logs にログを出力する'),('apigw','Amazon API Gateway','アカウント設定のロールで、実行ログとアクセスログを出力する'),('cloudfront','Amazon CloudFront','標準ログとリアルタイムログを出力する'),('r53','Amazon Route 53','世界各地のヘルスチェッカーから、エンドポイントの状態を確認する'),('cloudtrail','AWS CloudTrail','API の呼び出しを記録し、S3 への配信エラーを証跡の状態に示す'),('s3','Amazon S3','バケットポリシーでログの書き込みを許可する'),
 ('vpcsvc','VPC フローログ','通信を記録し、配信に失敗した原因を Access error などの状態で示す'),('cloudwatch','Amazon CloudWatch','エージェントでログを集め、ロググループに保存し、アラームで通知する'),('kms','AWS KMS','キーポリシーで、AWS のサービスにキーの使用を許可する'),('eventbridge','Amazon EventBridge','イベントパターンに一致したイベントを、SNS などのターゲットに送る'),('sns','Amazon SNS','トピックポリシーで許可したサービスの通知を、メールなどで配信する'),('config','AWS Config','リソースの設定を記録し、ルールで評価する（記録が止まると、評価も止まる）')]
D.closing = [('ログを書き込む権限を確認する','IAM ロール・リソースベースのポリシー・キーポリシー'),('ログの送信先と設定の反映を確認する','パス・ロググループ名・リージョン・fetch-config'),('AWS Config や CloudTrail の停止を検出する','EventBridge・SCP・通知の定期的なテスト')]
D.next = '分野 2 インシデント対応'
D.terms = {}
D.codelab = {(8, 2): '-a status', (8, 9): 'amazon-cloudwatch-agent.log'}      # コードの説明の見出し。(ケース, 行) → 見出し
