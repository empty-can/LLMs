---
対象期間: 2026年12月01日 〜 2026年12月02日
作成日: 2026-12-02
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 1 回（2026年12月03日の実行分）で、差分が出たのは本文 `llms-full.txt` だけでした。変更は前回に続いて Extension Support Matrix の 1 ページで計 49 行（追加 37 行・削除 12 行）にとどまり、索引 `llms.txt` は変わっていません。中心は、21 のクライアントを 1 つにまとめていた対応表が用途別の 4 つの表に分かれたことと、Events の列の表記が「Partial (配信モード)」から配信モード名だけに変わったことです。

主要なものを以下に挙げます。

1. Extension Support Matrix の Support matrix の表が、Host applications・Developer tools・Frameworks and SDKs・Platforms and gateways の 4 つの小見出しの表に分かれ、21 のクライアントが 13・4・3・1 に振り分けられた
2. Events の列のセルが `Partial (webhook)` などの書き方から `Webhook`・`Push`・`Poll, push` のように配信モード名だけを書く形に変わった
3. 表の後の注記が、配信モードを書いた Events のセルは「そのモードだけに対応する」ことを示す、という書き方に改められた
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**対応表が用途別の 4 つの表に分かれた**](#1-対応表が用途別の-4-つの表に分かれた):  
  Extension Support Matrix の Support matrix の表が、Host applications（13 クライアント）・Developer tools（4）・Frameworks and SDKs（3）・Platforms and gateways（1）の 4 つの小見出しの表に分かれた。各小見出しの下に 1 文の説明が付き、列見出しの `OAuth Client Credentials` は `Client Credentials` に縮められた。クライアントの数（21）は変わっていない。
2. [**Events の列が配信モード名だけを書く形になった**](#2-events-の列が配信モード名だけを書く形になった):  
  Events の列のセルから `Partial` の語が外れ、ChatGPT・Hermes Agent・OpenClaw・Eve は `Webhook`、OpenCode は `Push`、fast-agent は `Poll, push` になった。リンク先はいずれも変わっていない。
3. [**Events の注記が「書かれたモードだけに対応」という説明に改められた**](#3-events-の注記が書かれたモードだけに対応という説明に改められた):  
  表の後の注記の 1 文目が、「Partial と付いた Events は対応する配信モードを示す」から「配信モードを書いた Events のセルは、poll・push・webhook のうちそのモードだけに対応することを示す」に書き換えられた。
<!-- light:highlight-list:end -->

## 1. 対応表が用途別の 4 つの表に分かれた

今回の対象期間の取り込みは 2026年12月03日の実行分の 1 回で、MCP の入力ファイルのうち差分があったのは本文 `llms-full.txt` だけでした（追加 37 行・削除 12 行）。総行数は 47,995 行から 48,020 行になり、収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。変更のあったページは Extension Support Matrix の 1 件だけで（67 行から 92 行。行数はページのタイトルの行（`# `）から次のページの直前までを数えたもの）、変更は計 49 行と 50 行未満なので、軽微な更新に当たります。

| 変更 | 追加 | 削除 | 該当 |
|---|---|---|---|
| 4 つの小見出し・説明文と、2 つめ以降の表の列見出し・区切り行（空行を含む） | 25 | 0 | このハイライト |
| 1 つめの表の列見出し（`OAuth Client Credentials` → `Client Credentials`） | 1 | 1 | このハイライト |
| セルの内容は変わらず、別の表へ移った行（Postman・MCPJam・Archestra.AI）と、位置が変わった行（Glean） | 4 | 4 | このハイライト |
| Events のセルの表記が変わった行（ChatGPT・fast-agent・OpenCode・Eve・Hermes Agent・OpenClaw） | 6 | 6 | ハイライト 2 |
| 表の後の注記（Events の意味） | 1 | 1 | ハイライト 3 |
| 計 | 37 | 12 | |

これまで 21 のクライアントを 1 つにまとめていた Support matrix の表が、次の 4 つの小見出し（`###`）の表に分かれました。各小見出しの下には 1 文の説明が付いています。

| 小見出し | 説明文（原文） | クライアント |
|---|---|---|
| Host applications | Apps where people use MCP servers directly, such as chat assistants, IDEs and coding agents. | Claude (web)、Claude Desktop、Claude Code、VS Code GitHub Copilot、Microsoft 365 Copilot、Goose、ChatGPT、Cursor、Kiro Crew、Glean、OpenCode、Hermes Agent、OpenClaw（13） |
| Developer tools | Tools for building, testing and debugging MCP servers. | Postman、MCPJam、MCP Inspector、mcpc MCP CLI（4） |
| Frameworks and SDKs | Libraries for building your own MCP client or agent. | fast-agent、mcp-use、Eve（3） |
| Platforms and gateways | Platforms that manage or route connections between MCP clients and servers. | Archestra.AI（1） |

クライアントの追加・削除はなく、4 つの表を合わせると前回と同じ 21 件です。どの表でも、クライアントの並びは分割前の表の順序のままです。

4 つの表の列（MCP Apps・Client Credentials・Enterprise Auth・Skills・Tasks・Events）はそろっていて、列見出しの `OAuth Client Credentials` は `Client Credentials` に縮められました（リンク先 `/extensions/auth/oauth-client-credentials` は同じです）。ページ前半の Extension overview の表では、拡張の名前は `OAuth Client Credentials` のままです。

なお、2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されていません。そのため、空のセルが非対応を意味するとは限りません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 2. Events の列が配信モード名だけを書く形になった

Events の列で、前回 `Partial (…)` と書かれていた 6 つのセルが、括弧の中の配信モード名だけを書く形に変わりました。リンク先はいずれも変わっていません。

| クライアント | 旧 | 新 | 属する表 |
|---|---|---|---|
| ChatGPT | `Partial (webhook)` | `Webhook` | Host applications |
| OpenCode | `Partial (push)` | `Push` | Host applications |
| Hermes Agent | `Partial (webhook)` | `Webhook` | Host applications |
| OpenClaw | `Partial (webhook)` | `Webhook` | Host applications |
| fast-agent | `Partial (poll, push)` | `Poll, push` | Frameworks and SDKs |
| Eve | `Partial (webhook)` | `Webhook` | Frameworks and SDKs |

これで Events の列から `Partial` の語はなくなりました。一方、Skills の列（ChatGPT・fast-agent・MCP Inspector）と MCP Apps の列（MCP Inspector）の `Partial` はそのままです。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 3. Events の注記が「書かれたモードだけに対応」という説明に改められた

ハイライト 2 の表記の変更に合わせて、表の後の 1 つめの注記の 1 文目が次のように書き換えられました。

| | 原文 |
|---|---|
| 旧 | Events support marked **Partial** names the delivery modes the client supports out of poll, push and webhook. |
| 新 | An Events entry that names delivery modes means the client supports only those modes out of poll, push and webhook. |

前回の注記は「Partial と付いた Events の対応は、poll・push・webhook のうちクライアントが対応する配信モードを示す」という説明でしたが、新しい注記は「配信モードを書いた Events のセルは、poll・push・webhook のうちそのモードだけにクライアントが対応することを意味する」となり、書かれていないモードには対応しないことが明示されました。2 文目（チェックの付いたクライアントは 3 つすべてに対応する）と 3 文目（多くの実装は SEP-3415 が Final になる前のもので、ドラフトの仕様に沿っている）、2 つめの注記（認可の拡張の対応状況）は変わっていません。Adding extension support to your client の節にも差分はありません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更は Extension Support Matrix の 1 ページで計 49 行（追加 37 行・削除 12 行）にとどまり、軽微な更新に当たります（ハイライト 1 参照）。
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 1 ページ（Extension Support Matrix）に次の変更がありました。

**機能改善**

- Support matrix の表を、Host applications・Developer tools・Frameworks and SDKs・Platforms and gateways の 4 つの小見出しの表に分け、各小見出しに 1 文の説明を追加（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- Events の列のセルを、`Partial (…)` から `Webhook`・`Push`・`Poll, push` のように配信モード名だけを書く形に変更（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 表の後の注記を、配信モードを書いた Events のセルはそのモードだけに対応することを示す、という説明に書き換え（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

**その他**

- 表の列見出しの `OAuth Client Credentials` を `Client Credentials` に短縮（リンク先は同じ。詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-01.md](./archives/latest/2026-12-01.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-01.md](./archives/latest-detail/2026-12-01.md)

<!--
base_commit: 702e489cc649cb000ce9355e9f5015c983722355
head_commit: a1dc6b09cf265066de9db2b95192b79f3a9be646
generated_at_full: 2026-12-03T15:17:03+09:00
-->
