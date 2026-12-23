param([Parameter(Mandatory=$true)][string]$Work)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Work = [IO.Path]::GetFullPath($Work)
if ($Work -eq $Root -or $Work.StartsWith($Root + '\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Use a separate work directory' }
foreach ($Part in 'sources','lab','backup','records','media','models') {
    New-Item -ItemType Directory -Force -Path (Join-Path $Work $Part) | Out-Null
}
foreach ($Check in 'check_environment','check_dependencies','project_status') {
    & python -B (Join-Path $PSScriptRoot ($Check + '.py'))
    if ($LASTEXITCODE) { throw "Failed: $Check" }
}
Write-Host "Workspace ready: $Work. No installs or network operations."
