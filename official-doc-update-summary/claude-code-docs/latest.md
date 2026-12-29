---
対象期間: 2026年12月27日 〜 2026年12月28日
作成日: 2026-12-28
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、Code Review と PR Steward の月の支出の上限をリポジトリごとに付ける方法、`/big-bets` の使い方、シェルのコマンドを止める mod の書き方が書き込まれました**。差分に現れたのは 91 ページですが、うち 52 ページはリンク先か画像の URL だけの差し替えです。50 行以上変わった大幅更新は 4 ページです（最も多いのは `vs-code-guide` の 69 行）。新規ページと新着情報のページはなく、changelog にも変更はありません。

主要なものを以下に挙げます。

1. Code Review と PR Steward の月の支出の上限を、Owner がリポジトリごとに付けられる。全リポジトリ共通の既定の上限も決められる
2. `/big-bets` の節が書き直され、結果から作業を始める手順が載った。プランの表では、Enterprise が使えない扱いに変わった
3. シェルのコマンドを止める mod のフックは、Bash だけでなく Monitor のツールも対象にするよう書かれた。コマンドを止める 4 つの例も直された
4. `desktopSessionCleanupPeriodDays` の対象が、Claude Desktop の Code タブの記録だけだと書かれた。Cowork の記録の残り方は別の節になった
5. Python の Agent SDK に、アプリの名前を伝える `client_app` と、フックの新しい欄が載った。`can_use_tool` の例から、ダミーのフックが外れた
```

## ハイライト

1. [**Code Review と PR Steward の月の支出の上限を、リポジトリごとに付けられる**](./latest-detail.md#1-code-review-と-pr-steward-の月の支出の上限をリポジトリごとに付けられる):  
  `code-review-costs` に「Set a monthly spend limit for a repository」ができました。Owner が、リポジトリの **Edit** のダイアログで、Code Review と PR Steward に別々の上限を付けます。上限に近づいたときの動きは、この 2 つで違います
2. [**`/big-bets` の説明が書き直され、結果から作業を始める手順が載った**](./latest-detail.md#2-big-bets-の説明が書き直され結果から作業を始める手順が載った):  
  何をするコマンドか、どんなときに使うか、実行のしかた、結果から作業を始める方法に分かれました。`feature-availability` の表では、Enterprise の欄が「Owner がオンにすれば使える」から「使えない」に変わっています
3. [**シェルのコマンドを止める mod は、Bash と Monitor の両方を対象にする**](./latest-detail.md#3-シェルのコマンドを止める-mod-はbash-と-monitor-の両方を対象にする):  
  Claude は Monitor のツールでもシェルのコマンドを走らせられるため、マッチャーに両方を並べるよう `plugins/mods/events` に書かれました。Windows か PowerShell のツールを使う人がいるなら、`'PowerShell'` も加えます
4. [**Code タブと Cowork の記録の残り方が、別々の節になった**](./latest-detail.md#4-code-タブと-cowork-の記録の残り方が別々の節になった):  
  `desktopSessionCleanupPeriodDays` の対象は、Claude Desktop の Code タブのトランスクリプトだと書かれました。閉じたローカルの Cowork のセッションのトランスクリプトは、どれだけ古くても Claude Code は消しません
5. [**Python の Agent SDK に、アプリの名前とフックの新しい欄が載った**](./latest-detail.md#5-python-の-agent-sdk-にアプリの名前とフックの新しい欄が載った):  
  `ClaudeAgentOptions` の `client_app` は、Python Agent SDK 0.2.181 以降で使えます。フックの入力には、`prompt_id`・`effort`・`duration_ms`・`last_assistant_message` などが加わりました

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のままで差分がなく、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）

## 大幅に更新されたページ

- [**VS Code 拡張機能を使用する**](./latest-detail.md#1-vs-code-guide-の手順と注意書きが整理された) ([English](https://code.claude.com/docs/en/vs-code-guide#connect-to-external-tools-with-mcp)):  
  `vs-code-guide` の 69 行（追加 32・削除 37）。MCP サーバーを加える手順が 5 段階になり、編集の差分を開いたままにする注意が警告の枠になりました。画像の URL の差し替えも 5 つ含みます
- [**クラウド環境を設定する**](./latest-detail.md#2-cloud-environments-に-go-のモジュールの直し方が載った) ([English](https://code.claude.com/docs/en/cloud-environments#fix-a-go-module-that-fails-to-download)):  
  `cloud-environments` の 67 行（追加 49・削除 18）。Go のモジュールを取り込めないときの直し方の h3 ができました。環境変数がいつ読み直されるかの説明も短くなっています
- [**Claude Approvals ポリシーファイルリファレンス**](./latest-detail.md#3-approvals-policy-でプッシュの後も残る承認が整理された) ([日本語](https://code.claude.com/docs/ja/approvals-policy#what-can-still-count-after-a-push) / [English](https://code.claude.com/docs/en/approvals-policy#what-can-still-count-after-a-push)):  
  `approvals-policy` の 60 行（追加 40・削除 20）。`reuse` を書かなくても、プッシュの後に数えられ続ける承認と回答がある、という h4 ができました。`advisory` に書いた分類器の費用も一覧になっています
- [**チャネルを使用して実行中のセッションにイベントをプッシュする**](./latest-detail.md#4-channels-のインストールの手順が短くなり再接続の手順が加わった) ([日本語](https://code.claude.com/docs/ja/channels#supported-channels) / [English](https://code.claude.com/docs/en/channels#supported-channels)):  
  `channels` の 60 行（追加 30・削除 30）。Telegram と Discord の手順に、`/mcp reconnect` で MCP サーバーをつなぎ直す手順が加わりました。プラグインのインストールの説明は 4 か所とも短くなっています

## 軽微な更新

今回の差分は **2 ファイル**（`llms-full.txt` と見出しマップ。`llms.txt` に差分はありません）で、2026年12月28日の断面の取り込み 1 回分です。差分に現れたのは **91 ページ**です。以下は、大幅更新の 4 ページを除く **87 ページ**の変更で、うち 52 ページはリンク先か画像の URL だけが変わりました。changelog に変更がなく、新しい版もないので、バグ修正の項目はありません。

**新機能**

- **リポジトリごとの月の支出の上限が加わった**（`code-review-costs`・`pr-steward-setup`・`pr-steward-troubleshooting`・`code-review-troubleshooting`・`approvals-setup`、詳細はハイライト 1 参照）。`pr-steward-troubleshooting` の表には、上限のために始まらない・一時停止した・停止したときのコメントが 3 つ加わっています — [日本語](https://code.claude.com/docs/ja/pr-steward-troubleshooting#comments-when-pr-steward-stops-or-pauses) / [English](https://code.claude.com/docs/en/pr-steward-troubleshooting#comments-when-pr-steward-stops-or-pauses)
- **Python の Agent SDK に `client_app` とフックの新しい欄が載った**（`agent-sdk/python`・`agent-sdk/user-input`、詳細はハイライト 5 参照） — [English](https://code.claude.com/docs/en/agent-sdk/python#claudeagentoptions)

**機能改善**

- **`/big-bets` の使い方と、使えるプランの説明が変わった**（`claude-code-on-the-web`・`feature-availability`・`errors`、詳細はハイライト 2 参照）。アップロードを組織が許していないときのエラーは独立した節になり、`errors` の表のリンク先もそこに変わりました — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#organization-doesnt-allow-this-upload) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#organization-doesnt-allow-this-upload)
- **クラウドのセッションで `Sign in again to load this session` と出るときの対処が載った**（`claude-code-on-the-web`）。自分のコンピューターをつないだセッションでは、**Require trusted devices** の設定がオフでも、サインインし直すよう求められることがあります。止めるには、作業を新しいセッションに移します。リポジトリにプッシュできるなら、サインインして Claude にコミットとプッシュを頼み、そのブランチから、コンピューターをつながずに新しいクラウドのセッションを始めます — [English](https://code.claude.com/docs/en/claude-code-on-the-web#sign-in-again-to-load-this-session)
- **mod のコマンドを止める例が、Monitor のツールも対象にした**（`plugins/mods/events`、詳細はハイライト 3 参照） — [日本語](https://code.claude.com/docs/ja/plugins/mods/events#guard-or-change-a-tool-call) / [English](https://code.claude.com/docs/en/plugins/mods/events#guard-or-change-a-tool-call)
- **Code タブと Cowork のトランスクリプトの残り方が分けて説明された**（`claude-directory`・`settings-reference`・`sessions`、詳細はハイライト 4 参照）。`sessions` の表の行も、Code タブのトランスクリプトの期限だという書き方になりました — [日本語](https://code.claude.com/docs/ja/sessions#where-transcripts-are-stored) / [English](https://code.claude.com/docs/en/sessions#where-transcripts-are-stored)
- **プラグインのインストールの手順がそろえられた**（`claude-security`・`security-guidance`・`mcp`・`plugins/code-intelligence`・`large-codebases`）。`large-codebases` 以外は、コマンドを貼り付けると開くパネルで **Install for you (user scope)** を選び、`Plugin is now active.` と出れば終わり、という説明です。エラーのメッセージごとの対処は外れ、5 ページとも `plugins/troubleshooting` で探すよう案内しています — [日本語](https://code.claude.com/docs/ja/security-guidance#install-the-plugin) / [English](https://code.claude.com/docs/en/security-guidance#install-the-plugin)
- **ステータスラインのキャッシュの例が、OS の一時フォルダーを使うようになった**（`statusline`）。Python の例は `tempfile.gettempdir()`、Node.js の例は `os.tmpdir()` で場所を決めます。これまでは `/tmp` を直接書いていました。画像の URL の差し替えも 7 つあります — [English](https://code.claude.com/docs/en/statusline#cache-expensive-operations)
- **プロキシが Anthropic の TLS 証明書で動くかの確かめ方へのリンクが加わった**（`network-config`）。Claude Platform のドキュメントの「Test for P-384 support」です — [日本語](https://code.claude.com/docs/ja/network-config#proxy-configuration) / [English](https://code.claude.com/docs/en/network-config#proxy-configuration)
- **ワークフローをホストが承認する方法の説明が直された**（`workflows`）。`--permission-prompt-tool` に渡した MCP ツールか、Agent SDK の `canUseTool` のコールバックから承認します — [日本語](https://code.claude.com/docs/ja/workflows#approve-the-plan-before-it-runs) / [English](https://code.claude.com/docs/en/workflows#approve-the-plan-before-it-runs)
- **Approvals の分類器で、モデルの系列を指定したときの説明が変わった**（`approvals-classifiers`）。「その系列の最新のモデルを使う」という説明が外れ、プルリクエストがなくても、モデル・費用・回答が変わることがある、という書き方になりました。Code Review の指摘を閉じて `fail` を `pass` に変えられる人は、ポリシーの `findings` で決めます — [English](https://code.claude.com/docs/en/approvals-classifiers#classifier-definition-file-keys)

**その他**

- **要る版や、古い版での挙動の注記が外れた**: `amazon-bedrock`（`awsAuthRefresh` の前の確認で、v2.1.239 より前はプロキシを通らなかったこと）、`auto-mode-config`（`/permissions` の **Auto mode** のタブに v2.1.246 以降が要ること）、`interactive-mode`（`d0`・`c0`・`y0` に v2.1.281 以降が要ること）、`llm-gateway-connect`（`ANTHROPIC_FOUNDRY_AUTH_TOKEN` に v2.1.203 以降が要ること）、`llm-gateway-protocol`（v2.1.257 より前のモデルの検出の挙動）、`monitoring-usage`（`parent.source` と `query_source_safe` に v2.1.268 以降が要ること、v2.1.273 より前は `OTEL_LOG_TOOL_DETAILS=1` でも名前が伏せられる所があったこと）、`plugins/manifest-reference`（`outputStyles` などのパスの検証に v2.1.283 以降が要ること）です
- **小さな言い回しの手直し**: `agent-sdk/agent-loop`（ルールの書き方の案内先が `permissions` の節になった）、`claude-ship`（自動マージの案内先の節の名前）、`mcp-quickstart`（スコープが重なったときの案内先が、優先順位の節になった）、`plugins/mods/overview`（フックの間でデータを分け合う例が 1 つ減った）、`plugins/publish`（要らなくなった依存を外す方法への言及が外れた）です
- **リンク先だけが変わったページ**（50 ページ）: 多くは、ページの先頭へのリンクを、`commands#all-commands` や `cli-reference#cli-flags` のような節へのリンクに替えたものです。`permissions` と `sandbox-setup` では、画像の URL も変わっています
  - 基本と設定: `artifacts`・`authentication`・`best-practices`・`claude-projects`・`cli-reference`・`context-window`・`debug-your-config`・`env-vars`・`fast-mode`・`hooks`・`hooks-guide`・`keybindings`・`memory`・`model-config`・`output-styles`・`permissions`・`prompt-caching`・`tools-reference`・`troubleshooting`・`worktrees`
  - 実行と連携: `channels-reference`・`chrome`・`claude-apps-gateway-deploy`・`claude-apps-gateway-on-gcp`・`code-mode`・`code-review-local`・`github-actions-cloud-providers`・`github-enterprise-server`・`headless`・`routines`・`sandbox-environments`・`sandbox-reference`・`sandbox-setup`・`scheduled-tasks`・`sub-agents`
  - プラグイン: `plugin-evals`・`plugins/cli-hints`・`plugins/cli-reference`・`plugins/loading`・`plugins/marketplace-reference`・`plugins/measure`・`plugins/mods/create`・`plugins/mods/test`・`plugins/troubleshooting`
  - Agent SDK: `agent-sdk/configuration`・`agent-sdk/modifying-system-prompts`・`agent-sdk/overview`・`agent-sdk/subagents`・`agent-sdk/typescript`・`agent-sdk/typescript-v2-preview`
- **画像の URL だけが変わったページ**（2 ページ）: `agent-view`・`vs-code`

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-27.md](./archives/latest/2026-12-27.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-27.md](./archives/latest-detail/2026-12-27.md)

<!--
base_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
head_commit: fcd0887a2eeb8aff71035528e8024d8e237406ac
generated_at_full: 2026-12-29T15:08:30+09:00
-->
