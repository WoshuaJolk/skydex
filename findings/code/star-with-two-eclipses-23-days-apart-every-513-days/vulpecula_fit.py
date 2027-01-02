# Straight-line fit to seven eclipse times (MJD, from vulpecula.csv); run: python3 vulpecula_fit.py
import numpy as np
first=[58429.166,59454.252,60481.417]; second=[57937.3,58964.5,59478.0,60504.342]; k1=[1,3,5]; k2=[0,2,3,5]
X=np.array([[k,1,0] for k in k1]+[[k,0,1] for k in k2],float); y=np.array(first+second); s=np.linalg.lstsq(X,y,rcond=None)[0]
print('period %.2f d, first eclipse MJD %.2f, second %.2f, gap %.2f d'%(s[0],s[1],s[2],s[2]-s[1])); print('residuals',(y-X@s).round(1))
print('period error if each time is good to 1.5 d: %.2f'%(1.5*np.linalg.inv(X.T@X)[0,0]**.5))
