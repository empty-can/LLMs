<#
.SYNOPSIS
  run-weekly-summary.ps1 を Windows タスクスケジューラに週次登録するヘルパー。

.DESCRIPTION
  毎週 -DayOfWeek の -At に `run-weekly-summary.ps1` を実行するタスクを、現在の Windows ユーザーとして登録する。
  既定は月曜 06:00（前の週 = 日曜 15:00 〜 土曜 15:00 の取り込み分を対象にする）。

  ログオン種別は既定で「対話（ユーザーがログオン中のみ実行）」。push 認証の DPAPI トークンを
  確実に復号するため（register-doc-summary-task.ps1 と同じ理由）。06:00 にログオンしていなかった
  場合に備えて StartWhenAvailable を付け、次にタスクを実行できる時点で起動させる。

  前提:
    1. bot push のトークン（環境変数 GITHUB_PERSONAL_ACCESS_TOKEN か DPAPI ファイル）が用意済み
    2. run-weekly-summary.ps1 -DryRun が単体で一周成功していること

.PARAMETER At
  起動時刻 "HH:mm"（24h）。既定 "06:00"。

.PARAMETER DayOfWeek
  起動曜日。既定 Monday。

.PARAMETER TaskName
  登録タスク名。既定 "CC-WeeklySummaryBot"。

.PARAMETER WhatIfOnly
  実登録せず、登録内容を表示するだけにする。

.EXAMPLE
  pwsh -NoProfile -File .claude\scripts\register-weekly-summary-task.ps1 -WhatIfOnly
  pwsh -NoProfile -File .claude\scripts\register-weekly-summary-task.ps1
#>
[CmdletBinding()]
param(
    [ValidatePattern('^\d{2}:\d{2}$')]
    [string]$At = "06:00",
    [System.DayOfWeek]$DayOfWeek = [System.DayOfWeek]::Monday,
    [string]$TaskName = "CC-WeeklySummaryBot",
    [switch]$WhatIfOnly
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$REPO_ROOT = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$RUNNER    = Join-Path $REPO_ROOT ".claude\scripts\run-weekly-summary.ps1"
if (-not (Test-Path $RUNNER)) { throw "ランナーが見つからない: $RUNNER" }

$pwshExe = (Get-Command pwsh -ErrorAction SilentlyContinue).Source
if (-not $pwshExe) { $pwshExe = (Get-Command powershell -ErrorAction SilentlyContinue).Source }
if (-not $pwshExe) { throw "pwsh / powershell が PATH に見つからない" }

$argLine   = '-NoProfile -ExecutionPolicy Bypass -File "{0}"' -f $RUNNER
$action    = New-ScheduledTaskAction -Execute $pwshExe -Argument $argLine -WorkingDirectory $REPO_ROOT
$trigger   = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $DayOfWeek -At ([datetime]::ParseExact($At, 'HH:mm', $null))
$me        = "$env:USERDOMAIN\$env:USERNAME"
$principal = New-ScheduledTaskPrincipal -UserId $me -LogonType Interactive -RunLevel Limited
# 生成は 1 週分（目玉 1 件＋その他 3 件）で、レビューの反復を含めても日次より短い。上限は余裕を持たせる。
$settings  = New-ScheduledTaskSettingsSet -StartWhenAvailable -DontStopOnIdleEnd `
    -ExecutionTimeLimit (New-TimeSpan -Hours 2)

Write-Host "=== weekly-summary-bot タスク登録内容 ==="
Write-Host "TaskName    : $TaskName"
Write-Host "実行ユーザー: $me (Interactive)"
Write-Host "起動        : 毎週 $DayOfWeek $At（StartWhenAvailable）"
Write-Host "コマンド    : $pwshExe $argLine"
Write-Host "作業ディレクトリ: $REPO_ROOT"

if ($WhatIfOnly) {
    Write-Host "`n-WhatIfOnly 指定のため実登録はしない。"
    return
}

Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Principal $principal -Settings $settings -Force | Out-Null
Write-Host "`n登録完了。確認: Get-ScheduledTask -TaskName '$TaskName'"
Write-Host "手動テスト実行: Start-ScheduledTask -TaskName '$TaskName'"
Write-Host "削除: Unregister-ScheduledTask -TaskName '$TaskName' -Confirm:`$false"
