# Launch one Antigravity CLI (agy, Gemini) worker run in print mode for the orchestrator skill.
# Usage: powershell -File launch_agy.ps1 -Root "C:\proj" -Run "15" -Spec "RUN15_topic.md" -Extra "..."
# agy must be logged in once interactively in a normal terminal (type `agy`, finish the Google login, Ctrl+C).
param(
    [Parameter(Mandatory = $true)][string]$Root,
    [Parameter(Mandatory = $true)][string]$Run,
    [Parameter(Mandatory = $true)][string]$Spec,
    [string]$Style = "STYLE_BW.md",
    [string]$Project = "a professional, publication grade engineering design package",
    [string]$Model = "gemini-4-neon-xhigh",          # the id carries the effort: neon-xhigh, carbon-high (Carbon has no
                                                     # xhigh or max), hydrogen-xhigh; see `agy models`. Do not add
                                                     # --effort to an id that already names a level: agy refuses it.
    [string]$Extra = ""
)
$ErrorActionPreference = "Continue"
$runDir = Join-Path $Root ("runs\run" + $Run)
New-Item -ItemType Directory -Force $runDir | Out-Null

$prompt = @"
You are producing one part of $Project. The project root is your working directory: $Root
Before doing anything, read these files completely:
  1. specs/CONTEXT.md   (single source of truth for parameters, names, tags and reference numerals)
  2. specs/$Style       (mandatory drawing and text standard)
  3. specs/$Spec        (your task: RUN $Run)
Then execute RUN $Run completely and autonomously. Write only inside runs/run$Run unless the spec grants an exception.
Inspect every image you produce and iterate until it meets the standard. Do not ask questions; make sound decisions and
document them in runs/run$Run/REPORT.md. Finish with a short summary of what was produced and verified.
$Extra
"@

$log = Join-Path $runDir "agy_log.txt"
"=== RUN $Run (agy, $Model) started $(Get-Date -Format o) ===" | Out-File -FilePath $log -Encoding utf8
Push-Location $Root
agy -p $prompt --model $Model --dangerously-skip-permissions --print-timeout 0s *>> $log
$code = $LASTEXITCODE
Pop-Location
"=== RUN $Run finished $(Get-Date -Format o) exit=$code ===" | Out-File -FilePath $log -Append -Encoding utf8
# exit 3 + "RESOURCE_EXHAUSTED (code 429)" in the log = quota; "authentication timed out" = log in again interactively
Write-Output "RUN $Run (agy) finished with exit code $code"
