"""Are the two halves of the passes too far apart? And the mass with the 1991-2016 motion as an extra measurement. Masses of the giant. Points of the plot."""
from ctl import *
import hip
def half(a):
    s,h=a;d=ld(I);r=speeds();d['ja']=.05;noise(q0,d,r);a_=parts(q0,d,r);g=np.random.default_rng(s);sa=np.hypot(d['s'],d['ja']);sv=np.hypot(r['s'],r['j'][r['g']]);d['y']=d['y']-a_[0]*sa+g.normal(0,1,len(sa))*sa;r['v']=r['v']-a_[1]*sv+g.normal(0,1,len(sv))*sv;m=d['t']<0 if h==0 else d['t']>=0
    for k in('t','psi','y','s','f'):d[k]=d[k][m]
    c,q=fit(q0,d,r);return m2(q[6],np.exp(q[0]),1.6)
def hgfit(a):
    s,use,sg=a;d=ld(I);r=speeds();d['ja']=.05;noise(q0,d,r);obs=np.array([hip.g('pmRAhg'),hip.g('pmDEhg')])
    if s is not None:
        a_=parts(q0,d,r);g=np.random.default_rng(s);sa=np.hypot(d['s'],d['ja']);sv=np.hypot(r['s'],r['j'][r['g']]);d['y']=d['y']-a_[0]*sa+g.normal(0,1,len(sa))*sa;r['v']=r['v']-a_[1]*sv+g.normal(0,1,len(sv))*sv;obs=hip.pred(q0,ld(I)|{'ja':d['ja']},speeds())[0]+g.normal(0,sg,2)
    def f(x):p=parts(x,d,r);return np.r_[p[0],p[1],(hip.pred(x,d,r)[0]-obs)/sg if use else []]
    z=least_squares(f,np.clip(q0,LO+1e-7,HI-1e-7),bounds=(LO,HI),x_scale=SC,max_nfev=25);q=z.x;return 2*z.cost,np.exp(q[0]),q[6]*q[7],q[7],m2(q[6],np.exp(q[0]),1.6)
if __name__=='__main__':
    with Pool(9) as p:
        A=np.array(p.map(half,[(s,0) for s in range(72)],chunksize=2));B=np.array(p.map(half,[(s,1) for s in range(72)],chunksize=2));print('planted halves: first %.2f +- %.2f, second %.2f +- %.2f; difference %.2f +- %.2f, as large as 0.28 in %.0f%%'%(A.mean(),A.std(),B.mean(),B.std(),(B-A).mean(),(B-A).std(),100*np.mean(abs(B-A)>.279)))
        for sg in(.03,.06,.1):print('with the 1991-2016 motion, error %.2f: chi2 %.1f P %.2f orbit %.3f parallax %.3f neutron star %.3f'%((sg,)+hgfit((None,True,sg))))
        C=np.array(p.map(hgfit,[(s,True,.06) for s in range(45)],chunksize=1));print('its error from planted copies %.3f'%C[:,4].std())
    P=np.exp(q0[0]);M=np.arange(1.,2.21,.1);print('giant: neutron star',' '.join('%.1f: %.3f;'%(m,m2(q0[6],P,m)) for m in M));csv.writer(open('pts_line.csv','w')).writerows([('giant','ns')]+[(round(m,2),round(m2(q0[6],P,m),3)) for m in M]);csv.writer(open('pts_entry.csv','w')).writerows([('giant','ns'),(1.4,1.46),(1.6,1.56),(1.8,1.65)])
    O=[l.split('mass ')[1] for l in open('ctl.txt') if ' own parallax' in l];csv.writer(open('pts_ctl.csv','w')).writerows([('giant','ns')]+[(1.6,float(x)) for x in O if float(x)<2.5])
