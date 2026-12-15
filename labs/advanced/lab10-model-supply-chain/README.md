# Lab 10 · Model Supply Chain: Scanning and Hash Pinning

**Level:** Advanced · **Module:** [3.5 Secure MLOps](../../../curriculum/03-advanced/05-secure-mlops-and-supply-chain.md) · **Time:** 45 min

## Goal
Understand why pickle-based model files can execute code, build a small
**static scanner** that inspects them **without loading them**, and refuse to deploy
a model whose hash doesn't match a pinned manifest.

## Safety
The "suspicious" sample references `os.getcwd` — a harmless function that only
returns the current folder name — to stand in for what a real attacker would
reference (such as a shell command). The script **never** calls `pickle.load`.
Generated files go to `output/` (git-ignored).

## Run
```bash
python labs/advanced/lab10-model-supply-chain/model_scanner.py
```

## What to look for
- `model_safe.pkl` and `model_safe.npz` pass: they contain only data.
- `model_suspicious.pkl` is blocked: the disassembly shows `STACK_GLOBAL` importing
  `posix.getcwd` (`nt.getcwd` on Windows) followed by `REDUCE`, which would **call it on load**.
- Changing a single byte of a pinned file makes the hash check fail → refuse to deploy.

## Tasks
1. Read the disassembly and explain, opcode by opcode, how the call is built.
2. Our scanner is teaching-grade. Craft a pickle (still with a harmless callable such as `os.getcwd`) that evades it using memo lookups (`BINGET`). Then fix the scanner. Compare with a maintained tool such as ModelScan (Apache-2.0) or Fickling (LGPL-3.0).
3. Convert the weights to **safetensors** (`pip install safetensors`) and explain why that format cannot carry code.
4. Turn the scan + hash check into a CI step that fails the build on `BLOCK` (Capstone E).
5. Draft an AI-BOM entry (model name, version, source, hash, license, training-data summary) for the safe model.

## Discussion
- Why does "pin by hash" protect against a compromised model registry while "pin by version tag" does not?
- What other ML artefacts can carry code? (Notebooks, custom model code loaded with "trust remote code", Keras Lambda layers, tokenizer scripts.)
