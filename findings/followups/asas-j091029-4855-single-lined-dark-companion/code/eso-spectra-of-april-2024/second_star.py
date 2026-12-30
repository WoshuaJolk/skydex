import numpy as np, measure as M
src=open('measure.py').read().split("if __name__")[0].replace("broad(y0_,30,s['R'],R)","broad(y0_,95,s['R'],R)").replace("os.path.abspath(__file__)","'./measure.py'"); ns={}; exec(src,ns)
P={n:ns['read'](n,'vis') for n in ('hd13','hd15','tau2')}
for t in (.05,.10,.15):
    S=ns['fake']('hd','vis',150,75,8750,lambda l:170+0*l,two=t); print(t,{n:(round(a['at88'],3),'best %.3f'%a['best'],'impossible %.3f'%a['far']) for n in P for a in [ns['second'](S,P[n],ns['speed'](S,n,P[n])[0],75,95.8)]})
