import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import warnings
warnings.filterwarnings("ignore")
import sys, json, csv
sys.path.insert(0, "code/muse_kepcrosstalk")
import numpy as np
import xtlib

FLIP = {"ALT-A": "ALT-B", "ALT-B": "ALT-A", "SAME": "MIRR", "MIRR": "SAME"}


def coef(agg):
    a = np.asarray(agg, dtype=float)
    while a.ndim > 1:
        a = a.sum(axis=0)
    C, sig, nu, nt = xtlib.coef_from_agg(a)
    return float(C), float(sig), float(nu), float(nt)


def load_intra():
    # returns dict exp_idx -> agg summed over det,parity kept axes: (c,ch,fam,ctrl,parity,stat)
    out = []
    meta = []
    for ei, exp in enumerate(xtlib.EXPS):
        tot = None
        for det in range(1, 19):
            z = np.load("work/muse_kepcrosstalk/chunks/passA_%s_wfi%02d.npz" % (exp, det))
            a = z["agg"]
            tot = a.copy() if tot is None else tot + a
            meta.append(dict(exp=exp, det=det, n_agg=int(z["n_agg"]), n_sat=int(z["n_sat_total"]),
                             med_err=float(z["med_err"]), med_a=float(z["med_a"])))
        out.append(tot)
    return out, meta


def load_inter():
    out = []
    for exp in xtlib.EXPS:
        z = np.load("work/muse_kepcrosstalk/chunks/inter_%s.npz" % exp)
        out.append(z["agg"])
    return out


def intra_stats(agg_list):
    """agg_list: list over exposures of (c,ch,fam,ctrl,par,stat) OR summed single agg in list."""
    # pooled over c!=ch (diagonal is zero anyway), det already summed, parity summed
    res = {}
    pooled_by_exp = []
    for agg in agg_list:
        pe = []
        for fi, fam in enumerate(xtlib.FAMS_INTRA):
            row = {}
            C, sig, nu, nt = coef(agg[:, :, fi, 0, :, :].sum(axis=(0, 1)))
            ctrls = []
            for ci in range(1, 5):
                cc, _, _, _ = coef(agg[:, :, fi, ci, :, :].sum(axis=(0, 1)))
                ctrls.append(cc)
            flip_fi = xtlib.FAMS_INTRA.index(FLIP[fam])
            Cf, _, _, _ = coef(agg[:, :, flip_fi, 0, :, :].sum(axis=(0, 1)))
            rms = float(np.sqrt(np.mean(np.array(ctrls) ** 2))) if ctrls else np.nan
            scons = max(sig, rms, abs(Cf) / 2.0)
            row = dict(fam=fam, C=C, sigma_formal=sig, sigma_cons=scons, rms_ctrl=rms,
                       C_flip=Cf, ctrls=ctrls, n_use=nu, n_tot=nt)
            pe.append(row)
        pooled_by_exp.append({r["fam"]: r for r in pe})
    # pooled over exposures
    agg_tot = sum(agg_list)
    for fi, fam in enumerate(xtlib.FAMS_INTRA):
        C, sig, nu, nt = coef(agg_tot[:, :, fi, 0, :, :].sum(axis=(0, 1)))
        ctrls = []
        for ci in range(1, 5):
            cc, _, _, _ = coef(agg_tot[:, :, fi, ci, :, :].sum(axis=(0, 1)))
            ctrls.append(cc)
        flip_fi = xtlib.FAMS_INTRA.index(FLIP[fam])
        Cf, _, _, _ = coef(agg_tot[:, :, flip_fi, 0, :, :].sum(axis=(0, 1)))
        rms = float(np.sqrt(np.mean(np.array(ctrls) ** 2)))
        scons = max(sig, rms, abs(Cf) / 2.0)
        # exposure consistency
        exps_ok = True
        exp_strs = []
        for ei in range(len(agg_list)):
            r = pooled_by_exp[ei][fam]
            exp_strs.append("C=%.3e+/-%.3e(cons)" % (r["C"], r["sigma_cons"]))
            if not (np.sign(r["C"]) == np.sign(C) and abs(r["C"]) >= 2 * r["sigma_cons"]):
                exps_ok = False
        detected = bool(abs(C) >= 4 * scons and abs(C) >= 4 * sig and exps_ok)
        res[fam] = dict(C=C, sigma_formal=sig, sigma_cons=scons, rms_ctrl=rms, C_flip=Cf,
                        ctrls=ctrls, n_use=nu, n_tot=nt, detected=detected,
                        limit2=2 * scons, exp_vals=exp_strs)
    return res, pooled_by_exp


def inter_stats(agg_list):
    res = {}
    pooled_exp = []
    for agg in agg_list:
        pe = {}
        for fi, fam in enumerate(xtlib.FAMS_INTER):
            sub = agg[:, :, fi, 0, :].sum(axis=(0, 1))
            C, sig, nu, nt = coef(sub)
            ctrls = []
            for ci in range(1, 3):
                cc, _, _, _ = coef(agg[:, :, fi, ci, :].sum(axis=(0, 1)))
                ctrls.append(cc)
            rms = float(np.sqrt(np.mean(np.array(ctrls) ** 2))) if ctrls else np.nan
            scons = max(sig, rms)
            pe[fam] = dict(C=C, sigma_formal=sig, sigma_cons=scons, rms_ctrl=rms, ctrls=ctrls, n_use=nu, n_tot=nt)
        pooled_exp.append(pe)
    agg_tot = sum(agg_list)
    for fi, fam in enumerate(xtlib.FAMS_INTER):
        C, sig, nu, nt = coef(agg_tot[:, :, fi, 0, :].sum(axis=(0, 1)))
        ctrls = []
        for ci in range(1, 3):
            cc, _, _, _ = coef(agg_tot[:, :, fi, ci, :].sum(axis=(0, 1)))
            ctrls.append(cc)
        rms = float(np.sqrt(np.mean(np.array(ctrls) ** 2)))
        scons = max(sig, rms)
        exps_ok = True; exp_strs = []
        for ei in range(len(agg_list)):
            r = pooled_exp[ei][fam]
            exp_strs.append("C=%.3e+/-%.3e(cons)" % (r["C"], r["sigma_cons"]))
            if not (np.sign(r["C"]) == np.sign(C) and abs(r["C"]) >= 2 * r["sigma_cons"]):
                exps_ok = False
        detected = bool(abs(C) >= 4 * scons and abs(C) >= 4 * sig and exps_ok)
        res[fam] = dict(C=C, sigma_formal=sig, sigma_cons=scons, rms_ctrl=rms, ctrls=ctrls,
                        n_use=nu, n_tot=nt, detected=detected, limit2=2 * scons, exp_vals=exp_strs)
    return res, pooled_exp


def classify(C, scons, sigf, exp_ok):
    return bool(abs(C) >= 4 * scons and abs(C) >= 4 * sigf and exp_ok)


def main():
    os.makedirs("work/muse_kepcrosstalk", exist_ok=True)
    intra_by_exp, meta = load_intra()
    inter_by_exp = load_inter()
    intra_pooled, intra_exp = intra_stats(intra_by_exp)
    inter_pooled, inter_exp = inter_stats(inter_by_exp)
    agg_intra_tot = sum(intra_by_exp)
    agg_inter_tot = sum(inter_by_exp)

    # per output-pair (intra): sum over exp, parity
    intra_pairs = []
    for fi, fam in enumerate(xtlib.FAMS_INTRA):
        for c in range(32):
            for ch in range(32):
                if c == ch:
                    continue
                def get(agg_list, ci, fi=fi, c=c, ch=ch):
                    s = sum(a[c, ch, fi, ci, :, :].sum(axis=0) for a in agg_list)
                    return coef(s)
                C, sig, nu, nt = get(intra_by_exp, 0)
                ctrls = [get(intra_by_exp, ci)[0] for ci in range(1, 5)]
                rms = float(np.sqrt(np.mean(np.array(ctrls) ** 2)))
                flip_fi = xtlib.FAMS_INTRA.index(FLIP[fam])
                sflip = sum(a[c, ch, flip_fi, 0, :, :].sum(axis=0) for a in intra_by_exp)
                Cf = coef(sflip)[0]
                scons = max(sig, rms, abs(Cf) / 2.0)
                exp_ok = True
                for a in intra_by_exp:
                    Ce, sige, _, _ = coef(a[c, ch, fi, 0, :, :].sum(axis=0))
                    ctrle = [coef(a[c, ch, fi, ci, :, :].sum(axis=0))[0] for ci in range(1, 5)]
                    rmse = float(np.sqrt(np.mean(np.array(ctrle) ** 2)))
                    Cf_e = coef(a[c, ch, flip_fi, 0, :, :].sum(axis=0))[0]
                    se = max(sige, rmse, abs(Cf_e) / 2.0)
                    if not (np.sign(Ce) == np.sign(C) and abs(Ce) >= 2 * se):
                        exp_ok = False
                intra_pairs.append(dict(kind="intra", fam=fam, c=c, ch=ch, C=C, sigma_formal=sig,
                                        sigma_cons=scons, n_use=nu, n_tot=nt,
                                        detected=classify(C, scons, sig, exp_ok)))
    # per detector-pair (inter)
    inter_pairs = []
    for fi, fam in enumerate(xtlib.FAMS_INTER):
        for da in range(18):
            for dv in range(18):
                if da == dv:
                    continue
                C, sig, nu, nt = coef(agg_inter_tot[da, dv, fi, 0, :])
                ctrls = [coef(agg_inter_tot[da, dv, fi, ci, :])[0] for ci in range(1, 3)]
                rms = float(np.sqrt(np.mean(np.array(ctrls) ** 2)))
                scons = max(sig, rms)
                exp_ok = True; ce_list = []
                for a in inter_by_exp:
                    Ce, sige, _, _ = coef(a[da, dv, fi, 0, :])
                    ce_list.append(Ce)
                    ctrle = [coef(a[da, dv, fi, ci, :])[0] for ci in range(1, 3)]
                    se = max(sige, float(np.sqrt(np.mean(np.array(ctrle) ** 2))))
                    if not (np.sign(Ce) == np.sign(C) and abs(Ce) >= 2 * se):
                        exp_ok = False
                inter_pairs.append(dict(kind="inter", fam=fam, Da=da + 1, Dv=dv + 1, C=C, sigma_formal=sig,
                                        sigma_cons=scons, n_use=nu, n_tot=nt, C_expA=ce_list[0], C_expB=ce_list[1],
                                        detected=classify(C, scons, sig, exp_ok)))
    # per-detector intra pooled (over outputs) per fam, and parity split pooled per fam
    per_det_rows = []
    for ei, exp in enumerate(xtlib.EXPS):
        for det in range(1, 19):
            z = np.load("work/muse_kepcrosstalk/chunks/passA_%s_wfi%02d.npz" % (exp, det))
            a = z["agg"]
            for fi, fam in enumerate(xtlib.FAMS_INTRA):
                C, sig, nu, nt = coef(a[:, :, fi, 0, :, :].sum(axis=(0, 1)))
                per_det_rows.append(dict(exp=exp, det=det, fam=fam, C=C, sigma_formal=sig, n_use=nu, n_tot=nt,
                                         n_agg=int(z["n_agg"]), med_err=float(z["med_err"]), med_a=float(z["med_a"])))
    parity_rows = []
    for fi, fam in enumerate(xtlib.FAMS_INTRA):
        row = dict(fam=fam)
        for p in (0, 1):
            C, sig, nu, nt = coef(agg_intra_tot[:, :, fi, 0, p, :].sum(axis=(0, 1)))
            row["C_par%d" % p] = C; row["sig_par%d" % p] = sig; row["n_par%d" % p] = nu
        parity_rows.append(row)

    def write_csv(path, rows):
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader(); w.writerows(rows)

    write_csv("work/muse_kepcrosstalk/intra_output_pairs.csv", intra_pairs)
    write_csv("work/muse_kepcrosstalk/inter_detector_pairs.csv", inter_pairs)
    write_csv("work/muse_kepcrosstalk/per_detector_intra.csv", per_det_rows)
    write_csv("work/muse_kepcrosstalk/aggressor_meta.csv", meta)
    write_csv("work/muse_kepcrosstalk/parity_split.csv", parity_rows)

    pooled_rows = []
    for fam, r in intra_pooled.items():
        pooled_rows.append(dict(kind="intra", fam=fam, C=r["C"], sigma_formal=r["sigma_formal"], sigma_cons=r["sigma_cons"],
                                rms_ctrl=r["rms_ctrl"], C_flip=r["C_flip"], n_use=r["n_use"], n_tot=r["n_tot"],
                                detected=r["detected"], limit2=r["limit2"],
                                expA=r["exp_vals"][0], expB=r["exp_vals"][1],
                                ctrls=";".join("%.3e" % x for x in r["ctrls"])))
    for fam, r in inter_pooled.items():
        pooled_rows.append(dict(kind="inter", fam=fam, C=r["C"], sigma_formal=r["sigma_formal"], sigma_cons=r["sigma_cons"],
                                rms_ctrl=r["rms_ctrl"], C_flip=np.nan, n_use=r["n_use"], n_tot=r["n_tot"],
                                detected=r["detected"], limit2=r["limit2"],
                                expA=r["exp_vals"][0], expB=r["exp_vals"][1],
                                ctrls=";".join("%.3e" % x for x in r["ctrls"])))
    write_csv("work/muse_kepcrosstalk/summary_pooled.csv", pooled_rows)

    det_intra = [r for r in intra_pairs if r["detected"]]
    det_inter = [r for r in inter_pairs if r["detected"]]
    headline = dict(
        n_agg_total=int(sum(m["n_agg"] for m in meta)),
        n_sat_total=int(sum(m["n_sat"] for m in meta)),
        med_err_med=float(np.median([m["med_err"] for m in meta])),
        med_a_med=float(np.median([m["med_a"] for m in meta])),
        intra_pooled={k: {kk: (vv if not isinstance(vv, list) else vv) for kk, vv in v.items()} for k, v in intra_pooled.items()},
        inter_pooled={k: {kk: (vv if not isinstance(vv, list) else vv) for kk, vv in v.items()} for k, v in inter_pooled.items()},
        n_detected_intra_pairs=len(det_intra), n_detected_inter_pairs=len(det_inter),
        detected_intra_pairs=det_intra[:50], detected_inter_pairs=det_inter[:50],
        parity_split=parity_rows,
    )
    with open("work/muse_kepcrosstalk/headline.json", "w") as f:
        json.dump(headline, f, indent=1, default=float)
    for r in pooled_rows:
        print("%s %s C=%.3e sigf=%.3e sigcons=%.3e n=%g/%g det=%s lim2=%.3e ctrls=%s expA=%s expB=%s"
              % (r["kind"], r["fam"], r["C"], r["sigma_formal"], r["sigma_cons"], r["n_use"], r["n_tot"],
                 r["detected"], r["limit2"], r["ctrls"], r["expA"], r["expB"]), flush=True)
    print("n_agg_total", headline["n_agg_total"], "n_sat_total", headline["n_sat_total"],
          "med_err", headline["med_err_med"], "med_a", headline["med_a_med"], flush=True)
    print("detected intra pairs", len(det_intra), "inter pairs", len(det_inter), flush=True)
    print("ANALYZE DONE", flush=True)


if __name__ == "__main__":
    main()
