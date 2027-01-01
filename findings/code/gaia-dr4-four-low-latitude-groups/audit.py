"""Offline fixed-aperture audit for the selected Gaia DR4 fields. Python 3.10+."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import hypergeom

HERE = Path(__file__).resolve().parent
N = 4096
CUTS = [('narrow', .060, .18), ('baseline', .085, .25), ('wide', .120, .35)]
BINS = [14, 15, 16, 16.5, 17, 17.5, 18, 18.4, 18.8, 19.2]
FIELDS = 'source_id,l,b,parallax,pmra,pmdec,phot_g_mean_mag,bp_rp'
# ICRS to Galactic Cartesian rotation, transposed by row-vector multiplication.
ROT = np.array([[-.0548755604162154, -.8734370902348850, -.4838350155487132],
                [ .4941094278755837, -.4448296299600112,  .7469822444972189],
                [-.8676661490190047, -.1980763734312015,  .4559837761750669]])


def query(g):
    return (f"SELECT {FIELDS} FROM gaiadr4.gaia_source "
            f"WHERE l >= {g.l_low} AND l < {g.l_high} "
            f"AND b >= {g.b_low} AND b < {g.b_high} "
            "AND phot_g_mean_mag <= 19.2 AND bp_rp IS NOT NULL "
            "AND parallax BETWEEN 0.18 AND 3.5 AND parallax >= 3*parallax_error "
            "AND pmra_error <= 0.45 AND pmdec_error <= 0.45")


def unit(lon, lat):
    a, d = np.deg2rad(lon), np.deg2rad(lat)
    return np.stack([np.cos(a)*np.cos(d), np.sin(a)*np.cos(d), np.sin(d)], axis=-1)


def motion_offsets(xyz, f, g):
    # Parallel-transport the east basis vector along the shorter great circle. The
    # transported north vector follows by a 90-degree tangent-plane rotation.
    star = xyz @ ROT
    centre = unit(g.ra, g.dec)
    np.testing.assert_allclose(unit(g.l, g.b) @ ROT, centre, atol=1e-10, rtol=0)
    east = np.stack([-star[:, 1], star[:, 0], np.zeros(len(star))], axis=-1)
    east /= np.linalg.norm(east, axis=-1)[:, None]
    e0 = unit(g.ra + 90., 0.)
    n0 = np.cross(centre, e0)
    east -= ((east @ centre)/(1 + star @ centre))[:, None] * (star + centre)
    c, s = east @ e0, east @ n0
    np.testing.assert_allclose(c*c + s*s, 1., atol=1e-12, rtol=0)
    u = f.pmra.to_numpy()
    v = f.pmdec.to_numpy()
    return np.column_stack([c*u - s*v - g.pmra, s*u + c*v - g.pmdec])


def chord(radius):
    return 2*np.sin(np.deg2rad(radius)/2)


def margin(lon, lat, g):
    dl = np.minimum(lon - g.l_low, g.l_high - lon)
    meridian = np.rad2deg(np.arcsin(np.sin(np.deg2rad(dl))*np.cos(np.deg2rad(lat))))
    return np.minimum(meridian, np.minimum(lat - g.b_low, g.b_high - lat))


def sky_centres(g, rng):
    rows = []
    while sum(map(len, rows)) < N:
        l = rng.uniform(g.l_low, g.l_high, N)
        b = np.rad2deg(np.arcsin(rng.uniform(*np.sin(np.deg2rad([g.b_low, g.b_high])), N)))
        pts = unit(l, b)
        d = np.linalg.norm(pts - unit(g.l, g.b), axis=1)
        rows.append(pts[(margin(l, b, g) >= g.r) & (d >= chord(2*g.r))])
    return np.concatenate(rows)[:N]


def fake_motions(rng):
    theta = rng.uniform(0., 2*np.pi, N)
    rho = np.sqrt(rng.uniform(.75**2, 2.**2, N))
    return np.column_stack([rho*np.cos(theta), rho*np.sin(theta)])


def counts(points, centres, radius):
    return cKDTree(points).query_ball_point(centres, radius, return_length=True)


def shuffled(mags, inside, matched, rng):
    draws = np.zeros(N, dtype=np.int64)
    bins = np.searchsorted(BINS, mags, side='left')
    for j in np.unique(bins):
        mask = bins == j
        n = int(inside[mask].sum())
        m = int(matched[mask].sum())
        if n and m:
            draws += rng.hypergeometric(m, int(mask.sum()) - m, n, size=N)
    return draws


def load_field(g, root):
    options = [root/g.field/'stars.parquet', root/(g.field+'.parquet'), root/(g.field+'.csv')]
    path = next((p for p in options if p.is_file()), None)
    if path is None:
        raise FileNotFoundError(g.field)
    f = (pd.read_parquet(path) if path.suffix == '.parquet'
         else pd.read_csv(path, float_precision='round_trip'))
    f.columns = f.columns.str.lower()
    f = f[FIELDS.split(',')]
    if (len(f) != g.field_n or not f.source_id.is_unique or f.source_id.dtype.kind not in 'iu'
            or not np.isfinite(f.to_numpy()).all()
            or not f.l.between(g.l_low, g.l_high, inclusive='left').all()
            or not f.b.between(g.b_low, g.b_high, inclusive='left').all()
            or not f.parallax.between(.18, 3.5).all() or f.phot_g_mean_mag.max() > 19.2):
        raise ValueError(f"Check input completeness, source IDs and query for {g.field}")
    return f


def check(g, root):
    f = load_field(g, root)
    if margin(g.l, g.b, g) < 3.8*g.r:
        raise ValueError('Incomplete comparison disc')
    xyz = unit(f.l.to_numpy(), f.b.to_numpy())
    d = np.linalg.norm(xyz - unit(g.l, g.b), axis=1)
    inner, local = d <= chord(g.r), d <= chord(3.8*g.r)
    n0, n1 = int(inner.sum()), int(local.sum())
    if n0 != g.core_n:
        raise ValueError(f"Core count differs for {g.object}")
    dp = abs(f.parallax.to_numpy() - g.parallax)
    uv = motion_offsets(xyz, f, g)
    mag = f.phot_g_mean_mag.to_numpy()
    rng = np.random.default_rng(g.seed)
    sky = sky_centres(g, rng)
    sky_total = counts(xyz, sky, chord(g.r))
    pm = fake_motions(rng)
    for label, p, m in CUTS:
        par = dp <= p
        select = par & (np.linalg.norm(uv, axis=1) <= m)
        k = int((select & inner).sum())
        if k != getattr(g, label):
            raise ValueError(f"Prior count differs for {g.object} {label}")
        total = int(select.sum())
        near = int((local & select).sum())
        n_bright = int((select & inner & (mag <= 18.4)).sum())
        sky_k = counts(xyz[select], sky, chord(g.r))
        # Smaller hypergeometric upper tail means greater enrichment.
        sky_stat = hypergeom.sf(k-1, len(f), total, n0)
        sky_controls = hypergeom.sf(sky_k-1, len(f), total, sky_total)
        pm_k = counts(uv[par & inner], pm, m)
        pm_tot = counts(uv[par & local], pm, m)
        pm_stat = hypergeom.sf(k-1, n1, near, n0)
        pm_controls = hypergeom.sf(pm_k-1, n1, pm_tot, n0)
        if not np.isfinite([sky_controls, pm_controls]).all():
            raise ValueError("Invalid enrichment")
        shuf = shuffled(mag[local], inner[local], select[local], rng)
        ns = int((sky_controls <= sky_stat).sum())
        nm = int((pm_controls <= pm_stat).sum())
        nh = int((shuf >= k).sum())
        ranks = (1 + np.array([ns, nm, nh]))/(1 + N)
        limit = .01 if label == 'baseline' else .05
        out = dict(object=g.object, role=g.role, window=label, core_stars=n0, core_matches=k,
                   bright=n_bright, faint=k-n_bright, field_matches=total, local_stars=n1,
                   local_matches=near, local_background_expected=n0*(near-k)/(n1-n0),
                   draws=N, sky_median=np.median(sky_k), sky_max=sky_k.max(),
                   sky_count_ge=(sky_k >= k).sum(), sky_enrich_ge=ns, sky_rank=ranks[0],
                   pm_empty=(pm_tot == 0).sum(), pm_zero_core=(pm_k == 0).sum(),
                   pm_median=np.median(pm_k), pm_max=pm_k.max(), pm_count_ge=(pm_k >= k).sum(),
                   pm_enrich_ge=nm, pm_rank=ranks[1], shuffle_mean=shuf.mean(),
                   shuffle_max=shuf.max(), shuffle_count_ge=nh, shuffle_rank=ranks[2],
                   required_rank=limit, pass_window=bool((ranks <= limit).all()))
        yield out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fields', type=Path, default=Path('fields'))
    parser.add_argument('--queries', action='store_true', help='Print SQL for the six full fields and exit')
    parser.add_argument('--out', type=Path, default=Path('results.csv'))
    args = parser.parse_args()
    table = pd.read_csv(HERE/'targets.csv', float_precision='round_trip')
    rows = []
    for g in table.itertuples(index=False):
        if args.queries:
            print('-- ' + g.field + '\n' + query(g) + '\n')
            continue
        rows.extend(check(g, args.fields))
    if not args.queries:
        results = pd.DataFrame(rows)
        results['pass_object'] = results.groupby('object').pass_window.transform('all')
        results.to_csv(args.out, index=False, float_format='%.9g', lineterminator='\n')
        print(results[['object', 'window', 'core_matches', 'sky_enrich_ge',
                       'pm_enrich_ge', 'shuffle_count_ge', 'pass_object']].to_string(index=False))


if __name__ == '__main__':
    main()
