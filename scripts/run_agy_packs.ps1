# T1.12: run agy headless over data\screening\ai_screening\ft3_agy\sNN\brief.txt (prompt piped on stdin: briefs exceed the
# Windows command-line limit). Parallel jobs, retry once, then fall back to gemini-3.8-flash-medium (recorded in model_used.txt).
# A batch counts as done when last.txt contains an END marker for every id in ids.txt.
param([string]$Root = (Join-Path $PSScriptRoot '..\data\screening\ai_screening\ft3_agy'), [int]$Par = 6, [string[]]$Only = @(),
      [string[]]$Models = @('gemini-3.8-flash-high', 'gemini-3.8-flash-high', 'gemini-3.8-flash-medium'))
$Root = (Resolve-Path $Root).Path
function Test-BatchDone($dir) {
  $f = Join-Path $dir 'last.txt'
  if (-not (Test-Path $f)) { return $false }
  $t = Get-Content $f -Raw -Encoding utf8
  foreach ($id in (Get-Content (Join-Path $dir 'ids.txt'))) { if ($t -notmatch "=====END $id=====") { return $false } }
  return $true
}
$dirs = Get-ChildItem $Root -Directory | Where-Object { ($Only.Count -eq 0 -or $Only -contains $_.Name) -and -not (Test-BatchDone $_.FullName) }
$sb = {
  param($p, $models)
  $OutputEncoding = [Text.UTF8Encoding]::new($false)
  $ids = Get-Content (Join-Path $p 'ids.txt')
  $log = @()
  foreach ($model in $models) {
    $out = Join-Path $p 'last.txt'
    Get-Content (Join-Path $p 'brief.txt') -Raw -Encoding utf8 | agy --model $model --mode plan --print-timeout 1800s *> $out
    $t = if (Test-Path $out) { Get-Content $out -Raw -Encoding utf8 } else { '' }
    $ok = $true
    foreach ($id in $ids) { if ($t -notmatch "=====END $id=====") { $ok = $false } }
    $log += "$model ok=$ok len=$($t.Length)"
    if ($ok) { break }
    Copy-Item $out (Join-Path $p ("failed_" + $log.Count + ".txt")) -Force -ErrorAction SilentlyContinue
  }
  $log | Set-Content (Join-Path $p 'model_used.txt') -Encoding utf8
}
$jobs = @()
foreach ($d in $dirs) {
  while (($jobs | Where-Object State -eq 'Running').Count -ge $Par) { Start-Sleep -Seconds 5 }
  $jobs += Start-Job -ArgumentList $d.FullName, $Models -ScriptBlock $sb
}
$jobs | Wait-Job | Out-Null
$all = Get-ChildItem $Root -Directory
"done: " + (($all | Where-Object { Test-BatchDone $_.FullName }).Count) + " of " + $all.Count
