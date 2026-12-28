"""Gaia DR4 brightness epochs against the fit"""
import sys;sys.argv=['x','full'];import urllib.parse,urllib.request,zipfile,io,csv;from fit3 import *
if not os.path.exists(H+'/gaia_epochs.csv'):
    b=urllib.parse.urlencode(dict(VALID_DATA="false",ID="5407740790666066816",RELEASE="Gaia DR4",FORMAT="csv",DATA_STRUCTURE="DATAMODEL_STANDARD",RETRIEVAL_TYPE="EPOCH_PHOTOMETRY",USE_ZIP_ALWAYS="true")).encode()
    z=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request("https://gea.esac.esa.int/data-server/data",data=b),timeout=80).read()));n=[x for x in z.namelist() if x.endswith('.csv')][0]
    open(H+'/gaia_epochs.csv','w').write('\n'.join(l for l in z.read(n).decode().splitlines() if not l.startswith('#')))
g=pd.read_csv(H+'/gaia_epochs.csv');print(len(g),list(g.columns)[:30]);tc=[c for c in g.columns if 'time' in c.lower()][:3];print(g[tc].describe().loc[['min','max']])
c='g_transit_time' if 'g_transit_time' in g else tc[0];mg='g_transit_mag' if 'g_transit_mag' in g else [x for x in g.columns if x.startswith('g_') and 'mag' in x][0]
t=g[c].values.astype(float);t=t+(2455197.5-T0 if np.nanmedian(t)<4000 else -T0);ok=np.isfinite(t)&np.isfinite(g[mg].values.astype(float));t=t[ok];m=g[mg].values.astype(float)[ok];m=m-np.median(m)
C=np.load('chain_full.npy').reshape(-1,19);D=C[np.random.default_rng(3).choice(len(C),60,False)];M=[]
for q in D:
    p,R1,R2,_,_=unpack(q);M.append(-2.5*np.log10(flux(traj(p,t),R1,R2,.31)))
M=np.array(M);md=np.median(M,0);print('epochs',len(t),'years %.2f-%.2f'%(2017.5+t.min()/365.25,2017.5+t.max()/365.25),'scatter',m.std().round(4))
for i in np.flatnonzero((M>.003).any(0)|(m>.02)):print('%.4f yr %.3f Gaia dimming %.4f  fit %.4f  (draws in eclipse %.0f%%)'%(t[i]+T0,2017.5+t[i]/365.25,m[i],md[i],100*(M[:,i]>.003).mean()))
