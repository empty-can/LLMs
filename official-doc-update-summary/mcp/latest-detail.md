---
対象期間: 2026年12月16日 〜 2026年12月18日
作成日: 2026-12-18
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 2 回（2026年12月18日・19日の実行分）で、MCP の入力ファイルに差分が出たのは 12月19日の実行分の本文 `llms-full.txt` だけでした（追加 15 行・削除 4 行、索引 `llms.txt` は変更なし）。差分のあった 3 ページはいずれも軽微な更新で、変更の大半は Extension Support Matrix の Frameworks and SDKs の表です。

主要なものを以下に挙げます。

1. Extension Support Matrix の Frameworks and SDKs の表に、公式の MCP SDK 10 個（TypeScript〜Kotlin）と Strands Agents の行が加わり、この表の行は 6 から 17 になった
2. 同じ表で、mcp-use の Events の列に「Poll, webhook」が入り、fast-agent の Skills の列から Partial が消えた
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Frameworks and SDKs の表に公式 SDK 10 個と Strands Agents の行が加わった**](#1-frameworks-and-sdks-の表に公式-sdk-10-個と-strands-agents-の行が加わった):  
  Support matrix の Frameworks and SDKs（自前の MCP クライアントやエージェントを作るためのライブラリ）の表の先頭に、公式の MCP SDK 10 個の行が SDKs のページと同じ順で加わり、末尾に Strands Agents の行が加わった。`llms-full.txt` で文字の記入があるのは、TypeScript SDK の MCP Apps（Via ext-apps）、Go SDK の Client Credentials（Partial）、Swift SDK の MCP Apps（Partial）、Strands Agents の Client Credentials（Partial）の 4 つ。
2. [**mcp-use の Events に Poll と webhook が入り、fast-agent の Skills から Partial が消えた**](#2-mcp-use-の-events-に-poll-と-webhook-が入りfast-agent-の-skills-から-partial-が消えた):  
  同じ表の既存の 2 行が書き換わった。mcp-use の Events の列は空欄から「Poll, webhook」になり、fast-agent の Skills の列にあった Partial が消えて、`llms-full.txt` の上では空欄になった。公開中のページでは fast-agent の Skills の列にチェックマークがあり、Partial から対応への書き換えとみられる。
<!-- light:highlight-list:end -->

## 1. Frameworks and SDKs の表に公式 SDK 10 個と Strands Agents の行が加わった

今回の対象期間の取り込みは 2026年12月18日・19日の実行分の 2 回で、MCP の入力ファイルに差分が出たのは 12月19日の実行分だけでした。差分があったのは本文 `llms-full.txt` で（追加 15 行・削除 4 行）、総行数は 48,302 行から 48,313 行になりました。収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。差分のあったページは次の 3 件で、いずれも追加・削除の合計が 50 行未満の軽微な更新です。

| ページ | 行数 | 追加 | 削除 | 扱い |
|---|---|---|---|---|
| Extension Support Matrix | 100 → 111 | 13 | 2 | 軽微な更新（ハイライト 1・2） |
| Build an MCP client | 2,927 → 2,927 | 1 | 1 | 軽微な更新 |
| Build an MCP server | 3,074 → 3,074 | 1 | 1 | 軽微な更新 |

行数は、ページのタイトルの行（`# `）から次のページの直前までを数えたものです。3 ページの追加・削除の合計は、`llms-full.txt` 全体の差分（追加 15 行・削除 4 行）と一致します。

Extension Support Matrix の Support matrix には、Host applications・Developer tools・Frameworks and SDKs・Platforms and gateways の 4 つの表があります。今回変わったのは Frameworks and SDKs（自前の MCP クライアントやエージェントを作るためのライブラリ）の表だけです。追加された 13 行のうち 11 行が新しい行で、残りの 2 行は既存の行の書き換えです（ハイライト 2）。削除された 2 行は、書き換えられた fast-agent と mcp-use の元の行です。

表の先頭に、公式の MCP SDK 10 個の行が加わりました。並びは SDKs のページの Available SDKs の表と同じで（Tier 1 の TypeScript・Python・C#・Go・Rust・Ruby・Swift、Tier 2 の Java、Tier 3 の PHP・Kotlin）、名前はそれぞれの GitHub のリポジトリ（`modelcontextprotocol/typescript-sdk` など）にリンクしています。表の末尾には、Microsoft Agent Framework の次に Strands Agents の行（リポジトリ `strands-agents/harness-sdk`）が加わりました。

新しい 11 行のうち、`llms-full.txt` で文字の記入があるのは次の 4 つです。

| 行 | 列 | 記入 | リンク先 |
|---|---|---|---|
| MCP TypeScript SDK | MCP Apps | Via ext-apps | `modelcontextprotocol/ext-apps` の v2.2.0 の `src/app-bridge.ts` |
| MCP Go SDK | Client Credentials | Partial | `modelcontextprotocol/go-sdk` の v1.9.1 の `auth/extauth/client_credentials.go` |
| MCP Swift SDK | MCP Apps | Partial | `modelcontextprotocol/swift-sdk` の 1.0.0 の `design/apps.md` |
| Strands Agents | Client Credentials | Partial | `strands-agents/harness-sdk` の main の `strands-py/src/strands/tools/mcp/mcp_types.py` |

ほかの 7 つの SDK（Python・C#・Rust・Ruby・Java・PHP・Kotlin）の行と、上の 4 行のほかの列は、`llms-full.txt` の上では空欄です。

これで、Frameworks and SDKs の表の行は 6 から 17 に、4 つの表の合計は 29 から 40 になりました。4 つの表全体で文字の記入がある件数は、MCP Apps の列が 2 から 4（Kiro・Cherry Studio に TypeScript SDK と Swift SDK が加わった）、Client Credentials の列が 0 から 2（Go SDK と Strands Agents）になっています。

**チェックマークについて。** 2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されていません。そのため、新しい行の空欄も非対応を意味するとは限りません。2026年12月19日に取得した公開中のページでは、新しい行のチェックマークは次のとおりでした（文字の記入がある列は除く）。

| 行 | 公開中のページでチェックマークがある列 |
|---|---|
| MCP TypeScript SDK | Client Credentials・Enterprise Auth・Skills・Tasks・Events |
| MCP Python SDK | Client Credentials・Enterprise Auth・Skills |
| MCP C# SDK | Enterprise Auth・Skills・Tasks |
| MCP Go SDK | Enterprise Auth |
| MCP Rust SDK | Client Credentials・Enterprise Auth・Skills・Tasks |
| MCP Ruby SDK | Client Credentials・Enterprise Auth・Skills・Tasks |
| MCP Swift SDK | Client Credentials・Enterprise Auth・Skills・Tasks |
| MCP Java SDK | なし |
| MCP PHP SDK | Client Credentials・Enterprise Auth |
| MCP Kotlin SDK | なし |
| Strands Agents | Tasks |

表の説明文、表の後の 2 つの注記、ほかの 3 つの表、Adding extension support to your client の節は変わっていません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)

## 2. mcp-use の Events に Poll と webhook が入り、fast-agent の Skills から Partial が消えた

Frameworks and SDKs の表の既存の 2 行が書き換わりました。fast-agent・mcp-use の並びは変わらず、新しい公式 SDK の行の後に続きます。

| 行 | 列 | 変更前 | 変更後 |
|---|---|---|---|
| mcp-use | Events | 空欄 | Poll, webhook（[`mcp-use/mcp-use` の pull request #3211](https://github.com/mcp-use/mcp-use/pull/3211) へのリンク） |
| fast-agent | Skills | Partial（`evalstate/fast-agent` の `docs/docs/mcp/skills-over-mcp.md` へのリンク） | 空欄 |

fast-agent の Events の列（Poll, push）と、2 つの行のほかの列は変わっていません。

**mcp-use の Events。** 表の後の注記（今回は変わっていない）によれば、Events の列に配信方式の名前を挙げた記入は、poll・push・webhook のうちその方式にだけ対応することを表し、チェックマークは 3 つすべてへの対応を表します。mcp-use の記入は、poll と webhook の 2 つに対応し、push には対応しない、という意味になります。これで Events の列に文字の記入があるクライアントは 7 から 8 になりました。

**fast-agent の Skills。** `llms-full.txt` の上では Partial が消えて空欄になっただけで、対応になったのか記載が外れたのかは `llms-full.txt` からは分かりません。2026年12月19日に取得した公開中のページでは、fast-agent の行の Skills の列にチェックマークがあり、Partial から対応への書き換えとみられます。これで Skills の列に文字の記入（いずれも Partial）があるクライアントは、ChatGPT・Cherry Studio・Microsoft Agent Framework の 3 つになりました。

なお、公開中のページでは、mcp-use の行の MCP Apps と Skills の列、fast-agent の行の Tasks の列にもチェックマークがありますが、これらが今回付いたものかどうかは `llms-full.txt` からは分かりません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。最も変更の多かった Extension Support Matrix も追加 13 行・削除 2 行で、軽微な更新に当たります（ハイライト 1・2 参照）。
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 3 ページに次の変更がありました。

**機能改善**

- Extension Support Matrix の Frameworks and SDKs の表に、公式の MCP SDK 10 個と Strands Agents の行が加わった（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)
- 同じ表で、mcp-use の Events の列に「Poll, webhook」が入り、fast-agent の Skills の列から Partial が消えた（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)

**その他**

- Build an MCP client の Python のタブの System Requirements で、「You must use the Python MCP SDK 2.0.0 or higher」の「Python MCP SDK」が GitHub のリポジトリ `modelcontextprotocol/python-sdk` へのリンクになり、SDK のドキュメントサイト（`https://py.sdk.modelcontextprotocol.io/`）へのリンク「see the SDK documentation」が括弧書きで加わった。2.0.0 以上という要件は変わっていない — [Build an MCP client](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#system-requirements)
- Build an MCP server の Python のタブの System requirements にも、同じ 2 つのリンクが加わった（要件は変わっていない） — [Build an MCP server](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#system-requirements)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-16.md](./archives/latest/2026-12-16.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-16.md](./archives/latest-detail/2026-12-16.md)

<!--
base_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
head_commit: 961b0041e68ebfd4c1019a7ec6885b62dcacfdb9
generated_at_full: 2026-12-19T15:33:06+09:00
-->
