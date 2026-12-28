"""Before against after: light lost per wavelength, dust laws, warm dust, energy budget"""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
rng=np.random.default_rng(3);s=pd.read_csv('spec.csv')
# before: DECam (NSC, AB magnitudes) i z Y, 2MASS J H K, NEOWISE W1 W2 2014-2022
B=[(.784,3631,14.28),(.926,3631,12.83),(1.004,3631,11.93),(1.235,1594,10.247),(1.662,1024,8.949),(2.159,666.7,8.39),(3.35,309.5,8.03),(4.60,171.8,8.01)];L0=np.array([b[0] for b in B]);F0=np.array([b[1]*1e3*10**(-.4*b[2]) for b in B]);f0=lambda l:np.exp(np.interp(np.log(l),np.log(L0),np.log(F0)))
s=s[s.n>5];s['before']=f0(s.lam);s['err']=np.sqrt(1.57*s.sd**2/s.n+s.empty_sd.clip(lower=.25)**2+(.05*s.f)**2);s['left']=s.f/s.before;s['A']=-2.5*np.log10(s.left);s['eA']=1.0857*np.hypot(s.err/s.f,.1);print(s[['lam','n','before','f','err','left','A','eA']].round(3).to_string(index=False))
# ratios at J, H, K against normal dust (CCM Rv 3.1: A_J .282 A_H .190 A_K .114 A_W1 .056 A_W2 .04 per A_V)
g=lambda l:s.iloc[(s.lam-l).abs().argmin()];aj,ah,ak=[g(l) for l in(1.2,1.66,2.2)];print('A_J/A_K = %.2f +- %.2f (normal dust 2.5 to 3), A_H/A_K = %.2f +- %.2f (normal 1.6 to 1.8)'%(aj.A/ak.A,aj.A/ak.A*np.hypot(aj.eA/aj.A,ak.eA/ak.A),ah.A/ak.A,ah.A/ak.A*np.hypot(ah.eA/ah.A,ak.eA/ak.A)))
h=6.626e-34;c=2.998e8;kb=1.381e-23;BB=lambda l,T:(l**-3.)/np.expm1(h*c/(l*1e-6*kb*T))
l,f,e,b=s.lam.values,s.f.values,np.hypot(s.err.values,.1*s.f.values),s.before.values;ext=lambda l:np.where(l<1,(l/1.)**-1.6,l**-1.6)
def go(fn,p0,lo,hi,nm):
    r=min((least_squares(lambda p:(fn(p)-f)/e,q,bounds=(lo,hi),x_scale=np.maximum(np.abs(q),.01)) for q in p0),key=lambda r:r.cost);print('%-52s chi2 %.1f for %d points'%(nm,2*r.cost,len(f)),np.round(r.x,3));return r
go(lambda p:b*10**(-.4*p[0]*ext(l)),[[3.],[8.]],[0],[60],'normal dust only: A at 1 micron')
go(lambda p:b*10**(-.4*p[0]*l**-p[1]),[[3.,.3]],[0,-1],[60,3],'dust with free slope: A, slope')
go(lambda p:b*p[0],[[.05]],[0],[1],'same share at all colours')
r=go(lambda p:b*p[0]+p[1]*BB(l,p[2]*1000)/BB(4.6,p[2]*1000),[[.03,14,.9],[.03,14,.6]],[0,0,.2],[1,60,3],'fixed share + warm dust: share, mJy at 4.6, T/1000 K')
q=go(lambda p:b*(p[0]+(1-p[0])*10**(-.4*p[1]*ext(l))),[[.03,20],[.03,10]],[0,0],[1,99],'fixed share + normal dust: share, A at 1 micron')
P=[]
for _ in range(300):
    ff=f+rng.normal(0,e);z=least_squares(lambda p:(b*p[0]+p[1]*BB(l,p[2]*1000)/BB(4.6,p[2]*1000)-ff)/e,r.x,bounds=([0,0,.2],[1,60,3]));P.append(z.x)
print('  spread of share, light, T:',np.percentile(P,[16,84],axis=0).round(3).tolist())
# energy: before from 0.5 to 30 micron; warm dust all wavelengths
G=np.geomspace(.5,30,3000);fb=np.where(G<=4.6,f0(G),F0[-1]*(G/4.6)**-2);nu=c/(G*1e-6);I=lambda y:abs(np.trapezoid(y,nu))*1e-29;Lb=I(fb);W=np.geomspace(.5,100,4000);nw=c/(W*1e-6);Ld=abs(np.trapezoid(r.x[1]*BB(W,r.x[2]*1000)/BB(4.6,r.x[2]*1000),nw))*1e-29;Ls=I(fb)*r.x[0];print('flux before %.2e W/m2; starlight left %.1f%%; warm dust %.1f%%; sum %.1f%%'%(Lb,100*Ls/Lb,100*Ld/Lb,100*(Ls+Ld)/Lb));print('luminosity before at 6 and 8 kpc (no foreground dust corrected): %s Suns'%[int(Lb*4*np.pi*(d*3.086e19)**2/3.828e26) for d in(6,8)])
ND=[]
for T in(150,200,300,500):
    k=(1-r.x[0]-Ld/Lb)*Lb;sc=k/(abs(np.trapezoid(BB(W,T),nw))*1e-29);ND.append((T,round(float(sc*BB(4.6,T)),2),round(float(sc*BB(3.35,T)),3)))
print('if the missing light came out from a second, cooler dust shell all around: T, mJy at 4.6 and 3.35 micron:',ND)
print('NEOWISE 2023.6 and 2024.2: W1 %.1f %.1f mJy, W2 %.1f %.1f mJy'%(*[309.5e3*10**(-.4*m) for m in(10.711,10.647)],*[171.8e3*10**(-.4*m) for m in(9.952,9.99)]))
# plot: magnitudes lost against wavelength
import json
D=[[.642,round(-2.5*np.log10(.0558/.7266),2)],[.642,round(-2.5*np.log10(.0732/.7266),2)]];gx=np.geomspace(.62,5,60);mod=b=f0(gx)*r.x[0]+r.x[1]*BB(gx,r.x[2]*1000)/BB(4.6,r.x[2]*1000)
json.dump(dict(m=[[round(a,3),round(v,2)] for a,v in zip(s.lam,s.A)],d=D,mod=[[round(a,3),round(float(v),2)] for a,v in zip(gx,-2.5*np.log10(mod/f0(gx)))][3:],nd=[[round(a,3),round(float(v),2)] for a,v in zip(gx,ak.A*(gx/ak.lam)**-1.6) if v<9]),open('plot.json','w'))
for v in(20,):
    a=v*3.156e7*1.5/1.496e8
    for Lsun in(557,990):print('dust thrown out at %d km/s for 1.5 years is %.1f AU away; its temperature there (dark grains, %d Suns) %.0f K'%(v,a,Lsun,278*Lsun**.25/a**.5))
