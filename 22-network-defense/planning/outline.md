# NETWORK DEFENSE AND SECURITY ARCHITECTURE — TABLE OF CONTENTS

Designing and defending networks: secure design, firewalls and next-generation firewalls, segmentation and VLANs, IDS and IPS, secure remote access, zero trust, DNS security, email and web gateways, network access control, device hardening, DDoS protection, and deception.

**Before this course:** All Foundations courses.

## Chapter 1: Secure Network Design

1. Defence in depth for networks
2. Zones and trust boundaries
3. North-south and east-west traffic
4. Reference architectures
5. Documenting a network

## Chapter 2: Firewalls and Next-Generation Firewalls

1. Rule design and ordering
2. Stateful firewalls with nftables
3. OPNsense as a network firewall
4. Application awareness
5. TLS inspection trade-offs
6. Logging firewall decisions
7. Reviewing and cleaning rule sets

## Chapter 3: Segmentation and VLANs

1. Why flat networks fail
2. VLANs and 802.1Q
3. Trunks and native VLANs
4. Inter-VLAN routing and filtering
5. Micro-segmentation
6. Testing segmentation

## Chapter 4: IDS and IPS

1. Signature and anomaly detection
2. Where to place sensors
3. Suricata in IDS mode
4. Writing Suricata rules
5. Tuning noisy rules
6. Suricata in IPS mode
7. Zeek alongside Suricata

## Chapter 5: Secure Remote Access and VPNs

1. Remote access choices
2. WireGuard gateways
3. IPsec gateways in short
4. Bastion hosts and jump boxes
5. MFA for remote access

## Chapter 6: Zero Trust Networks

1. Zero trust principles
2. NIST SP 800-207
3. Identity-aware proxies
4. Device posture
5. Moving from VPN to zero trust
6. A zero trust roadmap

## Chapter 7: DNS Security

1. Protective DNS and filtering
2. DNSSEC
3. Encrypted DNS in organisations
4. Monitoring DNS for tunnelling and malware
5. Securing your own DNS servers

## Chapter 8: Email and Web Gateways

1. Email filtering and sandboxing
2. SPF, DKIM, and DMARC enforcement
3. Web proxies and URL filtering
4. Data leaving through gateways
5. TLS inspection and privacy

## Chapter 9: Network Access Control

1. 802.1X on wired networks
2. RADIUS with FreeRADIUS
3. MAC authentication bypass and its risks
4. Guest and IoT networks
5. Posture checks

## Chapter 10: Hardening Network Devices

1. Management planes
2. Secure protocols and AAA
3. Firmware updates
4. Configuration backups
5. Device benchmarks

## Chapter 11: DDoS Protection

1. Kinds of DDoS
2. Rate limiting and SYN cookies
3. Upstream and CDN protection
4. A DDoS response plan

## Chapter 12: Deception: Honeypots and Canary Tokens

1. Why deception works
2. Low-interaction honeypots
3. OpenCanary
4. Canary tokens
5. Alerting on deception

## Chapter 13: Practical Project: Design and Defend the Lab Network

1. Requirements
2. The design
3. Building it
4. Testing every control
5. The design document
