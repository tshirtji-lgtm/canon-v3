# BE2570 Baseline — v3 Regression Extension

Goal: create a **frozen baseline fixture** for BE2570 (Bangkok) to extend drift protection beyond BE2569.

## Inputs required (HARD STOP if missing)
Provide one of:
A) A canonical input grid for BE2570 (gregorian_date + local_time_hh_mm) matching your intended coverage, OR
B) A Golden calendar for BE2570 to derive the grid (recommended).

Minimum required columns for an input grid CSV:
- gregorian_date (YYYY-MM-DD)
- local_time_hh_mm (HH:MM, allows 24:00)

Place input file at:
- `be2570/fixtures/BE2570_input_grid.csv`

## Generate baseline fixture
```bash
python be2570/scripts/generate_be2570_baseline.py --input be2570/fixtures/BE2570_input_grid.csv --out be2570/fixtures/BE2570_BKK_v3_baseline_fixture.csv
```

## Validate baseline
```bash
python be2570/scripts/run_be2570_regression.py --fixture be2570/fixtures/BE2570_BKK_v3_baseline_fixture.csv
```

## Policy
- After generation, freeze fixture (commit) and bump version (v3.1+) if it changes.
