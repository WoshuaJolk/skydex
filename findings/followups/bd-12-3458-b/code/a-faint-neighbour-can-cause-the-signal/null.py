# best ln likelihood without any companion
import sys; sys.argv=['x','p','entry','300','.45','1','0']
from post import *
q=np.zeros((1,9)); best=-1e9
for a in np.log([.006,.01,.02,.03,.05]):
    for b in np.log([1,2,4,6,8,10]): q[0]=[5,0,.1,0,0,0,0,a,b]; best=max(best,lp(q,null=True)[0])
print('no companion ln L %.2f'%best)
