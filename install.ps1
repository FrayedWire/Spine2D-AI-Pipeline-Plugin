#!/usr/bin/env pwsh
<#
.SYNOPSIS
  One-step bootstrapper for Spine2D-AI-Pipeline-Plugin on Windows.
  Works both inside a cloned repository and via `irm ... | iex` (no Git required).
#>

$ErrorActionPreference = 'Stop'
$ArchiveUrl = 'https://github.com/FrayedWire/Spine2D-AI-Pipeline-Plugin/archive/refs/heads/main.zip'

function Test-Cmd($Name) {
  return $null -ne (Get-Command $Name -ErrorAction SilentlyContinue)
}

function Refresh-EnvPath {
  $machine = [System.Environment]::GetEnvironmentVariable('Path', 'Machine')
  $user = [System.Environment]::GetEnvironmentVariable('Path', 'User')
  $env:Path = ($machine, $user | Where-Object { $_ }) -join ';'
}

if (-not (Test-Cmd 'node')) {
  Write-Host 'Node.js is required (>= 20) to run the Spine2D AI Pipeline installer.' -ForegroundColor Yellow
  if (Test-Cmd 'winget') {
    $ans = Read-Host 'Install Node.js LTS via winget now? (Y/n)'
    if ($ans -eq '' -or $ans -match '^[Yy]') {
      winget install --id OpenJS.NodeJS.LTS -e --accept-package-agreements --accept-source-agreements
      if ($LASTEXITCODE -ne 0) { throw "winget Node.js installation failed (exit code $LASTEXITCODE)." }
      Refresh-EnvPath
    } else {
      Write-Host 'Please install Node.js from https://nodejs.org and re-run this script.' -ForegroundColor Red
      exit 1
    }
  } else {
    Write-Host 'Please install Node.js (>= 20) from https://nodejs.org and re-run this script.' -ForegroundColor Red
    exit 1
  }
}

if (-not (Test-Cmd 'python') -and -not (Test-Cmd 'py')) {
  Write-Host 'Python (>= 3.10) was not detected (needed for PSD export and Spine scripts).' -ForegroundColor Yellow
  if (Test-Cmd 'winget') {
    $pyAns = Read-Host 'Install Python 3.12 via winget now? (Y/n)'
    if ($pyAns -eq '' -or $pyAns -match '^[Yy]') {
      winget install --id Python.Python.3.12 -e --accept-package-agreements --accept-source-agreements
      if ($LASTEXITCODE -eq 0) { Refresh-EnvPath }
    }
  }
}

$ScriptDir = if ($PSScriptRoot) { $PSScriptRoot } else { (Get-Location).Path }
$LocalCli = Join-Path $ScriptDir 'bin\cli.js'
$LocalPkg = Join-Path $ScriptDir 'package.json'

if ((Test-Path $LocalCli) -and (Test-Path $LocalPkg)) {
  Push-Location $ScriptDir
  try {
    if (-not (Test-Path (Join-Path $ScriptDir 'node_modules'))) {
      Write-Host 'Installing CLI runtime dependencies...' -ForegroundColor Cyan
      & npm.cmd install --omit=dev --no-audit --no-fund
      if ($LASTEXITCODE -ne 0) { throw "npm install failed (exit code $LASTEXITCODE)." }
    }
    & node $LocalCli @args
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
  } finally {
    Pop-Location
  }
} else {
  $TmpRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("spine2d-pipeline-" + [System.Guid]::NewGuid().ToString('N').Substring(0, 8))
  $ZipPath = Join-Path $TmpRoot 'bundle.zip'
  $ExtractDir = Join-Path $TmpRoot 'src'
  New-Item -ItemType Directory -Force -Path $TmpRoot | Out-Null

  try {
    Write-Host 'Downloading Spine2D AI Pipeline Plugin...' -ForegroundColor Cyan
    Invoke-WebRequest -Uri $ArchiveUrl -OutFile $ZipPath -UseBasicParsing
    Expand-Archive -Path $ZipPath -DestinationPath $ExtractDir -Force

    $BundleRoot = Get-ChildItem -Directory $ExtractDir | Select-Object -First 1
    if (-not $BundleRoot) {
      throw 'Downloaded archive did not contain the expected plugin directory.'
    }

    Push-Location $BundleRoot.FullName
    try {
      Write-Host 'Preparing installer...' -ForegroundColor Cyan
      & npm.cmd install --omit=dev --no-audit --no-fund --silent
      if ($LASTEXITCODE -ne 0) { throw "npm install failed (exit code $LASTEXITCODE)." }
      $env:SPINE2D_EPHEMERAL = '1'
      & node (Join-Path $BundleRoot.FullName 'bin\cli.js') @args
      if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    } finally {
      Remove-Item Env:\SPINE2D_EPHEMERAL -ErrorAction SilentlyContinue
      Pop-Location
    }
  } finally {
    Remove-Item -Recurse -Force $TmpRoot -ErrorAction SilentlyContinue
  }
}
