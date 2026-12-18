$ErrorActionPreference = 'Stop'
# Run only the real B2 dispatch block and offline script/gate checks; no credentials, builds, git or network.
$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path

# 1. Verify release.ps1 B2 channel guard (always check tracked .agents; also check untracked .claude copy if present)
$CheckedCopies = 0
foreach ($SkillDirectory in @('.agents', '.claude')) {
    $ReleasePath = Join-Path $ProjectRoot "$SkillDirectory/skills/build-and-release/scripts/release.ps1"
    if ($SkillDirectory -eq '.claude' -and -not (Test-Path $ReleasePath -PathType Leaf)) {
        continue
    }
    $CheckedCopies++
    $Tokens = $null
    $ParseErrors = $null
    $Ast = [System.Management.Automation.Language.Parser]::ParseFile($ReleasePath, [ref]$Tokens, [ref]$ParseErrors)
    if ($ParseErrors.Count) { throw $ParseErrors[0] }
    $Dispatch = $Ast.FindAll({
        param($Node)
        $Node -is [System.Management.Automation.Language.IfStatementAst] -and
        $Node.Clauses[0].Item1.Extent.Text -match '\$SkipB2'
    }, $true)
    if ($Dispatch.Count -ne 1) { throw 'Expected one B2 dispatch block' }
    foreach ($Case in @(
        @{ Name = 'stable'; Expected = 1 },
        @{ Name = 'draft'; Draft = $true; Expected = 0 },
        @{ Name = 'prerelease'; Prerelease = $true; Expected = 0 },
        @{ Name = 'explicit skip'; SkipB2 = $true; Expected = 0 },
        @{ Name = 'existing draft'; RemoteDraft = $true; Expected = 0 },
        @{ Name = 'existing prerelease'; RemotePrerelease = $true; Expected = 0 }
    )) {
        & {
            $Draft = [bool]$Case.Draft
            $Prerelease = [bool]$Case.Prerelease
            $SkipB2 = [bool]$Case.SkipB2
            $ExistingRelease = [pscustomobject]@{ draft = [bool]$Case.RemoteDraft; prerelease = [bool]$Case.RemotePrerelease }
            $Artifacts = @()
            $SemVer = '0.0.0-test'
            $Title = 'Offline test'
            $Notes = ''
            $HtmlUrl = 'https://example.test/release'
            $script:Uploads = 0
            function Write-Step {}
            function Write-Host {}
            function Write-Err { throw $args[0] }
            function Join-Path { 'Invoke-FakeB2' }
            function Invoke-FakeB2 {
                param($Version, $Title, $Notes, $ReleaseUrl)
                $script:Uploads++
                $global:LASTEXITCODE = 0
            }
            . ([scriptblock]::Create($Dispatch[0].Extent.Text))
            if ($script:Uploads -ne $Case.Expected) {
                throw "$SkillDirectory/$($Case.Name): expected $($Case.Expected) B2 uploads, got $script:Uploads"
            }
        }
    }
}
if ($CheckedCopies -lt 1) { throw 'Expected at least one release.ps1 copy to be checked' }

# 2. Verify upload-b2.ps1 parses cleanly and computes SHA-256 for manifest assets
$UploadB2Path = Join-Path $ProjectRoot ".agents/skills/build-and-release/scripts/upload-b2.ps1"
$Tokens = $null
$ParseErrors = $null
$null = [System.Management.Automation.Language.Parser]::ParseFile($UploadB2Path, [ref]$Tokens, [ref]$ParseErrors)
if ($ParseErrors.Count) { throw $ParseErrors[0] }
$UploadB2Content = Get-Content $UploadB2Path -Raw -Encoding UTF8
if ($UploadB2Content -notmatch 'Get-FileHash\s+-Path\s+\$ApkItem\.FullName\s+-Algorithm\s+SHA256') {
    throw 'upload-b2.ps1 must compute SHA256 for APK asset'
}
if ($UploadB2Content -notmatch 'Get-FileHash\s+-Path\s+\$ZipItem\.FullName\s+-Algorithm\s+SHA256') {
    throw 'upload-b2.ps1 must compute SHA256 for Windows ZIP asset'
}
if ($UploadB2Content -notmatch 'sha256\s*=\s*\$ApkSha256' -or $UploadB2Content -notmatch 'sha256\s*=\s*\$ZipSha256') {
    throw 'upload-b2.ps1 must include sha256 in assets[] entries'
}

# 3. Verify verify-release-artifacts.ps1 parses cleanly and passes synthetic parity/drift checks
$VerifyScriptPath = Join-Path $ProjectRoot ".agents/skills/build-and-release/scripts/verify-release-artifacts.ps1"
$Tokens = $null
$ParseErrors = $null
$null = [System.Management.Automation.Language.Parser]::ParseFile($VerifyScriptPath, [ref]$Tokens, [ref]$ParseErrors)
if ($ParseErrors.Count) { throw $ParseErrors[0] }

$TempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("vocabflip_verify_test_" + [guid]::NewGuid().ToString('N'))
try {
    $StagingDir = Join-Path $TempRoot "win_stage"
    $ReleaseDir = Join-Path $TempRoot "release"
    $WebBuild = Join-Path $TempRoot "web_build"
    $WebMirror = Join-Path $TempRoot "web_mirror"
    New-Item -ItemType Directory -Path $StagingDir, $ReleaseDir, (Join-Path $WebBuild "assets\assets"), (Join-Path $WebBuild "canvaskit"), $WebMirror -Force | Out-Null

    Set-Content -Path (Join-Path $StagingDir "vocabflip.exe") -Value "fake-exe" -NoNewline
    Set-Content -Path (Join-Path $StagingDir "flutter_windows.dll") -Value "fake-dll" -NoNewline
    $ZipPath = Join-Path $ReleaseDir "vocabflip-windows-v9.9.9.zip"
    Compress-Archive -Path "$StagingDir\*" -DestinationPath $ZipPath -Force
    $ZipSha = (Get-FileHash -Path $ZipPath -Algorithm SHA256).Hash.ToLower()

    # Matching web bundle (including intentionally stripped files only in build/web)
    Set-Content -Path (Join-Path $WebBuild "index.html") -Value "<html>ok</html>" -NoNewline
    Set-Content -Path (Join-Path $WebBuild "assets\assets\en_vi_dict.db") -Value "native-db" -NoNewline
    Set-Content -Path (Join-Path $WebBuild "canvaskit\canvaskit.wasm") -Value "wasm" -NoNewline
    Set-Content -Path (Join-Path $WebBuild "assets\NOTICES") -Value "notices" -NoNewline
    Set-Content -Path (Join-Path $WebMirror "index.html") -Value "<html>ok</html>" -NoNewline

    # Case A: Valid ZIP + matching web mirror passes
    & powershell -NoProfile -File $VerifyScriptPath -Targets "windows,web" -ZipPath $ZipPath -ExpectedZipSha256 $ZipSha -WebBuildDir $WebBuild -WebMirrorDir $WebMirror | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "verify-release-artifacts.ps1 failed on valid synthetic artifacts (exit $LASTEXITCODE)" }

    # Case B: Wrong expected ZIP SHA-256 fails
    & powershell -NoProfile -File $VerifyScriptPath -Targets "windows" -ZipPath $ZipPath -ExpectedZipSha256 ("0" * 64) | Out-Null
    if ($LASTEXITCODE -eq 0) { throw "verify-release-artifacts.ps1 should fail on SHA-256 mismatch" }

    # Case C: Web mirror drift fails (Trap #6)
    Set-Content -Path (Join-Path $WebMirror "index.html") -Value "<html>stale</html>" -NoNewline
    & powershell -NoProfile -File $VerifyScriptPath -Targets "web" -WebBuildDir $WebBuild -WebMirrorDir $WebMirror | Out-Null
    if ($LASTEXITCODE -eq 0) { throw "verify-release-artifacts.ps1 should fail on web mirror drift" }

    # Case D: Unsigned APK fails under -StrictSigning (and never reports [OK])
    $UnsignedApk = Join-Path $ReleaseDir "vocabflip-unsigned.apk"
    Copy-Item $ZipPath $UnsignedApk -Force
    $ErrorActionPreference = 'Continue'
    $UnsignedOut = (& powershell -NoProfile -File $VerifyScriptPath -Targets "android" -ApkPath $UnsignedApk -StrictSigning 2>&1 | ForEach-Object { "$_" }) -join "`n"
    $UnsignedExit = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    if ($UnsignedExit -eq 0) { throw "verify-release-artifacts.ps1 must fail on unsigned APK with -StrictSigning" }
    if ($UnsignedOut -match 'APK signing certificate.*(non-debug|verified)') {
        throw "verify-release-artifacts.ps1 reported [OK] signing on an unsigned APK"
    }
} finally {
    if (Test-Path $TempRoot) {
        Remove-Item $TempRoot -Recurse -Force -ErrorAction SilentlyContinue
    }
}

Write-Host "Release channel & artifact gate checks passed ($CheckedCopies release.ps1 copy/copies, 6 channel cases each + SHA-256 + parity gate)."
