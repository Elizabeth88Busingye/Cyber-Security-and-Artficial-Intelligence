# Lab 03 · Your First Classifier (and Why Accuracy Lies)

**Level:** Foundational · **Module:** [1.6 ML fundamentals](../../../curriculum/01-foundational/06-machine-learning-fundamentals.md) · **Time:** 40 min

## Goal
Train a classifier for suspicious logins on synthetic, imbalanced data; compare it
with a baseline that always says "benign"; and explore the precision/recall trade-off.

## Run
```bash
python labs/foundational/lab03-first-classifier/first_classifier.py
```

## What to look for
- The baseline scores ~98% **accuracy** yet catches **zero** attacks (recall 0).
- The real model catches almost every attack (recall ≈0.98) while raising some false alarms. Accuracy barely moves (0.98 → 0.996), so it hides the difference that matters: use precision and recall.
- Raising the threshold reduces alerts and raises precision, at the cost of recall.
- Coefficients show which features drive decisions — a first step toward explainability.

## Tasks
1. Remove `class_weight="balanced"`. What happens to recall? Why?
2. Your SOC can handle 30 alerts per day from this detector. Which threshold would you choose?
3. Swap in `RandomForestClassifier`. Does it beat logistic regression? Is it as explainable?
4. Change `malicious_rate` to 0.002. What happens to precision at the same threshold? (Base-rate effect.)
