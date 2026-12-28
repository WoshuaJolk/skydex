"""Harvard plates of TIC 93124397 (DASCH DR7): were there eclipses before 1985?"""
import warnings;warnings.filterwarnings("ignore")
from model import *
d=pd.read_csv(H+'/dasch.csv',low_memory=False);d=d[d.magcal_magdep.notna()&(d.magcal_magdep<50)].copy()
d['yr']=2000+(d.date_jd-2451544.5)/365.25;print('measured',len(d),'%.0f-%.0f'%(d.yr.min(),d.yr.max()))
af=pd.to_numeric(d.aflags,errors='coerce').fillna(0).astype('int64')
d=d[(d.magcal_local_rms<.25)&(d.time_accuracy_days<.05)&(d.magcal_magdep<d.limiting_mag_local-.4)]
d['r']=d.magcal_magdep-d.groupby('series').magcal_magdep.transform('median');d=d[d.groupby('series').r.transform('size')>=8]
sc=(d.r.quantile(.84)-d.r.quantile(.16))/2;print('used',len(d),'scatter %.3f'%sc,'per decade',d.groupby((d.yr//10*10).astype(int)).size().to_dict())
c=SkyCoord(84.94057*u.deg,-21.05439*u.deg);tt=Time(d.date_jd.values,format='jd',scale='utc',location=EarthLocation.from_geodetic(-71.5,-16.4,2400));d['t']=tt.tdb.jd+tt.light_travel_time(c,'barycentric').to_value('day')
# plates do not know the phase that far back well (+-?): try every phase with the known period, box 0.2 d
d.to_pickle('plates.pkl');t,r=d.t.values,d.r.clip(-.6,1.2).values
def best(t,r,P,w=.02):
    x=(t/P)%1;o=np.argsort(x);p=x[o];y=np.r_[r[o],r[o]];j=np.searchsorted(np.r_[p,p+1],p+w);k=np.r_[0,np.cumsum(y)];i=np.arange(len(r));n=j-i;s=(k[j]-k[i])/np.sqrt(n);b=np.where(n>=4,s,-9).argmax();return s[b]/sc,(k[j]-k[i])[b]/n[b],n[b]
rng=np.random.default_rng(3);Ps=np.arange(7.774,7.7865,.00015)
def scan(t,r):return max((best(t,r,P)+(P,) for P in Ps),key=lambda x:x[0])
m=d.yr.values<1980;print('before 1980: n',m.sum(),'best dip S/N %.1f, depth %.2f, n %d, P %.4f'%scan(t[m],r[m]))
print('  shuffled:',np.round([scan(t[m],rng.permutation(r[m]))[0] for _ in range(20)],1))
# inject eclipses of the 2005 kind
x=((t[m]-2430000)/7.7795)%1;b=r[m]+np.where(x<.02,.5,0)+np.where(abs(x-.49)<.01,.3,0);print('  with eclipses put in (0.5 and 0.3 mag, 0.16 d): S/N %.1f depth %.2f n %d P %.4f'%scan(t[m],b),'plates inside',int((x<.02).sum()))
print(d[d.yr>1975][['yr','r']].round(2).T.to_string()[:600])
