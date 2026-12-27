"""Builds visits.csv and stars.csv from public files. Not needed to check the numbers: measure.py reads the two CSV files.
Usage: uv run --with duckdb,numpy python extract.py FOLDER
FOLDER must hold
  BrightSourceEpochAstrometry_001.parquet, BrightSourceAstrometry_001.parquet  (Gaia DR4, folder Bright_stars, https://cdn.gea.esac.esa.int/Gaia/gdr4/)
  hip2.tsv  VizieR I/311/hip2 (van Leeuwen 2007), HIP,RArad,DErad,Plx,pmRA,pmDE and their errors, tab separated
  ubsc.tsv  VizieR J/AJ/164/36 (Zacharias et al. 2022), all columns, tab separated"""
import sys, csv, os, datetime
import numpy as np, duckdb
F = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); c = duckdb.connect()
NAMES = {5447:'Mirach',7588:'Achernar',9640:'Almach',9884:'Hamal',15863:'Mirfak',21421:'Aldebaran',24436:'Rigel',24608:'Capella',25336:'Bellatrix',25428:'Elnath',26311:'Alnilam',26727:'Alnitak',27989:'Betelgeuse',30438:'Canopus',32349:'Sirius',33579:'Adhara',34444:'Wezen',36850:'Castor',37279:'Procyon',37826:'Pollux',39953:'Gamma Velorum',41037:'Avior',44816:'Lambda Velorum',45238:'Miaplacidus',46390:'Alphard',49669:'Regulus',50583:'Algieba',54061:'Dubhe',60718:'Acrux',61084:'Gacrux',62434:'Mimosa',62956:'Alioth',65474:'Spica',68702:'Hadar',69673:'Arcturus',72607:'Kochab',80763:'Antares',82273:'Atria',85927:'Shaula',86228:'Sargas',87833:'Eltanin',91262:'Vega',97649:'Altair',102098:'Deneb',109268:'Alnair',112122:'Beta Gruis',113368:'Fomalhaut',113881:'Scheat'}
def tsv(name):
    head, out = None, {}
    for line in open(os.path.join(F, name)):
        if line.startswith('#') or not line.strip(): continue
        p = [x.strip() for x in line.rstrip('\n').split('\t')]
        if head is None: head = p; continue
        r = dict(zip(head, p))
        if r['HIP'].isdigit(): out[int(r['HIP'])] = r
    return out
hip, usno = tsv('hip2.tsv'), tsv('ubsc.tsv')
q = c.execute(f"select source_id,ra,dec,ra_error,dec_error,parallax,pmra,pmra_error,pmdec,pmdec_error,astrometric_params,astrometric_excess_noise,ruwe,rv_used_in_astrometry from '{F}/BrightSourceAstrometry_001.parquet' order by source_id")
cols = [d[0] for d in q.description]; stars = {}
for x in q.fetchall():
    r = dict(zip(cols, x)); cd = np.cos(np.radians(r['dec']))
    sep, h = min((np.hypot((float(hip[h]['RArad'])-r['ra'])*cd, float(hip[h]['DErad'])-r['dec'])*3600, h) for h in hip if h in NAMES)
    assert sep < 60, (r['source_id'], sep)
    r['name'], r['hip'] = NAMES[h], h
    for k, n in (('RArad','hip_ra'),('DErad','hip_dec'),('Plx','hip_plx'),('pmRA','hip_pmra'),('pmDE','hip_pmdec'),('e_Plx','hip_e_plx'),('e_pmRA','hip_e_pmra'),('e_pmDE','hip_e_pmdec')): r[n] = hip[h][k]
    u = usno.get(h, {})
    for k, n in (('RA_ICRS','usno_ra'),('DE_ICRS','usno_dec'),('plx','usno_plx'),('pmRA','usno_pmra'),('pmDE','usno_pmdec'),('e_RA_ICRS','usno_e_ra'),('e_DE_ICRS','usno_e_dec'),('e_pmRA','usno_e_pmra'),('e_pmDE','usno_e_pmdec'),('Source','usno_source')): r[n] = u.get(k, '')
    stars[r['source_id']] = r
keys = ['name','hip'] + cols + [k for k in next(iter(stars.values())) if k.startswith(('hip_','usno_'))]
with open(os.path.join(HERE, 'stars.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, keys, lineterminator='\n'); w.writeheader(); w.writerows(sorted(stars.values(), key=lambda r: r['name']))
V = []; q = c.execute(f"select source_id,transit_id,ra0,dec0,obs_time_tcb,obs_time_bary_corr,scan_pos_angle,parallax_factor_al,centroid_pos_al,centroid_pos_error_al,ipd_error_al,used_by_agis_al from '{F}/BrightSourceEpochAstrometry_001.parquet'"); total = 0
for sid, tid, ra0, dec0, t, tb, th, pf, w, e, ie, us in q.fetchall():
    total += 1; a = lambda v: np.array([np.nan if x is None else x for x in v], float)[1:]   # element 0 is the sky mapper, never used by the ESA solution; 1 to 9 are the astrometric CCDs
    t, th, w, e, ie, us = a(t), a(th), a(w), a(e), a(ie), np.array([bool(x) for x in us])[1:]
    ok = np.isfinite(w) & (e < 100)
    if ok.sum() < 3: continue
    r = stars[sid]; assert abs(ra0-r['ra']) < 1e-9 and abs(dec0-r['dec']) < 1e-9   # the epoch positions are offsets from the published 2017.5 position
    V.append([r['name'], sid, tid, (datetime.datetime(2010,1,1)+datetime.timedelta(microseconds=np.median(t[ok])/1e3)).strftime('%Y-%m-%d %H:%M'), f"{2010+(np.median(t[ok])+tb)/86400e9/365.25:.5f}", f"{np.median(th[ok]):.4f}", f"{pf:.5f}", int(ok.sum()), int((ok & us).sum()), f"{np.median(w[ok]):.3f}", f"{np.std(w[ok], ddof=1):.3f}", f"{np.median(ie[ok]):.4f}"])
with open(os.path.join(HERE, 'visits.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow('name,source_id,transit_id,date_tcb,epoch_tcb,scan_angle_deg,parallax_factor,n_ccd,n_ccd_used_by_esa,along_scan_mas,ccd_scatter_mas,centroid_error_mas'.split(',')); w.writerows(sorted(V, key=lambda v: (v[0], v[1], v[4])))
print(total, 'visits in the ESA file,', len(V), 'with at least 3 usable CCDs,', len(stars), 'entries')
