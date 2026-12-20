---
対象期間: 2026年12月18日 〜 2026年12月19日
作成日: 2026-12-19
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、advisor ツールが非推奨になり 2027年1月に止まることが 9 ページに書き込まれ、plan モードでは、2027年2月16日から一部のセッションで分類器の確認の代わりに許可のプロンプトが出うることが新しい節になりました**。差分に現れたのは 21 ページで、50 行以上変わった大幅更新のページはありません（最も多いのは `permission-modes` の 23 行）。新規ページと新着情報のページはなく、`llms.txt` と changelog は変わっていません。`llms-full.txt` の生の差分は追加 105・削除 54 で、総行数は 146,589 行から 146,640 行になりました。

主要なものを以下に挙げます。

1. advisor ツールが非推奨になり、2027年1月5日（UTC）から順に止まる。止まった後も使うには、v2.1.353 以降で `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` を設定する
2. plan モードで、2027年2月16日から、クラウドのプロバイダーなどのセッションでは auto モードの分類器の確認の代わりに許可のプロンプトが出うる（v2.1.348 以降。新しい h3）
3. PR Steward を self-hosted の環境で走らせる runner に、2027年2月16日から Claude Code v2.1.345 以降が要る
4. Claude Security のシェルからのスキャンで、サンドボックスが対応するサインインの方法が載り、GitHub Actions のジョブで固定する版が 0.13.1 になった
```

## ハイライト

1. [**advisor ツールが非推奨になり 2027年1月に止まる**](./latest-detail.md#1-advisor-ツールが非推奨になり-2027年1月に止まる):  
  `advisor` の注記が「experimental」から「deprecated」になり、止まる日付の警告が加わりました。サブスクリプションと Anthropic Console のアカウントでは 2027年1月5日（UTC）に止まり、その後も使うには v2.1.353 以降で `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` を設定します。設定・フラグ・コマンド・用語集など 9 ページが改められました
2. [**plan モードで 2027年2月16日から許可のプロンプトが分類器の確認に代わりうる**](./latest-detail.md#2-plan-モードで-2027年2月16日から許可のプロンプトが分類器の確認に代わりうる):  
  `permission-modes` に h3 ができ、その日から v2.1.348 以降では、クラウドのプロバイダーか Claude apps gateway・機能フラグの取得をオフにしたセッション・テレメトリーがオフの VS Code の拡張機能で、分類器が確認していたシェルのコマンドの承認を求められることがある、と書かれました。SDK の 2 ページと `settings-reference` も合わせて改められています
3. [**PR Steward の self-hosted の runner に 2027年2月16日から v2.1.345 以降が要る**](./latest-detail.md#3-pr-steward-の-self-hosted-の-runner-に-2027年2月16日から-v21345-以降が要る):  
  `pr-steward-setup` の self-hosted の環境の節に注記が加わり、その日までに「Update runners for auto mode」の手順に従うよう書かれました。節の後ろにあった runner の更新と `CLAUDE_CODE_AUTO_MODE_SERVER` の注記も、この注記の中に移っています
4. [**Claude Security のサンドボックスのサインインの一覧と GitHub Actions の 0.13.1**](./latest-detail.md#4-claude-security-のサンドボックスのサインインの一覧と-github-actions-の-0131):  
  `claude-security` のシェルからのスキャンに、サンドボックスで使えるサインインと、Linux ではセッションでのスキャンに回すサインインの一覧が加わりました。GitHub Actions のジョブは、各 `claude-security` のステップの `uses:` で 0.13.1 のコミットを指す形になっています

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のまま変わらず、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）

## 大幅に更新されたページ

（今回の対象期間に大幅更新されたページはありません。最も多いのは `permission-modes` の 23 行（追加 20・削除 3）で、`env-vars` の 21 行（追加 11・削除 10）、`claude-security` の 20 行（追加 18・削除 2）が続き、どれも 50 行に届きません）

## 軽微な更新

今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません（467 行・URL 238 のまま）。対象期間の取り込みは `51a7aa3` の 1 回です。`llms-full.txt` で差分に現れたのは **21 ページ**で、合計は追加 105・削除 54 です（生の差分と一致します）。changelog のページは変わっておらず、最新は前回と同じ v2.1.353 です。以下はこれらのページの変更で、新着情報（whats-new）のページはありません。

**新機能**

- advisor を止まった後も使う `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` と、`errors` の advisor の行（`advisor`・`env-vars`・`errors`。詳細はハイライト 1 参照）
- plan モードの 2027年2月16日からの許可のプロンプトの h3（`permission-modes`。詳細はハイライト 2 参照）
- Claude Security のサンドボックスが対応するサインインの一覧（`claude-security`。詳細はハイライト 4 参照）

**機能改善**

- advisor の非推奨化に合わせた手直し（`settings-reference`・`cli-reference`・`commands`・`glossary`・`feature-availability`・`model-config`。詳細はハイライト 1 参照）
- plan モードの分類器の確認の説明の手直し（`permission-modes`・`settings-reference`・`agent-sdk/permissions`・`agent-sdk/typescript`。詳細はハイライト 2 参照）
- PR Steward の self-hosted の runner の版の要件（`pr-steward-setup`。詳細はハイライト 3 参照）
- Claude Security の GitHub Actions のジョブで固定する版が 0.13.1 に（`claude-security`。詳細はハイライト 4 参照）
- **Windows のリモートのマシンで、Microsoft の OpenSSH Server 9.5 なら接続が閉じてもタスクが続くと書かれた**（`desktop-ssh` の「Leave a task running」・`desktop-ssh-admin` の「Windows remote machines」）。ほかの版かほかの SSH サーバーでは、SSH サーバーがプログラムを、それを始めた接続より長く生かすと分かっている場合を除いて、タスクの間 Desktop をつないだままにします。`desktop-ssh-admin` の表の「Tasks while Desktop is disconnected」の行も、OpenSSH Server 9.5 と、そうした SSH サーバーならタスクが続く、という形になりました — [日本語](https://code.claude.com/docs/ja/desktop-ssh#leave-a-task-running) / [English](https://code.claude.com/docs/en/desktop-ssh#leave-a-task-running)
- **`skipAutoPermissionPrompt` が v2.1.353 以降で何もしなくなった**（`settings-reference` の「`skipAutoPermissionPrompt`」と索引の行）。キーは引き続き受け付けるので、設定ファイルに残しておけます。v2.1.352 以前では、自分か組織が auto モードをオンにした後に出る 1 回だけのターミナルの案内を、`true` で飛ばします。`true` と `false` の説明は外れ、既定は「unset」とだけ書かれました。changelog の v2.1.353 の「Removed the long notice shown in the terminal the first time you switch to auto mode」に当たる記述です — [日本語](https://code.claude.com/docs/ja/settings-reference#skipautopermissionprompt) / [English](https://code.claude.com/docs/en/settings-reference#skipautopermissionprompt)
- **auto モードのサーバーの確認がないセッションに、確認がまだない地域のセッションが加わった**（`auto-mode-classifier-billing` の「When Claude Code's own classifier requests end」）。2027年2月16日から、auto モードが確認するはずの操作を自分で承認するか Claude Code が拒むセッションの一覧（h4「Sessions without the server's checks」）に、確認がまだない地域のセッションが加わりました（「Why the notice appears」を指します）。v2.1.345 以降の Claude Code が自分の分類器の要求を送らなくなるのは「どのプロバイダーでも」だ、とも加わっています — [日本語](https://code.claude.com/docs/ja/auto-mode-classifier-billing#when-the-fallback-ends) / [English](https://code.claude.com/docs/en/auto-mode-classifier-billing#when-the-fallback-ends)
- **Code Review が保護として数えるルールセットの条件が書き分けられた**（`code-review-customize` の「What counts as branch protection」）。ルールセットは、**Restrict updates** か、必須の承認が 1 つ以上の **Require a pull request before merging** のどちらかをオンにすると数えられます。新しい push で承認を取り消すか、最後の push の承認を求める設定が要るのは、既定以外のブランチだけになりました（これまでは、プルリクエストを選んだ場合はいつも要る、という書き方でした） — [日本語](https://code.claude.com/docs/ja/code-review-customize#what-counts-as-branch-protection) / [English](https://code.claude.com/docs/en/code-review-customize#what-counts-as-branch-protection)

**その他**

- **Agent Platform のページの冒頭の注記の書き直し**（`google-vertex-ai`）。Claude Models on Google Cloud (Anthropic managed) を使う場合と、Claude Desktop の **Code** タブで Agent Platform を使う場合は別の手順が要る、という書き出しになりました。どちらの Google Cloud の提供を使っているか分からないとき、の項目は、注記の末尾の一文に移っています — [日本語](https://code.claude.com/docs/ja/google-vertex-ai) / [English](https://code.claude.com/docs/en/google-vertex-ai)
- **版の注記の削除**: 古い版の「Requires Claude Code v2.1.x or later」「As of v2.1.x」などが外れました。`env-vars` の 9 つの行（`ANTHROPIC_BASE_URL`・`ANTHROPIC_FOUNDRY_AUTH_TOKEN`・`CLAUDE_BYTE_STREAM_IDLE_TIMEOUT_MS`・`CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION`・`CLAUDE_CODE_MAX_CONTEXT_TOKENS`・`CLAUDE_CODE_SKIP_AWS_CRED_CACHE`・`OTEL_LOG_ASSISTANT_RESPONSES`・`OTEL_METRICS_INCLUDE_ENTRYPOINT`・`OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES`）、`errors` の「There's an issue with the selected model」（v2.1.160）、`agent-sdk/typescript` の「Compile to a single executable」（`extractFromBunfs()` に要る Agent SDK v0.3.144）、`terminal-config` の「Input box and mode indicators」の `effortUltra`（v2.1.239）です
- **言い回しの整理**: `approvals-classifiers` の「`tools`」（フォークや外部の貢献者のプルリクエストでも、挙げた `tools` が使える、という書き方になり、作成者がそのツールの使い方を誘導する文を書ける、が別の文になった。意味は変わっていない）、`errors` の「Advisor is less capable than the current main model」（通知の文の `;` が `.` になった）、`claude-security` の「Scan from your shell」（「same report」が「scan report」に）です

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-18.md](./archives/latest/2026-12-18.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-18.md](./archives/latest-detail/2026-12-18.md)

<!--
base_commit: 961b0041e68ebfd4c1019a7ec6885b62dcacfdb9
head_commit: 51a7aa3810f5a311be9851b49f4529a545a6a16e
generated_at_full: 2026-12-20T15:09:22+09:00
-->
