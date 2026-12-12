<#
.SYNOPSIS
  Rollback y limpieza del enrolamiento Windows. Idempotente. PowerShell como administrador.
.DESCRIPTION
  Sin -Purge: borra registro, mdm.xml, la regla de firewall y el cliente de enrolamiento.
  Con -Purge: además desinstala el Cloudflare One Client.
  Después, borra el dispositivo en el panel (Team & Resources > Devices) y revoca
  el service token si no lo usa otro nodo.
#>
[CmdletBinding()]
param([switch]$Purge)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Continue'

$WarpCli = 'C:\Program Files\Cloudflare\Cloudflare WARP\warp-cli.exe'
if (Test-Path -LiteralPath $WarpCli) {
  & $WarpCli --accept-tos disconnect 2>$null | Out-Null
  & $WarpCli --accept-tos registration delete 2>$null | Out-Null
}
Remove-Item -LiteralPath 'C:\ProgramData\Cloudflare\mdm.xml' -Force -ErrorAction SilentlyContinue
Get-NetFirewallRule -Name 'AxisHealthFromPeer' -ErrorAction SilentlyContinue | Remove-NetFirewallRule
Remove-Item -LiteralPath 'C:\ProgramData\AxisEnroll' -Recurse -Force -ErrorAction SilentlyContinue
if ($Purge) {
  & winget.exe uninstall --id Cloudflare.Warp -e --silent 2>$null | Out-Null
}
[ordered]@{ step = 'uninstalled'; purge = [bool]$Purge } | ConvertTo-Json -Compress
