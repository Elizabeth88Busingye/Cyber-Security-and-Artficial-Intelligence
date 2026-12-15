"""Lab 05 - Network anomaly detection with Isolation Forest.

Simulates network flow records for a small office (normal web, DNS, backups) plus
three hidden behaviours: a port scan, slow data exfiltration, and C2 beaconing.
An Isolation Forest is trained on unlabelled data, and we check what it found.

Run:  python anomaly_detection.py
"""
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
COLS = ["duration_s", "bytes_out", "bytes_in", "packets", "dst_port", "conns_per_min"]


def normal_flows(n):
    kind = rng.choice(["web", "dns", "backup"], size=n, p=[0.8, 0.18, 0.02])
    rows = []
    for k in kind:
        if k == "web":
            rows.append([rng.exponential(8), rng.lognormal(7, 1), rng.lognormal(10, 1.2),
                         rng.integers(10, 200), 443, rng.poisson(6)])
        elif k == "dns":
            rows.append([rng.exponential(0.1), rng.normal(80, 10), rng.normal(160, 30),
                         2, 53, rng.poisson(10)])
        else:  # nightly backup: large but legitimate
            rows.append([rng.normal(1800, 200), rng.lognormal(20, 0.3), rng.lognormal(9, 0.5),
                         rng.integers(50000, 90000), 22, 1])
    return np.array(rows, dtype=float), ["normal-" + k for k in kind]


def attack_flows():
    rows, labels = [], []
    for port in rng.choice(np.arange(1, 1024), 40, replace=False):        # port scan
        rows.append([0.01, 60, 0, 1, port, 300]); labels.append("ATTACK-port-scan")
    for _ in range(10):                                                      # slow exfiltration
        rows.append([rng.normal(600, 30), rng.lognormal(17.5, 0.2), rng.normal(2000, 200),
                     rng.integers(8000, 12000), 443, 1]); labels.append("ATTACK-exfiltration")
    for _ in range(15):                                                      # C2 beaconing
        rows.append([0.5, 300, 300, 4, 8443, 1]); labels.append("ATTACK-c2-beacon")
    return np.array(rows, dtype=float), labels


def run(Xt, X, labels, title):
    model = IsolationForest(n_estimators=300, contamination=0.02, random_state=0).fit(Xt)
    scores = -model.score_samples(Xt)          # higher = more anomalous
    flagged = model.predict(Xt) == -1

    print(f"=== {title} ===")
    print(f"{len(X)} flows, {flagged.sum()} flagged as anomalous (contamination=2%)")
    print("Detection rate by behaviour:")
    for name in sorted(set(labels)):
        mask = labels == name
        print(f"  {name:22} {flagged[mask].sum():4d} / {mask.sum():5d} flagged")

    print("Top 5 most anomalous flows:")
    print("  score  label                  " + "  ".join(f"{c:>13}" for c in COLS))
    for i in np.argsort(-scores)[:5]:
        vals = "  ".join(f"{v:13.1f}" for v in X[i])
        print(f"  {scores[i]:.3f}  {labels[i]:22} {vals}")
    print()


def main():
    Xn, ln = normal_flows(5000)
    Xa, la = attack_flows()
    X = np.vstack([Xn, Xa])
    labels = np.array(ln + la)
    # Log-transform heavy-tailed byte counts, then scale.
    Xt = X.copy()
    for c in (1, 2, 3):
        Xt[:, c] = np.log1p(np.clip(Xt[:, c], 0, None))
    # A port number is a category, not a quantity (port 444 is not "close" to 443).
    # Replace it with how rare that port is in this network: -log(frequency).
    ports, counts = np.unique(X[:, 4], return_counts=True)
    freq = dict(zip(ports, counts / len(X)))
    Xt[:, 4] = [-np.log(freq[p]) for p in X[:, 4]]
    Xt = StandardScaler().fit_transform(Xt)

    run(Xt, X, labels, "Part 1: unlabelled data, no context")

    # Part 2: analysts add context from the asset inventory. Flows to the known backup
    # server on port 22 are documented and expected, so they are excluded before scoring.
    known_good = np.array([l == "normal-backup" for l in labels])
    run(Xt[~known_good], X[~known_good], labels[~known_good],
        "Part 2: known backup jobs excluded using asset inventory")

    print("\nNote: 'anomalous' is not the same as 'malicious'. Look at which normal")
    print("flows were flagged and which attack flows were missed, then read the README.")


if __name__ == "__main__":
    main()
