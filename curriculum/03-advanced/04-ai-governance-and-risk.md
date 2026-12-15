# Module 3.4 · AI Governance, Risk and Compliance

## Learning objectives
- Apply the NIST AI Risk Management Framework (Govern, Map, Measure, Manage).
- Explain the structure of ISO/IEC 42001 and how it relates to ISO/IEC 27001.
- Describe the EU AI Act's risk-based approach and why compliance dates need checking.
- Build an AI inventory, AI risk register and AI acceptable-use policy.

## Core concepts

### Why AI needs its own governance
AI systems introduce risks traditional IT governance under-covers: unreliable or
biased outputs, opaque decision-making, rapidly changing third-party models,
training-data rights and privacy, and new attack classes. Governance makes someone
**accountable** for these risks across the AI lifecycle.

### NIST AI RMF 1.0 (AI 100-1)
A free, voluntary framework with four functions:
| Function | Focus | Example activities |
|---|---|---|
| **Govern** | Culture, policies, accountability | AI policy, roles, risk tolerance, third-party AI procurement rules |
| **Map** | Context | Intended use, users, impacts, data sources, legal requirements |
| **Measure** | Assessment | Evaluations for accuracy, robustness, bias, security, privacy |
| **Manage** | Treatment | Prioritise risks, apply controls, monitor, respond, decommission |

It describes characteristics of **trustworthy AI**: valid and reliable; safe; secure
and resilient; accountable and transparent; explainable and interpretable;
privacy-enhanced; and fair with harmful bias managed. NIST's **Generative AI
Profile (NIST AI 600-1)** applies the RMF to generative AI risks.

### ISO/IEC 42001:2023
The first certifiable **AI management system** standard. Like ISO/IEC 27001 it
follows the "Annex SL" structure (context, leadership, planning, support, operation,
performance evaluation, improvement) and has an annex of controls — so
organisations with 27001 can extend existing processes. It is a paid standard: link
to ISO's page, never redistribute the text.

### The EU AI Act
The world's first comprehensive AI law (Regulation (EU) 2024/1689), in force since
August 2024 with obligations phasing in over several years. Its risk-based tiers:
- **Unacceptable risk** — prohibited practices (e.g. social scoring by public authorities, certain manipulative or exploitative systems).
- **High risk** — e.g. AI in critical infrastructure, employment, education, credit
  scoring, law enforcement: strict requirements for risk management, data
  governance, documentation, human oversight, accuracy, robustness and **cybersecurity**.
- **Transparency obligations** — e.g. people must know when they interact with a chatbot; AI-generated content must be labelled in certain cases.
- **General-purpose AI models** — documentation and, for models with systemic risk,
  evaluation, incident reporting and cybersecurity duties.

⚠️ **Dates change.** In 2026 EU legislators agreed a "Digital Omnibus" package
that postponed several high-risk deadlines. Always check the current consolidated
text on EUR-Lex and official Commission guidance before relying on a date.

### Other references worth knowing
- **OECD AI Principles** — international baseline adopted by many countries.
- **UK NCSC / CISA et al. "Guidelines for secure AI system development"** —
  secure design, development, deployment and operation.
- National AI strategies and data-protection laws (which apply to AI processing
  personal data, including in Uganda and across the African Union's data-protection landscape).

### Practical artefacts
1. **AI inventory** — every AI system and third-party AI service: owner, purpose,
   data used, model/provider, risk tier, users.
2. **AI risk register** — like Foundational module 7, with AI-specific risks and
   RMF function mapping.
3. **AI acceptable-use policy** — what staff may and may not do with AI tools.
4. **AI impact assessment** — for higher-risk uses: affected people, harms, mitigations, human oversight.
5. **Model documentation** — model cards / system cards describing intended use, evaluation results, and limitations.

## Exercises
1. Build an AI inventory (5 rows) for a fictional bank.
2. Classify each inventory entry under the EU AI Act tiers and justify your choice.
3. Map ten controls from your Lab 06 threat model to NIST AI RMF functions.
4. Draft an AI impact assessment template (one page).

## Check your understanding
1. How does ISO/IEC 42001 relate to ISO/IEC 27001?
2. Why does the EU AI Act explicitly require cybersecurity for high-risk systems?
3. Which NIST AI RMF function covers red-teaming results?
