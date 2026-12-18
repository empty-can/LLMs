---
対象期間: 2026年12月16日 〜 2026年12月17日
作成日: 2026-12-17
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、Claude apps gateway の 6 ページが大きく書き直され、グループごとの費用を記録する手順や AWS GovCloud (US) で使う手順が載りました。changelog には v2.1.352（112 項目）が加わっています**。差分に現れたのは 58 ページ（changelog を含む）で、新しいページはありません。50 行以上変わった既存のページは、changelog を除いて 12 です。

主要なものを以下に挙げます。

1. Claude apps gateway の 6 ページが大きく書き直され、グループごとの費用を記録する手順（ゲートウェイと開発者のパソコンの両方で v2.1.327 以降）、AWS GovCloud (US) で使う手順、データベースなしで設定ファイルを確かめる `--check config` などが載った
2. 管理設定でサンドボックスを必須にした組織では、Claude Desktop v5.1231.0 以降で iOS シミュレーターの Claude のツールがオフになると書かれ、`allowMobileSimulatorToolsOutsideSandbox` で使い続ける手順ができた
3. Claude Models on Google Cloud (Anthropic managed) で、Opus 5.5 と Fable 5.2 の fast mode が使えるようになった（v2.1.352 以降。Claude Desktop の Code タブでは使えない）
4. Claude Approvals で、保護されたファイルを変える push の後に前の承認を数えないようにする手順と、1 つのプルリクエストに効くポリシーファイルの上限（64 ファイル・合計 1 MiB）が載った
5. changelog に v2.1.352 が加わった（`/code-review --stack`、MCP ツールの 1 つのパラメーターに効く deny と ask のルール、管理設定の `pluginRedirects`、self-hosted の runner の breaking な変更 2 つ、前の版で起きた不具合の修正 5 つなど）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Claude apps gateway の 6 ページが大きく書き直された**](#1-claude-apps-gateway-の-6-ページが大きく書き直された):  
  設定・デプロイと運用・支出上限・AWS・Google Cloud・概要の 6 ページで計 1,254 行が変わりました。グループごとの費用を記録する手順、AWS GovCloud (US) で使う手順、`--check config` などが載り、トラブルシューティングは 6 つの表に分かれました
2. [**サンドボックスを必須にした組織でも iOS シミュレーターのツールを使えるようになった**](#2-サンドボックスを必須にした組織でも-ios-シミュレーターのツールを使えるようになった):  
  管理設定でサンドボックスを必須にすると、Claude Desktop v5.1231.0 以降では iOS シミュレーターの Claude のツールがオフになります。`allowMobileSimulatorToolsOutsideSandbox` を `true` にすると使い続けられます
3. [**Claude Models on Google Cloud で fast mode が使えるようになった**](#3-claude-models-on-google-cloud-で-fast-mode-が使えるようになった):  
  Claude Models on Google Cloud (Anthropic managed) で、Opus 5.5 と Fable 5.2 の fast mode が使えるようになりました（v2.1.352 以降）。Claude Desktop の Code タブでは使えません
4. [**Claude Approvals で保護されたファイルの変更後に前の承認を数えない手順が載った**](#4-claude-approvals-で保護されたファイルの変更後に前の承認を数えない手順が載った):  
  `reuse` で承認を引き継ぐポリシーでも、保護されたファイルを変える push の後は前の承認を数えないようにする規則の書き方が載りました。1 つのプルリクエストに効くポリシーファイルの上限も加わっています
5. [**changelog に v2.1.352 が加わった**](#5-changelog-に-v21352-が加わった):  
  v2.1.352（2026年12月17日）の 112 項目です。self-hosted の runner の breaking な変更が 2 つあり、前の版で起きた不具合の修正が 5 つあります
<!-- light:highlight-list:end -->

## 1. Claude apps gateway の 6 ページが大きく書き直された

**Claude apps gateway の 6 ページで、合わせて 1,254 行が変わりました。** 内訳は `claude-apps-gateway-config` の 555 行、`claude-apps-gateway-deploy` の 270 行、`claude-apps-gateway-on-aws` の 135 行、`claude-apps-gateway-spend-limits` の 119 行、`claude-apps-gateway` の 115 行、`claude-apps-gateway-on-gcp` の 60 行です。多くは説明を短くし、手順を番号付きの箇条書きや表に直したものですが、次の手順が新しく載りました（`billing_group_tag`・`--check config`・`oidc.groups_jsonpath` など、設定そのものはこれまでの changelog で加わっていたものです）。

- **グループごとの費用の記録**（`claude-apps-gateway-spend-limits` の h2「Log spend by group」）: `gateway.yaml` の `admin:` に `billing_group_tag` を設定し、開発者が Claude Code の設定の `attributionProject` にグループの名前を書くと、ゲートウェイが要求ごとのトークン数と費用をそのグループの名前とともに記録します。ゲートウェイの各レプリカと開発者のパソコンの両方に v2.1.327 以降が要ります
- **AWS GovCloud (US)**（`claude-apps-gateway-config` の h5「AWS GovCloud (US)」）: アップストリームの `region` を `us-gov-west-1` か `us-gov-east-1` にし、組み込みのカタログの `us.` ではなく `us-gov.` の推論プロファイルを `models` に書きます。`auto_include_builtin_models: false` にし、IAM の ARN は `arn:aws-us-gov:` で書きます
- **データベースなしの設定の確認**: `claude gateway --config gateway.yaml --check config` で、CI やデプロイの前に設定ファイルとポリシーを確かめられます（v2.1.334 以降）。これまでは、使い捨ての Postgres を相手にゲートウェイを起動する方法が書かれていました
- **そのほかの設定**: オブジェクトの一覧からグループを読む `oidc.groups_jsonpath`（v2.1.331 以降）、IdP のホスト名をそのままプロキシに渡す `CLAUDE_GATEWAY_IDP_CONNECT_BY_HOSTNAME=1`（v2.1.331 以降）、`pricing.overrides` の `cache_write_5m`・`cache_write_1h` と Haiku 5.5 の `long_prompt`（v2.1.334 以降）、テレメトリーを Google Cloud に直接送る `auth: { google: {} }`（v2.1.284 以降）です

**`claude-apps-gateway-deploy` のトラブルシューティングは、症状の出る場面ごとの 6 つの表に分かれました。** IdP の設定も、Okta・Microsoft Entra ID・Google Workspace・リフレッシュトークンの 4 つの h3 に分かれています。ページごとの変更は、後述の大幅更新の 1・2・4・5・6・9 にあります。

- [Claude apps gateway の支出上限 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-spend-limits#log-spend-by-group)
- [Claude apps gateway spend limits - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-spend-limits#log-spend-by-group)
- [Claude apps gateway 設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-config#aws-govcloud-us)
- [Claude apps gateway configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-config#aws-govcloud-us)

## 2. サンドボックスを必須にした組織でも iOS シミュレーターのツールを使えるようになった

**組織が管理設定でサンドボックスを必須にすると、Claude Desktop v5.1231.0 以降では、iOS シミュレーターのペインで Claude が使うツールがオフになります。** 必須にするとは、`sandbox.enabled` を `true`、`sandbox.allowUnsandboxedCommands` を `false` にすることです。自分でペインをタップすることはできます。Mac に Claude Desktop の `allowedWorkspaceFolders` のポリシーを設定した場合も、同じ版からツールがオフになります。どちらの場合も、ペインに「Claude's iOS Simulator tools are turned off by your organization.」と出ます。

**ツールを使い続けるには、管理設定で `allowMobileSimulatorToolsOutsideSandbox` を `true` にします**（`desktop-ios-simulator` の h3「Keep simulator tools on with a required sandbox」）。そのツールで Claude が走らせるビルドのスクリプトとアプリは、サンドボックスの外の Mac で走ると警告されています。

- **書く場所**: サンドボックスを必須にしている所すべてです。サーバー管理の設定か、Mac のどちらか、または両方です。Mac では、`com.anthropic.claudecode` の MDM のプロファイルがポリシーのキーを 1 つでも設定していればそのプロファイルに、そうでなければ管理設定のファイルに書きます
- **ほかの設定との関係**: `disableMobileSimulatorTools` か Mac の `allowedWorkspaceFolders` を設定していると、このキーがあってもツールはオフのままです
- **反映と確認**: 各 Mac で Claude Desktop を終了して開き直し、開発者にシミュレーターのペインを開いてアプリのビルドと実行を頼んでもらいます。再起動しても同じ表示なら、片方にしか書いていない、プロファイルがあるのにファイルに書いた、文字列の `"true"` にした、といった誤りを確かめます

`requireCoworkFullVmSandbox` のポリシーのキーでは、ペインに「The simulator isn't available while the full VM sandbox is required.」と出て、ペインもツールも使えません。管理者がキーを外すまで続きます。

あわせて、`settings-reference` に h3「`allowMobileSimulatorToolsOutsideSandbox`」（スコープは管理設定のみ、文字列の `"true"` は無視）ができ、`sandbox-admin-config` に h3「Keep iOS Simulator tools on in the desktop app」、`desktop` の管理設定の表にこのキーの行が加わりました。シミュレーターの要件は「macOS 15 以降の Mac」になっています。

- [iOS シミュレータでアプリをテストする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox)
- [Test iOS apps in the simulator - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#allowmobilesimulatortoolsoutsidesandbox)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#allowmobilesimulatortoolsoutsidesandbox)

## 3. Claude Models on Google Cloud で fast mode が使えるようになった

**`fast-mode` に h3「Use fast mode on Claude Models on Google Cloud (Anthropic managed)」ができました。** Claude Models on Google Cloud (Anthropic managed) で、Opus 5.5 と Fable 5.2 の fast mode をオンにできます。Claude Code v2.1.352 以降が要り、Claude Desktop の Code タブでは使えません。料金は、リンク先の fast mode pricing のページにあります。

- **対話のセッション**: セッションごとに `/fast` を実行します。fast mode のないモデルからは Opus 5.5 に切り替わります
- **非対話モード**: `--model` に Opus 5.5 か Fable 5.2 を、`--settings` に fast mode を渡します（例: `claude -p "Summarize this project" --model claude-opus-5-5 --settings '{"fastMode": true}'`）
- **保存した設定**: このプロバイダーでは、ユーザー・プロジェクト・ローカル・管理設定に保存した `"fastMode": true` を無視します

**標準の速度に戻ったときは、ターミナルにメッセージが出ます。** `Using standard speed on Opus 5.5 · fast mode wasn't available` のときは `/fast on` でもう一度試します。`Fast mode paused: your cloud provider refused a fast request · trying again in 30m` は、fast mode の要求が 403 か 404 で失敗したことを示し、早く試すなら `/fast on` を実行します。

これに合わせて、`feature-availability` の表のこのプロバイダーの fast mode が「✗」から条件付きの「✓」になりました。このプロバイダーのタブでは、使えない機能の一覧から fast mode が外れ、一部だけ使える機能に fast mode（v2.1.352 以降）と Desktop（Claude Desktop on 3P 経由）が加わっています。`claude-models-on-google-cloud-anthropic-managed` の使えない機能も「Claude Desktop の Code タブの fast mode」に絞られ、`settings-reference` の `fastMode` の説明もこのプロバイダーを含む形に改められています。changelog の v2.1.352 にも、同じ内容が Added として載っています。

- [fast mode で応答を高速化 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/fast-mode#use-fast-mode-on-claude-models-on-google-cloud-anthropic-managed)
- [Speed up responses with fast mode - Claude Code Docs (English)](https://code.claude.com/docs/en/fast-mode#use-fast-mode-on-claude-models-on-google-cloud-anthropic-managed)

## 4. Claude Approvals で保護されたファイルの変更後に前の承認を数えない手順が載った

**`approvals-policy` に h3「Stop reusing approvals after a protected file changes」ができました。** ポリシーが `reuse` で承認を引き継いでいると、push で保護されたファイルへの変更が加わった後も、前の承認が数えられることがあります。これを止めるには、保護されたファイルの規則をルートのポリシーファイルに加え、その規則だけ `reuse` のキーを省きます。

- **例**: `paths` に `**/.claude/**`・`REVIEW.md`・`**/CODEOWNERS`・`**/.gitmodules`・`**/.gitattributes` を挙げ、`nested: inherit` でサブディレクトリーのポリシーファイルの下でも効かせ、`verdict` を `{ claude: comments, seats: 1 }` にしています
- **注意**: `claude: comments` にすると、これらのファイルを変えるプルリクエストには Claude が承認を出しません。規則で作成者を除かない限り、作成者だけで `seats: 1` を満たせます
- **組織のポリシーがある場合**: その組織のポリシーに、`nested: inherit` と `"org:*/REVIEW.md"` のような `org:` のパターンで加えます。リポジトリーのポリシーファイルに加えると、より厳しい組織の規則を置き換えてしまうことがあると警告されています

`reuse` を使う前に確かめる場合の一覧にも、「作成者が承認を得た後に保護されたファイルを編集し、人のレビューなしにマージできる」という項目が加わりました。

**1 つのプルリクエストに効くポリシーファイルの上限も加わりました。** 変えたファイルのディレクトリーとその親のディレクトリーにあるポリシーファイルは、ルートのポリシーファイルを除いて 64 個・合計 1 MiB までです。超えると、チェックが **Action required** になり、**Too many policy files apply; split the change** か **Policy files too large; split the change** と出ることがあります。ディレクトリーごとにプルリクエストを分けるか、ポリシーファイルの数か大きさを減らします。これまでの「リポジトリーのポリシーファイルは 1,024 個・合わせて 8 MiB まで」の行は外れています。ほかの変更は、後述の大幅更新 10 にあります。

- [Claude Approvals ポリシーファイルリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes)
- [Claude Approvals policy file reference - Claude Code Docs (English)](https://code.claude.com/docs/en/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes)
- [Claude Approvals ポリシーファイルリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/approvals-policy#policy-file-size-and-count-limits)
- [Claude Approvals policy file reference - Claude Code Docs (English)](https://code.claude.com/docs/en/approvals-policy#policy-file-size-and-count-limits)

## 5. changelog に v2.1.352 が加わった

**changelog に v2.1.352（2026年12月17日）が加わりました。** Added 16・Changed 17（うち Removed 1）・Improvements 6・Bug fixes 73 の 112 項目です。

**前の版で起きた不具合の修正が 5 つあります**（2.1.349 から 3 つ、2.1.348 と 2.1.333 から 1 つずつ）。主なものは、`/compact` の後に別のサイトを頼むと Claude in Chrome が入力中のページを置き換える問題と、git のリポジトリーであるホームフォルダーの下で git のコマンドが毎回尋ねる問題です。

**ほかに目を引くものは次のとおりです。**

- **`/code-review --stack`**: 積み重ねたブランチとその下のブランチを 1 回でレビューし、指摘をブランチごとにまとめます。`--comment` を付けると、各指摘はそのブランチのプルリクエストに付きます
- **MCP ツールのパラメーター単位のルール**: 設定ファイルで、`mcp__github__create_pull_request(repo:acme*)` のように、MCP ツールの 1 つのパラメーターに効く deny と ask のルールを書けるようになりました
- **`pluginRedirects`**: 組織が、利用者をあるプラグインから、自分たちが管理するマーケットプレイスの検証済みの写しへ移せる管理設定です
- **プロキシのルールの予告**: 独自の証明書か TLS の設定をした Pro・Max・Ultra のセッションでは、一部のモデルへの要求が `/v1/messages/` の下のパスを使うようになりました。2027年1月5日以降は、プロキシか独自の CA の後ろにある有料のサブスクリプションすべてがそうなる予定です。プロキシのルールは `/v1/messages` の前方一致にします
- **breaking な変更**: self-hosted の runner で、ログの文言が変わりました（`may be severed` と `NOT reaching the child` がなくなり、`NOT delivered` か `never acked` を含む `WARNING` の行を見ます）。ワークスペースを信頼した `EnterWorktree` は、サブモジュールや、セッションの開始時になかったリポジトリーを拒みます
- **Removed**: MCP サーバーの実験的な `CLAUDE_CODE_ENABLE_XAA` のサインイン（`claude mcp xaa` など）が外れ、`/mcp` のふつうの OAuth のサインインを使うようになりました

本サマリの方針どおり changelog へのリンクは付けていません。項目の一覧は後述の軽微な更新にあります。

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の差分に新規追加されたページはありません）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Claude apps gateway 設定**](#1-claude-apps-gateway-config-に-govcloud-や設定の確認の手順が載った) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-config#aws-govcloud-us) / [English](https://code.claude.com/docs/en/claude-apps-gateway-config#aws-govcloud-us)):  
  `claude-apps-gateway-config` の 555 行（追加 330・削除 225）。AWS GovCloud (US)・オブジェクトの一覧からのグループの読み取り・IdP へのホスト名での接続の節と、`--check config` が載りました。料金の上書きとテレメトリーの節も分かれています
- [**Claude apps gateway のデプロイと運用**](#2-claude-apps-gateway-deploy-のトラブルシューティングが-6-つの表に分かれた) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#troubleshooting) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#troubleshooting)):  
  `claude-apps-gateway-deploy` の 270 行（追加 176・削除 94）。トラブルシューティングが 6 つの h3 の表に、IdP の設定が 4 つの h3 に分かれ、ロードバランサーの設定と SSRF の防御の節ができました
- [**Champion kit**](#3-champion-kit-の本文が-claudedev-に移った) ([English](https://code.claude.com/docs/en/champion-kit)):  
  `champion-kit` の 184 行（追加 1・削除 183）。本文が外れ、claude.dev の Champion kit へのリンク 1 行になりました
- [**AWS に Claude apps gateway をデプロイする**](#4-claude-apps-gateway-on-aws-の手順と表が整理された) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-on-aws#troubleshooting) / [English](https://code.claude.com/docs/en/claude-apps-gateway-on-aws#troubleshooting)):  
  `claude-apps-gateway-on-aws` の 135 行（追加 77・削除 58）。h3「Container metrics」と「Spend」が外れ、`setup.sh` で入力が要る場面と、推論プロファイルが要るモデルのエラーの行が加わりました
- [**Claude apps gateway の支出上限**](#5-claude-apps-gateway-spend-limits-にグループごとの費用の記録が載った) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-spend-limits#log-spend-by-group) / [English](https://code.claude.com/docs/en/claude-apps-gateway-spend-limits#log-spend-by-group)):  
  `claude-apps-gateway-spend-limits` の 119 行（追加 97・削除 22）。グループごとの費用を記録する h2 と、グループの合計から費用が欠けるときの h3 ができました
- [**Amazon Bedrock、Claude Platform on AWS、Google Cloud、Microsoft Foundry 向け Claude アプリゲートウェイ**](#6-claude-apps-gateway-の説明が短く整理された) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway#prerequisites) / [English](https://code.claude.com/docs/en/claude-apps-gateway#prerequisites)):  
  `claude-apps-gateway` の 115 行（追加 51・削除 64）。説明が短くなり、Postgres の TLS の推奨が `sslmode=verify-full` に、1M のコンテキストの既定のモデルに Haiku 5.5 が加わりました
- [**Claude Desktop での SSH セッション**](#7-desktop-ssh-に離れている間の質問を減らす節ができた) ([日本語](https://code.claude.com/docs/ja/desktop-ssh#reduce-permission-prompts-and-questions) / [English](https://code.claude.com/docs/en/desktop-ssh#reduce-permission-prompts-and-questions)):  
  `desktop-ssh` の 111 行（追加 53・削除 58）。離れている間の許可のプロンプトと質問を減らす h3 ができ、接続の手順と新しいホストの鍵の確かめ方が短くなりました
- [**本番環境へのセルフホスト環境のデプロイ**](#8-self-hosted-environments-deploy-の-auto-モードの手順に注意が加わった) ([日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#update-runners-for-auto-mode) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#update-runners-for-auto-mode)):  
  `self-hosted-environments-deploy` の 61 行（追加 36・削除 25）。auto モードのサーバー側の確認に移る手順に、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を外す場合などが加わりました。停止の時間の説明は整理されています
- [**Google Cloud に Claude apps gateway をデプロイする**](#9-claude-apps-gateway-on-gcp-でリージョンと信頼するプロキシの説明が変わった) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-on-gcp#deploy-the-gateway) / [English](https://code.claude.com/docs/en/claude-apps-gateway-on-gcp#deploy-the-gateway)):  
  `claude-apps-gateway-on-gcp` の 60 行（追加 30・削除 30）。アップストリームの `region` に `global` を選べると書かれ、`trusted_proxies` にロードバランサーか Ingress の IP アドレスも加える形になりました
- [**Claude Approvals ポリシーファイルリファレンス**](#10-approvals-policy-に保護されたファイルの節とプルリクエストごとの上限が加わった) ([日本語](https://code.claude.com/docs/ja/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes) / [English](https://code.claude.com/docs/en/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes)):  
  `approvals-policy` の 59 行（追加 52・削除 7）。ハイライト 4 の節と上限のほか、`pr/approved_by` がボットを数える条件と、作成者が分類器の結果を `error` にできるという警告が加わりました
- [**エンタープライズネットワーク設定**](#11-network-config-に-desktop-のローカルのセッションのプロキシの節ができた) ([日本語](https://code.claude.com/docs/ja/network-config#set-a-proxy-or-no_proxy-for-claude-desktop-local-sessions) / [English](https://code.claude.com/docs/en/network-config#set-a-proxy-or-no_proxy-for-claude-desktop-local-sessions)):  
  `network-config` の 56 行（追加 45・削除 11）。組織が Claude Desktop のローカルのセッションにプロキシか `NO_PROXY` を配る h3 ができました（Claude Desktop v1.44121.0 以降）
- [**iOS シミュレータでアプリをテストする**](#12-desktop-ios-simulator-にサンドボックスを必須にした場合の節ができた) ([日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#keep-simulator-tools-on-with-a-required-sandbox)):  
  `desktop-ios-simulator` の 50 行（追加 46・削除 4）。サンドボックスを必須にした組織で Claude のツールを使い続ける h3 ができ、ツールがオフになる設定ごとの表示が書き分けられました
<!-- light:updated-pages:end -->

## 1. claude-apps-gateway-config に GovCloud や設定の確認の手順が載った

**AWS GovCloud (US) で Amazon Bedrock を使う h5「AWS GovCloud (US)」ができました。** 手順は次のとおりです。

1. アップストリームの `region` を `us-gov-west-1` か `us-gov-east-1` にします
2. `aws bedrock list-inference-profiles --region <region>` で、アカウントにある推論プロファイルを確かめます
3. 使う各モデルを、`upstream_model` に `us-gov.` のプロファイルを入れて `models` に書きます（`name` のないアップストリームなら `bedrock: us-gov.anthropic.claude-sonnet-5` のように）
4. `auto_include_builtin_models: false` にして、書いたモデルだけを出します
5. IAM の権限では、`arn:aws:` を `arn:aws-us-gov:` に、`us.anthropic.*` を `us-gov.anthropic.*` にします
6. `models` に Claude Code の既定のモデルとバックグラウンドのタスク用の Haiku のモデルがなければ、ポリシーを加えます。そのポリシーの `availableModels` に `models` の各エントリーの `id` を挙げ、ポリシーが許すモデルでセッションを始めるようにします

FIPS のエンドポイントを使うには、`AWS_USE_FIPS_ENDPOINT=true` ではモデルへの要求が移らないため、アップストリームの `base_url` を `https://bedrock-runtime-fips.<region>.amazonaws.com` にします。GovCloud の外のアップストリームもあると、開発者の会話全体が知らせなしにそちらへ行くことがあるので、すべてのアップストリームに `groups` の一覧を付け、各開発者のグループが GovCloud の内か外のどちらかだけに当たるようにします（v2.1.314 以降）。

**ほかに加わった設定と節は次のとおりです。**

- **`oidc.groups_jsonpath`**（h4「Read groups from a list of objects」）: IdP がロールをオブジェクトの一覧で送るとき、`groups_claim` の代わりに RFC 9535 の JSONPath の一部（`.name`・`[*]`・`[?@.field=='value']`）でグループを読みます。ゲートウェイの各レプリカに v2.1.331 以降が要り、古いゲートウェイはこのキーがあると起動しません
- **IdP へのホスト名での接続**（h5「Connect to the IdP by hostname」）: プロキシが IP アドレスへの `CONNECT` を拒み、`NO_PROXY` も要るときは、`oidc.use_proxy: true` と `CLAUDE_GATEWAY_IDP_CONNECT_BY_HOSTNAME=1` で IdP のホスト名をそのままプロキシに渡します（v2.1.331 以降）。IdP の URL は `https` にし（`http://` は `ECONNREFUSED_SSRF` で失敗）、Amazon Cognito なら `NO_PROXY` に AWS のホストを完全な名前で書きます。ゲートウェイは解決後のアドレスを確かめなくなるので、プロキシ側で loopback・`0.0.0.0`・リンクローカル・クラウドのメタデータのアドレスを拒むよう警告しています
- **`--check config`**: `claude gateway --config gateway.yaml --check config` で、データベースなしで設定ファイルとポリシーを確かめます（v2.1.334 以降）。参照する `${VAR}` と `${file:/path}` のファイルは用意しておきます
- **料金の上書き**: `pricing.overrides` の行が `cache_write` の代わりに `cache_write_5m` と `cache_write_1h` を取るようになり（古い `cache_write` は設定されていない方を埋めます。v2.1.334 より前は `cache_write` を使います）、Haiku 5.5 の長いプロンプトの料金を `long_prompt` のブロックで書けるようになりました（v2.1.334 以降）。行の当てはめ方は h4「How the meter matches an override row」になっています
- **Google Cloud へのテレメトリー**（h4「Authenticate exports with Google Cloud credentials」）: `forward_to` の宛先の `auth` を `{ google: {} }` にし、`url` を Google の OTLP のホスト `telemetry.googleapis.com`（前に `https://` を付ける）にして、`cloud.region`・`service.instance.id`・`gcp.project_id` を `telemetry.resource_attributes` に設定します（v2.1.284 以降）。テレメトリーの節には、ほかに「Identity attributes in telemetry」「Set telemetry destinations」「Telemetry settings on developer machines」の h4 ができました
- **`policy_mode: layered`**: ゲートウェイ v2.1.321 以降、`managedMcpServers` は名前ごとに足し合わされるので、更新後に利用者が受け取るサーバーとその `headers` の認証情報が増えることがある、と書かれました。拒まれる設定の一覧は h5「Settings that `policy_mode: layered` refuses」になっています
- **Claude Desktop と `allowedProviders`**: `managed-settings.json` で `allowedProviders` を設定すると、Desktop の Cowork と Code タブのセッションも一覧に合う必要があります。ゲートウェイの `code` のキーで設定を受け取る利用者は `"gateway"` とみなされ、そうでない利用者には `"customEndpoint"` とゲートウェイの URL の `ANTHROPIC_BASE_URL` を、claude.ai でサインインした Desktop には `"anthropic"` を加えます

**説明が改められた点もあります。** アップストリームの `auth` に渡したキー・トークン・キーのファイルを替えたら、ゲートウェイを再起動します（`identity_token_file` の新しいトークンは再起動なしで効きます）。これまでは、クラウドの SDK が認証情報を内部で更新するので、クラウドの認証情報を替えても再起動は要らない（静的な Anthropic の API キーとベアラーは起動時に読む）と書かれていました。Bedrock の `bedrock:CountTokens` を許していないと、ゲートウェイか Claude Code が料金のかかるモデルの要求を送って数えることがある、と改められています。Google Cloud の Agent Platform のアップストリームには Workload Identity Federation の行が加わり、Private Service Connect の `base_url` の例は `https://us-east5-aiplatform-<endpoint-name>.p.googleapis.com/v1` になりました。

- [Claude apps gateway 設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-config#aws-govcloud-us)
- [Claude apps gateway configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-config#aws-govcloud-us)
- [Claude apps gateway 設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-config#read-groups-from-a-list-of-objects)
- [Claude apps gateway configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-config#read-groups-from-a-list-of-objects)

## 2. claude-apps-gateway-deploy のトラブルシューティングが 6 つの表に分かれた

**1 つだった症状の表が、場面ごとの 6 つの h3 に分かれました。** 「Login and startup errors」「Boot and database errors」「Sign-in callback and session errors」「Scope, browser, and redirect errors」「Inference and telemetry errors」「Certificate errors」です。加わった行は次のとおりです。

- **`Sign-in was denied in the browser.`**: `/oauth/callback` に「Sign-in could not be completed」と出て、ターミナルにこの文が出たら、ゲートウェイのログか `session.mint` の監査イベントで `token exchange failed` の後の理由を読みます。`user is not a member of an allowed group` なら、開発者を `oidc.allowed_groups` のグループに加えます
- **`must be owner of table`**: Postgres の権限のエラーでこう出たら、データベースのロールをゲートウェイのテーブルの所有者にもします

**IdP の設定は、Okta・Microsoft Entra ID・Google Workspace とリフレッシュトークンの 4 つの h3 に分かれました。** 内容はほぼこれまでどおりです。

**ほかに変わった点は次のとおりです。**

- **ロードバランサーと Ingress**（h3「Configure your load balancer or ingress」）: クライアントのアドレス（`listen.trusted_proxies`）・リダイレクト・アイドルのタイムアウトの 3 点をまとめました。`trusted_proxies` を設定しないと、開発者が 1 つの IP ごとのサインインの上限を共有し、`access_control` と監査イベントにはロードバランサーの IP が使われます
- **複数のゲートウェイ**: Claude Code は `CLAUDE_CONFIG_DIR` のディレクトリーごとに 1 つのゲートウェイのサインインを持つので、ゲートウェイを替える開発者はサインインし直す、と改められました。これまでは、ゲートウェイのホスト名ごとに信頼と認証情報を持つので衝突しない、と書かれていました
- **コンテナーのイメージ**: バイナリーのダウンロード先が `https://downloads.claude.ai/claude-code-releases/<version>/<build>/claude`（`<build>` は `linux-x64` か `linux-arm64`、musl なら `-musl` を付ける）と直接書かれ、`chmod +x claude` の手順が加わりました
- **ログ**: 監査イベントに `spend.metered` が加わり、ログの詳しさを決める `CLAUDE_GATEWAY_LOG_LEVEL` は h4「Set the operational log level」になりました
- **セッションを切る**: 全員にサインインし直させるには、IdP でリフレッシュトークンを取り消してから `session.jwt_secret` を新しい値に替えます。1 人を外すには、IdP でその人を無効にし、リフレッシュトークンを取り消します。これまでは、セッションごとの取り消しはない、と書かれていました
- **Postgres**: TLS は、データベースの証明書にあるホスト名で `sslmode=verify-full` にし、CA の証明書を `NODE_EXTRA_CA_CERTS` のファイルに加える、と書かれました（Google Cloud のガイドの `sslmode=require` は証明書を確かめないと断っています）。テーブルの表に `principal_groups` と `pooled_spend` が加わり、1 人の記録を `DELETE FROM principal_emails` ですぐ消す手順は外れました
- **SSRF の防御**: h4「SSRF guard」になり、既定で loopback と `0.0.0.0` も止めること、IdP にホスト名でつなぐときは確認がプロキシに移ることが書かれました
- **ロールバック**: `admin.billing_group_tag` を外して再デプロイしたら、`session.ttl_hours` が過ぎるのを待ってから v2.1.327 より前に戻します。待たないと、グループを送る要求が `400` で失敗することがあります

- [Claude apps gateway のデプロイと運用 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#troubleshooting)
- [Claude apps gateway deployment and operations - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-deploy#troubleshooting)
- [Claude apps gateway のデプロイと運用 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#configure-your-load-balancer-or-ingress)
- [Claude apps gateway deployment and operations - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-deploy#configure-your-load-balancer-or-ingress)

## 3. champion-kit の本文が claude.dev に移った

**社内で Claude Code を広める技術者向けの手引きだった `champion-kit` の本文が外れました。** 残ったのはページの説明と、「Read the [Champion kit](https://claude.dev/champion-kit/) on claude.dev.」の 1 行です。これまでの h2「The champion role」「Share what you discover」「Be the person people ask」「Grow the circle」「Respond to common concerns」「Quick-reference sheet」と、30 日の進め方などの 10 の h3 はなくなりました。

`llms.txt` のエントリーは残っています。2026年12月18日に確かめると、英語版と日本語版のページの URL はどちらも claude.dev の「Claude Code Champion Kit」のページ（英語）を表示しました。そのため、リンクは英語版だけにしています。

- [Champion kit - Claude Code Docs (English)](https://code.claude.com/docs/en/champion-kit)

## 4. claude-apps-gateway-on-aws の手順と表が整理された

**手順の文が短くなり、注記や長い段落が箇条書きに直されました。** 中身が変わった点は次のとおりです。

- **外れた節**: Container Insights を有効にする h3「Container metrics」と、支出上限を案内する h3「Spend」がなくなりました。ゲートウェイのログの節は、ECS Fargate と EKS で CloudWatch に送る方法の箇条書きになっています
- **`setup.sh` で入力が要る場面**: 最初のデプロイの前に Okta の OIDC のクライアントシークレットと ACM の証明書を用意すること、デプロイ済みのサービスで再実行する前に `DESIRED_COUNT` をタスクの数にすること（しないと 1 に戻る）、AWS の CA の入れ替え後に RDS の証明書のバンドルを消して作り直すことが書かれました
- **トラブルシューティング**: 開発者に `model <id> is not available on bedrock`、ゲートウェイのログに `runs only through an inference profile here` が出る行ができました（ゲートウェイ v2.1.295 より前は `with on-demand throughput` を含む AWS の拒否が出ます）。`models:` で、アップストリームの地域の推論プロファイルの ID（EU のリージョンなら `eu.` など）に対応づけます
- **チームごとの費用**: アプリケーションの推論プロファイルを使う手順が番号付きになり、署名するロールに `application-inference-profile/*` の ARN を呼ぶ権限を与える手順が含まれました。`match: {}` の受け皿がないと、どのポリシーにも当たらない開発者が両方のチームのプロファイルに請求できる、という説明は警告になっています

- [AWS に Claude apps gateway をデプロイする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-on-aws#troubleshooting)
- [Deploy Claude apps gateway on AWS - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-on-aws#troubleshooting)
- [AWS に Claude apps gateway をデプロイする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-on-aws#per-team-with-application-inference-profiles)
- [Deploy Claude apps gateway on AWS - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-on-aws#per-team-with-application-inference-profiles)

## 5. claude-apps-gateway-spend-limits にグループごとの費用の記録が載った

**チームやプロジェクトごとの費用を見る h2「Log spend by group」ができました。** IdP が送るグループを 1 つ選び、メンバーの Claude Code の設定にそのグループを書くと、ゲートウェイが要求のトークン数と費用をそのグループとともに記録します。上限・まとめた予算・振り分けは変わりません。ゲートウェイの各レプリカと開発者のパソコンに v2.1.327 以降が要ります。

1. `gateway.yaml` の `admin:` に `billing_group_tag: team` のような短いラベルを設定して、再デプロイします
2. 開発者に `/login` し直してもらうか、`session.ttl_hours` の間にサインインが更新されるのを待ちます
3. 任意の設定の階層で `attributionProject` にグループを書きます（IdP が送るとおりの綴りと大文字小文字で。Microsoft Entra ID がオブジェクト ID を送るならその ID）
4. ゲートウェイの監査ログの `spend.metered` イベントの `cents` を、`billing_group` ごとに足します。ゲートウェイはイベントを保存しないので、ログの仕組みに残しておきます

グループはゲートウェイのポリシーで `attributionProject` を配って決めることもできます。Claude Desktop の Code タブも合計に入れるなら、ポリシーの `code` のキーに書き、同じ編集で `cli` のブロックをすべて `code` に改めます。Cowork・Chat などの費用は合計から欠けることがあります。

**グループの合計に費用が入らないときの h3「Fix spend missing from a group's total」もできました。** `billing_group` のない `spend.metered` イベントに `billing_group_ignored: true` があれば、要求が名指ししたグループを IdP が送っていません（Microsoft Entra ID は、200 を超えるグループに入っている開発者のグループを省きます）。この欄がなければ、`attributionProject` の設定、v2.1.327 以降か、フォルダーを信頼しているか、`billing_group_tag` の設定前にサインインしていないかを確かめます。

**ほかに変わった点は次のとおりです。**

- **まとめた予算**: グループや組織の上限は 1 人ずつの既定であり、グループ全体の月の予算には、まとめた予算（v2.1.316 以降）を使うと案内されました。上限の決まる順序は番号付きの一覧になっています
- **テーブル**: `principal_groups`（ゲートウェイ v2.1.317 以降。個人情報を含む）と `pooled_spend`（v2.1.316 以降）の行が加わり、1 人の記録を `DELETE FROM principal_emails` ですぐ消す手順は外れました
- **料金の上書き**: `pricing.overrides` の行の料金はプロンプトの長さによらず使われますが、行が `long_prompt` を設定している場合は除く、と加わりました
- **外れた説明**: `<public_url>/protocol` で応答のヘッダーを確かめられるという行（v2.1.227 以降）と、上流のレート制限のヘッダーを取り除くという説明がなくなりました

`llms.txt` のこのページの説明も、「Set limits with an Admin API; the gateway enforces them live.」に短くなっています。

- [Claude apps gateway の支出上限 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-spend-limits#log-spend-by-group)
- [Claude apps gateway spend limits - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-spend-limits#log-spend-by-group)

## 6. claude-apps-gateway の説明が短く整理された

**冒頭の「This page covers」の一覧や、起動の流れの説明などが外れ、全体が短くなりました。** 中身が変わった点は次のとおりです。

- **前提条件**: マネージドの Postgres で勧める TLS が `?sslmode=require` から `?sslmode=verify-full` になりました。クイックスタートの例のコメントも「CA を信頼する」形になり、起動のログの例の `migration 6 applied` は `migration 8 applied` になっています
- **動作の確認**: 開発者がサインインしたら、プロンプトを送ってアップストリームを確かめる、と加わりました（Amazon Bedrock と Agent Platform のインスタンスの認証情報は最初の要求で解決されるため）
- **証明書の入れ替え**: 入れ替えか更新の前に、新しいフィンガープリントを今のものと並べて公開し、変わった後は `/login` でサインインした開発者がもう一度 `/login` する、と書かれました。トークンの応答の `email` でアカウントを確かめる段落（v2.1.275）は外れています
- **サインインを使うセッション**: サインインの後に始まり、同じ保存した認証情報を読むセッションが、ゲートウェイのセッションを使う、と改められました。認証情報は OS のアカウントと `CLAUDE_CONFIG_DIR` のディレクトリーごとに保たれます
- **OS のポリシー**: レジストリーや plist のポリシーを使うなら、同じ内容をポリシーとファイルの両方に書きます。ポリシーはほとんどのキーでファイルを置き換え、Windows ではレジストリーを読めないときにファイルを使うことがあります
- **1M のコンテキスト**: 既定で 1M の枠を使うモデルに Haiku 5.5 が加わりました。テレメトリーの指標の説明からはレイテンシーが外れ、ログとトレースにはプロンプトと応答も含まれうる、と書かれています

- [Amazon Bedrock、Claude Platform on AWS、Google Cloud、Microsoft Foundry 向け Claude アプリゲートウェイ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway#prerequisites)
- [Claude apps gateway for Amazon Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway#prerequisites)
- [Amazon Bedrock、Claude Platform on AWS、Google Cloud、Microsoft Foundry 向け Claude アプリゲートウェイ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway#connect-developers)
- [Claude apps gateway for Amazon Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway#connect-developers)

## 7. desktop-ssh に離れている間の質問を減らす節ができた

**h3「Reduce permission prompts and questions」ができました。** Claude はどの許可モードでも質問のために止まることがあるので、離れている間に尋ねる回数を減らす方法を 2 つ挙げています。

- **許す操作を増やす**: Auto モードを選ぶか、リモートマシンの `~/.claude/settings.json` に allow のルールを加えます
- **承認が要る操作を拒ませる**: セッションを始める前に、リモートマシンの `~/.claude/settings.json` で `permissions.denyInsteadOfPrompting` を `true` にします（リモートマシンに v2.1.319 以降）。戻ったら外します。外すまでは、承認が要る操作を拒み、質問と計画のツールも使いません

これまでこの内容は、h3「Prepare a task before you disconnect」の箇条書きにありました。その一覧は、Desktop の更新・worktree・フォルダーの制限・ワークフロー・ログインノードの 5 つになっています。

**接続の手順と説明は短くなりました。**

- **SSH host の欄**: `~/.ssh/config` の名前、`user@hostname`、ポート・ユーザー・鍵のファイルだけを指定する `ssh` のコマンドの 3 つを箇条書きにしました。接続を加える手順から **Worktree folder** の欄の説明が外れ、worktree の場所は接続の設定で決める番号付きの手順になっています
- **新しいホストの鍵の確認**: 3 つの手順が 1 段落と警告にまとまりました
- **要件の表**: SSH サーバーの行が「SFTP enabled」だけになり、SFTP がないとできないことの説明が外れました
- **Windows の組み込みの SSH クライアント**: Microsoft Store から入れた場合などに使う、という書き方になり、OpenSSH 9.4 の条件の記述が外れました

- [Claude Desktop での SSH セッション - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh#reduce-permission-prompts-and-questions)
- [SSH sessions in Claude Desktop - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh#reduce-permission-prompts-and-questions)

## 8. self-hosted-environments-deploy の auto モードの手順に注意が加わった

**runner を auto モードのサーバー側の確認に移す手順（h3「Update runners for auto mode」）に、2 つの注意が加わりました。**

- **`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`**: セッションが Anthropic API を直接か `HTTPS_PROXY` 経由で呼ぶなら、プロキシがベータ機能を受け入れるようになった時点でこの変数を外します。そこでは `CLAUDE_CODE_AUTO_MODE_SERVER=1` がこの変数を上書きしないためです
- **runner のログ**: runner が `Claude Code started without` を記録したら、その助言に従います

リポジトリーの接続の設定を runner に写す手順は、確認がサーバーに移った後は、リポジトリーの Claude Code の設定だけにある接続の設定を auto モードが使えない、という説明になりました。

**停止の時間の説明は整理されました。** `--drain-wait-sec` を先に決めてから停止のタイムアウトを決める順序が示され、`--defer-shutdown-max-min` の場合は「Size the stop timeout」の節を見る形になっています。drain の間も runner が Anthropic へのポーリングを続ける理由と、停止のタイムアウトに間に合わなかった runner は登録を外さないので、セッションが割り当て直されるまで数分かかるという説明は外れました。保持のファイルとスーパーバイザーの再起動の待ち時間の説明も、言い回しが改められています。

- [本番環境へのセルフホスト環境のデプロイ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/self-hosted-environments-deploy#update-runners-for-auto-mode)
- [Deploy self-hosted environments to production - Claude Code Docs (English)](https://code.claude.com/docs/en/self-hosted-environments-deploy#update-runners-for-auto-mode)

## 9. claude-apps-gateway-on-gcp でリージョンと信頼するプロキシの説明が変わった

**Agent Platform のアップストリームの `region` は、`global` か、開発者が使う各モデルを提供するリージョンにする、と書かれました。** これまでは、`$REGION` と同じにする、Model Garden でモデルが公開されたリージョンにする、と書かれていました。例のコメントも「モデルを提供するリージョンか global」になっています。

**`trusted_proxies` には、ロードバランサーか Ingress の IP アドレスも加えます。** 内部の Application Load Balancer なら `169.254.0.0/16`・プロキシ専用のサブネットの CIDR・ロードバランサーの IP、GKE の内部の Ingress（`gce-internal`）ならサブネットの CIDR と Ingress の IP です。ロードバランサーか Ingress には内部の IP アドレスを予約して使い、クラス `gce` の外部の Ingress は公開のアドレスになるので `/login` が拒む、と書かれています。

そのほか、デプロイの道筋ごとに要る API の一覧と、SSRF の防御に触れた一文が外れ、参考のデプロイの資材の既定の説明が短くなりました。

- [Google Cloud に Claude apps gateway をデプロイする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-on-gcp#deploy-the-gateway)
- [Deploy Claude apps gateway on Google Cloud - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-on-gcp#deploy-the-gateway)

## 10. approvals-policy に保護されたファイルの節とプルリクエストごとの上限が加わった

**中身はハイライト 4 のとおりで、ほかに次の点が変わりました。**

- **`if` を持つ規則**: `if` のキーを付けた規則には、同じファイルに `verdict` を持ち `if` のない 2 つ目の規則を加える、という説明が事実（fact）の表の後に移り、50 を超えるファイルを変えるなら 2 人、それより小さければ 1 人とする例が加わりました
- **`pr/approved_by`**: 作成者と Claude を除く、書き込み権限のあるアカウントの承認になりました。ボットは、条件の右辺の人の一覧に含まれるときだけ数えます（これまでは、作成者とボットは含まれないと書かれていました）
- **`pr/diff_lines`**: 画像のようなバイナリーのファイルが 1 つあるだけで、どんな数も超えうると加わりました
- **分類器の結果**: プルリクエストの作成者は、`fail` のような答えの後でも、分類器の結果を `error` か `incomplete` にできる、という警告が加わりました
- **チェックの結果**: 変えたファイルを対象とするすべての規則で `if` が偽で、そのファイルが保護されていなければ、チェックは **No rule applies to "src/app.go"** のような題で失敗する、と書き分けられました
- **例の文言**: `.claude` のフォルダーの規則の `purpose` が「A change in a .claude folder takes two people.」になりました（`approvals-setup` の例も同じ）

- [Claude Approvals ポリシーファイルリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes)
- [Claude Approvals policy file reference - Claude Code Docs (English)](https://code.claude.com/docs/en/approvals-policy#stop-reusing-approvals-after-a-protected-file-changes)

## 11. network-config に Desktop のローカルのセッションのプロキシの節ができた

**h3「Set a proxy or `NO_PROXY` for Claude Desktop local sessions」ができました。** 組織の Code タブのローカルのセッションにプロキシの変数を配るには、MDM かファイルで配る Claude Code の管理設定の `env` に書きます。開発者には Claude Desktop v1.44121.0 以降が要ります。

- **既定の動き**: Desktop は OS やプロキシの自動設定（PAC）のファイルなど自分のプロキシの設定を読み、モデルの要求先のホストに使う HTTP か HTTPS のプロキシを 1 つだけ、ローカルのセッションに渡します
- **変える場合**: 一部のホストだけプロキシを通さないなら `NO_PROXY` だけを、プロキシのアドレスを変えるなら `HTTPS_PROXY`・`HTTP_PROXY`・`NO_PROXY` を配ります。アドレスを配るときは、`localhost`・`127.0.0.1`・`::1`・`.local` を `NO_PROXY` に残します
- **注意**: まだ Claude Code の管理設定がないパソコンでは `parentSettingsBehavior` も `"merge"` にします。Windows で管理設定のファイルを作ると、許可するまで WSL のセッションが使えなくなります
- **反映と確認**: 開発者に Claude Desktop を終了して開き直し、新しいローカルのセッションを始めてもらいます。Desktop のログの `main.log` で `env from Claude Code managed settings` を探すと、読み込んだ変数の名前が出ています

**h2「Network variables in cloud and Claude Desktop sessions」の Desktop の説明も改められました。** 設定する場所の一覧は、claude.ai でサインインしたローカル・SSH・WSL のセッション（どの設定ファイルでもよい）、他社のプロバイダーの Code タブ（管理設定か `~/.claude/settings.json`、v2.1.217 以降）、手元の Cowork（管理設定、v2.1.217 以降）の 3 つになりました。組織が配ったプロキシの変数を保存したローカルの環境にも加えた場合は、組織の値が使われる、と加わっています。無視したキーをデバッグログに残すという行と、`CLAUDE_CODE_OAUTH_SCOPES` は設定できないという一文は外れました。

- [エンタープライズネットワーク設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/network-config#set-a-proxy-or-no_proxy-for-claude-desktop-local-sessions)
- [Enterprise network configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/network-config#set-a-proxy-or-no_proxy-for-claude-desktop-local-sessions)

## 12. desktop-ios-simulator にサンドボックスを必須にした場合の節ができた

**中身はハイライト 2 のとおりです。** h3「Turn off simulator access」では、ツールがオフになる設定ごとに、ペインに出る文と、ツールを戻す方法（管理者にサンドボックスの必須・`allowedWorkspaceFolders`・`disableMobileSimulatorTools` のどれかを外してもらうか、管理者なら h3「Keep simulator tools on with a required sandbox」に従う）が書き分けられました。

- [iOS シミュレータでアプリをテストする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ios-simulator#turn-off-simulator-access)
- [Test iOS apps in the simulator - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ios-simulator#turn-off-simulator-access)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間の取り込みは `d66b5c1` の 1 回です。内容が変わったのは **58 ページ**（changelog を含む）で、新しいページはありません。以下は、大幅更新の 12 ページを除くページの変更と、changelog に加わった **v2.1.352（2026年12月17日、112 項目。Added 16・Changed 17（うち Removed 1）・Improvements 6・Bug fixes 73）** です。リリースが 1 つだけなので、changelog の各項目には版を併記していません。新着情報（whats-new）のページはありません。

**新機能**

- **クラウド環境のセットアップスクリプトで API キーを使えるようになった**（`cloud-environments` の h3「Use an API key in a setup script」）。呼び出すホストにネットワークのシークレットを加え、コマンドの前に `with-network-secrets` を付けると、`npm` や `curl` のように `HTTPS_PROXY` に従うコマンドの HTTPS の要求にシークレットが付きます。そのコマンドと、パッケージのインストールスクリプトのように、そこから始まるプログラムは、環境のどのシークレットとセッションの GitHub のアクセスも使えると警告されています。スクリプトに `with-network-secrets` があると、新しいセッションごとにスクリプトがまた走ることがあります。シークレットを付けない要求の一覧からは「セットアップスクリプトの要求」が外れ、ほかの組織の API キーを許す設定の名前は **Allow API keys and sign-ins from any organization** になりました — [日本語](https://code.claude.com/docs/ja/cloud-environments#use-an-api-key-in-a-setup-script) / [English](https://code.claude.com/docs/en/cloud-environments#use-an-api-key-in-a-setup-script)
- **claude.ai のチャットを Code タブに移せるようになった**（`desktop` の h3「Move a chat to Claude Code」、少しずつ展開中）。サイドバーのチャットを右クリックして **Move to Claude Code** を選ぶと、新しいローカルのセッションが開き、元のチャットはアーカイブされます（セッションのメニューの **Move back to Chat** で戻せます）。ローカルのセッションのプロンプト欄で `@` を打ってチャットを選ぶと、チャットを残したまま加えられます。Claude Code はチャットの写しをパソコンに保存し、チャットを消しても写しは残ります — [日本語](https://code.claude.com/docs/ja/desktop#move-a-chat-to-claude-code) / [English](https://code.claude.com/docs/en/desktop#move-a-chat-to-claude-code)
- **古い暗号化方式の SSH サーバーへの対処の h3 ができた**（`desktop-ssh-troubleshooting`）。`Claude may stop connecting to <host>` の警告か `Incompatible SSH server` のエラーが出たら、**Details** か **View details** で方式を確かめます。鍵交換なら OpenSSH を更新するか `KexAlgorithms` に `ecdh-sha2-nistp521` を加え、`ssh-dss` の鍵なら Ed25519 の鍵を作り直します — [日本語](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#old-ssh-encryption-methods) / [English](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#old-ssh-encryption-methods)
- **使用量のデータから auto モードの分類器の要求を探す h2 ができた**（`auto-mode-classifier-billing`）。API キー・クラウドのアカウント・Enterprise の `/login` では、v2.1.326 以降、`/usage` と OpenTelemetry の合計に Claude Code 自身の分類器の要求が入ります。`/usage` では分類器のモデル（既定は Claude Sonnet 5）の行、コストとトークンのメトリクスでは `query_source` が `"auxiliary"`、`api_request` イベントでは `"auto_mode"`（v2.1.349 以降）で探します。`monitoring-usage` のコストのカウンターにも、アップグレード後に合計が増えうると書かれました — [日本語](https://code.claude.com/docs/ja/auto-mode-classifier-billing#find-classifier-requests-in-your-usage-data) / [English](https://code.claude.com/docs/en/auto-mode-classifier-billing#find-classifier-requests-in-your-usage-data)
- **アカウントが使えないモデルからの切り替えの h4 ができた**（`model-config` の h4「When a model is not available to your account」）。`Switched to <fallback> because <model> is not available` は、Anthropic API・Amazon Bedrock・Agent Platform・Microsoft Foundry がモデルを拒んだため、別のモデルでやり直したことを示します。失敗させたいなら `CLAUDE_CODE_DISABLE_MODEL_ACCESS_FALLBACK=1` を設定し、設定したチェーンを外します。Amazon Bedrock・Agent Platform・Microsoft Foundry では、v2.1.312 以降、`team-prod` のような Claude Code が知らないデプロイの名前も、自動のフォールバックの元になります。LLM ゲートウェイが独自の文言で `400` か `402` を返しても切り替わることがあり、`errors` の早見表と `env-vars` の説明もこれに合わせて改められました — [日本語](https://code.claude.com/docs/ja/model-config#when-a-model-is-not-available-to-your-account) / [English](https://code.claude.com/docs/en/model-config#when-a-model-is-not-available-to-your-account)
- **フックが受け継ぐ環境変数の h4 ができた**（`hooks` の h4「Environment variables a hook inherits」）。Claude Code は、`OTEL_*` のエクスポーターの変数と `CLAUDE_CODE_OAUTH_TOKEN` をフックの環境から外します（一部の Anthropic の公式プラグインのフックは `ANTHROPIC_AUTH_TOKEN` として受け取ります）。`$CLAUDE_MODEL` という変数はない、という一文は外れました。`StopFailure` の `cloud_credential_error` は、Azure の認証情報では v2.1.317 以降が要ります — [日本語](https://code.claude.com/docs/ja/hooks#environment-variables-a-hook-inherits) / [English](https://code.claude.com/docs/en/hooks#environment-variables-a-hook-inherits)
- **Anthropic が保存した手元のセッションの写しを消せるようになった**（`data-usage`）。claude.ai の **Settings** で **Delete sessions stored by Anthropic** を探して **Delete** を選ぶと、自分のパソコンで claude.ai のアカウントで走らせたセッションの写しの削除を頼めます。Remote Control のための写しは、クラウドのセッションと同じように消します — [日本語](https://code.claude.com/docs/ja/data-usage#data-retention) / [English](https://code.claude.com/docs/en/data-usage#data-retention)
- **Agent SDK の結果が失敗かどうかを `is_error` で見分けるようになった**（`agent-sdk/agent-loop`・`agent-sdk/typescript`・`headless`）。サインインの失敗やレート制限のような API の要求の失敗で終わると、`subtype` は `success` のまま `is_error` が `true` になり、`result` にはエラーの文が入ります（空のこともあります）。例のコードも `is_error` を先に確かめる形になりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/agent-loop#handle-the-result) / [English](https://code.claude.com/docs/en/agent-sdk/agent-loop#handle-the-result)
- **Agent SDK の `TaskCreate` の結果に `description` が加わった**（`agent-sdk/python`・`agent-sdk/typescript`・`agent-sdk/todo-tracking`）。Claude Code が保存したタスクの説明で、Python Agent SDK 0.2.177 以降、`cli_path` を設定するなら Claude Code v2.1.317 以降が要ります。ないときは、ストリームの `tool_use` の入力を使います。TypeScript の `cloud_credential_error` は Azure の認証情報も含むようになりました（Azure は v2.1.317 以降） — [日本語](https://code.claude.com/docs/ja/agent-sdk/python#taskcreate) / [English](https://code.claude.com/docs/en/agent-sdk/python#taskcreate)
- **`modelPricing` で 5 分と 1 時間のキャッシュの書き込みの料金を分けられるようになった**（`settings-reference`・`costs`）。`overrides` の行が `cacheWrite` の代わりに `cacheWrite5m` と `cacheWrite1h` を取り（古い `cacheWrite` は設定されていない方を埋めます）、Haiku 5.5 の長いプロンプトの料金を `longPrompt` で書けます（どちらも v2.1.334 以降）。`costs` の手順も、設定を書く・管理設定で配る・読み込まれたか確かめる、の 3 つに整理されました — [日本語](https://code.claude.com/docs/ja/settings-reference#fields-for-modelpricing) / [English](https://code.claude.com/docs/en/settings-reference#fields-for-modelpricing)
- Added: `/code-review --stack`。積み重ねたブランチとその下のブランチを 1 回でレビューし、指摘をブランチごとにまとめます。`--comment` を付けると、各指摘はそのブランチのプルリクエストに付きます
- Added: 設定ファイルで、`mcp__github__create_pull_request(repo:acme*)` のように MCP ツールの 1 つのパラメーターに効く deny と ask のルール
- Added: 管理設定の `pluginRedirects`。組織が、利用者をあるプラグインから、自分たちが管理するマーケットプレイスの検証済みの写しへ移せます。有効かどうかと秘密でないオプションは引き継がれます
- Added: `/diff` のタブ。`/add-dir` で加えたものなど、セッションのリポジトリーごとに分かれます。複数のリポジトリーを含むフォルダーで始めたセッションでも `/diff` を使えます
- Added: `sandbox.network.allowLocalPorts`。macOS のサンドボックスのコマンドが、特定の localhost のポートにつなげるようにします
- Added: Claude Models on Google Cloud (Anthropic managed) の fast mode（`/fast`）。Claude Desktop を除き、Opus 5.5 と最新の Fable で使え、拒まれたら標準の速度に戻ります（詳細はハイライト 3 参照）
- Added: `OTEL_LOG_TOOL_NAMES`。OpenTelemetry のツール・`skill_activated`・`plugin_loaded` のイベントに、ツールの入力は含めずに MCP・スキル・プラグインの名前を記録します
- Added: `/claude-api` スキルの Rust。Rust のプロジェクトでは、cURL を勧める代わりに Anthropic SDK for Rust を使います
- Added: `CLAUDE_CONFIG_DIR` が `~` で始まるときの起動時の警告。`~` は展開されないので、プロジェクトごとに別の設定フォルダーができてしまいます
- Added: `/doctor` と `claude doctor` の警告。macOS のファイル監視のサービスがメモリーを使いすぎているときと、起動ファイルなしでもシェルの起動が遅いときに出ます
- Self-hosted runner: Added: ログの警告。壊れた `managed-mcp.json`、不正な管理設定、`settings.json` の `mcpServers`（そこでは無視されます）、ホストの MCP サーバーが失敗するかサインインを求めるときに出ます
- [VSCode] Added: サインインが切れる前の 3 日間に出る警告と、サインインし直すリンク
- [Claude Code on the web] Added: クラウドのセッションに選んだ GitHub のリポジトリーに、自分の GitHub アカウントがアクセスか push をできないかもしれないときの警告
- [Claude Code on the web] Added: 一部の Team と Enterprise のメンバー向けの、クラウドのセッションの設定の GitHub の手順の「Skip for now」ボタン。これまでは GitHub をつながないと先に進めませんでした
- [Claude Tag] Added: Slack での effort の指定。`!effort xhigh` のように `!effort` とレベルを付けて Claude をメンションすると、そのスレッドでどれだけ力を入れるかが決まります
- [Claude Tag] Added: アクセスバンドルの許可するドメインのパスのパターン。管理者がドメインの一部のパスだけを許せます

**機能改善**

- **Claude Approvals の周辺のページの手直し**（`approvals-classifiers`・`approvals-setup`・`approvals-github-rules`・`approvals-troubleshooting`・`approvals-pull-requests`・`admin-setup`）。分類器が読めるものにコミットメッセージが加わり、コミットメッセージを読んだ実行の後はどの push でも次の実行が始まりうると書かれました。チェックを必須にするのは、既定のブランチにルートのポリシーファイルがあるか、組織のポリシーの規則が当たるリポジトリーだけにします（ほかでは必須のチェックがマージを止めうる）。別の設定リポジトリーを選ぶか組織のポリシーをオフにできるのは、Claude の組織の Owner だけになりました（これまでは Admin か Owner）。GitHub のアカウントのリンクを外す前に、そのリポジトリーで Approvals をオフにするよう加わっています — [日本語](https://code.claude.com/docs/ja/approvals-classifiers#what-a-classifier-run-can-read-and-change) / [English](https://code.claude.com/docs/en/approvals-classifiers#what-a-classifier-run-can-read-and-change)
- **リポジトリーの API キーでサーバー管理の設定が外れうると載った**（`server-managed-settings`・`managed-settings`・`permissions`）。リポジトリーの `.claude/settings.json` の `env` に Console の組織の `ANTHROPIC_API_KEY` があると、セッションがそれまでのサーバー管理の設定を使わなくなることがあります。防ぐには、デバイスの管理で `forceLoginOrgUUID` か `forceLoginMethod` を配ります。`permissions` の管理設定の段落も、開発者が一部の値を変えたり足したりできること、サーバー管理の設定はクライアント側の制御であることを述べる形になりました — [日本語](https://code.claude.com/docs/ja/server-managed-settings#security-considerations) / [English](https://code.claude.com/docs/en/server-managed-settings#security-considerations)
- **ゲートウェイのサインインだけを使う条件が箇条書きになった**（`authentication`）。ターミナルか IDE から始めること、管理設定が `forceLoginMethod` を `"gateway"` にするか `forceLoginGatewayUrl` を設定していること、変数でクラウドのプロバイダーを選んでいないこと、の 3 つです。他社のクラウドでチームを設定する 3 つの手順は 1 段落になりました — [日本語](https://code.claude.com/docs/ja/authentication#authentication-precedence) / [English](https://code.claude.com/docs/en/authentication#authentication-precedence)
- **フックや Bash のコマンドの中の `claude -p` の認証の説明が加わった**（`env-vars`）。そうした `claude -p` は、環境のスクラブをオフにしていても `CLAUDE_CODE_OAUTH_TOKEN` を受け継がないので、`Not logged in` で失敗するなら、そのフックかコマンドで `ANTHROPIC_API_KEY` のような認証情報を設定します — [日本語](https://code.claude.com/docs/ja/env-vars#what-the-subprocess-environment-scrub-removes) / [English](https://code.claude.com/docs/en/env-vars#what-the-subprocess-environment-scrub-removes)
- **トレースの文脈を渡す先の説明が改められた**（`monitoring-usage`・`env-vars`）。`traceparent` は、Anthropic API と、`ANTHROPIC_AWS_BASE_URL` を設定していない Claude Platform on AWS への会話とサブエージェントの要求に付きます。Amazon Bedrock・Agent Platform・Microsoft Foundry などでは `CLAUDE_CODE_PROPAGATE_TRACEPARENT=1` で付けます。`TRACEPARENT` を受け取るローカルのコマンドに、ステータスラインのコマンドも挙がりました。ツールのスパンの表から `result_tokens` が外れています — [日本語](https://code.claude.com/docs/ja/monitoring-usage#traces-beta) / [English](https://code.claude.com/docs/en/monitoring-usage#traces-beta)
- **管理されたポリシーの設定を読めないときの対処が書き分けられた**（`errors` の「Unable to read managed policy settings」）。`Reading them timed out` か `The read did not finish` ならやり直し、続くなら管理者に連絡します。macOS では、正しいプロファイルでも `plutil timed out after 5 seconds` が出ることがあります。v2.1.321 より前は、`plutil did not finish converting it` が時間切れを意味することがあり、v2.1.321 以降は原因を示し、時間切れの後にもう一度読みます。作業ディレクトリーの外への書き込みを止めるメッセージは、「設定を外して Claude Code を再起動する」で終わるようになりました（v2.1.347 より前は「remove that setting」で終わります） — [日本語](https://code.claude.com/docs/ja/errors#unable-to-read-managed-policy-settings) / [English](https://code.claude.com/docs/en/errors#unable-to-read-managed-policy-settings)
- **圧縮の後に戻るファイルの説明が変わった**（`context-window`）。v2.1.345 以降、Claude は最近変えた最大 5 つのファイルのパスだけを受け取り、必要なら読み直します（これまでは、ファイルの中身かパスを受け取ると書かれていました）。`/compact` の後の例も 17,095 トークンから 10,195 トークンになっています — [日本語](https://code.claude.com/docs/ja/context-window#what-survives-compaction) / [English](https://code.claude.com/docs/en/context-window#what-survives-compaction)
- **重要なパスの削除の扱いが書き分けられた**（`permission-modes`）。`auto` モードでは、許可のプロンプトを出せないとき（ターミナルの外、プロセス内のチームメイト、バックグラウンドで始めたサブエージェントなど）に拒みます。`bypassPermissions` では、そうしたチームメイトとサブエージェントのプロンプトにカウントダウンが付きません — [日本語](https://code.claude.com/docs/ja/permission-modes#critical-path-removals-in-each-permission-mode) / [English](https://code.claude.com/docs/en/permission-modes#critical-path-removals-in-each-permission-mode)
- **Claude apps gateway でのバックグラウンドのタスクのモデルが改められた**（`llm-gateway-protocol`）。既定の Haiku のモデルを使い、`availableModels` が既定の Haiku を省くか `deniedModels` に挙げているときはメインのモデルを使います。v2.1.295 より前はメインのモデルでした — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#requests-and-defaults-by-connection-method) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#requests-and-defaults-by-connection-method)
- **auto モードの拒否を allow のルールで直す例が加わった**（`auto-mode-config`）。「Deploying `my-app` to staging is allowed」のような `autoMode.allow` の項目を、分類器が読む設定（ふつうは `~/.claude/settings.json`）に書き、組み込みの規則を残すなら `"$defaults"` も入れます。プロジェクトの `CLAUDE.md` や自動メモリーがすでに許していても、分類器はそれを承認とみなさないことがあるので、項目を加えます — [日本語](https://code.claude.com/docs/ja/auto-mode-config#fix-a-policy-denial) / [English](https://code.claude.com/docs/en/auto-mode-config#fix-a-policy-denial)
- **`disableRemoteControl` を社員のパソコンだけに配ったときの注意が加わった**（`settings-reference`）。Desktop の SSH のセッションでは Claude Code がリモートマシンで走り、そのマシンの設定を読むので、Remote Control につながることがあります。`fallbackModel` の説明からは、チェーンがないときの動きの一文が外れました — [日本語](https://code.claude.com/docs/ja/settings-reference#disableremotecontrol) / [English](https://code.claude.com/docs/en/settings-reference#disableremotecontrol)
- **Agent Platform の設定の手直し**（`google-vertex-ai`）。`ANTHROPIC_VERTEX_BASE_URL` の例が `https://aiplatform.googleapis.com/v1` になり、`ENABLE_TOOL_SEARCH=false` の一文と、専用の GCP のプロジェクトを勧める注記が外れました — [日本語](https://code.claude.com/docs/ja/google-vertex-ai) / [English](https://code.claude.com/docs/en/google-vertex-ai)
- Changed: Claude apps gateway の既定のモデルの更新。古い Opus か Sonnet にとどまるには、`ANTHROPIC_DEFAULT_OPUS_MODEL` か `ANTHROPIC_DEFAULT_SONNET_MODEL` を設定します
- Changed: `claude -p` と VS Code の `/code-review`。Opus 5.5 と Fable で effort が max 未満なら、見落としたバグを探し、軽微な指摘を隠します。`--include-nits` か `--include-pre-existing` で表示します
- Changed: auto モードの再帰的な削除。安全確認が問題とした削除は、ask のルールが当てはまっていても止めます（止めたコマンドを許せる場面でのこと）。やり直しを許すと、そのルールのプロンプトが開きます
- Changed: フルスクリーンのスクロールの加速。Terminal.app・Ghostty・Rex では既定でオフになりました。戻すには `wheelScrollAccelerationEnabled` を `true` にします
- Changed: 1 分を超えて走っているコマンド。サブエージェントからメッセージがあるとバックグラウンドへ移ります。Bedrock・Vertex・Foundry か、テレメトリーがオフのときのことで、`claude -p` と self-hosted の runner は除きます
- Changed: `PostToolUse` フック。この方法で移ったコマンドについては、出力のない成功を受け取ります。`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` で避けられますが、バックグラウンドのタスクがすべてオフになります
- Changed: 独自の証明書か TLS の設定をした Pro・Max・Ultra のセッション。一部のモデルへの要求が `/v1/messages/` の下のパスを使います。プロキシのルールは `/v1/messages` の前方一致にします
- Changed（予告。2027年1月5日以降）: プロキシか独自の CA の後ろにある有料のサブスクリプションすべてで、一部の要求が `/v1/messages/` の下のパスに送られます。プロキシのルールは `/v1/messages` の前方一致にします
- Changed: Remote Control・VS Code・Claude Desktop のセッションの MCP サーバーのイベントの購読。30 分で終わらなくなりました
- Changed: `claude remote-control` と `claude ultrareview` のフォルダーを信頼するかの質問。No から始まるメニューになりました
- Changed: `claude plugin list --json`。プラグインの `.mcpb` か `.dxt` のサーバーにも、ほかのプラグインのサーバーと同じく `${user_config.*}` のプレースホルダーを示します
- Changed: Artifact ツール。公開できるページとファイルの大きさが 23 MiB から 32 MiB になりました
- Changed: 他社のプロバイダーの Claude Desktop の Claude タブの自動圧縮。Sonnet 5.5 と Haiku 5.5 では 500K の枠になりました（これまでは 1M）。管理者は `autoCompactWindow` で変えられます
- Removed: MCP サーバーの実験的な `CLAUDE_CODE_ENABLE_XAA` のサインイン（`claude mcp xaa`・`--xaa`・`oauth.xaa`・`xaaIdp`）。これらのサーバーは `/mcp` のふつうの OAuth のサインインを使います
- Self-hosted runner: Changed: （breaking）ログの文言。`may be severed` と `NOT reaching the child` がなくなったので、`NOT delivered` か `never acked` を含む `WARNING` の行を見るようアラートを直します
- Self-hosted runner: Changed: （breaking）ワークスペースを信頼した `EnterWorktree`。サブモジュールや、セッションの開始時になかったリポジトリーを拒みます。`cd` を使うか、ラッパーに `--add-dir <path>` を加えます
- [Claude Code on the web] Changed: 組織がモデルをオフにしたスケジュールタスク。たとえば Sonnet のタスクは、Opus に切り替わらず、ふつうは許された最新の Sonnet で走ります
- Improved: 最近の macOS での信頼性。ターミナルに文字を貼ると、システムがセッションを終わらせることがありました
- Improved: Claude apps gateway の後ろの `/model`。ゲートウェイが提供する Opus・Sonnet・Haiku の版を示します
- Improved: `/mcp`。承認待ちか拒否されたプロジェクトの `.mcp.json` のサーバーを、それぞれの対処とともに一覧します
- Improved: Bedrock・Vertex・Foundry・ゲートウェイの auto モード。サブエージェントの操作の安全確認が、最近のメッセージを読むようになりました
- Improved: macOS と Linux のサンドボックスの Node の `fetch` と `https`。許可したホストに届かないとき、`NODE_USE_ENV_PROXY=1` でやり直すよう Claude に伝え、サンドボックスの自動許可もそれを受け入れます
- Windows: Improved: Grep と Glob の速さ。1 つの検索プロセスを使い回します（Bedrock・Vertex・Foundry でも）。やめるには、`rg` を `PATH` に置いて `USE_BUILTIN_RIPGREP=0` を設定します

**バグ修正**

- `/compact` の後に別のサイトを頼むと、Claude in Chrome が入力中のページを前より頻繁に置き換える問題を修正（2.1.349 で起きた不具合）
- git のリポジトリーであるホームフォルダーの下で、git のコマンドが毎回尋ねる問題を修正。プロンプトに、そのリポジトリーを信頼して質問を終わらせるコマンドが出ます（2.1.349 で起きた不具合）
- `CLAUDE_CODE_SHELL` がふつうの `sh` を起動するラッパーのスクリプトのとき、Bash の出力に `builtin: not found` の行が出る問題を修正（2.1.348 で起きた不具合）
- `X=1; ls` のようなシェルの変数を設定する Bash のコマンドが、セッションの初めに短い間許可を求める（`-p` では拒まれる）問題を修正（2.1.333 で起きた不具合）
- ダウンロードが途中で切れたとき、npm の更新が、動いていた Claude Code を起動しないものに置き換える問題を修正
- ヘッドレス・SDK・クラウドのセッションが、空のメッセージやバックグラウンドのジョブの報告の後などに再開すると、前の会話を失う問題を修正
- Claude の作業中に `/clear` の後に送ったメッセージが失われる問題を修正
- コマンドか編集が始まった後に Esc を押すと、拒否されたと Claude に伝わり、同じ作業を 2 回することがある問題を修正
- ワークフローのエージェントが、使用量の上限のリセット後か、ワークフローを再開したときに最初からやり直す問題を修正。止まったところから続けられるようになりました
- `claude -p` の結果が Claude の答えの最後の部分だけになるか、返答が thinking で終わると空になる問題を修正（anthropics/claude-code#117290、anthropics/claude-code#117229）
- worktree を消すと、その中にマウントしたディスクかフォルダーのファイルも消える問題を修正（Linux と WSL）
- `claude purge` が、`my-app` を消すときの `my_app` のように、似たパスの別のプロジェクトのセッションを消す問題を修正。2 つが共有するメモリーは引き続き消えます
- `←`・`/background`・終了のダイアログでセッションをバックグラウンドに移すと、ディスクに保存していない会話が失われる問題を修正。セッションは開いたままになり、理由を示します
- `claude --bg --resume <id>` で作ったバックグラウンドの写しが、最初のターンの前に再起動すると会話を失う問題を修正
- Bedrock・Vertex・Foundry・ゲートウェイと、テレメトリーがオフのときに、とても長いメッセージが 1 つあるとその後のメッセージがすべて「Prompt is too long」で失敗する問題を修正
- 圧縮のたびにすべてのツールの呼び出しの一覧を保存していたため、とても長いセッションのトランスクリプトが数 GB 増え、再開が遅くなる問題を修正
- Claude Desktop のセッションが `~/.claude.json` のサインイン中のアカウントを上書きし、同じマシンのターミナルか VS Code のセッションが別のアカウントか組織に切り替わることがある問題を修正
- ほかのプログラムが Claude Code を起動して最初の答えの直後に止めると、ログインの更新中にサインアウトされる問題を修正
- 別のセッションがログインを更新した後に claude.ai から同期したスキルが「Unknown skill」で失敗する問題と、2 つのアカウントか組織でサインインしたパソコンで同期したプラグインが消える問題を修正
- claude.ai でコネクターにサインインし直した後も、新しいセッションでそのコネクターが認証を求めているように示される問題を修正
- Console のキーか `ant auth login` のプロファイルも保存されているとき、期限切れの claude.ai のログインで「This session belongs to another account」が出る問題を修正
- 終わったサブスクリプションが「Your organization has disabled Claude subscription access」と、`/model` では生の「OAuth authentication is currently not allowed」のエラーとして示される問題を修正
- 一部のサブスクリプションのログインが「Claude API」と表示される問題と、自分の支出上限や usage credits の設定なのに組織のせいとするメッセージを修正
- Claude apps gateway のセッションが、ゲートウェイが提供する最新の Opus と Sonnet ではなく、Opus 4.7 と Sonnet 4.6 を既定にする問題を修正
- `ANTHROPIC_BASE_URL` のゲートウェイが最新のモデルを拒むと、Default・`opus`・`sonnet` のモデルが毎ターン失敗する問題を修正。ターンは 1 つ前のモデルに移ります
- エージェントの `model: opus`（ほかのファミリーも）が使えないとき、Claude API・Bedrock・Vertex・Foundry で `claude --agent` が失敗する問題を修正。古いモデルに下がります
- 呼び出しの入力を分けずに一度に送るゲートウェイの後ろで、ツールの呼び出しがパラメーターの欠落で失敗する問題を修正（anthropics/claude-code#117301）
- thinking を許すモデルで `CLAUDE_CODE_EXTRA_BODY` が thinking をオフにするとすべてのプロンプトが失敗する問題と、`thinking` を拒むモデルで WebFetch とプロンプトのフックが失敗する問題を修正（anthropics/claude-code#99832）
- デスクトップアプリ・VS Code・`claude -p`・SDK のバックグラウンドのサブエージェントが、コマンドか Monitor が終わった後も、メインの会話の最初のターンが終わるまで再開しない問題を修正
- Claude が止めたサブエージェントが、コマンドを拒否されたと伝えられたために続きを拒む問題を修正
- Bedrock・Vertex・Foundry か、テレメトリーがオフのとき、止めたサブエージェントが始めたプログラムが動き続ける問題と、ほかのエージェントがメッセージを送った後にサブエージェントの結果が失われる問題を修正
- 止めたチームメイトが、列に並んだツールの呼び出しを走らせ続ける問題を修正
- バックグラウンドのエージェントが走っている間に Claude の質問に答えても、セッションが入力待ちのまま示される問題を修正
- 知らせが待っていたため、Stop を押した直後にクラウドのセッションが勝手にターンを始める問題を修正。知らせは次のターンの後に読まれます
- `/remote-control` のダイアログを開いている間に Remote Control のメッセージに答えない問題と、Claude がサブフォルダーに移った後に Remote Control で返答の中のファイルのリンクが開かない問題を修正
- Claude が自分に予定した起動が、誰も始めていない `/loop` として走ることが多い問題を修正
- `/goal` が「or stop after 20 turns」のようなターンの上限を超えて走るか、その前に止まる問題を修正
- Claude が計画をファイルに保存していないとき plan モードが空の計画の承認を求める問題と、計画を承認すると承認のプロンプトに貼った画像が失われる問題を修正
- 「clear context」で承認した計画が、作業ディレクトリー・モデル・ツール・エージェント・スキルを Claude に伝えずに始まる問題を修正
- `/goal`・`!` のコマンド・MCP のプロンプトの後の最初のターンが、plan モードの指示なしで始まる問題を修正
- クラシックのレンダラーで、`/compact` と自動圧縮が画面のメッセージを消す問題を修正。スクリーンリーダーのモードを除き、スクロールバックに残ります
- macOS と Linux のフルスクリーンで、ファイルの編集の後か、スクロールして離れて戻った後に、スピナーと経過時間が止まる問題を修正
- アクセント付きの文字や、日本語・中国語・韓国語・キリル文字でコマンドかスキルの名前を打つと、`/` のメニューが閉じる問題を修正
- tmux 3.7 で、一部の絵文字の後の文字が欠ける問題と、バックグラウンドのセッションが小さな変化のたびにペイン全体を描き直す問題を修正
- mise を設定しているとき、`source ~/.zshrc` か `source ~/.bashrc` の後に、不明なコマンドのエラーが繰り返される問題を修正
- フォルダーにオンラインだけに保存したファイルがあるとき、macOS の Grep が終わった検索を繰り返し、一致を失うことがある問題を修正
- 管理設定の `PreToolUse` フックが、ツールにない欄を含む `updatedInput` を返すと、組み込みのツールの呼び出しが拒まれる問題を修正
- サーバー管理の設定が有効にしたプラグインが、その設定がキャッシュされていないとき、VS Code とデスクトップアプリで MCP サーバー・スキル・エージェントなしで読み込まれる問題を修正
- 管理設定がキャッシュされていない状態で始まったセッションで、サーバー管理の `autoCompactWindow` が無視される問題を修正。走っているセッションも、管理された枠の変更に従います
- `/reload-plugins` が、起動に失敗したプラグインのローカルの MCP サーバーを再起動しない問題と、プラグインの入力欄でマウスのクリックがカーソルを動かさない問題を修正（anthropics/claude-code#116701）
- `--settings` がサンドボックスをオンにするとき `/sandbox exclude` が拒まれる問題（anthropics/claude-code#98592）と、macOS のサンドボックスが Keychain を止めると `claude doctor` が何も出さない問題を修正
- 新しいメッセージで中断したとき、Claude がメールの送信のようなコネクターの操作を繰り返す問題を修正
- `CLAUDE_CODE_DISABLE_AUTO_MEMORY` か `--safe-mode` で自動メモリーをオフにして再開した会話で、Claude がメモリーを保存し続ける問題を修正
- Opus 5.5 以降のモデルで、危険な `rm` か、繰り返し止められた後の auto モードのプロンプトに No と答えると、コマンドが問題とされた理由を Claude が見られない問題を修正
- 返答の後に空の `content` のユーザーのメッセージが続くと、`claude -p --input-format stream-json` が「This model does not support assistant message prefill」で失敗する問題を修正
- 幅の狭いターミナルで `claude setup-token` がトークンを改行付きで出し、写したトークンでサインインできない問題を修正
- Windows: ウイルス対策・バックアップ・同期のソフトウェアがトランスクリプトのファイルを短くロックすると、会話の履歴からメッセージが失われる問題を修正
- Windows: Monitor か `npm run` を止めた後も、`tail`・`grep`・開発サーバーのようなプログラムが動き続ける問題を修正
- Windows: 作業ディレクトリーの下のフォルダーを探すとき、`src/*.ts` のようなパターンで Glob と Grep が何も見つけない問題を修正
- Windows: バックグラウンドのセッションを開いた後、ウィンドウの大きさを変えるまで、行が 1 行ごとに 1 列ずつ左にずれる問題を修正
- [VSCode] ヘブライ語やアラビア語のように方向の記号を含む文字の、提案された編集を変えた後に「string not found」になる問題を修正（2.1.349 で起きた不具合）
- [VSCode] 別のセッションで別のモードを選んだ後に、読み込み直すか開き直したセッションが Manual のモードから外れる問題を修正
- [VSCode] 検索から開いたもののような、提案された編集の残ったタブに打ったコードが、保存すると失われる問題を修正。そのタブは読み取り専用になりました
- [VSCode] Claude Code のターミナルのタブをクリックしてから差分のタブを閉じて Save を選ぶと、提案された編集が拒否され、自分の変更が失われる問題を修正
- [VSCode] Claude Code の起動中にウィンドウを読み込み直すと一部のプロンプトが失われる問題と、「stopped responding」の知らせが送っていないテキストを隠す問題を修正
- [VSCode] 使用量の上限で止まったチャットが、ウィンドウを読み込み直した後に勝手にターンを始める問題を修正
- [VSCode] 特定のほかの拡張機能を入れていると、チャットが「toUpperCase is not a function」で始まらない問題を修正（anthropics/claude-code#116393）
- [VSCode] リモートのウィンドウを最小化した後に、誤った「Diffs didn't load」の警告と、ツールの呼び出しでの誤ったプラグインの警告が出る問題を修正
- [Claude Code on the web] 何もしていない間に止まったクラウドのセッションで、メッセージの編集・Rewind・サイドチャットがよく失敗する問題を修正。ふつうはセッションを始め直すようになりました
- [Claude Code on the web] 最初のクローンが中断されたとき、一部のクラウドのセッションがリポジトリーなしで始まる問題を修正。ふつうはもう一度クローンします
- [Claude Code on the web] 入力を求める MCP サーバーのフォームが、クラウドのセッションのページを読み込み直すと消えるか、待っている間にセッションを開くと出ない問題を修正
- [Claude Code on the web] Claude がバックグラウンドで始めたビルドかテストを待っている間に、一部のクラウドのセッションがサイドバーで何もしていないように見える問題を修正
- [Code Review] 開いたという知らせを Claude が受け取らないと、一部の新しいプルリクエストがレビューされない問題を修正。直後にラベル・レビュアー・編集を加えると、レビューを始められるようになりました

**その他**

- **ゲートウェイの概要の短縮**（`gateways`）。「This page covers」の一覧と重なる説明が外れ、CI のパイプラインは Amazon Bedrock のようなアップストリームに直接つなぐ、という注記になりました
- **言い回しの手直し**: `code-review`（指摘とチェックの説明）・`devcontainer`（リポジトリーの外で配る方法から MDM が外れ、サーバー管理の設定だけになった）・`web-quickstart`（ネットワークのアクセスが **None** だと公開のレジストリーが止まる）・`troubleshooting`（自動圧縮が繰り返し詰まる原因の説明）・`tools-reference`（Write の前に読む必要の言い方）・`statusline`（費用と経過時間の欄の説明）は、数文の手直しです
- **表示の部品の文字の削除**: `claude-directory` の「Configuration files」と、`plugins/components` の「What goes in a plugin」などの、対話式の説明の部品の見出しの文字が外れました。`permissions` では、許可のプロンプトの画像の URL が替わっています
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月17日 05:23:36 UTC から 2026年12月18日 01:55:11 UTC に替わり、7,295 行から 7,315 行になりました。`llms.txt` は 456 行・URL 230 のままで、説明文が変わったのは `claude-apps-gateway-spend-limits` だけです（大幅更新 5 を参照）。`llms-full.txt` の `Source:` の行は 234（一意なページは 230）のままで、総行数は 142,587 行から 143,091 行です。2 回ずつ載っているページ（`cloud-environments`・`large-codebases`・`permissions`・`troubleshoot-install`）は前回と同じで、このうち内容が変わった `cloud-environments` と `permissions` は、2 つ目にも同じ変更が入っています。ページの並び順は変わっていません。コードフェンスの外の h2〜h6 の見出しは、6,635 から 6,655 になりました（追加 38・削除 18）。

**行数の数え方について**: 大幅更新のページの行数は、`llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。今回はページの並べ替えがないので、全ページの合計（追加 1,465・削除 961。2 つ目のコピーを含む）は、`llms-full.txt` 全体の `git diff` の数と一致します。

**参考リンクについて**: 日本語版は、内容が変わったページ（changelog を除く）の HTML を 2026年12月18日に取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。`champion-kit` は英語版・日本語版の URL とも claude.dev の英語のページを表示するので、英語だけにしています。見出しの id は文言と一致しないことがあります（`desktop-ssh-troubleshooting#old-ssh-encryption-methods` と `auto-mode-config#fix-a-policy-denial` は見出しより短い id）。`claude-apps-gateway-config#aws-govcloud-us` は、h5 の見出しの直前に置かれた id です。`google-vertex-ai` の該当の箇所は見出しに対応する節がないので、ページの先頭にリンクしました。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-16.md](./archives/latest/2026-12-16.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-16.md](./archives/latest-detail/2026-12-16.md)

<!--
base_commit: adfcbbbaf7fea96f9053cac47eb83b621083b7cd
head_commit: d66b5c189895aadd82365f795ca7149d43c93f6c
generated_at_full: 2026-12-18T15:21:54+09:00
-->
