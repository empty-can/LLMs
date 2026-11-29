---
対象期間: 2026年11月27日 〜 2026年11月28日
作成日: 2026-11-28
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 1 回で、差分は本文 `llms-full.txt` の 6 ページで計 57 行（追加 36 行・削除 21 行）にとどまり、索引 `llms.txt` は変わりませんでした。中心は、ローカルで動かすサーバーの設定例でパッケージのバージョンが固定され、固定を勧める注記が加わったことです。

主要なものを以下に挙げます。

1. Connect to local MCP servers・Example Servers・Debugging・Build an MCP client の設定例と起動例で、参照サーバーのパッケージにバージョンが付き（Filesystem Server は `@2.4.1` など）、常に正確なバージョンを指定するよう勧める注記が加わった
2. Connect to local MCP servers の Node.js の節に、Filesystem Server には Node.js 24 以降が必要だという 1 文が加わった
3. Extension Support Matrix の対応表から、クライアント PostHog Code の行が外れた（クライアントは 19 から 18 に）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**ローカルで動かすサーバーの設定例でパッケージのバージョンが固定された**](#1-ローカルで動かすサーバーの設定例でパッケージのバージョンが固定された):  
  4 ページの設定例と起動例で、参照サーバーのパッケージ名にバージョンが付いた（`@modelcontextprotocol/server-filesystem@2.4.1`・`@modelcontextprotocol/server-memory@2.2.2`・`mcp-server-git` の `2026.11.27`・`@modelcontextprotocol/server-brave-search@0.6.2`）。Connect to local MCP servers には「Pin the Version」の注記が、Example Servers には同じ趣旨の 1 文が加わり、常に正確なバージョンを指定し、セキュリティ修正が出たら固定したバージョンを更新するよう勧めている。Example Servers の設定例では、memory サーバーに `MEMORY_FILE_PATH` の `env` も加わった。
2. [**Filesystem Server には Node.js 24 以降が必要と明記された**](#2-filesystem-server-には-nodejs-24-以降が必要と明記された):  
  Connect to local MCP servers の前提条件の Node.js の節で、LTS 版を勧める文の後に「Filesystem Server には Node.js 24 以降が必要」という 1 文が加わった。
3. [**拡張の対応表から PostHog Code の行が外れた**](#3-拡張の対応表から-posthog-code-の行が外れた):  
  Extension Support Matrix の Support matrix の表から、Archestra.AI と Kiro Crew の間にあったクライアント PostHog Code の行が削除され、クライアントの行は 19 から 18 になった。表の後の注記は変わっていない。
<!-- light:highlight-list:end -->

## 1. ローカルで動かすサーバーの設定例でパッケージのバージョンが固定された

今回の対象期間の取り込みは 1 回（2026年11月29日の実行分）で、差分が出たのは本文 `llms-full.txt` だけでした（追加 36 行・削除 21 行）。総行数は 47,977 行から 47,992 行になり、収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。変更のあったページは URL で数えて 6 件で、いずれも 50 行未満の変更なので、軽微な更新に当たります。

| ページ | 行数 | 追加 | 削除 | 主な変更 |
|---|---|---|---|---|
| Connect to local MCP servers | 274 → 280 | 13 | 7 | 設定例と起動例のバージョン固定と「Pin the Version」の注記（このハイライト）、Node.js 24 以降の要件（ハイライト 2） |
| Example Servers（2 回収録。1 回あたり） | 80 → 85 | 10 | 5 | 起動例と設定例のバージョン固定、固定を勧める 1 文、`MEMORY_FILE_PATH` の追加（このハイライト） |
| Debugging | 369 → 369 | 1 | 1 | 設定例のバージョン固定（このハイライト） |
| Build an MCP client | 2927 → 2927 | 1 | 1 | Java のタブの設定例のバージョン固定（このハイライト） |
| Extension Support Matrix | 65 → 64 | 0 | 1 | PostHog Code の行の削除（ハイライト 3） |
| Financial Services Charter | 123 → 123 | 1 | 1 | メンバーの GitHub と Discord の名前の変更 |
| 計 | | 36 | 21 | Example Servers は 2 回収録の両方に同じ変更が入っているため、2 回分（追加 20 行・削除 10 行）で数えた |

行数は、ページのタイトルの行（`# `）から次のページの直前までを数えたものです。

**Connect to local MCP servers**（`docs/2026-07-28/develop/connect-local-servers`）: Installing the Filesystem Server の節の手順 3 の設定例（macOS と Windows の 2 つ）で、`args` のパッケージ名が `@modelcontextprotocol/server-filesystem` から `@modelcontextprotocol/server-filesystem@2.4.1` になりました。設定例の後の「Understanding the Configuration」のヒントでも、この行の説明が「Filesystem Server のパッケージ名」から「Filesystem Server のパッケージ名と正確なバージョン」に変わっています。そのヒントと「Security Consideration」の警告の間に、次の注記が加わりました。

| | 原文 |
|---|---|
| 見出し | **Pin the Version** |
| 本文 | Always specify an exact version, as shown above. Check the package's [npm page](https://www.npmjs.com/package/@modelcontextprotocol/server-filesystem) for the current version, and update the pin when a security fix is released. The pin doesn't cover the package's dependencies. See [Local Server Security](/docs/2026-07-28/tutorials/security/local-server-security#check-provenance-before-you-install). |

上の例のとおり常に正確なバージョンを指定すること、現在のバージョンはパッケージの npm のページで確かめ、セキュリティ修正がリリースされたら固定したバージョンを更新すること、固定はパッケージの依存関係には及ばないことを述べ、Local Server Security の「Check Provenance Before You Install」の節へ案内しています。Troubleshooting の節でも、「Server not showing up in Claude」の項にあるサーバーを手で起動するコマンド（macOS/Linux と Windows の 2 つ）と、「ENOENT error and `${APPDATA}` in paths on Windows」の項の設定例が、同じく `@2.4.1` 付きになりました。

**Example Servers**（`examples`）: Getting started の「Using reference servers」の節で、起動例が次のように変わりました。

| | 旧 | 新 |
|---|---|---|
| TypeScript（npx） | `npx -y @modelcontextprotocol/server-memory` | `npx -y @modelcontextprotocol/server-memory@2.2.2` |
| Python（uvx） | `uvx mcp-server-git` | `uvx mcp-server-git@2026.11.27` |
| Python（pip） | `pip install mcp-server-git` | `pip install mcp-server-git==2026.11.27` |

pip の例の 2 行目（`python -m mcp_server_git`）は変わっていません。起動例の後には、「上の例のとおり常に正確なバージョンを指定する。現在のバージョンはパッケージの npm か PyPI のページで確かめ、セキュリティ修正がリリースされたら固定を更新する。固定はパッケージの依存関係には及ばない」という 1 文が加わり、Local Server Security の同じ節へ案内しています。ただし、こちらのリンク先は版を含まない `/docs/tutorials/security/local-server-security#check-provenance-before-you-install` で、Connect to local MCP servers の注記（`/docs/2026-07-28/...`）とはパスの書き方が異なります。続く「Configuring with Claude」の設定例では、`memory` サーバーの `args` が `@modelcontextprotocol/server-memory@2.2.2` になったうえで、`env` に `"MEMORY_FILE_PATH": "/path/to/memory.jsonl"` が加わり、`filesystem` サーバーの `args` は `@modelcontextprotocol/server-filesystem@2.4.1` になりました。`MEMORY_FILE_PATH` についての説明文は加わっていません。このページは `llms-full.txt` に 2 回収録されており、両方に同じ変更が入っています（それぞれ追加 10 行・削除 5 行）。

**Debugging**（`docs/2026-07-28/tools/debugging`）: Common issues の「Working directory」の節で、`claude_desktop_config.json` で絶対パスを使う例の `args` が `@modelcontextprotocol/server-filesystem@2.4.1` になりました。

**Build an MCP client**（`docs/2026-07-28/develop/build-client`）: Java のタブ（Spring AI を使うチャットボット）の「How it Works」にある「MCP Client Configuration」の節で、3 つめの MCP Server Configuration（`mcp-servers-config.json`）の例の `brave-search` サーバーの `args` が `@modelcontextprotocol/server-brave-search@0.6.2` になりました。

なお、今回の変更は上の 4 ページに限られ、`llms-full.txt` のすべての例が固定されたわけではありません。たとえば MCP Inspector（`tools/inspector`）や Configuration and flags（`tools/inspector/configuration`）のページの起動例・設定例は今回変わっておらず、`@modelcontextprotocol/server-filesystem` や `uvx mcp-server-git` などがバージョン指定のないまま残っています。案内先の Local Server Security のページ自体にも差分はありません。

- [Connect to local MCP servers - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers#installing-the-filesystem-server)
- [Example Servers - MCP Docs](https://modelcontextprotocol.io/examples#using-reference-servers)

## 2. Filesystem Server には Node.js 24 以降が必要と明記された

Connect to local MCP servers の Prerequisites にある Node.js の節で、「Node.js がインストールされていなければ nodejs.org からダウンロードする。安定性のため LTS（Long Term Support）版を勧める」という段落の末尾に、次の 1 文が加わりました（追加 1 行・削除 1 行。段落の 1 行がまるごと置き換わった形です）。

> The Filesystem Server requires Node.js 24 or later.

このチュートリアルで設定する Filesystem Server には Node.js 24 以降が必要だということです。Node.js のインストールを `node --version` で確かめる手順と、LTS 版を勧める文そのものは変わっていません。`llms-full.txt` で Node.js 24 に触れているのはこの 1 か所だけです。

- [Connect to local MCP servers - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers#node-js)

## 3. 拡張の対応表から PostHog Code の行が外れた

Extension Support Matrix（65 行から 64 行、削除 1 行）の Support matrix の表から、クライアント PostHog Code（リンク先は `https://posthog.com/code/`）の行が削除されました。この行は Archestra.AI と Kiro Crew の間にあり、クライアントの行は 19 から 18 になっています。削除の理由はページに書かれていません。`llms-full.txt` には、ほかに PostHog に触れている箇所はありません。

2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されていません。削除された行の 6 つのセルはすべて空でしたが、空のセルが非対応を意味するとは限らないため、PostHog Code がどの拡張に対応していたかは `llms-full.txt` からは読み取れません。Extension overview の表と、表の後の 2 つの注記（Events の Partial の意味と、認可の拡張の対応状況）は変わっていません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更は 6 ページで計 57 行（追加 36 行・削除 21 行）にとどまり、最も変更の多い Connect to local MCP servers でも 20 行（追加 13 行・削除 7 行）で、いずれも軽微な更新に当たります（ハイライト 1 参照）。
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 6 ページに次の変更がありました。

**機能改善**

- Connect to local MCP servers の Filesystem Server の設定例・起動例（Installing the Filesystem Server と Troubleshooting の節）で、パッケージを `@modelcontextprotocol/server-filesystem@2.4.1` に固定し、正確なバージョンの指定を勧める「Pin the Version」の注記を追加（詳細はハイライト 1 参照） — [Connect to local MCP servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers#installing-the-filesystem-server)
- Connect to local MCP servers の Node.js の節に、Filesystem Server には Node.js 24 以降が必要だという 1 文を追加（詳細はハイライト 2 参照） — [Connect to local MCP servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers#node-js)
- Example Servers の起動例（`server-memory@2.2.2`、`mcp-server-git` の `2026.11.27`）と設定例でバージョンを固定し、固定を勧める 1 文を追加（詳細はハイライト 1 参照） — [Example Servers](https://modelcontextprotocol.io/examples#using-reference-servers)
- Example Servers の Configuring with Claude の設定例で、`memory` サーバーに `MEMORY_FILE_PATH` の `env` を追加（詳細はハイライト 1 参照） — [Example Servers](https://modelcontextprotocol.io/examples#configuring-with-claude)
- Debugging の Working directory の節の設定例で、パッケージを `@modelcontextprotocol/server-filesystem@2.4.1` に固定（詳細はハイライト 1 参照） — [Debugging](https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging#working-directory)
- Build an MCP client の Java のタブの MCP Client Configuration の節の設定例で、パッケージを `@modelcontextprotocol/server-brave-search@0.6.2` に固定（詳細はハイライト 1 参照） — [Build an MCP client](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#mcp-client-configuration)

**その他**

- Extension Support Matrix の Support matrix の表から、クライアント PostHog Code の行を削除し、クライアントは 18 になった（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- Financial Services Charter の Membership の表で、King Yew Choo（True Primary）の GitHub のアカウント（リンク先も含む）と Discord の名前を、`kychooo` から `kingyewchoo` に変更 — [Financial Services Charter](https://modelcontextprotocol.io/community/interest-groups/financial-services#membership)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-27.md](./archives/latest/2026-11-27.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-27.md](./archives/latest-detail/2026-11-27.md)

<!--
base_commit: ff1331b1ac08161c9abe13ea96b72c30b1a450ff
head_commit: ef46fc878d90bcf80f2466fa6ac81d358e6c2d2d
generated_at_full: 2026-11-29T15:23:19+09:00
-->
