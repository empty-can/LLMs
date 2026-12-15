---
対象期間: 2026年12月11日 〜 2026年12月14日
作成日: 2026-12-14
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、HIPAA の設定を使う組織でもクラウドのセッションや Remote Control をオンにできるようになり、PR Steward が Renovate や Dependabot のようなボットのプルリクエストでも動くようになりました。LLM ゲートウェイに会社のアカウントでサインインする設定も加わり、changelog には v2.1.347（109 項目、うち breaking が 5 つ）が載っています**。差分に現れたのは 52 ページ（changelog と、外れた 1 ページを含む）で、50 行以上変わった既存のページは 5 つです。新しいページはありません。ほかに、プラグインの community マーケットプレイスが非推奨になりました。

主要なものを以下に挙げます。

1. 統合 HIPAA 設定を適用した組織で、Owner がクラウドのセッション・クラウドのスケジュールタスク・Remote Control をオンにできるようになった（Claude Code に Zero Data Retention を使っている組織では、適用するとそれも終わり、元に戻せない）
2. PR Steward が、リポジトリーの設定に書いたボットのプルリクエストで、チェックの失敗をきっかけに動くようになった
3. LLM ゲートウェイに会社のアカウントでサインインする `inferenceIdpOidc` の設定ができた（v2.1.347 以降）
4. changelog に v2.1.347 が加わった（`CLAUDE_CONFIG_DIR` を設定すると `~/.claude` の指示を読まなくなる、`Bash(rm *)` などの許可のルールが `xargs` に効かなくなるなど、breaking な変更が 5 つ）
5. 2026年12月14日から、ネットワークを絞ったクラウドのセッションで、Console の API キーなどを使う Claude API の呼び出しの一部が失敗する
```

## ハイライト

1. [**統合 HIPAA 設定の組織でクラウドの機能をオンにできるようになった**](./latest-detail.md#1-統合-hipaa-設定の組織でクラウドの機能をオンにできるようになった):  
  これまで、HIPAA の設定を適用した組織では、クラウドのセッションと Remote Control をオンにできませんでした。新しい「統合 HIPAA 設定」を適用すると、Owner がクラウドのセッション・クラウドのスケジュールタスク・Remote Control をオンにできます。適用は元に戻せません
2. [**PR Steward がボットのプルリクエストでも動くようになった**](./latest-detail.md#2-pr-steward-がボットのプルリクエストでも動くようになった):  
  `renovate[bot]` や `dependabot[bot]` のプルリクエストでチェックが失敗すると、PR Steward がひとりでに始まって直そうとします。`.claude/skills/steward/SKILL.md` にボットを書いた github.com のリポジトリーが対象で、上限は 1 つのプルリクエストにつき既定で $10 です
3. [**LLM ゲートウェイに会社のアカウントでサインインできるようになった**](./latest-detail.md#3-llm-ゲートウェイに会社のアカウントでサインインできるようになった):  
  管理設定の `inferenceIdpOidc` で、ゲートウェイのキーを配る代わりに、Microsoft Entra ID や Okta などの会社のアカウントでサインインさせられます（v2.1.347 以降）
4. [**changelog に v2.1.347 が加わった**](./latest-detail.md#4-changelog-に-v21347-が加わった):  
  v2.1.347（2026年12月14日）の 109 項目です。breaking な変更が 5 つあり、`CLAUDE_CONFIG_DIR` を設定したときの指示の読み込み、TLS の証明書の確かめ方、`xargs` 経由の `rm` や `sed` の許可などが変わります
5. [**クラウドのセッションで Claude API の呼び出しの一部が塞がれるようになった**](./latest-detail.md#5-クラウドのセッションで-claude-api-の呼び出しの一部が塞がれるようになった):  
  2026年12月14日から、ネットワークアクセスが **None** か **Limited** のセッションでは、自分のコードが Console の API キーなどで呼ぶ Claude API の一部が HTTP 403 で失敗します。キーを使うプログラムは、手元のマシンや CI に移します

## 新規追加されたページ

（今回の対象期間に新規追加されたページはありません。なお `communications-kit` の 1 ページが外れました。軽微な更新の「その他」を参照）

## 大幅に更新されたページ

- [**HIPAA 対応組織向けに Claude Code をセットアップする**](./latest-detail.md#1-hipaa-setup-にクラウドの機能をオンにする手順が載った) ([日本語](https://code.claude.com/docs/ja/hipaa-setup#cloud-sessions-and-remote-control-under-the-hipaa-configuration) / [English](https://code.claude.com/docs/en/hipaa-setup#cloud-sessions-and-remote-control-under-the-hipaa-configuration)):  
  `hipaa-setup` の 125 行（追加 114・削除 11）。どちらの HIPAA 設定が適用されているかの確かめ方、適用で変わること、クラウドの機能をオンにする 10 の手順、開発者に見える制限の表が加わりました
- [**PR Steward をセットアップする**](./latest-detail.md#2-pr-steward-setup-にボットのプルリクエストの節ができた) ([日本語](https://code.claude.com/docs/ja/pr-steward-setup#run-pr-steward-on-pull-requests-from-bots) / [English](https://code.claude.com/docs/en/pr-steward-setup#run-pr-steward-on-pull-requests-from-bots)):  
  `pr-steward-setup` の 119 行（追加 118・削除 1）。ボットの書き方、GitHub Actions のワークフローへの影響、上限、auto-merge がオンのときの扱い、止め方が載りました
- [**クラウド環境を設定する**](./latest-detail.md#3-cloud-environments-に統合-hipaa-設定でのドメインの許し方が載った) ([日本語](https://code.claude.com/docs/ja/cloud-environments#network-access-with-the-unified-hipaa-configuration) / [English](https://code.claude.com/docs/en/cloud-environments#network-access-with-the-unified-hipaa-configuration)):  
  `cloud-environments` の 84 行（追加 81・削除 3）。統合 HIPAA 設定の組織でドメインを許す手順と、塞がれる Claude API の呼び出しの節が加わりました
- [**組織向けの LLM ゲートウェイをロールアウトする**](./latest-detail.md#4-llm-gateway-rollout-に会社のアカウントでのサインインの手順が載った) ([日本語](https://code.claude.com/docs/ja/llm-gateway-rollout#set-up-sign-in-with-company-accounts) / [English](https://code.claude.com/docs/en/llm-gateway-rollout#set-up-sign-in-with-company-accounts)):  
  `llm-gateway-rollout` の 80 行（追加 77・削除 3）。ID プロバイダーへの登録から開発者への案内まで、7 つの手順が加わりました
- [**すべての設定**](./latest-detail.md#5-settings-reference-に-inferenceidpoidc-が加わった) ([日本語](https://code.claude.com/docs/ja/settings-reference#inferenceidpoidc) / [English](https://code.claude.com/docs/en/settings-reference#inferenceidpoidc)):  
  `settings-reference` の 56 行（追加 50・削除 6）。`inferenceIdpOidc` が加わり、`disableDirectMcpSkills` の `false` がクラウドプロバイダーにも効くと載りました

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）です。対象期間の取り込みは 3 回で、この 3 ファイルが変わったのは `7d2f21a` の 1 回です。内容が変わったのは **52 ページ**（changelog と、外れた `communications-kit` を含む）です。以下は、大幅更新の 5 ページを除くページの変更と、changelog に加わった **v2.1.347（2026年12月14日、109 項目。Added 20・Changed 20・Improvements 7・Bug fixes 62）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- 統合 HIPAA 設定でのクラウドの機能（`remote-control`・`claude-code-on-the-web`・`web-quickstart`・`desktop`・`routines`・`errors`・`legal-and-compliance`・`zero-data-retention`・`admin-setup`。詳細はハイライト 1 参照）
- PR Steward のボットのプルリクエストへの対応（`pr-steward`・`pr-steward-troubleshooting`。詳細はハイライト 2 参照）
- 会社のアカウントでの LLM ゲートウェイへのサインイン（`llm-gateway-connect`・`llm-gateway-protocol`・`llm-gateway`・`gateways`・`authentication`・`managed-settings`・`model-config`。詳細はハイライト 3 参照）
- **クラウドプロバイダーで MCP サーバーのスキルを使えるようになった**（`mcp` の h4「Turn on MCP skills on cloud providers」・`env-vars`・`managed-settings`）。管理設定で `disableDirectMcpSkills` を `false` にすると、Amazon Bedrock・Claude Platform on AWS・Google Cloud（Agent Platform と、Anthropic が管理する Claude Models on Google Cloud）・Microsoft Foundry で使えます（v2.1.347 以降）。Team や Enterprise のメンバー向けにすでに `false` にしている管理設定が、クラウドプロバイダーのセッションにも届くなら、そこでもオンになります。Claude apps gateway や LLM ゲートウェイを通すと使えず、Anthropic はこれらのスキルを検査しません — [日本語](https://code.claude.com/docs/ja/mcp#mcp-skills-on-cloud-providers) / [English](https://code.claude.com/docs/en/mcp#mcp-skills-on-cloud-providers)
- **ゲートウェイの後ろで auto モードの確認が届いているかを調べる節ができた**（`llm-gateway-protocol` の h2「Debug auto mode checks」）。`claude --permission-mode auto` で始め、`/status` の **Auto mode server** の行を最初のプロンプトの前と返答の後に見比べます。値ごとの対処と、ログの要求で `safeguards` や `safeguard_results` が落ちていないかを見る手順があります — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#debug-auto-mode-checks) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#debug-auto-mode-checks)
- **`/code-review` が既定で隠す指摘と、それを出すフラグが載った**（`code-review-local`）。Claude Opus 5.5 と Fable のモデルで effort が `max` 未満なら、もとからあるバグ（Pre-existing）と軽微な問題（Nit）を隠します。セキュリティか `REVIEW.md` に関わるものは隠しません。出すには `--include-nits` と `--include-pre-existing` を付けます（v2.1.339 以降）。`claude -p` と Agent SDK でこの既定が当たるのは v2.1.347 からです。指摘の重さを Important・Pre-existing・Nit に分けた表も加わりました — [日本語](https://code.claude.com/docs/ja/code-review-local#show-nits-and-pre-existing-bugs) / [English](https://code.claude.com/docs/en/code-review-local#show-nits-and-pre-existing-bugs)
- **`/tags` がコマンドの一覧に載った**（`commands`・`agent-teams`）。一部の Enterprise の組織で、管理者が用意したタグを 5 つまで選び、このセッションの使用量に付けます（v2.1.345 以降。クラウドのセッションでは使えません）。`agent-teams` には、分割ペインで使うなら tmux にするよう注意があります — [日本語](https://code.claude.com/docs/ja/commands#all-commands) / [English](https://code.claude.com/docs/en/commands#all-commands)
- Added: 過去のプルリクエストで `/code-review` を試し、`REVIEW.md` の変更が効くかを確かめる `/eval-builder`（有料の Claude のプランでベータ）。ページは前回の差分で加わっています
- Added: auto モードが止めた操作を許すプロンプト。Claude がその操作をせずに止まったときに出ます。ターミナルのコマンドなら、`ctrl+x y` でいつも許し、`ctrl+x o` で 1 回だけ許します
- Added: VS Code とバックグラウンドのセッションで、始めたときと違うアカウントか組織で会話を続ける前に出るプロンプト（順次展開中）
- Added: macOS・Linux・WSL で、ホームフォルダー・ディスク全体・最上位のシステムのフォルダーの `rm` を、スクリプトの中でも拒む確認。self-hosted の runner と、一時的な設定のフォルダーを使うときは対象外です
- Added: API キーか Console のアカウントでサインインしている人向けの `/desktop` と `claude --desktop`。`/desktop` は、セッションを Claude Desktop に写す前に尋ねます（`desktop` と `commands` の `/desktop` の説明は、Claude のサブスクリプションが要るという書き方のままです）
- Added: デバイス管理を使った会社のアカウントでのサインイン（詳細はハイライト 3 参照）
- Added: Bedrock・Vertex・Foundry などのクラウドでの、MCP サーバーのスキル（ベータ）。管理者が管理設定で `disableDirectMcpSkills` を `false` にした場合で、`claude -p` では使えません
- Added: fork と、VS Code と Claude Desktop のサブエージェントでの MCP タスク（時間のかかるツールの呼び出し）。この 2 つのアプリでは Bedrock・Vertex・Foundry でも使えます。`CLAUDE_CODE_DISABLE_MCP_TASKS=1` でオフになります
- Added: Enterprise の Admin Console のサインインが切れる 7 日前からの警告。起動時と `claude -p` の標準エラーに出て、`claude auth status` には日付が出ます
- Added: OpenTelemetry のコレクターに届かないときの、HTTP での送信のやり直しと、送信先の IPv6 アドレスと `user:password@` への対応
- Added: Claude の Artifact ツールの検索。アーティファクトを題名で探せます
- Added: プラグインのマーケットプレイスを外すか `claude plugin prune` を実行して、プラグインの保存したオプションかシークレットを消せなかったときの警告
- Added: `/logout` と `claude auth logout` で、取り消せなかった MCP サーバーのサインインの名前を示す警告
- Self-hosted runner: Added: 再起動しないシークレットの入れ替え。オーケストレーターが `--environment-secret-file` から新しいシークレットを読みます
- Self-hosted runner: Added: Linux でメモリーが少ないときのログの警告と `/metrics` の 2 つのゲージ。runner がポーリングしていない理由がわかる `connected` と `last_error` も `GET /healthz` に加わりました
- [VSCode] Added: 「Show older messages」のボタン。開き直した圧縮済みのセッションと、とても長いセッションで、前のメッセージを呼び戻します
- [VSCode] Added: 新しい見た目の幅を変える `claudeCode.transcriptWidth` の設定（narrow・medium・wide）。既定でも、広いタブをこれまでより広く使います
- [VSCode] Added: 新しい見た目で、チャットのセッションの履歴の Delete ボタン（anthropics/claude-code#91945）と、プロンプトのキャッシュの残り時間（分）（anthropics/claude-code#115157）
- [Claude Code on the web] Added: Team と Enterprise のプランで、個人のクラウド環境をオフにする Owner の設定。メンバーは、組織で共有している環境でしか新しいセッションを始められなくなります
- [Claude Code on the web] Added: クラウドのセッションで Claude がファイルを一度にいくつか送ったときの「Download all」ボタン

**機能改善**

- **失敗したワークフローも `p` で再開できると載った**（`workflows`）。`/workflows` で実行を開いて `p` を押すと、一時停止・停止・失敗のどれからも再開できます。これまでの説明では、`p` は一時停止だけで、停止したものは Claude に頼んで走らせ直していました。失敗したエージェントの後に始まり、すでに終わったエージェントについては、「走り直す」から「走り直すことがある」に改められました — [日本語](https://code.claude.com/docs/ja/workflows#resume-after-a-pause) / [English](https://code.claude.com/docs/en/workflows#resume-after-a-pause)
- **MCP サーバーのスキルの承認の説明が細かくなった**（`mcp`）。auto モードでも、分類器がすべてのプロンプトの代わりをするわけではない、という書き方になりました。**Allow this version** は、ターミナルで表示されたときに選べます。ask のルールか **Restrict to Always ask** があると、plan モードも含め、読み込むたびに承認が要ります — [日本語](https://code.claude.com/docs/ja/mcp#approvals-for-mcp-skills) / [English](https://code.claude.com/docs/en/mcp#approvals-for-mcp-skills)
- **単体の Claude Design が閉じたのに合わせ、デザインシステムの同期の手順が変わった**（`artifacts` の h3「Sync to a design system that moved from standalone Claude Design」・`commands`）。**Settings > Design systems** で移行先のアーティファクトのリンクを探し、`/design-sync` が同期先を尋ねたらそれを渡します。`/design consent` と `/design-login` の説明も「すでに閉じた」に改められました — [日本語](https://code.claude.com/docs/ja/artifacts#move-a-design-system-from-standalone-claude-design) / [English](https://code.claude.com/docs/en/artifacts#move-a-design-system-from-standalone-claude-design)
- **Enterprise で無効にしたモデルが Cowork に残る場合が載った**（`model-config`）。**Organization settings > Models** の **Auto model for unified Chat and Cowork** をオンにすると、対象のメンバーは、無効にしたモデルのうちこの設定が扱うものを、Cowork と統合された会話で引き続き使えます — [日本語](https://code.claude.com/docs/ja/model-config#when-the-allowlist-limits-cowork) / [English](https://code.claude.com/docs/en/model-config#when-the-allowlist-limits-cowork)
- **Code Review の費用の見積もり方が変わった**（`code-review-costs`）。リポジトリーごとの平均は、`claude.ai/analytics/code-review` の **Repository breakdown** の表の **Avg $/run** で見ます。これまでは **Claude Ship** のページの **Cost** の欄でした — [日本語](https://code.claude.com/docs/ja/code-review-costs#estimate-your-spend) / [English](https://code.claude.com/docs/en/code-review-costs#estimate-your-spend)
- **Claude apps gateway の、退職者などのアクセスが切れる時期の説明が慎重になった**（`claude-apps-gateway`・`claude-apps-gateway-config`・`claude-apps-gateway-deploy`・`claude-apps-gateway-on-aws`）。IdP が次のトークンの更新を拒んだ場合に、`ttl_hours` 以内にセッションが切れる、という条件付きの書き方です。「ロックしたキーは手元で上書きできない」という言い切りも、管理設定の階層で当てる、という説明に替わりました — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway#whats-enforced-on-developers) / [English](https://code.claude.com/docs/en/claude-apps-gateway#whats-enforced-on-developers)
- Changed: （breaking）`CLAUDE_CONFIG_DIR` を設定しているときの指示。`~/.claude` の指示を読み込まなくなりました。残すには、そのフォルダーの `CLAUDE.md` に `@~/.claude/CLAUDE.md` を足し、`rules` を `~/.claude/rules` につなぎます
- Changed: （breaking）TLS。認証局の印がないか、別の用途に限った、信頼済みのルート証明書と中間証明書を拒みます。証明書を発行し直し、古いものを外します
- Changed: （breaking）`Bash(rm *)` や `Bash(sed *)` のような Bash の許可のルール。`xargs` がそれらを走らせるときには当たらなくなり、尋ねるか、`claude -p` では拒みます
- Changed: （breaking）Agent SDK のアプリと Claude Code GitHub Actions での、`$` や括弧などシェルの構文を含む読み取り専用の Bash のコマンド。アプリの許可か `Bash` の許可のルールが要るようになりました
- Changed: plan モードで、望むことがはっきりしない点を、計画の前にもっと尋ねるように
- Changed: `/remote-control <message>`。Remote Control をオンにして、そのメッセージを Claude に送ります。セッションの名前は `/rename` で付けます。`/remote-control off` でオフになります
- Changed: `claude remote-control --only-plugins claude-science`。root でも `--dangerously-skip-sandbox` を付ければ使え、ジョブスケジューラーのある場所では GPU について尋ね、ほとんどの更新では尋ね直さなくなりました
- Changed: スキルとコマンドで、`ID$1` のように大文字 1〜2 文字の後に書いた `$N`。書いたまま残ります。代わりに `$ARGUMENTS[1]` を使います
- Changed: `/logout` と `claude auth logout` が、できる場合は、最近使ったサインインを取り消すよう MCP サーバーに頼むように。サーバーによっては、ほかのコンピューターでもサインアウトします
- Changed: 対象を指定しない `/code-review`。Graphite か git-town で積み重ねたブランチでは、今のブランチだけをレビューします。全部をレビューするには `/code-review origin/main...HEAD plus uncommitted changes` とします
- Changed: `/code-review` の指摘。セキュリティか `REVIEW.md` に関わるものに印が付き、印のない指摘はどれも重要なので「Important」の表示はなくなりました
- Changed: ゲートウェイの後ろと Bedrock・Vertex・Foundry での、理由のわからない 400 エラーからの立て直し。1 回やり直し、それでもだめなら `/clear` まで任意の API の機能をオフにします
- Changed: Bedrock・Google Cloud・Claude apps gateway への要求。ベータのヘッダーが 1 つ増えました。プロキシが拒むなら通すようにするか、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` ですべて外します
- Changed: 自分で決めた接続先の URL・ゲートウェイ・Bedrock・Vertex・Foundry で最初の応答を待つ時間。5〜6 分でなく 5 分で終わります。長く待つには `CLAUDE_STREAM_IDLE_TIMEOUT_MS` を上げます
- Changed: Claude にサインインしているとき、Claude がコネクターと Web から保存するファイル。macOS と Linux では自分だけが読め、macOS と Windows ではダウンロードしたものとして印が付きます
- Changed: 新しい `rm` の確認のための、Claude の `PATH`。自分と Claude が交互に使うと Bazel 8 以前がビルドし直すなら、その設定に `--action_env=PATH=<your PATH>` と `--host_action_env=PATH=<your PATH>` を書きます
- Changed: OpenTelemetry の `claude_code.llm_request` のスパン。`gen_ai.request.model` から `[1m]` の印が外れ、`gen_ai.response.id` はメッセージの ID になりました（失敗した要求では付きません）
- Changed: ゲートウェイ向けのヒントのヘッダー。tmux か iTerm2 のペインのチームメイトは、`main` でなく `x-claude-code-request-class: subagent` を送ります
- Changed: mod が、読み込みや読み込み直しなどの決まった行を会話の記録に出さないように。失敗は引き続き出ます
- Self-hosted runner: Changed: （breaking）`--nested-model-access` とサーバー管理の設定を使うセッション。その中で始めた古い Claude Code は拒まれます。更新するか、このオプションをオフにします
- Improved: Bedrock・Google Cloud・Claude apps gateway での `/effort` と `ultrathink`。新しいモデルでは effort を変えてもプロンプトのキャッシュが残り、`ultrathink` のターンは xhigh で走ります
- Improved: Bedrock・Vertex・Foundry とテレメトリーがオフのときの読み取り。@ で付けた短い PDF を開き、長いものは最初の 10 ページを読み、一度に 500 ファイルまで見つけます
- Improved: Bedrock・Vertex・Foundry とテレメトリーがオフのときの圧縮。どのスキルが途中で切れたかを Claude に伝えるので、読み込み直せます
- Improved: フルスクリーンモードでのマウスの操作。スクロールバー、パネルの閉じるボタン、スライダーの矢印が押しやすくなりました
- Improved: スクリーンリーダーモード。見出しと引用はそうだと読み上げ、`/` と `@` は候補の数を伝え、macOS のターミナルの VoiceOver は返答を終わってから読みます
- Windows: Improved: 割り当てたネットワークドライブにあるプロジェクトの起動の速さ
- [VSCode] Improved: 新しい見た目の速さ。長いセッションを開くときと切り替えるとき、検索、打つたびに更新されるようになった `@` の後のファイルの一覧です

**バグ修正**

- `/compact` の後、または新しいプロンプトの直前に圧縮が走ったときに、前の作業を続けて何も尋ねないよう Claude に伝わる問題を修正
- 何を許すかを決めるとき、auto モードがあなたの言ったことを考えに入れない問題を修正（走っているサブエージェントに言ったこと、ターミナルでプロンプトか計画を断ったときに言ったこと、ゲートウェイの後ろで Claude の質問に答えたこと）
- `WebFetch` の許可のルールが、Claude がサブエージェント経由で読むページに当たらない問題を修正（auto モードは 1 つずつレビューし、`Agent` の `ask` のルールがあると尋ねるか `claude -p` で失敗していました）
- ファイアウォール・プロキシ・組織のポリシーが要求を拒んだとき（403）に、`/login` かサインインを案内する問題を修正
- `/mcp` の Re-authenticate が一部のサーバーからサインアウトさせる問題を修正。古いトークンを取り消すには、先に Clear authentication を選びます（anthropics/claude-code#113862）
- HTTP のサーバーの最初のツールの一覧が途中で切れるか、読み込み中に変わると、セッションの間ずっと MCP のツールが欠けるか古いままになる問題を修正
- チャンネル（`--channels`）からのメッセージが、Claude Code がそのツールを並べる前に届くと、ターミナルで失われる問題を修正
- worktree での `claude --continue` が Claude Desktop の会話の古い写しを開く問題と、`/resume` が止めたバックグラウンドの会話を 2 回並べるか、Claude に古い `CLAUDE.md` を渡す問題を修正
- `/rewind` で消したメッセージが始めたエージェントが走り続ける問題と、使えるバックアップがないファイルを知らせない問題を修正。`--rewind-files` は、そのために何も戻せなければ終了コード 1 で終わります
- 読んでいない保存済みのメモリーや、別のセッションが `MEMORY.md` に足した行を、Claude が上書きする問題を修正
- セルに ID のない Jupyter のノートブックで、Claude が違うセルを消すか上書きする問題を修正
- Claude のアプリから遅れてメッセージが届くと、止めたサブエージェントがまた始まる問題と、「Send now」がサブエージェントをバックグラウンドに移さず止めることがある問題を修正
- 名前が report・summary・findings・analysis で始まる `.md` ファイルをサブエージェントが書けない問題を修正（anthropics/claude-code#44657、anthropics/claude-code#81475）
- Claude の作業中に送った画像を、サブエージェントとツールが開けない問題を修正
- スキルとコマンドの中の `$20` のような値段が引数で上書きされる問題を修正。`$N` は 1 桁になったので、10 番目以降には `$ARGUMENTS[10]` を使います（anthropics/claude-code#87109）
- 自分の `enabledPlugins` の設定のプラグインが、まだコンピューターにないと読み込まれない問題（anthropics/claude-code#76759）と、短い `claude -p` の実行で claude.ai のプラグインが読み込まれない問題を修正
- 管理者がサーバー管理の設定から `disableSideloadFlags` を外した後も、`--plugin-dir`・`--mcp-config`・`--agents` を付けたセッションが拒まれる問題を修正
- `CLAUDE_ENV_FILE` に書き足す `SessionStart` フックが、再開と圧縮のたびに同じ行を足す問題を修正（Bash のコマンドがすべて失敗することがありました）
- `/clear` の後に `SessionStart` フックのメッセージが出ない問題、プロンプトでの `mcp_tool` フックのただのテキストが Claude に届かない問題、`claude -p` の起動時にプラグインの `InstructionsLoaded` フックが走らない問題を修正
- フックの `watchPaths` が巨大なフォルダーを指すとき、またはキー割り当てのファイルがとても大きいときの起動時に、打ち込みが数秒固まる問題を修正
- 起動時にメッセージを送るつもりで押した Enter がフルスクリーンを試す案内への同意になり、Claude Code が再起動してメッセージが失われる問題を修正
- effort の設定を落とすか書き換えるゲートウェイの後ろで、`/effort` か圧縮の後のターンがすべて失敗する問題と、LiteLLM が古いモデルに切り替えたときにターンが失敗する問題を修正
- `/ultrareview` の開始中に Esc を押すと、レビューが走り続けて課金されうるのに「cancelled」と出る問題を修正。レビューを止めるか、止められなかったと伝えるようになりました
- Claude が advisor に尋ねた後、起きていないプロンプトのキャッシュの外れを `/cost` とステータスラインが伝える問題を修正（anthropics/claude-code#114031）
- 後の更新の確認が成功しても、赤い「Auto-update failed」の行が終了するまで残る問題を修正
- `claude -p` の plan モードが、計画を出す前に、ないツールを探してターンを使う問題を修正
- `claude purge` が、worktree のものなど、残すメモリーも消すと伝える問題を修正。残すものを警告するようになりました
- リポジトリーの `core.hooksPath` が `~` で始まると、Claude Code が worktree を作った後にその git フックが走らなくなる問題を修正
- tmux と iTerm2 のペインのチームメイトが、そこで `←` を押すか `/background`・`/tui`・`/setup-bedrock`・`/setup-vertex` を実行するとチームから抜ける問題を修正
- `@./` のようなパスの一覧で、Windows では Tab が一覧を閉じる問題と、Enter か Tab が別の語を上書きするか似た名前のファイルを選ぶ問題を修正
- フルスクリーンモードで写したテキストに、`@` と `/` のメニューの後ろの余分な行が入るか、「Jump to bottom」の表示の下の語が欠ける問題を修正
- 狭いウィンドウで、`/memory` のファイル名と `/model` の既定のモデルが切れ、Web 検索の「don't ask again」が隠れる問題を修正
- スクリーンリーダーモードで、バックグラウンドのセッションのプロンプトが Esc しか受け付けない問題と、macOS のターミナルで VoiceOver が新しいテキストを飛ばす問題を修正
- `/design-sync` が一部のフォント・コンポーネント・ドキュメントを落とし、一部のトーストとダイアログを切り取る問題を修正
- ディスクが空きの inode の数を伝えないとき、失敗したコマンドを inode の不足のせいにする問題を修正（anthropics/claude-code#113387）
- 対象の IP アドレスを限った会社の証明書の後ろで、接続に失敗する問題を修正
- mod で、圧縮のフックが消したメッセージが再開で戻る問題、一部のサードパーティのモデルのツールの呼び出しが失われる問題、claude.ai のコネクターが 2 回目のサインインを求める問題を修正
- macOS: ワイルドカードの `Read` の deny のルールがあると、ネットワークドライブとクラウドのドライブで、サンドボックスの中のコマンドが始まるまで数分かかる問題を修正（2.1.346 で起きた不具合）
- Linux: seccomp のプロファイルが `personality` のシステムコールを塞ぐ場所で、Claude Code が起動時に落ちる問題を修正
- Remote Control: Claude が取りかかる前に Stop を押したメッセージが走る問題と、auto モードのプロンプトが待っている間、Claude Desktop と VS Code のセッションが idle に見える問題を修正
- Windows: Astrill VPN が入っていると起動時に落ちる問題を修正
- Windows: フォルダーとファイルのリンクが、見えないエクスプローラーのウィンドウで開く問題を修正
- Self-hosted runner: 1 つのセッションの出力を読めないと、runner が終了してすべてのセッションが止まる問題を修正
- [VSCode] @ で付けたファイルの保存していない変更を Claude が見落とす問題を修正
- [VSCode] コードを巻き戻すと、メッセージを送る前に打って保存していなかったテキストが消える問題を修正
- [VSCode] 提案された差分への編集が、すぐに保存するか承認の前にファイルが変わると失われる問題と、保存時の整形が遅いと Claude の次の編集が失われる問題を修正
- [VSCode] 質問かパーミッションのプロンプトに答えないままにした会話を開き直すと、その後のターンが欠ける問題を修正
- [VSCode] パネルのセッションに戻ったとき、または Kill Terminal の後に、ターミナルで行ったターンが欠ける問題を修正
- [VSCode] `/model` がセッションの最初のモデルに戻したと言いながら、プロンプトが別のモデルに行き続ける問題を修正
- [VSCode] セッションを fork するか巻き戻した後、サブエージェントが前の作業を失う（「No transcript found」）問題を修正
- [VSCode] `@browser` が開くか一覧から選んだ Chrome のタブを、Claude が使えない問題を修正。ページを選んでいなければ、`/clear` でそのタブが閉じます
- [VSCode] `search.followSymlinks` がオフでも @ の候補がリンクをたどる問題と、とても大きいフォルダーでファイルが抜けるか、正確な名前が下のほうに並ぶ問題を修正
- [VSCode] 行の先頭に貼ったコードを送ると、最初の行の字下げが失われる問題を修正
- [VSCode] 大きなメッセージの後、名前を変えたセッションが前の名前に戻る問題を修正
- [VSCode] 録音が始まる前にマイクのボタンが準備できたように見え、最初の言葉が失われる問題を修正
- [VSCode] VS Code のテレメトリーの設定をオフにした後も、作業中・バックグラウンドのタスクの実行中・Remote Control の使用中のセッションが使用状況のイベントを送り続ける問題を修正
- [VSCode] 新しい見た目で、開いたプロンプトの下に打ったテキストが 5 行目から消える問題と、Cursor のサイドバーに Session history と New session がない問題を修正
- [VSCode] 新しい見た目で、計画のタブが開いている間は計画のリンクが効かない問題を修正（anthropics/claude-code#116606）
- [Claude Code on the web] self-hosted の runner のセッションで、MCP サーバーのフォームかリンクの求めが出ず、時間切れまで Claude が待つことがある問題を修正
- [Claude Code on the web] 一部のクラウドのセッションが、保存できない環境の設定の編集を勧める問題を修正
- [Claude Code on the web] Claude の質問で終わったスケジュールタスクの実行が、完了と表示される問題を修正
- [Remote Control] 切断されたターミナルのセッションで、メッセージを送ると Claude が返答しているように見えることがある問題を修正。つながり直すまでメッセージは待つ、とページに出るようになりました

**その他**

- **プラグインの community マーケットプレイスが非推奨になった**（`plugins/anthropic-marketplaces` の h3「Deprecated `claude-community` marketplace」・`plugins/install`・`plugins/overview`・`plugins/security`）。`claude-community` から入れたプラグインは読み込まれなくなることがあります。claude.ai のアカウントでサインインしているなら、`claude.ai/plugins` で同じプラグインを自分のアカウントに足し、`claude plugin disable <plugin>@claude-community` で古いほうをオフにします。公式のマーケットプレイスと比べる表と、community のマーケットプレイスを足す手順は外れました — [日本語](https://code.claude.com/docs/ja/plugins/anthropic-marketplaces#add-the-community-marketplace) / [English](https://code.claude.com/docs/en/plugins/anthropic-marketplaces#add-the-community-marketplace)
- **`communications-kit` のページが外れた**。Claude Code を組織に広めるときの告知文・使い方のヒントの連載・よくある質問の答えをまとめた約 520 行のページで、`llms.txt`・`llms-full.txt`・見出しマップのいずれからもなくなりました
- **サンドボックスのリンクと説明の手直し**: 前回の分割で残っていた `sandboxing` の節へのリンクが、`permission-modes`・`agent-sdk/python`・`agent-sdk/typescript`・`agent-sdk/secure-deployment` では `sandbox-setup` か `sandbox-reference` へ、`admin-setup`・`permissions`・`sandbox-setup`・`sandbox-admin-config` では `sandboxing` のページの先頭へ直されました。`sandboxing` では、セキュリティの境界ではないという警告と、対応する OS の説明がページの先頭近くに移りました。`sandbox-environments` の注意書きは、どの方法でもネットワークに届くセッションは Claude が読めるデータを漏らしうる、という内容に書き直されています
- **そのほかの言い換え**: `skills` の h4「Skill features that don't apply」が「Features Claude Code ignores in MCP skills」になり、`tools-reference` の `ReportFindings` の説明が短くなりました。`artifacts` では、新しいアーティファクトの公開がプロンプトなしで通るかは許可のモードによる、と改められています
- **ページの並べ替え**: `llms-full.txt` の中で `fast-mode` の位置が変わりました。内容の変化はありません。`cloud-environments`・`model-config`・`permissions` は、これまでどおり 2 回ずつ載っています

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-11.md](./archives/latest/2026-12-11.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-11.md](./archives/latest-detail/2026-12-11.md)

<!--
base_commit: 5658fc9915bfd45c543a2e4287f552143d7e5846
head_commit: 7d2f21ab3fae433a2517fd43631f354976683e8c
generated_at_full: 2026-12-15T15:11:11+09:00
-->
