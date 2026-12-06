---
type: work-record
title: 公式Chapter 17 Jails and Containers（既存TOC ID 16）の再ピン
description: 第16章 Jails の原文を他章と同じ上流固定コミットへ再ピンし、旧スナップショットとの関係と照合結果を記録する。
resource: https://github.com/freebsd/freebsd-doc/blob/a39743a3b0535f4498735119317889ea2bdfeb28/documentation/content/en/books/handbook/jails/_index.adoc
tags: [handbook, jails, source-pin, provenance]
---

# 公式Chapter 17 Jails and Containers（既存TOC ID 16）の再ピン

対象は FreeBSD Handbook の公式 Chapter 17「Jails and Containers」（既存 TOC ID 16、slug `jails`）です。訳文 `handbook/ja/16-jails.md` のパスは変えていません。

## 出典

- 上流：`freebsd/freebsd-doc`
- 固定コミット：`a39743a3b0535f4498735119317889ea2bdfeb28`（他章と同じ）
- 取得日：2026-12-07（日本時間）
- 原文：`documentation/content/en/books/handbook/jails/_index.adoc`（blob `2d805fdaa2b387a0892d974a2a200f9e7607a3c5`、106666バイト）
- 保存先：`handbook/en/ch17/17-jails.adoc.txt`（SHA-256: `624e9aba02bce802756873510dabb503b081017eabcec74c346060d123a70688`、上流とバイト単位で同一）
- 旧スナップショット：`handbook/en/16-jails.adoc.txt`（SHA-256: `92a503c41b482492207461cc610fdb0b575b6d384bcaab4ad2b8ea15c1309600`、履歴として未変更）
- 訳文：`handbook/ja/16-jails.md`
- マニフェスト：`docs/translation-ch17.json`（旧マニフェスト `docs/jails-source.json` には `superseded_by` と照合結果を追記）

## 旧スナップショットとの関係

上流の Jails 章の履歴（`git log -- documentation/content/en/books/handbook/jails/_index.adoc`）の各版と旧スナップショットを比較しました。

| 比較対象 | 結果 |
|---|---|
| blob の完全一致 | なし |
| 固定コミット（= 2026-12-07 時点の main と同じ blob） | 差分は3か所。冒頭のフロントマター（12行）と AsciiDoc 属性・`include::` ヘッダ（34行）が旧スナップショットでは空行になっていること、および末尾改行の有無。**本文は全行一致** |
| 同じ本文を持つ最初の上流コミット | `56ba04a704e911e7f8f87be271f31f1dedc8f793`（2026-07-12、"Handbook - Jails: Upgrade chapter"） |
| それより前の版 | 差分1349行以上（別内容） |

このため、旧スナップショットは上流コミット `56ba04a7` 〜 `a39743a3` のいずれかの時点の本文から、ヘッダだけを除いて作られたと判断しました。取得した正確な日時は記録がなく、引き続き不明です。

## 訳文の差分追従

本文が同一なので、訳文の変更は不要でした（変更なし）。

## 照合結果

- `scripts/check_ch17_translation.py --require-complete`（他章と同じ共通検査器 `check_handbook_translations.verify` を使用）：見出し66・アンカー66・コード例139、エラー0。
- `scripts/check_jails_translation.py`（旧スナップショットに対する従来の検査）：引き続き PASS。

## 限界

- GitHub Actions のワークフロー（`ch17-translation.yml`）は今回のPRに含めていません。push に使った認証に `workflow` 権限がないためです。
- 実機検証と第三者による専門校閲は未実施です。
