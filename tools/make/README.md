# 新しいデッキの作り方

内容だけを書いた Python（1 デッキ＝1 ファイル）から、型（`docs/INDEX-SPEC.md`）どおりの HTML を組み立てます。見本は `dea_4b.py`、試験ごとの共通の値は `dea_common.py` です。

```
python3 tools/make/dea_4b.py            # デッキを作る（直す所があれば止まって、場所と理由を出す）
python3 tools/make/dea_4b.py --force    # 直す所が残ったままでも、形を見るために作る
python3 tools/make/dea_4b.py --terms    # 自動で説明が付いた用語を並べる（ここに合わない説明は terms() で上書きか no= で外す）
python3 tools/index/build_index.py dea && python3 tools/index/patch_nav.py decks/dea/dea-4b.html && python3 tools/index/build_portal.py
node tools/check/check_deck.js decks/dea/dea-4b.html
```

## 書く順
`Deck(…)` → `terms({語: 説明}, no=(外す語,))` → `front(…)` → `task(番号, 名前, 副題, 解説)` → `items([(番号, 原文, 日本語)])` → `goal(…)` → `services([(アイコン, 名前, 説明)])` → `case(…)` を並べる → `end()` → `build(…)`。
章（タスク）が 2 つあるデッキは、`task` から `end` までを 2 回書きます。引数の意味は `deckmaker.py` の説明にあります。

## 図の書き方（figs.py）
- 流れ：`"users:担当者|補足 -> *iam:①ポリシー|補足 -x[拒否]-> !s3:バケット|補足"`。部品は `印 番号 アイコン:名前|補足`、印は `!` が赤、`*` がアクセント色。線は `->`、文つき `-[文]->`、番号つき `-[①]->`、止められる線 `-x->`、両向き `<->`、線なし `--`。`;;` で段を分ける。
- アイコンの名前は `parts/icons.json` の `aws-` を除いた部分（`ci-` の線画は `ci-doc` のように書く）。
- 比較の図：`bad=dict(spec=…, chip_items=[…], zones=[(題, 部品の数, 色)], frame='東京リージョン')`。別のアカウントやリージョンは `zones` で分ける。
- 構成と流れの図：`mech=dict(title, rows=[枠 か [枠, 枠]], steps=[文…])`。枠は `F(題, 中身…, color=, w=, ic=)`、中身は `Flow`・`Cards`・`Tbl`・`Code`・`Chips`・`Say`。①… は右の「図の流れ」の番号と合わせる。
- 完成図：`goal(題, [(枠の題, 色, 幅, [部品…])], ['a>b', …], 解説)`。部品は出た順に a, b, c… と呼び、線は隣の枠へだけ引く。
- **自分で描いた SVG** は、そのまま渡せます：`mech=dict(title, svg='<svg …>', steps=[解説の文…])`、`case(…, cmp_svg='<svg …>')`、`goal(題, '<svg …>', [], 解説)`、`front(…, how_cols='<svg …>')`。文字列か、文字列を返す関数。`aria-label` を付け、アイコンは `<use href="#aws-s3">` と書くと自動で入ります。矢印の先は `marker-end="url(#dmA)"`（アクセント色）・`dmN`（灰）・`dmB`（赤）。`figs.svg(幅, 高さ, 中身, 説明, 'mech')` で包むと、この 4 つが使えます。

## 決まり
- 事実は公式ドキュメントで確かめ、`src=[(題, URL)]` に書く。
- 前のケースの正しい設計が、次のケースの出発点になるように、`story` をつなぐ。
- 確認問題は、間違いの選択肢に理由を付ける。1 デッキに、症状から原因を当てる問題と、コードや設定を読む問題を、1 問以上入れる。
- `parts/` は既存のデッキから取り出した部品です。既存のデッキの見た目を直したときだけ `parts.py` を動かします。
