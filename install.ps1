#!/usr/bin/env pwsh
<#
.SYNOPSIS
  One-step bootstrapper for Spine2D-AI-Pipeline-Plugin on Windows.
  Works both inside a cloned repository and via remote execution (once public).
#>

$ErrorActionPreference = 'Stop'
$RepoSpec = 'github:Debadri-Redapple/Spine2D-AI-Pipeline-Plugin'

function Test-Cmd($Name) {
  return $null -ne (Get-Command $Name -ErrorAction SilentlyContinue)
}

if (-not (Test-Cmd 'node')) {
  Write-Host 'Node.js is required (>= 20) to run the Spine2D AI Pipeline installer.' -ForegroundColor Yellow
  if (Test-Cmd 'winget') {
    $ans = Read-Host 'Install Node.js LTS via winget now? (Y/n)'
    if ($ans -eq '' -or $ans -match '^[Yy]') {
      winget install --id OpenJS.NodeJS.LTS -e --accept-package-agreements --accept-source-agreements
      $env:Path = [System.Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [System.Environment]::GetEnvironmentVariable('Path', 'User')
    } else {
      Write-Host 'Please install Node.js from https://nodejs.org and re-run this script.' -ForegroundColor Red
      exit 1
    }
  } else {
    Write-Host 'Please install Node.js (>= 20) from https://nodejs.org and re-run this script.' -ForegroundColor Red
    exit 1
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
      npm install --omit=dev --no-audit --no-fund
    }
    & node $LocalCli @args
  } finally {
    Pop-Location
  }
} else {
  Write-Host "Launching Spine2D AI Pipeline installer from $RepoSpec..." -ForegroundColor Cyan
  & npx --yes $RepoSpec @args
}
