---
対象期間: 2026年12月18日 〜 2026年12月26日
作成日: 2026-12-26
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 8 回（2026年12月20日〜27日の実行分）で、MCP の入力ファイルに差分が出たのは 2026年12月22日・25日・26日・27日の 4 回でした。本文 `llms-full.txt` は追加 800 行・削除 550 行で、新規 1 ページ、大幅な更新 4 ページ、軽微な更新 20 ページです。チュートリアルのサンプルコードの書き直しが変更の大半を占めます。

主要なものを以下に挙げます。

1. Build an MCP server の Python と TypeScript のサンプルが、出力スキーマに沿った構造化データとテキストの両方を返す形に書き直された
2. Build an MCP client の Python のサンプルが `MCPClient` クラスに書き直され、会話の保持、`stop_reason` の確認、任意の起動コマンドに対応した
3. AI Contribution Policy のページが新設され、AI の利用の開示義務と、禁止される使い方がまとめられた
4. Build an MCP App のサーバーのサンプルが、`@modelcontextprotocol/sdk` から `server`・`node`・`express` の新しいパッケージに移った
5. Enterprise-Managed Authorization で、アクセス取り消しの効果が「即時」から「新しい ID-JAG の発行が止まる」に改められ、サーバー側の対応手順も書き直された
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Build an MCP server の Python と TypeScript が構造化データを返す形になった**](#1-build-an-mcp-server-の-python-と-typescript-が構造化データを返す形になった):  
  天気サーバーの 2 つのツールに出力スキーマと注釈（annotations）が付き、モデル向けのテキストと、アプリケーション向けの構造化データの両方を返すようになった。前提は Python 3.11 以上・Python SDK 2.4.0 以上、Node.js 24 以上・TypeScript SDK 2.0.0 以上に。
2. [**Build an MCP client の Python のサンプルが書き直された**](#2-build-an-mcp-client-の-python-のサンプルが書き直された):  
  接続・ツール一覧・会話を `MCPClient` クラスが持つ形になり、続けて質問できるようになった。`stop_reason` を見て途中で切れた返答や拒否を知らせ、サーバーはスクリプトのパスではなく起動コマンドで指定する。
3. [**AI Contribution Policy のページが新設された**](#3-ai-contribution-policy-のページが新設された):  
  MCP プロジェクトへの貢献で AI を使ったときの開示義務と、開示しても禁止される使い方（AI が生成したコメントや返信の投稿など）をまとめたページ。`modelcontextprotocol` の組織の全リポジトリに適用される。
4. [**Build an MCP App のサーバーのサンプルが新しい SDK のパッケージに移った**](#4-build-an-mcp-app-のサーバーのサンプルが新しい-sdk-のパッケージに移った):  
  `@modelcontextprotocol/sdk` に代えて `@modelcontextprotocol/server`・`node`・`express` を使い、サーバーをリクエストごとに作り、`Origin` を検証する形になった。
5. [**Enterprise-Managed Authorization の取り消しの説明と対応手順が改められた**](#5-enterprise-managed-authorization-の取り消しの説明と対応手順が改められた):  
  IdP でアクセスを取り消しても、発行済みのアクセストークンは期限切れか失効まで有効だと明記された。認可サーバーのメタデータで対応を示す手順も加わった。
<!-- light:highlight-list:end -->

## 1. Build an MCP server の Python と TypeScript が構造化データを返す形になった

Build an MCP server の天気サーバー（`get_alerts` と `get_forecast`）のサンプルが、Python のタブ（追加 168 行・削除 60 行）と TypeScript のタブ（追加 181 行・削除 128 行）で書き直されました。コードの書き直しが取り込まれたのは、Python が 2026年12月25日、TypeScript が 2026年12月27日の実行分です。ほかの言語のタブは変わっていません。

**結果を 2 つの形で返す。** これまではテキストだけを返していました。新しいサンプルでは、次の 2 つを一緒に返します。

| フィールド | 内容 |
|---|---|
| `content` | モデルが読むためのテキスト |
| `structured_content`（Python）・`structuredContent`（TypeScript） | 同じデータを、ツールの出力スキーマに沿った JSON にしたもの。アプリケーションが直接使う |

出力スキーマは、Python では pydantic のモデル `Alerts` と `Forecast` から SDK が作り、TypeScript では zod の `alertsOutputSchema` と `forecastOutputSchema` を `outputSchema` に渡します。TypeScript のタブには、`get_alerts` が一覧をオブジェクトで包む理由として、プロトコルの版 2025-11-25 以前を使うクライアントは出力スキーマの最上位にオブジェクトしか受け付けない、という説明もあります。

**ツールの注釈。** 2 つのツールに、読み取り専用で、外部のサービス（NWS の API）からデータを取ることを示す注釈が付きました。ホストはこれを見て、たとえば呼び出しごとの確認を省けます。注釈は保証ではなくヒントなので、ホストは信頼するサーバーの注釈だけを当てにするべきだ、とも書かれています。

**入力の制約。** 引数の範囲（Python の `ge=-90`、TypeScript の `.min(-90)` など）は入力スキーマに含まれ、違反した呼び出しは、コードが動く前に SDK が拒否すると説明されています。Python では、州コードの長さと緯度・経度の範囲の指定が新たに加わりました。

**そのほかの変更**

| 項目 | Python | TypeScript |
|---|---|---|
| 前提 | Python 3.10 → 3.11 以上、SDK 2.0.0 → 2.4.0 以上 | Node.js 20 → 24 以上。SDK 2.0.0 以上を明記 |
| 失敗の返し方 | `ToolError` を送出（従来どおり） | `isError: true` の結果を組み立てる代わりに `Error` を投げる |
| 座標 | 小数点以下 4 桁に丸める（NWS がそれより細かい座標をリダイレクトするため） | 従来から 4 桁 |
| NWS が返す null | `or` で既定値に置き換える（これまでの `get` の既定値は、キーが無いときしか効かなかった） | `??` で既定値に置き換える（これまでは `\|\|`） |
| 予報の件数 | 5 件（従来どおり） | すべて → 次の 5 件 |
| 予報の本文 | `detailedForecast`（従来どおり） | `shortForecast` → `detailedForecast` |
| サーバーの作成 | `MCPServer("weather", version="1.0.0", subscriptions=False)`。一覧の変更通知を送ると名乗らないための指定 | 関数名を `createServer()` から `buildServer()` に変更 |

- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#implementing-tool-execution)
- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#output-schemas)

## 2. Build an MCP client の Python のサンプルが書き直された

Build an MCP client の Python のタブが書き直されました（追加 251 行・削除 141 行。2026年12月26日の実行分）。前提は Python 3.11 以上（これまでは「最新版の Python」）、Python SDK 2.4.0 以上（これまでは 2.0.0 以上）になりました。

| 項目 | 変更前 | 変更後 |
|---|---|---|
| 構成 | 関数の集まり。`async with Client(...)` で接続を管理 | `MCPClient` クラス。`AsyncExitStack` で接続を保ち、`main` の `finally` から `cleanup` を呼んで閉じる |
| サーバーの指定 | `.py` か `.js` のスクリプトのパス | サーバーを起動するコマンドと引数。stdio のサーバーなら何でもよい |
| 会話 | 質問ごとに新しく始める | `messages` に保持し、続けて質問できる。`clear` で消去 |
| ツールの一覧 | 質問ごとに取得 | 接続時に 1 回だけ取得し、その後の変更は追わない |
| ツールの結果 | テキストだけを渡す | テキスト・対応する形式の画像・テキストのリソースを渡し、それ以外は代わりの文言にする。テキストが無く構造化データがあれば JSON で渡す |
| API キー | 起動時にクライアントを作成 | 初めて使うときに作成。キーが無くても接続とツールの一覧までは動く |

実行方法も変わり、たとえば Python のサーバーなら `uv run client.py uv --directory /path/to/server run server.py` のように起動コマンドを渡します。Troubleshooting の Server Path Issues の節は Server Command Issues に改められ、`uv` のプロジェクトであるサーバーは `uv --directory <folder> run <file>` で動かすと自身の依存関係で動く、という助言が加わりました。

**`stop_reason` の確認。** Claude が止まった理由ごとに処理が分かれました。確認しないと、拒否された返答や途中で切れた返答が空の答えに見えることがある、と説明されています。

| `stop_reason` | クライアントの動作 |
|---|---|
| `tool_use` | ツールを実行してループを続ける（最大 `MAX_TOOL_TURNS` 回） |
| `max_tokens` | 途中までの返答と、不完全であることを表示し、会話には残さない |
| `refusal` | 拒否されたことを知らせ、その質問を会話から取り除く |
| それ以外（通常は `end_turn`） | 返答を完了したものとして扱う |

**ツールの失敗。** ツール自体が失敗すると、`call_tool` は `is_error` の付いた結果を返します。サーバーが拒否した、接続が閉じたなどで呼び出しが成立しなかったときは `MCPError` を送出します。サンプルはどちらも失敗した結果として Claude に返し、Claude がやり直せるようにします。結果がツールの出力スキーマに合わないときは別のエラーになり、質問の処理を終えて利用者に表示します。

**接続時の版の決定。** `Client` に `mode="auto"`（SDK の既定）を指定し、`server/discover` で確かめたうえで、必要なら `2025-11-25` のハンドシェイクに切り替えます。

なお、Java を除く 6 つのタブ（Python・TypeScript・Kotlin・C#・Ruby・Rust）で、API キーの取得先が Anthropic Console（`console.anthropic.com/settings/keys`）から Claude Console（`platform.claude.com/keys/api-keys`）に変わりました。

- [Build an MCP client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#query-processing-logic)

## 3. AI Contribution Policy のページが新設された

MCP プロジェクトへの貢献で AI をどう使ってよいかを定めたページが加わりました（59 行、2026年12月26日の実行分）。これまで Project Policies は GitHub の `AI_POLICY.md` を案内していましたが、このページへのリンクに変わりました。Contributing to MCP の Ground rules のリンク先も同じページになっています。

**開示。** AI の助けを何らかの形で使って貢献する場合は、その事実と使った範囲（文書のコメントだけか、コード生成かなど）を開示しなければなりません。空白や誤字の修正のような些細な変更は不要です。AI を使った貢献には、開示のほかに、変更内容を本人が理解していること、必要な理由を説明できること、可能なら裏付け（テストケースなど）を付けること、何をテストし何に自信が無いかを自分の言葉で書くことが求められます。

**禁止される使い方。** 次の行為は、AI の利用を開示していても禁止です。`modelcontextprotocol` の組織とコミュニティの場からの追放（恒久的なものを含む）につながることがあります。

- 人の手で編集していない、長すぎる AI 生成の issue を立てる（スパムとして扱う）
- コントリビューター向けの Discord サーバーに AI 生成のメッセージを投稿する
- 公開の issue・pull request・discussion に AI 生成のコメントや返信を投稿する
- AI 生成の画像・音声・動画などを投稿する

開示の方針に従っていないとみられる提出物や、提出した本人が変更を明確に理解していない提出物は、閉じられることがあります。メンテナーと信頼された協力者は AI を使って貢献できますが、開示の方針は同じように適用されます。対象は、仕様・SDK・リファレンスサーバー・ツールを含む、`modelcontextprotocol` の組織の全リポジトリです。

変更前の Project Policies は、AI で書いたレビューの返信やコメントも開示の対象に挙げていました。新しいページでは、公開の場への AI 生成のコメントや返信そのものが禁止されています。

- [AI Contribution Policy - MCP Docs](https://modelcontextprotocol.io/community/ai-policy)
- [Project Policies - MCP Docs](https://modelcontextprotocol.io/community/policies#ai-assisted-contributions)

## 4. Build an MCP App のサーバーのサンプルが新しい SDK のパッケージに移った

Build an MCP App の手動セットアップとサーバーの実装が、TypeScript SDK の新しいパッケージに合わせて書き直されました（追加 59 行・削除 59 行、2026年12月26日の実行分）。行数の多くは、登録の処理を関数で包んだことによる字下げの変化です。

| 項目 | 変更前 | 変更後 |
|---|---|---|
| パッケージ | `@modelcontextprotocol/sdk` | `@modelcontextprotocol/server`・`@modelcontextprotocol/node`・`@modelcontextprotocol/express` |
| サーバーの作成 | 起動時に 1 つ作り、全リクエストで共有 | `createServer()` をリクエストごとに呼び、同時のリクエストがサーバーを共有しないようにする |
| HTTP の処理 | `StreamableHTTPServerTransport` をリクエストごとに作って接続 | `createMcpHandler` と `toNodeHandler` で作ったハンドラーに渡す |
| `/mcp` の受け付け | POST のみ | すべてのメソッド（`expressApp.all`） |
| `Origin` の検証 | なし | `originValidation(["localhost", "claude.ai"])` で、ほかのサイトからのブラウザーのリクエストを拒否 |
| ビルド | 環境変数 `INPUT` で HTML を指定 | `vite.config.ts` に `mcp-app.html` を直接書く。`build` は `vite build` だけに |

`ext-apps` のパッケージ（`registerAppTool`・`registerAppResource`）は引き続き使います。

Testing with Claude では、カスタムコネクタに登録する URL の末尾に `/mcp` を付けるよう明記されました。カスタムコネクタを使えるプランは「有料プラン（Pro・Max・Team）」から「すべてのプラン（Free は 1 つまで）」に変わりました。Learn more の仕様書のリンクは、ドラフト版から `2026-01-26` 版になりました。

- [Build an MCP App - MCP Docs](https://modelcontextprotocol.io/extensions/apps/build#server-implementation)

## 5. Enterprise-Managed Authorization の取り消しの説明と対応手順が改められた

企業の IdP でアクセスを一元管理する拡張 Enterprise-Managed Authorization のページで、説明と実装の手順が改められました（追加 9 行・削除 7 行、2026年12月26日の実行分）。

**取り消しの効果。** これまでは、IdP でアクセスを取り消すとすべての MCP クライアントで即座に効く、と書かれていました。新しい説明では、取り消すと IdP がその従業員向けの ID-JAG をどの MCP クライアントにも発行しなくなり、発行済みのアクセストークンは期限が切れるか失効するまで使えます。

**実装の手順。**

| 対象 | 変更 |
|---|---|
| MCP クライアント | ID-JAG を要求する手順から「サーバーが enterprise-managed auth を必要と示したとき」という条件が外れた |
| MCP サーバー | 目的が「必須にする」から「対応する」に。サーバーの認可メタデータで拡張を宣言する手順に代わり、ID-JAG を受け付ける認可サーバーを使う手順になった |
| MCP の認可サーバー | 最初の手順として、メタデータの `authorization_grant_profiles_supported` に `urn:ietf:params:oauth:grant-profile:id-jag` を、`grant_types_supported` に `urn:ietf:params:oauth:grant-type:jwt-bearer` を加えて対応を示す手順が加わった |

- [Enterprise-Managed Authorization - MCP Docs](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization#implementation-guide)

## 新規追加されたページ

<!-- light:new-pages:start -->
- [**AI Contribution Policy**](#1-ai-contribution-policy) ([MCP Docs](https://modelcontextprotocol.io/community/ai-policy)):  
  MCP プロジェクトへの貢献で AI を使ったときの開示の方法と、禁止される使い方をまとめた 59 行のページ（詳細はハイライト 3 参照）。
<!-- light:new-pages:end -->

## 1. AI Contribution Policy

`community/ai-policy` に置かれた 59 行のページです。冒頭の警告と開示の説明・開示の文例に続いて、What we're looking for（貢献に求めること）、What we'll act on（対処の対象と禁止事項）、Scope（適用範囲）の 3 つの節があります。

索引 `llms.txt` では Antitrust Policy の次にエントリが加わり、エントリ数は 366 件から 367 件になりました。本文 `llms-full.txt` の収録ページ数は 165 件から 166 件です（`examples` が 2 回収録されているため、URL としては 164 件から 165 件）。内容はハイライト 3 を参照してください。

- [AI Contribution Policy - MCP Docs](https://modelcontextprotocol.io/community/ai-policy)

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Build an MCP server**](#1-build-an-mcp-server) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#implementing-tool-execution)):  
  Python と TypeScript のタブを、出力スキーマと注釈を付けて構造化データも返す形に書き直し、Claude for Desktop での確認手順を短くした（追加 352 行・削除 199 行。詳細はハイライト 1 参照）。
- [**Build an MCP client**](#2-build-an-mcp-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#query-processing-logic)):  
  Python のタブを `MCPClient` クラスに書き直し、6 つのタブで API キーの取得先を Claude Console に変更した（追加 256 行・削除 146 行。詳細はハイライト 2 参照）。
- [**Build an MCP App**](#3-build-an-mcp-app) ([MCP Docs](https://modelcontextprotocol.io/extensions/apps/build#server-implementation)):  
  サーバーのサンプルを新しい SDK のパッケージに移し、`Origin` の検証を加えた（追加 59 行・削除 59 行。詳細はハイライト 4 参照）。
- [**Group Charter Template**](#4-group-charter-template) ([MCP Docs](https://modelcontextprotocol.io/community/charter-template#submitting-a-charter)):  
  ページ内にあった憲章の雛形の本文を外し、GitHub の `.github/CHARTER_TEMPLATE.mdx` へのリンクに置き換えた（追加 3 行・削除 102 行）。
<!-- light:updated-pages:end -->

## 1. Build an MCP server

行数は 3,074 行から 3,227 行になりました。変更は Python のタブ（追加 168 行・削除 60 行）、TypeScript のタブ（追加 181 行・削除 128 行）、タブの後の Test with commands（追加 3 行・削除 11 行）の 3 か所です。サンプルコードの内容はハイライト 1 を参照してください。ほかの変更は次のとおりです。

| 場所 | 変更 |
|---|---|
| Python の Claude for Desktop の設定 | Windows で `uv` のパスを調べるコマンドを `where uv` から `where.exe uv` に |
| TypeScript の節の構成 | Helper functions を Requesting weather data と Formatting helpers に分け、間に Output schemas を追加 |
| TypeScript の Claude for Desktop の設定 | `command` に `node` のフルパスが必要な場合があるという警告と、サーバーのパスは絶対パスで書くという注記を追加 |
| Test with commands | プラスのアイコンから Connectors のメニューを開いて確認する手順と画像を外し、質問して `weather` サーバーのツールが呼ばれるかを見る手順に |

- [Build an MCP server - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#test-with-commands)

## 2. Build an MCP client

行数は 2,927 行から 3,037 行になりました。変更は Python のタブ（追加 251 行・削除 141 行）が中心で、TypeScript・Kotlin・C#・Ruby・Rust のタブは API キーの取得先の 1 行だけです。Java のタブは変わっていません。

Python のタブには、Basic Client Structure（クラスの骨組み）と Converting Tool Results（MCP のツールの結果を Messages API の形式に変換する関数）の 2 つの節が加わりました。環境の準備からは、`main.py` を削除する手順が外れています。Key Components Explained・Best practices・Troubleshooting も新しいコードに合わせて書き換わりました（詳細はハイライト 2 参照）。

- [Build an MCP client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#converting-tool-results)

## 3. Build an MCP App

行数は 496 行のままです。変更の大半は Server implementation（追加 51 行・削除 51 行）で、ほかに Manual setup のインストールのコマンド・`package.json`・`vite.config.ts`、Testing with Claude、Learn more が変わりました。UI の実装の節は変わっていません（詳細はハイライト 4 参照）。

- [Build an MCP App - MCP Docs](https://modelcontextprotocol.io/extensions/apps/build#manual-setup)

## 4. Group Charter Template

ワーキンググループとインタレストグループの憲章の雛形を載せていたページが、雛形へのリンクと提出方法のページになりました。行数は 122 行から 23 行に減っています。

Template の節（雛形の本文）は無くなり、Submitting a charter の手順は、`modelcontextprotocol/modelcontextprotocol` のリポジトリの `.github/CHARTER_TEMPLATE.mdx` を憲章のファイルにコピーする、という書き方になりました。提出の手順のほかの部分は変わっていません。ページの説明文と、索引 `llms.txt` の説明文も合わせて書き換えられています。

- [Group Charter Template - MCP Docs](https://modelcontextprotocol.io/community/charter-template#submitting-a-charter)

## 軽微な更新

<!-- light:minor-updates:start -->
既存の 20 ページに次の変更がありました。索引 `llms.txt` の変更は、AI Contribution Policy のエントリの追加と、Group Charter Template の説明文の書き換えの 2 件です。

**機能改善**

- Enterprise-Managed Authorization で、アクセスの取り消しの効果の説明と、クライアント・サーバー・認可サーバーの実装の手順を変更（詳細はハイライト 5 参照） — [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization#implementation-guide)
- サーバーの概念のページに Server Instructions の節を追加。`server/discover` の結果の `instructions` で、ツールを呼ぶ順序などサーバー全体の使い方をモデルに伝えられる。モデルが読まない、または従わないことがあるので、権限や上限はサーバーのコードで強制する、とも説明 — [Understanding MCP servers](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts#server-instructions)
- 同じページのツールの説明で、呼び出しを決めるのはモデル、サーバーに送るのは AI アプリケーション、実行するのはサーバー、という役割分担を明確化 — [Understanding MCP servers](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts#user-interaction-model)
- クライアントの概念のページに When to Use Elicitation の節を追加。モデルが会話から得られる入力はツールの引数で、利用者の判断や入力が要るものは elicitation で受け取る。必要なモードをクライアントが宣言していなければ `MissingRequiredClientCapabilityError` を返す — [Understanding MCP clients](https://modelcontextprotocol.io/docs/2026-07-28/learn/client-concepts#when-to-use-elicitation)
- 仕様の Elicitation に、承認だけを求めるときは `"properties": {}` を使い、承諾の応答は `"content": {}` になる、という説明を追加 — [Elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#requested-schema)
- 仕様の `$ref` の解決で、自動で参照してはならないネットワーク上の URI に、`https:` の `$id` の下にある `address.json` のような相対の `$ref` も含まれると明記 — [Overview](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#$ref-resolution)
- 仕様の Streamable HTTP に注記を追加。MRTR の再試行は元のリクエストと `Mcp-Method`・`Mcp-Name` が同じで、本文の `inputResponses` か `requestState` でしか見分けられない — [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation)
- Extension Support Matrix で、Claude Code の Events の列に「Poll, push」が入り、Extension overview の表に Tasks の行が加わった — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#host-applications)
- OAuth Client Credentials の MCP サーバーの手順 1 を、JWT の署名とクレームの検証から、仕様の Token Handling に従ったアクセストークンとその対象（audience）の検証に変更 — [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#for-mcp-servers)
- Governance Working Group Charter で、変更の種類ごとの承認の経路を細分化。いずれも WG の合意を経たうえで、Governance のページの改正は Lead Maintainer が提案して改正手続きへ、ほかのガバナンス文書の実質的な変更・新しい方針・contributor ladder の構造の変更は Process SEP を経て Core Maintainer の投票へ、方針を定めない新しい文書は従来どおり Core Maintainer の承認へ進む。仕様のリポジトリで pull request を作れる人は、メンテナーから `modelcontextprotocol` の組織のメンバーに変更 — [Governance Working Group Charter](https://modelcontextprotocol.io/community/working-groups/governance#authority-&-decision-rights)

**バグ修正**

- スキーマの `InvalidParamsError` の説明から、「宣言されていないモードの elicitation をサーバーが要求した場合」の項目を削除 — [Schema Reference](https://modelcontextprotocol.io/specification/2026-07-28/schema#invalidparamserror)
- MCP Inspector の Recipes の出力例で、`permissions` を `"clipboard": false` から `"clipboardWrite": {}` に、`resourceMimeType` を `text/html` から `text/html;profile=mcp-app` に修正 — [Recipes](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/recipes#reviewing-an-mcp-app)
- SEP-991 の参考文献で、認可の仕様のリンク先を `modelcontextprotocol.org` から `modelcontextprotocol.io` の `2025-06-18` 版のページに修正 — [SEP-991](https://modelcontextprotocol.io/seps/991-enable-url-based-client-registration-using-oauth-c#references)

**その他**

- MCP Apps の Client support から対応クライアントの列挙を外し、Extension Support Matrix への案内だけに変更 — [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview#client-support)
- Debugging のサーバーの状態の確認で、プラスのアイコンから Connectors または Plugins の下のサーバーを探す手順に変更し、画像を削除 — [Debugging](https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging#checking-server-status)
- MCP Inspector の Authorization の DPoP の説明で、参照先を SEP-1932 から `modelcontextprotocol/ext-auth` の実験的な DPoP 拡張に変更 — [Authorization](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#dpop-sender-constrained-tokens)
- Roadmap の Workload Identity Federation のリンク先を、SEP-1933 から `modelcontextprotocol/ext-auth` の実験的な仕様書に変更 — [Roadmap](https://modelcontextprotocol.io/development/roadmap#3-agent-identity-and-enterprise-ready-security)
- Project Policies の AI-assisted contributions を、AI Contribution Policy のページへの案内に置き換え（詳細はハイライト 3 参照） — [Project Policies](https://modelcontextprotocol.io/community/policies#ai-assisted-contributions)
- Contributing to MCP の Ground rules で、AI の利用の開示のリンク先を AI Contribution Policy に変更し、開示の場所を pull request と issue に限る書き方を削除 — [Contributing to MCP](https://modelcontextprotocol.io/community/contributing#ground-rules)
- Transports Charter のリードに Shaun Smith を追加し、Changelog に 2026年11月06日の項目を追加 — [Transports Charter](https://modelcontextprotocol.io/community/working-groups/transports#leadership)
- Working Groups Overview の一覧の Transports の行にも、リードとして Shaun Smith を追加 — [Working Groups Overview](https://modelcontextprotocol.io/community/working-groups/overview)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-18.md](./archives/latest/2026-12-18.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-18.md](./archives/latest-detail/2026-12-18.md)

<!--
base_commit: 961b0041e68ebfd4c1019a7ec6885b62dcacfdb9
head_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
generated_at_full: 2026-12-27T15:42:55+09:00
-->
