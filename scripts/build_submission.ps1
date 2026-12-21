# Build the ACM Computing Surveys submission: main article, electronic supplement and LaTeX source zip.
# Run from the SLR folder:  powershell -ExecutionPolicy Bypass -File scripts\build_submission.ps1
$ErrorActionPreference = 'Continue'   # MiKTeX writes harmless notices to stderr
$root  = Split-Path $PSScriptRoot -Parent
$paper = Join-Path $root 'paper'
$out   = Join-Path $env:TEMP 'csur_build'
$dest  = Join-Path $root 'submission_CSUR'
New-Item -ItemType Directory -Force $out, $dest | Out-Null

function Invoke-Latex([string]$name) {
    pdflatex -interaction=nonstopmode "-output-directory=$out" "$name.tex" 2>&1 | Out-Null
}

Push-Location $paper
try {
    $env:BIBINPUTS = "$paper;"
    $env:TEXINPUTS = "$out;$paper;"          # supplement.tex reads main.aux through xr
    foreach ($doc in 'main', 'supplement') {
        Invoke-Latex $doc
        Push-Location $out; bibtex $doc 2>&1 | Out-Null; Pop-Location
        Invoke-Latex $doc; Invoke-Latex $doc
        $errs = Select-String (Join-Path $out "$doc.log") -Pattern '^! |undefined'
        if ($errs) { $errs | Select-Object -First 5 | ForEach-Object { Write-Warning $_.Line } }
    }
} finally { Pop-Location }

Copy-Item (Join-Path $out 'main.pdf')       (Join-Path $dest 'manuscript.pdf') -Force
Copy-Item (Join-Path $out 'supplement.pdf') (Join-Path $dest 'supplementary_material.pdf') -Force

# Source zip: everything needed to compile both documents, plus the .bbl files.
$stage = Join-Path $env:TEMP 'csur_source'
if (Test-Path $stage) { Remove-Item $stage -Recurse -Force }
New-Item -ItemType Directory -Force $stage | Out-Null
Copy-Item (Join-Path $paper '*.tex'), (Join-Path $paper '*.bib') $stage
Copy-Item (Join-Path $paper 'sections'), (Join-Path $paper 'figures'), (Join-Path $paper 'tables') $stage -Recurse
Copy-Item (Join-Path $out 'main.bbl'), (Join-Path $out 'supplement.bbl') $stage
$zip = Join-Path $dest 'latex_source.zip'
if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $zip
Get-ChildItem $dest | Select-Object Name, Length
