---
対象期間: 2026年12月07日 〜 2026年12月08日
作成日: 2026-12-08
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、Claude Desktop に追加した MCP サーバーへ管理リストを当てる範囲を選ぶ `desktopMcpServersListScope` ができ、`/plugin install` で git のアドレスからプラグインを直接インストールする手順が載った回です。あわせて、Remote Control の自動接続の扱いが設定の置き場所ごとに説明され、モバイルアプリの新規セッションのページを開くリンクの書き方が加わりました。changelog には v2.1.340 が加わっています**。差分に現れたのは 44 ページ（changelog を含む）で、50 行以上変わった大幅更新のページは `vs-code`（135 行）の 1 つです。changelog には v2.1.340（75 項目）が加わりました。新規ページと新着情報のページはなく、`llms.txt` は変わっていません。`llms-full.txt` の生の差分は追加 481・削除 234 で、総行数は 139,984 行から 140,231 行になりました。

主要なものを以下に挙げます。

1. Claude Desktop に利用者が追加した MCP サーバーへ、管理の `allowedMcpServers`・`deniedMcpServers` をどこで当てるかを選ぶ `desktopMcpServersListScope`（`code`・`all`・`off`）ができ、既定では Code タブのローカルのセッションだけに当たると明記された
2. ターミナルのセッションで `/plugin install` に続けて `owner/repo`・`https://`・`git@` のアドレスを打つと、確認なしにプラグインをインストールできる、という節ができた（v2.1.337 以降）
3. Remote Control の自動接続について、`remoteControlAtStartup` の `true` を置いた場所ごとの挙動が説明され、サーバー管理設定の `true` は `off` を選んだ開発者には効かなくなった（v2.1.339 以降）。`disableRemoteControl` の `true` はどのスコープからでも効く
4. `https://claude.ai/code/new` に `q`・`repo`・`branch`・`mode`・`model` を付けて、モバイルアプリの新規セッションのページを入力済みで開くリンクの書き方が載った
5. changelog に v2.1.340 が加わった（管理設定の `lockedEffortLevel`、accept edits のモードがすべての `mv` の前に尋ねること、macOS 15 以降の computer use のバックグラウンドの動作、ゲートウェイの `managed.require_loaded_settings` など）
```

## ハイライト

1. [**Claude Desktop に追加した MCP サーバーへ管理リストを当てる範囲を選べるようになった**](./latest-detail.md#1-claude-desktop-に追加した-mcp-サーバーへ管理リストを当てる範囲を選べるようになった):  
  `managed-mcp` に h3「How managed lists apply to servers users add to Claude Desktop」ができ、Claude Desktop は既定で、利用者の `claude_desktop_config.json` のサーバーとデスクトップ拡張機能を Code タブのローカルのセッションでだけ管理のリストと照らす、と載りました。当てる範囲は `settings-reference` の新しい `desktopMcpServersListScope`（`code`・`all`・`off`）で選びます
2. [**/plugin install で git のアドレスからプラグインを直接インストールする手順が載った**](./latest-detail.md#2-plugin-install-で-git-のアドレスからプラグインを直接インストールする手順が載った):  
  `plugins/install` に h3「Install from a git address」ができました。ターミナルのセッションで `/plugin install` と打ってから `owner/repo`・`https://`・`git@` のアドレスを打つか貼ると、確認なしにインストールします（v2.1.337 以降）。`plugins/cli-reference`・`plugins/troubleshooting` の、このコマンドは `Marketplace "<name>" not found` を出して何もインストールしない、という説明も改められています
3. [**Remote Control の自動接続の扱いが設定の置き場所ごとに説明された**](./latest-detail.md#3-remote-control-の自動接続の扱いが設定の置き場所ごとに説明された):  
  `remote-control` の「Enable Remote Control for all sessions」で、`remoteControlAtStartup` の `true` がユーザーの設定・MDM か管理設定のファイル・サーバー管理設定・プロジェクトかローカルの設定のどこにあるかで挙動が分けて書かれ、サーバー管理設定だけの `true` は `off` を選んだ開発者には効かない（v2.1.339 以降）、になりました。`disableRemoteControl` の `true` はどのスコープからでも効き、「Trusted devices now required」のトラブルシューティングもできています
4. [**モバイルアプリの新規セッションのページを開くリンクの書き方が載った**](./latest-detail.md#4-モバイルアプリの新規セッションのページを開くリンクの書き方が載った):  
  `mobile` に h3「Start a session from a link」ができ、`https://claude.ai/code/new` に `q`・`repo`・`branch`・`mode`・`model` のパラメーターを付けると、Claude のモバイルアプリの新規セッションのページがプロンプトなどを入力済みで開く、と載りました。`model` には iOS 版 1.261109 以降か Android 版 1.261118 以降のアプリが要ります
5. [**changelog に v2.1.340 が加わった**](./latest-detail.md#5-changelog-に-v21340-が加わった):  
  v2.1.340（2026年12月08日）の 75 項目です。管理設定の `lockedEffortLevel`、accept edits のモードがすべての `mv` の前に尋ねること、auto モードが安全の確認で指摘された MCP のブラウザーの操作を塞ぐこと、macOS 15 以降の computer use がバックグラウンドで動くこと、ゲートウェイの `managed.require_loaded_settings` などが並びます

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のまま変わらず、`llms-full.txt` の `Source:` の行も 225 のままです）

## 大幅に更新されたページ

- [**VS Code で Claude Code を使用する**](./latest-detail.md#1-vs-code-の拡張機能の始め方と-new-look-の設定の説明が書き直された) ([日本語](https://code.claude.com/docs/ja/vs-code#get-started) / [English](https://code.claude.com/docs/en/vs-code#get-started)):  
  `vs-code` の 135 行（追加 71・削除 64）。「Get started」が 4 つの手順と 2 つの h3（「Other ways to open Claude Code」「Review a proposed edit」）に書き直され、New Look の設定は v2.1.339 以降で初めてインストールするデスクトップの VS Code では既定でオンになる、と載りました。New Look で使える巻き戻しの選択肢とコマンドも加わっています

## 軽微な更新

今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません（440 行・URL 220 のまま）。対象期間の取り込みは `4ae1bf0` の 1 回です。`llms-full.txt` で差分に現れたのは **44 ページ**（changelog を含む。2 回載る `plugins/install`・`permissions` の写しを数えると 46）で、changelog（追加 92・削除 1）を除く **43 ページ**（写しを数えると 45）の変化は合計で追加 389・削除 233 です（全体で追加 481・削除 234 になり、生の差分と一致します）。2 つのページの写しは、それぞれ同じように変わりました。以下は、大幅更新の `vs-code` を除くこれらのページの変更と、changelog に加わった **v2.1.340（2026年12月08日、75 項目。Added 8・Changed 14・Improvements 9・Bug fixes 44）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- Claude Desktop に追加した MCP サーバーへ管理リストを当てる範囲の `desktopMcpServersListScope`（`managed-mcp`・`settings-reference`・`desktop`。詳細はハイライト 1 参照）
- `/plugin install` で git のアドレスから直接インストールする手順と `/plugin help`（`plugins/install`・`plugins/cli-reference`・`plugins/troubleshooting`。詳細はハイライト 2 参照）
- モバイルアプリの新規セッションのページを開くリンク（`mobile`・`deep-links`。詳細はハイライト 4 参照）
- **Agent SDK で、auto モードの安全の確認が走らないときに `canUseTool` へ回すオプションができた**（`agent-sdk/typescript` の「Options」ほか）。`askWhenAutoModeCannotCheck` を `true` にすると、セッションで auto モードの安全の確認が走らないとき、ツールの呼び出しを拒まずに `canUseTool` のコールバックへ送ります。許可した呼び出しは確認なしに走るので、人がコールバックに答える場合だけ設定します。auto モードの塞ぐルールを足していれば拒まれたままです（Agent SDK v0.3.339 以降）。そのとき `canUseTool` の引数に `autoModeUnchecked`（値は `true`）が付きます。`PermissionResult` には `decisionClassification`（`user_temporary`・`user_permanent`・`user_reject`・`config`）ができ、返した結果について `tool_decision` イベントが報告する `source` を選べます。アプリがユーザーに尋ねずに決めたときは `"config"` にします（v0.3.336 以降）。`monitoring-usage` の `tool_decision` イベントの説明にも、`decisionClassification: "config"` で答える `canUseTool` か `--permission-prompt-tool` のツールが加わりました（Claude Code v2.1.336 以降）。`SDKTaskStartedMessage` の `subagent_type`・`workflow_name`・`prompt`、Agent ツールの出力の `toolsUsed`、Artifact ツールの出力の `lastViewedAt` のフィールドも加わっています — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#options) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#options)
- **パーミッションのプロンプトを不要なものとして報告するキーが載った**（`keybindings` の「Permission actions」）。`PermissionPrompt` のコンテキストに `permissionPrompt:reportUnwanted`（既定は Ctrl+X R と Ctrl+X Ctrl+R）ができ、`report unwanted prompt` のヒントを示すプロンプトを報告します。プロンプトは引き続き答えを待ちます。付け替えるには `PermissionPrompt` のコンテキストで文字のキーだけを使い、最初のキーに Ctrl か Alt を付けます。v2.1.335 以降が要り、Ctrl+X Ctrl+R の既定は v2.1.337 以降です。`ctrl+x` の既定のコードの一覧と、すべて外す例にも `PermissionPrompt` が加わっています — [日本語](https://code.claude.com/docs/ja/keybindings#permission-actions) / [English](https://code.claude.com/docs/en/keybindings#permission-actions)
- **Remote Control から MCP のスキルのコマンドを送れると明記された**（`mcp` の「Where MCP skills are supported」）。スマートフォンかブラウザーから MCP のスキルを使うには、Remote Control で対話のターミナルのセッションにつなぎ、Claude にスキルを使うよう頼みます。Claude Code v2.1.332 以降ではスキルのコマンドも送れ、送ったコマンドは Claude が読み込むスキルと同じ承認が要ります。「Troubleshoot MCP skills」の表にも、v2.1.331 で `/mcp` のページに **Protocol** の行があるのに **View skills** がない場合は v2.1.332 以降に更新する（一部のサーバーはそれより前の版にスキルを並べない）、という行ができました — [日本語](https://code.claude.com/docs/ja/mcp#where-mcp-skills-are-supported) / [English](https://code.claude.com/docs/en/mcp#where-mcp-skills-are-supported)
- **`/context all` でファイルごとの一覧が見られると載った**（`context-window` の「Check your own session」）。フルスクリーンモードでは `/context all` を実行するとファイルごとの一覧が出ます — [日本語](https://code.claude.com/docs/ja/context-window#check-your-own-session) / [English](https://code.claude.com/docs/en/context-window#check-your-own-session)
- Added: 管理設定の `lockedEffortLevel`。管理者が組織の effort のレベルを固定できます
- Added: Vertex AI を使い Anthropic の Enterprise Admin Console で管理される組織向けの、`/login` の Google のサインイン。自分の gcloud の資格情報の代わりに使われます
- Added: 組織が設定したプラグインをインストールできないときと、`claude -p` がトランスクリプトを保存できないときの警告
- Gateway: Added: `managed.require_loaded_settings`。Claude Code が組織の設定を読み込んでいない人からの要求を拒みます
- Gateway: Added: 監査イベントのサインインと、各要求の IP アドレスとユーザーエージェント
- Gateway: Added: Claude Desktop が 2026年12月17日に受け付けなくなる 4 つの設定（`chatTabEnabled` など）の起動時の警告
- [Claude Code on the web] Added: 一部のクラウドのセッションで、より多くのコマンドのライブ出力。走っている間に追えます
- [Claude Tag] Added: Enterprise プランで、Claude が Slack のチャネルに初めて追加されたか使われたときの Compliance API の記録（Slack の ID 付き）

**機能改善**

- Remote Control の自動接続の設定の置き場所ごとの挙動、`disableRemoteControl`、Trusted Devices のトラブルシューティング（`remote-control`・`settings-reference`・`settings`・`errors`。詳細はハイライト 3 参照）
- VS Code の拡張機能の始め方と New Look の設定の書き直し（`vs-code`。詳細は大幅更新を参照）
- **auto モードの作業ディレクトリーの外の最初の読み取りの質問の説明が外れた**（`permission-modes` の「Reads outside the working directories」ほか）。h3「The first read outside the working directories」は「Reads outside the working directories」になり（見出しの id は `first-read-outside-the-working-directories` のまま）、auto モードでは既定で、ネットワークのパスのファイルを除き、作業ディレクトリーの外のファイルを尋ねずに読む、外の読み取りを Claude のファイルのツールに拒ませるには `permissions.blockReadsOutsideWorkingDirectories` を `true` にする、という短い説明になりました。最初の読み取りで尋ねる 4 つの選択肢の説明と、評価の順序の「最初の読み取りのプロンプトを示す読み取り」の例外は外れています。`permissions`（2 つの写し）と `settings-reference` からも、auto モードでこの設定をオンにするよう持ちかける・`true` を書き込む、という文が外れました。changelog の v2.1.339 の「auto モードの作業ディレクトリーの外の最初の読み取りの前の 1 回だけの質問を削除」にあたります — [日本語](https://code.claude.com/docs/ja/permission-modes#first-read-outside-the-working-directories) / [English](https://code.claude.com/docs/en/permission-modes#first-read-outside-the-working-directories)
- **CLAUDE.md の読み込みでファイルシステムのルートを飛ばすと明記された**（`memory` の「How CLAUDE.md files load」）。Claude Code は作業ディレクトリーとその上のディレクトリーから `CLAUDE.md` と `CLAUDE.local.md` を読み込みますが、親のディレクトリーを確かめるときにファイルシステムのルートは飛ばすので、`/app` で始めるなら指示は `/CLAUDE.md` でなく `/app/CLAUDE.md` に置きます。内容は「いちばん上のディレクトリーから」作業ディレクトリーへ向かって並びます。リポジトリーが `shop/` で `shop/api/` で始めた場合の例（起動時に `shop/CLAUDE.md`・`shop/api/CLAUDE.md`・`shop/api/CLAUDE.local.md`、後で `tests/` のファイルを扱うと `shop/api/tests/CLAUDE.md`）と図が加わりました。`AGENTS.md` を読んだときに会話に出る `no CLAUDE.md found; AGENTS.md loaded:` の行の説明と、循環するシンボリックリンクを検出するという文は外れ、インポートの例は `@README` から `@README.md` になっています。`large-codebases`・`features-overview`・`agent-sdk/claude-code-features` でも「すべての親ディレクトリー」が「親ディレクトリー」という書き方になりました — [日本語](https://code.claude.com/docs/ja/memory#how-claude-md-files-load) / [English](https://code.claude.com/docs/en/memory#how-claude-md-files-load)
- **同じ機能が複数の場所にあるときの優先順位が書き直された**（`features-overview`）。h3「Understand how features layer」は「Precedence among personal, project, and organization features」になりました（見出しの id は `understand-how-features-layer` のまま）。CLAUDE.md とフックはすべて当たり（CLAUDE.md の指示が食い違うと Claude はどちらにも従いうるので揃えておく）、同じ名前のスキル・サブエージェント・MCP サーバーは 1 つだけが当たります。組織が管理設定で配ったものが自分やプロジェクトのものより優先し、それ以外では、スキルは個人のものがプロジェクトのものより、サブエージェントはプロジェクトのものが個人のものより、MCP サーバーはこのプロジェクトで自分用に追加したもの・プロジェクトの共有のもの・全プロジェクト用に追加したものの順、と書かれています — [日本語](https://code.claude.com/docs/ja/features-overview#understand-how-features-layer) / [English](https://code.claude.com/docs/en/features-overview#understand-how-features-layer)
- **`.claude` ディレクトリーの置き場所の節ができた**（`claude-directory` の「Directory locations」）。冒頭の説明が短くなり、h2「Directory locations」で、プロジェクトの `.claude/` はそのプロジェクトに当たり（git を使うならほとんどのファイルをコミットして共有する）、ホームディレクトリーの `~/.claude` はこのマシンのすべてのプロジェクトに当たる（Windows では `%USERPROFILE%\.claude`）、個人の設定・セッションの履歴・プラグイン・`.claude.json` に別のディレクトリーを使うには `CLAUDE_CONFIG_DIR` を設定する、と説明されています。自動で消すパスの表には `claude remote-control` のセッションごとのログの `child-logs/`（`CLAUDE_CONFIG_DIR` を設定しても `~/.claude` に残る）が加わりました。スクラッチパッドの説明は、正確なパスは Claude に尋ねる、プラットフォームごとに示すのは一時ディレクトリーのパス（macOS は `/private/tmp/claude-<uid>/`、Linux は `/tmp/claude-<uid>/` か `$TMPDIR/claude-<uid>/`、Windows は `%TEMP%\claude\`）、という書き方になり、`<project>` の部分の説明は外れました。`claude purge` の確認の文言は `Delete 3 item(s) for /home/user/work/my-repo from this computer? This can't be undone. [y/N]` になり、消してよいパスの表では `~/.claude/session-env/` が「フックが `CLAUDE_ENV_FILE` で保存したセッションごとの環境変数」として分かれています — [日本語](https://code.claude.com/docs/ja/claude-directory#directory-locations) / [English](https://code.claude.com/docs/en/claude-directory#directory-locations)
- **アーティファクトが読み込める CDN に Plotly が加わった**（`artifacts`・`network-config`・`desktop`）。`artifacts` の「Page constraints」の表は「External fonts and scripts」（Google Fonts の書体と、cdnjs・Tailwind・jQuery・unpkg・Plotly・jsDelivr の一部のパスの 6 つの公開 CDN のスクリプト）と「Other external requests」（ほかのサードパーティのスクリプトは塞がれ、自分のサーバーの画像や API への `fetch`・XHR・WebSocket は失敗する）に分かれました。`network-config` のライブラリーを読み込めるホストの一覧は箇条書きになって `cdn.plot.ly` が加わり、`artifacts` と `desktop` で同じホストを並べていた段落は、`network-config` の「Third-party hosts for artifact fonts and libraries」への案内になっています — [日本語](https://code.claude.com/docs/ja/network-config#third-party-hosts-for-artifact-fonts-and-libraries) / [English](https://code.claude.com/docs/en/network-config#third-party-hosts-for-artifact-fonts-and-libraries)
- **Approvals の課金を止める方法が載った**（`approvals-setup` の「Control what Approvals spends」）。ポリシーが始める課金の実行は、ポリシーのファイルから `claude/code_review` などの分類器を外す（承認が要る人が変わりうる。通常は自動の Code Review も止まる）か、ポリシーのファイルを消すか Approvals をオフにする（その後の Code Review は自分の設定で走り、課金される）ことで止めます。「What Approvals costs」は、`claude/code_review` を `if` の条件か `advisory` に挙げると、プルリクエストを開いたときと push のたびに Code Review が課金されうる、になりました（これまでの「条件から `advisory` へ移せばレビューは Code Review の設定に従う」という案内は外れた） — [日本語](https://code.claude.com/docs/ja/approvals-setup#control-what-approvals-spends) / [English](https://code.claude.com/docs/en/approvals-setup#control-what-approvals-spends)
- **WebFetch の無応答の時間切れの既定値が載った**（`env-vars`・`errors`）。`CLAUDE_CODE_WEBFETCH_SILENCE_MS` の既定は v2.1.336 以降 `30000` と加わり、`errors` の「Find your error」の表には `No data for <n>s. The site or this network isn't answering.` の行（サイトが遅ければこの変数を長くする）ができました。`IS_DEMO` は「空でない値で有効になり、`0` や `false` でも有効」から「`1` で有効」という書き方になり、`0` を含む空でない値ならオンになる変数の一覧からも外れています — [日本語](https://code.claude.com/docs/ja/env-vars#variables) / [English](https://code.claude.com/docs/en/env-vars#variables)
- **サーバー管理設定のキャッシュの説明が改められた**（`server-managed-settings`・`managed-settings`）。非対話の実行では、設定を承認済みとして記録せず、たいていキャッシュもしないので次の実行でまた取得する、という書き方になりました。セキュリティの表の「キャッシュしたファイルを編集」の行からは、次のサーバーの取得が正しい設定を戻す、という文が外れ、`managed-settings` の制限の一覧でも、ローカルのキャッシュへの編集は「起動時に当たりうる」という書き方になっています（「次に取得に成功するまでしか続かない」は外れた） — [日本語](https://code.claude.com/docs/ja/server-managed-settings#security-considerations) / [English](https://code.claude.com/docs/en/server-managed-settings#security-considerations)
- **プラグインのインストールまわりの書き方が改められた**（`plugins/install`・`plugins/security`・`plugins/components`・`plugins/troubleshooting`・`plugins/host-marketplace`・`plugins/mods/overview`・`plugins/cli-reference`）。インストールの要約の読み方は「最後の文」から「最後の部分」になり、読み込みに失敗した場合は「Load error」として `The plugin couldn't` か `Part of the plugin didn't load` を含む、になりました。マーケットプレイスを外すと、インストールしたすべてのプラグインを外すのでなく「外しうる」という書き方になり（`plugins/security` も同じ）、**Marketplaces** タブの **Remove marketplace** が確認の前にそれらを並べます。`claude plugin install` で入れたプラグインは、新しいセッションを始めるか開いているセッションで `/reload-plugins` を実行して読み込みます。VS Code の Manage plugins のダイアログからのインストール後のフォームは `required` で `default` のない未設定の項目だけを尋ねる（ほかは歯車のアイコンから）、セッション内の `/plugin` からのインストールと更新は HTTPS に戻らない、`claude plugin list --json` の `errors` は「読み込みのエラー」、という書き方です — [日本語](https://code.claude.com/docs/ja/plugins/install#manage-marketplaces) / [English](https://code.claude.com/docs/en/plugins/install#manage-marketplaces)
- Changed: accept edits のモードがすべての `mv` の前に尋ねるように。そのモードのヘッドレス・バックグラウンド・スケジュールの実行には `Bash(mv *)` のような許可のルールが要ります
- Changed: auto モードが、安全の確認が指摘した MCP サーバーのブラウザーとシミュレーターの操作（Playwright のクリックなど）を、ルールが許可していても塞ぐように
- Changed: macOS 15 以降の computer use がバックグラウンドで動き、Mac を使い続けられるように。戻すには `/config` の "How Claude uses the apps you allow" を変えます
- Changed: Team か Enterprise のログインが切れたとき、保存した Console のサインインで続けずにたいてい止まるように
- Changed: コンピューターが別のアカウントにサインインすると Remote Control が止まり、デスクトップアプリでは別のアカウントに属する前のメッセージなしで始まるように
- Changed: サードパーティのマーケットプレイスのプラグイン。プラグインの掲載へのほとんどの編集は、新しい版か再インストールでのみ届きます
- Changed: git のテンプレートのアドレスの書き換え（`insteadOf`）を git が当てられないとき、プラグインのダウンロードが失敗するように
- Changed: プロジェクトかプラグインのスキル・コマンド・エージェントが、ファイル先頭のフロントマターが 64 KB を超えると読み込まれないように。`/status` がそのファイルを名指します
- Changed: Claude の作業中に再開を頼んだワークフローも、Esc で取り消すように
- Changed: "You should know" のプラグインが、メモを閉じた理由を尋ねるのを 5 回に 1 回ほどにした
- Windows: Changed: Bash のコマンドのバックスラッシュの扱いを Git Bash に合わせた。バックスラッシュが 2 つ続くコマンドをスキルと指示で確かめます
- Self-hosted runner: Changed: （破壊的変更）セッションが `managed-settings.json` のクラウドプロバイダーとサインインのコマンドを使い、自分のクラウドの請求になるように。更新の前に、望まないものをそこから消します
- Self-hosted runner: Changed: オーケストレーターが終了時に `--debug-dir` へ書いたファイルを消すように
- [Claude Code on the web] Changed: アイドルのクラウドのセッションのアーカイブで、バックグラウンドのタスクが走っていてもたいてい確認を省くように。アーカイブでそれらが止まることがあります
- Improved: とても大きなファイルの小さな編集の diff の速さ
- Improved: クラウドのスケジュールタスク。Claude がウェブページを開くよう尋ねて誰も答えないと、代わりにそのページを検索します
- Windows: Improved: メモリーの使用（セッションごとに約 4 分の 1）と、Bedrock・Vertex・Foundry でフックが始まる速さ
- [VSCode] Improved: メモリーの使用（主に長いセッション）。とても長いセッションを開くときの短いフリーズも直しました
- [VSCode] Improved: macOS 14 以降で、拡張機能をインストールした後に Claude Code が最初に起動する速さ
- [VSCode] Improved: 新しい見た目の開始画面。最近のセッションのどれが入力を待っているかを示します
- [Claude Code on the web] Improved: 開いているファイル。Claude が編集し終えたときだけでなく、編集中もたいてい更新されます
- [Claude Code on the web] Improved: クラウドのセッションが 1 つのメッセージでより多くの画像を受け付けるように
- [Claude Code on the web] Improved: GitHub がつながっていないので走れないスケジュールタスク。そのページがたいていそう示します

**バグ修正**

- Apple silicon の Mac の Intel（x64）の Linux のコンテナーで Claude Code がクラッシュする問題を修正
- 返答の途中で Claude Code が強制終了された後、再開した会話からメッセージが欠けることがある問題を修正
- git が応答しないとき（終了・セッションの再開・worktree の使用など）に Claude Code が固まる問題を修正
- 素早く 2 回貼り付けると貼ったテキストが失われる問題と、英語以外の一部の文字が化ける問題を修正
- 起動時に打ったメッセージが Remote Control についての質問への答えとして扱われる問題を修正
- サインインした後、Claude Code を再起動するまで computer use が使えない問題を修正
- Code Mode が答える前に質問とパーミッションのプロンプトを閉じることがあり、バックグラウンドのエージェントが忙しい間にメッセージを止めておく問題を修正
- ファイルの読み取りか編集に 20 秒を超えると Code Mode が止まる問題を修正（最大 5 分待ちます）
- テレメトリーがオフのとき、API のエラーの後に何も表示されないまま長く待つ問題を修正
- フックが変えた多くの操作を auto モードが拒む問題を修正
- リモートのサーバーの遅い返答の後に MCP のツールが使えないままになり、不正な返答の後に呼び出しが固まり、多くの画像を含む結果が切られる問題を修正
- 一部のコンピューターで `localhost` の HTTP フックが拒まれる問題と、デスクトップアプリで前のメッセージを編集した後に SessionStart のフックの出力が Claude に届かない問題を修正
- `/clear`・巻き戻し・フォークの後にアーティファクトを公開できない、アカウントの切り替え後に開けない、誤って見つからないと報告される問題を修正
- Claude が実行する `pkill` と `kill` のコマンドが、デスクトップアプリをクラッシュさせたり自分のセッションを終わらせたりすることがある問題を修正
- デスクトップアプリのサイドチャットとフォークで、走っているバックグラウンドのコマンドが止まったと Claude に伝わる問題を修正
- デスクトップアプリで Claude の作業中に `/goal clear` が何もしない問題を修正
- 強制終了された `grep` か `diff` が "No matches found" か "Files differ" と報告される問題を修正
- クラウドのセッションで Esc を押すと、バックグラウンドのエージェントも止まることがある問題を修正
- security-guidance のプラグインをオンにする組織で、走っているサブエージェントへのメッセージが拒まれる問題を修正
- 更新で一部のプラグインがオフになる問題を修正（2.1.339 の退行）
- `claude respawn --all` が実行済みのシェルのコマンドを繰り返し、更新の後に終わったバックグラウンドのセッションを古い版のまま残す問題を修正
- Chrome と Remote Control についてのものなど、一部のプロンプトで Ctrl+C と Ctrl+D が何もしない問題を修正
- 管理設定の `maxEffortLevel` か `forceLoginMethod` の打ち間違いが警告なしに無視される問題を修正
- Anthropic の Enterprise Admin Console で管理される組織で、Bedrock・Vertex・Foundry で `/logout` が使えない問題を修正
- `~/.claude.json` が不正な値を含むと Claude Code がクラッシュする問題を修正
- `NODE_OPTIONS` に `--inspect` があると Claude Code が起動しない問題を修正
- ワークフローが "bad file descriptor" のエラーで止まることがある問題を修正
- とても狭いウィンドウで長いファイルかノートブックのセルを示すとフリーズする問題を修正
- ヒンディー語・タイ語などの言語で、走っているコマンドの説明が表示されない問題を修正
- Remote Control: Claude が読む前に Claude Code が閉じるか再起動するとメッセージが失われる問題を修正
- Windows: ローカルの Python の MCP サーバーのツールが、Git などの別のプログラムを始めると固まる問題を修正
- Windows: 届かないネットワークドライブや SSH 越しで、止めた後もコマンドが固まるか走り続ける問題を修正
- [VSCode] チャットのパネルで打ったテキストが失われクリックが無視される問題と、プロンプトに答えた後にキーボードショートカットが開いているファイルに作用する問題を修正
- [VSCode] セッションの一覧が削除したセッションを示し、Web のセッションを読み込めないことがある問題を修正
- [VSCode] 提案されたタスクが、そのセッションのモードでなく既定のモードで始まる問題を修正
- [Claude Code on the web] クラウドのセッションで Stop を押した直後に Claude がまた始めることがある問題を修正
- [Claude Code on the web] ドラフトのプルリクエストのスケジュールタスクがしばしば走らず、1 回だけのタスクが走っている間 Scheduled tasks のページから欠ける問題を修正
- [Claude Code on the web] 長いコマンドの全出力と、リポジトリーのないセッションのファイルがしばしば開かない問題を修正
- [Claude Code on the web] クラウドと Remote Control のセッションで `/output-style` が拒まれる問題を修正
- [Remote Control] 自分のコンピューターでしか答えられない答えを待っているセッションが止まって見える問題を修正（そう示すようになりました。Claude Code v2.1.326 以降が要る）
- [Remote Control] Open in Terminal と `/teleport` が、空のセッションを開くコマンドを渡すことがある問題を修正
- [Remote Control] claude.ai/code がターミナルのセッションの費用を $0.00 と示し、変わっていない行を示す手段なしに隠す問題を修正
- [Claude Tag] 新しい Slack のスレッドの大半で環境のセットアップスクリプトがまた走る問題を修正（Claude が早く始められることが多くなります）
- [Claude Tag] 環境のネットワークのアクセスが限られているとき、Claude がチャネルの GitHub のリポジトリーを使えないことがある問題を修正

**その他**

- **シンボリックリンクを通る拒否パスの節が外れた**（`sandboxing`）。macOS で拒否したパスがシンボリックリンクを通るとき、サンドボックスはそのパスの実体の場所も拒否する、という h4「Denied paths that pass through a symlink」が外れました。管理者必須のサンドボックスの説明で、管理者だけのロックがない設定の例からは `excludedCommands` が外れ、`settings-reference` の `sandbox.excludedCommands` も、どのエントリーが当たるかを管理者必須かどうかで分けて書く形になり、「この一覧を覆う管理者だけのロックはない」という文は外れています
- **plan モードの説明の言い換え**（`how-claude-code-works`・`common-workflows`）。Plan のモードは「ソースファイルを編集せずに計画を提案する」「承認するまで編集しない」から「作業を始める前に計画を提案する」という書き方になりました。`how-claude-code-works` ではほかの場所のファイルへのアクセスが「パーミッションモードによる」になり、実行環境とインターフェースの定義の文が加わっています。`common-workflows` の `@` のヒントは「`@` で候補のメニューを開き Tab でパスを補完する」になりました
- **そのほかの言い回しの整理**: `sub-agents`（初めてのサブエージェントを作った後のまとめの文、デバッグログが認識しないフィールドを 5 つまで名指すという説明、v2.1.232・v2.1.208 より前の挙動、git の状態を受け取るサブエージェントは変えられないという文、`/model` と `/fast` が動かない理由を通知が示すという文、フックの終了コードと入力へのリンクの削除）、`sessions`（再開したときの未完の作業のメモからターンを始めない、後で `/loop` を使ってもセッションは隠れない、既定の表示名は再開に使えない、という文の削除）、`interactive-mode`（vim の `jj` のような長さの違うエントリーは無視される、`checker` は名指したものから戻らない、`/btw` がツールの呼び出しを文字で書いたときの注記と会話の履歴に入らないという文、v2.1.187〜v2.1.256 のキー、空のタスクリストは畳んで始まる、GitLab の `!N` の説明などの削除）、`best-practices`（auto モードの説明・`/code-review` の説明・`dontAsk` は「ほかの大半の呼び出しを拒む」）、`desktop`（ブラウザーのペインで Claude が自分の変更を確かめる説明から「自動で」の削除）、`managed-mcp`（制限のパターンの表の言い換え）などです
- **書式と画像だけの変化**: `overview` のインストールのタブのコードフェンス 5 か所で 30 回ずつ重なっていた `theme={null}` が 1 回に戻りました。`permissions`（2 つの写し）のパーミッションのプロンプトの画像と、`vs-code` の画像は、URL と代替テキストが差し替わっています
- **changelog の過去の項目の書き換え**: v2.1.319（2026年11月06日）の `--add-dir` の項目が、「そのディレクトリーの信頼のダイアログを受け入れてからプラグインのマーケットプレイスを登録する」から「`extraKnownMarketplaces` と、対話のセッションでは `enabledPlugins` を、そのディレクトリーの信頼のダイアログを受け入れてから取り込む」になりました

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-07.md](./archives/latest/2026-12-07.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-07.md](./archives/latest-detail/2026-12-07.md)

<!--
base_commit: 5020be4c506843272cc46cfb5adc88dbf24ebb94
head_commit: 4ae1bf0186dcc0705c9338fe1f74fa892a9e1925
generated_at_full: 2026-12-09T15:06:49+09:00
-->
