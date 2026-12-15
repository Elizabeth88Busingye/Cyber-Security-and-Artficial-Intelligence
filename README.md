# Cyber Security & Artificial Intelligence — A Learning Repository

An open, structured curriculum that takes you from **foundations** to **advanced
practice** in cyber security, artificial intelligence, and the fast-growing field
where they meet: **AI for security** and **security of AI**.

- 📚 **Original written modules** at three levels
- 🧪 **Hands-on labs** in Python that run offline on synthetic data
- 🔗 **Curated resource lists** that link only to free or openly licensed sources,
  each labelled with its license
- ⚖️ Clear [copyright policy](SOURCES_POLICY.md) and [ethics rules](ETHICS.md)

🌐 **Read it as a website:** https://elizabeth88busingye.github.io/Cyber-Security-and-Artficial-Intelligence/
(search, dark mode and easy navigation; rebuilt automatically from these Markdown files).

---

## Learning roadmap

```
                ┌──────────────────────────── FOUNDATIONAL ────────────────────────────┐
 Start here ──► │ Security fundamentals · Networking · Linux · Cryptography ·          │
 (00 Setup)     │ Python for security & AI · Machine learning basics · GRC basics      │
                └───────────────────────────────────┬──────────────────────────────────┘
                                                    ▼
                ┌──────────────────────────── INTERMEDIATE ────────────────────────────┐
                │ Web app security · Threat modelling · Detection & logging ·          │
                │ Incident response · Deep learning & LLMs · ML for security ·         │
                │ Introduction to AI security                                          │
                └───────────────────────────────────┬──────────────────────────────────┘
                                                    ▼
                ┌───────────────────────────── ADVANCED ───────────────────────────────┐
                │ Adversarial ML · LLM & agent security · Red-teaming AI ·             │
                │ AI governance & risk · Secure MLOps & supply chain ·                 │
                │ AI-assisted defence · Capstone projects                              │
                └──────────────────────────────────────────────────────────────────────┘
```

Suggested pace: ~6–8 weeks per level at 6–8 hours a week. The three tracks
(🛡️ security, 🤖 AI, 🔐 AI-security) run in parallel, so you can lean into one.

### 00 · Getting started
| Module | Track |
|---|---|
| [Lab environment, tools, and safe practice](curriculum/00-getting-started/README.md) | All |

### 01 · Foundational — *"I understand how systems work and how they fail"*
| # | Module | Track | Lab |
|---|---|---|---|
| 1 | [Security fundamentals](curriculum/01-foundational/01-security-fundamentals.md) | 🛡️ | — |
| 2 | [Networking for security](curriculum/01-foundational/02-networking-for-security.md) | 🛡️ | — |
| 3 | [Linux and the command line](curriculum/01-foundational/03-linux-and-command-line.md) | 🛡️ | [Log analysis](labs/foundational/lab02-log-analysis/) |
| 4 | [Cryptography basics](curriculum/01-foundational/04-cryptography-basics.md) | 🛡️ | [Hashing & integrity](labs/foundational/lab01-hashing-and-integrity/) |
| 5 | [Python for security and AI](curriculum/01-foundational/05-python-for-security-and-ai.md) | 🛡️🤖 | [Log analysis](labs/foundational/lab02-log-analysis/) |
| 6 | [Machine learning fundamentals](curriculum/01-foundational/06-machine-learning-fundamentals.md) | 🤖 | [First classifier](labs/foundational/lab03-first-classifier/) |
| 7 | [Governance, risk and compliance basics](curriculum/01-foundational/07-grc-basics.md) | 🛡️ | — |

### 02 · Intermediate — *"I can defend, detect, and build with ML"*
| # | Module | Track | Lab |
|---|---|---|---|
| 1 | [Web application security](curriculum/02-intermediate/01-web-application-security.md) | 🛡️ | — |
| 2 | [Threat modelling](curriculum/02-intermediate/02-threat-modelling.md) | 🛡️🔐 | [Threat model an AI chatbot](labs/intermediate/lab06-threat-model-ai-chatbot/) |
| 3 | [Detection engineering and logging](curriculum/02-intermediate/03-detection-and-logging.md) | 🛡️ | [Log analysis](labs/foundational/lab02-log-analysis/) |
| 4 | [Incident response](curriculum/02-intermediate/04-incident-response.md) | 🛡️ | — |
| 5 | [Deep learning and large language models](curriculum/02-intermediate/05-deep-learning-and-llms.md) | 🤖 | — |
| 6 | [Machine learning for security](curriculum/02-intermediate/06-ml-for-security.md) | 🔐 | [Phishing URL classifier](labs/intermediate/lab04-phishing-url-classifier/), [Network anomaly detection](labs/intermediate/lab05-network-anomaly-detection/) |
| 7 | [Introduction to AI security](curriculum/02-intermediate/07-intro-to-ai-security.md) | 🔐 | [Threat model an AI chatbot](labs/intermediate/lab06-threat-model-ai-chatbot/) |

### 03 · Advanced — *"I can attack, defend, and govern AI systems"*
| # | Module | Track | Lab |
|---|---|---|---|
| 1 | [Adversarial machine learning](curriculum/03-advanced/01-adversarial-machine-learning.md) | 🔐 | [Evasion attacks](labs/advanced/lab07-evasion-attack/), [Data poisoning](labs/advanced/lab08-data-poisoning/) |
| 2 | [LLM and AI agent security](curriculum/03-advanced/02-llm-and-agent-security.md) | 🔐 | [Prompt injection sandbox](labs/advanced/lab09-prompt-injection-sandbox/) |
| 3 | [Red-teaming AI systems](curriculum/03-advanced/03-red-teaming-ai-systems.md) | 🔐 | [Prompt injection sandbox](labs/advanced/lab09-prompt-injection-sandbox/) |
| 4 | [AI governance, risk and compliance](curriculum/03-advanced/04-ai-governance-and-risk.md) | 🔐 | — |
| 5 | [Secure MLOps and the model supply chain](curriculum/03-advanced/05-secure-mlops-and-supply-chain.md) | 🔐 | [Model file scanning](labs/advanced/lab10-model-supply-chain/) |
| 6 | [AI-assisted defence](curriculum/03-advanced/06-ai-assisted-defence.md) | 🔐 | — |
| 7 | [Capstone projects](curriculum/03-advanced/07-capstone-projects.md) | All | — |

---

## Labs
All labs live in [`labs/`](labs/README.md). They need only Python 3.10+, `numpy`
and `scikit-learn`, run offline, and generate their own synthetic data.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python labs/foundational/lab01-hashing-and-integrity/integrity_check.py
```

## Resources
Curated, license-labelled links in [`resources/`](resources/README.md):
[frameworks & standards](resources/frameworks-and-standards.md) ·
[courses & videos](resources/courses-and-videos.md) ·
[papers & journals](resources/papers-and-journals.md) ·
[practice platforms, tools & datasets](resources/practice-tools-and-datasets.md) ·
[glossary](resources/glossary.md)

## Building the website locally
The website is generated from the same Markdown files with
[MkDocs](https://www.mkdocs.org/) (BSD-2-Clause) and the
[Material theme](https://squidfunk.github.io/mkdocs-material/) (MIT).
```bash
pip install -r requirements-docs.txt
python site_tools/prepare_docs.py
mkdocs serve          # open http://127.0.0.1:8000
```
Every push to `main` republishes the site to GitHub Pages automatically.

## Licensing at a glance
| What | License |
|---|---|
| Written content (modules, resource lists, lab guides) | [CC BY 4.0](LICENSE-CONTENT.md) |
| Code (`labs/**/*.py`) | [MIT](LICENSE) |
| Linked third-party material | Owner's own terms — linked, never copied ([policy](SOURCES_POLICY.md)) |

Please read [ETHICS.md](ETHICS.md) before doing any lab: test only what you own or
are authorised to test. Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

---

## About the author

I am a technologist exploring the intersection of **Software Development**, **Artificial Intelligence**, **Cybersecurity**, and **GRC (Governance, Risk, and Compliance)**.

- 📋 **GRC:** Creating security policy templates, risk assessments, and compliance frameworks.
- 🤖 **Artificial Intelligence:** Experimenting with LLMs, automation, and AI-powered tools.
- 🛡️ **Cybersecurity:** Practicing defensive security, scripting, and vulnerability analysis.
- 💻 **Software Development:** Building practical apps and prototypes through vibe coding.

📫 LinkedIn: www.linkedin.com/in/elizabeth-busingye-9b454249 · Email: ebusingye88@gmail.com
