"""Speed of each Gaia visit from its spectrum. Each spectrum is slid over a template made of all the other visits. True speed = Gaia's speed + this shift, if the spectra were already moved by Gaia's speed."""
import sys,csv,glob,re,numpy as np
from multiprocessing import Pool
CK=299792.458
def load(n):
    I={'tyc':'2133676466313603968','leo':'3798169910636154368','one':'4523288483311597056','two':'4248854126236360448','three':'6557083934663290752'}[n];R={r['transit_id']:r for r in csv.DictReader(open(f'rv_{I}.csv'))};o=[]
    for f in glob.glob(f'sp_{n}/*.csv'):
        i=re.search(r'-(\d+)\.csv',f)[1]
        if i not in R:print('no speed for',i);continue
        D=[(float(r['wavelength']),float(r['flux'] or 'nan'),float(r['flux_error'] or 'nan')) for r in csv.DictReader(open(f))];a=np.array(D);r=R[i];o.append((float(r['obs_time_rv']),float(r['radial_velocity'] or 'nan'),float(r['radial_velocity_error'] or 'nan'),a))
    o.sort(key=lambda x:x[0]);lam=o[0][3][:,0];return np.array([x[0] for x in o]),np.array([x[1] for x in o]),np.array([x[2] for x in o]),lam,np.array([x[3][:,1] for x in o]),np.array([x[3][:,2] for x in o])
def prep(lam,F,E):
    k=(lam>847)&(lam<869);x=np.log(lam[k]);F,E=F[:,k].copy(),E[:,k].copy();bad=~np.isfinite(F)|~np.isfinite(E)|(E<=0);F[bad]=1;E[bad]=1e3;return x,F,E
def move(x,f,v):return np.interp(x-v/CK,x,f)        # spectrum f moved by +v
def tmpl(x,F,E,s,skip=None):
    W=0;S=0
    for i in range(len(F)):
        if i==skip:continue
        w=np.interp(x+s[i]/CK,x,1/E[i]**2);S=S+w*np.interp(x+s[i]/CK,x,F[i]);W=W+w
    return S/W
G=np.linspace(-1,1,len(np.zeros(3)))
def one(x,f,e,T,v0=0.,span=45.):
    z=(x-x.mean())/(x[-1]-x[0])*2;V=np.arange(v0-span,v0+span+.1,1.5);c=[]
    for v in V:
        m=move(x,T,v);A=np.array([m,m*z,m*z*z]).T/e[:,None];y=f/e;p=np.linalg.lstsq(A,y,rcond=None)[0];r=y-A@p;c.append(r@r)
    c=np.array(c);j=int(np.clip(c.argmin(),3,len(V)-4));q=np.polyfit(V[j-3:j+4]-V[j],c[j-3:j+4],2);n=np.sum(e<100);return V[j]-q[1]/2/q[0],np.sqrt(max(c.min()/n,1)/q[0]),c.min()/n
def measure(x,F,E,it=4,s=None):
    s=np.zeros(len(F)) if s is None else s
    for _ in range(it):
        R=np.array([one(x,F[i],E[i],tmpl(x,F,E,s,i)) for i in range(len(F))]);s=R[:,0]-np.average(R[:,0],weights=1/R[:,1]**2)
    return s,R[:,1],R[:,2]
if __name__=='__main__':
    for n in('tyc','leo'):
        t,v,ev,lam,F,E=load(n);x,F,E=prep(lam,F,E);s,es,c=measure(x,F,E);w=csv.writer(open(f'shift_{n}.csv','w'));w.writerow('obs_time_rv,gaia_speed,gaia_error,shift,shift_error,chi2'.split(','))
        for r in zip(t,v,ev,s,es,c):w.writerow(['%.6f'%r[0]]+['%.3f'%y for y in r[1:]])
        print(n,'visits',len(t),'S/N per pixel %.0f'%np.median(1/E),'shift error %.2f, scatter %.2f (robust %.2f) | Gaia speed scatter %.2f'%(np.median(es),s.std(),1.48*np.median(abs(s-np.median(s))),np.nanstd(v)));print('  shifts',s.round(1).tolist(),'\n  Gaia  ',v.round(1).tolist())
