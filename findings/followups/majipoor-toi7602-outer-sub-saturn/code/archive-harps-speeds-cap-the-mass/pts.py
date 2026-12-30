# points of the plot and the next transits
import numpy as np
from ctl import ecurve
from wob import *
B=np.c_[np.ones((n,1)),tr(PI,TI)]; f,p,C,q=fit(B,'corr'); a=open('pts_round.csv','w'); b=open('pts_ecc.csv','w')
from datetime import datetime,timedelta
a.write('period_days,limit_earths\n'); b.write('period_days,limit_earths\n')
for k in range(18,0,-1):
    P=PS/k; L=lambda ec,w:(lambda z:me(max(z[1][2],0)+3*z[2][2,2]**.5,P,ec))(like(q,np.c_[B,ecurve(P,T0,ec,w)],'corr')); r=L(0,0); m=max([r]+[L(ec,w) for ec in(.2,.4,.6) for w in np.linspace(0,2*np.pi,24,endpoint=False)])
    a.write(f'{P:.3f},{r:.1f}\n'); b.write(f'{P:.3f},{m:.1f}\n'); d=datetime(2000,1,1,12)+timedelta(days=2457000+T0+3*PS+PS+P-2451545.0); print('k %2d P %.2f round %.0f worst %.0f Earths; first transit after 5 Feb 2027: %s UTC'%(k,P,r,m,d.strftime('%Y-%m-%d %H:%M')))
