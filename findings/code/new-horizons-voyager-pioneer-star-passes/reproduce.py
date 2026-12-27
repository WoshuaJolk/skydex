# Prints every number in the entry and writes passes.csv, from the tables in this folder. No internet needed; about 20 seconds.
import os,numpy as np,pandas as pd
import passes
from galaxy import meet
from probes import P,REF
D=passes.D; LY=3.26156; src=passes.src; R=passes.table()
NAME={'2051984436005124480':'TYC 3135-52-1','145421309108301184':'HD 28343','2011565220332867584':'HIP 117795','3153772873178431744':'HD 52456','4155413814250528128':'Delta Scuti','TYC 3148-1740-1 + white dwarf':'HD 186306 + white dwarf'}
DROP={'2019818429550952576':'very tight pair (0.18 arcseconds); the motion of the pair is not known','5250219394751014912':'speed uncertain by 43 km/s'}
def note(k):
    if '(' in k or '+' in k: return 'shared motion of the system'
    if k in src.index and src.ruwe[k]>1.4: return f'may have an unseen companion (Gaia fit quality {src.ruwe[k]:.1f})'
    return ''
T=R[(R.d<1.15)&(R.t<1500)&~R.star.isin(DROP)].copy(); T['note']=T.star.map(note); T['light_years']=T.d*LY
T['star']=T.star.map(lambda k:NAME.get(k,'Gaia DR4 '+k if k[0].isdigit() else k)); T['o']=T.probe.map({p:i for i,p in enumerate(['newhorizons','pioneer10','pioneer11','voyager1','voyager2'])}); T=T.sort_values(['o','t'])
T=T.rename(columns=dict(d5='pc_5pct',d='pc',d95='pc_95pct',t5='kyr_5pct',t='kyr',t95='kyr_95pct',v='speed_km_s',plx='parallax_mas',rv='star_radial_speed_km_s'))
T['probe star light_years pc_5pct pc pc_95pct kyr_5pct kyr kyr_95pct speed_km_s parallax_mas star_radial_speed_km_s note'.split()].round(3).to_csv(D+'passes.csv',index=False)
print('1. PASSES within 1.15 parsecs and 1.5 million years:',len(T),'by',T.star.nunique(),'stars or systems')
print('   not counted:',DROP); print('   dropped as false Gaia distances:',passes.dropped)
for p in ['newhorizons','pioneer10','pioneer11','voyager1','voyager2']:
    q=T[(T.probe==p)&(T.kyr<1000)]; b=q.sort_values('pc').head(3); print(f'   {p}: {(q.pc<1).sum()} within 1 parsec in a million years; closest:',', '.join(f'{r.star} {r.light_years:.2f} ly ({r.pc_5pct*LY:.2f}-{r.pc_95pct*LY:.2f}) in {r.kyr:.0f},000 yr' for r in b.itertuples()))
print('   New Horizons:'); [print(f'     {r.star:34s} {r.light_years:.2f} ly ({r.pc_5pct*LY:.2f}-{r.pc_95pct*LY:.2f}), {r.pc:.3f} pc, in {r.kyr:.1f} thousand years {r.note}') for r in T[T.probe=='newhorizons'].itertuples()]
print('   others named in the entry:'); [print(f'     {r.probe:10s} {r.star:26s} {r.light_years:.2f} ly ({r.pc_5pct*LY:.2f}-{r.pc_95pct*LY:.2f}), {r.pc:.3f} pc, in {r.kyr:.1f} thousand years, star speed {r.star_radial_speed_km_s:.0f} km/s') for r in T.itertuples() if (r.probe,r.star) in {('pioneer10','HIP 117795'),('pioneer11','Delta Scuti'),('pioneer11','TOI-1452 (pair)'),('voyager1','TYC 3135-52-1'),('voyager1','Kruger 60 (pair)'),('voyager2','Ross 248'),('voyager2','Ross 128')}]

print('\n2. CHECK: the 2019 paper\'s own Gaia DR2 numbers, through this code (parsecs, thousand years)')
d=pd.read_csv(D+'stars-2019.csv').set_index('source_id'); w=[]
for p,i,dd,tt,rv in [('voyager1',2091429484365218432,.392,3405,None),('voyager1',145421309108301184,.400,487.5,None),('voyager1',1129149723913123456,.575,44.0,-111.65),('voyager2',1926461164913660160,.529,42.0,-77.8),('voyager2',4370380741264455296,.558,2246,None),('voyager2',6767920580693895808,.708,1965,-29.0),('pioneer10',2011565220332867584,.231,90.0,None),('pioneer10',3153772873178431744,.434,1250,None),('pioneer11',4490721567368465408,.245,928,None),('pioneer11',4544730574956793856,.439,2568,None),('pioneer11',4155413814250528128,.782,1163,None),('pioneer11',1129149723913123456,.586,46.5,-111.65)]:
    r=d.loc[i]; o=meet(r.ra,r.dec,r.parallax,r.pmra,r.pmdec,r.radial_velocity if rv is None else rv,P[p][0]); w.append((tt,abs(o[0][0]-dd))); print(f'   {p:10s} {i}: paper {dd:.3f} at {tt:.0f}; here {o[0][0]:.3f} at {o[1][0]:.0f}')
w=np.array(w); print(f'   largest difference: {w[w[:,0]<1300,1].max():.3f} for passes before 1.3 million years, {w[w[:,0]>1300,1].max():.3f} for later ones')
print('   spacecraft speeds, km/s, here and in the paper:',{p:(round(float(np.linalg.norm(P[p][0])),4),REF[p][2]) for p in REF},'New Horizons',round(float(np.linalg.norm(P['newhorizons'][0])),4))

print('\n3. CHECK: second model of the Galaxy'); x=[]
for k,s in passes.S.items():
    a=[np.atleast_1d(np.asarray(v,float)).mean() for v in s]
    for p in P:
        if ((R.star==k)&(R.probe==p)&(R.d<1.15)&(R.t<1500)).any() and k not in DROP: x.append(abs(meet(*a,w=P[p][0])[0][0]-meet(*a,w=P[p][0],m='B')[0][0]))
print(f'   largest change in any of the {len(x)} passes: {max(x):.4f} parsecs')

print('\n4. SYSTEMS THAT CHANGED'); f=lambda *a:' '.join(f'{float(v[0]):.3f}' for v in meet(*a)[:2])
c=passes.R4['TYC 992-192-1']; print('   TYC 992-192-1 and Pioneer 11, moving as a system, for each possible speed (parsecs, thousand years):',{v:f(c[0],c[1],c[2],c[3],c[4],v,P['pioneer11'][0]) for v in(-21,-23,-25,-27,-29)})
r=d.loc[2051984436005124480]; print('   TYC 3135-52-1 and Voyager 1, old Gaia DR2 motion with its new speed:',f(r.ra,r.dec,r.parallax,r.pmra,r.pmdec,-24.49,P['voyager1'][0]),'(2019 paper: 0.296 at 303)')
K=passes.R4['Kruger 60']; print('   Kruger 60 and Voyager 1, star A alone:',f(*K['A'],P['voyager1'][0]),'; pair:',f(*K['pair'],P['voyager1'][0]))
print('   HD 190412 and New Horizons, three ways to measure the motion:',{n:f(301.1931,1.1565,30.9,a,b,v,P['newhorizons'][0]) for n,(a,b,v) in passes.R4['HD 190412'].items()})
print('\n5. A LAST THRUST of 30 m/s by New Horizons would move a pass by at most',{t:round(.03*t*1.02271e-3*LY,3) for t in(47,472,1000)},'light-years (key: thousand years)')
