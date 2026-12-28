"""Which companions fit the sky orbit, the speeds and the light? Gaia DR4 orbit with the parallax offset"""
import numpy as np
E=[l.split() for l in open('eem.txt') if l[:1] in 'FGKM' and len(l.split())>30];hd=next(l for l in open('eem.txt') if l.startswith('#SpT')).split();iM,iG=hd.index('Msun'),hd.index('M_G');T=np.array(sorted({(float(e[iM]),float(e[iG])) for e in E if e[iM][0].isdigit() and e[iG][0].isdigit()}));MG=lambda m:np.interp(m,T[:,0],T[:,1])
px=1.3295+.0632;a0,e0=1.7189/px,1.7189/px*np.hypot(.0589/1.7189,.0117/px);P=1031.24/365.25;a1=20.27*1024.06*86400*np.sqrt(1-.7023**2)/(2*np.pi)/1.495979e8;e1=a1*np.sqrt((2.63/20.27)**2+(.7023*.0263/(1-.7023**2))**2);Mg=13.151-.44+5*np.log10(px/100)
print('sky orbit %.3f +- %.3f au, from speeds %.2f +- %.2f au, absolute G %.2f'%(a0,e0,a1,e1,Mg));L=lambda m:10**(-.4*(MG(m)-Mg));m1=np.linspace(.9,1.25,71)
def c2(x,l):
    a=((m1+x)*P*P)**(1/3);return (((a*(x/(m1+x)-l/(1+l))-a0)/e0)**2+((a*x/(m1+x)-a1)/e1)**2+((m1-1.06)/.08)**2).min()
g=np.arange(.2,1.41,.02)
for nm,f in(('one dark body',lambda m:c2(m,0)),('one normal star',lambda m:c2(m,L(m))),('red dwarf 0.38 + white dwarf',lambda m:c2(.38+m,L(.38))),('red dwarf 0.38 + normal star',lambda m:c2(.38+m,L(.38)+L(m))),('two equal normal stars',lambda m:c2(2*m,2*L(m)))):
    v=np.array([f(m) for m in g]);j=v.argmin();k=g[v<v[j]+2.71];print('%-32s best chi2 %.1f at %.2f Suns; 90%% range %.2f to %.2f'%(nm,v[j],g[j],k[0],k[-1]))
print('light of a red dwarf of 0.38: %.4f, of normal stars of 0.6, 0.7, 0.8, 0.9: %s'%(L(.38),np.round(L(np.array([.6,.7,.8,.9])),3)))
