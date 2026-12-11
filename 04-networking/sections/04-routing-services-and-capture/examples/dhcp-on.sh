# On net-gw: run a DHCP server on the LAN (no DNS), handing out 10.66.0.100-150.
sudo dnsmasq --interface=eth1 --bind-interfaces --port=0 \
  --dhcp-range=10.66.0.100,10.66.0.150,12h \
  --dhcp-option=3,10.66.0.20 --dhcp-option=6,10.66.0.53
