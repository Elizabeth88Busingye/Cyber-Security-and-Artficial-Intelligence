# Module 3.5 · Secure MLOps and the Model Supply Chain

## Learning objectives
- Map the ML supply chain: data, code, dependencies, base models, pipelines, artefacts.
- Explain why some model serialisation formats can execute code, and choose safer alternatives.
- Apply provenance, signing and SBOM/AI-BOM practices to ML artefacts.
- Harden training and serving infrastructure.

## Core concepts

### The ML supply chain
```
Data sources ─► Data pipeline ─► Training code + dependencies ─► Base / pre-trained model
                                          │
                                          ▼
                            Training infrastructure (GPUs, notebooks, CI)
                                          │
                                          ▼
                Model artefact ─► Registry ─► Serving infrastructure ─► Application
```
Every arrow is a place where something can be swapped, tampered with or leaked.

### Unsafe model formats
Python's `pickle` format can contain instructions that **execute arbitrary code
when the file is loaded**. Many legacy model formats (including default PyTorch
`.pt`/`.pth` files in older versions, and `joblib` files) are pickle-based.
Loading a model from an untrusted source can therefore be equivalent to running
an untrusted program.

Safer practice:
- Prefer **safetensors** (tensors only, no code) or other data-only formats (ONNX for graphs).
- Use loader options that refuse arbitrary code (e.g. PyTorch's `weights_only=True`, the default in recent versions).
- **Scan** model files before loading (e.g. ModelScan by Protect AI, Apache-2.0; Fickling by Trail of Bits, LGPL-3.0).
- Never enable "trust remote code" options for models you have not reviewed.

### Provenance and integrity
- Pin models and datasets by **immutable revision/hash**, not "latest".
- **Sign** artefacts (e.g. Sigstore-based model signing) and verify before deployment.
- Record **build provenance** for training runs (frameworks such as SLSA describe levels of supply-chain integrity).
- Maintain an **SBOM** for software and an **AI-BOM** (models, datasets, versions,
  licenses) — CycloneDX supports ML-BOM.

### Data security
Training data can contain personal data, secrets and licensed content. Apply
classification, minimisation, access controls, lineage tracking and documented
legal basis/licences — copyright and licensing apply to datasets too.

### Hardening pipelines and serving
- Isolate training environments; least-privilege service accounts; no long-lived cloud keys in notebooks.
- Protect model registries like code repositories: access control, audit logs, review for promotion to production.
- Serving: authenticated endpoints, rate limits, input validation, resource limits, monitoring for extraction patterns, separate tenants.
- Patch ML frameworks and inference servers — they have CVEs like any software.
- Follow NIST SP 800-218 (SSDF) and its generative-AI community profile (SP 800-218A).

## Lab
[Lab 10 · Model supply chain](../../labs/advanced/lab10-model-supply-chain/) builds a
small static scanner that inspects pickle files **without loading them**, flags
dangerous imports, and verifies a model's SHA-256 against a pinned manifest.

## Check your understanding
1. Why is loading an untrusted pickle file similar to running an untrusted script?
2. What does pinning by hash protect against that pinning by version name does not?
3. Name three items you would record in an AI-BOM.
