"""Each SOAR night with its own constant shift, and curves for the figure."""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): from orbit2 import *
for n,y,ee in(('published',pv,pe),('re-reduced',v,e)):
    c,s,x=lsq([-c1(t),1.*aug,1.*~aug],y,ee); print(f'{n}, own shift per night: K {c[0]:.0f}±{s[0]:.0f}, mean Aug {c[1]:.0f}±{s[1]:.0f}, Sep {c[2]:.0f}±{s[2]:.0f}, chi2 {x:.1f} for 9 dof')
    for K in(162,203.8):
        d=y+K*c1(t); w=1/ee**2; o=[]
        for q in(aug,~aug): m=(d*w)[q].sum()/w[q].sum(); o+=[round(m,1),round(float(((d-m)**2*w)[q].sum()),1)]
        print(f'   K held at {K}: Aug mean, chi2, Sep mean, chi2 (5 dof each):',o)
    q=aug; r=y[q]-(-71.4-203.8*c1(t[q])); print('   Aug against the SDSS orbit, chi2 %.1f for 6; '%((r/ee[q])**2).sum(),'with 10 km/s added error %.1f'%((r**2/(ee[q]**2+100)).sum()))
f=lambda T:np.round((F0*(T-T0)-PH)%1,4)
np.savetxt('pts_sdss.csv',np.c_[f(ts),vs,es],delimiter=',',header='phase,v,err',comments='',fmt='%.4f'); np.savetxt('pts_new.csv',np.c_[f(t),v,e],delimiter=',',header='phase,v,err',comments='',fmt='%.4f'); np.savetxt('pts_pub.csv',np.c_[f(t),pv,pe],delimiter=',',header='phase,v,err',comments='',fmt='%.4f')
p=np.linspace(0,1,61); np.savetxt('pts_curve.csv',np.c_[p,-71.4-203.8*np.cos(2*np.pi*p)],delimiter=',',header='phase,v',comments='',fmt='%.4f')
