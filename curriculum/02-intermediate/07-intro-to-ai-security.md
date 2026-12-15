# Module 2.7 · Introduction to AI Security

## Learning objectives
- Distinguish **AI for security**, **security of AI**, and **AI-enabled threats**.
- Explain the AI system attack surface across its lifecycle.
- Summarise the OWASP Top 10 for LLM Applications and the purpose of MITRE ATLAS.
- Apply baseline security controls to an LLM application.

## Core concepts

### Three relationships between AI and security
1. **AI for security** — using ML/LLMs to defend (detection, triage, analysis).
2. **Security of AI** — protecting AI systems themselves from attack and misuse.
3. **AI-enabled threats** — attackers using AI (convincing phishing at scale,
   deepfake voice fraud, faster vulnerability research).

### The AI lifecycle attack surface
| Stage | Example threats |
|---|---|
| Data collection | Poisoned or scraped data, privacy violations |
| Training / fine-tuning | Backdoors, compromised training infrastructure |
| Model artefacts | Malicious model files, tampered weights, stolen models |
| Deployment / inference | Prompt injection, evasion, model extraction, data leakage |
| Integration (RAG, tools, agents) | Indirect prompt injection, excessive agency, insecure output handling |
| Operations | Unbounded cost, missing monitoring, drift |

### OWASP Top 10 for LLM Applications (2025)
Summarised in our own words; see the [official project](https://genai.owasp.org/llm-top-10/) (CC BY-SA 4.0) for full descriptions.

| ID | Risk | In one sentence |
|---|---|---|
| LLM01 | Prompt Injection | Crafted input (direct, or hidden in content the model reads) changes the model's behaviour |
| LLM02 | Sensitive Information Disclosure | The model reveals personal data, secrets or confidential content |
| LLM03 | Supply Chain | Compromised models, datasets, libraries or plugins |
| LLM04 | Data and Model Poisoning | Manipulated training or fine-tuning data introduces bias or backdoors |
| LLM05 | Improper Output Handling | Downstream systems trust model output (leading to XSS, SQL injection, code execution) |
| LLM06 | Excessive Agency | The model has more tools, permissions or autonomy than needed |
| LLM07 | System Prompt Leakage | Secrets or security logic placed in system prompts get exposed |
| LLM08 | Vector and Embedding Weaknesses | RAG stores leak data across users or are poisoned |
| LLM09 | Misinformation | Confident falsehoods are relied upon |
| LLM10 | Unbounded Consumption | Abuse drives runaway cost, denial of service or model extraction |

### MITRE ATLAS
ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems) is
ATT&CK's sibling for AI: a knowledge base of adversary tactics, techniques and
real-world **case studies** against ML systems. Use it to structure AI red-team
plans and to map detections, just as you use ATT&CK for IT systems.

### Baseline controls for any LLM application
1. **Treat all model input and output as untrusted.** Validate, encode and constrain.
2. **No secrets in prompts.** Assume the system prompt will leak.
3. **Least privilege for tools.** Scoped credentials, allow-listed actions,
   **human approval** for consequential actions (payments, emails, deletions).
4. **Access control at retrieval time** in RAG, based on the *end user's* rights.
5. **Rate limits, quotas, and input size limits.**
6. **Log prompts, retrieved context and tool calls** (with privacy safeguards) for detection and incident response.
7. **Evaluate and red-team before release**, and continuously after.

## Exercises
1. For each OWASP LLM risk, name one control from the baseline list that reduces it.
2. Browse three MITRE ATLAS case studies and summarise each in two sentences of your own.
3. Complete [Lab 06 · Threat model an AI chatbot](../../labs/intermediate/lab06-threat-model-ai-chatbot/).

## Check your understanding
1. Why is "Improper Output Handling" a classic web vulnerability in a new form?
2. Why can't a system prompt that says "never reveal secrets" be relied upon?
3. What is the difference between direct and indirect prompt injection?
