---
作成日: 2026-12-03
対象週: Week 46（2026年11月8日〜2026年11月14日）
対象リリース: '[v2.1.321](https://code.claude.com/docs/en/changelog#2-1-321) 〜 [v2.1.325](https://code.claude.com/docs/en/changelog#2-1-325)'
出典: '[Claude Code changelog](https://code.claude.com/docs/en/changelog)'
---

# Claude Code 週次サマリ: Week 46（2026年11月8日〜2026年11月14日）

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

> [!IMPORTANT]
> Claude Fable 5.2（`claude-fable-5-2`）が加わり、既定の Fable モデルになる。コンテキストは 1M、価格は 100 万トークンあたり 8 ドル／40 ドル（キャッシュの読み取りは 0.20 ドル）。

### 追加

- 🧩 [Plugins] plugin マニフェストの新しいフィールド `engines["claude-code"]`
  - `plugin.json` に、plugin が対応する Claude Code のバージョンの範囲を書ける
  - 範囲の外の Claude Code では、その plugin を入れない・更新しない・読み込まない。
  - 入れるときと更新するときは、範囲に合う最新の plugin を選ぶ。
- 🏛️ [Code Mode] 新しいモード Code Mode（実験的・オプトイン）
  - Claude が JavaScript を書き、そのコードから自分のツールを呼び出す。
  - 有効にする手順と、組織として無効にする手順は公式ドキュメントの Code Mode のページにある。

### 仕様変更

- ⚠️🛡️🏛️ [Sandbox, Permissions] サンドボックスの中の Bash のコマンドが、既定で通常の権限の確認を通るように変わる。 **対応:** 確認なしで動かし続けるには `sandbox.autoAllowBashIfSandboxed: true` を設定する。managed settings でサンドボックスを有効にしている組織は、最も優先される managed の出どころに設定する。
- ⚠️🔌 [Context, Models] Claude Code が認識しないモデル ID で想定するコンテキストウィンドウが、200K から 1M に変わる。 **対応:** 200K のままにするには `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` を設定する。ウィンドウの小さいほかのベンダーのモデルを使うセッションでは、埋まる前に設定する。
  - 早めにコンパクションするには `/autocompact` を使う。
  - ウィンドウの小さいほかのベンダーのモデルでは、埋まると `/clear` まで毎ターン失敗することがある。
  - `CLAUDE_CODE_MAX_CONTEXT_TOKENS` が、`claude-` で始まる認識されないモデル ID（ゲートウェイの `claude-sonnet-latest` など）のコンテキストウィンドウも設定するように変わる。

## 破壊的変更

### 全員に関わる変更（1 件）

- ⚠️ 【VS Code 拡張】[Chat UI] プロンプトの候補（次に送るプロンプトの提案）が、ターミナルと同じ場面で VS Code 拡張にも出るように拡大。Tab で受け入れる。 **対応:** 止めるには、Claude Code の settings.json で `promptSuggestionEnabled: false` を設定する。

### 担当者に関わる変更（15 件）

- ⚠️🧩 [Mods] mod の `engine.create` への `*`・名前空間・否定の hook が、観察だけをするように変わる。 **対応:** `$` の名詞を足す・隠すには、`engine.create` を名前で hook する。
- ⚠️🧩 [Skills, Plugins] 入れ子の `.claude/skills` のフォルダーを読み込む範囲が狭まる。 **対応:** `--plugin-dir` の plugin の skill を使うには、plugin のフォルダーで Claude Code を起動する。
  - `--plugin-dir` の plugin の中: その上のフォルダーで始めたセッションからは読み込まない。
  - `~/.claude/plugins` の中: Claude がそこのファイルを扱っても読み込まない。
- ⚠️🧩 [Mods] ヘッドレスのセッションで、`.claude/skills` の mod のファイルが変わると読み込み直すように変わる。 **対応:** 止めるには `CLAUDE_CODE_PLUGIN_DIR_WATCH=0` を設定する。
- ⚠️🧩🛡️ [Scheduled tasks, Skills, Permissions] scheduled tasks と `/loop` が、`allowed-tools` か hook を宣言した skill を実行する前に確認を求めるように変わる。 **対応:** 無人で動かすには、`permissions.allow` に `Skill(name)` を足す。
- ⚠️🧩🛡️ [Hooks, Tools] `WorktreeCreate` hook のパスがプロジェクトの中のシンボリックリンクを通るとき、EnterWorktree が拒否するように変わる。 **対応:** hook に実際のパスを出力させる。
- ⚠️🛡️ [MCP, Permissions] MCP サーバーのサインインを完了するために Claude が使うツールが、bypass モードと auto モードでも確認を求めるように変わる。 **対応:** 確認できない場面（`dontAsk` モードなど）では、`/mcp` でサインインする。
- ⚠️🛡️ [Sandbox] Bash のサンドボックスの中で、`--global` も `--host` も付けない `glab config set` と、`glab config edit --local` が読み取り専用で失敗するように変わる。 **対応:** サンドボックスの外で実行する。
- ⚠️🛡️ [Sandbox] Bash のサンドボックスで、書き込めるフォルダーの中のシンボリックリンクを通した書き込みの許可（ほかの場所や存在しないパスへ向かうもの）を無視するように変わる。 **対応:** 書き込みの許可は実際のパスに与える。
- ⚠️🛡️ [Tools] `.git` フォルダーがリンクか、ハードリンクを含むチェックアウト（git-new-workdir の構成や `cp -al` のコピー）では、worktree の作成を拒否するように変わる。 **対応:** 普通の clone を使う。
- ⚠️🛡️ [Permissions, Tools] プロジェクトのものでも信頼したものでもないリポジトリでは、読み取り専用の git のコマンドも先に確認を求めるように変わる。 **対応:** 確認なしで動かすには、そのリポジトリを `additionalDirectories` の設定ではなく `--add-dir` で指定する。
- ⚠️🛡️🏛️ [Enterprise] managed settings の `policyHelper` が、ユーザーの設定と `--settings` のファイルから環境変数を受け取らないように変わる。 **対応:** 必要な値は、managed の `env` か起動するシェルで設定する。
- ⚠️🛡️🏛️ [Auth, Sessions] 名前付きの Anthropic プロファイルや、シェルの API キー・トークンを使うセッションが、バックグラウンドで別のサインインへ移る問題を修正し、移る操作は拒否して、使える方法を示すメッセージを表示するように変わる。 **対応:** 更新の間に開いていたセッションは開き直す。
- ⚠️🏛️ [Models] 保存されている Fable 5.1 のモデルの選択が、`fable` に移るように変わる。 **対応:** 元に戻すには `/model claude-fable-5-1` を使う。
  - Pro・Max のプラン: すぐに移る
  - Team・Enterprise のプラン: 組織が許可した時点で移る
- ⚠️🏛️ [Gateway, Providers] Claude apps gateway の Bedrock の upstream が、gateway の環境の `ANTHROPIC_*_BASE_URL` 変数を無視するように変わる。 **対応:** 別のエンドポイントを使うには、upstream に `base_url` を設定する。
- ⚠️🏛️🔌 [Network, Enterprise] 組織の設定とポリシーの取得のリクエストが、`ALL_PROXY` だけで設定したプロキシを使わないように変わる。 **対応:** これらの通信にプロキシが要るネットワークでは、`HTTPS_PROXY` を設定する。

## 観点別の変更

### Claude Code 利用者共通の観点

#### 追加

- [Remote Control, CLI] `claude remote-control` に新しいフラグ `--settings <file>` が加わり、起動するすべてのセッションに設定ファイルを当てられる。ファイルを変えたときは、`claude remote-control` を再起動するまで新しいセッションが始まらない。
- [Usage, Models] 利用クレジットが要るモデルで、利用クレジットがオフか使い切っているとき、新たに選択肢のメニュー（止める・利用クレジットに切り替える・アップグレード）が出る。
- [Artifacts] Artifact ツールのアセットのアップロードが、新たに `.docx` に対応
- [Diffs, Terminal UI] diff パネルとショートカットの案内に加わったヒント
  - diff パネルに `/diff to close` のヒントを表示
  - `?` のショートカットの案内に、パネルにフォーカスするキーと閉じるキーを表示
- [Permissions] 変数の値に `*` を含む Bash の allow ルール（`Bash(PORT=* npm run dev)` など）に、新たに起動時の警告が出る。
- [Settings] Perforce の設定があって `CLAUDE_CODE_PERFORCE_MODE` がオフのとき、起動時に 1 回だけ、この変数を案内する通知が新たに出る。
- [Subagents, Settings] サブエージェントの進捗の要約と、それを書くためのリクエストを止める環境変数 `CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES` が changelog に加わる（`1` で止まる。従来のバージョンから使えたもの）。
- [Web, Scheduled tasks] クラウドのセッションを消すと、そのセッションで動く scheduled tasks が止まるとき、削除のダイアログに新たに警告が出る。
- [Remote Control] セッションを動かすコンピューターが Claude Code からサインアウトしているときのエラーに、新たに「Try again」のボタンが加わる。
- [Terminal UI] Claude が Jupyter ノートブックを読むか編集した後、VS Code などの統合ターミナルで、ノートブックのセルの再実行についてのスピナーのヒントが新たに出る。
- [Sandbox, Tools] サンドボックスの中の `git checkout`・`git stash`・autostash の pull が `.claude` の中などの保護されたファイルを更新できないとき、Claude に知らせる注記が新たに加わる。
- 【VS Code 拡張】[Chat UI, Tools] 実行中の Bash・PowerShell のコマンドの出力が、新たにチャットのコマンドのカードの下にそのまま表示される。
- 【VS Code 拡張】[Auth] API キーを作らない Console のサインインが新たに加わる。
- 【VS Code 拡張】[MCP, Auth] SSH・WSL・コンテナのウィンドウでパネルから MCP サーバーにサインインするとき、リダイレクト先の URL を貼り付ける欄が新たに加わる。
- 🧩 [Plugins] plugin の言語サーバーが起動できないとき、サーバーの名前と確かめることを示す警告が新たに出る。
- 🧩🛡️ 【VS Code 拡張】[Permissions, Chat UI] 信頼していないフォルダーで最初のセッションを始める前に、新たに Claude Code の信頼の確認が出る。断ると、そのフォルダーの設定と MCP サーバーを使わない。
- 🛡️ [Web, Scheduled tasks] 設定がサンドボックスを必須にしていて実行先で使えないために scheduled tasks が始められないとき、新たに失敗の通知が出る。
- 🏛️ [Web, Self-hosted runner] self-hosted の環境に新しいセッションを作るとき、リポジトリの選択に新たに「No repository」が加わる。
- 🏛️ [Terminal UI] 組織のポリシーがリクエストをブロックしたときのエラーの下に、続け方（`/rewind` でメッセージを変える、または `/clear`）を示す行が新たに加わる。
- 🔌 【VS Code 拡張】[Chat UI, Auth] 認証トークンと API キーの両方が設定されているときの警告が、新たにプロンプトの入力欄の上に出る。ターミナルの起動時の警告と同じもの。

#### 仕様変更

- [Usage, Web] クラウドのセッションと Remote Control での利用上限のエラーの文言
  - 利用上限と 1M コンテキストのエラー、`/usage-credits` が Web のアドレスを示さない。
  - 利用上限と共同予算のエラーから「ask your admin to raise it」を外す（廃止）
- 🧩🛡️ [Skills, Permissions] `/security-review` と skill のインラインの git コマンドの確認
  - Claude が `/security-review` を実行する前に確認する。
  - skill のインラインの git コマンドは、ベアリポジトリの worktree などのフォルダーでは、許可するまで止まる（auto モードと bypass を除く）。
  - これらがベアリポジトリの worktree・`--separate-git-dir` のチェックアウト・Android の `repo` のチェックアウトでエラーで止まる不具合も修正（bug fix）
- 🛡️ [Artifacts, Permissions] 組織の外から見えるアーティファクトの変更の確認
  - 組織の外の人が見られるか、Claude が確かめられないアーティファクトの更新は、allow ルールがあっても先に確認する。
  - allow ルールや以前のアップロードの承認があると、一部のサブエージェントがこのようなアーティファクトを確認なしで変更・アップロードする問題の修正（bug fix）
  - Artifact に「don't ask again」を選んでいると、一部の公開でこのようなページの確認が飛ばされる問題の修正（bug fix）
  - auto モードがこのようなアーティファクトの最初の変更だけを判定する問題の修正。承認はその変更だけに効く（bug fix）。

<details><summary>細かな仕様変更（43 件）</summary>

- [Models, Terminal UI] `/fast`・`/config`・`/model` の fast モードの表示が、今のモデルが fast モードに対応していれば、そのモデルの名前を示すように変わる。VS Code の行からは「(Opus only)」がなくなる。
- 🛡️ [Skills, Workflows] 安全策が fork した skill や workflow の agent を止めた後、Claude が自分で作業を引き取らず、絞ったプロンプトで再試行するか利用者に伝えるように変わる。
- 【VS Code 拡張】[Plugins, Chat UI] インストールのリンクで marketplace を確認するボタンの文言が「Trust marketplace and continue」に変わる。
- [MCP] `claude mcp add --help` の例が、ローカルのコマンドに変わる。
- 🧩 [MCP] `MCP_SDK_GENERATION=v1` が、v1 の MCP クライアントの削除に伴い、v2 の MCP クライアントを互換モード（早めのハンドシェイク、緩めた OAuth のサインインの確認）で動かすように変わる。
- 🧩 [MCP] バックグラウンドの MCP のタスクの質問で Esc を押すと「後で答える」になり、サーバーには何も送らず、質問は `/tasks` に残るように変わる。
- 🛡️ [MCP, Permissions] プロジェクトの MCP サーバー（`.mcp.json`）の承認が、サーバーの名前と完全に一致するときだけ効くように変わる。別の綴りで書いた承認では、もう一度確認する。
- [Subagents, Sessions] tmux・iTerm2 のチームメイトと、エージェントビューから ← で開いた新しいセッションが、シェルが最後に `cd` した場所ではなくセッションのフォルダーで始まるように変わる。
- 🛡️ [Subagents, Permissions] 分割ペインの agent のチームメイトが、依頼がチームリーダーから来たかを確かめるように変わり、リーダーより長く残ったチームメイトの依頼は拒否される。 **参考:** `/clear` や `/resume` の後は、計画の承認を送り直す。
- 🧩🛡️ [Mods, Permissions] mod 自身のツールの呼び出し（`$.tool.call`・`$.mcp.call`）で、権限の確認が出なくなる。自分の ask ルールがあっても、`dontAsk` モードや `-p` の実行でも同じで、deny ルールと組織のポリシーは引き続き効く。
- 🧩🛡️🏛️ [Mods, Permissions] セッションで Claude が書いた mod が、auto モードと bypass モードでは確認なしで有効になるように変わる。managed settings の `allowUnsandboxedCommands: false` や `allowManagedDomainsOnly` があっても同じで、`dontAsk` モードでは読み込まない。
- 🧩🛡️ [Workflows] アプリが「入力されたものではない」と印を付けたプロンプトが、workflow の agent に利用者の依頼として届かないように変わる。
- 🧩🛡️ [Permissions] IDE と SDK のホストの「Always allow」で、保存すれば同じコマンドを再び許可できるときだけ、ルール単独の選択肢を出すように変わる。それに頼っていた scheduled tasks が確認を待つことがある。
- 🧩🛡️🏛️ [Permissions, Settings] self-hosted runner の `--trust-workspace false` と、信頼していないフォルダーの VS Code のセッションで、リポジトリの設定が自分の hook を無効にしたり plugin を有効・無効にしたりできなくなる。
- 🛡️ [Permissions] `/bin/cp` のようにパスで書いた `cp`・`mv` にも、`cp`・`mv` と同じパスの確認がかかるように変わる。
- 🛡️ [Permissions] 「don't ask again」で、秘密を含むように見える allow ルールと、git が追跡する `settings.local.json` に保存されることになる allow ルールは、そのセッションの間だけ効き、保存されないように変わる。
- 🛡️ [Sandbox] サンドボックスの中で `git worktree add`・`move`・`remove` が読み取り専用で失敗するように変わる。セッションを始めた・与えられた worktree 以外での commit も同じ（プロジェクトの中のものも含む）。
- 🛡️ [Sandbox] 追加したディレクトリの `.claude` の settings・skill・agent・コマンド・hook への書き込みを、起動フォルダーと同じくサンドボックスが拒否するように変わる。
- 🛡️ 【macOS】[Sandbox] Bash のサンドボックスで、`lsof` などのツールが、コマンドが起動していないプロセスについて示す情報が減るように変わる。
- 🛡️ [Settings, Sandbox] `--settings` のファイルが正しい JSON でなく `sandbox` キーを持つとき（サンドボックスを切るものでも）、起動を止めるように変わる。
- [Sessions] 同じマシンの自分のセッションどうしが、利用者の入力なしに送り合えるメッセージの数が、約 20 から 100,000 に変わる。
- [Sessions] `claude rm` とエージェントビューが、セッションは削除ではなく一覧から外すと表示するように変わる。`claude rm` のヘルプは、会話は残り `claude --resume` の一覧に出ると説明する。
- 🛡️ [Sessions] claude.ai などで選んだ 2 つのファイルの間、または選んだファイルとリンクの後に入った `/skill` や `@file` が、効かなくなる。
- [Context, Web] Anthropic がホストするクラウドのセッションで、`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` が自動メモリーの抽出と、一部のセッションの `/btw` に効かなくなる。メインの会話には引き続き効く。
- [Context] 残したいファイルを、消えることのある一時的な scratchpad のフォルダーに置かないよう Claude に指示するように変わる。
- [Terminal UI] サイバー関連の安全策でブロックされたときの Cyber Verification Program の文が、claude.ai と同じ文言に変わる。
- [Terminal UI] GitLab のマージリクエストのバッジが、サンドボックスのセッションを開いたリポジトリの分だけ出るように変わる。
- [Terminal UI, Usage] バックグラウンドや scheduled tasks が始めたターンが 8 回続くと、ターミナルのプロンプトの候補の更新を減らすように変わる。キーを押すかターミナルに戻るまで利用量を節約するため。
- 【macOS】[Terminal UI] Terminal.app での初回の設定で、同意の前に「Use Option as Meta key」の設定、Option で入力できなくなる文字、元に戻す方法を示すように変わる。
- [CLI] `/stickers` が、ブラウザーでページを開く代わりに、ステッカーのパックは今はすべて配布済みと表示するように変わる。
- [Artifacts] アーティファクトのデザインの指針で、Inter と Space Grotesk を既定の書体として良い選択に扱うように変わる。
- [Computer use] Claude in Chrome のツールの呼び出しで、エスケープした入力や JSON のテキストの入力の一部を拒否し、Claude に書き直し方を伝えるように変わる。
- 🛡️ 【macOS】[Computer use] computer use で、Space を Control や Option と一緒に押すキーの組み合わせと、許可が要るシステムのショートカットの多くを拒否するように変わる。
- 🛡️ [Remote Control] Remote Control のセッションは開始したフォルダーにとどまるように変わり、接続したクライアントからほかのフォルダーへ移せなくなる。
- 🛡️ [Remote Control, Sessions] Remote Control で、接続中のセッションに共有リンクがある（または確かめられない）とき、`/resume` と `/teleport` が先に接続を切るように変わる。つなぎ直すには `/remote-control` を実行する。
- 【VS Code 拡張】[Web, Chat UI] Claude Code のサンドボックスが有効なフォルダーで Claude Code on the web のセッションを開くとき、拡張がセッションのブランチへ切り替えないように変わり、ダイアログが理由を示す。
- 🛡️ 【Windows】[Platforms] Claude Code が自分で起動するプログラム（git など）を探すとき、PATH の相対パスと UNC パスの項目、ネットワーク共有へのリンクを飛ばすように変わる。settings で変えた PATH も拾う。
- [Tools, Context] バックグラウンドのコマンドの通知と TaskStop の結果で、1,000 文字を超えるコマンドは先頭と末尾だけを Claude に見せるように変わる。コンテキストを節約するため。
- 🛡️ [Tools] 隔離された worktree のセッションと agent で、`git bisect run`・git maintenance の登録と開始・scalar の準備のコマンドを拒否し、引き続き使えるものを伝えるように変わる。
- 🛡️ [Auth, Sessions] バックグラウンドのセッションでの `/logout`（従来は効果がなかった）が、ターミナルと同じく、コンピューターのすべてのセッションをサインアウトし、保存された MCP のログインと plugin の秘密を消して、セッションを終えるように変わる。
- 🛡️ [Auth] `/login` が、プライバシーの設定を変える前に許可を求めるように変わる。
- 🧩🏛️ [Usage, Mods] `/cost`・`$.session.usage()`・`--max-budget-usd`・コストとトークンのメトリクスが、mod の `$.model.complete` と `$.model.classify` の呼び出しも数えるように変わる。
- [Network, Settings] `CLAUDE_CODE_OVERLOADED_RETRY_MAX_DELAY_MS` の上限が、64000 から 300000 に変わる。

</details>

#### 最新化・軽微な変更

- [Settings] メッセージ・設定の説明での Ultra プランの記載
  - セッションのフィードバックのメッセージと `allowedProviders` 設定の説明に、Pro・Max と並べて Ultra を記載
  - `forceLoginMethod` の説明を、有料の Claude のプランすべてを対象にする書き方に変更
  - 「Upgrade to Max」の選択肢を「Upgrade to Max or Ultra」に変更
- [Skills] 同梱の dataviz skill の助言
  - 上限がそれぞれ違う複数の比率には、1 項目 1 行のメーターの一覧を勧める
  - 静的な画像や、年齢層のように自然な順のある部分についての、部分と全体の助言を改善（改善）

#### 廃止

- [Subagents, Terminal UI] `subagentStatusLine` 設定がなくなり、サブエージェントの行はいつも既定の見た目になる。この設定を含む設定ファイルは従来どおり読み込まれる。

#### 改善

- [Subagents] 出力トークンの上限で切れたサブエージェントに、末尾だけを返させる代わりに、答え全体をより短く出し直させるように改善
- 【Linux】[Platforms] `/home` が autofs のマップのとき、Claude Code が `/home` そのもののファイルを調べないように起動を改善。1 階層より深いマップのルートには `CLAUDE_CODE_AUTOMOUNT_ROOTS` を設定する。
- 🛡️ [Permissions] 遅い・混んだマシンでも同じコマンドに同じ答えを出しやすくなるように、Bash の権限の確認を改善
- 🛡️ [Permissions] 確認したときと違う動き方をしうる一部のコマンドで確認を求めるように、Bash の権限の確認を改善
- 🛡️ [Permissions, Auth] アカウントのメールアドレスの確認
  - コマンドが実行するスクリプト・ファイルの書き込み・Web の取得・MCP の呼び出しで、メールアドレスをクライアントの身元として使うことも拒否するように改善
  - メールアドレスを含み User-Agent を名指しするシェルコマンドだけを確認なしで拒否し、ほかのコマンドと定期実行は確認で止まらないように変わる（仕様変更）。

#### 細かな改善と bug fix

<details><summary>細かな改善・ターミナル（34 件）</summary>

- [Models, Terminal UI] `/model` の選択画面で「More models」を番号なしの最下行にし、古いモデルをその下に開いても残りの番号が変わらないように改善
- [Plugins, Web] plugin を 2,000 を超えて有効にしている claude.ai のアカウントのクラウドのセッションで、起動の待ちを短くし、plugin が欠ける理由を Claude が言えるように改善
- [Plugins] marketplace の追加の確認・plugin の推奨の確認・plugin のインストールの警告で、plugin がファイルとシェルにアクセスしてコードを実行できることを示すように改善
- 🧩 [Plugins] private な plugin の marketplace の `HTTPS authentication failed` のメッセージが、git のターミナルのプロンプトと askpass が無効であることを示し、新しい git でも出るように改善
- [MCP] MCP のタスクが利用者の答えを待っているときに Claude に伝え、`/tasks` を案内できるように改善
- 🧩 [MCP] `/mcp` で、入力スキーマを API が拒否するために外したサーバーのツールの数と理由を表示するように改善
- 🧩 [MCP] コネクタの ID を 1〜2 文字打ち間違えた MCP のツールの呼び出しで、ホストのアプリが登録したサーバーなら呼ぶべきツールの名前を示すように改善
- [Subagents] 多数のサブエージェントを使うとき、終わったサブエージェントのトランスクリプトを早く解放してメモリーの使用量を改善
- [Mods] セッションで書いた mod を有効にするかの確認で「Not now」を選んだとき、いつ読み込まれるかを示すように改善
- [Auto mode, Subagents] ヘッドレスのセッションと VS Code の auto モードで、一緒に待つバックグラウンドのサブエージェントの報告に 1 回のモデルの呼び出しで答えるように改善（ターミナルと同じ）
- [Settings] `cleanupPeriodDays` の掃除で、読めないフォルダーをエラーとして数えるように改善
- [Sessions] エージェントビューで、worktree を用意できなかった `claude --bg --worktree` のセッションの行に、エラーを先頭から表示するように改善
- [Context] 1 回のリクエストに収まらない数の画像があるセッションで、外した画像を見たかどうかを Claude に伝え、変わっていない画像の読み直しを制限するように改善
- [CLI] `claude install` とインストールスクリプトの完了が 2〜4 秒早くなるように改善
- [CLI] 信頼する TLS 証明書の読み込みを速くして、起動の時間を短縮
- [CLI] インストールスクリプトで、最新のバージョンを 2 回ダウンロードしないように改善
- [Artifacts] アーティファクトがほかの組織にあるときのメッセージを改善（自分の組織のときだけ `/login` を勧め、アカウントの移動の後はコピーのありかを Claude が伝える）
- [Remote Control] Remote Control で、プロセスがクラッシュしたセッションが新しいメッセージを受け取れるまでの時間を短縮
- [Remote Control] `claude remote-control` の初回の質問に答えていないときのメッセージが、次にすべきことを示すように改善
- [Web, Remote Control] クラウドと Remote Control のセッションへのファイルのアップロードに失敗したときのメッセージで、ページが多すぎる・パスワード付き・タイムアウトなどの理由を示すように改善
- [Web] Claude がアクセスできないリポジトリをクラウドのセッションに加えたとき、長いエラーの代わりに短いメッセージと「Reconnect GitHub」のボタンを出すように改善
- [Web] 新しいクラウドの環境に一部のネットワークのシークレットを加えられないときのメッセージで、ホストごとに理由を示し、閉じるまで残すように改善
- [Web] GitHub のシングルサインオンが組織を隠すとき、新しいセッションのリポジトリの選択で、ほかのリポジトリがあってもそう伝え、GitHub の再接続へのリンクを示すように改善
- [Web] GitHub のサインインが切れたとき、Git のプロバイダーのページで、リンクできる組織を黙って隠さず再接続を求めるように改善
- 【Windows】[Platforms] PATH 上のプログラムを補助プロセスなしで探すようにして、起動と最初のコマンドまでの時間を短縮
- 【Windows】[Platforms] 標準の Git for Windows のインストールで、起動のたびに使う git.exe を確かめないようにして起動の時間を短縮
- 【macOS・Windows】[Voice] `/voice` の「No audio detected」のメッセージで、マイクを選ぶ場所を示すように改善
- [Tools] 深く入れ子になったページでの WebFetch の速度とメモリーの使用量を改善
- [Tools] `ToolSearch` で、短い名前で探したツールがすでに使えるとき、一致なしではなくそう伝えるように改善
- [Auth] `/login` と `claude setup-token` のサインインのエラーで、拒否・到達できない・タイムアウトのとき、何が起きて何を確かめるかを示すように改善
- [Auth] キーなしの Console のサインインなど Anthropic のプロファイルのログインで、まだ有効なトークンを資格情報のロックを待たずに読むようにして起動を改善
- [Auth] `claude --desktop` のサインインのエラーで、Claude アカウントでのサインインを妨げている API キー・プロバイダー・設定を示すように改善
- 🔌 [Auth, Sessions] バックグラウンドのセッションがセッションの API キー・トークンを使えないときのメッセージで、キーを設定に足す案内をやめるように改善
- [Usage, Models] `-p`・SDK・IDE・クラウドのセッションの Fable の上限のメッセージで、続け方に加えてリセットの時刻を示すように改善

</details>

<details><summary>細かな改善・VS Code（3 件）</summary>

- 【VS Code 拡張】[Auth] ブラウザーに localhost への接続のエラーが出たときの対処を、サインインのカードに示すように改善
- 【VS Code 拡張】[Chat UI] 信頼していないフォルダーで出る注記が、拡張がオフの理由とオンにする方法を示すように改善
- 【VS Code 拡張】[Chat UI] システムが Claude Code の実行を拒んだときのエラーで、IT 部門がブロックされたプログラムを許可できることを示すように改善

</details>

<details><summary>bug fix・ターミナル（244 件）</summary>

- [Models] 最初のモデルが応答の前にブロックされたとき、フォールバックのモデルが依頼を断ったり、止まった応答に触れたりすることがある問題の修正
- [Models] fast モードの提供が制限・過負荷・失敗のとき、応答を失う・モデルを切り替える・何分も再試行する問題の修正（同じモデルの標準の速度を先に試す）
- [Models] モデルの選択画面と `/model` が、`CLAUDE_CODE_EFFORT_LEVEL` が上書きしている effort レベルを選択中として表示する問題の修正
- [Models] `/model` の選択画面で、最新のモデルの強調表示が欠ける問題の修正
- [Models] 新しくインストールしたとき、保存した `sonnet[1m]` のモデルの設定が API の拒む ID に書き換えられる問題の修正
- [Models, Auth] キーなしの Console のサインインで、サーバーに確かめていないのに `/fast` が「Fast mode has been disabled by your organization」と表示する問題の修正
- [Models] ネットワークが無いときなど確かめられないのに、`/model` が組織がモデルを制限していると表示する問題の修正
- [Skills, Subagents] フォルダーがセッションの途中で消えて戻った（`git stash` など）後、プロジェクトの skill・コマンド・agent が見つからないままになる問題の修正
- [Skills, SDK] Claude が worktree に入った後、SDK のセッションでプロジェクトの skill・コマンド・agent がメニューから消える問題の修正
- 🧩🛡️ [Skills, Permissions] スラッシュコマンドの `allowed-tools` の許可が、そのターンの間や後に起きたバックグラウンドの agent にも効く問題の修正
- [Hooks, Sessions] `UserPromptSubmit` や plugin のプロンプトの hook の実行中に送信直後に押した Stop が、リモートと SDK のセッションでエラーと表示される問題の修正
- 🧩 [Hooks] hook の大きな出力の置き場所として、同じツールの呼び出しのほかの hook の出力のファイルを Claude に示す問題の修正
- 【Windows】[Plugins] クローンしたファイルのパスが 260 文字に達すると、plugin と marketplace のインストールに失敗する問題の修正
- 🧩 [Plugins] plugin の自動更新と `/plugin` の marketplace の更新が、リポジトリの worktree・フォルダーごとに plugin をダウンロードし直す問題の修正
- 🧩 [Plugins] リポジトリの設定だけが有効にする plugin で、誤解を招く「not cached」のエラーが出る問題の修正（未インストールと伝え、インストールのコマンドを示し、text と stream-json の `-p` の実行でも出す）
- 🧩 [Plugins] plugin のインストールのコマンドが成功したとき、そのコマンドが stderr に書いた内容（skill がまだ無いという注記など）が隠れる問題の修正
- 🧩 [Plugins] `enabledPlugins` にバージョンの一覧を書いた plugin が、何も示さずにオフのままになる問題の修正（`/plugin` と `claude plugin list` が理由を示す）
- [MCP, Auth] Claude Code が登録したサーバーへ再びサインインするたびに、`claude mcp login` が SEP-2352 の issuer の警告を出す問題の修正
- [MCP] ツールの読み込み中に再接続やディレクトリの変更があると、MCP サーバーがツールなしで接続中と表示されることがある問題の修正
- [MCP] 保存された MCP のサインインの記録が null のとき、起動時に画面が空白になる・応答しない不具合と、`claude mcp list` の出力が空になる問題の修正
- [MCP, Auth] MCP のツールの呼び出しが、もう一度サインインを求めずに、サインインのサーバーのエラー（`TOKEN_EXPIRED` など）で終わる問題の修正
- [MCP, Sessions] サーバーの接続が遅れたとき、再開した会話から前の MCP のツールの呼び出しが消え、スクロールバックの行が繰り返される問題の修正
- [MCP] ターミナルで作業しているとき、Claude Docs のコネクタで作ったドキュメントがブラウザーで開かない問題の修正
- [MCP, Sessions] `claude --bg --safe-mode` のセッションが、セーフモードでは起動しないプロジェクトの MCP サーバーについて起動時に尋ねて止まる問題の修正
- [MCP] 認証が要るがサインインを保っている MCP サーバーのページを `/mcp` と `/plugins` で開くと、カーソルが「Disable」にある問題の修正（「Reconnect」を出してそこで開く）
- [MCP, SDK] フォルダーの移動や事前起動の後、SDK のセッションでフォルダー自身の MCP サーバー（`.mcp.json`・ローカル）がホストの追加として並ぶか並ばず、WebSocket のものがつながらない問題の修正
- [MCP] 接続中に plugin の再読み込みで消えた plugin の MCP サーバーが、`/mcp` に残る問題の修正
- [MCP] 質問を Esc で閉じたり再び聞かれたりした後、MCP のタスクが止まったままになる問題の修正（フッターに入力が要ると出し、`/tasks` で Enter を押すと質問を出し直す）
- [MCP] 同じサーバーへの別の呼び出しが接続を失った後、バックグラウンドの MCP のタスクが更新されなくなる問題の修正（後の呼び出しがつなぎ直したとき）
- [MCP, Terminal UI] 入力中のメッセージの上にバックグラウンドの MCP のタスクの質問が開く問題の修正（送るか消すまで待ち、スピナーとターンのタイマーは動き続ける）
- 🧩🛡️ [MCP, Hooks] トークンの更新が一時的に拒否された後、MCP サーバーが「needs authentication」のままになり、その `mcp_tool` hook が飛ばされる問題の修正
- [Subagents] 複数の報告が待っている間に Claude を止めた後、1 回のリクエストにバックグラウンドの agent の報告が意図より多く載る問題の修正
- [Subagents] モデルがツールの呼び出しで答えた後も、サブエージェントの進捗の要約がリクエストを最後まで実行する問題の修正
- [Subagents, Models] 安全策が止めたサブエージェントに切り替え先のモデルが無いとき、自動のモデルの切り替えがオフだと Claude に伝わる問題の修正
- [Subagents] 応答に 10〜20 秒かかったとき、サブエージェントの進捗の要約が更新を 1 回飛ばす問題の修正
- [Subagents, Models] モデルの設定が `opusplan` か `haiku` のとき、独自のモデルを持つサブエージェントが plan モードのモデルに移される問題の修正
- [Subagents] 別のモデルで動くサブエージェントが、ファイルの読み取りと MCP の結果の大きさをメインのセッションのモデルで決める問題の修正
- [Subagents, Terminal UI] フルスクリーン表示がオフのとき、バックグラウンドのサブエージェントの表示からプロンプトが欠けることがある問題の修正
- [Mods, Permissions] mod の `tool.check` hook からの権限の確認が、確認を求めた plugin ではなく、そのツールに hook しているすべての plugin を名指す問題の修正
- [Code Mode, MCP] Code Mode のスクリプトが `EnterWorktree` で入った worktree を無視する・`~` のパスをプロジェクトの中に書く不具合と、サインインが切れた MCP サーバーを `/mcp` が接続中と表示し続ける問題の修正
- [Code Mode] Code Mode で、権限のダイアログやプランの承認で Yes と一緒に入力した言葉が Claude に届かない問題の修正
- [Code Mode, Sessions] Code Mode のスクリプトの途中で終わったセッションを再開すると、Claude が自分で作業を始める問題の修正（次のプロンプトを待つ）
- [Workflows] 実行中の workflow を止めたり一時停止したりしても Claude に伝わらず、まだ動いていると言う問題の修正
- [Permissions, Sessions] 権限の確認とバックグラウンドのタスクで、まれにクラッシュする問題の修正
- [Permissions] `$PWD` を使った Bash の読み取りが、パスを書き下した同じコマンドなら確認なしなのに、権限の確認を求める問題の修正
- [Permissions] `.git`・`.claude` などの重要なパスに書き込むコマンドの Bash の権限の確認で、保存しても効かない「don't ask again」を出す問題の修正
- [Permissions] worktree に入った後、Claude が自分のバックグラウンドのコマンドや agent の出力を読むときに権限の確認が出る問題の修正
- 🛡️ [Permissions] Bash の権限の確認が、ファイルの書き込みを別のフォルダーを基準に判定して確認を出さないことがある問題の修正
- 🛡️ [Permissions] `cp`・`mv` でディレクトリへコピー・移動したときに書かれるファイルに、deny ルールと保護されたファイルの確認がかからない問題の修正
- 🛡️ [Permissions, Settings] 新しいセッションが auto モードで始まるのに `/config` が既定の権限モードを Manual と表示する不具合と、「Auto (default)」で Space を押すと Plan が保存される問題の修正（Don't Ask を保存する）
- 🛡️ [Permissions] 一部の `lsof` のコマンドが権限の確認なしに動く問題の修正
- 🛡️ [Permissions] Bash の権限の確認が `rm` を誤ったフォルダーを基準に判定し、bypass の権限や Bash の allow ルールの下で危険な削除の確認を飛ばすことがある問題の修正
- 🛡️ [Permissions, Auto mode] auto モードが使えないとき、`--permission-mode auto` や settings の `defaultMode: auto` が、より多くを許しうるモードで始まる問題の修正（確認を先に求める Manual モードで始まる）
- 🛡️ [Permissions, Settings] `plansDirectory` を設定しているとき、プランのファイルがプロジェクトの外に書かれることがある問題の修正（プロジェクトの中にとどまると示せない書き込みは拒否する）
- 🛡️ [Permissions] Bash の権限の確認が、コマンドの一部を見落とすことがある問題の修正
- 🛡️ [Permissions] `Bash(ls*)` のように直後にワイルドカードを付けた Bash の allow ルールが、確認を飛ばすことがある問題の修正（`Bash(NODE_ENV*)` のように変数を名指すルールは確認する）
- 🛡️ [Permissions] `sudo`・`env` などのラッパーを通したコマンドに、Bash の deny・ask ルールがかからないことがある問題の修正
- 🛡️ [Permissions] `sudo` のフラグをまとめて書いた Bash の allow ルールが、確認を飛ばすことがある問題の修正
- 🛡️ [Permissions] `Read` の deny ルールがかかるパスに、Write と Edit のツールが書き込めることがある問題の修正
- 🛡️ [Permissions] 既定でない特定のシェルのオプションを設定した zsh の利用者で、Bash のコマンドが権限の確認なしに動くことがある問題の修正
- 🛡️ [Permissions] サブエージェントのプランを承認した後、セッションが前の権限モードに戻ることがある問題の修正
- 🛡️ [Permissions] `cd` の後、相対パスの deny・ask の権限ルール（`Read(./.env)` など）がプロジェクトを覆わなくなる問題の修正（追加したディレクトリにも効く）
- 🛡️ [Permissions] `mcp__plugin_*_` で始まる deny・ask のルールが、大文字小文字の違う plugin の MCP サーバー・ツールに当たらない問題の修正
- 🛡️ [Permissions] 一部の deny・ask のルールが、特定の Bash のコマンドに当たらない問題の修正
- 🛡️ [Permissions] Bash の権限の確認の抜けで、一部の複合コマンドが確認なしに動く問題の修正（確認を求める）
- 🛡️ [Permissions] Bash の allow ルールが、名指ししたものと別のプログラムを実行させることがある問題の修正
- 🛡️ 【Windows】[Permissions] ワイルドカードや複数のファイルを渡したとき、ファイルを読む一部の Bash のコマンドが権限の確認なしに動く問題の修正
- 🛡️🏛️ [Permissions, Remote Control, Self-hosted runner] Claude Code の再起動の後に届いた権限の承認に、self-hosted runner と `claude remote-control` のセッションで deny ルールが当たらない問題の修正
- [Auto mode, Subagents] Claude が答える前に会話がコンパクションされると、auto モードがバックグラウンドのサブエージェントの報告を失う問題の修正
- 【Linux】[Sandbox] `denyRead` の中の `allowRead` のフォルダーの下（シンボリックリンクのホームディレクトリの下など）が作業ディレクトリのとき、サンドボックスの中の Bash のコマンドが `bwrap: Can't create file` で失敗する問題の修正
- 🛡️ [Sandbox, Permissions] 読み取り専用の Bash のコマンドが、権限の確認なしにサンドボックスの外で動くことがある問題の修正
- 🛡️ [Sandbox] Bash のサンドボックスがセッションの途中でオフになることがある問題の修正
- 🛡️ [Sandbox] `sandbox.excludedCommands` が、名指していないコマンドをサンドボックスの外で動かすことがある問題の修正
- 🛡️ [Sandbox] 従来の設定ファイルを使い続けているインストールで、Bash のサンドボックスが Claude Code 自身の設定を守りきれない問題の修正
- 🛡️ [Sandbox, Checkpoints] サンドボックスのコマンドが、設定ディレクトリの下にある Claude Code のファイルのチェックポイントの写しを読める問題の修正
- 🛡️ [Sandbox] サンドボックスの中のコマンドが、ネイティブの更新機能のダウンロードのフォルダーに書けることがある問題の修正
- 🛡️ [Sandbox] Bash のサンドボックスが、worktree の設定と hook を守りきれないことがある問題の修正
- 🛡️ [Sandbox] Bash のサンドボックスが、リンクした worktree の共有の git のフォルダーを守りきれないことがある問題の修正
- [Settings] 実行中のセッションで保存した設定が、直前に手で直した `settings.json` を元に戻す問題の修正（セッション中に消した設定ファイルは消えたままになる）
- [Settings] worktree の作成が遅かった後のヒントが `.claude` を含まない `sparsePaths` の一覧を勧め、プロジェクトの設定と rules の無い worktree になる問題の修正
- [Settings] `plansDirectory` のフォルダーに書けないとき、承認したプランの編集が失われる問題の修正（既定のプランのフォルダーに保存し、場所と理由を警告する）
- [Settings, Subagents] `teammateMode` の認識できない値が警告なしに無視される問題の修正（`claude -p`・起動時の警告・`claude doctor` が読み飛ばした項目として示す。値は引き続き当てない）
- 🛡️ [Settings] Claude Code が確かめたフォルダーとは別の場所を指すシンボリックリンクを通して、プロジェクトの設定が読まれることがある問題の修正
- 🛡️ [Settings] フォルダーが後から git のリポジトリになったときや新しいマシンで、`.claude/settings.local.json` がグローバルに無視されない問題の修正
- 🛡️ [Settings, Permissions] リポジトリの一部のサブフォルダーで起動すると、コミットされた `.claude/settings.local.json` が利用者自身のものとして扱われることがある問題の修正
- [Sessions] トランスクリプトの読み込み中にメモリーが尽きると、新しいメッセージが保存されず、`claude -p`・SDK・VS Code のセッションが止まる問題の修正
- [Sessions] 更新のために再起動したエージェントビューが、何も入力していないときに、ほかのエージェントビューの保存された入力を消す問題の修正
- [Sessions] 再開したセッションで、次のメッセージが再開していない古い中断のメッセージとつながる問題の修正
- [Sessions] worktree に入る前のフォルダーが消えていたとき、`ExitWorktree`・worktree の終了のダイアログ・`/resume` がセッションを誤ったフォルダーに残す問題の修正
- [Sessions] 読み込まれなくなった MCP のツールの呼び出しが長く続いた後、`/export` が黙って途中で止まる問題の修正
- [Sessions] ディレクトリを移ったセッションの一時ファイルが、`cleanupPeriodDays` で期限切れになっても残る問題の修正
- [Sessions] Claude Code が応答を捨てたとき、NFS や FUSE のファイルシステムで、保存したセッションの一部が失われることがある問題の修正
- [Sessions] リモートのセッションの変更ファイルの一覧から、最初のコミットの前に `git add -N` で足したファイルが漏れる問題の修正
- [Sessions] `CLAUDE_CODE_TRANSCRIPT_LOCAL_GC` が、切り詰めの最中に別のプロセスがファイルを書き直すと、保存したトランスクリプトからメッセージを落とす問題の修正
- [Sessions] セッションの再開の後、`claude agents` が前のターンの状態を表示する問題の修正
- [Sessions] `claude agents` で入力中のプロンプトが失われる問題の修正（Esc は 2 回押すと消し、ctrl+y で戻す）
- [Sessions] `claude attach` と `claude agents` のセッションで、バックグラウンドへ移すキーが効かない問題の修正（Ctrl+B d で切り離すには、Ctrl+B から 800 ミリ秒以内に d を押す）
- [Sessions] `claude agents` で、ブロックされたセッションに返信した後に誤った「needs input」の通知が出る不具合と、文字なしで基本のツールだけのバックグラウンドのターンの後に通知が繰り返される問題の修正
- [Sessions] セッションのプロセスの再起動の後に承認が届くと、承認したプランに「You are not in plan mode」と返る問題の修正（クラウド・self-hosted runner・SDK のセッション）
- [Sessions] Claude Code が正常に終了しなかった後、再開したセッションから直近のターンが欠けることがある問題の修正
- [Sessions] バックグラウンドへの移動が拒否された後、終了のダイアログで Enter をもう一度押すとバックグラウンドの作業が止まる問題の修正
- [Sessions] 終わったプルリクエストが自分のレビューかマージを待つだけなのに、セッションが入力待ちと表示される問題の修正
- [Sessions] Dispatch などの brief モードのセッションが、応答済みのターンにもう一度応答を送る問題の修正
- [Sessions] まれな git の状態で `/teleport` のスタッシュの選択がうまく働かない問題の修正（止めて、すべきことを示す）
- 【Windows】[Sessions] フォルダーがドライブ文字の大文字小文字や区切りの違いで記録されたセッションを `/resume` が拒否・非表示にする不具合と、セッションの中の `/resume` がプロジェクトの保存された信頼を失う問題の修正
- 🧩 [Sessions, Subagents] `WorktreeCreate` hook が作った worktree や入れ子のリポジトリの worktree に入った後、サブエージェントのトランスクリプトと大きなツールの結果がセッションのトランスクリプトと別の場所に保存される問題の修正
- 🧩 [Sessions, CLI] サーバーがセッションの履歴を見つけられないとき、`claude --teleport` が空のセッションを開く不具合と、再開に失敗した `claude -p --teleport` がエラーなしで終わる問題の修正
- 🛡️ [Sessions] claude.ai とデスクトップアプリからの @-メンションで、ファイルの題名・アプリの名前・セッションの名前が、利用者が打った文字として扱われることがある問題の修正
- 🛡️ [Sessions] `--no-session-persistence` で実行したセッションの長いツールの結果が、ディスクに残る問題の修正（通常の終了・Ctrl+C・SIGTERM で消す）
- 🛡️ [Sessions] シェルだけで設定した `DISABLE_ERROR_REPORTING` を、それなしで起動したバックグラウンドのサービスのセッションが無視する問題の修正
- [Context] 正確なトークン数が得られないとき、コンテキストの使用量の見積もりがツールの定義を多く数える問題の修正
- [Context] セッションの開始時に Claude に渡す git の状態で、git status が失敗したのに変更なしと読める不具合と、ステージしていない最初のファイルをステージ済みと示す問題の修正
- [Context] `/compact` をもう一度実行したとき、または `/context` などのコマンドの後に実行したとき、Claude がまだ答えていないメッセージを要約で消してしまう問題の修正
- [Context] 作業ディレクトリやホームフォルダーの名前で始まる名前のフォルダーで `/memory` が誤った・回りくどいパスを表示する不具合と、Windows でファイルのパスのスラッシュが消える問題の修正
- [Context] `/btw` の答えと要約に、会話の前の応答が入ることがある問題の修正
- 🔌 [Context, Network] 多くのサードパーティーのゲートウェイで、セッションがコンパクションせずに毎ターンのコンテキスト長のエラーで止まる問題の修正
- [Terminal UI] 起動中にシステムの時計が戻ると、スクリーンリーダーモードでプロンプトの表示が遅れる問題の修正
- [Terminal UI] ダイアログを閉じた後にコマンドのパネルが戻らず、次の再描画までパネルもプロンプトも出ないことがある問題の修正
- [Terminal UI] エージェントビューから会話に戻ると、スクリーンリーダーモードがオフになる問題の修正
- [Terminal UI] スクリーンリーダーモードの y/n の質問で、質問が開いたときに入力の末尾にあった「y」を yes とみなす問題の修正
- [Terminal UI] 一部の plugin を入れたフルスクリーン表示のセッションで、短くなったツールの結果が画面の上へ流れるとエラーで終わる問題の修正
- [Terminal UI] モデルがツールの呼び出しで答えたとき、プロンプトの候補が余分な API のリクエストを送る問題の修正
- [Terminal UI] 折り返しのとき、アクセントなどの結合文字が文字の左に付く・画面に古い写しが残る・黙って消えることがある問題の修正
- [Terminal UI] キーの組み合わせ（ctrl+x enter の Enter など）の最後のキーが、その操作を使えないダイアログでテキスト欄に効いてしまう問題の修正
- [Terminal UI] 止めた MCP の呼び出しや、フルスクリーン表示で止めたシェルのコマンドが、折りたたんだツールのまとまりで「Called」「Ran」と表示される問題の修正（結果が記録されていないと示し、入力を表示する）
- [Terminal UI] 理由を添えて拒否したツールの呼び出しが、折りたたんだ表示で実行されたように見える問題の修正（「Not run · rejected」と表示する）
- [Terminal UI] フルスクリーン表示で、長いプロンプトが複数行の status line を画面の外へ押し出す問題の修正
- [Terminal UI] `ctl+k` のように修飾キーを書き誤ったキーの割り当てが、修飾なしのキーに割り当てられる問題の修正（その割り当てを無視する）
- [Terminal UI] 読み上げの途中でシステムの時計が進むと、スクリーンリーダーモードが読み上げを途中で切る問題の修正
- [Terminal UI] スクリーンリーダーモードで、質問や権限の確認への答えに入れた音声入力・貼り付けの文字と絵文字が落ちる問題の修正
- [Terminal UI] 権限とプランのダイアログの下の名前のラベルで、一部の agent の名前が欠ける問題の修正
- [Terminal UI] 別のモデルのサブエージェントを見ているとき、フルスクリーン表示のヘッダーが、そのサブエージェントの使わないセッションの effort レベルを表示する問題の修正
- [Terminal UI] ブラウザーを開けないとき、`/upgrade` とフルスクリーン表示での Ctrl+クリックのリンクが黙って失敗する問題の修正（アドレスを表示する）
- [Terminal UI] デンマーク語・ノルウェー語・フェロー語・ギリシャ語のキー配列で、単語の中で ø や π を打つと Option キーのヒントが出る問題の修正
- [Terminal UI] scheduled tasks が後から応答すると、フォーカス表示で自分のプロンプトへの応答が隠れる問題の修正
- [Terminal UI] 一覧と権限の確認の長い選択肢が折り返すと一部が上書きされる不具合と、狭いターミナルで初回の画面の行が欠ける問題の修正
- [Terminal UI] 権限ルールについての起動時の警告と「N MCP servers need authentication」の通知が、画面の外へ流れたときに既読とみなされる問題の修正
- [Terminal UI] agent の名前や作業フォルダーに制御文字や改行が含まれるとき、ようこそのヘッダーに制御文字が出る・行が分かれる問題の修正
- [Terminal UI] 利用者だけが実行できるコマンドを Claude が試したときに赤いエラーを出す問題の修正（プロンプトで打ったときだけ動くことを薄い行で示す）
- 【IDE 連携・Linux・Windows】[Terminal UI] IDE のようこそのダイアログで、Quick Launch のキーを Cmd+Esc と表示する問題の修正
- 🛡️ [Terminal UI, Subagents] サブエージェントのメッセージを展開したとき、その中のターミナルの制御シーケンスが文字として表示されずに効いてしまう問題の修正
- 🏛️ [Terminal UI] Pro・Max のアカウントに、組織が拒否するフィードバックの下書きを勧める問題の修正
- [CLI] 狭いターミナルやパイプで `claude mcp add --help` の長い例のコマンドが折り返され、貼り付けた例がヘッダーなしで動く問題の修正
- [CLI] `--debug` と `--debug-file` が、デバッグログのフォルダーの `latest` という名前のファイルを置き換える問題の修正
- [CLI] 時間切れになったフィードバックの送信が、大きすぎると報告される問題の修正
- [CLI] `claude update` の完了と同時に Ctrl+C を押すと、`claude` のコマンドが消えることがある問題の修正
- [CLI] ターミナルが無いときに `claude purge` が黙って止まる不具合と、標準入力がパイプのときにプロジェクトの選択と `-i` の質問がキーボードを無視する問題の修正
- 【macOS】[CLI] `~/Applications` に Claude Desktop があるのに、`/desktop` が未インストールと表示する問題の修正
- 🛡️ [CLI, Permissions] `--verbose` などのフラグが同じ行にあるとき、`agents` より前に書いた `--permission-mode`・`--dangerously-skip-permissions`・`--model`・`--effort`・`--agent` を `claude agents` が無視する問題の修正
- 🛡️ [CLI] 対象のセッションが無いのに `/insights` がレポートの準備ができたと言う不具合と、HTML のレポートに 2 つの値をエスケープせずに書く問題の修正
- 🛡️ [CLI] `/feedback` と `/bug` が、サインインしているアカウントか組織が記録したものに限らず、ほかのセッションをアップロードする問題の修正
- [Scheduled tasks] 同じフォルダーのほかのセッションが `/clear`・`/resume`・`/branch` を使った後、終わったセッションの scheduled tasks が動かないことがある問題の修正
- [Artifacts] アーティファクトのデータベースのコレクションが大きすぎて並べ替えられないとき、Artifact ツールがフィルターを足すよう Claude に伝える問題の修正（ページごとに読んで並べ替えるよう伝える）
- [Artifacts] アーティファクトのプレビューが、Claude が公開した直後のものとは別のアーティファクトを開くことがある問題の修正
- [Artifacts, Permissions] 自分のアーティファクトやそのデータを読む前に、Claude が権限の確認を求める問題の修正
- 🧩🛡️ [Artifacts, Permissions, Web] 一部のクラウドのセッションで、Artifact ツールの deny・ask の権限ルールと hook が効かない問題の修正
- [Computer use] 管理者の設定では有効にできないのに、Claude in Chrome のポリシーのメッセージが管理者への連絡を勧める問題の修正
- [Computer use] `browser_batch` など一部の Claude in Chrome のツールの呼び出しで、フルスクリーンのトランスクリプト（ctrl+o）やサブエージェントの進捗にツールの名前が出ない問題の修正
- [Computer use] Claude in Chrome の設定の案内が、`/chrome` で接続が完了すると伝える問題の修正（`claude --chrome` で再起動するよう伝える）
- [Remote Control] Web とモバイルの Remote Control で `/compact` が 2 回表示される問題の修正
- [Remote Control] Remote Control で「Queue for later」で送ったメッセージが、実行中のターンの途中で Claude に届く問題の修正
- [Remote Control] 履歴のアップロード中に接続が完全に閉じても、Remote Control が接続中と表示する問題の修正
- [Remote Control] ターミナルの入力が終わったとき、`claude remote-control` の初回の質問で Enter なしの `y` を受け付ける問題の修正
- [Remote Control] Wi-Fi の切り替えや VPN の再接続などのネットワークの変化の後、Remote Control のセッションが 1 分以上切断と表示される問題の修正
- [Remote Control, Usage] 利用クレジットを使うかを Claude Code が尋ねている間、Remote Control に何も出ない問題の修正（Claude のアプリにも質問を出す）
- [Remote Control] ターミナルでしか答えられない権限の確認を待っているセッションを、Remote Control が実行中と表示する問題の修正
- [Remote Control] 停止から 4 時間以上たって同じフォルダーで再起動した `claude remote-control` が、新しいコンピューターとして再接続する問題の修正（30 日まで同じものとして扱う）
- [Remote Control] ディスクが応答しなくなったとき、Remote Control でシャットダウン時のセッションが動いたまま残り、終わったセッションが枠を占める問題の修正
- [Remote Control] `DISABLE_TELEMETRY` か `DO_NOT_TRACK` を設定しているとき、ほかのターミナルやスマートフォンの通知に、Claude が何の権限を求めているかが出ない問題の修正
- [Remote Control] verbose・デバッグのモードで、ツールの呼び出しの `command` が数値・真偽値・オブジェクトのとき、Remote Control のホストが終了する、またはセッションの出力を読まなくなる問題の修正
- [Remote Control] 応答しなくなったファイルシステム上のフォルダーでセッションの開始に失敗した後、Remote Control のホストが止まることがある問題の修正
- [Remote Control] 何も消していないのに、自分のセッションが環境が削除されたと伝える問題の修正（コンピューターの接続が切れたと伝える）
- [Remote Control] Claude が始まる前にコンピューターの接続が切れたセッションが、セッションの一覧で実行中のままになる問題の修正（エラーの印か待機中で表示する）
- [Web] クラウドのセッションで `pkill`・`pgrep`・`pidwait` がセッション自身の親プロセスに一致する問題の修正
- [Web, MCP] クラウドのセッションで、コネクタが非常に長い名前のリソースを並べると、ハングやメモリー不足で落ちる問題の修正
- [Web, Network] クラウドのセッションで、ネットワークのプロキシが接続できなかったホストを、許可されているのに「おそらく許可されていない」と Claude に伝える問題の修正
- [Web, Subagents] サービスがクラウドのセッションを中断したとき、誰も Stop を押していないのに、バックグラウンドの agent が利用者に止められたと報告されて再開を拒否される問題の修正
- [Web] Claude の最初の応答の前に再起動したクラウドのセッションが、大きな画像付きのメッセージを落とす問題の修正
- [Web, Subagents] 再起動したクラウドのセッションで、サブエージェントからメインの会話へのメッセージに答えないままになる問題の修正
- [Web] 履歴を書き直した直後にマシンが止まると、クラウドのセッションの履歴が読めなくなる問題の修正
- [Web] 長い会話のクラウドのセッションで、再起動の後に Claude の質問への答えが失われる問題の修正
- [Web] Claude の応答の前に再起動したクラウドのセッションの会話から、メッセージが抜け落ちる問題の修正
- [Web] クラウドのセッションで、メッセージが添付画像のファイル名に触れると、Claude が画像が無いと言う問題の修正
- [Web] チャットの最初の応答の直後にファイルが届いたとき、再開したクラウドのセッションが頼まれていないモデルの呼び出しをする問題の修正
- [Web] 応答の途中でセッションのコンテナーが止まったとき、クラウドのセッションのストリーミングの応答で途中の文が抜ける問題の修正
- [Web, Skills] Cowork のクラウドのセッションから送る skill のファイルが、最初のアップロードで失敗することがある問題の修正
- [Web] クラウドのセッションで、GitHub Enterprise Server からのプルリクエストの更新が github.com へのリンクになる問題の修正（新しい更新は自分のサーバーへリンクする）
- [Web] クラウドのセッションで、非常に大きな GitHub Actions のジョブのログと実行のログのアーカイブが、ダウンロードに失敗する・途中で切れる問題の修正
- [Web] iOS アプリからリポジトリを指定して始めた新しいクラウドのセッションに、専用のブランチが作られない問題の修正
- [Web, Remote Control] 接続の失敗が数分続いた後、開いているクラウドや Remote Control のセッションのページが「Disconnected」のままになる問題の修正（自分で再接続を試みる）
- [Web, Remote Control] クラウドや Remote Control のセッションの「Connection lost」のカードの Try again が、「Try again」をメッセージとして送る問題の修正（再接続を試みる）
- [Web] 何も表示されないまま Claude が作業している応答の 5 分後に、クラウドのセッションから Stop のボタンが消える問題の修正
- [Web, Scheduled tasks] scheduled tasks からリポジトリを外すと、GitHub のトリガーが黙ってほかのリポジトリへ移る問題の修正（リポジトリを選ぶまで保存を待つ）
- [Web] クラウドのセッションで、10 分より長い git の clone・fetch が最後の最後で切れることがある問題の修正
- 🧩 [Web, MCP] 新しいクラウドのセッションで、ツールの検索で読み込んだ MCP のツールの説明を 4,096 文字で切る問題の修正（ほかのセッションと同じ 16,384 文字に）
- 🛡️ [Web, Permissions] クラウドのセッションで、plugin の読み込み中にコネクタのツールの承認の確認が自動で答えられる問題の修正
- 【Windows】[Platforms] フォルダーの実際のパスを解決できないドライブで、シェルのコマンドが「Working directory was deleted」で失敗する問題の修正
- 【Windows】[Platforms] アカウントが開けないフォルダーの下に PATH の項目があるとき、起動が 1 秒ほど止まる問題の修正
- 🛡️ 【Windows】[Platforms, Tools] 同じ PATH のフォルダーで `.exe` の隣にある `.cmd`・`.bat` のラッパー（`git.exe` の隣の `git.cmd` など）を Claude Code が実行する問題の修正（`cmd.exe` と同じく `.exe` を実行する）
- 🧩🏛️ [Voice] managed settings・`--settings`・プロジェクトの `.claude/settings.json` か `.claude/settings.local.json` が音声モードを固定しているのに、`/voice` が切り替えたと表示する問題の修正（固定している所を示す）
- [Checkpoints] ネットワーク上のパスや応答しないフォルダーで、`/rewind` の一覧がすべての追跡中のファイルを変更ありとし、ラベルの表示が遅く、ファイルの読み込みが戻らないと何も出さない問題の修正
- 🛡️ [Checkpoints, Permissions] rewind で権限モードが変わることがある問題の修正
- [Tools] ネットワーク上のパス（UNC 共有・WSL のフォルダー・`/net` のマウント）で、Edit が誤った箇所を書き換える（複数の一致の最初を変える、空の `old_string` でファイル全体を置き換える、ノートブックをテキストとして編集する）不具合と、`NotebookEdit` がセルの指定の無い呼び出しで最初のセルを消す・上書きする問題の修正
- [Tools] ページを読むモデルが何も返さなかったとき、WebFetch が「No response from model」をページの内容として Claude に渡す問題の修正（明確なエラーで失敗する）
- [Tools] 大きなファイルから 1 行ずつ繰り返し読む長いセッションで、メモリーの使用量が多くなる問題の修正
- [Tools] Claude が複数の Bash のコマンドを同時に送り、先のコマンドがフォルダーを変えたとき、ほかのコマンドが誤ったフォルダーで動くことがある問題の修正
- [Tools] `.zshrc` で `KSH_OPTION_PRINT` を設定している zsh の利用者で、Bash のコマンドの結果が空になる問題の修正
- [Tools] Claude が非常に大きなファイルを変えた後、次のプロンプトでメモリーの使用量が急に増える問題の修正
- [Tools] `/proc` の一部のファイルで Edit と Bash がメモリー不足になる不具合と、デバイスや名前付きパイプで Edit が止まる・メモリー不足になる問題の修正
- [Tools] コマンドを止める前のプロセスの一覧の取得が長引くと、`ps` のプロセスがたまる問題の修正
- [Tools] `cat > file <<EOF` でファイルに書き込む Bash のコマンドが「Read 1 file」と表示される問題の修正
- [Tools] WebFetch が表の空のセルを落とし、後ろの値を 1 列左にずらす問題の修正
- [Tools] ツールの呼び出しのパラメーター名の壊れた絵文字が後のリクエストでも送られ、厳密な JSON のパーサーに拒否される問題の修正
- [Tools] 新しいメッセージが送信中のファイルを中断したとき、Claude が誤った理由を伝える問題の修正
- [Tools] 作業ディレクトリを消した後、シェルのコマンドが起動ディレクトリで動く問題の修正（メッセージを出して失敗し、出し直せる）
- 🧩 [Tools, Plugins] 古い git（2.34 など）で、`worktree.sparsePaths` と plugin・marketplace の sparse な clone がリポジトリのルートのファイルを含めない問題の修正
- 🛡️ [Tools] 名前に文字の向きの制御文字などを隠したファイルを Claude が送ると、Claude のアプリで別の名前に見える問題の修正（そのようなファイルは送らない）
- 🛡️🏛️ [Tools] WebFetch が呼び出しのたびに組織のポリシーと `CLAUDE_CODE_DISABLE_WEB_FETCH` を確かめ直さない問題の修正
- [Auth, CLI] トークンの更新中に終わると、`claude plugin` のコマンドと `claude mcp list` が Console のプロファイルからサインアウトさせる問題の修正
- [Auth, Usage] claude.ai のログインが切れたとき、クレジットの無い保存済みの Console のキーや `ant auth login` のプロファイルが使われて「Credit balance too low」と出る問題の修正
- [Auth, Sessions] 名前付きの Anthropic のプロファイルのセッションが、サインインを保てない古いバックグラウンドのサービスに渡される問題の修正（サービスの再起動を案内する）
- [Auth] サインインの前に開いたセッションが、サインインの後もサインアウト時の機能フラグのままになる問題の修正
- [Auth] 設定ディレクトリに `.oauth_refresh.lock.owner.tmp.*` のファイルが溜まる問題の修正
- [Auth] `/login` の「Sign in with your Console account」で、ブラウザーの手順の直後に Esc を押すと既存のログインが置き換わる問題の修正
- [Auth] サインインが失敗・取り消しになったのに、ブラウザーがサインインの成功のページを出すことがある問題の修正
- [Auth] `claude auth status` などの短いコマンドが Console のプロファイルにロックを残し、次のセッションが 1 分ほど止まる問題の修正
- 【macOS】[Auth] キーチェーンの応答が遅いとき、`/login` やトークンの更新に成功した直後に「Not logged in · Please run /login」が戻る問題の修正
- 🛡️ [Auth] 設定ファイルの保存が「Out of memory」で失敗したとき、Claude Code が起動しない不具合と、サインアウト時に保存された資格情報を消せない問題の修正
- 🛡️ [Auth, Sessions] バックグラウンドのセッションでサインインしたとき、前のアカウントのログインやほかの資格情報が残る問題の修正（コンピューター上のすべてのセッションで消す）
- 🛡️🏛️🔌 [Auth, Sessions, Usage] claude.ai のログインで始めたバックグラウンドのセッションが、バックグラウンドのサービスを起動したシェルの API キー・トークンを使って課金される問題の修正
- 🔌 [Auth, Network] ネットワーク上の何かが接続を受けたまま TLS のハンドシェイクに答えないとき、サインイン・トークンの更新・ログアウトが無期限に待つ問題の修正
- [Usage, Models] Fable を含むプランの Enterprise の席で、Fable に切り替えると「Draws from usage credits」の注記が出る問題の修正
- [Usage] 週の Fable の上限を超えた後、小さいモデルでの短い補助のリクエスト（セッションの名付けなど）で、「Now using usage credits」の通知が繰り返される・出ない問題の修正
- [Usage] ターミナルで、Fable の週の上限にリセットの時刻と選択肢のメニューが出ない問題の修正
- [Usage] 利用上限のメニューで選んだ待機が、リクエストを拒否されると黙って後のリセットへ移る問題の修正（メニューを開く）
- [Usage] 今の上限を読み込めなかったとき、利用額の上限のメニューが低い上限を勧める問題の修正
- [Usage] setup token と `CLAUDE_CODE_OAUTH_TOKEN` で `/usage` が上限のバーを隠す問題の修正（セッションと週のバーは残し、ほかが無い理由を示す）
- [Usage] `/usage` で、サブエージェントの種類の名前の横にセッション全体の割合を表示する不具合と、リクエストのあった時間だけを数えるのにセッションが 8 時間動いたと表示する問題の修正
- [Usage] `/stats` の Active days の合計が 1 日多い問題の修正
- [Network] 応答の途中で接続が切れたとき、「API Error: EPROTO: The TLS handshake failed」でターンが終わる問題の修正（従来のバージョンと同じく、途中までの応答を残すか再試行する）
- [Network] ストリーミングなしで送ったリクエストが、ストリーミングなら回復できるエラー（拒否された画像・thinking ブロック・beta ヘッダーなど）で失敗する問題の修正
- 🛡️ [Network] zstd で圧縮された応答のデコードのセキュリティの問題の修正
- 🔌 [Network] 証明書の名前の制約のエラーを何分も再試行する問題の修正（すぐに失敗し、直すべき所を示す）
- [Diffs, Terminal UI] フルスクリーン表示で、`/diff` が Claude の作業の終わりを待ってから diff のパネルを閉じる問題の修正

</details>

<details><summary>bug fix・VS Code（14 件）</summary>

- 【VS Code 拡張】[Models, Chat UI] Claude Code が別のモデルで再起動したときや Remote Control でモデルを切り替えたとき、モデルの選択のチェックが古いモデルに残る問題の修正
- 🏛️ 【VS Code 拡張】[Models, Chat UI] effort の選択が、組織か `maxEffortLevel` の設定による effort の上限を超えるレベルを出す問題の修正
- 【VS Code 拡張】[Permissions, Chat UI] 安全の確認が質問を出したとき、MCP のツールの権限の確認が理由を示さない問題の修正
- 【VS Code 拡張】[Enterprise, Chat UI] 組織の設定を読み込めなかったときのメッセージが、コマンドの再実行を勧める問題の修正（タブの Retry のリンクに合わせて再試行を勧める）
- 【VS Code 拡張】[Terminal UI] ウィンドウの再読み込みや再起動のたびに、開いているターミナルに「extensions want to relaunch the terminal」の警告が戻る問題の修正
- 【VS Code 拡張】[Voice] セッションを切り替えた後も、音声入力が録音を続ける問題の修正
- 【VS Code 拡張】[Auth, Chat UI] コードを貼り付けた後、サインインの画面にログインの選択肢が再び出る問題の修正（サインインが終わるまで「Signing in…」を表示する）
- 【VS Code 拡張】[Diffs] 改行が CRLF のファイルへの複数行の編集で、diff のタブが開かない問題の修正
- 【VS Code 拡張】[Chat UI] ツールの呼び出しを解析できずに捨てた応答が、Claude の再試行の後も表示される問題の修正
- 【VS Code 拡張】[Chat UI] コンパクションの要約の直後に続いたキューのメッセージが、会話やフォークから消える問題の修正
- 【VS Code 拡張】[Chat UI, Usage] 利用クレジットがオフのとき、「Buy usage credits on claude.ai」のボタンが Fable の支払いへの同意として扱われる問題の修正
- 【VS Code 拡張】[Chat UI] 最初のプロンプトの前に Claude のプロセスが再起動した新しいチャットで、「Couldn't load this conversation's saved history」が出る問題の修正
- 【VS Code 拡張・JetBrains】[Chat UI, Usage] 別のモデルを選んだ後も、パネルに「You've hit your Fable limit」の行が残る問題の修正
- 【VS Code 拡張・JetBrains】[Chat UI, Usage] 利用クレジットがオフや使い切りのとき、パネルの Fable の利用の警告が利用クレジットに触れる問題の修正

</details>

### 🧩 チームでの Claude Code 活用推進に関する観点

#### 追加

- [Plugins, CLI] `claude plugin validate` に、plugin の TypeScript の hooks モジュールの型の検査が加わる。見つかったものは警告で、`--strict` では失敗になる。
- [Mods, Plugins] `claude plugin validate` に、mod の `engine.create` hook が足す・隠す・置き換える `$` の名詞の表示が加わる。
- [Hooks, SDK] `claude -p` と SDK のセッションで、hook の実行が長引く間、30 秒ごとに進捗のハートビートを新たに送る。ホスト（Claude Desktop など）がターンを止まったとみなして終えないようにするため。
- [CLI, SDK] Claude Code を起動するプログラムが設定する新しい環境変数 `CLAUDE_CODE_RESUME_HINT_COMMAND` が加わり、終了時のヒントにそのプログラム自身の再開のコマンドを出せる。
- [Plugins] `claude plugin install --json` の結果に、まだ設定していない `userConfig` のオプションの数 `unsetOptionCount` が加わる。
- [Mods] mod のペインが描画のときに受け取る props に `isPromptCovered` が加わり、ダイアログやプロンプトの上の欄がプロンプトを覆っているかが分かる。

#### 仕様変更

- [Mods, Plugins] `claude plugin validate` が、`engine.create` の hook を決まった 1 つの形で書いていない mod を失敗にするように変わる。入れてある mod は引き続き読み込まれる。
- [Plugins] git のサブモジュールが、リポジトリが記録した commit にないとき、marketplace と plugin のインストールが失敗するように変わる。
- [Plugins, Hooks] plugin の `tool.list` の hook が足した・外したツールが、モデルとすべての agent に効くように変わる。
- [Plugins] plugin のインストールのコマンドが stderr に書いたとき、`claude plugin install` と `/plugin` が成功ではなく警告を出すように変わる。
- [Plugins] plugin の `agent` 設定が非推奨になる。引き続き効くが、起動時と `claude plugin list`・`claude plugin validate` で警告が出る。
- [Plugins, MCP] plugin の MCP のバンドル（`.mcpb`・`.dxt`）を、plugin のフォルダーの `.mcpb-cache` ではなく plugins のディレクトリの下に展開するように変わる。読み取り専用の plugin のフォルダーも読み込め、URL で取得したものは 1 回だけダウンロードし直す。
- [CLI] アカウントのデータがキャッシュに無い `claude -p` が、最初のリクエストの前にそのデータを待つように変わる。きれいな環境での最初の実行は数秒遅れて始まる。
- [Plugins] marketplace の `ref` に、ブランチかタグの上の任意のコミットの完全な ID を書けるように変わる。従来のバージョンのクライアントはこの指定を clone できず、その marketplace を読み込めない。
- 🏛️ [Plugins, Enterprise] managed の `extraKnownMarketplaces` で宣言した marketplace の扱い
  - 宣言した名前の marketplace は、ほかの出どころから追加できない。
  - ほかの出どころの同じ名前のエントリは隠れる。
  - 宣言した marketplace に載る plugin は、そこから入れ直す
  - 宣言していない出どころから引き継いだときの退避
    - 保存されたデータ: `cleanupPeriodDays` の期間
    - オプションと秘密: `claude plugin restore-set-aside` を実行するまで
- 🏛️ [Computer use, Enterprise] Claude Code を動かすアプリが提供する Claude in Chrome のツールも、組織の Claude in Chrome のポリシーに従うように変わる。
- 🏛️ [Plugins, Enterprise] managed settings が宣言・有効化し、`prependPlugins` か `appendPlugins` に並べたリモートの marketplace の plugin を、組織のものとして数えるように変わる。`pluginDigests` は非推奨になり、無視される。
- → 「セキュリティの観点」の「`claude -p` と SDK のセッションで、`AskUserQuestion` へのホストの答えが文書化されていない入力フィールド `afkTimeoutMs` を設定していると、拒否するように変わる。」
- → 「セキュリティの観点」の「Claude Code が自分で動かすプログラムの環境から外す資格情報」
- → 「セキュリティの観点」の「`PreToolUse` hook が「allow」を返した後で、ツールの権限の確認がエラーで失敗したとき、hook が答えなかったものとして判定するように変わる。」
- → 「セキュリティの観点」の「`PermissionRequest` hook が書き換えた入力でツールの権限の確認が失敗したとき、もう一度確認するか、答える人がいなければ呼び出しを拒否するように変わる。」
- → 「セキュリティの観点」の「クラウドで動くセッションでの `PostToolUse` hook の上書きの制限」
- → 「セキュリティの観点」の「plugin の読み込みで、plugin のフォルダーの中の安全でない一部のパスとリンクを飛ばし、`claude plugin validate` がそれを報告するように変わる。」
- → 「LLM Gateway 基盤運用の観点」の「プロキシの設定が `ALL_PROXY` だけのとき、plugin の marketplace と plugin のダウンロードが CONNECT のトンネルを使うように変わる。CONNECT を拒むプロキシでは失敗する。」
- → 「セキュリティの観点」の「コンテナにマウントした worktree やサブモジュールでの `-p` と SDK の実行で、`.claude/settings.local.json` の allow ルールを、フォルダーを信頼してからだけ当てるように変わる。」
- → 「セキュリティの観点」の「クラウドと self-hosted のセッションの接続を通じた、設定・権限ルール・hook・状態の問い合わせに、返す内容を減らすか拒否するように変わる。セッションで効く内容は変わらない。」

#### 細かな改善と bug fix

<details><summary>細かな改善（1 件）</summary>

- [Remote Control] `claude remote-control` が自分で止まったときに終了コード 4（単一セッションの実行は 0）、登録できないときに 69 で終わるように改善（サービスマネージャーが再起動できる）

</details>

<details><summary>bug fix（32 件）</summary>

- 🛡️ [Skills] 一部のフォントで空白に見えるバムン文字を含む skill・コマンドの名前を受け付ける問題の修正（拒否する）
- [Hooks] サブエージェントがコンパクションするとき、`PreCompact`・`PostCompact` とコンパクションの後の `SessionStart` の hook が `agent_id` と `agent_type` を受け取らない問題の修正
- [Hooks, Plugins] 新しいホームディレクトリでの最初の実行で、`--worktree` が `CLAUDE_CODE_PLUGIN_SEED_DIR` の plugin の `WorktreeCreate` hook を飛ばす問題の修正
- 【Linux】[Hooks] `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` を設定し `sandbox.enabled` がオフのとき、HTTP hook が HTTP 500 で失敗する問題の修正
- 【Windows】[Hooks] 作業ディレクトリのドライブ文字が小文字のとき、最初のシェルコマンドの後に、`watchPaths` で指定したパスの `FileChanged` hook が止まる問題の修正
- 🛡️ [Hooks, Permissions] ほかの hook の `defer` が先に終わって守れなかったとき、`PreToolUse` hook の ask が失われる問題の修正（再掲）
- 🛡️ [Hooks, Sessions] 再起動の後、再送された権限の答えを `UserPromptSubmit` hook がブロックすると、リモートのセッションが応答しない問題の修正（再送ではこの hook を実行しない）（再掲）
- 🛡️ [Hooks, MCP] 答えが 16 MiB を超えると、stdio・HTTP の MCP サーバーの `PreToolUse` の `mcp_tool` hook が飛ばされる問題の修正（ツールの呼び出しを拒否する）（再掲）
- 🛡️ [Hooks, Sessions] `CLAUDE_CODE_RESUME_INTERRUPTED_TURN` が、hook の `continue: false` で止めたターンを再実行する問題の修正（再掲）
- [Plugins] `--plugin-dir .` と `--plugin-dir ./builtin` で、組み込みの plugin の型ファイルが `builtin` フォルダーに書かれる問題の修正
- [Plugins, Web] claude.ai で有効にした `defaultEnabled: false` の plugin が、claude.ai のチャットのクラウドのセッションでオフのままになる問題の修正
- [Plugins] `npm`・`pip`・`uv`・`cargo`・`github`・`gh` という名前の marketplace が、予約名として拒否される問題の修正
- [Plugins] plugin の marketplace の `renames` の 1 つの不正なエントリで、ほかの名前の変更まで無視される問題の修正
- [Plugins] `claude plugin eval --output-dir ''` がレポートを現在のフォルダーに書く問題の修正（エラーで終わる）
- 🛡️ 【VS Code 拡張】[Plugins, Permissions] plugin の権限の依頼で、隠れた文字を含む plugin の名前をそのまま表示する問題の修正（「a plugin」と表示する）
- 🏛️ [Plugins, SDK] SDK のセッションで、managed settings が有効にする plugin の読み込みエラーがデバッグログにしか出ない問題の修正（`init.plugin_errors` に並ぶ）
- [MCP] MCP のリンクの確認で、http でないリンクに、開かないことを伝えずに Accept を出す問題の修正
- [MCP, SDK] Agent SDK のアプリや `claude -p` の呼び出し元が MCP サーバーを外して足し直し、その間にツールの呼び出しがあると、サーバーがツールなしで切断されたままになる問題の修正
- [MCP] ヘッドレスのモードで、ツールの呼び出しの間にサーバーの接続が入れ替わると、MCP の elicitation のリクエストが確認なしに取り消される問題の修正
- [MCP, SDK] ツールの呼び出しが MCP サーバーにつなぎ直した後、SDK のホストからの MCP のツールの呼び出しが「Not connected」と答える問題の修正
- 🛡️ [MCP, Auth] サーバーがリダイレクトしたとき、MCP の OAuth のリクエストがリフレッシュトークンなどの秘密を別のホストへ送る問題の修正
- [Mods] 読み込み直しに失敗した直後に作ったファイルを、mod のホットリロードが無視することがある問題の修正
- 🛡️ [Mods, Permissions] mod が Claude Code 自身の確認の質問の文言を書き換えられる問題の修正
- 🛡️ [Sandbox, SDK] サンドボックスをオンにする `--settings` や SDK の設定が検証に失敗したとき、`claude -p` と Agent SDK がサンドボックスなしで Bash を動かす問題の修正（起動時に止まり、不正な設定を名指す）（再掲）
- [CLI] `claude -p` が、バックグラウンドのコマンドの制限時間を実際の 10 分ではなく 30 分と Claude に伝えることがある問題の修正
- [CLI, Auth] `claude -p` の claude.ai のログインの終了の警告が、`claude auth logout` で保存済みの MCP サーバーのログインと plugin の秘密も消えることを伝えない問題の修正
- [CLI, Mods] `--plugin-dir` の mod の hook が止まったり hook のワーカーを落としたりすると、text 出力の `claude -p` が stderr に何も出さない問題の修正
- 【Linux】[CLI] 満杯の NFS のエクスポートや使い切った NFS のクォータでトランスクリプトの行が失われたとき、`claude -p` が何も出さずに終了コード 0 で終わる問題の修正（エラーを出し、text と json の出力では 1 で終わる）
- 🛡️ [CLI] ターミナルへの `claude -p` のテキスト出力が、文字の装飾以外の制御シーケンスをそのまま通す問題の修正（パイプとファイルへの出力は変わらない）（再掲）
- 🏛️ [CLI, Models] 設定が求めたモデルを禁じているとき、text 出力の `claude -p` が黙って別のモデルを使う問題の修正（stderr に警告を出す）
- 🏛️ [CLI] `claude -p` が実行のたびに `deniedModels` と `availableModels` のエントリについての注記を出す問題の修正（`/status` と `claude doctor` には引き続き出る）
- [SDK, Hooks] Claude Code を組み込むアプリで、自分の `PreToolUse` hook とほかの hook がどちらも ask を返したときに、返る ask の理由を取り違える問題の修正
- [SDK, MCP] 起動の後に設定が `CLAUDE_CODE_MCP_STARTUP_WAIT_MS` を下げたとき、SDK のセッションが `--allowedTools` や `mcp_tool` hook が名指す MCP サーバーに最初のターンまで 2 秒未満しか与えない問題の修正
- [SDK, MCP] SDK のホストが MCP サーバーのツールの一覧に null の項目を送ると、ヘッドレスのセッションが終わる問題の修正
- [SDK] Agent SDK の `applyFlagSettings()` の呼び出しで、1 つの不正な値がそれまでの呼び出しの設定をすべて黙って捨てる問題の修正（そうなる呼び出しはエラーで拒否する）
- 🏛️ [SDK, Enterprise] Agent SDK の `managedSettings` が、Remote Control・エージェントビュー・Workflows・Artifact をオフにする設定を無視する問題の修正
- [Web, MCP] plugin が別の URL で載せているとき、クラウドのセッションで Claude が動いている Atlassian・Asana・Sentry のコネクタを失敗したと言う問題の修正
- 🏛️ [Tools, Hooks] 編集に失敗したとき（権限の確認の間にノートブックが変わったときなど）、`NotebookEdit` が hook とテレメトリーに成功と報告する問題の修正

</details>

### 🛡️ セキュリティの観点

#### 仕様変更

- [Web, Sandbox] `sandbox.failIfUnavailable` があっても、Claude Code on the web とクラウドの scheduled tasks が始まるように変わる。ホストされたコンテナにはコマンドのサンドボックスが無いため。
- 🧩 [SDK, Tools] `claude -p` と SDK のセッションで、`AskUserQuestion` へのホストの答えが文書化されていない入力フィールド `afkTimeoutMs` を設定していると、拒否するように変わる。
- 🧩 [Tools, Auth] Claude Code が自分で動かすプログラムの環境から外す資格情報
  - ripgrep とほとんどの内部の git コマンド: サインインのトークンと API キーのほとんどを持たずに動く。このような git コマンドの下で動く資格情報のヘルパーや hook からは見えなくなる。
  - サンドボックスが自分のために起動するプログラム（ネットワークのブリッジなど）: サインインのトークンと API キーを持たずに動く。
  - ripgrep・ローカルの git コマンド・サンドボックスの実行環境の補助プログラム: mTLS のクライアント鍵のパスフレーズを持たずに動く。
- 🧩 [Hooks, Permissions] `PreToolUse` hook が「allow」を返した後で、ツールの権限の確認がエラーで失敗したとき、hook が答えなかったものとして判定するように変わる。
- 🧩 [Hooks, Permissions] `PermissionRequest` hook が書き換えた入力でツールの権限の確認が失敗したとき、もう一度確認するか、答える人がいなければ呼び出しを拒否するように変わる。
- 🧩 [Hooks, Scheduled tasks] クラウドで動くセッションでの `PostToolUse` hook の上書きの制限
  - クラウドの scheduled tasks: 自分の設定の `PostToolUse` hook が、`ExitPlanMode` の結果の計画を置き換えられない。
  - Cowork のクラウドのセッション: `PostToolUse` hook が、`AskUserQuestion` への答えと `ExitPlanMode` の結果の計画を置き換えられず、Claude は元の内容を読む。
- 🧩 [Plugins] plugin の読み込みで、plugin のフォルダーの中の安全でない一部のパスとリンクを飛ばし、`claude plugin validate` がそれを報告するように変わる。
- 🧩 [Permissions, SDK] コンテナにマウントした worktree やサブモジュールでの `-p` と SDK の実行で、`.claude/settings.local.json` の allow ルールを、フォルダーを信頼してからだけ当てるように変わる。
- 🧩🏛️ [Web, Self-hosted runner] クラウドと self-hosted のセッションの接続を通じた、設定・権限ルール・hook・状態の問い合わせに、返す内容を減らすか拒否するように変わる。セッションで効く内容は変わらない。
- 🏛️ [Gateway, MCP] Claude apps gateway の `policy_mode: layered` で、managed の MCP サーバーが、一致するすべてのポリシー（`match: {}` を含む）の和になるように変わる。すでにこのモードの gateway は、更新の後に配る MCP サーバーが増える。
- 🏛️ [Telemetry] OpenTelemetry の出力で名前を記録する MCP サーバーが、現在のコネクタのディレクトリに従うように変わる。
- 🏛️ [Self-hosted runner] self-hosted runner が、セッションのフォルダーかリポジトリのパスがシンボリックリンクのセッションを拒否するように変わる（`checkout` hook のチェックアウトを除く）。

#### 細かな改善と bug fix

<details><summary>細かな改善（1 件）</summary>

- 🏛️ [Gateway] Claude apps gateway のエラーメッセージで、gateway のアドレスをユーザー名・パスワード抜きで表示するように改善

</details>

<details><summary>bug fix（11 件）</summary>

- 🧩 [Skills] 一部のフォントで空白に見えるバムン文字を含む skill・コマンドの名前を受け付ける問題の修正（拒否する）（再掲）
- 🧩 [Hooks, Permissions] ほかの hook の `defer` が先に終わって守れなかったとき、`PreToolUse` hook の ask が失われる問題の修正
- 🧩 [Hooks, Sessions] 再起動の後、再送された権限の答えを `UserPromptSubmit` hook がブロックすると、リモートのセッションが応答しない問題の修正（再送ではこの hook を実行しない）
- 🧩 [Hooks, MCP] 答えが 16 MiB を超えると、stdio・HTTP の MCP サーバーの `PreToolUse` の `mcp_tool` hook が飛ばされる問題の修正（ツールの呼び出しを拒否する）
- 🧩 [Hooks, Sessions] `CLAUDE_CODE_RESUME_INTERRUPTED_TURN` が、hook の `continue: false` で止めたターンを再実行する問題の修正
- 🧩 【VS Code 拡張】[Plugins, Permissions] plugin の権限の依頼で、隠れた文字を含む plugin の名前をそのまま表示する問題の修正（「a plugin」と表示する）（再掲）
- 🧩 [MCP, Auth] サーバーがリダイレクトしたとき、MCP の OAuth のリクエストがリフレッシュトークンなどの秘密を別のホストへ送る問題の修正（再掲）
- 🧩 [Mods, Permissions] mod が Claude Code 自身の確認の質問の文言を書き換えられる問題の修正（再掲）
- 【Linux】[Permissions] `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` を設定しているとき、読み取り専用の git のコマンドが承認を求める、または `claude -p` で拒否される問題の修正
- 🔌 [Auto mode, Models] `ANTHROPIC_BASE_URL` のゲートウェイの背後で、ゲートウェイ上の名前に「haiku」を含むモデルで auto モードが動く問題の修正（`claude-haiku-5-5` 以外は、Haiku 4.5 と同じく拒否する）（再掲）
- 🧩 [Sandbox, SDK] サンドボックスをオンにする `--settings` や SDK の設定が検証に失敗したとき、`claude -p` と Agent SDK がサンドボックスなしで Bash を動かす問題の修正（起動時に止まり、不正な設定を名指す）
- 🏛️🔌 [Enterprise, Network] managed settings のファイルの読み込みに失敗したとき、起動時のリクエストが組織の managed のプロキシ・CA の設定から、利用者が設定したものへ切り替わる問題の修正
- 🧩 [CLI] ターミナルへの `claude -p` のテキスト出力が、文字の装飾以外の制御シーケンスをそのまま通す問題の修正（パイプとファイルへの出力は変わらない）
- 🏛️ 【Bedrock】[Providers, Enterprise] managed の `allowedProviders` が許可していないのに、トークン数の計算で会話を Amazon Bedrock に送る問題の修正
- 🏛️ [Telemetry] `OTEL_LOG_ASSISTANT_RESPONSES=0` なのに、OpenTelemetry の `user_prompt` のイベントと対話のスパンにバックグラウンドの agent の応答が記録される問題の修正
- 🏛️ [Telemetry] 公式の plugin の skill が起動したユーザー定義のサブエージェントで、OpenTelemetry の `agent.name` が `custom` ではなくその名前になる問題の修正

</details>

### 🏛️ チームでの Claude Code 利用統制に関する観点

#### 仕様変更

- [Telemetry] 非対話のセッションの OpenTelemetry の hook のイベントで、Bash・PowerShell の呼び出しの後の 2 つの組み込みの hook を `num_hooks` と `num_success` に数えないように変わる。
- [Self-hosted runner, Sessions] self-hosted runner で、実行中のツールの中でコネクタの承認やサインインを待つセッションが、待機や寿命の上限で一時停止として解放されるように変わる。遅れて届いた答えは新しい clone から再開する。

#### 細かな改善と bug fix

<details><summary>細かな改善（4 件）</summary>

- [Gateway, Usage] Claude apps gateway の負荷の高いレプリカで、利用上限の確認を飛ばすことが減り、利用額を早く記録するように改善
- [Gateway, Auth] Claude apps gateway のサインインの上限のメッセージ（Claude Code と `/device` のページ）で、gateway の設定の名前を出さないように改善（gateway のログには残る）
- [Gateway, Usage] Claude apps gateway の利用上限のエラーで、リセットの時刻を現地時間で表示するように改善
- [Gateway] Claude apps gateway の `/v1/models` で、どの upstream でもコンテキストウィンドウが確かなモデルに `max_input_tokens` を示すように改善

</details>

<details><summary>bug fix（18 件）</summary>

- [Enterprise] 別のプログラムが書き直している最中に、起動時に managed settings（`managed-settings.json`・`managed-settings.d`）を読み落とすことがある問題の修正（もう一度読む）
- [Enterprise] リンクした managed settings のファイルを読めなかったのに、`claude doctor` と `/status` がまだ読んでいると表示する問題の修正
- [Enterprise] すでに動いているセッションで、managed の `strictPluginOnlyCustomization` による agent と skill の固定が効かない問題の修正
- 【macOS】[Enterprise] 有効な MDM のプロファイルの読み込みが遅いとき、起動時に「Unable to read managed policy settings」が出る問題の修正（1 回読み直し、タイムアウトはタイムアウトとして報告する）
- [Terminal UI] 組織のポリシーがクラウドのセッションを拒否しているのに、Slack アプリのヒントが出る問題の修正
- [Computer use] 組織のポリシーが Claude in Chrome をオフにしているとき、対話の `--chrome` のセッションが理由を示さずに Claude in Chrome なしで始まる問題の修正（1 行で知らせる）
- [Web, Self-hosted runner] 一時停止したセッションをメッセージを送らずに開き直したとき、self-hosted のセッションが起動の後も「Starting Claude Code」のままになる問題の修正
- [Web, Self-hosted runner] self-hosted の環境の一時停止したセッションで、「Session paused」の帯の下に「Sending」と Stop のボタンが残ることがある問題の修正
- [Web, Self-hosted runner] self-hosted runner が答えを待っているセッションを手放した後、開いたままのタブから承認の確認が消えることがある問題の修正
- [Gateway] `desktop` の設定に gateway より新しいフィールド（managed の MCP サーバーの `oauth.omitResource` など）があると、Claude apps gateway が起動しない問題の修正（警告して配る）
- [Gateway, Auth] Claude apps gateway のサインインが切れた後にセッションが失敗し続ける問題の修正（別のターミナルで `/login` し直すと、次のメッセージから続く）
- [Gateway] Claude apps gateway の JSON のログで、メッセージの改行などの制御文字を 2 重にエスケープする問題の修正
- [Telemetry] `otlp` のエクスポーターにエンドポイントがあり `OTEL_EXPORTER_OTLP_PROTOCOL` が無いとき、OpenTelemetry のエクスポートが黙って失敗する問題の修正（既定で `http/protobuf` を使う）
- [Telemetry] `OTEL_RESOURCE_ATTRIBUTES` の 1 つの不正なエントリで、その変数の属性がすべて OpenTelemetry のリソースから落ちる問題の修正（ほかは残し、`/status` が外したものを示す）
- [Telemetry] ツールの呼び出し中に送ったメッセージで、OpenTelemetry の `user_prompt` イベントが欠ける問題の修正（`delivery.mode: "mid_turn"` と実行中のターンの `prompt.id` を持つ）
- [Telemetry] VS Code でキューに入れたメッセージが 1 つのターンにまとまったときや、メッセージに画像があったとき、OpenTelemetry の `user_prompt` イベントが前のメッセージの本文を欠く問題の修正
- 🔌 [Telemetry, Network] 既定の `localhost:4318` のエンドポイントへの OpenTelemetry のエクスポートが、設定したプロキシを通る問題の修正（再掲）
- 🔌 [Telemetry, Network] プロキシからコレクターへの接続に 10 秒を超えると OpenTelemetry のエクスポートが失敗する問題の修正（25 秒に延ばし、`OTEL_EXPORTER_OTLP_TIMEOUT` で許す最大も 25 秒に。従来は 30 秒）（再掲）
- 【VS Code 拡張】[Auth, Chat UI] managed の `allowedProviders` が拒否するサインインを、サインインの画面が出す問題の修正
- [Self-hosted runner] 複数のリポジトリを持つ self-hosted runner のセッションで、途中で追加したリポジトリを使えない問題の修正

</details>

### 🔌 LLM Gateway 基盤運用の観点

#### 仕様変更

- 🧩 [Plugins, Network] プロキシの設定が `ALL_PROXY` だけのとき、plugin の marketplace と plugin のダウンロードが CONNECT のトンネルを使うように変わる。CONNECT を拒むプロキシでは失敗する。

#### 細かな改善と bug fix

<details><summary>細かな改善（1 件）</summary>

- 【VS Code 拡張】[Auth, Network] TLS を検査するプロキシの背後でのサインインのエラーで、証明書の失敗のときに、ターミナルと同じくすべきことを示すように改善

</details>

<details><summary>bug fix（10 件）</summary>

- 🛡️ [Auto mode, Models] `ANTHROPIC_BASE_URL` のゲートウェイの背後で、ゲートウェイ上の名前に「haiku」を含むモデルで auto モードが動く問題の修正（`claude-haiku-5-5` 以外は、Haiku 4.5 と同じく拒否する）
- 🛡️🏛️ [Enterprise, Network] managed settings のファイルの読み込みに失敗したとき、起動時のリクエストが組織の managed のプロキシ・CA の設定から、利用者が設定したものへ切り替わる問題の修正（再掲）
- [Computer use, Network] 接続を止めるプロキシの背後で、Claude in Chrome と computer use のサーバーのプロセスが親の終了後も残る問題の修正
- [Web, Remote Control] クラウドと Remote Control のセッションで Claude が送るファイルが、プロキシから HTTP 507 を受けるとすぐに失敗する問題の修正（もう 1 回試す）
- [Providers, Auth] 3 つ以上のセッションが同時に新しいサインインを要するとき、`awsAuthRefresh` のコマンドが 1 回のリクエストで 2 回動くことがある問題の修正
- 【Bedrock】[Providers] Amazon Bedrock がアカウントにモデルを使わせないとき、エラーが AWS の資格情報の更新を勧める問題の修正（モデルの有効化を案内する）
- 🏛️ [Telemetry, Network] 既定の `localhost:4318` のエンドポイントへの OpenTelemetry のエクスポートが、設定したプロキシを通る問題の修正
- 🏛️ [Telemetry, Network] プロキシからコレクターへの接続に 10 秒を超えると OpenTelemetry のエクスポートが失敗する問題の修正（25 秒に延ばし、`OTEL_EXPORTER_OTLP_TIMEOUT` で許す最大も 25 秒に。従来は 30 秒）
- [Auth] `HOME` 環境変数なしで起動すると、AWS の `credential_process` のヘルパーが失敗する問題の修正
- [Usage, Auth] 独自の `X-Api-Key` ヘッダーを設定しているとき、課金の通知が `ant auth login` の組織の名前を出す問題の修正
- [Network] TLS を検査するプロキシに `https://` で接続しているとき、証明書のエラーが続くことがある問題の修正

</details>
