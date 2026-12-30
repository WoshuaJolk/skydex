from pathlib import Path
import numpy as np, os, pandas as pd
from network import probability
from astro import data
from replay import unpack
from tempfile import TemporaryDirectory
from shutil import copyfile

root = Path(__file__).resolve().parent
s = pd.read_csv(root / "seeds.csv")
p = pd.read_csv(root / "refine.csv")
d = pd.read_csv(root / "shortlist.csv")
assert len(d) == 756 and (d.land_samples > 0).sum() == 340 and d.strict.sum() == 192
assert set(d.id[d.strict_land > 0]) == set(p.hip) and p.hip.nunique() == 60
with TemporaryDirectory() as tmp:
    orig = os.getcwd()
    copyfile(root / "observer.json", Path(tmp) / "observer.json")
    os.chdir(tmp)
    try:
        unpack()
        assert all(Path("histobs/hip" + str(r.id)).is_file() for r in s.itertuples())
        m = pd.DataFrame(data(r) for r in s.itertuples())
    finally:
        os.chdir(orig)
for key in ["hip", "drop_mag", "central_ms", "speed_kms", "sigma_m", "offset_m"]:
    np.testing.assert_allclose(m[key], p[key], rtol=1e-6, atol=0.01)
assert (m.sigma_m > 340).sum() == 58 and (m.offset_m > 170).sum() == 56
for pitch, targets in [(80, [0.704438, 0.515557]), (240, [0.985858, 0])]:
    a = np.array(
        [
            probability(
                9, pitch, np.sqrt(max(0, 170**2 - (r.speed_kms * 15) ** 2)), r.sigma_m
            )
            for r in m.itertuples()
        ]
    )
    np.testing.assert_allclose(np.median(a, 0), targets, atol=2e-6)
print("Verified all 60 JPL series, the camera spacings and 756 screened stars.")
g = pd.read_csv(root / "spacings.csv").query("minimum_ms == 30")
assert len(g) == 189
for width, best in [(250, 40), (340, 85), (430, 125)]:
    speeds = p.speed_kms.to_numpy()
    sigma = p.sigma_m.to_numpy()
    half = np.sqrt(np.maximum(0, (width / 2) ** 2 - (15 * speeds) ** 2))
    vals = g[g.diameter_m == width]
    ys = [
        np.median([probability(9, p, b, s)[1] for b, s in zip(half, sigma)])
        for p in vals.pitch_m
    ]
    np.testing.assert_allclose(ys, vals.median3, atol=1.0e-6)
    assert vals.pitch_m.iloc[np.argmax(ys)] == best
print("Verified the three diameter-dependent spacing peaks.")
