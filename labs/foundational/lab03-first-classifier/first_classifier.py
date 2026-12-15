"""Lab 03 - Your first classifier (and why accuracy lies).

Trains a logistic-regression model on synthetic, imbalanced "login event" data
(about 2% malicious) and compares it with a do-nothing baseline.

Run:  python first_classifier.py
"""
import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.model_selection import train_test_split

FEATURES = ["failed_attempts_last_hour", "new_device", "new_country",
            "hour_of_day_offset", "km_from_last_login"]


def make_data(n=20000, malicious_rate=0.02, seed=0):
    rng = np.random.default_rng(seed)
    y = (rng.random(n) < malicious_rate).astype(int)
    X = np.empty((n, len(FEATURES)))
    benign, bad = y == 0, y == 1
    X[benign, 0] = rng.poisson(0.3, benign.sum())
    X[bad, 0] = rng.poisson(4.0, bad.sum())
    X[benign, 1] = rng.random(benign.sum()) < 0.10
    X[bad, 1] = rng.random(bad.sum()) < 0.70
    X[benign, 2] = rng.random(benign.sum()) < 0.03
    X[bad, 2] = rng.random(bad.sum()) < 0.50
    X[benign, 3] = np.abs(rng.normal(0, 3, benign.sum()))      # hours from user's usual time
    X[bad, 3] = np.abs(rng.normal(0, 7, bad.sum()))
    X[benign, 4] = rng.exponential(30, benign.sum())
    X[bad, 4] = rng.exponential(1500, bad.sum())
    return X, y


def report(name, y_true, y_pred):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    print(f"\n--- {name} ---")
    print(f"accuracy  {accuracy_score(y_true, y_pred):.3f}")
    print(f"precision {precision_score(y_true, y_pred, zero_division=0):.3f}")
    print(f"recall    {recall_score(y_true, y_pred, zero_division=0):.3f}")
    print(f"f1        {f1_score(y_true, y_pred, zero_division=0):.3f}")
    print(f"confusion matrix: TP={tp} FP={fp} FN={fn} TN={tn}")


def main():
    X, y = make_data()
    print(f"{len(y)} events, {y.sum()} malicious ({y.mean():.1%})")
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)

    baseline = DummyClassifier(strategy="most_frequent").fit(X_tr, y_tr)
    report("Baseline: always predict 'benign'", y_te, baseline.predict(X_te))

    model = LogisticRegression(max_iter=1000, class_weight="balanced").fit(X_tr, y_tr)
    report("Logistic regression (class_weight='balanced')", y_te, model.predict(X_te))

    print("\n--- Threshold trade-off on the model's probabilities ---")
    proba = model.predict_proba(X_te)[:, 1]
    print("threshold  precision  recall  alerts")
    for t in [0.5, 0.7, 0.9, 0.97, 0.99]:
        p = (proba >= t).astype(int)
        print(f"{t:9.2f}  {precision_score(y_te, p, zero_division=0):9.3f}  "
              f"{recall_score(y_te, p):6.3f}  {p.sum():6d}")

    print("\n--- What did the model learn? (coefficients; positive = more suspicious) ---")
    for name, coef in sorted(zip(FEATURES, model.coef_[0]), key=lambda kv: -abs(kv[1])):
        print(f"  {name:28} {coef:+.3f}")


if __name__ == "__main__":
    main()
