---
対象期間: 2026年12月03日 〜 2026年12月08日
作成日: 2026-12-08
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 5 回（2026年12月05日〜09日の実行分）で、MCP の入力ファイルに差分が出たのは 12月09日の実行分の本文 `llms-full.txt` だけでした。変更は Extension Support Matrix の 1 ページに 7 行が加わったのみで、索引 `llms.txt` は変わっていません。Support matrix の 3 つの表にクライアントが計 7 つ加わり、4 つの表の合計は 22 から 29 になりました。

主要なものを以下に挙げます。

1. Host applications の表に Paperclip・Cherry Studio・Docker Agent が加わり、Cherry Studio は MCP Apps と Skills が Partial、Docker Agent は Events が Push になった
2. Frameworks and SDKs の表に Mastra・FastMCP・Microsoft Agent Framework が加わり、Microsoft Agent Framework は Skills と Tasks が Partial になった（Tasks 列に記入があるのはこの行だけ）
3. Platforms and gateways の表に ToolHive が加わった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Host applications の表に 3 つのクライアントが加わった**](#1-host-applications-の表に-3-つのクライアントが加わった):  
  Support matrix の Host applications の表で、OpenClaw の次に Paperclip・Cherry Studio・Docker Agent の 3 行が加わり、この表のクライアントは 13 から 16 になった。Cherry Studio は MCP Apps と Skills の列が Partial、Docker Agent は Events の列が Push で、Paperclip の行のセルはすべて空。
2. [**Frameworks and SDKs の表に 3 つのクライアントが加わった**](#2-frameworks-and-sdks-の表に-3-つのクライアントが加わった):  
  Frameworks and SDKs の表で、Eve の次に Mastra・FastMCP・Microsoft Agent Framework の 3 行が加わり、この表のクライアントは 3 から 6 になった。Microsoft Agent Framework は Skills と Tasks の列が Partial で、4 つの表を通じて Tasks の列に記入があるのはこの行だけ。Mastra と FastMCP の行のセルはすべて空。
3. [**Platforms and gateways の表に ToolHive が加わった**](#3-platforms-and-gateways-の表に-toolhive-が加わった):  
  Platforms and gateways の表で、agentgateway の次に ToolHive の行が加わり、この表のクライアントは 2 から 3 に、4 つの表の合計は 22 から 29 になった。ToolHive の行のセルはすべて空。
<!-- light:highlight-list:end -->

## 1. Host applications の表に 3 つのクライアントが加わった

今回の対象期間の取り込みは 2026年12月05日〜09日の実行分の 5 回で、MCP の入力ファイルに差分が出たのは 12月09日の実行分だけでした。差分があったのは本文 `llms-full.txt` で、追加 7 行・削除 0 行です。総行数は 48,048 行から 48,055 行になり、収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。変更のあったページは次の 1 件で、変更は 50 行未満なので軽微な更新に当たります（行数はページのタイトルの行（`# `）から次のページの直前までを数えたもの）。

| ページ | 行数 | 追加 | 削除 | 該当 |
|---|---|---|---|---|
| Extension Support Matrix | 93 行 → 100 行 | 7 | 0 | ハイライト 1〜3 |

7 行はすべて Support matrix のクライアントの表への行の追加で、ページ冒頭の説明・Extension overview の表・列見出し・表の後の注記・Adding extension support to your client の節は変わっていません。各表の新しい行は、どれも表の末尾に加わっています。

Host applications（チャットアシスタント・IDE・コーディングエージェントなど、人が MCP サーバーを直接使うアプリ）の表には、OpenClaw の次に次の 3 行が加わりました。この表のクライアントは 13 から 16 になりました。

| クライアント | 記入のある列 |
|---|---|
| [Paperclip](https://paperclip.ing) | なし（6 列ともセルが空） |
| [Cherry Studio](https://cherryai.com) | MCP Apps: Partial（[v2.2.5 のリリース](https://github.com/CherryHQ/cherry-studio/releases/tag/v2.2.5)へのリンク）、Skills: Partial（[プルリクエスト #22382](https://github.com/CherryHQ/cherry-studio/pull/22382) へのリンク） |
| [Docker Agent](https://github.com/docker/docker-agent) | Events: Push（[docker-agent のドキュメントの experimental-mcp-events の節](https://github.com/docker/docker-agent/blob/main/docs/configuration/tools/index.md#experimental-mcp-events)へのリンク） |

これで、MCP Apps の列に記入があるクライアントは MCP Inspector と Cherry Studio の 2 つになりました。Events の列で配信方式が書かれているクライアントは、ChatGPT・OpenCode・Hermes Agent・OpenClaw・fast-agent・Eve に Docker Agent が加わって 7 つです。表の後の注記にあるとおり、Events の列に配信方式（poll・push・webhook）が書かれているクライアントは、そのうちの書かれた方式だけに対応しています。

なお、2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されていません。そのため、セルが空でも非対応を意味するとは限りません（以下のハイライトでも同じ）。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#host-applications)

## 2. Frameworks and SDKs の表に 3 つのクライアントが加わった

Frameworks and SDKs（自前の MCP クライアントやエージェントを作るためのライブラリ）の表には、Eve の次に次の 3 行が加わりました。この表のクライアントは 3 から 6 になりました。

| クライアント | 記入のある列 |
|---|---|
| [Mastra](https://mastra.ai/) | なし（6 列ともセルが空） |
| [FastMCP](https://gofastmcp.com/) | なし（6 列ともセルが空） |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Skills: Partial（[プルリクエスト #10275](https://github.com/microsoft/agent-framework/pull/10275) へのリンク）、Tasks: Partial（.NET のサンプル [Agent_MCP_LongRunningTask_Client](https://github.com/microsoft/agent-framework/tree/main/dotnet/samples/02-agents/ModelContextProtocol/Agent_MCP_LongRunningTask_Client) へのリンク） |

前回の断面では、4 つの表のどの行も Tasks の列が空でした。今回、Microsoft Agent Framework の行で Tasks の列に初めて記入が入り、Tasks の列に記入があるのはこの 1 行だけです。Skills の列に記入があるクライアントは、ChatGPT・MCP Inspector・fast-agent に Cherry Studio と Microsoft Agent Framework が加わって 5 つになりました（いずれも Partial）。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)

## 3. Platforms and gateways の表に ToolHive が加わった

Platforms and gateways（MCP クライアントとサーバーの間の接続を管理・中継するプラットフォーム）の表には、agentgateway の次に [ToolHive](https://github.com/stacklok/toolhive) の行が加わりました。ToolHive の行は 6 つの列のセルがすべて空です。この表のクライアントは 2 から 3 になりました。前回のサマリで agentgateway が加わったのに続き、この表への追加は 2 回続いています。

Developer tools の表（4 つ）は変わっておらず、4 つの表の合計は 22 から 29 になりました（Host applications 16・Developer tools 4・Frameworks and SDKs 6・Platforms and gateways 3）。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#platforms-and-gateways)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更のあった Extension Support Matrix も追加 7 行のみで、軽微な更新に当たります（ハイライト 1〜3 参照）。
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 1 ページ（Extension Support Matrix）に次の変更がありました。

**機能改善**

- Support matrix の Host applications の表に Paperclip・Cherry Studio・Docker Agent の行を追加（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#host-applications)
- Support matrix の Frameworks and SDKs の表に Mastra・FastMCP・Microsoft Agent Framework の行を追加（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)
- Support matrix の Platforms and gateways の表に ToolHive の行を追加し、4 つの表の合計は 29 になった（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#platforms-and-gateways)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-03.md](./archives/latest/2026-12-03.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-03.md](./archives/latest-detail/2026-12-03.md)

<!--
base_commit: 01cca93b9814f8c517ac6b36da9437d1b1e2ee64
head_commit: 4ae1bf0186dcc0705c9338fe1f74fa892a9e1925
generated_at_full: 2026-12-09T15:14:46+09:00
-->
