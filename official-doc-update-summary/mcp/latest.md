---
対象期間: 2026年12月27日 〜 2026年12月28日
作成日: 2026-12-28
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 1 回で、変わったのはチュートリアルの 2 ページです（大幅な更新 1 ページ、軽微な更新 1 ページ。新規ページはありません）。本文 `llms-full.txt` の差分は追加 3,114 行・削除 2,987 行ですが、大半は言語のタブの並べ替えによるもので、内容が変わったのは Build an MCP server の Ruby のタブだけです（追加 182 行・削除 55 行）。

主要なものを以下に挙げます。

1. Build an MCP server の Ruby のサンプルが、出力スキーマに沿った構造化データとテキストの両方を返し、失敗をエラーの結果として返す形に書き直された
2. Build an MCP client と Build an MCP server で、Java と Kotlin のタブが末尾に移り、言語ごとの節へのリンクの一部が別の言語の節を指すようになった
```

## ハイライト

1. [**Build an MCP server の Ruby のサンプルが書き直された**](./latest-detail.md#1-build-an-mcp-server-の-ruby-のサンプルが書き直された):  
  天気サーバーの 2 つのツールに出力スキーマと注釈（annotations）が付き、テキストと構造化データの両方を返すようになった。データを取得できないときは、例外を投げる代わりにエラーの結果を返す。前提は Ruby 3.4 以上・Ruby MCP SDK 1.6.0 以上に。
2. [**チュートリアルの Java と Kotlin のタブが末尾に移った**](./latest-detail.md#2-チュートリアルの-java-と-kotlin-のタブが末尾に移った):  
  Build an MCP client と Build an MCP server の両方で、TypeScript の次にあった 2 つのタブが最後に移った。タブの中身は変わっていないが、言語ごとの節のアンカーの番号がずれた。

## 新規追加されたページ

*(新規追加されたページはありません)*

## 大幅に更新されたページ

- [**Build an MCP server**](./latest-detail.md#1-build-an-mcp-server) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#implementing-tool-execution-3)):  
  Ruby のタブを、出力スキーマと注釈を付けて構造化データも返す形に書き直した（追加 182 行・削除 55 行。詳細はハイライト 1 参照）。Java と Kotlin のタブは末尾に移動（詳細はハイライト 2 参照）。

## 軽微な更新

既存の 1 ページに次の変更がありました。

**その他**

- Build an MCP client で、Java と Kotlin のタブを末尾に移動。タブの中身に変更はなく、行数も 3,179 行のまま（詳細はハイライト 2 参照） — [Build an MCP client](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client)

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-27.md](./archives/latest/2026-12-27.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-27.md](./archives/latest-detail/2026-12-27.md)

<!--
base_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
head_commit: fcd0887a2eeb8aff71035528e8024d8e237406ac
generated_at_full: 2026-12-29T15:25:33+09:00
-->
