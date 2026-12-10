---
対象期間: 2026年12月08日 〜 2026年12月09日
作成日: 2026-12-09
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、サンドボックスの中のコマンドが `~/.ssh` や `~/.aws` などの認証情報を既定で読めなくなった（v2.1.341 以降）のが、いちばん影響の大きい変更です。VS Code のドキュメントは 1 ページから 4 ページに分かれ、ゲートウェイ向けに短命のトークンをヘッダーで送る `customHeadersHelper` もできました。changelog には v2.1.341（90 項目）が加わっています**。差分に現れたのは 105 ページ（changelog を含む）で、新規ページが 3 つ、50 行以上変わった大幅更新のページが 7 つです。ほかの多くは、数行の言い換えや、VS Code のページの分割に合わせたリンクの付け替えです。

主要なものを以下に挙げます。

1. サンドボックスの中のコマンドは、SSH・AWS・Google Cloud・Azure・GnuPG などの認証情報の場所を既定で読めなくなった（v2.1.341 以降）。1 か所だけ戻すなら `sandbox.filesystem.allowRead`、全部戻すなら `sandbox.credentials.preset` を `"none"` にする
2. VS Code のドキュメントが導入・使い方・設定とショートカット・トラブルシューティングの 4 ページに分かれ、チャットパネルの Claude がターミナルで実行したコマンドと開いているタブを読む機能（拡張機能 2.1.339 以降）が載った
3. 設定の `customHeadersHelper` ができた（v2.1.341 以降）。指定したコマンドが出力する HTTP ヘッダーをモデルへの要求に付けるもので、短命のトークンを求めるゲートウェイに使う
4. `/plugin install` に `<plugin>@<marketplace>` を付けて打つと、詳細の画面を出さずにユーザーのスコープへインストールする、と載った（v2.1.339 以降）
5. changelog に v2.1.341 が加わった（別のアカウントのセッションを `claude -p` が続ける前に止まること、信頼していない別のリポジトリーの worktree の前に尋ねること、Windows の Bash のコマンドの扱いの変更など）
```

## ハイライト

1. [**サンドボックスが認証情報の場所を既定で隠すようになった**](./latest-detail.md#1-サンドボックスが認証情報の場所を既定で隠すようになった):  
  macOS・Linux・WSL2 で、サンドボックスの中のコマンドから `~/.ssh`・`~/.aws`・`~/.config/gcloud`・`~/.azure`・`~/.gnupg` などが既定で読めなくなりました（v2.1.341 以降）。`aws` や `gcloud` が「サインインしていない」と言う、GPG で署名するコミットが失敗する、といった症状の対処も載っています。Claude Desktop の一部のセッションでは隠れません
2. [**VS Code のドキュメントが 4 ページに分かれ、ターミナルとタブを読む機能が載った**](./latest-detail.md#2-vs-code-のドキュメントが-4-ページに分かれターミナルとタブを読む機能が載った):  
  `vs-code` が導入とサインインのページになり、使い方の `vs-code-guide`、設定とショートカットの `vs-code-settings`、`vs-code-troubleshooting` の 3 ページができました。新しく載ったのは、チャットパネルの Claude が統合ターミナルのコマンドと開いているタブを調べる機能です。モードによっては尋ねずに読むので、止めるには許可のルールを足します
3. [**ゲートウェイ向けに HTTP ヘッダーを作るコマンドを指定できるようになった**](./latest-detail.md#3-ゲートウェイ向けに-http-ヘッダーを作るコマンドを指定できるようになった):  
  `settings-reference` に `customHeadersHelper` ができました（v2.1.341 以降）。コマンドが出力した JSON をモデルへの要求のヘッダーに加え、既定では 5 分ごとに作り直します。`claude-apps-gateway` には、管理設定に置いてサインインの要求にも付ける手順が載っています
4. [**/plugin install が確認なしでインストールする場合が広がったと載った**](./latest-detail.md#4-plugin-install-が確認なしでインストールする場合が広がったと載った):  
  ターミナルのセッションで `/plugin install <name>@<marketplace>` を打つか候補から選ぶと、確認なしにユーザーのスコープへ入ります（v2.1.339 以降）。先に中身を見てスコープを選ぶには、プラグインの名前だけを打ちます。プラグインのコマンドが確認なしに走る場合も `plugins/host-marketplace` にまとまりました
5. [**changelog に v2.1.341 が加わった**](./latest-detail.md#5-changelog-に-v21341-が加わった):  
  v2.1.341（2026年12月09日）の 90 項目です。サンドボックスの変更と `customHeadersHelper` のほか、`claude -p` が別のアカウントか API キーのセッションを続ける前に止まること、デモモードとバックグラウンドのセッションがフォルダーの信頼を尋ねること、`/compact` が速くなったことなどが並びます

## 新規追加されたページ

- [**VS Code 拡張機能を使用する**](./latest-detail.md#1-vs-code-拡張機能を使用するvs-code-guide) ([日本語](https://code.claude.com/docs/ja/vs-code-guide) / [English](https://code.claude.com/docs/en/vs-code-guide)):  
  `vs-code` から分かれた使い方のページ（349 行）。チャットパネルの各部、プロンプトへの文脈の足し方、編集の確認と巻き戻し、セッションの管理、MCP・プラグイン・Chrome をまとめています
- [**VS Code 拡張機能の設定とショートカット**](./latest-detail.md#2-vs-code-拡張機能の設定とショートカットvs-code-settings) ([日本語](https://code.claude.com/docs/ja/vs-code-settings) / [English](https://code.claude.com/docs/en/vs-code-settings)):  
  設定・コマンド・ショートカットの一覧（403 行）。表に **Minimum version** の列ができました。CLI とのつなぎ方、組み込みの IDE の MCP サーバー、リンクから開く方法もここです
- [**VS Code 拡張機能のトラブルシューティング**](./latest-detail.md#3-vs-code-拡張機能のトラブルシューティングvs-code-troubleshooting) ([日本語](https://code.claude.com/docs/ja/vs-code-troubleshooting) / [English](https://code.claude.com/docs/en/vs-code-troubleshooting)):  
  エラーのメッセージの早見表と、症状ごとの直し方（254 行）。アンインストールした拡張機能が戻ってくる場合と、残ったデータの消し方も載っています

## 大幅に更新されたページ

- [**VS Code で Claude Code を使用する**](./latest-detail.md#1-vs-code-が導入とサインインのページになった) ([日本語](https://code.claude.com/docs/ja/vs-code#get-started) / [English](https://code.claude.com/docs/en/vs-code#get-started)):  
  `vs-code` の 1,238 行（追加 82・削除 1,156）。1,237 行あったページが 163 行になり、インストール・初めての会話・サインインと使用量だけを扱います
- [**すべての設定**](./latest-detail.md#2-settings-reference-に-customheadershelper-と認証情報の-preset-が加わった) ([日本語](https://code.claude.com/docs/ja/settings-reference#customheadershelper) / [English](https://code.claude.com/docs/en/settings-reference#customheadershelper)):  
  `settings-reference` の 142 行（追加 108・削除 34）。`customHeadersHelper` と `sandbox.credentials.preset` のほか、強制的に有効にしたプラグインのフックを書き換えられにくくする方法が載りました
- [**サンドボックス化された Bash ツールを設定する**](./latest-detail.md#3-sandboxing-に隠した認証情報の一覧と対処が加わった) ([日本語](https://code.claude.com/docs/ja/sandboxing#protect-credentials) / [English](https://code.claude.com/docs/en/sandboxing#protect-credentials)):  
  `sandboxing` の 129 行（追加 110・削除 19）。既定で隠す認証情報の一覧と症状ごとの対処に加え、ホームディレクトリーがシンボリックリンクの先にあると書き込めない場合の直し方が載りました
- [**エラーリファレンス**](./latest-detail.md#4-errors-の早見表に-47-行が加わった) ([日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)):  
  `errors` の 65 行（追加 58・削除 7）。「Find your error」の表に 47 行が加わりました
- [**Hooks リファレンス**](./latest-detail.md#5-hooks-の例が入力を読めないときに塞ぐ書き方になった) ([日本語](https://code.claude.com/docs/ja/hooks#exit-code-2) / [English](https://code.claude.com/docs/en/hooks#exit-code-2)):  
  `hooks` の 60 行（追加 49・削除 11）。例のスクリプトが、`jq` や PowerShell で入力を読めないときに通してしまわず、拒む書き方になりました
- [**プラグインのインストールと管理**](./latest-detail.md#6-pluginsinstall-に-vs-code-でのプラグインの管理の節ができた) ([日本語](https://code.claude.com/docs/ja/plugins/install#manage-plugins-in-vs-code) / [English](https://code.claude.com/docs/en/plugins/install#manage-plugins-in-vs-code)):  
  `plugins/install` の 53 行（追加 43・削除 10。2 回載る写しごとに同じ）。確認なしのインストールの説明と、VS Code でのプラグインの管理の節が加わりました
- [**MCP を使用して Claude Code をツールに接続する**](./latest-detail.md#7-mcp-の時間制限の説明が短くまとめられた) ([English](https://code.claude.com/docs/en/mcp#time-limits-on-mcp-tool-calls)):  
  `mcp` の 51 行（追加 20・削除 31）。ツールの呼び出しの時間制限と、長い呼び出しをバックグラウンドへ移す説明が短くまとめられました

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `b9da1fa` の 1 回です。差分に現れたのは **105 ページ**（changelog を含む。2 回載る 4 ページの写しを数えると 109）で、ほかに `plugins/security` が中身を変えずに位置だけ移りました。以下は、新規の 3 ページと大幅更新の 7 ページを除くページの変更と、changelog に加わった **v2.1.341（2026年12月09日、90 項目。Added 6・Changed 18・Improvements 10・Bug fixes 56）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- 既定で隠れる認証情報と `claude -p` の実行（`headless`。詳細はハイライト 1 参照）
- ゲートウェイの前のプロキシへ短命のトークンを送る手順（`claude-apps-gateway`・`llm-gateway-connect`・`env-vars`・`managed-settings`・`server-managed-settings`。詳細はハイライト 3 参照）
- **クラウドのセッションの自動圧縮の大きさをアカウントに保存できると載った**（`model-config` の「Save an auto-compact window for cloud sessions」）。ターミナル・VS Code・デスクトップアプリ・claude.ai/code のセッションで `/autocompact` に大きさを付けて実行すると、claude.ai のサブスクリプションでサインインしていれば、今のモデルの大きさとしてアカウントに保存されます。ターミナルと VS Code では Claude Code v2.1.340 以降が要ります。プロジェクトのスレッド・クラウドのスケジュールタスク・self-hosted のセッションは、この大きさを使いません。消すには `/autocompact auto` を実行します — [日本語](https://code.claude.com/docs/ja/model-config#save-a-window-for-cloud-sessions) / [English](https://code.claude.com/docs/en/model-config#save-a-window-for-cloud-sessions)
- **サブエージェントの進捗の要約を止める環境変数が載った**（`env-vars`）。`CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES` を `1` にすると、進捗の要約を書く要求が止まります。サブエージェントは動き続けます（v2.1.318 以降） — [日本語](https://code.claude.com/docs/ja/env-vars#variables) / [English](https://code.claude.com/docs/en/env-vars#variables)
- **self-hosted runner のラッパーのスクリプトに渡る環境変数が載った**（`self-hosted-environments-configuration`）。`SESSION_INGRESS_URL` と `CLAUDE_RUNNER_API_BASE_URL`（Anthropic の API のアドレス）、`CLAUDE_CODE_RUNNER_FORWARDER_ORIGIN`（プロキシの認可のリスナーのアドレス。v2.1.339 以降）です。ラッパーが子の環境を作り直すなら引き継ぎます — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-configuration#wrapper-scripts) / [English](https://code.claude.com/docs/en/self-hosted-environments-configuration#wrapper-scripts)
- Added: モデルへの要求に HTTP ヘッダーを足すコマンドの設定 `customHeadersHelper`（詳細はハイライト 3 参照）
- Self-hosted runner: Added: `--health-host 127.0.0.1`、オーケストレーターの `/readyz` のページ、拒まれたモデルへの要求とセッションの解放のされ方のメトリクス
- Self-hosted runner: Added: 走れないフックと読めないホストの設定についての起動時の警告
- [Claude Code on the web] Added: クラウドのセッションが再起動した後のサブエージェントの自動の再開。パーミッションのプロンプトにも引き続き答えられます
- [Remote Control] Added: claude.ai/code のセッションの Changes のペインに "Compare against"。push 済みのコミットを GitHub の別のブランチと比べられます
- [Claude Tag] Added: 管理設定に github.com のリポジトリーの読み取り専用の段階。Claude は Slack からリポジトリーを読めますが、push とコメントはできません

**機能改善**

- 打って実行する `/plugin install` に合わせた説明の変更（`plugins/host-marketplace`・`plugins/cli-reference`・`plugins/org`・`plugins/troubleshooting`・`plugins/marketplace-reference`・`plugins/anthropic-marketplaces`・`plugins/create-marketplace`・`plugins/relevance`・`claude-security`・`security-guidance`。詳細はハイライト 4 参照）
- **ほかのページに VS Code の節ができた**（`checkpointing`・`prompt-caching`・`worktrees`・`interactive-mode`）。巻き戻しの 4 つの選択肢、プロンプトキャッシュの時計、worktree のセッションの再開、`/btw` の補足の質問のパネルが、`vs-code` からそれぞれのページへ移りました。`/btw` のスレッドは新しい 20 往復を保ち、`cleanupPeriodDays` に従って消えます — [日本語](https://code.claude.com/docs/ja/checkpointing#rewind-in-vs-code) / [English](https://code.claude.com/docs/en/checkpointing#rewind-in-vs-code)
- **plan モードは「編集しない」から「作業を始める前に提案する」という説明になった**（`permission-modes`・`permissions`・`desktop`・`desktop-quickstart`・`claude-code-on-the-web`・`sub-agents`・`glossary`・`champion-kit`・`communications-kit`）。Claude のファイルのツールによる編集はたいてい承認まで塞がれますが、計画の間に走るシェルのコマンドがファイルを変えることはある、と明記されました — [日本語](https://code.claude.com/docs/ja/permission-modes#analyze-before-you-edit-with-plan-mode) / [English](https://code.claude.com/docs/en/permission-modes#analyze-before-you-edit-with-plan-mode)
- **保護されたパスに、その場で読み込むプラグインのフォルダーが加わった**（`permission-modes` の「Protected paths」）。ローカルのマーケットプレイスからその場で読み込む有効なプラグインのフォルダーなどです（v2.1.339 以降） — [日本語](https://code.claude.com/docs/ja/permission-modes#protected-paths) / [English](https://code.claude.com/docs/en/permission-modes#protected-paths)
- **モデルの勧め方が、Opus から始めて軽い仕事は Sonnet へ、という書き方になった**（`costs`・`model-config`・`communications-kit`）。これまでは「Sonnet がほとんどのコーディングをこなし、Opus は複雑な設計の判断などに取っておく」という説明でした — [日本語](https://code.claude.com/docs/ja/costs#choose-the-right-model) / [English](https://code.claude.com/docs/en/costs#choose-the-right-model)
- **1M のコンテキストウィンドウの説明に Haiku 5.5 が加わった**（`google-vertex-ai`・`amazon-bedrock`・`microsoft-foundry`）。Google Cloud と Amazon Bedrock では、`ANTHROPIC_DEFAULT_HAIKU_MODEL` を設定しなければ `haiku` のエイリアスは Haiku 4.5 になります。Haiku 5.5 を使うには、v2.1.293 以降で `claude --model claude-haiku-5-5` を実行します（Bedrock では Invoke API の場合） — [日本語](https://code.claude.com/docs/ja/google-vertex-ai#1m-token-context-window) / [English](https://code.claude.com/docs/en/google-vertex-ai#1m-token-context-window)
- **管理された MCP サーバーの許可リストと拒否リストの説明が整理された**（`managed-mcp`）。`managed-mcp.json` のサーバーを止めるには、管理設定かユーザー設定に `deniedMcpServers` のエントリーを足します。v2.1.304 以前から更新する前に、`allowedMcpServers` で塞いでいるサーバーを拒否リストへ移しておかないと、知らせなしに読み込まれます — [日本語](https://code.claude.com/docs/ja/managed-mcp#how-allowlists-and-denylists-apply-to-the-managed-set) / [English](https://code.claude.com/docs/en/managed-mcp#how-allowlists-and-denylists-apply-to-the-managed-set)
- **テレメトリーをオフにしていても claude.ai のスキルとプラグインが同期できると載った**（`skills`・`plugins/loading`・`env-vars`）。`DISABLE_TELEMETRY` か `DO_NOT_TRACK` だけを設定しているなら、v2.1.341 以降で同期できます。`ANTHROPIC_BASE_URL` を Anthropic 以外のホストに向けていると同期しません — [日本語](https://code.claude.com/docs/ja/skills#where-synced-skills-load) / [English](https://code.claude.com/docs/en/skills#where-synced-skills-load)
- **クラウド環境のキャッシュの期限が約 7 日から約 2 日になった**（`cloud-environments` の「Environment caching」）。期限が切れると、セットアップスクリプトがまた走ります — [日本語](https://code.claude.com/docs/ja/cloud-environments#environment-caching) / [English](https://code.claude.com/docs/en/cloud-environments#environment-caching)
- **`bypassPermissions` モードは「ほとんど」の確認をなくす、という書き方になった**（`permission-modes`）。オフになるのは、ほとんどのパーミッションのプロンプトと安全の確認です — [English](https://code.claude.com/docs/en/permission-modes#skip-all-checks-with-bypasspermissions-mode)
- **JetBrains の「すべてのネットワークインターフェースからの接続を受け付ける」設定は、Windows では既定でオンだと明記された**（`jetbrains`）。ポートがローカルのネットワークから届き、ネットワーク越しにつなぐと通信と認証トークンが平文で流れます。ループバックで届くならオフにして IDE を再起動するよう勧めています — [English](https://code.claude.com/docs/en/jetbrains#the-built-in-ide-mcp-server)
- **worktree の名前を使い回すとコミットを失いうるという警告が加わった**（`worktrees`）。`git worktree remove` で外した後に同じ名前を使うと、Claude Code は `worktree-<name>` のブランチを、マージしていないコミットを確かめずに上書きします — [English](https://code.claude.com/docs/en/worktrees#reuse-a-worktree-name)
- **ネットワークの許可に `challenges.cloudflare.com` が加わった**（`network-config`・`desktop`）。claude.ai がページの前に出すブラウザーの確認に使います。`network-config` では、モデルへの要求を URL のパスで許すなら `/v1/messages` の前方一致にする、とも加わりました — [English](https://code.claude.com/docs/en/network-config#network-access-requirements)
- **`Login expired` が繰り返し出るときの確かめ方が載った**（`troubleshoot-install`）。保存したサインインを別のマシンへ写していないか、使用量を示すツールなど別のプログラムが使っていないかを見ます — [English](https://code.claude.com/docs/en/troubleshoot-install#not-logged-in-or-token-expired)
- **auto モードの分類器が読む CLAUDE.md の範囲が明記された**（`auto-mode-config`）。起動時に読み込まれるものだけで、サブディレクトリーの CLAUDE.md やパスを限ったルールのように必要になって読み込まれるものは加わりません。「force push しない」のような指示は、プロジェクトのルートの CLAUDE.md に置きます — [English](https://code.claude.com/docs/en/auto-mode-config#where-the-classifier-reads-configuration)
- **mod のフックの実行時間の上限が延びた**（`plugins/mods/reference` の「Limits」）。v2.1.339 以降は、フックが 1 つのイベントで使える時間が 10 秒から 40 秒に、`.catch` のハンドラーが 1 秒から 15 秒になっています — [English](https://code.claude.com/docs/en/plugins/mods/reference#limits)
- **CLI の computer use が、デスクトップアプリの拒否したアプリの一覧を使うようになった**（`computer-use`）。v2.1.339 以降が要ります — [English](https://code.claude.com/docs/en/computer-use#differences-from-the-desktop-app)
- **PR Steward を GitHub Enterprise Server で使うときの人の指定が変わった**（`pr-steward-setup`）。「**All eligible authors** を選ぶ」から、そのサーバーでのユーザー名を入力する、になりました。self-hosted の環境では、最低の版を下回らないよう runner を更新し、`CLAUDE_CODE_AUTO_MODE_SERVER` を `0` にしているなら外します — [English](https://code.claude.com/docs/en/pr-steward-setup#turn-on-pr-steward-and-add-repositories)
- **fast mode に切り替えたときの費用は、キャッシュの書き込みとして請求されるという説明になった**（`fast-mode`・`prompt-caching`）。これまでは「キャッシュのない入力トークンの全額」という書き方でした — [English](https://code.claude.com/docs/en/fast-mode#understand-the-cost-tradeoff)
- **プラグインのインストールのときに設定のダイアログが開く条件が改められた**（`plugins/components`・`plugins/troubleshooting`・`plugins/create`）。`required` で既定値のない、まだ設定していない項目があるときに開きます。**Installed** のタブから有効にする場合は、未設定の項目がどれか 1 つでもあれば開きます — [日本語](https://code.claude.com/docs/ja/plugins/components#when-the-configuration-dialog-appears) / [English](https://code.claude.com/docs/en/plugins/components#when-the-configuration-dialog-appears)
- **セッションの途中で作った `agents` ディレクトリーのために再起動が要るのは、v2.1.329 より前だけになった**（`agent-sdk/subagents`） — [English](https://code.claude.com/docs/en/agent-sdk/subagents#filesystem-based-agents-not-loading)
- **デスクトップアプリの Windows のインストーラーが 1 つにまとまった**（`desktop`・`desktop-quickstart`）。x64 のマシンと、Windows 11 の ARM64 のマシンに同じものを使います。ARM64 の Windows 10 では別のインストーラーを使います — [日本語](https://code.claude.com/docs/ja/desktop-quickstart) / [English](https://code.claude.com/docs/en/desktop-quickstart)
- Changed: サンドボックスの中のコマンドが、保存した SSH・クラウドなどのサインインを既定で読まないように（詳細はハイライト 1 参照）
- Changed: Claude Desktop の管理者向け。保存したサインインを隠すのは Desktop では一時停止中です。テレメトリーがオフの場合と、サードパーティのプロバイダーで Claude Code 自身の設定がサンドボックスをオンにする場合は除きます
- Changed: Claude Desktop の管理者向け。読めるままにするには、管理設定で `sandbox.credentials.preset` を `"none"` にします。`parentSettingsBehavior: "merge"` がないと、そこに何か設定するだけでサンドボックスがオフになります
- Changed: デモモード（`IS_DEMO`）とバックグラウンドのセッションが、フォルダーの信頼を尋ねるように。省くには `~/.claude.json` の `projects["<path>"].hasTrustDialogAccepted` を `true` にします（Windows のパスも `/` で書く）
- Changed: 信頼していない別のリポジトリー（サブモジュールなど）の worktree を Claude が使う前に尋ねるように
- Changed: `claude -p` が、別のアカウントか API キーのセッションを続ける前に止まるように（段階的に展開中）。`--allow-account-switch` か `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` で続けられます
- Changed: auto モードで、ほかを止めるよう頼まれない限り、自分が始めたプログラムだけを止めるよう Claude に伝えるように
- Changed: 組織が制限する claude.ai のコネクター。自分の設定がないツールは、使うたびに尋ねます
- Changed: MCP のサインインがローカルのポートを選ぶ方法。プロバイダーが 1 つのポートしか受け付けないなら `--callback-port` で指定します
- Changed: "You should know" のプラグインが、メモを出す回数を減らすように
- Changed: ダイアログのキーの案内を `enter to confirm` のような小文字に。古い文言を探すスクリプトは更新します
- Gateway: Changed: Claude Desktop が廃止した `desktop` の設定があるとき、起動しないのでなく警告を出して起動するように
- Windows: Changed: `PreToolUse` フックがバックスラッシュを二重にした Bash のコマンドを、たいてい拒むように。2.1.340 から要らないフックで、`rm` が違うファイルを消すことがあるので外します
- Windows: Changed: Bash のコマンドがショートカット（`.lnk`）とシステムのファイルを書き込み・移動・削除する前に尋ねるように
- Self-hosted runner: Changed: セッションを始める git のコマンド。`git` のラッパーは `symbolic-ref`・`for-each-ref`・`version` と `refs/worktree/` への fetch などの新しいものを許す必要があります
- Self-hosted runner: Changed: とても長いツールの一覧を持つセッションの始め方。ラッパーのスクリプトは `--session-args-file`・`--sdk-url`・`CLAUDE_CONFIG_DIR` を渡し、この版以降を起動する必要があります
- [VSCode] Changed: パーミッションのプロンプトと質問が出ても、キーボードの入力先はメッセージの欄のままに。続けて打てます
- [VSCode] Changed: チャットは、ホームフォルダーも含め、信頼したフォルダーでだけ始まるように
- Improved: 圧縮の速さ。`/compact`・自動の圧縮・`/rewind` が、先に下書きを作らず要約を直接書きます
- Improved: プラグインが多いときの読み込みの速さ（とくに Windows）
- Improved: エージェントの一覧。開いている間、終わったエージェントはたいてい 1 時間でなく 4 時間まで使える状態のままです
- Improved: 計画の承認。"Yes" を選んだまま打ち始めると、その言葉がフィードバックとして Claude に届きます
- Improved: Linux と WSL。サンドボックスを始められないとき、理由を示します
- Improved: クラウドのセッション。ネットワークの設定がサイトを塞いだことが Claude に分かるようになり、ほかのサイトを試すことが減ります
- Improved: 管理設定。組織で auto モードをオフにすると、走っているセッションにも、次に auto モードに入った少し後に当たります
- [VSCode] Improved: 長いチャットと、セッションが多いときの履歴の速さ
- [Claude Code on the web] Improved: self-hosted の環境でセッションを始められないときのエラー。リポジトリーを用意できなかったことや、ブランチかタグが見つからなかったことを示せます
- [Remote Control] Improved: claude.ai/code で新しいセッションを始める場所の選び方。先にコンピューターを選び、次にそのフォルダーを選びます

**バグ修正**

- 管理設定かユーザー設定の最上位に `"defaultMode": "default"` があるとセッションが auto モードで始まる問題を修正（Manual モードで始まるようになりました）
- `DISABLE_TELEMETRY` か `DO_NOT_TRACK` を設定したとき、または VS Code でエディターのテレメトリーがオフのとき、claude.ai のアカウントのプラグインとスキルが同期されない問題を修正
- 複数のセッションが同時に使った後にリモートの MCP サーバーがまたサインインを求める問題と、サーバーの質問への答えが失われることがある問題を修正
- 会話から画像が落ちることがある問題を修正
- 大きな画像が多い会話で圧縮が失敗する問題と、大きなファイルを多く読むターンが "Autocompact is thrashing" で終わることがある問題を修正
- スケジュールタスクが複数のセッションで同時に走ることがある問題と、再起動したバックグラウンドのセッションで走らない問題を修正
- バックグラウンドのセッションが、再起動の後に最初のプロンプトかツールの呼び出しを繰り返すことがある問題を修正
- macOS のバックグラウンドのセッションが、Mac からログアウトするとサインインとネットワークのアクセスを失う問題を修正（次に `claude agents` を開くと再起動します）
- Sonnet 5.5 や Haiku 5.5 などのモデルで、auto モードが一部の操作を拒む問題を修正。課金される安全の確認についての知らせは、答えを待つようになりました
- デスクトップアプリか IDE で計画を受け入れた後、"Always allow" のルールをまた尋ねる問題を修正
- `claude -p` で、再開したセッションから前のメッセージが欠けることがある問題と、変わっていないファイルの編集を拒む問題を修正
- `claude -p` で `/compact` などの組み込みのコマンドが失敗すると、エラーでなく空行を出す問題を修正
- `/model` と `/fast` が、オンでないのに fast mode がオンだと言うことがある問題を修正
- デスクトップアプリ・VS Code・`claude -p` で、1 ターンに大きなファイルを何度も編集するとメモリーが 1 GB 以上増える問題を修正
- デスクトップアプリで巻き戻すかメッセージを編集した後、Claude が worktree の外で作業する問題を修正
- macOS のデスクトップアプリで、Claude の `pkill` のコマンドがほかのセッションを終わらせることがある問題を修正
- npm か git が応答しないとき、`claude doctor`・`claude update`・`/status`・プラグインのインストールが最大 10 分固まる問題を修正
- とても大きな diff を広げる、数千の MCP サーバーを持つ別のエージェントの設定を取り込む、`FileChanged` フックが見張る数千のファイルを変える、といったときに固まる問題を修正
- セッションをバックグラウンドへ移した後、終わったサブエージェントにメッセージが届かない問題を修正
- 更新の後、エージェントの一覧が新しいセッション向けの `/model`・`/effort`・`/fast` の選択を忘れる問題を修正
- Xcode・Swift・Android Gradle の失敗したテストが、出力を別のコマンドにパイプすると失敗と示されない問題を修正
- ほかのプログラムによる `settings.json` の編集を Claude Code が元に戻すことがある問題と、打ち間違えたパーミッションのルールを警告の前に消す問題を修正
- サーバーの設定に有効なものがないとき、`cleanupPeriodDays` を除く MDM と `managed-settings.json` のルールが無視される問題を修正。起動を止めうるようになりました（`sandbox.failIfUnavailable`）
- macOS の管理された環境設定のプロファイルで、`Settings` のキーの下の設定が無視される問題を修正。そこの `cleanupPeriodDays` は、古い会話を消すようになります
- 認証情報のファイルが自前のトークンサービスを名指すと、2.1.340 から Vertex の要求が拒まれる問題を修正。まだ拒まれるなら、環境変数の `CLAUDE_CODE_GOOGLE_CREDENTIAL_HOSTS` にそのホストを設定します
- プロキシの要るネットワークで、AWS のプロファイルがロールを引き受けるとき、デスクトップアプリの Bedrock の要求が失敗する問題を修正
- `claude --teleport` がセッションのリンクを受け付けない問題と、`/teleport` が不要なサインインを求める問題を修正
- クラウドのセッションで `/code-review` がリポジトリーの REVIEW.md に従わない問題を修正
- クラウドのセッションがメッセージに答えないままにする、Stop を無視する、巻き戻しで消したメッセージを戻す、ことがある問題を修正
- Claude in Chrome が別のセッションのブラウザーに切り替わる問題と、接続が応答しなくなったときにブラウザーがつながっていないと言う問題を修正
- `claude attach` が強制終了されるとターミナルが使えなくなる問題と、別のプログラムの終了後にキーボードが固まる問題を修正（Enter で戻るようになりました）
- 素早く打つか音声で入力すると、"down" や "escape" のような語がメニューと質問でキーとして働く問題を修正
- フルスクリーンモードで選んだテキストがコピーされないことがある問題と、いちばん下へスクロールした後に新しい出力を追わない問題を修正
- とても長いリストの項目が欠ける、リストの中の表がただのテキストで出る、ヒンディー語・ベンガル語などのテキストがウィンドウの右端で切れる、といった問題を修正
- Remote Control: 1 つの要求が拒まれると接続が終わる問題と、Stop all tasks を押した後に Claude がひとりでにまた始める問題を修正
- Remote Control: 再接続の後にセッションの名前が変わる問題と、新しい名前が VS Code や Claude のアプリに届かない問題を修正
- Remote Control: 安全のための仕組みが会話を別のモデルに切り替えたことを、スマートフォンと Web が知らせない問題を修正
- Windows: アプリを終了した後も Claude が走らせたコマンドが続く問題と、巻き戻した後もバックグラウンドのコマンドが続く問題を修正
- Windows: VS Code で信頼したフォルダーをターミナルでまた尋ねる問題と、その逆の問題を修正
- Self-hosted runner: Anthropic の API が待つよう求めたとき、ツールの一覧がとても長いとき、git の fetch の失敗や残骸の後に、セッションを始められない問題を修正
- Self-hosted runner: runner が開けるファイルの数を使い切るとすべてのセッションが終わる問題と、runner の内部エラーの後にセッションが走り続ける問題を修正
- Self-hosted runner: サーバーかプロキシがセッションを拒むとその worktree が消される問題と、セッションが別の会話を引き継ぐ問題を修正
- Self-hosted runner: セッション後のフックが始めたプログラムが走っていると runner が終わらない問題と、フックが終わりなく出力すると時間の制限と終了の指示を無視する問題を修正
- [VSCode] ウィンドウの再読み込みの後にセッションが開き直るとき、または Claude のタブを別のウィンドウへ移すとき、メッセージの欄のテキストが失われる問題を修正
- [VSCode] 開いているフォルダーが Windows のネットワーク共有のいちばん上のとき、チャットとセッションの履歴が見えなくなる問題を修正
- [VSCode] Amazon Bedrock で AWS のサインインに 1 分より長くかかるとチャットが始まらない問題を修正（待つ間、リンクとコードが出ます）
- [VSCode] 50,000 文字を超える貼り付けが拒まれる問題を修正（約 150 KB まで添付されます）
- [VSCode] ほかの拡張機能かページの翻訳がチャットのテキストを変えると "Something went wrong" のエラーが出る問題を修正
- [VSCode] effort のスライダーを Max まで上げた後、新しいセッションが Extra high で始まる問題を修正
- [VSCode] `@terminal` のメンションが、別のターミナルの出力を送るか何も送らない問題を修正
- [VSCode] Claude Code を開くリンクが、プロンプトを途中で切るか化けさせる問題を修正
- [VSCode] ターミナルの Claude が、クリックするまでどのファイルが開いているか分からない問題を修正
- [VSCode] Session history からアイドルのチャットをアーカイブした後も Claude が走り続ける問題を修正
- [Claude Code on the web] セッションを始められないときに繰り返しのスケジュールタスクが飛ばされることがある問題と、サブエージェントが作業中なのに終わったと示される問題を修正
- [Claude Code on the web] `/goal` で目標を設定した後、作業中の表示と Stop のボタンが消える問題を修正
- [Code Review] URL のパスの ID など、山括弧の中の仮の名前が、GitHub のレビューのコメントから欠けることがある問題を修正

**その他**

- **画面の呼び方の追従**: デスクトップアプリと claude.ai/code のメニューのアイコンが **⋮** やキャレットから **⋯** になり、**View options** の下の項目も案内されるようになりました（`desktop`・`claude-code-on-the-web`・`web-quickstart`・`cloud-environments`・`routines`）。管理画面の **Plugins & skills** と「新しいレイアウト」の併記は **Organization settings** への案内に（`plugins/org`・`plugins/host-marketplace`・`github-enterprise-server`・`monitoring-usage`・`mcp`）、**Scheduled tasks (Was Routines)** と **Routines** の併記は **Scheduled tasks** だけになっています（`routines`・`errors`）
- **フックとスクリプトの例の手直し**: `hooks-guide`・`sub-agents` のフックの例が、入力を読めないときに塞ぐ書き方になりました（詳細は大幅更新の `hooks` を参照）。`gitlab-ci-cd` の例は、プロンプトの先頭に `Task: ` を付けています
- **そのほかの言い換えと小さな追記**: `permissions`（取り除く前置きの説明を箇条書きに）、`agent-sdk/typescript`（`/core` から取り込める関数の一覧、`always_ask` の説明）、`agent-sdk/python`（`env` を設定ファイルが上書きしうること）、`best-practices`（シェルのコマンドによる編集も塞ぐには `Edit` の拒否のルールを足すこと）、`context-window`（圧縮の後に戻るファイルの説明）、`server-managed-settings`（Enterprise から Team へ移る前に設定を写すこと、SCIM のディレクトリーを替えるとグループの設定は引き継がれないこと）、`remote-control`（顔認証などのないデバイスでのサインイン）、`claude-projects`、`code-review-costs`（上限を決めるまで月の支出の上限はないこと）、`ship-command-troubleshooting`（Windows で GitHub CLI が見つからないときの直し方）、`desktop-scheduled-tasks`（ボタンの名前が **New** の場合）、`mobile`・`agent-view`・`artifacts`・`plugin-evals`・`claude-apps-gateway-config`・`pr-steward-troubleshooting`・`agent-sdk/secure-deployment`・`plugins/mods/api`・`plugins/mods/events`・`plugins/mods/interface` の数行の変更です
- **外れた説明**: `desktop-linux` の「音声入力は Linux のデスクトップアプリでは使えない」、`fullscreen` の「圧縮したセッションを再開すると、スクロールは `Conversation compacted` の行で止まる」、`how-claude-code-works` の Accept edits が尋ねずに走らせるコマンドの例の `mv`（v2.1.340 の変更にあたる）、`claude-directory` の「消したセッションのスクラッチパッドは自分で消すまで残る」などです
- **ほぼリンク先の付け替えだけのページ**: `vs-code` の分割に伴い、`voice-dictation`・`troubleshooting`・`setup`・`security`・`mcp-quickstart`・`chrome`・`deep-links`・`sessions`・`output-styles` は、リンク先と前後の言い回しだけが変わりました。`tools-reference` ではこれに加えて、`AskUserQuestion` に答える方法から notes の欄が外れています
- **`llms.txt` の変化**: 440 行から 446 行になりました（追加 19・削除 13）。VS Code の 4 ページが「Visual Studio Code」の見出しの下にまとまり、URL は 220 から 223 に、各言語の索引の件数も 220 から 223 になっています。`auto-mode-classifier-billing` の説明文も変わりました
- **書式だけの変化**: `overview` のインストールのタブのコードフェンス 5 か所で、前回 1 回に戻った `theme={null}` が、また 12 回ずつ重なっています

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-08.md](./archives/latest/2026-12-08.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-08.md](./archives/latest-detail/2026-12-08.md)

<!--
base_commit: 4ae1bf0186dcc0705c9338fe1f74fa892a9e1925
head_commit: b9da1fa5d829e00015addb16932afae0fd63c84c
generated_at_full: 2026-12-10T15:09:26+09:00
-->
