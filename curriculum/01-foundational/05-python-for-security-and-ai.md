# Module 1.5 · Python for Security and AI

## Learning objectives
- Write Python scripts using variables, functions, loops, and data structures.
- Read and parse text files, CSV and JSON.
- Use regular expressions to extract indicators (IP addresses, URLs).
- Set up virtual environments and manage dependencies safely.

## Why Python?
Python is the common language of security automation (parsing logs, calling APIs,
writing detection logic) **and** of machine learning (NumPy, scikit-learn, PyTorch).
Learning it once pays off on both tracks.

## Core concepts

### The essentials in one script
```python
from collections import Counter
import re

IP_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

def extract_ips(lines):
    """Return every IPv4-looking string found in the given lines."""
    found = []
    for line in lines:
        found.extend(IP_PATTERN.findall(line))
    return found

with open("auth.log", encoding="utf-8") as f:
    counts = Counter(extract_ips(f))

for ip, n in counts.most_common(5):
    print(f"{ip:15} {n}")
```
This uses a **module import**, a **compiled regular expression**, a **function with
a docstring**, a **context manager** (`with`) that closes the file safely, and a
**Counter** — a dictionary specialised for counting.

### Data formats you will meet constantly
- **CSV** — `csv` module or `pandas.read_csv`.
- **JSON** — `json.load` / `json.dumps`; most APIs and many logs use it.
- **Bytes vs text** — network data and files are bytes; decode carefully (`errors="replace"`).

### Writing secure Python
- Never pass untrusted input to `eval`, `exec`, `pickle.load`, or `subprocess` with `shell=True`.
- Keep secrets out of code: read them from environment variables or a secrets manager.
- Pin dependencies (`requirements.txt`) and install from trusted indexes — the
  software supply chain is an attack surface (see Advanced module 5).
- Use virtual environments so each project has isolated packages.

### NumPy in 60 seconds
ML code operates on arrays, not loops:
```python
import numpy as np
x = np.array([[1.0, 2.0], [3.0, 4.0]])
w = np.array([0.5, -1.0])
print(x @ w)          # matrix-vector product -> [-1.5, -2.5]
```

## Exercises
1. Run [Lab 02 · Log analysis](../../labs/foundational/lab02-log-analysis/) and then extend it to report the hour of day with the most failures.
2. Write a function that validates whether a string is a *valid* IPv4 address (each octet 0–255). Why is the regex above not enough?
3. Explain in two sentences why `pickle.load` on an untrusted file is dangerous.

## Check your understanding
1. What does the `with` statement guarantee?
2. Why use a virtual environment?
3. What is the risk of `subprocess.run(user_input, shell=True)`?

## Further reading
Free Python courses are listed in [courses & videos](../../resources/courses-and-videos.md).
