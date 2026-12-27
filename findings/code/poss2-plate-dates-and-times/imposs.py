import sys,math,re,collections
t=open(sys.argv[1],'rb').read().decode('utf-16'); L=t.splitlines()
i=next(k for k,l in enumerate(L) if l.startswith('-----')); sp=[m.span() for m in re.finditer('-+',L[i])]
H=[L[i-1][a:b].strip() for a,b in sp]; print(H); print(repr(L[i+1]))
R=[dict(zip(H,[l[a:b].strip() for a,b in sp])) for l in L[i+1:] if len(l)>sp[5][1]]
print('rows',len(R))
r_=math.radians
def jd(s):
    m=re.match(r'(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)(?::(\d\d))?',s)
    if not m: return None
    y,mo,d,h,mi=map(int,m.groups()[:5]); se=int(m[6] or 0)
    if mo<3: y-=1; mo+=12
    A=y//100; return int(365.25*(y+4716))+int(30.6001*(mo+1))+d-1524.5+2-A+A//4+(h+mi/60+se/3600)/24
def look(j,ra,de,lonW,lat):
    n=j-2451545; lst=(280.46061837+360.98564736629*n-lonW)%360
    g=r_((357.528+.9856003*n)%360); l=r_((280.46+.9856474*n+1.915*math.sin(g)+.02*math.sin(2*g))%360); e=r_(23.439)
    sra=math.degrees(math.atan2(math.cos(e)*math.sin(l),math.cos(l))); sd=math.degrees(math.asin(math.sin(e)*math.sin(l)))
    alt=lambda a,d:math.degrees(math.asin(math.sin(r_(lat))*math.sin(r_(d))+math.cos(r_(lat))*math.cos(r_(d))*math.cos(r_(lst-a))))
    return alt(sra,sd),alt(ra,de),((lst-ra+180)%360-180)/15
C=collections.defaultdict(list); bad=0
for r in R:
    try: j=jd(r['UTobservation']); ra=float(r['RightAscension']); de=float(r['Declination']); lon=float(r['longitude']); lat=float(r['latitude'])
    except (KeyError,ValueError): bad+=1; continue
    if j is None: bad+=1; continue
    s,a,ha=look(j,ra*15 if '--hours' in sys.argv else ra,de,lon,lat)
    try: lh=(float(r['hourangle'])+12)%24-12; dh=(ha-lh+12)%24-12
    except ValueError: dh=None
    C[(r['telescope'][:26],r['Survey'])].append((s,a,ha,dh,r))
print('unusable rows',bad); print('telescope, survey | N, sun>-5, field<5, midnight 00:00, |HA|>4h, median and spread of (computed-listed HA)')
for k,v in sorted(C.items()):
    d=sorted(x[3] for x in v if x[3] is not None); q=lambda p:d[int(p*(len(d)-1))] if d else float('nan')
    print(k,len(v),sum(x[0]>-5 for x in v),sum(x[1]<5 for x in v),sum('T00:00' in x[4]['UTobservation'] for x in v),sum(abs(x[2])>4 for x in v),'%.2f [%.2f %.2f]'%(q(.5),q(.05),q(.95)))
