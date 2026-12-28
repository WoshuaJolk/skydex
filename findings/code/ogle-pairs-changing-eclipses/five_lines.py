"""The five lines a star must pass, applied to the results of depth_test.py (results_*.json). usage: uv run --with numpy python five_lines.py [-v]
new = the 69 stars looked at, flag = stars OGLE flags, const = pairs with constant eclipses, fault = constant pairs given a wrong period on purpose"""
import json,sys; import numpy as np
def lines(r):
    o=dict(gain=r['gain'],margin=r['margin'],together=0.,each=(0,0),range=1.,closed=np.nan)
    if len(r.get('dips',[]))==2:
        n=max(len(d['depth']) for d in r['dips']); d=np.full((2,n),np.nan); e=np.full((2,n),np.inf)
        for j,z in enumerate(r['dips']):
            k=np.array(z['nk'])>0; a,b=np.array(z['depth']),np.array(z['err']); m=len(a); g=k&(b<1); d[j,:m][g]=a[g]; e[j,:m][g]=np.hypot(b[g],.07*np.nanmax(np.abs(a[g])) if g.any() else 1)
        ph=np.where(np.arange(n)*2+1996<2000,2,np.where(np.arange(n)*2+1996<2010,3,4)); ok=np.isfinite(d).all(0); cap=lambda x:np.minimum(x**2,25)
        if ok.sum()>=3:
            out=[]
            for a,b in((0,1),(1,0)):
                x,ex,y,ey=d[a,ok],e[a,ok],d[b,ok],e[b,ok]; p=ph[ok]; c=0
                for q in np.unique(p): w=1/ey[p==q]**2; mu=(w*y[p==q]).sum()/w.sum(); c+=cap((y[p==q]-mu)/ey[p==q]).sum()
                s=1.
                for _ in range(6): w=1/(ey**2+(s*ex)**2); s=max((w*x*y).sum()/(w*x*x).sum(),0)
                out.append(c-cap((y-s*x)/np.sqrt(ey**2+(s*ex)**2)).sum())
            o['together']=sum(out); o['each']=tuple(out)
        sc=np.nanmax(np.where(np.isfinite(d)&(d>3*e),d,np.nan),1) if np.isfinite(d).any() else np.ones(2); f=[]
        for i in range(n):
            k=np.isfinite(d[:,i])&np.isfinite(sc)
            if k.any(): w=(sc[k]/e[k,i])**2; f.append((i,(w*d[k,i]/sc[k]).sum()/w.sum(),1/w.sum()))
        if len(f)>=2:
            f=np.array(f); g=[]
            for i in range(len(f)): w=np.exp(-.5*(f[:,0]-f[i,0])**2)/f[:,2]; g.append((w*f[:,1]).sum()/w.sum())
            o['range']=min(g)/max(g)
    gap=r.get('cP',np.nan)
    if gap and gap>0: o['closed']=(gap-r['marginx'])/gap if 'marginx' in r else np.nan
    return o
def ok(r,o): return [r['gain']>=25,r['margin']>=25,o['together']>=25 and min(o['each'])>=0,o['range']<.7,not(o['closed']>=.5)]
if __name__=='__main__':
    for g in('new','flag','const','fault'):
        J=json.load(open(f'results_{g}.json')); P=[]; n=0; g25=0
        for w,r in J.items():
            if r.get('alt') in('1',None,'-'): r['marginx']=r.get('cP',0)      # no other period does better than P itself
            else: r['marginx']=r['margin']
            o=lines(r); q=ok(r,o); n+=1; P.append((w,all(q),q,r,o))
        print(f"{g}: {n} stars, pass lines 1+2: {sum(q[0] and q[1] for _,_,q,_,_ in P)}, line 1: {sum(q[0] for _,_,q,_,_ in P)}, all five: {sum(a for _,a,*_ in P)}")
        for w,a,q,r,o in P:
            if (g=='new' and '-v' in sys.argv) or (g in('const','fault') and a) or (g=='flag' and not a and '-v' in sys.argv): print(f"   {w} P {r['P']:.4f} {'PASS' if a else 'fail'} {''.join('+' if z else '-' for z in q)} gain {r['gain']:.0f} margin {r['margin']:.0f} ({r['alt']}) closed {o['closed']:.2f} together {o['together']:.0f} ({o['each'][0]:.0f},{o['each'][1]:.0f}) range {o['range']:.2f}")
