---
対象期間: 2026年12月19日 〜 2026年12月26日
作成日: 2026-12-26
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、Opus 5.6 と Sonnet 5.6 がほとんどのプランとプロバイダーで既定のモデルになり、Opus 5.6 にはデータ保持が要ることが、モデル・プロバイダー・ゲートウェイの各ページに書き込まれました**。2026年12月19日から2026年12月26日までの 1 週間分をまとめたもので、差分に現れたのは 150 ページ、うち 50 行以上変わった大幅更新は changelog を除いて 18 ページです（最も多いのは `model-config` の 410 行）。新規ページと新着情報のページはありません。`llms-full.txt` の生の差分は追加 2,695・削除 1,230 で、総行数は 146,640 行から 148,105 行になりました。

主要なものを以下に挙げます。

1. Opus 5.6 と Sonnet 5.6 が既定のモデルになった（v2.1.354 以降）。Enterprise プラン・Claude apps gateway・Bedrock の一部のリージョンなどは、当面 5.5 以前のまま
2. Opus 5.6 はデータ保持が要るモデルで、zero data retention の組織は、確認が済むまで Opus 5.5 を使う。Amazon Bedrock と Google Cloud の Agent Platform では、保持か共有をオンにするまで要求が拒まれる
3. Projects で、プロジェクトの間のメッセージ、ほかのプロジェクトの読み取り、手元のセッションの移動ができるようになった。移した元のチャットとクラウドのセッションは、早ければ 14 日後に自動で消える
4. サンドボックスのコマンドが使う前に承認を求めるパスの設定 `sandbox.filesystem.ask` と、MCP サーバーを通したファイルへのアクセスを制限する手順が載った
5. changelog に v2.1.354〜v2.1.358 が加わった（計 164 項目。`sonnet` の breaking な変更が 1 つ、前の版で起きた不具合の修正が 6 つ）
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Opus 5.6 と Sonnet 5.6 が既定のモデルになった**](#1-opus-56-と-sonnet-56-が既定のモデルになった):  
  v2.1.354 以降、`opus` は Opus 5.6、`sonnet` は Sonnet 5.6 を指し、既定のモデルもほとんどのプランとプロバイダーで 5.6 になりました。Enterprise プランの既定は Opus 5.5 のままで、Claude apps gateway・fast mode・Bedrock の一部のリージョンにも例外があります
2. [**Opus 5.6 にはデータ保持が要る**](#2-opus-56-にはデータ保持が要る):  
  Opus 5.6 は Covered Model で、組織が確認を受けていない限りデータ保持が要ります。Amazon Bedrock では `aws_review` モード、Google Cloud の Agent Platform ではデータの共有をオンにするまで要求が拒まれます。避けるには Opus 5.5 に固定します
3. [**Projects でプロジェクトの間のやり取りと手元のセッションの移動ができるようになった**](#3-projects-でプロジェクトの間のやり取りと手元のセッションの移動ができるようになった):  
  Pro・Max・Ultra では、あるプロジェクトの Claude が別のプロジェクトにメッセージを送り、許せばその会話やファイルを読めます。デスクトップアプリの手元のセッションも移せます。移した元のチャットとクラウドのセッションは、早ければ 14 日後に自動で消えます
4. [**サンドボックスのパスの承認と MCP サーバーのファイルアクセスの制限が載った**](#4-サンドボックスのパスの承認と-mcp-サーバーのファイルアクセスの制限が載った):  
  `sandbox.filesystem.ask`（v2.1.354 以降）に挙げたパスは、許可のプロンプトで許すまでサンドボックスのコマンドから使えません。`permissions` には、MCP ツールの 1 つのパラメーターに効くルールと、MCP サーバーが開くファイルを制限する手順の h4 ができました
5. [**changelog に v2.1.354〜v2.1.358 が加わった**](#5-changelog-に-v21354v21358-が加わった):  
  計 164 項目のうち 160 項目が v2.1.354（2026年12月21日）です。5.6 のモデルへの移行に伴う変更が多く、Sonnet 5.6 が `CLAUDE_CODE_EXTRA_BODY` の一部の設定でエラーになる breaking な変更があります
<!-- light:highlight-list:end -->

## 1. Opus 5.6 と Sonnet 5.6 が既定のモデルになった

**`model-config` の「Model aliases」と「`default` model setting」の表が、Opus 5.6 と Sonnet 5.6 に改められました。** Opus 5.6 と Sonnet 5.6 には Claude Code v2.1.354 以降を使います。エイリアスの指す版は次のとおりです。

- **`opus`**: Anthropic API・Claude Platform on AWS・Claude Models on Google Cloud (Anthropic managed)・Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry で Opus 5.6 です
- **`sonnet`**: 同じプロバイダーで Sonnet 5.6 です。これまでは Claude Platform on AWS が Sonnet 4.6、Amazon Bedrock が Sonnet 4.5、Mantle だけのセッションが Sonnet 5 で、ほかは 5.5 でした
- **`haiku`**: Anthropic API で Haiku 5.5、ほかのプロバイダーで Haiku 4.5 のままです
- **Claude apps gateway**: Opus と Sonnet の版はゲートウェイが決めます。Haiku はゲートウェイが出していれば 4.5、なければ（v2.1.354 以降）ゲートウェイの出す最新の Haiku です

**既定のモデルは、アカウントの種類ごとの表になりました。**

- **Pro・Max・Ultra・Team・Anthropic API**、**Claude Platform on AWS・Claude Models on Google Cloud (Anthropic managed)・Agent Platform**: Opus 5.6
- **Enterprise**: Opus 5.5。Opus 5.6 を選ぶには、組織が許す必要があります
- **Amazon Bedrock**: Opus 5.6。Mantle か、リージョンが古い版を保つ所では、それより前の Opus です
- **Microsoft Foundry** と、**保存したログインのないマシンでの `claude setup-token` のトークン**: Sonnet 5.6

**エイリアスが古い版を指す場合も挙げられています。** Amazon Bedrock で Mantle を使うかリージョンが古い版を保つ場合、組織がその版を許していない場合、`opus` を保存していて fast mode がオンの場合の 3 つです。Anthropic API（サブスクリプションを含む）では、fast mode がオンだと新しいセッションが Opus 5.5 で始まることがあります。

**effort は、どちらのモデルも `medium` が既定です。** changelog によると、アカウントに保存した 5.5 の選択は 5.6 に移り（Enterprise では管理者が許した後）、設定に書いたモデル ID はそのままです。Opus 5.5 か Sonnet 5.5 で保存した effort のレベルと自動圧縮の枠は引き継がれないので、`/effort` か `/autocompact` で設定し直します。5.5 に戻すには `/model claude-opus-5-5` を使います。

**料金は、changelog によると、100 万トークンあたり Opus 5.6 が入力 $4・出力 $20、Sonnet 5.6 が入力 $2・出力 $10 です。** どちらも 1M コンテキストです。

**管理者と、クラウドのプロバイダーで使う人には次の点が関わります。**

- **Amazon Bedrock**（`amazon-bedrock` の h3「When a default model would run outside your region」）: Invoke API で EU かアジア太平洋のプレフィックスを使うと、アカウントが 5.6 をリージョンのプレフィックスで挙げるまで、Opus 5.5 と Sonnet 4.5 が既定のままです
- **Claude apps gateway**（`claude-apps-gateway-config` の h4「Offer Opus 5.6 or Sonnet 5.6」）: ゲートウェイのサーバーを v2.1.354 以降にし、`auto_include_builtin_models` がオンでも `models` にモデルを挙げます。挙げるまでは 400 のエラーになります
- **クォータ**（`amazon-bedrock`・`google-vertex-ai` の「Startup model checks」）: 固定していないモデルにクォータがないと、クォータを上げるかモデルの版を固定するまで、要求が失敗することがあります

あわせて、多くのページの例と説明のモデルが 5.6 に、または「Opus 5.5 以降」のような書き方に改められました。`model-config` のほかの変更は、後述の大幅更新 1 にあります。

- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#model-aliases)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#model-aliases)
- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#default-model-setting)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#default-model-setting)

## 2. Opus 5.6 にはデータ保持が要る

**`zero-data-retention` の「Model availability under ZDR」に、Opus 5.6 が Covered Model であると書かれました。** 組織が自社の内部利用のために ZDR で使える資格があると Anthropic が確認し、求められる条件を受け入れた場合を除いて、データ保持が要ります。資格は、Anthropic のアカウントの担当者か、リンク先の「Model-specific data retention requirements」で確かめます。ほかのモデルはこれまでどおり ZDR で使えます。

**ZDR の組織が Opus 5.6 で止まったときの h4「Switch to a model available under ZDR」もできました。** `In order to access this model, your organization or workspace must have data retention enabled.` と出たら、`/model claude-opus-5-5` で Opus 5.5 に切り替えます。また出るなら、モデルを設定した場所で変えます。

**クラウドのプロバイダーにも、それぞれ h4 ができました。**

- **Amazon Bedrock**（`amazon-bedrock` の「Data retention on Amazon Bedrock」）: データ保持がすでにオンのアカウント（Claude Fable を使うためなど）では、Claude Code がこのモデルを使い始めるとプロンプトと応答が保持されます。オフで、アカウントが ZDR の確認を受けていなければ、Bedrock が要求を拒みます。使うには、使う AWS リージョンごとに `aws_review` モードをオンにします（AWS がプロンプトと応答を確かめられるモードです）
- **Google Cloud の Agent Platform**（`google-vertex-ai` の「Data sharing on Agent Platform」）: プロジェクトが確認を受けていなければ、プロンプトと応答を Anthropic と共有する必要があり、共有した内容は少なくとも 30 日保持されます。オンにするまでは `requires data sharing` という 403 のエラーになります。モデルのページで、使うロケーションごとにデータの共有の手順を行います

**ZDR が要るなら、確認が済むまで Opus 5.5 にとどまります。** Bedrock で利用者のために固定するには、管理設定で `ANTHROPIC_DEFAULT_OPUS_MODEL` を `us.anthropic.claude-opus-5-5` のような ID にします（Mantle では `us.` を付けません）。Agent Platform では、モデルを `claude-opus-5-5` に設定します。

`errors` の「Find your error」にも、この 3 つのエラー（`In order to access this model, ...`、`data retention mode ... is not available for this model`、`Access to this model requires data sharing to be enabled`）の行が加わりました。

- [ゼロデータ保持 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/zero-data-retention#model-availability-under-zdr)
- [Zero data retention - Claude Code Docs (English)](https://code.claude.com/docs/en/zero-data-retention#model-availability-under-zdr)
- [Amazon Bedrock 上の Claude Code - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/amazon-bedrock#data-retention-on-amazon-bedrock)
- [Claude Code on Amazon Bedrock - Claude Code Docs (English)](https://code.claude.com/docs/en/amazon-bedrock#data-retention-on-amazon-bedrock)
- [Google Cloud の Agent Platform 上の Claude Code - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/google-vertex-ai#data-sharing-on-agent-platform)
- [Claude Code on Google Cloud's Agent Platform - Claude Code Docs (English)](https://code.claude.com/docs/en/google-vertex-ai#data-sharing-on-agent-platform)

## 3. Projects でプロジェクトの間のやり取りと手元のセッションの移動ができるようになった

**`claude-projects` に、プロジェクトの間のやり取りの h3 が 2 つできました。** どちらも Pro・Max・Ultra で使えます。

- **ほかのプロジェクトへのメッセージ**（「Message another project」）: プロジェクトの会話で「Tell my Payments API project that the v2 endpoint is live」のように頼むと、決定を伝える、質問する、作業を渡すことができます。あるプロジェクトに初めて送るときは、メッセージを見せて **Allow once**・**Always allow**・**Deny** を選ばせます。**Always allow** を選ぶと、それからは 2 つのプロジェクトが互いに送れます。設定 **Let this project and other projects message each other** は既定でオンで、オフにすると **Always allow** の選択も消えます
- **ほかのプロジェクトの読み取り**（「Let Claude read another project」）: アクセスをオンにしたプロジェクトは、ほかのすべてのプロジェクトの Claude が、会話・スレッド・ファイル・指示を読めます。スレッドを止める、名前を変える、アーカイブする、戻すこともできます。設定 **Let Claude access this project from elsewhere** は既定でオフです（Claude Duet でアクセスを許した場合を除く）。オンにすると Claude Duet からもアクセスできます

**デスクトップアプリの手元のセッションを、スレッドとしてプロジェクトに移す手順も載りました**（h4「Move a local session from the desktop app」）。

- **移るもの**: 自分のメッセージ（貼り付けたものを含む）、Claude の返答、タイトル・フォルダーのパス・リモートのホスト・ツールの名前などです。添付したファイルも移ることがありますが、セッションのフォルダーのコードとテキストのファイルは除きます。メニューを開いたときと移すときに、リポジトリーのアドレスとリモートのホスト名が Anthropic に送られます
- **移らないもの**: ツールの出力と、フォルダーのコードとテキストのファイルです。コードも移すなら、先にブランチを push してリポジトリーを加え、移した後に Claude にブランチの名前を伝えます
- **元のセッション**: アプリがアーカイブします（一部を移せなかったときは開いたままのことがあります）。スレッドかプロジェクトを消しても、元のセッションは消えません

**移したチャットとクラウドのセッションは、アーカイブした元の方が自動で消えると警告されています。** 早ければ移してから 14 日後に消え、スレッドはプロジェクトに残ります。チャットの削除は止められません。クラウドのセッションを残すには、14 日以内にアーカイブから戻します。移すダイアログで 14 日の知らせを初めて見るより前に移したものなど、自動で消えないものもあります。

**Move to project** は、Projects を使える Pro・Max・Ultra・Team で使えると書かれ、「少しずつ展開中」の記述は外れました。Enterprise では使えません。

- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#message-another-project)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#message-another-project)
- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#find-or-delete-a-moved-chat-or-session)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#find-or-delete-a-moved-chat-or-session)

## 4. サンドボックスのパスの承認と MCP サーバーのファイルアクセスの制限が載った

**`settings-reference` に h3「`sandbox.filesystem.ask`」ができました**（v2.1.354 以降）。サンドボックスのコマンドが使う前に承認したいパスを挙げる設定です。止められたコマンドのエラーがそのパスを挙げると、Claude の返答が終わった後に許可のプロンプトが出ます。

- **書き方**: パスの文字列か、`path` を持つオブジェクトの配列です。オブジェクトには、書き込みだけを止める `access: "write"`、プロンプトに出す理由の `reason`（プロジェクトとローカルの設定では無視）、後のセッションまで保存する選択肢を外す `yesLasts: "session"` を書けます
- **承認の範囲**: 承認は今のセッションの間有効で、プロンプトに **always** があれば allow のルールとして保存できます。ユーザー設定・管理設定・`--settings` の項目を承認すると、読み取りに加えて `allowWrite` と同じ書き込みも許されます。プロジェクトかローカルの設定の項目なら、その項目がない場合のアクセスに戻ります
- **止まらない場合**: Claude のファイルツール、サンドボックスの外のコマンド、当たる `allowRead` の項目が許す読み取りなどです。Linux と WSL2 では、セッションを始めたフォルダーと加えた作業ディレクトリーは、挙げたパスの中にあっても読めます
- **プロンプトが出ずに止まる場合**: `claude -p` の実行などです

**`permissions` には、MCP に関わる h4 が 2 つできました。**

- **「Match a parameter on an MCP tool」**: 設定ファイルに `mcp__<server>__<tool>(param:value)` の形の deny か ask のルールを書くと、MCP ツールの 1 つのパラメーターの値で止められます（v2.1.352 以降）。例は `mcp__github__create_pull_request(repo:acme-private*)` です。大文字と小文字は区別せず、値が一覧ならどれか 1 つが合えば、オブジェクトなら値を確かめずにルールが効きます。サーバー全体やツールのパターンに付けたパラメーターのルールと、括弧の付いた MCP の allow のルールは飛ばされます。これまでは、設定ファイルでは括弧の付いた `mcp__` のルールをすべて飛ばすので `--disallowedTools` で渡す、と書かれていました
- **「Limit file access through MCP servers」**: Read と Edit のルールは、MCP サーバーが自分で開くファイルには効きません。制限するには、`mcp__*__read_file` のようにファイルを読むツールを deny にする、`ReadMcpResourceTool` を deny にする、`"onFailure": "block"` を付けた PreToolUse のコマンドフックで呼び出しごとにパスを確かめる、の 3 つを使います

`managed-settings` にも、`Read` の deny のルールだけでは、スクリプトや MCP サーバーのようなプログラムが止めたファイルを開ける、と書かれました。

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#sandbox-filesystem-ask)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask)
- [権限を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permissions#limit-file-access-through-mcp-servers)
- [Configure permissions - Claude Code Docs (English)](https://code.claude.com/docs/en/permissions#limit-file-access-through-mcp-servers)

## 5. changelog に v2.1.354〜v2.1.358 が加わった

**changelog に 5 つの版が加わり、合わせて 164 項目です。** v2.1.354（2026年12月21日）が 160 項目（Added 14・Changed 41・Improvements 6・Bug fixes 99）で、v2.1.355 と v2.1.356（2026年12月22日）・v2.1.357（2026年12月23日）は「Bug fixes and reliability improvements」だけ、v2.1.358（2026年12月24日）は Windows の auto モードの改善 1 つです。

**breaking な変更が 1 つあります。** Sonnet 5.6 は、`CLAUDE_CODE_EXTRA_BODY` が thinking を `disabled` か `between_tools` にしているとエラーになります。その設定を外すか、`between_tools` を受け付ける Sonnet 5.5 に固定します。

**5.6 のモデル以外で目を引くものは次のとおりです。**

- **コネクターとのファイルのやり取り**: 対応するコネクターに手元のファイルを送り、コネクターが渡すファイルを保存できるようになりました（ターミナル・VS Code・デスクトップアプリ。`-p` では使えない）。Team と Enterprise では Owner が File transfers をオンにします
- **Shift+Up/Down での effort の変更**: クラウドのプロバイダーでも、新しいモデルなら使えます
- **2.1.353 の変更の取り消し**: `SubagentStop` フックが構造化出力を止めたり読んだりできるようにした変更がなくなり、`StructuredOutput` への `PreToolUse` フックを使うよう案内しています。Claude が始める MCP のサインインの 2 つ目の質問もなくなりました
- **`mcp_tool` フックのやり直し**: サーバーが再起動するか接続が切れ続けると、止める代わりにやり直すので、2 回走ることがあります。`"onFailure": "block"` で、やり直しも失敗したときに止められます
- **`/goal`**: 最大 8,000 文字（これまでは 4,000 文字）を受け付けます
- **`/usage` の Stats**: トークンの合計を 2〜3 倍多く示していた問題が直り、合計が下がります
- **前の版で起きた不具合の修正**: 6 つです（2.1.353 から 3 つ、2.1.349・2.1.348・2.1.347 から 1 つずつ）。`/code-review --base <branch>` が自分の変更ではなくそのブランチをレビューすることが多い問題などです

本サマリの方針どおり changelog へのリンクは付けていません。項目の一覧は後述の軽微な更新にあります。

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のまま、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**モデル設定**](#1-model-config-が-56-のモデルに合わせて組み直された) ([日本語](https://code.claude.com/docs/ja/model-config#default-model-setting) / [English](https://code.claude.com/docs/en/model-config#default-model-setting)):  
  `model-config` の 410 行（追加 263・削除 147）。エイリアスと既定のモデルの表が 5.6 に改められ、フォールバック・effort・固定の節が組み直されました。effort のキーボードショートカットと、固定したモデルの古い版をピッカーから隠す手順の h4 ができました
- [**フックリファレンス**](#2-hooks-に許可の更新の書き方とモデルの入力の欄が加わった) ([日本語](https://code.claude.com/docs/ja/hooks#permission-update-entries) / [English](https://code.claude.com/docs/en/hooks#permission-update-entries)):  
  `hooks` の 296 行（追加 223・削除 73）。共通の入力に `model` と `context_window` が加わり、許可の更新の書き方の h5 が 3 つできました。Agent SDK で先送りにしたツールの呼び出しを再開する例も載っています
- [**エラーリファレンス**](#3-errors-の早見表に約-90-のメッセージの行が加わった) ([日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)):  
  `errors` の 155 行（追加 128・削除 27）。「Find your error」の表に、5.6 のモデル・`/big-bets`・MCP・サンドボックス・self-hosted の環境などのメッセージの行が多数加わりました
- [**すべての設定**](#4-settings-reference-に-sandboxfilesystemask-が加わった) ([日本語](https://code.claude.com/docs/ja/settings-reference#sandbox-filesystem-ask) / [English](https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask)):  
  `settings-reference` の 155 行（追加 112・削除 43）。`sandbox.filesystem.ask` の h3 ができ、`allowManagedPermissionRulesOnly` の説明が「開発者の設定のどのルールが効くかを制限する」に改められました
- [**組織の SSH セッションを管理する**](#5-desktop-ssh-admin-のフックの写しと退職者の手順が整理された) ([日本語](https://code.claude.com/docs/ja/desktop-ssh-admin#define-a-guardrail-hook) / [English](https://code.claude.com/docs/en/desktop-ssh-admin#define-a-guardrail-hook)):  
  `desktop-ssh-admin` の 133 行（追加 69・削除 64）。プラグインのフックを管理設定に写す手順が 1 つの 11 段階にまとまり、セッションが読み書きしたファイルを記録する h3 ができました
- [**デスクトップアプリ**](#6-desktop-でフォルダーを外す手順と-cli-からの移動が広がった) ([日本語](https://code.claude.com/docs/ja/desktop#add-folders-to-a-session) / [English](https://code.claude.com/docs/en/desktop#add-folders-to-a-session)):  
  `desktop` の 113 行（追加 80・削除 33）。セッションからフォルダーを外す手順ができ、`/desktop` が Console のアカウントと API キーでも使えるようになりました。SSH と WSL のセッションで使える機能も広がっています
- [**Chrome で Claude Code を使用する**](#7-chrome-のタブの扱いとツールがないときの対処が節になった) ([日本語](https://code.claude.com/docs/ja/chrome#browser-tools-are-missing) / [English](https://code.claude.com/docs/en/chrome#browser-tools-are-missing)):  
  `chrome` の 107 行（追加 54・削除 53）。機能の一覧の h2 が外れ、`/clear`・終了・セッションの切り替えの後のタブの扱いと、ブラウザーのツールがないときの対処の h3 ができました
- [**MCP を使用して Claude Code をツールに接続する**](#8-mcp-のクライアントが-v2-だけになり互換モードができた) ([日本語](https://code.claude.com/docs/ja/mcp#compatibility-mode) / [English](https://code.claude.com/docs/en/mcp#compatibility-mode)):  
  `mcp` の 91 行（追加 42・削除 49）。v2.1.323 以降は v2 のクライアントのランタイムだけでつなぐと書かれ、`MCP_SDK_GENERATION=v1` は「互換モード」になりました
- [**Claude apps gateway 設定**](#9-claude-apps-gateway-config-に-56-のモデルを出す手順が載った) ([日本語](https://code.claude.com/docs/ja/claude-apps-gateway-config#offer-a-later-opus-or-sonnet) / [English](https://code.claude.com/docs/en/claude-apps-gateway-config#offer-a-later-opus-or-sonnet)):  
  `claude-apps-gateway-config` の 83 行（追加 75・削除 8）。5.6 のモデルを出す手順、セッションの既定のモデルの決まり方、版の固定、Claude Code 以外のプログラムを拒む `require_loaded_settings` の h4 ができました
- [**Agent SDK リファレンス - TypeScript**](#10-agent-sdktypescript-に-alpha-の関数が-4-つ加わった) ([日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#alpha-fork-remote-control-and-usage-functions) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#alpha-fork-remote-control-and-usage-functions)):  
  `agent-sdk/typescript` の 83 行（追加 69・削除 14）。フォーク・Remote Control・使用量の統計の alpha の関数と、いくつもの型の欄が加わりました
- [**Claude がプロジェクトで進行中の作業を調整する**](#11-claude-projects-にプロジェクトの間のやり取りが加わった) ([日本語](https://code.claude.com/docs/ja/claude-projects#read-another-project) / [English](https://code.claude.com/docs/en/claude-projects#read-another-project)):  
  `claude-projects` の 81 行（追加 67・削除 14）。プロジェクトの間のメッセージと読み取り、手元のセッションの移動の節ができました（ハイライト 3）
- [**fast mode で応答を高速化**](#12-fast-mode-に-opus-56-の扱いの節ができた) ([日本語](https://code.claude.com/docs/ja/fast-mode#opus-5-6-and-fast-mode) / [English](https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode)):  
  `fast-mode` の 72 行（追加 43・削除 29）。Anthropic API では Opus 5.6 の fast mode が一般には使えず、Google Cloud の 2 つのプロバイダーでは使えると書かれました
- [**Claude Code のベストプラクティス**](#13-best-practices-の言い切りが条件付きの書き方に改められた) ([日本語](https://code.claude.com/docs/ja/best-practices#enforce-steps-with-hooks) / [English](https://code.claude.com/docs/en/best-practices#enforce-steps-with-hooks)):  
  `best-practices` の 69 行（追加 35・削除 34）。サブエージェントやフックについての言い切りが条件付きの書き方になり、`AGENTS.md` と確認の手順が加わりました
- [**Amazon Bedrock 上の Claude Code**](#14-amazon-bedrock-にデータ保持とリージョンの外に出る場合の節ができた) ([日本語](https://code.claude.com/docs/ja/amazon-bedrock#when-a-default-model-would-run-outside-your-region) / [English](https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region)):  
  `amazon-bedrock` の 62 行（追加 47・削除 15）。データ保持と、既定のモデルがリージョンの外で走る場合の節ができ、固定しないときの既定が 5.6 になりました
- [**Claude Code と GitHub Enterprise Server**](#15-github-enterprise-server-のマーケットプレイスとトラブルシューティングが整理された) ([日本語](https://code.claude.com/docs/ja/github-enterprise-server#plugin-marketplaces-on-ghes) / [English](https://code.claude.com/docs/en/github-enterprise-server#plugin-marketplaces-on-ghes)):  
  `github-enterprise-server` の 56 行（追加 32・削除 24）。組織のプラグイン設定にマーケットプレイスを加えるための条件が一覧になり、トラブルシューティングが手順の形になりました
- [**evals でプラグインをテストする**](#16-plugin-evals-に-mod-が許した呼び出しの扱いが載った) ([日本語](https://code.claude.com/docs/ja/plugin-evals#plugin-hook-approvals) / [English](https://code.claude.com/docs/en/plugin-evals#plugin-hook-approvals)):  
  `plugin-evals` の 54 行（追加 37・削除 17）。プラグインの mod が、実行の許可を超えたツールの呼び出しを許した場合のメッセージと JSON の欄が載りました
- [**管理設定をデプロイする**](#17-managed-settings-にルールの制限の抜け道が書かれた) ([日本語](https://code.claude.com/docs/ja/managed-settings#what-a-developer-can-change) / [English](https://code.claude.com/docs/en/managed-settings#what-a-developer-can-change)):  
  `managed-settings` の 52 行（追加 31・削除 21）。`Read` の deny のルールだけでは防げない場合と、開発者がサンドボックスを広げられる allow のルールが書かれました
- [**権限を設定する**](#18-permissions-に-mcp-のパラメーターのルールの節ができた) ([日本語](https://code.claude.com/docs/ja/permissions#match-a-parameter-on-an-mcp-tool) / [English](https://code.claude.com/docs/en/permissions#match-a-parameter-on-an-mcp-tool)):  
  `permissions` の 52 行（追加 42・削除 10）。MCP ツールのパラメーターのルールと、MCP サーバーを通したファイルへのアクセスの制限の h4 ができました（ハイライト 4）
<!-- light:updated-pages:end -->

## 1. model-config が 5.6 のモデルに合わせて組み直された

**エイリアスと既定のモデルの表はハイライト 1 のとおりです。** ほかに、「Special model behavior」の h2 がなくなり、「How Claude Code picks a model for `default` and `opusplan`」「Fallback models」「Effort and thinking」「Extended context」「Pin models for third-party deployments」の h2 に分かれました。プロンプトキャッシュの設定の h3 はこのページから外れています。

**新しく載った内容は次のとおりです。**

- **自動のフォールバックの表**（「Automatic model fallback」）: 安全の分類器が要求に印を付けたときの、Anthropic API での移り先が、サイバーセキュリティ・生物学・暗号解読・LLM の研究（`frontier_llm`）の 4 つの分類ごとの表になりました。Opus 5.6 は順に Opus 4.8・Opus 5・Opus 5.5・Opus 5.5、Sonnet 5.6 は Sonnet 5・Sonnet 5.5・Sonnet 5.5・Sonnet 5 です。暗号解読のフォールバックには v2.1.345 以降が要ります
- **暗号解読の印**（h4「Fallback for cryptanalysis flags」）: 拒否のメッセージに `[cryptanalysis]` と出るのは、広く使われている暗号を破る研究に当たると判断された場合で、Cyber Verification Program でも外れません
- **effort のキーボードショートカット**（h4「Change the effort level with keyboard shortcuts」）: `Shift+Up` か `Ctrl+X =` で上げ、`Shift+Down` か `Ctrl+X -` で下げます。今のセッションだけに効きます。サブスクリプションか API キーでは、機能フラグを取得するセッションで v2.1.311 以降（`Ctrl+X` の方は v2.1.323 以降）、クラウドのプロバイダーでは v2.1.354 以降で、Fable 5.1 以降か 5.5 以降の Opus・Sonnet・Haiku が要ります。Claude apps gateway では使えません
- **選んだモデルが元に戻る場合**（h4「Claude Code switches back after you pick a model」）: `Switched back to ...` は、プロバイダーかゲートウェイが、選んだモデルの確認の要求を拒んだことを示します。メッセージの末尾のエラーを直してから選び直します
- **古い版を隠す**（h4「Hide older versions of a pinned model」）: Amazon Bedrock と Agent Platform では、固定した版より古い版が `/model` のピッカーに出ることがあります。管理設定の `modelPicker` で `replaceBuiltInOptions` を `true` にし、出す行を `options` に挙げます。隠したモデルも ID では選べます
- **Sonnet 4.6**（h4「Sonnet 4.6 on Pro, Max, and Ultra plans」）: 2026年12月17日にこれらのプランのモデルの一覧から外れました。使い続けるには `claude --model claude-sonnet-4-6` でセッションを始めます。ユーザー設定に Sonnet 4.6 を保存していると、Claude Code が `sonnet` に書き換えることがあります
- **組織の許可リスト**: `enforceAvailableModels` をオンにした組織で、除いた既定が Opus か Sonnet の 5.6 なら、一覧が許せば 5.5 に切り替わります。`availableModels` には、すべてのメンバーが使えるモデルを少なくとも 1 つ入れるよう警告が加わりました

**変わった記述もあります。** LLM ゲートウェイが独自の 401 か 403 で拒んだ場合も、フォールバックのモデルに移りうると書かれました（これまでは 400 と 402）。Bedrock・Agent Platform・Foundry で自動のフォールバックを使うには、Fable と Sonnet のセッションでも `ANTHROPIC_DEFAULT_OPUS_MODEL` を設定します。Fable の使い方のヒントの一覧は外れ、プロンプトの手引きへのリンクになりました。

- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#automatic-model-fallback)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#automatic-model-fallback)
- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#change-the-effort-level-with-keyboard-shortcuts)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)
- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#model-picker-with-a-pinned-model)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#model-picker-with-a-pinned-model)

## 2. hooks に許可の更新の書き方とモデルの入力の欄が加わった

**フックが受け取る共通の入力に、2 つの欄が加わりました**（v2.1.345 以降。`PreToolUse`・`PostToolUse`・`PermissionRequest`・`Stop`・`SubagentStop` のようなイベント）。

- **`model`**: 使っているモデルの ID です。サブエージェントの中では、そのサブエージェントのモデルです
- **`context_window`**: `context_window_size` にコンテキストウィンドウの大きさ（`200000` や `1000000`）が入ります。自動圧縮の枠はこれより小さいことがあります

**`updatedPermissions` の書き方が、3 つの h5 に分かれました**（「Permission update entries」）。

- **「Write permission rules as objects」**: ルールはツールの名前の `toolName` と指定子の `ruleContent` で書きます。MCP ツールの allow のルールは、`ruleContent` を省いたときだけ当たります
- **「When a `setMode` entry is ignored」**: Claude Desktop v5.1231.0 以降の、ローカルのセッションと、macOS か Linux への SSH セッションでは、フックの `setMode` を無視します。フックが承認した後に、Desktop の一覧から許可モードを選びます
- **「Choose where a permission update is saved」**: `destination` で、保存する設定ファイルを選びます。`session` ならどのファイルにも保存しません

**ほかに加わった内容は次のとおりです。**

- **先送りにした呼び出しの再開**（「Defer a tool call for later」）: Agent SDK のコールバックのフックでは、セッション ID を渡し、新しいプロンプトなしで `query()` を呼びます。TypeScript SDK v0.3.339 以降か Python SDK v0.2.191 以降が要り、両方の例が載っています
- **計画を扱うフック**（「ExitPlanMode」）: 計画を変えるには、`PreToolUse` フックで `planFilePath` のファイルに書きます。`tool_input` にその欄があれば、Claude Code はフックの後にファイルを読み直し、`updatedInput` の計画の内容とパスを無視します。承認のプロンプトを飛ばすには、受け取ったツールの入力をそのまま `updatedInput` にして許します
- **構造化出力と Stop フック**: Claude がスキーマに合う構造化出力を返すと、`Stop` フックが止めるか `additionalContext` を返しても、ターンが終わることがあります
- **表と一覧への組み直し**: マッチャーの例、Monitor の呼び出しで `allow` と `updatedInput` が効く場合、タイムアウトの既定、`PreModelSwitch` の `source` と `pricing` の値、PreToolUse の非推奨の欄の置き換えなどです

- [フックリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#permission-update-entries)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#permission-update-entries)
- [フックリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#common-input-fields)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#common-input-fields)
- [フックリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/hooks#defer-a-tool-call-for-later)
- [Hooks reference - Claude Code Docs (English)](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later)

## 3. errors の早見表に約 90 のメッセージの行が加わった

**変更の大半は、「Find your error」の表に加わった行です。** 多くは直し方へのリンクか、「メッセージの指示に従う」という短い案内です。主なものを挙げます。

- **5.6 のモデル**: `<model> would run outside your AWS region`、`Staying on <model> for fast mode`、`Opus 5.6 has stronger safeguards that can block biology research`、データ保持とデータの共有を求める 3 つのエラー（ハイライト 2）
- **`/big-bets`**: プラン・シート・auto モード・組織の設定で使えないときのメッセージ
- **サインイン**: `Your login expired, so nothing was sent`、`Your organization requires an API key. Create one, or ask your admin.`（Console のサインインの選択肢から **Create an API key** を選ぶ）
- **@ メンション**: `not read: symlink to a likely secret`（読ませたいファイルに `Read` の allow のルールを加える）、`not read: too large`（パスで読むよう頼む）
- **ファイルの書き込み**: `EIO: the drive did not confirm that it stored the new content`（ドライブの空きと動作を確かめてからやり直す）
- **プラグイン**: `npm did not load the script that saves it`（Node.js の npm 7 以降を使う）
- **MCP**: `MCP server "<name>" has stopped. Call one of its tools or reconnect it.`、`Parentheses in an MCP rule work only in deny and ask rules on one tool`
- **Windows**: `it is too long to hand to PowerShell on Windows`（長い文字をファイルに入れ、短いコマンドを走らせるよう頼む）
- **ワークツリーと self-hosted の環境**: `is mounted in the worktree`、`This runner couldn’t reach bitbucket.org over SSH` など

**本文では、MCP の OAuth の 2 つの節が改められました。** 「Issuer mismatch in authorization response」と「Refusing to send credentials to non-https token endpoint」で、`MCP_SDK_GENERATION=v1` を使うと確認が外れ、すべてのサーバーで取り違えの攻撃への保護を失い、認証情報が暗号化されずにネットワークを通りうる、と書かれました。サーバーの側を直すことを勧めています。

このほか、`running in another terminal` のメッセージは `this session is running in` に替わり、画像のエラーの例には「ファイルが不完全、破損、または幅か高さが 0 ピクセル」と伝える文が加わりました。

- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#find-your-error)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#find-your-error)
- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#refusing-to-send-credentials-to-non-https-token-endpoint)
- [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#refusing-to-send-credentials-to-non-https-token-endpoint)

## 4. settings-reference に sandbox.filesystem.ask が加わった

**h3「`sandbox.filesystem.ask`」の内容はハイライト 4 のとおりです。** 関係する設定の説明も改められました。`sandbox.filesystem.disabled` でファイルシステムの隔離をオフにすると、`denyRead`・`denyWrite`・`ask` の項目などが効かなくなります。ユーザー設定の `ask` の項目が読み取りを止めていると、リポジトリーの `allowRead` の項目の一部が外されることもあります。

**`allowManagedPermissionRulesOnly` の説明が変わりました。** これまでは「管理設定だけを許可のルールの源にし、ほかの設定の allow・ask・deny のルールと `--allowedTools` を無視する」でしたが、「ユーザー・プロジェクト・ローカル・`--settings` のファイルと `--allowedTools` の、どのルールが効くかを制限する」になりました。サンドボックスがオンのときは、これらのファイルの `Edit` と `WebFetch(domain:...)` の allow のルールが、シェルのコマンドの書き込み先と接続先を広げられます。必要なルールは管理設定に移すよう書かれています。同じ書き換えが、`managed-settings`・`permissions`・`server-managed-settings`・`settings`・`settings-example`・`admin-setup`・`claude-apps-gateway-config` にも入りました。

**ほかの変更は次のとおりです。**

- **`fileCheckpointingEnabled`**: `false` で止まるのは、対話のターミナルのセッションのスナップショットです。VS Code の拡張機能のチャットのパネルとデスクトップアプリの Code タブで止めるには、ユーザー設定の `env` で `CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING` を `1` にします
- **`sandbox.network.allowManagedDomainsOnly`**: サンドボックスに効く設定で、既定では `WebFetch` ツールはこのキーを読まないと書かれました
- **`sandbox.filesystem.denyRead`**: Linux と WSL2 では、作業ディレクトリーと書き込みを許したパスは、挙げたパスの中にあっても読めます
- **`useAutoModeDuringPlan`**: 管理設定か `--settings` の `false` は分類器の確認をオフにします。ユーザーかローカルのファイルの `false` でもオフにできますが、クラウドのセッションは無視することがあります
- **`wslInheritsWindowsSettings`**: `/etc/claude-code` を飛ばす場合が一覧になりました

- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#allowmanagedpermissionrulesonly)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#allowmanagedpermissionrulesonly)
- [すべての設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/settings-reference#filecheckpointingenabled)
- [All settings - Claude Code Docs (English)](https://code.claude.com/docs/en/settings-reference#filecheckpointingenabled)

## 5. desktop-ssh-admin のフックの写しと退職者の手順が整理された

**プラグインのフックを管理設定に写す手順が、2 つの h4 から、h3「Define a plugin's hook that blocks actions on a remote machine」の 11 段階の手順にまとまりました。** 確かめ方も変わり、スクリプトに目印のファイルを作らせる代わりに、止めるときのメッセージに目印の言葉を加え、その言葉とともに操作が止まれば合格です。確かめた後に言葉を外します。

**h3「Record which files a session reads or writes」ができました。** セッションが読み書きしたファイルを記録するには、Linux の `auditd` のように、リモートのマシンの側で監査します。SSH サーバーの SFTP のログには、Claude Code がマシンで直接読み書きするファイルと、Claude Desktop が読み、保存し、転送するファイルの一部が残りません。`Subsystem sftp` の `-R`（読み取り専用）のようなオプションも、サーバーの SFTP を通らないアクセスには効きません。

**メンバーを外した後の手順**（「End a member's sign-ins」）は、まだ一覧に残っている場合だけ、サインアウト・ディレクトリーの同期・もう一度確認、の 3 段階で行う形になりました。リモートのマシンを使うのをやめる手順には、残った接続を消す段階が加わっています。

- [組織の SSH セッションを管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh-admin#define-a-guardrail-hook)
- [Manage SSH sessions for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh-admin#define-a-guardrail-hook)
- [組織の SSH セッションを管理する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop-ssh-admin#record-which-files-a-session-reads-or-writes)
- [Manage SSH sessions for your organization - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop-ssh-admin#record-which-files-a-session-reads-or-writes)

## 6. desktop でフォルダーを外す手順と CLI からの移動が広がった

- **フォルダーを外す**（「Add or remove folders in a session」）: Claude Desktop v18.57950.1 以降では、セッションの詳細のパネルの **Environment** カードでフォルダーの名前を右クリックし、**Remove folder** を選びます。外したフォルダーにも、親のフォルダー、`permissions.additionalDirectories`、Auto か Bypass permissions のモードを通して Claude が届くことがあります
- **CLI のセッションの移動**（h3「Move a CLI session into Desktop」）: `/desktop` が、Claude Console のアカウントと API キーでも使えるようになりました。その場合は、セッションの写しか新しいセッションかなど、何を開くかを尋ねます。v2.1.347 以降（機能フラグを取得していれば v2.1.339 以降）が要り、LLM ゲートウェイを通すと使えません。他社のプロバイダーと Claude apps gateway のセッションでも使えません
- **ファイルのペインでの編集**: Claude Desktop v19.28495.1 以降では、Linux のマシンへの SSH セッションと WSL のセッションでも、ほとんどのテキストファイルを編集できます。これまでは、SSH と WSL では表示だけでした
- **プルリクエスト**: **Auto-fix** と **Merge when ready** の説明が、SSH と WSL のセッションにも広がりました。SSH と WSL では、自分のアカウントが作成者の github.com のプルリクエストで **Merge when ready** をオンにできます（これまでは無効でした）。**Auto-fix** が扱うコメントの作成者は、リポジトリーに push できる人か GitHub App です
- **コンピューターの操作**: Windows の Pro・Max・Ultra でも、許したアプリの中でバックグラウンドで動けます（これまでは macOS 15 以降だけ）
- **ワークツリーのセッションの MCP サーバー**（新しい h4）: **Worktree** をオンにすると、`.mcp.json`・`~/.claude.json`・プラグインの stdio のサーバーは、メインのチェックアウトで始まります（リポジトリーのサブフォルダーで開いた SSH のセッションのように、ワークツリーで始まるものもあります）。ワークツリーで走らせるには、ターミナルで `claude --worktree` を使います
- **そのほか**: 金融・危険の高いサイト・社内のサイトでは、Auto と Bypass permissions のモードでも承認を求めることがあります。`claude_desktop_config.json` のサーバーは、同時に複数の写しが走ることがあります。チャットを移したときにパソコンに残る写しには、組織のチャットの保持期間が効きません

- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#add-folders-to-a-session)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#add-folders-to-a-session)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#move-a-cli-session-into-desktop)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#move-a-cli-session-into-desktop)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#open-and-edit-files)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#open-and-edit-files)

## 7. chrome のタブの扱いとツールがないときの対処が節になった

**「Capabilities」の h2 が外れ、できることは「Example workflows」に任せる形になりました。** 使えない構成（API キー、`claude setup-token` のトークン、WSL、他社のプロバイダー）は「Prerequisites」の一覧にまとまっています。

- **「Browser tabs after you clear, exit, or switch sessions」**: 手元のセッションで `/clear` を打つと、Claude が開いたタブのグループを、開いているページごと閉じます。例外は、バックグラウンドのサブエージェントのようなエージェントがまだ動いている場合（ページは残る）と、VS Code で v2.1.347 以降、`@browser:` の一覧から選んだ既存のタブです。終了するか `/resume` などで切り替えたときは、空の新しいタブだけのグループを閉じます
- **「Browser tools are missing」**: `mcp__claude-in-chrome__*` のツールがないと Claude が言うときは、`/chrome` の `Status` の行を見ます。**Enabled**・**Not connected**・**Turned off in /mcp**・**Not enabled in this session** のそれぞれの対処が載りました

- [Chrome で Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/chrome#browser-tabs-after-you-clear-exit-or-switch-sessions)
- [Use Claude Code with Chrome - Claude Code Docs (English)](https://code.claude.com/docs/en/chrome#browser-tabs-after-you-clear-exit-or-switch-sessions)
- [Chrome で Claude Code を使用する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/chrome#browser-tools-are-missing)
- [Use Claude Code with Chrome - Claude Code Docs (English)](https://code.claude.com/docs/en/chrome#browser-tools-are-missing)

## 8. mcp のクライアントが v2 だけになり互換モードができた

**v2.1.323 以降の Claude Code は、v2 のクライアントのランタイムだけで MCP サーバーにつなぐ、と書かれました**（「MCP client runtimes」）。これまでは、v1 と v2 の 2 つがあり、`MCP_SDK_GENERATION` で選べると説明していました。

**`MCP_SDK_GENERATION=v1` を設定すると、v2 のランタイムが「互換モード」で走ります**（h4「Compatibility mode」）。互換モードでは次のようになります。

- どのサーバーにも、プロトコルのリビジョン 2026-07-28 より前のハンドシェイクでつなぎます（`MCP_PROTOCOL_NEGOTIATION` の値は効かない）
- ツールの呼び出しが MCP のタスクになりません
- OAuth のサインインで、発行者が想定と違うか欠けていても続けます
- OAuth のトークンの要求が、localhost 以外の `http://` のエンドポイントに行くことがあります

認可サーバーの取り違えの攻撃の間にサインインが成立しうることと、認証情報が暗号化されずに通りうることが警告され、サーバーが変数なしで動くようになったら外すよう書かれています。

**ほかの変更は次のとおりです。**

- **拒否したサーバー**: 尋ねられたときに拒んだプロジェクトのサーバーは、プロジェクトのフォルダーで `claude mcp reset-project-choices` を実行してから `claude` を始め、承認します
- **イベントの購読**: 自分のメッセージがないまま Claude が 20 回応答すると、イベントへの応答が止まります。再開するにはメッセージを送ります。これまでは、Remote Control がオンなら最大 30 分で購読が終わる、と書かれていました
- **通知のストリーム**: 閉じ続けると、次の試みまで約 6 時間待つか、その接続では試みるのをやめることがあります
- **チャネルのサーバー**: 前のハンドシェイクにとどめるには `MCP_PROTOCOL_NEGOTIATION` を `legacy` にします。ほかのサーバーにも新しいリビジョンを尋ねなくなります
- **ツールの検索**: デスクトップアプリの Code タブでは、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定しても、ツールの検索がオンのままのことがあります。オフにするには `ENABLE_TOOL_SEARCH` も `false` にします

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#mcp-client-runtimes)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#mcp-client-runtimes)
- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#compatibility-mode)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#compatibility-mode)

## 9. claude-apps-gateway-config に 5.6 のモデルを出す手順が載った

- **「Offer Opus 5.6 or Sonnet 5.6」**: ゲートウェイのサーバーを v2.1.354 以降にし、`models` に組み込みの ID で、古い Opus か Sonnet の項目より前に挙げます。アップストリームの一覧かポリシーの `availableModels` が除いていれば、そこにも加えます
- **「Default models for gateway sessions」**: `/login` でゲートウェイにサインインした開発者は Opus で始まります。Claude Code v2.1.352 以降はゲートウェイが出す最新の Opus、それより前は Opus 4.7 です。`models` に Opus を挙げたなら、新しい版を先に書きます（後に書くと飛ばされることがある）。Opus を出していなければ Sonnet で始まります
- **「Pin Opus and Sonnet versions for gateway sessions」**: 版を固定するには、開発者の管理設定で `ANTHROPIC_DEFAULT_OPUS_MODEL` と `ANTHROPIC_DEFAULT_SONNET_MODEL` を設定します
- **「Reject most programs other than Claude Code」**: `policies` の隣に `require_loaded_settings: true` を書くと、管理設定を読み込んだ Claude Code が送るヘッダーのないモデルの要求に `403` を返します。ゲートウェイの各レプリカに v2.1.340 以降と、Claude Code の設定を持つポリシーが少なくとも 1 つ要ります。ヘッダーを写したプログラムは通ります。オンにする前に、開発者の Claude Code を v2.1.340 以降、Claude Desktop を v18.57950.0 以降にし、各ポリシーの `env` に `CLAUDE_CODE_GATEWAY_HINT_HEADERS: "1"` を加えて 1 時間待ちます。`claude plugin eval` は動かなくなります

ポリシーでは、`best` を `opus` に置き換えるよう書かれました（ゲートウェイは `best` をモデルに対応づけない）。1 つのチームのアップストリームだけにあるモデルは、独自の ID で `models` に挙げます。

- [Claude apps gateway 設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-config#offer-a-later-opus-or-sonnet)
- [Claude apps gateway configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-config#offer-a-later-opus-or-sonnet)
- [Claude apps gateway 設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-config#which-opus-and-sonnet-versions-developers-get)
- [Claude apps gateway configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-config#which-opus-and-sonnet-versions-developers-get)
- [Claude apps gateway 設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-apps-gateway-config#reject-most-programs-other-than-claude-code)
- [Claude apps gateway configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-apps-gateway-config#reject-most-programs-other-than-claude-code)

## 10. agent-sdk/typescript に alpha の関数が 4 つ加わった

**h3「Alpha functions for session forks, Remote Control, and usage stats」ができました**（Agent SDK v0.3.354 以降）。

- **`copyTranscriptForFork()`**: フォークのために、セッションのトランスクリプトをアプリが渡す書き込みのストリームに写します。各メッセージの UUID を保ちたいときに `forkSession()` の代わりに使います
- **`copySubagentsForFork()`**: サブエージェントのトランスクリプトをフォークに写します
- **`loadRemoteControlHost()`**: アプリから手元のフォルダーを Remote Control で使えるようにする関数を返します
- **`readUsageStats()`**: 手元のトランスクリプトから、`/stats` と同じ方法でセッション・メッセージ・トークンを数えます

**型の欄も加わりました。**

- MCP サーバーの設定（stdio・SSE・HTTP）の `timeout` と `alwaysLoad`
- `SessionStartHookInput` の `seconds_since_last_response`・`context_tokens`・`prompt_cache_likely_expired`・`estimated_cache_write_usd`
- `ReportFindings` の `severity`（`important`・`pre_existing`・`nit`。v2.1.328 以降）
- `Glob` と `Grep` の出力の `stoppedByMessage`（送ったメッセージが検索を止めたとき `true`）と、`ScheduleWakeup` の出力の `outsideLoop`（どちらも v2.1.354 以降）
- `AccountInfo` の `apiProvider`、`SDKStatusMessage` の `compact_result` と `compact_error` など

`SdkBeta` の節からは、`context-1m-2025-08-07` のベータが Sonnet 4.5 と Sonnet 4 で終了したという警告が外れ、1M のウィンドウで走らせるモデルの選び方になりました。

- [Agent SDK リファレンス - TypeScript - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/typescript#alpha-fork-remote-control-and-usage-functions)
- [Agent SDK reference - TypeScript - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/typescript#alpha-fork-remote-control-and-usage-functions)

## 11. claude-projects にプロジェクトの間のやり取りが加わった

**プロジェクトの間のメッセージと読み取り、手元のセッションの移動、14 日後の自動の削除は、ハイライト 3 のとおりです。** ほかの変更は次のとおりです。

- **セッションをプロジェクトに入れるメニュー**: **Continue in project** と **Move to project** は、セッションのサイドバーのメニューか、その **Move** のサブメニューにあります。Team ではクラウドのセッションに **Move to project** を使い、Enterprise では自分で作業を持ち込みます
- **移したクラウドのセッションのスレッド**: 自分が添付したファイルは入り、Claude が作ったファイルは入りません。これまでは、添付ファイルは入らない、と書かれていました
- **手元のセッション**: 「自分のマシンで始めたセッションはプロジェクトに加えられない」という制限の項目が外れました
- **設定の表**: **Let Claude access this project from elsewhere**（既定はオフ）と **Let this project and other projects message each other**（既定はオン）の行が加わりました

- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#start-from-an-existing-cloud-session)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#start-from-an-existing-cloud-session)
- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#read-another-project)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#read-another-project)
- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#move-a-local-session)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#move-a-local-session)

## 12. fast-mode に Opus 5.6 の扱いの節ができた

**Anthropic API（サブスクリプションを含む）では、Opus 5.6 の fast mode は一般には使えません**（h3「Opus 5.6 and fast mode」）。fast mode がオンだと、Claude Code はできる所で Opus 5.5 を使います。

- **新しいセッション**: 既定のモデルか保存した `opus` が Opus 5.6 になる場合、ターミナル・VS Code・Agent SDK のセッションは、Opus 5.6 を選ぶまで、Opus 5.5 で fast mode の料金で始まります
- **Opus 5.6 を選んだ場合**: `/fast` が **ON** と示しても、標準の速度で走ります。fast mode に戻すには `/model claude-opus-5-5` を実行します
- **バックグラウンドのセッション**: Opus 5.5 には切り替わらず、Opus 5.6 が標準の速度で走ります
- **フォールバックの後**: 印の付いた要求の後に Opus 5 のような fast mode のあるモデルへ移ると、その後のターンに fast mode の料金がかかることがあります

**Google Cloud の 2 つのプロバイダーでは、Opus 5.6 の fast mode を使えます**（v2.1.354 以降）。Agent Platform では、グローバルのリージョンか US・EU のマルチリージョンで走らせます。Claude Models on Google Cloud (Anthropic managed) での料金は、100 万トークンあたり入力 $8・出力 $40 です。どちらのプロバイダーでも、Claude Desktop の Code タブでは使えません（Agent Platform では、Code タブの Opus 5.6 は標準の速度）。

非対話モードで `/fast` を使うには、`claude -p "Summarize this project" --model claude-opus-5-5 --settings '{"fastMode": true}'` のように `--settings` で fast mode を渡してセッションを始めます。ページの冒頭の「What to know」の一覧は外れ、要件と料金の節へのリンクになりました。

- [fast mode で応答を高速化 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/fast-mode#opus-5-6-and-fast-mode)
- [Speed up responses with fast mode - Claude Code Docs (English)](https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode)
- [fast mode で応答を高速化 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/fast-mode#use-fast-mode-on-agent-platform)
- [Speed up responses with fast mode - Claude Code Docs (English)](https://code.claude.com/docs/en/fast-mode#use-fast-mode-on-agent-platform)

## 13. best-practices の言い切りが条件付きの書き方に改められた

**Claude がすることの言い切りが、「できる」「することがある」という書き方に直されています。** たとえば、サブエージェントへの委任は「自分で委任する」から「委任できる」になり、自分でやってしまったなら、プロンプトでサブエージェントを頼むよう書かれました。管理設定も「個人の設定では上書きできない」が外れ、「開発者が変えられること」へのリンクが付きました。

**手順の確かめ方が具体的になりました。**

- **`CLAUDE.md`**: 読み込まれたかは、Remote Control をオフにした新しいセッションで `/context all` を実行し、**Memory files** の一覧で確かめます。リポジトリーに `AGENTS.md` があれば、`CLAUDE.md` か `CLAUDE.local.md` を加えるまで Claude がそれを読みます。両方を読ませるには、加えたファイルに `AGENTS.md` をインポートします
- **Stop フック**: 型のエラーをわざと入れてから質問し、Claude がコンパイラーのエラーを受け取ることを確かめます
- **失敗したフック**: クラッシュやタイムアウトでも操作を止めるには、`PreToolUse` のようなイベントのフックに `onFailure: "block"` を加えます
- **独立したレビュー役**: 別のセッションに同じチェックアウトをレビューさせ、指摘を貼り付けるか、レビュー役に送らせます

- [Claude Code のベストプラクティス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/best-practices#keep-claude-md-short)
- [Best practices for Claude Code - Claude Code Docs (English)](https://code.claude.com/docs/en/best-practices#keep-claude-md-short)
- [Claude Code のベストプラクティス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/best-practices#know-what-subagents-cost)
- [Best practices for Claude Code - Claude Code Docs (English)](https://code.claude.com/docs/en/best-practices#know-what-subagents-cost)

## 14. amazon-bedrock にデータ保持とリージョンの外に出る場合の節ができた

**データ保持の h4 はハイライト 2 のとおりです。** 固定しないときの既定は、Invoke API の `us-*` リージョンの例で、主のモデルが `us.anthropic.claude-opus-5-6`、小さい高速のモデルが `us.anthropic.claude-sonnet-5-6` になりました（これまでは Opus 5.5 と Sonnet 4.5）。

**h3「When a default model would run outside your region」ができました。** Invoke API では、リージョンのプレフィックスの下で古い版を保つことがあります。

- EU かアジア太平洋のプレフィックスでは、アカウントが 5.6 をリージョンのプレフィックスで挙げるまで、Opus 5.5 と Sonnet 4.5 が既定のままです
- `<model> would run outside your AWS region` と出たら、そのセッションは古い版を使っています
- それでも `global.` の推論プロファイルに要求が行くことがあります。新しい版を Anthropic のモデル ID で選んだ場合、アカウントが 2 つの版を `global.` だけで挙げている場合、EU でもアジア太平洋でもないプレフィックスで起動時の確認が時間切れになった場合です

**起動時の確認は、固定したかどうかで場合分けされました**（「Startup model checks」）。固定していないモデルにクォータがないと、要求が失敗することがあります。v2.1.354 以降は、プロジェクト・ローカル・`--settings` の `env` にある固定については、更新を促しません。モデルを固定した後に、`/model` のピッカーから古い版を隠す手順へのリンクも付いています。

- [Amazon Bedrock 上の Claude Code - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/amazon-bedrock#when-a-default-model-would-run-outside-your-region)
- [Claude Code on Amazon Bedrock - Claude Code Docs (English)](https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region)
- [Amazon Bedrock 上の Claude Code - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/amazon-bedrock#startup-model-checks)
- [Claude Code on Amazon Bedrock - Claude Code Docs (English)](https://code.claude.com/docs/en/amazon-bedrock#startup-model-checks)

## 15. github-enterprise-server のマーケットプレイスとトラブルシューティングが整理された

**claude.ai の組織のプラグイン設定に GHES のマーケットプレイスを加えるための条件が、一覧になりました。** Owner の役割（Enterprise では **Libraries** の権限が **Can manage** のカスタムの役割でもよい）、マーケットプレイスのリポジトリーを読める自分の GitHub Enterprise のアカウントの接続、そのリポジトリーに入れた GitHub App、の 3 つです。

管理設定で配る場合は、`extraKnownMarketplaces` に完全な git の URL を書きます。`owner/repo` の短い形は github.com を指し、SSH はホストの鍵を信頼していないマシンで失敗するので、HTTPS を勧めています。

**トラブルシューティングも手順の形になりました。** クラウドのセッションが「Authentication failed while accessing the repository」で止まったら、claude.ai/code のリポジトリーの選択から自分の GitHub Enterprise のアカウントをつなぎ、新しいセッションを始めます。`claude --cloud` のクローンのエラーでは、Owner に、管理者のセットアップと GitHub App、登録したホスト名と git のリモートの一致を確かめてもらいます。

- [Claude Code と GitHub Enterprise Server - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/github-enterprise-server#plugin-marketplaces-on-ghes)
- [Claude Code with GitHub Enterprise Server - Claude Code Docs (English)](https://code.claude.com/docs/en/github-enterprise-server#plugin-marketplaces-on-ghes)
- [Claude Code と GitHub Enterprise Server - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/github-enterprise-server#cloud-session-fails-to-clone-repository)
- [Claude Code with GitHub Enterprise Server - Claude Code Docs (English)](https://code.claude.com/docs/en/github-enterprise-server#cloud-session-fails-to-clone-repository)

## 16. plugin-evals に mod が許した呼び出しの扱いが載った

**プラグインの mod は、`--allow-tools` で与えた許可を超えるツールの呼び出しを許せる、と書かれました**（Claude Code の組み込みの防御が止める場合を除く）。「a plugin's permission hook approved calls」か「tried to allow calls」と出たら、mod が、実行の許可の確認では通らない呼び出しに `allow` と答えたことを示します。止めるには、mod の `tool.check` のハンドラーを直して走らせ直します。

JSON の結果には、そうした呼び出しを記録する `cases[].arms.with[].pluginHookApprovals` が加わりました（v2.1.327 以降）。`approved` には走った呼び出しのツールの名前が、`refused` には拒まれたと記録された呼び出しの名前が入ります。

プラグインのディレクトリーを信頼するかの確認を飛ばす場合も、一覧になりました。すでに信頼している、入れたプラグインの名前で指した、`--trust-plugin` を渡した、の 3 つです。それ以外で、標準入力か標準出力がターミナルでないか `--json` のときは、尋ねられないので終了コード 1 になります。

- [evals でプラグインをテストする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugin-evals#plugin-hook-approvals)
- [Test plugins with evals - Claude Code Docs (English)](https://code.claude.com/docs/en/plugin-evals#plugin-hook-approvals)
- [evals でプラグインをテストする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugin-evals#trust-the-plugin-directory)
- [Test plugins with evals - Claude Code Docs (English)](https://code.claude.com/docs/en/plugin-evals#trust-the-plugin-directory)

## 17. managed-settings にルールの制限の抜け道が書かれた

**`allowManagedPermissionRulesOnly` を設定しても、開発者はサンドボックスを広げる allow のルールを加えられる、と書かれました**（「What a developer can change」）。`WebFetch(domain:...)` のルールは、`allowManagedDomainsOnly` を `true` にすると止められます。`Edit` のルールは、開発者のユーザー設定か `--settings` のファイルにあるものを締め出せません。

「Deploy a managed settings file」には、`Read` のルールだけでは、スクリプトと MCP サーバーのようなプログラムが止めたファイルを開けると書かれ、走らせてよい MCP サーバーを管理された許可リストで制限するよう案内しています。

**管理設定が「ある」とみなす条件も分かれました**（「When an admin document counts as present」）。大きすぎて読めない HKLM の値と、WSL の外では Windows がアクセスを拒む HKLM の値も含みます。`forceRemoteSettingsRefresh` は、サーバー管理の設定を取得するセッションが、起動時に新しい取得を待ち、失敗すれば終わる、という説明になりました。

- [管理設定をデプロイする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/managed-settings#what-a-developer-can-change)
- [Deploy managed settings - Claude Code Docs (English)](https://code.claude.com/docs/en/managed-settings#what-a-developer-can-change)
- [管理設定をデプロイする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/managed-settings#deploy-a-managed-settings-file)
- [Deploy managed settings - Claude Code Docs (English)](https://code.claude.com/docs/en/managed-settings#deploy-a-managed-settings-file)

## 18. permissions に MCP のパラメーターのルールの節ができた

**2 つの h4 の内容はハイライト 4 のとおりです。** 組み込みのツールでパラメーターを当てられるのは、値が文字列・数値・真偽値の場合だけだと書かれました。MCP ツールのルールに使うツールとパラメーターの名前は、「Check the parameters Claude sends」の手順で確かめます。

`permissions.blockReadsOutsideWorkingDirectories` は MCP サーバーが開くファイルを制限しない、という一文も加わりました。`WebFetch(domain:*)` の allow で届くホストは、サンドボックスの設定が拒まないものに限られます。このページは `llms-full.txt` に 2 回載っていて、2 つ目にも同じ変更が入っています。

- [権限を設定する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/permissions#match-a-parameter-on-an-mcp-tool)
- [Configure permissions - Claude Code Docs (English)](https://code.claude.com/docs/en/permissions#match-a-parameter-on-an-mcp-tool)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **3 ファイル**（`llms.txt`・`llms-full.txt`・見出しマップ）で、対象期間に 6 回の取り込みがありました（2026年12月20日から2026年12月25日までの断面。2026年12月26日の断面はその前と同じ内容です）。内容が変わったのは **150 ページ**（changelog を含む）で、新しいページはありません。以下は、大幅更新の 18 ページを除くページの変更と、changelog に加わった **v2.1.354〜v2.1.358 の 164 項目**です。changelog の項目には「Added:」「Changed:」「Improved:」か、末尾の版を付けています。新着情報（whats-new）のページはありません。

**新機能**

- **効果の大きい仕事を探す `/big-bets` ができた**（`claude-code-on-the-web` の h2「Find high-value work with `/big-bets`」・`commands`・`feature-availability`・`hipaa-setup`、v2.1.354 以降）。収益か節約につながる最も大きな仕事を探すクラウドのセッションを、どの許可モードからでも auto モードで始めます。`/big-bets cut our cloud bill` のように分野や案を添えられます。約 1 時間作業し、結果をアーティファクトとして公開します。リポジトリーをアップロードするかはダイアログに出ます。公開ベータで、Max・Ultra・Team から少しずつ展開中です（表では Pro は対象外、Team は Premium のシート、Enterprise は Owner がオンにした場合）。HIPAA の構成の組織では使えず、**Allow self-hosted environments** がオンの組織では、アップロードが要る実行が止まります — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#big-bets) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#big-bets)
- **auto モードの Claude が deny のルールを読めると書かれた**（`auto-mode-config` の h3「Claude can read your deny rules」）。止められる操作を避けるために読み、返答でルールを引用することもあるので、ルールの文に秘密を書かないよう案内しています。対象は、ユーザー設定と管理設定の `autoMode.hard_deny`・`autoMode.soft_deny` と、ユーザー・プロジェクト・管理設定の `permissions.deny` です — [日本語](https://code.claude.com/docs/ja/auto-mode-config#claude-can-read-your-deny-rules) / [English](https://code.claude.com/docs/en/auto-mode-config#claude-can-read-your-deny-rules)
- **`claude -p` の途中のターンの答えを読めるようになった**（`headless` の h4「Read answers when background work starts another turn」）。`json` の出力の `result` には最後のターンの文だけが入り、v2.1.353 以降は、前のターンの答えが `earlier_results` の配列に古い順で入ります。サブエージェントを待つのを 10 分の上限でやめたかを、標準エラーの `Background tasks still running` で確かめる h4 もできました — [日本語](https://code.claude.com/docs/ja/headless#read-answers-when-background-work-starts-another-turn) / [English](https://code.claude.com/docs/en/headless#read-answers-when-background-work-starts-another-turn)
- **CLI のコンピューターの操作で、Claude がバックグラウンドで作業できると載った**（`computer-use` の h3「Background and full control」、macOS 15 以降・v2.1.340 以降）。Claude が作業する間も Mac を使えます。画面全体が要るときは、前の承認が有効な場合を除いて尋ねます。尋ねずに全体を任せるには、`/config` の **How Claude uses the apps you allow** を **Full control** にします。ほかのアプリが隠れるのは、画面全体を任せたときだけになりました — [日本語](https://code.claude.com/docs/ja/computer-use#background-and-full-control) / [English](https://code.claude.com/docs/en/computer-use#background-and-full-control)
- **セッションをピッカーでアーカイブできるようになった**（`sessions` の h3「Archive a session」）。ピッカーのキーの案内に出ていれば、`Ctrl+E` でアーカイブか取り消し、`Ctrl+S` でアーカイブしたセッションの表示を切り替えます。機能フラグを取得していれば、`claude --continue` はアーカイブしたセッションを飛ばします。トランスクリプトは、これまでどおり保持期間の規則で消えます — [日本語](https://code.claude.com/docs/ja/sessions#archive-a-session) / [English](https://code.claude.com/docs/en/sessions#archive-a-session)
- **effort のキーボードショートカットの行が加わった**（`interactive-mode`・`keybindings`）。`keybindings` には `chat:increaseEffort`（Shift+Up など）と `chat:decreaseEffort`（Shift+Down など）の操作が載りました。要件は大幅更新 1 を参照してください — [日本語](https://code.claude.com/docs/ja/keybindings#chat-actions) / [English](https://code.claude.com/docs/en/keybindings#chat-actions)
- **目標が条件の中の上限で終わった場合の h3 ができた**（`goal`）。`Goal ended by its own stop rule` は、`or stop after 20 turns` のような条件の中の上限か出口に達したことを示し、作業は終わっていないかもしれません。理由を読み、続けるなら新しい上限で設定し直します — [日本語](https://code.claude.com/docs/ja/goal#when-a-goal-ends-at-a-limit-in-its-condition) / [English](https://code.claude.com/docs/en/goal#when-a-goal-ends-at-a-limit-in-its-condition)
- **Claude Approvals の分類器を 1 つだけ走らせ直せるようになった**（`approvals-pull-requests` の h3「Rerun one classifier」）。`@claude approvals rerun <classifier>` を、コメントの 1 行目に単独で書きます（例: `claude/code_review`、`repo/change_risk`）。実行ごとに課金されます。新しい答えが届くまで前の答えが数えられることがあるので、合格しているチェックのプルリクエストは、走らせ直しが終わる前にマージされることがあります。`approvals-classifiers` には、同じ差分に 3 回答えた後の `repo/` の分類器は、ふつう最後の答えを繰り返すと書かれました — [日本語](https://code.claude.com/docs/ja/approvals-pull-requests#rerun-one-classifier) / [English](https://code.claude.com/docs/en/approvals-pull-requests#rerun-one-classifier)
- **PR Steward 自身の push のコードレビューを飛ばせるようになった**（`pr-steward-setup` の h2「Skip Code Review on PR Steward's pushes」・`code-review-costs`・`code-review-pull-requests`・`code-review-troubleshooting`）。**Organization settings > Claude Ship** の **Skip reviews of Steward's own pushes** を、組織かリポジトリーごとにオンにします。必須の **Claude Code Review** のチェックは合格のままなので、PR Steward のコミットがレビューなしでマージされうると警告され、先にブランチのルールで push ごとの承認を必須にするよう書かれています。飛ばしたチェックの題は **Code review skipped: PR Steward's own push** で、`@claude review` でレビューを頼めます — [日本語](https://code.claude.com/docs/ja/pr-steward-setup#skip-code-review-on-pr-steward’s-pushes) / [English](https://code.claude.com/docs/en/pr-steward-setup#skip-code-review-on-pr-steward’s-pushes)
- **PR Steward の進み具合のコメントを止められるようになった**（`pr-steward-pull-requests` の h3「Mute PR Steward's comments」）。1 つのプルリクエストなら `@claude steward mute`（書き込みの権限が要り、`claude-pr-steward-muted` のラベルが付く）、自分が開くすべてなら claude.ai の **Settings > Code** の **Mute Steward's progress comments** です。止めても、レビューのスレッドへの返信、質問への答え、注意が要るときのコメントは続きます — [日本語](https://code.claude.com/docs/ja/pr-steward-pull-requests#mute-pr-steward’s-comments) / [English](https://code.claude.com/docs/en/pr-steward-pull-requests#mute-pr-steward’s-comments)
- **プラグインを Anthropic のディレクトリーの基準で確かめられると載った**（`plugins/cli-reference` の「Check a plugin against Anthropic's directory」・`plugins/publish`、v2.1.305 以降）。`claude plugin validate ./your-plugin --profile directory --strict` は、提出を断られる問題が見つかると失敗します。ディレクトリーの確認の一部なので、提出前のチェックリストも行います。JSON の報告には `directory` の欄が加わりました — [日本語](https://code.claude.com/docs/ja/plugins/cli-reference#check-a-plugin-against-anthropics-directory) / [English](https://code.claude.com/docs/en/plugins/cli-reference#check-a-plugin-against-anthropics-directory)
- **デスクトップアプリでプラグインが更新されないときの対処ができた**（`plugins/troubleshooting`・`plugins/loading`）。セッションのフォルダーのターミナルで `claude plugin list` を実行し、スコープごとに `claude plugin update formatter@my-marketplace --scope project` のように更新してから、新しいセッションを始めます。SSH のセッションでは、SSH のホストと自分のパソコンの両方を確かめます — [日本語](https://code.claude.com/docs/ja/plugins/troubleshooting#a-plugin-doesnt-update-in-the-desktop-app) / [English](https://code.claude.com/docs/en/plugins/troubleshooting#a-plugin-doesnt-update-in-the-desktop-app)
- **mod でセッションのウィンドウのタイトルバーに色を付けられるようになった**（`plugins/mods/interface`）。`bg-title-bar` に 6 桁の 16 進の色を設定します。Claude Desktop v19.28495.1 以降（他社のプロバイダーでは v19.56994.1 以降）が要ります — [日本語](https://code.claude.com/docs/ja/plugins/mods/interface#color-the-title-bar-of-a-session-window) / [English](https://code.claude.com/docs/en/plugins/mods/interface#color-the-title-bar-of-a-session-window)
- **ゲートウェイのトークンを使うほかのプログラムの見つけ方と、TLS の鍵交換の変更への対処が載った**（`claude-apps-gateway-deploy`）。監査イベント `inference` の `user_agent`（ゲートウェイ v2.1.340 以降）が、`claude-cli/` で始まるか `Claude/` を含むかを確かめます。また、ゲートウェイを v2.1.354 以降に上げると、TLS の接続で X25519 の代わりに P-384 の鍵交換を使います。相手が接続を閉じるか無視すると、起動時に終わるか要求が失敗することがあり、`CLAUDE_GATEWAY_KEY_EXCHANGES=X25519MLKEM768:X25519:P-256:P-384:MLKEM1024` で X25519 に戻せます — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#boot-and-database-errors) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#boot-and-database-errors)
- **オーケストレーターのヘルスのエンドポイントを loopback だけにできると載った**（`self-hosted-environments-configuration`・`self-hosted-environments-reference`、v2.1.334 以降）。`--health-host 127.0.0.1` で始めます。既定では、`/healthz` と `/metrics` がすべてのネットワークインターフェースで認証なしに応答します。loopback だけにすると別の Pod からの Prometheus の収集は止まり、`httpGet` と `tcpSocket` のプローブは `exec` に替える必要があります — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-configuration#serve-orchestrator-health-endpoints-on-loopback-only) / [English](https://code.claude.com/docs/en/self-hosted-environments-configuration#serve-orchestrator-health-endpoints-on-loopback-only)
- **Windows の読み取り専用の Bash のコマンドの h3 ができた**（`tools-reference`・`env-vars`）。`cat notes.txt | grep TODO` のような一部のコマンドは、名前のプログラムを起動せずに Claude Code の中で走ることがあります。監査のツールのために Git Bash で走らせるには、`CLAUDE_CODE_DISABLE_IN_PROCESS_SHELL_READS=1` を設定します（v2.1.333 以降）。ツールの表には、クラウドのセッションでコネクターを探す `ListConnectors`・`SearchMcpRegistry`・`SuggestConnectors` と、`ReadNotifications` も加わりました — [日本語](https://code.claude.com/docs/ja/tools-reference#read-only-commands-on-windows) / [English](https://code.claude.com/docs/en/tools-reference#read-only-commands-on-windows)
- **Windows のインストールスクリプトのダウンロードのエラーの h3 ができた**（`troubleshoot-install`）。`Failed to get latest version`・`Failed to get manifest`・`Failed to download binary` が出たら、PowerShell では最初のコロンの後、CMD ではその上の `curl` の行にある具体的なエラーを探し、原因ごとに直します。npm の `Native package "<name>" not found in full` の行も加わりました — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#windows-install-script-download-errors) / [English](https://code.claude.com/docs/en/troubleshoot-install#windows-install-script-download-errors)
- **コネクターのツールを使う前に尋ねさせる h3 ができた**（`permission-modes`）。auto モードでは、**Needs approval** にしたコネクターのツールでも、Claude が尋ねずに使うことがあります。自分で始めるクラウドのセッションで先に尋ねさせるには、コネクターの設定で、選べればツールを **Always ask** にします。20 回止められて承認を求めたときに、その合計の数が戻ることも書かれました — [日本語](https://code.claude.com/docs/ja/permission-modes#connector-tools-set-to-needs-approval) / [English](https://code.claude.com/docs/en/permission-modes#connector-tools-set-to-needs-approval)
- **iOS シミュレーターで画面の要素を選んでチャットに加えられるようになった**（`desktop-ios-simulator`、Claude Desktop v18.58791.0 以降）。**Select element** を押して画面の要素をクリックし、**Add to chat** を選ぶと、画像やアクセシビリティのラベルなどが Claude に渡ります — [日本語](https://code.claude.com/docs/ja/desktop-ios-simulator#control-the-simulator-yourself) / [English](https://code.claude.com/docs/en/desktop-ios-simulator#control-the-simulator-yourself)
- **環境変数の行が加わった**（`env-vars`・`accessibility`）。スクリーンリーダーが新しい許可モードを読み上げられるよう画面の更新を待つ `CLAUDE_AX_ANNOUNCEMENT_HOLD_MS`（既定 `1000`・上限 `10000`、v2.1.288 以降）、最初の `init` メッセージに起動の各段階の時間を加える `CLAUDE_CODE_EMIT_STARTUP_TIMING`（v2.1.274 以降）、Agent Platform のリージョンの `VERTEX_REGION_CLAUDE_5_6_OPUS` と `VERTEX_REGION_CLAUDE_5_6_SONNET`（v2.1.354 で追加）です — [日本語](https://code.claude.com/docs/ja/env-vars#variables) / [English](https://code.claude.com/docs/en/env-vars#variables)
- **VS Code のシステム通知の設定が加わった**（`vs-code-settings`、v2.1.354）。`systemNotifications`（既定は `false`）をオンにすると、別のウィンドウにいる間に、Claude が終わったか答えが要るときに OS の通知が出ます。**New Look** の設定がオンである必要があります — [日本語](https://code.claude.com/docs/ja/vs-code-settings#keyboard-and-session-settings) / [English](https://code.claude.com/docs/en/vs-code-settings#keyboard-and-session-settings)
- **SSH のセッションが、走らせる場所の一覧に加わった**（`how-claude-code-works`・`platforms`・`remote-control`）。`ssh` でログインできるリモートのマシンを、Claude Desktop の **Code** タブで選んで使います。`platforms` には、ノートパソコンを閉じた後もタスクが続きうると書かれています — [日本語](https://code.claude.com/docs/ja/platforms#work-when-you-are-away-from-your-terminal) / [English](https://code.claude.com/docs/en/platforms#work-when-you-are-away-from-your-terminal)
- **Agent SDK の欄が加わった**（`agent-sdk/python`・`agent-sdk/user-input`・`agent-sdk/hooks`）。Python の `Glob` と `Grep` の出力に `stoppedByMessage` が加わり（v2.1.354 以降）、`canUseTool` のコールバックは、サンドボックスのコマンドがネットワークを要るときに `"SandboxNetworkAccess"` という名前も受け取れます（ホストは入力の `host`）。`ExitPlanMode` の計画をフックで変えるときは、`planFilePath` のファイルに書きます — [日本語](https://code.claude.com/docs/ja/agent-sdk/user-input#detect-when-claude-needs-input) / [English](https://code.claude.com/docs/en/agent-sdk/user-input#detect-when-claude-needs-input)
- Added: Claude Opus 5.6（`claude-opus-5-6`）。ほとんどのプランとプロバイダーで既定の Opus になりました。1M コンテキストで、100 万トークンあたり入力 $4・出力 $20 です（詳細はハイライト 1 参照）（v2.1.354）
- Added: Claude Sonnet 5.6（`claude-sonnet-5-6`）。ほとんどのプランとプロバイダーで既定の Sonnet になりました。1M コンテキストで、100 万トークンあたり入力 $2・出力 $10 です（詳細はハイライト 1 参照）（v2.1.354）
- Added: Google Cloud の Agent Platform（Vertex）と Claude Models on Google Cloud (Anthropic managed) での Opus 5.6 の fast mode（v2.1.354）
- Added: 対応するコネクターへの手元のファイルの送信（ターミナル・VS Code・デスクトップアプリ。`-p` では使えない）。コネクターごとに、最初のファイルの前に Claude が確認します。Team と Enterprise では、Owner が File transfers をオンにします（v2.1.354）
- Added: コネクターが渡すファイルの保存。`~/.claude/projects` の下の `connector-downloads` に入ります（ターミナル・VS Code・デスクトップアプリ。`-p` では使えない）。Team と Enterprise では、Owner が File transfers をオンにします（v2.1.354）
- Added: Shift+Up/Down での effort の変更（Apple Terminal では Ctrl+X の後に = か -）。クラウドのプロバイダーでは新しいモデルだけで使え、Claude apps gateway と、テレメトリーをオフにした Claude API では使えません（anthropics/claude-code#61904）（v2.1.354）
- Added: `sandbox.filesystem.ask`。サンドボックスのコマンドが、プロンプトで許すまで開けないパスを挙げます（詳細はハイライト 4 参照）（v2.1.354）
- Added: 会話がデスクトップアプリか別のターミナルでまだ開いているときに、ターミナルで再開すると出る知らせ。2 つは互いの作業を見られないためです（v2.1.354）
- Added: 自動メモリーの `MEMORY.md` が読み込みの上限（200 行か 25KB）を超えたときの、起動時の警告と `/status` の行（v2.1.354）
- Added: fullscreen で幅の広い表とコードブロックをマウスで横にスクロールする機能（他社のプロバイダーを除く）。`CLAUDE_CODE_HORIZONTAL_SCROLL=0` にすると、スクロールの代わりに折り返します（v2.1.354）
- Added: iTerm2 3.7.9 以降の fullscreen のトランスクリプトでの画像のサムネイル（tmux と他社のプロバイダーを除く）（v2.1.354）
- [VSCode] Added: 別のウィンドウにいる間に Claude の用があるときの、新しい見た目での任意のシステム通知（`claudeCode.systemNotifications` でオンにする）（v2.1.354）
- [VSCode] Added: `DISABLE_PROMPT_CACHING` か、`DISABLE_PROMPT_CACHING_OPUS` のようなモデルごとの変数がプロンプトキャッシュをオフにしているときの、閉じられる警告（v2.1.354）
- [Code Review] Added: Code Review の管理設定での、リポジトリーごとの任意の月の支出上限。各リポジトリーの既定か、1 つだけの上限を設定でき、忙しいリポジトリーが予算を使い切るのを防げます（v2.1.354）

**機能改善**

- **サブエージェントを同時に走らせる数の既定が、メモリーの量で決まると書かれた**（`sub-agents`・`env-vars`・`agent-sdk/subagents`、v2.1.349 以降）。メモリーが 4 GB を超えるマシンでは 64、4 GB 以下では 32 です。これまでは「少なくとも 20」と書かれていました。`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` で変えられます。`/subtask` のフォークと再開したサブエージェントは数に入りますが、上限では止まりません — [日本語](https://code.claude.com/docs/ja/sub-agents#concurrent-subagent-limit) / [English](https://code.claude.com/docs/en/sub-agents#concurrent-subagent-limit)
- **effort を変えてもキャッシュが残る範囲が広がった**（`prompt-caching`）。対象は Fable 5.1 以降・Opus 5.5 以降・Sonnet 5.5 以降・Haiku 5.5 で、v2.1.347 以降は Amazon Bedrock・Agent Platform・Claude apps gateway でも残ります。`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定しているか HIPAA の構成のときは、次の要求がキャッシュに当たりません。組織でキャッシュの方針を配る h3 もできました — [日本語](https://code.claude.com/docs/ja/prompt-caching#models-that-keep-cached-context-when-effort-changes) / [English](https://code.claude.com/docs/en/prompt-caching#models-that-keep-cached-context-when-effort-changes)
- **モバイルとウェブから使えるコマンドが増えた**（`remote-control`）。v2.1.345 以降で機能フラグを取得していれば、`/plan` と `/subtask`（タスクを引数で渡す）、`/autofix-pr`、`/ultrareview` を使えます。信頼するデバイスの確認には、そのデバイスで使えるパスキーが要り、なければサインインし直します。新しいデバイスを登録すると、メンバーにメールが届きます — [日本語](https://code.claude.com/docs/ja/remote-control#limitations) / [English](https://code.claude.com/docs/en/remote-control#limitations)
- **Code Review が `AGENTS.md` も読むと書かれた**（`code-review-customize`）。リポジトリーのルートと、変えたファイルの親のディレクトリーに、`CLAUDE.md` の有無にかかわらず置けます。見出しも「Use CLAUDE.md or AGENTS.md for project-wide rules」になりました — [日本語](https://code.claude.com/docs/ja/code-review-customize#use-claude-md-for-project-wide-rules) / [English](https://code.claude.com/docs/en/code-review-customize#use-claude-md-for-project-wide-rules)
- **フォークのプルリクエストの作成者の数え方が書き直された**（`approvals-policy`・`approvals-github-rules`・`approvals-pull-requests`）。`"!pr/authors"` は「分かっている作成者」を除くもので、フォークでは誰が push したかを Approvals が見逃すことがある、と書かれました。「フォークのプルリクエストでは、作成者を除く席に承認が数えられない」という記述は外れています。`pr/authors` の条件の `bot:claude` は、github.com では、クラウドのセッションが作って署名したコミットにも当たることがあり、書き込みの権限のある人なら誰でもそうしたコミットを作れると警告されています — [日本語](https://code.claude.com/docs/ja/approvals-policy#whether-a-pull-request’s-author-counts) / [English](https://code.claude.com/docs/en/approvals-policy#whether-a-pull-request’s-author-counts)
- **変更ファイルの多いプルリクエストの扱いが h2 になった**（`approvals-policy` の「Pull request size limits」）。変更が数千ファイルでも評価できますが、分類器の結果が `incomplete` になることがあり、答えを得るにはプルリクエストを分けます。**Change too large to evaluate** は、多すぎて一覧にできない場合になりました（これまでは 2,000 ファイル以上） — [日本語](https://code.claude.com/docs/ja/approvals-policy#pull-request-size-limits) / [English](https://code.claude.com/docs/en/approvals-policy#pull-request-size-limits)
- **ultrareview の要件が加わった**（`ultrareview`・`self-hosted-environments`）。組織の **Allow self-hosted environments** がオンの間は始まりません。機能フラグの取得も要ります — [日本語](https://code.claude.com/docs/ja/ultrareview#requirements) / [English](https://code.claude.com/docs/en/ultrareview#requirements)
- **auto モードの分類器のモデルの確かめ方が、順に確かめる原因の表になった**（`permission-modes` の h4「Troubleshoot your classifier model」）。`CLAUDE_CODE_AUTO_MODE_MODEL` に Opus 5 以降か Sonnet 5.5 以降を設定しても受け付けず、既定の分類器のモデルを使います。`ANTHROPIC_DEFAULT_SONNET_MODEL` が Sonnet 5.5 以降か Opus 5.5 以降なら、分類器は Sonnet 5 です — [日本語](https://code.claude.com/docs/ja/permission-modes#classifier-model-not-reviewing) / [English](https://code.claude.com/docs/en/permission-modes#classifier-model-not-reviewing)
- **LLM ゲートウェイの周辺の手順が改められた**（`llm-gateway-connect`・`llm-gateway-rollout`・`llm-gateway-protocol`・`llm-gateway`・`third-party-integrations`）。GitHub Actions では、`anthropic_api_key` の入力を外し、アクションのステップの `env` に `ANTHROPIC_BASE_URL` と `ANTHROPIC_API_KEY` を設定します（入力が変数より優先されるため）。会社のアカウントのサインインでは、トークンの署名・発行者・期限・対象（`aud`）をゲートウェイで確かめ、Claude Desktop とは別のクライアントを登録します。サーバー管理の設定もある組織では、それが優先され、管理設定のファイルの `apiKeyHelper` と `ANTHROPIC_BASE_URL` が効かなくなることがあります。`allowedProviders` は、利用者のマシンで直接走る Cowork のセッションを `"anthropic"` とみなします — [日本語](https://code.claude.com/docs/ja/llm-gateway-connect#github-actions) / [English](https://code.claude.com/docs/en/llm-gateway-connect#github-actions)
- **Claude apps gateway のトークンの数え方とモデルの ID の説明が変わった**（`llm-gateway-protocol`）。トークンを数える要求にゲートウェイが `501` を返すと、Claude Code は、数を得るために課金されるモデルの要求を送ることがあります。ゲートウェイがプロバイダーの ID だけで挙げるモデルは、その ID で要求します（v2.1.354 より前は Anthropic の ID）。バックグラウンドのタスクのモデルは、Haiku 4.5 がなければ、ゲートウェイの出す最新の Haiku になりました（v2.1.353 までは主のモデル） — [日本語](https://code.claude.com/docs/ja/llm-gateway-protocol#optional-endpoints-and-startup-traffic) / [English](https://code.claude.com/docs/en/llm-gateway-protocol#optional-endpoints-and-startup-traffic)
- **ゲートウェイのデータの流れの説明が改められた**（`claude-apps-gateway-deploy`・`claude-apps-gateway`）。推論のデータが Anthropic に届くかは「アップストリームによる」になりました。Claude API・Claude Platform on AWS・Claude Models on Google Cloud (Anthropic managed)・Microsoft Foundry に送った要求は Anthropic が処理します。Agent Platform と Amazon Bedrock の Covered Model は、既定で少なくとも 30 日のデータ保持が要ります。Claude Desktop だけを走らせるマシンにも `parentSettingsBehavior: "merge"` が要ると書かれました — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#data-flow) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#data-flow)
- **サーバー管理の設定の承認の条件が加わった**（`server-managed-settings`）。v2.1.337 以降、承認のダイアログを飛ばすには、マシンが `forceLoginOrgUUID` を設定していなければ、`allowedAdminConsoleOrgUUIDs` が未設定か、ログインの組織を含む必要があります。例の deny のルールの限界（`Bash(curl *)` は `sh -c 'curl …'` に当たらないなど）も書かれました — [日本語](https://code.claude.com/docs/ja/server-managed-settings#security-approval-dialogs) / [English](https://code.claude.com/docs/en/server-managed-settings#security-approval-dialogs)
- **MCP サーバーの許可と拒否の一覧の限界が書かれた**（`managed-mcp`・`settings-example`）。`deniedMcpServers` の `serverCommand` は書いたとおりのコマンドだけを止めるので、別のコマンドなら同じサーバーが読み込まれます。許可リストは、デスクトップアプリのローカルと SSH のセッションの claude.ai のコネクターを絞りません。管理された MCP の許可リストだけを効かせるのは `allowManagedMcpServersOnly` です — [日本語](https://code.claude.com/docs/ja/managed-mcp#how-servercommand-entries-match) / [English](https://code.claude.com/docs/en/managed-mcp#how-servercommand-entries-match)
- **`MCP_SDK_GENERATION` と、プロジェクトのサーバーの承認の説明が変わった**（`env-vars`・`channels`・`debug-your-config`・`mcp-quickstart`）。`v1` は、すべてのサーバーを前のハンドシェイクにとどめる互換モードの指定になりました（大幅更新 8）。`/mcp` で承認待ちと出るサーバーは、Claude Code を始め直して、尋ねられたときに承認します。`claude mcp reset-project-choices` を使うのは、拒んだ場合だけです — [日本語](https://code.claude.com/docs/ja/debug-your-config#check-mcp-servers) / [English](https://code.claude.com/docs/en/debug-your-config#check-mcp-servers)
- **パスを絞ったルールの読み込みの説明がそろった**（`memory`・`large-codebases`・`context-window`・`claude-directory`・`glossary`）。サブディレクトリーの `.claude/rules/` のファイルも、そのディレクトリーの `CLAUDE.md` と同じように、必要になったときに読み込まれます。`sed -i` のようなシェルのコマンドでファイルを変えたときは、パスを絞ったルールは読み込まれません — [日本語](https://code.claude.com/docs/ja/memory#path-specific-rules) / [English](https://code.claude.com/docs/en/memory#path-specific-rules)
- **クラウドのセッションの説明が改められた**（`claude-code-on-the-web`・`cloud-environments`・`settings`）。何もしていないと VM が一時停止し、後で回収されることがあります。回収された VM だけにあった push していないコミットと編集は戻らないので、離れる前に push を頼みます。リポジトリーの `.claude/settings.json` などが効くのは、1 つのリポジトリーで始め、その後に加えていないセッションです。Claude Tag の **Everywhere** の設定で許したドメインにも届くと書かれました — [日本語](https://code.claude.com/docs/ja/claude-code-on-the-web#environment-expired) / [English](https://code.claude.com/docs/en/claude-code-on-the-web#environment-expired)
- **定期実行とアーティファクトの説明が改められた**（`routines`・`artifacts`・`scheduled-tasks`）。組織がコネクターのツールを `ask` にしていると、クラウドのスケジュールタスクは承認を待たず、そのツールなしで走ることがあります。公開リンクを開いた、組織のサインイン済みの閲覧者でない人には、アーティファクトを Claude のプロフィールに加えていれば自分の利用者名が見えます。セッションの中のタスクは、Claude Code を走らせるマシンかコンテナーの時間帯で走ります — [日本語](https://code.claude.com/docs/ja/routines#permission-prompts-during-a-run) / [English](https://code.claude.com/docs/en/routines#permission-prompts-during-a-run)
- **GitHub Actions の説明が改められた**（`github-actions`）。定期実行の報告を実行の概要に出すには、読ませるコミットと issue の書き手を全員信頼できる場合に、`display_report: "true"` を加えます（実行を見られる人は誰でも読めます）。組織で共有するシークレットには、作った人が抜けても動く Claude Console の API キーを使い、OAuth のトークンは避けます — [日本語](https://code.claude.com/docs/ja/github-actions#run-on-a-schedule) / [English](https://code.claude.com/docs/en/github-actions#run-on-a-schedule)
- **self-hosted の環境のデプロイの説明が改められた**（`self-hosted-environments-deploy`・`self-hosted-environments-configuration`）。クローンか取得が 30 分を超えるとセッションが始まりません。版を固定するときは、セッションが使うモデルに対応しているかを確かめます（5.6 のモデルなら v2.1.354 以降）。メモリー不足で終わった場合と、`NOT delivered` を含む `WARNING:` の行のトラブルシューティングも加わりました — [日本語](https://code.claude.com/docs/ja/self-hosted-environments-deploy#pin-the-version) / [English](https://code.claude.com/docs/en/self-hosted-environments-deploy#pin-the-version)
- **ワークツリーのセッションの設定の読み込み元が h3 になった**（`worktrees` の「Worktree sessions from the desktop app」）。デスクトップアプリのワークツリーのセッションは、設定・フック・スキル・エージェント・コマンド・`.mcp.json` をメインのチェックアウトから、`CLAUDE.md` と `.claude/rules/` をワークツリーから読みます。リポジトリーのサブフォルダーで開いた SSH のセッションのように、ワークツリーから読むものもあります — [日本語](https://code.claude.com/docs/ja/worktrees#worktree-sessions-from-the-desktop-app) / [English](https://code.claude.com/docs/en/worktrees#worktree-sessions-from-the-desktop-app)
- **SSH のトラブルシューティングの手順が変わった**（`desktop-ssh-troubleshooting`・`desktop-ssh`・`desktop-wsl`）。DSA の鍵の代わりは `ssh-keygen -t ecdsa -b 384` で作り（これまでは Ed25519）、DSA の鍵は残しておきます。鍵交換の設定は `/etc/ssh/sshd_config.d/` のファイルも確かめます。環境の選択が隠れているときは、フォルダーのメニューの **Environments** を開きます — [日本語](https://code.claude.com/docs/ja/desktop-ssh-troubleshooting#old-ssh-encryption-methods) / [English](https://code.claude.com/docs/en/desktop-ssh-troubleshooting#old-ssh-encryption-methods)
- **GitHub のアカウントのリンクの説明が分かれた**（`admin-setup`・`web-quickstart`）。リンクを終えるには、組織なら Git providers のページで **Unlink from this workspace** を、個人のアカウントなら持ち主が GitHub App を外します。`web-quickstart` には、ブラウザーで GitHub をつなぐと、Claude GitHub App を入れた自分のアカウントが Claude の組織にもリンクされうると書かれました — [日本語](https://code.claude.com/docs/ja/admin-setup#end-a-link-to-a-github-account) / [English](https://code.claude.com/docs/en/admin-setup#end-a-link-to-a-github-account)
- **サンドボックスの設定の説明が加わった**（`sandbox-admin-config`・`sandbox-setup`）。管理された項目に開発者が足せるキーに `filesystem.ask` が加わりました。管理者が `allowManagedDomainsOnly` をオンにし、自分が `~/.claude/settings.json` でサンドボックスをオンにしていると、**No sandbox** の選択肢が出ないことがあります — [日本語](https://code.claude.com/docs/ja/sandbox-setup#turn-off-sandboxing) / [English](https://code.claude.com/docs/en/sandbox-setup#turn-off-sandboxing)
- **CLI のフラグとコマンドの説明が変わった**（`cli-reference`・`commands`・`overview`）。`--strict-mcp-config` でも、組み込みの `claude-artifacts` のサーバーは読み込まれることがあります。`/desktop` の行からサブスクリプションの条件が外れ、`--desktop` でサブスクリプションが要るのは `--continue` か `--resume` を付けた場合になりました — [日本語](https://code.claude.com/docs/ja/cli-reference#cli-flags) / [English](https://code.claude.com/docs/en/cli-reference#cli-flags)
- **Anthropic が保存したセッションの削除の範囲が広がった**（`data-usage`）。**Delete sessions stored by Anthropic** の削除で、Remote Control のセッションも claude.ai/code から消えることがあります。残っていれば、クラウドのセッションと同じように消します。これまでは、Remote Control のための写しは消えないと書かれていました — [日本語](https://code.claude.com/docs/ja/data-usage#data-retention) / [English](https://code.claude.com/docs/en/data-usage#data-retention)
- **HIPAA の構成でツールの検索がオフになるという記述が外れた**（`hipaa-setup`・`agent-sdk/tool-search`）。`hipaa-setup` の表から行がなくなりました。`agent-sdk/tool-search` では、`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定した組織が管理設定で検索をオンに保てるかは、サインインと接続の方法による、と書かれています — [日本語](https://code.claude.com/docs/ja/agent-sdk/tool-search#configure-tool-search) / [English](https://code.claude.com/docs/en/agent-sdk/tool-search#configure-tool-search)
- **エージェントのチームのタスクの一覧の説明が変わった**（`agent-teams`・`agent-view`）。共有のタスクの一覧は、Task のツールを持つエージェントのものと書かれました。`claude agents --json` は、`~/.claude` を複数のマシンかコンテナーで共有していると、走っているセッションを載せないことがあります — [日本語](https://code.claude.com/docs/ja/agent-teams#assign-and-claim-tasks) / [English](https://code.claude.com/docs/en/agent-teams#assign-and-claim-tasks)
- **Agent Platform と Foundry の固定しないときの既定が 5.6 になった**（`google-vertex-ai`・`microsoft-foundry`・`claude-platform-on-aws`）。`google-vertex-ai` では、主のモデルが `claude-opus-5-6`、小さい高速のモデルが `claude-sonnet-5-6` です。エイリアスの既定の版は「Model aliases」へのリンクになりました。Foundry には、`The requested model is not available from any serving location permitted for this request` と出たら、前の版のデプロイに切り替えるという対処が加わっています — [日本語](https://code.claude.com/docs/ja/google-vertex-ai#5-pin-model-versions) / [English](https://code.claude.com/docs/en/google-vertex-ai#5-pin-model-versions)
- **ZDR で使えるモデルの説明が変わった**（`zero-data-retention`）。Opus 5.6 が Covered Model に加わり、データ保持を求めるエラーが出たときに Opus 5.5 へ切り替える h4 ができました（詳細はハイライト 2 参照） — [日本語](https://code.claude.com/docs/ja/zero-data-retention#model-availability-under-zdr) / [English](https://code.claude.com/docs/en/zero-data-retention#model-availability-under-zdr)
- **モデルの対応の範囲の書き方が変わった**（`advisor`・`code-mode`・`feature-availability`）。`advisor` の表に Sonnet 5.6 の行が加わり、`code-mode` の対応するモデルは「Opus 5.5・Sonnet 5.5・Haiku 5.5・Fable 5.2 か、それより後のモデル」になりました。`feature-availability` では、Agent Platform の fast mode に Opus 5.6 が、音声通話にモバイルのクラウドのセッションが加わりました — [日本語](https://code.claude.com/docs/ja/feature-availability#summary-by-provider) / [English](https://code.claude.com/docs/en/feature-availability#summary-by-provider)
- **テレメトリーの属性の説明が変わった**（`monitoring-usage`）。`bash_command_class` と `bash_argv0` は、`sudo` のような包むコマンドの後の最初のプログラムを使い、一覧にないプログラムの `bash_argv0` は `other` です — [日本語](https://code.claude.com/docs/ja/monitoring-usage#span-attributes) / [English](https://code.claude.com/docs/en/monitoring-usage#span-attributes)
- **企業のランチャーの外で始まるプロセスに VS Code が加わった**（`corporate-launcher`）。VS Code の拡張機能のチャットのパネルもランチャーの外で始まります。含めるには、VS Code の `claudeProcessWrapper` をランチャーのパスにします — [日本語](https://code.claude.com/docs/ja/corporate-launcher#processes-that-start-outside-the-launcher) / [English](https://code.claude.com/docs/en/corporate-launcher#processes-that-start-outside-the-launcher)
- **モバイルアプリの案内が加わった**（`mobile`）。**Not available in this app** と出たら、組織がモバイルアプリを制限していないかを Owner に尋ねます。空のメッセージ欄に音声のボタンが出ていれば、音声通話を始められます — [日本語](https://code.claude.com/docs/ja/mobile#get-the-app) / [English](https://code.claude.com/docs/en/mobile#get-the-app)
- **stable のチャネルで版が下がることがあると書かれた**（`setup`）。stable を選ぶと、ネイティブのインストールが、今より古い版に移ることがあります — [日本語](https://code.claude.com/docs/ja/setup#configure-release-channel) / [English](https://code.claude.com/docs/en/setup#configure-release-channel)
- **フックから許可モードを設定する説明が変わった**（`hooks-guide`）。`updatedPermissions` の配列で `setMode` の項目を返し、`destination: "session"` なら設定ファイルに保存せずにモードを当てます。無視される場合は `hooks` を参照するよう書かれました — [日本語](https://code.claude.com/docs/ja/hooks-guide#auto-approve-specific-permission-prompts) / [English](https://code.claude.com/docs/en/hooks-guide#auto-approve-specific-permission-prompts)
- Changed: アカウントに保存した Opus 5.5 と Sonnet 5.5 の選択を 5.6 に移すようになった（Enterprise では管理者が許した後）。設定に書いたモデル ID はそのままです。戻すには `/model claude-opus-5-5` を使います（v2.1.354）
- Changed: Opus 5.6 と Sonnet 5.6 の effort が medium から始まる。Opus 5.5 か Sonnet 5.5 で保存したレベルと自動圧縮の枠は引き継がれないので、`/effort` か `/autocompact` で設定し直します（v2.1.354）
- Changed: Enterprise プランでは Opus 5.6 と Sonnet 5.6 が最初はオフで、管理者がオンにできる。オンにすると `opus`・`sonnet` と保存した 5.5 の選択は 5.6 を使い、既定は当面 Opus 5.5 のままです（v2.1.354）
- Changed: Opus 5.6 と Sonnet 5.6 は、Amazon Bedrock の Mantle のエンドポイント（`bedrock-mantle`）ではまだ使えない（v2.1.354）
- Changed: ターミナルと VS Code で fast mode がオンの新しいセッションは、Opus 5.6 を fast で走らせられない所では Opus 5.5 のままになる。切り替えるには、モデルのメニューで Opus 5.6 を選びます（v2.1.354）
- Changed: 既定の Opus がデータ保持の要るモデルになった（組織がそのモデルでの zero data retention を確認されている場合を除く）。Opus 5.5 のままにするには `ANTHROPIC_DEFAULT_OPUS_MODEL` を設定します（詳細はハイライト 2 参照）（v2.1.354）
- Changed: Claude apps gateway は 5.5 のモデルのままになる。`auto_include_builtin_models` は Opus 5.6 と Sonnet 5.6 を含まず、管理者が `models` に挙げるまで拒まれます（v2.1.354）
- Changed: Microsoft Foundry の既定のモデルが Sonnet 5.6 になった。`claude-sonnet-5-6` をデプロイするか、`ANTHROPIC_DEFAULT_SONNET_MODEL` をデプロイ済みのモデルに設定します（v2.1.354）
- Changed: Amazon Bedrock の EU・日本・オーストラリアでは、5.6 のプロファイルがない間、古い Opus と Sonnet のままになる。`ANTHROPIC_BEDROCK_REGION_PREFIX=global` にすると、すべてのモデルがグローバルのプロファイルに移ります（v2.1.354）
- Changed: Google Cloud の Agent Platform と Bedrock のほとんどのリージョンで、Opus と Sonnet が 5.6 になった。クォータがないと要求が失敗するか止まるので、`ANTHROPIC_DEFAULT_OPUS_MODEL` と `ANTHROPIC_DEFAULT_SONNET_MODEL` を設定します（v2.1.354）
- Changed: `sonnet` と `opusplan` が、Bedrock のほとんどのリージョン（これまでは 4.5）と Claude Platform on AWS（これまでは 4.6）で Sonnet 5.6 になり、to-do の一覧がオフになる。`CLAUDE_CODE_ENABLE_TODO_TOOLS=1` で残せます（v2.1.354）
- Changed: Amazon Bedrock で Sonnet 5.6 に移ったターミナルと VS Code のセッションは、モードを設定していなければ auto モードで始まる。止めるには `disableAutoMode` を `"disable"` にします（v2.1.354）
- Changed: `SubagentStop` フックが構造化出力を止めたり `last_assistant_message` で読んだりできるようにした変更（2.1.353 で追加）を取り消し。`StructuredOutput` への `PreToolUse` フックを使います（v2.1.354）
- Changed: `/claude-api` スキルを Opus 5.6 と Sonnet 5.6 に合わせて更新。移行とプロンプトの案内が加わり、Linux・WSL・macOS では `ant` CLI を 1 行で入れる手順も案内します（v2.1.354）
- Changed: Amazon Bedrock で、リージョンにプロファイルがないと、`claude-opus-5-6` のような完全なモデル ID が `global.` のプロファイルに行くことがある。リージョンにとどめるには、`modelOverrides` でリージョンのプロファイルに対応づけます（v2.1.354）
- Changed: Claude Platform on AWS・Claude Models on Google Cloud (Anthropic managed)・Amazon Bedrock (Mantle) で、アカウントに新しい Opus か Sonnet がないときに古い版へ切り替えるようになった（v2.1.354）
- Changed: `enforceAvailableModels` が、一覧が前の既定のモデルを許し新しい方を許さないとき、最初の項目にする代わりに前の既定を保つようになった（v2.1.354）
- Changed: Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry で、`model: opus`・`sonnet`・`haiku` のスキルとコマンドが、セッションの側の版のモデルを使うようになった（v2.1.354）
- Changed: Google Cloud の Agent Platform の 5.6 のモデルが、5.5 に設定したリージョンを使うようになった（そのリージョンに 5.6 がなければ 5.5 のまま）。`VERTEX_REGION_CLAUDE_5_6_OPUS` か `VERTEX_REGION_CLAUDE_5_6_SONNET` を設定した場合を除きます（v2.1.354）
- Changed: Google Cloud の Agent Platform のターミナルの `/fast` が、Opus 5.6 を fast で走らせられる所では Opus 5.6 に切り替えるようになった（v2.1.354）
- Changed: Google Cloud の Agent Platform で Opus 5.5 が無視していた `--settings` の `"fastMode": true` が、Opus 5.6 を 2 倍の料金の fast で走らせるようになった（`global`・`us`・`eu` のリージョン。`-p` では知らせが出ない）（v2.1.354）
- Changed (breaking): `sonnet` の Sonnet 5.6 は、`CLAUDE_CODE_EXTRA_BODY` が thinking を `disabled` か `between_tools` にしているとエラーになる。その設定を外すか、`between_tools` を受け付ける Sonnet 5.5 に固定します（v2.1.354）
- Changed: Claude が始める MCP のサインインが、またブラウザーからそのまま終わるようになった。2.1.353 が加えた Claude Code での 2 つ目の質問はなくなりました（v2.1.354）
- Changed: `mcp_tool` フックが、サーバーの再起動や接続の切断が続くときに、止める代わりにやり直すようになった（2 回走ることがある）。やり直しも失敗したら止めたい場合は `"onFailure": "block"` を設定します（v2.1.354）
- Changed: 管理された `PostToolUse` フックが失敗したツールの呼び出しの出力を書き換えても、エラーのままになり、成功には変えられなくなった（v2.1.354）
- Changed: betas がオフか、ストリームが失敗した後の Bedrock の要求が、最大 15 分待ち、やり直しを減らすようになった（`CLAUDE_CODE_RETRY_WATCHDOG` を設定した場合を除く）。`CLAUDE_STREAM_IDLE_TIMEOUT_MS=300000` で元に戻せます（v2.1.354）
- Changed: npm から入れるプラグインに npm 7 以降が要るようになった。`npm` を包むプログラムは `NODE_OPTIONS` を渡し、同じフォルダーにとどまる必要があります（v2.1.354）
- Changed: `forceLoginOrgUUID` と `forceRemoteSettingsRefresh` を合わせて使うと、別の組織のログインの一部のセッションが始まらなくなった。`claude auth logout` の後に `claude auth login` を実行します（v2.1.354）
- Changed: `/rewind` で、再開か `/branch` より前のプロンプトを選んでも、今の許可モードを保つようになった。plan モードのプロンプトを選んだときは、これまでどおり plan モードがオンになります（anthropics/claude-code#104342）（v2.1.354）
- Changed: @ メンションが、プロジェクトの外を指す一部のシンボリックリンクを除くようになった。添付するには、リンク先のファイルに `Read` の allow のルールを加えます（v2.1.354）
- Changed: 状態の要約と `--bg` の名前づけが、`CLAUDE_CODE_EXTRA_BODY` に設定した `inference_geo` を送るようになった。小さいモデル（`ANTHROPIC_DEFAULT_HAIKU_MODEL`）が Haiku 4.5 のときは、セッションのモデルを使います（v2.1.354）
- Changed: 詳しいベータのトレースで、`OTEL_LOG_ASSISTANT_RESPONSES=0` が要求のスパンから `response.model_output` も外すようになった。属性を残すには、変数を外すか `1` にします（v2.1.354）
- Changed: Linux の GNOME が動きを減らす設定のとき、ほとんどのアニメーションが止まるようになった。戻すには `/config` の「Reduce motion」をオフにします（v2.1.354）
- Changed: クラウドと Remote Control のセッションが、`workspace` のような予約された名前のコネクターを、起動時と同じように、コネクターの一覧の更新時にも飛ばすようになった。使うにはコネクターの名前を変えます（v2.1.354）
- Windows: Changed: ネットワーク共有を指すプロジェクトのエージェント・コマンド・`.mcp.json` のファイルが、フォルダーを信頼すると読み込まれるようになった（v2.1.354）
- Changed（Removed）: 入力欄の上の「Sandbox blocked」の行を削除。止められたサイトは、止められたコマンドの下に出ます。バックグラウンドのコマンドが終わった知らせにはその数が入ります（v2.1.354）
- Self-hosted runner: Changed: 拒んだリポジトリーの設定のエラーが、ファイルと項目の名前を示すようになった。古い文言に合わせたアラートは、`[runner:session] repo-committed` を探すように変えます（v2.1.354）
- Self-hosted runner: Changed: 既定の Opus と Sonnet が替わった。アクセスかクォータがないと、セッションが失敗する、止まる、モデルが切り替わることがあります。`ANTHROPIC_DEFAULT_OPUS_MODEL` と `ANTHROPIC_DEFAULT_SONNET_MODEL` の両方を設定します（v2.1.354）
- Self-hosted runner: Changed: 上の 2 つの変数は、`claude-opus-5-6` を名前で送られたセッションには効かない。ゲートウェイにそのモデルがなければ加えるか、runner の設定で `"fallbackModel": ["claude-opus-5-5"]` にします（v2.1.354）
- [VSCode] Changed: エディターのタブの Session history で、Claude の作業中に選んだセッションが新しいタブで開くようになった。そのタブを閉じても作業は止まりません（v2.1.354）
- [VSCode] Changed: 新しい見た目のチャットの文字が、強めの色の代わりにテーマの文字の色を使い、太字はそれより一段強くなった（anthropics/claude-code#118341）（v2.1.354）
- Improved: `/goal`。最大 8,000 文字（これまでは 4,000 文字）を受け付け、目標を達したら Claude が早めに止まり、「or stop after 20 turns」のような上限だけで終わったときはそう伝えます（v2.1.354）
- Improved: ツールの呼び出しを断った後のサブエージェント。同じことをする別の方法を探しにくくなりました（v2.1.354）
- Improved: プランの使用量の上限の後に再開したサブエージェント。ファイルが変わったかもしれないと伝えられ、待つ間に自分が加えた編集を上書きしにくくなりました（v2.1.354）
- Improved: fullscreen モードのサンドボックスの許可のプロンプト。キーを押すほかに、選択肢のクリックでも答えられます（v2.1.354）
- Improved: `/doctor prompt-audit`。保存したメモリーも確かめ、「sacrifice grammar」のような、Claude の文章を悪くする書き方のルールを見つけます（v2.1.354）
- [VSCode] Improved: 止められたコマンドの下のサンドボックスの質問。質問にフォーカスがある間に打った文字はメッセージ欄に入り、質問が閉じても失われません（v2.1.354）
- Windows: Improved: auto モードが、`cd out && rm -rf *` のように対象が書き出されていない Git Bash の `rm` を、尋ねるか拒む代わりに確かめるようになった（v2.1.358）

**バグ修正**

- コンテンツフィルターが返答を止めたとき、`claude -p --json-schema` とスキーマ付きのワークフローのエージェントが成功と報告する問題を修正（2.1.353 で起きた不具合）（v2.1.354）
- Linux と macOS で、ホームフォルダーのパスにバックスラッシュがあると npm での更新が失敗する問題を修正（2.1.353 で起きた不具合）（v2.1.354）
- `/code-review --base <branch>` が、自分の変更ではなくそのブランチをレビューすることが多い問題を修正（2.1.349 で起きた不具合）（v2.1.354）
- auto モードで、Read・Grep・Glob に限ったサブエージェントが最近のメッセージを受け取る問題を修正（2.1.347 で起きた不具合）（v2.1.354）
- バックグラウンドのセッションを消すと、そのワークツリーが、中で始めた別の止まったセッションの未コミットの変更ごと消える問題を修正（v2.1.354）
- 自分のワークツリーを持つバックグラウンドのサブエージェントが、まだ何も変えていないときに使用量かターンの上限の後に再開されると、メインのチェックアウトを編集する問題を修正（v2.1.354）
- 複数のエージェントが同時に終わると、終わったエージェントのワークツリーとブランチが残ることがある問題を修正（v2.1.354）
- サーバーが新しい内容を保存できないとき、sshfs での保存がファイルを空にするか壊す問題を修正。保存が失敗し、古いファイルが残るようになりました（v2.1.354）
- 壊れたリンクか `~/.claude/projects` のファイルのために会話を保存できないとき、ターミナルの警告が遅れるか出ない問題を修正。最初に保存に失敗したときに、フォルダーの名前とともに出ます（v2.1.354）
- `/clear` のようなスラッシュコマンドの後にメッセージをキューに入れて Up を押すと、2 つがつながり、メッセージが送られない問題を修正（v2.1.354）
- Monitor かバックグラウンドのコマンドが終わったとき、またはサブエージェントが終わる間際にメッセージを受け取ったときに、バックグラウンドのサブエージェントの報告の前に `claude -p` が終わることがある問題を修正（v2.1.354）
- 予約した wakeup が実行を開いたままにしている間に、`claude -p` がバックグラウンドのサブエージェントとワークフローを 10 分後に止める問題を修正（v2.1.354）
- Claude が設定した予備のタイマーのために、バックグラウンドの作業が終わった後も `claude -p` が開いたままになり、2 つ目の答えで終わることがある問題を修正（v2.1.354）
- バックグラウンドの作業を待つ間に SIGTERM か Ctrl+C で止めると、`claude -p` が返答を出さないことがある問題を修正（v2.1.354）
- 結果の後に使用量の上限の更新が届くと、`claude -p` が「No messages returned from query」で終了コード 1 になる問題を修正（anthropics/claude-code#103253）（v2.1.354）
- `--agent` が `tools` の一覧を持つエージェントを指すと、`claude -p --json-schema` が構造化出力を返さない問題を修正（v2.1.354）
- システムプロンプトのグラフについてのヒントが出たり消えたりするために、`claude -p` と Agent SDK のセッションで、再起動の後にプロンプトキャッシュを外す問題を修正（v2.1.354）
- クラウドのセッションで、サブエージェント自身のサブエージェントが 2 分より長く走ると、その結果を失う問題を修正（v2.1.354）
- 返答の途中でクラウドのセッションが止まった後、Claude がツールの呼び出しをそのまま繰り返す問題を修正。呼び出しは始まっていて結果は分からない、と伝えられます（v2.1.354）
- 同時に走れる数より多くのサブエージェントを頼むと、Claude が途中で止まってどうするか尋ねる問題を修正。ほかが終わるにつれて残りを始めます（v2.1.354）
- Ctrl+X Ctrl+K ですべてのエージェントを止めた直後に、Claude が次のサブエージェントの組を始めることがある問題を修正（v2.1.354）
- デスクトップアプリ・VS Code・クラウドのセッションで、続きのメッセージを送った後に、走っているサブエージェントのウェブ検索の上限が戻らない問題を修正（v2.1.354）
- `claude stop`・`attach`・`logs`・`respawn`・`rm` が、`/status` の示す完全なセッション ID を受け付けない問題を修正（v2.1.354）
- 一覧が並べ替わると `claude agents` の返信欄が閉じ、返信の残りが新しいセッションか別のセッションに送られる問題を修正（v2.1.354）
- セッションを 2 つのウィンドウで開いていると、リマインダーと `/loop` が 2 回走る問題を修正。最後に書いたウィンドウで 1 回だけ走ります（v2.1.354）
- `/goal` が有効な間に、Esc を押してから 1 分以内か、自動の続行をオフにしていて使用量の上限が戻った後の確認のときに、Claude が勝手にまた始めることがある問題を修正（v2.1.354）
- クラウドと Remote Control のセッションで、ファイルを添付して送った `/goal` が目標を設定しないか、ファイルを失う問題を修正（v2.1.354）
- 既定のモデルが有効でないとき、Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry で `claude --model default` が失敗する問題を修正（v2.1.354）
- Foundry・Bedrock・Vertex で、モデルのエイリアスと `--fallback-model` か `fallbackModel` の一覧がすべて使えないとターンが失敗する問題を修正。モデルの古い版が答えるようになりました（v2.1.354）
- `availableModels` か組織が古い版だけを許しているとき、`model: opus` か `sonnet` のスキルとコマンドがセッションのモデルを使う問題を修正（v2.1.354）
- Bedrock と Vertex での新しいモデルの提案で、Yes を選ぶと固定したモデルが `eu.` から `global.` のように別のリージョンへ移ることがあり、プロジェクトの設定がモデルを固定していると提案が繰り返し出る問題を修正（v2.1.354）
- 他社のプロバイダーで、`sonnet` や `opus[1m]` のような保存したエイリアスの行で Enter を押すと、`/model` が固定のモデル ID に置き換え、新しいモデルを追わなくなる問題を修正（v2.1.354）
- Microsoft Foundry か Bedrock Mantle で、最新の Sonnet がないときに `/model` で Sonnet を選ぶと、後のセッションが失敗する問題を修正（v2.1.354）
- Claude apps gateway がモデルを `eu.anthropic.claude-opus-5-5` のようなプロバイダーの ID だけで挙げていると要求が失敗し、Haiku 5.5 だけを挙げていると `haiku` とバックグラウンドの要求が失敗する問題を修正（v2.1.354）
- ログインが途中で切れて `/login` で更新したとき、既定のモデルの会話のモデルが切り替わることがある問題を修正（v2.1.354）
- バックグラウンドに移すか `--continue` か `--resume` を使った後、1 ターンだけのはずのスキルかコマンドの `model` にセッションがとどまる問題を修正（v2.1.354）
- fast mode をオフにした後も、そのターンの残りとサブエージェントでオンのままになる問題を修正（v2.1.354）
- Microsoft Foundry と Google Vertex AI で、サーバーがまだ keep-alive の ping を送っているのに、長い返答が 5 分で切れる問題を修正（v2.1.354）
- `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` を設定したとき、またはストリームが失敗した後に、Amazon Bedrock の長い答えが届かないか、5 分であきらめてもう一度要求される問題を修正（v2.1.354）
- 画像を受け付けないモデルに画像が届いた後、どのメッセージと `/compact` も「does not support image input」で失敗する問題を修正。`--fallback-model` を使う代わりに、画像なしで答えます（v2.1.354）
- 壊れた PNG を読むか貼り付けたときの API のエラーと、Claude API が壊れた画像を拒んだときに隣の正しい画像まで会話から落ちる問題を修正（v2.1.354）
- `find -print0` のようにコマンドが NUL バイトを出した後、一部のゲートウェイの後ろで、その後のどのメッセージも失敗する問題を修正（v2.1.354）
- Claude Code がサーバーのアドレスにスラッシュを加えるために、Microsoft Entra ID を使う一部の MCP サーバーでサインインが失敗する問題を修正（v2.1.354）
- CI や `-t` なしの `ssh` のようにターミナルなしで走らせると、`claude mcp login` が MCP サーバーからサインアウトさせる問題を修正（v2.1.354）
- MCP サーバーがクライアントの登録にエラーのページで答えると、`/mcp` と `claude mcp list`・`get`・`login` が生の HTML を出す問題を修正。API キーなど、確かめる点を示すようになりました（v2.1.354）
- 主に `claude -p` と SDK で、MCP サーバーのセッションが切れた直後に `mcp_tool` フックが飛ばされることと、リモートの HTTPS のサーバーが接続を拒んだ後にオフのままになる問題を修正。フックが答えないときに操作を止めるには `"onFailure": "block"` を設定します（v2.1.354）
- 設定フォルダーが読み取り専用のとき、SessionStart・Setup・CwdChanged・FileChanged のフックが飛ばされる問題を修正（v2.1.354）
- 既定のモデルをまだ出していないゲートウェイの後ろで、プロンプトフックが判定を出さない問題を修正。会話がフォールバックする古いモデルも試すようになりました（v2.1.354）
- サーバー管理の設定で新しく有効にしたプラグインが、古い設定がキャッシュされている間、VS Code とデスクトップアプリでオフのままになる問題を修正（v2.1.354）
- `C:/` のパスを持ち、パラメーターの名前がない MCP の deny と ask のルールの警告が出ない問題と、`Write(path)` の deny のルールのように、保存したルールが効かないことを Claude が知らされない問題を修正（v2.1.354）
- 停止の理由を大文字の `END_TURN` で送るゲートウェイの後ろで、auto モードが安全な操作を止める問題を修正（v2.1.354）
- `cp`、または `$` かパターンを付けた `sed -n` が、作業ディレクトリーの外を指すシンボリックリンクを通してファイルを読むだけのときに、auto モードが許可を求める問題を修正（v2.1.354）
- 並列のサブエージェントが別々のサイトで作業するとき、auto モードが Claude in Chrome の操作を繰り返させる問題を修正（v2.1.354）
- 追跡しているブランチの多いリポジトリーで、auto モードのツールの呼び出しごとにメモリーが増える問題を修正（v2.1.354）
- Bedrock・Vertex・Foundry・ゲートウェイでの、要らない Bash の許可のプロンプトを修正。`Read` の deny のルールがあるときの `cd` とその後の許された読み取りだけの場合と、`$$(` がただの文字の場合です（v2.1.354）
- 開いているセッションで、`/permissions` がプロジェクトの保存したルールを 1 つも出さないことがある問題を修正（v2.1.354）
- git のリポジトリーの外で始めたセッションで、Claude がワークツリーに入る承認を求めた後に「Cannot enter an existing worktree」で失敗する問題を修正（v2.1.354）
- 忙しい Windows のマシンのように `git` の応答が一時的に遅いと、正常なワークツリーが拒まれ、`.git` の項目を消すよう勧められる問題を修正（v2.1.354）
- Bash ツールの `grep` が、`grep -vE '(^#|^\s*$)'` のようなフィルターで行を隠すか、空の行を残す問題を修正（v2.1.354）
- `~/.bashrc` も `~/.zshrc` もないアカウントの Bash のコマンドで、`module`・`ml`・`spack` が見つからない問題を修正（v2.1.354）
- `~/.zshrc` で fnm を設定した Mac で、Claude Desktop の Code タブの `fnm use` が効かない問題を修正（v2.1.354）
- コマンドの長い出力を保存できずに切ったことと、「Send now」で送ったメッセージが検索を止めたために Grep と Glob の結果が一部だけであることが、Claude に伝わらない問題を修正（v2.1.354）
- Linux で複数のセッションを同時に走らせると、サンドボックスのコマンドが始まらないことがある問題と、macOS で Claude Code が強制終了するかクラッシュした後もコマンドが走り続ける問題を修正（v2.1.354）
- 眠っているノートパソコンが短い間だけ起きたときに、何もしていないセッションがログインを更新することによる、予期しないログアウトの原因を修正（v2.1.354）
- 残った `.oauth_refresh.lock` フォルダーにファイルがあると、サインインの期限が切れた後にどのプロンプトも 401 で失敗する問題を修正（v2.1.354）
- サインイン中の短いサーバーかネットワークのエラーの後、サブスクリプションのプランが保存されず、Sonnet が既定のモデルになりうる問題を修正（v2.1.354）
- `/usage` の Stats がトークンの合計を 2〜3 倍多く示す問題を修正。返答を 1 回ずつ数えるので合計は下がります。保存した合計は、トランスクリプトがまだディスクにある日の分を直します（v2.1.354）
- `/usage` の Stats が、ワークフローのエージェントと、トランスクリプトが 100 MB を超えるセッションの始めを数えない問題を修正（v2.1.354）
- API キーのない Console のサインインで、`/feedback` が報告を送る代わりにファイルに保存する問題と、VS Code でセッションのアンケートが出ない問題を修正（v2.1.354）
- `NODE_OPTIONS=--use-system-ca` を設定した Mac が接続できない問題を修正。`CLAUDE_CODE_CERT_STORE=system` を設定しない限り、どの OS でも組み込みの証明書を保ちます（anthropics/claude-code#91426）（v2.1.354）
- `/config` のプッシュ通知の切り替えが、デバイスの間で互いの値を上書きする問題と、サインインの期限が切れた後に保存されない問題を修正。保存に失敗すると警告が出ます（v2.1.354）
- キューに入れたメッセージが、次のメッセージのために IDE で選んだ行を使ってしまう問題を修正（v2.1.354）
- プロジェクトの外のファイルへのリンクを通る CLAUDE.md のインポートが、尋ねずに外される問題を修正（anthropics/claude-code#113267）（v2.1.354）
- `--no-session-persistence` か `CLAUDE_CODE_SKIP_PROMPT_HISTORY` で普通に終わった後、バックグラウンドのコマンドと Monitor の出力が一時フォルダーに残る問題を修正。バックグラウンドのセッションの分は残ります（v2.1.354）
- fullscreen モードで、長いプロンプトの終わりがタスクの一覧の下で切れる問題を修正（v2.1.354）
- Claude の作業中に添付したファイルを読むのに、Claude Desktop の Code タブが許可を求める問題を修正（v2.1.354）
- Bash に `PostToolUse` フックが走るとき、シェルのコマンドが編集したファイルの差分が Claude Desktop の Code タブに出ない問題と、プロジェクトの `alwaysThinkingEnabled` の設定が無視されることがある問題を修正（v2.1.354）
- 他社のプロバイダーのトークンが切れた後、Claude Desktop でモデルの切り替えが失敗し、auto モードがコマンドを止める問題を修正（v2.1.354）
- Linux: `wl-copy` を入れた Wayland で、証明書や Perl のコードのような一部のコピーした文字を、ほかのアプリに貼り付けられない問題を修正（v2.1.354）
- Remote Control: 始まるのに失敗すると、戻ってきたセッションのワークツリーと push していないコミットが消える問題を修正。`WorktreeCreate` フックのフォルダーも残ります。そのフックがその後に失敗したら、自分でバックアップしてからフォルダーを削除してください（v2.1.354）
- Remote Control: `claude remote-control` が動かすセッションから送ったファイルが、Claude のモバイルアプリで開かない問題を修正（v2.1.354）
- Remote Control: API のエラーか使用量の上限の後にセッションが Claude のアプリで何もしていないように見える問題と、組織の必須の設定を読み込めなかった後も作業を続けているように見える問題を修正（v2.1.354）
- Remote Control: `ALL_PROXY` だけを設定したときの不具合を修正。`NO_PROXY` のドメイン名だけの指定がその要求に効かない、応答のないプロキシの後ろで終了が遅い、プロキシのログインの余分な `%` で起動が止まる、の 3 つです（v2.1.354）
- Windows: 長いコマンドが拒まれるか始まらない問題を修正。長いファイルを書くような約 30,000 文字を超える Bash と、約 32,000 文字を超える PowerShell です（v2.1.354）
- Windows: git のワークツリーが何百もあるリポジトリーの auto モードで出る「EMFILE: too many open files」のエラーを修正（2.1.348 で起きた不具合）（v2.1.354）
- Windows: 相対パスの `Read` の deny のルールがあると、主にサブエージェントで、一部の Grep と Glob の検索が「Refusing to search」で失敗する問題を修正（v2.1.354）
- Windows: バックグラウンドのタスクかキューのプロンプトが次のターンを始めたとき、Claude の返答が一時的に消えるか遅れて出る問題を修正（v2.1.354）
- Windows: 会社のポリシーがレジストリーのツールを止めている PC で、`/desktop` と `claude --desktop` が Claude Desktop が入っていないと言う問題を修正（v2.1.354）
- Self-hosted runner: `index.sparse` も使っている場合を除き、split index で、ワークスペースの信頼がないと `git status`・`git diff` などの git の読み取りが失敗する問題を修正（2.1.353 で起きた不具合）（v2.1.354）
- Self-hosted runner: 壊れた git の設定ファイルなどで `git --version` が失敗するか止まると、起動時に git がないかのように `found <none>` と報告する問題を修正（v2.1.354）
- [VSCode] 数字のキーで、メッセージ欄から許可のプロンプトに答えられない問題を修正。数字を打ってから Enter で確定します（anthropics/claude-code#117825・anthropics/claude-code#118211）（v2.1.354）
- [VSCode] ターミナルの差分を保存して受け入れると、Claude の編集か、ファイルに打った未保存の文字が失われる場合を修正（v2.1.354）
- [VSCode] VS Code がクラッシュするか、閉じて開き直したときに、サイドバーの送っていないプロンプトが失われることがある問題を修正（v2.1.354）
- [VSCode] 巻き戻した元のセッションで、Claude が巻き戻したプロンプトを終わらせるか、バックグラウンドのタスクが終わったときに巻き戻した編集をやり直す問題を修正（v2.1.354）
- [VSCode] ウィンドウの読み込み直しの後、Rewind が圧縮より前のプロンプトを出さない問題（一覧の「Show older messages」を参照）と、`/compact` の直後の巻き戻しかフォークでスキルと `/goal` が失われる問題を修正（v2.1.354）
- [VSCode] セッションの最初のプロンプトでの巻き戻しかフォークで plan モードが失われる問題と、送っていないメッセージのある新しいセッションを読み込み直すか別のウィンドウに移すと auto モードになる問題を修正（v2.1.354）
- [VSCode] 上にスクロールした後に許可のプロンプトか質問に答えると、チャットが末尾に飛ぶ問題と、新しい見た目で、コマンドが終わると読んでいる所からスクロールする問題を修正（v2.1.354）
- [VSCode] 新しい見た目がオフのとき、失敗した要求がやり直しを待っていることをパネルが示さない問題を修正（v2.1.354）
- [Remote Control] パソコンが数時間眠っている間にセッションを開くと、一部のセッションがそのまま終わる問題を修正。パソコンが起きると続けられるようになりました（v2.1.354）
- 不具合の修正と信頼性の改善（v2.1.355、2026年12月22日。個別の項目は書かれていない）
- 不具合の修正と信頼性の改善（v2.1.356、2026年12月22日。個別の項目は書かれていない）
- 不具合の修正と信頼性の改善（v2.1.357、2026年12月23日。個別の項目は書かれていない）

**その他**

- **小さな書き直し**: `workflows`（保存したワークフローに JSON の配列を渡す例）・`deep-links`（リンクで始めるセッションが、先にディレクトリーを信頼するか尋ねることがある）・`self-hosted-agent-proxy-credentials`（シークレットの参照を保存するには決まった権限が要る）・`agent-sdk/file-checkpointing`（チェックポイントになるメッセージの言い方）は、数文の手直しです
- **言い回しの整理**: `approvals-troubleshooting`・`authentication`・`claude-apps-gateway-spend-limits`・`claude-models-on-google-cloud-anthropic-managed`・`cross-session-messaging`・`plugins/create`・`plugins/create-marketplace`・`plugins/host-marketplace`・`plugins/manifest-reference`・`plugins/measure`・`plugins/org`・`plugins/overview`・`claude-ship`・`self-hosted-agent-proxy`・`skills`・`troubleshooting` です。「people」を「users」などに替えたものも含みます。一部は文の削除で、`troubleshooting` から WSL の検索での `claude doctor` の注記、`plugins/create` から対象の読者の一文、`plugins/manifest-reference` の 5 つの行から「Claude Code は読まない」、`claude-apps-gateway-spend-limits` から `/v1/messages/count_tokens` は止めないという一文が外れています
- **図の画像の URL だけの変更**: `agent-sdk/agent-loop`・`agent-sdk/cost-tracking`・`agent-sdk/hosting`・`agent-sdk/permissions`・`approvals`・`claude-apps-gateway-on-aws`・`claude-apps-gateway-on-gcp`・`code-review`・`devcontainer`・`features-overview`・`gateways`・`pr-steward`・`self-hosted-agent-proxy-data`・`self-hosted-agent-proxy-setup`・`ship-command` です
- **`llms.txt` の説明文**: `computer-use`・`agent-teams`・`plugins/measure` の 3 ページの説明文が短く、または書き直されました。`agent-teams` からは「shared tasks」が、`computer-use` からは使いみちの一文が外れています
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月19日 15:54:45 UTC から 2026年12月26日 03:23:49 UTC に替わり、7,510 行から 7,575 行になりました。`llms-full.txt` のコードフェンスの外の h2〜h6 の見出しは、6,824 から 6,892 になりました。`Source:` の行は 242（一意なページは 238）のままで、2 回ずつ載っているページ（`cloud-environments`・`large-codebases`・`permissions`・`troubleshoot-install`）は、どれも 2 つ目にも同じ変更が入っています。ページの並び順は変わっていません。

**対象期間について**: 前回のサマリは 2026年12月19日までの断面で、その後の 6 日間はサマリの作成が止まっていたため、今回は 1 週間分をまとめています。

**行数の数え方について**: ページの行数は、`llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。全ページの合計（追加 2,695・削除 1,230。2 つ目のコピーを含む）は、`llms-full.txt` 全体の `git diff` の数と一致します。`permissions` の 52 行は 1 つ分の数です。

**参考リンクについて**: 日本語版は、内容が変わったページ（changelog を除く 149 ページ）の HTML を 2026年12月27日に取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。リンクした節は、日本語版もすべて今回の変更を反映していたので、日本語版を付けています。見出しの id は文言と一致しないことがあります（`claude-apps-gateway-config#offer-a-later-opus-or-sonnet`・`claude-projects#read-another-project`・`desktop#add-folders-to-a-session` などは、見出しと違う id）。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-19.md](./archives/latest/2026-12-19.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-19.md](./archives/latest-detail/2026-12-19.md)

<!--
base_commit: 51a7aa3810f5a311be9851b49f4529a545a6a16e
head_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
generated_at_full: 2026-12-27T15:11:45+09:00
-->
