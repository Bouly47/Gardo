@echo off
title Installation - Gardo
set "INV_URL=__ADRESSE__"
set "INV_DEF=fr"
set "INV_HERE=%~dp0"
set "INV_SELF=%~f0"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=[IO.File]::ReadAllText($env:INV_SELF,[Text.Encoding]::UTF8); $i=$s.LastIndexOf('#'+'PS'+'START'); Invoke-Expression $s.Substring($i)"
echo.
pause
exit /b
#PSSTART
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = 'Stop'
$def = $env:INV_DEF; if (-not $def) { $def = 'fr' }
$num = @{ fr = '1'; en = '2'; es = '3' }[$def]
Write-Host ""
Write-Host "  1 = Français    2 = English    3 = Español"
$c = (Read-Host ("  Langue / Language / Idioma [" + $num + "]")).Trim()
$lang = @{ '1' = 'fr'; '2' = 'en'; '3' = 'es' }[$c]; if (-not $lang) { $lang = $def }
$M = @{
  fr = @{ name = "Gardo"; ask = "Adresse de l'application (ex. https://mon-inventaire.netlify.app)"; bad = "Adresse invalide : elle doit commencer par https://"; done = "Raccourci « {0} » créé sur le bureau et dans le menu Démarrer."; win = "Il ouvre l'application dans sa propre fenêtre ({0})."; addr = "Adresse : {0}"; first = "À la première ouverture, une courte présentation vous guide."; vid = "La vidéo de présentation s'ouvre…" }
  en = @{ name = "Gardo"; ask = "App address (e.g. https://my-inventory.netlify.app)"; bad = "Invalid address: it must start with https://"; done = "Shortcut “{0}” created on the desktop and in the Start menu."; win = "It opens the app in its own window ({0})."; addr = "Address: {0}"; first = "The first time it opens, a short tour guides you."; vid = "Opening the intro video…" }
  es = @{ name = "Gardo"; ask = "Dirección de la aplicación (ej. https://mi-inventario.netlify.app)"; bad = "Dirección no válida: debe empezar por https://"; done = "Acceso directo «{0}» creado en el escritorio y en el menú Inicio."; win = "Abre la aplicación en su propia ventana ({0})."; addr = "Dirección: {0}"; first = "La primera vez que se abre, una breve presentación le guía."; vid = "Se abre el video de presentación…" }
}[$lang]
$name = $M.name
$vidFile = 'gardo-' + $lang + '.mp4'; $vidShown = $false
foreach ($v in @((Join-Path $env:INV_HERE ('videos\' + $vidFile)), (Join-Path $env:INV_HERE ('..\videos\' + $vidFile)))) {
  if (-not $vidShown -and (Test-Path -LiteralPath $v)) { try { Start-Process -FilePath (Resolve-Path -LiteralPath $v).Path; $vidShown = $true; Write-Host ""; Write-Host ("  " + $M.vid) } catch {} }
}
$url = $env:INV_URL
if (-not $url -or $url -like '*__ADRESSE__*') {
  $txt = Join-Path $env:INV_HERE 'adresse.txt'
  if (Test-Path -LiteralPath $txt) { $url = (Get-Content -LiteralPath $txt -Raw -Encoding UTF8).Trim() }
}
if (-not $url -or $url -notmatch '^https://' -or $url -like '*mon-inventaire.netlify.app*') {
  Write-Host ""
  $url = (Read-Host ("  " + $M.ask)).Trim()
}
if ($url -notmatch '^https://') { Write-Host $M.bad -ForegroundColor Red; exit 1 }
$url = ($url -replace '\?.*$', '').TrimEnd('/') + '/'
$start = $url + '?lang=' + $lang + '&vu=1'
if (-not $vidShown) { try { Start-Process ($url + 'videos/' + $vidFile); $vidShown = $true; Write-Host ""; Write-Host ("  " + $M.vid) } catch {} }
$dir = Join-Path $env:LOCALAPPDATA 'InventaireEquipements'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$ico = Join-Path $dir 'inventaire.ico'
$localIco = Join-Path $env:INV_HERE 'icon.ico'
try { Invoke-WebRequest -Uri ($url + 'icons/icon.ico') -OutFile $ico -UseBasicParsing } catch { if (Test-Path -LiteralPath $localIco) { Copy-Item -LiteralPath $localIco $ico -Force } }
$pf = $env:ProgramFiles; $pf86 = ${env:ProgramFiles(x86)}; $lad = $env:LOCALAPPDATA
$pairs = @(
  @($pf, 'Google\Chrome\Application\chrome.exe'),
  @($pf86, 'Google\Chrome\Application\chrome.exe'),
  @($lad, 'Google\Chrome\Application\chrome.exe'),
  @($pf86, 'Microsoft\Edge\Application\msedge.exe'),
  @($pf, 'Microsoft\Edge\Application\msedge.exe')
)
$exe = $null
foreach ($p in $pairs) { if ($p[0]) { $cand = Join-Path $p[0] $p[1]; if (Test-Path -LiteralPath $cand) { $exe = $cand; break } } }
$targets = @([Environment]::GetFolderPath('Desktop'), [Environment]::GetFolderPath('Programs'))
$ws = New-Object -ComObject WScript.Shell
foreach ($t in $targets) {
  if ($exe) {
    $sc = $ws.CreateShortcut((Join-Path $t ($name + '.lnk')))
    $sc.TargetPath = $exe
    $sc.Arguments = '--app="' + $start + '"'
    $sc.WorkingDirectory = Split-Path -Parent $exe
    $sc.Description = $name
    if (Test-Path -LiteralPath $ico) { $sc.IconLocation = $ico + ',0' }
    $sc.Save()
  } else {
    $lines = @('[InternetShortcut]', ('URL=' + $start))
    if (Test-Path -LiteralPath $ico) { $lines += ('IconFile=' + $ico); $lines += 'IconIndex=0' }
    Set-Content -LiteralPath (Join-Path $t ($name + '.url')) -Value $lines -Encoding ASCII
  }
}
Write-Host ""
Write-Host ($M.done -f $name) -ForegroundColor Green
if ($exe) { Write-Host ($M.win -f (Split-Path -Leaf $exe)) }
Write-Host ($M.addr -f $url)
Write-Host $M.first
