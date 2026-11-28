[CmdletBinding()]
param(
    [string]$Version = "",
    [string]$ReleaseBase = "",
    [string]$WheelDir = $env:AI4SCIENCE_HPC_WHEEL_DIR
)

$ErrorActionPreference = "Stop"

if (-not $Version) {
    if ($env:AI4SCIENCE_HPC_VERSION) {
        $Version = $env:AI4SCIENCE_HPC_VERSION
    } else {
        $Version = "0.1.0"
    }
}
if (-not $ReleaseBase) {
    if ($env:AI4SCIENCE_HPC_RELEASE_BASE) {
        $ReleaseBase = $env:AI4SCIENCE_HPC_RELEASE_BASE
    } else {
        $ReleaseBase = "https://github.com/PKU-YuanGroup/AI4S-Infra/releases/download/v$Version"
    }
}
$ReleaseBase = $ReleaseBase.TrimEnd("/")

function Add-UvToPath {
    $localBin = Join-Path $env:USERPROFILE ".local\bin"
    if (Test-Path -LiteralPath $localBin) {
        $env:Path = "$localBin;$env:Path"
    }
}

Add-UvToPath
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "Installing uv..."
    Invoke-RestMethod https://astral.sh/uv/install.ps1 | Invoke-Expression
    Add-UvToPath
}
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    throw "uv was installed but is not on PATH. Open a new terminal and rerun this script."
}

$tempDir = $null
try {
    if ($WheelDir) {
        $wheelSource = $WheelDir
    } else {
        $tempDir = Join-Path ([System.IO.Path]::GetTempPath()) ("ai4science-hpc-" + [guid]::NewGuid().ToString("N"))
        New-Item -ItemType Directory -Path $tempDir -Force | Out-Null
        Write-Host "Installing from GitHub release wheels..."
        foreach ($name in @(
            "ai4science_hpc_common-$Version-py3-none-any.whl",
            "ai4science_hpc-$Version-py3-none-any.whl"
        )) {
            Invoke-WebRequest -Uri "$ReleaseBase/$name" -OutFile (Join-Path $tempDir $name) -UseBasicParsing
        }
        $wheelSource = $tempDir
    }

    if (-not (Test-Path -LiteralPath $wheelSource -PathType Container)) {
        throw "Wheel directory not found: $wheelSource"
    }

    & uv tool install --force --python 3.11 --find-links $wheelSource "ai4science-hpc[esp,vasp]"
    if ($LASTEXITCODE -ne 0) {
        throw "uv tool install failed with exit code $LASTEXITCODE."
    }
}
finally {
    if ($tempDir -and (Test-Path -LiteralPath $tempDir)) {
        Remove-Item -LiteralPath $tempDir -Recurse -Force
    }
}

$toolBin = (& uv tool dir --bin).Trim()
if ($LASTEXITCODE -eq 0 -and $toolBin -and (Test-Path -LiteralPath $toolBin)) {
    $env:Path = "$toolBin;$env:Path"
}

Write-Host ""
Write-Host "Installed AI4Science HPC."
Write-Host ""
Write-Host "Next steps:"
Write-Host "  ai4science-hpc key set"
Write-Host "  ai4science-hpc doctor"
Write-Host ""
Write-Host "If the command is not found, open a new terminal."
