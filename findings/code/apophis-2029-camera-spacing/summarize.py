import pandas as pd

allpoints = pd.read_csv("landpoints.csv")
allpoints[allpoints.id.isin([49669, 37826, 64962])][
    ["id", "t", "lon", "lat", "alt", "sun", "dur", "strong"]
].to_csv("paths.csv", index=False, float_format="%.5f")
df = pd.read_csv("geometric-screen.csv")
p = allpoints[allpoints.region != "Sea"]
g = p.groupby("id").agg(
    land_samples=("id", "size"),
    strict_land=("strong", "sum"),
    regions=("region", lambda s: " | ".join(s.drop_duplicates())),
)
j = (
    df[df.pass_screen]
    .merge(g, on="id", how="left")
    .fillna({"strict_land": 0, "land_samples": 0})
)
j = j.sort_values(["strict_land", "V"], ascending=[False, True])
j.to_csv("shortlist.csv", index=False)
print(
    len(df),
    df.dark.sum(),
    len(j),
    j.strict.sum(),
    (j.land_samples > 0).sum(),
    (j.strict_land > 0).sum(),
)
