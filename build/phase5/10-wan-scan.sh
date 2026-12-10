#!/bin/bash
# Phase 5: scan lab-gw01's WAN IP from the home LAN side. Temporary netns "c6wan" on vmbr0 with an unused
# home-LAN address (checked free by ARP scan first), removed on exit. Expected open: 22 (SSH from home LAN), 80 (DNAT).
set -uo pipefail
NS=c6wan IP=${IP:-10.2.126.70} TARGET=10.2.126.60
OUT=$(dirname "$0")/wan-scan-$(date +%F-%H%M)
cleanup() { ip netns del $NS 2>/dev/null; ip link del c6w-host 2>/dev/null; true; }
trap cleanup EXIT
cleanup
nmap -sn -PR -n $IP | grep -q "Host is up" && { echo "$IP is in use - pick another"; exit 1; }
ip netns add $NS
ip link add c6w-host type veth peer name c6w-ns address 02:c6:00:00:00:fb
ip link set c6w-ns netns $NS
ip link set c6w-host master vmbr0 up
X="ip netns exec $NS"
$X ip link set lo up; $X ip link set c6w-ns up
$X ip addr add $IP/25 dev c6w-ns
sleep 2
$X nmap -Pn -n -sS -p- --reason -T4 -oN $OUT-tcp.txt $TARGET | grep -E "^[0-9]+/|Not shown|done"
$X nmap -Pn -n -sU --top-ports 100 --reason -T4 -oN $OUT-udp.txt $TARGET | grep -E "^[0-9]+/|Not shown|done"
