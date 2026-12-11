# On net-gw: give the LAN one address on the DMZ (masquerade), and forward port 8080 back to net-1.
sudo nft add table ip nat
sudo nft add chain ip nat post '{ type nat hook postrouting priority srcnat; }'
sudo nft add chain ip nat pre '{ type nat hook prerouting priority dstnat; }'
sudo nft add rule ip nat post ip saddr 10.66.0.0/24 oifname eth0 masquerade
sudo nft add rule ip nat pre iifname eth0 tcp dport 8080 dnat to 10.66.0.21:8080
sudo nft add rule ip nat post ip daddr 10.66.0.21 tcp dport 8080 masquerade
