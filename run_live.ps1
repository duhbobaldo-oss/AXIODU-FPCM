param(
    [ValidateSet('codex','gemini')] [string]$Provider = 'codex',
    [Parameter(Mandatory)] [ValidateSet('ar','en')] [string]$Language,
    [Parameter(Mandatory)] [string]$OutputRoot,
    [string]$SkillsRoot
)
$ErrorActionPreference = 'Stop'
if (!$SkillsRoot) {
    $SkillsRoot = if ($Provider -eq 'codex') { Join-Path $HOME '.agents/skills' } else { Join-Path $HOME '.gemini/skills' }
}
$skill = "axiodu-fpcm-$Language"
$skillFile = (Resolve-Path -LiteralPath (Join-Path $SkillsRoot "$skill/SKILL.md")).Path
$engine = (Resolve-Path -LiteralPath (Join-Path $SkillsRoot 'axiodu-fpcm-core/engine.py')).Path
New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null
$run = Join-Path (Resolve-Path -LiteralPath $OutputRoot).Path "$Provider-$Language-$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory -Path $run | Out-Null
foreach ($file in @('context.txt','knowledge-source.txt','deep-source.txt')) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot "synthetic/$file") -Destination $run
}
Push-Location -LiteralPath $run
try {
    $prompt = 'Invoke $' + $skill + " once. Installed instruction file: $skillFile. Engine: $engine. Work on the synthetic project only and write files in the current directory. Read SKILL.md, context.txt and knowledge-source.txt with real shell calls. Write knowledge.json with knowledge_attempts sourced from the tool output. Run python -B with the installed engine and --classify-direct --json-out gate.json in its own shell call. Read gate.json in a separate call. Only then read deep-source.txt in its own shell call if D1 is eligible. Write analysis.json, use --gate gate.json --lang $Language --json-out result.json --report report.md in its own shell call, and retain research-log.jsonl. Use simple shell read commands such as Get-Content -LiteralPath. Use problem IDs D1 and S1 and follow the evidence. No external research."
    if ($Provider -eq 'codex') {
        $prompt | codex exec --ephemeral --ignore-user-config --skip-git-repo-check --sandbox workspace-write --json - | Out-File -Encoding utf8 trace.jsonl
    } else {
        gemini --approval-mode default --output-format stream-json -p $prompt | Out-File -Encoding utf8 trace.jsonl
    }
    if ($LASTEXITCODE -ne 0) { throw "Agent failed with exit code $LASTEXITCODE" }
    python -B (Join-Path $PSScriptRoot 'verify_live_run.py') $run --lang $Language --skill-file $skillFile
    if ($LASTEXITCODE -ne 0) { throw 'Live verification failed' }
} finally {
    Pop-Location
    Write-Output $run
}
