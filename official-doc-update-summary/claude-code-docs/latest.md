---
対象期間: 2026年12月05日 〜 2026年12月06日
作成日: 2026-12-06
---

# Claude Code 公式ドキュメント更新サマリ

```markdown
**今回は、claude.ai のコネクターへ手元のファイルを送る機能がベータとして `mcp` に載り、`permission-modes`・`code-mode`・`env-vars`・`errors` にもその扱いが加わった回です。あわせて、別のセッションの中で始めた対話セッションの保存についての説明が `errors`・`sessions`・`env-vars` で書き直され、`/ship` のトラブルシューティングにはメッセージの行が加わりました**。差分に現れたのは 7 ページで、50 行以上変わった大幅更新のページはありません（最も多いのは `mcp` の 28 行）。新規ページと新着情報のページはなく、`llms.txt` と changelog は変わっていません。`llms-full.txt` の生の差分は追加 50・削除 11 で、総行数は 139,764 行から 139,803 行になりました。

主要なものを以下に挙げます。

1. コネクターへ手元のファイルを送る機能（ベータ・v2.1.333 以降）が `mcp` に載った。コネクターごとの最初の転送は auto や `bypassPermissions` でも権限のプロンプトが出る
2. 別のセッションの中で始めた対話セッションの保存の説明が書き直され、v2.1.337 より前はそうしたセッションを保存しなかったと載った。セッションのピッカーに出ない場合の再開のしかたも加わった
3. `/ship` のトラブルシューティングで、git・CI・エージェントを設定するファイルの行がメッセージで引く形になり、`Not in the commit:` の行が加わった
```

## ハイライト

1. [**コネクターへファイルを送る機能がベータとして載った**](./latest-detail.md#1-コネクターへファイルを送る機能がベータとして載った):  
  `mcp` の「Use MCP servers from claude.ai」に h3「Send files to a connector」ができ、要件（v2.1.333 以降の対話のローカルセッション、499 MiB まで など）と承認のしかたが載りました。Google Drive・Gmail・Microsoft 365 以外のコネクターへの最初の転送は、auto や `bypassPermissions` のモードでも権限のプロンプトが出ます（`dontAsk` のモードでは転送が失敗します）
2. [**別のセッションの中で始めたセッションの保存の説明が書き直された**](./latest-detail.md#2-別のセッションの中で始めたセッションの保存の説明が書き直された):  
  `errors` の「Transcript saving is off」の節は、保存をオフにしたセッション（`claude -p --no-session-persistence` など）の中で始めた場合の通知という説明になり、「v2.1.337 より前は保存しなかった」の 1 文が加わりました。`sessions` にはピッカーに出ないセッションの再開のしかたが載り、`env-vars` の 2 つの変数の説明は短くなっています
3. [**/ship のトラブルシューティングにメッセージの行が加わった**](./latest-detail.md#3-ship-のトラブルシューティングにメッセージの行が加わった):  
  `ship-command-troubleshooting` で、git・CI・コーディングエージェントを設定するファイルの行が `Your work changes files that can run code or set rules elsewhere` というメッセージで引く形になり、`Not in the commit:` に続いてファイルが示されたときの行が加わりました

## 新規追加されたページ

（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 440 行・URL 220 のまま変わらず、`llms-full.txt` の `Source:` の行も 225 のままです）

## 大幅に更新されたページ

（今回の対象期間に大幅更新されたページはありません。最も多いのは `mcp` の 28 行（追加 28・削除 0）で、`errors` の 15 行（追加 7・削除 8）、`sessions` の 5 行（追加 5）と `env-vars` の 5 行（追加 3・削除 2）が続き、どれも 50 行に届きません）

## 軽微な更新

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

## 新着情報

（今回の差分に新着情報（`whats-new/`）のページはありません）

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-05.md](./archives/latest/2026-12-05.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-05.md](./archives/latest-detail/2026-12-05.md)

<!--
base_commit: 4005541d823847dd669939adc5e534dd5ceef571
head_commit: 76352f4f058f5fd28fc45af8890c0d98fbf9c79b
generated_at_full: 2026-12-07T15:05:00+09:00
-->
