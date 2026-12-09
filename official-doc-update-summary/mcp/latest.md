---
対象期間: 2026年12月03日 〜 2026年12月08日
作成日: 2026-12-08
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 5 回（2026年12月05日〜09日の実行分）で、MCP の入力ファイルに差分が出たのは 12月09日の実行分の本文 `llms-full.txt` だけでした。変更は Extension Support Matrix の 1 ページに 7 行が加わったのみで、索引 `llms.txt` は変わっていません。Support matrix の 3 つの表にクライアントが計 7 つ加わり、4 つの表の合計は 22 から 29 になりました。

主要なものを以下に挙げます。

1. Host applications の表に Paperclip・Cherry Studio・Docker Agent が加わり、Cherry Studio は MCP Apps と Skills が Partial、Docker Agent は Events が Push になった
2. Frameworks and SDKs の表に Mastra・FastMCP・Microsoft Agent Framework が加わり、Microsoft Agent Framework は Skills と Tasks が Partial になった（Tasks 列に記入があるのはこの行だけ）
3. Platforms and gateways の表に ToolHive が加わった
```

## ハイライト

1. [**Host applications の表に 3 つのクライアントが加わった**](./latest-detail.md#1-host-applications-の表に-3-つのクライアントが加わった):  
  Support matrix の Host applications の表で、OpenClaw の次に Paperclip・Cherry Studio・Docker Agent の 3 行が加わり、この表のクライアントは 13 から 16 になった。Cherry Studio は MCP Apps と Skills の列が Partial、Docker Agent は Events の列が Push で、Paperclip の行のセルはすべて空。
2. [**Frameworks and SDKs の表に 3 つのクライアントが加わった**](./latest-detail.md#2-frameworks-and-sdks-の表に-3-つのクライアントが加わった):  
  Frameworks and SDKs の表で、Eve の次に Mastra・FastMCP・Microsoft Agent Framework の 3 行が加わり、この表のクライアントは 3 から 6 になった。Microsoft Agent Framework は Skills と Tasks の列が Partial で、4 つの表を通じて Tasks の列に記入があるのはこの行だけ。Mastra と FastMCP の行のセルはすべて空。
3. [**Platforms and gateways の表に ToolHive が加わった**](./latest-detail.md#3-platforms-and-gateways-の表に-toolhive-が加わった):  
  Platforms and gateways の表で、agentgateway の次に ToolHive の行が加わり、この表のクライアントは 2 から 3 に、4 つの表の合計は 22 から 29 になった。ToolHive の行のセルはすべて空。

## 新規追加されたページ

今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。

## 大幅に更新されたページ

今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更のあった Extension Support Matrix も追加 7 行のみで、軽微な更新に当たります（ハイライト 1〜3 参照）。

## 軽微な更新

今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 1 ページ（Extension Support Matrix）に次の変更がありました。

**機能改善**

- Support matrix の Host applications の表に Paperclip・Cherry Studio・Docker Agent の行を追加（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#host-applications)
- Support matrix の Frameworks and SDKs の表に Mastra・FastMCP・Microsoft Agent Framework の行を追加（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#frameworks-and-sdks)
- Support matrix の Platforms and gateways の表に ToolHive の行を追加し、4 つの表の合計は 29 になった（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#platforms-and-gateways)

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-03.md](./archives/latest/2026-12-03.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-03.md](./archives/latest-detail/2026-12-03.md)

<!--
base_commit: 01cca93b9814f8c517ac6b36da9437d1b1e2ee64
head_commit: 4ae1bf0186dcc0705c9338fe1f74fa892a9e1925
generated_at_full: 2026-12-09T15:14:46+09:00
-->
