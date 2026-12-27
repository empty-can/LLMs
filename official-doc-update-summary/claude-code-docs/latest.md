---
対象期間: 2026年12月19日 〜 2026年12月26日
作成日: 2026-12-26
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、Opus 5.6 と Sonnet 5.6 がほとんどのプランとプロバイダーで既定のモデルになり、Opus 5.6 にはデータ保持が要ることが、モデル・プロバイダー・ゲートウェイの各ページに書き込まれました**。2026年12月19日から2026年12月26日までの 1 週間分をまとめたもので、差分に現れたのは 150 ページ、うち 50 行以上変わった大幅更新は changelog を除いて 18 ページです（最も多いのは `model-config` の 410 行）。新規ページと新着情報のページはありません。`llms-full.txt` の生の差分は追加 2,695・削除 1,230 で、総行数は 146,640 行から 148,105 行になりました。

主要なものを以下に挙げます。

1. Opus 5.6 と Sonnet 5.6 が既定のモデルになった（v2.1.354 以降）。Enterprise プラン・Claude apps gateway・Bedrock の一部のリージョンなどは、当面 5.5 以前のまま
2. Opus 5.6 はデータ保持が要るモデルで、zero data retention の組織は、確認が済むまで Opus 5.5 を使う。Amazon Bedrock と Google Cloud の Agent Platform では、保持か共有をオンにするまで要求が拒まれる
3. Projects で、プロジェクトの間のメッセージ、ほかのプロジェクトの読み取り、手元のセッションの移動ができるようになった。移した元のチャットとクラウドのセッションは、早ければ 14 日後に自動で消える
4. サンドボックスのコマンドが使う前に承認を求めるパスの設定 `sandbox.filesystem.ask` と、MCP サーバーを通したファイルへのアクセスを制限する手順が載った
5. changelog に v2.1.354〜v2.1.358 が加わった（計 164 項目。`sonnet` の breaking な変更が 1 つ、前の版で起きた不具合の修正が 6 つ）
```

## ハイライト

1. [**Opus 5.6 と Sonnet 5.6 が既定のモデルになった**](./latest-detail.md#1-opus-56-と-sonnet-56-が既定のモデルになった):  
  v2.1.354 以降、`opus` は Opus 5.6、`sonnet` は Sonnet 5.6 を指し、既定のモデルもほとんどのプランとプロバイダーで 5.6 になりました。Enterprise プランの既定は Opus 5.5 のままで、Claude apps gateway・fast mode・Bedrock の一部のリージョンにも例外があります
2. [**Opus 5.6 にはデータ保持が要る**](./latest-detail.md#2-opus-56-にはデータ保持が要る):  
  Opus 5.6 は Covered Model で、組織が確認を受けていない限りデータ保持が要ります。Amazon Bedrock では `aws_review` モード、Google Cloud の Agent Platform ではデータの共有をオンにするまで要求が拒まれます。避けるには Opus 5.5 に固定します
3. [**Projects でプロジェクトの間のやり取りと手元のセッションの移動ができるようになった**](./latest-detail.md#3-projects-でプロジェクトの間のやり取りと手元のセッションの移動ができるようになった):  
  Pro・Max・Ultra では、あるプロジェクトの Claude が別のプロジェクトにメッセージを送り、許せばその会話やファイルを読めます。デスクトップアプリの手元のセッションも移せます。移した元のチャットとクラウドのセッションは、早ければ 14 日後に自動で消えます
4. [**サンドボックスのパスの承認と MCP サーバーのファイルアクセスの制限が載った**](./latest-detail.md#4-サンドボックスのパスの承認と-mcp-サーバーのファイルアクセスの制限が載った):  
  `sandbox.filesystem.ask`（v2.1.354 以降）に挙げたパスは、許可のプロンプトで許すまでサンドボックスのコマンドから使えません。`permissions` には、MCP ツールの 1 つのパラメーターに効くルールと、MCP サーバーが開くファイルを制限する手順の h4 ができました
5. [**changelog に v2.1.354〜v2.1.358 が加わった**](./latest-detail.md#5-changelog-に-v21354v21358-が加わった):  
  計 164 項目のうち 160 項目が v2.1.354（2026年12月21日）です。5.6 のモデルへの移行に伴う変更が多く、Sonnet 5.6 が `CLAUDE_CODE_EXTRA_BODY` の一部の設定でエラーになる breaking な変更があります

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のまま、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）

## 大幅に更新されたページ

- [**モデル設定**](./latest-detail.md#1-model-config-が-56-のモデルに合わせて組み直された) ([日本語](https://code.claude.com/docs/ja/model-config#default-model-setting) / [English](https://code.claude.com/docs/en/model-config#default-model-setting)):  
  `model-config` の 410 行（追加 263・削除 147）。エイリアスと既定のモデルの表が 5.6 に改められ、フォールバック・effort・固定の節が組み直されました。effort のキーボードショートカットと、固定したモデルの古い版をピッカーから隠す手順の h4 ができました
- [**フックリファレンス**](./latest-detail.md#2-hooks-に許可の更新の書き方とモデルの入力の欄が加わった) ([日本語](https://code.claude.com/docs/ja/hooks#permission-update-entries) / [English](https://code.claude.com/docs/en/hooks#permission-update-entries)):  
  `hooks` の 296 行（追加 223・削除 73）。共通の入力に `model` と `context_window` が加わり、許可の更新の書き方の h5 が 3 つできました。Agent SDK で先送りにしたツールの呼び出しを再開する例も載っています
- [**エラーリファレンス**](./latest-detail.md#3-errors-の早見表に約-90-のメッセージの行が加わった) ([日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)):  
  `errors` の 155 行（追加 128・削除 27）。「Find your error」の表に、5.6 のモデル・`/big-bets`・MCP・サンドボックス・self-hosted の環境などのメッセージの行が多数加わりました
- [**すべての設定**](./latest-detail.md#4-settings-reference-に-sandboxfilesystemask-が加わった) ([日本語](https://code.claude.com/docs/ja/settings-reference#sandbox-filesystem-ask) / [English](https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask)):  
  `settings-reference` の 155 行（追加 112・削除 43）。`sandbox.filesystem.ask` の h3 ができ、`allowManagedPermissionRulesOnly` の説明が「開発者の設定のどのルールが効くかを制限する」に改められました
- [**組織の SSH セッションを管理する**](./latest-detail.md#5-desktop-ssh-admin-のフックの写しと退職者の手順が整理された) ([日本語](https://code.claude.com/docs/ja/desktop-ssh-admin#define-a-guardrail-hook) / [English](https://code.claude.com/docs/en/desktop-ssh-admin#define-a-guardrail-hook)):  
  `desktop-ssh-admin` の 133 行（追加 69・削除 64）。プラグインのフックを管理設定に写す手順が 1 つの 11 段階にまとまり、セッションが読み書きしたファイルを記録する h3 ができました
- [**デスクトップアプリ**](./latest-detail.md#6-desktop-でフォルダーを外す手順と-cli-からの移動が広がった) ([日本語](https://code.claude.com/docs/ja/desktop#add-folders-to-a-session) / [English](https://code.claude.com/docs/en/desktop#add-folders-to-a-session)):  
  `desktop` の 113 行（追加 80・削除 33）。セッションからフォルダーを外す手順ができ、`/desktop` が Console のアカウントと API キーでも使えるようになりました。SSH と WSL のセッションで使える機能も広がっています
- [**Chrome で Claude Code を使用する**](./latest-detail.md#7-chrome-のタブの扱いとツールがないときの対処が節になった) ([日本語](https://code.claude.com/docs/ja/chrome#browser-tools-are-missing) / [English](https://code.claude.com/docs/en/chrome#browser-tools-are-missing)):  
  `chrome` の 107 行（追加 54・削除 53）。機能の一覧の h2 が外れ、`/clear`・終了・セッションの切り替えの後のタブの扱いと、ブラウザーのツールがないときの対処の h3 ができました
- [**MCP を使用して Claude Code をツールに接続する**](./latest-detail.md#8-mcp-のクライアントが-v2-だけになり互換モードができた) ([日本語](https://code.claude.com/docs/ja/mcp#compatibility-mode) / [English](https://code.claude.com/docs/en/mcp#compatibility-mode)):  
  `mcp` の 91 行（追加 42・削除 49）。v2.1.323 以降は v2 のクライアントのランタイムだけでつなぐと書かれ、`MCP_SDK_GENERATION=v1` は「互換モード」になりました
- [**Claude apps gateway 設定**](./latest-detail.md#9-claude-apps-gateway-config-に-56-のモデルを出す手順が載った) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-config#offer-a-later-opus-or-sonnet) / [English](https://code.claude.com/docs/en/claude-apps-gateway-config#offer-a-later-opus-or-sonnet)):  
  `claude-apps-gateway-config` の 83 行（追加 75・削除 8）。5.6 のモデルを出す手順、セッションの既定のモデルの決まり方、版の固定、Claude Code 以外のプログラムを拒む `require_loaded_settings` の h4 ができました
- [**Agent SDK リファレンス - TypeScript**](./latest-detail.md#10-agent-sdktypescript-に-alpha-の関数が-4-つ加わった) ([日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#alpha-fork-remote-control-and-usage-functions) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#alpha-fork-remote-control-and-usage-functions)):  
  `agent-sdk/typescript` の 83 行（追加 69・削除 14）。フォーク・Remote Control・使用量の統計の alpha の関数と、いくつもの型の欄が加わりました
- [**Claude がプロジェクトで進行中の作業を調整する**](./latest-detail.md#11-claude-projects-にプロジェクトの間のやり取りが加わった) ([日本語](https://code.claude.com/docs/ja/claude-projects#read-another-project) / [English](https://code.claude.com/docs/en/claude-projects#read-another-project)):  
  `claude-projects` の 81 行（追加 67・削除 14）。プロジェクトの間のメッセージと読み取り、手元のセッションの移動の節ができました（ハイライト 3）
- [**fast mode で応答を高速化**](./latest-detail.md#12-fast-mode-に-opus-56-の扱いの節ができた) ([日本語](https://code.claude.com/docs/ja/fast-mode#opus-5-6-and-fast-mode) / [English](https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode)):  
  `fast-mode` の 72 行（追加 43・削除 29）。Anthropic API では Opus 5.6 の fast mode が一般には使えず、Google Cloud の 2 つのプロバイダーでは使えると書かれました
- [**Claude Code のベストプラクティス**](./latest-detail.md#13-best-practices-の言い切りが条件付きの書き方に改められた) ([日本語](https://code.claude.com/docs/ja/best-practices#enforce-steps-with-hooks) / [English](https://code.claude.com/docs/en/best-practices#enforce-steps-with-hooks)):  
  `best-practices` の 69 行（追加 35・削除 34）。サブエージェントやフックについての言い切りが条件付きの書き方になり、`AGENTS.md` と確認の手順が加わりました
- [**Amazon Bedrock 上の Claude Code**](./latest-detail.md#14-amazon-bedrock-にデータ保持とリージョンの外に出る場合の節ができた) ([日本語](https://code.claude.com/docs/ja/amazon-bedrock#when-a-default-model-would-run-outside-your-region) / [English](https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region)):  
  `amazon-bedrock` の 62 行（追加 47・削除 15）。データ保持と、既定のモデルがリージョンの外で走る場合の節ができ、固定しないときの既定が 5.6 になりました
- [**Claude Code と GitHub Enterprise Server**](./latest-detail.md#15-github-enterprise-server-のマーケットプレイスとトラブルシューティングが整理された) ([日本語](https://code.claude.com/docs/ja/github-enterprise-server#plugin-marketplaces-on-ghes) / [English](https://code.claude.com/docs/en/github-enterprise-server#plugin-marketplaces-on-ghes)):  
  `github-enterprise-server` の 56 行（追加 32・削除 24）。組織のプラグイン設定にマーケットプレイスを加えるための条件が一覧になり、トラブルシューティングが手順の形になりました
- [**evals でプラグインをテストする**](./latest-detail.md#16-plugin-evals-に-mod-が許した呼び出しの扱いが載った) ([日本語](https://code.claude.com/docs/ja/plugin-evals#plugin-hook-approvals) / [English](https://code.claude.com/docs/en/plugin-evals#plugin-hook-approvals)):  
  `plugin-evals` の 54 行（追加 37・削除 17）。プラグインの mod が、実行の許可を超えたツールの呼び出しを許した場合のメッセージと JSON の欄が載りました
- [**管理設定をデプロイする**](./latest-detail.md#17-managed-settings-にルールの制限の抜け道が書かれた) ([日本語](https://code.claude.com/docs/ja/managed-settings#what-a-developer-can-change) / [English](https://code.claude.com/docs/en/managed-settings#what-a-developer-can-change)):  
  `managed-settings` の 52 行（追加 31・削除 21）。`Read` の deny のルールだけでは防げない場合と、開発者がサンドボックスを広げられる allow のルールが書かれました
- [**権限を設定する**](./latest-detail.md#18-permissions-に-mcp-のパラメーターのルールの節ができた) ([日本語](https://code.claude.com/docs/ja/permissions#match-a-parameter-on-an-mcp-tool) / [English](https://code.claude.com/docs/en/permissions#match-a-parameter-on-an-mcp-tool)):  
  `permissions` の 52 行（追加 42・削除 10）。MCP ツールのパラメーターのルールと、MCP サーバーを通したファイルへのアクセスの制限の h4 ができました（ハイライト 4）

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間に 6 回の取り込みがありました（2026年12月20日から2026年12月25日までの断面。2026年12月26日の断面はその前と同じ内容です）。内容が変わったのは **150 ページ**（changelog を含む）で、新しいページはありません。以下は、大幅更新の 18 ページを除くページの変更と、changelog に加わった **v2.1.354〜v2.1.358 の 164 項目**です。changelog の項目には「Added:」「Changed:」「Improved:」か、末尾の版を付けています。新着情報（whats-new）のページはありません。

**新機能**

- **効果の大きい仕事を探す `/big-bets` ができた**（`claude-code-on-the-web` の h2「Find high-value work with `/big-bets`」・`commands`・`feature-availability`・`hipaa-setup`、v2.1.354 以降）。収益か節約につながる最も大きな仕事を探すクラウドのセッションを、どの許可モードからでも auto モードで始めます。`/big-bets cut our cloud bill` のように分野や案を添えられます。約 1 時間作業し、結果をアーティファクトとして公開します。リポジトリーをアップロードするかはダイアログに出ます。公開ベータで、Max・Ultra・Team から少しずつ展開中です（表では Pro は対象外、Team は Premium のシート、Enterprise は Owner がオンにした場合）。HIPAA の構成の組織では使えず、**Allow self-hosted environments** がオンの組織では、アップロードが要る実行が止まります — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#big-bets) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#big-bets)
- **auto モードの Claude が deny のルールを読めると書かれた**（`auto-mode-config` の h3「Claude can read your deny rules」）。止められる操作を避けるために読み、返答でルールを引用することもあるので、ルールの文に秘密を書かないよう案内しています。対象は、ユーザー設定と管理設定の `autoMode.hard_deny`・`autoMode.soft_deny` と、ユーザー・プロジェクト・管理設定の `permissions.deny` です — [日本語](https://code.claude.com/docs/ja/auto-mode-config#claude-can-read-your-deny-rules) / [English](https://code.claude.com/docs/en/auto-mode-config#claude-can-read-your-deny-rules)
- **`claude -p` の途中のターンの答えを読めるようになった**（`headless` の h4「Read answers when background work starts another turn」）。`json` の出力の `result` には最後のターンの文だけが入り、v2.1.353 以降は、前のターンの答えが `earlier_results` の配列に古い順で入ります。サブエージェントを待つのを 10 分の上限でやめたかを、標準エラーの `Background tasks still running` で確かめる h4 もできました — [日本語](https://code.claude.com/docs/ja/headless#read-answers-when-background-work-starts-another-turn) / [English](https://code.claude.com/docs/en/headless#read-answers-when-background-work-starts-another-turn)
- **CLI のコンピューターの操作で、Claude がバックグラウンドで作業できると載った**（`computer-use` の h3「Background and full control」、macOS 15 以降・v2.1.340 以降）。Claude が作業する間も Mac を使えます。画面全体が要るときは、前の承認が有効な場合を除いて尋ねます。尋ねずに全体を任せるには、`/config` の **How Claude uses the apps you allow** を **Full control** にします。ほかのアプリが隠れるのは、画面全体を任せたときだけになりました — [日本語](https://code.claude.com/docs/ja/computer-use#background-and-full-control) / [English](https://code.claude.com/docs/en/computer-use#background-and-full-control)
- **セッションをピッカーでアーカイブできるようになった**（`sessions` の h3「Archive a session」）。ピッカーのキーの案内に出ていれば、`Ctrl+E` でアーカイブか取り消し、`Ctrl+S` でアーカイブしたセッションの表示を切り替えます。機能フラグを取得していれば、`claude --continue` はアーカイブしたセッションを飛ばします。トランスクリプトは、これまでどおり保持期間の規則で消えます — [日本語](https://code.claude.com/docs/ja/sessions#archive-a-session) / [English](https://code.claude.com/docs/en/sessions#archive-a-session)
- **effort のキーボードショートカットの行が加わった**（`interactive-mode`・`keybindings`）。`keybindings` には `chat:increaseEffort`（Shift+Up など）と `chat:decreaseEffort`（Shift+Down など）の操作が載りました。要件は大幅更新 1 を参照してください — [日本語](https://code.claude.com/docs/ja/keybindings#chat-actions) / [English](https://code.claude.com/docs/en/keybindings#chat-actions)
- **目標が条件の中の上限で終わった場合の h3 ができた**（`goal`）。`Goal ended by its own stop rule` は、`or stop after 20 turns` のような条件の中の上限か出口に達したことを示し、作業は終わっていないかもしれません。理由を読み、続けるなら新しい上限で設定し直します — [日本語](https://code.claude.com/docs/ja/goal#when-a-goal-ends-at-a-limit-in-its-condition) / [English](https://code.claude.com/docs/en/goal#when-a-goal-ends-at-a-limit-in-its-condition)
- **Claude Approvals の分類器を 1 つだけ走らせ直せるようになった**（`approvals-pull-requests` の h3「Rerun one classifier」）。`@claude approvals rerun <classifier>` を、コメントの 1 行目に単独で書きます（例: `claude/code_review`、`repo/change_risk`）。実行ごとに課金されます。新しい答えが届くまで前の答えが数えられることがあるので、合格しているチェックのプルリクエストは、走らせ直しが終わる前にマージされることがあります。`approvals-classifiers` には、同じ差分に 3 回答えた後の `repo/` の分類器は、ふつう最後の答えを繰り返すと書かれました — [日本語](https://code.claude.com/docs/ja/approvals-pull-requests#rerun-one-classifier) / [English](https://code.claude.com/docs/en/approvals-pull-requests#rerun-one-classifier)
- **PR Steward 自身の push のコードレビューを飛ばせるようになった**（`pr-steward-setup` の h2「Skip Code Review on PR Steward's pushes」・`code-review-costs`・`code-review-pull-requests`・`code-review-troubleshooting`）。**Organization settings > Claude Ship** の **Skip reviews of Steward's own pushes** を、組織かリポジトリーごとにオンにします。必須の **Claude Code Review** のチェックは合格のままなので、PR Steward のコミットがレビューなしでマージされうると警告され、先にブランチのルールで push ごとの承認を必須にするよう書かれています。飛ばしたチェックの題は **Code review skipped: PR Steward's own push** で、`@claude review` でレビューを頼めます — [日本語](https://code.claude.com/docs/ja/pr-steward-setup#skip-code-review-on-pr-steward’s-pushes) / [English](https://code.claude.com/docs/en/pr-steward-setup#skip-code-review-on-pr-steward’s-pushes)
- **PR Steward の進み具合のコメントを止められるようになった**（`pr-steward-pull-requests` の h3「Mute PR Steward's comments」）。1 つのプルリクエストなら `@claude steward mute`（書き込みの権限が要り、`claude-pr-steward-muted` のラベルが付く）、自分が開くすべてなら claude.ai の **Settings > Code** の **Mute Steward's progress comments** です。止めても、レビューのスレッドへの返信、質問への答え、注意が要るときのコメントは続きます — [日本語](https://code.claude.com/docs/ja/pr-steward-pull-requests#mute-pr-steward’s-comments) / [English](https://code.claude.com/docs/en/pr-steward-pull-requests#mute-pr-steward’s-comments)
- **プラグインを Anthropic のディレクトリーの基準で確かめられると載った**（`plugins/cli-reference` の「Check a plugin against Anthropic's directory」・`plugins/publish`、v2.1.305 以降）。`claude plugin validate ./your-plugin --profile directory --strict` は、提出を断られる問題が見つかると失敗します。ディレクトリーの確認の一部なので、提出前のチェックリストも行います。JSON の報告には `directory` の欄が加わりました — [日本語](https://code.claude.com/docs/ja/plugins/cli-reference#check-a-plugin-against-anthropics-directory) / [English](https://code.claude.com/docs/en/plugins/cli-reference#check-a-plugin-against-anthropics-directory)
- **デスクトップアプリでプラグインが更新されないときの対処ができた**（`plugins/troubleshooting`・`plugins/loading`）。セッションのフォルダーのターミナルで `claude plugin list` を実行し、スコープごとに `claude plugin update formatter@my-marketplace --scope project` のように更新してから、新しいセッションを始めます。SSH のセッションでは、SSH のホストと自分のパソコンの両方を確かめます — [日本語](https://code.claude.com/docs/ja/plugins/troubleshooting#a-plugin-doesnt-update-in-the-desktop-app) / [English](https://code.claude.com/docs/en/plugins/troubleshooting#a-plugin-doesnt-update-in-the-desktop-app)
- **mod でセッションのウィンドウのタイトルバーに色を付けられるようになった**（`plugins/mods/interface`）。`bg-title-bar` に 6 桁の 16 進の色を設定します。Claude Desktop v19.28495.1 以降（他社のプロバイダーでは v19.56994.1 以降）が要ります — [日本語](https://code.claude.com/docs/ja/plugins/mods/interface#color-the-title-bar-of-a-session-window) / [English](https://code.claude.com/docs/en/plugins/mods/interface#color-the-title-bar-of-a-session-window)
- **ゲートウェイのトークンを使うほかのプログラムの見つけ方と、TLS の鍵交換の変更への対処が載った**（`claude-apps-gateway-deploy`）。監査イベント `inference` の `user_agent`（ゲートウェイ v2.1.340 以降）が、`claude-cli/` で始まるか `Claude/` を含むかを確かめます。また、ゲートウェイを v2.1.354 以降に上げると、TLS の接続で X25519 の代わりに P-384 の鍵交換を使います。相手が接続を閉じるか無視すると、起動時に終わるか要求が失敗することがあり、`CLAUDE_GATEWAY_KEY_EXCHANGES=X25519MLKEM768:X25519:P-256:P-384:MLKEM1024` で X25519 に戻せます — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#boot-and-database-errors) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#boot-and-database-errors)
- **オーケストレーターのヘルスのエンドポイントを loopback だけにできると載った**（`self-hosted-environments-configuration`・`self-hosted-environments-reference`、v2.1.334 以降）。`--health-host 127.0.0.1` で始めます。既定では、`/healthz` と `/metrics` がすべてのネットワークインターフェースで認証なしに応答します。loopback だけにすると別の Pod からの Prometheus の収集は止まり、`httpGet` と `tcpSocket` のプローブは `exec` に替える必要があります — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-configuration#serve-orchestrator-health-endpoints-on-loopback-only) / [English](https://code.claude.com/docs/en/self-hosted-environments-configuration#serve-orchestrator-health-endpoints-on-loopback-only)
- **Windows の読み取り専用の Bash のコマンドの h3 ができた**（`tools-reference`・`env-vars`）。`cat notes.txt | grep TODO` のような一部のコマンドは、名前のプログラムを起動せずに Claude Code の中で走ることがあります。監査のツールのために Git Bash で走らせるには、`CLAUDE_CODE_DISABLE_IN_PROCESS_SHELL_READS=1` を設定します（v2.1.333 以降）。ツールの表には、クラウドのセッションでコネクターを探す `ListConnectors`・`SearchMcpRegistry`・`SuggestConnectors` と、`ReadNotifications` も加わりました — [日本語](https://code.claude.com/docs/ja/tools-reference#read-only-commands-on-windows) / [English](https://code.claude.com/docs/en/tools-reference#read-only-commands-on-windows)
- **Windows のインストールスクリプトのダウンロードのエラーの h3 ができた**（`troubleshoot-install`）。`Failed to get latest version`・`Failed to get manifest`・`Failed to download binary` が出たら、PowerShell では最初のコロンの後、CMD ではその上の `curl` の行にある具体的なエラーを探し、原因ごとに直します。npm の `Native package "<name>" not found in full` の行も加わりました — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#windows-install-script-download-errors) / [English](https://code.claude.com/docs/en/troubleshoot-install#windows-install-script-download-errors)
- **コネクターのツールを使う前に尋ねさせる h3 ができた**（`permission-modes`）。auto モードでは、**Needs approval** にしたコネクターのツールでも、Claude が尋ねずに使うことがあります。自分で始めるクラウドのセッションで先に尋ねさせるには、コネクターの設定で、選べればツールを **Always ask** にします。20 回止められて承認を求めたときに、その合計の数が戻ることも書かれました — [日本語](https://code.claude.com/docs/ja/permission-modes#connector-tools-set-to-needs-approval) / [English](https://code.claude.com/docs/en/permission-modes#connector-tools-set-to-needs-approval)
- **iOS シミュレーターで画面の要素を選んでチャットに加えられるようになった**（`desktop-ios-simulator`、Claude Desktop v18.58791.0 以降）。**Select element** を押して画面の要素をクリックし、**Add to chat** を選ぶと、画像やアクセシビリティのラベルなどが Claude に渡ります — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#control-the-simulator-yourself) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#control-the-simulator-yourself)
- **環境変数の行が加わった**（`env-vars`・`accessibility`）。スクリーンリーダーが新しい許可モードを読み上げられるよう画面の更新を待つ `CLAUDE_AX_ANNOUNCEMENT_HOLD_MS`（既定 `1000`・上限 `10000`、v2.1.288 以降）、最初の `init` メッセージに起動の各段階の時間を加える `CLAUDE_CODE_EMIT_STARTUP_TIMING`（v2.1.274 以降）、Agent Platform のリージョンの `VERTEX_REGION_CLAUDE_5_6_OPUS` と `VERTEX_REGION_CLAUDE_5_6_SONNET`（v2.1.354 で追加）です — [日本語](https://code.claude.com/docs/ja/env-vars#variables) / [English](https://code.claude.com/docs/en/env-vars#variables)
- **VS Code のシステム通知の設定が加わった**（`vs-code-settings`、v2.1.354）。`systemNotifications`（既定は `false`）をオンにすると、別のウィンドウにいる間に、Claude が終わったか答えが要るときに OS の通知が出ます。**New Look** の設定がオンである必要があります — [日本語](https://code.claude.com/docs/ja/vs-code-settings#keyboard-and-session-settings) / [English](https://code.claude.com/docs/en/vs-code-settings#keyboard-and-session-settings)
- **SSH のセッションが、走らせる場所の一覧に加わった**（`how-claude-code-works`・`platforms`・`remote-control`）。`ssh` でログインできるリモートのマシンを、Claude Desktop の **Code** タブで選んで使います。`platforms` には、ノートパソコンを閉じた後もタスクが続きうると書かれています — [日本語](https://code.claude.com/docs/ja/platforms#work-when-you-are-away-from-your-terminal) / [English](https://code.claude.com/docs/en/platforms#work-when-you-are-away-from-your-terminal)
- **Agent SDK の欄が加わった**（`agent-sdk/python`・`agent-sdk/user-input`・`agent-sdk/hooks`）。Python の `Glob` と `Grep` の出力に `stoppedByMessage` が加わり（v2.1.354 以降）、`canUseTool` のコールバックは、サンドボックスのコマンドがネットワークを要るときに `"SandboxNetworkAccess"` という名前も受け取れます（ホストは入力の `host`）。`ExitPlanMode` の計画をフックで変えるときは、`planFilePath` のファイルに書きます — [日本語](https://code.claude.com/docs/ja/agent-sdk/user-input#detect-when-claude-needs-input) / [English](https://code.claude.com/docs/en/agent-sdk/user-input#detect-when-claude-needs-input)
- Added: Claude Opus 5.6（`claude-opus-5-6`）。ほとんどのプランとプロバイダーで既定の Opus になりました。1M コンテキストで、100 万トークンあたり入力 $4・出力 $20 です（詳細はハイライト 1 参照）（v2.1.354）
- Added: Claude Sonnet 5.6（`claude-sonnet-5-6`）。ほとんどのプランとプロバイダーで既定の Sonnet になりました。1M コンテキストで、100 万トークンあたり入力 $2・出力 $10 です（詳細はハイライト 1 参照）（v2.1.354）
- Added: Google Cloud の Agent Platform（Vertex）と Claude Models on Google Cloud (Anthropic managed) での Opus 5.6 の fast mode（v2.1.354）
- Added: 対応するコネクターへの手元のファイルの送信（ターミナル・VS Code・デスクトップアプリ。`-p` では使えない）。コネクターごとに、最初のファイルの前に Claude が確認します。Team と Enterprise では、Owner が File transfers をオンにします（v2.1.354）
- Added: コネクターが渡すファイルの保存。`~/.claude/projects` の下の `connector-downloads` に入ります（ターミナル・VS Code・デスクトップアプリ。`-p` では使えない）。Team と Enterprise では、Owner が File transfers をオンにします（v2.1.354）
- Added: Shift+Up/Down での effort の変更（Apple Terminal では Ctrl+X の後に = か -）。クラウドのプロバイダーでは新しいモデルだけで使え、Claude apps gateway と、テレメトリーをオフにした Claude API では使えません（anthropics/claude-code#61904）（v2.1.354）
- Added: `sandbox.filesystem.ask`。サンドボックスのコマンドが、プロンプトで許すまで開けないパスを挙げます（詳細はハイライト 4 参照）（v2.1.354）
- Added: 会話がデスクトップアプリか別のターミナルでまだ開いているときに、ターミナルで再開すると出る知らせ。2 つは互いの作業を見られないためです（v2.1.354）
- Added: 自動メモリーの `MEMORY.md` が読み込みの上限（200 行か 25KB）を超えたときの、起動時の警告と `/status` の行（v2.1.354）
- Added: fullscreen で幅の広い表とコードブロックをマウスで横にスクロールする機能（他社のプロバイダーを除く）。`CLAUDE_CODE_HORIZONTAL_SCROLL=0` にすると、スクロールの代わりに折り返します（v2.1.354）
- Added: iTerm2 3.7.9 以降の fullscreen のトランスクリプトでの画像のサムネイル（tmux と他社のプロバイダーを除く）（v2.1.354）
- [VSCode] Added: 別のウィンドウにいる間に Claude の用があるときの、新しい見た目での任意のシステム通知（`claudeCode.systemNotifications` でオンにする）（v2.1.354）
- [VSCode] Added: `DISABLE_PROMPT_CACHING` か、`DISABLE_PROMPT_CACHING_OPUS` のようなモデルごとの変数がプロンプトキャッシュをオフにしているときの、閉じられる警告（v2.1.354）
- [Code Review] Added: Code Review の管理設定での、リポジトリーごとの任意の月の支出上限。各リポジトリーの既定か、1 つだけの上限を設定でき、忙しいリポジトリーが予算を使い切るのを防げます（v2.1.354）

**機能改善**

- **サブエージェントを同時に走らせる数の既定が、メモリーの量で決まると書かれた**（`sub-agents`・`env-vars`・`agent-sdk/subagents`、v2.1.349 以降）。メモリーが 4 GB を超えるマシンでは 64、4 GB 以下では 32 です。これまでは「少なくとも 20」と書かれていました。`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` で変えられます。`/subtask` のフォークと再開したサブエージェントは数に入りますが、上限では止まりません — [日本語](https://code.claude.com/docs/ja/sub-agents#concurrent-subagent-limit) / [English](https://code.claude.com/docs/en/sub-agents#concurrent-subagent-limit)
- **effort を変えてもキャッシュが残る範囲が広がった**（`prompt-caching`）。対象は Fable 5.1 以降・Opus 5.5 以降・Sonnet 5.5 以降・Haiku 5.5 で、v2.1.347 以降は Amazon Bedrock・Agent Platform・Claude apps gateway でも残ります。`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定しているか HIPAA の構成のときは、次の要求がキャッシュに当たりません。組織でキャッシュの方針を配る h3 もできました — [日本語](https://code.claude.com/docs/ja/prompt-caching#models-that-keep-cached-context-when-effort-changes) / [English](https://code.claude.com/docs/en/prompt-caching#models-that-keep-cached-context-when-effort-changes)
- **モバイルとウェブから使えるコマンドが増えた**（`remote-control`）。v2.1.345 以降で機能フラグを取得していれば、`/plan` と `/subtask`（タスクを引数で渡す）、`/autofix-pr`、`/ultrareview` を使えます。信頼するデバイスの確認には、そのデバイスで使えるパスキーが要り、なければサインインし直します。新しいデバイスを登録すると、メンバーにメールが届きます — [日本語](https://code.claude.com/docs/ja/remote-control#limitations) / [English](https://code.claude.com/docs/en/remote-control#limitations)
- **Code Review が `AGENTS.md` も読むと書かれた**（`code-review-customize`）。リポジトリーのルートと、変えたファイルの親のディレクトリーに、`CLAUDE.md` の有無にかかわらず置けます。見出しも「Use CLAUDE.md or AGENTS.md for project-wide rules」になりました — [日本語](https://code.claude.com/docs/ja/code-review-customize#use-claude-md-for-project-wide-rules) / [English](https://code.claude.com/docs/en/code-review-customize#use-claude-md-for-project-wide-rules)
- **フォークのプルリクエストの作成者の数え方が書き直された**（`approvals-policy`・`approvals-github-rules`・`approvals-pull-requests`）。`"!pr/authors"` は「分かっている作成者」を除くもので、フォークでは誰が push したかを Approvals が見逃すことがある、と書かれました。「フォークのプルリクエストでは、作成者を除く席に承認が数えられない」という記述は外れています。`pr/authors` の条件の `bot:claude` は、github.com では、クラウドのセッションが作って署名したコミットにも当たることがあり、書き込みの権限のある人なら誰でもそうしたコミットを作れると警告されています — [日本語](https://code.claude.com/docs/ja/approvals-policy#whether-a-pull-request’s-author-counts) / [English](https://code.claude.com/docs/en/approvals-policy#whether-a-pull-request’s-author-counts)
- **変更ファイルの多いプルリクエストの扱いが h2 になった**（`approvals-policy` の「Pull request size limits」）。変更が数千ファイルでも評価できますが、分類器の結果が `incomplete` になることがあり、答えを得るにはプルリクエストを分けます。**Change too large to evaluate** は、多すぎて一覧にできない場合になりました（これまでは 2,000 ファイル以上） — [日本語](https://code.claude.com/docs/ja/approvals-policy#pull-request-size-limits) / [English](https://code.claude.com/docs/en/approvals-policy#pull-request-size-limits)
- **ultrareview の要件が加わった**（`ultrareview`・`self-hosted-environments`）。組織の **Allow self-hosted environments** がオンの間は始まりません。機能フラグの取得も要ります — [日本語](https://code.claude.com/docs/ja/ultrareview#requirements) / [English](https://code.claude.com/docs/en/ultrareview#requirements)
- **auto モードの分類器のモデルの確かめ方が、順に確かめる原因の表になった**（`permission-modes` の h4「Troubleshoot your classifier model」）。`CLAUDE_CODE_AUTO_MODE_MODEL` に Opus 5 以降か Sonnet 5.5 以降を設定しても受け付けず、既定の分類器のモデルを使います。`ANTHROPIC_DEFAULT_SONNET_MODEL` が Sonnet 5.5 以降か Opus 5.5 以降なら、分類器は Sonnet 5 です — [日本語](https://code.claude.com/docs/ja/permission-modes#classifier-model-not-reviewing) / [English](https://code.claude.com/docs/en/permission-modes#classifier-model-not-reviewing)
- **LLM ゲートウェイの周辺の手順が改められた**（`llm-gateway-connect`・`llm-gateway-rollout`・`llm-gateway-protocol`・`llm-gateway`・`third-party-integrations`）。GitHub Actions では、`anthropic_api_key` の入力を外し、アクションのステップの `env` に `ANTHROPIC_BASE_URL` と `ANTHROPIC_API_KEY` を設定します（入力が変数より優先されるため）。会社のアカウントのサインインでは、トークンの署名・発行者・期限・対象（`aud`）をゲートウェイで確かめ、Claude Desktop とは別のクライアントを登録します。サーバー管理の設定もある組織では、それが優先され、管理設定のファイルの `apiKeyHelper` と `ANTHROPIC_BASE_URL` が効かなくなることがあります。`allowedProviders` は、利用者のマシンで直接走る Cowork のセッションを `"anthropic"` とみなします — [日本語](https://code.claude.com/docs/ja/llm-gateway-connect#github-actions) / [English](https://code.claude.com/docs/en/llm-gateway-connect#github-actions)
- **Claude apps gateway のトークンの数え方とモデルの ID の説明が変わった**（`llm-gateway-protocol`）。トークンを数える要求にゲートウェイが `501` を返すと、Claude Code は、数を得るために課金されるモデルの要求を送ることがあります。ゲートウェイがプロバイダーの ID だけで挙げるモデルは、その ID で要求します（v2.1.354 より前は Anthropic の ID）。バックグラウンドのタスクのモデルは、Haiku 4.5 がなければ、ゲートウェイの出す最新の Haiku になりました（v2.1.353 までは主のモデル） — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#optional-endpoints-and-startup-traffic) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#optional-endpoints-and-startup-traffic)
- **ゲートウェイのデータの流れの説明が改められた**（`claude-apps-gateway-deploy`・`claude-apps-gateway`）。推論のデータが Anthropic に届くかは「アップストリームによる」になりました。Claude API・Claude Platform on AWS・Claude Models on Google Cloud (Anthropic managed)・Microsoft Foundry に送った要求は Anthropic が処理します。Agent Platform と Amazon Bedrock の Covered Model は、既定で少なくとも 30 日のデータ保持が要ります。Claude Desktop だけを走らせるマシンにも `parentSettingsBehavior: "merge"` が要ると書かれました — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#data-flow) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#data-flow)
- **サーバー管理の設定の承認の条件が加わった**（`server-managed-settings`）。v2.1.337 以降、承認のダイアログを飛ばすには、マシンが `forceLoginOrgUUID` を設定していなければ、`allowedAdminConsoleOrgUUIDs` が未設定か、ログインの組織を含む必要があります。例の deny のルールの限界（`Bash(curl *)` は `sh -c 'curl …'` に当たらないなど）も書かれました — [日本語](https://code.claude.com/docs/ja/server-managed-settings#security-approval-dialogs) / [English](https://code.claude.com/docs/en/server-managed-settings#security-approval-dialogs)
- **MCP サーバーの許可と拒否の一覧の限界が書かれた**（`managed-mcp`・`settings-example`）。`deniedMcpServers` の `serverCommand` は書いたとおりのコマンドだけを止めるので、別のコマンドなら同じサーバーが読み込まれます。許可リストは、デスクトップアプリのローカルと SSH のセッションの claude.ai のコネクターを絞りません。管理された MCP の許可リストだけを効かせるのは `allowManagedMcpServersOnly` です — [日本語](https://code.claude.com/docs/ja/managed-mcp#how-servercommand-entries-match) / [English](https://code.claude.com/docs/en/managed-mcp#how-servercommand-entries-match)
- **`MCP_SDK_GENERATION` と、プロジェクトのサーバーの承認の説明が変わった**（`env-vars`・`channels`・`debug-your-config`・`mcp-quickstart`）。`v1` は、すべてのサーバーを前のハンドシェイクにとどめる互換モードの指定になりました（大幅更新 8）。`/mcp` で承認待ちと出るサーバーは、Claude Code を始め直して、尋ねられたときに承認します。`claude mcp reset-project-choices` を使うのは、拒んだ場合だけです — [日本語](https://code.claude.com/docs/ja/debug-your-config#check-mcp-servers) / [English](https://code.claude.com/docs/en/debug-your-config#check-mcp-servers)
- **パスを絞ったルールの読み込みの説明がそろった**（`memory`・`large-codebases`・`context-window`・`claude-directory`・`glossary`）。サブディレクトリーの `.claude/rules/` のファイルも、そのディレクトリーの `CLAUDE.md` と同じように、必要になったときに読み込まれます。`sed -i` のようなシェルのコマンドでファイルを変えたときは、パスを絞ったルールは読み込まれません — [日本語](https://code.claude.com/docs/ja/memory#path-specific-rules) / [English](https://code.claude.com/docs/en/memory#path-specific-rules)
- **クラウドのセッションの説明が改められた**（`claude-code-on-the-web`・`cloud-environments`・`settings`）。何もしていないと VM が一時停止し、後で回収されることがあります。回収された VM だけにあった push していないコミットと編集は戻らないので、離れる前に push を頼みます。リポジトリーの `.claude/settings.json` などが効くのは、1 つのリポジトリーで始め、その後に加えていないセッションです。Claude Tag の **Everywhere** の設定で許したドメインにも届くと書かれました — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#environment-expired) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#environment-expired)
- **定期実行とアーティファクトの説明が改められた**（`routines`・`artifacts`・`scheduled-tasks`）。組織がコネクターのツールを `ask` にしていると、クラウドのスケジュールタスクは承認を待たず、そのツールなしで走ることがあります。公開リンクを開いた、組織のサインイン済みの閲覧者でない人には、アーティファクトを Claude のプロフィールに加えていれば自分の利用者名が見えます。セッションの中のタスクは、Claude Code を走らせるマシンかコンテナーの時間帯で走ります — [日本語](https://code.claude.com/docs/ja/routines#permission-prompts-during-a-run) / [English](https://code.claude.com/docs/en/routines#permission-prompts-during-a-run)
- **GitHub Actions の説明が改められた**（`github-actions`）。定期実行の報告を実行の概要に出すには、読ませるコミットと issue の書き手を全員信頼できる場合に、`display_report: "true"` を加えます（実行を見られる人は誰でも読めます）。組織で共有するシークレットには、作った人が抜けても動く Claude Console の API キーを使い、OAuth のトークンは避けます — [日本語](https://code.claude.com/docs/ja/github-actions#run-on-a-schedule) / [English](https://code.claude.com/docs/en/github-actions#run-on-a-schedule)
- **self-hosted の環境のデプロイの説明が改められた**（`self-hosted-environments-deploy`・`self-hosted-environments-configuration`）。クローンか取得が 30 分を超えるとセッションが始まりません。版を固定するときは、セッションが使うモデルに対応しているかを確かめます（5.6 のモデルなら v2.1.354 以降）。メモリー不足で終わった場合と、`NOT delivered` を含む `WARNING:` の行のトラブルシューティングも加わりました — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#pin-the-version) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#pin-the-version)
- **ワークツリーのセッションの設定の読み込み元が h3 になった**（`worktrees` の「Worktree sessions from the desktop app」）。デスクトップアプリのワークツリーのセッションは、設定・フック・スキル・エージェント・コマンド・`.mcp.json` をメインのチェックアウトから、`CLAUDE.md` と `.claude/rules/` をワークツリーから読みます。リポジトリーのサブフォルダーで開いた SSH のセッションのように、ワークツリーから読むものもあります — [日本語](https://code.claude.com/docs/ja/worktrees#worktree-sessions-from-the-desktop-app) / [English](https://code.claude.com/docs/en/worktrees#worktree-sessions-from-the-desktop-app)
- **SSH のトラブルシューティングの手順が変わった**（`desktop-ssh-troubleshooting`・`desktop-ssh`・`desktop-wsl`）。DSA の鍵の代わりは `ssh-keygen -t ecdsa -b 384` で作り（これまでは Ed25519）、DSA の鍵は残しておきます。鍵交換の設定は `/etc/ssh/sshd_config.d/` のファイルも確かめます。環境の選択が隠れているときは、フォルダーのメニューの **Environments** を開きます — [日本語](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#old-ssh-encryption-methods) / [English](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#old-ssh-encryption-methods)
- **GitHub のアカウントのリンクの説明が分かれた**（`admin-setup`・`web-quickstart`）。リンクを終えるには、組織なら Git providers のページで **Unlink from this workspace** を、個人のアカウントなら持ち主が GitHub App を外します。`web-quickstart` には、ブラウザーで GitHub をつなぐと、Claude GitHub App を入れた自分のアカウントが Claude の組織にもリンクされうると書かれました — [日本語](https://code.claude.com/docs/ja/admin-setup#end-a-link-to-a-github-account) / [English](https://code.claude.com/docs/en/admin-setup#end-a-link-to-a-github-account)
- **サンドボックスの設定の説明が加わった**（`sandbox-admin-config`・`sandbox-setup`）。管理された項目に開発者が足せるキーに `filesystem.ask` が加わりました。管理者が `allowManagedDomainsOnly` をオンにし、自分が `~/.claude/settings.json` でサンドボックスをオンにしていると、**No sandbox** の選択肢が出ないことがあります — [日本語](https://code.claude.com/docs/ja/sandbox-setup#turn-off-sandboxing) / [English](https://code.claude.com/docs/en/sandbox-setup#turn-off-sandboxing)
- **CLI のフラグとコマンドの説明が変わった**（`cli-reference`・`commands`・`overview`）。`--strict-mcp-config` でも、組み込みの `claude-artifacts` のサーバーは読み込まれることがあります。`/desktop` の行からサブスクリプションの条件が外れ、`--desktop` でサブスクリプションが要るのは `--continue` か `--resume` を付けた場合になりました — [日本語](https://code.claude.com/docs/ja/cli-reference#cli-flags) / [English](https://code.claude.com/docs/en/cli-reference#cli-flags)
- **Anthropic が保存したセッションの削除の範囲が広がった**（`data-usage`）。**Delete sessions stored by Anthropic** の削除で、Remote Control のセッションも claude.ai/code から消えることがあります。残っていれば、クラウドのセッションと同じように消します。これまでは、Remote Control のための写しは消えないと書かれていました — [日本語](https://code.claude.com/docs/ja/data-usage#data-retention) / [English](https://code.claude.com/docs/en/data-usage#data-retention)
- **HIPAA の構成でツールの検索がオフになるという記述が外れた**（`hipaa-setup`・`agent-sdk/tool-search`）。`hipaa-setup` の表から行がなくなりました。`agent-sdk/tool-search` では、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定した組織が管理設定で検索をオンに保てるかは、サインインと接続の方法による、と書かれています — [日本語](https://code.claude.com/docs/ja/agent-sdk/tool-search#configure-tool-search) / [English](https://code.claude.com/docs/en/agent-sdk/tool-search#configure-tool-search)
- **エージェントのチームのタスクの一覧の説明が変わった**（`agent-teams`・`agent-view`）。共有のタスクの一覧は、Task のツールを持つエージェントのものと書かれました。`claude agents --json` は、`~/.claude` を複数のマシンかコンテナーで共有していると、走っているセッションを載せないことがあります — [日本語](https://code.claude.com/docs/ja/agent-teams#assign-and-claim-tasks) / [English](https://code.claude.com/docs/en/agent-teams#assign-and-claim-tasks)
- **Agent Platform と Foundry の固定しないときの既定が 5.6 になった**（`google-vertex-ai`・`microsoft-foundry`・`claude-platform-on-aws`）。`google-vertex-ai` では、主のモデルが `claude-opus-5-6`、小さい高速のモデルが `claude-sonnet-5-6` です。エイリアスの既定の版は「Model aliases」へのリンクになりました。Foundry には、`The requested model is not available from any serving location permitted for this request` と出たら、前の版のデプロイに切り替えるという対処が加わっています — [日本語](https://code.claude.com/docs/ja/google-vertex-ai#5-pin-model-versions) / [English](https://code.claude.com/docs/en/google-vertex-ai#5-pin-model-versions)
- **ZDR で使えるモデルの説明が変わった**（`zero-data-retention`）。Opus 5.6 が Covered Model に加わり、データ保持を求めるエラーが出たときに Opus 5.5 へ切り替える h4 ができました（詳細はハイライト 2 参照） — [日本語](https://code.claude.com/docs/ja/zero-data-retention#model-availability-under-zdr) / [English](https://code.claude.com/docs/en/zero-data-retention#model-availability-under-zdr)
- **モデルの対応の範囲の書き方が変わった**（`advisor`・`code-mode`・`feature-availability`）。`advisor` の表に Sonnet 5.6 の行が加わり、`code-mode` の対応するモデルは「Opus 5.5・Sonnet 5.5・Haiku 5.5・Fable 5.2 か、それより後のモデル」になりました。`feature-availability` では、Agent Platform の fast mode に Opus 5.6 が、音声通話にモバイルのクラウドのセッションが加わりました — [日本語](https://code.claude.com/docs/ja/feature-availability#summary-by-provider) / [English](https://code.claude.com/docs/en/feature-availability#summary-by-provider)
- **テレメトリーの属性の説明が変わった**（`monitoring-usage`）。`bash_command_class` と `bash_argv0` は、`sudo` のような包むコマンドの後の最初のプログラムを使い、一覧にないプログラムの `bash_argv0` は `other` です — [日本語](https://code.claude.com/docs/ja/monitoring-usage#span-attributes) / [English](https://code.claude.com/docs/en/monitoring-usage#span-attributes)
- **企業のランチャーの外で始まるプロセスに VS Code が加わった**（`corporate-launcher`）。VS Code の拡張機能のチャットのパネルもランチャーの外で始まります。含めるには、VS Code の `claudeProcessWrapper` をランチャーのパスにします — [日本語](https://code.claude.com/docs/ja/corporate-launcher#processes-that-start-outside-the-launcher) / [English](https://code.claude.com/docs/en/corporate-launcher#processes-that-start-outside-the-launcher)
- **モバイルアプリの案内が加わった**（`mobile`）。**Not available in this app** と出たら、組織がモバイルアプリを制限していないかを Owner に尋ねます。空のメッセージ欄に音声のボタンが出ていれば、音声通話を始められます — [日本語](https://code.claude.com/docs/ja/mobile#get-the-app) / [English](https://code.claude.com/docs/en/mobile#get-the-app)
- **stable のチャネルで版が下がることがあると書かれた**（`setup`）。stable を選ぶと、ネイティブのインストールが、今より古い版に移ることがあります — [日本語](https://code.claude.com/docs/ja/setup#configure-release-channel) / [English](https://code.claude.com/docs/en/setup#configure-release-channel)
- **フックから許可モードを設定する説明が変わった**（`hooks-guide`）。`updatedPermissions` の配列で `setMode` の項目を返し、`destination: "session"` なら設定ファイルに保存せずにモードを当てます。無視される場合は `hooks` を参照するよう書かれました — [日本語](https://code.claude.com/docs/ja/hooks-guide#auto-approve-specific-permission-prompts) / [English](https://code.claude.com/docs/en/hooks-guide#auto-approve-specific-permission-prompts)
- Changed: アカウントに保存した Opus 5.5 と Sonnet 5.5 の選択を 5.6 に移すようになった（Enterprise では管理者が許した後）。設定に書いたモデル ID はそのままです。戻すには `/model claude-opus-5-5` を使います（v2.1.354）
- Changed: Opus 5.6 と Sonnet 5.6 の effort が medium から始まる。Opus 5.5 か Sonnet 5.5 で保存したレベルと自動圧縮の枠は引き継がれないので、`/effort` か `/autocompact` で設定し直します（v2.1.354）
- Changed: Enterprise プランでは Opus 5.6 と Sonnet 5.6 が最初はオフで、管理者がオンにできる。オンにすると `opus`・`sonnet` と保存した 5.5 の選択は 5.6 を使い、既定は当面 Opus 5.5 のままです（v2.1.354）
- Changed: Opus 5.6 と Sonnet 5.6 は、Amazon Bedrock の Mantle のエンドポイント（`bedrock-mantle`）ではまだ使えない（v2.1.354）
- Changed: ターミナルと VS Code で fast mode がオンの新しいセッションは、Opus 5.6 を fast で走らせられない所では Opus 5.5 のままになる。切り替えるには、モデルのメニューで Opus 5.6 を選びます（v2.1.354）
- Changed: 既定の Opus がデータ保持の要るモデルになった（組織がそのモデルでの zero data retention を確認されている場合を除く）。Opus 5.5 のままにするには `ANTHROPIC_DEFAULT_OPUS_MODEL` を設定します（詳細はハイライト 2 参照）（v2.1.354）
- Changed: Claude apps gateway は 5.5 のモデルのままになる。`auto_include_builtin_models` は Opus 5.6 と Sonnet 5.6 を含まず、管理者が `models` に挙げるまで拒まれます（v2.1.354）
- Changed: Microsoft Foundry の既定のモデルが Sonnet 5.6 になった。`claude-sonnet-5-6` をデプロイするか、`ANTHROPIC_DEFAULT_SONNET_MODEL` をデプロイ済みのモデルに設定します（v2.1.354）
- Changed: Amazon Bedrock の EU・日本・オーストラリアでは、5.6 のプロファイルがない間、古い Opus と Sonnet のままになる。`ANTHROPIC_BEDROCK_REGION_PREFIX=global` にすると、すべてのモデルがグローバルのプロファイルに移ります（v2.1.354）
- Changed: Google Cloud の Agent Platform と Bedrock のほとんどのリージョンで、Opus と Sonnet が 5.6 になった。クォータがないと要求が失敗するか止まるので、`ANTHROPIC_DEFAULT_OPUS_MODEL` と `ANTHROPIC_DEFAULT_SONNET_MODEL` を設定します（v2.1.354）
- Changed: `sonnet` と `opusplan` が、Bedrock のほとんどのリージョン（これまでは 4.5）と Claude Platform on AWS（これまでは 4.6）で Sonnet 5.6 になり、to-do の一覧がオフになる。`CLAUDE_CODE_ENABLE_TODO_TOOLS=1` で残せます（v2.1.354）
- Changed: Amazon Bedrock で Sonnet 5.6 に移ったターミナルと VS Code のセッションは、モードを設定していなければ auto モードで始まる。止めるには `disableAutoMode` を `"disable"` にします（v2.1.354）
- Changed: `SubagentStop` フックが構造化出力を止めたり `last_assistant_message` で読んだりできるようにした変更（2.1.353 で追加）を取り消し。`StructuredOutput` への `PreToolUse` フックを使います（v2.1.354）
- Changed: `/claude-api` スキルを Opus 5.6 と Sonnet 5.6 に合わせて更新。移行とプロンプトの案内が加わり、Linux・WSL・macOS では `ant` CLI を 1 行で入れる手順も案内します（v2.1.354）
- Changed: Amazon Bedrock で、リージョンにプロファイルがないと、`claude-opus-5-6` のような完全なモデル ID が `global.` のプロファイルに行くことがある。リージョンにとどめるには、`modelOverrides` でリージョンのプロファイルに対応づけます（v2.1.354）
- Changed: Claude Platform on AWS・Claude Models on Google Cloud (Anthropic managed)・Amazon Bedrock (Mantle) で、アカウントに新しい Opus か Sonnet がないときに古い版へ切り替えるようになった（v2.1.354）
- Changed: `enforceAvailableModels` が、一覧が前の既定のモデルを許し新しい方を許さないとき、最初の項目にする代わりに前の既定を保つようになった（v2.1.354）
- Changed: Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry で、`model: opus`・`sonnet`・`haiku` のスキルとコマンドが、セッションの側の版のモデルを使うようになった（v2.1.354）
- Changed: Google Cloud の Agent Platform の 5.6 のモデルが、5.5 に設定したリージョンを使うようになった（そのリージョンに 5.6 がなければ 5.5 のまま）。`VERTEX_REGION_CLAUDE_5_6_OPUS` か `VERTEX_REGION_CLAUDE_5_6_SONNET` を設定した場合を除きます（v2.1.354）
- Changed: Google Cloud の Agent Platform のターミナルの `/fast` が、Opus 5.6 を fast で走らせられる所では Opus 5.6 に切り替えるようになった（v2.1.354）
- Changed: Google Cloud の Agent Platform で Opus 5.5 が無視していた `--settings` の `"fastMode": true` が、Opus 5.6 を 2 倍の料金の fast で走らせるようになった（`global`・`us`・`eu` のリージョン。`-p` では知らせが出ない）（v2.1.354）
- Changed (breaking): `sonnet` の Sonnet 5.6 は、`CLAUDE_CODE_EXTRA_BODY` が thinking を `disabled` か `between_tools` にしているとエラーになる。その設定を外すか、`between_tools` を受け付ける Sonnet 5.5 に固定します（v2.1.354）
- Changed: Claude が始める MCP のサインインが、またブラウザーからそのまま終わるようになった。2.1.353 が加えた Claude Code での 2 つ目の質問はなくなりました（v2.1.354）
- Changed: `mcp_tool` フックが、サーバーの再起動や接続の切断が続くときに、止める代わりにやり直すようになった（2 回走ることがある）。やり直しも失敗したら止めたい場合は `"onFailure": "block"` を設定します（v2.1.354）
- Changed: 管理された `PostToolUse` フックが失敗したツールの呼び出しの出力を書き換えても、エラーのままになり、成功には変えられなくなった（v2.1.354）
- Changed: betas がオフか、ストリームが失敗した後の Bedrock の要求が、最大 15 分待ち、やり直しを減らすようになった（`CLAUDE_CODE_RETRY_WATCHDOG` を設定した場合を除く）。`CLAUDE_STREAM_IDLE_TIMEOUT_MS=300000` で元に戻せます（v2.1.354）
- Changed: npm から入れるプラグインに npm 7 以降が要るようになった。`npm` を包むプログラムは `NODE_OPTIONS` を渡し、同じフォルダーにとどまる必要があります（v2.1.354）
- Changed: `forceLoginOrgUUID` と `forceRemoteSettingsRefresh` を合わせて使うと、別の組織のログインの一部のセッションが始まらなくなった。`claude auth logout` の後に `claude auth login` を実行します（v2.1.354）
- Changed: `/rewind` で、再開か `/branch` より前のプロンプトを選んでも、今の許可モードを保つようになった。plan モードのプロンプトを選んだときは、これまでどおり plan モードがオンになります（anthropics/claude-code#104342）（v2.1.354）
- Changed: @ メンションが、プロジェクトの外を指す一部のシンボリックリンクを除くようになった。添付するには、リンク先のファイルに `Read` の allow のルールを加えます（v2.1.354）
- Changed: 状態の要約と `--bg` の名前づけが、`CLAUDE_CODE_EXTRA_BODY` に設定した `inference_geo` を送るようになった。小さいモデル（`ANTHROPIC_DEFAULT_HAIKU_MODEL`）が Haiku 4.5 のときは、セッションのモデルを使います（v2.1.354）
- Changed: 詳しいベータのトレースで、`OTEL_LOG_ASSISTANT_RESPONSES=0` が要求のスパンから `response.model_output` も外すようになった。属性を残すには、変数を外すか `1` にします（v2.1.354）
- Changed: Linux の GNOME が動きを減らす設定のとき、ほとんどのアニメーションが止まるようになった。戻すには `/config` の「Reduce motion」をオフにします（v2.1.354）
- Changed: クラウドと Remote Control のセッションが、`workspace` のような予約された名前のコネクターを、起動時と同じように、コネクターの一覧の更新時にも飛ばすようになった。使うにはコネクターの名前を変えます（v2.1.354）
- Windows: Changed: ネットワーク共有を指すプロジェクトのエージェント・コマンド・`.mcp.json` のファイルが、フォルダーを信頼すると読み込まれるようになった（v2.1.354）
- Changed（Removed）: 入力欄の上の「Sandbox blocked」の行を削除。止められたサイトは、止められたコマンドの下に出ます。バックグラウンドのコマンドが終わった知らせにはその数が入ります（v2.1.354）
- Self-hosted runner: Changed: 拒んだリポジトリーの設定のエラーが、ファイルと項目の名前を示すようになった。古い文言に合わせたアラートは、`[runner:session] repo-committed` を探すように変えます（v2.1.354）
- Self-hosted runner: Changed: 既定の Opus と Sonnet が替わった。アクセスかクォータがないと、セッションが失敗する、止まる、モデルが切り替わることがあります。`ANTHROPIC_DEFAULT_OPUS_MODEL` と `ANTHROPIC_DEFAULT_SONNET_MODEL` の両方を設定します（v2.1.354）
- Self-hosted runner: Changed: 上の 2 つの変数は、`claude-opus-5-6` を名前で送られたセッションには効かない。ゲートウェイにそのモデルがなければ加えるか、runner の設定で `"fallbackModel": ["claude-opus-5-5"]` にします（v2.1.354）
- [VSCode] Changed: エディターのタブの Session history で、Claude の作業中に選んだセッションが新しいタブで開くようになった。そのタブを閉じても作業は止まりません（v2.1.354）
- [VSCode] Changed: 新しい見た目のチャットの文字が、強めの色の代わりにテーマの文字の色を使い、太字はそれより一段強くなった（anthropics/claude-code#118341）（v2.1.354）
- Improved: `/goal`。最大 8,000 文字（これまでは 4,000 文字）を受け付け、目標を達したら Claude が早めに止まり、「or stop after 20 turns」のような上限だけで終わったときはそう伝えます（v2.1.354）
- Improved: ツールの呼び出しを断った後のサブエージェント。同じことをする別の方法を探しにくくなりました（v2.1.354）
- Improved: プランの使用量の上限の後に再開したサブエージェント。ファイルが変わったかもしれないと伝えられ、待つ間に自分が加えた編集を上書きしにくくなりました（v2.1.354）
- Improved: fullscreen モードのサンドボックスの許可のプロンプト。キーを押すほかに、選択肢のクリックでも答えられます（v2.1.354）
- Improved: `/doctor prompt-audit`。保存したメモリーも確かめ、「sacrifice grammar」のような、Claude の文章を悪くする書き方のルールを見つけます（v2.1.354）
- [VSCode] Improved: 止められたコマンドの下のサンドボックスの質問。質問にフォーカスがある間に打った文字はメッセージ欄に入り、質問が閉じても失われません（v2.1.354）
- Windows: Improved: auto モードが、`cd out && rm -rf *` のように対象が書き出されていない Git Bash の `rm` を、尋ねるか拒む代わりに確かめるようになった（v2.1.358）

**バグ修正**

- コンテンツフィルターが返答を止めたとき、`claude -p --json-schema` とスキーマ付きのワークフローのエージェントが成功と報告する問題を修正（2.1.353 で起きた不具合）（v2.1.354）
- Linux と macOS で、ホームフォルダーのパスにバックスラッシュがあると npm での更新が失敗する問題を修正（2.1.353 で起きた不具合）（v2.1.354）
- `/code-review --base <branch>` が、自分の変更ではなくそのブランチをレビューすることが多い問題を修正（2.1.349 で起きた不具合）（v2.1.354）
- auto モードで、Read・Grep・Glob に限ったサブエージェントが最近のメッセージを受け取る問題を修正（2.1.347 で起きた不具合）（v2.1.354）
- バックグラウンドのセッションを消すと、そのワークツリーが、中で始めた別の止まったセッションの未コミットの変更ごと消える問題を修正（v2.1.354）
- 自分のワークツリーを持つバックグラウンドのサブエージェントが、まだ何も変えていないときに使用量かターンの上限の後に再開されると、メインのチェックアウトを編集する問題を修正（v2.1.354）
- 複数のエージェントが同時に終わると、終わったエージェントのワークツリーとブランチが残ることがある問題を修正（v2.1.354）
- サーバーが新しい内容を保存できないとき、sshfs での保存がファイルを空にするか壊す問題を修正。保存が失敗し、古いファイルが残るようになりました（v2.1.354）
- 壊れたリンクか `~/.claude/projects` のファイルのために会話を保存できないとき、ターミナルの警告が遅れるか出ない問題を修正。最初に保存に失敗したときに、フォルダーの名前とともに出ます（v2.1.354）
- `/clear` のようなスラッシュコマンドの後にメッセージをキューに入れて Up を押すと、2 つがつながり、メッセージが送られない問題を修正（v2.1.354）
- Monitor かバックグラウンドのコマンドが終わったとき、またはサブエージェントが終わる間際にメッセージを受け取ったときに、バックグラウンドのサブエージェントの報告の前に `claude -p` が終わることがある問題を修正（v2.1.354）
- 予約した wakeup が実行を開いたままにしている間に、`claude -p` がバックグラウンドのサブエージェントとワークフローを 10 分後に止める問題を修正（v2.1.354）
- Claude が設定した予備のタイマーのために、バックグラウンドの作業が終わった後も `claude -p` が開いたままになり、2 つ目の答えで終わることがある問題を修正（v2.1.354）
- バックグラウンドの作業を待つ間に SIGTERM か Ctrl+C で止めると、`claude -p` が返答を出さないことがある問題を修正（v2.1.354）
- 結果の後に使用量の上限の更新が届くと、`claude -p` が「No messages returned from query」で終了コード 1 になる問題を修正（anthropics/claude-code#103253）（v2.1.354）
- `--agent` が `tools` の一覧を持つエージェントを指すと、`claude -p --json-schema` が構造化出力を返さない問題を修正（v2.1.354）
- システムプロンプトのグラフについてのヒントが出たり消えたりするために、`claude -p` と Agent SDK のセッションで、再起動の後にプロンプトキャッシュを外す問題を修正（v2.1.354）
- クラウドのセッションで、サブエージェント自身のサブエージェントが 2 分より長く走ると、その結果を失う問題を修正（v2.1.354）
- 返答の途中でクラウドのセッションが止まった後、Claude がツールの呼び出しをそのまま繰り返す問題を修正。呼び出しは始まっていて結果は分からない、と伝えられます（v2.1.354）
- 同時に走れる数より多くのサブエージェントを頼むと、Claude が途中で止まってどうするか尋ねる問題を修正。ほかが終わるにつれて残りを始めます（v2.1.354）
- Ctrl+X Ctrl+K ですべてのエージェントを止めた直後に、Claude が次のサブエージェントの組を始めることがある問題を修正（v2.1.354）
- デスクトップアプリ・VS Code・クラウドのセッションで、続きのメッセージを送った後に、走っているサブエージェントのウェブ検索の上限が戻らない問題を修正（v2.1.354）
- `claude stop`・`attach`・`logs`・`respawn`・`rm` が、`/status` の示す完全なセッション ID を受け付けない問題を修正（v2.1.354）
- 一覧が並べ替わると `claude agents` の返信欄が閉じ、返信の残りが新しいセッションか別のセッションに送られる問題を修正（v2.1.354）
- セッションを 2 つのウィンドウで開いていると、リマインダーと `/loop` が 2 回走る問題を修正。最後に書いたウィンドウで 1 回だけ走ります（v2.1.354）
- `/goal` が有効な間に、Esc を押してから 1 分以内か、自動の続行をオフにしていて使用量の上限が戻った後の確認のときに、Claude が勝手にまた始めることがある問題を修正（v2.1.354）
- クラウドと Remote Control のセッションで、ファイルを添付して送った `/goal` が目標を設定しないか、ファイルを失う問題を修正（v2.1.354）
- 既定のモデルが有効でないとき、Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry で `claude --model default` が失敗する問題を修正（v2.1.354）
- Foundry・Bedrock・Vertex で、モデルのエイリアスと `--fallback-model` か `fallbackModel` の一覧がすべて使えないとターンが失敗する問題を修正。モデルの古い版が答えるようになりました（v2.1.354）
- `availableModels` か組織が古い版だけを許しているとき、`model: opus` か `sonnet` のスキルとコマンドがセッションのモデルを使う問題を修正（v2.1.354）
- Bedrock と Vertex での新しいモデルの提案で、Yes を選ぶと固定したモデルが `eu.` から `global.` のように別のリージョンへ移ることがあり、プロジェクトの設定がモデルを固定していると提案が繰り返し出る問題を修正（v2.1.354）
- 他社のプロバイダーで、`sonnet` や `opus[1m]` のような保存したエイリアスの行で Enter を押すと、`/model` が固定のモデル ID に置き換え、新しいモデルを追わなくなる問題を修正（v2.1.354）
- Microsoft Foundry か Bedrock Mantle で、最新の Sonnet がないときに `/model` で Sonnet を選ぶと、後のセッションが失敗する問題を修正（v2.1.354）
- Claude apps gateway がモデルを `eu.anthropic.claude-opus-5-5` のようなプロバイダーの ID だけで挙げていると要求が失敗し、Haiku 5.5 だけを挙げていると `haiku` とバックグラウンドの要求が失敗する問題を修正（v2.1.354）
- ログインが途中で切れて `/login` で更新したとき、既定のモデルの会話のモデルが切り替わることがある問題を修正（v2.1.354）
- バックグラウンドに移すか `--continue` か `--resume` を使った後、1 ターンだけのはずのスキルかコマンドの `model` にセッションがとどまる問題を修正（v2.1.354）
- fast mode をオフにした後も、そのターンの残りとサブエージェントでオンのままになる問題を修正（v2.1.354）
- Microsoft Foundry と Google Vertex AI で、サーバーがまだ keep-alive の ping を送っているのに、長い返答が 5 分で切れる問題を修正（v2.1.354）
- `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定したとき、またはストリームが失敗した後に、Amazon Bedrock の長い答えが届かないか、5 分であきらめてもう一度要求される問題を修正（v2.1.354）
- 画像を受け付けないモデルに画像が届いた後、どのメッセージと `/compact` も「does not support image input」で失敗する問題を修正。`--fallback-model` を使う代わりに、画像なしで答えます（v2.1.354）
- 壊れた PNG を読むか貼り付けたときの API のエラーと、Claude API が壊れた画像を拒んだときに隣の正しい画像まで会話から落ちる問題を修正（v2.1.354）
- `find -print0` のようにコマンドが NUL バイトを出した後、一部のゲートウェイの後ろで、その後のどのメッセージも失敗する問題を修正（v2.1.354）
- Claude Code がサーバーのアドレスにスラッシュを加えるために、Microsoft Entra ID を使う一部の MCP サーバーでサインインが失敗する問題を修正（v2.1.354）
- CI や `-t` なしの `ssh` のようにターミナルなしで走らせると、`claude mcp login` が MCP サーバーからサインアウトさせる問題を修正（v2.1.354）
- MCP サーバーがクライアントの登録にエラーのページで答えると、`/mcp` と `claude mcp list`・`get`・`login` が生の HTML を出す問題を修正。API キーなど、確かめる点を示すようになりました（v2.1.354）
- 主に `claude -p` と SDK で、MCP サーバーのセッションが切れた直後に `mcp_tool` フックが飛ばされることと、リモートの HTTPS のサーバーが接続を拒んだ後にオフのままになる問題を修正。フックが答えないときに操作を止めるには `"onFailure": "block"` を設定します（v2.1.354）
- 設定フォルダーが読み取り専用のとき、SessionStart・Setup・CwdChanged・FileChanged のフックが飛ばされる問題を修正（v2.1.354）
- 既定のモデルをまだ出していないゲートウェイの後ろで、プロンプトフックが判定を出さない問題を修正。会話がフォールバックする古いモデルも試すようになりました（v2.1.354）
- サーバー管理の設定で新しく有効にしたプラグインが、古い設定がキャッシュされている間、VS Code とデスクトップアプリでオフのままになる問題を修正（v2.1.354）
- `C:/` のパスを持ち、パラメーターの名前がない MCP の deny と ask のルールの警告が出ない問題と、`Write(path)` の deny のルールのように、保存したルールが効かないことを Claude が知らされない問題を修正（v2.1.354）
- 停止の理由を大文字の `END_TURN` で送るゲートウェイの後ろで、auto モードが安全な操作を止める問題を修正（v2.1.354）
- `cp`、または `$` かパターンを付けた `sed -n` が、作業ディレクトリーの外を指すシンボリックリンクを通してファイルを読むだけのときに、auto モードが許可を求める問題を修正（v2.1.354）
- 並列のサブエージェントが別々のサイトで作業するとき、auto モードが Claude in Chrome の操作を繰り返させる問題を修正（v2.1.354）
- 追跡しているブランチの多いリポジトリーで、auto モードのツールの呼び出しごとにメモリーが増える問題を修正（v2.1.354）
- Bedrock・Vertex・Foundry・ゲートウェイでの、要らない Bash の許可のプロンプトを修正。`Read` の deny のルールがあるときの `cd` とその後の許された読み取りだけの場合と、`$$(` がただの文字の場合です（v2.1.354）
- 開いているセッションで、`/permissions` がプロジェクトの保存したルールを 1 つも出さないことがある問題を修正（v2.1.354）
- git のリポジトリーの外で始めたセッションで、Claude がワークツリーに入る承認を求めた後に「Cannot enter an existing worktree」で失敗する問題を修正（v2.1.354）
- 忙しい Windows のマシンのように `git` の応答が一時的に遅いと、正常なワークツリーが拒まれ、`.git` の項目を消すよう勧められる問題を修正（v2.1.354）
- Bash ツールの `grep` が、`grep -vE '(^#|^\s*$)'` のようなフィルターで行を隠すか、空の行を残す問題を修正（v2.1.354）
- `~/.bashrc` も `~/.zshrc` もないアカウントの Bash のコマンドで、`module`・`ml`・`spack` が見つからない問題を修正（v2.1.354）
- `~/.zshrc` で fnm を設定した Mac で、Claude Desktop の Code タブの `fnm use` が効かない問題を修正（v2.1.354）
- コマンドの長い出力を保存できずに切ったことと、「Send now」で送ったメッセージが検索を止めたために Grep と Glob の結果が一部だけであることが、Claude に伝わらない問題を修正（v2.1.354）
- Linux で複数のセッションを同時に走らせると、サンドボックスのコマンドが始まらないことがある問題と、macOS で Claude Code が強制終了するかクラッシュした後もコマンドが走り続ける問題を修正（v2.1.354）
- 眠っているノートパソコンが短い間だけ起きたときに、何もしていないセッションがログインを更新することによる、予期しないログアウトの原因を修正（v2.1.354）
- 残った `.oauth_refresh.lock` フォルダーにファイルがあると、サインインの期限が切れた後にどのプロンプトも 401 で失敗する問題を修正（v2.1.354）
- サインイン中の短いサーバーかネットワークのエラーの後、サブスクリプションのプランが保存されず、Sonnet が既定のモデルになりうる問題を修正（v2.1.354）
- `/usage` の Stats がトークンの合計を 2〜3 倍多く示す問題を修正。返答を 1 回ずつ数えるので合計は下がります。保存した合計は、トランスクリプトがまだディスクにある日の分を直します（v2.1.354）
- `/usage` の Stats が、ワークフローのエージェントと、トランスクリプトが 100 MB を超えるセッションの始めを数えない問題を修正（v2.1.354）
- API キーのない Console のサインインで、`/feedback` が報告を送る代わりにファイルに保存する問題と、VS Code でセッションのアンケートが出ない問題を修正（v2.1.354）
- `NODE_OPTIONS=--use-system-ca` を設定した Mac が接続できない問題を修正。`CLAUDE_CODE_CERT_STORE=system` を設定しない限り、どの OS でも組み込みの証明書を保ちます（anthropics/claude-code#91426）（v2.1.354）
- `/config` のプッシュ通知の切り替えが、デバイスの間で互いの値を上書きする問題と、サインインの期限が切れた後に保存されない問題を修正。保存に失敗すると警告が出ます（v2.1.354）
- キューに入れたメッセージが、次のメッセージのために IDE で選んだ行を使ってしまう問題を修正（v2.1.354）
- プロジェクトの外のファイルへのリンクを通る CLAUDE.md のインポートが、尋ねずに外される問題を修正（anthropics/claude-code#113267）（v2.1.354）
- `--no-session-persistence` か `CLAUDE_CODE_SKIP_PROMPT_HISTORY` で普通に終わった後、バックグラウンドのコマンドと Monitor の出力が一時フォルダーに残る問題を修正。バックグラウンドのセッションの分は残ります（v2.1.354）
- fullscreen モードで、長いプロンプトの終わりがタスクの一覧の下で切れる問題を修正（v2.1.354）
- Claude の作業中に添付したファイルを読むのに、Claude Desktop の Code タブが許可を求める問題を修正（v2.1.354）
- Bash に `PostToolUse` フックが走るとき、シェルのコマンドが編集したファイルの差分が Claude Desktop の Code タブに出ない問題と、プロジェクトの `alwaysThinkingEnabled` の設定が無視されることがある問題を修正（v2.1.354）
- 他社のプロバイダーのトークンが切れた後、Claude Desktop でモデルの切り替えが失敗し、auto モードがコマンドを止める問題を修正（v2.1.354）
- Linux: `wl-copy` を入れた Wayland で、証明書や Perl のコードのような一部のコピーした文字を、ほかのアプリに貼り付けられない問題を修正（v2.1.354）
- Remote Control: 始まるのに失敗すると、戻ってきたセッションのワークツリーと push していないコミットが消える問題を修正。`WorktreeCreate` フックのフォルダーも残ります。そのフックがその後に失敗したら、自分でバックアップしてからフォルダーを削除してください（v2.1.354）
- Remote Control: `claude remote-control` が動かすセッションから送ったファイルが、Claude のモバイルアプリで開かない問題を修正（v2.1.354）
- Remote Control: API のエラーか使用量の上限の後にセッションが Claude のアプリで何もしていないように見える問題と、組織の必須の設定を読み込めなかった後も作業を続けているように見える問題を修正（v2.1.354）
- Remote Control: `ALL_PROXY` だけを設定したときの不具合を修正。`NO_PROXY` のドメイン名だけの指定がその要求に効かない、応答のないプロキシの後ろで終了が遅い、プロキシのログインの余分な `%` で起動が止まる、の 3 つです（v2.1.354）
- Windows: 長いコマンドが拒まれるか始まらない問題を修正。長いファイルを書くような約 30,000 文字を超える Bash と、約 32,000 文字を超える PowerShell です（v2.1.354）
- Windows: git のワークツリーが何百もあるリポジトリーの auto モードで出る「EMFILE: too many open files」のエラーを修正（2.1.348 で起きた不具合）（v2.1.354）
- Windows: 相対パスの `Read` の deny のルールがあると、主にサブエージェントで、一部の Grep と Glob の検索が「Refusing to search」で失敗する問題を修正（v2.1.354）
- Windows: バックグラウンドのタスクかキューのプロンプトが次のターンを始めたとき、Claude の返答が一時的に消えるか遅れて出る問題を修正（v2.1.354）
- Windows: 会社のポリシーがレジストリーのツールを止めている PC で、`/desktop` と `claude --desktop` が Claude Desktop が入っていないと言う問題を修正（v2.1.354）
- Self-hosted runner: `index.sparse` も使っている場合を除き、split index で、ワークスペースの信頼がないと `git status`・`git diff` などの git の読み取りが失敗する問題を修正（2.1.353 で起きた不具合）（v2.1.354）
- Self-hosted runner: 壊れた git の設定ファイルなどで `git --version` が失敗するか止まると、起動時に git がないかのように `found <none>` と報告する問題を修正（v2.1.354）
- [VSCode] 数字のキーで、メッセージ欄から許可のプロンプトに答えられない問題を修正。数字を打ってから Enter で確定します（anthropics/claude-code#117825・anthropics/claude-code#118211）（v2.1.354）
- [VSCode] ターミナルの差分を保存して受け入れると、Claude の編集か、ファイルに打った未保存の文字が失われる場合を修正（v2.1.354）
- [VSCode] VS Code がクラッシュするか、閉じて開き直したときに、サイドバーの送っていないプロンプトが失われることがある問題を修正（v2.1.354）
- [VSCode] 巻き戻した元のセッションで、Claude が巻き戻したプロンプトを終わらせるか、バックグラウンドのタスクが終わったときに巻き戻した編集をやり直す問題を修正（v2.1.354）
- [VSCode] ウィンドウの読み込み直しの後、Rewind が圧縮より前のプロンプトを出さない問題（一覧の「Show older messages」を参照）と、`/compact` の直後の巻き戻しかフォークでスキルと `/goal` が失われる問題を修正（v2.1.354）
- [VSCode] セッションの最初のプロンプトでの巻き戻しかフォークで plan モードが失われる問題と、送っていないメッセージのある新しいセッションを読み込み直すか別のウィンドウに移すと auto モードになる問題を修正（v2.1.354）
- [VSCode] 上にスクロールした後に許可のプロンプトか質問に答えると、チャットが末尾に飛ぶ問題と、新しい見た目で、コマンドが終わると読んでいる所からスクロールする問題を修正（v2.1.354）
- [VSCode] 新しい見た目がオフのとき、失敗した要求がやり直しを待っていることをパネルが示さない問題を修正（v2.1.354）
- [Remote Control] パソコンが数時間眠っている間にセッションを開くと、一部のセッションがそのまま終わる問題を修正。パソコンが起きると続けられるようになりました（v2.1.354）
- 不具合の修正と信頼性の改善（v2.1.355、2026年12月22日。個別の項目は書かれていない）
- 不具合の修正と信頼性の改善（v2.1.356、2026年12月22日。個別の項目は書かれていない）
- 不具合の修正と信頼性の改善（v2.1.357、2026年12月23日。個別の項目は書かれていない）

**その他**

- **小さな書き直し**: `workflows`（保存したワークフローに JSON の配列を渡す例）・`deep-links`（リンクで始めるセッションが、先にディレクトリーを信頼するか尋ねることがある）・`self-hosted-agent-proxy-credentials`（シークレットの参照を保存するには決まった権限が要る）・`agent-sdk/file-checkpointing`（チェックポイントになるメッセージの言い方）は、数文の手直しです
- **言い回しの整理**: `approvals-troubleshooting`・`authentication`・`claude-apps-gateway-spend-limits`・`claude-models-on-google-cloud-anthropic-managed`・`cross-session-messaging`・`plugins/create`・`plugins/create-marketplace`・`plugins/host-marketplace`・`plugins/manifest-reference`・`plugins/measure`・`plugins/org`・`plugins/overview`・`claude-ship`・`self-hosted-agent-proxy`・`skills`・`troubleshooting` です。「people」を「users」などに替えたものも含みます。一部は文の削除で、`troubleshooting` から WSL の検索での `claude doctor` の注記、`plugins/create` から対象の読者の一文、`plugins/manifest-reference` の 5 つの行から「Claude Code は読まない」、`claude-apps-gateway-spend-limits` から `/v1/messages/count_tokens` は止めないという一文が外れています
- **図の画像の URL だけの変更**: `agent-sdk/agent-loop`・`agent-sdk/cost-tracking`・`agent-sdk/hosting`・`agent-sdk/permissions`・`approvals`・`claude-apps-gateway-on-aws`・`claude-apps-gateway-on-gcp`・`code-review`・`devcontainer`・`features-overview`・`gateways`・`pr-steward`・`self-hosted-agent-proxy-data`・`self-hosted-agent-proxy-setup`・`ship-command` です
- **`llms.txt` の説明文**: `computer-use`・`agent-teams`・`plugins/measure` の 3 ページの説明文が短く、または書き直されました。`agent-teams` からは「shared tasks」が、`computer-use` からは使いみちの一文が外れています

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-19.md](./archives/latest/2026-12-19.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-19.md](./archives/latest-detail/2026-12-19.md)

<!--
base_commit: 51a7aa3810f5a311be9851b49f4529a545a6a16e
head_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
generated_at_full: 2026-12-27T15:11:45+09:00
-->
