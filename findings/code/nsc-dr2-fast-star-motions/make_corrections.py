"""Corrections table: every unblended fast star (0.1 arcsec/yr or more) whose nearest NSC DR2 entry has a wrong or missing motion.
One row per star: the entry a look-up returns, all entries that hold its sightings, and the motion after joining those sightings.
Same code and limits as the audit; the sightings are collected along the Gaia path, so the joined motion checks the link and does not replace Gaia's motion."""
import csv,json,math,sys,collections; import measure as Z,analyse3 as A3; from common import *; from nsc_mover_relink import relink
S={r['source_id']:r for r in csv.DictReader(open('sample2.csv'))}; n=lambda v,d=0:'' if v is None or not math.isfinite(v) else f'{v:.{d}f}'; rows=[]
for o in json.load(open(C+'pool2.json')):
    i=o['source_id']; s=o['star']; v=s['pm']
    if o['stratum']!='main' or o['role']!='program' or o['bin']<3 or S[i]['blend']=='1': continue
    cl,(la,lb,ln)=A3.verdict(s,v)
    if not ln: continue
    O,M=Z.load(i); I=ontrack(s,M); near=Z.nearest(s,O); own=collections.Counter(M['id'][I]); first={k:min(M['mjd'][j] for j in I if M['id'][j]==k) for k in own}; x,y=off(s,M['ra'],M['dec'])
    m=[(M['exposure'][j],M['mjd'][j],x[j],y[j],math.hypot(M['raerr'][j],M['decerr'][j])/2**.5) for j in range(len(x))]; f=relink(m,s['pmra'],s['pmdec']) if m else None
    use=f is not None and f['span']>=1 and f['err']<=max(v/5,20); ok=use and math.hypot(f['pmra']-s['pmra'],f['pmdec']-s['pmdec'])<=max(.15*v,30); e=near[1] if near else None
    rows.append(dict(gaia_dr3=i,ra=n(s['ra'],6),dec=n(s['dec'],6),gaia_pmra=n(s['pmra'],1),gaia_pmdec=n(s['pmdec'],1),G=n(s.get('G',s.get('phot_g_mean_mag',float('nan'))),2),outcome=cl,
        nearest_entry=e['id'] if e else '',nearest_is_the_star=int(bool(e) and e['id'] in own),nearest_pmra=n(e['pmra']) if e else '',nearest_pmdec=n(e['pmdec']) if e else '',some_entry_right=int(not la),
        entries=len(own),entry_ids_and_sightings=';'.join(f'{k}:{own[k]}' for k in sorted(own,key=first.get)),joined_pmra=n(f['pmra']) if use else '',joined_pmdec=n(f['pmdec']) if use else '',joined_error=n(f['err']) if use else '',
        joined_sightings=f['n'] if use else '',joined_span_yr=n(f['span'],1) if use else '',joined_agrees_with_gaia=int(ok) if use else ''))
rows.sort(key=lambda r:-math.hypot(float(r['gaia_pmra']),float(r['gaia_pmdec']))); w=csv.DictWriter(open(sys.argv[1],'w',newline=''),rows[0]); w.writeheader(); w.writerows(rows)
J=[r for r in rows if r['joined_agrees_with_gaia']==1]; K=collections.Counter(min(r['entries'],6) for r in rows)
print(f"stars {len(rows)} | no entry right {sum(not r['some_entry_right'] for r in rows)} | in two or more entries {sum(r['entries']>=2 for r in rows)}, together {sum(r['entries'] for r in rows if r['entries']>=2)} entries | entries per star {dict(sorted(K.items()))} | nearest entry is another object {sum(not r['nearest_is_the_star'] for r in rows)}")
print(f"joined: usable motion {sum(r['joined_pmra']!='' for r in rows)}, agrees with Gaia {len(J)}, does not {sum(r['joined_agrees_with_gaia']==0 for r in rows)}, none {sum(r['joined_pmra']=='' for r in rows)} | median error {sorted(float(r['joined_error']) for r in J)[len(J)//2]:.0f} mas/yr | nearest entry lists no motion {sum(r['nearest_pmra']=='' for r in rows)}, or one above 10 arcsec/yr {sum(r['nearest_pmra']!='' and math.hypot(float(r['nearest_pmra']),float(r['nearest_pmdec'] or 0))>1e4 for r in rows)}")
