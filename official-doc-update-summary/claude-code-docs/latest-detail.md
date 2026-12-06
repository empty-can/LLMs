---
対象期間: 2026年12月04日 〜 2026年12月05日
作成日: 2026-12-05
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、前回 changelog の v2.1.337 にだけ載っていた変更の多くが通常のページに載った回です。auto モードが確かめられなかった操作の扱い（`auto_mode_unchecked` と `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR`）、SDK のタスク通知の `duration_ms` と `unfinished_at_resume`、セルフホストのランナーの `ready_idle_sessions` が載り、GitHub Enterprise Server の GitHub App にはマージキューの権限と 5 つのイベントが加わりました**。差分に現れたのは 17 ページで、50 行以上変わった大幅更新のページはありません（最も多いのは `agent-sdk/typescript` の 27 行）。新規ページと新着情報のページはなく、`llms.txt` と changelog は変わっていません。`llms-full.txt` の生の差分は追加 53・削除 20 で、総行数は 139,731 行から 139,764 行になりました。

主要なものを以下に挙げます。

1. auto モードが安全の確認の判定なしに拒んだ呼び出しの印 `auto_mode_unchecked` と、`is_error` を false に保つ `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR` が SDK と環境変数のページに載った
2. SDK のタスク通知に、シェルのコマンドの実行時間 `duration_ms` と、再開時に終わりの記録がないタスクを閉じた理由 `unfinished_at_resume`（と `task_type`）が載った
3. セルフホストのランナーで、走らせるもののないまま読み込まれた再開セッションを `--release-idle-session-min` で手放せることと、それを数える `ready_idle_sessions` のメトリクスが載った（v2.1.337 以降）
4. GitHub Enterprise Server の GitHub App に Merge queues の権限が加わり、購読するイベントが 6 つから 11 になった（h3「Update an existing app」もできた）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**auto モードが確かめられなかった操作の扱いが SDK と環境変数のページに載った**](#1-auto-モードが確かめられなかった操作の扱いが-sdk-と環境変数のページに載った):  
  `agent-sdk/typescript` の `SDKPermissionDenial` に `auto_mode_unchecked`（`"no_check_in_session"` か `"no_verdict"`）が加わり、これを持つ拒否があると `success` の result でも `is_error: true` になりうる、と載りました。`env-vars` には、`is_error` を false に保つ `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR` の行ができています
2. [**SDK のタスク通知に実行時間と再開時の終了理由が載った**](#2-sdk-のタスク通知に実行時間と再開時の終了理由が載った):  
  TypeScript の `SDKTaskNotificationMessage` に `duration_ms`・`task_type` と `reason` の値 `unfinished_at_resume` が加わりました。Python の `TaskNotificationMessage` でも、シェルのコマンドの実行時間を `message.data.get("duration_ms")` で読めると載っています
3. [**セルフホストのランナーで走らせるもののないセッションの扱いが載った**](#3-セルフホストのランナーで走らせるもののないセッションの扱いが載った):  
  `self-hosted-environments-reference` に、走らせるもののないまま読み込まれた再開セッションに `--release-idle-session-min` を当てうること、そうしたセッションを数える `claude_code_self_hosted_runner_ready_idle_sessions`、元に戻す `CLAUDE_CODE_DISABLE_BOOT_IDLE_REPORT` が載りました（v2.1.337 以降）
4. [**GHES の GitHub App にマージキューの権限とイベントが加わった**](#4-ghes-の-github-app-にマージキューの権限とイベントが加わった):  
  `github-enterprise-server` の権限の表に Merge queues（Read）の行が加わり、ガイド付きのセットアップで作るアプリが購読するイベントは `merge_group`・`push`・`release` などを足して 11 になりました。既存のアプリの更新の段落は h3「Update an existing app」になっています
<!-- light:highlight-list:end -->

## 1. auto モードが確かめられなかった操作の扱いが SDK と環境変数のページに載った

**`agent-sdk/typescript` の `SDKPermissionDenial` 型に、省略可能なフィールド `auto_mode_unchecked?: "no_check_in_session" | "no_verdict"` が加わりました。** Agent SDK v0.3.337 以降が要ります。auto モードが、安全の確認の判定なしに呼び出しを拒んだ理由を表します。

- **`no_check_in_session`**: そのセッションでは確認が走らない
- **`no_verdict`**: 確認がこの呼び出しに判定を返さなかった
- **`is_error` との関係**: `permission_denials` 配列にこのフィールドを持つ項目があると、`success` の result メッセージでも `is_error: true` になることがあります。`is_error` を false に保つには、環境変数 `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR` を `1` にします
- **`SDKResultMessage` の説明**: `request_sent_wall_ms` と `first_content_frame_ms` が付く条件から「`is_error` が false の」という限定が外れ、それぞれ「`user_message_uuid` と一緒に、API の要求を送ったターンの success の result にだけ付く」「success の側にだけ付く」になりました

**`env-vars` の表に `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR` の行ができました。** `1` にすると、auto モードが操作を確かめられないまま `claude -p` か Agent SDK の実行が終わっても、`success` の result の `is_error` が false に保たれます。ただし、テキストか JSON の出力では、auto モードの安全の確認がそのセッションで走らないと、`claude -p` は終了コード 1 で終わることがあります。Claude Code はこの変数を起動時の環境からだけ読み（`settings-reference` の「Variables Claude Code ignores in `env`」の一覧にも加わりました）、Claude Code v2.1.337 以降が要ります。

この変更は changelog の v2.1.337 に「auto モードが操作を確かめられなかったとき、`claude -p` と SDK の実行が `is_error: true` と exit 1 で終わる」として載っていたもので、前回の時点では通常のページに対応する記述がありませんでした。

- [Agent SDK リファレンス - TypeScript - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/typescript#sdkpermissiondenial)
- [Agent SDK reference - TypeScript - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/typescript#sdkpermissiondenial)
- [環境変数 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/env-vars#variables)
- [Environment variables - Claude Code Docs (English)](https://code.claude.com/docs/en/env-vars#variables)

## 2. SDK のタスク通知に実行時間と再開時の終了理由が載った

**`agent-sdk/typescript` の `SDKTaskNotificationMessage` 型が改められました。** `reason` は `"worker_restart" | "unfinished_at_resume"` になり、`task_type?: string` と、`usage` オブジェクトの外の `duration_ms?: number` が加わっています。

- **`duration_ms`**: シェルのコマンドが走った時間です。始められなかったコマンドのように時間を測れなかったものでは、Claude Code はこのフィールドを省きます。Agent SDK v0.3.334 以降が要ります
- **`reason` の説明の書き直し**: 再開した Claude Code のプロセスが、前のプロセスのタスクを閉じた理由を表す、という書き方になりました（Agent SDK v0.3.273 以降）。`worker_restart` は、Remote Control のセッションか、セルフホストのランナーのものを含むクラウドのセッションで、タスクを走らせていたプロセスが再起動したことを表し、status は `"stopped"` です
- **`unfinished_at_resume`**: 再開した記録にタスクの終わりの記録がないことを表し、status は `"stopped"` か `"failed"` です。この理由のとき `task_type` は、サブエージェントなら `"local_agent"`、ワークフローなら `"local_workflow"` で、Bash のコマンドと Monitor の監視では付きません。Agent SDK v0.3.337 以降が要ります
- **外れた記述**: `reason` を設定するのは claude.ai を通じてつながるセッションだけで、ローカルの `query()` の呼び出しでは設定しない、という文は外れました

**`agent-sdk/python` の `TaskNotificationMessage` にも段落が加わりました。** シェルのコマンドが走った時間は、通知の `data` の dict から `message.data.get("duration_ms")` でミリ秒として読みます。時間を測れなかったコマンドでは CLI がこのキーを省き、Claude Code v2.1.334 以降が要ります。

- [Agent SDK リファレンス - TypeScript - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/typescript#sdktasknotificationmessage)
- [Agent SDK reference - TypeScript - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/typescript#sdktasknotificationmessage)
- [Agent SDK リファレンス - Python - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/python#tasknotificationmessage)
- [Agent SDK reference - Python - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/python#tasknotificationmessage)

## 3. セルフホストのランナーで走らせるもののないセッションの扱いが載った

**`self-hosted-environments-reference` に、走らせるもののないまま読み込まれた再開セッションについての記述が 3 か所加わりました。** どれも v2.1.337 以降の挙動で、メトリクスはランナーと子プロセスの両方に v2.1.337 以降が要ります。

- **`--startup-timeout-min`**（「Runner CLI flags」）: v2.1.337 以降では、`--release-idle-session-min` の上限のほうが先に来るなら、走らせるもののないまま読み込まれた再開セッションにランナーがそちらを当てることがあります
- **`CLAUDE_CODE_DISABLE_BOOT_IDLE_REPORT`**（「Environment-variable-only settings」）: `1` にすると、走らせるもののない再開セッションを手放すのに、短い `--release-idle-session-min` でなく `--startup-timeout-min` の上限を使います。このとき `ready_idle_sessions` のメトリクスは `0` のままです
- **`claude_code_self_hosted_runner_ready_idle_sessions`**（「Prometheus metrics」）: `initializing_sessions` に数えられるセッションのうち、走らせるもののないまま読み込まれたものの数です。ユーザーがメッセージを送らずに開いた一時停止中のセッションが例に挙がっています

**`self-hosted-environments-configuration` の「Wrapper scripts」にも `CLAUDE_RUNNER_REPORT_READY_IDLE` の行ができました。** ランナーがこの変数を `1` にして、セッションが走らせるもののないまま読み込まれたことを子プロセスに報告させます。ラッパーが子プロセスの環境を作り直すならこの変数も引き継がないと、`ready_idle_sessions` のメトリクスが `0` のままになります。

changelog の v2.1.337 には「Self-hosted runner: 走らせるもののないまま開き直したセッションを、`--release-idle-session-min` のほうが早ければその時点で手放す。そうしたセッションを `ready_idle_sessions` のメトリクスが数える」という項目が載っていました。

- [セルフホスト環境リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/self-hosted-environments-reference#runner-cli-flags)
- [日本語](https://code.claude.com/docs/ja/self-hosted-environments-reference#runner-cli-flags) / [Self-hosted environments reference - Claude Code Docs (English)](https://code.claude.com/docs/en/self-hosted-environments-reference#runner-cli-flags)
- [セルフホストされた環境でセッションをカスタマイズする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/self-hosted-environments-configuration#wrapper-scripts)
- [Customize sessions in self-hosted environments - Claude Code Docs (English)](https://code.claude.com/docs/en/self-hosted-environments-configuration#wrapper-scripts)

## 4. GHES の GitHub App にマージキューの権限とイベントが加わった

**`github-enterprise-server` の「GitHub App permissions」の表に Merge queues の行が加わりました。** アクセスは Read で、マージキューのコミットを読むことと `merge_group` のイベントを受け取ることに使います。

- **購読するイベント**: これまでは「アプリは `pull_request`・`issue_comment`・`pull_request_review_comment`・`pull_request_review`・`check_run`・`status` を購読する」の 6 つでしたが、「ガイド付きのセットアップで作るアプリは」という書き方になり、`pull_request_review_thread`・`push`・`check_suite`・`merge_group`・`release` を足した 11 になりました
- **使えない GHES の場合**: GHES のインスタンスが Merge queues の権限か `merge_group` のイベントを提供していなければ、手動のセットアップ（「Manual setup」）でアプリを作り、その両方を省きます。クラウドのセッション・Code Review・Claude Security・プラグインのマーケットプレイスは、それらがなくても動きます
- **h3「Update an existing app」**: GitHub はマニフェストをアプリを作るときにしか当てないので、前の版のマニフェストで作ったアプリは作ったときの権限とイベントのままである、という既存の段落が、この見出しの下に置かれました。見出しマップにもこの見出しが加わっています

- [Claude Code と GitHub Enterprise Server - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/github-enterprise-server#github-app-permissions)
- [Claude Code with GitHub Enterprise Server - Claude Code Docs (English)](https://code.claude.com/docs/en/github-enterprise-server#github-app-permissions)
- [Claude Code と GitHub Enterprise Server - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/github-enterprise-server#update-an-existing-app)
- [Claude Code with GitHub Enterprise Server - Claude Code Docs (English)](https://code.claude.com/docs/en/github-enterprise-server#update-an-existing-app)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のまま変わらず、`llms-full.txt` の `Source:` の行も 225 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
（今回の対象期間に大幅更新されたページはありません。最も多いのは `agent-sdk/typescript` の 27 行（追加 22・削除 5）で、`errors` の 10 行（追加 7・削除 3）、`github-enterprise-server` の 5 行（追加 4・削除 1）が続き、どれも 50 行に届きません）
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。今回は 2 回載るページにも changelog にも変化がなく、ページの並びの変化も、内容がそのまま移ったページもありません。

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません（440 行・URL 220 のまま）。対象期間の取り込みは `4005541` の 1 回です。`llms-full.txt` で差分に現れたのは **17 ページ**で、合計は追加 53・削除 20 です（生の差分と一致します）。changelog のページは変わっておらず、最新は前回と同じ v2.1.337 です。以下はこれらのページの変更で、新着情報（whats-new）のページはありません。

**新機能**

- `SDKPermissionDenial` の `auto_mode_unchecked` と環境変数 `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR`（`agent-sdk/typescript`・`env-vars`・`settings-reference`。詳細はハイライト 1 参照）
- SDK のタスク通知の `duration_ms`・`unfinished_at_resume`・`task_type`（`agent-sdk/typescript`・`agent-sdk/python`。詳細はハイライト 2 参照）
- セルフホストのランナーの `ready_idle_sessions` のメトリクスと `CLAUDE_CODE_DISABLE_BOOT_IDLE_REPORT`・`CLAUDE_RUNNER_REPORT_READY_IDLE`（`self-hosted-environments-reference`・`self-hosted-environments-configuration`。詳細はハイライト 3 参照）
- GHES の GitHub App の Merge queues の権限と追加のイベント（`github-enterprise-server`。詳細はハイライト 4 参照）
- **ストリームの破損の検査を切る環境変数が載った**（`env-vars` の「Variables」）。`CLAUDE_CODE_DISABLE_STREAM_DAMAGE_CHECK` を `1` にすると、ストリームのイベントの名前が壊れているか欠けているときにストリーミングの返答を失敗させる検査が止まります。検査を切ると、ツールの呼び出しが不完全な入力で走ることがあります。Claude Code v2.1.337 以降が要ります — [日本語](https://code.claude.com/docs/ja/env-vars#variables) / [English](https://code.claude.com/docs/en/env-vars#variables)
- **`McpServerProvenance` に `built_in` が加わった**（`agent-sdk/typescript` の「`McpServerProvenance`」）。値は `true` か未設定で、フックの入力では、Desktop アプリか VS Code の拡張機能がセッションを始め、そのサーバーを自分のものとして示していることを表します。Agent SDK v0.3.337 以降が要ります — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#mcpserverprovenance) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#mcpserverprovenance)
- **エラーの一覧に 6 つの行ができた**（`errors` の「Find your error」）。次のメッセージの行です — [日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)
  - `The request to <model> failed with HTTP <status>, so auto mode cannot determine the safety of...`（「Server errors」の auto モードの節を指します）
  - `Something on the network between this self-hosted runner and Anthropic may be blocking auto mode's safety check`（`auto-mode-classifier-billing` の「Make the session eligible」を指します）
  - Remote Control の `Didn't start session <id>` に `(its folder was picked on claude.ai)` が続くもの、またはタイトルが `Couldn't start —` で始まり選んだフォルダーに触れるセッション（メッセージかタイトルが直し方を示していればそれに従い、なければサブフォルダーを選ばずに新しいセッションを始めます）
  - VS Code の `Your message was too long to send to Claude in full, so it was saved to a file for Claude to read.`（Claude の答えがメッセージで尋ねたことをすべて扱っているか確かめます）
  - `Computer use is disabled by your organization's policy` / `Couldn't verify your organization's policy for computer use` / `Computer use is off because Claude Code couldn’t read your organization’s app list`（メッセージが直し方を示していればそれに従います。Team と Enterprise の要件は `computer-use` を見ます）
  - VS Code の `Cloud sessions are unavailable while CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC is set`（クラウドのセッションは claude.ai/code で開きます）

**機能改善**

- **エージェントビューを開く `←` の確認の押下が要らなくなった**（`agent-view` の「Switch sessions without leaving the terminal」）。プロンプトを空にした直後か履歴を移動した直後に `←` を押したらもう一度押して確定する、という文が外れ、版の履歴に v2.1.337 の行（この操作でも 1 回の押下でエージェントビューが開く。それより前は 2 回目の押下で確定した）が加わりました。前回のサマリで、changelog の v2.1.337 にあるのにこのページに旧記述が残っている、と書いた箇所です — [日本語](https://code.claude.com/docs/ja/agent-view#switch-sessions-without-leaving-the-terminal) / [English](https://code.claude.com/docs/en/agent-view#switch-sessions-without-leaving-the-terminal)
- **GitHub の API のホストが接続先の一覧に載った**（`network-config` の「Network access requirements」）。`api.github.com` は、PR のレビューの状態と、`github.com` のリポジトリについての auto モードのリポジトリの公開範囲の確認に使います。任意で、このホストを塞ぐと Claude Code はこれらの確認なしで動きます — [日本語](https://code.claude.com/docs/ja/network-config#network-access-requirements) / [English](https://code.claude.com/docs/en/network-config#network-access-requirements)
- **`reuse` の `false` の意味が明確になった**（`approvals-policy` の「`reuse`」）。何も保持しない、は「push がルールのファイルのいずれかを変えた時点で、何も保持しない」になりました — [日本語](https://code.claude.com/docs/ja/approvals-policy#reuse) / [English](https://code.claude.com/docs/en/approvals-policy#reuse)
- **会話で述べた承認の及ぶ範囲の言い回しが改められた**（`permission-modes` の「Approvals you state in conversation」）。「承認は 1 つの破壊的な操作に及ぶ」という項目になり、Claude が後で同じ操作をまた試みると、承認を継続的なものとして与えていない限り分類器がまた塞ぐことがある、という書き方になりました（これまでは、後の操作はまた塞がれる、でした） — [日本語](https://code.claude.com/docs/ja/permission-modes#approvals-you-state-in-conversation) / [English](https://code.claude.com/docs/en/permission-modes#approvals-you-state-in-conversation)
- **`hard_deny` の説明が「無条件に塞ぐ」から「最初に塞ぐ」になった**（`auto-mode-config` の「Override the block and allow rules」）。ユーザーの意図と `allow` の例外が当たらない点は変わりません — [日本語](https://code.claude.com/docs/ja/auto-mode-config#override-the-block-and-allow-rules) / [English](https://code.claude.com/docs/en/auto-mode-config#override-the-block-and-allow-rules)
- **auto モードの確認の失敗の説明から 1 段落が外れた**（`errors` の「Auto mode cannot determine the safety of an action」）。どの分類にも当たらないときは括弧の分類なしで出る、Amazon Bedrock（Mantle のエンドポイントを含む）では AWS のアカウントがモデルを呼べないときにも出て再試行のたびに繰り返す、という段落です — [日本語](https://code.claude.com/docs/ja/errors#auto-mode-cannot-determine-the-safety-of-an-action) / [English](https://code.claude.com/docs/en/errors#auto-mode-cannot-determine-the-safety-of-an-action)
- **Usage Policy の拒否の説明が改められた**（`errors` の「Usage Policy refusal」）。「確認は最新のプロンプトだけでなく会話全体を評価するので、同じセッションで新しいメッセージを送るとたいてい同じ拒否が起きる」は、「警告された内容が会話に残っている間は、`--continue` か `--resume` で再開した後も含め、次のメッセージで同じ拒否が出ることがある」になりました — [日本語](https://code.claude.com/docs/ja/errors#usage-policy-refusal) / [English](https://code.claude.com/docs/en/errors#usage-policy-refusal)
- **再開したセッションが復元する会話の履歴の説明が短くなった**（`sessions` の「What a resumed session restores」）。コンパクションしたセッションが `Conversation compacted` の行で開く、という文と、最後のコンパクションが要約したメッセージは読み込み直さない、という文が外れました — [日本語](https://code.claude.com/docs/ja/sessions#what-a-resumed-session-restores) / [English](https://code.claude.com/docs/en/sessions#what-a-resumed-session-restores)

**その他**

- **サンドボックスの外での再試行のプロンプトのタイトルの書き方**（`sandboxing` の「The unsandboxed retry escape hatch」と「Run commands outside the sandbox with `excludedCommands`」）。タイトルが「Bash command (unsandboxed)」であると書く代わりに、タイトルに「unsandboxed」が入る、という書き方になりました — [日本語](https://code.claude.com/docs/ja/sandboxing#the-unsandboxed-retry-escape-hatch) / [English](https://code.claude.com/docs/en/sandboxing#the-unsandboxed-retry-escape-hatch)
- **iOS シミュレーターのペインの権限の説明から 1 文が外れた**（`desktop-ios-simulator` の「Allow a device the first time」）。デバイスでの Claude の操作はペインでのユーザーのクリックと同じ信頼を持ち、シミュレートしたデバイスにしか触れないので、computer use が要る macOS のアクセシビリティと画面収録の権限は要らない、という文です — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#allow-a-device-the-first-time) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#allow-a-device-the-first-time)
- **言い回しの整理**: `sub-agents`（「What loads at startup」で、メインの会話が持つのは「完全な CLAUDE.md」から「CLAUDE.md」に）、`agent-sdk/typescript`（`SDKUserMessage` の `structuredContentOmitted` の説明から、オブジェクトが落とされたのか送られなかったのかを見分けられる、ほかのメンバーは残り Claude が受け取るものは変わらない、という文が外れた）などです
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月04日 23:18:04 UTC から 2026年12月05日 18:02:40 UTC に替わったほか、`github-enterprise-server` の「Update an existing app」の見出しが加わりました（7,061 行から 7,062 行）。これは `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しも、この 1 つが加わっただけです（6,476 から 6,477）。

**参考リンクについて**: 日本語版は、差分に現れた 17 ページの HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・メッセージなど。base と head の `llms-full.txt` で数が違うもの）が英語版と同じだけあるかです。`auto_mode_unchecked`・`no_check_in_session`・`no_verdict`・`unfinished_at_resume`・`task_type`・`v0.3.334`・`v0.3.337`・`message.data.get("duration_ms")`・`CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR`・`CLAUDE_CODE_DISABLE_STREAM_DAMAGE_CHECK`・`ready_idle_sessions`・`CLAUDE_CODE_DISABLE_BOOT_IDLE_REPORT`・`CLAUDE_RUNNER_REPORT_READY_IDLE`・`merge_group`・見出し「Update an existing app」の id・`api.github.com`・`built_in`、`errors` の新しい行のメッセージなどの数は、英語版と一致しました。字句の数で判断できない節（`agent-view` の `←` の確認の文、`approvals-policy` の `reuse` の `false`、`permission-modes` の承認の範囲、`auto-mode-config` の `hard_deny`、`errors` の Usage Policy の拒否、`sessions` の会話の履歴、`sandboxing` のプロンプトのタイトル、`desktop-ios-simulator` の外れた文、`sub-agents` の CLAUDE.md）は日本語版の本文で確かめ、どれも変更後の内容になっていたので、本サマリでリンクした節にはすべて日本語版を付けています。`agent-sdk/typescript` の `SDKUserMessage` の言い回しは日本語版を確かめていないため、リンクを付けていません。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-04.md](./archives/latest/2026-12-04.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-04.md](./archives/latest-detail/2026-12-04.md)

<!--
base_commit: 52b8e625f0f492bcb258487e6afa0601831f900c
head_commit: 4005541d823847dd669939adc5e534dd5ceef571
generated_at_full: 2026-12-06T15:04:55+09:00
-->
