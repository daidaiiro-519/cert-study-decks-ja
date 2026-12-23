#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DEA-C01 分野4 その4（タスク 4.4 監査のためのログの準備）。作り方： python3 tools/make/dea_4d.py
図は dea_4d_fig.py、完成図とページの題・補足は tools/detail/src/dea-4d.txt。"""
from dea_common import *
import arch, archfig, dea_4d_fig as X
U = 'https://docs.aws.amazon.com/'
C = '#6D28D9'
D = dea('dea-4d', '分野4 その4', '監査のためのログの準備', ('監査ログの準備：', '記録・保護・分析'), facts=facts(5))
D.terms({
 'イベント履歴': 'CloudTrail が、どのアカウントにも最初から残している、過去 90 日の管理イベントの記録',
 '証跡': 'CloudTrail の記録を、S3 のバケットに届け続ける設定',
 '管理イベント': 'AWS のリソースを作る・変える・消すなどの操作の記録',
 'データイベント': 'S3 のオブジェクトの読み書きや、Lambda の実行など、リソースの中のデータへの操作の記録。既定では残らない',
 'CloudTrail Lake': 'CloudTrail の記録をためて、SQL で調べる機能。2026 年 5 月 31 日から、新しい利用者は使い始められない',
 'イベントデータストア': 'CloudTrail Lake で、記録をためる入れ物。中の記録は変えられない',
 'ダイジェストファイル': 'CloudTrail が作る、ログファイルのハッシュの一覧。変えられていないかを確かめるのに使う',
 'S3 オブジェクトロック': '決めた期間、オブジェクトを消すことも上書きすることもできなくする S3 の機能',
 'ロググループ': 'CloudWatch Logs で、保存期間や権限を共にするログのまとまり',
 '保持期間': 'ログを残しておく長さ。過ぎると自動で消える',
 'Logs Insights': 'CloudWatch Logs Insights。CloudWatch Logs のログを、専用の言葉ですぐに検索・集計する機能',
 'サブスクリプションフィルター': 'CloudWatch Logs に届いたログを、条件で選んで、ほかのサービスへすぐに送る設定',
 'データ保護ポリシー': 'CloudWatch Logs に届いたログから、カード番号などを見つけて隠す設定',
 'パーティション射影': '表のパーティションの場所を、設定した規則から計算する Athena の機能。登録の手間がない',
 'OpenSearch Service': 'Amazon OpenSearch Service。全文検索と、ログの可視化をするサービス',
 'OpenSearch Dashboards': 'OpenSearch のデータを、検索やグラフで見る画面',
 'ユーザーアクティビティログ': 'Redshift の監査ログの 1 つ。実行された SQL を残す',
 'S3DistCp': 'Amazon EMR で、S3 の大量のファイルを並列にコピーし、まとめる機能',
 'ドメイン': 'OpenSearch Service で、検索のためのサーバーをまとめた単位', 'エージェント': 'ここでは、サーバーに入れておき、ログを送り続けるプログラム', 'スキャン': 'ここでは、Athena が S3 からデータを読むこと。料金はこの量で決まる',
 'TB': 'テラバイト。データの大きさの単位', 'パラメータグループ': 'データベースの設定をまとめたもの。Redshift ではクラスターに付ける', '同時実行数': 'Lambda の関数が、同時に動いている数', '整合性': 'ここでは、ログが届いたときのまま変わっていないこと',
 'ログアーカイブのアカウント': 'ログだけを集めて置く、専用の AWS アカウント',
}, no=('Key', 'Action', 'Condition', 'Resource', 'Name', 'Table', '一覧', 'Type', 'Args', 'レポート', '公開', 'コンテキスト', 'ディスク', 'ローカル', '調査', 'エディタ'))
D.terms({  # 共通の説明が、このデッキの意味と違う語
 'コンプライアンスモード': 'S3 オブジェクトロックの保持モード。保持期間が終わるまで、ルートユーザーを含む誰も、オブジェクトのバージョンを上書き・削除できない',
 'インスタンス': 'Amazon EC2 で実行する仮想サーバー',
 'インデックス': 'OpenSearch Service で、検索の対象になるドキュメントをまとめた単位',
}, no=('duration', 'オプション', 'テンプレート', 'パターン', '実行環境', '統合', '送信先', '検出結果', 'インストール', 'インフラ', 'バージョン', 'ステートメント', 'Apache', '保持', 'メモリ', 'フィールド'))
archfig.use(D, {n: dict(cmp=f['cmp']) for n, f in X.F.items()}, C)
def M(n, title, steps):
    """ケース n の「構成と流れ」のページ"""
    return dict(title=title, steps=steps, svg=X.mech(n, title, steps, C))
D.front('CloudTrail・CloudTrail Lake・CloudWatch Logs・Logs Insights・Athena・OpenSearch Service・Redshift の監査ログ・EMR・タスク 4.4', 'タスク 4.4 の 5 項目を 12 ケースで',
 'AWS Certified Data Engineer - Associate（DEA-C01）の分野 4「データのセキュリティとガバナンス」のうち、タスク 4.4「監査のためにログを準備する」の 5 つのスキルを扱います。認可と暗号化が正しく使われているかを、ログで確認できるようにします。',
 'DEA-C01 は、採点される 50 問と採点されない 15 問の、合わせて 65 問です。合格は 1,000 点中 720 点で、全体の点で決まります。このデッキでは、タスク 4.4 の 5 つのスキルを 12 のケースで扱います。',
 '監査ログの準備は、**記録・保護・分析**の 3 つに分かれる',
 [('1. ログの記録', 'blue', 'cloudtrail:CloudTrail|API の呼び出し -- cwlogs:CloudWatch Logs|アプリケーション', ['AWS API の呼び出しは CloudTrail が、アプリケーションのログは CloudWatch Logs が記録します。', 'S3 のデータイベントと、Redshift で実行された SQL は、設定しないと記録されません。']),
  ('2. ログの保護', 'purple', 'cloudtrail:組織の証跡|全アカウント -> s3:S3 バケット|オブジェクトロック', ['証跡のログは、ログアーカイブアカウントに集約します。', '整合性の検証で、ログの改ざんを検出します。', 'ログの中の個人情報は、データ保護ポリシーでマスクします。']),
  ('3. ログの分析', 'green', 's3:長期保存のログ|数年分 -> athena:Athena|SQL', ['CloudWatch Logs のログは、Logs Insights で検索します。', 'S3 に長期保存したログは、Athena の SQL で分析します。', '全文検索とダッシュボードには、OpenSearch Service を使います。'])],
 '監査ログの準備は、記録・保護・分析の 3 つに分けて考えます。問題文の課題が「記録されていない」「改ざんや漏えいのおそれがある」「検索に時間がかかる」のどれかを読み取ると、使うサービスが決まります。')

D.task('4.4', '監査のためのログの準備', 'タスク 4.4。API の呼び出しとアプリケーションのログを記録・保護し、監査のために分析する',
 'タスク 4.4 は「監査のためにログを準備する」です。みなと商店は、前のデッキで認可と暗号化を設定しました。この章では、その設定が正しく使われているかを、ログで確認できるようにします。')
D.items([
 ('4.4-S1', 'Use AWS CloudTrail to track API calls.', 'AWS CloudTrail を使用して API コールを追跡する'),
 ('4.4-S2', 'Use Amazon CloudWatch Logs to store application logs.', 'Amazon CloudWatch Logs を使用してアプリケーションログを保存する'),
 ('4.4-S3', 'Use AWS CloudTrail Lake for centralized logging queries.', 'AWS CloudTrail Lake を使用して、一元化されたログにクエリを実行する'),
 ('4.4-S4', 'Analyze logs by using AWS services (for example, Athena, CloudWatch Logs Insights, Amazon OpenSearch Service).', 'AWS のサービスを使用してログを分析する（Athena・CloudWatch Logs Insights・Amazon OpenSearch Service など）'),
 ('4.4-S5', 'Integrate various AWS services to perform logging (for example, Amazon EMR in cases of large volumes of log data).', 'さまざまな AWS のサービスを統合してログを処理する（大量のログデータの場合の Amazon EMR など）')])
D.goal('監査ログの記録・保護・分析の構成', arch.fig(X.goal_text(), '監査ログの記録・保護・分析の構成', (1240, 770), C), None,
 'みなと商店の完成図です。番号はケースの番号と同じです。API の呼び出しは、CloudTrail が記録します。S3 の証跡は Athena で、イベントデータストアは CloudTrail Lake で検索します。アプリケーションとデータベースのログは、CloudWatch Logs に集約します。検索には Logs Insights と OpenSearch Service を、長期保存には Data Firehose と S3 を使います。',
 back_title='12 ケースを反映した監査ログの構成', back_note='12 のケースの設計を反映した構成です。問題文の課題が、記録・保護・分析のどれに当たるかを決めてから、対応する番号のケースを確認します。')
D.services([
 ('cloudtrail', 'AWS CloudTrail', 'AWS API の呼び出しを記録する。証跡を作成すると、S3 に継続的に配信する'),
 ('cloudtrail', 'CloudTrail Lake', 'イベントデータストアに集約したイベントを SQL で分析する。2026 年 5 月 31 日に新規の受付を終了'),
 ('cwlogs', 'Amazon CloudWatch Logs', 'アプリケーションと AWS のサービスのログを集約し、保持期間を決めて保存する'),
 ('cwlogs', 'CloudWatch Logs Insights', 'CloudWatch Logs のログを、専用のクエリ言語で対話的に検索・集計する'),
 ('athena', 'Amazon Athena', 'S3 に保存したログを、サーバーレスの SQL で分析する'),
 ('opensearch', 'Amazon OpenSearch Service', 'ログを全文検索し、OpenSearch Dashboards で可視化する'),
 ('firehose', 'Amazon Data Firehose', 'CloudWatch Logs などから届くデータを、S3 などにほぼリアルタイムで配信する'),
 ('redshift', 'Amazon Redshift の監査ログ', '接続、ユーザーの変更、実行された SQL を、CloudWatch Logs か S3 に記録する'),
 ('emr', 'Amazon EMR', 'Spark や Hadoop のクラスターで、大量のログを並列に処理する')], '監査ログの機能')

# ---------- ケース 1
D.case('イベント履歴だけで 1 年前の操作を探す', 'CloudTrail の組織の証跡で全アカウントの操作を記録する', '1 年以上前の操作も、全アカウント・全リージョンから調べられるようにしたい',
 problem='イベント履歴に表示されるのは、過去 90 日間の管理イベントだけです。それより前の操作は、証跡を作成していないと調べられません',
 key='「90 日より前の API の呼び出し」「すべてのアカウントとリージョン」→ 組織の証跡を作成し、S3 に配信する',
 story='前のデッキで、みなと商店の暗号化は整いました。年末の監査で「去年の 6 月に、古い売上のテーブルを削除したのは誰か」と聞かれます。担当者が CloudTrail のイベント履歴を開くと、表示されるのは過去 90 日間の操作だけでした。',
 mech=M(1, '**証跡**は、全アカウントの API の呼び出しを S3 に配信する', [
  'CloudTrail は、AWS API の呼び出しをイベントとして記録します。コンソール、CLI、SDK、AWS のサービスからの呼び出しが対象です。',
  '組織の証跡を管理アカウントで作成すると、すべてのアカウントのイベントが 1 つの S3 バケットに届きます。平均で約 5 分かかります。',
  'メンバーアカウントは、組織の証跡を表示できますが、変更も削除もできません。',
  'イベント履歴は、証跡を作成しなくても無料で使えます。ただし、90 日を過ぎたイベントは表示されません。']),
 code=dict(title='全アカウント・全リージョンの**証跡**を AWS CLI で作成する', sec='AWS CloudTrail ・ 組織の証跡', cap='管理アカウントで、組織の証跡を作成し、記録を開始する AWS CLI のコマンド',
  src='aws cloudtrail create-trail \\\n  --name minato-org-trail \\\n  --s3-bucket-name minato-audit-logs \\\n  --is-organization-trail \\ ①\n  --is-multi-region-trail \\ ②\n  --enable-log-file-validation\n\naws cloudtrail start-logging \\ ③\n  --name minato-org-trail',
  notes=[('組織の証跡にする', 'AWS Organizations のすべてのアカウントが対象になります。今後追加するアカウントも含まれます。'), ('全リージョンを対象にする', 'CLI の既定は、単一リージョンの証跡です。コンソールで作成した証跡は、常に全リージョンが対象です。'), ('記録を開始する', 'CLI で作成した証跡は、start-logging を実行するまで記録を開始しません。')]),
 quiz=[dict(q='40 個の AWS アカウントのすべてのリージョンで、API の呼び出しの記録を 5 年間保存する必要があります。アカウントは今後も増えます。運用上のオーバーヘッドが最も少ない方法はどれですか。', a='管理アカウントで、全リージョンを対象にした組織の証跡を作成し、専用の S3 バケットに配信する',
   w=[('イベント履歴を、90 日ごとにコンソールからダウンロードする', 'アカウントとリージョンの数だけ、手作業が続きます。'), ('アカウントごとに、証跡を手動で作成する', '新しいアカウントで、作成を忘れるおそれがあります。'), ('CloudWatch のメトリクスを、5 年間保存する', 'API を呼び出した人が、メトリクスには記録されません。')], why='組織の証跡は、新しいアカウントも自動で対象にします。S3 に配信したログは、削除するまで残ります。'),
  dict(q='AWS CLI で証跡を作成しました。東京リージョンの API の呼び出しは記録されますが、大阪リージョンの呼び出しは記録されません。原因はどれですか。', a='全リージョンを対象にするオプションを指定せずに作成した',
   w=[('大阪リージョンが、CloudTrail に対応していない', '誤りです。CloudTrail は、大阪リージョンでも使えます。'), ('S3 バケットが、東京リージョンにある', '原因ではありません。ほかのリージョンのログも、同じバケットに配信できます。'), ('イベント履歴の 90 日間を過ぎた', '原因ではありません。証跡のログは、90 日を過ぎても残ります。')], why='CLI の既定は、単一リージョンの証跡です。全リージョンを対象にするには、`--is-multi-region-trail` を指定します。')],
 skills=['S1'], kw=('90 日より前の操作、全アカウント・全リージョンの記録', 'CloudTrail の組織の証跡', '記録'),
 src=[('CloudTrail のしくみ', U + 'awscloudtrail/latest/userguide/how-cloudtrail-works.html')])

# ---------- ケース 2
D.case('既定の証跡でオブジェクトの読み取りを探す', 'S3 のデータイベントでオブジェクトの読み取りを記録する', '給与のファイルを、誰がいつ読み取ったかを監査したい',
 problem='証跡が既定で記録するのは、管理イベントだけです。オブジェクトの読み取りや書き込みは、データイベントを有効にしないと記録されません',
 key='「S3 のオブジェクトを誰が読み取ったか」「GetObject の記録がない」→ CloudTrail のデータイベントを有効にする',
 story='ケース1 で、全アカウントの API の呼び出しが S3 に残るようになりました。監査の担当者は、次に「先月、給与のファイルを読み取った人」を調べます。ところが、証跡のログには GetObject のイベントが 1 件もありませんでした。',
 mech=M(2, '証跡は、**管理イベント**と**データイベント**を分けて記録する', [
  'バケットの作成やバケットポリシーの変更は、管理イベントです。証跡は、既定で管理イベントを記録します。',
  'GetObject などのオブジェクトの操作は、データイベントです。証跡で有効にしたものだけが記録されます。',
  '高度なイベントセレクターで、対象のバケットと、読み取りか書き込みかを指定します。記録の件数と料金を抑えられます。',
  'データイベントは、イベント履歴には表示されません。S3 に配信されたログを、Athena などで検索します。']),
 code=dict(title='給与のバケットの**読み取り**だけをデータイベントで記録する', sec='AWS CloudTrail ・ 高度なイベントセレクター', cap='証跡に、管理イベントと、給与のバケットの読み取りを記録させる AWS CLI のコマンド',
  src='aws cloudtrail put-event-selectors \\\n  --trail-name minato-org-trail \\\n  --advanced-event-selectors \'[\n  {"Name": "management",\n   "FieldSelectors": [\n    {"Field":"eventCategory","Equals":["Management"]}]}, ①\n  {"Name": "payroll-read",\n   "FieldSelectors": [\n    {"Field":"eventCategory","Equals":["Data"]}, ②\n    {"Field":"resources.type",\n     "Equals":["AWS::S3::Object"]},\n    {"Field":"readOnly","Equals":["true"]},\n    {"Field":"resources.ARN", ③\n     "StartsWith":["arn:aws:s3:::minato-payroll/"]}]}\n]\'',
  notes=[('管理イベントを指定する', 'put-event-selectors は、前の設定を上書きします。書き忘れると、管理イベントが記録されなくなります。'), ('データイベントを指定する', 'resources.type で S3 のオブジェクトを、readOnly で読み取りの操作を対象にします。'), ('対象のバケットを ARN で絞る', '給与のバケットだけを記録し、データイベントの料金を抑えます。')]),
 quiz=[dict(q='CloudTrail の証跡には、S3 のバケットポリシーの変更が記録されています。しかし、オブジェクトのダウンロードは記録されていません。どうしますか。', a='証跡で、対象のバケットの S3 のデータイベントを有効にする',
   w=[('証跡を、全リージョンの証跡に変更する', '原因が違います。リージョンが原因なら、バケットポリシーの変更も記録されません。'), ('イベント履歴で、GetObject を検索する', '検索しても見つかりません。イベント履歴に、データイベントは表示されません。'), ('S3 バージョニングを有効にする', 'オブジェクトのバージョンが残るだけで、読み取った人は分かりません。')], why='オブジェクトのダウンロード（GetObject）は、データイベントです。証跡の既定では記録されません。'),
  dict(q='すべてのバケットのデータイベントを有効にしたところ、CloudTrail の料金が大きく増えました。監査に必要なのは、給与のバケットの読み取りだけです。どうしますか。', a='高度なイベントセレクターで、給与のバケットの読み取りだけを対象にする',
   w=[('証跡の記録を停止し、監査の前にだけ開始する', '停止している間のイベントが記録されません。'), ('ログのバケットの暗号化を無効にする', '料金が増えた原因と関係がありません。増えたのは、データイベントの件数です。'), ('すべてのデータイベントを無効にする', '給与のファイルを読み取った人が分からなくなります。')], why='高度なイベントセレクターでは、バケット、プレフィックス、読み取りか書き込みかを条件に指定できます。')],
 skills=['S1'], kw=('S3 のオブジェクトを読み取った人の監査', 'CloudTrail のデータイベント', '記録'),
 src=[('S3 の CloudTrail のイベントの記録を有効にする', U + 'AmazonS3/latest/userguide/enable-cloudtrail-logging-for-s3.html')])

# ---------- ケース 3
D.case('管理者が削除できるバケットにログを置く', '整合性の検証とオブジェクトロックで証跡のログを保護する', '証跡のログが改ざんされていないことを、監査で証明したい',
 problem='管理者が、自分の操作を記録したログを削除できます。改ざんや削除を検出する方法もなく、監査の証拠として使えません',
 key='「ログの改ざんを検出」→ ログファイルの整合性の検証。「保持期間中の削除を防ぐ」→ S3 オブジェクトロック',
 story='ケース2 で、給与のファイルの読み取りも記録されるようになりました。監査の担当者は、続けて「このログが後から書き換えられていないことを、証明できますか」と尋ねます。ログのバケットは管理アカウントにあり、管理者なら誰でもファイルを削除できる状態でした。',
 mech=M(3, '**整合性の検証**で改ざんを検出し、**オブジェクトロック**で削除を防ぐ', [
  'CloudTrail が、証跡のログファイルを S3 に配信します。',
  'ログファイルの整合性の検証を有効にすると、ログファイルのハッシュを記録したダイジェストファイルが、1 時間ごとに署名付きで配信されます。',
  'validate-logs コマンドが、ログファイルとダイジェストファイルを照合します。配信後の変更と削除を検出できます。',
  '整合性の検証は、削除を防ぐ機能ではありません。S3 オブジェクトロックと、ログアーカイブアカウントを組み合わせます。']),
 code=dict(title='validate-logs コマンドで、証跡のログの**変更と削除**を検出する', sec='AWS CloudTrail ・ ログファイルの整合性の検証', cap='組織の証跡のログのうち、1 つのアカウントの 1 日分を検証する AWS CLI のコマンドと、その結果',
  src='$ aws cloudtrail validate-logs \\\n    --trail-arn $TRAIL_ARN \\\n    --account-id 111122223333 \\ ①\n    --start-time 2026-12-01T00:00:00Z \\\n    --end-time   2026-12-02T00:00:00Z\n\nLog file  s3://minato-audit-logs/AWSLogs/...json.gz\n          INVALID: hash value doesn\'t match ②\n\n24/24 digest files valid\n287/288 log files valid, 1/288 log files INVALID ③',
  notes=[('アカウント ID を指定する', '組織の証跡では、検証するアカウントの ID が必須です。証跡の ARN と開始時刻も必須です。'), ('変更されたログファイル', 'ダイジェストファイルに記録されたハッシュと一致しません。'), ('検証結果の集計', '1 個のファイルが変更されています。削除されたファイルは、INVALID: not found と表示されます。')]),
 quiz=[dict(q='監査人に、CloudTrail のログファイルが、配信後に変更も削除もされていないことを証明します。どの機能を使いますか。', a='証跡でログファイルの整合性の検証を有効にし、validate-logs コマンドで検証する',
   w=[('ログのバケットを SSE-KMS で暗号化する', '読み取れる人を制限できますが、変更されていないことは証明できません。'), ('ログを S3 Glacier のストレージクラスに移行する', 'ストレージ料金が下がるだけで、改ざんは検出できません。'), ('CloudTrail Insights を有効にする', 'API の呼び出し量やエラー率の異常を検出する機能です。')], why='整合性の検証は、ログファイルのハッシュを署名付きのダイジェストファイルに記録します。配信後の変更と削除を検出できます。'),
  dict(q='規制により、監査ログを 7 年間保存し、その間は管理者でも削除できないようにする必要があります。どうしますか。', a='ログのバケットで、S3 オブジェクトロックのコンプライアンスモードを 7 年間に設定する',
   w=[('証跡で、整合性の検証を有効にする', '削除を検出できますが、削除は防げません。'), ('バケットポリシーで、DeleteObject を拒否する', '管理者がバケットポリシーを変更すれば、削除できます。'), ('ライフサイクルルールで、7 年後に削除する', '7 年より前の削除は防げません。')], why='コンプライアンスモードでは、保持期間が終わるまで、ルートユーザーでもオブジェクトのバージョンを削除できません。')],
 skills=['S1'], kw=('ログファイルが改ざんされていないことの証明', 'CloudTrail のログファイルの整合性の検証', '保護'),
 src=[('CloudTrail のセキュリティのベストプラクティス', U + 'awscloudtrail/latest/userguide/best-practices-security.html'), ('AWS CLI でのログファイルの検証', U + 'awscloudtrail/latest/userguide/cloudtrail-log-file-validation-cli.html'), ('S3 オブジェクトロック', U + 'AmazonS3/latest/userguide/object-lock.html')])

# ---------- ケース 4
D.case('アカウントごとにイベント履歴を検索する', 'CloudTrail Lake の SQL で全アカウントの操作を分析する', '1 人の担当者の操作を、全アカウントから 1 回のクエリで調べたい',
 problem='イベント履歴は、アカウントとリージョンごとに分かれています。40 個のアカウントを順に検索すると時間がかかり、見落としも起きます',
 key='「複数のアカウントのイベントを 1 か所で SQL」→ CloudTrail Lake（試験の範囲。新規の受付は 2026 年 5 月に終了）',
 story='ケース3 で、証跡のログは監査の証拠として使えるようになりました。監査の当日、「退職した担当者が、最後の 1 か月に行った操作をすべて見せてほしい」と頼まれます。みなと商店は、組織のイベントデータストアを去年から使っています。それでも担当者は、イベント履歴をアカウントごとに検索していました。',
 mech=M(4, 'CloudTrail Lake は、全アカウントのイベントを**イベントデータストア**に集約する', [
  '組織のイベントデータストアに、すべてのアカウントとリージョンのイベントを集約します。保存したイベントは変更できません。',
  'SQL の SELECT 文で検索します。クエリの料金は、スキャンしたデータ量で決まります。',
  'クエリの結果は、S3 バケットに保存できます。',
  '保持期間の上限は、料金オプションで決まります。約 10 年か、約 7 年です。',
  '2026 年 5 月 31 日に、新規の受付を終了しました。新しく始めるときは、CloudWatch か、S3 の証跡と Athena を使います。']),
 code=dict(title='担当者の操作を、**全アカウント**から集計する CloudTrail Lake の SQL', sec='AWS CloudTrail Lake ・ クエリ', cap='FROM 句にイベントデータストアの ID を指定し、CloudTrail Lake のクエリエディタで実行する SQL',
  src="SELECT recipientAccountId, awsRegion, ①\n       eventSource, eventName, count(*) AS times\nFROM   $EDS_ID ②\nWHERE  userIdentity.arn LIKE '%/tanaka'\n  AND  eventTime > '2026-11-01 00:00:00' ③\n  AND  eventTime < '2026-12-01 00:00:00'\nGROUP  BY recipientAccountId, awsRegion,\n          eventSource, eventName\nORDER  BY times DESC",
  notes=[('アカウントとリージョンの列', '1 回のクエリで、すべてのアカウントとリージョンの件数を集計します。'), ('イベントデータストアの ID', 'テーブル名の代わりに指定します。'), ('eventTime で期間を絞る', 'スキャンするデータ量が減り、クエリの料金が下がります。')]),
 table=dict(title='CloudTrail のイベントは、**保存先**に合わせて検索方法を選ぶ', sec='CloudTrail のイベントの検索方法', head=('検索方法', '検索の対象', '向いている使い方'), hi=(1,), rows=[('イベント履歴', '過去 90 日間の管理イベント', '最近の操作を、コンソールですぐに確認する'), ('CloudTrail Lake', 'イベントデータストア', '全アカウントのイベントを SQL で分析する（新規の受付は終了）'), ('Athena', 'S3 に配信された証跡のログ', '数年分のログを SQL で分析する。テーブルの定義が必要'), ('Logs Insights', 'CloudWatch Logs に送信した証跡のログ', '最近のイベントを検索し、アラームと組み合わせる')]),
 quiz=[dict(q='組織のイベントデータストアを、以前から利用しています。ある IAM ユーザーの操作を、テーブルの定義も ETL も用意せずに、全アカウントから SQL で集計します。どうしますか。', a='CloudTrail Lake で、イベントデータストアに SELECT 文を実行する',
   w=[('アカウントごとに、イベント履歴をコンソールで検索する', '全アカウントを 1 回で集計できません。'), ('証跡のログを Redshift に COPY してから集計する', 'テーブルの定義とデータのロードが必要です。'), ('CloudWatch のメトリクスで、ユーザーごとの件数を確認する', '操作したユーザーと API の名前が、メトリクスには記録されません。')], why='CloudTrail Lake は、イベントデータストアに集約したイベントを、テーブルを定義せずに SQL で検索できます。')],
 skills=['S3', 'S1'], kw=('全アカウントの CloudTrail のイベントを 1 か所で SQL', 'CloudTrail Lake（新規の受付は終了）', '分析'),
 src=[('CloudTrail Lake', U + 'awscloudtrail/latest/userguide/cloudtrail-lake.html'), ('CloudTrail Lake の提供の変更', U + 'awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html')])

# ---------- ケース 5
D.case('アプリケーションログを EC2 のディスクにだけ残す', 'CloudWatch Logs にアプリケーションログを集約する', 'EC2 インスタンスが終了した後も、変換処理が失敗した原因を調べたい',
 problem='EC2 インスタンスのディスクに書いたログは、スケールインで一緒に削除されます。終了後に、失敗の原因を調べられません',
 key='「アプリケーションログを一元的に保存」「インスタンスの終了後もログを調べる」→ CloudWatch Logs に送信する',
 story='ケース4 で、AWS API の呼び出しは全アカウントから検索できるようになりました。その週、夜間の変換処理が失敗します。朝に確認すると、処理をしていた EC2 インスタンスは Auto Scaling で終了していて、ディスクのログも残っていませんでした。',
 mech=M(5, '**CloudWatch Logs** への送信方法は、実行環境ごとに異なる', [
  'EC2 には、CloudWatch エージェントをインストールします。設定ファイルで指定したログを、継続的に送信します。',
  'Lambda は、関数の標準出力とロガーの出力を、自動で送信します。',
  'Glue 5.0 は、すべてのジョブのログをリアルタイムに送信します。4.0 以前は、継続的なログ記録を有効にします。',
  'どの実行環境でも、ログの書き込みを許可する IAM ロールが必要です。権限がないと、処理が成功してもログは届きません。']),
 code=dict(title='Glue のロガーで、**key=value 形式**のログを出力する', sec='AWS Glue ・ ジョブのログ', cap='売上のデータの行数と失敗の理由を、CloudWatch Logs に出力する Glue のジョブの Python',
  src='from awsglue.context import GlueContext\nfrom pyspark.context import SparkContext\n\nglue = GlueContext(SparkContext())\nlog = glue.get_logger() ①\n\ndf = glue.spark_session.read.parquet(SRC)\nbad = df.filter("amount < 0").count()\nlog.info(f"job=sales rows={df.count()}") ②\nif bad > 100:\n    msg = f"job=sales status=FAILED bad={bad}"\n    log.error(msg) ③\n    raise ValueError(msg)',
  notes=[('Glue のロガー', '出力は、ロググループ /aws-glue/jobs/error に届きます。'), ('key=value 形式で出力する', 'Logs Insights の parse で、フィールドを抽出しやすくなります。'), ('失敗の理由を出力する', 'ジョブを停止する前に、不正な行の件数を記録します。')]),
 quiz=[dict(q='Auto Scaling で増減する EC2 インスタンスで、データの変換処理を動かしています。インスタンスの終了後も、アプリケーションログを調べられるようにします。どうしますか。', a='CloudWatch エージェントをインストールし、ログを CloudWatch Logs に継続的に送信する',
   w=[('インスタンスの終了時に、ログを S3 にコピーする', '障害で突然停止すると、コピーが実行されません。'), ('CloudTrail の証跡を作成する', 'API の呼び出しの記録です。アプリケーションログは記録されません。'), ('ルートボリュームのサイズを大きくする', '既定では、インスタンスの終了とともに削除されます。')], why='CloudWatch エージェントは、処理の実行中からログを送信します。インスタンスが突然停止しても、送信済みのログは残ります。'),
  dict(q='Lambda 関数の実行は成功しています。しかし、CloudWatch Logs にログが 1 件も届きません。どこを確認しますか。', a='関数の実行ロールに、CloudWatch Logs への書き込み権限があるか',
   w=[('関数のメモリが足りているか', '実行が成功していることと合いません。メモリが不足すると、関数の実行が失敗します。'), ('CloudTrail の証跡があるか', 'API の呼び出しの記録です。アプリケーションログの送信とは関係がありません。'), ('関数の同時実行数が上限に達していないか', '実行が成功していることと合いません。上限に達すると、関数の呼び出しがスロットリングされます。')], why='実行ロールに logs:CreateLogStream や logs:PutLogEvents の権限がないと、関数が成功してもログは届きません。')],
 skills=['S2'], kw=('インスタンスの終了後も、アプリケーションログを調べる', 'CloudWatch Logs（CloudWatch エージェント）', '記録'),
 src=[('CloudWatch Logs とは', U + 'AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html'), ('Glue のジョブのログ', U + 'glue/latest/dg/monitor-continuous-logging.html')])

# ---------- ケース 6
D.case('CloudWatch Logs のログを無期限で保持する', 'CloudWatch Logs の保持期間を設定し、S3 に長期保存する', 'ログの保存費用を抑えながら、社内の規程で決められた 5 年間は保存したい',
 problem='ロググループの保持期間は、既定では「失効しない」です。検索しないログも残り続け、ストレージ料金が増え続けます',
 key='「CloudWatch Logs の費用を抑える」「ログを数年間保存」→ 保持期間を設定し、Data Firehose で S3 に配信する',
 story='ケース5 で、すべての処理のログが CloudWatch Logs に集まるようになりました。3 か月後、担当者は CloudWatch Logs の料金が増え続けていることに気づきます。3 年前のテストのログまで、すべて残っていました。',
 mech=M(6, '直近の検索は **CloudWatch Logs**、長期保存は **S3** に分ける', [
  'サブスクリプションフィルターで、対象のログを Data Firehose にリアルタイムに送信します。',
  'Data Firehose が、ログを一定の量か時間でまとめて S3 に配信します。古いログは、ライフサイクルで S3 Glacier に移行します。',
  'S3 へのエクスポートは、過去のログを 1 回だけ取り出す方法です。AWS は、継続的なアーカイブには推奨していません。',
  '保持期間は、ロググループごとに 1 日から 10 年の間で設定します。期間を過ぎたログは、自動で削除されます。']),
 code=dict(title='**保持期間**と、Firehose への**サブスクリプションフィルター**を設定する', sec='Amazon CloudWatch Logs ・ 保持期間', cap='ロググループの保持期間を 90 日にし、ログを Data Firehose に送信する AWS CLI のコマンド',
  src='aws logs put-retention-policy \\\n  --log-group-name /aws-glue/jobs/error \\\n  --retention-in-days 90 ①\n\naws logs put-subscription-filter \\\n  --log-group-name /aws-glue/jobs/error \\\n  --filter-name to-s3-archive \\\n  --filter-pattern "" \\ ②\n  --destination-arn $FIREHOSE_ARN \\ ③\n  --role-arn $CWL_TO_FIREHOSE_ROLE',
  notes=[('保持期間を 90 日にする', '90 日を過ぎたログは、自動で削除されます。'), ('すべてのログを送信する', '空のフィルターパターンは、すべてのログに一致します。ERROR と書くと、ERROR を含むログだけになります。'), ('送信先を指定する', 'S3 に配信する Data Firehose のストリームの ARN です。')]),
 quiz=[dict(q='CloudWatch Logs のストレージ料金が増え続けています。ログを検索するのは直近の 90 日分だけですが、規制で 5 年間の保存が必要です。費用を抑えるには、どうしますか。', a='Data Firehose で S3 に継続的に配信し、ロググループの保持期間を 90 日に設定する',
   w=[('ロググループの保持期間を 5 年に設定する', '規制は守れますが、検索しないログのストレージ料金もかかり続けます。'), ('ロググループを 90 日ごとに削除する', '5 年間の保存の要件を満たせません。'), ('S3 へのエクスポートを、毎日手動で実行する', 'エクスポートできるまでに最大 12 時間かかり、手作業も続きます。')], why='検索する 90 日分だけを CloudWatch Logs に保持し、長期保存は料金の低い S3 で行います。')],
 skills=['S2', 'S5'], kw=('CloudWatch Logs の費用の削減と、数年間の保存', '保持期間の設定と、Data Firehose から S3 への配信', '保護'),
 src=[('CloudWatch Logs とは', U + 'AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html'), ('S3 へのログのエクスポート', U + 'AmazonCloudWatch/latest/logs/S3Export.html'), ('サブスクリプションフィルター', U + 'AmazonCloudWatch/latest/logs/SubscriptionFilters.html')])

# ---------- ケース 7
D.case('個人情報を含むログをそのまま表示する', 'CloudWatch Logs のデータ保護で個人情報をマスクする', '運用の担当者に、ログの中のカード番号とメールアドレスを見せたくない',
 problem='アプリケーションがログに書いた個人情報は、ログの閲覧権限がある全員に表示されます。ロググループを暗号化しても、表示は変わりません',
 key='「ログの中の機密データ」「自動で検出してマスク」→ CloudWatch Logs のデータ保護ポリシー',
 story='ケース6 で、ログの保存費用は下がりました。監査の担当者が注文の処理のログを開くと、お客様のメールアドレスとカード番号が表示されます。失敗の原因を調べやすいように、アプリケーションがリクエストの全文をログに書いていました。',
 mech=M(7, 'データ保護ポリシーは、ログの**すべての出力先**で機密データをマスクする', [
  'ロググループにデータ保護ポリシーを設定し、検出するデータ識別子（メールアドレス、カード番号など）を選びます。',
  '一致した値は、Logs Insights の結果、メトリクスフィルター、サブスクリプションフィルターの送信先でマスクされます。',
  'logs:Unmask を許可された担当者だけが、元の値を表示できます。',
  '検出した件数は、メトリクス LogEventsWithFindings に記録されます。CloudWatch アラームで通知できます。',
  'ポリシーを設定する前に取り込んだログは、マスクされません。']),
 code=dict(title='データ保護ポリシーには、**Audit** と **Deidentify** の両方を書く', sec='Amazon CloudWatch Logs ・ データ保護ポリシー', cap='メールアドレスとカード番号をマスクする、ロググループのデータ保護ポリシー',
  src='{ "Name": "mask-customer-data",\n  "Version": "2021-06-01",\n  "Statement": [\n   {"Sid": "audit",\n    "DataIdentifier": [ ①\n     "arn:aws:dataprotection::aws:data-identifier/EmailAddress",\n     "arn:aws:dataprotection::aws:data-identifier/CreditCardNumber"],\n    "Operation": {"Audit": {"FindingsDestination": {}}}}, ②\n   {"Sid": "redact",\n    "DataIdentifier": [\n     "arn:aws:dataprotection::aws:data-identifier/EmailAddress",\n     "arn:aws:dataprotection::aws:data-identifier/CreditCardNumber"],\n    "Operation": {"Deidentify": {"MaskConfig": {}}}} ③\n  ] }',
  notes=[('データ識別子', '検出するデータの種類です。2 つのステートメントに、同じデータ識別子を指定します。'), ('Audit：検出結果の記録', '検出結果の送信先を指定します。空のままでも設定できます。'), ('Deidentify：マスク', '検出した値を、表示や送信のときにマスクします。')]),
 quiz=[dict(q='注文の処理のログに、メールアドレスが含まれています。アプリケーションのコードは変更できません。運用の担当者には値を見せず、調査の担当者だけが元の値を確認できるようにします。どうしますか。', a='ロググループにデータ保護ポリシーを設定し、調査の担当者にだけ logs:Unmask を許可する',
   w=[('ロググループを、KMS キーで暗号化する', '表示は変わりません。ログの閲覧権限がある担当者には、元の値が表示されます。'), ('運用の担当者から、ログの閲覧権限を外す', '失敗の原因を調べられなくなります。'), ('Macie で、ロググループをスキャンする', 'ロググループをスキャンできません。Macie の対象は、S3 のオブジェクトです。')], why='データ保護ポリシーは、一致した値だけをマスクします。logs:Unmask の権限があれば、元の値を表示できます。'),
  dict(q='ロググループに、今日データ保護ポリシーを設定しました。昨日のログを検索すると、メールアドレスがマスクされずに表示されます。原因はどれですか。', a='マスクされるのは、ポリシーの設定後に取り込んだログだけである',
   w=[('ポリシーの反映に、7 日間かかる', '誤りです。設定後に取り込んだログは、7 日間待たなくてもマスクされます。'), ('昨日のログは、別のリージョンに保存されている', '誤りです。ロググループのログは、同じリージョンに保存されます。'), ('Logs Insights は、マスクに対応していない', '誤りです。Logs Insights の検索結果でもマスクされます。')], why='機密データは、ログの取り込み時に検出されます。設定前に取り込んだログには、ポリシーが適用されません。')],
 skills=['S2'], kw=('ログの中の個人情報を、自動で検出してマスク', 'CloudWatch Logs のデータ保護ポリシー', '保護'),
 src=[('機密性の高いログデータをマスキングで保護する', U + 'AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html'), ('SNS のメッセージデータ保護の提供の変更', U + 'sns/latest/dg/sns-message-data-protection-availability-change.html')])

# ---------- ケース 8
D.case('ログをダウンロードして手元で検索する', 'Logs Insights でジョブの失敗を検索・集計する', '昨夜から増えたジョブの失敗を、すぐに検索して集計したい',
 problem='数百万行のログをダウンロードして手元で検索すると、時間がかかります。障害の対応中に、原因のログをすぐに見つけられません',
 key='「CloudWatch Logs のログを対話的に検索・集計」「追加のインフラは不要」→ CloudWatch Logs Insights',
 story='ケース7 で、個人情報を気にせずにログを確認できるようになりました。月曜日の朝、夜間のジョブのどれかが失敗を繰り返しています。担当者は、12 個のロググループを 1 つずつ開いて、ログをダウンロードし始めました。',
 mech=M(8, 'Logs Insights は、**filter・parse・stats** をパイプでつないで集計する', [
  '対象のロググループと期間を選びます。filter で、ERROR を含む行に絞ります。',
  'parse で、メッセージから job と status のフィールドを抽出します。JSON 形式のログでは、フィールドが自動で検出されます。',
  'stats と bin で、5 分ごと、ジョブごとに件数を集計します。',
  '結果をグラフにし、CloudWatch のダッシュボードに追加します。クエリの料金は、スキャンしたデータ量で決まります。']),
 code=dict(title='ジョブの失敗を **5 分ごと**に集計する Logs Insights のクエリ', sec='CloudWatch Logs Insights ・ クエリ', cap='12 個のロググループと昨夜の期間を選んで、コンソールで実行するクエリ',
  src='fields @timestamp, @message, @logStream, @log\n| filter @message like /ERROR/ ①\n| parse @message "job=* status=*" ②\n    as job, status\n| stats count(*) as errors ③\n    by bin(5m), job\n| sort errors desc\n| limit 20',
  notes=[('filter で行を絞る', 'ERROR を含むログだけを、次のコマンドに渡します。'), ('parse でフィールドを抽出する', '* に一致した値が、job と status のフィールドになります。'), ('stats で件数を集計する', 'bin(5m) は、時刻を 5 分ごとに区切ります。')]),
 quiz=[dict(q='次の Logs Insights のクエリの結果は、どれですか。', code='filter @type = "REPORT"\n| stats max(@duration) as longest by bin(1h)', a='1 時間ごとの、最も長い実行時間',
   w=[('1 時間ごとの、実行の回数', 'count(*) を使った場合の結果です。'), ('1 時間を超えた実行の一覧', 'bin(1h) の意味が違います。bin(1h) は、時刻を 1 時間ごとに区切る関数です。'), ('全期間で、最も長い実行時間', 'by bin(1h) を書かない場合の結果です。')], why='max(@duration) が最大の実行時間を求め、by bin(1h) が 1 時間ごとにグループ化します。'),
  dict(q='CloudWatch Logs の 10 個のロググループから、直近 1 時間のエラーをすぐに検索し、件数を集計します。サーバーもテーブルの定義も用意しません。どれを使いますか。', a='CloudWatch Logs Insights',
   w=[('S3 にエクスポートし、Athena で検索する', 'エクスポートに時間がかかり、テーブルの定義も必要です。'), ('OpenSearch Service のドメインを作成する', 'ドメインの作成と、ログの送信の設定が必要です。'), ('EMR のクラスターで、Spark を実行する', 'クラスターの起動が必要で、直近 1 時間の検索には向きません。')], why='Logs Insights は、CloudWatch Logs のログを、追加の設定なしで検索・集計できます。')],
 skills=['S4'], kw=('CloudWatch Logs のログを対話的に検索・集計', 'CloudWatch Logs Insights', '分析'),
 src=[('Logs Insights のサンプルクエリ', U + 'AmazonCloudWatch/latest/logs/CWL_QuerySyntax-examples.html')])

# ---------- ケース 9
D.case('パーティションなしで 3 年分のログをスキャンする', 'Athena のパーティション射影で証跡のスキャン量を減らす', '3 年分の証跡のログから、1 日分の操作だけを低い料金で調べたい',
 problem='パーティションのないテーブルでは、WHERE 句で日付を絞っても、Athena は 3 年分のログをすべてスキャンします。時間も料金も増えます',
 key='「S3 の CloudTrail のログを SQL で」「スキャン量を減らす」「パーティションの登録は不要」→ Athena のパーティション射影',
 story='ケース8 で、CloudWatch Logs のログはすぐに検索できるようになりました。次は、S3 に 3 年分ある証跡のログです。監査の担当者が、去年の 6 月 3 日の操作を Athena で調べると、1 回のクエリで数 TB をスキャンしていました。',
 mech=M(9, '**パーティション射影**は、日付の条件から S3 の場所を計算する', [
  'WHERE 句に、パーティション列（日付）の条件を書きます。証跡のログは、年/月/日のプレフィックスに分かれています。',
  'Athena が、テーブルのプロパティに設定した規則から、パーティションの場所を計算します。',
  '該当する日のプレフィックスだけを読み取ります。スキャン量が減り、料金も下がります。',
  '新しい日のパーティションを登録する必要がありません。毎日増えるログに向いています。']),
 code=dict(title='証跡のログのテーブルに**パーティション射影**を設定する', sec='Amazon Athena ・ パーティション射影', cap='CloudTrail のテーブルの定義（ログの列と入出力の形式は省略）と、1 日分だけを検索する SQL',
  src="CREATE EXTERNAL TABLE cloudtrail_logs ( ... )\nPARTITIONED BY (`timestamp` string) ①\nROW FORMAT SERDE\n 'org.apache.hive.hcatalog.data.JsonSerDe'\nLOCATION 's3://minato-audit-logs/AWSLogs/...'\nTBLPROPERTIES (\n 'projection.enabled'='true', ②\n 'projection.timestamp.type'='date',\n 'projection.timestamp.format'='yyyy/MM/dd',\n 'projection.timestamp.range'='2023/01/01,NOW',\n 'storage.location.template'=\n   's3://minato-audit-logs/AWSLogs/.../${timestamp}');\n\nSELECT eventtime, useridentity.arn, eventname\nFROM   cloudtrail_logs\nWHERE  \"timestamp\" = '2025/06/03' ③\n  AND  eventname = 'DeleteTable';",
  notes=[('パーティション列を定義する', '日付の列で、テーブルをパーティションに分けます。'), ('パーティション射影を有効にする', '型・形式・範囲と、S3 の場所のテンプレートを指定します。'), ('パーティション列の条件を書く', 'この条件がないと、2023 年からのすべてのログをスキャンします。')]),
 table=dict(title='ログの分析サービスは、**ログの保存先と使い方**で選ぶ', sec='ログの分析サービスの選び方', head=('サービス', 'ログの保存先', '向いている使い方'), hi=(1,), rows=[('Logs Insights', 'CloudWatch Logs', '障害の対応中に、対話的に検索・集計する'), ('Athena', 'S3', '長期保存したログを、必要なときに SQL で分析する'), ('OpenSearch Service', 'OpenSearch Service のインデックス', '全文検索と、常に表示するダッシュボード'), ('EMR', 'S3・HDFS', '大量のログを、分析の前にまとめて変換する'), ('CloudTrail Lake', 'イベントデータストア', '全アカウントのイベントを SQL で分析する（新規の受付は終了）')]),
 quiz=[dict(q='S3 に 3 年分ある CloudTrail のログを、月に数回、SQL で分析します。スキャンするデータ量を減らし、毎日のパーティションの登録もなくします。どうしますか。', a='Athena のテーブルにパーティション射影を設定し、日付の条件を付けてクエリを実行する',
   w=[('Redshift のクラスターに、すべてのログを COPY する', '月に数回の分析のために、クラスターの料金がかかり続けます。'), ('パーティションのない Athena のテーブルで、LIMIT 100 を付ける', '返す行数を制限するだけです。スキャンするデータ量は、減らないことがあります。'), ('毎晩、Lambda で ALTER TABLE ADD PARTITION を実行する', '登録の処理を作り、運用し続ける必要があります。')], why='パーティション射影は、規則からパーティションの場所を計算します。登録が不要で、条件に合う日のログだけをスキャンします。'),
  dict(q='日付でパーティション射影を設定したテーブルに、次の SQL を実行すると、数 TB がスキャンされました。原因はどれですか。', code="SELECT count(*) FROM cloudtrail_logs\nWHERE eventname = 'DeleteTable';", a='WHERE 句に、パーティション列（日付）の条件がない',
   w=[('eventname の値の、大文字と小文字が違う', '結果の件数は変わりますが、スキャン量は変わりません。'), ('count(*) は、常に全期間をスキャンする', '誤りです。日付の条件があれば、その日のログだけをスキャンします。'), ('射影の範囲を NOW で終わらせている', '原因ではありません。NOW は、範囲の正しい指定です。')], why='eventname は、パーティション列ではありません。日付の条件を追加しないと、すべてのパーティションをスキャンします。')],
 skills=['S4'], kw=('S3 に長期保存したログを、低い料金で SQL 分析', 'Athena のパーティション射影', '分析'),
 src=[('パーティション射影での CloudTrail のテーブル', U + 'athena/latest/ug/create-cloudtrail-table-partition-projection.html')])

# ---------- ケース 10
D.case('Athena のクエリを繰り返してログを監視する', 'OpenSearch Service でログを全文検索して可視化する', 'エラーメッセージを全文検索し、失敗の件数をほぼリアルタイムで監視したい',
 problem='Athena は、S3 のログを必要なときに分析するサービスです。20 人が 1 日中使う全文検索や、ほぼリアルタイムの監視には向きません',
 key='「全文検索」「ほぼリアルタイムのダッシュボード」「ログ分析」→ Amazon OpenSearch Service',
 story='ケース9 で、監査の担当者のクエリの料金は下がりました。一方、運用チームの 20 人は、エラーメッセージの一部の言葉でログを検索し、失敗の件数をダッシュボードで監視したいと考えています。SQL は使えません。',
 mech=M(10, 'ログを **Lambda** で変換し、**OpenSearch Service** のインデックスに追加する', [
  'CloudWatch Logs のサブスクリプションフィルターが、届いたログを Lambda に送信します。',
  'Lambda が、ログを JSON に変換し、OpenSearch Service のインデックスに追加します。',
  '運用チームは、OpenSearch Dashboards で全文検索とグラフを使います。',
  'Index State Management（ISM）のポリシーで、古いインデックスを UltraWarm とコールドストレージに移し、期限が来たら削除します。',
  'Data Firehose は、CloudWatch Logs のログを OpenSearch Service に配信できません。S3 への配信に使います。']),
 table=dict(title='全文検索は **OpenSearch Service**、アドホックな SQL は **Athena**', sec='OpenSearch Service と Athena の選び方', head=('比べる点', 'OpenSearch Service', 'Athena'), hi=(1,), rows=[('得意な処理', '全文検索とダッシュボードでの可視化', 'SQL によるアドホックな集計'), ('検索できるまでの時間', 'ログの受信から数秒〜数分', 'S3 に保存された後'), ('料金の決まり方', 'ドメインの稼働時間とストレージ', 'スキャンしたデータ量'), ('使い方の例', '運用チームが 1 日中監視する', '監査の担当者が月に数回分析する')]),
 quiz=[dict(q='運用チームが、アプリケーションログを全文検索し、エラーの件数をほぼリアルタイムのダッシュボードで監視します。どの構成にしますか。', a='CloudWatch Logs のサブスクリプションフィルターで OpenSearch Service に送信し、OpenSearch Dashboards で表示する',
   w=[('S3 にエクスポートし、Athena で検索する', 'エクスポートできるまでに最大 12 時間かかり、全文検索にも向きません。'), ('CloudTrail Lake に送信し、SQL で検索する', 'API の呼び出しなどのイベントの監査に使うサービスです。アプリケーションログの全文検索には向きません。'), ('Redshift に COPY し、SQL で検索する', 'ロードの分だけ遅れ、全文検索にも向きません。')], why='全文検索と、ほぼリアルタイムの可視化が必要なログ分析には、OpenSearch Service が合います。')],
 skills=['S4', 'S5'], kw=('ログの全文検索と、ほぼリアルタイムのダッシュボード', 'サブスクリプションフィルターと OpenSearch Service', '分析'),
 src=[('CloudWatch Logs から OpenSearch Service へのストリーミング', U + 'AmazonCloudWatch/latest/logs/CWL_OpenSearch_Stream.html'), ('UltraWarm ストレージ', U + 'opensearch-service/latest/developerguide/ultrawarm.html')])

# ---------- ケース 11
D.case('CloudTrail で Redshift の SQL を探す', 'Redshift の監査ログで実行された SQL を記録する', 'Redshift で、誰がどの SQL を実行したかを監査したい',
 problem='CloudTrail が記録するのは、AWS API の呼び出しです。データベースで実行された SQL は、CloudTrail のログには残りません',
 key='「Redshift で実行された SQL を監査」→ 監査ログを有効にし、enable_user_activity_logging を true にする',
 story='ケース10 で、アプリケーションログの分析の環境は整いました。残る課題は Redshift です。「顧客のテーブルに SELECT を実行した人」を CloudTrail で検索しても、見つかるのはクラスターの設定を変更した記録だけでした。',
 mech=M(11, '**API の呼び出し**は CloudTrail、**SQL** は Redshift の監査ログに残る', [
  'クラスターの作成や設定の変更は、AWS API の呼び出しです。CloudTrail の管理イベントに記録されます。',
  'データベースへの接続と SQL は、Redshift の監査ログに記録されます。既定では無効です。送信先は CloudWatch Logs か S3 で、CloudWatch Logs が推奨されています。',
  '実行された SQL を記録するには、パラメータグループの enable_user_activity_logging も true にします。監査ログを有効にするだけでは、SQL は残りません。']),
 code=dict(title='SQL の監査には、**監査ログとパラメータ**の両方を設定する', sec='Amazon Redshift ・ 監査ログ', cap='Redshift の監査ログを CloudWatch Logs に送信し、SQL の記録を有効にする AWS CLI のコマンド',
  src='aws redshift enable-logging \\\n  --cluster-identifier minato-dwh \\\n  --log-destination-type cloudwatch \\ ①\n  --log-exports connectionlog userlog useractivitylog\n\naws redshift modify-cluster-parameter-group \\\n  --parameter-group-name minato-dwh-params \\\n  --parameters \\\n    ParameterName=enable_user_activity_logging,\\\nParameterValue=true ②\n\n# ログが届くロググループ\n/aws/redshift/cluster/minato-dwh/useractivitylog ③',
  notes=[('送信先を CloudWatch Logs にする', '3 種類のログが、別々のロググループに届きます。'), ('SQL の記録を有効にする', '既定値は false です。false のままでは、ユーザーアクティビティログが記録されません。'), ('ロググループの名前', 'Logs Insights で、テーブル名を条件にして SQL を検索できます。')]),
 quiz=[dict(q='Redshift の監査ログを有効にしました。接続ログは届きますが、実行された SQL の記録が届きません。どうしますか。', a='パラメータグループの enable_user_activity_logging を true にする',
   w=[('CloudTrail のデータイベントを有効にする', 'S3 のオブジェクトなどへの API の呼び出しの記録です。データベースで実行された SQL は記録されません。'), ('送信先を、CloudWatch Logs から S3 に変更する', '送信先を変えても、SQL は記録されません。'), ('行レベルのセキュリティを有効にする', 'ユーザーごとに、表示できる行を制限する機能です。')], why='ユーザーアクティビティログには、監査ログの有効化と、enable_user_activity_logging の両方が必要です。'),
  dict(q='Redshift のクラスターを、誰がいつ削除したかを調べます。何を確認しますか。', a='CloudTrail の管理イベント',
   w=[('Redshift のユーザーアクティビティログ', 'データベースで実行された SQL の記録です。'), ('Redshift の接続ログ', '認証の試行、接続、切断の記録です。'), ('CloudWatch のメトリクス', '数値だけで、操作した人は分かりません。')], why='クラスターの削除（DeleteCluster）は、AWS API の呼び出しです。CloudTrail の管理イベントに記録されます。')],
 skills=['S2', 'S5'], kw=('Redshift で実行された SQL の監査', 'Redshift の監査ログと enable_user_activity_logging', '記録'),
 src=[('Redshift のデータベースの監査ログ', U + 'redshift/latest/mgmt/db-auditing.html')])

# ---------- ケース 12
D.case('300 万個のログを Lambda で 1 つずつ変換する', 'EMR の S3DistCp と Spark で大量のログを変換する', '1 日 5 TB のログを、朝までに分析できる形式に変換したい',
 problem='小さなファイルが 300 万個あると、ファイルを開く処理だけで時間がかかります。1 ファイルずつの変換では、朝までに終わりません',
 key='「大量のログ」「Apache Spark や Hadoop」「小さなファイルを結合」→ Amazon EMR（S3DistCp と Spark）',
 story='ケース11 で、監査に必要なログはすべて記録されるようになりました。アクセスログも合わせると、1 日に 5 TB、300 万ファイルになります。夜間の変換処理が、朝の会議までに終わらなくなりました。',
 mech=M(12, '**S3DistCp** で小さなファイルを結合し、**Spark** で Parquet に変換する', [
  'S3DistCp が、小さなファイルを並列にコピーしながら、大きなファイルに結合して HDFS に置きます。',
  'Spark が、必要な列だけを取り出し、日付でパーティション分割した Parquet で S3 に書き込みます。',
  'Athena は、変換後のログを検索します。列指向の Parquet なので、スキャンするデータ量が減ります。',
  '処理が終わったら自動で終了するクラスターにすると、料金は実行時間の分だけです。ログの量が少ないときは、Data Firehose や Glue を使います。']),
 code=dict(title='S3DistCp で、小さなログを **1 時間ごと**のファイルに結合する', sec='Amazon EMR ・ S3DistCp', cap='EMR のクラスターに、S3DistCp をステップとして追加するコマンドと、その設定（JSON）',
  src='aws emr add-steps --cluster-id j-EXAMPLE \\\n  --steps file://combine.json\n\n# combine.json\n[{\n  "Name": "combine-access-logs",\n  "Type": "CUSTOM_JAR",\n  "Jar": "command-runner.jar", ①\n  "ActionOnFailure": "CONTINUE",\n  "Args": [\n    "s3-dist-cp",\n    "--src=s3://minato-raw-logs/2026/12/22/",\n    "--dest=hdfs:///logs/",\n    "--groupBy=.*access-([0-9]{10}).*", ②\n    "--targetSize=256", ③\n    "--outputCodec=gz" ]\n}]',
  notes=[('ステップでコマンドを実行する', 'command-runner.jar で、クラスターの s3-dist-cp コマンドを実行します。'), ('結合する単位を指定する', '正規表現のかっこの中（年月日と時）が同じファイルを、まとめて結合します。'), ('結合後のサイズを指定する', '1 つのファイルを、約 256 MiB にします。')]),
 quiz=[dict(q='1 日 5 TB、300 万個の小さなログのファイルがあります。Spark で処理する前に、1 時間ごとの大きなファイルに結合します。EMR で何を使いますか。', a='--groupBy を指定した S3DistCp',
   w=[('EMR のプライマリノードで、cat コマンドを実行する', '1 つのノードで順番に処理するので、朝までに終わりません。'), ('S3 のライフサイクルルール', 'ストレージクラスの移行と削除の機能で、ファイルは結合できません。'), ('Athena の LIMIT 句', 'クエリが返す行数を制限するだけです。')], why='S3DistCp は、名前のパターンが同じファイルを、並列にコピーしながら結合します。')],
 skills=['S5', 'S4'], kw=('1 日に数 TB のログを、Spark でまとめて変換', 'Amazon EMR（S3DistCp と Spark）', '分析'),
 src=[('S3DistCp', U + 'emr/latest/ReleaseGuide/UsingEMR_s3distcp.html')])

D.end()
D.build(('監査ログの準備：', '記録・保護・分析'), [('記録', 'CloudTrail の証跡・CloudWatch Logs・Redshift の監査ログ'), ('保護', '整合性の検証・保持期間・データ保護ポリシー'), ('分析', 'Logs Insights・Athena・OpenSearch Service・EMR')], '次は 4.5 プライバシーとガバナンス')
