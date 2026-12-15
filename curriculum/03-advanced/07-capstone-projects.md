# Module 3.7 · Capstone Projects

Pick one project (or propose your own). Each produces a portfolio artefact you can
publish on GitHub. Use only synthetic or properly licensed data, and follow
[ETHICS.md](../../ETHICS.md).

## Project options

### A. Secure RAG assistant
Build a small retrieval-augmented question-answering app over a document set you
own. Implement per-user document permissions at retrieval time, input/output
limits, prompt and retrieval logging, and an indirect-injection test suite.
**Deliverables:** code, threat model, test results, short write-up of residual risks.

### B. Robust phishing detector
Extend Lab 04 with richer features, time-based splits, and an adversarial evaluation
(how cheaply can an attacker evade it?). Add adversarial training or robust
features and report the trade-off with clean accuracy.
**Deliverables:** notebook/report with precision-recall curves before/after hardening.

### C. AI red-team engagement report
Red-team a locally hosted open-weight model application (or the Lab 09 sandbox
extended with a real local model). Use ATLAS and OWASP LLM mappings, at least one
automated tool, and manual testing.
**Deliverables:** rules of engagement, test plan, findings report with fixes.

### D. AI governance pack for an SME
For a fictional 200-person company: AI inventory, AI risk register mapped to NIST AI
RMF, AI acceptable-use policy, AI impact-assessment template, and EU AI Act
classification of each system.
**Deliverables:** policy pack (Markdown) and a one-page executive briefing.

### E. Model supply-chain gate
Extend Lab 10 into a CI step that blocks unsafe model formats, verifies hashes and
signatures, and produces an AI-BOM.
**Deliverables:** working pipeline config, documentation, demo with a safe "malicious" test file.

## Assessment rubric
| Criterion | Excellent (4) | Adequate (2) | Insufficient (0) |
|---|---|---|---|
| Threat model | Complete DFD, prioritised threats, mapped to frameworks | Partial | Missing |
| Technical depth | Working implementation with tests | Works, few tests | Doesn't run |
| Evaluation | Quantitative, honest, includes adversarial testing | Basic metrics | None |
| Communication | Clear for both technical and executive readers | Technical only | Unclear |
| Ethics & licensing | Data/licensing documented, safe-by-design | Partly documented | Ignored |
