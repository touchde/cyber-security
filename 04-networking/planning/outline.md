# NETWORKING FOR SECURITY — TABLE OF CONTENTS

How networks carry data, from Ethernet and IP to DNS and HTTPS, and how to capture, read, filter, and protect that traffic, with the attack that each layer allows and its defence.

**Before this course:** Linux for Security.

## Chapter 1: How the Internet Works

1. Networks and the internet
2. Packets
3. Clients, servers, and protocols
4. Where attackers sit on the path

## Chapter 2: The OSI and TCP/IP Models

1. Layers and why they exist
2. Encapsulation
3. The TCP/IP model
4. Attacks mapped to layers

## Chapter 3: Ethernet, MAC Addresses, and ARP

1. Ethernet frames
2. MAC addresses
3. Switches and the MAC table
4. ARP and ARP spoofing

## Chapter 4: IP Addresses and Subnetting

1. IPv4 addresses
2. Subnet masks and CIDR
3. Calculating subnets
4. Private, public, and special ranges

## Chapter 5: IPv6

1. Addresses and notation
2. Neighbour discovery and SLAAC
3. Dual-stack networks
4. IPv6 blind spots in security

## Chapter 6: TCP and UDP

1. Ports
2. The TCP handshake and connection states
3. UDP
4. Port scans as seen on the wire

## Chapter 7: DNS

1. Names and records
2. Resolution step by step
3. DNS over TLS and HTTPS
4. DNS attacks: spoofing, tunnelling, and takeover

## Chapter 8: HTTP and HTTPS

1. Requests and responses
2. Headers, cookies, and status codes
3. TLS and certificates
4. HTTP/2 and HTTP/3

## Chapter 9: Routing and NAT

1. Routers and routing tables
2. Default gateways
3. NAT and port forwarding
4. Traceroute and path problems

## Chapter 10: Common Services: DHCP, SSH, SMTP, and FTP

1. DHCP and rogue DHCP servers
2. SSH
3. SMTP and email authentication: SPF, DKIM, DMARC
4. FTP, SMB, and other plain-text protocols

## Chapter 11: Capturing Traffic With Wireshark

1. Capturing with tcpdump and Wireshark
2. Capture and display filters
3. Following streams
4. Finding passwords in plain-text traffic

## Chapter 12: Firewalls

1. Stateless and stateful filtering
2. Host firewalls with nftables and ufw
3. Network firewalls and zones
4. Testing firewall rules

## Chapter 13: VPNs and Tunnels

1. Kinds of VPN
2. WireGuard
3. IPsec in short
4. SSH tunnels and pivoting

## Chapter 14: Wi-Fi Basics

1. How Wi-Fi works
2. WPA2 and WPA3
3. Enterprise Wi-Fi
4. Wi-Fi threats in short

## Chapter 15: Practical Project: Map and Analyze a Small Network

1. Planning the work and its scope
2. Discovering hosts and services
3. Capturing and analysing traffic
4. Writing the report
