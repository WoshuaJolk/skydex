"""Timing of the eclipse, shape of the bright middle, colour of the dark phase, neighbours on the same nights; plot"""
import json,numpy as np,pandas as pd
from astropy.time import Time
iso=lambda t:Time(t,format='mjd').iso[:10]
c=pd.read_csv('curve.csv');r=c[c.band=='zr'].sort_values('mjd');rng=np.random.default_rng(3)
# half light on the fall: straight line through the nights 58580-58680; on the rise: only a bracket
q=r[r.mjd.between(58580,58665)];F=lambda q:(lambda p:(.5-p[1])/p[0])(np.polyfit(q.mjd-58600,q.light,1))+58600
h=F(q);b=[F(q.sample(len(q),replace=True,random_state=i)) for i in range(400)];lo=r[(r.mjd<60300)&(r.mjd>60200)].mjd.max();hi=r[r.mjd>60300].mjd.min()
print('half light on the fall: %s +- %.0f d; on the rise between %s and %s'%(iso(h),np.nanstd(b),iso(lo),iso(hi)));m0,m1=(h+lo)/2,(h+hi)/2;print('middle of the eclipse: between %s and %s (MJD %.0f to %.0f)'%(iso(m0),iso(m1),m0,m1),'time between the half-light points %.2f to %.2f yr'%((lo-h)/365.25,(hi-h)/365.25))
# dip in the bright middle: parabola through the nights 59472-59482 with equal weights
q=r[r.mjd.between(59472,59482)];G=lambda y:(lambda p:-p[1]/2/p[0])(np.polyfit(q.mjd-59477,y,2,w=1/np.hypot(q.err,.04)))+59477;d=G(q.light);e=[G(q.light+rng.normal(0,np.hypot(q.err,.04))) for _ in range(500)];print('centre of the dip %.1f +- %.1f (%s), %d nights, lowest %.2f'%(d,np.std(e),iso(d),len(q),q.light.min()));print('peaks measured on %s and %s, middle %s'%(iso(59466.15),iso(59488.17),iso((59466.15+59488.17)/2)))
# fastest change, also from the ZTF catalogue
z=pd.read_csv('ztf.csv');z=z[(z.filtercode=='zr')&z.mjd.between(59460,59495)];N=pd.read_csv('ztf.csv').query('filtercode=="zr" and mjd>60460').mag.median();k=10**(-.4*22/2.5*0);z['light']=10**(-.4*(z.mag-N));print('ZTF catalogue (with neighbour), light:',[(round(a,2),int(f),round(l,2)) for a,f,l in z.sort_values('mjd')[['mjd','field','light']].values])
a,b_=r[r.mjd.between(59488,59489)].iloc[0],r[r.mjd.between(59489,59490)].iloc[0];s=(a.light-b_.light)/(b_.mjd-a.mjd);se=np.hypot(a.err,b_.err);print('fastest change %.2f +- %.2f of normal light per day -> star crosses its own width in at most about %.1f days (4/pi / rate); eclipse length / that = %.0f star widths'%(s,se,4/np.pi/s,(hi-h)/(4/np.pi/s)))
# colour of the dark phase two ways
O=json.load(open('two.json'));S=lambda b:[x for x in O if x['b']==b]
for x in O:x['s']=1
for b in('zr','zi'):
    o=S(b);ids=[k for k in o[0]['ref'] if sum(k in x['ref'] for x in o)>.7*len(o)];med={k:np.median([x['ref'][k] for x in o if k in x['ref']]) for k in ids}
    for x in o:x['s']=np.median([x['ref'][k]/med[k] for k in ids if k in x['ref']])
D={}
for b in('zr','zi'):
    n=[x for x in S(b) if x['ph']=='after'];k=[x for x in S(b) if x['ph']=='dark1' and 58900<x['mjd']<59200];A=lambda o,g:np.array([g(x)/x['s'] for x in o])
    for nm,g in(('A',lambda x:x['A']),('one',lambda x:x['one'])):
        f0=np.median(A(n,g));fd=A(k,g)/f0
        if nm=='one':fb={'zr':.0547,'zi':.057}[b];fd=(fd-fb)/(1-fb)
        D[b,nm]=(np.median(fd),1.25*np.std(fd,ddof=1)/len(fd)**.5,len(fd))
for nm in('A','one'):
    r_,i_=D['zr',nm],D['zi',nm];M=lambda v:-2.5*np.log10(v);d1=1.0857*r_[1]/r_[0];d2=1.0857*i_[1]/i_[0];R=M(r_[0])/M(i_[0]);print('2020, method',nm,': r light %.3f+-%.3f (%d), i light %.3f+-%.3f (%d); fade r %.2f+-%.2f mag, i %.2f+-%.2f mag, ratio %.2f+-%.2f'%(*r_,*i_,M(r_[0]),d1,M(i_[0]),d2,R,R*np.hypot(d1/M(r_[0]),d2/M(i_[0]))))
from math import log10
# dust law, CCM89 optical
def ccm(l,Rv):
    y=1/l-1.82;a=1+.17699*y-.50447*y**2-.02427*y**3+.72085*y**4+.01979*y**5-.7753*y**6+.32999*y**7;b=1.41338*y+2.28305*y**2+1.07233*y**3-5.38434*y**4-.62251*y**5+5.3026*y**6-2.09002*y**7;return a+b/Rv
print('normal dust r/i: Rv 3.1 %.2f, Rv 5.5 %.2f'%(ccm(.645,3.1)/ccm(.785,3.1),ccm(.645,5.5)/ccm(.785,5.5)))
# neighbours on the nights of the bright middle
A=json.load(open('two_all.json'));A=[x for x in A if x['b']=='zr'];ids=[k for k in {k for x in A for k in x['ref']} if sum(k in x['ref'] for x in A)>.6*len(A)];med={k:np.median([x['ref'][k] for x in A if k in x['ref']]) for k in ids};C={}
for x in A:
    x['s']=np.median([x['ref'][k]/med[k] for k in ids if k in x['ref']])
    for k,v in x['ctl'].items():C.setdefault(k,[]).append((x['mjd'],sum(v)/x['s']))
o=[]
for k,v in C.items():
    v=np.array(v)
    if len(v)<150:continue
    m=np.median(v[:,1]);w=v[(v[:,0]>59465)&(v[:,0]<59492),1]/m;o.append((w.min(),w.max(),len(w)))
o=np.array(o);print(len(o),'neighbours on the %d nights of the bright middle: lowest %.2f, highest %.2f; %d of them stay between 0.8 and 1.2; typical range %.2f to %.2f'%(o[:,2].max(),o[:,0].min(),o[:,1].max(),((o[:,0]>.8)&(o[:,1]<1.2)).sum(),*np.median(o[:,:2],0)))
P=lambda q:[[round(2000+(a-51544.5)/365.25,4),round(b,3)] for a,b in zip(q.mjd,q.light)]
g=pd.read_csv('e_gaia.csv');json.dump(dict(r=P(r),i=P(c[c.band=='zi']),gaia=[[round(2000+(a-51544.5)/365.25,4),round(10**(-.4*(b-17.83)),3)] for a,b in g[['mjd','g_mag']].values if a>57800],ps=[]),open('plot.json','w'))
