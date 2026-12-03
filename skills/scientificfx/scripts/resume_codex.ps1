# Resume an interrupted Codex worker session (usage limit, user stop, crash) with a follow-up prompt file.
# Usage: powershell -File resume_codex.ps1 -Root "C:\proj" -Run "09" -PromptFile "C:\proj\specs\resume_prompts\run09_resume.md"
param(
    [Parameter(Mandatory = $true)][string]$Root,
    [Parameter(Mandatory = $true)][string]$Run,
    [Parameter(Mandatory = $true)][string]$PromptFile,
    [string]$Model = "gpt-6.2-sol",
    [string]$Effort = "ultra"
)
$ErrorActionPreference = "Continue"
$runDir = Join-Path $Root ("runs\run" + $Run)
$log    = Join-Path $runDir "codex_log.txt"
$last   = Join-Path $runDir "codex_last_message.md"
# the first "session id: <uuid>" line that codex exec printed into the log identifies the session to resume
$sid    = (Select-String -Path $log -Pattern "session id: (\S+)" | Select-Object -First 1).Matches.Groups[1].Value
$prompt = Get-Content -Raw -Path $PromptFile
"=== RUN $Run resumed (session $sid) $(Get-Date -Format o) ===" | Out-File -FilePath $log -Append -Encoding utf8
Push-Location $runDir
codex exec resume --ignore-user-config --dangerously-bypass-approvals-and-sandbox -m $Model -c model_reasoning_effort="$Effort" --skip-git-repo-check -o $last $sid $prompt *>> $log
$code = $LASTEXITCODE
Pop-Location
"=== RUN $Run resume finished $(Get-Date -Format o) exit=$code ===" | Out-File -FilePath $log -Append -Encoding utf8
$limit = Select-String -Path $log -Pattern "usage limit" -SimpleMatch | Select-Object -Last 1
Write-Output "RUN $Run resume finished with exit code $code; last usage-limit line: $($limit.Line)"
