# Papers and Journals

*Last reviewed: December 2026.* Papers on arXiv are free to read, but each is under
the license its authors chose (often arXiv's non-exclusive distribution license, which
does **not** permit re-hosting). **Link and cite; never re-upload PDFs or copy figures.**

## Landmark papers

### Foundations of modern AI
| Paper | Link | Why read it | Modules |
|---|---|---|---|
| Vaswani et al. (2017) *Attention Is All You Need* | [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) | The transformer architecture | 2.5 |

### Machine learning for security
| Paper | Link | Why read it | Modules |
|---|---|---|---|
| Sommer & Paxson (2010) *Outside the Closed World: On Using Machine Learning for Network Intrusion Detection* | [DOI:10.1109/SP.2010.25](https://doi.org/10.1109/SP.2010.25) | Why anomaly detection is harder in security than elsewhere | 2.6 |
| Arp et al. (2022) *Dos and Don'ts of Machine Learning in Computer Security* | [arXiv:2010.09470](https://arxiv.org/abs/2010.09470) | Common pitfalls (leakage, bias, base rates) | 2.6 |
| Anderson & Roth (2018) *EMBER: An Open Dataset for Training Static PE Malware ML Models* | [arXiv:1804.04637](https://arxiv.org/abs/1804.04637) | A benchmark malware-feature dataset | 2.6 |

### Adversarial machine learning
| Paper | Link | Why read it | Modules |
|---|---|---|---|
| Szegedy et al. (2013) *Intriguing Properties of Neural Networks* | [arXiv:1312.6199](https://arxiv.org/abs/1312.6199) | Discovery of adversarial examples | 3.1 |
| Goodfellow, Shlens & Szegedy (2014) *Explaining and Harnessing Adversarial Examples* | [arXiv:1412.6572](https://arxiv.org/abs/1412.6572) | FGSM; linearity explanation | 3.1, Lab 07 |
| Papernot et al. (2016) *Practical Black-Box Attacks against Machine Learning* | [arXiv:1602.02697](https://arxiv.org/abs/1602.02697) | Transferability and substitute models | 3.1 |
| Carlini & Wagner (2016) *Towards Evaluating the Robustness of Neural Networks* | [arXiv:1608.04644](https://arxiv.org/abs/1608.04644) | Strong optimisation-based attacks | 3.1 |
| Madry et al. (2017) *Towards Deep Learning Models Resistant to Adversarial Attacks* | [arXiv:1706.06083](https://arxiv.org/abs/1706.06083) | PGD and adversarial training | 3.1, Lab 07 |
| Athalye, Carlini & Wagner (2018) *Obfuscated Gradients Give a False Sense of Security* | [arXiv:1802.00420](https://arxiv.org/abs/1802.00420) | Why defences must face adaptive attacks | 3.1 |
| Biggio & Roli (2017) *Wild Patterns: Ten Years After the Rise of Adversarial Machine Learning* | [arXiv:1712.03141](https://arxiv.org/abs/1712.03141) | Survey and history | 3.1 |
| Gu, Dolan-Gavitt & Garg (2017) *BadNets* | [arXiv:1708.06733](https://arxiv.org/abs/1708.06733) | Backdoors via the supply chain | 3.1, Lab 08 |
| Researchers from Anthropic, the UK AI Security Institute & the Alan Turing Institute (2025) *Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples* | [arXiv:2510.07192](https://arxiv.org/abs/2510.07192) | Backdoors with a small, fixed number of documents | 3.1, Lab 08 |
| Hubinger et al. (2024) *Sleeper Agents* | [arXiv:2401.05566](https://arxiv.org/abs/2401.05566) | Backdoored behaviour persisting through safety training | 3.1 |

### Privacy and model theft
| Paper | Link | Why read it | Modules |
|---|---|---|---|
| Shokri et al. (2016) *Membership Inference Attacks against Machine Learning Models* | [arXiv:1610.05820](https://arxiv.org/abs/1610.05820) | Was this record in the training set? | 3.1 |
| Tramèr et al. (2016) *Stealing Machine Learning Models via Prediction APIs* | [arXiv:1609.02943](https://arxiv.org/abs/1609.02943) | Model extraction | 3.1 |
| Carlini et al. (2020) *Extracting Training Data from Large Language Models* | [arXiv:2012.07805](https://arxiv.org/abs/2012.07805) | Memorisation and data extraction | 3.1 |

### LLM and agent security
| Paper | Link | Why read it | Modules |
|---|---|---|---|
| Perez & Ribeiro (2022) *Ignore Previous Prompt: Attack Techniques for Language Models* | [arXiv:2211.09527](https://arxiv.org/abs/2211.09527) | Early systematic prompt injection study | 3.2 |
| Greshake et al. (2023) *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection* | [arXiv:2302.12173](https://arxiv.org/abs/2302.12173) | Defines indirect prompt injection | 3.2, Lab 09 |
| Wei, Haghtalab & Steinhardt (2023) *Jailbroken: How Does LLM Safety Training Fail?* | [arXiv:2307.02483](https://arxiv.org/abs/2307.02483) | Why jailbreaks work | 3.3 |
| Zou et al. (2023) *Universal and Transferable Adversarial Attacks on Aligned Language Models* | [arXiv:2307.15043](https://arxiv.org/abs/2307.15043) | Automated adversarial suffixes | 3.3 |
| Ganguli et al. (2022) *Red Teaming Language Models to Reduce Harms* | [arXiv:2209.07858](https://arxiv.org/abs/2209.07858) | Methods and lessons from large-scale red-teaming | 3.3 |
| Debenedetti et al. (2024) *AgentDojo* | [arXiv:2406.13352](https://arxiv.org/abs/2406.13352) | Benchmark for prompt-injection attacks and defences on agents | 3.2 |
| Debenedetti et al. (2025) *Defeating Prompt Injections by Design* (CaMeL) | [arXiv:2503.18813](https://arxiv.org/abs/2503.18813) | Capability-based architecture against injection | 3.2, Lab 09 |

## Open-access journals and venues
| Venue | Access | Notes |
|---|---|---|
| [arXiv cs.CR (Cryptography and Security)](https://arxiv.org/list/cs.CR/recent) and [cs.LG](https://arxiv.org/list/cs.LG/recent) | Free preprints | Not peer-reviewed — check whether a paper was later published |
| [USENIX Security Symposium](https://www.usenix.org/conferences) | Open access | USENIX makes proceedings free to read |
| [NDSS Symposium](https://www.ndss-symposium.org/) | Open access papers | Network and distributed system security |
| [Journal of Cybersecurity](https://academic.oup.com/cybersecurity) | Open access (Oxford University Press) | Interdisciplinary: technical, economic, legal, policy |
| [Journal of Machine Learning Research (JMLR)](https://www.jmlr.org/) | Open access | Leading ML journal |
| [Transactions on Machine Learning Research (TMLR)](https://jmlr.org/tmlr/) | Open access | Peer-reviewed ML journal |
| IEEE S&P, ACM CCS | Mixed — many authors post free copies | Top security conferences; look for the authors' own copy or arXiv version |

> How to read a paper efficiently: abstract → figures → conclusion → introduction → method. Write a 5-sentence summary **in your own words** for your notes.
