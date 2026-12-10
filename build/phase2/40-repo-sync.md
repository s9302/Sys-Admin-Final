# Sync /root/c6-build -> ansible-ctl01:/opt/c6/build
ansible-ctl01 is only reachable from the home LAN via lab-gw01 (ProxyJump), so the copy is streamed through an admin box:
    ssh root@10.2.126.19 'tar -C /root/c6-build -cf - .' | ssh -J c6admin@10.2.126.60 c6admin@10.60.0.11 'tar -C /opt/c6/build -xf - --no-same-owner'
then commit in /opt/c6. Re-run at the end of every phase.
