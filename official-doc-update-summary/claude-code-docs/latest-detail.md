---
対象期間: 2026年12月18日 〜 2026年12月19日
作成日: 2026-12-19
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、advisor ツールが非推奨になり 2027年1月に止まることが 9 ページに書き込まれ、plan モードでは、2027年2月16日から一部のセッションで分類器の確認の代わりに許可のプロンプトが出うることが新しい節になりました**。差分に現れたのは 21 ページで、50 行以上変わった大幅更新のページはありません（最も多いのは `permission-modes` の 23 行）。新規ページと新着情報のページはなく、`llms.txt` と changelog は変わっていません。`llms-full.txt` の生の差分は追加 105・削除 54 で、総行数は 146,589 行から 146,640 行になりました。

主要なものを以下に挙げます。

1. advisor ツールが非推奨になり、2027年1月5日（UTC）から順に止まる。止まった後も使うには、v2.1.353 以降で `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` を設定する
2. plan モードで、2027年2月16日から、クラウドのプロバイダーなどのセッションでは auto モードの分類器の確認の代わりに許可のプロンプトが出うる（v2.1.348 以降。新しい h3）
3. PR Steward を self-hosted の環境で走らせる runner に、2027年2月16日から Claude Code v2.1.345 以降が要る
4. Claude Security のシェルからのスキャンで、サンドボックスが対応するサインインの方法が載り、GitHub Actions のジョブで固定する版が 0.13.1 になった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**advisor ツールが非推奨になり 2027年1月に止まる**](#1-advisor-ツールが非推奨になり-2027年1月に止まる):  
  `advisor` の注記が「experimental」から「deprecated」になり、止まる日付の警告が加わりました。サブスクリプションと Anthropic Console のアカウントでは 2027年1月5日（UTC）に止まり、その後も使うには v2.1.353 以降で `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` を設定します。設定・フラグ・コマンド・用語集など 9 ページが改められました
2. [**plan モードで 2027年2月16日から許可のプロンプトが分類器の確認に代わりうる**](#2-plan-モードで-2027年2月16日から許可のプロンプトが分類器の確認に代わりうる):  
  `permission-modes` に h3 ができ、その日から v2.1.348 以降では、クラウドのプロバイダーか Claude apps gateway・機能フラグの取得をオフにしたセッション・テレメトリーがオフの VS Code の拡張機能で、分類器が確認していたシェルのコマンドの承認を求められることがある、と書かれました。SDK の 2 ページと `settings-reference` も合わせて改められています
3. [**PR Steward の self-hosted の runner に 2027年2月16日から v2.1.345 以降が要る**](#3-pr-steward-の-self-hosted-の-runner-に-2027年2月16日から-v21345-以降が要る):  
  `pr-steward-setup` の self-hosted の環境の節に注記が加わり、その日までに「Update runners for auto mode」の手順に従うよう書かれました。節の後ろにあった runner の更新と `CLAUDE_CODE_AUTO_MODE_SERVER` の注記も、この注記の中に移っています
4. [**Claude Security のサンドボックスのサインインの一覧と GitHub Actions の 0.13.1**](#4-claude-security-のサンドボックスのサインインの一覧と-github-actions-の-0131):  
  `claude-security` のシェルからのスキャンに、サンドボックスで使えるサインインと、Linux ではセッションでのスキャンに回すサインインの一覧が加わりました。GitHub Actions のジョブは、各 `claude-security` のステップの `uses:` で 0.13.1 のコミットを指す形になっています
<!-- light:highlight-list:end -->

## 1. advisor ツールが非推奨になり 2027年1月に止まる

**`advisor` のページの冒頭の注記で、advisor ツールの説明が「experimental」から「deprecated」になり、止まる日付を示す警告が加わりました。**

- **Claude のサブスクリプションと Anthropic Console のアカウント**: 2027年1月5日（UTC）に止まります。AWS Marketplace で請求される Enterprise の組織では 2027年1月20日（UTC）です
- **Claude Platform on AWS と Claude Models on Google Cloud (Anthropic managed)**: Claude Code v2.1.353 以降で 2027年1月20日（UTC）に止まります。それより前の版で advisor をやめるには、「Turn the advisor off」に従って自分でオフにします
- **勧められる代わり**: Claude Code は advisor なしで動くよう最適化されているので、`/model` で 1 つの強いモデルを選ぶよう勧めています
- **止まった後も使うには**: 環境変数 `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` を `1` にして Claude Code を再起動します（v2.1.353 以降が要る）。`env-vars` にこの変数の行ができ、シェル・ユーザー設定・管理設定で設定し、プロジェクトとローカルの設定では無視される、と書かれました。`advisor` の「Requirements」の機能フラグの取得の項目と、`env-vars` の「Features that need feature-flag fetching」にも、Anthropic API では機能フラグがなくてもこの変数で advisor を使える、と加わっています

**ほかのページにも、非推奨の記述が加わりました。**

- **一文が先頭に付いた行**: `settings-reference` の `advisorModel`（索引の行と本文）、`cli-reference` の `--advisor`、`commands` の `/advisor` に「advisor は非推奨で、2027年1月から止まる」の一文が付き、`feature-availability` の「CLI capabilities that vary by provider」の表の Advisor にも「(deprecated)」と同じ趣旨の注記が付きました。`commands` の `/advisor` の行からは、引数なしでピッカーを開くことと、対話のターミナルのないセッションや Remote Control では引数でモデルか `off` を渡すこと（v2.1.260 以降）の記述が外れています
- **`glossary` の「Advisor」**: `/advisor` でモデルを選んでオンにする、advisor は experimental である、の 2 文が、非推奨で 2027年1月から止まる、の 1 文に置き換わりました
- **`errors`**: 「Find your error」の表に、`Advisor is deprecated` / `Advisor turned off` / `The advisor is turned off` の行ができ、`advisor` のページを指します
- **外れた記述**: `advisor` の「Enable the advisor」から、セッションの開始後に出る `Advisor Tool (experimental) is on and may use more tokens · /advisor` の通知の説明が外れました。`model-config` の「`opusplan` model setting」からも、計画の境目でモデルを切り替える代わりに、Claude が作業の途中で 2 つ目のモデルに相談する方法として advisor を案内する一文が外れています

- [advisor ツールで難しい判断をエスカレートする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/advisor)
- [日本語](https://code.claude.com/docs/ja/advisor) / [Escalate hard decisions with the advisor tool - Claude Code Docs (English)](https://code.claude.com/docs/en/advisor)
- [環境変数 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/env-vars#variables)
- [Environment variables - Claude Code Docs (English)](https://code.claude.com/docs/en/env-vars#variables)

## 2. plan モードで 2027年2月16日から許可のプロンプトが分類器の確認に代わりうる

**`permission-modes` の「Analyze before you edit with plan mode」に、2027年2月16日からの変化を説明する h3 ができました**（id は `permission-prompts-in-plan-mode`）。その日から、Claude Code v2.1.348 以降では、次のセッションで計画するとき、auto モードの分類器の確認の代わりに許可のプロンプトが出ることがあります。

- **対象のセッション**: Amazon Bedrock のようなクラウドのプロバイダーか Claude apps gateway のセッション、リポジトリーの設定ファイルの外で設定した環境変数で機能フラグの取得をオフにしたセッション、VS Code のテレメトリーの設定がオフの VS Code の拡張機能のセッション、の 3 つです
- **何が変わるか**: 分類器が確認していたシェルのコマンドの承認を求められます。組み込みの読み取り専用のコマンドと、allow のルールが承認するコマンドは、プロンプトなしで走れます。`dontAsk` モードから plan モードに入った場合は、承認の要るコマンドを Claude Code が拒みます
- **当たらない場合**（`dontAsk` モードから入る場合を除く）: auto モードから直接 plan モードに入るとき、`-p` か Agent SDK の実行で許可のプロンプトに答えるものがないとき、誰も加わっていない Desktop のスケジュールタスク、クラウドのスケジュールタスク、の 4 つです

**同じページのほかの箇所と、関係するページも書き方が改められました。**

- **`permission-modes`**: 「Analyze before you edit with plan mode」の箇条書きに「2027年2月16日から、許可のプロンプトがこの確認に代わりうる」が加わりました。「Available modes」の表の `plan` の行は「読み取りと、auto モードの分類器が確認して承認するコマンド」に、「Protected paths」の表の `plan` の行は「計画の間に分類器がコマンドを確認するときは分類器に回し、確認しないときはプロンプトを出す」になっています
- **`settings-reference` の `useAutoModeDuringPlan`**: `true` の説明が「分類器が計画の間にシェルのコマンドを確認しうる」になり、`permission-modes` の節へのリンクが付きました
- **`agent-sdk/permissions`**: 「Plan mode (`plan`)」で、計画の間の呼び出しを分類器に「送ることがある」という書き方になり、2027年2月16日から v2.1.348 以降では、クラウドのプロバイダーのようなセッションでこの確認がオフになりうる、と加わりました。そうしたセッションで `dontAsk` モードから plan モードに入ると、コールバックに届くはずの呼び出しを Claude Code が拒みうる、という一文もできています。「How permissions are evaluated」の `plan` の項目からも「auto モードが使えるときは」の条件が外れ、分類器に行く「ことがある」呼び出しの書き方になりました
- **`agent-sdk/typescript`**: `always_ask` の呼び出しを承認しうるモードの h5 で、`plan` で `readOnlyHint: true` の `always_ask` のツールの呼び出しが分類器に行くのは「auto モードが使えて、その plan モードの確認がオンのとき」になり、代わりに `useAutoModeDuringPlan` を `false` にする、という一文が外れました

- [権限モードを選択する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permission-modes#permission-prompts-in-plan-mode)
- [Choose a permission mode - Claude Code Docs (English)](https://code.claude.com/docs/en/permission-modes#permission-prompts-in-plan-mode)
- [権限の設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/permissions#plan-mode-plan)
- [Configure permissions - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/permissions#plan-mode-plan)

## 3. PR Steward の self-hosted の runner に 2027年2月16日から v2.1.345 以降が要る

**`pr-steward-setup` の「Run PR Steward in a self-hosted environment」に注記が加わりました。** 2027年2月16日から、runner で PR Steward を走らせるには Claude Code v2.1.345 以降が要ります（日付は `auto-mode-classifier-billing` の「When Claude Code's own classifier requests end」を指します）。その日までに、`self-hosted-environments-deploy` の「Update runners for auto mode」の手順に従います。runner に v2.1.317 以降が要る、という既存の一文はそのままです。

**節の後ろにあった注記は、この新しい注記の中に移りました。** 新しい Claude Code のリリースに合わせて runner を更新すること（PR Steward の最低の版を下回らないため）と、runner が `CLAUDE_CODE_AUTO_MODE_SERVER` を `0` にしているなら、プロキシかゲートウェイが auto モードのサーバーの確認を通すことを確かめてから変数を外すこと（一時的な設定であるため）、の 2 つです。これまでは、runner が `CLAUDE.md` やルールのファイルを読み込まないことの段落の後に置かれていました。承認とマージの制限の説明が Anthropic-hosted のセッションについてのものであることと、Anthropic-managed git のない runner が自分の git の認証情報で push すること、の 2 文は、注記の後ろの段落に分かれています。

- [PR Steward をセットアップする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/pr-steward-setup#run-pr-steward-in-a-self-hosted-environment)
- [Set up PR Steward - Claude Code Docs (English)](https://code.claude.com/docs/en/pr-steward-setup#run-pr-steward-in-a-self-hosted-environment)

## 4. Claude Security のサンドボックスのサインインの一覧と GitHub Actions の 0.13.1

**`claude-security` の「Scan from your shell」に、サンドボックスが対応するサインインの方法の一覧が加わりました。**

- **サンドボックスで使える**: Claude Code のログイン、有効な `gcloud` のアカウント、環境変数に入れたプロバイダーのアクセスキー・API キー・トークン
- **Linux ではセッションでスキャンする**: AWS のプロファイル、AWS SSO、`az login`、Application Default Credentials のような、ほかのクラウドのプロバイダーのサインインです（「Scan and fix your codebase」を指します）

これに合わせて、`claude-security` のコマンドは Claude Code のログインかプロバイダーの環境変数でサインインする、という一文が外れました。

**「Scan pull requests in GitHub Actions」では、固定する版が 0.13.0 から 0.13.1 になりました。** 各ワークフローの `claude-security` のステップに `uses: anthropics/claude-plugins-official/plugins/claude-security@0fbfda5a91f4adc311daca25acc99132f40f0b6e` を設定します。これまでは、0.13.0 のコミット `d0d514288960e7a78e1a76e4a3ec694416458726` を各ワークフローの `@` の後に置く、という書き方でした。ジョブが要るもの（GitHub.com の GitHub-hosted の Linux の runner と、Anthropic API のアクセスか他社のプロバイダー。有料プランではサインインできない）は箇条書きになっています。

- [コードベースの脆弱性をスキャンする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-security#scan-from-your-shell)
- [Scan your codebase for vulnerabilities - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-security#scan-from-your-shell)
- [コードベースの脆弱性をスキャンする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-security#scan-pull-requests-in-github-actions)
- [Scan your codebase for vulnerabilities - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-security#scan-pull-requests-in-github-actions)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のまま変わらず、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
（今回の対象期間に大幅更新されたページはありません。最も多いのは `permission-modes` の 23 行（追加 20・削除 3）で、`env-vars` の 21 行（追加 11・削除 10）、`claude-security` の 20 行（追加 18・削除 2）が続き、どれも 50 行に届きません）
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた数とも一致します。今回は、2 回載るページ（`cloud-environments`・`large-codebases`・`permissions`・`troubleshoot-install`）にも changelog にも変化がなく、ページの並びも変わっていません。

## 軽微な更新

<!-- light:minor-updates:start -->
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
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月19日 02:23:45 UTC から 2026年12月19日 15:54:45 UTC に替わったほか、`permission-modes` の plan モードの許可のプロンプトの h3 が加わりました（7,509 行から 7,510 行）。これは `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しも、この 1 つが加わっただけです（6,823 から 6,824）。

**参考リンクについて**: 日本語版は、差分に現れた 21 ページの HTML を 2026年12月20日に取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。リンクした節は、日本語版もすべて今回の変更を反映していたので（advisor の止まる日付と `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR`、plan モードの新しい h3 と v2.1.348、PR Steward の v2.1.345、Claude Security のサインインの一覧と 0.13.1 のコミット、OpenSSH Server 9.5、確認がまだない地域のセッションなどを本文で確認）、日本語版を付けています。`advisor` の警告と `google-vertex-ai` の注記は最初の h2 より前にあるため、ページの先頭にリンクしています。見出しの id は文言と一致しないことがあります（`auto-mode-classifier-billing#when-the-fallback-ends` は「When Claude Code's own classifier requests end」の id、`permission-modes#permission-prompts-in-plan-mode` は新しい h3 の id）。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-18.md](./archives/latest/2026-12-18.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-18.md](./archives/latest-detail/2026-12-18.md)

<!--
base_commit: 961b0041e68ebfd4c1019a7ec6885b62dcacfdb9
head_commit: 51a7aa3810f5a311be9851b49f4529a545a6a16e
generated_at_full: 2026-12-20T15:09:22+09:00
-->
