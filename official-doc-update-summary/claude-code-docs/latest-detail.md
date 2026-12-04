---
対象期間: 2026年12月02日 〜 2026年12月03日
作成日: 2026-12-03
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、使用上限に達した後も少しの間作業を続けられる枠（wrap-up allowance）と、チャットやクラウドのセッションをプロジェクトへ移す手順、VS Code の新しい見た目の切り替え手順と Mermaid の図の表示が中心です。ステータスラインの使用率が auto-compact の窓を基準にするようになり、changelog には Enterprise Admin Console で管理する組織向けの追加と修正が多く並びました**。差分に現れたのは 65 ページ（changelog を含む）で、このうち `vs-code` と `agent-view` の 2 ページが 50 行以上変わった大幅更新です（`agent-view` は主に節の書き直しと短縮です）。changelog には v2.1.336（182 項目）が加わりました。新規ページと新着情報のページはなく、`llms.txt` は変わっていません。`llms-full.txt` の生の差分は追加 571・削除 243 で、総行数は 139,168 行から 139,496 行になりました。

主要なものを以下に挙げます。

1. claude.ai のプランの 5 時間の使用上限にタスクの途中で達しても、区切りまで少しの間作業を続けられる枠の節が `interactive-mode` にできた（週の上限に数えられる）
2. claude.ai のチャットとクラウドのセッションを **Move to project** でプロジェクトに移し、スレッドとして続けられるようになった（Pro と Max で段階的に提供）
3. VS Code の新しい見た目をオン・オフする手順（`claudeCode.newLook`、v2.1.333 以降）と、新しい見た目で返答の `mermaid` のコードブロックを図として表示する節ができた
4. ステータスラインの `used_percentage` が、モデルのコンテキストの窓全体ではなく auto-compact の窓に対する割合になった（v2.1.336 以降）
5. changelog の v2.1.336 に、Enterprise Admin Console で管理する組織向けの追加（フックとステータスライン、ベース URL、管理設定 `allowedAdminConsoleOrgUUIDs` など）と関連の修正が並んだ。今回、これにあたる通常ページの変更はない
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**使用上限に達した後も少しの間作業を続けられる枠が載った**](#1-使用上限に達した後も少しの間作業を続けられる枠が載った):  
  `interactive-mode` に h2「Keep working briefly past a usage limit」ができました。claude.ai のプランの 5 時間の使用上限にタスクの途中で達すると、Claude は区切りのよいところまで締めくくりの枠（wrap-up allowance）で作業を続けられ、その分は週の上限に数えられます
2. [**チャットとクラウドのセッションをプロジェクトに移せるようになった**](#2-チャットとクラウドのセッションをプロジェクトに移せるようになった):  
  `claude-projects` に h3「Move a chat or cloud session into a project」と h4 ができました。メニューの **Move to project** で claude.ai のチャットかクラウドのセッションをプロジェクトに移すと、写しからスレッドが始まり、元はアーカイブされます（Pro と Max で段階的に提供）
3. [**VS Code の新しい見た目の切り替え手順と Mermaid の図が載った**](#3-vs-code-の新しい見た目の切り替え手順と-mermaid-の図が載った):  
  `vs-code` に h3「Turn the new look on or off」と「Mermaid diagrams in responses」ができました。New Look の設定（`claudeCode.newLook`）を **User** タブで変えてウィンドウを再読み込みし、新しい見た目では返答の `mermaid` のコードブロックが図として表示されます
4. [**ステータスラインの使用率が auto-compact の窓を基準にするようになった**](#4-ステータスラインの使用率が-auto-compact-の窓を基準にするようになった):  
  `statusline` の「Context window fields」が書き直されました。ローカルのセッションの `used_percentage` は `total_input_tokens` の auto-compact の窓に対する割合で、v2.1.336 より前は `context_window_size` に対する割合でした
5. [**Enterprise Admin Console で管理する組織向けの変更が changelog に並んだ**](#5-enterprise-admin-console-で管理する組織向けの変更が-changelog-に並んだ):  
  v2.1.336 に、組織の設定へのフックとステータスラインの追加、Bedrock などの接続のベース URL、Bedrock のプロキシへの ID プロバイダーでのサインイン、管理設定 `allowedAdminConsoleOrgUUIDs` などが加わりました。今回、これにあたる通常ページの変更はありません
<!-- light:highlight-list:end -->

## 1. 使用上限に達した後も少しの間作業を続けられる枠が載った

**`interactive-mode` に h2「Keep working briefly past a usage limit」ができました。** claude.ai のプランの 5 時間の使用上限にタスクの途中で達すると、Claude は区切りのよいところまで少しの間作業を続けられます。この作業は締めくくりの枠（wrap-up allowance）で走り、週の上限に数えられます。

- **表示**: 枠を使っている間、プロンプトの下に `Usage limit reached · wrapping up · limit resets 3:45pm · clau.de/wrap-up` のように始まる行が出ます
- **枠が終わった後**: 作業を続けるには Claude Code のプロンプトで `/usage-credits` を実行するか、上限のリセットを待ちます（「Wait for a usage limit to reset」）
- **対象と頻度**: 誰が対象になり、どれくらいの頻度で枠が当たるかは、ヘルプセンターの「Claude Code Wrap-Up Allowance」を見るよう案内しています

`errors` の「Find your error」の表にも `Usage limit reached · wrapping up` の行ができ、この節を指しています。changelog の v2.1.336 にはこれにあたる項目はありません。

- [インタラクティブモード - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/interactive-mode#keep-working-briefly-past-a-usage-limit)
- [Interactive mode - Claude Code Docs (English)](https://code.claude.com/docs/en/interactive-mode#keep-working-briefly-past-a-usage-limit)

## 2. チャットとクラウドのセッションをプロジェクトに移せるようになった

**`claude-projects` の「Create a project」の下に h3「Move a chat or cloud session into a project」ができました（HTML の id は `#move-into-a-project`）。** claude.ai のチャットかクラウドのセッションをプロジェクトに移すと、そこでスレッドとして続きます。チャットかセッションのメニューで **Move to project** を選び、プロジェクトを選んで確定します。**Move to project** は Pro と Max のプランで段階的に提供中です。

h4「Find or delete a moved chat or session」は、移した後の扱いを述べています。新しいスレッドは写しから始まり、元はアーカイブされます。

- **チャット**: スレッドにはチャットのメッセージとファイルが入ります。元はチャットの一覧の **Archived** にあり、削除はできますがアーカイブの解除はできません
- **クラウドのセッション**: スレッドにはセッションのメッセージが入りますが、添付は入りません。元はアーカイブしたセッションの中にあり、削除もアーカイブの解除もできます
- **削除の連動**: プロジェクトを削除するか、スレッドのメニューで **Delete thread** を選ぶと、アーカイブした元もたいてい削除されます（まだアーカイブに残っていればそこで削除します）。元だけを削除しても、スレッドとそのファイルはプロジェクトに残ります。スレッドを削除しても、プロジェクトの会話とほかのスレッドは Claude がすでにそこから読んだ内容を保ちます

「Start from an existing session」には、クラウドのセッションのメニューに **Continue in project** でなく **Move to project** が出ていればこの節を見る、という案内が加わりました。「Limitations」も、作業を取り込むにはチャットかクラウドのセッションの **Move to project** か、セッションのメニューにそれが出る場合の **Continue in project** を使う、という書き方になっています（これまでは **Continue in project** がクラウドのセッションの作業を取り込む一方向だけ、でした）。changelog の v2.1.336 にはこれにあたる項目はありません。

- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#move-into-a-project)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#move-into-a-project)

## 3. VS Code の新しい見た目の切り替え手順と Mermaid の図が載った

**`vs-code` の「Customize your workflow」に h3「Turn the new look on or off」ができました。** VS Code の Claude Code の新しい見た目を使うか以前の見た目に戻すには、New Look の設定を変えてウィンドウを再読み込みします。Claude Code v2.1.333 以降が要ります。

1. **User タブで設定を開く**: New Look の設定を開くか、VS Code の設定で `claudeCode.newLook` を検索し、**User** タブを選びます。拡張機能は **Workspace** タブの値を無視します
2. **オンかオフにする**: 新しい見た目にはチェックボックスをオンに、以前の見た目にはオフにします。v2.1.335 より前は、ドロップダウンから **On**（`true`）か **Off**（`false`）を選びます
3. **ウィンドウを再読み込みする**: 開いている各ウィンドウでコマンドパレットから **Developer: Reload Window** を実行します。新しい見た目が出なければ、VS Code と拡張機能を更新してもう一度再読み込みします

拡張機能の設定の表にも `newLook`（既定は `false`。ウィンドウの再読み込みと v2.1.333 以降が要る）の行ができました。

**「Use the prompt box」の下には h3「Mermaid diagrams in responses」ができました。** Claude の返答の `mermaid` のコードブロックをチャットパネルで図として見るには、既定でオフの新しい見た目をオンにします。図には拡張機能の v2.1.334 以降が要ります。`This diagram couldn’t be drawn. Showing its source.` と出たら、図を直すか短くするか、フローチャートのような別の種類の図を使うよう Claude に頼みます。VS Code のスクリーンリーダーのモードでは、**Show diagram** をクリックするまで `mermaid` のコードブロックはソースのまま表示されます。

changelog の v2.1.336 には新しい見た目についての改善と修正が多く並びますが（後述の軽微な更新を参照）、切り替えの手順と Mermaid の図そのものにあたる項目はありません。

- [VS Code で Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/vs-code#turn-the-new-look-on-or-off)
- [Use Claude Code in VS Code - Claude Code Docs (English)](https://code.claude.com/docs/en/vs-code#turn-the-new-look-on-or-off)
- [VS Code で Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/vs-code#mermaid-diagrams-in-responses)
- [Use Claude Code in VS Code - Claude Code Docs (English)](https://code.claude.com/docs/en/vs-code#mermaid-diagrams-in-responses)

## 4. ステータスラインの使用率が auto-compact の窓を基準にするようになった

**`statusline` の「Context window fields」が書き直されました。** ローカルのセッションでは、`used_percentage` は `total_input_tokens` の auto-compact の窓に対する割合で、auto-compact がオフなら `context_window_size` に対する割合です。モデルのコンテキストの窓全体に対する使用量を追うには `total_input_tokens * 100 / context_window_size` を計算します。v2.1.336 より前は、`used_percentage` は `context_window_size` に対する割合でした。

- **外れた説明**: `used_percentage` は入力のトークンだけ（`input_tokens + cache_creation_input_tokens + cache_read_input_tokens`）から計算し、`current_usage` から手で計算するなら同じ式を使う、という 2 文が外れました
- **フィールドの表**: `context_window.used_percentage` は「Context window fields」で説明するあらかじめ計算した使用率、`context_window.remaining_percentage` は「`100` から `used_percentage` を引いた値」になりました
- **ほかのページ**: `model-config` の `CLAUDE_CODE_AUTO_COMPACT_WINDOW` の項目からは「ステータスラインの `used_percentage` はモデルの窓全体に対して測るので、この変数を設定している間はコンパクションの時期を示さない」という文が、「Compaction near 400K on a 1M model」からは「`used_percentage` は約 37% を示す」という文が外れました。`env-vars` の `CLAUDE_CODE_AUTO_COMPACT_WINDOW` からも、ステータスラインの `used_percentage` への影響の案内が外れています

changelog の v2.1.336 にも「ステータスラインの `used_percentage` と `remaining_percentage` を `/context` と同じく auto-compact の窓に対して数えるよう修正。窓全体には `total_input_tokens / context_window_size` を使う」とあります。

- [ステータスラインをカスタマイズする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/statusline#context-window-fields)
- [Customize your status line - Claude Code Docs (English)](https://code.claude.com/docs/en/statusline#context-window-fields)

## 5. Enterprise Admin Console で管理する組織向けの変更が changelog に並んだ

**changelog の v2.1.336 には、Anthropic の Enterprise Admin Console で管理する組織にかかわる項目が多く並びました。** 主なものは次のとおりです。

- **組織の設定の対象**: Claude Code が組織から適用する設定に、フックとステータスラインが加わりました（コンソールにすでに保存してあるフックを含む）
- **接続**: Amazon Bedrock・Mantle・Google Cloud の Agent Platform・Microsoft Foundry の接続でベース URL に対応しました。ベース URL のない AWS GovCloud の Amazon Bedrock の接続は FIPS のエンドポイントを使います。管理のフック・管理の MCP サーバー・認証情報のヘルパーは、組織が設定する `ANTHROPIC_BASE_URL` を受け取らなくなりました
- **サインイン**: 管理者が `/gateway-sign-in/callback` のアドレスを登録すると、`/login` で Amazon Bedrock のプロキシに ID プロバイダーを通じてサインインできます
- **`/status`**: 組織が選んだ AWS のプロファイルと、組織のサインインと自分の `ANTHROPIC_BASE_URL` との関係を示す行が加わりました
- **管理設定 `allowedAdminConsoleOrgUUIDs`**: サインインの後に Enterprise Admin Console の組織の設定を適用します。`forceLoginOrgUUID` と違い、API キーとトークンも引き続き使えます
- **修正**: 誤って `/login` を勧める、`claude auth login` の後に最初の起動の設定がまたサインインを求める、OpenTelemetry のメトリクスの temporality が無視される、`/status` がコンピューターの管理設定を飛ばしたと挙げる、サンドボックスの Bash ツールからの `claude -p` が拒まれる、などの問題が直りました（VS Code の拡張機能の修正を含む。一覧は後述の軽微な更新）

今回の差分では、これらにあたる通常ページの変更はありません。`allowedAdminConsoleOrgUUIDs` は `llms-full.txt` の changelog にしか現れず、`settings-reference` にも項目はありません。本サマリの方針どおり changelog へのリンクは付けず、対応する通常ページの節を確かめられなかったためリンクを省いています。

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のまま変わらず、`llms-full.txt` の `Source:` の行も 225 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Use Claude Code in VS Code**](#1-use-claude-code-in-vs-code) ([日本語](https://code.claude.com/docs/ja/vs-code#toggle-focus-and-open-tabs-on-windows) / [English](https://code.claude.com/docs/en/vs-code#toggle-focus-and-open-tabs-on-windows)):  
  60 行（追加 48・削除 12）が変わりました。新しい見た目の切り替えと Mermaid の図（ハイライト 3）のほか、Windows のショートカットが `Alt+Y` と `Shift+Alt+Y` になり、TLS を検査するプロキシの裏での音声入力のエラーの表示が改められました
- [**Manage multiple agents with agent view**](#2-manage-multiple-agents-with-agent-view) ([日本語](https://code.claude.com/docs/ja/agent-view#switch-sessions-without-leaving-the-terminal) / [English](https://code.claude.com/docs/en/agent-view#switch-sessions-without-leaving-the-terminal)):  
  51 行（追加 16・削除 35）が変わりました。`←` でセッションをバックグラウンドに移す「Switch sessions without leaving the terminal」が短く書き直され、h5「Prompts sent as the session moves to the background」は移るときに止まる作業の一覧に畳まれました
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。2 回載るページ（`cloud-environments`・`model-config`・`permissions` など）は写しごとに数えています。今回はページの並びの変化も、内容がそのまま移ったページもありません。大幅更新の 2 ページに次いで多いのは `hooks` の 40 行（追加 24・削除 16）、`agent-sdk/mcp` の 37 行、`errors` の 33 行で、どれも 50 行に届きません。changelog（追加 198）は軽微な更新でまとめます。

## 1. Use Claude Code in VS Code

**`vs-code` は 60 行（追加 48・削除 12）が変わり、`llms-full.txt` の中のページは 1,193 行から 1,229 行になりました。** 見出しは h3 が 3 つ（「Mermaid diagrams in responses」「Turn the new look on or off」「Toggle focus and open tabs on Windows」）と h4「Add your proxy's CA certificate」が加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **新しい見た目と Mermaid の図**: 詳細はハイライト 3 参照
- **Windows のショートカット**: 「VS Code commands and shortcuts」の表で、Focus Input は Windows で `Alt+Y`、Open in New Tab は Windows で `Shift+Alt+Y` になりました（Mac と Linux はこれまでどおり）。新しい h3「Toggle focus and open tabs on Windows」は、これらには Claude Code v2.1.335 以降が要り、それより前の版なら拡張機能のビューで更新する、Windows の VS Code が WSL・SSH のホスト・dev container に接続しているときも同じ 2 つのショートカットを使う、と述べています
- **アーカイブしたセッションの復元**: 「Resume past conversations」の 1 つのセッションの復元に、Claude Code v2.1.336 以降ではアーカイブしたセッションを開いてプロンプトを送っても戻せる、と加わりました
- **音声入力とプロキシ（「Dictation or the Web tab fails behind a TLS-inspecting proxy」）**: 音声入力のボタンの表示は `Dictation error: Couldn’t connect to the speech service` になりました。証明書のエラーを探すには、コマンドパレットから **Claude Code: Show Logs** を実行して出力で `Speech-to-text error` を検索し、最も新しい一致の行のエラーの文を読みます。v2.1.336 より前は、ボタンが `Dictation error: WebSocket error:` に続けてエラーの文を示していました。プロキシの CA 証明書を加える手順は、h4「Add your proxy's CA certificate」として分けられています
- **問題の一覧の表（「Fix common issues」）**: TLS を検査するプロキシの裏での `Dictation error: Couldn’t connect to the speech service` の行が加わり、起動・接続のエラーの行に `Claude Code didn’t finish starting in time`、`The connection to Claude Code ended. Your message may not have been processed`、`Claude Code couldn’t start. The program for this computer, the <build> build, couldn’t be found` という新しい文面が並べて書かれました
- **そのほか**: Auto と並ぶモードの名前が「Edit automatically」から「Accept edits」になり、Accept edits の説明も「尋ねずに編集する」から「ワークスペースのほとんどのファイルを尋ねずに編集する」になりました。`preferredLocation` の `panel` は「新しいタブ」から「エディターのタブ」に、表の前置きの文の分割などの言い回しの改めもあります

- [VS Code で Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/vs-code#toggle-focus-and-open-tabs-on-windows)
- [Use Claude Code in VS Code - Claude Code Docs (English)](https://code.claude.com/docs/en/vs-code#toggle-focus-and-open-tabs-on-windows)
- [VS Code で Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/vs-code#dictation-or-the-web-tab-fails-behind-a-tls-inspecting-proxy)
- [Use Claude Code in VS Code - Claude Code Docs (English)](https://code.claude.com/docs/en/vs-code#dictation-or-the-web-tab-fails-behind-a-tls-inspecting-proxy)

## 2. Manage multiple agents with agent view

**`agent-view` は 51 行（追加 16・削除 35）が変わり、`llms-full.txt` の中のページは 1,144 行から 1,125 行になりました。** 見出しは h5「Prompts sent as the session moves to the background」が外れ、加わったものはありません。`llms.txt` の説明文は変わっていません。変わった行の大半は「Switch sessions without leaving the terminal」の書き直しで、次のように短くなりました。

- **移し方**: ターミナルを離れずにセッションを切り替えるには、そのターミナルで始めたセッションの空のプロンプトで `←` を押します。セッションはバックグラウンドに移り、エージェントビューがその行を選んだ状態で開きます。その後は、行を選んで `Enter` でそのセッションを開くか、`Esc` で切り替えを取り消して会話に戻ります（`Still starting` と出たら少し待ってもう一度 `Esc`）
- **待ち**: `←` を押したときにツールが走っていれば、Claude Code は最大約 10 秒それが終わるのを待ってからセッションを移し、Claude はそこで返答を続けます。もう一度 `←` を押すとすぐに移します。フォアグラウンドのサブエージェントが走っている間と、パーミッションのプロンプトが答えを待つ間は長く待ちます。プロンプトを空にした直後か履歴を移動した直後は、もう一度押して確定します。`Backgrounding cancelled` と出たら、メッセージのとおりにしてから `←` をもう一度押します
- **移るときに止まる作業**: フォアグラウンドで走っているシェルのコマンドは止まり、バックグラウンドのセッションで Claude がもう一度走らせることがあります（走らせ続けるには、待っている間に `Ctrl+B` でバックグラウンドのコマンドにします）。フォアグラウンドのサブエージェントは、走っている間にもう一度 `←` を押すと最初からやり直します。セッションが移る瞬間に入れたプロンプトか `!` のシェルのコマンド、まだフックを待っているプロンプトは、止まるか送られません。送り直すにはセッションを開いてプロンプトで `↑` を押します（外れた h5 の内容がこの項目にまとめられています）
- **外れた説明**: アタッチしたセッションも同じ 1 回の押下で切り離す、会話を開き直せなければ `claude --resume` のコマンドを出して終わる、タスクの一覧が会話と一緒に移る、`←` を押した元の行は名前が太字のまま残る、メッセージがまだない会話でも `←` で行ができる、という説明が外れました。入力欄に打ったテキストがある・ターンを止めた・待ち行列のメッセージが移れない、といった取り消しの場合ごとの説明も、`Backgrounding cancelled` の 1 文にまとめられています
- **そのほか**: `leftArrowOpensAgents` でオフにできるのは「フォアグラウンドのセッションの」ショートカット、という限定が外れました。`claude rm` の「files that weren't checked against a repository」は、表の前置きの文が分けられました。トラブルシューティングの 2 つのメッセージの `Press enter again` は `Press Enter again` になっています（`errors` も同じです）

changelog の v2.1.336 にはこの節の書き直しにあたる項目はありません。

- [複数のエージェントをエージェントビューで管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-view#switch-sessions-without-leaving-the-terminal)
- [Manage multiple agents with agent view - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-view#switch-sessions-without-leaving-the-terminal)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません（440 行・URL 220 のまま）。対象期間の取り込みは `01cca93` の 1 回です。`llms-full.txt` で差分に現れたのは **65 ページ**（changelog を含む。2 回載るページの写しを数えると 68）で、大幅更新の 2 ページ（合計で追加 64・削除 47）と changelog（追加 198）を除く **62 ページ**（写しを数えると 65）の変化は合計で追加 309・削除 196 です（全体で追加 571・削除 243 になり、生の差分と一致します）。2 回載るページの `cloud-environments`・`model-config`・`permissions` は、2 つの写しが同じように変わりました。以下は、これらのページの変更と、changelog に加わった **v2.1.336（2026年12月03日、182 項目。Added 18・Changed 20・Improvements 30・Bug fixes 114）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- 使用上限の後に作業を続ける締めくくりの枠（`interactive-mode`・`errors`。詳細はハイライト 1 参照）
- チャットとクラウドのセッションのプロジェクトへの移動（詳細はハイライト 2 参照）
- VS Code の新しい見た目の切り替えと Mermaid の図（詳細はハイライト 3 参照）
- Enterprise Admin Console で管理する組織向けの追加（詳細はハイライト 5 参照）
- **mod のコマンドで非対話の実行の終了コードを決められるようになった**（`plugins/mods/api` の「Set the exit code of a non-interactive run」）。シェルで `claude -p "/standup"` を実行したときの終了コードは、`command.run` のフックから 0〜255 の整数の `exitCode` のフィールドを返して決めます。コマンドをプロンプトの全体にし、`next` を呼ばずにフックから返します。`--output-format stream-json` を渡すとこのフィールドは無視されます。あわせて `$.fs.list` の項目に、ファイルの更新時刻（エポックからのミリ秒。ファイル以外は `0`）を示す `mtimeMs` が加わりました — [日本語](https://code.claude.com/docs/ja/plugins/mods/api#set-the-exit-code-of-a-non-interactive-run) / [English](https://code.claude.com/docs/en/plugins/mods/api#set-the-exit-code-of-a-non-interactive-run)
- **mod の `turn.complete` に `e.reason` が加わった**（`plugins/mods/events` の「Follow a turn」）。ターンの終わり方を `answer`・`aborted`・`refusal`・`error` のどれかで示します — [日本語](https://code.claude.com/docs/ja/plugins/mods/events#follow-a-turn) / [English](https://code.claude.com/docs/en/plugins/mods/events#follow-a-turn)
- **mod のテストにオプションを渡す h3 ができた**（`plugins/mods/test` の「Pass options to a test」）。`test(name, { timeoutMs, options }, body)` のように名前と本体の間にオブジェクトを渡し、`timeoutMs`（テストのタイムアウト。既定は 5000 で、超えると `timed out after 5000 ms` のようなエラーで失敗）と `options`（テストする mod の `userConfig` の値。`register(on, options)` が受け取り、省いた値にはマニフェストの既定が入る）を指定します。`userConfig` の `greeting` を `yo` にして `/hello` の返答を確かめる例が付いています。スタブの表の `turn.complete` の発火の例にも `reason: 'answer'` が加わりました — [日本語](https://code.claude.com/docs/ja/plugins/mods/test#pass-options-to-a-test) / [English](https://code.claude.com/docs/en/plugins/mods/test#pass-options-to-a-test)
- Added: Anthropic の Enterprise Admin Console で管理する組織から Claude Code が適用する設定に、フックとステータスラインを追加（コンソールに保存済みのフックを含む。詳細はハイライト 5 参照）
- Added: Enterprise Admin Console で管理する組織の Amazon Bedrock・Mantle・Google Cloud の Agent Platform・Microsoft Foundry の接続で、ベース URL に対応（詳細はハイライト 5 参照）
- Added: Enterprise Admin Console の組織で、Amazon Bedrock のプロキシへの ID プロバイダーを通じたサインイン。管理者が `/gateway-sign-in/callback` のアドレスを登録した後に `/login` を実行します（詳細はハイライト 5 参照）
- Added: Enterprise Admin Console で管理する組織向けの `/status` の行。組織が選んだ AWS のプロファイルと、組織のサインインと自分の `ANTHROPIC_BASE_URL` との関係を示します（詳細はハイライト 5 参照）
- Added: プロセス内のエージェントチームのチームメイトのパーミッションのプロンプトに、Remote Control から答えること
- Added: `/help` のコマンドの一覧の検索。検索欄はボックスでなく 1 行になりました
- Added: Claude Code Desktop のターミナルで、クリックできるファイル名とラベル付きのリンク（macOS と Linux）
- Added: mod 向けの `$.process.open`（長く生きる子プロセスを保持する）と `view.isScrolledBack`（フルスクリーンの記録が一番下から離れてスクロールされているかを知る）
- Added: `bin/` フォルダーにファイルのあるプラグインに対する `claude plugin validate` の警告（claude.ai はそのようなプラグインを拒む）。`--strict` ではそのプラグインで失敗します
- Added: 自動のコンパクションをあきらめたときに知らせる行
- Added: Artifact ツールの一覧に、各アーティファクトを最後に開いた時刻。Claude が最近開いたものを見つけられます
- Added: `CLAUDE_CODE_RETRY_WATCHDOG_MAX_SUBAGENT_MODEL_LIMIT_WAIT_MS`。無人の再試行モードで、一部の使用上限でサブエージェントの待ちをリセットまで眠らせずに終えられます
- Added: `BASH_DEFAULT_BACKGROUND_TIMEOUT_MS`。Agent SDK とクラウドのセッションで、バックグラウンドのシェルのコマンドの既定の時間制限を延ばします（フォアグラウンドのタイムアウトはそのまま）
- Added: 管理設定 `allowedAdminConsoleOrgUUIDs`。サインインの後に Enterprise Admin Console の組織の設定を適用し、`forceLoginOrgUUID` と違って API キーとトークンも使えるままにします（詳細はハイライト 5 参照）
- [VSCode] Added: サインインの画面のエラーの枠に "Try again" のボタン。Claude Code が起動するかと、誰がサインインしているかを確かめ直します
- [VSCode] Added: 新しい見た目の MCP のツールの行に、Claude がサーバーに何を求めたかを示す "Request" の操作
- [VSCode] Added: 新しい見た目の画像のプレビューに "Open in editor" のボタン。スクリーンショットをエディターのタブで原寸で見られます
- [VSCode] Added: 組織のサインインが終わった後に出るエラーに "Sign in again" のリンク

**機能改善**

- **ステータスラインの使用率の基準**（`statusline`・`model-config`・`env-vars`。詳細はハイライト 4 参照）
- **引退するモデルの警告の h4 ができた**（`model-config` の「Warnings for retiring models」）。これまでの段落が h4 に分けられ、使っている Claude Code の版が、要求したモデルの ID にそのプロバイダーでの引退の日付を挙げているか、より新しいモデルへ付け替えるときに警告が出る、という書き方になりました（対話のセッションでは起動時の通知、v2.1.182 以降の非対話のモードでは既定のテキストの出力形式で stderr）。最新の予定は引退の日付のページを見るよう案内が加わり、「サブエージェントのフロントマターの `model` も確かめの対象」という文は外れています。changelog にも「`/model` が使用中のもの以外の引退したモデルを出さないように」があります — [日本語](https://code.claude.com/docs/ja/model-config#warnings-for-retiring-models) / [English](https://code.claude.com/docs/en/model-config#warnings-for-retiring-models)
- **ユーザー設定の `effortLevel` を無視するモデルが名指された**（`model-config` の「Adjust effort level」・`settings-reference` の `effortLevel`）。これまでは、ユーザー設定の最上位の `effortLevel` は `/effort` が古い形で書いたもので Opus 5、Fable 5.1 以前には効き続け、「Opus 5.5 とその後に出たモデル」は無視する、でした。今回は、すべてのモデルの既定の effort はプロジェクト・ローカル・管理の設定か `--settings` のファイルに最上位の `effortLevel` を置いて決め、ユーザー設定ファイルの `effortLevel` は Opus 5.5・Sonnet 5.5・Haiku 5.5・Fable 5.2 とそれより新しいモデルでは無視される、という書き方になりました — [日本語](https://code.claude.com/docs/ja/settings-reference#effortlevel) / [English](https://code.claude.com/docs/en/settings-reference#effortlevel)
- **許可の一覧の外への代わりのモデルの説明が改められた**（`model-config` の「Restrict model selection」）。Amazon Bedrock・Google Cloud の Agent Platform に Microsoft Foundry が加わり、利用できなくなったときの代わりに Claude Code が前方一致の許可の一覧の外のモデルを選びうる、それを一覧の中に保つには管理設定で `enforceAvailableModels` も設定する、という書き方になりました（Sonnet と Haiku のファミリーを許可する例の前置きも加わりました）。`enforceAvailableModels` の説明は短くなっています — [日本語](https://code.claude.com/docs/ja/model-config#restrict-model-selection) / [English](https://code.claude.com/docs/en/model-config#restrict-model-selection)
- **セッションの途中でモデルが使えなくなる条件が分けて書かれた**（`amazon-bedrock`・`google-vertex-ai` の「When a model is disabled mid-session」）。固定したモデル（Bedrock ではアプリケーションの推論プロファイルの ARN も）、`--model` のフラグなどで始めた特定の版の Sonnet か Opus のまま、このセッションで最後に `/model` で既定でない特定の版の Sonnet か Opus（Opus 4.8 など）を選んだ、の 3 つに分かれました。モデルが使えずに要求が失敗したら、`/model` を実行して使えるモデルを選び `s` でこのセッションを切り替えます — [日本語](https://code.claude.com/docs/ja/amazon-bedrock#when-a-model-is-disabled-mid-session) / [English](https://code.claude.com/docs/en/amazon-bedrock#when-a-model-is-disabled-mid-session)
- **Agent SDK の MCP サーバーを最初のターンが待つ時間の表が作り直された**（`agent-sdk/mcp` の「Connection timing」）。`options.mcpServers`・プラグイン・設定ファイルのサーバーを 1 つの表にまとめ、キャッシュしたツールの一覧のある HTTP か SSE のサーバーは待たない、`permissionPromptToolName` のツールを提供するサーバーは最大 `MCP_TIMEOUT`（既定 30 秒）、ツール検索がオフ・モデルが対応しない・`ENABLE_TOOL_SEARCH` を設定せずゲートウェイを使う場合のプラグインと設定ファイルのサーバーは最大 2 秒、それ以外は名前を指定したサーバーか `alwaysLoad: true` のサーバーだけ最大 2 秒、などと並べています。`CLAUDE_CODE_MCP_STARTUP_WAIT_MS` は、どこで設定したかを問わずまだ接続中の stdio・HTTP・SSE のサーバーを待つ上限で、`0` でその待ちを飛ばす、と整理されました。最初の例には、`args` のパスが存在しないとサーバーが起動しない、セッションの作業ディレクトリーに置き換える、と加わっています — [日本語](https://code.claude.com/docs/ja/agent-sdk/mcp#connection-timing) / [English](https://code.claude.com/docs/en/agent-sdk/mcp#connection-timing)
- **MCP のタスクの ID の上限が 1,024 文字になった**（`mcp` の「Answer the call with a task」）。`taskId` は空白を含まない印字可能な ASCII の 1,024 文字まで（これまでは 128）で、v2.1.332 より前は 128 文字だったので、それらの版でも動かすには 128 以内に保つ、とあります。すべてのクライアントに MCP App のビューを名指すツールでは、claude.ai のチャットのメインの会話からの呼び出しも拡張を省くので、作業を終えて `tools/call` の応答で出力を返す、という段落も加わりました — [日本語](https://code.claude.com/docs/ja/mcp#answer-the-call-with-a-task) / [English](https://code.claude.com/docs/en/mcp#answer-the-call-with-a-task)
- **クラウドの環境のロールとアーカイブの説明が改められた**（`cloud-environments`）。シークレットの制限は、Team と Enterprise で claude.ai の組織の Admin か User のロールを持つ場合に当たる、という書き方になり、h4「Add a secret without an organization admin role」は「Add a secret with the Admin or User role」に改称されました（HTML の id は `#add-a-secret-without-the-role` のまま）。環境のアーカイブの前に、その環境を使うクラウドのスケジュールタスクを別の環境に向ける（アーカイブでオフになる）、ネットワークのシークレットを使う実行中のセッションが終わるのを待つ（アーカイブでアクセスが終わりうる。不要なシークレットは削除する）、`/remote-env` で保存した CLI の既定を選び直す、の 3 点が並びました。走っているセッションはアーカイブの後も続きます — [日本語](https://code.claude.com/docs/ja/cloud-environments#archive-an-environment) / [English](https://code.claude.com/docs/en/cloud-environments#archive-an-environment)
- **SSH のログインでスマートフォンの承認を待てる時間が 75 秒になった**（`desktop` の「Use your SSH configuration」）。リモートのマシンがログイン時にスマートフォンでの承認を待つとき、`ConnectTimeout` をどれだけ大きくしても承認できるのは最大 75 秒、になりました（これまでは 45 秒以内に承認する、でした） — [日本語](https://code.claude.com/docs/ja/desktop#use-your-ssh-configuration) / [English](https://code.claude.com/docs/en/desktop#use-your-ssh-configuration)
- **フックの失敗の通知の名前が `hook failed` で書かれるようになった**（`hooks`・`hooks-guide`・`plugins/troubleshooting`）。ブロックしないエラーで呼び出しが進むときは、ターミナルの記録に `<hook name> hook failed` の通知が出て、その下にフックの stderr が出る、という書き方になりました（これまでの例は `hook error` の通知に `Failed with non-blocking status code:` を付けた形）。`Stop` のフックの `additionalContext` はターミナルの記録に `Stop hook says` に続けて指示の文が出る、Desktop アプリでは新しいローカルのセッションで最初に `/debug` を打つ、とも書かれています。`plugins/troubleshooting` の h4 は「`hook failed` notices in the transcript」に改称され（HTML の id は `#hook-error-notices-in-the-transcript` のまま）、`node: command not found`・パスが空白で切れる・プラグインのディレクトリーがない、の 3 つの直し方が箇条書きになりました。ブロックするエラーの例など、`hook error` の文面が残る箇所もあります — [日本語](https://code.claude.com/docs/ja/hooks#other-exit-codes) / [English](https://code.claude.com/docs/en/hooks#other-exit-codes)
- **VS Code のエラーの新しい文面が併記された**（`errors`）。「Subprocess initialization did not complete within 60000ms」は VS Code の会話で `Claude Code didn’t finish starting in time` で始まる（v2.1.304〜v2.1.335 では `Claude Code did not finish starting`）、h3「The connection to Claude Code ended before this message completed」は「The connection to Claude Code ended」に改称され（HTML の id はそのまま）、文面は `The connection to Claude Code ended. Your message may not have been processed. Send it again.`（v2.1.336 より前は旧文面）、プログラムが見つからないエラーは会話で `Claude Code couldn’t start.` で始まる文面でも出る、となりました。「Plugin is required by your organization」は、claude.ai の組織の Owner に **Organization settings > Plugins & skills** で必須の状態を変えてもらう、になっています — [日本語](https://code.claude.com/docs/ja/errors#the-connection-to-claude-code-ended-before-this-message-completed) / [English](https://code.claude.com/docs/en/errors#the-connection-to-claude-code-ended-before-this-message-completed)
- **そのほかのページの補足**: `code-review-troubleshooting` で予算が足りずにレビューが走らないとき、管理者に頼む使用クレジットの追加か上限の引き上げが `code-review-costs` の「Limit your spend」へのリンクになりました（コメントが claude.ai/admin-settings/usage を示す、という文は外れました）。`server-managed-settings` の承認の記憶は、入力をパイプかリダイレクトしたときキーボードから読めないのは「Windows で、または macOS と Linux で `/dev/tty` も開けないとき」と条件が直り、非対話の実行では配られた設定が「その実行にだけ」から「その実行に」当たる、という書き方になりました。`desktop-scheduled-tasks` で Claude に頼んでタスクを作る・予定を決める・管理するのは「どの Desktop のセッションでも」から「ローカルの Desktop のセッションで」になり、タスクを消すのは詳細ページの **Delete** のボタン、という文が外れました。`llm-gateway-connect` は、組織のゲートウェイの認証情報が有効な間は個人の claude.ai のログインの代わりにそれを使う、という書き方に、`tools-reference` の `disallowedTools` だけを指定したサブエージェントは「挙げたツール以外の親のツールをすべて得る」から「挙げたツールを使えない」になりました。`agent-sdk/observability` の `classifier_category` は auto モードの分類器が名指した「ポリシーか組み込みのルール」になっています
- Changed: 同梱の dataviz スキルを更新し、作った値から描いたチャートにはチャート自体に simulated と印を付け、棒の端のラベルを 1 つの数に保つように
- Changed: macOS のコンピューターの使用を新しい安全のルールに更新し、拒まれるクリックが増え、一部のアプリは閲覧のみに
- Changed: Enterprise Admin Console で管理する組織で、ベース URL のない AWS GovCloud の Amazon Bedrock の接続が FIPS のエンドポイントを使うように（詳細はハイライト 5 参照）
- Changed: 管理のフック・管理の MCP サーバー・認証情報のヘルパーが、Enterprise Admin Console の組織が設定する `ANTHROPIC_BASE_URL` を受け取らないように（詳細はハイライト 5 参照）
- Changed: 損のない誤りに対して Claude が下書きしたフィードバックを勧める頻度を下げた
- Changed: 起動時の `--add-dir` の信頼のプロンプトで No と答えると、ほとんどの場合、終了せずにそのディレクトリーなしでセッションを始めるように（Esc は引き続き終了）
- Changed: auto モードがより多くの Bash と PowerShell のコマンドを確かめるように
- Changed: `/model` が、使用中のもの以外の引退したモデルを出さないように
- Windows: Changed: v2.1.335 の長いコマンド・パスのヒント・作業フォルダーの Bash の修正を、Team・Enterprise・API キーにも適用。`disableWindowsBashCommandSplit` でコマンドの分割をオフにできます
- [VSCode] Changed: Enterprise Admin Console の組織へのサインインの後、開いているチャットがバックグラウンドのタスクを待たずに再起動するように。止まったタスクは通知が名指します（詳細はハイライト 5 参照）
- [VSCode] Changed: パネルが Claude Code のサインインの確かめを待つように。API キーではサインインの画面が先に出なくなり、サインアウト中は確かめが答えるまでチャットのビューが出ます
- [VSCode] Changed: アーカイブしたローカルのセッションで、メッセージを送るとセッションの一覧に戻るように（`vs-code` の「Resume past conversations」にも、v2.1.336 以降はアーカイブしたセッションを開いてプロンプトを送れば戻せる、と加わりました） — [日本語](https://code.claude.com/docs/ja/vs-code#resume-past-conversations) / [English](https://code.claude.com/docs/en/vs-code#resume-past-conversations)
- [VSCode] Changed: パーミッションのプロンプトの "allow all edits" の答えが、削除も許可すると言うように
- [VSCode] Changed: チャットのタブ。diff の中をクリックした後も diff の Accept と Reject のアイコンとコマンドが効き、チャットで Ctrl/Cmd+W を押すとチャットを閉じます
- [VSCode] Changed: `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` を設定している間は、音声入力を使えないように
- [VSCode] Changed: クラウドのセッション。`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` を設定していると、チャットが始まった後に拒まれることがあります。claude.ai/code で開きます
- [VSCode] Changed: 提案された diff の各変更のゴミ箱のアイコンを、バーを折りたたむ山形のアイコンに（ガターのアイコンで再び開く）
- [VSCode] Changed: 新しい見た目で思考のブロックをクリックすると、そのブロックだけを開くように。Ctrl+O ですべてを開閉します
- [VSCode] Changed: Claude のボタンとステータスバーの項目が、空のタブを開く代わりに最後のセッションのタブに戻るように。Claude のタブの上のボタンは新しいセッションを始めます
- [VSCode] Changed: 新しい見た目の計画のタイトルで計画のタブに戻れるように（計画が承認を待つ間はコメント付き）
- Improved: 再開したターミナルのセッション、MCP サーバーが多いか Remote Control がオンのセッション、長めの `claude -p` と Agent SDK のセッション、コンパクションした会話、`/usage` のメモリーの使用
- Improved: 大きなリポジトリでの Glob の速さ。`src/**/*.ts` のようにフォルダーを名指すパターンは、そのフォルダーだけを検索します
- Improved: `/plugin` が、選択肢が 1 つですでに既定になっているプラグインのオプションに Configure を出さないように（コマンドのフックのあるプラグインを除く）
- Improved: WebFetch が、サイトからデータが届かないとき 1 分以上でなく 30 秒であきらめるように。`CLAUDE_CODE_WEBFETCH_SILENCE_MS` で上限を変えられます（0 でオフ）
- [VSCode] Improved: 新しい見た目のツールの行。Chrome と GitHub の呼び出しは何に作用するかを言い、レビューの指摘は一覧で示し、長く失敗した多くの実行は最初の失敗を示し、編集はより多くの数を示します
- [VSCode] Improved: 新しい見た目。パーミッションのカードは平易な言葉で尋ね、質問のカードは答えを数え、ダイアログは大事なことを先に置き、フィルターで隠れて空になったセッションの一覧には Clear filter が出ます
- [VSCode] Improved: エージェント。プラグインがツールの行を描いてもエージェントのマップはワークフローと MCP のタスクの名前を保ち、時計は時間を数え、新しい見た目ではカードが読みやすくなりパーミッションのプロンプトがエージェントを名指します
- [VSCode] Improved: 新しい見た目の返答。最初の段落が届く間の太字とコードの印のちらつきが減り、サーバーのエラーの後の再試行はそう言い、図の矢印がグループの名前に重なりにくくなりました
- [VSCode] Improved: Manage plugins。失敗したマーケットプレイスの追加はソースを示し、読み込みのエラーはどこを見るかを言い、新しい見た目ではインストール済みのプラグインにスイッチと 1 つのメニューがあり、サーバーが失敗するとそう言います
- [VSCode] Improved: メッセージ欄のメニュー。@browser の一覧はタブを探している間そう言って `/chrome` を案内し、新しい見た目ではメニューにヒント・一致した名前・タブのタイトルが出ます
- [VSCode] Improved: MCP のダイアログ。Command に貼った素のコマンドラインを分割し、claude.ai のコネクターのサインインはどう終わるかを言い、新しい見た目ではサーバーのページがスコープとアドレスを示します
- [VSCode] Improved: 起動に失敗したときのエラーのバナー。より多くの失敗の後に Try again を出し、プログラムやラッパーがないときは直し方を名指し、キーボードはメッセージ欄に戻ります
- [VSCode] Improved: 新しい見た目のダイアログ。Rewind の一覧が折り返し、Memory はスイッチが何をするかを言い、Add server・Add hook・フックのフォームのボタンが見えたままになります
- [VSCode] Improved: Learn Claude Code のチェックリスト。新しい見た目で古い画像がなくなり狭いパネルで行が短くなり、CLAUDE.md の編集の後に正しいメッセージが出ます
- [VSCode] Improved: 新しい見た目のいくつかの通知とエラーのバナー。原因を先に言い、拒まれた起動では役立つところで Try again を出し、起動中の Stop は普通の警告になります
- [VSCode] Improved: 新しい見た目の Slash commands のダイアログ。各コマンドが何をするかを言い、`/skills` はスキルを先に挙げ、`/help` で開きます
- [VSCode] Improved: スクリーンリーダーの対応。VoiceOver で "Ready for your input." が Claude の最後の返答を遮らなくなり、新しい見た目ではエージェントの状態を 2 回言わなくなりました
- [VSCode] Improved: セッションの一覧から開いたチャット。チャットの横に余地があれば、編集がまた diff のタブで開きます
- [VSCode] Improved: 新しい見た目で、とても長いターンのあるチャットを開く速さと、とても長いコマンドのパーミッションのプロンプトを出す速さ
- [VSCode] Improved: 忙しい Windows のマシンや、遅いかネットワーク上のフォルダーで、チャットが始まって最初に答える速さ。モデルの名前とコマンドの一覧が Claude Code の起動を待つ時間も減りました
- [VSCode] Improved: 長いセッションで Claude が作業する間と、古い見た目でパーミッションか質問のカードが答えを待つ間の、パネルの CPU の使用
- [VSCode] Improved: 遅いマシンでの起動。2 つめの Claude のプロセスを始めることが減り、次の更新からは macOS 14 以降で拡張機能の更新の後の最初の起動も改善します
- [VSCode] Improved: 新しい見た目の Grep と Glob の行。見つかったファイルは行の下にリンクとして開き、数が何を数えるかを言います
- [VSCode] Improved: worktree の削除が作業を捨てるとき、パーミッションのプロンプトが先に警告するように
- [VSCode] Improved: 新しい見た目の Open diff。終わった編集をファイル全体とともに diff のエディターで示します
- [VSCode] Improved: 新しい見た目のストリーミング。長い一覧が届く間、終わった項目を一度にでなく順に示します
- [VSCode] Improved: 新しい見た目の狭いパネル。長い表のセルは行の下に出て、パーミッションのプロンプトがちらつかなくなりました
- [Claude Code on the web] Improved: Outputs。長いクラウドと Remote Control のセッションで Show earlier files のボタンが古いファイルを探し、公開したアーティファクトがファイルの上に出ます
- [Claude Code on the web] Improved: "Some messages may be missing" と出るクラウドと Remote Control のセッション。ページはたいていクリックなしで読み込みを試み続けます
- [Claude Code on the web] Improved: スケジュールタスクの GitHub のトリガーの編集。リポジトリのメニューがタスク自身のリポジトリを先に挙げ、その下に出ることのあった 2 つめのメニューを置き換えます

**バグ修正**

- 何千行も変える編集か上書きで固まる問題を修正。とても長い diff は行数を示し、ctrl+o で diff 全体を示します
- git が遅いか止まっているとき、worktree のセッションの終了が空のプロンプトで最大 10 分止まる問題を修正
- `git status` がとても遅いフォルダーで、サブエージェントと `/clear` がそれぞれ最初の要求の前に 30 秒待つ問題を修正
- 変更通知のストリームが確認されない HTTP の MCP サーバーで、ツールが出るまで最大 25 秒遅れる問題を修正（anthropics/claude-code#91414）
- 再起動の後、バックグラウンドのセッションが作業を繰り返す問題を修正（Esc で止めたターン、Esc で取り消したプロンプト、Stop フックの上限に達した `/goal` のように意図して終えたターン）
- Windows: Bash のコマンドを止めた後も、スクリプトとそれが走らせたプログラム（走っている `rm` など）が続く問題を修正
- 遅い接続の Remote Control が、画像付きのような大きなメッセージと、その後に送ったものを受け取らない問題を修正
- プロキシがドメインの安全の確認に自分のページで答えると、WebFetch がドメインをブロックされたと報告する問題を修正
- Claude が何百ものアーティファクトのデータベースの文書をファイルに保存するとき、数秒固まる問題を修正
- プラグインの MCP サーバーのファイルを読み込めない（バイトオーダーマーク付きで保存したなど）か、サーバーの項目が不正なとき、`/plugin` がエラーを示さない問題を修正
- SSH が設定されていない GitHub のプラグインで `claude plugin update` が失敗する問題を修正。HTTPS にフォールバックします（anthropics/claude-code#103638）
- Claude Code の終了時に、アイドルの Remote Control のセッションが使ったばかりとしてセッションの一覧の先頭に移る問題を修正
- 送った直後に止めたメッセージが、クラウドと SDK のセッションから失われることがある問題を修正
- Remote Control: 新しい `claude remote-control` のセッションで、`SessionStart` のフックのタイトルが claude.ai とモバイルに出ない問題を修正
- Enterprise Admin Console で管理する組織で、エラー・`/voice`・プロンプトの横の通知・`claude agents` が誤って `/login` を勧める問題を修正
- `AWS_BEARER_TOKEN_BEDROCK` が設定されているが空のとき、`/setup-bedrock` がプロファイルかキーのペアを確かめられない問題を修正
- `/clear` の後と、フルスクリーンの外でのコンパクションの後に、古いツールの結果がメモリーに残る問題を修正
- Enterprise Admin Console で管理する組織に `claude auth login` した後、最初の起動の設定がまたサインインを求める問題を修正
- Enterprise Admin Console がテレメトリーの送り先を設定するとき、管理設定の OpenTelemetry のメトリクスの temporality が無視される問題を修正
- プロセス内のチームメイトを止めた後も、そのパーミッションのプロンプトが開いたままになる問題を修正
- Remote Control かクラウドのセッションでもう一度添付したファイルが、Claude が編集した写しを上書きする問題を修正
- 機能フラグを読み込まない Anthropic API のセッション（テレメトリーがオフなど）で、クラッシュか強制終了の後に再開した会話の最後のメッセージが欠けることがある問題を修正
- Windows: `%LOCALAPPDATA%\Temp\claude` がジャンクションかシンボリックリンクのとき、Claude Desktop の Code のセッションが数時間でメモリーを満たす無限ループに陥る問題を修正（anthropics/claude-code#95489）
- Remote Control: `--resume` や `/clear` の後など、ターンが終わるまで、接続したアプリからの `/btw` のわき道の質問に答えがない問題を修正
- 組織の ID プロバイダーを通じたサインインの間の証明書のエラーが、ネットワークの問題と報告される問題を修正
- 管理設定が必須にしたプラグインを `claude plugin eval` が読み込まずに採点する問題を修正。プラグインを読み込むか、ケースがエラーで失敗します
- macOS のバックグラウンドのセッションが、更新の後にフォルダーへのアクセスを失う原因の 1 つを修正
- `claude-api` のスキルを読み込んだ後、フォークしたサブエージェントが Web ページを読めない問題を修正
- Team と Enterprise のメンバーが、月の支出の上限に近づいてもターミナルで警告されない問題を修正
- セッションが上限にある間、バックグラウンドのエージェントかワークフローが終わるたびに使用上限のメッセージが繰り返される問題を修正
- `/schedule` で作った新しいクラウドのスケジュールタスクが、夏時間の開始か終了で 1 時間ずれる問題を修正
- とても長い履歴のあるクラウドのセッションが、再開の間に繰り返し再起動される問題を修正
- macOS で再開したセッションが、スクラッチパッドのファイルを失っていることがある問題を修正
- 短くしたコマンドの出力が `[38;2;105;120` のような色のコードの一部で終わり、テキストとして出ることがある問題を修正
- 空のプロンプトで vim モードの ciw と ciW が何もせず、次に打ったテキストが vim のコマンドとして走る問題を修正
- `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` を設定しているのに、エージェントビューからセッションを開くとターミナルのタイトルが変わる問題を修正
- まれに、セッションがエラーを示さずにプロンプトに答えなくなる問題を修正（v2.1.335 での退行）
- ステータスラインの `used_percentage` と `remaining_percentage` を、`/context` と同じく auto-compact の窓に対して数えるよう修正。窓全体には `total_input_tokens / context_window_size` を使います（詳細はハイライト 4 参照）
- `/install-github-app` がコミットメッセージを引用符で囲む問題を修正
- Windows: ドライブ文字のないボリュームへのジャンクションのフォルダーで、シェルのコマンドが拒まれる問題を修正
- Claude が組み込みのスキルを読み込んでいる間、Stop でターンが終わらない問題を修正
- Windows で大きな worktree を、macOS でとても大きなフォルダーのある worktree を消す間に Claude Code が固まる問題を修正
- mod のツールが短いツールの呼び出しを続けて多く行う間に、クラウドのセッションがターンの途中で止められるほとんどの場合を修正
- `/passes` とゲストパスの通知が使用済みと残りのパスの数を誤って示し、残りがないのに通知が出る問題を修正
- マーケットプレイスを更新できなかったのに、`claude plugin update` がプラグインは最新の版だと言う問題を修正
- Desktop・クラウド・Remote Control のセッションの中で始めた 1 回きりの `claude -p` が、終わる前にバックグラウンドの状態の要求を待つ問題を修正
- クエリ付きのマーケットプレイスの URL から入れた自分の mod が、信頼していない VS Code のフォルダーで読み込まれない問題を修正
- プラグインの npm のレジストリが接続を拒むか名前を解決できないとき、`claude -p` が終了時に最大 30 秒待つ問題を修正
- Claude のデスクトップアプリが始めた一部のセッションで、管理設定の `OTEL_RESOURCE_INCLUDE_HOST=0` が無視される問題を修正
- `~/.claude.json` が読み取り専用か実行の間にリセットされるとき、1 回だけの auto-compact のプロンプトが起動のたびに戻り、複数のターミナルが同時に始まるとそれぞれで答えが要る問題を修正
- デスクトップアプリのコンピューターの使用で、Claude がアプリの使用を求められるまでに余分な手順をよく踏む問題を修正
- ファイルに保存したセッションの名前がテキストでないとき、`claude -p --resume` と `--continue` が失敗する問題を修正
- 記録が 5 MB を超えるセッションで、パーミッションの答えが繰り返されると、終わったツールの呼び出しがまた走る問題を修正
- Claude が編集したファイルが遅いかネットワーク上のドライブにあるか、大きくて Claude Code の外で変わったとき、メッセージが始まるまで数秒待つ問題を修正
- アップロードが拒まれたとき、Remote Control とクラウドのセッションでメッセージとツールの結果が claude.ai とモバイルから欠ける問題を修正。大きすぎる内容を除き、小さく分けて送り直します
- サーバーがまだ接続中の間、ヘッドレスのセッションで打った `/mcp__server__prompt` のコマンドがプレーンテキストとして送られる問題を修正
- Enterprise Admin Console の組織の設定と並んで一部が適用されるとき、`/status` がコンピューターの管理設定を飛ばしたと挙げる問題を修正
- Claude にほかのブラウザーがあるのに、コンピューターの使用が Web サイトのために Claude in Chrome のインストールを求める問題を修正
- VS Code か Desktop で再開した直後に `/btw` を尋ねた後、次のメッセージが CLAUDE.md の編集を見落とす問題を修正
- プラグインの一部だけが読み込めないとき、`/plugin install`・`/plugin list`・`claude plugin list` がプラグインを読み込めなかったと言う問題を修正
- フルスクリーンのモードで、ボタンと mod が描くリンクに 2 回目のクリックが要ることがある問題を修正
- `/claude-api` のスキルを修正し、履歴の編集の確かめに失敗した要求は 400 を返すことも返さないこともある、と言うように（アカウントの作成日に結び付けない）
- Send now の直後に Stop か Esc を押すと、止めたと報告したコマンドがバックグラウンドで走り続ける問題を修正
- 設定がコマンドを走らせる Enterprise Admin Console の組織で、サンドボックスの Bash ツールからの `claude -p` が拒まれるか遅れる問題を修正
- Claude の作業中に送ったメッセージで頼むと、`disable-model-invocation: true` のスキルがターミナルで拒まれる問題を修正
- `/reload-plugins` の後、プラグインのフックが落ちることがある問題を修正
- 管理設定がサンドボックスにネットワークのアクセスを与えないため動きえない `npm install` のようなコマンドの承認を、Claude がよく求める問題を修正
- [VSCode] 返答の途中で再読み込み・拡張機能の再起動・終了・タブを閉じると、Windows で多くのコマンドが走り続け、ときに 2 回走る問題を修正
- [VSCode] 自分の `ANTHROPIC_BASE_URL` のある Enterprise Admin Console の組織で、ほとんどの欠けたか拒まれた認証情報でサインインの画面が開く問題を修正
- [VSCode] 計画のプレビュー、新しい見た目の Rewind の Cancel のボタン、"Folder trusted" の通知で長い URL とパスが切れる問題と、その通知がホームフォルダーにも永続的な信頼を約束していた問題を修正
- [VSCode] Claude がノートブックのコードを走らせる前に尋ねるプロンプトが、ほかの場所をクリックすると閉じて実行を拒む問題を修正
- [VSCode] 再読み込みの後の最初のメッセージが `/clear` だったとき、以前の会話が保存したパーミッションのモードを失う問題を修正
- [VSCode] 複数のフォルダーを開いているとき、Alt+K とフォーカスのショートカットがファイルを添付しない問題を修正
- [VSCode] プラグインの更新の後、Manage plugins が新しく加えた MCP サーバーを読み込まれていないと示す問題を修正
- [VSCode] 待っているエージェントが誤ったパーミッションの要求を指す問題を修正（すべてが 1 つの要求を指す、エージェントのマップのカードが別の要求を持つプロンプトを指す）
- [VSCode] オフなのに Sandbox のダイアログがすべてのコマンドがサンドボックスで走ると言う問題と、フックを外した後に Hooks のダイアログが "Saved" と言う問題を修正
- [VSCode] 計画が却下された後も、計画のタブが "Ready for review" と言いコメントを受ける問題を修正
- [VSCode] Focus view が Claude の描いたチャートを隠す問題を修正
- [VSCode] ダイアログを修正（`/feedback` に打ったテキストが Escape か X の後に戻る、Export がコンパクションしたターンを除くと言う、Status が拡張機能自身の MCP サーバーを数えない）
- [VSCode] 信頼していないフォルダーや起動の失敗の後など、送られなかったメッセージの次のメッセージから、開いているファイルか選択が欠ける問題を修正
- [VSCode] クラウドのセッションのエラーがほかのセッションの上に残る問題と、クラウドのセッションがエラーなしに空のタブを開く問題を修正
- [VSCode] 新しい見た目で、走っているコマンドを止めるとその出力がほとんどの場合に消える問題を修正
- [VSCode] 使用クレジットがオフの間、閉じた 5 時間か週の上限の警告が新しいセッションのたびに戻る問題を修正
- [VSCode] コマンドやエージェントがコードを変えた後に、Rewind がコードは変わっていないと言う問題を修正。警告はファイルが消されうると言い、選択肢も読みやすくなりました
- [VSCode] Consumer Terms の通知が閉じた後にひとりでに戻り、規約を尋ねるターミナルの選択肢の上に出る問題を修正
- [VSCode] フォルダーの信頼のために拒まれたセッションで、待ち行列のメッセージが送られたように見え、状態のメッセージが欠ける問題を修正
- [VSCode] 未知のセッションへの `vscode://anthropic.claude-code/open` のリンクが、そう言わずに空のセッションを開く問題を修正
- [VSCode] 一覧にないモデルの ID に `/model` で替えた後、モデルのボタンとメニューが前のモデルを名指す問題を修正
- [VSCode] 音声入力のメッセージを修正（Send の 1 秒以内にタブを閉じると 1 つが失われる、最後の言葉を待つ間に後のエディターの選択を取り込むことがあり、Escape で止まらない）
- [VSCode] 新しい見た目で、パーミッションか答えを待つセッションに戻るとパネルが落ちる問題を修正
- [VSCode] 拡張機能の再起動の後の Claude のタブを修正（選んだ後数秒メッセージと答えが失われる、開き直すとファイルかターミナルへの入力が途切れる）
- [VSCode] ワークスペースにフォルダーを加えるかワークスペースを保存した後、Claude のタブが応答しないままになる問題を修正。未送信のテキスト・待ち行列のメッセージ・わき道の質問のあるタブは再読み込みが要ります
- [VSCode] チャットがタブにあるとき diff のタブがキーボードを取る問題を修正（Quick Open かターミナルの切り替えの後にキーが提案された編集に入る、打っていたファイルの上に diff が開く）
- [VSCode] 新しい見た目で、モードかモデルのメニューを閉じた直後に入力メソッドで打った語が、モードかモデルを変えるかパーミッションの要求に答える問題を修正
- [VSCode] 2 つめのチャットによる同じファイルの編集が最初のチャットの要求を断る問題と、前の diff に打っていたとき、再読み込みの後に新しい編集が古いテキストを示す問題を修正
- [VSCode] 選択肢のない質問で終わるセッションを開き直すとき、または Focus view で Claude が不正な to-do の一覧を送ったとき、パネルが落ちる問題を修正
- [VSCode] Unicode の方向の印のある行で、そのまま承認した編集を変えたと Claude に伝える問題を修正
- [VSCode] 止める前に音声のサービスに届かなかったとき、一部のアカウントで音声入力がエラーを示さない問題を修正
- [VSCode] 編集が選択したテキストを置き換えた後も、エディターのタブのチャットが選択を保つ問題を修正
- [VSCode] VS Code をブラウザーで走らせるときの多くの不具合を修正（Safari のコピーが隠れたテキストを取る、新しい見た目で Safari がテーマの変更で固まる、カードのコマンドの編集がおかしくなる、など）
- [VSCode] 再読み込みの後、`/code-review` などサブエージェントで走るスキルの結果が消える問題と、新しい見た目でほかの打ったコマンドの答えが消える問題を修正
- [VSCode] タブの履歴から離れたセッションが "still open somewhere else" として塞がれた状態で開く問題を修正。それを走らせたままのアイドルのタブがあれば、そこに戻ります
- [VSCode] サインインし直した後も、起動に失敗したチャットがエラーを保つ問題を修正
- [VSCode] VS Code の AI の機能がオフのとき、新しいプロファイルの最初のウィンドウで Claude Code のサイドバーが空になる問題を修正
- [VSCode] 開き直したセッションがまだ読み込み中の間にメッセージを送ると、返答がチャットから消える問題を修正
- [VSCode] 再開の後、同意する前に `/btw` が使用クレジットを使う問題を修正
- [VSCode] 1 つのセッションで閉じるか答えた後も auto-compact の通知がほかの開いているセッションに残る問題を修正し、無視した通知を 3 つのセッションに限りました
- [VSCode] 編集の diff が計画のタブの上に開くと、打ったテキストが失われる問題を修正
- [VSCode] ログインの更新中にウィンドウかタブを再読み込みするか閉じると、macOS と Linux でサインアウトされるほとんどの場合を修正
- [VSCode] サンドボックスがオンでないのに、コマンドのパーミッションのカードが "Run outside sandbox?" と尋ねる問題を修正
- [VSCode] 自分のゲートウェイを通じて接続する Enterprise Admin Console の組織のメンバーで、パネルがサインインの画面のままになる問題を修正
- [VSCode] 新しい見た目で、編集から開いた diff と Quote と Side question が、出た直後のクリックを無視する問題を修正
- [Claude Code on the web] ブランチの名前に # を含むとき、クラウドのセッションの Changes のペインが Claude の編集だけかエラーを示す問題を修正。ブランチに push した変更を示します
- [Claude Code on the web] Claude の作業中に送ったメッセージを巻き戻した後、クラウドのセッションを再読み込みするとそれが戻ってくるほとんどの場合を修正

**その他**

- **モードの名前「Accept edits」への統一**（`permission-modes`・`chrome`・`vs-code`）。モードの表・最後に選んだモードの説明・Chrome のサイトの確認の説明で、「Edit automatically」が「Accept edits」になりました
- **`--bare` の説明の列挙**（`cli-reference`・`glossary`・`headless`・`permissions`・`best-practices`）。`--bare` が読み込みを飛ばすものの列挙から「インストールしたプラグイン」（`permissions`・`best-practices`・`headless` の例の前置きでは「プラグイン」）が外れました。`best-practices` では、認証に `ANTHROPIC_API_KEY`・`--settings` のファイルの `apiKeyHelper`・クラウドのプロバイダーの認証情報を使う、という文が `apiKeyHelper` へのリンク付きで書き直されています
- **プラグインの依存の言い回し**（`plugins/dependencies`・`plugins/host-marketplace`・`plugins/marketplace-reference`）。`allowCrossMarketplaceDependenciesOn` の説明から「ルートのマーケットプレイスの許可の一覧だけが当たる」という文が外れ、許可の一覧にないときの結果は、マーケットプレイスの項目で宣言した依存なら `claude plugin install` がインストールを拒む、`plugin.json` で宣言した依存なら依存なしでインストールが終わりプラグインが読み込みに失敗する、と箇条書きになりました
- **表の前置きの文の書き換え**: 「最初の列で探す」といった前置きを「次の表は〜を示す」に改める書き換えが多くのページにありました。`admin-setup`・`approvals-github-rules`・`approvals-setup`・`approvals-troubleshooting`・`claude-directory`・`code-review`・`code-review-customize`・`code-review-local`・`code-review-troubleshooting`・`errors`・`headless`・`hooks`・`llm-gateway-protocol`・`managed-mcp`・`managed-settings`・`mcp`・`monitoring-usage`・`permission-modes`・`plugins/code-intelligence`・`pr-steward-security`・`pr-steward-troubleshooting`・`routines`・`scheduled-tasks`・`self-hosted-environments-configuration`・`settings`・`ship-command-troubleshooting`・`tools-reference`・`troubleshoot-install`・`troubleshooting` です（大幅更新の `vs-code` と `agent-view` にも同じ種類の書き換えがあります）
- **そのほかの言い回しの整理**: `agent-sdk/hooks`（フックの例のイベントから「セッションの開始」が外れ、`max_turns` で発火しない理由と、`SessionEnd` のコールバックを「シャットダウンの間に」走らせる、という語が外れた）、`agent-sdk/session-storage`（`CLAUDE_CODE_OAUTH_TOKEN` ではモデルの要求しかできず claude.ai のコネクターを使えない、という文の削除）、`cli-reference`（`claude purge` は「すべての」ローカルの状態から「記録などの」ローカルの状態を消す、に）、`best-practices`（「すべての編集とコマンド」を「編集かコマンド」に）、`auto-mode-config`（テンプレートと段階的な導入の文の簡素化）、`sub-agents` と `worktrees`（確かめの数「2 つの」「4 つの」を外した）、`permission-modes`（分類器のモデルが Sonnet 5 と異なりうるセッションの表は、複数の行が当たれば最初の行が当たる、という前置きに）、`errors` と `agent-view`（`Press enter again` を `Press Enter again` に）などです
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月03日 04:08:19 UTC から 2026年12月03日 20:31:30 UTC に替わったほか、`claude-projects`・`vs-code`・`plugins/mods/api`・`plugins/mods/test`・`model-config`・`interactive-mode` の見出しが 10 加わり、`errors`・`plugins/troubleshooting`・`cloud-environments` の見出しが改称され、`agent-view` の「Prompts sent as the session moves to the background」が外れました（7,050 行から 7,059 行）。どれも `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しは、2 回載るページの写しも数えて 15 が加わり 5 が外れました（改称の 4 つを含む。6,464 から 6,474）。

**参考リンクについて**: 日本語版は、差分に現れた 64 ページ（changelog を除く）の HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・メッセージなど。base と head の `llms-full.txt` で数が違うもの）が英語版と同じだけあるかです。新しい見出しの id はすべて日本語版にもあり、`clau.de/wrap-up`・`Move to project`・`claudeCode.newLook`・`Show diagram`・`Alt+Y`・`Speech-to-text error`・`total_input_tokens * 100`・`v2.1.336`・`exitCode`・`mtimeMs`・`timeoutMs`・`e.reason`・`1,024`・`v2.1.332`・`Backgrounding cancelled`・`Stop hook says`・`Opus 4.8` などの数も英語版と一致し、`desktop` の 75 秒、`model-config` と `settings-reference` の `effortLevel` を無視するモデルの一覧、`cloud-environments` の Admin と User のロールも日本語版の本文で確かめたので、本サマリでリンクした節にはすべて日本語版を付けています。改称した見出しの HTML の id は、`errors` が `#the-connection-to-claude-code-ended-before-this-message-completed`、`plugins/troubleshooting` が `#hook-error-notices-in-the-transcript`、`cloud-environments` が `#add-a-secret-without-the-role` のまま、`claude-projects` の新しい h3 は `#move-into-a-project` です。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-02.md](./archives/latest/2026-12-02.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-02.md](./archives/latest-detail/2026-12-02.md)

<!--
base_commit: a1dc6b09cf265066de9db2b95192b79f3a9be646
head_commit: 01cca93b9814f8c517ac6b36da9437d1b1e2ee64
generated_at_full: 2026-12-04T15:05:31+09:00
-->
