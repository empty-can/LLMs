---
対象期間: 2026年12月01日 〜 2026年12月02日
作成日: 2026-12-02
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、クラウドのセッションから Claude Desktop を通じて自分の Mac か Linux のコンピューターのフォルダーを使う手順と、`/desktop` と `claude --desktop` の Linux への対応が中心です。Windows で長い Bash のコマンドを分割しない管理設定 `disableWindowsBashCommandSplit`、`allowManagedPermissionRulesOnly` からプラグインの `allowed-tools` を外す条件、サーバー管理設定のグループの構成を以前の版に戻す手順も載りました**。差分に現れたのは 125 ページ（changelog を含む）で、このうち `settings-reference`・`desktop`・`hooks` の 3 ページが 50 行以上変わった大幅更新です（`hooks` は大半が言い回しの改めです）。changelog には v2.1.335（125 項目）が加わりました。新規ページと新着情報のページはなく、`llms.txt` の変化は `approvals-github-rules` の説明文 1 行だけです。`llms-full.txt` の生の差分は追加 931・削除 520 で、総行数は 138,757 行から 139,168 行になりました。

主要なものを以下に挙げます。

1. クラウドのセッションから、Claude Desktop を開いたままの自分の Mac か Linux のコンピューターのフォルダーを使えるようになった（Pro・Max・Ultra、Claude Desktop v5.11492.5 以降）。Desktop の 2 つのトグルの設定と、接続すると変わることが載った
2. `/desktop` と `claude --desktop` が Linux（WSL の外のグラフィカルなデスクトップ）で使えるようになった（Claude Code v2.1.335 以降）。ARM64 の Windows は v2.1.334 以降と明記された
3. Windows で長い Bash のコマンドを Git Bash のコマンドラインで分割させない管理設定 `disableWindowsBashCommandSplit` が載った（v2.1.319 以降）。約 7,000 文字以上のコマンドが切れうることも書かれた
4. `allowManagedPermissionRulesOnly` のもとで、プラグインのスキルとコマンドの `allowed-tools` を例外にする出どころ（管理設定のマーケットプレイス・組織の claude.ai のマーケットプレイス・Anthropic・セッション限りのプラグイン）を述べる h2 が `plugins/org` にできた
5. サーバー管理設定のグループの構成とキャッチオールを、**Advanced** タブの版のメニューから以前の版に戻す手順が載った。秘密を外しても以前の版に残るのでローテーションする、という警告も加わった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**クラウドのセッションから自分のコンピューターのフォルダーを使えるようになった**](#1-クラウドのセッションから自分のコンピューターのフォルダーを使えるようになった):  
  `claude-code-on-the-web` に h3「Use a folder on your computer from a cloud session」と h4 が 2 つできました。クラウドのセッションが Claude Desktop を通じて自分の Mac か Linux のコンピューターに届き、クラウドのマシンにない Xcode のビルドなどを手元で走らせられます（Pro・Max・Ultra、Claude Desktop v5.11492.5 以降）
2. [**Linux のデスクトップからも CLI のセッションを Desktop に移せるようになった**](#2-linux-のデスクトップからも-cli-のセッションを-desktop-に移せるようになった):  
  `desktop` の「Coming from the CLI?」が、`/desktop` は macOS・Windows・WSL の外の Linux で動く、という書き方になりました。Linux は Claude Code v2.1.335 以降とグラフィカルなデスクトップが要り、Docker・SSH・バックグラウンドのセッションでは使えません。ARM64 の Windows は v2.1.334 以降です
3. [**Windows で長い Bash のコマンドを分割しない管理設定が載った**](#3-windows-で長い-bash-のコマンドを分割しない管理設定が載った):  
  `settings-reference` に h3「`disableWindowsBashCommandSplit`」ができました。エンドポイントのセキュリティのツールがプロセスのコマンドラインの文字列を照合するなら `true` にします（管理設定のみ、v2.1.319 以降）。分割しないと約 7,000 文字以上のコマンドが切れうる、とあります
4. [**プラグインの allowed-tools を管理のみのルールから外す条件が載った**](#4-プラグインの-allowed-tools-を管理のみのルールから外す条件が載った):  
  `plugins/org` に h2「Exempt plugin `allowed-tools` frontmatter from managed-only rules」ができました。v2.1.284 以降、`allowManagedPermissionRulesOnly` はマーケットプレイスと claude.ai から来たプラグインの `allowed-tools` にも当たり、例外になるのは 4 種類の出どころだけです
5. [**サーバー管理設定のグループの構成を以前の版に戻せるようになった**](#5-サーバー管理設定のグループの構成を以前の版に戻せるようになった):  
  `server-managed-settings` の「Give groups different settings」の下に h4「Restore an earlier version of a group configuration」ができました。**Advanced** タブの版のメニューで版を選び **Restore this version** を押すと、その設定が最新の版として保存されます
<!-- light:highlight-list:end -->

## 1. クラウドのセッションから自分のコンピューターのフォルダーを使えるようになった

**`claude-code-on-the-web` の「Work with sessions」の下に h3「Use a folder on your computer from a cloud session」ができました。** 自分の Mac か Linux のコンピューターをクラウドのセッションにつなぐと、Claude はそのコンピューターにしかないツールとファイルを使えます。例として、クラウドのマシンには Xcode がないが、Claude は自分の Mac で Xcode のビルドを走らせ、結果を読んでクラウドで作業を続けられる、とあります。セッションはクラウドで走り、Claude Desktop を通じて自分のコンピューターに届くので、アプリを開いたままにしておく必要があります。

- **条件**: つなげるのは Pro・Max・Ultra のプランで、プロジェクト（`claude-projects`）の外で自分で始めたセッションです。Claude Desktop v5.11492.5 以降が要ります。セッションを自分のコンピューターで走らせてほかのデバイスから使うなら、代わりに Remote Control を使うよう述べています
- **h4「Set up Claude Desktop」**: Claude Desktop の **Settings > Code**（または **Settings > Claude Code**）の **Remote Control** のグループで、**Let your phone and claude.ai start sessions here** をオンにし、**Let cloud sessions run commands here in auto mode** をオンにして **Allow** を選び（auto モードの外でもこのトグルが要る）、作業させたいフォルダーが **Folders** の一覧になければ **Add folder** で加えます
- **h4「Connect a session to your computer」**: 新しいクラウドのセッションで「Run the Xcode build on my Mac」のように頼みます。セッションのリポジトリを信頼するかを尋ねられたら一覧を確かめて承認し、Claude が自分のコンピューターのフォルダーを使う許可を求めたら **Allow** を選びます。その前に知っておくこととして、次の 3 点を挙げています
  - **使うファイル**: そのフォルダーのファイルで、セッションのクラウド側のリポジトリの写しとは別物です。フォルダーがセッションが push できる GitHub のリポジトリの写しなら、クラウドの変更を push してフォルダーに pull するよう Claude に頼みます
  - **届く範囲**: コマンドはフォルダーで始まりますが、フォルダーの外のファイルにも届きます。auto モードでは尋ねずにコマンドを走らせてファイルを編集し、plan モードでも尋ねずにコマンドを走らせられます。制限するには自分のコンピューターの `~/.claude/settings.json` に拒否のルールを加え、シェルのコマンドにサンドボックスをオンにします
  - **共有とサインイン**: セッションは共有できず、信頼済みのデバイスでしか開けないので、まだ信頼していないブラウザーや Desktop アプリではサインインし直しを求められます。どちらの制限も、切断した後もそのセッションに残ります
- **切断**: claude.ai か Desktop で、セッションの上部のコンピューターのラベルを選び **Disconnect** を押します

`desktop` の「Run long-running tasks in the cloud」にもこの節への案内が加わりました。changelog の v2.1.335 にはこれにあたる項目はありません。

- [クラウドで Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-code-on-the-web#use-a-folder-on-your-computer-from-a-cloud-session)
- [Use Claude Code in the cloud - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-code-on-the-web#use-a-folder-on-your-computer-from-a-cloud-session)

## 2. Linux のデスクトップからも CLI のセッションを Desktop に移せるようになった

**`desktop` の「Coming from the CLI?」が書き直されました。** これまでは、`/desktop` は macOS と x64 の Windows で Claude のサブスクリプションでサインインしているときに使える、でした。今回は、Claude のサブスクリプションでサインインしていれば macOS・Windows・WSL の外の Linux で動く、とし、次の制限を並べています。

- **ARM64 の Windows**: Claude Code v2.1.334 以降が要ります
- **Linux**: Claude Code v2.1.335 以降とグラフィカルなデスクトップが要ります。Linux では Docker の中・SSH の上・バックグラウンドのセッション（`agent-view`）では使えません
- **API キーとクラウドのプロバイダー**: API キーの認証や、Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry では使えません（これまでどおり）

`claude --desktop` は v2.1.285 以降が要り、`/desktop` と同じ要件を持つ、と整理されました。`--resume` に渡すのはセッションの ID で、セッションの名前と transcript のパスは使えない、とあります。これまでの「Claude Desktop が入っていなければダウンロードのリンクを出して終わる」という文は外れています。

ほかのページも合わせて改められました。`commands` の `/desktop`、`cli-reference` の `--desktop`、`overview` の案内は、プラットフォームを並べる代わりに「`/desktop` の要件」へのリンクになりました。`commands` の注記からも「`/desktop` は macOS と x64 の Windows でだけ出る」という例が外れています。`agent-view` には Linux のバックグラウンドのセッションでは `/desktop` を使えない、と加わり、`errors` の「Couldn't open Claude Desktop」は、失敗したコマンドの完全な出力を読む手順が macOS か Windows の場合の話になりました。

changelog の v2.1.335 にも「Linux: Added `/desktop` and `claude --desktop` on Linux desktops」があります。

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#coming-from-the-cli)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#coming-from-the-cli)

## 3. Windows で長い Bash のコマンドを分割しない管理設定が載った

**`settings-reference` の「Enterprise and managed settings」に h3「`disableWindowsBashCommandSplit`」ができました。** Windows で、Claude Code が長い Bash のコマンドを Git Bash のコマンドラインの複数の引数に分割するのを止める設定です。エンドポイントのセキュリティのツールがプロセスのコマンドラインの文字列を照合するなら `true` にします。分割したコマンドでは、2 つの引数にまたがる文字列などをツールが見逃しうるためです。Claude Code v2.1.319 以降が要ります。設定の索引の表にも行が加わりました。

- **スコープ・型・既定**: 管理設定のみで、Boolean、既定は `false` です。`true` では長いコマンドを 1 つの引数として渡し、そこで切れることがあります。`false` では分割を止めず、Claude Code が分割した長いコマンドは Git Bash が走らせる前につなぎ直します
- **切れる目安**: 分割しないと、約 7,000 文字以上の Bash のコマンドや、引用符の多い短めのコマンドが切れることがあります
- **切れたときの症状**: たいてい Bash ツールの出力に `unexpected EOF while looking for matching` のような構文エラーが出て失敗します。長いコマンドが構文エラーで失敗したら、開発者から Claude に短いコマンドに分けるよう頼んでもらいます

changelog の v2.1.335 には、この設定の追加（「Pro と Max では、`true` にするとコマンドラインを照合するツールのために Bash のコマンドを 1 つの引数に保つ。長いものは失敗しうる（v2.1.319 以降）」）のほか、Git Bash に届く長い Bash のコマンドが切れる問題の修正（丸ごと届くか、メッセージ付きで拒まれる。Pro と Max のプラン）もあります。ページの側にはプランの限定は書かれていません。

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#disablewindowsbashcommandsplit)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#disablewindowsbashcommandsplit)

## 4. プラグインの allowed-tools を管理のみのルールから外す条件が載った

**`plugins/org` に h2「Exempt plugin `allowed-tools` frontmatter from managed-only rules」ができました（HTML の id は `#exempt-plugins-from-managed-only-rules`）。** `allowManagedPermissionRulesOnly` をオンにすると、プラグインのスキルとコマンドが `allowed-tools` で事前に許可したツールにも、開発者にパーミッションのプロンプトが出ることがあります。自分のマーケットプレイスのプラグインでこのフィールドを例外にするには、そのマーケットプレイスを管理設定の `extraKnownMarketplaces` で宣言します。Claude Code v2.1.284 以降では、次の出どころを除くすべてのプラグインのこのフィールドに設定が当たります。

- **管理設定のマーケットプレイス**: `extraKnownMarketplaces` で宣言したもの、または `hostPattern`・`pathPattern` 以外の `strictKnownMarketplaces` の項目に一致したもの。埋め込みのホストが親の設定として渡す項目は数えません
- **組織の claude.ai のマーケットプレイス**: 組織が足したものか、claude.ai が自分でホストする既定のマーケットプレイスです。開発者がその組織にサインインしていれば、`extraKnownMarketplaces` の項目の有無を問わず数えます。メンバーが自分でアップロードしたマーケットプレイスは数えません
- **Anthropic**: 組み込みのプラグインと、Anthropic の GitHub の組織から `ref` も `path` もなしに登録した公式のマーケットプレイスです。クラウドのセッションでは、claude.ai が公式と印を付けた同期のプラグインも数えます
- **セッション限りのプラグイン**: `--plugin-dir` で読み込んだものなどです（Claude Desktop と `anthropic-skills` の場合は除く）。このフラグを塞ぐには `disableSideloadFlags` をオンにします

`/status` が自分のマーケットプレイスのスキルを無視したと示すときは、項目が種類ごとの条件を満たすかを確かめます。`strictKnownMarketplaces` の `github` の項目なら `path` がマーケットプレイスを足したときのパスと一致するか（どちらも省くか）、`settings` のソースでインラインに定義したマーケットプレイスなら `command` のプラグインの項目を省き、`npm` のプラグインの項目には `registry` と、版・URL・`npm:` の別名を含まない素の `package` の名前（`@example/formatter` など）を書きます。

あわせて、`plugins/org` の「Control matrix」に `allowManagedPermissionRulesOnly` の行（スキルとコマンドの `allowed-tools` を無視する。プラグインの読み込みは止めない）ができ、`settings-reference` の `allowManagedPermissionRulesOnly` の対象の一覧に「マーケットプレイスからインストールしたか claude.ai から同期したプラグイン（例外の出どころを除く。v2.1.284 以降）」が加わりました。`skills` の「When only managed permission rules apply」は、v2.1.282 以降が要るのはプロジェクトと個人のスキルの場合、と限られています。

- [組織向けの Claude Code プラグインを管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/org#exempt-plugins-from-managed-only-rules)
- [Manage Claude Code plugins for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/org#exempt-plugins-from-managed-only-rules)

## 5. サーバー管理設定のグループの構成を以前の版に戻せるようになった

**`server-managed-settings` の「Give groups different settings」の下に h4「Restore an earlier version of a group configuration」ができました。** グループの構成かキャッチオールの以前の版を見る・戻すには、その版のメニューを使います。

1. **構成を開く**: **Organization settings > Claude Code > Managed settings** で構成を開き、**Advanced** タブを選びます
2. **版を選ぶ**: `settings.json` の横の版のメニューで、保存した時刻と保存した人から版を選び、その設定を読みます。組織を離れた人は **Unknown organization member** と出ます
3. **版を戻す**: **Restore this version** を押すと、その設定が最新の版として保存されます。その構成を受け取るメンバーには約 1 時間以内に届きます（次の起動で効くキーを除く）

グループが組織全体の構成を使っていたころの設定は、組織全体の構成のページ（必要ならその版のメニューの古い版）から写してグループの構成に貼ります。組織全体のページで **Restore this version** を押すと組織全体の構成が変わる、と注意しています。グループの構成とキャッチオールは消した後には戻せないので、先に設定を写しておきます。

「Security considerations」には、サーバー管理の構成から秘密を外しても以前の版に残るので、ローテーションもする、という警告が加わりました。ほかに、`forceRemoteSettingsRefresh` を設定する場所は「管理のソース」から「エンドポイント管理のソース」「エンドポイント管理設定」と限る書き方になり、キャッシュした値が新しいセッションの最初の取得より前に効く、という説明は短くなっています。

- [サーバー管理設定を構成する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/server-managed-settings#restore-an-earlier-version-of-a-group-configuration)
- [Configure server-managed settings - Claude Code Docs (English)](https://code.claude.com/docs/en/server-managed-settings#restore-an-earlier-version-of-a-group-configuration)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のままで、`llms-full.txt` の `Source:` の行も 225 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**All settings**](#1-all-settings) ([日本語](https://code.claude.com/docs/ja/settings-reference#permissions-disablebypasspermissionsmode) / [English](https://code.claude.com/docs/en/settings-reference#permissions-disablebypasspermissionsmode)):  
  88 行（追加 56・削除 32）が変わりました。`disableWindowsBashCommandSplit` の h3（ハイライト 3）のほか、`permissions.disableBypassPermissionsMode` を設定しているときの `--dangerously-skip-permissions` が「拒む」から「無視して別のモードで開く」になり、`attribution` と `allowedMcpServers` の説明も改められました
- [**Desktop application**](#2-desktop-application) ([日本語](https://code.claude.com/docs/ja/desktop#browse-external-sites) / [English](https://code.claude.com/docs/en/desktop#browse-external-sites)):  
  83 行（追加 51・削除 32）が変わりました。`/desktop` の要件（ハイライト 2）のほか、Browser のペインのサイトの承認に **Allow for this session** が加わり、Environment のカードで `CLAUDE.md` と自動メモリーを見て編集できるようになりました
- [**Hooks reference**](#3-hooks-reference) ([日本語](https://code.claude.com/docs/ja/hooks#pretooluse-input) / [English](https://code.claude.com/docs/en/hooks#pretooluse-input)):  
  51 行（追加 25・削除 26）が変わりました。大半は言い回しの改めで、内容の変化は Bash の変更ファイルの一覧の `createdFiles`・`deletedFiles`（v2.1.335 以降）と、SessionStart のフックを待つ間のプロンプトの扱いなどです
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。2 回載るページ（`model-config`・`permissions`・`cloud-environments`・`terminal-config`・`plugins/install`）は写しごとに数えています。今回はページの並びの変化も、内容がそのまま移ったページもありません。大幅更新の 3 ページに次いで多いのは `errors` と `skills` の 47 行（`errors` は追加 27・削除 20、`skills` は追加 31・削除 16）、`agent-teams` の 38 行、`claude-code-on-the-web` の 37 行で、どれも 50 行に届きません。changelog（追加 141）は軽微な更新でまとめます。

## 1. All settings

**`settings-reference` は 88 行（追加 56・削除 32）が変わり、`llms-full.txt` の中のページは 6,253 行から 6,277 行になりました。** 見出しは h3「`disableWindowsBashCommandSplit`」が 1 つ加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **`disableWindowsBashCommandSplit`**: 索引の表の行と h3（詳細はハイライト 3 参照）
- **`permissions.disableBypassPermissionsMode`**: これまでは、設定していると Claude Code は `--dangerously-skip-permissions` のフラグを拒む、でした。今回は、そのフラグで始めたセッションは `permissions.defaultMode` の設定のモードなど別のパーミッションのモードで開く、になり、セッションごとの上書きの項目も「拒む」から「無視する」に替わっています
- **`allowManagedPermissionRulesOnly`**: 対象の一覧にマーケットプレイスと claude.ai から来たプラグインが加わりました（詳細はハイライト 4 参照）
- **`attribution`**: `false` は「すべてのアトリビューションを隠す」から「Claude Code が加えるコミットのトレーラー・プルリクエストの文・セッションのリンクの 3 つをオフにする」という書き方になり、`attribution.pr` の空文字列も「その文を隠す」になりました。`includeCoAuthoredBy` からは `attribution` が置き換えるという案内の文が外れています
- **MCP**: `allowedMcpServers` に、ブロックしないサーバーは managed-mcp の「Servers that skip the allowlist check」を見る、と加わり、既定は「未設定ですべて許可」から「未設定で、`deniedMcpServers` とほかの MCP の制限がブロックするサーバーを決める」になりました。`disableClaudeAiConnectors` の `true` は「取得も接続もしない」から「オフにする」に、`disableSideloadFlags` のクラウドのセッションの例外には、v2.1.301 以降はセルフホストのランナーのリポジトリのツールも残る、と加わりました
- **サンドボックス**: `sandbox.filesystem.allowManagedReadPathsOnly` の索引の説明が「管理設定の `allowRead` だけを尊重する」になり、`sandbox.filesystem.disabled` からは、ネットワークの出口は `allowedDomains` に限られたままで、書くものより接続先を制御するときに使う、という文が外れました（例の説明も、GitHub と npm を「事前に許可する」になっています）
- **そのほか**: `autoCompactWindow` に、ターミナルのセッションでは `/config` の **Auto-compact window** の行でも今のモデルの窓を選べ、`modelSettings` に保存される（v2.1.334 以降）、と加わりました。`availableModelsMatch` の `"exact"` では、ファミリーの別名もそのファミリーのモデルを名指す別の項目があれば全体を許可しない、となりました。`disableSkillShellExecution` の対象に「同期した」スキルが加わり、`strictKnownMarketplaces` の `url` のソースからは `headers` が外れて、認証は `extraKnownMarketplaces` のマーケットプレイスの `source` に `headers` を置く、になっています。`managedSourcesBehavior` の `"merge"` の表は「そのほかのキー」の行が「そのほかの文字列・数値・Boolean」になりました。`viewMode` の focus がフルスクリーンを要するのはターミナルでの話、`worktree.sparsePaths` は言い回しの改めです

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#permissions-disablebypasspermissionsmode)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#permissions-disablebypasspermissionsmode)

## 2. Desktop application

**`desktop` は 83 行（追加 51・削除 32）が変わり、`llms-full.txt` の中のページは 2,889 行から 2,908 行になりました。** 見出しの増減はありません。`llms.txt` の説明文は変わっていません。

- **`/desktop` の要件**: 「Coming from the CLI?」の書き直し（詳細はハイライト 2 参照）
- **サイトの承認（「Browse external sites」）**: Auto と Bypass permissions の外で承認していない外部のサイトを使う前に出るカードの選択肢が、**Allow once**（Browser のペインのタブで開いている・開こうとしているページを、タブを読み込み直すか別のページを読み込むまで承認）、**Allow for this session**（このセッションでそのサイトを最大 24 時間承認。アプリを終了するかセッションをアーカイブすると早く終わる）、**Always allow**（そのデバイスに保存し、Settings で取り消せる）のうち最大 2 つと **Deny** になりました
- **Instructions と Memory（「See session details」）**: ローカルのセッションでパネルの **Environment** のカードに **Instructions** と **Memory** が出ていれば、フォルダーの `CLAUDE.md` と自動メモリーを見て編集できます（Pro・Max・Ultra・Team・Enterprise と Claude Desktop v18.19841.0 以降）。**Instructions** が空なら **Draft for me** でフォルダーのファイルから Claude に案を出させられます
- **提案されたタスク（「Start a task that Claude suggests」）**: 現在のレイアウトのローカル・SSH・クラウドのセッションで、**Start session**（別のセッションで走らせる。先に **Options** で環境・モデル・worktree・パーミッションを変えられる）、**Start all**（複数のタスクをそれぞれのセッションで）、**Do it here**（このセッションにメッセージとして送る）の 3 つで始めます。これまでクラウドのセッションは以前のレイアウトと同じ **Suggested task** のカードでした
- **アーカイブと worktree**: 「Keep uncommitted changes when a session is archived」に、`.env` のような Git が無視するファイルは変更に数えられず Desktop が worktree を消しうるので、アーカイブの前に worktree の外へ写す、と加わりました。前置きも「未コミットの変更がある worktree のセッション」から「worktree のあるセッション」になっています
- **パーミッションのモード**: Accept edits は、クラウドのセッションの外では読み取り専用でないほかのコマンドの前に尋ねる、となり、クラウドのセッションでは Accept edits でもほとんどのクラウドのセッションでほとんどのシェルのコマンドとファイルの編集を尋ねずに行える、になりました（これまでは「Accept edits は `default` にあたり、クラウドのセッションはファイルの編集を事前承認する」）。CLI との比較の表では、Team と Enterprise でも Bypass permissions が出ることがあり、出さないには管理設定で `permissions.disableBypassPermissionsMode` を `"disable"` にする、という書き方になりました
- **そのほか**: 管理設定の `model` を上書きにしていると、モデルが **Default** のローカルのスケジュールタスクは予定の実行と **Run now** で `model` の値で始まる（使えないモデルか Claude Desktop v5.9827.0 より前なら組織の既定）、と加わりました。CLI のフラグの対応表に `--agent`（新しいローカルのセッションで `@` からユーザーレベルのサブエージェントを選ぶ）の行ができています。ネットワークの許可の一覧からは `a-api.anthropic.com` と `a-cdn.anthropic.com` が外れました。プレビューの後の自動の確かめの説明が短くなり、コンピューターの使用の例は Browser のペインか Claude in Chrome のどちらかを使う、コネクターの管理は **Customize** か **Plugins** の **Connectors** タブ、`forceLoginOrgUUID` を Claude Code の管理設定だけに置いた場合の書き方の改め、などです

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#browse-external-sites)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#browse-external-sites)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#see-session-details)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#see-session-details)

## 3. Hooks reference

**`hooks` は 51 行（追加 25・削除 26）が変わり、`llms-full.txt` の中のページは 4,451 行から 4,450 行になりました。** 見出しの増減はありません。`llms.txt` の説明文は変わっていません。変わった行の大半は「Expect … 」を「… fires」にするなどの言い回しの改めで、内容の変化は次のとおりです。

- **`createdFiles` と `deletedFiles`**: Bash のコマンドが変えたファイルの一覧（h5「Bash」）に、`changedFiles` のうち作成か削除と分かったパスを示すフィールドが加わりました。空なら付かず、Claude Code v2.1.335 以降が要ります
- **SessionStart**: これまでは、対話のセッションの開始・起動時の再開・`/clear` では SessionStart のフックはバックグラウンドで走り、すぐに打てる、セッション内の `/resume` では切り替えがフックを待つ、などの説明でした。今回は、ターミナルのセッションを始めるか `/clear` を実行した後、同期の SessionStart のフックが終わってからプロンプトを送る（`Esc` で入力欄に戻せる）、プラグインがセッションの開始後に読み込みを終えると、そのプラグインのフックのコンテキストなしでプロンプトが Claude に届くことがある、と短くなりました。静的なコンテキストには CLAUDE.md を使う、毎回走るので速く保つ、という文も外れています
- **PostToolUse の出力の置き換え**: 組み込みのツールの出力の形に合わない値は、無視されて元の出力が使われる、から、Claude がツールの返したものを受け取ることがある、になりました。MCP のツールには文字列か `[{"type": "text", "text": "[redacted]"}]` のような内容のブロックの配列を返す、と加わり、スキーマを確かめずに通す、という文は外れています
- **そのほか**: PreToolUse の `additionalContext` から「`permissionDecision` が `"defer"` のときは無視」が外れました。SubagentStop は、サブエージェントを走らせ続けるには `decision: "block"` と `reason` か `additionalContext` を返す、親のセッションにコンテキストを足すのは「フォアグラウンドの」サブエージェントが返った後の `Agent` ツールの PostToolUse、になりました。`slash_command` の `systemMessage` は、Claude が値と失敗の数を読んで次のプロンプトを待たずに返答する、になっています。TaskCreated と TaskCompleted の例の `task_id` は `"task-001"` から `"1"` に、MCP ツールのフックからは「テキストの出力はコマンドのフックの stdout と同じに扱う」が外れました

changelog の v2.1.335 には、ターンが中断されたときに発火し、人・別のセッション・システムのどれが止めたかを示す `Interrupt` のフックのイベントの追加がありますが、このページにはまだ載っていません。

- [Hooks リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#pretooluse-input)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#pretooluse-input)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）です。`llms.txt` は `approvals-github-rules` の説明文の「what can merge with no person」が「what can merge without human review」になった 1 行だけです（440 行・URL 220 のまま）。対象期間の取り込みは `a1dc6b0` の 1 回です。`llms-full.txt` で差分に現れたのは **125 ページ**（changelog を含む。2 回載るページの写しを数えると 129）で、大幅更新の 3 ページ（合計で追加 132・削除 90）と changelog（追加 141）を除く **121 ページ**（写しを数えると 125）の変化は合計で追加 658・削除 430 です（全体で追加 931・削除 520 になり、生の差分と一致します）。2 回載るページの `cloud-environments`・`model-config`・`permissions`・`terminal-config` は、2 つの写しが同じように変わりました。以下は、これらのページの変更と、changelog に加わった **v2.1.335（2026年12月03日、125 項目。Added 16・Changed 26・Improvements 7・Bug fixes 76）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- クラウドのセッションから自分のコンピューターのフォルダーを使う（詳細はハイライト 1 参照）
- `/desktop` と `claude --desktop` の Linux への対応（`commands`・`cli-reference`・`overview`・`agent-view`。詳細はハイライト 2 参照）
- Windows の `disableWindowsBashCommandSplit`（詳細はハイライト 3 参照）
- プラグインの `allowed-tools` の例外の出どころ（`settings-reference`・`skills`。詳細はハイライト 4 参照）
- サーバー管理設定の以前の版への復元（詳細はハイライト 5 参照）
- **フルスクリーンで会話の横にファイルを表示できるようになった**（`fullscreen` の「View a file beside the conversation」）。Claude の返答の下線付きのファイルのパスか、ツールの呼び出しのファイルのリンクをクリックすると、作業ディレクトリーのファイルを会話の横に表示します。git のリポジトリと、VS Code の統合ターミナル以外の 110 桁以上の幅のターミナルが要り、Claude Code v2.1.335 以降が要ります。macOS の Ghostty と Warp では `Cmd` を押しながらファイルのパスをクリックすると、会話の横に示せるときはそこで開きます。これまでの、Ghostty と Warp ではプレーンなクリックでリンクが開く、修飾キーなしのクリックではリンクを開かない、という説明は外れました — [日本語](https://code.claude.com/docs/ja/fullscreen#view-a-file-beside-the-conversation) / [English](https://code.claude.com/docs/en/fullscreen#view-a-file-beside-the-conversation)
- **`claude -p` と Agent SDK のセッションのコンパクションの h3 ができた**（`headless` の「Change when a session compacts」）。auto-compact の窓を設定していなければ、これらのセッションは Anthropic がモデルごとに調整する `auto` を使い、外すには設定で auto-compact の窓を設定する、とあります — [日本語](https://code.claude.com/docs/ja/headless#change-when-a-session-compacts) / [English](https://code.claude.com/docs/en/headless#change-when-a-session-compacts)
- **`claude plugin list --json` に 2 つのフィールドが加わった**（`plugins/cli-reference` の「plugin list」）。各 `plugin:<plugin-name>:<server-name>` のサーバーの名前の `<plugin-name>` の部分を示す `mcpServerNamespace`（`mcpServers` と一緒に出る）と、組織が必須にした同期のプラグインで `true` になる `requiredByOrganization` で、どちらも v2.1.335 以降が要ります — [日本語](https://code.claude.com/docs/ja/plugins/cli-reference#plugin-list) / [English](https://code.claude.com/docs/en/plugins/cli-reference#plugin-list)
- **`/access` のコマンドが載った**（`commands`・`feature-availability`・`env-vars`）。Cyber Verification Program など、自分のアカウントが入っている検証プログラムの読み取り専用の一覧を開きます。Claude のサブスクリプションと Claude Code v2.1.334 以降が要り（changelog では v2.1.335 の Added）、Claude のサブスクリプションが要る機能の一覧と、機能フラグの取得がオフだと使えないものの一覧にも加わりました — [日本語](https://code.claude.com/docs/ja/commands#all-commands) / [English](https://code.claude.com/docs/en/commands#all-commands)
- **`/claude-api harness-audit` が載った**（`skills` の「Work on Claude API projects」・`commands`）。古いモデル向けに書いたエージェントのハーネスのコード（ループの上限・サブエージェント・コンテキストの管理など）に印を付け、直しを diff で示します（v2.1.335 以降）。`commands` の `/claude-api` からは、コードが `anthropic` か `@anthropic-ai/sdk` を取り込むと自動で有効になる、という文が外れています — [日本語](https://code.claude.com/docs/ja/skills#work-on-claude-api-projects) / [English](https://code.claude.com/docs/en/skills#work-on-claude-api-projects)
- **VS Code の拡張機能に 2 つの項目が加わった**（`vs-code`）。どのエディターのグループにも Claude のタブがないとき、セッションの一覧から開くタブを今のグループに置く `openSessionsInActiveGroup`（既定は `false`、v2.1.335 以降）と、サインインの画面にあれば **Anthropic Console (no API key)** で API キーを作らずに Console のアカウントを使える、という案内（v2.1.324 以降）です — [日本語](https://code.claude.com/docs/ja/vs-code#extension-settings) / [English](https://code.claude.com/docs/en/vs-code#extension-settings)
- **Enterprise Admin Console の「Allow local MCP servers」が載った**（`managed-mcp`）。パターンの表の「No restrictions」に、Enterprise Admin Console を使うなら **Allow local MCP servers** のスイッチをオンのままにする、と加わり、利用者に見える制限の表には、スイッチがオフで v2.1.335 以降の `claude mcp list` を実行したときの `Your organization blocks MCP servers that run on this computer unless your admin allows them.` の行ができました。`managed-mcp.json` で読み込めるサーバーには、v2.1.301 以降のセルフホストのランナーの `claude-code-remote` サーバー（リポジトリのツールだけ）も加わっています — [日本語](https://code.claude.com/docs/ja/managed-mcp#choose-a-pattern) / [English](https://code.claude.com/docs/en/managed-mcp#choose-a-pattern)
- **セルフホストのランナーで Bitbucket Cloud を SSH で clone する手順が載った**（`self-hosted-environments-deploy`・`self-hosted-environments-reference`）。ランナーを v2.1.335 以降に更新し、`--git-ssh-rewrite ssh.bitbucket.org` を加え（`--git-ssh-rewrite bitbucket.org` は外す）、`ssh.bitbucket.org` のポート 22 への出口とホストキーを許可し、SSH の設定の `Host bitbucket.org` のブロックを `Host ssh.bitbucket.org` に写します。すでに `ssh.bitbucket.org` か `altssh.bitbucket.org` だけを渡しているなら、ランナーを更新してフラグはそのままにします — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#rewrite-git-urls-for-private-networks) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#rewrite-git-urls-for-private-networks)
- **セルフホストのランナーのリポジトリのツールが残ることが明記された**（`self-hosted-environments-configuration` の「Turn off built-in session tools」）。`managed-mcp.json`・`disableSideloadFlags`・`allowedMcpServers` で `claude-code-remote` サーバーを塞いでも、新しいセッションは `add_repo`・`check_repo_access`・`list_repos`・`register_repo_root` などのリポジトリのツールを読み込み、外すにはこの節の拒否のルールを加える、という注記ができました（v2.1.301 以降） — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-configuration#turn-off-built-in-session-tools) / [English](https://code.claude.com/docs/en/self-hosted-environments-configuration#turn-off-built-in-session-tools)
- **Code Mode でコードからのファイルの検索を確かめる h4 ができた**（`code-mode` の「Check file searches from code」・`tools-reference`）。`Bash` のルールかフックでファイルの検索を確かめているなら、コードは既定で `Bash` を使わずに `Grep` と `Glob` で検索できるので、それらにも同じ種類の確かめを加えます。フックなら `Grep|Glob` のマッチャー、ツール全体なら `ask` か `deny` のルール、パスなら `Read(./secrets/**)` のような `Read` の拒否のルールです。`tools-reference` の「Glob tool behavior」には h3 が 2 つ（「Glob patterns and results」「Glob permission and input checks」）でき、Code Mode でこの節を見るよう加わりました — [日本語](https://code.claude.com/docs/ja/code-mode#check-file-searches-from-code) / [English](https://code.claude.com/docs/en/code-mode#check-file-searches-from-code)
- **スキルの `paths` が一致しないときの h3 ができた**（`skills` の「Skill paths don't match」・`large-codebases`）。パターンは主な作業ディレクトリーからの相対で、Agent ツールかワークフローのサブエージェントがファイルを扱うとき、Git のリポジトリの外のとき、主なディレクトリーの外の追加のディレクトリーや入れ子のリポジトリ・worktree に `cd` したときは Claude の現在のディレクトリーで確かめます。`/add-dir` で加えた兄弟の worktree なら Claude にそこへ `cd` するよう頼みます。サンドボックスがオンの間（オフにしても再起動するまで）は、サブディレクトリーの入れ子のスキルを読み込まない、という注記もできました。フロントマターの `paths` と `shell`（Git Bash のない Windows では既定が `powershell`）の説明も短くなっています — [日本語](https://code.claude.com/docs/ja/skills#skill-paths-dont-match) / [English](https://code.claude.com/docs/en/skills#skill-paths-dont-match)
- **エージェントチームの残った tmux のセッションを終える手順が書き直された**（`agent-teams` の「Orphaned tmux sessions」）。リーダーを tmux の中で始めたなら自分の tmux のウィンドウでチームメイトのペインを閉じ、外で始めたならペインは別の tmux のサーバーの `claude-swarm` という名前のセッションにあります。そのソケット（`claude-swarm-` とリーダーのプロセス ID）を探し、`ps -p <lead-pid>` でリーダーが終わったことを確かめてから `tmux -L claude-swarm-<lead-pid> kill-session -t claude-swarm` を実行します。チームの設定のディレクトリーを消すのは「リーダーのセッションが正常に終わったとき」と限られました — [日本語](https://code.claude.com/docs/ja/agent-teams#orphaned-tmux-sessions) / [English](https://code.claude.com/docs/en/agent-teams#orphaned-tmux-sessions)
- **開発者が変えられる管理のキーの表ができた**（`managed-settings` の「What a developer can change」・`settings`）。`model`・`fallbackModel`・`permissions.defaultMode`・`effortLevel`・`autoCompactWindow` の 5 つについて、開発者が変える方法（`--model` や `/effort` など）と、選択を限るためにデプロイするキー（`deniedModels`、`availableModels` と `enforceAvailableModels`、`maxEffortLevel`、管理の `env` の値など）を並べます。ほかのキーは設定の参照の「Per-session overrides」の行を見る、とあります。`settings` の優先順位の説明もこの節へのリンクに短くなりました — [日本語](https://code.claude.com/docs/ja/managed-settings#what-a-developer-can-change) / [English](https://code.claude.com/docs/en/managed-settings#what-a-developer-can-change)
- **エラーの索引に行が加わった**（`errors` の「Find your error」・`troubleshoot-install`）。`Claude Code can't use your Claude subscription, usually because a payment is past due`（メッセージの直し方に従う）と、`Subagent spawn denied by a plugin` / `Workflow agent spawn denied by a plugin`（mod のオンとオフ）の行です。`troubleshoot-install` にも、`claude update` か `claude install` の `did not return a version` で、`curl -s https://downloads.claude.ai/claude-code-releases/latest` の出力が版の番号でなければ `downloads.claude.ai` をネットワークのフィルターかプロキシで許可する、という行ができました — [日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)
- **`CLAUDE_CODE_WEBFETCH_SILENCE_MS` が載った**（`env-vars`）。WebFetch がデータの届かないまま待つ時間の上限で、超えると `No data for 30s` のようなメッセージで失敗します。`0` でこの上限をオフにし、`0` か `60000` を超える値でも 60 秒データがなければ時間切れになりえます（v2.1.333 以降） — [日本語](https://code.claude.com/docs/ja/env-vars#variables) / [English](https://code.claude.com/docs/en/env-vars#variables)
- **mod の `ui.key` のフックの時間の上限が載った**（`plugins/mods/reference` の「Limits」）。1 回のキーの押下に対する `ui.key` のフックの実行時間の合計（mod の API の呼び出しを含む）は 50 ミリ秒で、`ui.key` のイベントは v2.1.333 以降が要ります — [日本語](https://code.claude.com/docs/ja/plugins/mods/reference#limits) / [English](https://code.claude.com/docs/en/plugins/mods/reference#limits)
- Added: `claude mcp add --web` で、ターミナルからリモートの MCP サーバーを claude.ai のコネクターとして足せる（有料のプラン） — [日本語](https://code.claude.com/docs/ja/mcp#add-a-connector-from-your-terminal) / [English](https://code.claude.com/docs/en/mcp#add-a-connector-from-your-terminal)
- Added: `/model`・`/effort`・`/mcp`・`/advisor`・`/tui`・`/color` の引数の Tab 補完。これらと `/plugin`・`/config` のメニューでは、矢印で行を選ばない限り Enter で打ったものが走ります
- Added: クリックして表示。VS Code の外のフルスクリーンで、git のリポジトリかつ 110 桁以上の幅のウィンドウなら、返答かツールの行のファイルのパスをクリックすると、名指した行でファイルをチャットの横に表示します（上の `fullscreen` の項目を参照）
- Added: クラウドのセッションが、リポジトリの `.claude/skills` にあるプラグインと mod を読み込むこと。`../` でプラグインのフォルダーの外に出るフックはそこで失敗し、シェルのコマンドを塞ぐことがあります
- Added: SSH の上か画面のない Linux で、`/login` から組織のゲートウェイへのサインインを ID プロバイダーを通じて仕上げる方法
- Linux: Added: Linux のデスクトップでの `/desktop` と `claude --desktop`（詳細はハイライト 2 参照）
- Added: 古いモデル向けに書いたエージェントのハーネスのコード（ループの上限・サブエージェント・コンテキストの管理・注入したリマインダー・セッションの開始のコード）を探し、直しを diff で示す `/claude-api harness-audit`（上の `skills` の項目を参照）
- Added: mod が `session.start` のフックの中で `on()` を呼べること。取得か MCP の呼び出しの結果に応じてフックを登録できます
- Added: mod の `session.stop` のイベントの `source` と `via`。誰が Stop を送り、どう届いたかを示します
- Added: 組織が必須にしたプラグインを示す、`claude plugin list --json` の `requiredByOrganization`（上の `plugins/cli-reference` の項目を参照）
- Added: ターンが中断されたときに発火し、人・別のセッション・システムのどれが止めたかを示す `Interrupt` のフックのイベント
- Added: Cyber Verification Program など、claude.ai のアカウントが入っている検証プログラムを見る `/access`（上の `commands` の項目を参照）
- Windows: Added: 管理設定の `disableWindowsBashCommandSplit`。Pro と Max では、`true` にするとコマンドラインを照合するツールのために Bash のコマンドを 1 つの引数に保ちます。長いものは失敗しうります（v2.1.319 以降。詳細はハイライト 3 参照）
- [VSCode] Added: 新しい見た目で、モデルが使えないため失敗した返答の下の Switch model のボタン
- [VSCode] Added: セッションの一覧から開くセッションを、新しいグループではなく今のエディターのグループで開く `claudeCode.openSessionsInActiveGroup` の設定（上の `vs-code` の項目を参照）
- [VSCode] Added: "Something went wrong" のページの Reload window のボタン

**機能改善**

- **クラウドのセッションの Accept edits の説明が改められた**（`permission-modes`・`desktop`・`self-hosted-environments-configuration`・`security`・`how-claude-code-works`・`web-quickstart`）。これまでは、クラウドのセッションはモードにかかわらずファイルの編集を事前承認するので、Accept edits は `default` にあたる、でした。今回は、Accept edits ではほとんどのクラウドのセッションでほとんどのシェルのコマンドとファイルの編集を尋ねずに行える、になり、手元の Accept edits は「読み取り専用でないほかのコマンド」の前に尋ねる、と書き分けられました。モバイルアプリでは **Permission** の行が見えなければ先に **More** をタップする、と加わっています — [日本語](https://code.claude.com/docs/ja/permission-modes#switch-permission-modes) / [English](https://code.claude.com/docs/en/permission-modes#switch-permission-modes)
- **共有の環境でコネクターが落ちる場合が明記された**（`cloud-environments` の「Network access」・`routines`・`claude-projects`）。コネクターのホストを **Allowed domains** に加えなくてよいのは自分の環境での話になり、**None** にした共有の環境や、**Allow package managers** を外して **Limited** で保存したことのある共有の環境では、ホストが一覧にないコネクターなしでセッションが始まりうる、と加わりました。保つには Owner が **Limited** を選んでサーバーのアドレスのホストを加えます。共有できるのは **Default** 以外の自分の環境、とも加わっています — [日本語](https://code.claude.com/docs/ja/cloud-environments#network-access) / [English](https://code.claude.com/docs/en/cloud-environments#network-access)
- **アーティファクトのコメントの説明が改められた**（`artifacts` の「Collect comments on an artifact」）。組織の人にコメントさせるには共有のダイアログで **Commenter** のロールを与え、編集者のロールは **Editor** を選ぶ、になりました。スレッドの読み手には自分のセッションからの返信が `Claude · via <your name>` と見えます。ほかの編集者が Claude に送ったコメントは自分のコンピューターのセッションにも届きうるが、Claude がそのスレッドで答えるのは自分がそこで Claude にコメントを送った後、と加わりました。1 時間の 60 件の上限は「ほかの編集者からの」コメントの話になり、`Auto-replied to comment thread` の通知の例は外れています — [日本語](https://code.claude.com/docs/ja/artifacts#collect-comments-on-an-artifact) / [English](https://code.claude.com/docs/en/artifacts#collect-comments-on-an-artifact)
- **Claude Approvals で人のレビューなしにマージされる場合が書き直された**（`approvals` の「Merges without human review」・`approvals-github-rules`・`approvals-policy`・`approvals-classifiers`・`approvals-pull-requests`）。GitHub のブランチのルールで 1 件の承認を求めると Claude の承認がそれになりうるので、防ぐには強制したルートのポリシーのファイルに、すべてのパスに `nested: inherit` を付けた無条件の `claude: comments` のルールを加える、と加わりました。`seats: 0` は書き手が人でもボットでも人のレビューなしにマージされうる、とも書かれています。`approvals-policy` では、ルールに要るキーが `verdict`・`advisory`・`findings` のどれか 1 つになり（`reuse` だけのルールの説明は外れた）、`reuse` の force-push の扱いは diff を変えて承認したコミットを置き換えるもの（rebase・amend・squash）に限られました。`approvals-classifiers` の `incomplete` は「時間か費用の上限などで、使える答えなしにひとりでに終わった」です — [日本語](https://code.claude.com/docs/ja/approvals#merges-without-human-review) / [English](https://code.claude.com/docs/en/approvals#merges-without-human-review)
- **iOS シミュレーターの説明が Xcode 27 の Device Hub に合わせて改められた**（`desktop-ios-simulator`）。シミュレーターのデバイスは Xcode 27 では Device Hub で、Xcode 26 以前では **Window > Devices and Simulators** で管理します。デバイスの切り替え・**Detach simulator**・**Shut down** はペインの上部のデバイスの名前から選び、ストリームの調整は **View** のメニューの **Frame rate** と **Resolution** です。Desktop が起動したシミュレーターは、アプリの終了・セッションのアーカイブ・切り離しの 10 分後に止めますが、そのとき Device Hub か Simulator のアプリが走っていれば止めない（Device Hub だけなら、Device Hub の終了後に止める）、と加わりました。h3「Expect a prompt to export Xcode agent skills」は「When Claude asks to export Xcode agent skills」に改称されました（HTML の id は `#expect-a-prompt-to-export-xcode-agent-skills` のまま） — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#how-sessions-manage-devices) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#how-sessions-manage-devices)
- **サンドボックスの 0 バイトのファイルの h3 が書き直された**（`sandboxing`・`errors`）。h3 は「0-byte read-only files appear at `.claude` settings paths, and "Yes, and don't ask again" doesn't save」から「0-byte read-only files appear in your project」に改称されました。原因の一つは、セッションの終了ではなく、サンドボックスのバックグラウンドのコマンドが走っている間にセッションをバックグラウンドに移すこと、になり、影響は、消すまで同じ名前のファイルやフォルダーを作れないことがある、になりました。`errors` の消し方は、そこへ書けるセッション（worktree や作業ディレクトリーとして加えたセッション、バックグラウンドのセッションも含む）を終え、残したコマンドが終わるのを待ってから `rm` で消す、です — [日本語](https://code.claude.com/docs/ja/sandboxing#0-byte-read-only-files-appear-in-your-project) / [English](https://code.claude.com/docs/en/sandboxing#0-byte-read-only-files-appear-in-your-project)
- **コンパクションが空回りするときの手順が加わった**（`troubleshooting` の「Auto-compaction stops with a thrashing error」）。プロンプトで `/autocompact` を実行し、`auto (400k tokens)` と出たら `/autocompact 1M` で窓を 1M に上げてプロンプトを送り直す、という手順が `/clear` の前に加わりました — [日本語](https://code.claude.com/docs/ja/troubleshooting#auto-compaction-stops-with-a-thrashing-error) / [English](https://code.claude.com/docs/en/troubleshooting#auto-compaction-stops-with-a-thrashing-error)
- **カスタムのシステムプロンプトの分割の要件が改められた**（`agent-sdk/modifying-system-prompts` の「Cache the static part of a custom prompt」・`cli-reference`）。これまでは、Claude の API と Claude Platform on AWS の外では分割せず 1 つのブロックで送る、でした。今回は、Amazon Bedrock や LLM のゲートウェイなどでの分割と、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` などでプレリリースの機能がオフのときの分割には Claude Code v2.1.334 以降が要り、TypeScript の Agent SDK は v0.3.334 から v2.1.334 以降を同梱する、になりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/modifying-system-prompts#cache-the-static-part-of-a-custom-prompt) / [English](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#cache-the-static-part-of-a-custom-prompt)
- **セッションの開始のフックとプラグインの読み込みの扱い**（`env-vars`）。`CLAUDE_CODE_SYNC_PLUGIN_INSTALL_TIMEOUT_MS` は、マーケットプレイスの追加を含む段階の時間切れで、超えたらそこまでに足したマーケットプレイスのプラグインを読み込む、になりました。`CLAUDE_CODE_SUBAGENT_HISTORY` は `/tasks` の **Earlier in this session** の行を隠す、と名指しています
- **管理設定の MCP のロックの条件**（`managed-settings`・`claude-apps-gateway`）。ロックがサーバーを塞ぐのは、管理のソースか親の設定が `allowedMcpServers` の一覧を持つときだけ、という書き方になりました
- **そのほかのページの補足**: `mcp` は、リモートの MCP サーバーにサインインし直すには `/mcp` でサーバーを選んでそのメニューからサインインする、になり、`CLAUDE_PROJECT_DIR` は固定のプロジェクトのルートで、許可するディレクトリーに自分を限るサーバーは `roots/list` を実装する、という段落と、ターミナルのダイアログでしか表示しきれない要求のワンタップの承認を控える段落が外れました。`claude-apps-gateway-config` は、グループのメンバーシップを変えると走っている Claude Code のセッションは次の管理設定の取得（その更新から最大 1 時間）で新しいポリシーのルールを得る、になり、テレメトリーの送り先が 5 回続けて失敗すると転送を止める、という説明は短くなりました。`claude-code-on-the-web` の制限の一覧からは「リポジトリの認証」の項目が外れ、`sessions` の再開で戻るものの一覧からは中断されたツールの呼び出しの項目が外れています。`computer-use` からは承認は今のセッションの間続く、という文が外れました（changelog の承認の期限の変更を参照）。`settings` の `/status` の `Setting sources` は空のファイルを飛ばし、`--settings` は `Command line arguments` と出ます。`model-config` の `--autocompact` は管理設定を含むどのスコープの窓も上書きする、という書き方になり、`errors` と `model-config` の `CLAUDE_CODE_AUTO_COMPACT_WINDOW` の警告の表から「is too large」の行が外れました。`workflows` の上限は「1 回の実行で 1,000 の `agent()` の呼び出し」、`plugin-evals` の事前承認のツールから `NotebookRead` と `AskUserQuestion` が外れ、`plugins/security` にはアンインストールの後に開いているセッションを再起動する、`jetbrains` には **Use Option as Meta key** も外す、と加わりました。`terminal-config` のテーマの `permission` はパーミッションのプロンプトの枠だけ、`planMode` は plan モードのダイアログを含まない、になっています

- Changed: macOS のコンピューターの使用を新しい安全のルールに。拒まれる操作が増え、アクセスが減るアプリが増えます
- Changed: `/claude-api managed-agents-onboard` の Bug hunter のテンプレートが、Claude Console と同じく同時に最大 20 のエージェントを走らせるように
- Changed: `/claude-api` のスキルを SDK のエラーコードとストリームのエラーで更新し、再試行の案内を簡素にし、レート制限のヘッダーの名前と C# の例外のクラスを修正
- Changed: Anthropic の Enterprise Admin Console で管理する組織の Claude Code が、"Allow local MCP servers" がオフのとき、管理者の許可の一覧が名指さない限りローカルの MCP サーバーを止めるように（上の `managed-mcp` の項目を参照）
- Changed: 組織がプラグインを有効にするだけのときは、管理設定の承認ダイアログを出さないように
- Changed: コンピューターの使用の承認が、使わないまま 2 時間（クリップボードとシステムのショートカットは 30 分）で、また承認から常に 24 時間で終わるように
- Changed: macOS の `/mcp` でコンピューターの使用をオンにするとき、先に警告付きのダイアログで尋ねるように。すでにオンの人には尋ねません
- Changed: ssh.bitbucket.org を Bitbucket Cloud として扱うように。セッションは bitbucket.org をソースと名指し、`--teleport` が一致し、OpenTelemetry のリポジトリの属性は bitbucket.org を報告します
- セルフホストのランナー: Changed: `--git-ssh-rewrite ssh.bitbucket.org` が bitbucket.org のソースも対象にするように。そのキーにそれらのリポジトリへのアクセスが要るので、利用者の CLI が更新される前にランナーを更新します（上の `self-hosted-environments-deploy` の項目を参照）
- Changed: Amazon Bedrock（Mantle）と Claude Platform on AWS のターミナルのセッションで、サブエージェントの進み具合の要約を短いメモから書き、トークンを大きく減らすように
- Changed: Read の PDF のページの画像。フックとスクリプトは、後でなく、呼び出しとそれが待つ `PostToolUse` のフックが走っている間に読むように
- Changed: `/status` の Telemetry の行が、データが届いたかは分からないので、セッションが組織のコレクターに送るよう設定されている内容を言うように
- Changed: `ssh.bitbucket.org` と `altssh.bitbucket.org` のソースの送り方。`--git-ssh-rewrite` にこれらのホストだけを挙げるセルフホストのランナーは、利用者の CLI より先に更新しないと https で clone します
- Changed: ターミナルでサーバーの名前なしの `/mcp enable` と `/mcp disable` が MCP の画面を開くように。すべてのサーバーを変えるには `all` と打ちます
- Changed: Bedrock と Mantle で、別の綴りの小さく速いモデルにあたるメインのモデルの要求は、`ANTHROPIC_SMALL_FAST_MODEL_AWS_REGION` ではなくメインの AWS のリージョンを使うように
- Changed: ヘッドレスの最初の起動（`-p`、Agent SDK）の間に取得したプラグインは、後の起動か SDK の再読み込みまで読み込まれないことがあるように
- [VSCode] Changed: "Remote Control is active" のメッセージを、起動時にセッションが接続するたびには出さないように。Claude in Chrome が既定でオンのすべてのセッションの "Browser connected" のバナーも同じです
- [VSCode] Changed: plan モードにしたセッションが、再読み込み・再起動の後やセッションの履歴から plan モードで開き直すように（`vs-code` の「Resume past conversations」にも、拡張機能の v2.1.335 以降で plan モードに切り替えた場合に戻す、と加わりました） — [日本語](https://code.claude.com/docs/ja/vs-code#resume-past-conversations) / [English](https://code.claude.com/docs/en/vs-code#resume-past-conversations)
- [VSCode] Changed: 新しい見た目での `.env` などのファイルの編集が、古い見た目と同じく Claude が書いたテキストだけを示すように
- [VSCode] Changed: 確定していない日本語か中国語の語を待つパーミッションのプロンプトが、最大 20 秒の待ちが終わればまたキーを受けるように
- [VSCode] Changed: `claudeCode.newLook` の設定をチェックボックスに
- [VSCode] Changed: モードのメニューの "Edit automatically" を、Desktop とターミナルと同じ "Accept edits" に。新しい見た目ではモードだけを挙げ、Effort と Ultracode はモデルと `/` のメニューにあります
- [VSCode] Changed: 新しい見た目のプロンプトキャッシュの時計が、カウントダウンなしで、キャッシュがたぶん切れた後かコンパクションの後だけ出るように
- [VSCode] Changed: サインアウト。Claude のビューが開いていないとき、失敗したサインアウトはエラーを示し、サインインしたままのことがあります。プロセスのラッパーの裏では、どこでサインアウトしたかを通知が言います
- [VSCode] Changed: Windows のショートカットを Alt+Y（Claude にフォーカス）と Shift+Alt+Y（新しいタブ）に。Windows が Ctrl+Esc と Ctrl+Shift+Esc を取るためです
- [VSCode] Changed: 作業中の表示と進行中の to-do の印を、星から 3 つの点に
- Improved: `/claude-api prompt-audit`。広すぎる「先に尋ねる」のルール、いつも委ねる指示、「以前の答えを済んだものとして扱う」行に印を付け、モデルに要る早めに止める案内は残します
- Improved: "Autocompact is thrashing" のエラーが、CLAUDE.md などの指示のファイルがほかの何よりコンテキストを占めるときに、それを名指すように
- Improved: スクリーンリーダーでの `/usage`。各上限の割合を 2 回でなく 1 回読みます
- Improved: ホストのアプリが切断されたセッション。そのアプリのツールは走らないと Claude に伝えるので、1 つずつ再試行せずに先へ進みます
- Windows: Improved: Git Bash のパスと失敗したコマンドについて Claude に伝える内容と、作業フォルダーの追跡（Pro と Max のプラン）
- [VSCode] Improved: セッションの一覧。見出しだけでなくグループのどこにでもセッションを落とせ、View details はチャットでなくそこで Account & usage を開きます
- [VSCode] Improved: 新しい見た目。セッションのビューはセッションを先に、使用量の上限を下に置き、`/` のメニュー・右クリックのメニュー・セッションの履歴・Account and usage が読みやすくなりました

**バグ修正**

- クラウドのセッションで `/model` の後、Claude のモバイルアプリのモデルのボタンが古いモデルのままになる問題を修正
- サービスがセッションをアーカイブするか取り上げた後、セルフホストのランナーがセッションを失敗と報告する問題を修正。そこでのセッションの後のフックは、たいてい `completed` か `interrupted` を受けます
- `/schedule` が組織のセルフホストの環境を挙げず、それを使えるところでクラウドの環境を作る問題を修正
- チャートが一部のセルを読み誤る問題を修正（`(7` を負の数として描く、`$1.2bn` の倍数が落ちる、`1e-400` と不正な期間をゼロにする、見出しのない表の最初の行を失う）
- `claude -p` が SIGTERM で止められたとき、走っているコマンドの結果がセッションの記録から欠ける問題を修正
- もう一方のタスクが存在しないのに、TaskUpdate が依存を加えたと報告する問題を修正
- worktree で隔離した複数のエージェントを同時に始めると、"failed to read commondir" で失敗することがある問題を修正
- 管理設定の `forceLoginOrgUUID` が、ID が大文字で書かれていると自分の組織を拒む問題を修正
- 別の組織から共有されたアーティファクトの保存データに Claude が届かないとき、Artifact のツールが持ち主の組織のせいにする問題を修正
- ページの欠けたソースのファイルを戻した後、次の公開で Artifact のツールがほとんどのページの組み込みのスタイルか body のタグへの自分の編集を落とす問題を修正
- コードの表示を修正（一部の CSS のテンプレートリテラルで構文の強調が `${` の前で行を折る、バッククォートの直前の `~` の後でインラインのコードが書式を失うかリンクになる）
- macOS のサンドボックスで、zsh のコマンドのバックグラウンドのジョブごとに "nice(5) failed: operation not permitted" が出る問題を修正
- クラウド・セルフホストのランナー・Remote Control のセッションの再起動の後、パーミッションのプロンプトで止まった返答がまた走る問題を修正
- バックグラウンドのサービスが落ちた直後、`claude stop` と `claude rm` が出力も効果もなく終わることがある問題を修正
- Claude Code へのパスに ASCII でない文字を含むと、Windows で Claude in Chrome がつながらない問題を修正
- Windows やパスに空白を含むとき、`/insights` のレポートの URL が開かない問題を修正
- Windows の `/setup-vertex` のウィザードが、`~\keys\key.json` と渡したサービスアカウントのキーを見つけない問題を修正
- 末尾のコンマのある VS Code の `settings.json` を `/terminal-setup` が更新しない問題を修正
- UTF-8 で保存されていない既存の `CLAUDE.md` を `/import` が壊す問題を修正
- ドロップしたパスを引用符で囲むターミナルで、名前にアポストロフィのある画像をドロップすると、添付せずにパスを貼る問題を修正
- エディターが入っていないとき、`/keybindings` と `/plan open` がファイルを開いたと報告し、Ctrl+G が何もしない問題を修正
- ドライブが I/O のエラーを返すか時間切れになると、起動時に `~/.claude.json` が既定の設定で置き換えられる問題を修正
- ゲートウェイがモデルの 1 つに `"display_name": null` を返すと、`/model` がゲートウェイのモデルを挙げない問題を修正
- ペルシア語とヒンディー語の語や一部の絵文字のように、名前にゼロ幅の文字を含むセッションを `claude --resume <name>` と `/resume <name>` が見つけない問題を修正
- 任意のテキストの欄に入力して空に戻すと MCP のフォームを受け入れられない問題を修正
- "Show tips" か "Reduce motion" を保存できなかったとき、`/config` がそう言わない問題を修正
- 管理設定がオンとオフを決めるプラグインで、`claude plugin list` と VS Code の Manage plugins が誤った状態を示す問題を修正
- IDE の拡張機能と Desktop アプリで、プラグインの答えていない質問か答えを待つペインの後ろでメッセージが最大 1 分待つ問題を修正
- 失敗した要求と再起動の後、再試行か編集したメッセージがクラウドのセッションのコンテキストに戻ってくる問題を修正
- git の `diff.suppressBlankEmpty` がオンのとき、`/diff` が空行を省き誤った行番号を示す問題を修正
- git の `color.ui` が `always` のとき、会話の開始時に Claude が見る git の状態に端末の色のコードが入る問題を修正
- クラウドと Remote Control のセッションの追加・削除の行数が、`++` か `--` で始まる変更行を数えない問題を修正
- API のエンドポイントがツールの検索を拒んだ後、`/context` が MCP のツールを deferred として挙げる問題を修正
- コミットした変更が触れていないフォルダーにだけ REVIEW.md があるリポジトリで、対象なしの `/code-review` が "REVIEW.md wasn't followed" と出す問題を修正
- Esc を押したときにメッセージが待ち行列にあると、`/rewind` が止めた `context: fork` のスキルの行を省き、その編集が前のプロンプトの下に数えられる問題を修正
- プロジェクトの設定で決めた Haiku・Sonnet・Opus のサブエージェントのモデルが、Claude Desktop の Code タブで当たらない問題を修正
- Stop で MCP のフォームが開いたままになった後や MCP のリンクを受け入れた後、Remote Control がセッションを入力待ちと示す問題を修正
- コンパクションしたセッションを再開した後、`/design-sync` とアーティファクトの更新がチームメイトの新しい編集を上書きする問題を修正
- 最初のサインインの直後、2 つのセッションを始めるまで `claude plugin marketplace add --claudeai` が拒む問題を修正
- クラウドと Remote Control のセッションが、起きるか再起動するとフォーカスのビューを忘れる問題を修正
- VS Code を含め、再開したセッションが、期限切れかひとりでに終わった Monitor に "Background shell command didn't finish" を示す問題を修正
- 5 分の OAuth のアクセストークンを持つ MCP サーバーで、要求のたびにトークンを更新する問題を修正。短命のトークンは寿命の半分まで使います
- `NODE_EXTRA_CA_CERTS` の証明書に空行があると、macOS のサンドボックスの `git` がどの HTTPS のホストでも失敗する問題を修正
- worktree の終了の質問で何も示さなかったのに、Remove がその質問の間に作られたファイルかコミットを消す問題を修正
- アクセシビリティを許可した後、Claude Code を再起動するまで macOS のコンピューターの使用が "Try again" を拒む問題を修正
- `gh api` で開いたかマージしたプルリクエストが、記録の中でそうと認識されない問題を修正
- `/background` が、バックグラウンドのセッションが続ける会話に自分のコマンドを残す問題を修正
- 記録を保存しないセッションで起こされたとき、バックグラウンドのエージェントがタスクを失う問題を修正
- Mods: フルスクリーンの外でトーストが警告を通知の行から押し出す問題、長く待った後に `placement: "full"` のペインがドッキングする問題、パネルがないのに ctrl+x ctrl+a が "plugin panel hidden" と言う問題を修正
- 組織の外の人が編集できる大きなデザインシステムで、`/design-sync` が "no design system" で止まる問題を修正
- 1 回だけの auto-compact のプロンプトが、履歴の検索かメニューの上に開く問題を修正
- Claude が始めたときにターミナルが前面にあった場合、ターンの後に macOS のコンピューターの使用がターミナルを Claude が使っていたアプリの後ろに残す問題を修正
- アイドルのターミナルでの `/exit` が、セッションを再開したときに別のターミナルで行ったターンを隠す問題を修正
- 新しいセッションでの `/exit` が、`--continue` が開く空の会話を残す問題を修正
- Windows: Git Bash に届く長い Bash のコマンドが切れる問題を修正。丸ごと届くか、メッセージ付きで拒まれます（Pro と Max のプラン。詳細はハイライト 3 参照）
- [VSCode] 名前の変更を拒むフォルダーで保存が中断されると、macOS と Windows で `~/.claude/settings.json` が空のまま残る問題を修正
- [VSCode] "network" を含む名前や npm が存在しないと言うパッケージで、プラグインのインストールと更新がソースに届かなかったと言い、git が接続を失うと一般のエラーを示す問題を修正
- [VSCode] 絵文字を別の絵文字に替える変更を 1 つだけ拒むと、壊れた文字が残る問題を修正
- [VSCode] Claude の作業中にパネルを動かすか Reload Webviews を実行すると、Windows でチャットが約 7 秒 "Loading…" だけを示す問題を修正
- [VSCode] よく描き直すプラグインで、ボタンのクリックが無視され、長い会話が刻々と遅くなる問題を修正
- [VSCode] 新しい見た目で、一部の場合にパーミッションのプロンプトの Yes のクリックが無視される問題を修正
- [VSCode] 新しい見た目で、エージェントの記録かバックグラウンドのコマンドの出力を閉じた後に打鍵が失われる問題と、Escape でコメントを送るのに計画のカードのヒントが "Esc to cancel" と言う問題を修正
- [VSCode] とても深く入れ子になった引用かリストのある返答でパネルが落ちる問題を修正
- [VSCode] コマンドが終わった後、チャットが新しい出力を追わなくなることがある問題を修正
- [VSCode] Cloud のタブを修正（開いているフォルダーが最初のリポジトリでない複数のリポジトリのセッションが欠ける、アーカイブしたセッションが生きて見える。Archived sessions の下に出るようになりました）
- [VSCode] セッションが 400K の auto-compact の窓から 1M に戻った後、コンテキストの使用量の表示が満杯を示す問題を修正
- [VSCode] 別のタブかウィンドウでモードを選んだ後や Claude が走っていない間に選んだ後、新しいセッションが以前のパーミッションのモードで始まる問題を修正
- [VSCode] 音声入力が、止めるか Send を押す直前に話した最後の言葉を落とす問題を修正
- [VSCode] チャットを閉じた後やターンの間にウィンドウを再読み込みした後、開発サーバーなどほとんどのバックグラウンドのタスクが Windows で走り続ける問題を修正
- [VSCode] メッセージの欄で `@t` か `@te` と打つと、ブラウザーのタブがファイルより上に挙がる問題を修正
- [VSCode] 壊れた設定ファイルの警告が使用量とエラーのバナーで置き換えられる問題を修正し、Open file のリンクを加えました
- [VSCode] `/memory` が CLAUDE.md のファイルへ導かない問題を修正。Memory のダイアログに Instructions の行ができ、Context usage は外された `/agents` を指さなくなりました
- [VSCode] 新しい見た目で、各新しいタブか再読み込みの後にモデルかモードを選ぶと、最初の韓国語・日本語・中国語の語が化ける問題を修正。そこで打つにはメッセージの欄をクリックします
- [VSCode] 新しい見た目の狭いパネルで、Effort のラベルが語の途中で折れる問題を修正
- [VSCode] プラグイン自身の名前がマーケットプレイスの挙げる名前と違うと、Manage plugins が走っている MCP サーバーを読み込まれていないと示す問題を修正
- [VSCode] パーミッションの要求が届くと Account & usage のダイアログが消える問題を修正

**その他**

- **管理の構成の画面の新しいレイアウトの名前が加わった**（`plugins/org`・`managed-settings`・`mcp`・`github-enterprise-server`・`monitoring-usage`・`plugins/host-marketplace`）。claude.ai の管理の設定の **Organization settings > Plugins & skills** に並べて、新しいレイアウトでの **Plugins**・**Marketplaces**・**Organization settings > Policy**（**Plugin security scanning**、**Skills** の設定にあたる **Plugins**）の名前が書かれ、Desktop と Cowork の **Customize** にも **Plugins** のページが並べられました
- **コミットのセッションのリンクの説明**（`cloud-environments`・`self-hosted-environments-deploy`）。`attribution.sessionUrl` を `false` にすると止まるのは、`Claude-Session: <url>` のトレーラーを加えるよう Claude に指示すること、という書き方になり、プルリクエストの本文のセッションの URL についての記述は外れました
- **言い回しの整理**: `permissions`（Read と Edit の拒否のルールが当たらない Bash の例の整理、`claude remote-control` が配るディレクトリーのサブフォルダーで始めた Remote Control のセッションの信頼）、`sub-agents`・`agent-sdk/subagents`（Agent ツールでサブエージェントを始めさせない、という書き方、ローカルの Desktop のセッションで `@` からユーザーレベルのサブエージェントを選ぶ注記）、`best-practices`・`settings-example`（`Read` のルールと `cat .env`）、`skills`（同期したスキルの `!` のコマンドは通常のパーミッションの確かめのもとで走りうる、`disableSkillShellExecution` で止める）、`agent-sdk/python`・`agent-sdk/typescript`（`/clear` の後の `session_id` は `ResultMessage` から読む、`allowUnsandboxedCommands` の要求には `can_use_tool` を飛ばすものがある）、`agent-sdk/troubleshooting`（TypeScript で `cwd` のディレクトリーがないと起動に失敗する）、`errors`（1M の使用クレジット、サブスクリプションのアクセス、OAuth の `access token has expired`、プロキシの `readable reply`、`Prompt is too long` の `the provider said:`、バックグラウンドのセッションの peek のパネル、VS Code の 10 分の猶予の文の削除）、`glossary` と `remote-control`（ホームディレクトリーの信頼）、`interactive-mode`（You should know の `✦` の記号）、`channels-reference`（フォルダーの信頼のダイアログ）、`channels-reference` と `plugins/publish`（Anthropic のパートナーの担当者に相談する、という文の削除）、`code-review`（チェックランは失敗で終わらない、という文の削除）、`claude-apps-gateway-on-aws`（`sslrootcert` を URL に付けない、という注意の削除）、`cross-session-messaging`・`goal`・`worktrees`・`security`・`fast-mode`・`cli-reference`（`--betas` は `-p` と）・`commands`（`/focus`・`/mcp`・`/artifact-*`）、`approvals-setup`・`approvals-troubleshooting`・`claude-ship`・`pr-steward`・`pr-steward-setup`・`ship-command`・`ship-command-troubleshooting`・`code-review-setup`・`code-review-customize`・`plugins/*` のほかのページ・`agent-sdk/*` のほかのページ・`hooks-guide`・`statusline`・`memory`・`amazon-bedrock`・`authentication`・`hipaa-setup`・`llm-gateway-connect`・`llm-gateway-protocol`・`desktop-linux`・`github-actions`・`claude-directory`・`claude-projects`・`voice-dictation`・`web-quickstart` などです
- **`overview` のコードフェンスの書式の重複**: `overview` の 5 つのコードフェンスの開始行（`bash`・`powershell`・`batch`）で `theme={null}` が 30 重になりました。これまで `setup` で繰り返し出ていたのと同じ種類の書式の重複で、本文の変化ではありません（`overview` の内容の変化は `/desktop` の案内の 1 行だけです）
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月02日 04:15:59 UTC から 2026年12月03日 04:08:19 UTC に替わったほか、`claude-code-on-the-web`・`skills`・`headless`・`plugins/org`・`server-managed-settings`・`settings-reference`・`code-mode`・`fullscreen`・`tools-reference` の見出しが 12 加わり、`desktop-ios-simulator` と `sandboxing` の見出しが改称され、`plugins/mods/troubleshoot` の「A message about the deny rules in your settings」が外れました（7,039 行から 7,050 行）。どれも `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しは、2 回載るページの写しも数えて 14 が加わり 3 が外れました（改称の 2 つを含む。6,453 から 6,464）。

**参考リンクについて**: 日本語版は、差分に現れた 124 ページ（changelog を除く）の HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・リンク先など。base と head の `llms-full.txt` で数が違うもの）が英語版と同じだけあるかです。新しい見出しの id はすべて日本語版にもあり、`v5.11492.5`・`v2.1.335`・`disableWindowsBashCommandSplit`・`unexpected EOF while looking for matching`・`v2.1.284`・`hostPattern`・`Restore this version`・`Allow for this session`・`Draft for me`・`createdFiles`・`openSessionsInActiveGroup`・`mcpServerNamespace`・`claude-swarm`・`ssh.bitbucket.org` などの数も英語版と一致したので、本サマリでリンクした節にはすべて日本語版を付けています。一方、`hooks` の「Common fields」（`dir/**` の書き方）、`skills` の同期したスキルの本文の扱い、`settings-example` の `Read` のルールの注記、`sub-agents` と `permissions` の Agent ツールへのリンクは、日本語版がまだ今回の変更前の文のようです（これらの節にはリンクを付けていません）。`plugins/org` の新しい h2 の HTML の id は `#exempt-plugins-from-managed-only-rules`、`desktop-ios-simulator` の改称した h3 は `#expect-a-prompt-to-export-xcode-agent-skills` のままです。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-01.md](./archives/latest/2026-12-01.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-01.md](./archives/latest-detail/2026-12-01.md)

<!--
base_commit: 702e489cc649cb000ce9355e9f5015c983722355
head_commit: a1dc6b09cf265066de9db2b95192b79f3a9be646
generated_at_full: 2026-12-03T15:07:48+09:00
-->
