"""Redo the ultraviolet test with control giants as metal-rich as HD 37044."""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('uv.py').read())
R=load('rich_nuv.csv');flag={r['source_id']:r['flags_gspspec'] for r in csv.DictReader(open('rich.csv'))}
R=sel(R,(np.abs(R['M']-.55)<.6)&(R['ebv']<.08)&(R['N']>14.5)&(R['e']<.06)&(np.array(R['id'])!='2909176963869265536'))
print('n',len(R['N']))
m=lambda q:q['mh']-.1;c=lambda q:q['c']-c0
F={'colour,mh,M,ebv':[c,lambda q:c(q)**2,m,lambda q:q['M']-.55,lambda q:q['ebv']-.03],
   'colour,mh,logg,ebv':[c,lambda q:c(q)**2,m,lambda q:q['lg']-2.46,lambda q:q['ebv']-.03],
   'Teff,mh,logg,ebv':[lambda q:q['T']/1000-4.875,m,lambda q:q['lg']-2.46,lambda q:q['ebv']-.03],
   'colour,Teff,mh,logg,ebv':[c,lambda q:q['T']/1000-4.875,m,lambda q:q['lg']-2.46,lambda q:q['ebv']-.03]}
def run(name,d,cols,out=False):
    X=lambda q:np.array([np.ones_like(q['c'])]+[f(q) for f in cols]).T
    p,r,s,k=robust(X(d),d['N']-d['G']);v=(S['N']-S['G']-X(S)@p)[0]
    print(f"{name}: n {len(r)} diff {v:+.3f} scatter {s:.3f} ({v/s:+.1f} sig) controls as bright {np.mean(r<=v):.3f} | mh coeff {p[3 if 'colour,mh' in name else -3]:.2f} | 16/50/84% {np.percentile(r,[16,50,84]).round(2)}")
    return r,s,v,p
fl=np.array([flag[i] for i in R['id']]);good=np.array([set(f[:7])<= {'0'} for f in fl]);print('clean flags',good.mean())
for n,f in F.items():
    run(n+' all',R,f)
    run(n+' clean',sel(R,good),f)
    k=good&(np.abs(R['c']-c0)<.04)&(np.abs(R['mh']-.1)<.06);run(n+' twins(c,mh)',sel(R,k),f)
k=good&(np.abs(R['c']-c0)<.03)&(np.abs(R['mh']-.1)<.06)&(np.abs(R['M']-.55)<.35)
q=np.array(R['N']-R['G'])[k];t=S['N'][0]-S['G'][0];print('plain twins: n',k.sum(),'N-G percentiles',np.percentile(q,[2.5,16,50,84,97.5]).round(2),'target',t.round(3),'share brighter',np.mean(q<=t).round(3))
# are the ultraviolet-bright ones detected in the far ultraviolet, warmer, different logg?
r,s,v,p=run('colour,mh,M,ebv all',R,F['colour,mh,M,ebv'])
for lo,hi in((-3,-.6),(-.6,-.3),(-.3,-.1),(-.1,.1),(.1,.3),(.3,2)):
    k=(r>=lo)&(r<hi);print(lo,hi,k.sum(),'Teff',np.median(R['T'][k]).round(),'logg',np.median(R['lg'][k]).round(2),'M',np.median(R['M'][k]).round(2),'mh',np.median(R['mh'][k]).round(2),'colour',np.median(R['c'][k]).round(3))
