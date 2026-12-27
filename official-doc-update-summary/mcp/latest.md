---
対象期間: 2026年12月18日 〜 2026年12月26日
作成日: 2026-12-26
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 8 回（2026年12月20日〜27日の実行分）で、MCP の入力ファイルに差分が出たのは 2026年12月22日・25日・26日・27日の 4 回でした。本文 `llms-full.txt` は追加 800 行・削除 550 行で、新規 1 ページ、大幅な更新 4 ページ、軽微な更新 20 ページです。チュートリアルのサンプルコードの書き直しが変更の大半を占めます。

主要なものを以下に挙げます。

1. Build an MCP server の Python と TypeScript のサンプルが、出力スキーマに沿った構造化データとテキストの両方を返す形に書き直された
2. Build an MCP client の Python のサンプルが `MCPClient` クラスに書き直され、会話の保持、`stop_reason` の確認、任意の起動コマンドに対応した
3. AI Contribution Policy のページが新設され、AI の利用の開示義務と、禁止される使い方がまとめられた
4. Build an MCP App のサーバーのサンプルが、`@modelcontextprotocol/sdk` から `server`・`node`・`express` の新しいパッケージに移った
5. Enterprise-Managed Authorization で、アクセス取り消しの効果が「即時」から「新しい ID-JAG の発行が止まる」に改められ、サーバー側の対応手順も書き直された
```

## ハイライト

1. [**Build an MCP server の Python と TypeScript が構造化データを返す形になった**](./latest-detail.md#1-build-an-mcp-server-の-python-と-typescript-が構造化データを返す形になった):  
  天気サーバーの 2 つのツールに出力スキーマと注釈（annotations）が付き、モデル向けのテキストと、アプリケーション向けの構造化データの両方を返すようになった。前提は Python 3.11 以上・Python SDK 2.4.0 以上、Node.js 24 以上・TypeScript SDK 2.0.0 以上に。
2. [**Build an MCP client の Python のサンプルが書き直された**](./latest-detail.md#2-build-an-mcp-client-の-python-のサンプルが書き直された):  
  接続・ツール一覧・会話を `MCPClient` クラスが持つ形になり、続けて質問できるようになった。`stop_reason` を見て途中で切れた返答や拒否を知らせ、サーバーはスクリプトのパスではなく起動コマンドで指定する。
3. [**AI Contribution Policy のページが新設された**](./latest-detail.md#3-ai-contribution-policy-のページが新設された):  
  MCP プロジェクトへの貢献で AI を使ったときの開示義務と、開示しても禁止される使い方（AI が生成したコメントや返信の投稿など）をまとめたページ。`modelcontextprotocol` の組織の全リポジトリに適用される。
4. [**Build an MCP App のサーバーのサンプルが新しい SDK のパッケージに移った**](./latest-detail.md#4-build-an-mcp-app-のサーバーのサンプルが新しい-sdk-のパッケージに移った):  
  `@modelcontextprotocol/sdk` に代えて `@modelcontextprotocol/server`・`node`・`express` を使い、サーバーをリクエストごとに作り、`Origin` を検証する形になった。
5. [**Enterprise-Managed Authorization の取り消しの説明と対応手順が改められた**](./latest-detail.md#5-enterprise-managed-authorization-の取り消しの説明と対応手順が改められた):  
  IdP でアクセスを取り消しても、発行済みのアクセストークンは期限切れか失効まで有効だと明記された。認可サーバーのメタデータで対応を示す手順も加わった。

## 新規追加されたページ

- [**AI Contribution Policy**](./latest-detail.md#1-ai-contribution-policy) ([MCP Docs](https://modelcontextprotocol.io/community/ai-policy)):  
  MCP プロジェクトへの貢献で AI を使ったときの開示の方法と、禁止される使い方をまとめた 59 行のページ（詳細はハイライト 3 参照）。

## 大幅に更新されたページ

- [**Build an MCP server**](./latest-detail.md#1-build-an-mcp-server) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server#implementing-tool-execution)):  
  Python と TypeScript のタブを、出力スキーマと注釈を付けて構造化データも返す形に書き直し、Claude for Desktop での確認手順を短くした（追加 352 行・削除 199 行。詳細はハイライト 1 参照）。
- [**Build an MCP client**](./latest-detail.md#2-build-an-mcp-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#query-processing-logic)):  
  Python のタブを `MCPClient` クラスに書き直し、6 つのタブで API キーの取得先を Claude Console に変更した（追加 256 行・削除 146 行。詳細はハイライト 2 参照）。
- [**Build an MCP App**](./latest-detail.md#3-build-an-mcp-app) ([MCP Docs](https://modelcontextprotocol.io/extensions/apps/build#server-implementation)):  
  サーバーのサンプルを新しい SDK のパッケージに移し、`Origin` の検証を加えた（追加 59 行・削除 59 行。詳細はハイライト 4 参照）。
- [**Group Charter Template**](./latest-detail.md#4-group-charter-template) ([MCP Docs](https://modelcontextprotocol.io/community/charter-template#submitting-a-charter)):  
  ページ内にあった憲章の雛形の本文を外し、GitHub の `.github/CHARTER_TEMPLATE.mdx` へのリンクに置き換えた（追加 3 行・削除 102 行）。

## 軽微な更新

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

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-18.md](./archives/latest/2026-12-18.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-18.md](./archives/latest-detail/2026-12-18.md)

<!--
base_commit: 961b0041e68ebfd4c1019a7ec6885b62dcacfdb9
head_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
generated_at_full: 2026-12-27T15:42:55+09:00
-->
