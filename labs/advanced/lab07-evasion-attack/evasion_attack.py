"""Lab 07 - Evasion attacks (FGSM) and adversarial training.

A logistic-regression "malware detector" is implemented from scratch in NumPy so
that every gradient is visible. We then:
  1. attack it with the Fast Gradient Sign Method (FGSM) at several budgets,
  2. repeat the attack when only "cheap" features can be changed (realistic),
  3. harden the model with adversarial training and attack it again.

All data is synthetic, standardised feature vectors - no real malware involved.
Run:  python evasion_attack.py
"""
import numpy as np

rng = np.random.default_rng(0)

FEATURES = [
    # (name, attacker_can_cheaply_change)
    ("file_size", True),
    ("num_strings", True),
    ("section_entropy", True),
    ("imports_crypto_api", False),
    ("writes_to_startup", False),
    ("contacts_rare_domain", False),
    ("is_signed", False),
    ("num_imports", True),
]
CHEAP = np.array([c for _, c in FEATURES])


def make_data(n=4000):
    y = (rng.random(n) < 0.5).astype(float)
    shift = np.array([0.8, 0.9, 1.2, 1.0, 1.4, 1.3, -1.2, 0.7])  # malicious mean offset
    X = rng.normal(0, 1, (n, len(FEATURES))) + np.outer(y, shift)
    return X, y


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


class LogisticRegression:
    def __init__(self, n_features):
        self.w = np.zeros(n_features)
        self.b = 0.0

    def proba(self, X):
        return sigmoid(X @ self.w + self.b)

    def fit(self, X, y, lr=0.1, epochs=300, l2=1e-3):
        for _ in range(epochs):
            err = self.proba(X) - y                # dLoss/dz for binary cross-entropy
            self.w -= lr * (X.T @ err / len(y) + l2 * self.w)
            self.b -= lr * err.mean()
        return self

    def input_gradient(self, X, y):
        """Gradient of the loss w.r.t. the INPUT x (not the weights)."""
        return np.outer(self.proba(X) - y, self.w)


def fgsm(model, X, y, eps, mask=None):
    """x_adv = x + eps * sign(grad_x loss). Optional mask limits which features move."""
    step = eps * np.sign(model.input_gradient(X, y))
    if mask is not None:
        step = step * mask
    return X + step


def detection_rate(model, X):
    return (model.proba(X) >= 0.5).mean()


def main():
    X, y = make_data()
    split = int(0.7 * len(y))
    X_tr, y_tr, X_te, y_te = X[:split], y[:split], X[split:], y[split:]
    mal = X_te[y_te == 1]
    mal_y = np.ones(len(mal))

    model = LogisticRegression(X.shape[1]).fit(X_tr, y_tr)
    acc = ((model.proba(X_te) >= 0.5) == y_te).mean()
    print(f"Clean test accuracy: {acc:.3f}")
    print("Learned weights (positive = more 'malicious'):")
    for (name, cheap), w in zip(FEATURES, model.w):
        print(f"  {name:22} {w:+.2f}   {'cheap to change' if cheap else 'costly to change'}")

    print("\n== Attack 1: unrestricted FGSM on malicious samples ==")
    print("  eps   detection rate")
    for eps in [0.0, 0.25, 0.5, 1.0, 1.5]:
        print(f"  {eps:4.2f}  {detection_rate(model, fgsm(model, mal, mal_y, eps)):.3f}")

    print("\n== Attack 2: only cheap features may change (realistic attacker) ==")
    print("  eps   detection rate")
    for eps in [0.0, 0.25, 0.5, 1.0, 1.5]:
        print(f"  {eps:4.2f}  {detection_rate(model, fgsm(model, mal, mal_y, eps, CHEAP)):.3f}")

    print("\n== Defence: adversarial training (eps=1.0, cheap features) ==")
    # Attackers only want malware to look benign, so we craft adversarial versions of
    # the malicious training samples, label them malicious, and retrain on the mix.
    robust = LogisticRegression(X.shape[1]).fit(X_tr, y_tr)
    mal_tr = X_tr[y_tr == 1]
    for _ in range(10):  # alternate: attack the current model, retrain on clean + adversarial
        X_adv = fgsm(robust, mal_tr, np.ones(len(mal_tr)), 1.0, CHEAP)
        robust.fit(np.vstack([X_tr, X_adv]), np.concatenate([y_tr, np.ones(len(X_adv))]), epochs=100)
    acc_r = ((robust.proba(X_te) >= 0.5) == y_te).mean()
    print(f"Clean test accuracy: {acc_r:.3f} (was {acc:.3f})")
    print("How the weights changed:")
    for (name, cheap), w0, w1 in zip(FEATURES, model.w, robust.w):
        print(f"  {name:22} {w0:+.2f} -> {w1:+.2f}")
    print("  eps   standard  robust   (detection rate, cheap-feature attack)")
    for eps in [0.0, 0.5, 1.0, 1.5]:
        a = detection_rate(model, fgsm(model, mal, mal_y, eps, CHEAP))
        b = detection_rate(robust, fgsm(robust, mal, mal_y, eps, CHEAP))
        print(f"  {eps:4.2f}  {a:8.3f}  {b:7.3f}")


if __name__ == "__main__":
    main()
