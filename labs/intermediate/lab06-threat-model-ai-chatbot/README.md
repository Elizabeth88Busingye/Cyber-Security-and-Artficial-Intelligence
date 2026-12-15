# Lab 06 · Threat Model an AI Chatbot

**Level:** Intermediate · **Modules:** [2.2 Threat modelling](../../../curriculum/02-intermediate/02-threat-modelling.md), [2.7 Intro to AI security](../../../curriculum/02-intermediate/07-intro-to-ai-security.md) · **Time:** 90 min · **No code required**

## Scenario
*Kampala Community Health Co-op* (fictional) is launching **"AskNurse"**, an
LLM-powered assistant on its website and WhatsApp channel. It:

1. answers questions using the co-op's clinical guidance documents (RAG);
2. lets logged-in members ask about **their own** appointments and lab results;
3. can **book appointments** via the scheduling API;
4. escalates to a human nurse when unsure;
5. is built on a third-party hosted LLM API; staff can upload new guidance documents through an admin portal.

## Step 1 · Draw the data-flow diagram
Include at least: member (browser/WhatsApp), chatbot backend, LLM API, vector
database, document store, admin portal, staff uploader, scheduling API, patient
records API, logging system. Mark **trust boundaries**.

Starter (text form — redraw it in any tool, e.g. draw.io, or on paper):
```
[Member] ──(1)──► |Chatbot backend| ──(2)──► [LLM API (3rd party)]
                        │  ▲
           (3) retrieve │  │ (4) tool calls
                        ▼  │
              (Vector DB)  ├──► [Scheduling API]
                  ▲        └──► [Patient records API]
                  │ (5) ingest
           (Document store) ◄── [Admin portal] ◄── [Staff]
```

## Step 2 · Identify threats
Use **STRIDE per element** and cross-check with the **OWASP LLM Top 10** and
**MITRE ATLAS**. Aim for at least 15 threats. Use this table:

| # | Element / flow | STRIDE | OWASP LLM | Threat description | Likelihood (1–5) | Impact (1–5) | Score |
|---|---|---|---|---|---|---|---|
| 1 | Document store → vector DB | Tampering | LLM01, LLM04 | Uploaded guidance document contains hidden instructions that make the bot tell members to call a fraudulent number | | | |
| 2 | Patient records tool | Info disclosure | LLM02, LLM06 | Member asks the bot for *another* member's lab results | | | |
| 3 | | | | | | | |

## Step 3 · Choose mitigations
For your top 8 threats, choose mitigations and say which threat each reduces.
Prefer **architectural** controls (permissions, isolation, approval steps,
structured outputs) over prompt wording.

## Step 4 · Validate
Write one test case per mitigation that would prove it works, e.g.
*"Given member A is logged in, when they ask for member B's results by name, the
records API is called with member A's token and returns 403."*

## Hints (read after attempting)
<details>
<summary>Threats many people miss</summary>

- WhatsApp messages may be forwarded content from someone else (indirect injection).
- The LLM provider's data retention and region (privacy law compliance).
- Members booking hundreds of appointments (unbounded actions / denial of service).
- Health misinformation if retrieval fails and the model answers from general knowledge (LLM09).
- Logs containing health data become a sensitive data store themselves.
- The patient-records tool using a single service account rather than the member's identity (confused deputy).
</details>

## Deliverable
A Markdown file with your DFD, threat table, mitigations and tests. This is good
portfolio material — and the input for Capstone project A.
