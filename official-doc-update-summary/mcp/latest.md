---
対象期間: 2026年12月10日 〜 2026年12月16日
作成日: 2026-12-16
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 6 回（2026年12月12日〜17日の実行分）で、MCP の入力ファイルに差分が出たのは 12月17日の実行分の本文 `llms-full.txt` だけでした（追加 291 行・削除 44 行、索引 `llms.txt` は変更なし）。差分のあった 14 ページのうち 11 ページが MCP Inspector の文書で、50 行以上が変わったのは Inspector の CLI client・Web client・Authorization の 3 ページです。

主要なものを以下に挙げます。

1. MCP Inspector の CLI・mcpdo・TUI・Web の各クライアントが Events 拡張を扱えるようになった（modern の接続のみ。Web は webhook の受け口も持つ）
2. Inspector が DPoP の送信者制約付きトークンに対応し、サーバーごとに有効にできるようになった
3. Inspector の CLI で `--tool-arg` の値の型をツールの入力スキーマで決めるようになり（文字列のプロパティには `zip=10001` が `"10001"` で届く）、終了コード 12〜14 が加わった
4. Inspector の Security に、テスト対象のサーバーを信頼できない入力として扱う防御の節と、1.x 系が 2027年01月01日にサポート終了となる注記が加わった
5. SDKs の表で Swift SDK が Tier 3 から Tier 1 になった
```

## ハイライト

1. [**Inspector の各クライアントが Events 拡張を扱えるようになった**](./latest-detail.md#1-inspector-の各クライアントが-events-拡張を扱えるようになった):  
  CLI に `events/list`・`events/poll`、mcpdo に `events/list`・`events/poll`・`events/stream`、TUI と Web に Events タブが加わった。Events 拡張（`io.modelcontextprotocol/events`）は仕様のリビジョン `2026-07-28` 以降にしか無いため、modern の接続でだけ使える。Web は poll・push・webhook で購読でき、webhook は Inspector 自身が受け取れる（公開の `https` のアドレスはトンネルなどで用意する）。
2. [**Inspector が DPoP の送信者制約付きトークンに対応した**](./latest-detail.md#2-inspector-が-dpop-の送信者制約付きトークンに対応した):  
  Authorization に DPoP（RFC 9449。MCP では SEP-1932 で採用）の節が加わった。既定では無効で、サーバーごとに Web の Server Settings・CLI の `--dpop`・`mcpdo connect --dpop`・TUI の Auth タブ・カタログの `"oauth": { "dpop": true }` で有効にする。サーバーごとに ES256 の鍵を作り、秘密鍵は secret store に置く。
3. [**CLI でツールの引数の型をスキーマで決めるようになり、終了コードが 3 つ増えた**](./latest-detail.md#3-cli-でツールの引数の型をスキーマで決めるようになり終了コードが-3-つ増えた):  
  `--tool-arg` は、値を JSON として解釈できれば先にそうする方式から、ツールの入力スキーマで型を決める方式に変わった。文字列のプロパティには `zip=10001` が `"10001"` で届き、型に合わない値は使い方の誤り（終了コード `1`）になる。終了コードに `12`（`fetch_refused`）・`13`（`skills_empty`）・`14`（`server_exited`）が加わり、`1`・`3`・`5` の説明も細かくなった。
4. [**テスト対象のサーバーを信頼できない入力として扱う防御と 1.x 系の終了日が書かれた**](./latest-detail.md#4-テスト対象のサーバーを信頼できない入力として扱う防御と-1x-系の終了日が書かれた):  
  Security に「Servers under test are untrusted input」の節が加わった。OAuth のリクエストをクラウドのメタデータのアドレスに向けさせない宛先ガード、端末の制御文字のエスケープ、MCP Apps のサンドボックスなどが並ぶ。ページ冒頭には、この説明は v2 のもので、1.x 系はセキュリティ修正だけを受けて 2027年01月01日にサポート終了する、という注記が付いた。
5. [**Swift SDK が Tier 3 から Tier 1 になった**](./latest-detail.md#5-swift-sdk-が-tier-3-から-tier-1-になった):  
  SDKs の Available SDKs の表で、Swift の行が Tier 3 から Tier 1 になり、Ruby の次に移った。Tier 1 の SDK は 6 つから 7 つになった。

## 新規追加されたページ

今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。

## 大幅に更新されたページ

- [**Authorization**](./latest-detail.md#1-authorization) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/authorization#dpop-sender-constrained-tokens)):  
  MCP Inspector の認可のページ。164 行から 206 行になった。DPoP・OAuth のリクエストへの custom headers・issuer の検査・enterprise-managed authorization の 4 つの節が加わり、Web の callback の path を変えられるようになったことや、トークンの失効の条件が書かれた（追加 50 行・削除 8 行。詳細はハイライト 2 参照）。
- [**CLI client**](./latest-detail.md#2-cli-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli#exit-codes-and-error-envelopes)):  
  268 行から 328 行になった。Events の節、`--tool-arg` のスキーマによる型付け、method 固有のフラグの検査、`-q`・`--output`・`--completion` の説明、終了コード 12〜14 などが加わった（追加 69 行・削除 9 行。詳細はハイライト 1・2・3 参照）。
- [**Web client**](./latest-detail.md#3-web-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/web#client-settings)):  
  212 行から 260 行になった。Events・Client Settings・Clearing OAuth state・Run history・One held connection per tab の 5 つの節が加わり、Server Settings の OAuth の設定項目と、Network での認証情報の伏せ方が書き足された（追加 54 行・削除 6 行。詳細はハイライト 1・2・4 参照）。

## 軽微な更新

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

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-10.md](./archives/latest/2026-12-10.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-10.md](./archives/latest-detail/2026-12-10.md)

<!--
base_commit: ebb99d1c259eeb6e7b40dcd7b237a24c36ddf1ee
head_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
generated_at_full: 2026-12-17T15:38:32+09:00
-->
