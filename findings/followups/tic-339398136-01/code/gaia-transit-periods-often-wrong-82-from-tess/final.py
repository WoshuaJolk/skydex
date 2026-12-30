# final table: TESS periods that pass, with Gaia check; class A = Gaia's faint points fall into the predicted transits (chance below 1%)
import json,csv,numpy as np
from judge import run
P=json.load(open('prior.json')); K=json.load(open('known.json')); from match import O
TR={x[0]:x for x in O}; T={r['g']['source_id']:r['g'] for r in json.load(open('tic.json'))}
a=[x for x in run('z.json','tic.json') if x['good']]; k=[x for x in run('zK.json','ticK.json') if x['good']]
def cls(x): return 'A' if x['p'] is not None and x['ng']>=1 and x['p']<.01 else 'B' if x['p'] is None or x['ng']==0 else 'C'
right=lambda x:abs(x['P']/TR[x['id']][8]-1)<2e-3
for c in 'ABC': s=[x for x in k if cls(x)==c]; print('control class',c,len(s),'right',sum(map(right,s)),[(TR[x['id']][6],round(x['P'],4),TR[x['id']][8]) for x in s if not right(x)])
W=csv.writer(open('periods.csv','w'),lineterminator='\n'); W.writerow('tic,gaia_dr4,ra,dec,G,period_tess_d,mid_transit_bjd,duration_h,depth_ppm,transits,sectors,period_gaia_d,gaia_points_in_transit_listed,same_as_gaia,class,gaia_points_in_predicted_transits,gaia_depth_there_ppm,chance,already_listed'.split(','))
n={}
for x in sorted(a,key=lambda x:(cls(x),x['G'])):
    c=cls(x); q=P[x['id']]; al='; '.join([z for z in(q['paper'],'CTOI' if q['ctoi'] and not q['paper'].startswith('CTOI') else '','VSX '+K[x['id']]['vsx'] if K[x['id']]['vsx'] else '','Skydex' if K[x['id']]['sky'] else '') if z]); g=T[x['id']]
    n.setdefault((c,x['same']),[]).append(not al); W.writerow([x['tic'],x['id'],'%.6f'%float(g['ra']),'%.6f'%float(g['dec']),'%.2f'%x['G'],'%.5f'%x['P'],'%.4f'%x['T0'],'%.1f'%x['dur'],round(x['depth']),x['n'],x['sectors'],'%.5f'%x['Pg'],x['npt'],int(x['same']),c,x['ng'],None if x['ag'] is None else round(x['ag']),x['p'],al])
print('passing',len(a)); [print('class',c,'same as Gaia' if s else 'different',len(v),'not listed anywhere we looked',sum(v)) for (c,s),v in sorted(n.items())]
A=[x for x in a if cls(x)=='A']; print('class A',len(A),'of which Gaia period right',sum(x['same'] for x in A)); 
for lo,hi in((0,10),(10,13),(13,99)): s=[x for x in A if lo<=x['npt']<hi]; print('  listed points in transit %d-%d: %d stars, Gaia period right %d'%(lo,hi-1,len(s),sum(x['same'] for x in s)))
e=[x for x in a if x['tic']=='339398136'][0]; print('entry star',{q:e[q] for q in('P','T0','depth','z','n','oe','ng','ag','p')},'class',cls(e))
