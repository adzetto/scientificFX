param(
    [Parameter(Mandatory = $true)][string]$Run,      # e.g. "01"
    [Parameter(Mandatory = $true)][string]$Spec,     # e.g. "RUN01_existing_method.md"
    [string]$Extra = ""                              # optional extra instruction appended to the prompt
)
$ErrorActionPreference = "Continue"
$root   = Split-Path -Parent $PSScriptRoot
$runDir = Join-Path $root ("runs\run" + $Run)
New-Item -ItemType Directory -Force $runDir | Out-Null

$prompt = @"
You are producing one part of a professional, patent-grade engineering design package for a soil-mechanics laboratory
instrument (CL-SIP). Project root: $root
Before doing anything, read these files completely:
  1. $root\specs\CONTEXT.md        (single source of truth for all parameters, tags and reference numerals)
  2. $root\specs\STYLE_BW.md       (mandatory black-and-white academic drawing standard)
  3. $root\specs\$Spec            (your task: RUN $Run)
Then execute RUN $Run completely and autonomously: write the scripts, produce every figure, run every verification
with the named analysis software, OPEN AND INSPECT every PNG you produce and iterate until it fully meets the
black-and-white standard (no colour, no overlaps, readable at print size), and write REPORT.md and results.json in
$runDir. Do not ask questions; make sound engineering decisions and document them in REPORT.md. Be rigorous: every
claim must be backed by a computation or a cited reference listed in CONTEXT.md. Work only inside $runDir unless the
spec explicitly grants an exception. Finish by printing a short summary of what was produced and what was verified.
$Extra
"@

$log  = Join-Path $runDir "codex_log.txt"
$last = Join-Path $runDir "codex_last_message.md"
"=== RUN $Run started $(Get-Date -Format o) ===" | Out-File -FilePath $log -Encoding utf8
codex exec --ignore-user-config --dangerously-bypass-approvals-and-sandbox -m gpt-6.2-sol -c model_reasoning_effort="ultra" --skip-git-repo-check -C $runDir -o $last $prompt *>> $log
"=== RUN $Run finished $(Get-Date -Format o) exit=$LASTEXITCODE ===" | Out-File -FilePath $log -Append -Encoding utf8
Write-Output "RUN $Run finished with exit code $LASTEXITCODE"
