---
対象期間: 2026年12月09日 〜 2026年12月10日
作成日: 2026-12-10
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、changelog に v2.1.345（105 項目）が加わりました。auto モードでの承認の扱いが変わり、管理者と self-hosted runner の運用者向けには互換性のない変更がいくつもあります。ドキュメントでは、GitHub の組織全体に同じルールを当てる Claude Approvals の組織ポリシーと、ターンの中断で走る `Interrupt` フックの説明ができました**。差分に現れたのは 86 ページ（changelog を含む）で、新規ページはなく、50 行以上変わった大幅更新のページが 8 つです。ほかの多くは、数行の言い換えや、Dispatch の提供終了に合わせた説明の削除です。

主要なものを以下に挙げます。

1. changelog に v2.1.345 が加わった（auto モードがスキル・コマンド・エージェントのフックの承認とサンドボックスの自動承認を使わなくなること、plan モードの変更、`/release-notes` が `/changelog` になることなど）
2. Claude Approvals の組織ポリシーが載った。`claude-config` というリポジトリーに置いた 1 つのポリシーファイルで、組織のほかのリポジトリーにもルールを当てる
3. `Interrupt` フックの説明ができた（v2.1.335 以降）。`Esc` などの中断でメインの会話のターンが終わると走り、だれが・なぜ止めたかを受け取る
4. auto モードの判定について、一部の `rm` の削除を分類器が判断することと、self-hosted の環境にサーバー側のレビューが届いているかの確かめ方が載った
5. デスクトップアプリのセッションでも、管理設定で claude.ai のコネクターを止められると載った（`disableClaudeAiConnectors` と拒否リスト。それぞれ必要な Claude Desktop の版がある）
```

## ハイライト

1. [**changelog に v2.1.345 が加わった**](./latest-detail.md#1-changelog-に-v21345-が加わった):  
  v2.1.345（2026年12月10日）の 105 項目です。auto モードで使われなくなる承認があること、Claude が質問した後の動き、`/changelog`、Node.js 18 と 20 で古い版が入る問題の修正などが並びます。self-hosted runner と管理設定には「breaking」と書かれた変更が 6 つあります
2. [**Claude Approvals に組織ポリシーができた**](./latest-detail.md#2-claude-approvals-に組織ポリシーができた):  
  `approvals-policy` に h2「Organization policy」ができました。`claude-config` のリポジトリーの `.claude/approvals.yml` に、`org:` で始まる `paths` でルールを書きます。リポジトリーのルールより優先させるかは `nested` の `overwrite`・`inherit`・`bypass` で選びます
3. [**中断で走る Interrupt フックの説明ができた**](./latest-detail.md#3-中断で走る-interrupt-フックの説明ができた):  
  `hooks` に h3「Interrupt」ができました（v2.1.335 以降）。`Stop` フックは利用者の中断では走らないので、中断の記録や後片付けにはこちらを使います。`source`・`reason`・`via` で、止めた相手と理由が分かります
4. [**auto モードの判定の説明が増えた**](./latest-detail.md#4-auto-モードの判定の説明が増えた):  
  実行の前に対象を確かめられない `rm -rf "$DIR"/*` のような削除は、auto モードの分類器が承認か拒否を決められるようになりました（クラウドか、v2.1.340 以降の macOS・Linux・WSL）。self-hosted の環境では、runner のログの `auto mode server check` の行で、サーバー側のレビューが届いているかを確かめられます
5. [**デスクトップアプリのコネクターも管理設定で止められると載った**](./latest-detail.md#5-デスクトップアプリのコネクターも管理設定で止められると載った):  
  `mcp` の「How connectors reach Claude Code」が書き直されました。デスクトップアプリのローカルと SSH のセッションでも、管理設定の `disableClaudeAiConnectors`（Claude Desktop v6.6395.0 以降）と拒否リストのエントリー（v19.9903.0 以降）が効く、という説明です

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は `desktop` の説明文の 1 行だけが変わり、446 行・URL 223 のままです。`llms-full.txt` の `Source:` の行も 228 のままです）

## 大幅に更新されたページ

- [**Claude Approvals ポリシーファイルリファレンス**](./latest-detail.md#1-approvals-policy-に組織ポリシーと-nested-bypass-が加わった) ([日本語](https://code.claude.com/docs/ja/approvals-policy#organization-policy) / [English](https://code.claude.com/docs/en/approvals-policy#organization-policy)):  
  `approvals-policy` の 107 行（追加 97・削除 10）。組織ポリシーのほか、`nested: bypass`、リポジトリーの公開範囲で分ける条件、Code Review の費用の注意が加わりました
- [**Hooks リファレンス**](./latest-detail.md#2-hooks-に-interrupt-と時間の上限のまとめが加わった) ([日本語](https://code.claude.com/docs/ja/hooks#interrupt) / [English](https://code.claude.com/docs/en/hooks#interrupt)):  
  `hooks` の 104 行（追加 87・削除 17）。`Interrupt` フックのほか、既定の時間の上限が「Timeouts」にまとまり、エージェントのフックが `dontAsk` モードで走ることが明記されました
- [**VS Code で Claude Code を使用する**](./latest-detail.md#3-vs-code-に-3-ページの目次が載った) ([日本語](https://code.claude.com/docs/ja/vs-code) / [English](https://code.claude.com/docs/en/vs-code)):  
  `vs-code` の 99 行（追加のみ）。前回分かれた `vs-code-guide`・`vs-code-settings`・`vs-code-troubleshooting` の各節へのリンクの一覧です
- [**用語集**](./latest-detail.md#4-glossary-に-12-の用語が加わった) ([日本語](https://code.claude.com/docs/ja/glossary#workspace-trust) / [English](https://code.claude.com/docs/en/glossary#workspace-trust)):  
  `glossary` の 99 行（追加 90・削除 9）。Advisor・Code Mode・Mod・Ultracode など 12 の用語が加わり、「Project trust」は「Workspace trust」に改称されました
- [**プロンプトライブラリ**](./latest-detail.md#5-prompt-library-に-52-のプロンプトの一覧が載った) ([English](https://code.claude.com/docs/en/prompt-library)):  
  `prompt-library` の 84 行（追加 82・削除 2）。コピーして使う 52 のプロンプトの一覧が、`llms-full.txt` の本文にも載りました
- [**本番環境へのセルフホスト環境のデプロイ**](./latest-detail.md#6-self-hosted-environments-deploy-に-auto-モードの確かめ方が加わった) ([日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#check-auto-mode-server-review) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#check-auto-mode-server-review)):  
  `self-hosted-environments-deploy` の 66 行（追加 65・削除 1）。auto モードのサーバー側のレビューが届いているかの確かめ方が加わりました
- [**デスクトップアプリ**](./latest-detail.md#7-desktop-の-dispatch-の説明が提供終了の案内だけになった) ([日本語](https://code.claude.com/docs/ja/desktop#sessions-from-dispatch) / [English](https://code.claude.com/docs/en/desktop#sessions-from-dispatch)):  
  `desktop` の 59 行（追加 23・削除 36）。Dispatch の説明が提供終了の案内だけになり、更新の確かめ方とログの保存のしかたが改められました
- [**エラーリファレンス**](./latest-detail.md#8-errors-の無効になった組織のエラーの節が書き直された) ([日本語](https://code.claude.com/docs/ja/errors#this-organization-has-been-disabled) / [English](https://code.claude.com/docs/en/errors#this-organization-has-been-disabled)):  
  `errors` の 55 行（追加 39・削除 16）。「This organization has been disabled」の対処が、メッセージの始まり方で分ける形になりました

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `ebb99d1` の 1 回です。差分に現れたのは **86 ページ**（changelog を含む。2 回載る `permissions` と `cloud-environments` の写しを数えると 88）です。以下は、大幅更新の 8 ページを除くページの変更と、changelog に加わった **v2.1.345（2026年12月10日、105 項目。Added 16・Changed 26・Improvements 11・Bug fixes 52）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- 組織ポリシーに合わせた追記（`approvals`・`approvals-setup`・`approvals-github-rules`・`approvals-troubleshooting`。詳細はハイライト 2 参照）
- `Interrupt` フックの追加（`hooks-guide`・`agent-sdk/hooks`・`agent-sdk/typescript`。詳細はハイライト 3 参照）
- **プラグインのスキルと MCP のスキルの選び方が載った**（`mcp` の「Choose between plugin skills and MCP skills」。`plugins/components` からも案内）。どの利用者にも同じ内容ならプラグインに、利用者のアカウントの組織・役割・設定で内容が変わるなら MCP サーバーに置きます。両方に置くと 2 回出ることがあります。`allowed-tools` と `!` のコマンドは、プラグインのスキルでだけ使えます — [日本語](https://code.claude.com/docs/ja/mcp#choose-between-plugin-skills-and-mcp-skills) / [English](https://code.claude.com/docs/en/mcp#choose-between-plugin-skills-and-mcp-skills)
- **mod の `Image` が、デスクトップアプリでも使えると載った**（`plugins/mods/interface`・`plugins/mods/gallery`）。Code タブの Claude Code v2.1.337 以降が要ります。デスクトップアプリ・iTerm2・tmux では、ファイルのパスでなく base64 の `source.png` か `source.rgba` で渡します — [日本語](https://code.claude.com/docs/ja/plugins/mods/interface#build-a-tree-from-elements) / [English](https://code.claude.com/docs/en/plugins/mods/interface#build-a-tree-from-elements)
- **Remote Control のセッションで、claude.ai/code のモデルのメニューから fast mode を切り替えられると載った**（`remote-control`）。サーバーモードかデスクトップアプリのセッションでは、`/fast on` の代わりに **Fast mode** のスイッチを使います。v2.1.340 以降が要り、すぐに当たるので、先に費用を確かめるよう勧めています — [日本語](https://code.claude.com/docs/ja/remote-control#limitations) / [English](https://code.claude.com/docs/en/remote-control#limitations)
- **失敗した `claude purge` の仕上げ方が載った**（`claude-directory`）。`Couldn't delete` と出たら、原因を直して同じコマンドをもう一度実行します。v2.1.339 より前の版で失敗していたら、`~/.claude/projects/` などの中の項目は手で消します — [日本語](https://code.claude.com/docs/ja/claude-directory#finish-a-failed-claude-purge) / [English](https://code.claude.com/docs/en/claude-directory#finish-a-failed-claude-purge)
- Added: 失敗したか止めたワークフローを再開する方法。`/workflows` で `p` を押します。終わっていたエージェントは走り直しません
- Added: フルスクリーンモードで、ドラッグせずに Shift を押しながらのクリックでテキストを選ぶ方法。始まりをクリックし、終わりを Shift を押しながらクリックします。Shift を押しながらのクリックを Claude Code に渡すターミナルで使えます
- Added: fast mode が usage credits を使うことの、サブスクリプションの利用者への知らせ。オンのときの起動時と `/fast` に出ます
- Added: 安全のための仕組みが暗号解読と判定したメッセージでの、モデルの自動の切り替え。Fable 5.2 は Fable 5.1 に、Opus 5.5 は Opus 5 に替わります
- Added: Anthropic の Enterprise Admin Console で管理する組織向けに、`/login` での Workforce Identity（Vertex AI）と Microsoft Entra ID（Foundry）のサインイン。gcloud や az に代わるものです
- Added: 管理設定の `permissions.webFetchAllowRulesSkipAsk`。ほかのすべてのサイトで尋ねるルールがあっても、許可したサイトは尋ねずに取得します
- Added: 管理設定の `sandbox.allowManagedExcludedCommandsOnly`。設定すると、サンドボックスからコマンドを除外できるのは管理者だけになります
- Added: ツール・許可・Stop のフックが受け取る入力に `model` と `context_window.context_window_size`
- Added: OpenTelemetry に、どのプロバイダーでも同じ形でモデルを示す `canonical_model`、要求ごとの費用とコンテキストウィンドウの大きさ、読み込まれないプラグインのイベント
- Added: Bedrock と Vertex で、リージョンの設定がモデルに合わないとき、またはモデルの設定の一部にだけ `[1m]` があるときの警告
- Self-hosted runner: Added: セッションの開始の各段階にかかる時間と、失敗した `PreToolUse` フックが確かめなかったツールの呼び出しについての、ログの行とメトリクス
- Self-hosted runner: Added: Anthropic がセッションのために runner を始めるのをやめたときと、`--exec-path` が実行できないファイルを指すときの警告
- [VSCode] Added: 最近のターミナルのコマンドと出力を Claude が見る、開いているタブを一覧するツール。許可のルールで、それぞれ尋ねさせるかオフにできます（ドキュメントには前回のサマリの対象期間に載ったもの）
- [Claude Code on the web] Added: 新しいクラウドと Remote Control のほとんどのセッションで、走っているサブエージェントのパネルにメッセージの欄（Remote Control では Claude Code v2.1.339 以降）
- [Claude Code on the web] Added: 管理者向けの "Retry on any runner"。self-hosted の環境で待っているセッションが、前に失敗した runner を避けているときに使います
- [Remote Control] Added: claude.ai/code のモデルのメニューに Fast mode のスイッチ。fast mode を使えるセッションで出ます（Claude Code v2.1.340 以降）

**機能改善**

- コネクターに当たる設定の説明の変更（`mcp`・`managed-mcp`・`settings-reference`。詳細はハイライト 5 参照）
- **クラウドのセッションの Node.js が 22（既定）と 24 になった**（`cloud-environments`）。これまでは 20・21・22 でした。24 を使うには、`node` と同じコマンドの中で `/opt/node24/bin` を `PATH` の先頭に置きます — [日本語](https://code.claude.com/docs/ja/cloud-environments#installed-tools) / [English](https://code.claude.com/docs/en/cloud-environments#installed-tools)
- **リポジトリーの `allow` のルールは、Anthropic のクラウドのセッションには引き継がれないと明記された**（`cloud-environments` の「What carries over from your setup」）。`.claude/settings.json` のフックと `deny`・`ask` のルールは、リポジトリーが 1 つのセッションなら引き継がれます。`allow` のルールと `additionalDirectories` はワークスペースの信頼が要るため、引き継がれません — [日本語](https://code.claude.com/docs/ja/cloud-environments#what-carries-over-from-your-setup) / [English](https://code.claude.com/docs/en/cloud-environments#what-carries-over-from-your-setup)
- **クラウドの接続が塞がれたときの見分け方が載った**（`cloud-environments`）。`curl` の `CONNECT tunnel failed, response 403` か Chrome の `net::ERR_TUNNEL_CONNECTION_FAILED` が出たら、ネットワークの設定がそのホストを許しているかを確かめます — [日本語](https://code.claude.com/docs/ja/cloud-environments#security-proxy) / [English](https://code.claude.com/docs/en/cloud-environments#security-proxy)
- **Bitbucket Cloud の SSH のホスト `ssh.bitbucket.org` に注意が加わった**（`sandboxing`・`settings-reference`・`monitoring-usage`）。サンドボックスの `bitbucket.org` のエントリーは `ssh.bitbucket.org` に一致しないので、許すときも塞ぐときも別に足します。OpenTelemetry のリポジトリーの属性は、v2.1.335 以降どちらのホストでも同じ値になります — [日本語](https://code.claude.com/docs/ja/settings-reference#sandbox-network-alloweddomains) / [English](https://code.claude.com/docs/en/settings-reference#sandbox-network-alloweddomains)
- **`maxEffortLevel` の上限を超えて走る要求もあると明記された**（`settings-reference`）。Claude Code がクライアントの側で当てる上限だからです。それ以外の要求は、どのプロバイダーでも上限に抑えられます — [日本語](https://code.claude.com/docs/ja/settings-reference#maxeffortlevel) / [English](https://code.claude.com/docs/en/settings-reference#maxeffortlevel)
- **管理設定の `env` が、Code タブのローカルのセッションの起動環境に勝つ場合が載った**（`settings-reference`）。管理者の配る管理設定で、`CLAUDE_CODE_CERT_STORE`・`NODE_EXTRA_CA_CERTS`・`NODE_TLS_REJECT_UNAUTHORIZED` など TLS の信頼に関わる一部の変数の場合です（v2.1.314 以降） — [日本語](https://code.claude.com/docs/ja/settings-reference#how-env-values-interact-with-your-shell) / [English](https://code.claude.com/docs/en/settings-reference#how-env-values-interact-with-your-shell)
- **`dontAsk` モードの見出しが「承認の要るツールの呼び出しを拒む」になった**（`permission-modes`）。前は「事前に承認したツールだけを許す」でした。リンクの id は変わっていません。同じページでは、`claude -p` に応答する相手がいない場合の扱いも改められ、`permissions.denyInsteadOfPrompting` がオンなら、塞がれるか拒まれた呼び出しが 20 回続くとターンが終わります — [日本語](https://code.claude.com/docs/ja/permission-modes#repeated-block-thresholds) / [English](https://code.claude.com/docs/en/permission-modes#repeated-block-thresholds)
- **許可のルールの説明が整理された**（`permissions`）。`Edit(src/*)` のようにディレクトリーに一致するパターンは、その下のファイル（`src/deep/a.ts` など）にも一致する、と加わりました。`Read(path)` の拒否のルールが画像のパスに当たるのは、ターミナルで貼り付けた場合です。冒頭では、どのルールにも当たらない操作も、許可のモードなどの設定によっては走りうると断っています — [日本語](https://code.claude.com/docs/ja/permissions#what-read-and-edit-rules-cover) / [English](https://code.claude.com/docs/en/permissions#what-read-and-edit-rules-cover)
- **Agent SDK の TypeScript の説明が細かくなった**（`agent-sdk/typescript`）。`applyFlagSettings()` に `permissions.defaultMode` を渡しても、走っているセッションの許可のモードは変わらないので、`setPermissionMode()` を使います。`toggleMcpServer()` での選択はプロジェクトに保存されます — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#applyflagsettings) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#applyflagsettings)
- **Agent SDK のサンドボックスの `allowLocalBinding` は macOS での設定だと明記された**（`agent-sdk/typescript`・`agent-sdk/python`）。TypeScript では `allowUnixSockets` にも macOS だけだと加わりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#sandboxnetworkconfig) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#sandboxnetworkconfig)
- **スキルの `disallowed-tools` が効くのは、そのスキルを呼び出したターンの間だと明記された**（`skills`）。前は「次のメッセージを送ると解ける」という書き方でした — [日本語](https://code.claude.com/docs/ja/skills#frontmatter-reference) / [English](https://code.claude.com/docs/en/skills#frontmatter-reference)
- **bare モードで使わない認証情報が具体的になった**（`headless`・`env-vars`）。claude.ai と Console のサインイン、環境変数の `CLAUDE_CODE_OAUTH_TOKEN` は使われません。`ANTHROPIC_API_KEY` を環境に設定するか、`--settings` で `apiKeyHelper` を渡します — [日本語](https://code.claude.com/docs/ja/headless#start-faster-with-bare-mode) / [English](https://code.claude.com/docs/en/headless#start-faster-with-bare-mode)
- **channels を使うには機能フラグの取得が要ると載った**（`channels`・`env-vars`）。許可リストを `allowedChannelPlugins` で置き換えられる管理者に Console も加わりました — [日本語](https://code.claude.com/docs/ja/channels#restrict-which-channel-plugins-can-run) / [English](https://code.claude.com/docs/en/channels#restrict-which-channel-plugins-can-run)
- **プラグインの eval で、本物の MCP サーバーを使う手順が 2 つに整理された**（`plugin-evals`）。`--allow-real-servers` か `--mocks off` でサーバーを始め、ツールを `--allow-tools` で名前を挙げて許します。代わりのサーバーを使っても、プラグインはサンドボックスに入りません — [日本語](https://code.claude.com/docs/ja/plugin-evals#grant-tools) / [English](https://code.claude.com/docs/en/plugin-evals#grant-tools)
- **プロジェクトの設定の置き場所が変わった**（`claude-projects`）。**Project instructions** は **General** に、目標（**Initial goal**）は **Memory** になりました — [日本語](https://code.claude.com/docs/ja/claude-projects#project-settings-reference) / [English](https://code.claude.com/docs/en/claude-projects#project-settings-reference)
- **PR Steward の設定の名前が変わった**（`pr-steward-pull-requests`・`pr-steward-troubleshooting`）。**Findings from Code Review and other review bots**、**Reviewer comments**、**Include your draft PRs** などです。ベースのブランチの取り込みは **When it falls behind**・**Only on conflicts**・**Never** から選びます — [日本語](https://code.claude.com/docs/ja/pr-steward-pull-requests#choose-what-pr-steward-works-on) / [English](https://code.claude.com/docs/en/pr-steward-pull-requests#choose-what-pr-steward-works-on)
- **シミュレーターを Claude に使わせずに自分で使う手順が独立した**（`desktop-ios-simulator`）。**Attach simulator** の後、**Always allow** のボタンがあれば横の **Cancel** を、**Continue** なら押してから次のダイアログで **Cancel** を選びます — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#use-a-device-without-giving-claude-access) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#use-a-device-without-giving-claude-access)
- **管理設定が効かないときの確かめ方が短くまとまった**（`managed-settings`）。v2.1.242 以降で `/status` のどの行にも自分のファイルか MDM のポリシーが出なければ、置き場所とポリシーのキーを確かめます。サーバーの設定なら `claude doctor` を実行します — [日本語](https://code.claude.com/docs/ja/managed-settings#read-the-source-in-/status) / [English](https://code.claude.com/docs/en/managed-settings#read-the-source-in-/status)
- **グループごとに設定を分けている組織での、マーケットプレイスの許可リストの確かめ方が載った**（`plugins/org`）。組織全体に足したマーケットプレイスは、**Everyone else** の設定の許可リストと照らし合わせます — [日本語](https://code.claude.com/docs/ja/plugins/org#restrict-what-users-can-install) / [English](https://code.claude.com/docs/en/plugins/org#restrict-what-users-can-install)
- **`/goal` を `claude -p` で走らせる例に `--permission-mode auto` が付いた**（`goal`）。Claude がファイルを編集できるようにするためです — [日本語](https://code.claude.com/docs/ja/goal#run-non-interactively) / [English](https://code.claude.com/docs/en/goal#run-non-interactively)
- **ローカルの開発用の Postgres の例が、`127.0.0.1` だけで待ち受ける形になった**（`claude-apps-gateway-config`・`claude-apps-gateway-deploy`）。`docker run` の `-p` が `127.0.0.1:5432:5432` になっています — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-config#store) / [English](https://code.claude.com/docs/en/claude-apps-gateway-config#store)
- **GitHub Actions の定期実行の説明が短くなった**（`github-actions`）。`schedule` のトリガーと `prompt` の入力を足します。組み込みのツールを設定で事前に承認するには、`settings` の入力に `permissions.allow` のルールを足します — [日本語](https://code.claude.com/docs/ja/github-actions#pass-cli-arguments) / [English](https://code.claude.com/docs/en/github-actions#pass-cli-arguments)
- Changed: plan モード。Explore と Plan のエージェントを使うかを Claude が決め、plan モードを勧めるのは正しい進め方がはっきりしないときだけに
- Changed: Claude が質問した後の動き。同じ応答で予定していたほかの操作は走らず、答えを受けて Claude が決め直します
- Changed: 自動メモリー。「コミットしたらいつも push して」のように覚えるよう頼んだ許可に、毎回尋ねずに従えるように戻りました
- Changed: `/release-notes` を `/changelog` に。前の更新からの新しい内容を示し、検索もできます。古い名前も使えます
- Changed: `claude login` と `claude logout`。セッションを始める代わりに、`claude auth login` と `claude auth logout` を案内します
- Changed: auto モードが、スキル・コマンド・エージェントのフックの承認を無視するように。設定とプラグインのフックは引き続き承認できます
- Changed: auto モードが、サンドボックスの中の Bash のコマンドもほかと同じように確かめるように。`sandbox.autoAllowBashIfSandboxed` では承認されず、`Bash` 全体への ask のルールも当たります
- Changed: Bedrock と Vertex の `/model`。`ANTHROPIC_DEFAULT_OPUS_MODEL` などで固定した版より古い版も並びます。自分の一覧にするには `modelPicker` を使います
- Changed: macOS の管理された環境設定のプロファイル。`Settings` の下の `cleanupPeriodDays` と `desktopSessionCleanupPeriodDays` は、2.1.341 より前のようにまた無視されます。`Settings` の外に設定します
- Changed: macOS の computer use。新しいプロンプトを打つと、過去 24 時間に許可したアプリをまた使えるように
- Changed: サンドボックスが `@anthropic-ai/sandbox-runtime` を PATH から探すように。Java のツールがネットワークにつながらなくなったら、`--prefix ~/.npm-global` を付けて入れ直します
- Changed: （breaking、2.1.283 から）無効な値を含む管理設定の `sandbox`。無視されなくなり、コマンドを制限するか起動を止めることがあります。そうした値のほとんどは `claude doctor` で一覧できます
- Changed: Workforce Identity の管理者向け。利用者が更新する前に、`/gateway-sign-in/callback` で終わるリダイレクトのアドレスを ID プロバイダーに登録します。登録しないとサインインできません
- Changed: Claude Desktop の管理者向け。`allowedWorkspaceFolders` だけがサンドボックスをオンにしているとき、Code タブのサンドボックスの中のコマンドは、保存した SSH とクラウドのサインインをまた読めます
- Windows: Changed: `claude purge`。`~/.claude` がネットワーク共有へのリンクになっているなど一部の構成では、データを残して終了コード 1 で終わります。手で消すものは出力に並びます
- Self-hosted runner: Changed: `--push-outcome-on-release` で、残しておいたディスクの上で再開したセッション。コミットすると、古いファイルの写しがチームの人の作業を元に戻すことがあります。セッションごとに新しいディスクを使います
- Self-hosted runner: Changed: （breaking）Claude Code が git に渡す内容。git の代わりに自前の `git` のスクリプトを置き、知らないものを塞いでいると、セッションやプラグインのインストールが失敗することがあります
- Self-hosted runner: Changed: （breaking）macOS と Linux で runner の `--base-dir` を編集できる相手。サンドボックスに入ったほかのセッションは、その中で始めるか、ユーザー設定か管理設定で許す必要があります
- Self-hosted runner: Changed: （breaking）`--hooks-dir` を使う runner。そのフォルダーが 60 秒固まるかエラーになると、runner かセッションが始まらないことがあります
- Self-hosted runner: Changed: （breaking、2.1.283 で）ラッパーの `--system-prompt` と `--append-system-prompt`。文はサーバーのプロンプトに足されます。置き換えるには、フラグの `-file` の形を使います
- Self-hosted runner: Changed: （breaking、2.1.283 から）TLS を検査するプロキシの後ろでの、Anthropic が管理する git。`GIT_SSL_NO_VERIFY` では足りないことがあるので、`GIT_SSL_CAINFO` にプロキシの CA のファイルを設定します
- Self-hosted runner: Changed: `--push-outcome-on-release`。遅い push がセッションを最大 15 分引き止めることがあります。runner の終了には少なくとも 110 秒を与えます
- Self-hosted runner: Changed: 必要に応じて始まる runner。登録を試み続け、その間は `/healthz` が応答しません。liveness の確認には 2 分以上を与えます
- Self-hosted runner: Changed: ホストの `settings.json` のバックグラウンドのフック。プロジェクトに同じフックがあっても走ります。2 回走らないよう、どちらか一方に書きます
- Self-hosted runner: Changed: アラートで見ていることのあるログの行。runner の終了は `account workload drained`、ほかに `RefreshToken call:` と `IssueSessionToken call:` を探します
- [Claude Tag] Changed: Slack の Claude Tag。Team と Enterprise のプランで、ベータから一般提供になりました
- Improved: 起動の速さ。プロンプトが最大 2 秒早く出ます
- Improved: スクリーンリーダーのモード。MCP の質問とフォーム、タブ、`/diff` が、選んでいるものを読み上げます。プロンプトのテキストの欄は Ctrl+C で消えます
- Improved: スクリーンリーダーのモード。上下のキーで `/` と `@` の候補を移動でき、Enter は、矢印で選ぶか名前を全部打ったときだけコマンドを実行します
- Improved: セッションの自動の題名。作業の目標を表すようになりました
- Improved: `ANTHROPIC_BASE_URL` のプロキシの後ろでの費用。サブエージェントの状態の行が使うトークンが大きく減りました
- [VSCode] Improved: Claude が応答している間の CPU の使用と、長い圧縮済みのセッションを開く速さ
- [VSCode] Improved: 高さの低いチャットパネルでのパーミッションのプロンプトと質問。No と Submit が隠れることが減りました
- [Claude Code on the web] Improved: `/autocompact`。設定した大きさが、同じモデルの後のクラウドのセッションのほとんどに保存されます（ターミナルと VS Code では v2.1.340 以降）
- [Claude Code on the web] Improved: 1 回だけ・Run now・API で始めるスケジュールタスク。開始のときに一時的な問題が起きても、ほとんどは失敗せずにやり直します
- [Claude Code on the web] Improved: クラウドのセッションで、使いたいリポジトリーに Claude が届かないときのカード。リポジトリーの名前を示せるようになり、"See how to fix" で GitHub へのアクセスの確認が開きます
- [Claude Code on the web] Improved: GitHub のメールアドレスが未確認でリポジトリーかブランチを読み込めないときのメッセージ。GitHub のメールの設定へのリンクが付きました

**バグ修正**

- Node.js 18 と 20 での `npm install` が、6 月の版の 2.1.197 を入れる問題を修正。版を固定しなければ、今の版が入ります
- MCP のツールが 1 回の要求に対して大きすぎると、会話が "Prompt is too long" のまま動かなくなる問題を修正（anthropics/claude-code#102389）
- 設定を直した後も MCP サーバーが最大 15 分飛ばされる問題と、コンピューターがスリープから戻るとローカルの MCP サーバーへの長い呼び出しが時間切れになる問題を修正
- macOS と Linux で、Claude Code がローカルの MCP サーバーを止めるとき、関係のないプログラムを終わらせることがある問題を修正
- マーケットプレイスを読めないとき、改名の後にプラグインがアンインストールされる問題と、更新で壊れた `marketplace.json` が届いた後にプラグインが読み込まれなくなる問題を修正
- Claude Code を一度も開いていないコンピューターで、公式のプラグインの `claude plugin install` が失敗する問題を修正
- Bitbucket の SSH が bitbucket.org から ssh.bitbucket.org に移った後、Bitbucket のプラグインのマーケットプレイスが SSH で失敗する問題を修正
- Bedrock・Vertex・Foundry の `/model` が、アカウントで使えないモデルのままにする問題と、今のモデルのほかの版を隠す問題を修正
- 管理者が既定のモデルを設定しているとき、モデルを保存していた Enterprise のメンバーの `/model` が、間違った既定のモデルを示して使う問題を修正
- `ANTHROPIC_BASE_URL` のゲートウェイの後ろで再開した会話が別のモデルの ID に切り替わり、次のメッセージが失敗することがある問題を修正
- Claude の編集が拒まれた後、巻き戻しが、そのファイルへの自分の変更を上書きする問題を修正
- API が画像か文書を 1 つ拒んだとき、会話の画像と文書が知らせなしに消える問題を修正
- バックグラウンドのフックが何も言わずに失敗する問題を修正。失敗すると分かるようになり、終了コード 2 で終わった `async` のフックのメッセージは Claude に届きます
- `/cd` の後、プロジェクトの設定のフックに間違った `$CLAUDE_PROJECT_DIR` が渡る問題と、`SessionStart` フックが作った CLAUDE.md が読まれない問題を修正
- `~/.claude/rules` に Claude Code が読めないリンクがあると、そのフォルダーのルールが無視される問題を修正
- worktree のセッションとサブエージェントが、ループや `source` など普通の Bash のコマンドを拒む問題を修正
- `git status` が遅いリポジトリーで、並行するサブエージェントの Bash のコマンドが、ときに数分待つ問題を修正
- スケジュールタスクの中のサブエージェントがタスク全体を受け取り、全部やってしまうことがある問題を修正（anthropics/claude-code#115578）
- サブエージェントのバックグラウンドの作業が終わった後も worktree がロックされたままになる問題と、終わるときにメッセージが届くと worktree が消される問題を修正
- 巻き戻し・やり直し・メッセージの編集の後、もう終わったバックグラウンドのエージェントを Claude が待つ問題を修正
- "Send now" のボタンがバックグラウンドへ移したコマンドを、Stop と Esc が終わらせない問題を修正
- `claude agents` で `/stop` を打つと新しいセッションが始まる問題を修正。止めたいセッションを開いてそこで `/stop` を実行するよう案内します
- 長いバックグラウンドのセッションが、再起動の後の最初のターンで止まる問題を修正
- ブランチかコミットをチェックアウトしていないとき、`/code-review` が読み込みのたびに許可を求める問題を修正
- 既存の skills のフォルダーに Write か Edit で保存したばかりのスキルを Claude が呼ぶと、"Unknown skill" のエラーになる問題を修正
- Windows の PowerShell など、Claude Code 自身がオフにしたツールの回避とみなして、auto モードが普通の作業を塞ぐ問題を修正
- 自動メモリーをオフにした後も、開いている会話で Claude がメモリーを保存する問題を修正
- `~/.claude/projects` かその中のプロジェクトのフォルダーがシンボリックリンクのとき、`claude purge` がデータを残したまま成功と報告する問題を修正。終了コード 1 で終わり、手で消すものを並べます
- Claude がとても大きなファイルを編集するセッションで、プロンプトのたびにメモリーを多く使う問題を修正
- 小さいか狭いウィンドウで、質問と `/model` の選んでいる項目、MCP のツールのプロンプトの "don't ask again"、`/config` の長い設定の名前が隠れる問題を修正
- フルスクリーンモードで、選びながらスクロールすると、コピーしたテキストが重なるか順番が崩れる問題を修正
- ホームフォルダーで Claude Code を始めると、macOS がはっきりした理由なくフォルダーへのアクセスを求める問題を修正
- Linux で、書き込めないフォルダーが読めないフォルダーの中にあると、サンドボックスの中のコマンドが始まらないことがある問題を修正（anthropics/claude-code#111621）
- Linux で `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` を設定すると、Bash が `~/.profile` を読み込まない問題を修正
- `/voice on` が知らないモードとして拒まれる問題を修正（anthropics/claude-code#113361）
- `modelPicker` の設定の `opusplan` の行が `/model` に出ない問題を修正（anthropics/claude-code#89690）
- OpenTelemetry の作業時間が、応答の途中でコンピューターがスリープしていた時間も数える問題を修正（anthropics/claude-code#109242）
- クラウドと Remote Control のセッションが、パーミッションのプロンプトで待ち続ける、モデルの切り替えを無視する、選んだ許可のモードを置き換える、ことがある問題を修正
- Remote Control: 時計が進んでいるコンピューターで、1 つの要求が拒まれるとセッションが終わる問題と、`claude remote-control` が画面の制御コードをログのファイルに書く問題を修正
- Remote Control: ターミナルか VS Code を閉じている間に名前を変えても、セッションが古い名前のままになる問題を修正
- Windows: 日本語・中国語・韓国語のコマンドの出力が化ける問題と、PowerShell でのダウンロードと zip のコマンドが遅い問題を修正
- Windows: コンピューターがスリープから戻ると、サブエージェントとワークフローが失敗する問題を修正
- Self-hosted runner: `--push-outcome-on-release` のセッションが、遅い push の後にコミットを失う問題を修正
- Self-hosted runner: 扱えない出力で runner が終わる問題と、使える一時フォルダーがないのにセッションを引き受ける問題を修正。work order のある runner は、登録を試み続けるようになりました
- [VSCode] パーミッションのプロンプトの下でメッセージを打った後、Enter を 2 回押すと要求を承認してしまう問題を修正
- [VSCode] ウィンドウを開くたびに、セッションの一覧が MCP サーバーを起動し、セッションのフックを走らせる問題を修正
- [VSCode] Claude がとても大きなファイルの一部を読むと、ウィンドウが固まる問題を修正
- [VSCode] Claude のパネルで打った `/model` が、新しいチャット向けにモデルを保存しない問題を修正
- [VSCode] Bedrock・Vertex・Foundry のモデルの選択が、アカウントで使えないモデルのままにする問題を修正
- [VSCode] パーミッションのプロンプトがひとりでに閉じるとき、打っているファイルかチャットからキーボードの入力先を奪う問題を修正
- [VSCode] 別の組織にサインインしている間、会社の組織へのサインインが拒まれる問題と、MCP サーバーの "Reopen sign-in page" が開けないページへ進む問題を修正
- [Claude Code on the web] Claude が作業している間、クラウドのセッションの Add repository が横のパネルに何も示さない問題を修正。選んだリポジトリーがすぐ出ます

**その他**

- **Dispatch の提供終了に合わせた削除**: `mobile`・`platforms`・`overview`・`feature-availability`・`remote-control`・`workflows`・`desktop-linux`・`computer-use` から、Dispatch の説明や表の行が外れました。`mobile` では、クラウドのセッションと Remote Control についての注記も外れています。`platforms` では、使えるプロバイダーの説明が 1 つの段落にまとまり、デスクトップアプリの Code タブを Amazon Bedrock・Google Cloud・Microsoft Foundry で動かすには Claude Desktop on 3P を使う、と整理されました
- **Enterprise のシートの書き方**: 「premium か Chat + Claude Code のシート」が「Claude Code を含むシート」になりました（`claude-code-on-the-web`・`web-quickstart`・`cloud-environments`・`feature-availability`）
- **認証の説明の手直し**: `authentication` と `claude-apps-gateway` で、Claude apps gateway にサインインしている間のモデルへの要求はゲートウェイのトークンを使う、という書き方になりました。`llm-gateway-connect` と `microsoft-foundry` も言い回しが変わっています
- **手順の移動**: `troubleshoot-install` の「This organization has been disabled with an active subscription」が、`errors` への案内になりました（21 行減。詳細は大幅更新の `errors` を参照）
- **画像の差し替えと追加**: `artifacts`・`code-review-setup`・`pr-steward-setup`・`pr-steward-pull-requests`・`claude-projects` の画面の画像が差し替わり、`plugins/mods/interface` に画像が 3 枚加わりました
- **そのほかの言い換えと小さな追記**: `ultrareview`（確認のダイアログが出るのは対話のターミナルのセッション）、`analytics`（リーダーボードはプルリクエストかコードの行数の順）、`admin-setup`（組織に加えられていないと出たときは、プロビジョニングの方法と空いているシートを確かめる）、`voice-dictation`（3 語のしきい値の説明が日本語だけになり、中国語とタイ語の記載が外れた）、`code-review-troubleshooting`（頼む相手が admin から Owner に）、`self-hosted-environments-quickstart`（**Activity** タブの **Runners** の表示）、`share-sessions`、`sessions`（VS Code の拡張機能は CLI と会話の履歴を共有する）、`memory`、`agent-sdk/permissions`・`agent-sdk/hosting`・`agent-sdk/user-input`（例の置き換えが、最初の 1 か所でなくすべての `/tmp` に当たる形に）、`agent-view`、`channels-reference`、`costs`、`debug-your-config`、`deep-links`（README と wiki の例が外れた）、`features-overview`（比較の表から、ファイルを取り込めるかの行が外れた）、`plugins/troubleshooting`、`routines`、`settings-example`、`tools-reference`、`troubleshooting` の数行の変更です
- **書式だけの変化**: `overview` のインストールのタブのコードフェンス 5 か所で、前回 12 回ずつ重なっていた `theme={null}` が 1 回に戻りました

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-09.md](./archives/latest/2026-12-09.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-09.md](./archives/latest-detail/2026-12-09.md)

<!--
base_commit: b9da1fa5d829e00015addb16932afae0fd63c84c
head_commit: ebb99d1c259eeb6e7b40dcd7b237a24c36ddf1ee
generated_at_full: 2026-12-11T15:10:36+09:00
-->
