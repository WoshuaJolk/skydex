# all bright Gaia DR4 astrometric orbits above 300 days against ground-based periods
import glob,json; from truth import *
seen={}; 
for p in sorted(glob.glob('all_*.csv')):
    for r in csv.DictReader(open(p)):
        i=r['source_id']; k={'Orbital':0,'AstroSpectroSB1':1,'AstroSpectroSB2':1,'OrbitalAlternative':2,'OrbitalPoorlyConstrained':3}[r['solution_type']]
        if i not in seen or k<seen[i][0]: seen[i]=(k,r)
for r in csv.DictReader(open('nea.csv')): T.append((float(r['ra']),float(r['dec']),float(r['pl_orbper']),f(r['pl_orbpererr1']),np.nan,f(r['pl_orbeccen']),'planet '+r['pl_name'],'NASA',np.nan))
for r in tsv('feng.tsv'):
    try: T.append((float(r['_RAJ2000']),float(r['_DEJ2000']),float(r['Per-d']),f(r['e_Per-d']),np.nan,np.nan,'Feng '+r['Companion'],'2022ApJS..262...21F',np.nan))
    except ValueError: pass
A2=np.array([t[:2] for t in T]); D={}
for i,(k,r) in seen.items():
    a,d=float(r['ra']),float(r['dec']); pr,pd=f(r['pmra']),f(r['pmdec'])
    if np.isfinite(pr): a-=17.5*pr/3.6e6/math.cos(math.radians(d)); d-=17.5*pd/3.6e6
    w=np.where(abs(A2[:,1]-d)<.002)[0]
    for j in w:
        s=np.hypot((A2[j,0]-a)*math.cos(math.radians(d)),A2[j,1]-d)*3600
        if s<6: D.setdefault(i,[]).append((T[j],s))
# one answer per star: ground orbits that could be the same companion (a third to six times the Gaia period); better grade first, spectra before visual; drop visual orbits of grade 4 and 5
C=[]
for i,L in D.items():
    g=float(seen[i][1]['period']); c=[t for t,s in L if 1/3<t[2]/g<6 and not(t[6][0]=='O' and not t[4]<=3) and not(np.isfinite(t[3]) and t[3]/t[2]>.1)]
    if not c: continue
    c.sort(key=lambda t:abs(math.log(t[2]/g))); C.append(dict(id=i,gaia=g,err=f(seen[i][1]['period_error']),type=seen[i][1]['solution_type'],true=c[0][2],terr=c[0][3],src=c[0][6],n=len(c),G=f(seen[i][1]['phot_g_mean_mag']),sig=f(seen[i][1]['significance']),e=f(seen[i][1]['eccentricity'])))
json.dump(C,open('big.json','w'))
if __name__=='__main__':
    print('Gaia orbits',len(seen),'| stars with any ground orbit',len(D),'| comparable',len(C)); r=np.array([c['true']/c['gaia'] for c in C]); g=np.array([c['gaia'] for c in C])
    for lo,hi in((300,800),(800,1300),(1300,1500),(1500,1700),(1700,1900),(1900,2200),(1500,2200),(2200,3000),(3000,99999)):
        k=(g>=lo)&(g<hi); q=r[k]
        if len(q): print('%d-%d d: %d stars | within 5%%: %d, within 25%%: %d (%.0f%%) | true longer than 1.25x: %d, shorter than 0.75x: %d | median ratio %.2f'%(lo,hi,len(q),(abs(q-1)<.05).sum(),(abs(q-1)<.25).sum(),100*(abs(q-1)<.25).mean(),(q>1.25).sum(),(q<.75).sum(),np.median(q)))
    for c in sorted([c for c in C if 1500<=c['gaia']<2200],key=lambda c:c['true']/c['gaia']): print('%s Gaia %.0f+-%.0f true %.0f ratio %.2f %s G%.1f e%.2f %s'%(c['id'],c['gaia'],c['err'],c['true'],c['true']/c['gaia'],c['src'],c['G'],c['e'],c['type']),'inOrbits' if c['id'] in O else '',J.get(c['id'],{}).get('rejected_within_25pct',''))
