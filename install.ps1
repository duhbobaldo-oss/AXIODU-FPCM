param([string]$SkillsRoot = (Join-Path $HOME '.codex/skills'))
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force -Path $SkillsRoot | Out-Null
foreach ($name in @('axiodu-fpcm-core','axiodu-fpcm-ar','axiodu-fpcm-en')) {
    $source = Join-Path $PSScriptRoot $(if ($name -eq 'axiodu-fpcm-core') { 'core' } else { $name })
    $target = Join-Path $SkillsRoot $name
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    $files = if ($name -eq 'axiodu-fpcm-core') { @('engine.py','report.py','schema.json','MODEL.md') } else { @('SKILL.md') }
    foreach ($file in $files) {
        Copy-Item -LiteralPath (Join-Path $source $file) -Destination (Join-Path $target $file)
    }
}
