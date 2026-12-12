---
対象期間: 2026年12月10日 〜 2026年12月11日
作成日: 2026-12-11
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、1 ページだった Bash サンドボックスの説明が、概要・設定・リファレンス・トラブルシューティングの 4 ページに分かれ、組織で必須にするための管理者向けのページも加わりました。`/code-review` を過去のバグで試す `/eval-builder` のページもでき、changelog には v2.1.346（83 項目）が加わっています**。差分に現れたのは 79 ページ（changelog と新規の 5 ページを含む）で、50 行以上変わった既存のページは 4 つです。ほかの多くは、サンドボックスのページへのリンクの付け替えと、数行の言い換えです。

主要なものを以下に挙げます。

1. Bash サンドボックスの説明が 5 ページになった（`sandboxing` は概要だけになり、設定・リファレンス・トラブルシューティング・組織向けのページが新しくできた）
2. `/eval-builder` のページができた。`/code-review` が過去のバグを見つけられるかを確かめ、`REVIEW.md` を調整する（公開ベータ、v2.1.346 以降）
3. changelog に v2.1.346 が加わった（macOS の `sandbox.allowNewRepositories`、Linux のサンドボックスの `bwrap` と `socat` の選び方の breaking な変更、`claude mcp get` が秘密の値を隠すことなど）
4. Team と Enterprise の Owner が、メンバーの個人のクラウド環境をオフにできると載った
5. auto モードでの承認の説明が増えた（スキル・コマンド・サブエージェントのフックの `"allow"` は無視される、`Blocked by auto mode` のプロンプトから許可できるなど）
```

## ハイライト

1. [**Bash サンドボックスの説明が 5 ページに分かれた**](./latest-detail.md#1-bash-サンドボックスの説明が-5-ページに分かれた):  
  `sandboxing` が「Bash sandboxing overview」になり、`sandbox-setup`・`sandbox-reference`・`sandbox-troubleshooting`・`sandbox-admin-config` の 4 ページが新しくできました。`llms.txt` にも「Bash sandboxing」のまとまりができています。概要のページは、Bash サンドボックスはセキュリティの境界ではない、とはっきり書いています
2. [**/eval-builder のページができた**](./latest-detail.md#2-eval-builder-のページができた):  
  過去のプルリクエストで `/code-review` を走らせ、後で直したバグを見つけられたかを点数にします。見逃したバグに合わせて `REVIEW.md` のルールを足し、効いたかを確かめます。Claude Approvals の自前の分類器も試せます（公開ベータ、v2.1.346 以降）
3. [**changelog に v2.1.346 が加わった**](./latest-detail.md#3-changelog-に-v21346-が加わった):  
  v2.1.346（2026年12月11日）の 83 項目です。macOS のサンドボックスでリポジトリーを clone できる `sandbox.allowNewRepositories`、Linux のサンドボックスがシステムの `bwrap` と `socat` を使う breaking な変更、`claude mcp get` が秘密の値を隠すことなどが並びます
4. [**組織が個人の環境をオフにできるようになった**](./latest-detail.md#4-組織が個人の環境をオフにできるようになった):  
  `cloud-environments` に h3「Turn off personal environments」ができました。Owner が共有の環境を既定にしてから **Allow members to create personal environments** をオフにすると、メンバーは組織の共有か self-hosted の環境でしかセッションを始められません
5. [**auto モードでの承認の説明が増えた**](./latest-detail.md#5-auto-モードでの承認の説明が増えた):  
  `permissions` に h3「Hook approvals in auto mode」ができ、スキル・コマンド・サブエージェントの中のフックの `"allow"` を auto モードが無視すると載りました（v2.1.345 以降）。`Blocked by auto mode` のプロンプトから許可する手順と、そのためのキー操作も加わっています

## 新規追加されたページ

- [**Bash サンドボックス化を設定する**](./latest-detail.md#1-sandbox-setup-にオンにする手順と許可の広げ方が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-setup#get-started) / [English](https://code.claude.com/docs/en/sandbox-setup#get-started)):  
  `sandbox-setup`（約 250 行）。2 つのサンドボックスのモードの選び方、`/sandbox` でオンにする手順、動いているかの確かめ方と、フォルダー・ホスト・資格情報の許可の変え方です
- [**Bash サンドボックス化リファレンス**](./latest-detail.md#2-sandbox-reference-に既定で届く範囲と承認の決まり方が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-reference#what-sandboxed-commands-can-reach) / [English](https://code.claude.com/docs/en/sandbox-reference#what-sandboxed-commands-can-reach)):  
  `sandbox-reference`（約 170 行）。既定で届く範囲と隠す資格情報、サンドボックスの外で走るもの、許可のモードごとの扱い、設定を書くファイルです
- [**Bash サンドボックス化のトラブルシューティング**](./latest-detail.md#3-sandbox-troubleshooting-にエラーごとの直し方が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-troubleshooting#find-your-error) / [English](https://code.claude.com/docs/en/sandbox-troubleshooting#find-your-error)):  
  `sandbox-troubleshooting`（約 330 行）。エラーの文言と直し方を結ぶ 27 行の表と、ネットワーク・プログラム・Git とファイル・起動・`/sandbox` のエラーの節です
- [**組織で Bash サンドボックス化を必須にする**](./latest-detail.md#4-sandbox-admin-config-に組織で必須にする手順が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-admin-config#enforce-sandboxing-with-managed-settings) / [English](https://code.claude.com/docs/en/sandbox-admin-config#enforce-sandboxing-with-managed-settings)):  
  `sandbox-admin-config`（約 180 行）。コンピューターの準備、ポリシーの例と試し方、開発者とリポジトリーが緩められる設定の締め方です
- [**/eval-builder でコードレビューをテストして調整する**](./latest-detail.md#5-eval-builder-に評価の進め方と点数の読み方が載った) ([日本語](https://code.claude.com/docs/ja/eval-builder#read-eval-scores) / [English](https://code.claude.com/docs/en/eval-builder#read-eval-scores)):  
  `eval-builder`（約 140 行）。テストセットの作り方、評価の点数（Recall と Noise）の読み方、`REVIEW.md` の調整の手順、Approvals の分類器の試し方です

## 大幅に更新されたページ

- [**Bash サンドボックス化の概要**](./latest-detail.md#1-sandboxing-が概要のページになった) ([日本語](https://code.claude.com/docs/ja/sandboxing#limitations) / [English](https://code.claude.com/docs/en/sandboxing#limitations)):  
  `sandboxing` の 1,239 行（追加 39・削除 1,200）。1,236 行のページが 75 行の概要になり、中身は新しい 4 ページに分かれました
- [**すべての設定**](./latest-detail.md#2-settings-reference-の-sandbox-のキーが書き直された) ([日本語](https://code.claude.com/docs/ja/settings-reference#sandbox-allownewrepositories) / [English](https://code.claude.com/docs/en/settings-reference#sandbox-allownewrepositories)):  
  `settings-reference` の 387 行（追加 227・削除 160）。`sandbox.allowNewRepositories` と `precomputeCompactionEnabled` が加わり、`sandbox` のキーの説明とリンク先が新しいページに合わせて書き直されました
- [**MCP を使用して Claude Code をツールに接続する**](./latest-detail.md#3-mcp-の-mcp-タスクと-mcp-スキルの対象が広がった) ([日本語](https://code.claude.com/docs/ja/mcp#mcp-tasks-in-vs-code-and-desktop) / [English](https://code.claude.com/docs/en/mcp#mcp-tasks-in-vs-code-and-desktop)):  
  `mcp` の 54 行（追加 26・削除 28）。デスクトップアプリの claude.ai のコネクターでも MCP タスクが使えるようになり、MCP スキルは API キーと Console のサインインでもオンになりました
- [**Hooks リファレンス**](./latest-detail.md#4-hooks-の細かな説明が改まった) ([日本語](https://code.claude.com/docs/ja/hooks#reference-scripts-by-path) / [English](https://code.claude.com/docs/en/hooks#reference-scripts-by-path)):  
  `hooks` の 54 行（追加 25・削除 29）。`${CLAUDE_PROJECT_DIR}` が指す場所、`AGENTS.md` での `InstructionsLoaded`、`initialUserMessage` が使われる場面などが改められました

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `5658fc9` の 1 回です。内容が変わったのは **79 ページ**（changelog と新規の 5 ページを含む）です。以下は、新規の 5 ページと大幅更新の 4 ページを除くページの変更と、changelog に加わった **v2.1.346（2026年12月11日、83 項目。Added 9・Changed 11・Improvements 5・Bug fixes 58）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- Bash サンドボックスの新しい 4 ページ（詳細はハイライト 1 参照）
- `/eval-builder` のページ（詳細はハイライト 2 参照）
- 個人の環境のオフ（`cloud-environments`・`web-quickstart`・`claude-code-on-the-web`・`routines`。詳細はハイライト 4 参照）
- auto モードの承認とキー操作（`permissions`・`auto-mode-config`・`keybindings`・`permission-modes`・`hooks-guide`。詳細はハイライト 5 参照）
- **Apple TV と Apple Vision Pro のシミュレーターで試せると載った**（`desktop-ios-simulator` の h2「Test a tvOS or visionOS app」）。Claude Desktop v18.35363.0 以降と、tvOS か visionOS のシミュレーターのランタイムが要ります。Apple TV はリモコンのボタンかキーボードで、Apple Vision Pro はクリックとドラッグ、**Look** と **Move** のパッドで操ります — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#test-a-tvos-or-visionos-app) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#test-a-tvos-or-visionos-app)
- **LLM ゲートウェイのセッションでも dynamic workflows をオフに保つ方法が載った**（`llm-gateway` の h2「Keep dynamic workflows off in gateway sessions」・`workflows`）。管理画面でオフにしても、`ANTHROPIC_BASE_URL` がゲートウェイを指すセッションでは走れます。管理設定の `disableWorkflows` を `true` にするか、`allowedProviders` を `["anthropic"]` にしてゲートウェイを塞ぎます — [日本語](https://code.claude.com/docs/ja/llm-gateway#keep-dynamic-workflows-off-in-gateway-sessions) / [English](https://code.claude.com/docs/en/llm-gateway#keep-dynamic-workflows-off-in-gateway-sessions)
- **ゲートウェイへの要求の `metadata.user_id` に `cc_entrypoint` が付くと載った**（`llm-gateway-protocol`）。値は `cli` や `sdk-ts` のようなクライアントの名前です。上流へ渡すには `metadata.user_id` をそのまま転送します（v2.1.346 以降） — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#cc_entrypoint-in-metadata-user_id) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#cc_entrypoint-in-metadata-user_id)
- **Agent SDK の TypeScript に `settingsDelivery` と `allowRead` が載った**（`agent-sdk/typescript`）。`settingsDelivery` は、インラインの `settings` と `sandbox` をコマンドラインの引数で渡すか（`'argv'`）、標準入力で送るか（`'initialize'`）を選びます（Agent SDK v0.3.345 以降）。サンドボックスのファイルシステムの設定には `allowRead` が加わりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#options) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#options)
- **セッションの保存先の適合テストを、TypeScript でも import して走らせられると載った**（`agent-sdk/session-storage`）。`@anthropic-ai/claude-agent-sdk/testing` の `runSessionStoreConformance` を使います（Agent SDK v0.3.345 以降）。これまでは例のフォルダーから `conformance.ts` を写していました
- **`claude -p` で別のアカウントのセッションを続ける `--allow-account-switch` が CLI の一覧に載った**（`cli-reference`）。`This session was started with` で止まったときに使います（v2.1.341 以降） — [日本語](https://code.claude.com/docs/ja/cli-reference#cli-flags) / [English](https://code.claude.com/docs/en/cli-reference#cli-flags)
- **`/changelog` がコマンドの一覧に載った**（`commands`）。版ごとのリリースノートを見て検索できます（v2.1.345 以降、別名 `/release-notes`）。`/release-notes` の行は外れました — [日本語](https://code.claude.com/docs/ja/commands#all-commands) / [English](https://code.claude.com/docs/en/commands#all-commands)
- **self-hosted の runner のメトリクスと属性が加わった**（`self-hosted-environments-reference`・`monitoring-usage`）。セッションの初期化の段階ごとの時間、`checkout` フックの時間、判断せずに失敗した `PreToolUse` フックの数の 3 つと、セッションを始めた場所を示す `client.platform` の属性です（いずれも v2.1.345 以降） — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-reference#prometheus-metrics) / [English](https://code.claude.com/docs/en/self-hosted-environments-reference#prometheus-metrics)
- **npm 12 でのインストールの直し方が載った**（`troubleshoot-install` の h3「Fix an npm 12 install」）。npm 12 以降は既定でインストールスクリプトを飛ばすので、`--allow-scripts=@anthropic-ai/claude-code` を付けて入れ直すか、`install.cjs` を自分で走らせます — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#fix-an-npm-12-install) / [English](https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install)
- Added: macOS の `sandbox.allowNewRepositories`。オンにすると、サンドボックスの中のコマンドがプロジェクトの中に git のリポジトリーを clone するか作れます（詳細は大幅更新の `settings-reference` 参照）
- Added: `claude plugin uninstall` と `/plugin` の警告。プラグインの保存したオプションかシークレットが消えていないかもしれないとき、次にすることと一緒に出ます
- Added: `OTEL_LOG_SYSTEM_PROMPTS`。ターミナルと SDK のセッションで、独自のシステムプロンプトと追記したシステムプロンプトを OpenTelemetry のトレースのスパンに載せます。既定はオフで、changelog 以外のページにはまだ載っていません
- Added: OpenTelemetry のスパンに `error.type`・要求の設定・ツールの名前。失敗したターンの状態が error になるので、それを数えるダッシュボードとアラートを確かめます
- Added: LLM ゲートウェイ経由の要求の `metadata.user_id` に、使っている Claude Code のアプリの名前 `cc_entrypoint`。`CLAUDE_CODE_ATTRIBUTION_HEADER=0` で外れます
- Self-hosted runner: Added: 環境のシークレットが切れる 30 日前から毎日出るログの警告と、期限の時刻のメトリクス
- Self-hosted runner: Added: セッションが runner を待った時間を示す `claude_code_self_hosted_runner_session_queue_wait_seconds` を、各 runner の `/metrics` に
- Self-hosted runner: Added: git に認証情報がなくセッションを始められないとき、することを示すログの行
- [VSCode] Added: サインインのページなど、リンクを開くよう求める MCP サーバーと、パネルの古い見た目でのそのフォームへの対応

**機能改善**

- **権限の説明が整理された**（`permissions`）。読み取り専用のコマンドは作業ディレクトリーの中のパスなら尋ねずに走り、外のパスではほとんど尋ねる、と分けて書かれました。`cd` で別のリポジトリーに入った後の `git status` なども尋ねることがあります（v2.1.325 以降）。`Read(.env)` のようなルールの基準には、始めたディレクトリーと追加のディレクトリーも入ります（v2.1.325 以降）。PowerShell のルールも Bash と同じくセキュリティの境界ではない、と加わりました — [日本語](https://code.claude.com/docs/ja/permissions#read-only-commands) / [English](https://code.claude.com/docs/en/permissions#read-only-commands)
- **`/cd` で移ったときの追加のディレクトリーの扱いが書き改められた**（`permissions`）。前のディレクトリーの追加のディレクトリーを新しいディレクトリーのものに置き換え、`--add-dir` か `/add-dir` でこのセッションに足したものは残します — [日本語](https://code.claude.com/docs/ja/permissions#move-the-session-to-another-directory) / [English](https://code.claude.com/docs/en/permissions#move-the-session-to-another-directory)
- **worktree の分離の確認が緩んだ**（`worktrees`・`sub-agents`・`errors`）。これまでは、git がどこで走るかをコマンドの文から確かめられないと拒んでいました。今は、文から本体の checkout を指すと分かる場合に拒みます。スクリプトの中や実行時にパスを組み立てる場合は届きうる、と明記されました。`errors` は、メッセージに `verify` などが含まれるなら v2.1.345 以降に更新するよう案内しています — [日本語](https://code.claude.com/docs/ja/worktrees#how-claude-code-enforces-isolation) / [English](https://code.claude.com/docs/en/worktrees#how-claude-code-enforces-isolation)
- **`CLAUDE.md` が大きすぎるときの警告の目安が載った**（`memory`）。ターミナルでは、起動時に読み込む 1 ファイルが大きすぎると起動時と `/status` に警告が出ます。200K のコンテキストウィンドウなら 1 ファイル 40,000 文字からです。`AGENTS.md` を直接読んだときも `InstructionsLoaded` フックが走るように書き改められ、Cowork のセッションでの読み込みの注記は外れました — [日本語](https://code.claude.com/docs/ja/memory#my-claude-md-is-too-large) / [English](https://code.claude.com/docs/en/memory#my-claude-md-is-too-large)
- **ノートブックの一部を読めるようになった**（`tools-reference`）。大きすぎて一度に読めない Jupyter のノートブックは、v2.1.346 以降、`offset` と `limit` でセルの範囲を読めます。前景のコマンドがバックグラウンドへ移るとき、`timeout` の残りが長ければ最大 2 時間まで使う、とも加わりました — [日本語](https://code.claude.com/docs/ja/tools-reference#read-tool-behavior) / [English](https://code.claude.com/docs/en/tools-reference#read-tool-behavior)
- **アーティファクトのファイルを保存できる人が明記された**（`artifacts`）。Team か Enterprise の組織の人に保存させるには、共有のダイアログで **Viewer** より上の役割（**Commenter** など）を与えます。公開のリンクだけで見る組織の外の人は保存できません — [日本語](https://code.claude.com/docs/ja/artifacts#offer-a-file-download) / [English](https://code.claude.com/docs/en/artifacts#offer-a-file-download)
- **claude.ai のスキルの同期の止め方が節になった**（`skills` の h4「Turn off skill sync」）。マシンのターミナルのセッションでの取得を止めるには、ユーザー設定で `syncClaudeAiSkills` を `false` にします。全員で止めるには、組織が claude.ai の **Plugins and skills** の設定をオフにします。`anthropic-skills` の名前の予約の説明も短くまとまりました — [日本語](https://code.claude.com/docs/ja/skills#turn-off-skill-sync) / [English](https://code.claude.com/docs/en/skills#turn-off-skill-sync)
- **同期したプラグインの設定がターミナルのセッションに限られると書かれた**（`plugins/loading`・`plugins/org`・`plugins/security`・`plugins/mods/admin`・`admin-setup`）。claude.ai の組織の設定の名前も **Skills** から **Plugins and skills** になっています — [日本語](https://code.claude.com/docs/ja/plugins/org#lock-every-source-out) / [English](https://code.claude.com/docs/en/plugins/org#lock-every-source-out)
- **`claude --cloud` がローカルのリポジトリーを送るには機能フラグの取得が要ると載った**（`claude-code-on-the-web`・`env-vars`）。`CCR_FORCE_BUNDLE` も同じです。`--remote` という古い書き方の説明と、`--remote-control` との違いの注記は外れました — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#send-local-repositories-without-github) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#send-local-repositories-without-github)
- **環境変数の説明が手直しされた**（`env-vars`）。`MCP_CONNECTION_NONBLOCKING=0` と `MCP_CONNECT_TIMEOUT_MS` は非対話のセッションの話として書き直され、`CLAUDE_CODE_DISABLE_SHELL_HEAD_START` は Windows の PowerShell の早い起動もオフにします。`CLAUDE_CODE_USE_POWERSHELL_TOOL` の説明も整理されました。機能フラグを取得しないセッションには、VS Code のテレメトリーの設定がオフのときに VS Code の拡張機能が始めるセッションが加わり、取得しないと使えないものには `/eval-builder` と `claude --cloud` のアップロードが加わりました — [日本語](https://code.claude.com/docs/ja/env-vars#features-that-need-feature-flag-fetching) / [English](https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching)
- **GitHub Enterprise Server の許可リストの説明が改められた**（`network-config` の h4「Allow access to GitHub Enterprise Server」・`github-enterprise-server`）。self-hosted の環境で走らせても、Code Review とリポジトリーの選択などは Anthropic の側からつなぐので、Anthropic の送信元の IP アドレスを許したままにします。Anthropic の git プロキシについての記述は外れました — [日本語](https://code.claude.com/docs/ja/network-config#allow-access-to-github-enterprise-server) / [English](https://code.claude.com/docs/en/network-config#allow-access-to-github-enterprise-server)
- **`context-window` の `Referenced file` の説明が短くなった**（`context-window`）。圧縮の後にこのラベルとファイルの名前が出たら、Claude はそのファイルのパスだけを持っている、という 1 文になりました — [日本語](https://code.claude.com/docs/ja/context-window#what-survives-compaction) / [English](https://code.claude.com/docs/en/context-window#what-survives-compaction)
- **例の許可のルールが `git diff` から別のコマンドに替わった**（`headless`・`agent-sdk/modifying-system-prompts`・`agent-sdk/agent-loop`・`cli-reference`・`settings-example`・`settings-reference`）。`git diff --staged` は読み取り専用のコマンドなので許可のルールが要らない、という説明とともに、`Bash(git commit *)` や `Bash(npm test)` の例になりました — [日本語](https://code.claude.com/docs/ja/headless#create-a-commit) / [English](https://code.claude.com/docs/en/headless#create-a-commit)
- **npm でのインストールに要る Node.js が 18 以降になった**（`setup`）。これまでは 22 以降でした — [日本語](https://code.claude.com/docs/ja/setup#install-with-npm) / [English](https://code.claude.com/docs/en/setup#install-with-npm)
- **VS Code で `ANTHROPIC_API_KEY` を使う手順が具体的になった**（`vs-code-troubleshooting`）。単体の CLI を入れ、そのシェルで `claude` を実行してキーを承認し、そのシェルから `code .` で VS Code を始めます。音声入力のエラーで探す行は `WebSocket error` になりました
- Changed: auto モードが、`PreToolUse` と `PermissionRequest` のフックが走らせるスクリプトへの Claude の編集も確かめるように
- Changed: `claude -p` のテキストか JSON の出力で、スキルかカスタムコマンドがプロンプトを組み立てられないとき（シェルのコマンドが失敗したときなど）の終了コード。0 でなく 1 になります
- Changed: `claude mcp get` が `Authorization` のトークンなど秘密のヘッダーと環境変数の値を隠すように。読み取るスクリプトは `[REDACTED]` を受け取ります
- Changed: 50,000 文字を超えるバックグラウンドの MCP ツールの結果。コンテキストを減らすためファイルに保存されます。ツールは `anthropic/maxResultSizeChars` で上げられます
- Changed: macOS と Linux のサンドボックスが、Claude Code 自身のプログラムを読み取り専用にするように。プロジェクトが Claude Code か Agent SDK を入れるなら、`npm ci` かそのパッケージの更新はサンドボックスの外で行います
- Changed: `OTEL_LOG_TOOL_DETAILS` が、モデルに示したツールの名前もトレースのスパンに載せるように
- Changed: `claude plugin validate` が、プラグインの `bin/` フォルダーのファイルを警告でなく注記として報告するように。`--strict` で失敗しなくなります
- Changed: `ANTHROPIC_BEDROCK_BASE_URL` がホストを指す AWS GovCloud の Bedrock で、長いファイルの書き込みを書きながら見せるように。`CLAUDE_CODE_ENABLE_FINE_GRAINED_TOOL_STREAMING=0` でオフになります
- Linux: Changed: （breaking）サンドボックスが、`PATH` の先に別のものがあってもシステムの `bwrap` と `socat` を起動するように。別のものは管理設定の `sandbox.bwrapPath` と `sandbox.socatPath` で選びます
- [VSCode] Changed: ウィンドウの再読み込みで中断したターン。Manual でなく、送ったときのモードで続きます
- [VSCode] Changed: 使用量のバー。claude.ai と同じ割合で警告します
- Improved: npm 12 でのインストール。npm が Claude Code のインストールスクリプトを飛ばしたとき、エラーが直すコマンドを示し、`claude` は終了コード 126 で終わります
- Improved: クラウドのセッション。ネットワークの設定がサイトを塞いだとき、Claude が同じ内容の許された公式の情報源を使うか、サイトを許すよう頼めます
- macOS: Improved: ホームフォルダーの検索。「ほかのアプリのデータへのアクセス」の確認が出にくくなり、組み込みの `rg` が `~/Library/Containers` と `~/Library/Group Containers` を飛ばします
- Windows: Improved: Bedrock・Vertex・Foundry とテレメトリーがオフのときの PowerShell のコマンドの始まり。早くなり、`CLAUDE_CODE_DISABLE_SHELL_HEAD_START=1` でオフにできます
- [VSCode] Improved: git の起動が遅いときにチャットを開く速さ

**バグ修正**

- `/compact` か `!` のコマンドで Esc を押した後、またはコマンドへ `/rewind` した後、次のメッセージを Claude がよく無視する問題を修正
- `/rewind` の "Summarize from here" で、前の要約より前のメッセージを選ぶと会話の一部が失われる問題を修正
- 大きな `CLAUDE.md` が変わった後に長い会話が "Prompt is too long" で失敗する問題と、モデルが出力の上限に達すると要約の終わりが切れる問題を修正
- `claude agents` でバックグラウンドのセッションを消すと、別のセッションが使う worktree も未コミットの変更ごと消える問題を修正
- クラウドと self-hosted のセッションで Stop の後に古いメッセージがまた走ることがある問題と、自分でペースを決める `/loop` を Stop が終わらせない問題を修正
- サブエージェントが Monitor を始めた後に結果なしで早く終わる問題と、再開したときにタスクを失うことがある問題を修正
- `claude -p`・Agent SDK・クラウドのセッションで、`timeout` が 10 分を超えるコマンドが早く止められる問題を修正
- Claude が書いたファイルの一部の行だけに触れると、そのファイルへの自分の編集を Claude が元に戻すことがある問題を修正
- ターミナルで Yes と答えると VS Code の差分で加えた変更が捨てられる問題と、承認を待つ編集が別のエージェントが終わると拒まれる問題を修正
- 英語以外の文字・記号・空白を含む一部の名前で、`@` の一覧が違うファイルを付けるか何も付けない問題を修正
- Windows（CRLF）の改行のファイルで、Grep が行末の一致を見逃す問題を修正
- 一度に読むには大きすぎる Jupyter のノートブックの一部を、Claude が読めない問題を修正
- `/` のメニューで `/login` などの組み込みのコマンドを選ぶと、同じ名前のスキルが走る問題を修正
- 新しいメッセージが `UserPromptSubmit` フックを中断すると、`/plan` や `/goal` などの組み込みのコマンドが 2 回走る問題を修正
- `/cd` でフォルダーに移った後にその `AGENTS.md` を Claude が受け取らない問題と、サブフォルダーのファイルを読んだときにその `AGENTS.md` で `InstructionsLoaded` フックが走らない問題を修正
- `context: fork` のスキルが、エージェントが `maxTurns` に達したときや、エージェントが読み込まれず `general-purpose` が走ったときに、成功とだけ報告する問題を修正
- 塞がれた IP アドレスなど別の理由で API が要求を拒んだとき、`/login` を実行するよう Claude Code が案内する問題を修正
- モデルに独自の名前を付けるゲートウェイの後ろで会話を再開すると、前の思考とプロンプトのキャッシュが失われる問題を修正
- MCP サーバーが `tools.listChanged` を宣言していないと、再接続するまでツールの変更が Claude に見えない問題を修正
- `CLAUDE_CODE_EFFORT_LEVEL` が `auto` か `unset` のとき、または effort が数値のときに、組織の effort の上限の `low` か `medium` が当たらない問題を修正
- 圧縮した会話で Ultracode をオフにした後も、Claude がワークフローを始める問題を修正
- シャロークローンのブランチの `/code-review` が、そのブランチが加えていない変更を報告する問題を修正
- ターミナルの `claude plugin eval` が、claude.ai のサインインでなく、断った `ANTHROPIC_API_KEY` を使う問題を修正
- ゲートウェイモードの外で `ANTHROPIC_AUTH_TOKEN` が Claude apps gateway のトークンを持つとき、起動時に課金される要求が 1 回多く出る問題を修正。そのセッションの費用の警告は最初の応答を待ちます
- 最初のメッセージの前に `/desktop` を実行すると失敗する問題を修正
- `/btw` の脇の質問を `f` で fork すると、質問がもう一度される問題を修正
- スキル・エージェント・コマンドと `--plugin-dir` のフォルダーで、読むだけの `cp` と `sed` がファイルの編集の許可を求める問題を修正
- `claude agents` が再開したバックグラウンドのセッションを 2 回並べる問題と、古いセッションのエラーが再起動する `claude respawn` を示さない問題を修正
- 記録のフォルダーを読めないのに `claude purge` が成功と報告する問題を修正。フォルダーを並べて終了コード 1 で終わります
- フルスクリーンモードで、選びながら端を越えてスクロールかドラッグしたとき、またはウィンドウを低くしたとき、コピーしたテキストの行が欠けるか重なる問題を修正
- MCP サーバーのフォームが待っている間に、打っているカーソルがプロンプトから飛び出す問題を修正
- mod の浮いた箱が警告とキューのメッセージを覆う問題と、VS Code のターミナルのフルスクリーンで mod がクリックできる要素を出している間、クリックが違う行に当たる問題を修正
- Claude Code がモデルの ID を認識しないとき、Vertex AI の Web 検索が 400 エラーで失敗する問題を修正
- エンドポイントが `eager_input_streaming` のフィールドを拒むとき、Bedrock でツールのある要求が失敗する問題を修正
- `bitbucket.org` と `ssh.bitbucket.org` の片方だけを信頼するコンピューターで、Bitbucket のプラグインのマーケットプレイスが SSH で失敗する問題を修正
- Anthropic の Web のアドレスをプラグインのマーケットプレイスとして加えたときのエラーを修正。代わりに加える公式のマーケットプレイスを示します（anthropics/claude-code#64795）
- `~/.ssh` かその中のファイルがシンボリックリンクのとき、または `allowRead` に `~` もあるとき、鍵に `allowRead` があってもサンドボックスの中の SSH の Git が失敗する問題を修正
- macOS: キーチェーンが遅いと起動時に "Not logged in" になり、リモートの MCP サーバーがサインインし直しを求める問題と、パスワードを入れた後にキーチェーンがまたロックされる問題を修正
- macOS: サンドボックスが許す `hw.ncpu` などの値でも `sysctl` が失敗する問題を修正。許さない値は、エラーなしに出力から外れます
- Linux: サンドボックスの中のコマンドが、隠れた `~/.ssh`・`~/.aws`・`~/.okta` に書いた内容を知らせなしに失う問題を修正。ほとんどの書き込みはエラーで失敗するようになりました
- Remote Control: Claude のアプリが同じ会話を開き直すと、ターミナルで打ったメッセージが失われる問題を修正
- Remote Control: 保存したサインインが切れた後、ターミナルと `claude -p` のセッションで、通知のたびに失敗するターンが始まる問題を修正
- Windows: Windows PowerShell 5.1 で Claude が別のプログラムへパイプするスクリプトが最初のコマンドを失う問題と、古い Windows Terminal のフルスクリーンでのマウスのホバーの問題を修正
- Windows: ターミナルで加えた MCP サーバーが同じフォルダーの VS Code で見えない問題（逆も）を修正
- Self-hosted runner: 残しておいたディスクで再開したセッションが、チームの人の作業を元に戻す問題のほとんどを修正。ブランチが加えたファイルが違うか git のフィルターを使うなら、元のブランチから始め直します
- Self-hosted runner: ユーザー設定がバックグラウンド、プロジェクトの設定がフォアグラウンドで並べたセットアップか Stop のフックが、同時に 2 回走る問題を修正
- [VSCode] 開いているファイルに同時に打ち込むと、Claude の編集が抜けるか次の保存で失われる問題を修正
- [VSCode] VS Code が拡張機能を再起動すると、Claude のタブの送っていないテキストが失われる問題を修正
- [VSCode] プロンプトが `<task>` などのタグで始まり題名が作られなかったチャットが、セッションの一覧から消え、再読み込みの後に空になる問題を修正
- [VSCode] 折りたたんだパーミッションのプロンプトの矢印をダブルクリックすると、答えの 1 つが押される問題を修正
- [VSCode] `/review` か `/new` と打つと、同じ名前の自分のコマンドでなく組み込みのコマンドが走る問題を修正
- [VSCode] Claude の作業中に送ったメッセージで fork したセッションで、Rewind code が元のセッションだけが編集したファイルを消すか戻す問題を修正
- [VSCode] 同じリポジトリーの 2 つのウィンドウでグループを変えると、セッションのグループが消える問題を修正
- [VSCode] 署名の確認がオンの Cursor で、拡張機能が改変されたものとして塞がれる問題を修正
- [VSCode] ファイルを閉じた後も、選んだ行が Claude Code のターミナルの次のメッセージに付いたままになる問題を修正（anthropics/claude-code#58886）
- [VSCode] `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` を設定している間に音声入力がオフになる問題と、ヒンディー語・ベンガル語・タミル語などのキーボードでショートカットが効かない問題を修正
- [VSCode] セッションの検索が、メッセージの中の 2 文字の中国語・日本語・韓国語の語を見つけない問題を修正
- [VSCode] Claude の返答の `__init__.py` のようなファイルのリンクから下線が消える問題を修正

**その他**

- **サンドボックスのページへのリンクの付け替え**: `errors` の早見表、`agent-sdk/claude-code-features`・`agent-sdk/python`・`claude-apps-gateway`・`code-mode`・`ship-command` などで、`sandboxing` の節へのリンクが新しい 4 ページへ向けられました（この 5 ページはリンク先だけの変更です）
- **サンドボックスの説明の言い換え**: `admin-setup` と `permissions` には、サンドボックスはセキュリティの境界ではない、という文が入りました。`debug-your-config` は、Bash と PowerShell の許可のルールは書き方を変えたコマンドを見逃しうるのでセキュリティの境界ではない、という説明になっています。ほかに `best-practices`・`glossary`・`agent-sdk/permissions`・`agent-sdk/typescript`・`sandbox-environments`・`interactive-mode`（`!` で打ったコマンドはほとんどのセッションでサンドボックスの外で走る）で言い回しが変わり、`security` の「Command injection detection」は「Prompts for commands Claude Code can't analyze」になっています
- **エラーの早見表の追加**: `errors` に self-hosted の環境のブランチやリポジトリーの準備のエラー、VS Code の `Voice dictation is turned off by your organization` の行が加わりました。`pr-steward-troubleshooting` には、モデルへの要求が何度も断られて PR Steward が見るのをやめたときのコメントの行があります
- **Remote Control の手直し**: `remote-control` で、`/rc` の表示の見つけ方（フルスクリーンでは会話の先頭）、`--spawn=session` などで始めたサーバーは落ちると終わること、`CLAUDE_CODE_OAUTH_TOKEN` を外してからサインインし直す手順などが改められました
- **そのほかの言い換えと小さな追記**: `agent-view`（worktree を別のセッションと共有していると `worktree kept because session <id> also uses it` と出る）、`server-managed-settings`（承認の要るキーに `sandbox.allowNewRepositories`）、`plugins/components`・`plugins/manifest-reference`（`sensitive` の値は Claude Code の資格情報のストアに）、`code-review-local` と `commands`（`/code-review` の説明からクリーンアップの言及が外れた）、`advisor`・`claude-platform-on-aws`（支払いの言い方）、`desktop`、`desktop-ios-simulator`（iPhone と iPad での操作と明記）、`sandbox-environments`（Docker Sandboxes の説明が短くなった）、`plugins/troubleshooting`、`terminal-config` の数行の変更です
- **ページの重複の解消と並べ替え**: `llms-full.txt` に 2 回ずつ載っていた `plugins/install` と `terminal-config` の写しが 1 つずつ外れ、`advisor`・`code-mode`・`fast-mode`・`output-styles` を含む 6 ページの位置が並べ替えられました。並べ替えによる内容の変化はありません（`advisor`・`code-mode`・`terminal-config` の数行の変更は上に挙げたとおりです）。`permissions`・`cloud-environments`・`model-config` は 2 回ずつ載ったままです

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-10.md](./archives/latest/2026-12-10.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-10.md](./archives/latest-detail/2026-12-10.md)

<!--
base_commit: ebb99d1c259eeb6e7b40dcd7b237a24c36ddf1ee
head_commit: 5658fc9915bfd45c543a2e4287f552143d7e5846
generated_at_full: 2026-12-12T15:14:54+09:00
-->
