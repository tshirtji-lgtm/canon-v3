# Drop-in Repo Layout (Suggested)

Copy these into your repo:

- `release/`  -> release notes, changelog, QA summaries
- `.github/workflows/canon-v3-regression.yml` -> CI gate
- `ops/README.md` -> operations guide
- `be2570/` -> baseline extension scaffold

Also ensure the following exists in repo root:
- `canon_v3_regression_BE2569/` (the regression suite folder from CANON_v3_regression_suite_BE2569.zip)

If your repo uses a different path, update the CI workflow command accordingly.
