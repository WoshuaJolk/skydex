"""Rebuild the compact derived tables from the public catalogues in the working directory."""
from pathlib import Path
from scipy.spatial import cKDTree
import pandas as pd, numpy as np
def sep(a,b,r,d):
    t=np.pi/180
    v=np.sin(t*(d-b)/2)**2+np.cos(t*b)*np.cos(t*d)*np.sin(t*(r-a)/2)**2
    return np.arcsin(np.sqrt(v))*7200/t
def dv(z,r):
    return 299792.458*(z-r)/(1+r)
def tables():
    p=pd.read_csv('photo.csv',skiprows=[1])
    r=pd.read_csv('hi.csv',skiprows=[1],low_memory=False)
    s=pd.read_csv('sdss.csv').rename(columns={'ra':'sra','dec':'sdec'})
    a=p.merge(r[['ID_FASHI','Name','ra','dec','freq','W_50','SNR','cz']],validate='1:1').merge(s,left_on='OBJID_SDSS',right_on='objid',validate='m:1')
    a['gap']=sep(a.ra,a.dec,a.sra,a.sdec)
    a['rounding']=sep(a.RA_SDSS,a.DEC_SDSS,a.sra,a.sdec)
    a['strip']=a.dec.between(-5.6,-4.4)|a.dec.between(34.6,35.2)
    a['z_hi']=1420.405752/a.freq-1
    a['repeat']=a.objid.duplicated(keep=False)
    t=pd.read_csv('cones.csv')
    assert (t.id.map(a.ID_FASHI)==t.ID_FASHI).all()
    x=t.merge(a,on='ID_FASHI',validate='m:1')
    x['off']=sep(x.sra,x.sdec,x.mean_fiber_ra,x.mean_fiber_dec)
    x['rounded']=sep(x.RA_SDSS,x.DEC_SDSS,x.mean_fiber_ra,x.mean_fiber_dec)
    x['sep']=sep(x.ra,x.dec,x.mean_fiber_ra,x.mean_fiber_dec)
    x['dv']=dv(x.z,x.z_hi)
    x['oh']=dv(x.z,1667.359/x.freq-1)
    x['flag']=x.dv.abs()>np.maximum(500,2*x.W_50)
    return a,x
def select(x,r=3,off='off'):
    return (x.loc[x[off].le(r)].sort_values(['flag',off,'deltachi2','targetid'],ascending=[True,True,False,True]).drop_duplicates('ID_FASHI'))
def good(x):
    return x[x.zwarn.eq(0)&x.deltachi2.ge(40)&x.spectype.ne('STAR')&x.z.gt(-.003)]
a,x=tables()
allowed="main-bright main-dark special-bright special-dark special-other sv1-bright sv1-dark sv1-other sv2-bright sv2-dark sv3-bright sv3-dark".split()
g=good(x[(x.survey+'-'+x.program).isin(allowed)])
q=g[g.z.lt(.4)]
m=q[~q.strip]
j=select(m)
k=j[j.flag]
def unit(u,v):
    r,d=np.deg2rad(u),np.deg2rad(v)
    return np.c_[np.cos(r)*np.cos(d),np.sin(r)*np.cos(d),np.sin(d)]
def match(hi,other,radius):
    # Unit vectors and chord distance. Keep all sky+velocity pairs.
    a1=unit(hi.ra,hi.dec)
    a2=unit(other.ra,other.dec)
    pairs=cKDTree(a1).sparse_distance_matrix(cKDTree(a2),2*np.sin(np.deg2rad(radius/3600)/2),output_type="coo_matrix")
    z=hi.z_hi.to_numpy()[pairs.row]
    v=dv(other.z_ref.to_numpy()[pairs.col],z)
    ids=hi.ID_FASHI.to_numpy()[pairs.row]
    t=pd.DataFrame(dict(ID_FASHI=ids,ref=pairs.col,arcsec=np.degrees(2*np.arcsin(pairs.data/2))*3600,delta=v))
    return t[t.delta.abs()<=100].sort_values("arcsec")
def radio():
    hi=pd.read_csv('hi.csv',skiprows=[1],low_memory=False)
    hi['z_hi']=1420.405752/hi.freq-1
    al=pd.read_csv('alf.csv').rename(columns={'RAdeg_HI':'ra','DECdeg_HI':'dec'})
    al['z_ref']=al.Vhelio/299792.458
    pairs=match(hi,al,60)
    rc=pairs[~pairs.ID_FASHI.duplicated()&~pairs.ref.duplicated()]
    aa=rc.merge(al[['AGCNr','RAdeg_OC','DECdeg_OC','HIcode']],left_on='ref',right_index=True)
    ava=aa[(aa.RAdeg_OC>0)&(aa.DECdeg_OC.abs()<=90)].copy()
    return ava
def again():
    dr=pd.read_csv('dr2_full.csv')
    assert Path('dr2_full.csv').stat().st_size == 40621972, 'Check DR2 release or partial download'
    dr['z_ref']=1420.405752/dr.freq-1
    return match(j,dr,180).drop_duplicates('ID_FASHI').merge(dr[['fashi_id']],left_on='ref',right_index=True)
av=radio()
ag=j.merge(av,on='ID_FASHI')
ag['dist']=sep(ag.RAdeg_OC,ag.DECdeg_OC,ag.sra,ag.sdec)
fields=m[m.ID_FASHI.isin(k.ID_FASHI)&m.sep.le(90)&m.spectype.eq('GALAXY')].copy()
fields=fields.sort_values(['sep','deltachi2'],ascending=[True,False]).drop_duplicates(['ID_FASHI','targetid'])
alt=fields[fields.dv.abs().le(100)].copy()
oh=fields[fields.oh.abs().le(600)].copy()
ss=pd.read_csv('sdsspec.csv',dtype={'specObjID':str}).rename(columns={'ra':'ssra','dec':'ssdec','z':'zs'})
ss=ss[(ss.zWarning==0)&(ss['class']=='GALAXY')].copy()
sc=j.merge(ss,left_on='objid',right_on='bestObjID')
sc['ss_offset']=sep(sc.sra,sc.sdec,sc.ssra,sc.ssdec)
sc['ss_desi']=dv(sc.zs,sc.z)
sc['ss_hi']=dv(sc.zs,sc.z_hi)
sc['ss_flag']=sc.ss_hi.abs()>np.maximum(500,sc.W_50*2)
assert len(a)==10975 and len(a[a.gap>187])==0 and len(x)==94870
assert not sc.ID_FASHI.duplicated().any()
assert not fields.duplicated(['ID_FASHI','targetid']).any()
def save(df,name):
    df.sort_values('ID_FASHI',kind='stable').to_csv(name,index=False)

# Sensitivity to selection. Re-select after filtering unless specified.
variants={'baseline':j,'rounded SDSS coordinates':select(m,off='rounded'),
          'restore two declination strips':select(q),'1 arcsec':select(m,1),
          '2 arcsec':select(m,2),'no upper redshift cap':select(g[~g.strip]),
          'GALAXY only':select(m[m.spectype.eq('GALAXY')]),
          'delta chi2 at least 100':select(m[m.deltachi2.ge(100)]),
          'exclude repeated optical IDs in Table 6':select(m[~m.repeat]),
          'main bright only':select(m[(m.survey=='main')&(m.program=='bright')]),
          'no clean SDSS galaxy spectrum':j[~j.ID_FASHI.isin(sc.ID_FASHI)],
          'no SDSS primary spectrum of any kind':j[~j.objid.isin(pd.read_csv('sdsspec.csv').bestObjID)],
          'nearest regardless of agreement':m[m.off.le(3)].sort_values(['off','deltachi2'],ascending=[True,False]).drop_duplicates('ID_FASHI')}
sizes=m[m.off.le(3)].groupby('ID_FASHI').targetid.nunique()
variants['one DESI target in aperture']=j[j.ID_FASHI.map(sizes).eq(1)]
variants['tight positions and high quality']=j[(j.off<=1)&j.deltachi2.ge(100)&j.spectype.eq('GALAXY')&(~j.repeat)&j.ID_FASHI.map(sizes).eq(1)]
rates=[[label,len(df),int(df.flag.sum())] for label,df in variants.items()]
rates.extend([[f'minimum threshold {v} km/s',len(j),int((j.dv.abs()>np.maximum(v,2*j.W_50)).sum())] for v in [1000,2000,5000]])
pd.DataFrame(rates,columns=['selection','tested','flagged']).to_csv('sensitivity.csv',index=False)
columns='ID_FASHI Name ra dec freq W_50 SNR Probability_SDSS objid sra sdec gap targetid off z deltachi2 spectype survey program healpix dv flag'.split()
base=j[columns].copy()
base['ntarget']=base.ID_FASHI.map(sizes)
base['repeated']=j.repeat.astype(int)
base['flag']=base.flag.astype(int)
base=base.round(dict(gap=4,off=4,z=10,deltachi2=2,sra=7,sdec=7,dv=3))
save(base,'catalog.csv')
# Secondary redshifts and independent radio catalogue positions. Store IDs as integers.
public=fields[['ID_FASHI','targetid','mean_fiber_ra','mean_fiber_dec','z','sep','dv','oh']].copy()
public['near_hi']=public.dv.abs().le(100).astype(int)
public['near_oh']=public.oh.abs().le(600).astype(int)
save(public.round(dict(mean_fiber_ra=7,mean_fiber_dec=7,z=10,sep=4,dv=3,oh=3)),'neighbors.csv')
save(sc[['ID_FASHI','specObjID','zs','ss_offset','ss_desi','ss_hi','ss_flag']].round(7),'sdss_check.csv')
save(ag[['ID_FASHI','AGCNr','HIcode','RAdeg_OC','DECdeg_OC','arcsec','delta','dist']].round(6),'alfalfa.csv')
save(again()[['ID_FASHI','fashi_id','arcsec','delta']].rename(columns={'fashi_id':'dr2_id'}).round(6),'dr2.csv')
# coadds.py needs only these unique IDs and file locators.
k[['targetid','survey','program','healpix','deltachi2','zwarn']].drop_duplicates('targetid').to_csv('targets.csv',index=False)
print('Table 6, objects, outside mask, matches, conflicts',len(a),a.objid.nunique(),(~a.strip).sum(),len(j),len(k))
print('Median / largest rounding displacement (arcsec)',a.rounding.median(),a.rounding.max())
print('SDSS spectrum candidates and DESI subset',len(ss),len(sc))
print('Flagged fields with an H I or OH coincidence, respectively',alt.ID_FASHI.nunique(),oh.ID_FASHI.nunique())
print('Optical ID and DESI target counts',j.objid.nunique(),j.targetid.nunique(),k.targetid.nunique())
