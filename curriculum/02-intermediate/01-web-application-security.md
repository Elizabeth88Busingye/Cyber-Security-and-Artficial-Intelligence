# Module 2.1 · Web Application Security

## Learning objectives
- Explain how the most common web vulnerabilities work at a conceptual level.
- Map vulnerabilities to the OWASP Top 10 categories.
- Choose the correct root-cause fix (not just a patch) for each.
- Practise safely on deliberately vulnerable applications.

## Core concepts

### Trust boundaries
Every web vulnerability comes down to one mistake: **trusting data that crossed a
trust boundary** — from the browser, another service, a file upload, or (today)
an LLM's output. The fix is always to validate, encode, or constrain that data at
the boundary, and to enforce decisions on the server.

### The OWASP Top 10 (2025 edition)
OWASP periodically republishes its Top 10 from industry data. The 2025 edition's
categories are summarised below in our own words — always check the
[official site](https://owasp.org/Top10/) (CC BY-SA 4.0) for the current list and details.

| Category | The core idea | Root-cause fix |
|---|---|---|
| A01 Broken Access Control | Users can act outside their permissions (e.g. change an ID in a URL to see someone else's record) | Deny by default; check authorisation on the server for every request and object |
| A02 Security Misconfiguration | Insecure defaults, verbose errors, open cloud storage | Hardened, automated, reviewed configuration |
| A03 Software Supply Chain Failures | Vulnerable or malicious dependencies and build pipelines | Inventory (SBOM), pinning, provenance, update process |
| A04 Cryptographic Failures | Sensitive data unprotected or protected badly | Modern TLS, encryption at rest, proper key management |
| A05 Injection | Untrusted data interpreted as code/commands (SQL, OS, LDAP, template) | Parameterised queries; avoid interpreters; context-aware encoding |
| A06 Insecure Design | Missing security thinking at design time | Threat modelling, secure design patterns |
| A07 Authentication Failures | Weak login, session handling, credential stuffing | MFA, rate limiting, secure session management |
| A08 Software or Data Integrity Failures | Trusting unsigned updates, unsafe deserialisation | Signatures, integrity checks, safe formats |
| A09 Security Logging & Alerting Failures | Attacks go unseen | Log security events; alert and respond |
| A10 Mishandling of Exceptional Conditions | Errors handled in ways that fail open or leak information | Fail safely; consistent error handling |

### A closer look at injection
Vulnerable pattern (never do this):
```python
query = f"SELECT * FROM users WHERE name = '{username}'"
```
If `username` is `' OR '1'='1`, the meaning of the query changes. The fix is not
"filter quotes" — it is to keep **code and data separate**:
```python
cursor.execute("SELECT * FROM users WHERE name = %s", (username,))
```
The same principle — separate instructions from data — reappears as the hardest
unsolved problem in LLM security (prompt injection, Advanced module 2).

### Cross-site scripting (XSS)
When an app places untrusted text into a page without encoding, the browser runs
it as script. Fixes: output encoding by context (HTML, attribute, JavaScript, URL),
templating frameworks that auto-escape, and a Content Security Policy as defence in depth.

### Server-side request forgery (SSRF)
An app fetches a URL supplied by a user — and the attacker points it at internal
services such as cloud metadata endpoints. Fixes: allow-lists of destinations,
network egress controls, and blocking internal address ranges. SSRF matters for AI
too: agents with a "fetch URL" tool are SSRF waiting to happen.

## Practice safely
Use deliberately vulnerable training targets on your own machine — OWASP Juice
Shop is a good start — and the free PortSwigger Web Security Academy labs. See
[practice platforms](../../resources/practice-tools-and-datasets.md).

## Exercises
1. For each Top 10 category, write one example from an app you know (hypothetical is fine).
2. Explain why input blocklists are weaker than parameterised queries.
3. Design an authorisation check for `GET /api/invoices/{id}`.

## Check your understanding
1. What single principle connects SQL injection, XSS and prompt injection?
2. Why must authorisation be enforced on the server and not in the browser?
3. How could an AI agent's "browse" tool introduce SSRF?
