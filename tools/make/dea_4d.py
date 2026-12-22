#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DEA-C01 分野4 その4（タスク 4.4 監査のためのログ）。作り方： python3 tools/make/dea_4d.py"""
from dea_common import *
U = 'https://docs.aws.amazon.com/'
D = dea('dea-4d', '分野4 その4', '監査のためのログ', ('誰が何をしたか、', '後から分かる'), facts=facts(5))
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
D.front('CloudTrail・CloudTrail Lake・CloudWatch Logs・Logs Insights・Athena・OpenSearch Service・Redshift の監査ログ・EMR・タスク 4.4', 'タスク 4.4 の 5 項目を 12 ケースで',
 'AWS Certified Data Engineer - Associate（DEA-C01）の分野4のうち、タスク 4.4「監査のためにログを準備する」の 5 つの項目を扱います。許可と暗号化で守ったあとに、本当に守られているかを確かめるための記録です。',
 'DEA-C01 は、採点される 50 問と採点されない 15 問の、合わせて 65 問です。合格は 1,000 点中 720 点で、全体の点で決まります。このデッキでは、タスク 4.4 の 5 つのスキルを 12 のケースで扱います。',
 'ログは、**残す・守る・調べる**',
 [('1. 残す', 'blue', 'cloudtrail:CloudTrail|AWS の操作 -- cloudwatch:CloudWatch Logs|プログラムの記録', ['AWS への操作は CloudTrail が、プログラムのログは CloudWatch Logs が受け持ちます。', 'S3 の中身の読み書きと、Redshift の SQL は、設定しないと残りません。']),
  ('2. 守る', 'purple', 'cloudtrail:証跡|全アカウント -> s3:専用のアカウント|消せない', ['ログは、専用のアカウントに集めます。', '変えられていないことを、確かめられる形で残します。', 'ログの中の個人情報も隠します。']),
  ('3. 調べる', 'green', 's3:ログ|数年分 -> athena:Athena|SQL', ['すぐに調べるなら、Logs Insights です。', '数年分を SQL で調べるなら、Athena です。', '言葉で検索し、画面で見続けるなら、OpenSearch Service です。'])],
 '監査のログは、残す・守る・調べる、の 3 つに分けて考えます。問題文が「残っていない」「信用できない」「調べられない」のどれで困っているかを読み取ると、使う機能が決まります。')

D.task('4.4', '監査のためのログ', 'タスク 4.4。操作と処理の記録を残し、守り、後から調べられるようにする',
 'タスク 4.4 は、監査のためにログを準備する、です。みなと商店では、前のデッキで許可と暗号化を整えました。ここからは、「本当にそのとおりに使われているか」を、後から確かめられるようにしていきます。')
D.items([
 ('4.4-S1', 'Use AWS CloudTrail to track API calls.', 'AWS CloudTrail で、API の呼び出しを追跡する'),
 ('4.4-S2', 'Use Amazon CloudWatch Logs to store application logs.', 'Amazon CloudWatch Logs に、アプリケーションのログを保存する'),
 ('4.4-S3', 'Use AWS CloudTrail Lake for centralized logging queries.', 'AWS CloudTrail Lake で、集めたログにまとめて問い合わせる'),
 ('4.4-S4', 'Analyze logs by using AWS services (for example, Athena, CloudWatch Logs Insights, Amazon OpenSearch Service).', 'AWS のサービスでログを分析する（Athena・CloudWatch Logs Insights・Amazon OpenSearch Service など）'),
 ('4.4-S5', 'Integrate various AWS services to perform logging (for example, Amazon EMR in cases of large volumes of log data).', 'さまざまな AWS のサービスを組み合わせてログを扱う（大量のログのときの Amazon EMR など）')])
D.goal('後から確かめられる構成', [
 ('記録するもの', 'blue', 1, ['①cloudtrail:証跡|全アカウント・全リージョン', '②s3:データイベント|S3 の読み書きも残す', '⑤glue:Glue のジョブ|ログをすぐに送る', '⑪redshift:Redshift|実行した SQL を残す']),
 ('ためる所', 'purple', 1.05, ['③s3:ログ専用のアカウント|変えられない・消せない', '④cloudtrail:CloudTrail Lake|SQL でまとめて調べる', '⑥cloudwatch:CloudWatch Logs|保持期間を決める', '⑦cloudwatch:データ保護|個人情報を隠す']),
 ('調べる機能', 'green', 1.05, ['⑨athena:Athena|数年分を SQL で', '⑫emr:EMR|大量のログをまとめる', '⑧cloudwatch:Logs Insights|今日の失敗をすぐに', '⑩opensearch:OpenSearch|言葉で検索・画面'])],
 ['a>e', 'a>f', 'b>e', 'c>g', 'd>g', 'e>i', 'e>j', 'g>k', 'h>l'],
 'みなと商店の完成図です。番号はケースの番号と同じです。左で記録が生まれ、中央にためられ、右の機能で調べます。AWS への操作は上の CloudTrail の流れ、プログラムとデータベースのログは下の CloudWatch Logs の流れです。',
 back_title='12 の間違いを直した構成', back_note='12 のケースを直した後の構成です。問題文の課題が、左の「残っていない」、中央の「消える・信用できない」、右の「調べられない」のどれかを決めてから、足りない番号を探します。')
D.services([
 ('cloudtrail', 'AWS CloudTrail', '誰が、いつ、どの API を呼んだかを記録する。証跡で S3 に届け続ける'),
 ('cloudtrail', 'CloudTrail Lake', 'CloudTrail の記録をイベントデータストアにため、SQL で調べる'),
 ('cloudwatch', 'Amazon CloudWatch Logs', 'プログラムやサービスのログを集め、保持期間を決めて残す'),
 ('cloudwatch', 'CloudWatch Logs Insights', 'CloudWatch Logs のログを、その場で検索・集計する'),
 ('athena', 'Amazon Athena', 'S3 に置いたログに、サーバーを用意せずに SQL を実行する'),
 ('opensearch', 'Amazon OpenSearch Service', 'ログを全文検索し、ダッシュボードで見続ける'),
 ('firehose', 'Amazon Data Firehose', 'ログを、S3 や OpenSearch Service へ自動で届ける'),
 ('redshift', 'Amazon Redshift の監査ログ', '接続・ユーザーの変更・実行した SQL を、CloudWatch Logs か S3 に残す'),
 ('emr', 'Amazon EMR', '大量のログを、Spark などで並列に整える')], '監査のログの機能')

# ---------- ケース 1
D.case('イベント履歴だけに頼る', '証跡を S3 に残す', '1 年前の操作も、全アカウント分を調べられるようにしたい',
 bad=dict(spec='users:監査の担当者|去年の 6 月 -> !cloudtrail:イベント履歴|過去 90 日だけ -> !ci-warn:記録がない|誰が消したか不明', chip_items=['90 日を過ぎた記録は見られない', 'アカウントとリージョンごとに見る']),
 good=dict(spec='orgs:全アカウント|全リージョン -> *cloudtrail:①組織の証跡|届け続ける -> *s3:専用のバケット|何年でも残る', chip_items=['新しいアカウントも、自動で対象', '普通の利用者は、止められない']),
 problem='最初から見られるイベント履歴は、過去 90 日の管理イベントだけです。それより前の操作は、証跡を作っていないと残りません',
 key='「90 日より前」「すべてのアカウントとリージョン」→ CloudTrail の組織の証跡を S3 に残す',
 story='前のデッキで、みなと商店の暗号化は終わりました。年末の監査で「去年の 6 月に、古い売上の表を消したのは誰か」と聞かれます。担当者が CloudTrail の画面を開くと、見られるのは過去 90 日だけでした。',
 mech=dict(title='**証跡**を作ると、S3 に届き続ける', rows=[
   F('組織の証跡', Flow('orgs:全アカウントの API|作る・変える・消す -[①]-> *cloudtrail:組織の証跡|全リージョン -[②]-> s3:ログ専用のアカウント|JSON のファイル'), color='blue'),
   F('③イベント履歴と証跡の違い', Tbl(('比べる点', 'イベント履歴', '証跡'), ('残る期間', '過去 90 日', 'S3 に置いている間ずっと'), ('種類', '管理イベントだけ', '管理・データ・Insights など'), ('範囲', '1 つのアカウントとリージョン', '組織全体・全リージョンにできる'), hi=(0,)), color='purple')],
  steps=['CloudTrail は、AWS への API の呼び出しを記録します。画面での操作も、CLI も、サービスからの呼び出しも対象です。', '組織の証跡を管理アカウントで作ると、すべてのアカウントの記録が 1 つのバケットに届きます。平均で 5 分ほど遅れます。', 'イベント履歴は、証跡を作らなくても無料で見られます。ただし 90 日だけです。', '組織の証跡は、メンバーのアカウントから見えますが、変えることも消すこともできません。']),
 code=dict(title='全アカウント・全リージョンの**証跡**を作る', sec='AWS CloudTrail ・ 組織の証跡', cap='管理アカウントで、AWS CLI を使って証跡を作り、記録を始めるもの',
  src='aws cloudtrail create-trail \\\n  --name minato-org-trail \\\n  --s3-bucket-name minato-audit-logs \\\n  --is-organization-trail \\ ①\n  --is-multi-region-trail \\ ②\n  --enable-log-file-validation\n\naws cloudtrail start-logging \\ ③\n  --name minato-org-trail',
  notes=[('組織全体', 'AWS Organizations のすべてのアカウントが対象です。'), ('全リージョン', 'CLI では、書かないと 1 つのリージョンだけになります。画面で作ると、最初から全リージョンです。'), ('記録を始める', 'CLI で作った証跡は、これを実行するまで記録しません。')]),
 quiz=[dict(q='40 のアカウントのすべてのリージョンで、API の呼び出しを 5 年間残します。アカウントは今後も増えます。運用の手間を最小にするには、どうしますか。', a='管理アカウントで、全リージョンの組織の証跡を作り、専用の S3 バケットに届ける',
   w=[('イベント履歴を、90 日ごとに画面からダウンロードする', 'アカウントとリージョンの数だけ、手作業が続きます。'), ('アカウントごとに、証跡を手で作る', '新しいアカウントで忘れることがあります。'), ('CloudWatch のメトリクスの保存期間を延ばす', 'メトリクスには、誰が操作したかは残りません。')], why='組織の証跡は、新しいアカウントも自動で対象にし、S3 に置いている間ずっと残ります。'),
  dict(q='CLI で証跡を作りましたが、東京リージョンの操作だけが残り、大阪リージョンの操作は残っていません。原因はどれですか。', a='全リージョンの指定を付けずに作った',
   w=[('大阪リージョンでは、CloudTrail が使えない', '大阪リージョンでも使えます。'), ('S3 のバケットが、東京リージョンにある', 'ほかのリージョンの記録も、同じバケットに届けられます。'), ('90 日が過ぎた', '証跡の記録は、90 日で消えません。')], why='CLI では、--is-multi-region-trail を付けないと 1 つのリージョンの証跡になります。')],
 skills=['S1'], kw=('90 日より前・全アカウントの操作の記録', 'CloudTrail の組織の証跡（全リージョン）', '残す'),
 src=[('CloudTrail のしくみ', U + 'awscloudtrail/latest/userguide/how-cloudtrail-works.html')])

# ---------- ケース 2
D.case('証跡があれば全部残る', 'データイベントも有効に', '給与のファイルを、誰が開いたかを知りたい',
 bad=dict(spec='users:誰か|GetObject -> s3:給与のファイル|読まれた -x-> !cloudtrail:証跡|管理イベントだけ', chip_items=['バケットを作った記録はある', 'ファイルを読んだ記録は、ない']),
 good=dict(spec='users:誰か|GetObject -> s3:給与のファイル|読まれた -> *cloudtrail:②データイベント|誰が・いつ', chip_items=['必要なバケットだけを選ぶ', '読み取りと書き込みを、別に選べる']),
 problem='証跡が既定で残すのは、作る・変えるなどの管理イベントだけです。ファイルの読み書きは、データイベントを有効にしないと残りません',
 key='「S3 のオブジェクトを誰が読んだか」「記録にない」→ CloudTrail のデータイベントを有効にする',
 story='ケース1 で、操作の記録は何年でも残るようになりました。次に監査の担当者は「給与のファイルを先月開いた人」を調べます。証跡のログを探しても、GetObject は 1 行も見つかりませんでした。',
 mech=dict(title='**外側**の操作と、**中身**の操作は別に記録する', rows=[
   [F('管理イベント：既定で残る', Flow('users:担当者|CreateBucket -[①]-> cloudtrail:証跡|記録する'), color='green'),
    F('データイベント：選ぶと残る', Flow('users:担当者|GetObject -[②]-> *cloudtrail:証跡|有効にしたら記録'), color='purple')],
   F('③何が、どちらになるか', Tbl(('サービス', '管理イベント', 'データイベント'), ('S3', 'バケットを作る・ポリシーを変える', 'GetObject・PutObject・DeleteObject'), ('Lambda', '関数を作る・設定を変える', '関数を実行する（Invoke）'), ('DynamoDB', '表を作る・消す', 'GetItem・PutItem'), w0=[.8, 1.5, 1.7]), color='blue')],
  steps=['バケットを作る、ポリシーを変えるなどは管理イベントです。証跡の既定で残ります。', 'オブジェクトの読み書きはデータイベントです。証跡で有効にしたものだけが残ります。', 'データイベントは数が多く、追加の料金がかかります。必要なバケットや、読み取りだけ、のように絞ります。', 'データイベントは、CloudTrail のイベント履歴の画面には出ません。S3 に届いたログを、Athena などで調べます。']),
 code=dict(title='給与のバケットの**読み書き**だけを残す', sec='AWS CloudTrail ・ 高度なイベントセレクター', cap='証跡に、管理イベントと、給与のバケットのデータイベントを残させる AWS CLI',
  src='aws cloudtrail put-event-selectors \\\n  --trail-name minato-org-trail \\\n  --advanced-event-selectors \'[\n  {"Name": "management",\n   "FieldSelectors": [\n    {"Field":"eventCategory","Equals":["Management"]}]}, ①\n  {"Name": "payroll-objects",\n   "FieldSelectors": [\n    {"Field":"eventCategory","Equals":["Data"]}, ②\n    {"Field":"resources.type",\n     "Equals":["AWS::S3::Object"]},\n    {"Field":"resources.ARN", ③\n     "StartsWith":["arn:aws:s3:::minato-payroll/"]}]}\n]\'',
  notes=[('管理イベントも書く', '新しい指定は、前の指定を置き換えます。書き忘れると、管理イベントが残らなくなります。'), ('データイベント', 'S3 のオブジェクトへの操作を対象にします。'), ('バケットを絞る', '給与のバケットだけにして、料金を抑えます。')]),
 quiz=[dict(q='CloudTrail の証跡で、S3 のバケットポリシーの変更は記録されていますが、オブジェクトのダウンロードは見つかりません。どうしますか。', a='証跡で、そのバケットの S3 のデータイベントを有効にする',
   w=[('証跡を、全リージョンの証跡に変える', 'リージョンの問題なら、ポリシーの変更も見つかりません。'), ('イベント履歴の画面で、GetObject を探す', 'データイベントは、イベント履歴に出ません。'), ('S3 のバージョニングを有効にする', '古いバージョンが残るだけで、読んだ人は分かりません。')], why='オブジェクトの読み書きは、データイベントです。証跡の既定では記録されません。'),
  dict(q='データイベントを有効にしたら、CloudTrail の料金が大きく増えました。監査で必要なのは、給与のバケットの読み取りだけです。どうしますか。', a='高度なイベントセレクターで、給与のバケットの読み取りだけに絞る',
   w=[('証跡を止めて、必要なときだけ動かす', '止めている間の記録が残りません。'), ('ログのバケットの暗号化をやめる', '料金の原因は、イベントの数です。'), ('データイベントを、すべてやめる', '給与のファイルを読んだ人が分からなくなります。')], why='高度なイベントセレクターを使うと、バケット・プレフィックス・読み取りか書き込みかで絞れます。')],
 skills=['S1'], kw=('S3 のファイルを誰が読んだか', 'CloudTrail のデータイベント', '残す'),
 src=[('S3 の CloudTrail のイベントの記録を有効にする', U + 'AmazonS3/latest/userguide/enable-cloudtrail-logging-for-s3.html')])

# ---------- ケース 3
D.case('同じアカウントに置く', '別アカウントで変えさせない', 'ログが書き換えられていないことを、示せるようにしたい',
 bad=dict(spec='users:管理者|強い権限 -> !s3:ログのバケット|同じアカウント -> !ci-warn:消された？|確かめられない', chip_items=['操作した本人が、記録も消せる', '消えたことに、誰も気づけない']),
 good=dict(spec='cloudtrail:組織の証跡|検証を有効に -> *s3:③専用のアカウント|オブジェクトロック -> *ci-check:validate-logs|変更と削除が分かる', chip_items=['見る人と、消せる人を分ける', '毎時のダイジェストで確かめる']),
 problem='操作した人が、その記録も消せる状態では、監査の証拠になりません。書き換えられていないことを示す方法も要ります',
 key='「ログの改ざんを検出」「変更されていない証明」→ ログファイルの整合性の検証。消させないなら S3 オブジェクトロック',
 story='ケース2 で、読み書きの記録もそろいました。監査の担当者は、続けて「このログが、後から書き換えられていないと言えますか」と尋ねます。ログのバケットは、管理者なら誰でもファイルを消せる状態でした。',
 mech=dict(title='**気づける**ことと、**消せない**ことは別の守り', rows=[
   F('整合性の検証', Flow('cloudtrail:CloudTrail|記録を届ける -[①]-> s3:ログファイル|JSON -[②ハッシュ]-> *ci-doc:ダイジェスト|1 時間ごと・署名つき -[③]-> *ci-check:validate-logs|合うかを確かめる'), color='blue'),
   F('④重ねる守り', Tbl(('守り', 'できること', '設定する所'), ('整合性の検証', '変更と削除に気づける', '証跡で有効にする'), ('S3 オブジェクトロック', '期間中は、消すことも上書きもできない', 'ログのバケット'), ('専用のアカウント', '操作した人から、ログを離す', '組織の証跡の届け先'), w0=[1.2, 1.8, 1.2]), color='purple')],
  steps=['CloudTrail が、ログファイルを S3 に届けます。', '検証を有効にすると、ログファイルのハッシュをまとめたダイジェストファイルを、CloudTrail が 1 時間ごとに作って署名します。', 'validate-logs のコマンドで、ログとダイジェストを比べます。1 つでも変えられたり消えたりしていれば、分かります。', '検証は「気づく」しくみで、消すことは止めません。止めるには、S3 オブジェクトロックと、専用のアカウントを重ねます。']),
 code=dict(title='ログが**変えられていないか**を確かめる', sec='AWS CloudTrail ・ ログファイルの整合性の検証', cap='AWS CLI で、2026 年 12 月 1 日の 1 日分のログを検証した結果',
  src='$ aws cloudtrail validate-logs \\ ①\n    --trail-arn $TRAIL_ARN \\\n    --start-time 2026-12-01T00:00:00Z \\\n    --end-time   2026-12-02T00:00:00Z\n\nLog file  s3://minato-audit-logs/AWSLogs/...json.gz\n          INVALID: hash value doesn\'t match ②\n\n24/24 digest files valid\n287/288 log files valid, 1/288 log files INVALID ③',
  notes=[('期間を決めて確かめる', '証跡の ARN と、始まりの時刻が必要です。'), ('変えられたファイル', '届いたときのハッシュと合いません。'), ('まとめ', '1 件が変えられています。消されたファイルがあれば、それも表示されます。')]),
 quiz=[dict(q='監査人に、CloudTrail のログが届いた後に変更も削除もされていないことを示します。どの機能を使いますか。', a='証跡のログファイルの整合性の検証を有効にし、validate-logs で確かめる',
   w=[('ログのバケットの SSE-KMS の暗号化', '読める人を絞れますが、変更されていない証明にはなりません。'), ('S3 のストレージクラスを Glacier に変える', '保存の費用が下がるだけです。'), ('CloudTrail Insights を有効にする', '普段と違う呼び出しの量を見つける機能です。')], why='整合性の検証は、ログのハッシュを署名つきのダイジェストに残すので、後からの変更と削除が分かります。'),
  dict(q='決まりにより、監査のログは 7 年間、管理者でも消せないようにします。どうしますか。', a='ログのバケットで、S3 オブジェクトロックのコンプライアンスモードを 7 年に設定する',
   w=[('整合性の検証を有効にする', '消されたことは分かりますが、消すことは止められません。'), ('バケットポリシーで、DeleteObject を拒否する', '管理者が、そのポリシーを変えられます。'), ('ライフサイクルで、7 年後に削除する', '7 年より前に消すことは止められません。')], why='コンプライアンスモードでは、保持の期間が終わるまで、ルートユーザーでも消せません。')],
 skills=['S1'], kw=('ログが変更されていない証明', 'ログファイルの整合性の検証', '守る'),
 src=[('CloudTrail のセキュリティのベストプラクティス', U + 'awscloudtrail/latest/userguide/best-practices-security.html'), ('AWS CLI でのログファイルの検証', U + 'awscloudtrail/latest/userguide/cloudtrail-log-file-validation-cli.html'), ('S3 オブジェクトロック', U + 'AmazonS3/latest/userguide/object-lock.html')])

# ---------- ケース 4
D.case('アカウントごとに探す', 'まとめて SQL で調べる', '1 人の担当者の操作を、全アカウントから 1 回で調べたい',
 bad=dict(spec='users:監査の担当者|同じ検索 -> !cloudtrail:40 の画面|アカウント × リージョン -> !ci-list:手で集計|半日かかる', chip_items=['1 つずつ画面を切り替える', '条件を組み合わせた集計ができない']),
 good=dict(spec='orgs:全アカウント|組織の設定 -> *cloudtrail:④CloudTrail Lake|1 か所にためる -> *users:監査の担当者|SQL を 1 回', chip_items=['ためた記録は、変えられない', '料金は、調べたデータの量で決まる']),
 problem='記録はそろっていても、アカウントとリージョンごとに画面を開いて探していては、時間がかかり、見落としも出ます',
 key='「複数のアカウントの CloudTrail の記録」「1 か所で SQL」→ CloudTrail Lake（試験の範囲。新規の受付は終了）',
 story='ケース3 で、ログは証拠として使える形になりました。監査の当日「退職した担当者が、最後の 1 か月にした操作をすべて」と頼まれます。みなと商店は、組織のイベントデータストアを去年から使っていたのに、担当者は画面を 1 つずつ開いていました。',
 mech=dict(title='全アカウントの記録に、**1 つの SQL** で聞く', rows=[
   F('CloudTrail Lake', Flow('orgs:全アカウント|全リージョン -[①]-> *cloudtrail:イベントデータストア|変えられない -[②SQL]-> users:監査の担当者|結果は S3 にも残せる'), color='blue'),
   [F('③ためておける長さ', Tbl(('料金の選び方', '最長'), ('1 年、延長できる', '約 10 年'), ('7 年', '約 7 年')), color='green'),
    F('④知っておくこと', Cards(('2026-05-31 で新規は終了', '今の利用者は使える'), ('これから始めるなら', 'CloudWatch が勧められている'), cols=1), color='amber', w=1.2)]],
  steps=['組織のイベントデータストアを作ると、すべてのアカウントとリージョンの記録が、1 か所にたまります。中の記録は変えられません。', 'SELECT の SQL で調べます。料金は、調べたデータの量で決まるので、eventTime で期間を絞ります。', '残す長さは、作るときに選んだ料金の種類で決まります。', 'CloudTrail Lake は、2026 年 5 月 31 日で新しい利用者の受付を終えました。AWS は、これから始める人に CloudWatch を勧めています。S3 の証跡を Athena で調べる方法も、そのまま使えます。試験ガイドには CloudTrail Lake が載っているので、何ができるかは覚えておきます。']),
 code=dict(title='担当者の操作を、**全アカウント**から集計する', sec='AWS CloudTrail Lake ・ クエリ', cap='CloudTrail Lake のエディタで実行する SQL。FROM には、イベントデータストアの ID を書く',
  src="SELECT recipientAccountId, awsRegion, ①\n       eventSource, eventName, count(*) AS times\nFROM   $EDS_ID ②\nWHERE  userIdentity.arn LIKE '%/tanaka'\n  AND  eventTime > '2026-11-01 00:00:00' ③\n  AND  eventTime < '2026-12-01 00:00:00'\nGROUP  BY recipientAccountId, awsRegion,\n          eventSource, eventName\nORDER  BY times DESC",
  notes=[('アカウントとリージョン', '1 回の SQL で、すべてのアカウントを横に並べて数えます。'), ('データストアの ID', '表の名前の代わりに書きます。'), ('期間を絞る', '調べるデータの量が減り、料金も下がります。')]),
 table=dict(title='CloudTrail の記録は、**どこにあるか**で調べ方を選ぶ', sec='CloudTrail の記録の調べ方', head=('調べ方', '対象', '向いている場面'), hi=(1,), rows=[('イベント履歴', '過去 90 日の管理イベント', '今日の操作を、すぐに見る'), ('CloudTrail Lake', 'イベントデータストア', '全アカウントを SQL で。準備が要らない（新規は終了）'), ('Athena', 'S3 に届いた証跡のログ', '数年分を SQL で。表の定義が要る'), ('Logs Insights', 'CloudWatch Logs に送った証跡', '最近の記録の検索と、アラーム')]),
 quiz=[dict(q='すでに組織のイベントデータストアを使っています。全アカウントの、ある IAM ユーザーの操作を、表の定義や ETL を用意せずに SQL で集計するには、どうしますか。', a='CloudTrail Lake で、イベントデータストアに SELECT を実行する',
   w=[('アカウントごとに、イベント履歴を画面で検索する', '全アカウントをまとめて集計できません。'), ('証跡のログを Redshift に COPY してから集計する', '表の定義と読み込みが必要です。'), ('CloudWatch のメトリクスで、ユーザーごとの数を見る', 'メトリクスには、操作の中身はありません。')], why='CloudTrail Lake は、記録がたまった時点で、すぐに SQL で調べられます。')],
 skills=['S3', 'S1'], kw=('CloudTrail の記録を、1 か所で SQL', 'CloudTrail Lake', '調べる'),
 src=[('CloudTrail Lake', U + 'awscloudtrail/latest/userguide/cloudtrail-lake.html'), ('CloudTrail Lake の提供の変更', U + 'awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html')])

# ---------- ケース 5
D.case('サーバーの中にログを残す', 'CloudWatch Logs に送る', '処理が終わった後でも、失敗した理由を調べたい',
 bad=dict(spec='ec2:変換のサーバー|/var/log に書く -> !ci-warn:終了|サーバーごと消える -> !users:担当者|理由が分からない', chip_items=['自動スケーリングで、サーバーが消える', '見るには、1 台ずつ入る必要がある']),
 good=dict(spec='ec2:変換のサーバー|エージェント -> *cloudwatch:⑤CloudWatch Logs|すぐに届く -> *users:担当者|1 か所で見る', chip_items=['サーバーが消えても、ログは残る', 'Glue・Lambda のログも、同じ場所']),
 problem='サーバーの中に書いたログは、サーバーが消えると一緒に消えます。Glue や Lambda では、そもそもサーバーに入ることができません',
 key='「アプリケーションのログを集める」「サーバーが消えても」→ CloudWatch Logs に送る',
 story='ケース4 で、AWS への操作は調べられるようになりました。その週、夜の変換が失敗します。朝に見ると、処理をしていたサーバーは自動スケーリングで消えていて、中のログも残っていませんでした。',
 mech=dict(title='サービスごとに、**送り方**は決まっている', rows=[
   [F('EC2：エージェントが送る', Flow('ec2:変換のサーバー|エージェント -[①]-> *cloudwatch:ロググループ|1 か所に集まる'), color='blue'),
    F('Glue・Lambda：自動で送る', Flow('glue:Glue・Lambda|標準の出力 -[②]-> *cloudwatch:ロググループ|サービスごと'), color='green')],
   F('③どこから、どう送るか', Tbl(('動く場所', '送り方', '要る許可'), ('EC2・オンプレミス', 'CloudWatch エージェントを入れる', 'ロールに logs の書き込み'), ('Lambda', '標準出力が、そのまま届く', '実行ロールに logs の書き込み'), ('Glue 5.0', '最初から、すぐに届く', 'ジョブのロール'), ('EMR', 'S3 への保存を選ぶ。エージェントも使える', 'クラスターのロール'), w0=[1, 1.8, 1.3]), color='purple')],
  steps=['EC2 では、CloudWatch エージェントが、決めたファイルのログを送り続けます。', 'Lambda と Glue は、プログラムが書いたログを自動で送ります。', 'どれも、ログを書く IAM の許可が要ります。許可がないと、処理は動いてもログだけが届きません。', 'Glue 5.0 のジョブは、/aws-glue/jobs/output と /aws-glue/jobs/error のロググループに、動いている間から届きます。4.0 以前は、継続的なログ記録を有効にします。']),
 code=dict(title='Glue のジョブから、**意味のあるログ**を残す', sec='AWS Glue ・ ジョブのログ', cap='売上の変換をする Glue のジョブの Python。件数と失敗を CloudWatch Logs に残す',
  src='from awsglue.context import GlueContext\nfrom pyspark.context import SparkContext\n\nglue = GlueContext(SparkContext())\nlog = glue.get_logger() ①\n\ndf = glue.spark_session.read.parquet(SRC)\nbad = df.filter("amount < 0").count()\nlog.info(f"job=sales rows={df.count()} bad={bad}") ②\nif bad > 100:\n    log.error(f"job=sales status=FAILED bad={bad}") ③\n    raise ValueError("too many bad rows")',
  notes=[('Glue のロガー', 'ロググループ /aws-glue/jobs/error に届きます。'), ('決まった形で書く', '「名前=値」にそろえると、後で検索と集計がしやすくなります。'), ('失敗を書いてから止める', '何件で止まったかが、ジョブの後でも分かります。')]),
 quiz=[dict(q='自動スケーリングで増減する EC2 の変換のサーバーで、アプリケーションのログを、サーバーが消えた後も調べられるようにします。どうしますか。', a='CloudWatch エージェントを入れ、ログを CloudWatch Logs に送り続ける',
   w=[('サーバーが終わるときに、ログを S3 にコピーする', '急に止まったときに、コピーされません。'), ('CloudTrail の証跡を作る', '残るのは AWS の API の呼び出しで、アプリケーションのログではありません。'), ('EBS のボリュームを大きくする', 'サーバーと一緒に消えるので、残りません。')], why='CloudWatch エージェントは、動いている間からログを送るので、サーバーが急に消えても残ります。'),
  dict(q='Lambda の関数は成功していますが、CloudWatch Logs にログが 1 つも出ません。どこを確かめますか。', a='関数の実行ロールに、ログを書く許可があるか',
   w=[('関数のメモリが足りているか', '足りなければ、関数が失敗します。'), ('CloudTrail の証跡があるか', 'アプリケーションのログとは関係がありません。'), ('関数の同時実行数の上限', '上限に達すると、関数が動きません。')], why='実行ロールに logs:CreateLogStream や logs:PutLogEvents の許可がないと、関数は動いてもログは残りません。')],
 skills=['S2'], kw=('サーバーが消えても、ログを残す', 'CloudWatch Logs（エージェント・自動の送信）', '残す'),
 src=[('CloudWatch Logs とは', U + 'AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html'), ('Glue のジョブのログ', U + 'glue/latest/dg/monitor-continuous-logging.html')])

# ---------- ケース 6
D.case('ログを永遠に残す', '保持期間を決める', 'ログの費用を抑えつつ、決まりの 5 年は残したい',
 bad=dict(spec='glue:すべてのログ|毎日増える -> !cloudwatch:CloudWatch Logs|失効しない -> !budgets:保存の料金|増え続ける', chip_items=['既定では、ずっと残る', '3 年前のデバッグのログもある']),
 good=dict(spec='glue:すべてのログ|毎日増える -> *cloudwatch:⑥90 日で消す|すぐ調べる分 -> *s3:S3|5 年は安く残す', chip_items=['Firehose で S3 へ届け続ける', 'S3 はライフサイクルで、さらに安く']),
 problem='CloudWatch Logs のログは、既定では消えません。すべてを残し続けると、読まれないログの保存に料金がかかり続けます',
 key='「CloudWatch Logs の費用」「長期の保存」→ 保持期間を決め、長く残す分は S3 へ',
 story='ケース5 で、どの処理のログも集まるようになりました。3 か月後、CloudWatch Logs の料金が上がり続けていることに気づきます。3 年前のテストのログまで、すべて残っていました。',
 mech=dict(title='**すぐ調べる分**と、**残すだけの分**を分ける', rows=[
   F('ログを届け続ける', Flow('cloudwatch:ロググループ|保持は 90 日 -[① 選んで送る]-> firehose:Firehose|まとめて圧縮 -[②]-> *s3:S3|Glacier へ移す'), color='blue'),
   F('③S3 への送り方の違い', Tbl(('方法', '届くまで', '向いている場面'), ('サブスクリプション → Firehose', 'ほぼすぐに', '毎日、送り続ける'), ('S3 へのエクスポート', '最大 12 時間かかることがある', '1 回だけ、過去の分を取り出す'), hi=(0,), w0=[1.4, 1.2, 1.3]), color='purple'),
   F('④減らせる所', Chips('ロググループごとの保持期間（1 日から 10 年）', 'あまり調べないログは、Essentials のログクラス'), color='amber')],
  steps=['サブスクリプションフィルターで、残したいログだけを Firehose に送ります。', 'Firehose がまとめて圧縮し、S3 に置きます。S3 では、ライフサイクルで安いストレージクラスに移します。', 'エクスポートは、1 回だけの取り出しに向いています。AWS は、続けて保存する方法としては勧めていません。', 'ロググループの保持期間は、既定では「失効しない」です。期間を決めると、過ぎたログは自動で消えます。取り込みの料金を抑えたいときは、機能を絞ったログクラスも選べます。']),
 code=dict(title='**90 日**で消し、消える前に S3 へ送る', sec='Amazon CloudWatch Logs ・ 保持期間', cap='AWS CLI で、保持期間と、Firehose へのサブスクリプションフィルターを設定するもの',
  src='aws logs put-retention-policy \\\n  --log-group-name /aws-glue/jobs/error \\\n  --retention-in-days 90 ①\n\naws logs put-subscription-filter \\\n  --log-group-name /aws-glue/jobs/error \\\n  --filter-name to-s3-archive \\\n  --filter-pattern "" \\ ②\n  --destination-arn $FIREHOSE_ARN \\ ③\n  --role-arn $CWL_TO_FIREHOSE_ROLE',
  notes=[('保持期間', '90 日を過ぎたログは、自動で消えます。'), ('すべて送る', '空の条件は「すべて」です。「ERROR」のように絞ることもできます。'), ('届け先', 'S3 に届ける Firehose を指定します。')]),
 quiz=[dict(q='CloudWatch Logs の料金が増え続けています。ログを調べるのは直近 90 日だけですが、決まりで 5 年は残します。費用を抑えるには、どうしますか。', a='Firehose で S3 に届け続け、ロググループの保持期間を 90 日にする',
   w=[('ロググループの保持期間を 5 年にする', '決まりは守れますが、調べない分の料金がかかり続けます。'), ('ロググループを 90 日ごとに削除する', '5 年の決まりを守れません。'), ('毎日、S3 へのエクスポートを手で実行する', '届くまで時間がかかり、手間も続きます。')], why='すぐ調べる分だけを CloudWatch Logs に置き、長く残す分は安い S3 に移します。')],
 skills=['S2', 'S5'], kw=('CloudWatch Logs の費用・長期の保存', '保持期間を決め、Firehose で S3 へ', '守る'),
 src=[('CloudWatch Logs とは', U + 'AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html'), ('S3 へのログのエクスポート', U + 'AmazonCloudWatch/latest/logs/S3Export.html'), ('サブスクリプションフィルター', U + 'AmazonCloudWatch/latest/logs/SubscriptionFilters.html')])
# ---------- ケース 7
D.case('ログに個人情報が残る', '届いた時に見つけて隠す', 'ログを読む人に、カード番号やメールを見せたくない',
 bad=dict(spec='lambda:注文の処理|リクエストを丸ごと書く -> !cloudwatch:ロググループ|メールが残る -> !users:運用の全員|そのまま読める', chip_items=['コードを直しても、また誰かが書く', 'データは暗号化したのに、ログで漏れる']),
 good=dict(spec='lambda:注文の処理|そのまま -> *cloudwatch:⑦データ保護|見つけて隠す -> *users:運用の全員|***** と見える', chip_items=['見てよい人だけに logs:Unmask', '見つけた件数を、アラームにできる']),
 problem='データの側を暗号化しても、プログラムがログに書いた値はそのまま残ります。ログは多くの人が読むので、そこから漏れます',
 key='「ログの中の機密データ」「自動で見つけて隠す」→ CloudWatch Logs のデータ保護ポリシー',
 story='ケース6 で、ログの費用は落ち着きました。監査の担当者が注文の処理のログを開くと、お客様のメールアドレスとカード番号が並んでいます。失敗したときに調べやすいようにと、リクエストを丸ごと書いていました。',
 mech=dict(title='**見る人の許可**で、同じログが変わる', rows=[
   F('データ保護ポリシーを付けたロググループ', Flow('lambda:注文の処理|ログを書く -[①]-> *cloudwatch:データ保護ポリシー|見つけて印を付ける -[②]-> users:運用の担当者|***** と見える'), color='blue'),
   [F('③隠れる所', Chips('Logs Insights の検索の結果', 'サブスクリプションフィルターで送る先', 'メトリクスフィルター'), color='purple'),
    F('④気をつけること', Cards(('前からあるログ', '隠れない。設定した後に届いた分だけ'), ('logs:Unmask', '元の値を見られる許可'), cols=1), color='amber')]],
  steps=['ロググループにポリシーを付け、見つけたいデータの種類（メールアドレス、カード番号など）を選びます。', '届いたログの中で当てはまる所が、見るときに隠されます。', '検索の結果だけでなく、ほかのサービスへ送る先でも隠れます。', '設定する前に届いたログは隠れません。元の値を見る必要がある人だけに、logs:Unmask を許可します。最もよいのは、そもそもログに書かないことです。']),
 code=dict(title='**見つける**文と、**隠す**文の 2 つを書く', sec='Amazon CloudWatch Logs ・ データ保護ポリシー', cap='ロググループに付ける、メールアドレスとカード番号を隠すデータ保護ポリシー',
  src='{ "Name": "mask-customer-data",\n  "Version": "2021-06-01",\n  "Statement": [\n   {"Sid": "audit",\n    "DataIdentifier": [ ①\n     "arn:aws:dataprotection::aws:data-identifier/EmailAddress",\n     "arn:aws:dataprotection::aws:data-identifier/CreditCardNumber"],\n    "Operation": {"Audit": {"FindingsDestination": {}}}}, ②\n   {"Sid": "redact",\n    "DataIdentifier": [\n     "arn:aws:dataprotection::aws:data-identifier/EmailAddress",\n     "arn:aws:dataprotection::aws:data-identifier/CreditCardNumber"],\n    "Operation": {"Deidentify": {"MaskConfig": {}}}} ③\n  ] }',
  notes=[('見つける種類', 'AWS が用意した種類から選びます。自分で決めた形も足せます。'), ('見つけたことを残す', '結果の届け先は、空でもかまいません。'), ('隠す', '見つけた値を * にします。2 つの文に、同じ種類を書きます。')]),
 quiz=[dict(q='注文の処理のログに、メールアドレスが混ざることが分かりました。コードは直せませんが、運用の担当者には見せず、一部の調査担当だけが元の値を見られるようにします。どうしますか。', a='ロググループにデータ保護ポリシーを付け、調査担当にだけ logs:Unmask を許可する',
   w=[('ロググループを KMS キーで暗号化する', '読む許可のある人には、そのまま見えます。'), ('運用の担当者から、ログを読む許可を外す', '失敗を調べられなくなります。'), ('Macie で、ロググループを調べる', 'Macie が調べるのは、S3 のオブジェクトです。')], why='データ保護ポリシーは、当てはまる所だけを隠します。logs:Unmask を持つ人だけが、元の値を見られます。'),
  dict(q='データ保護ポリシーを今日付けました。昨日のログを開くと、メールアドレスがまだ見えています。なぜですか。', a='隠れるのは、ポリシーを付けた後に届いたログだけだから',
   w=[('反映までに、いつも 7 日かかるから', '後から届いたログには、すぐに効きます。'), ('昨日のログは、別のリージョンにあるから', '同じロググループのログです。'), ('Logs Insights では、隠せないから', 'Logs Insights の結果でも隠れます。')], why='前から残っているログには効きません。必要なら、そのログを消すか、保持期間を短くします。')],
 skills=['S2'], kw=('ログの中の個人情報を、自動で隠す', 'CloudWatch Logs のデータ保護ポリシー', '守る'),
 src=[('機密のログをマスキングで守る', U + 'AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html')])

# ---------- ケース 8
D.case('ログを取り出して探す', 'その場で検索する', '昨夜から増えた失敗を、すぐに数えて調べたい',
 bad=dict(spec='cloudwatch:12 個のロググループ|数百万行 -> !users:担当者|ダウンロード -> !ci-search:手元で検索|1 時間かかる', chip_items=['ファイルが大きすぎて、開けない', 'グラフにするには、また作業が要る']),
 good=dict(spec='cloudwatch:12 個のロググループ|そのまま -> *cloudwatch:⑧Logs Insights|検索と集計 -> *users:担当者|数秒で分かる', chip_items=['複数のロググループを、まとめて検索', '5 分ごとの件数を、すぐグラフに']),
 problem='ログを手元に取り出すと、大きすぎて時間がかかります。障害の最中に、必要な行へすぐにたどり着けません',
 key='「CloudWatch Logs のログを対話的に検索」「運用の手間なし」→ CloudWatch Logs Insights',
 story='ケース7 で、ログを安心して開けるようになりました。月曜の朝、12 個のジョブのどれかが失敗を繰り返しています。担当者は、ロググループを 1 つずつ開いて、ログをダウンロードし始めました。',
 mech=dict(title='**絞る・取り出す・数える**を、つないで書く', rows=[
   F('Logs Insights の問い合わせ', Flow('cloudwatch:12 個のロググループ|期間を選ぶ -[①]-> ci-search:filter|ERROR だけ -[②]-> ci-list:parse|job の名前を取り出す -[③]-> *ci-check:stats|5 分ごとに数える'), color='blue'),
   F('④結果（例）', Tbl(('時刻', 'ジョブ', '失敗の数'), ('02:00', 'sales', '1'), ('02:05', 'sales', '48'), ('02:10', 'sales', '51'), hi=(1, 2)), color='purple')],
  steps=['調べるロググループと期間を選びます。filter で、必要な行だけに絞ります。', 'parse で、文の中から「job=sales」のような部分を取り出し、列にします。JSON のログなら、列は自動で見つかります。', 'stats と bin で、5 分ごと・ジョブごとに数えます。', '結果は表とグラフで見られ、ダッシュボードにも置けます。料金は調べたデータの量で決まるので、期間を絞ります。']),
 code=dict(title='ジョブごとの失敗を、**5 分ごと**に数える', sec='CloudWatch Logs Insights ・ クエリ', cap='画面で、12 個のロググループと昨夜の期間を選んで実行するクエリ',
  src='fields @timestamp, @message, @log\n| filter @message like /ERROR/ ①\n| parse @message "job=* status=*" as job, status ②\n| stats count(*) as errors by bin(5m), job ③\n| sort errors desc\n| limit 20',
  notes=[('行を絞る', 'ERROR を含む行だけにします。先に絞ると、後の処理が楽になります。'), ('列を取り出す', '* の所が、job と status という列になります。'), ('まとめて数える', 'bin(5m) が、時刻を 5 分ごとに区切ります。')]),
 quiz=[dict(q='次のクエリで分かることは、どれですか。', code='filter @type = "REPORT"\n| stats max(@duration) as longest by bin(1h)', a='1 時間ごとの、最も長かった実行の時間',
   w=[('1 時間ごとの、実行の回数', '回数なら count(*) を使います。'), ('1 時間より長くかかった実行の一覧', 'bin(1h) は、時刻を区切る単位です。'), ('すべての期間で、最も長かった 1 回の時間', 'by bin(1h) があるので、1 時間ごとに出ます。')], why='stats で最大を求め、by bin(1h) で 1 時間ごとにまとめています。'),
  dict(q='CloudWatch Logs にある 10 個のロググループから、直近 1 時間の失敗を、すぐに検索して数えます。サーバーも表の定義も用意したくありません。どれを使いますか。', a='CloudWatch Logs Insights',
   w=[('S3 にエクスポートして、Athena で調べる', '届くまで時間がかかり、表の定義も要ります。'), ('OpenSearch Service のドメインを作る', 'ドメインの用意と、送る設定が要ります。'), ('EMR のクラスターで、Spark を動かす', '直近 1 時間の検索には、大がかりすぎます。')], why='Logs Insights は、CloudWatch Logs のログを、用意なしでその場で検索できます。')],
 skills=['S4'], kw=('CloudWatch Logs を、すぐに検索・集計', 'CloudWatch Logs Insights', '調べる'),
 src=[('Logs Insights のサンプルクエリ', U + 'AmazonCloudWatch/latest/logs/CWL_QuerySyntax-examples.html')])

# ---------- ケース 9
D.case('ログ全部を毎回読む', '日付で分けて SQL で調べる', '3 年分の証跡から、1 日分の操作だけを安く調べたい',
 bad=dict(spec='users:監査の担当者|1 日分だけ見たい -> !athena:Athena|3 年分を読む -> !s3:証跡のログ|数 TB', chip_items=['料金は、読んだデータの量で決まる', '日付で絞っても、全部を読んでいる']),
 good=dict(spec='users:監査の担当者|WHERE で 1 日 -> *athena:⑨パーティション射影|場所を計算 -> *s3:その日のフォルダー|数 GB だけ', chip_items=['日付のフォルダーだけを読む', 'パーティションの登録は、要らない']),
 problem='パーティションのない表では、WHERE で日付を絞っても、Athena は S3 のファイルをすべて読みます。時間も料金も 3 年分かかります',
 key='「S3 の CloudTrail のログ」「SQL」「スキャンを減らす」→ Athena とパーティション射影',
 story='ケース8 で、今日のログはすぐに調べられます。次は、S3 に 3 年分たまった証跡のログです。監査の担当者が、去年の 6 月 3 日の操作を Athena で調べたところ、1 回の検索で数 TB を読んでいました。',
 mech=dict(title='日付から**フォルダーの場所を計算**する', rows=[
   F('パーティション射影のある表', Flow("users:WHERE で日付|timestamp = '2025/06/03' -[①]-> *athena:Athena|場所を計算 -[②]-> s3:…/2025/06/03/|この日だけ"), color='blue'),
   F('③新しい日のフォルダーの扱い', Tbl(('方法', '新しい日が増えたとき', '手間'), ('手で ALTER TABLE', '毎日、登録する', '多い'), ('Glue クローラー', '動かすたびに見つける', '少し'), ('パーティション射影', '規則から計算する', 'なし'), hi=(2,), w0=[1.2, 1.4, .8]), color='purple')],
  steps=['日付の列を WHERE に書きます。証跡のログは、S3 に年・月・日のフォルダーで分かれて届いています。', 'Athena が、設定した規則から場所を計算し、その日のフォルダーだけを読みます。', '毎日増えるログでは、パーティションを登録する手間がないことが効きます。', 'ログの保存の形も効きます。長く残す分を Parquet に変えておくと、必要な列だけを読めます。']),
 code=dict(title='証跡のログの表に、**日付の規則**を付ける', sec='Amazon Athena ・ パーティション射影', cap='CloudTrail の表の定義（列の並びは省略）と、1 日分だけを調べる SQL',
  src="CREATE EXTERNAL TABLE cloudtrail_logs ( ... )\nPARTITIONED BY (`timestamp` string) ①\nROW FORMAT SERDE\n 'org.apache.hive.hcatalog.data.JsonSerDe'\nLOCATION 's3://minato-audit-logs/AWSLogs/...'\nTBLPROPERTIES (\n 'projection.enabled'='true', ②\n 'projection.timestamp.type'='date',\n 'projection.timestamp.format'='yyyy/MM/dd',\n 'projection.timestamp.range'='2023/01/01,NOW',\n 'storage.location.template'=\n   's3://minato-audit-logs/AWSLogs/.../${timestamp}');\n\nSELECT eventtime, useridentity.arn, eventname\nFROM   cloudtrail_logs\nWHERE  \"timestamp\" = '2025/06/03' ③\n  AND  eventname = 'DeleteTable';",
  notes=[('分ける列', '日付の列を、パーティションにします。'), ('射影を使う', '範囲と形を書くと、Athena が場所を計算します。'), ('必ず日付で絞る', 'この条件がないと、2023 年からのすべてを読みます。')]),
 table=dict(title='ログの調べ方は、**どこに・いつまで・どう使うか**で選ぶ', sec='ログの分析のサービスの選び方', head=('サービス', 'ログの場所', '向いている場面'), hi=(1,), rows=[('Logs Insights', 'CloudWatch Logs', '障害の最中に、すぐに検索と集計'), ('Athena', 'S3', '長く残したログを、ときどき SQL で'), ('OpenSearch Service', 'OpenSearch の中', '全文検索と、見続けるダッシュボード'), ('EMR', 'S3・HDFS', '大量のログを、まとめて変換してから使う'), ('CloudTrail Lake', 'イベントデータストア', 'CloudTrail の記録を、全アカウントで')]),
 quiz=[dict(q='S3 に 3 年分ある CloudTrail のログを、月に数回、SQL で調べます。毎日増えるフォルダーの登録をなくし、読むデータも減らします。どうしますか。', a='Athena の表にパーティション射影を設定し、日付で絞って問い合わせる',
   w=[('Redshift のクラスターに、すべてのログを COPY する', '月に数回のために、クラスターの費用がかかり続けます。'), ('Athena の表をパーティションなしで作り、LIMIT 100 を付ける', 'LIMIT では、読むデータは減らないことが多く、日付でも絞れません。'), ('毎晩、Lambda で ALTER TABLE ADD PARTITION を実行する', '動きますが、登録のしくみを守る手間が残ります。')], why='パーティション射影は、規則から場所を計算するので、登録が要らず、その日のデータだけを読みます。'),
  dict(q='パーティション射影を設定した表で、次の SQL が数 TB を読みました。原因はどれですか。', code="SELECT count(*) FROM cloudtrail_logs\nWHERE eventname = 'DeleteTable';", a='パーティションの列（日付）で絞っていない',
   w=[('eventname の列が、大文字と小文字を区別するから', '結果の件数の話で、読む量は変わりません。'), ('count(*) は、必ず全期間を読むから', '日付で絞れば、その日だけを読みます。'), ('射影の範囲が NOW で終わっているから', '範囲の書き方として正しいです。')], why='eventname はファイルの中の列なので、開けてみるまで分かりません。日付の列も WHERE に書きます。')],
 skills=['S4'], kw=('S3 の長期のログを、SQL で安く', 'Athena とパーティション射影', '調べる'),
 src=[('パーティション射影での CloudTrail の表', U + 'athena/latest/ug/create-cloudtrail-table-partition-projection.html')])

# ---------- ケース 10
D.case('毎回 SQL を書いて監視する', '検索と画面に流し込む', '失敗の文を言葉で検索し、画面でいつも見ていたい',
 bad=dict(spec='users:運用の 20 人|SQL を書けない -> !athena:Athena|1 回ずつ実行 -> !s3:S3 のログ|数分前まで', chip_items=['「timeout に似た文」を探しにくい', '見続けると、検索の料金がかさむ']),
 good=dict(spec='cloudwatch:CloudWatch Logs|届いたらすぐ -> *opensearch:⑩OpenSearch|索引を作る -> *users:運用の 20 人|検索と画面', chip_items=['言葉で、すべてのログを検索', '画面は、数秒ごとに新しくなる']),
 problem='Athena は、ときどき集計するのに向いています。大勢が 1 日中、言葉で検索したり、画面を見続けたりする使い方には合いません',
 key='「全文検索」「ほぼリアルタイムのダッシュボード」「ログ分析」→ Amazon OpenSearch Service',
 story='ケース9 で、監査の担当者の検索は安くなりました。一方、運用の 20 人は「エラーの文の一部で探したい」「失敗の数を画面で監視したい」と言います。SQL を書かずに、です。',
 mech=dict(title='ログを**流し込み**、索引で検索する', rows=[
   F('ほぼリアルタイムの流れ', Flow('cloudwatch:ロググループ|フィルター -[①]-> firehose:Firehose|まとめて届ける -[②]-> *opensearch:OpenSearch|索引を作る -[③]-> users:Dashboards|検索・グラフ'), color='blue'),
   [F('④古いログは安い層へ', Flow('opensearch:ホット|直近 7 日 -> opensearch:UltraWarm|検索できる -> s3:コールド|必要なら戻す'), color='green', w=1.3),
    F('届かないログ', Cards(('Firehose の控え', '失敗した分を S3 に残す')), color='amber')]],
  steps=['CloudWatch Logs のサブスクリプションフィルターが、届いたログをすぐに送ります。', 'Firehose が、まとめて OpenSearch Service に届けます。Lambda を使って、直接送る方法もあります。', 'OpenSearch Dashboards で、言葉での検索と、グラフの画面を使います。', '索引は大きくなるので、Index State Management で、古い索引を UltraWarm やコールドストレージに移し、期限が来たら消します。']),
 table=dict(title='「見続ける」か「ときどき調べる」かで選ぶ', sec='OpenSearch Service と Athena の選び方', head=('比べる点', 'OpenSearch Service', 'Athena'), hi=(1,), rows=[('得意なこと', '言葉での全文検索・画面', 'SQL での集計'), ('データの新しさ', '届いてから数秒から数分', 'S3 に置かれた後'), ('料金の決まり方', 'ドメインを動かしている間', '読んだデータの量'), ('使い方', '大勢が 1 日中使う', '月に数回、監査で使う')]),
 quiz=[dict(q='運用チームが、アプリケーションのログを自由な言葉で検索し、失敗の数をほぼリアルタイムの画面で見ます。どの構成にしますか。', a='CloudWatch Logs から Firehose で OpenSearch Service に送り、Dashboards で見る',
   w=[('S3 にエクスポートし、Athena で検索する', '新しいログが届くまで時間がかかり、全文検索にも向いていません。'), ('CloudTrail Lake に送り、SQL で検索する', '運用チームが使うのは、SQL ではなく言葉での検索です。'), ('Redshift に COPY し、SQL で検索する', '読み込みの分だけ遅れ、全文検索にも向いていません。')], why='全文検索と、見続ける画面が要るログの分析には、OpenSearch Service が合います。')],
 skills=['S4', 'S5'], kw=('全文検索と、見続けるダッシュボード', 'Firehose → OpenSearch Service', '調べる'),
 src=[('ログの処理のサブスクリプション', U + 'AmazonCloudWatch/latest/logs/Subscriptions.html'), ('OpenSearch Dashboards', U + 'opensearch-service/latest/developerguide/dashboards.html'), ('UltraWarm', U + 'opensearch-service/latest/developerguide/ultrawarm.html')])

# ---------- ケース 11
D.case('CloudTrail で SQL を探す', 'Redshift の監査ログを出す', 'Redshift で、誰がどの SQL を実行したかを残したい',
 bad=dict(spec='users:分析の担当者|SELECT -> redshift:Redshift|実行した -x-> !cloudtrail:CloudTrail|API の記録だけ', chip_items=['クラスターを作った記録は残る', '中で実行した SQL は、残らない']),
 good=dict(spec='users:分析の担当者|SELECT -> *redshift:⑪監査ログ|有効にする -> *cloudwatch:CloudWatch Logs|SQL と人', chip_items=['接続・ユーザー・SQL の 3 種類', 'SQL の記録は、パラメータも変える']),
 problem='CloudTrail が残すのは、AWS の API の呼び出しです。データベースにつないで実行した SQL は、データベースの監査ログにしか残りません',
 key='「Redshift で実行された SQL を監査」→ 監査ログ ＋ enable_user_activity_logging を true',
 story='ケース10 で、ログの調べ方はそろいました。最後の宿題は、Redshift です。「顧客の表を SELECT した人」を CloudTrail で探しても、出てくるのはクラスターの設定を変えた記録だけでした。',
 mech=dict(title='**クラスターの外**と**中**で、記録する所が違う', rows=[
   [F('外：AWS の API', Flow('users:管理者|ModifyCluster -[①]-> cloudtrail:CloudTrail|API の記録'), color='green'),
    F('中：データベース', Flow('users:担当者|SELECT -[②]-> *redshift:監査ログ|SQL の記録'), color='blue')],
   F('③3 種類の監査ログ', Tbl(('ログ', '残ること', '要る設定'), ('接続ログ', 'ログインの成功と失敗、切断', '監査ログを有効にする'), ('ユーザーログ', 'ユーザーの作成・変更・削除', '監査ログを有効にする'), ('④ユーザーアクティビティログ', '実行された SQL', '＋ enable_user_activity_logging を true'), hi=(2,), w0=[1.4, 1.5, 1.8]), color='purple')],
  steps=['クラスターの作成や設定の変更は、AWS の API なので、CloudTrail に残ります。', 'データベースの中のことは、Redshift の監査ログに残ります。既定では無効です。', '届け先は、CloudWatch Logs か S3 です。CloudWatch Logs が勧められています。Redshift Serverless は CloudWatch Logs だけです。', '実行された SQL を残すには、もう 1 つ、パラメータグループの enable_user_activity_logging を true にします。片方だけでは、SQL は残りません。']),
 code=dict(title='監査ログは、**2 か所**を設定して初めて SQL が残る', sec='Amazon Redshift ・ 監査ログ', cap='AWS CLI で、監査ログを CloudWatch Logs に送り、SQL の記録も有効にするもの',
  src='aws redshift enable-logging \\\n  --cluster-identifier minato-dwh \\\n  --log-destination-type cloudwatch \\ ①\n  --log-exports connectionlog userlog useractivitylog\n\naws redshift modify-cluster-parameter-group \\\n  --parameter-group-name minato-dwh-params \\\n  --parameters \\\n    ParameterName=enable_user_activity_logging,\\\nParameterValue=true ②\n\n# 届く場所\n/aws/redshift/cluster/minato-dwh/useractivitylog ③',
  notes=[('届け先', 'CloudWatch Logs に、ログの種類ごとに届きます。'), ('SQL を残す', 'これが false のままだと、ユーザーアクティビティログは空です。'), ('ロググループ', 'Logs Insights で、表の名前から SQL を探せます。')]),
 quiz=[dict(q='Redshift の監査ログを有効にしました。接続の記録は届きますが、実行された SQL の記録が届きません。どうしますか。', a='パラメータグループの enable_user_activity_logging を true にする',
   w=[('CloudTrail のデータイベントを有効にする', 'データベースの中の SQL は、CloudTrail には残りません。'), ('届け先を、CloudWatch Logs から S3 に変える', '届け先を変えても、SQL は記録されません。'), ('行レベルのセキュリティを有効にする', '見える行を絞る機能です。')], why='ユーザーアクティビティログには、監査ログの有効化と、このパラメータの両方が必要です。'),
  dict(q='「Redshift のクラスターを、誰がいつ削除したか」を調べます。どこを見ますか。', a='CloudTrail の管理イベント',
   w=[('Redshift のユーザーアクティビティログ', 'SQL の記録で、クラスターの削除は出ません。'), ('Redshift の接続ログ', 'ログインと切断の記録です。'), ('CloudWatch のメトリクス', '数値だけで、誰かは分かりません。')], why='クラスターの削除は AWS の API の呼び出しなので、CloudTrail に残ります。')],
 skills=['S2', 'S5'], kw=('Redshift で実行された SQL の監査', '監査ログと enable_user_activity_logging', '残す'),
 src=[('Redshift のデータベースの監査ログ', U + 'redshift/latest/mgmt/db-auditing.html')])

# ---------- ケース 12
D.case('小さなログを 1 つずつ処理', 'EMR でまとめて整える', '1 日 5 TB のログを、朝までに調べられる形にしたい',
 bad=dict(spec='s3:生のログ|1 日 300 万ファイル -> !lambda:Lambda|1 つずつ変換 -> !athena:Athena|小さなファイルで遅い', chip_items=['変換が、朝までに終わらない', '変換した後も、ファイルが細かい']),
 good=dict(spec='s3:生のログ|1 日 300 万ファイル -> *emr:⑫EMR|並列にまとめる -> *athena:Athena|日付ごとの Parquet', chip_items=['S3DistCp で、小さなファイルを結合', '終わったら、クラスターを消す']),
 problem='小さなファイルが何百万個もあると、開け閉めだけで時間がかかります。1 つずつ処理する作りでは、量が増えると朝に間に合いません',
 key='「大量のログ」「Spark や Hadoop」「まとめて変換」→ Amazon EMR（S3DistCp・Spark）',
 story='ケース11 で、必要な記録はすべて残るようになりました。その結果、アクセスログも合わせて 1 日 5 TB、300 万ファイルになりました。夜の変換が、朝の会議に間に合いません。',
 mech=dict(title='**結合**してから、**変換**する', rows=[
   F('夜に動くクラスター', Flow('s3:生のログ|300 万ファイル -[①S3DistCp]-> emr:HDFS|大きなファイル -[②Spark]-> *s3:整えたログ|日付ごとの Parquet -[③]-> athena:Athena|SQL で調べる'), color='blue'),
   F('④ログの量と、使う機能', Tbl(('量や使い方', '機能'), ('届いたら、少しだけ形を変える', 'Firehose と Lambda'), ('毎日の変換。サーバーは持ちたくない', 'Glue の ETL ジョブ'), ('数 TB 以上を、Spark などで細かく調整して処理', 'EMR。EC2 のスポットで安く'), hi=(2,), w0=[1.6, 1.4]), color='purple')],
  steps=['S3DistCp が、小さなファイルを並列にコピーしながら、大きなファイルに結合します。', 'Spark で、必要な列だけを取り出し、日付ごとに分けた Parquet で S3 に書きます。', '調べるのは、整えた後のログです。Athena が読むデータの量が大きく減ります。', '終わったらクラスターが自動で消えるようにすると、費用は動いた時間だけです。量が少ないうちは、Firehose や Glue のほうが手間がかかりません。']),
 code=dict(title='小さなログを、**1 時間ごと**のファイルに結合', sec='Amazon EMR ・ S3DistCp', cap='EMR のクラスターにステップとして足す、S3DistCp の設定（JSON）',
  src='aws emr add-steps --cluster-id j-EXAMPLE \\\n  --steps file://combine.json\n\n# combine.json\n[{\n  "Name": "combine-access-logs",\n  "Type": "CUSTOM_JAR",\n  "Jar": "command-runner.jar", ①\n  "ActionOnFailure": "CONTINUE",\n  "Args": [\n    "s3-dist-cp",\n    "--src=s3://minato-raw-logs/2026/12/22/",\n    "--dest=hdfs:///logs/",\n    "--groupBy=.*access-([0-9]{10}).*", ②\n    "--targetSize=256", ③\n    "--outputCodec=gz" ]\n}]',
  notes=[('ステップで動かす', 'クラスターの中のコマンドを、順番に実行します。'), ('まとめる単位', '括弧の中（年月日と時）が同じファイルを、1 つに結合します。'), ('大きさの目安', '1 つのファイルを、およそ 256 MiB にします。')]),
 quiz=[dict(q='1 日 5 TB、300 万個の小さなログのファイルがあります。Spark での処理の前に、時間ごとの大きなファイルに結合します。EMR で何を使いますか。', a='S3DistCp の --groupBy と --targetSize',
   w=[('EMR のマスターノードで、cat コマンドを使う', '1 台で順番に処理するので、間に合いません。'), ('S3 のライフサイクルルール', '移動と削除だけで、結合はできません。'), ('Athena の LIMIT', '結果の行数を減らすだけです。')], why='S3DistCp は、名前の形が同じファイルを、並列にコピーしながら結合します。')],
 skills=['S5', 'S4'], kw=('1 日数 TB のログを、まとめて変換', 'Amazon EMR（S3DistCp・Spark）', '調べる'),
 src=[('S3DistCp', U + 'emr/latest/ReleaseGuide/UsingEMR_s3distcp.html')])

D.end()
D.build(('誰が何をしたか、', '後から分かる'), [('残す', 'CloudTrail・CloudWatch Logs・Redshift の監査ログ'), ('守る', '整合性の検証・保持期間・データ保護'), ('調べる', 'Logs Insights・Athena・OpenSearch・EMR')], '次は 4.5 プライバシーとガバナンス')
