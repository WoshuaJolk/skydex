"""How far do the sector delays depend on the light curve used? Then the size of the delay with that scatter as error"""
import sys,pull
from pull import *
from astropy.io import fits
for kind in('main','alt','tars'):
    try:_,d=times(kind)
    except Exception as x:print(kind,repr(x)[:100]);continue
for fl in(.25,.6,1.,1.5):
    for nm,DD in(('SPOC',D),('TARS',times('tars')[1]),('QLP',Dalt)):
        m=M_(o0,DD,fl=fl);n=m.fit('').fun;p=m.fit('',A=-3.44,B=1).fun;a=m.fit('A',A=-3.4,B=1);m.B0=1;print('extra error %.2f min %s: gain of fixed prediction %.0f; size %.1f +- %.1f'%(fl,nm,n-p,a.x[2],err(m,'A',a,2)),flush=True)
