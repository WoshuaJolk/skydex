"""Optional rebuild from the parent table, VizieR exports and ESA TAP CSVs.
See NOTES.md for the exact input filenames. Operates on the supplied data directory.
"""

import sys
from pathlib import Path

from replay import PARAMS, np, pd, state, projection
from position_check import catalog


def main(src, dest):
    dest.mkdir(exist_ok=True, parents=True)
    p = pd.read_csv(src / "escaped_9d_siblings.csv")
    members = []
    for tag in ("NGC_752", "Melotte_25"):
        d = catalog(src / ("686_" + tag + ".tsv"))
        d = d[d.inrt.str.strip() == "1"].copy()
        d["parent_cluster"] = tag
        d["source_id"] = d.GaiaDR3.astype("int64")
        members.append(d)
    sel = pd.concat(members, ignore_index=True)
    assert len(sel) == 582
    keys = pd.concat([sel.source_id, p.source_id])
    ids = ",".join(str(i) for i in sorted(keys))
    for dr in [3, 4]:
        sql = f"SELECT * FROM gaiadr{dr}.gaia_source WHERE source_id IN ({ids})"
        (dest / f"gaia{dr}.adql").write_text(sql + "\n")
    if not (src / "gaia4.csv").exists():
        print("Export gaia3.adql and gaia4.adql via ESA TAP to the input directory.")
        return
    g4 = pd.read_csv(src / "gaia4.csv")
    g3 = pd.read_csv(src / "gaia3.csv")
    attrs = ["parent_cluster", "source_id", "tmin_back_myr"]
    t = p[attrs].merge(g4, how="left", on="source_id", validate="1:1")
    fields = (
        attrs + PARAMS + ["tentative_parallax_bias"] + [k + "_error" for k in PARAMS]
    )
    fields += [
        a + "_" + b + "_corr"
        for i, a in enumerate(PARAMS[:5])
        for b in PARAMS[i + 1 : 5]
    ]
    t = t[fields].merge(
        g3[["source_id", "ra", "dec", "pmra", "pmdec"]],
        on="source_id",
        suffixes=("", "_dr3"),
        validate="1:1",
    )
    assert len(t) == 6
    t.to_csv(dest / "targets.csv", index=False)
    kept = []
    for tag in ("NGC_752", "Melotte_25"):
        m = sel[sel.parent_cluster == tag].merge(g4, on="source_id", validate="1:1")
        sep = np.hypot(
            (m.ra - m.RA_ICRS.astype(float)) * 3.6e6 * np.cos(np.radians(m.dec))
            - 1.5 * m.pmRA.astype(float),
            (m.dec - m.DE_ICRS.astype(float)) * 3.6e6 - 1.5 * m.pmDE.astype(float),
        )
        m = m[
            (sep < 100)
            & (m.unreliable_astrometry.eq(False))
            & (m.ruwe < 1.25)
            & (m.radial_velocity_error < 1.0)
            & (m.rv_assumed_sb2.eq(False))
            & (m.has_systemic_rv.eq(False))
            & (m.rv_renormalised_gof < 4)
            & (m.rv_nb_transits >= 5)
            & (m.parallax > 0)
            & m.tentative_parallax_bias.notna()
        ].sort_values("source_id")
        m = m.merge(
            g3[["source_id"] + PARAMS + ["radial_velocity_error"]],
            on="source_id",
            how="left",
            suffixes=("", "_dr3"),
            validate="1:1",
        )
        fields = (
            ["parent_cluster", "source_id"]
            + PARAMS
            + ["tentative_parallax_bias", "radial_velocity_error", "bp_rp", "logg"]
        )
        if tag == "NGC_752":
            ok = m.radial_velocity_error_dr3 < 2
            m.loc[ok, "dr3_los"] = projection(
                state(m.loc[ok, [k + "_dr3" for k in PARAMS]])
            )
            fields += ["dr3_los"]
        kept.append(m[fields])
    out = pd.concat(kept, ignore_index=True)
    assert len(out) == 156
    out.to_csv(dest / "cores.csv", index=False)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
