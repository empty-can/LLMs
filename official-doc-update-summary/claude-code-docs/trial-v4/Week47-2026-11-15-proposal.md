---
作成日: 2026年12月3日
対象週: Week 47（2026年11月15日〜2026年11月21日）
対象リリース: '[2.1.326](https://code.claude.com/docs/en/changelog.md#2-1-326) 〜 [2.1.330](https://code.claude.com/docs/en/changelog.md#2-1-330)'
出典: '[Claude Code changelog](https://code.claude.com/docs/en/changelog)'
---

# Claude Code 週次サマリ: Week 47（2026年11月15日〜2026年11月21日）

> [!NOTE]
> 本サマリは、[Claude Code changelog](https://code.claude.com/docs/en/changelog) から独自にまとめたものです。
> また、[Desktop アプリ（Claude Code デスクトップ版）](https://code.claude.com/docs/ja/desktop-quickstart)単独の更新は Claude Code changelog に記載されないため含みません。

| 絵文字 | 観点（節） | この節を読む読み手 |
|---|---|---|
| （なし） | Claude Code 利用者共通の観点 | 全員 |
| 🧩 | チームでの Claude Code 活用推進に関する観点 | 活用推進・利用統制の担当者 |
| 🛡️ | セキュリティの観点 | セキュリティ・利用統制の担当者 |
| 🏛️ | チームでの Claude Code 利用統制に関する観点 | 利用統制の担当者 |
| 🔌 | LLM Gateway 基盤運用の観点 | LLM Gateway 基盤運用の担当者 |
| ⚠️ | （観点ではない）対応が要る変更 | 全員 |

全員がまず「主要な変更」と「破壊的変更」を読み、次に「観点別の変更」の自分の節を読む。行頭の絵文字は、その項目に関わる観点を示す（観点の節では、置いた節の絵文字は見出しにだけ付ける）。【…】は、その環境に限った変更を示す。各項目は 1 か所に 1 回だけ書き、置いた節を読まない読み手の節には「→」で始まる参照の行を置く。折りたたみの中の項目は、末尾に「（再掲）」を付けて写し、折りたたみの見出しの件数には含めない。

## 主要な変更

### 追加

- 【macOS・Linux】[Mods] グラフを描く新しい組み込みの mod「easel」
  - 頼んだときと MCP のメトリクスの結果の下にグラフを描画
  - 提供の対象のプラン
    - Pro・Max
    - Team・Enterprise（提供のある所）
  - 自動のグラフは `/config` でオフにできる。
- ⚠️🛡️🏛️ [Auto mode, Models] Claude Opus 4.6・Sonnet 4.6 での auto モードの提供の拡大
  - 次の環境で、Claude Opus 4.6 と Sonnet 4.6 の auto モードが使用可能に。
    - Amazon Bedrock
    - Claude apps gateway
  - 権限モードを指定しない対話のセッションは auto モードで始まる。
  - サードパーティーのプロバイダーでは、plan モードと Bash の確認も、新しいモデルと同じく auto モードを使い、勧めるように変わる（仕様変更）。 **対応:** どちらも止めるには `disableAutoMode` を設定する。
- 🏛️🔌 [Auth, Enterprise] Enterprise Admin Console で管理する組織への新しいサインイン
  - `claude auth login` の後、組織の設定を適用
  - 組織のクラウドプロバイダーかゲートウェイを使用

### 仕様変更

- [Scheduled tasks] 繰り返しの scheduled tasks と `/loop` の実行期間の上限
  - セッションが動いている間は、7 日ではなく最長 30 日まで実行し、終わるときに知らせるように変わる。
  - このリリースより前に作ったタスクは従来どおり 7 日で終了
- [Code review] `/code-review` の既定の対象と報告の形
  - 対象を指定しないと、ほとんどのモデルでブランチ全体を既定のブランチと比べてレビューするように変わる。複数のコミットのブランチで diff を失う不具合も修正
  - ほとんどのモデルで、バグと CLAUDE.md への違反だけを報告するように変わる。再利用・簡素化・効率の整理は `/simplify` で行う。
  - ほとんどのモデルで、各指摘に Important・Pre-existing・Nit の印を付け、要約の最後に修正の提案を付ける。問題が無いときは「Code review found no issues.」と表示
  - `/code-review <pr number> --fix` と、プルリクエストの URL を渡した `/code-review` は、`gh pr diff` が拒否・失敗したときにレビューせずに止まる。

## 破壊的変更

### 全員に関わる変更（1 件）

- ⚠️ [Scheduled tasks] 従来のバージョンで保存した scheduled tasks の多くは、サインインした新しいセッションでは登録し直さないと動かないように変わる（そのセッション自身を `--resume` すれば動く）。 **対応:** 新しいセッションで動かすには、 scheduled tasks を登録し直す。

### 担当者に関わる変更（20 件）

- ⚠️🧩 [Subagents] `CLAUDE_CODE_FORK_SUBAGENT=0` のときのサブエージェントの待ち方
  - `claude -p`・Agent SDK・VS Code のサブエージェントが、自分のサブエージェントを既定で待つように変わる。
  - `claude -p` では、バックグラウンドのサブエージェントと、それが待つサブエージェントを、1 つの 10 分の待ちで数えるように変わる。 **対応:** より長い連鎖には `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` を上げる。
- ⚠️🧩🛡️ [Code Mode, Hooks] Code Mode で、エラーになった PreToolUse hook がスクリプトのツール呼び出しを拒否しないように変わる（Code Mode の外と同じ）。 **対応:** 拒否させたい command・HTTP・MCP ツールの hook には `"onFailure": "block"` を設定する。
- ⚠️🧩🛡️ [Mods, Sandbox, Permissions] セッションの mods フォルダーへの編集で確認を求めることが増え、サンドボックスのコマンドが書き込めるフォルダーが減るように変わる。 **対応:** すべての編集で確認を求められるときは、mods フォルダーにある、読めない場所やネットワークの場所へのリンクを取り除く。
- ⚠️🧩🛡️ [Sandbox, Hooks, SDK] 権限の hook や SDK のホストが承認のときに書き換えたコマンドは、元のコマンドがサンドボックス内として確かめられていれば、サンドボックスの中で動くように変わる。 **対応:** サンドボックスの外で動かすときは、承認する側で `dangerouslyDisableSandbox: true` を付ける。
- ⚠️🧩🛡️🏛️ [Code Mode, Hooks] Code Mode で、スクリプトの出力に UserPromptSubmit hook（managed のものを含む）を実行しなくなるように変わる。 **対応:** その出力を伏せるには、`updatedToolOutput` を使う PostToolUse hook にする。
- ⚠️🧩🛡️🏛️ [Auth, Enterprise] 独自のトークンを持つ入れ子の `claude` が `forceLoginOrgUUID` で拒否される問題を修正し、セッションのトークンを受け取らないコマンドには `CLAUDE_CODE_OAUTH_SCOPES` を渡さないように変わる。 **対応:** 必要なコマンドには `CLAUDE_CODE_OAUTH_SCOPES` を設定する。
- ⚠️🧩🛡️🏛️ [Self-hosted runner, Settings] `--trust-workspace false` の self-hosted runner が、リポジトリの設定をより多く無視するように変わる。 **対応:** そうした値は user か managed settings に設定する。
- ⚠️🧩🛡️🏛️ [Plugins] 表示用のフィールドが不正な `plugin.json` の plugin の読み込み
  - 有効にしているのに表示用のフィールドが不正なため拒否されていた plugin が、hook と MCP サーバーごと読み込まれるように変わる。 **対応:** 管理者は配っている plugin を確かめる。
  - `/plugin` と `claude plugin list` で、`author`・`homepage` などの不正なフィールドを無視したことを知らせる注記を新たに表示（追加）
- ⚠️🧩🏛️ [Code Mode, Mods] 一部のツールだけを挙げる mod が Code Mode を知らせずにオフにする問題が直り、そうした mod では Code Mode をオフにしておけなくなる。 **対応:** Code Mode をオフにしておくには managed settings を使う。
- ⚠️🛡️ [Tools, Permissions] セッションの最初の Bash コマンドを速くするため、シェルの起動ファイルがコマンドの承認の前に（拒否された場合も）動くことがあるように変わる。 **対応:** 止めるには `CLAUDE_CODE_DISABLE_SHELL_HEAD_START=1` を設定する。
- ⚠️🛡️ [Tools, Sessions] worktree の作成・`/teleport`・IDE のチェックアウトで、git をより厳しい `PATH` で動かすように変わる。 **対応:** git のフィルターやヘルパーは、必要ならフルパスで指定する。
- ⚠️🛡️🏛️ [MCP, Enterprise] `deniedMcpServers` の claude.ai コネクタの名前のエントリが効く範囲
  - 名前のエントリは、その claude.ai コネクタだけを隠し、同じ URL のほかのコネクタは隠さないように変わる。 **対応:** 同じ URL のコネクタをすべて止めるには、その正確な URL を拒否する。
  - `claude.ai <name>` の形のエントリが、クラウドと self-hosted runner のセッションのコネクタにも効くように変わる（同じ週の別の変更）。
- ⚠️🛡️🏛️ [Self-hosted runner, Tools] self-hosted runner で、Bash コマンドのファイルの diff を必要なときだけ取るように変わり、トランスクリプトに diff が残らないことがある。 **対応:** すべての diff を残すには、managed settings で `bashEditDiffEnabled` を true にする。
- ⚠️🛡️🏛️ [Auto mode, Enterprise] Claude Code + Cowork の HIPAA 構成の組織での auto モード
  - ターミナルと VS Code のセッションが、既定で auto モードで始まるように変わる。 **対応:** 止めるには `disableAutoMode` を設定する。
  - Anthropic API に直接つなぐときは、ほかの組織と同じく、サーバー側の分類器が操作を確かめるように変わる。
- ⚠️🛡️🏛️ [Auto mode, Enterprise, SDK] `"$defaults"` を含まない managed の `autoMode.environment` の一覧が、Agent SDK のアプリでも、組み込みのエントリをすべて置き換えるように変わる。 **対応:** 一覧に `"$defaults"` を足すか、機密の対象の組み込みのエントリを写す。
- ⚠️🛡️🏛️ 【macOS・Linux】[Sandbox] サンドボックスのコマンドが、既定でホームの一部の機密のフォルダーに書き込めないように変わる。 **対応:** 必要なフォルダーは、user か managed settings の `sandbox.filesystem.allowWrite` で許可する（許可できるのは一部）。
- ⚠️🛡️🏛️ 【macOS・Linux】[Self-hosted runner, Tools] self-hosted runner の組み込みの `gh api`
  - `gh` の無い Linux と macOS のセッションで、Anthropic を経由して GitHub のサインインを付ける、組み込みの `gh api` を既定で使うように変わる。 **対応:** 止めるには `--use-anthropic-gh false` を指定する。
  - 設定が Claude の GitHub ツールを名前で守っている所では既定でオフ。`--use-anthropic-gh true` でオンにする（同じ週の別の変更）。
- ⚠️🏛️ [Self-hosted runner, Hooks] self-hosted runner の `spawn-runner` hook が、前の hook の実行中にも並行して始まるように変わる（オーケストレーターあたり `--hook-concurrency` まで、既定は 4）。 **対応:** ほかと並行して動けない hook なら `--hook-concurrency` を 1 にする。
- ⚠️🏛️ [Self-hosted runner] self-hosted runner で、IP の許可リストなどによる 403 が秘密やトークンの誤りとしてログに出る問題を直し、多くのログの行がサーバーの理由で始まるように変わる。 **対応:** 古い文言に一致するログの警報を直す。
- ⚠️🔌 [Models] 名前に「sonnet」「haiku」を含む認識できないモデル名でも、ほかの認識できない名前と同じく短いシステムプロンプトを使うように変わる。 **対応:** すべてのモデルで完全なシステムプロンプトを使うには `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT=0` を設定する。

## 観点別の変更

### Claude Code 利用者共通の観点

#### 追加

- [Auth] claude.ai のサインインのリンクの短縮と、全体を表示する新しい環境変数
  - `/login`・`claude auth login`・`claude setup-token` が表示するサインインのリンクが大幅に短くなる（改善）。
  - `CLAUDE_CODE_FULL_SIGN_IN_LINK=1` で全体のリンクを表示。短いリンクでエラーが出るときや、スクリプトがリンクから値を読むときに使う。
- [Scheduled tasks, Sessions] `/tasks` に並ぶものの拡大
  - このセッションの scheduled tasks・`/loop` の起動・ゴール・この会話の fork を新たに表示。x で確認の後に 1 つを止める
  - `/tasks` の見出しとフッターのバックグラウンドの件数を、シェル・モニター・MCP の呼び出し・エージェント・workflow・ scheduled tasks をまとめた 1 つの数に変更（仕様変更）
- [Sessions, Web] 権限の確認を省くセッションからのメッセージが、クラウドのセッションで保留・破棄されうるときに、新たに警告を表示
- [CLI] `/install-github-app` がリポジトリを変更する前に、新たに確認を求める。
- [Sessions] 再開したセッションの以前のメッセージを読み込めないときに、新たにその旨の行を表示
- [Settings] `/config` で、ほかの設定が上書きしている行に新たに注記を表示
- [Terminal UI] フルスクリーンでない表示に `/tui classic` という名前が加わる（`/tui default` も引き続き使える）。
- [CLI, Permissions] `--allowedTools`・`--disallowedTools`・`--tools` の値に完全なルールに見えないエントリがあるときに、起動時の警告を新たに表示
- [Settings] `/status` に、プロバイダーや `DISABLE_TELEMETRY` などの環境変数が機能をオフにしているときに知らせる行が加わる。
- [Terminal UI] 隠れた起動時の通知を表示するキー Ctrl+O が加わる。
- [Terminal UI] リクエストが失敗した後、空のプロンプトに次にすべきことのヒントを新たに表示
- [Subagents, Terminal UI] Esc でサブエージェントを止められる画面に、フッターのヒント `esc to stop` を新たに表示
- 【VS Code 拡張】[Sessions, Chat UI] 新しいコマンド `/fork` が加わる。最後の返答の後で会話を分岐する。
- 【VS Code 拡張】[Workflows, Chat UI] 新しいコマンド `/workflows` が加わる。実行中の workflow のエージェントマップを開く。
- 【VS Code 拡張】[Chat UI, Settings] チャットの表示と操作の新しい設定
  - `claudeCode.escapeStopsClaude`: オフにすると Escape で Claude が止まらない。
  - `claudeCode.pinPrompt`: 送ったメッセージを上に固定せずスクロールさせる。
  - `claudeCode.contextUsageThreshold`: コンテキストの表示が出るしきい値
  - `claudeCode.promptSuggestions`: プロンプトの提案をオフにする。
- 【VS Code 拡張】[Chat UI] 「Open in Side Bar」コマンドに新しい引数 `prompt` が加わる。キーバインドやほかの拡張から使う。
- 【VS Code 拡張】[Sessions, Chat UI] セッションのグループのメニューに「Move up」と「Move down」が加わる。
- 【VS Code 拡張】[Chat UI] 信頼の確認を断った後、メッセージ欄の上に行が加わる。「Review trust」でウィンドウを再読み込みせずに確認を出し直せる。
- 【VS Code 拡張】[Chat UI, Sessions] ほかのセッションからのメッセージが保留されたときに、許可できる設定ファイルへのリンク付きの通知を新たに表示
- 【VS Code 拡張】[Chat UI] エクスプローラーの右クリックのメニューに「Claude Code: Add to Chat」が加わる。選んだファイルとフォルダーをチャットで @ で指定する。
- 🧩 [Plugins, Web] クラウドと self-hosted runner のセッションで、plugin marketplace のリポジトリがセッションのリポジトリに含まれず取得できないときに、新たに通知を表示
- 🧩 [Hooks, Permissions] フォルダーの信頼のダイアログに、そのフォルダーの hook がどこで宣言されているかを示す警告が加わる。
- 🧩🛡️ [MCP, CLI] `claude mcp add-json <name> -` で、サーバーの JSON を標準入力から読む形が加わる。トークンをコマンドラインに出さずに済む。Claude Code のセッションの中では使えない。
- 🧩🛡️ [Settings, Terminal UI] `/status` の新しい一覧（壊れた定義や効いていない設定）
  - 壊れた agent・skill・コマンド・出力スタイルのファイル
  - キーバインドのエラー
  - 使えないサンドボックス
  - 無視された権限の設定
  - 一致することのない hook の matcher
- 🧩🏛️ [Code Mode] Code Mode をオンにできる条件の拡大
  - OpenTelemetry のイベントとメトリクスを有効にしていてもオンにできる。コードの各ツール呼び出しがイベントを送る（トレースが有効なときは従来どおりオフ）
  - agent teams を有効にしていてもオンにできる。すでにオンにしていれば、teams が有効なセッションは Code Mode で始まる。
  - テレメトリー・必須でない通信・機能フラグをオフにしていても始まるように変わる（仕様変更）。
  - ツールの呼び出しを hook する mod が入っていても起動を拒否しないように変わる（仕様変更）。
  - 管理者は managed settings で引き続きオフにしておける

#### 仕様変更

- [Subagents] サブエージェントの進捗の要約の書き方
  - 会話の全体ではなく短いメモから書き、使うトークンを大きく減らすように変わる。
  - 対象のターミナルのセッション
    - Anthropic API（テレメトリーがオフでも。既定の小さく速いモデルが書く）
    - Amazon Bedrock
    - Claude apps gateway にサインインしたもの
- 🧩🛡️ [Tools, Permissions] PowerShell ツールの確認と拒否の強化
  - 確認を求めるコマンドが増えるように変わる。無人の実行では、許可のルール・auto モード・bypass permissions モードが許さない限り拒否する。
  - bypass permissions モードでも、一部のコマンドで確認を求め、一部を拒否するように変わる。
  - 不正な形の一部のコマンドを拒否するように変わる。
  - 組み込みのコマンドと同じ名前の関数を定義する一部のコマンドを拒否し、Claude が名前を変えられるようにする。
  - ルールで名指ししたコマンドでも、さらに 1 つのコマンドで確認を求めるように変わる。答える人がいないときは、ツール全体のルール・auto モード・bypass permissions モードが許さない限り拒否する（同じ週の別の変更）。
- 🛡️ [Permissions] `permissions.blockReadsOutsideWorkingDirectories` で確認・拒否する Bash コマンドの範囲
  - bypass と auto モードで確認を求める Bash コマンドが増え、auto モードでは一部を拒否するように変わる。
  - Read か Edit の拒否ルールの下のパスを指す Bash コマンドは、確認ではなく拒否するものが増える。
- 🛡️ [Sandbox, CLI] `--worktree` と相対パスの `--add-dir` を組み合わせたときにサンドボックスへ渡すフォルダー
  - 起動したフォルダーの隣を指す `--add-dir` は、worktree の隣ではなくそのフォルダーを Bash のサンドボックスに渡すように変わる。
  - 起動したフォルダーより上（`..` など）を指す `--add-dir` は、Bash のサンドボックスと `--bg` のセッションに worktree だけを渡すように変わる。
- 🛡️ [Tools, Auth] Claude Code のサインインのファイルの保護
  - Claude のファイルのツールが、`.credentials.json` などのサインインのファイルへの書き込みを拒否するように変わる。
  - Bash の権限の確認で、サインインのファイルに届くコマンドの前に確認を求めることが増える。
- 🛡️ [Tools, Permissions] `ExitWorktree` が worktree を消す前の確認と拒否
  - バックグラウンドのサブエージェントやシェルのコマンドがまだ動いているかもしれない worktree は、Claude が `discard_changes` を渡さない限り消さないように変わる。
  - 保存していない作業が残っているかもしれない worktree を消す前に確認を求めるように変わる。don't-ask モードや答える人がいないときは、許可のルール・auto モード・bypass permissions モードが許さない限り拒否する（同じ週の別の変更）。
- 🛡️ [Auto mode, Permissions] auto モードでの、Windows のバックスラッシュのパスのワイルドカードの許可ルール
  - プログラムを Windows のバックスラッシュのパスで書いたワイルドカードの許可ルールを、auto モードが判断するように変わり、その呼び出しが止められることがある。完全一致のルールは許可のまま。
  - `.\` で始まるワイルドカードのルール（`PowerShell(.\scripts\build.ps1 *)` など）は、再び許可として効く（bug fix）。
- 🛡️🏛️ [Permissions, Auto mode] 組織のポリシーが読み込まれる前のセッションの権限モード
  - モードの指定が無いターミナルと VS Code のセッションは、組織のポリシーが読み込まれていないとき、Manual モードではなく auto モードで始まるように変わる。
  - 既定で auto モードで始まったセッションは、設定が読み込まれるとサーバーで管理された `defaultMode` に移る。設定の読み込みに失敗して保存された写しも無く、ポリシーが失敗するか求めるときは Manual モードになる。
- 🔌 [Subagents, Models] サブエージェントのモデルのフォールバックの引き継ぎ
  - モデルの指定が無いエージェントと、その後に起動する fork が、フォールバック先のモデルで動くように変わる。
  - それらが起動するエージェントは、フォールバック先の Bedrock のリージョンを使う。

<details><summary>細かな仕様変更（70 件）</summary>

- [Skills] `/design-sync` が参照用の Storybook を代わりにビルドするとき、プロジェクトに入っている Storybook だけを使うように変わる。
- [Skills] `/claude-api` の skill が、エージェントのループを自分でホストしたいとき以外は、既定で Managed Agents の上にエージェントを作るように変わる。
- [Plugins, Terminal UI] `/plugin` のアンインストール・削除・切り替えの質問が、矢印キーと Enter（Esc で取り消し）で答える一覧に変わる。`y`・`n`・`u` では答えられない。
- 🧩 [Plugins, MCP] plugin のアンインストールで、plugin の MCP バンドル（`.mcpb`・`.dxt`）から取り出したファイルも消すように変わる。ほかの plugin が同じバンドルを使うときは消さない。
- 🧩 [Plugins, Sessions] 一部の worktree のセッションで、plugin の一部の設定を読み込まず、読み込まなかったものを通知で示すように変わる。
- [Subagents] 一部のチームメイトのペインが /bin/sh 経由で起動するように変わり、シェルの起動ファイルを読まないことがある。
- [Subagents, Models] モデルを指定せずに起動したサブエージェントが、再開しても（`/model` の後も）起動したときのモデルのままになるように変わる。
- [Subagents, Models] あるモデルで最初のサブエージェントが、Anthropic からそのモデルの設定を最大 1.5 秒（`claude -p` では 10 秒）待ってから始まるように変わる。
- [Subagents, Terminal UI] サブエージェントの計画を承認するカードが、「Yes, and switch to default (ask each time) for this session」と「No」の 2 択になり、矢印キーと Enter で選ぶように変わる（文字を入力すると No に移る）。
- 🧩 [Subagents, Plugins] 再起動したバックグラウンドのサブエージェントと、自分で始まるターンが、plugin の読み込みを待つように変わる。
- 🛡️ [Subagents, Permissions] 兄弟のサブエージェントのメッセージで再開したサブエージェントが、セッションの権限の設定に従うように変わる。確認を求めることや、答える人がいないときに拒否されることがある。
- 🛡️ [Subagents, Permissions] worktree に隔離したサブエージェントが、どのリポジトリでも、チェックアウトと共有するブランチを書き換えうる Bash の一部の git コマンドを拒否するように変わる（セッション自体は対象外）。
- [Code Mode] Code Mode で、スクリプトが 256 MiB を超える行の範囲を読むのを拒否するように変わる（数 GB のメモリーを使うことがあった）。とても長い行の読み取りがタイムアウトする不具合も修正
- [Code Mode] Code Mode で、独自の `log`・`preview`・`sleep` を宣言するスクリプトを拒否せずに実行するように変わる。
- 🛡️ [Code Mode, Tools] Code Mode の `$` のシェルのヘルパーが、一部の値をエラーで拒否し、何も実行しないように変わる。
- [Workflows, Usage] ターミナルで利用上限により一時停止した workflow が、ログインした後も、元のログインに戻るかプロンプトを入力するまで一時停止のままになるように変わる。
- [Permissions, Terminal UI] 多くの権限の確認で、矢印キーが一周せずに「No」で止まるように変わる。最後の答えより大きい番号は「No」に移る。
- 🧩🛡️ [Permissions] bypass permissions モードでも、一部のツールの呼び出しで承認を求めるか、尋ねる相手がいないときは拒否するように変わる。
- 🛡️ [Permissions, Tools] ルート・ホーム・最上位のフォルダー・作業フォルダーを狙う `rm` コマンドのうち、承認を求めるものが増えるように変わる。答える人がいないときは拒否する。
- 🛡️ [Permissions, Tools] パスの確認で、一部のシンボリックリンクを拒否するように変わる。
- 🛡️ [Permissions] 作業ディレクトリの内側とみなす範囲が変わり、一部のパスで権限の確認を求めるように変わる。
- 🛡️ [Permissions, Tools] 変数が非常に長いテキストに展開される Bash コマンドを拒否するように変わる。短い値かファイルを使うようメッセージで示す。
- 🛡️ [Permissions, Tools] 一部の `cp` と `mv` のコマンドで、先に確認を求めるように変わる。
- 🛡️ [Permissions, Tools] Bash の権限の確認が、確かめ切れないほど長い値を持つ一部のコマンドで確認を求め、拒否のルールが当たりうるときや答える人がいないときは拒否するように変わる。
- 🛡️ [Permissions, CLI] ローカルのターミナルのセッションの `--add-dir` と `/add-dir` が、まだ信頼していないフォルダーで信頼の確認を表示するように変わる。`claude --bg` ではそのフォルダーを拒否する。
- 🛡️ 【macOS】[Permissions, Tools] 従来は実行していた一部の Bash コマンドで、確認を求めるか拒否するように変わる。
- 🛡️🏛️ [Permissions, Remote Control] Remote Control と self-hosted runner での権限の答えで、「always allow」の選択を保存するやり方が変わる。
- 🛡️ [Auto mode] auto モードが `git status` を実行する回数を減らし、大きなリポジトリでの待ちを短くするように変わる。変更を捨てる git コマンドは、作業ツリーを確かめるまでブロックされることがある。
- 🛡️ [Auto mode] auto モードの、課金される分類器の要求へのフォールバックの通知が、今後のリリースでフォールバックを廃止すると知らせるように変わる（予告）。廃止の後は、分類器が確認していた各操作は確認を求めるか拒否される予定
- 🛡️ [Auto mode, Permissions] auto モードが、任意のパッケージを実行する許可ルール（`Bash(pnpm dlx *)` など）と、すでに無視していたルールのパスやバージョン付きの形（`/usr/bin/npm run:*`）も無視するように変わる。これらのコマンドは安全の確認が判断する。
- 🛡️ [Auto mode] auto モードが、従来は実行していた一部のシェルコマンドを止めるように変わる。
- 🛡️ [Auto mode, Permissions] auto モードが、プログラムを名指ししないものや `$HOME` で始まるものなど、一部のワイルドカードのシェルの許可ルールを無視し、安全の確認に判断させるように変わる。
- 🧩🛡️ [Sandbox] auto-allow がオフのとき、Bash のサンドボックスが、環境変数を設定する一部の行の前に確認を求めるように変わる。無人の実行では拒否することがある。
- 🛡️ [Sandbox] サンドボックスを起動できないとき、次のサンドボックスの Bash コマンドを拒否し、このセッションではサンドボックスがオフだと伝えるように変わる（`sandbox.failIfUnavailable` を設定していないとき）。
- 🛡️ [Sandbox] Bash のサンドボックスが、セッション中は `/sandbox` か `/cd` を実行するまで一部の状態を保つように変わる。Bash が先に確認を求めることがある。
- 🛡️ [Sandbox] Bash のサンドボックスが、コマンドの後に、リポジトリの `.git` フォルダーにある想定外のエントリを脇へ移すように変わる。
- 🛡️ 【Linux】[Sandbox] Bash のサンドボックスが、サンドボックスの各コマンドの前に、存在しない `--add-dir` のフォルダーの一部を作るように変わる。それらを作るコマンドは、失敗するかスキップするか、その中に作ることがある。
- [Sessions] `/list-agents` の一覧が自分だけに表示されるように変わる。Claude は必要なときに自分でセッションを一覧する。
- [Sessions, Auth] アカウントを変えた後、事前に起動していた一部のバックグラウンドのセッションを破棄するように変わる。
- [Sessions, Terminal UI] ほかの Claude Code のセッションが起動したセッション（Claude が実行した `claude --bg` など）の起動時のプロンプトの多くを、プロンプトの履歴に残さないように変わる。
- [Sessions] エージェントビューの空の会話で `←` を押した後、Ctrl+C 2 回・Ctrl+D 2 回・`/exit` で抜けると、5 分間動かしたままにせず、そのセッションを終えるように変わる。
- [Context, Models] plan モードでの自動のコンパクションが、`opusplan` での Opus など、応答しているモデルを使うように変わる。費用が増えることがある。
- [Terminal UI] `/bug` が送る前に Yes か No を確かめるように変わり、Enter を繰り返しても報告を送ったり GitHub を開いたりしなくなる。
- [Terminal UI] `/sandbox` と多くの `/config` の値の一覧で、スクリーンリーダーのモード以外では番号を付けないように変わる。矢印キーと Enter で選ぶ。
- [Terminal UI] `fg` で再開した直後の少しの間、多くの確認が Esc 以外の答えを無視するように変わる。
- [Terminal UI] フルスクリーン表示で文字を選ぶとき、システム・thinking・受信したメッセージの行の記号を含めないように変わる。
- [Terminal UI] 初回のセットアップで、Dark mode ではなく「Auto (match terminal)」のテーマを最初から選ぶように変わる。
- 【VS Code 統合ターミナル】[Terminal UI] リモートの VS Code のセッションでは、初回のセットアップが、設定を変えられないターミナルのセットアップを飛ばすように変わる。
- 🛡️ [Terminal UI] サードパーティーのプロバイダーや、テレメトリー・機能フラグをオフにした環境でも、貼り付けたテキストを貼り付けたものとして Claude に示すように変わる。
- 🛡️ [Terminal UI] フルスクリーン表示の `/cd` で、信頼の確認が画面に収まらない間は「Yes」を受け付けず、ウィンドウを高くするよう促す行を表示するように変わる。
- [CLI] `claude` のサブコマンドが表示する一部のメッセージの文言が変わる。JSON の出力は変わらない。
- 🧩 [CLI, Sessions] 一部の構成で、`claude --teleport` がブランチを切り替える git コマンドを実行せず表示するように変わる。`-p` 付きでは、切り替えるまで終了コード 1 で終わる。
- [Scheduled tasks, Sessions] 「Exit and stop tasks」で終了すると、このセッションの scheduled tasks も終わり、再開しても動かないように変わる（Claude の応答中に終了したときを除く）。
- 🛡️ [Artifacts, Settings] 設定でアーティファクトをオフにすると、実行中のセッションでもアーティファクトのツールの呼び出しを拒否するように変わる。
- 🛡️ [Artifacts, Permissions] アーティファクトの公開の確認で、サブエージェントの中と、バックグラウンドのタスクの結果・ほかの人のメッセージ・コンパクションの後には「don't ask again」を出さないように変わる。
- [Computer use] Claude in Chrome の歓迎画面と `/chrome` が、権限モードか `/permissions` のルールが答えない限り、サイトで操作する前に確認すると説明するように変わる。
- 【macOS】[Computer use] macOS の computer use が、30 秒たっても終わらないアプリの起動をあきらめるように変わる。
- 【macOS】[Computer use] computer use の macOS の権限のパネルで j と k を無視するように変わる。矢印キーと Ctrl+P・Ctrl+N では引き続き選択を動かせる。
- 🛡️ [Computer use] Claude in Chrome が一部の資格情報のファイルのアップロードを拒否するように変わる。必要ならページに自分で添付する。
- [Remote Control] `--verbose` で書く Remote Control のセッションのデバッグログの置き場所が `~/.claude/child-logs/` に変わる。
- 🧩 [SDK] サードパーティーのプロバイダーや、テレメトリー・機能フラグをオフにした Agent SDK のセッションで、質問を開いたまま閉じたときに、答え無しで続けずにターンを終えるように変わる。
- 🛡️ 【macOS・Linux】[Checkpoints, Sandbox] サンドボックスがオンのとき、`/rewind` が一部のファイルに手を付けず、スキップしたと報告するように変わる。
- 🛡️ [Tools] 一部のファイルのツールが、一部のデバイスとプロセスのファイルを拒否するように変わる。
- 【macOS】[Auth] ログインを更新するとき、`Claude Code-write-check` の項目でキーチェーンを試すように変わる。
- [Usage, Auth] 「Continue automatically at usage limit」の待機中にログインが変わるか終わったときは、何も送らずに通知を出して止まるように変わる。
- [Usage, Terminal UI] フルスクリーン表示の `/usage` が、サブスクリプションの利用者にはセッションの費用より先にプランの上限のバーを表示するように変わる（`/cost` は引き続き費用から）。
- 【VS Code 拡張】[Diffs, Chat UI] 同じウィンドウのターミナルのセッションがプロンプトを送っても、チャットの編集の diff が開いたまま承認を求め続けるように変わる。
- 【VS Code 拡張】[Chat UI, Permissions] 権限の確認で、下キーが最後の項目で止まり、Yes に戻らないように変わる。
- 【VS Code 拡張】[Chat UI] コマンドの出力で、単純な色以外の見えない文字と制御シーケンスを記号で表示するように変わる。そのため、ペルシャ語・クメール語・ラオ語・シンハラ語・マラヤーラム語の文字が崩れたり順が乱れたりして見えることがある。
- 【VS Code 拡張】[Chat UI] チャットの実行中のコマンドのライブ出力が、コマンドのカードの OUT の行と同じ見た目に変わる。

</details>

#### 最新化・軽微な変更

- 🛡️ 【macOS】[Computer use] macOS の computer use を新しい安全の規則に合わせ、一部の操作を拒否し、一部のアプリのアクセスを狭めるように変わる。

#### 廃止

- [Terminal UI] フルスクリーン表示でマウスホイールに `set -g mouse on` が要るという tmux の通知を廃止。その設定なしでもホイールでスクロールする。
- [Terminal UI] 実行中のターンが 30 分を過ぎたときに `/clear` を勧めるスピナーのヒントを廃止
- 【IDE 連携】[Tools] IDE との接続の、使われていないツール（openFile・saveDocument・getOpenEditors など）を廃止

#### 細かな改善と bug fix

<details><summary>細かな改善・ターミナル（106 件）</summary>

- 🧩 [Hooks, Terminal UI] トランスクリプトでの hook の失敗・ブロック・タイムアウトの表示を改善（失敗は赤、Claude を止めた hook は黄色、理由を下に表示）
- [Plugins] `/plugin` で marketplace を削除する前の確認に plugin の設定と保存データも消えると示し、marketplace のページにほかの marketplace のエラーを出さないよう改善
- [Plugins, Terminal UI] `/plugin` の Discover と marketplace の一覧が短いウィンドウに収まり、Home・End・PgUp・PgDn・マウスホイール・クリックが効く。
- [Plugins, Terminal UI] `/plugin` の Marketplaces と Add marketplace の画面の改善（簡潔な一覧・分かりやすい削除の確認・入力欄・短いエラー）
- [Plugins, Terminal UI] `/plugin` の Installed タブで Home・End・PgUp・PgDn・クリックが効き、隠れた行を数える
- [Plugins, Terminal UI] `/plugin` の Errors と Stats のタブで、長いエラーが画面を埋めず、エラーからのアンインストールは先に確認し、長い skill の名前で表が崩れない。
- 🧩 [Plugins, Terminal UI] フルスクリーン表示の `/plugin` で、エラーのある plugin のページの先頭にそのエラーを出す改善
- 🧩 [Plugins, Web] クラウドのセッションで、起動時にダウンロードに失敗した plugin を再試行するよう改善
- [MCP, Terminal UI] `/mcp` の MCP サーバーのページで、ローカル・リモート・エージェントのサーバーの画面をそろえ、操作の番号をなくして矢印キーと Enter で選ぶよう改善
- [MCP, Web] クラウドのセッションで、セッションのプロキシ経由の MCP ツールの呼び出しが送信後に切れたとき、結果が分からないことを Claude に伝える
- 🧩 [MCP, Plugins] `/mcp` と `/plugin` の再接続で、サーバーが失敗したままかサインインが要るとき、原因を見せたままサーバーのページを開いておく改善
- [Subagents] プロセス内のチームメイトを一度に複数起動するときに「Lock file is already being held」で失敗することを大幅に削減
- [Subagents] 出力トークンの上限に 2 回達したサブエージェントの答えが、完全な形で返るか、途中までであると最初に示すよう改善
- [Subagents, Context] コンパクションの後、完了したサブエージェントの出力ファイルを読めないときに `SendMessage` で尋ねるよう Claude に伝える改善
- [Subagents] サブエージェントが 20 を超えて動いているときの CPU 使用の削減（トランスクリプトを開いていないバックグラウンドのエージェントのトークン数は 5 秒ごとに更新）
- [Subagents, Terminal UI] Ctrl+C でバックグラウンドのエージェントを止めた後のフッターに、止めたサブエージェントを再開する案内 `↓ to resume subagent` を表示
- [Code Mode] Code Mode で、画像と PDF の見方を Claude に伝える改善
- [Code Mode] Code Mode で Esc の後、止めたコマンドの下に赤いエラーではなく「Interrupted」を出す改善
- [Code Mode] Code Mode のスクリプト（サブエージェントのものを含む）が数千のツール呼び出しをした後にターミナルが固まる時間の大幅な短縮
- [Code Mode, Subagents] Code Mode でサブエージェントを起動した後、Code Mode の外と同じ待ち方の案内を Claude に伝えるよう改善
- [Code Mode] auto・bypass permissions モードの Code Mode で、ほとんどのスクリプトの後の 0.75 秒の待ちをなくして高速化
- [Code Mode, MCP] MCP サーバーのある新しい Code Mode のセッションのプロンプトキャッシュを改善し、サーバーの接続中と一覧の変化を Claude に伝える
- [Code Mode] ツールの説明を短くして Code Mode のトークン使用量を削減
- [Code Mode] Code Mode で、スクリプトが実行中のコマンドとその出力を表示
- [Code Mode] Code Mode の編集を改善（何も変えない編集でスクリプトが止まらず、失敗した編集の一致した所か最も近い所を Claude に伝える）
- [Code Mode] スクリプトが失敗したときに実行中だったツール呼び出しを Claude に伝えるように Code Mode を改善
- [Code Mode] Code Mode の auto・bypass モードで、開発サーバーを `/tasks` に出るバックグラウンドのタスクとして起動するよう Claude に伝えるように改善
- [Code Mode] Code Mode をオンにできないときのメッセージに、取れる対応を表示
- 【Windows】[Code Mode] スクリプトのシェルのコマンドが Git Bash で動くことと、同名の関数ではなく PowerShell の別名が動くことを Claude に伝えるように Code Mode を改善
- 🛡️ [Code Mode, Permissions] Code Mode の権限の確認を改善し、確認を求めるか拒否するサンドボックスのコマンドが増加
- [Permissions, Tools] `rm` の危険の確認が解析できない、`rm` を含まないシェルコマンドの拒否の文面の改善（Claude が無害なものを平易な書き方で送り直せる）
- [Permissions] macOS と Linux での深く入れ子になった存在しないパスに対する Bash の権限の確認と、URL を含む長いテキストの秘密情報のマスクの高速化
- [Permissions, Settings] 起動時と `/cd` のフォルダーの信頼の確認で、読み込むプロジェクトの設定ファイルを示し、起動時はコマンドを実行するファイルに印を付ける
- [Permissions] フォルダーの信頼の確認で、Claude Code が終了した理由を表示
- [Permissions] 非対話の実行とバックグラウンドのエージェントで、権限の確認がエラーで失敗したときのメッセージに原因を表示
- 🛡️ [Permissions, Tools] Bash の権限の確認で、一部のコマンドが先に確認を求め、答える人がいないときは拒否されるように改善
- 🔌 [Auto mode, Network] テレメトリーをオフにしているときや Anthropic API へのゲートウェイの背後で、Claude の質問への「yes」などの短い返事を auto モードが扱う方法を改善
- [Sandbox] サンドボックスの対象外のコマンドが、権限の確認がサンドボックスに頼ったためにサンドボックスの中で動いたとき、Claude に分かるよう改善
- 【Linux】[Sandbox] サーバーには起動したコマンドからしか届かないことを、Claude へのサンドボックスの説明に追加
- 🛡️ 【macOS・Linux】[Sandbox] Bash のサンドボックスの保護の改善
- [Settings, Terminal UI] `/config` の検索の改善（入力で始まる名前の設定が先に並び、「effort」で Model、「dark」「light」で Theme が見つかる）
- [Settings, Context] ターミナルの `/update-config` のコンテキストの使用を約 93,000 トークンから約 13,000 トークンに削減し、拒否された設定の編集では変えた設定だけを引用
- [Settings] プロバイダー・サインイン・`DISABLE_TELEMETRY` などの環境変数でオフになっているコマンドで、「Unknown command」ではなく理由を表示
- [Settings] `/config`・`/memory`・auto モードのセットアップで、オン・オフの設定を `on`／`off` と表示
- 🧩 [Settings, MCP] 設定ファイルや `.mcp.json` の JSON が壊れているときのエラーに行と列を表示
- [Sessions] `/resume` の一覧から、`/model` などの画面を開いて閉じただけのセッションを除く改善
- [Sessions] 多くのファイルを編集する長いセッションのメモリー使用量を改善
- [Sessions] 大きなセッションの再開の高速化
- [Sessions] 画像の多いセッションを再開するときのメモリー使用量の削減
- [Sessions, Remote Control] セッション間メッセージで、クラウドのセッションや別のコンピューターが一覧に無いときに、Remote Control がオフだと Claude が説明するように改善
- [Sessions] 非常に長いセッションの再開で、途中で終わったトランスクリプトの読み込みを 1 回再試行し、メッセージの欠落を削減
- [Sessions] 待機中のセッションの CPU 使用の削減（マシンを起こす回数を減らす）
- [Sessions, Terminal UI] エージェントビューの選択の画面で Home・End・ページ送りが効く。
- [Sessions, Terminal UI] エージェントビューとプロンプトの下のエージェントの行で、選んだ行の印と色をほかの一覧と揃える
- [Context] git リポジトリで `/compact` の後の最初のメッセージの応答時間を短縮
- [Terminal UI] トランスクリプトの検索で、編集と書き込んだファイルの中のテキストも見つかるよう改善
- [Terminal UI] 狭いターミナルで `/status`・フォーム・詳細の画面の配置を改善し、`/model` と `/effort` が約 40 桁に収まるよう改善
- [Terminal UI] `/desktop` のダウンロードの質問を y/n ではなく標準の一覧に改善
- [Terminal UI] 入力・ストリーミング・ウィンドウのサイズ変更の応答性の改善（特に長いセッション）
- [Terminal UI] Program Status Protocol（OSC 7501）の報告に、バックグラウンドのコマンド・モニター・MCP のタスクを含め、それらを待つセッションを作業中と表示
- [Terminal UI] ターミナルの各所（`/plugin`・`/mcp`・サインイン・セットアップ・設定・エージェントビュー・`/teleport`・Remote Control・更新のメッセージ・スピナーのヒント・`/powerup`・`claude --help`）の文言の改善
- [Terminal UI] 多くのダイアログと `?` の一覧のキーのヒントを、効くキー・順序・言い方で揃え、狭いウィンドウに収める
- [Terminal UI] `/add-dir`・`/export`・`/permissions`・`/feedback`・`/install-github-app` と Bedrock・Vertex のセットアップの入力欄の見た目を揃え、長い文を折り返し、拒否された値をその場で直せる。
- [Terminal UI] ダイアログ・パネル・トランスクリプトで、エラー・警告・確認の先頭に印を付け、読み込み中の行・状態の行・件数・時間の見た目と言い方を揃える
- [Terminal UI] `/permissions`・`/resume`・`/model` などの長いメニューで上下の行数を示し、`/` と `@` のメニューで隠れた行を数える
- [Terminal UI] 一覧の操作の改善（両端での折り返し、スラッシュコマンドのチェックボックスの一覧での Home と End、`/permissions` の検索で見つからないときの表示）
- [Terminal UI] フルスクリーン表示で、長いプロンプトの見えない行数を枠に表示
- [Terminal UI] `/autocompact` と `/scroll-speed` を、すべての値が見え、Home・End・クリックが効くスライダーに改善
- [Terminal UI] 待機中のメッセージの下の今すぐ送るヒントを「Queued」と表示し、メッセージの一部に見えないように改善
- [Terminal UI] ターミナルのセットアップで、変更の前にすべての変更を一覧で表示
- [Terminal UI] `/btw`・`/help`・`/scroll-speed`・設定のエラーのダイアログ・plugin や設定を勧めるダイアログの配置と余白の改善
- [CLI] `/install-github-app` のリポジトリ・シークレット・API キーの手順を標準の一覧とキー操作にそろえ、メッセージとエラーを分かりやすく改善
- [CLI] `/doctor` が報告の完成を待たず、見つけたものを順に表示
- [CLI] ターミナルでの `claude plugin`・`mcp`・`update`・`doctor`・`auth logout` の出力で、成功・失敗・警告の印を統一（パイプの出力は従来の形）
- [Code review, Usage] Team・Enterprise プランで、`/ultrareview` の費用の確認に、月の利用上限の残りがレビューの通常の費用より少ないときにその残りを示す改善
- [Artifacts] 公開したアーティファクトを誰が開けるかの答えを改善（前の公開の答えを繰り返さず、アーティファクトを確かめ直すよう Claude に伝える）
- [Artifacts] アーティファクトのツールで、アーティファクトのページが示すアドレスでアップロードしたファイルを読めるよう改善
- [Artifacts] アーティファクトのツールで、使わない `prompt`・`limit`・`label` を渡した呼び出しを失敗させずに無視するよう改善
- [Computer use] computer use の承認のダイアログに、アプリごとのアクセスの範囲と平易な警告を表示
- [Computer use, Remote Control] Remote Control 経由のターミナルのセッションからの Claude in Chrome の権限の要求で、claude.ai 上に対象のサイトの名前を表示（許可済みのときも）
- [Computer use] Claude in Chrome の長い `browser_batch` の呼び出しの待ち時間を 90 秒から 150 秒に延長
- [Remote Control] Remote Control で、`claude remote-control` と VS Code のセッションの返答が、書かれるそばからスマートフォンやブラウザーに流れるように改善
- 🛡️ [Remote Control, Web] Remote Control とクラウドのセッションのプッシュ通知での秘密情報のマスクの改善
- [SDK] SDK のアイドルのセッションで、長いターンの後と、スクリーンショットや大きなツールの結果を持つセッションを `--resume`・`--continue` した後のメモリー使用量を改善
- [SDK] 遅いコマンドやツールを実行する長い SDK のセッションのメモリー使用量と応答時間を改善
- 【Windows】[Platforms] セッションのフォルダーが確かめられないドライブにあるときのエラーで、理由と再試行が役立つかを示す改善
- 【Windows】[Platforms] 検索のプログラムの起動が遅い PC での、起動と最初の検索を改善
- 【Windows】[Platforms] Git Bash も PATH 上の `pwsh` も無いときに PowerShell の標準のインストール先を調べて起動を高速化（PATH の前の方にあるものより System32 の `powershell.exe` を優先）
- 【Windows】[Platforms] PATH が Git for Windows の bin フォルダーを指すとき、git.exe を直接起動して起動を高速化
- [Tools, Diffs] auto モードと bypass permissions モードで、Bash ツールの変更したファイルの diff を早く用意するよう改善
- [Tools] 大きな PNG 画像の読み込みの高速化と、代わりに送る JPEG の画質の改善
- [Tools] ファイルの読み取りや編集の後の応答時間の短縮（Windows で特に目立つ）
- [Tools] Monitor の監視が何のイベントも無く期限を迎え、コマンドが stderr に書いていたときに、そのことと出力のファイルを Claude に伝える
- 【Windows】[Tools] ローカルのパスで組み込みの ripgrep の検索ごとにコンソールホストを起動しなくなり、Grep と Glob が高速化
- 【Windows】[Tools] PowerShell ツールのコマンドごとに最大約 0.5 秒の高速化
- 【Windows】[Tools] セッションの最初の Bash コマンドを約 1 秒高速化
- 🛡️ [Tools] 新しいモデルと PowerShell での commit で、秘密情報を含みそうなファイルを commit しないよう Claude に伝える改善
- [Auth] `/tui` などのその場の再起動でログインの更新を少し待つようにし、サインアウトされにくく改善
- [Auth] API が Console のサインインを拒否したときのエラーで、管理者の設定ではなく `/login` の実行を案内
- [Auth] サインインの入力で、確認コードや Web アドレスを貼ったときにすべきことを示し、正しいコードを貼れるよう入力欄を残す。
- [Auth] `/login` の画面のコードの入力欄・拒否されたコードの理由の表示・短いウィンドウでのスクロールを改善
- 🛡️ [Auth] `/logout` と `claude auth logout` でログインの取り消しを再試行し、サーバーが確認しないときは取り消す場所を案内
- 🛡️ [Auth, MCP] `/design-login`・`/install-github-app`・MCP のサインインの画面を `/login` に合わせ、前の 2 つでは貼ったコードを伏せて表示
- 🔌 [Auth] API キーと Anthropic のプロファイルの両方があるときの警告で、使っている方とプロファイルへの切り替え方を示す改善
- 🔌 [Network] `CERT_SIGNATURE_FAILURE` の接続のエラーで、CA の更新の後に考えられる原因と、IT が変えられることを表示
- [Diffs] ファイルの diff の高速化

</details>

<details><summary>細かな改善・VS Code（4 件）</summary>

- 【VS Code 拡張】[Tools] Claude が続けて編集するときに新しい問題の待ちを 1 回にまとめて高速化（問題が後の編集で報告されることがある）
- 【VS Code 拡張】[Tools] Edit と Write の高速化（タブで開いていないファイルでは新しい問題を待たない）
- 【VS Code 拡張】[Chat UI] `rg` が `PATH` にあるときの、大きなワークスペースでの @ のファイル検索の高速化（並びはターミナルに近くなり、打ち間違いへの許容は減る）
- 【VS Code 拡張】[Chat UI, Models] 初めて開くフォルダー・空のウィンドウ・worktree で、起動してすぐモデルを選べるよう改善（サードパーティーのプロバイダーを除く）

</details>

<details><summary>bug fix・ターミナル（457 件）</summary>

- [Models] `/context` の後、最初のメッセージの前にモデルを変えたとき、システムプロンプトに前のモデルの指示が残る問題の修正
- [Models] `/status` が、opusplan と haiku が plan モードで使うモデルを示さない問題の修正
- [Models] `/model` で保存したモデルが「Default (recommended)」と表示される問題の修正（Default はプランの既定のモデルを示し、ターミナルで選ぶとその既定に戻る）
- [Models, Terminal UI] `/model` でモデルを選んだ後に画面が空になってキー入力を落とし、`/model <alias>`・`/effort <level>` でプロンプトが一瞬消えて直後の入力を落とす問題の修正
- [Models, Terminal UI] フルスクリーン表示で、`/effort` のスライダーがマウスのクリックに反応しない問題の修正
- [Models, Terminal UI] 「Switch model?」「Change effort level?」の質問にキーのヒントが出ない問題の修正
- 🏛️ [Models] ターンの途中でモデルが変わった後、Claude がコミットの帰属のリマインダーに返答してターンを早く終えることがある問題の修正（managed settings で PR の帰属の行を設定している所では起きうる）
- 🏛️ [Models] `/model` で Default を選ぶと、保存したモデルが組織の既定のモデルに置き換わる問題の修正（Default の行が保存したモデルを示していたとき）
- [Skills] Claude Design がファイルを別の名前で保存したとき、`/design-sync` がアップロードしたばかりのファイルを削除する問題の修正
- [Skills, Subagents] `--add-dir` に作業フォルダーを指定したときやホームフォルダーで起動したときに、新しい skill・コマンド・エージェントのフォルダーを見落とす問題の修正
- [Skills, Subagents] セッション中に初めて作った skill・コマンド・エージェントがすぐには見つからない問題の修正
- [Skills, Subagents] 失敗・拒否された skill とエージェントの呼び出しが「Initializing…」のまま表示される問題の修正
- [Hooks, Terminal UI] `/hooks` で戻ると位置を失う問題の修正
- [Hooks] `/hooks` が `--settings` で渡した hook を表示しない問題の修正
- [Hooks] `/hooks` のヘルプが存在しない入力のフィールドを挙げる問題の修正
- 🧩 [Hooks, Context] 大きすぎるとして拒否されたリクエストの後のコンパクション中に、agent hook がタイムアウトを過ぎても動き続ける問題の修正
- [Plugins] 複数の `claude plugin` コマンドを同時に実行したとき、plugin がインストール済みの一覧から消える問題の修正
- [Plugins] 保存や削除が遅れて終わったときに、`/plugin` が skill を開き直す・開いているページを閉じる問題の修正
- [Plugins] 変更の実行中に plugin のページを離れると、`/plugin` が違う plugin のアンインストールを尋ねる・Esc を無視する問題の修正
- [Plugins] 結果なしの検索やタブの行のクリックの後、`/plugin` の Installed タブで入力と矢印キーが効かない問題の修正
- [Plugins] `/plugin` で Enter を押し続けると、入っている plugin がいくつもオフになる問題の修正
- [Plugins] plugin のトーストに、ほかの plugin の文が出ることがある問題の修正
- [Plugins, Terminal UI] `/plugin` でクリックの後の Enter が plugin をインストール・無効化してしまう問題の修正
- [Plugins, Subagents] `--resume` の一覧から再開すると、plugin のエージェントが落ちる問題の修正
- [Plugins, Terminal UI] `/plugin` の検索欄に一度に多くのキーが届くとクラッシュする問題の修正
- [Plugins, Terminal UI] `/plugin` の Installed タブで、検索を消した後にカーソルが消える問題の修正
- 【macOS】[Plugins, Hooks] セッションの実行中に、claude.ai と同期した plugin の hook が「Plugin directory does not exist」で失敗する別のケースの修正
- [MCP] ターミナルのプロンプト入力で @ で指定した、claude.ai のコネクタと plugin のサーバーの MCP リソースが添付されない問題の修正
- [MCP] サーバーの URL が同じで名前の違う claude.ai のコネクタが落とされる問題の修正
- [MCP, Plugins] `/mcp` が plugin のサーバーを組み込みとして並べる問題の修正（「Plugin MCPs」の下に並び、`--mcp-config` と組み込みのサーバーは「Other MCPs」の下、サーバーのページに plugin の名前）
- [MCP, CLI] claude.ai のコネクタに `claude mcp remove` を使ったとき、手立てを示さない問題の修正（/mcp でオフにするか claude.ai で外すよう示す）
- [MCP] claude.ai にクエリを除いた同じ URL のコネクタがあるとき、`/mcp` の「Connect on claude.ai」の確認が「not connected」と言う問題の修正
- [MCP] tool search のあるセッションで、接続した MCP サーバーのツールを読み込めなかったことが Claude に伝わらず、ツールの無いサーバーとして扱われる問題の修正
- [MCP] セッション中に追加したか断ったサーバーがあるのに、`/mcp` がサーバーが無いと表示する問題の修正（取るべき操作を表示）
- [MCP, Terminal UI] `/mcp` と `/plugin` の MCP のツールの一覧で、ツールから戻ると位置を失う問題の修正
- [MCP] 並行した MCP ツールの呼び出しで、2 つの長い結果が同じミリ秒に届くと、別の呼び出しの保存した結果を読む問題の修正
- [MCP, Web] クラウドのセッションのワーカーが入れ替わった後に、承認した MCP のリソースのツールが使えないことが Claude に伝わらない問題の修正
- [MCP, Terminal UI] MCP サーバーの再接続中に Esc が効かない問題の修正（Esc か Ctrl+C 2 回で待ちを閉じ、再接続は裏で続く）
- [MCP, Terminal UI] `/mcp` の Enable が遅いサーバーで進み具合を示さず、2 回目の Enter で無効に戻る問題の修正
- [MCP, Terminal UI] バックグラウンドの MCP タスクの質問で、Ctrl+C の案内が実際と違い「cancel」と表示する問題の修正
- [MCP, Auth] `c` で MCP のサインインの URL をコピーすると、貼り付けの欄に `c` が残る問題の修正
- [MCP, Terminal UI] MCP サーバーの入力フォームで、Tab と Shift+Tab で欄を移れない・空にした必須の欄に印が残る問題の修正
- 🧩 [MCP, Subagents] サブエージェントが宣言する MCP サーバーが、ほかのサブエージェントやセッションが使用中でも、1 つの終了で止められる問題の修正
- 🧩 [MCP, Sessions] セッションをバックグラウンドに移すと、実行中の MCP タスクが止まったと報告される問題の修正（stdio かヘッダーを設定するサーバーを除き、バックグラウンドのセッションが追える）
- 🧩 [MCP] 遅い再接続の後にバックグラウンドの MCP タスクが止まる問題の修正（古いプロトコルのバージョンのまま残った HTTP の MCP サーバーの多くに自動で再接続）
- 🧩 [MCP, Tools] MCP サーバーやウェブサイトが `application/octet-stream` で送る PDF・画像・Office のファイルが .bin で保存され、PDF と画像を Claude が読めない問題の修正
- 🧩 [MCP] 同じアドレスの plugin や MCP サーバーの接続に失敗すると、Claude Docs のコネクタのツールが消え、エラーが誤って `/login` を勧める問題の修正
- 🧩 [MCP, Network] VPN の切断のような長い障害の後に、リモートの MCP サーバーが切れたままになる問題の修正（https でホスト名で届く多くのサーバーを約 1 日、裏で再試行）
- 🧩 [MCP] リモートの MCP サーバーの質問を断った後にサーバーがツールの呼び出しを失敗させたときに、断ったことが Claude に伝わらない問題の修正
- 🧩 [MCP] ローカル（stdio）の MCP サーバーが起動に失敗した理由を、`/mcp` が表示しない問題の修正
- 🛡️ [MCP, Auth] MCP サーバーの認証を消したとき、トークンの更新中だとサインインし直される問題の修正
- 🛡️ [MCP, Tools] ツールの検索で、正確な名前で求めたツールの代わりに別の MCP サーバーのツールを読み込むことがある問題の修正（そのツールの確認が再び出ることがある）
- [Subagents] 止めたバックグラウンドのサブエージェントが止まったままにならないことがある問題の修正
- [Subagents, SDK] アプリや SDK が動かすセッションで、終わる直前に止めたバックグラウンドのエージェントを Claude が待ち続ける問題の修正
- [Subagents, Models] plan mode で `opusplan` か `haiku` のとき、サブエージェントが起動するサブエージェントと fork が plan mode 用のモデルで動く問題の修正
- [Subagents] 再開中に止めたバックグラウンドのエージェントが動き続ける問題の修正
- [Subagents] agent teams の名前付きのチームメイトで、Agent ツールの `effort` パラメーターが無視される問題の修正
- [Subagents] バックグラウンドのエージェントへのメッセージで、貼り付けた画像の代わりに長いファイルパスが表示される問題の修正
- [Subagents, CLI] `--agents` で渡したエージェントが、plugin の読み込み・再読み込みの後に失われる問題の修正
- [Subagents, Context] リードと別のモデルで動くプロセス内のチームメイトが、リードのコンテキストの上限と誤ったモデルでコンパクションする問題の修正（自分の上限とモデルを使う）
- [Subagents] 完了したサブエージェントが、メッセージを送った兄弟のサブエージェントのモデルと effort で再開する問題の修正
- [Subagents] バックグラウンドのエージェントを起動したサブエージェントが結果を読まずに終わると、そのエージェントの完了がメインの会話に伝わらない問題の修正（auto モード以外）
- [Subagents] 権限の確認で 30 秒以上待ったバックグラウンドのエージェントを、Web と SDK で Claude がまだ実行中と報告する問題の修正
- [Subagents, Auto mode] auto モードで、追加のメッセージへのバックグラウンドのエージェントの返答が落ちても Claude に伝わらない問題の修正（バックグラウンドのコマンドを待つエージェントからの繰り返しの起こしも削減）
- [Subagents, Chat UI] Web と VS Code で、バックグラウンドのタスクで起こされたサブエージェントのプロンプトとして、生のタスクの通知を表示する問題の修正
- [Subagents] ほかのサブエージェントがメッセージを送ったバックグラウンドのサブエージェントを、メインの会話が黙って待ち続ける問題の修正（報告先のエージェントを伝える）
- [Subagents] 終了のダイアログで Ctrl+C 2 回で終えたときやインターフェースのクラッシュの後に、バックグラウンドのエージェントにツールの呼び出しを断ったと伝わる問題の修正
- [Subagents, Terminal UI] 表示中のサブエージェントやチームメイトのプロンプト欄に、上キーや Esc でメインの会話の待ち行列のメッセージが移る問題の修正
- [Subagents, Terminal UI] プロンプトの下のエージェントの行が、ターンの終わった後も実行中と表示する問題の修正（待っているものを表示し、`/tasks` はバックグラウンドのコマンドごとにサブエージェントを示す）
- [Subagents, Terminal UI] プロンプトの下のエージェントの行で、止まった・失敗したエージェントが実行中や「Done」に見える問題の修正
- [Subagents, Terminal UI] 開いたバックグラウンドのエージェントが、リクエストの再試行中に通常のスピナーを表示する問題の修正
- [Subagents, Terminal UI] Claude が 1 回の返答で 3 つ以上のエージェントを起動したときに、「background agents launched」の行が 2 つまでしか数えない問題の修正
- [Subagents, Terminal UI] auto モードで、サブエージェントのツールの数に最終報告を渡す呼び出しまで数える問題の修正
- [Subagents, Terminal UI] フルスクリーン表示の外で、別のモデルで動くサブエージェントやチームメイトを表示している間も、ようこそのヘッダーがセッションのモデルを表示する問題の修正
- [Subagents, Terminal UI] バックグラウンドのエージェントを表示中に貼り付けた画像が、テキストの `[Image #1]` として届く問題の修正
- 🧩 [Subagents] 同じ名前を宣言するユーザーとプロジェクトの 2 つの agent のファイルのどちらを使うかが、ファイルの検索の順で変わる問題の修正
- 🧩🛡️ [Subagents, Artifacts] 一部のクラウドのセッションで、`disallowedTools` に `Artifact` を挙げたサブエージェントにアーティファクトのツールが渡される問題の修正
- [Code Mode] Code Mode で Claude が組み込みのグラフのツールを呼ぶと失敗する問題の修正
- [Code Mode, Context] Esc と `/compact` の後、Code Mode のスクリプトが読んだファイルが復元されない問題の修正
- [Code Mode, Context] Code Mode で最初の返答の前に、`/context` がシステムのツールを少なく数える問題の修正
- [Code Mode] Esc の後、Code Mode がスクリプトの終わった編集と止めたコマンドを隠し、終了時に失う問題の修正
- [Code Mode] Code Mode の暴走したループでマシンのメモリーが埋まる問題の修正（上限で止める）
- [Code Mode] Code Mode が読んだ大きなテキストファイルをすべてメモリーに保持し、バックグラウンドのサブエージェントを起こすたびにメモリーが増える問題の修正
- [Code Mode, MCP] MCP のフォーム・リンクの確認や常に確認する確認が答えを待っている間に、Code Mode がスクリプトを 10 分の上限で止める問題の修正
- [Code Mode, MCP] 2 分を超える MCP の呼び出しで、Code Mode のスクリプトが「moved to the background」のメッセージをデータとして受け取る問題の修正（最長 10 分待ち、その後はエラー）
- [Code Mode] Code Mode のスクリプトの `let x;` が、前のスクリプトで `x` に入れた値を保つ問題の修正
- [Code Mode] Code Mode のスクリプトで、引数の要らないツールを引数なしで呼ぶと、引数が足りないエラーで失敗する問題の修正
- [Code Mode] 4,096 を超えるツールのあるセッションで、Code Mode のスクリプトが `tools` からツールを使えなくなる問題の修正
- [Code Mode] auto・bypass 以外のモードの権限の確認・plan の承認・質問が 10 分開いたままだと、Code Mode がスクリプトを止める問題の修正
- [Code Mode, MCP] auto・bypass permissions モードの Code Mode のスクリプトが、前のスクリプトの実行中に接続した MCP サーバーを呼べない問題の修正
- [Code Mode, Sessions] `claude --resume` の選択画面で選んだセッションで、auto・bypass permissions モードの Code Mode のスクリプトがバックグラウンドで動かない問題の修正
- [Code Mode, Sessions] 1 つの返答で複数のスクリプトを実行したセッションを再開すると、Code Mode が読み込んだ skill・hook の文脈・承認に添えたメモを失う問題の修正
- [Code Mode, Sessions] 選択画面からや権限を確認するモードで再開したときに、Code Mode のスクリプトが中断されたことを Claude に伝えない問題の修正
- [Code Mode] 前に失敗したスクリプトが設定しなかったトップレベルの変数に、Code Mode が黙って `undefined` を使う問題の修正
- [Code Mode] 失敗したコマンドの長い出力が切られたことを、Code Mode のスクリプトに伝えない問題の修正
- [Code Mode] `{` のブロックで始まる正しいスクリプトを Code Mode が拒否する問題の修正
- [Code Mode] トップレベルの `await` と `return` の両方を使うスクリプトを Code Mode が拒否する問題の修正
- [Code Mode] スクリプトが読み書きした後の小さなファイルを @ で指定しても、Code Mode で添付されない問題の修正
- [Code Mode, Subagents] 読み取り専用のサブエージェントに、Code Mode が呼べない `write()`・`edit()` を示す問題の修正
- [Code Mode] Code Mode で Esc の後に `/model` などのコマンドを打つと、Claude が自分でターンを始める問題の修正
- [Code Mode, Workflows] Code Mode の Claude に、workflow は頼まれたときだけ実行することや、`/config` で決めた workflow の大きさが伝わらない問題の修正
- [Code Mode, Auto mode] auto モードで、Claude が 2 つ目のスクリプトを始めると、実行中の Code Mode のスクリプトに権限の確認と拒否が出る問題の修正
- 🧩 [Code Mode] path-scoped の rules か Read の拒否ルールのあるプロジェクトで、Code Mode のコードが数百のファイルを読んだ後に長く止まる問題の修正
- [Workflows, Terminal UI] workflow の保存のフォームで、矢印キーが後ろの workflow のビューの選択を動かす問題の修正
- [Workflows] 呼び出しが失敗した後の workflow の再開で、終わったエージェントがすべて再利用されると Claude に伝わる問題の修正（再利用した数と止まった所を伝える）
- [Permissions] 権限の確認で承認時に添えたテキストと画像が、承認したコマンドやツールの失敗で捨てられる問題の修正
- [Permissions, Settings] サブフォルダーや worktree の `.claude/settings.local.json` が読めない・壊れているとき、権限ルールやディレクトリを足した後に「Couldn't save this change」と誤って警告する問題の修正
- [Permissions, Terminal UI] 出たばかりの権限の確認で Esc が無視される問題の修正
- [Permissions, Tools] `Edit` の拒否ルールがコピー元だけに当たるときに、ファイルの `cp` が拒否される問題の修正
- [Permissions, Tools] rm を含まず Claude Code が確実に読めない一部のコマンドで、Bash の権限の確認に誤解を招く「Dangerous rm operation」の警告が出る問題の修正
- [Permissions, Settings] 設定ファイルに書けないときに、`/permissions` やツールの確認で足したルールと `/add-dir` のフォルダーが保存されたように見える問題の修正（警告でファイル名を表示）
- [Permissions, Terminal UI] Tab で隠した、権限の確認に打ったメモが Claude に送られる問題の修正
- 🛡️ [Permissions, CLI] 内容に括弧を含む一部の `--disallowedTools` のルールの問題の修正
- 🛡️ [Permissions, Terminal UI] 信頼済みの親フォルダーの下で出るフォルダーの信頼の確認で、上キーと Enter で「Yes」と答えてしまう問題の修正
- [Auto mode] auto モードで、作業フォルダーの外や自分自身を指すシンボリックリンクの `rm` に手動の承認を求める問題の修正
- [Auto mode, Usage] 保存された古い値が残っていると、auto モードが利用量に数えられるローカルの判定のまま動く問題の修正
- 🛡️ [Auto mode, Permissions] `/auto-mode-setup` がプロジェクトを調べて規則を提案するとき、最近の auto モードの拒否を無視する問題の修正（拒否から許可ルールを提案することがあり、保存の前に 1 つずつ確認する）
- 🛡️ [Auto mode] セットアップの最後の余分な Enter で、auto モードを既定にする提案を受け入れてしまう問題の修正
- 🛡️ [Auto mode, Terminal UI] 起動時の auto モードの提案の上で打ったメッセージが失われ、その Enter で提案を受け入れてしまう問題の修正
- 【Linux】[Sandbox] ブランチ名が正しい UTF-8 でないとき、Bash のサンドボックスがコマンドごとに `.git/HEAD` の名前を変える問題の修正
- 【Linux】[Sandbox] サンドボックスのコマンドの途中で止めたときに、`.git/config.lock` などの空のファイルがプロジェクトに残ることがある問題の修正
- 🛡️ 【Linux】[Sandbox] `/sandbox` が `allowUnixSockets` のエントリを許可済みと表示する問題の修正（Linux ではそのソケットを開かないと示す）
- [Settings] 複数の Claude Code のプロセスが同時に保存したとき、ユーザー設定の変更が失われる問題の修正
- [Settings] ディスクが満杯のとき、`~/.claude.json` の不完全なバックアップが残り、正しいバックアップを押し出す問題の修正
- [Settings, Terminal UI] 24 行のフルスクリーン表示で、`/config` の Project instructions の選択肢が 4 つのうち 1 つしか出ない問題の修正
- [Settings] ネットワークの停滞やファイルのロックで読めなくなった `~/.claude.json` が、保存の途中で既定値に戻ることがある問題の修正
- [Settings] 多くの設定を変えた後に、`/config` が何も言わない、または「dismissed」と表示する問題の修正
- [Settings] `FORCE_COLOR` を負の数にすると起動時にクラッシュする問題の修正
- [Settings] `/config` などからの設定の変更が、警告なしに保存に失敗する問題の修正（プロンプトの下に表示）
- [Settings, Terminal UI] `CLAUDE_CONFIG_DIR` がほかのフォルダーを指していても、`/statusline` が `~/.claude/settings.json` に書く問題の修正
- [Settings] テーマを変えた後に、`/config` が「Set theme to …」ではなく閉じたと表示する問題の修正
- [Settings] 数千段に入れ子になった値を含む設定ファイルで、クラッシュする・ときどきしか適用されない問題の修正（64 段を超える値は警告して捨てる）
- [Settings] セッション中にエラーを含んだまま保存した設定ファイルが、黙って読み飛ばされる問題の修正（警告でファイル名を表示）
- [Settings] ON の直後に OFF を選ぶと、`/privacy-settings` が「set to true」と表示する問題の修正
- [Settings] `/config` の Reduce motion と Show tips が今のフォルダーにしか効かない問題の修正
- 🧩 [Settings, Tools] 設定・plugin marketplace のエントリ・Grep のファイルの絞り込みの不正な glob パターンで固まる問題の修正
- 🛡️ [Settings] 保存中にキーを打つと、更新された規約への OFF の答えが置き換わる問題の修正（起動時と `/privacy-settings`）
- 🛡️ [Settings] `/privacy-settings` の切り替えが、素早い 2 回押しで画面と逆を保存する・Esc の後のキーで設定を変える・保存の失敗を知らせない問題の修正
- 🛡️ [Settings, Auth] 別のターミナルで別のアカウントにサインインした後に、`/privacy-settings` が選択を違うアカウントに保存する問題の修正
- [Sessions] 最後に保存したメッセージの時刻が無いか不正なとき、`--continue` と `--resume` が空のセッションを開くか失敗する問題の修正
- [Sessions] 複数のタスクの更新が同時に走ったとき、タスクの依存関係とメタデータが失われる問題の修正
- [Sessions, Web] `/teleport` でクラウドのセッションを選ぶと、開いている会話が置き換わる問題の修正（新しいセッションを始め、`/resume` で元の会話に戻れる）
- [Sessions] 再開したセッションで、終了時に途切れた編集・質問・計画を「Rejected」「Declined」と表示する問題の修正
- [Sessions] 再開時の以前のメッセージについての行が、壊れていないファイルを壊れていると表示する問題の修正
- [Sessions, Web] サービスが遅いときにリモートのセッションが再起動すると、待っていた権限の確認が失われ、その答えが無視される問題の修正
- [Sessions, Remote Control] 始まったばかりか、タイトルに @ を含むクラウドと Remote Control のセッションに、Remote Control をオンにしたセッションからのセッション間メッセージが届かない問題の修正
- [Sessions] `/teleport` の読み込みエラーの画面が Enter で閉じる問題の修正
- [Sessions] 空の返答や強制終了したコマンドの後に再開したセッションが、再度のクラッシュやバックグラウンドへの移動の後に答えを失う・巻き戻したプロンプトが戻る問題の修正
- [Sessions] 再起動中に Stop を押した後に送ったメッセージを、その後のクラッシュでリモートのセッションが忘れる問題の修正
- [Sessions, Remote Control] Remote Control のセッションで、ほかのセッションからの「later」の優先度のメッセージが、ターンの終わりを待たずに実行中のターンに加わる問題の修正
- [Sessions] タイムアウトやレート制限の後、クラウドと Remote Control のセッションへのメッセージが古いアドレスで失敗と報告される問題の修正（届いたかもしれないときは Claude がそう伝える）
- [Sessions, CLI] worktree の最上位に `HEAD` という名前のファイルかフォルダーがあると、`claude agents` と `claude rm` が push 済みのセッションの削除を拒否する問題の修正
- [Sessions] クラウドや Remote Control のセッションが多いアカウントで、長い ListAgents の結果が多くのセッションを隠す問題の修正（ページに分ける）
- [Sessions] `/tasks` のタスクの詳細で 2 回目の x が次のタスクも止める問題の修正
- [Sessions] 選んだセッションの再開に失敗しても、`/teleport` が何も表示しない問題の修正
- [Sessions] ブランチ名やフォルダーのパスが長いと、`claude --resume` と `/resume` で選んだセッションが画面から外れる問題の修正
- [Sessions] `/resume` がウィンドウに入るより 1 つ少なくセッションを並べる問題と、多くの支出の上限の後に、送り直しても効かない「Resend your message」のヒントが出る問題の修正
- [Sessions] 終了時に worktree を残したと表示しない問題の修正
- [Sessions] プロセス番号が別のユーザーのプロセスに再利用されたときに、バックグラウンドのサービスが SSH のログインなど自分のプロセスを終わらせる問題の修正
- [Sessions] 直前のターンが空の返答で終わった後のクラッシュで、再開したセッションが最近のターンを失う問題の修正
- [Sessions] メモリーが少なくなったときに、再開したセッションが前の会話の履歴を失う問題の修正
- [Sessions] 会話を引き継いだ元の古いセッションを開く・止める・消すと、バックグラウンドのセッションが止められてリクエストを失う問題の修正
- [Sessions] Stop hook の実行中でバックグラウンドの作業が残っているときに打った `/goal clear` や新しい `/goal` が効かない問題の修正
- [Sessions, Terminal UI] 幅の狭いターミナルで、`/teleport` の一覧からセッションが隠れる問題の修正
- [Sessions] worktree の終了のダイアログが、新しいフォルダーを未コミットのファイル 1 つと数える問題の修正
- [Sessions] `/resume` の検索で、古いセッションがあるのに「No sessions match」と表示し、数字を打つと検索せずにセッションを開く問題の修正
- [Sessions, Terminal UI] フルスクリーン表示で、`claude --resume` のセッションのプレビューが乱れ、スクロールしない問題の修正
- 【IDE 連携】[Sessions] 2 つ目の Claude Code のセッションで `/ide` を使うと、最初のセッションとエディターの接続が黙って切れる問題の修正（最新の接続を優先し、切れた側に戻し方を表示）
- 🛡️ [Sessions, Permissions] 計画を承認した後、バックグラウンドのセッションが前の権限モードで再開することがある問題の修正
- 🛡️🔌 [Sessions, Auth] バックグラウンドのサービスにターミナルの API キーやトークンが無いときに、エージェントビューから再開した過去の会話がサービス側のサインインで送られる問題の修正
- [Context] とても長い会話のコンパクションの直後に、最大数分固まる問題の修正
- [Context] HTML コメントを含む CLAUDE.md とメモリーのファイルから、リンクの参照定義が落ちる問題の修正
- [Context, Settings] settings.json から消した `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` が、実行中のセッションで効き続ける問題の修正
- [Context] 自動のコンパクションが `/compact` のようにシステムプロンプトを作り直さず、前のものを使い回す問題の修正
- [Context] 出力トークンの上限で切れた返答の直後のコンパクションで、その返答のツール呼び出しと結果が失われる問題の修正
- [Context] Bedrock で、またテレメトリーをオフにしたときに、コンパクションが要約せずにメッセージの 1 つに返答する・Claude の最後の返答を要約から落とすことがある問題の修正
- [Context] `/memory` が読み取り専用のファイルを、変更が保存されないかもしれないという警告なしで開く問題の修正
- 【Windows】[Context] ドライブ文字の大文字小文字が違うパスに `claudeMdExcludes` のパターンが一致しない問題の修正
- [Terminal UI] フルスクリーン表示で計画が届いたとき、入力中の残りの文字が失われる問題の修正
- [Terminal UI] 段落の後ろで絵文字の前にバックスラッシュがあるとき、太字・斜体の後の 1〜2 文字が markdown の表示で隠れる問題の修正
- [Terminal UI] 終わりなく出力する status line のスクリプトで、プロンプトが固まり数 GB のメモリーを使う問題の修正
- [Terminal UI] フルスクリーン表示や短いウィンドウで、パネル・質問・`/help`・履歴の検索・バックグラウンドのタスクの一覧の行や見出しが欠け、ダイアログの表が折り返す問題の修正
- [Terminal UI] 権限の確認・質問・`/model`・`/rewind` のキーのヒントが `keybindings.json` を無視する問題の修正
- [Terminal UI, Settings] 自動スクロール・PR の状態のバッジ・自動コンパクションの警告・ultracode のタグが、実行中のセッションで `/config` の切り替えに従わない問題の修正
- [Terminal UI] `/add-dir`・`/tui` のフィードバック・workflow の保存のフォームで、独自の取り消しのキーが効かない問題の修正
- [Terminal UI] フルスクリーン表示で、「Jump to bottom」の表示がコピーとスクロールの後に隠れたままになり、ラベルの変更で下の行が空になり、PageUp の連打で行き過ぎる問題の修正
- [Terminal UI] メモリーが少ないときに画面の更新が飛ばされることがある問題の修正
- [Terminal UI] スクロールバックで、長いコードブロックの空行が消え、別の行が重なる問題の修正
- [Terminal UI] プロンプトの提案に `_(no suggestion)_` のような仮の文字が出ることがある問題の修正
- [Terminal UI] 複数のスタイルを指定する色のコードを含むプロンプトで、キーワードやコマンドを強調すると文字が消える問題の修正
- [Terminal UI] 非常に長い入力や壊れた入力でマークダウンの描画が固まる問題の修正
- [Terminal UI] まれに画面が固まる問題の修正
- [Terminal UI, Permissions] 権限の確認や質問の直後に打った Esc がよく失われる問題の修正（Alt を Esc とキーで送るターミナルでは、使っていない Alt・Option キーでそこを断る）
- [Terminal UI] 遅い接続で分断された貼り付けやターミナルの応答が、プロンプトに入力される問題の修正
- [Terminal UI, Subagents] スピナーとサブエージェントのトークン数が、再試行した返答を二重に数える・ストリーミングでない返答を数えない・考えている間に止まる問題の修正
- [Terminal UI] Cmd を報告するターミナルで、Cmd と文字のキーの組み合わせがプロンプトに入力される問題の修正
- [Terminal UI] フルスクリーン表示で、GNOME Terminal の Ctrl+クリックでリンクが 2 回開く・マウスのサイドボタンがクリックになる・間を置いた逆向きのホイールの最初の 1 段が無視される問題の修正
- [Terminal UI] tmux・ssh の外の Konsole の Shift+Enter と、kitty のキーボードプロトコルのターミナルでの非ラテン文字の配列の Alt のショートカットの問題の修正
- [Terminal UI] フルスクリーン表示でコピーしたテキストに引用の線が入る・上へドラッグしたときに折り返しの空白が消える・「Jump to bottom」の表示の下の語が抜ける問題の修正
- [Terminal UI] `!` のコマンドに貼り付けた画像のパスが添付ファイルになる問題の修正
- [Terminal UI] `?` のショートカットの一覧を開いている間、Ctrl+C で終了の警告が出ない問題の修正
- [Terminal UI] フルスクリーン表示の Ctrl+R の検索と `/theme` の色の編集で、まとめて届いたキーで違う行を選ぶ問題と、そこと `/config`・`/plugin` の検索でキーが落ちる問題の修正
- [Terminal UI] GNU screen の中で色が違う・出ない問題の修正
- [Terminal UI] フルスクリーン表示で、多数のバックグラウンドの通知が開いたダイアログの上の枠に食い込む問題の修正
- [Terminal UI] `/bug` が報告を送った後に「キャンセル」と表示する問題の修正
- [Terminal UI] Pro・Max の利用者向けのトランスクリプトの共有の質問を、Esc で閉じられない問題の修正
- [Terminal UI] 名前を空にすると `/export` が `.txt` という名前のファイルを書く問題の修正
- [Terminal UI] `/exit` と Ctrl+D で実行中の作業の説明が違う問題と、止まった workflow について `/exit` が警告する問題の修正
- [Terminal UI] `/export` が確認せずに既存のファイルを上書きする問題の修正（ダイアログで確認し、`/export <name>` はファイルを残す）
- [Terminal UI] 利用上限のメニューの後の余分な Enter で、入力途中の `!` コマンドが実行される問題の修正
- [Terminal UI] プロンプトが `/tmp/a.txt` のようなファイルのパスで始まると、貼り付けた画像が落ちる問題の修正
- [Terminal UI] 一時的なメモリー不足のエラーの後に、画面が空白のまま固まる問題の修正
- [Terminal UI] 画面が固まるかセッションが終わる、まれな表示の問題の修正
- [Terminal UI] 数千の @ の指定を含むメッセージで、返答の前に固まる問題の修正（ファイルとして調べるのは最初の 100 件）
- [Terminal UI, Hooks] Stop の hook の実行中に、フォーカスビューが完了した返答を隠したままにする問題の修正
- [Terminal UI] 行を遅れて読み込む一覧で、Enter と矢印キーが無視されることがある問題の修正
- [Terminal UI] ← でエージェントビューを開いた直後に Ctrl+C で終了すると、画面が空白になりシェルにマウスのコードが残る問題の修正
- [Terminal UI] 信頼の確認の直後の Ctrl+C で、ターミナルがフルスクリーン表示のまま残る問題の修正
- [Terminal UI] フルスクリーン表示で ← でエージェントビューを開くと、シェルが一瞬見える問題の修正
- [Terminal UI] ターミナルの表示の問題の修正（Ghostty でのサイズ変更時のスクロールバックの乱れ、古い tmux の下の Windows Terminal と VTE 0.50.0 でのリンクのアドレスの非表示、16 色での選択の強調の欠落）
- [Terminal UI] kitty・Ghostty・iTerm2 の中で `allow-passthrough` を有効にした tmux で、一部の行が乱れる問題の修正
- [Terminal UI] トランスクリプトの検索で、n と N が一致を飛ばす問題の修正
- [Terminal UI] 長いセッションでトランスクリプトの検索（ctrl+o の後に /）を取り消すと、検索を始めた所から遠くに移る問題の修正
- [Terminal UI] 短い行や空の行を通ると、上下の移動でカーソルの列がずれる問題の修正
- [Terminal UI] シェルモードで、`&&`・`;`・`|` の後（コマンドの位置）で Tab がファイル名を補う問題の修正
- [Terminal UI] MCP サーバーの長い質問が 1 行で切れる、テキスト欄が長い貼り付けを隠す、`/plugin` のオプションと `/login` の Bedrock と Vertex の手順で区切り線が二重になる問題の修正
- [Terminal UI] リンクや色を含むコマンドの出力で「+N lines」の数が多すぎる問題と、短いウィンドウでトランスクリプトの `?` のヘルプが終わり方を隠す問題の修正
- [Terminal UI] スクリーンリーダーのモードで、エージェントの計画の承認に早く入力した番号と Enter のために、次の番号も落ちる問題の修正
- [Terminal UI] 外部エディターのキーを割り当て直しても、質問のダイアログが ctrl+g と表示する問題の修正
- [Terminal UI] `/sandbox` や `/permissions` の削除の確認の上で文字を打つと、選択が動く問題の修正
- [Terminal UI, Skills] `/skills` で Ctrl+C か Ctrl+D を 2 回押すと、Claude Code が終わり変更を捨てる問題の修正（保存してパネルを閉じる）
- [Terminal UI] Esc 2 回で消した下書きを上キーで呼び戻すと、貼り付けたテキストと画像が落ちる問題の修正
- [Terminal UI] Claude の質問への入力した答えを直し、Enter を押さずに次へ進むと前の文が送られる問題の修正
- [Terminal UI] 答えた質問に一覧から戻るとカーソルが最初の選択肢に移り、Enter で答えが置き換わる問題の修正
- [Terminal UI] `/feedback` と `/bug` で、確認の画面でスペースを打つと報告が送られる・Ctrl+O や Ctrl+Z の後に入力した報告を失う問題の修正
- [Terminal UI] plan モードがすでにオンのときに、`/plan <description>` が説明を無視する問題の修正
- [Terminal UI] 画面の描画中のメモリー確保の 1 回の失敗で、セッションが終わる問題の修正
- [Terminal UI] サインインや初回の設定の画面で Ctrl+C か Ctrl+D で終えた後に、シェルのプロンプトが最後の画面に重なって描かれる問題の修正
- [Terminal UI] 初回のテーマの選択で Ctrl+C 2 回が効かない・設定の画面やバックグラウンドのセッションの起動時の質問でターミナルが固まる問題の修正
- [Terminal UI] バックグラウンドのタスクの実行中に、前のターンの「done」の行がすべて「1 shell still running」と表示する問題の修正
- [Terminal UI] 長いバックグラウンドのエージェントとコマンドの結果が、本文にそろわず行頭の記号の下に折り返す問題の修正
- [Terminal UI] `/resume`・`/plugin`・`/permissions`・`/config` の検索が、IME の入力・音声入力・速い入力を無視する問題の修正
- [Terminal UI] `/clear --help` などの組み込みコマンドが、使い方を表示せずに実行される問題の修正（`/help <command>` も追加）
- [Terminal UI] 返答のストリーミングが始まるときに、トランスクリプトの数行が消えたりプロンプトが跳ねたりする問題の修正
- [Terminal UI] ストリーミング中に、長いリストやコードブロックの行がスクロールバックから消え、文字が 1 行ずれる問題の修正
- [Terminal UI] 長いキュー済みのメッセージがストリーミング中の返答を隠し、クラシックのレンダラーではスクロールバックから消す問題の修正
- [Terminal UI] フルスクリーン表示で、上にスクロール中に返答が終わったときや Edit・Write の確認に答えた後に文字が跳ね、ウィンドウのサイズ変更で位置を見失う問題の修正
- [Terminal UI] 長いセッションのフルスクリーン表示で、検索や遠くへのジャンプでトランスクリプトが空になり、速いスクロールの途中で固まる問題の修正
- [Terminal UI] フルスクリーン表示で固定したプロンプトがストリーミング中に古い質問を示し、上端を越えて選択すると返答と一緒にコピーされる問題の修正
- [Terminal UI] 長い会話での `/tui default` の後や、別のウィンドウで `tui` の設定を変えたときに画面が乱れる問題の修正
- [Terminal UI] 権限の確認と Ctrl+O のトランスクリプトで、長い新規ファイルを表示するときに画面が数秒固まる問題の修正
- [Terminal UI] 貼り付けの直後の Shift+Enter・Option+Enter が、改行ではなくプロンプトの送信になる問題の修正
- [Terminal UI] 折り返したプロンプトで、上下キー・End・クリックのカーソルが違う行に移る問題の修正
- [Terminal UI] 行や単語を消した後の取り消し（Ctrl+_）で、直前に打った単語が消える問題の修正
- [Terminal UI] プロンプトに貼り付けたコードや diff のインデントがトランスクリプトで失われ、貼り付けた diff の追加行が削除行として表示される問題の修正
- [Terminal UI] 貼り付けの直後に打つと `[Image #N]` が単語の途中に入り、置き換え文字を消して Ctrl+Y で戻した画像が送られない問題の修正
- [Terminal UI] トランスクリプトで、自分のプロンプトのアスタリスク（`src/**/*.ts`・`2*3*4` など）が消える問題の修正
- [Terminal UI, Platforms] Claude の応答の Windows のパスで、`.claude`・`_build` などのフォルダーの前のバックスラッシュが消える問題の修正
- [Terminal UI] 日本語・中国語・韓国語の返答で、句読点で始まるか終わる太字が `**` のまま表示される問題の修正
- [Terminal UI] 次のプロンプトの提案が、`<signal type="empty" />` のようなタグだけになることがある問題の修正
- [Terminal UI] 展開表示で、長いコマンドの出力が切れた印もなく行の途中で終わる問題の修正（保存したファイルを示すように）
- [Terminal UI] 折りたたんだツールの行が、権限の確認中に「Ran」「Called」と表示され、止めた・拒否した呼び出しで再び「Running…」などと表示される問題の修正
- [Terminal UI] 失敗・ブロック・拒否されたコマンドが、折りたたんだツールの行で成功と同じに見える問題の修正（失敗の件数か、実行しなかったことを表示）
- [Terminal UI] 失敗したターンや権限の確認で拒否したターンの後に「done」の行が出る問題の修正
- [Terminal UI] モデルがツールを使おうとしたときに、`/btw` が通知なしで前置きの文だけを表示する問題の修正
- [Terminal UI] 長い `/btw` の答えが終わったように見え、PgUp・PgDn・Home・End・マウスホイールが効かない問題の修正
- [Terminal UI] フルスクリーン表示のプロンプトの検索で、Ctrl+R をもう一度押しても次の古い一致へ移らない問題の修正
- [Terminal UI] シェルモード（`!`）で、スラッシュの無いファイル名を Tab で補完できず、空白やシェルの記号を含む補完したパスが引用されない問題の修正
- [Terminal UI] 割り当てを変えた `chat:submit` のキーが、スラッシュコマンドや @ のファイルのメニューを開いている間に効かない問題の修正
- [Terminal UI, Checkpoints] 入力中の文字の上で Esc を押し続けると、文字が消えた後に Rewind が開く問題の修正
- [Terminal UI] 2 回目の Esc でプロンプトが消えなくなった後も「Esc again to clear」が表示され続ける問題の修正
- [Terminal UI] 質問のメモに戻ったときや外部エディターで編集した後に、打った文字が違う位置に入る問題の修正
- [Terminal UI] 貼り付けを送ったり消したりした後に、「paste again to expand」のヒントがモードと「esc to interrupt」を隠す問題の修正
- [Terminal UI] フルスクリーン表示で 10,000 文字を超える貼り付けの中ほどが「paste again to expand」で隠れ、その長さを超えて打つとプロンプトが折りたたまれる問題の修正
- [Terminal UI] 既定の設定で、tmux の中（`allow-passthrough` がオン）や SSH 越しの iTerm2 にデスクトップ通知が送られない問題の修正
- [Terminal UI] SSH 越しでターミナルがコピーしていない可能性があるのに、`/copy`・`/export` が「copied to clipboard」と表示する問題の修正
- [Terminal UI] Pro・Max の利用者向けのトランスクリプトの共有の質問が、次のメッセージや `/clear`・`/resume` の後も開いたままになる問題の修正
- [Terminal UI] effort レベルの通知が権限の確認やダイアログのたびに再表示され、コンテキストの警告が出ている間は利用上限の警告などが出ない問題の修正
- [Terminal UI] 設定でフルスクリーン表示が保たれているのに、`/tui default` がクラシックのレンダラーに戻したと表示する問題の修正（切り替えられないときは何が保っているかを表示）
- [Terminal UI] 新しいアカウントの最初のセッションだけが、後のセッションと違うレンダラーを使う問題の修正
- [Terminal UI] tmux 3.7 で、入力とスピナーがペイン全体を描き直す問題の修正
- [Terminal UI] iTerm2 から SSH 越しに使うとき、Option を Meta にしていないと Option+T が思考の切り替えではなく「†」を入力する問題の修正
- [Terminal UI] `/terminal-setup` が Shift+Enter に要る tmux の設定を示さず、1.25 より前の Windows Terminal でも Shift+Enter が使えると案内する問題の修正
- [Terminal UI, Sessions] Program Status Protocol（OSC 7501）のターミナルで、アイドル中のコンパクションの後に完了と表示し、`claude agents`・`claude attach`・`--resume` で開いたバックグラウンドのセッションの状態を出さない問題の修正
- [Terminal UI] Program Status Protocol（OSC 7501）に対応したターミナルが、フォルダーの信頼の確認が開いている間に Claude Code を入力待ちと見なさない問題の修正
- [Terminal UI] ターミナルの進捗バーが答えを待つ間や Ctrl+Z で中断中も作業中と表示し、Ghostty では作業中なのに 15 秒で消える問題の修正
- [Terminal UI] フルスクリーン表示で上にスクロールしている間、権限の確認や質問が待っていることが分からない問題の修正
- [Terminal UI] フルスクリーン表示のツールのグループの見出しが、実行中ではなく終わった・待機中の呼び出しを示す問題の修正
- [Terminal UI] フルスクリーン表示の終わったツールのグループが検索や一覧をシェルコマンドとしても数え、ツールのタイマーが権限の確認や待機の時間も数える問題の修正
- [Terminal UI] フルスクリーン表示で、複数行のシェルコマンドが実行中に画面を埋める問題の修正
- [Terminal UI] `!` のシェルコマンドが最初の 3 秒間に出力を表示しない問題の修正
- [Terminal UI] フルスクリーン表示で折りたたんだ行をクリックして開いても、実行中のコマンドの出力とタイマーが出ない問題の修正
- [Terminal UI] フルスクリーン表示で、返答の続きがまだ下にあるのに最下部へ移るボタンが消える問題の修正
- [Terminal UI] 低いフルスクリーン表示のウィンドウで、上にアンケートや通知が出ている間プロンプトが消える問題の修正
- [Terminal UI] カスタムの status line が、Ctrl+C・`!` のシェルモード・画像の貼り付けの間に消え、画面が跳ねる問題の修正
- [Terminal UI] カスタムの status line が、ターミナルのサイズ変更や `/cd`・`/rename` の後も古い幅・フォルダー・セッション名のままになる問題の修正
- [Terminal UI] カスタムの status line の横に「esc to interrupt」が出ず、Esc がパネルやフッターの項目に向く間に出る問題の修正
- [Terminal UI] フルスクリーン表示を終えた後に、マウスのエスケープコードがシェルに入力される問題の修正
- [Terminal UI] フルスクリーン表示でないとき、Ctrl+Z のメッセージがプロンプトの枠に重なる問題の修正
- [Terminal UI] 返答の終わりにスピナーのヒントが再び出て、画面が跳ねる問題の修正
- [Terminal UI] ツールの呼び出しのストリーミングが終わるときに「Reading 1 file…」の行が一瞬消え、プロンプトが跳ねる問題の修正
- [Terminal UI] `/ide` の「Connect to your IDE automatically?」の質問を Esc で抜けられず、Ctrl+C を 2 回押すと Claude Code が終わる問題の修正
- [Terminal UI] 初回のターミナルの設定が、変えた内容や設定できなかった内容を何も示さない問題の修正
- [Terminal UI] `/status` がインストールの警告を 2 回表示する問題の修正
- [Terminal UI] ブランチを切り替えた後も、フッターの PR のバッジが前のブランチのプルリクエストを示す問題の修正
- [Terminal UI, Tools] 先に fetch・pull するコマンドで「Pushed to」の要約が fetch したブランチを示し、`gh` が拒否して終了コードが隠れたときに「Merged PR」「Closed PR」と表示する問題の修正
- [Terminal UI] Claude Code が認識しないリンク対応のターミナルで複数行に折り返した URL をクリックできず、Rex のターミナルでラベル付きのリンクが効かない問題の修正
- [Terminal UI] フルスクリーン表示の Ctrl+O のトランスクリプトが、ページを上げるキーの Ctrl+B をバックグラウンドへの移動として案内し、作業中の印も出さない問題の修正
- [Terminal UI] 低いフルスクリーン表示のウィンドウで、Ctrl+R の検索・モデルの選択・計画の承認・質問のプレビュー・バックグラウンドのシェルの出力・`/plugin` のインストールの選択肢が切れる問題の修正
- [Terminal UI] 幅の狭いターミナルで、`/context` のグリッド・API のエラー（「Credit balance too low」など）・応答待ちと再試行の通知・「esc to interrupt」「Interrupted」が切れたり乱れたりする問題の修正
- [Terminal UI] 計画やサブエージェントのプロンプトの幅の広い表が崩れ、長いセルの横の短い単語を途中で切り、ラベルと値の一覧として描くと余計な単語や空行が出る問題の修正
- [Terminal UI] 一部のテーマとターミナルで、コードのキーワード・diff の追加行・遅い返答のスピナー・「thinking」が読みにくい問題の修正
- [Terminal UI] 肌の色を指定した絵文字や結合した絵文字、ピースサインや人差し指などの記号、ヒンディー語・タミル語などのインド系の母音記号を広く描くターミナルで、その後の文字がずれる問題の修正
- [Terminal UI] GNU screen で、結合した絵文字が行をずらす問題の修正
- [Terminal UI] コマンドとツールの出力で、JSON の一覧の最後の要素と右寄せの数値のインデントが失われる問題の修正
- [Terminal UI] 長い 1 行のメッセージで、隠れた量ではなく「(0 lines hidden)」と表示する問題の修正
- [Terminal UI] `?` のショートカットの一覧が、幅の狭いターミナルで列がくっつき、低いフルスクリーン表示のウィンドウで下が切れる問題の修正
- 【IDE 連携】[Terminal UI] 接続したターミナルのセッションでプロンプトのたびに、VS Code がターミナルを開いてフォーカスする問題の修正
- 【Linux】[Terminal UI] Ctrl+Z で Claude Code を中断している間、`xclip` か `wl-copy` があるとほかのアプリへの貼り付けが固まる問題の修正
- 【Linux】[Terminal UI] Ctrl+V でクリップボードの画像を取り損ねる・古い画像を貼る・固まる問題の修正
- 【macOS】[Terminal UI] macOS 27 の Terminal.app で、`/terminal-setup` が「Use Option as Meta key」をオンにし、ヒントが Shift+Enter ではなく Option+Enter を勧める問題の修正
- 【macOS・Linux】[Terminal UI] スクリーンリーダーのモードで、ルールの一覧がターミナルより高いとき、`/permissions` の検索を閉じた後にヒントの文字が残る問題の修正
- 【VS Code 統合ターミナル】[Terminal UI, Settings] `/terminal-setup` がブロックコメントのある VS Code の設定・キーバインドのファイルを壊し、閉じていない文字列のある keybindings.json で Shift+Enter の割り当てを失っても成功と表示する問題の修正
- [CLI] ログのファイルが無いとき、git リポジトリの中で `claude daemon logs` が終わらない問題の修正
- [CLI] パイプでほかのプログラムに渡すと `claude --help` の出力が途中で切れる問題の修正
- [CLI] 既存の workflow ファイルの更新を頼むと、`/install-github-app` がコードレビューの workflow を追加する問題の修正
- [CLI] 標準出力をリダイレクトしたときに `claude purge` の確認が見えず、見えない Enter 1 回でプロジェクトのデータを消しうる問題の修正（確認をターミナルに表示）
- [CLI] `--add-dir`・`--allowedTools` などの一覧を取るオプションの後に書いたプロンプトが、何も言わずに捨てられる問題の修正
- [CLI, MCP] `claude mcp add-json` がほとんどの誤りに「Invalid configuration: : Invalid input」とだけ答える問題の修正（直す所を表示）
- [CLI] 遅い worktree の準備中に、`claude --worktree` が何も表示しない問題の修正
- [CLI] `claude --help` をページャーに渡したとき（`claude --help | less` など）、矢印キーと `q` が効かない問題の修正
- [CLI] `claude logs` がターミナルの既存の表示に重ねて描き、混ざる問題の修正
- [Scheduled tasks] 組織を名指ししない、飛ばした scheduled tasks の通知の修正（実行中のセッションの `/resume` ではタスクが動かないため、`--resume` で起動するよう示す）
- [Scheduled tasks] scheduled tasks のファイルを読めないときに、タスクを保存するとプロジェクトのほかの保存済みのタスクが消える問題の修正（サードパーティーのプロバイダーや、テレメトリー・機能フラグがオフの環境）
- [Scheduled tasks] プロジェクトの scheduled tasks のファイルで誤記のあるタスクが、次の保存で削除される問題の修正
- [Scheduled tasks, Terminal UI] 入力中の文字の上の Esc で、待機中の `/loop` が取り消される問題の修正
- [Code review] シェルが別のリポジトリに移った後、`/ultrareview` が失敗するか違うコードをレビューする問題の修正（止まって両方のフォルダーを示す）
- [Code review] `/code-review <pr number>` が知らせずにチェックアウト中のブランチをレビューすることがある問題の修正（`gh pr diff` でプルリクエストを読み、読めなければそう伝える）
- [Code review] `/code-review` が存在しない `~/.claude/CLAUDE.md` を探すために権限の確認で止まる問題の修正
- [Code review] `/code-review` の結果のカードが、medium で実行したレビューを「high」と表示することが多い問題の修正
- [Artifacts] HTML のアーティファクトの Mermaid の図で、改行とクラスのステレオタイプが欠ける問題の修正
- [Artifacts] 共有フォルダーのアーティファクトを読んだ後や、別の組織のフォルダーに公開した後に Claude がアーティファクトを非公開と言う問題と、フォルダーの人も開けるのに指名した人だけが開けると言う問題の修正
- [Artifacts] 同期やリモートのフォルダーがファイルのタイムスタンプだけを変えたときに、アーティファクトの公開が「the source file changed between approval and publish」で失敗する問題の修正
- [Artifacts] 続きの取得に失敗すると `/artifacts` が一覧の一部や「No artifacts yet」を表示する問題の修正（再試行し、読めなければ警告）
- [Artifacts] デッキやデザインを始めるときに、存在しないデザインシステムのトークンのファイルを Claude が読もうとする問題の修正
- [Artifacts] アーティファクトの公開が、バックグラウンドのセッションの一時フォルダーのファイルを拒否する問題の修正
- [Artifacts] 公開したばかりのアーティファクトを、フォルダーへのアクセスを持つ人が開けるのに Claude が非公開と言う問題の修正
- [Artifacts, Terminal UI] Claude がアーティファクトを公開・更新した後に、ターミナルがリンクを表示しない問題の修正
- [Computer use] 短い接続の問題の後、Chrome が開いてサインイン済みでも Claude in Chrome が「not connected」のままになる問題の修正
- [Computer use] ブラウザーの一覧から Ctrl+C を 2 回押しても `/chrome` が閉じない問題の修正
- [Remote Control] スマートフォンや Web からの Stop で終わったバックグラウンドのエージェントについての注記が、ターミナルで自分が入力したかのように出る問題の修正
- [Remote Control] 会話の途中で Remote Control をオンにした後、モバイルアプリで Diff と pull request のボタンが隠れるか、止まったセッションが動作中に見える問題の修正
- [Remote Control] IDE や SDK が動かすセッションの Remote Control が、コンパクションや `/clear` の後も以前の会話のメモリーを使い続ける問題の修正
- [Remote Control, Models] Remote Control で、再起動の後にセッションが最初の effort レベルに戻り、アプリは選んだレベルを表示し続ける問題の修正（Ultracode で始まるセッションは未対応）
- [Remote Control, Diffs] Remote Control の diff で、ブランチで名前を変えた後に編集したファイルが 2 回並ぶ問題の修正
- [Remote Control] Remote Control が同じ切断のメッセージを繰り返し、再接続できないセッションの再試行を勧める問題の修正
- [Remote Control, Workflows] IDE の拡張やほかの SDK のアプリが動かすセッションを、workflow の最後の進捗から 1 時間以上後に開くと、Remote Control に実行中の workflow のエージェントが出ない問題の修正
- [Remote Control] worktree モードの Remote Control のサーバーを止めると、実行中のセッションの git が無視するファイル（`.env` など）が削除される問題の修正
- [Remote Control] Remote Control で、サーバーが一時的に使えないときに返答の途中で切れる問題の修正
- [Remote Control] `/remote-control` の QR コードが、80×24 などの低いターミナルで切れる問題の修正
- [Remote Control, Subagents] Remote Control で、バックグラウンドのサブエージェントの実行中にターミナルのセッションがスマートフォンで待機中と表示される問題の修正（スマートフォンや Web の Stop でターンとともに止まる）
- [Remote Control] ターミナルでしか答えられない確認を待つセッションを Remote Control が実行中と表示する・ツールの実行中にオンにすると待機中と表示する問題の修正
- [Remote Control, Sessions] 再起動中に Stop を押したリモートのセッションで、再起動の後に返答がもう一度実行される問題の修正
- 【Linux】[Remote Control, Web] 機能フラグが読み込まれていない Remote Control とクラウドのセッションで、送り直したファイルが Claude の変更したコピーを上書きする問題の修正（コピーを `.kept-` フォルダーへ移すか、新しいファイルを保存しない）
- 🧩 [Remote Control, Hooks] `claude remote-control` のセッションで、`/rename` と `UserPromptSubmit` hook の付けたタイトルが claude.ai とモバイルに出ない問題の修正
- [Web, Network] クラウドのセッションで、リクエストの失敗の後に Claude へネットワークのプロキシの確認を指示し、auto モードがそれをブロックする問題の修正
- [Web] クラウドのセッションの再起動中にバックグラウンドのタスクが止まったことが、Claude に伝わらない問題の修正
- [Web, Sessions] 再開したクラウドのセッションで、遅れて保存されたメッセージがあると、コンパクションの要約や最近のメッセージが失われることがある問題の修正
- [Web, Checkpoints] rewind の後に `/clear` したクラウドのセッションが、消した会話を再開する問題の修正
- [Web, Sessions] モデルのストリームの切断を再試行した後に runner やワーカーが失われると、リモートのセッションでそのターンのツール呼び出しと結果が失われる問題の修正
- [Web, Sessions] クラウドのセッションは返信できないと Claude に伝えていた問題の修正（返信が来る時と、ほかに結果を得る方法を伝える）
- [Web, Network] プログラムがセッションのネットワークのプロキシへの接続を数千個開いたままにすると、クラウドのセッションが壊れる問題の修正
- [Web] クラウドのセッションを止める間、Esc の後も `/autofix-pr` がキーボードを占有する問題の修正（すぐ閉じ、止められなければ後でリンク付きで報告）
- [Web, Sessions] クラウドと self-hosted runner のセッションで、Stop が遅い MCP サーバーの接続を待ってから効くことがある問題の修正
- [Web] クラウドのセッションを止められなかったときに、`/autofix-pr` が実行を取り消したと報告する問題の修正（セッションへのリンクを表示）
- 🧩 [Web, Hooks] Claude の作業中に送ったメッセージを `UserPromptSubmit` の hook が止めても、クラウドのセッションがエラーを出さない問題の修正
- 🛡️🏛️ [Web, Self-hosted runner] クラウドと self-hosted runner のセッションで、再起動の後に届いた承認のために、Stop の後も許可したコマンドが動き続ける問題の修正
- 🏛️ [Web, Sessions] 機能フラグの読み込まれていないクラウドと self-hosted runner のセッションを後で再開すると、`/clear` の後に作ったタスクが失われ、消したタスクが戻る問題の修正
- 🔌 【Bedrock Mantle】[Providers, Models] モデルを選ばずに始めたターミナルのセッションが、固定した Opus のモデルを無視し、フォールバックを知らせた後も使えない既定のモデルを呼ぶ問題の修正
- 【Linux】[Platforms] 起動時の再起動の途中で（Claude apps gateway への初回のサインインや Code Mode をオンにした後など）シェルに戻ることがある問題の修正
- 【Linux】[Platforms] プロセスが自分にシグナルを送るのを OS のセキュリティポリシーが止める環境で、中断したセッションの再開時や終了時に誤ったクラッシュ報告と終了コードが出る問題の修正
- [Checkpoints] キューの 2 つのプロンプトや重ねた skill が続けて実行されたとき、`/rewind` がファイルの古い内容を戻すことがある問題の修正
- [Checkpoints] 一部のファイルを戻せなかったときに `/rewind` が何も言わずに閉じる問題の修正
- [Checkpoints] 遅いバックアップのコピー中に `/branch` を 2 回実行した後、`/rewind` が一部のファイルしか戻さない問題の修正
- [Checkpoints] 戻せないファイルをシェルのコマンドが変えたときに、`/rewind` が「No code changes」と表示する問題の修正（追跡できなかったターンは「Code changes unknown」）
- [Checkpoints, Terminal UI] `/rewind` の操作と表示の修正（Esc で要約を取り消し、フルスクリーン表示で過去のプロンプトを複数表示し、長いプロンプトでも後のファイルの変更を失う警告を表示）
- [Tools] 一部のページで WebFetch がセッションを数分固める問題と、空の結果を返す問題の修正
- [Tools, Sessions] `ExitWorktree` と worktree の終了のダイアログが、別の Claude Code のセッションが作業中の worktree を削除する問題の修正
- [Tools] 遅いか止まった言語サーバーを待つ LSP ツールの呼び出しを、Esc で終えられない問題の修正
- [Tools] 言語サーバーの起動中に複数の呼び出しや編集が届くと、LSP ツールの呼び出しと診断が失敗する問題の修正
- [Tools] multiline モードなしで改行を含むパターンのとき、Grep が一致なしと報告する問題の修正（拒否したパターンを報告する）
- [Tools] バイトオーダーマーク付きで保存した Jupyter のノートブックを、Read と NotebookEdit のツールが不正な JSON と報告する問題の修正
- [Tools] 動作中の Monitor が、終わるまで以前の会話をメモリーに持ち続ける問題の修正
- [Tools] ページ範囲を指定した `Read` で、スキャンした見開きの両側が各ページに出る問題の修正
- [Tools] バックグラウンドのシェルコマンドが、終わるまで以前の会話のメモリーを使い続ける問題の修正
- [Tools] Opus 4.8 と Opus 5 で、Claude が最初の試みでファイルを送れないことがある問題の修正
- [Tools] 改行で終わるファイルで、Read と @ メンションの行数が 1 行多く出る問題の修正
- [Tools] zsh の Bash コマンドが `=` で始まる語（`echo ====`・`[ a == b ]` など）で「not found」のエラーで止まる問題の修正（`=cmd` はコマンドのパスに展開しなくなった）
- [Tools, SDK] SDK のホストの Send now で、止めた Web 検索が結果なしだったと Claude に伝える問題の修正
- [Tools] メモリーがほぼ尽きたときに、秘密情報を伏せる処理でクラッシュする問題の修正
- [Tools] 非常に大きなファイルへの書き込みを拒否した後に、プロンプトが固まる問題の修正（短いプレビューを表示）
- [Tools] コンパクションの後、すでに全体を読んだプロジェクトの外の変わっていないファイルで、Edit が「File has not been read yet」と拒否する問題の修正
- [Tools] `head_limit` と `offset` でページを送ると Grep の結果が重複・欠落する問題の修正（ファイルのパスの順に並べる）
- [Tools] 不明な種類の出力を含む Jupyter notebook で Read が失敗する問題の修正
- [Tools] NotebookEdit が notebook のファイルの最後の改行を取り除く問題の修正
- [Tools] 10 MB 以上の大きすぎるファイルで、Read ツールが実際の大きさではなく 512KB と報告する問題の修正
- [Tools, Diffs] Bash ツールの変更したファイルの diff が、バイナリ・大きすぎる・多すぎるファイルの名前を示さない問題の修正
- [Tools, Terminal UI] ファイルを消す・上書きする Bash コマンド（`find -delete`・`cat a > b`・`sort -o`）が、トランスクリプトで検索や読み取りとしてまとめて表示される問題の修正
- [Tools] 同じまとまりで読んだ別の PDF を API が拒否した後に、正しい PDF まで会話から落ちる問題の修正
- [Tools] Bash ツールの `grep` が、一部のテキストファイルを黙って読み飛ばす問題の修正
- [Tools] とても長い Bash・PowerShell のコマンドでセッションが数秒固まる問題の修正
- [Tools] Web Search の要求の再試行中に何も表示されない問題の修正
- [Tools] ノートブックの編集でセルの種類を省いたときやセルを消したときにツールの行が出ず、先頭にセルを挿入すると `@undefined` と表示する問題の修正
- 【Linux】[Tools, Diffs] 大きな無視対象のフォルダー（`node_modules` など）のある遅いリポジトリで、Bash コマンドが数秒待ち、以後ファイルの diff が出ない問題の修正
- 【Windows】[Tools, Platforms] Git Bash の起動に 10〜60 秒かかった後、セッションの残りで Bash コマンドが遅くなる問題の修正
- 🧩 [Tools, Hooks] Claude の設定ファイルにある一部の正しい hook のコマンドを、Edit が拒否する問題の修正
- 🛡️ [Tools, Context] コンパクションの返答に閉じていないタグが数千あるときと、非常に長い URL の WebFetch で固まる問題の修正（WebFetch は 2,000 文字を超える URL を権限の確認の前に拒否）
- [Auth] 保留中のアカウントで `/install-github-app` と `/design-login` が、保留の通知と異議申し立てのリンクではなく一般の失敗を表示する問題の修正
- [Auth] `/install-github-app` で打ち間違えたコードを Esc 2 回で消すと、サインインが終わる問題の修正
- [Auth] ブラウザーのサインインが Console の組織ではなく Claude のプランを使ったときに、`/login` の「Sign in with your Console account」がサブスクリプションのログインを置き換える問題の修正
- [Auth] 承認した `ANTHROPIC_API_KEY` が使われたままなのに、`/login` が「Login successful」で終わる問題の修正（リクエストがキーを使い続けると表示）
- [Auth] `/config` で API キーをオンにした後も「Not logged in」が残る問題の修正（「Not logged in」・`/login`・`/status` が使われていない `ANTHROPIC_API_KEY` を示す）
- [Auth] `claude auth login` が貼り付けたサインインのコードを表示せず、Enter の前に誤りを確かめられない問題の修正
- [Auth] 貼り付けたコードを送った後に、`/login` と `claude setup-token` が何も表示しない問題の修正（「Finishing sign-in…」を表示）
- [Auth, Terminal UI] 初回のサインインがブラウザーか貼り付けのコードを待つ間に、Esc が効かない問題の修正（1 つ前の画面に戻る）
- [Auth, Terminal UI] フルスクリーン表示で `/logout` が、ログアウトしたことの表示を残さずに終わる問題の修正
- 【Bedrock】[Auth] `/login` の Bedrock のアクセスキーの手順で、Esc で戻らずに `/login` が閉じる問題の修正
- 【macOS】[Auth] キーチェーンを読めても保存できないときに、サインアウトが繰り返される問題の修正（そのセッションは期限で止まって理由を示し、ほかのセッションはサインインのまま）
- 【macOS】[Auth] macOS のサンドボックスの中で、`claude doctor` が役に立たないキーチェーンのロック解除を勧める問題の修正
- 🛡️ [Auth] フォルダーのタイムスタンプを受け付けないドライブに Console のプロファイルの資格情報だけがあるときに、`claude auth logout` が資格情報を残す・トークンの更新に失敗する問題の修正
- [Usage] `/stats` が新しい活動を手元のタイムゾーンではなく UTC の日で数える問題の修正
- [Usage] `/usage-credits` がブラウザを開いた後に Pro・Max の利用者に再ログインを求め、ブラウザが開かないときにリンクが 8 秒で消える問題の修正
- [Usage, Models] `/usage` が使い切った・月の上限に達した usage credits をオフと表示し、`/model` がその上限でモデルを使えないことを Pro・Max の利用者に伝えない問題の修正
- [Usage] spend limit のメニューが使った額を月の上限として表示し、狭いウィンドウで行が崩れる問題の修正
- [Usage] Team・Enterprise のプランで、サーバーがアップロードを拒否したのに `/team-onboarding` がガイドを共有したと報告する問題の修正
- [Usage] `/passes` がサーバーのエラーの後に違うパスの数を表示し、ゲストパスが残っていないのに共有で usage credits を勧める問題の修正
- [Usage] 返答の途中で usage credits が尽きたときのエラーが、レート制限と表示される問題の修正
- [Usage, Plugins] 1M コンテキストのモデルで `/usage` の plugin の合計が 2,000 トークンで止まる問題と、モデルを選んでいないときに `/usage`・`/plugin` のトークンの見積もりが低い問題の修正
- [Usage] サーバーが拒否したのに、支出の上限のメニューが上限を変えたと報告する問題の修正
- [Usage] 開いた直後に Backspace と Enter を押すと、spend limit のメニューが確認なしで月の上限を外す問題の修正
- [Usage, Terminal UI] 入力中に利用上限のメニューが開き、下書きを消す問題の修正
- [Usage, Sessions] usage credits で課金された返答の後に、自動のセッションの要約が送られる問題の修正（`/recap` は従来どおり使える）
- [Usage] 要求が拒否されたのに `/usage-credits` が「Request sent to your admin」と表示する問題の修正（自分で請求の権限を持つ人には利用設定のページを案内）
- [Usage] 利用上限がリセットされた後も、古い利用上限のメッセージの下にアップグレードの案内が出る問題の修正
- [Usage, Terminal UI] ライトと ANSI のテーマで、`/usage` のバーの未使用の部分が埋まって見える問題の修正
- [Network, Models] `max_tokens` がモデルの上限を超えたときにエラーになる問題の修正（Anthropic API が報告する上限でリクエストを再試行）
- [Network, Terminal UI] 応答の途中のサーバーエラーで再試行する間、書きかけの返答がスピナーなしで止まって見える問題の修正
- [Network, Terminal UI] API の再試行の通知が次の試行中も「Retrying in 0s」のまま残り、返答が止まったときや Reduce motion がオンのときにカウントダウンが止まる問題の修正
- 【Linux】[Network] 2 分以上のスリープの後の最初のプロンプトが、切れた接続で 3 分待つ問題の修正
- [Diffs] IDE の diff で受け入れたファイルが最後の改行なしで保存され、VS Code で diff を保存して受け入れると BOM を失う問題の修正
- [Diffs, Remote Control] コマンドが別のリポジトリに移った後、`/diff`・Remote Control のセッションの Changes ペイン・編集の横の diff が、コミット済みの作業を含めない問題の修正
- [Diffs, Terminal UI] テーマとターミナルの背景が違うとき、diff やファイルのプレビューのコードが見えない問題の修正
- [Diffs] diff が「No newline at end of file」をコードの行として番号を振り、その後の行番号がずれる問題の修正
- 【IDE 連携】[Diffs] 新しいウィンドウに移した提案の diff で、Accept と Reject のボタンが効かない問題の修正
- 【IDE 連携】[Diffs] Accept・Reject Proposed Changes がチャット・ターミナルのタブ・ほかのファイルにも出る問題の修正（提案の diff にだけ出る）
- 【IDE 連携】[Diffs] ターミナルの Claude Code のセッションが切断された後も、提案された編集の diff のタブが開いたままで、Accept ボタンが何もしない問題の修正
- 【IDE 連携】[Diffs] ターミナルのセッションの diff に入力した後に Claude が同じファイルを再び編集すると、前の提案の編集が表示される問題の修正

</details>

<details><summary>bug fix・VS Code（49 件）</summary>

- 【VS Code 拡張】[Permissions, Chat UI] Bash・Edit・Write などの組み込みのツールの権限の確認に、安全の確認が尋ねる理由が出ない問題の修正
- 【VS Code 拡張】[Permissions, Hooks] PreToolUse の hook が確認を求めたときの理由を、権限の確認に表示しない問題の修正
- 【VS Code 拡張】[Sandbox, Chat UI] サンドボックスがオフのとき、Sandbox のダイアログがホームディレクトリとプロジェクトの `.git` フォルダーに空のファイルやフォルダーを作る問題の修正
- 【VS Code 拡張】[Sessions] パネルで分岐した会話が、ウィンドウの再読み込みの後に答えの無い古いプロンプトを勝手に再実行する問題の修正
- 【VS Code 拡張】[Sessions, Scheduled tasks] 分岐した会話が、元の会話の `/loop` の予定をもう一度実行する問題の修正
- 【VS Code 拡張】[Context] 新たに信頼したフォルダーの CLAUDE.md と設定なしでセッションが動き続けることを、/clear が示さない問題の修正
- 【VS Code 拡張】[Context, Chat UI] メモリーのフォルダーにシンボリックリンクのループがあると Memory のダイアログに保存したメモリーが出ないかメモリー使用量が増え続け、名前付きパイプがあると固まる問題の修正
- 【VS Code 拡張】[Artifacts, Chat UI] Claude がアーティファクトを公開した後、パネルに「Open artifact」のリンクが出ない問題の修正
- 【VS Code 拡張】[Remote Control] Remote Control をオンにした後、待機中のセッションが実行中と表示される問題の修正
- 【VS Code 拡張】[Voice, Chat UI] 音声入力のエラーが細い列に折り返し、質問のカードが待っている間もスピナーが回り、失敗した UTF-16 のコマンドの出力で各文字の後に NUL の記号が出る問題の修正
- 【VS Code 拡張】[Checkpoints, Chat UI] 分岐した会話の「Rewind code to here」が 1 ターン多く戻し、そのターンで作ったファイルを消すことがある問題の修正
- 【VS Code 拡張・macOS・Linux】[Tools] パスに `#`・`?`・`%20` を含むファイル（`C#` のフォルダーなど）で、保存していない変更と新しい問題を見落とす問題の修正
- 【VS Code 拡張】[Auth] 保留中のアカウントでサインインしたとき、保留の通知と異議申し立てのリンクではなく一般の失敗を表示する問題の修正
- 【VS Code 拡張】[Auth] サインインのサーバーが拡張のトークンの更新に 10〜30 秒かかると、すべてのウィンドウとターミナルで Claude Code からサインアウトされる問題の修正
- 【VS Code 拡張】[Auth, Chat UI] 一部のネットワークで、保存したサインインが失われる問題の修正
- 【VS Code 拡張】[Auth, Chat UI] 確認コード・Web のアドレス・別のサインインのコードを貼り付けるとサインインが終わる問題の修正（貼るべきものを案内）
- 【VS Code 拡張】[Auth, Chat UI] API キーなしで Console にサインインしているとき、パネルやウィンドウを開くたびにサインインの画面が一瞬出る問題の修正
- 【VS Code 拡張】[Usage, Chat UI] 上限のバナーが usage credits を使っていることを示さず、セッションのアンケートがバナーと usage credits のカードを覆う問題の修正
- 【VS Code 拡張】[Usage, Chat UI] セッション中にサインインし直した後、Team・Enterprise のメンバーの利用上限のバナーの「Request more」ボタンが何も送らずに押すたびに戻る問題の修正
- 【VS Code 拡張】[Chat UI] コードブロックのコピーで末尾に改行が付き、貼り付けるとコマンドが実行される問題の修正
- 【VS Code 拡張】[Chat UI, Checkpoints] `/rewind` で Enter を押し続けるとファイルが戻り、Remove・Delete のダブルクリックでメモリー・MCP サーバー・plugin marketplace が確認なしで消える問題の修正
- 【VS Code 拡張】[Chat UI] 質問のカードで Enter がフォーカスした選択肢ではなく前の答えを送る問題と、「Other」の答えの後に矢印キーが効かない問題の修正
- 【VS Code 拡張】[Chat UI] Enter を押し続けると、書きかけのメッセージが送られるか、入力したスラッシュコマンドが実行される問題の修正
- 【VS Code 拡張】[Chat UI] 起動の遅い Claude のタブが、入力を続けていたファイルからキーボードを奪う問題の修正
- 【VS Code 拡張】[Chat UI] 行全体の選択が、選択のチップ・@ での指定・Claude に伝える内容で 1 行多く数えられ、ファイルのリンクが範囲の最後の行を落とす問題の修正
- 【VS Code 拡張】[Chat UI] テキストの選択を端の外までドラッグすると、ダイアログが閉じて入力が失われる問題の修正
- 【VS Code 拡張】[Chat UI] advisor の呼び出しが「Unsupported content type」と表示される問題の修正
- 【VS Code 拡張】[Chat UI, Sessions] サイドバーのチャットのセッションの状態が、セッションの一覧に出ない問題の修正
- 【VS Code 拡張】[Chat UI] 語の素早いダブルクリックの後、計画のプレビューの Add Comment ボタンが消える問題の修正
- 【VS Code 拡張】[Chat UI] Edit Notebook Cell の行で長い行が切れる問題、狭いパネルで権限ルールが詰まる問題、質問カードの印が見えにくい問題、信頼の確認を断った後にメニューがチャットを動かす問題の修正
- 【VS Code 拡張】[Chat UI] 入力メソッド（IME）の変換中のキーで、権限の確認のフォーカスが動く・確認を断る・メニューの行が実行される・ダイアログが閉じる問題の修正
- 【VS Code 拡張】[Chat UI] 書きかけの計画のコメントが失われたり別の箇所に動いたりし、入力メソッドの Enter がコメントの送信・セッション名の変更の終了・@ メンションのファイルの選択をしてしまう問題の修正
- 【VS Code 拡張】[Chat UI] 「Account & Usage」のダイアログを開いている間に届いた権限の確認を、閉じるまでスクリーンリーダーが読み上げない問題の修正
- 【VS Code 拡張】[Chat UI] パネルの端で切れた短いツールの入出力の残りを読めない問題と、ドラッグでの選択でエディターのタブが開く問題の修正（切れた入出力はタブで開く）
- 【VS Code 拡張】[Chat UI] 入力メソッド（IME）で変換中のメッセージ欄で、上キーが以前のメッセージを入れてしまう問題の修正
- 【VS Code 拡張】[Chat UI] VS Code 1.103〜1.139 や浮いたチャットのウィンドウで、エクスプローラーのフォルダーをチャットにドロップしても何も入らず、ドロップの強調が消えて誤った「Hold Shift」のヒントが出る問題の修正
- 【VS Code 拡張】[Chat UI] 権限の確認のボタンが有効になるとき、スクロールしていた詳細からキーボードのフォーカスが移る問題の修正
- 【VS Code 拡張】[Chat UI] `claudeCode.lockEditorGroups` がオフのとき、Claude のタブのファイルのリンクが別のエディターグループで開く問題の修正
- 【VS Code 拡張】[Chat UI] 1 つのチルダで書いた範囲（`3~5 … 7~10`）のチルダが消え、間の文字に取り消し線が付く問題の修正（取り消し線は `~~text~~` だけ）
- 【VS Code 拡張】[Chat UI, Permissions] パネルが低いときや、コマンド・URL・説明が長いときに、権限の確認の No ボタン・返答の欄・タイトルが切れる問題の修正
- 【VS Code 拡張】[Chat UI, Tools] 失敗・ブロックしたツール呼び出しの理由が出ない・途中で切れる問題と、Glob と Grep がエラーを結果として数える問題の修正
- 【VS Code 拡張】[Chat UI] 権限の確認のタイトルで、長いツール名とファイル名が切れる問題の修正
- 【VS Code 拡張】[Chat UI] フィードバックや「Build a custom style」のダイアログ、@ のメニュー、モデル・モード・「+」のメニューなどを Escape で閉じると、Claude の返答も止まる問題の修正
- 【VS Code 拡張】[Chat UI] 実行中のコマンドのライブ出力が、読み取りの失敗 1 回で止まる問題の修正
- 【VS Code 拡張】[Chat UI] `claude` を起動できなかったとき「Open in Terminal」がシェルのエラーだけを表示する問題の修正（bash・zsh・fish・Git Bash では理由とインストールの案内を表示）
- 【VS Code 拡張】[Chat UI] チャットのパネルにフォーカスが無いとき、プロンプトの提案が「attach selected text」のヒントを隠す問題の修正
- 【VS Code 拡張】[Chat UI] ハイコントラストのテーマでボタンの枠が見えず、Light High Contrast ではサインインの画面のようこそ画像が暗い問題の修正
- 【VS Code 拡張・macOS】[Chat UI] 名前の変更の欄とダイアログで Cmd+A・C・V・X・Z が効かない問題の修正
- 【VS Code 拡張・macOS】[Chat UI] メッセージの入力欄で Ctrl+F と Ctrl+P がキャレットを動かさない問題の修正

</details>

### 🧩 チームでの Claude Code 活用推進に関する観点

#### 追加

- [Plugins, CLI] `claude plugin install --json` の結果に新しいフィールド `commandPrinted`（plugin のインストールコマンドが stderr に書いたとき true）と `commandFailed`（エラーで終わった・強制終了された・タイムアウトしたとき）が加わる。
- [MCP] `/mcp` のサーバーのページに「Server message」の行が加わる。接続を拒否したリモートの HTTP の MCP サーバーの JSON-RPC のエラーメッセージを表示
- [Mods] mod の `Box` に `overflowX="scroll"`、`Text` に `maxLines` と `wrap="clip"` が加わる。
- 🏛️ [Self-hosted runner, Plugins] self-hosted runner で、Anthropic が管理する git が plugin 自身のリポジトリを拒否したときに、plugin の名前と取るべき対応を示す通知を新たに表示
- 🏛️ [Plugins, Enterprise] `/status` に「Marketplace auto-update」の行が加わる。自動更新されない managed の marketplace の名前と理由を表示
- 🏛️ [Mods, Enterprise] Claude Code を組み込むアプリが、policy plugin の `allowManagedModsOnly` を有効にできる機能が加わる。管理者の managed settings が引き続き優先する。
- → 「セキュリティの観点」の「`mcp_tool` hook に、command と HTTP の hook と同じ `"onFailure": "block"` が加わる。hook の呼び出しが失敗したときに操作をブロックする。」
- → 「セキュリティの観点」の「新しい環境変数 `CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME` が加わる。hook が保留したツール呼び出しを、`claude -p --resume` と `--continue` で実行しないようにホストが止められる。」

#### 仕様変更

- [Skills, Models] `model` を設定した skill（`context: fork` のものを除く）を Claude が実行しても、サブエージェント・fork・コンパクション・`/recap` はセッションのモデルのままになるように変わる。
- [Hooks, Models] prompt hook の `model` フィールドで、`haiku`・`sonnet` などのモデルの別名を使えるように変わる。
- [Hooks] Stop と SubagentStop の hook が受け取る `background_tasks` で、Monitor のスクリプトを `shell` ではなく `monitor` として示すように変わる。
- [MCP, CLI] `.mcp.json` が `mcpServers` のキー無しで最上位にサーバーを並べているとき、`claude mcp add --scope project` がファイルを上書きせずに止まるように変わる。
- [CLI] 非対話（`-p`）モードで、最初の要求の前に実行する git コマンドを減らすように変わる。
- [Hooks] HTTP hook の `headers` 設定の `Content-Length` と `Transfer-Encoding` を無視し、リクエストの長さを本文から決めるように変わる。
- [CLI, SDK] `--await-initialize` を `--bg` か `--worktree --tmux` と組み合わせると、initialize のリクエストの項目なしで始めずに拒否するように変わる。
- → 「セキュリティの観点」の「PermissionRequest hook がサンドボックスの対象外のコマンドに書き換えたシェルのコマンドは、サンドボックスの外で実行するように変わる。」
- → 「セキュリティの観点」の「`claude plugin eval` が、plugin の権限の hook より自分の拒否ルールを優先し、hook が通した呼び出しに印を付けるように変わる。」
- → 「セキュリティの観点」の「MCP サーバーのログが、elicitation の要求と hook の答えの全文ではなく、モード・アクション・フィールド名だけを記録するように変わる。」
- → 「セキュリティの観点」の「Anthropic がホストするクラウドのセッションが、リポジトリのフラグと plugin の配布の設定をより多く無視するように変わる。リポジトリの `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` は、最大でも `DISABLE_TELEMETRY` と同じ働きになる。」
- → 「セキュリティの観点」の「hook の `"decision": "block"` がより多くの場合に効くように変わる。常にこれを出力する hook は、呼び出しを止め始めることがある。」
- → 「セキュリティの観点」の「`claude mcp serve` が `sandbox.excludedCommands` を無視するように変わる。」
- → 「セキュリティの観点」の「各アーティファクトの承認を求める組織での承認」

#### 細かな改善と bug fix

<details><summary>細かな改善（3 件）</summary>

- [Hooks] PreToolUse hook が終了コード 127 で終わったときに、確認が動いていないかもしれないと知らせるエラーを表示
- 🛡️ [Hooks] 複数の hook が答えたときに、PreToolUse hook の `updatedInput` を保つ場面を拡大（書き換えがより多くの場合に効く）（再掲）
- 🏛️ [Plugins, Enterprise] `claude -p` と SDK のセッションで、managed settings の plugin（独自の git リポジトリや git の marketplace のもの）を早く読み込むように改善（短い実行は終了が最大 30 秒遅れることがある）
- [CLI, Sessions] `claude -p` のテキスト出力で、ほかのセッションからのメッセージが保留・破棄されたことと許可する方法を stderr に表示

</details>

<details><summary>bug fix（36 件）</summary>

- 🔌 [Models, Network] プロジェクトの `.claude/settings.json` が `ANTHROPIC_BASE_URL` を LLM ゲートウェイに向けていると、一部のターミナルのセッションで `/model` が誤ったモデルを並べる問題の修正（再掲）
- [Skills, Terminal UI] 同じ名前の skill ごとに `/` のメニューに行が並び、どの行も最初の skill を実行する問題の修正
- [Skills, Terminal UI] 同じ場所の 2 つの skill やコマンドが同じ名前のときに、`/` のメニュー・`/skills`・`/plugin` の行が重複しカーソルを失う問題の修正
- [Hooks, CLI] `claude -p --continue` で、SessionStart の hook が書いた環境変数が失われる問題の修正
- [Hooks, Skills] skill の Stop hook とほかの hook の文言が同じとき、`/goal` がその Stop hook を消す・ほかの hook の結果で早く終わる問題の修正
- [Hooks] 失敗した hook が何も表示しない問題の修正（バックグラウンドのエージェントの SubagentStop、`/clear`・`/resume` での SessionEnd、フルスクリーン表示での CwdChanged・FileChanged）
- [Hooks] 実行に失敗した Stop の hook が、問題を報告したように表示される問題の修正
- [Hooks] Node や Python の hook がクラッシュしたときに、スタックトレースの 1 行目しか表示しない問題の修正（エラーを表示し、Ctrl+O で出力を最大 10,000 文字表示）
- 🏛️ [Hooks, Mods] mod がツール呼び出しにコンテキストを足したときに、managed の長い PostToolUse の hook の出力を Claude が 2 回受け取る問題の修正
- [Plugins, Mods] `claude plugin validate` が、mod の `AbovePrompt`・`AbovePromptList` の hook は VS Code で動かないと誤って警告する問題の修正
- [Plugins, MCP] ヘッドレスのセッションで、`reload_plugins` の後やアカウントの plugin の一覧から外れた後も、外した plugin の MCP サーバーが接続したままになる問題の修正
- [MCP] API が受け付けない入力スキーマの MCP ツールが多いとき、ターンが「JSON schema is invalid」で失敗し、セッションのファイルが数 MB ずつ増える問題の修正
- [MCP, Auth] サービスのクライアント登録が廃止されたとき（HTTP 410 Gone）に、`claude mcp login` と `/mcp` が Claude Code からのサインインを受け付けないと誤って表示する問題の修正
- [MCP] 入力スキーマが `anyOf`・`oneOf`・`allOf` で始まる MCP ツールが、サードパーティーのプロバイダーやテレメトリー・機能フラグがオフの環境で消える問題の修正
- [MCP] 入力スキーマが不正な MCP ツールが、サードパーティーのプロバイダーやテレメトリー・機能フラグがオフの環境でリクエストを失敗させる問題の修正（そのツールを外し、理由を Claude に伝える）
- [MCP, CLI] プロジェクトのスコープの `claude mcp add` と `claude mcp remove` が、`.mcp.json` の最上位のほかのキー（`$schema` など）を削除する問題の修正
- [MCP] MCP の `headersHelper` が失敗した・信頼していないフォルダーで動かなかったときに、ほかのセッションがそのサーバーなしで始まる問題の修正
- [MCP] 名前がほぼ同じ 2 つのサーバーがあるときに、MCP のプロンプトが消える問題の修正
- [MCP, SDK] SDK のホストが外したばかりの MCP サーバーへのツールの呼び出しが、再接続する・認証が要ると報告する問題の修正
- [MCP] 入力スキーマの最上位が `anyOf`・`oneOf` の MCP ツールで、Claude に最初の分岐の引数の形しか見せない問題の修正（`42` のような文字列が数値として届くことがある）
- [Subagents, SDK] SDK の中断で止めたバックグラウンドのエージェントを、モデルがまだ実行中と言う問題の修正
- [Mods] ターンの開始直後に保存した mod が、ターンの終わりではなく途中で再読み込みされることがある問題の修正
- [Mods] mod の `$.model.complete`・`$.model.classify` が利用上限に当たるとターンが固まる問題の修正（すぐ API のエラーを返すので、mod の側で扱う）
- [Mods, Code Mode] Code Mode で、mod が `$.tool.call` と `$.tool.check` から Bash・Read などのツールを使えない問題の修正
- [Mods] 改行を含む mod の `Text` に `wrap="truncate-end"` を付けると、ターミナルで行が欠ける問題の修正
- [Code Mode, MCP] Code Mode のスクリプトから呼んだ MCP ツールのターンの終了の要求が無視される問題の修正（auto モード・bypass permissions モードのときと、Claude が待つスクリプトから呼んだとき）
- [Code Mode] auto モードの Code Mode で、スクリプトが skill を読み込んだ後に mod が注記を足すと、以前の思考が捨てられプロンプトキャッシュが書き直される問題の修正
- [Code Mode, Skills] auto モードの Code Mode で、インラインの `!` コマンドに承認が要る skill とスラッシュコマンドが読み込めない問題の修正（Claude に実行を頼む形に）
- [Code Mode, Subagents] Code Mode で起動したバックグラウンドのサブエージェントが、インラインの `!` コマンドを含む skill を先に読み込むと失敗する問題の修正
- [Sessions, SDK] ヘッドレスのセッションで、プロセスの強制終了の後に同じ UUID でメッセージを送り直すと、再開時に保存したメッセージが失われる問題の修正
- [Context, Settings] 事前に起動したプロセスから始まるセッションが、プロジェクトの `.claude/settings.json` の `autoCompactWindow` を無視する問題の修正
- [CLI] 出力先のディスクが満杯のとき、`claude -p` が終了コード 0 で何も言わずに終わる問題の修正（エラーを出して 1 で終わる。満杯の NFS は気付かないことがある）
- [CLI] `claude -p` が API の要求を再試行している間や、テキストの出力をリダイレクトして失敗したときに、ターミナルに何も表示しない問題の修正
- 🏛️ [Artifacts, Enterprise] 各アーティファクトの承認を求める組織で、承認した新しいアーティファクトが拒否される問題の修正（クラウドの scheduled tasks のセッションと、Agent SDK のアプリが承認したとき）
- [Checkpoints, SDK] ヘッドレスで、モデルの変更の直後に送ったメッセージが待っている間に rewind と fork が進んでしまう問題の修正
- 🏛️ [Self-hosted runner] self-hosted runner で、セッションのスクリプトや hook が `claude` をもう一度実行すると、Anthropic が管理する git のセッションが GitHub への git のアクセスを失う問題の修正
- 🏛️ [Self-hosted runner] self-hosted runner で、セッションのスクリプトや hook が起動した `claude -p` がセッションの再試行の設定を引き継ぎ、レート制限を待ち続ける問題の修正

</details>

### 🛡️ セキュリティの観点

#### 追加

- 🧩 [Hooks, MCP] `mcp_tool` hook に、command と HTTP の hook と同じ `"onFailure": "block"` が加わる。hook の呼び出しが失敗したときに操作をブロックする。
- 🧩 [CLI, Hooks] 新しい環境変数 `CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME` が加わる。hook が保留したツール呼び出しを、`claude -p --resume` と `--continue` で実行しないようにホストが止められる。
- 🏛️🔌 [Network, Enterprise] ゲートウェイ向けのヒントのヘッダーに、新しいヘッダー `x-claude-code-managed-settings-checksum` が加わる。managed settings で `CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` を設定している所（すでに設定している所を含む）で送る。

#### 仕様変更

- 【VS Code 拡張】[Chat UI] 拡張のイベントリスナー・ビュー・起動でのエラーの文面を、エディター自身のエラーのテレメトリーに含めないように変わる。
- 🧩 [Sandbox, Hooks] PermissionRequest hook がサンドボックスの対象外のコマンドに書き換えたシェルのコマンドは、サンドボックスの外で実行するように変わる。
- 🧩 [Plugins, Hooks] `claude plugin eval` が、plugin の権限の hook より自分の拒否ルールを優先し、hook が通した呼び出しに印を付けるように変わる。
- 🧩 [MCP, Hooks] MCP サーバーのログが、elicitation の要求と hook の答えの全文ではなく、モード・アクション・フィールド名だけを記録するように変わる。
- 🧩 [Web, Plugins] Anthropic がホストするクラウドのセッションが、リポジトリのフラグと plugin の配布の設定をより多く無視するように変わる。リポジトリの `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` は、最大でも `DISABLE_TELEMETRY` と同じ働きになる。
- 🧩 [Hooks] hook の `"decision": "block"` がより多くの場合に効くように変わる。常にこれを出力する hook は、呼び出しを止め始めることがある。
- 🧩 [MCP, Sandbox] `claude mcp serve` が `sandbox.excludedCommands` を無視するように変わる。
- 🧩🏛️ [Artifacts, Enterprise] 各アーティファクトの承認を求める組織での承認
  - plugin だけが作った・許可したアーティファクトは拒否されることがあるように変わる。
  - 答える人がいないセッションは、権限の確認を出さずに新しいアーティファクトをすぐ拒否するように変わる。
- 🏛️ [Hooks, Enterprise] managed の `PostToolUse` hook が、実行の前に拒否された呼び出しでは発火しなくなるように変わる（ログの記録・書き換え・ブロック・停止も無い）。`PostToolBatch` はその多くを受け取るが、拒否された印は付かない。
- 🏛️ [Hooks, Enterprise] `allowedHttpHookUrls` と `httpHookAllowedEnvVars` が、managed settings の hook に効くやり方が変わる。
- 🔌 [Sessions, Auth] 保存済みの claude.ai のログインと並べて API キー・認証トークン・プロファイル・ワークロード ID を使うセッションでは、別のマシンのセッションへの Claude のメッセージを拒否するように変わる。
- 🔌 [Sessions, Auth] 承認していない API キーの `--bare` のセッションでは、ほとんどの構成でバックグラウンドへの移動を拒否するように変わる。バックグラウンドのサービスにキーが無いと、`claude --bare --bg` はエラーで終わる。

#### 細かな改善と bug fix

<details><summary>細かな改善（2 件）</summary>

- 🧩 [Hooks] 複数の hook が答えたときに、PreToolUse hook の `updatedInput` を保つ場面を拡大（書き換えがより多くの場合に効く）
- 【macOS】[Sandbox] サンドボックスの拒否の一覧が長すぎるときのエラーで、長い一覧と短くする方法を示す改善

</details>

<details><summary>bug fix（3 件）</summary>

- 🏛️ [Hooks, Telemetry] managed settings の PreToolUse hook がツールの直接の呼び出しを拒否したときに、OpenTelemetry の `tool_decision` イベントと `permission_denials` の記録が残らない問題の修正
- 【Linux】[Sandbox] ホームか設定のディレクトリが `/net` へのシンボリックリンクの先にあり、サンドボックスの設定がその読み取りを拒否するときに、サンドボックスのコマンドが起動しない問題の修正
- 🔌 [Sessions, Network] シェルで設定した LLM ゲートウェイを、バックグラウンドのセッションがクラッシュの後・別のフォルダーからの再開・バックグラウンドのサービスに設定が無いときに失う問題の修正（モデルへのリクエストの前に止まる）（再掲）
- 🏛️ [Self-hosted runner] `--trust-workspace false` の self-hosted runner で、`.claude.json` の壊れたセッションが以後の起動にすべて失敗する問題の修正（既定値で始める）

</details>

### 🏛️ チームでの Claude Code 利用統制に関する観点

#### 追加

- [Self-hosted runner] self-hosted runner の新しいフラグ `--start-dir`（環境変数 `SELF_HOSTED_RUNNER_START_DIR`）が加わる。Claude がリポジトリの中のフォルダーで作業を始め、設定と hook は指定しないときと同じに読み込む。
- [Hooks, Enterprise] 非対話のホスト（SDK など）で、managed settings の hook の読み込みに失敗したときに、会話の中に新たに警告を表示
- [Telemetry] OpenTelemetry のエクスポーターにエンドポイントが無く、データが失われそうなときに、`/status` と `claude doctor` に新たに通知を表示
- [Gateway] Claude apps gateway のポリシーの `maxEffortLevel` が正しい effort レベルでないときに、起動時の警告を新たに表示
- [Self-hosted runner] self-hosted runner の新しいフラグ `--repository-folder`
  - `--capacity 1` のとき、セッションがリポジトリに使うフォルダーを、ベースフォルダーの下のパスの代わりに指定できる（シンボリックリンクは不可）。
  - ベースフォルダーの中のほとんどのフォルダーを受け付けるように変わる。`--capacity` が 1 より大きいときに指定があると起動が止まり、重なるほかのリポジトリのセッションは拒否する（仕様変更）。
- [Self-hosted runner] self-hosted runner で、ホストの settings.json がセッションの無視する既定の権限モードを設定しているときに、起動時の警告を新たに表示
- [Self-hosted runner, Hooks] self-hosted runner の `spawn-runner` hook にセッションのラベルを渡す新しいフラグ
  - `claude self-hosted-runner orchestrator` の `--hook-label`: 選んだセッションのラベルを `spawn-runner` hook に渡す。
  - `claude --environment` の `--metadata key=value`: `spawn-runner` hook 向けにセッションにラベルを付ける
- [Self-hosted runner] self-hosted runner の新しいメトリクス
  - オーケストレーターの `/metrics`
    - `claude_code_self_hosted_orchestrator_session_queue_wait_by_reason_seconds`: 再開したセッションと新しいセッションの待ち時間を区別できる。
    - `claude_code_self_hosted_orchestrator_sessions_given_up_total`: Anthropic がセッションの runner の起動を諦めた回数（原因別）
  - runner の `/metrics`
    - `claude_code_self_hosted_runner_order_to_registered_seconds`: 作業の指示から登録の受理までの秒数（オーケストレーターが起動した runner）
    - `claude_code_self_hosted_runner_order_to_first_session_seconds`: 作業の指示から最初のセッションを渡すまでの秒数（セッションのために起動した runner）
- [Gateway, Usage] 新しい設定 `attributionProject` が加わる。`admin.billing_group_tag` を設定した Claude apps gateway で、セッションの課金グループに名前を付ける。
- [Telemetry] OpenTelemetry のリソース属性に `host.name` と `host.id` を含める新しい環境変数 `OTEL_RESOURCE_INCLUDE_HOST` が加わる（既定はオフ）。

#### 仕様変更

- [Self-hosted runner] self-hosted runner で、checkout の hook が終了コード 108 で終わったときに、ほかの runner を試さずにセッションの開始をすぐ止めるように変わる。
- [Gateway] Claude apps gateway で、`access_control.allow_cidrs` が空の間に出る起動時の警告が、毎回の起動時の通知に変わる（テキストのログでは枠で囲む）。ゲートウェイを公開のインターネットにさらさないよう求める。
- [Self-hosted runner] self-hosted runner で、別のホスト名の同じ owner/name のクローンを、ベースのフォルダーの `_repos/clones/<host>/` の下に置くように変わる。既存のクローンは動かない。
- [Self-hosted runner] self-hosted runner で、アドレスのパスに珍しい文字を含むリポジトリを新しいフォルダーにクローンし直すように変わる。古いフォルダーを指すルールやボリュームは効かなくなり、古いクローンは残る。
- [Self-hosted runner] self-hosted runner で、セッションの `claude` が起動する前や終わった後にラッパーのスクリプトが実行する `claude` には、Anthropic が管理する git が付かないように変わる。
- [Self-hosted runner, Hooks] self-hosted runner で、`CLAUDE_RUNNER_SESSION_UUID` と `CLAUDE_CODE_REMOTE_SESSION_UUID` の両方を、セッションとその `checkout`・`post-session`・`spawn-runner` の hook に設定するように変わる。
- [Self-hosted runner] `--capacity 1` の self-hosted runner が、push 先のリポジトリのパスがシンボリックリンクのセッションを、より早く拒否するように変わる。
- [MCP, Enterprise] セッションの途中で追加された `managed-mcp.json` の扱い
  - 次の確認のときに適用されることがあるように変わる。 **参考:** すべてを適用するには、開いているセッションを再起動する。
  - MCP サーバーの読み込みが止まった理由を説明するメッセージを新たに表示（追加）
- [Telemetry, Web] Cowork のクラウドのセッションが、組織の OpenTelemetry の送信を最初のターンまで待つように変わる。メッセージを受けないセッションは何も送らないので、`claude_code.session.count` が減ることがある。

#### 細かな改善と bug fix

<details><summary>細かな改善（4 件）</summary>

- [Sessions, Enterprise] managed settings のあるコンピューターで、古いセッションの自動の片付けを改善
- [Gateway, Auth] Claude apps gateway のサインインの画面で、サインインのアドレスをリンクにし、`c` でコピー
- [Usage] チームの共同のグループ予算を使い切ったときのメッセージに、予算がリセットされる時期を表示
- [Self-hosted runner] 再開した self-hosted runner のセッションで、前の作業が残っているかを Claude が確かめ、欠けているものを伝えるように改善
- 🔌 [Self-hosted runner, Models] Amazon Bedrock の self-hosted runner のセッションで、アカウントが最初のモデルを拒否して別の既定のモデルで始まるときに、そう知らせる改善（再掲）

</details>

<details><summary>bug fix（38 件）</summary>

- [MCP, Enterprise] MCP の許可・拒否の一覧が組み込みのグラフのツールを外しているとき、起動のたびに「MCP server blocked by enterprise policy: easel」の警告が出る問題の修正（ツールは拒否されたまま）
- 🔌 [Auto mode, Network] β版の機能を拒否するゲートウェイの背後で `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定すると、Bedrock や Claude apps gateway で auto モードが毎ターン失敗する問題の修正（再掲）
- [Enterprise, Terminal UI] 再開の選択画面や信頼のダイアログが待っている間に managed settings を承認すると、画面が空のまま固まる問題の修正
- [Enterprise, Settings] 特定のキー名を含む managed settings で、Claude Code が起動しない・ほかの managed のファイルに影響する問題の修正
- [Sessions, MCP] 数万のコネクタのツールの権限を持つ組織で、再開したセッションのターンが遅い問題の修正
- [Computer use] 組織のポリシーで Claude in Chrome が無効なのに、管理者がオンにできると Claude が言う問題の修正
- [Telemetry] `OTEL_RESOURCE_ATTRIBUTES` の 1 つの不正なエントリで、メトリクス・イベント・スパンからほかのラベルが落ちる問題の修正（そのエントリだけを外す）
- [Auth, Enterprise] `forceLoginOrgUUID` を設定しているとき、一時的なサーバーのエラーや切断が 1 回あるだけで起動が拒否される問題の修正
- [Auth, Enterprise] `forceLoginMethod` が `console` のターミナルで、2 つのサインインのエラーメッセージが Claude のサブスクリプションの選択肢を案内する問題の修正
- 🔌 [Auth, Enterprise] `forceLoginOrgUUID` と `forceRemoteSettingsRefresh` の起動時のエラーが、ネットワークのブロックページ（HTTP 403）が原因なのにサインインし直すよう案内する問題の修正（再掲）
- [Self-hosted runner] 失敗の報告が失われたか同じ runner に戻されたセッションを、self-hosted runner が終了するまで無視する問題の修正
- [Self-hosted runner] 再起動で準備できなかったリポジトリの一覧が変わったとき、self-hosted のセッションがプロンプトキャッシュと以前の思考を失う問題の修正
- [Self-hosted runner] self-hosted runner で、テレメトリーがオフのセッションの権限の確認を新しい runner が引き継いだとき、その後ろのツールの呼び出しが結果なしで消える問題の修正
- [Self-hosted runner] `--push-outcome-on-release` を設定しているとき、大きなリポジトリで再開した self-hosted runner のセッションが push 済みの作業なしで始まる問題の修正
- [Self-hosted runner] 起動のたびに Claude Code が止まり `--startup-timeout-min` が 2〜約 6 のとき、self-hosted runner のセッションが動作中と表示される問題の修正
- [Self-hosted runner, Scheduled tasks] テレメトリーがオフかサードパーティーのプロバイダーのとき、self-hosted runner の scheduled tasks に持ち主へ知らせるツールが無い問題の修正
- [Self-hosted runner] 1 つの遅い `spawn-runner` hook が、オーケストレーターの空きのスロットでのセッションの取得を止める問題の修正（空きがあれば 4〜6 秒ごとに問い合わせる）
- [Self-hosted runner] self-hosted runner のリポジトリの設定の warn モードが、多くの種類で最初の指摘で止まる問題の修正（セッションあたり 50 件まで続け、早く止まればそう言う）
- [Self-hosted runner] self-hosted runner が満杯のディスクで起動すると、セッションを取って失敗させる問題の修正（空きを待ち、作業指示から起動したとき以外は 1 分セッションが無ければ終了コード 1 で終わる）
- [Self-hosted runner] runner のマシンに git の資格情報が無いとき、self-hosted runner の開始の失敗が再試行を勧める問題の修正（誰に頼むかと、リポジトリが違うときの対応を示す）
- [Self-hosted runner] 一度も問い合わせに成功していないのに、self-hosted runner の `last_poll_age_seconds` が 0 になる問題の修正
- [Self-hosted runner] self-hosted runner で、`--push-outcome-on-release` がセッションのブランチを git ホストから消すことがある問題の修正
- [Self-hosted runner] self-hosted runner で、Anthropic が管理する git でクローンした Git LFS のリポジトリのセットアップが失敗する問題の修正（ポインターファイルのまま始まり、`git lfs pull` で中身を取得）
- [Self-hosted runner] self-hosted の環境で、SSH のホストの別名・GitHub の SSH 証明書・GHE.com の SSH ユーザーを使う git のリモートからセッションが始まらない問題の修正（解決できない別名のエラーで 2 つの git コマンドを示す）
- [Self-hosted runner, MCP] self-hosted runner のセッションで、タイムアウトやネットワークのエラーの後に、リモートの MCP サーバーがツールの無いまま、または（https では）切断されたままになる問題の修正
- [Self-hosted runner] self-hosted runner のセッションが、Claude Code の起動中に応答しなくなったと表示される問題の修正
- [Self-hosted runner] self-hosted runner で、一時的なディスクのエラーの後に、保持したクローンのオブジェクトや参照、そこにだけあったコミットが削除される問題の修正（その起動を失敗させる）
- [Self-hosted runner] 時計が遅い・戻されたホストで、トークンの期限切れで self-hosted runner が止まる問題の修正
- [Self-hosted runner] マシンの git の設定が `http.proactiveAuth` を設定していると、Anthropic が管理する git の self-hosted runner が fetch・push できない問題の修正
- [Self-hosted runner] self-hosted runner が登録の後にセットアップに失敗したとき、サーバーに伝えずに終わる問題の修正（理由を付けて登録を解除し、オンデマンドの runner は起動の失敗を報告する）
- [Self-hosted runner] `--capacity` が 1 より大きい self-hosted runner で、同じリポジトリの準備を待つセッションのアーカイブや再キューが効かない問題の修正
- [Self-hosted runner] self-hosted runner で、checkout の hook や git の出力が多いと、起動の失敗のメッセージから何が失敗したかの語が消える問題の修正
- [Self-hosted runner] ディスクが数秒止まると self-hosted runner が post-session の hook を飛ばす問題の修正（壊れたディスクではセッションの終了が既定で 25 秒長くなることがある）
- [Self-hosted runner] 新しい Claude の設定ディレクトリで再開した self-hosted runner のセッションが、タスクの一覧を失う問題の修正
- [Self-hosted runner] self-hosted のセッションがリポジトリの 1 つを欠いて始まったときに、そのことと理由を Claude に伝えない問題の修正
- [Self-hosted runner, Hooks] self-hosted runner で、`claude --environment` の `--correlation-id` が `spawn-runner` hook に届かない問題の修正
- [Self-hosted runner] self-hosted runner のセットアップのウィザードのキーのローテーションの助言の修正（キーを失効させると、そのキーで動くセッションが止まると警告する）
- [Self-hosted runner] `--use-anthropic-git-proxy` の self-hosted runner が、起動時に `GIT_CONFIG_GLOBAL` の指す空でないディレクトリを削除する問題の修正（残して変数を無視し、警告する）
- [Self-hosted runner, Auth] マシンの時計が進んでいるときなど、更新したトークンがすでに期限を迎えていると、`claude self-hosted-runner` が新しいトークンを求め続ける問題の修正
- 【Linux】[Self-hosted runner] self-hosted runner のセッションで `pkill -f` が自分のシェルを終了コード 144 で終えるか runner を終える問題の修正（`--ignore-ancestors` のある `pkill` が要る）
- 🔌 [Self-hosted runner, Network] self-hosted runner で、プロキシや Web フィルターがポーリングに HTTP 200 と `{}` などの本文で答えると、実行中のセッションがすべて止まる問題の修正（そのポーリングを再試行する）（再掲）

</details>

### 🔌 LLM Gateway 基盤運用の観点

#### 追加

- → 「セキュリティの観点」の「ゲートウェイ向けのヒントのヘッダーに、新しいヘッダー `x-claude-code-managed-settings-checksum` が加わる。managed settings で `CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` を設定している所（すでに設定している所を含む）で送る。」

#### 仕様変更

- [Remote Control, Network] Remote Control がプロキシを通すとき、CONNECT トンネルを使うように変わる。CONNECT を拒否するプロキシでは、Remote Control がエラーで止まる。
- → 「セキュリティの観点」の「保存済みの claude.ai のログインと並べて API キー・認証トークン・プロファイル・ワークロード ID を使うセッションでは、別のマシンのセッションへの Claude のメッセージを拒否するように変わる。」
- → 「セキュリティの観点」の「承認していない API キーの `--bare` のセッションでは、ほとんどの構成でバックグラウンドへの移動を拒否するように変わる。バックグラウンドのサービスにキーが無いと、`claude --bare --bg` はエラーで終わる。」

#### 細かな改善と bug fix

<details><summary>細かな改善（2 件）</summary>

- [Models] 認識できないモデルで、32,000 出力トークンで切れた返答を上限 128,000 で続けるよう改善
- 🏛️ [Self-hosted runner, Models] Amazon Bedrock の self-hosted runner のセッションで、アカウントが最初のモデルを拒否して別の既定のモデルで始まるときに、そう知らせる改善

</details>

<details><summary>bug fix（11 件）</summary>

- 🧩 [Models, Network] プロジェクトの `.claude/settings.json` が `ANTHROPIC_BASE_URL` を LLM ゲートウェイに向けていると、一部のターミナルのセッションで `/model` が誤ったモデルを並べる問題の修正
- [Plugins, Network] プロキシが `ALL_PROXY` だけで、そのプロキシが応答しないときに、plugin と marketplace のリクエストが待ち続ける問題の修正（25 秒で失敗）
- 🏛️ [Auto mode, Network] β版の機能を拒否するゲートウェイの背後で `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定すると、Bedrock や Claude apps gateway で auto モードが毎ターン失敗する問題の修正
- 🛡️ [Sessions, Network] シェルで設定した LLM ゲートウェイを、バックグラウンドのセッションがクラッシュの後・別のフォルダーからの再開・バックグラウンドのサービスに設定が無いときに失う問題の修正（モデルへのリクエストの前に止まる）
- [CLI, Network] モデルの設定の取得が止まると `claude -p` が最初の要求の前に固まる問題の修正（10 秒で設定なしに進む）
- [Web, Network] プロキシがアップロードに独自の HTTP 502・504・520〜524 を返したときに、クラウドと Remote Control のセッションから Claude が送るファイルがすぐ失敗する問題の修正（もう一度試す）
- [Tools, Models] ゲートウェイが小さく速いモデルを拒否するとき、WebFetch のページの要約が `/effort` のレベルを無視する問題の修正
- 🏛️ [Auth, Enterprise] `forceLoginOrgUUID` と `forceRemoteSettingsRefresh` の起動時のエラーが、ネットワークのブロックページ（HTTP 403）が原因なのにサインインし直すよう案内する問題の修正
- [Network, Settings] ゲートウェイ・カスタムのベース URL・クラウドのプロバイダーで、`CLAUDE_STREAM_IDLE_TIMEOUT_MS` が 5 分の接続の上限を延ばさない問題の修正
- [Network] `https_proxy`・`HTTPS_PROXY` が `host:port` だけで、入出力がどちらもターミナルでない（SDK・cron など）ときに起動を拒否する問題の修正
- 🏛️ [Self-hosted runner, Network] self-hosted runner で、プロキシや Web フィルターがポーリングに HTTP 200 と `{}` などの本文で答えると、実行中のセッションがすべて止まる問題の修正（そのポーリングを再試行する）

</details>
