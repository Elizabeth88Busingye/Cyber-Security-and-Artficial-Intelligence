# Module 2.6 · Machine Learning for Security

## Learning objectives
- Identify security problems where ML helps — and where rules are better.
- Engineer features from URLs, logs and network flows.
- Build supervised and unsupervised detectors and evaluate them honestly.
- Explain the operational realities: base rates, drift, adversaries, explainability.

## Core concepts

### Where ML fits
| Problem | Typical approach |
|---|---|
| Spam / phishing detection | Supervised classification on email and URL features |
| Malware classification | Supervised learning on static or behavioural features |
| User and entity behaviour analytics (UEBA) | Unsupervised anomaly detection on per-user baselines |
| Network intrusion detection | Supervised (known attacks) + anomaly detection (unknowns) |
| Alert triage | Ranking/prioritising alerts for analysts |
| Fraud | Supervised + graph features |

**Use rules instead** when the logic is known, must be exact and explainable, or
data is scarce. The best systems combine both.

### Feature engineering examples
- *URL:* length, number of dots/hyphens/digits, presence of `@`, IP-address host,
  suspicious words, top-level domain, entropy of the domain name.
- *Login events:* hour of day, new device/country, failed-attempt count, travel speed
  between logins ("impossible travel").
- *Network flows:* bytes in/out, duration, packets, destination port, connection rate.

### The base-rate problem
Suppose 1 in 10,000 events is malicious and your detector has 99% recall and a 1%
false positive rate. On 1,000,000 events: ~99 true alerts and ~9,999 false
alerts. **Over 99% of alerts are false.** This is why precision at realistic base
rates — not accuracy — is the number that matters, and why thresholds must be tuned
with analysts.

### Honest evaluation
- Split by **time** (train on the past, test on the future) to mimic deployment.
- Avoid duplicates and near-duplicates across splits.
- Report precision, recall, and the false-positive rate at the operating threshold.
- Be wary of famous public benchmark datasets: some are old or have known labelling
  artefacts; results may not transfer.

### Anomaly detection
Algorithms such as **Isolation Forest** isolate points that are "easy to separate"
from the rest. Anomalies are not the same as attacks — a new backup job is
anomalous but benign — so anomaly scores are best used to **prioritise
investigation**, not to block automatically.

### The adversary adapts
Unlike weather forecasting, security ML faces an opponent who studies your model.
Expect evasion (Advanced module 1), feedback-loop poisoning (attackers reporting
their own malware as "not spam"), and drift. Plan for retraining, monitoring and
human review.

### Explainability
Analysts need to know *why* something was flagged. Prefer interpretable features,
show top contributing features, and log model versions with each decision.

## Exercises
- [Lab 04 · Phishing URL classifier](../../labs/intermediate/lab04-phishing-url-classifier/) — feature engineering + supervised learning + threshold tuning.
- [Lab 05 · Network anomaly detection](../../labs/intermediate/lab05-network-anomaly-detection/) — Isolation Forest on synthetic flows.

## Check your understanding
1. Recompute the base-rate example with a 0.1% false positive rate. What changes?
2. Why should you split security data by time?
3. Give an example of an anomaly that is not an attack, and an attack that is not anomalous.
