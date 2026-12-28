from data import *
w=1/np.hypot(g['s'],.03);S,C=np.sin(g['psi']),np.cos(g['psi']);F=g['F'];u=1/F-1;t=g['t'];print(len(t),'passes; brightness range',F.min().round(3),F.max().round(3),'errors',np.median(g['s']).round(3))
P0,E0=.361815,-2046.346516;ph=((tg-E0)/P0)%1
B=orbit.base
for nm,A in (('straight',B(g,1)),('bent',B(g,2)),('jerk',B(g,3)),('straight+vim',np.c_[B(g,1),S*u,C*u]),('bent+vim',np.c_[B(g,2),S*u,C*u]),('jerk+vim',np.c_[B(g,3),S*u,C*u]),('jerk+vim turning',np.c_[B(g,3),S*u,C*u,S*u*t,C*u*t]),('4+vim turning',np.c_[B(g,4),S*u,C*u,S*u*t,C*u*t])):
    p,c=orbit.lsq(A,g['y'],w);cov=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));k=c/(len(t)-A.shape[1]);print('%-18s'%nm,A.shape[1],'chi2 %.0f'%c,'plx %.3f'%p[2],'| rest',p[5:].round(3),'+-',np.sqrt(np.diag(cov)*k)[5:].round(3))
v=rv.radial_velocity.values;e=rv.radial_velocity_error.values;tv=rv.obs_time_rv.values
v=np.r_[v,-5.897,-5.971];e=np.r_[e,.3,.3];tv=np.r_[tv,938.8-0,936.8];x=(tv-2600)/365.25
gg=np.arange(len(v))<len(v)-2
for d in(0,1,2):
    A=np.vander(x[gg],d+1);W=1/e[gg];p=np.linalg.lstsq(A*W[:,None],v[gg]*W,rcond=None)[0];print('Gaia speeds poly',d,'chi2 %.1f'%(((v[gg]-A@p)*W)**2).sum(),p.round(2),np.sqrt(np.diag(np.linalg.inv((A*W[:,None]).T@(A*W[:,None])))).round(2))
pv=((tv-E0)/P0)%1;A=np.c_[np.ones(gg.sum()),np.sin(2*np.pi*pv[gg]),np.cos(2*np.pi*pv[gg])];W=1/e[gg];p=np.linalg.lstsq(A*W[:,None],v[gg]*W,rcond=None)[0];print('0.36 d swing in Gaia speeds',p.round(2),np.sqrt(np.diag(np.linalg.inv((A*W[:,None]).T@(A*W[:,None])))).round(2))
