---
対象期間: 2026年12月27日 〜 2026年12月28日
作成日: 2026-12-28
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、Code Review と PR Steward の月の支出の上限をリポジトリごとに付ける方法、`/big-bets` の使い方、シェルのコマンドを止める mod の書き方が書き込まれました**。差分に現れたのは 91 ページですが、うち 52 ページはリンク先か画像の URL だけの差し替えです。50 行以上変わった大幅更新は 4 ページです（最も多いのは `vs-code-guide` の 69 行）。新規ページと新着情報のページはなく、changelog にも変更はありません。

主要なものを以下に挙げます。

1. Code Review と PR Steward の月の支出の上限を、Owner がリポジトリごとに付けられる。全リポジトリ共通の既定の上限も決められる
2. `/big-bets` の節が書き直され、結果から作業を始める手順が載った。プランの表では、Enterprise が使えない扱いに変わった
3. シェルのコマンドを止める mod のフックは、Bash だけでなく Monitor のツールも対象にするよう書かれた。コマンドを止める 4 つの例も直された
4. `desktopSessionCleanupPeriodDays` の対象が、Claude Desktop の Code タブの記録だけだと書かれた。Cowork の記録の残り方は別の節になった
5. Python の Agent SDK に、アプリの名前を伝える `client_app` と、フックの新しい欄が載った。`can_use_tool` の例から、ダミーのフックが外れた
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Code Review と PR Steward の月の支出の上限を、リポジトリごとに付けられる**](#1-code-review-と-pr-steward-の月の支出の上限をリポジトリごとに付けられる):  
  `code-review-costs` に「Set a monthly spend limit for a repository」ができました。Owner が、リポジトリの **Edit** のダイアログで、Code Review と PR Steward に別々の上限を付けます。上限に近づいたときの動きは、この 2 つで違います
2. [**`/big-bets` の説明が書き直され、結果から作業を始める手順が載った**](#2-big-bets-の説明が書き直され結果から作業を始める手順が載った):  
  何をするコマンドか、どんなときに使うか、実行のしかた、結果から作業を始める方法に分かれました。`feature-availability` の表では、Enterprise の欄が「Owner がオンにすれば使える」から「使えない」に変わっています
3. [**シェルのコマンドを止める mod は、Bash と Monitor の両方を対象にする**](#3-シェルのコマンドを止める-mod-はbash-と-monitor-の両方を対象にする):  
  Claude は Monitor のツールでもシェルのコマンドを走らせられるため、マッチャーに両方を並べるよう `plugins/mods/events` に書かれました。Windows か PowerShell のツールを使う人がいるなら、`'PowerShell'` も加えます
4. [**Code タブと Cowork の記録の残り方が、別々の節になった**](#4-code-タブと-cowork-の記録の残り方が別々の節になった):  
  `desktopSessionCleanupPeriodDays` の対象は、Claude Desktop の Code タブのトランスクリプトだと書かれました。閉じたローカルの Cowork のセッションのトランスクリプトは、どれだけ古くても Claude Code は消しません
5. [**Python の Agent SDK に、アプリの名前とフックの新しい欄が載った**](#5-python-の-agent-sdk-にアプリの名前とフックの新しい欄が載った):  
  `ClaudeAgentOptions` の `client_app` は、Python Agent SDK 0.2.181 以降で使えます。フックの入力には、`prompt_id`・`effort`・`duration_ms`・`last_assistant_message` などが加わりました
<!-- light:highlight-list:end -->

## 1. Code Review と PR Steward の月の支出の上限を、リポジトリごとに付けられる

**`code-review-costs` に h3「Set a monthly spend limit for a repository」ができました。** 上限を付けられるのは Owner です。Code Review と PR Steward の上限は別々で、片方だけでも両方でも付けられます。組織のほかの上限も、そのまま効きます。金額は割引前の定価の米ドルで、使った額は毎月 1 日（UTC）に戻ります。

- **リポジトリに付ける**: **Organization settings > Claude Ship** でリポジトリの **Edit** を押し、**Monthly spend limit** の行の **Add limit** か **Change** から、**Code review** か **Steward** の欄に金額を入れて保存します
- **すべてのリポジトリの既定を決める**: **Repositories** の表の下にある **Monthly spend limit per repository** の行を使います。決めた額は、リポジトリごとに丸ごと割り当てられます。個別に付けた上限があれば、そちらが優先です
- **外す**: 欄を空にして保存します。既定の上限を決めてあれば、それが効きます

**上限に近づいたときの動きは、2 つで違います。**

- **Code Review**: 残りが 1 回分に足りなくなると、有料のレビューを飛ばします。プルリクエストには「monthly spend limit for this repository is used up」のコメントが付きます
- **PR Steward**: それぞれのプルリクエストで、静かな時間が続いた後に一時停止します。それまでは新しいプッシュやコメントにも応じるので、上限を超えることがあります。セルフホスト環境では一時停止ではなく停止し、書き込み権限のある人がもう一度始める必要があります

上限に達したリポジトリでは、PR Steward はほかのプルリクエストでの作業を始めません。上限を上げるか、月が替わって額が戻ると、一時停止中のものは次のプッシュかコメントで再開します。プロモーションのクレジットで払われる作業は、この上限を超えても続きます。

**Claude Approvals のチェックにも影響します。** `approvals-setup` には、Code Review が組織の上限に達した場合に加えて、リポジトリの上限に達した場合も、Claude のレビューが要るチェックが通らなくなることがある、と書かれました。`pr-steward-troubleshooting` と `code-review-troubleshooting` の表と一覧にも、この上限のときのコメントと、次にすることが加わっています。

- [Code Review のコストと使用状況 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/code-review-costs#set-a-monthly-spend-limit-for-a-repository)
- [Code Review costs and usage - Claude Code Docs (English)](https://code.claude.com/docs/en/code-review-costs#set-a-monthly-spend-limit-for-a-repository)
- [PR Steward をセットアップする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/pr-steward-setup#set-pr-steward’s-spend-limits)
- [Set up PR Steward - Claude Code Docs (English)](https://code.claude.com/docs/en/pr-steward-setup#set-pr-steward’s-spend-limits)

## 2. `/big-bets` の説明が書き直され、結果から作業を始める手順が載った

**`claude-code-on-the-web` の `/big-bets` の節が、使う場面の説明と 2 つの h3 に分かれました。** `/big-bets` は、大きな作業のうち、利益やコストの削減につながりそうなものを見つけて順位を付けるコマンドです。Claude がクラウドのセッションで、コード・issue・git の履歴・Web などを使って調べ、作業ごとの価値の見積もりを出します。使う場面には、増え続けるコストを下げたいとき、取りこぼしている売上があるとき、リポジトリがなくてもアイデアの価値を知りたいときなどが挙がっています。

- **「Run `/big-bets`」**: Claude Code のプロンプトか、新しいクラウドのセッションで実行します。auto モードを使えることが条件です。ほとんどは 1 時間以内に終わります。始まったセッションを開いて、請求書や使用量のデータを添付すると、作業をもっと見つけやすくなります。使ってほしいコネクターは、メッセージで名前を挙げます
- **「Start a job from the `/big-bets` results」**: 終わると、結果はクラウドのセッションに載ります。作業の番号を返信すると、Claude がその作業を始めます。アーティファクトを使えるなら、リンクされたアーティファクトで **Start** を押し、用意されたメッセージを送る方法もあります

**Enterprise の扱いが変わりました。** `feature-availability` のプランの表で、`/big-bets` の Enterprise の欄が「Owner-enabled」から ✗ になりました。この節からも、Enterprise ではトグルが既定でオフだという説明と、カスタムロールに **Big bets** の権限が要るという説明が外れています。Team で「Ask your admin to turn on /big-bets」と出たら、Owner に **Organization settings > Claude Code** の **Big bets** をオンにしてもらいます。

ただし、ページの間で説明がそろっていない所があります。`errors` には、Max・Ultra・Enterprise のプランか Team の Premium シートが要るというエラーの文言が残っています。この節からは「少しずつ展開中」の記述が外れましたが、`commands` の `/big-bets` の行には残っています。

リポジトリのアップロードを組織が許していないときの `Your organization doesn’t allow this upload` は、トラブルシューティングの独立した h3 に移りました。

- [クラウドで Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-code-on-the-web#big-bets)
- [Use Claude Code in the cloud - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-code-on-the-web#big-bets)
- [クラウドで Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-code-on-the-web#start-a-job-from-the-/big-bets-results)
- [Use Claude Code in the cloud - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-code-on-the-web#start-a-job-from-the-/big-bets-results)
- [機能の利用可能性 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/feature-availability#availability-by-subscription-plan)
- [Feature availability - Claude Code Docs (English)](https://code.claude.com/docs/en/feature-availability#availability-by-subscription-plan)

## 3. シェルのコマンドを止める mod は、Bash と Monitor の両方を対象にする

**`plugins/mods/events` の「Guard or change a tool call」に、シェルのコマンドを止めるフックのマッチャーには、Bash と Monitor の両方のツールを並べるよう書かれました。** Claude は、どちらのツールでもシェルのコマンドを走らせられるためです。mod を Windows で使う人や、PowerShell のツールをオンにして使う人がいるなら、`'PowerShell'` も加えます。これまで、このページに Monitor の記述はありませんでした。

**コマンドを確かめる 4 つの例が、`{ tool: 'Bash' }` から `{ tool: ['Bash', 'Monitor'] }` に直されました。**

- `git push --force` を断る `tool.call` のフック
- `rm -rf` などの前に利用者に尋ねる `tool.call` のフック
- `main` ブランチでの `git push` を断る `tool.check` のフック
- フックが失敗したときにコマンドを断る `.catch` のハンドラー

コードの書き方も変わりました。WebSocket を見張る Monitor の呼び出しには `e.command` がないので、`e.command ?? ''` のように、値がない場合に備えます（`tool.check` では `e.input.command?.includes(...)`）。

**`{ tool: 'Bash' }` だけでコマンドを止める mod を書いているなら、見直してください。** ドキュメントの説明どおりなら、Monitor から走るコマンドには、そのフックが働きません。例のパターンは `git push -f` のような別の書き方を見逃す、という断りも、1 つ目の例に付きました。

- [イベントに mod で反応する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/events#guard-or-change-a-tool-call)
- [React to events with a mod - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/events#guard-or-change-a-tool-call)
- [イベントに mod で反応する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/events#hold-a-tool-call-until-the-user-decides)
- [React to events with a mod - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/events#hold-a-tool-call-until-the-user-decides)

## 4. Code タブと Cowork の記録の残り方が、別々の節になった

**`claude-directory` に、h4「Code tab transcript retention」と「Cowork transcript retention」ができました。** これまでは、Claude Desktop と Cowork のトランスクリプトをまとめて説明し、`desktopSessionCleanupPeriodDays` でどちらにも期限を付けられると書いていました。

- **Code タブ**: Claude Desktop の Code タブで始めたか、最後に続けたセッションのトランスクリプトは、既定ではどれだけ古くても残ります（Claude Desktop でセッションを消した場合などを除く）。期限を付けるには `desktopSessionCleanupPeriodDays` を設定します。組織の設定で求められる場合（管理設定の `cleanupPeriodDays` が効いている、HIPAA の設定がセッションに適用されている、など）は、この期限は無視され、`cleanupPeriodDays` の日数で消えます
- **Cowork**: 閉じたローカルのセッションのトランスクリプトは、どれだけ古くても Claude Code は消しません。HIPAA の設定のもとなどでは、Claude Desktop が消すことがあります。セッションを開いている間は、管理設定の `cleanupPeriodDays` が効いている場合などに、そのセッションがもう使わないトランスクリプトを Claude Code が消すことがあります

**`settings-reference` の `desktopSessionCleanupPeriodDays` の説明も、Code タブだけを対象にする書き方に変わりました。**

- Code タブの一覧にまだ出ているセッションにも期限を効かせるには、Claude Desktop v4.16336.0 以降が要ります。Claude Code v2.1.248 以降という条件は、このキーの説明から外れました
- 消えるのは、更新日時がこの期限と `cleanupPeriodDays` の両方より古くなったときです。`cleanupPeriodDays` が既定の 30 なら、`7` にしても 30 日は残ります
- 期限が効き始めた日から、すでに一覧に出ている古いセッションのトランスクリプトは、この期限と `cleanupPeriodDays` の長いほうまで残ることがあります

**Cowork の記録にも期限を付けるつもりでこのキーを設定しているなら、確かめ直してください。** 今の説明では、Cowork は対象に入っていません。

- [.claude ディレクトリを探索する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-directory#code-tab-transcript-retention)
- [Explore the .claude directory - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-directory#code-tab-transcript-retention)
- [.claude ディレクトリを探索する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-directory#cowork-transcript-retention)
- [Explore the .claude directory - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-directory#cowork-transcript-retention)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#desktopsessioncleanupperioddays)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#desktopsessioncleanupperioddays)

## 5. Python の Agent SDK に、アプリの名前とフックの新しい欄が載った

**`agent-sdk/python` の `ClaudeAgentOptions` に、`client_app` が加わりました。** User-Agent ヘッダーに入れる自分のアプリの識別子で、`"my-app/1.0.0"` のように書きます。Python Agent SDK 0.2.181 以降が要ります。

**フックの型に、次の欄と型が加わりました。** 欄はどれも省略可能（`NotRequired`）で、入力に入っていないことがあります。

- **すべてのフックの入力**（`BaseHookInput`）: 処理中のプロンプトの UUID の `prompt_id` と、フックが走るときの effort の `effort`
- **`PostToolUse` と `PostToolUseFailure` の入力**: ツールの実行にかかったミリ秒の `duration_ms`
- **`Stop` と `SubagentStop` の入力**: 最後のメッセージの文の `last_assistant_message`、動いているバックグラウンドの作業の `background_tasks`、セッションの中のスケジュールタスクの `session_crons`（`SubagentStop` の後の 2 つは、親のセッションのもの）
- **`UserPromptSubmit` の出力**: `sessionTitle` と `suppressOriginalPrompt`
- **`Stop` と `SubagentStop` の出力**: `additionalContext` を返せる `StopHookSpecificOutput` と `SubagentStopHookSpecificOutput` の型

**`can_use_tool` の例から、ダミーのフックが外れました。** これまでの例は、入力のストリームを開いたままにするために、何もしない `PreToolUse` フックを「必要」として登録していました。今の例はフックを登録せず、SDK 0.2.140 より前では `{"continue_": True}` を返す `PreToolUse` フックも登録する、というコメントに変わっています。`agent-sdk/user-input` の 2 つの例も同じです。

- [Agent SDK reference - Python - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/python#claudeagentoptions)
- [Agent SDK reference - Python - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/python#stophookinput)
- [Handle approvals and user input - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のままで差分がなく、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**VS Code 拡張機能を使用する**](#1-vs-code-guide-の手順と注意書きが整理された) ([English](https://code.claude.com/docs/en/vs-code-guide#connect-to-external-tools-with-mcp)):  
  `vs-code-guide` の 69 行（追加 32・削除 37）。MCP サーバーを加える手順が 5 段階になり、編集の差分を開いたままにする注意が警告の枠になりました。画像の URL の差し替えも 5 つ含みます
- [**クラウド環境を設定する**](#2-cloud-environments-に-go-のモジュールの直し方が載った) ([English](https://code.claude.com/docs/en/cloud-environments#fix-a-go-module-that-fails-to-download)):  
  `cloud-environments` の 67 行（追加 49・削除 18）。Go のモジュールを取り込めないときの直し方の h3 ができました。環境変数がいつ読み直されるかの説明も短くなっています
- [**Claude Approvals ポリシーファイルリファレンス**](#3-approvals-policy-でプッシュの後も残る承認が整理された) ([日本語](https://code.claude.com/docs/ja/approvals-policy#what-can-still-count-after-a-push) / [English](https://code.claude.com/docs/en/approvals-policy#what-can-still-count-after-a-push)):  
  `approvals-policy` の 60 行（追加 40・削除 20）。`reuse` を書かなくても、プッシュの後に数えられ続ける承認と回答がある、という h4 ができました。`advisory` に書いた分類器の費用も一覧になっています
- [**チャネルを使用して実行中のセッションにイベントをプッシュする**](#4-channels-のインストールの手順が短くなり再接続の手順が加わった) ([日本語](https://code.claude.com/docs/ja/channels#supported-channels) / [English](https://code.claude.com/docs/en/channels#supported-channels)):  
  `channels` の 60 行（追加 30・削除 30）。Telegram と Discord の手順に、`/mcp reconnect` で MCP サーバーをつなぎ直す手順が加わりました。プラグインのインストールの説明は 4 か所とも短くなっています
<!-- light:updated-pages:end -->

## 1. vs-code-guide の手順と注意書きが整理された

**多くは、書かれていた内容を手順や一覧に分けたものです。**

- **MCP サーバーを加える手順**（「Connect to external tools with MCP」）: 3 段階から 5 段階の一覧になりました。手元のコマンドなら stdio、URL なら HTTP のトランスポートを選びます。つながらないサーバーに **Failed** と出る、という説明は外れました
- **編集の差分の注意**（「Review a proposed edit」）: チャットのパネルで **Yes** か **No** を押すまで、差分を保存したり閉じたりしない、という注意が警告の枠になりました
- **選んだ範囲を 1 回だけ外す方法**: プロンプトの入力欄の行数の横の **X** を押す、という説明が、設定の説明から独立しました
- **セッションの復元**（「Rename, archive, or delete a session」）: アーカイブの説明の中にあった復元の手順が、別の項目になりました

**外れた記述もあります。** 開いているファイルを自動で送らない設定（Attach Open File）に v2.1.271 以降が要るという条件、v2.1.286 以降ではターンを止めてもバックグラウンドのサブエージェントが動き続けるという説明、再読み込みの後に plan モードがオフになったという通知が出た場合の対処です。

- [Use the VS Code extension - Claude Code Docs (English)](https://code.claude.com/docs/en/vs-code-guide#connect-to-external-tools-with-mcp)
- [Use the VS Code extension - Claude Code Docs (English)](https://code.claude.com/docs/en/vs-code-guide#review-a-proposed-edit)

## 2. cloud-environments に Go のモジュールの直し方が載った

**h3「Fix a Go module that fails to download」ができました。** Anthropic がホストする環境のネットワークが **Limited** だと、あまり使われないホストのモジュールで `go get` が失敗することがあります。エラーは `unrecognized import path` や `The egress proxy does not look this Go module up` などです。直し方は次のとおりです。

1. モジュールのホストを、環境の **Allowed domains** に加えます
2. 同じホストを `GOPRIVATE` に入れます。セットアップスクリプトの、モジュールを取り込む行より上に `go env -w GOPRIVATE=go.example.com` のように書きます。複数ならコンマで区切ります。環境変数でも `GOPRIVATE` を設定しているなら、そちらにも加えます
3. 新しいセッションを始めて、もう一度取り込みます

`GOPRIVATE` に入れたホストでは、Go が `sum.golang.org` での検証を飛ばします。信頼できるホストだけを加えてください。

**ほかの節は、説明が短くなりました。**

- **環境変数の変更が効くとき**（「Set environment variables」）: Anthropic がホストする環境では、すでにあるセッションは、VM が復元されるか作り直されるまで、最後に読んだ値を使い続けます。すぐに使うには、新しいセッションを始めるか、`LOG_LEVEL=trace npm test` のようにコマンドに付けて走らせるよう Claude に頼みます
- **ほかの組織の API キー**: Console の API キーを使い続けるなら、プログラムを自分のマシン・CI・サーバーで走らせるのが先に来ました。設定をオフにするときも約 15 分かかる、という説明は別の段落になりました
- **ネットワークのシークレットを加える手順**: Admin か User のロールの人が使うフォームの説明が、4 段階の手順になりました

「セッションの VM のシェルには入れない」という説明と、jest のようにプロジェクトの依存として入れるテストランナーの説明は外れています。

- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#fix-a-go-module-that-fails-to-download)
- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#set-environment-variables)

## 3. approvals-policy で、プッシュの後も残る承認が整理された

**`reuse` の節に、h4「What can still count after a push」ができました。** `reuse` を書かないか `false` にしていても、次のような承認と回答は、プッシュの後も数えられることがあります。

- どのルールにも当てはまらないファイルだけを変えるプッシュなら、それまでの承認と回答
- 差分が、承認や回答をもらったときの版に戻ったなら、その承認、Code Review の合格、`repo/` か `org/` の分類器の回答

**`reuse` の書き方の表も直されました。** `reuse: <condition>` で残るのは、人の承認と、ルールが読むか `advisory` に並べた分類器のそれまでの回答です。`false` には、上の例外があると書かれました。上書き（override）でルールの `reuse` を外す `reuse: unset` は、表の外の説明になりました。

**そのほかの変更は次のとおりです。**

- **`advisory` の費用**: `repo/` の分類器は、走るたびに課金されます。`claude/code_review` は、Code Review がオフか、回数を減らす設定でも、プッシュごとにレビューの費用がかかることがあります。書かれていた内容が、一覧になりました
- **`locals` と `use`**: `"@name"` を置ける場所と、`use` が写すキーが、一覧に分かれました
- **節の名前**: 「Rules for the whole file」が「Policy file syntax」になりました。字下げに空白を使うという指示は外れています
- **差分が変わらない場合**: それまでの承認を数えられる条件が、「差分の文面が同じまま」から「承認された版と一致する」になりました

- [Claude Approvals ポリシーファイルリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/approvals-policy#what-can-still-count-after-a-push)
- [Claude Approvals policy file reference - Claude Code Docs (English)](https://code.claude.com/docs/en/approvals-policy#what-can-still-count-after-a-push)
- [Claude Approvals ポリシーファイルリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/approvals-policy#advisory)
- [Claude Approvals policy file reference - Claude Code Docs (English)](https://code.claude.com/docs/en/approvals-policy#advisory)

## 4. channels のインストールの手順が短くなり、再接続の手順が加わった

**Telegram と Discord の手順に、MCP サーバーをつなぎ直す手順が加わりました。** チャネルのフラグを付けて Claude Code を起動し直した後、設定したトークンでプラグインの MCP サーバーを動かすために、プロンプトで次を実行します。

- **Telegram**: `/mcp reconnect plugin:telegram:telegram`
- **Discord**: `/mcp reconnect plugin:discord:discord`

`Reconnected to plugin:telegram:telegram` のように出れば、動いています。その後で、アカウントのペアリングに進みます。

**プラグインのインストールの説明は、iMessage と fakechat も含めた 4 か所でそろいました。** コマンドを貼り付けると開くパネルで **Install for you (user scope)** を選び、`Plugin is now active.` と出れば終わりです。インストールのエラーは、`plugins/troubleshooting` でメッセージを探すよう案内しています。これまで載っていた「マーケットプレイスが見つからない」「プラグインが見つからない」の 2 つのメッセージごとの対処と、`/reload-plugins` の説明は外れました。

- [チャネルを使用して実行中のセッションにイベントをプッシュする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/channels#supported-channels)
- [Push events into a running session with channels - Claude Code Docs (English)](https://code.claude.com/docs/en/channels#supported-channels)
- [チャネルを使用して実行中のセッションにイベントをプッシュする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/channels#quickstart)
- [Push events into a running session with channels - Claude Code Docs (English)](https://code.claude.com/docs/en/channels#quickstart)

## 軽微な更新

<!-- light:minor-updates:start -->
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
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月28日 03:15:18 UTC から 2026年12月29日 05:29:05 UTC に替わり、7,581 行から 7,590 行になりました。`llms-full.txt` は 148,214 行から 148,376 行になり、コードフェンスの外の h2〜h6 の見出しは 6,898 から 6,908 になりました（11 増えて 1 減った。`approvals-policy` の「Rules for the whole file」から「Policy file syntax」への改称を両方に 1 つずつ含み、増えた 11 のうち 2 つは、2 回載っている `cloud-environments` の同じ見出し）。

**行数の数え方について**: ページの行数は、`llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。全ページの合計（追加 545・削除 383）は、`llms-full.txt` 全体の `git diff` の数と一致します。この合計は、2 回載っている `cloud-environments`・`large-codebases`・`permissions` の 2 つ目を含みます（どれも 1 つ目と同じ変更が入っています）。ページごとの行数は、1 つ目だけの数です。

**参考リンクについて**: 日本語版は、差分に現れた 91 ページの HTML を 2026年12月29日に取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。`vs-code-guide`・`cloud-environments`・`agent-sdk/python`・`agent-sdk/user-input`・`statusline` と、`approvals-classifiers` と `claude-code-on-the-web`（`sign-in-again-to-load-this-session`）の一部の節は、日本語版がまだ今回の変更を反映していないか、節そのものがないので、英語版だけを付けています。見出しの id は文言と一致しないことがあります（`approvals-policy` の「Policy file syntax」の id は、前の見出しのままの `rules-for-the-whole-file`）。

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-27.md](./archives/latest/2026-12-27.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-27.md](./archives/latest-detail/2026-12-27.md)

<!--
base_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
head_commit: fcd0887a2eeb8aff71035528e8024d8e237406ac
generated_at_full: 2026-12-29T15:08:30+09:00
-->
