---
作成日: 2026年12月3日
対象週: Week 48（2026年11月22日〜2026年11月28日）
対象リリース: '[2.1.331](https://code.claude.com/docs/en/changelog.md#2-1-331) 〜 [2.1.332](https://code.claude.com/docs/en/changelog.md#2-1-332)'
出典: '[Claude Code changelog](https://code.claude.com/docs/en/changelog)'
---

# Claude Code 週次サマリ: Week 48（2026年11月22日〜2026年11月28日）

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

- [Code Mode] Code Mode の提供が Amazon Bedrock のターミナルのセッションに拡大
- 🧩 [Skills, MCP] MCP サーバーが提供する skill が新たに使用可能に（β版）。
  - `/` メニューでの表示は `server:skill` の形
  - MCP サーバーが提供しないほかの skill の名前は変更なし
- 🧩 [Plugins] plugin マニフェストの新しいフィールド `optionalDependencies`
  - 挙げた plugin は、それを挙げた plugin と一緒にインストールされる。
  - 単独で無効化・アンインストール可能
- 🧩🛡️ [Hooks, Skills] 新しい hook イベント `PreSkillShellCommand`
  - skill やコマンドの読み込み時に、その中のインラインのシェルコマンドを拒否できる。
  - 従来のバージョンでは、このイベントを書いた設定ファイルがあると起動時にダイアログが出る。

### 仕様変更

- ⚠️🛡️ [Auto mode, Models] Bedrock Mantle で Sonnet 5 か 5.5 に移ったターミナルと VS Code のセッションは、モードの指定が無ければ auto モードで始まるように変わる。 **対応:** 止めるには `disableAutoMode` を `"disable"` にする。

## 破壊的変更

### 担当者に関わる変更（8 件）

- ⚠️🧩 【macOS】[Skills, Computer use] computer use を有効にした Mac では `computer-use` が予約された skill 名になり、同じ名前の自作の skill やコマンドは読み込まれなくなる。 **対応:** 起動時の通知に従って名前を変える。
- ⚠️🧩 【VS Code 拡張】[Tools] Claude・hook・MCP サーバーから Electron のアプリや拡張機能のテストを起動すると失敗する問題が直る。 **対応:** VS Code を Node として動かすラッパー・hook・サーバーでは `ELECTRON_RUN_AS_NODE=1` を設定する。
- ⚠️🧩🛡️ [SDK, CLI] フィーチャーフラグを取得しない環境（クラウドやテレメトリーを切った環境）で、SDK と `claude -p` のターンの途中のメッセージは、Opus 4.8 以降では利用者の発言として扱われるように変わる。 **対応:** 中継したテキストには `isSynthetic: true` を付ける。
- ⚠️🧩🏛️ [Plugins, Enterprise] managed の `extraKnownMarketplaces` にある plugin の marketplace は、2026年11月30日以降のリリースで既定で自動更新されるようになる予定（予告）。 **対応:** 外すには、そのエントリに `"autoUpdate": false` を設定する。
- ⚠️🛡️🏛️ [Telemetry] OpenTelemetry の `tool_input` は、SendUserMessage か Cowork のメッセージのツールで送るテキストについて、長さだけを示すように変わる。 **対応:** 本文を残すには、応答のログ記録（`OTEL_LOG_ASSISTANT_RESPONSES=1`）を有効にする。
- ⚠️🛡️🏛️🔌 [Self-hosted runner, Auth] self-hosted runner の `CLAUDE_CODE_OAUTH_TOKEN` の接頭辞が、`oat01-` に加えて `oat02-` で終わることもあるように変わる。 **対応:** `oat01-` に一致させているプロキシのルールとログのスクラバーを更新し、値の全体をマスクする。
- ⚠️🏛️ 【Windows】[Enterprise] managed settings をレジストリに置いたときの起動の扱いが変わる。`HKLM` のポリシーは `managed-settings.json` より優先され、壊れた値は起動を止めることがある。 **対応:** アップグレードの前にレジストリの値を確かめる。
- ⚠️🔌 【Bedrock Mantle】[Models, Providers] `sonnet` の別名が Haiku 4.5 に解決される問題が直り、Sonnet 5（Sonnet 5.5 ではない）を指すように変わる。Sonnet 5 を有効にしていないアカウントではエラーになる。 **対応:** 先に Sonnet 5 を有効にする。

## 観点別の変更

### Claude Code 利用者共通の観点

#### 追加

- [Sessions] ほかのセッションから届いて保留されたメッセージの確認に、新しい選択肢「Always deliver」が加わる。
- [Models, Terminal UI] フラグが付いたメッセージでセッションが別のモデルに移っている間、`/model` でモデルを選ぶまで残るフッターの行が新たに加わる。
- [Models, Auth] 起動時のヘッダーでの Cyber Verification Program のアクセスの段階の表示
  - モデル名の横に新たに表示する。
  - 表示する条件
    - その段階が表示中のモデルに当てはまるとき
    - claude.ai のアカウントでサインインしているとき
- [CLI, Network] `claude doctor` の新しい API への接続の節
  - API に届くかを、HTTP のステータスかエラーとともに示す。
  - 試さなかったときは、その理由を示す。
- 【VS Code 拡張】[Sessions, Context] セッションの一部を保存できなかったときに、`/compact` で保存する方法を示す警告が新たに出る。
- 【VS Code 拡張】[Sessions] 再開したセッションの以前のメッセージが読み込まれなかったときに、ターミナルと同じく通知が新たに出る。
- 【VS Code 拡張】[Checkpoints, Scheduled tasks] サイドバーで `/rewind` により会話を戻すと自己ペースの `/loop` が止まるときに、警告が新たに出る。
- 【VS Code 拡張】[Plugins] Manage plugins の各行に、インストール済みのバージョンを新たに表示する。
- 【VS Code 拡張】[Auth] ログアウトで claude.ai のログインの取り消しの要求が確認できなかったとき、警告と取り消しのページへのリンクを新たに表示する。
- 【VS Code 拡張】[Context, Chat UI] 大きな入力についての新しい案内
  - とても大きな選択範囲か添付のテキストファイルを送る前に通知する。
  - 「Prompt is too long」の下に、大きな部分とその次にすることを示す。
- 【VS Code 拡張】[Chat UI] ノートブックのセルのメニューに、出力かエラーとともにセルを添付する新しい項目「Add Cell to Chat」が加わる。
- 【VS Code 拡張】[Chat UI] 新しいクイックフィックス「Fix with Claude Code」
  - エラーと警告のクイックフィックス、テストのピークと Test Results ビューの失敗したテストに加わる。
  - 選ぶと問題の内容がチャットの入力欄に入る。
- 【VS Code 拡張】[Chat UI] Source Control ビューの変更したファイルの右クリックのメニューに、新しい項目「Add to Chat」が加わる。
- 【VS Code 拡張】[Chat UI] マージの競合があるファイルのエディターのタイトルと、Source Control の Merge Changes のグループに、新しい項目「Resolve Merge Conflicts」が加わる。

#### 仕様変更

- [Voice] 音声入力が自動で止まる条件
  - ターミナルのタップモード
    - 新しい語が無いまま 60 秒か、10 分でマイクを止めるように変わる（従来は 15 秒と 2 分）。止めた後のテキストは送らずに残し、次のタップで追記する。
    - プロンプトを送ると止まり、編集したとき・パネルが重なったとき・接続か別の録音プログラムが失われたときは、理由を示して止まる。
    - 自動で止まったときの通知（追加）
  - VS Code
    - 認識した音声が無いまま 60 秒か、10 分で自動で止まるように変わる（従来は 15 秒と 2 分）。マイクをより長く使える。
    - マイクが音声を送らなくなったときや、パネルが隠れたままのときは、理由を示して止まる。
- [Scheduled tasks] クラウドで動く scheduled tasks の呼び名
  - `/schedule`・権限の確認・`/loop` のクラウドの提案で、「routine」「cloud schedule」を「cloud scheduled task」と呼ぶように変わる。
  - `/routines` は引き続き使える。
- [Terminal UI] 破壊的な操作の確認での選択肢の並びとキー
  - `/ide` の自動接続を止める確認と、サブエージェントのビューでの `/clear`・`/compact`・`/rewind` の確認で、Yes を先に並べるように変わる。初めに選ばれているのは No のままなので、下キーの後に Enter で No と答える。
  - エージェントのビューからの `/clear` などの破壊的な操作の確認で、PgUp と Home が No に移るように変わる。
- 🛡️ 【VS Code 拡張】[Diffs] 提案された diff の保存と通知
  - 提案側（右側）をクリックか入力した後にだけ、保存で受け入れるように変わる。保存が拒否されたときと、Save で閉じて何も適用されなかったときは通知する。
  - 閉じて編集が適用されなかったときの通知を出す場合を増やし、回答済みの diff を分割したコピーでは通知を出さない（追加）。
- 🔌 [Models] `--model default` と Default の選択でモデルが使えないときの挙動
  - エラーで止まらず、より古いモデルへ移るように変わる。
  - auto モードでは、auto モードが受け付けるモデルにだけ移る。

<details><summary>細かな仕様変更（5 件）</summary>

- [Models] Claude のモバイルアプリか claude.ai からモデルを切り替えたとき、新しいモデルに保存した effort レベルが無ければ、前のモデルの effort レベルを引き継ぐように変わる。
- 🛡️ 【VS Code 拡張】[Permissions, Auto mode] Manual か Accept edits から入った plan モードで、auto モードの安全チェックがどれもコマンドを判定できないときは、拒否せずに承認を求めるように変わる。
- [Terminal UI] ターミナルの `/feedback` の下書きは「Not now」を選んだ状態で開き、その下にレポートだけを送る行とトランスクリプト付きで送る行が分かれて並ぶように変わる。
- 【IDE 連携】[Diffs] ターミナルのセッションから開く diff は、キーボードのフォーカスを動かさず、未保存の変更があるファイルの横にも開くように変わる（答えるには Accept を押すかターミナルを使う）。
- 【VS Code 拡張】[Chat UI] Claude のタブは、検索ボックスがキーボードを失っているとき Enter を無視して通知を出すように変わる。

</details>

#### 最新化・軽微な変更

- 🛡️ 【macOS】[Computer use] computer use が新しい安全の規則に合わせて更新され、一部の操作が拒否され、入力が遅くなることがある。

#### 細かな改善と bug fix

<details><summary>細かな改善・ターミナル（21 件）</summary>

- [Plugins] plugin の自動更新の通知で、依存として新たにインストールした plugin を、更新した plugin と分けて示すように改善
- 【Windows】[Plugins] `claude plugin marketplace add` が、ウイルス対策ソフトなどがダウンロードしたファイルを一時的に握っているとき、待って再試行するように改善
- [MCP] 多くのツールを返す MCP サーバーがあるときの、起動時のメモリー使用量の改善
- [Code Mode, Sessions] Code Mode のセッションを再開したとき、以前のスクリプトの変数が無いことを最初に Claude に伝えるように改善
- [Code Mode, Artifacts] Code Mode の Claude が、worktree の変更を捨てる前に確認し、アーティファクトのファイルを公開の前に読み、既存のアーティファクトを 2 つ目を作らずに更新するように改善
- 🧩 [Code Mode, MCP] Code Mode のツール検索で、MCP のツールの説明を制限・形式・既定値を含めて多く示し、収まる範囲では長い説明も切らずに示すように改善（切れた説明は誤った呼び出しにつながるため）
- [Permissions] `/permissions` が、次の起動で読み飛ばされるルール（ツール名の無い `rm -rf` など）を拒否し、理由を示すように改善
- [Sessions] 長い会話を再開するときのメモリー使用量の改善
- [Context, Terminal UI] `/context` の出力をフルスクリーン表示で短くし、短いウィンドウでも合計が流れにくくなるように改善（凡例は単位を 1 回だけ示す）
- [Terminal UI] スクリーンリーダーのモードでの入力の速さの改善（特に長いセッション）
- [Terminal UI] 短いターミナルでのフォルダーの信頼の確認の改善（フルスクリーン表示の `/cd` と `/add-dir` は少ない行で選択肢を示し、起動時の確認は警告が多くてもフォルダーのパスを見えるままにする）
- 【Linux】[Terminal UI] クリップボードの画像を読めないときの Ctrl+V のメッセージで、入れるべきパッケージ（`wl-clipboard` か `xclip`）を示すように改善
- [CLI] 起動時間の改善（直前のセッションの後に始めたセッションはモデルの一覧を待たず、`.claude/settings.local.json` の無い git のリポジトリの外では git を待たない）
- [Artifacts] Claude のアーティファクトの一覧で Web ページに印を付け、Claude が Claude Docs のコネクタで開こうとしにくいように改善
- [Computer use] computer use の準備で、画面収録の許可の確認から Claude Code を再起動してチャットを再開できるように改善
- [Computer use, Context] computer use が、Claude が使うまでコンテキストを取らないように改善
- 【Windows】[Platforms] 一部の会社の PC で起動直後に出力なしで終了することがある問題への、安定性の改善
- 【Windows】[Tools] CPU が 6 個以上のマシンの大きなローカルのフォルダーでの Glob の速度の改善（フォルダーを並列にたどり、時間の上限で止まった検索は見つけたものを示す）
- 【Windows】[Tools] 独自のシェルの起動ファイルが無いマシンで、セッションの最初の Bash のコマンドの速さの改善
- [Auth] /login と `claude auth login --console` が示す Console のサインインのリンクを大幅に短く改善
- [Usage] 最近のセッションが多いマシンでの、`/usage` のピーク時のメモリー使用量と速度の改善

</details>

<details><summary>細かな改善・VS Code（12 件）</summary>

- 【VS Code 拡張】[Sessions] 長い会話を開く・戻す・切り替えて戻る速さの改善（特にファイルの編集が多いときや git が遅いとき）
- 【VS Code 拡張】[Sessions] 遅いディスクかウイルス対策ソフトがスキャンするディスクで、チャットを始める・履歴から開く・再起動の後に戻る速さの改善
- 【VS Code 拡張】[Auth] サインインの画面が、要求が拒否されたために開いたときはそう示すように改善
- 【VS Code 拡張】[Diffs] 開き直した会話で diff が出る速さの改善（動かなかった diff のメニューの項目を外した）
- 【VS Code 拡張】[Chat UI] Claude のパネルと長いセッションを開く時間、長い返答の表示中の性能、とても大きなワークスペースでの診断情報の読み取りの速度の改善
- 【VS Code 拡張】[Chat UI] プレーンテキストのタブで開いたコマンドと 1 行の出力を、折り返して示すように改善
- 【VS Code 拡張】[Chat UI] Python の拡張機能が入っていて Python の無い新しいフォルダーで、最初の返答までの時間の改善
- 【VS Code 拡張】[Chat UI] 長いチャットでの応答性の改善（返答の表示中も入力と大きなファイルの書き込みが滑らかになり、権限の確認が速く出て、アクセシビリティの支援が有効なときの送信時の固まりが大幅に減る）
- 【VS Code 拡張】[Chat UI] 起動とメモリー使用量の改善（パネルと新しいチャットのタブが速く開き、新しいタブの最初のメッセージに早く答え、Pro と Max のプランではフォルダーの信頼のダイアログが早く出る）
- 【VS Code 拡張】[Chat UI] リモートのウィンドウ（SSH・WSL・コンテナ）での速さの改善（パネルの起動、返答の表示、セッションを開き直す操作が速くなる）
- 【VS Code 拡張】[Chat UI] メモリーが少ないマシンで、チャットが数分アイドルだった後の最初のメッセージへの応答の時間の改善
- 【VS Code 拡張】[Chat UI] @ のファイルのメニューで、開いているエディターのタブのファイルを、最近使ったものを上にして先に示すように改善

</details>

<details><summary>bug fix・ターミナル（79 件）</summary>

- 🏛️ [Models] `availableModels` が古いバージョンだけを許すとき、`--fallback-model` の `sonnet` などのファミリー名が落とされる問題の修正
- 🔌 [Models] クラウドが既定のモデルを拒否し、強制されていない `availableModels` の一覧にそのモデルも同じファミリーの古いモデルも無いとき、セッションが失敗する問題の修正
- 🧩 [Hooks, Context] hook がターン中か `/compact` の後に、とても大きなログを伴ってブロックか失敗したときのフリーズとコンテキストのあふれの修正（約 50,000 文字を超えるテキストは短くする）
- 🧩 [Hooks, Permissions] ターミナルの Read・Grep・Glob・Edit・Write の確認で、PreToolUse hook が確認を求める理由が出ない問題の修正
- 🧩 [Hooks, Permissions] PermissionRequest hook が `Skill(name:*)` の許可ルールを local settings の外に保存しない問題の修正
- [Plugins] plugin の「not cached」のエラーが `/reload-plugins` ではなく `/plugin` を案内する問題の修正
- 🧩 [Plugins] plugin の更新が中断・失敗すると途中までの plugin のフォルダーが残り、後で skill などの構成要素が欠けたまま読み込まれる問題の修正
- [MCP] `/mcp reconnect all` と `/mcp disable all` が、アカウントで有効でない組み込みのサーバーを数える問題の修正
- [Subagents, Web] headless とクラウドのセッションで、前景の fork の Agent の呼び出しが、fork を始めた時点で完了と報告される問題の修正
- [Subagents, Permissions] Agent ツールの権限ルールが、既に終わったサブエージェントへのキューのメッセージを落としたとき、Claude に伝えない問題の修正
- 🧩 [Mods, Hooks] mod の `turn.step` hook が待っている間にターンを中断すると、「Interrupted」ではなく「user-cancel」がエラーとして出る問題の修正
- [Code Mode] Code Mode で、入力に 4,096 個を超える要素の一覧を持つツールの呼び出しが黙って飛ばされる問題と、とても大きな型付き配列で固まる問題の修正（後者は拒否する）
- [Code Mode] Code Mode で、コマンドの実行中に入力したメッセージが、Claude の返答の前に Esc を押すと答えられないまま残る問題の修正（新しいターンを始め、2 回目の Esc で止まる）
- [Code Mode] Code Mode で、遅いコマンドがバックグラウンドに移ってスクリプトの出力が空になったことと、`claude -p` と Agent SDK でのバックグラウンドのコマンドの時間の上限を、Claude に伝えない問題の修正
- [Code Mode] Code Mode で、既に止まったコマンドを数分待つことがある問題の修正
- [Code Mode, Skills] Code Mode で、バックグラウンドのスクリプトの出力が届いた後、入力したスラッシュコマンドのインラインのシェルコマンドが動かない問題の修正
- [Code Mode, Workflows] Code Mode で、ほかのバックグラウンドの作業が動いている間、一時停止した workflow の再開が数分待つ問題の修正
- [Code Mode, Subagents] Code Mode で、スクリプトが 10 分を超えるとサブエージェントが「Agent stalled」で失敗し、コマンドを失う問題の修正
- [Code Mode] Code Mode で、スクリプトの実行中に `!` かスラッシュコマンドを入力すると、ほぼ 1 秒ごとに要求を送る問題の修正
- [Code Mode] Code Mode で、長いスクリプトの出力の中ほどが失われる問題の修正（Claude に切っていない全文のパスを渡す）
- [Code Mode, CLI] `--bare` の Code Mode で、スクリプトが呼べるものを Claude に伝えない問題の修正
- 🛡️ [Code Mode, Permissions] `--resume` か `--continue` で別の権限モードで再開した Code Mode のセッションが thinking とプロンプトキャッシュを失う問題の修正（確認するモードで始めたセッションは、そのモードのスクリプトの制限を保つ）
- [Permissions, Subagents] `Agent(model:*)` のようなサブエージェントのモデルの権限ルールが、モデルを指定せずに始めたサブエージェントへの Claude の追加のメッセージをブロックする問題の修正
- 【Windows】[Permissions] 一部の plugin のセッションで、FAT32 と exFAT のドライブへのファイルの書き込みが毎回許可を求める問題の修正
- 🧩 [Permissions, Hooks] ワイルドカードを複数含む権限ルールか hook の条件を、長いコマンドと照合するときのフリーズの修正
- [Auto mode, Scheduled tasks] auto モードが /loop を止める Claude の呼び出しを拒否することがあり、次の起動が動いてしまう問題の修正
- [Settings] 別のセッションが `~/.claude.json` を保存している途中で、壊れていると報告される問題の修正
- [Sessions] トランスクリプトに壊れた行が多いとき、セッションの再開と `/stats` が数秒固まる問題の修正
- [Sessions] Bedrock などで、クラッシュや強制終了の後に再開した会話の最後のメッセージが欠けることがある問題の修正
- [Sessions] 空のセッションをバックグラウンドに移すと「Couldn't load transcript from file」で失敗することがある問題の修正
- [Context] 自動コンパクションの失敗が続いた後、もう 1 回のコンパクションで続けられたのに、ターンが「Prompt is too long」で終わる問題の修正
- [Context] 要約が出力の上限を超え続けるとコンパクションが失敗する問題の修正（3 回切れた後は短い要約を求める）
- [Context, Usage] 週の上限を大きく下回っているサブスクリプションの利用者で、アイドル時のコンパクションが飛ばされる問題の修正
- [Context] 拡張子のあるテキストファイルを @ メンションしたとき、最初の 2,000 行でも読み取りの上限を超えると黙って落とされる問題の修正（Claude にファイルの大きさと読み方を伝える）
- [Context] 要約が特定の XML タグを引用したとき、/compact と自動コンパクションが会話の要約の一部を失うことがある問題の修正
- [Context] `@file#10-12` の形の @ メンションが、その行ではなくファイル全体を添付する問題の修正
- 🧩 [Context] EnterWorktree で `.claude/worktrees` 配下の worktree に移るか、そこで再開したセッションで、CLAUDE.md と rules のファイルが多くの場合 2 回送られる問題の修正
- [Terminal UI] プロンプトかパイプの入力で、@ の後にとても長い切れ目の無い文字列（フォントを埋め込んだ縮小済みの CSS など）があるときのフリーズの修正
- [Terminal UI] `/stats` が大きなトランスクリプトを読む間（ダイアログを閉じた後も）と、デバッグログが有効で言語サーバーが標準エラーをあふれさせる間に、キー入力が数秒遅れる問題の修正
- [Terminal UI, Subagents] 止めたバックグラウンドのエージェントに未読のサブエージェントの報告があるとき、プロンプトでの Ctrl+C が新しいターンを始め、2 回の Ctrl+C で終了しない問題の修正
- [Terminal UI] フルスクリーン表示でテキストを選ぶと、フッターの右のラベルが 2 行目に押し出され、マウスの下のテキストが動いて違う行をコピーしうる問題の修正
- [Terminal UI, Usage] 「You've used」「You've hit your」のような語で始まる返答が、赤い利用上限のエラーとして示される問題の修正
- [Terminal UI] プロンプトのタイムスタンプが同じとき、フルスクリーン表示の Ctrl+R の履歴の選択に古い行や重複した行が出る問題の修正
- [Terminal UI] `keybindings.json` で `meta` と書いて `alt` で割り当てた（またはその逆の）chord を解除しても、最初のキーが 2 つ目のキーを待ち続ける問題の修正
- [Terminal UI] 画像のファイル名で終わるリンクや相対パスを貼り付けると表示が遅れ、直後の Enter が飲み込まれる問題の修正
- [Terminal UI] 表示の修正（狭いウィンドウで 1 行のツールの結果が省略記号なしで切れる、/permissions の Auto mode のタブに Markdown の星が出る、fork した skill を止める hook の理由が 2 回出る）
- [Terminal UI] 短いウィンドウで、初回起動時のテーマの一覧の表示が少なすぎる問題と、/usage などの縦に長い画面が崩れる問題の修正
- [Terminal UI] フルスクリーン表示の `/bug` で、長いレポートの陰に Yes と No が隠れ、とても短いウィンドウでは Yes が見えないままになる問題の修正
- [Terminal UI] 一部の返答で CLI が固まる問題と、引用したテキストが消えるか 2 回出る問題の修正
- [CLI] `/install-github-app` の手順の修正（Esc で戻るとワークフローに再びチェックが付く、警告の後にリポジトリの手順が飛ばされる、ワークフローの一覧とサインインの手順から Esc で戻れない）
- [CLI, Models] `CLAUDE_CODE_EFFORT_LEVEL` が同じレベルのとき、`--environment` で対話のセッションを始めると `--effort` が無視される問題の修正
- 【Windows】[CLI] `/desktop` が古い Claude Desktop のインストーラーをダウンロードする問題と、古いインストールのフォルダーが残っていると更新を求める問題の修正
- [Scheduled tasks] スケジュールで動くものなど headless の実行で、PushNotification がモバイルの通知を求めたかを伝えず、最初の 1 分はターミナルが使われていると伝える問題の修正
- [Artifacts] 単独の Claude Design から移したデザインシステムの長い README で、Claude がデッキやデザインを始めるときに読み込むファイルの一覧が失われる問題の修正
- [Artifacts] 貼り付けたアーティファクトの招待のリンクを Claude が読み誤る問題の修正（招待を受けてからアーティファクト自身のリンクを貼るよう求める）
- 🛡️ 【macOS】[Computer use] Claude Code のウィンドウか許可したアプリが前面にあるとき、操作の合間の Esc で computer use が止まらない問題の修正（そのアプリのポップアップ向けの Esc でも computer use を止める）
- [Remote Control] VS Code か Agent SDK のセッションがダイアログや MCP サーバーの質問で待っている間、Remote Control がそのセッションを実行中と示す問題の修正
- [Remote Control, Sessions] 再起動したセッションで権限の確認を断った後、claude.ai のチャットの要約の行で、実行されなかったツールの呼び出しが完了と数えられる問題の修正
- [Remote Control] Remote Control のメッセージが、送った時点で終わりかけていた返答の上に出ることがある問題の修正
- 【Windows】[Remote Control, Subagents] 新しいサブエージェントの手順が Remote Control のクライアントに出ない問題の修正
- 【Windows】[Platforms] マシンのメモリーがほぼ尽きたときにクラッシュしうる問題の修正
- [Voice] 10,000 文字を超える音声入力のテキストが失われる問題の修正
- [Voice] Claude Code が忙しいとき、押している間の音声入力が早く止まり語が失われる問題の修正
- [Checkpoints] 大きな追跡対象のファイルが書き直された後に、rewind のポイントを開くと長く固まる問題の修正
- [Checkpoints] 復元が失敗した後に rewind がファイルを削除する問題の修正
- [Tools, Context] 書き手のいない名前付きパイプ（ロックされたシークレットマネージャーがマウントした `.env` など）で、Read・@ メンション・コンパクションが止まる問題の修正（20 秒で読み取りを失敗にする）
- [Tools] セルの種類を変える編集で NotebookEdit が不正なノートブックを保存する問題の修正（添付のあるセルをコードにする編集は拒否する）
- [Tools] 複数のタスクを同時に削除・更新したとき、タスクの ID が再利用され削除したタスクが戻る問題と、TaskGet が完了したタスクを妨げとして挙げる問題の修正
- [Tools] Grep の修正（最後に改行の無いファイルの末尾の空の一致を -o が落とす、UTF-8 でないファイルで -o と multiline が空行を足すか行番号を誤る、0 の -C と並べた -A と -B が無視される）
- [Tools] 大きいか遅い git のリポジトリで、ファイルの diff を待つ Bash のコマンドを Esc で止められず、次のメッセージが待たされる問題の修正
- [Tools] Claude の許可・ブロックするドメインの一覧が空か重複を含むとき、Web 検索が API エラーで失敗する問題の修正
- [Tools] Claude が読んでいるクラウドかネットワークのファイルの中身が止まったとき、Esc と Stop が 1 分以上待つ問題の修正
- [Tools] null の出力か traceback の無いエラーの出力を持つノートブックを Claude が読めない問題の修正
- 【Linux】[Tools, Diffs] Claude がシンボリックリンク経由でファイルを読んだ後、Bash の編集の diff が変わっていないシンボリックリンクを編集済みと示す問題の修正
- [Auth, CLI] claude.ai のログインを保存できなかったのに `claude auth login` が `Login successful.` と示す問題の修正（終了コード 1 で終わり、残ったロックファイルや満杯のディスクなど確かめることを示す）
- [Usage, Remote Control] 利用上限がリセットされた後も、Remote Control・IDE・SDK のクライアントに上限に達したと伝える問題の修正
- [Network] ストリーミングしない再試行が壊れた応答を受けたか中断されたとき、生の「JSON Parse error」「The operation was aborted.」の API エラーが出る問題の修正
- [Network, Subagents] Claude が考えている途中で返答が途切れたとき、クラウドのセッションのターンとサブエージェントが失敗し、ほかでは長い返答がタイムアウトする問題の修正（要求をもう 1 回試す）
- [Diffs, Terminal UI] `/diff` が 24〜26 行のウィンドウでキーの案内を隠してファイルを選べない問題と、コミットの無いリポジトリで `git add -N` で加えたファイルを外す問題の修正

</details>

<details><summary>bug fix・VS Code（79 件）</summary>

- 【VS Code 拡張】[Models, Chat UI] モデルの選択を開いた直後に矢印キーが違う行から始まる問題と、`/model` やコマンドメニューから開いたときにスクリーンリーダーが選択中のモデルを読み上げない問題の修正
- 【VS Code 拡張】[Models, Chat UI] Tab で補完した `/model` がモデルを切り替えることがある問題と、何も動いていないときにモデルの選択がすぐ閉じる問題の修正
- 【VS Code 拡張】[Models] Claude のプロセスが終わっているか起動中のとき、選んだモデルが次のメッセージで無視される問題の修正
- 【VS Code 拡張】[Plugins] Manage Plugins が検索ボックスを失うか一致しない検索で何も示さない問題と、利用できる plugin の一覧の読み込みの失敗を示さない問題の修正
- 【VS Code 拡張】[Plugins] Claude Code の起動が遅いか失敗するとき Manage Plugins が読み込まれない問題の修正（起動を妨げる plugin を無効にできる）
- 【VS Code 拡張】[Mods, Chat UI] mod の右から左に書くテキストで句読点が逆の側に出る問題と、パネルのフォントに罫線の文字が無いとき mod の band や pane が幅の一部しか埋めない問題の修正
- 【VS Code 拡張】[Permissions] 権限の確認での Escape が、取り消しではなく入力途中の指示を Claude に送る問題の修正
- 🛡️ 【VS Code 拡張】[Permissions] Shift+Tab で Edit を通り過ぎて Plan モードにした後、新しいセッションが自動で Edit で始まる問題の修正
- 🛡️ 【VS Code 拡張】[Permissions] 権限の確認で編集したコマンドが、入力か貼り付けた改行の無いまま実行される問題の修正
- 【VS Code 拡張】[Settings, Models] settings.json が空か BOM で始まるとき、モデルの切り替えが「Settings file is not valid JSON」で失敗する問題の修正
- 🏛️ 【VS Code 拡張】[Settings] Claude Code の user settings と managed settings の `spinnerVerbs` が無視される問題の修正
- 【VS Code 拡張】[Sessions, Chat UI] 保存できないセッションの名前の変更が黙って元に戻る問題と、スクリーンリーダーにセッションの状態・開いているセッション・折りたたんだグループが伝わらない問題の修正
- 【VS Code 拡張】[Sessions] fork した会話が元の会話のプランのファイルを上書きする問題の修正（プランをコピーできない fork か rewind では警告を出す）
- 【VS Code 拡張】[Sessions] 履歴からセッションを再開したタブで、Rename・Mark as Unread・Add to Group が「still connecting」と示す問題の修正
- 【VS Code 拡張】[Sessions] 長い会話の fork か rewind のたびに、ウィンドウを再読み込みするまでメモリーが増える問題の修正
- 【VS Code 拡張】[Sessions] セッションの一覧がすべてのトランスクリプトを一度に開き、エディターの拡張機能を止め、セッションの多いプロジェクトでセッションが漏れることがある問題の修正
- 【VS Code 拡張・Windows】[Sessions, Context] Windows 11 24H2 以降の VS Code 1.101・1.102 で、NTFS のドライブでの会話の fork、メモリーを開く・保存する操作、プロジェクトの出力スタイルの作成が失敗する問題の修正
- 【VS Code 拡張】[Context] コンパクションした会話を再読み込み・再開・fork した後、コンパクションの要約が自分のプロンプトとして表示され、Rewind とプロンプトの履歴にも出る問題の修正
- 【VS Code 拡張】[Context] API エラー、「Prompt is too long」、スラッシュコマンドの後に、コンテキストの使用量の表示が消える問題の修正
- 【VS Code 拡張】[Context, Chat UI] `@app.ts#5-10` のような Alt+K の行の範囲が、選んだ行ではなくファイル全体か最初の 2,000 行を送る問題の修正
- 【VS Code 拡張】[Remote Control] Remote Control で、VS Code でホストするセッションが /compact の実行中にアイドルと示される問題の修正
- 【VS Code 拡張】[Voice] 接続が閉じたか開かなかったとき、音声入力が音声を認識しなかったと示す問題の修正（接続が切れたか、つながらなかったと示す）
- 【VS Code 拡張】[Checkpoints] Claude のプロセスが開始時に止まっている間、Rewind が「Checking code changes…」のままになる問題の修正
- 【VS Code 拡張】[Checkpoints] 後のプロンプトとメッセージの入力欄が Rewind のコードのダイアログを覆う問題と、ファイルの確認が終わるとフォーカスが「Never mind」から「Rewind」に飛ぶ問題の修正
- 【VS Code 拡張】[Checkpoints] Claude の作業中にコードを rewind した後も、Claude がファイルを編集し続ける問題の修正
- 【VS Code 拡張】[Checkpoints] Claude のプロセスが終わった後、Rewind が「No active session」と示す問題の修正
- 【VS Code 拡張】[Tools] サイトがエラーか追わなかったリダイレクトを返したとき、Web Fetch が成功の点付きで「Fetched from」と示す問題の修正
- 【VS Code 拡張】[Auth] 同じウィンドウでの 2 回目の Logout が、1 回目の実行中に成功と報告する問題の修正（ログアウトの失敗のエラーに Show logs のボタンを加えた）
- 【VS Code 拡張】[Auth] エラーのメッセージなしで失敗したサインインが何も示さないサインインの画面に戻る問題と、同じタブで再びサインインした後も認証のエラーが残って見える問題の修正
- 🏛️ 【VS Code 拡張】[Usage] Team と Enterprise のメンバーに、パネルから管理者へ依頼を送れない `/usage-credits` を案内する支出の上限のメッセージの修正
- 【VS Code 拡張】[Diffs] diff ビューの「Copy deleted line」「Copy changed line」が別の行をコピーする問題と、下端の近くのダブルクリックで求めていないコピーが起きる問題の修正
- 【VS Code 拡張】[Diffs] diff で + と − の記号の代わりに空の箱が出る問題の修正
- 【VS Code 拡張】[Diffs] ノートブックとカスタムのエディターのファイルへの変更の提案が、Accept と Reject の無いタブで開き、答えた後も開いたままになる問題の修正
- 【VS Code 拡張】[Diffs] シンボリックリンク経由で開いたフォルダーで、未保存の変更が見落とされ、次の保存で Claude の編集が上書きされる問題の修正
- 【VS Code 拡張】[Diffs, Subagents] 複数のサブエージェントが承認を待つとき diff のタブが順不同で開く問題と、同じファイルへの後の編集が前の編集を取り消す問題の修正
- 【VS Code 拡張】[Diffs] 提案された編集の一部を拒否するか、受け入れる前に diff ビューで変えたとき、Claude に伝えない問題の修正
- 【VS Code 拡張】[Diffs] `files.encoding` が UTF-8 でないとき、提案された diff が ASCII でない文字を化けて表示・保存する問題の修正
- 【VS Code 拡張】[Diffs] ヘブライ語・アラビア語・ペルシア語の行で、承認した編集と書き込みが右から左への印を `\u200F` の文字列のまま保存する問題の修正
- 【VS Code 拡張】[Chat UI] 表示の修正（ブロックされたマイクのツールチップが切れる、長いアドレスが Web Fetch の行からはみ出す、ハイコントラストで利用量のバーが満杯に見える、Thinking の行がクリックで飛ぶ）
- 【VS Code 拡張】[Chat UI] Claude がアイドルの間にバックグラウンドのコマンド・エージェント・workflow・モニターが終わっても、チャットに通知が出ない問題の修正
- 【VS Code 拡張】[Chat UI] 最後の Claude のタブを閉じた後、空でロックされたエディターのペインが次のファイルや Claude のタブの横に残る問題の修正
- 【VS Code 拡張】[Chat UI] 表示の修正（隠れたパネルの通知が待っているセッションを示さない、ヘブライ語とアラビア語の質問が順序を乱して読み上げられる、Claude のプロセスが終わって切れた質問が赤い点だけになる）
- 【VS Code 拡張】[Chat UI] 一部のバナーの上でメニューを開くとチャットが動く問題と、長いセッションでエージェントのツールの呼び出しの数が減って見える問題の修正（一覧にある呼び出しの数を示す）
- 【VS Code 拡張】[Chat UI] 拡張子の無いファイル、フォルダー、行と列を含むリンクの大半が何もしない問題の修正
- 【VS Code 拡張】[Chat UI] 会話を開き直した後、キューのメッセージと添付のファイルが逆の順に表示される問題の修正
- 【VS Code 拡張】[Chat UI] 保存した結果にテキストの無い、エラーで終わった質問が「Something went wrong」と示される問題の修正
- 【VS Code 拡張】[Chat UI] redacted の thinking が「Unsupported content type」と示される問題の修正
- 【VS Code 拡張】[Chat UI] メッセージの入力欄で、IME が変換中の語に下線が付かない問題の修正
- 【VS Code 拡張】[Chat UI] 上キーの長押しで未送信のメッセージが前のプロンプトに置き換わる問題と、呼び出したプロンプトに改行を入れるか消した後に下キーでメッセージが戻らない問題の修正
- 【VS Code 拡張】[Chat UI] 表示の修正（言い換えたプロンプトの下の選択したコードの生のタグ、Manual に点滅するモードのボタン、強調した行を隠すスラッシュメニュー、壊れたサインインの画像、点滅する Accept/Reject のバー）
- 【VS Code 拡張】[Chat UI] パネルを閉じると、未送信のサイドの質問が失われる問題の修正
- 【VS Code 拡張】[Chat UI] セッションの名前を変えた後の Escape で Claude が止まる問題と、Escape でセッションの履歴を閉じた後の入力がどこにも入らない問題の修正
- 【VS Code 拡張】[Chat UI] 表示の修正（広い表と長いパスが切れる、長いエラーが閉じるボタンを隠す、Add MCP server のフォームと Chrome のダイアログのエラーが見えない、plugin の画像がエディターのテーマを無視する）
- 【VS Code 拡張】[Chat UI] コマンドメニューの絞り込みに入力を足しても前の一致が強調されたままで、Enter で違う行を実行しうる問題の修正
- 【VS Code 拡張】[Chat UI] @ メニューが最初の検索結果の前と、とても大きなワークスペースで全ファイルを検索できないときに「No files found」と示す問題の修正（検索できないときはそう示す）
- 【VS Code 拡張】[Chat UI] MCP・Hooks・Memory のダイアログの Remove か Delete の確認、サイドの質問のパネルのボタンかリンク、パネルを開いた Bookmarks のボタンで、Escape が Claude を止める問題の修正
- 【VS Code 拡張】[Chat UI] パネルの大きさを変えるか隠して再び出した後、チャットが Claude の返答を追わなくなる問題の修正
- 【VS Code 拡張】[Chat UI] 一部の CSS のコードブロックと diff でチャットのパネルが固まる問題の修正
- 【VS Code 拡張】[Chat UI] キューの /clear の後ろに並べたメッセージが失われる問題の修正
- 【VS Code 拡張】[Chat UI] 「/」ボタンのメニューのコマンドでの Tab か、オンボーディングの提案のクリックで、書いたメッセージが消える問題の修正
- 【VS Code 拡張】[Chat UI] /tasks・/copy・/export・飛ばした /feedback・既に plan モードでの /plan の後に、入力したテキストが失われる問題の修正
- 【VS Code 拡張】[Chat UI] 質問のカードで、Ctrl/Cmd+Enter が入力した「Other」の答えを落とし、何も入力していないと「Other」の語を送る問題の修正
- 【VS Code 拡張】[Chat UI] Claude が `cd` でフォルダーを移った後、@ メンションが何も添付しないか、同じ名前の別のファイルを添付する問題の修正
- 【VS Code 拡張】[Chat UI] 選択中に矢印キーが入力したテキストを古いプロンプトで置き換える問題と、呼び出したプロンプトへの編集を落とす問題の修正
- 【VS Code 拡張】[Chat UI] 権限の確認が開いている間に加えた @ メンションが失われる問題の修正
- 【VS Code 拡張】[Chat UI] Ctrl+1・Alt+1・Ctrl+Space などのショートカットが開いているダイアログに答え、rewind の確認でファイルを戻すか git のブランチを切り替えうる問題の修正
- 【VS Code 拡張】[Chat UI] ファイルのパスかコードのコメントで始まるプロンプトが、選択したコードなしで送られ、fork と rewind のメニューも無い問題の修正
- 【VS Code 拡張】[Chat UI] チャットのファイルのリンクが、ワークスペースのファイルのエディターの関連付けを無視する問題の修正（ノートブックを除く）
- 【VS Code 拡張】[Chat UI] ファイルのタブを閉じた後も、選択した行が次のメッセージに添付されたまま残る問題の修正
- 【VS Code 拡張】[Chat UI] 新しく開いた Claude のタブがメッセージの入力欄にフォーカスしないか、ターミナルやコマンドパレットから遅れてキーボードを取り、入力したテキストをプロンプトとして送る問題の修正
- 【VS Code 拡張】[Chat UI] パスの `/api` のような `/word` がほかのテキストと並ぶとき Enter がメッセージを書き換えるかメニューの操作を実行する問題と、入力したスラッシュコマンドを引数なしで実行する問題の修正
- 【VS Code 拡張】[Chat UI] Windows と Linux で、チャットでの Ctrl+J と Ctrl+O が VS Code のターミナルか Open File のダイアログも開く問題の修正
- 【VS Code 拡張】[Chat UI] @ メニューで素早く Tab か Enter を押すと違うファイルを入れる問題と、一致するファイルの無い @ の語で終わるプロンプトを Enter で送れない問題の修正
- 【VS Code 拡張】[Chat UI] Claude の起動中にタブを閉じると、新しい Claude のタブが空のままになり、サイドバーの読み込みが失敗する問題の修正
- 【VS Code 拡張】[Chat UI] パネルでの素早いダブルクリックが、1 回目のクリックの後に出たボタンか行を押す問題と、コンテキストの使用量の円から 2 回目のコンパクションを始める問題の修正
- 【VS Code 拡張】[Chat UI] Focus view のプランの承認のカードに、プランへのコメントが出ない問題の修正
- 【VS Code 拡張】[Chat UI] 行番号の無いファイルのリンクが、開いているファイルのカーソルを 1 行目に動かす問題の修正
- 【VS Code 拡張】[Chat UI] 同じパネルで別の会話の後ろで動いている会話が許可か答えを求めているとき、通知が出ない問題の修正
- 【VS Code 拡張】[Chat UI] ブラウザーが接続されていないとき、@ の入力でタブごとに補助のプロセスが動いたまま残る問題の修正（Claude in Chrome のサービスに届かないときを除く）

</details>

### 🧩 チームでの Claude Code 活用推進に関する観点

#### 仕様変更

- [Mods, Hooks] mod の `PromptHint` hook が受け取る `hint` は、フルスクリーン表示のフッターの右にラベルがあるとき、選択したテキストのヒントを含まないように変わる。
- → 「セキュリティの観点」の「`PermissionDenied` hook の `retry: true` で Claude に伝える内容が、「自分がその呼び出しを求めた場合にだけ、拒否された呼び出しをやり直す」に変わる。」

#### 細かな改善と bug fix

<details><summary>細かな改善（1 件）</summary>

- [CLI, SDK] `claude -p` と SDK でホストするセッションの、会話の開始時のメモリー使用量の改善

</details>

<details><summary>bug fix（9 件）</summary>

- [Hooks] hook が終わりなく出力する間のフリーズとメモリーの暴走を、ほとんどの場合で修正
- [Plugins] ダウンロードした plugin を所定の場所へコピーできなかったとき、`~/.claude/plugins/cache` に `temp_*` のフォルダーがたまる問題の修正
- [MCP, Terminal UI] ローカルの MCP サーバーが標準出力をあふれさせている間、ターミナルが固まり Ctrl+C も効かない問題の修正
- [MCP] SSE の MCP サーバーのイベントストリームが切れ、新しいエンドポイントで戻るか戻らなかった後、手で再接続するまでツールの呼び出しが止まるか拒否される問題の修正
- [MCP, Remote Control] Remote Control のセッションのプロセスが再起動した後、ローカルの MCP サーバーに新しいセッション ID が見える問題の修正
- [MCP] MCP サーバーのタスク ID が 128 文字を超えると、MCP のツールの呼び出しが「malformed task handle」で失敗する問題の修正（1,024 文字まで使える）
- [MCP] ローカルか WebSocket の MCP サーバーの一部の不正な応答で、MCP のツールの呼び出しが最大 30 分止まる問題の修正
- [Code Mode, SDK] Agent SDK と `claude -p` の Code Mode のセッションで、スクリプトの実行中に止めた後の再開で Claude の最後の返答が失われることがある問題の修正
- [Workflows] Workflow のエージェントが報告を返した後、そのバックグラウンドのシェルと MCP サーバーが動いたまま残ることがある問題の修正

</details>

### 🛡️ セキュリティの観点

#### 追加

- 🏛️ [Telemetry] OpenTelemetry の新しいイベント `assistant_response`
  - Claude が SendUserMessage か Cowork のメッセージのツールで送るテキストを記録する。
  - 応答のログ記録が有効なときだけ。

#### 仕様変更

- 🧩 [Hooks, Permissions] `PermissionDenied` hook の `retry: true` で Claude に伝える内容が、「自分がその呼び出しを求めた場合にだけ、拒否された呼び出しをやり直す」に変わる。
- 🏛️ [Self-hosted runner] 次の OS で、引数なしの `claude self-hosted-runner setup` は、Claude の起動前にターミナルで環境キーを尋ね、貼り付けたキーを隠すように変わる。
  - macOS
  - Linux
- 🏛️ 【VS Code 拡張】[Permissions] `allowManagedPermissionRulesOnly` を設定しているとき、許可ルールを提示する権限のカードは Yes と No だけを示すように変わる（キー 2 は No と答える）。

#### 細かな改善と bug fix

<details><summary>bug fix（2 件）</summary>

- 【VS Code 拡張】[Permissions] 設定で bypass を無効にしているとき、bypass permissions モードのまま残したチャットが、初めの権限モードではなく Auto モードで開き直される問題の修正
- [Sandbox] ファイルのルールでコマンドを一時ディレクトリから締め出すサンドボックスで、一時ディスクが満杯のとき、サンドボックスの Bash のコマンドが起動に失敗することがある問題の修正

</details>

### 🏛️ チームでの Claude Code 利用統制に関する観点

#### 追加

- [Gateway] Claude apps gateway の新しい設定 `oidc.groups_jsonpath`
  - オブジェクトの一覧のうち一致するエントリから、グループを読み取る。
  - 書き方は JSONPath（RFC 9535）の小さな部分集合
- [Gateway, Network] Claude apps gateway の新しい環境変数 `CLAUDE_GATEWAY_IDP_CONNECT_BY_HOSTNAME=1`
  - `oidc.use_proxy: true` のとき、サインインの要求で `https` の IdP のホスト名をプロキシに渡す。
  - `NO_PROXY` を設定していても同じ。
- [Telemetry] OpenTelemetry の `claude_code.llm_request` のトレースのスパンの新しい属性
  - 次の属性が加わる。
    - `gen_ai.usage.*`
    - `gen_ai.response.model`
    - `gen_ai.operation.name`
  - `gen_ai.usage.input_tokens` はプロンプトキャッシュのトークンを含む。
- → 「LLM Gateway 基盤運用の観点」の「新しい環境変数 `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION`」

#### 仕様変更

- [Gateway, Models] Claude apps gateway の組み込みのモデルの一覧で、2 番目のモデルが Sonnet 4.5 から Sonnet 5.5 に変わる。

#### 細かな改善と bug fix

<details><summary>bug fix（7 件）</summary>

- [Models] Bedrock で、起動時のモデルの更新の提案が `availableModels` の一覧に無いモデルを挙げる問題の修正
- [Plugins, Enterprise] managed settings が求める承認を尋ねられないとき、`claude plugin install` や `marketplace add` などのコマンドが出力なしで止まる問題の修正
- 【Windows】[Enterprise] レジストリの managed settings に日本語などの ASCII でない文字があると、Claude Code が起動を拒む問題の修正
- [Telemetry, MCP] アカウントで有効でない組み込みのサーバーについて、OpenTelemetry が起動のたびに失敗した `mcp_server_connection` のイベントを報告する問題の修正
- [Usage] チームの共同予算でブロックされたとき「Ask your admin」が自分の上限を上げるよう求める問題と、直前に管理者が承認していても「Request sent」と示す問題の修正
- [Self-hosted runner] マシンの git の設定に `includeIf "gitdir:"` か（git 2.44〜2.46 では）`"onbranch:"` の節があると、Anthropic が管理する git での self-hosted runner のセッションの最初の clone が失敗する問題の修正
- [Self-hosted runner] self-hosted runner の `--configure-git` が、止まった `git --version` を PATH に無い git と報告することがある問題の修正

</details>

### 🔌 LLM Gateway 基盤運用の観点

#### 追加

- 🏛️ [Network, Settings] 新しい環境変数 `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION`
  - 圧縮した応答を切るプロキシの背後で、圧縮しないモデルの応答を求める。
  - self-hosted runner と Remote Control では、まだ勧めない。

#### 仕様変更

- [Auth] `awsCredentialExport` は、いつまでも待たずに 10 分でタイムアウトするように変わる。

#### 細かな改善と bug fix

<details><summary>細かな改善（2 件）</summary>

- [Network] プロキシかゲートウェイが圧縮した応答を切るか壊したときのエラーを、生の「ZlibError fetching」ではなく平易な文で示すように改善
- [Network, Context] リクエストの大きさに上限のあるプロキシかゲートウェイの背後で、長い会話のすべてのメッセージと `/compact` が 413 で失敗する状態からの回復の改善

</details>

<details><summary>bug fix（4 件）</summary>

- [Models, Network] 独自の文言でモデルを拒否するゲートウェイの背後の Bedrock で `opus` が失敗する問題の修正（応答する古いモデルへ下げる）
- 【Bedrock】[Subagents, Providers] アカウントに親のリージョンでのモデルのプロファイルが無いとき、Bedrock のサブエージェントが失敗する問題の修正（そのリージョンの外にもありうる、モデル自身のプロファイルを使う）
- [Auth] API キーのヘルパーなどの補助コマンドが時間の上限を超えたとき、まれに止まる問題の修正
- [Network] カスタムの API エンドポイントかゲートウェイが名前の無いツールの呼び出しを返したときの問題の修正（CLI はクラッシュせずにその呼び出しをエラーにして続け、VS Code のパネルは「Something went wrong」を示さない）

</details>
