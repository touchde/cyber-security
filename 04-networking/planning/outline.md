# NETWORKING FOR SECURITY — TABLE OF CONTENTS

How networks carry data, from Ethernet and IP to DNS and HTTPS, and how to capture, read, filter, and protect that traffic, with the attack that each layer allows and its defence.

**Before this course:** Linux for Security.

## Chapter 1: How the Internet Works

1. What a network is
2. From home network to the internet: ISPs, exchanges, and backbones
3. Packets and why data is split
4. Clients, servers, and peers
5. Protocols and standards bodies (IETF, RFCs)
6. Where an attacker can sit on the path

## Chapter 2: The OSI and TCP/IP Models

1. Why layers exist
2. The seven OSI layers
3. The four TCP/IP layers
4. Encapsulation and headers
5. Attacks and defences mapped to layers

## Chapter 3: Ethernet, MAC Addresses, and ARP

1. Ethernet frames
2. MAC addresses and vendors
3. Hubs, switches, and the MAC table
4. Broadcast domains
5. How ARP works
6. ARP spoofing in the lab
7. Defences: static entries, Dynamic ARP Inspection, port security

## Chapter 4: IP Addresses and Subnetting

1. IPv4 addresses in binary
2. Subnet masks and CIDR
3. Network, broadcast, and host addresses
4. Splitting a network into subnets
5. Private, public, and special ranges
6. ICMP and ping

## Chapter 5: IPv6

1. Why IPv6
2. Address notation and shortening
3. Address types: link-local, global, unique local
4. Neighbour discovery and SLAAC
5. Dual-stack networks
6. IPv6 blind spots in firewalls and monitoring

## Chapter 6: TCP and UDP

1. Ports and sockets
2. The TCP header
3. The three-way handshake and teardown
4. Connection states with ss
5. Retransmission and flow control in short
6. UDP and when it is used
7. Port scans as seen on the wire

## Chapter 7: DNS

1. Names, zones, and the hierarchy
2. Record types: A, AAAA, CNAME, MX, TXT, NS, PTR
3. Recursive and authoritative servers
4. Resolution step by step with dig +trace
5. Caching and TTLs
6. DNS over TLS and HTTPS
7. DNS spoofing and cache poisoning
8. DNS tunnelling
9. Dangling records and subdomain takeover

## Chapter 8: HTTP and HTTPS

1. Requests and responses
2. Methods and status codes
3. Headers and cookies
4. TLS: what it protects
5. Certificates and chains in short
6. HTTP/2 and HTTP/3
7. Proxies and what they see

## Chapter 9: Routing and NAT

1. Routers and routing tables
2. Default gateways
3. Static and dynamic routing in short
4. NAT and port forwarding
5. Traceroute and path problems

## Chapter 10: Common Services: DHCP, SSH, SMTP, and FTP

1. DHCP leases step by step
2. Rogue DHCP servers and DHCP snooping
3. SSH: keys, fingerprints, and trust on first use
4. SMTP and how email travels
5. SPF, DKIM, and DMARC
6. FTP, Telnet, and other plain-text protocols
7. SMB and file sharing in short
8. NTP and why time matters

## Chapter 11: Capturing Traffic With Wireshark

1. Where you can capture
2. tcpdump basics
3. Wireshark's interface
4. Capture filters
5. Display filters
6. Following streams
7. Finding passwords in plain-text traffic
8. Saving and sharing captures safely

## Chapter 12: Firewalls

1. What a firewall decides
2. Stateless and stateful filtering
3. nftables on Linux
4. ufw as a front end
5. Network firewalls and zones
6. Testing firewall rules

## Chapter 13: VPNs and Tunnels

1. Why tunnel
2. Site-to-site and remote-access VPNs
3. WireGuard step by step
4. IPsec in short
5. SSH local, remote, and dynamic tunnels
6. Pivoting and how defenders spot it

## Chapter 14: Wi-Fi Basics

1. Radio, channels, and bands
2. Access points, SSIDs, and frames
3. WPA2 and the four-way handshake
4. WPA3 and SAE
5. Enterprise Wi-Fi and 802.1X
6. Wi-Fi threats in short

## Chapter 15: Practical Project: Map and Analyze a Small Network

1. Writing the scope
2. Discovering hosts
3. Identifying services
4. Capturing and analysing traffic
5. Writing the report
