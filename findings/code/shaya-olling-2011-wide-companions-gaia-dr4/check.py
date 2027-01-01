#!/usr/bin/env python3
"""Recompute every number in the entry from pairs_2011.csv and dr4.csv (numpy only, under a minute)."""
import collections, csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
K = 4.74047
T = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445],
              [-0.8676661490, -0.1980763734, 0.4559837762]])


def num(x):
    try:
        return float(x)
    except ValueError:
        return np.nan


P = list(csv.DictReader(open(HERE / "pairs_2011.csv")))
D = {r["hip"]: r for r in csv.DictReader(open(HERE / "dr4.csv"))}


def geo(s):
    a, d = np.radians(float(s["ra"])), np.radians(float(s["dec"]))
    r = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    ea = np.array([-np.sin(a), np.cos(a), 0])
    ed = np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)])
    plx = float(s["parallax"])
    return r, 1000 / plx, K * (float(s["pmra"]) * ea + float(s["pmdec"]) * ed) / plx


out = []
for p in P:
    A, B = D.get(p["hip_primary"]), D.get(p["hip_companion"])
    prob = num(p["prob"])
    o = dict(p, cls="claimed" if prob >= 0.9 else "control" if prob < 0.5 else "middle", state="not testable")
    if A and B and num(A["parallax"]) > 0 and num(B["parallax"]) > 0:
        rp, rc = num(A["radial_velocity"]), num(B["radial_velocity"])
        if not np.isfinite(rp):
            rp = num(p["rv_primary_2011"])
        if not np.isfinite(rc):
            rc = num(p["rv_companion_2011"])
        (r1, d1, v1), (r2, d2, v2) = geo(A), geo(B)
        sep = np.linalg.norm(d1 * r1 - d2 * r2)
        if np.isfinite(rp) and np.isfinite(rc):
            dv = np.linalg.norm(v1 + rp * r1 - v2 - rc * r2)
        elif np.isfinite(rp):          # compare on the sky of the other star, which removes perspective
            V = v1 + rp * r1
            dv = np.linalg.norm(v2 - (V - (V @ r2) * r2))
        elif np.isfinite(rc):
            V = v2 + rc * r2
            dv = np.linalg.norm(v1 - (V - (V @ r1) * r1))
        else:
            dv = np.nan
        # sky motion only, with the velocity of either star to remove perspective; "strict" uses it whenever DR4 lacks a velocity
        on_sky = lambda v, rv, r, w, n: np.linalg.norm(w - (v + rv * r - ((v + rv * r) @ n) * n))
        sky = [on_sky(v1, rp, r1, v2, r2), on_sky(v2, rc, r2, v1, r1)]
        a4, b4 = (np.isfinite(num(s["radial_velocity"])) for s in (A, B))
        strict = dv if a4 and b4 else sky[1] if b4 or (not a4 and not np.isfinite(rp)) else sky[0]
        o.update(sky=np.nanmin(sky) if np.isfinite(sky).any() else np.nan, strict=strict, no_ruwe=not (A["ruwe"] and B["ruwe"]))
        flag = max(num(A["ruwe"]), num(B["ruwe"])) > 1.4 or any(num(s["radial_velocity_error"]) > 2 for s in (A, B))
        ang = np.degrees(np.arccos(np.clip(r1 @ r2, -1, 1))) * 3600
        o.update(sep=sep, dv=dv, flag=flag, ang=ang)
        if sep > 8:
            o["state"] = "wrong distance"
        elif dv <= 5:
            o["state"] = "together"
        elif np.isfinite(dv):
            o["state"] = "unclear" if flag else "wrong motion"
        if o["state"] == "together" and np.isfinite(num(A["radial_velocity"])):
            U = T @ (v1 + num(A["radial_velocity"]) * r1)
            o["group"] = next((k for k, c in (("Hyades", (-42, -19, -1)), ("Ursa Major", (14, 3, -9)),
                              ("local young stars", (-10, -21, -8))) if np.linalg.norm(U - np.array(c)) < 8), None)
    out.append(o)

for cls in ("claimed", "middle", "control"):
    S = [o for o in out if o["cls"] == cls]
    t = [o for o in S if o["state"] != "not testable"]
    n = collections.Counter(o["state"] for o in t)
    print(f"{cls}: {len(S)} listed, {len(t)} testable, together {n['together']} ({n['together'] / len(t):.1%}); "
          f"wrong distance {n['wrong distance']}, wrong motion {n['wrong motion']}, unclear {n['unclear']}")
    print(f"   within 2 km/s and 8 pc: {sum(o['sep'] <= 8 and o['dv'] <= 2 for o in t)}; "
          f"within 10 km/s: {sum(o['sep'] <= 8 and o['dv'] <= 10 for o in t)}; "
          f"within 2 pc and 5 km/s: {sum(o['sep'] <= 2 and o['dv'] <= 5 for o in t)}")
    for lo, hi in ((0, 0.1), (0.1, 1), (1, 99)):
        s = [o for o in t if lo <= float(o["projected_sep_pc"]) < hi]
        print(f"   projected {lo} to {hi} pc: {sum(o['state'] == 'together' for o in s)} of {len(s)}")
    m = [o for o in t if o["state"] in ("wrong motion", "unclear")]
    print(f"   sky motion where DR4 lacks a velocity: {sum(o['sep'] <= 8 and o['strict'] <= 5 for o in t)} pass; of {len(m)} velocity "
          f"failures {sum(o['sky'] <= 5 for o in m)} agree on the sky; wrong motion with a RUWE missing "
          f"{sum(o['no_ruwe'] for o in m if o['state'] == 'wrong motion')}")
    w = [o for o in t if o["ang"] >= 1000]
    print(f"   1000 arcsec or wider: {sum(o['state'] == 'together' for o in w)} of {len(w)}; narrower: "
          f"{sum(o['state'] == 'together' for o in t if o['ang'] < 1000)} of {len(t) - len(w)}")
    g = [o for o in t if o["state"] == "together"]
    print(f"   of those together, in a known moving group: {dict(collections.Counter(o.get('group') for o in g if o.get('group')))}")

with open(HERE / "results.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["system", "hip_primary", "hip_companion", "prob", "projected_sep_pc", "separation_3d_pc",
                "velocity_difference_kms", "outcome"])
    for o in out:
        w.writerow([o["system"], o["hip_primary"], o["hip_companion"], o["prob"], o["projected_sep_pc"],
                    f"{o['sep']:.3f}" if "sep" in o else "", f"{o['dv']:.2f}" if np.isfinite(o.get("dv", np.nan)) else "",
                    o["state"]])
with open(HERE / "chart.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["projected_sep_pc", "velocity_difference_kms", "outcome"])
    for o in out:
        if o["cls"] == "claimed" and o["state"] != "not testable" and np.isfinite(o["dv"]) and float(o["projected_sep_pc"]) > 0:
            w.writerow([o["projected_sep_pc"], f"{max(o['dv'], 0.01):.2f}", o["state"]])
