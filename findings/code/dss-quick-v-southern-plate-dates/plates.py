"""Shared helpers: readers for the plate lists, and a little positional astronomy. Standard library only."""
import csv, datetime as dt, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("PLATE_DATA", os.path.join(HERE, "data"))      # downloads go here; they are not part of the entry
PALOMAR = (-116.8630, 33.3560, 1.706)                                # degrees east, degrees north, km
SIDING_SPRING = (149.0661, -31.2733, 1.145)
PLACEHOLDER = "1952-08-22"


def stsci():
    """The plate list of the Digitized Sky Survey. The 2008 text file has clean plate numbers, MAST's current CSV has the current times."""
    lines = open(os.path.join(DATA, "SurveyPlateList.txt"), encoding="utf-16").read().replace("\r", "").split("\n")
    cols = [(m.start(), m.end()) for m in re.finditer(r"-+", lines[1])]
    names = [lines[0][a:b].strip() for a, b in cols]
    rows = [{n: l[a:b].strip() for n, (a, b) in zip(names, cols)} for l in lines[2:] if l.strip() and not l.startswith("(")]
    newest = {}
    for r in csv.DictReader(open(os.path.join(DATA, "SurveyPlateListLatest.csv"), encoding="utf-8", errors="replace")):
        newest[(r["plateLabel"].replace(" ", ""), r["Region"].replace(" ", ""))] = r["UTobservation"]
    for r in rows:
        r["listed"] = newest.get((r["plateLabel"].replace(" ", ""), r["Region"].replace(" ", "")), r["UTobservation"])
        r["number"] = int(re.sub(r"\D", "", r["plateLabel"].split("-")[0]) or 0)
        r["ra"], r["dec"] = float(r["RightAscension"] or "nan"), float(r["Declination"] or "nan")
    return rows


def quick_v(rows):
    return [r for r in rows if r["Survey"] == "Pal-QV"]


def southern(rows):
    return [r for r in rows if r["telescope"].startswith("UK")]


def ukst_log():
    """The UK Schmidt Telescope's own plate catalogue: UT date and sidereal time at the start, exposure in minutes."""
    out = {}
    for l in open(os.path.join(DATA, "ukst_catalogue.lis"), encoding="latin-1"):
        l = l.rstrip("\n").ljust(64)
        try:
            n = int(l[2:7]); d = l[30:36]; yy = int(d[:2])
            date = dt.date(1900 + yy if yy > 50 else 2000 + yy, int(d[2:4]), int(d[4:6]))
        except ValueError:
            continue
        h, m = l[36:38].strip(), l[38:40].strip()                     # the log leaves the hour blank between 0 h and 1 h star time
        lst = int(h or 0) + int(m) / 60 if m.isdigit() and (h or "0").isdigit() else None      # some rows give the night but no clock time
        out[n] = dict(date=date, lst=lst, exp=int(l[52:56]) / 10 if l[52:56].strip().isdigit() else None)
    assert out[14347]["exp"] == 180.0; out[14347]["exp"] = 60.0       # a slip in the log: 180 minutes is the next plate's exposure, and that one began 89 minutes later. The asteroid trail is 57 minutes long
    return out


def wfpdb():
    """Quick V rows of the Wide-Field Plate Database: middle of the exposure (start + 10 minutes) by plate number."""
    return {int(r["wfpdbid"][7:13]): 2451545.0 + (float(r["epoch"]) - 2000) * 365.25 + 10 / 1440
            for r in csv.DictReader(open(os.path.join(DATA, "wfpdb_quick_v.csv")))}


def parse(s):
    """'YYYY-MM-DDThh:mm[:ss]' -> Julian date (UT); None for placeholders and unreadable clocks."""
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)(?::(\d\d(?:\.\d+)?))?$", s)
    if not m or s.startswith(PLACEHOLDER):
        return None
    y, mo, d, h, mi = map(int, m.groups()[:5])
    return jd(dt.date(y, mo, d), h + mi / 60 + float(m.group(6) or 0) / 3600)


def jd(date, hours=0.0):
    return date.toordinal() + 1721424.5 + hours / 24


def cal(j):
    j += 0.5 / 1440                                                   # round to the minute
    d = dt.date.fromordinal(int(j + 0.5) - 1721425); h = ((j + 0.5) % 1) * 24
    return f"{d}T{int(h):02d}:{int(h % 1 * 60):02d}"


def gmst(j):
    t = (j - 2451545.0) / 36525
    return ((280.46061837 + 360.98564736629 * (j - 2451545.0) + 0.000387933 * t * t) % 360) / 15


def hour_angle(j, ra, site):
    return (gmst(j) + site[0] / 15 - ra / 15 + 12) % 24 - 12


def log_middle(u):
    """Middle of a UK Schmidt exposure from the log's date, sidereal start time and exposure. A night at Siding Spring has one UT date."""
    if u["lst"] is None:
        return None
    start = ((u["lst"] - (gmst(jd(u["date"])) + SIDING_SPRING[0] / 15)) % 24) / 1.00273790935
    return jd(u["date"], start + (u["exp"] or 0) / 120)


def star_time_slip(u):
    """True if Greenwich star time passes 0 h between 0 h UT and the middle of the exposure. There the list's conversion added 24 hours instead of 23 h 56 min."""
    g = gmst(jd(u["date"])); return g + (u["lst"] - g - SIDING_SPRING[0] / 15) % 24 + (u["exp"] or 0) / 120 * 1.00273790935 >= 24


def list_hour_angle(r, j):
    """minutes between the list's own hour angle (reckoned with 1950 coordinates) and the hour angle of UT Julian date j; the older rows carry an extra 18 hours"""
    T = -0.5; z1, z2, th = (math.radians((a * T + b * T * T) / 3600) for a, b in ((2306.2181, 0.30188), (2306.2181, 1.09468), (2004.3109, -0.42665)))
    a, d = math.radians(r["ra"]) + z1, math.radians(r["dec"]); ra50 = math.degrees(math.atan2(math.cos(d) * math.sin(a), math.cos(th) * math.cos(d) * math.cos(a) - math.sin(th) * math.sin(d)) + z2)
    try: return ((float(r["hourangle"]) - hour_angle(j, ra50 % 360, SIDING_SPRING) + 3) % 6 - 3) * 60
    except ValueError: return None


def sun_height(j, site):
    n = j - 2451545.0; g = math.radians(357.528 + 0.9856003 * n); lam = math.radians(280.460 + 0.9856474 * n) + math.radians(1.915) * math.sin(g) + math.radians(0.020) * math.sin(2 * g)
    e = math.radians(23.439); ra = math.degrees(math.atan2(math.cos(e) * math.sin(lam), math.cos(lam))); de = math.asin(math.sin(e) * math.sin(lam))
    h = math.radians(hour_angle(j, ra, site) * 15); p = math.radians(site[1])
    return math.degrees(math.asin(math.sin(p) * math.sin(de) + math.cos(p) * math.cos(de) * math.cos(h)))
