"""Final numbers for the star: companion mass, planted copies with known light, red dwarf beside a white dwarf, other masses of the visible star, points of the plot"""
import real
from real import *
MGT=14.560-.02+5*np.log10((7.8814+.0682)/100)
def dw(m):l=light(m)/10**(-.4*MGT);return l       # share of a red dwarf of m suns in the total light
def host(a):
    m,d,z=a;import bend;bend.PR=(m,.002);c,q=go((np.r_[z[:7],m,z[8]],d,0.,45.,True,False));return m,q[6]
def mass(a):
    s,d,z=a;g=np.random.default_rng(s);r=rs(z,d,0.,45.,full=True);e=dict(d);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(d['sv'],d['jv']);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv;q0=np.array(z);q0[7]=g.normal(*PR);import bend;p=bend.PR;bend.PR=(q0[7],.002)
    try:return go((q0,e,0.,45.,True,False))[1]
    finally:bend.PR=p
if __name__=='__main__':
    d=getd();z=np.load('z.npy');d['ja']=z[-1];z=z[:-1];pc=lambda v,f='%.3f':(f+' ('+f+' to '+f+')')%tuple(np.percentile(v,[50,16,84]))
    for j in np.arange(0,9,.1):
        d['jv']=j
        if (rs(z,d,0.,45.,full=True)[1]**2).sum()<=len(d['v'])-2:break
    import sys
    with Pool(9) as p:
        c,z=go((z,d,0.,45.,True,False));B=np.array(p.map(mass,[(s,d,z) for s in range(108)],chunksize=3));print('extra noise %.3f mas %.1f km/s | companion if dark'%(d['ja'],j),pc(B[:,6]),'best %.3f | period (years)'%z[6],pc(np.exp(B[:,0])),'e',pc(B[:,1]),'tilt',pc(np.degrees(np.arccos(B[:,5])),'%.2f'),'K %.1f'%rs(z,d,0.,45.,full=True)[5]);np.save('zf.npy',np.r_[z,d['ja'],j])
        print('visible star: companion',' '.join('%.2f: %.3f;'%q for q in p.map(host,[(m,d,z) for m in(.40,.435,.45,.463,.50)])))
        ms=(.08,.1,.12,.15,.18,.22,.27);print('light share of a red dwarf (all light M_G %.2f):'%MGT,' '.join('%.2f: %.3f;'%(m,dw(m)) for m in ms))
        for s in(45.,60.):
            Z=p.map(go,[(z,d,dw(m),s,True,False) for m in ms],chunksize=1);print('image width',s,'white dwarf + red dwarf:',' '.join('%.2f+%.2f: %+.1f;'%(q[1][6]-m,m,q[0]-c) for m,q in zip(ms,Z)))
    import csv
    Fs2=np.arange(0,.1501,.005)
    with Pool(9) as p:
        for s in(45,60):R=p.map(go,[(z,d,F,float(s),True,False) for F in Fs2],chunksize=2);csv.writer(open(f'pts_{s}.csv','w')).writerows([('share','cost')]+[(round(F,3),round(q[0]-R[0][0],2)) for F,q in zip(Fs2,R)])
        R=p.map(go,[(z,d,F,45.,True,True) for F in Fs2],chunksize=2);csv.writer(open('pts_plain.csv','w')).writerows([('share','cost')]+[(round(F,3),round(q[0]-R[0][0],2)) for F,q in zip(Fs2,R)])
