# all Hipparcos stars within 1 kpc whose spectrum shows a massive star
from lib import *; import re,archive,subprocess,sys,glob,os
from scipy.spatial import cKDTree
CR=rd('crv2',['HIP','HD','RV','e_RV','Vmag','Bmag']).drop_duplicates('HIP'); HM=rd('hipm',['HIP','Vmag','B-V']); B=rd('bsc',['Vmag','B-V','HD']); B['HD']=pd.to_numeric(B.HD,errors='coerce'); B=B.dropna(subset=['HD']).drop_duplicates('HD')
d=HM.merge(CR[['HIP','HD','RV','e_RV','SpType']].rename(columns={'SpType':'spc','RV':'RVc','e_RV':'e_RVc'}),on='HIP',how='left').merge(B[['HD','Name','SpType','HR']].rename(columns={'SpType':'spb'}),on='HD',how='left')
d['sp']=d.spb.where(d.spb.notna()&(d.spb!=''),d.SpType.where(d.SpType!='',d.spc)).fillna('').str.replace(' ',''); d['nm']=d.Name.fillna('').str.split().str.join(' ')
OB={'O4':42000,'O5':41000,'O6':39000,'O7':36500,'O8':34500,'O9':32500,'O9.5':31500,'O9.7':31000,'B0':30000,'B0.2':29500,'B0.5':28500,'B0.7':27500,'B1':26000,'B1.5':24000,'B2':21500,'B2.5':19500,'B3':18000}
C0={'O':-.32,'B0':-.30,'B0.2':-.29,'B0.5':-.28,'B0.7':-.27,'B1':-.26,'B1.5':-.25,'B2':-.24,'B2.5':-.22,'B3':-.205}
SG=[(-10,40000,-.32),(-5,38000,-.31),(-1,31000,-.27),(0,27000,-.23),(1,21500,-.19),(2,18500,-.17),(3,16000,-.13),(5,13500,-.10),(8,12000,-.03),(10,9700,0),(12,9000,.03),(15,8400,.09),(20,7500,.17),(22,7100,.23),(25,6600,.32),(28,6100,.56),(30,5700,.76),(32,5400,.87),(35,5000,1.02),(38,4800,1.15),(40,4600,1.25),(42,4300,1.35),(43,4200,1.46),(45,3900,1.6),(50,3800,1.67),(51,3745,1.69),(52,3660,1.71),(53,3605,1.69),(54,3535,1.76),(55,3450,1.8)]
sx,st,sc=map(np.array,zip(*SG)); BASE=dict(O=-10,B=0,A=10,F=20,G=30,K=40,M=50)
def cls(s):
    s=re.sub(r'^(sd|g|c|d)','',s); m=re.match(r'([OBAFGKM])(\d(?:\.\d+)?)?',s)
    if not m: return None
    t,n=m[1],float(m[2] or 5); lum=(lambda u:1 if re.search(r'(?<!I)I[ab]|(?<!I)I-II',u) or re.search(r'[\d:e]I([^IV]|$)',u) else 2 if re.search(r'(?<!I)II(?!I)',u) else 5)(s.split('+')[0])
    k=t+(m[2] or '');
    if t in 'OB' and lum==5 or (t=='B' and n<=3 and lum==2):
        if k in OB: return OB[k],C0.get(k,C0['O'] if t=='O' else -.2),.025 if lum==5 else .035,lum
        return None
    if lum in(1,2): x=BASE[t]+n; return np.interp(x,sx,st),np.interp(x,sx,sc),.03,lum
    return None
def BC(T):
    X=np.log10(T)
    if X>3.9: p=[-0.118115450538963E6,0.137145973583929E6,-0.636233812100225E5,0.147412923562646E5,-0.170587278406872E4,0.788731721804990E2]
    elif X>3.7: p=[-0.370510203809015E5,0.385672629965804E5,-0.150651486316025E5,0.261724637119416E4,-0.170623810323864E3]
    else: p=[-0.190537291496456E5,0.155144866764412E5,-0.421278819301717E4,0.381476328422343E3]
    return sum(a*X**i for i,a in enumerate(p))
z=d.sp.map(cls); d=d[z.notna()].copy(); z=z[z.notna()]; d['T'],d['c0'],d['eT'],d['lum']=zip(*z)
d['AV']=np.clip(3.1*(d['B-V']-d.c0),0,None); d['mb']=d.Vmag-d.AV+[BC(t) for t in d['T']]; print('massive or luminous spectral types',len(d))
ids=list(d.HIP.astype(int)); S="hip,ra,dec,plx,e_plx,pm_ra,e_pm_ra,pm_de,e_pm_de,sn"
if not os.path.exists('raw/p2.csv'): archive.many({f'raw/p2_{i}':f"SELECT {S} FROM public.hipparcos_newreduction WHERE hip IN ({','.join(map(str,ids[i:i+1000]))})" for i in range(0,len(ids),1000)},5); pd.concat([pd.read_csv(f) for f in glob.glob('raw/p2_*.csv')]).to_csv('raw/p2.csv',index=False)
h=pd.read_csv('raw/p2.csv').rename(columns={'hip':'HIP'}); d=d.merge(h,on='HIP'); d=d[(d.plx+2*d.e_plx>1)&(d.mb+5*np.log10(np.maximum(d.plx+2*d.e_plx,1)/100)<8)].reset_index(drop=True); print('kept',len(d))
t=2017.5-1991.25; d['r4']=d.ra+d.pm_ra*t/3.6e6/np.cos(np.radians(d.dec)); d['d4']=d.dec+d.pm_de*t/3.6e6; K=60; S="source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,bp_rp,ruwe,radial_velocity,radial_velocity_error"
Q={f'raw/q{i:04d}':f"SELECT {S} FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<11 AND ("+" OR ".join(f"1=CONTAINS(POINT(ra,dec),CIRCLE({a:.6f},{b:.6f},0.0008))" for a,b in zip(d.r4[i:i+K],d.d4[i:i+K]))+")" for i in range(0,len(d),K)}; Q={k:q for k,q in Q.items() if not os.path.exists(k+'.csv')}
d.to_csv('p2.csv',index=False); print('Gaia queries',len(Q),flush=True); archive.many(Q,10)
