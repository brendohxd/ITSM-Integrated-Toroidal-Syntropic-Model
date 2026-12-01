[CmdletBinding()]
param(
    [string]$SourceDatabase = "C:\Users\brend\AppData\Local\ITSMMemoryBank-recovered-audit-20261013-v2\memory.db",
    [string]$CheckpointRoot = "C:\Users\brend\AppData\Local\ITSM-Memory-Vault\checkpoints",
    [string]$ConfigPath = "C:\Users\brend\AppData\Local\ITSMMemoryBank\config.json",
    [string]$Label = ""
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $SourceDatabase -PathType Leaf)) {
    throw "Source database was not found: $SourceDatabase"
}

$sqlite = Get-Command sqlite3 -ErrorAction Stop
$sourceFull = (Resolve-Path -LiteralPath $SourceDatabase).Path
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$safeLabel = if ([string]::IsNullOrWhiteSpace($Label)) { "checkpoint" } else { $Label -replace "[^A-Za-z0-9._-]", "-" }
$checkpoint = Join-Path $CheckpointRoot "$stamp-$safeLabel"

if (Test-Path -LiteralPath $checkpoint) {
    throw "Refusing to overwrite an existing checkpoint: $checkpoint"
}

New-Item -ItemType Directory -Path $checkpoint -Force | Out-Null
$targetDatabase = Join-Path $checkpoint "memory.db"

# SQLite's backup command creates a consistent database from the source plus
# its WAL. The target is then returned to rollback-journal mode so the archive
# does not depend on a live WAL/SHM pair.
$backupOutput = & $sqlite.Source -readonly $sourceFull ".backup '$targetDatabase'" 2>&1
if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $targetDatabase -PathType Leaf)) {
    throw "SQLite backup failed: $($backupOutput -join [Environment]::NewLine)"
}

$normaliseOutput = & $sqlite.Source $targetDatabase "PRAGMA wal_checkpoint(TRUNCATE); PRAGMA journal_mode=DELETE;" 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "Checkpoint journal normalisation failed: $($normaliseOutput -join [Environment]::NewLine)"
}

$integrity = (& $sqlite.Source -readonly $targetDatabase "PRAGMA integrity_check;" 2>&1 | Out-String).Trim()
if ($LASTEXITCODE -ne 0 -or $integrity -ne "ok") {
    throw "Checkpoint integrity check failed: $integrity"
}

$sourceHash = $null
$sourceHashError = $null
try {
    $sourceHash = (Get-FileHash -LiteralPath $sourceFull -Algorithm SHA256).Hash
}
catch {
    $sourceHashError = $_.Exception.Message
}
$targetHash = (Get-FileHash -LiteralPath $targetDatabase -Algorithm SHA256).Hash
$manifest = [ordered]@{
    createdAt = (Get-Date).ToUniversalTime().ToString("o")
    sourceDatabase = $sourceFull
    sourceLength = (Get-Item -LiteralPath $sourceFull).Length
    sourceSha256AfterBackup = $sourceHash
    sourceHashNote = $sourceHashError
    checkpointDatabase = $targetDatabase
    checkpointLength = (Get-Item -LiteralPath $targetDatabase).Length
    checkpointSha256 = $targetHash
    integrityCheck = $integrity
    backupMethod = "sqlite3 -readonly .backup"
    walPolicy = "Standalone checkpoint; do not use as a live WAL database"
    configPath = $ConfigPath
}
$manifest | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $checkpoint "checkpoint-manifest.json") -Encoding UTF8

foreach ($sidecar in @("$targetDatabase-wal", "$targetDatabase-shm")) {
    if (Test-Path -LiteralPath $sidecar) {
        Remove-Item -LiteralPath $sidecar -Force
    }
}

if (Test-Path -LiteralPath $ConfigPath -PathType Leaf) {
    Copy-Item -LiteralPath $ConfigPath -Destination (Join-Path $checkpoint "config.snapshot.json") -Force
}

Write-Output ([ordered]@{
    checkpoint = $checkpoint
    database = $targetDatabase
    sha256 = $targetHash
    integrity = $integrity
} | ConvertTo-Json -Compress)
