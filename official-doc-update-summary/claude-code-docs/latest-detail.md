---
対象期間: 2026年12月10日 〜 2026年12月11日
作成日: 2026-12-11
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、1 ページだった Bash サンドボックスの説明が、概要・設定・リファレンス・トラブルシューティングの 4 ページに分かれ、組織で必須にするための管理者向けのページも加わりました。`/code-review` を過去のバグで試す `/eval-builder` のページもでき、changelog には v2.1.346（83 項目）が加わっています**。差分に現れたのは 79 ページ（changelog と新規の 5 ページを含む）で、50 行以上変わった既存のページは 4 つです。ほかの多くは、サンドボックスのページへのリンクの付け替えと、数行の言い換えです。

主要なものを以下に挙げます。

1. Bash サンドボックスの説明が 5 ページになった（`sandboxing` は概要だけになり、設定・リファレンス・トラブルシューティング・組織向けのページが新しくできた）
2. `/eval-builder` のページができた。`/code-review` が過去のバグを見つけられるかを確かめ、`REVIEW.md` を調整する（公開ベータ、v2.1.346 以降）
3. changelog に v2.1.346 が加わった（macOS の `sandbox.allowNewRepositories`、Linux のサンドボックスの `bwrap` と `socat` の選び方の breaking な変更、`claude mcp get` が秘密の値を隠すことなど）
4. Team と Enterprise の Owner が、メンバーの個人のクラウド環境をオフにできると載った
5. auto モードでの承認の説明が増えた（スキル・コマンド・サブエージェントのフックの `"allow"` は無視される、`Blocked by auto mode` のプロンプトから許可できるなど）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Bash サンドボックスの説明が 5 ページに分かれた**](#1-bash-サンドボックスの説明が-5-ページに分かれた):  
  `sandboxing` が「Bash sandboxing overview」になり、`sandbox-setup`・`sandbox-reference`・`sandbox-troubleshooting`・`sandbox-admin-config` の 4 ページが新しくできました。`llms.txt` にも「Bash sandboxing」のまとまりができています。概要のページは、Bash サンドボックスはセキュリティの境界ではない、とはっきり書いています
2. [**/eval-builder のページができた**](#2-eval-builder-のページができた):  
  過去のプルリクエストで `/code-review` を走らせ、後で直したバグを見つけられたかを点数にします。見逃したバグに合わせて `REVIEW.md` のルールを足し、効いたかを確かめます。Claude Approvals の自前の分類器も試せます（公開ベータ、v2.1.346 以降）
3. [**changelog に v2.1.346 が加わった**](#3-changelog-に-v21346-が加わった):  
  v2.1.346（2026年12月11日）の 83 項目です。macOS のサンドボックスでリポジトリーを clone できる `sandbox.allowNewRepositories`、Linux のサンドボックスがシステムの `bwrap` と `socat` を使う breaking な変更、`claude mcp get` が秘密の値を隠すことなどが並びます
4. [**組織が個人の環境をオフにできるようになった**](#4-組織が個人の環境をオフにできるようになった):  
  `cloud-environments` に h3「Turn off personal environments」ができました。Owner が共有の環境を既定にしてから **Allow members to create personal environments** をオフにすると、メンバーは組織の共有か self-hosted の環境でしかセッションを始められません
5. [**auto モードでの承認の説明が増えた**](#5-auto-モードでの承認の説明が増えた):  
  `permissions` に h3「Hook approvals in auto mode」ができ、スキル・コマンド・サブエージェントの中のフックの `"allow"` を auto モードが無視すると載りました（v2.1.345 以降）。`Blocked by auto mode` のプロンプトから許可する手順と、そのためのキー操作も加わっています
<!-- light:highlight-list:end -->

## 1. Bash サンドボックスの説明が 5 ページに分かれた

**1,236 行あった `sandboxing` のページが、75 行の「Bash sandboxing overview」になりました。** これまでの内容は書き直されて、次の 4 ページに分かれています。`llms.txt` では「Configure the sandboxed Bash tool」の行がなくなり、h5「Bash sandboxing」の下に概要と 3 ページが並び、管理の項目に `sandbox-admin-config` が加わりました。

| ページ | 扱うこと |
| :- | :- |
| `sandboxing`（Bash sandboxing overview） | サンドボックスとは何か、どのコマンドに当たるか、許可とどう組み合わさるか |
| `sandbox-setup`（Set up Bash sandboxing） | オンにする手順、2 つのサンドボックスのモード、フォルダー・ホスト・資格情報の許可の変え方 |
| `sandbox-reference`（Bash sandboxing reference） | 既定で届く範囲、既定で隠す資格情報、サンドボックスの外で走るもの、許可のモードごとの扱い |
| `sandbox-troubleshooting`（Troubleshoot Bash sandboxing） | エラーの文言から直し方を引く表と、その各節 |
| `sandbox-admin-config`（Require Bash sandboxing for your organization） | 管理設定でサンドボックスを必須にするポリシーと、開発者やリポジトリーが緩められる範囲 |

**概要のページの要点は次のとおりです。**

- **既定の範囲**: サンドボックスの中のコマンドが書けるのは、Claude Code を始めたフォルダーと、Claude Code が作る一時フォルダーです。許していないサイトやサーバーにつなぐ前には尋ねることができます。読むほうは、多くの資格情報を含むほとんどのファイルを読めます
- **境界ではない**: 警告として、Bash サンドボックスはセキュリティの境界ではない、と書かれました。悪意のあるリポジトリーなどで Claude が走らせるコマンドを選べる相手は、サンドボックスの外でコマンドを走らせ直させるなどして回り込めます。Claude Code そのものを閉じ込めるには、コンテナーか仮想マシンを使います
- **当たるツール**: Bash・PowerShell・Monitor の 3 つのツールのコマンドと、そこから始まるプログラムです。サブエージェントも同じサンドボックスを使います。Read・Edit・Write などの組み込みのツール、コマンドのフック、ローカルの MCP サーバーは外で走ります
- **許可との順番**: まず許可のルールとモードが走らせるかを決め、走っている間をサンドボックスが制限します。`touch ~/notes.txt` を承認しても、サンドボックスがオンなら Linux と WSL2 では `Read-only file system`、macOS では `Operation not permitted` で失敗する、という表があります

新しい 4 ページには、資格情報のマスク（`mask`）、ファイルシステムの分離を切る設定、IPv6 の書き方などの節はありません。これらのキーの説明は、`settings-reference` の各キーの説明に残っています（大幅更新の `settings-reference` を参照）。

- [Bash サンドボックス化の概要 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandboxing#how-sandboxing-relates-to-permissions-and-permission-modes)
- [Bash sandboxing overview - Claude Code Docs (English)](https://code.claude.com/docs/en/sandboxing#how-sandboxing-relates-to-permissions-and-permission-modes)
- [Bash サンドボックス化を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-setup#get-started)
- [Set up Bash sandboxing - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-setup#get-started)

## 2. /eval-builder のページができた

**`/eval-builder` は、リポジトリーの過去のバグのうち `/code-review` がどれを見逃すかを示し、見つけられるように `REVIEW.md` のルールを書く手助けをするコマンドです。** 公開ベータで、Claude Code v2.1.346 以降が要ります。changelog の v2.1.346 には、このコマンドにあたる項目は見当たりません。

初めて実行すると、Claude は次の順に進めます。

1. **過去のバグを探す**: 後で直したバグを持ち込んだプルリクエストを探し、テストセットとして保存します
2. **レビューを試す**: マージしたときの状態の各プルリクエストを `/code-review` がレビューし、どのバグを見つけたかを示します
3. **抜けを埋める**: 見逃したバグのために `REVIEW.md` にルールを足し、もう一度試して効いたかを確かめます

**使うための条件は次のとおりです。**

- Claude のサブスクリプションでのサインイン。API キーは使えないので、`ANTHROPIC_API_KEY` を設定しているなら外してから Claude Code を始めます
- テレメトリーがオンであること。`DISABLE_TELEMETRY` や `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` などで `/eval-builder` はオフになります
- バグの修正か revert を履歴に含む、Git のリポジトリーの完全なクローン
- コードレビューの評価では、Claude Opus 5 以外のセッションのモデル（Claude Opus 5.5 など）。ネイティブの Windows では Git Bash も要ります
- HIPAA を有効にした組織では、サブスクリプションでも使えません

`/eval-builder classifier <名前>` で、Claude Approvals の自前の分類器を試すこともできます。評価の進め方と点数の読み方は、新規追加の `eval-builder` の節にまとめました。

- [/eval-builder でコードレビューをテストして調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/eval-builder#requirements)
- [Test and tune code review with /eval-builder - Claude Code Docs (English)](https://code.claude.com/docs/en/eval-builder#requirements)

## 3. changelog に v2.1.346 が加わった

**changelog に v2.1.346（2026年12月11日）が加わりました。** Added 9・Changed 11・Improvements 5・Bug fixes 58 の 83 項目です。主なものは次のとおりです。

- **サンドボックス**: macOS で、サンドボックスの中のコマンドがプロジェクトの中にリポジトリーを clone するか作れるようにする `sandbox.allowNewRepositories` が加わりました。macOS と Linux では、Claude Code 自身のプログラムがサンドボックスの中から読み取り専用になります。プロジェクトが Claude Code か Agent SDK を入れるなら、`npm ci` やそのパッケージの更新はサンドボックスの外で行います
- **auto モード**: `PreToolUse` と `PermissionRequest` のフックが走らせるスクリプトへの Claude の編集も確かめるようになりました
- **スクリプトから使うとき**: `claude -p` のテキストか JSON の出力で、スキルかカスタムコマンドがプロンプトを組み立てられないと、終了コードが 1 になります。`claude mcp get` は、`Authorization` のトークンなど秘密のヘッダーと環境変数の値を `[REDACTED]` で隠します
- **OpenTelemetry**: スパンに `error.type`・要求の設定・ツールの名前が載り、失敗したターンの状態が error になります。これを数えるダッシュボードとアラートは確かめるよう書かれています
- **修正**: `/compact` などを Esc で止めた後に次のメッセージが無視される問題、`claude agents` でセッションを消すと別のセッションが使う worktree も消える問題、10 分を超える `timeout` のコマンドが `claude -p` などで早く止められる問題などが直りました

**「breaking」と書かれた変更は 1 つです。** Linux のサンドボックスが、`PATH` の先に別のものがあっても、システムの `bwrap` と `socat` を起動するようになりました。別のものを使うには、管理設定の `sandbox.bwrapPath` と `sandbox.socatPath` で指します。

本サマリの方針どおり changelog へのリンクは付けていません。項目の一覧は後述の軽微な更新にあります。

## 4. 組織が個人の環境をオフにできるようになった

**`cloud-environments` に h3「Turn off personal environments」ができました。** 個人の環境は、メンバー 1 人のものである Anthropic のホストの環境で、**Default** の環境もこれにあたります。メンバーのクラウドのセッションが届くドメインなどを絞るには、共有の環境に制限をかけたうえで個人の環境をオフにします。Team か Enterprise のプランと、Owner の役割が要ります。

1. **Organization settings > Cloud environments** で、メンバー向けの共有の環境を加えるか直します。ドメインを絞るなら **Limited** を選んで許すドメインを並べます。self-hosted の環境でも構いません
2. **Organization settings > Claude Code** の **Default environment** で、それを組織の既定にします。既定がないと個人の環境はオフにできません
3. **Organization settings > Cloud environments** で **Allow members to create personal environments** をオフにします。反映には数分かかることがあります

**オフにした後の動きは次のとおりです。**

- 新しいセッション、クラウドのスケジュールタスクの実行、プロジェクトのスレッドは、Owner のものも含めて個人の環境では始まりません
- 走っているセッションは idle になるまで続き、その後はコマンドもファイルも使えなくなります。先に全員に作業を push してもらうよう勧めています
- Code Review、Cowork、環境を選んでいないプロジェクトは、共有の環境ではなく Anthropic が管理する組み込みの環境で走ることがあります

メンバー向けには、h4「If your organization turned off personal environments」で、"Environments are managed by your organization" などが出たら共有か self-hosted の環境を選ぶ、と案内しています。`web-quickstart`・`claude-code-on-the-web`・`routines` の説明もこれに合わせて改められました。

- [クラウド環境を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/cloud-environments#turn-off-personal-environments)
- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#turn-off-personal-environments)
- [クラウド環境を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/cloud-environments#if-your-organization-turned-off-personal-environments)
- [Configure cloud environments - Claude Code Docs (English)](https://code.claude.com/docs/en/cloud-environments#if-your-organization-turned-off-personal-environments)

## 5. auto モードでの承認の説明が増えた

**1 つめは、`permissions` の h3「Hook approvals in auto mode」です。** auto モードでは、スキル・コマンド・サブエージェントの中の `PreToolUse` か `PermissionRequest` のフックが返す `"allow"` を、Claude Code が無視します。v2.1.345 以降の動きで、changelog では前回の v2.1.345 に載っていたものです。

- **変わらないこと**: こうしたフックも呼び出しを拒めます。`AskUserQuestion` と `ExitPlanMode` に `updatedInput` 付きの `"allow"` を返す使い方も効きます
- **信頼するフックで解くには**: フックを設定ファイルに移します。組織が自分のフックを塞いでいるなら、管理者に管理設定へ加えてもらいます
- **移したときの注意**: スキルなどが動いていなくても一致する呼び出しで走り、許した呼び出しは分類器を飛ばしうる、という警告があります

同じページには、auto モードでは `sandbox.autoAllowBashIfSandboxed` が承認しないので、`Bash` 全体への ask のルールがすべての Bash のコマンドに当たる、という説明も加わりました（v2.1.345 以降）。分類器に任せたいなら、ルールを外すか `Bash(git push *)` のように絞ります。

**2 つめは、`auto-mode-config` の「Review denials」です。** 意図した操作が止められて `Blocked by auto mode` のプロンプトが出たら、そこで許可すると Claude がやり直します。シェルのコマンドで **Always allow** を選ぶと、そのコマンドの許可のルールが加わることもあります。プロンプトが出ないか許可の選択肢がないときは、これまでどおり `/permissions` の **Recently blocked** タブを使います。`keybindings` には、このプロンプトで許可する `permissionPrompt:allowBlocked`（Ctrl+X Y）と、1 回だけ許す `permissionPrompt:allowBlockedOnce`（Ctrl+X O）が加わりました（どちらも v2.1.345 以降）。

`permission-modes` にも、ユーザー設定・管理設定・`--settings` で `sandbox.autoAllowBashIfSandboxed` をオンにしていれば、サンドボックスの中のファイルを読むコマンドについて auto モードが確認を飛ばし、分類器がレビューする、という説明が加わっています。

- [権限を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permissions#hook-approvals-in-auto-mode)
- [Configure permissions - Claude Code Docs (English)](https://code.claude.com/docs/en/permissions#hook-approvals-in-auto-mode)
- [auto モードを設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/auto-mode-config#review-denials)
- [Configure auto mode - Claude Code Docs (English)](https://code.claude.com/docs/en/auto-mode-config#review-denials)

## 新規追加されたページ

<!-- light:new-pages:start -->
- [**Bash サンドボックス化を設定する**](#1-sandbox-setup-にオンにする手順と許可の広げ方が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-setup#get-started) / [English](https://code.claude.com/docs/en/sandbox-setup#get-started)):  
  `sandbox-setup`（約 250 行）。2 つのサンドボックスのモードの選び方、`/sandbox` でオンにする手順、動いているかの確かめ方と、フォルダー・ホスト・資格情報の許可の変え方です
- [**Bash サンドボックス化リファレンス**](#2-sandbox-reference-に既定で届く範囲と承認の決まり方が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-reference#what-sandboxed-commands-can-reach) / [English](https://code.claude.com/docs/en/sandbox-reference#what-sandboxed-commands-can-reach)):  
  `sandbox-reference`（約 170 行）。既定で届く範囲と隠す資格情報、サンドボックスの外で走るもの、許可のモードごとの扱い、設定を書くファイルです
- [**Bash サンドボックス化のトラブルシューティング**](#3-sandbox-troubleshooting-にエラーごとの直し方が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-troubleshooting#find-your-error) / [English](https://code.claude.com/docs/en/sandbox-troubleshooting#find-your-error)):  
  `sandbox-troubleshooting`（約 330 行）。エラーの文言と直し方を結ぶ 27 行の表と、ネットワーク・プログラム・Git とファイル・起動・`/sandbox` のエラーの節です
- [**組織で Bash サンドボックス化を必須にする**](#4-sandbox-admin-config-に組織で必須にする手順が載った) ([日本語](https://code.claude.com/docs/ja/sandbox-admin-config#enforce-sandboxing-with-managed-settings) / [English](https://code.claude.com/docs/en/sandbox-admin-config#enforce-sandboxing-with-managed-settings)):  
  `sandbox-admin-config`（約 180 行）。コンピューターの準備、ポリシーの例と試し方、開発者とリポジトリーが緩められる設定の締め方です
- [**/eval-builder でコードレビューをテストして調整する**](#5-eval-builder-に評価の進め方と点数の読み方が載った) ([日本語](https://code.claude.com/docs/ja/eval-builder#read-eval-scores) / [English](https://code.claude.com/docs/en/eval-builder#read-eval-scores)):  
  `eval-builder`（約 140 行）。テストセットの作り方、評価の点数（Recall と Noise）の読み方、`REVIEW.md` の調整の手順、Approvals の分類器の試し方です
<!-- light:new-pages:end -->

## 1. sandbox-setup にオンにする手順と許可の広げ方が載った

**準備とオンにする手順はハイライト 1 の概要のとおりで、このページは実際の操作をまとめています。** macOS は何も入れずに使え、Linux と WSL2 では `bubblewrap` と `socat` を入れます。Windows では WSL2 の中で Claude Code を動かします。

- **2 つのサンドボックスのモード**: 「regular permissions」は許可のルールとモードのとおりに尋ねます（既定）。「auto-allow」はサンドボックスの中のほとんどの Bash のコマンドを尋ねずに承認します。ただし auto-allow は、v2.1.345 以降の auto モードではコマンドを承認しません。auto-allow では、書けるフォルダーの中のファイルを尋ねずに変えたり消したりできる、という警告があります
- **オンにする**: `/sandbox` の **Mode** タブでモードを選ぶと、プロジェクトの `.claude/settings.local.json` に保存されます。どのプロジェクトでも使うなら `~/.claude/settings.json` に `sandbox.enabled` を書きます。要るプログラムが足りないと **Dependencies** タブだけが出ます
- **動いているかの確かめ方**: Manual の許可のモードで、`touch ~/sandbox-probe` と `curl --noproxy '*' https://example.com` を Claude に走らせ、サンドボックスの外でのやり直しを断ります。前者が `Read-only file system` か `Operation not permitted`、後者が `Could not resolve host` で失敗すれば動いています

**届く範囲の変え方は次のとおりです。**

- **書けるフォルダー**: `sandbox.filesystem.allowWrite` に足します。`$PATH` のフォルダーやシェルの起動ファイルの近くは避けるよう注意があります。Linux と WSL2 では先にフォルダーを作ります
- **ホスト**: `sandbox.network.allowedDomains` に足します。`github.com` のような広いホストは避けます。許していないホストを確認なしに拒むには `sandbox.network.strictAllowlist` を使います
- **資格情報**: `sandbox.credentials` で、ファイル・フォルダー・環境変数ごとに `deny` を書きます
- **外で走らせる**: `sandbox.excludedCommands` に `docker compose *` のようなパターンを足します。外でのやり直しを止めるには **Overrides** タブの **Strict sandbox mode** を、サンドボックスが使えないときに起動を止めるには `sandbox.failIfUnavailable` を使います

- [Bash サンドボックス化を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-setup#sandbox-modes)
- [Set up Bash sandboxing - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-setup#sandbox-modes)
- [Bash サンドボックス化を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-setup#configure-sandboxing)
- [Set up Bash sandboxing - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-setup#configure-sandboxing)

## 2. sandbox-reference に既定で届く範囲と承認の決まり方が載った

**サンドボックスの中のコマンドが、何も変えないときにどこまで届くかを表にしています。** 書けるのは作業ディレクトリーと `$TMPDIR` の一時フォルダーなど、読めるのは `~/.npmrc` や `~/.kube/config` のような資格情報を含むほとんどのファイル、環境変数は `GITHUB_TOKEN` のような秘密も含めて Claude Code の環境のまま、ネットワークは許可リスト（最初は空）のホストです。

- **既定で隠す資格情報**（v2.1.341 以降）: `~/.ssh`（`known_hosts` などを除く）・`~/.aws`・`~/.config/gcloud`・`~/.azure`・`~/.okta`・`~/.vault-token`・Terraform・`~/.gnupg`・Claude Code のサインインのトークンです。npm・GitHub CLI・HTTPS の Git・Docker・Kubernetes の資格情報は、普段のコマンドが使うので読めるままです
- **サンドボックスの外で走るもの**: Read・Edit・WebFetch などのツール、computer use で操るアプリ、worktree などのために Claude Code が走らせる git、フック、ローカルの MCP サーバー、mod、ステータスラインのコマンドなどです。除外したコマンド、外でのやり直し、`!` で打ったコマンドもここに入ります
- **Git のデータ**: サンドボックスの中のコマンドは `.git` の一部に書けるので、そこに仕込まれたものを後で git が外で走らせる恐れがあります。auto モードと regular permissions を組み合わせるか、`.git` への書き込みを塞ぐよう勧めています

**許可のモードごとの扱いの表があります。** 許していないホストへの接続と、サンドボックスの外で走らせる要求を、Manual と `acceptEdits` では尋ね、`auto` では分類器が決め、`dontAsk` では拒み、`bypassPermissions` では尋ねずに通します。auto-allow でも尋ねる場合（ask のルールに当たるコマンド、重要なパスへの `rm`、Monitor と PowerShell のコマンド、`FOO=bar npm test` のように先に変数を置くコマンドなど）も並んでいます。

- [Bash サンドボックス化リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-reference#credentials-hidden-by-default)
- [Bash sandboxing reference - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-reference#credentials-hidden-by-default)
- [Bash サンドボックス化リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-reference#hosts-outside-your-allowed-domains)
- [Bash sandboxing reference - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-reference#hosts-outside-your-allowed-domains)

## 3. sandbox-troubleshooting にエラーごとの直し方が載った

**冒頭の「Find your error」に、出たエラーと直し方の節を結ぶ 27 行の表があります。** 失敗したコマンドのエラーは `Ctrl+O` の記録の画面で読めます。組織がサンドボックスを必須にしているなら、直した設定は `~/.claude/settings.json` に保存する、という注記もあります。

- **ネットワーク**: `CONNECT tunnel failed, response 403` ならホストを許可リストに足し、プロキシが返す理由（`host is on the deny list` など）ごとの対処を表で示します。SSH の Git、プロキシを使わない `ssh`・`dig`・データベースのクライアント、localhost のサーバー、`resolved to a loopback address` の節もあります
- **プログラム**: macOS での `gh`・`gcloud`・`terraform` の TLS の検証、隠した資格情報のせいで `aws`・`gcloud`・`az`・`vault` がサインインしていないと言う場合、GPG の署名、`docker`、Linux の Chromium と rootless Podman です
- **Git とファイル**: `Read-only file system`、ホームフォルダーがシンボリックリンクの場合、`unable to unlink old`、`could not lock config file .git/config`、`index.lock`、空の読み取り専用のファイル、`HEAD`・`objects`・`refs` の改名や削除です
- **起動と `/sandbox`**: Ubuntu の AppArmor の制限（bubblewrap 用のプロファイルの例つき）、`Can't mount proc on /newroot/proc`、`sandbox required but unavailable`、`Sandbox is required`、`Sandbox settings can't be changed here`、`Sandboxing needs WSL2` などです

- [Bash サンドボックス化のトラブルシューティング - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-troubleshooting#find-your-error)
- [Troubleshoot Bash sandboxing - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-troubleshooting#find-your-error)

## 4. sandbox-admin-config に組織で必須にする手順が載った

**管理設定でサンドボックスを必須にする手順を、準備・配布・締め方の順に並べています。** 例のポリシーでは、ネイティブの Windows と、`bubblewrap` か `socat` のない Linux・WSL2 で Claude Code が起動時に終わるので、先にコンピューターを準備するよう書かれています。

- **準備**: Linux と WSL2 には 2 つのパッケージを入れます。Windows では、開発者を WSL2 に移すか、ポリシーを macOS と Linux だけに配るかを選びます。サーバー管理の設定はネイティブの Windows にも届くので、WSL2 に移す側を選びます
- **例のポリシー**: `enabled` と `failIfUnavailable` を `true`、`allowUnsandboxedCommands` と `autoAllowBashIfSandboxed` を `false` にし、`allowManagedDomainsOnly` で許可リストを管理設定だけにし、`credentials` で資格情報を拒みます。緩める設定（`allowNewRepositories` などを含む）はすべて `false` です
- **試し方**: プラットフォームごとに 1 台で、`/status` の `Setting sources` に `Enterprise managed settings` が出ること、プロジェクトの外への書き込みが失敗することを確かめます
- **締め方**: 開発者が緩められる設定と、管理設定での締め方の表があります。`excludedCommands` や `filesystem.allowWrite` などは、開発者が足すことができます。リポジトリーの `.claude` の設定については、`allowManagedDomainsOnly` を `true` にするか `allowUnsandboxedCommands` を `false` にすると、無視される項目の表のとおりになります（v2.1.285 以降）
- **外で走るもの**: 組み込みのツール、フック、ローカルの MCP サーバーは、それぞれ許可のルール・`allowManagedHooksOnly`・managed MCP で締めます

- [組織で Bash サンドボックス化を必須にする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-admin-config#enforce-sandboxing-with-managed-settings)
- [Require Bash sandboxing for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-admin-config#enforce-sandboxing-with-managed-settings)
- [組織で Bash サンドボックス化を必須にする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandbox-admin-config#keep-developers-from-widening-the-policy)
- [Require Bash sandboxing for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/sandbox-admin-config#keep-developers-from-widening-the-policy)

## 5. eval-builder に評価の進め方と点数の読み方が載った

**コマンドの役割と使う条件はハイライト 2 のとおりです。** ここでは評価の進め方をまとめます。

1. **テストセットを作る**: インシデントの記録の場所を伝えるか、Git の履歴だけを使わせます。Claude がバグを持ち込んだプルリクエストを 3 つまでと、似た健全なものを探します。確かめたら `.claude/code-review/eval/` に保存させます。チームで共有するには、このフォルダーをコミットします
2. **評価を走らせる**: 既定では、`/code-review` が各プルリクエストを `high` の effort で 3 回レビューします。テストセットを作るのも評価も使用量に数えられ、走らせる前に Claude がレビューの数と費用の上限を示します
3. **点数を読む**: **Recall** は既知のバグをいくつ見つけたかで、そのプルリクエストのレビューの半分を超えて important と付けたら見つけたと数えます。**Noise** は健全なプルリクエストへのレビュー 1 回あたりのコメントの数です。点数は `/code-review` のもので、GitHub の Code Review のサービスとは違うことがあります
4. **テストセットを増やす**: ルールを試す前に、バグを持ち込んだものを少なくとも 20 と、同じ数の健全なものにします。20 に達すると、約 3 分の 1 を最後の確かめ用に取っておき、合計の点数だけを示します
5. **`REVIEW.md` を調整する**: 自動更新を止めてモデルとテストセットをそろえ、変える前に 2 回走らせてばらつきを見ます。ルールを足してまた走らせると、変化が偶然を超えるか（`more than chance`）と、残すかの勧めが出ます

**Approvals の分類器を試すには**、`/eval-builder classifier change_risk` のように分類器の名前を付けます。分類器の `outputs` が `criteria` か `ordinal` の型である必要があります。過去のプルリクエストごとに正しい答えを決め、合った数と外れたものが示されます。

`code-review-local` に h2「Measure reviews with `/eval-builder`」、`commands` に `/eval-builder` の行ができ、`code-review-customize`・`approvals-classifiers`・`feature-availability`・`env-vars` からも案内されています。

- [/eval-builder でコードレビューをテストして調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/eval-builder#read-eval-scores)
- [Test and tune code review with /eval-builder - Claude Code Docs (English)](https://code.claude.com/docs/en/eval-builder#read-eval-scores)
- [/eval-builder でコードレビューをテストして調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/eval-builder#test-a-claude-approvals-classifier)
- [Test and tune code review with /eval-builder - Claude Code Docs (English)](https://code.claude.com/docs/en/eval-builder#test-a-claude-approvals-classifier)

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Bash サンドボックス化の概要**](#1-sandboxing-が概要のページになった) ([日本語](https://code.claude.com/docs/ja/sandboxing#limitations) / [English](https://code.claude.com/docs/en/sandboxing#limitations)):  
  `sandboxing` の 1,239 行（追加 39・削除 1,200）。1,236 行のページが 75 行の概要になり、中身は新しい 4 ページに分かれました
- [**すべての設定**](#2-settings-reference-の-sandbox-のキーが書き直された) ([日本語](https://code.claude.com/docs/ja/settings-reference#sandbox-allownewrepositories) / [English](https://code.claude.com/docs/en/settings-reference#sandbox-allownewrepositories)):  
  `settings-reference` の 387 行（追加 227・削除 160）。`sandbox.allowNewRepositories` と `precomputeCompactionEnabled` が加わり、`sandbox` のキーの説明とリンク先が新しいページに合わせて書き直されました
- [**MCP を使用して Claude Code をツールに接続する**](#3-mcp-の-mcp-タスクと-mcp-スキルの対象が広がった) ([日本語](https://code.claude.com/docs/ja/mcp#mcp-tasks-in-vs-code-and-desktop) / [English](https://code.claude.com/docs/en/mcp#mcp-tasks-in-vs-code-and-desktop)):  
  `mcp` の 54 行（追加 26・削除 28）。デスクトップアプリの claude.ai のコネクターでも MCP タスクが使えるようになり、MCP スキルは API キーと Console のサインインでもオンになりました
- [**Hooks リファレンス**](#4-hooks-の細かな説明が改まった) ([日本語](https://code.claude.com/docs/ja/hooks#reference-scripts-by-path) / [English](https://code.claude.com/docs/en/hooks#reference-scripts-by-path)):  
  `hooks` の 54 行（追加 25・削除 29）。`${CLAUDE_PROJECT_DIR}` が指す場所、`AGENTS.md` での `InstructionsLoaded`、`initialUserMessage` が使われる場面などが改められました
<!-- light:updated-pages:end -->

## 1. sandboxing が概要のページになった

**ページの構成と新しい内容はハイライト 1 のとおりです。** 題名は「Configure the sandboxed Bash tool」から「Bash sandboxing overview」に変わり、h2 は「When to use Bash sandboxing」「Commands that Bash sandboxing covers」「How permissions and sandboxing work together」「Start using Bash sandboxing」の 4 つになりました。

見出しの id は、分かれる前の id を引き継いでいます。たとえば「When to use Bash sandboxing」は `#limitations`、「How permissions and sandboxing work together」は `#how-sandboxing-relates-to-permissions-and-permission-modes` です。新しい 4 ページも同じで、`sandbox-setup` の「Turn on Bash sandboxing」は `#get-started`、「Allow a website or server」は `#network-isolation` です。古いページの節へのリンクは、多くが新しいページの同じ id に付け替えられています。

ほかのページでも、サンドボックスの説明が言い換えられました。`admin-setup` と `permissions` には、サンドボックスはセキュリティの境界ではない、という文が入っています（軽微な更新の「その他」を参照）。

- [Bash サンドボックス化の概要 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/sandboxing#limitations)
- [Bash sandboxing overview - Claude Code Docs (English)](https://code.claude.com/docs/en/sandboxing#limitations)

## 2. settings-reference の sandbox のキーが書き直された

**新しいキーは 2 つです。**

- **`sandbox.allowNewRepositories`**: macOS で、作業ディレクトリーの 2 階層までの新しいフォルダー（`lib` や `vendor/lib`）に、サンドボックスの中のコマンドがリポジトリーを clone するか作れるようにします。`.build/lib` のようにドットで始まるパスは塞がれたままです。サンドボックスを弱める設定で、v2.1.346 以降が要ります。スコープはユーザーか管理設定です
- **`precomputeCompactionEnabled`**: コンテキストがいっぱいになる前に、圧縮の要約をバックグラウンドで書いておく機能をオフにするキーです。Pro・Max・Ultra・Team のプランの、対話のターミナル・バックグラウンドのセッション・デスクトップアプリのローカルと SSH と WSL のセッションで使え、機能フラグの取得が要ります。要約は使用量に数えられます。既定はオンで、v2.1.219 から v2.1.283 までは `false` が既定でした

**`sandbox` のキーの説明は、主に次の点が変わりました。**

- **`sandbox.autoAllowBashIfSandboxed`**: 「ほとんどの」コマンドを尋ねずに走らせる、という書き方になり、v2.1.345 以降は auto モードでコマンドを承認しない、と加わりました
- **`sandbox.allowUnsandboxedCommands`**: auto モードと `bypassPermissions` モードでも外でのやり直しを尋ねさせるには、`Bash(dangerouslyDisableSandbox:true)` の ask のルールを足す、と載りました
- **`sandbox.excludedCommands`**: 例が `docker *` から `docker compose *` になりました。フルパスや `make` のターゲットで呼ぶと `docker *` でもサンドボックスに残ること、`unshare` で始まるコマンドも残ること、Linux と WSL2 では `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` が `1` の間はリスト全体が無視されることが加わりました
- **`sandbox.filesystem`**: 既定で書ける場所に `/tmp/claude` と `~/.npm/_logs` が明記されました。`--setting-sources` や Agent SDK の `settingSources` で外した設定の項目はサンドボックスに当たらない、と加わっています
- **`sandbox.filesystem.disabled`**: オンにすると、シェルの起動ファイルや `~/.claude/settings.json` にも書けて自分で範囲を広げられる、という警告が付きました
- **`sandbox.credentials`**: `mask` は、glob・8 MiB を超えるファイル・UTF-8 でないファイルなどでは `deny` に落ちます。`injectHosts` は項目ごとに設定しないと本当の値がどの許可したホストにも送られうる、と書かれ、例に `tlsTerminate` と `allowedDomains` が加わりました
- **`sandbox.network.allowedDomains`**: `example.*` のように名前の中か終わりに置いた `*` は何にも一致しない、と加わりました。`claude doctor` が `Sandbox network domain entries have unreliable spellings` と出したら、示された直し方に従います
- **`sandbox.network.strictAllowlist`**: オンにすると、リポジトリーの許可リストの項目と、auto モードのコマンドごとの許可ドメインを無視する、と明記されました。`--settings` でも設定できます

ほかに、`syncClaudeAiPlugins` と `syncClaudeAiSkills` が効くのは「ターミナルのセッション」と書き改められ、各キーの「Requires v2.1.221 以降」のような古い版の注記が多く外れました。

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#sandbox-allownewrepositories)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#sandbox-allownewrepositories)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#precomputecompactionenabled)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#precomputecompactionenabled)

## 3. mcp の MCP タスクと MCP スキルの対象が広がった

**MCP タスクは、デスクトップアプリの claude.ai のコネクターでも使えるようになりました。** これまでは「ローカルのセッションでタスクを受け取らない」とされていました。Claude Desktop v18.57950.2 以降が要ります。コネクターのタスクが質問したら、出てくるカードで答えます。VS Code でフォームが開くのは v2.1.346 以降になり、**New Look** の設定の条件は外れました。

**クラウドでタスクが使える場所も変わりました。**

- **加わった**: メッセージの欄の **Cowork** で始めてクラウドで走るセッションと、Enterprise のプランの統合された Claude の新しいチャット
- **一部のアカウントだけ**: Free のプランの新しいチャット。これまでここにあった Enterprise と **Cowork** は外れました
- **タスクなしになる場合**: プロジェクトのスレッドが外れ、シークレットのチャットは Free・Team・Enterprise のものに絞られ、HIPAA か zero data retention を有効にした組織のチャットと Cowork のセッションが加わりました

**MCP スキルは、API キーと Console のサインインでもオンになりました。** これまでは「展開中で、今はオフ」でした。長期のトークンは、Pro・Max・Ultra・Team・Enterprise のプランのものでオンです。ただし、これらのサインインでも、組織が顧客管理の暗号化キーを使うか製品のフィードバックをオフにしていると使えません。VS Code の拡張機能でも使えるようになり、組織の **Skills** の設定は **Plugins and skills** という名前で書かれています。

ほかに、「Choose between plugin skills and MCP skills」の比較の表が箇条書きになり、自動の再接続の通知の文言の説明と、`alwaysLoad: true` が起動を待たせるという段落が外れました。

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#mcp-tasks-in-vs-code-and-desktop)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#mcp-tasks-in-vs-code-and-desktop)
- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#requirements-for-skills-from-mcp-servers)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#requirements-for-skills-from-mcp-servers)

## 4. hooks の細かな説明が改まった

**大きな節の追加はなく、数行ずつの書き直しが 20 か所ほどあります。** 主なものは次のとおりです。

- **`${CLAUDE_PROJECT_DIR}`**: 「セッションを始めたプロジェクトのルート」から「セッションを始めたディレクトリー」になり、`--worktree` で始めたならその worktree だと明記されました。v2.1.345 以降は、`/cd` の後、移った先の設定だけにあるコマンドのフックにはそのディレクトリーが渡ります
- **`InstructionsLoaded`**: v2.1.346 以降は、Claude が `AGENTS.md` を直接読んだときにも走ります。これまでは「直接読んだときは走らない」でした
- **`initialUserMessage`**: `-p` のほか、Agent SDK・VS Code の拡張機能・クラウドのセッションでも最初のメッセージとして使われる、と書き改められました
- **`model` の項目**: 「`SessionStart` のフックだけが受け取れる」から「`SessionStart` のフックも受け取れる」になりました（changelog の v2.1.345 で、ツール・許可・Stop のフックの入力に `model` が加わっています）
- **auto モード**: `PreToolUse` と `PermissionRequest` の判断の説明から、スキル・コマンド・サブエージェントのフックについて `permissions` の「Hook approvals in auto mode」へ案内しています
- **そのほか**: `/hooks` は「ターミナルのセッションで」開く、`MessageDisplay` が表示を待つのは「ターミナルで」、`async` のフックの返答はセッションが idle なら次の操作まで待つ、などの言い換えがあります。出力の 10,000 文字の上限を上げる設定はない、という文などが外れました

- [Hooks リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#reference-scripts-by-path)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#reference-scripts-by-path)
- [Hooks リファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#instructionsloaded)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#instructionsloaded)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `5658fc9` の 1 回です。内容が変わったのは **79 ページ**（changelog と新規の 5 ページを含む）です。以下は、新規の 5 ページと大幅更新の 4 ページを除くページの変更と、changelog に加わった **v2.1.346（2026年12月11日、83 項目。Added 9・Changed 11・Improvements 5・Bug fixes 58）** です。単一のリリースなので、changelog の各項目への版の併記は省いています。新着情報（whats-new）のページはありません。

**新機能**

- Bash サンドボックスの新しい 4 ページ（詳細はハイライト 1 参照）
- `/eval-builder` のページ（詳細はハイライト 2 参照）
- 個人の環境のオフ（`cloud-environments`・`web-quickstart`・`claude-code-on-the-web`・`routines`。詳細はハイライト 4 参照）
- auto モードの承認とキー操作（`permissions`・`auto-mode-config`・`keybindings`・`permission-modes`・`hooks-guide`。詳細はハイライト 5 参照）
- **Apple TV と Apple Vision Pro のシミュレーターで試せると載った**（`desktop-ios-simulator` の h2「Test a tvOS or visionOS app」）。Claude Desktop v18.35363.0 以降と、tvOS か visionOS のシミュレーターのランタイムが要ります。Apple TV はリモコンのボタンかキーボードで、Apple Vision Pro はクリックとドラッグ、**Look** と **Move** のパッドで操ります — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#test-a-tvos-or-visionos-app) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#test-a-tvos-or-visionos-app)
- **LLM ゲートウェイのセッションでも dynamic workflows をオフに保つ方法が載った**（`llm-gateway` の h2「Keep dynamic workflows off in gateway sessions」・`workflows`）。管理画面でオフにしても、`ANTHROPIC_BASE_URL` がゲートウェイを指すセッションでは走れます。管理設定の `disableWorkflows` を `true` にするか、`allowedProviders` を `["anthropic"]` にしてゲートウェイを塞ぎます — [日本語](https://code.claude.com/docs/ja/llm-gateway#keep-dynamic-workflows-off-in-gateway-sessions) / [English](https://code.claude.com/docs/en/llm-gateway#keep-dynamic-workflows-off-in-gateway-sessions)
- **ゲートウェイへの要求の `metadata.user_id` に `cc_entrypoint` が付くと載った**（`llm-gateway-protocol`）。値は `cli` や `sdk-ts` のようなクライアントの名前です。上流へ渡すには `metadata.user_id` をそのまま転送します（v2.1.346 以降） — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#cc_entrypoint-in-metadata-user_id) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#cc_entrypoint-in-metadata-user_id)
- **Agent SDK の TypeScript に `settingsDelivery` と `allowRead` が載った**（`agent-sdk/typescript`）。`settingsDelivery` は、インラインの `settings` と `sandbox` をコマンドラインの引数で渡すか（`'argv'`）、標準入力で送るか（`'initialize'`）を選びます（Agent SDK v0.3.345 以降）。サンドボックスのファイルシステムの設定には `allowRead` が加わりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#options) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#options)
- **セッションの保存先の適合テストを、TypeScript でも import して走らせられると載った**（`agent-sdk/session-storage`）。`@anthropic-ai/claude-agent-sdk/testing` の `runSessionStoreConformance` を使います（Agent SDK v0.3.345 以降）。これまでは例のフォルダーから `conformance.ts` を写していました
- **`claude -p` で別のアカウントのセッションを続ける `--allow-account-switch` が CLI の一覧に載った**（`cli-reference`）。`This session was started with` で止まったときに使います（v2.1.341 以降） — [日本語](https://code.claude.com/docs/ja/cli-reference#cli-flags) / [English](https://code.claude.com/docs/en/cli-reference#cli-flags)
- **`/changelog` がコマンドの一覧に載った**（`commands`）。版ごとのリリースノートを見て検索できます（v2.1.345 以降、別名 `/release-notes`）。`/release-notes` の行は外れました — [日本語](https://code.claude.com/docs/ja/commands#all-commands) / [English](https://code.claude.com/docs/en/commands#all-commands)
- **self-hosted の runner のメトリクスと属性が加わった**（`self-hosted-environments-reference`・`monitoring-usage`）。セッションの初期化の段階ごとの時間、`checkout` フックの時間、判断せずに失敗した `PreToolUse` フックの数の 3 つと、セッションを始めた場所を示す `client.platform` の属性です（いずれも v2.1.345 以降） — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-reference#prometheus-metrics) / [English](https://code.claude.com/docs/en/self-hosted-environments-reference#prometheus-metrics)
- **npm 12 でのインストールの直し方が載った**（`troubleshoot-install` の h3「Fix an npm 12 install」）。npm 12 以降は既定でインストールスクリプトを飛ばすので、`--allow-scripts=@anthropic-ai/claude-code` を付けて入れ直すか、`install.cjs` を自分で走らせます — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#fix-an-npm-12-install) / [English](https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install)
- Added: macOS の `sandbox.allowNewRepositories`。オンにすると、サンドボックスの中のコマンドがプロジェクトの中に git のリポジトリーを clone するか作れます（詳細は大幅更新の `settings-reference` 参照）
- Added: `claude plugin uninstall` と `/plugin` の警告。プラグインの保存したオプションかシークレットが消えていないかもしれないとき、次にすることと一緒に出ます
- Added: `OTEL_LOG_SYSTEM_PROMPTS`。ターミナルと SDK のセッションで、独自のシステムプロンプトと追記したシステムプロンプトを OpenTelemetry のトレースのスパンに載せます。既定はオフで、changelog 以外のページにはまだ載っていません
- Added: OpenTelemetry のスパンに `error.type`・要求の設定・ツールの名前。失敗したターンの状態が error になるので、それを数えるダッシュボードとアラートを確かめます
- Added: LLM ゲートウェイ経由の要求の `metadata.user_id` に、使っている Claude Code のアプリの名前 `cc_entrypoint`。`CLAUDE_CODE_ATTRIBUTION_HEADER=0` で外れます
- Self-hosted runner: Added: 環境のシークレットが切れる 30 日前から毎日出るログの警告と、期限の時刻のメトリクス
- Self-hosted runner: Added: セッションが runner を待った時間を示す `claude_code_self_hosted_runner_session_queue_wait_seconds` を、各 runner の `/metrics` に
- Self-hosted runner: Added: git に認証情報がなくセッションを始められないとき、することを示すログの行
- [VSCode] Added: サインインのページなど、リンクを開くよう求める MCP サーバーと、パネルの古い見た目でのそのフォームへの対応

**機能改善**

- **権限の説明が整理された**（`permissions`）。読み取り専用のコマンドは作業ディレクトリーの中のパスなら尋ねずに走り、外のパスではほとんど尋ねる、と分けて書かれました。`cd` で別のリポジトリーに入った後の `git status` なども尋ねることがあります（v2.1.325 以降）。`Read(.env)` のようなルールの基準には、始めたディレクトリーと追加のディレクトリーも入ります（v2.1.325 以降）。PowerShell のルールも Bash と同じくセキュリティの境界ではない、と加わりました — [日本語](https://code.claude.com/docs/ja/permissions#read-only-commands) / [English](https://code.claude.com/docs/en/permissions#read-only-commands)
- **`/cd` で移ったときの追加のディレクトリーの扱いが書き改められた**（`permissions`）。前のディレクトリーの追加のディレクトリーを新しいディレクトリーのものに置き換え、`--add-dir` か `/add-dir` でこのセッションに足したものは残します — [日本語](https://code.claude.com/docs/ja/permissions#move-the-session-to-another-directory) / [English](https://code.claude.com/docs/en/permissions#move-the-session-to-another-directory)
- **worktree の分離の確認が緩んだ**（`worktrees`・`sub-agents`・`errors`）。これまでは、git がどこで走るかをコマンドの文から確かめられないと拒んでいました。今は、文から本体の checkout を指すと分かる場合に拒みます。スクリプトの中や実行時にパスを組み立てる場合は届きうる、と明記されました。`errors` は、メッセージに `verify` などが含まれるなら v2.1.345 以降に更新するよう案内しています — [日本語](https://code.claude.com/docs/ja/worktrees#how-claude-code-enforces-isolation) / [English](https://code.claude.com/docs/en/worktrees#how-claude-code-enforces-isolation)
- **`CLAUDE.md` が大きすぎるときの警告の目安が載った**（`memory`）。ターミナルでは、起動時に読み込む 1 ファイルが大きすぎると起動時と `/status` に警告が出ます。200K のコンテキストウィンドウなら 1 ファイル 40,000 文字からです。`AGENTS.md` を直接読んだときも `InstructionsLoaded` フックが走るように書き改められ、Cowork のセッションでの読み込みの注記は外れました — [日本語](https://code.claude.com/docs/ja/memory#my-claude-md-is-too-large) / [English](https://code.claude.com/docs/en/memory#my-claude-md-is-too-large)
- **ノートブックの一部を読めるようになった**（`tools-reference`）。大きすぎて一度に読めない Jupyter のノートブックは、v2.1.346 以降、`offset` と `limit` でセルの範囲を読めます。前景のコマンドがバックグラウンドへ移るとき、`timeout` の残りが長ければ最大 2 時間まで使う、とも加わりました — [日本語](https://code.claude.com/docs/ja/tools-reference#read-tool-behavior) / [English](https://code.claude.com/docs/en/tools-reference#read-tool-behavior)
- **アーティファクトのファイルを保存できる人が明記された**（`artifacts`）。Team か Enterprise の組織の人に保存させるには、共有のダイアログで **Viewer** より上の役割（**Commenter** など）を与えます。公開のリンクだけで見る組織の外の人は保存できません — [日本語](https://code.claude.com/docs/ja/artifacts#offer-a-file-download) / [English](https://code.claude.com/docs/en/artifacts#offer-a-file-download)
- **claude.ai のスキルの同期の止め方が節になった**（`skills` の h4「Turn off skill sync」）。マシンのターミナルのセッションでの取得を止めるには、ユーザー設定で `syncClaudeAiSkills` を `false` にします。全員で止めるには、組織が claude.ai の **Plugins and skills** の設定をオフにします。`anthropic-skills` の名前の予約の説明も短くまとまりました — [日本語](https://code.claude.com/docs/ja/skills#turn-off-skill-sync) / [English](https://code.claude.com/docs/en/skills#turn-off-skill-sync)
- **同期したプラグインの設定がターミナルのセッションに限られると書かれた**（`plugins/loading`・`plugins/org`・`plugins/security`・`plugins/mods/admin`・`admin-setup`）。claude.ai の組織の設定の名前も **Skills** から **Plugins and skills** になっています — [日本語](https://code.claude.com/docs/ja/plugins/org#lock-every-source-out) / [English](https://code.claude.com/docs/en/plugins/org#lock-every-source-out)
- **`claude --cloud` がローカルのリポジトリーを送るには機能フラグの取得が要ると載った**（`claude-code-on-the-web`・`env-vars`）。`CCR_FORCE_BUNDLE` も同じです。`--remote` という古い書き方の説明と、`--remote-control` との違いの注記は外れました — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#send-local-repositories-without-github) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#send-local-repositories-without-github)
- **環境変数の説明が手直しされた**（`env-vars`）。`MCP_CONNECTION_NONBLOCKING=0` と `MCP_CONNECT_TIMEOUT_MS` は非対話のセッションの話として書き直され、`CLAUDE_CODE_DISABLE_SHELL_HEAD_START` は Windows の PowerShell の早い起動もオフにします。`CLAUDE_CODE_USE_POWERSHELL_TOOL` の説明も整理されました。機能フラグを取得しないセッションには、VS Code のテレメトリーの設定がオフのときに VS Code の拡張機能が始めるセッションが加わり、取得しないと使えないものには `/eval-builder` と `claude --cloud` のアップロードが加わりました — [日本語](https://code.claude.com/docs/ja/env-vars#features-that-need-feature-flag-fetching) / [English](https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching)
- **GitHub Enterprise Server の許可リストの説明が改められた**（`network-config` の h4「Allow access to GitHub Enterprise Server」・`github-enterprise-server`）。self-hosted の環境で走らせても、Code Review とリポジトリーの選択などは Anthropic の側からつなぐので、Anthropic の送信元の IP アドレスを許したままにします。Anthropic の git プロキシについての記述は外れました — [日本語](https://code.claude.com/docs/ja/network-config#allow-access-to-github-enterprise-server) / [English](https://code.claude.com/docs/en/network-config#allow-access-to-github-enterprise-server)
- **`context-window` の `Referenced file` の説明が短くなった**（`context-window`）。圧縮の後にこのラベルとファイルの名前が出たら、Claude はそのファイルのパスだけを持っている、という 1 文になりました — [日本語](https://code.claude.com/docs/ja/context-window#what-survives-compaction) / [English](https://code.claude.com/docs/en/context-window#what-survives-compaction)
- **例の許可のルールが `git diff` から別のコマンドに替わった**（`headless`・`agent-sdk/modifying-system-prompts`・`agent-sdk/agent-loop`・`cli-reference`・`settings-example`・`settings-reference`）。`git diff --staged` は読み取り専用のコマンドなので許可のルールが要らない、という説明とともに、`Bash(git commit *)` や `Bash(npm test)` の例になりました — [日本語](https://code.claude.com/docs/ja/headless#create-a-commit) / [English](https://code.claude.com/docs/en/headless#create-a-commit)
- **npm でのインストールに要る Node.js が 18 以降になった**（`setup`）。これまでは 22 以降でした — [日本語](https://code.claude.com/docs/ja/setup#install-with-npm) / [English](https://code.claude.com/docs/en/setup#install-with-npm)
- **VS Code で `ANTHROPIC_API_KEY` を使う手順が具体的になった**（`vs-code-troubleshooting`）。単体の CLI を入れ、そのシェルで `claude` を実行してキーを承認し、そのシェルから `code .` で VS Code を始めます。音声入力のエラーで探す行は `WebSocket error` になりました
- Changed: auto モードが、`PreToolUse` と `PermissionRequest` のフックが走らせるスクリプトへの Claude の編集も確かめるように
- Changed: `claude -p` のテキストか JSON の出力で、スキルかカスタムコマンドがプロンプトを組み立てられないとき（シェルのコマンドが失敗したときなど）の終了コード。0 でなく 1 になります
- Changed: `claude mcp get` が `Authorization` のトークンなど秘密のヘッダーと環境変数の値を隠すように。読み取るスクリプトは `[REDACTED]` を受け取ります
- Changed: 50,000 文字を超えるバックグラウンドの MCP ツールの結果。コンテキストを減らすためファイルに保存されます。ツールは `anthropic/maxResultSizeChars` で上げられます
- Changed: macOS と Linux のサンドボックスが、Claude Code 自身のプログラムを読み取り専用にするように。プロジェクトが Claude Code か Agent SDK を入れるなら、`npm ci` かそのパッケージの更新はサンドボックスの外で行います
- Changed: `OTEL_LOG_TOOL_DETAILS` が、モデルに示したツールの名前もトレースのスパンに載せるように
- Changed: `claude plugin validate` が、プラグインの `bin/` フォルダーのファイルを警告でなく注記として報告するように。`--strict` で失敗しなくなります
- Changed: `ANTHROPIC_BEDROCK_BASE_URL` がホストを指す AWS GovCloud の Bedrock で、長いファイルの書き込みを書きながら見せるように。`CLAUDE_CODE_ENABLE_FINE_GRAINED_TOOL_STREAMING=0` でオフになります
- Linux: Changed: （breaking）サンドボックスが、`PATH` の先に別のものがあってもシステムの `bwrap` と `socat` を起動するように。別のものは管理設定の `sandbox.bwrapPath` と `sandbox.socatPath` で選びます
- [VSCode] Changed: ウィンドウの再読み込みで中断したターン。Manual でなく、送ったときのモードで続きます
- [VSCode] Changed: 使用量のバー。claude.ai と同じ割合で警告します
- Improved: npm 12 でのインストール。npm が Claude Code のインストールスクリプトを飛ばしたとき、エラーが直すコマンドを示し、`claude` は終了コード 126 で終わります
- Improved: クラウドのセッション。ネットワークの設定がサイトを塞いだとき、Claude が同じ内容の許された公式の情報源を使うか、サイトを許すよう頼めます
- macOS: Improved: ホームフォルダーの検索。「ほかのアプリのデータへのアクセス」の確認が出にくくなり、組み込みの `rg` が `~/Library/Containers` と `~/Library/Group Containers` を飛ばします
- Windows: Improved: Bedrock・Vertex・Foundry とテレメトリーがオフのときの PowerShell のコマンドの始まり。早くなり、`CLAUDE_CODE_DISABLE_SHELL_HEAD_START=1` でオフにできます
- [VSCode] Improved: git の起動が遅いときにチャットを開く速さ

**バグ修正**

- `/compact` か `!` のコマンドで Esc を押した後、またはコマンドへ `/rewind` した後、次のメッセージを Claude がよく無視する問題を修正
- `/rewind` の "Summarize from here" で、前の要約より前のメッセージを選ぶと会話の一部が失われる問題を修正
- 大きな `CLAUDE.md` が変わった後に長い会話が "Prompt is too long" で失敗する問題と、モデルが出力の上限に達すると要約の終わりが切れる問題を修正
- `claude agents` でバックグラウンドのセッションを消すと、別のセッションが使う worktree も未コミットの変更ごと消える問題を修正
- クラウドと self-hosted のセッションで Stop の後に古いメッセージがまた走ることがある問題と、自分でペースを決める `/loop` を Stop が終わらせない問題を修正
- サブエージェントが Monitor を始めた後に結果なしで早く終わる問題と、再開したときにタスクを失うことがある問題を修正
- `claude -p`・Agent SDK・クラウドのセッションで、`timeout` が 10 分を超えるコマンドが早く止められる問題を修正
- Claude が書いたファイルの一部の行だけに触れると、そのファイルへの自分の編集を Claude が元に戻すことがある問題を修正
- ターミナルで Yes と答えると VS Code の差分で加えた変更が捨てられる問題と、承認を待つ編集が別のエージェントが終わると拒まれる問題を修正
- 英語以外の文字・記号・空白を含む一部の名前で、`@` の一覧が違うファイルを付けるか何も付けない問題を修正
- Windows（CRLF）の改行のファイルで、Grep が行末の一致を見逃す問題を修正
- 一度に読むには大きすぎる Jupyter のノートブックの一部を、Claude が読めない問題を修正
- `/` のメニューで `/login` などの組み込みのコマンドを選ぶと、同じ名前のスキルが走る問題を修正
- 新しいメッセージが `UserPromptSubmit` フックを中断すると、`/plan` や `/goal` などの組み込みのコマンドが 2 回走る問題を修正
- `/cd` でフォルダーに移った後にその `AGENTS.md` を Claude が受け取らない問題と、サブフォルダーのファイルを読んだときにその `AGENTS.md` で `InstructionsLoaded` フックが走らない問題を修正
- `context: fork` のスキルが、エージェントが `maxTurns` に達したときや、エージェントが読み込まれず `general-purpose` が走ったときに、成功とだけ報告する問題を修正
- 塞がれた IP アドレスなど別の理由で API が要求を拒んだとき、`/login` を実行するよう Claude Code が案内する問題を修正
- モデルに独自の名前を付けるゲートウェイの後ろで会話を再開すると、前の思考とプロンプトのキャッシュが失われる問題を修正
- MCP サーバーが `tools.listChanged` を宣言していないと、再接続するまでツールの変更が Claude に見えない問題を修正
- `CLAUDE_CODE_EFFORT_LEVEL` が `auto` か `unset` のとき、または effort が数値のときに、組織の effort の上限の `low` か `medium` が当たらない問題を修正
- 圧縮した会話で Ultracode をオフにした後も、Claude がワークフローを始める問題を修正
- シャロークローンのブランチの `/code-review` が、そのブランチが加えていない変更を報告する問題を修正
- ターミナルの `claude plugin eval` が、claude.ai のサインインでなく、断った `ANTHROPIC_API_KEY` を使う問題を修正
- ゲートウェイモードの外で `ANTHROPIC_AUTH_TOKEN` が Claude apps gateway のトークンを持つとき、起動時に課金される要求が 1 回多く出る問題を修正。そのセッションの費用の警告は最初の応答を待ちます
- 最初のメッセージの前に `/desktop` を実行すると失敗する問題を修正
- `/btw` の脇の質問を `f` で fork すると、質問がもう一度される問題を修正
- スキル・エージェント・コマンドと `--plugin-dir` のフォルダーで、読むだけの `cp` と `sed` がファイルの編集の許可を求める問題を修正
- `claude agents` が再開したバックグラウンドのセッションを 2 回並べる問題と、古いセッションのエラーが再起動する `claude respawn` を示さない問題を修正
- 記録のフォルダーを読めないのに `claude purge` が成功と報告する問題を修正。フォルダーを並べて終了コード 1 で終わります
- フルスクリーンモードで、選びながら端を越えてスクロールかドラッグしたとき、またはウィンドウを低くしたとき、コピーしたテキストの行が欠けるか重なる問題を修正
- MCP サーバーのフォームが待っている間に、打っているカーソルがプロンプトから飛び出す問題を修正
- mod の浮いた箱が警告とキューのメッセージを覆う問題と、VS Code のターミナルのフルスクリーンで mod がクリックできる要素を出している間、クリックが違う行に当たる問題を修正
- Claude Code がモデルの ID を認識しないとき、Vertex AI の Web 検索が 400 エラーで失敗する問題を修正
- エンドポイントが `eager_input_streaming` のフィールドを拒むとき、Bedrock でツールのある要求が失敗する問題を修正
- `bitbucket.org` と `ssh.bitbucket.org` の片方だけを信頼するコンピューターで、Bitbucket のプラグインのマーケットプレイスが SSH で失敗する問題を修正
- Anthropic の Web のアドレスをプラグインのマーケットプレイスとして加えたときのエラーを修正。代わりに加える公式のマーケットプレイスを示します（anthropics/claude-code#64795）
- `~/.ssh` かその中のファイルがシンボリックリンクのとき、または `allowRead` に `~` もあるとき、鍵に `allowRead` があってもサンドボックスの中の SSH の Git が失敗する問題を修正
- macOS: キーチェーンが遅いと起動時に "Not logged in" になり、リモートの MCP サーバーがサインインし直しを求める問題と、パスワードを入れた後にキーチェーンがまたロックされる問題を修正
- macOS: サンドボックスが許す `hw.ncpu` などの値でも `sysctl` が失敗する問題を修正。許さない値は、エラーなしに出力から外れます
- Linux: サンドボックスの中のコマンドが、隠れた `~/.ssh`・`~/.aws`・`~/.okta` に書いた内容を知らせなしに失う問題を修正。ほとんどの書き込みはエラーで失敗するようになりました
- Remote Control: Claude のアプリが同じ会話を開き直すと、ターミナルで打ったメッセージが失われる問題を修正
- Remote Control: 保存したサインインが切れた後、ターミナルと `claude -p` のセッションで、通知のたびに失敗するターンが始まる問題を修正
- Windows: Windows PowerShell 5.1 で Claude が別のプログラムへパイプするスクリプトが最初のコマンドを失う問題と、古い Windows Terminal のフルスクリーンでのマウスのホバーの問題を修正
- Windows: ターミナルで加えた MCP サーバーが同じフォルダーの VS Code で見えない問題（逆も）を修正
- Self-hosted runner: 残しておいたディスクで再開したセッションが、チームの人の作業を元に戻す問題のほとんどを修正。ブランチが加えたファイルが違うか git のフィルターを使うなら、元のブランチから始め直します
- Self-hosted runner: ユーザー設定がバックグラウンド、プロジェクトの設定がフォアグラウンドで並べたセットアップか Stop のフックが、同時に 2 回走る問題を修正
- [VSCode] 開いているファイルに同時に打ち込むと、Claude の編集が抜けるか次の保存で失われる問題を修正
- [VSCode] VS Code が拡張機能を再起動すると、Claude のタブの送っていないテキストが失われる問題を修正
- [VSCode] プロンプトが `<task>` などのタグで始まり題名が作られなかったチャットが、セッションの一覧から消え、再読み込みの後に空になる問題を修正
- [VSCode] 折りたたんだパーミッションのプロンプトの矢印をダブルクリックすると、答えの 1 つが押される問題を修正
- [VSCode] `/review` か `/new` と打つと、同じ名前の自分のコマンドでなく組み込みのコマンドが走る問題を修正
- [VSCode] Claude の作業中に送ったメッセージで fork したセッションで、Rewind code が元のセッションだけが編集したファイルを消すか戻す問題を修正
- [VSCode] 同じリポジトリーの 2 つのウィンドウでグループを変えると、セッションのグループが消える問題を修正
- [VSCode] 署名の確認がオンの Cursor で、拡張機能が改変されたものとして塞がれる問題を修正
- [VSCode] ファイルを閉じた後も、選んだ行が Claude Code のターミナルの次のメッセージに付いたままになる問題を修正（anthropics/claude-code#58886）
- [VSCode] `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` を設定している間に音声入力がオフになる問題と、ヒンディー語・ベンガル語・タミル語などのキーボードでショートカットが効かない問題を修正
- [VSCode] セッションの検索が、メッセージの中の 2 文字の中国語・日本語・韓国語の語を見つけない問題を修正
- [VSCode] Claude の返答の `__init__.py` のようなファイルのリンクから下線が消える問題を修正

**その他**

- **サンドボックスのページへのリンクの付け替え**: `errors` の早見表、`agent-sdk/claude-code-features`・`agent-sdk/python`・`claude-apps-gateway`・`code-mode`・`ship-command` などで、`sandboxing` の節へのリンクが新しい 4 ページへ向けられました（この 5 ページはリンク先だけの変更です）
- **サンドボックスの説明の言い換え**: `admin-setup` と `permissions` には、サンドボックスはセキュリティの境界ではない、という文が入りました。`debug-your-config` は、Bash と PowerShell の許可のルールは書き方を変えたコマンドを見逃しうるのでセキュリティの境界ではない、という説明になっています。ほかに `best-practices`・`glossary`・`agent-sdk/permissions`・`agent-sdk/typescript`・`sandbox-environments`・`interactive-mode`（`!` で打ったコマンドはほとんどのセッションでサンドボックスの外で走る）で言い回しが変わり、`security` の「Command injection detection」は「Prompts for commands Claude Code can't analyze」になっています
- **エラーの早見表の追加**: `errors` に self-hosted の環境のブランチやリポジトリーの準備のエラー、VS Code の `Voice dictation is turned off by your organization` の行が加わりました。`pr-steward-troubleshooting` には、モデルへの要求が何度も断られて PR Steward が見るのをやめたときのコメントの行があります
- **Remote Control の手直し**: `remote-control` で、`/rc` の表示の見つけ方（フルスクリーンでは会話の先頭）、`--spawn=session` などで始めたサーバーは落ちると終わること、`CLAUDE_CODE_OAUTH_TOKEN` を外してからサインインし直す手順などが改められました
- **そのほかの言い換えと小さな追記**: `agent-view`（worktree を別のセッションと共有していると `worktree kept because session <id> also uses it` と出る）、`server-managed-settings`（承認の要るキーに `sandbox.allowNewRepositories`）、`plugins/components`・`plugins/manifest-reference`（`sensitive` の値は Claude Code の資格情報のストアに）、`code-review-local` と `commands`（`/code-review` の説明からクリーンアップの言及が外れた）、`advisor`・`claude-platform-on-aws`（支払いの言い方）、`desktop`、`desktop-ios-simulator`（iPhone と iPad での操作と明記）、`sandbox-environments`（Docker Sandboxes の説明が短くなった）、`plugins/troubleshooting`、`terminal-config` の数行の変更です
- **ページの重複の解消と並べ替え**: `llms-full.txt` に 2 回ずつ載っていた `plugins/install` と `terminal-config` の写しが 1 つずつ外れ、`advisor`・`code-mode`・`fast-mode`・`output-styles` を含む 6 ページの位置が並べ替えられました。並べ替えによる内容の変化はありません（`advisor`・`code-mode`・`terminal-config` の数行の変更は上に挙げたとおりです）。`permissions`・`cloud-environments`・`model-config` は 2 回ずつ載ったままです
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月11日 02:42:28 UTC から 2026年12月11日 23:32:05 UTC に替わり、7,172 行から 7,221 行になりました。「Permissions and sandboxing > Bash sandboxing」のまとまりができ、新規の 5 ページの見出しが加わっています。`llms.txt` は 446 行・URL 223 から 454 行・URL 228 になり、各言語の索引の「223 pages」も「228 pages」になりました。`llms-full.txt` の `Source:` の行は 228 から 231（一意なページは 223 から 228）、総行数は 141,440 行から 140,884 行です。コードフェンスの外の h2〜h6 の見出しは 6,574 から 6,556 になりました（追加 109・削除 127）。削除のうち 74 が `sandboxing`、53 が外れた重複の写し（`plugins/install` 29・`terminal-config` 24）です。

**行数の数え方について**: 大幅更新のページの行数は、`llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。`llms-full.txt` 全体の `git diff` の数（追加 2,728・削除 3,284）には、ページの並べ替えと重複の解消のぶんが入っているので、ページの行数を足しても一致しません。

**参考リンクについて**: 日本語版は、内容が変わった 78 ページ（changelog を除く）と `plugins/install` の HTML を取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。新規の 5 ページは日本語版も公開されていて、見出しの id も英語版と同じです。サンドボックスの 5 ページの見出しの id は、分かれる前の `sandboxing` の id を引き継いでいて、見出しの文言とは一致しません（`#get-started`・`#network-isolation`・`#limitations` など）。リンクは HTML 上の id を使っています。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-10.md](./archives/latest/2026-12-10.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-10.md](./archives/latest-detail/2026-12-10.md)

<!--
base_commit: ebb99d1c259eeb6e7b40dcd7b237a24c36ddf1ee
head_commit: 5658fc9915bfd45c543a2e4287f552143d7e5846
generated_at_full: 2026-12-12T15:14:54+09:00
-->
