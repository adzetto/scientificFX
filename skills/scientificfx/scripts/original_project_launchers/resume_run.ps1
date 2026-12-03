param(
    [Parameter(Mandatory = $true)][string]$Run,        # e.g. "08"
    [Parameter(Mandatory = $true)][string]$PromptFile  # file with the follow-up instruction
)
$ErrorActionPreference = "Continue"
$root   = Split-Path -Parent $PSScriptRoot
$runDir = Join-Path $root ("runs\run" + $Run)
$log    = Join-Path $runDir "codex_log.txt"
$last   = Join-Path $runDir "codex_last_message.md"
$sid    = (Select-String -Path $log -Pattern "session id: (\S+)" | Select-Object -First 1).Matches.Groups[1].Value
$prompt = Get-Content -Raw -Path $PromptFile
"=== RUN $Run resumed (session $sid) $(Get-Date -Format o) ===" | Out-File -FilePath $log -Append -Encoding utf8
Push-Location $runDir
codex exec resume --ignore-user-config --dangerously-bypass-approvals-and-sandbox -m gpt-6.2-sol -c model_reasoning_effort="ultra" --skip-git-repo-check -o $last $sid $prompt *>> $log
$code = $LASTEXITCODE
Pop-Location
"=== RUN $Run resume finished $(Get-Date -Format o) exit=$code ===" | Out-File -FilePath $log -Append -Encoding utf8
$limit = Select-String -Path $log -Pattern "usage limit" -SimpleMatch | Select-Object -Last 1
Write-Output "RUN $Run resume finished with exit code $code; last usage-limit line: $($limit.Line)"
