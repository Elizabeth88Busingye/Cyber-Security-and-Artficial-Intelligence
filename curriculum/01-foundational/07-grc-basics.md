# Module 1.7 · Governance, Risk and Compliance (GRC) Basics

## Learning objectives
- Explain the difference between governance, risk management and compliance.
- Describe the hierarchy of policies, standards, procedures and guidelines.
- Build a simple risk register with likelihood, impact and treatment.
- Name the major security frameworks and what each is for.

## Core concepts

### Three words, three jobs
- **Governance** — who decides, who is accountable, and how security supports business goals.
- **Risk management** — identifying, assessing and treating risks to an acceptable level.
- **Compliance** — demonstrating that you meet external obligations (laws, contracts,
  standards) and internal policies.

### The document hierarchy
| Document | Mandatory? | Example |
|---|---|---|
| **Policy** | Yes — high-level intent | "All remote access must use MFA." |
| **Standard** | Yes — specific requirement | "MFA must use an authenticator app or hardware key; SMS is not permitted." |
| **Procedure** | Yes — step-by-step | "How to enrol a new laptop in MFA." |
| **Guideline** | No — recommended practice | "Tips for choosing a passphrase." |

### Risk treatment options
1. **Mitigate** — add controls to reduce likelihood or impact.
2. **Transfer** — e.g. cyber insurance, outsourcing to a provider with contractual duties.
3. **Avoid** — stop the risky activity.
4. **Accept** — formally decide to live with it (documented, with an owner).

### A minimal risk register
| ID | Risk | Likelihood (1–5) | Impact (1–5) | Score | Treatment | Owner |
|---|---|---|---|---|---|---|
| R1 | Phishing leads to account takeover | 4 | 4 | 16 | Mitigate: MFA, training | IT lead |
| R2 | Laptop theft exposes data | 2 | 4 | 8 | Mitigate: full-disk encryption | IT lead |
| R3 | Staff paste confidential data into public AI chatbots | 4 | 3 | 12 | Mitigate: AI use policy, approved tools | CISO |

### Frameworks at a glance
| Framework | Type | Use it to… |
|---|---|---|
| NIST Cybersecurity Framework 2.0 | Free, voluntary | Organise a programme around Govern, Identify, Protect, Detect, Respond, Recover |
| ISO/IEC 27001 | Paid standard, certifiable | Run a certified information security management system |
| CIS Critical Security Controls | Free (registration) | Prioritise practical technical safeguards |
| SOC 2 | Audit report (AICPA) | Show customers your service controls |
| GDPR / national data-protection laws | Law | Protect personal data (e.g. Uganda's Data Protection and Privacy Act 2019) |
| NIST AI RMF / ISO/IEC 42001 | Free / paid | Govern AI risk (Advanced module 4) |

## Worked example
Risk R3 above is increasingly common. A proportionate response: a short **AI
acceptable-use policy** (what data may never be entered into AI tools), an
**approved tool list** with enterprise data protections, and **awareness
training** — then reassess the score.

## Exercises
1. Draft a one-page *Acceptable Use of AI Tools* policy for a 20-person company.
2. Add three risks of your own to the register and choose a treatment for each.
3. Map each of your controls to one of the NIST CSF 2.0 functions.

## Check your understanding
1. What is the difference between a policy and a procedure?
2. When is accepting a risk appropriate?
3. Why does the NIST CSF 2.0 add a "Govern" function?

## Further reading
See [frameworks & standards](../../resources/frameworks-and-standards.md).
