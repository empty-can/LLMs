<#
.SYNOPSIS
  Claude Code 週次サマリ（weekly.md）の無人生成 bot。日次 bot（run-doc-summary.ps1）とは独立に動く。

.DESCRIPTION
  Windows タスクスケジューラから毎週月曜 06:00 に起動される想定。
  専用 bot ブランチ bot/doc-summary 上で、締め済みの直近週（JST 日曜 15:00 〜 土曜 15:00 の取り込み分）
  について、ヘッドレス claude（/update-weekly-doc-summary --automated）で weekly.md を作り、
  commit して bot ブランチ限定で push する。前の週の weekly.md は Skill 側（render_weekly.py）が
  archives/weekly/ へ退避する。

  日次 bot と分離する理由: 実行頻度（週次）・入力（changelog のみ）・失敗時の影響範囲が異なり、
  安定運用を確かめてからフロー再設計（日次バッチの 3 ジョブ分割）に組み込む方針のため。
  共有するのはセキュリティ上慎重な push と git ラッパ（doc-summary-common.ps1）だけにする。

.PARAMETER WeekStart
  対象週の日曜（YYYY-MM-DD）。省略時は締め済みの直近週。

.PARAMETER Force
  対象週の weekly.md が既にあっても作り直す（既定は「作成済みならスキップ」）。

.PARAMETER DryRun
  push のみ抑止する（生成・ローカル commit は行う）。

.PARAMETER RestoreBranch
  終了時に開始前のブランチへ戻す（手動テスト時の利便）。

.PARAMETER IgnoreBusyWindow
  日次 bot の時間帯ガード（14:30〜17:30）を無視する。その日の日次 bot が終わっていることを
  人が確かめたうえでの手動実行専用（スケジュール実行では付けない）。

.NOTES
  - 取り込み（日次 bot の 15:00）とは時刻が離れているが、StartWhenAvailable で遅れて起動した場合に
    重なりうるため、起動直後に作業ツリーが汚れていれば最大 20 分待つ（ja 追従 bot と同じ）。
  - 生成に失敗したら weekly.md と archives/weekly/ を HEAD に戻し、push しない。
#>
[CmdletBinding()]
param(
    [ValidatePattern('^\d{4}-\d{2}-\d{2}$')]
    [string]$WeekStart,
    [switch]$Force,
    [switch]$DryRun,
    [switch]$RestoreBranch,
    [switch]$IgnoreBusyWindow
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

. (Join-Path $PSScriptRoot "doc-summary-common.ps1")

# --- 定数（本 bot 固有）-----------------------------------------------------
$REPO_ROOT    = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$LOG_DIR      = Join-Path $REPO_ROOT "work\weekly-summary-bot"
$WORK_DIR     = "work/weekly-summary-bot"
$SUMMARY_DIR  = "official-doc-update-summary/claude-code-docs"
$WEEKLY       = "$SUMMARY_DIR/weekly.md"
$WEEKLY_ARCH  = "$SUMMARY_DIR/archives/weekly"
$WINDOW_PY    = ".claude/skills/update-weekly-doc-summary/scripts/weekly_window.py"
$GEN_MODEL    = "opus"
# Skill が使うツール（単純コマンドのみ許可。SKILL.md の手順は単純コマンドで書いてある）
$ALLOWED_TOOLS = "Read Write Edit Grep Bash(python:*) Bash(python3:*) Task Agent(weekly-summary-reviewer)"
# 日次 bot（15:00 起動・所要は日により 1 時間超）が動く時間帯。日次 bot と ja 追従 bot
# （CC-DocJaFollowBot、2026-11-30 時点で日曜 20:00）は official-doc-update-summary を丸ごと
# add / checkout / clean するので、生成中に重なると
# 未レビューの weekly.md を取り込まれたり消されたりする。この時間帯に起動したら何もせず終える
# （見送った週は、次回の実行が weekly.md の次の週から順に作るので取りこぼさない）。
$BUSY_FROM = "14:30"
$BUSY_TO   = "17:30"
$MAX_WEEKS_PER_RUN = 4
$DIRTY_WAIT_MAX_MINUTES  = 20
$DIRTY_WAIT_POLL_SECONDS = 120

$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

New-Item -ItemType Directory -Force -Path $LOG_DIR | Out-Null
$LOG_FILE = Join-Path $LOG_DIR ("run-{0}.log" -f (Get-Date -Format "yyyyMMdd-HHmmss"))

function Resolve-PythonExe {
    foreach ($name in @("python", "python3", "py")) {
        $c = Get-Command $name -ErrorAction SilentlyContinue
        if ($c) { return $c.Source }
    }
    throw "python が見つからない（python / python3 / py いずれも PATH に無い）"
}

# 指定パス配下を HEAD の状態へ戻す（index ごと戻し、未追跡の途中生成物も消す）
function Reset-WeeklyPath {
    param([string[]]$PathSpecs)
    foreach ($p in $PathSpecs) {
        foreach ($d in @(& git clean -nd -- $p 2>$null)) { Write-Log "  $d" "WARN" }
        & git reset -q -- $p 2>$null | Out-Null
        & git checkout HEAD -- $p 2>$null | Out-Null
        & git clean -fdq -- $p 2>$null | Out-Null
    }
}

# weekly.md のフッタから week_start を読む（無ければ $null）
function Get-WeeklyStart {
    if (-not (Test-Path $WEEKLY)) { return $null }
    $m = Select-String -Path $WEEKLY -Pattern '^week_start:\s*(\d{4}-\d{2}-\d{2})\s*$' | Select-Object -First 1
    if ($m) { return $m.Matches[0].Groups[1].Value } else { return $null }
}

# weekly_window.py を実行して範囲の JSON を返す（--summary-dir で前週の covered_versions を自動で除く）
function Get-Window {
    param([string[]]$WinArgs)
    $py = Resolve-PythonExe
    New-Item -ItemType Directory -Force -Path $WORK_DIR | Out-Null
    $probe = Join-Path $WORK_DIR "probe-window.json"
    Remove-Item $probe -ErrorAction SilentlyContinue
    $prevEAP = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    try { $out = & $py $WINDOW_PY @WinArgs --summary-dir $SUMMARY_DIR --json $probe 2>&1; $code = $LASTEXITCODE }
    finally { $ErrorActionPreference = $prevEAP }
    if ($code -ne 0 -or -not (Test-Path $probe)) { throw "weekly_window.py が失敗 (exit $code): $(@($out | ForEach-Object { $_.ToString() }) -join "`n")" }
    return (Get-Content $probe -Raw -Encoding utf8 | ConvertFrom-Json)
}

# --- メイン -----------------------------------------------------------------
Set-Location $REPO_ROOT
Write-Log "=== run-weekly-summary 開始 (WeekStart=$WeekStart Force=$Force DryRun=$DryRun) ==="

$startBranch = (& git rev-parse --abbrev-ref HEAD).Trim()
$hadFailure  = $false
$committed   = $false
$skipped     = $false

try {
    # 0. 他の bot の時間帯なら起動しない（-WeekStart 指定の手動実行でも同じ）
    $now = (Get-Date).ToString('HH:mm')
    if ($now -ge $BUSY_FROM -and $now -lt $BUSY_TO -and -not $IgnoreBusyWindow) {
        Write-Log "日次 bot の時間帯（$BUSY_FROM 〜 $BUSY_TO）のため起動しない。次回の実行で未作成の週から作る" "WARN"
        $skipped = $true
        return
    }

    # 1. 作業ツリー（tracked）がクリーンになるのを待つ
    $deadline = (Get-Date).AddMinutes($DIRTY_WAIT_MAX_MINUTES)
    $dirty = & git status --porcelain --untracked-files=no
    while ($dirty -and (Get-Date) -lt $deadline) {
        Write-Log "作業ツリーに未コミットの変更を検出（他の bot が実行中の可能性）。${DIRTY_WAIT_POLL_SECONDS}秒後に再チェック" "WARN"
        Start-Sleep -Seconds $DIRTY_WAIT_POLL_SECONDS
        $dirty = & git status --porcelain --untracked-files=no
    }
    if ($dirty) { throw "作業ツリーに未コミットの変更があります（${DIRTY_WAIT_MAX_MINUTES}分待機後もクリーンにならず）:`n$dirty" }

    # 2. bot ブランチ準備（ja 追従 bot と同じ: 有れば BASE を取り込み、無ければ BASE から作る）
    & git rev-parse --verify --quiet "refs/heads/$BOT_BRANCH" 2>$null | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Invoke-Git checkout $BOT_BRANCH | Out-Null
        try { Invoke-Git merge --no-edit $BASE_BRANCH | Out-Null }
        catch { & git merge --abort 2>$null | Out-Null; throw "bot ブランチへの $BASE_BRANCH 取り込みに失敗（merge --abort 実施済み）: $($_.Exception.Message)" }
    } else {
        Invoke-Git checkout -b $BOT_BRANCH $BASE_BRANCH | Out-Null
    }

    # 3. 対象週を決める（Skill と同じスクリプトで計算する）
    #    -WeekStart が無ければ、weekly.md の次の週から締め済みの直近週までを順に作る
    #    （PC が止まっていた週や、時間帯ガードで見送った週を取りこぼさないため）
    $latest = Get-Window @("--latest")
    $current = Get-WeeklyStart
    $targets = @()
    if ($WeekStart) {
        $targets = @($WeekStart)
    } elseif (-not $current) {
        $targets = @($latest.week_start)
    } else {
        $d = ([datetime]::ParseExact($current, 'yyyy-MM-dd', $null)).AddDays(7)
        $last = [datetime]::ParseExact($latest.week_start, 'yyyy-MM-dd', $null)
        while ($d -le $last) { $targets += $d.ToString('yyyy-MM-dd'); $d = $d.AddDays(7) }
        if ($targets.Count -eq 0 -and $Force) { $targets = @($current) }
    }
    if ($targets.Count -gt $MAX_WEEKS_PER_RUN) {
        Write-Log ("未作成の週が {0} 週ある。古い順に {1} 週だけ作る（残りは次回）" -f $targets.Count, $MAX_WEEKS_PER_RUN) "WARN"
        $targets = $targets[0..($MAX_WEEKS_PER_RUN - 1)]
    }

    # 公式 What's new の再開検知（日次の取り込みが en/whats-new.md を取得している）。
    # 再開していたら、独自作成の週を公式の翻訳に差し替えるか人が判断するので、ログに残すだけにする。
    $wn = "official-llms-txts/code.claude.com/docs/en/whats-new.md"
    if (Test-Path $wn) {
        $weeks = @(Select-String -Path $wn -Pattern '^\*\*Week (\d+)\*\*\s*$' | ForEach-Object { [int]$_.Matches[0].Groups[1].Value })
        if ($weeks.Count -gt 0 -and ($weeks | Measure-Object -Maximum).Maximum -gt 37) {
            Write-Log ("公式 What's new が再開している（最新 Week {0}）。独自作成の週の扱いを人が判断すること" -f ($weeks | Measure-Object -Maximum).Maximum) "WARN"
        }
    }

    if ($targets.Count -eq 0) {
        Write-Log "weekly.md は既に直近週（$current）を指している。スキップ（作り直すなら -Force）"
        $skipped = $true
    }

    foreach ($target in $targets) {
        $win = Get-Window @("--week-start", $target)
        Write-Log ("対象週: Week {0} ({1} 〜 {2}) 版 {3} 件 base={4} head={5}" -f $win.week, $win.week_start, $win.week_end, @($win.versions).Count, $win.base_commit.Substring(0,7), $win.head_commit.Substring(0,7))

        # 4. 前回の作業ファイルを消す（残っていると前週の draft を読んでしまう）
        foreach ($f in @("window.json", "draft.md", "draft.json", "extract.md", "candidates.md", "review-verdict.txt")) {
            Remove-Item (Join-Path $WORK_DIR $f) -ErrorAction SilentlyContinue
        }

        # 5. ヘッドレス生成（Skill はレビュー PASS の後にだけ整形し、review-verdict.txt を書く）
        $raw = & claude -p "/update-weekly-doc-summary --week-start $target --automated" `
            --model $GEN_MODEL `
            --permission-mode acceptEdits `
            --allowedTools $ALLOWED_TOOLS `
            --output-format json 2>&1
        $cliExit = $LASTEXITCODE
        $isError = $true
        $jsonLine = @($raw | ForEach-Object { $_.ToString() } | Where-Object { $_ -match '"type":"result"' }) | Select-Object -Last 1
        if ($jsonLine) { try { $isError = [bool]($jsonLine | ConvertFrom-Json).is_error } catch { $isError = $true } }

        # 6. 生成物の検証: レビュー PASS の記録があり、対象週のファイルが書かれていること
        $verdictFile = Join-Path $WORK_DIR "review-verdict.txt"
        $passed = (Test-Path $verdictFile) -and ((Get-Content $verdictFile -TotalCount 1 -Encoding utf8) -match '^VERDICT:\s*PASS')
        $written = if ($target -lt $current) {
            Test-Path (Join-Path $WEEKLY_ARCH ("Week{0:D2}-{1}.md" -f [int]$win.week, $target))
        } else { (Get-WeeklyStart) -eq $target }
        if ($cliExit -ne 0 -or $isError -or -not $passed -or -not $written) {
            Write-Log "生成失敗 (exit=$cliExit is_error=$isError reviewPASS=$passed written=$written 対象=$target)。生成物を破棄し push 抑止" "ERROR"
            Write-Log (@($raw | ForEach-Object { $_.ToString() }) -join "`n") "ERROR"
            Reset-WeeklyPath @($WEEKLY, $WEEKLY_ARCH)
            throw "週次サマリの生成に失敗（Week $($win.week)）"
        }
        Write-Log "生成成功 (レビュー PASS)"

        # 7. commit（weekly.md と archives/weekly/ だけ）
        Invoke-Git add -- $WEEKLY $WEEKLY_ARCH | Out-Null
        & git diff --cached --quiet | Out-Null
        if ($LASTEXITCODE -ne 0) {
            $msg = "feat(official-docs): Claude Code 週次サマリ自動生成 Week {0} (bot)" -f $win.week
            Invoke-Git commit -m $msg | Out-Null
            $committed = $true
            Write-Log "commit: $msg"
        } else {
            Write-Log "生成物の差分なし"
        }
        $current = Get-WeeklyStart
    }

    # 8. push（commit した場合のみ・bot ブランチ限定）
    if (-not $committed) {
        Write-Log "commit なしのため push 不要"
    } elseif ($DryRun) {
        Write-Log "DryRun: push を抑止"
    } else {
        $cur = (& git rev-parse --abbrev-ref HEAD).Trim()
        if ($cur -ne $BOT_BRANCH) { throw "想定外ブランチ '$cur' での push を中止（期待: $BOT_BRANCH）" }
        Invoke-BotPush $BOT_BRANCH | Out-Null
        Write-Log "push 完了: origin $BOT_BRANCH"
    }
}
catch {
    Write-Log $_.Exception.Message "ERROR"
    $hadFailure = $true
}
finally {
    if ($RestoreBranch -and $startBranch) {
        try { Invoke-Git checkout $startBranch | Out-Null } catch { Write-Log "ブランチ復帰失敗: $($_.Exception.Message)" "WARN" }
    }
    $status = if ($hadFailure) { "FAILURE" } else { "SUCCESS" }
    Write-Log "=== run-weekly-summary 終了: $status (committed=$committed skipped=$skipped) ==="
}

if ($hadFailure) { exit 1 } else { exit 0 }
