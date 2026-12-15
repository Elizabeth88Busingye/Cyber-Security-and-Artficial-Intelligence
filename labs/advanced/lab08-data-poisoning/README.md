# Lab 08 · Data Poisoning: Label Flipping and Backdoors

**Level:** Advanced · **Module:** [3.1 Adversarial ML](../../../curriculum/03-advanced/01-adversarial-machine-learning.md) · **Time:** 60 min

## Goal
Poison a classifier's training data in two ways, measure the damage, and test two
simple defences — honestly, including where they fall short.

## Run
```bash
python labs/advanced/lab08-data-poisoning/data_poisoning.py
```
(Takes ~10 seconds.)

## What to look for
**Part 1 — label flipping.** As the attacker relabels more malware as benign,
malware recall falls steadily (≈0.89 → ≈0.52 at 40%). The k-NN sanitisation
defence removes hundreds of points but barely helps: with overlapping classes it
cannot tell poisoned labels from naturally ambiguous samples.

**Part 2 — backdoor.** Just **1.5%** poisoned samples carrying a trigger make
triggered malware almost undetectable (≈1% detection), while clean accuracy is
unchanged — **normal testing would never notice.** Outlier detection catches some
poisoned samples, but leaving even ~24 of them is enough to keep most of the backdoor working.

## Tasks
1. Increase `contamination` in the Isolation Forest until the backdoor is gone. What does that cost in discarded legitimate data?
2. Make the trigger subtle: set `TRIGGER_VALUE = 2.5`. Does outlier detection still help?
3. Defend by **provenance** instead: imagine each sample has a `source` field and the poison came from one untrusted feed. Implement "train only on trusted sources" and compare.
4. Write a test that would detect this backdoor if you *knew* the trigger. Why is that rarely possible in practice?

## Discussion
- Where could poisoned data enter a real security ML pipeline? (User "not spam" reports, threat-intel feeds, scraped web data, fine-tuning datasets.)
- Why does research show LLM backdoors may need only a roughly constant number of poisoned documents, regardless of model size — and what does that mean for web-scale training data?
