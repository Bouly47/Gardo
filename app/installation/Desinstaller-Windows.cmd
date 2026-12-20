@echo off
title Desinstallation - Gardo
set "INV_HERE=%~dp0"
set "INV_SELF=%~f0"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=[IO.File]::ReadAllText($env:INV_SELF,[Text.Encoding]::UTF8); $i=$s.LastIndexOf('#'+'PS'+'START'); Invoke-Expression $s.Substring($i)"
echo.
pause
exit /b
#PSSTART
[Console]::OutputEncoding = [Text.Encoding]::UTF8
foreach ($t in @([Environment]::GetFolderPath('Desktop'), [Environment]::GetFolderPath('Programs'))) {
  foreach ($n in @("Gardo", "Inventaire d'équipements", "Equipment Inventory", "Inventario de equipos")) {
    foreach ($ext in @('.lnk', '.url')) { Remove-Item -LiteralPath (Join-Path $t ($n + $ext)) -ErrorAction SilentlyContinue }
  }
}
Remove-Item -LiteralPath (Join-Path $env:LOCALAPPDATA 'InventaireEquipements') -Recurse -ErrorAction SilentlyContinue
Write-Host ""
Write-Host "Raccourcis supprimés / Shortcuts removed / Accesos directos eliminados." -ForegroundColor Green
Write-Host "Vos données ne sont pas touchées / Your data is untouched / Sus datos no se tocan."
