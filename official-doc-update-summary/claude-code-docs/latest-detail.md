---
対象期間: 2026年12月28日 〜 2026年12月29日
作成日: 2026-12-29
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回の差分は、iOS シミュレーターと音声入力の説明の手直しだけです**。`llms-full.txt` の 4 ページで 14 行が書き換わりました。新しいページや見出しはなく、changelog にも変更はありません。取り上げる項目が 1 つなので、ハイライトも 1 件です。

主要なものを以下に挙げます。

1. 管理設定でサンドボックスを必須にしたとき、Claude Desktop で Claude の iOS シミュレーターのツールがオフになる条件が具体的に書かれた。デスクトップアプリは、claude.ai と Mac の設定を別々に確かめる
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**サンドボックスを必須にした組織で、iOS シミュレーターのツールがオフになる条件が具体的になった**](#1-サンドボックスを必須にした組織でios-シミュレーターのツールがオフになる条件が具体的になった):  
  「オフになる」という説明が「オフになることがある」に変わり、条件が並びました。claude.ai のサーバー管理の設定か、Mac の管理設定のどちらかで、`sandbox` の 2 つのキーを両方設定しているとオフになります。使い続けるには、その場所ごとに `allowMobileSimulatorToolsOutsideSandbox` を `true` にします
<!-- light:highlight-list:end -->

## 1. サンドボックスを必須にした組織で、iOS シミュレーターのツールがオフになる条件が具体的になった

**`desktop-ios-simulator` の「Keep simulator tools on with a required sandbox」に、Claude の iOS シミュレーターのツールがいつオフになるかが書かれました。** これまでは、管理設定でサンドボックスを必須にすると、Claude Desktop v5.1231.0 以降ではツールが「オフになる」と言い切っていました。今は「オフになることがある」という書き方です。変わったのは説明で、対象の版は同じです。

**次のどちらかの場所で、`sandbox.enabled: true` と `sandbox.allowUnsandboxedCommands: false` の両方を設定していると、ツールはオフになります。**

- **claude.ai**: デスクトップアプリが取得済みの、サーバー管理の設定
- **Mac**: `com.anthropic.claudecode` の MDM のプロファイル。ポリシーのキーを設定したプロファイルがなければ、管理設定のファイル

**サンドボックスを必須にしたままツールを使うには、`allowMobileSimulatorToolsOutsideSandbox` を `true` にします。** 2 つの `sandbox` のキーを設定した場所のそれぞれに書きます。デスクトップアプリは claude.ai と Mac を別々に確かめる、という説明が加わりました。両方で必須にしているなら、両方に書く必要があります。このツールで Claude が走らせるビルドのスクリプトとアプリは、これまでどおりサンドボックスの外の Mac で走ります。

**同じページの「Turn off simulator access」も直されました。** ペインに「Claude's iOS Simulator tools are turned off by your organization.」と出たときの説明です。

- サンドボックスの項目は「オフになることがある」に変わり、条件を書いた節へのリンクが付きました。Mac に `allowedWorkspaceFolders` のポリシーを設定した場合の項目は、「オフになる」のままです
- ツールを元に戻すには、これらの設定のうち組織が設定したものをそれぞれ外すよう、管理者に頼みます

この節ができたときの内容は、2026年12月17日のサマリのハイライト 2 にあります。

- [iOS シミュレータでアプリをテストする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox)
- [Test iOS apps in the simulator - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#allowmobilesimulatortoolsoutsidesandbox)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#allowmobilesimulatortoolsoutsidesandbox)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のままで差分がなく、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
（今回の対象期間に大幅更新されたページはありません。最も多く変わった `desktop-ios-simulator` でも 18 行です）
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **1 ファイル**（`llms-full.txt`。`llms.txt` と見出しマップに差分はありません）で、2026年12月29日の断面の取り込み 1 回分です。変わったのは **4 ページ**で、どれも説明の手直しです。changelog に変更がなく、新しい版もないので、新機能とバグ修正の項目はありません。

**機能改善**

- **iOS シミュレーターのツールがオフになる条件が具体的になった**（`desktop-ios-simulator`、詳細はハイライト 1 参照） — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#turn-off-simulator-access) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#turn-off-simulator-access)
- **組織向けのサンプルポリシーの説明も、同じ内容に合わせられた**（`sandbox-admin-config`）。サンプルポリシーで iOS シミュレーターのツールがオフになるかどうかは、どこに配るかで変わる、と書かれました。必要なら `allowMobileSimulatorToolsOutsideSandbox` を `true` にします — [日本語](https://code.claude.com/docs/ja/sandbox-admin-config#keep-ios-simulator-tools-on-in-the-desktop-app) / [English](https://code.claude.com/docs/en/sandbox-admin-config#keep-ios-simulator-tools-on-in-the-desktop-app)
- **`sandbox.allowUnsandboxedCommands` の説明も「オフになることがある」に変わった**（`settings-reference`）。いつオフになるかと、元に戻す方法は、`desktop-ios-simulator` の節に案内しています — [日本語](https://code.claude.com/docs/ja/settings-reference#sandbox-allowunsandboxedcommands) / [English](https://code.claude.com/docs/en/settings-reference#sandbox-allowunsandboxedcommands)
- **`allowMobileSimulatorToolsOutsideSandbox` の型と既定値の説明が直された**（`settings-reference`）。既定値の説明が「オフになることがある」に変わりました。型の行からは、文字列の `"true"` は無視されるという断りが外れましたが、効くのはブール値の `true` だけという説明は残っています — [日本語](https://code.claude.com/docs/ja/settings-reference#allowmobilesimulatortoolsoutsidesandbox) / [English](https://code.claude.com/docs/en/settings-reference#allowmobilesimulatortoolsoutsidesandbox)
- **音声入力のフッターに `text kept · enter to send` か `dictation stopped` と出たときの説明が直された**（`voice-dictation`）。プロンプトに残った言葉はまだ送られていないので `Enter` で送る、という案内は同じです。「タップモードの録音が、2 回目のタップなしで止まった」という説明は外れました。言葉を足すために録音を再開する方法は、タップモードでの方法として案内しています。v2.1.332 より前の録音の止まり方の注記も、タップモードの録音のことだと書かれました — [日本語](https://code.claude.com/docs/ja/voice-dictation#troubleshooting) / [English](https://code.claude.com/docs/en/voice-dictation#troubleshooting)
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月29日 05:29:05 UTC、行数が 7,590 行のまま変わっていません。`llms-full.txt` も 148,376 行のままで、コードフェンスの外の h2〜h6 の見出しの数（6,908）と文言も同じです。

**行数の数え方について**: `llms-full.txt` の `git diff` は、追加 14 行・削除 14 行です。ページごとの内訳は、`desktop-ios-simulator` が 18 行（追加 9・削除 9）、`settings-reference` が 6 行（追加 3・削除 3）、`sandbox-admin-config` と `voice-dictation` が 2 行ずつ（追加 1・削除 1）です。

**参考リンクについて**: 日本語版は、4 ページの HTML を 2026年12月30日に取得し、リンクした節に今回の変更が入っていることを確かめました。

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-28.md](./archives/latest/2026-12-28.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-28.md](./archives/latest-detail/2026-12-28.md)

<!--
base_commit: fcd0887a2eeb8aff71035528e8024d8e237406ac
head_commit: 824121d732adc033c8350f32c33218d11a84f751
generated_at_full: 2026-12-30T15:04:54+09:00
-->
