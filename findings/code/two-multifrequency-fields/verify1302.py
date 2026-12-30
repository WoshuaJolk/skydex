"""Numerical companion to the TIC 310631509 update. All input files are local."""
from pathlib import Path
import csv
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

D = Path(__file__).resolve().parent
trial = [69.000049, 63.888646]

def rows(name):
    with (D/(name+'.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def cols(data, names):
    return np.array([[float(row[k]) for row in data] for k in names.split()])

def fit(t, y, w, frequencies):
    angle = 2*np.pi*np.outer(t, frequencies)
    X = np.column_stack([np.ones(len(t)),np.cos(angle),np.sin(angle)])
    beta = np.linalg.lstsq(X*np.sqrt(w[:,None]),y*np.sqrt(w),rcond=None)[0]
    return y-X@beta, beta

def signals():
    data = np.vstack([np.loadtxt(D/('tess_'+part+'.csv'),skiprows=1,delimiter=',') for part in ('early','late')])
    series = {}
    for s in [25,51,52,78,79]:
        t,y,w = data[data[:,0]==s,1:].T
        series[s]=(t,y/y.std(),w/w.mean())
        _,coef=fit(t,y,w,trial)
        phase=np.arctan2(coef[3:],coef[1:3])/(2*np.pi)
        print('sector, count, phase at reference frequencies',s,len(t),np.round(phase%1,4))
    for sectors in [[25],[51],[52],[78],[79],[51,52],[78,79]]:
        t,y,w = [np.concatenate(col) for col in zip(*[series[s] for s in sectors])]
        step=1/(10*np.ptp(t))
        grid=np.arange(1, {25:24,51:72,52:72,78:216,79:216}[sectors[0]], step)
        residual=y.copy()
        chosen=[]
        for j in range(2):
            power=LombScargle(t,residual,1/np.sqrt(w)).power(grid,method='fast',assume_regular_frequency=True)
            peak=grid[power.argmax()]
            def cost(f):
                r,_=fit(t,y,w,chosen+[f])
                return w@(r*r)
            f=minimize_scalar(cost,bounds=(peak-1.7*step,peak+1.7*step),method='bounded',options={'xatol':1e-9}).x
            chosen.append(f)
            residual,_=fit(t,y,w,chosen)
        periods=1440/np.array(chosen)
        print(sectors,'blind peak then residual peak, min',periods.round(6))
        if len(sectors)==2:
            assert np.allclose(periods,[22.539,20.870],atol=.002)

def models():
    obs=rows('photometry')
    names=' '.join(r['band']for r in obs)
    y,e=cols(obs,'observed_Jy sigma_Jy')
    a=rows('primary_grid')
    b=rows('companion_grid')
    star=cols(a,names).T
    wd=cols(b,names).T
    logg=cols(a,'logg').ravel()
    print('Visits (FUV AB)',[(r['date'],r['fuv'],r['fuv_err']) for r in rows('visits') if r['fuv']])
    for cut,skip in [(True,False),(False,False),(False,True)]:
        weight=1/e
        if skip: weight[0]=0
        p=star*weight
        r=(y-wd)*weight
        scale=(r@p.T)/np.sum(p*p,axis=1)
        score=np.sum(r*r,axis=1)[:,None]-scale**2*np.sum(p*p,axis=1)
        score[scale<=0]=np.inf
        mass=scale*10**logg/27420
        if cut: score[(mass<.65)|(mass>2.1)]=np.inf
        print('primary mass cut',cut,'exclude FUV',skip)
        for kind in ('none','DA','DB'):
            mask=np.array([z['kind']==kind for z in b])
            j,k=np.unravel_index(np.where(mask[:,None],score,np.inf).argmin(),score.shape)
            pred=star[k]*scale[j,k]+wd[j]
            print(kind,'score %.3f, T1 %s, T2 %s, FUV %.3f, hot fraction %.3f'%(
                score[j,k],a[k]['temp'],b[j]['Twd'],-2.5*np.log10(pred[0]/3631),wd[j,0]/pred[0]))
        if skip: assert score[0].min()-score.min()<.3

def timing():
    clock=rows('delays')
    for m in ['1','2']:
        for survey in ['TESS','ZTF']:
            estimates=[]
            for year in ['2022','2024']:
                data=[r for r in clock if r['mode']==m and r['year']==year and
                      (r['band'].startswith('TESS') if survey=='TESS' else r['band'] in ('g','r'))]
                x,e=cols(data,'delay err')
                estimates.append((np.average(x,weights=e**-2),1/np.sqrt(np.sum(e**-2))))
            a,b=estimates
            print(survey,m,'change (s) %.2f +/- %.2f'%(b[0]-a[0], np.hypot(b[1],a[1])))
    # Re-evaluate supplied orbital examples, fitting clock offsets, slopes and nuisance astrometric terms.
    jd,pa,plx,color,al,ea=cols(rows('al'),'jd angle plx color al err')
    t=(jd-2460000)/365.25
    s=np.sin(np.deg2rad(pa))
    c=np.cos(np.deg2rad(pa))
    A=np.column_stack([s,c,s*(t-t.mean()),c*(t-t.mean()),plx,color])
    def loss(M,Y,E):
        res=Y-M@np.linalg.lstsq(M/E[:,None],Y/E,rcond=None)[0]
        return np.sum((res/E)**2)
    E=np.hypot(ea,.075)
    print('position chi2, linear and acceleration',loss(A,al,E),loss(np.column_stack((A,s*t*t,c*t*t)),al,E))
    ts,m,d,err=cols(clock,'t mode delay err')
    ts/=365.25
    z=np.column_stack((m==1,m==2)).astype(float)
    band=np.array(['TESS' if r['band'].startswith('TESS') else r['band'] for r in clock])
    B=np.column_stack([z*ts[:,None]]+[z*(band==b)[:,None]for b in np.unique(band)])
    for row in rows('trial_orbits'):
        if row['test']!='ref':continue
        P,e,mean,w,node,inc,ms=cols([row],'P e mean w node inc M2').ravel()
        inc=np.deg2rad(inc)
        M=2*np.pi*np.r_[ts,t]/P+mean
        u=M+e*np.sin(M)
        for _ in range(16):u-=(u-e*np.sin(u)-M)/(1-e*np.cos(u))
        a=P**(2/3)*ms/(1.16+ms)**(2/3)
        x=a*(np.cos(u)-e)
        y=a*np.sqrt(1-e**2)*np.sin(u)
        h=x*np.cos(w)-y*np.sin(w)
        l=x*np.sin(w)+y*np.cos(w)
        delay=499.00478*l[:len(ts)]*np.sin(inc)
        ra=(h*np.cos(node)-l*np.cos(inc)*np.sin(node))/2.352
        dec=(h*np.sin(node)+l*np.cos(inc)*np.cos(node))/2.352
        orbit=ra[len(ts):]*s+dec[len(ts):]*c
        total=loss(A,al-orbit,E)+loss(B,d-delay,np.hypot(err,12))
        print('test P %.3f yr, mass %.3f, score %.3f'%(P,ms,total))
        assert abs(total-float(row['total']))<.01

if __name__=='__main__':
    signals()
    models()
    timing()
