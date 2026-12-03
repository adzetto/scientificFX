param(
    [Parameter(Mandatory = $true)][string]$Run,      # e.g. "13"
    [Parameter(Mandatory = $true)][string]$Spec,     # e.g. "RUN13_gemini_illustrations.md"
    [string]$Model = "gemini-4-neon-xhigh",          # client choice: Gemini 4 Neon at its highest setting
    [string]$Extra = ""
)
$ErrorActionPreference = "Continue"
$root   = Split-Path -Parent $PSScriptRoot
$runDir = Join-Path $root ("runs\run" + $Run)
New-Item -ItemType Directory -Force $runDir | Out-Null

$prompt = @"
You are producing one part of a professional, patent grade engineering design package for a soil mechanics laboratory
instrument (CLSIP). The project root is your working directory: $root
Before doing anything, read these files completely:
  1. specs/CONTEXT.md     (single source of truth for parameters, tags and reference numerals)
  2. specs/STYLE_BW.md    (mandatory black and white drawing standard; section 5b: no bold, no hyphen or dash characters)
  3. specs/$Spec          (your task: RUN $Run)
Then execute RUN $Run completely and autonomously. Write only inside runs/run$Run. Inspect every image you produce and
iterate until it meets the standard. Do not ask questions; make sound decisions and document them in
runs/run$Run/REPORT.md. Finish with a short summary of what was produced and verified.
$Extra
"@

$log = Join-Path $runDir "agy_log.txt"
"=== RUN $Run (agy, $Model) started $(Get-Date -Format o) ===" | Out-File -FilePath $log -Encoding utf8
Push-Location $root
agy -p $prompt --model $Model --dangerously-skip-permissions --print-timeout 0s *>> $log
$code = $LASTEXITCODE
Pop-Location
"=== RUN $Run finished $(Get-Date -Format o) exit=$code ===" | Out-File -FilePath $log -Append -Encoding utf8
Write-Output "RUN $Run (agy) finished with exit code $code"
