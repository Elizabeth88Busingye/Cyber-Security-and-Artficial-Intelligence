# Module 3.1 · Adversarial Machine Learning

## Learning objectives
- Use the NIST adversarial ML taxonomy to classify attacks by lifecycle stage, goal, and attacker knowledge.
- Implement a gradient-based evasion attack and measure its effect.
- Demonstrate data poisoning and backdoors, and evaluate defences.
- Explain privacy attacks (membership inference, model inversion, extraction) and their mitigations.

## Core concepts

### A taxonomy
NIST AI 100-2 (*Adversarial Machine Learning: A Taxonomy and Terminology of
Attacks and Mitigations*, 2025 edition) organises attacks by:
- **When** — training time (poisoning) vs deployment time (evasion, privacy, prompt attacks).
- **Attacker goal** — availability breakdown, integrity violation, privacy compromise, and (for generative AI) misuse enablement.
- **Attacker knowledge** — white-box (full access to model), grey-box, black-box (query access only).

### Evasion: adversarial examples
A tiny, carefully chosen change to an input can flip a model's decision. The
**Fast Gradient Sign Method** (FGSM, Goodfellow et al., 2014) computes the
gradient of the loss with respect to the input and steps each feature by ±ε in the
direction that increases loss:

    x_adv = x + ε · sign(∇ₓ Loss(model(x), y_true))

**Projected Gradient Descent (PGD)** repeats smaller steps, projecting back into the
allowed ε-region each time, and is a stronger standard benchmark attack.

In security, the "allowed change" must keep the input *functional*: malware must
still run, a phishing page must still phish. Real-world evasion is about **feature
space vs problem space** — some features are cheap for attackers to change (URL
length), others are expensive (domain age).

**Black-box** attackers can still succeed through **transferability** (attacks
crafted on a substitute model often transfer) or by querying and estimating
gradients.

### Defences against evasion
| Defence | Idea | Caveat |
|---|---|---|
| Adversarial training | Train on adversarial examples | Costly; robust to the attacks trained on |
| Robust features | Prefer features attackers can't cheaply change | Requires domain expertise |
| Ensembles / input transformations | Harder to attack every component | Often broken by adaptive attacks |
| Certified robustness | Mathematical guarantee within a radius | Limited scale and radius |
| Monitoring query patterns | Detect probing | Doesn't stop transferred attacks |

Lesson from the research literature: **evaluate defences against adaptive
attackers** who know the defence. Many published defences fell to that test.

### Poisoning and backdoors
- **Availability poisoning** — degrade overall accuracy (e.g. label flipping).
- **Targeted poisoning** — cause specific inputs to be misclassified.
- **Backdoors** — a hidden **trigger** (a pixel pattern, a phrase) makes the model
  output the attacker's chosen label, while behaving normally otherwise (BadNets).
- **LLM-era poisoning** — web-scale training data, fine-tuning sets and RAG corpora
  are all poisonable; research has shown that a small, roughly constant number of
  poisoned documents can implant a backdoor even in large models.

Defences: data provenance and curation, deduplication, outlier and influence
analysis, training on trusted subsets, backdoor scanning, and evaluating models on
held-out trusted data before deployment.

### Privacy attacks
- **Membership inference** — was this record in the training set? (Exploits
  overconfidence on training data.)
- **Model inversion / attribute inference** — reconstruct sensitive features.
- **Training data extraction** — prompt a generative model to regurgitate memorised text.
- **Model extraction** — copy a model's behaviour through queries.

Defences: differential privacy in training, regularisation, limiting output detail
(labels instead of probabilities), rate limiting, and monitoring for extraction-style
query patterns.

## Labs
- [Lab 07 · Evasion attack](../../labs/advanced/lab07-evasion-attack/) — FGSM against a logistic-regression malware-style classifier, then adversarial training.
- [Lab 08 · Data poisoning](../../labs/advanced/lab08-data-poisoning/) — label flipping and a backdoor trigger, then a simple defence.

## Check your understanding
1. Why does a white-box attacker need the gradient with respect to the *input*, not the weights?
2. Why are many security features "un-perturbable" in practice, and how does that help defenders?
3. Why might returning only class labels (not probabilities) reduce privacy and extraction risk?

## Further reading
Goodfellow et al.; Szegedy et al.; Madry et al.; Carlini & Wagner; Gu et al. (BadNets); Shokri et al.; Tramèr et al.; Biggio & Roli — see [papers](../../resources/papers-and-journals.md). NIST AI 100-2 E2025 — see [frameworks](../../resources/frameworks-and-standards.md).
