# points of the plot: odds against the assumed slope of the correction
import sys; H='h'; sys.argv=['x',H]
from odds import *
C=curves(PO,t,20000)[0]; P0=mat(post); k=np.arange(len(t))>1; a=open('pts_all.csv','w'); b=open('pts_no3.csv','w')
for g in np.round(np.arange(-.8,.201,.05),2):
    ss=np.hypot(s,abs(g)*sB); vv=v-g*B; x,y=odds(vv,C,P0,ss)[0],odds(vv[k],C[:,k],P0[k],ss[k])[0]; print('%.2f all %.2f without 2003 %.2f'%(g,x,y)); a.write(f'{g},{x:.3f}\n'); b.write(f'{g},{y:.3f}\n')
