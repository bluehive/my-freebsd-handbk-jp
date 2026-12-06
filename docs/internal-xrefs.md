---
type: work-record
title: 和訳済み章への相互参照の内部化
description: 英語公式 Handbook へのリンクのうち、本リポジトリに和訳がある章への108件を相対リンクへ置き換えた記録と検証方法。
resource: https://github.com/bluehive/my-freebsd-handbk-jp
tags: [handbook, cross-reference, links, ci]
---

# 和訳済み章への相互参照の内部化

## 対象と方針

- 対象: `handbook/ja/*.md` の本文（コードブロック外）にある `https://docs.freebsd.org/en/books/handbook/<slug>/[#anchor]` へのリンク。
- 本リポジトリに対応する和訳ファイルがある章は、相対リンク `<ファイル>.md#<anchor>` へ置き換えました。アンカーがない章単位のリンク、または章IDそのもの（例 `#security`）を指すリンクはファイルへのリンクにしました。
- 次は英語リンクのまま残しました。
  - 各ファイル冒頭の出典表記（`本ファイルは、[FreeBSD Handbook（英語）](...)`）と、章が自身の英語原文を指すリンク。
  - `D-pgpkeys.md` の鍵本体（翻訳対象外）への案内。
  - 和訳のない部分: `glossary`（`07-network.md`）、部の扉ページ `partiv`（`21-disks.md`）。

## 件数

| 区分 | 件数 |
|---|---:|
| 他章のアンカーへ置換 | 87 |
| 他章のファイルへ置換 | 20 |
| 同じ章内のアンカーへ置換（`16-jails.md`） | 1 |
| 出典表記のため維持 | 14 |
| 自章の英語原文・鍵本体の案内のため維持 | 13 |
| 和訳なしのため維持 | 2 |

置換は24ファイル・108件です。あわせて、相互参照の扱いを説明する訳注4か所（`00-preface.md`、`25-virtualization.md`、`34-firewalls.md`、`35-advanced-networking.md`）と、リンク文言・訳注2か所（`16-jails.md` の「英語 Handbook の Firewalls 章」、`33-network-servers.md` の DHCP 節の訳注）を現状に合わせて修正しました。

## 機械的な検証

`scripts/check_internal_links.py` を追加しました（`python3 scripts/check_internal_links.py` で実行）。GitHub Actions のワークフローは今回のPRには含めていません。

- `handbook/ja/*.md` の全相対リンクについて、リンク先ファイルの存在と、`#fragment` に対応する `<a id="..."></a>` の存在（コードブロック外）を確認します。
- 和訳がある章を英語公式 Handbook へリンクしている箇所（出典表記と自章の原文を除く）を失敗として検出します。

変更前の main では107件を検出し、変更後は0件です（相対リンク518件を確認）。既存の章別検査スクリプトもすべて成功しています。

## 限界

- リンク先の訳文が原文の参照先と同じ内容を指すかは、アンカーIDの一致で確認しています。リンク文言の自然さは通読していません。
- `docs/translation-*.md` の過去の作業記録にある「未翻訳のため英語版へリンク」という記述は、当時の記録として変更していません。
