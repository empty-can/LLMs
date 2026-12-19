---
対象期間: 2026年12月16日 〜 2026年12月18日
作成日: 2026-12-18
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 2 回（2026年12月18日・19日の実行分）で、MCP の入力ファイルに差分が出たのは 12月19日の実行分の本文 `llms-full.txt` だけでした（追加 15 行・削除 4 行、索引 `llms.txt` は変更なし）。差分のあった 3 ページはいずれも軽微な更新で、変更の大半は Extension Support Matrix の Frameworks and SDKs の表です。

主要なものを以下に挙げます。

1. Extension Support Matrix の Frameworks and SDKs の表に、公式の MCP SDK 10 個（TypeScript〜Kotlin）と Strands Agents の行が加わり、この表の行は 6 から 17 になった
2. 同じ表で、mcp-use の Events の列に「Poll, webhook」が入り、fast-agent の Skills の列から Partial が消えた
```

## ハイライト

1. [**Frameworks and SDKs の表に公式 SDK 10 個と Strands Agents の行が加わった**](./latest-detail.md#1-frameworks-and-sdks-の表に公式-sdk-10-個と-strands-agents-の行が加わった):  
  Support matrix の Frameworks and SDKs（自前の MCP クライアントやエージェントを作るためのライブラリ）の表の先頭に、公式の MCP SDK 10 個の行が SDKs のページと同じ順で加わり、末尾に Strands Agents の行が加わった。`llms-full.txt` で文字の記入があるのは、TypeScript SDK の MCP Apps（Via ext-apps）、Go SDK の Client Credentials（Partial）、Swift SDK の MCP Apps（Partial）、Strands Agents の Client Credentials（Partial）の 4 つ。
2. [**mcp-use の Events に Poll と webhook が入り、fast-agent の Skills から Partial が消えた**](./latest-detail.md#2-mcp-use-の-events-に-poll-と-webhook-が入りfast-agent-の-skills-から-partial-が消えた):  
  同じ表の既存の 2 行が書き換わった。mcp-use の Events の列は空欄から「Poll, webhook」になり、fast-agent の Skills の列にあった Partial が消えて、`llms-full.txt` の上では空欄になった。公開中のページでは fast-agent の Skills の列にチェックマークがあり、Partial から対応への書き換えとみられる。

## 新規追加されたページ

今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。

## 大幅に更新されたページ

今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。最も変更の多かった Extension Support Matrix も追加 13 行・削除 2 行で、軽微な更新に当たります（ハイライト 1・2 参照）。

## 軽微な更新

今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 3 ページに次の変更がありました。

**機能改善**

- Extension Support Matrix の Frameworks and SDKs の表に、公式の MCP SDK 10 個と Strands Agents の行が加わった（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)
- 同じ表で、mcp-use の Events の列に「Poll, webhook」が入り、fast-agent の Skills の列から Partial が消えた（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)

**その他**

- Build an MCP client の Python のタブの System Requirements で、「You must use the Python MCP SDK 2.0.0 or higher」の「Python MCP SDK」が GitHub のリポジトリ `modelcontextprotocol/python-sdk` へのリンクになり、SDK のドキュメントサイト（`https://py.sdk.modelcontextprotocol.io/`）へのリンク「see the SDK documentation」が括弧書きで加わった。2.0.0 以上という要件は変わっていない — [Build an MCP client](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#system-requirements)
- Build an MCP server の Python のタブの System requirements にも、同じ 2 つのリンクが加わった（要件は変わっていない） — [Build an MCP server](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#system-requirements)

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-16.md](./archives/latest/2026-12-16.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-16.md](./archives/latest-detail/2026-12-16.md)

<!--
base_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
head_commit: 961b0041e68ebfd4c1019a7ec6885b62dcacfdb9
generated_at_full: 2026-12-19T15:33:06+09:00
-->
