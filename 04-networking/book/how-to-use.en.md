## How to Use This Book

This is the fourth course in a cyber security program. It assumes Security Fundamentals, How Computers Work, and Linux for Security, but no networking knowledge beyond them. It has 5 sections, and each builds on the ones before, so read them in order.

Every section follows the same plan: **What You Will Learn** and **Before You Start**; numbered **topics**, one idea each; **Common Mistakes**; and **Summary**, **Check Your Understanding**, and **Practice**, with answers and worked examples.

**This is a hands-on book.** Almost every topic shows a real command and its real output, captured from a small lab of Linux machines on two networks — a LAN and a DMZ joined by a gateway, with a DNS server, a mail server, and a Kali machine. Nothing is hand-typed or invented. You do not need to rebuild that exact lab: a couple of virtual machines, or the home lab from the Home Lab course, is enough to try everything yourself, and the final section walks you through a complete assessment of your own home network.

**How commands are shown.** A command and its output appear together in a dark panel. The part before `$`, such as `dara@net-1:~$`, is the prompt: the user, the machine, and the current directory — you type only what comes after the `$`. Different machines carry different prompts (`net-1` and `kali` on the LAN, `net-2` in the DMZ, `net-gw` the gateway); a bare `$` is a command run from your own computer. Timestamps, random ports, and session keys change on every run, so yours will differ from the book's.

**Work safely.** Scanning, capturing, tunnelling, and changing firewalls are done **only on systems you own or have written permission to test** — your own lab, or your own home network in the final project. Packet capture records other people's data, so treat every capture file as secret and delete it when done. Wi-Fi is special: radio reaches past walls, so the book studies it from a saved capture rather than by touching any live network. Every address, key, and password in the book is from the lab or made up.

**The through-line.** Every concept is tied to attack and defence: ARP and DNS to spoofing and its detection, TCP and ports to scanning, NAT and firewalls to exposure, plain-text protocols to captured passwords, tunnels to pivoting, and Wi-Fi to evil twins — each pointing to the later course that goes deep. The final section brings it all together in one project: map a small network, see what it exposes, and write the short ranked report a professional would.
