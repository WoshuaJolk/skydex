# sizes: red dwarf mass and radius (Mann 2019, 2015 from Ks), smallest companion, orbit, white dwarf radius (Nauenberg), lensing
import numpy as np
S={'J0037':(9.220,40.534517),'J2150':(9.117,25.838069),'J0925':(10.073,26.268199)}
def star(n):
    k,p=S[n]; mk=k+5*np.log10(p/100); m=10**sum(c*(mk-7.5)**i for i,c in enumerate((-0.642,-0.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4))); return m,1.9515-.3520*mk+.01680*mk**2
def geo(n,o,inc=90.,rf=1.):
    m1,R=star(n); R*=rf; f=1.0361e-7*o['K']**3*o['P']/np.sin(np.radians(inc))**3; m2=.5
    for _ in range(300): m2=(f*(m1+m2)**2)**(1/3)
    a=((m1+m2)*(o['P']/365.25)**2)**(1/3)*215.03; x=min(m2,1.4)/1.44; rw=.0114*np.sqrt(max(x**(-2/3)-x**(2/3),1e-4)); re2=4*1.4766*m2*a/695700  # 4GM/c^2 * a, in solar radii^2
    return dict(m1=m1,R=R,m2=m2,a=a,rw=rw,k2=rw**2/R**2,lens=2*re2/R**2,net=(rw**2-2*re2)/R**2,imin=np.degrees(np.arccos(R/a)),dur=o['P']/np.pi*np.arcsin(R/a))
if __name__=='__main__':
    import json
    o=json.load(open('rv.json'))
    for n in S: print(n,{k:round(float(v),5) for k,v in geo(n,o[n]).items()})
