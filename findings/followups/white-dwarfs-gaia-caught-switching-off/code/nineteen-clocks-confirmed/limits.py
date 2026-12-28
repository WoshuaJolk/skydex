"""Light left in two colours, limits on the hidden bodies, gravitational waves, disc speed of the 84-minute pair.

For reading: these are the working scripts, joined in one file. They need the downloaded images, spectra and
light curves, which are too large to keep here. check.py runs on the tables beside it.
"""

# ----- colour.py
# Test 4: ATLAS light left in full eclipse, cyan and orange filters apart
import sys;sys.path.insert(0,'.');sys.path.insert(0,'work');import os,json,numpy as np
from timing import *;from scipy.optimize import nnls
def go(s):
    P,T,D,h,lo=shape(s);j=json.load(open(f'work/t2_{s}.json'));P=j['period_h']*3600;T=j['t0_bmjd']*86400
    if os.path.exists(f'work/sh_{s}.json'):k=json.load(open(f'work/sh_{s}.json'));D=k['D'][2];h=k['h'][2]
    a=light(s);x=((a.bmjd.values*86400-T)/P+.5)%1*P-P/2;v=efit.smear(x,D,h,30.,efit.CV);o={}
    for f in 'co':
        k=(a.fil.values==f)&(abs(x)<P*.2);r=a.r.values[k];e=a.re.values[k];V=v[k];w=1/e**2
        def sol(w):
            M=np.stack([V,1-V]);return np.linalg.solve((M*w)@M.T,(M*w)@r)
        z=sol(w);rng=np.random.default_rng(1);B=[]
        for _ in range(400):
            m=np.bincount(rng.integers(0,len(r),len(r)),minlength=len(r))
            try:q=sol(w*m);B.append(q[1]/q[0])
            except np.linalg.LinAlgError:pass
        lk=np.sqrt(1/(w*(1-V)**2).sum())/z[0];o[f]=(z[1]/z[0],max(np.std(B),lk),int((V<.5).sum()))
    c,q=o['c'],o['o'];sg=(q[0]-c[0])/np.hypot(c[1],q[1]);print(s,'light left cyan %.3f+-%.3f (%d)  orange %.3f+-%.3f (%d)  difference %.1f sigma'%(*c,*q,sg),flush=True);return dict(star=str(s),cyan=c,orange=q,sigma=sg)
if __name__=='__main__':json.dump([go(int(s)) for s in sys.argv[1:]],open('work/colour.json','w'),indent=1)

# ----- geom.py
# Tests 3 and 4: limits from eclipse length and crossing time, and gravitational waves
import sys,json,os;sys.path.insert(0,'.');sys.path.insert(0,'work');import numpy as np
from scipy.optimize import brentq
from test1 import PUB
G=6.674e-11;Ms=1.989e30;Rs=6.957e8;c=2.998e8;pc=3.0857e16
def l1(q):    # distance of L1 from the white dwarf, q=M2/M1, separation 1
    m=q/(1+q);return brentq(lambda x:-(1-m)/x**2+m/(1-x)**2+(x-m),1e-3,1-1e-6)
def pot(x,y,z,q):
    m=q/(1+q);return -(1-m)/np.sqrt(x*x+y*y+z*z)-m/np.sqrt((x-1)**2+y*y+z*z)-.5*((x-m)**2+y*y)
def hidden(q,i,ph):   # is the white dwarf's centre behind the Roche-filling star?
    L=l1(q);p0=pot(L,0,0,q);s=np.linspace(max(.3,L),2.0,1500);n=(np.sin(i)*np.cos(ph),-np.sin(i)*np.sin(ph),np.cos(i));x,y,z=[s*k for k in n];k=(x>L)&((x-1)**2+y*y+z*z<(1.0*(1-L)*1.05)**2);return (pot(x,y,z,q)[k]<p0).any()
def half(q,i):        # half length of the eclipse in orbits
    if not hidden(q,i,0):return 0.
    a,b=0.,.12
    for _ in range(22):
        m=(a+b)/2
        if hidden(q,i,2*np.pi*m):a=m
        else:b=m
    return a
def qmin(ph):
    if half(5e-4,np.pi/2)>ph:return np.log(5e-4)
    return brentq(lambda lq:half(np.exp(lq),np.pi/2)-ph,np.log(5e-4),np.log(2),xtol=1e-3)
def Rwd(M,T=0):   # Eggleton zero-temperature radius, 6 percent more for a warm hydrogen skin
    x=(M/1.44)**(2/3);return .0114*np.sqrt(1/x-x)*(1+3.5*(M/.00057)**(-2/3)+.00057/M)**(-2/3)*1.06*Rs
def sep(M,P):return (G*M*Ms*P**2/4/np.pi**2)**(1/3)
def Sn(f,T=4):    # Robson, Cornish, Liu 2019, sky averaged, 4 years of galactic noise
    L=2.5e9;fs=19.09e-3;Po=(1.5e-11)**2*(1+(2e-3/f)**4);Pa=(3e-15)**2*(1+(.4e-3/f)**2)*(1+(f/8e-3)**4);x=10/3/L**2*(Po+2*(1+np.cos(f/fs)**2)*Pa/(2*np.pi*f)**4)*(1+.6*(f/fs)**2)
    a,b,k,g,fk=.138,-221,521,1680,.00113;return x+9e-45*f**(-7/3)*np.exp(-f**a+b*f*np.sin(k*f))*(1+np.tanh(g*(fk-f)))
def snr(M1,M2,P,d,mu2=0.,T=4*3.156e7):
    Mc=(M1*M2)**.6/(M1+M2)**.2;f=2/P;h=4*(G*Mc*Ms)**(5/3)*(np.pi*f)**(2/3)/c**4/d;return h,np.sqrt(h*h*T*(((1+mu2)/2)**2+mu2)/Sn(f))
def pdotgr(M1,M2,P):Mc=(M1*M2)**.6/(M1+M2)**.2;return -192*np.pi/5*(2*np.pi*G*Mc*Ms/c**3/P)**(5/3)
if __name__=='__main__':
    O={}
    EX={2385330827954851840:3.28,5601071149978145792:1.48,5822429297667454720:1.0,1831493390690161536:2.05,4978552130464190976:2.116,6132691069323722112:2.13}
    for s in list(PUB)+list(EX):
        p=f'work/sh_{s}.json' if os.path.exists(f'work/sh_{s}.json') else f'work/ef_{s}.json'
        if os.path.exists(p):j=json.load(open(p));P,D,h=j['P_h']*3600,j['D'],j['h'];D=(D[2],D[0],D[4]);h=(h[2],h[0],h[4])
        else:
            x=PUB[s];P=x['period_h']*3600;D=(x['half_duration_s'],*x['half_duration_95']);h=(x['half_crossing_s'],*x['half_crossing_95'])
        d=1000/PUB[s]['parallax_mas'] if s in PUB else (1000/EX[s] if EX[s] else None)
        q=[qmin(v/P) for v in D];q=np.exp(q);a=sep(.7,P);R2=np.sin(2*np.pi*D[0]/P)*a/Rs;v=2*np.pi*a/P
        # lowest white dwarf mass: its radius cannot exceed speed x crossing time
        def mlow(hh):
            f=lambda M:Rwd(M)-2*np.pi*sep(M*1.08,P)/P*hh
            return brentq(f,.12,1.4) if f(.12)>0>f(1.4) else (.12 if f(.12)<=0 else 1.4)
        ml=[mlow(x) for x in (h[0],h[2],h[1])];rho=107*(P/3600)**-2
        O[s]=dict(P_min=P/60,q_min=float(q[0]),q_min95=[float(q[1]),float(q[2])],M2_min_if_Roche=[float(.6*q[0]),float(.8*q[0])],R2_min=float(R2),roche_density=rho,Rwd_max_earth=float(v*h[0]/6.371e6),M1_min=ml[0],M1_min_95=ml[1]);
        if d and P<7200:O[s]['gw_f_mHz']=2000/P
        print(s,'P %.2f min  q_min %.4f (%.4f-%.4f)  R2>%.3f Rsun  Roche density %.0f g/cc  Rwd<%.2f Rearth  M1>%.2f (95%%: >%.2f)'%(P/60,*q,R2,rho,v*h[0]/6.371e6,ml[0],ml[1]))
    json.dump(O,open('work/geom.json','w'),indent=1)
    s=4909542996837627648;P=PUB[s]['period_h']*3600
    print('\n45.56-minute pair, seen almost edge-on')
    for M1,M2 in ((.5,.0037),(.7,.0075),(.7,.02),(.8,.03),(1.0,.05),(1.2,.1)):
        for dd in (370,):
            h,z=snr(M1,M2,P,dd*pc);print('  M1 %.2f M2 %.4f: strain %.1e  LISA 4-yr S/N %.2f  period change from waves %.1e'%(M1,M2,h,z,pdotgr(M1,M2,P)),'tilt', end=' ')
            try:
                f=lambda i:half(M2/M1,np.radians(i))-39/P;print('%.1f'%brentq(f,60,90,xtol=.02))
            except Exception:print('none')
    s=6354142194442055680;P=PUB[s]['period_h']*3600
    for M1,M2 in ((.6,.05),(.6,.6)):print('71-minute pair M1 %.1f M2 %.2f: strain %.1e S/N %.2f Pdot %.1e'%(M1,M2,*snr(M1,M2,P,526*pc),pdotgr(M1,M2,P)))

# ----- disc3803.py
# 84-minute pair: speed of the outer disc from the double peak of H-alpha (DESI DR1 spectrum 39627769390304554)
import numpy as np;from scipy.optimize import curve_fit
z=np.load('desi_3803.npz');w=z['Rw'];f=z['Rf'];iv=z['Rv'];v=(w/6562.79-1)*299792.458-0;k=(abs(v)<5500)&(iv>0);v=v[k];f=f[k];e=iv[k]**-.5   # wavelengths are vacuum: line at 6564.61
v=(w[k]/6564.61-1)*299792.458
def m(v,c,b,g,s,A,B,sg,p):   # two equal-width peaks on a slope; broad base
    return c+b*v/1e3+A*np.exp(-.5*((v-g+s)/sg)**2)+B*np.exp(-.5*((v-g-s)/sg)**2)+p*np.exp(-.5*((v-g)/1100)**2)
q,C=curve_fit(m,v,f,[2.5,0,0,650,4,4,250,1],sigma=e);r=(f-m(v,*q))/e;n=np.sqrt(max(1,(r**2).sum()/(len(v)-8)));print('centre %.0f+-%.0f  half peak separation %.0f+-%.0f km/s  width %.0f'%(q[2],C[2,2]**.5*n,abs(q[3]),C[3,3]**.5*n,q[6]),'chi2/n %.2f'%n**2)
G=6.674e-11;Ms=1.989e30;P=84.0608208*60;V=abs(q[3])*1e3;eV=C[3,3]**.5*n*1e3
for M in (.4,.6,.8,1.,1.2):
    a=(G*M*1.06*Ms*P*P/4/np.pi**2)**(1/3);print('M1 %.1f: outer edge %.2f of the separation (%.2f R_sun)'%(M,G*M*Ms/V**2/a,G*M*Ms/V**2/6.957e8))
for rm in (.45,.5):   # largest disc the companion's tides allow, q 0.03 to 0.1
    f_=lambda V:((V*V*rm)**3*(1.06*P*P/4/np.pi**2)/(G*G)/Ms**2)**.5;print('edge at %.2f a: M1 = %.2f (%.2f-%.2f)'%(rm,f_(V),f_(V-2*eV),f_(V+2*eV)))
