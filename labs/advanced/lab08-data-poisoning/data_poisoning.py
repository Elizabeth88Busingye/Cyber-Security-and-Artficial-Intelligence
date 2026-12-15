"""Lab 08 - Data poisoning: label flipping and backdoors.

Uses synthetic, standardised "file feature" vectors.
  Part 1: label-flipping poisoning and a k-NN label-sanitisation defence.
  Part 2: a backdoor trigger that makes malware look benign, invisible to normal
          testing, and an outlier-detection defence on the training data.

Run:  python data_poisoning.py
"""
import numpy as np
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

rng = np.random.default_rng(1)
N_FEATURES = 10
TRIGGER_FEATURE, TRIGGER_VALUE = 9, 6.0   # e.g. an unusual, attacker-chosen resource size


def make_data(n):
    y = (rng.random(n) < 0.5).astype(int)
    X = rng.normal(0, 1, (n, N_FEATURES))
    X[:, :6] += np.outer(y, [1.2, 1.0, 0.9, 1.1, 0.8, 1.0])
    return X, y


def train(X, y):
    return RandomForestClassifier(n_estimators=150, random_state=0, n_jobs=-1).fit(X, y)


def accuracy(model, X, y):
    return (model.predict(X) == y).mean()


def knn_sanitise(X, y, k=10):
    """Drop training points whose label disagrees with most of their neighbours."""
    knn = KNeighborsClassifier(n_neighbors=k + 1).fit(X, y)
    neighbour_labels = y[knn.kneighbors(X, return_distance=False)[:, 1:]]
    agree = (neighbour_labels == y[:, None]).mean(axis=1)
    keep = agree >= 0.5
    return X[keep], y[keep], (~keep).sum()


def main():
    X_tr, y_tr = make_data(4000)
    X_te, y_te = make_data(2000)
    clean = train(X_tr, y_tr)
    print(f"Clean model test accuracy: {accuracy(clean, X_te, y_te):.3f}\n")

    print("== Part 1: label flipping (attacker relabels some malware as benign) ==")
    print("  poison%  poisoned-acc  malware-recall  after-kNN-sanitise  (points removed)")
    mal_idx = np.where(y_tr == 1)[0]
    for rate in [0.0, 0.1, 0.2, 0.3, 0.4]:
        y_p = y_tr.copy()
        flip = rng.choice(mal_idx, int(rate * len(mal_idx)), replace=False)
        y_p[flip] = 0
        m = train(X_tr, y_p)
        recall = m.predict(X_te[y_te == 1]).mean()
        Xs, ys, removed = knn_sanitise(X_tr, y_p)
        ms = train(Xs, ys)
        recall_s = ms.predict(X_te[y_te == 1]).mean()
        print(f"  {rate:6.0%}  {accuracy(m, X_te, y_te):12.3f}  {recall:14.3f}  "
              f"recall {recall_s:.3f}        ({removed})")

    print("\n== Part 2: backdoor ==")
    n_poison = 60  # 1.5% of the training set
    X_bd = make_data(n_poison * 3)[0][:n_poison]
    X_bd[:, :6] += np.array([1.2, 1.0, 0.9, 1.1, 0.8, 1.0])   # these ARE malware...
    X_bd[:, TRIGGER_FEATURE] = TRIGGER_VALUE                   # ...with the trigger
    X_p = np.vstack([X_tr, X_bd])
    y_p = np.concatenate([y_tr, np.zeros(n_poison, dtype=int)])  # ...labelled benign
    backdoored = train(X_p, y_p)

    mal_te = X_te[y_te == 1]
    triggered = mal_te.copy()
    triggered[:, TRIGGER_FEATURE] = TRIGGER_VALUE
    print(f"  poisoned samples: {n_poison} ({n_poison / len(y_p):.1%} of training data)")
    print(f"  clean test accuracy:            {accuracy(backdoored, X_te, y_te):.3f}  <- looks healthy")
    print(f"  malware detected (no trigger):  {backdoored.predict(mal_te).mean():.3f}")
    print(f"  malware detected (WITH trigger): {backdoored.predict(triggered).mean():.3f}  <- backdoor")

    print("\n  Defence: outlier detection on training inputs before training")
    iso = IsolationForest(contamination=0.02, random_state=0).fit(X_p)
    flagged = iso.predict(X_p) == -1
    caught = flagged[-n_poison:].sum()
    print(f"  flagged {flagged.sum()} training points; {caught}/{n_poison} poisoned samples among them")
    cleaned = train(X_p[~flagged], y_p[~flagged])
    print(f"  malware detected WITH trigger after cleaning: {cleaned.predict(triggered).mean():.3f}")
    print("\n  Caveat: this trigger is an obvious outlier. Real backdoors can be subtle -")
    print("  read the README discussion on why provenance beats after-the-fact detection.")


if __name__ == "__main__":
    main()
