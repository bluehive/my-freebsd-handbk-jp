<a id="freebsd-glossary"></a>
# 用語集（FreeBSD Glossary）

本ファイルは、[FreeBSD Handbook（英語）](https://docs.freebsd.org/en/books/handbook/)の「FreeBSD Glossary」を、[freebsd/freebsd-doc](https://github.com/freebsd/freebsd-doc) の固定コミット `a39743a3b0535f4498735119317889ea2bdfeb28`（`documentation/content/en/books/handbook/glossary.adoc`）に基づいて日本語へ意訳したものです。後半には、本リポジトリの訳語を揃えるための[訳語表](#glossary-translation-terms)と[表記統一ルール](#glossary-spelling-rules)を置いています。

> **訳注**: 原文の AsciiDoc フロントマターおよび文書属性・共有ファイルの `include::` は翻訳対象外とし、本文のみを意訳しています。見出し語は原文の英語を残し、日本語名を併記しました。原文で説明が空欄（`{empty}`）の項目は、日本語名のみを示し、説明を補っていません。略語は各文字の節の冒頭に、正式名称の項目へのリンクとしてまとめています。

この用語集には、FreeBSD コミュニティとドキュメントで使われる用語と略語を収めています。

<a id="glossary-letter-a"></a>
## A

略語:

- **ACL**: [Access Control List（アクセス制御リスト）](#acl-glossary)
- **ACPI**: [Advanced Configuration and Power Interface（電源管理と構成の統一インターフェース規格）](#acpi-glossary)
- **AMD**: [Automatic Mount Daemon（自動マウントデーモン）](#amd-glossary)
- **AML**: [ACPI Machine Language（ACPI マシン語）](#aml-glossary)
- **API**: [Application Programming Interface（アプリケーションプログラミングインターフェース）](#api-glossary)
- **APIC**: [Advanced Programmable Interrupt Controller（高度なプログラマブル割り込みコントローラ）](#apic-glossary)
- **APM**: [Advanced Power Management（拡張電源管理）](#apm-glossary)
- **APOP**: [Authenticated Post Office Protocol（認証付き POP）](#apop-glossary)
- **ASL**: [ACPI Source Language（ACPI ソース言語）](#asl-glossary)
- **ATA**: [Advanced Technology Attachment（ATA ディスク接続規格）](#ata-glossary)
- **ATM**: [Asynchronous Transfer Mode（非同期転送モード）](#atm-glossary)

<a id="aml-glossary"></a>
**ACPI Machine Language**（ACPI マシン語）

ACPI に準拠したオペレーティングシステム内の仮想マシンが解釈する擬似コードです。基盤となるハードウェアと、OS に提示される文書化されたインターフェースとの間の層になります。

<a id="asl-glossary"></a>
**ACPI Source Language**（ACPI ソース言語）

AML を記述するためのプログラミング言語です。

<a id="acl-glossary"></a>
**Access Control List**（アクセス制御リスト）

オブジェクト（通常はファイルかネットワークデバイス）に付与された権限の一覧です。

<a id="acpi-glossary"></a>
**Advanced Configuration and Power Interface**（電源管理と構成の統一インターフェース規格）

ハードウェアがオペレーティングシステムに提示するインターフェースを抽象化する仕様です。OS は基盤となるハードウェアの詳細を知らなくても、その機能を最大限に活用できます。ACPI は、以前 APM や PNPBIOS などの技術が担っていた機能を発展・置き換えたもので、消費電力の制御、マシンのサスペンド、デバイスの有効化・無効化などの機能を提供します。

<a id="api-glossary"></a>
**Application Programming Interface**（アプリケーションプログラミングインターフェース）

1つ以上のプログラム部品が、いつ・どのように・なぜ連携するのか、どのデータを共有または操作するのかという、標準的なやり取りを規定する手続き・プロトコル・ツールの集まりです。

<a id="apm-glossary"></a>
**Advanced Power Management**（拡張電源管理）

オペレーティングシステムが BIOS と連携して電源管理を行うための API です。ほとんどの用途で、APM はより汎用的で強力な ACPI 仕様に置き換えられています。

<a id="apic-glossary"></a>
**Advanced Programmable Interrupt Controller**（高度なプログラマブル割り込みコントローラ）

（原文では説明が空欄です。）

<a id="ata-glossary"></a>
**Advanced Technology Attachment**（ATA ディスク接続規格）

（原文では説明が空欄です。）

<a id="atm-glossary"></a>
**Asynchronous Transfer Mode**（非同期転送モード）

（原文では説明が空欄です。）

<a id="apop-glossary"></a>
**Authenticated Post Office Protocol**（認証付き POP）

（原文では説明が空欄です。）

<a id="amd-glossary"></a>
**Automatic Mount Daemon**（自動マウントデーモン）

ファイルシステム内のファイルやディレクトリへアクセスがあったときに、そのファイルシステムを自動的にマウントするデーモンです。

<a id="glossary-letter-b"></a>
## B

略語:

- **BAR**: [Base Address Register（ベースアドレスレジスタ）](#bar-glossary)
- **BIND**: [Berkeley Internet Name Domain（BIND）](#bind-glossary)
- **BIOS**: [Basic Input/Output System（基本入出力システム）](#bios-glossary)
- **BSD**: [Berkeley Software Distribution（バークレー版ソフトウェア配布）](#bsd-glossary)

<a id="bar-glossary"></a>
**Base Address Register**（ベースアドレスレジスタ）

PCI デバイスがどのアドレス範囲に応答するかを決めるレジスタです。

<a id="bios-glossary"></a>
**Basic Input/Output System**（基本入出力システム）

BIOS の定義は文脈によって少し異なります。ソフトウェアとハードウェアの間のインターフェースとなる基本ルーチン群を収めた ROM チップを指す人もいれば、そのチップに含まれる、システムの起動（ブートストラップ）を助けるルーチン群を指す人もいます。起動処理を設定する画面を指して BIOS と呼ぶこともあります。BIOS は PC 固有のものですが、他のシステムにも似た仕組みがあります。

<a id="bind-glossary"></a>
**Berkeley Internet Name Domain**（BIND）

DNS プロトコルの実装の1つです。

<a id="bsd-glossary"></a>
**Berkeley Software Distribution**（バークレー版ソフトウェア配布）

[カリフォルニア大学バークレー校](https://www.berkeley.edu)の Computer Systems Research Group（CSRG）が、AT&T の 32V UNIX® に加えた改良・変更に付けた名前です。FreeBSD は CSRG の成果の流れをくむシステムです。

<a id="bikeshed-glossary"></a>
**Bikeshed Building**（自転車置き場の議論）

単純な話題には多くの人が意見を述べる一方、複雑な話題はほとんど議論されないという現象です。この言葉の由来は [FAQ](https://docs.freebsd.org/en/books/faq/#bikeshed-painting) を参照してください。

<a id="glossary-letter-c"></a>
## C

略語:

- **CD**: [Carrier Detect（キャリア検出）](#cd-glossary)
- **CHAP**: [Challenge Handshake Authentication Protocol（チャレンジハンドシェイク認証プロトコル）](#chap-glossary)
- **CLIP**: [Classical IP over ATM（ATM 上の Classical IP）](#clip-glossary)
- **COFF**: [Common Object File Format（共通オブジェクトファイル形式）](#coff-glossary)
- **CPU**: [Central Processing Unit（中央処理装置）](#cpu-glossary)
- **CTS**: [Clear To Send（送信可）](#cts-glossary)

<a id="cd-glossary"></a>
**Carrier Detect**（キャリア検出）

キャリア（搬送波）を検出したことを示す RS232C の信号です。

<a id="cpu-glossary"></a>
**Central Processing Unit**（中央処理装置）

プロセッサとも呼ばれます。コンピュータの頭脳にあたり、あらゆる計算がここで行われます。命令セットの異なるさまざまなアーキテクチャがあり、よく知られたものに Intel x86 とその派生、Arm、PowerPC があります。

<a id="chap-glossary"></a>
**Challenge Handshake Authentication Protocol**（チャレンジハンドシェイク認証プロトコル）

クライアントとサーバが共有する秘密情報にもとづいてユーザーを認証する方式です。

<a id="clip-glossary"></a>
**Classical IP over ATM**（ATM 上の Classical IP）

（原文では説明が空欄です。）

<a id="cts-glossary"></a>
**Clear To Send**（送信可）

リモートシステムにデータ送信を許可する RS232C の信号です。[送信要求（Request To Send）](#rts-glossary)も参照してください。

<a id="coff-glossary"></a>
**Common Object File Format**（共通オブジェクトファイル形式）

（原文では説明が空欄です。）

<a id="glossary-letter-d"></a>
## D

略語:

- **DAC**: [Discretionary Access Control（任意アクセス制御）](#dac-glossary)
- **DDB**: [Debugger（カーネルデバッガ）](#ddb-glossary)
- **DES**: [Data Encryption Standard（データ暗号化標準）](#des-glossary)
- **DHCP**: [Dynamic Host Configuration Protocol（動的ホスト構成プロトコル）](#dhcp-glossary)
- **DNS**: [Domain Name System（ドメインネームシステム）](#dns-glossary)
- **DRM**: [Direct Rendering Manager（ダイレクトレンダリングマネージャー）](#drm-glossary)
- **DSDT**: [Differentiated System Description Table（差分システム記述テーブル）](#dsdt-glossary)
- **DSR**: [Data Set Ready（データセットレディ）](#dsr-glossary)
- **DTR**: [Data Terminal Ready（データ端末レディ）](#dtr-glossary)
- **DVMRP**: [Distance-Vector Multicast Routing Protocol（距離ベクトル型マルチキャストルーティングプロトコル）](#dvmrp-glossary)

<a id="dac-glossary"></a>
**Discretionary Access Control**（任意アクセス制御）

（原文では説明が空欄です。）

<a id="des-glossary"></a>
**Data Encryption Standard**（データ暗号化標準）

情報を暗号化する方式の1つです。伝統的に UNIX® のパスワードや `crypt(3)` 関数の暗号化方式として使われてきました。

<a id="dsr-glossary"></a>
**Data Set Ready**（データセットレディ）

モデムからコンピュータや端末へ送られ、データの送受信の準備ができたことを示す RS232C の信号です。[データ端末レディ（Data Terminal Ready）](#dtr-glossary)も参照してください。

<a id="dtr-glossary"></a>
**Data Terminal Ready**（データ端末レディ）

コンピュータや端末からモデムへ送られ、データの送受信の準備ができたことを示す RS232C の信号です。

<a id="ddb-glossary"></a>
**Debugger**（カーネルデバッガ）

システムの状態を調べるための、カーネル内の対話的な機能です。システムがクラッシュした後に、障害前後の出来事を突き止めるためによく使われます。

<a id="dsdt-glossary"></a>
**Differentiated System Description Table**（差分システム記述テーブル）

基本システムに関する基本的な構成情報を提供する ACPI テーブルです。

<a id="dvmrp-glossary"></a>
**Distance-Vector Multicast Routing Protocol**（距離ベクトル型マルチキャストルーティングプロトコル）

（原文では説明が空欄です。）

<a id="dns-glossary"></a>
**Domain Name System**（ドメインネームシステム）

人が読めるホスト名（例: mail.example.net）とインターネットアドレスを相互に変換する仕組みです。

<a id="drm-glossary"></a>
**Direct Rendering Manager**（ダイレクトレンダリングマネージャー）

`drm(7)` カーネルモジュールは、Direct Rendering Infrastructure を通じて、クライアントアプリケーションがグラフィックハードウェアへ直接アクセスできるようにします。

<a id="dhcp-glossary"></a>
**Dynamic Host Configuration Protocol**（動的ホスト構成プロトコル）

コンピュータ（ホスト）が要求したときに、サーバから IP アドレスを動的に割り当てるプロトコルです。アドレスの割り当ては「リース」と呼ばれます。

<a id="glossary-letter-e"></a>
## E

略語:

- **ECOFF**: [Extended COFF（拡張 COFF）](#ecoff-glossary)
- **ELF**: [Executable and Linking Format（実行・リンク形式）](#elf-glossary)
- **ESP**: [Encapsulated Security Payload（暗号ペイロード）](#esp-glossary)

<a id="esp-glossary"></a>
**Encapsulated Security Payload**（暗号ペイロード）

（原文では説明が空欄です。）

<a id="elf-glossary"></a>
**Executable and Linking Format**（実行・リンク形式）

（原文では説明が空欄です。）

<a id="ecoff-glossary"></a>
**Extended COFF**（拡張 COFF）

（原文では説明が空欄です。）

<a id="glossary-letter-f"></a>
## F

略語:

- **FADT**: [Fixed ACPI Description Table（固定 ACPI 記述テーブル）](#fadt-glossary)
- **FAT**: [File Allocation Table（ファイルアロケーションテーブル）](#fat-glossary)
- **FAT16**: [File Allocation Table (16-bit)（16ビットのファイルアロケーションテーブル）](#fat16-glossary)
- **FTP**: [File Transfer Protocol（ファイル転送プロトコル）](#ftp-glossary)

<a id="fat-glossary"></a>
**File Allocation Table**（ファイルアロケーションテーブル）

（原文では説明が空欄です。）

<a id="fat16-glossary"></a>
**File Allocation Table (16-bit)**（16ビットのファイルアロケーションテーブル）

（原文では説明が空欄です。）

<a id="ftp-glossary"></a>
**File Transfer Protocol**（ファイル転送プロトコル）

TCP の上に実装された高水準プロトコル群の1つで、TCP/IP ネットワーク上でファイルを転送するために使えます。

<a id="fadt-glossary"></a>
**Fixed ACPI Description Table**（固定 ACPI 記述テーブル）

（原文では説明が空欄です。）

<a id="glossary-letter-g"></a>
## G

略語:

- **GUI**: [Graphical User Interface（グラフィカルユーザーインターフェース）](#gui-glossary)

<a id="giant-glossary"></a>
**Giant**

カーネルの資源の大部分を保護する相互排他機構（スリープ型の `mutex`）の名前です。マシンに数十のプロセス、1枚のネットワークカード、そして確実に1つのプロセッサしかなかった時代には単純なロック機構で十分でしたが、現在では受け入れがたい性能上のボトルネックです。FreeBSD の開発者は、個々の資源を保護するロックへの置き換えに積極的に取り組んでおり、これによりシングルプロセッサ・マルチプロセッサのどちらのマシンでも、はるかに高い並列性が得られます。

<a id="gui-glossary"></a>
**Graphical User Interface**（グラフィカルユーザーインターフェース）

ユーザーとコンピュータがグラフィックスを通じてやり取りする仕組みです。

<a id="glossary-letter-h"></a>
## H

略語:

- **HTML**: [HyperText Markup Language（HTML）](#html-glossary)
- **HUP**: [HangUp（ハングアップ）](#hup-glossary)

<a id="hup-glossary"></a>
**HangUp**（ハングアップ）

（原文では説明が空欄です。）

<a id="html-glossary"></a>
**HyperText Markup Language**（HTML）

Web ページを作成するためのマークアップ言語です。

<a id="glossary-letter-i"></a>
## I

略語:

- **I/O**: [Input/Output（入出力）](#io-glossary)
- **IASL**: [Intel’s ASL compiler（Intel の ASL コンパイラ）](#iasl-glossary)
- **IMAP**: [Internet Message Access Protocol（インターネットメッセージアクセスプロトコル）](#imap-glossary)
- **IP**: [Internet Protocol（インターネットプロトコル）](#ip-glossary)
- **IPFW**: [IP Firewall（IP ファイアウォール）](#ipfw-glossary)
- **IPP**: [Internet Printing Protocol（インターネット印刷プロトコル）](#ipp-glossary)
- **IPv4**: [IP Version 4（IP バージョン4）](#ipv4-glossary)
- **IPv6**: [IP Version 6（IP バージョン6）](#ipv6-glossary)
- **ISP**: [Internet Service Provider（インターネットサービスプロバイダ）](#isp-glossary)

<a id="ipfw-glossary"></a>
**IP Firewall**（IP ファイアウォール）

（原文では説明が空欄です。）

<a id="ipv4-glossary"></a>
**IP Version 4**（IP バージョン4）

32ビットのアドレスを使う IP プロトコルのバージョン4です。現在も最も広く使われていますが、徐々に IPv6 へ置き換えられつつあります。[IP バージョン6](#ipv6-glossary)も参照してください。

<a id="ipv6-glossary"></a>
**IP Version 6**（IP バージョン6）

新しい IP プロトコルです。IPv4 のアドレス空間が枯渇しつつあるために考案されました。128ビットのアドレスを使います。

<a id="io-glossary"></a>
**Input/Output**（入出力）

（原文では説明が空欄です。）

<a id="iasl-glossary"></a>
**Intel’s ASL compiler**（Intel の ASL コンパイラ）

ASL を AML へ変換する Intel のコンパイラです。

<a id="imap-glossary"></a>
**Internet Message Access Protocol**（インターネットメッセージアクセスプロトコル）

メールサーバ上の電子メールにアクセスするためのプロトコルです。メールをメールリーダー（クライアント）へダウンロードするのではなく、通常はサーバ上に保持したまま扱う点が特徴です。[POP3（Post Office Protocol Version 3）](#pop3-glossary)も参照してください。

<a id="ipp-glossary"></a>
**Internet Printing Protocol**（インターネット印刷プロトコル）

（原文では説明が空欄です。）

<a id="ip-glossary"></a>
**Internet Protocol**（インターネットプロトコル）

インターネットの基本となる、パケットを送信するためのプロトコルです。もともと米国国防総省で開発され、TCP/IP スタックの極めて重要な部分です。インターネットプロトコルがなければ、インターネットは今日の姿にはなっていなかったでしょう。詳細は [RFC 791](ftp://ftp.rfc-editor.org/in-notes/rfc791.txt) を参照してください。

<a id="isp-glossary"></a>
**Internet Service Provider**（インターネットサービスプロバイダ）

インターネットへの接続を提供する事業者です。

<a id="glossary-letter-k"></a>
## K

略語:

- **KDC**: [Key Distribution Center（鍵配布センター）](#kdc-glossary)
- **KLD**: [Kernel ld(1)（カーネル `ld(1)`）](#kld-glossary)
- **KMS**: [Kernel Mode Setting（カーネルモード設定）](#kms-glossary)
- **KSE**: [Kernel Scheduler Entities（カーネルスケジューラエンティティ）](#kse-glossary)
- **KVA**: [Kernel Virtual Address（カーネル仮想アドレス）](#kva-glossary)
- **Kbps**: [Kilo Bits Per Second（キロビット毎秒）](#kbps-glossary)

<a id="kame-glossary"></a>
**KAME**

日本語の「亀」で、コンピュータ分野では IPv6 の実装に取り組んだ [KAME プロジェクト](https://www.kame.net/)を指します。

<a id="kms-glossary"></a>
**Kernel Mode Setting**（カーネルモード設定）

カーネル空間で画面の表示モードを設定することです。（訳注: 原文のこの項目には見出し語の行がなく、説明文だけがあります。見出し語は略語 KMS の参照先名から補いました。）

<a id="kld-glossary"></a>
**Kernel ld(1)**（カーネル `ld(1)`）

システムを再起動せずに、FreeBSD カーネルへ機能を動的に読み込む方法です。

<a id="kse-glossary"></a>
**Kernel Scheduler Entities**（カーネルスケジューラエンティティ）

カーネルがサポートするスレッドシステムです。詳細は [KSE プロジェクトのホームページ](https://people.freebsd.org/~kuriyama/www/kse)を参照してください。

<a id="kva-glossary"></a>
**Kernel Virtual Address**（カーネル仮想アドレス）

（原文では説明が空欄です。）

<a id="kdc-glossary"></a>
**Key Distribution Center**（鍵配布センター）

（原文では説明が空欄です。）

<a id="kbps-glossary"></a>
**Kilo Bits Per Second**（キロビット毎秒）

帯域幅（一定時間内にある地点を通過できるデータ量）の測定に使われます。キロの代わりに、メガ、ギガ、テラなどの接頭辞も使われます。

<a id="glossary-letter-l"></a>
## L

略語:

- **LAN**: [Local Area Network（ローカルエリアネットワーク）](#lan-glossary)
- **LOR**: [Lock Order Reversal（ロック順序の逆転）](#lor-glossary)
- **LPD**: [Line Printer Daemon（ラインプリンターデーモン）](#lpd-glossary)

<a id="lpd-glossary"></a>
**Line Printer Daemon**（ラインプリンターデーモン）

（原文では説明が空欄です。）

<a id="lan-glossary"></a>
**Local Area Network**（ローカルエリアネットワーク）

オフィスや家庭などの限られた範囲で使われるネットワークです。

<a id="lor-glossary"></a>
**Lock Order Reversal**（ロック順序の逆転）

FreeBSD カーネルは、資源の競合を調停するために多数のロックを使います。FreeBSD-CURRENT のカーネルには（リリース版では取り除かれる）実行時のロック診断機構 `witness(4)` があり、ロックの誤りによるデッドロックの可能性を検出します（`witness(4)` はやや保守的なので、誤検出の場合もあります）。正しい報告は「運が悪ければここでデッドロックが起きていた」ことを意味します。

正しい LOR はすぐに修正される傾向があるため、メーリングリストへ投稿する前に https://lists.FreeBSD.org/subscription/freebsd-current と [LORs Seen](https://sources.zabbadoz.net/freebsd/lor.html) のページを確認してください。

<a id="glossary-letter-m"></a>
## M

略語:

- **MAC**: [Mandatory Access Control（必須アクセス制御）](#mac-glossary)
- **MADT**: [Multiple APIC Description Table（複数 APIC 記述テーブル）](#madt-glossary)
- **MFC**: [Merge From Current（Current からのマージ）](#mfc-glossary)
- **MFH**: [Merge From Head（Head からのマージ）](#mfh-glossary)
- **MFS**: [Merge From Stable（Stable からのマージ）](#mfs-glossary)
- **MFV**: [Merge From Vendor（ベンダーからのマージ）](#mfv-glossary)
- **MIT**: [Massachusetts Institute of Technology（マサチューセッツ工科大学）](#mit-glossary)
- **MLS**: [Multi-Level Security（多重レベルセキュリティ）](#mls-glossary)
- **MOTD**: [Message Of The Day（本日のメッセージ）](#motd-glossary)
- **MTA**: [Mail Transfer Agent（メール転送エージェント）](#mta-glossary)
- **MUA**: [Mail User Agent（メールユーザーエージェント）](#mua-glossary)

<a id="mta-glossary"></a>
**Mail Transfer Agent**（メール転送エージェント）

電子メールを転送するためのアプリケーションです。MTA は伝統的に BSD の基本システムの一部でした。現在は Sendmail が基本システムに含まれていますが、postfix、qmail、Exim など他にも多くの MTA があります。

<a id="mua-glossary"></a>
**Mail User Agent**（メールユーザーエージェント）

ユーザーが電子メールを表示・作成するためのアプリケーションです。

<a id="mac-glossary"></a>
**Mandatory Access Control**（必須アクセス制御）

（原文では説明が空欄です。）

<a id="mit-glossary"></a>
**Massachusetts Institute of Technology**（マサチューセッツ工科大学）

（原文では説明が空欄です。）

<a id="mfc-glossary"></a>
**Merge From Current**（Current からのマージ）

機能やパッチを -CURRENT ブランチから別のブランチ（多くは -STABLE）へマージすることです。

<a id="mfh-glossary"></a>
**Merge From Head**（Head からのマージ）

機能やパッチをリポジトリの HEAD から以前のブランチへマージすることです。

<a id="mfs-glossary"></a>
**Merge From Stable**（Stable からのマージ）

FreeBSD の通常の開発では、変更はテストのためにまず -CURRENT ブランチへコミットされ、その後 -STABLE へマージされます。まれに、変更が先に -STABLE に入り、その後 -CURRENT へマージされることがあります。

この用語は、パッチを -STABLE からセキュリティブランチへマージする場合にも使われます。[Current からのマージ（Merge From Current）](#mfc-glossary)も参照してください。

<a id="mfv-glossary"></a>
**Merge From Vendor**（ベンダーからのマージ）

（原文では説明が空欄です。）

<a id="motd-glossary"></a>
**Message Of The Day**（本日のメッセージ）

通常はログイン時に表示されるメッセージで、システムのユーザーへ情報を伝えるためによく使われます。

<a id="mls-glossary"></a>
**Multi-Level Security**（多重レベルセキュリティ）

（原文では説明が空欄です。）

<a id="madt-glossary"></a>
**Multiple APIC Description Table**（複数 APIC 記述テーブル）

（原文では説明が空欄です。）

<a id="glossary-letter-n"></a>
## N

略語:

- **NAT**: [Network Address Translation（ネットワークアドレス変換）](#nat-glossary)
- **NDISulator**: [Project Evil（Project Evil）](#projectevil-glossary)
- **NFS**: [Network File System（ネットワークファイルシステム）](#nfs-glossary)
- **NTFS**: [New Technology File System（NTFS）](#ntfs-glossary)
- **NTP**: [Network Time Protocol（ネットワークタイムプロトコル）](#ntp-glossary)

<a id="nat-glossary"></a>
**Network Address Translation**（ネットワークアドレス変換）

ゲートウェイを通過する IP パケットを書き換える技術です。ゲートウェイの内側にある多数のマシンが、1つの IP アドレスを実質的に共有できます。

<a id="nfs-glossary"></a>
**Network File System**（ネットワークファイルシステム）

（原文では説明が空欄です。）

<a id="ntfs-glossary"></a>
**New Technology File System**（NTFS）

Microsoft が開発したファイルシステムで、Windows® 2000、Windows NT®、Windows® XP など同社の「New Technology」系オペレーティングシステムで利用できます。

<a id="ntp-glossary"></a>
**Network Time Protocol**（ネットワークタイムプロトコル）

ネットワーク経由で時計を同期する手段です。

<a id="glossary-letter-o"></a>
## O

略語:

- **OBE**: [Overtaken By Events（状況の変化により不要）](#obe-glossary)
- **ODMR**: [On-Demand Mail Relay（オンデマンドメールリレー）](#odmr-glossary)
- **OS**: [Operating System（オペレーティングシステム）](#os-glossary)

<a id="odmr-glossary"></a>
**On-Demand Mail Relay**（オンデマンドメールリレー）

（原文では説明が空欄です。）

<a id="os-glossary"></a>
**Operating System**（オペレーティングシステム）

コンピュータのハードウェア資源へのアクセスを提供するプログラム、ライブラリ、ツールの集まりです。現在のオペレーティングシステムには、一度に1つのプログラムだけを実行し1つのデバイスにしかアクセスしない単純な設計のものから、数千人のユーザーが同時に使い、それぞれが何十ものアプリケーションを実行できる、完全なマルチユーザー・マルチタスク・マルチプロセスのシステムまであります。

<a id="obe-glossary"></a>
**Overtaken By Events**（状況の変化により不要）

その後の FreeBSD の変更、ネットワーク標準の変更、対象ハードウェアの陳腐化などにより、もはや関係しない、または適用できなくなった変更提案（Problem Report や機能要望など）であることを示します。

<a id="glossary-letter-p"></a>
## P

略語:

- **PAE**: [Physical Address Extensions（物理アドレス拡張）](#pae-glossary)
- **PAM**: [Pluggable Authentication Modules（着脱可能な認証モジュール）](#pam-glossary)
- **PAP**: [Password Authentication Protocol（パスワード認証プロトコル）](#pap-glossary)
- **PC**: [Personal Computer（パーソナルコンピュータ）](#pc-glossary)
- **PCNSFD**: [Personal Computer Network File System Daemon（PC 向けネットワークファイルシステムデーモン）](#pcnfsd-glossary)
- **PDF**: [Portable Document Format（ポータブルドキュメント形式）](#pdf-glossary)
- **PID**: [Process ID（プロセス ID）](#pid-glossary)
- **POLA**: [Principle Of Least Astonishment（驚き最小の原則）](#pola-glossary)
- **POP**: [Post Office Protocol（ポストオフィスプロトコル）](#pop-glossary)
- **POP3**: [Post Office Protocol Version 3（ポストオフィスプロトコル バージョン3）](#pop3-glossary)
- **PPD**: [PostScript Printer Description（PostScript プリンター記述）](#ppd-glossary)
- **PPP**: [Point-to-Point Protocol（ポイントツーポイントプロトコル）](#ppp-glossary)
- **PPPoA**: [PPP over ATM（ATM 上の PPP）](#pppoa-glossary)
- **PPPoE**: [PPP over Ethernet（イーサネット上の PPP）](#pppoe-glossary)
- **PR**: [Problem Report（問題報告）](#pr-glossary)
- **PXE**: [Preboot eXecution Environment（起動前実行環境）](#pxe-glossary)

<a id="pppoa-glossary"></a>
**PPP over ATM**（ATM 上の PPP）

（原文では説明が空欄です。）

<a id="pppoe-glossary"></a>
**PPP over Ethernet**（イーサネット上の PPP）

（原文では説明が空欄です。）

<a id="pap-glossary"></a>
**Password Authentication Protocol**（パスワード認証プロトコル）

（原文では説明が空欄です。）

<a id="pc-glossary"></a>
**Personal Computer**（パーソナルコンピュータ）

（原文では説明が空欄です。）

<a id="pcnfsd-glossary"></a>
**Personal Computer Network File System Daemon**（PC 向けネットワークファイルシステムデーモン）

（原文では説明が空欄です。）

<a id="pae-glossary"></a>
**Physical Address Extensions**（物理アドレス拡張）

物理的には32ビット幅のアドレス空間しか持たない（そのため PAE なしでは 4 GB までに制限される）システムで、最大 64 GB の RAM にアクセスできるようにする方法です。

<a id="pam-glossary"></a>
**Pluggable Authentication Modules**（着脱可能な認証モジュール）

（原文では説明が空欄です。）

<a id="ppp-glossary"></a>
**Point-to-Point Protocol**（ポイントツーポイントプロトコル）

（原文では説明が空欄です。）

<a id="pointyhat"></a>
**Pointy Hat**（とんがり帽子）

ビルドを壊したり、リビジョン番号を逆行させたり、ソースベースにその他の混乱を引き起こしたりした FreeBSD コミッターに贈られる、まぬけ帽のような架空の帽子です。一人前のコミッターなら、すぐにたくさん集まるでしょう。この言葉は（ほぼ必ず？）冗談として使われます。

<a id="pdf-glossary"></a>
**Portable Document Format**（ポータブルドキュメント形式）

（原文では説明が空欄です。）

<a id="pop-glossary"></a>
**Post Office Protocol**（ポストオフィスプロトコル）

[POP3（Post Office Protocol Version 3）](#pop3-glossary)も参照してください。

<a id="pop3-glossary"></a>
**Post Office Protocol Version 3**（ポストオフィスプロトコル バージョン3）

メールサーバ上の電子メールにアクセスするためのプロトコルです。メールをサーバ上に残すのではなく、通常はサーバからクライアントへダウンロードする点が特徴です。[IMAP（Internet Message Access Protocol）](#imap-glossary)も参照してください。

<a id="ppd-glossary"></a>
**PostScript Printer Description**（PostScript プリンター記述）

（原文では説明が空欄です。）

<a id="pxe-glossary"></a>
**Preboot eXecution Environment**（起動前実行環境）

（原文では説明が空欄です。）

<a id="pola-glossary"></a>
**Principle Of Least Astonishment**（驚き最小の原則）

FreeBSD が発展しても、ユーザーから見える変更はできる限り驚きの少ないものにすべきだという原則です。たとえば、`/etc/defaults/rc.conf` のシステム起動変数を理由もなく並べ替えることは POLA に反します。開発者は、ユーザーから見えるシステムの変更を検討するときに POLA を考慮します。

<a id="prime-glossary"></a>
**PRIME**

複数の物理的なグラフィックスコプロセッサが、ダイレクトメモリアクセス（DMA）バッファを共有して共存する方式です。

<a id="pr-glossary"></a>
**Problem Report**（問題報告）

FreeBSD のソースまたはドキュメントで見つかった何らかの問題の説明です。[Writing FreeBSD Problem Reports](https://docs.freebsd.org/en/articles/problem-reports/) を参照してください。

<a id="pid-glossary"></a>
**Process ID**（プロセス ID）

システム上の特定のプロセスに固有の番号で、プロセスを識別し、それに対して操作を行うために使われます。

<a id="projectevil-glossary"></a>
**Project Evil**

Bill Paul が書いた NDISulator の作業名です。そもそもこのようなものが必要になること自体が（哲学的な観点から）いかにひどいかを指して名付けられました。NDISulator は、Microsoft Windows™ の NDIS ミニポートネットワークドライバを FreeBSD/i386 で使えるようにする特別な互換モジュールです。ドライバがクローズドソースのカードを使うには、通常これが唯一の方法です。`src/sys/compat/ndis/subr_ndis.c` を参照してください。

<a id="glossary-letter-r"></a>
## R

略語:

- **RA**: [Router Advertisement（ルータ広告）](#ra-glossary)
- **RAID**: [Redundant Array of Inexpensive Disks（安価なディスクの冗長アレイ）](#raid-glossary)
- **RAM**: [Random Access Memory（ランダムアクセスメモリ）](#ram-glossary)
- **RD**: [Received Data（受信データ）](#rd-glossary)
- **RFC**: [Request For Comments（コメント募集）](#rfc-glossary)
- **RISC**: [Reduced Instruction Set Computer（縮小命令セットコンピュータ）](#risc-glossary)
- **RPC**: [Remote Procedure Call（リモートプロシージャコール）](#rpc-glossary)
- **RS232C**: [Recommended Standard 232C（推奨規格 232C）](#rs232c-glossary)
- **RTS**: [Request To Send（送信要求）](#rts-glossary)

<a id="ram-glossary"></a>
**Random Access Memory**（ランダムアクセスメモリ）

（原文では説明が空欄です。）

<a id="rcs-glossary"></a>
**Revision Control System**（リビジョン管理システム）

_Revision Control System（RCS）_ は、通常のファイルに対する「リビジョン管理」を実装した最も古いソフトウェア群の1つです。各ファイルの複数のリビジョンを保存・取得・保管・記録・識別・マージできます。RCS は連携して動く多数の小さなツールで構成されています。Git などの最新のリビジョン管理システムにある機能の一部は欠けていますが、少数のファイルを対象にするなら、導入・設定・利用開始がとても簡単です。[Subversion](#svn-glossary)も参照してください。

<a id="rd-glossary"></a>
**Received Data**（受信データ）

データを受信する RS232C のピンまたは線です。[送信データ（Transmitted Data）](#td-glossary)も参照してください。

<a id="rs232c-glossary"></a>
**Recommended Standard 232C**（推奨規格 232C）

シリアルデバイス間の通信に関する規格です。

<a id="risc-glossary"></a>
**Reduced Instruction Set Computer**（縮小命令セットコンピュータ）

ハードウェアが実行できる操作を単純化しつつ、できるだけ汎用的にするプロセッサ設計の手法です。消費電力の低減、トランジスタ数の削減、場合によっては性能の向上やコード密度の向上につながります。RISC プロセッサの例には Alpha、SPARC®、ARM®、PowerPC® があります。

<a id="raid-glossary"></a>
**Redundant Array of Inexpensive Disks**（安価なディスクの冗長アレイ）

（原文では説明が空欄です。）

<a id="rpc-glossary"></a>
**Remote Procedure Call**（リモートプロシージャコール）

（原文では説明が空欄です。）

<a id="rfc-glossary"></a>
**Request For Comments**（コメント募集）

インターネットの標準やプロトコルなどを定義する文書群です。www.rfc-editor.org を参照してください。

誰かが変更を提案し、意見を求めるときの一般的な用語としても使われます。

<a id="rts-glossary"></a>
**Request To Send**（送信要求）

リモートシステムにデータ送信の開始を求める RS232C の信号です。[送信可（Clear To Send）](#cts-glossary)も参照してください。

<a id="ra-glossary"></a>
**Router Advertisement**（ルータ広告）

（原文では説明が空欄です。）

<a id="glossary-letter-s"></a>
## S

略語:

- **SCI**: [System Control Interrupt（システム制御割り込み）](#sci-glossary)
- **SCSI**: [Small Computer System Interface（小型コンピュータシステムインターフェース）](#scsi-glossary)
- **SG**: [Signal Ground（信号用接地）](#sg-glossary)
- **SLAAC**: [StateLess Address AutoConfiguration（ステートレスアドレス自動設定）](#slaac-glossary)
- **SMB**: [Server Message Block（サーバメッセージブロック）](#smb-glossary)
- **SMP**: [Symmetric MultiProcessor（対称型マルチプロセッサ）](#smp-glossary)
- **SMTP**: [Simple Mail Transfer Protocol（簡易メール転送プロトコル）](#smtp-glossary)
- **SMTP AUTH**: [SMTP Authentication（SMTP 認証）](#smtpauth-glossary)
- **SSH**: [Secure Shell（セキュアシェル）](#ssh-glossary)
- **STR**: [Suspend To RAM（サスペンド・トゥ・RAM）](#str-glossary)
- **SVN**: [Subversion（Subversion）](#svn-glossary)

<a id="slaac-glossary"></a>
**StateLess Address AutoConfiguration**（ステートレスアドレス自動設定）

（原文では説明が空欄です。）

<a id="smtpauth-glossary"></a>
**SMTP Authentication**（SMTP 認証）

（原文では説明が空欄です。）

<a id="smb-glossary"></a>
**Server Message Block**（サーバメッセージブロック）

（原文では説明が空欄です。）

<a id="sg-glossary"></a>
**Signal Ground**（信号用接地）

信号の接地基準となる RS232 のピンまたは線です。

<a id="smtp-glossary"></a>
**Simple Mail Transfer Protocol**（簡易メール転送プロトコル）

（原文では説明が空欄です。）

<a id="ssh-glossary"></a>
**Secure Shell**（セキュアシェル）

（原文では説明が空欄です。）

<a id="scsi-glossary"></a>
**Small Computer System Interface**（小型コンピュータシステムインターフェース）

（原文では説明が空欄です。）

<a id="svn-glossary"></a>
**Subversion**

Subversion は、FreeBSD プロジェクトが現在使用しているバージョン管理システムです。

<a id="str-glossary"></a>
**Suspend To RAM**（サスペンド・トゥ・RAM）

（原文では説明が空欄です。）

<a id="smp-glossary"></a>
**Symmetric MultiProcessor**（対称型マルチプロセッサ）

（原文では説明が空欄です。）

<a id="sci-glossary"></a>
**System Control Interrupt**（システム制御割り込み）

（原文では説明が空欄です。）

<a id="glossary-letter-t"></a>
## T

略語:

- **TCP**: [Transmission Control Protocol（伝送制御プロトコル）](#tcp-glossary)
- **TCP/IP**: [Transmission Control Protocol/Internet Protocol（TCP/IP）](#tcpip-glossary)
- **TD**: [Transmitted Data（送信データ）](#td-glossary)
- **TFTP**: [Trivial FTP（簡易 FTP）](#tftp-glossary)
- **TGT**: [Ticket-Granting Ticket（チケット認可チケット）](#tgt-glossary)
- **TSC**: [Time Stamp Counter（タイムスタンプカウンタ）](#tsc-glossary)

<a id="tgt-glossary"></a>
**Ticket-Granting Ticket**（チケット認可チケット）

（原文では説明が空欄です。）

<a id="tsc-glossary"></a>
**Time Stamp Counter**（タイムスタンプカウンタ）

最近の Pentium® プロセッサに内蔵されたプロファイリング用カウンタで、コア周波数のクロックを数えます。

<a id="tcp-glossary"></a>
**Transmission Control Protocol**（伝送制御プロトコル）

（たとえば）IP プロトコルの上で動作し、パケットが信頼性をもって順序どおりに届くことを保証するプロトコルです。

<a id="tcpip-glossary"></a>
**Transmission Control Protocol/Internet Protocol**（TCP/IP）

IP プロトコルの上で TCP プロトコルを動作させる組み合わせを指す用語です。インターネットの大部分は TCP/IP で動いています。

<a id="td-glossary"></a>
**Transmitted Data**（送信データ）

データを送信する RS232C のピンまたは線です。[受信データ（Received Data）](#rd-glossary)も参照してください。

<a id="tftp-glossary"></a>
**Trivial FTP**（簡易 FTP）

（原文では説明が空欄です。）

<a id="glossary-letter-u"></a>
## U

略語:

- **UDP**: [User Datagram Protocol（ユーザーデータグラムプロトコル）](#udp-glossary)
- **UFS1**: [Unix File System Version 1（UFS バージョン1）](#ufs1-glossary)
- **UFS2**: [Unix File System Version 2（UFS バージョン2）](#ufs2-glossary)
- **UID**: [User ID（ユーザー ID）](#uid-glossary)
- **URL**: [Uniform Resource Locator（統一資源位置指定子）](#url-glossary)
- **USB**: [Universal Serial Bus（ユニバーサルシリアルバス）](#usb-glossary)

<a id="url-glossary"></a>
**Uniform Resource Locator**（統一資源位置指定子）

インターネット上の文書などの資源の場所を示す方法であり、その資源を識別する手段です。

<a id="ufs1-glossary"></a>
**Unix File System Version 1**（UFS バージョン1）

元祖の UNIX® ファイルシステムで、Berkeley Fast File System と呼ばれることもあります。

<a id="ufs2-glossary"></a>
**Unix File System Version 2**（UFS バージョン2）

UFS1 を拡張したもので、FreeBSD 5-CURRENT で導入されました。UFS2 は64ビットのブロックポインタ（1T の壁を突破）、拡張ファイル属性の格納などの機能を追加しています。

<a id="usb-glossary"></a>
**Universal Serial Bus**（ユニバーサルシリアルバス）

多様なコンピュータ周辺機器を共通のインターフェースで接続するためのハードウェア規格です。

<a id="uid-glossary"></a>
**User ID**（ユーザー ID）

コンピュータの各ユーザーに割り当てられる固有の番号で、そのユーザーに割り当てられた資源や権限を識別するために使われます。

<a id="udp-glossary"></a>
**User Datagram Protocol**（ユーザーデータグラムプロトコル）

TCP/IP ネットワーク上でデータを交換するための、単純で信頼性のないデータグラムプロトコルです。UDP は TCP のようなエラー検査や訂正を行いません。

<a id="glossary-letter-v"></a>
## V

略語:

- **VPN**: [Virtual Private Network（仮想プライベートネットワーク）](#vpn-glossary)

<a id="vpn-glossary"></a>
**Virtual Private Network**（仮想プライベートネットワーク）

インターネットなどの公衆通信網を使って、企業の LAN のような局所的なネットワークへのリモートアクセスを提供する方法です。

<a id="glossary-translation-terms"></a>
## 訳語表（本リポジトリの作業用）

本リポジトリの訳語を揃えるための最小セットです。公式用語集の代替ではありません。

| 英語 | 日本語（採用） | 備考 |
|------|----------------|------|
| FreeBSD Handbook | FreeBSD ハンドブック | 書名は Handbook 併記可 |
| Ports Collection | Ports Collection（ポート集） | |
| package | パッケージ | `pkg` はコマンドのまま |
| jail | jail | 訳さない |
| committer | コミッター | |
| core team | Core チーム | |
| CURRENT | CURRENT | ブランチ名 |
| base system | 基本システム／ベースシステム | 文脈で |
| OpenZFS | OpenZFS | |
| root-on-ZFS | root-on-ZFS | |
| Boot Environment | ブート環境（BE） | |
| Mandatory Access Control | 必須アクセス制御（MAC） | 初出併記 |
| Capsicum | Capsicum | |
| encumbered | 権利付き（encumbered） | 歴史節 |
| snapshot | スナップショット | |
| man page | man ページ | |
| thick jail | Thick Jail（シック jail） | 完全なユーザーランド。第16章では英語表記を使用 |
| thin jail | Thin Jail（シン jail） | OpenZFSクローンは個別更新、NullFSはベースを実行時共有 |
| VNET jail | VNET jail | 仮想ネットワークスタック |
| Podman | Podman | OCI ランタイム |
| OCI | OCI | Open Container Initiative |
| securelevel | securelevel | セキュアレベル |
| IDS | IDS | 侵入検知 |
| OpenSSH | OpenSSH | |
| ACL | ACL | アクセス制御リスト |
| sudo / doas | sudo / doas | 権限委譲 |
| AppJail | AppJail | jail 管理フレームワーク（ports） |
| ephemeral | 短命／作り直し可能（ephemeral） | appjail-ephemeral(7) |
| cattle vs. pets | cattle（取替可能）vs pets（手厚く育成） | 運用比喩 |
| Makejail | Makejail | AppJail の定義ファイル |
| volume（AppJail） | ボリューム | 永続データ用 |
| nullfs | nullfs | ホスト→jail マウント |
| Service Jails | Service Jail | rc 連携の軽量 jail（FS 共有） |
| rc.conf | rc.conf | 起動設定の中心 |
| rc.d | rc.d | サービス起動スクリプト群 |
| sysrc | sysrc | rc.conf を安全に編集する公式 CLI |
| svcj | svcj | Service Jail 関連の rc 変数接尾辞 |
| copy-on-write | コピーオンライト（CoW） | 未変更ブロックを共有し、変更分を個別に保持 |
| skeleton（jail） | skeleton | NullFS構成のjail固有の書き込み可能部分 |
| dataset delegation | データセットの委任 | 指定したZFSツリーの管理をjailへ渡す |
| origin snapshot | originスナップショット | クローンの作成元。promoteは依存関係を変更する |
| distfile | distfile（配布ソース） | Portsのビルドで取得する元ファイル |
| ports skeleton | ports skeleton | Makefile・パッチなどのビルド手順一式。ソース自体は含まない |
| origin（Ports） | origin | `www/nginx`などのPortsツリー内の識別パス |
| Quarterly / Latest | Quarterly / Latest | 四半期の安定運用向け／新しい版を追うブランチ |
| pkgbase | pkgbase | FreeBSDのベースシステムをパッケージとして管理する方式 |
| automatic package | automaticパッケージ | 他パッケージの依存先として自動導入されたもの |

<a id="glossary-spelling-rules"></a>
## 表記統一ルール

カタカナ語の長音などの表記揺れは、統一前（2026-12-07時点の main）の `handbook/ja` 本文（コードブロック・インラインコード・URLを除く）で出現数が多いほうを採用しました。コード・コマンド出力・URL・HTMLタグ内は変更しません。

| 採用 | 置き換えた表記 | 統一前の出現数（採用:置換対象） |
|------|----------------|------|
| インターフェース | インターフェイス | 132:26 |
| サーバ | サーバー | 373:152 |
| ユーザーランド | ユーザランド | 57:2 |
| ユーザー | ユーザ | 693:6 |
| コンピュータ | コンピューター | 75:11 |
| ブラウザー | ブラウザ | 20:11 |
| プリンター | プリンタ | 37:9 |
| ドライバ | ドライバー | 88:39 |
| パラメータ | パラメーター | 59:2 |
| フォルダ | フォルダー | 10:3 |
| エディタ | エディター | 28:7 |
| ルータ | ルーター | 23:9 |
| コントローラ | コントローラー | 11:1 |
| マネージャー | マネージャ | 21:18 |
| ヘッダ | ヘッダー | 12:8 |
| フィルタ | フィルター | 26:19 |
| レイヤー | レイヤ | 6:3 |
| モニタ | モニター | 31:5 |
| セクタ | セクター | 23:3 |
| バッファ | バッファー | 17:1 |

次は統一の対象外です。

- 「基本システム」と「ベースシステム」: 既存の訳語表のとおり、文脈で使い分けます。
- 「ブート環境」と「起動環境」: 「起動環境」の唯一の用例（`26-l10n.md` の「Xorgの起動環境」）は Boot Environment の意味ではないためです。
- 「ユーザビリティ」などの別語。

更新ルール: 章翻訳で迷ったらここに追記し、既存と衝突したら issue で決める。
