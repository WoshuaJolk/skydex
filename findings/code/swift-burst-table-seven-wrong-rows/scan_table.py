"""Compare every row of the Swift burst table with the GCN circulars. Needs numpy.

Usage: python3 scan_table.py table.txt archive.json.tar.gz outdir
  table.txt: the tab-delimited file linked from https://swift.gsfc.nasa.gov/archive/grb_table/fullview/
  archive.json.tar.gz: https://gcn.nasa.gov/circulars/archive.json.tar.gz
Writes all_times.csv, sample60.csv and far_positions.csv. About a minute.
"""
import csv,json,re,random,sys,tarfile
import numpy as np
rows=list(csv.DictReader(open(sys.argv[1],encoding='latin-1'),delimiter='\t'))
circ={}
with tarfile.open(sys.argv[2],'r|gz') as tar:
    for m in tar:
        if m.isfile() and m.name.endswith('.json'):
            d=json.loads(tar.extractfile(m).read()); circ[str(d['circularId'])]=dict(subject=d.get('subject') or '',body=d.get('body') or '')
SEVEN={'100316D','130606B','250317B','241229B','190531B','220511A','081203B'}
by={}
for k,v in circ.items():
    for n in set(re.findall(r'GRB\s*-?(\d{6}[A-Za-z]?)',v['subject'])): by.setdefault(n.upper(),[]).append(k)
def circs(name):
    c=list(by.get(name,[]))
    if name[-1]=='A' : c+=by.get(name[:-1],[])   # the first burst of a day was often named without a letter
    if name.isdigit(): c+=by.get(name+'A',[])
    return sorted(set(c),key=float)
def sec(s):
    h,m,x=s.split(':'); return int(h)*3600+int(m)*60+float(x)
HMS=r'(\d{1,2}:\d{2}:\d{2}(?:\.\d+)?)'
PAT=[r'\bAt\s+(?:about\s+|approximately\s+)?(?:\d{4}-\d{2}-\d{2}[T ])?'+HMS+r'\s*(?:\(?UTC?\)?)?[^.]{0,200}?(?:trigger|detect|locat|discover)',
     r'\bT[_ ]?0\s*(?:\([A-Za-z/ -]*\))?\s*(?:=|:|at|is|~)\s*(?:\d{4}-\d{2}-\d{2}[T ]\s*)?(?:[\d.]+ s UT \()?'+HMS,
     r'(?:trigger(?:ed)?|detected|occurr\w+|T0|trigger time)[^.;]{0,160}?\b(?:at|on|=|:|\()\s*(?:\d{4}-\d{2}-\d{2}[T ]\s*)?'+HMS+r'\s*(?:\(?UTC?)']
def times(name):
    out=[]
    for c in circs(name):
        b=re.sub(r'\s+',' ',circ[c]['body'])
        for p in PAT:
            m=re.search(p,b,re.I)
            if m:
                t=sec(m[1]); out.append((c,t,m[1])); break
    return out
def dt(a,b):
    d=abs(a-b); return min(d,86400-d)
def test(name,cell):
    """None = no time found; else (flag, smallest difference, circulars)"""
    if not re.match(r'\d+:\d+:\d+',cell or ''): return None
    ts=times(name)
    if not ts: return None
    c=sec(re.match(r'\d+:\d+:\d+(\.\d+)?',cell)[0]); ds=[dt(c,t[1]) for t in ts]
    n=sum(d<=120 for d in ds)
    return (n==0 or n<len(ds)/2, min(ds), n, len(ds), [(t[0],t[2]) for t in ts])
def deg(ra,dec):
    def f(s,h):
        s=s.strip()
        if ':' not in s: return float(s)
        sg=-1 if s.startswith('-') else 1
        a=[abs(float(x)) for x in s.split(':')]; v=a[0]+a[1]/60+a[2]/3600
        return sg*v*(15 if h else 1)
    return f(ra,1),f(dec,0)
def sep(a,b):
    a,b=np.radians(a),np.radians(b)
    u=lambda p:np.array([np.cos(p[1])*np.cos(p[0]),np.cos(p[1])*np.sin(p[0]),np.sin(p[1])])
    x,y=u(a),u(b); return float(np.degrees(np.arctan2(np.linalg.norm(np.cross(x,y)),x@y)))
def pos(r):
    try: return sep(deg(r['BAT RA (J2000)'],r['BAT Dec (J2000)']),deg(r['XRT RA (J2000)'],r['XRT Dec (J2000)']))
    except ValueError: return None
def zs(name):
    o=[]
    for c in circs(name):
        b=re.sub(r'\s+',' ',circ[c]['subject']+'. '+circ[c]['body'])
        for m in re.finditer(r'(?:\bz\s*(?:=|~)\s*|redshift (?:of|is|at)?\s*(?:about |z\s*=\s*)?)(\d+\.\d+)',b,re.I): o.append((c,float(m[1])))
    return o
D=sys.argv[3]+'/'
allt=re.compile(r'(?<![\d:])(\d{1,2}:\d{2}:\d{2}(?:\.\d+)?)')
def other(c,n):
    names=re.findall(r'(?:GRB|XRF)\s*-?(\d{6})',circ[c]['subject']); return bool(names) and n[:6] not in names
out=[];uns=[];noc=0
for r in rows:
    n=r['GRB']; cell=re.match(r'\d+:\d+:\d+(\.\d+)?',r['Time [UT]'] or '')
    if not cell: noc+=1; out.append((n,r['Time [UT]'],'','','','')); continue
    c=sec(cell[0]); cs=set(circs(n))|{x for x in re.findall(r'GCN\s+(\d+)',r['References']+' '+r['Comments']) if x in circ and not other(x,n)}
    best=min(((dt(c,sec(m)),float(q),q,m) for q in cs for m in allt.findall(circ[q]['body']) if int(m.split(':')[0])<24),default=None)
    a=test(n,r['Time [UT]'])
    out.append((n,cell[0],best[2] if best else '',best[3] if best else '',f'{a[2]}' if a else '',f'{a[3]}' if a else ''))
    if not best or best[0]>5: uns.append(n); print('unsupported',n,cell[0],best,r['Trigger Number'])
print(len(rows),noc,len(uns))
with open(D+'all_times.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(['burst','table_time','nearest_circular','time_in_it','readings_within_120_s','readings']); w.writerows(out)
# sample
pool=[r for r in rows if r['GRB'] not in SEVEN]; S=random.Random(20270101).sample(pool,60); idx={id(r):i for i,r in enumerate(rows)}
with open(D+'sample60.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(['burst','table_time','readings','next_row_time','table_bat_ra','table_bat_dec','table_xrt_ra','table_xrt_dec','table_redshift','circular_redshifts'])
    for r in S:
        t=times(r['GRB']); nx=rows[(idx[id(r)]+1)%len(rows)]['Time [UT]']
        b=test(r['GRB'],nx)
        if not(b and b[0]): print('swap not flagged',r['GRB'],nx,b)
        w.writerow([r['GRB'],r['Time [UT]'],' '.join(f'{a}={c}' for a,_,c in t),nx,r['BAT RA (J2000)'],r['BAT Dec (J2000)'],r['XRT RA (J2000)'],r['XRT Dec (J2000)'],r['Redshift'],' '.join(f'{a}={z}' for a,z in zs(r['GRB']))])
far=[]
for r in rows:
    p=pos(r)
    if p and p>1:
        a,d=r['BAT RA (J2000)'],r['BAT Dec (J2000)']; short=lambda s:re.escape(s.lstrip('-+').rstrip('0').rstrip('.'))
        hit=[c for c in circs(r['GRB']) if re.search(r'(?<![\d.])'+short(a),circ[c]['body']) and re.search(r'(?<![\d.])'+short(d),circ[c]['body'])]
        far.append((r['GRB'],r['Trigger Number'],a,d,r['XRT RA (J2000)'],r['XRT Dec (J2000)'],hit[0] if hit else ''))
with open(D+'far_positions.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(['burst','detected_by','table_bat_ra','table_bat_dec','table_xrt_ra','table_xrt_dec','circular_with_bat_position']); w.writerows(far)
