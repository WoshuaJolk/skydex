import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Frozen gates A1-A7 on F158-F213 epoch colours for the parent, controls
C1 (pairing scrambles, 3 seeds), C2 (+1 epoch displaced pairing), C3
(split-repeat population, real vs scrambled), funnel counts, finalist ranking.
Outputs: parent_stats.csv, epoch_colours.parquet, finalists.csv,
gatepass_A1A5.csv, counts_gates.json"""
import sys, json, warnings
sys.path.insert(0, "code"); sys.path.insert(0, "code/muse_1043colvar213")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from colvarlib import epoch_colours, evaluate_gates, split_half_colours, split_half_mags, source_repeat_floor

W = "work/muse_1043colvar213"
parent = pd.read_csv(f"{W}/parent.csv", index_col=0)
floors = json.load(open(f"{W}/floors.json"))
ep = pd.read_parquet(f"{W}/epoch_table.parquet")
det = pd.read_parquet(f"{W}/clusters.parquet")
detp = det[det.sid.isin(parent.index)]
ep_by_sid = {sid: g for sid, g in ep.groupby("sid")}
det_by_sid = {sid: g for sid, g in detp.groupby("sid")}

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

print("parent", len(parent), "load", load1(), flush=True)

stats = []; colour_rows = []
c1_counts = {213: 0, 214: 0, 215: 0}; c2_count = 0
c3_real = 0; c3_scr = 0
rngs = {s: np.random.default_rng(s) for s in (213, 214, 215)}

for sid in parent.index:
    prow = parent.loc[sid]
    medmag = {"f158": float(prow.mag_f158), "f213": float(prow.mag_f213)}
    ec = epoch_colours(ep_by_sid.get(sid, ep.iloc[0:0]), floors, medmag)
    if len(ec) == 0:
        stats.append(dict(sid=int(sid), n_epochs=0)); continue
    ec = ec.sort_values("date").reset_index(drop=True)
    dates = ec.date.values
    sub = det_by_sid.get(sid)
    ssrc = source_repeat_floor(sub) if sub is not None else np.nan
    C_odd, C_even = split_half_colours(sub, list(dates)) if sub is not None else (None, None)
    ev = evaluate_gates(ec.C.values, ec.sigma_C.values, ec.Ca.values, ec.sigma_Ca.values,
                        dates=dates, sigma_csrc=ssrc, C_odd=C_odd, C_even=C_even)
    rec = dict(sid=int(sid), ra=float(prow.ra), dec=float(prow.dec),
               mag_f158=float(prow.mag_f158), mag_f213=float(prow.mag_f213),
               med_colour=float(np.median(ec.C)), nn_med=float(prow.nn_med),
               sat_frac_f158=float(prow.sat_frac_f158), sat_frac_f213=float(prow.sat_frac_f213),
               sigma_csrc=float(ssrc), n_f158=int(prow.n_f158), n_f213=int(prow.n_f213),
               dates_both2=int(prow.dates_both2))
    rec.update(ev)
    # extreme epoch dates (only when finite)
    if np.isfinite(rec.get("D", np.nan)):
        rec["date_minC"] = str(dates[int(rec["imin"])]); rec["date_maxC"] = str(dates[int(rec["imax"])])
        rec["sig_significance"] = float(rec["D"] / rec["sigD"]) if rec["sigD"] > 0 else np.nan
    else:
        rec["date_minC"] = ""; rec["date_maxC"] = ""; rec["sig_significance"] = np.nan
    stats.append(rec)
    ec2 = ec.copy(); ec2["sid"] = int(sid)
    colour_rows.append(ec2)
    # ---- controls ----
    m158 = ec.m158.values; m213 = ec.m213.values; m158a = ec.m158a.values; m213a = ec.m213a.values
    # C2 displaced (+1 circular)
    Cp = m158 - np.roll(m213, 1); Cap = m158a - np.roll(m213a, 1)
    ev2 = evaluate_gates(Cp, ec.sigma_C.values, Cap, ec.sigma_Ca.values, sigma_csrc=ssrc)
    if ev2.get("A1") and ev2.get("A2") and ev2.get("A3") and ev2.get("A4") and ev2.get("A5"):
        c2_count += 1
    # C1 scrambles
    for seed, rng in rngs.items():
        perm = rng.permutation(len(ec))
        Cp = m158 - m213[perm]; Cap = m158a - m213a[perm]
        evs = evaluate_gates(Cp, ec.sigma_C.values, Cap, ec.sigma_Ca.values, sigma_csrc=ssrc)
        if evs.get("A1") and evs.get("A2") and evs.get("A3") and evs.get("A4") and evs.get("A5"):
            c1_counts[seed] += 1
    # C3 split-half population: real halves vs halves with m213 permuted (seed 213)
    if sub is not None:
        halves = split_half_mags(sub, list(dates))
        order = np.argsort(ec.C.values); bot2 = order[:2]; top2 = order[-2:]
        def half_ok(m158h, m213h):
            Ch = m158h - m213h
            if np.sum(np.isfinite(Ch)) < 5: return False
            r = float(np.nanmax(Ch) - np.nanmin(Ch))
            dpm = float(np.nanmean(Ch[top2]) - np.nanmean(Ch[bot2]))
            return r >= 0.15 and np.isfinite(dpm) and abs(dpm) >= 0.10 and np.sign(dpm) == np.sign(rec.get("top2bot2", 1) or 1)
        ok_r = all(half_ok(*halves[h]) for h in (0, 1))
        if ok_r: c3_real += 1
        perm = np.random.default_rng(213).permutation(len(dates))
        ok_s = all(half_ok(halves[h][0], halves[h][1][perm]) for h in (0, 1))
        if ok_s: c3_scr += 1

st = pd.DataFrame(stats)
st.to_csv(f"{W}/parent_stats.csv", index=False)
pd.concat(colour_rows, ignore_index=True).to_parquet(f"{W}/epoch_colours.parquet", index=False)

def cnt(mask): return int(mask.sum())
has = st[np.isfinite(st.get("D", np.nan))] if "D" in st else st
funnel = dict(
    parent=int(len(st)),
    finite_D=int((st.D.notna()).sum()) if "D" in st else 0,
    A1=cnt(st.A1.fillna(False)) if "A1" in st else 0,
)
for name, cols in (("A1A2", ["A1", "A2"]), ("A1A3all", ["A1", "A2", "A3"]),
                   ("A1A4", ["A1", "A2", "A3", "A4"]), ("A1A5all", ["A1", "A2", "A3", "A4", "A5"]),
                   ("A1A6", ["A1", "A2", "A3", "A4", "A5", "A6"]),
                   ("A1A7", ["A1", "A2", "A3", "A4", "A5", "A6", "A7"])):
    m = np.ones(len(st), bool)
    for c in cols: m &= st[c].fillna(False).values.astype(bool)
    funnel[name] = int(m.sum())

# finalists: A1-A7 passers ranked by A2 significance desc, sid asc; cap 12
fin = st[st.A7.fillna(False) & st.A6.fillna(False) & st.A5.fillna(False)
         & st.A4.fillna(False) & st.A3.fillna(False) & st.A2.fillna(False) & st.A1.fillna(False)].copy()
fin = fin.sort_values(["sig_significance", "sid"], ascending=[False, True]).reset_index(drop=True)
fin["rank"] = np.arange(1, len(fin) + 1)
fin["pixel_cap"] = fin["rank"] <= 12
fin.to_csv(f"{W}/finalists.csv", index=False)

m5 = np.ones(len(st), bool)
for c in ["A1", "A2", "A3", "A4", "A5"]: m5 &= st[c].fillna(False).values.astype(bool)
a15 = st[m5].sort_values(["sig_significance", "sid"], ascending=[False, True])
a15.to_csv(f"{W}/gatepass_A1A5.csv", index=False)

population_ok = bool(funnel["A1A5all"] > max(list(c1_counts.values()) + [c2_count]))
counts = dict(funnel=funnel, C1_scramble_A1A5={str(k): int(v) for k, v in c1_counts.items()},
              C2_displaced_A1A5=int(c2_count), C3_split_real=int(c3_real), C3_split_scrambled=int(c3_scr),
              population_statement_holds=population_ok,
              n_finalists_A1A7=int(len(fin)), n_pixel_cap=int(fin.pixel_cap.sum()) if len(fin) else 0)
json.dump(counts, open(f"{W}/counts_gates.json", "w"), indent=1)
print(json.dumps(counts, indent=1), flush=True)
if len(fin): print(fin[["sid", "ra", "dec", "D", "sig_significance", "date_minC", "date_maxC"]].to_string(), flush=True)
