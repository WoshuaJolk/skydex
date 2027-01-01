import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Geometry helpers: s_region polygon parsing, tangent-plane point-in-polygon,
point-to-edge distance, chord separations. No numpy-thread surprises (env set
above before imports)."""
import re
import numpy as np

ARCSEC = 206264.80624709636

def parse_sregion(s):
    nums = [float(x) for x in re.findall(r"[-+]?\d+\.\d+(?:[eE][-+]?\d+)?", str(s))]
    if len(nums) < 6 or len(nums) % 2:
        return []
    v = np.array(nums, dtype=float).reshape(-1, 2)
    if len(v) > 1 and np.allclose(v[0], v[-1]):
        v = v[:-1]
    return [(float(a), float(b)) for a, b in v]

def poly_area_deg2(poly):
    if len(poly) < 3: return 0.0
    a = np.array(poly, float); dec0 = np.mean(a[:,1]); cd = np.cos(np.radians(dec0))
    x = a[:,0]*cd; y = a[:,1]
    return float(abs(np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y))/2.0)

def _xy(ra, dec, ra0, dec0):
    return (ra-ra0)*np.cos(np.radians(dec0)), dec-dec0

def point_in_polygon(ra, dec, poly):
    if len(poly) < 3: return False
    ra0 = float(np.mean([p[0] for p in poly])); dec0 = float(np.mean([p[1] for p in poly]))
    xs = np.array([(p[0]-ra0)*np.cos(np.radians(dec0)) for p in poly]); ys = np.array([p[1]-dec0 for p in poly])
    x, y = _xy(ra, dec, ra0, dec0)
    inside = False; j = len(xs)-1
    for i in range(len(xs)):
        xi, yi, xj, yj = xs[i], ys[i], xs[j], ys[j]
        if ((yi > y) != (yj > y)) and (x < (xj-xi)*(y-yi)/(yj-yi+1e-300)+xi):
            inside = not inside
        j = i
    return inside

def edge_dist_arcsec(ra, dec, poly):
    if len(poly) < 2: return np.inf
    ra0 = float(np.mean([p[0] for p in poly])); dec0 = float(np.mean([p[1] for p in poly]))
    cd = np.cos(np.radians(dec0))
    x, y = (ra-ra0)*cd, dec-dec0
    best = np.inf
    n = len(poly)
    for i in range(n):
        x1, y1 = (poly[i][0]-ra0)*cd, poly[i][1]-dec0
        x2, y2 = (poly[(i+1)%n][0]-ra0)*cd, poly[(i+1)%n][1]-dec0
        dx, dy = x2-x1, y2-y1; L2 = dx*dx+dy*dy
        t = 0.0 if L2 == 0 else np.clip(((x-x1)*dx+(y-y1)*dy)/L2, 0, 1)
        best = min(best, np.hypot(x-(x1+t*dx), y-(y1+t*dy)))
    return float(best*3600.0)

def unit(ra, dec):
    r = np.radians(np.asarray(ra, float)); d = np.radians(np.asarray(dec, float))
    return np.column_stack([np.cos(d)*np.cos(r), np.cos(d)*np.sin(r), np.sin(d)])

def chord_to_arcsec(c):
    return 2*np.arcsin(np.clip(np.asarray(c, float)/2, 0, 1))*ARCSEC

def classify_one(ra, dec, polys):
    """polys: list of dicts {exp, det, poly}. Returns (in_fp, exp, det, edge_as, bbox_dets).
    bbox_dets: (exp,det) whose bbox+0.02deg contains the point (download targeting)."""
    hits = []; bbox = []
    for p in polys:
        poly = p["poly"]; ras = [q[0] for q in poly]; decs = [q[1] for q in poly]
        if min(ras)-0.02 <= ra <= max(ras)+0.02 and min(decs)-0.02 <= dec <= max(decs)+0.02:
            bbox.append((p["exp"], int(p["det"])))
            if point_in_polygon(ra, dec, poly):
                hits.append(p)
    if not hits:
        return False, "", 0, np.inf, bbox
    h = hits[0]
    return True, h["exp"], int(h["det"]), edge_dist_arcsec(ra, dec, h["poly"]), bbox
