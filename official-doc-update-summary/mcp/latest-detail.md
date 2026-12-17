---
対象期間: 2026年12月10日 〜 2026年12月16日
作成日: 2026-12-16
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 6 回（2026年12月12日〜17日の実行分）で、MCP の入力ファイルに差分が出たのは 12月17日の実行分の本文 `llms-full.txt` だけでした（追加 291 行・削除 44 行、索引 `llms.txt` は変更なし）。差分のあった 14 ページのうち 11 ページが MCP Inspector の文書で、50 行以上が変わったのは Inspector の CLI client・Web client・Authorization の 3 ページです。

主要なものを以下に挙げます。

1. MCP Inspector の CLI・mcpdo・TUI・Web の各クライアントが Events 拡張を扱えるようになった（modern の接続のみ。Web は webhook の受け口も持つ）
2. Inspector が DPoP の送信者制約付きトークンに対応し、サーバーごとに有効にできるようになった
3. Inspector の CLI で `--tool-arg` の値の型をツールの入力スキーマで決めるようになり（文字列のプロパティには `zip=10001` が `"10001"` で届く）、終了コード 12〜14 が加わった
4. Inspector の Security に、テスト対象のサーバーを信頼できない入力として扱う防御の節と、1.x 系が 2027年01月01日にサポート終了となる注記が加わった
5. SDKs の表で Swift SDK が Tier 3 から Tier 1 になった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Inspector の各クライアントが Events 拡張を扱えるようになった**](#1-inspector-の各クライアントが-events-拡張を扱えるようになった):  
  CLI に `events/list`・`events/poll`、mcpdo に `events/list`・`events/poll`・`events/stream`、TUI と Web に Events タブが加わった。Events 拡張（`io.modelcontextprotocol/events`）は仕様のリビジョン `2026-07-28` 以降にしか無いため、modern の接続でだけ使える。Web は poll・push・webhook で購読でき、webhook は Inspector 自身が受け取れる（公開の `https` のアドレスはトンネルなどで用意する）。
2. [**Inspector が DPoP の送信者制約付きトークンに対応した**](#2-inspector-が-dpop-の送信者制約付きトークンに対応した):  
  Authorization に DPoP（RFC 9449。MCP では SEP-1932 で採用）の節が加わった。既定では無効で、サーバーごとに Web の Server Settings・CLI の `--dpop`・`mcpdo connect --dpop`・TUI の Auth タブ・カタログの `"oauth": { "dpop": true }` で有効にする。サーバーごとに ES256 の鍵を作り、秘密鍵は secret store に置く。
3. [**CLI でツールの引数の型をスキーマで決めるようになり、終了コードが 3 つ増えた**](#3-cli-でツールの引数の型をスキーマで決めるようになり終了コードが-3-つ増えた):  
  `--tool-arg` は、値を JSON として解釈できれば先にそうする方式から、ツールの入力スキーマで型を決める方式に変わった。文字列のプロパティには `zip=10001` が `"10001"` で届き、型に合わない値は使い方の誤り（終了コード `1`）になる。終了コードに `12`（`fetch_refused`）・`13`（`skills_empty`）・`14`（`server_exited`）が加わり、`1`・`3`・`5` の説明も細かくなった。
4. [**テスト対象のサーバーを信頼できない入力として扱う防御と 1.x 系の終了日が書かれた**](#4-テスト対象のサーバーを信頼できない入力として扱う防御と-1x-系の終了日が書かれた):  
  Security に「Servers under test are untrusted input」の節が加わった。OAuth のリクエストをクラウドのメタデータのアドレスに向けさせない宛先ガード、端末の制御文字のエスケープ、MCP Apps のサンドボックスなどが並ぶ。ページ冒頭には、この説明は v2 のもので、1.x 系はセキュリティ修正だけを受けて 2027年01月01日にサポート終了する、という注記が付いた。
5. [**Swift SDK が Tier 3 から Tier 1 になった**](#5-swift-sdk-が-tier-3-から-tier-1-になった):  
  SDKs の Available SDKs の表で、Swift の行が Tier 3 から Tier 1 になり、Ruby の次に移った。Tier 1 の SDK は 6 つから 7 つになった。
<!-- light:highlight-list:end -->

## 1. Inspector の各クライアントが Events 拡張を扱えるようになった

今回の対象期間の取り込みは 2026年12月12日〜17日の実行分の 6 回で、MCP の入力ファイルに差分が出たのは 12月17日の実行分だけでした。差分があったのは本文 `llms-full.txt` で（追加 291 行・削除 44 行）、総行数は 48,055 行から 48,302 行になりました。収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。差分のあったページは 14 件で、そのうち 11 件が MCP Inspector の文書（`docs/2026-07-28/tools/inspector` 配下とその親ページ）です。

| ページ | 行数 | 追加 | 削除 | 扱い |
|---|---|---|---|---|
| CLI client | 268 → 328 | 69 | 9 | 大幅更新（ハイライト 1・2・3） |
| Web client | 212 → 260 | 54 | 6 | 大幅更新（ハイライト 1・2・4） |
| Authorization | 164 → 206 | 50 | 8 | 大幅更新（ハイライト 2） |
| mcpdo connection client | 190 → 215 | 27 | 2 | 軽微な更新（ハイライト 1・2・3・4） |
| TUI client | 95 → 116 | 26 | 5 | 軽微な更新（ハイライト 1・2・4） |
| Security | 191 → 214 | 24 | 1 | 軽微な更新（ハイライト 4） |
| Configuration and flags | 342 → 358 | 22 | 6 | 軽微な更新（ハイライト 1・2） |
| Protocol eras | 247 → 255 | 8 | 0 | 軽微な更新（ハイライト 1） |
| Recipes | 312 → 314 | 5 | 3 | 軽微な更新（ハイライト 4） |
| MCP Inspector | 170 → 172 | 2 | 0 | 軽微な更新（ハイライト 1） |
| SDKs | 48 → 48 | 1 | 1 | 軽微な更新（ハイライト 5） |
| Load testing | 412 → 412 | 1 | 1 | 軽微な更新（ハイライト 3） |
| Extension Support Matrix | 100 → 100 | 1 | 1 | 軽微な更新 |
| Tool Annotations Charter | 97 → 97 | 1 | 1 | 軽微な更新 |

行数は、ページのタイトルの行（`# `）から次のページの直前までを数えたものです。14 ページの追加・削除の合計は、`llms-full.txt` 全体の差分（追加 291 行・削除 44 行）と一致します。

Events 拡張（`io.modelcontextprotocol/events`）は、上流のイベントを購読して poll・push・webhook で受け取るための公式拡張です。今回、Inspector の 4 つのクライアントすべての文書に Events の記述が加わりました。どのクライアントでも、Events は仕様のリビジョン `2026-07-28` 以降にしか無いため、modern の接続（`protocolEra: "modern"` など）でだけ使えます。

| クライアント | 加わったもの |
|---|---|
| CLI | `--method events/list`（すべてのイベントの種類を全ページ分）と `--method events/poll`（`--event-name` と、任意で `--event-arg`・`--cursor`。1 回だけ poll する）。`--protocol-era modern` が要る |
| mcpdo | `events/list`・`events/poll <name> [key:=value…]`・`events/stream <name> [key:=value…]`。`--era modern` で接続する |
| TUI | Events タブ（キーは `e`）。イベントの種類の一覧、poll か push での購読、購読ごとの状態と発生のログ |
| Web | Events タブ。poll・push・webhook で購読でき、webhook は Inspector 自身が受け取れる |

**CLI。** 拡張を広告していないサーバーや legacy の接続に対しては、どちらの method も何も送らずに終了コード `1`・コード `events_unsupported` で失敗します。`events/list` は、`x-mcp-header` の注釈が不正なために外した種類を `excluded` に出します。`events/poll` はループではなく 1 回のリクエストで、結果の `cursor` を次の `--cursor` に渡してスクリプト側でループを回します。`--cursor` を付けないと「今」から始まるので、それより前の出来事は返りません。未知の名前・除外された種類・poll での配信を持たない種類は、使い方の誤り（終了コード `1`）です。push（`events/stream`）は長く続く購読なので CLI の method にはならず、Methods の表の後の説明でも `logging/tail` と並んで拒否される例に挙がっています。push には `mcpdo events/stream` を使うよう案内しています。

**mcpdo。** `events/stream` は接続の上に push の購読を開き、Ctrl+C まで、メッセージごとに 1 行（`subscribed`・`active`・`event`・`gap`・`error`・`reconnect`）を書き出します。`event` の行には、ペイロードがその種類のスキーマに合ったか（`valid`・`payloadError` 付きの `invalid`・`unchecked`）が付きます。サーバーが購読を終えると最後の行は理由付きの `terminated` になってコマンドが終わるので、EOF まで読むスクリプトにも終わりが分かります。最後の cursor からの再接続、`eventId` による重複の除去、ペイロードの検証は、TUI と Web が使うのと同じ購読の仕組みから来ています。

**Web。** Events タブは、modern の接続で拡張を宣言しているサーバーにだけ出ます（legacy の接続ではクライアントが `events/*` を送らないため）。

- **Event types**: `events/list` の結果。種類ごとの説明と対応する配信方式。`x-mcp-header` の注釈が不正で外れた種類も理由付きで載る
- **Subscribe form**: 種類の入力とペイロードのスキーマ、リクエストに付くヘッダー、引数のフォーム、その種類が対応する方式に絞った配信方式の選択（poll・push・webhook）。実行中の購読と一致すると、**Subscribe** が **Unsubscribe** になる
- **Subscriptions**: 購読ごとのカード。方式・状態・今の cursor と、イベント・gap・エラー・再接続・重複・不正なペイロードの件数。**Stop**・**Resume**・**Remove** で操作し、**Filter Log** でログをその購読に絞る
- **Occurrences**: 新しい順。ペイロードは実行されない JSON のテキストで、スキーマ検証のバッジが付き、gap・エラー・再接続・終了の印が間に入る

webhook では、Inspector が署名用のシークレットを生成し（**Copy**・**Regenerate**。Protocol や Network のタブを含め、表示される場所ではすべて伏せられる）、UI のポートの `POST /webhooks/events` で配信を自分で受け取れます。サーバーは公開の `https` のアドレスにしか配信しないので、UI のポートへのトンネル（`ngrok http 127.0.0.1:6274` や `cloudflared tunnel --url http://127.0.0.1:6274`）を用意し、その URL を `--webhook-public-address`・`MCP_WEBHOOK_PUBLIC_ADDRESS`・**Client Settings → Webhook receiver (Events)** のいずれかで渡します。すると購読フォームの **Use the Inspector's receiver** が callback を埋めます。アドレスを変えても既存の購読は移らないので、購読し直します。WARNING として、トンネルはポート全体を転送すること、既定の設定と `--web` なら、トンネルのホスト名で届いたリクエストが行き着くのは webhook の受け口と `/healthz` だけであること、トンネルのホスト名を `MCP_INSPECTOR_ALLOWED_HOSTS` や `ALLOWED_ORIGINS` に足すとページとその API トークンを URL を知る誰にでも渡すことになるので足さないこと、トンネルの後ろで `--dev` を使わないこと、が書かれています。

**関連する変更。**

- Protocol eras に h2「Events」が加わり、Events（SEP-3415）は modern にしか無く、legacy の接続では、サーバーが `initialize` で拡張を宣言していても `events/*` を送らず Events タブも出さない、と書かれた。確認用のテストサーバーの設定として `test-servers/configs/events-modern-http.json` と、拡張を（仕様に反して）広告する legacy のサーバー `events-legacy-http.json`（`get_event_stats` のツールが `legacyRequests: 0` を返す）が挙がっている
- Configuration and flags に、Web 専用のフラグ `--webhook-public-address <url>` と、Web のバックエンドの環境変数 `MCP_WEBHOOK_PUBLIC_ADDRESS` が加わった。既定は `http://<bind host>:<CLIENT_PORT>/webhooks/events` で、リモートのサーバーからはふつう届かない。値の末尾が `/webhooks/events` でなければ付け足される。絶対 `http(s)` URL でない値や、認証情報・クエリ文字列・フラグメントを含む値は警告付きで無視される。CLI 専用のフラグの表には `--event-name`・`--event-arg` が加わった
- MCP Inspector のページの冒頭に、Inspector は基本のプロトコルに加えて、公式の MCP Apps（Web で描画）・Skills・Tasks・Events・Enterprise-Managed Authorization の拡張に対応する、という一文が加わった（Extension Support Matrix の変更は「軽微な更新」参照）

- [Web client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/web#events)
- [CLI client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#events)
- [mcpdo connection client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/mcpdo#events)

## 2. Inspector が DPoP の送信者制約付きトークンに対応した

Authorization に h2「DPoP (sender-constrained tokens)」が加わりました。Inspector は、[RFC 9449](https://datatracker.ietf.org/doc/html/rfc9449) の DPoP に紐づいたトークンを要求できます。MCP では SEP-1932 で採用されたもの、と説明されています。既定では無効で、サーバーごとに設定します。

| クライアント | 有効にする方法 |
|---|---|
| Web | Server Settings → OAuth Settings の **Use DPoP (sender-constrained tokens)** |
| CLI | `--dpop` |
| mcpdo | `mcpdo connect --dpop` |
| TUI | Auth タブで **X**（TUI client のページでは `x`） |
| ファイル | カタログの `"oauth": { "dpop": true }` |

- 有効にすると、Inspector はサーバーごとに ES256 の鍵を 1 つ作り、トークンのリクエストのたびに DPoP の proof に署名する
- 認可サーバーが `token_type: DPoP` で応じると、トークンは `DPoP` の方式で、MCP サーバーへのリクエストのたびに新しい proof を添えて提示される。`use_dpop_nonce` のチャレンジには 1 回応じる。proof を無視して Bearer のトークンを返す認可サーバーには影響しない
- 鍵はトークンと一緒に保存され、一緒に消される。秘密鍵は secret store に置かれ、`oauth.json` には書かれない。`MCP_INSPECTOR_PERSIST_TOKENS=none` のときは保存されない。`DPoP` のリクエストヘッダーは、Network のログで `Authorization` と同じく伏せられる

**クライアントごとの補足。**

- **CLI**: Authorization in scripts に、`--dpop` はその実行に限ってトークンを DPoP で縛るもので、ad-hoc の `--server-url` で有効にする唯一の方法（カタログのエントリの `oauth.dpop` はそれだけで効く）と書かれた。素の bearer トークンを注入する `--use-stored-auth` とは併用できず、保存済みのトークンを proof 付きで提示するには `--stored-auth-only --dpop` を使う。Editing the catalog の例のコメントにも、`servers/edit` で `--dpop` を有効にできることが加わった
- **mcpdo**: Authorization の表に `mcpdo connect <name> --dpop` が加わった。ad-hoc の対象で設定する唯一の方法で、enterprise-managed authorization でも効く
- **TUI**: Auth タブの **Use DPoP** の切り替えは、エントリの `oauth.dpop` の設定から始まり、次の接続から効き、そのセッションの間だけ続く（カタログには書かない）
- **カタログ**: Configuration and flags の Catalog file format に `oauth.dpop`（既定 `false`。`true` のときだけ書かれる）が加わった

Authorization のほかの節も合わせて変わりました。Mid-session re-authorization では、`DPoP` の方式のチャレンジも `Bearer` と同じように読むと書き添えられました。Where credentials live では、カタログの `oauth` ブロックの内容に DPoP が、secret store に入る秘密に DPoP の鍵が加わりました。新設の Enterprise-managed authorization の節には、DPoP を有効にすると ID-JAG の redeem に署名し、得たトークンを proof 付きで提示する（IdP へのサインインと ID-JAG の交換には署名しない）、と書かれています。

- [Authorization - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#dpop-sender-constrained-tokens)
- [CLI client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#authorization-in-scripts)

## 3. CLI でツールの引数の型をスキーマで決めるようになり、終了コードが 3 つ増えた

**`--tool-arg` の型付け。** CLI client の Passing arguments で、`--tool-arg key=value` の値の型の決め方が変わりました。

| | これまで | 今回 |
|---|---|---|
| 基本の考え方 | 値を JSON として解釈できればそうする（`count=1` も `zip=10001` も数値で送る）。JSON でない値（`zip=012` や単語）は文字列で送り、文字列だけをスキーマが宣言する型に変換する（数値の `zip` には `zip=012` も `12` で届く） | ツールの入力スキーマが型を決める |
| `"type": "string"` のプロパティ | （上のとおり、JSON として解釈できれば数値などになる） | 入力したままのテキスト。`zip=10001` は `"10001"`、`version=1.10` は `"1.10"` |
| `number`・`integer`・`boolean`・`object`・`array` のプロパティ | （同上） | JSON として解釈する。その型にならない値は、キーを名指しする使い方の誤り（終了コード `1`） |
| スキーマに無いキー・union 型 | （同上） | JSON として解釈できればそうし、できなければテキスト |
| `key=` | — | 空文字列。文字列かスキーマに無いプロパティには `""` を送り、文字列以外の型付きのプロパティには使い方の誤り |

JSON として解釈する場合、±2^53 を超える整数は丸めずに拒否します。文字列で送るには、プロパティを文字列と宣言するか、値を引用符で囲みます（`id='"12345678901234567890"'`）。`--prompt-args` も `key=value` を取りますが、プロンプトの引数は常に文字列なので、値はそのまま送られます（`price=1.50` は `"1.50"`、`q=` は `""`）。

同じ型付けは、Load testing の Varying the arguments（プレースホルダーを含まない `--tool-arg` の値は 1 回の `tools/call` と同じく `inputSchema` で型が決まる）と、mcpdo connection client に新設された h3「Passing arguments」（`key:=value` と `--tool-arg` の値をスキーマで型付けし、インラインの JSON オブジェクトと `--tool-args-json` はそのまま送る。1 回の呼び出しで使える書き方は 1 つ）にも書かれました。

**フラグの検査。** Methods の表の後に、method 固有のフラグ（`--tool-name`・`--uri`・`--cursor`・`--event-name`・`--log-level` など）をそれを取らない method に渡すと、黙って無視するのではなく、そのフラグが属する method を挙げる使い方の誤り（終了コード `1`）になる、と書かれました。例として、`--cursor abc --method tools/list` は毎回 1 ページ目を返すのではなく失敗します。ad-hoc の stdio の対象では、CLI が定義していないフラグはサーバーのコマンドに渡されますが、Inspector のオプションの綴り違いに見えるときは stderr に警告（`warning: --tool-agr was passed to the server; did you mean --tool-arg?`）を出したうえで実行します。

**終了コード。** Exit codes and error envelopes の表は次のように変わりました。

| コード | これまで | 今回 |
|---|---|---|
| `1` | 使い方の誤りか予期しないエラー（受け皿）。secret store や OAuth の状態ファイルが読めない場合を含む | コマンドラインが拒否された（`usage`: 形の誤った・型の合わない `--tool-arg`、不正な JSON、足りない・未知の・矛盾するフラグ、対応しない URL のスキーム）か、予期しない故障（`error`）。より具体的なコードを持つ拒否はそのコードを保つ（読めない secret store の `store_unavailable`、`events_unsupported` など） |
| `3` | サーバーが認証を要する（HTTP 401/403、SDK の認可エラー） | 認証の失敗か要求: 401/403 や SDK の認可エラー（`auth_required`）、認可サーバーからの OAuth のエラー（`oauth_error`。同意の拒否や `invalid_grant` など）、期限までに callback が来ない（`oauth_timeout`）、step-up の拒否（`step_up_declined`）、再認可しても要るスコープが足りない（`insufficient_scope`） |
| `5` | ツールのエラー: `isError: true` か、ツールが見つからない | サーバーが拒んだ: `isError: true`（`tool_is_error`）、ツールが見つからない（`tool_not_found`）、JSON-RPC のエラー（`server_error`。未知のプロンプトや、サーバーに無い method など） |
| `12` | — | OAuth の宛先ガードが URL を拒んだ（`fetch_refused`）: リンクローカルやクラウドのメタデータのアドレス、`http(s)` 以外のスキーム、たどらないリダイレクト。`4` と違い、再試行しても同じ結果になる |
| `13` | — | `skills/list --verify` に検証するものが無い（`skills_empty`）: サーバーが空のカタログを返した。スキルが 0 件で「検証済み」とすると偽の合格になるため 0 以外にする |
| `14` | — | stdio のサーバーが起動しなかった（`server_exited`）: コマンドを起動できないか、応答する前に終了した。エンベロープの上に出るサーバー自身の stderr が診断になる |

エラーのエンベロープの説明では、`code` の例の列挙に `usage`・`oauth_error`・`fetch_refused`・`server_exited`・`server_error` が加わり、これまで挙がっていた `oauth_state_unrecognized` は列挙から外れました（列挙は「among others」付きで、`oauth_state_unrecognized` の字句は今回の `llms-full.txt` には残っていません）。さらに、スクリプトが分岐に使えるよう、`server_error` はサーバーの `jsonRpcCode`（送られれば `jsonRpcData` も）を、`oauth_error` は認可サーバーの `oauthError` と `oauthErrorDescription` を、`message` から取り出して持つようになりました。CI gates の `--verify` には、frontmatter の検査と、`skills/list` がスキルを 1 つも返さなかったときの `13` が加わっています。mcpdo も、失敗したときに同じ 1 行の JSON のエンベロープを、同じ終了コードとコード名で stderr に書く、と mcpdo connection client の Output に書かれました。

- [CLI client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#passing-arguments)
- [CLI client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#exit-codes-and-error-envelopes)

## 4. テスト対象のサーバーを信頼できない入力として扱う防御と 1.x 系の終了日が書かれた

Security のページ冒頭の要約（The short version）に、「テスト対象のサーバーは信頼できない入力である。送ってくるものはエスケープ・サンドボックス化・上限付けされ、サーバーが向けられる OAuth のリクエストはクラウドのメタデータのサービスから遠ざけられる」という項目が加わりました。その後に NOTE が付き、ここに書かれているのは v2 のことで、1.x 系はセキュリティ修正だけを受け、**2027年01月01日**にサポート終了（end of life）を迎える、詳しくは Inspector の [security policy](https://github.com/modelcontextprotocol/inspector/blob/main/SECURITY.md) を参照、とされています。

**Servers under test are untrusted input。** h2 が新設されました。Inspector は精査していないサーバーにつなぐための道具なので、サーバーが送ってくるものを敵対的なものとして扱う、として次の 7 項目を挙げています。

- **OAuth のリクエストをクラウドのメタデータに向けさせない**: OAuth の discovery・登録・トークン交換・失効の URL はサーバーが名指しするので、Node のクライアントと Web のバックエンドはすべてその通信を宛先ガードに通す。`http` と `https` だけを許し、リンクローカルとメタデータのアドレス（`169.254.0.0/16`、その外にあるメタデータのサービス `100.100.100.200`・`192.0.0.192`、それらの IPv4-mapped と NAT64 の IPv6 の形、`fe80::/10`、`fd00:ec2::254`）を拒む。ループバック・プライベート（RFC 1918）・CGNAT のアドレスは、ローカルや LAN のサーバーが正当な対象なので届く。リダイレクトは 1 段ごとに確かめ直し、別の origin への段では content-negotiation のヘッダーだけを残す。確かめたアドレスと接続するアドレスは同じなので、DNS rebinding の名前で入れ替えられない。ガードが覆うのは OAuth の通信だけで、設定した MCP のエンドポイントは対象外。`HTTPS_PROXY` の後ろではプロキシがホスト名を解決するので、メタデータを遠ざけるのはプロキシの役目になる
- **端末への出力はエスケープする**: CLI・mcpdo・TUI は、サーバーが送るもの（名前・説明・結果・リソース・エラーメッセージ）の制御文字を見える形で表示し、エスケープシーケンスで端末を操られないようにする
- **MCP Apps はサンドボックスの中に留める**: アプリのフレームは承認された CSP の許可から作ったポリシーに縛られ、ホストが読み込んだ文書から離れようとすると、Inspector は中継を閉じてフレームを取り除き、理由を示す。サーバーが一覧に載せていないツールや、`_meta.ui.visibility` が `"app"` を含まないツールへのアプリからの `tools/call` は、サーバーに届く前に JSON-RPC の `-32602` で拒む
- **URL の elicitation は `http` と `https` の URL しか開かない**: ほかのスキームは理由を示して拒む
- **取り込んだ `server.json` の起動内容は先に確かめる**: Web は保存の前に、正確なコマンドと環境変数の値をすべて示し、`NODE_OPTIONS` や `npm_config_registry` のような実行を左右する変数に印を付け、確認を求める。環境変数の名前が不正だったり危険なトークンを含んだりするパッケージは拒む
- **サーバー次第で大きくなる処理には上限がある**: サーバーから来るスキーマのパターンは、パターンごと・スキーマごとの上限の下で線形時間のマッチャーで確かめ、上限を超えるものは未検証と報告する。内容ビューアの整形表示には上限があり、256 KiB を超えるペイロードは整形せずに示す。Network のログは、ストリームの応答について記録する本文に上限を設け、終わりなく流し続けるサーバーが Web のバックエンドのメモリを使い果たせないようにする
- **Network タブの認証情報は消さずに伏せる**: ログは送ったままの値を保ち、認証情報のヘッダーと本文は **Reveal** の切り替えの後ろで `••••••••` と表示する

**mcpdo のデーモンの相互確認。** The mcpdo connection daemon の How it authenticates commands に、確認は双方向になったと書かれました。`mcpdo` のコマンドは何かを送る前に、デーモンが同じトークンを持っていることを証明させます（接続ごとの `hello` のチャレンジ）。デーモンになりすましてそのソケットやパイプで待ち受けるプロセスは、認証情報を受け取れません。別のリリースの Inspector のデーモンは `daemon_version_mismatch` で拒まれるので `mcpdo daemon stop` で止めます。チャレンジより前のリリースのデーモンは `daemon_unverified` で失敗し、`mcpdo daemon stop` でも届かないので、`pkill mcpdod`（Windows ではタスク マネージャー）で終わらせます。mcpdo connection client の The daemon にも同じ説明が加わり、Recipes の Keeping a connection open with mcpdo には `daemon_version_mismatch` の説明が加わりました。

**Docker。** Security の Docker の節の冒頭が書き直され、イメージは小さく予測できるように作られている、として、`node:22-slim` のベースをダイジェストで固定していること、依存関係のインストールスクリプトを実行しないこと、[`tini`](https://github.com/krallin/tini) が PID 1 として動き stdio のサーバーが残したプロセスを回収すること、Inspector は root でない `node` ユーザーで動いてホームディレクトリにしか書けず、インストールされたパッケージは `root` の所有のままであること、が挙がりました。

- [Security - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/security#servers-under-test-are-untrusted-input)
- [Security - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/security#how-it-authenticates-commands)

## 5. Swift SDK が Tier 3 から Tier 1 になった

SDKs の Available SDKs の表で、Swift の行（リポジトリ `modelcontextprotocol/swift-sdk`）の Tier が Tier 3 から Tier 1 になりました。行の位置も、Java（Tier 2）の次から Ruby の次に移り、表は Tier 1・Tier 2・Tier 3 の順に並んだままです。

| Tier | これまで | 今回 |
|---|---|---|
| Tier 1 | TypeScript・Python・C#・Go・Rust・Ruby（6 つ） | TypeScript・Python・C#・Go・Rust・Ruby・Swift（7 つ） |
| Tier 2 | Java | Java |
| Tier 3 | Swift・PHP・Kotlin | PHP・Kotlin |

ほかの SDK と違って、Swift の名前には SDK のドキュメントサイトへのリンクが付いていない点は変わっていません。Tier の意味を説明する SDK Tiers のページ（SDKs のページからは「SDK Tiering System」としてリンクされている）は今回変わっておらず、Tier 1 を「Fully Supported」として、実験的でないすべての機能（sampling や elicitation のような任意の capability を含む）を実装するもの、Tier 3 を「Experimental」としています。

- [SDKs - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/sdk#available-sdks)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Authorization**](#1-authorization) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#dpop-sender-constrained-tokens)):  
  MCP Inspector の認可のページ。164 行から 206 行になった。DPoP・OAuth のリクエストへの custom headers・issuer の検査・enterprise-managed authorization の 4 つの節が加わり、Web の callback の path を変えられるようになったことや、トークンの失効の条件が書かれた（追加 50 行・削除 8 行。詳細はハイライト 2 参照）。
- [**CLI client**](#2-cli-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#exit-codes-and-error-envelopes)):  
  268 行から 328 行になった。Events の節、`--tool-arg` のスキーマによる型付け、method 固有のフラグの検査、`-q`・`--output`・`--completion` の説明、終了コード 12〜14 などが加わった（追加 69 行・削除 9 行。詳細はハイライト 1・2・3 参照）。
- [**Web client**](#3-web-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/web#client-settings)):  
  212 行から 260 行になった。Events・Client Settings・Clearing OAuth state・Run history・One held connection per tab の 5 つの節が加わり、Server Settings の OAuth の設定項目と、Network での認証情報の伏せ方が書き足された（追加 54 行・削除 6 行。詳細はハイライト 1・2・4 参照）。
<!-- light:updated-pages:end -->

## 1. Authorization

MCP Inspector の Authorization のページです。見出し（h2・h3。コードフェンスの外で数えた値）は 7 個から 11 個になりました。節ごとの変更は次のとおりです。

| 節 | 変更 |
|---|---|
| Callback URLs | Web の callback の **path** を変えられることを追加（下記）。CLI と TUI のリスナーの振る舞いを追加 |
| Where credentials live | `client.json` の内容に Web の callback の path、カタログの `oauth` ブロックに DPoP、secret store に入る秘密に client の秘密鍵と DPoP の鍵を追加 |
| Mid-session re-authorization | `DPoP` の方式のチャレンジも `Bearer` と同じように読むと追記（ハイライト 2） |
| DPoP (sender-constrained tokens) | h2 を新設（ハイライト 2） |
| Custom headers on OAuth requests | h2 を新設（下記） |
| Issuer checks | h2 を新設（下記） |
| Enterprise-managed authorization | h2 を新設（下記） |
| Non-interactive and CI runs | `--oauth-debug` の説明を追加 |
| Inspecting auth state | Web の Clear OAuth の置き場所、TUI と mcpdo でのトークンの claims の表示、失効の条件を追加 |

削除された 8 行は、いずれも書き足すために置き換えられた行です（Callback URLs の表の Web の行と上書きの説明、Where credentials live の表の 2 行と秘密の説明、Re-authorization の項目、Inspecting auth state の Web と TUI の項目）。

**Callback の path。** Web の callback は今もページの origin に従いますが、その **path** は変えられるようになりました。登録に同じ origin の別の path（例: `/callback` を登録した Client ID Metadata Document）が載っているときは、**Client Settings → OAuth Redirect → Callback path** を設定すると、Web は `<origin><path>` で送り、待ち受けます。値は `client.json` に `oauthCallbackPath` として保存され、`/` で始まる単純な path で、`/` そのものではなく、拡張子の付いたファイル名で終わらず、`/api` で始まらず、`/healthz` でないものでなければなりません。CLI と TUI のリスナーは、進行中のフローにだけ反応します。別のフローの `state` を持つ callback、2 回目の callback、違う path へのリクエストは無視され、ブラウザには「完了した」ではなく「サインインはまだ終わっていない」というページが返ります。

**Custom headers on OAuth requests。** サーバーの custom `headers` は、Inspector が **そのサーバー自身の origin** に送る OAuth のリクエスト（protected-resource と認可サーバーの discovery、client の登録、code の交換、refresh、失効）にも付くようになりました。ヘッダーでルーティングする構成（1 つのホスト名で `X-Environment: staging` がテナントを選ぶ、など）で、MCP のエンドポイントと隣の OAuth のエンドポイントの扱いをそろえるためです。ほかの origin には決して送りません。別の場所の認可サーバーは、あなたではなくテスト対象のサーバーが名指ししたもので、custom headers にはよく認証情報が入っているためです。リクエストが既に設定しているヘッダーは置き換えず、`Authorization`・`Cookie`・フレーミングと content-negotiation のヘッダーはコピーしません。

**Issuer checks。** 認可サーバーのメタデータは、取得した URL と等しい `issuer` を持たなければならず（[RFC 8414 §3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3)）、そうでなければ discovery は `Issuer mismatch in authorization server metadata` で失敗します。意図して一致しない issuer を公開するプロバイダーもあり、Microsoft Entra ID のマルチテナントの `organizations`・`common` のエンドポイントは `{tenantid}` のテンプレートを名乗ります。信頼できる認可サーバーに限って、Server Settings → OAuth Settings の **Skip issuer metadata validation**（ファイルでは `oauth.skipIssuerMetadataValidation`）を有効にします。サーバーごとの設定で、自動で有効になることはなく、緩めるのはメタデータの discovery だけです（認可レスポンスの [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207) の `iss` の検査は引き続き行われる）。

**Enterprise-managed authorization。** サーバーで enterprise-managed authorization（`oauth.enterpriseManaged`）を有効にすると、Inspector は Client Settings で設定した企業の IdP でサインインし、そのサインインを、audience が resource 認可サーバーの広告する issuer である ID-JAG に交換し、その ID-JAG を resource 認可サーバーで redeem します。

- **resource 認可サーバーでのクライアント認証**: **Resource AS Client Private Key**（`oauth.clientPrivateKey`。PKCS#8 の PEM か秘密の JWK）があれば、redeem は `private_key_jwt`（[RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)）で行い、client secret は送らない。無ければ設定した client secret を使い、どちらも無ければ public client になる。鍵は client secret と同じく secret store に置く
- **resource 認可サーバーの固定**: **Resource AS Expected Issuer**（`oauth.expectedIssuer`）は、その client の認証情報を名指しした認可サーバーだけに使わせる。一致しなければ ID-JAG の交換の前に止まるので、ID-JAG は発行されず、client の認証情報も送られない。設定している間、そのサーバーでは **Skip issuer metadata validation** は無視される
- **通信の規則**: enterprise-managed のトークンのリクエストは、トークンエンドポイントが `https`（ループバックのホストは `http` でもよい）でなければ拒み、リダイレクトはトークンエンドポイントと同じ origin に留まるときだけたどる
- **DPoP**: ハイライト 2 のとおり

**`--oauth-debug`。** Non-interactive and CI runs に、フローがどこで失敗するかを見るには `--oauth-debug`（CLI か `mcpdo connect`）を付ける、と書かれました。OAuth の各段階が `--quiet` の下でも stderr に出ます（メタデータの URL とそのステータス、client の登録のリクエストとレスポンス、認可 URL、トークンのリクエストとレスポンス）。トークン・code・verifier・client secret は伏せられます。

**Inspecting auth state。**

- **Web**: 認証情報を保存しているサーバーには、接続しているかどうかに関わらず、サーバー一覧のカードに **Clear OAuth** のボタンがあり、ヘッダーの **Disconnect** の隣に **Clear OAuth** のアイコンがある。どちらも確認を求め、grant も失効させるかを示す
- **TUI**: Auth タブに、アクセストークンをデコードした（検証していない）claims（issuer・audience・subject・スコープ・発行時刻と今からの有効期限）が加わった
- **mcpdo**: `mcpdo auth/show <url>` がデコードしたアクセストークンの claims を表示し（トークン自体は出さない）、`mcpdo auth/clear` が保存した状態を消す
- **失効**: Web と TUI で消すと、サーバーの **Revoke tokens on clear** が無効でない限り、認可サーバーで grant も失効させる（[RFC 7009](https://datatracker.ietf.org/doc/html/rfc7009)）。失効には OAuth のフローが保存した認可サーバーのメタデータ（discovery から来たものを含む）を使い、エンドポイントがそのトークンを発行した issuer のものだと示せる場合だけ失効させる。別の issuer に紐づくトークンは、発行していないサーバーに送らず、失効させないまま消して、そう報告する

- [Authorization - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#callback-urls)
- [Authorization - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#issuer-checks)
- [Authorization - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#enterprise-managed-authorization)
- [Authorization - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#inspecting-auth-state)

## 2. CLI client

見出しは 16 個から 17 個（Events が加わった）になりました。節ごとの変更は次のとおりです。

| 節 | 変更 |
|---|---|
| Choosing a server | `MCP_CATALOG_PATH` が既定のカタログになるのは、ad-hoc の対象も `--config` のファイルも無いときだけ、と追加。これで、この変数を export したシェルでも、その場限りの ad-hoc の実行や `--config` の実行ができる |
| Methods | `events/list`・`events/poll` の行を追加（ハイライト 1）。ストリームやセッションが要るので拒まれる method の例に `events/stream` を追加。`initialize` の注記の書き方を変更。method 固有のフラグの検査と、綴り違いのフラグへの警告を追加（ハイライト 3） |
| Passing arguments | スキーマによる型付けに書き直し、`--prompt-args` の説明を追加（ハイライト 3） |
| Output | `-q`/`--quiet`、`--output`・`--output-format`、端末への出力の安全化、`--completion` の説明を追加（下記） |
| Events | h2 を新設（ハイライト 1） |
| Exit codes and error envelopes | `1`・`3`・`5` の説明を拡充し、`12`〜`14` とエンベロープの構造化フィールドを追加（ハイライト 3） |
| Authorization in scripts | `--oauth-debug`・`--relogin`・`--dpop` の説明を追加（下記・ハイライト 2） |
| CI gates | `--verify` に frontmatter の検査と終了コード `13` を追加（ハイライト 3） |
| Editing the catalog | `servers/edit` の例のコメントに「`--dpop` を有効にする」を追加 |

削除された 9 行は、`initialize` の行、拒まれる method の説明、`--tool-arg` の説明、終了コード `1`・`3`・`5` の行、エンベロープのコードの説明、`--verify` の項目、`servers/edit` のコメントで、いずれも書き換えられた行です。

**Output。** 次の説明が加わりました。いずれのフラグも、Configuration and flags の CLI 専用のフラグの表には前から載っています。

- **`-q` / `--quiet`**: 実行を結果だけにする（成功なら stdout のペイロード、失敗なら stderr のエラーのエンベロープ）。状態の行・助言の警告・stdio のサーバー自身の stderr を落とすが、明示的に求めたもの（`--strict` の報告・`--oauth-debug` のトレース）と、人が答えなければならない OAuth のプロンプトは残す。理由の分かりにくい失敗は `--quiet` なしで実行し直す
- **`--output <path>`**: 結果を stdout ではなくファイルに書く。`--output-format json`（既定）は結果全体を整形して書き、`raw` はテキストのブロックのテキストか、画像・音声・blob のブロック 1 つのデコードしたバイト列を書く（画像を返すツールの結果を開けるファイルとして保存できる）。`raw` の形があるのは `tools/call` と `resources/read` だけ
- **端末への出力の安全化**: CLI がサーバーから受けて出すもの（ツール名・サーバー名・説明・結果・リソース・エラーメッセージ）の制御文字は、人が読む出力では見える代替文字（ESC は `␛`）に置き換え、JSON の出力では `\uXXXX` にエスケープする。サーバーが端末を書き換えたり、クリップボードを設定したり、ウィンドウのタイトルを偽ったりできず、解析した JSON の値は変わらない
- **`--completion bash|zsh|fish`**: シェルの補完スクリプトを出力し、接続せずに終わる（例: `source <(mcp-inspector --cli --completion bash)`）。アップグレードしたら作り直す

**Authorization in scripts。** サインインがうまくいかないときや、サーバーが bearer トークン以上のものを要るときのために、3 つのフラグの説明が加わりました。

- **`--oauth-debug`**: OAuth の各段階を、リクエストとレスポンスごとに `[oauth]` の 1 行で stderr に出す。最後に出た行が壊れた段階になる。トークン・code・PKCE の verifier・client secret は伏せる。保存したトークンがまだ有効なら OAuth のリクエストは発生しないので、新しいサインインをトレースするには `--relogin` を足す
- **`--relogin`**: 接続の前にそのサーバーの保存した OAuth の状態を消す。認可サーバーが失効のエンドポイントを広告していれば grant も失効させる（`--no-revoke` で省ける）
- **`--dpop`**: ハイライト 2 のとおり

- [CLI client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#methods)
- [CLI client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#output)
- [CLI client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#authorization-in-scripts)

## 3. Web client

見出しは 15 個から 20 個（One held connection per tab・Clearing OAuth state・Client Settings・Run history・Events が加わった）になりました。節ごとの変更は次のとおりです。

| 節 | 変更 |
|---|---|
| The tab bar | 表に **Events** の行を追加（modern の接続で Events 拡張を宣言するサーバーに出る） |
| The monitoring sidebar | 列の幅を「320〜720 ピクセル」から「480〜720 ピクセル」に変更。上限は、狭いウィンドウでは主の領域が 768 ピクセル以上残るよう縮む。サイドバーでは、各パネルがヘッダーにコンパクトなフィルタを置き、並べ替え・**Refresh**・**Clear**・**Export** を **More actions** のメニューに移す、と追加 |
| Active sessions | ボタンの位置の説明を「切断のボタンと **Client settings** の間」から「**Client settings** のすぐ左」に変更。**New tab**（自分のセッションを持つ別の Inspector のタブを開く）を追加 |
| One held connection per tab | h3 を新設（下記） |
| Server Settings | **OAuth Settings** の項目に、**Send scope on token refresh**・**Skip issuer metadata validation**・**Use DPoP (sender-constrained tokens)**・**Enterprise-managed authorization**（**Resource AS Client Private Key** と **Resource AS Expected Issuer** を加える）・**Clear stored OAuth state** を追加。**Redirect URI** は origin に加えて callback の path に従う |
| Clearing OAuth state | h3 を新設（下記） |
| Client Settings | h3 を新設（下記） |
| Run history | h3 を新設（下記） |
| Events | h2 を新設（ハイライト 1） |
| Apps | ホストがアプリの許可を強制することを追加（ハイライト 4 の MCP Apps の項目と同じ内容） |
| Protocol, Network, and Console | 認証情報の伏せ方を詳しく書き直した（下記） |

削除された 6 行は、サイドバーの幅の説明、Active sessions のボタンの位置の説明とその画像のキャプション、**Terminate** の説明、**OAuth Settings** の項目、Network の伏せ方の説明で、いずれも書き換えられた行です。

**One held connection per tab。** ブラウザはホストごとに HTTP/1.1 の接続を 6 本までしか許さず、同じ origin のすべてのタブで共有します。そのため Inspector の各タブはバックエンドへのイベントストリームを **1 本** だけ持ち、開くセッションをすべてそこに載せます。それでもタブが多いとブラウザの接続の枠を使い切り、ブラウザはリクエストを失敗させずに待たせます。これを検知したタブは、**Browser connection limit reached** の警告付きで Active Sessions を開き、ほかの Inspector のタブを閉じるまで正しく動けないと示します。待たされたリクエストが終わると警告は消えます。

**Clearing OAuth state。** OAuth の認証情報を保存しているサーバーには、ワンクリックで **Clear OAuth** できる場所が 2 つあります。ヘッダーの切断のボタンの右のアイコンと、サーバー一覧のカードのボタンで、後者は接続していなくても出ます。どちらも確認を求めます。消すと保存したトークンと client の登録が消え、**Revoke tokens on clear** が無効でない限り grant も失効し、動いているセッションも終わるためです。次の接続では新しく認可のフローが走ります。

**Client Settings。** ヘッダーの **Client settings** は、すべてのサーバーで共有するインストール単位の設定で、`client.json` に保存されます（IdP の client secret は secret store）。

- **Enterprise-Managed Authorization**: 企業の IdP の **Issuer**・**IdP Client ID**・**IdP Client Secret**。各サーバーは自分の OAuth Settings で使うかを選ぶ
- **OAuth Client ID Metadata Document**: CIMD に対応する認可サーバーで Inspector が client ID として使う URL
- **OAuth Redirect**: 認可サーバーが戻ってくる **Callback path**。既定の `/oauth/callback` 以外の path を登録した場合のためのもので、できあがる redirect URI が下に表示される
- **Webhook receiver (Events)**: Inspector の webhook の受け口の公開のアドレス。これだけは保存されず、プロセスが動いている間だけ続く

**Run history。** Tools の画面のフォームと結果の下に **History** のパネルがあり、ツールごとに最大 20 回の実行を、結果・時刻・所要時間とともに残します。履歴はセッションに属し、切断したりサーバーを切り替えたりすると消えます。実行を開くと送った引数と結果のエンベロープ全体が見え、**Re-run** はその引数をフォームに戻して送り直します。2 つにチェックを付けて **Compare** を選ぶと、引数と結果の差分が出ます。画面が狭くてフォームと結果を横に並べられないときは結果がフォームの下に回り、Events の画面も同じように列を縦に積みます。

**Network での認証情報。** これまでは「Network のヘッダーと本文の秘密は伏せられ、表示する操作がある」という説明だけでした。今回は、認証情報の値は本文ごと・ヘッダーの表ごとの **Reveal** の切り替えの後ろで `••••••••` と表示され、ログ自体は送ったままの値を保つ、**Export** は伏せたコピーを書き出す、と書かれました。URL の認証情報のクエリパラメーター、webhook の署名のシークレット、切り詰められた JSON の本文は、記録の時点で取り除かれるので表示できません。

- [Web client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/web#client-settings)
- [Web client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/web#run-history)
- [Web client - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/web#one-held-connection-per-tab)

## 軽微な更新

<!-- light:minor-updates:start -->
差分のあった 14 ページのうち、大幅更新で扱った 3 ページのほかに、11 ページで小さな変更がありました（いずれも追加・削除の合計が 50 行未満）。

**新機能**

- mcpdo connection client に h2「Events」が加わり、`events/list`・`events/poll`・`events/stream` を使えるようになった（詳細はハイライト 1 参照） — [mcpdo connection client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/mcpdo#events)
- mcpdo connection client の Authorization の表に 3 行が加わった — [mcpdo connection client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/mcpdo#authorization)
  - `mcpdo connect <name> --oauth-debug`: OAuth の各段階を CLI と同じ `[oauth]` の形式で stderr に出す（トークン・code・秘密は伏せる）。サインインはデーモンが接続する前に前面で走るので、TTY が無くても待つ。トレースするのは `connect` だけで、後でデーモンが行う refresh は対象外
  - `mcpdo connect <name> --dpop`（詳細はハイライト 2 参照）
  - `mcpdo auth/show <url-or-name>`: 保存したアクセストークンを表示せずに要約する。JWT ならデコードした claims（issuer・audience・subject・client・スコープ・発行時刻と今からの有効期限。署名は**検証しない**）、不透明なトークンならトークンのレスポンスの `scope` と `expires_in`
- TUI client の Tabs の表に **Events**（キーは `e`）の行が加わった。購読は poll か push で、Events 拡張を持つサーバーに modern の接続でつないだときにだけ出る（詳細はハイライト 1 参照）。Auth タブには **Use DPoP** の切り替え（`x`）が加わった（詳細はハイライト 2 参照） — [TUI client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/tui#tabs)
- Protocol eras に h2「Events」が加わった（詳細はハイライト 1 参照） — [Protocol eras](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/protocol-eras#events)
- Configuration and flags の Catalog file format の表に、次のフィールドが加わった — [Configuration and flags](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/configuration#catalog-file-format)
  - `cookieJar`（既定 `false`）: Streamable HTTP と SSE で、接続ごとにメモリ上の cookie jar を持つ。cookie の affinity でルーティングするロードバランサーの後ろのサーバー向け。cookie はその接続の間だけで、ディスクには書かず、ほかの origin には送らない
  - `oauth.clientPrivateKey`・`oauth.expectedIssuer`（enterprise-managed のみ。Authorization の大幅更新の節を参照）
  - `oauth.dpop`（詳細はハイライト 2 参照）・`oauth.skipIssuerMetadataValidation`（既定 `false`。セキュリティの検査を弱めるもので、`true` のときだけ書かれる）
- Configuration and flags に、Web 専用のフラグ `--webhook-public-address <url>` と環境変数 `MCP_WEBHOOK_PUBLIC_ADDRESS` が加わり、CLI 専用のフラグの表に `--event-name`・`--event-arg`・`--dpop`・`--oauth-debug` が加わった（詳細はハイライト 1・2 参照） — [Configuration and flags](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/configuration#web-only-flags)

**機能改善**

- TUI client に h2「Tools and forms」が加わった。ツールで **Enter** を押すと入力スキーマから作ったフォームが開く。選択肢の配列（`type: "array"` と `items.enum`）の引数は複数選択で、**Enter** で開き、**Up**/**Down** で移動、**Space** で各値を切り替え、**Enter** で保存する。`minItems`・`maxItems` は編集中に表示され、呼び出しの前に確かめられる。スキーマに可搬性の問題があるツールは一覧で印が付き（出荷されているクライアントが拒む構文は赤の `!`、扱いがまちまちなものは黄の `?`）、詳細のペインに修正案付きで並ぶ — [TUI client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/tui#tools-and-forms)
- TUI client に h2「Sampling and elicitation requests」が加わった。TUI は `sampling` と elicitation の両方のモード（`form` と `url`）を広告し、呼び出しの最中に届いたサーバーからのリクエストは全画面のダイアログで 1 つずつ開く。URL の elicitation では `o` でブラウザに開き（http と https のみ）、**Enter** で完了を伝え、`d` で断り、**Esc** で取り消す。sampling と form のダイアログで **Esc** を押すと 1 行のプロンプトが開き（`r` で sampling を拒否、`d` で elicitation を断る、`c` で取り消す）、ほかのキーで入力を失わずにフォームへ戻る — [TUI client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/tui#sampling-and-elicitation-requests)
- TUI client の Tabs と Authorizing an HTTP server で、Info タブのサーバー設定は認証情報のヘッダーと URL のクエリのトークンを伏せて表示し、Auth タブはアクセストークンのデコードした claims（不透明なトークンなら `scope` と `expires_in`）を示す、と書かれた。消すときは、認可サーバーが失効のエンドポイントを広告していれば grant も失効させる（`oauth.revokeOnClear: false` で省ける）。`s` は Auth のペイン、`e` は Info のペインにフォーカスがあるときはその場の操作（OAuth の状態を消す・roots を編集する）になり、タブは切り替わらない。サーバーから来る表示は端末の制御文字をエスケープする — [TUI client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/tui#authorizing-an-http-server)
- mcpdo connection client に h3「Passing arguments」が加わった。`key:=value` と `--tool-arg` の値はスキーマで型付けされる（詳細はハイライト 3 参照） — [mcpdo connection client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/mcpdo#passing-arguments)
- mcpdo connection client の Output で、端末に出すテキストの制御文字を「取り除く」から「見える代替文字（ESC は `␛`）に置き換える」に書き換わり、`--format json` は `\uXXXX` にエスケープする、と書かれた。失敗したときは CLI と同じ 1 行の JSON のエラーのエンベロープを、同じ終了コードとコード名で stderr に書く — [mcpdo connection client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/mcpdo#output)
- mcpdo connection client の The daemon で、コマンドがデーモンにトークンの保持を証明させること、別のリリースのデーモンは `daemon_version_mismatch` で拒むので、アップグレードの後は `mcpdo daemon stop` を実行すること、チャレンジより前のリリースのデーモン（`daemon_unverified`）は `pkill mcpdod` で終わらせることが書かれた（詳細はハイライト 4 参照） — [mcpdo connection client](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/mcpdo#the-daemon)
- Load testing の Varying the arguments に、プレースホルダーを含まない `--tool-arg` の値はツールの `inputSchema` で型が決まる、と加わった（詳細はハイライト 3 参照） — [Load testing](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/load-testing#varying-the-arguments)
- Security に、テスト対象のサーバーを信頼できない入力として扱う節、1.x 系のサポート終了の注記、mcpdo のデーモンの相互確認、Docker のイメージの作りが加わった（詳細はハイライト 4 参照） — [Security](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/security#servers-under-test-are-untrusted-input)
- Recipes の Importing an existing client config に、`server.json` を取り込むと保存の前に起動内容のプレビュー（Inspector が実行する正確なコマンドと、設定する環境変数すべての値）が出て、`NODE_OPTIONS` や `npm_config_registry` のような実行を左右する変数は確認するまで追加できない、と加わった — [Recipes](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/recipes#importing-an-existing-client-config)
- Recipes の Docker に、`node` ユーザーはインストールされたパッケージを変更できないこと、エントリポイントの `tini` が `npx` で起動した stdio のサーバーの残したプロセスを回収してシグナルを転送するので `docker run --init` は要らない（エントリポイントを上書きするときだけ足す）ことが加わった。Health checks and other modes には、`INSPECTOR_TLS_KEY_PATH` と `INSPECTOR_TLS_CERT_PATH` を設定していればヘルスチェックは `https` で調べる、と加わった — [Recipes](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/recipes#docker)
- Recipes の Keeping a connection open with mcpdo に、アップグレードの後に前のリリースのデーモンが `daemon_version_mismatch` で拒まれることと、`mcpdo daemon stop` で止めると次のコマンドが新しいデーモンを起動することが加わった — [Recipes](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/recipes#keeping-a-connection-open-with-mcpdo)
- Configuration and flags に h3「Node.js variables」が加わった。自己署名や私的に発行した証明書のサーバー（`https://localhost` など）は汎用の fetch のエラーで接続に失敗する。Web も含めてどのクライアントも Node から接続する（Web はブラウザではなくバックエンドから）ので、ブラウザで証明書を信頼しても効かない。`NODE_EXTRA_CA_CERTS`（追加で信頼する CA 証明書か自己署名の証明書の PEM。起動時に 1 回読む。**こちらを推奨**）と、`NODE_TLS_REJECT_UNAUTHORIZED`（`0` でプロセスのすべての TLS 接続の証明書の検証を止める。OAuth のサーバーも含む。ローカルの開発専用）が挙がっている — [Configuration and flags](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/configuration#node-js-variables)
- Configuration and flags の CLI and TUI の環境変数の表で、`MCP_CATALOG_PATH` は `--config` を渡したときはどのクライアントも無視する、と加わった — [Configuration and flags](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/configuration#cli-and-tui)
- Configuration and flags の Catalog file format の既存のフィールドの説明の書き足し — [Configuration and flags](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/configuration#catalog-file-format)
  - `connectionTimeout`: `2147483647`（タイマーが待てる最長）を超える値はそこに切り詰める
  - `paginatedLists`: Web だけの設定で、TUI は常にすべての一覧を読み込む
  - `oauth.clientSecret`: ファイルではなく secret store に置く
- MCP Inspector のページの冒頭に、Inspector が対応する公式の拡張（MCP Apps・Skills・Tasks・Events・Enterprise-Managed Authorization）を挙げ、ほかのクライアントについては Extension Support Matrix を見るよう案内する一文が加わった — [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector)

**その他**

- SDKs の表で、Swift の Tier が Tier 3 から Tier 1 になった（詳細はハイライト 5 参照） — [SDKs](https://modelcontextprotocol.io/docs/2026-07-28/sdk#available-sdks)
- Extension Support Matrix の Developer tools の表で、MCP Inspector の行にあった 2 つの Partial（MCP Apps と Skills の列）が消え、`llms-full.txt` の上では行の 6 列すべてが空欄になった — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#developer-tools)
  - 2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されない。空欄は非対応を意味するとは限らない
  - 同じ回に MCP Inspector のページに加わった一文は、Inspector が MCP Apps・Skills・Tasks・Events・Enterprise-Managed Authorization に対応するとしている。2026年12月17日に取得した公開中のページでは、この行の MCP Apps・Enterprise Auth・Skills・Tasks・Events の 5 列にチェックマークがあり（Client Credentials は空）、Partial から対応への書き換えとみられる。Enterprise Auth・Tasks・Events のチェックマークが今回付いたものかどうかは、`llms-full.txt` からは分からない
  - `llms-full.txt` の上で MCP Apps の列に文字の記入（Partial）があるクライアントは、Kiro と Cherry Studio の 2 つになった
- Tool Annotations Charter の Membership の表で、Matt Carey（Participant）の所属が Cloudflare から Anthropic になった — [Tool Annotations Charter](https://modelcontextprotocol.io/community/interest-groups/tool-annotations#membership)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-10.md](./archives/latest/2026-12-10.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-10.md](./archives/latest-detail/2026-12-10.md)

<!--
base_commit: ebb99d1c259eeb6e7b40dcd7b237a24c36ddf1ee
head_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
generated_at_full: 2026-12-17T15:38:32+09:00
-->
