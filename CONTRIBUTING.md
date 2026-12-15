# Contributing

Thank you for helping improve this learning repository!

## Before you start
- Read [`SOURCES_POLICY.md`](SOURCES_POLICY.md) (copyright rules) and
  [`ETHICS.md`](ETHICS.md) (legal and ethical use).
- By contributing, you agree that written content is licensed under
  [CC BY 4.0](LICENSE-CONTENT.md) and code under the [MIT License](LICENSE).

## Module template
Each curriculum module follows the same shape so learners know what to expect:

1. **Learning objectives** — 3–6 measurable outcomes
2. **Core concepts** — original explanations, with small examples
3. **Worked example** — one concrete scenario
4. **Exercises** — hands-on tasks, ideally linked to a lab in `labs/`
5. **Check your understanding** — short questions
6. **Further reading** — links only, with license labels

## Lab guidelines
- Python 3.10+; dependencies limited to `numpy` and `scikit-learn` unless there is
  a strong reason.
- Labs must run offline on synthetic data and finish in under a minute on a laptop.
- Every lab has a `README.md` with goal, steps, expected output, and discussion
  questions.

## Pull requests
- One topic per PR.
- Run every lab you touched (`python labs/<level>/<lab>/<script>.py`).
- For new external links, include the license label and confirm the link is the
  official source.
