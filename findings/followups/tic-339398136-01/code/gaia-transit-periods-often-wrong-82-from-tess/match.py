# Gaia DR4 transit periods against the periods of known planets and TESS candidates
import csv,math,numpy as np
G=[r for r in csv.DictReader(open('vpt.csv'))]; f=lambda x:float(x) if x else np.nan
K=[(float(r['ra']),float(r['dec']),f(r['pl_orbper']),r['pl_name'],'planet',f(r['pl_tranmid'])) for r in csv.DictReader(open('nea.csv')) if r['pl_orbper']]
def dg(s,h): a=[float(x) for x in s.split(':')]; q=abs(a[0])+a[1]/60+a[2]/3600; return (-q if s.strip().startswith('-') else q)*(15 if h else 1)
K+=[(dg(r['RA'],1),dg(r['Dec'],0),f(r['Period (days)']),'TOI-'+r['TOI'],r['TFOPWG Disposition'] or 'PC',f(r['Epoch (BJD)'])) for r in csv.DictReader(open('toi.csv')) if f(r['Period (days)'])>0]
ka=np.array([k[:2] for k in K]); O=[]
for g in G:
    a,d=float(g['ra']),float(g['dec']); s=np.hypot((ka[:,0]-a)*np.cos(np.radians(d)),ka[:,1]-d)*3600; i=np.where(s<6)[0]
    if not len(i): continue
    p=float(g['transit_period']); best=min(i,key=lambda j:(K[j][4] not in('planet','CP','KP'),abs(math.log(p/K[j][2])))); L=[K[j] for j in i]
    # closest simple ratio to any known signal of the star
    r=min((abs(p/k[2]/(m/n)-1),m,n,k) for k in L for m in(1,2,3,4,5,6) for n in(1,2,3,4,5,6) if math.gcd(m,n)==1); e=min(abs(p/k[2]-1) for k in L); O.append((g['source_id'],p,e,r[0],r[1],r[2],r[3][3],r[3][4],r[3][2],float(g['phot_g_mean_mag']),float(g['transit_depth']),int(g['num_in_transit']),any(k[4] in('planet','CP','KP') for k in L)))
if __name__=='__main__':
    print('Gaia transits',len(G),'with a known signal',len(O),'confirmed planet',sum(o[-1] for o in O))
    for nm,S in(('all',O),('confirmed planets',[o for o in O if o[-1]]),('candidates only',[o for o in O if not o[-1]])):
        ok=[o for o in S if o[2]<2e-3]; al=[o for o in S if o[2]>=2e-3 and o[3]<2e-3]; no=[o for o in S if o[2]>=2e-3 and o[3]>=2e-3]; print(nm,len(S),'right',len(ok),'simple ratio',len(al),'wrong',len(no)); 
        if nm!='all': print('   ratios',[(o[6],round(o[1],4),f'{o[4]}/{o[5]}') for o in al][:12]); print('   wrong',[(o[6],o[7],round(o[1],4),round(o[8],4),o[11]) for o in no][:40])
