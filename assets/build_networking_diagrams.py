"""Diagrams for Networking for Security (04-networking). Indigo + cyan palette, Sora + Red Hat Mono.

    python3 assets/build_networking_diagrams.py

SVGs are written to assets/diagrams/04-networking/ and embedded from lessons as
![alt](../../../../assets/diagrams/04-networking/<name>.svg).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from diagram_kit import Kit  # noqa: E402

kit = Kit(folder="04-networking", primary="#1F5F8B", tint="#EAF4F8", ink="#13283A", muted="#556677", line="#CBD8E1",
          sans="'IBM Plex Sans', sans-serif", mono="'IBM Plex Mono', monospace", accent="#27B6C9")
IND, DARK, PALE, RED, REDPALE = "#1F5F8B", "#13283A", "#EAF4F8", "#B42318", "#FDECEA"


def label(x, y, s, size=16, color=None, weight=400, anchor="middle"):
    return kit.text(x, y, s, size, color or kit.muted, weight, anchor)


def journey():
    items = [("Your browser", "asks for a page"), ("Home router", "first hop out"), ("Your ISP", "your provider's network"),
             ("The backbone", "big links between ISPs"), ("Server's network", "the site's provider"),
             ("Web server", "sends the page back")]
    body, bottom = kit.steps(items, 130, fills=[PALE] * 6, w=300, h=96, x0=40, gap=60, drop=60)
    body += label(40, bottom + 40, "The reply travels back the same way, in small packets, often by a different path.", 17,
                  anchor="start")
    kit.svg("journey", 1100, bottom + 70, "The journey of one web request",
            "many networks, owned by different companies, pass your packets along", body)


def layers():
    body = []
    osi = ["7 Application", "6 Presentation", "5 Session", "4 Transport", "3 Network", "2 Data Link", "1 Physical"]
    row, gap, top = 50, 8, 150
    body.append(label(240, 132, "OSI model (7 layers)", 18, kit.ink, 700))
    body.append(label(760, 132, "TCP/IP model (4 layers)", 18, kit.ink, 700))
    for i, name in enumerate(osi):
        body.append(kit.node(60, top + i * (row + gap), 360, row, name, fill=PALE, stroke=IND))
    tcpip = [(0, 3, "Application", "HTTP, DNS, SSH"), (3, 1, "Transport", "TCP, UDP"), (4, 1, "Internet", "IP"),
             (5, 2, "Link", "Ethernet, Wi-Fi")]
    for start, span, name, sub in tcpip:
        y = top + start * (row + gap)
        h = span * row + (span - 1) * gap
        if span == 1:
            body.append(kit.node(580, y, 360, h, f"{name}: {sub}", fill="#FFFFFF", stroke=IND))
        else:
            body.append(kit.node(580, y, 360, h, name, sub, fill="#FFFFFF", stroke=IND))
        body.append(f'<line x1="420" y1="{y + h / 2}" x2="580" y2="{y + h / 2}" stroke="{kit.line}" stroke-width="2.5"/>')
    end = top + 7 * (row + gap)
    kit.svg("layers", 1000, end + 30, "Two models of the same thing",
            "each layer does one job and uses the layer below it", "".join(body))


def encapsulation():
    body = []
    boxes = [(60, 130, 880, 250, "Ethernet frame: MAC addresses (layer 2)", "#FFFFFF"),
             (100, 180, 800, 180, "IP packet: IP addresses (layer 3)", PALE),
             (140, 230, 720, 110, "TCP segment: ports (layer 4)", "#FFFFFF")]
    for x, y, w, h, text, fill in boxes:
        body.append(kit.box(x, y, w, h, fill=fill, stroke=IND))
        body.append(label(x + 16, y + 30, text, 17, kit.ink, 700, "start"))
    body.append(kit.box(180, 275, 640, 50, fill=DARK, stroke=DARK))
    body.append(kit.text(500, 307, "HTTP data:  GET /index.html  (layer 7)", 18, "#FFFFFF", 700, mono=True))
    body.append(label(60, 420, "Each layer wraps the data from the layer above with its own header, like envelopes inside envelopes.",
                      16, anchor="start"))
    kit.svg("encapsulation", 1000, 450, "Encapsulation",
            "a web request, wrapped layer by layer before it leaves the machine", "".join(body))


def arp():
    body = []
    body.append(kit.node(40, 150, 280, 80, "Laptop", "10.0.0.5", fill=PALE, stroke=IND))
    body.append(kit.node(680, 150, 280, 80, "Router", "10.0.0.1", fill=PALE, stroke=IND))
    body.append(kit.arrow(330, 175, 670, 175))
    body.append(label(500, 163, "1. Who has 10.0.0.1? (sent to everyone)", 15, kit.ink, 600))
    body.append(kit.arrow(670, 212, 330, 212))
    body.append(label(500, 238, "2. 10.0.0.1 is at 52:54:00:12:35:02", 15, kit.ink, 600))
    body.append(kit.node(380, 320, 280, 80, "Attacker on the same LAN", "replies without being asked", fill=REDPALE, stroke=RED))
    body.append(f'<line x1="380" y1="340" x2="240" y2="236" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 5" marker-end="url(#head)"/>')
    body.append(label(40, 350, "3. Spoofed reply:", 15, RED, 700, "start"))
    body.append(label(40, 374, "\"10.0.0.1 is at MY MAC\"", 15, RED, 400, "start"))
    body.append(label(40, 440, "If the laptop believes the fake reply, its traffic goes to the attacker first (ARP spoofing).", 16,
                      anchor="start"))
    kit.svg("arp", 1000, 470, "ARP, and ARP spoofing", "how a device finds the MAC address for an IP on the local network",
            "".join(body))


def subnet():
    body = []
    octets = ["192", "168", "1", "37"]
    for i, o in enumerate(octets):
        x = 140 + i * 180
        net = i < 3
        body.append(kit.box(x, 150, 160, 80, fill=PALE if net else "#FFFFFF", stroke=IND if net else kit.muted))
        body.append(kit.text(x + 80, 203, o, 34, IND if net else kit.ink, 700, mono=True))
        if i < 3:
            body.append(kit.text(x + 170, 203, ".", 34, kit.ink, 700, mono=True))
    body.append(f'<path d="M140,245 L140,260 L640,260 L640,245" fill="none" stroke="{IND}" stroke-width="2.5"/>')
    body.append(label(390, 292, "network part (first 24 bits)", 18, kit.ink, 700))
    body.append(label(390, 318, "which street", 16))
    body.append(f'<path d="M680,245 L680,260 L840,260 L840,245" fill="none" stroke="{kit.muted}" stroke-width="2.5"/>')
    body.append(label(760, 292, "host part", 18, kit.ink, 700))
    body.append(label(760, 318, "which house", 16))
    body.append(label(140, 380, "192.168.1.37/24  ·  mask 255.255.255.0  ·  254 usable host addresses on this network", 17,
                      kit.ink, 600, "start"))
    kit.svg("subnet", 1000, 410, "Network and host parts", "the /24 says how many bits name the network", "".join(body))


def tcp_handshake():
    body = []
    body.append(kit.node(150, 120, 200, 60, "Client", fill=DARK, color="#FFFFFF"))
    body.append(kit.node(650, 120, 200, 60, "Server", fill=DARK, color="#FFFFFF"))
    for x in (250, 750):
        body.append(f'<line x1="{x}" y1="180" x2="{x}" y2="460" stroke="{kit.line}" stroke-width="3"/>')
    steps = [(220, True, "1. SYN  (\"can we talk?\")"), (290, False, "2. SYN-ACK  (\"yes, can you hear me?\")"),
             (360, True, "3. ACK  (\"yes\") — connection open"), (430, True, "4. data flows both ways")]
    for y, right, text in steps:
        body.append(kit.arrow(256, y, 744, y) if right else kit.arrow(744, y, 256, y))
        body.append(label(500, y - 12, text, 16, kit.ink, 600))
    kit.svg("tcp-handshake", 1000, 490, "The TCP three-way handshake", "before any data, TCP sets up a connection",
            "".join(body))


def dns_lookup():
    items = [("Your computer", "\"where is example.com?\""), ("Resolver", "checks its cache first"),
             ("Root server", "\"ask the .com servers\""), (".com server", "\"ask example.com's server\""),
             ("Authoritative", "\"104.20.23.154\""), ("Answer", "cached, then returned")]
    body, bottom = kit.steps(items, 130, fills=[PALE] * 6, w=300, h=96, x0=40, gap=60, drop=60)
    body += label(40, bottom + 40, "Usually the resolver already has the answer cached, so steps 3–5 are skipped.", 17,
                  anchor="start")
    kit.svg("dns-lookup", 1100, bottom + 70, "A DNS lookup", "how a name becomes an IP address", body)


def nat():
    body = []
    for i, ip in enumerate(["192.168.1.10", "192.168.1.11", "192.168.1.12"]):
        y = 130 + i * 100
        body.append(kit.node(40, y, 260, 70, ["Laptop", "Phone", "TV"][i], ip, fill=PALE, stroke=IND))
        body.append(kit.arrow(302, y + 35, 396, 270))
    body.append(kit.node(400, 220, 260, 100, "Router (NAT)", "public 203.0.113.7", fill=DARK, color="#FFFFFF",
                         sub_color="#BFF0F7"))
    body.append(kit.arrow(662, 270, 756, 270))
    body.append(kit.node(760, 220, 200, 100, "Web server", "sees only 203.0.113.7", fill="#FFFFFF", stroke=IND))
    body.append(label(40, 420, "The router rewrites each private source address to its one public address, and remembers who",
                      16, anchor="start"))
    body.append(label(40, 444, "asked, so replies go back to the right device.", 16, anchor="start"))
    kit.svg("nat", 1000, 470, "NAT: many devices, one public address", "network address translation at a home router",
            "".join(body))


def firewall_rules():
    body = []
    body.append(kit.node(40, 130, 220, 80, "Packet", "to port 3306", fill=DARK, color="#FFFFFF", sub_color="#BFF0F7"))
    body.append(kit.arrow(262, 170, 296, 170))
    rules = [("1. ALLOW tcp/22 from 10.0.0.0/24", "no match", "#FFFFFF", IND),
             ("2. ALLOW tcp/80", "no match", "#FFFFFF", IND),
             ("3. ALLOW tcp/443", "no match", "#FFFFFF", IND),
             ("4. DENY everything else", "match: packet dropped", REDPALE, RED)]
    for i, (t, s, fill, stroke) in enumerate(rules):
        y = 130 + i * 84
        body.append(kit.node(300, y, 600, 66, t, s, fill=fill, stroke=stroke))
        if i:
            body.append(kit.arrow(600, y - 14, 600, y - 2))
    body.append(label(40, 500, "Rules are checked from the top; the first rule that matches decides. The last rule is the default.",
                      16, anchor="start"))
    kit.svg("firewall-rules", 1000, 530, "Firewall rules, checked in order", "default deny: anything not allowed is dropped",
            "".join(body))


def vpn_tunnel():
    body = []
    body.append(kit.node(40, 180, 200, 80, "Your laptop", fill=PALE, stroke=IND))
    body.append(kit.box(240, 195, 320, 50, fill=DARK, stroke=DARK))
    body.append(kit.text(400, 227, "encrypted tunnel", 18, "#FFFFFF", 700))
    body.append(label(400, 168, "café Wi-Fi and the ISP see only scrambled data", 15, kit.ink, 600))
    body.append(kit.node(560, 180, 200, 80, "VPN server", fill=PALE, stroke=IND))
    body.append(kit.arrow(762, 220, 796, 220))
    body.append(kit.node(800, 180, 170, 80, "Website", fill="#FFFFFF", stroke=IND))
    body.append(label(40, 320, "After the tunnel ends, traffic is normal again: the VPN provider can see it, so your trust moves to them.",
                      16, anchor="start"))
    kit.svg("vpn-tunnel", 1000, 350, "A VPN tunnel", "everything between your laptop and the VPN server is encrypted",
            "".join(body))


def evil_twin():
    body = []
    body.append(kit.node(40, 220, 240, 90, "Your phone", "joins \"CafeWiFi\"", fill=PALE, stroke=IND))
    body.append(kit.node(680, 130, 280, 80, "Real access point", "SSID: CafeWiFi", fill="#FFFFFF", stroke=IND))
    body.append(kit.node(680, 310, 280, 80, "Attacker's evil twin", "SSID: CafeWiFi (stronger)", fill=REDPALE, stroke=RED))
    body.append(kit.arrow(282, 250, 676, 170))
    body.append(label(470, 192, "the real network", 15))
    body.append(f'<line x1="282" y1="285" x2="676" y2="350" stroke="{RED}" stroke-width="3" marker-end="url(#head)"/>')
    body.append(label(470, 410, "joins the twin: the attacker sits in the middle", 15, RED, 700))
    body.append(label(40, 460, "Same name, stronger signal. Defend with WPA3/WPA2-Enterprise, HTTPS, a VPN, and forgetting open networks.",
                      16, anchor="start"))
    kit.svg("evil-twin", 1000, 490, "An evil-twin access point", "a fake Wi-Fi network with the same name as the real one",
            "".join(body))


if __name__ == "__main__":
    for f in (journey, layers, encapsulation, arp, subnet, tcp_handshake, dns_lookup, nat, firewall_rules, vpn_tunnel, evil_twin):
        f()
    print("wrote 11 networking diagrams to assets/diagrams/04-networking/")
