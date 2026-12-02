# 週次サマリの要約ルール（体裁・構成・選定・書きぶり）

公式「What's new」の一覧ページ（`code.claude.com/docs/en/whats-new`）は Week 37（2026-09-07〜11）で更新が止まった。本ルールは、公式が出していた **W32〜W37 の一覧** と、各週に公式が載せた範囲の **Claude Code changelog** を突き合わせて導いた選定の観点（2.）に、作業指示者の指示（2026-12-02）による体裁・構成・書きぶりの改訂を加えたものである。W38 以降はこのルールで、changelog から独自に作る。

> 校正に使った原文は `f3975026a5a190630de14f0fa0603c6c42e4c299:official-llms-txts/code.claude.com/docs/llms-full.txt`（= `5ed6008^`。What's new が一覧から外れる直前の取り込み）の `whats-new/*` 節。

> [!WARNING]
> 2026-12-02 改訂の体裁・構成（0.・1.・3.・4.・5.）に、`render_weekly.py`（下書き JSON の形・`render`・`check`）と `weekly-summary-reviewer` の入力形式はまだ対応していない。対応するまで、週次 bot の自動実行は `check` で失敗しうる。Week 48 は手作業でこの改訂に合わせた試作である。

## 0. 体裁（ファイル冒頭とサマリの注意事項）

- frontmatter は次の順に 4 行
  1. `作成日: YYYY-MM-DD`
  2. `対象週: Week <NN>（YYYY年M月D日〜YYYY年M月D日）`。終了日にも年と月を書く（月末・年末をまたぐ週で省略の規則が要らないように）。数字は 0 埋めしない（`2026年9月13日`）
  3. `対象リリース: '[v<最初>](https://code.claude.com/docs/en/changelog#<最初のアンカー>) 〜 [v<最後>](https://code.claude.com/docs/en/changelog#<最後のアンカー>)'`。始点と終点の両方に changelog の該当箇所へのリンクを付ける（アンカーは版の `.` を `-` にしたもの。`2.1.332` → `#2-1-332`）。1 リリースだけの週は `'[v<版>](…#<アンカー>)'`、0 件の週は `なし`
  4. `出典: '[Claude Code changelog](https://code.claude.com/docs/en/changelog)'` に固定する
  - YAML では値の先頭の `[` が配列の始まりになるので、リンクで始まる値（対象リリース・出典）は単引用符で囲む
- 見出しは `# Claude Code 週次サマリ: Week <NN>（YYYY年M月D日〜YYYY年M月D日）`。範囲の書き方は frontmatter と同じ
- 見出しの直後に、サマリの注意事項を GitHub のアラートで置く。種類は `NOTE`（読み飛ばしても目に入るべき補足。毎週同じ文面なので、より強い `IMPORTANT` は警告疲れを招く）。文面は固定:

  ```markdown
  > [!NOTE]
  > 本サマリは、[Claude Code changelog](https://code.claude.com/docs/en/changelog) から独自にまとめたものです。
  > また、[Desktop アプリ（Claude Code デスクトップ版）](https://code.claude.com/docs/ja/desktop-quickstart)単独の更新は Claude Code changelog に記載されないため含みません。
  ```

- 取り込みの時間帯（日曜 15:00〜土曜 15:00 JST）は本文に書かない。対象週と対象リリースは frontmatter で足りる（時間帯の定義は SKILL.md「対象期間」）

## 1. 構成（変更区分の見出しの下に、全項目をフラットに並べる）

- 原則として**全項目を同じ形の箇条書きで並べる**。「目玉 1 件＋その他」のように 1 件だけ扱いを変えると、読み手が「なぜこれだけ別扱いか」を推し量ることになるため
- 本文は `## 主要な変更` の見出しの下に置く（公式の What's new と同じく、その週の変更から選んで載せるため）
- 例外は**新モデルの追加**だけ。新モデルは `## 主要な変更` の直後、区分の見出しより上に `> [!IMPORTANT]` のアラートで 1 件だけ置き、区分の節には含めない
- 項目数は **4 件**を目安にする（公式の一覧の「目玉 1 件＋その他 3 件」と同じ粒度。公式 24 週中 21 週が計 4 件）。同じ週に選定の観点（2.）を満たす項目が多ければ 5 件まで
- **変更区分は項目ごとに書かず、`### <変更区分の表示名>` の見出し（`## 主要な変更` の下の h3）にする**。各項目は、その区分の節に置く（changelog の掲載順は維持しない）
  - 見出しの順は 4. の表の順（docs サイトの見出しの順 `Added` → `Changed` → `Improved` → `Fixed` に合わせ、`Changed` の見出しに入る更新・廃止は仕様変更の直後）
  - 項目が 0 件の区分は見出しを置かない
- 各項目の 1 行目は `- [<機能領域>] <項目名>`（changelog の `[VSCode]` と同じ書き方）
  - 機能領域は 5. の語彙から 1〜3 個を `, ` で区切って 1 つの `[]` に入れる（`[Skills, MCP]`）。主な領域を先に書く
  - 項目名は体言止めで、「。」を付けない。太字にしない
- 2 段目以下に内容を書く。深さは内容の関係に合わせる（3.）
- 同じ区分の節の中では、選定の優先順位（2.1）の高い順に並べる。同順位なら changelog の掲載順
- 版番号は本文に書かない（公式の一覧も書かない）。対象リリースの範囲は frontmatter に出す（0.）

## 2. 選定観点

### 2.1 優先順位

1. **新モデル**（公式 24 週中 5 週: W16 Opus 4.7・W22 Opus 4.8・W27 Sonnet 5・W30 Opus 5・W36 Fable 5.1）。changelog では `Added Claude <Model> (<id>), now the default …` / `Introducing Claude <Model>` の形で載る。**新モデルがある週は必ず取り上げ、1. の例外の形で置く**
2. **新しい作業の型を生むコマンド・機能**（例: W37 `claude plugin eval`、W32 セッション間メッセージ、W20 エージェントビュー、W24 `/cd`、W25 アーティファクト）。単独で「これまでできなかったことができる」もの
3. **大きな対象への提供拡大**（例: W21 Pro プランで auto モード、W23 サードパーティーのプロバイダーで auto モード、W18 Git Bash なしの Windows）

同順位が複数あれば、changelog の `Added` で記述が長く、関連項目が多いもの（その週に何版かにわたって手が入っているもの）を先にする。

### 2.2 続けて選ぶもの

- 新しいコマンド・フラグ・サブコマンド（W36 `/skill-doctor`、W35 `--restricted`、W26 `claude mcp login` 系）
- **既定の挙動が変わるもの**（W33 fork モードが既定でオン、W27 サブエージェントが既定でバックグラウンド、W32 auto モードが既定の権限モード）
- 広く効く設定・環境変数（W37 `maxEffortLevel`、W35 `modelPicker`、W34 `ANTHROPIC_DEFAULT_MODEL`）
- 安全性・権限に関わる変更（W28・W25 の auto モードの保護、W23 `acceptEdits` での確認）
- 体感に効く不具合の修正は **1 件まで**。新しい設定や環境変数を伴う挙動の変更に限る（W37 WebFetch の 5 分の期限 = `Fixed` 欄の項目だが `CLAUDE_CODE_WEBFETCH_DEADLINE_MS` が加わった）

出どころは大半が `Added` 欄。`Changed` 欄から選ぶこともある（W33 `@` でセッションを指定）。

### 2.3 選ばないもの

W32〜W37 の公式が取り上げなかった項目の傾向。原則として選ばない。

- 一般の不具合修正・性能改善・文言やヒント（スピナーの tip 等）の変更
- 組織の管理者向けの細目: managed settings の個別キー、Claude apps gateway、OpenTelemetry・テレメトリ、`claude self-hosted-runner` のフラグ
- 特定プロバイダーだけの調整用の環境変数（`ANTHROPIC_BEDROCK_REGION_PREFIX` 等）
- `[Claude Tag]` `[Code Review]` `[Claude Code on the web]` の付いた細目
- `[VSCode]` の付いた項目は、大きな機能に限り 1 件まで（W32 Focus view）

### 2.4 束ねる

同じ週に同じ話題の項目が複数あれば 1 件に束ねる（W33 GitLab: `--worktree` の MR URL ＋ マーケットプレイスの `gitlab.com` URL、W29 アーティファクト: MCP コネクタ ＋ 共有リンク ＋ 編集者ロール）。束ねた項目の変更区分が異なるときは、主な項目の区分の節に置き、区分の違う内容は 2 段目に「（改善）」のように括弧で添える。

### 2.5 対象外（入力に無いもの）

入力は Claude Code の changelog だけなので、**Desktop アプリ単独の更新・Web 単独の更新は扱わない**（W32〜W37 の公式では機能 16 件中 5 件が Desktop だったが、changelog には載らない）。changelog に `[VSCode]` 等の接頭辞付きで載るものは 2.3 の基準で扱う。

## 3. 書きぶり

### 3.1 文体と句点

- 本文（項目の 2 段目以下）は**体言止め**または**常体（である調）**で簡潔に書く。「です・ます」は使わない（0. の注意事項のアラートは除く）
- **体言止めの文には「。」を付けない**。名詞・名詞相当の語（コード表記・名称・値を含む）で終わる文が該当する（「〜は変更なし」「表示形式は `<server名>:<skill名>`」「単独で無効化・アンインストール可能」、対象の列挙の各行）
- **それ以外の文には「。」を付ける**。述語で終わる常体の文（「〜を拒否できる。」）と、述語を省いて助詞で言い切る文（「〜が使用可能に。」）が該当する
- 例:

  ```markdown
  ### 追加

  - [Skills, MCP] MCP サーバーの skill（β版）
    - MCP サーバーが提供する skill が使用可能に。
      - `/` の候補リスト上の表示形式は `<server名>:<skill名>`
      - MCP サーバーが提供しないほかの skill の名前は変更なし
  ```

### 3.2 箇条書きの深さ

- 深さは**内容の関係**に合わせる。一律に同じ深さにしない。主な事実を 2 段目に、それを補足・限定する事実（表示形式、例外、条件）をその下に書く
- **同じ変更が複数の対象に及ぶときは、対象を 1 つずつ箇条書きにする**（プロバイダー、OS、プラン、コマンドの並びなど）。文中に「A、B、C」と並べない

  ```markdown
  - [Code Mode] ターミナルのセッションでの提供の拡大
    - 次のプロバイダーのターミナルのセッションでも使用可能に。
      - Amazon Bedrock
      - Google Cloud's Agent Platform
      - Microsoft Foundry
      - Claude Platform on AWS
  ```

### 3.3 変更区分を明確にする

- 各項目が、changelog のどの変更区分（4.）に当たるかが**読んで分かる**ように書く。置いた区分の節の見出しに加えて、項目名で「何が新しく加わったのか」「既存の何がどう変わったのか」を区別する
  - 新しく加わったもの: 「新しい hook イベント `PreSkillShellCommand`」「plugin マニフェストの新しいフィールド `optionalDependencies`」のように、既存の機能の手直しと読まれない項目名にする
  - 既存の機能の手直し: 「`/foo` の既定値」「`bar` 設定の上限」のように、何が変わったかを項目名に入れる
- **`Added` 欄でも新機能とは限らない**。行に `now also available` / `now also works` / `now available on` / `support in … on …` 等があれば、既存の機能の**提供の拡大**として項目名に「提供の拡大」と書く（W43 の `/auto-mode-setup` は 8 月からドキュメントにあり、2.1.304 は Bedrock 等への拡大だった）

### 3.4 内容

- **何ができるか → そのうれしさ** の順に書く。**うれしさは changelog の文中の目的節（`so …` / `for …` / `instead of …` / `without …`）から取る**。changelog に無い効用を足さない（推測で「便利に」「効率が向上」と書かない）。目的節が無ければ「何ができるか」だけでよい
- 条件は短く添える: プラン（Pro・Max、Team・Enterprise）、OS（macOS・Linux）、提供段階（α版・β版、プレビュー版、リサーチプレビュー版）、開始日。changelog に書かれている場合だけ書く
- 互換性の注意（変更より前のバージョンでの挙動など）が changelog の同じ行にあれば書いてよい。版番号は書かず「従来のバージョンでは」と書く（3.5）
- 新モデルは「モデル名・何の既定になったか・コンテキスト長・価格」だけ書く（W36 は 12 語）。価格は `$` を使わず「100 万トークンあたり 10 ドル／50 ドル」と書く（GitHub の Markdown は `$…$` を数式として描画するため）

### 3.5 用語・表記

- **Claude Code の構成要素の名前は英語のまま書く**。公式 docs の日本語版の changelog（`official-llms-txts/code.claude.com/docs/ja/changelog.md`）は全文が英語のままで、リファレンスでも英語のまま使われることが多いため
  - skill / skills、hook / hooks、plugin / plugins（単複は文脈で選ぶ）
  - ほかの語（subagent、marketplace など）は、迷ったら公式 docs の日本語版の地の文の多数派に合わせる。日次サマリと揃えるため、決めた語はこの節に足す
- 製品名・機能名・プロバイダー名は公式の英語表記のまま（Code Mode、Remote Control、Google Cloud's Agent Platform、Claude Platform on AWS）
- 既存の日次サマリに合わせる用語: auto モード、fast モード、effort レベル、サブエージェント、アーティファクト、フルスクリーン表示、computer use
- 提供段階（リリースレベル）のアルファ・ベータはギリシャ文字で **α・β** と書く（カタカナにしない）。preview・α・β のようなリリースレベルには「版」を付ける（**α版**・**β版**・**プレビュー版**・**リサーチプレビュー版**）
- Claude Code（ソフトウェア）のバージョンに言及するときは「**バージョン**」と書き、「版」は使わない（「版」は書籍やレポートなどの文書を想起させるため）。変更が適用されたバージョンより前を指すときは「**従来のバージョン**」と書く。例外は上のリリースレベルの「α版」「β版」など
- 日付は「2026年9月13日」の形。`Week N` は英語のまま

## 4. 変更区分

changelog の各項目は先頭の語（`Added` など）で区分が分かる。docs サイトの changelog は、これを `Added` / `Changed` / `Improved` / `Fixed` の 4 見出し（と折りたたみの「N improvements」「N bug fixes」）にまとめて表示している（2026-12-02 の全量調査。`Updated` と `Removed` は `Changed` の見出しに入る）。

見出しは下の表の上から順に並べる（1.）。

| 先頭語 | 件数（全版） | 表示名（見出し） | 使い方 |
|---|---|---|---|
| `Added` | 1,165 | 追加 | 新しい機能・コマンド・設定・イベント・フィールド。提供の拡大も区分は「追加」とし、項目名で示す（3.3） |
| `Changed` | 880 | 仕様変更 | 既定値・上限・権限・名称や文言・挙動を、別の仕様に置き換える（評価を含まない中立の語）。改善・bug fix・更新のいずれでもない変更 |
| `Updated` | 51 | 更新 | 中身を最新の状態に合わせる（同梱 skill の中身、UI の文言、価格・プランの表示など。skill に限らない） |
| `Removed` | 58 | 廃止 | 機能・設定・コマンドを取り除く |
| `Improved` | 1,200 | 改善 | 性能・信頼性・分かりやすさの向上（評価を含む語。`now`・`faster`・`clearer` を伴いやすい） |
| `Fixed` | 6,546 | bug fix | 不具合の修正。**実際の変更内容を読み、不具合の修正であると確かめたものだけ**この表示名にする。修正でないもの（仕様の変更など）は内容に合う区分にし、`evidence` に元の先頭語を残す |

- 上の 6 語以外の先頭語（`Reduced`、`Reverted`、`Deprecated`、`Renamed` など。計約 1,000 件）は、docs サイトがその項目を入れている見出しに従う（`Improved` 見出し → 改善、`Changed` 見出し → 仕様変更、`Added` 見出し → 追加）
- 区分の境界は書き手次第の項目がある（例: 2.1.212 `Updated` の文言変更と 2.1.300 `Changed` の文言変更は同じ性質）。区分は先頭語で機械的に決め、内容の説明は本文で補う
- 調査の記録: `.claude/work/weekly-summary/research/`（先頭語の全量と docs の見出しとの対応、`Updated` / `Improved` / `Changed` の使い分けの分析）

## 5. 機能領域

- 機能領域は**変わった機能**を示す。提供先（プロバイダー・OS・プラン）ではない（Code Mode が Bedrock で使えるようになった変更は `Code Mode`。プロバイダー名は本文に書く）
- 下の語彙だけを使う。当てはまる語が無いときは、この表に 1 行足してから使う（「Other」のような逃げ道の語は作らない）
- 表記は英語。構成要素（数えられるもの）は複数形で語頭を大文字（Skills、Hooks、Plugins）。機能名・製品名は公式の表記に寄せた単数形（Code Mode、Remote Control）

| 領域 | 含めるもの |
|---|---|
| Models | 新モデル、既定のモデル、effort、fast モード |
| Skills | skill・カスタムのスラッシュコマンドの定義と読み込み |
| Hooks | hook のイベント・入出力 |
| Plugins | plugin、marketplace、`plugin.json`、`claude plugin` |
| MCP | MCP サーバー、コネクタ、`.mcp.json`、`/mcp` |
| Subagents | サブエージェント、agent の定義、agent teams |
| Mods | mod |
| Code Mode | Code Mode |
| Workflows | Workflow ツール、`ultracode` |
| Permissions | 権限モード、allow / deny のルール、権限の確認 |
| Auto mode | auto モード |
| Sandbox | サンドボックス |
| Settings | `settings.json` の一般のキー、環境変数、`/config` |
| Enterprise | managed settings、組織のポリシー |
| Sessions | 再開、バックグラウンドのセッション、エージェントビュー、セッション間メッセージ |
| Context | コンパクション、コンテキストウィンドウ、CLAUDE.md、メモリ |
| Terminal UI | プロンプト入力、フルスクリーン表示、status line、キー操作 |
| CLI | `claude` のサブコマンド・フラグ、`claude -p` |
| Scheduled tasks | `/loop`、`/schedule` |
| Code review | `/code-review`、`/ultrareview` |
| Artifacts | アーティファクト |
| Computer use | computer use、Claude in Chrome |
| Remote Control | Remote Control |
| IDE | VS Code 拡張などの IDE 連携 |
| SDK | Agent SDK |
| Web | Claude Code on the web、cloud sessions |
| Providers | Amazon Bedrock・Google Cloud's Agent Platform・Microsoft Foundry・Claude Platform on AWS との接続そのもの |
| Gateway | Claude apps gateway |
| Telemetry | OpenTelemetry |
| Platforms | Windows・Linux・macOS 固有の挙動 |

## 6. 該当が少ない週

- リリースが 0 件: 区分の節を置かず「この週は Claude Code のリリースなし」の 1 行だけにする
- 不具合修正だけの週（`Added` が 0 件、`Changed` も挙動の変更が無い）: `## 主要な変更` の下に「この週のリリースは bug fix が中心」と書き、2.2 の最後の条件に当たる修正があれば 1〜2 件だけ `### bug fix` の節に置く

## 7. 裏付けの記録

各週のファイルのフッタ（HTML コメント）に、取り上げた各項目の根拠の版を `evidence:` として 1 行ずつ残す（例: `evidence: 2.1.269 | claude plugin eval`）。レビューはこの対応をたどって行う。

## 8. 書き終えたときのセルフチェック

下書きを書き終えたら、レビューに回す前に次を確かめる。

- [ ] 各項目を置いた区分の節が、根拠の changelog の行の先頭語（4.）と一致している。`Fixed` の項目を bug fix の節に置いたものは、不具合の修正であることを本文で確かめた
- [ ] **各項目が changelog の変更区分のいずれに当たる内容かが、明確な記載になっている**（3.3。新しく加わったものか、既存の機能の手直しか、提供の拡大かが項目名から読み取れる）
- [ ] 機能領域が行頭の `[]` にあり、5. の語彙の語で、提供先ではなく変わった機能を指している
- [ ] 区分の見出しが `## 主要な変更` の下の h3 で、4. の表の順に並び、0 件の区分の見出しが無い。全項目がフラットに並んでいる（新モデルだけが例外）
- [ ] frontmatter が 作成日・対象週・対象リリース・出典 の順で、対象リリースの始点と終点に changelog へのリンクがある（0.）
- [ ] 文体が体言止めまたは常体で、句点の規則（3.1。体言止めの文には付けない）を守っている。複数の対象は箇条書きにした（3.2）
- [ ] リリースレベルに「版」を付けた（β版など）。ソフトウェアのバージョンを「版」と書いていない（「従来のバージョン」。3.5）
- [ ] 構成要素の名前が英語（skill / hook / plugin）、α・β がギリシャ文字
- [ ] 書いた事実（名前・数値・条件）を、根拠の版の changelog の行で確かめた
