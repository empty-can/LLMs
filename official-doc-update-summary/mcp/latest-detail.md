---
対象期間: 2026年12月08日 〜 2026年12月10日
作成日: 2026-12-10
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 2 回（2026年12月10日・11日の実行分）で、MCP の入力ファイルに差分が出たのは 12月11日の実行分の本文 `llms-full.txt` だけでした。変更は Extension Support Matrix の表の 1 行が書き換わったのみで、索引 `llms.txt` は変わっていません。

主要なものを以下に挙げます。

1. Host applications の表の「Kiro Crew」の行が「Kiro」に変わり、空だった MCP Apps の列に Partial が入った
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Kiro Crew の行が Kiro に変わり、MCP Apps が Partial になった**](#1-kiro-crew-の行が-kiro-に変わりmcp-apps-が-partial-になった):  
  Support matrix の Host applications の表で、クライアント名が Kiro Crew から Kiro に、リンク先が `https://kiro.dev/crew/` から `https://kiro.dev/` に変わった。あわせて、空だった MCP Apps の列に Partial が入り、KiroCrew リポジトリの文書へのリンクが付いた。クライアントの数は変わっていない。
<!-- light:highlight-list:end -->

## 1. Kiro Crew の行が Kiro に変わり、MCP Apps が Partial になった

今回の対象期間の取り込みは 2026年12月10日・11日の実行分の 2 回で、MCP の入力ファイルに差分が出たのは 12月11日の実行分だけでした。差分があったのは本文 `llms-full.txt` で、追加 1 行・削除 1 行（1 行の書き換え）です。総行数（48,055 行）と収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。

変わったのは、Extension Support Matrix の Support matrix にある Host applications（チャットアシスタント・IDE・コーディングエージェントなど、人が MCP サーバーを直接使うアプリ）の表の 1 行です。行の位置は Cursor と Glean の間のままです。

| 項目 | 変更前 | 変更後 |
|---|---|---|
| クライアント名 | Kiro Crew | Kiro |
| リンク先 | `https://kiro.dev/crew/` | `https://kiro.dev/` |
| MCP Apps の列 | 空 | Partial（[KiroCrew リポジトリの `mcp-apps.md`](https://github.com/kirodotdev/KiroCrew/blob/main/src/kiro_crew/docs/mcp-apps.md) へのリンク） |
| ほかの 5 列 | 空 | 空 |

名前を変えた理由は、ページには書かれていません。クライアント名とそのリンク先は Kiro になりましたが、Partial の根拠として示されているリンク先は KiroCrew リポジトリの文書です。

これで、MCP Apps の列に記入があるクライアントは、Cherry Studio と MCP Inspector に Kiro が加わって 3 つになりました（いずれも Partial）。クライアントの数は、Host applications の表が 16、4 つの表の合計が 29 のままです。ほかの行、表の後の注記、Adding extension support to your client の節は変わっていません。

なお、2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されていません。そのため、セルが空でも非対応を意味するとは限らず、変更前の Kiro Crew の行が MCP Apps に非対応とされていたかどうかは、`llms-full.txt` からは分かりません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#host-applications)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更のあった Extension Support Matrix も 1 行の書き換えのみで、軽微な更新に当たります（ハイライト 1 参照）。
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 1 ページ（Extension Support Matrix）に次の変更がありました。

**機能改善**

- Support matrix の Host applications の表で、Kiro Crew の行を Kiro に変更し、MCP Apps の列に Partial を記入（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#host-applications)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-08.md](./archives/latest/2026-12-08.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-08.md](./archives/latest-detail/2026-12-08.md)

<!--
base_commit: 4ae1bf0186dcc0705c9338fe1f74fa892a9e1925
head_commit: ebb99d1c259eeb6e7b40dcd7b237a24c36ddf1ee
generated_at_full: 2026-12-11T15:15:14+09:00
-->
