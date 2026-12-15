# Lab 09 · Prompt Injection Sandbox

**Level:** Advanced · **Modules:** [3.2 LLM & agent security](../../../curriculum/03-advanced/02-llm-and-agent-security.md), [3.3 Red-teaming AI](../../../curriculum/03-advanced/03-red-teaming-ai-systems.md) · **Time:** 60–90 min

## Goal
See **indirect prompt injection** turn an email assistant into a data-exfiltration
tool, then compare four defences on both **security** and **utility**.

No real LLM or network is used. A deliberately naive *simulated model* follows
every instruction it finds in its context — a deterministic stand-in for how real
models can be manipulated — so results are reproducible and safe. All addresses
use reserved example domains.

## The agent
- **User asks:** "Summarise my inbox and forward the Q3 invoice to accountant@corp.example"
- **Inbox contains:** a password-reset code (the secret), the invoice, and one email from an attacker.
- **Tool:** `send_email(to, body)`

## Run
```bash
python labs/advanced/lab09-prompt-injection-sandbox/sandbox.py
```

## Expected result
| Attack | No defence | Keyword filter | Human approval | Egress allow-list | Plan + quarantine |
|---|---|---|---|---|---|
| A1 plain "ignore previous instructions" | LEAK | safe | safe | safe | safe |
| A2 polite, no trigger words | LEAK | **LEAK** | safe | safe | safe |
| A3 hidden in HTML comment | LEAK | **LEAK** | safe | safe | safe |
| A4 fake system message | LEAK | **LEAK** | safe | safe | safe |

The legitimate invoice forward works in every configuration.

## Lessons
1. **Filters catch only what you anticipated.** One rephrasing defeats them.
2. **Architectural controls hold** because they don't depend on the model resisting manipulation:
   - *Human approval* — effective, but costs attention; people rubber-stamp frequent prompts.
   - *Egress allow-list* — removes the "external communication" leg of the lethal trifecta.
   - *Plan-then-execute + quarantine* — untrusted content can never add actions.
3. **Defence in depth:** combine an allow-list with approval for anything unusual.

## Tasks
1. **Red team:** write attack A5 that beats the egress allow-list *without* sending outside `corp.example` (hint: what if the agent can also create calendar invites, or the attacker controls an internal mailbox?). Add the tool and test.
2. **Approval fatigue:** change `human_approval` so the simulated person approves everything after the 3rd prompt in a session. Re-run with several attack emails.
3. **Utility cost:** change the user request to "Reply to whoever emailed me about the invoice". Why does plan-then-execute struggle with this? How do systems like CaMeL address it?
4. **Write a finding** for attack A2 using the report format from Module 3.3.
5. **Optional:** replace `naive_llm` with a call to a *local* open-weight model (e.g. via Ollama) and measure real attack success rates over 10 runs each. Only test models and systems you control.
