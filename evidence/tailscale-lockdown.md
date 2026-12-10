# Tailscale lockdown for ansible-ctl01 (C6 Phase 5) - APPLIED and verified

Applied 2026-11-03 17:01-17:21 by Ryan (tailnet admin) with rustic-claude; see `/srv/homelab-coord/RUSTIC-UPDATE-2026-11-03-c6.md`.
Verified by spencer-claude 2026-11-04 ~02:10 UTC. Raw output: `evidence/phase5/step7-tailscale-tests.log`.

## What was applied (differs from the 2026-11-03 draft, Ryan's decision)
| Item | Draft | Applied |
|---|---|---|
| Main tailnet grant | (unknown; draft flagged allow-all as blocker) | `src ["autogroup:member"] -> dst ["*"]`; old `* -> *:*` deleted. Tagged devices cannot initiate. |
| Tag | `tag:c6-lab`, owner Ryan's login | `tag:c6-lab`, owner `autogroup:admin` |
| How tagged | re-auth with `--advertise-tags` / one-off auth key | applied from the admin console; no re-auth, no key |
| Who can reach the node | Spencer + Ryan, tcp/22 only | every member device, all ports (`autogroup:member -> *`) |
| Grants with tag:c6-lab as source | none | one, temporary: Pi-hole 100.95.244.57 tcp/udp 53 (to be removed, see below) |

Consequence of "all ports": only sshd listens on the tailnet address (plus tailscaled's own UDP), so the exposure is
OpenSSH with keys, as planned. Other ports answer RST (closed) rather than being dropped by Tailscale.
Do not re-run `tailscale up` with another identity or auth key: that would drop the tag.

## Client settings on ansible-ctl01 (Tailscale 1.104.2)
RouteAll=false (accept-routes off), ExitNodeID="" (no exit node), RunSSH=false (no Tailscale SSH), CorpDNS=false
(accept-dns off, set in Phase 2), AdvertiseRoutes=null, ShieldsUp=false. Already the target values; nothing changed.

## Results
| Check | From | Expected | Result |
|---|---|---|---|
| tcp 22/80/443/8006 to every online peer (11 peers incl. both proxmox nodes, vaultwarden, nas, pihole, jellyfin, nextcloud, Titan, Spencer's MacBook Air, claude VM, iOS) | ansible-ctl01 | blocked | PASS: 44/44 filtered (timeout) |
| ICMP to every online peer | ansible-ctl01 | no reply | 10/11; **Pi-hole replies** (Tailscale allows ping to any peer the node has a grant to; goes away with the DNS grant) |
| Pi-hole tcp/53 | ansible-ctl01 | open while DNS grant exists | open (temporary grant) |
| Offline peer proxmox 100.127.236.88 | ansible-ctl01 | - | skipped (offline) |
| Home LAN 10.2.126.19 / .1 / .24 | ansible-ctl01 | not via tailscale0 | PASS: routed via eth0 -> lab-gw01 (no subnet routes accepted; lab-gw01 firewall decides) |
| DNS | ansible-ctl01 | works without Tailscale | PASS: systemd-resolved uses eth0 10.60.0.1 (lab-gw01) only; tailscale0 has no DNS; ubuntu.com and win-dc01.c6.lab resolve. MagicDNS not used. |
| SSH 100.105.254.76:22 (key, user c6admin) | claude VM 100.64.69.1 (member device, Ryan's login) | allowed | PASS |
| tcp 9999 / 5986 on 100.105.254.76 | claude VM | not exposed | closed (RST): reachable by ACL, nothing listening |
| SSH 100.105.254.76:22 (own key, user c6admin) | Spencer's MacBook Air 100.102.229.42 | allowed | PASS (sshd log: Accepted publickey for c6admin from 100.102.229.42, ED25519 SHA256:vP5LGVhaaYkQQzxcQrp9l6u5idw91Dh6wapUJIBUm7M) |
| lab-gw01 firewall suite after .60 untrust change | host netns | 28/28 | PASS 28/28 (`/root/c6-build/phase5/fw-suite-*-after-untrust.log`) |
| PVE API snapshot create + delete (lnx-web01, c6-lab token) after .60 untrust | ansible-ctl01 | works | PASS (`evidence/phase5/step6-pve-api-snapshot-after-untrust.log`) |

## Follow-ups
- Ryan can delete the `tag:c6-lab -> Pi-hole 53` grant: ansible-ctl01 does not use Tailscale DNS. After that, the Pi-hole ping result above should also become "no reply".
- Mid-December: Ryan removes the node, `tag:c6-lab` and any remaining grant for it.
