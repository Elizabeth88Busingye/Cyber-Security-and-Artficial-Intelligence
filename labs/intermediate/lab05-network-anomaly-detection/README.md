# Lab 05 · Network Anomaly Detection

**Level:** Intermediate · **Module:** [2.6 ML for security](../../../curriculum/02-intermediate/06-ml-for-security.md) · **Time:** 45 min

## Goal
Use an unsupervised **Isolation Forest** to find unusual network flows in a
synthetic office network containing three hidden attacks: a port scan, slow
data exfiltration, and command-and-control (C2) beaconing.

## Run
```bash
python labs/intermediate/lab05-network-anomaly-detection/anomaly_detection.py
```

## What to look for
**Part 1 (no context):** the port scan is caught, but the anomaly "budget" is
spent on **legitimate nightly backups** — big, long, rare flows. Exfiltration
(which looks like a smaller backup) and beaconing are missed.

**Part 2 (with context):** once known backup jobs are excluded using the asset
inventory, all three attacks surface — along with a few dozen unusual but benign
web flows. Context, not a cleverer algorithm, made the difference.

Also note the feature engineering: byte counts are log-transformed (they are
heavy-tailed) and the destination port is replaced with its **rarity**, because a
port number is a category, not a quantity.

## Tasks
1. Change `contamination` to 0.01 and 0.05. How do detections and false positives change?
2. Beacons repeat at regular intervals. Design a feature that captures *periodicity* per destination (e.g. standard deviation of time between connections).
3. Map each attack to a MITRE ATT&CK technique (hint: T1046, T1041 / T1048, T1071).
4. Write the triage note an analyst would need for the top-scoring flow.

## Discussion
- Why is an anomaly detector better suited to *prioritising* investigations than *blocking* traffic?
- What risks come from excluding "known good" traffic? (Think: an attacker who hides inside the backup job.)
