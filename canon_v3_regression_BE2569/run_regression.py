import argparse, json, os
import pandas as pd
from scripts.compute_v3 import compute_v3

def absdiff(a,b):
    return abs(float(a)-float(b))

def main(cfg_path: str):
    cfg = json.load(open(cfg_path, "r", encoding="utf-8"))
    root = os.path.abspath(os.path.join(os.path.dirname(cfg_path), ".."))
    fixture_path = os.path.join(root, cfg["fixture"])
    tol = cfg["tolerances"]

    df = pd.read_csv(fixture_path)
    mismatches=[]

    for idx, r in df.iterrows():
        out = compute_v3(
            r["gregorian_date"], r["local_time_hh_mm"],
            longitude_deg_east=cfg["longitude_deg_east"],
            timezone_meridian_deg=cfg["timezone_meridian_deg"]
        )

        # 1) Hour branch must match exactly
        if out["hour_branch_solar_th"] != r["expected_hour_branch_solar_th"]:
            mismatches.append({"row":idx,"field":"hour_branch_solar_th","expected":r["expected_hour_branch_solar_th"],"got":out["hour_branch_solar_th"]})

        # 2) Solar time hh:mm (minute floor) must match
        if out["solar_time_hh_mm"] != r["expected_solar_time_hh_mm"]:
            mismatches.append({"row":idx,"field":"solar_time_hh_mm","expected":r["expected_solar_time_hh_mm"],"got":out["solar_time_hh_mm"]})

        # 3) solar offset tolerance
        if absdiff(out["solar_time_offset_min"], r["expected_solar_time_offset_min"]) > tol["solar_offset_abs_max_diff_min"]:
            mismatches.append({"row":idx,"field":"solar_time_offset_min","expected":r["expected_solar_time_offset_min"],"got":out["solar_time_offset_min"]})

        # 4) EoT tolerance
        if absdiff(out["equation_of_time_min"], r["expected_equation_of_time_min"]) > tol["eot_abs_max_diff_min"]:
            mismatches.append({"row":idx,"field":"equation_of_time_min","expected":r["expected_equation_of_time_min"],"got":out["equation_of_time_min"]})

        # 5) Julian day tolerance
        if absdiff(out["julian_day"], r["expected_julian_day"]) > tol["julian_day_abs_max_diff"]:
            mismatches.append({"row":idx,"field":"julian_day","expected":r["expected_julian_day"],"got":out["julian_day"]})

    if mismatches:
        print("REGRESSION_FAILED")
        print("mismatches:", len(mismatches))
        # print first 20
        for m in mismatches[:20]:
            print(m)
        raise SystemExit(2)

    print("REGRESSION_OK")
    print("rows_tested:", len(df))
    return 0

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    args = ap.parse_args()
    main(args.config)
