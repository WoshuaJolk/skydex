"""Star 2: published 369 d orbit varied within its errors (independent draws, 1.0 and 1.5 times the errors). Lowest cost of the demanded wobble; and smallest part of the wobble the sky allows."""
from star2 import *
o={k:float(x) for k,x in O[ID['g']].items() if k in('period','period_error','eccentricity','eccentricity_error','t_periastron','t_periastron_error','arg_periastron','arg_periastron_error','semi_amplitude_primary','semi_amplitude_primary_error')}
def f(a):
    s_,m=a;r=np.random.default_rng(s_);g=lambda k:o[k]+m*r.normal()*o[k+'_error'];q=(g('period'),np.clip(g('eccentricity'),0,.9),np.radians(g('arg_periastron')),g('t_periastron'));K=max(g('semi_amplitude_primary'),1);return sky(q,K),K,vfit(q,T,V,E)[0]@vfit(q,T,V,E)[0]
if __name__=='__main__':
    with Pool(8) as p:
        for m in(1.,1.5):Z=np.array(p.map(f,[(s_,m) for s_ in range(1200)],chunksize=10));print('errors x%.1f: cost of the wobble, lowest of 1200 %+.0f, 1%% %+.0f, median %+.0f'%(m,Z[:,0].min(),np.percentile(Z[:,0],1),np.median(Z[:,0])));k=Z[:,2]<Z[:,2].min()+12;print('   of these, %d draws still fit the Gaia speeds (within 12 of the best): lowest cost %+.0f, median %+.0f'%(k.sum(),Z[k,0].min(),np.median(Z[k,0])))
    q=(o['period'],o['eccentricity'],np.radians(o['arg_periastron']),o['t_periastron']);print('part of the wobble: '+', '.join('%.1f: %+.1f'%(x,sky(q,o['semi_amplitude_primary']*x)) for x in(.1,.2,.3,.4,.5,.7,1.)))
