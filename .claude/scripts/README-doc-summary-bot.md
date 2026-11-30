# 公式ドキュメント更新サマリ 自動生成パイプライン（doc-summary-bot）

`update-official-doc-summary` Skill を**無人（ヘッドレス）で日次実行**するための運用一式。
Skill 単体の仕様は `.claude/skills/update-official-doc-summary/README.md` を参照。本書はその
一段上の「自動化レイヤ」（ラッパー・スケジューラ・push 認証・多層レビュー・異常系通知）を扱う。

## 全体フロー

```
タスクスケジューラ（毎日 N 時）
  └─ run-doc-summary.ps1 -Site all
       1. 前提チェック（tracked 未コミットなし）
       2. bot ブランチ bot/doc-summary を main から作成 / 取り込み
       3. dl_llms.sh で公式 llms.txt 取り込み → commit
       4. サイト毎に原文差分を判定
       5. 差分ありサイトを claude -p（Opus）で生成
            └─ SKILL Phase 3: doc-summary-reviewer（Sonnet）で第三者レビュー（無人時必須・最大3回）
       6. 生成サマリを commit
       7. bot ブランチ限定 push（inline credential helper + DPAPI トークン）
          ※ DryRun / 生成失敗 / レビュー打ち切り 時は push 抑止
                  │
                  ▼
  人手レビュー → anchor タグ到達性チェック → bot → main へマージ（= 品質ゲート）
```

> **⚠ `main` への合流は生の git コマンドではなく合流スクリプトで行う。**
>
> ```powershell
> pwsh -NoProfile -File .claude/scripts/merge-bot-to-main.ps1 -DryRun   # 検証のみ
> pwsh -NoProfile -File .claude/scripts/merge-bot-to-main.ps1           # fast-forward マージ実行
> ```
>
> 外部文書が出典として引用している commit（ローカルの `anchor/*` タグが指す）に加え、本リポジトリの生成サマリのフッタ `base_commit` / `head_commit` も過去の commit を指しているため、**履歴を書き換えると双方の参照が壊れる**。`anchor/*` タグはローカル限定で push しない運用なので、リモート履歴を書き換えない規律が唯一の保全策であり、スクリプトは `--ff-only` 固定でその規律を強制する（`main` が先行して fast-forward できない場合は中止し、人の判断に委ねる）。push は行わないので、完了後に表示されるコマンドを人が実行する。
>
> 検証項目の一覧と、タグ運用の詳細は `.claude/CLAUDE.md` の §タグ運用ルール。

**設計の要点**: Claude の実行領域を最大化しつつ、品質は「セルフレビュー（Phase 1/2）→ 第三者
Agent（Sonnet, Phase 3）→ 人間（main へのマージ）」の 3 層で担保する。生成は Opus、レビューは
Sonnet とモデルを分けて確証バイアスを抑える。`main` へは構造的に push しない（push 先を
ブランチ名で固縛し、push 直前に現在ブランチを assert）。

## 構成ファイル

| ファイル | 役割 |
|---|---|
| `.claude/scripts/run-doc-summary.ps1` | 中核ラッパー。dl→生成→commit→bot 限定 push を無人実行 |
| `.claude/scripts/register-doc-summary-task.ps1` | タスクスケジューラへの日次登録ヘルパー |
| `.claude/scripts/notify-bot-branch.sh` | SessionStart で「bot に未確定生成あり」を通知（異常系の後追い検出） |
| `.claude/scripts/merge-bot-to-main.ps1` | bot→main 合流。アンカー保全チェック 8 項目 ＋ `--ff-only` 固定。push はしない |
| `.claude/agents/doc-summary-reviewer.md` | Phase 3 の第三者レビューア（Sonnet, read-only） |
| `.claude/skills/update-official-doc-summary/` | 生成本体の Skill（Phase 3 ループ込み） |

## 初回セットアップ（作業指示者が一度だけ実施）

### 1. push 用 PAT の発行

GitHub の **fine-grained PAT** を推奨。最小権限・短期限で発行する:

- リポジトリ: `empty-can/LLMs` のみ
- 権限: **Contents: Read and write** のみ（push に必要な最小）
- 有効期限: 短め（例 90 日）。失効時は再発行して下記 2 を再実行

### 2. トークンを DPAPI 暗号化して保管

PowerShell で以下を実行（**対話入力**でトークンを貼り付ける。履歴・平文ファイルに残さない）:

```powershell
Read-Host "PAT を貼り付け" -AsSecureString |
  Export-Clixml "$env:USERPROFILE\.claude\doc-summary-bot-token.xml"
```

`Export-Clixml` は SecureString を **DPAPI（CurrentUser スコープ）で暗号化**して保存する。
復号は**同一 Windows ユーザー・同一マシン**でのみ可能（別ユーザー/別マシンでは復号不可）。
ラッパーは push の瞬間だけこのファイルを復号し、inline credential helper 経由で git に渡す
（URL・コマンド引数・ログにトークンを出さない）。

### 3. 単体 dry-run で一周検証（push しない）

```powershell
pwsh -NoProfile -File .claude\scripts\run-doc-summary.ps1 -Site all -DryRun -RestoreBranch
```

`-DryRun` は push のみ抑止し、dl・生成・commit はローカルで実施する。`-RestoreBranch` は終了時に
開始ブランチへ戻す。ログは `work/doc-summary-bot/run-<日時>.log`（gitignore）。
生成結果は bot ブランチにコミットされるので、内容を確認してから main へマージする。

### 4. タスクスケジューラへ登録

```powershell
# まず内容確認（実登録しない）
pwsh -NoProfile -File .claude\scripts\register-doc-summary-task.ps1 -At 15:00 -WhatIfOnly
# 問題なければ登録
pwsh -NoProfile -File .claude\scripts\register-doc-summary-task.ps1 -At 15:00
```

> **実行時刻は JST 15:00**（既存タスクの時刻変更は `schtasks /Change /TN CC-DocSummaryBot /ST 15:00`）。
> JST 15:00 は常に太平洋時間(PT)の前日夜（PDT 前日 23:00 / PST 前日 22:00）にあたり、米国の前営業日の
> 更新を完全にカバーしつつ PC 稼働帯に収まる。時差 16h のため JST 実行をいくら遅らせても PT 当日には
> 届かないので、「PT 前日断面を取得し、レポート日付も PT 基準（実行日 -1 日）で表記する」方針を採る。
> **日付ルールの詳細と移行境界（2026-06-08 実行分から適用）は SKILL.md「日付基準(PT -1日ルール)」が
> 唯一の正**。2026-06-07 までのサマリは旧ルール（JST 当日基準）で作成済み。

既定は **Interactive ログオン**（ユーザーがログオン中のみ実行）。これは DPAPI トークンが S4U
（パスワードなし）ログオンでは復号できない場合があるため。ログオフ中も走らせたい場合は
`-RunWhenLoggedOff` を付けるが、**その構成では DPAPI 復号可否を実走で必ず確認**すること。

## ラッパー run-doc-summary.ps1 のパラメータ

| パラメータ | 効果 |
|---|---|
| `-Site <all\|claude-code-docs\|mcp>` | 対象サイト。既定 `all` |
| `-DryRun` | push のみ抑止（dl・生成・commit は実施）。検証用 |
| `-SkipDownload` | dl_llms.sh をスキップ（取り込み済み状態で生成だけ試す） |
| `-RestoreBranch` | 終了時に開始ブランチへ戻す（手動テスト時の利便） |

終了コード: 正常 0 / 異常（生成失敗・push 抑止・例外）1。

## 異常系と通知

ラッパーは以下を**自律的に**処理する:

- **生成失敗**（claude 非ゼロ終了 or JSON `is_error`）: 当該サイトの生成途中物をロールバックし、
  以後 push を抑止（他サイト・dl コミットは保持）
- **レビュー打ち切り**（Phase 3 が 3 回 FAIL）: 無人時は SKILL が当該サイトの生成物を `git checkout` + `git clean` で HEAD 状態へ戻す。push 対象に差分が残らないため、`claude -p` の終了コード挙動に依存せず FAIL 生成物の push を確実に抑止する（残存指摘はログへ出力）
- **push 失敗**: 例外を捕捉してログ記録・終了コード 1

これらの異常時、生成コミットは **bot ブランチにローカル残存**する。次回セッション開始時に
`notify-bot-branch.sh`（共有 `settings.json` の SessionStart hook）が
「main へ未マージの bot コミットあり」を検出して通知するので、人手で内容を確認し、
マージするか破棄するか判断する。

```
⚠ doc-summary-bot に未確定の自動生成サマリがあります（main へ未マージ: N 件）。
```

## トラブルシュート

| 症状 | 対処 |
|---|---|
| `トークンファイル ... が無い` | 初回セットアップ 2 を実施 |
| `トークン復号に失敗` | 別ユーザー/別マシンで実行している。発行マシン・同一ユーザーで再セットアップ |
| push が 401 | PAT の失効・権限不足。fine-grained PAT の Contents:write と期限を確認し再セットアップ |
| `作業ツリーに未コミットの変更があります` | tracked の変更を commit / stash してから再実行 |
| スケジュール実行だけ push が失敗 | S4U での DPAPI 復号失敗の可能性。Interactive ログオン構成へ変更（既定）|
| 初版が `スキップ` される | 当該サイトの `latest-detail.md` 未作成。手動で `/update-official-doc-summary --site <slug> --from <commit>` を一度実行して初版を作る |

## 週次サマリ bot（weekly-summary-bot）

日次 bot とは**独立した**週次の bot。`update-weekly-doc-summary` Skill で `official-doc-update-summary/claude-code-docs/weekly.md` を作る。安定運用を確認できたら、日次バッチの再設計（3 ジョブ分割）に組み込む予定。

```
タスクスケジューラ（毎週月曜 06:00・CC-WeeklySummaryBot）
  └─ run-weekly-summary.ps1
       0. 14:30〜17:30（日次 bot の時間帯）なら何もせず終了（手動の -IgnoreBusyWindow で解除）
       1. 前提チェック（tracked 未コミットなし・最大 20 分待つ）
       2. bot ブランチ bot/doc-summary を準備（main を取り込み）
       3. weekly_window.py で対象週を決める（JST 日曜 15:00 〜 土曜 15:00 の取り込み分。
          base/head は履歴上の commit で決まり、HEAD には依存しない）
          ※ weekly.md の次の週から締め済みの直近週まで、古い順に最大 4 週を作る（見送り・停止の週も拾う）
          ※ 公式 What's new（en/whats-new.md）が Week 38 以降を載せていたら WARN を残す
       週ごとに:
       4. 前回の作業ファイル（draft.json 等）を消す
       5. claude -p（Opus）で /update-weekly-doc-summary --week-start <日曜> --automated
            └─ 下書き → 機械検査 → weekly-summary-reviewer（Sonnet）のレビュー（最大 3 回）→ PASS なら整形
       6. review-verdict.txt が PASS で、対象週のファイルが書かれているか検証。
          失敗なら weekly.md と archives/weekly/ を HEAD に戻して中止
       7. weekly.md と archives/weekly/ だけを commit
       8. bot ブランチ限定 push（日次 bot と同じ Invoke-BotPush）
```

| ファイル | 役割 |
|---|---|
| `.claude/scripts/run-weekly-summary.ps1` | ラッパー（`-WeekStart` `-Force` `-DryRun` `-RestoreBranch`） |
| `.claude/scripts/register-weekly-summary-task.ps1` | 週次登録ヘルパー（既定 月曜 06:00・`-WhatIfOnly` で内容確認） |
| `.claude/skills/update-weekly-doc-summary/` | 生成本体。要約ルールは `references/weekly-rules.md`、体裁は `scripts/render_weekly.py` が決める |
| `.claude/agents/weekly-summary-reviewer.md` | 第三者レビューア（Sonnet, read-only） |

登録と検証:

```powershell
pwsh -NoProfile -File .claude/scripts/run-weekly-summary.ps1 -DryRun -RestoreBranch   # 一周検証（push しない）
pwsh -NoProfile -File .claude/scripts/register-weekly-summary-task.ps1 -WhatIfOnly    # 登録内容の確認
pwsh -NoProfile -File .claude/scripts/register-weekly-summary-task.ps1                # 登録
```

ログは `work/weekly-summary-bot/run-*.log`（Git 管理外）。

## 関連

- Skill 仕様: `.claude/skills/update-official-doc-summary/README.md`
- 週次サマリの Skill: `.claude/skills/update-weekly-doc-summary/SKILL.md`
- 第三者レビューア: `.claude/agents/doc-summary-reviewer.md`
- ブランチ運用ルール: `.claude/CLAUDE.md`（`main`（公開）＋ `bot/doc-summary`（bot push 先）、bot → 人手レビュー → main マージ）
- タグ運用ルール: `.claude/CLAUDE.md` §タグ運用ルール（`anchor/*` = 外部文書が引用している断面の保全。**リモートへ push 厳禁・ローカル限定**、移動と履歴書き換えは禁止、削除は「引用元文書のアンカー更新と対で行う場合」のみ可）
