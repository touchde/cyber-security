## References

The main sources used to write this book, and good places to learn more. Protocols are stable, but tool options and default settings change between versions, so check the manual pages on your own system when something works differently.

### Protocols and standards

- The RFC series — the definitions of the internet's protocols: https://www.rfc-editor.org (for example RFC 791/9293 IP and TCP, RFC 8200 IPv6, RFC 1035 DNS, RFC 9110 HTTP, RFC 8446 TLS 1.3)
- Beej's Guide to Network Programming (sockets, plainly explained): https://beej.us/guide/bgnet/
- IANA port and parameter registries: https://www.iana.org/protocols

### Tools

- `ip`, `ss`, `nft` — the Linux networking manuals: https://man7.org/linux/man-pages/ (or run `man ip`, `man ss`, `man nft`)
- Wireshark and `tshark` documentation: https://www.wireshark.org/docs/
- tcpdump manual and examples: https://www.tcpdump.org
- Nmap Reference Guide: https://nmap.org/book/man.html
- dig / BIND utilities: https://bind9.readthedocs.io
- OpenSSH manual: https://www.openssh.com/manual.html · WireGuard: https://www.wireguard.com

### Security and hardening

- OWASP resources on TLS and HTTP headers: https://owasp.org
- Mozilla SSL Configuration Generator: https://ssl-config.mozilla.org
- CIS Benchmarks (firewalls, services, hardening): https://www.cisecurity.org/cis-benchmarks
- Email authentication — SPF, DKIM, DMARC: https://dmarc.org
- Wi-Fi Alliance on WPA3: https://www.wi-fi.org/discover-wi-fi/security

*All command output in this book was captured from real runs on a Linux lab; addresses, keys, and passwords are from the lab or made up. The Wi-Fi capture is a public sample. Timestamps, random ports, and keys differ on every run.*
