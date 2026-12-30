"""Subarray success for a common displacement. A chord duration is geometric, not S/N."""

from network import *

x = pd.read_csv("refine.csv")
rows = []
for diameter in [250, 340, 430]:
    for minimum in [20, 30]:
        for pitch in range(10, 321, 5):
            half = np.sqrt(
                np.maximum(0, (diameter / 2) ** 2 - (minimum * x.speed_kms / 2) ** 2)
            )
            vals = np.array(
                [probability(9, pitch, b, sig) for b, sig in zip(half, x.sigma_m)]
            )
            rows.append(
                [diameter, minimum, pitch, *np.median(vals, axis=0), *vals.mean(axis=0)]
            )
d = pd.DataFrame(
    rows, columns="diameter_m minimum_ms pitch_m median1 median3 mean1 mean3".split()
)
d.to_csv("spacings.csv", index=False, float_format="%.7f")
for label, g in d.groupby(["diameter_m", "minimum_ms"]):
    print(
        label,
        g.loc[g.median3.idxmax(), ["pitch_m", "median3"]].values,
        g.loc[g.mean3.idxmax(), ["pitch_m", "mean3"]].values,
    )
