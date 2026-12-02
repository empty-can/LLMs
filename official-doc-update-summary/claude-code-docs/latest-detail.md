---
対象期間: 2026年11月30日 〜 2026年12月01日
作成日: 2026-12-01
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、1M のコンテキストウィンドウを持つ現行のモデルで自動コンパクションの既定が 400K トークン付近になったことと、`claude mcp add --web` でターミナルから claude.ai のコネクターを足す手順が中心です。使用量のレポートを claude.ai の Project ごとにまとめる `attributionProject` の設定が載り、CLI のコンピューターの使用は「Team と Enterprise では使えない」という記述に戻り、サーバー管理設定を承認ダイアログなしで適用する条件も明記されました**。差分に現れたのは 87 ページ（changelog を含む）で、このうち `desktop`・`mcp`・`settings-reference`・`model-config` の 4 ページが 50 行以上変わった大幅更新です（`voice-dictation` と `plugins/security` は `llms-full.txt` の中で位置が移ったため生の差分が大きく出ていますが、内容が変わったのは `voice-dictation` の 1 段落だけです）。changelog には v2.1.334（283 項目）が加わりました。新規ページと新着情報のページはなく、`slack`（Claude Code in Slack）が `llms.txt`・`llms-full.txt`・見出しマップから外れました（URL は 221 から 220）。`llms-full.txt` の生の差分は追加 1,560・削除 776 で、総行数は 137,973 行から 138,757 行になりました。

主要なものを以下に挙げます。

1. 現行の 1M のモデルでは、自動コンパクションの既定の `auto` が 400K になり、セッションは約 367K トークンでコンパクションするようになった（Claude Code v2.1.334 以降）。1M のまま使う方法、1 回だけ出るプロンプトの答え方、400K を超えて走る場合の 3 つの h4 が載った
2. `claude mcp add --web <name> <url>` で、リモートの MCP サーバーを claude.ai のアカウントのコネクターとして足す手順が載った（Pro・Max・Ultra は v2.1.330 以降、Team と Enterprise は v2.1.332 以降）。Team と Enterprise での進め方と、28 行のメッセージの表も付いた
3. 使用量のレポートで Claude Code の使用を claude.ai の Project ごとにまとめる `attributionProject` と、組織の既定を決める管理設定の `attributionProjectPolicy` が載った（v2.1.305 以降）
4. CLI のコンピューターの使用が、前回の「Team と Enterprise の組織にも順に広がっている」から「Team と Enterprise のプランでは使えない」に戻り、`feature-availability` の表の Team と Enterprise の列も ✗ に戻った
5. サーバー管理設定の承認ダイアログについて、Claude Code v2.1.315 以降は、Team か Enterprise の claude.ai のログインで `api.anthropic.com` から取得するなどの条件を満たすと、ダイアログを出さずに適用することが明記された
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**1M のモデルの自動コンパクションが既定で 400K 付近になった**](#1-1m-のモデルの自動コンパクションが既定で-400k-付近になった):  
  `model-config` に h4「Compaction near 400K on a 1M model」「Answer the one-time 400K prompt」「Sessions that run past 400K by default」ができました。現行の 1M のモデルでは既定の `auto` の窓が 400K になり、約 367K トークンでコンパクションします（Claude Code v2.1.334 より前は 1M）。`/autocompact 1M` や管理設定の `modelSettings` で 1M に戻す方法も載っています
2. [**ターミナルから claude.ai のコネクターを足す手順が載った**](#2-ターミナルから-claudeai-のコネクターを足す手順が載った):  
  `mcp` に h3「Add a connector from your terminal」ができ、`claude mcp add --web` でリモートの MCP サーバーを claude.ai のアカウントのコネクターとして足す 4 つの手順が載りました。h4「Add a connector on a Team or Enterprise plan」と、28 行の h4「Messages from `claude mcp add --web`」も加わっています
3. [**使用量のレポートを claude.ai の Project ごとにまとめる設定が載った**](#3-使用量のレポートを-claudeai-の-project-ごとにまとめる設定が載った):  
  `settings-reference` に `attributionProject`（どのファイルにも書ける）と `attributionProjectPolicy`（管理設定のみ）の h3 ができました。v2.1.305 以降、Project のタグを有効にした組織の使用量のレポートで、Claude Code の使用を claude.ai の Project の下にまとめます。送る条件、値の決まる順、起動時の行の直し方の h4 も付いています
4. [**CLI のコンピューターの使用が再び Team と Enterprise の対象外になった**](#4-cli-のコンピューターの使用が再び-team-と-enterprise-の対象外になった):  
  `computer-use` の冒頭の注記が「Pro・Max・Ultra のプラン向け。Team と Enterprise のプランでは使えない」に戻りました。前回加わった「対象の Team と Enterprise の組織に順に広がっている（v2.1.332 以降、Owner がオンにする）」は外れ、`feature-availability` の表の Team と Enterprise の列も「Owner-enabled, rolling out」から ✗ に戻っています
5. [**サーバー管理設定を承認ダイアログなしで適用する条件が載った**](#5-サーバー管理設定を承認ダイアログなしで適用する条件が載った):  
  `server-managed-settings` の「Security approval dialogs」が、Claude Code v2.1.315 以降はダイアログを出さずに適用する場合がある、という書き方になりました。Team か Enterprise の claude.ai のログインで `api.anthropic.com` から取得し、`forceLoginOrgUUID` が未設定かそのログインの組織を含むときです。承認が要る設定にはプラグイン（`prependPlugins`・`appendPlugins`）が加わりました
<!-- light:highlight-list:end -->

## 1. 1M のモデルの自動コンパクションが既定で 400K 付近になった

**`model-config` の「Default auto-compact thresholds」の下に h4 が 3 つできました。** 既定では、セッションはモデルごとに Anthropic が費用と性能のために調整する auto-compact の窓 `auto` を使い、ネイティブの 1M のコンテキストウィンドウを持つ現行のモデルでは `auto` が 400K です。コンパクションが早く走ると後の要求が小さくなり、長いセッションのトークンが減る、と述べます。一覧の項目も、これらのモデル（Fable のモデル・Sonnet 5 以降・Haiku 5.5・Opus 4.7 以降）は「既定で約 967K トークンでコンパクションする」から「既定で 400K 付近、場合によってはもっと後でコンパクションする」になり、「Haiku 5.5 context window and pricing」の段落も同じに改められました。

- **「Compaction near 400K on a 1M model」**: `This session is on auto, which now autocompacts near 400k tokens instead of 1m to lower the cost of long sessions. To opt out, run /autocompact 1m.` のような通知が出たら、セッションは 400K の `auto` です。そのときコンパクションは約 367K トークンで走り、ステータスラインの `used_percentage` は 1M 全体に対して数えるので約 37% になります。推奨の設定は `auto` で、1M をまるごと使うには次のようにします
  - **今のモデルで 1M を使う**: セッションで `/autocompact 1M` を実行します。自分のマシンでは、その大きさがそのモデルの版の後のセッションにも保存され、コンパクションは約 967K トークンで走ります
  - **組織で 1M を保つ**: 管理設定に、1M のモデルの版ごとに `"claude-opus-5-5": { "autoCompactWindow": 1000000 }` のような `modelSettings` の項目を加えます。管理の項目は開発者が保存した大きさを置き換えますが、開発者は `--autocompact` や `CLAUDE_CODE_AUTO_COMPACT_WINDOW` で上書きできます。Desktop アプリを使うコンピューターに管理設定がまだなければ `parentSettingsBehavior` を `"merge"` にし、Windows で WSL を使うなら WSL のセッションも許可します
  - **クラウドのセッションで 1M を使う**: 今のクラウドのセッションには `/autocompact 1M` を実行します。1 つのリポジトリの後のセッションには同じ `modelSettings` の項目を `.claude/settings.json` にコミットし、すべてのモデルに当てるならクラウドの環境の変数に `CLAUDE_CODE_AUTO_COMPACT_WINDOW=1000000` を加えます。プロジェクトのスレッドは独自の窓を保ちます
  - そのほか、放置した会話は設定した大きさより下でもコンパクションしうるので、防ぐにはアイドルのコンパクションをオフにします。セッションの窓は値なしの `/autocompact` で確かめ、新しいモデルに切り替えたら確かめ直します（今後のモデルでは別の窓になりうる）
- **「Answer the one-time 400K prompt」**: **Autocompact now defaults to 400k tokens** という題のプロンプトが出たら、どのネイティブの 1M のモデルを 400K の `auto` にするかを選びます。**Apply (all models)** はそれらを `auto` にして保存した大きさを失い、現在のモデルだけの **Apply** はそのモデルを `auto` にして、ほかのモデルは保存した大きさを保つか、`auto` だったものは 1M が保存されます。**Keep** は保存した大きさを保ち、`/model` の一覧で `auto` だったモデルに 1M を保存しますが、後に出る版には保存した大きさがありません。閉じれば何も変わらず、`auto` のモデルは 400K 付近でコンパクションします。クラウドのセッションでは答えはそのセッションに限られ、後から変えるには `/autocompact 1M` か `/autocompact auto` を実行します
- **「Sessions that run past 400K by default」**（HTML の id は `#sessions-that-run-past-400k-on-auto`）: 次の場合は窓が 400K より大きく、コンパクションの前に 400K を超えて走りえます。要求ごとに約 180K トークンを超えるシステムプロンプト・ツール・指示のファイルを送る（その会話だけ引き上げ）、すでに 400K を超えた会話を `claude --resume` などで再開して始める（コンパクションするまで 1M）、Desktop のスケジュールタスク・クラウドのスケジュールタスク・セルフホストの環境のセッション（1M）、v2.1.334 より前の Claude Code（1M）です。`Raised this conversation's auto-compact window` の通知が出たら、窓を小さくするより、ツールを減らすか指示のファイルを短くするよう述べます

**関連するページも「上限に近づいたら」から「auto-compact の窓に近づいたら」の書き方に改められました。**

- **`env-vars`**: `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` は、クラウドのセッションの外のネイティブの 1M のモデルでは既定の窓を 1M にする、と加わりました。既定より大きい値は「無視される」から「既定のしきい値で止まる」になっています。`DISABLE_AUTO_COMPACT` からは「コンテキストの上限に近づいたとき」が外れました
- **`claude-apps-gateway-config` の「Context window in terminal sessions」**: `/login` でサインインしたターミナルのセッションは、既定でモデルに合わせた窓（現行のモデルでは 400K）の付近でコンパクションします。v2.1.334 より前は約 967K だった、と版の一覧に加わり、窓をまるごと使うには組織の `modelSettings` の項目をポリシーの `cli` のブロックに置く、とあります
- **`context-window`**: 自動のコンパクションは「auto-compact の窓」に近づいたときに走り、`/autocompact` の項目は「早く、または遅く」コンパクションする、になりました。1M のモデルで早すぎるコンパクションを避けるには新しい h4 を見るよう案内が加わっています
- **書き方の改め**: `settings-reference` の `autoCompactEnabled` と `autoCompactWindow`、`glossary` の Compaction、`how-claude-code-works`、`costs`、`best-practices`、`agent-sdk/agent-loop`、`sub-agents` の「Auto-compaction」、`llm-gateway-protocol` の `x-claude-code-compaction` のヘッダーが、どれも auto-compact の窓を基準にした書き方になりました

changelog の v2.1.334 にも、auto-compact のモデルごとの `auto` の設定を、現行の 1M のモデルのほとんどで 400K 付近にした（`-p` と SDK の実行も対象。順に提供中で、サードパーティのプロバイダーかテレメトリーがオフなら今オン）、`/config` に Auto-compact window の行を加えた、という項目があります。

- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#compaction-near-400k-on-a-1m-model)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model)

## 2. ターミナルから claude.ai のコネクターを足す手順が載った

**`mcp` の「Use MCP servers from claude.ai」の下に h3「Add a connector from your terminal」ができました。** `claude mcp add --web` に自分で決めた名前とサーバーの `https://` のアドレスを渡すと、リモートの MCP サーバーを claude.ai のアカウントのコネクターとして足せます。claude.ai のログインと、Pro・Max・Ultra のプランでは Claude Code v2.1.330 以降、Team と Enterprise のプランでは v2.1.332 以降が要ります。コネクターは claude.ai のアカウントに置かれるので Claude Code の設定は変わらず、設定に足したりスコープ・ヘッダー・OAuth を決めたりするなら `claude mcp add --transport http` を使います。

1. **コマンドを実行する**: 例は `claude mcp add --web notion https://mcp.notion.com/mcp` で、アドレスに `?` か `&` があれば引用符で囲みます。たいていブラウザーで claude.ai が開き、SSH の上などで開かなければ表示されたリンクを開きます。Claude Code がサインインしているのと同じアカウントと組織を使います。`already connected` か `needs no sign-in from you` と出たら手順 4 へ進み、Claude が代わりに実行した・入出力をパイプした・クラウドのセッションのときはリンクを出して終わるので、手順 2 をしてから手順 4 へ進みます
2. **claude.ai で仕上げる**: コマンドが次のどれをするかを示します。**Click Connect**（アドレスが Anthropic Directory の検証済みの掲載に一致した。コネクターは打った名前でなく掲載の名前になる）、**Add the connector, then connect it**（一致しなかった。フォームで名前とアドレスを確かめ、信頼できるサーバーか確かめてから足す）、**Finish connecting**（そのアドレスのコネクターがすでにアカウントにある）です
3. **終わるのを待つ**: コマンドは作業の間 claude.ai を確かめ、コネクターがつながると自分で終わります。すぐ確かめるには Enter を押し、待つのは最大 10 分です
4. **ツールを読み込む**: 開いているセッションで `/reload-plugins`（コネクターも読み込み直す）を実行するか新しいセッションを始め、`/mcp` で一覧にあるかを確かめます。アカウントから外すのは claude.ai/customize/connectors で、`claude mcp remove` では外せません

その下に h4 が 2 つあります。

- **「Add a connector on a Team or Enterprise plan」**: Team と Enterprise では Owner が組織のコネクターを足し、メンバーがつなぎます。コマンドはアドレスを組織のコネクターとディレクトリーと照らし、手順 2 の代わりに、組織が足したコネクターならサインインするか claude.ai/customize/connectors でつなぎ、組織がまだ足していない検証済みの掲載なら **Request** を押すか Owner に頼み（待っているコマンドで Enter を押すと `claude.ai doesn't list` で終わる）、そのほかのアドレスや `Claude Code couldn't check this address` ならコマンドは止まるので、Owner に **Organization settings > Connectors** で足してもらってから実行し直します
- **「Messages from `claude mcp add --web`」**（HTML の id は `#messages-from-claude-mcp-add-web`）: メッセージの一部とすることを並べた 28 行の表です。`--web` は機能フラグの取得が要るので、取得をオフにしているかサードパーティのプロバイダーや Claude apps gateway では `--transport http` で設定に足す、`That address looks like it has a secret` なら秘密を外す、`Your organization manages this computer's MCP servers` なら管理者に管理の設定へ加えてもらう、`MCP server has the same address` なら対話のセッションは設定のサーバーを使い続けるので、コネクターを使うにはそのサーバーを外すかオフにする、などです

あわせて、「Use MCP servers from claude.ai」の「Team と Enterprise では管理者だけがサーバーを足せる」が「Owner が組織のサーバーを足せる」になり、ターミナルから始める案内が加わりました。`cli-reference` の CLI のコマンドの表にも `claude mcp add --web <name> <url>` の行ができ、`env-vars` の「Features that need feature-flag fetching」の一覧にも加わっています。

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#add-a-connector-from-your-terminal)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#add-a-connector-from-your-terminal)

## 3. 使用量のレポートを claude.ai の Project ごとにまとめる設定が載った

**`settings-reference` の「Privacy and telemetry」に h3「`attributionProject`」ができました。** このキーを設定すると、組織の使用量のレポートが自分の Claude Code の使用を claude.ai の Project の下にまとめます。Claude Code v2.1.305 以降が要り、Project ごとの報告は Project のタグ（組織が claude.ai の Project に付けるタグ）を有効にした組織だけで使えます。設定の索引の表にも 2 つのキーの行が加わりました。

- **送る条件**: claude.ai のアカウントでサインインしている、Claude Code が Anthropic の API のプロバイダーそのものを使う（LLM のゲートウェイ・Claude apps gateway・独自の `ANTHROPIC_BASE_URL`・Amazon Bedrock・Claude Platform on AWS・Google Cloud の Agent Platform・Microsoft Foundry ではない）、クラウドのセッションではない、`CLAUDE_CODE_ATTRIBUTION_HEADER` が `0` でない、のすべてを満たすセッションだけです
- **値**: アドレスの `/project/` の後が UUID の Project はその UUID を、新しい版のプロジェクトは `/project/` の後の `chan_` で始まる ID（疑問符の前まで。v2.1.318 以降）を使います。`~/.claude/settings.json` の例が載っており、対話のセッションでは起動時に `This session names claude.ai Project 4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13 for usage reports (~/.claude/settings.json)` のような行が出ます（`claude -p` と SDK の実行では出ない）。Claude Code は値の形しか確かめないので、UUID が出たら Project のアドレスと比べます
- **スコープ・型・既定**: どのファイルにも書け、型は Project の UUID か ID（Claude apps gateway では請求のグループ）の文字列で、既定は未設定です（管理者が `attributionProjectPolicy` で組織の既定を決めていればそれ）。リポジトリの設定ファイルから使うには、そのフォルダーかその上のフォルダーを信頼している必要があり、`claude -p` と SDK の実行は信頼がすでにある場合だけ読みます

その下に h4 が 3 つあります。

- **「Usage through a Claude apps gateway」**: 使用量のレポートは Claude apps gateway の使用を Project ごとに示せません。管理者が `admin.billing_group_tag` を設定していれば、`attributionProject` に自分の IdP のグループを設定して支出をその請求のグループに記録できます（ゲートウェイと自分のマシンの両方で v2.1.327 以降）。ゲートウェイは `CLAUDE_CODE_ATTRIBUTION_HEADER` が `0` でも値を受け、転送の前に外します
- **「Which source sets the Project」**: 複数の場所が Project を名指すときは、有効な値を持つ最初のものを送ります。順は、環境変数 `CLAUDE_CODE_ATTRIBUTION_PROJECT`、`attributionProject` を設定した最も優先度の高い設定ファイル（その値が不正なら下のファイルを飛ばして組織の既定へ）、`attributionProjectPolicy` の組織の既定です
- **「Fix startup line problems in an interactive session」**: 行に `ignored the invalid` とあれば名指した値を直し、`No claude.ai Project for usage reports` で始まれば Project の UUID か ID を取り直し（管理者に頼むよう言われたら管理設定か組織の既定を直してもらう）、行が出なければ版と送る条件と値の出どころを確かめます

**h3「`attributionProjectPolicy`」もできました。** 組織の使用量のレポートの既定の Project を決める管理設定で、`attributionProject` と同じ条件で、先の出どころに有効な値がなければ送ります（v2.1.305 以降）。`default` の 1 つのフィールドを持つオブジェクトで、ユーザー・プロジェクト・ローカルの設定、`--settings`、Windows のユーザーが書ける HKCU のレジストリーにあれば警告して無視します。

`env-vars` にも `CLAUDE_CODE_ATTRIBUTION_PROJECT`（起動の環境で設定し、`attributionProject` と組織の既定より優先する）の行が加わり、`settings-reference` の「Variables Claude Code ignores in `env`」には、この変数は起動の環境からしか読まず、どのファイルの `env` でも無視する（設定ファイルでは `attributionProject` を使う）、と加わりました。

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#attributionproject)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#attributionproject)

## 4. CLI のコンピューターの使用が再び Team と Enterprise の対象外になった

**`computer-use` の冒頭の注記が、「コンピューターの使用は macOS で Pro・Max・Ultra のプラン向けのリサーチプレビュー。Team と Enterprise のプランでは使えない」になりました。** 前回の取り込みで加わった「対象の Team と Enterprise の組織にも順に広がっている（Claude Code v2.1.332 以降が要り、Owner がオンにする）」という文は外れています。トラブルシューティングの「`computer-use` doesn't appear in `/mcp`」からも、Team か Enterprise では v2.1.332 以降が要る、それでも出なければ組織とロールで使えるかを Owner に尋ねる、という文が外れました。

- **`feature-availability`**: プランごとの表の「Computer use (CLI)」の行は、Team と Enterprise の列が「Owner-enabled, rolling out」から ✗ に戻りました。Claude のサブスクリプションが要る機能の一覧の項目にも「Pro, Max, and Ultra plans」が付き直しています
- **理由**: 変わった理由は原文に書かれていません。changelog の v2.1.334 にもこれにあたる項目はありません

前回のサマリ（ハイライト 4）で取り上げた Team と Enterprise への拡大の記述は、今回の取り込みの時点では原文から外れています。

- [Claude に CLI からコンピュータを使用させる - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/computer-use)
- [Let Claude use your computer from the CLI - Claude Code Docs (English)](https://code.claude.com/docs/en/computer-use)
- [機能の利用可能性 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/feature-availability#availability-by-subscription-plan)
- [Feature availability - Claude Code Docs (English)](https://code.claude.com/docs/en/feature-availability#availability-by-subscription-plan)

## 5. サーバー管理設定を承認ダイアログなしで適用する条件が載った

**`server-managed-settings` の「Security approval dialogs」の冒頭が書き直されました。** 承認ダイアログを出せる対話のセッションでも、Claude Code v2.1.315 以降は、次の両方を満たすとダイアログを飛ばして届いた設定を尋ねずに適用します。

- `/login` か `claude auth login` で保存した Team か Enterprise の claude.ai のログインで、`api.anthropic.com` から設定を取得する
- マシンの MDM のポリシーか管理設定のファイルの `forceLoginOrgUUID` が未設定か、そのログインの組織を含む

ほかの対話のセッション（API キー、`CLAUDE_CODE_OAUTH_TOKEN` の変数、Claude apps gateway のサインインで取得するセッションなど）では、承認が要る設定を適用する前に尋ねます。文書が「ダイアログが出る」と言うのはこれらのセッションのことだ、と断っています。

- **承認が要る設定**: 一覧に「Plugins」（`prependPlugins` か `appendPlugins` の設定に挙げたマーケットプレイスのプラグイン）が加わりました。拒むと Claude Code が終了するのはこれまでどおりです
- **通知**: `Your organization may apply global configuration to Claude Code` と出たら、Team と Enterprise の利用者向けの通知なので作業を続けてよい、と加わりました。`errors` の索引の表にもこのメッセージの行ができています
- **承認の記録**: 保存した claude.ai のログインでサインアウトと再サインインをしたときの扱いの説明は、「承認を尋ねるセッション（v2.1.315 より前など）での話」と限られました。環境変数の承認も「承認を尋ねるセッションでは」という書き方になっています
- **そのほか**: 「Verify settings delivery」は、利用者に再起動して `/permissions` を実行してもらい、管理の許可のルールが効いているかを確かめる、だけになりました。Anthropic のプロファイルやフェデレーションの資格情報は、管理設定の `env` ではなく `claude` を起動するシェルかサービスで `ANTHROPIC_PROFILE`・`ANTHROPIC_CONFIG_DIR`・フェデレーションの変数を設定する、という段落に替わっています

ほかのページも合わせて改められました。`managed-settings` の「Where and when a policy applies」は、承認が要る変更は Claude Code が尋ねるときは承認を待ち、ダイアログを飛ばす対話のセッションでは尋ねずに適用する、になりました。`plugins/host-marketplace` の表のサーバー管理設定の行も同じ書き方になり、`claude-directory` には、承認したか尋ねずに適用したサーバー管理設定のハッシュを組織かゲートウェイごとに持つ `remote-settings-consent.json` の行が加わりました。`claude-apps-gateway-config` の、ダイアログの前に承認を求める設定の一覧は「次のような設定」という書き方になっています。

- [サーバー管理設定を構成する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/server-managed-settings#security-approval-dialogs)
- [Configure server-managed settings - Claude Code Docs (English)](https://code.claude.com/docs/en/server-managed-settings#security-approval-dialogs)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` からは `slack`（Claude Code in Slack）の行が外れ、URL は 221 から 220 になりました。`llms-full.txt` の `Source:` の行は 226 から 225、固有のページは 221 から 220 です）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Desktop application**](#1-desktop-application) ([日本語](https://code.claude.com/docs/ja/desktop#ask-claude-to-open-another-session) / [English](https://code.claude.com/docs/en/desktop#ask-claude-to-open-another-session)):  
  119 行（追加 110・削除 9）が変わりました。Claude にほかのセッションを開かせる h4、SSH セッションのフックを制限する h4、Windows の仮想デスクトップ（VDI）で Code タブを動かす h4、SSH のホストで MCP サーバーにサインインする h3 と h4 ができました
- [**Connect Claude Code to tools via MCP**](#2-connect-claude-code-to-tools-via-mcp) ([日本語](https://code.claude.com/docs/ja/mcp#add-a-connector-from-your-terminal) / [English](https://code.claude.com/docs/en/mcp#add-a-connector-from-your-terminal)):  
  102 行（追加 99・削除 3）が変わりました。ほとんどは `claude mcp add --web` の h3 と 2 つの h4 です（ハイライト 2）
- [**All settings**](#3-all-settings) ([日本語](https://code.claude.com/docs/ja/settings-reference#attributionproject) / [English](https://code.claude.com/docs/en/settings-reference#attributionproject)):  
  95 行（追加 88・削除 7）が変わりました。`attributionProject` と `attributionProjectPolicy` の h3（ハイライト 3）のほか、`enabledPlugins` で項目のないマーケットプレイスのプラグインはオフのまま、と改められました
- [**Model configuration**](#4-model-configuration) ([日本語](https://code.claude.com/docs/ja/model-config#compaction-near-400k-on-a-1m-model) / [English](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model)):  
  2 回載るページの写しごとに 85 行（追加 69・削除 16）が変わりました。400K の自動コンパクションの 3 つの h4（ハイライト 1）のほか、Enterprise のプランでは claude.ai が 2026年11月30日に `availableModels` を Cowork に当てるのをやめた、と書かれました
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。2 回載るページ（`model-config`・`permissions`・`cloud-environments`・`terminal-config`・`plugins/install`）は写しごとに数えています。今回はページの並びが変わり、`plugins/security` が `plugins/overview` の後へ、`voice-dictation` が `third-party-integrations` の後へ移り、`slack` が外れました。そのため `voice-dictation`（追加 247・削除 245）と `plugins/security`（追加 163・削除 163）は生の差分では 50 行を超えますが、`plugins/security` は 163 行がそのまま移っただけで内容の変化はなく、`voice-dictation` も 245 行が移ったほかは 1 段落（2 行）が加わっただけなので、どちらも大幅更新に数えていません。大幅更新の 4 ページに次いで多いのは `code-review-troubleshooting` の 34 行（追加 17・削除 17）、`errors` の 34 行（追加 20・削除 14）、`vs-code` の 33 行で、どれも 50 行に届きません。changelog（追加 299）は軽微な更新でまとめます。

## 1. Desktop application

**`desktop` は 119 行（追加 110・削除 9）が変わり、`llms-full.txt` の中のページは 2,788 行から 2,889 行になりました。** 見出しは h4 が 4 つ（「Ask Claude to open another session」「Restrict hooks in SSH sessions」「Run the Code tab on Windows virtual desktops (VDI)」「Finish an `mcp-remote` sign-in from a terminal」）と h3 が 1 つ（「Sign in to an MCP server on an SSH host」）加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **h4「Ask Claude to open another session」**: ローカルのセッションから、ほかのローカルか SSH のセッションを分割表示で開くよう Claude に頼めます（例: "Open auth-fix in split view."。Claude Desktop v8.23656.0 以降）。先に承認のカードが出ますが、このセッションから始めたセッション（提案されたタスクなど）では、このセッションが Plan でなければたいてい出ず、ほかのセッションでも、このセッションが Auto か Bypass permissions ならたいてい出ません（Auto でほかのセッションが Bypass permissions のときなどは出る）。止めるには `~/.claude/settings.json` か組織の管理設定に `mcp__ccd_window__open_session_in` の拒否のルールを加え、`allowManagedPermissionRulesOnly` を設定している組織では管理者に加えてもらいます
- **h4「Restrict hooks in SSH sessions」**: SSH セッションで走るフックを制限するには、手元のコンピューターではなくリモートのマシンの管理設定で、`allowManagedHooksOnly`（組織が配るフックだけが走り、Desktop が写したプラグインのフックは走らない）か `disableAllHooks`（管理のものを含むすべてのフックをオフ）を `true` にします。管理設定のなかったマシンでは `parentSettingsBehavior` を `"merge"` にし、新しいセッションでそのキーが止めるフックが走らないかを確かめます
- **h4「Run the Code tab on Windows virtual desktops (VDI)」**: Code タブのローカル・クラウド・SSH のセッションは Windows の仮想デスクトップで入れ子の仮想化を要しませんが、Cowork と WSL のセッションは要します。配布するには、管理者の権限でプロビジョニングのコマンドを走らせて MSIX のパッケージをベースイメージに加え、非永続の仮想デスクトップでは各ユーザーの Windows のプロファイルを保ちます。移動プロファイルは既定で `%LOCALAPPDATA%` を除くので、その下の `Claude-Data`・`Claude-3p`・`Packages\Claude_pzs8sxrjxfjjc` を保つツールを加えます。保たれないと、Windows にサインインするたびに Claude のアカウントへのサインインやセッションの一覧、自分の SSH の接続が失われ、リモートのマシンで走るタスクにも戻れません
- **h3「Sign in to an MCP server on an SSH host」**: Linux のリモートのマシンで MCP サーバーがブラウザーのサインインを待つときは、手元でサインインのリンクを開き、結果をリモートのマシンに戻します。SSH セッションにサーバーが `didn’t start in time on` と出たら、`/mcp` の **View details** の出力に `Authentication required. Waiting for authorization...` などがあるかで確かめます。h4「Finish an `mcp-remote` sign-in from a terminal」は、手元の `claude_desktop_config.json` で `env` のブロックなしに `mcp-remote` を走らせる項目（`npx mcp-remote https://mcp.example.com/mcp` など）のための 5 つの手順です。①`pgrep` で同じサインインを待つ `mcp-remote` のプロセスを探して止め、②同じコマンドを走らせてサインインのリンクを出し、③手元のブラウザーで承認して `http://localhost:` で始まるアドレスを写し、④2 つ目のターミナルで `read -r url && printf 'url = "%s"\n' "$url" | curl --noproxy localhost -K -` にそのアドレスを渡し、⑤`Ctrl+C` で `mcp-remote` を止めて（サインインは `~/.mcp-auth` に保存済み）、`/mcp` で **Reconnect** を選びます
- **そのほか**: 「Network access requirements」に、どちらの一覧でもサインインの hCaptcha の確認のために `hcaptcha.com` と `*.hcaptcha.com` を許可する（塞ぐと "couldn't verify your browser" で失敗しうる）、と加わりました（`network-config` の表にも同じ行ができています）。Windows のリモートのマシンでターミナルが開かないときは Claude にコマンドを走らせてもらうか自分のターミナルで `ssh` を使う、ファイルのペインの変更の警告では、上書きか破棄かを警告の中で選ぶ、になりました。前回加わった SSH セッションのプラグインのフックの節は言い回しが短くなり、制限がどこで設定されていても管理者に頼む、という文と、管理の出どころの組み合わせへのリンクが外れています

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#ask-claude-to-open-another-session)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#ask-claude-to-open-another-session)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#sign-in-to-an-mcp-server-on-an-ssh-host)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#sign-in-to-an-mcp-server-on-an-ssh-host)

## 2. Connect Claude Code to tools via MCP

**`mcp` は 102 行（追加 99・削除 3）が変わり、`llms-full.txt` の中のページは 2,137 行から 2,233 行になりました。** 見出しは h3「Add a connector from your terminal」と、その下の h4「Add a connector on a Team or Enterprise plan」「Messages from `claude mcp add --web`」の 3 つが加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **ターミナルからのコネクターの追加**: 3 つの見出しと、Team と Enterprise では Owner が組織のサーバーを足せる、という書き換え（詳細はハイライト 2 参照）
- **VS Code と Desktop アプリでの MCP のタスクの質問**: これまでは、どちらのアプリもタスクの質問を示さず、`Elicitation` のフックが受け入れない限りサーバーにタスクの取り消しを求める、でした。VS Code は答えられないので取り消しを求め、Desktop アプリは Claude がまだメッセージに返答している間にタスクが尋ねれば答えのプロンプトが開くことがあり、開かないか断れば取り消しを求める、と分かれました
- **事前に設定した OAuth の資格情報**: 手順 2 に、サーバーをすでに足しているならまず `claude mcp remove <name>` を実行する、と加わりました。`errors` の索引の表にも `This service doesn't accept sign-ins from Claude Code` / `Incompatible auth server: does not support dynamic client registration` の行ができ、この節を案内しています
- **そのほか**: Anthropic が自分で用意するコネクターの説明の「自分か管理者が足さなくても」が「自分か Owner が」になりました

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#add-a-connector-on-a-team-or-enterprise-plan)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#add-a-connector-on-a-team-or-enterprise-plan)

## 3. All settings

**`settings-reference` は 95 行（追加 88・削除 7）が変わり、`llms-full.txt` の中のページは 6,172 行から 6,253 行になりました。** 見出しは h3 が 2 つ（`attributionProject`・`attributionProjectPolicy`）と h4 が 3 つ加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **使用量のレポートの Project**: 索引の表の 2 行、2 つの h3 とその下の h4、「Variables Claude Code ignores in `env`」の `CLAUDE_CODE_ATTRIBUTION_PROJECT`（詳細はハイライト 3 参照）
- **`enabledPlugins`**: どのスコープにも項目のないマーケットプレイスのプラグインはオフのままで、インストールしたときに Claude Code が `defaultEnabled` から項目を書く、になりました。これまでの「項目のないプラグインは `defaultEnabled` の値に従う」と、既定の「各プラグインは `defaultEnabled` に従う」は外れ、既定は単に未設定になっています。`--plugin-dir` などほかの方法で読み込んだプラグインは `plugins/loading` を見るよう案内します
- **`permissions.deny`**: Read と Edit の拒否のルールは、組み込みのファイルのツールと一部の Bash のコマンド（`cat .env` など）に当たり、完全な遮断ではない（ファイルを自分で開くスクリプトや、`grep -r pattern .` のような名指さずに読むコマンドには当たらない）、という書き方になりました。認識するコマンドとして挙げていた `head`・`tail`・`sed`・`tee` とリダイレクトの説明は、`permissions` へのリンクに替わっています
- **そのほか**: `fastMode` の「Fable 5.2・Opus 5.5・Opus 5 だけが対応する」から「だけ」が外れました。`autoCompactEnabled` と `autoCompactWindow` の書き方の改めはハイライト 1 を参照してください

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#enabledplugins)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#enabledplugins)

## 4. Model configuration

**`model-config` は 2 回載るページの写しごとに 85 行（追加 69・削除 16）が変わり、`llms-full.txt` の中の各写しは 1,201 行から 1,254 行になりました。** 2 つの写しは base でも head でも同じ内容です。見出しは「Default auto-compact thresholds」の下の h4 が 3 つ加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **400K の自動コンパクション**: 3 つの h4、「Default auto-compact thresholds」の一覧、「Haiku 5.5 context window and pricing」の段落（詳細はハイライト 1 参照）
- **Enterprise での `availableModels` と Cowork**: h4「When the allowlist limits Cowork」の冒頭が、Team のプランでは claude.ai がサーバー管理設定の空でない `availableModels` を Cowork に当てる、Enterprise のプランでは、メンバーの Cowork のセッションや新しい統合された Claude の体験の会話をこの一覧で限ることはできず、claude.ai は 2026年11月30日にそれらへ当てるのをやめた、になりました（Cowork の外の Claude Code は引き続き従う）。これまでの「Anthropic がオフにするまで同じ」と、オフにした後の挙動の段落、オフになったかを示す設定がない、という段落は外れています。Enterprise でモデルを Cowork から外すには **Organization settings > Models** で無効にしますが、Haiku のモデルと一般提供でないモデルにはスイッチがなく、1 つの製品だけで無効にはできない（Claude Code とチャットからも外れる）、とあります。`server-managed-settings` の「Give groups different settings」にも、Enterprise ではどのモードでも claude.ai はサーバー管理設定の `availableModels` を Cowork に当てない、と加わりました
- **Fable と使用クレジット**: 会話の途中のプロンプトが `dialogExpiry` の期限で閉じうるセッションが、Remote Control をつないだセッション・分割ペインのチームメイト・バックグラウンドのセッション・VS Code などの Agent SDK のアプリのセッションの 4 つの項目の一覧になりました。これまでの、ターミナルで右矢印のキーを押すと期限を取り消せる、という説明は外れています
- **サードパーティの配置でのモデルの固定**: Sonnet 4.5 を置き換える項目が、`ANTHROPIC_DEFAULT_SONNET_MODEL` や `ANTHROPIC_MODEL` の環境変数、`--model` のフラグ、`availableModels` の許可の一覧、と名指す書き方になり、Microsoft Foundry では新しいモデルのデプロイの名前にする、になりました

- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#when-the-allowlist-limits-cowork)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#when-the-allowlist-limits-cowork)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）です。`llms.txt` は `slack` の行が外れ、11 の言語の索引の行が「221 pages」から「220 pages」になりました（441 行から 440 行）。対象期間の取り込みは `702e489` の 1 回です。`llms-full.txt` で差分に現れたのは **87 ページ**（changelog を含む）で、大幅更新の 4 ページ（合計で追加 435・削除 51。`model-config` は 2 つの写しを合わせた値）と changelog（追加 299）を除く **82 ページ**は、内容が変わった 80 ページ（`voice-dictation` を含む）、位置が移っただけの `plugins/security`、外れた `slack` です。位置の移った 2 ページと `slack` を除く 79 ページの変化は合計で追加 416・削除 306、`voice-dictation` は追加 247・削除 245、`plugins/security` は追加 163・削除 163、`slack` は削除 11 です（全体で追加 1,560・削除 776 になり、生の差分と一致します）。2 回載るページのうち `cloud-environments` と `terminal-config` は、2 つの写しが同じように変わりました。以下は、これらのページの変更と、changelog に加わった **v2.1.334（2026年12月01日、283 項目。Added 29・Changed 19・Improvements 34・Bug fixes 201）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- 1M のモデルの 400K の自動コンパクション（`env-vars`・`claude-apps-gateway-config`・`context-window` ほか。詳細はハイライト 1 参照）
- `claude mcp add --web`（`cli-reference`・`env-vars`。詳細はハイライト 2 参照）
- 使用量のレポートの Project（`env-vars` の `CLAUDE_CODE_ATTRIBUTION_PROJECT`。詳細はハイライト 3 参照）
- **Code Mode のコードからの呼び出しをトレースする h4 ができた**（`code-mode` の「Trace calls from code」・`monitoring-usage`）。v2.1.333 以降、コードからの呼び出しは、そのコードを走らせた `REPL` の呼び出しの `claude_code.tool.execution` のスパンの下に入り、Claude が直接行う呼び出しと同じ種類のスパンになります。ツールの出力をバックエンドに送らないなら `OTEL_LOG_TOOL_CONTENT` を設定せず、`OTEL_LOG_TOOL_DETAILS`・`OTEL_LOG_RAW_API_BODIES`・`OTEL_LOG_ASSISTANT_RESPONSES`・`OTEL_LOG_USER_PROMPTS` も設定しないこと、多くの呼び出しの後に Claude Code がすぐ終わるかコレクターが遅れるとスパンが失われうるのでイベントも書き出して監査に使うこと、を挙げます。要件の「どの版でもトレースはオフに」は「トレースがオンなら v2.1.333 以降」になり、`OpenTelemetry tracing is on` の行も、トレースを保つなら更新する、に替わりました。`monitoring-usage` では、コードからの呼び出しの `tool_use_id` は Claude Code が作る ID になり、`new_context` は `REPL` と `Poll` では付かない、と加わっています — [日本語](https://code.claude.com/docs/ja/code-mode#trace-calls-from-code) / [English](https://code.claude.com/docs/en/code-mode#trace-calls-from-code)
- **ゲートウェイの 400 か 422 の後の再試行の h4 ができた**（`llm-gateway-protocol` の「Retry unchanged, then without earlier thinking」・`env-vars`・`errors`）。ゲートウェイの 400 か 422 のエラーの本文を認識できないとき、Claude Code は以前のターンの `thinking` か `redacted_thinking` のブロックを運んだ要求を、まず同じ本文で、それも認識できない 400 か 422 で拒まれたらそのブロックなしで再試行します。ゲートウェイがどう答えたかで何が続くかの表があり、上流のエラーの本文を書き換えるゲートウェイは、そのまま転送するか、思考の署名が拒まれたときに `capability_rejected: thinking_signature` を書き換えたメッセージに入れるよう述べます。両方の再試行は `CLAUDE_CODE_DISABLE_REPLAYED_THINKING_PROBE=1` で止められます（v2.1.334 以降。Claude の API への直接の接続では再試行しない）。`errors` の索引にも `If other sessions work and this one keeps failing, start a new session` の行ができました — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#retry-unchanged-then-without-earlier-thinking) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#retry-unchanged-then-without-earlier-thinking)
- **プラグインの以前の互換リリースを提供する h3 ができた**（`plugins/publish` の「Offer an earlier compatible release」・`plugins/dependencies`）。最新のリリースの `engines` の範囲の外の Claude Code の版の利用者に向けて、その版に対応する以前のリリースにタグを付けておくと、マーケットプレイスからのインストールや低い版からの更新でそのリリースを得られます（利用者は v2.1.323 以降が要る）。各リリースにタグを付ける、互換のリリースを高い方から 5 つのタグの中に置く（Claude Code は高い方から最大 5 つを試し、プレリリースと範囲外のリリースの版以上のタグは飛ばす）、項目の `name` を `plugin.json` と合わせる、`engines` は項目でなく `plugin.json` に書く、ソースに `ref` と `sha` を付けない、GitHub の SSH キーのない利用者には `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` を案内する、という条件と、`Installed 1.4.0, the newest that works on your version` のような表示を確かめる試し方が載っています。`plugins/dependencies` も、制約を満たす最新のリリースが利用者の版に対応しなければ以前のリリースを得られる、という書き方になりました — [日本語](https://code.claude.com/docs/ja/plugins/publish#offer-an-earlier-compatible-release) / [English](https://code.claude.com/docs/en/plugins/publish#offer-an-earlier-compatible-release)
- **mod の音声クリップが鳴らないときの h2 ができた**（`plugins/mods/troubleshoot` の「An audio clip doesn't play」・`plugins/mods/interface`）。Desktop アプリの Code タブのクラウドのセッションで `$.audio.play` が鳴らないときは、タイトルバーのスピーカーのボタンに斜線があれば音をオンにし、ウィンドウにフォーカスがないかパーミッションのプロンプトや質問が待っている間に始まったクリップはループでない限り飛ばされるので応じてからもう一度鳴らし、呼び出しが失敗すれば `error.message` を `$.ui.log` に渡して原因を直します。`the app that shows this session can't play the clip` とあれば、クリップを 1 MiB 以下の PCM の WAV に変えます — [日本語](https://code.claude.com/docs/ja/plugins/mods/troubleshoot#an-audio-clip-doesnt-play) / [English](https://code.claude.com/docs/en/plugins/mods/troubleshoot#an-audio-clip-doesnt-play)
- **VS Code の `promptSuggestions` の設定が載った**（`vs-code` の「Extension settings」）。Claude の返答の後に、チャットのパネルのプロンプトの欄に提案の次のプロンプトを示す設定で、既定は `true`、Claude Code v2.1.326 以降が要ります — [日本語](https://code.claude.com/docs/ja/vs-code#extension-settings) / [English](https://code.claude.com/docs/en/vs-code#extension-settings)
- Added: `/model` の一覧が 25 を超えるときの検索ボックス。名前とモデル ID に一致し、`s` と数字のキーは ↓ を押してから使います（anthropics/claude-code#99239）（anthropics/claude-code#107237）
- Windows: Added: Arm のコンピューターでの `/desktop` と `claude --desktop`
- Added: `/autocompact` が設定する大きさを確かめて変えられる、`/config` の Auto-compact window の行（詳細はハイライト 1 参照）
- セルフホストのランナー: Added: オーケストレーターの health と metrics のページ向けの `--health-host 127.0.0.1`
- Added: mod のペインがフルスクリーンのモードで Esc を押すまでターミナルを埋め、その `Client` が最初からキーを受ける `placement: "full"` と `Client` の `autoFocus`
- Added: `modelPricing` の `cacheWrite5m`・`cacheWrite1h`・（Haiku 5.5 向けの）`longPrompt` と、ゲートウェイの `pricing.overrides` の `cache_write_5m`・`cache_write_1h`・`long_prompt`。古いキーも引き続き使えます
- Added: `/code-review` のフォルダーの単位の REVIEW.md への対応。ローカルのレビューが、コミットした変更より上のフォルダーの REVIEW.md にも従います
- Gateway: Added: 起動せずに設定ファイルを確かめる `claude gateway --config <file> --check config`。起動するときは、Postgres に接続する前に不正な管理ポリシーを報告します
- [VSCode] Added: セッションの一覧から開いたチャットの、編集と書き込みのパーミッションのカードの "Open diff" のリンク（新しい見た目を除く）
- [VSCode] Added: 新しい見た目での、待ち行列のメッセージの Remove・Edit・Send now
- [VSCode] Added: 新しい見た目での、サーバーのエラー・過負荷・切れた接続で失敗した返答の下の Try again のボタン
- [VSCode] Added: 新しい見た目での、返答で選んだテキストの Quote と Side question（ボタン・右クリックのメニュー・コマンドパレット）
- [VSCode] Added: 新しい見た目での、上にスクロールした後に会話の末尾へ戻るボタン
- [VSCode] Added: チャットのヘッダーの変更行数と、セッションで Claude が編集したファイルを 1 つの diff のタブで開く "Review Session Changes" のコマンド
- [VSCode] Added: 新しい見た目での、Claude の返答の Mermaid の図。Show source でテキストを読め、エディターのタブで開くボタンが付きます
- [VSCode] Added: 新しい見た目での、スケジュールタスクの各回の始まりの、時刻とプロンプトを示すボックス
- [VSCode] Added: 新しい見た目のコマンドのメニューの "Turn off new look…"
- [VSCode] Added: クリックを求めていたパーミッションのプロンプトの「allow more」の答えの Ctrl+Shift+Enter（macOS は Cmd+Shift+Enter）。無視したキーの通知も VoiceOver に早く届くようになりました
- [VSCode] Added: 新しい見た目での、Claude がまだファイル・編集・コマンドを書いている間に出る行
- [VSCode] Added: 新しい見た目での、切り替えて離れたセッションが自分を待っているときの、Session history のボタンの点と履歴の "Needs input" のラベル
- [Claude Code on the web] Added: Team と Enterprise の Owner が、組織にリンクできる GitHub の組織と個人のアカウントを限れる Git providers の設定（既定はオフ）
- [Claude Code on the web] Added: New scheduled task のダイアログの頻度のメニューの One-time と Custom。クラウドの Claude Code のタスクを 1 回だけ、または cron のスケジュールで走らせられます
- [Claude Code on the web] Added: Undo のないクラウドのセッションでの Rewind の前の確認（"Don't show again" 付き）
- [Claude Code on the web] Added: セルフホストの環境のセッションの `/status` の、環境とマシンの名前と ID（ID ごとのコピーのボタン付き）
- [Claude Code on the web] Added: スケジュールタスクの API トークンを作り直す・消す前の確認
- [Claude Code on the web] Added: 一部のランナーがモデルに対して古すぎるときの、セルフホストの環境の管理の詳細の警告。モデルと最低の Claude Code の版を名指します
- [Claude Tag] Added: Slack のチャネルの Configure のページの、そこで一覧を編集できない人向けの GitHub のリポジトリの読み取り専用の一覧
- [Claude Tag] Added: Claude Tag の管理設定の上部の、Slack の接続を示し、管理するボタンのある Connected apps の節
- [Claude Tag] Added: Claude Tag の管理設定の Slack のワークスペースとチャネルのページのメニューの "Copy settings to…"。そこに付けたアクセスバンドルをほかのワークスペースやチャネルと共有します

**機能改善**

- 1M のモデルの 400K の自動コンパクションに合わせた書き方の改め（`glossary`・`how-claude-code-works`・`costs`・`best-practices`・`agent-sdk/agent-loop`・`sub-agents`・`llm-gateway-protocol`。詳細はハイライト 1 参照）
- CLI のコンピューターの使用の Team と Enterprise の扱いの巻き戻し（`computer-use`・`feature-availability`。詳細はハイライト 4 参照）
- サーバー管理設定を承認ダイアログなしで適用する条件（`managed-settings`・`plugins/host-marketplace`・`claude-directory`・`errors`・`claude-apps-gateway-config`。詳細はハイライト 5 参照）
- **Enterprise Admin Console のコレクターへの書き出しの説明が加わった**（`monitoring-usage` の「Administrator configuration」）。Enterprise Admin Console の **Telemetry & updates** で **OTLP endpoint** を設定すると、そこへ書き出すターミナルのセッションは、自分の設定したエンドポイント・プロトコル・gRPC の証明書の変数に従わず、管理設定の `OTEL_EXPORTER_OTLP_ENDPOINT` があってもコンソールのコレクターへ書き出します。v2.1.331 以降は `/status` の **Telemetry** の行でコレクターのホストを確かめられ（`not sent to` で始まれば書き出していない）、mTLS では `http/protobuf`・`http/json` の行の変数を使い（`grpc` の行の `OTEL_EXPORTER_OTLP_CERTIFICATE` などは無視される）、私設の CA なら `NODE_EXTRA_CA_CERTS` で信頼させます。SIEM へはそのコレクターから転送します。ほかに、クラウドのセッションのテレメトリーの書き出しは走っているセッションでは許可の一覧の変更を拾わないので、変えたら新しいセッションを始める（Claude Tag のチャネルでは `@Claude !restart` を送る）、safe mode では読み込まれないプラグインにもプラグインの読み込みのイベントが出る、と加わりました — [日本語](https://code.claude.com/docs/ja/monitoring-usage#administrator-configuration) / [English](https://code.claude.com/docs/en/monitoring-usage#administrator-configuration)
- **safe mode でも残る管理の構成が明記された**（`debug-your-config` の「Test against a clean configuration」・`cli-reference`・`env-vars`・`plugins/mods/admin`・`plugins/mods/overview`）。組織が Claude Code を管理していれば、safe mode でも、管理設定のポリシー、管理設定のステータスラインとファイルの候補のコマンド、管理設定のコマンド・HTTP・プロンプト・エージェントのフック、強制的に有効にしたプラグインの同じ種類のフック（v2.1.326 以降）、組織の mod（v2.1.326 以降）が残ります。オフになるのは、管理のスキル・`CLAUDE.md`・MCP サーバーと、強制的に有効にしたプラグインのスキル・エージェント・コマンド・MCP サーバーです。safe mode でオフになるものの一覧にも、自動メモリー・ワークフロー・カスタムのテーマ・LSP サーバーと、ステータスラインとファイルの候補のコマンドが加わりました。`--safe-mode` と `CLAUDE_CODE_SAFE_MODE` の説明はこの節へのリンクに短くなり、`--bg` では変数の代わりに `--safe-mode` を渡す、とあります。`plugins/mods/admin` も、v2.1.326 から組織の mod は safe mode でも残る、になりました — [日本語](https://code.claude.com/docs/ja/debug-your-config#test-against-a-clean-configuration) / [English](https://code.claude.com/docs/en/debug-your-config#test-against-a-clean-configuration)
- **UTF-8 でないファイルを Write も拒むことが明記された**（`errors` の「File is not valid UTF-8」・`tools-reference`）。Edit・Write・NotebookEdit は、UTF-8 でなく、リトルエンディアンの UTF-16 の BOM もないファイルの変更を拒みます。v2.1.299 より前は Write がそうしたファイルを置き換えて UTF-8 で保存できた、と加わり、ツールの結果のメッセージも「これらのツールは UTF-8（か BOM の後ろの UTF-16LE）で書き、ファイルのエンコーディングを自分で変えない」という文面になりました。それでも置き換えるにはファイルを消してから Write で作り直します（元のエンコーディングは失われる）。索引の表には `File has NUL bytes in its first 8 KB` / `File is UTF-16 big-endian (it starts FE FF), which these tools cannot write` と、`File starts with the UTF-16LE byte-order mark (FF FE) but has an odd number of bytes` の行ができ、シェルのコマンドで直すよう Claude に頼む、とあります — [日本語](https://code.claude.com/docs/ja/errors#file-is-not-valid-utf-8) / [English](https://code.claude.com/docs/en/errors#file-is-not-valid-utf-8)
- **`/design-sync` の要件が表になった**（`artifacts`・`env-vars`）。版（v2.1.334 以降、または機能フラグの取得がオンの v2.1.329 以降）、テレメトリーや機能フラグをオフにしている場合（v2.1.334 以降なら `DISABLE_TELEMETRY`・`DO_NOT_TRACK`・`CLAUDE_CODE_DISABLE_FEATURE_FLAGS` を設定したままでよく、そのときは `ANTHROPIC_BASE_URL` を未設定か `api.anthropic.com` にする）、セッション、Team と Enterprise の最初のアーティファクト、既存のアーティファクト、大きさ（公開するファイルは 4,080 まで・合計 256 MiB まで。v2.1.334 より前は約 1,000 ファイルで止まりうる）の 6 行です。`artifacts` ではほかに、自分で頼んだ見張りが **Monitors** の下に出る、という文と、公開時にコネクターのツールの名前を確かめる（v2.1.265 以降）という段落が外れ、`/tasks` で止めた返信は Claude に再開を頼めるがいつもできるとは限らない、となりました — [日本語](https://code.claude.com/docs/ja/artifacts#design-sync-requirements) / [English](https://code.claude.com/docs/en/artifacts#design-sync-requirements)
- **サブエージェントの道具と権限の説明が改められた**（`sub-agents`・`agent-sdk/subagents`・`agent-sdk/python`・`agent-sdk/typescript`・`agent-teams`・`agents`・`glossary`）。サブエージェントは「独立した権限」ではなく「自分の許可のルール」で走る、になりました。組み込みの Explore と Plan は「読み取り専用」の説明が外れ、道具は「Bash と MCP のツールを含み、Edit・Write・NotebookEdit を除く」になっています。`mcpServers` は「このサブエージェントが継ぐものに加える」サーバーで、`memory` を有効にすると加わる Read・Write・Edit はメモリーのディレクトリーの外でも働き（外すには `disallowedTools`）、エージェントチームのチームメイトにも同じく加わります。同時に走るサブエージェントの上限は「少なくとも 20」になり、データベースの例は、よくある SQL の書き込みのキーワードを含むコマンドをフックが止めるだけなので読み取り専用のデータベースのユーザーでつなぐ、という書き方になりました。走っている名前付きのサブエージェントの状態は、`@` と名前の最初の文字を打つと見えます — [日本語](https://code.claude.com/docs/ja/sub-agents#built-in-subagents) / [English](https://code.claude.com/docs/en/sub-agents#built-in-subagents)
- **フックの既定のタイムアウトと `"ok": true` の意味が改められた**（`hooks`・`hooks-guide`・`agent-sdk/hooks`）。`UserPromptSubmit` などで既定を 30 秒に下げるのが、`command`・`http`・`mcp_tool` に限らない書き方になり、エージェントのフックの既定は「60 秒、`UserPromptSubmit` では 30 秒」になりました。プロンプトとエージェントのフックの `"ok": true` は「このフックがないときと同じように扱い、パーミッションのプロンプトはそのまま」です。auto モードの分類器への注記は、`Read`・`Grep`・`Glob` を含む一部の読み取り専用のツールでは捨てられる、になっています — [日本語](https://code.claude.com/docs/ja/hooks#common-fields) / [English](https://code.claude.com/docs/en/hooks#common-fields)
- **クラウドの環境と Code Review の設定の説明が改められた**（`cloud-environments`・`web-quickstart`・`claude-code-on-the-web`・`security`・`code-review-setup`・`code-review-troubleshooting`）。Team と Enterprise のウェブのオンボーディングは、Quick setup の説明が外れ、「一部の組織では claude.ai/code が **Default** を作る。フォームが出たら既定のまま **Create & finish**」になりました。ネットワークのアクセスの変更は、`curl` などがエージェントのプロキシを通す要求に約 1 分で効き、それでも塞がれれば新しいセッションを始めます。セルフホストの環境ではネットワークの出口も配置側の責任、と加わっています。Code Review では、GitHub の組織の行で組織全体を対象にする条件から GitHub Enterprise Server が対象外という記述と、組織の行には独自のレビューの度合いがない、という文が外れ、チェックランの題の表は「直近の push の後に以前のレビューの結果を保った」という書き方になりました — [日本語](https://code.claude.com/docs/ja/cloud-environments#network-access) / [English](https://code.claude.com/docs/en/cloud-environments#network-access)
- **バックグラウンドのセッションの状態をターミナルで見られるようになった**（`terminal-config` の「See session status in your terminal」・`agent-view`。2 回載るページの 2 か所とも）。これまでは、アタッチしている間もターミナルに状態を報告しない、でした。セッションにアタッチすると状態がターミナルに出て（v2.1.326 以降）、更新した後も古い版で走っていれば `claude respawn <id>` で再起動します。`agent-view` の、アタッチしたセッションは状態を報告しない、という文も外れました — [日本語](https://code.claude.com/docs/ja/terminal-config#see-session-status-in-your-terminal) / [English](https://code.claude.com/docs/en/terminal-config#see-session-status-in-your-terminal)
- **プラグインの `defaultEnabled` と依存の説明が改められた**（`plugins/manifest-reference`・`plugins/loading`・`plugins/marketplace-reference`・`plugins/host-marketplace`）。マーケットプレイスのプラグインをインストールして有効で始まると、依存するマーケットプレイスのプラグインも `false` を設定していても有効で始まります。claude.ai のチャットから始めたクラウドの Cowork のセッションでは、同期したプラグインの `defaultEnabled: false` を無視するので、オフにするには claude.ai でアカウントのプラグインをオフにします。LSP サーバーの `shutdownTimeout` は v2.1.333 以降で既定が `60000` になり、設定のマーケットプレイスのインラインの一覧の項目には `engines` も書けます。`forceRemoveDeletedPlugins` は、利用者のマーケットプレイスの写しが変更を取り込んだ後のセッションの開始で働く、になりました — [日本語](https://code.claude.com/docs/ja/plugins/manifest-reference#defaultenabled) / [English](https://code.claude.com/docs/en/plugins/manifest-reference#defaultenabled)
- **worktree を既定のブランチに戻す条件が書き直された**（`worktrees` の「Reuse a worktree name」）。既定の `"fresh"` の起点で戻す条件のうち、未コミットの変更と追跡していないファイルは git が報告するものに限られ（gitignore したファイルは数えない）、マージ済みの判定は「リモートのブランチが消え、マージでないコミットがすでに既定のブランチにある」になりました。戻さない場合の一覧は「状態を確かめられないときや、名前がプルリクエストかマージリクエストの参照のときなど」になり、`worktree.baseRef` が `"head"` の項目は外れました — [日本語](https://code.claude.com/docs/ja/worktrees#reuse-a-worktree-name) / [English](https://code.claude.com/docs/en/worktrees#reuse-a-worktree-name)
- **音声入力の shell mode での扱いが加わった**（`voice-dictation` の「Tap to record and send」）。shell mode では、タップのモードでも `autoSubmit` がオンでも、文字起こしを入れて `Enter` を待ちます（v2.1.333 以降） — [日本語](https://code.claude.com/docs/ja/voice-dictation#tap-to-record-and-send) / [English](https://code.claude.com/docs/en/voice-dictation#tap-to-record-and-send)
- **そのほかのページの補足**: `fast-mode` は、Anthropic の API で Opus 4.8 に切り替えると fast mode がオンの間は要求が失敗し、保存した設定がオンで per-session opt-in を設定していなければ fast mode が戻る、という書き方になり、Sonnet・Haiku などは対応しない、という句が外れました。`skills` の `disallowed-tools` の制限は、メインの会話ではスキルを呼んだターンが終わった後にメッセージを送ると解ける、になりました。`auto-mode-config` のリポジトリの公開の判定は、自分でこの項目かメッセージで公開と名指す、になり、`permission-modes` からは分類器の要求からツールの結果を外す、という説明が外れました。`claude-projects` では、アーカイブと削除がプロジェクトのサイドバーのメニューに移り、請求とデータの書き出しのヘルプ記事へのリンクが加わりました。`commands` の `/artifact-capabilities` と `/artifact-diagramming` は、アーティファクトのある一部のセッションで出るので `/` のメニューで確かめる、になり、`network-config` の mTLS の証明書の再読み込みも書き直されました。`errors` の VS Code のリンクは **Show logs** になり（VS Code の拡張機能 v2.1.334 より前は **View output logs**）、`vs-code` では `Claude Code: Focus Input` が 2 つ出たら両方に同じキーを割り当てる、と加わりました。`tools-reference` の `RemoteTrigger` は、タスクの作成・変更・実行に Claude Code v2.1.317 以降でパーミッションが要る、と加わり、パーミッションの欄が「No」から「Some actions」になりました

- Changed: auto-compact のモデルごとの `auto` の設定を、現行の 1M のモデルのほとんどで 400K 付近に。`-p` と SDK の実行も対象です（順に提供中で、サードパーティのプロバイダーかテレメトリーがオフなら今オン。`/autocompact` を参照。詳細はハイライト 1 参照）
- Changed: 一部のセッションで Grep が当てる ignore のファイルを減らし、これまで隠れていたファイルを示しうるように
- Changed: 管理の `PostToolUse` のフックで、ツールが書き換えを使えないときに、Claude がそう言うエラーを受けるように。書き換えを保つにはツール自身の出力の形で返します
- Changed: Bedrock・Agent Platform・Foundry・ゲートウェイで、または実験的なベータがオフで、`__SYSTEM_PROMPT_DYNAMIC_BOUNDARY__` の行のある `--system-prompt` を使うと、その行より上のテキストが独自のキャッシュのブレークポイントを持つように
- Changed: アンケートのセッションの記録の共有の質問で、Yes を y の後に Tab に
- Changed: `/design-sync` が、セッションがデザインシステムを Claude に公開できない理由を言い、テレメトリーがオフでも公開するように
- [VSCode] Changed: グループにまとめたセッションの上限をプロジェクトあたり 1,000 から 10,000 にし、グループに足すと超えるときの通知を追加
- [VSCode] Changed: 幅 800 px 以上のローカルのウィンドウに Claude だけがいるとき、diff を会話の隣に開き、要求を隠さないように
- [VSCode] Changed: 時刻の書式の設定が既定のままのとき、使用量のリセットの時刻が VS Code の表示言語に従うように
- [VSCode] Changed: 接続に失敗したサーバーで、MCP サーバーのダイアログが Authenticate より先に Reconnect を出すように
- [VSCode] Changed: パネルのメニュー・ダイアログ・通知で "conversation" や "chat" の代わりに "session" と言い、"New Conversation" のコマンドを "New Session" に
- [VSCode] Changed: VS Code の起動か再読み込みの直後から、開いているファイルのパスを次のメッセージに付けるように（そのファイルをクリックした後だけでなく）。`claudeCode.attachOpenFile` でオフにできます
- [Claude Code on the web] Changed: GitHub のアカウントのリンクを外しても、そのリポジトリのメンバー自身のスケジュールタスクをオフにしないように。Claude のエージェントの ID で走るものは引き続きオフになります
- [Claude Code on the web] Changed: スケジュールタスクのクラウドの実行の名前を変えると、その実行の名前だけが変わるように（これまではタスクの名前も変わりえた）
- [Claude Code on the web] Changed: リポジトリなしで claude.ai/code で手で作るクラウドのスケジュールタスクの多くを、Chat のタスクではなく、そこで開く Claude Code のタスクに
- [Claude Code on the web] Changed: リポジトリでの新しいクラウドのセッションが、説明的なブランチ名を待たずに始まるように。用意できていなければ、ブランチはランダムな語の名前になります
- [Remote Control] Changed: 作業中で接続しているセッションをメニューからアーカイブするとき、先に尋ねるように。質問は、セッションが自分のコンピューターで走り続けうると言います
- [Claude Tag] Changed: Claude Tag の管理設定の Personal connectors を、Edit のダイアログのある行から、Claude's access の下の専用のタブに
- [Claude Tag] Removed: Claude Tag につながっていないワークスペースで残っていた、以前の Claude in Slack のアプリの答え（Pro と Max のアカウントも含む）。多くの人には代わりに通知が出ます
- Improved: Claude apps gateway のログ。Postgres か上流が落ちているときの警告が減り、返答が始まる前にクライアントが切ったときは出なくなり、一部の拒否した要求の監査の行にモデルが入ります
- Improved: アカウントのメールの確認。git のメールもクライアントの ID として拒み、API キー・Bedrock・Google Cloud の Agent Platform でも走ります。止めるには Privacy のプラグインをオフにします
- Improved: Claude apps gateway が、Claude Code が書かれたまま送ってしまう `${...}` のプレースホルダーを持つ管理の MCP サーバーについて、起動時に警告するように
- Improved: クラウドのスケジュールタスクへの GitHub のイベントの追加。Claude が要求のフィールドとイベントを知るので、失敗する試行が減ります
- [VSCode] Improved: 新しい見た目での失敗の示し方。失敗したスラッシュのコマンド・編集・読み取り・MCP の呼び出し、ブロックされたツールの呼び出し、クラッシュが何が悪かったかをはっきり言い、走らなかった段階もそう言います
- [VSCode] Improved: 新しい見た目の作業中の行。経過時間を示し、Claude の思考中、Claude Code の起動中、遅い Stop のフックの実行中、サーバーの過負荷か無応答を言います
- [VSCode] Improved: 新しい見た目のエージェント。行がエージェントとそのタスクを名指し、エージェントのマップは作業中の各エージェントの最新の段階を示して前のものをたたみ、終わったエージェントのカードは報告を示します
- [VSCode] Improved: 新しい見た目のコマンドのパーミッションのカード。多くが、コマンドを確かめられない理由や注意が要る理由を言います
- [VSCode] Improved: Bedrock での新しい見た目のモデルのメニュー。アプリケーション推論プロファイルの ARN をモデルのファミリーか短い ID で示し、完全な ARN はツールチップに出します
- [VSCode] Improved: mod を入れていない Pro と Max のプランで、リモートのウィンドウ（SSH・WSL・コンテナー）で長い会話の読み込みが終わる速さ
- [VSCode] Improved: 新しい見た目のパーミッションのカード。上の行が場所を取らなくなり、Claude の理由が多く見えます
- [VSCode] Improved: 新しい見た目の読みやすさ。`/` のメニューが各コマンドの働きを示し、リンクが行き先を示し、自分のメッセージと Claude の質問の中のコードがコードとして見えます
- [VSCode] Improved: 新しい見た目の MCP の結果。1〜2 枚の画像が、長いテキストの後ろではなく先に出ます
- [VSCode] Improved: 新しい見た目のツールの行。レコードの JSON の一覧を表で示し、計画はタイトルを示し、Claude in Chrome の段階は 1 行になり、`git diff` は変わった行を折り返します
- [VSCode] Improved: とても長いターンのあるチャットを開く速さ、多くのコードブロック・表・数式を含む返答の速さ、新しい見た目のダークテーマで長いチャットをコピーする速さ
- [VSCode] Improved: 新しい見た目の自分のメッセージ。深く入れ子になった @ メンションのファイルを名前で示し、プラグイン・`/loop`・スケジュールタスクからのプロンプトは送り手を名指します
- [VSCode] Improved: 新しい見た目のコマンドの行。`git status` の変わったファイル、Python のトレースバックの失敗した行、PowerShell の一覧のファイル名、インラインのスクリプトの後のコマンドが見えたままになります
- [VSCode] Improved: 新しい見た目のコマンドの答え。`/code-review` の指摘はファイルのリンク付きで 1 件ずつ行になり、単なる確認は注記として読め、`/skill-doctor` の列はそろったままです
- [VSCode] Improved: 新しい見た目の一覧。古いモデルは "More models" の下に、つないだことのない claude.ai のコネクターは 1 行の裏にたたまれ、低く幅の広いパネルと質問はより多くの行を示します
- [VSCode] Improved: モードのメニューの Manual・Edit automatically・Auto の説明
- [VSCode] Improved: 新しい見た目のバックグラウンドの作業。Show output のリンクがライブの出力と Stop を開き、行がコマンドを名指し、モニターのイベントが捉えた行を示します
- [Claude Code on the web] Improved: スケジュールタスクの状態。一覧がクラウドのタスクの最後の実行が失敗した・走らなかった・入力が要ると言え、History は実行が失敗した理由を言えます
- [Claude Code on the web] Improved: クラウドの環境の設定の Allowed domains の欄。数行でスクロールせず、広がって一覧を多く示します
- [Claude Code on the web] Improved: セルフホストの環境の管理の詳細。どのセッションの行も開くと ID とランナーを示し、ランナーの ID は切れずに折り返します
- [Claude Code on the web] Improved: 管理設定でのセルフホストのセッションかランナーのトークンの取り消し。取り消したと言うメッセージが出ます
- [Claude Code on the web] Improved: 管理設定の Default environment の一覧。環境を Anthropic-hosted と Self-hosted の見出しの下にまとめます
- [Claude Code on the web] Improved: 複数のリポジトリのクラウドのセッション。Changes のペインがリポジトリを名指して切り替えられ、diff のコメントはたいていどのリポジトリかを Claude に伝えます
- [Claude Code on the web] Improved: スケジュールタスクのダイアログ。Scheduled tasks のページのテンプレートはたいてい埋まった状態で開き、リポジトリはたいてい Advanced settings ではなく Trigger の下にあります
- [Claude Code on the web] Improved: スケジュールタスク。クラウドの実行のほとんどがタスクへリンクし、タスクのページはつなぐ必要があるか外されたコネクターに印を付けます
- [Claude Code on the web] Improved: 追加できるリポジトリをクラウドのセッションで Claude に尋ねること。GitHub Enterprise Server でアカウントをつなげば、そのリポジトリも一覧に入りえます
- [Claude Code on the web] Improved: 走っていないクラウドのセッションでファイルを開くこと。チャットのファイルのリンクと Changes のペインの Open file が、セッションを始めてからファイルを開けます
- [Claude Tag] Improved: 管理設定で Slack のチャネルかワークスペースにプラグインとスキルを足すこと。Owner と一部の管理者が、そこで組織のほかのライブラリーを探せます
- [Claude Tag] Improved: Slack での Claude の "Your Claude connection expired" のメッセージ。リンクの期限が切れた後に Reconnect Claude account を押すと、新しいリンクのある非公開の返信も受けられます
- [Code Review] Improved: Code Review の設定の Repositories の表。GitHub の組織を通じてレビューするリポジトリのレビューの度合いを示し、足したリポジトリのところで開きます

**バグ修正**

- 思考をオフにできないモデルで、思考をオフにした要求が失敗する問題を修正。Claude Code はその設定なしで送り直すので、そうした要求ではモデルが思考することがあります
- 一時的な HTTP 400 の証明書のエラーが 1 回出ただけで、mTLS のクライアント証明書のセッションが、ディスクの期限切れか使えない証明書のファイルに切り替わる問題を修正
- Claude が別のリポジトリに移った後と、既定のブランチが `main` でない一部の bare のリポジトリでの `--worktree` で、worktree が間違ったブランチかローカルの HEAD から始まる問題を修正
- 変更のない worktree を再開すると、そのブランチだけが持つ push していないコミットが落ちる問題を修正
- セッションの開始後にプラグインの読み込みが終わったとき、ターミナルとバックグラウンドのセッションでプラグインの SessionStart のフックが飛ばされる問題を修正。そのイベントの mod は 2 回受けることがあります
- `--settings` かユーザー設定で有効にしたプラグインが、新しいマシンの 2 回目の起動（再開とバックグラウンドのセッションを含む）で読み込まれない問題を修正
- API のエラーを書き換えるゲートウェイの裏でセッションが止まる問題を修正。不明な 400 か 422 は黙って送り直し、次に以前の思考なしで送ります。`CLAUDE_CODE_DISABLE_REPLAYED_THINKING_PROBE=1` でオフにできます
- 応答がテキストを書く前に出力トークンの上限に達した後の、不要な自動コンパクションや誤った "Prompt is too long" のエラーを修正
- Claude がオブジェクトでない入力でツールを呼んだ後、セッションがどの要求でも失敗する問題を修正
- 表示できないメッセージをセッションが持つと Claude Code が終了する問題を、ほとんどの場合で修正。そのメッセージはプレースホルダーで示されます
- auto-compact がオフのとき、`/context` がコンパクトのバッファーを使用済みの領域として描く問題を修正
- `ps` のない Linux のホストで、`/ide` と自動接続がエディターを見つけない問題を修正
- コンピューターの使用のパーミッションのパネルを修正。権限を 1 つ与えるたびに更新され、ターミナルを名指し、アクセシビリティのウィンドウを 1 つだけ開きます
- 組織の既定のデザインシステムを自分でオフにした後、デッキやデザインのたびに Claude がどのデザインシステムを使うか尋ねる問題を修正
- macOS: 社内の CA をキーチェーンか `NODE_EXTRA_CA_CERTS` で信頼しているとき、サンドボックスのコマンドで `git` が証明書の確認に失敗する問題を修正
- /compact と自動コンパクションが、会話の要約の前にモデルの下書きのメモを残すことがある問題を修正
- セルフホストのランナー: 終わらない呼び出しでランナーかオーケストレーターが永久に止まる問題と、止めたランナーが生き続ける問題を修正。各呼び出しは既定で 60 秒で終わります
- プラグインの更新の後、再開時に `prompt.attachment` のフックが尋ね直されない問題を修正
- Claude apps gateway で、失敗するテレメトリーのコレクターかシグナルが、ほかのコレクターとシグナルへの書き出しを落とし、モデルの要求を繰り返し遅らせる問題を修正
- プラグインがマーケットプレイスのリポジトリのフォルダーのとき、プラグインの npm か bun のパッケージを入れられなかったことを `claude plugin update` が言わない問題を修正
- Claude Desktop のセッションの OTLP/HTTP の書き出しが、トークンの更新の後も期限切れのサインインのトークンを送る問題を修正
- CSF factories（`preview.meta`・`meta.story`）を使う Storybook で、`/design-sync` がコンポーネントのプレビューを示さない問題を修正
- Remote Control: サインインの失敗を示している間に `/config` でオフにした後、ひとりでにオンに戻る問題を修正
- PowerShell を起動できなかったとき、PowerShell のパーミッションのプロンプトが何千文字ものエンコードしたテキストを示す問題を修正
- この版以降の Claude Code のプロセスが同じマシンで API キーで走った後、サインインしたセッションで `/design-sync` が走るのを拒む問題を修正
- ホストからのメッセージが 2 つに分かれて届くと、Remote Control とセルフホストのランナーのセッションが終了する問題を修正
- エージェントの名前に "agent-" を含むと、メニューから選んだ @ メンションがエージェントを見つけない問題を修正
- worktree に入って出た後、`/cd` が新しいフォルダーの CLAUDE.md を読み込まない問題を修正
- セッションのタイトルにコロンを含むと、`claude -p --resume` がメッセージなしに失敗する問題を修正
- 履歴のファイルがシンボリックリンクのとき、`claude purge` が成功と報告する問題を修正。その項目は消していないと報告し、プロンプトをどこで消すかを言います
- mod がアシスタントのメッセージを描くとき、サブエージェントが走った後に `/export` が終わらない問題を修正
- クラウドのセッションで、更新した資格情報を待つ間、Stop が最大 1 分無視される問題を修正
- セッションが別のフォルダーか worktree に移った後、走っているワークフローの進行が保存されない問題を修正
- スラッシュのコマンドだけを持つセッションで、`--continue` がパーミッションのモードと worktree を戻さない問題を修正
- `--agent` の下で `/branch` で作った分岐が、再開するとエージェントを失う問題を修正
- スクリーンリーダーのモードで、`/model` が effort の度合いを言わない問題を修正
- プラグインのオプションを保存すると、触っていない一覧のオプションが 1 つの文字列になる問題を修正
- プラグインのインストールの記録を修正。インストール中に一覧の読み取りが失敗してもほかのプラグインの記録が落ちず、シェルの `cd` の後のプロジェクトかローカルのインストールは起動したフォルダーに記録されます
- "Transcribing…" が出ている間に Space を再び押すか押し続けると、押して話す音声入力が最後の言葉を失う問題を修正
- 最初のプロンプト（`claude /design-sync`）として走らせると、`/design-sync` が "still connecting" で止まる問題を修正。接続を最大 10 秒待ちます
- 大きなデザインシステムを Claude に公開するのを `/design-sync` が拒む問題を修正。ファイルの上限が 1,024 から 4,080 になりました
- `.worktreeinclude` が ASCII でない名前のファイルを飛ばす問題を修正
- mod がツールの結果に足すか書き換えるとき、Code Mode がツールの呼び出しを空の行として描き、スクリプトのエラーを隠し、再開の後に終わったスクリプトを失われたと言う問題を修正
- Code Mode がスクリプトのツールの呼び出しを文脈の大きさに数えて早すぎるコンパクションを起こす問題と、API が拒んだ後に画像か PDF をまた送る問題を修正
- Code Mode が、多くのファイルを消すスクリプトの `rm` を確かめる間にターミナルを固める問題、フックが許した MCP のスキルを拒む問題、パーミッションのプロンプトで Esc を押した後も MCP の呼び出しを呼ばれたと示す問題を修正
- スクリプトが 10 分を超えて走ると、Code Mode のサブエージェントが 2.1.333 で再び "Agent stalled" で失敗し、コマンドを失う問題を修正
- `/compact` の後に、Code Mode のスクリプトがファイルの外部の編集を上書きする一部の場合を修正
- Claude Code が見張りを始めたちょうどそのときにファイルが置き換えられると、設定の変更が気づかれない問題を修正
- 再試行の遅延にゼロを求めてイベントのストリームを閉じ続ける MCP サーバーによる高い CPU の使用と、接続が切れて再接続するたびにメモリーが増える問題を修正
- Windows: ほかのプログラムがファイルの 1 つを短い間持っていると、公式のプラグインのマーケットプレイスの更新が失敗する問題を修正
- フルスクリーンのモードで、1 行の JSON のツールの出力がクリックで開かない問題を修正
- 1 つの返答の複数の Skill の呼び出しが、それぞれエージェントの一覧と MCP サーバーの指示を送り直す問題を修正
- Vim のモードの `p`・`x`・`s`・`r`・`~`・テキストオブジェクト・Visual のモードの編集が、画像か貼り付けたテキストのプレースホルダーを壊し、その中身がプロンプトから落ちる問題を修正
- Vim のモードのキーが Vim と違って動く問題を修正（`b` が空の行を飛ばす、`db` が行をつなぐ、`dF` が 1 文字余計に取る、エスケープした引用符での `ci"`、`t` の後の `;`、`r` か `f` の後の矢印キー）
- セルにタブ・全角スペース・ノーブレークスペースがあると Markdown の表の罫線がずれる問題と、キーに幅の広い文字があると MCP のツールの結果がずれる問題を修正
- 全角スペースで始まる折り返したプロンプトの行で、カーソルが 1 文字ずれる問題を修正
- MCP のフォームで、正しく選んだ後に Accept がブロックされる問題、“tomorrow” のような貼り付けた日付に不正の印が残る問題、打った日付が古い答えで置き換えられる問題を修正
- Agent SDK の `PreCompact` のコールバックのフックがコンパクションをブロックしたとき、理由が省かれる問題を修正
- リポジトリのパスに空白があると、`claude plugin tag` が出力する git のコマンドが失敗する問題を修正
- `plugin.json` がファイルで名指すエージェントを、`claude plugin details` が挙げない問題を修正（anthropics/claude-code#99999）
- `CLAUDE_CONFIG_DIR` がほかを指しているのに、`/memory` が `~/.claude/CLAUDE.md` を名指す問題を修正（anthropics/claude-code#113013）
- 見出し・引用・リスト・コードブロックで始まるタスクの一覧の項目で、チェックボックスが出ない問題を修正
- Grep のツールの説明が、存在しない `include` の引数を名指す問題を修正（anthropics/claude-code#112938）
- LSP のツールが、ASCII でない名前の git で無視したファイルの結果を示す問題と、ドライブのコロンを `%3A` とエンコードするサーバーで Windows のパスを誤る問題を修正。無視したファイルはそこでも省かれるようになりました
- 夏時間で真夜中が飛ぶ日に `/stats` が今日を省く問題と、スクロールしたまま日付の範囲を切り替えるとモデルを示さない問題を修正
- UTF-8 の BOM で始まるファイル（`/team-onboarding` の `.mcp.json`、カスタムのテーマ、プラグインの `.lsp.json`、`claude gateway` の管理設定）を読み誤る問題を修正
- コマンドの出力で色が失われる問題（一部の 256 色とトゥルーカラー、または下線付きで送られた色）と、コロンで書いた色が複数行のステータスラインの後の行で失われる問題を修正
- 別のマーケットプレイスの同じ名前のプラグインが失敗したとき、`/plugin list` が動いているプラグインを "couldn't load" と示す問題と、無効にしたお気に入りが Installed のタブに 2 回出る問題を修正
- プラグインのフックのマッチャーをそのイベントが取らないとき、`/hooks` がそのイベントのフックを何も示さない問題を修正
- `agent-*`・`file-*`・`mcp-resource-*`・`mcp-template*` という名前のコマンドで、`/` のメニューに余計なアイコンとそろわない行が出る問題を修正（anthropics/claude-code#73911）
- 設定を保存できなかったのに、`/remote-env` が成功と報告する問題を修正
- プロンプトと `/add-dir` のダイアログのパスの候補が、その後に打ったものより古いテキストの結果を示す問題を修正
- stream-json の入力を修正。`uuid` が null のユーザーのメッセージは、uuid のないものとして扱われます
- cron のステップが 59 分か 23 時間を超えるスケジュールタスクが、実際には走らない間隔で一覧に出る問題を修正
- サインインのページを示せないとき、サインインが永久に待つ問題を修正
- 言語がノルウェー語のブークモールかニーノシュクのとき、音声入力が英語にフォールバックする問題を修正
- プレビュー付きの質問で、全角の数字が選択肢を選ばない問題を修正
- Claude Desktop から MCP サーバーを取り込むと、2 つのサーバーが同じ名前になる問題を修正
- コンテンツタイプが大文字で書かれたページを WebFetch が変換しない問題と、複数のアドレスを持つホストに接続できないときに "Command failed with no output" と報告する問題を修正
- `claude auth status` がヘブライ語とアラビア語のフォルダーの名前を逆にし、VS Code のセッションの履歴が空になる問題を修正（anthropics/claude-code#99816）
- 前の会話を読み込めなかったとき、`claude -p --continue` がメッセージなしに終了する問題を修正
- `LC_ALL=C grep` のように前に変数を設定した grep・rg・diff・git diff が一致なしのとき、Bash が失敗と報告する問題を修正（`&&` の後を除く）
- `CwdChanged` と `FileChanged` のフックを修正。HTTP のフックの `watchPaths` が無視される問題と、以前の `cd` の遅いフックが後のフックのパスを置き換える問題です
- cmux の下で、エージェントチームのメッセージがペインの ID に "\[invalid id]" を示す問題を修正（anthropics/claude-code#112605）
- 保存したセッションに名前のないツールの呼び出しがあると、`/insights` が失敗する問題を修正（anthropics/claude-code#101933）
- offset 0 で呼ぶと、Read がファイルの行を 0 から番号付けする問題を修正
- `cwd` が存在しないとき、Agent SDK が libc の不一致のせいにする問題を修正（anthropics/claude-code#97275）
- `./` で始まるパターンで Glob と Grep が何も見つけない問題と、`*.{ts,tsx},*.js` のような波括弧のパターンを含む一覧で Grep が何も見つけない問題を修正
- 読んだファイルがディスクで変わったとき、Claude に渡す抜粋で、最初の変更より後の行番号が誤る問題を修正
- `hash` か `typeset` という名前のユーザーのシェルのエイリアスが、どの Bash のコマンドでも走る問題を修正（anthropics/claude-code#101498）
- claude.ai がホストするマーケットプレイスのプラグインが、それを有効にした別のプロジェクトで更新や再ダウンロードを拒む問題を修正
- Bedrock のセットアップのプロファイルの選択肢に、`[services …]` などプロファイルでない `~/.aws/config` の節が出る問題を修正
- ルールかスキルの `paths` の入れ子の波括弧（`src/{a,b/{c,d}}/*.ts` など）が誤って展開され、名指したファイルの一部が一致しない問題を修正
- NotebookEdit が、フックと SDK のホストに Markdown のセルをコードのセルと報告する問題を修正
- バイトが保存した型と合わないとき、Read がノートブックの出力の画像を誤った形式で送る問題を修正
- プラグインのスキルとエージェントの `${user_config.KEY}` が、オプションの宣言した既定値を使わない問題を修正
- 質問に答えている間に提案の返答が保存されると、エージェントのビューの行が "needs input" に戻る問題を修正
- 後の段階が失敗したとき、worktree の終了の質問の後に Claude Code が止まる問題を修正
- LSP のツールが、シンボルの名前ではなく注釈かコメントの行を返す問題を修正
- グループをたたんで開き直した後、/resume が違うセッションの名前を変えるかプレビューする問題を修正
- `--` の後、または別のフラグの値としての `--tmux` と `--worktree` が、フラグとして読まれる問題を修正（anthropics/claude-code#111498）
- 同じときに保存された `/clear` か `/cd` で、バックグラウンドのセッションの状態が取り消される問題を修正
- 同じ更新がタスクの件名か説明を変えるとき、チームメイトと TaskCompleted のフックが古いものを受け取る問題を修正
- Ctrl+X のようなキーの組み合わせが 2 つ目のキーを待っている間に、貼り付けたテキストが飲み込まれる問題を修正
- `Cd(...)` の拒否のルールに、誤った "matches no known tool" の警告が出る問題を修正（anthropics/claude-code#104546）
- IDE の答えに不正な項目があると、IDE の診断が 1 ターンまるごと失われる問題を修正
- 同じターンの前のツールの呼び出しに先に答えたとき、エージェントチームのチームメイトが、リードの承認を待っていると示さなくなる問題を修正
- プラグインの再読み込み中に LSP のツールの呼び出しがファイルのサーバーがないと誤って報告する問題と、`.R` のような大文字の拡張子を挙げるプラグインの言語サーバーが文書をプレーンテキストとして受け取る問題を修正
- 置き換えるテキストが `’` の形のエスケープで渡されたとき、Edit がコードに曲がった引用符を書く問題を修正
- とても深く入れ子になった JSON のツールの出力の後、記録を開くと固まる問題を修正
- フォルダーが `.git` のディレクトリの下にあると、スキルが再読み込みされない問題を修正
- ログインが更新された直後に、/teleport・/autofix-pr・クラウドのエージェントがログインを求める問題を修正
- セッションがアーカイブされたとき、クラウドのセッションのワーカーが SessionEnd のフックを飛ばす問題を修正
- ターンの途中でクラウドのセッションが新しいコンテナーに移ると、Claude が取り組んでいたメッセージに付けた画像以外のファイルがなくなる問題を修正
- 4,096 を超えるスキルのあるセッションが、再開のたびにスキルの一覧を送り直してプロンプトキャッシュを失う問題を修正
- 一部のプラグインのインストールが、プラグインに要るよりはるかに多くのディスクを使う問題を修正。上限を超えると、プラグインはエラーで拒まれます
- 開発者ツールのない Mac で mod が git を走らせると、macOS の開発者ツールのインストールのダイアログが開く問題を修正
- [VSCode] 設定の変更の後、動いているサインインの上にサインインの画面が一瞬出る問題を修正
- [VSCode] 新しい見た目の表示を修正（短いパネルと幅の広いタブでプラグインのバーと画像が切れる、チャットがプラグインの行の下に飛ぶ、長いチャットが開く間に空に見える）
- [VSCode] 提案された編集の diff のタブが、エディターのタブのチャットの上に開く問題を修正
- [VSCode] セッションの一覧で名前を変えている間に、自動のタイトルが打っている名前を置き換える問題を修正
- [VSCode] auto モードで、エージェントの記録がサブエージェントの報告の周りに Claude 向けのテキストを示す問題を修正
- [VSCode] プラグインの描画を修正（描き直すたびにリンクがキーボードのフォーカスとクリックを失う、新しい見た目で `/compact` の出力や取り消したコンパクションに描画が出ない）
- [VSCode] 新しい見た目で、プラグインの質問の後ろで待つメッセージが送ったように見える問題を修正。待ち行列として示され、編集か削除ができます
- [VSCode] 拡張機能のバックグラウンドのヘルパーのプロセスが、`claude_code.session.count` のメトリクスと管理者の使用状況の分析でセッションとして数えられる問題を修正
- [VSCode] 更新した規約を示すときに "Open Claude in Terminal" がスクリーンリーダーのモードにならない問題と、新しい見た目でスクリーンリーダーがバナーの区切りの点で止まる問題を修正
- [VSCode] 一時停止した応答の "Edit prompt and retry" が、メッセージの欄のテキストを置き換える問題を修正
- [VSCode] 複数のウィンドウがあるとき、コマンドパレットからの Accept と Reject Proposed Changes が何もしない問題を修正
- [VSCode] セッションをフォークか rewind した後、プロンプトに生の `<pasted_content>` のタグが出る問題を修正
- [VSCode] 遅い起動の間に新しい見た目のモードのボタンが "Manual" と言い、その後セッションが別のモードで走る問題を修正
- [VSCode] 遅いコンピューターで長いセッションを開くとグラフが 1 分隠れたままになる問題と、グラフが描かれた直後の Select All の後に Shift+クリックかドラッグの選択が失敗する問題を修正
- [VSCode] 新しい見た目で、マウスを動かすまでパーミッションの要求の Yes がクリックを無視する問題を修正
- [VSCode] Welcome のページ・空のウィンドウ・サインアウト中に、Cmd/Ctrl+Esc が何もしない問題を修正
- [VSCode] 使用量を増やす要求に遅れて答えたとき、打鍵が中断される問題を修正
- [VSCode] 新しい見た目で、返答と計画の Windows のパスが `.claude` や `__tests__` のようなフォルダーの前のバックスラッシュを失う問題を修正
- [VSCode] ウィンドウの再読み込みの後に、セッションの一覧が閉じる問題を修正
- [VSCode] フローティングのエディターのウィンドウの開き直しが遅いと、拡張機能が起動しない問題を修正
- [VSCode] 新しい見た目の diff を修正（最初は空で 2 回目のクリックで閉じる、一部のテーマで削除した行が薄い、docstring の下の文字列の色、`->` や `--force` の中でのコードの折り返し）
- [VSCode] 新しい見た目で、ユーザーの settings.json の `chat.editor.fontSize` の値 12 と 14 が無視される問題を修正
- [VSCode] Pro と Enterprise のプランで、パネルの上限到達のバナーが週の上限を "weekly Sonnet limit" と呼ぶ問題を修正
- [VSCode] 新しい見た目で、ファイルの編集の Yes が、Replace All かほかの拡張機能が読み取り専用の diff のタブで行った変更を落とす問題を修正
- [VSCode] 新しい見た目で、`head` や `tail` のようなコマンドにパイプした失敗したテスト・ビルド・型検査・リンターが、成功と示される問題を修正
- [VSCode] GitHub Copilot Chat がオンで OpenTelemetry の書き出しがオフのまま、Claude Code のチャットでウィンドウが開き直ると、チャットがシェルの `OTEL_EXPORTER_OTLP_ENDPOINT` を失う問題を修正
- [VSCode] 答えていない Consumer Terms がクラッシュとして示される問題を修正。パネルがすべきことと答え方を言います
- [VSCode] Learn Claude Code のチェックリストが、Auto モードの人に Edit automatically への切り替えを求める問題を修正し、その段階の名前を変えました
- [VSCode] 新しい見た目の使用量の上限のバナーが、リセットの後も上限に達したと言い続ける問題を修正し、使用量のクレジットがオンのときの警告に注記を加えました
- [Claude Code on the web] 走っているクラウドのセッションが時間内に検索に答えなかったとき、Files のペインが "No matching files" と言う問題を修正。検索が失敗したと言い、Try again を出します
- [Claude Code on the web] 最初のメッセージを打ち始めた後に保存した環境変数やセットアップスクリプトなしで、新しいクラウドのセッションが始まることがある問題を修正
- [Claude Code on the web] 1 回だけのスケジュールタスクに新しい日付を打つと、年を打ち始めた途端に日付全体が消える問題を修正
- [Claude Code on the web] 保存した GitHub のトークンが実行の予定時刻にちょうど期限切れになると、スケジュールタスクが実行を飛ばすことがある問題を修正。トークンを更新して確かめ直します
- [Claude Code on the web] API が応答を始めるのに 30 秒を超えると、ネットワークのシークレットを使う API の呼び出しが 502 のエラーで失敗する問題を修正。最大 5 分待てます
- [Claude Code on the web] COLOR=#fff のように引用符のない # に当たるクラウドの環境変数の値が、保存時に黙って切れる問題を修正。Save が止まり、直す行を言います
- [Claude Code on the web] 新しいクラウドのセッションのブランチの一覧を修正。Enter が打ったものか唯一の一致を選び、選んだものは 1 つのリポジトリの Anthropic-hosted の環境の間で保たれます
- [Claude Code on the web] セッションの Archived のタブが、アーカイブしたばかりのクラウドのセッションだけを示し、古いアーカイブ済みのセッションが欠けることがある問題を修正
- [Claude Code on the web] スケジュールタスクをそのページから消した後、ブラウザーの戻るボタンが見つからないページを開く問題を修正
- [Claude Code on the web] ブラウザーの戻るボタンが、スケジュールタスクのダイアログの保存していない変更を尋ねずに落とす問題を修正。Claude Code のタスクでは先に尋ねます
- [Claude Code on the web] 別のデバイスでモデルを変えた後、開いているクラウドか Remote Control のセッションがそこで選んだモデルに戻る問題を、ほとんどの場合で修正
- [Claude Code on the web] 画像・とても大きな diff・名前を変えただけのファイルが、クラウドのセッションの Changes のペインから欠けることがある問題を修正。diff なしで一覧に出ます
- [Claude Code on the web] ブラウザーで開いたままの一時停止したセルフホストのセッションが、メッセージの欄をクリックするか打っても再開しない問題と、その一部で Rewind to here が失敗する問題を修正
- [Claude Code on the web] 別のタブなどで共有をすでにやめていたとき、セッションに Private を選ぶとエラーが出る問題を修正
- [Claude Code on the web] スケジュールタスクを修正（GitHub のフィルターの名前を打つ間 Save が灰色になる、1 回だけのタスクの名前か指示が実行の後に保存されない、一部の通知が Home を開く）
- [Claude Code on the web] アップロードが失敗したとき、クラウドのセッションへのメッセージが添付のファイルなしに送られる問題を修正。メッセージとファイルは欄に残り、もう一度試せます
- [Claude Code on the web] クラウドのセッションで、github.com のリポジトリの一覧（issue など）の最初のページの後に `gh api --paginate` が失敗する問題を修正
- [Claude Code on the web] 組織の既定のセルフホストの環境が消された後、新しいセッションのページが Anthropic-hosted の環境に切り替わる問題を修正。選ぶよう求めます
- [Claude Code on the web] セルフホストの環境での一部のクラッシュと起動の失敗が、API かサインインのエラーとして示される問題を修正。カードは Claude Code が止まったか起動できなかったと言います
- [Claude Code on the web] 環境のメニューのクラウドの環境の行の設定のボタンが、スクリーンリーダーから隠れている問題を修正
- [Claude Code on the web] 1 回だけのスケジュールタスクを毎日か毎週の繰り返しに編集すると、時刻が午前 9:00 に戻る問題を修正。フォームはタスクの保存した時刻から始まります
- [Claude Code on the web] 別のデバイスからのメッセージの後、開いているクラウドのセッションが Stop のボタンなしにアイドルに見えることや、離れている間に既読にされることがある問題を修正
- [Claude Code on the web] GitHub がつながっていないとき、クラウドのセッションの Add repository がリポジトリが見つからないと言う問題を修正。GitHub をつなぐよう求めます
- [Claude Code on the web] アップロードしたローカルのリポジトリから始めた一部のクラウドのセッションが、別のリポジトリを足した後にその外で再開する問題を修正。アップロードしたものの中で再開します
- [Claude Code on the web] レビュアーが要約なしにインラインのコメントを残した後、GitHub のプルリクエストを見守るクラウドのセッションが、新しいもののない 2 回目の更新をよく受ける問題を修正
- [Claude Code on the web] 一部の古いクラウドのセッションを開き直すと、コネクターがつながらない問題を修正
- [Claude Code on the web] リモートのブランチに新しいコミットがあって git が push を拒んだとき、クラウドのセッションに誤った HTTP 403 のエラーが出ることがある問題を修正
- [Claude Code on the web] セッションで打っている間に Enable notifications のプロンプトが開き、言葉の一部が失われうる問題を修正。メッセージの欄が空のまま手を止めるまで待ちます
- [Claude Code on the web] 空のフィルターの条件で保存すると、スケジュールタスクが足したばかりの GitHub のトリガーを失う問題を修正。Save が空の条件で止まります
- [Claude Code on the web] プルリクエストのマージの後に push したコミットに対して、一部のクラウドのセッションが Create PR を出さない問題を修正
- [Claude Code on the web] セッションがランナーを失った後も、セルフホストのセッションの一部のバックグラウンドのタスクが走っているものとして数えられる問題を修正。ほとんどは "Not connected" と示されます
- [Claude Code on the web] 最後に選んだブランチが GitHub で消されていたため、一部の新しいクラウドのセッションが始まらない問題を修正。リポジトリの既定のブランチから始まります
- [Claude Code on the web] メッセージの欄に下書きがあると、クラウドのセッションの待っているメッセージの X か Edit のクリックが拒まれる問題を修正。メッセージのテキストはたいてい下書きに加わります
- [Claude Code on the web] リンクで共有されたセッションを開くと、Free のアカウントがウェブのプランのページに送られる問題を修正。たいてい読めるようになりました
- [Claude Code on the web] クラウドのセッションをアーカイブすると、尋ねずにバックグラウンドのタスクを止めることがある問題を修正。まだ走っているものがあれば、Archive はたいてい先に尋ねます
- [Remote Control] `claude remote-control`（v2.1.321 以降）で始めたセッションで、待っているメッセージの Send now がバックグラウンドのサブエージェントを終える問題を修正。走り続けるようになりました
- [Remote Control] Claude の返答中に claude.ai/code で Stop を押した後、一部のセッションで何も走っていないのに Stop のボタンが戻る問題を修正
- [Remote Control] Claude Code をサブフォルダーで始めたとき、セッションの Changes のペインの一部のファイルが開かないか違うファイルを開く問題を修正（Claude Code v2.1.292 以降が要る）
- [Remote Control] 既定のブランチが main 以外の一部のセッションが main と比べられ、セッションが行っていない変更を挙げて Create PR を出しうる問題を修正
- [Claude Tag] ワークスペースか Slack のページが別の環境を設定しているのに、チャネルかワークスペースの Environment の設定が組織の既定を名指す問題を修正。どこから継いでいるかを言います
- [Claude Tag] チャネルに別のバンドルがすでに付いているとき、Configure のページがチャネルの管理者にチャネル自身のアクセスバンドルを作る方法を出さない問題を修正
- [Claude Tag] クラウドの環境の変数に設定した `MCP_TOOL_TIMEOUT` が、Anthropic がホストするほぼすべてのセッションで無視される問題を修正
- [Claude Tag] ホストを変えた後、Claude Tag の管理設定のカスタムのコネクターのページが "This connector isn't connected any more" と示す問題を修正。新しいホストで開きます
- [Claude Tag] Add a channel rule と Auto-join channels のバンドルの要約がコネクターとドメインを省く問題を修正。バンドルのコネクター・リポジトリ・許可したドメインを数えます
- [Claude Tag] Claude Tag の Activity のページの Network events のタブの Hour の欄に日付を打つと、打鍵のたびに書き換えられて誤った日付が残りうる問題を修正
- [Claude Tag] Claude Tag の支出の上限のページの上限の欄が打ったコンマを落とし、62,50 が 6250 になる問題を修正。62,50 はエラーを示し、保存できません
- [Claude Tag] 後で Claude がそのメッセージを編集すると、Claude からの Slack のメッセージの見出しがプレーンテキストになることがある問題を修正
- [Claude Tag] Claude がまだ起動中に Slack のチャネルのスレッドで Stop を押すと、チャネルでの Claude のほかの作業も止まることがある問題を修正
- [Claude Tag] 失われる編集を修正。保存していない組織全体か既定の上限のまま支出の上限のページを離れると先に尋ね、Backspace を押し続けてテキストを消しても保存した Blocked channel のパターンが残ります
- [Claude Tag] Claude がチャネルからスレッドでタスクを始めてすぐ失敗したとき、Slack のスレッドが黙ったままになることがある問題を修正。Claude は失敗の通知を投稿します
- [Claude Tag] セルフホストのランナーの失敗の後にセッションが再起動している間、チャネルのスレッドのタグなしの返信が Claude に届かないことがある問題を修正。次のランナーに届きます
- [Claude Tag] 環境が使えないという Claude の Slack の通知が、その設定のないページにリンクする問題を修正。Claude Tag の設定にリンクします
- [Claude Tag] スレッドの最初のメッセージが消された後も Slack が "Working…" と Stop を示す問題と、Home のタブのモデルのメニューが一部のモデルを生の ID で挙げる問題を修正
- [Claude Tag] プロバイダーのトークンの応答がトークンの寿命を数値でなくテキストで返すと、OAuth の client-credentials と JWT-bearer の接続が失敗する問題を修正
- [Code Review] GitHub の名前に大文字があると、Code Review の Add a repository のダイアログで、一覧にすでにあるリポジトリを選べる問題を修正。確かめられて灰色になります

**その他**

- **ページの移動と削除**: `slack`（Claude Code in Slack。以前の Claude Code in Slack は終了しており、Team と Enterprise では Claude Tag を、個人のプランでは Projects かクラウドのセッションを使う、と述べていたページ）が `llms.txt`・`llms-full.txt`・見出しマップから外れました。取り込みの後（2026年12月02日）に取得した時点では、サイトの英語版と日本語版のページはまだ開けました。`plugins/security` と `voice-dictation` は `llms-full.txt` の中で位置が移りました（`plugins/security` は内容の変化なし）
- **説明の文が外れたり短くなったりしたページ**: `advisor`（`claude --advisor fable` が起動時に終了する、バックグラウンドのセッションでは advisor なしで始める、通知を出す、という文）、`analytics`（"GitHub app required" のメッセージの項目）、`claude-apps-gateway-spend-limits`（クライアントの中断も課金されるので早く中断しても上限を逃れられない、という句）、`cross-session-messaging`（受け手の Claude はほかのセッションに頼まれて設定を変えない、という項目）、`agent-teams`（チームメイトが断られた操作をほかのチームメイトに回せない、という説明）、`deep-links`（リンクはそれだけでは何も実行しない、という段落）、`self-hosted-environments-deploy`（古いランナーのセッションを Anthropic が扱わない理由）、`errors`（Remote Control で `--permission-mode` を拒まれたときの項目、v2.1.236 より前の挙動、Fable の使用クレジットのプロンプトを閉じる条件へのリンク）、`cloud-environments`（自分のマシンにだけ入れたものはセッションにない、という文）、`security`（クラウドのセッションのネットワークの設定へのリンク）、`skills`（追加のディレクトリーの場所と `/verify` の記録の扱い）です
- **言い回しの整理**: `ship-command` と `ship-command-troubleshooting`（クラウドのセッションでは、ローカルの写しで CLI から `/ship` を走らせる）、`pr-steward-pull-requests`・`pr-steward-setup`・`pr-steward-security`・`pr-steward-troubleshooting`・`claude-ship`、`code-review-troubleshooting`、`approvals-policy`、`agent-view` と `fast-mode` の fast mode、`interactive-mode` の You should know と `/diff` の `ask`、`headless`、`remote-control`、`scheduled-tasks` と `claude-code-on-the-web` の `/loop`、`settings` の `spinnerTipsEnabled`、`large-codebases`、`env-vars`（`CLAUDE_CLIENT_PRESENCE_FILE`・`CLAUDE_CODE_DISABLE_NOTIFICATION_PRESENCE_CHECK`・`CLAUDE_CODE_DISABLE_SUBSTITUTION_RM_PROMPT`・`CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS`・`DISABLE_DOCTOR_COMMAND`）、`agent-sdk/mcp`、`plugins/mods/gallery`・`plugins/mods/interface`・`plugins/mods/overview`、`plugins/dependencies`、`vs-code` のコマンドの名前（"Export session"・"Fork session from here"・"New Session"・"Focus Last Message" など。`This session is still open somewhere else` の通知と `Couldn’t set the model` のエラーの行も）です。`cloud-environments`（2 回載るページの 2 か所とも）の **Default** の環境とネットワークのアクセスの文も、上の機能改善のとおり替わりました
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年11月30日 22:55:22 UTC から 2026年12月02日 04:15:59 UTC に替わったほか、`slack` の項目が外れ、`desktop`・`mcp`・`plugins/publish`・`plugins/mods/troubleshoot`・`llm-gateway-protocol`・`settings-reference`・`model-config`・`code-mode` の見出しが加わりました（7,023 行から 7,039 行）。どれも `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しは、2 回載るページの写しも数えて 23 が加わり、外れたものはありません（6,430 から 6,453）。

**参考リンクについて**: 日本語版は、差分に現れた 85 ページ（changelog と `slack` を除く）の HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・リンク先など。base と head の `llms-full.txt` で数が違うもの）が英語版と同じだけあるかです。新しい見出しの id はすべて日本語版にもあり、`Autocompact now defaults to 400k tokens`・`367K`・`--web isn't available yet`・`attributionProjectPolicy`・`chan_`・`mcp__ccd_window__open_session_in`・`Claude_pzs8sxrjxfjjc`・`forceLoginOrgUUID`・`CLAUDE_CODE_DISABLE_REPLAYED_THINKING_PROBE`・`4,080` などの数も英語版と一致しました。`computer-use` と `feature-availability` の日本語版も、Team と Enterprise では使えない、✗ に戻っています。数が合わなかったのは `auto`・`env`・`version` のような一般の語と、1〜2 だけずれるリンク先（`/model-config`・`/permissions` など）、英語の地の文が訳される字句だけなので、どの項目にも日本語版をリンクしています。`model-config` の「Sessions that run past 400K by default」は HTML の id が `#sessions-that-run-past-400k-on-auto` です。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-30.md](./archives/latest/2026-11-30.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-30.md](./archives/latest-detail/2026-11-30.md)

<!--
base_commit: 5e05645ee6c89c615926bb6e0f478b9be9d33b80
head_commit: 702e489cc649cb000ce9355e9f5015c983722355
generated_at_full: 2026-12-02T15:07:22+09:00
-->
