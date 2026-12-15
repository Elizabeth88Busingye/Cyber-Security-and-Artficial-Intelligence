# Module 2.4 · Incident Response

## Learning objectives
- Describe an incident response lifecycle and the activities in each phase.
- Make sound containment decisions and preserve evidence.
- Communicate during an incident and write a post-incident review.
- Adapt incident response to AI-specific incidents.

## Core concepts

### The lifecycle
NIST SP 800-61 Revision 3 (2025) aligns incident response with the six functions of
the NIST Cybersecurity Framework 2.0. In practice the work flows like this:

1. **Prepare (Govern / Identify / Protect)** — plans, contacts, tooling, logging, playbooks, exercises.
2. **Detect and analyse (Detect)** — triage alerts, scope, determine severity.
3. **Contain, eradicate, recover (Respond / Recover)** — stop the spread, remove the foothold, restore safely.
4. **Learn (feeds back to Govern / Identify)** — blameless review, fix root causes, update detections.

### First-hour checklist
- Open an incident record and a single timeline (UTC timestamps).
- Assign roles: **incident lead**, **technical lead**, **communications**, **scribe**.
- Scope: which accounts, hosts, data, and AI systems are involved?
- **Preserve evidence before changing things** — memory, disk images, logs, prompt logs.
- Contain proportionately: isolate a host, disable an account, revoke a key, turn
  off an AI tool integration.

### Containment trade-offs
Pulling the plug stops damage but tips off the attacker and destroys volatile
evidence. Watching longer reveals scope but risks more harm. Decide consciously and
record why.

### Communication
Know in advance who must be told and when: leadership, legal, regulators (many
data-protection laws have strict notification deadlines), customers, and law
enforcement. Use out-of-band channels if your email may be compromised.

### AI-specific incidents
| Incident | Containment ideas |
|---|---|
| A chatbot leaks confidential data | Disable the retrieval source or the feature; rotate exposed secrets; review access controls |
| An agent is hijacked via prompt injection and takes actions | Revoke its credentials; suspend tool access; review the tool-call log |
| A poisoned model or dataset is discovered | Roll back to a known-good model version; quarantine data; retrain from verified sources |
| A malicious model file is loaded | Treat as malware execution on that host: isolate and investigate |

Prepare for these by keeping **model and dataset version history**, **prompt and
tool-call logs**, and a documented **"kill switch"** for each AI feature.

### Post-incident review
Blameless, focused on systems not individuals: what happened, what went well, what
to improve, owners and deadlines for each action.

## Tabletop exercise (do this with a friend or study group)
*Scenario:* at 09:12 your finance team's AI email assistant starts forwarding
invoices to an unknown external address. Walk through each phase. What do you
check first? What do you switch off? Who do you notify? What logs do you wish you had?

## Check your understanding
1. Why preserve evidence before containment, where possible?
2. Name the four roles in a small incident team.
3. What does an "AI kill switch" need in order to be useful?

## Further reading
NIST SP 800-61r3 and CISA incident-response playbooks are listed in [frameworks & standards](../../resources/frameworks-and-standards.md).
