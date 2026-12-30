# swing of the star from the raw Gaia spectra: all visits stacked along a trial orbit, calcium triplet as the template; wrong phases give the error
import zipfile,csv,io,sys,numpy as np
from lc2 import S
GID={'a':'5726424232983666560','b':'2951971159017818880'}; ST={'a':1.15,'b':1.05}; C=299792.458; V=np.arange(-400,501,2.); LN=(850.036,854.444,866.452); AM=(.5,1.,.85)
def tmpl(w,v): x=w/(1+v/C); return -sum(a/(1+((x-l)/.09)**2)*.55+a*np.exp(-((x-l)/.05)**2/2)*.25 for a,l in zip(AM,LN))
def load(a,bary):
    B={}; 
    for r in csv.DictReader(open(f'{GID[a]}_EPOCH_PARAMETERS_RVS_SINGLE.csv')):
        try: B[r['transit_id']]=(float(r['obs_time_rv'])+2455197.5,float(r['rad_vel_bary_corr'] or 'nan'))
        except ValueError: pass
    z=zipfile.ZipFile(GID[a]+'.sp'); t,CC,NN,bc=[],[],[],[]
    for n in z.namelist():
        d=np.genfromtxt(io.BytesIO(z.read(n)),delimiter=',',skip_header=1,usecols=(2,3,4,5)); i=n.split('-')[-1][:-4]
        if i not in B or not np.isfinite(B[i][0]): continue
        w,f,e=d[:,1],d[:,2],d[:,3]; g=np.isfinite(f)&np.isfinite(e)&(e>0)&(w>847)&(w<869.5); w,f,e=w[g],f[g],e[g]; q=1/e**2
        for _ in range(3): m=(f*q).sum()/q.sum(); k=abs(f-m)<5*e; q=q*k
        r=f-m; cc,nn=[],[]
        for v in V: T=tmpl(w,v+(bary*B[i][1] if np.isfinite(B[i][1]) else 0)); T=T-(T*q).sum()/q.sum(); cc.append((q*T*r).sum()); nn.append((q*T*T).sum())
        t.append(B[i][0]); CC.append(cc); NN.append(nn); bc.append(B[i][1])
    return np.array(t),np.array(CC),np.array(NN),np.array(bc)
def lk(t,CC,NN,ph,K,v0):
    s=0.;n=0.
    for i in range(len(t)): v=v0-K*ph[i]; s=s+np.interp(v,V,CC[i]); n=n+np.interp(v,V,NN[i])
    return np.where(s>0,s*s/n/2,0)
if __name__=='__main__':
    for a in S:
        n,P,T0,D=S[a]; P={'a':1.757204,'b':1.990652}[a]; T0={'a':2459967.9509,'b':2460665.8903}[a]
        for b in(0,1,-1): t,CC,NN,bc=load(a,b); s=CC.sum(0); L=np.where(s>0,s*s/NN.sum(0)/2,0); j=L.argmax(); print(n,'visits',len(t),'extra Earth-motion term',b,'best speed %.0f km/s, ln L %.1f, next best away from it %.1f'%(V[j],L[j],L[abs(V-V[j])>60].max()))
