[CmdletBinding()]
param(
    [ValidateSet('x86', 'amd64', 'arm64', 'all')]
    [string]$Architecture = 'all',
    [string]$Python = 'python'
)
$ErrorActionPreference = 'Stop'
$fixtureRoot = Split-Path -Parent $PSScriptRoot
$pythonPath = (Get-Command $Python -ErrorAction Stop).Source
$targets = if ($Architecture -ne 'all') {
    @($Architecture)
} elseif ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64') {
    @('arm64')
} else {
    @('x86', 'amd64')
}
if ('arm64' -in $targets -and $env:PROCESSOR_ARCHITECTURE -ne 'ARM64') {
    throw 'Build and test the arm64 preset from native PowerShell on Windows ARM64.'
}

function Invoke-Checked {
    param([string]$Program, [string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Program failed with exit code $LASTEXITCODE"
    }
}

Push-Location -LiteralPath $fixtureRoot
try {
    foreach ($arch in $targets) {
        Invoke-Checked 'cmake' @('--preset', $arch, "-DPython3_EXECUTABLE=$pythonPath")
        Invoke-Checked 'cmake' @('--build', '--preset', $arch, '--clean-first')
        $report = Join-Path $fixtureRoot "build/$arch/verification.xml"
        Invoke-Checked 'ctest' @('--preset', $arch, '--output-junit', $report)
        Invoke-Checked 'cmake' @('--install', "build/$arch", '--config', 'Release',
                                 '--prefix', (Join-Path $fixtureRoot 'bin'))
        Invoke-Checked $Python @('scripts/manifest.py', '--architecture', $arch,
                                 '--test-report', $report)
    }
} finally {
    Pop-Location
}
