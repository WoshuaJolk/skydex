import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'): os.environ[v]='1'
import csv, math, collections
ROOT='the project root'; W=ROOT+'/work/muse_keppersistence/'
os.makedirs(W, exist_ok=True)
def shift(a,b):
    return math.hypot((float(b['ra_ref'])-float(a['ra_ref']))*3600*math.cos(math.radians(float(a['dec_ref']))), (float(b['dec_ref'])-float(a['dec_ref']))*3600)
rows=[r for r in csv.DictReader(open(ROOT+'/work/transients/followup/CT1_third_roman_visits.csv')) if r['prog']=='1087']
rows.sort(key=lambda r: float(r['mjd_mid']))
print('CT1 rows prog1087', len(rows), collections.Counter(r['filt'] for r in rows), collections.Counter(r['exptime'] for r in rows))
print('dates', rows[0]['start'], rows[-1]['start'])
# keys counts
import subprocess
for pat in ['roman/public/1087/L4/.*_f146_cat.parquet','roman/public/1087/L2/.*_f146_cal.asdf','roman/public/1087/L4/']:
    out=subprocess.check_output(['grep','-c',pat,ROOT+'/data/index/keys.tsv'],text=True)
    print(pat, out.strip())
# distinct exps in L4 f146
txt=subprocess.check_output(['grep','roman/public/1087/L4/',ROOT+'/data/index/keys.tsv'],text=True)
exps=set()
for line in txt.splitlines():
    p=line.split(chr(9))[0].split('/')[-1]
    if '_f146_cat.parquet' in p: exps.add(p.split('_wfi')[0])
print('distinct L4 f146 exps in keys', len(exps), sorted(list(exps))[:3], sorted(list(exps))[-3:])
# f146 consecutive (in CT1 sorted, only f146 subsequence and also consecutive overall)
f146=[r for r in rows if r['filt']=='f146']
print('f146 rows', len(f146))
pairs=[]
for a,b in zip(rows, rows[1:]):
    gap=(float(b['mjd_mid'])-float(a['mjd_mid']))*1440
    pairs.append((a,b,gap,shift(a,b)))
def q(v,qs):
    s=sorted(v); return [round(float(s[min(len(s)-1,int(x*len(s)))]),3) for x in qs]
gaps=[p[2] for p in pairs]; shifts=[p[3] for p in pairs]
print('all consecutive gap pct', q(gaps,[0,.25,.5,.75,.9,.99]), 'max', max(gaps))
print('shift pct', q(shifts,[0,.25,.5,.75,.9,.99]), 'max', max(shifts))
print('--- F146->next overall transitions (any filt, shift>60 or gap<180) ---')
for a,b,g,s in pairs:
    if a['filt']=='f146':
        print(a['exp'],'->',b['exp'], f"gap={g:.2f}min shift={s:.1f} filt {a['filt']}->{b['filt']} expt {a['exptime']}->{b['exptime']} start {a['start']} ra {a['ra_ref']} dec {a['dec_ref']}")
print('--- F146 subsequence consecutive ---')
for a,b in zip(f146,f146[1:]):
    g=(float(b['mjd_mid'])-float(a['mjd_mid']))*1440
    print(a['exp'],'->',b['exp'], f"gap={g:.2f} shift={shift(a,b):.1f} expt {a['exptime']}->{b['exptime']} {a['start']}")
with open(W+'inventory_summary.txt','w') as f:
    f.write(f"CT1 1087 rows {len(rows)} filters {collections.Counter(r['filt'] for r in rows)} exptimes {collections.Counter(r['exptime'] for r in rows)}\n")
    f.write(f"distinct L4 f146 exps {len(exps)}\n")
    for a,b,g,s in pairs:
        if a['filt']=='f146':
            f.write(f"{a['exp']} -> {b['exp']} gap={g:.2f} shift={s:.1f} {a['filt']}->{b['filt']} expt {a['exptime']}->{b['exptime']} {a['start']}\n")
