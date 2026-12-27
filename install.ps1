<#
.SYNOPSIS
Thin PowerShell wrapper around install.py.

.DESCRIPTION
Probes Python >= 3.9 by executing a version check, then runs install.py with
all passed arguments. Copy-only: no package manager or skill script runs.
Compatible with Windows PowerShell 5.1 and PowerShell 7+.
#>
$ErrorActionPreference = 'Continue'

$Script = Join-Path $PSScriptRoot 'install.py'
if (-not (Test-Path -LiteralPath $Script -PathType Leaf)) {
    Write-Host "error: missing $Script"
    exit 1
}

$script:PythonExe = $null
$script:PythonPrefix = @()

function Test-PythonCandidate {
    param(
        [string]$Exe,
        [string[]]$Prefix = @()
    )

    $cmd = Get-Command -Name $Exe -ErrorAction SilentlyContinue
    if (-not $cmd) { return $false }

    $source = $cmd.Source
    if (-not $source) { $source = $cmd.Path }
    if ($source -and ($source -match '(?i)\\WindowsApps\\')) {
        return $false
    }

    $previous = $env:PYLAUNCHER_ALLOW_INSTALL
    $env:PYLAUNCHER_ALLOW_INSTALL = '0'
    $code = 1
    try {
        $checkArgs = @($Prefix) + @('-c', 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)')
        $null = & $Exe @checkArgs 2>$null
        $code = $LASTEXITCODE
    } catch {
        $code = 1
    } finally {
        if ($null -eq $previous) {
            Remove-Item -Path Env:PYLAUNCHER_ALLOW_INSTALL -ErrorAction SilentlyContinue
        } else {
            $env:PYLAUNCHER_ALLOW_INSTALL = $previous
        }
    }

    if ($code -eq 0) {
        $script:PythonExe = $Exe
        $script:PythonPrefix = @($Prefix)
        return $true
    }
    return $false
}

if (-not (Test-PythonCandidate -Exe 'py' -Prefix @('-3'))) {
    if (-not (Test-PythonCandidate -Exe 'python' -Prefix @())) {
        if (-not (Test-PythonCandidate -Exe 'python3' -Prefix @())) {
            $null = Test-PythonCandidate -Exe 'uv' -Prefix @('run', '--no-project', 'python')
        }
    }
}

if ($null -eq $script:PythonExe) {
    Write-Host "error: Python >= 3.9 is required, but no suitable runtime was found."
    Write-Host "Install Python 3.9 or newer, then rerun .\install.ps1:"
    Write-Host "  Windows: winget install -e --id Python.Python.3.12"
    Write-Host "  macOS:   brew install python@3.12"
    Write-Host "  Linux:   your package manager, or uv from https://docs.astral.sh/uv/"
    exit 1
}

$invokeArgs = @($script:PythonPrefix) + @($Script) + @($args)
& $script:PythonExe @invokeArgs
exit $LASTEXITCODE
