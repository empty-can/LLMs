---
対象期間: 2026年12月14日 〜 2026年12月15日
作成日: 2026-12-15
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、Claude Desktop の SSH セッションの説明が 3 つの新しいページに分かれ、MCP サーバーのイベントの購読、計画をサイドバーに開く `/plan`、Claude との音声通話が載りました。changelog には v2.1.348（104 項目、うち breaking が 4 つ）が加わっています**。差分に現れたのは 88 ページ（changelog と新しい 3 ページを含む）で、50 行以上変わった既存のページは、changelog を除いて 6 つです。ほかに、self-hosted の runner を v2.1.345 以降に更新する前の確認と、auto モードの準備の手順も加わりました。

主要なものを以下に挙げます。

1. Claude Desktop の SSH セッションの説明が 3 つのページに分かれ、パソコンを閉じてもタスクが続くよう、リモートマシンに最大 30 日のサインインを渡せるようになったと載った（使えないプランや組織もある）
2. MCP サーバーのイベント（ビルドの終了など）を Claude が購読し、届いたら作業を始められるようになった（パブリックベータ。Pro・Max・Ultra、v2.1.345 以降）
3. `/plan` が、plan モードに入る代わりに計画をサイドバーに開くことがあるようになった（v2.1.346 以降のフルスクリーンモード。計画中も今の許可モードのまま）
4. Claude Desktop と claude.ai/code で、Claude と音声通話できるようになった（パブリックベータ。Pro・Max・Ultra・Team）
5. changelog に v2.1.348 が加わった（breaking な変更 4 つはどれも self-hosted の runner 向け。v2.1.347 で起きた不具合の修正が 5 つある）
```

## ハイライト

1. [**Claude Desktop の SSH セッションの説明が 3 つのページになった**](./latest-detail.md#1-claude-desktop-の-ssh-セッションの説明が-3-つのページになった):  
  `desktop` にあった SSH の説明が、使い方・トラブルシューティング・管理者向けの 3 ページに分かれ、書き直されました。リモートマシンの Claude Code に最大 30 日のサインインを渡せること、管理者がそれを切る方法が新しく載っています
2. [**MCP サーバーのイベントを購読できるようになった**](./latest-detail.md#2-mcp-サーバーのイベントを購読できるようになった):  
  ビルドの終了のようなイベントを Claude が購読し、届いたら作業を始めます。`CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1` を付けて起動する、パブリックベータの機能です（v2.1.345 以降）
3. [**/plan が計画をサイドバーに開くようになった**](./latest-detail.md#3-plan-が計画をサイドバーに開くようになった):  
  フルスクリーンモードの一部のセッションで、`/plan` が計画をサイドバーに出し、行ごとにコメントできます。plan モードには入らないので、計画中も今の許可モードで許される編集ができます（v2.1.346 以降）
4. [**Claude と音声通話できるようになった**](./latest-detail.md#4-claude-と音声通話できるようになった):  
  Claude Desktop のプロンプトの欄にある **Talk to Claude** のボタンで通話を始めます。Claude は声で答え、頼んだことをセッションに渡します。Enterprise プランでは使えません
5. [**changelog に v2.1.348 が加わった**](./latest-detail.md#5-changelog-に-v21348-が加わった):  
  v2.1.348（2026年12月15日）の 104 項目です。HTTP の MCP サーバーがツールを失うなど、前の版で起きた不具合の修正と、self-hosted の runner の breaking な変更 4 つが入っています

## 新規追加されたページ

- [**Claude Desktop での SSH セッション**](./latest-detail.md#1-claude-desktop-での-ssh-セッション) ([日本語](https://code.claude.com/docs/ja/desktop-ssh#connect-to-a-remote-machine-and-start-a-session) / [English](https://code.claude.com/docs/en/desktop-ssh#connect-to-a-remote-machine-and-start-a-session)):  
  `desktop-ssh`（207 行）。リモートマシンに要るもの、接続してセッションを始める 7 つの手順、プラグインや MCP サーバーの扱い、タスクを走らせたまま離れる方法をまとめています
- [**Claude Desktop の SSH セッションのトラブルシューティング**](./latest-detail.md#2-claude-desktop-の-ssh-セッションのトラブルシューティング) ([日本語](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#find-your-message) / [English](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#find-your-message)):  
  `desktop-ssh-troubleshooting`（415 行）。Desktop に出たメッセージから対処を探すページです。接続の失敗、止まったセッション、ホストキー、プロキシと証明書、MCP サーバーのサインインを扱います
- [**組織の SSH セッションを管理する**](./latest-detail.md#3-組織の-ssh-セッションを管理する) ([日本語](https://code.claude.com/docs/ja/desktop-ssh-admin#where-the-settings-go) / [English](https://code.claude.com/docs/en/desktop-ssh-admin#where-the-settings-go)):  
  `desktop-ssh-admin`（541 行）。接続できるホストの絞り方、チームへの接続の配り方、Desktop がリモートマシンに置くもの、退職者のサインインの切り方、フックの守り方をまとめています

## 大幅に更新されたページ

- [**デスクトップアプリ**](./latest-detail.md#1-desktop-から-ssh-の説明が外れた) ([日本語](https://code.claude.com/docs/ja/desktop#ssh-sessions) / [English](https://code.claude.com/docs/en/desktop#ssh-sessions)):  
  `desktop` の 1,414 行（追加 38・削除 1,376）。SSH の説明が新しい 3 ページに移り、音声通話の節が加わりました
- [**MCP を使用して Claude Code をツールに接続する**](./latest-detail.md#2-mcp-にイベントの節ができタスクの説明が短くなった) ([日本語](https://code.claude.com/docs/ja/mcp#exit-clear-or-resume-while-an-mcp-task-runs) / [English](https://code.claude.com/docs/en/mcp#exit-clear-or-resume-while-an-mcp-task-runs)):  
  `mcp` の 135 行（追加 88・削除 47）。イベントの節ができ、MCP タスクの説明が整理されました。MCP サーバーのスキルは、クラウドのセッションでも使え、1 つ 16 MiB までになりました
- [**ツールリファレンス**](./latest-detail.md#3-tools-reference-の表から承認の要否の列がなくなった) ([日本語](https://code.claude.com/docs/ja/tools-reference) / [English](https://code.claude.com/docs/en/tools-reference)):  
  `tools-reference` の 129 行（追加 62・削除 67）。ツールの一覧の表から「Permission required」の列がなくなり、`McpEvents` が加わりました
- [**すべての設定**](./latest-detail.md#4-settings-reference-に-allownestedmodelaccessunderforcelogin-が加わった) ([日本語](https://code.claude.com/docs/ja/settings-reference#allownestedmodelaccessunderforcelogin) / [English](https://code.claude.com/docs/en/settings-reference#allownestedmodelaccessunderforcelogin)):  
  `settings-reference` の 126 行（追加 75・削除 51）。`allowNestedModelAccessUnderForceLogin` が加わり、`sshHostCommands` の項目の説明が増えました
- [**エラーリファレンス**](./latest-detail.md#5-errors-の早見表に-26-のメッセージが加わった) ([日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)):  
  `errors` の 69 行（追加 49・削除 20）。早見表に 26 のメッセージが加わり、SSH のエラーの行が新しいページの案内に変わりました
- [**コストを効果的に管理する**](./latest-detail.md#6-costs-の-team-と-enterprise-の説明が書き直された) ([日本語](https://code.claude.com/docs/ja/costs#claude-for-teams-and-enterprise) / [English](https://code.claude.com/docs/en/costs#claude-for-teams-and-enterprise)):  
  `costs` の 54 行（追加 26・削除 28）。Team と Enterprise の費用の管理が書き直され、Console で人ごとの使用量を見る方法が載りました

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `a66ae08` の 1 回です。内容が変わったのは **88 ページ**（changelog と新しい 3 ページを含む）です。以下は、新しい 3 ページと大幅更新の 6 ページを除くページの変更と、changelog に加わった **v2.1.348（2026年12月15日、104 項目。Added 10・Changed 15・Improvements 7・Bug fixes 72）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- MCP サーバーのイベントの購読（`env-vars`・`feature-availability`・`channels`・`code-mode`。詳細はハイライト 2 参照）
- 計画をサイドバーに開く `/plan`（`permission-modes`・`plugins/mods/overview`・`hooks`・`commands`・`interactive-mode`。詳細はハイライト 3 参照）
- **`/buddy` がコマンドの一覧に載った**（`commands`）。UTC の 12 月 15 日から 1 月 3 日まで、メッセージの欄の横にいる仮想のペットを孵すか選べます。Pro・Max・Ultra プランが要り、ターミナルでは v2.1.347 以降とフルスクリーンモードが要ります — [日本語](https://code.claude.com/docs/ja/commands#all-commands) / [English](https://code.claude.com/docs/en/commands#all-commands)
- **環境変数が 8 つ加わった**（`env-vars`）。`CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS`（ハイライト 2）、`CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP`（大幅更新の `errors`）のほか、Ghostty と Kitty のフルスクリーンで画像の縮小表示を切り替える `CLAUDE_CODE_IMAGE_THUMBNAILS`、1 つの返答のツールの呼び出しが同時に走る数を絞る `CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY`、書き直された描画と切り替える `CLAUDE_CODE_NEW_RENDERER`・`CLAUDE_CODE_NEW_PAINTER`・`CLAUDE_CODE_NEW_VIRTUAL_LIST`、Claude apps gateway が外へつなぐときの TLS の鍵交換を決める `CLAUDE_GATEWAY_KEY_EXCHANGES` です — [日本語](https://code.claude.com/docs/ja/env-vars#variables) / [English](https://code.claude.com/docs/en/env-vars#variables)
- **self-hosted の runner を更新する前の確認の節ができた**（`self-hosted-environments-deploy` の h2「Prepare your runners for a Claude Code update」）。v2.1.345 以降に上げる前に、試験用の環境で 1 台を更新し、commit・push・再開ができるかを見ます。会社のルート証明書、保存していない作業、Bedrock や Google Cloud の設定、ツールの呼び出しを止めるフック、ラッパーのスクリプトについて、先に直すことが挙げられています — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#check-setup-before-update) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#check-setup-before-update)
- **self-hosted の runner を auto モードに備える手順ができた**（`self-hosted-environments-deploy` の h3「Update runners for auto mode」）。auto モードの確認が Claude Code からサーバーへ移りつつあるためです。v2.1.345 以降に更新し、`CLAUDE_CODE_AUTO_MODE_SERVER=0` などの確認を切る設定を外し、リポジトリーにある接続の設定を runner に写します — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#update-runners-for-auto-mode) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#update-runners-for-auto-mode)
- **runner の入れ子のモデルアクセスのフラグが載った**（`self-hosted-environments-reference`）。`--nested-model-access` は、セッションの中のコマンドが `claude -p` を走らせ、セッションの持ち主としてモデルを呼べるようにします（v2.1.327 以降。既定はオフ）。呼べるモデルの `--nested-model-allow` が必須で、回数の上限の `--nested-model-call-budget` は既定で 200 です。`--trust-workspace` の `false` が無視するものに、リポジトリーのフック・`model`・アクセスを与える `sandbox.*` のキーが加わりました — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-reference#runner-cli-flags) / [English](https://code.claude.com/docs/en/self-hosted-environments-reference#runner-cli-flags)
- **runner とオーケストレーターのメトリクスが増えた**（`self-hosted-environments-reference`）。使えるメモリー、環境のシークレットの期限、セッションが列で待った秒数、`spawn-runner` フックの枠の使用数などです。`GET /healthz` には `connected` と `last_error` が加わりました（v2.1.347 以降） — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-reference#prometheus-metrics) / [English](https://code.claude.com/docs/en/self-hosted-environments-reference#prometheus-metrics)
- **Kubernetes の ConfigMap か Secret でセッションに設定を渡せるようになった**（`self-hosted-environments-configuration`）。Linux で、runner のホストの設定ディレクトリー（既定は `~/.claude`）に読み取り専用でマウントします（v2.1.339 以降）。すでにマウントしているものは、更新すると中の設定・ルール・フック・`env` が効き始めるので、先に見直すよう警告があります — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-configuration#seed-from-a-kubernetes-configmap-or-secret) / [English](https://code.claude.com/docs/en/self-hosted-environments-configuration#seed-from-a-kubernetes-configmap-or-secret)
- **Trusted Devices に、端末に結び付いたサインインの説明が加わった**（`remote-control` の h3「Device-bound sign-ins」）。Chrome などが、パソコンに置いた鍵にサインインを結び付けていて、claude.ai がそれを受け入れると、サインインから 18 時間を過ぎても本人確認なしで使えることがあります。裏で登録されたブラウザーは **Trusted devices** の一覧に出ないことがあり、止めるには **Where you're logged in** の一覧からログアウトします。失くした端末の止め方は別の h4 になりました — [日本語](https://code.claude.com/docs/ja/remote-control#device-bound-sign-ins) / [English](https://code.claude.com/docs/en/remote-control#device-bound-sign-ins)
- **iOS シミュレーターの割り当てと終了の条件が変わった**（`desktop-ios-simulator`）。プロンプトで名前を挙げなければ、ほかのセッションが使っていないシミュレーターを選びます（Claude Desktop v18.35363.0 以降）。すべて使用中なら、Mac のメモリー 8 GB につき約 1 台を目安に、新しく起動するか先に尋ねるかを決めます。約 60 分使わないと終了します（v19.9903.0 以降） — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#when-every-running-simulator-is-in-use) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#when-every-running-simulator-is-in-use)
- **`UserPromptSubmit` フックの入力に `attachments` が加わった**（`hooks`・`agent-sdk/typescript`）。プロンプトと一緒に送った画像とドキュメントの配列です（v2.1.348 以降）。`@` などでパスを挙げたファイルは入りません。VS Code の拡張機能では、`prompt` のコマンドの前に、開いているファイルのパスか選んだテキストが入ることがあるとも載りました — [日本語](https://code.claude.com/docs/ja/hooks#userpromptsubmit-input) / [English](https://code.claude.com/docs/en/hooks#userpromptsubmit-input)
- **Python の Agent SDK で、auto モードの確認が使えないときに自分のアプリに尋ねさせられるようになった**（`agent-sdk/python`）。`ask_when_auto_mode_cannot_check` と、そのことをアプリに伝える `auto_mode_unchecked` です（Python Agent SDK 0.2.194 以降）。許した呼び出しは確認なしで走るので、人が答える場合だけ使います。`agent-sdk/typescript` の同じオプションの説明も書き直されました — [日本語](https://code.claude.com/docs/ja/agent-sdk/python#claudeagentoptions) / [English](https://code.claude.com/docs/en/agent-sdk/python#claudeagentoptions)
- **フルスクリーンモードでキーボードからリンクを開けるようになった**（`keybindings`・`fullscreen`）。空のプロンプトで `Shift+Left` を押すと会話の中にカーソルが出て、`Ctrl+]` でその下のリンクを開きます（v2.1.348 以降）。マウスでは、始まりをクリックし、`Shift` を押しながら終わりをクリックして選べます — [日本語](https://code.claude.com/docs/ja/keybindings#scroll-actions) / [English](https://code.claude.com/docs/en/keybindings#scroll-actions)
- **`api_retry` のイベントに `usage_limit` が加わった**（`headless`）。`CLAUDE_CODE_RETRY_WATCHDOG` を設定し、使用量の上限が戻るのを待っている間だけ付き、戻る時刻が入ります（v2.1.348 以降） — [日本語](https://code.claude.com/docs/ja/headless#handle-api-retries) / [English](https://code.claude.com/docs/en/headless#handle-api-retries)
- Added: `UserPromptSubmit` フックの入力の `attachments`。プロンプトと一緒に送った画像とドキュメントで、画像にはファイルのパスが付きます
- Added: フルスクリーンモードでテキストを選び、リンクを開くキー。空のプロンプトで `Shift+Left` を押すと選び始めるためのカーソルが出て、`Ctrl+]` でその下のリンクを開きます
- Added: `CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP`。設定しておくと、`claude -p` は終了せずに、壊れた `~/.claude.json` をいちばん新しい正常なバックアップから戻します
- Added: 管理設定のフックが、走れなかったか、時間切れになったか、正しくない JSON を返したのに `claude -p` が続けるときの、標準エラーへの警告（Windows では、ターミナルでのテキスト出力のときだけ）
- Added: スクリーンリーダーモードの許可のプロンプトのメモ欄。選択肢を選んでから Tab を押します
- Windows: Added: Git Bash のコマンドに直接書いた、ホームフォルダーの `rm` を拒む確認。スクリプト・`bash -c`・PowerShell の中のものは対象外です
- Self-hosted runner: Added: `spawn-runner` フックの枠がすべて埋まっていることと、Anthropic に報告できなかった失敗を示す、オーケストレーターのメトリクス
- [VSCode] Added: auto モードか bypass permissions モードで Claude が Bash のコマンドで変えたファイルの、Review Session Changes への表示（Git リポジトリーだけ）
- [Claude Code on the web] Added: 一部のクラウドと Remote Control のセッションの Copy conversation ボタン。長い会話を写すと一部のメッセージが抜ける場合に出ます
- [Claude Code on the web] Added: 一部のクラウドのセッションの `/memory`。そのセッションが読み込んだ `CLAUDE.md` を表示します

**機能改善**

- **統合 HIPAA 設定を適用した後の GitHub の扱いが詳しくなった**（`hipaa-setup`）。組み込みの連携がオフになっても、適用の前に開発者がつないだアカウントなら、クラウドのセッションとスケジュールタスクは clone と fetch を続けられます。Claude の GitHub App に権限があれば、組織がつないだ GitHub アカウントの非公開リポジトリーに push もできます。残っているネットワークの許可を見直す手順が独立し、クラウドの機能をオンにする手順は 10 から 11 になりました — [日本語](https://code.claude.com/docs/ja/hipaa-setup#what-applying-the-unified-configuration-changes) / [English](https://code.claude.com/docs/en/hipaa-setup#what-applying-the-unified-configuration-changes)
- **対象を指定しない `/code-review` の比べる相手が変わった**（`code-review-local`）。これまでの説明ではブランチの upstream でしたが、`origin` の既定のブランチと比べる、と改められました。Graphite か git-town で積み重ねたブランチでは、親のブランチと比べます（v2.1.347 以降）。未コミットの変更は、追跡しているファイルのものが対象です — [English](https://code.claude.com/docs/en/code-review-local#choose-what-to-review)
- **`CLAUDE_CONFIG_DIR` を設定したときの指示の置き場所が載った**（`memory`・`agent-sdk/hosting`）。個人の指示はそのフォルダーの `CLAUDE.md` に、ルールはその `rules/` に置きます。v2.1.347 以降は `~/.claude` の指示が読み込まれなくなることがあるので、残すには `@~/.claude/CLAUDE.md` を足します。Windows では、取り込みのパスをスラッシュで書かないと読み込まれないとも載りました — [日本語](https://code.claude.com/docs/ja/memory#user-level-rules) / [English](https://code.claude.com/docs/en/memory#user-level-rules)
- **macOS のセキュリティソフトで Claude Code を許す方法が載った**（`setup` の h4「Allowlist Claude Code in macOS endpoint security software」）。更新の後もルールが当たり続けるよう、Team ID の `Q6L2SF6YDW` と署名の識別子 `com.anthropic.claude-code` で許します — [日本語](https://code.claude.com/docs/ja/setup#allowlist-claude-code-in-macos-endpoint-security-software) / [English](https://code.claude.com/docs/en/setup#allowlist-claude-code-in-macos-endpoint-security-software)
- **イベントとスパンの突き合わせ方が載った**（`monitoring-usage` の h4「Span IDs on events」・`agent-sdk/observability`）。`tool_decision` と `tool_result` は `tool_use_id` で `claude_code.tool` のスパンに結び付けます。サブエージェントのスパンは、`claude_code.tool` ではなく `claude_code.tool.execution` の下に入ると改められました。API キーやクラウドプロバイダーのセッションに利用者の情報を付ける例も、シェルの `export` から管理設定の JSON に替わっています — [日本語](https://code.claude.com/docs/ja/monitoring-usage#span-ids-on-events) / [English](https://code.claude.com/docs/en/monitoring-usage#span-ids-on-events)
- **VS Code で自分の `claude` を使う方法が載った**（`vs-code-settings` の h4「Run your own Claude Code binary」）。`claudeProcessWrapper` に v2.1.339 以降のバイナリーを設定します。それより古いものは同梱のバイナリーのパスをプロンプトとして読むので、最初の引数を捨てるスクリプトを挟みます — [日本語](https://code.claude.com/docs/ja/vs-code-settings#run-your-own-claude-code-binary) / [English](https://code.claude.com/docs/en/vs-code-settings#run-your-own-claude-code-binary)
- **アーティファクトの上限が 23 MiB になった**（`artifacts`）。16 MiB を超えるページには v2.1.348 以降が要ります — [日本語](https://code.claude.com/docs/ja/artifacts#page-constraints) / [English](https://code.claude.com/docs/en/artifacts#page-constraints)
- **Claude apps gateway が次の接続先に切り替えない応答が増えた**（`claude-apps-gateway-config`）。ユーザープロファイルの ID を付けた要求に Amazon Bedrock が返した 403 は、ゲートウェイの AWS の認証情報か IAM の権限が理由でなければ、切り替えません（ゲートウェイ v2.1.348 以降） — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-config#upstreams) / [English](https://code.claude.com/docs/en/claude-apps-gateway-config#upstreams)
- **Agent SDK のパッチリリースにも breaking な変更が入りうると書かれた**（`agent-sdk/hosting`）。これまでは semver に従うのでパッチは続けて取り込むよう勧めていましたが、更新のたびに changelog を見るよう改められました — [日本語](https://code.claude.com/docs/ja/agent-sdk/hosting#runtime-dependencies) / [English](https://code.claude.com/docs/en/agent-sdk/hosting#runtime-dependencies)
- **ゲートウェイの後ろの auto モードの調べ方が詳しくなった**（`llm-gateway-protocol`）。試すのに要る版が v2.1.319 から v2.1.345 に上がりました。この試験はストリーミングの応答だけを見るので、そうでない応答も自分で確かめます。`/status` に **Proxy** の行があれば、その中継も疑います — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#debug-auto-mode-checks) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#debug-auto-mode-checks)
- **Google Cloud で GitHub Actions を使うときの権限が狭まった**（`github-actions-cloud-providers`）。`roles/aiplatform.user` の代わりに、`aiplatform.endpoints.predict` だけを持つカスタムロールを使います。Claude Code 専用のプロジェクトを使うことと、有効にする API の一覧も改められました — [日本語](https://code.claude.com/docs/ja/github-actions-cloud-providers#set-up-the-integration) / [English](https://code.claude.com/docs/en/github-actions-cloud-providers#set-up-the-integration)
- **マーケットプレイスから外したプラグインが残る場合が載った**（`plugins/host-marketplace`・`plugins/marketplace-reference`）。v2.1.348 以降、`github` か `git` のソースに `.claude-plugin/marketplace.json` 以外の `path` を書いているユーザーでは、`forceRemoveDeletedPlugins` を使っても入ったままです — [日本語](https://code.claude.com/docs/ja/plugins/host-marketplace#uninstall-removed-plugins-from-users%E2%80%99-machines) / [English](https://code.claude.com/docs/en/plugins/host-marketplace#uninstall-removed-plugins-from-users%E2%80%99-machines)
- **ひとりでにオフになったスケジュールタスクが消えることがあると載った**（`routines`）。1 回だけの実行の後などにオフになり、30 日オフのままだと、自動で削除されることがあります — [日本語](https://code.claude.com/docs/ja/routines#edit-and-control-scheduled-tasks) / [English](https://code.claude.com/docs/en/routines#edit-and-control-scheduled-tasks)
- **`/tags` が Enterprise プランのベータになった**（`commands`）。使えるかは組織のデータとコンプライアンスの設定によります。`/code-review` の書式に `--include-nits` と `--include-pre-existing` も加わりました — [日本語](https://code.claude.com/docs/ja/commands#all-commands) / [English](https://code.claude.com/docs/en/commands#all-commands)
- **effort を送らないようにするときの、もう 1 つの上限が載った**（`model-config`）。`maxEffortLevel` のほかに、組織がロールごとに決めた上限があれば、管理者に `high` 以上へ上げてもらいます — [日本語](https://code.claude.com/docs/ja/model-config#send-no-effort-level) / [English](https://code.claude.com/docs/en/model-config#send-no-effort-level)
- **claude.ai から同期したスキルの説明が短くなった**（`skills`）。名前がほかのコマンドと重なるときは、`/anthropic-skills:pdf` のような完全な名前で実行します。同期を確かめる間隔や、過去の版での表示の違いの説明は外れました — [日本語](https://code.claude.com/docs/ja/skills#when-a-synced-skill-name-matches-another-command) / [English](https://code.claude.com/docs/en/skills#when-a-synced-skill-name-matches-another-command)
- **worktree の外で再開されたときの、`claude -p` と Agent SDK の扱いが整理された**（`worktrees`）。標準エラーに `Notice:` が出れば分離なしで続き、`Error:` が出れば再開を断って止まります — [日本語](https://code.claude.com/docs/ja/worktrees#the-session-resumes-outside-its-worktree) / [English](https://code.claude.com/docs/en/worktrees#the-session-resumes-outside-its-worktree)
- **プラグインを外すときに `--prune` を付けられると載った**（`plugins/security`）。ほかのプラグインが使わない、自動で入った依存のプラグインも消します — [日本語](https://code.claude.com/docs/ja/plugins/security#remove-a-plugin-you-no-longer-trust) / [English](https://code.claude.com/docs/en/plugins/security#remove-a-plugin-you-no-longer-trust)
- **テレメトリーの送り先の説明が広がった**（`network-config`）。`http-intake.logs.us5.datadoghq.com` には、Anthropic の API を直接使うときだけでなく、`ANTHROPIC_BASE_URL` の LLM ゲートウェイを使うときにも送ります — [日本語](https://code.claude.com/docs/ja/network-config#network-access-requirements) / [English](https://code.claude.com/docs/en/network-config#network-access-requirements)
- Changed: ターミナルとクラウドの `/code-review`。Opus 5.5 と Fable で effort が max 未満なら、見逃したバグを探し、軽微な指摘を隠します。`--include-nits` か `--include-pre-existing` で表示します
- Changed: 自動メモリー。`MEMORY.md` を、そのとおりに従うべき指示としては Claude に渡さなくなりました。厳しいルールは `CLAUDE.md` に書きます
- Changed: VS Code と `claude -p`。Claude のプランで始めたチャットが Console の API キーで続く前に止まります。続けるには、VS Code では `/fork`、`claude -p` では `--fork-session` か `--allow-account-switch` を使います
- Changed: Claude にサインインしているときの、OpenTelemetry の費用・トークン・API の要求のデータ。サードパーティのプラグインとそのスキルの名前が入ります。入れないようにするには `OTEL_LOG_TOOL_DETAILS=0` を設定します
- Changed: `.credentials.json` をマウントしたコンテナでのサインアウト。ホストもサインアウトし、ホストに保存したプラグインのシークレットも消えます
- Changed: `claude -p` とパイプで渡す実行。スキルとコマンドの `!` のシェルの行のうち、パイプで渡した引数（ただの 1 語を超えるもの）を使うものは、その場では走らず Claude に任されます。信頼する引数はプロンプトで渡します
- Changed: サンドボックス・クラウド・Remote Control のセッションの差分の表示。リポジトリー自身の git のフィルターが変えるファイル（`nbstripout` を使うノートブックなど）は、中身を出しません
- Changed: Artifact ツール。23 MiB までのページとファイルを公開できます。これまではページとテキストファイルが 16 MiB、ほかが 15 MiB まででした
- Changed: mod の `ui.offer`。プロンプトの提案を作る前にも発火し、mod が断れるようになりました。トーストだけを受け取るには `place: "toast"` に絞ります
- Self-hosted runner: Changed: （breaking）`--nested-model-access`。2.1.346 と同じ動きになり、サーバー管理の設定か Anthropic が管理する git の下では、入れ子のモデルアクセスは開きません
- Self-hosted runner: Changed: （breaking）ワークスペースを信頼していないときの git の読み取り。クローンのフィルターのほとんどを飛ばします（ふつうの Git LFS は除きます）。差分が失敗するか、実際にはない編集が出ることがあります。部分クローンでは全体の fetch が要ることがあります
- Self-hosted runner: Changed: （breaking）同じ読み取り。`.git/index` か `.git/objects` の中身がシンボリックリンクなら失敗し、`git ls-remote`、`timeout` のような前置きの後、Windows では先に尋ねます
- Self-hosted runner: Changed: （breaking）同じ読み取りが自前の `git` のラッパーに求めるもの。`--exec-path`・`rev-parse`・`config` を許し、`PATH` と `GIT_*` の変数を渡す必要があります
- [VSCode] Changed: サインアウト。開いているチャットの Remote Control もオフになります。サインインした後、`/remote-control` でオンに戻せます
- [VSCode] Changed: 新しい見た目。自分のメッセージは右側の吹き出しになり、選んだコード・ターミナルの出力・ブラウザーのタブはその中のチップになります
- Improved: 灰色の文字と、明るいテーマの色付きの語のコントラスト
- Improved: auto モードがコマンドを止めた後のプロンプト。パイプや `&&` を含むコマンドも、1 回だけでなくセッションの間ずっと許せます
- Improved: `claude -p` と `dontAsk` モード。許可のルールがプログラムを許していて、`xargs` 経由だけが通らないとき、Claude は諦めずにそのプログラムを直接走らせます
- Improved: プラグインのスキルが多いセッションの起動の速さ。遅いディスクでいちばん効きます
- Improved: デスクトップと Web の、Remote Control とクラウドのセッション。ブランチがベースからどれだけ遅れているかと、プルリクエストに取り込む新しいコミットがあることを示します
- Windows: Improved: Git Bash の起動に 10 秒以上かかる一部の遅いパソコンでの、Bash のコマンドの速さ。そこでは、パスフレーズ付きの鍵で `ssh` を使うのに SSH エージェントが要るようになりました
- [Claude Code on the web] Improved: self-hosted の環境の管理者向けの詳細。runner がつながっていないまま列で待つセッションと、開始に失敗してやり直しを待つセッションを示します

**バグ修正**

- 一部の HTTP の MCP サーバーが、短いネットワークの切断の後にツールを失う問題を修正（2.1.347 で起きた不具合）
- 新しいベータのヘッダーを、その名前を挙げた 403 で拒むゲートウェイかクラウドのプロキシの後ろで、新しいモデルへのメッセージがすべて失敗する問題を修正（2.1.347 で起きた不具合）
- 自分が止めたバックグラウンドのコマンド・エージェント・モニター・MCP の呼び出しを、アプリの再起動かセッションの開き直しの後に Claude が始め直す問題を修正
- 使用量の上限に届いている間、バックグラウンドのコマンド・スケジュールタスク・チームメイトなどの知らせで Claude が起きるたびに、上限のメッセージが繰り返される問題を修正
- `/compact` か `!` のコマンドの間に打ったメッセージが、1 つずつ別のターンとして送られる問題を修正
- 覚えるよう頼んだパスワードやコードを、Claude が自動メモリーから消す問題を修正（2.1.341 から 2.1.346 で始めた会話）
- ターミナル・VS Code・Claude Desktop の Code タブで承認したばかりの計画の手順を、auto モードが止める問題を修正
- `PreToolUse` か `PermissionRequest` のフックに出てくるというだけで、`package.json` のようなよくあるファイルへの Claude の最初の編集を auto モードが拒む問題を修正（2.1.346 で起きた不具合）
- 何も消さない一部の Bash のコマンドを、auto モードが危険な削除として拒む問題を修正
- バックグラウンドのサブエージェントが終わってから続けるよう言われると、Claude がいつまでも待つ問題を修正
- ゲートウェイの後ろの auto モードで、セッションの後のほうでゲートウェイが理由のわからない 400 か 422 で拒むと、同じメッセージを最大 13 回送る問題を修正（2.1.347 で起きた不具合）
- サブエージェントが報告すると、時間のかかる commit か push がバックグラウンドに移される問題を修正（失敗した commit フックが、Claude の次の編集を消すことがありました）
- ゲートウェイの後ろの Claude 以外のモデルが前の思考を求める場合に、auto モードの外で再開したセッションがメッセージのたびに 400 で失敗する問題を修正（2.1.347 で起きた不具合）
- 圧縮の直後に再開したセッションが前のファイルのバックアップを上書きし、コードの巻き戻しで違うテキストに戻る問題を修正
- クラウドと `claude remote-control` のセッションの巻き戻しを修正。`/compact` より前への巻き戻しがセッションの再起動で元に戻ることと、サーバーが保存していないのに済んだと伝えることがありました
- ファイルを読んでいる途中で止めると、Claude がそのファイルを上書きできてしまう問題を修正（見ていないノートブックと、古いモデルでは任意のファイル）
- トークンを更新している途中の `gh` の呼び出しを Claude Code が止め、GitHub CLI（`gh` 2.103 以降）からサインアウトさせる問題を修正。Linux で `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` を使うなら、`gh` も 2.104 以降に更新します
- セッションの名前の変更か自動の題名が前の名前に戻ることがある問題と、バックグラウンドのセッションの名前が最初のターンの後に変わる問題を修正
- 遅い接続か混み合ったコンテナのフルスクリーンモードで、マウスの動きが Claude を中断するか、`35;61;29M` のような文字をプロンプトに打ち込む問題を修正
- フルスクリーンモードの外で、ストリーミング中に列の幅が変わると、縦に長い表の文字がスクロールバックで欠けるか重なる問題を修正
- 元に戻す操作（`Ctrl+_`）が、貼り付け・補完・履歴の選択と一緒に打ったテキストまで消す問題と、ダイアログの後に何もしない問題を修正。送ったことのあるプロンプトを呼び出して置き換わった下書きも戻せるようになりました
- `↑` を押した後にダイアログか `Ctrl+O` を開くと、書きかけのプロンプトが失われる問題と、`↑` が止めたプロンプトを画像なしで戻す問題を修正
- しまっておいた `!` か `/` のコマンドがひとりでにプロンプトに戻り、次に打った行と一緒に走る問題を修正。`Ctrl+S` を押すまで待つようになりました
- 貼った画像の後で改行すると、プロンプトに余分な空白が入る問題を修正（anthropics/claude-code#91929）
- プラグインのマーケットプレイスの更新が、そのフォルダーにある push していない自分の変更を消す問題を修正。しばらくの間 `~/.claude/plugins/.trash` に残るようになりました
- プラグインの自動更新が、動いているプラグインを、npm のパッケージを入れられなかったものに置き換える問題を修正
- macOS で、Apple の git が HTTPS のログインをキーチェーンに置いていると、非公開リポジトリーの `git-subdir` のプラグインを入れられない問題を修正
- `~/.claude` のカスタムエージェント・コマンド・出力スタイルが、読み込み直しに 3 秒より長くかかると、走っているセッションから消える問題を修正
- `/branch` の後か、セッションを別のアカウントに写した後に、Claude が前のサブエージェントにメッセージを送ると「No transcript found for agent ID」になる問題を修正
- 一部のワークフローが「parallel() expects an array of functions, not promises」のエラーですぐに失敗する問題を修正
- `/cd` の後、サブエージェントが新しいフォルダーの `CLAUDE.md` を受け取らない問題と、そのフォルダーの `CLAUDE.md`・`AGENTS.md`・ルールで `InstructionsLoaded` フックが発火しない問題を修正
- `.bash_profile` のようなシェルの起動ファイルがフォルダーを移ると、Bash のコマンドが違うフォルダーで走ることがある問題を修正
- macOS と Linux で、サンドボックスの中のコマンドの後に、シンボリックリンクの `.git/hooks` か設定ファイルが消えることがある問題を修正。名前を変えて残し、Claude が知らせるようになりました
- macOS と Linux で、ステータスライン・フック・シェルのコマンドを止めると、同じプロセス ID を割り当てられた無関係のプロセスが終わることがある問題を修正
- サーバーがセットアップのメッセージを拒むと、コネクターにツールがないことがある問題を修正
- サインインしていないプラグインの MCP サーバーが同じアドレスにあると、対話のセッションで claude.ai のコネクターが隠れる問題を修正
- MCP サーバーのフォームを修正。サインインか再接続の後に取り消されるもの、サーバーが取り消しても最初のフォームが開いたままになるもの、開いている間に HTTP のツールの呼び出しが 60 秒で時間切れになるものがありました
- デプロイの名前が既定のままだと、`claude-haiku-4-5-20251001` のような日付付きのモデル ID が Microsoft Foundry で失敗する問題を修正
- カスタムヘッダーの `anthropic-user-profile-id` が、Amazon Bedrock（`claude gateway` 経由も含む）で効かない問題を修正。受け付けるモデルでは、ID を要求の本文に入れるようになりました
- IP アドレスで指定したコレクターへの、TLS 付きの gRPC での OpenTelemetry の送信を修正
- `CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY` が、1 つの返答のツールの呼び出しが同時に走る数を絞らない問題を修正
- Read ツールが、バイト順マークのない多くの UTF-16 のファイルを文字化けして見せる問題を修正
- 新しい GitHub CLI が入ったクラウドのセッションで、`/code-review <number>` がそのプルリクエストでなく checkout しているブランチをレビューする問題を修正
- 設定ファイルに書き込めなかったのに、`/permissions` と `/config` が変更したと伝える問題を修正
- `claude purge` が、プロジェクトのフォルダーの外にある git の worktree の会話の記録を黙って残す問題を修正。警告するようになりました
- macOS 27 で、Claude in Chrome のセットアップがいつまでも待つ問題と、入っている拡張機能を `/chrome` が見つからないと示す問題を修正
- `gettext` が入っていない Fedora で、不明なコマンドがメモリーを使い切るまでシェルを起動し続ける問題を修正（anthropics/claude-code#115140）
- スクリーンリーダーモードで、Claude の返答のリンクがアドレスを示さない問題を修正
- スクリーンリーダーモードと Terminal.app で、フォルダーを信頼するかを尋ねるプロンプトが、セキュリティの案内のアドレスを示さない問題を修正
- スクリーンリーダーモードで、`/tasks` のシェルとエージェントのページの経過時間が毎秒描き直される問題を修正
- スクリーンリーダーモードで、メニューの入力欄の Ctrl+Backspace・Option+Delete・Ctrl+W が単語を消さない問題を修正
- 画面の拡大鏡が、`/diff` などのプラグインのペインで選んだ行を追わない問題を修正。`CLAUDE_CODE_ACCESSIBILITY=1` なら、カーソルがその行へ移ります
- Linux: `pkill -f` がそれを走らせた Bash のコマンドを終わらせる問題と、`pgrep -f` がそのコマンド自身のシェルを見つける問題を修正
- Linux: ファイルには書けてもフォルダーが読み取り専用のとき（サンドボックスなど）、`~/.claude.json` が保存されず、最初の設定が繰り返される問題を修正
- Remote Control: `claude remote-control` が、始めるたびにアーカイブしたセッションを開き直す問題と、管理者が許した後も走るのを拒む問題を修正
- Remote Control: ログインの期限が切れていると、バックグラウンドのセッションを削除したときにサインアウトすることがある問題を修正（2.1.347 で起きた不具合）
- Windows: Claude がシェルのコマンドを走らせている間、エディターとスクリプトが大きなファイルを保存できない問題と、遅い Git リポジトリーでファイルを移せないか書き直せない問題の、ほとんどの場合を修正
- Self-hosted runner: 失敗したリポジトリーのダウンロードがディスクに残り、ディスクを埋めていく問題を修正
- Self-hosted runner: Gerrit か古い git サーバーが大きなリポジトリーを準備している間に、`git fetch` が 2 分で打ち切られる問題を修正。最大 10 分待つようになりました
- Self-hosted runner: 安全の確認に 403 で答えるゲートウェイの後ろで、auto モードのターンが認証のエラーで失敗する問題を修正
- [VSCode] 許可のプロンプトに誤って答えてしまう問題を修正。メッセージの欄に打った数字、チャットをクリックして打った後の Enter、検索の欄の Enter が原因でした（anthropics/claude-code#116867）
- [VSCode] ステータスバーで選んだ Python の環境を、セッションが無視する問題を修正
- [VSCode] Windows の割り当てたドライブか `subst` のドライブで、同じファイルに打ち込むと Claude の編集が失われる問題と、後のメッセージを巻き戻すと、Claude の編集中に打った未保存のテキストが消える問題を修正
- [VSCode] 提案された編集を修正。チャットをクリックした後に差分を Save で閉じると変更が失われ、キーの入力が差分に隠れたチャットに届いていました。差分は、そのチャットの後ろに開くようになりました
- [VSCode] VS Code を閉じて開き直すと、Claude のタブの送っていないプロンプトが失われることがある問題を修正
- [VSCode] Claude がサブフォルダーへ移った後、返答のファイルのリンクが別のフォルダーの同じ名前のファイルを開く問題と、Remote Control でそのサブフォルダーへのリンクが開かない問題を修正
- [VSCode] 選んだコードの一部を Claude が編集した後も、その選択を今のものとして扱う問題と、メッセージの欄から外した選択が、編集を受け入れるか断った後に戻る問題を修正
- [VSCode] Claude in Chrome をつないでいると、セッションの題名がブラウザーの自動操作にちなんだものになる問題を修正
- [Claude Code on the web] self-hosted の環境の管理者向けの詳細で、runner が応答しなくなった後もセッションが Active と出る問題を修正。「Runner not responding」と出るようになりました
- [Remote Control] デスクトップアプリで Claude の返答を読んだ後も、電話ではセッションが未読のままになることが多い問題を修正
- [Claude Tag] Claude が頼まれて Slack の別のスレッドかチャンネルに投稿すると、頼んだ人に通知が届く問題を修正。メンションではなく、プロフィールへのリンクになりました
- [Claude Tag] ボットが始めた Slack のスレッドで Claude をタグ付けした人の名前が、プルリクエストの説明に入らないことが多い問題を修正

**その他**

- **SSH の説明の移動に伴うリンクの付け替え**: `deep-links`・`desktop-quickstart`・`security-guidance`・`model-config`・`monitoring-usage` などの、`desktop` の SSH の節へのリンクが、新しい 3 ページに直されました。`security-guidance` では、プラグインの写しがパソコンにあっても足りるとは限らない、という言い方になっています
- **サポートへの連絡方法の手順が外れた**: `troubleshooting`・`troubleshoot-install` では、claude.ai で **Get help** を選ぶ手順の代わりに、ヘルプセンターの記事を見る形になりました
- **過去の版の動きの説明が外れた**: `amazon-bedrock`・`fast-mode`・`google-vertex-ai`・`prompt-caching`・`statusline`・`sub-agents` などで、「Before v2.1.…」で始まる注記が減りました。`channels-reference` からは fakechat のサーバーへの案内が、`ultrareview` からは「Claude がひとりでに始めることはない」という一文が外れています
- **plan モードの入り方の言い換え**: `champion-kit`・`common-workflows`・`glossary`・`how-claude-code-works` などで、`Shift+Tab` を押す案内が外れるか、`--permission-mode plan` か `/plan` に替わりました
- **役割や範囲の言い換え**: `feature-availability` の Remote Control は Team と Enterprise で「Owner-enabled」に、`admin-setup` の Console の費用の上限は「組織とワークスペース」になりました。`claude-apps-gateway`・`claude-apps-gateway-deploy`・`managed-settings` では、`gatewayInternalNetworks` の値が正しくないと新しいサインインを拒む、という説明が短くなっています。`cli-reference` の `--allow-account-switch` は「今の claude.ai のアカウント」でなく「今のサインイン」で続ける、となりました
- **振る舞いの説明の手直し**: `agent-teams` では、終了して再開するとプロセス内のチームメイトは止まったまま、とまとめられました。`agent-view` には、MCP タスクもバックグラウンドに移せることがあると載っています。`agent-sdk/permissions` と `permission-modes` では、Linux と macOS で root のときに `bypassPermissions` が使えない件が、root でないユーザーで始め直す、という案内になりました。`settings` には、2 つの `settings.local.json` の許可のルールは合わさる、と条件付きで書かれています。`chrome` には、VS Code で `@browser:` の一覧から選んだ既存のタブは `/clear` でも閉じない（v2.1.347 以降）と載りました
- **そのほかの字句の手直し**: `agent-sdk/file-checkpointing`・`agent-sdk/user-input`・`claude-code-on-the-web`・`llm-gateway-connect`・`platforms`・`plugins/code-intelligence`・`plugins/org`・`pr-steward-pull-requests`・`sandbox-environments`・`share-sessions`・`terminal-config`・`vs-code-guide` の数行です。`llm-gateway-connect` では、ゲートウェイでの SSH セッションの説明から「beta」の語が外れました
- **ページの並べ替えと重複**: `llms-full.txt` の中で `fast-mode`・`model-config`・`plugins/overview`・`self-hosted-environments-identity` の位置が変わりました。2 回ずつ載っているページは、`cloud-environments`・`model-config`・`permissions` から、`cloud-environments`・`large-codebases`・`permissions`・`troubleshoot-install` に替わりました。`large-codebases`・`plugins/overview`・`self-hosted-environments-identity` の内容に変化はありません。`setup` のインストールのコードブロックには `theme={null}` が 14 回重なっていますが、表示には関わりません

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-14.md](./archives/latest/2026-12-14.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-14.md](./archives/latest-detail/2026-12-14.md)

<!--
base_commit: 7d2f21ab3fae433a2517fd43631f354976683e8c
head_commit: a66ae0823795634c1feac487101bda681fc005bf
generated_at_full: 2026-12-16T15:13:46+09:00
-->
