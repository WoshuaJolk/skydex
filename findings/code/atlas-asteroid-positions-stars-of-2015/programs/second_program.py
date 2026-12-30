"""Do stations measure against stars that stand still since 2015.5 (k=1) or move them on (k=0)?
Second program, written by an agent who had not seen the first one and got tables without station names.
It needs positions.npz (1.3 million positions, not in this folder: 47 MB) beside star_motions.csv and pictures.csv.
Fit: bounded influence (Tukey's biweight, 4.685 robust scatters, each axis and night-size of scatter from the station itself). Error: cluster sandwich, every asteroid counted once. Checks: free constants a, b for every calendar year; east and north alone; first and second half of the years."""
import csv,sys,numpy as np
from scipy.spatial import cKDTree
D='./'
def vec(r,d):r,d=np.radians(r),np.radians(d);return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
M=np.array([[float(x) for x in r] for r in list(csv.reader(open(D+'star_motions.csv')))[1:]]);T=cKDTree(vec(M[:,1],M[:,2]))
z=np.load(D+'positions.npz',allow_pickle=False);Y=2000+(z['jd_utc']-2451545)/365.25;E,N=z['east_mas'].astype(float),z['north_mas'].astype(float);St=z['station'].astype(str);As=z['asteroid'];near=np.concatenate([T.query(vec(z['ra_deg'][i:i+200000],z['dec_deg'][i:i+200000]))[1] for i in range(0,len(Y),200000)]);me,mn=M[near,3],M[near,4]
def fit(e,n,xe,xn,G,ast):
    "G: column of group numbers for the constants; k shared by both axes"
    g=G.max()+1;m=len(e);y=np.r_[e,n];x=np.r_[-xe,-xn];grp=np.r_[G,G+g];ax=np.r_[np.zeros(m,int),np.ones(m,int)];w=np.ones(2*m);k=0.;c=np.zeros(2*g)
    for it in range(60):
        W=np.bincount(grp,w,2*g)+1e-12;xm=np.bincount(grp,w*x,2*g)/W;ym=np.bincount(grp,w*y,2*g)/W;xx=x-xm[grp];S=(w*xx*xx).sum();k2=(w*xx*(y-ym[grp])).sum()/S;c=ym-k2*xm;r=y-c[grp]-k2*x;s=np.array([1.4826*np.median(abs(r[ax==a])) for a in(0,1)])[ax];u=r/s/4.685;w=np.where(abs(u)<1,(1-u*u)**2,0)/s**2
        if it>5 and abs(k2-k)<1e-6:break
        k=k2
    psi=w*r*xx;u=r/s/4.685;dp=np.where(abs(u)<1,(1-u*u)*(1-5*u*u),0)/s**2;H=(dp*xx*xx).sum();_,i=np.unique(np.r_[ast,ast],return_inverse=True);q=np.bincount(i,psi);return k2,np.sqrt((q*q).sum())/H,s[0],s[-1],len(q),c
if __name__=='__main__':
    print('station   rows  asteroids  years        k      error | constants per year | east only  north only | first half  second half | scatter e,n')
    for s in np.unique(St):
        j=(St==s)&(np.hypot(E,N)<=1500);e,n,y,a=E[j],N[j],Y[j],As[j];t=y-2015.5;xe,xn=me[j]*t,mn[j]*t;G=np.zeros(len(e),int);k,s1,se,sn,na,c=fit(e,n,xe,xn,G,a);yr=(np.floor(y)-np.floor(y).min()).astype(int);u,yr=np.unique(yr,return_inverse=True);k2,s2,*_=fit(e,n,xe,xn,yr,a);big=1e9
        one=[]
        for q in(0,1):
            z0=np.zeros(len(e));A=(e,z0,xe,z0) if q==0 else (z0,n,z0,xn);v=e if q==0 else n;x=xe if q==0 else xn;kk=fit(v,v,x,x,G,a);one.append((kk[0],kk[1]))
        h=np.median(y);half=[fit(e[m],n[m],xe[m],xn[m],G[m],a[m])[:2] if m.sum()>200 else(np.nan,np.nan) for m in(y<h,y>=h)]
        print('%-4s %9d %8d  %.1f-%.1f  %6.3f  %.3f | %6.3f %.3f | %6.3f %.3f  %6.3f %.3f | %6.3f %.3f  %6.3f %.3f | %.0f %.0f  a %.0f b %.0f'%(s,j.sum(),na,y.min(),y.max(),k,s1,k2,s2,*one[0],*one[1],*half[0],*half[1],se,sn,*c),flush=True)
    P=list(csv.DictReader(open(D+'pictures.csv')));f=lambda k:np.array([float(p[k]) for p in P]);pt=np.array([p['telescope'] for p in P]);py=f('year');pe,pn=f('east_mas'),f('north_mas');xe,xn=f('motion_east_mas_per_year')*(py-2015.5),f('motion_north_mas_per_year')*(py-2015.5)
    def ols(m,grp):
        y=np.r_[pe[m],pn[m]];g=np.r_[grp[m],grp[m]+100];u,g=np.unique(g,return_inverse=True);A=np.c_[-np.r_[xe[m],xn[m]],np.eye(len(u))[g]];w=np.ones(len(y))
        for _ in range(50):
            p=np.linalg.lstsq(A*w[:,None]**.5,y*w**.5,rcond=None)[0];r=y-A@p;s=max(1.4826*np.median(abs(r))*np.sqrt(len(y)/max(1,len(y)-len(p))),1e-3);v=r/s/4.685;w=np.where(abs(v)<1,(1-v*v)**2,0)+1e-9
        B=np.linalg.pinv((A*w[:,None]).T@A);n=m.sum();q=(A*(w*r)[:,None]);q=q[:n]+q[n:];V=B@(q.T@q)@B*n/max(1,n-len(p)/2);return p[0],V[0,0]**.5,s
    ks={};gi=np.unique(pt,return_inverse=True)[1]
    for t in np.unique(pt):
        m=pt==t;ks[t]=ols(m,gi);print('telescope',t,m.sum(),'pictures %.1f-%.1f  k %.3f +- %.3f  scatter %.0f'%(py[m].min(),py[m].max(),*ks[t]))
    hi=[t for t in ks if ks[t][0]>.5];m=np.isin(pt,hi)&(py>=2024);print('common from 2024 on,',hi,m.sum(),'pictures: k %.3f +- %.3f, scatter %.0f'%ols(m,gi))
    r=np.random.default_rng(1);b=[]
    I=np.where(m)[0]
    for _ in range(1000):
        j=r.choice(I,len(I));P_=np.zeros(len(pt),bool);w=np.bincount(j,minlength=len(pt));sel=np.repeat(np.arange(len(pt)),w);y=np.r_[pe[sel],pn[sel]];g=np.r_[gi[sel],gi[sel]+100];u,g=np.unique(g,return_inverse=True);A=np.c_[-np.r_[xe[sel],xn[sel]],np.eye(len(u))[g]];b.append(np.linalg.lstsq(A,y,rcond=None)[0][0])
    print('the same by plain least squares, pictures drawn again 1,000 times: %.3f, 68 in 100 between %.3f and %.3f'%(np.median(b),*np.percentile(b,[16,84])))
