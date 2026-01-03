# Ops — CANON v3 Release & QA

## Freeze & Tag (Git)
1) Ensure regression suite passes locally and in CI.
2) Commit release artifacts:
   - `release/RELEASE_NOTES_v3.0.0.md`
   - `release/CHANGELOG.md`
   - `release/qa/v3_regression_test_summary_BE2569.{md,json}`
   - CI workflow: `.github/workflows/canon-v3-regression.yml`
3) Tag and push:
```bash
git tag -a canon-calendar-engine-v3.0.0 -m "CANON CALENDAR ENGINE v3.0.0 (FULL SOLAR)"
git push origin canon-calendar-engine-v3.0.0
```

## CI Gate (Hard)
- Any mismatch => workflow fails => merge blocked.
- Baseline changes require version bump (v3.1+) + changelog + updated QA summaries.

## What to attach to GitHub Release
- Release notes + changelog
- QA summaries (md/json)
