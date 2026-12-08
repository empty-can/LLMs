---
対象期間: 2026年12月06日 〜 2026年12月07日
作成日: 2026-12-07
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、ゲートウェイの裏で auto モードのフォールバックの分類器リクエストを API が受け付けなくなった場合の説明が加わり、`CLAUDE_CODE_AUTO_MODE_SERVER=0` を勧める記述が各ページから外れた回です。あわせて、`/ship` と `/steward` の監視がネイティブ Windows で始められるようになり（v2.1.339 以降）、VS Code の拡張機能の Web タブは Cloud タブになりました。changelog には v2.1.339 が加わっています**。差分に現れたのは 45 ページ（changelog を含む）で、50 行以上変わった大幅更新のページは `vs-code`（53 行）の 1 つです。changelog には v2.1.339（123 項目）が加わりました。新規ページと新着情報のページはなく、`llms.txt` は変わっていません。`llms-full.txt` の生の差分は追加 342・削除 161 で、総行数は 139,803 行から 139,984 行になりました。

主要なものを以下に挙げます。

1. ゲートウェイの裏で、API が auto モードのフォールバックの分類器リクエストを受け付けなくなった場合（操作ごとに承認を求められる）の説明と、ゲートウェイ向けの `fallback_check` の節ができた。`CLAUDE_CODE_AUTO_MODE_SERVER=0` で自前の分類器に切り替える案内は外れた
2. `/ship` と `/steward` の監視が、Git for Windows と v2.1.339 以降のネイティブ Windows で始められるようになり、監視のために git のサインインを保存する節ができた
3. ローカルの `/code-review` が、ルートの `REVIEW.md`（v2.1.333 以降）とサブディレクトリーの `REVIEW.md`（v2.1.334 以降）に従うと明記された
4. OpenTelemetry の `user_prompt` イベントに、ターンの途中でキューから取ったプロンプトを示す `delivery.mode`（`mid_turn`）が載り、`api_request` イベントに `ttft_ms` が加わった
5. changelog に v2.1.339 が加わった（Bedrock・Vertex・Foundry の Haiku 5.5、auto モードの組み込みの安全の確認が終わることの警告、バイナリーの事前コンパイル、computer use の macOS 14 以降の要件など）
```

## ハイライト

1. [**auto モードのフォールバックの分類器リクエストを API が受け付けない場合の説明が加わった**](./latest-detail.md#1-auto-モードのフォールバックの分類器リクエストを-api-が受け付けない場合の説明が加わった):  
  `auto-mode-classifier-billing` に h2「Stop approval prompts behind a gateway」ができ、サーバー側の確認が届かないうえに API が Claude Code のフォールバックの分類器リクエストを受け付けなくなると、auto モードが確かめる操作ごとに承認を求められる、と載りました。`llm-gateway-protocol` には `fallback_check` の節ができ、`permission-modes`・`errors`・`llm-gateway-protocol` からは `CLAUDE_CODE_AUTO_MODE_SERVER=0` で自前の分類器に切り替える案内が外れています
2. [**/ship と /steward の監視がネイティブ Windows で始められるようになった**](./latest-detail.md#2-ship-と-steward-の監視がネイティブ-windows-で始められるようになった):  
  `ship-command` の前提条件に「ネイティブ Windows での監視には Git for Windows と Claude Code v2.1.339 以降」が加わり、「ネイティブ Windows では監視が始まらない」という記述が外れました。`ship-command-troubleshooting` には h3「Save a git sign-in for a watch」と、監視中のメッセージの 3 行ができています
3. [**ローカルの /code-review が REVIEW.md に従うと明記された**](./latest-detail.md#3-ローカルの-code-review-が-reviewmd-に従うと明記された):  
  `code-review-local` の「What the review reads and edits」で、これまでの「`REVIEW.md` は読まない」が、`origin` の既定のブランチのルートの `REVIEW.md` に従う（v2.1.333 以降）、範囲を渡すか対象を省けばサブディレクトリーの `REVIEW.md` にも従う（v2.1.334 以降）、になりました。`code-review-customize` の注記も同じ内容に改められています
4. [**OpenTelemetry の user_prompt イベントにキューから取ったプロンプトの印が付いた**](./latest-detail.md#4-opentelemetry-の-user_prompt-イベントにキューから取ったプロンプトの印が付いた):  
  `monitoring-usage` で、`user_prompt` イベントの `delivery.mode` 属性（`mid_turn`。v2.1.324 以降）が載りました。そのイベントは走っているターンの `prompt.id` を持つので、`prompt.id` で結合するときは `delivery.mode` のない `user_prompt` だけを使います。`api_request` イベントには `ttft_ms` が加わりました
5. [**changelog に v2.1.339 が加わった**](./latest-detail.md#5-changelog-に-v21339-が加わった):  
  v2.1.339（2026年12月07日）の 123 項目です。Bedrock・Vertex・Foundry の `/model` の Haiku 5.5、auto モードの組み込みの安全の確認が終わることの警告、すべてのプラットフォームのバイナリーの事前コンパイル、computer use の macOS 14 以降の要件、`/plugin install <name>@<marketplace>` がすぐインストールすること、VS Code の新しい見た目の多くの追加と修正などが並びます

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のまま変わらず、`llms-full.txt` の `Source:` の行も 225 のままです）

## 大幅に更新されたページ

- [**VS Code で Claude Code を使用する**](./latest-detail.md#1-vs-code-の拡張機能の-web-タブが-cloud-タブになった) ([日本語](https://code.claude.com/docs/ja/vs-code#resume-cloud-sessions-from-claude-ai) / [English](https://code.claude.com/docs/en/vs-code#resume-cloud-sessions-from-claude-ai)):  
  `vs-code` の 53 行（追加 27・削除 26）。クラウドのセッションを並べる Web タブが Cloud タブになり（v2.1.333 より前は Web タブ）、TLS を検査するプロキシの裏で口述か Cloud タブが失敗する場合のトラブルシューティングが書き直されました。プロンプト欄のコマンドメニューの項目の場所の書き方も改められています

## 軽微な更新

今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません（440 行・URL 220 のまま）。対象期間の取り込みは `5020be4` の 1 回です。`llms-full.txt` で差分に現れたのは **45 ページ**（changelog を含む。2 回載る `model-config` の写しを数えると 46）で、changelog（追加 139）を除く **44 ページ**（写しを数えると 45）の変化は合計で追加 203・削除 161 です（全体で追加 342・削除 161 になり、生の差分と一致します）。`model-config` の 2 つの写しは同じように変わりました。以下は、大幅更新の `vs-code` を除くこれらのページの変更と、changelog に加わった **v2.1.339（2026年12月07日、123 項目。Added 16・Changed 28・Improvements 10・Bug fixes 69）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- フォールバックの分類器リクエストを API が受け付けない場合の節と `fallback_check` の節（`auto-mode-classifier-billing`・`llm-gateway-protocol`。詳細はハイライト 1 参照）
- ネイティブ Windows での `/ship` と `/steward` の監視と、git のサインインを保存する節（`ship-command`・`ship-command-troubleshooting`。詳細はハイライト 2 参照）
- OpenTelemetry の `user_prompt` イベントの `delivery.mode` と `api_request` イベントの `ttft_ms`（`monitoring-usage`。詳細はハイライト 4 参照）
- **遅い言語サーバーの設定の節ができた**（`plugins/components` の「Configure a slow language server」）。言語サーバーの起動が遅いなら、`.lsp.json` か `lspServers` のエントリーから `startupTimeout` を省き、`requestTimeout` を initialize の要求に答えるまでの時間より大きくします（`requestTimeout` の既定は `60000` ミリ秒）。`startupTimeout` が未設定なら要求はサーバーを待ち、`requestTimeout` より長くかかると LSP のツールの呼び出しは準備ができるまですぐ `is still starting` のエラーを返します。設定してあれば、その時間内に起動しないと待っている要求が失敗してサーバーが止まり、次の要求で `maxRestarts`（既定は 3）回まで再起動します。最後の再起動も時間切れになるか `restartOnCrash` が `false` なら、`/reload-plugins` を実行するまで止まったままです。`plugins/manifest-reference` の `lspServers` の表でも、`startupTimeout` は「initialize の要求に答えるのを待つミリ秒。設定すれば超えたサーバーを止め、未設定なら答えるまで待つ」、`restartOnCrash` は「起動の時間切れの後に再起動するかも決める」になりました — [日本語](https://code.claude.com/docs/ja/plugins/components#configure-a-slow-language-server) / [English](https://code.claude.com/docs/en/plugins/components#configure-a-slow-language-server)
- **組織の既定の effort のレベルが個人の設定より優先する場合が載った**（`model-config` の 2 つの写しの「Adjust effort level」）。effort のレベルを決める順序の 4 番目（設定）に、Owner が **Always start with the default model and effort level** の設定をオンにすると、Owner が決めた既定のレベルがユーザー・プロジェクト・ローカルの設定のレベルより優先し、そのレベルは組織の既定のモデルにだけ当たる、と加わりました。`/effort` のスライダーで `Enter` を押す説明からは「後のセッションにも当てる」が外れています — [日本語](https://code.claude.com/docs/ja/model-config#adjust-effort-level) / [English](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- **組み込みの mod を並べる Built-in タブが載った**（`plugins/mods/overview` の「Mods built into Claude Code」ほか）。`/plugin` の **Built-in** タブで組み込みの mod を見ます（v2.1.333 より前は **Installed** タブ）。v2.1.333 以降で組み込みのガードが読み込まれているかは、**Built-in** タブで `cc-plugin-sec-default` を探し、**Security default** の行にチェックがあれば読み込まれ、行がないか `off by your organization` とあれば読み込まれていない、と確かめます。charts の mod（`cc-plugin-easel`）も **Built-in** タブで探します。`plugins/cli-reference` の `/plugin enable`・`/plugin disable` は **Installed** か **Built-in** のタブでプラグインを開き、`interactive-mode` の You should know も **Built-in** タブでオフにできる、という書き方になりました — [日本語](https://code.claude.com/docs/ja/plugins/mods/overview#mods-built-into-claude-code) / [English](https://code.claude.com/docs/en/plugins/mods/overview#mods-built-into-claude-code)
- **CLI と Desktop で自動メモリーを共有すると明記された**（`desktop` の「Coming from the CLI?」）。同じコンピューターの同じリポジトリーかフォルダーで作業すると、既定で自動メモリーのメモが CLI と Desktop の両方で使えます。Windows では WSL のセッションのメモと WSL の外で保存したメモは別のままです — [日本語](https://code.claude.com/docs/ja/desktop#coming-from-the-cli) / [English](https://code.claude.com/docs/en/desktop#coming-from-the-cli)
- **mod の描画先の `CommandOutput` が VS Code に広がった**（`plugins/mods/reference` の「Render sites」）。`CommandOutput` は Terminal・Desktop に加えて VS Code でも使え、VS Code では拡張機能の v2.1.333 以降が要ります。「Limits」の、ほかの mod が `engine.create` で足したメソッドの呼び出しの時間の上限は「10 秒」から「少なくとも 10 秒（非同期ジェネレーターのメソッドを除く）」になり、時間切れの理由は `did not answer within <n>ms` と上限を示します — [日本語](https://code.claude.com/docs/ja/plugins/mods/reference#render-sites) / [English](https://code.claude.com/docs/en/plugins/mods/reference#render-sites)
- Added: Bedrock・Vertex・Foundry の `/model` に Haiku 5.5
- Added: 会話が始めたときと別のアカウントか組織で続く前に、ターミナルで尋ねるプロンプト（終了する・ログインを替える・写しで続ける、を選べる）
- Added: 「This session belongs to another account」のダイアログの "don't ask again" の選択肢と、ダイアログを切る `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1`（anthropics/claude-code#113656）
- Added: Code Mode で Remote Control・`/background`・`/fork`
- Added: Remote Control のセッションの実行中のコマンドの View live output
- Added: Anthropic に直接かゲートウェイ経由で接続し、置き換わるサーバー側の確認を得ないセッションで、auto モードの組み込みの安全の確認が終わることの警告（詳細はハイライト 1 参照）
- Added: 同じセッションで、auto モードの組み込みの安全の確認が終わった後に、ツールの入力を編集するフックで何が変わるかの警告
- Mods: Added: `$.model.complete` と `$.model.stream` の messages・tools と `from` のオプション。`from` はキャッシュした前置きから会話を続けます
- Self-hosted runner: Added: ホストの設定を写せないときの起動時の警告。次に更新する前に原因を直します
- [VSCode] Added: 新しい見た目の提案されたタスク。Claude が続きの作業を提案し、1 クリックで新しいセッションで始めます
- [VSCode] Added: 新しい見た目のチャットの Find（Ctrl+F、macOS は Cmd+F）
- [VSCode] Added: 新しい見た目で、頼んだときか話題がはっきり変わったときに、Claude が自分のセッションの名前を変える手段
- [VSCode] Added: 新しい見た目で、入力を求める MCP サーバーに答えるフォーム
- [VSCode] Added: 新しい見た目で、次・前のセッションへ切り替え、次・前の自分のプロンプトへ移るコマンド
- [Claude Code on the web] Added: クラウドと Remote Control のセッションのメニューの Copy session ID
- [Remote Control] Added: claude.ai/code の新しいセッションのフォルダーの選択。`claude remote-control` を走らせたフォルダーのサブフォルダーで始められます（Claude Code v2.1.334 以降が要る）

**機能改善**

- ローカルの `/code-review` が従う `REVIEW.md`（`code-review-local`・`code-review-customize`。詳細はハイライト 3 参照）
- VS Code の Web タブから Cloud タブへの名前の変更と、TLS を検査するプロキシの節の書き直し（`vs-code`・`voice-dictation`。詳細は大幅更新を参照）
- **CLI の computer use が macOS 14 以降を求めるようになった**（`computer-use`）。冒頭の注記が「CLI の computer use には macOS 14 以降と対話のセッションが要る」になり、「`computer-use` doesn't appear in `/mcp`」の確かめる項目も「macOS 14 以降である」になりました（「Linux と Windows の CLI では使えない」という文は外れています）。changelog の v2.1.339 の「macOS: Changed: computer use に macOS 14 以降を求める」にあたります。「Stop at any time」は、`Esc` でターンを止めて隠したアプリを戻し、Claude が作業を続けるならターミナルで `Ctrl+C` を押す、という書き方になり、ターンの最初と終わりの macOS の通知の説明は外れました。「Global escape」の項目からも、キーの押下が消費されるのでプロンプトインジェクションがダイアログを閉じるのに使えない、という説明が外れています — [日本語](https://code.claude.com/docs/ja/computer-use#stop-at-any-time) / [English](https://code.claude.com/docs/en/computer-use#stop-at-any-time)
- **Remote Control のセッションを再開する手順が場所ごとになった**（`remote-control` の「Resume sessions after stopping the server」）。`claude --remote-control` か `/remote-control` でつないだままにしたセッションは、始めた所で再開します。Desktop アプリか VS Code では、再開した後に Remote Control がオフなら `/remote-control` を実行して既存の claude.ai のセッションへつなぎ直します。ターミナルでは `claude --continue` か `claude --resume` を実行します。`claude remote-control` の起動時の保存した spawn mode の行の説明も、`Spawn mode` の行に `saved for this folder` がある、という書き方になりました — [日本語](https://code.claude.com/docs/ja/remote-control#resume-sessions-after-stopping-the-server) / [English](https://code.claude.com/docs/en/remote-control#resume-sessions-after-stopping-the-server)
- **Claude が下書きしたフィードバックの送り方が改められた**（`tools-reference` の「Review and edit a draft」「Send a draft」）。**Send transcript** を `yes` か `no` にする代わりに、会話を含めないなら **Send feedback, report only** を、**Send feedback with transcript** が出ていれば Claude Code が添えられるだけの会話を送るそれを選びます（v2.1.332 より前は **Send transcript** を `yes` から `no` に替える）。レポートにはドラフトのセッションの ID などのメタデータも含まれます — [日本語](https://code.claude.com/docs/ja/tools-reference#review-and-edit-a-draft) / [English](https://code.claude.com/docs/en/tools-reference#review-and-edit-a-draft)
- **チャネルのペアリングの手順がコマンドになった**（`channels` の「Security」）。Telegram と Discord でペアリングのコードを承認する 3 つ目の手順は、「求められたらコードを承認する」から「`/telegram:access pair <code>` か `/discord:access pair <code>` を実行する」になりました — [日本語](https://code.claude.com/docs/ja/channels#security) / [English](https://code.claude.com/docs/en/channels#security)
- **MCP のスキルの制限の名前が「Restrict to Always ask」になった**（`mcp` の「Restrict MCP skills for organizations」ほか）。コネクターの制限の **Restrict to Ask** が **Restrict to Always ask** になりました。`claude mcp get` がプラグインの stdio のサーバーで空の `Args:` の行を出す、という説明と、MCP のプロンプトの引数は空白で分けられるので各引数は 1 つのトークンになる、という説明は外れています（後者は changelog の v2.1.339 の、MCP のプロンプトのコマンドが引用符で囲んだ引数を分ける問題の修正にあたります） — [日本語](https://code.claude.com/docs/ja/mcp#restrict-mcp-skills-for-organizations) / [English](https://code.claude.com/docs/en/mcp#restrict-mcp-skills-for-organizations)
- **別のセッションからのメッセージの承認のダイアログを出せない所から VS Code が外れた**（`cross-session-messaging` の「Control inbound messages」）。「VS Code の拡張機能と Desktop アプリのセッションはダイアログを出せない」が「Desktop アプリは承認のダイアログを出せないので、保留したメッセージは `dialogExpiry` の期限まで待つ」になりました — [日本語](https://code.claude.com/docs/ja/cross-session-messaging#control-inbound-messages) / [English](https://code.claude.com/docs/en/cross-session-messaging#control-inbound-messages)
- **エラーの対処のいくつかが短くなった**（`errors`）。「The response above may be incomplete」の対話のセッションの対処は「`continue` と返信する」になり、「Could not update your spend limit」の理由のない失敗は `Could not update your spend limit` の汎用のメッセージになる、という書き方になりました（`Press Enter to retry.` の文は外れた）。「This session has no saved transcript」からはエージェントビューの行で出る表示の段落が外れています — [日本語](https://code.claude.com/docs/ja/errors#the-response-above-may-be-incomplete) / [English](https://code.claude.com/docs/en/errors#the-response-above-may-be-incomplete)
- **エージェントビューの再開の表示の説明が短くなった**（`agent-view`）。Windows でアタッチの直後に `←` を押すと `Ambiguous ←, press again to detach` と出る、という段落と、「スリープをまたいでセッションは保たれ、復帰するとスーパーバイザーがつなぎ直す」という文が外れました。止まったセッションを再開するには、行で `Enter` を押し、フッターが `resume this session` を持ちかけたらもう一度 `Enter` を押す、という書き方になり、保存した会話のないセッションでは `restart this session fresh` のヒントが出る、になりました — [日本語](https://code.claude.com/docs/ja/agent-view#sessions-show-as-failed-after-shutdown) / [English](https://code.claude.com/docs/en/agent-view#sessions-show-as-failed-after-shutdown)
- **クラウドのセッションのエージェントチームの説明が外れた**（`claude-code-on-the-web` の「Use subagents」）。h4 が「Use subagents and agent teams」から「Use subagents」になり、エージェントチームは既定でオフで `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` を環境変数に足すとオンにできる、という段落が外れました。`claude-projects` の比較の一覧でも、エージェントチームは「1 つのターミナルのセッションが、1 つのタスクのためにチームメイトのセッションを始めるもの」になり、「自分のマシンかクラウドのセッションの中で」という書き方は外れています — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#use-subagents) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#use-subagents)
- Changed: 使用上限に達したクラウドのセッションで拒まれる要求が繰り返される問題への 2.1.337 の修正を取り消した（Stop を押した後に Claude がまた始めることがあったため）
- Changed: すべてのプラットフォームのバイナリーを事前コンパイルにした。`BUN_INSPECT` とほとんどの `BUN_OPTIONS` のフラグを無視し、Linux と macOS ではスタックの上限が 540 KB 以上要ります
- Linux: Changed: 起動に要るもの。`vm.overcommit_memory=2`、7 GB 未満の一部の `ulimit -d` の値、キャッシュをオンにした Rosetta の下の x64 では起動に失敗することがあります
- Changed: 送っていないメッセージがある間、パーミッションのプロンプトと質問が待つように。答えるには、送るか、消すか、退避（Ctrl+S）します
- Changed: Remote Control が既定でオンになる前にターミナルで尋ねるように。管理者は引き続き MDM か `managed-settings.json` の `remoteControlAtStartup` でオンにできます
- Changed: `disableRemoteControl` の読み方。今オフになった所で Remote Control を戻すには、設定ファイルから `disableRemoteControl: true` を外します
- Changed: 安全の確認が走れないとき、auto モードが拒む代わりに尋ねる場合を増やした（操作について、サンドボックスのコマンドが届こうとする新しいホストについて）
- Changed: ローカルのマーケットプレイスのフォルダーから読み込んだプラグインの編集を、default と accept edits のモードで先に尋ねるように
- Changed: `/plugin install <name>@<marketplace>` を打つと、詳細の画面を開かずにすぐユーザーのスコープでインストールするように
- Changed: 開いているセッションが、尋ねたり `/reload-plugins` を待ったりせずに、新しくインストールしたプラグインを自分で読み込むように
- Changed: Code Mode がオフの所で Code Mode のセッションを再開すると、拒まずに、たいてい通常のツールへ移ったままにするように
- Changed: Bash のサンドボックスがオンで会社のプロキシの裏にあるときの HTTP フックの送り方。各フックのホストを `sandbox.network.allowedDomains` に並べます
- Changed: 起動時の組織の管理設定についての質問が "No, exit Claude Code" を選んだ状態で開くように
- macOS: Changed: computer use に macOS 14 以降を求め、Claude デスクトップアプリの拒否するアプリの一覧にあるアプリを拒むように（`computer-use` の要件の変更にあたる）
- Windows: Changed: `%TEMP%` が短い（8.3 形式の）名前のとき、Claude Code の一時パスを長い名前にした。短いパスを名指すフックとパーミッションのルールは、長いほうも名指します
- Mods: Changed: mod 自身のコードを JIT なしで走らせるように。重い計算は時間がかかります
- Self-hosted runner: Changed: （破壊的変更）`--trust-workspace false`。更新の前に、セッションに要る許可のルール・フォルダー（フルパス）・サンドボックスのホスト・モデルをホストの `settings.json` に置きます
- Self-hosted runner: Changed: （破壊的変更）Kubernetes の ConfigMap か Secret から読み取り専用でマウントした設定の読み方。更新の前に、その設定・ルール・フック・`env` を見直します
- Self-hosted runner: Changed: Kubernetes でマウントした設定。フックのスクリプトには `defaultMode: 0755` が要り、設定をセッションへリンクかコピーする手順は、ないファイルだけを足します
- Self-hosted runner: Changed: `--proxy-authorization-*` を使い Bash のサンドボックスがオンのときの HTTP フックの送り方。各フックのホストを `sandbox.network.allowedDomains` に並べます
- Self-hosted runner: Changed: ラッパーのスクリプトが渡す変数。固定の一覧には `SESSION_INGRESS_URL`・`CLAUDE_RUNNER_API_BASE_URL`・`CLAUDE_CODE_RUNNER_FORWARDER_ORIGIN` が要ります
- Removed: 作業ディレクトリーの外を最初に読む前に auto モードが 1 回だけ尋ねる質問。`permissions.blockReadsOutsideWorkingDirectories` は引き続きそうした読み取りを塞ぎます
- Removed: ターミナルの Claude の質問から、選択肢のプレビューと "Chat about this" の行
- [VSCode] Changed: 新しいインストールがパネルの新しい見た目で始まるように。戻すには設定で `claudeCode.newLook` をオフにします
- [VSCode] Changed: 新しい見た目でセッションを巻き戻すと、同じタブで続き、後のメッセージはアーカイブした写しに入るように
- [VSCode] Changed: 新しい見た目の上キーが、下書きを前のプロンプトで置き換えずに保つように
- [VSCode] Changed: Claude にフォーカスするショートカットがターミナルからも効くように。Windows では、ターミナルのプログラムは Alt+Y を受け取らなくなります
- [VSCode] Changed: レベルを付けない `/effort` が、Effort のスライダーのあるモデルの選択画面を開くように
- Improved: サブエージェントの起動。頼まれずにセッションより高いモデルを Claude が選ぶことが減ります
- Improved: メモリーの使用。特にホームフォルダーのような、とても多くのファイルがあるフォルダーで
- Improved: Claude の選択式の質問。どの選択肢でも打って自分の言葉で答えられ、Esc で打った内容をプロンプトへ移します
- Improved: Anthropic に直接つないで返答の途中で auto モードに切り替えたとき、残りの編集とコマンドで承認を求めるものが減ります
- Improved: Vertex と Foundry でサーバーのエラーが返答を切ったときの回復。`claude -p` とサブエージェントは再試行の間を待ち、再試行の上限まで再試行します
- [VSCode] Improved: 新しい見た目の @ のファイルの一覧。`@~/` や `@../` のようなパスでワークスペースの外のファイルを並べ、空白を含む名前も見つけます
- [VSCode] Improved: 新しい見た目のセッションの一覧。検索がメッセージのテキストも探し、メニューにセッションの Delete とグループの Archive Sessions が加わりました
- [VSCode] Improved: 起動。ほかの拡張機能が起動している間も、新しいか開き直したセッションのメッセージ欄が早く出ます
- [VSCode] Improved: Claude がファイルを編集してからコマンドを走らせるときの速さ。コマンドがエディターの問題の検出を待たないことが多くなります
- [Claude Code on the web] Improved: クラウドのセッションが GitHub のリポジトリーを clone できないときのエラー。シングルサインオン、IP の許可リスト、GitHub の接続がないことを原因として名指せます

**バグ修正**

- 作業を保存した直後の worktree、ワークフローが走っている worktree、セッションがそこで起動された worktree が削除される問題を修正
- CRLF と LF が混じるファイルで、Edit がすべての行末を書き換える問題を修正
- 接続が切れて Claude が返答を終えられないとき、途中まで表示された返答が消える問題を修正
- 間が空いた後かセッションの再開後の最初のメッセージが、ときに 2 回送られ、使用量に 2 回数えられる問題を修正
- 間が空いた後の `/btw` で、次のメッセージが会話全体の分をまた払う問題を修正。`subagentPromptCacheTtl` でなく `promptCacheTtl` に従います
- 繰り返しのスケジュールタスクが、再開か再起動の後に 1 回飛ばし、`*/11` と `*/55` 分のスケジュールで余分に走る問題を修正
- 暗号化した Linux のホームフォルダーで、プロジェクトのパスが長いと会話が保存されない問題を修正
- パーミッションのプロンプトで貼る・口述する・打つ日本語・中国語・韓国語のテキストが失われる問題を修正（メッセージに入るようになりました）
- パーミッションのプロンプト・MCP サーバーのフォーム・`claude setup-token` で Ctrl+C と Ctrl+D が何もしない問題を修正（2 回押すと取り消すか終了します）
- 開いた直後のキーとクリックを無視するメニュー・一覧・フォームのさらなる場合と、Windows のバックグラウンドのセッションでの同じ問題を修正
- 遅い接続が途中で切ると、複数行の貼り付けが 1 行ずつ送られる問題を修正
- コンパクションの後に開き直したフルスクリーンのセッションで、Page Up がメッセージを飛ばす問題を修正
- フルスクリーンで、ポインターが上にない一覧とパネルをマウスのホイールがスクロールする問題を修正
- Linux の VS Code と JetBrains のターミナルのフルスクリーンで、中クリックが 2 回貼る問題を修正
- コマンドの最初の数秒に押した Ctrl+B が、コマンドをバックグラウンドへ移さない問題を修正
- 使用上限の警告が、スマートフォンでは早すぎ、使用クレジットで賄えない Team と Enterprise のメンバーではターミナルに出ない問題を修正
- 数値の環境変数が単位を落とす問題を修正。`64k` は 64000 になり、`60s` のような期間は 60 と読まずに無視します
- `--settings=~/settings.json` や `--debug-file=~/debug.log` のような `=` で書く一部のフラグで `~` が展開されない問題を修正
- `/add-dir`・`/cd`・`/export` が、引用符で囲んだパスやドラッグしたパスを受け付けない問題を修正
- `CLAUDE.md` の Markdown のファイルのインポートが後ろにカンマかピリオドが続くと読み込まれず、`@agent-name` のメンションが後ろにピリオドが続くと無視される問題を修正
- `$EDITOR` か `$VISUAL` が引用符を含むと、macOS と Linux で外部のエディターが開かない問題を修正
- MCP のプロンプトのコマンドが引用符で囲んだ引数を分け、失敗した MCP のツールの結果の画像を Claude が見ない問題を修正
- Claude がページへの編集をほかのファイルと一緒に送ると、アーティファクトの更新が拒まれる問題を修正
- 指摘の 1 つのラベルが長すぎると、`/code-review` が指摘を受け付けずに "Invalid tool parameters" を示す問題を修正
- ターンがテキストなしで終わると、Stop のフックが `last_assistant_message` で前のターンの返答を受け取る問題を修正
- 同じコンピューターの別のセッションへ送ったメッセージが、そのセッションが読む前に終わって失われたことを Claude に伝えない問題を修正
- Remote Control がオンのとき、再起動・スリープ・使用上限の後のデスクトップアプリの自動の "continue" が、スマートフォンと claude.ai で自分のメッセージとして出る問題を修正
- クラウドのセッションで Stop all tasks を押した後に、Claude が自分で返答を始める問題を修正
- Remote Control: Changes と Create PR が、セッションの worktree を作ったブランチでなく既定のブランチを使う問題を修正
- Remote Control: 最後の答えをメッセージとして打つと、質問のカードで選んだ答えが失われる問題を修正
- Remote Control: claude.ai/code でセッションを追うとき、`/goal` で設定したゴールが出ない問題を修正
- Windows: クラウドドライブでオンラインのみのため読めなかった `.claude.json` が、既定の設定で置き換えられる問題を修正
- Windows: VS Code で worktree が拒まれる問題を修正。メインのチェックアウトの信頼・自動メモリー・MCP サーバーを使うので、worktree で足したサーバーは足し直す必要があります
- stdin が何もつながっていない名前付きパイプのとき、Windows で `claude --bg` がクラッシュする問題を修正。`-p` はそこで警告し、stream-json の入力はエラーで終了します
- Self-hosted runner: トークンを数分更新できないと走っているセッションが終わり、SHA-256 の git リポジトリーでセッションが始まらない問題を修正
- [VSCode] Claude が編集を求めている間にファイルに打つと、開いたファイルから Claude の編集が欠けるか次の保存で失われるほとんどの場合を修正
- [VSCode] VS Code のマージエディターが開いている間に Claude がファイルを読むと、マージの衝突の両側がファイルから失われる問題を修正
- [VSCode] ウィンドウの再読み込みでキューのメッセージを失う（送られないまま戻ります）、セッションを切り替えると書きかけの答えを失う、タブを閉じると Claude の未完の返答を失う問題を修正
- [VSCode] Claude Code が予期せず止まるとキューのメッセージを失い、フォルダーを信頼した後にメッセージが送られないまま残る問題を修正
- [VSCode] `UserPromptSubmit` のフックが走っている間に止めたメッセージが失われる問題を修正
- [VSCode] リモートの接続が切れたかクラッシュした後にウィンドウを再読み込みすると、チャットのタブが戻らない問題を修正（開き直すかを通知で尋ねます）
- [VSCode] ほかの拡張機能が同じコマンドの名前を使うと Claude Code が始まらないほとんどの場合を修正
- [VSCode] ウィンドウが走らせていた版を更新が消した後に、開いているチャットが失敗する問題を修正
- [VSCode] 1 つのパーミッションのプロンプトかダイアログのエラーで、再読み込みまでチャットのパネル全体が使えなくなる問題を修正
- [VSCode] モデルかモードを選ぶ・セッションの履歴を閉じる・新しいウィンドウで Claude のサイドバーを開いた後に、打ったテキストが失われるかエディターに入る問題を修正
- [VSCode] Claude の提案された編集が、打っているファイルからキーボードを奪うほとんどの場合を修正
- [VSCode] パーミッションのプロンプトが最初の 0.5 秒のクリックを無視し、Yes を選ぶか Esc を押すと打った言葉を失う問題を修正
- [VSCode] パーミッションの要求が、別のセッションの diff か計画の横に出る問題を修正
- [VSCode] 提案された diff で、1 つの変更を受け入れると同じテキストのほかの変更も受け入れ済みになり、新しい見た目ではタブを閉じると編集を断ったことになる問題を修正
- [VSCode] リモートのウィンドウ（SSH・WSL・dev containers）で、返答が完了してから出る問題を修正（Claude が書くにつれて出ます）
- [VSCode] リモートのウィンドウの `localhost` のリンクが、転送されたポートでなく自分のコンピューターのポートを開く問題を修正
- [VSCode] Claude が worktree へ移したセッションと、ほかのセッションからのメッセージしか受けていないセッションが、セッションの一覧から欠ける問題を修正
- [VSCode] 長いセッションで Rewind が最新のプロンプトしか並べず、Fork と Rewind がプロンプトの画像とファイルを落とす問題を修正
- [VSCode] クラウドのセッションに読み込み中の Cancel のボタンがなく、開いたときに答えを待つ質問が出ない問題を修正
- [VSCode] ウィンドウの再読み込みで Remote Control が終わり、オンの間は終わった返答が数秒作業中と出る問題を修正
- [VSCode] 返答のファイルのリンクが別のワークスペースのフォルダーの同名のファイルを開き、エージェントの worktree にあるファイルを移動か削除されたと言う問題を修正
- [VSCode] `/clear` の後も走り続けるバックグラウンドのエージェントが新しいチャットを手順で埋め、エージェントのマップから欠ける問題を修正
- [VSCode] スプレッドシートのセルが画像として貼られ、添付した `.jsonl`・`.tf` などのテキストのファイルが拒まれ、Windows の Excel から添付した CSV のファイルがアクセント付きの文字を失う問題を修正
- [VSCode] @ のファイルのメニューがほかのワークスペースのフォルダーのファイルを欠き、ripgrep がないとファイルとフォルダーを欠く問題を修正
- [VSCode] マイクをゆっくり押すと音声入力がすぐ止まり、Claude Code の起動中に止めると言葉を失う問題を修正
- [VSCode] Windows の統合ターミナルで、口述のツールと Shift+Insert が Claude Code に何も入れない問題を修正
- [VSCode] Bypass permissions に切り替えられないときに Shift+Tab が固まり、auto モードがオフにする許可のルールが Permission rules のダイアログから欠ける問題を修正
- [VSCode] 返答の長い数式と行列が打ったコードとして出て、番号付きの一覧が Claude の書いたのと違う番号で出る問題を修正
- [Claude Code on the web] Git の SHA-256 のオブジェクト形式を使うリポジトリーで、一部のクラウドのセッションが始まらない問題を修正
- [Claude Code on the web] 始めたブランチが削除されていると、一部のクラウドのセッションが開き直せない問題を修正（セッション自身のブランチが push 済みならそこで始めます）
- [Claude Code on the web] 新しいプルリクエストで起動したスケジュールタスクの一部の実行が、まだ GitHub からプルリクエストを取得できないと始まらない問題を修正（取得を再試行します）
- [Claude Code on the web] Anthropic がホストする環境を隠す組織で、スケジュールタスクのフォームが Add cloud environment を出し、新しい環境の保存が失敗する問題を修正
- [Claude Code on the web] 走っているほとんどのクラウドのセッションに、Claude が .github という名前のリポジトリーを足せない問題を修正
- [Claude Tag] Claude Tag Admin の権限を持つメンバーが Activity のページで "Couldn't load scheduled work" を受ける問題を修正（チャネルのスケジュールタスクを見る・止める・再開する・削除することができます）

**その他**

- **プラグインのインストールの成功のメッセージの説明が外れた**（`plugins/code-intelligence`・`plugins/troubleshooting`）。`plugins/code-intelligence` の「Install a code intelligence plugin」から「確認のメッセージが、プラグインが今使えるか `/reload-plugins` が要るかを言う」が外れ、`plugins/troubleshooting` からは `✓ Installed <plugin>.` と `Installed plugin: <plugin>@<marketplace>` の表示を示す 3 か所の文が外れました（changelog の v2.1.339 の、`/plugin install` がすぐインストールし、開いているセッションが自分で読み込む変更と同じ時期です）。「`claude plugin validate` reports errors」の表は、表がメッセージの一部を並べる、という前置きになりました
- **mod の説明の整理**（`plugins/mods/interface`・`plugins/mods/events`・`plugins/mods/admin`・`plugins/mods/overview`）。`plugins/mods/interface` からは「mod は Tab と矢印のキーを割り当てられないので、ゲームは `w`・`a`・`s`・`d` で操作する」という文が外れ、「Load a saved value again after `/clear`」は `classic.SessionStart` のフックで値を写し直す、という短い書き方になりました。`plugins/mods/events` と `plugins/mods/overview` のフックの説明からは「Claude Code が動く前にフックが走る」という書き方が外れ、組み込みのガードが `/plugin` に `cc-plugin-sec-default` として出る、という説明はデバッグログの名前の説明になっています（`plugins/mods/admin`・`plugins/mods/events`）
- **そのほかの言い回しの整理**: `how-claude-code-works`（「Models」に Claude のモデルの概要へのリンクが付き、Sonnet と Opus の使い分けと `/model` での切り替えの段落が「Model configuration」へのリンクになった）、`code-review`（Code Review の製品ページへのリンク）、`skills`（フォークしたスキルの結果を待つ場合が「VS Code の拡張機能のチャットのパネル、`-p` のフラグ、Agent SDK」になった）、`sub-agents`（`autoCompactWindow` に `200k` と書くと 200 と読まれる、という説明の削除）、`output-styles`（`outputStyle` の大文字・小文字の説明の言い換え。一致しない値は Default になる、という文の削除）、`sandboxing`・`settings-reference`（`mask` の説明から「実際の認証情報を持たない」の削除）、`settings`（管理設定はこのマシンのどこで Claude Code を動かしても当たる、という文の削除）、`interactive-mode`（見えない文字の通知の文言 `Removed 3 invisible characters · review your prompt · Enter to send`、スリープの後の使用上限の 2 行目の `Press enter to continue` の削除）、`voice-dictation`（フッターの文言 `text kept · enter to send`）、`worktrees`（同じ名前で再試行したときのエラーの書き方）、`permission-modes`（サンドボックスのコマンドのホストの判定の注記の言い換え）、`env-vars`（`CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS` の「v2.1.233 以降が要る」と `VERTEX_REGION_CLAUDE_FABLE_5_1` の「v2.1.257 で追加」の削除）、`hooks`（`prompt_id` の言い換え）などです

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-06.md](./archives/latest/2026-12-06.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-06.md](./archives/latest-detail/2026-12-06.md)

<!--
base_commit: 76352f4f058f5fd28fc45af8890c0d98fbf9c79b
head_commit: 5020be4c506843272cc46cfb5adc88dbf24ebb94
generated_at_full: 2026-12-08T15:05:42+09:00
-->
