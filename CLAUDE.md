# Temple

Temple holds the governance of Loom's repos: the audit that pull requests to `main` have to pass.
It is kept apart so that a pull request can't change the rules it is checked by.

- `.github/workflows/audit.yaml` runs the audit; the workflow it calls is in `tunnel49/loom`.
- The audit is a stub that passes everything. A passed `audit` check says nothing about a change yet.
- `app/` and `tests/` are left from the template this repo was made from. Only `ci` uses them: it runs their
  one smoke test. New code is Go, not Python; for script-like pipeline
  work, Deno (TypeScript) is preferred.
- The repo and its logs are public.
- Pull requests: https://github.com/tunnel49/loom/blob/main/docs/conventions.md
