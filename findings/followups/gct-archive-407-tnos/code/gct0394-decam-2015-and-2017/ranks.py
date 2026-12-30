from pathlib import Path
import os,warnings
os.chdir(Path(__file__).resolve().parent)
warnings.filterwarnings('ignore',message='Mean of empty slice')
from pathlib import Path
import numpy as np,pandas as pd
def check():
 for side in ['later','joint']:
    arrays=[]
    for yr,n in [('15',2),('17',5)]:
        d=pd.read_csv(f'rank{yr}-{side}.csv')
        x=d[[f'forward{i}' for i in range(n)]].values
        a=np.nanmean(np.clip(x,-5,5),1);a[np.isfinite(x).sum(1)<.75*n]=np.nan
        assert np.allclose(d.forward,a,atol=.00003,equal_nan=True)
        print(yr,side,x[0].round(3),a[0],sum(a[1:]>=a[0]),np.isfinite(a[1:]).sum(),d.gain.iloc[0])
        arrays.append(a)
    f,g=arrays
    for x in [f[1:]+g[1:],(f[1:,None]+g[None,1:]).ravel()]:
        print(side,(f[0]+g[0])/2.,np.isfinite(x).sum(),sum(x>=f[0]+g[0]),sum(abs(x)>=abs(f[0]+g[0])),np.nanmax(x)/2)
 d=pd.read_csv('optim17.csv');print(d.iloc[0]);print('optim',sum(d.benefit>d.benefit.iloc[0]),sum(d.gain>d.gain.iloc[0]))
if __name__=='__main__':check()
