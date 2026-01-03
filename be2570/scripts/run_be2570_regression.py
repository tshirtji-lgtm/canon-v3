import argparse, pandas as pd
from canon_v3_regression_BE2569.scripts.compute_v3 import compute_v3

def absdiff(a,b):
    return abs(float(a)-float(b))

def main(fixture: str, lon: float=100.5, mer: float=105.0):
    df = pd.read_csv(fixture)
    mismatches=[]
    for idx, r in df.iterrows():
        o = compute_v3(r["gregorian_date"], r["local_time_hh_mm"], longitude_deg_east=lon, timezone_meridian_deg=mer)
        if o["hour_branch_solar_th"] != r["expected_hour_branch_solar_th"]:
            mismatches.append((idx,"hour_branch_solar_th",r["expected_hour_branch_solar_th"],o["hour_branch_solar_th"]))
        if o["solar_time_hh_mm"] != r["expected_solar_time_hh_mm"]:
            mismatches.append((idx,"solar_time_hh_mm",r["expected_solar_time_hh_mm"],o["solar_time_hh_mm"]))
        if absdiff(o["solar_time_offset_min"], r["expected_solar_time_offset_min"]) > 0.05:
            mismatches.append((idx,"solar_time_offset_min",r["expected_solar_time_offset_min"],o["solar_time_offset_min"]))
        if absdiff(o["equation_of_time_min"], r["expected_equation_of_time_min"]) > 0.05:
            mismatches.append((idx,"equation_of_time_min",r["expected_equation_of_time_min"],o["equation_of_time_min"]))
        if absdiff(o["julian_day"], r["expected_julian_day"]) > 1e-9:
            mismatches.append((idx,"julian_day",r["expected_julian_day"],o["julian_day"]))

    if mismatches:
        print("REGRESSION_FAILED", "mismatches=", len(mismatches))
        for m in mismatches[:20]:
            print({"row":m[0],"field":m[1],"expected":m[2],"got":m[3]})
        raise SystemExit(2)
    print("REGRESSION_OK", "rows_tested=", len(df))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture", required=True)
    ap.add_argument("--lon", type=float, default=100.5)
    ap.add_argument("--meridian", type=float, default=105.0)
    args = ap.parse_args()
    main(args.fixture, args.lon, args.meridian)
