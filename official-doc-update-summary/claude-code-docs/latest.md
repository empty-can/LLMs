---
対象期間: 2026年12月17日 〜 2026年12月18日
作成日: 2026-12-18
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、セルフホスト型 Agent Proxy の 8 ページが新しく加わり、self-hosted の環境のセッションが Claude Tag のバンドルの認証情報を使えるようになりました。changelog には v2.1.353（137 項目）が加わっています**。差分に現れたのは 67 ページ（changelog を含む）で、そのうち 8 ページが新しいページです。50 行以上変わった既存のページは、changelog を除いて 2 です。

主要なものを以下に挙げます。

1. セルフホスト型 Agent Proxy の 8 ページが加わった（public beta・Linux・Claude Code v2.1.352 以降。自分のネットワークで動かすプロキシが、Anthropic の確認を経てセッションの要求に認証情報を付ける）
2. auto モードで Claude Code 自身が送る分類器の要求が 2027年2月16日に終わると書かれ、それまでに v2.1.345 以降へ更新してサーバー側の確認を使う手順が載った
3. Enterprise プランで、Claude Ship の管理を任せる **Claude Ship Admin** の権限ができ、Code Review・PR Steward・Claude Approvals などの 16 ページで、Owner と並んで Claude Ship admin が書き加えられた
4. MCP のスキルが一般提供になり、2027年1月21日に Team と Enterprise で既定でオンになる。オフのままにする手順が載った
5. changelog に v2.1.353 が加わった（`claude -p` の `earlier_results`、`ctrl+x d`、MCP のスキルの一般提供、self-hosted の runner の breaking な変更 1 つ、前の版で起きた不具合の修正 6 つなど）
```

## ハイライト

1. [**セルフホスト型 Agent Proxy の 8 ページが加わった**](./latest-detail.md#1-セルフホスト型-agent-proxy-の-8-ページが加わった):  
  自分のネットワークで動かすプロキシで、self-hosted の環境のセッションが Claude Tag のバンドルの認証情報を使えます。概要・セットアップ・本番のデプロイ・認証情報・リクエストフック・Anthropic に送るデータ・更新とトラブルシューティング・リファレンスの 8 ページ（計 3,069 行）です
2. [**auto モードの Claude Code 自身の分類器の要求が 2027年2月16日に終わる**](./latest-detail.md#2-auto-モードの-claude-code-自身の分類器の要求が-2027年2月16日に終わる):  
  その日から、v2.1.345 以降の Claude Code は、サーバーの確認の代わりに自分の分類器の要求を送ることをやめます。サーバーの確認がないセッションでは、確認の要る操作を自分で承認するか、Claude Code が拒みます。`auto-mode-classifier-billing` に手順の節が、`errors` に新しいエラーの節ができました
3. [**Claude Ship の管理を任せる Claude Ship Admin の権限ができた**](./latest-detail.md#3-claude-ship-の管理を任せる-claude-ship-admin-の権限ができた):  
  Enterprise プランで、Owner がメンバーに **Claude Ship Admin** の権限を与えると、Code Review・PR Steward・Claude Approvals を設定・管理できます。関係する 16 ページにも、Owner と並んで Claude Ship admin が書き加えられました
4. [**MCP のスキルが 2027年1月21日に Team と Enterprise で既定でオンになる**](./latest-detail.md#4-mcp-のスキルが-2027年1月21日に-team-と-enterprise-で既定でオンになる):  
  MCP のスキルの「public beta」の表記が外れ、2027年1月21日に `/login` で使う Team と Enterprise のメンバーに既定でオンになると書かれました。オフのままにするには、その日までにコネクターとほかのサーバーの両方の設定を変えます
5. [**changelog に v2.1.353 が加わった**](./latest-detail.md#5-changelog-に-v21353-が加わった):  
  v2.1.353（2026年12月18日）の 137 項目です。self-hosted の runner の breaking な変更が 1 つあり、前の版で起きた不具合の修正が 6 つあります

## 新規追加されたページ

- [**セルフホスト型 Agent Proxy**](./latest-detail.md#1-セルフホスト型-agent-proxy) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy)):  
  `self-hosted-agent-proxy` の 104 行。プロキシの仕組み・認証情報の出どころ・おもな制限をまとめた概要です。どのセッションがバンドルの認証情報を使えるかと、使えないコンプライアンスの設定も載っています
- [**セルフホスト型 Agent Proxy をセットアップする**](./latest-detail.md#2-セルフホスト型-agent-proxy-をセットアップする) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy-setup) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy-setup)):  
  `self-hosted-agent-proxy-setup` の 1,130 行。Linux の VM にプロキシを置き、Agent Proxy の鍵を置いて、runner をプロキシに向ける手順です。runner の egress の規則と、プロキシを通っているかの確かめ方も載っています
- [**セルフホスト型 Agent Proxy を本番環境にデプロイする**](./latest-detail.md#3-セルフホスト型-agent-proxy-を本番環境にデプロイする) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy-deploy) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy-deploy)):  
  `self-hosted-agent-proxy-deploy` の 460 行。runner がプロキシを通して登録するしくみ、プロキシが閉じない経路、git と GitHub の制限、Kubernetes のポッドでプロキシを動かす手順です
- [**セルフホスト Agent Proxy の認証情報**](./latest-detail.md#4-セルフホスト-agent-proxy-の認証情報) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy-credentials) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy-credentials)):  
  `self-hosted-agent-proxy-credentials` の 512 行。認証情報の値をプロキシの側に置く「シークレットの参照」と、プロキシ自身の AWS か Google Cloud の ID の使い方です。危ないクラウドの呼び出しを止める設定も載っています
- [**セルフホスト型 Agent Proxy のリクエストフックと秘匿化**](./latest-detail.md#5-セルフホスト型-agent-proxy-のリクエストフックと秘匿化) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy-hooks) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy-hooks)):  
  `self-hosted-agent-proxy-hooks` の 179 行。Anthropic の確認の前に要求を通す・止める・答えるリクエストフックの書き方と、確認に載るヘッダーとクエリーの値を伏せる設定です
- [**セルフホスト型 Agent Proxy が Anthropic に送信するデータ**](./latest-detail.md#6-セルフホスト型-agent-proxy-が-anthropic-に送信するデータ) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy-data) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy-data)):  
  `self-hosted-agent-proxy-data` の 156 行。プロキシを使っても Anthropic に届くもの（要求の確認・API の呼び出し・中継する GitHub の通信）と、届く値を減らす方法、Anthropic が残すものです
- [**セルフホスト型 Agent Proxy の更新とトラブルシューティング**](./latest-detail.md#7-セルフホスト型-agent-proxy-の更新とトラブルシューティング) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy-troubleshooting) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy-troubleshooting)):  
  `self-hosted-agent-proxy-troubleshooting` の 351 行。プロキシの更新とロールバック、鍵と CA の入れ替え、鍵の漏えいとマシンの侵害への対応、プロキシ・runner・セッションが出すエラーの一覧です
- [**セルフホスト型 Agent Proxy リファレンス**](./latest-detail.md#8-セルフホスト型-agent-proxy-リファレンス) ([日本語](https://code.claude.com/docs/ja/self-hosted-agent-proxy-reference) / [English](https://code.claude.com/docs/en/self-hosted-agent-proxy-reference)):  
  `self-hosted-agent-proxy-reference` の 177 行。プロキシの設定（環境変数）・起動に失敗したときの終了コード・読むファイル・サービスとしての動かし方・ポートとネットワーク・既定で許す Anthropic のホストの一覧です

## 大幅に更新されたページ

- [**HIPAA 対応組織向けに Claude Code をセットアップする**](./latest-detail.md#1-hipaa-setup-にメンバーのバックアップの警告とチャットだけの-hipaa-の説明が加わった) ([日本語](https://code.claude.com/docs/ja/hipaa-setup#back-up-local-work) / [English](https://code.claude.com/docs/en/hipaa-setup#back-up-local-work)):  
  `hipaa-setup` の 72 行（追加 41・削除 31）。Claude Code の使用を許す前にメンバーにローカルの作業をバックアップさせる警告と、チャットだけで HIPAA を有効にした組織の説明が加わり、クラウドのセッションをオンにする手順が h4 に分かれました
- [**Amazon Bedrock 上の Claude Code**](./latest-detail.md#2-amazon-bedrock-に-auto-モードの確認の節ができた) ([日本語](https://code.claude.com/docs/ja/amazon-bedrock#auto-mode-checks) / [English](https://code.claude.com/docs/en/amazon-bedrock#auto-mode-checks)):  
  `amazon-bedrock` の 56 行（追加 31・削除 25）。h2「Auto mode checks」とサブエージェントの h3 ができ、`awsAuthRefresh` と `awsCredentialExport` の説明が h5 に分かれました。Mantle の環境変数の表は外れています

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `961b004` の 1 回です。内容が変わったのは **67 ページ**（changelog を含む）で、そのうち 8 ページが新しいページです。以下は、新規の 8 ページと大幅更新の 2 ページを除くページの変更と、changelog に加わった **v2.1.353（2026年12月18日、137 項目。Added 14・Changed 25（うち Removed 1・Deprecated 1）・Improvements 8・Bug fixes 90）** です。リリースが 1 つだけなので、changelog の各項目には版を併記していません。新着情報（whats-new）のページはありません。

**新機能**

- **self-hosted の環境のページに Agent Proxy の説明が加わった**（`self-hosted-environments`・`self-hosted-environments-reference`・`self-hosted-environments-configuration`・`self-hosted-environments-deploy`・`self-hosted-environments-identity`・`cli-reference`。詳細はハイライト 1 参照）。プロキシの後ろでは、セッションの `CLAUDE_CODE_SESSION_ACCESS_TOKEN` と `CLAUDE_CODE_OAUTH_TOKEN` がプロキシを通したときだけ使えるトークンになるので、`decode-token` やトークンの検証・交換には runner を直接登録します。orchestrator には `--agent-proxy-url` と `--no-agent-proxy-session-tokens` が加わり、`spawn-runner` フックは受け取った値を各 runner に設定します。Docker のイメージは Claude Code v2.1.352 以降で作り、egress の確認のスクリプトのために `iputils-ping` を加えます。`--use-anthropic-git-proxy` なしで `--capacity 1`、`--drain-grace-sec` が既定の 0 より大きいと、別のセッションを取る runner は `--base-dir` の HTTPS の clone を消してプロキシ経由で clone し直す、とも加わりました — [日本語](https://code.claude.com/docs/ja/self-hosted-environments#network-paths-with-a-self-hosted-agent-proxy) / [English](https://code.claude.com/docs/en/self-hosted-environments#network-paths-with-a-self-hosted-agent-proxy)
- **Claude Ship の管理を任せる権限ができた**（`claude-ship` ほか 16 ページ。詳細はハイライト 3 参照）
- **strict sandbox mode をオンにしたまま iOS シミュレーターで試す h3 ができた**（`desktop-ios-simulator` の h3「Test your app with strict sandbox mode on」）。ユーザー・プロジェクト・ローカルの設定で Bash のサンドボックスと strict sandbox mode がオンだと、Claude のシミュレーターのツールは、Mac でサンドボックスの外で走るビルド・実行・URL を開く操作を拒みます。そのまま試すには、Xcode からシミュレーターでアプリを走らせ、そのシミュレーターでのタップ・入力・スクリーンショットを Claude に頼みます。Claude にビルドと実行をさせるには、デスクトップアプリの **Settings > Code** か **Settings > Claude Code** で **Strict sandbox mode** をオフにし、設定ファイルに残る `"allowUnsandboxedCommands": false` を外します — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#test-your-app-with-strict-sandbox-mode-on) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#test-your-app-with-strict-sandbox-mode-on)
- **mod がプロンプトの横に描けるようになった**（`plugins/mods/interface` の「Pick where to draw」の **Beside the prompt** のタブ）。`BesidePrompt` に描くと、ターミナルの右下のプロンプトの横に、`e.props.maxColumns` の列以内の短い状態を出せます。v2.1.331 以降と、ターミナルではフルスクリーンの描画（`/tui fullscreen`）が要ります。例は、ツールの呼び出しの数とともに `busy` か `idle` を示すものです — [日本語](https://code.claude.com/docs/ja/plugins/mods/interface#pick-where-to-draw) / [English](https://code.claude.com/docs/en/plugins/mods/interface#pick-where-to-draw)
- **Claude Desktop の Code タブで Claude Platform on AWS と Claude Models on Google Cloud (Anthropic managed) を使う案内が加わった**（`claude-platform-on-aws`・`claude-models-on-google-cloud-anthropic-managed`・`feature-availability`・`platforms`）。両方のページから Claude Desktop on 3P の設定のガイドへのリンクが加わり、`feature-availability` の Claude Platform on AWS のタブでは、一部だけ使える機能に Desktop（Claude Desktop on 3P 経由、Claude Desktop v19.9903.0 以降）が加わりました。Google Cloud (Anthropic managed) のタブの Desktop にも同じ版の条件が付き、Claude Desktop on 3P が Code タブを動かす先は「対応するクラウドのプロバイダー」という書き方になっています — [日本語](https://code.claude.com/docs/ja/feature-availability#summary-by-provider) / [English](https://code.claude.com/docs/en/feature-availability#summary-by-provider)
- Added: `claude -p --output-format json` の `earlier_results`。バックグラウンドの作業が次のターンを始めたときの、前のターンの答えです
- Added: `ctrl+x d`。止められたサイトかコマンドを拒否して、次のプロンプトに進みます
- Added: Ghostty と kitty のフルスクリーンのトランスクリプトの画像のサムネイル（他社のプロバイダーを除く）。クリックで拡大し、`CLAUDE_CODE_IMAGE_THUMBNAILS=0` でオフにします
- Added: フルスクリーンで、リンクにカーソルを合わせるとアドレスを示すツールチップ（他社のプロバイダーを除く）
- Added: Ghostty・kitty・foot のフルスクリーンで、ボタンとリンクの上に出る手の形のポインター（他社のプロバイダーを除く）
- Added: Claude Opus 4.1 の提供終了の警告。Bedrock では 2027年1月8日に終わり、Vertex では 2026年9月14日に終わっています。`/model` で切り替えます
- Added: `claude doctor` の Claude in Chrome の欄。組織のポリシーがオフにしているときに出て、そのポリシーのキーの名前を示します
- Added: macOS と Linux の `claude doctor` の警告。自分の設定にある Windows の形式のサンドボックスのパスと、自分のサンドボックスの設定をオフにする管理設定の `sandbox.enabled: false` について出ます
- Mods: Added: `$.mcp.call` の `{ asApp: true }`。app 専用（`_meta.ui.visibility: ["app"]`）の MCP ツールを呼べます。これらのツールはモデルからは隠れたままです
- Self-hosted runner: Added: `claude self-hosted-agent-proxy` による、self-hosted の環境での Claude Tag の設定への対応（public beta、Linux。詳細はハイライト 1 参照）
- Self-hosted runner: Added: `--hide-token-from-sandbox`（Windows を除く）。Bash のサンドボックスのコマンドには、セッションのトークンの代わりの値を渡します
- [VSCode] Added: `/plugin install <plugin>@<marketplace>` と `/plugin install <plugin> --marketplace <source>`。そのプラグインのインストールの手順を開きます
- [Claude Code on the web] Added: クラウド環境のセットアップスクリプトの `with-network-secrets`。コマンドの前に付けると、社内のレジストリーなどに環境のネットワークのシークレットを使えます（ページ側の説明は前回のサマリで扱いました）
- [Code Review] Added: Code Review の管理設定の費用の CSV の「Pull request」の選択肢。選んだ期間にレビューしたプルリクエストごとに 1 行で、レビューの回数と費用が入ります

**機能改善**

- **auto モードの確認の日付に合わせた手直し**（`auto-mode-classifier-billing`・`errors`・`permission-modes`・`workflows`・`env-vars`・`llm-gateway-protocol`・`claude-apps-gateway`・`claude-models-on-google-cloud-anthropic-managed`。詳細はハイライト 2 参照）。`claude-models-on-google-cloud-anthropic-managed` では、つなぐ手順も、前提の一覧と 4 つの手順（認証情報の作成・変数の設定・プロバイダーの確認・テストのプロンプト）に分かれました
- **MCP のスキルの一般提供と既定の変更**（`mcp`・`skills`・`settings-reference`。詳細はハイライト 4 参照）
- **Code Review・PR Steward・Claude Approvals の各ページに Claude Ship admin が加わった**（`admin-setup`・`approvals`・`approvals-github-rules`・`approvals-policy`・`approvals-pull-requests`・`approvals-setup`・`approvals-troubleshooting`・`code-review`・`code-review-local`・`code-review-pull-requests`・`code-review-setup`・`code-review-troubleshooting`・`pr-steward`・`pr-steward-pull-requests`・`pr-steward-setup`・`pr-steward-troubleshooting`。詳細はハイライト 3 参照）。`approvals-troubleshooting` の h3 は「Ask an Owner or Claude Ship admin to check your Claude organization」になりました。`pr-steward-setup` では、self-hosted の環境の PR Steward がバンドルを使えるのはセルフホスト型 Agent Proxy を通したときだけ、と改められ、GitHub で要る権限も「加える各リポジトリーへの push の権限」になっています
- **Claude Approvals の分類器がフォークのプルリクエストでも `tools` を使うようになった**（`approvals-classifiers` の「`tools`」）。Approvals は、フォークや外部の貢献者のプルリクエスト（作成者が走りを誘導する文を書ける）でも、`comment` と `labels` を含む `tools` の項目を走りに使わせます。これまでは、フォークのプルリクエストなどでは、コメント・ラベル・レビューのスレッド・GitHub のレビューの依頼を加えない、と書かれていました。メンテナーがフォークのコミットを保証した後、プルリクエストの文が走りを誘導して、シークレットを使うワークフローを始める `safe-to-test` のラベルを付けさせうる、という例も加わっています — [日本語](https://code.claude.com/docs/ja/approvals-classifiers#tools) / [English](https://code.claude.com/docs/en/approvals-classifiers#tools)
- **フォルダーを信頼する前にリポジトリーの `.claude/` と `.mcp.json` を読むよう加わった**（`permissions`・`channels-reference`）。信頼したフォルダーのファイルは、フックや `apiKeyHelper` の設定でパソコンのコマンドを走らせられるので、自分で書いていないリポジトリーでは、サブディレクトリーのものも含めて読んでから信頼します。信頼のダイアログが規則とディレクトリーを一覧するという説明は外れました（changelog の、ダイアログが信頼するフォルダーと警告 1 つとリンクだけを示す変更に当たります）。`channels-reference` でも、信頼のダイアログで選ぶのが **Yes** で始まる選択肢に改められています — [日本語](https://code.claude.com/docs/ja/permissions#project-allow-rules-and-workspace-trust) / [English](https://code.claude.com/docs/en/permissions#project-allow-rules-and-workspace-trust)
- **プラグインを外したときのデータの扱いの説明が改められた**（`plugins/cli-reference`・`plugins/loading`・`plugins/manifest-reference`・`plugins/security`）。ほかのスコープかほかのプロジェクトにまだ入っているプラグインを外しても、保存したオプション・シークレット・データのディレクトリー（`~/.claude/plugins/data/<id>/`）は残ります。最後の 1 つを外すと消えますが、`--keep-data` を付けるか、`/plugin` が尋ねたときに **Yes, uninstall and keep its data** を選ぶと、データのディレクトリーは残ります。`--json` の `keptData` は、ほかのインストールがあるだけで残った場合は `false` です — [日本語](https://code.claude.com/docs/ja/plugins/cli-reference#what-an-uninstall-deletes-and-keeps) / [English](https://code.claude.com/docs/en/plugins/cli-reference#what-an-uninstall-deletes-and-keeps)
- **`/ship` と `/steward` のサインインとメッセージの説明が加わった**（`ship-command`・`ship-command-troubleshooting`）。**Sign in to gitlab.com** のようなダイアログにもトークンを貼れるようになり、貼ったトークンは macOS の Keychain か Claude のログインとともに保存されます。トラブルシューティングには `Nothing pushed: the sandbox is on`・`Couldn't reach`・`rejected your token` などのメッセージが加わり、`Claude Code's sandbox would stop the watch` は v2.1.352 より前のもの、と書き分けられました。Claude が自分の判断で動くときに止めるのは、Claude の直接の `gh` と `git` のマージなどのコマンドだ、とも改められています — [日本語](https://code.claude.com/docs/ja/ship-command#sign-in-to-your-code-host) / [English](https://code.claude.com/docs/en/ship-command#sign-in-to-your-code-host)
- **使用量を報告する Project の決まり方が改められた**（`settings-reference` の h4「Which source sets the Project」・`commands`・`costs`）。クラウドのセッションでは、Anthropic のサーバーが割り当てる Project だけを送ります（環境に v2.1.332 以降が要る）。ほかのセッションでは、claude.ai の Project のスレッドを走らせる Remote Control のセッションのサーバーの割り当てが最初に来ます。Git のチェックアウトのサブフォルダーで始めると、そのサブフォルダーの `.claude/settings.json` の Project がルートのものより優先し、ルートまでの上のフォルダーのものも使えます（v2.1.339 以降）。Project ごとの使用量は自己申告で、管理設定の `attributionProject` で、設定ファイルや `--settings` からは変えられないようにできる（起動前の `CLAUDE_CODE_ATTRIBUTION_PROJECT` では変えられる）とも加わりました。`/project` と `/tags` の「in beta」は外れ、`costs` には、対象の Enterprise プランでコストコードごとの支出を見る案内が加わっています — [日本語](https://code.claude.com/docs/ja/settings-reference#which-source-sets-the-project) / [English](https://code.claude.com/docs/en/settings-reference#which-source-sets-the-project)
- **Bypass permissions モードの説明が改められた**（`desktop`・`permission-modes`）。Desktop のモードの表で、Bypass permissions は「ほとんどの許可のプロンプトを飛ばす」になり、外部のサイトの安全確認を例外に挙げる記述が外れました。外部のサイトでの書き込みの操作の確認は、v2.1.345 以降の Bypass permissions モードでは飛ばされることがあります。`permission-modes` にも、Claude in Chrome の操作と、v2.1.345 以降の Desktop の Browser のペインの操作が、このモードで安全確認と許可のプロンプトを飛ばしうる、と加わりました — [日本語](https://code.claude.com/docs/ja/permission-modes#skip-all-checks-with-bypasspermissions-mode) / [English](https://code.claude.com/docs/en/permission-modes#skip-all-checks-with-bypasspermissions-mode)
- **macOS 27.3 以降でアクセシビリティを許す手順が加わった**（`computer-use` の「Enable computer use」）。**System Settings > Privacy & Security > System & App Protection Override** で **+** を押してターミナルのアプリを加え、**Override System Protections** を押します（ターミナルのアプリが Mac 全体を操作できるようになります）。**Choose Apps** を押すと Claude はクリックや入力を確実にできないので、押してしまったら一度外して **+** で加え直します — [日本語](https://code.claude.com/docs/ja/computer-use#enable-computer-use) / [English](https://code.claude.com/docs/en/computer-use#enable-computer-use)
- **共有の環境でのドメインの許し方の案内が加わった**（`cloud-environments`）。HIPAA の統合の構成を適用した組織では、**Allow network egress** で許したドメインが共有の環境には入らないので、「Allow a domain in a shared environment」の手順に従います。self-hosted の環境を使えるのは、組織で使える場合だけ、と改められました — [日本語](https://code.claude.com/docs/ja/cloud-environments#turn-off-personal-environments) / [English](https://code.claude.com/docs/en/cloud-environments#turn-off-personal-environments)
- **繰り返しのスケジュールタスクの期限の節が改められた**（`scheduled-tasks` の h3「When a recurring task expires」、これまでの「Recurring task expiry」）。繰り返しのタスクは作ってから 30 日で期限が切れ、セッションがまだ動いていれば最後に 1 回走ってから消えます。v2.1.330 より前に作った固定間隔のループなどは、7 日の期限のままです — [日本語](https://code.claude.com/docs/ja/scheduled-tasks#when-a-recurring-task-expires) / [English](https://code.claude.com/docs/en/scheduled-tasks#when-a-recurring-task-expires)
- **Team プランでは Project coordinator の設定が既定でオンになりうると書かれた**（`claude-projects`）。オフにする手順（「Turn Projects off」）に従えばよく、通知の **Keep disabled** を選ぶ h4「Keep Projects off on a Team plan」は外れました — [日本語](https://code.claude.com/docs/ja/claude-projects#turn-projects-on-for-your-organization) / [English](https://code.claude.com/docs/en/claude-projects#turn-projects-on-for-your-organization)
- **Console のワークスペースの rate limit の注記が改められた**（`costs`）。このワークスペースの Claude Code の通信が組織の API の rate limit に数えられるのは、これまでの「独自の rate limit がある組織」から「ほとんどの組織」になりました — [日本語](https://code.claude.com/docs/ja/costs#claude-console) / [English](https://code.claude.com/docs/en/costs#claude-console)
- Changed: MCP サーバーのスキルが一般提供になりました（詳細はハイライト 4 参照）
- Changed: `ANTHROPIC_AUTH_TOKEN` と独自の `ANTHROPIC_BASE_URL` を使う要求の `x-api-key`。`ANTHROPIC_API_KEY`・`apiKeyHelper`・独自のヘッダーだけが設定します。プロキシが 401 を返すなら、どれかを設定します
- Changed: auto モードが、設定の止める規則（`permissions.deny`・`autoMode.soft_deny`・`autoMode.hard_deny`）を、どのプロバイダーでも Claude に示すようになりました。Claude がそれに当たることが減ります
- Changed: Claude が示すリンクからの MCP のサインイン。ブラウザーで終えた後、No を選んだ状態で確認を求めます。尋ねられないセッションは `/mcp` に送られます
- Changed: 起動時のフォルダーの信頼のダイアログ。規則・フック・設定ファイルの一覧の代わりに、信頼するフォルダーかリポジトリー、警告 1 つ、ドキュメントへのリンクだけを示します
- Changed: サンドボックスが止めたサイトについてのプロンプト。止められた呼び出しの下の短い 2 行になり、許したサイトは緑の行で示します
- Changed: サンドボックスのサイトの「always allow」。フォアグラウンドのセッションでは、`/permissions` でその規則を消すとすぐに、再起動なしで終わります
- Changed: `/background`。走っているサンドボックスのコマンドがネットワークのアクセスを失うときは、先に尋ねます
- Changed: Web の取得。プロンプトの下のサブエージェントの行や、別の「Message from @web-fetch」の行なしに、1 つのツールの呼び出しとして示します
- Changed: Mac の Reduce Motion の設定がオンのとき、ほとんどのアニメーションが止まります。戻すには `/config` で「Reduce motion」をオフにします
- Changed: フルスクリーンの `/model` などのダイアログで、トランスクリプトを暗くします（他社のプロバイダーを除く）。`CLAUDE_CODE_DIM_BEHIND_DIALOGS=0` でオフにします
- Changed: 見えない文字を `U+` のコードで示し、写した文字列にも含めます（他社のプロバイダーを除く）。`CLAUDE_CODE_SHOW_HIDDEN_CHARACTERS=0` でオフにします
- Changed: ほとんどの claude.ai のアカウントのデスクトップの通知に、セッションの名前と Claude の返答の冒頭を示します。隠すには `/config` で「Show previews in local notifications」をオフにします
- Changed: ユーザー設定の `disableAllHooks`・`disableSkillShellExecution`・`"skipWebFetchPreflight": false` が、プロジェクトの `.claude/settings.json` より優先するようになりました（`settings.local.json` よりは優先しません）
- Changed: `mcp_tool` フック。サーバーの接続かセッションが切れたとき、守っている操作を止めることがあります。操作を進めるには、フックに `"onFailure": "continue"` を設定します
- Changed: ゲートウェイの管理設定が `sandbox.autoAllowBashIfSandboxed` をオンにすると、承認を求めます
- Changed: `claude plugin disable --all`。既定でオンの組み込みのプラグインには触れません。前の実行でオフにしたものは `claude plugin enable cc-plugin-<name>@builtin` で戻します
- Changed（2027年1月6日から）: ネイティブのインストールは、リリースチャネルが 2.1.353 より前のリリースに戻っても、その版にとどまります。`claude install <version>` では引き続きその版を入れられます
- Removed: auto モードに初めて切り替えたときにターミナルに出る長い案内
- Self-hosted runner: Changed: （breaking）ワークスペースの信頼のない git の読み取り。分割インデックス（split index）では失敗し（`git update-index --no-split-index` で戻せます）、サブモジュールを検索しません
- [VSCode] Changed: 止められたサイトについてのサンドボックスの質問。メッセージ欄の上のカードの代わりに、止められたコマンドの下に短い答えとともに出ます
- [VSCode] Changed: 開いているタブを一覧するツールと、最近のターミナルのコマンドを読むツール。テレメトリーがオフでも使え、前者は Bedrock・Vertex・Foundry でも使えます
- [VSCode] Changed: 「Anthropic Console」のサインイン。ほとんどの構成で API キーを作らなくなりました。作るには「Anthropic Console (API key)」を選びます
- [Claude Code on the web] Deprecated: DSA か元の Diffie-Hellman にしか対応しないサーバーへのクラウドのセッションからの接続。2027年1月4日以降に終わるので、それまでにサーバーを更新します
- [Code Review] Changed: コンパイラーや型チェッカーが見つけるエラーを探さなくなり、実行したときに表れるバグに絞ってコメントします
- Improved: Bash の許可のプロンプト。`rm -rf build` のように相対パスの `rm -r` だけのコマンドでは、コマンドが走るフォルダーを示します
- Improved: auto モードがコマンドを止めた後のプロンプト。Claude によるコマンドの説明を示し、auto モードが止めた理由を示すときだけ出ます
- Improved: ワークフロー。クラウドと Remote Control のセッションでは再起動の後に自分で続けられ、再開したワークフローは、順不同で終わっていたエージェントを走らせ直しません
- Improved: Bedrock・Vertex・Foundry と、テレメトリーがオフのときの自動圧縮。コードや英語以外の文字で始まるのが遅すぎることがなくなり、その間に送ったメッセージを Claude がすぐ後に読みます
- Improved: デスクトップアプリで使ったセッションの `claude --resume`。アプリから Claude への注記が 1 行になり、自分のメッセージとして示されなくなりました
- Improved: ターン中の CPU の使用量（とくに許可のルールが多いとき）
- Improved: `/claude-api` スキル。C# の Managed Agents と、Ruby と Rust のバッチとファイルの手引きが加わり、今の Anthropic SDK に合い、その組み込みのヘルパーを使うコードを書きます
- [Claude Code on the web] Improved: スケジュールタスクの知らせ。実行が始まった後に失敗したときにも知らせを受けられ（使用量の上限を除く）、ふつうは次に成功するまで 1 回です

**バグ修正**

- 管理設定の `sandbox` の値が `false` のように不正なとき、macOS でサンドボックスがオンになってすべてのサイトを止める問題を修正（2.1.352 で起きた不具合）
- プラグインの元のマーケットプレイスが一覧から外し、`forceRemoveDeletedPlugins` がオンのとき、管理設定の `pluginRedirects` が移す前に、プラグインの設定・シークレット・データが消される問題を修正
- Claude Code を始めたフォルダーの名前が変わるか消えた後に、サブエージェントが空のフォルダーで始まる問題を修正（2.1.348 で起きた不具合）
- GitHub の Update branch のようにほかから push された後、`--teleport` がクラウドのセッションのブランチへの切り替えを拒む問題を修正。セッション自身の最後のコミットを使うようになりました（2.1.348 で起きた不具合）
- Bash ツールで `-prune` と `-delete` の両方を使う `find` のコマンドが、除いたフォルダーのファイルを消す問題を修正（macOS と Linux）。こうしたコマンドは拒まれるようになりました
- チェックポイントのない会話に `/resume` した後、前の会話だけが編集したファイルを `/rewind` が上書きか削除する問題を修正
- 圧縮したセッションを再起動なしで再開した後、macOS と Windows で `/rewind` が誤った文を戻す問題と、再開したセッションで、取り消したプロンプトが変えたファイルを飛ばす問題を修正
- 小さなファイルのほかの行を @ で挙げた後や、Claude が読んでいる間に Jupyter のノートブックを保存したとき、保存した自分の編集を Claude が上書きする問題を修正
- `claude purge` が、似た名前のプロジェクトと共有するメモリーなどのファイルを消す問題（残して一覧するようになりました）と、一部のサブフォルダーのセッションを飛ばす問題を修正
- Python の `urllib` のようにサーバーが先に接続を閉じると、サンドボックスのコマンドが HTTPS のダウンロードの終わりを失う問題を修正（anthropics/claude-code#99650）
- Bedrock・Vertex・Foundry か、テレメトリーがオフのとき、列に並んだメッセージ・バックグラウンドのタスクの報告・実行中の `/goal` が、止めた作業を始め直す問題を修正
- セッションがバックグラウンドに移る途中でターミナルを閉じると、バックグラウンドのコマンドが止まる問題を修正
- Ctrl+X Ctrl+K でバックグラウンドのエージェントを止めると、終わったバックグラウンドのコマンドとエージェントの結果を Claude が見落とす問題を修正
- 返答が途中でフォールバックのモデルに切り替わると、`claude -p` と SDK が空の結果を返す問題を修正
- バックグラウンドの作業か別のセッションのメッセージが後のターンを始めると、`claude -p --output-format json --json-schema` の結果に `structured_output` がない問題を修正
- Claude がとても深く入れ子になった入力でツールを呼んだ後、会話のそれ以降のメッセージがすべて API のエラーで失敗する問題を修正
- システムプロンプトが空白だけのとき、すべてのターンが 400 のエラーで失敗する問題を修正
- `--tools ""` ですべてのツールをオフにすると、Claude が作り上げたツールの呼び出しとテストの結果を書く問題を修正
- 列に並んだツールの呼び出しの 1 つに No と答えると、すべてを拒否したと Claude に伝わる問題と、デスクトップアプリと VS Code で、別の呼び出しを拒否すると走っている呼び出しを拒否したと伝わる問題を修正
- 短い `sleep` か Playwright の `browser_wait_for` の後に置いたツールの呼び出しが待ちの終わる前に走り、Claude が古いページかファイルを見ることがある問題を修正
- 安全確認を Opus 5 で走らせたときに失敗し、auto モードが一部の操作を拒む問題を修正
- 設定が組み込みの `WebSearch` か `WebFetch` を拒むとき、auto モードで Claude が MCP の Web 検索か取得のツールを使わない問題を修正
- Claude が並べたもののまだ始めていないファイルの読み取りと検索が、auto モードに切り替えた後も承認を求める問題を修正
- フックがその呼び出しか同じ返答の前の呼び出しを変えた後、auto モードがツールの呼び出しを 1 回拒み、Claude が送り直す必要があった問題を修正
- auto モードがファイル・Chrome・ワークフローについて尋ねた理由を、許可のプロンプトが示さない問題を修正
- `SubagentHandback` で報告するサブエージェントを `SubagentStop` フックが止められない問題を修正（`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` 回まで）。`last_assistant_message` にその報告が入ります
- Bash のコマンドがプロジェクトの外のフォルダーで終わった後、`FileChanged` フックがその `matcher` のファイルで発火しなくなる問題を修正
- Bedrock・Vertex・Foundry とゲートウェイの長いセッションで、添付した画像とファイルが新しいツールのスクリーンショットより先に落とされる問題と、落とした画像か PDF を Claude が添付されていないと言う問題を修正
- ツールが多いか指示のファイルが大きいセッションで、アイドルのときの圧縮が、ほとんど何も空けずに休止のたびに繰り返される問題を修正
- 自動圧縮が失敗し続けても、Claude Desktop の Code タブとクラウドのセッションが何も示さない問題を修正
- HTTP サーバーの通知のストリームだけが切れたときか、サーバーの質問に答えるのを待っている間に、MCP ツールの呼び出しが「transport dropped mid-call」か「connection closed」で失敗する問題を修正
- 再起動の後に「Invalid session ID」のようなエラーを返す HTTP の MCP サーバーに、Claude Code がつなぎ直さない問題を修正
- HTTP サーバーが別の要求の認証情報を拒んだ後、MCP ツールの呼び出しが 2 回走ることがある問題を修正
- つないだローカル（stdio）の MCP サーバーの stderr がデバッグログに入らない問題を修正
- サーバーの接続の直後に始まったツールの呼び出しが走っている間に MCP のツールの一覧の変化を見落とす問題と、古いツールの一覧が遅れて届くと新しいツールが消える問題を修正
- Stop が、サーバーの再起動を待つ MCP ツールの呼び出しを終わらせない問題と、クラウド・SDK・Remote Control のセッションで、メッセージがターンを中断した後も走っている Bash のコマンドを終わらせない問題を修正
- git が Git LFS の設定なのに `git-lfs` がないとき、マーケットプレイスとプラグインのインストールと更新が失敗する問題を修正。ファイルが LFS のポインターとして届いたときは、そう示すようになりました
- `/plugin`・`/plugin enable`・`/plugin disable`・Uninstall の後に Enter を押し続けると、誤ってプラグインを入れるか、別のプラグインをオンかオフにする問題を修正
- `claude plugin install --config` が新しいオプションの値を保存した後も「already installed」とだけ示す問題を修正（anthropics/claude-code#102304）
- 拡張子のために読み込まれない `plugin.json` の `commands`・`outputStyles`・`workflows` のファイルを、`claude plugin validate --strict` が通す問題を修正（anthropics/claude-code#114158）
- Claude Code がログインを更新している間に、起動時に Ctrl+C を押すか、macOS で押し続けて終了すると、サインアウトされることがある問題を修正
- 自分の設定で `CLAUDE_CONFIG_DIR` を設定しているとき、macOS で起動時に保存したログインが読み込まれない問題を修正
- 組織が Enterprise に移った後、次の `/login` まで Claude Code が Team のプランのままになる問題を修正
- `Proxy-Connection: close` を付けるか ALPN なしで送った接続を切るプロキシの後ろで、組織のポリシーと管理設定が読み込まれない問題を修正
- `~/.bash_profile` のようなログインのファイルが `exec` で別のシェルを始める所で Bash のコマンドが走らない問題と、`module load` と `spack load` が「command not found」のエラーで失敗する問題を修正
- デスクトップアプリの Code タブで、Bash のコマンドのたびに `~/.zprofile` のような遅いログインのファイルを待ち直す問題を修正
- セッションのフォルダーか、`path` に渡したネットワークか WSL のフォルダーがないとき、Grep と Glob が「No files found」と答える問題を修正
- Claude が許すか止めるサイトを URL か `*.example.com` のような先頭のワイルドカードで書くと、Web 検索が失敗する問題を修正
- サイトが接続を拒んだとき、`http://` のアドレスを HTTPS に切り替えたことを WebFetch が示さない問題を修正（anthropics/claude-code#100990）
- 大きなリポジトリーの索引を作っている間に `/clear` を実行した後か、プロジェクトの `.claude` の中のフォルダーが I/O のエラーを出すとき、`@` がファイルを見つけない問題を修正
- コミットのない git のリポジトリーで、バックグラウンドのセッションがファイルを編集できない問題を修正。最初のコミットまではフォルダーを直接編集します
- プロンプトがファイルのパスで始まると `ultrathink` が無視される問題を修正
- Ctrl+C で中断した `claude install` が成功と報告する問題（コード 130 で終わるようになりました）と、同梱の ripgrep が失敗しても `claude doctor` が検索を OK と報告する問題を修正
- 一覧するときに、Claude が最初の 20 を超えるクラウドのスケジュールタスクを見落とす問題を修正
- モノレポのルートから始めたとき、`/run-skill-generator` がアプリの既存の run スキルを見落とす問題を修正（anthropics/claude-code#81842）
- 「bash output unavailable」の知らせが、読み取りの失敗のたびにほかの Claude Code のプロセスのせいにする問題を修正（anthropics/claude-code#89161）
- `memory` と `isolation: worktree` を持つサブエージェントが、親のセッションのディレクトリーに空のメモリーのフォルダーを残す問題を修正（anthropics/claude-code#103308）
- 列に並んだコマンドかメッセージ、チームメイトの報告の後に、サンドボックスのネットワークのプロンプトが消える問題を修正（複数のサイトが止められたときも）
- サンドボックスのプロンプトが出ている間に、止められたコマンドをクリックするか、ウィンドウの大きさを変えるか、バックグラウンドのセッションを開くと、フルスクリーンがクラッシュする問題を修正
- `claude agents` が長い質問を 1 行に切る問題と、バックグラウンドのセッションの 2 つ目の質問が、1 つ目に答えた後に消える問題を修正
- サンドボックスがネットワークのアクセスを止めたコマンドの出力に Claude 向けの指示が出る問題と、Claude のアプリで、入れ子のサブエージェントの報告の代わりにそれが出る問題を修正
- Windows Terminal から始めた WSL のセッションで色があせる問題を修正（anthropics/claude-code#96982）
- ポートの後に中国語・日本語・韓国語の文字が続くと `http://localhost:3000` のようなリンクが壊れる問題と、Claude Desktop で Claude が `pbcopy` で写した英語以外の文字が化けて貼られる問題を修正
- vim モードが、ラテン文字の単語と隣の日本語・中国語・韓国語の文字を 1 つの単語として扱う問題を修正（anthropics/claude-code#103206）
- `/diff` が Claude の作った各ファイルに余分な空行を 1 つ数える問題（anthropics/claude-code#93710）と、タブで長いリポジトリーの名前を切って同じに見せる問題を修正
- urxvt のフルスクリーンで、ホイールを回した後にマウスを動かすとスクロールする問題（anthropics/claude-code#110876）と、幅いっぱいのツールの要約の下に空の行が出る問題（anthropics/claude-code#105395）を修正
- `/stats` の箇条書きがグラフの色と合わない問題（anthropics/claude-code#85473）と、返答のインラインのコードが独自のテーマの `permission` の色を無視する問題（anthropics/claude-code#73837）を修正
- macOS の Terminal のスクリーンリーダーのモードで、VoiceOver が一部の短い返答を飛ばす問題を修正
- macOS の Terminal のスクリーンリーダーのモードで、矢印キーで移った最初の `/` か `@` の候補の一部だけを VoiceOver が読む問題を修正
- macOS の Terminal のスクリーンリーダーのモードで、Shift+Tab の後か、計画かすべての編集を承認した後に、VoiceOver が新しい許可モードを言わない問題を修正
- Windows のスクリーンリーダーのモードで、NVDA がはい／いいえの質問の一部を飛ばす問題を修正
- Agent teams: まだブロックされているタスクをエージェントが取るとき、`TaskUpdate` が警告しない問題を修正（anthropics/claude-code#101029）
- Mods: `$.config.set` で設定したテーマが再起動まで効かず、次の `$.config.list()` に出ない問題を修正（anthropics/claude-code#102379）
- Mods: 値を伏せうるフックがないとき、`$.mcp.call` が `structuredContent`・`_meta`・長い結果を失う問題を修正（anthropics/claude-code#115958）
- Remote Control: Claude の作業中にターミナルのセッションに送った `/usage`・`/goal`・`/rename` などのコマンドの答えが、ターンの終わりまで出ない問題を修正
- Remote Control: テレメトリーがオフ（`DISABLE_TELEMETRY` か `DO_NOT_TRACK`）のとき、返答が書かれるそばからではなく、終わってから出る問題を修正
- Remote Control: 止められたサイトかコマンドのプロンプトが、それが出た後に Remote Control がつながるとほかの端末に届かない問題と、終了してセッションを再開した後も残る問題を修正
- Windows: 遅い Git のリポジトリーでコマンドを止めた直後に、スクリプトがファイルを移せないことのほとんどを修正（2.1.348 で起きた不具合）
- Self-hosted runner: 安全確認に 403 を返すゲートウェイの後ろで、auto モードのセッションが古いモデルに移る問題を修正（2.1.352 で起きた不具合）
- [VSCode] ログインが切れた後、開いたウィンドウが 1 分に 1 回ほどの頻度で MCP サーバーを起動し SessionStart フックを走らせる問題を修正
- [VSCode] Opus 4.8 より前のモデルで、編集ですでに直ったエディターのエラーのために、Claude が編集を繰り返すことがある問題を修正（2.1.337 で起きた不具合）
- [VSCode] エディターが忙しい間に、提案された編集の残りをすぐ承認すると、拒否した変更がファイルに書かれる問題を修正
- [VSCode] 遅いリモートの接続で、提案された差分が承認したばかりの編集を取り消すように見える問題と、各変更をチェックマークで承認した後も許可のプロンプトが開いたままになる問題を修正
- [VSCode] 許可のプロンプトで `rm` のコマンドから外したファイルを、Claude がまた消そうとする問題を修正
- [VSCode] 保存できないか自動保存がオフのとき、読むファイルに保存していない変更があることを Claude が知らない問題を修正
- [VSCode] Manual のセッションが、計画の間か、スラッシュコマンドだけを含むときに別のモードで開き直す問題と、素早い Shift+Tab で新しいセッションが始まるモードが変わる問題を修正
- [VSCode] メッセージ欄から外した選択した行が、読み込み直した後に戻る問題と、フックが別のプロンプトを止めたときに、Claude が受け取っていたプロンプトが戻る問題を修正
- [VSCode] 別のタブかターミナルからサインインした後に音声入力がサインインを求める問題と、ターミナルから同じアカウントにもう一度サインインした後もサインインの画面が残る問題を修正
- [VSCode] 新しい見た目が `workbench.colorCustomizations` の `foreground` と `textPreformat.foreground` を無視する問題を修正（anthropics/claude-code#118110）
- [Claude Code on the web] まだ動いているサブエージェントを待っている間に、自動のチェックが Claude にコミットと push をよく指示する問題を修正

**その他**

- **Code Review の設定ページへのリンクの修正**（`github-enterprise-server`・`code-review-setup` など）。**Organization settings > Claude Ship** のリンク先が `claude-code#code-review` から `claude-ship#code-review` になりました
- **`llms.txt` の説明文の手直し**（`pr-steward-troubleshooting`）。セットアップ中のメッセージを見る人が「an Owner」から「you」になりました

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-17.md](./archives/latest/2026-12-17.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-17.md](./archives/latest-detail/2026-12-17.md)

<!--
base_commit: d66b5c189895aadd82365f795ca7149d43c93f6c
head_commit: 961b0041e68ebfd4c1019a7ec6885b62dcacfdb9
generated_at_full: 2026-12-19T15:19:57+09:00
-->
