---
対象期間: 2026年11月29日 〜 2026年11月30日
作成日: 2026-11-30
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、Projects が Team と Enterprise のプランに広がったことと、Desktop の SSH セッションでプラグインのフックや手元の設定がどう扱われるかの説明が中心です。Opus 4.8 の fast mode は 2026年11月30日で終わり、CLI のコンピューターの使用は Team と Enterprise にも広がり始め、Dispatch は廃止されることになりました。mods のリファレンスは、イベントやメソッドの表をやめて型宣言の探し方を案内する形に変わりました**。内容が変わったのは 70 ページ（changelog を含む）で、このうち `plugins/mods/reference`・`desktop`・`claude-projects`・`skills` の 4 ページが 50 行以上変わった大幅更新です。changelog には v2.1.333（268 項目）が加わりました。新規ページと新着情報のページはなく、`llms.txt` は `plugins/mods/reference` の説明文の 1 行だけが変わりました（URL は 221 のまま）。`llms-full.txt` の生の差分は追加 1,010・削除 828 で、総行数は 137,791 行から 137,973 行になりました。

主要なものを以下に挙げます。

1. Projects が Team と Enterprise のプランでも使えるようになり（パブリックベータ）、Owner が 3 つの設定を順にオンにする手順、使えない組織とシートの条件、カスタムロールに要る 6 つの権限、従来のプロジェクト（classic projects）の扱いが載った
2. Desktop の SSH セッションではプラグインのフックがリモートのマシンに送られないことがあるため、ガードレールのフックをリモートのマシンの設定に定義し直す手順が載った。手元の `~/.claude/` のスキル・フック・設定は写されず、`claude_desktop_config.json` の MCP サーバーの多くはリモートのマシンで起動する、とも明記された
3. Opus 4.8 の fast mode が 2026年11月30日に終わり、Opus 4.8 で fast mode がオンのままだと API が要求を拒むようになった。fast mode に対応するモデルは Fable 5.2・Opus 5.5・Opus 5 になり、料金の表からも Opus 4.8 の行が外れた
4. CLI のコンピューターの使用が、対象の Team と Enterprise の組織にも順に広がり始めた（Claude Code v2.1.332 以降が要り、Owner がオンにする）。Dispatch は廃止されることになり、新しい利用者は使えず、離れた場所から作業する方法の比較の表からも外れた
5. mods のリファレンスがイベント・メソッド・要素の表をやめ、GitHub にある型宣言（`claude-code.d.ts`）で名前を探す方法の案内に変わった。残った説明は `next.to` や自分で加えた名前空間などの h2 に分かれた
```

## ハイライト

1. [**Projects が Team と Enterprise のプランでも使えるようになった**](./latest-detail.md#1-projects-が-team-と-enterprise-のプランでも使えるようになった):  
  `claude-projects` の冒頭の注記が、Pro・Max・Ultra・Team・Enterprise のプランでのパブリックベータになりました。h2「Turn Projects on for your organization」ができ、Owner が **Cloud sessions**・**Chat and Cowork unified**・**Project coordinator** の 3 つの設定をこの順にオンにする手順と、使えない組織とシートの条件、カスタムロールに要る 6 つの権限、従来のプロジェクト（classic projects）の扱い、Projects をオフにする方法が載っています
2. [**Desktop の SSH セッションでプラグインのフックが動かないときの対処が載った**](./latest-detail.md#2-desktop-の-ssh-セッションでプラグインのフックが動かないときの対処が載った):  
  `desktop` に h4「Plugin hooks that don't run in an SSH session」ができました。Desktop はリモートのマシンに置くプラグインの写しにフックを含めないことがあり、ガードレールとして頼るフックは、リモートのマシンの設定に定義し直す（5 つの手順）よう述べます。手元の `~/.claude/` のスキル・フック・設定が写されないことと、`claude_desktop_config.json` の MCP サーバーの扱いの h4 も加わりました
3. [**Opus 4.8 の fast mode が 2026年11月30日に終わった**](./latest-detail.md#3-opus-48-の-fast-mode-が-2026年11月30日に終わった):  
  `fast-mode` の警告が「2026年11月30日に外される」から「外された」になり、Opus 4.8 で fast mode がオンのままだと API が要求を拒む、と書かれました。fast mode に対応するモデルは Fable 5.2・Opus 5.5・Opus 5 で、リサーチプレビューは Opus 5 だけになり、料金の表からも Opus 4.8 の行が外れています
4. [**CLI のコンピューターの使用が Team と Enterprise に広がり始め、Dispatch は廃止されることになった**](./latest-detail.md#4-cli-のコンピューターの使用が-team-と-enterprise-に広がり始めdispatch-は廃止されることになった):  
  `computer-use` の注記に、対象の Team と Enterprise の組織にも順に広がっている（Claude Code v2.1.332 以降が要り、Owner がオンにする）と加わりました。Dispatch は「廃止される途中で、新しい利用者は使えない」になり、`desktop` の h4「Set up Dispatch」と、`platforms`・`remote-control` の比較の表の Dispatch の行が外れました
5. [**mods のリファレンスが型宣言の探し方の案内に変わった**](./latest-detail.md#5-mods-のリファレンスが型宣言の探し方の案内に変わった):  
  `plugins/mods/reference` から、フック関数・イベント・mods API のメソッド・要素・設定と環境変数・コマンドの表が外れ、h2「Look up an event, method, or prop」で GitHub の型宣言を名前の形で探す方法を案内する形になりました。ページは 491 行から 236 行になり、`llms.txt` の説明文も変わっています

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は `plugins/mods/reference` の説明文の 1 行だけが変わり、URL は 221 のままです。`llms-full.txt` の `Source:` の行も 226、固有のページも 221 のままです）

## 大幅に更新されたページ

- [**Mods reference**](./latest-detail.md#1-mods-reference) ([日本語](https://code.claude.com/docs/ja/plugins/mods/reference#look-up) / [English](https://code.claude.com/docs/en/plugins/mods/reference#look-up)):  
  413 行（追加 79・削除 334）が変わり、ページは 491 行から 236 行になりました。イベント・メソッド・要素などの表が外れ、型宣言の探し方の案内に変わりました（ハイライト 5）
- [**Desktop application**](./latest-detail.md#2-desktop-application) ([日本語](https://code.claude.com/docs/ja/desktop#plugin-hooks-that-dont-run-in-an-ssh-session) / [English](https://code.claude.com/docs/en/desktop#plugin-hooks-that-dont-run-in-an-ssh-session)):  
  227 行（追加 208・削除 19）が変わりました。SSH セッションのプラグインのフックと手元の設定の扱い（ハイライト 2）のほか、Kerberos でのサインイン、Desktop が止めない転送、Auto モードでもタスクが待つ理由の h5 が加わり、Dispatch の扱いも変わりました（ハイライト 4）
- [**Let Claude coordinate ongoing work with Projects**](./latest-detail.md#3-let-claude-coordinate-ongoing-work-with-projects) ([日本語](https://code.claude.com/docs/ja/claude-projects#turn-projects-on-for-your-organization) / [English](https://code.claude.com/docs/en/claude-projects#turn-projects-on-for-your-organization)):  
  203 行（追加 148・削除 55）が変わりました。Team と Enterprise での利用と組織での有効化（ハイライト 1）のほか、一時停止・アーカイブ・使用量の説明が改められ、1 日 500 スレッドの上限などの記述が外れました
- [**Extend Claude with skills**](./latest-detail.md#4-extend-claude-with-skills) ([日本語](https://code.claude.com/docs/ja/skills#share-skills) / [English](https://code.claude.com/docs/en/skills#share-skills)):  
  199 行（追加 4・削除 195）が変わりました。ほとんどは h3「Generate visual output」（コードベースを可視化するスキルの例）が外れたことによるものです

## 軽微な更新

今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）です。`llms.txt` は `plugins/mods/reference` の説明文の 1 行だけが変わりました（441 行のまま）。対象期間の取り込みは `5e05645` の 1 回です。`llms-full.txt` で内容が変わったのは **70 ページ**（changelog を含む）で、大幅更新の 4 ページ（合計で追加 439・削除 603）と changelog（追加 284）を除く **65 ページ**の変化は、合計で追加 287・削除 225 です（全体で追加 1,010・削除 828 になり、生の差分と一致します）。2 回載るページのうち `model-config`・`permissions`・`cloud-environments`・`terminal-config` は、2 つの写しが同じように変わりました。以下は、この 65 ページの変更と、changelog に加わった **v2.1.333（2026年11月30日、268 項目。Added 53・Changed 20・Improvements 32・Bug fixes 163）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- Projects の Team と Enterprise での利用（`agents`・`admin-setup`。詳細はハイライト 1 参照）
- Desktop の SSH セッションでのプラグインのフックと手元の設定の扱い（`security-guidance`・`settings-reference`。詳細はハイライト 2 参照）
- CLI のコンピューターの使用の Team と Enterprise への拡大（`feature-availability`・`platforms`。詳細はハイライト 4 参照）
- **管理者の `availableModels` が Cowork を制限する場合の h4 ができた**（`model-config` の「When the allowlist limits Cowork」。2 回載るページの 2 か所とも）。Team のプランでは、claude.ai がサーバー管理設定の空でない `availableModels` を Cowork に当てます。Enterprise のプランでも、Anthropic が組織でそれをオフにするまでは同じです。当てている間は、Cowork のモデルの選択肢が一覧の外のモデルを隠すか灰色にし、リモートの Cowork のセッションではサーバーも一覧の外のモデルを拒みます。統合された会話は、リモートの Cowork のセッションで走るまでは確かめられず、そこへ移るときに一覧の外のモデルなら知らせなしに一覧のモデルに切り替わり、一覧の外を選ぶと `Your organization's settings don't allow this model here` で始まるメッセージで失敗します。利用者のマシンのセッションでは選択肢の外では強制されません。Enterprise では、オフになったかを示す設定がないので、この一覧に頼らず、Haiku 以外のモデルは **Organization settings > Models** で無効にするよう述べます（Claude Code とチャットからも外れる）。表の Cowork の列と箇条書きもこれに合わせて書き直されました — [日本語](https://code.claude.com/docs/ja/model-config#when-the-allowlist-limits-cowork) / [English](https://code.claude.com/docs/en/model-config#when-the-allowlist-limits-cowork)
- **auto モードの 3 回連続のブロックの後のカウントダウンの h4 ができた**（`permission-modes` の「Countdown after three blocks in a row」）。3 回続けてブロックされた後に `Claude Code will automatically block this request` と出たら、答えるまでの時間は 2 分です。上下の矢印のキーでプロンプトを待たせたままにでき、時間が切れると Claude Code はその操作をブロックし、Claude は作業を続けます。再び試させるには `/permissions` の **Recently blocked** のタブで承認します。カウントダウンのあるターミナルのセッションでは、間にファイルを読んだり許可のルールに当たるコマンドを走らせたりしても、ブロックは連続として数えられます — [日本語](https://code.claude.com/docs/ja/permission-modes#countdown-after-three-blocks-in-a-row) / [English](https://code.claude.com/docs/en/permission-modes#countdown-after-three-blocks-in-a-row)
- **サーバー管理設定のグループの設定にスクリプトで設定を写す h4 ができた**（`server-managed-settings` の「Copy a setting into group configurations from a script」）。ベータの Claude Code Managed Settings API で、すべてのグループの設定とキャッチオールに設定を写せます。要る Admin API のキーは Primary Owner だけが作れ、API は保存した設定を置き換えるので、写す設定を含めた各設定の全体を 1 つずつ送ります。同じ節の、グループのモデルの制限の段落も、クラウドのセッションはキャッチオールの `availableModels` に従い、claude.ai は Anthropic がオフにするまで Cowork と統合された会話にもそれを当てる、という書き方になりました — [日本語](https://code.claude.com/docs/ja/server-managed-settings#copy-a-setting-into-group-configurations-from-a-script) / [English](https://code.claude.com/docs/en/server-managed-settings#copy-a-setting-into-group-configurations-from-a-script)
- **バックグラウンドのコマンドの様子見で使用量が増えることが載った**（`costs` の「Why usage climbs in a long session」）。一部のアカウントでは、ターミナルを離れている間に出力が止まったバックグラウンドのコマンドを Claude が確かめに行き、そのたびに全文脈を送るターンになります。止めるには `/tasks` からコマンドを止めます。メインの会話が始めたコマンドなら `Background command "<description>" is still running` と出て、何かメッセージを送ると、コマンドは走らせたまま様子見が終わります — [日本語](https://code.claude.com/docs/ja/costs#why-usage-climbs-in-a-long-session) / [English](https://code.claude.com/docs/en/costs#why-usage-climbs-in-a-long-session)
- Added: `/code-review` の REVIEW.md への対応。ローカルのレビューが、リポジトリの既定のブランチのルートの REVIEW.md に従うように
- Added: ワークフローの走っているエージェントの 1 つを、ほかを続けたまま Claude が止められる機能
- Gateway: Added: 利用者の支出の上限に達したときの 429 に `error.details.error_code: spend_limit_reached`
- Added: 遅い PowerShell のパーサーを再試行が始まる前に止め、2 つが同時に走らないようにする `CLAUDE_CODE_DISABLE_POWERSHELL_PARSER_OVERLAP=1`
- Added: ほかのセッションから保留したメッセージが答えのないまま期限切れになったときの通知
- セルフホストのランナー: Added: 新しい Claude Code のプロセスが再開したサブエージェントに、どのランナーでも、以前の push していないファイルの変更が失われているかもしれない、と 1 回だけ伝える通知
- Added: `claude plugin validate` に、プラグインやマーケットプレイス自身のファイルが名指すコマンドとサーバーの `Runs` の一覧
- Added: `/plugin` に、組み込みのプラグインをグループごとにわかりやすい名前で並べ、組織の設定がオンかオフに固定したものを示す Built-in のタブ
- Added: どの mod も自分の記録を `claude_code.plugin_event` として OpenTelemetry のコレクターへ送れる機能
- Added: `claude plugin validate --json` に、mod が登録する名前と、ほかの名前を登録しうる呼び出しの印
- Added: mods の `$.prompt.submit` の `consent` と `next.origin.isByPerson`。押したボタン・打ったコマンド・答えに応じて送ったプロンプトを、利用者が始めたターンとして数えます
- Added: mods の `$.prompt.submit` の `wait: false`。ターンの終わりを待たず、走っているターンの次の段階にプロンプトを入れます
- Added: mod がコマンドのスラッシュのメニューのラベルを描ける `CommandRow`
- Added: Claude Code が自分を再起動するとき（/tui のときなど）と、新しい理由 `unload` で mod のプラグインがオフかアンインストールされたときの、mods の `session.end`
- Added: `$.state.set` の `lasts: "transcript"`。mod の値が再開とフォークで戻り、rewind に従い、コンパクションの後も残ります
- Added: mod が名指す行の描画。ターミナルは行の名前で `ui.render` を起こし、どの mod も描かないところにはそのテキストを薄い 1 行で示します
- Added: mod が `$.session.append` で足す行の `name` と `data`。`$.session.messages({ name })` で読み戻せ、名前付きの行は中身がなくてもかまいません
- Added: ほかの mod が包む・スタイルを変える・置き換えるコンポーネントを mod が描ける `$.ui.render`
- Added: mods の `$.process` の `terminal` と `sandbox` のオプション
- Added: mods が応答の本文を届くそばから読む `$.http.stream`、`$.http.fetch` の `{ base64 }` の要求の本文、`$.http.fetch` の `timeoutMs`（最大 10 分）と `redirect: "manual"`
- Added: mod の `$.command.register`・`$.tool.register`・`$.agent.register` の戻り値の `dispose()`
- Added: ターミナルのセッションの mods が、プロジェクトのほかの保存したセッションを `$.session.messages({ id })` で読む機能
- Added: mods が、走っているセッションの最後のコンパクション以降の行を、それぞれのハンドル付きで読む `$.session.messages({ id })`
- Added: ツールのパーミッションのプロンプトの上に描いて説明できる `Ask` の描画の場所と、`AskUserQuestion` の描画の props の `tool_use_id`
- Added: mods がターンの間に会話を再開・クリア・分岐・巻き戻しできる `$.session.load`
- Added: `/resume`・`/clear`・`/branch`・`/rewind` の、mod が拒否できる `session.load` のイベント。`*` と `session.*` のフックもこれを受けます
- Added: mods の `session.state` のイベント（busy・waiting・idle）と `$.session.info()` の `state`。既存の `*` と `session.*` のフックもこれを受け始めます
- Added: mod の Button のホットキーに "/" や "?" のような記号の文字
- Added: mod の `ui.key` のイベント。ターミナルで、これを名指すフックは、プロンプト・ペイン・プロンプトの上で押されたキーを通すか取るか、編集や移動の操作に置き換えられます
- Added: mods のファイルの compare-and-set。`$.fs.stat` が `version` を返し、`$.fs.write` と `$.fs.remove` が `ifVersion` を受けます
- Added: mods の `$.fs.remove`・`$.fs.rename`・`$.fs.copy` と、`$.fs.write` でのバイトの書き込み
- Added: mod の `$.store` の compare-and-set。キーを版付きで読み、その版のままのときだけ `ifVersion` で `set` か `delete` します
- Added: mod が `$.tool.register` で登録するツールの特性（読み取り専用・同時実行して安全・破壊的・コードを実行する・検索のヒント・使う場面の 1 行・表示のタイトル）
- Added: mod の `tool.run` の答えの `content` と `isEnd`。ツールの呼び出しに対してテキストと画像のブロックを Claude に渡し、その後でターンを終えられます
- Added: mod が空のプロンプトの薄い例の行を決められる `Placeholder` の描画の場所と、「Try …」の例を消す `/plugin` の「Example prompts」のスイッチ
- Added: mod の `$.session.usage()` と `session.measure` の `promptCache`（プロンプトキャッシュが温まっているか、いつ切れるか、最後に外れた理由）
- Added: mods の `$.model.stream`（書かれるそばから少しずつ読むモデルの補完）
- Added: mod の `$.model.complete` の呼び出しの `schema` と `thinking`（JSON の返答と拡張思考）。結果は答えたモデルを名指すように
- Added: mods の `$.session.waitUntil`。`claude -p` と SDK の実行は、mod が登録した作業を終了時に最大 30 秒待ちます
- Added: mod 自身の `$` の呼び出しの `next.origin` に `pluginId` と、当てはまる場合は `isOfficial`。その origin を完全一致で比べる mod のテストは新しいフィールドが要ります
- Added: `plugin: "engine"` の下の、mods が読める読み取り専用の `$.state` の値（パーミッションのモードとルール、MCP サーバー、ターミナルのフォーカス）
- Added: `plugin: "engine"` の下の、mods が読める読み取り専用の `$.state` の値（読み込んだプラグイン）
- Added: `$.ui.toast` の `place`・`key`・`priority` のオプション。mod が通知のバーの 1 行を保つ・置き換える・消すことができます
- Added: mods の `$.ui.open` の `wait`。ペインが閉じると、`$.ui.close` に渡した `value` で呼び出しが解決します
- Added: mods が提供する名詞のストリーミングのメソッド。`async function*` で書き、既定値のない 2 つ目の引数に `{ signal }` が渡されます
- Added: mod の名詞のイベントの `next.origin` に `agentId` と `tool_use_id`。どのサブエージェントやツールの呼び出しが求めたかをフックが見分けられます
- Added: `/plugin` に、mod が提供する名詞を呼ぶ mods を挙げる `Used by` の行
- [VSCode] Added: パネルの新しい見た目を試す `claudeCode.newLook` の設定（再読み込みの後に効く）
- [VSCode] Added: フォールバックのモデルが答えたときの会話の中の注記
- [VSCode] Added: エディターが示せないファイルを Claude が上書きするときの、diff のタブとパーミッションのプロンプトの注記
- [VSCode] Added: パネルが示せない入力を MCP サーバーが求めたときの通知（これまでは黙って断っていた）
- [VSCode] Added: ほかのセッションから保留したメッセージの Deny・Deliver・Always deliver のボタン
- [VSCode] Added: Claude apps gateway がセッションを受け付けなくなったときのエラーの Sign in のリンク

**機能改善**

- Opus 4.8 の fast mode の終了と h3「Toggle fast mode while Claude is working」（`fast-mode`・`settings-reference`・`feature-availability`・`agent-view`・`prompt-caching`・`interactive-mode`。詳細はハイライト 3 参照）
- Dispatch の廃止（`platforms`・`remote-control`・`mobile`・`glossary`。詳細はハイライト 4 参照）
- mods のリファレンスの外れた節へのリンクの付け替え（`plugins/mods/api`・`plugins/mods/create`・`plugins/mods/events`・`plugins/mods/gallery`・`plugins/mods/interface`・`plugins/mods/overview`・`plugins/mods/test`・`plugins/mods/troubleshoot`・`plugins/mods/admin`・`terminal-config`・`env-vars`。詳細はハイライト 5 参照）
- **クラウドのセッションのコンパクションの説明が変わった**（`claude-code-on-the-web` の「Manage context」・`model-config` の「Default auto-compact thresholds」・`cloud-environments`）。Claude Haiku 4.5・Claude Sonnet 4.5・Claude Opus 4.5 とそれ以前のモデル、extended context の Sonnet 4.6 と Opus 4.6 では、クラウドのセッションはコンパクションの前に文脈の上限に達しうる、ほかのモデルでは auto-compact のウィンドウが埋まる前に自動でコンパクションする、になりました。早めにコンパクションするには、どのモデルでも環境変数で `CLAUDE_CODE_AUTO_COMPACT_WINDOW` を `150000` のように小さくします。クラウドのセッションが `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` を自分で設定する、という説明と `/autocompact` の案内は外れ、`model-config` の一覧の項目は「クラウドのセッションは、ほとんどのモデルでこれらのしきい値より前にコンパクションする」になっています — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#manage-context) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#manage-context)
- **フックの `if` でパターンを書けるツールが明記された**（`hooks-guide` の「Filter by tool name and arguments with the `if` field」・`hooks`・`tools-reference`）。`Bash`・`PowerShell`・`Monitor` はコマンド、`Read`・`Edit`・`Write`・`NotebookEdit` はファイルのパス（`Edit` と `Write` の両方には `"Edit(*.ts)"` と `"Write(*.ts)"` の 2 つのハンドラー）、`Grep`・`Glob` は呼び出しの `pattern` の引数に当たり、ほかのツールは名前だけを書いてスクリプトで入力を調べる、という一覧です。プロンプトのフックの `"ok": true` は「操作がこのフックを通る（パーミッションのプロンプトはそのまま）」という書き方になり、`tools-reference` のパーミッションのルールの一覧からフックの `if` が外れて、こちらの一覧へのリンクに替わりました — [日本語](https://code.claude.com/docs/ja/hooks-guide#filter-by-tool-name-and-arguments-with-the-if-field) / [English](https://code.claude.com/docs/en/hooks-guide#filter-by-tool-name-and-arguments-with-the-if-field)
- **クラウドのスケジュールタスクのリサーチプレビューの範囲が書き直された**（`routines`）。この文書が扱う Claude Code のクラウドのスケジュールタスクは Enterprise のプランでもリサーチプレビューで、Chat and Cowork unified をオンにした Enterprise のプランでは、claude.ai のチャットと Claude Cowork のクラウドのスケジュールタスクは一般提供です。Team と Enterprise では、どちらの種類にも **Organization settings > Capabilities > Remote sessions** の 1 つのトグルがオンである必要があり、一般提供のものだけを許すことはできません — [日本語](https://code.claude.com/docs/ja/routines) / [English](https://code.claude.com/docs/en/routines)
- **インストールのディレクトリの権限の確かめ方が変わった**（`troubleshoot-install` の「Check directory permissions」）。Bash か Zsh で `~/.claude/downloads`・`~/.local/bin`・`~/.local/share/claude`・`~/.local/state/claude`・`~/.cache/claude` の 5 つを `mkdir -p` で作って書き込めるかを調べ、書けないものがあるかインストールのエラーがその中のパスを名指すなら、`~/.local/bin` と親のディレクトリは `chown -h`、インストールのディレクトリは中身ごと `chown -R` で所有者を自分にしてから、インストールのコマンドをもう一度実行します — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#check-directory-permissions) / [English](https://code.claude.com/docs/en/troubleshoot-install#check-directory-permissions)
- **エラーの対処が書き直された**（`errors`）。「Temp directory refused or cannot be created」は、`is not a directory` ならエラーが名指すシンボリックリンクを消し、`owned by uid` なら `CLAUDE_CODE_TMPDIR` を自分のディレクトリにする、と分けて書かれました。「MCP permission prompt tool not found」は、`claude mcp list` の代わりに `--output-format stream-json --verbose` を付けて `claude -p` を走らせ直し、`"subtype":"init"` の行の `mcp_servers` にサーバーが `connected` と出るかを確かめる、になっています。自動の再試行と「The response above may be incomplete」の、応答が終わった後の失敗の説明も、サーバーのエラー・切れた接続・止まったストリームと明記されました — [日本語](https://code.claude.com/docs/ja/errors#mcp-permission-prompt-tool-not-found) / [English](https://code.claude.com/docs/en/errors#mcp-permission-prompt-tool-not-found)
- **Remote Control の在席のファイルの効く範囲が明記された**（`remote-control` の「Mobile push notifications」・`env-vars`）。`CLAUDE_CLIENT_PRESENCE_FILE` は、server モードの外で、パーミッションのプロンプトと質問のモバイルのプッシュを、ファイルがある間飛ばすもの、になりました。`CLAUDE_CODE_DISABLE_NOTIFICATION_PRESENCE_CHECK` の説明も短くなっています。Fable の使用クレジットの同意プロンプトの項目からは、接続したデバイスでも答えられる、という文と v2.1.323 の条件が外れました — [日本語](https://code.claude.com/docs/ja/remote-control#mobile-push-notifications) / [English](https://code.claude.com/docs/en/remote-control#mobile-push-notifications)
- **サードパーティの配置でのモデルの固定に Claude Models on Google Cloud が加わった**（`model-config` の「Pin models for third-party deployments」。2 回載るページの 2 か所とも）。対象に Claude Models on Google Cloud (Anthropic managed) が加わり、Sonnet 4.5 から移るよう求める警告の対象も、Agent Platform と Microsoft Foundry に Claude Platform on AWS と Claude Models on Google Cloud が加わりました（これらでの引退日は 2026年11月30日）。どの版でも設定から Sonnet 4.5 を外す項目が先になり、`ANTHROPIC_DEFAULT_SONNET_MODEL` も対象に挙がっています — [日本語](https://code.claude.com/docs/ja/model-config#pin-models-for-third-party-deployments) / [English](https://code.claude.com/docs/en/model-config#pin-models-for-third-party-deployments)
- **ZDR の対象外にアーティファクトの Claude Docs と Claude Sheets が明記された**（`zero-data-retention`）。チャットと Cowork のアーティファクトには Claude Docs と Claude Sheets が含まれ、ZDR で無効になる機能の表の Artifacts の行にも両方が入って、Claude Docs の行は 1 つにまとまりました — [日本語](https://code.claude.com/docs/ja/zero-data-retention#what-zdr-does-not-cover) / [English](https://code.claude.com/docs/en/zero-data-retention#what-zdr-does-not-cover)
- **`disableSideloadFlags` が制限しないものが明記された**（`plugins/org` の「Control matrix」）。ローカルの Agent SDK のアプリケーションが `setMcpServers()` のメソッドで加えるサーバーは制限しない、という書き方になりました — [日本語](https://code.claude.com/docs/ja/plugins/org#control-matrix) / [English](https://code.claude.com/docs/en/plugins/org#control-matrix)
- **不正な `.lsp.json` は `claude plugin validate` を通る、と書き直された**（`plugins/components` の「LSP servers」）。確かめるにはプラグインを読み込んで `/plugin` の **Errors** タブを開き、不正な項目があると `Invalid LSP server config for ".lsp.json"` と出てファイルが飛ばされます — [日本語](https://code.claude.com/docs/ja/plugins/components#lsp-servers) / [English](https://code.claude.com/docs/en/plugins/components#lsp-servers)
- **そのほかのページの補足**: `code-review-local` の「Change or build on the review」は、`code-review` という名前のスキルを書くと `/code-review` を置き換える、になり、別名 `/review` はバンドルのレビューを走らせ続ける、という句が外れました。`goal` と `sessions` では、再開したゴールの turn の数とタイマーが戻る、になり、トークンの支出の基準と、達成や解除したゴールは戻さない、という記述が外れました。`headless` の「Follow subagent messages」の最初の `user` のメッセージは、fork 以外のフォアグラウンドのサブエージェントのもの、になりました。`code-mode` の出力の伏せ方は、`images`・`documents`・`imagePagesFailed` を `[]` にした写しをフックが走るたびに返す、になりました。`fullscreen` には、シェルで `CLAUDE_CODE_NO_FLICKER` を設定していても `/tui default` でクラシックの描画に切り替えられる、が加わりました。`agent-sdk/typescript` の `startup_failure_reason` は、変数を設定しないときは標準エラーと終了コードで起動の失敗を確かめる、という書き方になりました。`tools-reference` の `ShareOnboardingGuide` のパーミッションの欄は「Yes」から「No」になり、指定子を取らないツールの説明は、すべての使用に当てるには括弧なしの名前を書く、という書き方になりました。`settings-example` のフックのコマンドは `"\"${CLAUDE_PROJECT_DIR}\"/.claude/hooks/block-rm.sh"` のようにパスを引用符で囲む形に、`scheduled-tasks` と `claude-code-on-the-web` の失われたループは、同じ `/loop` のコマンドを走らせ直す、になりました
- Changed: SDK のセッションが、ホストがいなくなりサブエージェントも走っていなければ、バックグラウンドのコマンド・モニター・ウェイクアップを終えるように。`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` で無効にでき、stream-json に `keep_alive` の行が加わります
- Changed: `--allowedTools` と `--tools` に、いくつかの値に分けて渡した一部の一覧で起動を止めるように。`--allowedTools "Read,Edit,Write"` のように 1 つの値にまとめます
- Changed: コンパクションの後に、アップロードしたファイル・ダウンロード・保存したツールの結果を付け直さないように。Claude は要るときに読み直せます
- Changed: Code Mode を、OpenTelemetry のトレースがオンのセッションでも使えるように。そのコードが行う各ツールの呼び出しに専用のスパンが付きます
- Changed: Team と Enterprise のプランの `/team-onboarding` が、チームへの共有を claude.ai のログインのセッションでだけ提案するように
- Changed: You should know のプラグインで、以前のセッションの話題が別の言葉でまた出ることがあるように（まったく同じものの繰り返しは引き続き省く）
- セルフホストのランナー: Changed: 一部の Linux のホストで時間の上限を過ぎた `SessionEnd` のフックが、自分の始めたバックグラウンドのプログラムも終えるように。時間内に終えるか、セッションの後のフックを使います
- macOS: Changed: Claude の `find` と `grep`、Desktop アプリの Code タブの Grep と Glob が、上の階層から探すときに `~/Library/Containers` と `~/Library/Group Containers` を飛ばすように
- Changed: WSL の `claude mcp add-from-claude-desktop` が、Windows のパスに見える値や未設定の変数を使うサーバーを飛ばして名指し、どの設定ファイルから取り込むかを言うように
- Changed: タブの busy の状態に従うようになったターミナルの進行のバー、`/radio`、スピナーのヒント、タブのタイトルの busy の印を、`/plugin` でオフにできる組み込みのプラグインに
- Changed: `/stickers`・`/radio`・同梱のスピナーのヒントと言葉・例のプロンプト・タブのタイトルの印が、それぞれの組み込みのプラグインが走っていることを要するように。`spinnerTipsOverride` のヒントと `spinnerVerbs` は引き続き出ます
- Changed: 組み込みのプラグインがオフか走っていないコマンドのメッセージが、`/plugin` の一覧と同じ名前でプラグインを名指すように
- Changed: `/compact` が出力するものが、`compaction` の door で `session.append` に届くように。door `command` で `/compact` の出力に合わせていた mods は動かなくなります
- Changed: `prompt.attachment` のフックについて、再開のときは、新しい mod がそれをフックするか `$.ui.invalidate('prompt.attachment')` が呼ばれない限り、添付の書き換えや省略を尋ね直さずに再利用するように
- Changed: スピナーとターンの終わりの言葉を、`/plugin` でオフにできる組み込みの mod に
- Changed: 組み込みの verbs の mod が `-p`・SDK・Desktop・IDE の拡張機能でも走るように。オフにすると VS Code から書き出した会話にも効きます
- Changed: コマンドの答えが、それを書いたプラグインだけを名指すように
- [VSCode] Changed: Cloud のセッションの一覧が、テレポートしたばかりのセッションを、ローカルの写しがある間は隠し続けるように
- [VSCode] Changed: `vscode://anthropic.claude-code/open` のリンクが 5,000 文字を超えるプロンプトを拒むように
- [VSCode] Changed: 出力のログが、起動の後の Claude Code のデバッグの行をログのレベルが Debug のときだけ示すように
- Improved: とても大きな git のリポジトリで、Bash のコマンドが Bash の編集の diff を待つ時間。すぐの成功がないまま 8 回失敗すると、そのセッションではそこで試すのをやめます
- Improved: macOS が `sandbox_apply: Operation not permitted` で Claude Code のサンドボックスの起動を拒んだときのエラーが、ありそうな原因（別のサンドボックス）を名指すように
- Improved: ターミナルのセッション、mod を読み込むセッション、最近のセッションの多いマシンの `/usage` でのメモリーの使用量
- Improved: スクリーンリーダーのモードと構文の色付けがオフのときの、とても長い diff の表示（数秒固まり、多くのメモリーを使うことがあった）
- Windows: Improved: 遅いマシンで PowerShell のコマンドが走るまでの待ちと、Git Bash でのほとんどのコマンドのフックの起動の速さ
- Improved: 多くのフックを設定した長いセッションで、ツールの呼び出し中の入力の反応
- Windows: Improved: 画像の貼り付けの速さ
- Improved: バックグラウンドのセッションの起動の失敗。macOS と Linux では `daemon.log` がエラーの冒頭を示し、macOS でフォルダーを拒まれたときはプライバシーとセキュリティを案内します
- Improved: 多くのファイルを書く Bash のコマンドのパーミッションを確かめている間（auto モードを含む）、遅いディスクでのキー・Esc・Ctrl+C の反応の速さ
- Improved: ファイルの diff の計算の速さ（とくに大きな書き直し）
- Improved: API が画像を大きさで拒んで挙げたときの回復。その画像だけを外し、後のターンでも外したままにします
- Windows: Improved: git のプラグインのマーケットプレイスの追加と更新が、ダウンロードしたばかりのファイルをほかのプログラムが使っているときに再試行するように
- Improved: Artifact のツールのアセットのアップロードの上限を 20 MiB から 32 MiB に
- Improved: Amazon Bedrock の「model identifier is invalid」のエラー。`eu.` のようなリージョンの接頭辞を確かめられないときに、そう言って直し方を示すように
- Improved: `claude plugin validate` が、mod の `$.command.register`・`$.tool.register`・`$.agent.register` の呼び出しで綴る名前を挙げるように
- Improved: `/diff` が、尋ねるボタンがファイルを添付しないときにそう言うように
- Improved: mods を読み込んだときの速さ。マッチャーが合わないフックが、関係のない呼び出し・行・要求を遅くしなくなりました
- Improved: mods を読み込んだときの打鍵の速さ。マッチャーが合わない `prompt.edit` か `prompt.autocomplete` のフックが、関係のないキーを遅くしなくなりました
- Improved: 起動時と `claude plugin validate` での mods の読み込みの速さ
- Improved: `claude plugin validate` とエディターでの、`tool.call` のマッチャーが多い mods の型検査の速さ
- Improved: `claude plugin validate` が、`ui.key` のフックがプロンプトの欄の Enter を取りうる mods を挙げるように
- Improved: mods の `$.session.authorize()` で、保存した claude.ai のサインインのハンドルが、サインインの更新の後も使えるように
- Improved: `ui.offer` で、mod が「Your issue has been closed」の通知も断れるように
- [VSCode] Improved: 多くのスキルとコマンドを入れたときの、Slash commands の絞り込みでの打鍵の速さ
- [VSCode] Improved: 多くのプラグインがあるときの、Manage plugins を開く・探す速さ
- [VSCode] Improved: プラグインが描き直す間の長い会話の性能
- [VSCode] Improved: 数式を含む長い会話をコピーする速さ
- [VSCode] Improved: パネル全体のスクリーンリーダーの対応。パーミッションのカード・セッションの一覧・添付・プラグイン・エージェントのマップ・ダイアログ・メニューに名前・見出し・読み上げが付きました
- [VSCode] Improved: Cloud のタブからセッションを開くこと。Remote Control のセッションにラベルが付き、開けないときは理由を言い、失敗したときは claude.ai へのリンクを出します
- [VSCode] Improved: 遅いシェルのプロファイルが最近のチャットを止めていた場合の、最初のチャットを開くまでの時間。プロファイルは、Claude を開かなくてもウィンドウの起動時に走ります
- [VSCode] Improved: 速さとメモリーの使用量。git のリポジトリで開き直したセッションが早く答え、いくつかのチャットを開いても打鍵と選択が滑らかで、閉じた diff は解放されます
- [VSCode] Improved: コンパクションの多いとても長いセッションを戻すときのメモリーの使用量（拡張機能のホストがメモリーを使い切ることがあった）

**バグ修正**

- macOS と Linux の `claude -p` で、読み手が遅れると、成功した実行のパイプの出力の終わりが失われる問題を修正。最大 30 秒待ち、読まれていないものがあれば警告します
- `git status` がとても遅いか止まると、最初のプロンプト・サブエージェント・`-p` が最大 10 分待つ問題を修正。Claude は 30 秒後に続けます
- トークン数の要求に答えがないと、大きなファイルの読み取り・大きな MCP の結果・`@` メンション・`/context` が 10 分以上止まる問題を修正
- GET のストリームを出さない HTTP の MCP サーバーへのツールの呼び出しが、サーバーかプロキシが答えなしに応答のストリームを閉じた後、最大 5 分止まる問題を修正
- ビルドなどのコマンドがリポジトリで多くのファイルを作っては消す間、Linux でメモリーがギガバイト単位で増え、CPU が 100% のままになる問題を修正
- `--model default` かブロックされた `--model sonnet` がアカウントにないモデルに解決されていたとき、`/background` かウェイクの後にバックグラウンドのセッションがモデルのエラーで失敗する問題を修正
- 起動中に終わるか黙ったままのプラグインの言語サーバーでターンが止まる問題を修正。終わればその呼び出しはすぐ失敗し、黙ったサーバーへの呼び出しは既定で 60 秒であきらめます
- クラウドと headless のセッションで、標準入力を読む `!` のコマンドが 10 分止まる問題を修正
- コード 2 ですぐ終わり続ける `asyncRewake` のフックが、終わりのないループで Claude を起こす問題を修正。ウェイクは連続 8 回で止まります（`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` で変えられる）
- `sandbox.failIfUnavailable` を設定してサンドボックスが起動できないとき、フルスクリーンのモードの Claude Code がメッセージなしに終わり、バックグラウンドのセッションが理由を示さない問題を修正
- リモートのセッションが Stop の後にバックグラウンドの通知を待たせたまま再起動すると、止めた返答がまた走ることがあり、再起動中に止めたメッセージを Claude が見ない問題を修正
- `gh api` で開いたプルリクエストが、コマンドが複数行・パスを引用符で囲んだ・`--input` を使った場合に、プルリクエストの数とセッションのリンクから漏れる問題を修正
- モデルのフォールバックの後、サブエージェントがメインの会話の effort の度合いをフックとシェルのコマンドに報告する問題を修正
- サブエージェント自身の MCP サーバーが、同じ名前の別の MCP サーバーのツールの説明を受け取る問題を修正
- サーバーが HTTP 400 の証明書のページで答えるとき、更新したか新しく加えた mTLS のクライアント証明書がモデルの要求に届かない問題を修正。証明書のエラーは何を確かめるかを言います
- `/model` と SDK のモデルの切り替えが、API の最初の「overloaded」の答えで失敗する問題を修正。モデルの確認は最大 2.5 秒再試行します
- 保存したプロンプトも返答もないセッションで、`CLAUDE_CODE_RESUME_INTERRUPTED_TURN` が誰も頼んでいない要求を Claude に送る問題を修正
- 時間の上限・取り消し・終了で止めた `awsAuthRefresh` か `gcpAuthRefresh` のログインが、完了したサインインとして扱われることがある問題を修正
- 編集が失敗して後で戻したとき、なかったファイルを `/rewind` が消す問題を修正
- Code タブのセッションが、再起動の後に、移って出たはずの worktree に戻る問題を修正
- zip ファイルから読み込んだプラグインの SessionEnd のフックが、終了時に「Plugin directory does not exist」で失敗する問題を修正
- ツールの実行中に Esc を押すと、待たせたメッセージが中断したツールの結果なしに送られる問題を修正
- 2 つのセッションが同時にダウンロードすると、プラグインのマーケットプレイスの追加と更新が失敗し、マーケットプレイスが消えるか不完全なまま残る問題を修正
- WSL と Windows で、クリップボードが答えないとプロンプトが「Pasting…」のまま Enter を受け付けない問題を修正
- Windows: 見張っていたフォルダーが消された後、アイドルのセッションが CPU のコアを 1 つ使い切る問題を修正
- Windows: 一部のネットワークと仮想のドライブのルートでツールの呼び出しが拒まれる問題を修正
- Claude Desktop の読み取り専用のサイドチャット（WSL のセッションなど）が言語の設定を無視する問題を修正
- Remote Control: イベントのストリームが新しい資格情報を拒み続けるときの高い CPU の使用と、走っているセッションが再接続した後、別のデバイスからの Stop が 2 回効く問題を修正
- 長いセッションで、フルスクリーンのモードの外のターミナルのスクロールバックから行が消え、Windows か動きを減らす設定では高いパーミッションのプロンプトの上の行が消える問題を修正
- Claude Desktop の Code タブのサブエージェントに、アプリが拒むタスクの一覧とまとめのツールが出される問題を修正
- Claude がコマンドでフォルダーを移った後、デスクトップアプリの Code タブの @ メンションが違うファイルを添付するか何も添付しない問題を修正
- デスクトップアプリの Code タブの plan モードで、Rewind の後に計画が消える問題を修正
- 同じフォルダーの見張る複数のファイルが起動時になかったとき、`FileChanged` のフックが 1 つのファイルでしか発火しない問題を修正
- 一覧のセッションがとても長いプロンプトで始まっていたとき、エージェントのビューでの打鍵が遅い問題を修正
- ファイルの見張りによる高い CPU の使用を修正（ファイルを見られないときのアイドルのセッションと、起動後に作られたフォルダーや忙しいフォルダーの中のないパスへの `FileChanged` のフック）
- スクリーンリーダーのモードで、エージェントのビューの音声入力が入力の行を描き直し続ける問題を修正
- `--plugin-dir` の mod のフォルダーにコードでも JSON でもないビルドのファイルが多いときの高い CPU の使用を修正
- `claude -p` のフック・MCP サーバー・言語サーバーが大きな出力や通知を休みなく出し続ける間、メモリーが際限なく増える問題を修正
- 読めないか書けないエージェントチームの受信箱で、書き込み中にメッセージが失われ、チームメイトがターンを終わりなく繰り返す問題を修正
- パッケージ版の Windows の Claude Desktop で、WSL の `claude mcp add-from-claude-desktop` がサーバーを見つけないか、古いものを見つける問題を修正
- 短い間隔でログを出すワークフローのスクリプトがギガバイト単位のメモリーを使う問題を修正
- OpenTelemetry の内容のログがオンの長いセッションで、とくにコレクターが遅いか落ちている間、メモリーがギガバイト単位で増える問題を修正
- セッションがアイドルか長いコマンドを走らせている間に言語サーバーが診断を出し直すと、メモリーが増え、次のターンで固まる問題を修正
- 何千もの IDE の診断のあるファイルを編集した後、Ctrl+O で記録を開くと固まり、メモリーを多く使う問題を修正
- CLI が少し止まったときや文字起こし中に Space を押したときに、音声入力が始まらない・プロンプトを送る・言葉が失われることがある問題を修正
- `!` のモードで、タップのモードと自動送信の音声入力が、文字起こしされた言葉をすぐシェルのコマンドとして走らせる問題を修正
- 狭いターミナルでモデルの引退の警告が切れる問題と、高いターミナルで Ctrl+O を繰り返した後にフルスクリーンの表示の上が空白のままになる問題を修正
- バックグラウンドで走っている間にターミナルか出力のパイプがなくなると、`claude remote-control` が落ち、コンピューターがオンラインと示されたままになる問題を修正
- `/compact` の後に、クラウドのセッションが最後の状態と 1 行の要約を失う問題を修正
- Windows の改行のルール・スキル・コマンド・エージェント・出力スタイルが、引用符のないコロンかグロブを含むとヘッダー（パスや名前）を無視する問題を修正（anthropics/claude-code#80890）
- 奇数バイトの UTF-16LE のファイルで、Edit が最後のバイトを黙って落とす問題を修正。Edit と NotebookEdit はそうしたファイルを拒みます（anthropics/claude-code#105747）
- mod の `session.compact` のフックが自動のコンパクションを置き換えた後、ターンが終わるまでスピナーが「Running SessionStart hooks…」のままになる問題を修正（anthropics/claude-code#106462）
- チームメイトが長いコマンドか MCP の呼び出しを走らせている間、その表示が空白になる問題を修正
- つながった多くのタスクを一度に消すと、消したタスクが戻る問題を修正
- カスタムのヘッダーのないサーバーで、バックグラウンドのサブエージェントがタスクを待っている間にセッションをバックグラウンドに移すと、リモートの MCP のツールが 2 回走る問題を修正
- 一部の「Always allow」のルールを設定ファイルに保存できなかったとき、デスクトップアプリとほかの SDK のホストに知らされない問題を修正
- Google Cloud の Agent Platform の Claude Desktop のセッションに資格情報がないとき、macOS がローカルネットワークのデバイスを探す許可を求める問題を修正。`GCE_METADATA_HOST` に名指したサーバーは引き続き使われます
- クラウドのセッションで、遅れたパーミッションの答えの後に読み取り専用の MCP のツールの呼び出しが飛ばされたとき、Claude がそのツールは何も返さなかったと報告する問題を修正
- とても大きな画像をいくつも同時に読むと、メモリーを多く使う問題を修正
- Claude の作業中に打ったプロンプトの多くが、送る前に Claude Code が終わると履歴から失われる問題を修正
- 走っているワークフローのエージェントにメッセージを送ると、ワークフローの外で 2 つ目の写しが始まる問題を修正
- Windows: `/desktop` と `claude --desktop` が、ウィンドウを示さずに Claude Desktop を起動することがある問題を修正
- SendMessage がエージェントチームについて Claude を誤らせる問題を修正。忙しいチームメイトやリードはターンの終わりにメッセージを読み、チームメイトのいないリードには `main` へ送る必要があります
- セッション間のメッセージで、一部のクラウドのセッションがオフラインの Remote Control のセッションとして挙がる問題を修正
- サービスが短く止まる間、クラウドか Remote Control のセッションに送った一部のメッセージが失敗する問題を修正。Claude Code は最大 1 分待って試し直します
- 一部のプロキシの裏で、ストリームした応答が展開のエラーで終わる問題を修正
- 一部のセキュリティのソフトウェアを動かしているマシンで、Windows で落ちる問題を修正
- Google Cloud の資格情報の実行ファイルがないか強制終了されると、Google Cloud の Agent Platform への要求が止まる問題を修正
- 新しいアーティファクトの質問に答えた後、Claude が使うデザインシステムなどをさらに尋ねる問題を修正
- 有効にしたプラグインが欠けていないのに、クラウドのセッションがプラグインのマーケットプレイスを取得できなかったと警告する問題を修正
- Read の拒否のルールを設定しているとき、Grep が多くのファイルに当たると固まる問題を修正
- 画像か PDF についてのゲートウェイの 400 のエラーが要求の全体を引用して返すと固まる問題を修正
- ローカル・SSH・WSL のセッションで、`/goal` の後にデスクトップアプリの Code タブがアイドルに見える問題を修正
- Claude がアイドルの間にバックグラウンドのコマンドかエージェントが終わったとき、Claude Desktop の Code タブが再読み込みまで通知を出さない問題を修正
- git の要約が、フラグの値や記号をマージしたブランチとして名指し、すでにマージかクローズ済みのプルリクエストをマージかクローズしたと報告する問題を修正
- Opus 4.8・Sonnet 5.5 とそれ以降のモデルで、プロンプトの提案・`/btw`・`/recap` のようなバックグラウンドの要求が advisor に相談することがある問題を修正
- Write・Edit・NotebookEdit がつながったフォルダーをマウントのパスで名指したとき、クラウドの Cowork のセッションが保存したファイルを報告する問題を修正
- Linux で、コマンドが消して作り直したフォルダーの変更が Bash の編集の diff から漏れる問題を修正
- クラウドのセッションを止めるよう言っていた `/autofix-pr` のメッセージを修正。アーカイブするよう言い、起動中の Esc では、始まってしまったかもしれないと言います
- 大きな git のリポジトリで、コマンドが多くのフォルダーを消す・移す・作ると、Linux でターミナルが固まる問題を修正
- 大きな git のリポジトリで、Linux のサンドボックスのコマンドの後の待ちが 2 倍になる問題を修正
- 新しいマシンの最初のセッションで、`/reload-plugins`・`plugin marketplace add`・ほとんどのバックグラウンドの更新が、プラグインの任意の依存を 1 つしか入れない問題を修正
- 2 つのスキルのフォルダーが同じ名前になると、プラグインのスキルの名前がセッションごとに違うスキルを走らせる問題を修正し、そのフォルダーを名指す `/plugin` の警告を加えました
- モードや設定を変えた後、モデルに送るツールの説明（Bash の auto モードの文言など）が古いままになる問題を修正。メインの会話のコンパクションと `/clear` で更新されます
- Code Mode で、コードが大きな MCP の結果やコマンドの出力を伴う呼び出しを多く行うと、走っている間と終わった後にメモリーを多く使う問題を修正
- バックグラウンドのコマンドがいくつかある状態での再起動の後、失敗したターンの後、Remote Control でスキルが始まるときに、アプリに内部のテキストが出る問題を修正
- `aws login` でサインインした Bedrock のセッションが、トークンの更新の後に `awsAuthRefresh` をまた走らせるか、セッションが切れたと報告する問題を修正
- セルフホストのランナー: セッションのトークンの更新の後、長く走るプロセスの `git fetch` と `git push` が失敗する問題を修正。ラッパーは、写しや単一のファイルのマウントではなく、トークンのファイルのフォルダーを見せる必要があります
- `/code-review` などの名前付きのサブエージェントが走った後、`@` だけではファイルの候補が隠れる問題を修正。サブエージェントの名前を補完するには最初の 1 文字を打ちます
- macOS のファイル名のような、分解したアクセント・かな・ハングルを含むテキストを、ctrl+r の履歴の検索が見落とす問題を修正
- 冗長な出力をオフにした後のように、多くの長いツールの結果が一度にたたまれると、フルスクリーンのモードで落ちる問題を修正
- いくつかのパネルを開いているとき、ctrl+x のタブの切り替えが画面のパネルではなく隠れたパネルに移る問題を修正
- セッションがほかのセッションかスクリプトからのメッセージを保留・解放・破棄するとき、`claude remote-control` のターミナルに何も出ない問題を修正
- SDK のホスト自身の ConfigChange のフックがその編集を許したとき、ホストの設定の保存が同じ設定ファイルの新しい編集を上書きする問題を修正
- 設定ファイルが Nix や home-manager の `/nix/store` のような、とても大きく忙しいフォルダーにリンクしていると、アイドルのセッションが CPU を多く使う問題を修正
- macOS と Linux で、起動のファイルで止まったシェルが Claude Code の終了の後も残り、CPU のコアを 1 つ使い続けることが多い問題を修正
- 終わったタスクに起こされたアイドルのバックグラウンドのセッションが引退せず、プロセスが何日も走り続ける問題を修正
- 何も変わっていないのに、`claude remote-control` が状態のブロック全体を毎秒ログファイルか systemd のジャーナルに書く問題を修正
- mod が長いテキストか別の `Code` のブロックの隣の行に `Code` のブロックを描くと、落ちるか固まる問題を修正
- mod が時間内（100 ms、プロンプトのテキストは 16 ms）に描いて答えるときのちらつきを修正（空白の行、スピナーやターンの要約、終わったツールの行が走っていると示される、色なしのプロンプトのテキスト）
- 前面に残る `$BROWSER` が、10 分後か Claude Code の終了時に閉じられる問題を修正
- 返答のコードフェンスの後にさらにブロックがあると、mod の `CodeBlock` の描画がスクロールバックに失われ、送ったプロンプトが隠れたままになる問題を修正
- mod の `$.agent.spawn` の `cwd` が無視される問題を修正。サブエージェントはそのフォルダーで走るか、理由とともに起動を拒まれます
- [VSCode] 「Resolve in Terminal」を修正。スクリーンリーダーの利用者には、キーボードをターミナルに置いてスクリーンリーダーのモードで Claude Code を開き、開いた通知が選択肢を覆わなくなりました
- [VSCode] ログアウトがまだ走っている間に「Sign in again」がサインインの画面を開き、新しいサインインが消えうる問題を修正
- [VSCode] ファイルがなくなったエージェントの記録が何も示さない問題と、エージェントが 1 つの返答でいくつも呼び出したときにツールの呼び出しと結果が失われる問題を修正
- [VSCode] パネルの最初の読み込み中にエディターを閉じると、パネルのスタイルが当たらないままになる問題を修正
- [VSCode] ダイアログの横のクリックで打ったテキストが落ちる問題、diff のダイアログの Find の欄かメニューでの Escape で全部が閉じる問題、ほとんどのダイアログの裏でペーストや打つ前の undo がメッセージの下書きを変える問題を修正
- [VSCode] `Bash(*)` のような手書きのパーミッションのルールを消すときの「rule not found」を修正
- [VSCode] Claude の起動の直後に開いた MCP サーバーのダイアログに claude.ai のコネクターがない問題と、遅い読み込みの後にエディターからキーボードを奪う問題を修正
- [VSCode] 自分・フック・プラグインが走る前に呼び出しを変えたとき、コマンドの行に何の印も出ない問題を修正
- [VSCode] 認証トークンのとき、Account & Usage が「Anthropic Console」と示す問題を修正
- [VSCode] Claude が計画を書いていないのに、計画のカードが「Accept this plan?」と尋ねる問題を修正
- [VSCode] セッションを rewind かフォークするとブックマークが失われる問題を修正
- [VSCode] リモートのウィンドウで、バックグラウンドのターミナルの `@terminal` のメンションが出力を送らない問題を修正
- [VSCode] ブラウザーを開いていないのに Claude in Chrome をオンにした後、ブラウザーのバナーが「Browser connected」と言う問題を修正
- [VSCode] ズーム・メニューを開く・No と答える・たたんだツールの呼び出しを開く、の後に、会話が動くか、メッセージの欄やパーミッションのプロンプトの裏で終わりの手前で止まる問題を修正
- [VSCode] 送信に失敗するとフィードバックの報告が失われる問題と、保存に失敗するとサンドボックスのパターンが消える問題を修正
- [VSCode] サインインの画面の起動のエラーが点滅し、2 回出て、サインインの後も残る問題を修正し、そのエラーをスクリーンリーダーに読み上げさせるように
- [VSCode] `/focus` が使えないと答える問題と、スラッシュのコマンドの一覧に内部のコマンドが出て `/usage-credits` が `/usage` より上に並ぶ問題を修正
- [VSCode] ウィンドウを再読み込みした後、保留中の編集の diff のタブがエラーのページのままになる問題を修正
- [VSCode] 型の違う入力のツールの呼び出しが、失敗の行の代わりに「Something went wrong」を示す問題と、エージェントのカードからパネルを落とす問題を修正
- [VSCode] プラグインのペインとポップアップを修正（状態の行が更新のたびに入れ替わる、押したコントロールが消えたペインの裏に新しいペインが開く、高いポップアップがタイトルを越えて開く）
- [VSCode] メッセージの欄を修正（マイクのボタンが Enter と Space を無視する、コマンドの引数のヒントが Tab の後に消える、空のファイルが知らせなしに省かれる）
- [VSCode] Linux の Orca のスクリーンリーダーが、1,000 文字を超える返答とエラーを読み上げない問題を修正
- [VSCode] エージェントのマップを修正（カードが以前の実行の報告を止めた理由として示す、生の JSON や生のタグを示す、開いている間に行が並び替わる）。サブエージェントの報告への Claude Code の注記も加えました
- [VSCode] VS Code で開いたクラウドのセッションが、以前の API のエラーを自分の返答として Claude に繰り返す問題を修正
- [VSCode] リモートのウィンドウで Claude のタブに戻った後、メッセージの欄がキーボードのフォーカスを取らない問題を修正
- [VSCode] 遅い接続でウィンドウを開いた後にサインアウトされる原因の 1 つを修正。ログインの更新に最大 25 秒をかけられます
- [VSCode] auto モードで、バックグラウンドのエージェントのメッセージが報告ではなく Claude 向けのテキストで始まる問題を修正
- [VSCode] エディターの応答に 10〜30 秒かかったとき、編集のパーミッションのプロンプトの Yes が diff のタブでの変更を落とす問題を修正
- [VSCode] ウィンドウを開いたままセッションが止まるか再起動したとき、間隔のない `/loop` が黙って終わる問題を修正。チャットがそう言い、始め直し方を示します
- [VSCode] 言語のないコードブロックから svn や diff -u のパッチをコピーすると最後の改行が落ち、git apply が拒む問題を修正
- [VSCode] Use Terminal の設定がすでにオンなのに、ターミナルへの切り替えを勧めるバナーが出る問題を修正
- [VSCode] `args` のフィールドが空のとき、Accept と Reject Proposed Changes のキーバインドが何もしない問題を修正
- [VSCode] チャットの行の誤った言葉を修正（Grep と Glob の数、止めた後の「Thinking...」、開き直したときの「No response requested.」、Windows での完全なパス、スラッシュのコマンドの出力の色のコード）
- [VSCode] settings.json の `model` が文字列でないとき、パネルが「Something went wrong」を示す問題を修正
- [VSCode] サーバーが約 1 分以内に接続か失敗したとき、MCP サーバーのダイアログが開き直すまで「Connecting…」のままになる問題を修正
- [VSCode] `/plugin` が Manage plugins を開かずに `/plugin-authoring` のスキルを走らせる問題を修正
- [VSCode] 狭いか低いパネルで Modes のメニューと auto モードのカードが切れる問題と、Claude の長い質問が最初の行を越えてスクロールした状態で開く問題を修正
- [VSCode] 正確な名前のファイルがあるのに、チャットのリンクが似た名前のファイルを開く問題と、CRLF の改行のファイルで複数行の編集のリンクがファイルの先頭で開く問題を修正
- [VSCode] ほとんどのチャットで、大きな編集のたびにチャットのパネルが約 5 秒固まる問題を修正。とても大きな diff は、行全体を変更として示すことがあります
- [VSCode] Claude がまだ起動中に続けて 2 つのモデルを選ぶと、最初のメッセージが最初のモデルで走る問題を修正
- [VSCode] VS Code のウィンドウが背面にある間に終わった返答に、未読の印が付かない問題を修正
- [VSCode] Claude Desktop かターミナルで始めたセッションが、ウィンドウを再読み込みするまでセッションの一覧にない問題を修正
- [VSCode] Restart Extensions の後に、チャットのタイトルが同じ Claude のタブが開き直らない問題を修正（次の更新から効く）
- [VSCode] パネルからサインインした後に Learn Claude Code のチェックリストがない問題、狭いサイドバーでそのポップアップが切れる問題、一部の段階がウィンドウの再読み込みの後にしかチェックされない問題を修正
- [VSCode] Option+Enter（Alt+Enter）が改行を加えずにメッセージを送る問題を修正
- [VSCode] テレポートしたセッションを修正（取り消したテレポートがブランチを出さない、チェックアウトか手での切り替えの後にブランチの通知が戻る、タイトルが失われる、ファイルのリンクがローカルのファイルを開かない）
- [VSCode] Claude in Chrome がつながらないか、そのインストールの通知に答えなかったとき、`@browser` を含むメッセージが失われる問題を修正
- [VSCode] プラグインのオプションを保存したとき、Manage plugins を閉じると再起動の通知が消える問題を修正
- [VSCode] GitHub Copilot Chat がオンで OpenTelemetry の書き出しがオフのとき、または拡張機能が変数を同じ値に設定するときに、新しいチャットで Claude Code が再起動して SessionStart のフックを走らせ直す問題を修正
- [VSCode] 新しく開いた一部のパネルが、パーミッションのプロンプトへの早いクリックを無視し、1 秒に 1 回しか更新しない問題を修正
- [VSCode] Claude の作業中に `/model` が何も言わずにモデルの選択を閉じる問題を修正
- [VSCode] 2 回目のクリックが何かを置き換えるか消す問題を修正（2 つ目のプラグインのアンインストール、MCP サーバーの無効化、コードの rewind か削除の確定、スタイルのファイルの置き換え）
- [VSCode] 返答中にモデルを切り替えた後、モデルのボタンが古いモデルを再び示す問題を修正
- [VSCode] 4 つ以上のカーソルで打った最後の文字かペーストが、提案された diff をすぐ保存すると失われる問題を修正
- [VSCode] チャットの Select All と Copy が何もコピーしない問題を修正
- [VSCode] Send か Stop のボタンをクリックした後、打った文字が失われるか、走っているターンが止まる問題を修正
- [VSCode] 音声入力のエラーが、打つか送った後もメッセージの欄の上に残り、スクリーンリーダーに読み上げられない問題を修正
- [VSCode] シェルの出力とツールのエラーが、ペルシア語・ウルドゥー語・ヒンディー語・ベンガル語・シンハラ語・クメール語・ラオ語などが字形や語の区切りに要る見えない文字を書き出してしまう問題を修正
- [VSCode] チャットの読み込み中に送ったプロンプトがチャットから消える問題を修正
- [VSCode] Claude の返答中にパネルを動かす、そのタブを新しいウィンドウに移す、Reload Webviews を走らせる、の後に、返答の一部がチャットから欠ける問題を修正

**その他**

- **説明の文が外れたり短くなったりしたページ**: `channels`（チャネルが段階的に提供されている、という文）、`claude-code-on-the-web`（クラウドのコンテナーの起動中にセットアップの段階のチェックリストを出し、打ったメッセージを待たせる、という段落と、自動修正が GitHub の活動を購読する仕組みの説明）、`plugins/code-intelligence`（クラウドのセッションに付いたターミナルでは推奨のダイアログが出ない、という項目）、`vs-code`（CLI との比較の表の「Tab completion」の行）、`managed-settings`（ユーザー・プロジェクト・ローカルの設定のファイルは厳密に検証される、という段落）、`memory`（取り込んだファイルを先に読む、という句）、`sub-agents`（すべてのフックのイベントに対応する、という文）、`debug-your-config`（`/hooks` の説明）、`model-config` と `settings`（起動時のヘッダーがモデルを設定したファイルを名指す、という記述）、`permission-modes`（v2.1.283 より前は Pro・Max・Ultra・Team のプランだけで auto モードが既定、という文）、`computer-use`（広い権限のアプリはブロックされない、という文）、`plugins/mods/overview` と `plugins/mods/interface`（mod はパーミッションのプロンプトを変えられない、パーミッションのプロンプトは描画の場所ではない、という文）、`plugins/mods/interface`（mod は自分でキーボードを読まない、という文）です
- **版の条件が外れたもの**: `output-styles` の Concise（v2.1.237）、`settings-reference` と `interactive-mode` のスペルチェック（v2.1.235）、`plugins/cli-reference` の名前だけでの更新（v2.1.246）、`plugins/marketplace-reference` の `metadata.pluginRoot`（v2.1.239、2 か所）、`env-vars` の `CLAUDE_CODE_FORCE_STRIKETHROUGH`（v2.1.186）と `VERTEX_REGION_CLAUDE_5_OPUS`・`VERTEX_REGION_CLAUDE_5_SONNET`・`VERTEX_REGION_CLAUDE_FABLE_5` の「Added in」です
- **言い回しの整理**: `permission-modes` の分類器の費用の注記、`permissions` の読み取り専用のコマンド（「これらの場合」から「このような場合」。2 回載るページの 2 か所とも）、`worktrees`、`settings` の「Fix a broken settings file」、`plugins/create-marketplace`・`plugins/manifest-reference`・`plugins/marketplace-reference` の検証のメッセージへの案内、`agent-sdk/secure-deployment` のプロキシ、`agent-sdk/typescript` の `AskUserQuestion`、`tools-reference` の Agent・`AskUserQuestion`・Grep、`env-vars` の `CLAUDE_CODE_OTEL_SHUTDOWN_TIMEOUT_MS` と `CLAUDE_CODE_PLUGIN_DIR_WATCH`、mods のページの再読み込みの説明（「保存するたび」から「コードが変わったとき」）です。`cloud-environments` の `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`（2 回載るページの 2 か所とも）と `terminal-config` の mod の `Image`（同）のリンク先も替わりました

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-29.md](./archives/latest/2026-11-29.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-29.md](./archives/latest-detail/2026-11-29.md)

<!--
base_commit: 0df2fb88fa674f9bdda31a4b90353087c7d70628
head_commit: 5e05645ee6c89c615926bb6e0f478b9be9d33b80
generated_at_full: 2026-12-01T15:09:40+09:00
-->
