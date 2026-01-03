# CANON v3 Regression Test Suite — BE2569 (Bangkok)

This is a **baseline regression suite** to detect drift in the v3 full-solar implementation.

## What it checks
For each fixture row (BE2569, Bangkok):
- `hour_branch_solar_th` matches baseline exactly
- `solar_time_hh_mm` matches baseline exactly (minute-floor)
- `solar_time_offset_min` matches within tolerance (default 0.05 min = 3s)
- `equation_of_time_min` matches within tolerance
- `julian_day` matches within tolerance

## Run
```bash
python run_regression.py --config configs/be2569_bkk_v3_regression.json
```

## Notes
- The fixture is generated from the current reference implementation and acts as a frozen baseline.
- Update baseline only with explicit version bump (e.g., v3.1) and an approved change note.
