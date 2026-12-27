"""Eclipse clock from ASAS-SN alone, season by season, for the six stars. Shape: two smooth dips, length from the stacked data; TESS ephemeris; shift scanned."""
from entry import *
from multiprocessing import Pool
def load(i):
    d=pd.read_csv(f'v3/{i}.csv',comment='#');d=d[(d.detected==1)&(d.quality==0)&(d.mag<20)].copy();d['t']=d.bjd-2457000;d['yr']=np.floor((d.t-1400)/365.25);d['z']=d.camera+d.field.astype(str)+d.band+d.curve.astype(str);d=d[d.groupby('z').mag.transform('size')>40];d['z2']=d.z+d.yr.astype(str);d=d[d.groupby('z2').mag.transform('size')>=12]
    d['f']=10**(-.4*(d.mag-d.groupby('z2').mag.transform('median')));d['s']=d.groupby('z').f.transform(lambda v:1.4826*np.median(abs(v-np.median(v)))).clip(lower=.006);return d[(d.s<.08)&(d.f>.6)&(d.f<1+4*d.s)].sort_values('t')
K=lambda x,w:np.exp(-.5*abs(x/w)**3)
class Clk:
    def __init__(o,i):
        o.i=i;o.d=load(i);o.b,q=means(i);o.P=q[-1];two=(o.b.k==1).any();o.T=[q[0]]+([q[1]] if two else [])
        # smooth track of the TESS clock for the stacking: interpolation of sector means
        g=o.b.groupby('sector').apply(lambda v:pd.Series(dict(t=v.t.mean(),r=np.average(v.r,weights=v.e**-2))),include_groups=False).sort_values('t');o.g=g;o.track=lambda t:np.interp(t,g.t,g.r)/86400
        t,f,s=o.d.t.values,o.d.f.values,o.d.s.values;o.t,o.f,o.s=t,f,s;k=(t>g.t.min()-60)&(t<g.t.max()+60);best=None
        for w in np.array([.012,.018,.025,.035,.05,.07]):
            w=w*o.P**.5*1.5
            c,qq,_=o.lin(k,o.track(t[k]),w)
            if best is None or c<best[0]:best=(c,w,qq)
        o.w,o.q=best[1],best[2];o.lin0=best[0];r=(f[k]-1-0)/s[k];o.sc=max(1,np.median(((1-f[k]-o.model(t[k],o.track(t[k])))/s[k])**2)/.455)
    def A(o,t,sh,w):
        return np.array([K(((t-T-sh)/o.P+.5)%1*o.P-.5*o.P,w) for T in o.T])
    def lin(o,k,sh,w):
        t,f,s=o.t[k],o.f[k],o.s[k];M=np.vstack([o.A(t,sh,w),np.ones(len(t))])/s;y=(1-f)/s;q=np.linalg.lstsq(M.T,y,rcond=None)[0];return ((y-q@M)**2).sum(),q,None
    def model(o,t,sh):return o.q[:-1]@o.A(t,sh,o.w)+o.q[-1]
    def chi(o,k,sh):
        t,f,s=o.t[k],o.f[k],o.s[k];return np.minimum(((1-f-o.model(t,sh))/s)**2,25).sum()/o.sc
    def seasons(o,step=130.):
        """bins cut at gaps in the observations (20 days or more), then into pieces of at most `step` days; date = mean date of the images near mid-eclipse"""
        G=np.arange(-7200,7201,60.);L=[];cut=np.r_[0,np.where(np.diff(o.t)>20)[0]+1,len(o.t)];E=[]
        for a,b in zip(cut[:-1],cut[1:]):
            n=max(1,int(np.ceil((o.t[b-1]-o.t[a])/step)));g=np.linspace(o.t[a],o.t[b-1]+1e-6,n+1);E+=[(u,v) for u,v in zip(g[:-1],g[1:])]
        for u,v in E:
            k=(o.t>=u)&(o.t<v)
            if k.sum()<20:continue
            c=np.array([o.chi(k,x/86400) for x in G]);j=c.argmin();A=o.A(o.t[k],G[j]/86400,o.w);near=A.max(0)>.3;null=np.minimum(((1-o.f[k]-o.q[-1])/o.s[k])**2,25).sum()/o.sc
            if near.sum()<4:continue
            tt=o.t[k][near];L.append((tt.mean(),G[j],0,null-c[j],len(np.unique(np.round((tt-o.T[0])/o.P*2))),c))
        return G,L
def run(i):return i,Clk(i)
if __name__=='__main__':
    for i in IDS:
        o=Clk(i);print('\n##',i,'images',len(o.t),'dip length %.3f d, depths %s'%(o.w,o.q.round(3)));G,L=o.seasons()
        print('  '.join('%.0f:%+.0f(gain %.0f, %d nights)'%(l[0],l[1],l[3],l[4]) for l in L))
