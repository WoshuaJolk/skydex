"""What makes Gaia's published orbit fit so badly? Published: K 79.3 86.3, e 0.040, w 175.9, goodness of fit 33 (31 of 32 visits kept)"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):exec(open('swap.py').read())
import pandas as pd,glob,itertools
s=pd.read_csv(glob.glob('rv_*.csv')[0]);ts=s.obs_time_rv.values-1802.5;vs=s.radial_velocity.values;es=s.radial_velocity_error.values
F2=lambda c,n:(4.5*n)**.5*((c/n)**(1/3)+2/9/n-1)
A,B,C_,D_=np.where(sw,v2,v1),np.where(sw,e2,e1),np.where(sw,v1,v2),np.where(sw,e1,e2)
def show(nm,T,a,b,c,d,cut):
    k=np.ones(len(T),bool);
    for i in range(cut+1):
        x,e,c2,r=fit(T[k],a[k],b[k],c[k],d[k],0);n=k.sum();j=np.where(k)[0]
        if i<cut:k[j[np.argmax(r[:n]**2+r[n:]**2)]]=False
    ec=np.hypot(x[2],x[3]);f=1.0361e-7*(1-ec**2)**1.5*(abs(x[0])+abs(x[1]))**2*P;print('%-44s visits %d K %.1f %.1f e %.3f w %.0f goodness %.0f masses %.3f %.3f'%(nm,n,abs(x[1]) if abs(x[1])<abs(x[0]) else abs(x[0]),max(abs(x[0]),abs(x[1])),ec,np.degrees(np.arctan2(x[3],x[2])),F2(c2,2*n-6),f*max(abs(x[:2])),f*min(abs(x[:2]))))
show('22 visits, right order',T,A,B,C_,D_,0);show('22 visits as listed, worst dropped',T,v1,e1,v2,e2,1)
q=lambda a,b:np.r_[a,b]
show('+10 blended, one velocity for both',q(T,ts),q(A,vs),q(B,es),q(C_,vs),q(D_,es),0);show('+10 blended, worst dropped',q(T,ts),q(A,vs),q(B,es),q(C_,vs),q(D_,es),1)
