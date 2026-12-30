"""Fit one velocity and four independent line profiles to each exposure."""
import numpy as np
from pathlib import Path
from scipy.optimize import least_squares
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
rest = dict(Ha=6564.61,Hb=4862.68,Hg=4341.68,Hd=4102.89)
pixels = np.genfromtxt(HERE/'windows.csv',delimiter=',',names=True,dtype=None,encoding='utf8')

def fit(i,clip):
    d = pixels[pixels['exposure']==i]
    if clip:
        d = d[d['relative_flux']<1.6]
    groups = [d[d['line']==label] for label in rest]
    def residual(params):
        res = []
        for center,q,(a,b,h,s,l) in zip(rest.values(),groups,params[1:].reshape(-1,5)):
            dx = q['delta_A']
            z = (dx-center*params[0]/299792.458)/s
            profile = (1-l)*np.exp(-.5*z*z)+l/(1+z*z)
            model = (a+b*dx/40)*(1-h*profile)
            res.extend((model-q['relative_flux'])*q['weight'])
        return np.array(res)
    sol = least_squares(residual,[-450]+[1.,0,.55,5.,.5]*4,
                        bounds=([-990]+[.45,-.5,0,.9,0]*4,[400]+[2.,.5,.99,28.,1]*4),
                        loss='soft_l1',f_scale=2)
    variance = np.linalg.pinv(sol.jac.T@sol.jac)[0,0]*np.mean(sol.fun**2)
    return sol.x[0],np.sqrt(variance)

if __name__=='__main__':
    for clip in [False,True]:
        values = np.array([fit(i,clip) for i in (1,2,3)])
        v,e = values.T
        average = np.average(v,weights=e**-2)
        chi = np.sum(((v-average)/e)**2)
        print('Clipped:',clip,'RV and formal scale',values.round(2),'chi2 / p',chi,chi2.sf(chi,2))
        if clip:
            assert np.allclose(v,[-496.06,-490.89,-462.84],atol=.2)

