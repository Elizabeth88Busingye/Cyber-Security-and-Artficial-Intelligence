# Module 2.2 · Threat Modelling

## Learning objectives
- Explain the four key questions of threat modelling.
- Draw a data-flow diagram (DFD) with trust boundaries.
- Apply STRIDE to identify threats systematically.
- Prioritise threats and select mitigations.

## Core concepts

### The four questions
A widely used framing (popularised by the Threat Modeling Manifesto community):
1. **What are we working on?** — draw the system.
2. **What can go wrong?** — enumerate threats.
3. **What are we going to do about it?** — choose mitigations.
4. **Did we do a good job?** — review and iterate.

### Data-flow diagrams
A DFD has four element types: **external entities** (users, third-party APIs),
**processes** (your code), **data stores** (databases, vector stores, model files)
and **data flows** (arrows). Dashed lines mark **trust boundaries** — places where
data moves between different levels of trust. Threats cluster at boundaries.

### STRIDE
| Threat | Violates | Question to ask | Typical mitigation |
|---|---|---|---|
| **S**poofing | Authenticity | Can someone pretend to be another user or service? | Strong authentication |
| **T**ampering | Integrity | Can data or code be modified? | Signatures, access control, validation |
| **R**epudiation | Non-repudiation | Can someone deny an action? | Audit logs |
| **I**nformation disclosure | Confidentiality | Can data leak? | Encryption, least privilege |
| **D**enial of service | Availability | Can it be overwhelmed? | Rate limits, quotas |
| **E**levation of privilege | Authorisation | Can someone gain extra rights? | Least privilege, sandboxing |

### Threat modelling AI systems
AI adds new elements to the DFD — **training data, model weights, prompts,
retrieval stores, tools/plugins** — and new threats: prompt injection (a form of
tampering/elevation), training data poisoning (tampering), model extraction
(information disclosure), and runaway token use (denial of service — "unbounded
consumption"). MITRE ATLAS and the OWASP LLM Top 10 make good checklists to
combine with STRIDE.

### Prioritising
Score each threat (e.g. likelihood × impact, 1–5 each), fix the highest first, and
record accepted risks explicitly. A threat model is a living document — revisit it
when the design changes.

## Worked example (abridged)
*System:* a customer-support chatbot that answers questions using company documents
(retrieval-augmented generation) and can create support tickets.

| Element | STRIDE | Threat | Mitigation |
|---|---|---|---|
| User → chatbot | T/E | User injects instructions to make the bot create bogus tickets | Tool calls need validated, structured arguments; rate limits |
| Document store → model | T | A poisoned document contains hidden instructions (indirect prompt injection) | Content provenance; restrict who can add documents; treat retrieved text as untrusted |
| Model → user | I | Bot reveals internal documents or system prompt | Document-level access control at retrieval time; no secrets in prompts |
| Chatbot → ticket API | E | Bot uses an over-privileged API key | Scoped credentials; human approval for sensitive actions |
| Whole system | D | Expensive long prompts exhaust budget | Input length limits, per-user quotas |

## Exercises
Complete [Lab 06 · Threat model an AI chatbot](../../labs/intermediate/lab06-threat-model-ai-chatbot/).

## Check your understanding
1. Why do threats cluster at trust boundaries?
2. Which STRIDE category best fits training-data poisoning? Why?
3. When should a threat model be updated?
