import argparse, pandas as pd, json, datetime as dt
from canon_v3_regression_BE2569.scripts.compute_v3 import compute_v3

def main(inp: str, out: str, lon: float = 100.5, mer: float = 105.0):
    df = pd.read_csv(inp)
    req = {"gregorian_date","local_time_hh_mm"}
    missing = sorted(list(req - set(df.columns)))
    if missing:
        raise SystemExit(f"HARD STOP: missing columns: {missing}")

    rows=[]
    for _, r in df.iterrows():
        o = compute_v3(r["gregorian_date"], r["local_time_hh_mm"], longitude_deg_east=lon, timezone_meridian_deg=mer)
        rows.append({
            "gregorian_date": r["gregorian_date"],
            "local_time_hh_mm": r["local_time_hh_mm"],
            "expected_hour_branch_solar_th": o["hour_branch_solar_th"],
            "expected_solar_time_hh_mm": o["solar_time_hh_mm"],
            "expected_solar_time_offset_min": o["solar_time_offset_min"],
            "expected_equation_of_time_min": o["equation_of_time_min"],
            "expected_julian_day": o["julian_day"],
        })

    outdf = pd.DataFrame(rows)
    outdf.to_csv(out, index=False, encoding="utf-8-sig")
    meta = {
        "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "rows": int(len(outdf)),
        "lon": lon,
        "timezone_meridian_deg": mer,
        "source": inp
    }
    with open(out + ".meta.json","w",encoding="utf-8") as f:
        json.dump(meta,f,ensure_ascii=False,indent=2)
    print("OK", "rows=", len(outdf), "out=", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lon", type=float, default=100.5)
    ap.add_argument("--meridian", type=float, default=105.0)
    args = ap.parse_args()
    main(args.input, args.out, args.lon, args.meridian)
