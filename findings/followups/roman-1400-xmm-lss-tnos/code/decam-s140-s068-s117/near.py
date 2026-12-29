"""All MPC Distant.txt orbits propagated (two-body, heliocentric) to three dates; nearest to each fitted track."""
import urllib.request,pickle,sys; from orb import *
s=urllib.request.urlopen('https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt',timeout=60).read().decode().splitlines(); R=[]
def ep(c):
    y={'I':1800,'J':1900,'K':2000}[c[0]]+int(c[1:3]); f=lambda x:int(x) if x.isdigit() else ord(x)-55; return Time(f'{y}-{f(c[3]):02d}-{f(c[4]):02d}').mjd
for l in s:
    try: R.append((l[166:194].strip(),ep(l[20:25]),*[float(l[a:b]) for a,b in((26,35),(37,46),(48,57),(59,68),(70,79),(92,103))],l[127:136].strip(),l[117:122].strip()))
    except Exception: pass
E=np.array([r[1:8] for r in R]); e=np.radians(23.4392911)
def pos(t):
    M=np.radians(E[:,1])+np.sqrt(GMS/E[:,6]**3)*(t-E[:,0]); ec=E[:,5]; A=M+ec*np.sin(M)
    for _ in range(60): A-=(A-ec*np.sin(A)-M)/(1-ec*np.cos(A))
    a=E[:,6]; x=a*(np.cos(A)-ec); y=a*np.sqrt(1-ec**2)*np.sin(A); w,O,i=np.radians(E[:,2:5]).T
    X=(np.cos(w)*np.cos(O)-np.sin(w)*np.sin(O)*np.cos(i))*x+(-np.sin(w)*np.cos(O)-np.cos(w)*np.sin(O)*np.cos(i))*y; Y=(np.cos(w)*np.sin(O)+np.sin(w)*np.cos(O)*np.cos(i))*x+(-np.sin(w)*np.sin(O)+np.cos(w)*np.cos(O)*np.cos(i))*y; Z=np.sin(w)*np.sin(i)*x+np.cos(w)*np.sin(i)*y
    return np.stack([X,Y*np.cos(e)-Z*np.sin(e),Y*np.sin(e)+Z*np.cos(e)],1)
print('orbits',len(R))
for i in sys.argv[1:]:
    o=objs([i])[i]; p=pickle.load(open(f'orbit_{i}.pkl','rb'))[0]
    for t in (60600.,60950.,61398.):
        td=utc2tdb([t]); w=o.sky(p,td,EARTH(td))[0][0]; q=pos(td[0])+EPH['sun'](td[0])-EARTH(td)[0]; q/=np.linalg.norm(q,axis=1)[:,None]; d=np.linalg.norm(q-w,axis=1)*206265; k=np.argsort(d)[:3]; print(i,t,[(R[j][0],round(d[j]),'"',R[j][9]) for j in k])
