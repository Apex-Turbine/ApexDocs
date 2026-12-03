param(
    [switch]$SkipPdf,
    [switch]$PdfOnly,
    [string]$Target = "",
    [switch]$StandaloneHtml,
    [string]$Output = "dist",
    [switch]$NoStrict,
    [switch]$Clean
)

$ErrorActionPreference = "Stop"

$candidates = @()
if (Get-Command "py" -ErrorAction SilentlyContinue) {
    $candidates += ,@("py", "-3.13")
    $candidates += ,@("py", "-3.12")
    $candidates += ,@("py", "-3.11")
    $candidates += ,@("py", "-3")
}
if (Get-Command "python" -ErrorAction SilentlyContinue) {
    $candidates += ,@("python")
}
if (Get-Command "python3" -ErrorAction SilentlyContinue) {
    $candidates += ,@("python3")
}

$pyCmd = $null
foreach ($cand in $candidates) {
    try {
        if ($cand.Length -gt 1) {
            & $cand[0] $cand[1] -c "import mkdocs, markdown, yaml, playwright" 2>$null | Out-Null
        } else {
            & $cand[0] -c "import mkdocs, markdown, yaml, playwright" 2>$null | Out-Null
        }
        if ($LASTEXITCODE -eq 0) {
            $pyCmd = $cand
            break
        }
    } catch {
        continue
    }
}

if (-not $pyCmd) {
    throw "No Python 3.11+ environment with mkdocs, markdown, pyyaml, and playwright was found. Run: pip install -r requirements.txt"
}

$argsList = @("build_docs.py")
if ($SkipPdf)        { $argsList += "--skip-pdf" }
if ($PdfOnly)        { $argsList += "--pdf-only" }
if ($Target)         { $argsList += @("--target", $Target) }
if ($StandaloneHtml) { $argsList += @("--standalone-html", "--output", $Output) }
if ($NoStrict)       { $argsList += "--no-strict" }
if ($Clean)          { $argsList += "--clean" }

if ($pyCmd.Length -gt 1) {
    & $pyCmd[0] $pyCmd[1] @argsList
} else {
    & $pyCmd[0] @argsList
}
exit $LASTEXITCODE
