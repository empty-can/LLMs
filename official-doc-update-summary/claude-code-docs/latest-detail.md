---
対象期間: 2026年11月27日 〜 2026年11月28日
作成日: 2026-11-28
---

# Claude Code 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
**今回は、Google Cloud の Agent Platform と Microsoft Foundry で Sonnet 4.5 が 2026年11月30日に終わることへの備えと、v2.1.332 でのモデルの別名の変更が載りました。`/design-sync` が claude.ai の Design System アーティファクトに公開するようになり、Fable の使用クレジットの同意プロンプトの説明も書き直されました**。内容が変わったのは 80 ページで、このうち `model-config`・`agent-sdk/typescript`・`artifacts`・`code-review-pull-requests` の 4 ページが 50 行以上変わった大幅更新です。changelog への追加、新規ページ、新着情報のページはなく、`llms.txt` も変わっていません（URL は 221 のまま）。`llms-full.txt` の生の差分は追加 517・削除 305 で、総行数は 137,534 行から 137,746 行になりました。

主要なものを以下に挙げます。

1. Google Cloud の Agent Platform と Microsoft Foundry では Sonnet 4.5 が 2026年11月30日に終わるので、その前に移る手順が載った。v2.1.332 からは、両方で `sonnet` が Sonnet 5.5 になり、Foundry では `opus` が Opus 5.5、`default` が Sonnet 5.5 になる。Mantle だけを使うセッションでは `sonnet` が Sonnet 5 になる
2. `/design-sync` は、リポジトリの React のデザインシステムを claude.ai の Design System アーティファクトとして公開するようになった（v2.1.329 以降）。2026年12月14日までに閉じる単独の Claude Design からの移し方と、公開できないときの確かめ方も載った
3. Fable の使用クレジットの同意プロンプトは、答えるまで待つのが基本で、`dialogExpiry` の期限で閉じるのは一部のセッションだけ、という説明になった。タスクのモデルが使用クレジットを要すると、Desktop のスケジュールされたタスクは実行を飛ばすことがあり、claude.ai のタスクは止まることがある
4. Agent SDK の TypeScript に、ディスクがいっぱいで保存できなかったことを知らせる `SDKSessionWritesLostMessage`、`AskUserQuestion` の質問をスキップした印の `unanswered`、キャッシュの書き込みを寿命ごとに数えるフィールドなどが加わった。Agent SDK v0.3.317 は `FileReadOutput` から `"file_unchanged"` を外す
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**Agent Platform と Foundry の Sonnet 4.5 の終了への備えと v2.1.332 の別名の変更が載った**](#1-agent-platform-と-foundry-の-sonnet-45-の終了への備えと-v21332-の別名の変更が載った):  
  `model-config` の「Pin models for third-party deployments」の警告に、Google Cloud の Agent Platform と Microsoft Foundry では Sonnet 4.5 が 2026年11月30日に終わるので、その前に移る、という手順が加わりました。v2.1.332 からの別名の行き先（両方で `sonnet` が Sonnet 5.5、Foundry の `opus` が Opus 5.5、Mantle だけなら `sonnet` が Sonnet 5）が、別名の表・版の履歴と、Agent Platform・Foundry・Bedrock の各ページに載っています
2. [**`/design-sync` が claude.ai の Design System アーティファクトに公開するようになった**](#2-design-sync-が-claudeai-の-design-system-アーティファクトに公開するようになった):  
  `artifacts` に h2「Sync a design system from your repository」と、その下の h3 が 2 つできました。`/design-sync` がリポジトリの React のデザインシステムを Design System アーティファクトとして公開すること、単独の Claude Design（claude.ai/design、2026年12月14日までに閉じる）から移す 4 つの手順、公開できないときに確かめる要件が載っています。`commands` と `env-vars` もこれに合わせて改められました
3. [**Fable の使用クレジットの同意プロンプトの説明が書き直され、スケジュールされたタスクが止まる場合も載った**](#3-fable-の使用クレジットの同意プロンプトの説明が書き直されスケジュールされたタスクが止まる場合も載った):  
  `model-config` の「Fable and usage credits」では、セッションの途中のプロンプトは答えるまで待ち、`dialogExpiry` の期限で閉じるのは Remote Control の接続中・分割ペインのチームメイト・バックグラウンドのセッション・Agent SDK のアプリケーションに限られる、という説明になりました。`errors` には「Claude stopped here because …」の文言が加わっています。`desktop-scheduled-tasks` と `routines` には、タスクのモデルが使用クレジットを要するときに実行が飛ばされたりタスクが止まったりする場合が載りました
4. [**Agent SDK の TypeScript にディスク不足の通知や質問をスキップした印などが加わった**](#4-agent-sdk-の-typescript-にディスク不足の通知や質問をスキップした印などが加わった):  
  `agent-sdk/typescript` に h3「`SDKSessionWritesLostMessage`」と h4「Cache-write token fields」ができ、`AskUserQuestion` の `unanswered`、起動の拒否の理由の `initialize_not_first`、`readFile()` の応答の `lossy` も加わりました。Agent SDK v0.3.317 で `FileReadOutput` から `"file_unchanged"` が外れることと、その後のコードの直し方も載っています
<!-- light:highlight-list:end -->

## 1. Agent Platform と Foundry の Sonnet 4.5 の終了への備えと v2.1.332 の別名の変更が載った

**`model-config` の「Pin models for third-party deployments」の警告（モデルの環境変数は初めの設定で決まった版の ID にしておく、という内容）に、Google Cloud の Agent Platform と Microsoft Foundry では Sonnet 4.5 がそこで 2026年11月30日に終わるので、その前に移る、という手順が加わりました。**

- **v2.1.332 より前の Claude Code**: `sonnet` の別名は Sonnet 4.5 になり、Microsoft Foundry ではデフォルトのモデルも Sonnet 4.5 になります。`ANTHROPIC_DEFAULT_SONNET_MODEL` を `claude-sonnet-5` のような新しいモデル（Microsoft Foundry ではデプロイの名前）にします。`ANTHROPIC_DEFAULT_OPUS_MODEL` も設定します。そうしないと、Agent Platform のデフォルトのモデルが、設定した Sonnet のモデルになりうるためです。強制した `availableModels` の一覧に `sonnet` があって Opus がなければ、`sonnet` の代わりに新しいモデルの ID を入れます
- **どの版でも**: `ANTHROPIC_MODEL`・`--model`・`availableModels` など、設定が Sonnet 4.5 を名指している所を置き換えます
- **期日の後**: それらのプラットフォームでの Sonnet 4.5 への要求は、バックグラウンドのタスクも含めて動かなくなります

**v2.1.332 での別名の変更**も `model-config` の各所に載りました。「Model aliases」の表は、これまでの「Amazon Bedrock, Google Cloud's Agent Platform」（Opus 5.5・Sonnet 4.5・Haiku 4.5）と「Microsoft Foundry」（Opus 4.6・Sonnet 4.5・Haiku 4.5）の 2 行が、Amazon Bedrock（Opus 5.5・Sonnet 4.5・Haiku 4.5）、Mantle だけ（Opus 5.5・Sonnet 5・Haiku 4.5）、Google Cloud の Agent Platform と Microsoft Foundry（Opus 5.5・Sonnet 5.5・Haiku 4.5）の 3 行になりました。「Version history」には v2.1.332 の行（Agent Platform と Foundry で `sonnet` が Sonnet 5.5、Mantle だけでは Sonnet 5。Foundry の `opus` と `default` は Opus 5.5 と Sonnet 5.5）が加わっています。「`default` model setting」の Microsoft Foundry は Sonnet 4.5 から Sonnet 5.5 になりました。「Restrict model selection」には、`claude-sonnet-5` を名指す前方一致の一覧では、版を固定していない `sonnet` が Sonnet 5.5 で動く（v2.1.332 以降の Agent Platform と Foundry）、という文が加わりました。

各プロバイダーのページも合わせて変わりました。

- **`google-vertex-ai` の「5. Pin model versions」**: `sonnet` の行き先が Sonnet 4.5 から Sonnet 5.5 に、small/fast のモデルが `claude-sonnet-4-5@20250929` から `claude-sonnet-5-5` になり、v2.1.332 より前はどちらも Sonnet 4.5 だった、という文が加わりました。警告の「Sonnet 4.5 を主モデルにするには」は「Sonnet 5 を主モデルにするには」になり、`ANTHROPIC_DEFAULT_SONNET_MODEL` で既定を変えた配置が Sonnet のモデルを保つ、という文に「`enforceAvailableModels` がオンでなければ」が付きました。「When your organization enforces a model allowlist」の例は、Opus 4.8 と Sonnet 4.5 から、Opus 4.8 と Sonnet 4.6（`claude-sonnet-4-6`）になっています
- **`microsoft-foundry` の「4. Pin model versions」**: `opus` の行き先が Opus 4.6 から Opus 5.5 になり、v2.1.332 より前は Opus 4.6、と書かれました。変数には、デプロイした Opus のモデルの ID（例: Opus 4.8）を入れる、という書き方になっています
- **`amazon-bedrock` の「4. Pin model versions」**: `sonnet` は Sonnet 4.5 のままで、Mantle だけを使うセッションでは Sonnet 5 になります。small/fast のモデルの Sonnet 4.5 は「Invoke API では」と限定され、Mantle だけを使うセッションのバックグラウンドのタスクは主モデルを使う、と加わりました。警告の、Sonnet で既定を変えた配置の文にも「Invoke API では」と「`enforceAvailableModels` がオンでなければ」が付いています

`google-vertex-ai` と `amazon-bedrock` の「When your organization enforces a model allowlist」は、`enforceAvailableModels` が起動時のモデルの確認「とそのフォールバック」を許可リストのモデルに絞る、という書き方になり、`enforceAvailableModels` のない一覧はこの確認を絞らない、という文が外れました。

- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#pin-models-for-third-party-deployments)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#pin-models-for-third-party-deployments)
- [Google Cloud の Agent Platform 上の Claude Code - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/google-vertex-ai#5-pin-model-versions)
- [Claude Code on Google Cloud's Agent Platform - Claude Code Docs (English)](https://code.claude.com/docs/en/google-vertex-ai#5-pin-model-versions)

## 2. `/design-sync` が claude.ai の Design System アーティファクトに公開するようになった

**`artifacts` に h2「Sync a design system from your repository」ができました。** `/design-sync` は、React のデザインシステムのリポジトリのコンポーネントを claude.ai に Design System アーティファクトとして公開し、デザインが実際のコンポーネントを使うようにします。リポジトリの Claude Code のプロンプトで、必要ならデザインシステムの名前のようなヒントを付けて実行します（例: `/design-sync Acme DS`）。

- **初めての同期**: 以前の同期がなければ、Claude が名前の確認を求め、新しいアーティファクトを作ってリンクを渡します。初めての同期はすべてのコンポーネントを確かめるので、大きなリポジトリでは数時間かかることがあります。新しいアーティファクトは共有するまで自分だけのものです
- **同じアーティファクトに同期し続けるには**: 同期の後はアーティファクトのページが読み取り専用になるので、コードを直して `/design-sync` を実行し直します。Claude がアーティファクトのリンクを記録する `.design-sync/artifact.json` をコミットすると、チームの人も同じアーティファクトを更新できます。Team と Enterprise のプランでは、チームの人をアーティファクトの編集者にします
- **h3「Move a design system from standalone Claude Design」**: 単独の Claude Design（claude.ai/design。2026年12月14日までに閉じる）に同期していたリポジトリは、デザインシステムをアーティファクトへ移します。1）`/design-sync` の「Move this design system to Claude now?」で **Move it to Claude** を選ぶと、単独の Claude Design のページのリンクが渡されます（**Not now** なら今回は単独の Claude Design に送り、次回また尋ねられる）。2）自分が持ち主ならリンクを開いて移行を始め、ほかの人が持ち主ならリンクを送って、終わったら知らせることと、自分をアーティファクトの編集者にすることを頼みます。3）移行が終わったら、Claude に伝えるか `/design-sync` を実行し直します。4）この同期のアーティファクトへの変更は元に戻せないので、置き換えるか外すファイルの今の版が要るかを決めます。要らなければ確認し、要るか分からなければ断って、タイトルのメニューの **Duplicate** で控えを取ってから実行し直します（**Duplicate** が使えなければ持ち主に複製を頼む）。既に移っていれば、`/design-sync` は移行について尋ねずにそちらを使います
- **h3「Check why `/design-sync` didn't publish an artifact」**: 公開できない、ローカルで作ることしか勧めない、選んでいないのに単独の Claude Design にアップロードする、というときに確かめる要件です。Claude Code v2.1.329 以降でフィーチャーフラグの取得がオンであること。プランとサインインでアーティファクトが使えるローカルのセッションであること（クラウドセッションと `claude remote-control` が扱うセッションは同期できない）。Team と Enterprise のプランでは **Organization settings > Artifacts** の **Design systems** がオンであること（Team では既定でオン、Enterprise では既定でオフ。カスタムロールを使う組織では、ロールに **Design systems** の能力も要る）。デザインシステムに既にアーティファクトがあるなら、持ち主か編集者として編集でき、公開リンクがないこと。まだアーティファクトがなく、版かセッションが初めの 2 つの要件を満たさないと、`/design-sync` は単独の Claude Design にアップロードします。足りない所を直したら、新しいセッションで実行し直します

`commands` の `/design-sync` の説明は、React のデザインシステムを変換して Claude Design（claude.ai/design）にアップロードする、から、claude.ai に Design System アーティファクトとして公開する、になりました。公開には v2.1.329 以降と要件を満たすセッションが要り、そうでなければ同期が止まるか単独の claude.ai/design にアップロードする、とあります。使えない場所も、Amazon Bedrock などを並べる書き方から、サードパーティのプロバイダーと Claude apps gateway、という書き方になりました。`/design-login` の説明のサポート記事へのリンクは「Migrate from standalone Claude Design to Claude」から「Move from standalone Claude Design to Claude」になっています。`env-vars` の「Features that need feature-flag fetching」には、取得がオフだとできないこととして「`/design-sync` でデザインシステムをアーティファクトとして公開する」が加わりました。

- [セッション出力をアーティファクトとして共有する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/artifacts#sync-a-design-system-from-your-repository)
- [Share session output as artifacts - Claude Code Docs (English)](https://code.claude.com/docs/en/artifacts#sync-a-design-system-from-your-repository)
- [コマンド - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/commands#all-commands)
- [Commands - Claude Code Docs (English)](https://code.claude.com/docs/en/commands#all-commands)

## 3. Fable の使用クレジットの同意プロンプトの説明が書き直され、スケジュールされたタスクが止まる場合も載った

**`model-config` の「Fable and usage credits」（2 回載るページの 2 か所とも同じ変更）で、対話のセッションに出る使用クレジットの同意プロンプトの説明が書き直されました。**

- **プロンプトを閉じたとき**: セッションの途中なら、これまでの「デフォルトのモデルでターンを続ける」から、ターンを終えるか、デフォルトのモデルで続けるか、になりました
- **答えが残るか**: 「Fable で使用クレジットを使って続けると選ぶと、プロンプトはもう出ない」という文が、`/login` でサインインしてターミナルか VS Code で Fable を続けると、その選択が後のセッションにも保存される、になりました。対話のターミナルのセッションで Remote Control を接続していれば、接続した機器でもセッションの途中のプロンプトに答えられ、その答えはそのセッションの間続きます（v2.1.323 以降）
- **期限で閉じる場合**: セッションの途中のプロンプトは答えるまで待つ、と書かれ、`dialogExpiry` の期限（既定で 5 分）で閉じうるのは次のセッションに絞られました。Remote Control の接続中と、分割ペインのチームメイトでは、ターミナルで右矢印キーを押すと期限を取り消せます（以前は「どのキーでも」）。バックグラウンドのセッションと、VS Code のような Agent SDK のアプリケーションでは、Remote Control を接続していても期限の前に答えます。期限が過ぎると、要求を送らずにターンを終え、モデルはそのままで、Fable での次のメッセージでプロンプトがまた出ます。プロンプトが開いている間にメッセージを送ると、同じようにターンが終わりうる、とも加わりました。これまでの、リモートのクライアントから新しいメッセージを送ったときの順番の説明と、Agent SDK でホストするセッションではプロンプトを出すかはアプリケーションしだい、という段落は外れています

`errors` の「The prompt to confirm went unanswered」は、答えのないままプロンプトが閉じたときに「ターンを終える」から、セッションの途中のプロンプトを自分で閉じたときか答えのないまま閉じたときに「ターンを終えることがある」になり、3 つ目の文言 `Claude stopped here because Fable 5.1 now requires usage credits.` が加わりました（「Find your error」の表にも `Claude stopped here because <model> now requires usage credits` の行）。これが起きるセッションの種類を並べた段落は外れ、Remote Control を接続したターミナルのセッションでは機器から返信して答えられる、という項目が独立しました。`remote-control` の「Limitations」の項目も「ターンを終えることがある」という書き方になり、`settings-reference` の `dialogExpiry` は、Fable のプロンプトでは期限が来るとターンを終える、と書かれました（期限が効くのは「一部のセッションで」）。`env-vars` の `CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS` は、`dialogExpiry` が扱うダイアログの期限、という短い説明になっています。`advisor` からは、同意が「一度だけ」という言い方と、「Use the `/advisor` command」の同じ段落が外れ、「Fable advisor and usage credits」は、Fable を advisor に使う前に同意する、という書き方になりました。

タスクのモデルが使用クレジットを要するときの扱いも 2 つのページに載りました。

- **`desktop-scheduled-tasks` の「How scheduled tasks run」**: タスクのモデルがプランで使用クレジットを要すると、Desktop はその実行（**Run now** も含む）を飛ばすことがあります。また動かすには、タスクの詳細のページでモデルを替えるか、使用クレジットで続けると選びます
- **`routines` の h3「A scheduled task turned off with a usage credits notice」**: タスクのモデルがプランで使用クレジットを要すると、claude.ai が次の実行を飛ばしてタスクをオフにすることがあります。タスクの詳細のページでタスクをオンに戻すと使用クレジットを使い、そうしたくなければオンにする前にモデルを替えます

- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#fable-and-usage-credits)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#fable-and-usage-credits)
- [エラーリファレンス - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/errors#the-prompt-to-confirm-went-unanswered)
- [日本語](https://code.claude.com/docs/ja/errors#the-prompt-to-confirm-went-unanswered) / [Error reference - Claude Code Docs (English)](https://code.claude.com/docs/en/errors#the-prompt-to-confirm-went-unanswered)
- [スケジュールタスクで作業を自動化する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/routines#a-scheduled-task-turned-off-with-a-usage-credits-notice)
- [Automate work with scheduled tasks - Claude Code Docs (English)](https://code.claude.com/docs/en/routines#a-scheduled-task-turned-off-with-a-usage-credits-notice)

## 4. Agent SDK の TypeScript にディスク不足の通知や質問をスキップした印などが加わった

**`agent-sdk/typescript` に、h3「`SDKSessionWritesLostMessage`」と、`ModelUsage` の下の h4「Cache-write token fields」ができました。**

- **`SDKSessionWritesLostMessage`**: ディスクかディスクの割り当てがいっぱいで、Claude Code が `~/.claude.json` かセッションのトランスクリプトの一部への変更を保存できなかったことを知らせるメッセージです（`type: "system"`・`subtype: "session_writes_lost"`・`error_code` は `"ENOSPC"` か `"EDQUOT"`）。保存できなかったものは `lost`（`"transcript"` か `"global_config"`。`global_config` は `~/.claude.json`）で、`transcript_session_ids` は行を失ったトランスクリプトのセッションです。次の実行の前に空きを作ります。Claude Code v2.1.317 以降が要り、`SDKMessage` の型にも加わりました
- **`AskUserQuestion` の `unanswered`**: 利用者が質問をスキップしたら、Claude が読む `answers` にそのことを書きます。`tool_use_result` でスキップと答えを見分けるには、`updatedInput.annotations` のその質問の項目に `unanswered` も設定します（`canUseTool` の返り値の例付き）。値は、スキップしたなら `skipped`、代わりにチャットのメッセージを送ったなら `replied_in_chat`、質問を閉じたなら `dismissed` で、出力の型の `annotations` にも加わりました。設定してよいのは `SDKSystemMessage.capabilities` に `ask_user_question_unanswered_v1` があるときだけで、Claude Code は v2.1.312 以降でこの能力を示します
- **`FileReadOutput` の `"file_unchanged"`**: 型の定義から `"file_unchanged"` の場合が外れ、Agent SDK v0.3.317 がこれを外すので、それを調べるコードはコンパイルできなくなる、と書かれました。Read の結果を出した Claude Code が v2.1.317 以降だけなら調べるコードを消し、それより前の版（保存した結果を含む）なら、外れた型を自分で宣言して `tool_use_result` をキャストする関数の例が載っています。`agent-sdk/python` の Read の出力の `"file_unchanged"` にも「Claude Code v2.1.317 より前」と付きました
- **ほかの追加**: `ModelUsage` の `cacheCreationEphemeral5mInputTokens`・`cacheCreationEphemeral1hInputTokens`（寿命が 5 分と 1 時間のキャッシュの書き込みのトークン。合計には両方を含む `cacheCreationInputTokens` を使い、こちらは 2 つの和より大きいことがある。Agent SDK v0.3.311 以降）。`SDKStartupFailureReason` の `initialize_not_first`（Claude Code の標準入力の最初の行が `initialize` の制御要求でなかった。Claude Code を起動するラッパーのスクリプトでは標準入力をそのまま渡す。v2.1.317 以降）。`SDKControlReadFileResponse` の `lossy`（読んだバイトがすべて正しい UTF-8 ではなかったので `encoding: 'base64'` で読み直す。v2.1.317 以降）。`startup()` の Promise が拒否されたときの、型の付かない `startupFailureReason` のプロパティ（Agent SDK v0.3.312 以降）

- [Agent SDK リファレンス - TypeScript - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/typescript#sdksessionwriteslostmessage)
- [Agent SDK reference - TypeScript - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/typescript#sdksessionwriteslostmessage)
- [Agent SDK リファレンス - TypeScript - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/typescript#askuserquestion)
- [Agent SDK reference - TypeScript - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/typescript#askuserquestion)

## 新規追加されたページ

<!-- light:new-pages:start -->
（今回の対象期間に新規追加されたドキュメントページはありません。`llms.txt` は変わっておらず、URL は 221 のままです。`llms-full.txt` の `Source:` の行も 226、固有のページも 221 のままです）
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
- [**Model configuration**](#1-model-configuration) ([日本語](https://code.claude.com/docs/ja/model-config#model-aliases) / [English](https://code.claude.com/docs/en/model-config#model-aliases)):  
  `llms-full.txt` に 2 回載るページで、それぞれの写しで 52 行（追加 30・削除 22）が同じように変わりました。Sonnet 4.5 の終了と v2.1.332 の別名（ハイライト 1）、Fable の同意プロンプト（ハイライト 3）、Bedrock・Agent Platform・Foundry でのフォールバックの条件の書き直しなどです
- [**Agent SDK reference - TypeScript**](#2-agent-sdk-reference---typescript) ([日本語](https://code.claude.com/docs/ja/agent-sdk/typescript#sdksessionwriteslostmessage) / [English](https://code.claude.com/docs/en/agent-sdk/typescript#sdksessionwriteslostmessage)):  
  80 行（追加 70・削除 10）が変わりました。h3 と h4 が 1 つずつ加わり、型とフィールドが増えました（詳細はハイライト 4 参照）
- [**Share session output as artifacts**](#3-share-session-output-as-artifacts) ([日本語](https://code.claude.com/docs/ja/artifacts#sync-a-design-system-from-your-repository) / [English](https://code.claude.com/docs/en/artifacts#sync-a-design-system-from-your-repository)):  
  52 行が加わりました（削除なし）。`/design-sync` の h2 と h3 が 2 つできました（詳細はハイライト 2 参照）
- [**Read and request reviews on a pull request**](#4-read-and-request-reviews-on-a-pull-request) ([日本語](https://code.claude.com/docs/ja/code-review-pull-requests#comment-commands) / [English](https://code.claude.com/docs/en/code-review-pull-requests#comment-commands)):  
  52 行（追加 26・削除 26）が変わりました。指摘への応じ方、チェックランの結果の見方、コメントのコマンド、フォークのプルリクエストでのレビューの頼み方などが書き直されました
<!-- light:updated-pages:end -->

**行数の数え方**: `llms-full.txt` の生の差分のハンクを、追加行は head 側、削除行は base 側の `Source:` 行でページに振り分けた値です。ページの並びは変わっていません。2 回載るページ（`model-config`・`permissions` など 5 ページ）は写しごとに数えています。大幅更新の 4 ページに次いで多いのは `errors` の 29 行（追加 20・削除 9）、`code-review-customize` の 28 行（追加 14・削除 14）、`plugins/code-intelligence` の 26 行（追加 13・削除 13）で、どれも 50 行に届きません。

## 1. Model configuration

**`model-config` は `llms-full.txt` に 2 回載っており、どちらの写しも 52 行（追加 30・削除 22）が同じように変わって、1,177 行から 1,185 行になりました。** 見出しの出入りはなく、`llms.txt` の説明文も変わっていません。

- **「Model aliases」「`default` model setting」「Restrict model selection」「Pin models for third-party deployments」「Version history」**: Sonnet 4.5 の終了と v2.1.332 の別名の変更（詳細はハイライト 1 参照）
- **「Fable and usage credits」**: 同意プロンプトの説明の書き直し（詳細はハイライト 3 参照）
- **「Enable fallback on Bedrock, Agent Platform, and Foundry」**: フラグの付いた要求のフォールバック先が解決できること、という項目が短くなり、`ANTHROPIC_DEFAULT_OPUS_MODEL` を設定すれば、Fable のモデル・Opus 5.5・Opus 5 では、フォールバックのモデルを持つ各分類でそのモデルがフォールバック先になる、とだけ書かれました。これまでの、設定しないときの行き先（Opus 4.8 や Opus 5 の項目）や Sonnet 5.5 からの行き先の説明は外れています。ピンの設定の一覧は、Fable のモデル（`ANTHROPIC_DEFAULT_FABLE_MODEL` と `ANTHROPIC_DEFAULT_OPUS_MODEL`）、Opus 5.5 か Opus 5（完全なモデルの ID でセッションを始め、`ANTHROPIC_DEFAULT_OPUS_MODEL` を別の Opus のモデルの ID にする）、Sonnet 5.5（完全なモデルの ID で始め、`ANTHROPIC_DEFAULT_OPUS_MODEL` と、サイバーセキュリティでフラグの付いた要求を再実行する Sonnet のモデルの `ANTHROPIC_DEFAULT_SONNET_MODEL` を設定する）の 3 つになりました
- **「Restrict model selection」のほかの書き直し**: 「ほかのブロックされた選択」が「ブロックされたままの選択」に、Claude Code が代わりにモデルを替えるときは「同じように確かめられる」が「次のほとんどの場合で除外したモデルを避ける」になりました。Bedrock・Agent Platform・Foundry で一覧の ID に行を足さない説明から「Anthropic のモデルの ID でもプロバイダーのものでも」という部分が外れています
- **そのほか**: 「Setting your model」で `-p` の `/model` の選択が「デフォルトとして保存されない」という部分が外れ、「Customize pinned model display and capabilities」で「固定した ID がまだ見えるように」という部分が外れました

- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#model-aliases)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#model-aliases)
- [モデル設定 - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/model-config#enable-fallback-on-bedrock-agent-platform-and-foundry)
- [Model configuration - Claude Code Docs (English)](https://code.claude.com/docs/en/model-config#enable-fallback-on-bedrock-agent-platform-and-foundry)

## 2. Agent SDK reference - TypeScript

**`agent-sdk/typescript` は 80 行（追加 70・削除 10）が変わり、`llms-full.txt` の中のページは 6,267 行から 6,327 行になりました。** 見出しは h3「`SDKSessionWritesLostMessage`」と h4「Cache-write token fields」の 2 つが加わり、外れたものはありません。`llms.txt` の説明文は変わっていません。

- **新しいメッセージ**: `SDKSessionWritesLostMessage` と、`SDKMessage` の型への追加（詳細はハイライト 4 参照）
- **`AskUserQuestion`**（入力の型と出力の型）: `unanswered` の印と、`ask_user_question_unanswered_v1` の能力（詳細はハイライト 4 参照）
- **Read の出力の型**: `"file_unchanged"` が外れることとその後の直し方（詳細はハイライト 4 参照）
- **起動と読み取り**: `startup()` の拒否の `startupFailureReason`、`SDKStartupFailureReason` の `initialize_not_first`、`SDKControlReadFileResponse` の `lossy`（詳細はハイライト 4 参照）
- **`ModelUsage`**: キャッシュの書き込みを寿命ごとに数える 2 つのフィールドと、h4「Cache-write token fields」（詳細はハイライト 4 参照）

- [Agent SDK リファレンス - TypeScript - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/typescript#read-2)
- [Agent SDK reference - TypeScript - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/typescript#read-2)
- [Agent SDK リファレンス - TypeScript - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/agent-sdk/typescript#cache-write-token-fields)
- [Agent SDK reference - TypeScript - Claude Code Docs (English)](https://code.claude.com/docs/en/agent-sdk/typescript#cache-write-token-fields)

## 3. Share session output as artifacts

**`artifacts` は 52 行が加わり（削除なし）、`llms-full.txt` の中のページは 455 行から 507 行になりました。** 見出しは h2「Sync a design system from your repository」と、その下の h3「Move a design system from standalone Claude Design」「Check why `/design-sync` didn't publish an artifact」の 3 つが加わり、外れたものはありません。最後の h3 の HTML の id は `#design-sync-requirements` です。`llms.txt` の説明文は変わっていません。

- **「Sync a design system from your repository」**: `/design-sync` の使い方、同じアーティファクトに同期し続ける方法、単独の Claude Design からの移し方、公開できないときに確かめる要件（詳細はハイライト 2 参照）

- [セッション出力をアーティファクトとして共有する - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/artifacts#design-sync-requirements)
- [Share session output as artifacts - Claude Code Docs (English)](https://code.claude.com/docs/en/artifacts#design-sync-requirements)

## 4. Read and request reviews on a pull request

**`code-review-pull-requests` は 52 行（追加 26・削除 26）が変わりましたが、`llms-full.txt` の中のページは 181 行のままです。** 見出しの出入りはなく、`llms.txt` の説明文も変わっていません。ほとんどは書き方の整理で、次の箇所の説明が変わりました。

- **冒頭と「Severity levels」**: レビューだけではプルリクエストを承認もブロックもしない、という文から「チェックランは失敗で終わらない」という部分が外れました。Nit の意味は「直す価値のある小さな問題」（「ブロックはしない」が外れた）、Pre-existing は「この PR より前からコードベースにあったバグ」になりました
- **「Respond to findings」**: 指摘が残っていてもマージできる（リポジトリの規則がマージを止めなければ）、という段落が節の末尾に移りました。**Dismiss it** の項目から「返信だけでは指摘は消えない」が外れ、**Explain or disagree** は「Claude はすぐには応じず、返信でレビューは始まらない」から「返信の後もスレッドは開いたまま」になりました。新しいレビューを頼むには、プルリクエストのトップレベルのコメントで `@claude review` と書く、という文になっています
- **「Check run output」**: 指摘の表は、チェックランの **Details** のリンクからではなく、プルリクエストの **Checks** タブで **Claude Code Review** を選んで見る、になりました。チェックランは neutral か、以前の結果を保つ一部のプッシュの後は skipped で終わり、GitHub は必須のチェックではどちらも通ったと数える、という書き方になっています（以前は「失敗では終わらないので、終わったレビューが必須のチェックを落とすことはない」）。「Read the result from a script」からは、失敗・タイムアウト・取り消し・新しいものに置き換わったレビューのチェックランには重大度の行がない、という文が外れました
- **「Request a review」と「Comment commands」**: **Re-run** はレビューが失敗かタイムアウトした後と、以前の結果を保ったプッシュの後に使え、使えるのは同じリポジトリのブランチからのプルリクエストだけ、と書かれました。`@claude review` の説明から「以後のプッシュに登録しない」が外れ、**After every push** のリポジトリについての段落は、表の直下から、コマンドが効く条件の一覧と **Code review queued...** の確認の段落の後に移りました。中身も、コメントではレビューを止められない、から、`@claude review stop` とコメントしてもプッシュのたびにレビューが続く、という書き方になっています（1 つのプルリクエストで止めるにはドラフトにする、は同じ）。頼んだレビューが受け付けられたかは、**Code review queued...** のタイトルのチェックランで確かめる、という書き方になり、👀 のリアクションの説明は外れました。最新のコミットでレビューが動いていれば、それが終わるのを待ってから次を頼む、とも書かれています
- **「Review drafts and pull requests from forks」**: ドラフトでは、`@claude review always` の登録はプルリクエストを準備完了にした後に効く、という書き方になりました（ドラフトへのプッシュはレビューを始めない、という文は外れた）。フォークのプルリクエストでは、コメントのコマンドの条件が当てはまり、元のリポジトリへの書き込みの権限が要る、と短くなり、`@claude review always` の後もレビューごとに `@claude review` と書く、になりました
- **「Use Code Review alongside the Claude Code GitHub Action」**: Action の `trigger_phrase` を変えたら、ワークフローの `if` の条件にある `@claude` も新しい言い方に替える、という文が加わりました

- [プルリクエストのレビューを読む・リクエストする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/code-review-pull-requests#respond-to-findings)
- [Read and request reviews on a pull request - Claude Code Docs (English)](https://code.claude.com/docs/en/code-review-pull-requests#respond-to-findings)
- [プルリクエストのレビューを読む・リクエストする - Claude Code Docs (日本語)](https://code.claude.com/docs/ja/code-review-pull-requests#comment-commands)
- [Read and request reviews on a pull request - Claude Code Docs (English)](https://code.claude.com/docs/en/code-review-pull-requests#comment-commands)

## 軽微な更新

<!-- light:minor-updates:start -->
今回の差分は **2 ファイル**（`llms-full.txt`・見出しマップ）で、`llms.txt` は変わっていません。対象期間の取り込みは `ef46fc8` の 1 回です。`llms-full.txt` で内容が変わったのは **80 ページ**で、大幅更新の 4 ページ（合計で追加 208・削除 80。`model-config` は 2 つの写しの合計で追加 60・削除 44 として数える）を除く **76 ページ**の変化は、合計で追加 309・削除 225 です（全体で追加 517・削除 305 になり、生の差分と一致します）。2 回載るページのうち `permissions` は、2 つの写しが同じように変わりました。changelog への追加と、新着情報（whats-new）のページはありません。以下は、大幅更新の 4 ページを除く 76 ページの変更です。ほとんどは書き方の整理で、説明の文が外れただけのものも多くあります。

**新機能**

- Google Cloud の Agent Platform と Microsoft Foundry での v2.1.332 の別名の変更と、Sonnet 4.5 の終了への備え（`google-vertex-ai`・`microsoft-foundry`・`amazon-bedrock`。詳細はハイライト 1 参照）
- `/design-sync` の公開先が Design System アーティファクトになった（`commands`・`env-vars`。詳細はハイライト 2 参照）
- タスクのモデルが使用クレジットを要するときに、スケジュールされたタスクの実行が飛ばされたりタスクが止まったりする場合（`desktop-scheduled-tasks`・`routines`。詳細はハイライト 3 参照）
- **mod のフックで `/command` の引数を変える方法が書かれた**（`plugins/mods/events`）。「Rewrite or add to a prompt」の下に h4「Stop a prompt」「Change command arguments」「Change system prompt, context, or skill text」ができました。`/command` の引数を変えるには、`command.run` のフックから `next({ ...e, args: newArgs })` を返し、`text` を書き換える `prompt.submit` のフックでは、`e.command` があるとき（コマンドのとき）は書き換えを飛ばします（`e.command` は v2.1.299 以降）。プロンプトを止める `{ drop: 'the reason' }` の説明は h4 に移り、それでも通るプロンプトの例が「Late drop」「Failed hook」「Forked skill」の見出し付きの項目になりました — [日本語](https://code.claude.com/docs/ja/plugins/mods/events#change-command-arguments) / [English](https://code.claude.com/docs/en/plugins/mods/events#change-command-arguments)
- **クラウドセッションでの `$.store` の扱いが書かれた**（`plugins/mods/interface`・`plugins/mods/api`）。「Keep state」の下に h3「Handle missing `$.store` values in cloud sessions」ができました。Anthropic がホストするクラウドの環境では `$.store` はセッションの VM に保存されるので、ほかのマシンか VM でだけ保存したキーは `undefined` になります。新しいクラウドセッションは、以前のローカルやクラウドのセッションが保存した値なしで始まり、VM が回収された後に開き直したセッションも、自分が保存した値なしで新しい VM で動きます。`(await $.store.get('count')) ?? 0` のように各値に既定値を与えます。`$.store` の保存場所の説明は、同じマシンのローカルのセッションの間で保たれる、という書き方になり（`plugins/mods/api` の表も同じ）、複数のセッションで保存するときの説明も「マシン上のローカルのセッションが 1 つの `$.store` を共有する」になりました — [日本語](https://code.claude.com/docs/ja/plugins/mods/interface#store-in-cloud-sessions) / [English](https://code.claude.com/docs/en/plugins/mods/interface#store-in-cloud-sessions)
- **Desktop アプリの背景の `Svg` の上限が載った**（`plugins/mods/reference`・`plugins/mods/interface`）。「Limits」の表に、Desktop アプリでの背景の `Svg` の `source` について、入れ子のタグの深さ（ルートの `<svg>` を含めて 128。属性の値はすべて引用符で囲む）、要素の数（名前が `fe` で始まるフィルターの要素が 512、`<pattern>`・`<mask>`・`<clipPath>`・`<marker>` が合わせて 256）、いちばん深い入れ子の段数とリンクの数の積（4,096）の 3 行が加わりました。どれも超えると `Svg` は描かれません。`plugins/mods/interface` には、`Svg` で描いた背景が Desktop アプリで空白なら、この上限と照らす、という文が加わっています — [日本語](https://code.claude.com/docs/ja/plugins/mods/reference#limits) / [English](https://code.claude.com/docs/en/plugins/mods/reference#limits)
- **エラーの表に 9 行が加わった**（`errors` の「Find your error」）。`Auto mode fell back to billed classifier requests`、`Claude stopped here because <model> now requires usage credits`（ハイライト 3）、`Could not load Azure credentials`、`Loaded from the session's last compaction, so the messages it summarized aren't here.`、mod の `changed a slash command's typed line` と `no prompt.submit in flight carries an attachment under that id`、`no longer leads where it did` / `Could not confirm that working directory "<cwd>" is the directory that this command was permission-checked in`（Claude にもう一度試させる）、`in one call, so a Write could lose`（ファイル全体を 1 回の Read で読むか Edit を使うよう Claude に頼む）、`Your organization's policy could not be read, so this session cannot run a turn.`（エラーを管理者に送る）です — [日本語](https://code.claude.com/docs/ja/errors#find-your-error) / [English](https://code.claude.com/docs/en/errors#find-your-error)
- **agent view に `Ctrl+D` のショートカットが載った**（`agent-view` の「Keyboard shortcuts」）。カーソルの後ろの 1 文字を消し、Claude Code v2.1.311 以降では空のディスパッチの入力で 2 回押すと終了します — [日本語](https://code.claude.com/docs/ja/agent-view#keyboard-shortcuts) / [English](https://code.claude.com/docs/en/agent-view#keyboard-shortcuts)
- **Desktop のサイドチャットがクラウドセッションでも使えると書かれた**（`desktop` の「Ask a side question without derailing the session」）。使える場所が、ローカル・SSH・WSL のセッションから、ローカル・SSH・WSL・クラウドのセッションになりました — [English](https://code.claude.com/docs/en/desktop#ask-a-side-question-without-derailing-the-session)
- **サーバー側の分類器の方針の名前に `[Sensitive Information Leakage]` が加わった**（`auto-mode-config` の「Review denials」）。サーバー側の分類器が呼び出しを止めて大まかな方針を理由にしたときに出る名前の一覧に加わりました — [日本語](https://code.claude.com/docs/ja/auto-mode-config#review-denials) / [English](https://code.claude.com/docs/en/auto-mode-config#review-denials)
- **ゲートウェイの `inference` のログに上流の要求 ID が載った**（`claude-apps-gateway-deploy` の「Logs」）。`inference` が、どの上流が応じたかと応答のステータスに加えて、上流のサポートに伝える `upstream_request_id` か `upstream_cloud_request_id` を記録する、と書かれました。ゲートウェイのサーバーには、前者に v2.1.295 以降、後者に v2.1.311 以降の Claude Code が要ります — [日本語](https://code.claude.com/docs/ja/claude-apps-gateway-deploy#logs) / [English](https://code.claude.com/docs/en/claude-apps-gateway-deploy#logs)
- **Agent SDK のマルチテナントで `SessionStore` を分ける項目が加わった**（`agent-sdk/hosting` の「Multi-tenant isolation」）。`SessionStore` を渡すなら、アダプターのキーの接頭辞を分けるなどして、テナントごとに保存場所を与える、という項目です — [日本語](https://code.claude.com/docs/ja/agent-sdk/hosting#multi-tenant-isolation) / [English](https://code.claude.com/docs/en/agent-sdk/hosting#multi-tenant-isolation)

**機能改善**

- Fable の使用クレジットの同意プロンプトの説明の書き直しに合わせた変更（`errors`・`remote-control`・`settings-reference`・`env-vars`・`advisor`。詳細はハイライト 3 参照）
- **チェックポイントで戻すと、ほかで加えた変更が消えうることが書かれた**（`checkpointing`・`how-claude-code-works`・`glossary`・`settings-reference`）。`checkpointing` の h3「External changes not tracked」は「External changes can be lost」に改称されました（HTML の id は旧見出しの `#external-changes-not-tracked` のまま）。これまでの、セッションの中で編集したファイルしか追わず、外での手作業やほかのセッションの編集はふつう捉えない、という説明が、Claude がファイルの編集のツールを使ったファイルでは、コードを戻すと、選んだチェックポイントの後に自分やほかのセッションがそのファイルに加えた変更を捨てうる、になりました。戻す前に自分でコミットかコピーをし、Claude のツールが触れていないファイルはそのまま残ります。「How checkpoints work」の冒頭も「チェックポイントは Claude が編集するファイルの復元点」になり、「Rewind and summarize」からはファイルの編集がなかった場合のメニューの説明が外れました。`how-claude-code-works`・`glossary`・`settings-reference` の `fileCheckpointingEnabled` の、編集の前にファイルの写しを取る、という書き方も「Claude が編集するファイルの写しを取る」になり、`how-claude-code-works` にはチェックポイントの制限へのリンクが付いています — [日本語](https://code.claude.com/docs/ja/checkpointing#external-changes-not-tracked) / [English](https://code.claude.com/docs/en/checkpointing#external-changes-not-tracked)
- **worktree を外すときに gitignore したファイルが失われうることが書かれた**（`worktrees`・`best-practices`）。`worktrees` の「Clean up worktrees」に、`.env` のような gitignore したファイルは作業として数えられないので終了のときに失われうる、要るファイルは終える前にコピーする、という文が加わり、定期の掃除が worktree を残す場合の説明にも同じ注意が付きました。サブエージェントの worktree の扱いは、変更・未追跡のファイルか新しいコミットがあれば掃除の対象になるまで残り、`git status` がきれいで新しいコミットがなければすぐ外しうる、という項目の形になっています。`best-practices` の、名前のない worktree のセッションを終えたときの説明も、`git status` がきれいで新しいコミットがなければ外すことがあり、そうでないときや `-n` か `/rename` で名前を付けたときは先に尋ねる、になりました。ほかに、worktree の作成を止める「4 つのまれな場合」という書き方が、git の設定のエラーで作成が失敗したら、という書き方になっています — [日本語](https://code.claude.com/docs/ja/worktrees#clean-up-worktrees) / [English](https://code.claude.com/docs/en/worktrees#clean-up-worktrees)
- **Team か Enterprise の保存したログインでは組織の設定がふつう求められることが書かれた**（`server-managed-settings`・`settings-reference`）。`server-managed-settings` の「Fetch and caching behavior」の注記が、CLI か VS Code の拡張が保存した Team か Enterprise の claude.ai のログインでは、Anthropic はふつうセッションを始める前に組織の設定を求め、この要件は起動の扱いより優先する、という書き方になりました。キャッシュが切れた後に取得が失敗したときも、そうしたログインの開発者はふつうセッションを始められず、始まったセッションはサーバー管理設定なしで動きうる、となっています。「Enforce fail-closed startup」と「Security considerations」の表、`settings-reference` の `forceRemoteSettingsRefresh` も同じ方向で書き直されました — [English](https://code.claude.com/docs/en/server-managed-settings#fetch-and-caching-behavior)
- **権限のルールの優先順位の説明が改められた**（`permissions` の「Settings precedence」。2 回載るページの 2 か所とも）。権限のルールはほかの設定と同じ優先順位に従い、managed の設定が最上位でコマンドラインの引数でも上書きできない、という文が、既定では Claude Code がすべての設定のレベルとコマンドラインの引数からルールを合わせ（ワークスペースの信頼を待つ allow のルールは除く）、どのルールが決めるかは評価の順番を見る、になりました。「Special characters and `!` negation」からは、「Yes, and don't ask again」で承認したパスでは gitignore のパターンの文字がエスケープされる、という段落が外れています — [日本語](https://code.claude.com/docs/ja/permissions#settings-precedence) / [English](https://code.claude.com/docs/en/permissions#settings-precedence)
- **ベアモードで Agent SDK のフックのコールバックも動かないと書かれた**（`headless` の「Start faster with bare mode」）。`--settings` やフラグで読み込むプラグインのフックに加えて、Agent SDK のフックのコールバックも動かない、という文が加わり、注記も「フックの要らないスクリプトや SDK の呼び出しに勧めるモード」になりました。`plugin_errors` の説明からは、読み込まれなかったプラグインは `plugins` にない、という文が外れています — [日本語](https://code.claude.com/docs/ja/headless#start-faster-with-bare-mode) / [English](https://code.claude.com/docs/en/headless#start-faster-with-bare-mode)
- **`--restricted` の説明が書き直された**（`cli-reference` の「CLI flags」）。WebFetch とコマンドやコードを動かす組み込みのツールを外すこと、フラグで渡すフック・プラグイン・MCP サーバーはなおコマンドを動かせること、外したツールを残すには `--tools` で個別に名指すこと、組み込みのファイルのツールを作業ディレクトリと Claude Code 自身の一部のファイルに絞ることが、短い文で並ぶ形になりました — [日本語](https://code.claude.com/docs/ja/cli-reference#cli-flags) / [English](https://code.claude.com/docs/en/cli-reference#cli-flags)
- **フックの終了コード 2 を失敗とみなさない条件が改められた**（`hooks` の「Exit code output」など）。標準出力が空で、標準エラーに `No such file` か `can't open`（大文字小文字を問わない）があるとき、スクリプトがないものとみなして終了コード 2 をブロックしないエラーにする、という書き方になり、対象のイベントに `TeammateIdle` が加わりました。スクリプトのパスが間違っていれば直し、そうでなければ `decision: "block"` と `reason` の JSON を標準出力に出して 0 で終える、とあります。HTTP のフックの例は、Bash のツールの `PreToolUse` を、コマンドを調べるサービス（`https://hooks.example.com/pre-tool-use`）に送る形になりました（`hooks-guide` の例も `PostToolUse` を監査のサービスの `https://hooks.example.com/tool-use` に送る形になった）。`reloadSkills` の例の説明は、ルートに `SKILL.md` が 1 つあるリポジトリを同期する、になっています — [日本語](https://code.claude.com/docs/ja/hooks#exit-code-output) / [English](https://code.claude.com/docs/en/hooks#exit-code-output)
- **Agent SDK のフックのタイムアウトの説明が改められた**（`agent-sdk/hooks` の「Hook timeout」）。タイムアウトの後にアクションを止めるか続けるかをイベントごとに並べる、という導入になり、その他のイベントの項目が「`Notification`・`PreCompact`・`PostModelSwitch`」に絞られました。`onFailure: "block"` の注記も、`PreCompact` のコールバックがタイムアウトしたら圧縮を止める、だけになっています（`Elicitation` は外れた） — [日本語](https://code.claude.com/docs/ja/agent-sdk/hooks#hook-timeout) / [English](https://code.claude.com/docs/en/agent-sdk/hooks#hook-timeout)
- **バッファーを超えたメッセージからの再開の手順が改められた**（`agent-sdk/troubleshooting` の「CLIJSONDecodeError: JSON message exceeded maximum buffer size」）。大きな上限で始め直すときは、init の `SystemMessage` の `session_id` を `resume` に入れる、が基本になりました。複数の利用者に応じるアプリケーションでは利用者ごとにセッションの ID を持って再開し、ID を持っていない利用者には新しいセッションを始めます。`continue_conversation=True` は、1 度に 1 つの会話しか動かさないアプリケーションで ID を持っていない場合のもの、という位置づけになりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/troubleshooting#clijsondecodeerror-json-message-exceeded-maximum-buffer-size) / [English](https://code.claude.com/docs/en/agent-sdk/troubleshooting#clijsondecodeerror-json-message-exceeded-maximum-buffer-size)
- **Agent SDK の S3 の例がバケットを環境変数から読むようになった**（`agent-sdk/session-storage` の「Reference implementations」）。`bucket: "my-claude-sessions"` が、`TRANSCRIPT_BUCKET` の環境変数を読み、なければ自分の AWS アカウントが持つ S3 のバケットの名前を設定するよう求めるエラーを投げる形になりました — [日本語](https://code.claude.com/docs/ja/agent-sdk/session-storage#reference-implementations) / [English](https://code.claude.com/docs/en/agent-sdk/session-storage#reference-implementations)
- **Python の Agent SDK の `user` の説明が改められた**（`agent-sdk/python` の「`ClaudeAgentOptions`」）。Claude Code が親のプロセスの環境に加えて「グループ」も保つ、と書かれました。Read の出力の `"file_unchanged"` には「Claude Code v2.1.317 より前」と付いています（ハイライト 4） — [日本語](https://code.claude.com/docs/ja/agent-sdk/python#claudeagentoptions) / [English](https://code.claude.com/docs/en/agent-sdk/python#claudeagentoptions)
- **claude.ai から同期するスキルの条件が書き直された**（`skills` の「Where synced skills load」）。`CLAUDE_CODE_SYNC_SKILLS` なしで同期するには、ターミナルのセッションがフィーチャーフラグを取得し、claude.ai の `/login` を持つ必要があり、プロファイルかフェデレーションの資格情報がログインより上位のときや、`ANTHROPIC_AUTH_TOKEN`・`CLAUDE_CODE_OAUTH_TOKEN`・`apiKeyHelper` を設定したときは自動の同期がオフになる、という書き方になりました。同期しないセッションの例も、`CLAUDE_CODE_OAUTH_TOKEN` だけで `~/.claude.json` にアカウントがないか claude.ai の資格情報がないセッションと、Claude apps gateway・サードパーティのプロバイダー・`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` のセッション、になっています。`env-vars` の「Features that need feature-flag fetching」も「自動で」同期する、という書き方になりました。`skills` の `model` のフロントマターの説明は、計画モード・auto モード・モデルの制限のもとでもセッションのモデルのままになりうる、と短くなっています — [日本語](https://code.claude.com/docs/ja/skills#where-synced-skills-load) / [English](https://code.claude.com/docs/en/skills#where-synced-skills-load)
- **Projects の手順のスイッチの名前が替わった**（`claude-projects`）。デスクトップアプリの **Settings > Code** か **Settings > Claude Code** のスイッチが **Use this computer from your phone and claude.ai** から **Let your phone and claude.ai start sessions here** になりました（「Run a thread on your own computer」と「Lost contact with your folder」の 2 か所）。「Run a thread on your own computer」の 3 つ目の手順は「Allow the folder if Claude asks」になり、**Project settings > Environment** の **Folders Claude can use without asking** の外のフォルダーのときに **Allow Claude to work in a folder on your computer** のカードが出る、という書き方になっています — [English](https://code.claude.com/docs/en/claude-projects#run-a-thread-on-your-own-computer)
- **Desktop のセッションをクラウドへ送るメニューが替わった**（`desktop` の「Continue in another surface」・`claude-code-on-the-web`）。セッションのメニューの **Open in** の **Cloud** が **Continue in cloud** になり、エディターやファイルマネージャーで開くのは **Open in** から選ぶ、となりました。`claude-code-on-the-web` の注記も **Continue in cloud** を選ぶ、になっています — [日本語](https://code.claude.com/docs/ja/desktop#continue-in-another-surface) / [English](https://code.claude.com/docs/en/desktop#continue-in-another-surface)
- **Code Mode がまだオンでないときの行が載った**（`code-mode` の「Try Code Mode」）。確認の後、`Code Mode (experimental) will be on after you quit and start Claude Code again the same way. This session uses the ordinary tools.` の行が出たらこのセッションでは Code Mode はオフなので、終了して前の手順と同じように起動し直し、`is on` の行を探す、と加わりました。「Claude Code が再起動する」という文は外れています — [日本語](https://code.claude.com/docs/ja/code-mode#try-code-mode) / [English](https://code.claude.com/docs/en/code-mode#try-code-mode)
- **承認が残る見出しを減らす GitHub の設定が書かれた**（`approvals-pull-requests` の「Approvals waits for people」）。**Claude's approval still stands; dismiss it** を見る回数を減らすには、リポジトリの管理者に **Dismiss stale pull request approvals when new commits are pushed** をオンにしてもらう。GitHub がほとんどのプッシュで以前の承認をすべて外すので、承認し直しが要ることがある、という段落が加わりました — [日本語](https://code.claude.com/docs/ja/approvals-pull-requests#approvals-waits-for-people) / [English](https://code.claude.com/docs/en/approvals-pull-requests#approvals-waits-for-people)
- **コード インテリジェンスのプラグインの表にバイナリの入れ方が付いた**（`plugins/code-intelligence` の「Install a code intelligence plugin」）。Binary の列に、`csharp-ls` は .NET のツール、`gopls` は `go install` で入れる、`jdtls` は Eclipse JDT.LS から、`kotlin-lsp` は JetBrains の Homebrew の tap から、`lua-language-server` は Homebrew か Linux のパッケージマネージャーかリリースのページから、`intelephense` と `typescript-language-server` は npm で、`pyright-langserver` は `pyright` のパッケージから、`ruby-lsp` は gem、`rust-analyzer` は rustup のコンポーネント、`sourcekit-lsp` は Swift のツールチェーンに含まれる、と加わりました。プラグインに言語サーバーは含まれない、という文と、**Never for this plugin** の「ほかのプラグインには出る」という部分は外れています — [日本語](https://code.claude.com/docs/ja/plugins/code-intelligence#install-a-code-intelligence-plugin) / [English](https://code.claude.com/docs/en/plugins/code-intelligence#install-a-code-intelligence-plugin)
- **自動モードの課金の通知の説明が改められた**（`auto-mode-classifier-billing` の「Respond to the notice」）。通知が答えを待てないとき（非対話モードなど）はセッションが auto モードで続く、という書き方になり、`-p` では標準エラーに、`stream-json` の出力では `system` の警告のメッセージに通知の文が出ます。ゲートウェイを名指す通知を認めると、Claude Code はこのマシンで 24 時間その文を省くことがある、となりました — [English](https://code.claude.com/docs/en/auto-mode-classifier-billing#respond-to-the-notice)
- **Code Review の書き方が改められた**（`code-review`・`code-review-customize`・`code-review-setup`）。`code-review` では、既定で正しさに絞ることの説明から「書式の好みやテストの不足ではなく」が外れ、レビューを実行する時機は、Owner がオンにした後にリポジトリごとに変えられる、という書き方になりました。自動でレビューが走るリポジトリでは、プッシュでレビューが「始まりうる」になっています。`code-review-customize` では、`CLAUDE.md` の規則にはっきり反する変更を Code Review が指摘しうる、という書き方（以前は「指摘になる」）になり、スキルを含める `@` の行の規則は、シンボリックリンクならコピーに置き換える、のような手順の形になりました。Code Review はスキルを動かさない、という文は外れています。`code-review-setup` の組織の行の説明は、Coverage の項目が「Selected repositories」になり、各リポジトリは次のプルリクエストから対象になる、という文が外れました — [English](https://code.claude.com/docs/en/code-review-customize#write-a-skill-line-that-code-review-includes)
- **サブエージェントとセッションの再開の説明が改められた**（`sub-agents`・`sessions`・`errors`）。`sub-agents` の「Invoke subagents explicitly」では、選んだエージェントが再開でも保たれ、ツールの制限とモデルも戻る、という段落が、`Explore` のような組み込みのサブエージェントも渡せる、という文に替わりました。`sessions` の「What a resumed session restores」からは Agent の項目が外れ、`errors` の「Session agent no longer available」からは、警告がどの再開の仕方で出るかの説明が外れています。`sub-agents` では、`SendMessage` で再開したエージェントが再開したサブエージェントに報告するのが「対話のターミナルのセッションで」と書かれ、バックグラウンドのサブエージェントの「部分の作業が失われない」という部分は外れました — [日本語](https://code.claude.com/docs/ja/sub-agents#invoke-subagents-explicitly) / [English](https://code.claude.com/docs/en/sub-agents#invoke-subagents-explicitly)
- **モデルのエラーの対処で、別名を勧めるのが Anthropic API に限られた**（`errors` の「There's an issue with the selected model」「Model not found」）。`sonnet` や `opus` のような別名を使う、という対処が「Anthropic API では」と限定され、別名の行き先は時とともに変わりうる、と書かれました。サードパーティのプロバイダーでは今のモデルの版を固定する、という案内が付いています。「pkill pattern matches the Claude Code process」も、Linux でだけ拒む、という書き方に整理されました — [日本語](https://code.claude.com/docs/ja/errors#theres-an-issue-with-the-selected-model) / [English](https://code.claude.com/docs/en/errors#theres-an-issue-with-the-selected-model)
- **スケジュールされたタスクの作成の画面の説明が改められた**（`routines` の「Create from the web」）。ダイアログが claude.ai のチャットのタスクも作る、という段落が外れ、**Repository** の行に **Picking a repository makes this a Claude Code task** とあればリポジトリを選ぶとクラウドセッションで Claude Code を動かすタスクになり、リポジトリを飛ばしてスケジュールのトリガーだけを足すと claude.ai のチャットのタスクになる、という注記が加わりました。routines の名前が残る場所の CLI の項目は、`/schedule` の `/routines` の別名だけになっています — [日本語](https://code.claude.com/docs/ja/routines#create-from-the-web) / [English](https://code.claude.com/docs/en/routines#create-from-the-web)
- **プラグインの組織向けの例に `autoUpdate` が付いた**（`plugins/org`）。「Allow the official marketplace and your own」と「Assign release channels to user groups」の `extraKnownMarketplaces` の例で、自分の組織のマーケットプレイスの項目に `"autoUpdate": true` が加わりました — [日本語](https://code.claude.com/docs/ja/plugins/org#allow-the-official-marketplace-and-your-own) / [English](https://code.claude.com/docs/en/plugins/org#allow-the-official-marketplace-and-your-own)
- **mod の背景のシェーダーの試し方が改められた**（`plugins/mods/interface` の「Animate a backdrop with a shader」）。光がまだ青いときは、権限のプロンプトか質問に答え、メッセージとボタンから離れた所を、押したままにしたりドラッグしたりせずに 1 回クリックしてポインターを動かす、という書き方になりました。メモの例の、次の「ローカルの」セッションで読み戻す、という書き方と、`hello-tabs` の `$.store` が「マシンの」セッションの間で保たれる、という書き方も加わっています — [日本語](https://code.claude.com/docs/ja/plugins/mods/interface#animate-a-backdrop-with-a-shader) / [English](https://code.claude.com/docs/en/plugins/mods/interface#animate-a-backdrop-with-a-shader)
- **セルフホストの環境の説明が改められた**（`self-hosted-environments-configuration`・`self-hosted-environments-quickstart`）。Stop フックのスクリプトの以前の写しを置き換える手順は、`checked out in the project directory` の文字がなければ置き換える、という書き方になり、サブモジュールがあるなら今のスクリプトの扱いを確かめる、と加わりました（未プッシュのコミットのプロンプトからブランチの名前が消える、という文は外れた）。`CLAUDE_RUNNER_SESSION_ID` の説明から「変数があると思い込まない」が、ガイド付きの設定の説明から「保存したシークレットのファイルで」が、ランナーが終了したときの節から「終わったターンはテストのセッションを終えない」が外れています — [English](https://code.claude.com/docs/en/self-hosted-environments-configuration#replace-an-earlier-copy-of-the-stop-hook-script)
- **`settings-reference` のほかの項目の書き方が改められた**。`maxEffortLevel` から「あるスコープの上限はほかのスコープから上げられない」が、`spinnerTipsOverride` から「自分のものも含めて」が、`agentPushNotifEnabled` から `true` と `false` の説明の 2 行が外れました。`terminalTitleFromRename` の「名前を付けた後も」から「さえ」が外れています — [English](https://code.claude.com/docs/en/settings-reference#maxeffortlevel)

**その他**

- **例のパッケージ名がプレースホルダーになった**（`mcp`・`agent-sdk/mcp`・`plugins/marketplace-reference`・`plugins/relevance`・`managed-mcp`）。`mcp` と `agent-sdk/mcp` の `@example/mcp-server`・`@your-org/api-mcp-server` などが `<MCP_SERVER_PACKAGE>` に、`plugins/marketplace-reference` の `@your-org/formatter` が `@<SCOPE>/<NAME>` に、`plugins/relevance` の `your-sdk` が `<SDK_PACKAGE>` になりました。`managed-mcp` の `serverCommand` の例は `["npx", "-y", "@modelcontextprotocol/server-filesystem", "."]` に、拒否リストの例は `["python", "/usr/local/bin/unapproved-server.py"]` になり、完全一致の説明は一致しない 2 つの例を並べる形になっています — [日本語](https://code.claude.com/docs/ja/managed-mcp#how-servercommand-entries-match) / [English](https://code.claude.com/docs/en/managed-mcp#how-servercommand-entries-match)
- **`setup-token` のトークンの「モデルの要求しかできない」という説明が外れた**（`authentication`・`mcp`・`remote-control`・`agent-sdk/claude-code-features`）。Remote Control のセッションを作れない、claude.ai のコネクターを読み込まない、という結論は残っています。`agent-sdk/claude-code-features` では `settingSources: []` の説明も短くなりました — [English](https://code.claude.com/docs/en/authentication#generate-a-long-lived-token)
- `remote-control`: Trusted Devices の説明から「ターミナルには別の登録の手順はない」と「別の登録のコマンドはない」が外れた — [English](https://code.claude.com/docs/en/remote-control#trusted-devices)
- `approvals-policy`: 「No rule covers any changed file」の行から、ルートのポリシーファイルがないとき、ディレクトリのポリシーファイルの下のファイルを変えないプルリクエストにはチェックが出ず必須のチェックが待つ、という文が外れた — [English](https://code.claude.com/docs/en/approvals-policy#how-rules-combine-into-one-verdict)
- `agent-view`: `@` で選べる worktree の説明から、リポジトリの外に足した worktree は出ない、という文が外れ、worktree を作らない場合の項目から「`.claude/worktrees/` に Claude が作ったものか、`git worktree add` でほかの場所に作ったものか」という部分が外れた — [English](https://code.claude.com/docs/en/agent-view#how-file-edits-are-isolated)
- `chrome`: CLI と VS Code が 1 つの設定を共有する、という文から「どちらでオンにしても両方でオンになる」が外れた — [English](https://code.claude.com/docs/en/chrome#enable-chrome-by-default)
- `computer-use`: 設定がプロジェクトごとに保たれる、という文から「computer use を使うプロジェクトごとに一度だけ」が外れた — [日本語](https://code.claude.com/docs/ja/computer-use#enable-computer-use) / [English](https://code.claude.com/docs/en/computer-use#enable-computer-use)
- `cross-session-messaging`: macOS と Linux では認証の行は任意、という項目から「あってもなくても接続を受け付ける」が外れた — [English](https://code.claude.com/docs/en/cross-session-messaging#the-sessions-inbox-socket)
- `desktop-scheduled-tasks`: 実行のセッションでできることの説明から、Claude が自分で始めたセッションと同じようにファイルの編集やプルリクエストの作成ができる、という文が外れ、**Status** から「タスクを消さずに」が外れた — [English](https://code.claude.com/docs/en/desktop-scheduled-tasks#find-a-runs-session)
- `gitlab-ci-cd`: 「How it works」から 3 つ目の「Sandboxed execution」の項目が外れた — [English](https://code.claude.com/docs/en/gitlab-ci-cd#how-it-works)
- `scheduled-tasks`: cron の式がローカルの時間帯で解釈される、という文から「UTC ではなく」が外れた — [日本語](https://code.claude.com/docs/ja/scheduled-tasks#how-session-scoped-scheduled-tasks-run) / [English](https://code.claude.com/docs/en/scheduled-tasks#how-session-scoped-scheduled-tasks-run)
- `security-guidance`: プラグインが自動で動く、という文の後の「呼び出すものも覚えるコマンドもない」が外れた — [日本語](https://code.claude.com/docs/ja/security-guidance) / [English](https://code.claude.com/docs/en/security-guidance)
- `vs-code`: 診断のツールを拒否のルールで名前で止める例の説明がまとまり、`Read` の拒否のルールはどちらのツールも覆わない、という文が外れた — [English](https://code.claude.com/docs/en/vs-code#the-built-in-ide-mcp-server)
- `accessibility`: スクリーンリーダーのモードをオンにする項目から「プロジェクトのファイルを変える必要はない」が外れた — [日本語](https://code.claude.com/docs/ja/accessibility#turn-on-screen-reader-mode) / [English](https://code.claude.com/docs/en/accessibility#turn-on-screen-reader-mode)
- `amazon-bedrock`: Bedrock の API キーの説明から「ほかの AWS の資格情報があっても資格情報のチェーンを解決しない」が、「Zero token counts in /context」から「ほかの行は影響を受けない」が外れた — [日本語](https://code.claude.com/docs/ja/amazon-bedrock#use-an-amazon-bedrock-api-key) / [English](https://code.claude.com/docs/en/amazon-bedrock#use-an-amazon-bedrock-api-key)
- `auto-mode-config`: 信頼する基盤の設定の手引きから「一度にすべてを埋めなくてよい」が外れた — [English](https://code.claude.com/docs/en/auto-mode-config#define-trusted-infrastructure)
- `claude-apps-gateway`: CLI と Claude Desktop は別々にサインインする、という文から「ゲートウェイのセッションは共有されない」が、資格情報の項目から「先に claude.ai からログアウトしなくてよい」が外れた — [English](https://code.claude.com/docs/en/claude-apps-gateway#connect-claude-desktop)
- `fullscreen`: 「fullscreen」という言葉はウィンドウの最大化とは関係ない、という注記が外れた — [日本語](https://code.claude.com/docs/ja/fullscreen) / [English](https://code.claude.com/docs/en/fullscreen)
- `monitoring-usage`: フックのプラグインのメトリクスのイベントから、サードパーティのマーケットプレイスのプラグインと利用者が設定したフックは出さない、という文が外れた — [English](https://code.claude.com/docs/en/monitoring-usage#hook-plugin-metrics-event)
- `plugin-evals`: `arm: both` の説明から「いずれにせよ」が外れた — [English](https://code.claude.com/docs/en/plugin-evals#write-and-refine-cases)
- `plugins/cli-reference`: `plugin init` の説明から「インストールの手順なしで」が、README の助言の説明から「判定の行や終了コードを変えない」が外れた — [English](https://code.claude.com/docs/en/plugins/cli-reference#plugin-init)
- `plugins/create`: `.claude/` から移したスキルとエージェントの説明から「2 つの組はぶつからない」が外れた — [English](https://code.claude.com/docs/en/plugins/create#convert-an-existing-claude-setup)
- `sandbox-environments`: 例の dev container の説明から、ファイアウォールがあるので無人の作業で `--dangerously-skip-permissions` を使える、という文が外れた — [English](https://code.claude.com/docs/en/sandbox-environments#dev-containers)
- `keybindings`: vim モードの `Other` の行で Escape を押したときの説明から「質問は開いたまま」が外れた — [English](https://code.claude.com/docs/en/keybindings#vim-mode-interaction)
- `statusline`: `cache_write_tokens` の説明から「最初の要求の初めの書き込みも含む」が、例の説明から「Python と Node.js は JSON を組み込みで読める」が外れた — [日本語](https://code.claude.com/docs/ja/statusline#prompt-cache-fields) / [English](https://code.claude.com/docs/en/statusline#prompt-cache-fields)
- `tools-reference`: Bash の「Timeout and output limits」から「コマンドごとのタイムアウトは設定しない」が、Edit から「正規表現やあいまいな一致は使わない」が、NotebookEdit から「Edit のようにノートブック全体で文字列を置き換えない」が外れた — [English](https://code.claude.com/docs/en/tools-reference#edit-tool-behavior)
<!-- light:minor-updates:end -->

見出しマップ（`en/claude_code_docs_map.md`）は、更新時刻が 2026年11月28日 05:00:48 UTC から 2026年11月28日 23:58:19 UTC に替わったほか、見出しの 10 行が加わり、1 行が改称されました（7,002 行から 7,012 行）。加わったのは、`artifacts` の「Sync a design system from your repository」とその下の 2 つ、`routines` の「A scheduled task turned off with a usage credits notice」、`plugins/mods/interface` の「Handle missing `$.store` values in cloud sessions」、`plugins/mods/events` の「Stop a prompt」「Change command arguments」「Change system prompt, context, or skill text」、`agent-sdk/typescript` の「`SDKSessionWritesLostMessage`」「Cache-write token fields」で、改称は `checkpointing` の「External changes not tracked」から「External changes can be lost」です。どれも `llms-full.txt` の見出しの変化と同じで、今回、見出しマップにだけ先に載った見出しはありません。`llms-full.txt` のコードフェンスの外の見出しは、2 回載るページの写しも数えて 6,635 から 6,645 になりました。

**参考リンクについて**: 日本語版は、変わった 80 ページの HTML を取得して確かめました。見るのは、見出しの id があるかと、今回の差分で出入りしたコードの字句（版の数字・キー名・リンク先など。base と head の `llms-full.txt` で数が違うものだけ）が英語版と同じだけあるかです。大幅更新の 4 ページは、新しい見出しの id と、`v2.1.332`・`claude-sonnet-5`・`/design-sync`・`v2.1.329`・`SDKSessionWritesLostMessage`・`unanswered`・`@claude review stop` などの数が英語版と一致したので、日本語版にもリンクしています。軽微な更新でも、同じように一致した項目には日本語版を付けました。一方、変更が説明の文だけで、照らせる字句がない項目（`checkpointing`・`server-managed-settings`・`settings-reference`・`cli-reference`・`code-review-customize`・`claude-projects` や、文が外れただけの項目など）は、日本語版が追従したかを判定できないため、英語版だけにしています。`remote-control` の引用符付きの見出しの id は英語版と日本語版で食い違う（英語版だけに曲がった引用符が付く）ため、親の見出しを使っています。h5 などで HTML の id がない見出しは、親の見出しの id を使っています。**changelog ページへのリンクは、本サマリの方針どおり付けていません。**

## 新着情報

<!-- light:whats-new:start -->
（今回の差分に新着情報（`whats-new/`）のページはありません）
<!-- light:whats-new:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-27.md](./archives/latest/2026-11-27.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-27.md](./archives/latest-detail/2026-11-27.md)

<!--
base_commit: ff1331b1ac08161c9abe13ea96b72c30b1a450ff
head_commit: ef46fc878d90bcf80f2466fa6ac81d358e6c2d2d
generated_at_full: 2026-11-29T15:07:44+09:00
-->
