param(
    [ValidateSet('codex','gemini')] [string]$Agent = 'codex',
    [string]$SkillsRoot
)
$ErrorActionPreference = 'Stop'
$Arguments = @('install', '--agent', $Agent)
if ($SkillsRoot) { $Arguments += @('--skills-root', $SkillsRoot) }
& python -B (Join-Path $PSScriptRoot 'manage_install.py') @Arguments
exit $LASTEXITCODE
