# BUILDING A HOME LAB — TABLE OF CONTENTS

A safe place to practise: the rules of testing, virtual machines and isolated networks on an Apple Silicon Mac, Kali Linux as the attacker machine, vulnerable targets, a small Windows domain, logging with a SIEM, snapshots and resets, containers for quick labs, and practice platforms.

**Before this course:** Python for Security.

## Chapter 1: Why a Lab, and the Rules of Testing

1. Why practise in a lab
2. Computer crime laws and Cambodia's rules in short
3. Written permission
4. Scope and rules of engagement
5. Keeping the lab away from real networks
6. A rules-of-engagement template

## Chapter 2: Virtualization: VirtualBox, VMware, and UTM

1. Hypervisors: type 1 and type 2
2. Virtualisation against emulation
3. UTM on Apple Silicon
4. VirtualBox and VMware Fusion compared
5. Multipass and Lima for Linux VMs
6. Resources: CPU, memory, and disk

## Chapter 3: Planning Lab Networks

1. Host-only, NAT, and bridged networks
2. The lab network plan
3. Addresses and names
4. A small DNS for the lab
5. When the lab may reach the internet

## Chapter 4: Kali Linux as the Attacker Machine

1. What Kali is
2. Installing Kali in UTM
3. First steps: users, updates, and keyboard
4. The tools Kali brings, by category
5. Keeping Kali safe: no shared folders, its own firewall

## Chapter 5: Vulnerable Targets: DVWA, Juice Shop, and Metasploitable

1. What makes a good target
2. Web targets in Docker
3. A Compose file for targets
4. Vulnerable VMs and ARM limits
5. Vulhub and other target collections
6. Never exposing targets

## Chapter 6: A Windows Domain Lab

1. What a domain lab needs
2. Samba and Windows 11 ARM
3. Windows Server labs on x86 or in the cloud
4. Lab users with weak and strong settings
5. Documenting the domain

## Chapter 7: Logging and a SIEM in the Lab

1. Why log the lab
2. Wazuh as a SIEM
3. Installing Wazuh in Docker
4. Agents on Linux and Windows
5. Seeing an attack in the SIEM
6. Security Onion for x86 labs

## Chapter 8: Snapshots, Backups, and Resets

1. Snapshots before every exercise
2. Golden images
3. Backing up the lab
4. Resetting a broken target

## Chapter 9: Containers for Quick Labs

1. Docker for targets
2. Compose files for a lab
3. Isolated container networks
4. Resource limits
5. Cleaning up

## Chapter 10: Practice Platforms and CTFs

1. Online practice platforms
2. Capture the flag events
3. Taking notes and writing up
4. Staying legal and ethical online
