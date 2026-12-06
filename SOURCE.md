# 原文・出典

## 上流

- プロジェクト: [FreeBSD Documentation Project](https://www.freebsd.org/docproj/)
- 英語 Handbook: https://docs.freebsd.org/en/books/handbook/
- ソースリポジトリ: https://github.com/freebsd/freebsd-doc  
  パス例: `documentation/content/en/books/handbook/`
- 著作権表示（原文）: Copyright © 1995–2026 The FreeBSD Documentation Project

## 本リポジトリの扱い

- 日本語訳および独自の見積・用語メモは **BSD-2-Clause**（ルート `LICENSE`）。
- 原文からの翻訳である旨を各 MD 先頭に記載する。
- 公式の最新内容は常に docs.freebsd.org を正とする。本訳は学習・参照用の進行中スナップショット。

## 取得日メモ

| 日付 | 内容 |
|------|------|
| 2026-08-17 | freebsd-doc から introduction 章を抽出し `handbook/en/01-introduction.adoc.txt` を作成 |

## 第16章の校正に用いた原文

- 原文: `handbook/en/16-jails.adoc.txt`。
- 本リポジトリでの原文追加コミット: `6eceb3782150540e668175efae8ca2ae250df1bb`。
- 2026-11-04の照合基点: `d6ce50909e0cfe63851b0d652960da72c34e750a`（PR #3マージ後）。これは上流コミットではありません。
- 原文ファイルのSHA-256: `92a503c41b482492207461cc610fdb0b575b6d384bcaab4ad2b8ea15c1309600`。
- 想定される上流パス: `freebsd/freebsd-doc` の `documentation/content/en/books/handbook/jails/_index.adoc`。
- **元の取得時の上流コミットと取得日時は記録がなく不明です。** ローカル追加コミットの日付を上流の取得日時として扱いません。最新の上流と完全一致することは未確認です。
- 機械可読の照合情報: [docs/jails-source.json](docs/jails-source.json)。原文を更新する際は先に差分を確認し、翻訳を照合してからハッシュを更新します。

### 2026-12-07 の再ピン（公式Chapter 17）

- 他章と同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` の `documentation/content/en/books/handbook/jails/_index.adoc`（blob `2d805fdaa2b387a0892d974a2a200f9e7607a3c5`、106666バイト）を、改変せず `handbook/en/ch17/17-jails.adoc.txt` に保存しました（SHA-256: `624e9aba02bce802756873510dabb503b081017eabcec74c346060d123a70688`）。固定上流ではJailsは公式Chapter 17（既存TOC ID 16）です。
- 旧スナップショット `handbook/en/16-jails.adoc.txt` は、この上流ファイルのフロントマターと文書属性ヘッダを空行にし、末尾改行を除いたものと一致します。本文は1行も違いません。同じ本文は上流コミット `56ba04a704e911e7f8f87be271f31f1dedc8f793`（2026-07-12 "Handbook - Jails: Upgrade chapter"）で入り、固定コミットまで変わっていません。上流の内容照合による来歴で、ローカルコミットの日付から推定したものではありません。旧スナップショットを実際に取得した日時は引き続き不明です。
- 本文が同一のため、訳文 `handbook/ja/16-jails.md` は変更していません。マニフェストは [docs/translation-ch17.json](docs/translation-ch17.json)、作業記録は [docs/translation-ch17.md](docs/translation-ch17.md) です。旧スナップショットと `docs/jails-source.json` は履歴として残しています。

原文の説明に食い違いがある箇所は本文の訳注として区別しています。追加で参照した一次資料は [FreeBSD 15.0 jail(8)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/usr.sbin/jail/jail.8)、[rctl(8)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/usr.bin/rctl/rctl.8)、[OpenZFS zfs-promote(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zfs-promote.8.html) です。全章を最新上流へ同期した記録ではありません。

## 第1〜14章の意訳用スナップショット

- 取得日: 2026-11-04（日本時間）。
- 上流: [freebsd/freebsd-doc](https://github.com/freebsd/freebsd-doc)。
- 固定コミット: `a39743a3b0535f4498735119317889ea2bdfeb28`。
- 章のパス: `documentation/content/en/books/handbook/<章名>/_index.adoc`。
- 原文保存先: `handbook/en/through-ch14/`。各章のSHA-256と訳文の照合状態は [マニフェスト](docs/translation-through-ch14.json)に記録。
- リリース属性は同じコミットの `shared/releases.adoc` を `releases.adoc.txt` として保存。コード内の属性は原文どおり残し、章頭で置換方法を説明する。
- 画像は同じ上流コミットの `documentation/static/images/books/handbook/<章名>/` を参照し、原文と画面の版を揃える。

このスナップショットの保存だけでは各章の翻訳完了を意味しません。マニフェストの `translated` は原文全節との意訳照合を終えた章、`pending` は未照合です。以前からある `handbook/en/01-introduction.adoc.txt` 等は過去の原文であり、この作業の固定版と混同しません。

第5章の追加訳注は、[X.orgのフォント文書](https://xorg.freedesktop.org/releases/current/doc/xorg-docs/fonts/fonts.html)のcore fontとXftの区別・索引作成・組み込みフォント機能、および[X.orgのxorg.confマニュアル](https://www.x.org/archive/X11R7.0/doc/html/xorg.conf.5.html)のBusID書式も参照しています。これらは原文の旧来手順を説明するための一次資料で、現在の各FreeBSDパッケージを実機で検証したという意味ではありません。

第6章のXDG関連の訳注は、[XDG Base Directory Specification](https://specifications.freedesktop.org/basedir/latest/)の設定用ディレクトリと実行時ディレクトリの区別、および実行時ディレクトリの所有者・権限・寿命を参照しています。

第1〜14章の番号は本リポジトリの既存TOCに準拠します。固定上流ではネットワーク章が新設され、デスクトップ以降は番号が1つ後ろへずれています。各章の内容対応と上流番号はマニフェストの `id`・`slug`・`upstream_chapter_number` で区別します。

第10章のlpqの訳注は、[FreeBSD 15.0 lpq(1)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/usr.sbin/lpr/lpq/lpq.1)の、引数がない場合はキュー内の全ジョブを報告する説明を参照しています。

第12章では、[xrdp公式サイト](https://www.xrdp.org/)でRDPサーバであることを確認し、[X.Org xhost(1)](https://xorg.freedesktop.org/archive/X11R7.5/doc/man/man1/xhost.1.html)のlocalファミリの定義を参照して、原文のクライアントの例とユーザー限定の説明を補足しています。

第14章のUEFIの訳注は、[FreeBSD 12.4 loader.efi(8)](https://man.freebsd.org/cgi/man.cgi?manpath=FreeBSD+12.4-RELEASE&query=loader.efi&sektion=8)を参照しています。固定原文に残る「UEFI起動を開発中」という古い説明と、実装済みのUEFI起動を区別するための参照です。

第3章の訳注は、FreeBSD 15.0の [chflags(1)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/bin/chflags/chflags.1)、[execve(2)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/lib/libsys/execve.2)、[sticky(7)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/share/man/man7/sticky.7)を参照し、ディレクトリのフラグ、スクリプトとnosuidでのset-IDの扱い、stickyディレクトリで削除・改名できる条件を補足しています。

## 公式Chapter 23・24の意訳用スナップショット

2026-11-04に、公式Chapter 23 ZFSとChapter 24 Other File Systemsを、`freebsd/freebsd-doc` のコミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch23-ch24/`、出典・SHA-256・進捗は [マニフェスト](docs/translation-ch23-ch24.json)と[作業記録](docs/translation-ch23-ch24.md)に保存します。公式章番号と既存TOCのIDには1の差があります。今回の対象にVirtualizationは含みません。

## 公式Chapter 26・27の意訳用スナップショット

- 取得日：2026-11-04（日本時間）。
- 上流：`freebsd/freebsd-doc`、固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28`。
- 公式Chapter 26：`documentation/content/en/books/handbook/l10n/_index.adoc`。
- 公式Chapter 27：`documentation/content/en/books/handbook/cutting-edge/_index.adoc`。
- 原文保存先：`handbook/en/ch26-ch27/`。SHA-256、章別の状態・構造数は [マニフェスト](docs/translation-ch26-ch27.json)に保存。
- 既存TOCのID 25・26に対応します。新しいファイル名は公式章番号の26・27を使用し、他の章は一括改番していません。

第26章のLC_ALLの優先順位の訳注は、[FreeBSD 15.0 environ(7)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/share/man/man7/environ.7)も参照しています。原文にはsysconsや古い文字コード・Portsの例が残り、第27章には過去のリリース番号・開発中のpkgbaseの説明が含まれます。原文の時点と実機の現在の対応状況を混同しないよう、訳注で区別しています。

## 公式Chapter 19・20の意訳用スナップショット

2026-11-04に、公式Chapter 19 Mandatory Access ControlとChapter 20 Security Event Auditingを、`freebsd/freebsd-doc` のコミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch19-ch20/`、出典・SHA-256・進捗は [マニフェスト](docs/translation-ch19-ch20.json)と[作業記録](docs/translation-ch19-ch20.md)に保存します。公式章番号と既存TOCのIDには1の差があります。今回の対象にChapter 21以降は含みません。

## Preface（序文）の意訳用スナップショット

2026-11-19に、公式Handbookの Preface（`documentation/content/en/books/handbook/preface/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/preface/00-preface.adoc.txt`、出典・SHA-256・進捗は [マニフェスト](docs/translation-preface.json)と[作業記録](docs/translation-preface.md)に保存しています。同じ固定コミットの `book.adoc` には `network`・`containers`・`serialcomms` が含まれますが、原文の「Organization of This Book」からは欠落しているため、補完せず訳注で区別しています。

## 公式Chapter 33 Network Serversの意訳用スナップショット

- 取得日：2026-11-19（日本時間）。
- 上流：`freebsd/freebsd-doc`、固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28`。
- 公式Chapter 33：`documentation/content/en/books/handbook/network-servers/_index.adoc`（124644バイト）。
- 原文保存先：`handbook/en/ch33/33-network-servers.adoc.txt`（SHA-256: `bd0c56b2ef912bf049cceb1d7ed1718047e195677591e92573e7c9cdade5621a`）。
- 出典・進捗は [マニフェスト](docs/translation-ch33.json)と[作業記録](docs/translation-ch33.md)に保存しています。既存TOCのID 32に対応し、新しいファイル名は公式章番号の33を使用しています。

## 公式Chapter 34 Firewalls の意訳用スナップショット

2026-11-19に、公式Chapter 34 Firewalls（`documentation/content/en/books/handbook/firewalls/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch34/34-firewalls.adoc.txt`（123801バイト、SHA-256: `59d166966e604c5564548036577be575aa27922f9a8a516761e16aa83cd5229a`）、出典・進捗は [マニフェスト](docs/translation-ch34.json) と [作業記録](docs/translation-ch34.md) に保存しています。既存TOCのID 33に対応します。

## 公式Chapter 35 Advanced Networking の意訳用スナップショット

2026-11-19に、公式Chapter 35 Advanced Networking（`documentation/content/en/books/handbook/advanced-networking/_index.adoc`、既存TOC ID 34）を、`freebsd/freebsd-doc` の固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch35/35-advanced-networking.adoc.txt`（103789バイト、SHA-256: `609f4547d7051f01f6681be04505d75b7b7f1c663fa07de1dd4457fd4bea1125`）、出典・SHA-256・進捗は [マニフェスト](docs/translation-ch35.json)と[作業記録](docs/translation-ch35.md)に保存しています。画像は同じ上流コミットの `documentation/static/images/books/handbook/advanced-networking/` を参照します。

## 公式Chapter 25（Virtualization）の意訳用スナップショット

2026-11-19に、公式Chapter 25 Virtualization（`documentation/content/en/books/handbook/virtualization/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch25/25-virtualization.adoc.txt`（100586バイト、SHA-256: `b22724e7efe5f3c3c8d48edc51dc551e1e5f0207048c454b362dff956e600979`）、出典・進捗は [マニフェスト](docs/translation-ch25.json)と[作業記録](docs/translation-ch25.md)に保存しています。既存TOCのID 24に対応します。画像は同じ固定コミットの `documentation/static/images/books/handbook/virtualization/` を参照します。

## 公式Chapter 21（Storage）の意訳用スナップショット

2026-11-19に、公式Chapter 21 Storage（`documentation/content/en/books/handbook/disks/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch21/21-disks.adoc.txt`（97404バイト、SHA-256: `cc2047bb41f820515868d31b13119b8cc7d38a431428877dbaf13bf83a837d0b`）、出典・進捗は [マニフェスト](docs/translation-ch21.json)と[作業記録](docs/translation-ch21.md)に保存しています。既存TOCのID 20に対応します。

## 公式Chapter 16（Security）の意訳用スナップショット

2026-11-19に、公式Chapter 16 Security（`documentation/content/en/books/handbook/security/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch16/16-security.adoc.txt`（94868バイト、SHA-256: `ffdcea842b969971bc80f65443abb850d21eacc059c15296aff8bbb8b2862404`）、出典・進捗は [マニフェスト](docs/translation-ch16.json)と[作業記録](docs/translation-ch16.md)に保存しています。既存TOCのID 15に対応し、既存の `handbook/en/15-security.adoc.txt` は履歴としてそのまま残しています。

## 公式Chapter 22（GEOM）の意訳用スナップショット

2026-11-20に、公式Chapter 22 GEOM: Modular Disk Transformation Framework（`documentation/content/en/books/handbook/geom/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch22/22-geom.adoc.txt`（50810バイト、SHA-256: `90c1eb66118e7afafdd9d66e461723c03aa5ca543895a8b32766735de31bbb14`）、出典・SHA-256・進捗は [マニフェスト](docs/translation-ch22.json)と[作業記録](docs/translation-ch22.md)に保存しています。既存TOCのID 21に対応します。画像は同じ固定コミットの `documentation/static/images/books/handbook/geom/` を参照します。

## 公式Chapter 30（Serial Communications）の意訳用スナップショット

2026-11-20に、公式Chapter 30 Serial Communications（`documentation/content/en/books/handbook/serialcomms/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch30/30-serialcomms.adoc.txt`（49481バイト、SHA-256: `10508c90d2175ab5e9001bcd9354926a3c88ffc64b05013afd8f05fe5042d1ed`）、出典・進捗は [マニフェスト](docs/translation-ch30.json)と[作業記録](docs/translation-ch30.md)に保存しています。既存TOCのID 29に対応します。

## 公式Appendix A（Obtaining FreeBSD）の意訳用スナップショット

2026-11-20に、公式Appendix A Obtaining FreeBSD（`documentation/content/en/books/handbook/mirrors/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/appA/A-mirrors.adoc.txt`（20806バイト、SHA-256: `d4398bc07c55b1cb0a6b24606f9ff98cb18f1e1787c14582bd14701f6782b6a5`）、出典・進捗は [マニフェスト](docs/translation-appA.json)と[作業記録](docs/translation-appA.md)に保存しています。既存TOCのID Aに対応します。ミラー連絡先メールアドレス（`{mirrors-*-email}`）および `{committers-guide}` は同じ固定コミットの `shared/mirrors.adoc` および `shared/en/urls.adoc` を参照して解決しています。

## 公式Chapter 28（DTrace）の意訳用スナップショット

2026-11-20に、公式Chapter 28 DTrace（`documentation/content/en/books/handbook/dtrace/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch28/28-dtrace.adoc.txt`（13316バイト、SHA-256: `1852b9a5ea44fa362c82617656e31707206cecf4bcdd3e968053f3780bf5bdc8`）、出典・進捗は [マニフェスト](docs/translation-ch28.json)と[作業記録](docs/translation-ch28.md)に保存しています。既存TOCのID 27に対応します。

## 公式Chapter 29（USB Device Mode / USB OTG）の意訳用スナップショット

2026-11-20に、公式Chapter 29 USB Device Mode / USB OTG（`documentation/content/en/books/handbook/usb-device-mode/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch29/29-usb-device-mode.adoc.txt`（11215バイト、SHA-256: `36ea6729de7bd258730c3290fd72d85a68ce40dc26b9bb2737c6a306d591d568`）、出典・進捗は [マニフェスト](docs/translation-ch29.json)と[作業記録](docs/translation-ch29.md)に保存しています。既存TOCのID 28に対応します。NAA 識別子の桁数に関する訳注では [FreeBSD 15.0 ctl.conf(5)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/usr.sbin/ctld/ctl.conf.5) を参照しています。

## 公式Appendix B（Bibliography）の意訳用スナップショット

2026-11-20に、公式Appendix B Bibliography（`documentation/content/en/books/handbook/bibliography/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/appB/B-bibliography.adoc.txt`（5652バイト、SHA-256: `70af57a95bbe4533a6f6f40dbb523ea19b8053d85cf4b4700ca5a119c4c49f99`）、出典・進捗は [マニフェスト](docs/translation-appB.json)と[作業記録](docs/translation-appB.md)に保存しています。既存TOCのID Bに対応します。

## 公式Appendix D（OpenPGP Keys）の意訳用スナップショット

2026-11-20に、公式Appendix D OpenPGP Keys（`documentation/content/en/books/handbook/pgpkeys/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/appD/D-pgpkeys.adoc.txt`（2083バイト、SHA-256: `7d6200e0f9eb409416afa210d4fbd6516dc916666c5026ba7528be2449fb070f`）、出典・進捗は [マニフェスト](docs/translation-appD.json)と[作業記録](docs/translation-appD.md)に保存しています。既存TOCのID Dに対応します。見出しの属性解決には同じ固定コミットの `shared/en/teams.adoc` および `shared/en/urls.adoc` を参照し、共有インクルードの公開鍵ファイル本体（`documentation/static/pgpkeys/*.key`）は翻訳対象外として転記・改変せず参照のみを記載しています。

## 公式Chapter 7（Network）の意訳用スナップショット

2026-11-20に、公式Chapter 7 Network（`documentation/content/en/books/handbook/network/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch07/07-network.adoc.txt`（33774バイト、SHA-256: `1184065b01b76c506140ac2dcfd2f5e1b947fef8b2c12f9c94fbea9c0c2bd1f7`）、出典・進捗は [マニフェスト](docs/translation-ch07.json)と[作業記録](docs/translation-ch07.md)に保存しています。既存TOCには行がなかったため追加しており、既存の `07-desktop.md` 以降は旧TOC番号（公式Chapter 8以降）です。

## 公式Chapter 31（PPP）の意訳用スナップショット

2026-11-20に、公式Chapter 31 PPP（`documentation/content/en/books/handbook/ppp-and-slip/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch31/31-ppp-and-slip.adoc.txt`（31380バイト、SHA-256: `fafc8c3b0608f5741f8d552d25cb397bd6203b0d20addb3474caa5a34fd13941`）、出典・進捗は [マニフェスト](docs/translation-ch31.json)と[作業記録](docs/translation-ch31.md)に保存しています。既存TOCのID 30に対応します。第31章の速度単位およびプロンプト変化の訳注では、[FreeBSD 15.0 ppp(8)](https://github.com/freebsd/freebsd-src/blob/releng/15.0/usr.sbin/ppp/ppp.8) を参照しています。

## 公式Appendix C（Resources on the Internet）の意訳用スナップショット

2026-11-20に、公式Appendix C Resources on the Internet（`documentation/content/en/books/handbook/eresources/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/appC/C-eresources.adoc.txt`（9853バイト、SHA-256: `d4b2b63ce017b73f720be55668257a544c214a674005f41669867aeab4efb1b6`）、出典・進捗は [マニフェスト](docs/translation-appC.json)と[作業記録](docs/translation-appC.md)に保存しています。既存TOCのID Cに対応します。メーリングリスト属性および外部記事リンクは、同じ固定コミットの `shared/en/mailing-lists.adoc` と `shared/en/urls.adoc` を参照して解決しています。

## 公式Chapter 32（Electronic Mail）の意訳用スナップショット

2026-11-20に、公式Chapter 32 Electronic Mail（`documentation/content/en/books/handbook/mail/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch32/32-mail.adoc.txt`（38378バイト、SHA-256: `68acd6aa52ac7a2ca5abaf5a9ae4ecadf6277a9cf17675212f09858b83f39385`）、出典・進捗は [マニフェスト](docs/translation-ch32.json)と[作業記録](docs/translation-ch32.md)に保存しています。既存TOCのID 31に対応します。画像は同じ固定コミットの `documentation/static/images/books/handbook/mail/`（8枚）を参照します。

## 公式Chapter 18（OCI Containers）の意訳用スナップショット

2026-11-20に、公式Chapter 18 OCI Containers（`documentation/content/en/books/handbook/containers/_index.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/ch18/18-containers.adoc.txt`（41706バイト、SHA-256: `e666506444b45f33115e8a6de8fc65062ff38388eae3a9dc3cfe718bcb9baf5e`）、出典・進捗は [マニフェスト](docs/translation-ch18.json)と[作業記録](docs/translation-ch18.md)に保存しています。既存TOCのID 17に対応し、訳文パスは既存の `handbook/ja/17-containers.md` を維持しています。旧スナップショット `handbook/en/17-containers.adoc.txt` は履歴として未変更のまま保持しています。

## 公式 FreeBSD Glossary（用語集）の意訳用スナップショット

2026-12-07に、公式Handbookの FreeBSD Glossary（`documentation/content/en/books/handbook/glossary.adoc`）を、`freebsd/freebsd-doc` の同じ固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28` から取得しました。原文は `handbook/en/glossary/glossary.adoc.txt`（30125バイト、SHA-256: `9c2cea13066816a5923c7987f975cad9bcf5c5fc2198e6a8bfb91ab06c97c94d`）、出典・進捗は [マニフェスト](docs/translation-glossary.json)と[作業記録](docs/translation-glossary.md)に保存しています。既存TOCのID Gに対応し、訳文は既存の `handbook/ja/glossary.md` に統合しました（後半に作業用の訳語表を保持）。
