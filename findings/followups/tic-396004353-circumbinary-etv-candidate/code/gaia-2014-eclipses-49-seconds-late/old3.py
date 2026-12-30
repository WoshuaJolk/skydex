"""ASAS-3 (V, 2000-2009, HJD in UTC -> +64 to 66 s to reach TDB): one shift for all data, and by halves. Scan over all shifts of the orbit, noise per point from the scatter."""
from etv import *

def read(f):
    o=[]
    for l in open(f):
        if l[0]=='#' or len(l.split())<12:continue
        x=l.split()
        if x[11] in('A','B','C'):o.append((float(x[0])+2450000,float(x[3]),float(x[8]) if x[8][0]!='-' else .05))
    a=np.array(o);a=a[(a[:,1]<20)];return a[np.argsort(a[:,0])]
def scan(t,y,s,P,T0,sg):    # t BTJD(TDB); y flux; best power, level at each shift
    D=np.arange(-900,900.1,10);c=[]
    for d in D:
        p=((t-d/86400-T0)/P+.25)%1-.25;z=np.mean([s(p+x/P/86400) for x in(-60,0,60)],0);A=np.c_[np.ones(len(t)),z-1];q,*_=np.linalg.lstsq(A,y,rcond=None);r=(y-A@q)/sg;c.append(np.sum(np.log1p(.5*r*r/2))*2*1.4)
    return D,np.array(c)
def go(n,f,s,P,T0):
    a=read(f);t=a[:,0]-2457000+np.where(a[:,0]>2453736.5,65.184,64.184)/86400;y=10**(-.4*(a[:,1]-np.median(a[:,1])));print(n,len(t),'points',round(2014.94+t.min()/365.25,1),round(2014.94+t.max()/365.25,1),'median V %.2f'%np.median(a[:,1]))
    p=((t-T0)/P+.25)%1-.25;sg=1.48*np.median(abs(y-np.median(y)-(s(p)-np.median(s(p)))));k=abs(y-1)<.8
    for nm,q in(('all',k),('first half',k&(t<np.median(t))),('second half',k&(t>=np.median(t)))):
        D,c=scan(t[q],y[q],s,P,T0,sg);i=c.argmin();w=D[c<c.min()+1];w2=D[c<c.min()+4];print('  %-12s year %.1f shift %.0f s (1 error %.0f to %.0f, 2 errors %.0f to %.0f), gain over worst %.0f, scatter %.3f'%(nm,2014.94+t[q].mean()/365.25,D[i],w.min(),w.max(),w2.min(),w2.max(),c.max()-c.min(),sg))
if __name__=='__main__':
    L,s,o=run();go('TIC 396004353','asas3.txt',s,P,T0)
