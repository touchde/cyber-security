# Zones on net-gw, by address: the LAN (10.66.0.0/24) may open HTTPS to the DMZ (10.66.1.0/24); nothing else crosses.
flush ruleset
table inet filter {
  chain forward {
    type filter hook forward priority 0; policy drop;
    ct state established,related accept
    ip saddr 10.66.0.0/24 ip daddr 10.66.1.0/24 tcp dport 443 accept
    ip protocol icmp accept
  }
}
