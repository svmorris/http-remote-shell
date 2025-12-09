param(
  [string]$Ip,
  [int]$Port = 42068,
  [ValidateSet('win','linux')][string]$HostOs = 'win',
  [string]$Digest,
  [string]$Cmd,
  [string]$PsCommand,
  [string]$Cwd,
  [Parameter(ValueFromRemainingArguments=$true)] [string[]]$PassThru
)

$ErrorActionPreference = 'Stop'
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$envFile = Join-Path $scriptDir 'client.env'

if (Test-Path $envFile) {
  Get-Content $envFile | Where-Object { $_ -match '^[^#;]' -and $_ -match '=' } | ForEach-Object {
    $kv = $_.Split('=',2)
    $name = $kv[0].Trim()
    $value = $kv[1].Trim()
    switch -Regex ($name) {
      '^IP$' { if (-not $Ip) { $Ip = $value } }
      '^PORT$' { if (-not $Port) { $Port = [int]$value } }
      '^HOST_OS$' { if (-not $HostOs) { $HostOs = $value } }
      '^DIGEST$' { if (-not $Digest) { $Digest = $value } }
      '^CWD$' { if (-not $Cwd) { $Cwd = $value } }
    }
  }
}

if (-not $Ip) { $Ip = '192.168.0.22' }
if (-not $Digest) { $Digest = '69ada40887a2d807f9796aaa5db4874c55e6b3fe0a61190f95986fc4c2596b16' }

$clientExe = Join-Path $scriptDir 'dist/client.exe'
if (-not (Test-Path $clientExe)) { Write-Error "client.exe not found at '$clientExe'"; exit 1 }

$argsList = @($HostOs, $Ip, $Port, '--pass-digest', $Digest)
if ($Cwd) { $argsList += @('--cwd', $Cwd) }
if ($Cmd) { $argsList += @('--cmd', $Cmd) }
elseif ($PsCommand) { $argsList += @('--cmd', "powershell -NoProfile -Command $PsCommand") }
if ($PassThru) { $argsList += $PassThru }

& $clientExe @argsList
exit $LASTEXITCODE
