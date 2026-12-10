# Phase 5 step 2 - nmap of lab-gw01 WAN 10.2.126.60 from home-LAN netns c6wan (10.2.126.70), 2026-11-03 UTC

Result: 22/tcp open (SSH from home LAN), 80/tcp open (DNAT to lnx-web01), 443/tcp closed (DNAT to lnx-web01, no listener: RST from lnx-web01, TTL 63), all other TCP filtered; top-100 UDP all open|filtered (no response).

```
# Nmap 7.95 scan initiated Tue Nov  3 13:47:47 2026 as: nmap -Pn -n -sS -p- --reason -T4 -oN /root/c6-build/phase5/wan-scan-2026-11-03-1347-tcp.txt 10.2.126.60
Nmap scan report for 10.2.126.60
Host is up, received arp-response (0.00033s latency).
Not shown: 65532 filtered tcp ports (no-response)
PORT    STATE  SERVICE REASON
22/tcp  open   ssh     syn-ack ttl 64
80/tcp  open   http    syn-ack ttl 63
443/tcp closed https   reset ttl 63
MAC Address: BC:24:11:7D:EE:8B (Proxmox Server Solutions GmbH)

# Nmap done at Tue Nov  3 13:49:15 2026 -- 1 IP address (1 host up) scanned in 87.65 seconds
# Nmap 7.95 scan initiated Tue Nov  3 13:49:15 2026 as: nmap -Pn -n -sU --top-ports 100 --reason -T4 -oN /root/c6-build/phase5/wan-scan-2026-11-03-1347-udp.txt 10.2.126.60
Nmap scan report for 10.2.126.60
Host is up, received arp-response (0.00013s latency).
All 100 scanned ports on 10.2.126.60 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)
MAC Address: BC:24:11:7D:EE:8B (Proxmox Server Solutions GmbH)

# Nmap done at Tue Nov  3 13:49:18 2026 -- 1 IP address (1 host up) scanned in 3.29 seconds
```
