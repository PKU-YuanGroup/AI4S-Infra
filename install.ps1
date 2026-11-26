[CmdletBinding()]
param(
    [string]$InstallDir = (Join-Path $env:LOCALAPPDATA "Programs\ai4science-hpc"),
    [switch]$NoPath
)

$ErrorActionPreference = "Stop"

$sourceDir = Join-Path $PSScriptRoot "ai4science-hpc"
$sourceExe = Join-Path $sourceDir "ai4science-hpc.exe"
if (-not (Test-Path -LiteralPath $sourceExe)) {
    throw "ai4science-hpc.exe not found under $sourceDir. Extract the complete release zip first."
}

New-Item -ItemType Directory -Path $InstallDir -Force | Out-Null
Copy-Item -Path (Join-Path $sourceDir "*") -Destination $InstallDir -Recurse -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot "SKILL.md") -Destination $InstallDir -Force

foreach ($name in @("references", "examples")) {
    $source = Join-Path $PSScriptRoot $name
    if (Test-Path -LiteralPath $source) {
        $target = Join-Path $InstallDir $name
        if (Test-Path -LiteralPath $target) {
            Remove-Item -LiteralPath $target -Recurse -Force
        }
        Copy-Item -LiteralPath $source -Destination $target -Recurse -Force
    }
}

if (-not $NoPath) {
    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    $entries = @()
    if ($userPath) {
        $entries = $userPath -split ";" | Where-Object { $_ }
    }
    if (-not ($entries -contains $InstallDir)) {
        $newPath = (@($entries) + $InstallDir) -join ";"
        [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    }
    $env:Path = "$InstallDir;$env:Path"
}

$exe = Join-Path $InstallDir "ai4science-hpc.exe"
Write-Host "Installed AI4Science HPC to $InstallDir"
Write-Host ""
Write-Host "Installed skills:"
& $exe --json skills list
Write-Host ""
Write-Host "Next steps:"
Write-Host "  ai4science-hpc key set"
Write-Host "  ai4science-hpc doctor"
if ($NoPath) {
    Write-Host ""
    Write-Host "PATH was not changed. Run the executable with:"
    Write-Host "  $exe"
} else {
    Write-Host ""
    Write-Host "Open a new terminal so the updated user PATH is available."
}
