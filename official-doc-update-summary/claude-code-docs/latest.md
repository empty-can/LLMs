---
対象期間: 2026年12月15日 〜 2026年12月16日
作成日: 2026-12-16
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、`/ship` と `/steward` が GitLab・Bitbucket・Azure DevOps に対応し、スマートフォンやブラウザーからパソコンで新しいセッションを始められるようになりました。changelog には v2.1.349（87 項目）と、1 行だけの v2.1.350・v2.1.351 が加わっています**。差分に現れたのは 124 ページ（changelog を含む）で、新しいページはありません。50 行以上変わった既存のページは、changelog を除いて 14 です。

主要なものを以下に挙げます。

1. `/ship` が GitLab・Bitbucket・Azure DevOps でもプルリクエストを開くようになり、そこでの見守りでもコメントへの返信やチェックの再実行ができるようになった（v2.1.348 以降。会社の GitLab や Bitbucket Data Center のサーバーにもつなげる）
2. スマートフォンや claude.ai/code から、パソコンのフォルダーを選んで新しいセッションを始められるようになった（Desktop の Remote Control のドロップダウンか `claude remote-control`）
3. クラウド環境の設定を Claude に提案させる **Set up with Claude** と、ほかの組織の API キーを許す設定ができた（後者は勧められていない）
4. Claude が下書きするフィードバック（`SendFeedback` ツールと `feedbackDrafts` 設定）が、2026年12月7日に廃止されたと載った
5. changelog に v2.1.349 が加わった（Claude API のドキュメントを探す組み込みのプラグイン、サンドボックスのネットワークの確認の変更、self-hosted の runner の breaking な変更 1 つ、前の版で起きた不具合の修正 5 つなど）
```

## ハイライト

1. [**/ship と /steward が GitLab・Bitbucket・Azure DevOps に対応した**](./latest-detail.md#1-ship-と-steward-が-gitlabbitbucketazure-devops-に対応した):  
  `/ship` が GitHub のほかに GitLab・Bitbucket・Azure DevOps でもプルリクエストを開き、その後の見守り（watch）でコメントへの返信やチェックの再実行もするようになりました（v2.1.348 以降）。会社の GitLab や Bitbucket Data Center のサーバーにもつなげます
2. [**スマートフォンやブラウザーからパソコンで新しいセッションを始められるようになった**](./latest-detail.md#2-スマートフォンやブラウザーからパソコンで新しいセッションを始められるようになった):  
  パソコンのフォルダーを Remote Control で使えるようにしておくと、claude.ai/code や Claude のアプリからそのフォルダーを選んで、パソコンの上で新しいセッションを始められます
3. [**クラウド環境の設定を Claude に提案させられるようになった**](./latest-detail.md#3-クラウド環境の設定を-claude-に提案させられるようになった):  
  **New environment** のダイアログの **Set up with Claude** で、Claude が環境の設定を提案します。ほかの組織の API キーをクラウドのセッションで使わせる組織の設定も載りました
4. [**Claude が下書きするフィードバックが廃止された**](./latest-detail.md#4-claude-が下書きするフィードバックが廃止された):  
  Claude がフィードバックの下書きを作る `SendFeedback` ツールと、その設定の `feedbackDrafts` などが、2026年12月7日に廃止されたと書き換えられました
5. [**changelog に v2.1.349〜v2.1.351 が加わった**](./latest-detail.md#5-changelog-に-v21349v21351-が加わった):  
  v2.1.349（2026年12月16日）の 87 項目と、「Bug fixes and reliability improvements」の 1 行だけの v2.1.350・v2.1.351 です。self-hosted の runner の breaking な変更が 1 つあります

## 新規追加されたページ

（今回の差分に新規追加されたページはありません）

## 大幅に更新されたページ

- [**/ship と /steward でプルリクエストをマージ可能な状態にする**](./latest-detail.md#1-ship-command-が-4-つのコードホスト向けに書き直された) ([日本語](https://code.claude.com/docs/ja/ship-command#run-%2Fship-in-vs-code-or-the-desktop-app) / [English](https://code.claude.com/docs/en/ship-command#run-%2Fship-in-vs-code-or-the-desktop-app)):  
  `ship-command` の 263 行（追加 142・削除 121）。GitHub 以外のホストの説明が書き直され、準備・サインイン・自社のサーバー・ホストごとの違いの節ができました。VS Code と Desktop で確認のカードが出ることも載りました
- [**デスクトップアプリ**](./latest-detail.md#2-desktop-に中央のプロンプト欄と-remote-control-の選択肢が加わった) ([日本語](https://code.claude.com/docs/ja/desktop#start-a-session-from-a-centered-prompt-box) / [English](https://code.claude.com/docs/en/desktop#start-a-session-from-a-centered-prompt-box)):  
  `desktop` の 185 行（追加 131・削除 54）。プロンプト欄が中央にある画面の使い方、Remote Control のドロップダウン、Desktop 自身のツールを止める方法が加わり、`dontAsk` モードを選べるようになりました
- [**/ship と /steward のトラブルシューティング**](./latest-detail.md#3-ship-command-troubleshooting-に-3-つのホストの節ができた) ([日本語](https://code.claude.com/docs/ja/ship-command-troubleshooting#%2Fship-on-gitlab-bitbucket-or-azure-devops) / [English](https://code.claude.com/docs/en/ship-command-troubleshooting#%2Fship-on-gitlab-bitbucket-or-azure-devops)):  
  `ship-command-troubleshooting` の 131 行（追加 101・削除 30）。GitLab・Bitbucket・Azure DevOps の h2 と 5 つの h3 ができ、`/ship` だけを止めて `/steward` を残す方法が載りました
- [**エラーリファレンス**](./latest-detail.md#4-errors-の早見表に-32-行が加わった) ([日本語](https://code.claude.com/docs/ja/errors#claude-code-needs-a-recent-sign-in) / [English](https://code.claude.com/docs/en/errors#claude-code-needs-a-recent-sign-in)):  
  `errors` の 112 行（追加 71・削除 41）。早見表に 32 行が加わり、Code タブのサインインのカードの文言と、SSL の証明書のエラーの説明が改められました
- [**すべての設定**](./latest-detail.md#5-settings-reference-に-project-と-shownotificationpreviews-が加わった) ([English](https://code.claude.com/docs/en/settings-reference#set-the-claude-ai-project-for-a-session)):  
  `settings-reference` の 103 行（追加 64・削除 39）。セッションの claude.ai の Project を決める `/project` の h4 と、通知のプレビューを決める `showNotificationPreviews` が加わりました
- [**ツールリファレンス**](./latest-detail.md#6-tools-reference-に-codehost-が加わり-sendfeedback-が外れた) ([日本語](https://code.claude.com/docs/ja/tools-reference) / [English](https://code.claude.com/docs/en/tools-reference)):  
  `tools-reference` の 79 行（追加 14・削除 65）。`CodeHost` ツールが加わり、`SendFeedback` の説明が廃止の知らせになりました。`Artifact` は HTML のファイルだけを公開すると改められました
- [**クラウド環境を設定する**](./latest-detail.md#7-cloud-environments-に-claude-による設定とほかの組織のキーの許可が載った) ([日本語](https://code.claude.com/docs/ja/cloud-environments#set-environment-variables) / [English](https://code.claude.com/docs/en/cloud-environments#set-environment-variables)):  
  `cloud-environments` の 72 行（追加 61・削除 11）。Claude に環境を設定させる h3 と、ほかの組織の API キーを許す h4 ができました。2 回載っているページで、2 つ目も同じ変更です
- [**コストと使用状況を追跡する**](./latest-detail.md#8-agent-sdkcost-tracking-で-1-回の呼び出しが複数の結果を返す場合が載った) ([日本語](https://code.claude.com/docs/ja/agent-sdk/cost-tracking#understand-token-usage) / [English](https://code.claude.com/docs/en/agent-sdk/cost-tracking#understand-token-usage)):  
  `agent-sdk/cost-tracking` の 72 行（追加 44・削除 28）。1 回の `query()` の呼び出しが `result` のメッセージを 2 つ以上返すことがあると書かれ、例のコードが最後の合計を読む形に直されました
- [**AI エージェントの安全なデプロイ**](./latest-detail.md#9-agent-sdksecure-deployment-に信頼しない作業ディレクトリーの節ができた) ([English](https://code.claude.com/docs/en/agent-sdk/secure-deployment#working-directories-you-dont-trust)):  
  `agent-sdk/secure-deployment` の 64 行（追加 62・削除 2）。利用者が選んだリポジトリーのような、信頼しないディレクトリーを `cwd` に渡すときの h2 ができました
- [**監視**](./latest-detail.md#10-monitoring-usage-に-v21349-で増える記録の説明が加わった) ([日本語](https://code.claude.com/docs/ja/monitoring-usage#interpret-higher-request-and-token-counts-after-upgrading-claude-code) / [English](https://code.claude.com/docs/en/monitoring-usage#interpret-higher-request-and-token-counts-after-upgrading-claude-code)):  
  `monitoring-usage` の 62 行（追加 38・削除 24）。v2.1.349 から記録する要求が増え、ダッシュボードの数が上がりうるという h3 ができました。`api_request` に `request_status` が加わりました
- [**HIPAA 対応組織向けに Claude Code をセットアップする**](./latest-detail.md#11-hipaa-setup-に開発者のパソコンから届く範囲を絞る節ができた) ([日本語](https://code.claude.com/docs/ja/hipaa-setup#restrict-what-claude-code-can-reach-from-a-developer%E2%80%99s-computer) / [English](https://code.claude.com/docs/en/hipaa-setup#restrict-what-claude-code-can-reach-from-a-developer%E2%80%99s-computer)):  
  `hipaa-setup` の 61 行（追加 51・削除 10）。Claude Code が開発者のパソコンで始めるプログラムの届く範囲を、管理設定で絞る h2 ができました。セッションのデータを消す手順も詳しくなりました
- [**権限モードを選択する**](./latest-detail.md#12-permission-modes-で他社クラウドの-auto-モードが-opus-46-と-sonnet-46-に広がった) ([日本語](https://code.claude.com/docs/ja/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry) / [English](https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry)):  
  `permission-modes` の 51 行（追加 29・削除 22）。Bedrock などの auto モードで Opus 4.6 と Sonnet 4.6 が使えるようになり、作業ディレクトリーの外を読むコマンドを auto モードの分類器が判断する場合が書き分けられました
- [**MCP を使用して Claude Code をツールに接続する**](./latest-detail.md#13-mcp-で-mcp-スキルの使える範囲が広がった) ([日本語](https://code.claude.com/docs/ja/mcp#where-mcp-skills-are-supported) / [English](https://code.claude.com/docs/en/mcp#where-mcp-skills-are-supported)):  
  `mcp` の 51 行（追加 29・削除 22）。MCP スキルが `claude remote-control` のサーバーモードと Desktop のローカルのセッションに広がり、組織がコネクターのスキルだけを止めるスイッチが載りました
- [**フックリファレンス**](./latest-detail.md#14-hooks-で複数のツール呼び出しの-defer-の扱いが変わった) ([日本語](https://code.claude.com/docs/ja/hooks#defer-a-tool-call-for-later) / [English](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later)):  
  `hooks` の 50 行（追加 17・削除 33）。1 つの返答の複数のツール呼び出しを `"defer"` するときの扱いが h5 になり、`WorktreeRemove` のフックの例が警告に替わりました

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `adfcbbb` の 1 回です。内容が変わったのは **124 ページ**（changelog を含む）で、新しいページはありません。以下は、大幅更新の 14 ページを除くページの変更と、changelog に加わった **v2.1.349（2026年12月16日、87 項目。Added 6・Changed 18（うち Removed 1）・Improvements 5・Bug fixes 58）** です。changelog には、「Bug fixes and reliability improvements」の 1 行だけの v2.1.350 と v2.1.351 も加わったので、changelog の各項目には版を併記しています。新着情報（whats-new）のページはありません。

**新機能**

- **Console の組織で、API キーなしのサインインをオフにできるようになった**（`authentication` の h4「Turn off sign-ins without an API key」）。Console の **Security** のページで **Allow signing in to apps without an API key** をオフにします（Admin ロールが要ります）。その後、開発者は `/login` で **Create an API key** を選び、API キーなしの既存のサインインはほとんどが 8 時間以内に切れます。`ant auth login` と、Console のアカウントでの Claude Desktop のサインインも止まります — [日本語](https://code.claude.com/docs/ja/authentication#turn-off-sign-ins-without-an-api-key) / [English](https://code.claude.com/docs/en/authentication#turn-off-sign-ins-without-an-api-key)
- **コマンドの一覧に `/notifications` と `/project` が加わった**（`commands`）。`/notifications` は、期限が近いログインやサインインが要る MCP サーバーのような、そのセッションの知らせを一覧します（v2.1.348 以降、少しずつ展開中）。`/project` は大幅更新の `settings-reference` のとおりです。`/plan open` で、そのセッションの計画をサイドバーかエディターに開けるとも載りました。導入の 6 つの使い方の段落は h3 になり、`/design-login` などの 3 つは v2.1.349 で外れた、と 1 行にまとめられています — [日本語](https://code.claude.com/docs/ja/commands#all-commands) / [English](https://code.claude.com/docs/en/commands#all-commands)
- **環境変数が 10 加わった**（`env-vars`）。Web 検索を走らせるモデルを選ぶ `CLAUDE_CODE_WEB_SEARCH_MODEL`（v2.1.349 以降）、前面のコマンドをバックグラウンドへ移すまでのミリ秒を決める `CLAUDE_CODE_AUTO_BACKGROUND_TIMEOUT_MS`（最小は `2000`）、目に見えない文字を `<U+200B>` のように示す `CLAUDE_CODE_SHOW_HIDDEN_CHARACTERS`、Google Cloud の認証情報のファイルで受け入れるホストを足す `CLAUDE_CODE_GOOGLE_CREDENTIAL_HOSTS` などです。ほかの 6 つは `ANTHROPIC_CONFIG_DIR`・`CLAUDE_CODE_DIM_BEHIND_DIALOGS`・`CLAUDE_CODE_DISABLE_EARLY_KEY_GUARD`・`CLAUDE_CODE_DISABLE_LOOPED_CROSS_CERT_DROP`・`CLAUDE_CODE_DISABLE_NESTED_SESSION_ID`・`CLAUDE_CODE_MCP_TOOL_DISCOVERY` です。`OTEL_LOG_TOOL_DETAILS` の説明も、`0` でサードパーティのプラグインとスキルの名前を隠せる形に書き直されました — [English](https://code.claude.com/docs/en/env-vars#variables)
- **クラウドのセッションからパソコンを使う機能が、Windows と Team プランに広がった**（`claude-code-on-the-web`）。これまでは Mac か Linux だけでした。Pro・Max・Ultra では、macOS と Linux なら Claude Desktop v5.11492.5 以降、x64 の Windows なら v19.28495.0 以降が要ります（Windows は少しずつ展開中）。Team では macOS か Linux の Desktop v19.28495.0 以降と、Owner が **Remote Control** と **Remote tool calling** をオンにすることが要ります。Windows では、コマンドはサンドボックスなしで走ります — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#use-a-folder-on-your-computer-from-a-cloud-session) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#use-a-folder-on-your-computer-from-a-cloud-session)
- **TypeScript の Agent SDK に引数と起動の失敗の理由が加わった**（`agent-sdk/typescript`）。`resolveSettings()` の引数で、ネイティブの Windows で `reg.exe` を起動せずにポリシーのレジストリーの値を渡す `options.readRegistryPolicy` と、`settingsDelivery` が `'initialize'` なのに stdin で送った設定を使えなかったことを示す `initialize_fields_not_delivered` です（Agent SDK v0.3.345 以降）。ほかの Agent からのメッセージを表示する h4「Render a peer message」と、タスクの通知の前置きの h4「Task notification notices」もでき、`priority` が `'now'` のメッセージには `uuid` も要ると書かれました — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#resolvesettings) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#resolvesettings)
- **Agent SDK のサブエージェントの報告の h2 ができた**（`agent-sdk/subagents` の h2「Subagent reports」）。親は最後の報告を受け取って要約することがあるので、そのまま残したいなら `prompt` のパラメーターか `systemPrompt` のオプションで頼みます。最後の報告を調べる処理の細かい規則の説明は外れました — [English](https://code.claude.com/docs/en/agent-sdk/subagents#subagent-reports)
- **Mac のローカルネットワークで `No route to host` が出る場合の h3 ができた**（`desktop-ssh-troubleshooting`）。macOS がセッションを Mac のローカルネットワークから止めることがあり、管理者がそのネットワークを Mac の許可したローカルネットワークに加えて再起動します（macOS 15.5 以降） — [日本語](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#no-route-to-host-on-a-macs-local-network) / [English](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#no-route-to-host-on-a-macs-local-network)
- **Claude apps gateway に費用のレポートの API が加わった**（`claude-apps-gateway-spend-limits`）。`GET /v1/organizations/analytics/cost` は、必須の `starting_at` から最大 31 日の費用を米ドルのセントで返し、`group_by[]` に `actor` か `rbac_group_id` を指定できます（gateway v2.1.317 以降） — [English](https://code.claude.com/docs/en/claude-apps-gateway-spend-limits#admin-api-reference)
- **設定ディレクトリーの違うセッションからのメッセージを Agent SDK のアプリで受ける方法が載った**（`cross-session-messaging`）。macOS か Linux の Agent SDK のアプリでは、SDK の `settings` オプションで `crossSessionInbound` を `accept` にします。v2.1.349 以降、アプリが `CLAUDE_CONFIG_DIR` を設定し、`user` の設定の取得元を外していると、そうしたメッセージを拒むことがあるためです — [日本語](https://code.claude.com/docs/ja/cross-session-messaging#non-interactive-sessions) / [English](https://code.claude.com/docs/en/cross-session-messaging#non-interactive-sessions)
- **自動で片付ける場所に、コネクターから保存したファイルが加わった**（`claude-directory`）。`projects/<project>.<hash>/connector-downloads/` です。`feedback/drafts/` は、廃止された下書きのフィードバックの送っていない下書き、と改められました — [English](https://code.claude.com/docs/en/claude-directory#cleaned-up-automatically)
- **`settings.local.json` に挙げたディレクトリーからスキルを読み込めるようになった**（`permissions` の h4「Load skills from a directory listed in `settings.local.json`」）。`.claude/settings.local.json` の `permissions.additionalDirectories` に挙げた、ほかの作業ディレクトリーの外のディレクトリーから、スキル・コマンド・サブエージェントを読み込みます（v2.1.349 以降）。そのディレクトリーとプロジェクトのそれぞれで、信頼のダイアログを受け入れます。プロジェクトが Git にないか、そのファイルを Git で追跡したことがあるなら、`--add-dir` を使います。`skills` と `large-codebases` の説明も、これに合わせて改められました — [日本語](https://code.claude.com/docs/ja/permissions#load-skills-from-a-listed-directory) / [English](https://code.claude.com/docs/en/permissions#load-skills-from-a-listed-directory)
- **プラグインが自分に与える権限を確かめられるようになった**（`plugins/security` の h3「Permissions warning after you install」・`plugins/cli-reference`・`plugins/measure`）。`claude plugin install` か `claude plugin enable` が `Review what <plugin> can do` を出したら、その下に、尋ねずに任意のシェルのコマンドを走らせるような広い権限が並びます。`claude plugin details` にも **Permissions** の節が加わりました（v2.1.349 以降、機能フラグの取得が要ります）。`claude plugin list --json --available` の `available` には、ほかのプロジェクトにだけ入っているプラグインも入り、`onlyInOtherProjects` と `notInSettings` の欄が付きます。`plugin-evals` では、`--plugin-dir` で読み込んだプラグインを評価する `name@inline` の対象が加わりました（v2.1.349 以降） — [日本語](https://code.claude.com/docs/ja/plugins/security#permissions-warning-after-you-install) / [English](https://code.claude.com/docs/en/plugins/security#permissions-warning-after-you-install)
- **キーボードの操作が 6 つ加わった**（`keybindings`）。最近のアーティファクトを開き直す `app:openArtifact`（Ctrl+]）、プロンプトの `ultracode` のキーワードを外すか戻す `chat:workflowKeywordToggle`（Meta+W）、選んだカスタムテーマを編集する `theme:editCustom`（Ctrl+E）、`/usage` の内訳を 24 時間か 7 日にする `settings:periodDay`（D）と `settings:periodWeek`（W）、`/skills` の一覧をトークン数で並べる `settings:sortByTokens`（T）です — [日本語](https://code.claude.com/docs/ja/keybindings#app-actions) / [English](https://code.claude.com/docs/en/keybindings#app-actions)
- **ゲートウェイの互換性ガイドに 2 つの節ができた**（`llm-gateway-protocol`）。Amazon Bedrock に転送するゲートウェイで auto モードのサーバー側の確認を保つには、InvokeModel の API か Mantle のエンドポイントに送り、Converse の API は使いません（h4）。ゲートウェイか Microsoft Foundry のモデルの名前に、実際より古いモデルの ID が入っているなら、v2.1.348 以降を使い、v2.1.347 は飛ばします（h3「Update Claude Code for custom model names」） — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#update-claude-code-for-custom-model-names) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#update-claude-code-for-custom-model-names)
- **self-hosted の環境のシークレットを置き換える h3 ができた**（`self-hosted-environments-quickstart` の h3「Replace the environment secret」）。なくしたか定期的に替えるなら、Owner が環境の **Configuration** タブで **Issue new key** を選び、新しいシークレットを配ってから古いものを取り消します。取り消したシークレットで起動した runner は、`poll auth failed` を記録して終わります — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-quickstart#replace-the-environment-secret) / [English](https://code.claude.com/docs/en/self-hosted-environments-quickstart#replace-the-environment-secret)
- **self-hosted の runner とオーケストレーターの監視が増えた**（`self-hosted-environments-reference`）。`/healthz` と `/metrics` を `127.0.0.1` だけで出す `--health-host`、最後のポーリングが成功したかを返すオーケストレーターの `GET /readyz`、API のエラーやセッションの手放しを数えるメトリクスです（いずれも v2.1.341 以降） — [English](https://code.claude.com/docs/en/self-hosted-environments-reference#runner-cli-flags)
- **mods API に名前空間を足せるようになった**（`plugins/mods/create` の h3「Add a namespace to the mods API」）。`register` の中の `engine.create` フックから名前空間を返します（例では `$.greeter.hello` を足しています）。`plugins/mods/admin` には、サブエージェントを始める `$.agent.spawn` の行と、`http.fetch` のフックが Claude Code 自身のモデルへの要求を拒むと 403 で失敗する、という注記が加わりました — [日本語](https://code.claude.com/docs/ja/plugins/mods/create#add-a-namespace-to-the-mods-api) / [English](https://code.claude.com/docs/en/plugins/mods/create#add-a-namespace-to-the-mods-api)
- **ultrareview の要件の h2 ができた**（`ultrareview` の h2「Requirements」）。API キーから切り替えるには `ANTHROPIC_API_KEY` などを外して再起動し、claude.ai で `/login` します。Team と Enterprise では v2.1.321 以降、クラウドのセッションを使えること、組織で usage credits がオンであることが要り、料金は組織に請求されます — [日本語](https://code.claude.com/docs/ja/ultrareview#requirements) / [English](https://code.claude.com/docs/en/ultrareview#requirements)
- **クラウドと Desktop のセッションでネットワークの変数を設定するときの h2 ができた**（`network-config` の h2「Network variables in cloud and Claude Desktop sessions」）。Anthropic がホストするクラウドのセッションでは、設定ファイルの `env` にあるプロキシの変数と、挙げた TLS などの変数を無視します。Desktop がプロバイダーへの接続を管理するときは、他社のプロバイダーの Code タブなら管理設定か `~/.claude/settings.json`、手元の Cowork なら管理設定に書きます — [日本語](https://code.claude.com/docs/ja/network-config#network-variables-in-cloud-and-claude-desktop-sessions) / [English](https://code.claude.com/docs/en/network-config#network-variables-in-cloud-and-claude-desktop-sessions)
- **再開のダイアログの Resume from summary が載った**（`sessions`）。保存しておいたバックグラウンドの要約から続けて、使用枠を節約します。v2.1.349 以降、Remote Control がオンなら、名前のないセッションは `mac-quiet-otter` のように claude.ai とアプリが示す名前で一覧に出ます — [日本語](https://code.claude.com/docs/ja/sessions#resume-usage-limit-dialog) / [English](https://code.claude.com/docs/en/sessions#resume-usage-limit-dialog)
- **数時間ごとに更新される `gh` のトークンでは、`/web-setup` が GitHub をつなぐページを開くようになった**（`web-quickstart`）。v2.1.349 以降は、トークンを送る確認を出さずにそのページを開きます。プロンプト欄が中央にある画面の **Repositories** のサブメニューや、**No repository** の代わりの **Start from scratch** も載りました — [日本語](https://code.claude.com/docs/ja/web-quickstart#connect-from-your-terminal) / [English](https://code.claude.com/docs/en/web-quickstart#connect-from-your-terminal)
- **`/notifications` の知らせがステータスラインの下に出る**（`statusline`）。`/notifications` を使えるセッションでは、新しい知らせがステータスラインの下に出ます — [日本語](https://code.claude.com/docs/ja/statusline#notifications-share-the-status-line-row) / [English](https://code.claude.com/docs/en/statusline#notifications-share-the-status-line-row)
- **ログインのないマシンの `claude setup-token` のトークンは、既定で Sonnet 5.5 を使う**（`model-config`）。CI の runner のような場合です。Sonnet 4.5 は Google Cloud の Agent Platform や Microsoft Foundry などで提供が終わったと改められ、Bedrock の `model` には推論プロファイルの ID も使える、と書かれました — [日本語](https://code.claude.com/docs/ja/model-config#default-model-setting) / [English](https://code.claude.com/docs/en/model-config#default-model-setting)
- Added: MCP サーバーからのイベントの購読（Pro・Max・Ultra のオプトインのベータ）（v2.1.349）
- Added: Claude Platform。Claude API のドキュメントを作業中に探す組み込みのプラグインで、Pro・Max・Ultra の対話のターミナルのセッションで使えます。`/plugin` でオフにします（v2.1.349。詳細はハイライト 5 参照）
- Added: ツールの呼び出しの途中で、MCP サーバーか claude.ai のコネクターが認証を求めたときのサインインのプロンプト（v2.1.349）
- Added: `CLAUDE_CODE_WEB_SEARCH_MODEL`。Web 検索を走らせて結果を要約するモデルを選びます（v2.1.349）
- [VSCode] Added: `claudeCode.transcriptWidth` の設定の `full`。新しい見た目で、チャットをパネルいっぱいに広げます（v2.1.349）
- [VSCode] Added: `CLAUDE_CONFIG_DIR` を設定したために `~/.claude/CLAUDE.md` が読み込まれなくなったときの、1 回だけの知らせ（v2.1.349）

**機能改善**

- **VS Code のセッションでの Claude in Chrome の確認が、モードごとに書き分けられた**（`chrome`）。Manual と Accept edits では、**Enabled by default** で開始時にブラウザーにつないだセッションなら、許していないサイトでのほとんどの操作の前に尋ねます。Auto と Bypass permissions では、ほとんどの操作の前に尋ねません（これまでは `@browser` と打つまで尋ねました）。auto モードが使えないモデルでは、Bypass permissions でも尋ねることがあります — [English](https://code.claude.com/docs/en/chrome#permission-prompts-in-vs-code-sessions)
- **対象を指定しない `/code-review` の比べる相手が書き足された**（`code-review-local`）。積み重ねたブランチでないとき、Claude Opus 5 で effort が `medium` か `high` なら、ブランチの upstream と比べ、push 済みのコミットを飛ばします。ブランチ全体を見るなら `main...my-feature` のように対象を渡します。軽微な指摘を隠す既定は v2.1.348 から VS Code・デスクトップアプリ・クラウドのセッションにも及び、プロジェクトのレビューの規則は `CLAUDE.md` ではなく `REVIEW.md` に書く、と改められました — [日本語](https://code.claude.com/docs/ja/code-review-local#choose-what-to-review) / [English](https://code.claude.com/docs/en/code-review-local#choose-what-to-review)
- **ゲートウェイの後ろで auto モードの確認が通らないときの扱いが変わった**（`auto-mode-classifier-billing`）。v2.1.337 以降、`-p`・バックグラウンドのセッション・ペインのチームメイト・Desktop のルーティン・既定の Agent SDK では、尋ねずに拒みます。直し方は、ゲートウェイにサーバーの確認を通させ、`CLAUDE_CODE_AUTO_MODE_SERVER=0` などを外して再起動する手順になりました — [日本語](https://code.claude.com/docs/ja/auto-mode-classifier-billing#stop-approval-prompts-behind-a-gateway) / [English](https://code.claude.com/docs/en/auto-mode-classifier-billing#stop-approval-prompts-behind-a-gateway)
- **アーティファクトのダウンロードと元のファイルが改められた**（`artifacts`）。Team と Enterprise の組織の人は、**Viewer** のロールでも、共有されたアーティファクトのほとんどからファイルを保存できます。元のファイルは UTF-8 の HTML だけになり、VS Code の拡張機能とクラウドのセッションでも使える、と書かれました — [日本語](https://code.claude.com/docs/ja/artifacts#offer-a-file-download) / [English](https://code.claude.com/docs/en/artifacts#offer-a-file-download)
- **SSH セッションの警告と接続の手順が改められた**（`desktop-ssh`）。リモートマシンを乗っ取った人は、切断した後も本人として動ける、と警告が強まりました。**SSH host** には `~/.ssh/config` の名前か `user@hostname` を入れ、ポート・ユーザー・鍵のファイルだけを指定する `ssh` のコマンドを丸ごと貼ることもできます — [日本語](https://code.claude.com/docs/ja/desktop-ssh#connect-to-a-remote-machine-and-start-a-session) / [English](https://code.claude.com/docs/en/desktop-ssh#connect-to-a-remote-machine-and-start-a-session)
- **リモートマシンのサインインは、メンバーが claude.ai で自分で切れると載った**（`desktop-ssh-admin`）。**Settings > Account** で切り、Desktop のものは **Claude desktop app** と表示されます — [日本語](https://code.claude.com/docs/ja/desktop-ssh-admin#ssh-sign-in-length-and-offboarding) / [English](https://code.claude.com/docs/en/desktop-ssh-admin#ssh-sign-in-length-and-offboarding)
- **プロジェクトのスレッドをパソコンで走らせる設定が、Remote Control のドロップダウンに変わった**（`claude-projects`）。**Continue and start new sessions** か **Only start new sessions** にします。スリープさせない設定も、**Keep computer awake for Claude Code** のドロップダウンの **While Remote Control is on** になりました — [日本語](https://code.claude.com/docs/ja/claude-projects#run-a-thread-on-your-own-computer) / [English](https://code.claude.com/docs/en/claude-projects#run-a-thread-on-your-own-computer)
- **チームメイトのペインの分割は、Windows では WSL の中で使う**（`agent-teams`）。tmux か iTerm2 が要り、Windows では Claude Code と tmux を WSL の中で走らせます — [日本語](https://code.claude.com/docs/ja/agent-teams#choose-a-display-mode) / [English](https://code.claude.com/docs/en/agent-teams#choose-a-display-mode)
- **エージェントビューの再起動の説明が改められた**（`agent-view`）。セッションにつないで `Session is starting` が出たら、supervisor がプロセスを始め直すのを待ちます。応答を保ちたいセッションは `Ctrl+T` で固定します — [日本語](https://code.claude.com/docs/ja/agent-view#a-session-is-slow-to-respond-after-attaching) / [English](https://code.claude.com/docs/en/agent-view#a-session-is-slow-to-respond-after-attaching)
- **他社のプロバイダーの auto モードの説明が `permission-modes` に合わせて改められた**（`feature-availability`・`claude-apps-gateway`）。表の Auto mode の行が「See note」から「✓」になり、注は、Opus 4.6 と Sonnet 4.6 に v2.1.328 以降、Haiku 5.5 に v2.1.293 以降が要る、という内容になりました。Microsoft Foundry の GitLab CI/CD も「✓」になっています。`claude-apps-gateway` の表でも、auto モードの行が同じ節を見る形になり、`/design-sync` の行から `/design-login` が外れました — [日本語](https://code.claude.com/docs/ja/feature-availability#summary-by-provider) / [English](https://code.claude.com/docs/en/feature-availability#summary-by-provider)
- **`claude-artifacts` のサーバーは許可リストなしで読み込まれると載った**（`managed-mcp`）。v2.1.337 以降のことで、拒否リストに入れても組み込みの `Artifact` ツールでの公開は止まらないことがあるので、止めるには組織でアーティファクトをオフにします — [日本語](https://code.claude.com/docs/ja/managed-mcp#servers-that-skip-the-allowlist-check) / [English](https://code.claude.com/docs/en/managed-mcp#servers-that-skip-the-allowlist-check)
- **サンドボックスの説明が改められた**（`sandbox-troubleshooting`・`sandbox-admin-config`・`sandbox-reference`・`sandbox-setup`）。AWS STS と IAM で `GetCallerIdentity` だけを署名し直す理由の行が加わりました。ネイティブの Windows では、`failIfUnavailable` を `false` にするか外すと起動はしますがサンドボックスは使えず、Git for Windows のないパソコンでは多くの場合 PowerShell が Claude の唯一のシェルになる、と書かれました。`credentials` は、ファイルの中身を隠すのではなく、読み取りを止めるものと改められています — [日本語](https://code.claude.com/docs/ja/sandbox-troubleshooting#connection-blocked-by-network-allowlist) / [English](https://code.claude.com/docs/en/sandbox-troubleshooting#connection-blocked-by-network-allowlist)
- **データの所在地を選んだ GitHub Enterprise Cloud でクラウドのセッションを使う方法が載った**（`github-enterprise-server`）。Owner が管理者のセットアップの手順で、`acme.ghe.com` のような企業のホスト名を入れます — [日本語](https://code.claude.com/docs/ja/github-enterprise-server) / [English](https://code.claude.com/docs/en/github-enterprise-server)
- **ゲートウェイがコンテキストの上限で 400 を返したときの立て直し方が変わった**（`llm-gateway-connect`）。`/rewind` で最初にエラーになったプロンプトを選んで会話を戻し、入力を消してから `/compact` を実行します。`CLAUDE_CODE_AUTO_COMPACT_WINDOW` の最小は 100,000 トークンと書かれました — [日本語](https://code.claude.com/docs/ja/llm-gateway-connect) / [English](https://code.claude.com/docs/en/llm-gateway-connect)
- **プラグインの読み込みと更新の説明が改められた**（`plugins/loading`・`plugins/install`・`plugins/host-marketplace`・`plugins/marketplace-reference`）。Desktop では、組織が求めるプラグインが、同じ名前の `--plugin-dir` か skills ディレクトリーのプラグインより先に読み込まれます。プロンプトのキャッシュを無効にする再読み込みは `/reload-plugins --force` まで待ち、古い版は同じマシンのセッションが使っていれば消しません。`claude plugin validate` には、`.mcpb-cache` の中のリンクと、ファイルのパスか配列で書いた `hooks` を見つける行が加わりました — [日本語](https://code.claude.com/docs/ja/plugins/loading#name-conflicts) / [English](https://code.claude.com/docs/en/plugins/loading#name-conflicts)
- **組み込みと同じ名前のサブエージェントの扱いが載った**（`sub-agents`）。`--trust-workspace false` の self-hosted の runner では、v2.1.349 以降、組み込みと同じ名前のプロジェクトのサブエージェントを無視します（changelog の breaking な変更）。ツールの一覧には `CodeHost` が加わりました — [日本語](https://code.claude.com/docs/ja/sub-agents#built-in-subagents) / [English](https://code.claude.com/docs/en/sub-agents#built-in-subagents)
- **対話モードの説明の手直し**（`interactive-mode`）。前面の Bash のコマンドの時間切れから `sleep` の例外が外れ、`/btw` の過去の質問の一覧はターミナルで重ねて出す表示の話に絞られました。画面の文字は `· esc to cancel` のように小文字になっています — [日本語](https://code.claude.com/docs/ja/interactive-mode#side-questions-with-%2Fbtw) / [English](https://code.claude.com/docs/en/interactive-mode#side-questions-with-%2Fbtw)
- **振る舞いの説明の手直し**: `vs-code-guide` では、サイドバーのチャットを戻す条件が「10 分以内にメッセージを送ったか Claude が答え終えた」になりました。`pr-steward-pull-requests` には、**Instructions for Steward** で **Off** を選んでいたら別の選択肢にすると **Edit** のボタンが出る、と加わりました。`self-hosted-environments-configuration` では、`CLAUDE_CODE_REMOTE_SLACK_*` を受け取らないフックが `spawn-runner` だけになりました。`server-managed-settings` では Cowork の対象が「ユーザーのマシン」になり、`eval-builder` のノイズには、レビューが隠せる軽微な指摘と前からのバグが含まれます。`prompt-caching` では、再開したとき前置きの変わらない部分をキャッシュから読む、と改められ、`hooks-guide` の `idle_prompt` はターミナルかバックグラウンドのセッションに絞られました。`managed-settings` には、埋め込むホストから来た正しくない `disableAllHooks` でもフックが止まりうる、と加わっています
- **mods の説明の手直し**（`plugins/mods/interface`・`plugins/mods/reference`・`plugins/mods/events`・`plugins/mods/api`・`plugins/mods/overview`）。Backdrop を描くのは Desktop の Code タブだけになり、mods API の呼び出しのほとんどがイベントになる、と改められました。エンジン自身の呼び出しは `next.origin` で見分けます。`cc-plugin-telemetry` を無効にしても Claude Code 自身の分析は残り、両方止めるには `DISABLE_TELEMETRY` を設定します
- **プラグインを作るときの説明の手直し**（`plugins/create`・`plugins/components`）。`.claude/` のファイルをプラグインに移した後は、`permissionMode`・`hooks`・`mcpServers`・`initialPrompt` を使うエージェントのファイルを残します（プラグインのエージェントはこれらを無視するため）。`${CLAUDE_PROJECT_DIR}` は、ふつうセッションを始めたディレクトリーと書かれました
- **Agent SDK の説明の手直し**（`agent-sdk/agent-loop`・`agent-sdk/claude-code-features`・`agent-sdk/observability`・`agent-sdk/permissions`・`agent-sdk/python`）。プロセスが落ちると `result` なしで終わることがあり、`~/.claude.json` はどの `settingSources` でも読みますが、その MCP サーバーを読み込むには `"user"` か `"local"` が要ります。`OTEL_LOG_TOOL_DETAILS=0` でサードパーティの名前を隠せること、サンドボックスの自動許可モードではインラインのスクリプトの一部の削除がコールバックに届かずに走ること、`numMatches` の数え方も書き足されました
- **Desktop の画面の変化に合わせた手直し**（`desktop-quickstart`・`desktop-wsl`）。プロンプト欄が中央にある場合の案内が加わり、WSL のディストリビューションは **Runs on** のメニューの **Other machines** から選ぶ、と改められました
- **ほかの小さな書き足し**: `claude-platform-on-aws` では、IAM のプリンシパルに API の呼び出しが要る AWS STS のアクションと、API キーを使うなら `aws-external-anthropic:CallWithBearerToken` が要る、と加わりました。`computer-use` では、macOS 27.0〜27.2 は System Settings の **Device Control and Data Access** を探す、と加わり、`costs` の `/usage-credits` は、組織が usage credits をオンにできないと出ないことがある、と書かれました
- Changed: サンドボックスのネットワークの確認。許していないサイトへのコマンドはすぐに失敗し、ターンの後にカードで尋ねます。`Ctrl+X O` でこのセッションだけ、`Ctrl+X Y` でいつも許し、Claude がやり直します（v2.1.349）
- Changed: セッションで同時に走るサブエージェントの既定の上限。20 から 64 に、メモリーが 4 GB 以下なら 32 になりました。`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` で変えられます（v2.1.349）
- Changed: 長い `sleep` を含むコマンド。止められずに走るようになり、それがすべてのプロバイダーに広がりました。時間切れか、メッセージを送ったときにバックグラウンドへ移ります（v2.1.349）
- Changed: `PostToolUse` フック。バックグラウンドに移った `sleep` 付きのコマンドからは、出力をほとんど受け取りません。`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` で避けられますが、バックグラウンドのタスクがすべてオフになります（v2.1.349）
- Changed: 対話のセッション。プロジェクトの `extraKnownMarketplaces` が設定済みのとき、その `enabledPlugins` にある、入れていないプラグインを読み込まなくなりました。入れるか `/reload-plugins` を実行します（v2.1.349）
- Changed: 起動時。マーケットプレイスをプロジェクトだけが宣言しているか、プロジェクトが独自の環境変数を設定しているとき、自分の `enabledPlugins` のプラグインをダウンロードしなくなりました。`claude plugin install` を実行します（v2.1.349）
- Changed: macOS と Linux のサンドボックスのセッション。シェルの起動ファイルを空のフォルダーで走らせるので、プロジェクトだけのエイリアスと関数は読み込まれず、Claude Desktop では変数も読み込まれません（設定の `env` を使います）（v2.1.349）
- Changed: サンドボックスのセッション。シェルが `.zshenv` のような起動ファイルをコマンドのたびに読むなら、変数を設定する Bash のコマンドをサンドボックスの外で走らせる前に尋ね、`claude -p` では拒みます（v2.1.349）
- Changed: macOS・Linux・WSL のサンドボックスの、空白で終わるパス。`allowRead` と `allowWrite` はその名前だけを開くので、余分な空白を外します（v2.1.349）
- Changed: クラウドのセッション・デスクトップアプリ・VS Code のプロンプトの提案。バックグラウンドのタスクが始めたターンが 8 回続いた後は出にくくなり、戻るまで使用量を節約します（v2.1.349）
- Changed: `/design-sync`。単独の Claude Design が終わったので、Design System のアーティファクトだけに公開します（v2.1.349）
- Changed: Claude の `git status`・`diff`・`log`。リポジトリーの中のフォルダーだけを信頼しているときは、auto モードを除いて先に尋ねます。最上位のフォルダーを信頼するか、ホームフォルダーなら `--add-dir ~` を使います（v2.1.349）
- Windows: Changed: `git` が Cygwin か MSYS2 のものなら、auto モードはコミットしていない作業があるとみなします。確かめさせるには、`PATH` で Git for Windows を先にします（v2.1.349）
- Removed: `/design-login`・`/design consent`・`/design revoke`。単独の Claude Design が終わったためです（v2.1.349）
- Self-hosted runner: Changed: （breaking）ワークスペースを信頼していないセッション。`Explore` のような組み込みと同じ名前のリポジトリーのエージェントを、そのツールとターンの上限ごと無視します。名前を変えます（v2.1.349）
- Self-hosted runner: Changed: `--release-idle-session-min`。入れ子のサブエージェントの許可のプロンプトで待っているセッションも手放します。コミットしていない変更は `post-session` フックで保存します（v2.1.349）
- [VSCode] Changed: 既定でオンの Claude in Chrome。セッションの許可モードに従い、auto と bypass のモードではブラウザーの操作の前に尋ねなくなりました（v2.1.349）
- [VSCode] Changed: 新しい見た目のプランのタブ。`claudeCode.transcriptWidth` の設定に従うので、計画を前より広く表示できます（v2.1.349）
- Improved: Anthropic に直接つないだ auto モード。サブエージェントの中で止めたコマンドについても、サブエージェントが終わった後に尋ねます（v2.1.349）
- Improved: クラウド・`-p`・Agent SDK のセッション。バックグラウンドのコマンドが 2 時間の上限に届いても、Claude は長いジョブを待ち続けるか、再開できます（v2.1.349）
- Improved: メモリー不足で止められたバックグラウンドのコマンド。Claude が始め直して、待ち続けるかジョブを再開できます（v2.1.349）
- Windows: Improved: パソコンの再起動後の Claude Code の起動の速さ（x64）（v2.1.349）
- [VSCode] Improved: 自動保存。`cat` や `head` のような簡単なシェルのコマンドで Claude がファイルを読む前と、一部の `sed` の編集の前にも保存します（v2.1.349）

**バグ修正**

- 引用符付きのヒアドキュメント（コミットメッセージなど）が `deny` か `ask` のルールのコマンドに触れているだけで、10,000 文字を超える Bash のコマンドが止められるか尋ねられる問題を修正（v2.1.349。2.1.347 で起きた不具合）
- Opus のモデルがなく `deniedModels` が Sonnet を止めていると、Amazon Bedrock と Google Cloud の Agent Platform でメッセージが失敗する問題を修正（v2.1.349。2.1.348 で起きた不具合）
- macOS と Linux でサンドボックスがオンのとき、二重引用符のシェルのエイリアスの `$PWD` が `/` に展開される問題を修正。空のフォルダーになりました。今のフォルダーには一重引用符を使います（v2.1.349。2.1.348 で起きた不具合）
- `permissions.blockReadsOutsideWorkingDirectories` がオンのとき、auto モードと plan モードがふつうのシェルのコマンドについて尋ねる問題を修正。auto モードの分類器が判断するようになりました。`Read` は外のファイルを引き続き拒みます（v2.1.349）
- 返答の途中で Claude Code が強制終了か異常終了した後、再開したセッションがコマンドや編集をもう一度走らせることがある問題を修正。すでに走ったかもしれないと Claude に伝えるようになりました（v2.1.349）
- `é` のように書いた Unicode のエスケープを、Claude Code がファイル・編集・コマンドの中で文字に変えてしまう問題を修正（v2.1.349）
- 席を外している間の圧縮をオフにしていたのに、戻ったときに長い会話を要約に置き換える問題を修正（anthropics/claude-code#108089）（v2.1.349）
- 再開したセッションか、フォーマッターのフックが走った後に、小さなファイルのほかの行を @ で挙げると、保存した自分の編集を Claude が上書きする問題を修正（v2.1.349）
- VS Code か Agent SDK の `forkSession()` で分けたセッションが、とても長いメッセージの後に前のメッセージを失う問題を修正（v2.1.349）
- フルスクリーンモードの外で、API のエラーの後に返答をやり直したときか、`Ctrl+O` や `/status` のような縦長のパネルを開いている間に返答が届いたときに、画面の行が欠ける問題を修正（v2.1.349）
- 巻き戻しのメニューを開いている間に打ったテキストが失われるか、メニューの選択を動かす問題を修正。メニューを閉じてプロンプトに入るようになりました（v2.1.349）
- Claude の質問への答えに貼った複数の行が、間に `�` の入った 1 行になる問題を修正（v2.1.349）
- MCP サーバーがバックグラウンドで読み込み直されると、IDE で開いているファイルか選んだ行がプロンプトから消える問題を修正（v2.1.349）
- 依頼を送った後に IDE で開いたファイルに、Claude が列で待っていた依頼を当ててしまうことがある問題を修正（v2.1.349）
- デスクトップアプリと VS Code で、引用の行で終わるメールを貼った直後に打った依頼を、Claude が無視することがある問題を修正（v2.1.349。2.1.347 で起きた不具合）
- 何もしていないプロンプトで Ctrl+C を押すと、バックグラウンドのエージェントが止まったままになる問題を修正。頼めば、`claude --resume` の後でも再開できるようになりました（v2.1.349）
- とても大きな最初のプロンプトをサブエージェントが自動の圧縮で失う問題と、別のアカウントへの `/login` が 400K の自動圧縮の枠を 1M に戻す問題を修正（v2.1.349）
- サブエージェントが、自分で始めたバックグラウンドのエージェントを止められない問題を修正（v2.1.349）
- 同時に取得した Web ページの間で、サブエージェントが事実を取り違える問題を修正（v2.1.349）
- クラウドのセッションの再起動で、始めた後に Claude に書き込んでいたバックグラウンドのエージェントが止まったままになる問題と、入れ子のエージェントと fork したスキルが最初からやり直す問題を修正（v2.1.349）
- `context: fork` のスキルが、`-p`・SDK・VS Code・デスクトップアプリ・クラウドのセッションで、最後のテキストの代わりに「Skill execution completed」か「Command completed」を返すことがある問題を修正（v2.1.349）
- `.claude/settings.local.json` の `permissions.additionalDirectories` に挙げた信頼するフォルダーから、スキルとエージェントが読み込まれない問題を修正（v2.1.349）
- 元のセッションが開いている間に、`--fork-session` の写しが元のセッションの `/goal` に取り組む問題を修正。ゴールは元のセッションに残り、写しでは新しく決められます（v2.1.349）
- Bedrock・Vertex・Foundry、API キー、最新の MCP のプロトコルのサーバーで、ツールが 1 つおかしいだけで MCP サーバーがすべてのツールを失う問題を修正（v2.1.349）
- MCP のサインインがサーバーの挙げるスコープを求めず、サーバーが拒むトークンを受け取ることがある問題を修正（v2.1.349）
- マニフェストが `args` を省くと、プラグインの `.mcpb` か `.dxt` の MCP サーバーが起動しない問題を修正（v2.1.349）
- `claude plugin test` が長いレポートの終わりを失い、合計が隠れるか、通ったテストを失敗と示すことがある問題を修正（anthropics/claude-code#103055、anthropics/claude-code#109252）（v2.1.349）
- `hooks` がファイルのパスか配列のマーケットプレイスの項目（決して読み込まれません）について、`claude plugin validate` が警告しない問題を修正（v2.1.349）
- `sandbox.autoAllowBashIfSandboxed` がオンのとき、サンドボックスの Monitor ツールのコマンドがいつも許可を求める問題を修正。Bash の許可ルールに従うようになり、いくつかの場合は尋ねることがあります（v2.1.349）
- `PreToolUse` フックが 1 つの返答の複数の呼び出しを defer したとき、`-p` と SDK のセッションでツールの呼び出しが失われる問題を修正。最初の 1 つは defer のまま残り、ほかはやり直すよう Claude に伝えます（v2.1.349）
- 同じ返答でほかのツールも呼んでいたとき、`claude -p --resume` がフックの defer したツールの呼び出しを走らせながら、結果の代わりにエラーを Claude に渡す問題を修正（v2.1.349）
- `/web-setup` が、クラウドのセッションで更新できない期限付きの GitHub CLI のトークンを送る問題を修正。代わりに GitHub をつなぐ Web ページを開きます（v2.1.349）
- 取り消したスケジュールタスクのクラウドでの実行が、失敗と表示される問題を修正（v2.1.349）
- 支払いの遅れ、終了したプラン、Claude Code のシートがない Team と Enterprise のメンバーに、組織が Claude Code を無効にしたと伝える問題を修正（v2.1.349）
- `/code-review` が `--fixx` のような打ち間違えたフラグについて何も言わない問題を修正。そのフラグの名前と、正しいフラグの一覧を示します（v2.1.349）
- バックグラウンドのセッションとエージェントビューが、更新を適用しない再起動を勧める問題を修正。更新を適用する `claude respawn` のコマンドを示すようになりました（v2.1.349）
- 止めた返答とやり直した返答、課金される auto モードの確認、バックグラウンドの要求、起動時の確認で、OpenTelemetry の `api_request` イベントが欠ける問題を修正。`request_status` が早く終わった返答に印を付けます（v2.1.349）
- OpenTelemetry の `api_request` イベントの `cost_usd` が前の試行を含む問題を修正。試行ごとにイベントがあるので、合計にはすべてのイベントを足します（v2.1.349）
- OpenTelemetry のメトリクスがバックグラウンドの要求と Claude apps gateway で切れた返答を除く問題と、`llm_request` のスパンがやり直し・失敗・中止の返答のトークンを除く問題を修正（v2.1.349）
- 一部の Claude Desktop のセッションが、管理設定の `OTEL_RESOURCE_ATTRIBUTES` なしでテレメトリーを送る問題を修正（v2.1.349）
- macOS: ホームフォルダーのプログラムを止める管理された Mac で、`rm` についての許可のダイアログが繰り返される問題を修正（v2.1.349。2.1.347 で起きた不具合）
- macOS: ふたを閉じた MacBook が短く起きるたびに同じ長い要求を送り直し、夜の間に使用量を使い切ってからターンを失敗させる問題を修正（v2.1.349）
- Linux: Claude Code がシステムのファイルの監視を使い切り、開発サーバーなどのプログラムが「No space left on device」で止まる問題を修正（v2.1.349）
- Linux: `pgrep` に `--ignore-ancestors` があるシステムの `claude -p "Run X"` で、`pgrep -f X` のループが終わらない問題と、`kill $(pgrep -f X)` が Claude Code を終わらせる問題を修正（v2.1.349）
- Remote Control: Claude の作業中に Web かモバイルのアプリから送ったスラッシュコマンドが、ターンの終わりに走らずにただのテキストとして読まれる問題を修正（v2.1.349）
- [VSCode] チャットをクリックした後に貼ったテキストが許可のプロンプトの後ろで失われ、そこで Enter を押すと要求を承認してしまう問題を修正（v2.1.349）
- [VSCode] Claude が作業中のタスクを始めて 10 分を過ぎてからウィンドウを読み込み直すか拡張機能が再起動すると、Remote Control のないサイドバーのチャットが空で戻り、タスクが止まる問題を修正（v2.1.349）
- [VSCode] 読み込み中にタブかサイドバーを隠したセッションが開き直されず、下書きを失う問題を修正（v2.1.349）
- [VSCode] サブエージェントの許可の求めに No と答えると、その作業が失われる問題を修正（v2.1.349）
- [VSCode] サイドバーに複数のチャットを開いて Anthropic Console でサインインすると、メッセージのたびにサインインのページが戻る問題を修正（v2.1.349）
- [VSCode] 会社が特定の組織を求めているとき、サインインを取り消された後のサインインの画面がブラウザーを開かないことがある問題を修正（v2.1.349）
- [VSCode] サインインしたセッションで claude.ai のコネクターが欠ける問題を修正（v2.1.349）
- [VSCode] `type` の欠落や `.mcp.json` の不正な JSON のような設定の誤りでサーバーが読み込まれなかったとき、MCP サーバーのダイアログが理由を示さない問題を修正（v2.1.349）
- [VSCode] プロジェクトかホームフォルダーに初めて加えたスキルかコマンドが、新しいサイドバーのセッションのスラッシュのメニューに出ない問題を修正（v2.1.349）
- [VSCode] 最上位の `lib` だけを除外しているのに、@ のメンションの一覧が `src/lib` のような入れ子のフォルダーを隠す問題と、マルチルートのワークスペースでフォルダー自身の `files.exclude` を無視する問題を修正（v2.1.349）
- [VSCode] 読み込み中か開けなかった後にクラウドのセッションをもう一度クリックすると、余分なタブや重複が出る問題を修正（v2.1.349）
- [VSCode] ほかのプロジェクトにだけ入っているプラグインに、Plugins のダイアログが Install のボタンを出さない問題を修正（v2.1.349）
- [Claude Code on the web] 30 KB を超えて出力した失敗したコマンドの、出力の終わりを Claude が見落とす問題を修正（v2.1.349）

**その他**

- **changelog の 1 行だけのリリース**: v2.1.350 と v2.1.351（どちらも 2026年12月16日）は「Bug fixes and reliability improvements」の 1 行だけで、個別の項目はありません
- **下書きのフィードバックの廃止に伴う手直し**: `data-usage` からは、下書きを手元に貯めて確かめる段落と、`/feedback` と同じ経路で送るという一文が外れました。`commands` の `/feedback` も、下書きの一覧を開く説明が外れています（ハイライト 4）
- **Desktop のスケジュールタスクの古いダイアログの説明が外れた**: `desktop-scheduled-tasks` から h3「Dialog with Only on this computer at the top」が外れました
- **Desktop のルーティンの古いダイアログの説明が外れた**: `routines` から h4「Dialog with Repositories and Environment in the main view」が外れ、Desktop の **Code** タブのサイドバーの **Scheduled** から作る入口が載りました
- **自動メモリーの説明が減った**: `memory` からは、自動メモリーはマシンごとで、同じリポジトリーの worktree とサブディレクトリーで共有する、という段落が外れ、`/memory` は **Open auto-memory folder** を選ぶ形になりました。`glossary` からは、`MEMORY.md` の最初の 200 行か 25 KB を読み込む、という一文が外れています
- **MCP の発見のキャッシュの説明から「最初の呼び出しでつなぐ」が外れた**: `agent-sdk/mcp`・`cli-reference`・`headless`・`sub-agents` では、キャッシュしたツールの一覧を持つサーバーは最初のツールの呼び出しでつなぐ、という説明が外れました。`cli-reference` の `claude respawn` も「会話はそのまま」の言い方が外れています
- **Claude が自分のドキュメントを調べる話の手直し**: `common-workflows` では、今のドキュメントから答えを得るには Claude Code のドキュメントを確かめるよう頼む、という形になり、`troubleshooting` からは、Claude はドキュメントに組み込みでアクセスできる、という一文が外れました
- **リンクと呼び名の付け替え**: `fast-mode` の Console の設定先が **Capabilities > Claude Code** になり、`worktrees` のフックのリンクが `hooks#worktreeremove` に替わりました。`platforms` の Remote Control は「Start or drive a session」になり、`data-usage` では「Developer Partner Program」が「Development Partner Program」に改められています
- **そのほかの言い換え**: `admin-setup`（Zero Data Retention の行）・`code-mode`（前提から Zero Data Retention が外れ、HIPAA の組織向けの行が加わった）・`features-overview`・`plugins/org`・`plugins/troubleshooting` は、数文の手直しや削除です
- **字句の手直し**: `advisor`・`agent-sdk/custom-tools`・`analytics`・`checkpointing`・`debug-your-config`・`fullscreen`・`plugins/code-intelligence`・`plugins/overview`・`plugins/publish`・`self-hosted-environments`・`terminal-config` は数語の言い換えです。`setup` では、インストールのコードブロックに 14 回重なっていた `theme={null}` が 1 回に戻りました（表示には関わりません）

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-15.md](./archives/latest/2026-12-15.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-15.md](./archives/latest-detail/2026-12-15.md)

<!--
base_commit: a66ae0823795634c1feac487101bda681fc005bf
head_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
generated_at_full: 2026-12-17T15:24:05+09:00
-->
