---
対象期間: 2026年12月05日 〜 2026年12月06日
作成日: 2026-12-06
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、claude.ai のコネクターへ手元のファイルを送る機能がベータとして `mcp` に載り、`permission-modes`・`code-mode`・`env-vars`・`errors` にもその扱いが加わった回です。あわせて、別のセッションの中で始めた対話セッションの保存についての説明が `errors`・`sessions`・`env-vars` で書き直され、`/ship` のトラブルシューティングにはメッセージの行が加わりました**。差分に現れたのは 7 ページで、50 行以上変わった大幅更新のページはありません（最も多いのは `mcp` の 28 行）。新規ページと新着情報のページはなく、`llms.txt` と changelog は変わっていません。`llms-full.txt` の生の差分は追加 50・削除 11 で、総行数は 139,764 行から 139,803 行になりました。

主要なものを以下に挙げます。

1. コネクターへ手元のファイルを送る機能（ベータ・v2.1.333 以降）が `mcp` に載った。コネクターごとの最初の転送は auto や `bypassPermissions` でも権限のプロンプトが出る
2. 別のセッションの中で始めた対話セッションの保存の説明が書き直され、v2.1.337 より前はそうしたセッションを保存しなかったと載った。セッションのピッカーに出ない場合の再開のしかたも加わった
3. `/ship` のトラブルシューティングで、git・CI・エージェントを設定するファイルの行がメッセージで引く形になり、`Not in the commit:` の行が加わった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**コネクターへファイルを送る機能がベータとして載った**](#1-コネクターへファイルを送る機能がベータとして載った):  
  `mcp` の「Use MCP servers from claude.ai」に h3「Send files to a connector」ができ、要件（v2.1.333 以降の対話のローカルセッション、499 MiB まで など）と承認のしかたが載りました。Google Drive・Gmail・Microsoft 365 以外のコネクターへの最初の転送は、auto や `bypassPermissions` のモードでも権限のプロンプトが出ます（`dontAsk` のモードでは転送が失敗します）
2. [**別のセッションの中で始めたセッションの保存の説明が書き直された**](#2-別のセッションの中で始めたセッションの保存の説明が書き直された):  
  `errors` の「Transcript saving is off」の節は、保存をオフにしたセッション（`claude -p --no-session-persistence` など）の中で始めた場合の通知という説明になり、「v2.1.337 より前は保存しなかった」の 1 文が加わりました。`sessions` にはピッカーに出ないセッションの再開のしかたが載り、`env-vars` の 2 つの変数の説明は短くなっています
3. [**/ship のトラブルシューティングにメッセージの行が加わった**](#3-ship-のトラブルシューティングにメッセージの行が加わった):  
  `ship-command-troubleshooting` で、git・CI・コーディングエージェントを設定するファイルの行が `Your work changes files that can run code or set rules elsewhere` というメッセージで引く形になり、`Not in the commit:` に続いてファイルが示されたときの行が加わりました
<!-- light:highlight-list:end -->

## 1. コネクターへファイルを送る機能がベータとして載った

**`mcp` の「Use MCP servers from claude.ai」に、h3「Send files to a connector」と、その下の h4「File transfer requirements」「Approve files sent to a connector」ができました。** ファイル転送に対応したコネクターへ手元のファイルを送るには、ファイル名を挙げて Claude に頼みます（例: `Attach ./reports/q3-summary.pdf to the ticket I opened today`）。権限のプロンプトが出たら承認します。

- **要件**（ファイル転送はベータ）:
  - **セッション**: ターミナルか VS Code で始める、対話のローカルセッション
  - **バージョン**: Claude Code v2.1.333 以降
  - **設定**: 機能フラグの取得がオン、Code Mode がオフ、`ANTHROPIC_BASE_URL` に独自の値を設定していない
  - **コネクター**: claude.ai で Anthropic Directory から追加したもの。Google Drive・Gmail・Microsoft 365 は、それぞれ独自のファイルのツールを使います
  - **ファイルサイズ**: 499 MiB まで
- **Team と Enterprise のプラン**: Owner に、Organization settings > Connectors の **File uploads to connectors** の設定をオンにしてもらいます。Owner がオンにできない場合は、ファイル転送を使えない組織についてのサポート記事を見ます。この設定では、Google Drive・Gmail・Microsoft 365 へのアップロードは塞げません
- **承認**: Google Drive・Gmail・Microsoft 365 以外の各コネクターについて、手元から最初にファイルを転送する前に、auto や `bypassPermissions` のモードでも権限のプロンプトが出ます。`dontAsk` のモードではその転送は失敗するので、ほかの権限モードで承認します。それ以外のファイルの送信は、同じコンピューターでの後のセッションのものや、Google Drive・Gmail・Microsoft 365 へのアップロードすべてを含め、権限モードとルールが許せばプロンプトなしで進みます

**ほかのページにもこの機能の扱いが加わりました。**

- **`permission-modes`**: 「Actions no mode auto-approves」の一覧、「How auto mode evaluates actions」の手順 1（allow ルールが当たってもプロンプトが出る）と手順 3（分類器が許してもプロンプトが出る）、「Allow only pre-approved tools with dontAsk mode」の「allow ルールや `PreToolUse` フックが承認できないもの」の一覧に、Google Drive・Gmail・Microsoft 365 以外のコネクターへの最初のファイル転送が加わりました
- **`code-mode`**: 「Code Mode limitations」に **Connectors** の項目ができ、ファイル転送でファイルを送れないと載りました
- **`env-vars`**: 「Features that need feature-flag fetching」の、取得がオフのときにできないことの一覧に、ローカルセッションでのファイル転送が加わりました
- **`errors`**: 「Find your error」の表に 2 行ができました。`No file was sent: the first time that Claude Code sends a file to a connector` は「Approve files sent to a connector」を、`No file was sent: an organization policy doesn't allow sending files to claude.ai connectors` / `Your organization's settings don't allow sending files to connectors` は「Send files to a connector」を指します

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#send-files-to-a-connector)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#send-files-to-a-connector)
- [権限モードを選択する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permission-modes#actions-no-mode-auto-approves)
- [Choose a permission mode - Claude Code Docs (English)](https://code.claude.com/docs/en/permission-modes#actions-no-mode-auto-approves)

## 2. 別のセッションの中で始めたセッションの保存の説明が書き直された

**`errors` の「Transcript saving is off because of an inherited CLAUDE_CODE_CHILD_SESSION marker」の節が書き直されました。** この通知は、保存をオフにした別のセッション（例: `claude -p --no-session-persistence` の実行）の中で対話セッションを始めたときに、新しいセッションに出ることがある、という説明になりました。

- **対処**: この会話の写しを残すには、セッションで `/export` を入力します。次のセッションを保存するには、いったん終了し、シェルから `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1` を設定して `claude` を始めます
- **加わった 1 文**: 「v2.1.337 より前は、別のセッションの中で始めた対話セッションを Claude Code は保存しなかった」
- **外れた記述**: `CLAUDE_CODE_CHILD_SESSION` を継承した対話セッションを入れ子として扱い、トランスクリプトを保存しない、という説明、マーカーがターミナルや `screen` のセッション、ランチャーのような長く残る中継を通って漏れたときの誤判定の説明、tmux の場合は自動で検出して保存を続ける、という段落、それに、意図して入れ子にしたなら対応不要・最上位のセッションなら再起動・ランチャーの環境から変数を外す、の 3 つの対処が外れました

**`sessions` の「Where the session picker looks」に段落が加わりました。** 別のセッションの中で（例: Claude が開いたターミナルのウィンドウで）始めた対話セッションは、自分で開いたターミナルではピッカーに出ず、`claude --continue` もそこでは飛ばします。

- **そのセッションを再開するには**: トランスクリプトのファイル名にある ID で `claude --resume <session-id>` を実行します。セッションが保存されていなければ再開できません
- **次のセッションをピッカーに出すには**: 始めるときに `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1` を設定します。Claude が始めた tmux サーバーの中のセッションは、すでにピッカーに出ます

**`env-vars` の 2 つの変数の説明が短くなりました。**

- **`CLAUDE_CODE_CHILD_SESSION`**: 設定される子プロセス（Bash・PowerShell・Monitor のツール、フックとステータスラインのコマンド）、stdio の MCP サーバーには設定されないこと、v2.1.172 以降が要ることは残り、`CLAUDECODE` との違い、入れ子の対話の TUI を `--resume`・`--continue`・上矢印の履歴・`claude agents` の一覧から除くこと、`claude -p` のセッションは保存されること、`CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1` でこの除外を上書きできること、の記述が外れました
- **`CLAUDE_CODE_FORCE_SESSION_PERSISTENCE`**: 「別の Claude Code セッションの中で始めた対話セッションとそのプロンプトの履歴を、通常どおり保存する」という説明になりました。`screen` のセッションやバックグラウンドのランチャーから継承した値による誤判定、v2.1.178 以降の tmux の自動検出、v2.1.169 以前・v2.1.170・v2.1.171 での挙動についての記述は外れています

- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#transcript-saving-is-off-child-session-marker)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#transcript-saving-is-off-child-session-marker)
- [セッションの管理 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sessions#where-the-session-picker-looks)
- [Manage sessions - Claude Code Docs (English)](https://code.claude.com/docs/en/sessions#where-the-session-picker-looks)

## 3. /ship のトラブルシューティングにメッセージの行が加わった

**`ship-command-troubleshooting` の「Public repositories and files that /ship doesn't commit」の表で、git・CI・コーディングエージェントを設定するファイルの行が改められました。** これまでの「`.gitignore`・`CLAUDE.md`・`.github/` 配下のような、git・CI・コーディングエージェントを設定するファイルを変えた」という状況の書き方から、`Your work changes files that can run code or set rules elsewhere` というメッセージが、`.gitignore` のような git・CI・コーディングエージェントを設定するファイルについて出る、という書き方になりました。例から `CLAUDE.md` と `.github/` 配下は外れています。対処（既定のブランチ以外のブランチで、自分でコミットする）は変わりません。

**「Pull request results that you didn't expect」の表に行が加わりました。** `Not in the commit:` に続いて `CLAUDE.md` や GitHub Actions のワークフローのようなファイルが示された場合、そのファイルをプルリクエストに加えるには、プルリクエストが開いた後に、プルリクエストのブランチでそのファイルをコミットし、シェルで `git push origin <branch>` を実行します。

- [/ship と /steward のトラブルシューティング - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command-troubleshooting#public-repositories-and-files-that-%2Fship-doesn%E2%80%99t-commit)
- [Troubleshoot /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command-troubleshooting#public-repositories-and-files-that-%2Fship-doesn%E2%80%99t-commit)
- [/ship と /steward のトラブルシューティング - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/ship-command-troubleshooting#pull-request-results-that-you-didn%E2%80%99t-expect)
- [Troubleshoot /ship and /steward - Claude Code Docs (English)](https://code.claude.com/docs/en/ship-command-troubleshooting#pull-request-results-that-you-didn%E2%80%99t-expect)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のまま変わらず、`llms-full.txt` の `Source:` の行も 225 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
（今回の対象期間に大幅更新されたページはありません。最も多いのは `mcp` の 28 行（追加 28・削除 0）で、`errors` の 15 行（追加 7・削除 8）、`sessions` の 5 行（追加 5）と `env-vars` の 5 行（追加 3・削除 2）が続き、どれも 50 行に届きません）
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。今回は 2 回載るページにも changelog にも変化がなく、ページの並びの変化も、内容がそのまま移ったページもありません。

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません（440 行・URL 220 のまま）。対象期間の取り込みは `76352f4` の 1 回です。`llms-full.txt` で差分に現れたのは **7 ページ**（`mcp` 28 行、`errors` 15 行、`sessions` 5 行、`env-vars` 5 行、`permission-modes` 4 行、`ship-command-troubleshooting` 3 行、`code-mode` 1 行）で、合計は追加 50・削除 11 です（生の差分と一致します）。changelog のページは変わっておらず、最新は前回と同じ v2.1.337 です。以下はこれらのページの変更で、新着情報（whats-new）のページはありません。

**新機能**

- コネクターへのファイル転送（`mcp` の「Send files to a connector」と、その h4 の 2 つ。詳細はハイライト 1 参照）
- 最初のファイル転送の扱いが権限モードの 4 か所に加わった（`permission-modes`。詳細はハイライト 1 参照）
- Code Mode の制限の **Connectors** の項目（`code-mode`。詳細はハイライト 1 参照）
- 機能フラグの取得がオフのときにできないことにファイル転送が加わった（`env-vars`。詳細はハイライト 1 参照）
- エラーの一覧のファイル転送の 2 行（`errors`。詳細はハイライト 1 参照）

**機能改善**

- 別のセッションの中で始めた対話セッションの保存とピッカーの説明（`errors`・`sessions`・`env-vars`。詳細はハイライト 2 参照）
- `/ship` の、設定のファイルの行と `Not in the commit:` の行（`ship-command-troubleshooting`。詳細はハイライト 3 参照）
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月05日 18:02:40 UTC から 2026年12月06日 15:44:40 UTC に替わったほか、`mcp` の「Send files to a connector」とその下の「File transfer requirements」「Approve files sent to a connector」の 3 つの見出しが加わりました（7,062 行から 7,065 行）。これは `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しも、この 3 つが加わっただけです（6,477 から 6,480）。

**参考リンクについて**: 日本語版は、差分に現れた 7 ページの HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・メッセージ・リンク先のアンカーなど。base と head の `llms-full.txt` で数が違うもの）が英語版と同じだけあるかです。`v2.1.333`・`v2.1.337`・`ANTHROPIC_BASE_URL`・`dontAsk`・`bypassPermissions`・`#approve-files-sent-to-a-connector`・`#send-files-to-a-connector`・`errors` の新しい 2 行のメッセージ・`claude -p --no-session-persistence`・`/export`・`CLAUDE_CODE_CHILD_SESSION`・`CLAUDE_CODE_FORCE_SESSION_PERSISTENCE`・`claude --resume <session-id>`・`#transcript-saving-is-off-child-session-marker`・外れた `v2.1.169`〜`v2.1.178`・`Your work changes files that can run code or set rules elsewhere`・`Not in the commit:`・`git push origin <branch>`・外れた `.github/` の数は、英語版と一致しました。7 ページとも見出しの id の集合は英語版と日本語版で同じで、本サマリでリンクした節にはすべて日本語版を付けています。`errors` の「Transcript saving is off…」の id（`transcript-saving-is-off-child-session-marker`）は見出しに明示された id で、`ship-command-troubleshooting` の 2 つの id は HTML 上で `/` と曲がった引用符（’）を含むため、リンクではそれぞれ `%2F`・`%E2%80%99` と書いています。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-05.md](./archives/latest/2026-12-05.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-05.md](./archives/latest-detail/2026-12-05.md)

<!--
base_commit: 4005541d823847dd669939adc5e534dd5ceef571
head_commit: 76352f4f058f5fd28fc45af8890c0d98fbf9c79b
generated_at_full: 2026-12-07T15:05:00+09:00
-->
