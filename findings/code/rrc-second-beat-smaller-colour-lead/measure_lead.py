"""Measures the colour lead of both beats of a star from its Gaia DR4 light curve, for the 40 stars of example_visits.csv, and compares
with the tables. The same functions were run on every star of the tables. Run: uv run --with numpy,pandas python measure_lead.py

Each star: G, BP and RP on the same visits, a constant plus sines at f1, f2, 2 f1, 2 f2 and f1 + f2; both frequencies fitted in G, then the same in BP and RP.
Ordinary stars get the same eleven terms, with the highest noise peak near the main beat as second frequency."""
import numpy as np, pandas as pd
T=2005.; TP=2*np.pi
def design(t,f1,f2):
    c=[np.ones_like(t)]
    for f in (f1,f2,2*f1,2*f2,f1+f2): c+=[np.cos(TP*f*t),np.sin(TP*f*t)]
    return np.column_stack(c)
def solve(A,y,w):
    N=(A*w[:,None]).T@A; c=np.linalg.solve(N,(A*w[:,None]).T@y); r=y-A@c; return c,r,(w*r*r).sum(),N
def refine(t,y,w,f1,f2):
    """Gauss-Newton on both frequencies together with the eleven other numbers"""
    c,r,q,_=solve(design(t,f1,f2),y,w)
    for _ in range(12):
        d1=np.zeros_like(t); d2=np.zeros_like(t)
        for k,(f,n1,n2) in enumerate(((f1,1,0),(f2,0,1),(2*f1,2,0),(2*f2,0,2),(f1+f2,1,1))):
            g=TP*t*(-c[1+2*k]*np.sin(TP*f*t)+c[2+2*k]*np.cos(TP*f*t)); d1+=n1*g; d2+=n2*g
        s,_,_,_=solve(np.column_stack([design(t,f1,f2),d1,d2]),y,w); step=np.clip(s[-2:],-.2/T,.2/T); ok=False
        for h in (1,.5,.25,.1):
            c2,r2,q2,_=solve(design(t,f1+h*step[0],f2+h*step[1]),y,w)
            if q2<q*(1-1e-9): f1,f2=f1+h*step[0],f2+h*step[1]; ok=q2<q*(1-1e-7); c,r,q=c2,r2,q2; break
        if not ok: break
    return f1,f2
def star(t,g,bp,rp,eg,eb,er,f1,f2,half=None):
    """t days, magnitudes and their errors, all on the same visits"""
    t=t-np.mean(t); Y=dict(g=g-np.median(g),b=bp-np.median(bp),r=rp-np.median(rp)); S=dict(g=np.hypot(eg,.003),b=np.hypot(eb,.005),r=np.hypot(er,.005)); keep=np.ones(len(t),bool)
    for rnd in range(4):
        f1,f2=refine(t[keep],Y['g'][keep],1/S['g'][keep]**2,f1,f2); A=design(t,f1,f2); new=np.ones(len(t),bool)
        for b in 'gbr':
            c,r,q,N=solve(A[keep],Y[b][keep],1/S[b][keep]**2); r=Y[b]-A@c; new&=np.abs(r)<5*1.4826*np.median(np.abs(r[keep]))
        if (new==keep).all() or new.sum()<30: break
        keep=new
    o=dict(n=int(keep.sum()),f1=f1,f2=f2); z={}; A=A[keep]
    for b in 'gbr':
        w=1/S[b][keep]**2; c,r,q,N=solve(A,Y[b][keep],w); C=np.linalg.inv(N)*q/(len(r)-13 if b=='g' else len(r)-11)
        for k,l in enumerate(('1','2','11','22','12')): i=1+2*k; z[b+l]=c[i]-1j*c[i+1]; o['s'+b+l]=np.sqrt((C[i,i]+C[i+1,i+1])/2)
    for l in ('1','2'):
        x=z['b'+l]/z['r'+l]; o['A'+l]=abs(z['g'+l]); o['ratio'+l]=abs(x); o['lead'+l]=np.degrees(np.angle(x)); o['err'+l]=np.degrees(np.hypot(o['sb'+l]/abs(z['b'+l]),o['sr'+l]/abs(z['r'+l]))); o['R21_'+l]=abs(z['g'+l+l])/abs(z['g'+l]); o['eR21_'+l]=o['sg'+l+l]/abs(z['g'+l])
    return {k:v for k,v in o.items() if not k.startswith('s')}
if __name__=='__main__':
    L=pd.read_csv('example_visits.csv'); S=pd.read_csv('example_start.csv'); K=pd.concat([pd.read_csv(f) for f in('two_beat_stars.csv','ordinary_stars_1.csv','ordinary_stars_2.csv')]).set_index('gaia_dr4_source_id'); worst=0
    print('star                 kind           visits   lead   +-    table')
    for r in S.itertuples():
        x=L[L.star==r.star]; o=star(*(x[c].to_numpy() for c in('day','G','BP','RP','G_err','BP_err','RP_err')),r.f1,r.f2); k=K.loc[r.gaia_dr4_source_id]; worst=max(worst,abs(o['lead1']-k.lead_deg)); print(f"{r.gaia_dr4_source_id:<20d} {r.kind:12s} {o['n']:6d} {o['lead1']:+8.2f} {o['err1']:5.2f} {k.lead_deg:+7.2f}")
    print(f'largest difference from the table: {worst:.2f} degrees')
