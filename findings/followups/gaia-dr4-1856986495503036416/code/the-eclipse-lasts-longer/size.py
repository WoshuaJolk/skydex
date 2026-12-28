"""Size of the orbit and the smallest eccentricity that lets two dwarfs make so long an eclipse"""
import numpy as np
P=759.66;R=6.957e5
for M in(1.2,1.5,2.0):
    a=(M*(P/365.25)**2)**(1/3)*1.496e8;v=2*np.pi*a/(P*86400)
    print('total mass %.1f: circular speed %.1f km/s; smallest R1+R2 for a length of 1.3 d: %.1f, for 1.75 d: %.1f Rsun'%(M,v,*[v*L*86400/2/R for L in(1.3,1.75)]))
    for s in(1.3,1.6,1.9):
        f=s*R/(1.75*43200)/v;e=(1-f*f)/(1+f*f);print('   R1+R2 %.1f: speed %.1f km/s, e at least %.2f; opposite eclipse %.2f d long'%(s,f*v,e,1.75*(1-e)/(1+e)))
for w,A in((1.12,.42),(1.12,.8),(1.17,.42)):
    MG=16.49-5*np.log10(100/w)-A
    for T,BC in((4350,-.45),(4980,-.2)):
        L=10**(-.4*(MG+BC-4.74));print('parallax %.2f A_G %.2f T %d: M_G %.2f, radius of one star with all the light %.2f Rsun'%(w,A,T,MG,L**.5*(5772/T)**2))
