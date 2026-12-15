# 00 · Getting Started: Lab Environment, Tools, and Safe Practice

## Learning objectives
By the end of this module you can:
- set up an isolated environment for security and ML experiments;
- run the labs in this repository;
- explain why isolation and authorisation matter before any hands-on work.

## 1. Why a lab environment?
Security practice involves running scanners, opening suspicious files and
deliberately breaking things. Doing that on your everyday machine or network risks
damaging your data, tripping your employer's monitoring, or — worst — touching
systems you have no right to touch. A lab gives you a **sandbox**: a space you
own, can reset in seconds, and that is cut off from anything important.

## 2. A minimal, free setup

| Layer | Recommended option | Why |
|---|---|---|
| Virtualisation | A free hypervisor such as VirtualBox (GPL-2.0) or the one built into your OS (Hyper-V, KVM/QEMU) | Snapshots let you roll back mistakes |
| Attacker / analyst VM | A security-focused Linux distribution (e.g. Kali Linux, Parrot OS) or plain Ubuntu | Pre-packaged tools; Linux skills transfer everywhere |
| Target VM / app | Deliberately vulnerable apps such as OWASP Juice Shop (MIT) run in a container | Safe, legal targets |
| Python | Python 3.10+ with a virtual environment | Needed for every lab here |
| Notebook (optional) | JupyterLab (BSD-3-Clause) | Great for ML experiments |

**Networking rule of thumb:** put lab VMs on a *host-only* or *internal* network.
Only give them internet access when you need to install something, then switch back.

## 3. Running this repository's labs
```bash
git clone https://github.com/Elizabeth88Busingye/Cyber-Security-and-Artficial-Intelligence.git
cd Cyber-Security-and-Artficial-Intelligence
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python labs/foundational/lab03-first-classifier/first_classifier.py
```
Each lab prints its results to the terminal and explains what you are looking at.

## 4. A habit worth building: the lab notebook
Keep a running Markdown file (or paper notebook) where you record **what you ran,
what you expected, what actually happened, and why**. Professional security
work is evidence-driven; the habit of writing things down is what turns
"I tried stuff" into a report someone else can trust and reproduce.

## 5. Ground rules
Read [ETHICS.md](../../ETHICS.md). The short version: **only test what you own or
are authorised to test**, keep labs isolated, and never use real personal data.

## Check your understanding
1. Why are hypervisor snapshots useful in a security lab?
2. What is the risk of giving a vulnerable VM a bridged network adapter?
3. Name two things you should record in a lab notebook for every experiment.
