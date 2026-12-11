# A stateful host firewall for net-1: default-deny inbound, keep replies, allow HTTPS and LAN-only SSH.
flush ruleset
table inet filter {
  chain input {
    type filter hook input priority 0; policy drop;
    ct state established,related accept
    iif "lo" accept
    ip protocol icmp accept
    tcp dport 443 ct state new accept
    ip saddr 10.66.0.0/24 tcp dport 22 ct state new accept
  }
}
