"""Plot data, and how the last eclipses spread over the error chain"""
from fore import *
x0=np.loadtxt('best.txt');C=np.loadtxt('chain.txt');tc,b,p=ecl(x0,-4600,4400,.08);tc=tc[p];g=-2.5*np.log10(flux(traj(x0,tc,.08),x0[15],K*x0[15],u=(.60,.17)));q=pd.read_csv('nights.csv')
json.dump(dict(mid=[[round(yr(a),3),round(float(y),4)] for a,y in zip(tc,g)],obs=q[['yr','r']].round(4).values.tolist(),fore=q[['yr','m']].round(4).values.tolist()),open('plot.json','w'));print(len(tc))
def late(x):
    tc,b,p=ecl(x,4100,4700,.08);tc=tc[p];d=1e3*(1-flux(traj(x,tc,.08),x[15],K*x[15],u=(.38,.10)));Y=yr(tc);nov=d[abs(Y-2028.885).argmin()];return nov,d[abs(Y-2028.942).argmin()],d[Y>2028.97].max()
with mp.Pool(8) as po:L=np.array(po.map(late,C))
print('2028 Nov 19 depth %.1f +- %.1f, share of chain with >=5 ppt %.2f; Dec 10 %.1f +- %.1f, any eclipse %.2f; any later primary %.2f, >0.5 ppt %.2f, deepest %.1f ppt'%(L[:,0].mean(),L[:,0].std(),(L[:,0]>=5).mean(),L[:,1].mean(),L[:,1].std(),(L[:,1]>0).mean(),(L[:,2]>0).mean(),(L[:,2]>.5).mean(),L[:,2].max()))
