$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$assets = Join-Path $root "assets"
$repo = Join-Path $assets "upstream"

New-Item -ItemType Directory -Force -Path $assets | Out-Null

if (Test-Path $repo) {
    Write-Host "Upstream repository already exists: $repo"
    Write-Host "To refresh it: Remove-Item -Recurse -Force assets\upstream, then rerun this script."
} else {
    git clone --depth 1 https://github.com/TheRobotStudio/SO-ARM100.git $repo
}

$robotXml = Join-Path $repo "Simulation\SO101\so101_new_calib.xml"
if (-not (Test-Path $robotXml)) {
    Write-Error "Could not find $robotXml. Inspect assets\upstream\Simulation\SO101 and update config/robot.yaml."
}
Write-Host "SO-101 model found: $robotXml"
