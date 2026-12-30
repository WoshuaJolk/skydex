# predicted eclipse time from the single Gaia velocities (round orbit), cooling age, folded curve for the plot
import csv,json,numpy as np
from scipy.optimize import least_squares
from fit import *
F=json.load(open('fit.json')); P,T0,w=F['P'],F['T0'],F['w']
R=[r for r in csv.DictReader(open('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+s)) if r['radial_velocity'] and r['rv_validity_flag']=='true']; t,v,e=[np.array([float(r[k]) for r in R]) for k in('obs_time_rv','radial_velocity','radial_velocity_error')]; t=t-1802.5; tm=t.mean(); n0=round((tm-T0)/P); c0=T0+n0*P
f=lambda p,PP:p[0]+p[1]*np.cos(2*np.pi*((t-c0-p[2])/PP-.25))  # companion behind the star a quarter orbit before the star recedes fastest
sig=5.
for _ in range(15): q=least_squares(lambda p:(v-f(p,P))/np.hypot(e,sig),[v.mean(),110,0],loss='soft_l1'); r=v-f(q.x,P); sig=max(.5,sig*np.sqrt(((r/np.hypot(e,sig))**2).sum()/(len(t)-3)))
C=np.sqrt(np.diag(np.linalg.inv(q.jac.T@q.jac))); print('%d velocities at the eclipse period: swing %.1f+-%.1f km/s, extra noise %.1f; eclipse from velocities minus eclipse from TESS: %.0f+-%.0f min'%(len(t),q.x[1],C[1],sig,q.x[2]*1440,C[2]*1440))
f2=np.arange(.05,6,2e-5); X=[]
for a in range(0,len(f2),3000):
    G=f2[a:a+3000,None]*(t-tm)*2*np.pi; W=1/np.hypot(e,sig); A=np.stack([np.ones_like(G),np.sin(G),np.cos(G)],2)*W[None,:,None]; M=np.einsum('kni,knj->kij',A,A)+1e-9*np.eye(3); B=np.einsum('kni,n->ki',A,v*W); X.append((B*np.linalg.solve(M,B[...,None])[...,0]).sum(1))
X=np.concatenate(X); j=X.argmax(); print('blind period from velocities alone %.5f d'%(1/f2[j]))
for M in('0.55','0.60'):
    q=[]; 
    for l in open('wd/T_'+M).read().splitlines()[2:]:
        try: x=[float(z) for z in l.split()]
        except ValueError: break
        if q and x[0]<=q[-1][0]: break
        q.append(x)
    q=np.array(q); print(M,'cooling age (Gyr) at 4200, 4400, 4600 K:',np.round(np.interp([4200,4400,4600],q[:,0],q[:,-1])/1e9,1))
for h,nm in((0,'e'),(.5,'t')):
    E=events(h); noise(E); U,Y,Wt=[],[],[]
    for k,j,u,y,st in E:
        g,sd=E0[(id(E),k,j)]; z=u-(T0-Tc0)-j*(P-P0); m=g&(abs(z)>w*.62)
        if m.sum()<15 or (abs(z)<w*.4).sum()<2 or (z[m]<0).sum()<5 or (z[m]>0).sum()<5: continue
        p=np.polyfit(z[m]/.1,y[m],4); i=g&(abs(z)<.075); U.append(z[i]); Y.append(y[i]-np.polyval(p,z[i]/.1)); Wt.append(np.full(i.sum(),sd**-2.))
    U,Y,Wt=map(np.concatenate,(U,Y,Wt)); b=np.arange(-105,105,7.); o=open(f'p_{nm}.csv','w'); o.write('minutes,percent,error\n')
    for x in b:
        i=(U*1440>=x)&(U*1440<x+7)
        if i.sum()>5: o.write('%.1f,%.4f,%.4f\n'%(x+3.5,100*(Y[i]*Wt[i]).sum()/Wt[i].sum(),100*Wt[i].sum()**-.5))
    o.close()
