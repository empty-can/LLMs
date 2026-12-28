---
対象期間: 2026年12月26日 〜 2026年12月27日
作成日: 2026-12-27
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、fast mode を作業中にオフにしたときの効き方、プラグインを Anthropic のディレクトリーに出すための組織の条件、手元に残るセッションの記録の消し方が書き込まれました**。差分に現れたのは 35 ページで、うち 50 行以上変わった大幅更新は 6 ページです（最も多いのは `tools-reference` の 129 行）。新規ページと新着情報のページはなく、changelog にも変更はありません。`llms-full.txt` の生の差分は追加 440・削除 331 で、多くは長い段落を一覧や見出しに分ける書き直しです。

主要なものを以下に挙げます。

1. fast mode を作業中にオフにすると、実行中のターンも次の要求から標準の速度になる（v2.1.354 以降）。これまでは、次のターンから変わると説明していた
2. Anthropic のディレクトリーは、Verified でない組織が出すプラグインにフックや手元の MCP サーバーがあると断る。mod は Verified の組織からだけ受け付ける
3. 巻き戻したメッセージが手元に残る場所と消し方の節ができた。トランスクリプトを書かない設定でも、セッションのファイルの一部は残る
4. デスクトップアプリのローカルセッションのテレメトリーに、管理設定で独自の属性とサービス名を付けられる（Claude Desktop v4.20458.0 以降）
5. Projects のプロジェクトの間のメッセージが、Team と Enterprise でも、Owner がオンにすれば使える
```

## ハイライト

1. [**fast mode を作業中にオフにすると、実行中のターンから効く**](./latest-detail.md#1-fast-mode-を作業中にオフにすると実行中のターンから効く):  
  `fast-mode` の「Toggle fast mode while Claude is working」が、オフ・オン・オンに戻すの 3 つの場合に分かれました。オフにすると、実行中のターンとサブエージェントは、モデルへの次の要求から標準の速度になります。v2.1.354 より前は、fast mode のまま終わることがありました
2. [**ディレクトリーに出すプラグインに、組織の条件が載った**](./latest-detail.md#2-ディレクトリーに出すプラグインに組織の条件が載った):  
  Verified でない組織が出すプラグインにフックや手元の MCP サーバーのような部品があると、Anthropic のディレクトリーは受け付けません。mod を受け付けるのは、Verified の組織からだけです。出す前に部品を外すか、自分のマーケットプレイスで公開します
3. [**巻き戻したメッセージの消し方と、記録を残さない設定の範囲が載った**](./latest-detail.md#3-巻き戻したメッセージの消し方と記録を残さない設定の範囲が載った):  
  巻き戻したメッセージはトランスクリプトに残ります。消すには `claude purge` を使いますが、貼り付けた画像と長い文字は別に消します。トランスクリプトを書かない設定にしても、デバッグログのようなファイルは残ることがあります
4. [**デスクトップアプリのローカルセッションのテレメトリーに属性を付けられる**](./latest-detail.md#4-デスクトップアプリのローカルセッションのテレメトリーに属性を付けられる):  
  `monitoring-usage` に h3 ができ、MDM のポリシーか管理設定のファイルの `env` に `OTEL_RESOURCE_ATTRIBUTES` と `OTEL_SERVICE_NAME` を書く方法が載りました。Claude のアカウントで使う Claude Desktop v4.20458.0 以降が要ります
5. [**Projects の間のメッセージが Team と Enterprise にも広がった**](./latest-detail.md#5-projects-の間のメッセージが-team-と-enterprise-にも広がった):  
  Team と Enterprise では、Owner が **Organization settings > Projects** の **Messages between projects** をオンにすると使えます。Pro・Max・Ultra の順番待ちの登録への案内は外れました

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のままで差分がなく、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）

## 大幅に更新されたページ

- [**ツールリファレンス**](./latest-detail.md#1-tools-reference-の-read-と出力の上限の節が分けて書き直された) ([日本語](https://code.claude.com/docs/ja/tools-reference#read-tool-behavior) / [English](https://code.claude.com/docs/en/tools-reference#read-tool-behavior)):  
  `tools-reference` の 129 行（追加 79・削除 50）。Read の節が画像・PDF・ノートブック・読まないファイルの h3 に分かれ、出力の上限とタスクを記録するツールの条件が一覧になりました。`grep` が何も見つけないときの確かめ方も載っています
- [**監視**](./latest-detail.md#2-monitoring-usage-で属性の書き方が節になりバックエンドの選び方が外れた) ([日本語](https://code.claude.com/docs/ja/monitoring-usage#format-custom-attributes) / [English](https://code.claude.com/docs/en/monitoring-usage#format-custom-attributes)):  
  `monitoring-usage` の 105 行（追加 44・削除 61）。独自の属性の書き方の h4 と、Desktop のローカルセッションに属性を付ける h3 ができました（ハイライト 4）。バックエンドの選び方の h2 は外れています
- [**Agent SDK リファレンス - Python**](./latest-detail.md#3-agent-sdkpython-の欄の説明が具体的になった) ([日本語](https://code.claude.com/docs/ja/agent-sdk/python#assistantmessage) / [English](https://code.claude.com/docs/en/agent-sdk/python#assistantmessage)):  
  `agent-sdk/python` の 68 行（追加 38・削除 30）。`AssistantMessage` の `stop_reason` は通常 `None` だと書かれるなど、メッセージとフックの欄の説明が直されました
- [**mod を作成する**](./latest-detail.md#4-pluginsmodscreate-の手順が-5-段階になった) ([日本語](https://code.claude.com/docs/ja/plugins/mods/create#ask-claude-for-a-mod) / [English](https://code.claude.com/docs/en/plugins/mods/create#ask-claude-for-a-mod)):  
  `plugins/mods/create` の 66 行（追加 40・削除 26）。Claude に mod を頼む手順が 5 段階になり、`claude plugin validate` の出力の行が表になりました
- [**MCP を使用して Claude Code をツールに接続する**](./latest-detail.md#5-mcp-のサインインとサインアウトが節に分かれた) ([日本語](https://code.claude.com/docs/ja/mcp#sign-out-of-an-mcp-server) / [English](https://code.claude.com/docs/en/mcp#sign-out-of-an-mcp-server)):  
  `mcp` の 53 行（追加 32・削除 21）。リモートのサーバーの認証が、セッションでのサインイン、拒まれた後のサインインのやり直し、サインアウトの h3 に分かれました
- [**フックを使用してエージェントの動作をインターセプトして制御する**](./latest-detail.md#6-agent-sdkhooks-の仕組みの説明が短くまとまった) ([日本語](https://code.claude.com/docs/ja/agent-sdk/hooks#how-hooks-work) / [English](https://code.claude.com/docs/en/agent-sdk/hooks#how-hooks-work)):  
  `agent-sdk/hooks` の 51 行（追加 17・削除 34）。フックの仕組みの 5 段階の説明が、イベント・マッチャー・コールバックの 3 つの要素にまとまりました。サブエージェントを起動するフックのループの防ぎ方も書き直されています

## 軽微な更新

今回の差分は **2 ファイル**（`llms-full.txt` と見出しマップ。`llms.txt` に差分はありません）で、2026年12月27日の断面の取り込み 1 回分です。内容が変わったのは **35 ページ**で、以下は大幅更新の 6 ページを除く **29 ページ**の変更です。changelog に変更がなく、新しい版もないので、バグ修正の項目はありません。

**新機能**

- **Projects のプロジェクトの間のメッセージが Team と Enterprise にも広がった**（`claude-projects`、詳細はハイライト 5 参照）。Owner が **Messages between projects** をオンにする必要があります — [日本語](https://code.claude.com/docs/ja/claude-projects#message-another-project) / [English](https://code.claude.com/docs/en/claude-projects#message-another-project)
- **デスクトップアプリの環境変数の一覧に、テレメトリーの 2 つの変数が加わった**（`desktop`、詳細はハイライト 4 参照）。あわせて、Desktop が自分で設定する変数では、Desktop の値が自分の値に置き換わることがある、という書き方になりました。新しいセッションのボタンは **+ New** か **New session** です — [日本語](https://code.claude.com/docs/ja/desktop#environment-variables-desktop-sets-itself) / [English](https://code.claude.com/docs/en/desktop#environment-variables-desktop-sets-itself)

**機能改善**

- **fast mode を作業中に切り替えたときの効き方が、場合ごとに書かれた**（`fast-mode`・`commands`・`interactive-mode`、詳細はハイライト 1 参照） — [日本語](https://code.claude.com/docs/ja/fast-mode#toggle-fast-mode-while-claude-is-working) / [English](https://code.claude.com/docs/en/fast-mode#toggle-fast-mode-while-claude-is-working)
- **auto モードの分類器が `rm` を判断するセッションの範囲が広がった**（`permission-modes`）。`rm -rf "$DIR"/*` のように、Claude Code が前もって対象を確かめられない、重要なパスに関わる `rm` の一部を、分類器が許すか止めます。これまでのクラウドのセッションと、macOS・Linux・WSL のセッション（v2.1.340 以降で機能フラグを取得）に、2 つが加わりました。Windows の Git Bash で `rm` を走らせるセッション（v2.1.358 以降で機能フラグを取得）と、Claude Desktop on 3P のローカルセッション（Claude Code が macOS と Linux で v2.1.347 以降、Windows で v2.1.358 以降）です — [日本語](https://code.claude.com/docs/ja/permission-modes#critical-path-removals-in-each-permission-mode) / [English](https://code.claude.com/docs/en/permission-modes#critical-path-removals-in-each-permission-mode)
- **巻き戻したメッセージを消す手順と、トランスクリプトを書かない方法が整理された**（`checkpointing`・`claude-directory`・`sessions`・`agent-sdk/sessions`、詳細はハイライト 3 参照）。`agent-sdk/sessions` の表の行は「トランスクリプトを手元に残さないタスク」になりました — [日本語](https://code.claude.com/docs/ja/sessions#where-transcripts-are-stored) / [English](https://code.claude.com/docs/en/sessions#where-transcripts-are-stored)
- **ディレクトリーに出す手順に、組織が含められる部品の確認が加わった**（`plugins/publish`、詳細はハイライト 2 参照）。リリースの準備の節も手順としてまとまり、最初のリリースの前にはすべてを、その後のリリースの前には、版・検証・新しい版が読み込まれるかを確かめる、と書かれました — [日本語](https://code.claude.com/docs/ja/plugins/publish#prepare-your-plugin-for-release) / [English](https://code.claude.com/docs/en/plugins/publish#prepare-your-plugin-for-release)
- **プラグインを外しても、MCP のサインインのトークンが残ることがあると書かれた**（`plugins/security`・`plugins/cli-reference`）。アンインストールは、プラグインの MCP サーバーのトークンを取り消しません。サインインしたサービスに、つないだアプリの一覧があれば、そこから Claude Code を外します — [日本語](https://code.claude.com/docs/ja/plugins/security#remove-a-plugin-you-no-longer-trust) / [English](https://code.claude.com/docs/en/plugins/security#remove-a-plugin-you-no-longer-trust)
- **ネットワークのシークレットに、権限を絞ったキーを使うよう書かれた**（`cloud-environments`）。セッションはキーを使え、API が応答にキーをそのまま含めると、読むこともできます — [日本語](https://code.claude.com/docs/ja/cloud-environments#add-network-secrets) / [English](https://code.claude.com/docs/en/cloud-environments#add-network-secrets)
- **`ConfigChange` フックが、複数のファイルに 1 回だけ走ることがあると書かれた**（`hooks`）。Git のブランチを切り替えたときのように、スキル・コマンド・エージェントのファイルがまとめて変わると、`file_path` には、そのうちの 1 つか、それらを含むフォルダーが入ります — [日本語](https://code.claude.com/docs/ja/hooks#configchange-input) / [English](https://code.claude.com/docs/en/hooks#configchange-input)
- **管理設定が効いているかの確かめ方が具体的になった**（`managed-settings`・`admin-setup`）。`/status` は、ターミナルの Claude Code で実行します。Claude Desktop の Code タブの `/status` で開くカードには `Setting sources` の行が出ません。どの行にも配った設定が出なければ、ファイルか MDM のポリシーなら置き場所とポリシーのキーを確かめ、サーバー管理の設定なら `claude doctor` を実行します（v2.1.248 以降） — [日本語](https://code.claude.com/docs/ja/managed-settings#read-the-source-in-/status) / [English](https://code.claude.com/docs/en/managed-settings#read-the-source-in-/status)
- **WSL のセッションの管理の説明が直された**（`admin-setup`）。設定が届いたかは、WSL のディストリビューションの中の CLI で `/status` を実行して確かめます。Claude Desktop の `allowedWorkspaceFolders` が WSL にどう効くかは、そのキーの説明へのリンクになりました。WSL のセッションのツールの呼び出しを記録するには、OpenTelemetry のイベントを設定します — [日本語](https://code.claude.com/docs/ja/admin-setup#wsl-sessions-in-claude-code-desktop) / [English](https://code.claude.com/docs/en/admin-setup#wsl-sessions-in-claude-code-desktop)
- **ログインを macOS のキーチェーンに戻す手順が直された**（`troubleshoot-install`）。キーチェーンに書き込めるようになったら、`/logout` を実行し、`claude` を起動してログインし直します。その後で、MCP サーバーの認証と、プラグインのシークレットの入力をやり直します。ログアウトすると、キーチェーンと平文のファイルの両方から、ログイン・MCP サーバーのログイン・プラグインのシークレットが消えることが、警告の枠になりました。次に認証情報を書くときに自動で戻る、という説明は外れています — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#not-logged-in-or-token-expired) / [English](https://code.claude.com/docs/en/troubleshoot-install#not-logged-in-or-token-expired)
- **組織のプラグインのページで、リリースのチャネルの分け方が整理された**（`plugins/org`）。グループごとに別のマーケットプレイスを配る方法が、グループの端末ごとに配る管理設定のファイルか MDM のプロファイル、Claude apps gateway のポリシー、サーバー管理の設定（Enterprise プラン）の 3 つの項目になりました。`blocked by enterprise policy` と出たときは、`plugins/troubleshooting` の「Blocked by your organization」を見るよう案内しています — [日本語](https://code.claude.com/docs/ja/plugins/org#assign-release-channels-to-user-groups) / [English](https://code.claude.com/docs/en/plugins/org#assign-release-channels-to-user-groups)
- **Agent SDK で設定ファイルを選ぶ例が加わった**（`agent-sdk/configuration`）。既定では、CLI と同じユーザー・プロジェクト・ローカルの設定ファイルを読み込みます。`settingSources: ["project"]`（Python は `setting_sources=["project"]`）にすると、プロジェクトの共有の設定だけを読み込みます。この一覧は、どの CLAUDE.md を読み込むかも決め、`[]` なら 3 つとも飛ばします — [日本語](https://code.claude.com/docs/ja/agent-sdk/configuration#load-settings-files) / [English](https://code.claude.com/docs/en/agent-sdk/configuration#load-settings-files)
- **Agent SDK の権限の説明が、例外に合わせて直された**（`agent-sdk/permissions`）。plan モードでは、保護されたパスの外でのファイルツールの編集の「ほとんど」が `canUseTool` のコールバックに届く、という書き方になりました。サンドボックスがオンのときに `Bash` だけの ask のルールがいつ効くかは、`permissions` を参照します。TypeScript で plan モードから `bypassPermissions` に移るには、始めから `allowDangerouslySkipPermissions: true` を設定し、`setPermissionMode()` を呼びます — [日本語](https://code.claude.com/docs/ja/agent-sdk/permissions#plan-mode-plan) / [English](https://code.claude.com/docs/en/agent-sdk/permissions#plan-mode-plan)
- **TypeScript SDK の説明が直された**（`agent-sdk/typescript`）。`persistSession` を `false` にすると、トランスクリプトを書かないので再開できませんが、一部のファイルは残ります。`applyFlagSettings()` の `fastMode` は別の項目になりました（ハイライト 1）。サンドボックスが起動時の確認に失敗すると、`query()` は `subtype` が `"error_during_execution"` で、`errors` に理由の入った `result` メッセージを返します — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#applyflagsettings) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#applyflagsettings)
- **スケジュールタスクの開き方が加わった**（`routines`）。デスクトップアプリの Code タブでは、サイドバーの **Scheduled**、**More** メニュー、**Your library** のタブから開きます。Web・デスクトップアプリ・CLI のどこで作っても、3 か所すべてに出ます — [日本語](https://code.claude.com/docs/ja/routines#create-from-the-web) / [English](https://code.claude.com/docs/en/routines#create-from-the-web)

**その他**

- **CLI のフラグの表が短くなった**（`cli-reference`）。`--agents`・`--append-subagent-system-prompt-file`・`--continue`・`--permission-mode`・`--permission-prompts`・`--plugin-dir`・`--resume`・`--worktree` の行から、要る版や古い版での挙動の一部が外れました。`--resume` の行にあった、探す範囲とバックグラウンドのセッションの説明は、`sessions` へのリンクになっています。`--no-session-persistence` は、トランスクリプトを書かないフラグだと説明が改められました（ハイライト 3） — [日本語](https://code.claude.com/docs/ja/cli-reference#cli-flags) / [English](https://code.claude.com/docs/en/cli-reference#cli-flags)
- **小さな言い回しの手直し**: `agent-teams` と `sub-agents`（`/model` と `/fast` は、チームメイトやサブエージェントを表示している間は走らない、という一文）、`remote-control`（TLS で Anthropic の API を通るのは、その接続のメッセージだと絞った）、`hooks-guide`（設定の変更を記録するフックの確かめ方）、`agent-sdk/user-input`（入力のスキーマへのリンクの一文）です

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-26.md](./archives/latest/2026-12-26.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-26.md](./archives/latest-detail/2026-12-26.md)

<!--
base_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
head_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
generated_at_full: 2026-12-28T15:07:38+09:00
-->
