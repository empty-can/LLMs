---
対象期間: 2026年12月03日 〜 2026年12月04日
作成日: 2026-12-04
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回の中心は 3 つです。computer use が Team と Enterprise でパブリックベータになったこと、Desktop の外部ブラウズを制限する 2 つのキーが Cowork とチャットの組み込みブラウザーにも効くと明記されたこと、管理設定 `allowedAdminConsoleOrgUUIDs` の項目ができたことです。チャネルの Webhook の例には同じマシンの Web ページからの要求を拒む検査が加わり、changelog には v2.1.337 が加わりました**。差分に現れたのは 47 ページ（changelog を含む）で、50 行以上変わった大幅更新のページはありません（最も多いのは `desktop` の 40 行）。changelog には v2.1.337（120 項目）が加わりました。新規ページと新着情報のページはなく、`llms.txt` は変わっていません。`llms-full.txt` の生の差分は追加 366・削除 131 で、総行数は 139,496 行から 139,731 行になりました。

主要なものを以下に挙げます。

1. computer use が Team と Enterprise のプランでパブリックベータになった（Owner が組織でオンにする。CLI は v2.1.336 以降、Desktop は v18.33141.0 以降）
2. Desktop の `browserExternalPageTools` と `disableBrowserExternalNavigation` を設定すると、Cowork とチャットの組み込みブラウザーも制限されると明記された（Code タブより強く効く）
3. 管理設定 `allowedAdminConsoleOrgUUIDs` の項目が `settings-reference` にでき、`/status` の `Partly applied sources` の行も載った
4. チャネルの Webhook の受け口の例が、`Host` が localhost でない要求と `Origin` ヘッダー付きの要求を拒むようになった（同じマシンの Web ページと DNS リバインディング対策）
5. changelog に v2.1.337 が加わった（`/plugin install <git address>`、警告やエラーの先頭の `∷` の印、auto モードが確かめられなかったときの `claude -p` の exit 1 など。これらにあたる通常ページの変更は今回ない）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**computer use が Team と Enterprise でパブリックベータになった**](#1-computer-use-が-team-と-enterprise-でパブリックベータになった):  
  `computer-use` と `desktop` で、computer use は Pro・Max・Ultra のプランに加えて Team と Enterprise のプランでもパブリックベータとして使えるようになりました。Team と Enterprise では Owner が組織でオンにする必要があり、CLI は v2.1.336 以降、Desktop は v18.33141.0 以降が要ります
2. [**Desktop の外部ブラウズの設定が Cowork とチャットにも及ぶと明記された**](#2-desktop-の外部ブラウズの設定が-cowork-とチャットにも及ぶと明記された):  
  `desktop` に h4「External browsing settings also apply to Cowork and chat」ができました。`browserExternalPageTools` か `disableBrowserExternalNavigation` を設定すると、Code タブのブラウザーペインと同じ組み込みブラウザーである Cowork とチャットのブラウザーも、localhost のページを含めて制限されます
3. [**Enterprise Admin Console の組織を許可する管理設定の項目ができた**](#3-enterprise-admin-console-の組織を許可する管理設定の項目ができた):  
  `settings-reference` に h3「`allowedAdminConsoleOrgUUIDs`」ができました。管理されたマシンが設定を受け入れる Enterprise Admin Console の組織を並べ、それ以外の組織へのサインインを拒みます（v2.1.336 以降）。`managed-settings` には `/status` の `Partly applied sources` の行も載りました
4. [**チャネルの Webhook の例が Host と Origin を確かめるようになった**](#4-チャネルの-webhook-の例が-host-と-origin-を確かめるようになった):  
  `channels-reference` の受け口の例が、`Host` が `localhost` か `127.0.0.1` でない要求と `Origin` ヘッダーの付いた要求を `403` で、POST でない要求を `405` で拒むようになりました。`127.0.0.1` に bind しても同じマシンのブラウザーの Web ページからは届く、という警告も加わりました
5. [**changelog に v2.1.337 が加わった**](#5-changelog-に-v21337-が加わった):  
  v2.1.337（2026年12月04日）の 120 項目です。ターミナルの `/plugin install <git address>`、実行中のスキルの "Run in background"、会話の警告・エラー・通知の先頭の `∷` の印、auto モードが操作を確かめられなかったときに `claude -p` と SDK の実行が exit 1 で終わる変更などが並びます。今回、これらにあたる通常ページの変更はありません
<!-- light:highlight-list:end -->

## 1. computer use が Team と Enterprise でパブリックベータになった

**CLI の `computer-use` の冒頭は「Pro・Max・Ultra のプランの macOS で使え、Team と Enterprise のプランではパブリックベータ」になりました。** これまでは「Pro・Max・Ultra のプランの macOS のリサーチプレビューで、Team と Enterprise のプランでは使えない」でした。Team と Enterprise では Claude Code v2.1.336 以降が要り、Owner が組織で computer use をオンにする必要があります。

- **オンにする手順（「Enable computer use」）**: タスクの途中で Claude Code が **Turn on computer use?** と尋ねたら、**Turn on** を選ぶと、`/mcp` で無効にしたプロジェクトを除くすべてのプロジェクトで許可されます。**Not now** では後でまた尋ねられることがあり、**Turn off** では `/mcp` で有効にするまでどのプロジェクトでも尋ねられません。`/mcp` で `computer-use` を選んで **Enable** を選ぶ手順にも、**Turn on computer use?** と尋ねられたら **Turn on** を選ぶ、と加わりました（「設定はプロジェクトごとに保たれる」という文は外れています）
- **トラブルシューティング（「`computer-use` doesn't appear in `/mcp`」）**: Team か Enterprise では Claude Code を v2.1.336 以降に更新したか（`claude --version` で確かめる）、Owner が組織で computer use をオンにしたか、を確かめる項目が加わりました。Owner に確かめてから新しいセッションを始め、まだ出なければもう 1 つセッションを始めます
- **Desktop アプリとの違いの表**: Dispatch のセッションで computer use を使えるのは Pro・Max・Ultra のプラン、と限定されました

**Desktop の `desktop` の「Let Claude use your computer」も同じように改められました。** Code タブの computer use は macOS と Windows の Pro・Max・Ultra のプランで使え、Team と Enterprise のプランではパブリックベータです。Team と Enterprise では Claude Desktop v18.33141.0 以降が要り、Owner が **Organization settings > Capabilities** で computer use をオンにします。オンにできない組織があることも、ヘルプセンターの記事へのリンク付きで書かれています。

- **バックグラウンドでの実行**: macOS で Claude が承認済みのアプリで作業する間にこちらも作業を続けられるのは「macOS 15 以降」になりました（computer use そのものの要件は macOS 14 以降のまま）
- **オンにする手順（「Enable computer use」）**: Team か Enterprise で版が v18.33141.0 より前なら後でもう一度更新を確かめ、デバイスのポリシーが自動更新を切っていれば管理者に v18.33141.0 以降を頼みます。設定の場所は **Settings > Capabilities** の 1 つになり（**This computer > System** の分岐は外れました）、トグルがないか灰色なら、プランとプラットフォームの要件を確かめてからアプリを更新して再起動します。Enterprise でカスタムのロールなら、そのロールに computer use の利用を与えるよう Owner に頼みます
- **Dispatch**: アプリの承認が 30 分で切れるという説明は「App permissions」から外れ、「Follow a session that Dispatch started」の Dispatch のセッションは Pro・Max・Ultra のプランで computer use をオンにしていれば使え、アプリの承認は 30 分で切れてまた尋ねる、という書き方になりました

`feature-availability` の「Availability by subscription plan」の表では、Computer use（CLI）の Team と Enterprise の列が ✗ から `Owner-enabled` になり、`platforms` の Desktop の行も「Pro・Max・Ultra の computer use」から「対応するプランの computer use」になりました。changelog の v2.1.337 にはこれにあたる項目はありません。

- [Claude に CLI からコンピュータを使用させる - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/computer-use#enable-computer-use)
- [Let Claude use your computer from the CLI - Claude Code Docs (English)](https://code.claude.com/docs/en/computer-use#enable-computer-use)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#let-claude-use-your-computer)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#let-claude-use-your-computer)

## 2. Desktop の外部ブラウズの設定が Cowork とチャットにも及ぶと明記された

**`desktop` の「Browse external sites」の下に h4「External browsing settings also apply to Cowork and chat」ができました。** `browserExternalPageTools` か `disableBrowserExternalNavigation` を設定すると、Desktop アプリの Cowork とチャットの組み込みブラウザーも制限されます。それが Code タブのブラウザーペインと同じブラウザーだからです。どちらのキーも、Cowork とチャットでは Code タブより広く制限します。

- **`browserExternalPageTools` を `"disabled"` にした場合**: Claude のツールは、組み込みブラウザーのページを localhost のページも含めて開けず、読めず、操作できません。ユーザーが自分でブラウズすることはできます
- **`disableBrowserExternalNavigation` を `true` にした場合**: 組み込みブラウザーそのものが、localhost のページも含めてユーザーにも Claude にも使えなくなります
- **Claude in Chrome**: どちらのキーを設定しても拡張機能はオンのままです。拡張機能を制限するには、Claude in Chrome の管理者向けの設定（ヘルプセンターの記事）を使います

**管理設定の表（「Managed settings」）と `settings-reference` の 2 つのキーの項目も書き直されました。** `browserExternalPageTools` で影響を受けないローカルの開発サーバーのプレビューは「Code タブの」もの、と限定され、Cowork とチャットでは Claude が組み込みブラウザーのページで（localhost も含め）ツールを使えない、と加わりました。`disableBrowserExternalNavigation` は、ブラウザーペインでユーザーと Claude の外部サイトを塞ぎ、Code タブの localhost のプレビューは読み込める一方、Cowork とチャットでは組み込みブラウザーをオフにする、という書き方です。

- **Desktop が自分で読む**: Desktop アプリは、この 2 つのキーを Claude Code とは別に、管理コンソールかマシンの Claude Code の MDM ポリシーか管理設定ファイルから読み、チャットと、ローカル・フル VM のサンドボックス・リモートの Cowork のセッションで組み込みブラウザーを制限します（`desktop` の「Managed settings」・`managed-settings` の「Where and when a policy applies」）。`server-managed-settings` の「Platform availability」にも、サーバー管理の設定で 2 つのキーを設定すると Cowork とチャットの組み込みブラウザーも制限される、と加わりました
- **スクリプトを止める設定との関係**: SSH と WSL の HTML のプレビューのスクリプトを v5.1231.0 より前の版で止めるために `disableBrowserExternalNavigation` も設定する場合は、その前に Cowork とチャットへの影響を確かめるよう、`desktop` と `settings-reference` の `disableRemotePreviewScripts` に案内が加わりました

changelog の v2.1.337 にはこれにあたる項目はありません。

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#external-browsing-settings-also-apply-to-cowork-and-chat)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#external-browsing-settings-also-apply-to-cowork-and-chat)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#disablebrowserexternalnavigation)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#disablebrowserexternalnavigation)

## 3. Enterprise Admin Console の組織を許可する管理設定の項目ができた

**`settings-reference` の「Authentication and providers」に h3「`allowedAdminConsoleOrgUUIDs`」ができ、設定の索引にも行が加わりました。** 開発者がサインインしたときに管理されたマシンが設定を受け入れる Enterprise Admin Console の組織を並べるキーで、Claude Code はそれ以外の Enterprise Admin Console の組織へのサインインを拒みます。Claude Code v2.1.336 以降が要ります。前回のサマリの時点では、このキーは changelog の v2.1.336 にしか現れていませんでした。

- **`forceLoginOrgUUID` との使い分け**: 並べた組織の開発者が `ANTHROPIC_API_KEY`・`ANTHROPIC_AUTH_TOKEN`・`apiKeyHelper` を使うなら、このキーを設定し、それらの認証情報を塞ぐ `forceLoginOrgUUID` と `forceLoginMethod` を外します。このキーは claude.ai と Claude Console のログインを制限しません。v2.1.337 以降では、サーバー管理の設定をマシンで全面的に当てたい claude.ai か Claude Console の組織も並べます
- **スコープ**: `Managed` です。マシンに MDM ポリシーがあればそこに、なければ管理設定ファイルに置きます。HKCU、サーバー管理の設定、`policyHelper` の出力、`forceLoginOrgUUID` も設定しているソースにある値は無視されます
- **型と既定**: UUID 1 つの文字列か、複数の UUID の文字列の配列で、既定は未設定です。`managed-settings.json` に組織を 1 つ並べる例が付いています

**関連するページも改められました。**

- **`enforceAnthropicSignIn`**（`settings-reference`）: Enterprise Admin Console のサインインが要件を満たすのは、組織を `forceLoginOrgUUID` か `allowedAdminConsoleOrgUUIDs` に並べ、`policyHelper` を未設定にしたときだけ、になりました
- **`managed-settings`**: ログインにかかわるキーの項目が「Sign-in keys」になってこのキーが加わり、リモートの設定にある値は無視される、値が直るまでは空の一覧として扱う（「Keys that fail closed」）、と載りました。`server-managed-settings` の「Per-key exceptions across managed sources」にも並んでいます
- **`/status` の `Partly applied sources`**（`managed-settings` の「Read the source in /status」）: マシンに届いたが選ばれなかった管理のソースを示す行が 2 つになりました。`Skipped sources` はより優先度の高いソースに上書きされたもの（v2.1.242 以降）、`Partly applied sources` は開発者が Enterprise Admin Console の組織にサインインしていて、そのソースの設定の一部が組織の設定と並んで当たっているもの（v2.1.336 以降）です。`errors` でも、管理者に伝えるときはこの行も写すよう加わりました
- **`errors` の「Find your error」**: `Not logged in · Run /status for details`・`Run /status for details · API Error`・`no usable credential — see detail` の行ができ、`/login` の前に `/status` を実行する、`/login` で別のアカウントにログインすると Enterprise Admin Console のサインインが置き換わる、と案内しています

changelog の v2.1.337 には、Enterprise Admin Console の組織へのサインインがコンピューターの管理の許可のルールと既定のモード、そしてコンソール側に設定がない限りステータスラインと MCP サーバーの一覧を保つようになった、という変更が並んでいます（後述の軽微な更新）。

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#allowedadminconsoleorguuids)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#allowedadminconsoleorguuids)
- [マネージド設定をデプロイする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/managed-settings#read-the-source-in-/status)
- [Deploy managed settings - Claude Code Docs (English)](https://code.claude.com/docs/en/managed-settings#read-the-source-in-/status)

## 4. チャネルの Webhook の例が Host と Origin を確かめるようになった

**`channels-reference` の「Example: build a webhook receiver」の受け口のサーバーが、Claude に届く前に要求を確かめるようになりました。** これまでのコメントは「localhost だけで待ち受けるので、このマシンの外からは POST できない」でしたが、今回のコードは、同じマシンの Web ページもこのポートに届く、ブラウザーは POST やクロスサイトの読み取りに `Origin` を付け、DNS リバインディングではローカルでない `Host` が残る、と説明して、次の要求を拒みます。

- **`403`（`forbidden`）**: `Host` が `localhost` か `127.0.0.1`（ポート付きも可）でない要求と、`Origin` ヘッダーの付いた要求
- **`405`（`POST only`）**: POST でない要求
- **説明の変化**: 「POST を送れるものなら何でも」は「このマシンで POST を送れるものなら何でも」になり、HTTP の待ち受けの説明にも、`Host` が `localhost` か `127.0.0.1` でないか `Origin` ヘッダーがあれば転送しない、と加わりました
- **トラブルシューティング**: `curl` が `forbidden` を出したら、`Origin` ヘッダーを付けずに自分のポートの `localhost` へ送る、という項目が加わりました

同じ検査は「Expose a reply tool」と「Relay permission prompts」の「Full example」のコードにも入りました。「Gate inbound messages」には、`127.0.0.1` に bind するとほかのマシンからは届かないが、同じマシンのブラウザーで開いた Web ページからは届く、ハンドラーをこの例の `Host` と `Origin` の検査で始め、POST でない要求を Claude に届く前に拒む、という警告が加わりました。changelog の v2.1.337 にはこれにあたる項目はありません。

- [チャネルリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/channels-reference#example-build-a-webhook-receiver)
- [Channels reference - Claude Code Docs (English)](https://code.claude.com/docs/en/channels-reference#example-build-a-webhook-receiver)
- [チャネルリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/channels-reference#gate-inbound-messages)
- [Channels reference - Claude Code Docs (English)](https://code.claude.com/docs/en/channels-reference#gate-inbound-messages)

## 5. changelog に v2.1.337 が加わった

**changelog に v2.1.337（2026年12月04日）が加わりました。** Added 6・Changed 17（うち 1 つは "Removed"）・Improvements 12・Bug fixes 85 の 120 項目です。主なものは次のとおりです。

- **プラグインのインストール**: ターミナルの `/plugin install` に `git@`・`https://`・`owner/repo` のアドレスを打つか貼ると、プラグインをインストールしてすぐ使えます。組織が塞いでいるプラグインには、`claude plugin configure`・`claude plugin install --config`・`/plugin install` がオプションを受け付けません
- **スキル**: Desktop・クラウド・Remote Control のセッションで、実行中のスキルに "Run in background" が加わりました（サードパーティのプロバイダーを除く）。フロントマターの `background: false` で会話の中に留められます
- **表示**: 会話の警告・エラー・通知のほとんどが `∷` の印で始まり、Claude の返答と見分けやすくなりました。ダイアログは行数が減り、テキストの欄の枠がなくなりました
- **auto モードと非対話の実行**: auto モードが操作を確かめられなかったとき、`claude -p` と SDK の実行は `is_error: true` と exit 1 で終わります。`CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1` で元に戻せます
- **エージェントビュー**: プロンプトを空にした直後か履歴を移動した直後でも、`←` の最初の押下でエージェントビューが開くようになりました（2 回目の押下を求めない）
- **そのほか**: フックが受け取る MCP サーバーの詳細に `built_in` が加わり（Claude Desktop が自分のサーバーに付ける）、`allowedMcpServers` は Claude Code 自身の Artifacts のサーバーを塞がなくなりました（`deniedMcpServers` と組織の Artifacts の設定は引き続き塞ぎます）

今回の差分では、これらにあたる通常ページの変更はありません。`agent-view` の「Switch sessions without leaving the terminal」には、プロンプトを空にした直後か履歴を移動した直後は `←` をもう一度押して確定する、という記述が残っています。本サマリの方針どおり changelog へのリンクは付けていません。項目の一覧は後述の軽微な更新にあります。

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のまま変わらず、`llms-full.txt` の `Source:` の行も 225 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
（今回の対象期間に大幅更新されたページはありません。changelog を除いて最も多いのは `desktop` の 40 行（追加 26・削除 14）で、`settings-reference` の 37 行（追加 29・削除 8）、`channels-reference` の 34 行（追加 29・削除 5）が続き、どれも 50 行に届きません）
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。2 回載るページ（`model-config`）は写しごとに数えています。今回はページの並びの変化も、内容がそのまま移ったページもありません。changelog（追加 136）は軽微な更新でまとめます。

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません（440 行・URL 220 のまま）。対象期間の取り込みは `52b8e62` の 1 回です。`llms-full.txt` で差分に現れたのは **47 ページ**（changelog を含む。2 回載る `model-config` の写しを数えると 48）で、changelog（追加 136）を除く **46 ページ**（写しを数えると 47）の変化は合計で追加 230・削除 131 です（全体で追加 366・削除 131 になり、生の差分と一致します）。`model-config` の 2 つの写しは同じように変わりました。以下は、これらのページの変更と、changelog に加わった **v2.1.337（2026年12月04日、120 項目。Added 6・Changed 17・Improvements 12・Bug fixes 85）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- computer use の Team と Enterprise でのパブリックベータ（`computer-use`・`desktop`・`feature-availability`・`platforms`。詳細はハイライト 1 参照）
- 管理設定 `allowedAdminConsoleOrgUUIDs` の項目と `/status` の `Partly applied sources`（`settings-reference`・`managed-settings`・`server-managed-settings`・`errors`。詳細はハイライト 3 参照）
- **mod の `$.process.open` が載った**（`plugins/mods/api` の「Reach files, processes, and the network」）。`open({ argv: ['cat'] })` で書き込みも読み出しもできるプロセスを始め、返る `token` のフィールドを `send`・`read`・`signal`・`end`・`close` に `read({ token })` のように渡します。Claude Code v2.1.336 以降が要ります。`plugins/mods/admin` の「Review what a mod can do」の表にも `$.process.open` が加わり、これを呼ぶ mod では `calls:` の行に `$.process.spawn` も並ぶ、とあります — [日本語](https://code.claude.com/docs/ja/plugins/mods/api#reach-files-processes-and-the-network) / [English](https://code.claude.com/docs/en/plugins/mods/api#reach-files-processes-and-the-network)
- **サブエージェントのモデルごとの上限の待ちの上限を決める変数が載った**（`errors` の「Tune retry behavior」）。`CLAUDE_CODE_RETRY_WATCHDOG` を設定している間、サブエージェントの要求が Opus の上限のようなモデルごとの週の上限のリセットを待つ最長の時間（ミリ秒。既定は上限なし）を `CLAUDE_CODE_RETRY_WATCHDOG_MAX_SUBAGENT_MODEL_LIMIT_WAIT_MS` で決めます。Fable のモデルではセッションと週の上限も対象で、両方の変数を設定すると小さいほうが当たります。Claude Code v2.1.336 以降が要ります — [日本語](https://code.claude.com/docs/ja/errors#tune-retry-behavior) / [English](https://code.claude.com/docs/en/errors#tune-retry-behavior)
- **エラーの一覧に 2 つの行ができた**（`errors` の「Find your error」）。`Not logged in · Run /status for details` などの行（詳細はハイライト 3 参照）と、`Could not compact` の行です。`Could not compact` では、メッセージが名指すコマンドを実行し、名指していなければ示されたエラーを直してから `/compact` を実行します — [日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)
- **サードパーティのプロバイダーでも WSL のセッションでコネクターを使えるようになった**（`desktop-wsl` の「If the terminal or connectors are unavailable」）。Claude Desktop v7.37095.0 より前は WSL のセッションで **+** メニューの **Connectors** が灰色で、その版からは使えます。版が古ければ **Help > Check for Updates…** を選ぶか、その項目がなければ管理者に更新を頼みます。ターミナルは更新しても使えないままです（これまでは「更新しても変わらない」でした） — [日本語](https://code.claude.com/docs/ja/desktop-wsl#if-the-terminal-or-connectors-are-unavailable) / [English](https://code.claude.com/docs/en/desktop-wsl#if-the-terminal-or-connectors-are-unavailable)
- Added: mod のペインの `overflowY="scroll"`、`ui.key` の割り当てのないコード、実行中の `Progress` のスピナー、mod の Markdown のクリックできるファイルのパス
- Added: ターミナルの `/plugin install <git address>`。`git@`・`https://`・`owner/repo` のアドレスを打つか貼ると、プラグインをインストールしてすぐ使えます（詳細はハイライト 5 参照）
- Added: mod の写真付きのカード。ターミナルで、`Button` が `Box` と `Image` の要素を 1 つの操作として持てます
- Added: フックが受け取る MCP サーバーの詳細の `built_in`。Claude Desktop が自分のサーバーに付けます（コマンドを走らせたりコンピューターを操作したりするものがあります）
- Added: Desktop・クラウド・Remote Control のセッションで、実行中のスキルの "Run in background"（サードパーティのプロバイダーを除く）。フロントマターの `background: false` で会話の中に留めます（詳細はハイライト 5 参照）
- [VSCode] Added: 同じパネルで別のセッションの後ろで待っているセッションの通知に View のボタン

**機能改善**

- Desktop の外部ブラウズの 2 つのキーの Cowork とチャットへの影響（`desktop`・`settings-reference`・`managed-settings`・`server-managed-settings`。詳細はハイライト 2 参照）
- チャネルの Webhook の例の `Host` と `Origin` の検査（`channels-reference`。詳細はハイライト 4 参照）
- **スキルの `allowed-tools` の許可の範囲が書き直された**（`skills` の「Pre-approve tools for a skill」）。これまでは「スキルを呼んだターンの間だけ許可し、次のメッセージを送ると消える」でしたが、スキルを呼ぶと挙げたツールを承認なしで使える、その許可には限りがある、という書き方になり、限りが箇条書きになりました。**期間**はメインの会話では、スキルを呼んだターンが終わった後にメッセージを送ると消えます（セッション全体ならパーミッションの設定に許可のルールを足します）。**挙げていないツール**も、パーミッションの設定のもとで呼べます。**auto モード**では、分類器が `allowed-tools` に挙げた Bash か PowerShell のコマンドを塞ぐことがあります。MCP サーバーのスキルについては「`allowed-tools` の許可を得ない」から「Claude Code が `allowed-tools` を無視する」になり、フロントマターの表の説明も「呼んだ後に一時的に使える」になりました — [日本語](https://code.claude.com/docs/ja/skills#pre-approve-tools-for-a-skill) / [English](https://code.claude.com/docs/en/skills#pre-approve-tools-for-a-skill)
- **`ConfigChange` のフックが塞ぐものが「変更」から「変更の後の再読み込み」になった**（`hooks` の「ConfigChange decision control」）。設定かスキルの変更に続く再読み込みを塞ぐには、フックを終了コード 2 で終えるか `"decision": "block"` を返します。設定の変更を取り消すには、ディスクで元に戻して走っている各セッションを再起動します。表の `ConfigChange` の行と `decision` の説明（「再読み込みを飛ばす」）、`hooks-guide` の「Audit configuration changes」も同じ書き方になりました — [日本語](https://code.claude.com/docs/ja/hooks#configchange-decision-control) / [English](https://code.claude.com/docs/en/hooks#configchange-decision-control)
- **非対話の実行で終わる前にバックグラウンドの作業が止まる場合が並んだ**（`headless` の「Background tasks at exit」）。`--input-format stream-json` を渡すプログラムが stdin と stdout の両方を閉じると、バックグラウンドのコマンドと Monitor の監視が止まり、stderr に `Nothing reads the output any more` が出ることがあります（終わらせるには、実行が終わるまで stdout を読み続けます）。`--max-budget-usd` の上限に達した場合も残りを止めます。`--bare` を省くと信頼していないフォルダーでもプロジェクトのフックと MCP サーバーが動く、という段落は警告の枠になり、スキルを走らせるにはプロンプトを `/skill-name` で始める、という書き方になりました（`agent-sdk/skills` も同じ）。`env-vars` の `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` と `tools-reference` の「When a background command stops」も、この節を指す書き方になっています — [日本語](https://code.claude.com/docs/ja/headless#background-tasks-at-exit) / [English](https://code.claude.com/docs/en/headless#background-tasks-at-exit)
- **TypeScript の SDK の `allowDangerouslySkipPermissions` の説明が改められた**（`agent-sdk/typescript` の「`Options`」）。これまでは「`permissionMode: 'bypassPermissions'` を使うときに、起動時にも `setPermissionMode()` で後から切り替えるときにも要る」でしたが、「ほかのパーミッションのモードで始めたセッションを `setPermissionMode()` で `bypassPermissions` に切り替えるのに要る」になりました。`agent-sdk/agent-loop` の `"bypassPermissions"` の行からも TypeScript でこの指定が要るという文が外れ、「Unix で root として走らせると使えない」は「Linux と macOS で起動の失敗を避けるには root でないユーザーで走らせる」になっています — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#options) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#options)
- **Claude apps gateway の JWT のシークレットの入れ替えの手順が 3 段階になった**（`claude-apps-gateway-deploy` の「JWT secret rotation」）。新しいシークレットを作って `session.jwt_secret` を古いもの・新しいものの順の配列にしてロールし、すべてのレプリカが再起動したら新しいものを先頭に移してまたロールし、2 回目の再起動の後に `ttl_hours` と余裕の分を待ってから古いものを外してロールします（これまでは新しいものを先頭に足してロールする手順でした）。`claude-apps-gateway-config` の `jwt_secret` もこの節へのリンクになりました — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#jwt-secret-rotation) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#jwt-secret-rotation)
- **observe モードで評価したプルリクエストのマージキューでの扱いが改められた**（`approvals-github-rules` の「Auto-merge and merge queues」）。observe モードで最後に評価したプルリクエストでは、キューのコミットのチェックは中立で終わるのが普通で（GitHub は合格と数えます）、タイトルは **(observe mode)** で始まります。ポリシーの適用を始めた後にチェックを流し直さずにキューに入れると、ポリシーを満たさずにマージされうる、とも書かれました（これまでは「キューのコミットにチェックが付かず、必須なら待ち続けうる」でした）。「Merges without human review」にも、observe モードの中立のチェックが残った開いたプルリクエストが加わり、`approvals-pull-requests` の「Observe mode ended: not evaluated yet」からは「マージキューの」場合が外れました — [日本語](https://code.claude.com/docs/ja/approvals-github-rules#auto-merge-and-merge-queues) / [English](https://code.claude.com/docs/en/approvals-github-rules#auto-merge-and-merge-queues)
- **プロジェクトの設定の `defaultMode` の説明が改められた**（`permission-modes` の「Which mode a session starts in」）。`.claude/settings.json` か `.claude/settings.local.json` に置いた `"auto"` と `"bypassPermissions"` は効かず、そこに `"bypassPermissions"` を置いてほかの設定ファイルが `defaultMode` を設定していなければセッションは Manual のモードで始まる、という書き方になりました。「Eliminate permission prompts with auto mode」からは、`defaultMode: "auto"` がプロジェクトの設定にあるとターミナルのセッションがエラーなく Manual で始まる、という段落が外れています — [日本語](https://code.claude.com/docs/ja/permission-modes#which-mode-a-session-starts-in) / [English](https://code.claude.com/docs/en/permission-modes#which-mode-a-session-starts-in)
- **エージェントビューのパーミッションのモードの例が移り、ローカルネットワークの説明が改められた**（`agent-view` の「Permission mode」）。チェックインした設定が `acceptEdits` を求めるディレクトリーに plan モードのセッションから送ると plan モードで始まり、その `defaultMode` を `~/.claude/settings.json` に移すと `acceptEdits` で始まる、という例が手順の中に移りました。「Background sessions can't reach local-network hosts on macOS」は、ローカルネットワークの権限のないバックグラウンドのセッションで `connect: no route to host` で失敗しうる、macOS が尋ねたら **Allow** をクリックしてそのセッションにコマンドを走らせ直させる、という短い書き方になり、版の履歴の v2.1.198 の行は 3 つに分けられました — [日本語](https://code.claude.com/docs/ja/agent-view#permission-mode) / [English](https://code.claude.com/docs/en/agent-view#permission-mode)
- **フックの `shell` の `"bash"` の意味が明記された**（`hooks` の「Command hook fields」）。`"bash"` は Windows では Git Bash、macOS と Linux では `sh` でコマンドを走らせ、`"powershell"` は PowerShell で走らせます — [日本語](https://code.claude.com/docs/ja/hooks#command-hook-fields) / [English](https://code.claude.com/docs/en/hooks#command-hook-fields)
- **改名したプラグインの `not cached` の直し方が `/reload-plugins` になった**（`plugins/host-marketplace` の「Migrate users with a renames map」）。これまでは `/plugin install code-formatter@your-marketplace` をセッションで 1 回実行する、でした — [日本語](https://code.claude.com/docs/ja/plugins/host-marketplace#migrate-users-with-a-renames-map) / [English](https://code.claude.com/docs/en/plugins/host-marketplace#migrate-users-with-a-renames-map)
- **「routines」の名前が残る場所が絞られた**（`routines` の「Where the name routines still appears」）。サイドバーの **Routines**・**New routine** のボタン・ほかのラベルが残るのは「一部のアカウントのアプリ」から「サードパーティのプロバイダーを使う Desktop アプリの一部の版」になり、ボタンが **New routine** なら全ページのフォームに進む、という案内と、ページのタイトルの **New routine** は外れました — [日本語](https://code.claude.com/docs/ja/routines#where-the-name-routines-still-appears) / [English](https://code.claude.com/docs/en/routines#where-the-name-routines-still-appears)
- **MCP の `enabledMcpServers` と MCP のタスクの説明の補足**（`mcp`）。`enabledMcpServers` で `computer-use` をオンにするには `computer-use` の「Enable computer use」を見る、という案内になり、ツールの呼び出しが MCP のタスクになりうる条件にも、サーバーが呼び出しごとにタスクを始めるかを決める、と加わりました — [日本語](https://code.claude.com/docs/ja/mcp#disable-a-server-without-removing-it) / [English](https://code.claude.com/docs/en/mcp#disable-a-server-without-removing-it)
- **サーバー管理の設定の取得の待ちの説明が改められた**（`server-managed-settings`・`settings-reference` の `forceRemoteSettingsRefresh`）。キャッシュのない最初の起動で、起動時のサインイン以外の場合と 5 秒の待ちが切れた場合の説明は「開発者が、取得が続く間、設定が読み込まれて制限が効く前にセッションを使い始めうる」になりました。`forceRemoteSettingsRefresh` を未設定にしたときの説明からも 5 秒の待ちの文が外れ、`false` は「開発者が取得の成功の前にセッションを始めうる」になっています。承認が要る設定の一覧（「Security approval dialogs」）からは、`prependPlugins` か `appendPlugins` に挙げたマーケットプレイスのプラグインの項目が外れました
- **Agent SDK の上限の説明が「ターンが上限に達したとき」になった**（`agent-sdk/agent-loop`・`agent-sdk/configuration`・`agent-sdk/subagents`）。`maxBudgetUsd` の表では、上限に達すると新しいサブエージェントを拒み、走っているバックグラウンドのサブエージェントを止め、上限に達したターンが `error_max_budget_usd` で終わる、という書き方になりました
- Self-hosted runner: Changed: 走らせるものがないまま開き直したセッションを、`--release-idle-session-min` のほうが早ければその時点で手放すように。そうしたセッションを `ready_idle_sessions` のメトリクスが数えます
- Changed: 会話の警告・エラー・通知のほとんどが `∷` の印で始まるように。Claude の返答と見分けやすくなります（詳細はハイライト 5 参照）
- Changed: `claude plugin configure`・`claude plugin install --config`・`/plugin install` が、組織が塞いでいるプラグインのオプションを拒むように
- Changed: 保存したログインが別の組織のものであるとき、シェルの `CLAUDE_CODE_OAUTH_TOKEN` を使うセッションを `←` と `/background` が拒むように
- Changed: アンケートのようなプロンプトの上の数字のショートカットが、貼り付けたか履歴から呼び出した数字を無視するように（プロンプトにテキストとして残ります）
- Changed: Enterprise Admin Console の組織へのサインインが、コンピューターの管理の許可のルールと既定のモード、そしてコンソール側に設定がない限りステータスラインと MCP サーバーの一覧を保つように
- Changed: auto モードが操作を確かめられなかったとき、`claude -p` と SDK の実行が `is_error: true` と exit 1 で終わるように。`CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1` で元に戻せます（詳細はハイライト 5 参照）
- Changed: `allowedMcpServers` が Claude Code 自身の Artifacts のサーバーを塞がないように。`deniedMcpServers` と組織の Artifacts の設定は引き続き塞ぎます
- Changed: フルスクリーンのモードで、ターミナルのウィンドウを前面に出すクリックが、ポインターの下のタブ・エージェントの行・候補にも作用するように
- Changed: プロンプトを空にした直後か履歴を移動した直後でも、`←` の最初の押下でエージェントビューを開くように（2 回目の押下を求めない。詳細はハイライト 5 参照）
- Changed: セルフホストのランナーが、ホストが別のモデルのプロバイダーを求める・既定を plan か accept edits のモードにする・管理設定で auto モードを禁じる場合に、Anthropic のサービスにそれを伝えるように
- Changed: ダイアログの行数を減らした。テキストの欄に枠がなくなり、出力スタイルとテーマのメニューも小さくなりました
- [VSCode] Changed: 提案された diff。保存すると先にクリックしなくても編集を受け入れ、Claude のタブの横に Accept と Reject のアイコンがすぐ出ます
- [VSCode] Changed: パーミッションの要求が、開いているメニューを使い終えて最大 20 秒後でなくすぐ出るように（スクリーンリーダーを使っている場合を除く）
- [VSCode] Changed: `vscode://anthropic.claude-code/open` のリンクが、5,000 文字を超えるプロンプトをまた受け付けるように
- [VSCode] Changed: プラグインのインストールが、既定のない必須のオプションだけを尋ね、保存した後に再起動のバナーを出さないように
- [VSCode] Removed: 新しい見た目の、読み取りと検索のパーミッションのカードから、プロジェクトの外を読むことの警告を外した
- Improved: ターミナル・デスクトップアプリ・VS Code のセッションと `claude -p` のメモリーの使用
- Improved: ゲートウェイ・クラウドのプロバイダー・セルフホストのランナーでの auto モード。安全の確認が拒まれるか塞がれうるとき、Claude かセッションのエラーがそう言い、誰が直せるかを示します
- Improved: 途中で壊れたストリーミングの返答の検出。不完全な入力でツールの呼び出しが走ることが減ります
- Improved: サードパーティのプロバイダーで、またはテレメトリーか機能フラグをオフにしてコンパクションした後の MCP のツールの呼び出し。Claude がどのツールを読み込んでいたかを知り、読み込み直せます
- Improved: パスをクリックしたときに出るファイル。末尾までスクロールし、ctrl+x tab でキーボードからスクロールと閉じる操作ができ、返答のパスは開ける所にだけ下線が付きます
- Improved: mod のペイン。タブがスクロールの位置を保ち、収まらないタブを数え（`+5 more`）、テキストの欄にフォーカスがあっても PgUp と PgDn でスクロールします
- Improved: 別のターミナルの `claude plugin install` か SessionStart のフックでインストールしたプラグイン。開いているセッションが `/reload-plugins` なしで読み込めます
- Improved: 多くのダイアログのキーのヒント。順序と言い回しをそろえ、最初の Ctrl+C が 2 回目で何が起きるかを言います
- Improved: Remote Control や Team と Enterprise のクラウドのセッションを含むより多くのセッションで、auto モードが「yes」のような短い返答を Claude の質問と合わせて読むように
- Improved: パーミッションのプロンプトの間隔と言い回し。シェルのコマンドと plan モードでは短くなり、コマンドが分けて示されます
- Improved: Code Mode のスクリプトが MCP を多く呼ぶ長いフルスクリーンのセッションのメモリーの使用
- [VSCode] Improved: 新しい見た目。セッションのビューが VS Code 自身の一覧にならってタイトルバーに New session と New group を置き、ツールのテキストのほとんどは "Open in editor" からだけエディターで開きます

**バグ修正**

- 他の人も開けるのに、Claude とアーティファクトの公開のプロンプトがアーティファクトを非公開と呼ぶさらなる場合を修正
- `git status` が遅いフォルダーで、コンパクションの後に Claude が git のブランチと状態を失う問題を修正
- Claude の返答から左の余白ごとコピーした複数行のコマンドが、シェルモードで貼ると正しく走らない問題を修正
- 長い `!` のコマンドを貼った後、展開するためにもう一度貼ると 2 回走る問題を修正
- 構文の色付けがオフのとき、タブか何千もの小さなハンクを含む長い diff の表示で固まる問題を修正
- 起動が遅いだけのバックグラウンドのセッションが "Session not responding" で再起動される問題を修正
- worktree のセッションとサブエージェントが、`tests/eval` や `x/source` のようなパスかブランチを名指すコマンドを拒む問題を修正
- まだ開いているセッションをフォークした後、`/loop` などのセッション限りのスケジュールタスクが 2 回走る問題を修正
- Self-hosted runner: `--push-outcome-on-release` で git が push したブランチを拒むと、再開したセッションがブランチを得ない問題を修正（ローカルのブランチに push していないコミットがある場合を除く）
- 最初のプロンプトの前に Claude Code が強制終了されると、空の Remote Control のセッションがセッションの一覧に残る問題を修正
- セッションの名前が、ペルシア語・ウルドゥー語・ヒンディー語の単語と結合した絵文字を、ゼロ幅接合子か非接合子で分ける問題を修正
- 完了したエージェントを走らせ直さずに再開できるのに、クラウドとセルフホストのセッションが再起動の後にワークフローが失われたと Claude に伝える問題を修正
- プロセス内のチームメイトが自分の effort のレベルを持つとき、そのスピナーがリードの effort を示し、ターンの間のコンパクションがリードの effort で走る問題を修正
- git の `color.ui` か `color.diff` が `always` のとき、`/diff` がファイルの変更でなく "No diff content" を示す問題を修正
- 外部のエディター（Ctrl+G）を開いている間か Claude Code を中断（Ctrl+Z）している間、音声入力がオンのままになる問題を修正
- `--allowedTools` か `--tools` に古いツールの名前か素の `*` があると起動が止まり、一部の一覧で終了時に表示される再開のコマンドが拒まれる問題を修正（2.1.333 での退行）
- 使用上限に達したクラウドのセッションが、新しい通知ごとに拒まれる要求を送る問題を修正
- Terminal.app からアタッチしたバックグラウンドのセッションが、通知を送るときに Terminal の操作についての macOS のプロンプトを出す問題を修正
- Anthropic の Enterprise Admin Console で管理する組織の Amazon Bedrock のプロキシに `/login` した後、メッセージが拒まれる問題を修正。Claude Code が会話へ再起動できるようになりました
- トークンの更新が遅いと、`claude auth login` が新しいサインインを失う場合を修正
- macOS の computer use が、改行で終わる複数行のテキストを打てない問題を修正
- レポートを作れなかったとき、`/feedback`・`/bug`・`/share` が "Submitting report…" のまま止まり、打った内容を失う問題を修正
- Windows: Bedrock・Vertex・Foundry・ゲートウェイのサインインとテレメトリーがオフのとき、Git Bash で長い Bash のコマンドが途中で切れる問題を修正し、エラーの注記と一時フォルダーへの `cd` を改善
- Monitor の監視を待つために止まったバックグラウンドのサブエージェントが、監視が終わってもターミナルで起きない問題を修正
- VS Code・Claude Desktop・Remote Control から MCP サーバーにサインインすると、別のセッションが保存したまだ有効なサインインを消す問題を修正
- メール・メッセージ・カレンダーの招待にあなたのメールアドレスと SEC の Web サイトへのリンクが含まれると、Claude Code が MCP のツールでの送信を拒む問題を修正
- クラウドのセッションで、名前に英語以外の文字（報告.txt など）を含む添付のファイルを Claude が名前で認識しない問題を修正
- `/feedback` が答えのクリックを無視し、大きすぎる記録を送ろうとし、選んだものが外されたことを言わない問題を修正
- IDE の拡張機能とデスクトップアプリの読み取り専用の補助プロセスが、`/list-agents` と `claude agents` にセッションとして出て、誰も読まないメッセージを受け付ける問題を修正
- 負荷の高い Windows のマシンで Claude Code が終了したとき、コマンドが Claude Code より長く生き残ることがある問題を修正
- 一部のメニュー・ダイアログ・アンケートが、開いた直後に押したキーを無視する問題を修正
- フルスクリーンのモードで、エージェントのビューから戻る・`/tui` を使う・セッションを再開した後に、コンパクションより前のメッセージが消える問題を修正
- `/code-review` が一部の REVIEW.md のルールを飛ばす問題を修正（150,000 バイトを超える分、名前に角かっこか丸かっこを含むフォルダー、大きなリポジトリではときにすべてのフォルダー）
- `/plugin help` がコマンドの一覧を画面に残さずに閉じる問題を修正
- フルスクリーンのモードで、タブ・リンク・候補・エージェントの行が現れた直後か、一覧の "N more" を押した直後のクリックが無視される問題を修正
- 予期しないエラーの後に `/plugin tag` が "Preparing the tag…" で止まり、レポートの一部を Markdown として描く問題を修正
- 画面を描いた後に MCP サーバーが変わっていると、`/mcp` と `/plugin` の Enable・Disable・Clear authentication がおかしくなる問題を修正
- 記録の保存がオフのとき、`/desktop` が終了して会話を失う問題を修正。Claude Desktop が使わない起動のフラグも名指します
- Remote Control のセッションをテレポートすると、写すものがないと言わずに空のセッションを開く問題を修正
- 別の Claude Code のセッションが開いたターミナルで `claude` を走らせると、終了時に会話が失われる問題を修正
- デスクトップアプリの Code タブの読み取り専用のサイドチャットが、CLAUDE.md とルールのファイルがもうないと Claude に伝える問題を修正
- `/plugin` の使用のページがプラグインのスキルを外す問題を修正。スキルを並べ、スキルの一覧と同じようにコンテキストのコストを数えます
- 起動時にサーバーが 2 回目の要求をレート制限すると、MCP サーバーのスキル（ベータ）が消える問題を修正
- Claude の返答が始まる前に取り消したターンを、バックグラウンドのセッションが再起動の後にまた走らせる問題を修正
- LLM ゲートウェイの裏で、Artifact ツールのログインのエラーがセッションに要る認証情報を外すよう勧める問題を修正
- 韓国語・ロシア語などのキーボードがオンの Mac で、computer use が貼り付け・コピー・保存の代わりにテキストをすべて選択する問題を修正
- フルスクリーンのモードの外で、Claude の作業中に開いているスラッシュコマンドの画面の裏で Ctrl+R がプロンプトの履歴の検索を始める問題を修正
- バックグラウンドのサブエージェントが自分のコマンドかモニターを待っている間に "Claude is waiting for your input" の通知が出る問題を修正（anthropics/claude-code#98373）
- 再起動の後に前のメッセージがまた走ると、クラウドのセッションが最後のコンパクション以降のメッセージを失う問題を修正
- API が advisor のモデルを拒むと、すべてのメッセージで会話が失敗する問題を修正。要求は advisor なしで再試行します
- 服薬や授乳のような時刻付きの記録を取る新しく作ったアーティファクトのページが、記録の時刻でなくページを読み込んだ時刻を保存する問題を修正（前に作ったページはそのままです）
- 最新の Opus のモデルが有効でないとき、ヘッドレスの実行で Amazon Bedrock（Mantle）の `--model default` が失敗する問題を修正
- ファイルの名前に角かっこか星を含むと、クラウドと `claude remote-control` のセッションの編集の diff が別のファイルの変更を示す問題を修正
- `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` を設定するとターミナルのタイトルが出ない問題を修正。タイトルはそれぞれモデルの要求を 1 回使い、`CLAUDE_CODE_DISABLE_TERMINAL_TITLE` で止められます（anthropics/claude-code#106307）
- VS Code のターミナルの Claude Code が、ウィンドウの再読み込みの後にエディターと切れたままになり、再読み込みか `/clear` の後に新しいエディターのエラーを受け取らなくなる問題を修正
- 思考のモードの選択画面で Ctrl+C を 2 回押すと、画面を閉じずに Claude Code が終了する問題を修正
- 安全の確認が走れないとき、VS Code・デスクトップアプリの Code タブ・バックグラウンドのエージェントで auto モードが操作を拒む問題を修正。Claude はそのほとんどの承認を求めます
- Enterprise Admin Console の組織の Claude apps gateway にサインインする人で、支出の上限の警告と `/usage` の上限が出ない問題を修正
- 言語の設定に地域を含む（"Português (Brasil)" や "Brazilian Portuguese" など）と、音声入力が英語に戻る問題を修正
- computer use をオフにしたことを保存できなかったとき、`/plugin` がそれを言わない問題を修正
- `/plugin` でマーケットプレイスを外すと、外すのが拒まれたのにそのプラグインがオフになる、または確認に挙がっていないプラグインがアンインストールされる問題を修正
- フックがまだ走っていて mod が描き直すと、mod のボタン・リンク・欄・一覧への押下・入力・選択が失われる問題を修正
- Claude がフォルダーを移った後、返答のファイルのパスをクリックすると "File could not be read" と出る問題を修正
- 会話の前のメッセージが印を付けられたために、後のメッセージが塞がれる多くの場合を修正
- 長いメッセージの深い所で始めた記録のビュー（`ctrl+o`）の検索をやめるとクラッシュする問題を修正
- フルスクリーンのモードの記録の検索が、一致を報告しながらそこへスクロールしないことがある問題を修正
- [VSCode] 送信に失敗したとき、セッションのアンケートが打ったメモを失い、それに礼を言う問題を修正
- [VSCode] パーミッションのカード・メッセージ欄・diff のアイコン・MCP サーバーや Manage plugins などのダイアログがキーかクリックを無視する多くの場合を修正
- [VSCode] コマンドの出力・diff・パーミッションのカードで、普通のテキスト（色、`wsl.exe` のテキスト、改行、新しい見た目ではタブと曲がった引用符）がコードとして出るか異常として印が付く問題を修正
- [VSCode] リモートのウィンドウでタブを切り替えた後、そして新しい見た目では Claude の作業中にメニューを閉じた後か Open diff からすぐ戻った後に、入力がメッセージ欄に届かない問題を修正
- [VSCode] 信頼しないと選んだフォルダーで保存したセッションが隠れ、クラッシュのエラーがログの末尾を欠く問題を修正
- [VSCode] 忙しいチャットのパネルを移すか再読み込みした後、一部のセッションで "Loading…" が数秒残る問題を修正し、忙しいマシンで VS Code の起動中にセッションの一覧が早く読み込まれるように
- [VSCode] 主に新しい見た目で、一部のセッションのパネルの一部（ツールの行、リンクのツールチップ、止めたコマンドの出力、バックグラウンドのエージェントの手順）が欠ける問題を修正
- [VSCode] SoX か arecord で音声入力をすぐ止めて始め直すとマイクがオンのままになり、一部の Mac で最初のウィンドウにボタンがない問題を修正
- [VSCode] 質問の "Other" の欄で Escape が効かず、diff のタブで編集を変えたことを編集のカードが言わない問題を修正
- [VSCode] 組織のゲートウェイへのサインインがないことのエラーが、パネルでは始められない `/login` を勧める問題を修正し、組織の設定を読み込めないときに "Try again" を加えた
- [VSCode] パーミッションのプロンプトに答える・会話をクリックする・Find を使う・ダイアログを閉じた後に、送っていないメッセージのカーソルが先頭に飛ぶ問題を修正
- [VSCode] 編集で選択した行が動いた後、エディターのタブのチャットが選択の古い行番号を送る問題を修正
- [VSCode] ログインの更新中にウィンドウかタブを再読み込みするか閉じると、Windows でサインアウトされるほとんどの場合を修正
- [VSCode] セッションに戻ったときの待っているプロンプトや、保存したセッションの読み込み中に送られた返答をスクリーンリーダーが読み落とし、一部のリンクを押すと VoiceOver がパネルを離れる問題を修正
- [VSCode] サイドバーから開いたクラウドのセッションの読み込み中に、空のチャットが出る問題を修正
- [VSCode] ripgrep がないかタイムアウトするとき、@ メニューに打った後でファイルの検索が積み重なって CPU を使い続ける問題を修正
- [VSCode] 新しい見た目で、ラベルにコード・アドレス・かっこを含む図がソースのまま出る問題を修正
- [VSCode] Windows で、US International のキーボードの引用符のようなデッドキーの後に Enter を押すと、メッセージの最後の文字が失われる問題を修正
- [VSCode] クリックしたセッションがセッションの一覧の先頭に飛ぶ問題を修正

**その他**

- **mod の記録の行から `●` が外れた**（`plugins/mods/api`・`plugins/mods/events`）。`$.ui.log(text)` の行と、ツールの前に出る行の例は `● my-mod: …` から `my-mod: …` になりました。`plugins/mods/events` からは「ツールは mod がない場合と同じように走る」、`plugins/mods/create` からは「イベントとメソッドは版ごとに変わりうる」という 2 つの文が外れています
- **Agent SDK の例の書き換え**（`agent-sdk/quickstart`・`agent-sdk/user-input`）。クイックスタートの `allowedTools` / `allowed_tools` の例から `Edit` が外れ（`permissionMode: "acceptEdits"` はそのまま）、ツールの承認の例は Bash のコマンドが `rm ` で始まるかを見るようになり、ユーザーが断ると `User declined` で拒む分岐が加わりました
- **OpenTelemetry の送り先の例が `https` になった**（`agent-sdk/observability`・`monitoring-usage`）。`OTEL_EXPORTER_OTLP_ENDPOINT` の例が `http://collector.example.com` から `https://collector.example.com` になりました
- **CLAUDE.md の読み込みの言い回し**（`features-overview`・`agent-sdk/agent-loop`・`memory`・`env-vars`）。「各ファイルの全内容」は「各ファイルの内容」になり、`memory` からは「起動時に読み込む CLAUDE.md は 4 MiB 以下なら全体を Claude が得る」という文が外れました（4 MiB を超えるファイルは飛ばす、は残っています）。`env-vars` の `CLAUDE_CODE_DISABLE_AUTO_MEMORY` の `0` の説明からは `--bare` のモードが外れました
- **そのほかの言い回しの整理**: `model-config`（2 つの写し。`claude --safe-mode` の説明が `debug-your-config` の「Test against a clean configuration」へのリンクになった）、`hooks-guide`（「Combine results from multiple hooks」が、複数の `PreToolUse` のフックが同じ呼び出しに判断を返すと最も厳しいものが当たる、という短い書き方になり、すべてのフックが走りきる・`additionalContext` をまとめる、という文が外れた）、`agent-sdk/typescript`（`applyFlagSettings()` で `model` を渡すと `setModel()` と同じ、という文の削除）、`approvals-policy`（`nested: inherit` のルールの扱いを決定するポリシーファイルの説明から規則の説明へ移した）、`sessions`（バックグラウンドのセッションがフラグを保つ、という文の削除）、`prompt-caching`（MCP の設定の編集だけではキャッシュは変わらない、という段落の削除）、`hooks`（「Workspace trust」のリンクの文の分割）、`errors`（「Prompt is too long」の前置きと、必須のプラグインの案内のリンクの文言）、`plugins/org`・`plugins/loading`（言い回し）、`permission-modes`（保護されたディレクトリーとファイルの一覧を「次のものを含む」に）などです
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月03日 20:31:30 UTC から 2026年12月04日 23:18:04 UTC に替わったほか、`desktop` の「External browsing settings also apply to Cowork and chat」と `settings-reference` の「`allowedAdminConsoleOrgUUIDs`」の 2 つの見出しが加わりました（7,059 行から 7,061 行）。どちらも `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しも、この 2 つが加わっただけです（6,474 から 6,476）。

**参考リンクについて**: 日本語版は、差分に現れた 46 ページ（changelog を除く）の HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・メッセージなど。base と head の `llms-full.txt` で数が違うもの）が英語版と同じだけあるかです。本サマリでリンクした節については、新しい見出しの id（`#external-browsing-settings-also-apply-to-cowork-and-chat`・`#allowedadminconsoleorguuids`）が日本語版にもあり、`v18.33141.0`・`v2.1.336`・`v2.1.337`・`Partly applied sources`・`allowedAdminConsoleOrgUUIDs`・`browserExternalPageTools`・`disableBrowserExternalNavigation`・`forbidden`・`Origin`・`Nothing reads the output any more`・`CLAUDE_CODE_RETRY_WATCHDOG_MAX_SUBAGENT_MODEL_LIMIT_WAIT_MS`・`Could not compact`・`open({ argv: ['cat'] })`・`v7.37095.0`・`/reload-plugins` などの数も英語版と一致しました。字句の数で判断できない節（`computer-use` の **Turn on computer use?** の手順、`channels-reference` の DNS リバインディングのコメント、`skills` の auto モードの項目、`hooks` の `shell` の説明、`agent-sdk/typescript` の `allowDangerouslySkipPermissions`、`claude-apps-gateway-deploy` の 3 段階の手順、`routines` のサードパーティのプロバイダーの項目、`agent-view` のローカルネットワークの説明）は日本語版の本文で確かめたので、本サマリでリンクした節にはすべて日本語版を付けています。日本語版を確かめていない節（`agent-sdk/agent-loop`・`agent-sdk/quickstart`・`agent-sdk/user-input` のコード例、`server-managed-settings` の取得の待ちの説明など）にはリンクを付けていません。`managed-settings` の「Read the source in /status」の HTML の id は `#read-the-source-in-/status` です。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-03.md](./archives/latest/2026-12-03.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-03.md](./archives/latest-detail/2026-12-03.md)

<!--
base_commit: 01cca93b9814f8c517ac6b36da9437d1b1e2ee64
head_commit: 52b8e625f0f492bcb258487e6afa0601831f900c
generated_at_full: 2026-12-05T15:06:42+09:00
-->
