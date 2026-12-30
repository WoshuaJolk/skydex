"""K from Doppler brightening alone."""
import numpy as np
from light import curves,fit
C=299792.458
print('factor B: SDSS spectrum 1.84 (E(B-V) 0.04), SDSS colours 1.97; used 1.90 +- 0.12')
for n in('EVEREST','K2SFF'):
    c,e,s,k=fit(*curves()[n]); er=np.hypot(e[0],.15 if n=='EVEREST' else .15); K=c[0]*1e-3*C/1.90; print(f'{n}: once-per-orbit wave in step with the approach {c[0]:.2f} +- {er:.2f} thousandths -> K {K:.0f} +- {K*np.hypot(er/c[0],.12/1.9):.0f} km/s; expected wave for K 162: {162/C*1.9e3:.2f}, for K 200: {200/C*1.9e3:.2f}')
