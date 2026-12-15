# Module 1.1 · Security Fundamentals

## Learning objectives
- Define confidentiality, integrity and availability (CIA) and give an example of each failing.
- Distinguish **assets, threats, vulnerabilities, risks and controls**.
- Classify controls as preventive, detective or corrective, and as technical, administrative or physical.
- Apply defence in depth and least privilege to a small scenario.

## Core concepts

### The CIA triad
Security is ultimately about keeping three promises about information:

| Property | Promise | Example failure |
|---|---|---|
| **Confidentiality** | Only authorised people can read it | A misconfigured cloud bucket exposes customer records |
| **Integrity** | It is accurate and has not been tampered with | An attacker alters a payment's destination account |
| **Availability** | It is there when needed | Ransomware encrypts a hospital's scheduling system |

Two companions are often added: **authenticity** (you know who/what it came from)
and **non-repudiation** (the sender cannot plausibly deny sending it).

### The vocabulary of risk
- **Asset** — anything of value: data, systems, reputation, people's time.
- **Threat** — something that *could* cause harm (a criminal group, a flood, a careless insider).
- **Vulnerability** — a weakness a threat could exploit (unpatched software, a weak password policy).
- **Risk** — the combination of how *likely* harm is and how *bad* it would be.
- **Control** — a measure that reduces likelihood or impact.

A useful mental formula: **risk ≈ likelihood × impact**. No threat or no
vulnerability means little risk; both together, on a valuable asset, means high risk.

### Types of controls
| Function | Technical | Administrative | Physical |
|---|---|---|---|
| **Preventive** | Multi-factor authentication | Acceptable-use policy | Door locks |
| **Detective** | Intrusion detection alerts | Log review procedure | CCTV |
| **Corrective** | Restoring from backup | Incident response plan | Fire suppression |

### Design principles
- **Least privilege** — give each user and process only the access it needs.
- **Defence in depth** — layer independent controls so that one failure is not fatal.
- **Secure by default** — the out-of-the-box configuration should be the safe one.
- **Zero trust** — never assume something is safe because it is "inside" the network; verify every request.
- **Keep it simple** — complexity hides bugs.

### Who are the attackers?
Opportunistic criminals (ransomware, fraud), organised groups, insiders,
hacktivists and nation-state actors differ in **motivation, resources and
patience**. Matching defences to realistic adversaries is the heart of
threat-informed defence, which you will practise with MITRE ATT&CK at the
intermediate level.

## Worked example
A small clinic stores patient records in a web app.
- *Asset:* patient records (confidentiality and integrity matter most).
- *Threat:* a credential-stuffing attack using passwords leaked elsewhere.
- *Vulnerability:* staff log in with passwords only.
- *Risk:* high likelihood (this attack is automated and common) × high impact (health data).
- *Controls:* MFA (preventive), alerting on many failed logins (detective),
  a tested account-lockout and password-reset procedure (corrective).

## Exercises
1. Pick an app you use daily. Write one sentence for each CIA property describing what failure would look like.
2. For the clinic example, add one **administrative** and one **physical** control.
3. Explain how least privilege would limit the damage if one staff account were compromised.

## Check your understanding
1. Is "an unpatched server" a threat, a vulnerability or a risk?
2. Why is backup a *corrective* rather than *preventive* control?
3. Give an example where availability and confidentiality pull in opposite directions.

## Further reading
- NIST Cybersecurity Framework 2.0 — see [frameworks list](../../resources/frameworks-and-standards.md)
- NIST glossary of terms (CSRC) — [link](https://csrc.nist.gov/glossary) · US-Gov
