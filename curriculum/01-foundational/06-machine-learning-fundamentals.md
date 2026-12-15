# Module 1.6 · Machine Learning Fundamentals

## Learning objectives
- Explain supervised, unsupervised and reinforcement learning with examples.
- Describe the train/validation/test workflow and why data must be split.
- Interpret accuracy, precision, recall, F1 and a confusion matrix.
- Recognise overfitting, data leakage and class imbalance.

## Core concepts

### What "learning" means
A machine-learning model is a function with adjustable **parameters**. Training
adjusts those parameters so that the function's outputs match examples. Instead of
writing rules ("if the URL contains `login` and an IP address, flag it"), we
show the model many labelled examples and let it find the rules.

### Three families
| Family | Data | Example in security |
|---|---|---|
| **Supervised** | Inputs with known labels | Classify emails as phishing / legitimate |
| **Unsupervised** | Inputs without labels | Cluster network flows to find unusual groups |
| **Reinforcement** | An agent receives rewards for actions | Automated penetration-testing research agents |

### The workflow
1. **Frame the problem** — what decision will the model support? What does a mistake cost?
2. **Collect and label data.**
3. **Engineer features** — turn raw data into numbers (URL length, number of dots…).
4. **Split** into training, validation and test sets.
5. **Train** on training data; **tune** on validation data.
6. **Evaluate once** on the held-out test set.
7. **Deploy and monitor** — real-world data drifts.

### Evaluating a classifier
For a phishing detector, call "phishing" the **positive** class.

|  | Predicted phishing | Predicted legitimate |
|---|---|---|
| **Actually phishing** | True positive (TP) | False negative (FN) — *missed attack* |
| **Actually legitimate** | False positive (FP) — *false alarm* | True negative (TN) |

- **Precision** = TP / (TP + FP) — of the alerts raised, how many were real?
- **Recall** = TP / (TP + FN) — of the real attacks, how many did we catch?
- **F1** — the harmonic mean of precision and recall.
- **Accuracy** = (TP + TN) / all — *misleading when classes are imbalanced.*

**Why accuracy misleads in security:** if 1 in 1,000 emails is phishing, a model
that says "legitimate" every time is 99.9% accurate and completely useless.

### Classic pitfalls
- **Overfitting** — the model memorises training data and fails on new data.
  Symptom: excellent training score, poor test score.
- **Data leakage** — information from the test set (or the future) sneaks into
  training, inflating scores. Example: splitting log events randomly when they
  should be split by time.
- **Class imbalance** — use precision/recall, class weights, or resampling.
- **Concept drift** — attackers adapt, so yesterday's patterns fade.

### A few algorithms to know
- **Logistic regression** — a weighted sum passed through a sigmoid; simple, interpretable.
- **Decision trees / random forests / gradient boosting** — strong on tabular data.
- **k-means** — groups points into k clusters.
- **Neural networks** — layered functions trained by gradient descent (Intermediate module 5).

## Exercises
Complete [Lab 03 · First classifier](../../labs/foundational/lab03-first-classifier/),
which trains a model on imbalanced synthetic data and shows why accuracy alone
is misleading.

## Check your understanding
1. A detector has precision 0.95 and recall 0.30. Describe what analysts would experience.
2. Why must the test set be used only once?
3. Give a security example of concept drift.

## Further reading
Free ML courses (Google ML Crash Course, Stanford, MIT) are in [courses & videos](../../resources/courses-and-videos.md).
