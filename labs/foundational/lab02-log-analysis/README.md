# Lab 02 · Log Analysis

**Level:** Foundational · **Modules:** [1.3 Linux](../../../curriculum/01-foundational/03-linux-and-command-line.md), [1.5 Python](../../../curriculum/01-foundational/05-python-for-security-and-ai.md), [2.3 Detection](../../../curriculum/02-intermediate/03-detection-and-logging.md) · **Time:** 45 min

## Goal
Parse an SSH authentication log, summarise failures, distinguish **password
spraying** from **brute force**, and write a simple detection rule.

The script generates its own synthetic log using IP ranges reserved for
documentation (RFC 5737), so no real addresses or personal data are involved.

## Run
```bash
python labs/foundational/lab02-log-analysis/log_analysis.py
```

## Expected output (abridged)
```
== Failed logins by source IP ==
  203.0.113.66    25
  198.51.100.23   8
...
== ALERTS: brute force followed by success (ATT&CK T1110 -> T1078) ==
  [HIGH] 14:01:50 203.0.113.66 logged in as 'deploy' after 25 failures in 5 min
```

## Tasks
1. Explain why `198.51.100.23` did not trigger the alert, even though it is clearly malicious. Write a second rule that catches it.
2. Find the busiest hour for failures (hint: `Counter(e["time"].hour ...)`).
3. Equivalent shell pipeline: reproduce the "failed logins by IP" table with `grep | awk | sort | uniq -c`.
4. Lower the threshold to 3. How many alerts do normal office users now trigger? What does that teach you about tuning?

## Discussion
- Which response actions would you take for the alert?
- What additional log sources would confirm what the attacker did after logging in?
