import io,contextlib,sys,numpy as np
sys.argv=['x','ours']
with contextlib.redirect_stdout(io.StringIO()): import pat as P
D=P.ours(); e=np.hypot(D[:,2],4)/1440; c0=np.polyfit(P.n,D[:,1],1); yr=lambda n:2000+(3033.411+P.P0*n+2457000-2451544.5)/365.25
R=[]
for n,t,s in zip(P.n,D[:,1],D[:,2]): R.append((yr(n),(t-3033.411-P.P0*n)*1440,s))
open('pts_t.csv','w').write('year,minutes,err\n'+''.join('%.3f,%.1f,%.1f\n'%r for r in R))
for Pm in(1070,1358,1581):
    B=lambda n:np.column_stack([np.ones(len(n)),n,np.sin(2*np.pi*P.P0/Pm*n),np.cos(2*np.pi*P.P0/Pm*n)]); c=np.linalg.lstsq(B(P.n)/e[:,None],D[:,1]/e,rcond=None)[0]; m=np.arange(-96,104,1.); open('c_%d.csv'%Pm,'w').write('year,minutes\n'+''.join('%.3f,%.1f\n'%(yr(a),b) for a,b in zip(m,(B(m)@c-3033.411-P.P0*m)*1440)))
