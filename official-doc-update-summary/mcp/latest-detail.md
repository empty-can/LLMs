---
対象期間: 2026年12月26日 〜 2026年12月27日
作成日: 2026-12-27
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 1 回で、既存の 8 ページに変更がありました（大幅な更新 2 ページ、軽微な更新 6 ページ。新規ページはありません）。本文 `llms-full.txt` は追加 334 行・削除 155 行で、その大半は Build an MCP client の TypeScript のサンプルの書き直しです。

主要なものを以下に挙げます。

1. Build an MCP client の TypeScript のサンプルが、会話の保持、`stop_reason` の確認、任意の起動コマンドに対応した形に書き直された
2. 仕様 `2026-07-28` 版の Key Changes（変更の一覧）に、抜けていた 7 項目が加わり、既存の 5 項目の説明も改められた
3. 非推奨の HTTP+SSE トランスポートを削除できるようになる時期が、「2026年09月03日以降に公開される最初の改訂」と日付で示された
4. 仕様の Tools に、`tools/call` の応答が失われたときの再試行は、ツールの効果を繰り返すおそれがあるという注意が加わった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Build an MCP client の TypeScript のサンプルが書き直された**](#1-build-an-mcp-client-の-typescript-のサンプルが書き直された):  
  続けて質問できるようになり、`stop_reason` を見て、途中で切れた返答や拒否を知らせる。サーバーはスクリプトのパスではなく起動コマンドで指定する。前提は Node.js 24 以上に。
2. [**仕様の Key Changes に 7 項目が加わった**](#2-仕様の-key-changes-に-7-項目が加わった):  
  前の版 `2025-11-25` からの変更の一覧に、SSE の応答ストリームを閉じるとリクエストが取り消されること、プロトコルエラーの HTTP ステータスコードなどが加わった。いずれも仕様の本文には以前から書かれていた内容。
3. [**HTTP+SSE トランスポートの最短の削除時期が日付で示された**](#3-httpsse-トランスポートの最短の削除時期が日付で示された):  
  「SEP-2596 が Final になってから 3 か月後」という書き方が、「2026年09月03日以降に公開される最初の改訂」に変わった。
4. [**ツールの呼び出しを再試行するときの注意が仕様に加わった**](#4-ツールの呼び出しを再試行するときの注意が仕様に加わった):  
  応答が失われてもツールは実行済みかもしれず、再び呼ぶと効果が繰り返されることがある。信頼するサーバーのツールなら、注釈の `readOnlyHint` と `idempotentHint` が判断の助けになる。
<!-- light:highlight-list:end -->

## 1. Build an MCP client の TypeScript のサンプルが書き直された

Build an MCP client の TypeScript のタブが書き直されました（追加 285 行・削除 143 行）。同じページの Python のタブは前回のサマリの対象期間に書き直されており、TypeScript のタブもそれとほぼ同じ構成と動作になりました。

| 項目 | 変更前 | 変更後 |
|---|---|---|
| 前提 | Node.js 20 以上 | Node.js 24 以上。TypeScript SDK 2.0.0 以上も明記 |
| サーバーの指定 | `.js` か `.py` のスクリプトのパス | サーバーを起動するコマンドと引数 |
| 会話 | 質問ごとに新しく始める | `messages` に保持し、続けて質問できる。`clear` で消去 |
| ツールの結果 | テキストだけを渡す | テキスト・対応する形式の画像・テキストのリソースを渡し、それ以外は代わりの文言にする。テキストが無く構造化データがあれば JSON で渡す |
| API キー | 無いと起動時にエラーになる | 初めて使うときに Anthropic のクライアントを作成。キーが無くても接続とツールの一覧までは動く |
| 質問の処理中のエラー | クライアントが終了する | エラーを表示し、その質問を会話から取り除いて、次の質問を受け付ける |
| Ctrl-C | 入力待ちを止め、接続を閉じてから終了 | すぐに終了。接続を閉じてから終了するのは Ctrl-D と `quit` |

実行するときは、たとえば Node.js のサーバーなら `node build/index.js node /path/to/build/index.js`、Python のサーバーなら `node build/index.js uv --directory /path/to/server run server.py` のように、起動コマンドを渡します。

**`stop_reason` の確認。** Claude が止まった理由ごとに処理が分かれました。確認しないと、拒否された返答や途中で切れた返答が空の答えに見えることがある、と説明されています。

| `stop_reason` | クライアントの動作 |
|---|---|
| `tool_use` | ツールを実行してループを続ける（最大 `MAX_TOOL_TURNS` 回） |
| `max_tokens` | 途中までの返答と、不完全であることを表示し、会話には残さない |
| `refusal` | 拒否されたことを知らせ、その質問を会話から取り除く |
| それ以外（通常は `end_turn`） | 返答を完了したものとして扱う |

**ツールの失敗。** ツール自体が失敗すると、`callTool` は `isError` の付いた結果を返します。サーバーが呼び出しを拒否したときと、結果がツールの出力スキーマに合わないときは、`ProtocolError` を投げます。サンプルはどちらも失敗した結果として Claude に返し、Claude がやり直せるようにします。接続が閉じた、時間切れになったなどのほかのエラーでは、質問の処理を終えて利用者に表示します。

この分かれ方は Python のタブと異なります。Python では、接続が閉じたときのエラーも Claude に返し、出力スキーマに合わない結果のほうは質問の処理を終えて利用者に表示します。

- [Build an MCP client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#query-processing-logic-2)
- [Build an MCP client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#converting-tool-results-2)

## 2. 仕様の Key Changes に 7 項目が加わった

仕様 `2026-07-28` 版の Key Changes は、前の版 `2025-11-25` からの変更をまとめたページです。ここに、これまで載っていなかった 7 項目が加わりました（追加 41 行・削除 9 行）。

加わった 7 項目の内容は、いずれも前回の時点で仕様の本文に書かれていました。今回変わったのは、変更をまとめた一覧の側です。

| 加わった項目 | 内容 |
|---|---|
| Major 10 | Streamable HTTP で SSE の応答ストリームを閉じると、リクエストが取り消される。サーバーはクライアントの切断を取り消しとして扱わなければならず（MUST）、`notifications/cancelled` は不要 |
| Minor 13 | リフレッシュトークンの指針。欲しいクライアントは `grant_types` に `refresh_token` を載せるべき（SHOULD）。MCP サーバーは `WWW-Authenticate` の scope と Protected Resource Metadata に `offline_access` を含めるべきでない（SHOULD NOT） |
| Minor 14 | step-up authorization で、クライアントは以前に要求したスコープと新しく求められたスコープを合わせて要求する。サーバーは、付与済みのスコープを示さなくてよい |
| Minor 15 | 認可サーバーのメタデータの探索に、RFC 8414 の既定の接尾辞 `oauth-authorization-server` を使う |
| Minor 16 | Streamable HTTP でのプロトコルエラーのステータスコード。実装していないメソッドは `404 Not Found`、必須の `_meta` のフィールドが無いリクエストと、宣言されていないクライアントの機能が要るリクエストは `400 Bad Request`（いずれも MUST） |
| Minor 17 | ページ分割のカーソルとして空文字列は有効で、クライアントは結果の終わりとして扱ってはならない（MUST NOT） |
| Minor 18 | `file://` のリソースを返すサーバーは、ディレクトリトラバーサルを防ぐためにファイルのパスを無害化しなければならない（MUST） |

既存の 5 項目の説明も改められました。

| 改められた項目 | 変更前 | 変更後 |
|---|---|---|
| Major 6（Tasks の拡張への移行） | サーバーは、リクエストごとの同意が無くてもタスクのハンドルを返せる | リクエストの capabilities で拡張を宣言したクライアントに対して、いつハンドルを返すかをサーバーが決める |
| Major 9（SSE の再開の廃止） | ストリームが切れたら、クライアントは新しいリクエストとして出し直さなければならない（MUST） | 再試行するなら、新しいリクエスト ID で新しいリクエストを送る |
| Minor 7（`iss` の検証） | 応答にある `iss` を検証しなければならない（MUST） | 左に加えて、認可サーバーが `iss` への対応を示しているのに `iss` が無い応答は拒否する（MUST）。`issuer` が探索に使った識別子と異なるメタデータは使ってはならない（MUST NOT） |
| Minor 11（URL モードの elicitation） | 廃止は `notifications/elicitation/complete` と `elicitationId` の 2 つ | `URLElicitationRequiredError`（`-32042`）も廃止に加わった。サーバーは代わりに `InputRequiredResult` を返す |
| Minor 12（エラーコードの割り当て） | `-32000` 〜 `-32019` は実装が定める範囲のまま | 同じ範囲は旧来のもの（legacy）で、新しいコードは割り当てない |

- [Key Changes - MCP Docs](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)
- [Key Changes - MCP Docs](https://modelcontextprotocol.io/specification/2026-07-28/changelog#minor-changes)

## 3. HTTP+SSE トランスポートの最短の削除時期が日付で示された

非推奨の機能を登録する Deprecated Features のページで、HTTP+SSE トランスポートの行の Earliest removal（最短の削除時期）が変わりました。

| 変更前 | 変更後 |
|---|---|
| SEP-2596 が Final になってから 3 か月後 | 2026年09月03日以降に公開される最初の改訂 |

Roots・Sampling・Logging・Dynamic Client Registration の行と同じ書き方になりました（こちらは「2027年07月28日以降に公開される最初の改訂」）。仕様の現行の版は `2026-07-28` なので、HTTP+SSE の条件に当たるのは、次に公開される改訂です。

このページの説明では、最短の削除時期は削除の対象になりうる時期のことです。実際に削除するかは、リリースの準備のときに Core Maintainer が決め、それより後になることもあります。移行先は、これまでどおり Streamable HTTP です。

同じページで、HTTP+SSE と `includeContext` の値を非推奨に分類し直した根拠のリンク先が、Feature Lifecycle and Deprecation のページから SEP-2596 の Transition の節に変わりました。

- [Deprecated Features - MCP Docs](https://modelcontextprotocol.io/specification/2026-07-28/deprecated#deprecated)

## 4. ツールの呼び出しを再試行するときの注意が仕様に加わった

仕様の Tools の Calling Tools に、`tools/call` の応答が失われた場合の説明が 1 段落加わりました。応答が届かなくても、ツールはすでに実行されているかもしれず、もう一度呼ぶとその効果が繰り返されることがあります。

再試行してよいかの判断には、ツールの注釈（annotations）の `readOnlyHint`（読み取り専用）と `idempotentHint`（同じ引数で繰り返しても効果が増えない）が助けになります。ただし、信頼するサーバーのツールの場合に限る、という条件が付いています。

- [Tools - MCP Docs](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#calling-tools)

## 新規追加されたページ

<!-- light:new-pages:start -->
*(新規追加されたページはありません)*
<!-- light:new-pages:end -->

索引 `llms.txt` に変更はなく、エントリ数は 367 件のままです。

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Build an MCP client**](#1-build-an-mcp-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#creating-the-client-2)):  
  TypeScript のタブを、会話を保持し、`stop_reason` を確認し、起動コマンドでサーバーを指定する形に書き直した（追加 285 行・削除 143 行。詳細はハイライト 1 参照）。
- [**Key Changes**](#2-key-changes) ([MCP Docs](https://modelcontextprotocol.io/specification/2026-07-28/changelog#minor-changes)):  
  仕様 `2026-07-28` 版の変更の一覧に 7 項目を加え、既存の 5 項目の説明を改めた（追加 41 行・削除 9 行。詳細はハイライト 2 参照）。
<!-- light:updated-pages:end -->

## 1. Build an MCP client

行数は 3,037 行から 3,179 行になりました。変更は TypeScript のタブの中だけで、ほかの言語のタブは変わっていません。サンプルの動作の変化はハイライト 1 を参照してください。ほかの変更は次のとおりです。

| 場所 | 変更 |
|---|---|
| Creating the Client の構成 | Imports and Setup（インポートと定数）と Converting Tool Results（MCP のツールの結果を Messages API の形式に変換する関数）の 2 つの節を追加 |
| Imports and Setup | システムプロンプトの定数 `SYSTEM_PROMPT` を追加し、Claude へのリクエストに付ける形に |
| Main Entry Point | 完成した `index.ts` へのリンクを追加 |
| Best practices | 接続の管理（Resource Management）とツール名の検証（Tool Names）の項目、`stop_reason` の確認とツールのループの上限についての助言を追加 |
| Troubleshooting | Server Path Issues を Server Command Issues に改め、サーバーのコマンドを先に単独で動かして確かめるという助言を追加。`uv` のプロジェクトであるサーバーは `uv --directory <folder> run <file>` で動かす |
| Common Error Messages | コマンドが見つからないときの `spawn uv ENOENT`・`spawn node ENOENT` を追加 |

- [Build an MCP client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#server-command-issues-2)

## 2. Key Changes

行数は 120 行から 152 行になりました。Major changes は 9 項目から 10 項目に、Minor changes は 12 項目から 18 項目に増えています。Deprecated 以降の節は変わっていません。

Minor 11 には、根拠として SEP-2322 と PR #2891 へのリンクも加わりました。項目ごとの内容はハイライト 2 を参照してください。

- [Key Changes - MCP Docs](https://modelcontextprotocol.io/specification/2026-07-28/changelog#minor-changes)

## 軽微な更新

<!-- light:minor-updates:start -->
既存の 6 ページに次の変更がありました。どのページも変更は 1〜4 行です。

**機能改善**

- 仕様の Tools に、`tools/call` の応答が失われたときの再試行についての注意を追加（詳細はハイライト 4 参照） — [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#calling-tools)
- Deprecated Features で、HTTP+SSE トランスポートの最短の削除時期を日付で示し、非推奨に分類し直した根拠のリンク先を SEP-2596 の Transition の節に変更（詳細はハイライト 3 参照） — [Deprecated Features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated#deprecated)
- 仕様の Elicitation の URL モードの流れの図で、再試行を受けたサーバーの動作の説明を変更。「リクエストが満たされるまで待つ必要があるかもしれない」から、「満たされるまで待つか、もう一度 `InputRequiredResult` を返してもよい」に — [Elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-flow)
- 仕様の Client Registration にあるクライアントのメタデータ文書の例に、`"application_type": "native"` を追加 — [Client Registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration#example-metadata-document)
- 認可のチュートリアルにある Client ID Metadata Documents の例にも、同じ `"application_type": "native"` を追加 — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#client-id-metadata-documents)

**その他**

- Extension Support Matrix の Platforms and gateways の表に Kody の行を追加。Events の列は「Poll, webhook」 — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#platforms-and-gateways)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-26.md](./archives/latest/2026-12-26.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-26.md](./archives/latest-detail/2026-12-26.md)

<!--
base_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
head_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
generated_at_full: 2026-12-28T15:24:41+09:00
-->
