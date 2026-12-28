"""Other settings, weights by the noise at fake times, and a test of the image model with the measured pointing"""
import sys;a0=sys.argv[1:];sys.argv=['x'];from cen import *
import multiprocessing as mp
def ev(t,F,tc,pc,hi,a,b,o_):
    h=(t-tc)*24;w=abs(h)<b;h,F,p=h[w],F[w],pc[w];i=abs(h)<hi;o=abs(h)>a
    if i.sum()<45 or (h[o]<0).sum()<45 or (h[o]>0).sum()<45:return None
    X=np.c_[np.vander(h,o_+1),p-p[o].mean(0)];c,*_=np.linalg.lstsq(X[o],F[o].reshape(o.sum(),-1),rcond=None);return (X[i]@c-F[i].reshape(i.sum(),-1)).mean(0).reshape(11,11),c[-2].reshape(11,11),c[-1].reshape(11,11)
def run(v):
    nm,hi,a,b,o_,=v;S=[];E=[];X=[];N=[];cal=[]
    for k in('s105','s106','s107'):
        t,F,pc,x,y,J=DATA[k];n0=int(np.ceil((t[0]-T0)/P));m=np.abs((t-T0+P/2)%P-P/2)*24>2;Im=F[m].mean(0);dv=deriv(Im);e=[ev(t,F,T0+n*P,pc,hi,a,b,o_) for n in range(n0,n0+7)];e=[q for q in e if q];al=np.mean([shift(q[0],Im,x,y,dv)[0] for q in e]);fk=[]
        for ph in np.arange(.06,.96,.04):
            if abs(ph-.5)<.04:continue
            for n in range(n0-1,n0+7):
                q=ev(t,F,T0+(n+ph)*P,pc,hi,a,b,o_)
                if q:c=shift(q[0],Im,x,y,dv);fk.append(J@(-c[1:]/al));cx=shift(q[1],Im,x,y,dv);cy=shift(q[2],Im,x,y,dv);cal.append((-cx[1],-cy[2]))
        fk=np.array(fk);s=1.4826*np.median(abs(fk@uv-np.median(fk@uv)));s2=1.4826*np.median(abs(fk@[-uv[1],uv[0]]));FK[k]=fk
        for q in e:c=shift(q[0],Im,x,y,dv);u_=J@(-c[1:]/c[0]);S.append(u_@uv);X.append(u_@[-uv[1],uv[0]]);E.append(s);N.append(s2)
    S,E,X,N=map(np.array,(S,E,X,N));w=1/E**2;mu=(S*w).sum()/w.sum();se=w.sum()**-.5;ch=((S-mu)**2*w).sum()/(len(S)-1);wx=1/N**2;mx=(X*wx).sum()/wx.sum();sx=wx.sum()**-.5;chx=((X-mx)**2*wx).sum()/(len(X)-1)
    se*=max(1,ch)**.5;sx*=max(1,chx)**.5
    return '%-34s %d eclipses: along %.2f +- %.2f, across %.2f +- %.2f (scatter/noise %.1f); from A %.1f errors, from B %.1f | median %.2f | pointing test (1 = perfect) column %.2f, row %.2f'%(nm,len(S),mu,se,mx,sx,ch**.5,(mu+fB*L)/se,(mu-(1-fB)*L)/se,np.median(S),*np.median(cal,0)),S.round(2).tolist()
DATA={k:sector(k) for k in('s105','s106','s107')};FK={}
V=[('base: 6 h, order 2',1.05,2.,6.,2),('order 1',1.05,2.,6.,1),('order 3, 8 h',1.05,2.,8.,3),('order 1, 4 h',1.05,1.7,4.,1),('order 2, 10 h',1.05,2.,10.,2),('middle of the eclipse only',.75,2.,6.,2)]
if __name__=='__main__':
    with mp.Pool(6) as po:
        for r in po.imap(run,V):print(*r,flush=True)
