# C6 win-dc01 first logon (runs from the unattend CD while the NIC is still link_down=1).
# Order matters: the Windows Update policy is in place before the network ever comes up.
# Ends with a shutdown - the host waits for "stopped", then sets link_down=0 and starts the VM.
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force C:\c6 | Out-Null
Start-Transcript -Path C:\c6\firstlogon.log -Append
try {
  # 1. Windows Update: no automatic updates (patching is done by the C6 program)
  $au = 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU'
  New-Item -Force $au | Out-Null
  Set-ItemProperty $au -Name NoAutoUpdate -Type DWord -Value 1
  "NoAutoUpdate = $((Get-ItemProperty $au).NoAutoUpdate)"

  # 2. Static IP 10.60.0.31/24, gateway + DNS 10.60.0.1 (only one NIC: e1000e on vmbr60)
  # The NIC is link_down here, and Windows will not apply a static address to a disconnected adapter:
  # New-NetIPAddress throws "Inconsistent parameters PolicyStore PersistentStore and Dhcp Enabled", and netsh exits 0
  # but leaves DHCP on with no address (both seen 2026-11-03). So write the persistent TCP/IP config to the registry;
  # it takes effect at the next boot (this script ends with a shutdown, the host then starts the VM with link up).
  $nic = Get-NetAdapter -Physical | Select-Object -First 1
  $tcp = "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces\$($nic.InterfaceGuid)"
  Set-ItemProperty $tcp -Name EnableDHCP -Type DWord -Value 0
  Set-ItemProperty $tcp -Name IPAddress -Type MultiString -Value @('10.60.0.31')
  Set-ItemProperty $tcp -Name SubnetMask -Type MultiString -Value @('255.255.255.0')
  Set-ItemProperty $tcp -Name DefaultGateway -Type MultiString -Value @('10.60.0.1')
  Set-ItemProperty $tcp -Name DefaultGatewayMetric -Type MultiString -Value @('0')
  Set-ItemProperty $tcp -Name NameServer -Type String -Value '10.60.0.1'
  Disable-NetAdapterBinding -Name $nic.Name -ComponentID ms_tcpip6
  $r = Get-ItemProperty $tcp
  "Registry $tcp : EnableDHCP=$($r.EnableDHCP) IPAddress=$($r.IPAddress) SubnetMask=$($r.SubnetMask) DefaultGateway=$($r.DefaultGateway) NameServer=$($r.NameServer)"
  if ($r.EnableDHCP -ne 0 -or "$($r.IPAddress)" -ne '10.60.0.31' -or "$($r.SubnetMask)" -ne '255.255.255.0' -or "$($r.DefaultGateway)" -ne '10.60.0.1' -or $r.NameServer -ne '10.60.0.1') { throw "static IP not persisted" }
  "NIC $($nic.Name) $($nic.InterfaceDescription) $($nic.MacAddress): 10.60.0.31/24 gw/dns 10.60.0.1"

  # 3. Time from lab-gw01 (Kerberos needs < 5 min skew)
  w32tm /config /manualpeerlist:10.60.0.1 /syncfromflags:manual /reliable:no /update | Out-Null

  # 4. WinRM over HTTPS only (5986, self-signed), reachable from ansible-ctl01 only
  Set-NetConnectionProfile -InterfaceIndex $nic.ifIndex -NetworkCategory Private -ErrorAction SilentlyContinue
  Enable-PSRemoting -SkipNetworkProfileCheck -Force | Out-Null
  # SAN includes an IP entry so Ansible can verify the cert when connecting to 10.60.0.31 (pinned on ansible-ctl01)
  $cert = New-SelfSignedCertificate -Subject 'CN=win-dc01' -TextExtension @('2.5.29.17={text}DNS=win-dc01&DNS=win-dc01.c6.lab&IPAddress=10.60.0.31', '2.5.29.37={text}1.3.6.1.5.5.7.3.1') -CertStoreLocation Cert:\LocalMachine\My -KeyAlgorithm RSA -KeyLength 3072 -NotAfter (Get-Date).AddYears(3)
  Get-ChildItem WSMan:\localhost\Listener | Where-Object { $_.Keys -contains 'Transport=HTTP' } | Remove-Item -Recurse -Force
  New-Item -Path WSMan:\localhost\Listener -Transport HTTPS -Address * -CertificateThumbPrint $cert.Thumbprint -Force | Out-Null
  Set-Item WSMan:\localhost\Service\Auth\Basic $false
  Set-Item WSMan:\localhost\Service\AllowUnencrypted $false
  Get-NetFirewallRule -Name 'WINRM-HTTP-In-TCP*' -ErrorAction SilentlyContinue | Disable-NetFirewallRule
  New-NetFirewallRule -Name C6-WinRM-HTTPS -DisplayName 'C6 WinRM HTTPS from ansible-ctl01' -Direction Inbound -Protocol TCP -LocalPort 5986 -RemoteAddress 10.60.0.11 -Profile Any -Action Allow | Out-Null
  "WinRM HTTPS thumbprint: $($cert.Thumbprint)"
  winrm enumerate winrm/config/listener

  # 5. Record the build we actually got
  $cv = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
  "OSVersion: $([Environment]::OSVersion.VersionString)"
  "Build: $($cv.ProductName) $($cv.EditionID) $($cv.DisplayVersion) $($cv.CurrentBuild).$($cv.UBR)"
  Get-HotFix | Format-Table -AutoSize | Out-String

  # 6. Remove cached unattend files (they contain the base64 Administrator password)
  Remove-Item -Force -ErrorAction SilentlyContinue C:\Windows\Panther\unattend.xml, C:\Windows\Panther\Unattend\unattend.xml, C:\Windows\System32\Sysprep\unattend.xml
  'C6-FIRSTLOGON-OK'
} catch {
  "C6-FIRSTLOGON-FAILED: $_"
  Stop-Transcript; exit 1   # no shutdown -> host sees the VM still running and does NOT bring the link up
}
Stop-Transcript
shutdown /s /t 15 /c "C6 first logon done"
