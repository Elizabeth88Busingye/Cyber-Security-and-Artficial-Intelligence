"""Lab 10 - Model supply chain: static pickle scanning and hash pinning.

Creates three "model" files in ./output/:
  * model_safe.pkl      - plain weights (dict of lists of floats)
  * model_suspicious.pkl - weights PLUS a hidden callable reference. It points at a
                           harmless function (os.getcwd) so nothing bad can happen,
                           but a real attacker would reference something like os.system.
  * model_safe.npz      - the same weights in a data-only NumPy format
It then scans each file WITHOUT loading it, and verifies hashes against a pinned
manifest.

Run:  python model_scanner.py
Never call pickle.load() on files you do not trust - that is the whole point.
"""
import hashlib
import json
import os
import pickle
import pickletools
import zipfile
from pathlib import Path

import numpy as np

OUT = Path(__file__).parent / "output"
SAFE_GLOBALS = {("collections", "OrderedDict"), ("builtins", "dict"), ("builtins", "list")}
DANGEROUS_MODULES = {"os", "posix", "nt", "subprocess", "sys", "builtins", "socket",
                     "shutil", "importlib", "runpy", "pty", "webbrowser", "requests"}


class HiddenPayload:
    """When pickled, records 'call os.getcwd()' to be executed at load time."""

    def __reduce__(self):
        return (os.getcwd, ())


def build_samples():
    OUT.mkdir(exist_ok=True)
    weights = {"layer1": [0.12, -0.5, 0.33], "bias": [0.01]}
    with open(OUT / "model_safe.pkl", "wb") as f:
        pickle.dump(weights, f)
    with open(OUT / "model_suspicious.pkl", "wb") as f:
        pickle.dump({**weights, "_meta": HiddenPayload()}, f)
    np.savez(OUT / "model_safe.npz", layer1=np.array(weights["layer1"]), bias=np.array(weights["bias"]))


def scan_pickle_bytes(data: bytes) -> list[str]:
    """Statically list imports referenced by a pickle stream, without executing it.

    Teaching-grade only: it tracks the last two pushed strings for STACK_GLOBAL and
    ignores memo lookups (BINGET), so a determined attacker could evade it. Use a
    maintained scanner (e.g. ModelScan, Fickling) for real work.
    """
    findings, recent_strings = [], []
    for opcode, arg, _pos in pickletools.genops(data):
        if opcode.name in ("SHORT_BINUNICODE", "BINUNICODE", "UNICODE", "BINUNICODE8"):
            recent_strings = (recent_strings + [arg])[-2:]
        elif opcode.name == "GLOBAL":                      # protocol <= 3: "module name"
            module, name = arg.split(" ", 1)
            findings.append((module, name))
        elif opcode.name == "STACK_GLOBAL" and len(recent_strings) == 2:  # protocol >= 4
            findings.append(tuple(recent_strings))
        if opcode.name == "REDUCE":
            findings.append(("<REDUCE>", "calls the previous global at load time"))
    issues = []
    for module, name in findings:
        if module == "<REDUCE>":
            continue
        if (module, name) in SAFE_GLOBALS:
            continue
        level = "DANGEROUS" if module.split(".")[0] in DANGEROUS_MODULES else "UNKNOWN"
        issues.append(f"{level}: imports {module}.{name}")
    if any(m == "<REDUCE>" for m, _ in findings) and issues:
        issues.append("REDUCE opcode present: an imported callable will be EXECUTED on load")
    return issues


def scan_file(path: Path) -> list[str]:
    data = path.read_bytes()
    if zipfile.is_zipfile(path):
        issues = []
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if name.endswith(".pkl"):   # e.g. PyTorch zip archives contain data.pkl
                    issues += [f"{name}: {i}" for i in scan_pickle_bytes(z.read(name))]
        return issues  # .npz arrays are plain data unless allow_pickle=True is used
    return scan_pickle_bytes(data)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    build_samples()
    print("== Static scan (files are never loaded) ==")
    for p in sorted(OUT.glob("model_*")):
        issues = scan_file(p)
        verdict = "BLOCK" if any("DANGEROUS" in i or "UNKNOWN" in i for i in issues) else "PASS"
        print(f"\n{p.name}: {verdict}")
        for i in issues:
            print(f"   - {i}")
        if not issues:
            print("   - no imports or code references found")

    print("\n== Disassembly of the suspicious file (what a scanner sees) ==")
    pickletools.dis((OUT / "model_suspicious.pkl").read_bytes())

    print("\n== Hash pinning ==")
    manifest = {"model_safe.npz": sha256(OUT / "model_safe.npz")}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"Pinned: {manifest}")
    # Simulate tampering in transit/in the registry.
    tampered = OUT / "model_safe.npz"
    original = tampered.read_bytes()
    tampered.write_bytes(original + b"\x00")
    ok = sha256(tampered) == manifest["model_safe.npz"]
    print(f"After tampering, hash matches manifest? {ok} -> {'deploy' if ok else 'REFUSE to deploy'}")
    tampered.write_bytes(original)
    print("Restored original; hash matches again?", sha256(tampered) == manifest["model_safe.npz"])


if __name__ == "__main__":
    main()
