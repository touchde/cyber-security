# Section 3: DNS and HTTP

> Covers chapters 7 (DNS) and 8 (HTTP and HTTPS) in the [outline](../../../planning/outline.md).

## What You Will Learn

- How names become addresses: zones, the hierarchy, record types, and recursive vs authoritative servers.
- How a lookup walks the tree, how caching and TTLs work, and how DNS can be encrypted (DoT and DoH).
- The main DNS attacks — spoofing, cache poisoning, tunnelling, and subdomain takeover — and their defences.
- How HTTP requests and responses are built: methods, status codes, headers, and cookies.
- What TLS protects, how certificates and chains work, and what HTTPS does **not** protect.

## Before You Start

This lesson sits at the application layer (OSI 7), on top of the transport layer from Section 2. Most commands run against the lab's own DNS server (`10.66.0.53`, authoritative for the made-up domain `acme.example`) and a small web server on `net-1`. Two commands that need the real public DNS tree run on the Mac instead, because the lab has no internet.

**Ethics.** Everything here is done against **your own lab or public test services**. Querying, capturing, or tampering with someone else's DNS or web traffic is an attack. `acme.example` and every record, cookie, and certificate below are made up for the lab.

---

## 1. Names, Zones, and the Hierarchy

Computers connect using IP addresses (Section 2), but people remember names. The **Domain Name System (DNS)** is the internet's phone book: it turns a name into the address needed to connect. The lab's server answers for `acme.example`:

```console
dara@net-1:~$ dig +noall +answer @10.66.0.53 acme.example A
acme.example.		300	IN	A	10.66.0.21
```

Almost every connection starts with a DNS question — before a browser opens a page, before an app reaches its server, before email is delivered. That makes DNS one of the most important services to protect: **if an attacker controls the answer, they control where you connect**, even if you typed the right name.

No single server knows every name. DNS is a tree, read right to left: the **root** (`.`), then **top-level domains** (`.com`, `.org`, the country code `.kh`), then **second-level domains** (`acme` in `acme.example`), then **subdomains** (`www.acme.example`), chosen by the domain's owner. Each level **delegates** to the next. A **zone** is the slice of the tree one server is responsible for — here, the whole of `acme.example`.

## 2. Record Types: A, AAAA, CNAME, MX, TXT, NS, PTR

A zone holds several kinds of **records**, each answering a different question. Querying the lab's zone:

```console
dara@net-1:~$ dig +noall +answer @10.66.0.53 www.acme.example CNAME
www.acme.example.	300	IN	CNAME	acme.example.
dara@net-1:~$ dig +noall +answer @10.66.0.53 net-1.acme.example AAAA
net-1.acme.example.	300	IN	AAAA	fd66::21
dara@net-1:~$ dig +noall +answer @10.66.0.53 acme.example MX
acme.example.		300	IN	MX	10 mail.acme.example.
dara@net-1:~$ dig +noall +answer @10.66.0.53 acme.example NS
acme.example.		300	IN	NS	ns1.acme.example.
dara@net-1:~$ dig +noall +answer @10.66.0.53 acme.example TXT
acme.example.		300	IN	TXT	"v=spf1 ip4:10.66.0.25 -all"
dara@net-1:~$ dig +noall +answer @10.66.0.53 _dmarc.acme.example TXT
_dmarc.acme.example.	300	IN	TXT	"v=DMARC1; p=reject; rua=mailto:dmarc@acme.example"
```

| Type      | Holds                                        | Here                               |
| --------- | -------------------------------------------- | ---------------------------------- |
| **A**     | An IPv4 address                              | `acme.example → 10.66.0.21`        |
| **AAAA**  | An IPv6 address                              | `net-1.acme.example → fd66::21`    |
| **CNAME** | An alias to another name                     | `www.acme.example → acme.example.` |
| **MX**    | Mail servers, with a priority                | `10 mail.acme.example.`            |
| **NS**    | The zone's authoritative name servers        | `ns1.acme.example.`                |
| **TXT**   | Free text: email policy (SPF, DMARC), proofs | `"v=spf1 ip4:10.66.0.25 -all"`     |
| **PTR**   | Reverse lookup: address → name               | (served from a reverse zone)       |

The TXT records are a security policy in plain sight: **SPF** (`v=spf1 … -all`) says which servers may send email as `acme.example`, and **DMARC** (`p=reject`) tells receivers to reject mail that fails — both defences against email spoofing (Social Engineering, course 16). Every record carries a **TTL** (here `300` seconds): how long others may cache it.

## 3. Recursive and Authoritative Servers

Two kinds of server do different jobs. An **authoritative** server holds a zone's real records — the lab's `10.66.0.53` is authoritative for `acme.example`. A **recursive resolver** (your router, your ISP, or a public one such as `1.1.1.1`) is the one your computer actually asks; it walks the tree on your behalf and caches the result. The authoritative answer is marked with the **`aa`** flag:

```console
dara@net-1:~$ dig @10.66.0.53 acme.example | grep -E "flags:|SERVER:"
;; flags: qr aa rd; QUERY: 1, ANSWER: 1, AUTHORITY: 1, ADDITIONAL: 1
; EDNS: version: 0, flags:; udp: 1232
;; SERVER: 10.66.0.53#53(10.66.0.53) (UDP)
```

`flags: qr aa rd` — `aa` means "authoritative answer", straight from the zone's own server, and `SERVER: 10.66.0.53` confirms who replied. A resolver's cached answer would **not** carry `aa`. For security the split matters: you harden your own authoritative servers, but you also choose which resolver your machines trust, because that resolver sees every name you look up and decides every answer.

## 4. Resolution Step by Step with dig +trace

Your computer does not walk the tree itself — it asks a resolver, which does the work:

![A DNS lookup: the computer asks the resolver; the resolver asks a root server, which points to the TLD servers, which point to the authoritative server, which gives the answer; the answer is cached and returned.](../../../../assets/diagrams/04-networking/dns-lookup.svg)

`dig +trace` makes `dig` do that walk itself, so each hand-off is visible. Run on the Mac (the lab is offline), trimmed to the line that ends each step:

```console
$ dig +trace +nodnssec example.com | grep "Received" | tail -n +2
;; Received 836 bytes from 192.58.128.30#53(j.root-servers.net) in 39 ms
;; Received 359 bytes from 192.54.112.30#53(h.gtld-servers.net) in 54 ms
;; Received 72 bytes from 162.159.44.228#53(elliott.ns.cloudflare.com) in 57 ms
```

From a **root** server (which refers to `.com`), to a **`.com`** server (`gtld-servers.net`, which refers to the domain's name servers), to the **authoritative** server, which gives the final answer — three hand-offs down the tree. When a name does not exist, the answer is `NXDOMAIN` ("non-existent domain").

## 5. Caching and TTLs

Walking the whole tree for every lookup would be slow, so answers are **cached**. Each record's **TTL** is how many seconds a resolver may keep it before asking again — the `300` on every lab record above. A short TTL means changes take effect quickly but resolvers ask more often; a long TTL is efficient but slow to update. TTLs matter in two security moments: during an incident you may lower a TTL before moving a service so the change propagates fast, and a **poisoned** cache entry (next topics) is believed until its TTL expires, so a long TTL makes a successful spoof last longer.

## 6. DNS over TLS and HTTPS

Classic DNS travels in **plain text over UDP** (you saw the query on the wire in Section 2), so anyone on the path can see — and change — which names you look up. Two protocols encrypt it: **DNS over TLS (DoT)** on port 853, and **DNS over HTTPS (DoH)**, which hides lookups inside ordinary HTTPS on port 443. A DoH query is just an HTTPS request:

```console
$ curl -s -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=example.com&type=A'
{"Status":0,"TC":false,"RD":true,"RA":true,"AD":true,"CD":false,"Question":[{"name":"example.com","type":1}],"Answer":[{"name":"example.com","type":1,"TTL":137,"data":"172.66.147.243"},{"name":"example.com","type":1,"TTL":137,"data":"104.20.23.154"}]}
```

The answer comes back as JSON over an encrypted connection — an eavesdropper sees only HTTPS to a resolver, not the name asked. Encrypted DNS protects users' privacy and stops on-path tampering; for defenders it is double-edged, because it also hides lookups from the network monitoring that would otherwise spot malware (topic 8), which is why organisations often run their **own** DoH/DoT resolver rather than blocking it.

## 7. DNS Spoofing and Cache Poisoning

Classic DNS has no signatures: answers are not authenticated, so a forged reply that arrives first and matches the query can be believed. In **DNS spoofing**, an attacker on the path answers a query with a fake address. In **cache poisoning**, that fake answer is accepted by a *resolver* and cached, so it is served to **everyone** who uses that resolver until the TTL expires.

| Attack                   | What happens                                                    | Defence                                                        |
| ------------------------ | --------------------------------------------------------------- | -------------------------------------------------------------- |
| **Spoofing / poisoning** | A fake answer is accepted (and cached), redirecting victims     | **DNSSEC** (signed records), random query IDs and source ports |
| **Local DNS hijacking**  | Malware or a hacked router changes which resolver a device uses | Router security, endpoint protection, check DNS settings       |
| **Domain hijacking**     | The registrar account is taken over and NS records changed      | MFA and a registrar lock on the domain                         |
| **Lookalike domains**    | `acme-login.example` registered for phishing                    | Monitor new lookalike registrations; user training             |

HTTPS (topics 13–14) limits the damage: even if DNS sends you to the wrong server, that server cannot show a valid certificate for the real name, so your browser warns you — defence at two layers at once.

## 8. DNS Tunnelling

Because DNS is almost always allowed out of a network, malware abuses it to carry data: it encodes bytes into long subdomain labels and sends them as queries to a domain it controls, reading replies back the same way. This is **DNS tunnelling**, used for both command-and-control and data theft. Captured in the lab, the queries are unmistakable:

```console
dara@net-1:~$ tcpdump -n -r /tmp/tun.pcap 2>/dev/null | grep -o "A? .*tunnel.acme.example" | head -2
A? mfrgg2ltmvzxiidsmvzxiicunbss43ddoqxq.tunnel.acme.example
A? mjqxgzjtgi2dsmrsha4tombv.tunnel.acme.example
```

Those are not real host names — they are base32-encoded data smuggled inside `tunnel.acme.example`. The defence is **monitoring**: very long names, high-entropy (random-looking) labels, and one machine sending a flood of queries to a single domain all stand out in DNS logs, which is why DNS is a core data source for a SOC (course 26).

## 9. Dangling Records and Subdomain Takeover

A **dangling record** is a DNS entry that points at a resource that no longer exists — for example a `CNAME` from `old-app.acme.example` to a cloud host that was decommissioned. If someone else can claim that cloud host's name, they inherit the subdomain: visitors to `old-app.acme.example` reach the attacker's content, on the organisation's own trusted name. This is **subdomain takeover**. The defences are housekeeping: keep an inventory of DNS records, remove entries when you retire the thing they point to, and monitor for records that resolve to unclaimed resources. Attackers enumerate an organisation's subdomains looking for exactly these forgotten entries (OSINT, course 10).

## 10. Requests and Responses

**HTTP** (Hypertext Transfer Protocol) is the language of the web: the client sends a **request**, the server sends a **response**, both plain text. `curl -v` shows both sides — `>` is the request, `<` the response, `*` are curl's own notes. From `kali` to a small server on `net-1`:

```console
dara@kali:~$ curl -sv http://10.66.0.21:8080/ 2>&1
*   Trying 10.66.0.21:8080...
* Established connection to 10.66.0.21 (10.66.0.21 port 8080) from 10.66.0.10 port 47458
* using HTTP/1.x
> GET / HTTP/1.1
> Host: 10.66.0.21:8080
> User-Agent: curl/8.23.0
> Accept: */*
>
* Request completely sent off
* HTTP 1.0, assume close after body
< HTTP/1.0 200 OK
< Server: BaseHTTP/0.6 Python/3.14.4
< Date: Thu, 10 Dec 2026 15:52:26 GMT
< Content-Type: text/html
< Set-Cookie: session=9f2a1c7b4e; HttpOnly; Secure; SameSite=Lax
< X-Frame-Options: DENY
< Content-Security-Policy: default-src 'self'
< Strict-Transport-Security: max-age=31536000
< Content-Length: 18
<
```

- **Request line** `GET / HTTP/1.1`: the method, the path, the version.
- **Request headers**: `Host` (which site), `User-Agent` (which program), `Accept`.
- **Status line** `HTTP/1.0 200 OK`: the request succeeded.
- **Response headers**: details about the reply, including `Server`, which here reveals the exact software version — a gift to an attacker looking up known bugs, so hardened servers hide it. The page body follows the blank line.

Because HTTP is plain text, anyone on the path — or anyone ARP spoofing the LAN (Section 1) — can read and change every word. That is the whole reason for HTTPS (topic 13).

## 11. Methods and Status Codes

The **method** says what the client wants; the **status code** says how it went, grouped by first digit:

| Method          | Meaning              |     | Range | Meaning      | Common codes               |
| --------------- | -------------------- | --- | ----- | ------------ | -------------------------- |
| `GET`           | Fetch something      |     | 2xx   | Success      | `200 OK`, `201 Created`    |
| `POST`          | Send data to process |     | 3xx   | Go elsewhere | `301`, `302` (redirect)    |
| `PUT` / `PATCH` | Replace / update     |     | 4xx   | Client error | `400`, `401`, `403`, `404` |
| `DELETE`        | Delete something     |     | 5xx   | Server error | `500`, `503`               |
| `HEAD`          | Headers only         |     |       |              |                            |

Asking for a path that does not exist returns `404`:

```console
dara@kali:~$ curl -s -o /dev/null -w "%{http_code}\n" http://10.66.0.21:8080/secret
404
```

Status codes are evidence. In a server log, hundreds of `401`s from one address suggest password guessing; a burst of `404`s for paths like `/wp-admin` or `/.env` is an automated scanner; a `500` after odd input can mean the input broke something — which attackers notice too.

## 12. Headers and Cookies

HTTP is **stateless** — each request stands alone — so sites use **cookies** to remember you. The server sends `Set-Cookie`; the browser returns it in a `Cookie` header on every later request. After login a cookie usually holds a **session ID**, a random token that *is* your identity to the site, which is why stealing it (**session hijacking**) is a major attack. The lab server sets a protected cookie and security headers:

```console
dara@net-1:~$ curl -sD - -o /dev/null http://10.66.0.21:8080/ | grep -iE "HTTP/|Set-Cookie|X-Frame|Content-Security|Strict-Transport"
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.14.4
Set-Cookie: session=9f2a1c7b4e; HttpOnly; Secure; SameSite=Lax
X-Frame-Options: DENY
Content-Security-Policy: default-src 'self'
Strict-Transport-Security: max-age=31536000
```

| Attribute / header          | Protects against                                              |
| --------------------------- | ------------------------------------------------------------- |
| `Secure` (cookie)           | The cookie being sent over plain HTTP, where it could be read |
| `HttpOnly` (cookie)         | JavaScript reading the cookie (limits theft via XSS)          |
| `SameSite` (cookie)         | Other sites making your browser send it (CSRF)                |
| `Strict-Transport-Security` | Ever using plain HTTP for this site again (HSTS)              |
| `X-Frame-Options`           | The page being framed by another site (clickjacking)          |
| `Content-Security-Policy`   | Which scripts may run (limits XSS)                            |

Checking a site's headers with `curl -I` or `curl -D -` is one of the first steps of any web review; XSS, CSRF, and clickjacking are studied in Web Application Security (course 11).

## 13. TLS: What It Protects

**HTTPS** is HTTP sent inside **TLS** (Transport Layer Security), normally on port 443. TLS gives three things: **confidentiality** (the traffic is encrypted), **integrity** (it cannot be changed undetected), and **authentication** (the client checks it is really talking to the named server, via a certificate — topic 14). Before any HTTP flows, the two sides perform a **handshake**: they agree a version and cipher, the server proves its identity, and both derive shared keys. Against the lab's HTTPS server, `openssl s_client` shows the result:

```console
dara@net-1:~$ echo | openssl s_client -connect 10.66.0.21:8443 -servername acme.example -CAfile /tmp/ca.crt 2>/dev/null | grep -E "Protocol|Cipher|Verify return"
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
Protocol: TLSv1.3
Verify return code: 0 (ok)
```

- `TLSv1.3` is the version — the newest and safest; 1.2 is still fine, anything older is broken and should be off.
- `TLS_AES_256_GCM_SHA384` is the agreed **cipher** (Cryptography, course 09).
- `Verify return code: 0 (ok)` means the certificate checked out against the CA we trusted.

Once the handshake is done, the HTTP request travels **inside** the encrypted connection: a capture shows only the handshake and scrambled bytes, not the page or the cookie.

## 14. Certificates and Chains in Short

How does a client know the server really is `acme.example`? The server presents a **certificate**: a signed statement that a public key belongs to that name, signed by a **Certificate Authority (CA)**. The lab runs its own CA and signs a certificate with it:

```console
dara@net-1:~$ openssl x509 -in /tmp/srv.crt -noout -subject -issuer -dates
subject=O=Acme Lab, CN=acme.example
issuer=O=Acme Lab, CN=Acme Lab Root CA
notBefore=Dec 10 15:52:00 2026 GMT
notAfter=Dec 10 15:52:00 2027 GMT
```

- **subject** is who the certificate is for (`CN=acme.example`); **issuer** is the CA that signed it (`Acme Lab Root CA`).
- **notBefore / notAfter** bound its validity — short lifetimes limit the damage if a key is stolen.

The client follows the **chain** from the server's certificate up to a CA it already trusts. If we trust the lab CA, the connection is valid; if we do not, `curl` refuses:

```console
dara@net-1:~$ curl --cacert /tmp/ca.crt --resolve acme.example:8443:10.66.0.21 -s https://acme.example:8443/
<h1>Acme Lab over TLS</h1>
dara@net-1:~$ curl --resolve acme.example:8443:10.66.0.21 -sS https://acme.example:8443/ 2>&1 | head -2
curl: (60) SSL certificate OpenSSL verify result: self-signed certificate in certificate chain (19)
More details here: https://curl.se/docs/sslcerts.html
```

The first `curl` trusts the lab CA (`--cacert`) and gets the page; the second does not, and gets error `60` — exactly the **certificate warning** a browser shows. Clicking through such a warning throws away TLS's authentication, which is precisely what a man-in-the-middle attacker needs, so the warnings are real. Public CAs are trusted by your operating system out of the box, and every certificate they issue is recorded in public **Certificate Transparency** logs that domain owners can monitor.

## 15. HTTP/2 and HTTP/3

The meaning of HTTP — methods, headers, status codes — has not changed, but how it is carried has. **HTTP/1.1** is the plain-text form in topic 10. **HTTP/2** is a binary framing that sends many requests at once over one TCP connection, so a page loads faster. **HTTP/3** moves off TCP onto **QUIC**, which runs over **UDP** and builds encryption and loss recovery in, removing the separate TLS and TCP handshakes and surviving a change of network better. For security this is mostly good — HTTP/3 is always encrypted — but it also means defenders must be able to see and filter **UDP 443**, not just TCP, or HTTP/3 traffic slips past tools that only watch TCP.

## 16. Proxies and What They See

A **proxy** sits between a client and a server and relays the connection. A **forward proxy** fronts the clients (a company gateway that logs and filters outbound web traffic); a **reverse proxy** fronts the servers (load balancing, caching, TLS termination). What a proxy can see depends on the traffic: for plain HTTP it reads and can change everything; for HTTPS it normally sees only the destination (the address, and the server name in the TLS handshake) unless it is a deliberate **TLS-intercepting** proxy that holds a CA your machines trust — common inside companies for inspection, and the same mechanism an attacker abuses if they can plant a CA on your device. Proxies are where much network defence and web testing happens: a logging forward proxy is a rich SOC data source, and an intercepting proxy is the core tool of web application testing (course 11).

---

## Common Mistakes

**1. Trusting the padlock to mean "safe".** HTTPS means the connection to *this* site is private and authenticated — not that the site is honest. A phishing page can hold a valid certificate for its own lookalike name.

**2. Forgetting DNS when securing a service.** The address bar can be right while the answer is poisoned; protect resolvers and authoritative servers, and prefer HTTPS so a wrong address fails the certificate check.

**3. Reading `NXDOMAIN` as a failure.** It is a valid answer meaning the name does not exist.

**4. Leaving cookies without `HttpOnly`, `Secure`, and `SameSite`.** A session cookie without them is far easier to steal or misuse.

**5. Blocking all encrypted DNS, or ignoring it.** DoH/DoT protect users but hide lookups from monitoring; run your own resolver rather than pretending the traffic is not there.

**6. Watching only TCP.** DNS and HTTP/3 (QUIC) ride on UDP; a monitor or firewall that only sees TCP is blind to both.

## Summary

| Idea                       | Remember                                                                            |
| -------------------------- | ----------------------------------------------------------------------------------- |
| DNS hierarchy              | Root → TLD → domain → subdomain; each level delegates; a zone is one server's slice |
| Record types               | A, AAAA, CNAME, MX, NS, TXT (SPF/DMARC), PTR; each has a TTL                        |
| Recursive vs authoritative | Resolver walks and caches; authoritative holds the zone (`aa` flag)                 |
| Caching / TTL              | Answers cached for the TTL; a poisoned entry lasts until it expires                 |
| Encrypted DNS              | DoT (853) and DoH (443) hide lookups; good for privacy, double-edged for monitoring |
| DNS attacks                | Spoofing/poisoning, hijacking, tunnelling, subdomain takeover; DNSSEC + monitoring  |
| HTTP                       | Plain-text request/response; methods; status codes; stateless, so cookies           |
| Cookies/headers            | Session ID in a cookie; protect with `HttpOnly`, `Secure`, `SameSite`, HSTS, CSP    |
| TLS/HTTPS                  | Confidentiality + integrity + authentication; certificate chains to a trusted CA    |
| HTTP/2, /3                 | Same meaning; /2 binary over TCP, /3 over QUIC/UDP; watch UDP 443 too               |

## Check Your Understanding

1. What is the difference between an authoritative server and a recursive resolver, and which flag marks an authoritative answer?
2. Name three DNS record types and what each holds.
3. Why does a long TTL make a successful cache-poisoning attack worse?
4. In a `curl -v`, which lines are the request and which are the response, and what does `Set-Cookie` do?
5. What three protections does TLS provide, and what does HTTPS **not** protect?
6. You see one machine sending thousands of queries with long, random subdomain labels to a single domain. What is this likely to be?

**Answers**

1. An authoritative server holds a zone's real records; a recursive resolver asks on your behalf and caches the result. An authoritative answer carries the `aa` flag.
2. Any three: A (IPv4 address), AAAA (IPv6 address), CNAME (alias), MX (mail servers), NS (name servers), TXT (text, e.g. SPF/DMARC), PTR (reverse name).
3. The poisoned answer is cached and served until its TTL expires, so a longer TTL means the fake answer is believed for longer.
4. Lines starting with `>` are the request, `<` the response (`*` are curl's notes). `Set-Cookie` tells the client to store a cookie and send it back on later requests — often a session ID.
5. Confidentiality, integrity, and authentication. HTTPS does not protect against a malicious site, hide which site you visit, fix bugs in the site, or protect data after it arrives.
6. DNS tunnelling — data (or command-and-control) hidden inside DNS queries.

## Practice

In your lab (or against public test services you are allowed to use):

1. Query your DNS server for an `A`, an `MX`, and a `TXT` record. Which carries an email policy, and what does it say?
2. Start a small web server and fetch a page with `curl -v`. Identify the method, the status code, the `Server` header, and any `Set-Cookie`.
3. Connect to an HTTPS service with `openssl s_client` (or `curl -v`). What TLS version and cipher were agreed, and who issued the certificate?

### A Worked Example

1. The `A` gives the address, the `MX` names the mail server, and the `TXT` SPF record (`v=spf1 … -all`) says which servers may send mail for the domain — here only `10.66.0.25`.
2. `GET / HTTP/1.1` is the request; `HTTP/1.0 200 OK` is the status; `Server:` shows the software; `Set-Cookie:` sets the session cookie (ideally with `HttpOnly`, `Secure`, `SameSite`).
3. `openssl s_client` reports `TLSv1.3` and a cipher such as `TLS_AES_256_GCM_SHA384`, and the certificate's issuer is the signing CA — in the lab, `Acme Lab Root CA`; on the internet, a public CA.
