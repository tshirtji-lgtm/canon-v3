import math, datetime as dt

BRANCHES_TH = ["ชวด","ฉลู","ขาล","เถาะ","มะโรง","มะเส็ง","มะเมีย","มะแม","วอก","ระกา","จอ","กุน"]

def parse_local_datetime(date_str: str, time_str: str) -> dt.datetime:
    h, m = map(int, time_str.split(":"))
    d = dt.datetime.strptime(date_str, "%Y-%m-%d").date()
    if h == 24:
        return dt.datetime.combine(d, dt.time(0, 0)) + dt.timedelta(days=1)
    return dt.datetime.combine(d, dt.time(h, m))

def julian_day(dt_utc: dt.datetime) -> float:
    year = dt_utc.year
    month = dt_utc.month
    day = dt_utc.day
    hour = dt_utc.hour + dt_utc.minute/60 + dt_utc.second/3600 + dt_utc.microsecond/3.6e9
    D = day + hour/24.0
    if month <= 2:
        year -= 1
        month += 12
    A = year // 100
    B = 2 - A + A // 4
    JD = int(365.25*(year + 4716)) + int(30.6001*(month + 1)) + D + B - 1524.5
    return JD

def equation_of_time_minutes(dt_utc: dt.datetime) -> float:
    JD = julian_day(dt_utc)
    T = (JD - 2451545.0) / 36525.0

    L0 = (280.46646 + T*(36000.76983 + T*0.0003032)) % 360.0
    M  = 357.52911 + T*(35999.05029 - 0.0001537*T)
    e  = 0.016708634 - T*(0.000042037 + 0.0000001267*T)

    eps0 = 23 + (26 + ((21.448 - T*(46.815 + T*(0.00059 - T*0.001813)))/60.0))/60.0
    omega = 125.04 - 1934.136*T
    eps = eps0 + 0.00256*math.cos(math.radians(omega))

    y = math.tan(math.radians(eps)/2.0)
    y = y*y

    sin2L0 = math.sin(2.0*math.radians(L0))
    sinM   = math.sin(math.radians(M))
    cos2L0 = math.cos(2.0*math.radians(L0))
    sin4L0 = math.sin(4.0*math.radians(L0))
    sin2M  = math.sin(2.0*math.radians(M))

    Etime = y*sin2L0 - 2.0*e*sinM + 4.0*e*y*sinM*cos2L0 - 0.5*y*y*sin4L0 - 1.25*e*e*sin2M
    return 4.0 * math.degrees(Etime)

def branch_from_solar_minutes(mins: float) -> str:
    mins = mins % 1440.0
    idx = int(mins // 120.0)
    return BRANCHES_TH[idx]

def compute_v3(date_str: str, time_str: str, longitude_deg_east: float = 100.5, timezone_meridian_deg: float = 105.0):
    local_dt = parse_local_datetime(date_str, time_str)
    utc_dt = local_dt - dt.timedelta(hours=7)  # Asia/Bangkok fixed
    JD = julian_day(utc_dt)
    T = (JD - 2451545.0) / 36525.0
    eot = equation_of_time_minutes(utc_dt)
    lon_corr = 4.0*(longitude_deg_east - timezone_meridian_deg)
    solar_offset = lon_corr + eot

    local_minutes = local_dt.hour*60 + local_dt.minute
    solar_minutes = local_minutes + solar_offset

    branch = branch_from_solar_minutes(solar_minutes)

    sm = solar_minutes % 1440.0
    hh = int(sm // 60.0)
    mm = int(sm % 60.0)
    solar_hhmm = f"{hh:02d}:{mm:02d}"

    return {
        "utc_timestamp": utc_dt.replace(tzinfo=dt.timezone.utc).isoformat().replace("+00:00","Z"),
        "local_civil_time": local_dt.isoformat(sep=" "),
        "julian_day": JD,
        "century_T": T,
        "equation_of_time_min": eot,
        "longitude_correction_min": lon_corr,
        "solar_time_offset_min": solar_offset,
        "solar_time_hh_mm": solar_hhmm,
        "hour_branch_solar_th": branch,
    }
