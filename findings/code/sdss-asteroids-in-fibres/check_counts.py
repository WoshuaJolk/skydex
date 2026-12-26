"""check_counts.py : recounts the numbers on the page from the tables. Plain Python: python3 check_counts.py"""
import csv,os
from math import comb
H=os.path.dirname(os.path.abspath(__file__)); T=lambda f: list(csv.DictReader(open(os.path.join(H,f)))); num=lambda x: float(x) if x not in ('','nan') else float('nan')
P=T('passes.csv'); C=T('controls.csv'); D=[r for r in P if r['detected']=='yes']; yes=lambda q: sum(r['detected']=='yes' for r in q)
print('spectra with a detected asteroid',len(D),'; different asteroids',len({r['asteroid'] for r in D}),'; different spectra',len({r['spectrum'] for r in D}),'; on sky fibres',sum(r['fibre']=='sky' for r in D)); chance=[0,0]
for s in ('BOSS/eBOSS','SDSS-I/II'):
    p=[r for r in P if r['survey']==s]; k=[r for r in p if r['sample']=='core']; print(s,': predicted passes detected',yes(p),'of',len(p),'; brighter and closer ones (core)',yes(k),'of',len(k))
    for i,c in enumerate(('shifted sky','no asteroid','standard star')):
        q=[r for r in C if r['survey']==s and r['control']==c]; print('    control,',c,yes(q),'of',len(q),'= %.1f%%'%(100*yes(q)/len(q))); 
        if i<2: chance[i]+=yes(q)/len(q)*len(p)
print('expected by chance: %.1f from shifted sky, %.1f from exposures without an asteroid'%tuple(chance))
print('measured after the rule was last changed',sum(r['round']=='second' for r in D),'; before or during',sum(r['round']=='first' for r in D))
print('also found by the independent measurement',sum(r['detected_independent']=='yes' for r in D),'; signal between 4 and 5',sum(num(r['signal'])<5 for r in D),'; above 10',sum(num(r['signal'])>10 for r in D))
t=[r for r in D if r['fibre']=='target' and r['sdss_zwarning']=='0']; big=lambda r,m: num(r['share_blue_'+m])>.3 or num(r['share_red_'+m])>.3
print('real targets',sum(r['fibre']=='target' for r in D),'; without a warning',len(t),'; asteroid gives over 30% of the light in one arm: method a',sum(big(r,'a') for r in t),', method b',sum(big(r,'b') for r in t),'; same method a without an asteroid',sum(big(r,'a') for r in T('share_control.csv')),'of',len(T('share_control.csv')))
O=T('other_spectra.csv'); a=[r for r in O if r['asteroid_share_over_30']=='yes']; b=[r for r in O if r['asteroid_share_over_30']=='no']; g=lambda q: sum(r['agrees_with_any']=='yes' for r in q); print('another confident spectrum agrees: strong asteroid light',g(a),'of',len(a),'; weaker',g(b),'of',len(b))
w,n,m=len(a)-g(a),len(a),len(b); W=w+m-g(b); print('chance of so uneven a split (Fisher, one-sided) %.4f'%(sum(comb(n,i)*comb(m,W-i) for i in range(w,min(n,W)+1))/comb(n+m,W)))
for r in O:
    if r['agrees_with_any']=='no': print('   disagrees:',r['spectrum'],r['asteroid'],'SDSS',r['sdss_class'],r['sdss_z'],'other SDSS',r['other_sdss_z'],'DESI',r['desi_class'],r['desi_z'])
F=T('fit_test.csv'); ok=lambda r: abs(num(r['published_z'])-num(r['fitted_z']))<.004; q=[r for r in F if num(r['gain'])>=100 and num(r['gain'])/num(r['runner_up'])>1.8]; print('redshift fit without the asteroid exposure on galaxies with a confident redshift: right',sum(map(ok,F)),'of',len(F),'; gain above 100 and 1.8 times the runner-up:',sum(map(ok,q)),'of',len(q))
B=[r for r in t if big(r,'a') or big(r,'b')]; o={r['spectrum'] for r in O}; K={r['spectrum']:r for r in T('light_left.csv')}; v=lambda q,k: sum(K[r['spectrum']]['published_z']==k for r in q); y=[r for r in B if r['spectrum'] in o]; n=[r for r in B if r['spectrum'] not in o]
print('over 30% by either measure',len(B),'; with another confident spectrum',len(y),'; without',len(n),'; of these the light left without the asteroid exposure supports the published redshift in',v(n,'supported'),', contradicts it in',v(n,'contradicted'),', cannot tell in',v(n,'undecided'),'(those with another spectrum:',v(y,'supported'),v(y,'contradicted'),v(y,'undecided'),')')
H3=T('third_measurement.csv'); z=lambda k,c: '%d of %d'%(sum(r['kind']==k and r[c]=='yes' for r in H3),sum(r['kind']==k for r in H3)); s3={r['spectrum'] for r in H3 if r['kind']=='asteroid predicted' and r['detected_third']=='yes'}
print('third measurement: also finds',sum(r['spectrum'] in s3 for r in D),'of the',len(D),'; predicted passes',z('asteroid predicted','detected_third'),', shifted sky',z('shifted sky','detected_third'),'; predicted exposure the brightest in blue and in red:',z('asteroid predicted','brightest_in_both_bands'),', shifted sky',z('shifted sky','brightest_in_both_bands'))
b3=lambda r: any(num(r[c])>.3 for c in ('share_blue_third','share_red_third')); nw={r['spectrum'] for r in t}; g3=[r['spectrum'] for r in H3 if r['kind']=='asteroid predicted' and b3(r) and r['spectrum'] in nw]; q3=[r for r in O if r['spectrum'] in g3]; n3=[r for r in O if r['spectrum'] not in g3]
print('over 30% asteroid light by the third measurement:',len(g3),'targets without a warning (',len(set(g3)&{r['spectrum'] for r in B}),'of the 55 ), same without an asteroid',sum(b3(r) for r in H3 if r['kind']=='shifted sky'),'of',sum(r['kind']=='shifted sky' for r in H3),'; another confident spectrum agrees for',g(q3),'of',len(q3),', for the weaker ones',g(n3),'of',len(n3))
B2=T('orbit_check.csv'); e=[abs(num(r['miss_second_code'])-num(r['miss_passes_csv'])) for r in B2]; lim={r['spectrum']:1.3 if r['survey']=='BOSS/eBOSS' else 1.8 for r in P}
print('second orbit code:',len(B2),'passes, within 0.1 arcsec of passes.csv',sum(x<.095 for x in e),', within 0.3',sum(x<.295 for x in e),', outside the distance limit',sum(num(r['miss_second_code'])>lim[r['spectrum']]+.004 for r in B2))
