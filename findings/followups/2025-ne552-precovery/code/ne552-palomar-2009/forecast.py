from orbit import *
data=pd.read_csv('positions.csv')
start=next(iter(seeds().values()))
s,res,j=fit(data,start,sig=.10,prior=False)
full=s
print('Fit RMS',np.mean(norm(res)**2)**.5,'max',norm(res).max(),flush=True)
print(s,flush=True)
assert norm(res).max()<.65
