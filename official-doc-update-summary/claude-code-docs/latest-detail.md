---
対象期間: 2026年11月29日 〜 2026年11月30日
作成日: 2026-11-30
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、Projects が Team と Enterprise のプランに広がったことと、Desktop の SSH セッションでプラグインのフックや手元の設定がどう扱われるかの説明が中心です。Opus 4.8 の fast mode は 2026年11月30日で終わり、CLI のコンピューターの使用は Team と Enterprise にも広がり始め、Dispatch は廃止されることになりました。mods のリファレンスは、イベントやメソッドの表をやめて型宣言の探し方を案内する形に変わりました**。内容が変わったのは 70 ページ（changelog を含む）で、このうち `plugins/mods/reference`・`desktop`・`claude-projects`・`skills` の 4 ページが 50 行以上変わった大幅更新です。changelog には v2.1.333（268 項目）が加わりました。新規ページと新着情報のページはなく、`llms.txt` は `plugins/mods/reference` の説明文の 1 行だけが変わりました（URL は 221 のまま）。`llms-full.txt` の生の差分は追加 1,010・削除 828 で、総行数は 137,791 行から 137,973 行になりました。

主要なものを以下に挙げます。

1. Projects が Team と Enterprise のプランでも使えるようになり（パブリックベータ）、Owner が 3 つの設定を順にオンにする手順、使えない組織とシートの条件、カスタムロールに要る 6 つの権限、従来のプロジェクト（classic projects）の扱いが載った
2. Desktop の SSH セッションではプラグインのフックがリモートのマシンに送られないことがあるため、ガードレールのフックをリモートのマシンの設定に定義し直す手順が載った。手元の `~/.claude/` のスキル・フック・設定は写されず、`claude_desktop_config.json` の MCP サーバーの多くはリモートのマシンで起動する、とも明記された
3. Opus 4.8 の fast mode が 2026年11月30日に終わり、Opus 4.8 で fast mode がオンのままだと API が要求を拒むようになった。fast mode に対応するモデルは Fable 5.2・Opus 5.5・Opus 5 になり、料金の表からも Opus 4.8 の行が外れた
4. CLI のコンピューターの使用が、対象の Team と Enterprise の組織にも順に広がり始めた（Claude Code v2.1.332 以降が要り、Owner がオンにする）。Dispatch は廃止されることになり、新しい利用者は使えず、離れた場所から作業する方法の比較の表からも外れた
5. mods のリファレンスがイベント・メソッド・要素の表をやめ、GitHub にある型宣言（`claude-code.d.ts`）で名前を探す方法の案内に変わった。残った説明は `next.to` や自分で加えた名前空間などの h2 に分かれた
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Projects が Team と Enterprise のプランでも使えるようになった**](#1-projects-が-team-と-enterprise-のプランでも使えるようになった):  
  `claude-projects` の冒頭の注記が、Pro・Max・Ultra・Team・Enterprise のプランでのパブリックベータになりました。h2「Turn Projects on for your organization」ができ、Owner が **Cloud sessions**・**Chat and Cowork unified**・**Project coordinator** の 3 つの設定をこの順にオンにする手順と、使えない組織とシートの条件、カスタムロールに要る 6 つの権限、従来のプロジェクト（classic projects）の扱い、Projects をオフにする方法が載っています
2. [**Desktop の SSH セッションでプラグインのフックが動かないときの対処が載った**](#2-desktop-の-ssh-セッションでプラグインのフックが動かないときの対処が載った):  
  `desktop` に h4「Plugin hooks that don't run in an SSH session」ができました。Desktop はリモートのマシンに置くプラグインの写しにフックを含めないことがあり、ガードレールとして頼るフックは、リモートのマシンの設定に定義し直す（5 つの手順）よう述べます。手元の `~/.claude/` のスキル・フック・設定が写されないことと、`claude_desktop_config.json` の MCP サーバーの扱いの h4 も加わりました
3. [**Opus 4.8 の fast mode が 2026年11月30日に終わった**](#3-opus-48-の-fast-mode-が-2026年11月30日に終わった):  
  `fast-mode` の警告が「2026年11月30日に外される」から「外された」になり、Opus 4.8 で fast mode がオンのままだと API が要求を拒む、と書かれました。fast mode に対応するモデルは Fable 5.2・Opus 5.5・Opus 5 で、リサーチプレビューは Opus 5 だけになり、料金の表からも Opus 4.8 の行が外れています
4. [**CLI のコンピューターの使用が Team と Enterprise に広がり始め、Dispatch は廃止されることになった**](#4-cli-のコンピューターの使用が-team-と-enterprise-に広がり始めdispatch-は廃止されることになった):  
  `computer-use` の注記に、対象の Team と Enterprise の組織にも順に広がっている（Claude Code v2.1.332 以降が要り、Owner がオンにする）と加わりました。Dispatch は「廃止される途中で、新しい利用者は使えない」になり、`desktop` の h4「Set up Dispatch」と、`platforms`・`remote-control` の比較の表の Dispatch の行が外れました
5. [**mods のリファレンスが型宣言の探し方の案内に変わった**](#5-mods-のリファレンスが型宣言の探し方の案内に変わった):  
  `plugins/mods/reference` から、フック関数・イベント・mods API のメソッド・要素・設定と環境変数・コマンドの表が外れ、h2「Look up an event, method, or prop」で GitHub の型宣言を名前の形で探す方法を案内する形になりました。ページは 491 行から 236 行になり、`llms.txt` の説明文も変わっています
<!-- light:highlight-list:end -->

## 1. Projects が Team と Enterprise のプランでも使えるようになった

**`claude-projects` の冒頭の注記が、Projects は Pro・Max・Ultra・Team・Enterprise のプランでパブリックベータ、になりました。** これまでは Pro・Max・Ultra だけで、Team と Enterprise にはまだ提供していない、と書かれていました。サイドバーの **Projects**（見当たらなければ **More** のメニュー）を探し、見つからないときはプランごとに次のようにします。

- **Pro・Max・Ultra**: 順に提供しているので、待機リストに登録します
- **Team と Enterprise**: Owner に Projects をオンにしてもらいます。「Project coordinator is off for your organization」や「Projects aren't available to you right now」と出たときも同じで、カスタムロールなら、そのロールに要る権限を Owner に確かめてもらいます
- **Enterprise の Standard と Chat のシート**: claude.ai のサイドバーの **Projects** を選びます。シートに Claude Code が含まれないので、Code タブは使えません

**h2「Turn Projects on for your organization」ができました。** Team か Enterprise の組織で Projects をオンにするには、Owner が次の 3 つの設定をこの順にオンにします。オンになったかは、claude.ai/code/projects/browse に **New project** のボタンがあるかで確かめます。

1. **Organization settings > Claude Code** の **Cloud sessions**
2. **Organization settings > Capabilities** の **Chat and Cowork unified**（統合された Claude の体験の設定）
3. **Organization settings > Projects** の **Project coordinator**（Project coordinator は、Claude がプロジェクトで担う役割の名前）

その下に h3 と h4 が並びます。

- **「Organization and seat requirements」**: HIPAA を有効にした組織、Zero Data Retention の組織、顧客管理の暗号鍵（CMEK）を使う組織、一部のカスタムのデータ保持の設定の組織は Projects を使えません（最後のものは、**Project coordinator** をオンにするときに `Projects isn't available for organizations with a custom data retention period` と出ます）。Enterprise では、メンバーのシートが **Lite** 以外（**Standard** や **Chat** など）である必要があります
- **「Give custom roles access to Projects」**: カスタムロールのメンバーには 6 つの権限が要ります。Chat の区分の **Chat**・**Code execution and file creation**・**Chat and Cowork unified**・**Projects** と、Claude Code の区分の **Claude Code**・**Claude Code cloud sessions** です（後の 2 つは **Standard** や **Chat** のシートのメンバーにも要る）。欠けたロールがあると、**Project coordinator** のトグルの隣に **On for some roles** と出て、**Edit role access** から足せます。**All generally available** を使うロールでも、Projects はベータなので **Projects** の権限をオンにします
- **「Members keep classic projects」**: オンにした後も、メンバーは claude.ai のチャットと Cowork の従来のプロジェクト（classic projects）をそのまま持ちます。自分が作ったものはそのページからアップグレードでき（共有したものやアーカイブしたものなどは不可）、指示・ファイル・メモリーを写した新しいプロジェクトができて、飛ばしたものは `UPGRADE-NOTES.md` に挙がります。元のプロジェクトはアーカイブされ、**Restore** で戻せますが、新しいプロジェクトに足したものは写し戻されません
- **「Turn Projects off」**: **Project coordinator** をオフにすると、メンバーはプロジェクトを開く・読む・一時停止・アーカイブ・削除はできますが、メッセージを送ったりスレッドを始めたりはできず、プロジェクトのクラウドのスケジュールタスクも実行を飛ばします。h4「Stop threads that are already running」は、走っているスレッドは止まらないので、クラウドのスレッドはプロジェクトを一時停止し、自分のコンピューターのスレッドは Desktop アプリか `claude remote-control` を終えてもらう、と述べます。h4「Keep Projects off on a Team plan」は、Team のチームで Projects がオンにされるという通知がトグルの下に出たら **Keep disabled** を選ぶ、です

ほかの節も Team と Enterprise に合わせて改められました。

- **h3「Check the prerequisites」→「Prerequisites」**（HTML の id は `#check-the-prerequisites` のまま）: プランの条件が、Pro・Max・Ultra・Team のプランか、**Lite** 以外の Enterprise のシートになりました。Team と Enterprise では、claude.ai のチャットや Cowork の **Projects** のページの **New project** は従来のプロジェクトも作るので目安にならず、claude.ai/code/projects/browse で確かめます（Enterprise の **Standard** と **Chat** のシートでも開ける）
- **既存のセッションから始める**: Team と Enterprise では、セッションのサイドバーのメニューに **Continue in project** が出ません。h4「Bring a session's work into a project yourself」ができ、プロジェクトを最初から作るか既存のものを開いて、セッションの作業を説明するか、ブランチを push してリポジトリを加え、ブランチの名前を伝える、と述べます。**Set up project** のバナーの段落は外れました
- **New project のダイアログ**: **Project coordinator** のトグルが見えたらオンのままにする（オフにすると従来のプロジェクトができる）、という項目が加わりました
- **自分のコンピューターでスレッドを走らせる**: Team と Enterprise では、先に Owner が組織の Remote Control をオンにする必要がある、と加わりました。要る Claude Code の版は v2.1.280 から v2.1.302 以降になり、トラブルシューティングの表の `Claude is out of date on your device` の行も同じになっています
- **制限**: 「ベータの間、組織の単位の管理はない」という文が外れました。h3「Classic projects」も加わり、従来のプロジェクトは会話と参照のファイルをまとめるもので、スレッドも Project coordinator もない、と述べます

関連して、`agents` の比較の表の Projects の行が「Pro・Max・Ultra・Team・Enterprise でパブリックベータ」になり、`admin-setup` の「Decide what to enforce」には、Owner が **Projects** のページで組織の Projects をオン・オフする、という項目が加わりました。

- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#turn-projects-on-for-your-organization)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#turn-projects-on-for-your-organization)

## 2. Desktop の SSH セッションでプラグインのフックが動かないときの対処が載った

**`desktop` の「SSH sessions」に h4「Plugin hooks that don't run in an SSH session」ができました。** Desktop は、リモートのマシンに置くプラグインの写しに、プラグインのフックをいつも含めるわけではなく、含めなかったフックは動きません。

- **送られない条件**: 手元のコンピューターかリモートのマシンが Windows なら、Desktop はフックを省きます。両方が macOS か Linux でも、Claude のアカウントでは Anthropic が一部のアカウントでだけフックの送信をオンにしており、どのアカウントかは調べられないので、ガードレールとしては当てにしないよう述べます。サードパーティのプロバイダーでの扱いは claude.com の文書を見ます
- **見分け方**: セッションに、プラグインが「runs without its hooks」というメッセージが出れば省かれたと分かります（出ないセッションもある）。「gave no usable answer」と出たら、下の h5「Fix a hook that gave no usable answer」へ進みます
- **どうするか**: 組織が操作を止めるのに頼るガードレールのフックは、メッセージによらずリモートのマシンに定義し直します。そのほかのフックは、メッセージがリモートのマシンへのインストールを勧めるならそうし、手順を名指すならそれに従い、何も出ないか繰り返すならリモートのマシンに定義します

その下に h5 が 3 つあります。

- **「Define a plugin's hook on the remote machine」**: 人が接続する各マシンで行う 5 つの手順です。①フックが実行するスクリプトと読むファイルをリモートのマシンのフォルダーに写し、`CLAUDE_PLUGIN_ROOT`（新しいフォルダーのパス）・`CLAUDE_PLUGIN_DATA`（各ユーザーの `$HOME` のフォルダー）・`CLAUDE_PLUGIN_OPTION_<KEY>`（秘密でなければその値）を置き換えます。秘密はスクリプトやコマンドに書かず、対象の人だけが読めるファイルから読ませ、ガードレールならフォルダーを管理者だけが書けるようにして、プログラムはフルパスで呼びます。②フックを設定に加えます。ガードレールはそのマシンの管理設定のファイルかポリシーに置き、サーバー管理設定には置きません（スクリプトのないほかのコンピューターにも届くため）。自分用なら `~/.claude/settings.json` に置き、`allowManagedHooksOnly` や `strictPluginOnlyCustomization.hooks` で制限されていれば管理者に管理設定へ加えてもらいます。例として、`/opt/claude-hooks/scripts/guard.sh` を Bash の前に実行する `/etc/claude-code/managed-settings.json`（`"parentSettingsBehavior": "merge"` 付き）が載っています。③サーバー管理設定や MDM のポリシーがあるときに管理設定の複数の出どころがどう組み合わさるかを確かめ、④ `$HOME` にファイルを作らせて新しいフックが働いたかを試し、⑤試験が通ったら `"onFailure": "block"` を加えて、フック自体が失敗したときも操作を止めます。どの手順でもフックは改ざんできなくはならない、とも述べます
- **「Install a plugin on the remote machine」**: リモートのマシンのターミナルで、手元で使ったマーケットプレイスからプラグインを入れます。Desktop が入れた Claude Code は `PATH` にないので、`claude` が見つからなければ先に Claude Code を入れます
- **「Fix a hook that gave no usable answer」**: `A hook of the "<plugin>" plugin gave no usable answer, so it didn't check this action` と出たら、フックはリモートのマシンで失敗しています。フックのコマンドが呼ぶ `python3` や `jq` が入っているかを確かめ、失敗時に止めるなら `onFailure: "block"` を設定します

**手元の設定の扱いの h4 も 2 つ加わりました。**

- **「Skills, hooks, and settings from your computer」**: Desktop は手元の `~/.claude/skills/` も、`~/.claude/settings.json` のフックやそのほかの設定も、リモートのマシンに写しません。SSH セッションで使うには、リモートのマシンのホームディレクトリの `~/.claude/` に置き、フックが実行するスクリプトも写してパスを直します。プロジェクトの設定は、リモートのマシンのプロジェクトのフォルダーにない `.claude/` のファイル（Git が除外しがちな `settings.local.json` など）を写します
- **「MCP servers from `claude_desktop_config.json`」**（HTML の id は `#mcp-servers-from-claude_desktop_config-json`）: SSH セッションでは、`claude_desktop_config.json` の MCP サーバーの多くがリモートのマシンで起動するので、それらが実行するコマンドをリモートのマシンに入れます。コマンドが `/Users/`・`/opt/homebrew/`・`/Applications/` の下のような絶対パスのサーバーは省かれることがあり、`env` からは `MCP_` で始まる名前と `DEBUG`・`NODE_ENV` のような決まった名前だけが送られ、リモートのマシンに `managed-mcp.json` があればどれも送られません。引数と `MCP_` の変数はそのまま送られるので、リモートのマシンを信頼しない限り秘密を入れないよう述べます

あわせて、「SSH sessions」の冒頭に、プラグインのフックは動かないことがある、という文とこの h4 へのリンクが加わり、「Shared configuration」は、Desktop と CLI が同じ設定を読むのはローカルのセッションでのこと、SSH セッションは上の 2 つの節を見る、という書き方になりました。`security-guidance` の「Install the plugin」も、Desktop アプリの SSH セッションではリモートのマシンにプラグインを入れる（レビューはフックなので、手元の写しに頼らない）、と分けて書かれています。

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#plugin-hooks-that-dont-run-in-an-ssh-session)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#plugin-hooks-that-dont-run-in-an-ssh-session)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#skills-hooks-and-settings-from-your-computer)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#skills-hooks-and-settings-from-your-computer)

## 3. Opus 4.8 の fast mode が 2026年11月30日に終わった

**`fast-mode` の警告が、Opus 4.8 の fast mode は 2026年10月30日に非推奨になり、2026年11月30日に「外される」から「外された」になりました。** Opus 4.8 で fast mode がオンのままだと API が要求を拒むので、Opus 5.5 に移るか、セッションで fast mode をオフにします。

- **対応するモデル**: Anthropic の API で fast mode に対応するのは Fable 5.2・Opus 5.5・Opus 5 になりました。リサーチプレビューは Opus 5 だけで、料金（入力/出力の MTok あたり）も Fable 5.2 が $16/$80、Opus 5.5 が $8/$40、Opus 5 が $10/$50 で、表から Opus 4.8 の行が外れました。Console の組織で提供のアクセスが要るのも Opus 5 だけです
- **Opus 4.8 に切り替えたとき**: h3「Switch models while fast mode is on」に「Switch to Opus 4.8」の項目が加わりました。Anthropic の API では、fast mode は対応する Opus のモデルと同じようにオンのまま残るか戻りますが、API は fast mode の要求を拒みます。Opus 4.8 を標準の速さで使うには `/fast off` を実行します。対応しないモデルで `/fast` を実行すると Opus に切り替わる、`"fastMode": true` を対応しないモデルで設定するとそのモデルのまま fast mode がオフになる、という説明は、どちらも「Opus 4.8 以外の」に限られました
- **作業中の切り替え**: 「Toggle fast mode」の中にあった、Claude の作業中に `/fast` を実行したときの段落が、h3「Toggle fast mode while Claude is working」に分かれました。速さの変更は次のターンからで、fast mode をオンにしてモデルも切り替わるなら、新しいモデルは走っているターンの次の要求から使われます

ほかのページも合わせて改められました。`settings-reference` の `fastMode` は対応モデルが 3 つになり、`/fast` で Opus に切り替わるのは Opus 4.8 以外の対応しないモデルから、になりました。`feature-availability` の Console の列は「Opus 5 は提供のアクセスが要る」になっています。`agent-view` の「Set the model, effort, and fast mode」は、まず `/model` で fast mode に対応するモデルを選ぶ、という順の書き方になり、`prompt-caching` の「Turning on fast mode」と `interactive-mode` の「When Claude Code sends what you queued」は、`/fast` でモデルも切り替わる場合、という書き方になりました。

- [fast mode で応答を高速化 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/fast-mode#switch-models-while-fast-mode-is-on)
- [Speed up responses with fast mode - Claude Code Docs (English)](https://code.claude.com/docs/en/fast-mode#switch-models-while-fast-mode-is-on)

## 4. CLI のコンピューターの使用が Team と Enterprise に広がり始め、Dispatch は廃止されることになった

**`computer-use` の冒頭の注記が、CLI のコンピューターの使用は macOS で Pro・Max・Ultra のプラン向けのリサーチプレビューで、対象の Team と Enterprise の組織にも順に広がっている、になりました。** Team と Enterprise では Claude Code v2.1.332 以降が要り、Owner がオンにする必要があります。これまでは Team と Enterprise では使えない、と書かれていました。

- **`computer-use` のトラブルシューティング**: プランの条件が「自分のプランがコンピューターの使用を含むか」（`feature-availability` の「Availability by subscription plan」へのリンク）になり、Team か Enterprise では v2.1.332 以降が要る、それでも出なければ組織とロールで使えるかを Owner に尋ねる、と加わりました。Desktop との違いの表の行は「Personal denied apps list」になり、CLI では「Not available」です
- **`feature-availability`**: プランごとの表の行が「Computer use (CLI)」になり、Team と Enterprise の列が「Owner-enabled, rolling out」になりました（これまでは ✗）。Claude のサブスクリプションが要る機能の一覧からも、Pro・Max・Ultra の注記が外れています。`platforms` の CLI の行も、対応するプランの macOS でのコンピューターの使用、になりました

**Dispatch は「廃止される途中で、新しい利用者は使えない」になりました。** `desktop` の「Sessions from Dispatch」の注記は、まだ Dispatch を使っているなら、Dispatch が止まる前にすることを Dispatch のヘルプの記事で確かめる、代わりの方法は `platforms` の離れた場所から作業する方法を見る、と述べ、h4「Set up Dispatch」（Pro・Max・Ultra のプランが要る、という説明）は外れました。

- **比較の表**: `platforms` と `remote-control` の「離れた場所から作業する」方法の表から Dispatch の行が外れ、前置きの文が「Dispatch は廃止される途中で、新しい利用者は使えない」になりました。`platforms` と `remote-control` の関連リソースからも Dispatch が外れています
- **そのほか**: `mobile` の表の Dispatch の行も「廃止される途中で、新しい利用者は使えない」になり、プランの条件と、制限の「Dispatch plans」の項目は外れました。`feature-availability` の Dispatch の行は、Team と Enterprise の列も「Not available to new users」になり（これまでは ✗）、`glossary` の Dispatch の説明にも「廃止される途中」が加わっています

- [Claude に CLI からコンピュータを使用させる - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/computer-use)
- [Let Claude use your computer from the CLI - Claude Code Docs (English)](https://code.claude.com/docs/en/computer-use)
- [機能の利用可能性 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/feature-availability#availability-by-subscription-plan)
- [Feature availability - Claude Code Docs (English)](https://code.claude.com/docs/en/feature-availability#availability-by-subscription-plan)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#sessions-from-dispatch)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#sessions-from-dispatch)

## 5. mods のリファレンスが型宣言の探し方の案内に変わった

**`plugins/mods/reference` の説明が、「mods の完全なリファレンス」から「mod のイベント・メソッド・props をすべて挙げる型宣言を見つけ、ファイルの配置・どのアプリが何を描くか・制限を調べる」になりました。** `llms.txt` の説明文も同じに替わっています。

**h2「Look up an event, method, or prop」ができました。** GitHub の型宣言（`claude-code.d.ts`）を開いて、次の形で名前を探します。項目の上のコメントが、そのイベント・メソッド・props が何をするかを述べます。

- **イベント**: 引用符で囲んだ名前（例: `'tool.call'`）。項目がイベントのフィールドを持つ型を名指すので、次にその型を探す
- **フックの `next` 引数**: `type Next<`
- **mods API のメソッド**: 名前空間・コロン・波括弧（例: `$.fs.write` なら `fs: {`）
- **描画の場所の props**: 場所の名前とコロン（例: `AbovePrompt:`）
- **要素の props**: 要素の名前と `Props`（例: `ButtonProps`）

ブラウザーの検索で見つからなければ raw のファイルを探し、GitHub の写しは手元の版より新しいことも古いこともあるので、自分の版の宣言は Claude Code が mod のディレクトリに書く写しを探す、と述べます。

**外れた節**: フック関数の引数の表（「The hook function」）、イベントの表（「Events」と、その下の Tools・Prompts and what Claude reads・Commands and configuration・Turns・Session・Interface・Other mods・Settings hook events など）、mods API のメソッドの表（「Mods API methods」）、`Box` の余白の段階と `Text` の文字の props の表、`bold` から `weight` への置き換え、「Settings and environment variables」、「Commands」です。描画の場所の表からは `e.props` と `e.requestId` の列が、要素の表は丸ごと外れ、props は型宣言を探すよう案内します。代わりに h2「Related resources」ができ、イベントと要素の例は `plugins/mods/events` と `plugins/mods/interface`、設定のキーは `settings-reference`、環境変数は `env-vars`、コマンドは `plugins/cli-reference` を見るよう述べます。

**残った説明は h2 に分かれました。** 「Telemetry」（`telemetry.log` のフックには `{ to: 'collector' }` のフィルターを付ける。組み込みのガードを読み込むセッションでは、v2.1.328 以降、自分やほかのユーザーが入れた mod のフックは動かないので、組織の管理者に組織の mod として入れてもらう、という注記付き）、「Send a changed system prompt section or tool description with `breakPromptCache`」、「Send a changed tool list」、「Subagent starts」（`agent.spawn`。HTML の id は `#subagents` のまま）と h3「Resumed subagent runs」、「Mods API calls」、「Skip other mods' hooks with `next.to`」（`prepend` か `append` の tier の mod だけが呼べる）、「Namespaces you add」（`engine.create` で加えた名前空間）、「File writes」（`$.fs.write` はアトミックでない）です。「Elements」の下には h3「Buttons with children in the Desktop app and VS Code」と「Props the VS Code extension ignores」（ターミナルも `Text` の `size`・`mono`・`tabular` を無視する、と追記）ができ、制限の表には、1 つの `Raster` は 512 列・256 行、1 つの `Image` は 255 列・255 行、1 つの `Svg` の `source` は 131,072 文字、の行が加わりました。

ほかの mods のページも、リファレンスの外れた節へのリンクを、`plugins/mods/events`・`plugins/mods/api`・`plugins/mods/interface` の該当の節か、型宣言の探し方（`#look-up`）へのリンクに付け替えました。外れた表にあった版の条件は、`plugins/mods/interface` に「余白の段階の名前と `Text` の `size`・`weight`・`mono`・`tabular` は v2.1.299 以降が要る」「`ui.fault` は v2.1.289 以降が要る」、`plugins/mods/events` に「`skill.prompt` の `e.pluginName` と `e.path` は v2.1.299 以降が要る」と移っています（詳細は大幅更新 1 と軽微な更新を参照）。

- [mod リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/reference#look-up)
- [Mods reference - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/reference#look-up)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は `plugins/mods/reference` の説明文の 1 行だけが変わり、URL は 221 のままです。`llms-full.txt` の `Source:` の行も 226、固有のページも 221 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Mods reference**](#1-mods-reference) ([日本語](https://code.claude.com/docs/ja/plugins/mods/reference#look-up) / [English](https://code.claude.com/docs/en/plugins/mods/reference#look-up)):  
  413 行（追加 79・削除 334）が変わり、ページは 491 行から 236 行になりました。イベント・メソッド・要素などの表が外れ、型宣言の探し方の案内に変わりました（ハイライト 5）
- [**Desktop application**](#2-desktop-application) ([日本語](https://code.claude.com/docs/ja/desktop#plugin-hooks-that-dont-run-in-an-ssh-session) / [English](https://code.claude.com/docs/en/desktop#plugin-hooks-that-dont-run-in-an-ssh-session)):  
  227 行（追加 208・削除 19）が変わりました。SSH セッションのプラグインのフックと手元の設定の扱い（ハイライト 2）のほか、Kerberos でのサインイン、Desktop が止めない転送、Auto モードでもタスクが待つ理由の h5 が加わり、Dispatch の扱いも変わりました（ハイライト 4）
- [**Let Claude coordinate ongoing work with Projects**](#3-let-claude-coordinate-ongoing-work-with-projects) ([日本語](https://code.claude.com/docs/ja/claude-projects#turn-projects-on-for-your-organization) / [English](https://code.claude.com/docs/en/claude-projects#turn-projects-on-for-your-organization)):  
  203 行（追加 148・削除 55）が変わりました。Team と Enterprise での利用と組織での有効化（ハイライト 1）のほか、一時停止・アーカイブ・使用量の説明が改められ、1 日 500 スレッドの上限などの記述が外れました
- [**Extend Claude with skills**](#4-extend-claude-with-skills) ([日本語](https://code.claude.com/docs/ja/skills#share-skills) / [English](https://code.claude.com/docs/en/skills#share-skills)):  
  199 行（追加 4・削除 195）が変わりました。ほとんどは h3「Generate visual output」（コードベースを可視化するスキルの例）が外れたことによるものです
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。ページの並びは変わっていません。2 回載るページ（`model-config`・`permissions`・`cloud-environments`・`terminal-config`・`plugins/install`）は写しごとに数えています。大幅更新の 4 ページに次いで多いのは `model-config` の 38 行（写しごとに追加 27・削除 11）、`fast-mode` と `plugins/mods/interface` の 30 行、`plugins/mods/create` の 28 行で、どれも 50 行に届きません。changelog（追加 284）は軽微な更新でまとめます。

## 1. Mods reference

**`plugins/mods/reference` は 413 行（追加 79・削除 334）が変わり、`llms-full.txt` の中のページは 491 行から 236 行になりました。** 見出しは 26 が外れて 14 が加わりましたが、このうち「Telemetry」「Mods API calls」（h3 から h2）、「Send a changed system prompt section or tool description with `breakPromptCache`」「Send a changed tool list」（h4 から h2）、「Fields on Claude Code's own `http.fetch` requests」（h4 から h3）の 5 つは同じ名前のまま階層が上がっただけです。`llms.txt` の説明文も変わりました。

- **新しい案内**: h2「Look up an event, method, or prop」（詳細はハイライト 5 参照）
- **外れた表と節**: フック関数・イベント・mods API のメソッド・要素・設定と環境変数・コマンドの表と、`Box` の余白の段階・`Text` の文字の props（詳細はハイライト 5 参照）
- **分かれた h2**: 「Subagent starts」「Skip other mods' hooks with `next.to`」「Namespaces you add」「File writes」「Related resources」と、h3「Resumed subagent runs」「Buttons with children in the Desktop app and VS Code」「Props the VS Code extension ignores」（詳細はハイライト 5 参照）
- **描画の場所と制限**: 描画の場所の表は「Site」と「Rendered on」の 2 列になり、制限の表に `Raster`・`Image`・`Svg` の 1 つあたりの上限の行が加わりました

- [mod リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/reference#look-up)
- [Mods reference - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/reference#look-up)

## 2. Desktop application

**`desktop` は 227 行（追加 208・削除 19）が変わり、`llms-full.txt` の中のページは 2,599 行から 2,788 行になりました。** 見出しは h4 が 3 つ（「Skills, hooks, and settings from your computer」「MCP servers from `claude_desktop_config.json`」「Plugin hooks that don't run in an SSH session」）と h5 が 6 つ加わり、h4「Set up Dispatch」が外れました。`llms.txt` の説明文は変わっていません。

- **SSH セッションのフックと手元の設定**: 3 つの h4 と、その下の h5「Define a plugin's hook on the remote machine」「Install a plugin on the remote machine」「Fix a hook that gave no usable answer」（詳細はハイライト 2 参照）
- **h5「Sign in with Kerberos」**: リモートのマシンに Kerberos（GSSAPI）でサインインするには、手元の SSH の設定でそのマシンの `GSSAPIAuthentication yes` をオンにします。Windows では、Desktop の組み込みの SSH クライアントは Kerberos でサインインできないので、OpenSSH のクライアントで接続するようにします。ターミナルで `ssh devbox` がサインインできるのを確かめてから Desktop に SSH の接続を加え、`Get a new Kerberos ticket, then try again` と出たら、macOS と Linux は `kinit` を実行し、Windows は会社のネットワークか VPN につないでからロックとロック解除をします
- **転送の設定**: h5「Forwarding settings that Desktop leaves off」で、Desktop が自分の接続でオフにする設定に `GSSAPIDelegateCredentials` が加わり、Claude Desktop v4.16336.0 以降はターミナルと `!` で始まるコマンドでもオフにする（例外あり）、になりました。h5「Forwarding that Desktop doesn't turn off」ができ、例外として、v4.16336.0 より前の版、踏み台（ジャンプホスト）での `GSSAPIDelegateCredentials`、`ssh` を実行する `ProxyCommand`、共有の接続（`ControlMaster` と `ControlPath`。`ssh -O exit devbox` で閉じる）を挙げます。設定を探して消す手順は 5 つになり、`ssh -G` の出力で探す行に `forwardx11 yes`・`tunnel` が `false` 以外・`gssapidelegatecredentials yes` が加わり、`~/.ssh/config` になければ `/etc/ssh/ssh_config`（Windows は `%ProgramData%\ssh\ssh_config`）を見る、とあります
- **切断中のタスク**: 「Limits while Desktop is disconnected」の「Long absences」が「Time limit」になり、`This host stops Claude Code after 1 hour when no one is connected.` のような行が出たら、リモートのマシンの管理者が時間の上限を設けている（切断がその時間続くとタスクが終わりうる）、と加わりました。MCP サーバーの項目は、`claude_desktop_config.json` のサーバーのツールも使い続けるには Claude Desktop v5.11492.0 以降に更新する、という書き方になっています
- **h5「Why a task waits in Auto mode or Bypass permissions」**: Auto モードと Bypass permissions でも、Claude の質問・計画の承認・`ask` のルールに当たるツールの呼び出しのプロンプトにはタスクが答えを待ちます（どちらのモードでも Claude は尋ねずに plan モードに切り替えうる）。リモートのマシンの `~/.claude/settings.json` に `permissions.denyInsteadOfPrompting` を設定すると（リモートのマシンの Claude Code v2.1.319 以降）、尋ねる代わりに拒みます。その間は、質問・plan モード・計画を出すツールなしで働き、Auto モードでは繰り返しのブロックの後のプロンプトが出ず、連続 20 回のブロックでターンかサブエージェントの実行が終わります。`settings-reference` の `permissions.denyInsteadOfPrompting` の適用先にも Desktop の SSH セッションが加わりました
- **そのほか**: 「Sessions from Dispatch」の注記と、h4「Set up Dispatch」が外れたこと（詳細はハイライト 4 参照）。「Install plugins」の、組織が一括で管理するプラグインが使えるのは「デスクトップのセッション」から「ローカルのセッション」になりました

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#use-your-ssh-configuration)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#use-your-ssh-configuration)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#keep-a-task-running-while-desktop-is-disconnected)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#keep-a-task-running-while-desktop-is-disconnected)

## 3. Let Claude coordinate ongoing work with Projects

**`claude-projects` は 203 行（追加 148・削除 55）が変わり、`llms-full.txt` の中のページは 526 行から 619 行になりました。** 見出しは h2 が 2 つ（「What you can do with a project」「Turn Projects on for your organization」）、h3 が 5 つ、h4 が 3 つ加わり、h3「Check the prerequisites」が「Prerequisites」に改称されました（HTML の id は旧名のまま）。`llms.txt` の説明文は変わっていません。

- **Team と Enterprise での利用**: 冒頭の注記、「Turn Projects on for your organization」とその下の節、「Prerequisites」、h4「Bring a session's work into a project yourself」、h3「Classic projects」（詳細はハイライト 1 参照）
- **冒頭の構成**: プロジェクトでできることの 3 つの項目が h2「What you can do with a project」に入り、claude.ai のチャットや Cowork で使っているプロジェクトは従来のプロジェクトだ、という文が加わりました。会話の役割は「Project coordinator」と呼ばれるようになっています
- **使い方の説明の整理**: 新しいプロジェクトは Opus をどこでも使い、スレッドは中程度、会話は低い effort で動く、という既定の説明が外れ、**Threads** の設定を確かめる、という書き方になりました。Overview の **Landing** は「マージの待ち行列に入ったか、自動マージがオンで承認された」スレッドになりました。プロジェクトがリポジトリを持った後は同じ GitHub の所有者のリポジトリしか Claude が加えられない、という段落と、プロジェクトの会話そのものにはコネクターがない、という文、信頼済みのデバイスのせいで **Work locally** が灰色になる、という段落は外れました
- **一時停止とアーカイブ**: 一時停止はプロジェクトの会話と走っているクラウドのスレッドを止める、になり、**Resume** はメッセージの欄の代わりに出るバナーにあります。アーカイブを戻した後は、どの作業を再開するかを会話で Claude に伝える、になりました。一時停止やアーカイブの後も自分のコンピューターのスレッドは走り続けるので、ヘッダーのノートパソコンのアイコンから **Disconnect** を選んで止める、と加わっています
- **使用量**: 1 日あたり新しいスレッドは 500 まで、という上限の文と、Pro・Max・Ultra のキャッシュの寿命は 1 時間、という文が外れました。使用量のクレジットを加える方法と、Team と Enterprise の組織のコストの管理と Claude Enterprise の消費のガイドへのリンクが加わり、アイドルのプロジェクトはスケジュールタスク・見守っているプルリクエスト・上限を待つスレッドに起こされたときだけプランを使う、になりました
- **制限とトラブルシューティング**: スレッドのモデルのプロバイダーが Anthropic に限られる、という句が外れました。リポジトリのアクセスのエラーから「Claude can't access」の項目が、メッセージの表から `Couldn't start in` の行が外れています

- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#pause-archive-or-delete-a-project)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#pause-archive-or-delete-a-project)
- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#what-draws-on-your-plan)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#what-draws-on-your-plan)

## 4. Extend Claude with skills

**`skills` は 199 行（追加 4・削除 195）が変わり、`llms-full.txt` の中のページは 1,296 行から 1,105 行になりました。** 見出しは「Share skills」の下の h3「Generate visual output」が外れ、加わったものはありません。`llms.txt` の説明文は変わっていません。

- **「Generate visual output」が外れた**: スキルに同梱したスクリプトでブラウザーで開く対話的な HTML を作る例として、ディレクトリの木を開閉でき、ファイルの種類ごとの大きさを棒グラフで示す `codebase-visualizer` のスキル（`SKILL.md` と、Python の標準ライブラリだけで書いた `visualize.py`）を載せていた節です
- **同じ名前のスキルの解決**: 「Resolve skills that share a name」の表の、バンドルのスキルと同じ名前の行が「名前が予約されていなければ自分のスキル」になりました。例は、プロジェクトの `doctor` のスキルは `/doctor` を置き換え、別名の `/checkup` はバンドルのスキルを走らせる、で、ローカルのターミナルのセッションで自分のスキルが読み込まれたかは `/skills`（バンドルのスキルは出ない）で確かめる、と加わりました。これまでの `code-review` と `/review` の例と、`ship`・`ship-local`・`steward` を除く、という句は外れています
- **フロントマター**: `effort` の項目から、省いたときは effort の決まる順で決まる、という文が外れました。「Available string substitutions」の例は、`allowed-tools: Bash("${CLAUDE_SKILL_DIR}/scripts/render.sh" *)` のように、スクリプトのパスを二重引用符で囲む形になりました

- [Claude をスキルで拡張する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/skills#share-skills)
- [Extend Claude with skills - Claude Code Docs (English)](https://code.claude.com/docs/en/skills#share-skills)
- [Claude をスキルで拡張する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/skills#resolve-skills-that-share-a-name)
- [Extend Claude with skills - Claude Code Docs (English)](https://code.claude.com/docs/en/skills#resolve-skills-that-share-a-name)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）です。`llms.txt` は `plugins/mods/reference` の説明文の 1 行だけが変わりました（441 行のまま）。対象期間の取り込みは `5e05645` の 1 回です。`llms-full.txt` で内容が変わったのは **70 ページ**（changelog を含む）で、大幅更新の 4 ページ（合計で追加 439・削除 603）と changelog（追加 284）を除く **65 ページ**の変化は、合計で追加 287・削除 225 です（全体で追加 1,010・削除 828 になり、生の差分と一致します）。2 回載るページのうち `model-config`・`permissions`・`cloud-environments`・`terminal-config` は、2 つの写しが同じように変わりました。以下は、この 65 ページの変更と、changelog に加わった **v2.1.333（2026年11月30日、268 項目。Added 53・Changed 20・Improvements 32・Bug fixes 163）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- Projects の Team と Enterprise での利用（`agents`・`admin-setup`。詳細はハイライト 1 参照）
- Desktop の SSH セッションでのプラグインのフックと手元の設定の扱い（`security-guidance`・`settings-reference`。詳細はハイライト 2 参照）
- CLI のコンピューターの使用の Team と Enterprise への拡大（`feature-availability`・`platforms`。詳細はハイライト 4 参照）
- **管理者の `availableModels` が Cowork を制限する場合の h4 ができた**（`model-config` の「When the allowlist limits Cowork」。2 回載るページの 2 か所とも）。Team のプランでは、claude.ai がサーバー管理設定の空でない `availableModels` を Cowork に当てます。Enterprise のプランでも、Anthropic が組織でそれをオフにするまでは同じです。当てている間は、Cowork のモデルの選択肢が一覧の外のモデルを隠すか灰色にし、リモートの Cowork のセッションではサーバーも一覧の外のモデルを拒みます。統合された会話は、リモートの Cowork のセッションで走るまでは確かめられず、そこへ移るときに一覧の外のモデルなら知らせなしに一覧のモデルに切り替わり、一覧の外を選ぶと `Your organization's settings don't allow this model here` で始まるメッセージで失敗します。利用者のマシンのセッションでは選択肢の外では強制されません。Enterprise では、オフになったかを示す設定がないので、この一覧に頼らず、Haiku 以外のモデルは **Organization settings > Models** で無効にするよう述べます（Claude Code とチャットからも外れる）。表の Cowork の列と箇条書きもこれに合わせて書き直されました — [日本語](https://code.claude.com/docs/ja/model-config#when-the-allowlist-limits-cowork) / [English](https://code.claude.com/docs/en/model-config#when-the-allowlist-limits-cowork)
- **auto モードの 3 回連続のブロックの後のカウントダウンの h4 ができた**（`permission-modes` の「Countdown after three blocks in a row」）。3 回続けてブロックされた後に `Claude Code will automatically block this request` と出たら、答えるまでの時間は 2 分です。上下の矢印のキーでプロンプトを待たせたままにでき、時間が切れると Claude Code はその操作をブロックし、Claude は作業を続けます。再び試させるには `/permissions` の **Recently blocked** のタブで承認します。カウントダウンのあるターミナルのセッションでは、間にファイルを読んだり許可のルールに当たるコマンドを走らせたりしても、ブロックは連続として数えられます — [日本語](https://code.claude.com/docs/ja/permission-modes#countdown-after-three-blocks-in-a-row) / [English](https://code.claude.com/docs/en/permission-modes#countdown-after-three-blocks-in-a-row)
- **サーバー管理設定のグループの設定にスクリプトで設定を写す h4 ができた**（`server-managed-settings` の「Copy a setting into group configurations from a script」）。ベータの Claude Code Managed Settings API で、すべてのグループの設定とキャッチオールに設定を写せます。要る Admin API のキーは Primary Owner だけが作れ、API は保存した設定を置き換えるので、写す設定を含めた各設定の全体を 1 つずつ送ります。同じ節の、グループのモデルの制限の段落も、クラウドのセッションはキャッチオールの `availableModels` に従い、claude.ai は Anthropic がオフにするまで Cowork と統合された会話にもそれを当てる、という書き方になりました — [日本語](https://code.claude.com/docs/ja/server-managed-settings#copy-a-setting-into-group-configurations-from-a-script) / [English](https://code.claude.com/docs/en/server-managed-settings#copy-a-setting-into-group-configurations-from-a-script)
- **バックグラウンドのコマンドの様子見で使用量が増えることが載った**（`costs` の「Why usage climbs in a long session」）。一部のアカウントでは、ターミナルを離れている間に出力が止まったバックグラウンドのコマンドを Claude が確かめに行き、そのたびに全文脈を送るターンになります。止めるには `/tasks` からコマンドを止めます。メインの会話が始めたコマンドなら `Background command "<description>" is still running` と出て、何かメッセージを送ると、コマンドは走らせたまま様子見が終わります — [日本語](https://code.claude.com/docs/ja/costs#why-usage-climbs-in-a-long-session) / [English](https://code.claude.com/docs/en/costs#why-usage-climbs-in-a-long-session)
- Added: `/code-review` の REVIEW.md への対応。ローカルのレビューが、リポジトリの既定のブランチのルートの REVIEW.md に従うように
- Added: ワークフローの走っているエージェントの 1 つを、ほかを続けたまま Claude が止められる機能
- Gateway: Added: 利用者の支出の上限に達したときの 429 に `error.details.error_code: spend_limit_reached`
- Added: 遅い PowerShell のパーサーを再試行が始まる前に止め、2 つが同時に走らないようにする `CLAUDE_CODE_DISABLE_POWERSHELL_PARSER_OVERLAP=1`
- Added: ほかのセッションから保留したメッセージが答えのないまま期限切れになったときの通知
- セルフホストのランナー: Added: 新しい Claude Code のプロセスが再開したサブエージェントに、どのランナーでも、以前の push していないファイルの変更が失われているかもしれない、と 1 回だけ伝える通知
- Added: `claude plugin validate` に、プラグインやマーケットプレイス自身のファイルが名指すコマンドとサーバーの `Runs` の一覧
- Added: `/plugin` に、組み込みのプラグインをグループごとにわかりやすい名前で並べ、組織の設定がオンかオフに固定したものを示す Built-in のタブ
- Added: どの mod も自分の記録を `claude_code.plugin_event` として OpenTelemetry のコレクターへ送れる機能
- Added: `claude plugin validate --json` に、mod が登録する名前と、ほかの名前を登録しうる呼び出しの印
- Added: mods の `$.prompt.submit` の `consent` と `next.origin.isByPerson`。押したボタン・打ったコマンド・答えに応じて送ったプロンプトを、利用者が始めたターンとして数えます
- Added: mods の `$.prompt.submit` の `wait: false`。ターンの終わりを待たず、走っているターンの次の段階にプロンプトを入れます
- Added: mod がコマンドのスラッシュのメニューのラベルを描ける `CommandRow`
- Added: Claude Code が自分を再起動するとき（/tui のときなど）と、新しい理由 `unload` で mod のプラグインがオフかアンインストールされたときの、mods の `session.end`
- Added: `$.state.set` の `lasts: "transcript"`。mod の値が再開とフォークで戻り、rewind に従い、コンパクションの後も残ります
- Added: mod が名指す行の描画。ターミナルは行の名前で `ui.render` を起こし、どの mod も描かないところにはそのテキストを薄い 1 行で示します
- Added: mod が `$.session.append` で足す行の `name` と `data`。`$.session.messages({ name })` で読み戻せ、名前付きの行は中身がなくてもかまいません
- Added: ほかの mod が包む・スタイルを変える・置き換えるコンポーネントを mod が描ける `$.ui.render`
- Added: mods の `$.process` の `terminal` と `sandbox` のオプション
- Added: mods が応答の本文を届くそばから読む `$.http.stream`、`$.http.fetch` の `{ base64 }` の要求の本文、`$.http.fetch` の `timeoutMs`（最大 10 分）と `redirect: "manual"`
- Added: mod の `$.command.register`・`$.tool.register`・`$.agent.register` の戻り値の `dispose()`
- Added: ターミナルのセッションの mods が、プロジェクトのほかの保存したセッションを `$.session.messages({ id })` で読む機能
- Added: mods が、走っているセッションの最後のコンパクション以降の行を、それぞれのハンドル付きで読む `$.session.messages({ id })`
- Added: ツールのパーミッションのプロンプトの上に描いて説明できる `Ask` の描画の場所と、`AskUserQuestion` の描画の props の `tool_use_id`
- Added: mods がターンの間に会話を再開・クリア・分岐・巻き戻しできる `$.session.load`
- Added: `/resume`・`/clear`・`/branch`・`/rewind` の、mod が拒否できる `session.load` のイベント。`*` と `session.*` のフックもこれを受けます
- Added: mods の `session.state` のイベント（busy・waiting・idle）と `$.session.info()` の `state`。既存の `*` と `session.*` のフックもこれを受け始めます
- Added: mod の Button のホットキーに "/" や "?" のような記号の文字
- Added: mod の `ui.key` のイベント。ターミナルで、これを名指すフックは、プロンプト・ペイン・プロンプトの上で押されたキーを通すか取るか、編集や移動の操作に置き換えられます
- Added: mods のファイルの compare-and-set。`$.fs.stat` が `version` を返し、`$.fs.write` と `$.fs.remove` が `ifVersion` を受けます
- Added: mods の `$.fs.remove`・`$.fs.rename`・`$.fs.copy` と、`$.fs.write` でのバイトの書き込み
- Added: mod の `$.store` の compare-and-set。キーを版付きで読み、その版のままのときだけ `ifVersion` で `set` か `delete` します
- Added: mod が `$.tool.register` で登録するツールの特性（読み取り専用・同時実行して安全・破壊的・コードを実行する・検索のヒント・使う場面の 1 行・表示のタイトル）
- Added: mod の `tool.run` の答えの `content` と `isEnd`。ツールの呼び出しに対してテキストと画像のブロックを Claude に渡し、その後でターンを終えられます
- Added: mod が空のプロンプトの薄い例の行を決められる `Placeholder` の描画の場所と、「Try …」の例を消す `/plugin` の「Example prompts」のスイッチ
- Added: mod の `$.session.usage()` と `session.measure` の `promptCache`（プロンプトキャッシュが温まっているか、いつ切れるか、最後に外れた理由）
- Added: mods の `$.model.stream`（書かれるそばから少しずつ読むモデルの補完）
- Added: mod の `$.model.complete` の呼び出しの `schema` と `thinking`（JSON の返答と拡張思考）。結果は答えたモデルを名指すように
- Added: mods の `$.session.waitUntil`。`claude -p` と SDK の実行は、mod が登録した作業を終了時に最大 30 秒待ちます
- Added: mod 自身の `$` の呼び出しの `next.origin` に `pluginId` と、当てはまる場合は `isOfficial`。その origin を完全一致で比べる mod のテストは新しいフィールドが要ります
- Added: `plugin: "engine"` の下の、mods が読める読み取り専用の `$.state` の値（パーミッションのモードとルール、MCP サーバー、ターミナルのフォーカス）
- Added: `plugin: "engine"` の下の、mods が読める読み取り専用の `$.state` の値（読み込んだプラグイン）
- Added: `$.ui.toast` の `place`・`key`・`priority` のオプション。mod が通知のバーの 1 行を保つ・置き換える・消すことができます
- Added: mods の `$.ui.open` の `wait`。ペインが閉じると、`$.ui.close` に渡した `value` で呼び出しが解決します
- Added: mods が提供する名詞のストリーミングのメソッド。`async function*` で書き、既定値のない 2 つ目の引数に `{ signal }` が渡されます
- Added: mod の名詞のイベントの `next.origin` に `agentId` と `tool_use_id`。どのサブエージェントやツールの呼び出しが求めたかをフックが見分けられます
- Added: `/plugin` に、mod が提供する名詞を呼ぶ mods を挙げる `Used by` の行
- [VSCode] Added: パネルの新しい見た目を試す `claudeCode.newLook` の設定（再読み込みの後に効く）
- [VSCode] Added: フォールバックのモデルが答えたときの会話の中の注記
- [VSCode] Added: エディターが示せないファイルを Claude が上書きするときの、diff のタブとパーミッションのプロンプトの注記
- [VSCode] Added: パネルが示せない入力を MCP サーバーが求めたときの通知（これまでは黙って断っていた）
- [VSCode] Added: ほかのセッションから保留したメッセージの Deny・Deliver・Always deliver のボタン
- [VSCode] Added: Claude apps gateway がセッションを受け付けなくなったときのエラーの Sign in のリンク

**機能改善**

- Opus 4.8 の fast mode の終了と h3「Toggle fast mode while Claude is working」（`fast-mode`・`settings-reference`・`feature-availability`・`agent-view`・`prompt-caching`・`interactive-mode`。詳細はハイライト 3 参照）
- Dispatch の廃止（`platforms`・`remote-control`・`mobile`・`glossary`。詳細はハイライト 4 参照）
- mods のリファレンスの外れた節へのリンクの付け替え（`plugins/mods/api`・`plugins/mods/create`・`plugins/mods/events`・`plugins/mods/gallery`・`plugins/mods/interface`・`plugins/mods/overview`・`plugins/mods/test`・`plugins/mods/troubleshoot`・`plugins/mods/admin`・`terminal-config`・`env-vars`。詳細はハイライト 5 参照）
- **クラウドのセッションのコンパクションの説明が変わった**（`claude-code-on-the-web` の「Manage context」・`model-config` の「Default auto-compact thresholds」・`cloud-environments`）。Claude Haiku 4.5・Claude Sonnet 4.5・Claude Opus 4.5 とそれ以前のモデル、extended context の Sonnet 4.6 と Opus 4.6 では、クラウドのセッションはコンパクションの前に文脈の上限に達しうる、ほかのモデルでは auto-compact のウィンドウが埋まる前に自動でコンパクションする、になりました。早めにコンパクションするには、どのモデルでも環境変数で `CLAUDE_CODE_AUTO_COMPACT_WINDOW` を `150000` のように小さくします。クラウドのセッションが `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` を自分で設定する、という説明と `/autocompact` の案内は外れ、`model-config` の一覧の項目は「クラウドのセッションは、ほとんどのモデルでこれらのしきい値より前にコンパクションする」になっています — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#manage-context) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#manage-context)
- **フックの `if` でパターンを書けるツールが明記された**（`hooks-guide` の「Filter by tool name and arguments with the `if` field」・`hooks`・`tools-reference`）。`Bash`・`PowerShell`・`Monitor` はコマンド、`Read`・`Edit`・`Write`・`NotebookEdit` はファイルのパス（`Edit` と `Write` の両方には `"Edit(*.ts)"` と `"Write(*.ts)"` の 2 つのハンドラー）、`Grep`・`Glob` は呼び出しの `pattern` の引数に当たり、ほかのツールは名前だけを書いてスクリプトで入力を調べる、という一覧です。プロンプトのフックの `"ok": true` は「操作がこのフックを通る（パーミッションのプロンプトはそのまま）」という書き方になり、`tools-reference` のパーミッションのルールの一覧からフックの `if` が外れて、こちらの一覧へのリンクに替わりました — [日本語](https://code.claude.com/docs/ja/hooks-guide#filter-by-tool-name-and-arguments-with-the-if-field) / [English](https://code.claude.com/docs/en/hooks-guide#filter-by-tool-name-and-arguments-with-the-if-field)
- **クラウドのスケジュールタスクのリサーチプレビューの範囲が書き直された**（`routines`）。この文書が扱う Claude Code のクラウドのスケジュールタスクは Enterprise のプランでもリサーチプレビューで、Chat and Cowork unified をオンにした Enterprise のプランでは、claude.ai のチャットと Claude Cowork のクラウドのスケジュールタスクは一般提供です。Team と Enterprise では、どちらの種類にも **Organization settings > Capabilities > Remote sessions** の 1 つのトグルがオンである必要があり、一般提供のものだけを許すことはできません — [日本語](https://code.claude.com/docs/ja/routines) / [English](https://code.claude.com/docs/en/routines)
- **インストールのディレクトリの権限の確かめ方が変わった**（`troubleshoot-install` の「Check directory permissions」）。Bash か Zsh で `~/.claude/downloads`・`~/.local/bin`・`~/.local/share/claude`・`~/.local/state/claude`・`~/.cache/claude` の 5 つを `mkdir -p` で作って書き込めるかを調べ、書けないものがあるかインストールのエラーがその中のパスを名指すなら、`~/.local/bin` と親のディレクトリは `chown -h`、インストールのディレクトリは中身ごと `chown -R` で所有者を自分にしてから、インストールのコマンドをもう一度実行します — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#check-directory-permissions) / [English](https://code.claude.com/docs/en/troubleshoot-install#check-directory-permissions)
- **エラーの対処が書き直された**（`errors`）。「Temp directory refused or cannot be created」は、`is not a directory` ならエラーが名指すシンボリックリンクを消し、`owned by uid` なら `CLAUDE_CODE_TMPDIR` を自分のディレクトリにする、と分けて書かれました。「MCP permission prompt tool not found」は、`claude mcp list` の代わりに `--output-format stream-json --verbose` を付けて `claude -p` を走らせ直し、`"subtype":"init"` の行の `mcp_servers` にサーバーが `connected` と出るかを確かめる、になっています。自動の再試行と「The response above may be incomplete」の、応答が終わった後の失敗の説明も、サーバーのエラー・切れた接続・止まったストリームと明記されました — [日本語](https://code.claude.com/docs/ja/errors#mcp-permission-prompt-tool-not-found) / [English](https://code.claude.com/docs/en/errors#mcp-permission-prompt-tool-not-found)
- **Remote Control の在席のファイルの効く範囲が明記された**（`remote-control` の「Mobile push notifications」・`env-vars`）。`CLAUDE_CLIENT_PRESENCE_FILE` は、server モードの外で、パーミッションのプロンプトと質問のモバイルのプッシュを、ファイルがある間飛ばすもの、になりました。`CLAUDE_CODE_DISABLE_NOTIFICATION_PRESENCE_CHECK` の説明も短くなっています。Fable の使用クレジットの同意プロンプトの項目からは、接続したデバイスでも答えられる、という文と v2.1.323 の条件が外れました — [日本語](https://code.claude.com/docs/ja/remote-control#mobile-push-notifications) / [English](https://code.claude.com/docs/en/remote-control#mobile-push-notifications)
- **サードパーティの配置でのモデルの固定に Claude Models on Google Cloud が加わった**（`model-config` の「Pin models for third-party deployments」。2 回載るページの 2 か所とも）。対象に Claude Models on Google Cloud (Anthropic managed) が加わり、Sonnet 4.5 から移るよう求める警告の対象も、Agent Platform と Microsoft Foundry に Claude Platform on AWS と Claude Models on Google Cloud が加わりました（これらでの引退日は 2026年11月30日）。どの版でも設定から Sonnet 4.5 を外す項目が先になり、`ANTHROPIC_DEFAULT_SONNET_MODEL` も対象に挙がっています — [日本語](https://code.claude.com/docs/ja/model-config#pin-models-for-third-party-deployments) / [English](https://code.claude.com/docs/en/model-config#pin-models-for-third-party-deployments)
- **ZDR の対象外にアーティファクトの Claude Docs と Claude Sheets が明記された**（`zero-data-retention`）。チャットと Cowork のアーティファクトには Claude Docs と Claude Sheets が含まれ、ZDR で無効になる機能の表の Artifacts の行にも両方が入って、Claude Docs の行は 1 つにまとまりました — [日本語](https://code.claude.com/docs/ja/zero-data-retention#what-zdr-does-not-cover) / [English](https://code.claude.com/docs/en/zero-data-retention#what-zdr-does-not-cover)
- **`disableSideloadFlags` が制限しないものが明記された**（`plugins/org` の「Control matrix」）。ローカルの Agent SDK のアプリケーションが `setMcpServers()` のメソッドで加えるサーバーは制限しない、という書き方になりました — [日本語](https://code.claude.com/docs/ja/plugins/org#control-matrix) / [English](https://code.claude.com/docs/en/plugins/org#control-matrix)
- **不正な `.lsp.json` は `claude plugin validate` を通る、と書き直された**（`plugins/components` の「LSP servers」）。確かめるにはプラグインを読み込んで `/plugin` の **Errors** タブを開き、不正な項目があると `Invalid LSP server config for ".lsp.json"` と出てファイルが飛ばされます — [日本語](https://code.claude.com/docs/ja/plugins/components#lsp-servers) / [English](https://code.claude.com/docs/en/plugins/components#lsp-servers)
- **そのほかのページの補足**: `code-review-local` の「Change or build on the review」は、`code-review` という名前のスキルを書くと `/code-review` を置き換える、になり、別名 `/review` はバンドルのレビューを走らせ続ける、という句が外れました。`goal` と `sessions` では、再開したゴールの turn の数とタイマーが戻る、になり、トークンの支出の基準と、達成や解除したゴールは戻さない、という記述が外れました。`headless` の「Follow subagent messages」の最初の `user` のメッセージは、fork 以外のフォアグラウンドのサブエージェントのもの、になりました。`code-mode` の出力の伏せ方は、`images`・`documents`・`imagePagesFailed` を `[]` にした写しをフックが走るたびに返す、になりました。`fullscreen` には、シェルで `CLAUDE_CODE_NO_FLICKER` を設定していても `/tui default` でクラシックの描画に切り替えられる、が加わりました。`agent-sdk/typescript` の `startup_failure_reason` は、変数を設定しないときは標準エラーと終了コードで起動の失敗を確かめる、という書き方になりました。`tools-reference` の `ShareOnboardingGuide` のパーミッションの欄は「Yes」から「No」になり、指定子を取らないツールの説明は、すべての使用に当てるには括弧なしの名前を書く、という書き方になりました。`settings-example` のフックのコマンドは `"\"${CLAUDE_PROJECT_DIR}\"/.claude/hooks/block-rm.sh"` のようにパスを引用符で囲む形に、`scheduled-tasks` と `claude-code-on-the-web` の失われたループは、同じ `/loop` のコマンドを走らせ直す、になりました
- Changed: SDK のセッションが、ホストがいなくなりサブエージェントも走っていなければ、バックグラウンドのコマンド・モニター・ウェイクアップを終えるように。`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` で無効にでき、stream-json に `keep_alive` の行が加わります
- Changed: `--allowedTools` と `--tools` に、いくつかの値に分けて渡した一部の一覧で起動を止めるように。`--allowedTools "Read,Edit,Write"` のように 1 つの値にまとめます
- Changed: コンパクションの後に、アップロードしたファイル・ダウンロード・保存したツールの結果を付け直さないように。Claude は要るときに読み直せます
- Changed: Code Mode を、OpenTelemetry のトレースがオンのセッションでも使えるように。そのコードが行う各ツールの呼び出しに専用のスパンが付きます
- Changed: Team と Enterprise のプランの `/team-onboarding` が、チームへの共有を claude.ai のログインのセッションでだけ提案するように
- Changed: You should know のプラグインで、以前のセッションの話題が別の言葉でまた出ることがあるように（まったく同じものの繰り返しは引き続き省く）
- セルフホストのランナー: Changed: 一部の Linux のホストで時間の上限を過ぎた `SessionEnd` のフックが、自分の始めたバックグラウンドのプログラムも終えるように。時間内に終えるか、セッションの後のフックを使います
- macOS: Changed: Claude の `find` と `grep`、Desktop アプリの Code タブの Grep と Glob が、上の階層から探すときに `~/Library/Containers` と `~/Library/Group Containers` を飛ばすように
- Changed: WSL の `claude mcp add-from-claude-desktop` が、Windows のパスに見える値や未設定の変数を使うサーバーを飛ばして名指し、どの設定ファイルから取り込むかを言うように
- Changed: タブの busy の状態に従うようになったターミナルの進行のバー、`/radio`、スピナーのヒント、タブのタイトルの busy の印を、`/plugin` でオフにできる組み込みのプラグインに
- Changed: `/stickers`・`/radio`・同梱のスピナーのヒントと言葉・例のプロンプト・タブのタイトルの印が、それぞれの組み込みのプラグインが走っていることを要するように。`spinnerTipsOverride` のヒントと `spinnerVerbs` は引き続き出ます
- Changed: 組み込みのプラグインがオフか走っていないコマンドのメッセージが、`/plugin` の一覧と同じ名前でプラグインを名指すように
- Changed: `/compact` が出力するものが、`compaction` の door で `session.append` に届くように。door `command` で `/compact` の出力に合わせていた mods は動かなくなります
- Changed: `prompt.attachment` のフックについて、再開のときは、新しい mod がそれをフックするか `$.ui.invalidate('prompt.attachment')` が呼ばれない限り、添付の書き換えや省略を尋ね直さずに再利用するように
- Changed: スピナーとターンの終わりの言葉を、`/plugin` でオフにできる組み込みの mod に
- Changed: 組み込みの verbs の mod が `-p`・SDK・Desktop・IDE の拡張機能でも走るように。オフにすると VS Code から書き出した会話にも効きます
- Changed: コマンドの答えが、それを書いたプラグインだけを名指すように
- [VSCode] Changed: Cloud のセッションの一覧が、テレポートしたばかりのセッションを、ローカルの写しがある間は隠し続けるように
- [VSCode] Changed: `vscode://anthropic.claude-code/open` のリンクが 5,000 文字を超えるプロンプトを拒むように
- [VSCode] Changed: 出力のログが、起動の後の Claude Code のデバッグの行をログのレベルが Debug のときだけ示すように
- Improved: とても大きな git のリポジトリで、Bash のコマンドが Bash の編集の diff を待つ時間。すぐの成功がないまま 8 回失敗すると、そのセッションではそこで試すのをやめます
- Improved: macOS が `sandbox_apply: Operation not permitted` で Claude Code のサンドボックスの起動を拒んだときのエラーが、ありそうな原因（別のサンドボックス）を名指すように
- Improved: ターミナルのセッション、mod を読み込むセッション、最近のセッションの多いマシンの `/usage` でのメモリーの使用量
- Improved: スクリーンリーダーのモードと構文の色付けがオフのときの、とても長い diff の表示（数秒固まり、多くのメモリーを使うことがあった）
- Windows: Improved: 遅いマシンで PowerShell のコマンドが走るまでの待ちと、Git Bash でのほとんどのコマンドのフックの起動の速さ
- Improved: 多くのフックを設定した長いセッションで、ツールの呼び出し中の入力の反応
- Windows: Improved: 画像の貼り付けの速さ
- Improved: バックグラウンドのセッションの起動の失敗。macOS と Linux では `daemon.log` がエラーの冒頭を示し、macOS でフォルダーを拒まれたときはプライバシーとセキュリティを案内します
- Improved: 多くのファイルを書く Bash のコマンドのパーミッションを確かめている間（auto モードを含む）、遅いディスクでのキー・Esc・Ctrl+C の反応の速さ
- Improved: ファイルの diff の計算の速さ（とくに大きな書き直し）
- Improved: API が画像を大きさで拒んで挙げたときの回復。その画像だけを外し、後のターンでも外したままにします
- Windows: Improved: git のプラグインのマーケットプレイスの追加と更新が、ダウンロードしたばかりのファイルをほかのプログラムが使っているときに再試行するように
- Improved: Artifact のツールのアセットのアップロードの上限を 20 MiB から 32 MiB に
- Improved: Amazon Bedrock の「model identifier is invalid」のエラー。`eu.` のようなリージョンの接頭辞を確かめられないときに、そう言って直し方を示すように
- Improved: `claude plugin validate` が、mod の `$.command.register`・`$.tool.register`・`$.agent.register` の呼び出しで綴る名前を挙げるように
- Improved: `/diff` が、尋ねるボタンがファイルを添付しないときにそう言うように
- Improved: mods を読み込んだときの速さ。マッチャーが合わないフックが、関係のない呼び出し・行・要求を遅くしなくなりました
- Improved: mods を読み込んだときの打鍵の速さ。マッチャーが合わない `prompt.edit` か `prompt.autocomplete` のフックが、関係のないキーを遅くしなくなりました
- Improved: 起動時と `claude plugin validate` での mods の読み込みの速さ
- Improved: `claude plugin validate` とエディターでの、`tool.call` のマッチャーが多い mods の型検査の速さ
- Improved: `claude plugin validate` が、`ui.key` のフックがプロンプトの欄の Enter を取りうる mods を挙げるように
- Improved: mods の `$.session.authorize()` で、保存した claude.ai のサインインのハンドルが、サインインの更新の後も使えるように
- Improved: `ui.offer` で、mod が「Your issue has been closed」の通知も断れるように
- [VSCode] Improved: 多くのスキルとコマンドを入れたときの、Slash commands の絞り込みでの打鍵の速さ
- [VSCode] Improved: 多くのプラグインがあるときの、Manage plugins を開く・探す速さ
- [VSCode] Improved: プラグインが描き直す間の長い会話の性能
- [VSCode] Improved: 数式を含む長い会話をコピーする速さ
- [VSCode] Improved: パネル全体のスクリーンリーダーの対応。パーミッションのカード・セッションの一覧・添付・プラグイン・エージェントのマップ・ダイアログ・メニューに名前・見出し・読み上げが付きました
- [VSCode] Improved: Cloud のタブからセッションを開くこと。Remote Control のセッションにラベルが付き、開けないときは理由を言い、失敗したときは claude.ai へのリンクを出します
- [VSCode] Improved: 遅いシェルのプロファイルが最近のチャットを止めていた場合の、最初のチャットを開くまでの時間。プロファイルは、Claude を開かなくてもウィンドウの起動時に走ります
- [VSCode] Improved: 速さとメモリーの使用量。git のリポジトリで開き直したセッションが早く答え、いくつかのチャットを開いても打鍵と選択が滑らかで、閉じた diff は解放されます
- [VSCode] Improved: コンパクションの多いとても長いセッションを戻すときのメモリーの使用量（拡張機能のホストがメモリーを使い切ることがあった）

**バグ修正**

- macOS と Linux の `claude -p` で、読み手が遅れると、成功した実行のパイプの出力の終わりが失われる問題を修正。最大 30 秒待ち、読まれていないものがあれば警告します
- `git status` がとても遅いか止まると、最初のプロンプト・サブエージェント・`-p` が最大 10 分待つ問題を修正。Claude は 30 秒後に続けます
- トークン数の要求に答えがないと、大きなファイルの読み取り・大きな MCP の結果・`@` メンション・`/context` が 10 分以上止まる問題を修正
- GET のストリームを出さない HTTP の MCP サーバーへのツールの呼び出しが、サーバーかプロキシが答えなしに応答のストリームを閉じた後、最大 5 分止まる問題を修正
- ビルドなどのコマンドがリポジトリで多くのファイルを作っては消す間、Linux でメモリーがギガバイト単位で増え、CPU が 100% のままになる問題を修正
- `--model default` かブロックされた `--model sonnet` がアカウントにないモデルに解決されていたとき、`/background` かウェイクの後にバックグラウンドのセッションがモデルのエラーで失敗する問題を修正
- 起動中に終わるか黙ったままのプラグインの言語サーバーでターンが止まる問題を修正。終わればその呼び出しはすぐ失敗し、黙ったサーバーへの呼び出しは既定で 60 秒であきらめます
- クラウドと headless のセッションで、標準入力を読む `!` のコマンドが 10 分止まる問題を修正
- コード 2 ですぐ終わり続ける `asyncRewake` のフックが、終わりのないループで Claude を起こす問題を修正。ウェイクは連続 8 回で止まります（`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` で変えられる）
- `sandbox.failIfUnavailable` を設定してサンドボックスが起動できないとき、フルスクリーンのモードの Claude Code がメッセージなしに終わり、バックグラウンドのセッションが理由を示さない問題を修正
- リモートのセッションが Stop の後にバックグラウンドの通知を待たせたまま再起動すると、止めた返答がまた走ることがあり、再起動中に止めたメッセージを Claude が見ない問題を修正
- `gh api` で開いたプルリクエストが、コマンドが複数行・パスを引用符で囲んだ・`--input` を使った場合に、プルリクエストの数とセッションのリンクから漏れる問題を修正
- モデルのフォールバックの後、サブエージェントがメインの会話の effort の度合いをフックとシェルのコマンドに報告する問題を修正
- サブエージェント自身の MCP サーバーが、同じ名前の別の MCP サーバーのツールの説明を受け取る問題を修正
- サーバーが HTTP 400 の証明書のページで答えるとき、更新したか新しく加えた mTLS のクライアント証明書がモデルの要求に届かない問題を修正。証明書のエラーは何を確かめるかを言います
- `/model` と SDK のモデルの切り替えが、API の最初の「overloaded」の答えで失敗する問題を修正。モデルの確認は最大 2.5 秒再試行します
- 保存したプロンプトも返答もないセッションで、`CLAUDE_CODE_RESUME_INTERRUPTED_TURN` が誰も頼んでいない要求を Claude に送る問題を修正
- 時間の上限・取り消し・終了で止めた `awsAuthRefresh` か `gcpAuthRefresh` のログインが、完了したサインインとして扱われることがある問題を修正
- 編集が失敗して後で戻したとき、なかったファイルを `/rewind` が消す問題を修正
- Code タブのセッションが、再起動の後に、移って出たはずの worktree に戻る問題を修正
- zip ファイルから読み込んだプラグインの SessionEnd のフックが、終了時に「Plugin directory does not exist」で失敗する問題を修正
- ツールの実行中に Esc を押すと、待たせたメッセージが中断したツールの結果なしに送られる問題を修正
- 2 つのセッションが同時にダウンロードすると、プラグインのマーケットプレイスの追加と更新が失敗し、マーケットプレイスが消えるか不完全なまま残る問題を修正
- WSL と Windows で、クリップボードが答えないとプロンプトが「Pasting…」のまま Enter を受け付けない問題を修正
- Windows: 見張っていたフォルダーが消された後、アイドルのセッションが CPU のコアを 1 つ使い切る問題を修正
- Windows: 一部のネットワークと仮想のドライブのルートでツールの呼び出しが拒まれる問題を修正
- Claude Desktop の読み取り専用のサイドチャット（WSL のセッションなど）が言語の設定を無視する問題を修正
- Remote Control: イベントのストリームが新しい資格情報を拒み続けるときの高い CPU の使用と、走っているセッションが再接続した後、別のデバイスからの Stop が 2 回効く問題を修正
- 長いセッションで、フルスクリーンのモードの外のターミナルのスクロールバックから行が消え、Windows か動きを減らす設定では高いパーミッションのプロンプトの上の行が消える問題を修正
- Claude Desktop の Code タブのサブエージェントに、アプリが拒むタスクの一覧とまとめのツールが出される問題を修正
- Claude がコマンドでフォルダーを移った後、デスクトップアプリの Code タブの @ メンションが違うファイルを添付するか何も添付しない問題を修正
- デスクトップアプリの Code タブの plan モードで、Rewind の後に計画が消える問題を修正
- 同じフォルダーの見張る複数のファイルが起動時になかったとき、`FileChanged` のフックが 1 つのファイルでしか発火しない問題を修正
- 一覧のセッションがとても長いプロンプトで始まっていたとき、エージェントのビューでの打鍵が遅い問題を修正
- ファイルの見張りによる高い CPU の使用を修正（ファイルを見られないときのアイドルのセッションと、起動後に作られたフォルダーや忙しいフォルダーの中のないパスへの `FileChanged` のフック）
- スクリーンリーダーのモードで、エージェントのビューの音声入力が入力の行を描き直し続ける問題を修正
- `--plugin-dir` の mod のフォルダーにコードでも JSON でもないビルドのファイルが多いときの高い CPU の使用を修正
- `claude -p` のフック・MCP サーバー・言語サーバーが大きな出力や通知を休みなく出し続ける間、メモリーが際限なく増える問題を修正
- 読めないか書けないエージェントチームの受信箱で、書き込み中にメッセージが失われ、チームメイトがターンを終わりなく繰り返す問題を修正
- パッケージ版の Windows の Claude Desktop で、WSL の `claude mcp add-from-claude-desktop` がサーバーを見つけないか、古いものを見つける問題を修正
- 短い間隔でログを出すワークフローのスクリプトがギガバイト単位のメモリーを使う問題を修正
- OpenTelemetry の内容のログがオンの長いセッションで、とくにコレクターが遅いか落ちている間、メモリーがギガバイト単位で増える問題を修正
- セッションがアイドルか長いコマンドを走らせている間に言語サーバーが診断を出し直すと、メモリーが増え、次のターンで固まる問題を修正
- 何千もの IDE の診断のあるファイルを編集した後、Ctrl+O で記録を開くと固まり、メモリーを多く使う問題を修正
- CLI が少し止まったときや文字起こし中に Space を押したときに、音声入力が始まらない・プロンプトを送る・言葉が失われることがある問題を修正
- `!` のモードで、タップのモードと自動送信の音声入力が、文字起こしされた言葉をすぐシェルのコマンドとして走らせる問題を修正
- 狭いターミナルでモデルの引退の警告が切れる問題と、高いターミナルで Ctrl+O を繰り返した後にフルスクリーンの表示の上が空白のままになる問題を修正
- バックグラウンドで走っている間にターミナルか出力のパイプがなくなると、`claude remote-control` が落ち、コンピューターがオンラインと示されたままになる問題を修正
- `/compact` の後に、クラウドのセッションが最後の状態と 1 行の要約を失う問題を修正
- Windows の改行のルール・スキル・コマンド・エージェント・出力スタイルが、引用符のないコロンかグロブを含むとヘッダー（パスや名前）を無視する問題を修正（anthropics/claude-code#80890）
- 奇数バイトの UTF-16LE のファイルで、Edit が最後のバイトを黙って落とす問題を修正。Edit と NotebookEdit はそうしたファイルを拒みます（anthropics/claude-code#105747）
- mod の `session.compact` のフックが自動のコンパクションを置き換えた後、ターンが終わるまでスピナーが「Running SessionStart hooks…」のままになる問題を修正（anthropics/claude-code#106462）
- チームメイトが長いコマンドか MCP の呼び出しを走らせている間、その表示が空白になる問題を修正
- つながった多くのタスクを一度に消すと、消したタスクが戻る問題を修正
- カスタムのヘッダーのないサーバーで、バックグラウンドのサブエージェントがタスクを待っている間にセッションをバックグラウンドに移すと、リモートの MCP のツールが 2 回走る問題を修正
- 一部の「Always allow」のルールを設定ファイルに保存できなかったとき、デスクトップアプリとほかの SDK のホストに知らされない問題を修正
- Google Cloud の Agent Platform の Claude Desktop のセッションに資格情報がないとき、macOS がローカルネットワークのデバイスを探す許可を求める問題を修正。`GCE_METADATA_HOST` に名指したサーバーは引き続き使われます
- クラウドのセッションで、遅れたパーミッションの答えの後に読み取り専用の MCP のツールの呼び出しが飛ばされたとき、Claude がそのツールは何も返さなかったと報告する問題を修正
- とても大きな画像をいくつも同時に読むと、メモリーを多く使う問題を修正
- Claude の作業中に打ったプロンプトの多くが、送る前に Claude Code が終わると履歴から失われる問題を修正
- 走っているワークフローのエージェントにメッセージを送ると、ワークフローの外で 2 つ目の写しが始まる問題を修正
- Windows: `/desktop` と `claude --desktop` が、ウィンドウを示さずに Claude Desktop を起動することがある問題を修正
- SendMessage がエージェントチームについて Claude を誤らせる問題を修正。忙しいチームメイトやリードはターンの終わりにメッセージを読み、チームメイトのいないリードには `main` へ送る必要があります
- セッション間のメッセージで、一部のクラウドのセッションがオフラインの Remote Control のセッションとして挙がる問題を修正
- サービスが短く止まる間、クラウドか Remote Control のセッションに送った一部のメッセージが失敗する問題を修正。Claude Code は最大 1 分待って試し直します
- 一部のプロキシの裏で、ストリームした応答が展開のエラーで終わる問題を修正
- 一部のセキュリティのソフトウェアを動かしているマシンで、Windows で落ちる問題を修正
- Google Cloud の資格情報の実行ファイルがないか強制終了されると、Google Cloud の Agent Platform への要求が止まる問題を修正
- 新しいアーティファクトの質問に答えた後、Claude が使うデザインシステムなどをさらに尋ねる問題を修正
- 有効にしたプラグインが欠けていないのに、クラウドのセッションがプラグインのマーケットプレイスを取得できなかったと警告する問題を修正
- Read の拒否のルールを設定しているとき、Grep が多くのファイルに当たると固まる問題を修正
- 画像か PDF についてのゲートウェイの 400 のエラーが要求の全体を引用して返すと固まる問題を修正
- ローカル・SSH・WSL のセッションで、`/goal` の後にデスクトップアプリの Code タブがアイドルに見える問題を修正
- Claude がアイドルの間にバックグラウンドのコマンドかエージェントが終わったとき、Claude Desktop の Code タブが再読み込みまで通知を出さない問題を修正
- git の要約が、フラグの値や記号をマージしたブランチとして名指し、すでにマージかクローズ済みのプルリクエストをマージかクローズしたと報告する問題を修正
- Opus 4.8・Sonnet 5.5 とそれ以降のモデルで、プロンプトの提案・`/btw`・`/recap` のようなバックグラウンドの要求が advisor に相談することがある問題を修正
- Write・Edit・NotebookEdit がつながったフォルダーをマウントのパスで名指したとき、クラウドの Cowork のセッションが保存したファイルを報告する問題を修正
- Linux で、コマンドが消して作り直したフォルダーの変更が Bash の編集の diff から漏れる問題を修正
- クラウドのセッションを止めるよう言っていた `/autofix-pr` のメッセージを修正。アーカイブするよう言い、起動中の Esc では、始まってしまったかもしれないと言います
- 大きな git のリポジトリで、コマンドが多くのフォルダーを消す・移す・作ると、Linux でターミナルが固まる問題を修正
- 大きな git のリポジトリで、Linux のサンドボックスのコマンドの後の待ちが 2 倍になる問題を修正
- 新しいマシンの最初のセッションで、`/reload-plugins`・`plugin marketplace add`・ほとんどのバックグラウンドの更新が、プラグインの任意の依存を 1 つしか入れない問題を修正
- 2 つのスキルのフォルダーが同じ名前になると、プラグインのスキルの名前がセッションごとに違うスキルを走らせる問題を修正し、そのフォルダーを名指す `/plugin` の警告を加えました
- モードや設定を変えた後、モデルに送るツールの説明（Bash の auto モードの文言など）が古いままになる問題を修正。メインの会話のコンパクションと `/clear` で更新されます
- Code Mode で、コードが大きな MCP の結果やコマンドの出力を伴う呼び出しを多く行うと、走っている間と終わった後にメモリーを多く使う問題を修正
- バックグラウンドのコマンドがいくつかある状態での再起動の後、失敗したターンの後、Remote Control でスキルが始まるときに、アプリに内部のテキストが出る問題を修正
- `aws login` でサインインした Bedrock のセッションが、トークンの更新の後に `awsAuthRefresh` をまた走らせるか、セッションが切れたと報告する問題を修正
- セルフホストのランナー: セッションのトークンの更新の後、長く走るプロセスの `git fetch` と `git push` が失敗する問題を修正。ラッパーは、写しや単一のファイルのマウントではなく、トークンのファイルのフォルダーを見せる必要があります
- `/code-review` などの名前付きのサブエージェントが走った後、`@` だけではファイルの候補が隠れる問題を修正。サブエージェントの名前を補完するには最初の 1 文字を打ちます
- macOS のファイル名のような、分解したアクセント・かな・ハングルを含むテキストを、ctrl+r の履歴の検索が見落とす問題を修正
- 冗長な出力をオフにした後のように、多くの長いツールの結果が一度にたたまれると、フルスクリーンのモードで落ちる問題を修正
- いくつかのパネルを開いているとき、ctrl+x のタブの切り替えが画面のパネルではなく隠れたパネルに移る問題を修正
- セッションがほかのセッションかスクリプトからのメッセージを保留・解放・破棄するとき、`claude remote-control` のターミナルに何も出ない問題を修正
- SDK のホスト自身の ConfigChange のフックがその編集を許したとき、ホストの設定の保存が同じ設定ファイルの新しい編集を上書きする問題を修正
- 設定ファイルが Nix や home-manager の `/nix/store` のような、とても大きく忙しいフォルダーにリンクしていると、アイドルのセッションが CPU を多く使う問題を修正
- macOS と Linux で、起動のファイルで止まったシェルが Claude Code の終了の後も残り、CPU のコアを 1 つ使い続けることが多い問題を修正
- 終わったタスクに起こされたアイドルのバックグラウンドのセッションが引退せず、プロセスが何日も走り続ける問題を修正
- 何も変わっていないのに、`claude remote-control` が状態のブロック全体を毎秒ログファイルか systemd のジャーナルに書く問題を修正
- mod が長いテキストか別の `Code` のブロックの隣の行に `Code` のブロックを描くと、落ちるか固まる問題を修正
- mod が時間内（100 ms、プロンプトのテキストは 16 ms）に描いて答えるときのちらつきを修正（空白の行、スピナーやターンの要約、終わったツールの行が走っていると示される、色なしのプロンプトのテキスト）
- 前面に残る `$BROWSER` が、10 分後か Claude Code の終了時に閉じられる問題を修正
- 返答のコードフェンスの後にさらにブロックがあると、mod の `CodeBlock` の描画がスクロールバックに失われ、送ったプロンプトが隠れたままになる問題を修正
- mod の `$.agent.spawn` の `cwd` が無視される問題を修正。サブエージェントはそのフォルダーで走るか、理由とともに起動を拒まれます
- [VSCode] 「Resolve in Terminal」を修正。スクリーンリーダーの利用者には、キーボードをターミナルに置いてスクリーンリーダーのモードで Claude Code を開き、開いた通知が選択肢を覆わなくなりました
- [VSCode] ログアウトがまだ走っている間に「Sign in again」がサインインの画面を開き、新しいサインインが消えうる問題を修正
- [VSCode] ファイルがなくなったエージェントの記録が何も示さない問題と、エージェントが 1 つの返答でいくつも呼び出したときにツールの呼び出しと結果が失われる問題を修正
- [VSCode] パネルの最初の読み込み中にエディターを閉じると、パネルのスタイルが当たらないままになる問題を修正
- [VSCode] ダイアログの横のクリックで打ったテキストが落ちる問題、diff のダイアログの Find の欄かメニューでの Escape で全部が閉じる問題、ほとんどのダイアログの裏でペーストや打つ前の undo がメッセージの下書きを変える問題を修正
- [VSCode] `Bash(*)` のような手書きのパーミッションのルールを消すときの「rule not found」を修正
- [VSCode] Claude の起動の直後に開いた MCP サーバーのダイアログに claude.ai のコネクターがない問題と、遅い読み込みの後にエディターからキーボードを奪う問題を修正
- [VSCode] 自分・フック・プラグインが走る前に呼び出しを変えたとき、コマンドの行に何の印も出ない問題を修正
- [VSCode] 認証トークンのとき、Account & Usage が「Anthropic Console」と示す問題を修正
- [VSCode] Claude が計画を書いていないのに、計画のカードが「Accept this plan?」と尋ねる問題を修正
- [VSCode] セッションを rewind かフォークするとブックマークが失われる問題を修正
- [VSCode] リモートのウィンドウで、バックグラウンドのターミナルの `@terminal` のメンションが出力を送らない問題を修正
- [VSCode] ブラウザーを開いていないのに Claude in Chrome をオンにした後、ブラウザーのバナーが「Browser connected」と言う問題を修正
- [VSCode] ズーム・メニューを開く・No と答える・たたんだツールの呼び出しを開く、の後に、会話が動くか、メッセージの欄やパーミッションのプロンプトの裏で終わりの手前で止まる問題を修正
- [VSCode] 送信に失敗するとフィードバックの報告が失われる問題と、保存に失敗するとサンドボックスのパターンが消える問題を修正
- [VSCode] サインインの画面の起動のエラーが点滅し、2 回出て、サインインの後も残る問題を修正し、そのエラーをスクリーンリーダーに読み上げさせるように
- [VSCode] `/focus` が使えないと答える問題と、スラッシュのコマンドの一覧に内部のコマンドが出て `/usage-credits` が `/usage` より上に並ぶ問題を修正
- [VSCode] ウィンドウを再読み込みした後、保留中の編集の diff のタブがエラーのページのままになる問題を修正
- [VSCode] 型の違う入力のツールの呼び出しが、失敗の行の代わりに「Something went wrong」を示す問題と、エージェントのカードからパネルを落とす問題を修正
- [VSCode] プラグインのペインとポップアップを修正（状態の行が更新のたびに入れ替わる、押したコントロールが消えたペインの裏に新しいペインが開く、高いポップアップがタイトルを越えて開く）
- [VSCode] メッセージの欄を修正（マイクのボタンが Enter と Space を無視する、コマンドの引数のヒントが Tab の後に消える、空のファイルが知らせなしに省かれる）
- [VSCode] Linux の Orca のスクリーンリーダーが、1,000 文字を超える返答とエラーを読み上げない問題を修正
- [VSCode] エージェントのマップを修正（カードが以前の実行の報告を止めた理由として示す、生の JSON や生のタグを示す、開いている間に行が並び替わる）。サブエージェントの報告への Claude Code の注記も加えました
- [VSCode] VS Code で開いたクラウドのセッションが、以前の API のエラーを自分の返答として Claude に繰り返す問題を修正
- [VSCode] リモートのウィンドウで Claude のタブに戻った後、メッセージの欄がキーボードのフォーカスを取らない問題を修正
- [VSCode] 遅い接続でウィンドウを開いた後にサインアウトされる原因の 1 つを修正。ログインの更新に最大 25 秒をかけられます
- [VSCode] auto モードで、バックグラウンドのエージェントのメッセージが報告ではなく Claude 向けのテキストで始まる問題を修正
- [VSCode] エディターの応答に 10〜30 秒かかったとき、編集のパーミッションのプロンプトの Yes が diff のタブでの変更を落とす問題を修正
- [VSCode] ウィンドウを開いたままセッションが止まるか再起動したとき、間隔のない `/loop` が黙って終わる問題を修正。チャットがそう言い、始め直し方を示します
- [VSCode] 言語のないコードブロックから svn や diff -u のパッチをコピーすると最後の改行が落ち、git apply が拒む問題を修正
- [VSCode] Use Terminal の設定がすでにオンなのに、ターミナルへの切り替えを勧めるバナーが出る問題を修正
- [VSCode] `args` のフィールドが空のとき、Accept と Reject Proposed Changes のキーバインドが何もしない問題を修正
- [VSCode] チャットの行の誤った言葉を修正（Grep と Glob の数、止めた後の「Thinking...」、開き直したときの「No response requested.」、Windows での完全なパス、スラッシュのコマンドの出力の色のコード）
- [VSCode] settings.json の `model` が文字列でないとき、パネルが「Something went wrong」を示す問題を修正
- [VSCode] サーバーが約 1 分以内に接続か失敗したとき、MCP サーバーのダイアログが開き直すまで「Connecting…」のままになる問題を修正
- [VSCode] `/plugin` が Manage plugins を開かずに `/plugin-authoring` のスキルを走らせる問題を修正
- [VSCode] 狭いか低いパネルで Modes のメニューと auto モードのカードが切れる問題と、Claude の長い質問が最初の行を越えてスクロールした状態で開く問題を修正
- [VSCode] 正確な名前のファイルがあるのに、チャットのリンクが似た名前のファイルを開く問題と、CRLF の改行のファイルで複数行の編集のリンクがファイルの先頭で開く問題を修正
- [VSCode] ほとんどのチャットで、大きな編集のたびにチャットのパネルが約 5 秒固まる問題を修正。とても大きな diff は、行全体を変更として示すことがあります
- [VSCode] Claude がまだ起動中に続けて 2 つのモデルを選ぶと、最初のメッセージが最初のモデルで走る問題を修正
- [VSCode] VS Code のウィンドウが背面にある間に終わった返答に、未読の印が付かない問題を修正
- [VSCode] Claude Desktop かターミナルで始めたセッションが、ウィンドウを再読み込みするまでセッションの一覧にない問題を修正
- [VSCode] Restart Extensions の後に、チャットのタイトルが同じ Claude のタブが開き直らない問題を修正（次の更新から効く）
- [VSCode] パネルからサインインした後に Learn Claude Code のチェックリストがない問題、狭いサイドバーでそのポップアップが切れる問題、一部の段階がウィンドウの再読み込みの後にしかチェックされない問題を修正
- [VSCode] Option+Enter（Alt+Enter）が改行を加えずにメッセージを送る問題を修正
- [VSCode] テレポートしたセッションを修正（取り消したテレポートがブランチを出さない、チェックアウトか手での切り替えの後にブランチの通知が戻る、タイトルが失われる、ファイルのリンクがローカルのファイルを開かない）
- [VSCode] Claude in Chrome がつながらないか、そのインストールの通知に答えなかったとき、`@browser` を含むメッセージが失われる問題を修正
- [VSCode] プラグインのオプションを保存したとき、Manage plugins を閉じると再起動の通知が消える問題を修正
- [VSCode] GitHub Copilot Chat がオンで OpenTelemetry の書き出しがオフのとき、または拡張機能が変数を同じ値に設定するときに、新しいチャットで Claude Code が再起動して SessionStart のフックを走らせ直す問題を修正
- [VSCode] 新しく開いた一部のパネルが、パーミッションのプロンプトへの早いクリックを無視し、1 秒に 1 回しか更新しない問題を修正
- [VSCode] Claude の作業中に `/model` が何も言わずにモデルの選択を閉じる問題を修正
- [VSCode] 2 回目のクリックが何かを置き換えるか消す問題を修正（2 つ目のプラグインのアンインストール、MCP サーバーの無効化、コードの rewind か削除の確定、スタイルのファイルの置き換え）
- [VSCode] 返答中にモデルを切り替えた後、モデルのボタンが古いモデルを再び示す問題を修正
- [VSCode] 4 つ以上のカーソルで打った最後の文字かペーストが、提案された diff をすぐ保存すると失われる問題を修正
- [VSCode] チャットの Select All と Copy が何もコピーしない問題を修正
- [VSCode] Send か Stop のボタンをクリックした後、打った文字が失われるか、走っているターンが止まる問題を修正
- [VSCode] 音声入力のエラーが、打つか送った後もメッセージの欄の上に残り、スクリーンリーダーに読み上げられない問題を修正
- [VSCode] シェルの出力とツールのエラーが、ペルシア語・ウルドゥー語・ヒンディー語・ベンガル語・シンハラ語・クメール語・ラオ語などが字形や語の区切りに要る見えない文字を書き出してしまう問題を修正
- [VSCode] チャットの読み込み中に送ったプロンプトがチャットから消える問題を修正
- [VSCode] Claude の返答中にパネルを動かす、そのタブを新しいウィンドウに移す、Reload Webviews を走らせる、の後に、返答の一部がチャットから欠ける問題を修正

**その他**

- **説明の文が外れたり短くなったりしたページ**: `channels`（チャネルが段階的に提供されている、という文）、`claude-code-on-the-web`（クラウドのコンテナーの起動中にセットアップの段階のチェックリストを出し、打ったメッセージを待たせる、という段落と、自動修正が GitHub の活動を購読する仕組みの説明）、`plugins/code-intelligence`（クラウドのセッションに付いたターミナルでは推奨のダイアログが出ない、という項目）、`vs-code`（CLI との比較の表の「Tab completion」の行）、`managed-settings`（ユーザー・プロジェクト・ローカルの設定のファイルは厳密に検証される、という段落）、`memory`（取り込んだファイルを先に読む、という句）、`sub-agents`（すべてのフックのイベントに対応する、という文）、`debug-your-config`（`/hooks` の説明）、`model-config` と `settings`（起動時のヘッダーがモデルを設定したファイルを名指す、という記述）、`permission-modes`（v2.1.283 より前は Pro・Max・Ultra・Team のプランだけで auto モードが既定、という文）、`computer-use`（広い権限のアプリはブロックされない、という文）、`plugins/mods/overview` と `plugins/mods/interface`（mod はパーミッションのプロンプトを変えられない、パーミッションのプロンプトは描画の場所ではない、という文）、`plugins/mods/interface`（mod は自分でキーボードを読まない、という文）です
- **版の条件が外れたもの**: `output-styles` の Concise（v2.1.237）、`settings-reference` と `interactive-mode` のスペルチェック（v2.1.235）、`plugins/cli-reference` の名前だけでの更新（v2.1.246）、`plugins/marketplace-reference` の `metadata.pluginRoot`（v2.1.239、2 か所）、`env-vars` の `CLAUDE_CODE_FORCE_STRIKETHROUGH`（v2.1.186）と `VERTEX_REGION_CLAUDE_5_OPUS`・`VERTEX_REGION_CLAUDE_5_SONNET`・`VERTEX_REGION_CLAUDE_FABLE_5` の「Added in」です
- **言い回しの整理**: `permission-modes` の分類器の費用の注記、`permissions` の読み取り専用のコマンド（「これらの場合」から「このような場合」。2 回載るページの 2 か所とも）、`worktrees`、`settings` の「Fix a broken settings file」、`plugins/create-marketplace`・`plugins/manifest-reference`・`plugins/marketplace-reference` の検証のメッセージへの案内、`agent-sdk/secure-deployment` のプロキシ、`agent-sdk/typescript` の `AskUserQuestion`、`tools-reference` の Agent・`AskUserQuestion`・Grep、`env-vars` の `CLAUDE_CODE_OTEL_SHUTDOWN_TIMEOUT_MS` と `CLAUDE_CODE_PLUGIN_DIR_WATCH`、mods のページの再読み込みの説明（「保存するたび」から「コードが変わったとき」）です。`cloud-environments` の `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`（2 回載るページの 2 か所とも）と `terminal-config` の mod の `Image`（同）のリンク先も替わりました
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年11月30日 02:41:07 UTC から 2026年11月30日 22:55:22 UTC に替わったほか、`claude-projects`・`desktop`・`skills`・`plugins/mods/reference`・`server-managed-settings`・`permission-modes`・`model-config`・`fast-mode` の見出しの行が変わりました（7,014 行から 7,023 行）。どれも `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しは、2 回載るページの写しも数えて、加わった 39・外れた 29 で、差し引き 10 増えました（`plugins/mods/reference` で階層だけが変わった 5 つは、外れたものと加わったものの両方に数えています）。

**参考リンクについて**: 日本語版は、変わった 69 ページ（changelog を除く）の HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・リンク先など。base と head の `llms-full.txt` で数が違うものだけ）が英語版と同じだけあるかです。新しい見出しの id はすべて日本語版にもあり、`GSSAPIDelegateCredentials`・`kinit`・`denyInsteadOfPrompting`・`UPGRADE-NOTES.md`・`v2.1.302`・`Claude Code will automatically block this request`・`claude-code.d.ts`・`ButtonProps` などの数も英語版と一致しました。外れたもの（h4「Set up Dispatch」や `codebase-visualizer`、`platforms` の Dispatch の行のヘルプ記事へのリンクなど）は日本語版からも外れています。数が合わなかったのは `claude`・`hooks`・`no` のような一般の語と、1〜2 だけずれるリンク先（`/hooks`・`/permissions` など）だけなので、どの項目にも日本語版をリンクしています。`desktop` の新しい h5 は HTML の id がないため、親の h4 の id を使っています。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-29.md](./archives/latest/2026-11-29.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-29.md](./archives/latest-detail/2026-11-29.md)

<!--
base_commit: 0df2fb88fa674f9bdda31a4b90353087c7d70628
head_commit: 5e05645ee6c89c615926bb6e0f478b9be9d33b80
generated_at_full: 2026-12-01T15:09:40+09:00
-->
