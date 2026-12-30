import numpy as np, li
S={i:li.read(i) for i in('3107103','3107546','3107545')}; V={'3107545':2.,'3107103':-10.,'3107546':-10.}
def plant(O,v,L,mA,fw=.35):
    out=[]
    for w,s,e in O: d=(mA/1e3)/(fw*1.0645)*np.exp(-4*np.log(2)*((w-L*(1+v/li.C))/fw)**2); out.append((w,s*(1-d),e))
    return out
for i in S:
    v=V[i]; print(i,'GAIA_4404' if i!='3107545' else 'GAIA_1227')
    for n,L,h in(('Ca 6717.68',6717.681,.4),('Fe 6705.10',6705.102,.3),('Li 6707.84',6707.84,.35),('K 7698.96',7698.965,.8)): a,b=li.ew(S[i],v,L,h,3); print('  %-11s %6.0f +- %.0f mA'%(n,a,b))
    for h in(1.5,3.): a,b=li.ew(S[i],v,6562.80,h,6); print('  H-alpha within %.1f: %.2f +- %.2f angstrom (plus: absorption)'%(h,a/1e3,b/1e3))
    a0=li.ew(S[i],v,6707.84,.35,3)[0]; print('  planted lithium 50, 100 mA gives',[round(li.ew(plant(S[i],v,6707.84,m),v,6707.84,.35,3)[0]-a0) for m in(50,100)])
    # empty comparison: the same width at places without strong lines nearby
    q=[li.ew(S[i],v,L,.35,3)[0] for L in np.arange(6690,6735,.7) if min(abs(L-6717.68),abs(L-6705.1),abs(L-6707.84))>1.1]; print('  same window elsewhere (6690 to 6735): median %.0f, middle half %.0f to %.0f, highest %.0f'%(np.median(q),*np.percentile(q,[25,75]),max(q)))
    w,s,e=li.part(S[i],6700,6716); s=s/np.median(s); x=w/(1+v/li.C); print('  spectrum near lithium:',' '.join('%.1f:%.2f'%(a,np.mean(s[(x>=a)&(x<a+.2)])) for a in np.arange(6706.6,6709.2,.2)))
    w,s,e=li.part(S[i],6550,6576); x=w/(1+v/li.C); s=s/np.median(s[abs(x-6562.8)>5]); print('  spectrum near H-alpha:',' '.join('%.1f:%.2f'%(a,np.mean(s[(x>=a)&(x<a+.4)])) for a in np.arange(6560.4,6565.6,.4)))
