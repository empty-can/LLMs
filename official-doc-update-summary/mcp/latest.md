---
対象期間: 2026年11月27日 〜 2026年11月28日
作成日: 2026-11-28
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 1 回で、差分は本文 `llms-full.txt` の 6 ページで計 57 行（追加 36 行・削除 21 行）にとどまり、索引 `llms.txt` は変わりませんでした。中心は、ローカルで動かすサーバーの設定例でパッケージのバージョンが固定され、固定を勧める注記が加わったことです。

主要なものを以下に挙げます。

1. Connect to local MCP servers・Example Servers・Debugging・Build an MCP client の設定例と起動例で、参照サーバーのパッケージにバージョンが付き（Filesystem Server は `@2.4.1` など）、常に正確なバージョンを指定するよう勧める注記が加わった
2. Connect to local MCP servers の Node.js の節に、Filesystem Server には Node.js 24 以降が必要だという 1 文が加わった
3. Extension Support Matrix の対応表から、クライアント PostHog Code の行が外れた（クライアントは 19 から 18 に）
```

## ハイライト

1. [**ローカルで動かすサーバーの設定例でパッケージのバージョンが固定された**](./latest-detail.md#1-ローカルで動かすサーバーの設定例でパッケージのバージョンが固定された):  
  4 ページの設定例と起動例で、参照サーバーのパッケージ名にバージョンが付いた（`@modelcontextprotocol/server-filesystem@2.4.1`・`@modelcontextprotocol/server-memory@2.2.2`・`mcp-server-git` の `2026.11.27`・`@modelcontextprotocol/server-brave-search@0.6.2`）。Connect to local MCP servers には「Pin the Version」の注記が、Example Servers には同じ趣旨の 1 文が加わり、常に正確なバージョンを指定し、セキュリティ修正が出たら固定したバージョンを更新するよう勧めている。Example Servers の設定例では、memory サーバーに `MEMORY_FILE_PATH` の `env` も加わった。
2. [**Filesystem Server には Node.js 24 以降が必要と明記された**](./latest-detail.md#2-filesystem-server-には-nodejs-24-以降が必要と明記された):  
  Connect to local MCP servers の前提条件の Node.js の節で、LTS 版を勧める文の後に「Filesystem Server には Node.js 24 以降が必要」という 1 文が加わった。
3. [**拡張の対応表から PostHog Code の行が外れた**](./latest-detail.md#3-拡張の対応表から-posthog-code-の行が外れた):  
  Extension Support Matrix の Support matrix の表から、Archestra.AI と Kiro Crew の間にあったクライアント PostHog Code の行が削除され、クライアントの行は 19 から 18 になった。表の後の注記は変わっていない。

## 新規追加されたページ

今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。

## 大幅に更新されたページ

今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更は 6 ページで計 57 行（追加 36 行・削除 21 行）にとどまり、最も変更の多い Connect to local MCP servers でも 20 行（追加 13 行・削除 7 行）で、いずれも軽微な更新に当たります（ハイライト 1 参照）。

## 軽微な更新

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

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-27.md](./archives/latest/2026-11-27.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-27.md](./archives/latest-detail/2026-11-27.md)

<!--
base_commit: ff1331b1ac08161c9abe13ea96b72c30b1a450ff
head_commit: ef46fc878d90bcf80f2466fa6ac81d358e6c2d2d
generated_at_full: 2026-11-29T15:23:19+09:00
-->
