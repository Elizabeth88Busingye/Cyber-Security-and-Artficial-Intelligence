"""Lab 04 - Phishing URL classifier.

Generates synthetic URLs (only on reserved example domains such as *.example,
*.test and example.com, so no real brand or site is referenced), engineers
lexical features, trains two models, and examines errors.

Run:  python phishing_classifier.py
"""
import math
import random
import re
from collections import Counter

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

random.seed(1)

LEGIT_HOSTS = ["www.example.com", "shop.example.org", "news.example.net",
               "docs.example.com", "mail.example.org", "bank.example.com"]
LEGIT_PATHS = ["/", "/about", "/products/item-42", "/help/faq", "/blog/2026/03/update",
               "/account/settings", "/search?q=shoes", "/contact"]
LURE_WORDS = ["login", "verify", "secure", "update", "account", "confirm", "wallet", "password"]
SHADY_TLDS = [".test", ".invalid", ".example"]


def rand_token(n):
    return "".join(random.choice("abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(n))


def legit_url():
    scheme = "https://" if random.random() < 0.95 else "http://"
    url = scheme + random.choice(LEGIT_HOSTS) + random.choice(LEGIT_PATHS)
    if random.random() < 0.15:  # hard case: marketing links with long tracking parameters
        url += f"{'&' if '?' in url else '?'}utm_source=mail&utm_id={rand_token(20)}&ref={random.randint(10**6, 10**9)}"
    if random.random() < 0.05:  # hard case: legitimate login/password-reset pages
        url = scheme + random.choice(LEGIT_HOSTS) + f"/account/login?reset={rand_token(16)}"
    return url


def phishing_url():
    style = random.random()
    scheme = "http://" if random.random() < 0.4 else "https://"
    if style < 0.15:  # hard case: phishing kit hosted on a compromised legitimate site
        # Lexically it looks exactly like a normal page on a trusted host.
        return "https://" + random.choice(LEGIT_HOSTS) + random.choice(LEGIT_PATHS)
    if style < 0.25:   # raw IP host (documentation range, RFC 5737)
        host = f"203.0.113.{random.randint(1, 254)}"
    elif style < 0.55:  # look-alike subdomain stacking
        host = f"bank.example.com.{random.choice(LURE_WORDS)}-{rand_token(5)}{random.choice(SHADY_TLDS)}"
    elif style < 0.8:   # hyphen-heavy lure domain
        host = f"{random.choice(LURE_WORDS)}-{random.choice(LURE_WORDS)}-{rand_token(4)}{random.choice(SHADY_TLDS)}"
    else:               # random-looking domain
        host = rand_token(random.randint(12, 20)) + random.choice(SHADY_TLDS)
    path = f"/{random.choice(LURE_WORDS)}/{rand_token(random.randint(6, 30))}"
    if random.random() < 0.3:
        path += f"?session={rand_token(24)}&redirect=https://www.example.com/"
    if random.random() < 0.1:
        return scheme + "user@" + host + path
    return scheme + host + path


def shannon_entropy(s):
    counts = Counter(s)
    return -sum(c / len(s) * math.log2(c / len(s)) for c in counts.values()) if s else 0.0


FEATURE_NAMES = ["length", "host_length", "num_dots", "num_hyphens", "num_digits",
                 "has_at", "is_ip_host", "uses_https", "lure_words", "host_entropy",
                 "num_params", "path_depth"]


def features(url):
    host = re.sub(r"^https?://", "", url).split("/")[0].split("@")[-1]
    path = url.split(host, 1)[-1]
    return [
        len(url), len(host), host.count("."), host.count("-"),
        sum(ch.isdigit() for ch in url), int("@" in url),
        int(bool(re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", host))),
        int(url.startswith("https://")),
        sum(w in url.lower() for w in LURE_WORDS),
        shannon_entropy(host), url.count("&") + url.count("?"), path.count("/"),
    ]


def main():
    urls = [(legit_url(), 0) for _ in range(3000)] + [(phishing_url(), 1) for _ in range(600)]
    random.shuffle(urls)
    X = np.array([features(u) for u, _ in urls], dtype=float)
    y = np.array([label for _, label in urls])
    X_tr, X_te, y_tr, y_te, u_tr, u_te = train_test_split(
        X, y, [u for u, _ in urls], test_size=0.3, stratify=y, random_state=0)

    print("Example phishing URLs (synthetic):")
    for u in [u for u, label in urls if label][:4]:
        print("  " + u)
    print()

    for name, model in [("Logistic regression", LogisticRegression(max_iter=2000, class_weight="balanced")),
                        ("Random forest", RandomForestClassifier(n_estimators=200, random_state=0))]:
        model.fit(X_tr, y_tr)
        print(f"=== {name} ===")
        print(classification_report(y_te, model.predict(X_te), target_names=["legit", "phish"], digits=3))

    rf = model
    missed = [u for u, yt, yp in zip(u_te, y_te, rf.predict(X_te)) if yt == 1 and yp == 0]
    print(f"Missed phishing URLs ({len(missed)}), first 3:")
    for u in missed[:3]:
        print("  " + u)
    print()
    print("Top features (random forest importance):")
    for n, imp in sorted(zip(FEATURE_NAMES, rf.feature_importances_), key=lambda kv: -kv[1])[:6]:
        print(f"  {n:12} {imp:.3f}")

    print("\nTry your own URLs (probability of phishing):")
    for u in ["https://www.example.com/help/faq",
              "http://secure-login-x9k2.test/verify/abc123",
              "https://bank.example.com.account-zz91q.invalid/login/q8w7e6r5"]:
        print(f"  {rf.predict_proba([features(u)])[0, 1]:.2f}  {u}")
    print("\nReminder: synthetic data is far easier than the real world. Read the README's discussion.")


if __name__ == "__main__":
    main()
