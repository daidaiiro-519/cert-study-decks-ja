# -*- coding: utf-8 -*-
"""サービス辞書（その3：分析〜エンドユーザー向け）。書き方は svcdict_a.py と同じ。"""
from svcdict_a import add, G

add('kinesis', '流れ続けるデータを、順番どおりにためて、複数の処理で読む', 'シャードという単位で取り込みます。データは一定の期間残るので、複数のアプリが同じデータを、別々の速さで読めます。',
 ['クリックの記録をリアルタイムで集計する', '同じデータを 2 つの処理で使う'], ['リアルタイム', 'ストリーミング', '順序', '再処理'], [('firehose', 'S3 などに届けるだけなら Firehose。コードもシャードの管理も不要'), ('sqs', '1 件ずつ処理して消すなら SQS'), ('msk', 'Kafka のアプリをそのまま使うなら MSK')],
 'users:Web サイト|クリック > *kinesis:Kinesis Data Streams|24 時間保存 > lambda:Lambda・Flink|集計 + firehose:Firehose|S3 に保存', ['1 シャードの書き込みは、1 秒に 1 MB か 1,000 件。読み取りは 2 MB', '保持期間は既定 24 時間、最長 365 日', '特定のシャードに偏ったら（ホットシャード）、パーティションキーを見直す'], G + 'streams/latest/dev/introduction.html')
add('firehose', 'ストリームのデータを、S3・Redshift・OpenSearch などに自動で届ける', 'サイズか時間でまとめて（バッファ）書き込みます。Parquet への変換や、Lambda での加工もできます。',
 ['ログを S3 に、コードなしで届ける'], ['ほぼリアルタイム', '管理が不要', 'S3 に配信'], [('kinesis', 'データを残して何度も読む、独自の処理をするなら Data Streams'), ('glue', '定期的なバッチの変換は Glue')],
 'cwlogs:アプリのログ|送信 > *firehose:Data Firehose|Parquet に変換 > s3:Amazon S3|日付ごとに保存', ['動的パーティショニングで、データの中の値ごとにフォルダーを分ける', 'Firehose 自体は、データをためて再生することはできない'], G + 'firehose/latest/dev/what-is-this-service.html')
add('msk', 'Apache Kafka を、マネージドで使う', 'ブローカーの準備・パッチ・復旧を AWS が行い、Kafka の API はそのまま使えます。Serverless もあります。', ['既存の Kafka のアプリを移行する'], ['Kafka', 'コードを変えずに移行'], [('kinesis', 'Kafka が条件でなければ、Kinesis のほうが管理が少ない')],
 'ec2:プロデューサー|送信 > *msk:Amazon MSK|トピック > flink:Flink・Lambda|処理', ['MSK Connect で、Kafka Connect のコネクタを動かせる'], G + 'msk/latest/developerguide/what-is-msk.html')
add('flink', '流れるデータを、Apache Flink でリアルタイムに分析する', '時間の幅（ウィンドウ）ごとの集計、複数のストリームの結合、異常の検出などを、SQL・Java・Python で書きます。', ['直近 5 分の売上を集計する'], ['ストリーム処理', 'ウィンドウ集計', '状態を持つ処理'], [('lambda', '1 件ずつの簡単な処理は Lambda'), ('firehose', '届けるだけなら Firehose')],
 'kinesis:Kinesis・MSK|注文の流れ > *flink:Managed Service for Apache Flink|5 分ごとに集計 > opensearch:OpenSearch|画面に表示', ['旧称は Kinesis Data Analytics。SQL 版は終了した'], G + 'managed-flink/latest/java/what-is.html')
add('glue', 'データを探し、変換し、表の定義を管理する', 'クローラーが S3 などのデータから表の定義を作り、Data Catalog に登録します。ETL ジョブは Spark か Python で動き、サーバーの管理は不要です。',
 ['CSV を Parquet に変換する', '複数のサービスで同じ表の定義を使う'], ['サーバーレスの ETL', 'データカタログ', 'クローラー'], [('emr', 'Spark の細かい設定や、ほかの Hadoop のツールが必要なら EMR'), ('databrew', 'コードを書かない整形は DataBrew'), ('lambda', '小さなファイルの短い変換は Lambda')],
 's3:S3（元のデータ）|CSV > *glue:AWS Glue|変換とカタログ > s3:S3（変換後）|Parquet > athena:Amazon Athena|SQL', ['ジョブのブックマークで、処理済みのデータを飛ばす', '料金は DPU の数×時間', 'Glue Data Catalog は、Athena・Redshift Spectrum・EMR が共通で使う'], G + 'glue/latest/dg/what-is-glue.html')
add('databrew', 'コードを書かずに、データをきれいにする', '画面で 250 以上の変換を選び、レシピとして保存して繰り返し実行します。', ['分析の担当が、欠けた値や表記のゆれを直す'], ['ノーコード', 'データの前処理'], [('glue', 'コードで細かく変換するなら Glue の ETL ジョブ')],
 's3:Amazon S3|元のデータ > *databrew:Glue DataBrew|レシピで整形 > s3:Amazon S3|整えたデータ', ['プロファイルジョブで、データの品質と分布を見られる'], G + 'databrew/latest/dg/what-is.html')
add('gluedq', 'データの品質を、ルールで自動でチェックする', '「空の値がない」「件数が 1,000 以上」などのルールを DQDL で書き、ETL の途中や、カタログの表で評価します。', ['壊れたデータが分析に入るのを止める'], ['データ品質', 'DQDL', 'ルールの推奨'], [('databrew', 'DataBrew は、画面での整形とプロファイル')],
 'glue:Glue ジョブ|変換 > *gluedq:Glue Data Quality|ルールで評価 > cloudwatch:CloudWatch|不合格を通知', ['データを分析して、ルールを勧める機能がある'], G + 'glue/latest/dg/glue-data-quality.html')
add('athena', 'S3 のデータに、そのまま SQL を実行する', 'データを読み込む必要がなく、サーバーもありません。料金は、スキャンしたデータの量で決まります。',
 ['ログをときどき調べる', 'データレイクに SQL を投げる'], ['サーバーレスの SQL', 'アドホックな分析', 'S3 のデータを直接'], [('redshift', '毎日何度も使う複雑な集計は Redshift'), ('glue', '表の定義は Glue Data Catalog に置く')],
 's3:Amazon S3|Parquet + glue:Glue Data Catalog|表の定義 > *athena:Amazon Athena|SQL > quicksight:Quick Sight|グラフ', ['料金を下げる 3 つ：Parquet・ORC などの列形式、圧縮、パーティション', 'ワークグループで、チームごとに上限と費用を分ける', 'CTAS で、結果を別の形式で S3 に書ける'], G + 'athena/latest/ug/what-is.html')
add('redshift', '大量のデータを集計する、データウェアハウス', '列ごとに保存し、複数のノードで並列に処理します。Serverless では、ノードの管理も不要です。',
 ['数年分の売上を、毎日の報告で集計する', '複数の業務データを結合して分析する'], ['データウェアハウス', 'ペタバイト', 'BI'], [('athena', 'ときどきの SQL なら Athena'), ('rds', '1 件ずつの読み書き（OLTP）は RDS・Aurora')],
 's3:Amazon S3|COPY で読み込み > *redshift:Amazon Redshift|集計 > quicksight:Quick Sight|報告', ['大量の読み込みは、INSERT でなく COPY', '分散キー（結合する列）とソートキー（絞り込む列）で速くする', 'Spectrum で、S3 のデータを読み込まずに結合できる', 'データ共有で、コピーせずに別のクラスターに見せる'], G + 'redshift/latest/mgmt/welcome.html')
add('emr', 'Spark・Hadoop・Hive などで、大量のデータを分散処理する', 'EC2・EKS・Serverless の上で動きます。クラスターの設定を細かく変えられます。', ['既存の Spark・Hadoop の処理を移す', '数百 TB の変換'], ['Hadoop', 'Spark', 'ビッグデータ'], [('glue', '設定の少ないサーバーレスの ETL は Glue')],
 's3:Amazon S3|元のデータ > *emr:Amazon EMR|Spark で処理 > s3:Amazon S3|結果', ['タスクノードにはスポットを使える。プライマリとコアは、オンデマンドが安全', 'EMRFS で、データを S3 に置き、処理が終わったらクラスターを消せる'], G + 'emr/latest/ManagementGuide/emr-what-is-emr.html')
add('opensearch', '全文検索・ログの分析・ベクトル検索をする', '大量の文書やログを速く検索し、ダッシュボードで見られます。Serverless もあります。', ['商品の検索', 'ログをほぼリアルタイムで調べる', 'RAG のベクトル検索'], ['全文検索', 'ログの分析', 'あいまい検索'], [('cwlogs', '少量のログの検索なら CloudWatch Logs Insights'), ('dynamodb', 'キーで 1 件を取るなら DynamoDB')],
 'firehose:Firehose|ログを配信 > *opensearch:OpenSearch Service|検索 > users:運用の担当|ダッシュボード', ['UltraWarm・コールドで、古いログを安く残す', '専用のマスターノードを 3 台にして安定させる'], G + 'opensearch-service/latest/developerguide/what-is.html')
add('quicksight', '売上などのデータを、グラフとダッシュボードにする BI', 'S3・Athena・Redshift・RDS などをつなぎ、社員やお客さまに見せます。いまは Amazon Quick の中の Quick Sight という名前です。', ['経営の報告を、毎朝自動で更新する'], ['BI', 'ダッシュボード', '可視化'], [('grafana', 'システムの運用のメトリクスは Grafana')],
 'athena:Athena・Redshift|データ > *quicksight:Quick Sight|ダッシュボード > users:経営陣|閲覧', ['SPICE（インメモリ）に取り込むと速い', '行レベルセキュリティで、見せるデータを人ごとに変える'], G + 'quicksuite/latest/userguide/what-is.html')
add('lakeformation', 'データレイクの権限を、表・列・行の単位で管理する', 'Glue Data Catalog の表に、GRANT のような形で権限を付けます。Athena・Redshift Spectrum・EMR・Glue で効きます。', ['個人情報の列だけを隠す', '部門ごとに見せる行を変える'], ['列レベル・行レベル', 'データレイクの権限', 'LF タグ'], [('iam', 'IAM と S3 のポリシーだけでは、列の単位で分けられない'), ('datazone', '利用の申請と承認の窓口は DataZone')],
 's3:Amazon S3|データレイク > *lakeformation:Lake Formation|列で許可 > athena:Amazon Athena|見える列だけ', ['LF タグ（タグベースのアクセス制御）で、多数の表にまとめて権限を付ける', '別のアカウントにも共有できる'], G + 'lake-formation/latest/dg/what-is-lake-formation.html')
add('datazone', '社内のデータを、業務の言葉で探して、申請して使う', 'データの持ち主が公開し、使いたい人が申請し、承認されると権限が付きます。同じ機能が SageMaker Catalog にあります。', ['部門をまたいでデータを使う'], ['データカタログ', 'データガバナンス', '申請と承認'], [('lakeformation', '実際の権限の制御は Lake Formation が行う'), ('glue', 'Glue Data Catalog は、技術的な表の定義')],
 'glue:Glue・Redshift|データの資産 > *datazone:DataZone|公開と申請 > users:分析の担当|承認後に利用', ['プロジェクトの単位で、人とデータをまとめる'], G + 'datazone/latest/userguide/what-is-datazone.html')
add('dataexchange', 'ほかの会社のデータを探して購読し、AWS で使う', '天気・金融・人口などのデータを、S3・API・Redshift などで受け取ります。', ['外部のデータを分析に足す'], ['サードパーティのデータ', '購読'], [('marketplace', 'ソフトウェアの購入は Marketplace')],
 'internet:データの提供元|公開 > *dataexchange:AWS Data Exchange|購読 > s3:Amazon S3|分析に使う', ['サービスの終了日が決まっている（2028 年 2 月 28 日）'], G + 'data-exchange/latest/userguide/what-is.html')
add('cleanrooms', '元のデータを見せずに、ほかの会社と一緒に分析する', '互いの表を持ち寄り、決めたルールに合う集計の結果だけを見られます。', ['広告主と、共通の顧客の数を調べる'], ['生データを共有しない', '共同の分析'], [('ram', 'RAM や Redshift のデータ共有は、データそのものを見せる')],
 's3:自社の顧客データ|相手には見えない + s3:相手の会社のデータ|自社には見えない > *cleanrooms:AWS Clean Rooms|ルールの範囲で集計 > users:両社|集計の結果だけ', ['分析ルールと、差分プライバシーで、個人を特定できないようにする'], G + 'clean-rooms/latest/userguide/what-is.html')
add('iceberg', 'データレイクの表に、更新・削除・過去の時点の参照を加える表の形式', 'S3 のファイルの上に、表の履歴を持ちます。Athena・Glue・EMR・Redshift から同じ表を使えます。', ['データレイクの行を、更新・削除する', '昨日の時点のデータを見る'], ['ACID', 'タイムトラベル', 'スキーマの進化'], [('s3tables', 'S3 Tables は、Iceberg の表の管理を自動にする')],
 'glue:Glue・EMR|MERGE で更新 > *iceberg:Iceberg の表|S3 に保存 > athena:Amazon Athena|過去の時点も検索', ['小さなファイルが増えるので、定期的な圧縮（コンパクション）が必要'], G + 'athena/latest/ug/querying-iceberg.html')

add('sagemaker', '機械学習のモデルを、作る・学習する・公開する・監視する', 'ノートブック、学習ジョブ、自動チューニング、エンドポイント、パイプラインなどを、1 つのサービスで使えます。',
 ['自社のデータで、独自のモデルを学習する', 'モデルを API として公開する'], ['モデルの学習', 'エンドポイント', 'MLOps'], [('bedrock', '既存の基盤モデルを API で使うなら Bedrock'), ('comprehend', '感情分析や文字起こしなど、決まった用途は専用の AI サービス')],
 's3:Amazon S3|学習データ > *sagemaker:SageMaker AI|学習 > ecr:モデルレジストリ|承認 > lambda:エンドポイント|推論', ['推論の方式：リアルタイム・サーバーレス・非同期（大きな入力）・バッチ変換', '学習にスポットを使うと安くなる。チェックポイントを S3 に残す', 'Clarify・Model Monitor・Ground Truth・Debugger・A2I は、新規の受付が終了'], G + 'sagemaker/latest/dg/whatis.html')
add('smus', '分析・機械学習・生成 AI の作業を、1 つの画面で行う', 'SQL・ノートブック・モデルの開発・データの検索を、プロジェクトの単位でまとめます。', ['分析の担当と機械学習の担当が、同じデータで作業する'], ['統合された開発環境', 'プロジェクト'], [('sagemaker', 'モデルの学習と公開の中身は SageMaker AI')],
 'users:データの担当|サインイン > *smus:SageMaker Unified Studio|プロジェクト > athena:Athena・Redshift・Bedrock|同じ画面で利用', ['データの公開と申請には、SageMaker Catalog を使う'], G + 'sagemaker-unified-studio/latest/userguide/what-is-sagemaker-unified-studio.html')
add('bedrock', '複数の会社の基盤モデルを、1 つの API で使う', 'Claude・Nova・Llama などを、サーバーなしで呼びます。社内の文書で答えるナレッジベース、危ない内容を止めるガードレール、評価の機能があります。',
 ['社内の文書に答えるチャットボット', '文章の要約と作成'], ['基盤モデル', 'RAG', 'ガードレール'], [('sagemaker', '独自のモデルを一から学習するなら SageMaker AI'), ('agentcore', 'エージェントを本番で動かす基盤は AgentCore'), ('amazonq', '作らずに使う、完成したアシスタントは Q・Quick')],
 'users:社員|質問 > lambda:AWS Lambda|アプリ > *bedrock:Amazon Bedrock|基盤モデル > opensearch:ナレッジベース|社内の文書を検索', ['最新の情報で答えさせる → RAG（ナレッジベース）。話し方や形式を変える → ファインチューニング', '入力と出力は、基盤モデルの学習に使われず、モデルの提供元にも渡らない', '料金：オンデマンド・バッチ・プロビジョンドスループット'], G + 'bedrock/latest/userguide/what-is-bedrock.html')
add('agentcore', 'AI エージェントを、本番で安全に動かすための基盤', '実行の環境（Runtime）、記憶（Memory）、ツールの接続（Gateway）、権限（Identity）、監視（Observability）などを、必要な分だけ使えます。', ['作ったエージェントを、多くの利用者に提供する'], ['エージェントの実行環境', 'MCP', 'セッションの分離'], [('bedrock', 'モデルの呼び出しは Bedrock'), ('strands', 'エージェントのコードを書く枠組みは Strands など')],
 'users:利用者|依頼 > *agentcore:AgentCore Runtime|エージェント > lambda:AgentCore Gateway|社内の API をツールに + bedrock:Amazon Bedrock|モデル', ['どの枠組み・どのモデルのエージェントでも動かせる', 'セッションごとに、分かれた環境で動く'], G + 'bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html')
add('amazonq', '仕事と開発を助ける、AWS の生成 AI アシスタント', 'Q Developer は、コードの作成・変換・AWS の質問に答えます。Q Business は、社内のデータに答えます。', ['コードの説明とテストの作成', 'AWS のコンソールで質問する'], ['コーディングの支援', '社内データに答える'], [('kiro', '仕様から開発を進める IDE は Kiro'), ('bedrock', '自分のアプリに AI を入れるなら Bedrock')],
 'users:開発者|質問 > *amazonq:Amazon Q Developer|回答とコード > ci-code:アプリのコード|変更', ['Q Business は、新規の受付が終了（後継は Amazon Quick）', 'Q Developer の IDE プラグインは、2027 年 4 月 30 日で終了（後継は Kiro）'], G + 'amazonq/latest/qdeveloper-ug/what-is.html')
add('kiro', '仕様を先に決めて、AI と開発する IDE と CLI', '要件・設計・タスクの文書を作り、それに沿ってコードを書かせます。', ['仕様を残しながら、AI にコードを書かせる'], ['仕様駆動の開発', 'エージェント'], [('amazonq', 'Q Developer は、コンソールなどでの質問にも答える')],
 'users:開発者|要件 > *kiro:Kiro|仕様とコード > codecommit:Git リポジトリ|保存', ['ステアリングの文書で、プロジェクトの決まりを伝える'], 'https://kiro.dev/docs/')
add('comprehend', '文章から、感情・言葉・個人情報を取り出す', '学習なしで、感情（肯定・否定）、人名や会社名、言語、PII を見つけます。独自の分類も作れます。', ['口コミの感情を集計する', '問い合わせの文から個人情報を隠す'], ['感情分析', 'エンティティの抽出', 'PII'], [('bedrock', '自由な要約や作文は Bedrock'), ('macie', 'S3 のファイル全体の PII の検査は Macie')],
 's3:お客さまの声|文章 > *comprehend:Amazon Comprehend|感情を判定 > quicksight:Quick Sight|集計を表示', ['トピックモデリングは、新規の受付が終了'], G + 'comprehend/latest/dg/what-is.html')
add('rekognition', '画像と動画から、物・顔・文字・不適切な内容を見つける', '学習なしの API で使えます。Custom Labels で、自社の製品などの独自の対象も学習できます。', ['投稿の画像を審査する', '顔で本人を確認する'], ['画像の分析', 'コンテンツモデレーション'], [('textract', '書類の文字と表の読み取りは Textract')],
 's3:投稿された画像|アップロード > *rekognition:Amazon Rekognition|不適切な内容を検出 > lambda:AWS Lambda|非公開にする', ['結果には信頼度のスコアが付く。しきい値は用途で変える'], G + 'rekognition/latest/dg/what-is.html')
add('textract', '書類の画像から、文字・表・フォームの値を取り出す', '単なる OCR でなく、「請求番号：123」のような項目と値の組や、表の構造も返します。', ['請求書と申込書の入力を自動にする'], ['OCR', 'フォームと表', '請求書'], [('rekognition', '看板など、写真の中の短い文字は Rekognition'), ('comprehend', '取り出した文章の意味の分析は Comprehend')],
 's3:請求書の PDF|スキャン > *textract:Amazon Textract|項目と値を抽出 > dynamodb:DynamoDB|保存', ['請求書・身分証・融資の書類には、専用の API がある'], G + 'textract/latest/dg/what-is.html')
add('transcribe', '音声を文字にする', '録音したファイルと、リアルタイムの音声に対応します。話者の区別、専門用語の辞書、PII の削除ができます。', ['コールセンターの会話を文字にする', '動画に字幕を付ける'], ['音声 → テキスト', '字幕'], [('polly', '逆に、テキストを音声にするのは Polly')],
 's3:通話の録音|音声 > *transcribe:Amazon Transcribe|文字に変換 > comprehend:Comprehend|感情を分析', ['カスタム語彙で、製品名などの認識を良くする'], G + 'transcribe/latest/dg/what-is.html')
add('translate', '文章を、ほかの言語に翻訳する', '75 の言語に対応し、リアルタイムとバッチで使えます。', ['商品の説明を、多言語で表示する'], ['機械翻訳', '多言語'], [('bedrock', '文体や背景に合わせた翻訳は、基盤モデルも候補')],
 's3:日本語の説明|文章 > *translate:Amazon Translate|英語に翻訳 > cloudfront:Web サイト|多言語で表示', ['カスタム用語集で、ブランド名の訳を固定する'], G + 'translate/latest/dg/what-is.html')
add('polly', 'テキストを、自然な音声にする', '音声の種類を選び、SSML で読み方・間・強さを調整します。', ['記事の読み上げ', '電話の自動応答の音声'], ['テキスト → 音声', '読み上げ'], [('transcribe', '逆に、音声を文字にするのは Transcribe'), ('lex', '会話の流れを作るのは Lex')],
 'lambda:記事の文章|テキスト > *polly:Amazon Polly|音声を作成 > s3:Amazon S3|mp3', ['レキシコンで、固有名詞の読みを決める'], G + 'polly/latest/dg/what-is.html')
add('lex', '音声とテキストで会話する、チャットボットを作る', '目的（インテント）と、必要な情報（スロット）を決めると、足りない情報を聞き返します。', ['予約や配送状況の、自動の受付'], ['チャットボット', 'インテントとスロット'], [('bedrock', '自由な会話や文書に基づく答えは Bedrock'), ('connect', '電話の窓口全体は Amazon Connect。その中で Lex を使う')],
 'users:お客さま|「予約したい」 > *lex:Amazon Lex|日時を聞く > lambda:AWS Lambda|予約を登録', ['Amazon Connect とつなぐと、電話の自動応答になる'], G + 'lexv2/latest/dg/what-is.html')
add('kendra', '社内の文書を、自然な文で検索する', 'S3・SharePoint などの文書を取り込み、質問に合う答えと文書を返します。', ['社内の規程を質問で探す'], ['エンタープライズ検索', '自然言語の検索'], [('opensearch', 'キーワードや条件を細かく作る検索は OpenSearch'), ('bedrock', '文書から文章で答えさせるなら、Bedrock のナレッジベース')],
 's3:社内の文書|取り込み > *kendra:Amazon Kendra|検索 > users:社員|答えと文書', ['新規の受付は終了。新しく作るなら、Bedrock のナレッジベースや OpenSearch'], G + 'kendra/latest/dg/what-is-kendra.html')
add('personalize', '利用者ごとのおすすめを作る', '閲覧や購入の履歴からモデルを作り、おすすめの商品を API で返します。機械学習の専門知識は不要です。', ['通販サイトのおすすめ', 'メールの内容を人ごとに変える'], ['レコメンデーション', 'パーソナライズ'], [('sagemaker', '独自のアルゴリズムで作るなら SageMaker AI')],
 's3:購入の履歴|データ > *personalize:Amazon Personalize|モデル > apigw:Web サイト|おすすめを表示', ['イベントトラッカーで、今の行動をすぐに反映する'], G + 'personalize/latest/dg/what-is-personalize.html')
add('strands', 'AI エージェントを、少ないコードで作るオープンソースの SDK', 'モデル・ツール・プロンプトの 3 つを渡すと、モデルが自分で手順を考えてツールを使います。', ['Python で、ツールを使うエージェントを作る'], ['オープンソース', 'エージェントの SDK'], [('agentcore', '作ったエージェントを動かす場所は AgentCore'), ('bedrock', 'モデルは Bedrock などから選ぶ')],
 'ci-code:Python のコード|ツールを定義 > *strands:Strands Agents|手順を判断 > bedrock:Amazon Bedrock|モデル', ['複数のエージェントの連携と、MCP のツールに対応'], 'https://strandsagents.com/')

add('cfn', 'AWS のリソースを、テンプレートで作り、変更し、削除する', 'YAML か JSON に書いた構成を、スタックとしてまとめて作ります。途中で失敗すると、元に戻します。',
 ['本番と開発に、同じ環境を作る', '複数のアカウントとリージョンに配る（StackSets）'], ['IaC', 'テンプレート', 'ドリフト検出'], [('cdk', 'プログラミング言語で書くなら CDK'), ('beanstalk', 'アプリの環境を任せるなら Elastic Beanstalk'), ('terraform', '複数のクラウドを同じ道具で扱うなら Terraform')],
 'ci-code:テンプレート|YAML > *cfn:CloudFormation|スタックを作成 > vpc:VPC・EC2・RDS|まとめて作成', ['変更セットで、実行の前に、何が変わるかを確かめる', 'DeletionPolicy: Retain・Snapshot で、削除のときに DB を残す', 'ドリフト検出で、手作業の変更を見つける'], G + 'AWSCloudFormation/latest/UserGuide/Welcome.html')
add('cdk', 'TypeScript や Python などの言語で、AWS の構成を書く', '書いたコードを CloudFormation のテンプレートに変えて（synth）、デプロイします。', ['使い慣れた言語で、部品を再利用しながら作る'], ['プログラミング言語で IaC', 'コンストラクト'], [('cfn', 'CDK の裏側では CloudFormation が動く'), ('sam', 'サーバーレスだけなら SAM のテンプレートも簡単')],
 'ci-code:CDK のコード|TypeScript > *cdk:AWS CDK|cdk deploy > cfn:CloudFormation|スタック', ['L1：CloudFormation と同じ。L2：安全な既定値つき。L3：複数のリソースのパターン', '初回は cdk bootstrap が必要'], G + 'cdk/v2/guide/home.html')
add('terraform', '複数のクラウドの構成を、同じ言語で書くツール', 'HashiCorp 社のツールです。HCL で書き、状態ファイル（state）で、実際のリソースとの差を管理します。', ['AWS とほかのクラウドを、同じ道具で管理する'], ['マルチクラウド', 'HCL', 'state'], [('cfn', 'AWS だけなら、CloudFormation は状態の管理が不要')],
 'ci-code:HCL のコード|plan > *terraform:Terraform|apply > ec2:AWS のリソース|作成', ['state は、S3 のバックエンドなどで共有し、ロックする'], 'https://developer.hashicorp.com/terraform/docs')
add('codepipeline', 'ソース → ビルド → テスト → デプロイを、自動でつなぐ', 'リポジトリの変更をきっかけに、段階を順に進めます。手動の承認も入れられます。', ['コードを変えたら、本番まで自動で届ける'], ['CI/CD', '承認のステージ'], [('codebuild', 'ビルドとテストの実行は CodeBuild'), ('codedeploy', 'サーバーへの配布は CodeDeploy')],
 'codecommit:Git リポジトリ|変更 > *codepipeline:CodePipeline|段階を管理 > codebuild:CodeBuild|テスト > codedeploy:CodeDeploy|配布', ['成果物（アーティファクト）は、S3 を通して次の段階に渡る', '別のアカウントへのデプロイには、クロスアカウントのロールと KMS キーが必要'], G + 'codepipeline/latest/userguide/welcome.html')
add('codebuild', 'コードをビルドし、テストする', 'buildspec.yml に書いたコマンドを、使い捨ての環境で実行します。使った時間だけ課金されます。', ['コンテナイメージを作って ECR に入れる', 'テストを自動で実行する'], ['buildspec.yml', 'ビルドサーバーを管理しない'], [('codepipeline', '全体の流れは CodePipeline'), ('codeartifact', 'パッケージの保存は CodeArtifact')],
 'codecommit:Git リポジトリ|ソース > *codebuild:CodeBuild|テストとビルド > ecr:Amazon ECR|イメージ', ['段階は install → pre_build → build → post_build', '認証情報は、Secrets Manager か Parameter Store から取る', 'キャッシュ（S3・ローカル）で速くする'], G + 'codebuild/latest/userguide/welcome.html')
add('codedeploy', 'EC2・Lambda・ECS に、止めずに新しいバージョンを出す', 'appspec.yml に手順を書きます。アラームが鳴ると、自動で前のバージョンに戻します。', ['Lambda の 10% だけを新しいバージョンにする'], ['Blue/Green', 'カナリア', 'リニア', '自動のロールバック'], [('beanstalk', '環境ごと任せるなら Elastic Beanstalk'), ('codepipeline', '全体の流れは CodePipeline')],
 'codepipeline:CodePipeline|新しいバージョン > *codedeploy:CodeDeploy|10% → 100% > lambda:Lambda・ECS・EC2|切り替え', ['カナリア：一部に出し、待って残り全部。リニア：同じ割合ずつ増やす', 'EC2 とオンプレミスには、CodeDeploy エージェントが必要'], G + 'codedeploy/latest/userguide/welcome.html')
add('codecommit', '非公開の Git リポジトリを、AWS で使う', 'IAM で権限を管理し、保存中も通信中も暗号化されます。', ['ソースコードを AWS の中に置く'], ['Git', 'IAM で権限'], [('codeartifact', 'ビルドした後のパッケージは CodeArtifact')],
 'users:開発者|git push > *codecommit:CodeCommit|ソース > codepipeline:CodePipeline|自動で開始', ['HTTPS（Git 認証情報）か SSH で接続する'], G + 'codecommit/latest/userguide/welcome.html')
add('codeartifact', 'npm・pip・Maven などのパッケージを保存し、配る', '公開のリポジトリを上流につなぎ、取得したパッケージをキャッシュします。', ['社内のライブラリを共有する', '使えるパッケージを管理する'], ['パッケージの管理', '依存関係'], [('ecr', 'コンテナイメージは ECR'), ('codecommit', 'ソースコードは Git リポジトリ')],
 'internet:npm の公開レジストリ|上流 > *codeartifact:CodeArtifact|キャッシュ > codebuild:CodeBuild|依存を取得', ['認証トークンの期限は、最長 12 時間'], G + 'codeartifact/latest/ug/welcome.html')
add('codeguru', 'コードの問題と、処理の重い所を見つける', 'Reviewer はコードの欠陥を、Profiler は、動いているアプリの CPU の使い方を調べました。', ['本番のアプリで、重い関数を見つける'], ['コードレビューの自動化', 'プロファイリング'], [('xray', 'サービスの間の遅れは X-Ray'), ('amazonq', 'コードのレビューとセキュリティのスキャンは、Q Developer・Kiro')],
 'lambda:動いているアプリ|CPU の使い方 > *codeguru:CodeGuru Profiler|重い関数を表示 > users:開発者|直す', ['CodeGuru Reviewer は、新規の受付が終了'], G + 'codeguru/latest/profiler-ug/what-is-codeguru-profiler.html')
add('amplify', 'Web・モバイルアプリを、フロントエンドからまとめて作る', 'Git とつないでサイトをホスティングし、認証・データ・ストレージのバックエンドも、TypeScript で定義できます。', ['React のアプリを、すぐに公開する'], ['フロントエンドの開発者', 'ホスティング', 'フルスタック'], [('cloudfront', '静的なファイルだけなら、S3 + CloudFront でもよい')],
 'codecommit:Git リポジトリ|push > *amplify:AWS Amplify|ビルドと公開 > users:利用者|Web アプリ', ['ブランチごとに、確認用の環境を作れる'], G + 'amplify/latest/userguide/welcome.html')
add('sdk', 'プログラムやコマンドから、AWS を操作する', 'SDK は、署名・再試行・ページ分けを自動で行います。CLI は、コマンドと自動化のスクリプトに使います。', ['アプリから S3 に保存する', '決まった操作をスクリプトにする'], ['プログラムからのアクセス', '指数バックオフ', 'ページネーション'], [('cloudshell', 'ブラウザで CLI を使うなら CloudShell'), ('cfn', '環境の作成は、スクリプトより CloudFormation')],
 'ci-code:アプリ・スクリプト|呼び出し > *sdk:AWS SDK・CLI|署名と再試行 > s3:AWS の API|実行', ['認証情報は決まった順番で探される。EC2・Lambda ではロールを使う', 'スロットリングは、指数バックオフとジッターで再試行する'], 'https://docs.aws.amazon.com/sdkref/latest/guide/overview.html')
add('cloudshell', 'ブラウザだけで、AWS CLI を使う', 'コンソールの権限のまま、CLI や Python が入った端末を開けます。', ['PC に何も入れずに、コマンドを試す'], ['ブラウザの端末', 'インストール不要'], [('sdk', '自分の PC やサーバーで使うなら、AWS CLI を入れる'), ('ssm', 'EC2 の中に入るのは Session Manager')],
 'users:利用者|コンソール > *cloudshell:CloudShell|CLI を実行 > s3:AWS のリソース|操作', ['無料。ホームに、リージョンごとに 1 GB の保存領域がある'], G + 'cloudshell/latest/userguide/welcome.html')

add('dms', 'データベースを、ほとんど止めずに移行する', '最初に全件を移し（フルロード）、その間の変更も追いかけて反映します（CDC）。元の DB は動いたままです。',
 ['オンプレミスの Oracle を Aurora に移す', 'DB の変更を S3 に送り続ける'], ['最小のダウンタイム', '継続的なレプリケーション', 'CDC'], [('sct', '違うエンジンへの、表やプログラムの変換は SCT か DMS Schema Conversion'), ('datasync', 'ファイルの移行は DataSync')],
 'onprem:社内の Oracle|元の DB > *dms:AWS DMS|全件＋変更 > aurora:Amazon Aurora|移行先', ['移行元か移行先の、少なくとも一方が AWS にある必要がある', '違うエンジンなら、先にスキーマを変換する'], G + 'dms/latest/userguide/Welcome.html')
add('sct', '違う DB エンジンに合わせて、スキーマとプログラムを変換する', '表の定義、ストアドプロシージャ、アプリの中の SQL を変換し、自動で直せない所を報告します。', ['Oracle から PostgreSQL に変える'], ['異種間の移行', 'スキーマの変換'], [('dms', 'データそのものの移行は DMS')],
 'onprem:社内の Oracle|スキーマ > *sct:Schema Conversion Tool|変換と報告 > aurora:Aurora PostgreSQL|新しいスキーマ', ['同じエンジンの移行なら不要', 'DMS の中で使える Schema Conversion もある'], G + 'SchemaConversionTool/latest/userguide/CHAP_Welcome.html')
add('mgn', 'サーバーを、そのまま EC2 に移行する', '現在の正式名は AWS Transform MGN です。オンプレミスや、ほかのクラウドのサーバーを、ブロック単位で複製し続け、テストの後に短い停止で切り替えます。', ['数十台のサーバーを、作り直さずに移す'], ['リフト＆シフト', 'リホスト'], [('dms', 'データベースだけを移すなら DMS'), ('drs', '災害対策として使い続けるなら Elastic Disaster Recovery')],
 'onprem:社内のサーバー|複製を続ける > *mgn:AWS Transform MGN|テスト起動 > ec2:Amazon EC2|切り替え', ['移行元のサーバーに、エージェントを入れる'], G + 'mgn/latest/ug/what-is-application-migration-service.html')
add('datasync', 'オンプレミスと AWS の間で、ファイルを速く安全に転送する', 'NFS・SMB・HDFS・S3 などの間を、並列に転送し、内容が正しいかも確かめます。差分だけの定期実行もできます。',
 ['社内のファイルサーバーを S3 に移す', 'EFS のデータを別のリージョンに送る'], ['オンラインの転送', 'スケジュール', '整合性の検証'], [('sgw', '社内から使い続けるなら Storage Gateway'), ('transfer', '取引先が SFTP で送ってくるなら Transfer Family')],
 'onprem:社内の NAS|NFS・SMB > *datasync:AWS DataSync|差分を転送 > s3:S3・EFS・FSx|保存', ['オンプレミスからは、エージェント（仮想マシン）を置く', '使う帯域の上限を決められる'], G + 'datasync/latest/userguide/what-is-datasync.html')
add('transfer', 'SFTP・FTPS・AS2 で、取引先とファイルを受け渡す', '取引先は今までのクライアントのまま、ファイルは S3 か EFS に直接入ります。', ['SFTP サーバーの運用をやめる'], ['SFTP', '取引先とのファイルの受け渡し'], [('datasync', '自社のデータの大量の移行は DataSync')],
 'users:取引先|SFTP > *transfer:Transfer Family|受け取り > s3:Amazon S3|ファイル', ['認証は、サービスの中・Active Directory・独自の ID プロバイダーから選ぶ'], G + 'transfer/latest/userguide/what-is-aws-transfer-family.html')
add('snow', '専用の機器で、データを物理的に運ぶ（提供は終了）', '回線では何週間もかかる大量のデータを、機器に入れて送るサービスでした。', ['試験の問題で「回線が遅く、数十 TB を移す」と出たときの、古い正解'], ['オフラインの転送', 'ペタバイト'], [('datasync', '今は、DataSync か Direct Connect でのオンラインの転送'), ('dx', '大量のデータを続けて送るなら Direct Connect')],
 'onprem:社内のデータ|機器に入れる > *snow:Snowball Edge|輸送 > s3:Amazon S3|取り込み', ['Snowball Edge は 2025 年 11 月に、Snowmobile も提供が終了', '持ち込んで転送するなら AWS Data Transfer Terminal'], G + 'snowball/latest/developer-guide/whatisedge.html')
add('migrationhub', '移行の計画と進み具合を、1 か所で見る', '社内のサーバーの調査結果と、MGN・DMS の進み具合をまとめて表示します。', ['多数のアプリの移行を管理する'], ['移行の追跡', '可視化'], [('mgn', '移行を実行するのは MGN・DMS')],
 'mgn:MGN・DMS|進み具合 > *migrationhub:Migration Hub|まとめて表示 > users:移行の担当|確認', ['新規の受付は終了。新しい移行の計画は AWS Transform'], G + 'migrationhub/latest/ug/whatishub.html')

add('costexplorer', '費用の推移と内訳を、グラフで分析する', 'サービス・アカウント・タグごとに絞り込み、最長 13 か月の実績と、これからの予測を見られます。', ['先月の費用が増えた原因を調べる'], ['費用の可視化', '傾向', '予測'], [('budgets', '超えたときに通知するのは Budgets'), ('cur', '1 時間ごとの最も細かい明細は CUR'), ('pricingcalc', '作る前の見積もりは Pricing Calculator')],
 'ec2:AWS の利用|費用 > *costexplorer:Cost Explorer|グラフで分析 > users:担当者|原因を調べる', ['Savings Plans とリザーブドインスタンスの推奨も出る', 'おかしな増加の検出は、Cost Anomaly Detection'], G + 'cost-management/latest/userguide/ce-what-is.html')
add('budgets', '予算を決めて、超えそうなときに知らせる', '実績と予測の両方で通知できます。Budgets Actions で、IAM ポリシーの適用や EC2 の停止も自動にできます。', ['月 100 ドルを超えそうなら通知する'], ['予算のしきい値', '予測で通知'], [('costexplorer', '原因を調べるのは Cost Explorer'), ('cloudwatch', 'CloudWatch の請求アラームは、実績だけ（us-east-1）')],
 'ec2:AWS の利用|費用 > *budgets:AWS Budgets|80% を超えた > sns:メール・SNS|通知', ['費用・使用量・リザーブドと Savings Plans の利用率に、予算を作れる'], G + 'cost-management/latest/userguide/budgets-managing-costs.html')
add('cur', '最も細かい請求の明細を、S3 に出力する', 'リソースごと・1 時間ごとの使用量と費用を、Athena や Quick Sight で分析します。いまは Data Exports から CUR 2.0 を作ります。', ['部門ごとに費用を配分する'], ['最も詳細', 'S3 に出力', 'リソース単位'], [('costexplorer', '画面ですぐに見るなら Cost Explorer')],
 '*cur:コストと使用状況レポート|毎日出力 > s3:Amazon S3|明細 > athena:Amazon Athena|SQL で分析', ['リソース ID を含める設定にすると、1 つずつの費用が分かる'], G + 'cur/latest/userguide/what-is-cur.html')
add('savingsplans', '1 年か 3 年使う約束で、料金を下げる', 'Savings Plans は「1 時間に何ドル使うか」を、リザーブドインスタンスは「どのインスタンスを使うか」を約束します。', ['常に動く本番のサーバーを安くする'], ['1 年・3 年のコミット', '最大 72%', '柔軟性'], [('spot', '中断してよい処理は、スポットが最も安い')],
 '*savingsplans:Savings Plans|1 時間 10 ドルを約束 > ec2:EC2・Fargate・Lambda|割引で利用', ['Compute Savings Plans：最大 66%。リージョン・ファミリー・Fargate・Lambda をまたげる', 'EC2 Instance Savings Plans：最大 72%。リージョンとファミリーを固定', 'Database Savings Plans：最大 35%。Aurora・RDS・DynamoDB・ElastiCache・OpenSearch などをまたげる', 'SageMaker AI Savings Plans：最大 64%'], G + 'savingsplans/latest/userguide/what-is-savings-plans.html')
add('pricingcalc', '作る前に、AWS の費用を見積もる', 'サービスと使用量を入れると、月と年の費用が出ます。見積もりはリンクで共有できます。', ['新しいシステムの費用を、提案に入れる'], ['見積もり', '導入の前'], [('costexplorer', '使った後の分析は Cost Explorer')],
 'users:設計者|構成と使用量 > *pricingcalc:Pricing Calculator|月の費用 > ci-doc:見積もり|共有', ['無料で、AWS アカウントがなくても使える'], G + 'pricing-calculator/latest/userguide/what-is-pricing-calculator.html')
add('support', '技術的な質問と障害に、AWS の担当が答える', 'プランによって、返事の速さと、使える機能が変わります。', ['本番が止まったときに、すぐに相談する'], ['応答時間', 'テクニカルアカウントマネージャー（TAM）'], [('trustedadvisor', '自動のチェックは Trusted Advisor'), ('health', 'AWS 側の障害の情報は AWS Health')],
 'users:利用者|ケースを作成 > *support:AWS サポート|担当が回答', ['Basic：無料。Business Support+：本番の停止に 30 分未満で応答。Enterprise：15 分以内で、TAM が付く。Unified Operations：TAM と専門のエンジニアが付く', 'Developer・Business・Enterprise On-Ramp は、2027 年 1 月 1 日で終了'], G + 'awssupport/latest/user/aws-support-plans.html')
add('marketplace', 'ほかの会社のソフトウェアを探して、AWS の請求で買う', 'AMI・SaaS・コンテナ・機械学習のモデルなどを、購入してすぐに使えます。', ['セキュリティ製品を、AWS の請求にまとめる'], ['サードパーティのソフトウェア', 'AWS の請求に統合'], [('servicecatalog', '社内で承認した構成を配るのは Service Catalog')],
 'users:利用者|製品を選ぶ > *marketplace:AWS Marketplace|契約と請求 > ec2:Amazon EC2|AMI から起動', ['Private Marketplace で、社内で買える製品を制限できる'], G + 'marketplace/latest/buyerguide/what-is-marketplace.html')
add('costtags', 'リソースに付けたタグで、費用を部門や案件に分ける', 'タグを付けた後、請求のコンソールで有効にすると、Cost Explorer や CUR でタグごとに集計できます。', ['プロジェクトごとの費用を出す'], ['部門ごとの費用', 'タグの有効化'], [('orgs', 'タグの付け方をそろえるのは、Organizations のタグポリシー')],
 'ec2:リソース|Project=shop > *costtags:コスト配分タグ|有効にする > costexplorer:Cost Explorer|案件ごとに集計', ['有効にする前の費用には、さかのぼって付かない（申請でさかのぼれる期間もある）', 'AWS が自動で付けるタグ（createdBy）もある'], G + 'awsaccountbilling/latest/aboutv2/cost-alloc-tags.html')
add('billingconductor', '請求の見せ方を変えて、部門や顧客ごとの請求書を作る', '独自の料金や割引を決め、アカウントのグループごとに、別の請求の明細を作ります。', ['グループ会社に、独自の単価で請求する'], ['チャージバック', '独自の料金'], [('costtags', 'タグでの集計だけなら、コスト配分タグ')],
 'orgs:複数のアカウント|費用 > *billingconductor:Billing Conductor|独自の単価 > users:各部門|請求の明細', ['AWS への実際の支払いは変わらない'], G + 'billingconductor/latest/userguide/what-is-billingconductor.html')

add('workspaces', 'Windows・Linux のデスクトップを、クラウドで使う', '社員は、どの端末からでも自分のデスクトップに接続します。データは端末に残りません。', ['在宅の社員や、外部の人に PC を渡さずに働いてもらう'], ['仮想デスクトップ', 'DaaS'], [('cvpn', '自分の PC から社内につなぐだけなら Client VPN')],
 'users:社員の端末|接続 > *workspaces:Amazon WorkSpaces|デスクトップ > ds:Directory Service|認証', ['AlwaysOn（月額）と AutoStop（時間ごと）を選ぶ', 'アプリの画面だけを配るのは WorkSpaces Applications（旧 AppStream 2.0）'], G + 'workspaces/latest/adminguide/amazon-workspaces.html')
add('connect', '電話とチャットの、コンタクトセンターを作る', '問い合わせの流れ（フロー）を画面で作り、自動応答と担当者への転送を設定します。', ['短い期間でコールセンターを始める'], ['コンタクトセンター', '電話の自動応答'], [('lex', '会話の自動応答は、中で Lex を使う')],
 'users:お客さま|電話 > *connect:Amazon Connect|フロー > lex:Amazon Lex|自動で応答 + lambda:AWS Lambda|注文を調べる', ['通話の文字起こしと感情の分析は Contact Lens'], G + 'connect/latest/adminguide/what-is-amazon-connect.html')
add('iot', '機器をクラウドに安全につなぎ、データを集める', 'IoT Core が MQTT などで受け取り、ルールで S3・Lambda・Kinesis などに送ります。Greengrass は、機器の側で処理します。', ['工場のセンサーのデータを集める'], ['MQTT', 'デバイス', 'エッジで処理 → Greengrass'], [('kinesis', '機器の管理が不要な、大量のストリームは Kinesis')],
 'device:センサー|MQTT > *iot:AWS IoT Core|ルールで振り分け > kinesis:Kinesis・S3|保存と分析', ['機器の認証には、X.509 証明書を使う', 'デバイスシャドウで、機器がオフラインのときも状態を管理する'], G + 'iot/latest/developerguide/what-is-aws-iot.html')
add('awstransform', '古いシステムの移行と近代化を、AI エージェントが進める', 'メインフレーム、VMware、Windows（.NET・SQL Server）、独自のコードの、調査・計画・変換を助けます。', ['COBOL のアプリを Java に変える', 'VMware の環境を EC2 に移す'], ['メインフレームの近代化', 'VMware の移行', 'エージェントによる変換'], [('mgn', 'サーバーをそのまま複製して移すのは AWS Transform MGN'), ('dms', 'データベースの移行は DMS')],
 'onprem:社内のシステム|コードと構成 > *awstransform:AWS Transform|分析と変換 > ec2:AWS|新しい環境', ['計画と変換の結果は、人が確認して承認する'], G + 'transform/latest/userguide/what-is-service.html')
