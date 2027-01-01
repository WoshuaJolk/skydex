"""Time of mean longitude 90 deg (T90) of a pulsar orbit from the Fermi/GBM pulse-frequency history.
GBM removed one fixed orbit from every frequency. If the true orbit is late or early, the frequencies keep a wave of
the orbital period; its size gives the time error. Writes gbm_epochs.csv, control_oao1657.csv and false_periods.csv.
Use: python measure_gbm.py <folder with velax1.fits.gz and oao1657.fits.gz> <output folder>   (under a minute)
Files: https://gammaray.nsstc.nasa.gov/gbm/science/pulsars/lightcurves/"""
import csv, sys
import numpy as np
from astropy.io import fits
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(20):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def roemer(t,T90,P,x,e,w,Pd=0):   # seconds; t MJD emission (pulsar) time; T90 = mean longitude pi/2
    w=np.radians(w);d=t-T90;M=2*np.pi*(d/P-.5*Pd*(d/P)**2)+np.pi/2-w
    E=kep(np.mod(M,2*np.pi),e);return x*(np.sin(w)*(np.cos(E)-e)+np.cos(w)*np.sqrt(1-e*e)*np.sin(E))
def hist(f):
    h=fits.open(f);o=h[1].data[0];d=h[2].data;return o,d
U,Wt=np.polynomial.legendre.leggauss(6);U=(U+1)/2;Wt=Wt/2*6*U*(1-U)
def setup(f):
    o,d=hist(f'{sys.argv[1]}/{f}.fits.gz');p=np.array(d['PSRTIME'],float);ok=np.array(d['DETECTED'])==1
    a,b=np.array(d['TSTART'],float),np.array(d['TSTOP'],float)
    nu,en=np.array(d['FREQUENCY'],float),np.array(d['FREQUENCY_ERR'],float)
    P,x,e,w,Pd=float(o['PBINARY']),float(o['AXSINI']),float(o['ECCENTRICITY']),float(o['PERIAPSE']),float(o['PBDOT']);T0=float(o['BINARYEPOCH'])-2400000.5
    wr=np.radians(w);q0=[0.,x,e*np.cos(wr),e*np.sin(wr)]
    def R(t,q):
        ee=np.hypot(q[2],q[3]);return roemer(t,T0+q[0],P,q[1],ee,np.degrees(np.arctan2(q[3],q[2])),Pd)
    st=[.01,.1,.002,.002];tt=a[:,None]+(b-a)[:,None]*U;h=.01;G=[]
    for j in range(4):
        qp=list(q0);qm=list(q0);qp[j]+=st[j];qm[j]-=st[j]
        F=lambda t:(R(t,qp)-R(t,qm))/2/st[j]
        G.append(-(((F(tt+h)-F(tt-h))/2/h)*Wt).sum(1)/86400)
    return dict(p=(a+b)/2,nu=nu,en=en,G=np.array(G).T,ok=ok,T0=T0,P=P,Pd=Pd)
def segs(s,m,L):
    i=np.where(m)[0];k=np.floor((s['p'][i]-s['p'][i[0]])/L).astype(int);O=[]
    for c in np.unique(k):
        j=i[k==c]
        if len(j)>=5:O.append(j)
    return O
def block(s,m,L,sj=1e-5,use=(0,1,2,3),inj=0,nb=300,seed=3):
    O=segs(s,m,L);N=[];V=[];Y=[];X=[]
    for j in O:
        y=s['nu'][j]/np.median(s['nu'][j])-1+inj*s['G'][j,0];w=1/((s['en'][j]/s['nu'][j])**2+sj**2)
        t=(s['p'][j]-s['p'][j].mean())/L;T=np.c_[np.ones(len(j)),t];q,_=np.linalg.qr(T*np.sqrt(w)[:,None])
        pr=lambda v:v-q@(q.T@v)
        y1=pr(y*np.sqrt(w));g=np.c_[tuple(pr(s['G'][j,c]*np.sqrt(w)) for c in use)]
        N.append(g.T@g);V.append(g.T@y1);Y.append(y1);X.append(g)
    N=np.array(N);V=np.array(V);sol=lambda i:np.linalg.solve(N[i].sum(0),V[i].sum(0))
    al=np.arange(len(O));q=sol(al)
    r=np.concatenate([a-b@q for a,b in zip(Y,X)])
    rg=np.random.default_rng(seed);B=np.array([sol(rg.choice(al,len(al))) for _ in range(nb)])
    return q,B.std(0),len(O),1.4826*np.median(np.abs(r)),np.concatenate(O)
yr=lambda t:2000+(t-51544.5)/365.25
E4=[(2008,2011),(2011,2014),(2014,2017),(2017,2020),(2020,2023),(2023,2027)]
if __name__=='__main__':
    out=sys.argv[2]
    for f,L,fn in(('velax1',27,'gbm_epochs.csv'),('oao1657',31.5,'control_oao1657.csv')):
        s=setup(f);w=csv.writer(open(f'{out}/{fn}','w',newline=''));w.writerow('years,segments,cycle,used_orbit_t90_mjd,shift_d,shift_err_d,shift_old_elements_d,shift_after_adding_0.05'.split(','))
        e0=.08715118;w0=np.radians(162.33252);wb=np.radians(152.59)
        add=np.array([0,113.89-113.10451,.0898*np.cos(wb)-e0*np.cos(w0),.0898*np.sin(wb)-e0*np.sin(w0)])
        for a,b in E4:
            m=s['ok']&(yr(s['p'])>=a)&(yr(s['p'])<b);q,e,n,c,j=block(s,m,L,use=(0,));qi=block(s,m,L,use=(0,),inj=.05)[0]
            k=np.round((s['p'][j].mean()-s['T0'])/s['P']);t=s['T0']+k*s['P']+.5*s['Pd']*s['P']*k*k;old=''
            if f=='velax1':
                nu=s['nu'];s['nu']=nu-np.median(nu)*(s['G']@add);old='%.4f'%block(s,m,L,use=(0,))[0][0];s['nu']=nu
            w.writerow([f'{a}-{b}',n,int(k),'%.4f'%t,'%.4f'%q[0],'%.4f'%e[0],old,'%.4f'%qi[0]])
    s=setup('velax1');rng=np.random.default_rng(1);w=csv.writer(open(f'{out}/false_periods.csv','w',newline=''));w.writerow(['false_period_d','years','shift_d','shift_err_d'])
    for _ in range(60):
        f=rng.uniform(.6,1.5);ph=rng.uniform(0,2*np.pi)
        if abs(f-1)<.06:continue
        s['G'][:,0]=-113.1/86400*(2*np.pi/s['P'])**2*.889*np.sin(2*np.pi*(s['p']-s['T0'])/(s['P']*f)+ph)
        for a,b in E4:
            m=(yr(s['p'])>=a)&(yr(s['p'])<b);q,e,*_=block(s,m,27,use=(0,),nb=100);w.writerow(['%.3f'%(f*s['P']),f'{a}-{b}','%.4f'%q[0],'%.4f'%e[0]])
