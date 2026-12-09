# 目次と翻訳ステータス

原文構成は [FreeBSD Handbook (en)](https://docs.freebsd.org/en/books/handbook/) および `freebsd/freebsd-doc` に準拠。

凡例: `未着手` / `ドラフト` / `自己校正済` / `完了`

段階の意味（2026-12-09 追記）:

- `未着手`: 翻訳にまだ手を付けていない。
- `ドラフト`: 初訳または整理の段階で、固定原文との照合・自己校正が済んでいない（おまけ X1・X2 が該当）。
- `自己校正済`: 固定原文との照合と自己校正を終えた。`自己校正済（意訳）` は、これを意訳として行ったもの。どちらも実機検証・第三者専門校閲は含まない。
- `完了`: このリポジトリでは定義を決めていない。現在、完了としている章はない。

| ID | 章 | 日本語 MD | 状態 | 備考 |
|----|-----|-----------|------|------|
| 00 | Preface | [00-preface.md](ja/00-preface.md) | **自己校正済（意訳）** | 2026-11-19 原文12見出し・12アンカー・3コード例を照合。実機検証は未実施 |
| 01 | Introduction | [01-introduction.md](ja/01-introduction.md) | **自己校正済（意訳）** | 2026-11-04 固定原文11見出し・1コード例へ再照合 |
| 02 | Installing FreeBSD (bsdinstall) | [02-bsdinstall.md](ja/02-bsdinstall.md) | **自己校正済（意訳）** | 2026-11-04 原文31見出し・5コード例を照合。実機検証は未実施 |
| 03 | FreeBSD Basics | [03-basics.md](ja/03-basics.md) | **自己校正済（意訳）** | 2026-11-04 固定原文40見出し・69コード例を再照合。実機検証は未実施 |
| 04 | Packages and Ports | [04-ports.md](ja/04-ports.md) | **自己校正済（意訳）** | 2026-11-04 原文34見出し・73コード例を照合。実機検証は未実施 |
| 05 | X Window System | [05-x11.md](ja/05-x11.md) | **自己校正済（意訳）** | 2026-11-04 原文21見出し・47コード例を照合。実機検証は未実施 |
| 06 | Wayland | [06-wayland.md](ja/06-wayland.md) | **自己校正済（意訳）** | 2026-11-04 原文10見出し・47コード例を照合。実機検証は未実施 |
| — | Network（公式Chapter 7） | [07-network.md](ja/07-network.md) | **自己校正済（意訳）** | 2026-11-20 既存TOCに行がなかったため追加。既存の 07-desktop.md 等は旧TOC番号（公式Chapter 8 以降）。原文29見出し・30アンカー・57コード例・2表を照合。実機検証・第三者専門校閲は未実施 |
| 07 | Desktop Applications | [07-desktop.md](ja/07-desktop.md) | **自己校正済（意訳）** | 2026-11-04 原文62見出し・70コード例を照合。実機検証は未実施 |
| 08 | Multimedia | [08-multimedia.md](ja/08-multimedia.md) | **自己校正済（意訳）** | 2026-11-04 原文25見出し・49コード例を照合。実機検証は未実施 |
| 09 | Kernel Configuration | [09-kernelconfig.md](ja/09-kernelconfig.md) | **自己校正済（意訳）** | 2026-11-04 原文7見出し・17コード例を照合。実機検証は未実施 |
| 10 | Printing | [10-printing.md](ja/10-printing.md) | **自己校正済（意訳）** | 2026-11-04 原文29見出し・47コード例を照合。実機検証は未実施 |
| 11 | Linux Binary Compatibility | [11-linuxemu.md](ja/11-linuxemu.md) | **自己校正済（意訳）** | 2026-11-04 原文13見出し・35コード例を照合。実機検証は未実施 |
| 12 | WINE | [12-wine.md](ja/12-wine.md) | **自己校正済（意訳）** | 2026-11-04 原文54見出し・23コード例を照合。実機検証は未実施 |
| 13 | Configuration and Tuning | [13-config.md](ja/13-config.md) | **自己校正済（意訳）** | 2026-11-04 原文42見出し・79コード例を照合。実機検証は未実施 |
| 14 | Booting Process | [14-boot.md](ja/14-boot.md) | **自己校正済（意訳）** | 2026-11-04 原文11見出し・12コード例を照合。実機検証は未実施 |
| 15 | Security（公式Chapter 16） | [15-security.md](ja/15-security.md) | **自己校正済（意訳）** | 2026-11-20 原文53見出し・53アンカー・119コード例・1表を照合。実機検証は未実施 |
| 16 | Jails（公式Chapter 17） | [16-jails.md](ja/16-jails.md) | **自己校正済** | 2026-11-04 保存済み原文の全66見出し・139コード例を照合。[検証記録](../docs/jails-proofreading.md)。2026-12-07 上流 `a39743a` へ再ピン（本文同一、[記録](../docs/translation-ch17.md)）。実機検証は未実施 |
| 17 | OCI Containers（公式Chapter 18） | [17-containers.md](ja/17-containers.md) | **自己校正済（意訳）** | 2026-11-20 原文50見出し・50アンカー・60コード例を照合。実機検証は未実施 |
| 18 | MAC（公式Chapter 19） | [19-mac.md](ja/19-mac.md) | **自己校正済（意訳）** | 2026-11-04 原文27見出し・35コード例を照合。実機検証は未実施 |
| 19 | Security Event Auditing（公式Chapter 20） | [20-audit.md](ja/20-audit.md) | **自己校正済（意訳）** | 2026-11-04 原文11見出し・14コード例・2表を照合。実機検証は未実施 |
| 20 | Storage（公式Chapter 21） | [21-disks.md](ja/21-disks.md) | **自己校正済（意訳）** | 2026-11-19 原文50見出し・51アンカー・153コード例を照合。実機検証は未実施 |
| 21 | GEOM（公式Chapter 22） | [22-geom.md](ja/22-geom.md) | **自己校正済（意訳）** | 2026-11-20 原文25見出し・25アンカー・85コード例・1画像を照合。実機検証は未実施 |
| 22 | OpenZFS（公式Chapter 23） | [23-zfs.md](ja/23-zfs.md) | **自己校正済（意訳）** | 2026-11-04 原文81見出し・192コード例を照合。実機検証は未実施 |
| 23 | Other File Systems（公式Chapter 24） | [24-filesystems.md](ja/24-filesystems.md) | **自己校正済（意訳）** | 2026-11-04 原文10見出し・14コード例を照合。実機検証は未実施 |
| 24 | Virtualization（公式Chapter 25） | [25-virtualization.md](ja/25-virtualization.md) | **自己校正済（意訳）** | 2026-11-19 原文58見出し・76アンカー・126コード例・38画像・1表を照合。実機検証は未実施 |
| 25 | Localization（公式Chapter 26） | [26-l10n.md](ja/26-l10n.md) | **自己校正済（意訳）** | 2026-11-04 原文13見出し・27コード例を照合。実機検証は未実施 |
| 26 | Updating and Upgrading（公式Chapter 27） | [27-cutting-edge.md](ja/27-cutting-edge.md) | **自己校正済（意訳）** | 2026-11-04 原文45見出し・78コード例を照合。実機検証は未実施 |
| 27 | DTrace（公式Chapter 28） | [28-dtrace.md](ja/28-dtrace.md) | **自己校正済（意訳）** | 2026-11-20 原文6見出し・6アンカー・9コード例を照合。実機検証・第三者専門校閲は未実施 |
| 28 | USB Device Mode（公式Chapter 29） | [29-usb-device-mode.md](ja/29-usb-device-mode.md) | **自己校正済（意訳）** | 2026-11-20 原文12見出し・12アンカー・19コード例を照合。実機検証・第三者専門校閲は未実施 |
| 29 | Serial Communications（公式Chapter 30） | [30-serialcomms.md](ja/30-serialcomms.md) | **自己校正済（意訳）** | 2026-11-20 原文28見出し・33アンカー・37コード例・5表を照合。実機検証・第三者専門校閲は未実施 |
| 30 | PPP（公式Chapter 31） | [31-ppp-and-slip.md](ja/31-ppp-and-slip.md) | **自己校正済（意訳）** | 2026-11-20 原文20見出し・20アンカー・61コード例を照合。実機検証・第三者専門校閲は未実施 |
| 31 | Electronic Mail（公式Chapter 32） | [32-mail.md](ja/32-mail.md) | **自己校正済（意訳）** | 2026-11-20 原文22見出し・22アンカー・49コード例・8画像を照合。実機検証は未実施 |
| 32 | Network Servers（公式Chapter 33） | [33-network-servers.md](ja/33-network-servers.md) | **自己校正済（意訳）** | 2026-11-19 原文69見出し・70アンカー・143コード例・7表を照合。実機検証は未実施 |
| 33 | Firewalls（公式Chapter 34） | [34-firewalls.md](ja/34-firewalls.md) | **自己校正済（意訳）** | 2026-11-19 原文43見出し・43アンカー・152コード例・1表を照合。実機検証は未実施 |
| 34 | Advanced Networking（公式Chapter 35） | [35-advanced-networking.md](ja/35-advanced-networking.md) | **自己校正済（意訳）** | 2026-11-19 原文45見出し・49アンカー・130コード例・2画像・1表を照合。実機検証は未実施 |
| A | Obtaining FreeBSD（公式Appendix A） | [A-mirrors.md](ja/A-mirrors.md) | **自己校正済（意訳）** | 2026-11-20 原文11見出し・12アンカー・4コード例・3表を照合。実機検証・第三者専門校閲は未実施 |
| B | Bibliography（公式Appendix B） | [B-bibliography.md](ja/B-bibliography.md) | **自己校正済（意訳）** | 2026-11-20 原文5見出し・5アンカー・全25文献を照合。実機検証・第三者専門校閲は未実施 |
| C | Resources on the Internet（公式Appendix C） | [C-eresources.md](ja/C-eresources.md) | **自己校正済（意訳）** | 2026-11-20 原文10見出し・11アンカーを照合。実機検証・第三者専門校閲は未実施 |
| D | OpenPGP Keys（公式Appendix D） | [D-pgpkeys.md](ja/D-pgpkeys.md) | **自己校正済（意訳）** | 2026-11-20 原文6見出し・6アンカーを照合（共有includeの鍵本体は翻訳対象外）。実機検証・第三者専門校閲は未実施 |
| G | Glossary（公式 FreeBSD Glossary） | [glossary.md](ja/glossary.md) | **自己校正済（意訳）** | 2026-12-07 原文134アンカー・20文字節・133項目・127略語を照合（原文で説明が空欄の53項目は日本語名のみ）。後半に作業用の訳語表。第三者専門校閲は未実施 |

### おまけ（Handbook 本編外）

| ID | 文書 | 日本語 MD | 状態 | 備考 |
|----|------|-----------|------|------|
| X1 | appjail-ephemeral(7) | [extra-appjail-ephemeral.md](ja/extra-appjail-ephemeral.md) | **ドラフト** | 2026-08-21 / cattle·pets·短命 jail。Issue #1 関連 |
| X2 | Service Jails + rc / sysrc | [extra-service-jails-rc.md](ja/extra-service-jails-rc.md) | **ドラフト** | 2026-08-22 / ユーザーまとめ整理 |

英語スナップショット: `en/`（翻訳者向け原文テキスト）。
