---
対象期間: 2026年12月14日 〜 2026年12月15日
作成日: 2026-12-15
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、Claude Desktop の SSH セッションの説明が 3 つの新しいページに分かれ、MCP サーバーのイベントの購読、計画をサイドバーに開く `/plan`、Claude との音声通話が載りました。changelog には v2.1.348（104 項目、うち breaking が 4 つ）が加わっています**。差分に現れたのは 88 ページ（changelog と新しい 3 ページを含む）で、50 行以上変わった既存のページは、changelog を除いて 6 つです。ほかに、self-hosted の runner を v2.1.345 以降に更新する前の確認と、auto モードの準備の手順も加わりました。

主要なものを以下に挙げます。

1. Claude Desktop の SSH セッションの説明が 3 つのページに分かれ、パソコンを閉じてもタスクが続くよう、リモートマシンに最大 30 日のサインインを渡せるようになったと載った（使えないプランや組織もある）
2. MCP サーバーのイベント（ビルドの終了など）を Claude が購読し、届いたら作業を始められるようになった（パブリックベータ。Pro・Max・Ultra、v2.1.345 以降）
3. `/plan` が、plan モードに入る代わりに計画をサイドバーに開くことがあるようになった（v2.1.346 以降のフルスクリーンモード。計画中も今の許可モードのまま）
4. Claude Desktop と claude.ai/code で、Claude と音声通話できるようになった（パブリックベータ。Pro・Max・Ultra・Team）
5. changelog に v2.1.348 が加わった（breaking な変更 4 つはどれも self-hosted の runner 向け。v2.1.347 で起きた不具合の修正が 5 つある）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Claude Desktop の SSH セッションの説明が 3 つのページになった**](#1-claude-desktop-の-ssh-セッションの説明が-3-つのページになった):  
  `desktop` にあった SSH の説明が、使い方・トラブルシューティング・管理者向けの 3 ページに分かれ、書き直されました。リモートマシンの Claude Code に最大 30 日のサインインを渡せること、管理者がそれを切る方法が新しく載っています
2. [**MCP サーバーのイベントを購読できるようになった**](#2-mcp-サーバーのイベントを購読できるようになった):  
  ビルドの終了のようなイベントを Claude が購読し、届いたら作業を始めます。`CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1` を付けて起動する、パブリックベータの機能です（v2.1.345 以降）
3. [**/plan が計画をサイドバーに開くようになった**](#3-plan-が計画をサイドバーに開くようになった):  
  フルスクリーンモードの一部のセッションで、`/plan` が計画をサイドバーに出し、行ごとにコメントできます。plan モードには入らないので、計画中も今の許可モードで許される編集ができます（v2.1.346 以降）
4. [**Claude と音声通話できるようになった**](#4-claude-と音声通話できるようになった):  
  Claude Desktop のプロンプトの欄にある **Talk to Claude** のボタンで通話を始めます。Claude は声で答え、頼んだことをセッションに渡します。Enterprise プランでは使えません
5. [**changelog に v2.1.348 が加わった**](#5-changelog-に-v21348-が加わった):  
  v2.1.348（2026年12月15日）の 104 項目です。HTTP の MCP サーバーがツールを失うなど、前の版で起きた不具合の修正と、self-hosted の runner の breaking な変更 4 つが入っています
<!-- light:highlight-list:end -->

## 1. Claude Desktop の SSH セッションの説明が 3 つのページになった

**`desktop` の「SSH sessions」の節が、`desktop-ssh`（使い方）・`desktop-ssh-troubleshooting`（トラブルシューティング）・`desktop-ssh-admin`（管理者向け）の 3 ページに分かれました。** 文章の大部分は書き直されていて、元の節には 3 ページへの案内だけが残っています。

**いちばん大きな違いは、タスクを夜通し走らせる話です。** これまでの `desktop` は、Claude のアカウントでサインインしている場合、夜通し走ることを当てにしないよう警告していました。新しい説明は次のとおりです。

- **最大 30 日のサインイン**: Desktop は、リモートマシンの Claude Code に最大 30 日続くサインインを渡せます。パソコンがスリープ中や電源オフでも、タスクが走り続けられます
- **使えない場合がある**: すべてのプランと組織で使えるわけではありません。使えるなら、SSH 接続を保存した状態で次に Desktop にサインインしたときに付きます。早く受け取るには、Desktop でサインアウトしてサインインし直します
- **長いサインインがあるかは表示されない**: そのため、6 時間以内のタスクなら、離れる前に最後のメッセージを送り、Claude が答え始めるのを待ちます。6 時間を超えるなら、Desktop をつないだままにします。止まっては困るタスクには、クラウドのセッションを勧めています

**管理者向けには、このサインインの長さと切り方の節ができました。** 組織のセッションの長さを短くしていれば、リモートマシンのサインインもそれに合わせて短くなります。一方、Desktop の Code タブの別のサインインで走る SSH セッションもあり、こちらは組織の設定にかかわらず最大 30 日続きます。リモートマシンのサインインだけを止める設定はなく、どのメンバーが持っているかも一覧できないので、どのサインインも最大 30 日続くものとして計画するよう書かれています。認証情報はリモートマシンに置かれ、そのマシンの管理者や、同じログインを共有する人が読めます。

- [Claude Desktop での SSH セッション - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh#keep-a-task-running-overnight)
- [SSH sessions in Claude Desktop - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh#keep-a-task-running-overnight)
- [組織の SSH セッションを管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh-admin#ssh-sign-in-length-and-offboarding)
- [Manage SSH sessions for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh-admin#ssh-sign-in-length-and-offboarding)

## 2. MCP サーバーのイベントを購読できるようになった

**`mcp` に h3「Subscribe to events from an MCP server」ができました。** つないだ MCP サーバーがイベントを出していれば、Claude がそれを購読し、届いたら作業を始めます。パブリックベータで、変わることがあります。

**使うための条件は次のとおりです**（v2.1.345 以降）。

- **アカウント**: Pro・Max・Ultra プランの claude.ai のサインイン
- **セッション**: ローカルの対話のターミナルのセッションで、Code Mode がオフ
- **接続**: LLM ゲートウェイを使わず、機能フラグの取得がオン
- **モデル**: auto モードに対応するもの
- **サーバー**: `claude mcp add` や `.mcp.json` で加えた、プロトコルの版 2026-07-28 の HTTP か stdio のサーバー。claude.ai のコネクターにはまだ対応していません

**使い方**は、`CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1` を付けて Claude Code を起動し、購読できるイベントを Claude に尋ね、名前を挙げて頼みます。購読には承認が要り、どの許可モードでも自動では通りません。`bypassPermissions` や `dontAsk` などのモードでは購読できません。止めるには `/tasks` で選んで `x` を押します。Claude Code を終えるか `/clear` を実行しても終わります。Remote Control がオンのときに購読すると、最長 30 分で終わります。

**信頼できるサーバーのイベントだけを購読するよう、警告があります。** イベントには、Claude を操ろうとして他人が書いた文が入りうるうえ、Claude は席を外している間も今の許可のまま動けるためです。

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#mcp-events)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#mcp-events)

## 3. /plan が計画をサイドバーに開くようになった

**`permission-modes` に h3「Plan in a sidebar」ができました。** v2.1.346 以降、`/plan` は Claude の計画をサイドバーに開くことがあります。出るのは、幅 110 列以上のターミナルで、フルスクリーンモードで始めたセッションだけです。計画ができたら、空のプロンプトで次のキーを使います。

- **計画を実行する**: `Enter`
- **先に行へコメントする**: `→` を押し、`↑` と `↓` で行を選び、コメントを打って `Enter`

**plan モードとは違い、計画中も編集が止まりません。** サイドバーが開くセッションでは、`/plan` を実行しても、ターミナルで計画や plan モードを頼んでも、今の許可モードのままです。計画を作っている間も、そのモードで許される操作は編集も含めてできます。`Shift+Tab` の切り替えでも `plan` は飛ばされます。

**これまでの plan モードを使うには、2 つの方法があります。**

- **そのセッションだけ**: `claude --permission-mode plan` で始めます
- **いつも**: `/plugin` の **Built-in** タブで、組み込みの mod の `cc-plugin-plan` を無効にします

`hooks` には、設定ファイルかプラグインのフックが `matcher` に `ExitPlanMode` を書いていれば、サイドバーを開かずに plan モードに入る、と載りました。スキルのフックや `*` の matcher などで計画を確かめているなら、サイドバーをオフにします。`agent-teams`・`champion-kit` など、ほかのページの plan モードの案内も、`/plan` か `--permission-mode plan` を使う手順に改められました。

- [権限モードを選択する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permission-modes#plan-in-a-sidebar)
- [Choose a permission mode - Claude Code Docs (English)](https://code.claude.com/docs/en/permission-modes#plan-in-a-sidebar)
- [Mods の概要 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/overview#mods-built-into-claude-code)
- [Mods overview - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/overview#mods-built-into-claude-code)

## 4. Claude と音声通話できるようになった

**`desktop` に h3「Talk to Claude in a voice call」ができました。** プロンプトの欄に **Talk to Claude** のボタン（縦棒が 5 本のアイコン）があれば、それを押して通話を始めます。Claude は声で答え、頼んだことをセッションに渡します。許可のプロンプト、計画の承認、選択式の質問には画面で答えます。切るには **End call** を押します。

**Pro・Max・Ultra・Team プランのパブリックベータです。** `feature-availability` の表では Enterprise は対象外です。claude.ai/code のクラウドのセッションに同じボタンが出ていれば、そこでも通話を始められます。

ネットワークを絞っている組織向けに、`desktop` の通信の説明も「通話の音声を除き、443 番ポートの HTTPS」と改められました。

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#talk-to-claude-in-a-voice-call)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#talk-to-claude-in-a-voice-call)
- [機能の利用可能性 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/feature-availability#availability-by-subscription-plan)
- [Feature availability - Claude Code Docs (English)](https://code.claude.com/docs/en/feature-availability#availability-by-subscription-plan)

## 5. changelog に v2.1.348 が加わった

**changelog に v2.1.348（2026年12月15日）が加わりました。** Added 10・Changed 15・Improvements 7・Bug fixes 72 の 104 項目です。

**v2.1.347 で起きた不具合の修正が 5 つあります。** 主なものは、一部の HTTP の MCP サーバーが短いネットワークの切断の後にツールを失う問題と、新しいベータのヘッダーを 403 で拒むゲートウェイかクラウドのプロキシの後ろで、新しいモデルへのメッセージがすべて失敗する問題です。

**「breaking」と書かれた変更は 4 つで、どれも self-hosted の runner 向けです。**

1. **`--nested-model-access`**: 2.1.346 と同じ動きになりました。サーバー管理の設定か、Anthropic が管理する git の下では、入れ子のモデルアクセスは開きません
2. **ワークスペースを信頼していないときの git の読み取り**: クローンのフィルターのほとんどを飛ばします（ふつうの Git LFS は除きます）。差分が失敗するか、実際にはない編集が出ることがあり、部分クローンでは全体の fetch が要ることがあります
3. **同じ読み取りが失敗するか尋ねる場合**: `.git/index` か `.git/objects` の中身がシンボリックリンクだと失敗します。`git ls-remote`、`timeout` のような前置きが付いたもの、Windows では、先に尋ねます
4. **自前の `git` のラッパー**: `--exec-path`・`rev-parse`・`config` を許し、`PATH` と `GIT_*` の変数を渡す必要があります

**ほかに目を引くものは次のとおりです。**

- **自動メモリー**: `MEMORY.md` は、そのとおりに従う指示としては Claude に渡されなくなりました。必ず守らせたいルールは `CLAUDE.md` に書きます
- **`/code-review`**: ターミナルとクラウドで、Opus 5.5 と Fable を effort が max 未満で使うと、見逃したバグを探し、軽微な指摘は隠します
- **サインインの取り違え**: Claude のプランで始めた会話が Console の API キーで続く前に、VS Code と `claude -p` が止まるようになりました。コンテナが `.credentials.json` をマウントしていると、そこでのサインアウトはホストもサインアウトさせます
- **Artifact ツール**: 公開できる大きさが 23 MiB までになりました
- **修正**: 覚えるよう頼んだパスワードやコードを Claude が自動メモリーから消す問題、承認したばかりの計画の手順を auto モードが止める問題、プラグインのマーケットプレイスの更新が push していない自分の変更を消す問題などが直りました

本サマリの方針どおり changelog へのリンクは付けていません。項目の一覧は後述の軽微な更新にあります。

## 新規追加されたページ

<!-- light:new-pages:start -->
- [**Claude Desktop での SSH セッション**](#1-claude-desktop-での-ssh-セッション) ([日本語](https://code.claude.com/docs/ja/desktop-ssh#connect-to-a-remote-machine-and-start-a-session) / [English](https://code.claude.com/docs/en/desktop-ssh#connect-to-a-remote-machine-and-start-a-session)):  
  `desktop-ssh`（207 行）。リモートマシンに要るもの、接続してセッションを始める 7 つの手順、プラグインや MCP サーバーの扱い、タスクを走らせたまま離れる方法をまとめています
- [**Claude Desktop の SSH セッションのトラブルシューティング**](#2-claude-desktop-の-ssh-セッションのトラブルシューティング) ([日本語](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#find-your-message) / [English](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#find-your-message)):  
  `desktop-ssh-troubleshooting`（415 行）。Desktop に出たメッセージから対処を探すページです。接続の失敗、止まったセッション、ホストキー、プロキシと証明書、MCP サーバーのサインインを扱います
- [**組織の SSH セッションを管理する**](#3-組織の-ssh-セッションを管理する) ([日本語](https://code.claude.com/docs/ja/desktop-ssh-admin#where-the-settings-go) / [English](https://code.claude.com/docs/en/desktop-ssh-admin#where-the-settings-go)):  
  `desktop-ssh-admin`（541 行）。接続できるホストの絞り方、チームへの接続の配り方、Desktop がリモートマシンに置くもの、退職者のサインインの切り方、フックの守り方をまとめています
<!-- light:new-pages:end -->

## 1. Claude Desktop での SSH セッション

**パソコンの Claude Desktop から、リモートマシンで走る Claude Code を使うためのページです。** リモートマシンは Linux・macOS・Windows（x86_64 か arm64）で、SFTP が使える SSH サーバーと、ホームディレクトリーに約 1 GB の空きが要ります。Desktop は最初の接続のときに、Claude Code と補助のプログラムを `~/.claude/remote/` に入れます。

**信頼できるマシンにだけつなぐよう、警告があります。** つながっている間、リモートマシンを乗っ取った人は、その接続を使って Claude で本人として動けます。セッションが Auto か Bypass permissions モードなら、Claude のツールの一部をパソコンの側でも使えます。

**プラグイン・MCP サーバー・スキル・フックの扱いは、次のように分かれます。**

- **Desktop が写すもの**: ユーザースコープで有効なプラグインのほとんどと、Claude のアカウントのプラグインとスキルのほとんどです。中身を伏せずに写すので、ファイルに書いたシークレットもそのまま渡ります
- **自分で用意するもの**: `~/.claude/skills/` のスキル、`~/.claude/settings.json` のフックと設定、`~/.claude.json` や `.mcp.json` の MCP サーバー、git の認証情報は写りません。リモートマシンに置き直して、新しいセッションを始めます
- **コネクター**: 呼び出しはたいてい Desktop を通るので、使うタスクの間は Desktop をつないでおきます

**タスクを走らせたまま離れるには、サインインのほかにも備えが要ります。** 許可のプロンプトを減らす（Auto モードか許可のルール）、`permissions.denyInsteadOfPrompting` で尋ねずに拒ませる、worktree を使わずに始める、長いタスクの前に Desktop を更新しておく、などです。戻ってきてタスクが止まっていたら、**Try again** を選ぶかメッセージを送ります。

- [Claude Desktop での SSH セッション - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh#plugins-connectors-and-mcp-servers-from-desktop)
- [SSH sessions in Claude Desktop - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh#plugins-connectors-and-mcp-servers-from-desktop)
- [Claude Desktop での SSH セッション - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh#prepare-a-task-before-you-disconnect)
- [SSH sessions in Claude Desktop - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh#prepare-a-task-before-you-disconnect)

## 2. Claude Desktop の SSH セッションのトラブルシューティング

**メッセージの文言でページ内を探す作りです。** 当てはまる節がなければ、まずパソコンのターミナルで `ssh -v` を使って同じ接続を試します。Windows では PowerShell を使います。Desktop は Git Bash や WSL の `ssh` を使わないためです。

**扱っている問題は次のとおりです。**

- **接続の失敗**: 応答がない、ログインを拒まれる、ジャンプホストで時間切れになる、ホストキーが変わった、ログインの後のセットアップに失敗する
- **止まったセッション**: `Session was interrupted` などのカードの意味と対処の表、離れている間に止まったときの続け方
- **ターミナルではつながるのに Desktop ではだめなもの**: Windows での `ProxyJump` と Kerberos、シェルの変数や AWS の認証情報が要る `ProxyCommand`、コンテナ、ポートの転送
- **API・プロキシ・証明書**: Linux のリモートマシンで、プロキシと CA の変数を `~/.claude/settings.json` の `env` に書く方法
- **MCP サーバーとプラグインのフック**: リモートマシンでのサインインの手順と、フックが走らないときの直し方

**ジャンプホストか `ProxyCommand` を通る接続が時間切れになるなら、`ConnectTimeout` を 90 秒より長くします。** リモートマシン自体がログインで電話の承認を待つ場合は、この値をいくら上げても承認に使えるのは最大 75 秒です。

これまで `desktop` にあった `fail2ban` の対処、`MaxSessions 1` のサーバー、`Match host` のブロックの説明は引き継がれず、`llms-full.txt` のどこにもなくなりました。

- [Claude Desktop の SSH セッションのトラブルシューティング - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#try-an-ssh-connection-in-a-terminal)
- [Troubleshoot SSH sessions in Claude Desktop - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#try-an-ssh-connection-in-a-terminal)
- [Claude Desktop の SSH セッションのトラブルシューティング - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#error-cards-in-a-session)
- [Troubleshoot SSH sessions in Claude Desktop - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#error-cards-in-a-session)

## 3. 組織の SSH セッションを管理する

**パソコンの側に配る設定と、リモートマシンの側に配る設定を分けて説明しています。** どこへの接続を許すかはパソコンの側、フックの強制はリモートマシンの側です。

**パソコンの側**では、Claude Code の管理設定に次のキーを書きます。

- **`sshConfigs`**: 保存済みの接続をチームに配ります
- **`sshHostAllowlist`**: つなげるホストを絞ります。空の配列 `[]` にすると SSH セッションがオフになります。CLI と IDE の拡張機能はこのキーを読まず、ネットワークの境界にもならないので、確実に止めたいならネットワーク側の統制と組み合わせます
- **`disableDesktopLocalSessions`**: Desktop のローカルのセッションをオフにします。CLI・Cowork・クラウドのセッションには効きません
- **`sshHostCommands`**: 自社のツールでマシンを作るコマンドを、環境の選択肢に **Create Dev box** のような項目として出します

設定が効いているかは、環境の選択肢の見え方と、許可していないホストで **Test connection** を押して `Connection failed: Blocked by policy` が出るかで確かめます。

**リモートマシンの側**では、サーバー管理の設定を読み込まないセッションを拒む節ができました。`forceRemoteSettingsRefresh` を `true` にすると、設定を取得できないセッションが始まりません。`allowedProviders` を `["anthropic"]` にすると、サーバー管理の設定を取得しない、Amazon Bedrock などのプロバイダーのセッションを拒めます。プラグインのフックで操作を止めているなら、Desktop が写すときに省くことがあるので、リモートマシンの管理設定にフックを書き直します。ただし、ユーザー自身のログインで走るので、改ざんを防ぐものではないと断っています。

**メンバーのサインインを切るには**、claude.ai の **Organization settings > Members** で **Sign out everywhere** を選ぶか、メンバーを外します。後者では、ふつう数分以内に切れます。

- [組織の SSH セッションを管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh-admin#restrict-hosts-or-turn-ssh-sessions-off)
- [Manage SSH sessions for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh-admin#restrict-hosts-or-turn-ssh-sessions-off)
- [組織の SSH セッションを管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh-admin#end-a-members-sign-ins)
- [Manage SSH sessions for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh-admin#end-a-members-sign-ins)

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**デスクトップアプリ**](#1-desktop-から-ssh-の説明が外れた) ([日本語](https://code.claude.com/docs/ja/desktop#ssh-sessions) / [English](https://code.claude.com/docs/en/desktop#ssh-sessions)):  
  `desktop` の 1,414 行（追加 38・削除 1,376）。SSH の説明が新しい 3 ページに移り、音声通話の節が加わりました
- [**MCP を使用して Claude Code をツールに接続する**](#2-mcp-にイベントの節ができタスクの説明が短くなった) ([日本語](https://code.claude.com/docs/ja/mcp#exit-clear-or-resume-while-an-mcp-task-runs) / [English](https://code.claude.com/docs/en/mcp#exit-clear-or-resume-while-an-mcp-task-runs)):  
  `mcp` の 135 行（追加 88・削除 47）。イベントの節ができ、MCP タスクの説明が整理されました。MCP サーバーのスキルは、クラウドのセッションでも使え、1 つ 16 MiB までになりました
- [**ツールリファレンス**](#3-tools-reference-の表から承認の要否の列がなくなった) ([日本語](https://code.claude.com/docs/ja/tools-reference) / [English](https://code.claude.com/docs/en/tools-reference)):  
  `tools-reference` の 129 行（追加 62・削除 67）。ツールの一覧の表から「Permission required」の列がなくなり、`McpEvents` が加わりました
- [**すべての設定**](#4-settings-reference-に-allownestedmodelaccessunderforcelogin-が加わった) ([日本語](https://code.claude.com/docs/ja/settings-reference#allownestedmodelaccessunderforcelogin) / [English](https://code.claude.com/docs/en/settings-reference#allownestedmodelaccessunderforcelogin)):  
  `settings-reference` の 126 行（追加 75・削除 51）。`allowNestedModelAccessUnderForceLogin` が加わり、`sshHostCommands` の項目の説明が増えました
- [**エラーリファレンス**](#5-errors-の早見表に-26-のメッセージが加わった) ([日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)):  
  `errors` の 69 行（追加 49・削除 20）。早見表に 26 のメッセージが加わり、SSH のエラーの行が新しいページの案内に変わりました
- [**コストを効果的に管理する**](#6-costs-の-team-と-enterprise-の説明が書き直された) ([日本語](https://code.claude.com/docs/ja/costs#claude-for-teams-and-enterprise) / [English](https://code.claude.com/docs/en/costs#claude-for-teams-and-enterprise)):  
  `costs` の 54 行（追加 26・削除 28）。Team と Enterprise の費用の管理が書き直され、Console で人ごとの使用量を見る方法が載りました
<!-- light:updated-pages:end -->

## 1. desktop から SSH の説明が外れた

**「SSH sessions」の節は、概要と 3 ページへのリンクだけになりました。** SSH のトラブルシューティングの節もなくなり、新しいページへの案内に替わっています。中身は新規ページの 1〜3 を参照してください。管理設定の `sshConfigs`・`sshHostCommands`・`sshHostAllowlist` の説明のリンク先も、`desktop-ssh-admin` になりました。

**SSH のほかに変わったのは次の点です。**

- **音声通話**: ハイライト 4 のとおりです
- **SSH セッションの管理設定**: リモートのホストの管理設定のファイルを読むのは、より優先される管理設定がない場合だけ、という条件が加わりました
- **ターミナル**: 使えない場合が、一部の WSL のセッションと、Windows のリモートマシンの一部の SSH セッションの 2 つに整理されました
- **Browser ペイン**: 「保存したログインも履歴もない、まっさらなプロファイル」という説明が、「自分のブラウザーとは別のプロファイル」に改められました
- **新しいセッションのモデル**: 管理設定の `model` をやめる手順が 3 つから 2 つになりました

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#ssh-sessions)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#ssh-sessions)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#run-commands-in-the-terminal)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#run-commands-in-the-terminal)

## 2. mcp にイベントの節ができタスクの説明が短くなった

**イベントの購読はハイライト 2 のとおりです。** これに合わせ、WebSocket のサーバーの説明から「Claude にイベントを送るサーバーに向く」という案内が外れ、OAuth や MCP のイベントが要るなら HTTP を使うよう改められました。

**MCP タスク（サーバーの側で走る時間のかかる処理）**は、セッションを離れるときの扱いが表にまとまりました。

- **バックグラウンドに移すとき**: 今のメインの会話で始めたタスクは、サーバーがリモートで、`headers` も `headersHelper` も設定していなければ、バックグラウンドのセッションに移ります（v2.1.330 以降）
- **終わるとき**: リモートのサーバーのタスクは走り続けます。stdio のサーバーは Claude Code と一緒に止まるので、先に終わらせるか `/tasks` で止めます

**MCP サーバーのスキル**は、使える範囲と上限が変わりました。

- **クラウドのセッション**: claude.ai/code か、デスクトップやモバイルのアプリで始めたものでも使えます。`claude --cloud`・Slack・スケジュールタスク・プロジェクト・self-hosted の環境のものは対象外です
- **大きさ**: テキスト 1 ファイル 100 KB・スキル 1 つ 400 KB までだったのが、スキル 1 つにつき 16 MiB・512 ファイルまでになりました
- **読み込めないもの**: `.zip` のアーカイブか `.DS_Store` のようなシステムのファイルがあるスキルです。コンパイル済みのコードなどがあると、検査に通らないことがあります

OAuth のトークンの送り先には `*.localhost` も許されるようになりました（v2.1.348 以降）。

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#exit-clear-or-resume-while-an-mcp-task-runs)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#exit-clear-or-resume-while-an-mcp-task-runs)
- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#limitations-of-mcp-skills)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#limitations-of-mcp-skills)

## 3. tools-reference の表から承認の要否の列がなくなった

**ツールの一覧の表が「Tool」と「Description」の 2 列になりました。** これまでは、Manual モードで承認を求めるかを示す「Permission required」の列と、その読み方の注意書きがありました。代わりに、一部のツールの説明に尋ねる条件が書かれています。

- **`Read`**: Manual モードでは、作業ディレクトリーの外にあるほとんどのファイルを読む前に尋ねます
- **`ExitWorktree`**: Manual モードでは、push していないコミットか、`git status` に出るファイルがある worktree を消す前に尋ねます（v2.1.327 以降）
- **`Skill`**: `allowed-tools`・`disallowed-tools`・`hooks` を設定したスキルか、MCP サーバーのスキルの前に尋ねることがあります

**`McpEvents` が加わりました。** つないだ MCP サーバーが出すイベントを一覧し、購読するツールです。`SendUserFile` の説明は、デスクトップアプリ・Remote Control・クラウドのセッションのどれかが要る、という形に書き直されました。`ListAgents` と `SendMessage` の長い説明は、`cross-session-messaging` への案内に縮められています。

- [ツールリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/tools-reference)
- [Tools reference - Claude Code Docs (English)](https://code.claude.com/docs/en/tools-reference)

## 4. settings-reference に allowNestedModelAccessUnderForceLogin が加わった

**`allowNestedModelAccessUnderForceLogin` は、self-hosted の runner のホスト向けの真偽値の設定です。** 管理設定で `forceLoginOrgUUID` を決めているか、`forceLoginMethod` を `"claudeai"` にしているホストで、セッションの中の `claude -p` が `--nested-model-access` を使えるようにします（v2.1.327 以降）。スコープは管理設定だけで、サーバー管理の設定と HKCU のレジストリーに書いても無視されます。マシンのどのプログラムも runner のふりができるので、`true` にすると、この 2 つのログインの制限はセキュリティの境界ではなくなる、と注意があります。

**ほかに変わった設定は次のとおりです。**

- **`sshHostCommands`**: `id`・`name`・`sshIdentityFile`・`startDirectory` の説明が、外れた `desktop` の節からこちらに移りました
- **`inputNeededNotifEnabled`**: `~/.claude/settings.json` に書いても、`/config` の **Push when actions required** の行にその値が出るだけです。通知はアカウントに保存した値に従うので、`/config` でその行を変えて保存します
- **`worktree.symlinkDirectories`・`worktree.sparsePaths`**: 効くのは、`--worktree` フラグ・`EnterWorktree` ツール・分離したサブエージェント・バックグラウンドのセッションが作る worktree だと書かれました
- **`companyAnnouncements`**: 2 つ以上書くと、初回より後の起動のたびに、無作為に選んだ別のものが出ることがあります

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#allownestedmodelaccessunderforcelogin)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#allownestedmodelaccessunderforcelogin)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#inputneedednotifenabled)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#inputneedednotifenabled)

## 5. errors の早見表に 26 のメッセージが加わった

**v2.1.347 と v2.1.348 で変わった動きに関わるメッセージも加わっています。** 一部を挙げます。

| メッセージ | 対処 |
| :- | :- |
| `~/.claude/CLAUDE.md and ~/.claude/rules no longer load here because CLAUDE_CONFIG_DIR is set` | `CLAUDE_CONFIG_DIR` の `CLAUDE.md` に `@~/.claude/CLAUDE.md` を足し、`rules` を `~/.claude/rules` へのシンボリックリンクにする |
| `Unable to connect to API (INVALID_PURPOSE)` | 認証局の印がないか、サーバー認証を許さないルート証明書か中間証明書を発行し直してもらい、CA バンドルの古い写しを替える |
| `This session was started with <sign-in>, and this run would send its history using` | `--allow-account-switch` フラグの説明を見る |
| `didn't run a shell command that reads piped text` | 何もパイプで渡さず、信頼する引数だけをコマンド名の後に書く（`claude -p "/<name> <arguments>"`） |
| `Not using the self-hosted runner's model access` | `allowNestedModelAccessUnderForceLogin` と `--nested-model-access` の説明を見る |

**壊れた `~/.claude.json` の扱いも変わりました。** `claude -p` は既定では終了コード 1 で終わりますが、v2.1.348 以降で `CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP` を設定していれば、バックアップから戻して走り続けられます。SSH のエラーの行は、`desktop-ssh-troubleshooting` への案内か、その場での対処に変わり、`Folder not found on <host>` の行はなくなりました。

- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#find-your-error)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#find-your-error)
- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#configuration-error-in-claude-json)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#configuration-error-in-claude-json)

## 6. costs の Team と Enterprise の説明が書き直された

**Team と Enterprise では、シートごとの使用枠の説明が外れました。** 5 時間と 1 週間の枠、枠を超えて使わせる方法などの説明がなくなり、プランごとの上限と請求はヘルプセンターの記事を見る形になっています。費用の上限は **Organization settings > Usage** で決めます。支出のレポートが usage credits の支出を対象にし、Owner が usage credits をオンにすると現れるのは、Team プランとシート制の Enterprise プランだと書き分けられました。

**Console では、人ごとの使用量を見る方法が載りました。** **Cost** と **Usage** のページで **Group by** を **User** にします。API キーなしでサインインした開発者の使用量は **No API key** に入ります。

**使う人向けの案内も変わりました。**

- **セッションに名前を付けて離れる**: `/rename` してから `/clear` する代わりに、ターミナルで `/clear <name>` を実行します
- **モデルの切り替え**: ターミナルの `/model` は、選んだモデルを既定としても保存します。そのセッションだけ切り替えるには、一覧で `s` を押します
- **使用額の上限に届いたとき**: Pro・Max・Ultra で usage credits が残っていれば、ターミナルで `/rate-limit-options` を実行して上限を上げるか外します

- [コストを効果的に管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/costs#claude-for-teams-and-enterprise)
- [Manage costs effectively - Claude Code Docs (English)](https://code.claude.com/docs/en/costs#claude-for-teams-and-enterprise)
- [コストを効果的に管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/costs#claude-console)
- [Manage costs effectively - Claude Code Docs (English)](https://code.claude.com/docs/en/costs#claude-console)

## 軽微な更新

<!-- light:minor-updates:start -->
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
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月15日 00:40:19 UTC から 2026年12月16日 03:38:54 UTC に替わり、7,227 行から 7,259 行になりました。`llms.txt` は 453 行・URL 227 から 456 行・URL 230 になり、各言語の索引の「227 pages」も「230 pages」になりました。既存のページで `llms.txt` の説明文が変わったのは `tools-reference` だけです。`llms-full.txt` の `Source:` の行は 230 から 234（一意なページは 227 から 230）、総行数は 141,112 行から 141,836 行です。コードフェンスの外の h2〜h6 の見出しは 6,569 から 6,596 になりました（追加 162・削除 135）。このうち、2 回目に載るページの入れ替わりによるものが追加 72・削除 68 です。残りは追加 90・削除 67 で、削除はすべて `desktop` の SSH の見出し、追加のうち 73 は新しい 3 ページのものです。

**行数の数え方について**: 大幅更新のページの行数は、`llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。`desktop` だけは、SSH の節が大きく抜けて既定の方式では行の対応がずれるので、`--patience` を付けて数えました（既定では追加 270・削除 1,608 になります）。新しいページの行数は、ページ全体の行数です。`llms-full.txt` 全体の `git diff` の数（追加 10,401・削除 9,677）には、ページの並べ替えと重複のぶんが入っているので、ページの行数を足しても一致しません。

**参考リンクについて**: 日本語版は、内容が変わったページ（changelog を除く）の HTML を 2026年12月16日に取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。`code-review-local` の `#choose-what-to-review` は、日本語版がまだ前の説明のままなので英語だけにしています。見出しの id は文言と一致しないことがあります（`#mcp-events`・`#check-setup-before-update`・`#ssh-sign-in-length-and-offboarding`・`#where-the-settings-go` など）。リンクは HTML 上の id を使っています。`tools-reference` の一覧の表は最初の見出しより前にあるので、ページの先頭にリンクしました。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-14.md](./archives/latest/2026-12-14.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-14.md](./archives/latest-detail/2026-12-14.md)

<!--
base_commit: 7d2f21ab3fae433a2517fd43631f354976683e8c
head_commit: a66ae0823795634c1feac487101bda681fc005bf
generated_at_full: 2026-12-16T15:13:46+09:00
-->
