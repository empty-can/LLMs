---
対象期間: 2026年11月28日 〜 2026年11月29日
作成日: 2026-11-29
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は Desktop アプリの管理とトラブルシューティングの更新が中心です。SSH セッションが止まったときに出るエラーカードの対処の表と、Desktop アプリ全体のサインインを Claude Console に絞る手順が載り、SSH と WSL の HTML のスクリプトを止める設定は Files ペインにも効くようになりました**。内容が変わったのは 4 ページで、このうち `desktop` が 50 行以上変わった大幅更新です。changelog への追加、新規ページ、新着情報のページはなく、`llms.txt` も変わっていません（URL は 221 のまま）。`llms-full.txt` の生の差分は追加 61・削除 16 で、総行数は 137,746 行から 137,791 行になりました。

主要なものを以下に挙げます。

1. Desktop の SSH セッションが止まったときや始まらないときに出るエラーカード 8 種について、意味と対処を並べた表が載った。`errors` の「Find your error」にも、そのうち 7 種へのリンクが加わった
2. Claude Code の管理設定（`forceLoginMethod` や `forceLoginOrgUUID`）だけでは Desktop での claude.ai のアカウントの利用を止めきれないため、アプリ全体を 3P の配置にして Claude Console でサインインさせる手順が載った（Claude Desktop v4.16336.0 以降）
3. SSH と WSL のセッションの HTML のスクリプトを止める `disableRemotePreviewScripts` と `disableBrowserExternalNavigation` が、Browser ペインに加えて Files ペインにも効くようになった（Files ペインは Claude Desktop v7.37095.0 以降。HTML はコードとして表示される）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Desktop の SSH セッションが止まったときのエラーカードの表が載った**](#1-desktop-の-ssh-セッションが止まったときのエラーカードの表が載った):  
  `desktop` の「Troubleshooting」に h3「SSH session stops or fails to start」ができ、エラーカードのタイトル 8 種ごとに、意味と対処が表になりました。`errors` の「Find your error」の表にも、このうち 7 種からこの節へのリンクの行が加わっています
2. [**Desktop アプリ全体のサインインを Claude Console に絞る手順が載った**](#2-desktop-アプリ全体のサインインを-claude-console-に絞る手順が載った):  
  `desktop` の「Device management policies」に h4「Restrict sign-in to Claude Console」ができました。Claude Code の管理設定だけでは claude.ai のアカウントでの利用を止めきれないので、Claude Desktop のポリシーで `inferenceProvider`・`deploymentMode`・`disableDeploymentModeChooser` を設定してアプリ全体を 3P の配置にする、という手順です
3. [**SSH と WSL の HTML のスクリプトを止める設定が Files ペインにも効くようになった**](#3-ssh-と-wsl-の-html-のスクリプトを止める設定が-files-ペインにも効くようになった):  
  `disableRemotePreviewScripts` と `disableBrowserExternalNavigation` を `true` にすると、SSH と WSL のセッションの HTML ファイルは Files ペインでもプレビューされず、コードとして表示されます（Claude Desktop v7.37095.0 以降）。Browser ペインのプレビューの上に出る通知の見分け方と、スクリプトがまだ動くかの確かめ方も書き直されました
<!-- light:highlight-list:end -->

## 1. Desktop の SSH セッションが止まったときのエラーカードの表が載った

**`desktop` の「Troubleshooting」に h3「SSH session stops or fails to start」ができました。** SSH のセッションが止まるか始まらず、エラーカードが出たら、カードのタイトルを表で探して最後の列のとおりにする、という節です。

- **`Session was interrupted`**: Claude Code はリモートのマシンでプロセスとして動いており、そのプロセスへの Desktop の接続が切れました。カードがメッセージを送り直すよう言っていればそうし、そうでなければ **Try again** を選ぶか、`continue` のようなメッセージを送ります
- **`Claude Code on <host> stopped when its sign-in expired`**: リモートのマシンの Claude Code は Claude のアカウントへのサインインを Desktop から得ており、そのサインインが切れました。**Try again** を選ぶか、メッセージを送って続けます
- **`Sign in again to continue`**: Desktop はセッションのために新しいサインインが要りますが、Claude のアカウントへの最後のサインインが古すぎます。**Sign in again** を選んでサインインし、セッションが自分で続かなければメッセージを送ります
- **`Folder not found on <host>`**: セッションが作業するフォルダーか worktree がリモートのマシンにありません。カードの提案（セッションのフォーク、別のフォルダーを選ぶ、同じパスにフォルダーを作り直してメッセージを送る、新しいセッションを始める）に従います。**Fork session** が失敗したら新しいセッションを始めます
- **`<host> doesn’t have this conversation`（または `… right now`）**: Claude Code が会話の保存した履歴（既定で `~/.claude/projects/` の下にあるリモートのマシンのファイル）を見つけられませんでした。接続するユーザーで `~/.claude/projects/` がなければ、ホームディレクトリをマウントするなどして先に戻し、**Try again** を選ぶかメッセージを送ります。履歴がなくなっていれば新しいセッションを始めます。カードが出しうる **Start fresh** を選ぶと、セッションは以前の会話に戻れなくなります
- **`Claude no longer has the earlier messages`**: リモートのマシンに会話の保存した履歴がなく、Desktop はもうその会話を再開しようとしません。**Start fresh** を選ぶかメッセージを送ると、以前のメッセージなしで新しい会話が始まります
- **`Couldn’t create a worktree on <host>`**: セッションが自分の worktree で動く設定で、Desktop がリモートのマシンにそれを作れませんでした。カードの詳細に出る原因を直して **Try again** を選ぶかメッセージを送ります。worktree なしで作業するなら、カードが出していれば **Start without a worktree** を選びます
- **`Couldn’t start Claude Code on the remote host`（下の行が `Claude Code is missing on the remote host` で始まるもの）**: Desktop がリモートのマシンに入れる Claude Code の写しがありません。**Try again** を選ぶか、メッセージを送り直すと、Desktop が Claude Code を入れ直します

表にないタイトルや文のカードは、「SSH connection fails after you log in」と「SSH host key verification failed」を見ます。そこにもないか、手順の後に同じカードがまた出るなら、「Get Desktop's logs for an SSH problem」と「Still stuck?」を見ます。

`errors` の「Find your error」の表には、`Sign in again to continue` を除く 7 種のタイトル（`<host> doesn’t have this conversation` の 2 つの文言は 1 行にまとめて）について、「in an SSH session in the Desktop app」の場合はこの節を見る、という行が加わりました。

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#ssh-session-stops-or-fails-to-start)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#ssh-session-stops-or-fails-to-start)
- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#find-your-error)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#find-your-error)

## 2. Desktop アプリ全体のサインインを Claude Console に絞る手順が載った

**`desktop` の「Device management policies」に、h4「Restrict sign-in to Claude Console」ができました。** Claude Code の管理設定だけでは、Desktop アプリでの claude.ai のアカウントの利用を止めきれない、という説明から始まります。

- **Claude Code の管理設定でできること**: `forceLoginMethod` を `"console"` にしても、ローカルの Code タブのセッションは claude.ai のアカウントで動かせます。`forceLoginOrgUUID` を Console の組織の ID だけにすると、そうしたセッションは始まりませんが、そのアカウントで Chat はまだ使えます。両方を止めるには、アプリ全体を Claude Console でサインインするサードパーティ（3P）の配置に移します
- **Claude Desktop のポリシーに設定するキー**（Claude Desktop v4.16336.0 以降）: `inferenceProvider` を `anthropic` に、`deploymentMode` を `3p` にします。それより前の版は `deploymentMode` を無視するので、そうした版の機器が残っている間は `disableDeploymentModeChooser` も `true` にします
- **配る前に**: 機能の比較の表の 3P の列と、3P で Claude Code の設定がどう効くかを確かめます。`forceLoginMethod` は `"console"` のままでかまいません。ポリシーは、Windows では `HKLM` に、macOS ではマシンのプロファイルとして配ります
- **配った後**: アプリを次に起動したときから、利用者は Claude Console でサインインし、アプリを claude.ai のアカウントに切り替えられなくなります。ただし、Claude Code の `forceLoginOrgUUID` を設定していても、個人のものを含めてどの Console の組織も選べます。選べる組織を絞るには「Keep a device on its managed profile」に従います。claude.ai のアカウントで始めたセッションは、Code タブの一覧に出なくなります

`settings-reference` の `forceLoginMethod` の `"console"` の項目にも、Claude Desktop 自身のサインインについてはこの節を見る、というリンクが加わりました。

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#restrict-sign-in-to-claude-console)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#restrict-sign-in-to-claude-console)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#forceloginmethod)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#forceloginmethod)

## 3. SSH と WSL の HTML のスクリプトを止める設定が Files ペインにも効くようになった

**`desktop` の「Turn off scripts in SSH and WSL previews for your organization」で、`disableRemotePreviewScripts` を `true` にしたときにスクリプトを止める対象が、Browser ペインと Files ペインになりました。** 必要な版は、Browser ペインが Claude Desktop v5.1231.0 以降、Files ペインが v7.37095.0 以降です。

- **Files ペインでの見え方**: SSH と WSL のセッションの HTML ファイルを Files ペインで開くと、プレビューの代わりにコードとして表示され、`HTML preview isn’t available here, so this file is shown as code.` と出ます。Browser ペインで実行中のプレビューが閉じる、という項目は「Browser ペインの」プレビューに限られました
- **古い版の扱い**: v5.1231.0 より前の版の Browser ペインのプレビューでスクリプトを止めるには、Desktop を更新するか、`disableBrowserExternalNavigation` も `true` にします（その場合、利用者は外部のサイトを見られなくなります）。Files ペインでは、どちらのキーにも v7.37095.0 以降が要るので、Desktop を更新します
- **スクリプトがまだ動くかの確かめ方**: 再起動の後、SSH か WSL のセッションの HTML ファイルを Browser ペインで開き、プレビューの上の通知がスクリプトに触れていなければ、スクリプトはまだ動いています。次に **Files** を選んで同じファイルをファイルツリーから開きます。スクリプトがオフなら、数秒後にペインはそのファイルの **Preview**（目のアイコン）を出しません。ページが表示されるか **Preview** が出たままなら、スクリプトはまだ動いています。Files ペインでは Desktop の版が v7.37095.0 以降であることも確かめます

「Preview HTML files in SSH and WSL sessions」の、プレビューの上の通知の説明も書き直されました。これまでは `This preview doesn't load anything from the web` と `This preview doesn't run scripts or load anything from the web` の 2 つの文言で見分けていましたが、通知がスクリプトが動かないと言っているか（Claude Desktop v4.23118.0 より前はこれらのプレビューでスクリプトが動かなかったので Desktop を更新する。最新でも通知が残れば再起動し、それでも残れば組織でオフにされている可能性があるので管理者に尋ねる）、スクリプトに触れていないか（例: `Parts may be missing here`。ファイルに書いたスクリプトは動くが、ライブラリをウェブから読み込むグラフは空のまま。**Export** ボタンがあれば保存してブラウザーで開く）で見分ける書き方になっています。

管理設定の説明も合わせて改められました。

- **`desktop` の「Managed settings」の表**: `disableRemotePreviewScripts` は、SSH と WSL のセッションで開く HTML ファイルのスクリプトを止める、という説明になり、必要な版が Browser ペインと Files ペインに分けて書かれました。`disableBrowserExternalNavigation` も、SSH と WSL のセッションで開く HTML ファイルがスクリプトを動かさない、という書き方になり、Files ペインでは v7.37095.0 以降が要る、と加わっています。最上位の MDM のポリシーか管理設定のファイルでオフにした機能がオフのまま残る、という一覧の `disableRemotePreviewScripts` の行には「Browser ペインでは」が付きました
- **`settings-reference` の `disableRemotePreviewScripts`**: 対象が Browser ペインと Files ペインになり、`true` では Files ペインがそれらのセッションの HTML ファイルをコードとして開く、と書かれました。必要な版の書き方も上と同じになり、「Settings index」の表の説明も、SSH と WSL のセッションで開く HTML ファイルのスクリプトを止める、になっています
- **`settings-reference` の `disableBrowserExternalNavigation`**: `true` にすると、SSH と WSL のセッションでは Files ペインが HTML ファイルをコードとして開く（Claude Desktop v7.37095.0 以降）、という段落が加わりました

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#turn-off-scripts-in-ssh-and-wsl-previews-for-your-organization)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#turn-off-scripts-in-ssh-and-wsl-previews-for-your-organization)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#disableremotepreviewscripts)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#disableremotepreviewscripts)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は変わっておらず、URL は 221 のままです。`llms-full.txt` の `Source:` の行も 226、固有のページも 221 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Desktop application**](#1-desktop-application) ([日本語](https://code.claude.com/docs/ja/desktop#ssh-session-stops-or-fails-to-start) / [English](https://code.claude.com/docs/en/desktop#ssh-session-stops-or-fails-to-start)):  
  52 行（追加 43・削除 9）が変わりました。h3 と h4 が 1 つずつ加わり、SSH のエラーカードの表（ハイライト 1）、Claude Console へのサインインの制限（ハイライト 2）、Files ペインでのスクリプトの停止（ハイライト 3）が載りました
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。ページの並びは変わっていません。`desktop` に次いで多いのは `settings-reference` の 12 行（追加 7・削除 5）で、50 行に届きません。

## 1. Desktop application

**`desktop` は 52 行（追加 43・削除 9）が変わり、`llms-full.txt` の中のページは 2,565 行から 2,599 行になりました。** 見出しは h4「Restrict sign-in to Claude Console」と h3「SSH session stops or fails to start」の 2 つが加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **「Preview HTML files in SSH and WSL sessions」と「Turn off scripts in SSH and WSL previews for your organization」**: プレビューの上の通知の見分け方と、スクリプトの停止が Files ペインにも効くこと（詳細はハイライト 3 参照）
- **「Managed settings」**: `disableBrowserExternalNavigation` と `disableRemotePreviewScripts` の行と、オフのまま残る機能の一覧（詳細はハイライト 3 参照）
- **「Device management policies」**: h4「Restrict sign-in to Claude Console」（詳細はハイライト 2 参照）
- **「Troubleshooting」**: h3「SSH session stops or fails to start」（詳細はハイライト 1 参照）

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#ssh-session-stops-or-fails-to-start)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#ssh-session-stops-or-fails-to-start)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#restrict-sign-in-to-claude-console)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#restrict-sign-in-to-claude-console)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません。対象期間の取り込みは `0df2fb8` の 1 回です。`llms-full.txt` で内容が変わったのは **4 ページ**で、大幅更新の `desktop`（追加 43・削除 9）を除く **3 ページ**（`settings-reference`・`errors`・`desktop-scheduled-tasks`）の変化は、合計で追加 18・削除 7 です（全体で追加 61・削除 16 になり、生の差分と一致します）。changelog への追加と、新着情報（whats-new）のページはありません。

**新機能**

- `errors` の「Find your error」に、Desktop の SSH セッションのエラーカード 7 種の行が加わった（詳細はハイライト 1 参照）

**機能改善**

- `settings-reference` の `forceLoginMethod` に、Claude Desktop 自身のサインインを Claude Console に絞る節へのリンクが加わった（詳細はハイライト 2 参照）
- `settings-reference` の `disableRemotePreviewScripts` と `disableBrowserExternalNavigation` が Files ペインにも効くと書かれた（詳細はハイライト 3 参照）
- **Desktop のスケジュールされたタスクのモデルのメニューに、組織が決めたモデルの名前が出るようになった**（`desktop-scheduled-tasks` の「Create a scheduled task」）。**Only on this computer** がオンで、組織が管理設定で決めたモデルを自分のアカウントで使えるときは、メニューのボタンに **Default** とそのモデルの名前が出ます（例: 組織が Sonnet 4.6 にしていれば **Default · Sonnet 4.6**）。Desktop がモデルの名前を出せない場合は、これまでどおり **Default · Set by admin** です。**Default** のままにすると、Desktop は組織のモデルで実行を始めます（アプリを開いたときに始まる取りこぼしの実行は、アカウントの実行時のデフォルトを使うことがある、は同じ）。タスクを作った後に **Run now** を押して実行のセッションでモデルの名前を見る手順は、メニューが **Default · Set by admin** だった場合のもの、という書き方になりました — [日本語](https://code.claude.com/docs/ja/desktop-scheduled-tasks#create-a-scheduled-task) / [English](https://code.claude.com/docs/en/desktop-scheduled-tasks#create-a-scheduled-task)
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年11月28日 23:58:19 UTC から 2026年11月30日 02:41:07 UTC に替わったほか、`desktop` の見出しの 2 行（「Restrict sign-in to Claude Console」と「SSH session stops or fails to start」）が加わりました（7,012 行から 7,014 行）。どちらも `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の見出しは、2 回載るページの写しも数えて 6,645 から 6,647 になりました。

**参考リンクについて**: 日本語版は、変わった 4 ページの HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・エラーカードのタイトル・リンク先など。base と head の `llms-full.txt` で数が違うものだけ）が英語版と同じだけあるかです。`desktop` の新しい 2 つの見出しの id と、`v7.37095.0`・`deploymentMode`・`inferenceProvider`・`disableDeploymentModeChooser`・エラーカードの 8 種のタイトル・`HTML preview isn’t available here, so this file is shown as code.` などの数は英語版と一致しました。数が合わなかったのは `anthropic`・`continue`・`true` のような、ページのほかの所にも多く出る一般の語だけです。`errors` と `settings-reference` も新しく出た字句がすべて一致し、`desktop-scheduled-tasks` も `Sonnet 4.6` の数が一致したので、どの項目にも日本語版をリンクしています。h5「Check a computer for scripts that still run」は HTML の id がないため、親の見出しの id を使っています。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-28.md](./archives/latest/2026-11-28.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-28.md](./archives/latest-detail/2026-11-28.md)

<!--
base_commit: ef46fc878d90bcf80f2466fa6ac81d358e6c2d2d
head_commit: 0df2fb88fa674f9bdda31a4b90353087c7d70628
generated_at_full: 2026-11-30T15:03:16+09:00
-->
