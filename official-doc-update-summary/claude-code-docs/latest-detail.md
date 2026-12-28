---
対象期間: 2026年12月26日 〜 2026年12月27日
作成日: 2026-12-27
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、fast mode を作業中にオフにしたときの効き方、プラグインを Anthropic のディレクトリーに出すための組織の条件、手元に残るセッションの記録の消し方が書き込まれました**。差分に現れたのは 35 ページで、うち 50 行以上変わった大幅更新は 6 ページです（最も多いのは `tools-reference` の 129 行）。新規ページと新着情報のページはなく、changelog にも変更はありません。`llms-full.txt` の生の差分は追加 440・削除 331 で、多くは長い段落を一覧や見出しに分ける書き直しです。

主要なものを以下に挙げます。

1. fast mode を作業中にオフにすると、実行中のターンも次の要求から標準の速度になる（v2.1.354 以降）。これまでは、次のターンから変わると説明していた
2. Anthropic のディレクトリーは、Verified でない組織が出すプラグインにフックや手元の MCP サーバーがあると断る。mod は Verified の組織からだけ受け付ける
3. 巻き戻したメッセージが手元に残る場所と消し方の節ができた。トランスクリプトを書かない設定でも、セッションのファイルの一部は残る
4. デスクトップアプリのローカルセッションのテレメトリーに、管理設定で独自の属性とサービス名を付けられる（Claude Desktop v4.20458.0 以降）
5. Projects のプロジェクトの間のメッセージが、Team と Enterprise でも、Owner がオンにすれば使える
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**fast mode を作業中にオフにすると、実行中のターンから効く**](#1-fast-mode-を作業中にオフにすると実行中のターンから効く):  
  `fast-mode` の「Toggle fast mode while Claude is working」が、オフ・オン・オンに戻すの 3 つの場合に分かれました。オフにすると、実行中のターンとサブエージェントは、モデルへの次の要求から標準の速度になります。v2.1.354 より前は、fast mode のまま終わることがありました
2. [**ディレクトリーに出すプラグインに、組織の条件が載った**](#2-ディレクトリーに出すプラグインに組織の条件が載った):  
  Verified でない組織が出すプラグインにフックや手元の MCP サーバーのような部品があると、Anthropic のディレクトリーは受け付けません。mod を受け付けるのは、Verified の組織からだけです。出す前に部品を外すか、自分のマーケットプレイスで公開します
3. [**巻き戻したメッセージの消し方と、記録を残さない設定の範囲が載った**](#3-巻き戻したメッセージの消し方と記録を残さない設定の範囲が載った):  
  巻き戻したメッセージはトランスクリプトに残ります。消すには `claude purge` を使いますが、貼り付けた画像と長い文字は別に消します。トランスクリプトを書かない設定にしても、デバッグログのようなファイルは残ることがあります
4. [**デスクトップアプリのローカルセッションのテレメトリーに属性を付けられる**](#4-デスクトップアプリのローカルセッションのテレメトリーに属性を付けられる):  
  `monitoring-usage` に h3 ができ、MDM のポリシーか管理設定のファイルの `env` に `OTEL_RESOURCE_ATTRIBUTES` と `OTEL_SERVICE_NAME` を書く方法が載りました。Claude のアカウントで使う Claude Desktop v4.20458.0 以降が要ります
5. [**Projects の間のメッセージが Team と Enterprise にも広がった**](#5-projects-の間のメッセージが-team-と-enterprise-にも広がった):  
  Team と Enterprise では、Owner が **Organization settings > Projects** の **Messages between projects** をオンにすると使えます。Pro・Max・Ultra の順番待ちの登録への案内は外れました
<!-- light:highlight-list:end -->

## 1. fast mode を作業中にオフにすると、実行中のターンから効く

**`fast-mode` の「Toggle fast mode while Claude is working」が、場合ごとの一覧になりました。** これまでは、Claude の作業中に `/fast` を実行すると、速度は次のターンから変わる、と書かれていました。

- **オフにする**: 実行中のターンと、動いているサブエージェントやプロセス内のチームメイトは、モデルへの次の要求から標準の速度になります。v2.1.354 より前は、実行中のターンとそのサブエージェントが fast mode のまま終わることがありました
- **オンにする**: 実行中のターンが標準の速度で始まっていれば、次のターンから fast mode になります
- **オンに戻す**: fast mode で始まったターンの途中でオフにしてからオンに戻すと、そのターンは次の要求から fast mode に戻ります

オンにしたときにモデルも切り替わる場合は、これまでどおり、実行中のターンの次の要求から新しいモデルを使います。

**ほかのページの説明もそろえられました。** `interactive-mode` の `/fast` の項目は「速度は次のターンまでに変わり、オフにしたときはそれより早く変わることがある」になりました。`commands` の `/fast` の行からは「実行中のターンは元の速度で終わる」という説明と v2.1.242 より前の挙動が外れ、この節へのリンクになっています。`agent-sdk/typescript` の `applyFlagSettings()` でも、`fastMode` は「次のターンまでに適用され、オフにするとそれより早く適用されることがある」という別の項目に分かれました。

- [fast mode で応答を高速化 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/fast-mode#toggle-fast-mode-while-claude-is-working)
- [Speed up responses with fast mode - Claude Code Docs (English)](https://code.claude.com/docs/en/fast-mode#toggle-fast-mode-while-claude-is-working)
- [インタラクティブモード - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/interactive-mode#when-claude-code-sends-what-you-queued)
- [Interactive mode - Claude Code Docs (English)](https://code.claude.com/docs/en/interactive-mode#when-claude-code-sends-what-you-queued)

## 2. ディレクトリーに出すプラグインに、組織の条件が載った

**`plugins/publish` の「Submit to Anthropic's directory」に、手順 2「Check which plugin components your organization can include」が加わりました。** 組織が Verified でなければ、フックや手元の MCP サーバーのような決まった部品を含むプラグインを、ディレクトリーは受け付けません。出す前にその部品を外すか、自分のマーケットプレイスで公開します。手順は 5 つから 6 つになりました。

**mod にはもっと強い条件があります。** `plugins/mods/create` の「Share your mod」に、ディレクトリーが mod を受け付けるのは Verified の組織からだけ、と書かれました。Verified の説明は claude.com の「Prepare for review」にあり、どちらのページもそこへリンクしています。

これまで、2 つのページに Verified の記述はありませんでした。フックや mod を含むプラグインをディレクトリーに出すつもりなら、先に自分の組織が当てはまるかを確かめてください。

- [プラグインを公開・配布する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/publish#submit-to-anthropics-directory)
- [Publish and distribute a plugin - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/publish#submit-to-anthropics-directory)
- [mod を作成する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/create#share-your-mod)
- [Create a mod - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/create#share-your-mod)

## 3. 巻き戻したメッセージの消し方と、記録を残さない設定の範囲が載った

**`checkpointing` に h4「Delete rewound messages」ができました。** `/rewind` で巻き戻しても、その先のメッセージはセッションのトランスクリプトに、保持期間の掃除で消えるまで残ります。自分のプロンプトは、プロンプトの履歴にも残ります。

- **プロジェクトの記録を消す**: シェルで `claude purge` を実行すると、トランスクリプト・プロンプトの履歴・関係する状態が消えます
- **それでも残るもの**: 貼り付けた画像と長い文字は、古くなって保持期間の掃除で消えるまで残ります。早く消すには、`~/.claude/paste-cache/` と、Claude Code の一時ディレクトリーにある各セッションの `images/` フォルダーを削除します

**トランスクリプトを書かない設定でも、すべてのファイルがなくなるわけではないと書かれました**（`claude-directory` の「Plaintext storage」）。どの方法でも、デバッグログをオンにしている間のログのように、セッションのファイルの一部はディスクに残ります。方法は次の 3 つに整理されています。

- **対話・`-p`・Agent SDK のセッション**: 環境変数 `CLAUDE_CODE_SKIP_PROMPT_HISTORY` を設定します。プロンプトの履歴も書かれなくなります
- **`-p` のセッション**: `--no-session-persistence` を付けます
- **TypeScript の Agent SDK**: `persistSession` を `false` にします

これまで `cli-reference` は `--no-session-persistence` を「セッションがディスクに保存されない」、`agent-sdk/sessions` は `persistSession: false` を「呼び出しの間だけメモリーに存在する」と説明していました。どちらも「トランスクリプトを書かないので再開できない。一部のファイルは残る」という説明に改められ、`agent-sdk/typescript` の `persistSession` も同じ書き方になりました。`sessions` の表では、`CLAUDE_CODE_SKIP_PROMPT_HISTORY` の対象が「すべてのモード」から「対話・`-p`・Agent SDK のセッション」に変わっています。Python の Agent SDK では、`env` オプションで `CLAUDE_CODE_SKIP_PROMPT_HISTORY` を `1` にします。

- [チェックポイント - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/checkpointing#delete-rewound-messages)
- [Checkpointing - Claude Code Docs (English)](https://code.claude.com/docs/en/checkpointing#delete-rewound-messages)
- [.claude ディレクトリを探索する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-directory#plaintext-storage)
- [Explore the .claude directory - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-directory#plaintext-storage)

## 4. デスクトップアプリのローカルセッションのテレメトリーに属性を付けられる

**`monitoring-usage` に h3「Set custom attributes in Desktop local sessions」ができました。** Code タブのローカルセッションが送るテレメトリーに、部署などの独自の属性、サービス名、またはその両方を付ける方法です。Claude Code の MDM のポリシーか管理設定のファイルの `env` に、`OTEL_RESOURCE_ATTRIBUTES`（例: `department=engineering`）と `OTEL_SERVICE_NAME`（例: `engineering-claude-code`）を書きます。

**ローカルセッションがこの 2 つの変数を使うのは、次の両方を満たす場合です。**

- そのポリシーかファイルが `policyHelper` のキーを設定していない
- 開発者が、Claude のアカウントで Claude Desktop v4.20458.0 以降を使っている

**ユーザー・プロジェクト・ローカルの設定ファイルに書いても効きません。** どの管理設定も 2 つの変数を設定していなければ、Claude Code はこれらのファイルの値を無視します。Code タブのローカルセッションでは、Desktop がどちらの変数も自分で設定するためです。`desktop` の「Environment variables Desktop sets itself」の一覧にも 2 つの変数が加わり、この節へリンクしています。

- [監視 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/monitoring-usage#set-custom-attributes-in-desktop-local-sessions)
- [Monitoring - Claude Code Docs (English)](https://code.claude.com/docs/en/monitoring-usage#set-custom-attributes-in-desktop-local-sessions)
- [デスクトップアプリ - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/desktop#environment-variables-desktop-sets-itself)
- [Desktop application - Claude Code Docs (English)](https://code.claude.com/docs/en/desktop#environment-variables-desktop-sets-itself)

## 5. Projects の間のメッセージが Team と Enterprise にも広がった

**`claude-projects` の「Message another project」に、Team と Enterprise での使い方が加わりました。** Owner が claude.ai の **Organization settings > Projects** で **Messages between projects** をオンにすると使えます。これまでは、使えるプランは Pro・Max・Ultra だと書かれていました。この 3 つのプランでは、今もそのまま使えます。別のプロジェクトの会話やファイルを読む機能（「Let Claude read another project」）は、今も Pro・Max・Ultra だけです。

**Projects を使えるかの確かめ方も変わりました。** Pro・Max・Ultra について、「少しずつ展開中」の記述と、順番待ちに登録するリンクが外れました。代わりに、ブラウザーで `claude.ai/code/projects/browse` を開き、**New project** か **New** のボタンがあるかを見ます。「Page not found」と出るなら、Anthropic がそのアカウントでまだ Projects をオンにしていないことがあります。デスクトップアプリでは、サイドバーの **Projects**、**More** メニュー、**Your library** のタブのどれかから開きます。

- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#message-another-project)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#message-another-project)
- [Claude がプロジェクトで進行中の作業を調整する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/claude-projects#check-the-prerequisites)
- [Let Claude coordinate ongoing work with Projects - Claude Code Docs (English)](https://code.claude.com/docs/en/claude-projects#check-the-prerequisites)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は 467 行・URL 238 のままで差分がなく、`llms-full.txt` の `Source:` の行も 242（一意なページは 238）のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**ツールリファレンス**](#1-tools-reference-の-read-と出力の上限の節が分けて書き直された) ([日本語](https://code.claude.com/docs/ja/tools-reference#read-tool-behavior) / [English](https://code.claude.com/docs/en/tools-reference#read-tool-behavior)):  
  `tools-reference` の 129 行（追加 79・削除 50）。Read の節が画像・PDF・ノートブック・読まないファイルの h3 に分かれ、出力の上限とタスクを記録するツールの条件が一覧になりました。`grep` が何も見つけないときの確かめ方も載っています
- [**監視**](#2-monitoring-usage-で属性の書き方が節になりバックエンドの選び方が外れた) ([日本語](https://code.claude.com/docs/ja/monitoring-usage#format-custom-attributes) / [English](https://code.claude.com/docs/en/monitoring-usage#format-custom-attributes)):  
  `monitoring-usage` の 105 行（追加 44・削除 61）。独自の属性の書き方の h4 と、Desktop のローカルセッションに属性を付ける h3 ができました（ハイライト 4）。バックエンドの選び方の h2 は外れています
- [**Agent SDK リファレンス - Python**](#3-agent-sdkpython-の欄の説明が具体的になった) ([日本語](https://code.claude.com/docs/ja/agent-sdk/python#assistantmessage) / [English](https://code.claude.com/docs/en/agent-sdk/python#assistantmessage)):  
  `agent-sdk/python` の 68 行（追加 38・削除 30）。`AssistantMessage` の `stop_reason` は通常 `None` だと書かれるなど、メッセージとフックの欄の説明が直されました
- [**mod を作成する**](#4-pluginsmodscreate-の手順が-5-段階になった) ([日本語](https://code.claude.com/docs/ja/plugins/mods/create#ask-claude-for-a-mod) / [English](https://code.claude.com/docs/en/plugins/mods/create#ask-claude-for-a-mod)):  
  `plugins/mods/create` の 66 行（追加 40・削除 26）。Claude に mod を頼む手順が 5 段階になり、`claude plugin validate` の出力の行が表になりました
- [**MCP を使用して Claude Code をツールに接続する**](#5-mcp-のサインインとサインアウトが節に分かれた) ([日本語](https://code.claude.com/docs/ja/mcp#sign-out-of-an-mcp-server) / [English](https://code.claude.com/docs/en/mcp#sign-out-of-an-mcp-server)):  
  `mcp` の 53 行（追加 32・削除 21）。リモートのサーバーの認証が、セッションでのサインイン、拒まれた後のサインインのやり直し、サインアウトの h3 に分かれました
- [**フックを使用してエージェントの動作をインターセプトして制御する**](#6-agent-sdkhooks-の仕組みの説明が短くまとまった) ([日本語](https://code.claude.com/docs/ja/agent-sdk/hooks#how-hooks-work) / [English](https://code.claude.com/docs/en/agent-sdk/hooks#how-hooks-work)):  
  `agent-sdk/hooks` の 51 行（追加 17・削除 34）。フックの仕組みの 5 段階の説明が、イベント・マッチャー・コールバックの 3 つの要素にまとまりました。サブエージェントを起動するフックのループの防ぎ方も書き直されています
<!-- light:updated-pages:end -->

## 1. tools-reference の Read と出力の上限の節が分けて書き直された

**変更の多くは、長い段落を見出しと一覧に分けたものです。** 「Read tool behavior」には「Read images」「Read PDFs」「Read Jupyter notebooks」「Binary files that Read refuses」の h3 ができました。書かれている上限は変わっていません（画像は 128 MB まで、10 ページを超える PDF は一度に 20 ページまで、ノートブックは 100 MB まで）。

**新しく載った内容と、読み方が変わった所は次のとおりです。**

- **`grep` が見つけないとき**（「Grep tool behavior」）: あるはずの文字が Bash ツールの `grep` で見つからないなら、ファイルが飛ばされたのかもしれません。macOS・Linux・WSL の既定では、Claude のシェルの `grep` は組み込みの `ugrep` で、再帰の検索からバイナリーと gitignore したファイルを外します。それらも探すには、システムの `grep` を走らせる `command grep -ra` を使うよう Claude に頼みます
- **長い出力をもっと見せる方法**（「Output limits」）: 正常な結果なら `bashOutputMaxChars`（最大 128,000 文字）、失敗した結果ならクラウドのセッション以外で `BASH_MAX_OUTPUT_LENGTH`（最大 150,000 文字）を上げます。両方を設定すると `bashOutputMaxChars` が優先されます
- **終了コード 1 が正常とみなされる Bash のコマンド**: `grep`・`rg`・`egrep`・`fgrep`・`git grep`・`find`・`diff`・`git diff`・`test`・`[` の一覧になりました。`pgrep`・`jq -e`・`cmp` は失敗とみなすという例は外れています
- **Bash の deny のルールと PowerShell**: Git Bash の入った Windows で、PowerShell を残す設定をしていなければ、`Bash(git push *)` のような範囲のあるルールだと PowerShell だけが警告なしでオフになります。`Bash` だけのように Bash ツール全体を外すルールだと、両方のシェルがなくなります
- **PowerShell で失敗ではないエラー**: `where.exe` が何も見つけない、`fc.exe` と `diff.exe` でファイルが違う、`robocopy` の終了コードが 1〜7、の 3 つです
- **タスクを記録するツール**（「Task tool availability」）: 既定で使えるのは、Opus 4.7・Sonnet 4.6・Haiku 4.5 とそれより前のモデルを使う場合と、モデルを問わずバックグラウンドのセッションかクラウドのセッションの場合です。ほかの場合は、`CLAUDE_CODE_ENABLE_TODO_TOOLS=1` などでオンにするまで使えません

**外れた記述もあります。** バックグラウンドのコマンドの時間の上限は v2.1.285 以降だという注記、タスクを記録するツールの既定は v2.1.268 以降のものだという注記、Glob の `pattern` か `path` に null バイトがあるとエラーになるという説明です。

- [ツールリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/tools-reference#output-limits)
- [Tools reference - Claude Code Docs (English)](https://code.claude.com/docs/en/tools-reference#output-limits)
- [ツールリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/tools-reference#grep-tool-behavior)
- [Tools reference - Claude Code Docs (English)](https://code.claude.com/docs/en/tools-reference#grep-tool-behavior)
- [ツールリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/tools-reference#task-tool-availability)
- [Tools reference - Claude Code Docs (English)](https://code.claude.com/docs/en/tools-reference#task-tool-availability)

## 2. monitoring-usage で属性の書き方が節になり、バックエンドの選び方が外れた

**Desktop のローカルセッションに属性を付ける h3 は、ハイライト 4 のとおりです。**

**`OTEL_RESOURCE_ATTRIBUTES` の書き方は、警告の枠から h4「Format custom attributes」になりました。** 使える文字の決まりは同じで、値の中の範囲の外の文字はパーセントエンコードし、`=` は `%3D` と書きます。空白を含めるには `%20` と書きます（例: `org.name=Example%20Organization`）。これまでは、空白の代わりにアンダースコアか camelCase を使うよう勧めていました。

**属性の付き方の説明も整理されました。** 既定では、独自の属性は OTLP のリソースのブロックと、メトリクスのデータ点とイベントの両方に入ります。値の種類が多いとメトリクスのバックエンドの保存の費用が増えるので、リソースのブロックだけに入れるには `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES=false` にします。

**h2「Backend considerations」は、ページから外れました。** メトリクス・イベントとログ・トレースのバックエンドの種類ごとの向き不向きと、1 日・1 週間・1 か月ごとの利用者数を見るためのバックエンドの勧めです。

**「Service information」では、`service.name` の説明が広がりました。** Code タブのローカル・SSH・WSL のセッションは、既定で `claude-code-desktop` を送ります。これまではローカルのセッションだけが書かれていました。`service.name = claude-code` で絞り込んでいるなら、`claude-code-desktop` も加えます。

`otelHeadersHelper` が失敗したときにどこに出るかの一覧は外れ、`errors` の `otelHeadersHelper failed` の節へのリンクになりました。

- [監視 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/monitoring-usage#format-custom-attributes)
- [Monitoring - Claude Code Docs (English)](https://code.claude.com/docs/en/monitoring-usage#format-custom-attributes)
- [監視 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/monitoring-usage#service-information)
- [Monitoring - Claude Code Docs (English)](https://code.claude.com/docs/en/monitoring-usage#service-information)

## 3. agent-sdk/python の欄の説明が具体的になった

**メッセージの欄の説明が直されました。** 使用量や終了の理由を読むコードを書いているなら、確かめておくとよい変更です。

- **`AssistantMessage`**: `stop_reason` は通常 `None` で、ターンの終了の理由は `ResultMessage` から読みます（これまでは `end_turn` などの API の値と書かれていました）。`usage` は「メッセージごと」から「ステップごと」のトークンの使用量になりました。`parent_tool_use_id` は、Claude が始めたサブエージェントなら、それを最初に始めたツールの呼び出しの ID、メインのセッションのメッセージなら `None` です
- **`TaskProgressMessage` と `TaskNotificationMessage`**: `usage` は、ツールの呼び出しの数・経過した時間・トークンです。サブエージェントの `total_tokens` は、それぞれ最新・最後の API の要求の分だけです
- **`StopHookInput` と `SubagentStopHookInput`**: `stop_hook_active` は、Stop フックのために Claude（サブエージェント）がすでに作業を続けているとき `True` です
- **`McpServerStatus`**: `tools` の各項目は `name` と `annotations` で、`description` が外れました
- **`ExitPlanMode`**: 入力の `plan` は省けます（`str | None`）

**権限とサンドボックスの説明も変わりました。**

- **`bypassPermissions`**: 「許可の確認を飛ばす」から「ほとんどの確認を飛ばす」になり、残る制御は `agent-sdk/permissions` の説明を参照します
- **許可の例**: `/system/` への書き込みを止める例が、`Write` だけでなく `Edit` も止めるようになりました
- **`SandboxSettings`**: `"failIfUnavailable": True` にすると、サンドボックスが起動時の確認に失敗したときに `query()` が `ResultError` を出します。`async for` のループを `try` で囲み、例外の `errors` から理由を読みます

`ToolAnnotations` の節では、ヒントを設定するときはどちらの書き方でもよく、読むときは `mcp` パッケージの版に合わせる（1.x は `.readOnlyHint`、2.x は `.read_only_hint`）と、一覧で示されました。

- [Agent SDK リファレンス - Python - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/python#assistantmessage)
- [Agent SDK reference - Python - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/python#assistantmessage)
- [Agent SDK リファレンス - Python - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/python#tasknotificationmessage)
- [Agent SDK reference - Python - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/python#tasknotificationmessage)
- [Agent SDK リファレンス - Python - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/python#toolannotations)
- [Agent SDK reference - Python - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/python#toolannotations)

## 4. plugins/mods/create の手順が 5 段階になった

**「Ask Claude for a mod」の手順が 4 段階から 5 段階になりました。** ファイルの承認と、mod をオンにする質問が、別の段階に分かれています。

- **ファイルの承認**: `default` と `acceptEdits` のモードでは、mod のフォルダーが保護されたパスなので、Claude が作る前にファイルごとに承認します
- **mod をオンにする**: 尋ねられたら **Turn them on** か **Not now** を選びます。**Turn them on** ならホットリロードがオンになり、ターンの終わりに読み込まれます。**Not now** でも、次にそのセッションを始めると、尋ねずに読み込まれます

**`claude plugin validate` の出力の行が、表になりました**（「Check what Claude Code reads from your mod」）。`hooks:`・`calls:`・`env reads:` と `env writes:`・`state reads:` と `state writes:`・`gating hook` の 5 行です。`$`（mods の API）を渡せる関数も一覧になりました。フックのファイルの最上位で宣言した関数、`$.state` が使う `read` と `update` の関数、ほかの自分のファイルから取り込んだ `function` の宣言（v2.1.299 以降）の 3 つです。

「Share your mod」では、ディレクトリーに出すための組織の条件が加わりました（ハイライト 2）。共有する前に `claude plugin validate` を実行し、マニフェストの `name` が、`claude-` で始まるような Anthropic のために取ってある名前でないかを確かめます。

- [mod を作成する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/create#ask-claude-for-a-mod)
- [Create a mod - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/create#ask-claude-for-a-mod)
- [mod を作成する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/plugins/mods/create#check-what-claude-code-reads-from-your-mod)
- [Create a mod - Claude Code Docs (English)](https://code.claude.com/docs/en/plugins/mods/create#check-what-claude-code-reads-from-your-mod)

## 5. mcp のサインインとサインアウトが節に分かれた

**「Authenticate with remote MCP servers」の冒頭に、サインインの入口がまとめられました。** OAuth 2.0 を使う HTTP か SSE のサーバーには、対話のセッションの `/mcp` か、シェルの `claude mcp login <name>` でサインインします。`claude -p` と Agent SDK の実行では、始める前に同じマシンでサインインしておきます。

- **「Sign out of an MCP server」**（サインインの手順の注記にあった 1 行の案内が、節になった）: `/mcp` でサーバーを選び、**Clear authentication** を選びます。Claude Code は保存したトークンを消し、認可サーバーが取り消しに対応していれば、取り消しも頼みます。サインインしたサービスに、つないだアプリの一覧があれば、そこからも Claude Code を外します。claude.ai のコネクターは `claude.ai/customize/connectors` で切断します
- **「Sign in again after a server rejects your token」**: 保存したトークンが `401 Unauthorized` で拒まれたときの動きが、この節に移りました。更新トークンがあれば更新してもう一度試し、なければトークンなしで 1 回つなぎます。それも拒まれると、`/mcp` に認証が要ると出ます
- **「Sign in to an MCP server from a session」**: Sentry のサーバーを加えてサインインする例の手順です

**自分で設定した `Authorization` ヘッダーが拒まれた場合の対処も、一覧になりました。** このときは接続の失敗と出て、OAuth には切り替わりません。トークンがその MCP のエンドポイントで有効かを確かめる、`${VAR}` の参照なら変数が空と読まれていないかを確かめる、OAuth を使うならヘッダーを外す、の 3 つです。

- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#sign-out-of-an-mcp-server)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#sign-out-of-an-mcp-server)
- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#sign-in-again-after-a-server-rejects-your-token)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#sign-in-again-after-a-server-rejects-your-token)
- [MCP を使用して Claude Code をツールに接続する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/mcp#authenticate-with-remote-mcp-servers)
- [Connect Claude Code to tools via MCP - Claude Code Docs (English)](https://code.claude.com/docs/en/mcp#authenticate-with-remote-mcp-servers)

## 6. agent-sdk/hooks の仕組みの説明が短くまとまった

**「How hooks work」の 5 段階の説明が、フックを決める 3 つの要素になりました。** いつ走るかの **Event**、対象に当てるパターンの **Matcher**、自分のコードの **Callback function** です。既定の `query()` は設定ファイルのシェルのフックも読み込みます。`settingSources`（Python では `setting_sources`）を設定するときにそのフックを残すには、フックを書いた場所を一覧に含めます。

**サブエージェントを起動する `UserPromptSubmit` フックがループする場合の防ぎ方が、具体的になりました**（「Recursive hook loops with subagents」）。

- **バックグラウンドのサブエージェントが報告を返す場合**: 共有の変数で、フックがサブエージェントを起動する回数に上限を付け、アプリが利用者の次のプロンプトを送るときに数を戻します
- **フックが、同じフックを登録したオプションで `query()` を呼ぶ場合**: そのオプションからフックを外します

**`PostToolUse` は、ツールの呼び出しが成功したときのイベントだと書かれました。** 表の説明は「ツールの実行の結果」から「ツールの呼び出しが成功」になり、Webhook の例の説明とコメントもそろっています。`agent-sdk/python` の `HookEvent` のコメントも同じです。`matcher` の欄にあった組み込みのツールの名前の一覧は、`tools-reference` へのリンクになりました。

- [フックを使用してエージェントの動作をインターセプトして制御する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/hooks#how-hooks-work)
- [Intercept and control agent behavior with hooks - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/hooks#how-hooks-work)
- [フックを使用してエージェントの動作をインターセプトして制御する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/hooks#recursive-hook-loops-with-subagents)
- [Intercept and control agent behavior with hooks - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/hooks#recursive-hook-loops-with-subagents)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **2 ファイル**（`llms-full.txt` と見出しマップ。`llms.txt` に差分はありません）で、2026年12月27日の断面の取り込み 1 回分です。内容が変わったのは **35 ページ**で、以下は大幅更新の 6 ページを除く **29 ページ**の変更です。changelog に変更がなく、新しい版もないので、バグ修正の項目はありません。

**新機能**

- **Projects のプロジェクトの間のメッセージが Team と Enterprise にも広がった**（`claude-projects`、詳細はハイライト 5 参照）。Owner が **Messages between projects** をオンにする必要があります — [日本語](https://code.claude.com/docs/ja/claude-projects#message-another-project) / [English](https://code.claude.com/docs/en/claude-projects#message-another-project)
- **デスクトップアプリの環境変数の一覧に、テレメトリーの 2 つの変数が加わった**（`desktop`、詳細はハイライト 4 参照）。あわせて、Desktop が自分で設定する変数では、Desktop の値が自分の値に置き換わることがある、という書き方になりました。新しいセッションのボタンは **+ New** か **New session** です — [日本語](https://code.claude.com/docs/ja/desktop#environment-variables-desktop-sets-itself) / [English](https://code.claude.com/docs/en/desktop#environment-variables-desktop-sets-itself)

**機能改善**

- **fast mode を作業中に切り替えたときの効き方が、場合ごとに書かれた**（`fast-mode`・`commands`・`interactive-mode`、詳細はハイライト 1 参照） — [日本語](https://code.claude.com/docs/ja/fast-mode#toggle-fast-mode-while-claude-is-working) / [English](https://code.claude.com/docs/en/fast-mode#toggle-fast-mode-while-claude-is-working)
- **auto モードの分類器が `rm` を判断するセッションの範囲が広がった**（`permission-modes`）。`rm -rf "$DIR"/*` のように、Claude Code が前もって対象を確かめられない、重要なパスに関わる `rm` の一部を、分類器が許すか止めます。これまでのクラウドのセッションと、macOS・Linux・WSL のセッション（v2.1.340 以降で機能フラグを取得）に、2 つが加わりました。Windows の Git Bash で `rm` を走らせるセッション（v2.1.358 以降で機能フラグを取得）と、Claude Desktop on 3P のローカルセッション（Claude Code が macOS と Linux で v2.1.347 以降、Windows で v2.1.358 以降）です — [日本語](https://code.claude.com/docs/ja/permission-modes#critical-path-removals-in-each-permission-mode) / [English](https://code.claude.com/docs/en/permission-modes#critical-path-removals-in-each-permission-mode)
- **巻き戻したメッセージを消す手順と、トランスクリプトを書かない方法が整理された**（`checkpointing`・`claude-directory`・`sessions`・`agent-sdk/sessions`、詳細はハイライト 3 参照）。`agent-sdk/sessions` の表の行は「トランスクリプトを手元に残さないタスク」になりました — [日本語](https://code.claude.com/docs/ja/sessions#where-transcripts-are-stored) / [English](https://code.claude.com/docs/en/sessions#where-transcripts-are-stored)
- **ディレクトリーに出す手順に、組織が含められる部品の確認が加わった**（`plugins/publish`、詳細はハイライト 2 参照）。リリースの準備の節も手順としてまとまり、最初のリリースの前にはすべてを、その後のリリースの前には、版・検証・新しい版が読み込まれるかを確かめる、と書かれました — [日本語](https://code.claude.com/docs/ja/plugins/publish#prepare-your-plugin-for-release) / [English](https://code.claude.com/docs/en/plugins/publish#prepare-your-plugin-for-release)
- **プラグインを外しても、MCP のサインインのトークンが残ることがあると書かれた**（`plugins/security`・`plugins/cli-reference`）。アンインストールは、プラグインの MCP サーバーのトークンを取り消しません。サインインしたサービスに、つないだアプリの一覧があれば、そこから Claude Code を外します — [日本語](https://code.claude.com/docs/ja/plugins/security#remove-a-plugin-you-no-longer-trust) / [English](https://code.claude.com/docs/en/plugins/security#remove-a-plugin-you-no-longer-trust)
- **ネットワークのシークレットに、権限を絞ったキーを使うよう書かれた**（`cloud-environments`）。セッションはキーを使え、API が応答にキーをそのまま含めると、読むこともできます — [日本語](https://code.claude.com/docs/ja/cloud-environments#add-network-secrets) / [English](https://code.claude.com/docs/en/cloud-environments#add-network-secrets)
- **`ConfigChange` フックが、複数のファイルに 1 回だけ走ることがあると書かれた**（`hooks`）。Git のブランチを切り替えたときのように、スキル・コマンド・エージェントのファイルがまとめて変わると、`file_path` には、そのうちの 1 つか、それらを含むフォルダーが入ります — [日本語](https://code.claude.com/docs/ja/hooks#configchange-input) / [English](https://code.claude.com/docs/en/hooks#configchange-input)
- **管理設定が効いているかの確かめ方が具体的になった**（`managed-settings`・`admin-setup`）。`/status` は、ターミナルの Claude Code で実行します。Claude Desktop の Code タブの `/status` で開くカードには `Setting sources` の行が出ません。どの行にも配った設定が出なければ、ファイルか MDM のポリシーなら置き場所とポリシーのキーを確かめ、サーバー管理の設定なら `claude doctor` を実行します（v2.1.248 以降） — [日本語](https://code.claude.com/docs/ja/managed-settings#read-the-source-in-/status) / [English](https://code.claude.com/docs/en/managed-settings#read-the-source-in-/status)
- **WSL のセッションの管理の説明が直された**（`admin-setup`）。設定が届いたかは、WSL のディストリビューションの中の CLI で `/status` を実行して確かめます。Claude Desktop の `allowedWorkspaceFolders` が WSL にどう効くかは、そのキーの説明へのリンクになりました。WSL のセッションのツールの呼び出しを記録するには、OpenTelemetry のイベントを設定します — [日本語](https://code.claude.com/docs/ja/admin-setup#wsl-sessions-in-claude-code-desktop) / [English](https://code.claude.com/docs/en/admin-setup#wsl-sessions-in-claude-code-desktop)
- **ログインを macOS のキーチェーンに戻す手順が直された**（`troubleshoot-install`）。キーチェーンに書き込めるようになったら、`/logout` を実行し、`claude` を起動してログインし直します。その後で、MCP サーバーの認証と、プラグインのシークレットの入力をやり直します。ログアウトすると、キーチェーンと平文のファイルの両方から、ログイン・MCP サーバーのログイン・プラグインのシークレットが消えることが、警告の枠になりました。次に認証情報を書くときに自動で戻る、という説明は外れています — [日本語](https://code.claude.com/docs/ja/troubleshoot-install#not-logged-in-or-token-expired) / [English](https://code.claude.com/docs/en/troubleshoot-install#not-logged-in-or-token-expired)
- **組織のプラグインのページで、リリースのチャネルの分け方が整理された**（`plugins/org`）。グループごとに別のマーケットプレイスを配る方法が、グループの端末ごとに配る管理設定のファイルか MDM のプロファイル、Claude apps gateway のポリシー、サーバー管理の設定（Enterprise プラン）の 3 つの項目になりました。`blocked by enterprise policy` と出たときは、`plugins/troubleshooting` の「Blocked by your organization」を見るよう案内しています — [日本語](https://code.claude.com/docs/ja/plugins/org#assign-release-channels-to-user-groups) / [English](https://code.claude.com/docs/en/plugins/org#assign-release-channels-to-user-groups)
- **Agent SDK で設定ファイルを選ぶ例が加わった**（`agent-sdk/configuration`）。既定では、CLI と同じユーザー・プロジェクト・ローカルの設定ファイルを読み込みます。`settingSources: ["project"]`（Python は `setting_sources=["project"]`）にすると、プロジェクトの共有の設定だけを読み込みます。この一覧は、どの CLAUDE.md を読み込むかも決め、`[]` なら 3 つとも飛ばします — [日本語](https://code.claude.com/docs/ja/agent-sdk/configuration#load-settings-files) / [English](https://code.claude.com/docs/en/agent-sdk/configuration#load-settings-files)
- **Agent SDK の権限の説明が、例外に合わせて直された**（`agent-sdk/permissions`）。plan モードでは、保護されたパスの外でのファイルツールの編集の「ほとんど」が `canUseTool` のコールバックに届く、という書き方になりました。サンドボックスがオンのときに `Bash` だけの ask のルールがいつ効くかは、`permissions` を参照します。TypeScript で plan モードから `bypassPermissions` に移るには、始めから `allowDangerouslySkipPermissions: true` を設定し、`setPermissionMode()` を呼びます — [日本語](https://code.claude.com/docs/ja/agent-sdk/permissions#plan-mode-plan) / [English](https://code.claude.com/docs/en/agent-sdk/permissions#plan-mode-plan)
- **TypeScript SDK の説明が直された**（`agent-sdk/typescript`）。`persistSession` を `false` にすると、トランスクリプトを書かないので再開できませんが、一部のファイルは残ります。`applyFlagSettings()` の `fastMode` は別の項目になりました（ハイライト 1）。サンドボックスが起動時の確認に失敗すると、`query()` は `subtype` が `"error_during_execution"` で、`errors` に理由の入った `result` メッセージを返します — [日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#applyflagsettings) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#applyflagsettings)
- **スケジュールタスクの開き方が加わった**（`routines`）。デスクトップアプリの Code タブでは、サイドバーの **Scheduled**、**More** メニュー、**Your library** のタブから開きます。Web・デスクトップアプリ・CLI のどこで作っても、3 か所すべてに出ます — [日本語](https://code.claude.com/docs/ja/routines#create-from-the-web) / [English](https://code.claude.com/docs/en/routines#create-from-the-web)

**その他**

- **CLI のフラグの表が短くなった**（`cli-reference`）。`--agents`・`--append-subagent-system-prompt-file`・`--continue`・`--permission-mode`・`--permission-prompts`・`--plugin-dir`・`--resume`・`--worktree` の行から、要る版や古い版での挙動の一部が外れました。`--resume` の行にあった、探す範囲とバックグラウンドのセッションの説明は、`sessions` へのリンクになっています。`--no-session-persistence` は、トランスクリプトを書かないフラグだと説明が改められました（ハイライト 3） — [日本語](https://code.claude.com/docs/ja/cli-reference#cli-flags) / [English](https://code.claude.com/docs/en/cli-reference#cli-flags)
- **小さな言い回しの手直し**: `agent-teams` と `sub-agents`（`/model` と `/fast` は、チームメイトやサブエージェントを表示している間は走らない、という一文）、`remote-control`（TLS で Anthropic の API を通るのは、その接続のメッセージだと絞った）、`hooks-guide`（設定の変更を記録するフックの確かめ方）、`agent-sdk/user-input`（入力のスキーマへのリンクの一文）です
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年12月26日 03:23:49 UTC から 2026年12月28日 03:15:18 UTC に替わり、7,575 行から 7,581 行になりました。`llms-full.txt` は 148,105 行から 148,214 行になり、コードフェンスの外の h2〜h6 の見出しは 6,892 から 6,898 になりました（11 増えて 5 減った。`tools-reference` の「Glob permission and input checks」から「Glob permission checks」への改称を、両方に 1 つずつ含む）。

**行数の数え方について**: ページの行数は、`llms-full.txt` を `Source:` の行でページに切り分け、ページごとに前後の本文を `git diff --no-index --numstat` で比べた数です。全ページの合計（追加 440・削除 331）は、`llms-full.txt` 全体の `git diff` の数と一致します。この合計は、2 回載っている `troubleshoot-install` と `cloud-environments` の 2 つ目を含みます（どちらも同じ変更が入っています）。

**参考リンクについて**: 日本語版は、内容が変わった 35 ページの HTML を 2026年12月28日に取得し、見出しの id があるかと、リンクした節に今回の変更が入っているかを確かめました。リンクした節は、日本語版もすべて今回の変更を反映していたので、日本語版を付けています。見出しの id は文言と一致しないことがあります（`claude-projects#check-the-prerequisites` は、見出しの「Prerequisites」と違う id）。

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-26.md](./archives/latest/2026-12-26.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-26.md](./archives/latest-detail/2026-12-26.md)

<!--
base_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
head_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
generated_at_full: 2026-12-28T15:07:38+09:00
-->
