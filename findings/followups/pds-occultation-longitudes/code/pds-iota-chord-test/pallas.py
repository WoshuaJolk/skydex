"""Reconstruct both endpoints of each selected Pallas chord for the figure."""

from plane import project, orient
from cross import pd, np


def pallas(a):
    z = a[a.eligible & (a.event == 38)].copy()
    out = z[["row", "event", "obs", "flip"]].copy()
    out["flip"] = out.flip.astype(int)
    for contact in ["D", "R"]:
        z["mid"] = z.Dt if contact == "D" else z.Dt + z.dur
        times = orient(z)
        for label, sg in [("pds", 1), ("iota", np.where(z.flip, -1, 1))]:
            dx, dy, _ = project(z, *times, sg)
            out[label + "_" + contact + "_x"] = dx
            out[label + "_" + contact + "_y"] = dy
    return out.sort_values("row").round(5)
