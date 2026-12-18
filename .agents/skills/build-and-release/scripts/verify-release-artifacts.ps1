<#
.SYNOPSIS
    Deterministic pre-publish release artifact verification gate for VocabFlip.

.DESCRIPTION
    Verifies release artifacts before publishing to GitHub Releases / Backblaze B2:
      1. Windows ZIP exists, is a valid Zip-Slip-free archive containing vocabflip*.exe
         and flutter_windows.dll, and matches its computed/expected SHA-256 digest.
      2. Android APK exists, computes its SHA-256, and reports signing certificate
         details (warning loudly if signed with the Android Debug certificate;
         fails closed when -StrictSigning is enabled).
      3. Web bundle hash parity between build/web and alpha-studio/public/vocab
         (or ../../public/vocab), accounting for files intentionally stripped by
         build.ps1 (canvaskit/, assets/assets/*.db, assets/NOTICES) to catch
         Trap #6 mirror drift.

.PARAMETER Version
    Optional release version (e.g. "1.2.8" or "v1.2.8") to locate versioned artifacts.

.PARAMETER Targets
    Comma-separated list of targets to verify: "windows", "android", "web"
    (default: "windows,android,web").

.PARAMETER ReleaseDir
    Directory containing packaged ZIP/APK artifacts (default: build/release).

.PARAMETER ZipPath
    Explicit path to the Windows release ZIP.

.PARAMETER ExpectedZipSha256
    Optional expected 64-char hex SHA-256 digest for the Windows ZIP.

.PARAMETER ApkPath
    Explicit path to the Android release APK.

.PARAMETER WebBuildDir
    Explicit path to Flutter web build output (default: build/web).

.PARAMETER WebMirrorDir
    Explicit path to frontend public/vocab mirror directory.

.PARAMETER StrictSigning
    Fail (exit 1) if the Android APK is signed with the Android Debug certificate.
#>

param(
    [string]$Version = "",

    [string]$Targets = "windows,android,web",

    [string]$ReleaseDir = "",

    [string]$ZipPath = "",

    [string]$ExpectedZipSha256 = "",

    [string]$ApkPath = "",

    [string]$WebBuildDir = "",

    [string]$WebMirrorDir = "",

    [switch]$StrictSigning
)

$ErrorActionPreference = "Stop"

function Write-Step {
    param([string]$Message)
    Write-Host ""
    Write-Host "=== $Message ===" -ForegroundColor Cyan
}

function Write-Ok {
    param([string]$Message)
    Write-Host "[OK] $Message" -ForegroundColor Green
}

function Write-Warn {
    param([string]$Message)
    Write-Host "[WARN] $Message" -ForegroundColor Yellow
}

function Write-Err {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

function Get-FileSha256Lower {
    param([Parameter(Mandatory = $true)][string]$FilePath)
    return (Get-FileHash -Path $FilePath -Algorithm SHA256).Hash.ToLower()
}

function Find-ApkSigner {
    $Cmd = Get-Command apksigner -ErrorAction SilentlyContinue
    if ($Cmd) { return $Cmd.Source }

    foreach ($SdkRoot in @($env:ANDROID_HOME, $env:ANDROID_SDK_ROOT, "$env:LOCALAPPDATA\Android\Sdk")) {
        if ($SdkRoot -and (Test-Path (Join-Path $SdkRoot "build-tools"))) {
            $Found = Get-ChildItem (Join-Path $SdkRoot "build-tools") -Directory |
                Sort-Object Name -Descending |
                ForEach-Object {
                    $Bat = Join-Path $_.FullName "apksigner.bat"
                    if (Test-Path $Bat -PathType Leaf) { $Bat }
                } |
                Select-Object -First 1
            if ($Found) { return $Found }
        }
    }
    return $null
}

function Get-DirectoryFileHashMap {
    param(
        [Parameter(Mandatory = $true)][string]$RootDir,
        [switch]$ExcludeStrippedWebFiles
    )

    $ResolvedRoot = (Resolve-Path $RootDir).Path.TrimEnd('\', '/')
    $Map = [ordered]@{}
    $Files = Get-ChildItem -Path $ResolvedRoot -Recurse -File | Sort-Object FullName

    foreach ($File in $Files) {
        $Rel = $File.FullName.Substring($ResolvedRoot.Length).TrimStart('\', '/').Replace('\', '/')
        if ($ExcludeStrippedWebFiles) {
            if ($Rel -match '^canvaskit/' -or
                $Rel -match '^assets/assets/[^/]+\.db$' -or
                $Rel -eq 'assets/NOTICES') {
                continue
            }
        }
        $Map[$Rel] = Get-FileSha256Lower -FilePath $File.FullName
    }

    return $Map
}

# --- Resolve project root ---

$ProjectRoot = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)))
if (-not (Test-Path (Join-Path $ProjectRoot "pubspec.yaml"))) {
    $ProjectRoot = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
}
if (-not (Test-Path (Join-Path $ProjectRoot "pubspec.yaml"))) {
    $ProjectRoot = (Get-Location).Path
}

$SemVer = if ($Version) { $Version -replace '^v', '' } else { "" }
if (-not $ReleaseDir) { $ReleaseDir = Join-Path $ProjectRoot "build\release" }
if (-not $WebBuildDir) { $WebBuildDir = Join-Path $ProjectRoot "build\web" }

if (-not $WebMirrorDir) {
    $AlphaStudioMirror = [System.IO.Path]::GetFullPath((Join-Path $ProjectRoot "..\..\alpha-studio\public\vocab"))
    $DirectParentMirror = [System.IO.Path]::GetFullPath((Join-Path $ProjectRoot "..\..\public\vocab"))
    if (Test-Path $AlphaStudioMirror) {
        $WebMirrorDir = $AlphaStudioMirror
    } elseif (Test-Path $DirectParentMirror) {
        $WebMirrorDir = $DirectParentMirror
    } else {
        $WebMirrorDir = $AlphaStudioMirror
    }
}

$TargetList = @($Targets.Split(',') | ForEach-Object { $_.Trim().ToLower() } | Where-Object { $_ })
$Failures = @()

# --- 1. Windows ZIP Verification ---

if (($TargetList -contains "windows") -or $ZipPath) {
    Write-Step "Verifying Windows ZIP artifact"

    if (-not $ZipPath) {
        if ($SemVer) {
            $Candidate = Join-Path $ReleaseDir "vocabflip-windows-v$SemVer.zip"
            if (Test-Path $Candidate -PathType Leaf) { $ZipPath = $Candidate }
        }
        if (-not $ZipPath -and (Test-Path $ReleaseDir)) {
            $FoundZip = Get-ChildItem $ReleaseDir -Filter "*windows*.zip" -File | Select-Object -First 1
            if ($FoundZip) { $ZipPath = $FoundZip.FullName }
        }
    }

    if (-not $ZipPath -or -not (Test-Path $ZipPath -PathType Leaf)) {
        $Failures += "Windows ZIP not found in $ReleaseDir"
        Write-Err "Windows ZIP not found in $ReleaseDir"
    } else {
        $ZipItem = Get-Item $ZipPath
        if ($ZipItem.Length -le 0) {
            $Failures += "Windows ZIP is empty: $ZipPath"
            Write-Err "Windows ZIP is empty: $ZipPath"
        } else {
            $ActualSha256 = Get-FileSha256Lower -FilePath $ZipItem.FullName
            $VerifySha256 = Get-FileSha256Lower -FilePath $ZipItem.FullName

            if ($ActualSha256 -ne $VerifySha256 -or $ActualSha256 -notmatch '^[a-f0-9]{64}$') {
                $Failures += "Windows ZIP SHA-256 computation was non-deterministic or invalid"
                Write-Err "Windows ZIP SHA-256 verification failed"
            } elseif ($ExpectedZipSha256) {
                $NormalizedExpected = $ExpectedZipSha256.Trim().ToLower()
                if ($ActualSha256 -ne $NormalizedExpected) {
                    $Failures += "Windows ZIP SHA-256 mismatch (expected $NormalizedExpected, got $ActualSha256)"
                    Write-Err "Windows ZIP SHA-256 mismatch (expected $NormalizedExpected, got $ActualSha256)"
                } else {
                    Write-Ok "Windows ZIP SHA-256 matches expected digest: $ActualSha256"
                }
            } else {
                Write-Ok "Windows ZIP SHA-256 computed: $ActualSha256"
            }

            # Inspect ZIP entries for Zip-Slip and required Windows runtime files
            try {
                Add-Type -AssemblyName System.IO.Compression.FileSystem
                $ZipArchive = [System.IO.Compression.ZipFile]::OpenRead($ZipItem.FullName)
                try {
                    $HasExe = $false
                    $HasFlutterDll = $false
                    $UnsafeEntries = @()

                    foreach ($Entry in $ZipArchive.Entries) {
                        $EntryName = $Entry.FullName
                        if ($EntryName -match '(^|[\\/])\.\.([\\/]|$)' -or
                            $EntryName -match '^[a-zA-Z]:' -or
                            $EntryName.StartsWith('/') -or
                            $EntryName.StartsWith('\')) {
                            $UnsafeEntries += $EntryName
                        }
                        $BaseName = [System.IO.Path]::GetFileName($EntryName).ToLower()
                        if ($BaseName -like '*vocabflip*.exe') { $HasExe = $true }
                        if ($BaseName -eq 'flutter_windows.dll') { $HasFlutterDll = $true }
                    }

                    if ($UnsafeEntries.Count -gt 0) {
                        $Failures += "Windows ZIP contains unsafe traversal entries: $($UnsafeEntries -join ', ')"
                        Write-Err "Unsafe ZIP entries detected: $($UnsafeEntries -join ', ')"
                    }
                    if (-not $HasExe) {
                        $Failures += "Windows ZIP missing vocabflip*.exe"
                        Write-Err "Windows ZIP missing vocabflip*.exe"
                    }
                    if (-not $HasFlutterDll) {
                        $Failures += "Windows ZIP missing flutter_windows.dll"
                        Write-Err "Windows ZIP missing flutter_windows.dll"
                    }
                    if ($UnsafeEntries.Count -eq 0 -and $HasExe -and $HasFlutterDll) {
                        $SizeMb = [math]::Round($ZipItem.Length / 1MB, 2)
                        Write-Ok "Windows ZIP structure valid: $($ZipItem.Name) ($SizeMb MB, $($ZipArchive.Entries.Count) entries)"
                    }
                } finally {
                    $ZipArchive.Dispose()
                }
            } catch {
                $Failures += "Failed to open Windows ZIP archive: $($_.Exception.Message)"
                Write-Err "Failed to open Windows ZIP archive: $($_.Exception.Message)"
            }
        }
    }
}

# --- 2. Android APK Verification ---

if (($TargetList -contains "android") -or ($TargetList -contains "apk") -or $ApkPath) {
    Write-Step "Verifying Android APK artifact"

    if (-not $ApkPath) {
        if ($SemVer) {
            $Candidate = Join-Path $ReleaseDir "vocabflip-v$SemVer.apk"
            if (Test-Path $Candidate -PathType Leaf) { $ApkPath = $Candidate }
        }
        if (-not $ApkPath -and (Test-Path $ReleaseDir)) {
            $FoundApk = Get-ChildItem $ReleaseDir -Filter "*.apk" -File | Select-Object -First 1
            if ($FoundApk) { $ApkPath = $FoundApk.FullName }
        }
    }

    if (-not $ApkPath -or -not (Test-Path $ApkPath -PathType Leaf)) {
        $Failures += "Android APK not found in $ReleaseDir"
        Write-Err "Android APK not found in $ReleaseDir"
    } else {
        $ApkItem = Get-Item $ApkPath
        if ($ApkItem.Length -le 0) {
            $Failures += "Android APK is empty: $ApkPath"
            Write-Err "Android APK is empty: $ApkPath"
        } else {
            $ApkSha256 = Get-FileSha256Lower -FilePath $ApkItem.FullName
            $ApkSizeMb = [math]::Round($ApkItem.Length / 1MB, 2)
            Write-Ok "Android APK present: $($ApkItem.Name) ($ApkSizeMb MB, sha256: $ApkSha256)"

            # Inspect APK signing certificate
            $CertOutput = ""
            $SignerExitCode = 0
            $SignerVerified = $false
            $ApkSigner = Find-ApkSigner
            $KeyTool = Get-Command keytool -ErrorAction SilentlyContinue

            if ($ApkSigner) {
                $PrevEap = $ErrorActionPreference
                $ErrorActionPreference = "Continue"
                try {
                    $CertOutput = (& $ApkSigner verify --print-certs $ApkItem.FullName 2>&1 | ForEach-Object { "$_" }) -join "`n"
                    $SignerExitCode = $LASTEXITCODE
                } finally {
                    $ErrorActionPreference = $PrevEap
                }
                Write-Host "Signing details (apksigner):" -ForegroundColor Gray
                Write-Host $CertOutput
                if ($SignerExitCode -ne 0 -or $CertOutput -match 'DOES NOT VERIFY|ERROR:' -or $CertOutput -notmatch 'Signer #1') {
                    $Failures += "APK signature verification failed (apksigner exit $SignerExitCode)"
                    Write-Err "APK signature verification failed (apksigner exit $SignerExitCode)"
                } else {
                    $SignerVerified = $true
                }
            } elseif ($KeyTool) {
                $PrevEap = $ErrorActionPreference
                $ErrorActionPreference = "Continue"
                try {
                    $CertOutput = (& $KeyTool.Source -printcert -jarfile $ApkItem.FullName 2>&1 | ForEach-Object { "$_" }) -join "`n"
                    $SignerExitCode = $LASTEXITCODE
                } finally {
                    $ErrorActionPreference = $PrevEap
                }
                Write-Host "Signing details (keytool):" -ForegroundColor Gray
                Write-Host $CertOutput
                if ($SignerExitCode -ne 0 -or $CertOutput -match 'Not a signed jar file|keytool error' -or $CertOutput -notmatch 'Owner:') {
                    $Failures += "APK signature verification failed (keytool exit $SignerExitCode)"
                    Write-Err "APK signature verification failed (keytool exit $SignerExitCode)"
                } else {
                    $SignerVerified = $true
                }
            } else {
                Write-Warn "Neither apksigner nor keytool found on PATH; APK certificate could not be inspected."
                if ($StrictSigning) {
                    $Failures += "Cannot verify APK signature (-StrictSigning enabled): neither apksigner nor keytool found on PATH"
                }
            }

            if ($SignerVerified) {
                if ($CertOutput -match 'CN\s*=\s*Android Debug') {
                    Write-Host ""
                    Write-Host "================================================================" -ForegroundColor Yellow
                    Write-Host " [WARNING] APK IS SIGNED WITH THE ANDROID DEBUG CERTIFICATE!    " -ForegroundColor Yellow
                    Write-Host " Configure release keystore signing before public distribution. " -ForegroundColor Yellow
                    Write-Host "================================================================" -ForegroundColor Yellow
                    Write-Host ""
                    if ($StrictSigning) {
                        $Failures += "Android APK is signed with Android Debug certificate (-StrictSigning enabled)"
                    }
                } else {
                    Write-Ok "APK signing certificate verified (non-debug)"
                }
            }
        }
    }
}

# --- 3. Web Bundle Mirror Hash Parity (Trap #6 Guard) ---

if (($TargetList -contains "web") -or $PSBoundParameters.ContainsKey('WebBuildDir') -or $PSBoundParameters.ContainsKey('WebMirrorDir')) {
    Write-Step "Verifying Web bundle hash parity (Trap #6 guard)"

    if (-not (Test-Path $WebBuildDir -PathType Container)) {
        $Failures += "Web build directory not found: $WebBuildDir"
        Write-Err "Web build directory not found: $WebBuildDir"
    } elseif (-not (Test-Path $WebMirrorDir -PathType Container)) {
        $Failures += "Web mirror directory not found: $WebMirrorDir (Trap #6 mirror drift)"
        Write-Err "Web mirror directory not found: $WebMirrorDir"
    } else {
        $BuildHashes = Get-DirectoryFileHashMap -RootDir $WebBuildDir -ExcludeStrippedWebFiles
        $MirrorHashes = Get-DirectoryFileHashMap -RootDir $WebMirrorDir

        $MissingInMirror = @()
        $HashMismatches = @()
        $ExtraInMirror = @()

        foreach ($RelPath in $BuildHashes.Keys) {
            if (-not $MirrorHashes.Contains($RelPath)) {
                $MissingInMirror += $RelPath
            } elseif ($MirrorHashes[$RelPath] -ne $BuildHashes[$RelPath]) {
                $HashMismatches += $RelPath
            }
        }

        foreach ($RelPath in $MirrorHashes.Keys) {
            if (-not $BuildHashes.Contains($RelPath)) {
                $ExtraInMirror += $RelPath
            }
        }

        if ($BuildHashes.Count -eq 0) {
            $Failures += "Web build directory contains no verifiable files: $WebBuildDir"
            Write-Err "Web build directory contains no verifiable files: $WebBuildDir"
        } elseif ($MissingInMirror.Count -gt 0 -or $HashMismatches.Count -gt 0 -or $ExtraInMirror.Count -gt 0) {
            Write-Err "Web bundle mirror drift detected between '$WebBuildDir' and '$WebMirrorDir'!"
            if ($MissingInMirror.Count -gt 0) {
                Write-Host "  Missing in mirror ($($MissingInMirror.Count)): $($MissingInMirror -join ', ')" -ForegroundColor Red
            }
            if ($HashMismatches.Count -gt 0) {
                Write-Host "  Hash mismatches ($($HashMismatches.Count)): $($HashMismatches -join ', ')" -ForegroundColor Red
            }
            if ($ExtraInMirror.Count -gt 0) {
                Write-Host "  Stale/extra in mirror ($($ExtraInMirror.Count)): $($ExtraInMirror -join ', ')" -ForegroundColor Red
            }
            $Failures += "Web bundle hash parity failed (missing=$($MissingInMirror.Count), mismatch=$($HashMismatches.Count), extra=$($ExtraInMirror.Count))"
        } else {
            Write-Ok "Web bundle hash parity verified ($($BuildHashes.Count) files matched between build/web and mirror)"
        }
    }
}

# --- Summary ---

Write-Host ""
if ($Failures.Count -gt 0) {
    Write-Err "Release artifact verification FAILED with $($Failures.Count) issue(s):"
    foreach ($Issue in $Failures) {
        Write-Host "  - $Issue" -ForegroundColor Red
    }
    exit 1
}

Write-Ok "All release artifact verification checks passed."
exit 0
