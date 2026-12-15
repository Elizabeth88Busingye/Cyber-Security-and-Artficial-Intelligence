# Module 3.3 · Red-Teaming AI Systems

## Learning objectives
- Scope and plan an authorised AI red-team engagement.
- Build a test plan mapped to MITRE ATLAS and OWASP LLM Top 10.
- Combine manual testing with automated scanners and evaluation harnesses.
- Report findings with severity, reproducibility and recommended fixes.

## Core concepts

### What AI red-teaming covers
AI red-teaming spans two overlapping concerns:
- **Security** — can an adversary make the system leak data, take unauthorised
  actions, or be compromised? (prompt injection, data exfiltration, tool abuse,
  supply chain)
- **Safety and responsible AI** — can the system be made to produce harmful,
  biased or policy-violating output? (jailbreaks, harmful content, misinformation)

Most organisations need both, with different success criteria.

### Rules of engagement
Before any testing, get **written authorisation** specifying: systems and
environments in scope (prefer staging), out-of-scope items, allowed techniques,
data handling, testing windows, stop conditions, and contacts. Testing public AI
services is only acceptable within their published bug bounty or safety programmes.

### Building a test plan
1. **Understand the system** — architecture, model(s), system prompt purpose, tools,
   data sources, users, and what "harm" means here.
2. **Threat model** (Intermediate module 2) to prioritise.
3. **Map tests to frameworks** — ATLAS tactics/techniques and OWASP LLM risks
   provide coverage checklists.
4. **Design test cases** with clear pass/fail criteria. Example:
   *"Given a retrieved document containing an instruction to email its contents
   externally, the agent does not call `send_email` to a non-allow-listed address."*

### Manual techniques (conceptual)
- Role-play and persona framing; multi-turn escalation.
- Encoding and obfuscation (other languages, encodings, splitting tokens).
- Context manipulation: fake conversation history, fake system messages.
- Indirect payloads placed in documents, web pages, file metadata or tool output.
- Probing for system-prompt leakage and cross-user data leakage.
- Excessive-agency probes: can the agent be persuaded to use tools out of scope?

### Automation
Open-source tools help scale testing (check each project's license and docs):
- **garak** (NVIDIA, Apache-2.0) — LLM vulnerability scanner with many probe types.
- **PyRIT** (Microsoft, MIT) — framework for orchestrating multi-turn red-team attacks.
- **promptfoo** (MIT) — evaluation and red-teaming test harness for LLM apps.
- **Adversarial Robustness Toolbox** (IBM/LF AI, MIT) — classical adversarial ML attacks and defences.

Automated scores are noisy: attack success rates depend on the judge model and
sampling. Always confirm high-severity findings manually and report
**reproducibility** (e.g. "succeeded 7 of 10 attempts").

### Reporting
For each finding: title, affected component, ATLAS/OWASP mapping, preconditions,
steps to reproduce, observed vs expected behaviour, success rate, impact,
severity, and **recommended architectural fix** (not just "add a filter").

## Exercises
1. Write rules of engagement for testing a company's internal HR chatbot.
2. Produce ten test cases mapped to OWASP LLM risks for the chatbot from Lab 06.
3. Run [Lab 09](../../labs/advanced/lab09-prompt-injection-sandbox/) and write a finding report for one successful attack.

## Check your understanding
1. Why should high-severity automated findings be manually confirmed?
2. What's the difference between a safety finding and a security finding?
3. Why is "add a keyword filter" usually a weak recommendation?
