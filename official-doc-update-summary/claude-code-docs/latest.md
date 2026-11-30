---
対象期間: 2026年11月28日 〜 2026年11月29日
作成日: 2026-11-29
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は Desktop アプリの管理とトラブルシューティングの更新が中心です。SSH セッションが止まったときに出るエラーカードの対処の表と、Desktop アプリ全体のサインインを Claude Console に絞る手順が載り、SSH と WSL の HTML のスクリプトを止める設定は Files ペインにも効くようになりました**。内容が変わったのは 4 ページで、このうち `desktop` が 50 行以上変わった大幅更新です。changelog への追加、新規ページ、新着情報のページはなく、`llms.txt` も変わっていません（URL は 221 のまま）。`llms-full.txt` の生の差分は追加 61・削除 16 で、総行数は 137,746 行から 137,791 行になりました。

主要なものを以下に挙げます。

1. Desktop の SSH セッションが止まったときや始まらないときに出るエラーカード 8 種について、意味と対処を並べた表が載った。`errors` の「Find your error」にも、そのうち 7 種へのリンクが加わった
2. Claude Code の管理設定（`forceLoginMethod` や `forceLoginOrgUUID`）だけでは Desktop での claude.ai のアカウントの利用を止めきれないため、アプリ全体を 3P の配置にして Claude Console でサインインさせる手順が載った（Claude Desktop v4.16336.0 以降）
3. SSH と WSL のセッションの HTML のスクリプトを止める `disableRemotePreviewScripts` と `disableBrowserExternalNavigation` が、Browser ペインに加えて Files ペインにも効くようになった（Files ペインは Claude Desktop v7.37095.0 以降。HTML はコードとして表示される）
```

## ハイライト

1. [**Desktop の SSH セッションが止まったときのエラーカードの表が載った**](./latest-detail.md#1-desktop-の-ssh-セッションが止まったときのエラーカードの表が載った):  
  `desktop` の「Troubleshooting」に h3「SSH session stops or fails to start」ができ、エラーカードのタイトル 8 種ごとに、意味と対処が表になりました。`errors` の「Find your error」の表にも、このうち 7 種からこの節へのリンクの行が加わっています
2. [**Desktop アプリ全体のサインインを Claude Console に絞る手順が載った**](./latest-detail.md#2-desktop-アプリ全体のサインインを-claude-console-に絞る手順が載った):  
  `desktop` の「Device management policies」に h4「Restrict sign-in to Claude Console」ができました。Claude Code の管理設定だけでは claude.ai のアカウントでの利用を止めきれないので、Claude Desktop のポリシーで `inferenceProvider`・`deploymentMode`・`disableDeploymentModeChooser` を設定してアプリ全体を 3P の配置にする、という手順です
3. [**SSH と WSL の HTML のスクリプトを止める設定が Files ペインにも効くようになった**](./latest-detail.md#3-ssh-と-wsl-の-html-のスクリプトを止める設定が-files-ペインにも効くようになった):  
  `disableRemotePreviewScripts` と `disableBrowserExternalNavigation` を `true` にすると、SSH と WSL のセッションの HTML ファイルは Files ペインでもプレビューされず、コードとして表示されます（Claude Desktop v7.37095.0 以降）。Browser ペインのプレビューの上に出る通知の見分け方と、スクリプトがまだ動くかの確かめ方も書き直されました

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は変わっておらず、URL は 221 のままです。`llms-full.txt` の `Source:` の行も 226、固有のページも 221 のままです）

## 大幅に更新されたページ

- [**Desktop application**](./latest-detail.md#1-desktop-application) ([日本語](https://code.claude.com/docs/ja/desktop#ssh-session-stops-or-fails-to-start) / [English](https://code.claude.com/docs/en/desktop#ssh-session-stops-or-fails-to-start)):  
  52 行（追加 43・削除 9）が変わりました。h3 と h4 が 1 つずつ加わり、SSH のエラーカードの表（ハイライト 1）、Claude Console へのサインインの制限（ハイライト 2）、Files ペインでのスクリプトの停止（ハイライト 3）が載りました

## 軽微な更新

今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません。対象期間の取り込みは `0df2fb8` の 1 回です。`llms-full.txt` で内容が変わったのは **4 ページ**で、大幅更新の `desktop`（追加 43・削除 9）を除く **3 ページ**（`settings-reference`・`errors`・`desktop-scheduled-tasks`）の変化は、合計で追加 18・削除 7 です（全体で追加 61・削除 16 になり、生の差分と一致します）。changelog への追加と、新着情報（whats-new）のページはありません。

**新機能**

- `errors` の「Find your error」に、Desktop の SSH セッションのエラーカード 7 種の行が加わった（詳細はハイライト 1 参照）

**機能改善**

- `settings-reference` の `forceLoginMethod` に、Claude Desktop 自身のサインインを Claude Console に絞る節へのリンクが加わった（詳細はハイライト 2 参照）
- `settings-reference` の `disableRemotePreviewScripts` と `disableBrowserExternalNavigation` が Files ペインにも効くと書かれた（詳細はハイライト 3 参照）
- **Desktop のスケジュールされたタスクのモデルのメニューに、組織が決めたモデルの名前が出るようになった**（`desktop-scheduled-tasks` の「Create a scheduled task」）。**Only on this computer** がオンで、組織が管理設定で決めたモデルを自分のアカウントで使えるときは、メニューのボタンに **Default** とそのモデルの名前が出ます（例: 組織が Sonnet 4.6 にしていれば **Default · Sonnet 4.6**）。Desktop がモデルの名前を出せない場合は、これまでどおり **Default · Set by admin** です。**Default** のままにすると、Desktop は組織のモデルで実行を始めます（アプリを開いたときに始まる取りこぼしの実行は、アカウントの実行時のデフォルトを使うことがある、は同じ）。タスクを作った後に **Run now** を押して実行のセッションでモデルの名前を見る手順は、メニューが **Default · Set by admin** だった場合のもの、という書き方になりました — [日本語](https://code.claude.com/docs/ja/desktop-scheduled-tasks#create-a-scheduled-task) / [English](https://code.claude.com/docs/en/desktop-scheduled-tasks#create-a-scheduled-task)

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-28.md](./archives/latest/2026-11-28.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-28.md](./archives/latest-detail/2026-11-28.md)

<!--
base_commit: ef46fc878d90bcf80f2466fa6ac81d358e6c2d2d
head_commit: 0df2fb88fa674f9bdda31a4b90353087c7d70628
generated_at_full: 2026-11-30T15:03:16+09:00
-->
