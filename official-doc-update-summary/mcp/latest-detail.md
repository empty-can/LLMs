---
対象期間: 2026年12月27日 〜 2026年12月28日
作成日: 2026-12-28
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 1 回で、変わったのはチュートリアルの 2 ページです（大幅な更新 1 ページ、軽微な更新 1 ページ。新規ページはありません）。本文 `llms-full.txt` の差分は追加 3,114 行・削除 2,987 行ですが、大半は言語のタブの並べ替えによるもので、内容が変わったのは Build an MCP server の Ruby のタブだけです（追加 182 行・削除 55 行）。

主要なものを以下に挙げます。

1. Build an MCP server の Ruby のサンプルが、出力スキーマに沿った構造化データとテキストの両方を返し、失敗をエラーの結果として返す形に書き直された
2. Build an MCP client と Build an MCP server で、Java と Kotlin のタブが末尾に移り、言語ごとの節へのリンクの一部が別の言語の節を指すようになった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Build an MCP server の Ruby のサンプルが書き直された**](#1-build-an-mcp-server-の-ruby-のサンプルが書き直された):  
  天気サーバーの 2 つのツールに出力スキーマと注釈（annotations）が付き、テキストと構造化データの両方を返すようになった。データを取得できないときは、例外を投げる代わりにエラーの結果を返す。前提は Ruby 3.4 以上・Ruby MCP SDK 1.6.0 以上に。
2. [**チュートリアルの Java と Kotlin のタブが末尾に移った**](#2-チュートリアルの-java-と-kotlin-のタブが末尾に移った):  
  Build an MCP client と Build an MCP server の両方で、TypeScript の次にあった 2 つのタブが最後に移った。タブの中身は変わっていないが、言語ごとの節のアンカーの番号がずれた。
<!-- light:highlight-list:end -->

## 1. Build an MCP server の Ruby のサンプルが書き直された

Build an MCP server の天気サーバー（`get_alerts` と `get_forecast`）のサンプルが、Ruby のタブで書き直されました（追加 182 行・削除 55 行）。Python と TypeScript のタブは 2026年12月26日版のサマリで取り上げた書き直しで同じ形になっており、Ruby もそれに揃いました。これで、構造化データも返すサンプルは Python・TypeScript・Ruby・Rust の 4 つになりました。

| 項目 | 変更前 | 変更後 |
|---|---|---|
| 前提 | Ruby 2.7 以上 | Ruby 3.4 以上。Ruby MCP SDK（`mcp` の gem）1.6.0 以上も明記 |
| ツールの結果 | テキストだけ | テキストと構造化データ |
| ツールの注釈 | なし | 2 つのツールに共通の `WEATHER_TOOL_ANNOTATIONS` を付ける |
| データの取得の失敗 | HTTP のエラーで例外を投げる | エラーの結果を返す |
| 入力の制約 | 必須の指定だけ | 州コードは 2 文字、緯度は -90 〜 90、経度は -180 〜 180 |
| 座標 | 受け取った値をそのまま URL に入れる | 小数点以下 4 桁に丸める（NWS がそれより細かい座標をリダイレクトするため） |
| サーバーの機能の宣言 | 指定しない | `capabilities: { tools: {} }` でツールだけを宣言 |

**結果を 2 つの形で返す。** `MCP::Tool::Response.new` の最初の引数（`content`）にモデルが読むためのテキストを、`structured_content` に同じデータをツールの出力スキーマに沿った JSON にして渡します。後者はアプリケーションが直接使うためのものです。出力スキーマは、各ツールのクラスの `output_schema` で宣言します。`get_alerts` が一覧をオブジェクトで包むのは、プロトコルの版 `2025-11-25` 以前を使うクライアントが、出力スキーマの最上位にオブジェクトしか受け付けないためです。

**失敗の返し方。** データを取得する `make_nws_request` は、HTTP のエラーや通信の例外が起きると `nil` を返すようになりました。ツールはそれを見て、新しい補助メソッド `error_response` で `error: true` の付いた結果を返すので、モデルは何が起きたかを知ることができます。出力スキーマを宣言したツールは、スキーマに合う構造化データを返さなければなりません（MUST）。エラーの結果はその検証の対象外なので、失敗はテキストだけの普通の結果ではなくエラーにする必要がある、とコードのコメントで説明されています。警報が 1 件も無いときは、エラーではなく空の一覧を返します。

**ツールの注釈。** 読み取り専用で、外部のサービス（NWS の API）からデータを取ることをホストに伝えます。ホストはこれを見て、たとえば呼び出しごとの確認を省けます。gem は 4 つのヒントをすべて送り、既定値（破壊的で、冪等でない）は書き込みをするツール向けなので、サンプルでは 4 つとも明示しています。注釈は保証ではなくヒントなので、ホストは信頼するサーバーの注釈だけを当てにするべきだ、とも書かれています。

**入力の制約とサーバーの機能。** 入力の制約はクライアントから見えるスキーマに含まれ、違反した呼び出しは、コードが動く前に SDK が拒否します。`capabilities` を指定しないと、gem は prompts・resources・logging の機能もあると名乗ります。

- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#implementing-tool-execution-3)
- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#helper-methods)

## 2. チュートリアルの Java と Kotlin のタブが末尾に移った

Build an MCP client と Build an MCP server で、TypeScript の次にあった Java と Kotlin のタブが最後に移りました。

| ページ | 変更前の並び | 変更後の並び |
|---|---|---|
| Build an MCP client | Python・TypeScript・Java・Kotlin・C#・Ruby・Rust | Python・TypeScript・C#・Ruby・Rust・Java・Kotlin |
| Build an MCP server | Python・TypeScript・Java・Kotlin・C#・Ruby・Rust・Go | Python・TypeScript・C#・Ruby・Rust・Go・Java・Kotlin |

`llms-full.txt` を `> [tab]` の行で言語のタブに切り分け、同じ言語どうしを比べると、違いがあるのは Build an MCP server の Ruby のタブだけです。Java と Kotlin のタブも、中身は 1 行も変わっていません。

移動の理由は書かれていません。どちらのページでも、Java と Kotlin のタブの冒頭には、最新の安定版の SDK に合わせてプロトコルの版 `2025-11-25` を使うという注記があります（以前からあるもので、今回の変更ではありません）。

**言語ごとの節へのリンクに注意が要ります。** 同じ見出しがタブごとに繰り返されるため、アンカーには 2 つ目から出現順の番号が付いています。並べ替えでこの番号がずれ、C#・Ruby・Rust・Go・Java・Kotlin の節へのリンクの多くが、別の言語の節を指すようになりました。たとえば Build an MCP server の `#system-requirements-4` は、Kotlin の節から Ruby の節に変わりました。Python と TypeScript の節のアンカーは変わっていません（2026年12月29日に取得した HTML で確認）。

- [Build an MCP client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client)
- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server)

## 新規追加されたページ

<!-- light:new-pages:start -->
*(新規追加されたページはありません)*
<!-- light:new-pages:end -->

索引 `llms.txt` に変更はなく、エントリ数は 367 件のままです。

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Build an MCP server**](#1-build-an-mcp-server) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#implementing-tool-execution-3)):  
  Ruby のタブを、出力スキーマと注釈を付けて構造化データも返す形に書き直した（追加 182 行・削除 55 行。詳細はハイライト 1 参照）。Java と Kotlin のタブは末尾に移動（詳細はハイライト 2 参照）。
<!-- light:updated-pages:end -->

## 1. Build an MCP server

行数は 3,227 行から 3,354 行になりました。内容の変更は Ruby のタブの中だけで、ほかの 7 つの言語のタブと、タブの前後の部分は変わっていません。サンプルの動作の変化はハイライト 1 を参照してください。Ruby のタブのほかの変更は次のとおりです。

| 場所 | 変更 |
|---|---|
| Helper methods | `Net::HTTP.start` に `read_timeout: 30` を追加。`format_alert` は、API の応答ではなく、構造化データ用に整えた値を受け取る形に |
| Implementing tool execution | 1 つだったコードブロックを `get_alerts` と `get_forecast` に分け、出力スキーマ・2 つの形の結果・入力の制約・失敗時の動作の説明を追加 |
| ツールの定義 | `title` を追加。`call` は `class << self` の中に置き、`server_context: nil` を受け取る形に |
| メッセージ | 警報が無いときの文言を「No active alerts for this state.」から、州コードを入れた形に。予報の期間が 1 つも無いときは、エラーの結果で知らせる |

- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#system-requirements-4)
- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#running-the-server-4)

## 軽微な更新

<!-- light:minor-updates:start -->
既存の 1 ページに次の変更がありました。

**その他**

- Build an MCP client で、Java と Kotlin のタブを末尾に移動。タブの中身に変更はなく、行数も 3,179 行のまま（詳細はハイライト 2 参照） — [Build an MCP client](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-27.md](./archives/latest/2026-12-27.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-27.md](./archives/latest-detail/2026-12-27.md)

<!--
base_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
head_commit: fcd0887a2eeb8aff71035528e8024d8e237406ac
generated_at_full: 2026-12-29T15:25:33+09:00
-->
