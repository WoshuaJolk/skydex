"""TYC 4192-1243-1: Gaia DR4 period and geometry checks. See README.md."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares, minimize_scalar
from scipy.linalg import lstsq

D=Path(__file__).resolve().parent
rv=pd.read_csv(D/'velocity.csv')
ast=pd.read_csv(D/'positions.csv')
epochs=rv[rv.sb1]
nss=ast[ast.selection=='NSS']
agis=ast[ast.selection=='AGIS']
cat=pd.read_csv(D/'orbits.csv')
star=cat[cat.source_id==1629472560168891520].iloc[0]
P0=star.period2
multi=pd.read_csv(D/'multi.csv').iloc[0]
OUT=[star.period,multi.eccentricity,multi.t_periastron/star.period]
P=5.3417
rad=np.deg2rad
def angle(i,j,node):
    c=np.cos(rad(i))*np.cos(rad(j))+np.sin(rad(i))*np.sin(rad(j))*np.cos(rad(node))
    return np.rad2deg(np.arccos(c.clip(-1,1)))
def sig(t,period,e,phase):
    M=2*np.pi*(t/period-phase)
    E=M+e*np.sin(M)
    for _ in range(8):
        E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),1-e*np.cos(E)
def rvcols(t,orb):
    x,y,r=sig(t,*orb)
    return np.column_stack([x/r+orb[1],y/r])
def solve(X,y,s):
    beta=lstsq(X/s[:,None],y/s,lapack_driver='gelsy')[0]
    return y-X@beta,beta
def rms(r):return float(np.mean(r*r)**.5)
def velocity_data(tab):
    return tab.t.values,tab.radial_velocity.values,tab.radial_velocity_error.values
def rvfit(tab,period,free_outer=False,emax=.85):
    t,v,s=velocity_data(tab)
    def calc(z):
        inner=z[:3]
        outer=z[3:] if free_outer else OUT
        return solve(np.column_stack([np.ones_like(t),rvcols(t,inner),rvcols(t,outer)]),v,s)
    h=.00345
    lo=[period-h,0,-3];hi=[period+h,emax,3]
    if free_outer:lo+=[105.,0,-2];hi+=[111.,.65,2]
    seed=[np.r_[period,e,ph,OUT if free_outer else []] for e in [.08,.55] for ph in np.arange(8)/8]
    fits=[least_squares(lambda z:calc(z)[0]/s,x,bounds=(lo,hi),x_scale='jac',max_nfev=200) for x in seed]
    f=min(fits,key=lambda f:f.cost)
    err,b=calc(f.x)
    return dict(orbit=f.x.tolist(),chi2=float(f.fun@f.fun),rms=rms(err),K=float(np.hypot(*b[1:3])),coeff=b.tolist(),dof=len(v)-len(f.x)-len(b))
def scan(tab):
    t,v,s=velocity_data(tab)
    x=np.column_stack([np.ones_like(t),rvcols(t,OUT)])
    y=v/s
    q=np.linalg.qr(x/s[:,None])[0]
    y=y-q@(q.T@y)
    f=np.linspace(.02,1.,20001)
    cost=[]
    for fr in np.array_split(f,40):
        phase=2*np.pi*fr[:,None]*t
        A=np.stack([np.sin(phase),np.cos(phase)],axis=-1)/s[None,:,None]
        A-=q@(q.T@A)
        b=A.transpose(0,2,1)@y
        beta=np.linalg.solve(A.transpose(0,2,1)@A,b[:,:,None])
        cost.extend(np.sum((y-(A@beta)[:,:,0])**2,axis=1))
    cost=np.array(cost)
    def fine(j):
        def score(freq):
            A=np.column_stack([x,np.sin(2*np.pi*t*freq),np.cos(2*np.pi*t*freq)])
            e,_=solve(A,v,s)
            return np.sum((e/s)**2)
        z=minimize_scalar(score,bounds=[f[j]-.00005,f[j]+.00005],method='bounded',options={'xatol':1.e-11})
        return [1/z.x,z.fun]
    good=np.abs(f-f[cost.argmin()])>1/np.ptp(t)
    return [fine(cost.argmin()),fine(np.where(good,cost,np.inf).argmin())]
def sky_data(tab):
    t=tab.t.values
    s,c=np.sin(tab.theta.values),np.cos(tab.theta.values)
    x=np.column_stack([s,c,tab.plxf.values,s*t/365.25,c*t/365.25])
    return t,s,c,x
def sky_design(tab,z):
    t,s,c,x5=sky_data(tab)
    vec=[x5]
    for o in (z[:3],z[3:]):
        a,b,_=sig(t,*o)
        vec.extend([a*c,a*s,b*c,b*s])
    return np.column_stack(vec)
def orientation(A,B,F,G):
    # First and second singular values are a and a*abs(cos(i)).
    u,v=np.linalg.svd([[A,F],[B,G]],compute_uv=False)
    inc=np.degrees(np.arccos(np.clip((A*G-B*F)/u**2,-1.,1.)))
    node=np.degrees((np.arctan2(B-F,A+G)+np.arctan2(B+F,A-G))/2)%180
    return inc,node
def roots(b):
    i,j=orientation(*b[5:9]),orientation(*b[9:13])
    return [i[0],j[0],*sorted(angle(i[0],j[0],i[1]-j[1]+np.array([0.,180.])))]
def skyfit(tab,period,floor=0):
    t,s,c,x5=sky_data(tab)
    w=tab.w.values
    err=np.hypot(tab.err.values,floor)
    def calc(z):
        vec=[x5]
        for o in (z[:3],z[3:]):
            a,b,_=sig(t,*o)
            vec.extend([a*c,a*s,b*c,b*s])
        return solve(np.column_stack(vec),w,err)
    lo=[period-.006,0.,-2,106.,0.,-2.]
    hi=[period+.006,.8,2.,110.,.7,2.]
    sols=[least_squares(lambda z:calc(z)[0]/err,np.r_[period,.22,ph,OUT],bounds=(lo,hi),x_scale='jac',max_nfev=110) for ph in np.arange(6)/6]
    f=min(sols,key=lambda f:f.cost)
    diff,b=calc(f.x)
    return dict(orbit=f.x.tolist(),coeff=b.tolist(),chi2=float(f.fun@f.fun),rms=rms(diff),geometry=roots(b))
def population():
    x=cat[(cat.semi_major_axis>10*cat.semi_major_axis_error)&(cat.semi_major_axis2>10*cat.semi_major_axis2_error)&(cat.astrometric_jitter<.05)&(abs(np.log10(cat.period/cat.period2))>1)].copy()
    i,j,a,b=[x[k].values for k in ['inclination','inclination2','pos_ascending_node','pos_ascending_node2']]
    left,right=[angle(i,j,a-b+d) for d in [0,180]]
    sub=x.rv_used.values==3
    return dict(raw=len(cat),selected=len(x),both_above90=int((np.minimum(left,right)>90).sum()),both_below90=int((np.maximum(left,right)<90).sum()),
      flag3=int(sub.sum()),one_branch_lt15=int(sum(left[sub]<15)),both_lt15=int(sum(np.maximum(left,right)[sub]<15)),
      either_lt15=int(sum(np.minimum(left,right)[sub]<15)),node_range=[float(min(a.min(),b.min())),float(max(a.max(),b.max()))])
def coupled(tab,vel,sky_factors):
    """Keplerian joint fit. sky_factors scale primary orbits into angular photocenter orbits."""
    ta,s,c,nuis=sky_data(tab)
    tv,v,ev=velocity_data(vel)
    w,ew=tab.w.values,tab.err.values
    # Fit angular geometry directly, with parallax a fitted parameter.
    base=solve(nuis,w,ew)[1]
    X=nuis[:,[0,1,3,4]]
    def calc(z,detail=False):
        plx=z[-1]
        sky=plx*nuis[:,2]
        spec=np.zeros_like(v)
        for n,scale in enumerate(sky_factors):
            p,e,h,om,inc,node,a=z[n*7:(n+1)*7]
            x,y,_=sig(ta,p,e,h)
            q=x*np.cos(om)-y*np.sin(om)
            r=(x*np.sin(om)+y*np.cos(om))*np.cos(inc)
            sky+=a*(q*(c*np.cos(node)+s*np.sin(node))+r*(s*np.cos(node)-c*np.sin(node)))
            x,y,r=sig(tv,p,e,h)
            K=29.7846918*365.25/p*a/(scale*plx)*np.sin(inc)/np.sqrt(1-e*e)
            spec+=K*((x/r+e)*np.cos(om)-y/r*np.sin(om))
        al,coef=solve(X,w-sky,ew)
        dv=v-spec-np.average(v-spec,weights=ev**-2)
        if detail:return al,dv
        return np.r_[al/ew,dv/ev]
    center=P
    low=[center-.006,0,-4,-20,.001,-20,.02,106,0,-4,-20,.001,-20,.2,8]
    high=[center+.006,.8,4,20,np.pi-.001,20,.3,110,.7,4,20,np.pi-.001,20,1,11]
    trials=[]
    for i1 in [15,145]:
        for n1 in [0.,np.pi]:
            for n2 in [0.,np.pi]:
                z=[center,.04,.24,rad(105),rad(i1),rad(105)+n1,.14,*OUT,
                   rad(71),rad(16),rad(178)+n2,.51,base[2]]
                f=least_squares(calc,z,bounds=(low,high),x_scale="jac",max_nfev=400)
                trials.append(f)
    best=min(trials,key=lambda f:f.cost)
    u=best.x
    ia,ib,d=np.degrees([u[4],u[11],u[5]-u[12]])
    al,dv=calc(u,True)
    return dict(periods=[u[0],u[7]],inc=[ia,ib],mutual=angle(ia,ib,d),chi2=2*best.cost,
                position_chi2=np.sum((al/ew)**2),velocity_chi2=np.sum((dv/ev)**2),
                rv_rms=rms(dv),parallax=u[-1],converged=bool(best.success))

def rv_error(tab,fit):
    t,v,s=velocity_data(tab)
    z=fit['orbit']
    X=np.column_stack([np.ones_like(t),rvcols(t,z[:3]),rvcols(t,z[3:] if len(z)==6 else OUT)])
    return v-X@fit['coeff']
def predicted_geometry(tab,fit):
    return sky_design(tab,fit['orbit'])@fit['coeff']
def combined_clock(tab,period):
    # Lock only the short period to the velocity value; fit the sky orbit independently.
    def solve_at(z):
        return solve(sky_design(tab,[period,*z]),tab.w.values,tab.err.values)
    f=min([least_squares(lambda z:solve_at(z)[0]/tab.err.values,[.16,h,*OUT],
        bounds=([0,-2,106,0,-2],[.8,2,110,.7,2]),x_scale='jac') for h in np.arange(6)/6],key=lambda f:f.cost)
    d,b=solve_at(f.x)
    return dict(orbit=[period,*f.x.tolist()],geometry=roots(b),chi2=float(f.fun@f.fun),coeff=b.tolist())
def alias(tab,fit):
    # Project the fitted 5.34-day sky signal alone onto circular trial periods at Gaia scan times.
    t,s,c,x=sky_data(tab)
    z=fit['orbit']
    base=sky_design(tab,z)
    signal=base[:,5:9]@fit['coeff'][5:9]
    outer=base[:,[0,1,2,3,4,9,10,11,12]]
    err=tab.err.values
    chi0=np.sum((solve(outer,signal,err)[0]/err)**2)
    def score(p):
        model=sky_design(tab,[p,0,0,*z[3:]])
        res,b=solve(model,signal,err)
        return np.sum((res/err)**2),roots(b)[0]
    ps=np.linspace(5.62,5.70,321)
    q=np.array([score(p) for p in ps])
    k=np.argmin(q[:,0])
    return dict(period=ps[k],inclination=q[k,1],fraction_recovered=1-q[k,0]/chi0,
                beat_days=1/(1/z[0]-1/P0))
def shuffle():
    x=cat[(cat.semi_major_axis>10*cat.semi_major_axis_error)&(cat.semi_major_axis2>10*cat.semi_major_axis2_error)&(cat.astrometric_jitter<.05)&(abs(np.log10(cat.period/cat.period2))>1)&(cat.rv_used==3)]
    s=x.period<x.period2
    i,j,a,b=[np.where(s,x[u],x[v]) for u,v in [('inclination','inclination2'),('inclination2','inclination'),('pos_ascending_node','pos_ascending_node2'),('pos_ascending_node2','pos_ascending_node')]]
    u=angle(i[:,None],j[None,:],a[:,None]-b[None,:])
    return dict(all_pairs=int(u.size),below15=int((u<15).sum()),observed=np.mean(u.diagonal()<15),mean_permutation=np.mean(u<15),exclude_diagonal=np.mean(u[~np.eye(len(x),dtype=bool)]<15))
def assess():
    post=np.fromstring(pd.read_csv(D/'validation.csv').mutual_inclination_posterior.iloc[0].strip('()'),sep=',')
    assert len(post)==180
    result=dict(population=population(),shuffle=shuffle(),gaia_retrograde_mass=sum(post[90:])/sum(post))
    r={}
    for key,tab in [('sb1',epochs),('all',rv),('before',epochs[epochs.t<0]),('after',epochs[epochs.t>0])]:
        r[key]=dict(n=len(tab),circular_scan=scan(tab))
    for key,period in [('short',P),('listed',P0)]:
        f=rvfit(epochs,period)
        f["omitted_rms"]=rms(rv_error(rv[~rv.sb1],f))
        r[key]=f
        r[key+"_all"]=rvfit(rv,period)
        r[key+"_free_outer"]=rvfit(epochs,period,True)
    result['velocities']=r
    short=r["short"]["orbit"][0]
    other=agis[~agis.transit.isin(nss.transit)]
    for label,tab in [('NSS',nss),('AGIS',agis)]:
        q=dict(short=skyfit(tab,P),listed=skyfit(tab,P0),fixed_short=combined_clock(tab,short))
        if label=='NSS':
            for f in q.values():f['omitted_rms']=rms(other.w.values-predicted_geometry(other,f))
        q["alias"]=alias(tab,q['fixed_short'])
        result[label]=q
    result["joint"]={}
    for label,tab,vel,scale in [
      ('NSS',nss,epochs,(1,1)),('AGIS_all',agis,rv,(1,1)),
      ('inner70',nss,epochs,(.7,1)),('outer70',nss,epochs,(1,.7))]:
        result["joint"][label]=coupled(tab,vel,scale)
    return result

if __name__=='__main__':
    result=assess()
    Path("results.json").write_text(json.dumps(result,indent=2)+"\n")
    for k in ['short','listed']:
        f=result["velocities"][k]
        print(k,'P, RV rms, omitted rms',f['orbit'][0],f['rms'],f['omitted_rms'])
    for group in ['NSS','AGIS']:
        print(group, result[group]['fixed_short']['geometry'],result[group]['alias'])
    print("Joint mutual inclinations",{k:round(float(f['mutual']),2) for k,f in result['joint'].items()})
