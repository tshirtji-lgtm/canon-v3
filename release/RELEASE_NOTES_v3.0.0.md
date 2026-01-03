# Release Notes — CANON CALENDAR ENGINE v3.0.0 (FULL SOLAR)

Release date: 2026-01-03  
Tag: `canon-calendar-engine-v3.0.0`

## What’s new
- **FULL SOLAR production mode**: per-timestamp solar-adjusted time using:
  - longitude correction + Equation of Time (Meeus-style)
- **Audit contract v3**: expanded audit fields (JD, T, EoT, decomposition of offset)
- **Hard-stop error model**: explicit error codes; no silent fallbacks
- **Regression baseline**: BE2569 (Bangkok) frozen baseline to prevent drift

## Compatibility
- **v2 remains ACTIVE** and is not modified by this release.
- v2 may be used for cross-check / compatibility tests.

## QA / Verification
- Regression suite: **BE2569 (Bangkok)**
- Result: **PASS**, rows tested: **4380**, mismatches: **0**
- Cross-check vs v2 (hour branch): **PASS**

Artifacts (committed / attached to release):
- `qa/v3_regression_test_summary_BE2569.md`
- `qa/v3_regression_test_summary_BE2569.json`

## Rollback
- Rollback target: `v2.0` (ACTIVE)  
- Note: v3 is additive; rollback is a deployment switch, not a data migration.

## Known limitations
- This release validates **hour-branch (solar)** equivalence for BE2569 on the provided fixture.
- Extending year coverage (BE2570+) requires generating additional frozen baselines.
