$ErrorActionPreference = "Stop"

Set-Location (Join-Path $PSScriptRoot "..")

python -m pip install --user --upgrade .

Write-Host ""
Write-Host "Installed. Run:"
Write-Host "  linux-gaming-boost"
