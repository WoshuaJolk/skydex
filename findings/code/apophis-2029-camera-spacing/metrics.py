from network import probability
import pandas as pd, numpy as np

x = pd.read_csv("refine.csv")
for c in ["central_ms", "sigma_m", "offset_m", "alt", "drop_mag", "sun"]:
    print(c, x[c].min(), x[c].median(), x[c].max())
print(
    "nr",
    (x.sigma_m > 340).sum(),
    (x.offset_m > 170).sum(),
    (x.drop_mag > 0.2).sum(),
    (x.central_ms > 100).sum(),
)
for diam in [250, 340, 430]:
    for pitch in [80, 240]:
        out = np.array(
            [
                probability(
                    9,
                    pitch,
                    np.sqrt(max(0, (diam / 2) ** 2 - (r.speed_kms * 15) ** 2)),
                    r.sigma_m,
                )
                for r in x.itertuples()
            ]
        )
        print(diam, pitch, np.median(out, axis=0), out.sum(axis=0))
