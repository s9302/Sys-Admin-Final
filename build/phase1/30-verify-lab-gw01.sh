#!/bin/bash
# Phase 1 verification: temporary netns "c6test" plugged into vmbr60 acting as a lab client.
# Tests every lab-gw01 firewall rule from the lab side, then removes itself.
set -uo pipefail
NS=c6test
cleanup() { ip netns del $NS 2>/dev/null; ip link del c6t-host 2>/dev/null; rm -rf /etc/netns/$NS; true; }
trap cleanup EXIT
cleanup
ip netns add $NS
mkdir -p /etc/netns/$NS; echo "nameserver 10.60.0.1" > /etc/netns/$NS/resolv.conf   # lab clients resolve via lab-gw01
ip link add c6t-host type veth peer name c6t-ns address 02:c6:00:00:00:fa   # fixed MAC so lab-gw01 ARP cache stays valid between runs
ip link set c6t-ns netns $NS
ip link set c6t-host master vmbr60 up
X="ip netns exec $NS"
$X ip link set lo up; $X ip link set c6t-ns up
$X ip addr add 10.60.0.250/24 dev c6t-ns      # generic lab client
# impersonate lnx-web01 (DNAT target) only while the real VM 622 does not exist
qm status 622 >/dev/null 2>&1 && FAKE22=0 || { FAKE22=1; $X ip addr add 10.60.0.22/24 dev c6t-ns; }
$X ip route add default via 10.60.0.1 src 10.60.0.250
sleep 2
pass=0; fail=0
G611() { qm guest exec 611 --timeout 15 -- "$@" 2>/dev/null | python3 -c "import json,sys;sys.exit(json.load(sys.stdin).get('exitcode',1))"; }
t() { # t <expect:ALLOW|BLOCK> <desc> <cmd...>
  local exp=$1 desc=$2; shift 2
  if declare -F "$1" >/dev/null; then run=("$@"); else run=(timeout 6 "$@"); fi   # functions carry their own timeout
  if "${run[@]}" >/dev/null 2>&1; then got=ALLOW; else got=BLOCK; fi
  if [ $got = $exp ]; then r=PASS; pass=$((pass+1)); else r=FAIL; fail=$((fail+1)); fi
  printf "%-4s %-6s %s\n" $r $got "$desc"
}
t ALLOW "DNS via lab-gw01 (dig @10.60.0.1 ubuntu.com)"        $X dig +time=3 +tries=1 +short @10.60.0.1 ubuntu.com A
t ALLOW "Internet DNS direct (dig @1.1.1.1)"                  $X dig +time=3 +tries=1 @1.1.1.1 ubuntu.com
t ALLOW "Internet HTTP 80 (archive.ubuntu.com)"               $X curl -sf -o /dev/null http://archive.ubuntu.com/ubuntu/
t ALLOW "Internet HTTPS 443 (packages.wazuh.com)"             $X curl -s -o /dev/null https://packages.wazuh.com/
t ALLOW "Wazuh manager 10.2.126.24:1514"                      $X nc -z -w4 10.2.126.24 1514
t ALLOW "Wazuh manager 10.2.126.24:1515"                      $X nc -z -w4 10.2.126.24 1515
t BLOCK "Wazuh dashboard 10.2.126.24:443"                     $X nc -z -w4 10.2.126.24 443
t BLOCK "Proxmox UI 10.2.126.19:8006"                         $X nc -z -w4 10.2.126.19 8006
t BLOCK "Proxmox SSH 10.2.126.19:22"                          $X nc -z -w4 10.2.126.19 22
t BLOCK "Home router 10.2.126.1:80"                           $X nc -z -w4 10.2.126.1 80
t BLOCK "Home DNS direct 10.8.0.19:53"                        $X dig +time=3 +tries=1 @10.8.0.19 ubuntu.com
t BLOCK "Claude VM 10.2.126.54:22"                            $X nc -z -w4 10.2.126.54 22
t BLOCK "Ping home gateway 10.2.126.1"                        $X ping -c1 -W3 10.2.126.1
t BLOCK "192.168.1.1:80 (RFC1918)"                            $X nc -z -w4 192.168.1.1 80
t BLOCK "Tailscale 100.84.10.101:22 (CGNAT)"                  $X nc -z -w4 100.84.10.101 22
t BLOCK "Internet SSH github.com:22 (not 80/443/53)"          $X nc -z -w4 github.com 22
t BLOCK "SSH to lab-gw01 from 10.60.0.250"                    $X nc -z -w4 -s 10.60.0.250 10.60.0.1 22
t ALLOW "SSH to lab-gw01 from real ansible-ctl01 (10.60.0.11)" G611 nc -z -w4 10.60.0.1 22
t ALLOW "Proxmox API 10.2.126.19:8006 from real ansible-ctl01"  G611 nc -z -w4 10.2.126.19 8006
t BLOCK "Proxmox SSH 10.2.126.19:22 from real ansible-ctl01"   G611 nc -z -w4 10.2.126.19 22
t BLOCK "Wazuh dashboard :443 from real ansible-ctl01"         G611 nc -z -w4 10.2.126.24 443
t ALLOW "Wazuh indexer :9200 from real ansible-ctl01 (Phase 5; needs VM 140 proxy)" G611 nc -z -w4 10.2.126.24 9200
t BLOCK "Wazuh indexer :9300 (transport) from real ansible-ctl01" G611 nc -z -w4 10.2.126.24 9300
t ALLOW "Hairpin 10.2.126.60:80 -> lnx-web01 page from real ansible-ctl01 (Phase 7)" G611 sh -c "curl -s -m 5 http://10.2.126.60/ | grep -q \"Host: lnx-web01\""
t BLOCK "Hairpin 10.2.126.60:80 from 10.60.0.250 (ansible-ctl01 only)" $X curl -s -m 4 -o /dev/null http://10.2.126.60/
t BLOCK "Wazuh indexer :9200 from 10.60.0.250"                  $X nc -z -w4 10.2.126.24 9200
t ALLOW "NTP from lab-gw01 (10.60.0.1:123, synced server)"     $X python3 -c "import socket,sys;s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);s.settimeout(4);s.sendto(b'\x23'+47*b'\0',('10.60.0.1',123));d=s.recv(48);sys.exit(0 if len(d)==48 and d[0]>>6!=3 else 1)"
t BLOCK "Internet NTP direct (pool.ntp.org:123)"               $X python3 -c "import socket;s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);s.settimeout(4);s.sendto(b'\x23'+47*b'\0',('pool.ntp.org',123));s.recv(48)"
if [ $FAKE22 = 1 ]; then
# DNAT: listener on .22:80 inside netns, probe WAN 10.2.126.60:80 from home LAN (host)
$X python3 -c "import http.server,socketserver,socket
class S(socketserver.TCPServer): allow_reuse_address=True
S((\"10.60.0.22\",80),http.server.SimpleHTTPRequestHandler).handle_request()" >/dev/null 2>&1 &
sleep 1
t ALLOW "DNAT home LAN -> 10.2.126.60:80 -> 10.60.0.22:80"    curl -sf -o /dev/null http://10.2.126.60/
else
t ALLOW "DNAT home LAN -> 10.2.126.60:80 -> real lnx-web01"    curl -s -o /dev/null --max-time 5 http://10.2.126.60/
fi
t BLOCK "DNAT not on other ports (10.2.126.60:8080)"          nc -z -w4 10.2.126.60 8080
echo "RESULT: $pass passed, $fail failed"
