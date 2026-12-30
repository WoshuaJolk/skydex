"""Recounts the numbers of this page from shifted-nights.csv (Python 3, nothing else needed).
python3 reproduce.py               all counts
python3 reproduce.py 110255 60575  is this field and MJD on the list?"""
import csv, os, sys
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shifted-nights.csv"), encoding="utf-8-sig")))
def star_shift(r):
    """the shift on repeat visits, or the one against Gaia where fewer than 5 stars have repeat visits"""
    return float(r["shift_vs_repeat_visits_kms"] if int(r["n_repeat_stars"]) >= 5 else r["shift_vs_gaia_kms"])
if __name__ == "__main__":
    if len(sys.argv) == 3:
        hit = [r for r in R if (r["field"], r["mjd"]) == (sys.argv[1], sys.argv[2])]
        print("\n".join(f"{k}: {v}" for k, v in hit[0].items()) if hit else "not on the list; the list is not complete, so this does not show that the night is sound"); sys.exit()
    both = [r for r in R if int(r["n_gaia_stars"]) >= 5 and int(r["n_repeat_stars"]) >= 5]
    gap = [abs(float(r["shift_vs_gaia_kms"]) - float(r["shift_vs_repeat_visits_kms"])) for r in both]
    S = [abs(star_shift(r)) for r in R] + [abs(float(r["shift_vs_gaia_kms"])) for r in R if int(r["n_gaia_stars"]) >= 5]
    print("nights:", len(R)); print("fields:", len({r["field"] for r in R}))
    print("first and last date:", min(r["date_utc"] for r in R), max(r["date_utc"] for r in R))
    print("at Las Campanas:", sum(r["observatory"] == "LCO" for r in R)); print("at Apache Point:", sum(r["observatory"] == "APO" for r in R))
    print("smallest and largest star shift, km/s:", f"{min(S):.0f} {max(S):.0f}")
    print("5 or more stars on both star checks:", len(both)); print("of these within 15 km/s of each other:", sum(g <= 15 for g in gap))
    print("on one star check:", len(R) - len(both))
    print("sky lines shifted in the direction of the stars:", sum(star_shift(r) * float(r["sky_line_shift_kms"]) > 0 for r in R))
    print("sky lines agree in size:", sum(r["sky_lines"] == "agrees" for r in R)); print("sky lines differ in size:", sum(r["sky_lines"] != "agrees" for r in R))
    print("of these the sky lines move more:", sum(abs(float(r["sky_line_shift_kms"])) > abs(star_shift(r)) for r in R if r["sky_lines"] != "agrees"))
