"""Reads the results of pop.py"""
import csv,numpy as np
for f,n in(('ctl_res.csv','single stars'),('ctl_noise.csv','single stars with 30 uas of noise added'),('be_res.csv','other Be stars')):
    try:R=list(csv.DictReader(open(f)))
    except FileNotFoundError:continue
    c=lambda k:np.array([float(r[k]) for r in R]);m=len(R);print('##',n,m,'passes median %d'%np.median(c('n')))
    for k,v,t in(('gainC',24.3,'gain with the shape SALT+C12'),('gainM',23.0,'gain with the shape SALT+M18'),('at317',27.0,'circular gain near 311-317 d'),('blind',27.0,'best circular gain at any period 40-2500 d')):x=c(k);print('  %-45s HD 259440 %.1f | median %.1f, 95%% %.1f, max %.1f; as high %d'%(t,v,np.median(x),np.percentile(x,95),x.max(),(x>=v).sum()))
    z=(c('blind')>=27)&(abs(c('blindP')-317)<15);print('  best period at 302-332 d with that gain:',z.sum(),'| noise median %.0f uas (HD 259440 30)'%np.median(c('noiseC')),'| size without orbit planted: median %.0f, 84%% %.0f, 95%% %.0f uas'%tuple(np.percentile(c('sizeC'),[50,84,95])))
    if 1:
        for s,a0,p3,l in(('C',95,(20.1,98.4),'SALT+C12'),('M',162,(.6,6.7),'SALT+M18')):
            for w,h in(('14','1.4'),('30','3')):print('  planted %s suns, %s: size %.0f (16-84%% %.0f to %.0f) uas; as small as %d: %.0f%%; best mass with K: median %.1f, at 2.5 or more %.0f%%; 3 suns rejected as well as in HD 259440 (without / with K %.1f / %.1f): %.0f%% / %.0f%%; rejected by 4: %.0f%% / %.0f%%'%((h,l)+tuple(np.percentile(c(f'ps{w}{s}'),[50,16,84]))+(a0,100*np.mean(c(f'ps{w}{s}')<=a0),np.median(c(f'pm{w}{s}')),100*np.mean(c(f'pm{w}{s}')>=2.5))+p3+(100*np.mean(c(f'p3{w}{s}')>=p3[0]),100*np.mean(c(f'pk3{w}{s}')>=p3[1]),100*np.mean(c(f'p3{w}{s}')>4),100*np.mean(c(f'pk3{w}{s}')>4))))
    q=c('noiseC')<=45;print('  calm ones (noise up to 45 uas): %d; gain as high as HD 259440: C12 shape %d, M18 shape %d, circular %d; planted 3 suns, size as small as 95: %d; 3 suns with K rejected by 4: C12 %d, M18 %d'%(q.sum(),(c('gainC')[q]>=24.3).sum(),(c('gainM')[q]>=23).sum(),(c('at317')[q]>=27).sum(),(c('ps30C')[q]<=95).sum(),(c('pk330C')[q]>4).sum(),(c('pk330M')[q]>4).sum()))
    b=c('blindP');print('  of the stars with a best circular gain of 27: periods',np.sort(b[c('blind')>=27]).round().astype(int))
