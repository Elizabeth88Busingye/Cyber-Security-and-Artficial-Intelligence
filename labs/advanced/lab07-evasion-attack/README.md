# Lab 07 · Evasion Attacks and Adversarial Training

**Level:** Advanced · **Module:** [3.1 Adversarial ML](../../../curriculum/03-advanced/01-adversarial-machine-learning.md) · **Time:** 60 min

## Goal
Attack a malware-style classifier with the **Fast Gradient Sign Method (FGSM)**,
see how realistic constraints change the picture, and harden the model with
**adversarial training**. The classifier is written from scratch in NumPy so every
gradient is visible. Data is synthetic feature vectors — no malware involved.

## Run
```bash
python labs/advanced/lab07-evasion-attack/evasion_attack.py
```

## What to look for
1. **Unrestricted FGSM** drives detection from ~96% to near 0% at ε = 1.5. In
   feature space, the model is fragile.
2. **Realistic attacker** (only "cheap" features such as file size or entropy can
   be changed without breaking the malware): the attack is much weaker. Feature
   choice is a defence.
3. **Adversarial training** shifts weight from cheap to costly features. Detection
   under attack rises sharply (≈0.56 → ≈0.90 at ε = 1.5), but **clean accuracy
   drops a few points** — the classic robustness/accuracy trade-off.

## Key code
```python
def input_gradient(self, X, y):
    return np.outer(self.proba(X) - y, self.w)     # dLoss/dx for logistic regression

x_adv = x + eps * np.sign(grad)                      # FGSM
```

## Tasks
1. Implement **PGD**: 10 steps of size ε/4, clipping the total change to ±ε each step. Is it stronger than FGSM here? (For a linear model, think about why.)
2. Attack the *robust* model with an unrestricted FGSM. Is it robust to attacks it wasn't trained on?
3. Mark `is_signed` as cheap (e.g. attackers using stolen code-signing certificates). Re-run. What happens?
4. Transferability: train a second model on a different random split, craft attacks on it, and test them against the first.

## Discussion
- Why is "evaluate against an adaptive attacker" the golden rule for defences?
- What does "feature space vs problem space" mean for malware detection?
