---
type: work-record
title: 公式 FreeBSD Glossary（既存TOC ID G）の意訳
description: Handbook の公式英語用語集を固定コミットから意訳し、作業用の訳語表と統合した記録。照合範囲と限界を含む。
resource: https://github.com/freebsd/freebsd-doc/blob/a39743a3b0535f4498735119317889ea2bdfeb28/documentation/content/en/books/handbook/glossary.adoc
tags: [handbook, glossary, translation, terminology]
---

# 公式 FreeBSD Glossary（既存TOC ID G）の意訳

## 出典

- 上流：`freebsd/freebsd-doc`
- 固定コミット：`a39743a3b0535f4498735119317889ea2bdfeb28`（他章と同じ）
- 取得日：2026-12-07（日本時間）
- 原文：`documentation/content/en/books/handbook/glossary.adoc`（1097行、30125バイト）
- 保存先：`handbook/en/glossary/glossary.adoc.txt`（SHA-256: `9c2cea13066816a5923c7987f975cad9bcf5c5fc2198e6a8bfb91ab06c97c94d`、上流とバイト単位で同一）
- 訳文：`handbook/ja/glossary.md`
- マニフェスト：`docs/translation-glossary.json`

## 構成と方針

- 原文の構成（A〜V の20文字節、各節冒頭の略語、正式名称の項目）と項目順を保ちました。原文アンカー134個（`freebsd-glossary` と各項目の `*-glossary` / `pointyhat`）は、すべて `<a id>` として同じ順で置いています。文字節の見出しには、原文にIDがないため `glossary-letter-<文字>` を付けました。
- 見出し語は原文の英語を太字で残し、日本語名を括弧で併記しました。略語127件は、正式名称の項目へのリンク一覧にしています。
- 原文で説明が空欄（`{empty}`）の53項目は、日本語名と「原文では説明が空欄です」だけを示し、独自の説明は補っていません。
- `kms-glossary` は、上流の原文に見出し語の行がなく説明文だけがあります。略語 KMS の参照先名（Kernel Mode Setting）を見出し語として補い、訳注で区別しました。
- `crossref:`／`extref:`／`man:` は、Markdown のリンク、公式英語ドキュメント（FAQ、Problem Reports 記事）へのリンク、`name(N)` 表記へ置き換えました。
- 既存の作業用訳語表は、公式用語集の後ろに「訳語表（本リポジトリの作業用）」として残しました。空行で分かれ、表として表示されていなかった行は1つの表にまとめています。
- `07-network.md` の SLAAC への参照を、英語版から `glossary.md#slaac-glossary` へ切り替えました。

## 照合

`scripts/check_glossary_translation.py --require-complete` を追加しました。確認する項目は次のとおりです。

- 原文ハッシュ
- 原文の全アンカーが1回ずつ、原文順で存在すること
- 20文字節の順序
- 略語127件の参照先
- 説明が空欄の項目を含む各項目の日本語
- 章内リンク
- AsciiDoc 記法の残存、末尾空白・改行

## 限界

- 原文の一部は古い記述（例: Subversion を「現在使用している」、KSE、Giant）を含みますが、原文の時点の記述として意訳し、最新化していません。
- GitHub Actions のワークフローは今回のPRに含めていません。push に使った認証に `workflow` 権限がないためです。
- 第三者による専門校閲は未実施です。
