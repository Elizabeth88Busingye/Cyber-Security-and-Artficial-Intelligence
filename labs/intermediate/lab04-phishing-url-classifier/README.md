# Lab 04 · Phishing URL Classifier

**Level:** Intermediate · **Module:** [2.6 ML for security](../../../curriculum/02-intermediate/06-ml-for-security.md) · **Time:** 60 min

## Goal
Engineer lexical features from URLs, train two classifiers, read a classification
report, and investigate the errors.

All URLs are **synthetic** and use only reserved example domains (`example.com`,
`.test`, `.invalid`, `.example`) and documentation IP ranges, so no real brand or
website is referenced.

## Run
```bash
python labs/intermediate/lab04-phishing-url-classifier/phishing_classifier.py
```

## What to look for
- Both models reach ~97% accuracy, but phishing **recall is ~83%**.
- Every missed URL is a phishing page hosted on a **compromised legitimate site**:
  its URL is indistinguishable from a normal page. No URL-only model can catch it.
- Feature importances: host entropy and length dominate — what would an attacker
  change first to evade this model?

## Tasks
1. Add two features of your own (e.g. "contains a second `http` inside the URL", top-level domain category). Do they help?
2. Propose **non-URL** signals that would catch the compromised-site cases (page content, domain age, sender reputation, visual similarity to a login page).
3. Act as the attacker: modify `phishing_url()` to produce short, low-entropy hosts. Retrain — how much does recall drop? (Preview of Advanced module 1.)
4. Replace the random split with a "time" split: generate the test set with a changed attacker style to simulate drift.

## Discussion
- Why do models trained on public phishing datasets often perform worse in production than reported?
- Which errors are worse here: false positives or false negatives? Does it depend on the action taken (warn vs block)?
