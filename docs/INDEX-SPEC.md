# デッキの型と索引の形（全試験で共通）

2026-12-22 に決めた型です。アソシエイトまでの 76 本に当てはめ済みで、これから作るデッキ（プロフェッショナル・スペシャリティなど）も同じ型にします。

## 1. デッキの作り
- 1 デッキ＝試験ガイドの 1 タスク（大きいタスクは 2 本に分ける）。ファイルは `decks/<試験>/<試験>-<分野><枝番>.html`（例：`decks/dea/dea-4b.html`）。1 ファイルで開ける HTML。
- 並びは、扉 → 配点 → 全体のしくみ → 区切り → 完成図 → ケースの一覧 → この章のサービス → ケース（下の形 × 数） → 問題文のキーワード → まとめ図 → 振り返り → 対応表 → 出典 → 用語集。
- 1 ケースの並びは、比較（よくある間違い／正しい設計） → 図（構成と流れ） → 実物（コード・設定） → 表（決まり） → 確認問題 2 問。
- 物語・図・言葉の決まりは、これまでどおり `STANDARD.md`・`STORY-STANDARD.md`・`MECH-GUIDE.md`・`wording-rules.md`。
- 新しいデッキは、内容だけを書いた Python から `tools/make/deckmaker.py` で組み立てる（書き方：`tools/make/README.md`、見本：`tools/make/dea_4b.py`）。

## 2. 索引が読む目印（どのデッキにも必ず付ける）
| 目印 | どこに | 例 |
|---|---|---|
| `data-case` | ケースの全スライド（確認問題も） | `4.2 ケース3` |
| `data-section` | 表紙以外の全スライド | `ケース3 の続き ・ AWS KMS ・ キーポリシー` |
| `data-part` | 表紙以外の全スライド | `概要`／`4.2 認可のしくみ`／`まとめ` |
| `table.caselist` | ケースの一覧 | ケース番号・よくある間違い・正しい設計 |
| 「見分け方（問題文のキーワード）」 | 比較のスライド | 「S3 のデータに SQL」→ Athena |
| `table.covitem` | 対応表 | 項目の番号・原文と日本語・スライド番号・確認問題の番号 |

## 3. ページへのリンク
| 書き方 | 行き先 |
|---|---|
| `#c4-2-3` | タスク 4.2 のケース 3 の先頭 |
| `#q12` | 確認問題 12 |
| `#t4-2` | タスク 4.2 の区切り |
| `#57` | 57 枚目（枚数が変わるとずれるので、文書に残すリンクには使わない） |

目印は `tools/index/patch_nav.py` が `data-anchor` として入れる。公開ページでも `https://claude.ai/artifact/…#c4-2-3` の形で同じように使える。

## 4. 索引のデータ（`index/<試験>.json`）
```
{ id, code, name, level, guide,
  decks: [ { id, file, title, parts, slides, quizzes,
    cases: [ { id:"4.2-3", anchor:"c4-2-3", slide, task, n, title, wrong, right, need, key,
               services:[主役のサービスの id], also:[図や説明に出るサービスの id], topics:[やりたいことの id],
               pages:[[枚, 種類, 見出し]], quiz:[[問の番号, 枚]] } ],
    items: [ { id:"4.2-S1", en, ja, slides:[[始め, 終わり]], quiz } ] } ] }
```
- サービスの id・表示名・分類・本文での言い方は `tools/index/services.py` の `S`、やりたいこと（場面）は同じファイルの `TOPICS`。新しいサービスは 1 行足す。
- 試験は `tools/index/exams.py` に 1 行足す。

## 5. 作り直す手順
```
python3 tools/index/build_index.py        # デッキ → index/*.json
python3 tools/index/patch_nav.py          # デッキに目印・目次と検索を入れる
python3 tools/index/build_portal.py       # 索引のページ index.html と index/data.js
node tools/check/check_deck.js decks/dea/dea-4b.html   # 表示・リンク・対応表の検査
```
公開ページに出すときは `tools/index/make_publish.py`。公開ページの URL は作者だけのものなので、公開リポジトリには入れない。
