"""total.py: adds up the opened galaxies (out/GALAXY.json) exactly as the plan says. Written before any of the 17 was opened, tried on the two practice galaxies.
   python total.py                 the 17 galaxies
   python total.py practice        the two practice galaxies"""
import sys,json,os,numpy as np
G='ngc628 ngc1087 ngc1300 ngc1365 ngc1385 ngc1433 ngc1512 ngc1566 ngc1672 ngc2835 ngc3351 ngc3627 ngc4254 ngc4303 ngc4321 ngc4535 ngc5068'.split()
if sys.argv[1:]==['practice']: G=['ic5332','ngc7496']
have=[g for g in G if os.path.exists(f'out/{g}.json')]; O={g:json.load(open(f'out/{g}.json')) for g in have}; T={g:json.load(open(f'out/test-{g}.json')) for g in have}
print(len(have),'galaxies opened;',sum(T[g]['passed'] for g in have),'passed the planted test (12 are needed for part B)')
print('galaxy    Mpc   squares  outside center  cut by floor  blinded  billion suns  found   95 in 100 below (100 K, 150 K)  places above  left')
for g in have:
    d=O[g]; q=d['400']; a=q['at_most']; print('%-8s %5.2f  %6d  %6d  %6d  %6d  %8.1f  %5.2f%s  %5.1f %5.1f  %4d  %3d'%(g,d['distance'],q['squares'],q['outside_center'],q['cut_by_floor'],q['blinded_by_hydrogen'],q['suns']/1e9,T[g]['share'],' ' if T[g]['passed'] else '-',100*a['100']['mean21'][4],100*a['150']['mean21'][4],len(d['places']),d['left']))
for side in('400','200'):
    n=np.array([O[g][side]['squares'] for g in have]); m=np.array([O[g][side]['suns'] for g in have])
    print(f'\nPART A, squares of {side} pc: {n.sum()}, {m.sum()/1e9:.0f} billion suns; cut by the floor {sum(O[g][side]["cut_by_floor"] for g in have)}')
    for t in('100','150','200','300'):
        f=np.array([O[g][side]['at_most'][t]['mean21'][:3] for g in have]); w=(f*n[:,None]).sum(0)/n.sum(); print(f'  {t} K: at most 10 / 25 / 50 in 100 of the starlight can be caught in %.1f / %.1f / %.1f in 100 of the squares (%d / %d / %d of %d)'%(*(100*w),*np.round(w*n.sum()),n.sum()))
    for i,t in((0,'150'),(1,'100')):
        a=np.concatenate([O[g][side]['at_most_list'][i] for g in have]); print(f'  {t} K, all squares together: middle %.3f, 95 in 100 below %.3f, highest %.3f, above one half %d'%(np.median(a),np.percentile(a,95),a.max(),(a>.5).sum()))
P=[g for g in have if T[g]['passed']]; print('\nPART B, galaxies that passed:',len(P))
for side in('400','200'): print(f'  squares of {side} pc outside the centers {sum(O[g][side]["outside_center"] for g in P)}, above +0.20: {sum(O[g][side]["above"] for g in P)}, below -0.20: {sum(O[g][side]["below"] for g in P)}, blinded by hydrogen {sum(O[g][side]["blinded_by_hydrogen"] for g in P)}')
v=[w['veto'] for g in P for w in O[g]['places']]; print('  places above the mark',len(v),'| thrown out: center',sum(bool(x&1) for x in v),', gas lit by young stars',sum(bool(x&2) for x in v),', starlight not missing',sum(bool(x&4) for x in v),'(several reasons possible) | left',sum(x==0 for x in v))
N=sum(O[g]['400']['outside_center']*T[g]['share'] for g in P); M=sum(O[g]['400']['suns_outside_center']*T[g]['share'] for g in P); n=sum(O[g]['400']['outside_center'] for g in P); m=sum(O[g]['400']['suns_outside_center'] for g in P)
if N: print('  neighborhoods %d x share found = %.0f (%.2f); %.0f billion suns x share found = %.0f; if none is left: fewer than 1 in %.0f, 95 percent sure'%(n,N,N/n,m/1e9,M/1e9,N/3))
