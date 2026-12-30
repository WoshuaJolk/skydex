# J2150 in ASAS-SN g and V: same eclipse test, ten to twenty times more points
import csv,numpy as np
from rv import *
from geo import geo
O=json.load(open('rv.json'))['J2150']; P,Ta=O['P'],O['Ta']; D=geo('J2150',O)['dur']
def data(band,qual=None):
    R=[r for r in csv.DictReader(l for l in open('asas.csv') if l[0]!='#') if r['band']==band and r['detected']=='1' and (qual is None or r['quality'] in qual)]
    t=np.array([float(r['bjd']) for r in R])-2457000; f=np.array([float(r['flux']) for r in R]); e=np.array([float(r['flux_err']) for r in R]); c=np.array([r['camera'] for r in R]); md={k:np.median(f[c==k]) for k in set(c)}; m=np.array([md[k] for k in c]); g=(e>0)&(e/m<.08); return t[g],(f/m)[g],(e/m)[g],c[g]
def base(t,c):
    yr=np.floor((t-1150)/365.25).astype(int); lab=np.array([f'{a}{b}' for a,b in zip(c,yr)]); cols=[(lab==u)*1. for u in np.unique(lab) if (lab==u).sum()>0]
    for y in np.unique(yr):
        k=yr==y
        if k.sum()>40: cols+=[k*h(2*np.pi*t/P*n) for n in(1,) for h in(np.cos,np.sin)]
    cols+=[h(4*np.pi*t/P) for h in(np.cos,np.sin)]; return np.array(cols).T
def clean(t,f,e,c):
    A=base(t,c); s=np.hypot(e,.01); k=np.ones(len(t),bool)
    for _ in range(12):
        p=np.linalg.lstsq(A[k]/s[k,None],f[k]/s[k],rcond=None)[0]; r=f-A@p; x=1.4826*np.median(abs(r[k]/s[k])); k=abs(r)<4*x*s
    return A[k],s[k]*x,k,p
def box(t,ph,w): x=(t-Ta)/P-ph; return (abs(x-np.round(x))*P<w/2)*1.
def scan(t,f,s,A,phs,w):
    Q=np.linalg.qr(A/s[:,None])[0]; y=f/s; y=y-Q@(Q.T@y); o=[]
    for p in phs: b=box(t,p,w)/s; n=int((b>0).sum()); b=b-Q@(Q.T@b); q=b@b; o.append((-(b@y)/q,q**-.5,n))
    return np.array(o)
if __name__=='__main__':
    for band in('g','V'):
        t,f,e,c=data(band); A,s,k,p=clean(t,f,e,c); t,f,c,e=t[k],f[k],c[k],e[k]; ph=np.arange(0,1,.005); S=scan(t,f,s,A,ph,D*.9); np.savetxt(f'asas_{band}.csv',np.c_[ph,S[:,:2]*1000],delimiter=',',header='phase,dip_ppt,error_ppt',comments='',fmt='%.4f'); far=np.minimum(abs(ph-.75),abs(ph-.25))>.06; z=S[:,0]/S[:,1]
        d,er,n=scan(t,f,s,A,[.75],D*.9)[0]; d2,er2,n2=scan(t,f,s,A,[.25],D*.9)[0]; w=2*np.hypot(*p[-2:]); print('%s: %d points %.0f-%.0f, typical error %.1f%%; second wave (half height) %.2f%%; eclipse %.2f +- %.2f %% (%d points), transit phase %.2f +- %.2f %%; other phases: scatter %.2f %%, z rms %.2f, max z %.1f; best phase overall %.3f (%.2f%%, z %.1f)'%(band,len(t),t.min(),t.max(),100*np.median(s),50*w,100*d,100*er,n,100*d2,100*er2,100*S[far,0].std(),z[far].std(),z[far].max(),ph[z.argmax()],100*S[z.argmax(),0],z.max()))
        print('   shift (min):',{m:round(100*scan(t,f,s,A,[.75+m/1440/P],D*.9)[0][0],2) for m in range(-24,25,4)}); g=f*(1-.04*box(t,.75,D)); print('   planted 4%%: found +%.2f%%'%(100*(scan(t,g,s,A,[.75],D*.9)[0][0]-d)))
        print('   by width:',{round(x,2):'%.2f+-%.2f'%tuple(100*scan(t,f,s,A,[.75],D*x)[0][:2]) for x in(.3,.5,.7,.9,1.1,1.3)},'by camera:',{str(u):'%.1f+-%.1f'%tuple(100*scan(t[c==u],f[c==u],s[c==u],A[c==u][:,abs(A[c==u]).sum(0)>0],[.75],D*.9)[0][:2]) for u in np.unique(c)})
