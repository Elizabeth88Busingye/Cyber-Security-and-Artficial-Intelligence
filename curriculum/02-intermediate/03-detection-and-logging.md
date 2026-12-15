# Module 2.3 · Detection Engineering and Logging

## Learning objectives
- Identify which log sources answer which security questions.
- Describe how a SIEM collects, normalises and correlates events.
- Write detection logic and map it to MITRE ATT&CK techniques.
- Measure and tune detections to manage false positives.

## Core concepts

### You can't detect what you don't log
| Question | Log source |
|---|---|
| Who logged in, from where? | Identity provider, `auth.log`, Windows Security events |
| What ran on this machine? | EDR telemetry, Sysmon, process audit logs |
| What did it talk to? | DNS logs, firewall/proxy logs, flow records |
| What did users do in the cloud? | Cloud audit logs (e.g. AWS CloudTrail, Azure Activity Log) |
| What did the AI system do? | Prompt/response logs, tool-call logs, retrieval logs |

Logs need **accurate timestamps (synchronised clocks), retention, integrity
protection** and **privacy controls** — prompt logs, for instance, may contain
personal data.

### The SIEM pipeline
**Collect → parse/normalise → enrich (threat intel, asset info) → correlate →
alert → triage.** Open-source options such as Wazuh or the Elastic stack let you
build one in a lab.

### MITRE ATT&CK
ATT&CK is a free knowledge base of adversary **tactics** (the "why", e.g. Initial
Access, Persistence, Exfiltration) and **techniques** (the "how", e.g. T1110 Brute
Force, T1059 Command and Scripting Interpreter). Mapping detections to technique
IDs shows your **coverage** and gaps, and gives teams a shared language.

### Anatomy of a detection
```
name:        Possible SSH brute force followed by success
attack:      T1110 (Brute Force), T1078 (Valid Accounts)
logic:       >= 10 failed logins from one source IP within 5 minutes
             AND a successful login from the same IP within 10 minutes after
data:        Linux auth logs
false +ves:  Users who forgot passwords; vulnerability scanners (allow-list them)
response:    Disable account, review session activity, block IP
```
The **Sigma** project offers a vendor-neutral YAML format for sharing detection
rules (open source; check each rule's license).

### Signatures vs behaviours vs anomalies
- **Indicator-based** (bad IPs/hashes): precise but brittle — attackers change them.
- **Behaviour-based** (e.g. Office spawning PowerShell): robust, needs tuning.
- **Anomaly-based** (ML, Intermediate module 6): finds the unknown, but noisy.

The "Pyramid of Pain" idea: the higher up you detect (tools and behaviours rather
than hashes and IPs), the more it costs the attacker to evade you.

### Measuring detections
Track true/false positive rates, time to detect, and alert volume per analyst.
A detection that fires 500 times a day and is always ignored is worse than none.

## Exercises
1. Extend [Lab 02](../../labs/foundational/lab02-log-analysis/) to implement the brute-force-then-success detection above.
2. Pick three ATT&CK techniques relevant to a small business and name the log source you would need for each.
3. Write a detection idea for an AI agent that suddenly calls a tool it has never used before.

## Check your understanding
1. Why are IP-based indicators "low pain" for attackers?
2. What is the purpose of mapping detections to ATT&CK?
3. What privacy concerns arise from logging LLM prompts?
