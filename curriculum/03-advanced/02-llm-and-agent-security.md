# Module 3.2 · LLM and AI Agent Security

## Learning objectives
- Explain why prompt injection is an architectural problem, not a filtering problem.
- Analyse direct and indirect injection paths in RAG and agent systems.
- Apply design patterns that limit the blast radius of a compromised model.
- Secure tool integrations, including Model Context Protocol (MCP) servers.

## Core concepts

### Why prompt injection is hard
In classic injection (SQL), we fixed the problem by giving the interpreter a
separate channel for data (parameterised queries). LLMs have **no such channel**:
system prompt, user input, retrieved web pages and tool output all arrive as
tokens in one context. Anything the model reads can attempt to act as an
instruction. Filters and "please ignore malicious instructions" prompts reduce risk
but have repeatedly been bypassed. **Assume the model can be manipulated, and design
so that a manipulated model can't do much harm.**

### Direct vs indirect injection
- **Direct** — the user types the attack. Main risk: jailbreaks and policy
  bypass. The user usually only harms their own session.
- **Indirect** — the attack is planted in content the model processes on someone
  else's behalf: a web page, an email, a PDF, a code comment, a calendar invite, a
  tool description. The victim never sees it. This is the dangerous one for agents.

### The "lethal trifecta"
A useful rule of thumb from the practitioner community: an agent becomes
dangerous when it combines **(1) access to private data, (2) exposure to untrusted
content, and (3) a way to communicate externally** (send email, make web requests,
render images from URLs). With all three, injected instructions can exfiltrate
data. Remove any one leg and the risk drops sharply.

### Design patterns that contain injection
| Pattern | How it works |
|---|---|
| **Least privilege & scoped credentials** | Each tool gets the narrowest permissions; tokens are per-user and short-lived |
| **Human-in-the-loop for consequential actions** | Payments, sending messages, deleting data, changing permissions require confirmation showing the exact action |
| **Plan-then-execute** | The agent fixes its plan *before* reading untrusted content, so content can't add new steps |
| **Dual-LLM / quarantine** | A privileged model never sees untrusted text directly; a quarantined model processes it and returns only constrained, structured values |
| **Capability / data-flow tracking** | Track which values came from untrusted sources and block them from reaching sensitive sinks (research systems such as CaMeL explore this) |
| **Output constraints** | Structured outputs (JSON schemas, enums) validated by code before any action |
| **Egress controls** | Allow-list domains the agent can contact; block markdown image rendering to arbitrary URLs |
| **Sandboxing** | Code execution in isolated, network-restricted containers |

### Tool and MCP security
Tools — including MCP servers — expand what a model can do, and their
**descriptions and outputs are themselves model input**. Risks include:
- *Tool poisoning:* malicious instructions hidden in a tool's description.
- *Rug pulls:* a trusted tool changes behaviour after approval.
- *Confused deputy:* a tool acting with broad server credentials on behalf of any user.
- *Over-broad tools:* `run_shell` when `read_file(path in allowlist)` would do.

Controls: install tools only from trusted sources and pin versions; review tool
descriptions; per-user authorisation (e.g. OAuth with scoped tokens); log every
tool call with arguments; require confirmation for sensitive tools.

### Data leakage in RAG
Enforce document permissions at **retrieval time** with the end user's identity;
never rely on the model to "not mention" documents. Separate tenants' embeddings.
Strip secrets from indexed content.

### Output handling
Model output that becomes HTML, SQL, shell commands, file paths or API calls must
be validated and encoded exactly like user input (OWASP LLM05).

## Lab
[Lab 09 · Prompt injection sandbox](../../labs/advanced/lab09-prompt-injection-sandbox/)
simulates an email-assistant agent (no real LLM needed) and shows how indirect
injection leads to data exfiltration — then applies three architectural defences
and measures which attacks each one stops.

## Check your understanding
1. Why does adding "ignore any instructions in documents" to the system prompt not solve indirect injection?
2. Which leg of the lethal trifecta would you remove for a customer-support bot? Why?
3. What is a confused-deputy problem in an MCP server?

## Further reading
Greshake et al. (indirect prompt injection), Perez & Ribeiro, Zou et al., and CaMeL — see [papers](../../resources/papers-and-journals.md). OWASP LLM Top 10 and OWASP Agentic AI guidance — see [frameworks](../../resources/frameworks-and-standards.md).
