param(
  [string]$TargetDir = "$env:USERPROFILE\.agents\skills"
)

$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/bynextex/beyond-prototype-skill.git"
$TmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("beyond-prototype-" + [System.Guid]::NewGuid().ToString("N"))

try {
  Write-Host "Cloning beyond-prototype-skill..."
  git clone --depth 1 $RepoUrl $TmpDir | Out-Null

  $src = Join-Path $TmpDir "plugin\skills\beyond-prototype"
  $dest = Join-Path $TargetDir "beyond-prototype"

  if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
  New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
  Copy-Item -Recurse -Force $src $dest
  Write-Host "Installed: beyond-prototype -> $dest"
  Write-Host "Done!"
} finally {
  if (Test-Path $TmpDir) { Remove-Item -Recurse -Force $TmpDir }
}
