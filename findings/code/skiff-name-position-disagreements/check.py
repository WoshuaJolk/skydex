"""Recomputes distances, supports, statuses and every number in the text from rows.csv and counts.csv. Standard library only, offline.

How rows.csv was made: (1) all rows of VizieR B/mk/mktypes with a name of the form HD n or BD/CD/CPD zone n (component letter A to D allowed);
(2) position of that number from HD (III/135A), Tycho-HD (IV/25) or Hipparcos (I/239); (3) the rows more than 10 arcmin from it are the 126 kept;
(4) for each, every HD, BD, CD or CPD number SIMBAD lists within 1 arcmin of the row was compared with the printed one; (5) positions and V of both stars from SIMBAD, types from HD
where the star has an HD number, otherwise from SIMBAD with its reference; a type with no reference in SIMBAD is not used, since it might
come from this catalogue. type_source_also_used_by_row = yes: the comparison type and the row's type have one source, so it is no support."""
import csv,os,re,math,collections
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(H,'rows.csv'),encoding='utf-8')))
cnt=next(csv.DictReader(open(os.path.join(H,'counts.csv'))))
def num(x):
    try: v=float(x); return None if math.isnan(v) else v
    except ValueError: return None
def deg(s,hours):
    v=[float(x) for x in s.split()]+[0,0]; g=-1 if s.startswith('-') else 1
    return g*(abs(v[0])+v[1]/60+v[2]/3600)*(15 if hours else 1)
def sep(a,b,c,d):
    a,b,c,d=map(math.radians,(a,b,c,d))
    return 60*math.degrees(2*math.asin(math.sqrt(math.sin((b-d)/2)**2+math.cos(b)*math.cos(d)*math.sin((a-c)/2)**2)))
def sptype(s):
    """temperature class as a number, O0=0 ... M9=69; carbon and S stars as one group"""
    if re.match(r'\s*(C|N\d?|R\d?|S)\b',s): return 100
    m=re.search(r'([OBAFGKM])\s*(\d?)',s)
    return None if not m else 'OBAFGKM'.index(m.group(1))*10+int(m.group(2) or 5)
def fits(a,b): return a is not None and b is not None and abs(a-b)<=5
for r in rows:
    ra,de=deg(r['ra'],True),deg(r['dec'],False)
    dn=sep(ra,de,num(r['named_ra']),num(r['named_dec'])) if num(r['named_ra']) is not None else num(r['sep_named_arcmin'])
    do=sep(ra,de,num(r['other_ra']),num(r['other_dec'])) if num(r['other_ra']) is not None else None
    m,vn,vo=num(r['mag']),num(r['named_V']),num(r['other_V'])
    t,tn,to=sptype(r['sptype']),sptype(r['named_type']),sptype(r['other_type'])
    same_source=r['type_source_also_used_by_row']=='yes'
    s=[]
    if do is not None and do<1:
        s.append('number')
        if None not in (m,vn,vo) and abs(m-vo)<=0.5 and abs(m-vn)>0.5: s.append('magnitude')
        if not same_source and fits(t,to) and tn is not None and not fits(t,tn): s.append('type')
        if r['other_name_recno']: s.append('other_row')
    if dn<=float(r['limit_arcmin']): st='agrees_on_recheck'
    elif do is None or do>=1: st='no_one_slip_star'
    elif len(s)>=2 and not r['remark'].startswith(('not ','type too early')): st='counted'
    else: st='open'
    # neighbouring stars with neighbouring numbers: too close to call, so open
    if st=='counted' and sep(num(r['named_ra']),num(r['named_dec']),num(r['other_ra']),num(r['other_dec']))<15: st='open'
    r.update(status=st,supports='+'.join(s),d_named=dn,d_other=do)
swap={(r['named_star'],r['other_star']) for r in rows if r['other_star']}
for r in rows:   # two names exchanged between two places: a naming question, so open
    if r['status']=='counted' and (r['other_star'],r['named_star']) in swap: r['status']='open'
C=collections.Counter(r['status'] for r in rows)
N=int(cnt['rows_with_name_looked_up']); over=len(rows); bad=over-C['agrees_on_recheck']
K=[r for r in rows if r['status']=='counted']
print('catalogue rows',cnt['catalogue_rows'],'| looked up by name',N)
print('first pass: agree %d (%.3f%%), over the limit %d'%(N-over,100*(N-over)/N,over))
print('of those over: counted %d, open %d, no one-slip star %d, agrees on recheck %d'%(C['counted'],C['open'],C['no_one_slip_star'],C['agrees_on_recheck']))
print('after recheck: agree %d of %d (%.3f%%), disagree %d'%(N-bad,N,100*(N-bad)/N,bad))
print('counted: star names',len({r['name'] for r in K}),'| supports',dict(collections.Counter(x for r in K for x in r['supports'].split('+'))))
print('counted: median distance from named star %.0f arcmin, over 1 degree %d'%(sorted(r['d_named'] for r in K)[len(K)//2],sum(r['d_named']>60 for r in K)))
print('counted: supports beyond the number: two or more %d, one %d'%(sum(r['supports'].count('+')>=2 for r in K),sum(r['supports'].count('+')==1 for r in K)))
assert sum(C.values())==over
# status per row, and the chart file
with open(os.path.join(H,'status.csv'),'w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh,lineterminator='\n'); w.writerow(['recno','name','other_star','status','supports','sep_named_arcmin'])
    for r in rows: w.writerow([r['recno'],r['name'],r['other_star'],r['status'],r['supports'],'%.2f'%r['d_named']])
label={'counted':'counted','open':'open','no_one_slip_star':'no one-slip star'}
text='dec_deg,distance_arcmin,group\n'+''.join('%.2f,%.2f,%s\n'%(deg(r['dec'],False),r['d_named'],label[r['status']]) for r in rows if r['status'] in label)
p=os.path.join(H,'chart.csv')
if os.path.exists(p): assert open(p,encoding='utf-8').read().replace('\r','')==text,'chart.csv differs'
else: open(p,'w',encoding='utf-8',newline='').write(text)
assert (C['counted'],C['open'],C['no_one_slip_star'],C['agrees_on_recheck'])==(60,24,25,17) and N-bad==288888 and len({r['name'] for r in K})==56
print('OK')
