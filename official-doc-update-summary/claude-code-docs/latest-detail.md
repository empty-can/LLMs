---
対象期間: 2026年12月15日 〜 2026年12月16日
作成日: 2026-12-16
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、`/ship` と `/steward` が GitLab・Bitbucket・Azure DevOps に対応し、スマートフォンやブラウザーからパソコンで新しいセッションを始められるようになりました。changelog には v2.1.349（87 項目）と、1 行だけの v2.1.350・v2.1.351 が加わっています**。差分に現れたのは 124 ページ（changelog を含む）で、新しいページはありません。50 行以上変わった既存のページは、changelog を除いて 14 です。

主要なものを以下に挙げます。

1. `/ship` が GitLab・Bitbucket・Azure DevOps でもプルリクエストを開くようになり、そこでの見守りでもコメントへの返信やチェックの再実行ができるようになった（v2.1.348 以降。会社の GitLab や Bitbucket Data Center のサーバーにもつなげる）
2. スマートフォンや claude.ai/code から、パソコンのフォルダーを選んで新しいセッションを始められるようになった（Desktop の Remote Control のドロップダウンか `claude remote-control`）
3. クラウド環境の設定を Claude に提案させる **Set up with Claude** と、ほかの組織の API キーを許す設定ができた（後者は勧められていない）
4. Claude が下書きするフィードバック（`SendFeedback` ツールと `feedbackDrafts` 設定）が、2026年12月7日に廃止されたと載った
5. changelog に v2.1.349 が加わった（Claude API のドキュメントを探す組み込みのプラグイン、サンドボックスのネットワークの確認の変更、self-hosted の runner の breaking な変更 1 つ、前の版で起きた不具合の修正 5 つなど）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**/ship と /steward が GitLab・Bitbucket・Azure DevOps に対応した**](#1-ship-と-steward-が-gitlabbitbucketazure-devops-に対応した):  
  `/ship` が GitHub のほかに GitLab・Bitbucket・Azure DevOps でもプルリクエストを開き、その後の見守り（watch）でコメントへの返信やチェックの再実行もするようになりました（v2.1.348 以降）。会社の GitLab や Bitbucket Data Center のサーバーにもつなげます
2. [**スマートフォンやブラウザーからパソコンで新しいセッションを始められるようになった**](#2-スマートフォンやブラウザーからパソコンで新しいセッションを始められるようになった):  
  パソコンのフォルダーを Remote Control で使えるようにしておくと、claude.ai/code や Claude のアプリからそのフォルダーを選んで、パソコンの上で新しいセッションを始められます
3. [**クラウド環境の設定を Claude に提案させられるようになった**](#3-クラウド環境の設定を-claude-に提案させられるようになった):  
  **New environment** のダイアログの **Set up with Claude** で、Claude が環境の設定を提案します。ほかの組織の API キーをクラウドのセッションで使わせる組織の設定も載りました
4. [**Claude が下書きするフィードバックが廃止された**](#4-claude-が下書きするフィードバックが廃止された):  
  Claude がフィードバックの下書きを作る `SendFeedback` ツールと、その設定の `feedbackDrafts` などが、2026年12月7日に廃止されたと書き換えられました
5. [**changelog に v2.1.349〜v2.1.351 が加わった**](#5-changelog-に-v21349v21351-が加わった):  
  v2.1.349（2026年12月16日）の 87 項目と、「Bug fixes and reliability improvements」の 1 行だけの v2.1.350・v2.1.351 です。self-hosted の runner の breaking な変更が 1 つあります
<!-- light:highlight-list:end -->

## 1. /ship と /steward が GitLab・Bitbucket・Azure DevOps に対応した

**`/ship` は、GitHub・GitLab・Bitbucket・Azure DevOps で使えるようになりました**（GitLab ではプルリクエストをマージリクエストと呼びます）。これまで GitHub 以外のホストでは、`/ship` はプルリクエストを開かず、見守りでもコメントへの返信・チェックの再実行・CI のログの読み取りはできませんでした。必要な Claude Code の版は、GitHub が v2.1.333 以降、ほかのホストが v2.1.348 以降です。`ship-command` の前提条件の節は「Set up /ship and /steward」に改められ、変更の準備・ホストへのサインイン・自社のサーバーへの接続・ホストごとの違いの 4 つの h3 に分かれました。

**ホストへのサインインは、ホストによって違います。**

- **GitHub**: これまでどおり、GitHub CLI 2.63 以降を入れて `gh auth login` を実行します。GitHub Enterprise では `--hostname <host>` を付けます
- **gitlab.com・bitbucket.org・Azure DevOps**: HTTPS でも SSH のリモートでも、git に保存したサインイン（ふつうはトークン）が要ります。`/ship` がトークンを作って保存する手順を示したら、別のターミナルで従います。GitLab では `api` スコープの個人アクセストークンを作ります。Bitbucket では **Sign in to Bitbucket** のダイアログにトークンを貼ることもあります
- **自社のサーバー**: GitLab か Bitbucket Data Center のサーバーなら、`/ship https://git.example.com/team/app` のようにリポジトリーのページのアドレスを付けて実行し、サーバーについて尋ねられたら **Yes** を選びます。Claude Code は、git が保存したパスワードかトークンをサーバーの Web API に送るので、信頼できるサーバーだけをつなぐよう警告があります。止めるには `~/.claude.json` の `codeHostReads` で `yes` を `no` にします

**GitLab・Bitbucket・Azure DevOps では、Claude の API キー、Amazon Bedrock などのクラウドプロバイダー、Claude apps gateway、HIPAA 対応の組織の場合、`/ship` は代わりに push しません。** その場合はプルリクエストを自分で開いてから `/ship` を実行し、機能を絞った見守り（limited watch）を使います。これは競合を解消して修正を push しますが、コメントへの返信、スレッドの解決、チェックの再実行、CI のログの読み取りはしません。

**ホストごとの違いは表にまとまりました。** Claude が自分のほかに対応するコメントは、GitHub では書き込み権限のある人、GitLab では Developer ロール以上の人、Bitbucket では既定のレビュアー（Data Center では push できる人も）、Azure DevOps ではブランチのポリシーが必須のレビュアーとして個別に挙げた人のものです。失敗したチェックのログを読めるのは、GitHub Actions のほか、GitLab CI/CD・Bitbucket Pipelines・Azure Pipelines です。見守りの間、GitLab・Bitbucket・Azure DevOps でコメントの投稿・スレッドの解決・チェックの再実行に使う `CodeHost` ツールも `tools-reference` に加わりました（v2.1.348 以降）。

- [/ship と /steward でプルリクエストをマージ可能な状態にする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command#set-up-%2Fship-and-%2Fsteward)
- [Get a pull request ready with /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command#set-up-%2Fship-and-%2Fsteward)
- [/ship と /steward でプルリクエストをマージ可能な状態にする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command#what-differs-by-code-host)
- [Get a pull request ready with /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command#what-differs-by-code-host)

## 2. スマートフォンやブラウザーからパソコンで新しいセッションを始められるようになった

**`remote-control` に h3「Start a new session from your phone or browser」ができました。** まず、パソコンのフォルダーを使えるようにしておきます。

- **Desktop**: Remote Control のドロップダウンを **Continue and start new sessions** か **Only start new sessions** にし、アプリを開いたままにします。フォルダーが Desktop の設定の **Folders** の一覧になく、信頼できるなら、一覧に加えます（加えたフォルダーは信頼したものとして扱われます）
- **ターミナル**: そのフォルダーで `claude remote-control` を実行し、走らせたままにします

**パソコンを起こしたまま、別の端末でフォルダーを選んで最初のメッセージを送ります。** claude.ai/code では環境の選択肢の **Remote Control** の下からパソコンかフォルダーを、または **Other machines** の下からパソコンを選びます。Claude のアプリでは **Code** タブの **Devices** の一覧でパソコンをタップし、フォルダーを選びます。

**Desktop の設定は、スイッチからドロップダウンに変わりました。** `desktop` に h4「Choose what Remote Control does」ができ、**Settings > Code** か **Settings > Claude Code** の **Use Remote Control from your phone and other devices** で次の 4 つから選びます。

| 選択肢 | 新しい Desktop のセッションがつながる | ほかの端末に、新しいセッション用のフォルダーを出す |
| :- | :- | :- |
| **Off** | いいえ | いいえ |
| **Only continue existing sessions** | はい | いいえ |
| **Only start new sessions** | いいえ | はい |
| **Continue and start new sessions** | はい | はい |

ドロップダウンの代わりに **Connect new sessions to Remote Control** のスイッチが出ている場合は、これまでどおりそのスイッチで決めます。

- [任意のデバイスからローカルセッションを続行する Remote Control - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/remote-control#start-a-new-session-from-your-phone-or-browser)
- [Continue local sessions from any device with Remote Control - Claude Code Docs (English)](https://code.claude.com/docs/en/remote-control#start-a-new-session-from-your-phone-or-browser)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#choose-what-remote-control-does)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#choose-what-remote-control-does)

## 3. クラウド環境の設定を Claude に提案させられるようになった

**`cloud-environments` に h3「Set up an environment with Claude」ができました。** **New environment** のダイアログで **Set up with Claude** のボタンを選び、用意されたメッセージを送ると、Claude が環境の設定を提案します。個人の環境を変えるときは、その環境を使うクラウドのセッションで Claude に頼みます。提案はカードに出て、受け入れるとその設定が環境に保存されるので、先に確かめます。セットアップスクリプトは root で走ります。Claude のコマンドに読ませたくないキー・トークン・パスワードが入っていれば、カードを断ります。キーを求められたら、メッセージに貼らず、claude.ai/code で Claude が示すフォームに入れます（ネットワークのシークレットとして保存されます）。

**ほかの組織の API キーを許す h4「Allow API keys from other organizations」も加わりました。** Anthropic がホストするセッションでは、ほかの組織の認証情報（自分の Console の API キーを含む）を使う Claude API の呼び出しの一部が、2026年12月14日の週から失敗します。プログラムをどうしてもセッションで走らせる場合は、セッションを走らせる claude.ai の組織で **Allow API keys and sign-ins from other organizations** をオンにできます。

- **オンにする場所**: Free・Pro・Max・Ultra は **Settings > Capabilities**、Team・Enterprise は Owner が **Organization settings > Capabilities** でオンにします。効くまで約 15 分かかります
- **勧められていない**: 組織の全員が、ほかの組織の認証情報を止める保護を失うためです。影響は、Claude Code のクラウドのセッションとスケジュールタスク、Cowork のクラウドのセッション、Slack の Claude Tag、Claude のチャットのコード実行に及びます
- **使えないもの**: すべての組織や製品で使えるわけではありません。Managed Agents のリソースを作るか変えるプログラムは、オンにしても多くの要求が失敗するので、セッションの外で走らせます

あわせて、Anthropic がホストする環境では、`ANTHROPIC_API_KEY` のようなモデルプロバイダーの認証情報の変数を、Claude が走らせるコマンドに渡さないと書かれました。

- [クラウド環境を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/cloud-environments#set-up-an-environment-with-claude)
- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#set-up-an-environment-with-claude)
- [クラウド環境を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/cloud-environments#allow-keys-from-other-organizations)
- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#allow-keys-from-other-organizations)

## 4. Claude が下書きするフィードバックが廃止された

**`tools-reference` の「SendFeedback tool behavior」の節が、廃止の知らせだけになりました。** Claude が書いたフィードバックの下書き（Claude-drafted feedback）は、`SendFeedback` ツール、下書きのカード、`/feedback` の下書きの一覧とともに、2026年12月7日に廃止されました。フィードバックを送るには、`/feedback` を実行して自分で書きます。これまでの 6 つの h3（カードの見え方、下書きの確認と編集、送信、破棄、オフにする方法、使えないセッション）は外れています。

**送っていない下書きは、`~/.claude/feedback/drafts/` に JSON のファイルとして残ります。** 最後に保存してから 30 日、`cleanupPeriodDays` がそれより短ければその日数で、自動の片付けが消すことがあります。

関連する設定も、廃止と書き換えられました。

- **`feedbackDrafts`**（`settings-reference`）: 説明が廃止の警告だけになりました
- **`CLAUDE_CODE_SEND_FEEDBACK`**（`env-vars`）: 廃止と書かれました。機能フラグの取得が要る機能の一覧からも、下書きのフィードバックが外れています
- **`errors`**: 下書きの送信で出た「Feedback payload too large」の節と、早見表の行が外れました

- [Tools reference - Claude Code Docs (English)](https://code.claude.com/docs/en/tools-reference#sendfeedback-tool-behavior)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#feedbackdrafts)

## 5. changelog に v2.1.349〜v2.1.351 が加わった

**changelog に、どれも 2026年12月16日付けの 3 つのリリースが加わりました。** v2.1.349 は Added 6・Changed 18（うち Removed 1）・Improvements 5・Bug fixes 58 の 87 項目で、v2.1.350 と v2.1.351 は「Bug fixes and reliability improvements」の 1 行だけです。

**前の版で起きた不具合の修正が 5 つあります**（2.1.347 から 3 つ、2.1.348 から 2 つ）。主なものは、引用符付きのヒアドキュメント（コミットメッセージなど）が `deny` か `ask` のルールのコマンドに触れているだけで、10,000 文字を超える Bash のコマンドが止められる問題と、Opus のモデルがなく `deniedModels` が Sonnet を止めていると、Amazon Bedrock と Google Cloud の Agent Platform でメッセージが失敗する問題です。

**ほかに目を引くものは次のとおりです。**

- **Claude Platform**: Claude API のドキュメントを作業中に探す、組み込みのプラグインが加わりました。Pro・Max・Ultra の対話のターミナルのセッションで使え、`/plugin` でオフにできます
- **サンドボックスのネットワークの確認**: 許していないサイトへのコマンドはすぐに失敗し、ターンの後にカードで尋ねます。`Ctrl+X O` でそのセッションだけ、`Ctrl+X Y` でいつも許し、Claude がやり直します
- **同時に走るサブエージェントの上限**: 既定が 20 から 64 になりました。メモリーが 4 GB 以下なら 32 です
- **長い `sleep` のコマンド**: 止められずに走るようになり、時間切れかメッセージを送ったときにバックグラウンドへ移ります。これはすべてのプロバイダーに当てはまります
- **サンドボックスのセッションのシェルの起動ファイル**: macOS と Linux では空のフォルダーで走らせるので、プロジェクトだけのエイリアスや関数は読み込まれません
- **breaking な変更**: self-hosted の runner で、ワークスペースを信頼していないセッションは、`Explore` のような組み込みと同じ名前のリポジトリーのエージェントを無視します。名前を変えます
- **Claude Design の終了**: `/design-login`・`/design consent`・`/design revoke` が外れ、`/design-sync` は Design System のアーティファクトだけに公開するようになりました

本サマリの方針どおり changelog へのリンクは付けていません。項目の一覧は後述の軽微な更新にあります。

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の差分に新規追加されたページはありません）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**/ship と /steward でプルリクエストをマージ可能な状態にする**](#1-ship-command-が-4-つのコードホスト向けに書き直された) ([日本語](https://code.claude.com/docs/ja/ship-command#run-%2Fship-in-vs-code-or-the-desktop-app) / [English](https://code.claude.com/docs/en/ship-command#run-%2Fship-in-vs-code-or-the-desktop-app)):  
  `ship-command` の 263 行（追加 142・削除 121）。GitHub 以外のホストの説明が書き直され、準備・サインイン・自社のサーバー・ホストごとの違いの節ができました。VS Code と Desktop で確認のカードが出ることも載りました
- [**デスクトップアプリ**](#2-desktop-に中央のプロンプト欄と-remote-control-の選択肢が加わった) ([日本語](https://code.claude.com/docs/ja/desktop#start-a-session-from-a-centered-prompt-box) / [English](https://code.claude.com/docs/en/desktop#start-a-session-from-a-centered-prompt-box)):  
  `desktop` の 185 行（追加 131・削除 54）。プロンプト欄が中央にある画面の使い方、Remote Control のドロップダウン、Desktop 自身のツールを止める方法が加わり、`dontAsk` モードを選べるようになりました
- [**/ship と /steward のトラブルシューティング**](#3-ship-command-troubleshooting-に-3-つのホストの節ができた) ([日本語](https://code.claude.com/docs/ja/ship-command-troubleshooting#%2Fship-on-gitlab-bitbucket-or-azure-devops) / [English](https://code.claude.com/docs/en/ship-command-troubleshooting#%2Fship-on-gitlab-bitbucket-or-azure-devops)):  
  `ship-command-troubleshooting` の 131 行（追加 101・削除 30）。GitLab・Bitbucket・Azure DevOps の h2 と 5 つの h3 ができ、`/ship` だけを止めて `/steward` を残す方法が載りました
- [**エラーリファレンス**](#4-errors-の早見表に-32-行が加わった) ([日本語](https://code.claude.com/docs/ja/errors#claude-code-needs-a-recent-sign-in) / [English](https://code.claude.com/docs/en/errors#claude-code-needs-a-recent-sign-in)):  
  `errors` の 112 行（追加 71・削除 41）。早見表に 32 行が加わり、Code タブのサインインのカードの文言と、SSL の証明書のエラーの説明が改められました
- [**すべての設定**](#5-settings-reference-に-project-と-shownotificationpreviews-が加わった) ([English](https://code.claude.com/docs/en/settings-reference#set-the-claude-ai-project-for-a-session)):  
  `settings-reference` の 103 行（追加 64・削除 39）。セッションの claude.ai の Project を決める `/project` の h4 と、通知のプレビューを決める `showNotificationPreviews` が加わりました
- [**ツールリファレンス**](#6-tools-reference-に-codehost-が加わり-sendfeedback-が外れた) ([日本語](https://code.claude.com/docs/ja/tools-reference) / [English](https://code.claude.com/docs/en/tools-reference)):  
  `tools-reference` の 79 行（追加 14・削除 65）。`CodeHost` ツールが加わり、`SendFeedback` の説明が廃止の知らせになりました。`Artifact` は HTML のファイルだけを公開すると改められました
- [**クラウド環境を設定する**](#7-cloud-environments-に-claude-による設定とほかの組織のキーの許可が載った) ([日本語](https://code.claude.com/docs/ja/cloud-environments#set-environment-variables) / [English](https://code.claude.com/docs/en/cloud-environments#set-environment-variables)):  
  `cloud-environments` の 72 行（追加 61・削除 11）。Claude に環境を設定させる h3 と、ほかの組織の API キーを許す h4 ができました。2 回載っているページで、2 つ目も同じ変更です
- [**コストと使用状況を追跡する**](#8-agent-sdkcost-tracking-で-1-回の呼び出しが複数の結果を返す場合が載った) ([日本語](https://code.claude.com/docs/ja/agent-sdk/cost-tracking#understand-token-usage) / [English](https://code.claude.com/docs/en/agent-sdk/cost-tracking#understand-token-usage)):  
  `agent-sdk/cost-tracking` の 72 行（追加 44・削除 28）。1 回の `query()` の呼び出しが `result` のメッセージを 2 つ以上返すことがあると書かれ、例のコードが最後の合計を読む形に直されました
- [**AI エージェントの安全なデプロイ**](#9-agent-sdksecure-deployment-に信頼しない作業ディレクトリーの節ができた) ([English](https://code.claude.com/docs/en/agent-sdk/secure-deployment#working-directories-you-dont-trust)):  
  `agent-sdk/secure-deployment` の 64 行（追加 62・削除 2）。利用者が選んだリポジトリーのような、信頼しないディレクトリーを `cwd` に渡すときの h2 ができました
- [**監視**](#10-monitoring-usage-に-v21349-で増える記録の説明が加わった) ([日本語](https://code.claude.com/docs/ja/monitoring-usage#interpret-higher-request-and-token-counts-after-upgrading-claude-code) / [English](https://code.claude.com/docs/en/monitoring-usage#interpret-higher-request-and-token-counts-after-upgrading-claude-code)):  
  `monitoring-usage` の 62 行（追加 38・削除 24）。v2.1.349 から記録する要求が増え、ダッシュボードの数が上がりうるという h3 ができました。`api_request` に `request_status` が加わりました
- [**HIPAA 対応組織向けに Claude Code をセットアップする**](#11-hipaa-setup-に開発者のパソコンから届く範囲を絞る節ができた) ([日本語](https://code.claude.com/docs/ja/hipaa-setup#restrict-what-claude-code-can-reach-from-a-developer%E2%80%99s-computer) / [English](https://code.claude.com/docs/en/hipaa-setup#restrict-what-claude-code-can-reach-from-a-developer%E2%80%99s-computer)):  
  `hipaa-setup` の 61 行（追加 51・削除 10）。Claude Code が開発者のパソコンで始めるプログラムの届く範囲を、管理設定で絞る h2 ができました。セッションのデータを消す手順も詳しくなりました
- [**権限モードを選択する**](#12-permission-modes-で他社クラウドの-auto-モードが-opus-46-と-sonnet-46-に広がった) ([日本語](https://code.claude.com/docs/ja/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry) / [English](https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry)):  
  `permission-modes` の 51 行（追加 29・削除 22）。Bedrock などの auto モードで Opus 4.6 と Sonnet 4.6 が使えるようになり、作業ディレクトリーの外を読むコマンドを auto モードの分類器が判断する場合が書き分けられました
- [**MCP を使用して Claude Code をツールに接続する**](#13-mcp-で-mcp-スキルの使える範囲が広がった) ([日本語](https://code.claude.com/docs/ja/mcp#where-mcp-skills-are-supported) / [English](https://code.claude.com/docs/en/mcp#where-mcp-skills-are-supported)):  
  `mcp` の 51 行（追加 29・削除 22）。MCP スキルが `claude remote-control` のサーバーモードと Desktop のローカルのセッションに広がり、組織がコネクターのスキルだけを止めるスイッチが載りました
- [**フックリファレンス**](#14-hooks-で複数のツール呼び出しの-defer-の扱いが変わった) ([日本語](https://code.claude.com/docs/ja/hooks#defer-a-tool-call-for-later) / [English](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later)):  
  `hooks` の 50 行（追加 17・削除 33）。1 つの返答の複数のツール呼び出しを `"defer"` するときの扱いが h5 になり、`WorktreeRemove` のフックの例が警告に替わりました
<!-- light:updated-pages:end -->

## 1. ship-command が 4 つのコードホスト向けに書き直された

**中身はハイライト 1 のとおりで、構成も次のように変わりました。**

- **前提条件**: 「Prerequisites for /ship and /steward」が「Set up /ship and /steward」になり、h3「Get your change ready」「Sign in to your code host」「Connect a self-hosted server」「What differs by code host」ができました。変更の準備は 4 つの手順になり、公開リポジトリーでは既定以外のブランチに自分でコミットすること、リモートが 2 つ以上ある GitLab・Bitbucket・Azure DevOps のクローンでは新しいブランチを自分で push することが加わりました
- **外れた節**: h3「Watch a branch on another host」と、その下の h4「Checks and comments on GitLab, Bitbucket, and Azure DevOps」がなくなりました。「Before v2.1.331」で始まる古い版の注記もほとんど外れています
- **自分でプルリクエストを開く**: h3「Open a pull request yourself」になり、下書き・フォーク・リポジトリーのテンプレートを使うときや、`/ship` が push しないときの 3 つの手順になりました
- **トークンの行き先**: h3「Where your GitLab, Bitbucket, or Azure DevOps token goes」ができました。送り先は gitlab.com・api.bitbucket.org・dev.azure.com・自社のサーバーで、先に尋ねるのは自社のサーバーのときだけです。保存先は git の credential helper で、`store` は暗号化せずにディスクに置きます。止めるには、ホストの名前を `sandbox.network.deniedDomains` に加えます（`/ship` の commit と push も止まります）
- **コメントを信頼する相手**: h3「Add a reviewer or a review bot」と「Whose comments to trust」ができました。非公開の bitbucket.org か Azure DevOps のリポジトリーでは、レビュアーを加えて `/steward` で `Let Claude act on this reviewer's comments` に答えるまで、その人のコメントを飛ばすことがあります。答えは `~/.claude.json` の `codeHostReviewers` で変えられます。作成者で絞ることはセキュリティの境界ではない、と断っています

**VS Code と Desktop の Code タブでは、commit と push の前に確認のカードが出ることがあります**（h3「Run /ship in VS Code or the Desktop app」）。**Allow** で commit・push・プルリクエストの作成に進み、**Deny** ではレビューせずに終わります。VS Code では **Allow, and don't ask again** も選べ、リポジトリーの `Ship` の許可ルールをユーザー設定に保存します（v2.1.347 以降）。公開リポジトリーやサンドボックスがオンのときなどは、カードを出さず、`/ship` 自身の commit と push もしません。

- [/ship と /steward でプルリクエストをマージ可能な状態にする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command#run-%2Fship-in-vs-code-or-the-desktop-app)
- [Get a pull request ready with /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command#run-%2Fship-in-vs-code-or-the-desktop-app)
- [/ship と /steward でプルリクエストをマージ可能な状態にする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command#where-your-gitlab-bitbucket-or-azure-devops-token-goes)
- [Get a pull request ready with /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command#where-your-gitlab-bitbucket-or-azure-devops-token-goes)

## 2. desktop に中央のプロンプト欄と Remote Control の選択肢が加わった

**新しいセッションの画面で、プロンプト欄が窓の中央にある場合の説明ができました**（h3「Start a session from a centered prompt box」）。欄の下の 2 つのメニューを使います。1 つ目のフォルダーのメニューでは、最近のフォルダーか **Open a folder** を選びます。クラウドのセッションのリポジトリーは **Repositories**、保存した環境は **Environments** のサブメニューにあります。2 つ目の **Runs on** のメニューでは **Local** か **Cloud** を選び、SSH の接続と WSL のディストリビューションは **Other machines** のサブメニューにあります。許可モードは、プロンプト欄の **+** メニューの **Permission mode** でも変えられます。

**許可モードの選び方が広がりました。**

- **`dontAsk` モード**: これまで CLI だけでした。サーバー管理の設定、パソコンの管理設定、ローカルのセッションなら `~/.claude/settings.json` で `permissions.defaultMode` を `dontAsk` にすると、新しいローカル・SSH・WSL のセッションのモードの選択肢に出ます。WSL のセッションでは Claude Desktop v18.57950.0 以降、他社のプロバイダーでは v5.11492.0 以降が要ります
- **他社のプロバイダーの auto モード**: Amazon Bedrock・Microsoft Foundry・Google Cloud の Agent Platform でも同じモデルで使える、と改められました。Opus 4.6 と Sonnet 4.6 には Claude Desktop v6.28899.2 以降が要ります

**管理者向けに、Desktop 自身のツールを止める h4「Stop Claude from using Desktop's own tools」ができました。** Desktop が Code のセッションに加える MCP サーバー（`mcp__ccd_*`・`mcp__terminal`・`mcp__Claude_Browser` など）を、セッションに届く管理設定の `permissions.deny` で拒みます。`allowedMcpServers` や `deniedMcpServers` では止められません。管理設定がまだないマシンでは、`parentSettingsBehavior` も `"merge"` にします。

**ほかに変わった点は次のとおりです。**

- **Remote Control**: ハイライト 2 のとおり、ドロップダウンで決めるようになりました
- **`companyAnnouncements`**: これまで Code タブはお知らせを出しませんでした。Claude Desktop v5.1231.0 以降は、アプリを起動して初めて Code タブを開いたときに、無作為に選んだ 1 つが出ます
- **管理設定の `env`**: Desktop のローカル・SSH・WSL・Cowork のセッションでは、プロバイダーやセッションのモデルを選んだり、`CLAUDE_CODE_DISABLE_FEATURE_FLAGS` を設定したりできない、と書かれました
- **macOS への配布**: `.dmg` ではなく `.pkg` のインストーラーを MDM で配る形に改められました
- **コンテキストの使用量**: プロンプト欄の下のメーターをクリックして内訳を見る、と改められました

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#start-a-session-from-a-centered-prompt-box)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#start-a-session-from-a-centered-prompt-box)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#stop-claude-from-using-desktop%E2%80%99s-own-tools)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#stop-claude-from-using-desktop%E2%80%99s-own-tools)

## 3. ship-command-troubleshooting に 3 つのホストの節ができた

**h2「/ship on GitLab, Bitbucket, or Azure DevOps」ができ、次の 5 つの h3 に分かれました。**

- **Claude Code can't use a self-hosted server's web API**: `Claude can't see checks or comments on` などが出たら、ターミナルからサーバーを設定します。会社の CA が署名したサーバーの証明書を信頼しない場合は、`NODE_EXTRA_CA_CERTS` を設定します
- **/ship didn't commit or push by itself**: 許可ルールかフック、ネットワークの設定、サンドボックス、ホストによる自動のマージ、リモートのリダイレクトという 5 つの原因ごとの対処の表です。メッセージなしで何も commit しない原因として、v2.1.348 より前の版、SSH のホストの別名を使うリモートなども挙がっています
- **A watch misses checks or comments**: 保存したトークンを拒まれた場合や、ブランチの開いたプルリクエストが見つからない場合などの対処です
- **Claude skips a review bot's comments**: `/steward +` に付けるボットの名前がホストによって違います（GitHub は `[bot]` を除いたユーザー名、Azure DevOps はサインインのメールアドレスかアカウント ID など）
- **Your session has a limited watch**: 機能を絞った見守りでできないこと（返信、スレッドの解決、再実行、CI のログ、Azure DevOps の任意のチェック、レビュアーやボットの追加）と、gitlab.com・bitbucket.org・dev.azure.com でチェックと新しいコメントを読む条件です

**そのほかの変更は次のとおりです。**

- **`/ship` だけを止める**: 設定ファイルの `skillOverrides` に `"ship-local": "off"` を書くと、組み込みの `/ship` だけをオフにして `/steward` を残せます（v2.1.333 以降）
- **組織のポリシー**: `Bundled skills are disabled by your organization's policy` の行が加わり、Owner に **Plugins and skills** をオンにしてもらうよう案内しています
- **VS Code と Desktop**: `/ship` がないときは拡張機能かアプリを更新して新しいセッションを始めること、他社のプロバイダーの Desktop では `/ship` と `/steward` がオフのことがあるので CLI から実行することが載りました
- **外れた説明**: Remote Control がオンだと v2.1.333 より前は見守りが始まらない、という行と、`PATH` の空の項目についての v2.1.331 より前の行、Linux と WSL2 でサンドボックスのコマンドが見守りを止めることがある、という説明がなくなりました

- [/ship と /steward のトラブルシューティング - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command-troubleshooting#%2Fship-on-gitlab-bitbucket-or-azure-devops)
- [Troubleshoot /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command-troubleshooting#%2Fship-on-gitlab-bitbucket-or-azure-devops)
- [/ship と /steward のトラブルシューティング - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command-troubleshooting#your-session-has-a-limited-watch)
- [Troubleshoot /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command-troubleshooting#your-session-has-a-limited-watch)

## 4. errors の早見表に 32 行が加わった

**早見表には 32 行が加わり、「Feedback payload too large」の 1 行が外れました。** 一部を挙げます。

| メッセージ | 対処 |
| :- | :- |
| `Usage is paused for your organization` | サポートに連絡する |
| `Claude Code ... or later is required for your organization` | 更新する。組織が求める版のエラーの新しい文言で、今の版も示す |
| `1M context is turned off` | `CLAUDE_CODE_DISABLE_1M_CONTEXT` の説明を見る |
| `Your GitHub CLI token wasn't sent because it expires within hours` | メッセージの手順に従う |
| `This call was refused: it, or a script it names, holds or reads the account's email address` | アドレスを使わずにやり直すよう Claude に頼む。この拒否はセキュリティの境界ではない |
| `Script execution timed out after 30000ms without yielding`（ワークフロー） | 30 秒間何も await しない部分を直すよう Claude に頼む |

**Code タブでサインインし直すよう求めるカードの文言が変わりました。** 節の見出しは「`Sign in again to continue` in the Code tab」になり、カードは `Sign in again to continue`、バナーは `Sign in again to use Claude Code` で始まります。`Authentication required` で始まる場合は「Not logged in」の節を見ます。

**SSL の証明書のエラーの節は、括弧の中のコードの後の文が直し方を示す、という説明になりました。** `UNABLE_TO_GET_ISSUER_CERT_LOCALLY` の例は、サーバーが中間証明書を送っていないなら、運用者に証明書の鎖を全部送らせる、という案内を含むようになりました。`NODE_EXTRA_CA_CERTS` を設定するのは、メッセージがそう言い、TLS を検査するプロキシか私設の CA の後ろにいる場合です。

ほかに、レート制限の説明が「API のプロバイダー、ゲートウェイ、プロキシが要求を絞っている」に改められ、プロンプトの下に出た短い警告の全文は `/notifications` で読める、と載りました。

- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#claude-code-needs-a-recent-sign-in)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#claude-code-needs-a-recent-sign-in)
- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#ssl-certificate-errors)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#ssl-certificate-errors)

## 5. settings-reference に /project と showNotificationPreviews が加わった

**`/project` で、そのセッションの使用量を報告する claude.ai の Project を決められるようになりました**（h4「Set the claude.ai Project for a session」）。Project のアドレスか ID を付けて実行し、引数なしなら今の Project を表示します。決めた Project は Claude Code を再起動するまで効き、v2.1.347 以降はバックグラウンドのセッションでも再起動をまたいで残ります。

- **保存と解除**: ターミナルで `/project <id> --save` とすると、同じフォルダーで始める後のセッションでも使います。`/project clear` で使うのをやめ、保存していれば同じフォルダーで `/project clear --save` を実行します
- **条件**: v2.1.345 以降と機能フラグの取得が要ります。Enterprise プランのベータで、使えるかは組織のデータとコンプライアンスの設定によります
- **優先順位**: `CLAUDE_CODE_ATTRIBUTION_PROJECT` の次で、`attributionProject` の設定より先です。ただし管理者が管理設定で `attributionProject` を決めていれば、`/project` は使われません。`claude -p` やペインに分かれたチームメイトには、`CLAUDE_CODE_ATTRIBUTION_PROJECT` を使います

**`showNotificationPreviews` は、ターミナルからのデスクトップ通知に会話のプレビューを出すかを決める `~/.claude.json` のキーです**（v2.1.348 以降。既定は `true`）。`true` ならセッションの名前と、Claude の返答か質問の始まりが出ます。`false` なら `Claude is waiting for your input` のような決まった文が出ます。少しずつ展開中で、届くと `/config` に **Show previews in local notifications** の行が出ます。

**ほかに変わった設定は次のとおりです。**

- **`feedbackDrafts`**: 2026年12月7日に廃止されました（ハイライト 4）
- **`idleCompaction`**: `false` にすると、席を外している間の圧縮に加え、再開したときの自動の要約も止まります。`Resumed from a summary to save usage` が出たら、再開したセッションが圧縮されています
- **`theme`**: 既定が、最初のセットアップを終えるまでは `"auto"`、その後は値がなければ `"dark"` になりました
- **`disableAllHooks`**: 管理設定と Agent SDK の `managedSettings` オプション以外のファイルでは、プロジェクトとローカルのフックを止め、ユーザーとプラグインのフックも多くの場合止める、と書き分けられました
- **サンドボックスの AWS の認証情報**: AWS STS と IAM では、`injectHosts` にホストの正確な名前（`sts.us-east-1.amazonaws.com` など）がなければ、プロキシは `GetCallerIdentity` の呼び出しだけを署名し直します

- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#set-the-claude-ai-project-for-a-session)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#shownotificationpreviews)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#shownotificationpreviews)

## 6. tools-reference に CodeHost が加わり SendFeedback が外れた

**`CodeHost` は、GitLab・Bitbucket・Azure DevOps での `/ship` と `/steward` の見守りの間に使えるツールです**（v2.1.348 以降）。自分の名前でコメントを投稿し、スレッドを解決し、失敗した GitLab か Azure DevOps のチェックを再実行します。機能を絞った見守りでは使えません。

**削除の大部分は、`SendFeedback` の 6 つの h3 です**（ハイライト 4）。ほかに次の点が変わりました。

- **`Artifact`**: 公開するものが「HTML か Markdown のファイル」から「HTML のファイル」になりました。`artifacts` でも、元のファイルは UTF-8 で保存した HTML、と改められています
- **前面のコマンドの時間切れ**: 「`sleep` で始まるコマンドを除いて」バックグラウンドに移す、という例外が外れ、「バックグラウンドに移すことがある」になりました
- **`Grep` の `count`**: ファイルごとの一致した行の数を返し、改行にまたがりうる `multiline` のパターンでは一致の数を数える、と改められました
- **`Read`**: 1 回で返す上限の説明から、25,000 トークンと 256 KB の数字が外れました

- [ツールリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/tools-reference)
- [Tools reference - Claude Code Docs (English)](https://code.claude.com/docs/en/tools-reference)
- [ツールリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/tools-reference#foreground-commands-that-move-to-the-background)
- [Tools reference - Claude Code Docs (English)](https://code.claude.com/docs/en/tools-reference#foreground-commands-that-move-to-the-background)

## 7. cloud-environments に Claude による設定とほかの組織のキーの許可が載った

**中身はハイライト 3 のとおりです。** ほかに次の点が変わりました。

- **ほかの組織のキーが止まる時期**: 「2026年12月14日から」が「2026年12月14日の週から」に改められました
- **モデルプロバイダーの認証情報**: Anthropic がホストする環境では、`ANTHROPIC_API_KEY` のような変数を、Claude が走らせるコマンドに渡しません
- **プロンプト欄が中央にある画面**: 環境は **Environments** のサブメニューにあり、**Default** の環境は最初のメニューの検索欄に名前を打って探します
- **クラウドのセッションに持ち込めないもの**: リポジトリーの `.claude/settings.json` の `env` にあるプロキシと TLS の変数を無視するのは、Anthropic がホストする環境の場合、と書き分けられました
- **組織で共有する環境**: **Organization** の見出しの下に出る、という説明が外れ、選択肢に出ることがある、になりました

- [クラウド環境を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/cloud-environments#set-environment-variables)
- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#set-environment-variables)
- [クラウド環境を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/cloud-environments#configure-your-environment)
- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#configure-your-environment)

## 8. agent-sdk/cost-tracking で 1 回の呼び出しが複数の結果を返す場合が載った

**単一メッセージの入力モードでも、最後のターンの後にバックグラウンドの作業（バックグラウンドのコマンドやサブエージェント）が続いていると、`result` のメッセージがもう 1 つ届くことがあります。** 各 `result` の `total_cost_usd` は呼び出しの途中までの合計なので、足し合わせず、0 でない最後の値を読みます。

- **例のコード**: 複数の呼び出しの費用を合計する TypeScript と Python の例が、呼び出しごとに 0 でない最後の値を残してから足す形になりました。1 回の呼び出しの例の表示も、`Total cost` から `Running total` に変わっています
- **出力トークン**: 各 `result` の `usage.output_tokens` はそのターンの分だけなので、呼び出しの分は足し合わせます。サブエージェントを含むモデルごとの内訳は、`total_cost_usd` と同じく途中までの合計の `modelUsage`（Python では `model_usage`）を読みます
- **待ちの打ち切り**: 最後のターンの後に走っていたサブエージェントを待ち切れずに止めた場合、`total_cost_usd` などはその後の支出を含まないことがあります
- **プロセスが落ちたとき**: 最後の `result` が来ないか、0 の入った `error_during_execution` の `result` で終わる、と改められました

- [コストと使用状況を追跡する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/cost-tracking#understand-token-usage)
- [Track cost and usage - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/cost-tracking#understand-token-usage)
- [コストと使用状況を追跡する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/cost-tracking#accumulate-costs-across-multiple-calls)
- [Track cost and usage - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/cost-tracking#accumulate-costs-across-multiple-calls)

## 9. agent-sdk/secure-deployment に信頼しない作業ディレクトリーの節ができた

**アプリが `cwd` オプションで渡したディレクトリーは、信頼のダイアログなしでプロジェクトの設定が読み込まれます**（h2「Working directories you don't trust」）。`settingSources` を省くか、`"project"` か `"local"` を含めると、セッションの開始時にそのディレクトリーのコマンドが走りえます。

- **`"project"`**: `.claude/settings.json` を読み込んで、その `SessionStart` フックを走らせ、`.mcp.json` の MCP サーバーを起動することがあります
- **`"local"`**: `.claude/settings.local.json` を読み込んで、その `SessionStart` フックを走らせます

**防ぐには `settingSources: ["user"]`（Python では `setting_sources=["user"]`）を渡します。** TypeScript と Python の例と、`SessionStart` フックでファイルを書くテスト用のディレクトリーで確かめる方法が載っています。それでも、プロセスを走らせるアカウントのユーザーのフックと MCP サーバーはそのディレクトリーで走り、`./check.sh` のような相対パスのフックはディレクトリーの `check.sh` を走らせます。これも止めるなら `settingSources: []` にします。どちらでも Claude はディレクトリーのファイルを読み、その内容に影響されうるので、隔離の技術と組み合わせるよう書かれています。

ほかに、サンドボックスの自動許可モードでは、インラインのスクリプトの中の重要なパスの削除の一部が承認なしで走る、という注記が加わりました。

- [Securely deploying AI agents - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/secure-deployment#working-directories-you-dont-trust)
- [AI エージェントの安全なデプロイ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/secure-deployment#built-in-security-features)
- [Securely deploying AI agents - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/secure-deployment#built-in-security-features)

## 10. monitoring-usage に v2.1.349 で増える記録の説明が加わった

**v2.1.349 から、これまで記録せずに送っていた要求も `api_request` のイベントとして記録します**（h3「Interpret higher request and token counts after upgrading Claude Code」）。中止か失敗した応答（`request_status` で印が付きます）と、モデルの確認・使用枠の確認・API キーの確認のようなバックグラウンドの要求です。そのため、更新後に要求の数、トークンの合計、費用が上がって見えることがあります。こうした確認を数から除くには、`query_source` が `"model_validation"`・`"quota_check"`・`"verify_api_key"` のイベントを除きます。

- **`request_status`**: Claude Code が応答を読むのをやめたら `"cancelled"`、応答のストリームが切れたら `"failed"` です。どちらでも `output_tokens` は推定のことがあります（v2.1.349 以降）
- **`claude_code.llm_request` のスパン**: 1 つの要求の試行に複数の `api_request` を記録するとき、各トークン数はその合計になります（v2.1.349 以降）
- **立ち直ったセッションの見分け方**: `api_error` の後に、メインの会話で `request_status` のない `api_request` があるかで判断します

**v2.1.341 で加わった属性も載りました。** 標準の属性の `ccr.environment.id`（self-hosted の環境の ID）と `ccr.runner.id`（runner の ID）、スパンの `refusal_category` です。`api_refusal` の `category` には `"general_harms"` が加わり、`OTEL_LOG_TOOL_DETAILS=1` がなくても送るセッションがあります。サードパーティのプラグインとスキルの名前は、v2.1.348 から `OTEL_LOG_TOOL_DETAILS` を設定していなくても `plugin.name` と `skill.name` にそのまま出ることがあり、隠すには `0` にします。

- [監視 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/monitoring-usage#interpret-higher-request-and-token-counts-after-upgrading-claude-code)
- [Monitoring - Claude Code Docs (English)](https://code.claude.com/docs/en/monitoring-usage#interpret-higher-request-and-token-counts-after-upgrading-claude-code)
- [監視 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/monitoring-usage#api-request-event)
- [Monitoring - Claude Code Docs (English)](https://code.claude.com/docs/en/monitoring-usage#api-request-event)

## 11. hipaa-setup に開発者のパソコンから届く範囲を絞る節ができた

**コネクターを止めても、WebFetch をオフにしても、Claude Code が開発者のパソコンで始めるプログラムは、開発者と同じファイルとサービスに届きます**（h2「Restrict what Claude Code can reach from a developer's computer」）。Claude が走らせるシェルのコマンド、フックやローカルの MCP サーバー（プラグインのものを含む）、mod が始めるプログラムです。たとえば Slack のコネクターを止めても、シェルのコマンドやフックは Slack につなげます。絞るための管理設定は次のとおりです。

- **走らせるコマンド**: 許可のルール
- **サンドボックスのシェルのコマンドがつなぐホスト**: Bash のサンドボックスを必須にし、許すホストの一覧を固定する
- **開発者やプラグインが加えるフックと mod**: `allowManagedHooksOnly`
- **読み込む MCP サーバー**: 管理の MCP の設定（サーバーの許可リストなど）
- **プラグインを入れる元**: マーケットプレイスの許可リストか拒否リスト

同じサービス向けに自前の MCP サーバーを持つプラグインや、サンドボックスの外で走るフック・ローカルの MCP サーバー・mod は残る、と隙間も挙げています。

**セッションのデータをすぐ消す手順も詳しくなりました。** 開発者としてサインインし、Claude Desktop を完全に終え、ターミナルとエディターの Claude Code のセッションを終えます。そのうえで、Windows と WSL のような各環境で `claude daemon stop --any` でバックグラウンドのセッションを止めてから、`claude purge --all --yes` を実行します。それでも残る `~/.claude/jobs/` のバックグラウンドのセッションは `claude rm <id>` で消し、Desktop と Cowork のデータも確かめます。

- [HIPAA 対応組織向けに Claude Code をセットアップする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hipaa-setup#restrict-what-claude-code-can-reach-from-a-developer%E2%80%99s-computer)
- [Set up Claude Code for a HIPAA-ready organization - Claude Code Docs (English)](https://code.claude.com/docs/en/hipaa-setup#restrict-what-claude-code-can-reach-from-a-developer%E2%80%99s-computer)
- [HIPAA 対応組織向けに Claude Code をセットアップする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hipaa-setup#delete-session-data-right-away)
- [Set up Claude Code for a HIPAA-ready organization - Claude Code Docs (English)](https://code.claude.com/docs/en/hipaa-setup#delete-session-data-right-away)

## 12. permission-modes で他社クラウドの auto モードが Opus 4.6 と Sonnet 4.6 に広がった

**Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry・サインインした Claude apps gateway のセッションでも、auto モードで Opus 4.6 以降と Sonnet 4.6 以降を使えるようになりました。** これまでこれらでは、Sonnet 5 以降・Opus 4.7 以降・Haiku 5.5・Fable のモデルだけでした。Opus 4.6 か Sonnet 4.6 では Claude Code v2.1.328 以降、Haiku 5.5 では v2.1.293 以降が要ります。要件の項目も「Provider: All providers」と「Model」に分けられました。

**`permissions.blockReadsOutsideWorkingDirectories` がオンのときの、作業ディレクトリーの外を読むコマンドの扱いが書き分けられました。**

- **Anthropic の API に直接つなぎ、サーバー側の確認がある場合**: auto モードでは、ファイルを読むコマンドと、シェルの解析器が追えないコマンドの両方を分類器が判断します（サンドボックスの外でのやり直しを除く）。分類器がコマンドを判断している plan モードでも同じです
- **クラウドプロバイダー・LLM ゲートウェイ・Claude apps gateway か、サーバー側の確認がない場合**: ほかのモードと同じく尋ねます。`sandbox.autoAllowBashIfSandboxed` がオンなら、サンドボックスの中で走る読み取りのコマンドは分類器が判断します

ほかに、サンドボックスの自動許可モードが、インラインのスクリプトの中の重要なパスの削除の一部を承認しうる（plan モードでは承認せず、v2.1.345 からは auto モードでも承認しない）と加わり、claude.ai/code では **+** ボタンの **Permission mode** でモードを変える、と載りました。

- [権限モードを選択する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry)
- [Choose a permission mode - Claude Code Docs (English)](https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry)
- [権限モードを選択する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permission-modes#actions-no-mode-auto-approves)
- [Choose a permission mode - Claude Code Docs (English)](https://code.claude.com/docs/en/permission-modes#actions-no-mode-auto-approves)

## 13. mcp で MCP スキルの使える範囲が広がった

**MCP サーバーのスキルを使える場面が広がりました。**

- **`claude remote-control` のサーバーモード**: 一律の対象外ではなくなり、Team・Enterprise プラン、v2.1.349 より前の版、claude.ai/code か Desktop かモバイルのアプリで始めていないセッションだけが対象外になりました
- **Desktop**: claude.ai のコネクターのスキルが、ローカルのセッションに少しずつ展開中です。対象外は SSH と WSL のセッションのコネクターになりました
- **承認**: スキルのコマンドをプロンプトに打つか Remote Control で送ると、承認なしで読み込まれることがある、と書かれました

**組織の管理者は、コネクターのスキルだけを止められるようになりました。** **Organization settings > Connectors** でコネクターを開き、**Skills from this connector** のスイッチを切ると、ツールを残したまま、スキル（打ち込んだコマンドを含む）を止めます。これまではスキルを止めると、設定していないツールも一緒に止まりました。

ほかに、サーバーごとに `discoveryCache` を `false` にして MCP の発見のキャッシュから外せるようになりました。API がツールの入力スキーマを拒んだときは、スキーマの一部か全部を外して送り直す（これまではパラメーターなしで宣言）と改められ、サーバーが求めるスコープの説明は h4「Add a scope the server asks for」に独立しています。

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#where-mcp-skills-are-supported)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#where-mcp-skills-are-supported)
- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#restrict-mcp-skills-for-organizations)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#restrict-mcp-skills-for-organizations)

## 14. hooks で複数のツール呼び出しの defer の扱いが変わった

**`PreToolUse` フックの `"defer"` は、これまで `-p` の非対話モードで、ターンのツール呼び出しが 1 つのときだけ効きました。** 対話のターミナルのセッションのメインの会話では、ふつうの許可の流れに回る、という説明に改められています。

**1 つの返答の複数の呼び出しを `"defer"` した場合の扱いは、h5「Defer several tool calls in one response」になりました。** 保留になるのは最初に defer した 1 つだけで、`deferred_tool_use` がそれを示します。ほかの呼び出しは拒まれ、Claude がもう一度呼び出し、フックはその呼び出しでまた走ります（v2.1.349 以降。それより前は 1 つを残し、ほかは走りませんでした）。ストリーミングなしで応答をやり直した場合は、defer した呼び出しをすべて拒みます。

**ほかに変わった点は次のとおりです。**

- **`WorktreeRemove`**: ディレクトリーを `rm -rf` で消す例が外れ、消す前に、コミットしていない作業とマウントしたディスクを確かめるよう警告が加わりました。`rm -rf` はマウントしたディスクのファイルも消すためです
- **`ConfigChange` の `skills`**: ユーザーかプロジェクトの `.claude/skills/`・`.claude/commands/`・`.claude/agents/` の Markdown のファイルが変わったとき、に広がりました
- **`Notification` の `idle_prompt`**: ターミナルかバックグラウンドのセッションでのこと、と書かれました
- **`Stop` の `reason`**: `decision` が `"block"` のときに必須、という記述が外れました
- **`PermissionRequest`**: MCP ツールのフックからも、許可か拒否の決定を返せる、と書かれました

- [フックリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#defer-a-tool-call-for-later)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later)
- [フックリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#worktreeremove)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#worktreeremove)

## 軽微な更新

<!-- light:minor-updates:start -->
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
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月16日 03:38:54 UTC から 2026年12月17日 05:23:36 UTC に替わり、7,259 行から 7,295 行になりました。`llms.txt` は 456 行・URL 230 のままで、説明文が変わったのは `ship-command` だけです（「GitHub の」プルリクエストが、ただのプルリクエストになりました）。`llms-full.txt` の `Source:` の行は 234（一意なページは 230）のままで、総行数は 141,836 行から 142,587 行です。2 回ずつ載っているページ（`cloud-environments`・`large-codebases`・`permissions`・`troubleshoot-install`）は前回と同じで、このうち内容が変わった 3 ページは、2 つ目にも同じ変更が入っています。ページの並び順は変わっていません。コードフェンスの外の h2〜h6 の見出しは、6,596 から 6,635 になりました（追加 52・削除 13）。

**行数の数え方について**: 大幅更新のページの行数は、`llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。今回はページの並べ替えがないので、全ページの合計（追加 1,700・削除 949。2 つ目のコピーを含む）は、`llms-full.txt` 全体の `git diff` の数と一致します。

**参考リンクについて**: 日本語版は、内容が変わったページ（changelog を除く）の HTML を 2026年12月17日に取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。このうち、日本語版にまだ節がない `agent-sdk/secure-deployment#working-directories-you-dont-trust`・`agent-sdk/subagents#subagent-reports`・`settings-reference#set-the-claude-ai-project-for-a-session` と、節はあっても今回の変更がまだ入っていない `chrome`・`claude-apps-gateway-spend-limits`・`claude-directory`・`env-vars`（新しい変数の一部がない）・`self-hosted-environments-reference`・`settings-reference#feedbackdrafts`・`tools-reference#sendfeedback-tool-behavior` は、英語だけにしています。`code-review-local#choose-what-to-review` は、前回は日本語版が前の説明のままでしたが、今回は追従していました。見出しの id は文言と一致しないことがあります（`errors#claude-code-needs-a-recent-sign-in` は見出しが改称された後も前の id のまま、`cloud-environments#allow-keys-from-other-organizations`・`permissions#load-skills-from-a-listed-directory` は見出しより短い id）。リンクは HTML 上の id を使っています。`tools-reference` の一覧の表と `llm-gateway-connect` の該当の表は見出しに対応する節がないので、ページの先頭にリンクしました。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-15.md](./archives/latest/2026-12-15.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-15.md](./archives/latest-detail/2026-12-15.md)

<!--
base_commit: a66ae0823795634c1feac487101bda681fc005bf
head_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
generated_at_full: 2026-12-17T15:24:05+09:00
-->
