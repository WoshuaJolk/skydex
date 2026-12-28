"""Rebuild OmegaCAM forecasts from public ESO raw detector HDUs and local Gaia DR3/PS1 rows.
Linux and a cache directory are recommended. The program uses public HTTP byte ranges.
"""

from omega_cache import save
from omega_source import *
from omega_score import failed_psf
import omega_score as main
import omega_off as off
import omega_stationary as stationary
import omega_zp as zp
import shutil


def download(r):
    key = detector(r)
    d = records.loc[key]
    path = raw / (key + ".fits")
    if path.exists():
        assert digest(path.read_bytes()) == d.sha256
        return path
    # The public FITS compression headers can change. Do not mix file vintages.
    phu, size = byte_range(r.dp_id, 0, int(d.phu_stop))
    extension, n = byte_range(r.dp_id, int(d.start), int(d.stop))
    assert size == n == d["size"]
    payload = phu + extension
    assert digest(payload) == d.sha256, ("checksum", key)
    head = verify(r, payload)
    assert head["EXTNAME"] == d.extension
    tmp = path.with_suffix(".part")
    tmp.write_bytes(payload)
    tmp.replace(path)
    return path


def validate():
    for tag in ("outcome", "pair-summary", "photometry"):
        ref = pd.read_csv(source / (tag + ".csv"))
        got = pd.read_csv(folder / "scores" / (target + "-" + tag + ".csv"))
        for name in ref.select_dtypes(include=np.number):
            np.testing.assert_allclose(got[name], ref[name], rtol=1.0e-5, atol=1.0e-5)
    print("OmegaCAM main and same-sky results verified")


def run():
    if len(sys.argv) < 2:
        raise SystemExit("omega_rebuild.py CACHE [discard]")
    q = all_rows()
    table = {detector(r): r for r in q.itertuples(index=False)}
    stars = pd.read_csv(source / "gaia.csv")
    plan = pd.read_csv(source / "ref-candidates.csv")
    shutil.copy(source / "ref-candidates.csv", folder)
    for key, r in table.items():
        (meta / (key + ".json")).write_text(
            json.dumps({"sha256": records.loc[key, "sha256"]})
        )
        tasks = plan[plan.ref.eq(key) & plan.eligible]
        done = (folder / "cal" / (key + ".npz")).exists()
        if not done or (len(tasks) and not (folder / "ref" / (key + ".npz")).exists()):
            path = download(r)
            try:
                save(r, stars)
            except ValueError as e:
                if "too few clean PSF stars 0" not in str(e) or not failed_psf(r):
                    raise
            if len(tasks):
                off.make(r, tasks, table)
            if "discard" in sys.argv:
                assert digest(path.read_bytes()) == records.loc[key, "sha256"]
                path.unlink()
    # Joint color response for both fields. The point-source data in the other
    # field set part of the calibration. Replace our field's counts from pixels.
    refs = pd.read_csv(source / "matched-stars.csv")
    for key, r in table.items():
        t = pd.read_csv(folder / "stars" / (key + ".csv"))
        use = refs.exposure.eq(key)
        if not use.any():
            continue
        m = refs[use]
        v = t.set_index("source_id").loc[m.source_id]
        assert v.psf_used.all()
        np.testing.assert_allclose(v.psf_counts, m.psf_counts, rtol=2.0e-5)
        refs.loc[use, "zp"] = m[r.band + "MeanPSFMag"] + 2.5 * np.log10(
            v.psf_counts.to_numpy()
        )
    zp.solve(refs)
    main.run(target)
    stationary.run(target)
    validate()


if __name__ == "__main__":
    run()
