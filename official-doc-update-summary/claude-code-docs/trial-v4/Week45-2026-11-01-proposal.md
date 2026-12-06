---
作成日: 2026-12-04
対象週: Week 45（2026年11月1日〜2026年11月7日）
対象リリース: '[v2.1.317](https://code.claude.com/docs/en/changelog#2-1-317) 〜 [v2.1.319](https://code.claude.com/docs/en/changelog#2-1-319)'
出典: '[Claude Code changelog](https://code.claude.com/docs/en/changelog)'
---

# Claude Code 週次サマリ: Week 45（2026年11月1日〜2026年11月7日）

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

全員がまず「主要な変更」と「破壊的変更」を読み、次に「観点別の変更」の自分の節を読む。行頭の絵文字は、その項目に関わる観点を示す（観点の節では、置いた節の絵文字は見出しにだけ付ける）。【…】は、その環境に限った変更を示す。各項目は 1 か所に 1 回だけ書き、置いた節を読まない読み手の節には「→」で始まる参照の行を置く。折りたたみの中の項目は、末尾に「（再掲）」を付けて写し、折りたたみの見出しの件数には含めない。「破壊的変更」の項目はすべて対応が要るので、⚠️ は見出しにだけ付け、行頭には付けない。共通の節の折りたたみ「…・VS Code」の中では【VS Code 拡張】を【拡張機能】、「…・ターミナル」の中では [Terminal UI] を [UI] と略す。

## 主要な変更

### 追加

- [Subagents, Sessions] 終わったサブエージェントを並べる「Earlier in this session」の行が `/tasks` に新たに加わり、一覧から外れた後や再起動の後でも開き直してメッセージを送れる。
- ⚠️🧩 [MCP] ターミナルでの MCP tasks の新しいサポート
  - MCP サーバーがツールの呼び出しを task として実行すると、Claude Code がすぐにバックグラウンドへ移し、終わったときに結果を Claude に伝える。
  - 次の環境でも、feature flag の取得なしで動くように変わる（仕様変更）。 **対応:** 止めるには `CLAUDE_CODE_DISABLE_MCP_TASKS=1` を設定する。
    - Amazon Bedrock
    - LLM gateway の背後
    - `DISABLE_TELEMETRY` を設定した環境
  - `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` で、すぐにバックグラウンドへ移さずにツールの呼び出しの中で待たせることが可能（追加）
- 🛡️ [Permissions, Settings] 新しい設定 `permissions.denyInsteadOfPrompting`
  - 権限の確認を待つことになるツールの呼び出しを拒否し、そのままターンを続ける。
  - 次の場所で効く。
    - ターミナルのセッション
    - サブエージェント
    - teammates

### 仕様変更

- ⚠️🛡️🔌 [Auto mode] テレメトリーか feature flag を止めたときの auto モードの判定
  - テレメトリーか feature flag を止めた環境（LLM gateway の背後を含む）では、サーバーが確認できない呼び出しは組み込みの分類器に戻らず、確認を求めるか拒否するように変わる。 **対応:** 組み込みの分類器を使い続けるには `CLAUDE_CODE_AUTO_MODE_SERVER=0` を設定する。
  - Amazon Bedrock では変更なし

## ⚠️ 破壊的変更

### 全員に関わる変更（2 件）

- [Scheduled tasks] 自分でペースを決める `/loop` の終わり方
  - ターンが再スケジュールせずに終わったとき、予備の起動を予約せずにループを終えるように変わる。 **対応:** 従来の動作を保つには `CLAUDE_CODE_LOOP_KEEPALIVE=1` を設定する。
  - Claude が要求のフィールドを省いたとき、起動が予約されないことがある問題の修正（bug fix）
- [CLI] IDE のターミナルで起動した Claude Code が、IDE の拡張機能をインストール・更新しないように変わる。 **対応:** 拡張機能のインストール・更新は、外のターミナルからの `/ide` か、エディターの拡張機能のビューで行う。

### 担当者に関わる変更（6 件）

- 🧩🏛️ [CLI, Self-hosted runner] クラウド・self-hosted runner のセッションの中で動かす `claude -p`
  - そのセッションの ID を共有し、トランスクリプトに書き込み、再起動で違う会話を再開することがある問題の修正
  - 独自のタイトルを作ってそのセッションに送る問題の修正
  - 従来どおりにセッションの ID とトランスクリプトを使わせる新しい環境変数 `CLAUDE_CODE_DISABLE_NESTED_SESSION_ID`（追加） **対応:** self-hosted runner で従来の動作に戻すには `CLAUDE_CODE_DISABLE_NESTED_SESSION_ID` を `1` にする。
- 🛡️ [Skills] `/claude-api managed-agents-onboard` が、新しいエージェントの組み込みのツールとクイックスタートのテンプレートの MCP のツールに、既定で `auto` の権限ポリシー（「Judge risky actions」）を与えるように変わる（Claude Console に合わせた）。 **対応:** 止めるには「run without asking」と伝える。
- 🛡️🏛️🔌 [Auto mode, Enterprise] LLM gateway の背後の auto モードで、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定していても `CLAUDE_CODE_AUTO_MODE_SERVER=1` でサーバー側の確認が有効になるように変わる。 **対応:** managed settings で `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定しているなら、`CLAUDE_CODE_AUTO_MODE_SERVER=1` も設定する。
- 🏛️ [Self-hosted runner] self-hosted runner の orchestrator のログの行の形式
  - `ok session=…` を、すべてのログレベルで stdout に出し（従来はデバッグのときだけ stderr）、`jti=…` の後に `reason=…` を付けるように変わる。
  - `nack session=…` のフィールドの最後に、`retryable=…` の後の `reason=…` を付けるように変わる。 **対応:** `retryable=true:`・`retryable=false:` に一致させているスクリプトを更新する。
- 🔌 [Network, Settings] ホストがネットワークを管理する環境では、設定ファイルから `CLAUDE_CODE_PROXY_RESOLVES_HOSTS` を設定できないように変わる。 **対応:** プロセスの環境変数で設定する。
- 🔌 [Network] TLS を検査するプロキシの背後での証明書の自動修復が、`ALL_PROXY` だけを設定しているときは動かないように変わる。 **対応:** 代わりに `HTTPS_PROXY` にプロキシの http:// の URL を設定する。

## 観点別の変更

### Claude Code 利用者共通の観点

#### 追加

- [Skills] Claude API のコードで待ち時間が生じる箇所を探し、より速い設定を eval で試す新しいコマンド `/claude-api latency-optimize` が加わる。
- [Settings, Telemetry] テレメトリーを止めずに feature flag の取得だけを止める新しい環境変数 `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` が加わる（各 flag は組み込みの既定値を使う）。
- [Auth, Usage] `ant auth login` のサインインで続けるときの新しい通知
  - claude.ai のログインが切れ、`ant auth login` のサインインで続けるときに警告を表示（利用は Claude Console の組織に請求される）
  - `ant auth login` のサインインを使うとき、請求される Claude Console の組織を起動時に表示
- [Scheduled tasks, Web] クラウドのセッションの `/loop` の確認に、タイマーはコンテナと一緒に止まるという注記を新たに表示し、止まらないループも提案
- [Web] Anthropic がホストする環境のクラウドのセッションを、リポジトリを選ばずに始められる新しい選択肢「No repository」が加わる。
- [Web, Computer use] Playwright 以外のツールも google-chrome と CHROME_PATH で組み込みの Chromium を見つけられるよう、クラウドのセッションに通常の Chrome の名前を新たに追加
- [Web] 環境が削除されてメッセージの入力欄が隠れたクラウドのセッションのカードに、新たに New session のボタンを表示
- [Scheduled tasks, MCP] 新しいクラウドの scheduled tasks に頼んでいないコネクタが付いたとき、`/schedule` が外し方とともに警告を新たに表示
- [Auto mode, Subagents] サブエージェントのツールの呼び出しに auto モードの確認が答えを返さないとき、新たに通知を表示（従来はメインの画面に何も出なかった）
- 🧩 [Auth, CLI] 保存した claude.ai のサインインの期限の新しい表示
  - `claude auth status` に `loginExpiresAt`、`claude -p` の JSON の結果に `credential_expires_at` として、終わる日付を表示
  - `claude -p` のテキストの出力で、終わる 10 日前から stderr に 1 行の警告を表示
  - 期限に達してサインインに失敗したとき、その旨を伝え、`claude -p` では `claude auth login` と `claude setup-token` を示すように修正（bug fix）
- 🧩 [Mods, Models] mod の `$.model.fork` に新しいオプション `effort` が加わり、手早い副次の処理をセッションの effort に関係なく `low` で動かせる。
- 🧩 [Web, MCP] MCP サーバーが訪問を求めるリンクを見落とさずに開くか断れるよう、クラウドのセッションに新たにリンクのカードを表示
- 🛡️ [Permissions, Tools] Web やシェルのツールの呼び出しがアカウントのメールアドレスをネットワークに送る前に、確認を求める新しいチェックが加わる。
- 🛡️ [Mods] セッションで Claude Code が書いた mod を有効にするか尋ねたときの、利用者の答えを新たに記録

#### 仕様変更

- [Artifacts] ほかの人が書いた可能性のある行のアーティファクトのデータベースへの保存
  - 各ファイルに隠しのマーカーファイルを付けるように変わる。
  - マーカーの無い既存のファイル（従来のバージョンの書き出しを含む）は変更せずに報告
- 🛡️ [Tools, Permissions] Monitor の WebSocket の監視が、すべての Bash のコマンドに掛かるルールに従うように変わる。
  - deny のルールがあれば拒否
  - ask のルールの下では、Monitor への allow、bypass モード、auto モードがあっても確認を省かない。
- 🛡️ [Web, Permissions] クラウドのセッションが新しいワーカーに移るときの権限ルール
  - deny と ask のルールをすべて保てないとき、セッション限りの allow ルールを捨てるように変わる（再び確認を求められることがある）。
  - PermissionRequest の hook が加えたものなど、セッション限りの deny・ask ルールが失われる問題の修正（bug fix）

<details><summary>細かな仕様変更（18 件）</summary>

- 🧩🛡️ [Skills, Sandbox] Bash のサンドボックスが有効なとき、開始フォルダーより下の `.claude/skills` の skill は、そこで起動するか `/cd` したときだけ読み込まれるように変わる。
- 🧩 [Hooks] 新しいメッセージがターンを中断した後に終わったツールの呼び出しでも、PostToolUse の hook が最大 10 秒の猶予付きで実行されるように変わる。
- 🧩 [Plugins] plugin の monitor だけが動いているとき、終了時の「Background work is running」の確認を省くように変わる。
- 🧩🛡️ [Plugins, Permissions] `--add-dir` のディレクトリが plugin の marketplace を登録するのは、そのディレクトリ自身の信頼のダイアログを承諾した後だけに変わる。
- [Subagents] 安全策がサブエージェントを止めた後に Claude へ伝える内容が、自分で作業をせず、範囲を狭めて再試行するか利用者に伝えるように変わる。
- [Subagents, Models] 「Switch models when a message is flagged」が「Ask each time」のとき、サブエージェントがモデルを切り替えずに止まるように変わる。
- [Subagents, Tools] すべてのプロバイダーで、バックグラウンドのサブエージェントがシェルのコマンドを 3 分でバックグラウンドへ移すように変わる（実行中にプロンプトキャッシュが切れないように）。
- [Subagents] Amazon Bedrock かテレメトリーを止めた環境で、プロンプトキャッシュが冷えているとき、サブエージェントの進捗の要約が保留中の応答を最大 5 分待つように変わる。
- [Subagents] 実行中のバックグラウンドのエージェントへの SendMessage が早く届くよう、実行中のコマンドを止めずにバックグラウンドへ移すように変わる。
- [Subagents, Models] メインの会話と違うモデルのサブエージェント・teammates が、セッションの effort レベルではなく、そのモデルの保存済みの effort レベルか既定値を使うように変わる。
- [Mods, Skills] 組み込みの `plugin-authoring` の skill が、作った mod が動いた後に 1 度だけ、mod の共有を手伝うと申し出るように変わる。
- 🧩🛡️ [Mods] mod が `prompt.submit` で付けるものが、システムのメッセージではなく利用者のターンに残るように変わる。
- [Permissions, Terminal UI] `/permissions` のルールの詳細・組み込みのルール・削除の確認の画面が標準のダイアログになり、Ctrl+C を 2 回押すと終了せずに戻るか取り消すように変わる。
- 🛡️ [Permissions] セッションの完全一致の Bash・PowerShell の ask ルールが、より広い deny ルールに含まれるコマンドでは、確認せずに拒否されるように変わる。
- 🧩🛡️ [Auto mode, Settings] プロジェクトの外でサーバー側の確認を切った auto モードを、プロジェクトの設定ファイルや plugin が再び有効にできないように変わる。
- [Web, MCP] クラウドのセッションのコネクタの検索の結果で、検索はコネクタのディレクトリの一部だけが対象だと Claude に伝えるように変わる。
- 🛡️ [Tools, Permissions] Bash ツールが、参照・表示用の集合の外のフラグを付けた `which` を実行する前に許可を求めるように変わる。
- 【VS Code 拡張】[Chat UI] Claude の返答の中の、Claude のサインイン・コネクタ・API のアドレスを指すリンクを、ブラウザーで開かずにアドレス付きの文として表示するように変わる。

</details>

#### 最新化・軽微な変更

- [Skills] `/claude-api managed-agents-onboard` のテンプレートの最新化
  - Claude Console に合わせて Performance tuner を削除
  - 2 つの名前を変更
  - プロンプトが使わない 5 つで Web 検索と取得をオフ

#### 廃止

- [Computer use] 拡張機能に保存したショートカットを一覧・実行する `shortcuts_list`・`shortcuts_execute` を、Claude Code に組み込みの Claude in Chrome のツールから削除
- [Sessions, Context] 古いバージョンで始めた会話を再開するときにモデルの以前の thinking を保つ修正を取り除き、その thinking が落ちることがあるように変わる。
- [Tools] Read ツールの「file unchanged since your last Read」の省略を廃止し、変わっていないファイルを読み直しても内容を返す。

#### 細かな改善と bug fix

<details><summary>細かな改善・ターミナル（21 件）</summary>

- [Models, UI] 古いモデルを現在のモデルの後に並べず「More models」の行にまとめる `/model` のピッカーの改善
- [MCP] ツールを読み込む前に呼んだとき、入力のスキーマを返す MCP のツールのエラーの改善
- 【macOS・Windows】[Permissions, Platforms] 作業ディレクトリの外のパスの拒否で、中のパスと大文字小文字だけが違うときに、その綴りを示すメッセージの改善
- [Settings] ネットワーク上のホームディレクトリ・ファイルシステムでの `~/.claude.json`・設定ファイル・保存したログインの保存と読み込みの改善（消えたり空になったりしにくく、構成ファイルが無いと誤って報告されたら見直す）
- 【Windows】[Settings, Platforms] ほかのプログラムが開いているファイルを長めに待ち、保存中の強制終了で `~/.claude.json` が空になりにくくなる設定の保存の改善
- [Context] Claude が読む表を短く保つ、ターミナルの `/context` の改善（各一覧は大きい順に 10 行、必要時に読み込む MCP のツールは呼ばれるまでサーバーごとに 1 行）
- [UI] ヒントや `/stats`・`/model`・`/sandbox` の詳細、拒否した操作のメッセージなど、薄い灰色の補助の文字のコントラストの改善
- [UI] ターミナルでしか効かない「press 2」ではなく「try again」と案内する You should know のトーストの改善
- [CLI, Sessions] 完全に削除できなかったフォルダーを再試行し、残ればエラーとして報告する `claude purge` と古いセッションの片付けの改善
- [CLI] リリースの検証中の短いネットワークの失敗を、次の確認を待たずにすぐ再試行する自動更新の信頼性の改善
- [CLI, Sessions] 終了時の「Resume this session with」のヒントで、起動時のフラグ（`--chrome --debug` など）を `--resume` の前に繰り返す改善
- [CLI] デザインシステムが Claude に移ったことを先に伝え、アップロードで失敗する前に止まる `/design-sync` の改善
- [Artifacts] 存在しない文書を更新しようとしたときと、拒否された書き込みの繰り返しでサービスが一時停止したときの、アーティファクトのデータベースのエラーの改善
- [Computer use] 短い切断の後、セッション自身のブラウザーが戻るのを最大 6 秒待ってから別のブラウザーを選ぶ Claude in Chrome の改善
- [Computer use] Claude in Chrome の `javascript_tool` の 60,000 文字までの結果を、ファイルに保存せず会話に残す改善
- [Remote Control] 一時停止やスリープの後にリモートのセッションが再接続する速さの改善
- [Remote Control] アプリが名前を付けないときのフォークの名前の改善（長い名前でも「(fork)」の末尾を保ち、フォークのフォークは「Name (fork 2)」）
- [Web, Remote Control] クラウドと Remote Control のセッションでの Create PR の失敗のメッセージで、Try again ではなく理由か GitHub へのリンクを示す改善
- 【macOS】[Tools] Bash ツールが macOS の組み込みの `/bin/bash` で動くときの、git のコミットとプルリクエストの作成の信頼性の改善
- [Usage, Web] プランの上限を表示できないとき、claude.ai の Settings → Usage へのリンクを示すクラウドのセッションの `/usage` の改善
- [Usage] 利用上限のメニューの「Ask your admin for more usage」で、1 回の操作で要求を送る改善

</details>

<details><summary>細かな改善・VS Code（3 件）</summary>

- 【拡張機能】[Plugins] plugin の marketplace を削除するときの確認で、その時点でインストールされている plugin を確かめる改善
- 【拡張機能】[Tools, Chat UI] 大きなワークスペースでのチャットのパネルの診断ツールの改善（問題の無いファイルを省き、JSON を詰めて返し、最小の重大度を任意で受け付ける）
- 【拡張機能】[Auth] サインインの状態の確認が失敗したとき、Claude Code が出力した内容をサインイン画面に表示する改善

</details>

<details><summary>bug fix・ターミナル（118 件）</summary>

- [Models] `opus-5-5` のように打ち間違えたモデル名で、意図したモデルを提案せずに Claude Code の更新を促す問題の修正
- 🔌 [Models, Settings] 既定のモデルの `[1m]`・ほかのリージョン・日付の無い綴りで、`DISABLE_PROMPT_CACHING_OPUS`・`DISABLE_PROMPT_CACHING_SONNET` が効かない問題の修正
- [Skills] `/claude-api` の skill が、Console の Web の設定は Managed Agents のセッションに効かないと説明する問題の修正（資格情報と権限の例も厳密に）
- 🧩 [Skills] ディスクに書けないとき、claude.ai から同期した skill が失われるか 10 分ごとに再ダウンロードされる問題の修正
- 🧩 [Hooks, Web] 一部のクラウドのセッションで、`Setup` の hook が `CLAUDE_ENV_FILE` に書いた変数が Bash ツールに届かない問題の修正
- 🧩 [Plugins] 新しいバージョンの plugin が加えた依存を、`claude plugin update`・`/plugin` の「Update now」・バックグラウンドの自動更新がインストールしない問題の修正
- 🧩 [Plugins] plugin が提供する `subagentStatusLine` のコマンドで `${CLAUDE_PLUGIN_ROOT}` が置き換えられない問題の修正（plugin 自身のスクリプトを参照できる）
- [MCP, Sessions] `--resume` の後、claude.ai のコネクタでの長い MCP のツールの呼び出しが結果を報告しないことがある問題の修正
- [MCP, CLI] `claude mcp add` と `remove` がロックを取らずに構成を書く問題の修正（ロックを待つか 1 で終わる。ほかのジョブの保存で置き換わることはまだある）
- [MCP, Web] クラウドのセッションの `/mcp` がモデルの使えないツールまで数える問題の修正（サーバーの行に使えるツールの数を表示）
- 🧩 [MCP] 古いハンドシェイクの MCP サーバーが接続に失敗するか空の結果を返す問題の修正（新しいサーバーにしか使わない拡張を宣言していた）
- 🧩 [MCP, Web] 同期した plugin が同じサーバーを含むとき、クラウドのセッションで動いている claude.ai のコネクタを、Claude が認可が必要か失敗したと言う問題の修正
- [Subagents] サブエージェントの報告を verbose モードの外で展開したとき、内部の目印と出どころの注記が出る問題の修正
- [Subagents, Context] コンパクションの後、自分で始めても引き継いでもいないバックグラウンドのエージェントの完了の通知を待つよう、サブエージェントに伝える問題の修正
- [Subagents] バックグラウンドのエージェントの後からの報告が黙って失われる問題の修正（拒否されたことと、求め方を通知で伝える）
- [Subagents] 削除したエージェントチームの受信箱が teammate の遅れたメッセージで作り直される問題と、作り直した teammate が以前の終了の承認でチームから外される問題の修正
- [Subagents, UI] プロンプトの入力を消すために押した Ctrl+C が、実行中のすべてのバックグラウンドのエージェントを止める問題の修正
- 🛡️ [Subagents, Auto mode] リードのセッションが手動のモードのとき、tmux や iTerm2 のペインのエージェントチームの teammates が auto モードで始まる問題の修正
- 🧩 [Mods] `.claude/skills` の mod のホットリロードが、現れてすぐ削除されたファイルと、その復帰を見落とす問題の修正
- 🧩 [Mods, Web] クラウドのセッションで mod の質問に答えずに 3 つのメッセージを入力すると、そのセッションの mod のホットリロードが切れる問題の修正
- 🧩 [Workflows] 利用上限の後に再開した workflow が、終わったエージェントを再実行する問題の修正
- [Permissions] `timeout 30 rg foo` のように単純な `timeout DURATION` で包んだ読み取り専用のコマンドで、不要な権限の確認が出る問題の修正
- 【Windows】[Permissions, Platforms] ネイティブのパスの参照に失敗する一部のボリュームで、すべてのツールの呼び出しが拒否される問題の修正（作業ディレクトリの確認でフォルダーの同一性を比べる）
- 🛡️ [Permissions] 引用符で囲んだ語を含むコマンドを、Bash の deny・ask ルールが取りこぼす問題の修正
- 🛡️ [Permissions] accept-edits モードと auto モードで、`sed` のコマンドが権限の確認を飛ばすことがある問題の修正
- 🛡️ [Permissions] 細工した環境変数の接頭辞でコマンドの一部を権限の確認から隠せる、Bash の権限の迂回の問題の修正
- 🛡️ [Permissions, UI] メッセージを送った直後や、遅れて出た権限の確認の前に打ったキーで、その確認に答えてしまう問題の修正
- [Auto mode, Permissions] 権限ルールや `autoMode` の設定がとても大きいとき、auto モードが理由を示さずに操作を拒否する問題の修正（理由を示し、`autoMode` の deny ルールが無ければターミナルで確認を求める）
- [Auto mode, Artifacts] クラウドのセッションの auto モードで、Artifact ツールのアップロード・データベースへの書き込み・outputs フォルダーを通した保存のたびに承認で止まる問題の修正
- 🧩 [Auto mode] クライアントがモデルの変更と auto モードの要求を続けて送ったとき、auto モードが誤って拒否される問題の修正
- 🔌 [Auto mode, Network] サーバー側のレビューがセッションに届いていないのに、`/status` が「Auto mode server: Enabled」と表示する問題の修正（LLM gateway が落とす場合など）
- 🛡️ [Sandbox] worktree を作るときのサンドボックスの脱出の問題の修正
- [Settings] Claude Code が設定ファイルを書いた数秒以内や、起動の直後の 1 秒ほどに行った設定ファイルの編集が効かない問題の修正
- [Settings] 従来の名前のまま残った設定ファイルが警告なしに設定を隠す問題の修正（ホームに設定ファイルが 2 つあれば、どちらを使うかを stderr に表示）
- [Settings] 読み取り専用のフォルダーやバインドマウントしたファイルへの保存の途中でディスクがいっぱいになると、`~/.claude.json`・設定・編集したファイルが空や途中までになる問題の修正
- [Settings] 壊れた・空の `~/.claude.json` の扱いの問題の修正（非対話の起動で既定値に置き換えず、バックアップの無い空のファイルを破損と報告せず、復元のコマンドが空のバックアップを示さない）
- 🛡️ [Settings, Auth] 共有のネットワーク上のホームディレクトリで構成ファイルを更新できないとき、`/logout`・`claude auth logout`・`claude mcp remove` が成功と報告し、信頼・同意・MCP の設定の変更が黙って落ちる問題の修正
- [Sessions, Subagents] `/clear` が、動き続けるバックグラウンドのエージェント・teammates・workflow の実行中のコマンドと、バックグラウンドのエージェント・teammates のフォアグラウンドのサブエージェントを止める問題の修正
- [Sessions] 権限の確認を待つバックグラウンドのセッションに、エージェントビューから返答を送れたように見える問題の修正（返答は入力欄に残り、セッションを開いて答えるよう案内する）
- [Sessions] 同じディレクトリの複数のエージェントビューで、終了時にほかのビューの下書きを消す問題と、更新のための再起動の後にほかのビューの入力が戻る問題の修正
- [Sessions] エージェントビューのプレビューで、長いコマンド・結果・状態の行が省略記号なしに切れ、承認待ちのコマンドから `**`・バッククォート・タグが落ちる問題の修正
- [Sessions] 新しい名前をトランスクリプトに保存できなかったとき、`/rename` が成功とだけ報告する問題の修正
- [Sessions] 形の崩れたツールの呼び出しの再試行が尽きた後、`--continue` で以前の会話が失われることがある問題の修正（最近のバージョンでの退行）
- [Sessions] 再起動したセッションが、API のエラーで失敗したメッセージを、その後ろで待つ新しいメッセージより先に送り直す問題の修正
- [Sessions] 大きな画像を読んだ直後やツールの呼び出しを再試行した直後に再起動したセッションが、中断したターンを落とす問題の修正
- [Sessions, Web] タイトルの生成中に新しいメッセージか Stop が来ると、クラウドと SDK のセッションでタイトルが失われる問題の修正
- [Sessions] `--setting-sources` を使う実行など、一部の実行が片付けを省くマシンで古いトランスクリプトが片付かない問題の修正
- [Sessions] 再開したセッションが、Claude が既に知っているファイルの変更を再び伝える問題の修正
- 【macOS】[Sessions, UI] エージェントビューから開いたセッションで、tmux 上の Ghostty で Cmd+クリックでリンクが開かない問題の修正
- 🛡️ [Sessions, Permissions] plan モードで中断したターンを、セッションが別の権限モードで再開したときに `CLAUDE_CODE_RESUME_INTERRUPTED_TURN` が再実行する問題の修正
- 🛡️ [Sessions, Permissions] バックグラウンドのセッションがアップグレードや終了のとき、直前の権限モードの変更を失うことがある問題の修正
- [Context] `/context` が以降のターンでも毎回、図の全体を Claude に送る問題の修正（Claude は表だけを読む）
- [Context] アイドル時のコンパクションが、要約ではない返答で会話を置き換える問題の修正
- [Context] とても大きな CLAUDE.md が前回の送信から変わったセッションで、自動のコンパクションの後に「Prompt is too long」になる問題の修正
- [Context] コンパクションが自身の要求を短くしなければならなかったとき、とても長い会話が以前の要約を失う問題の修正
- [UI] 先頭に空白・タブ・改行を付けて入力したスラッシュコマンドが、実行されずに文として Claude に送られる問題の修正
- [UI] スクリーンリーダーのモードで質問に「Other」の答えを入力しているとき、Ctrl+G で外部のエディターが開かない問題の修正
- [UI] `/status` と auto モードの請求の通知のヘルプのリンクが、折り返すとアドレスの一部しか開かない問題の修正
- [UI] バックグラウンドのシェルの詳細のダイアログを開いている間、実行時間が更新されない問題の修正
- [UI] スクリーンリーダーのモードで、実行中のサブエージェントの経過時間とトークン数を変わるたびに読み上げる問題の修正
- [UI] レポートの送信中に /feedback が「Enter to confirm」と表示する問題の修正
- [CLI] ほかのユーザーが所有する動作中の Claude Code のプロセス（`sudo claude` で残ったものなど）を、バージョンの片付けが終了済みと扱い、そのバイナリを消しうる問題の修正
- [CLI] 要求が 404 で失敗したとき、`/design revoke` が成功と報告する問題の修正
- [CLI, Sessions] セッションの多いプロジェクトで、リンクしたセッションが最初のページより古いとき、`claude --from-pr` が「No conversations found」と報告する問題の修正
- [CLI] どれか指定せずに削除を頼むと最新の `/team-onboarding` のガイドを消す問題と、サーバーが削除を拒んでも削除したと言う問題の修正
- [Scheduled tasks, MCP] クラウドのセッションの scheduled tasks が、memory という名前のコネクタを黙って落とす問題の修正（その名前に短い接尾辞を付けてマウントする）
- [Scheduled tasks] 作成・更新の後の `/schedule` の結果に、クラウドの scheduled tasks の次の実行時刻とリンクが無い問題の修正
- [Scheduled tasks] scheduled tasks をオフにした後、保存済みの scheduled tasks を一覧・削除できない問題の修正
- [Artifacts] データベースの無いアーティファクトにデータベースの呼び出しを送り直す問題の修正（再公開で直るかをエラーで伝える）
- [Artifacts] フォルダー（`out_dir`）に保存するアーティファクトのデータベースの読み取りが拒否されることがある問題の修正
- [Artifacts] 自分のアーティファクトが 200 以上あるとき、`/artifacts` と Artifact ツールの共有の一覧に共有のアーティファクトが出ない問題の修正
- [Computer use] 操作の途中で接続が切れたとき、Claude in Chrome が拡張機能を未接続と報告する問題の修正（操作が実行済みかもしれないときは、繰り返す前にページを確かめる）
- [Remote Control, Usage] セッションの外で利用上限が解除された後も、Remote Control のセッションがほかのデバイスで「Limit reached」と表示し続ける問題の修正
- [Remote Control] Claude が 1 つのファイルを送ったとき、Claude の iOS アプリでファイルのカードが出ないことがある問題の修正
- [Remote Control, CLI] 初回の質問に答えが無いとき `claude remote-control` が理由を示さず 0 で終わる問題（理由を示して 1 で終わる）と、改行の無いパイプの `y` を無視する問題の修正
- [Remote Control] 接続に失敗した後、`/remote-control` がセッションを使用可能と表示する問題の修正
- [Remote Control] セッションの作業フォルダーが無いときの、誤解を招く「spawn error: ENOENT」の問題の修正（フォルダーの名前を示す）
- [Remote Control] 同じリポジトリを並べてチェックアウトしたとき、環境のメニューの Remote Control の行が同じに見える問題の修正（それぞれのフォルダーの名前を表示）
- [Remote Control, Permissions] claude.ai とモバイルアプリで、同時に出た 2 つの権限の確認の 2 つ目にファイルのパスやコマンドが出ない問題の修正
- [Remote Control] `disableRemoteControl` の設定で Remote Control がオフのとき、`/remote-control` がその旨ではなく「Unknown command」と答える問題の修正
- [Remote Control] `claude remote-control` を再起動した後、前のメッセージから 1 分以内に送ったアイドルのセッションへの次のメッセージに答えない問題の修正
- 🧩🛡️ [Remote Control, Mods, Permissions] Remote Control と SDK のホストが、mod のツールの呼び出しに「don't ask again」を出す問題の修正
- 🏛️ [Remote Control, Self-hosted runner] 更新やバージョンの片付けで動作中のプロセスのバイナリが消えた後、`claude remote-control` のホスト・バックグラウンドのデーモン・self-hosted runner が新しいセッションを始められない（`spawn ENOENT`）問題の修正
- [Web, Permissions] クラウドのセッションの `/permissions` が使えないとだけ返す問題の修正（セッションのルールの場所と変え方を伝える）
- [Web, Sessions] Claude Code on the web で、`/clear` の後も動くバックグラウンドのタスクが、ほかのタスクが始まるか終わるまで一覧から消える問題の修正
- [Web] モバイルと Web のクラウドのセッションで、隠しのコマンドがスラッシュコマンドのメニューに出る問題の修正
- [Web, Subagents] クラウドのセッションで待機中のメッセージの Send now が、実行中のバックグラウンドのエージェントを止める問題の修正
- [Web, MCP] クラウドのセッションの再起動の後、承認したコネクタのツールが使えなくなったことが Claude に伝わらない問題の修正
- [Web] サービスが数分間アップロードを拒むと、クラウドのセッションがターンの途中で止められる問題の修正
- [Web] ツールの呼び出しで応答が切れたときや、拒否された画像・文書を取り除いた後、iPhone のアプリがクラウドのセッションのターンを動作中なのに終了と表示する問題の修正
- [Web] クラウドのセッションで GitHub Actions のログを読めない問題の修正（`gh run view --log` と `gh api` のログの要求で、たいていの環境でログを取得）
- 🛡️ [Web] すでに秘密情報のあるホストにネットワークの秘密情報を加えると黙って置き換える問題の修正（Add secret のフォームが拒み、既存の秘密情報を示す）
- 🛡️🏛️ [Web, Self-hosted runner, Permissions] self-hosted runner やクラウドのセッションの再起動の後に承認したシェルのコマンドが、尋ねたフォルダーではなく開始フォルダーで動く問題の修正（そのフォルダーに入れなければ実行しない）
- 【Linux】[Platforms] ネットワークファイルシステム（NFS・SMB・Lustre など）上のプロジェクトで、起動時にすべてのファイルを列挙する問題の修正
- 【Windows】[Platforms] Claude Desktop が始めたのではないセッションで、セッションのスクラッチパッドなどの一時パスがプロジェクトのパスの長さとともに伸び、そこに複製したリポジトリが 260 文字のパスの上限に当たる問題の修正
- [Checkpoints] `/branch` より前のチェックポイントにコードを戻すとき、`/rewind` が「No files were restored」で失敗する問題の修正
- 🛡️ [Checkpoints] `/rewind` がディレクトリのシンボリックリンクを通してファイルを復元・削除できる問題の修正
- [Tools] 上書きするファイルを読めないとき、Write がターンを拒否として終える問題の修正
- [Tools] すぐに終わるバックグラウンドの Bash のコマンドが、完了と報告されながら出力を失う問題の修正
- [Tools, Diffs] コマンドが終わる直前に書いたファイルが、Bash ツールの変更ファイルの diff から漏れる問題の修正
- [Tools] WebFetch が claude.ai の共有チャットのリンクを空のページと説明する問題の修正（共有チャットは読めず、会話を貼り付けるよう伝える）
- [Tools] Claude が PushNotification の呼び出しで status のフィールドを省いたとき、通知が重複する問題の修正
- [Tools] 20 枚を超える画像のリクエストで大きすぎる画像のエラーが常に 2000px の上限と表示する問題の修正（API の上限を表示する）
- [Tools] PDF 自身のメタデータで、Read と @ メンションがページ数を少なく数えうる問題の修正
- [Tools] 検索が時間の上限に達したとき、Claude が Grep と Glob の途中までの結果を完全なものとして扱う問題の修正
- [Tools, Sessions] ツールをオフにしていて前の呼び出しが失敗した後、再開したセッションで Claude が組み込みのツールを使わないことがある問題の修正
- [Tools] 止めたシェルのコマンドの子プロセスに SIGTERM が 2 回送られることがあり、一部のプログラムが後始末を飛ばしうる問題の修正
- 【macOS】[Tools, Platforms] 多くの Bash のコマンドを動かしている macOS のセッションが、メモリーが増えながら止まる問題の修正
- 🛡️ [Tools] 権限の確認を開いている間にノートブックが変わったとき、`NotebookEdit` が違うセルを変える問題の修正
- [Auth] 401 で失敗し続けるリクエストが再試行のたびにログインを更新し、ほかのセッションにも 401 を起こす問題の修正
- [Auth] `/login` の成功画面で Enter を押した後、約 0.5 秒止まる問題の修正（ダイアログをすぐ閉じ、ログイン後の更新はバックグラウンドで行う）
- [Auth] 同じホームで別のターミナルやホストが同じアカウント・組織にサインインし直すと、ジョブが `Not logged in` で終わる問題の修正
- [Auth, CLI] `claude plugin` のコマンドと `claude auth status` が、時間のかかるトークンの更新を保存する前に終わり、次の実行でサインアウトすることがある問題の修正
- [Auth] ネットワーク上のホームディレクトリにデータの空きは無いが新しいファイルは作れるとき、保存したログインが空のファイルに置き換わる問題の修正
- [Auth, Network] 地域やネットワークによるブロック（HTTP 403）をサインインの失敗と表示する問題の修正（ブロックを説明する）
- [Usage, Subagents] バックグラウンドのサブエージェントが動いている間、「Now using usage credits」の通知が約 30 秒ごとに出直す問題の修正
- [Diffs] `HEAD` という名前のファイルかフォルダーがあるとき、`/diff` と claude.ai・モバイルアプリのセッションの diff が表示できない問題の修正
- [Diffs] 64 回以上のターンでファイルを編集したセッションで、`/diff` のペインが空で開く問題の修正

</details>

<details><summary>bug fix・VS Code（16 件）</summary>

- 【拡張機能】[Models] テレメトリーがオフのとき、`ultrathink` がそのターンの effort を上げず、虹色の表示も出ない問題の修正
- 🛡️ 【拡張機能】[Permissions, Sessions] ウィンドウの再読み込みの後、Claude が承認していない計画を実行する問題の修正（plan モードで中断したステップは、別の権限モードで戻ったとき通知付きで止まる）
- 【拡張機能】[Sessions] 削除したセッションのファイルが、拡張機能でそのセッションの名前を変えたときに戻る問題の修正
- 【拡張機能】[Sessions] フォークした会話でメッセージが落ちる問題の修正（並列に実行したツールの呼び出しが 1 つしか残らず、コンパクションが残した最後のメッセージが失われていた）
- 【拡張機能】[Web, Chat UI] 拡張機能の Web のタブから開いたクラウドのセッションで、`/clear` や入力したプロンプトの Retry・Edit で消したターンが戻る問題の修正
- 【拡張機能】[Voice] `claude-vscode.toggleDictation` のコマンドが、開いているすべての Claude のビューで音声入力を始める問題の修正（使っているビューだけで動き、2 回目で止まる）
- 【拡張機能】[Auth] 地域やネットワークでリクエストがブロックされたときに、サインイン画面が開く問題の修正
- 【拡張機能】[Chat UI] 50,000 文字を超えるプロンプトが黙って切れる問題の修正（プロンプトは通知付きで入力欄に残り、上限を超える貼り付けは通知付きで拒否する）
- 【拡張機能】[Chat UI] アンケートや「Report a problem」のボタンのクリックで、書きかけのプロンプトが送られる問題の修正
- 【拡張機能】[Chat UI] ドロップした項目のパスにとても長い「/」の並びがあるとき、チャットのパネルが固まることがある問題の修正
- 【拡張機能】[Chat UI] 閉じていない `$$` の数式の囲みが続く返答の受信中に、チャットのパネルが遅くなる問題の修正
- 【拡張機能】[Chat UI] チャットのパネルのエラーのバナーで、長い語が閉じるボタンを見えない所へ押し出す問題の修正
- 【拡張機能】[Chat UI] Claude の起動が間に合わなかったときにメッセージが失われる問題の修正（エラーを出す前にもう 1 度 Claude を起動する）
- 【拡張機能】[Chat UI] Account のパネルでプラン名の 2 語目が小文字で表示される問題の修正
- 【拡張機能】[Chat UI] Claude のタブのファイルのリンクが、別のエディターのグループではなくチャットの上に開く問題の修正
- 【拡張機能】[Chat UI] `chat.fontSize` を大きくしても、Claude のパネルの添付のチップ・メニュー・バナー・ダイアログが小さいままの問題の修正

</details>

### 🧩 チームでの Claude Code 活用推進に関する観点

#### 追加

- → 「セキュリティの観点」の「Agent SDK の hook のコールバックに新しい値 `onFailure: "block"` が加わり、失敗したコールバックが操作を通さずにブロックできる。」

#### 細かな改善と bug fix

<details><summary>細かな改善（1 件）</summary>

- [CLI, SDK] `claude -p`・SDK のアプリなどの無人の実行で、変わっていない `~/.claude.json` を毎回書き直さない改善

</details>

<details><summary>bug fix（15 件）</summary>

- [Models, Settings] アプリが先に始めてからプロジェクトで開くセッション（Desktop の Code タブの新しいセッションなど）で、プロジェクトの `effortLevel` の設定が無視される問題の修正
- [Skills, CLI] 失敗したカスタムのスラッシュコマンドや Claude だけが呼べるものが、`claude -p` と SDK のセッションで何も出力しない問題の修正
- [Plugins] 呼んではいけないツールに対し、`claude plugin eval` の警告が決して通らない `max: 0` を提案する問題の修正
- [Plugins] `claude plugin marketplace add` が拒む独自の名前の marketplace のファイルを、`claude plugin validate` が通す問題の修正
- [Plugins, CLI] コマンドを登録する plugin が多いヘッドレスのセッションで、メモリーの使用が多く起動が遅い問題の修正
- [MCP] バージョンの確認で終わる stdio の MCP サーバーを起動のたびに確認し直す問題の修正（自分の理由で 3 秒以内に終わるサーバーは、7 日間古いハンドシェイクに固定）
- 🔌 【Bedrock】[MCP, Providers] stdio の MCP サーバーの env の設定で `AWS_BEARER_TOKEN_BEDROCK` を空にしたとき、空の値を渡す問題の修正（変数を未設定にし、サーバーがマシンの AWS の資格情報を使える）
- [Mods, SDK] mod が `turn.step` を hook しているとき、API のエラーや停止で途切れた返答を、`claude -p`・Agent SDK・ヘッドレスの実行が成功として報告する問題の修正
- [Settings, CLI] `claude -p` だけを動かすホームで、保持期間の片付けが `~/.claude.json` のバックアップを残さない問題の修正（最後の正常なバックアップを消す前に新しく取る）
- [Sessions] ヘッドレスのセッションで、モデルの変更の直後に送ったメッセージが Stop の後も動き続ける問題の修正（待機中のメッセージと同じく取り消すか止める）
- 🛡️ [Sessions] アイドルの非対話のセッションが終わるとき、削除したセッションのトランスクリプトを最後のプロンプト付きで作り直す問題の修正（再掲）
- [CLI, Auto mode] 安全の確認が使えずに auto モードで操作が拒否されたとき、`claude -p` が 0 で終わる問題の修正（テキストと JSON の出力では 1 で終わる）
- [CLI, MCP] MCP サーバーが無いとき、プロンプト付きの `claude -p --resume` が保留中のツールの呼び出しを失う問題の修正（1 で終わり、呼び出しを保ち、以降の入力を拒否する）
- [CLI] ディスクかクォータがいっぱいでトランスクリプトや ~/.claude.json の書き込みを失ったとき、`claude -p` が 0 で終わる問題の修正（エラーを表示し、text と json の出力では 1 で終わる）
- [SDK] SDK のクライアントに送る情報のメッセージから文が落ちることがある問題の修正
- [SDK] ディスクがいっぱいのとき、Agent SDK のホストが失敗した実行のエラーのメッセージではなく、汎用の終了コードのエラーを受け取る問題の修正
- 🛡️🏛️ [Self-hosted runner, Hooks] self-hosted runner で `--trust-workspace false` のとき、リポジトリの設定ファイルと skill の hook も動かないように修正（再掲）

</details>

### 🛡️ セキュリティの観点

#### 追加

- 🧩 [SDK, Hooks] Agent SDK の hook のコールバックに新しい値 `onFailure: "block"` が加わり、失敗したコールバックが操作を通さずにブロックできる。

#### 仕様変更

- 🏛️ [MCP, Enterprise] `deniedMcpServers` の URL のエントリが、upstream の URL が一致する Anthropic 提供のサーバーと、クラウドのセッション・self-hosted runner のコネクタもブロックするように変わる。 **参考:** それ以外のコネクタは名前で拒否する。

#### 廃止

- 🏛️ [Self-hosted runner] self-hosted runner のセッション終了時のデバッグログのアップロードを廃止し、失敗したセッションのログは `--remove-session-state` を設定しない限り runner のホストに残る。

#### 細かな改善と bug fix

<details><summary>bug fix（2 件）</summary>

- 🏛️🔌 [Auto mode, Enterprise] gateway の URL が managed settings にだけあり、サーバーが管理する設定を取得できないとき、LLM gateway の背後で managed settings の `CLAUDE_CODE_AUTO_MODE_SERVER=1` が無視される問題の修正（再掲）
- 🧩 [Sessions] アイドルの非対話のセッションが終わるとき、削除したセッションのトランスクリプトを最後のプロンプト付きで作り直す問題の修正
- 🧩🏛️ [Self-hosted runner, Hooks] self-hosted runner で `--trust-workspace false` のとき、リポジトリの設定ファイルと skill の hook も動かないように修正

</details>

### 🏛️ チームでの Claude Code 利用統制に関する観点

#### 追加

- [Usage, Gateway] Claude apps gateway の背後で支出の上限の無い開発者の `/usage` に、今日・今週・今月の支出を新たに表示（gateway がこのバージョン以降のとき）
- [Gateway, Usage] 複数のグループに属する開発者の支出を、どのグループの共同予算から先に払うかを決める新しい設定 `admin.pooled_conflict_rule`・`admin.pooled_priority_order` が Claude apps gateway に加わる。
- [Gateway, Auth] Claude apps gateway のブラウザーの確認ページと Claude Code のサインイン画面に、運用者が決めたメッセージを出す新しい任意の設定 `login_notice` が加わる。
- [Gateway] Claude apps gateway の運用ログを、`severity`・`time`・`message` を持つ JSON で出す `CLAUDE_GATEWAY_LOG_FORMAT=json` が加わる（ログの収集側がフィールドから重大度を読めるように）。
- [Gateway, Models] あるポリシーが名前で挙げたカスタムのモデル ID を別のポリシーの `availableModels` も許可しているとき、Claude apps gateway の起動時に新たに警告を表示
- [Gateway] `desktopHome` の無いポリシーが `coworkTabEnabled: false` か `chatSessionRetentionDays` に頼っているとき、Claude apps gateway の起動時に新たに警告を表示（Claude Desktop の11月10日の変更に先立つもの）
- [Gateway] Claude apps gateway の起動時に、次の場合の警告を新たに表示
  - AWS GovCloud とほかの upstream を混ぜた upstream
  - gateway の環境にある base URL の変数
- [Self-hosted runner] self-hosted runner の orchestrator の spawn-runner の hook の環境に、Anthropic が要求を送った理由（`runner_lost`・`resumed` など）を示す新しい変数 `CLAUDE_RUNNER_SPAWN_REASON` が加わる。
- [Self-hosted runner] self-hosted runner で `--release-idle-session-min` が値の無い最後の引数のとき、または値が空白だけのときに、起動時に新たに警告を表示
- [Telemetry] OTel のメトリクス・イベント・スパンに、新しい属性 `anthropic.plan`・`anthropic.seat_type`・`anthropic.provider`・`anthropic.custom_base_url` が加わる。
- [Gateway, Usage] Claude apps gateway の新しいコストのレポート
  - 管理 API に `GET /v1/organizations/analytics/cost` が加わり、期間の支出を合計・開発者ごと・日ごと・IdP のグループごとに読める。
  - `admin:` を設定した gateway で、開発者ごとの IdP のグループを毎日記録し、`admin.identity_retention_days` の間保持
- 【Bedrock】[Gateway, Providers] managed settings がヘッダーで Amazon Bedrock の guardrail を指定し、どの `bedrock` upstream も `guardrail` を設定していないとき、Claude apps gateway の起動時のログに新たに警告を表示（gateway はそのヘッダーを転送しない）
- → 「LLM Gateway 基盤運用の観点」の「Claude apps gateway の `mantle` の upstream に、別の AWS アカウントのロールを使い、開発者ごとに AWS のコストを割り当てるための新しい設定 `assume_role` が加わる。」

#### 仕様変更

- [Self-hosted runner] self-hosted runner の `CLAUDE_RUNNER_CHECKOUT_PATH` で、セッション内の各リポジトリが専用のフォルダーを持つように変わる（使用済みの名前には `-2`、`-3` などを付ける）。
- [Web, Enterprise] 管理の設定の、組織の環境のダイアログを個人のダイアログと同じ短いレイアウトに変え、各節を行から開き、保存していない入力があれば閉じる前に確認するように変わる。

#### 細かな改善と bug fix

<details><summary>細かな改善（7 件）</summary>

- [Web, Self-hosted runner] self-hosted の環境でのセットアップの停滞の警告で、リンクが組織の既定の環境か、動いている runner のある環境を優先し、その名前を示す改善
- [Gateway] 失敗した upstream の呼び出しについての警告が、プロバイダーだけでなく upstream の名前も示す Claude apps gateway の改善
- [Gateway, Usage] 支出の上限に達したときのエラーを「spend limit reached · resets Dec 1」とし、`admin.blocked_message` があれば続けて表示する Claude apps gateway の改善
- [Gateway, Network] `listen.trusted_proxies` についてのログのヒントで、接続元のアドレスを自分で `X-Forwarded-For` に加えるプロキシだけを挙げるよう案内する Claude apps gateway の改善
- [Gateway, Network] 必須の Claude apps gateway に届かないときの起動時のエラーで、サインインではなくネットワークを示し、gateway の TLS 証明書を検証できないときはその旨を伝える改善
- 🔌 【Bedrock】[Gateway, Providers] Amazon Bedrock で AWS の CountTokens が失敗したときの警告で、501 の後は gateway でなく Claude Code が数えると伝え、AWS がアクセスを拒否したときだけ IAM を示す Claude apps gateway の改善（再掲）
- 【VS Code 拡張】[Auth, Gateway] Claude apps gateway の背後での「not signed in」のメッセージを、エラーの見た目にし、Sign in のリンクを付ける改善
- [Self-hosted runner, Network] self-hosted runner とそのセッションの、サーバーのエラーと応答の無い接続からの回復の改善（501・529 以外の 5xx の後や、ハートビートに応答が無い後に、新しい接続を開く）

</details>

<details><summary>bug fix（15 件）</summary>

- 🛡️🔌 [Auto mode, Enterprise] gateway の URL が managed settings にだけあり、サーバーが管理する設定を取得できないとき、LLM gateway の背後で managed settings の `CLAUDE_CODE_AUTO_MODE_SERVER=1` が無視される問題の修正（再掲）
- 🔌 [Terminal UI] サーバーが組織のフィードバックを拒否した後や、送れないサードパーティーの gateway で、Claude が作るフィードバック・アンケート・`/feedback` が出続ける問題の修正（再掲）
- [Scheduled tasks, Web] 新しい scheduled tasks が組織の既定の環境を無視する問題の修正（フォームは管理者が選んだ環境で始まる）
- [Gateway, Auth] Claude apps gateway のサインインが切れたターミナルが、gateway が拒否して `invalid_token` と記録するテレメトリーと managed settings の要求を送る問題の修正
- [Gateway, Usage] グループの共同予算が尽きた後、status line と `/usage` が開発者自身の支出の上限を 100% 使用と表示する Claude apps gateway の問題の修正
- 【Bedrock】[Gateway, Tools] どの upstream も Amazon Bedrock のとき、Claude apps gateway が Claude Desktop に、常に失敗する Web 検索のツールを提示する問題の修正
- 【Bedrock】[Gateway, Context] Claude apps gateway が Amazon Bedrock の「Input is too long.」のエラーを隠し、セッションがコンパクションせずに「upstream rejected the request」で毎ターン失敗する問題の修正
- [Telemetry, Network] クライアント証明書を求めるコレクターに、β版の詳細なトレースが `CLAUDE_CODE_CLIENT_CERT` を提示しない問題の修正
- [Telemetry, SDK] OpenTelemetry の `claude_code.session.count` のメトリクスが、使われなかった Agent SDK の `prewarm()` のプロセスを数える問題の修正（事前に始めたプロセスは使われたときに 1 回だけ数える）
- 🔌 [Telemetry, Network] プロキシの背後での OpenTelemetry の書き出しの問題の修正（`https://` の書き出しが送られない、拒否するプロキシへの接続の繰り返し、応答しないプロキシでの無期限の待ち。待ちは 10 秒か `OTEL_EXPORTER_OTLP_TIMEOUT` で最大 30 秒で打ち切る）（再掲）
- [Auth, Enterprise] 同じマシンの別のログインが保存した `allowedProviders` の一覧で、セッションが起動時に拒否される問題の修正
- [Auth, Enterprise] `forceLoginOrgUUID` のあるマシンで、許可された組織の `setup-token` のトークンが起動時に拒否される問題の修正
- 【VS Code 拡張】[Auth] 組織の設定がサインインを拒むウィンドウが、毎分バックグラウンドで新しい Claude Code のプロセスを始める問題の修正
- [Self-hosted runner] サーバーがモデルの利用権の更新を拒み続けるとき、self-hosted runner のセッションが説明なしに失敗する問題の修正（早めに再試行し、セッションに警告を出す）
- [Self-hosted runner] `--use-anthropic-git-proxy` か `--configure-git` で始めた self-hosted runner が、起動時の確認に失敗して終わる前に登録される問題の修正
- [Self-hosted runner, Sessions] 計画が承認待ちの間に再起動した self-hosted runner のセッションが、最近のターンや会話の全体を失う問題の修正
- [Self-hosted runner] セッションが新しい runner に移り、ターンが `CLAUDE_CODE_RESUME_INTERRUPTED_TURN_MAX_AGE_MS` より古いとき、中断したツールの呼び出しが Claude に見えない self-hosted runner の問題の修正
- [Self-hosted runner, MCP] セッションサービスが切り替えの保存を拒んだとき、オフにした MCP サーバーがセッションの別のマシンへの移動の後にオンに戻る self-hosted runner の問題の修正

</details>

### 🔌 LLM Gateway 基盤運用の観点

#### 追加

- 🏛️ 【Bedrock Mantle】[Gateway, Providers] Claude apps gateway の `mantle` の upstream に、別の AWS アカウントのロールを使い、開発者ごとに AWS のコストを割り当てるための新しい設定 `assume_role` が加わる。

#### 細かな改善と bug fix

<details><summary>細かな改善（1 件）</summary>

- 🏛️ 【Bedrock】[Gateway, Providers] Amazon Bedrock で AWS の CountTokens が失敗したときの警告で、501 の後は gateway でなく Claude Code が数えると伝え、AWS がアクセスを拒否したときだけ IAM を示す Claude apps gateway の改善

</details>

<details><summary>bug fix（9 件）</summary>

- 🧩 【Bedrock】[MCP, Providers] stdio の MCP サーバーの env の設定で `AWS_BEARER_TOKEN_BEDROCK` を空にしたとき、空の値を渡す問題の修正（変数を未設定にし、サーバーがマシンの AWS の資格情報を使える）（再掲）
- [Auto mode, Network] ベースの URL に設定した LLM gateway がサーバー側の安全の確認に 403 か 422 を返すとき、auto モードが毎ターン失敗する問題の修正（apiKeyHelper のある 403 は変わらない）
- 🛡️🏛️ [Auto mode, Enterprise] gateway の URL が managed settings にだけあり、サーバーが管理する設定を取得できないとき、LLM gateway の背後で managed settings の `CLAUDE_CODE_AUTO_MODE_SERVER=1` が無視される問題の修正
- [Sessions, Network] シェルで export した LLM gateway で始めたアイドルのバックグラウンドのセッションが、更新の後に gateway を外れることがある問題の修正
- 🏛️ [Terminal UI] サーバーが組織のフィードバックを拒否した後や、送れないサードパーティーの gateway で、Claude が作るフィードバック・アンケート・`/feedback` が出続ける問題の修正
- 🏛️ [Telemetry, Network] プロキシの背後での OpenTelemetry の書き出しの問題の修正（`https://` の書き出しが送られない、拒否するプロキシへの接続の繰り返し、応答しないプロキシでの無期限の待ち。待ちは 10 秒か `OTEL_EXPORTER_OTLP_TIMEOUT` で最大 30 秒で打ち切る）
- [Tools, Network] `CLAUDE_CODE_PROXY_RESOLVES_HOSTS` を設定し、マシンに DNS が無いとき、プロキシの背後で Monitor の WebSocket の監視が「could not resolve」で失敗する問題の修正
- [Network] `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` を設定したとき、TLS を検査するプロキシの背後で証明書のエラーが続く問題の修正（証明書の失敗の後、設定した API のホストと TLS のハンドシェイクだけを行う）
- [Network] `NODE_EXTRA_CA_CERTS` のファイルが空、PEM でない、または壊れた証明書で始まるとき、すべての接続が失敗する問題の修正（読める証明書を使い、stderr に警告を出す）
- [Network] 一部の TLS を検査するプロキシの背後で、ルート証明書の更新の後に API のリクエストが「unable to get local issuer certificate」で失敗する問題の修正

</details>
