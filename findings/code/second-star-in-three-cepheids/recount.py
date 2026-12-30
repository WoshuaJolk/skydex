"""Counts the numbers of the entry again. Plain Python 3, no packages, some seconds.
1. The rule for the pictures, applied to the table of 225 stars. 2. The pull on the four stars' places, fitted again from Gaia's
single positions. 3. The second measurement against ours. 4. How much too bright and too near each star looks. 5. The range that chance leaves.
6. The second entries in Gaia's list. 7. Is the fourth star bright enough for an RR Lyrae star?"""
import csv,math,os,collections
HERE=os.path.dirname(os.path.abspath(__file__))
rows=lambda f:list(csv.DictReader(open(os.path.join(HERE,f))))
num=lambda x:float(x) if x not in('',None) else None

# ---- 1. the table of all stars that were looked at
S=rows('stars-225.csv'); W=collections.Counter(); bad=0
for r in S:
    d,f,g,A,e=(num(r[k]) for k in('distance_mas','share','gain','pull','pull_error')); two=60<=d<=500 and f>=.02 and g>=.5
    if two: ok=.6<=A<=1.6 and A>5*e; w=('two, shown twice' if ok else 'pictures only') if d<=400 else 'farther than 400'
    elif r['result'].startswith('a light farther'): w='outside the rule'; bad+=not(d>500 and f>=.02 and g>=.5)
    elif r['result'].startswith('slides'): w='slides only'; bad+=not float(r['slide_mas'])>=7*float(r['slide_error_mas'])
    else: w='nothing seen'
    said={'two, shown twice':'two, shown twice','a second light in the pictures only':'pictures only','no second light seen':'nothing seen'}.get(r['result'],w)
    bad+=said!=w; r['w']=w
    if r['neighbor']=='0': W[r['kind'],w]+=1
print('stars looked at: %d, of them %d without a neighbor in Gaia\'s list (%d with one)'%(len(S),sum(r['neighbor']=='0' for r in S),sum(r['neighbor']=='1' for r in S)))
for k in('Cepheid','RR Lyrae'): print('  %-8s %3d:'%(k,sum(n for (a,_),n in W.items() if a==k)),', '.join('%s %d'%(w,n) for (a,w),n in sorted(W.items(),key=lambda x:-x[1]) if a==k))
print('  rows where the rule and the table disagree:',bad)

# ---- 2. the pull on the place
def median(v): v=sorted(v); n=len(v); return (v[n//2]+v[(n-1)//2])/2
def pull(U,r,S2=53.):
    "how far a second light r times as bright, at the distance U along the scan, draws the measured place (mas)"
    d=0.; k=4*S2*S2
    for _ in range(40): a=math.exp(-d*d/k); b=r*math.exp(-(U-d)**2/k); d=.5*d+.5*b*U/(a+b)
    return d
def solve(N,y,extra):
    "N x = y by elimination; also the error of the unknown number `extra`"
    n=len(y); M=[N[i][:]+[y[i],1. if i==extra else 0.] for i in range(n)]
    for i in range(n):
        p=max(range(i,n),key=lambda j:abs(M[j][i])); M[i],M[p]=M[p],M[i]; q=M[i][i]; M[i]=[v/q for v in M[i]]
        for j in range(n):
            if j!=i and M[j][i]: c=M[j][i]; M[j]=[a-c*b for a,b in zip(M[j],M[i])]
    return [m[n] for m in M],math.sqrt(max(M[extra][n+1],0))
GRID=[0.]+[.01*(20/.01)**(i/69) for i in range(70)]
def fit(T,w,e):
    "all terms at once, one more error X common to all passages (largest likelihood), passages more than 5 errors off left out"
    m=len(T[0]); s=[max(abs(t[k]) for t in T) or 1. for k in range(m)]; T=[[t[k]/s[k] for k in range(m)] for t in T]; ok=[True]*len(w)
    for _ in range(5):
        best=None; I=[i for i in range(len(w)) if ok[i]]
        for X in GRID:
            q=[1/(e[i]**2+X*X) for i in I]; N=[[0.]*m for _ in range(m)]; y=[0.]*m
            for c,i in zip(q,I):
                t=T[i]
                for a in range(m):
                    v=c*t[a]; y[a]+=v*w[i]; R=N[a]
                    for b in range(a,m): R[b]+=v*t[b]
            for a in range(m):
                for b in range(a): N[a][b]=N[b][a]
            x,err=solve(N,y,m-1); res=[w[i]-sum(a*b for a,b in zip(T[i],x)) for i in I]; L=sum(c*r*r for c,r in zip(q,res))-sum(math.log(c) for c in q)
            if best is None or L<best[0]: best=(L,X,x,err)
        L,X,x,err=best; new=[abs(w[i]-sum(a*b for a,b in zip(T[i],x)))/math.hypot(e[i],X)<5 for i in range(len(w))]
        if new==ok: break
        ok=new
    return dict(L=L,X=X,A=x[-1]/s[-1],e=err/s[-1],ok=ok)
def terms(P):
    m0=median([p[6] for p in P]); out=[]
    for t,a,w,e,p,c,g in P: s,k,m=math.sin(a),math.cos(a),g-m0; out.append([s,k,t*s,t*k,p,c,m,m*c,t*t*s/2,t*t*k/2])
    return out
def star(P,rho,pa,f):
    "the pull of a steady second light, as a multiple of what the pictures predict; and how much better than without one"
    m0=median([p[6] for p in P]); F=[10**(-.4*(p[6]-m0)) for p in P]; mean=sum(F)/len(F); F=[x/mean for x in F]; b=f/(1+f); T=terms(P); w=[p[2] for p in P]; e=[p[3] for p in P]
    d=[pull(rho*math.cos(p[1]-math.radians(pa)),b/max(x-b,b/3)) for p,x in zip(P,F)]
    A=fit([t+[u] for t,u in zip(T,d)],w,e); K=[i for i in range(len(P)) if A['ok'][i]]
    # both fits once more on the passages that the first one kept, so that they can be compared
    Q=[P[i] for i in K]; T=terms(Q); w=[w[i] for i in K]; e=[e[i] for i in K]; d=[d[i] for i in K]
    A=fit([t+[u] for t,u in zip(T,d)],w,e); B=fit(T,w,e); return A,A['L']-B['L'],len(Q)
P=collections.defaultdict(list)
for r in rows('positions-four.csv'): P[r['star']].append((float(r['years_from_2017.5']),math.radians(float(r['scan_angle_deg'])),float(r['place_mas']),float(r['error_mas']),float(r['parallax_factor']),float(r['color_factor']),float(r['g_mag'])))
four=[r for r in S if r['neighbor']=='0' and r['w']=='two, shown twice']
print('\nis the place pulled the way the pictures say? 1 = exactly; the rule asked for 0.6 to 1.6, more than 5 errors, and better than nothing by 25')
for r in sorted(four,key=lambda r:(r['kind'],r['star'])):
    A,dL,n=star(P[r['star']],*(float(r[k]) for k in('distance_mas','direction_deg','share')))
    print('  %-20s table %s +- %s | again %.2f +- %.2f from %d passages, better by %.0f'%(r['star'],r['pull'],r['pull_error'],A['A'],A['e'],n,-dL))

# ---- 3. the second measurement
N=rows('second-measurement.csv'); T={r['gaia_dr4']:r for r in S}
print('\nsecond measurement: %d stars, "two" at %d of our %d, at %d of the other %d'%(len(N),sum(r['word']=='two' and r['one_of_the_four']=='yes' for r in N),sum(r['one_of_the_four']=='yes' for r in N),sum(r['word']=='two' and r['one_of_the_four']=='no' for r in N),sum(r['one_of_the_four']=='no' for r in N)))
for r in N:
    if r['word']!='two': continue
    o=T[r['gaia_dr4']]; print('  %-20s distance %s, %s | direction %s, %s | share %s, %s'%(r['star'],o['distance_mas'],r['distance_mas'],o['direction_deg'],r['direction_deg'],o['share'],r['share']))

# ---- 4. too bright by
print('\nlooks too bright by (magnitudes), and so seems nearer by (in 100):',', '.join('%s %.2f, %.1f'%(r['star'],2.5*math.log10(1+float(r['share'])),100-100/math.sqrt(1+float(r['share']))) for r in four))

# ---- 5. what chance leaves open (95 in 100, exact binomial range)
def tail(k,n,p): return sum(math.exp(math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+i*math.log(p)+(n-i)*math.log1p(-p)) for i in range(k+1))
def cross(f):
    a,b=1e-9,.5
    for _ in range(80): c=(a+b)/2; a,b=(c,b) if f(c) else (a,c)
    return a
def span(k,n): return n*(cross(lambda p:1-tail(k-1,n,p)<.025) if k else 0),n*cross(lambda p:tail(k,n,p)>.025)
print('\nrange that chance leaves:'); K=collections.Counter(r['kind'] for r in four)
for name,k,n in(('by the rule, both kinds',len(four),2082),('Cepheids',K['Cepheid'],1014),('RR Lyrae stars, without the fourth star',K['RR Lyrae']-1,1067)): print('  %d of %d %s: %.1f to %.1f'%((k,n,name)+span(k,n)))

# ---- 6. and 7. Gaia's own list
G=collections.defaultdict(dict)
for r in rows('gaia-list-entries.csv'): G[r['star']][r['what']]={k:num(v) for k,v in r.items() if k not in('star','what','gaia_dr4')}
print('\nsecond entries in Gaia\'s list:')
for s in('RW Camelopardalis','EF Tauri'):
    a,b=G[s]['the star'],G[s]['second entry']; x=(b['ra_deg']-a['ra_deg'])*math.cos(math.radians(a['dec_deg']))*3.6e6; y=(b['dec_deg']-a['dec_deg'])*3.6e6
    print('  %-18s %.1f mas toward %.1f degrees, %.0f in 100 of the light, from %d brightnesses'%(s,math.hypot(x,y),math.degrees(math.atan2(x,y))%360,100*10**(-.4*(b['g_mag']-a['g_mag'])),b['g_measurements']))
a,b=G['ASAS J171844-4041.4']['the star'],G['ASAS J171844-4041.4']['neighbor']; print('\nASAS J171844-4041.4: absolute magnitude without and with 0.53 magnitudes of dust; an RR Lyrae star has 0.63')
for w,p in(('its own parallax',a['parallax_mas']),("the neighbor's parallax",b['parallax_mas'])):
    M=a['g_mag']+5*math.log10(p/100); print('  %-24s %.2f, %.2f: %.0f to %.0f times too faint, %.0f light-years'%(w,M,M-.53,10**(.4*(M-.53-.63)),10**(.4*(M-.63)),3261.6/p))

# ---- the exam with made-up second lights
E=rows('exam.csv'); hit=[r for r in E if r['planted_share']]
print('\nexam: %d stars with a made-up second light, "shown twice" at %d; %d without one, "shown twice" at %d'%(len(hit),sum(r['result']=='two, shown twice' for r in hit),len(E)-len(hit),sum(r['result']=='two, shown twice' for r in E if not r['planted_share'])))
