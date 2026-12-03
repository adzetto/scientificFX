# Launch one Codex CLI worker run (non-interactive) for the orchestrator skill.
# Usage (from any shell):
#   powershell -File launch_codex.ps1 -Root "C:\path\to\project" -Run "14" -Spec "RUN14_topic.md" `
#              -Extra "RAM is limited: close figures after saving."
# Conventions: project has specs\CONTEXT.md, specs\STYLE.md (or STYLE_BW.md), specs\<Spec>, and runs\runNN\ is created.
param(
    [Parameter(Mandatory = $true)][string]$Root,     # project root
    [Parameter(Mandatory = $true)][string]$Run,      # "01", "14", ...
    [Parameter(Mandatory = $true)][string]$Spec,     # spec file name inside specs\
    [string]$Style = "STYLE_BW.md",                  # style file inside specs\
    [string]$Project = "a professional, publication grade engineering design package",
    [string]$Model = "gpt-6.2-sol",
    [string]$Effort = "ultra",                       # low, medium, high, xhigh, max, ultra (max + task delegation)
    [string]$Extra = "",
    [string]$CodexHome = ""                          # separate CODEX_HOME (own account) for this run
)
$ErrorActionPreference = "Continue"
$runDir = Join-Path $Root ("runs\run" + $Run)
New-Item -ItemType Directory -Force $runDir | Out-Null

$prompt = @"
You are producing one part of $Project. Project root: $Root
Before doing anything, read these files completely:
  1. $Root\specs\CONTEXT.md   (single source of truth for all parameters, names, tags and reference numerals)
  2. $Root\specs\$Style       (mandatory drawing and text standard)
  3. $Root\specs\$Spec        (your task: RUN $Run)
Then execute RUN $Run completely and autonomously: write the scripts, produce every figure, run every verification
with the named analysis software, OPEN AND INSPECT every PNG you produce and iterate until it fully meets the standard
(no colour unless allowed, no overlaps, readable at print size), and write REPORT.md and results.json in $runDir.
Do not ask questions; make sound engineering decisions and document them in REPORT.md. Every claim must be backed by a
computation or a cited reference. Work only inside $runDir unless the spec explicitly grants an exception. Finish by
printing a short summary of what was produced and what was verified.
$Extra
"@

$log  = Join-Path $runDir "codex_log.txt"
$last = Join-Path $runDir "codex_last_message.md"
"=== RUN $Run started $(Get-Date -Format o) model=$Model effort=$Effort ===" | Out-File -FilePath $log -Encoding utf8
if ($CodexHome) { $env:CODEX_HOME = $CodexHome }
# --ignore-user-config keeps MCP servers and heavy user settings out of the worker (less RAM, fewer surprises)
codex exec --ignore-user-config --dangerously-bypass-approvals-and-sandbox -m $Model -c model_reasoning_effort="$Effort" --skip-git-repo-check -C $runDir -o $last $prompt *>> $log
"=== RUN $Run finished $(Get-Date -Format o) exit=$LASTEXITCODE ===" | Out-File -FilePath $log -Append -Encoding utf8
$limit = Select-String -Path $log -Pattern "usage limit" -SimpleMatch | Select-Object -Last 1
Write-Output "RUN $Run finished with exit code $LASTEXITCODE; last usage-limit line: $($limit.Line)"
