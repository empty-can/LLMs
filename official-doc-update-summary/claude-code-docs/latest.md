---
対象期間: 2026年12月16日 〜 2026年12月17日
作成日: 2026-12-17
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、Claude apps gateway の 6 ページが大きく書き直され、グループごとの費用を記録する手順や AWS GovCloud (US) で使う手順が載りました。changelog には v2.1.352（112 項目）が加わっています**。差分に現れたのは 58 ページ（changelog を含む）で、新しいページはありません。50 行以上変わった既存のページは、changelog を除いて 12 です。

主要なものを以下に挙げます。

1. Claude apps gateway の 6 ページが大きく書き直され、グループごとの費用を記録する手順（ゲートウェイと開発者のパソコンの両方で v2.1.327 以降）、AWS GovCloud (US) で使う手順、データベースなしで設定ファイルを確かめる `--check config` などが載った
2. 管理設定でサンドボックスを必須にした組織では、Claude Desktop v5.1231.0 以降で iOS シミュレーターの Claude のツールがオフになると書かれ、`allowMobileSimulatorToolsOutsideSandbox` で使い続ける手順ができた
3. Claude Models on Google Cloud (Anthropic managed) で、Opus 5.5 と Fable 5.2 の fast mode が使えるようになった（v2.1.352 以降。Claude Desktop の Code タブでは使えない）
4. Claude Approvals で、保護されたファイルを変える push の後に前の承認を数えないようにする手順と、1 つのプルリクエストに効くポリシーファイルの上限（64 ファイル・合計 1 MiB）が載った
5. changelog に v2.1.352 が加わった（`/code-review --stack`、MCP ツールの 1 つのパラメーターに効く deny と ask のルール、管理設定の `pluginRedirects`、self-hosted の runner の breaking な変更 2 つ、前の版で起きた不具合の修正 5 つなど）
```

## ハイライト

1. [**Claude apps gateway の 6 ページが大きく書き直された**](./latest-detail.md#1-claude-apps-gateway-の-6-ページが大きく書き直された):  
  設定・デプロイと運用・支出上限・AWS・Google Cloud・概要の 6 ページで計 1,254 行が変わりました。グループごとの費用を記録する手順、AWS GovCloud (US) で使う手順、`--check config` などが載り、トラブルシューティングは 6 つの表に分かれました
2. [**サンドボックスを必須にした組織でも iOS シミュレーターのツールを使えるようになった**](./latest-detail.md#2-サンドボックスを必須にした組織でも-ios-シミュレーターのツールを使えるようになった):  
  管理設定でサンドボックスを必須にすると、Claude Desktop v5.1231.0 以降では iOS シミュレーターの Claude のツールがオフになります。`allowMobileSimulatorToolsOutsideSandbox` を `true` にすると使い続けられます
3. [**Claude Models on Google Cloud で fast mode が使えるようになった**](./latest-detail.md#3-claude-models-on-google-cloud-で-fast-mode-が使えるようになった):  
  Claude Models on Google Cloud (Anthropic managed) で、Opus 5.5 と Fable 5.2 の fast mode が使えるようになりました（v2.1.352 以降）。Claude Desktop の Code タブでは使えません
4. [**Claude Approvals で保護されたファイルの変更後に前の承認を数えない手順が載った**](./latest-detail.md#4-claude-approvals-で保護されたファイルの変更後に前の承認を数えない手順が載った):  
  `reuse` で承認を引き継ぐポリシーでも、保護されたファイルを変える push の後は前の承認を数えないようにする規則の書き方が載りました。1 つのプルリクエストに効くポリシーファイルの上限も加わっています
5. [**changelog に v2.1.352 が加わった**](./latest-detail.md#5-changelog-に-v21352-が加わった):  
  v2.1.352（2026年12月17日）の 112 項目です。self-hosted の runner の breaking な変更が 2 つあり、前の版で起きた不具合の修正が 5 つあります

## 新規追加されたページ

（今回の差分に新規追加されたページはありません）

## 大幅に更新されたページ

- [**Claude apps gateway 設定**](./latest-detail.md#1-claude-apps-gateway-config-に-govcloud-や設定の確認の手順が載った) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-config#aws-govcloud-us) / [English](https://code.claude.com/docs/en/claude-apps-gateway-config#aws-govcloud-us)):  
  `claude-apps-gateway-config` の 555 行（追加 330・削除 225）。AWS GovCloud (US)・オブジェクトの一覧からのグループの読み取り・IdP へのホスト名での接続の節と、`--check config` が載りました。料金の上書きとテレメトリーの節も分かれています
- [**Claude apps gateway のデプロイと運用**](./latest-detail.md#2-claude-apps-gateway-deploy-のトラブルシューティングが-6-つの表に分かれた) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#troubleshooting) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#troubleshooting)):  
  `claude-apps-gateway-deploy` の 270 行（追加 176・削除 94）。トラブルシューティングが 6 つの h3 の表に、IdP の設定が 4 つの h3 に分かれ、ロードバランサーの設定と SSRF の防御の節ができました
- [**Champion kit**](./latest-detail.md#3-champion-kit-の本文が-claudedev-に移った) ([English](https://code.claude.com/docs/en/champion-kit)):  
  `champion-kit` の 184 行（追加 1・削除 183）。本文が外れ、claude.dev の Champion kit へのリンク 1 行になりました
- [**AWS に Claude apps gateway をデプロイする**](./latest-detail.md#4-claude-apps-gateway-on-aws-の手順と表が整理された) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-on-aws#troubleshooting) / [English](https://code.claude.com/docs/en/claude-apps-gateway-on-aws#troubleshooting)):  
  `claude-apps-gateway-on-aws` の 135 行（追加 77・削除 58）。h3「Container metrics」と「Spend」が外れ、`setup.sh` で入力が要る場面と、推論プロファイルが要るモデルのエラーの行が加わりました
- [**Claude apps gateway の支出上限**](./latest-detail.md#5-claude-apps-gateway-spend-limits-にグループごとの費用の記録が載った) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-spend-limits#log-spend-by-group) / [English](https://code.claude.com/docs/en/claude-apps-gateway-spend-limits#log-spend-by-group)):  
  `claude-apps-gateway-spend-limits` の 119 行（追加 97・削除 22）。グループごとの費用を記録する h2 と、グループの合計から費用が欠けるときの h3 ができました
- [**Amazon Bedrock、Claude Platform on AWS、Google Cloud、Microsoft Foundry 向け Claude アプリゲートウェイ**](./latest-detail.md#6-claude-apps-gateway-の説明が短く整理された) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway#prerequisites) / [English](https://code.claude.com/docs/en/claude-apps-gateway#prerequisites)):  
  `claude-apps-gateway` の 115 行（追加 51・削除 64）。説明が短くなり、Postgres の TLS の推奨が `sslmode=verify-full` に、1M のコンテキストの既定のモデルに Haiku 5.5 が加わりました
- [**Claude Desktop での SSH セッション**](./latest-detail.md#7-desktop-ssh-に離れている間の質問を減らす節ができた) ([日本語](https://code.claude.com/docs/ja/desktop-ssh#reduce-permission-prompts-and-questions) / [English](https://code.claude.com/docs/en/desktop-ssh#reduce-permission-prompts-and-questions)):  
  `desktop-ssh` の 111 行（追加 53・削除 58）。離れている間の許可のプロンプトと質問を減らす h3 ができ、接続の手順と新しいホストの鍵の確かめ方が短くなりました
- [**本番環境へのセルフホスト環境のデプロイ**](./latest-detail.md#8-self-hosted-environments-deploy-の-auto-モードの手順に注意が加わった) ([日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#update-runners-for-auto-mode) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#update-runners-for-auto-mode)):  
  `self-hosted-environments-deploy` の 61 行（追加 36・削除 25）。auto モードのサーバー側の確認に移る手順に、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を外す場合などが加わりました。停止の時間の説明は整理されています
- [**Google Cloud に Claude apps gateway をデプロイする**](./latest-detail.md#9-claude-apps-gateway-on-gcp-でリージョンと信頼するプロキシの説明が変わった) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-on-gcp#deploy-the-gateway) / [English](https://code.claude.com/docs/en/claude-apps-gateway-on-gcp#deploy-the-gateway)):  
  `claude-apps-gateway-on-gcp` の 60 行（追加 30・削除 30）。アップストリームの `region` に `global` を選べると書かれ、`trusted_proxies` にロードバランサーか Ingress の IP アドレスも加える形になりました
- [**Claude Approvals ポリシーファイルリファレンス**](./latest-detail.md#10-approvals-policy-に保護されたファイルの節とプルリクエストごとの上限が加わった) ([日本語](https://code.claude.com/docs/ja/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes) / [English](https://code.claude.com/docs/en/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes)):  
  `approvals-policy` の 59 行（追加 52・削除 7）。ハイライト 4 の節と上限のほか、`pr/approved_by` がボットを数える条件と、作成者が分類器の結果を `error` にできるという警告が加わりました
- [**エンタープライズネットワーク設定**](./latest-detail.md#11-network-config-に-desktop-のローカルのセッションのプロキシの節ができた) ([日本語](https://code.claude.com/docs/ja/network-config#set-a-proxy-or-no_proxy-for-claude-desktop-local-sessions) / [English](https://code.claude.com/docs/en/network-config#set-a-proxy-or-no_proxy-for-claude-desktop-local-sessions)):  
  `network-config` の 56 行（追加 45・削除 11）。組織が Claude Desktop のローカルのセッションにプロキシか `NO_PROXY` を配る h3 ができました（Claude Desktop v1.44121.0 以降）
- [**iOS シミュレータでアプリをテストする**](./latest-detail.md#12-desktop-ios-simulator-にサンドボックスを必須にした場合の節ができた) ([日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox)):  
  `desktop-ios-simulator` の 50 行（追加 46・削除 4）。サンドボックスを必須にした組織で Claude のツールを使い続ける h3 ができ、ツールがオフになる設定ごとの表示が書き分けられました

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `d66b5c1` の 1 回です。内容が変わったのは **58 ページ**（changelog を含む）で、新しいページはありません。以下は、大幅更新の 12 ページを除くページの変更と、changelog に加わった **v2.1.352（2026年12月17日、112 項目。Added 16・Changed 17（うち Removed 1）・Improvements 6・Bug fixes 73）** です。リリースが 1 つだけなので、changelog の各項目には版を併記していません。新着情報（whats-new）のページはありません。

**新機能**

- **クラウド環境のセットアップスクリプトで API キーを使えるようになった**（`cloud-environments` の h3「Use an API key in a setup script」）。呼び出すホストにネットワークのシークレットを加え、コマンドの前に `with-network-secrets` を付けると、`npm` や `curl` のように `HTTPS_PROXY` に従うコマンドの HTTPS の要求にシークレットが付きます。そのコマンドと、パッケージのインストールスクリプトのように、そこから始まるプログラムは、環境のどのシークレットとセッションの GitHub のアクセスも使えると警告されています。スクリプトに `with-network-secrets` があると、新しいセッションごとにスクリプトがまた走ることがあります。シークレットを付けない要求の一覧からは「セットアップスクリプトの要求」が外れ、ほかの組織の API キーを許す設定の名前は **Allow API keys and sign-ins from any organization** になりました — [日本語](https://code.claude.com/docs/ja/cloud-environments#use-an-api-key-in-a-setup-script) / [English](https://code.claude.com/docs/en/cloud-environments#use-an-api-key-in-a-setup-script)
- **claude.ai のチャットを Code タブに移せるようになった**（`desktop` の h3「Move a chat to Claude Code」、少しずつ展開中）。サイドバーのチャットを右クリックして **Move to Claude Code** を選ぶと、新しいローカルのセッションが開き、元のチャットはアーカイブされます（セッションのメニューの **Move back to Chat** で戻せます）。ローカルのセッションのプロンプト欄で `@` を打ってチャットを選ぶと、チャットを残したまま加えられます。Claude Code はチャットの写しをパソコンに保存し、チャットを消しても写しは残ります — [日本語](https://code.claude.com/docs/ja/desktop#move-a-chat-to-claude-code) / [English](https://code.claude.com/docs/en/desktop#move-a-chat-to-claude-code)
- **古い暗号化方式の SSH サーバーへの対処の h3 ができた**（`desktop-ssh-troubleshooting`）。`Claude may stop connecting to <host>` の警告か `Incompatible SSH server` のエラーが出たら、**Details** か **View details** で方式を確かめます。鍵交換なら OpenSSH を更新するか `KexAlgorithms` に `ecdh-sha2-nistp521` を加え、`ssh-dss` の鍵なら Ed25519 の鍵を作り直します — [日本語](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#old-ssh-encryption-methods) / [English](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#old-ssh-encryption-methods)
- **使用量のデータから auto モードの分類器の要求を探す h2 ができた**（`auto-mode-classifier-billing`）。API キー・クラウドのアカウント・Enterprise の `/login` では、v2.1.326 以降、`/usage` と OpenTelemetry の合計に Claude Code 自身の分類器の要求が入ります。`/usage` では分類器のモデル（既定は Claude Sonnet 5）の行、コストとトークンのメトリクスでは `query_source` が `"auxiliary"`、`api_request` イベントでは `"auto_mode"`（v2.1.349 以降）で探します。`monitoring-usage` のコストのカウンターにも、アップグレード後に合計が増えうると書かれました — [日本語](https://code.claude.com/docs/ja/auto-mode-classifier-billing#find-classifier-requests-in-your-usage-data) / [English](https://code.claude.com/docs/en/auto-mode-classifier-billing#find-classifier-requests-in-your-usage-data)
- **アカウントが使えないモデルからの切り替えの h4 ができた**（`model-config` の h4「When a model is not available to your account」）。`Switched to <fallback> because <model> is not available` は、Anthropic API・Amazon Bedrock・Agent Platform・Microsoft Foundry がモデルを拒んだため、別のモデルでやり直したことを示します。失敗させたいなら `CLAUDE_CODE_DISABLE_MODEL_ACCESS_FALLBACK=1` を設定し、設定したチェーンを外します。Amazon Bedrock・Agent Platform・Microsoft Foundry では、v2.1.312 以降、`team-prod` のような Claude Code が知らないデプロイの名前も、自動のフォールバックの元になります。LLM ゲートウェイが独自の文言で `400` か `402` を返しても切り替わることがあり、`errors` の早見表と `env-vars` の説明もこれに合わせて改められました — [日本語](https://code.claude.com/docs/ja/model-config#when-a-model-is-not-available-to-your-account) / [English](https://code.claude.com/docs/en/model-config#when-a-model-is-not-available-to-your-account)
- **フックが受け継ぐ環境変数の h4 ができた**（`hooks` の h4「Environment variables a hook inherits」）。Claude Code は、`OTEL_*` のエクスポーターの変数と `CLAUDE_CODE_OAUTH_TOKEN` をフックの環境から外します（一部の Anthropic の公式プラグインのフックは `ANTHROPIC_AUTH_TOKEN` として受け取ります）。`$CLAUDE_MODEL` という変数はない、という一文は外れました。`StopFailure` の `cloud_credential_error` は、Azure の認証情報では v2.1.317 以降が要ります — [日本語](https://code.claude.com/docs/ja/hooks#environment-variables-a-hook-inherits) / [English](https://code.claude.com/docs/en/hooks#environment-variables-a-hook-inherits)
- **Anthropic が保存した手元のセッションの写しを消せるようになった**（`data-usage`）。claude.ai の **Settings** で **Delete sessions stored by Anthropic** を探して **Delete** を選ぶと、自分のパソコンで claude.ai のアカウントで走らせたセッションの写しの削除を頼めます。Remote Control のための写しは、クラウドのセッションと同じように消します — [日本語](https://code.claude.com/docs/ja/data-usage#data-retention) / [English](https://code.claude.com/docs/en/data-usage#data-retention)
- **Agent SDK の結果が失敗かどうかを `is_error` で見分けるようになった**（`agent-sdk/agent-loop`・`agent-sdk/typescript`・`headless`）。サインインの失敗やレート制限のような API の要求の失敗で終わると、`subtype` は `success` のまま `is_error` が `true` になり、`result` にはエラーの文が入ります（空のこともあります）。例のコードも `is_error` を先に確かめる形になりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/agent-loop#handle-the-result) / [English](https://code.claude.com/docs/en/agent-sdk/agent-loop#handle-the-result)
- **Agent SDK の `TaskCreate` の結果に `description` が加わった**（`agent-sdk/python`・`agent-sdk/typescript`・`agent-sdk/todo-tracking`）。Claude Code が保存したタスクの説明で、Python Agent SDK 0.2.177 以降、`cli_path` を設定するなら Claude Code v2.1.317 以降が要ります。ないときは、ストリームの `tool_use` の入力を使います。TypeScript の `cloud_credential_error` は Azure の認証情報も含むようになりました（Azure は v2.1.317 以降） — [日本語](https://code.claude.com/docs/ja/agent-sdk/python#taskcreate) / [English](https://code.claude.com/docs/en/agent-sdk/python#taskcreate)
- **`modelPricing` で 5 分と 1 時間のキャッシュの書き込みの料金を分けられるようになった**（`settings-reference`・`costs`）。`overrides` の行が `cacheWrite` の代わりに `cacheWrite5m` と `cacheWrite1h` を取り（古い `cacheWrite` は設定されていない方を埋めます）、Haiku 5.5 の長いプロンプトの料金を `longPrompt` で書けます（どちらも v2.1.334 以降）。`costs` の手順も、設定を書く・管理設定で配る・読み込まれたか確かめる、の 3 つに整理されました — [日本語](https://code.claude.com/docs/ja/settings-reference#fields-for-modelpricing) / [English](https://code.claude.com/docs/en/settings-reference#fields-for-modelpricing)
- Added: `/code-review --stack`。積み重ねたブランチとその下のブランチを 1 回でレビューし、指摘をブランチごとにまとめます。`--comment` を付けると、各指摘はそのブランチのプルリクエストに付きます
- Added: 設定ファイルで、`mcp__github__create_pull_request(repo:acme*)` のように MCP ツールの 1 つのパラメーターに効く deny と ask のルール
- Added: 管理設定の `pluginRedirects`。組織が、利用者をあるプラグインから、自分たちが管理するマーケットプレイスの検証済みの写しへ移せます。有効かどうかと秘密でないオプションは引き継がれます
- Added: `/diff` のタブ。`/add-dir` で加えたものなど、セッションのリポジトリーごとに分かれます。複数のリポジトリーを含むフォルダーで始めたセッションでも `/diff` を使えます
- Added: `sandbox.network.allowLocalPorts`。macOS のサンドボックスのコマンドが、特定の localhost のポートにつなげるようにします
- Added: Claude Models on Google Cloud (Anthropic managed) の fast mode（`/fast`）。Claude Desktop を除き、Opus 5.5 と最新の Fable で使え、拒まれたら標準の速度に戻ります（詳細はハイライト 3 参照）
- Added: `OTEL_LOG_TOOL_NAMES`。OpenTelemetry のツール・`skill_activated`・`plugin_loaded` のイベントに、ツールの入力は含めずに MCP・スキル・プラグインの名前を記録します
- Added: `/claude-api` スキルの Rust。Rust のプロジェクトでは、cURL を勧める代わりに Anthropic SDK for Rust を使います
- Added: `CLAUDE_CONFIG_DIR` が `~` で始まるときの起動時の警告。`~` は展開されないので、プロジェクトごとに別の設定フォルダーができてしまいます
- Added: `/doctor` と `claude doctor` の警告。macOS のファイル監視のサービスがメモリーを使いすぎているときと、起動ファイルなしでもシェルの起動が遅いときに出ます
- Self-hosted runner: Added: ログの警告。壊れた `managed-mcp.json`、不正な管理設定、`settings.json` の `mcpServers`（そこでは無視されます）、ホストの MCP サーバーが失敗するかサインインを求めるときに出ます
- [VSCode] Added: サインインが切れる前の 3 日間に出る警告と、サインインし直すリンク
- [Claude Code on the web] Added: クラウドのセッションに選んだ GitHub のリポジトリーに、自分の GitHub アカウントがアクセスか push をできないかもしれないときの警告
- [Claude Code on the web] Added: 一部の Team と Enterprise のメンバー向けの、クラウドのセッションの設定の GitHub の手順の「Skip for now」ボタン。これまでは GitHub をつながないと先に進めませんでした
- [Claude Tag] Added: Slack での effort の指定。`!effort xhigh` のように `!effort` とレベルを付けて Claude をメンションすると、そのスレッドでどれだけ力を入れるかが決まります
- [Claude Tag] Added: アクセスバンドルの許可するドメインのパスのパターン。管理者がドメインの一部のパスだけを許せます

**機能改善**

- **Claude Approvals の周辺のページの手直し**（`approvals-classifiers`・`approvals-setup`・`approvals-github-rules`・`approvals-troubleshooting`・`approvals-pull-requests`・`admin-setup`）。分類器が読めるものにコミットメッセージが加わり、コミットメッセージを読んだ実行の後はどの push でも次の実行が始まりうると書かれました。チェックを必須にするのは、既定のブランチにルートのポリシーファイルがあるか、組織のポリシーの規則が当たるリポジトリーだけにします（ほかでは必須のチェックがマージを止めうる）。別の設定リポジトリーを選ぶか組織のポリシーをオフにできるのは、Claude の組織の Owner だけになりました（これまでは Admin か Owner）。GitHub のアカウントのリンクを外す前に、そのリポジトリーで Approvals をオフにするよう加わっています — [日本語](https://code.claude.com/docs/ja/approvals-classifiers#what-a-classifier-run-can-read-and-change) / [English](https://code.claude.com/docs/en/approvals-classifiers#what-a-classifier-run-can-read-and-change)
- **リポジトリーの API キーでサーバー管理の設定が外れうると載った**（`server-managed-settings`・`managed-settings`・`permissions`）。リポジトリーの `.claude/settings.json` の `env` に Console の組織の `ANTHROPIC_API_KEY` があると、セッションがそれまでのサーバー管理の設定を使わなくなることがあります。防ぐには、デバイスの管理で `forceLoginOrgUUID` か `forceLoginMethod` を配ります。`permissions` の管理設定の段落も、開発者が一部の値を変えたり足したりできること、サーバー管理の設定はクライアント側の制御であることを述べる形になりました — [日本語](https://code.claude.com/docs/ja/server-managed-settings#security-considerations) / [English](https://code.claude.com/docs/en/server-managed-settings#security-considerations)
- **ゲートウェイのサインインだけを使う条件が箇条書きになった**（`authentication`）。ターミナルか IDE から始めること、管理設定が `forceLoginMethod` を `"gateway"` にするか `forceLoginGatewayUrl` を設定していること、変数でクラウドのプロバイダーを選んでいないこと、の 3 つです。他社のクラウドでチームを設定する 3 つの手順は 1 段落になりました — [日本語](https://code.claude.com/docs/ja/authentication#authentication-precedence) / [English](https://code.claude.com/docs/en/authentication#authentication-precedence)
- **フックや Bash のコマンドの中の `claude -p` の認証の説明が加わった**（`env-vars`）。そうした `claude -p` は、環境のスクラブをオフにしていても `CLAUDE_CODE_OAUTH_TOKEN` を受け継がないので、`Not logged in` で失敗するなら、そのフックかコマンドで `ANTHROPIC_API_KEY` のような認証情報を設定します — [日本語](https://code.claude.com/docs/ja/env-vars#what-the-subprocess-environment-scrub-removes) / [English](https://code.claude.com/docs/en/env-vars#what-the-subprocess-environment-scrub-removes)
- **トレースの文脈を渡す先の説明が改められた**（`monitoring-usage`・`env-vars`）。`traceparent` は、Anthropic API と、`ANTHROPIC_AWS_BASE_URL` を設定していない Claude Platform on AWS への会話とサブエージェントの要求に付きます。Amazon Bedrock・Agent Platform・Microsoft Foundry などでは `CLAUDE_CODE_PROPAGATE_TRACEPARENT=1` で付けます。`TRACEPARENT` を受け取るローカルのコマンドに、ステータスラインのコマンドも挙がりました。ツールのスパンの表から `result_tokens` が外れています — [日本語](https://code.claude.com/docs/ja/monitoring-usage#traces-beta) / [English](https://code.claude.com/docs/en/monitoring-usage#traces-beta)
- **管理されたポリシーの設定を読めないときの対処が書き分けられた**（`errors` の「Unable to read managed policy settings」）。`Reading them timed out` か `The read did not finish` ならやり直し、続くなら管理者に連絡します。macOS では、正しいプロファイルでも `plutil timed out after 5 seconds` が出ることがあります。v2.1.321 より前は、`plutil did not finish converting it` が時間切れを意味することがあり、v2.1.321 以降は原因を示し、時間切れの後にもう一度読みます。作業ディレクトリーの外への書き込みを止めるメッセージは、「設定を外して Claude Code を再起動する」で終わるようになりました（v2.1.347 より前は「remove that setting」で終わります） — [日本語](https://code.claude.com/docs/ja/errors#unable-to-read-managed-policy-settings) / [English](https://code.claude.com/docs/en/errors#unable-to-read-managed-policy-settings)
- **圧縮の後に戻るファイルの説明が変わった**（`context-window`）。v2.1.345 以降、Claude は最近変えた最大 5 つのファイルのパスだけを受け取り、必要なら読み直します（これまでは、ファイルの中身かパスを受け取ると書かれていました）。`/compact` の後の例も 17,095 トークンから 10,195 トークンになっています — [日本語](https://code.claude.com/docs/ja/context-window#what-survives-compaction) / [English](https://code.claude.com/docs/en/context-window#what-survives-compaction)
- **重要なパスの削除の扱いが書き分けられた**（`permission-modes`）。`auto` モードでは、許可のプロンプトを出せないとき（ターミナルの外、プロセス内のチームメイト、バックグラウンドで始めたサブエージェントなど）に拒みます。`bypassPermissions` では、そうしたチームメイトとサブエージェントのプロンプトにカウントダウンが付きません — [日本語](https://code.claude.com/docs/ja/permission-modes#critical-path-removals-in-each-permission-mode) / [English](https://code.claude.com/docs/en/permission-modes#critical-path-removals-in-each-permission-mode)
- **Claude apps gateway でのバックグラウンドのタスクのモデルが改められた**（`llm-gateway-protocol`）。既定の Haiku のモデルを使い、`availableModels` が既定の Haiku を省くか `deniedModels` に挙げているときはメインのモデルを使います。v2.1.295 より前はメインのモデルでした — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#requests-and-defaults-by-connection-method) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#requests-and-defaults-by-connection-method)
- **auto モードの拒否を allow のルールで直す例が加わった**（`auto-mode-config`）。「Deploying `my-app` to staging is allowed」のような `autoMode.allow` の項目を、分類器が読む設定（ふつうは `~/.claude/settings.json`）に書き、組み込みの規則を残すなら `"$defaults"` も入れます。プロジェクトの `CLAUDE.md` や自動メモリーがすでに許していても、分類器はそれを承認とみなさないことがあるので、項目を加えます — [日本語](https://code.claude.com/docs/ja/auto-mode-config#fix-a-policy-denial) / [English](https://code.claude.com/docs/en/auto-mode-config#fix-a-policy-denial)
- **`disableRemoteControl` を社員のパソコンだけに配ったときの注意が加わった**（`settings-reference`）。Desktop の SSH のセッションでは Claude Code がリモートマシンで走り、そのマシンの設定を読むので、Remote Control につながることがあります。`fallbackModel` の説明からは、チェーンがないときの動きの一文が外れました — [日本語](https://code.claude.com/docs/ja/settings-reference#disableremotecontrol) / [English](https://code.claude.com/docs/en/settings-reference#disableremotecontrol)
- **Agent Platform の設定の手直し**（`google-vertex-ai`）。`ANTHROPIC_VERTEX_BASE_URL` の例が `https://aiplatform.googleapis.com/v1` になり、`ENABLE_TOOL_SEARCH=false` の一文と、専用の GCP のプロジェクトを勧める注記が外れました — [日本語](https://code.claude.com/docs/ja/google-vertex-ai) / [English](https://code.claude.com/docs/en/google-vertex-ai)
- Changed: Claude apps gateway の既定のモデルの更新。古い Opus か Sonnet にとどまるには、`ANTHROPIC_DEFAULT_OPUS_MODEL` か `ANTHROPIC_DEFAULT_SONNET_MODEL` を設定します
- Changed: `claude -p` と VS Code の `/code-review`。Opus 5.5 と Fable で effort が max 未満なら、見落としたバグを探し、軽微な指摘を隠します。`--include-nits` か `--include-pre-existing` で表示します
- Changed: auto モードの再帰的な削除。安全確認が問題とした削除は、ask のルールが当てはまっていても止めます（止めたコマンドを許せる場面でのこと）。やり直しを許すと、そのルールのプロンプトが開きます
- Changed: フルスクリーンのスクロールの加速。Terminal.app・Ghostty・Rex では既定でオフになりました。戻すには `wheelScrollAccelerationEnabled` を `true` にします
- Changed: 1 分を超えて走っているコマンド。サブエージェントからメッセージがあるとバックグラウンドへ移ります。Bedrock・Vertex・Foundry か、テレメトリーがオフのときのことで、`claude -p` と self-hosted の runner は除きます
- Changed: `PostToolUse` フック。この方法で移ったコマンドについては、出力のない成功を受け取ります。`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` で避けられますが、バックグラウンドのタスクがすべてオフになります
- Changed: 独自の証明書か TLS の設定をした Pro・Max・Ultra のセッション。一部のモデルへの要求が `/v1/messages/` の下のパスを使います。プロキシのルールは `/v1/messages` の前方一致にします
- Changed（予告。2027年1月5日以降）: プロキシか独自の CA の後ろにある有料のサブスクリプションすべてで、一部の要求が `/v1/messages/` の下のパスに送られます。プロキシのルールは `/v1/messages` の前方一致にします
- Changed: Remote Control・VS Code・Claude Desktop のセッションの MCP サーバーのイベントの購読。30 分で終わらなくなりました
- Changed: `claude remote-control` と `claude ultrareview` のフォルダーを信頼するかの質問。No から始まるメニューになりました
- Changed: `claude plugin list --json`。プラグインの `.mcpb` か `.dxt` のサーバーにも、ほかのプラグインのサーバーと同じく `${user_config.*}` のプレースホルダーを示します
- Changed: Artifact ツール。公開できるページとファイルの大きさが 23 MiB から 32 MiB になりました
- Changed: 他社のプロバイダーの Claude Desktop の Claude タブの自動圧縮。Sonnet 5.5 と Haiku 5.5 では 500K の枠になりました（これまでは 1M）。管理者は `autoCompactWindow` で変えられます
- Removed: MCP サーバーの実験的な `CLAUDE_CODE_ENABLE_XAA` のサインイン（`claude mcp xaa`・`--xaa`・`oauth.xaa`・`xaaIdp`）。これらのサーバーは `/mcp` のふつうの OAuth のサインインを使います
- Self-hosted runner: Changed: （breaking）ログの文言。`may be severed` と `NOT reaching the child` がなくなったので、`NOT delivered` か `never acked` を含む `WARNING` の行を見るようアラートを直します
- Self-hosted runner: Changed: （breaking）ワークスペースを信頼した `EnterWorktree`。サブモジュールや、セッションの開始時になかったリポジトリーを拒みます。`cd` を使うか、ラッパーに `--add-dir <path>` を加えます
- [Claude Code on the web] Changed: 組織がモデルをオフにしたスケジュールタスク。たとえば Sonnet のタスクは、Opus に切り替わらず、ふつうは許された最新の Sonnet で走ります
- Improved: 最近の macOS での信頼性。ターミナルに文字を貼ると、システムがセッションを終わらせることがありました
- Improved: Claude apps gateway の後ろの `/model`。ゲートウェイが提供する Opus・Sonnet・Haiku の版を示します
- Improved: `/mcp`。承認待ちか拒否されたプロジェクトの `.mcp.json` のサーバーを、それぞれの対処とともに一覧します
- Improved: Bedrock・Vertex・Foundry・ゲートウェイの auto モード。サブエージェントの操作の安全確認が、最近のメッセージを読むようになりました
- Improved: macOS と Linux のサンドボックスの Node の `fetch` と `https`。許可したホストに届かないとき、`NODE_USE_ENV_PROXY=1` でやり直すよう Claude に伝え、サンドボックスの自動許可もそれを受け入れます
- Windows: Improved: Grep と Glob の速さ。1 つの検索プロセスを使い回します（Bedrock・Vertex・Foundry でも）。やめるには、`rg` を `PATH` に置いて `USE_BUILTIN_RIPGREP=0` を設定します

**バグ修正**

- `/compact` の後に別のサイトを頼むと、Claude in Chrome が入力中のページを前より頻繁に置き換える問題を修正（2.1.349 で起きた不具合）
- git のリポジトリーであるホームフォルダーの下で、git のコマンドが毎回尋ねる問題を修正。プロンプトに、そのリポジトリーを信頼して質問を終わらせるコマンドが出ます（2.1.349 で起きた不具合）
- `CLAUDE_CODE_SHELL` がふつうの `sh` を起動するラッパーのスクリプトのとき、Bash の出力に `builtin: not found` の行が出る問題を修正（2.1.348 で起きた不具合）
- `X=1; ls` のようなシェルの変数を設定する Bash のコマンドが、セッションの初めに短い間許可を求める（`-p` では拒まれる）問題を修正（2.1.333 で起きた不具合）
- ダウンロードが途中で切れたとき、npm の更新が、動いていた Claude Code を起動しないものに置き換える問題を修正
- ヘッドレス・SDK・クラウドのセッションが、空のメッセージやバックグラウンドのジョブの報告の後などに再開すると、前の会話を失う問題を修正
- Claude の作業中に `/clear` の後に送ったメッセージが失われる問題を修正
- コマンドか編集が始まった後に Esc を押すと、拒否されたと Claude に伝わり、同じ作業を 2 回することがある問題を修正
- ワークフローのエージェントが、使用量の上限のリセット後か、ワークフローを再開したときに最初からやり直す問題を修正。止まったところから続けられるようになりました
- `claude -p` の結果が Claude の答えの最後の部分だけになるか、返答が thinking で終わると空になる問題を修正（anthropics/claude-code#117290、anthropics/claude-code#117229）
- worktree を消すと、その中にマウントしたディスクかフォルダーのファイルも消える問題を修正（Linux と WSL）
- `claude purge` が、`my-app` を消すときの `my_app` のように、似たパスの別のプロジェクトのセッションを消す問題を修正。2 つが共有するメモリーは引き続き消えます
- `←`・`/background`・終了のダイアログでセッションをバックグラウンドに移すと、ディスクに保存していない会話が失われる問題を修正。セッションは開いたままになり、理由を示します
- `claude --bg --resume <id>` で作ったバックグラウンドの写しが、最初のターンの前に再起動すると会話を失う問題を修正
- Bedrock・Vertex・Foundry・ゲートウェイと、テレメトリーがオフのときに、とても長いメッセージが 1 つあるとその後のメッセージがすべて「Prompt is too long」で失敗する問題を修正
- 圧縮のたびにすべてのツールの呼び出しの一覧を保存していたため、とても長いセッションのトランスクリプトが数 GB 増え、再開が遅くなる問題を修正
- Claude Desktop のセッションが `~/.claude.json` のサインイン中のアカウントを上書きし、同じマシンのターミナルか VS Code のセッションが別のアカウントか組織に切り替わることがある問題を修正
- ほかのプログラムが Claude Code を起動して最初の答えの直後に止めると、ログインの更新中にサインアウトされる問題を修正
- 別のセッションがログインを更新した後に claude.ai から同期したスキルが「Unknown skill」で失敗する問題と、2 つのアカウントか組織でサインインしたパソコンで同期したプラグインが消える問題を修正
- claude.ai でコネクターにサインインし直した後も、新しいセッションでそのコネクターが認証を求めているように示される問題を修正
- Console のキーか `ant auth login` のプロファイルも保存されているとき、期限切れの claude.ai のログインで「This session belongs to another account」が出る問題を修正
- 終わったサブスクリプションが「Your organization has disabled Claude subscription access」と、`/model` では生の「OAuth authentication is currently not allowed」のエラーとして示される問題を修正
- 一部のサブスクリプションのログインが「Claude API」と表示される問題と、自分の支出上限や usage credits の設定なのに組織のせいとするメッセージを修正
- Claude apps gateway のセッションが、ゲートウェイが提供する最新の Opus と Sonnet ではなく、Opus 4.7 と Sonnet 4.6 を既定にする問題を修正
- `ANTHROPIC_BASE_URL` のゲートウェイが最新のモデルを拒むと、Default・`opus`・`sonnet` のモデルが毎ターン失敗する問題を修正。ターンは 1 つ前のモデルに移ります
- エージェントの `model: opus`（ほかのファミリーも）が使えないとき、Claude API・Bedrock・Vertex・Foundry で `claude --agent` が失敗する問題を修正。古いモデルに下がります
- 呼び出しの入力を分けずに一度に送るゲートウェイの後ろで、ツールの呼び出しがパラメーターの欠落で失敗する問題を修正（anthropics/claude-code#117301）
- thinking を許すモデルで `CLAUDE_CODE_EXTRA_BODY` が thinking をオフにするとすべてのプロンプトが失敗する問題と、`thinking` を拒むモデルで WebFetch とプロンプトのフックが失敗する問題を修正（anthropics/claude-code#99832）
- デスクトップアプリ・VS Code・`claude -p`・SDK のバックグラウンドのサブエージェントが、コマンドか Monitor が終わった後も、メインの会話の最初のターンが終わるまで再開しない問題を修正
- Claude が止めたサブエージェントが、コマンドを拒否されたと伝えられたために続きを拒む問題を修正
- Bedrock・Vertex・Foundry か、テレメトリーがオフのとき、止めたサブエージェントが始めたプログラムが動き続ける問題と、ほかのエージェントがメッセージを送った後にサブエージェントの結果が失われる問題を修正
- 止めたチームメイトが、列に並んだツールの呼び出しを走らせ続ける問題を修正
- バックグラウンドのエージェントが走っている間に Claude の質問に答えても、セッションが入力待ちのまま示される問題を修正
- 知らせが待っていたため、Stop を押した直後にクラウドのセッションが勝手にターンを始める問題を修正。知らせは次のターンの後に読まれます
- `/remote-control` のダイアログを開いている間に Remote Control のメッセージに答えない問題と、Claude がサブフォルダーに移った後に Remote Control で返答の中のファイルのリンクが開かない問題を修正
- Claude が自分に予定した起動が、誰も始めていない `/loop` として走ることが多い問題を修正
- `/goal` が「or stop after 20 turns」のようなターンの上限を超えて走るか、その前に止まる問題を修正
- Claude が計画をファイルに保存していないとき plan モードが空の計画の承認を求める問題と、計画を承認すると承認のプロンプトに貼った画像が失われる問題を修正
- 「clear context」で承認した計画が、作業ディレクトリー・モデル・ツール・エージェント・スキルを Claude に伝えずに始まる問題を修正
- `/goal`・`!` のコマンド・MCP のプロンプトの後の最初のターンが、plan モードの指示なしで始まる問題を修正
- クラシックのレンダラーで、`/compact` と自動圧縮が画面のメッセージを消す問題を修正。スクリーンリーダーのモードを除き、スクロールバックに残ります
- macOS と Linux のフルスクリーンで、ファイルの編集の後か、スクロールして離れて戻った後に、スピナーと経過時間が止まる問題を修正
- アクセント付きの文字や、日本語・中国語・韓国語・キリル文字でコマンドかスキルの名前を打つと、`/` のメニューが閉じる問題を修正
- tmux 3.7 で、一部の絵文字の後の文字が欠ける問題と、バックグラウンドのセッションが小さな変化のたびにペイン全体を描き直す問題を修正
- mise を設定しているとき、`source ~/.zshrc` か `source ~/.bashrc` の後に、不明なコマンドのエラーが繰り返される問題を修正
- フォルダーにオンラインだけに保存したファイルがあるとき、macOS の Grep が終わった検索を繰り返し、一致を失うことがある問題を修正
- 管理設定の `PreToolUse` フックが、ツールにない欄を含む `updatedInput` を返すと、組み込みのツールの呼び出しが拒まれる問題を修正
- サーバー管理の設定が有効にしたプラグインが、その設定がキャッシュされていないとき、VS Code とデスクトップアプリで MCP サーバー・スキル・エージェントなしで読み込まれる問題を修正
- 管理設定がキャッシュされていない状態で始まったセッションで、サーバー管理の `autoCompactWindow` が無視される問題を修正。走っているセッションも、管理された枠の変更に従います
- `/reload-plugins` が、起動に失敗したプラグインのローカルの MCP サーバーを再起動しない問題と、プラグインの入力欄でマウスのクリックがカーソルを動かさない問題を修正（anthropics/claude-code#116701）
- `--settings` がサンドボックスをオンにするとき `/sandbox exclude` が拒まれる問題（anthropics/claude-code#98592）と、macOS のサンドボックスが Keychain を止めると `claude doctor` が何も出さない問題を修正
- 新しいメッセージで中断したとき、Claude がメールの送信のようなコネクターの操作を繰り返す問題を修正
- `CLAUDE_CODE_DISABLE_AUTO_MEMORY` か `--safe-mode` で自動メモリーをオフにして再開した会話で、Claude がメモリーを保存し続ける問題を修正
- Opus 5.5 以降のモデルで、危険な `rm` か、繰り返し止められた後の auto モードのプロンプトに No と答えると、コマンドが問題とされた理由を Claude が見られない問題を修正
- 返答の後に空の `content` のユーザーのメッセージが続くと、`claude -p --input-format stream-json` が「This model does not support assistant message prefill」で失敗する問題を修正
- 幅の狭いターミナルで `claude setup-token` がトークンを改行付きで出し、写したトークンでサインインできない問題を修正
- Windows: ウイルス対策・バックアップ・同期のソフトウェアがトランスクリプトのファイルを短くロックすると、会話の履歴からメッセージが失われる問題を修正
- Windows: Monitor か `npm run` を止めた後も、`tail`・`grep`・開発サーバーのようなプログラムが動き続ける問題を修正
- Windows: 作業ディレクトリーの下のフォルダーを探すとき、`src/*.ts` のようなパターンで Glob と Grep が何も見つけない問題を修正
- Windows: バックグラウンドのセッションを開いた後、ウィンドウの大きさを変えるまで、行が 1 行ごとに 1 列ずつ左にずれる問題を修正
- [VSCode] ヘブライ語やアラビア語のように方向の記号を含む文字の、提案された編集を変えた後に「string not found」になる問題を修正（2.1.349 で起きた不具合）
- [VSCode] 別のセッションで別のモードを選んだ後に、読み込み直すか開き直したセッションが Manual のモードから外れる問題を修正
- [VSCode] 検索から開いたもののような、提案された編集の残ったタブに打ったコードが、保存すると失われる問題を修正。そのタブは読み取り専用になりました
- [VSCode] Claude Code のターミナルのタブをクリックしてから差分のタブを閉じて Save を選ぶと、提案された編集が拒否され、自分の変更が失われる問題を修正
- [VSCode] Claude Code の起動中にウィンドウを読み込み直すと一部のプロンプトが失われる問題と、「stopped responding」の知らせが送っていないテキストを隠す問題を修正
- [VSCode] 使用量の上限で止まったチャットが、ウィンドウを読み込み直した後に勝手にターンを始める問題を修正
- [VSCode] 特定のほかの拡張機能を入れていると、チャットが「toUpperCase is not a function」で始まらない問題を修正（anthropics/claude-code#116393）
- [VSCode] リモートのウィンドウを最小化した後に、誤った「Diffs didn't load」の警告と、ツールの呼び出しでの誤ったプラグインの警告が出る問題を修正
- [Claude Code on the web] 何もしていない間に止まったクラウドのセッションで、メッセージの編集・Rewind・サイドチャットがよく失敗する問題を修正。ふつうはセッションを始め直すようになりました
- [Claude Code on the web] 最初のクローンが中断されたとき、一部のクラウドのセッションがリポジトリーなしで始まる問題を修正。ふつうはもう一度クローンします
- [Claude Code on the web] 入力を求める MCP サーバーのフォームが、クラウドのセッションのページを読み込み直すと消えるか、待っている間にセッションを開くと出ない問題を修正
- [Claude Code on the web] Claude がバックグラウンドで始めたビルドかテストを待っている間に、一部のクラウドのセッションがサイドバーで何もしていないように見える問題を修正
- [Code Review] 開いたという知らせを Claude が受け取らないと、一部の新しいプルリクエストがレビューされない問題を修正。直後にラベル・レビュアー・編集を加えると、レビューを始められるようになりました

**その他**

- **ゲートウェイの概要の短縮**（`gateways`）。「This page covers」の一覧と重なる説明が外れ、CI のパイプラインは Amazon Bedrock のようなアップストリームに直接つなぐ、という注記になりました
- **言い回しの手直し**: `code-review`（指摘とチェックの説明）・`devcontainer`（リポジトリーの外で配る方法から MDM が外れ、サーバー管理の設定だけになった）・`web-quickstart`（ネットワークのアクセスが **None** だと公開のレジストリーが止まる）・`troubleshooting`（自動圧縮が繰り返し詰まる原因の説明）・`tools-reference`（Write の前に読む必要の言い方）・`statusline`（費用と経過時間の欄の説明）は、数文の手直しです
- **表示の部品の文字の削除**: `claude-directory` の「Configuration files」と、`plugins/components` の「What goes in a plugin」などの、対話式の説明の部品の見出しの文字が外れました。`permissions` では、許可のプロンプトの画像の URL が替わっています

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-16.md](./archives/latest/2026-12-16.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-16.md](./archives/latest-detail/2026-12-16.md)

<!--
base_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
head_commit: d66b5c189895aadd82365f795ca7149d43c93f6c
generated_at_full: 2026-12-18T15:21:54+09:00
-->
