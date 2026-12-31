"""Positions that others measured on the same photographs (archive of the Minor Planet Center; codes 260 and 261: scans of these photographs, 413: Siding Spring), within 75 minutes of the middle of the exposure: how far are they from
our paths, and how far is their middle from ours? Needs the files of fetch.py, search.py and tables.py"""
from tables import *


def place(l): return (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44] or 0) / 3600) * 15, (-1 if l[44] == "-" else 1) * (int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56].strip() or 0) / 3600)


if __name__ == "__main__":
    p, o, A, H, M, U = load(); Z = np.load(wpath("sure.npz")); L = [l.rstrip("\n") for l in open(path("mpc_numbered.txt"), encoding="latin1") if l[77:80] in ("260", "261", "413") and l[14] not in "sSrRvVxX"]
    num, t = np.array([number(l) for l in L], "i8"), np.array([when(l) for l in L]); s = np.lexsort((t, num)); num, t = num[s], t[s]; across, times = [], collections.defaultdict(list)
    for j in Z["k"][Z["measured"]]:
        z = A["plate"][j]; jd = p.mjd[z] + 2400000.5 + M[z, 0] / 1440; a, b = np.searchsorted(num, [A["ast"][j], A["ast"][j] + 1]); c = [i for i in range(a, b) if abs(t[i] - jd) < .052]
        if not c: continue
        d = [(t[i] - jd) * 1440 for i in c]; times[z].append((min(d) + max(d)) / 2)                                       # most of them give the beginning and the end of the trail
        for i, m in zip(c, d): ra, de = place(L[s[i]]); u = (M[z, 0] + m) / 60; mx, my = A["mx"][j], A["my"][j]; x, y = wrap(ra - A["ra"][j]) * np.cos(np.radians(A["de"][j])) * 3600 - mx * u, (de - A["de"][j]) * 3600 - my * u; across.append((x * my - y * mx) / np.hypot(mx, my))
    m = np.array([np.median(v) for z, v in times.items() if M[z, 2] >= 40]); print(len(across), "positions on", len(times), "photographs: %.2f arcsec beside our paths (half of them), %.2f (9 of 10)" % tuple(np.percentile(abs(np.array(across)), [50, 90])))
    print("their middle against ours, on", len(m), "photographs with at least 40 objects: %.1f minutes (half of them), %.1f (9 of 10)" % tuple(np.percentile(abs(m), [50, 90])))
