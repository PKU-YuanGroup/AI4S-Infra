[CmdletBinding()]
param(
    [string]$Version = "",
    [string]$ReleaseBase = "",
    [string]$WheelDir = $env:AI4SCIENCE_HPC_WHEEL_DIR
)

$ErrorActionPreference = "Stop"

$Repo = if ($env:AI4SCIENCE_HPC_REPO) {
    $env:AI4SCIENCE_HPC_REPO
} else {
    "PKU-YuanGroup/AI4S-Infra"
}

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

if (-not $WheelDir) {
    if (-not $Version) {
        if ($env:AI4SCIENCE_HPC_VERSION) {
            $Version = $env:AI4SCIENCE_HPC_VERSION
        } else {
            $latestUri = $null
            try {
                $latest = Invoke-WebRequest -Uri "https://github.com/$Repo/releases/latest" -UseBasicParsing
                if ($latest.BaseResponse -and $latest.BaseResponse.ResponseUri) {
                    $latestUri = $latest.BaseResponse.ResponseUri.AbsoluteUri
                } elseif ($latest.BaseResponse -and $latest.BaseResponse.RequestMessage -and $latest.BaseResponse.RequestMessage.RequestUri) {
                    $latestUri = $latest.BaseResponse.RequestMessage.RequestUri.AbsoluteUri
                }
            } catch {
                $latestUri = $null
            }
            if (-not $latestUri -or $latestUri.TrimEnd("/").EndsWith("/latest")) {
                $release = Invoke-RestMethod -Uri "https://api.github.com/repos/$Repo/releases/latest"
                $Version = $release.tag_name
            } else {
                $Version = $latestUri.TrimEnd("/").Split("/")[-1]
            }
        }
    }
    $Version = $Version.TrimStart("v")
    if (-not $Version -or $Version -eq "latest") {
        throw "failed to determine the AI4Science HPC release version."
    }
    if (-not $ReleaseBase) {
        if ($env:AI4SCIENCE_HPC_RELEASE_BASE) {
            $ReleaseBase = $env:AI4SCIENCE_HPC_RELEASE_BASE
        } else {
            $ReleaseBase = "https://github.com/$Repo/releases/download/v$Version"
        }
    }
    $ReleaseBase = $ReleaseBase.TrimEnd("/")
}

$tempDir = $null
try {
    if ($WheelDir) {
        $wheelSource = $WheelDir
    } else {
        $tempDir = Join-Path ([System.IO.Path]::GetTempPath()) ("ai4science-hpc-" + [guid]::NewGuid().ToString("N"))
        New-Item -ItemType Directory -Path $tempDir -Force | Out-Null
        Write-Host "Installing AI4Science HPC $Version from GitHub release wheels..."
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
Write-Host "Installed AI4Science HPC $Version."
Write-Host ""
Write-Host "Next steps:"
Write-Host "  ai4science-hpc key set"
Write-Host "  ai4science-hpc doctor"
Write-Host ""
Write-Host "If the command is not found, open a new terminal."
