#!/bin/sh
# すべてのデッキと一覧ページを dist/cert-study-decks-ja.zip にまとめる。リポジトリの一番上で実行する。
set -e
mkdir -p dist
rm -f dist/cert-study-decks-ja.zip
# 中の index.html の zip へのリンクは、展開した先では不要なので外した版を入れる
tmp=$(mktemp -d)
mkdir -p "$tmp/cert-study-decks-ja"
mkdir -p "$tmp/cert-study-decks-ja/index"
cp index/data.js "$tmp/cert-study-decks-ja/index/"   # 索引と、デッキの目次・検索が読む
cp -r decks README.md LICENSE LICENSE-CONTENT "$tmp/cert-study-decks-ja/"
sed 's#<p><a href="dist/cert-study-decks-ja.zip">[^<]*</a></p>##' index.html > "$tmp/cert-study-decks-ja/index.html"
(cd "$tmp" && TZ=UTC zip -qrX -9 cert-study-decks-ja.zip cert-study-decks-ja)
mv "$tmp/cert-study-decks-ja.zip" dist/
rm -rf "$tmp"
ls -l dist/cert-study-decks-ja.zip
