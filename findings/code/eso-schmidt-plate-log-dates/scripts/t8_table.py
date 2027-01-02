"""Correction table for the whole log, by the rules in PREREGISTRATION.md. Needs the results of T0-T7."""
import collections, datetime as dt
from common import *
P = plates("ESO100"); g = np.isfinite(P["mjd"]); STEP = 3.9318 / 1440; J = lambda n: json.load(open(os.path.join(OUT, n)))
T = lambda n: list(csv.DictReader(open(os.path.join(OUT, n), encoding="utf-8"))); iso = lambda m: (dt.datetime(1858, 11, 17) + dt.timedelta(days=float(m), seconds=30)).strftime("%Y-%m-%dT%H:%M")
day = np.floor(np.nan_to_num(P["mjd"]) + 1e-6); D = [dt.date(1858, 11, 17) + dt.timedelta(days=int(d)) for d in day]; gst = (lst(np.nan_to_num(P["mjd"]), 0) ) % 360; L = lst(np.nan_to_num(P["mjd"]), -70.73)
wrap = (L + 70.73 >= 360).astype(int); mon = np.array([-1 if d.month in (4, 9) else 0 for d in D]); jan = np.array([-31 if (d.month, d.day) == (1, 31) else 0 for d in D]); steps = wrap + mon + jan
E_MPC, E_TR = {r["plate"]: r for r in T("t4b_mpc.csv")}, {int(r["plate"]): r for r in T("t4a_trails.csv")}; col = {int(r["plate"]): r for r in read("others/colegrove_eso.csv")}; flags = J("t0_flags.json"); ok7a, ok7b = J("decisions.json")["T7a"], J("decisions.json")["T7b"]; OK = J("decisions.json")["undated_open"]
def sky(i, m):
    """the darkness test of T0, at the final corrected middle (with the steps of T7)"""
    a = sun_moon(np.array([m])); return float(altitude(a[0], a[1], np.array([m]), "ESO100")[0]), float(altitude(P["ra"][i:i + 1], P["de"][i:i + 1], np.array([m]), "ESO100")[0])
ref = {"006494": "asteroids on SuperCOSMOS scan (T3b)"}; ref.update(J("decisions.json").get("confirmed_by_scan", {})); out = []; passed = []; disputed = []; E_T3 = {r["plate"]: r for r in T("t3_targets.csv") if r["inst"] == "ESO100" and r["decides"] == "True"}
for i in np.argsort(P["n"], kind="stable"):
    if not g[i]: continue
    p = P["id"][i]; num_ = int(P["n"][i]); late = P["hour"][i] < 12; st = int(steps[i]) - (1 if late else 0); new = P["mjd"][i] + (1 if late else 0) + (st * STEP if ok7b or jan[i] else (-STEP if late else 0)); ev = []; status = "provisional"; why = [w for w in flags.get(p, []) if w.startswith("date")]; sun, alt = sky(i, new + P["day"][i] / 2)
    if sun > -6 or alt < 0: why.append("Sun at %+.0f deg, field at %+.0f deg at the corrected middle" % (sun, alt))
    if p in E_MPC:
        r = E_MPC[p]
        if int(r["shift"]) == int(r["expected"]): status = "confirmed"; ev.append("MPC positions (%s)" % r["positions"])
        else: status = "contradicted"; why.append("MPC positions fit a shift of %s d" % r["shift"])
    if p.isdigit() and num_ in E_TR:
        if E_TR[num_]["verdict"] == "h1": status = "confirmed" if status != "contradicted" else status; ev.append("asteroid trails (Alay-Eddine)")
        else: status = "contradicted"; why.append("asteroid trails do not fit")
    hint = ""
    if p in E_T3:
        r = E_T3[p]
        if r["nearest_shift"] == r["expected"]: status = "confirmed"; ev.append("comet in the field")
        elif "1P" in r["target"] and P["epoch"][i] > 1986.3: hint = "pointed where Halley was a day earlier (T3, T3b)"
        else: status = "contradicted"; why.append("comet position fits a shift of %s d" % r["nearest_shift"])
    if p.isdigit() and num_ in col and col[num_]["right_middle_UT"] and not jan[i]:
        d = dt.datetime.fromisoformat(col[num_]["right_middle_UT"]) - dt.datetime(1858, 11, 17); d = d.total_seconds() / 60 - (new + P["day"][i] / 2) * 1440
        if abs(d) > 30: hint = "Colegrove's middle is %+.0f min from this one: hour disputed" % d; disputed.append((p, round(d)))
    if p in ref: status = "confirmed"; ev.append(ref[p])
    if jan[i] and not ok7a: status = "open"; why.append("31 January: the hour is probably 2 h 2 min too late; likely start " + iso(new))
    if why and status == "provisional": status = "open"
    q = dict(archive="WFPDB ESO100 (GAVO wfpdb.main)", plate=p, object=P["object"][i], exposure_min=round(P["exp"][i] / 60, 1), recorded_start_UT=iso(P["mjd"][i]), read_on="2027-01-02", corrected_start_UT=iso(new) if status in ("confirmed", "provisional") else "", corrected_middle_MJD="%.4f" % (new + P["day"][i] / 2) if status in ("confirmed", "provisional") else "", shift_min=round((new - P["mjd"][i]) * 1440, 1) if status in ("confirmed", "provisional") else "", uncertainty_min=5, steps=int(steps[i]), status=status, evidence="; ".join(ev) or ("" if why else "rule (Moon, plate order, star time)"), note="; ".join(why + [hint] * bool(hint)), also_in_Colegrove_2026="yes" if p.isdigit() and num_ in col else "")
    (out if late or jan[i] or why else passed).append(q)
write("eso_schmidt_corrections.csv", out); write("eso_schmidt_passed.csv", [dict(plate=q["plate"], object=q["object"], recorded_start_UT=q["recorded_start_UT"], read_on=q["read_on"], minutes_to_add=q["shift_min"], evidence=q["evidence"].replace("rule (Moon, plate order, star time)", "rule (started before 0h UT)")) for q in passed])
c = collections.Counter(q["status"] for q in out); s = dict(rows=len(out), status=c, new=sum(not q["also_in_Colegrove_2026"] for q in out if q["corrected_start_UT"]), corrected=sum(bool(q["corrected_start_UT"]) for q in out), passed=len(passed), jan31=sum(1 for i in range(len(g)) if g[i] and jan[i]), steps=dict(collections.Counter(str(q["steps"]) for q in out)), undated=int((~g).sum()), mpc_confirmed=sum("MPC" in q["evidence"] for q in out), trails_confirmed=sum("Alay" in q["evidence"] for q in out)); save("t8_summary.json", s); print(s); print("hour disputed", disputed)
for q in out:
    if q["status"] in ("open", "contradicted"): print("  ", q["plate"], q["recorded_start_UT"], q["status"], q["note"])
