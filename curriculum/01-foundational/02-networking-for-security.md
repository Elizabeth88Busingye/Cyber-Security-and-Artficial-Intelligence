# Module 1.2 · Networking for Security

## Learning objectives
- Describe the TCP/IP model and what happens at each layer.
- Explain IP addressing, ports, TCP vs UDP, DNS, and HTTP(S).
- Identify where common network attacks occur and which controls address them.
- Read a simple packet capture summary or firewall rule.

## Core concepts

### Layers, simplified
| Layer (TCP/IP) | What it does | Examples | Typical attacks |
|---|---|---|---|
| Application | Meaning of the conversation | HTTP, DNS, SMTP, SSH | Injection, phishing, DNS spoofing |
| Transport | Delivering to the right program | TCP, UDP, ports | Port scanning, SYN floods |
| Internet | Routing between networks | IPv4, IPv6, ICMP | IP spoofing, route hijacking |
| Link | Delivering on the local network | Ethernet, Wi-Fi, ARP | ARP spoofing, rogue access points |

### Addresses and ports
An **IP address** identifies a host; a **port** identifies a service on that host.
`192.168.1.10:443` means "the HTTPS service on host 192.168.1.10". Private ranges
(`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) are not routed on the internet.
Common ports worth memorising: 22 (SSH), 25 (SMTP), 53 (DNS), 80 (HTTP),
443 (HTTPS), 3389 (RDP).

### TCP vs UDP
**TCP** sets up a connection with a three-way handshake (SYN → SYN-ACK → ACK) and
guarantees ordered delivery. **UDP** just sends datagrams — faster, but with no
guarantees. Attackers abuse the TCP handshake (SYN floods) and UDP's lack of a
handshake (amplification attacks with spoofed source addresses).

### DNS
DNS turns names into addresses. Because almost everything depends on it, DNS is a
favourite target (cache poisoning, hijacked registrar accounts) and a favourite
attacker tool (command-and-control and data exfiltration hidden in DNS queries).
Defenders log DNS queries because they reveal what machines are talking to.

### HTTP and TLS
HTTP is a text protocol of requests (`GET /login`) and responses (`200 OK`). TLS
wraps it in encryption and authenticates the server with a certificate, giving
HTTPS. TLS protects data *in transit* — it does nothing about a vulnerable app
behind it.

### Network defences
- **Firewalls** allow or block traffic by address, port, protocol (and, for
  next-generation firewalls, by application).
- **Segmentation** splits networks so a compromise in one zone cannot easily spread.
- **IDS/IPS** inspect traffic for known-bad patterns or anomalies.
- **VPN / zero-trust access** authenticates users before giving access to internal apps.

## Worked example: reading a firewall rule set
```
1  ALLOW  tcp  any            -> 10.0.1.20  port 443
2  ALLOW  tcp  10.0.2.0/24    -> 10.0.1.30  port 5432
3  DENY   any  any            -> any
```
Rule 1 publishes a web server. Rule 2 lets only the app subnet reach the database.
Rule 3 is the "default deny" that blocks everything else. Question: what breaks if
rule 3 were moved to the top? (Answer: everything — rules are usually evaluated in
order, so the deny would match first.)

## Exercises
1. On your own machine, list listening ports (`ss -tulpn` on Linux, `netstat -ano` on Windows). Identify each service.
2. Use `dig` or `nslookup` to resolve a domain and note the record types (A, AAAA, MX, TXT).
3. Draw your home network: devices, router, and where a firewall sits.

## Check your understanding
1. Why can't TLS stop SQL injection?
2. What is the purpose of a "default deny" rule?
3. Why do defenders care about DNS logs?

## Further reading
See the networking entries in [courses & videos](../../resources/courses-and-videos.md).
