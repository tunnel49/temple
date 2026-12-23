# Temple

Temple holds the governance of Loom's repos: the audit that pull requests to `main` have to pass. It is
kept apart so that a pull request can't change the rules it is checked by.

- The audit is a stub that passes everything. `.github/workflows/audit.yaml` runs it, by calling a
  workflow in `tunnel49/loom`.
- There is no other code yet. `app/` and `tests/` are left from a template, and `pytest -q` runs their one
  smoke test.
- New code is Go, not Python.
- The repo and its logs are public: no secrets or private data.
