"""TIC 33065877: the two second eclipses that TESS covered only in part (sectors 87, 109), timed with looser coverage rules, against the turn found without them"""
import re,numpy as np,pandas as pd,sys
src=open('times.py').read().split("if __name__=='__main__':")[0]
src=src.replace("*exp<2*H:continue","*exp<1.1*H:continue").replace("*exp<.4*H or i.sum()*exp<1.8*H:continue","*exp<-1 or i.sum()*exp<1.0*H or o_.sum()*exp<.3*H:continue")
sys.argv=['times.py','g'];exec(src)
from turn import fit,einstein
g=einstein()
for ap in(1.6,2.6):
    for e in cuts(ap):
        if e['w']==2 and e['s'] in(87,109):D=e['D'];H=e['H'];print('aperture',ap,'S%d hours covered: before %.1f, inside %.1f of %.1f, after %.1f'%(e['s'],(D<-1.12*H).sum()*e['exp'],(abs(D)<H).sum()*e['exp'],2*H,(D>1.12*H).sum()*e['exp']))
    d=pd.DataFrame(run(ap),columns='aperture sector which n t late_min err_min depth chi2 exposure_min'.split());b=pd.read_csv('times_g.csv');b=b[b.aperture==ap]
    print(d[['sector','which','n','late_min','err_min','depth','chi2']].round(3).to_string())
    key=set(zip(b.which,b.n));new=np.array([(w,n) not in key for w,n in zip(d.which,d.n)])
    for nm,x in(('as published',b),('with all',d),('with S109 second',d[~new|((d.sector==109)&(d.which==2)).values])):
        p,s,c,n=fit(x.reset_index(drop=True));print('  %-18s %d eclipses turn over Einstein %.3f+-%.3f chi2 %.1f of %d'%(nm,len(x),p[3]/g,s[3]/g,c,n))
