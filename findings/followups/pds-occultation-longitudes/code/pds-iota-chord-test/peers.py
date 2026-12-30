from cross import pd, np


def peers(a):
    # Only number-designated objects. Coordinates on conventional longitude interval.
    c = a[(a.eligible) & a.standard].copy()
    controls = c[~c.flip & ~c.sflip].copy()
    targets = c[c.flip & ~c.sflip].copy()
    # Collapse duplicates sharing both site coordinates to one median per site.
    keys = ["event", "site"]
    controls["cx"] = controls.as_is_dx
    controls["cy"] = controls.as_is_dy
    q = controls.groupby(keys, as_index=False)[["cx", "cy"]].median()
    baseline = q.groupby("event").agg(
        nx=("cx", "size"), cx=("cx", "median"), cy=("cy", "median")
    )
    b = targets.join(baseline, on="event", how="inner").copy()
    for n in ["as_is", "invert"]:
        b["peer_" + n] = np.hypot(b[n + "_dx"] - b.cx, b[n + "_dy"] - b.cy)
    # Negative control with other sites only. For each unaffected site, leave that site out.
    k = q.merge(q, on="event", suffixes=["", "2"])
    k = k[(k.site != k.site2)]
    neg = controls.drop(columns=["cx", "cy"]).merge(
        k.groupby(keys).agg(
            nx=("cx2", "size"), cx=("cx2", "median"), cy=("cy2", "median")
        ),
        on=keys,
    )
    for n in ["as_is", "invert"]:
        neg["peer_" + n] = np.hypot(neg[n + "_dx"] - neg.cx, neg[n + "_dy"] - neg.cy)
    return pd.concat([b, neg])
