"""Tie each image to nearby Gaia DR4 stars; same reduction for the target and for control stars of like brightness and colour."""
import glob,sys,os,numpy as np,pandas as pd
from core import pf,RA0,DE0
TID=4360749599221880320;cd=np.cos(np.radians(DE0))
g=pd.read_csv('field.csv').rename(columns={'phot_g_mean_mag':'G'}).set_index('source_id')
def zen(mjd,lat,lon):
    gm=np.radians((280.46061837+360.98564736629*(mjd-51544.5)+lon)%360);H=gm-np.radians(RA0);p,d=np.radians(lat),np.radians(DE0);cz=np.sin(p)*np.sin(d)+np.cos(p)*np.cos(d)*np.cos(H);return -np.cos(p)*np.sin(H)/cz,(np.sin(p)*np.cos(d)-np.cos(p)*np.sin(d)*np.cos(H))/cz
def prep(df):
    """offsets (mas) from each star's own Gaia five-parameter track; the target keeps its motion, as offsets from RA0, DE0"""
    q=g.loc[df.source_id];t=df.t.values;pa,pd_=pf(t);dt=t-2017.5;P=q.parallax.fillna(.3).values;k=(df.source_id.values!=TID)*1.;r0=np.where(k>0,q.ra.values,RA0);d0=np.where(k>0,q.dec.values,DE0)
    df=df.assign(dx=(df.ra.values-r0)*np.cos(np.radians(d0))*3.6e6-k*(q.pmra.values*dt+P*pa),dy=(df.dec.values-d0)*3.6e6-k*(q.pmdec.values*dt+P*pd_),G=q.G.values,col=q.bp_rp.values,ruwe=q.ruwe.values,X=(q.ra.values-RA0)*cd*60,Y=(q.dec.values-DE0)*60);return df[np.isfinite(df.dx+df.dy)]
clean=lambda e:(e.ruwe<1.25)&e.G.between(14.8,19.2)
def tie(e,stars,rad=3.4,scl=1.7,col=True,floor=6):
    e=e.drop_duplicates('source_id',keep=False).reset_index(drop=True);out=[];R=clean(e).values;s0=np.hypot(np.hypot(e.ex,e.ey)/1.41,floor).values;ids=e.source_id.values;c0=np.where(np.isfinite(e.col),e.col,1.6)-1.6;D=e[['dx','dy']].values;XX,YY=e.X.values,e.Y.values;tj=np.flatnonzero(ids==TID)
    for st in stars:
        j=np.flatnonzero(ids==st)
        if not len(j):continue
        j=j[0];X,Y=XX-XX[j],YY-YY[j];r=np.hypot(X,Y);m0=R&(r<rad)&(r>0)&(ids!=TID);m=m0;A=np.column_stack([np.ones(len(e)),X,Y]+([c0-c0[j]] if col else []))
        for _ in range(6):
            if m.sum()<14:break
            W=np.exp(-.25*(r/scl)**2)/s0;c=np.linalg.lstsq(A[m]*W[m,None],D[m]*W[m,None],rcond=None)[0];z=D-A@c;rr=np.hypot(*z.T)/s0;f=np.median(rr[m])/1.18;m2=m0&(rr<3.3*max(f,.4))
            if (m2==m).all():break
            m=m2
        if m.sum()<14:continue
        out.append((st,z[j,0],z[j,1],s0[j],f,m.sum(),e.edge[j] if 'edge' in e else 9.,XX[j],YY[j]))
    return out
def controls(rad=6.,dm=.6,dc=.35):
    t=g.loc[TID];q=g[(np.hypot((g.ra-RA0)*cd,g.dec-DE0)*60<rad)&(abs(g.G-t.G)<dm)&(g.ruwe<1.15)&(abs(g.bp_rp-t.bp_rp)<dc)];return [i for i in q.index if i!=TID]
if __name__=='__main__':
    C=controls();print('controls',len(C));rows=[]
    for f in sorted(glob.glob('meas/*.csv')):
        d=pd.read_csv(f)
        if len(d)<40:continue
        i=d.img[0];sv='decam' if i.startswith('c4d') else 'vircam';lat,lon=(-30.17,-70.81) if sv=='decam' else (-24.62,-70.40);zx,zy=zen(d.mjd[0],lat,lon)
        for r in tie(prep(d),[TID]+C):rows.append((sv,i,str(d.filt[0])[:2].strip(),d.t[0],d.fwhm[0],zx,zy)+r)
    R=pd.DataFrame(rows,columns='sv img band t fwhm zx zy star x y s f n edge X Y'.split());R.to_csv('tied_images.csv',index=False)
    mad=lambda v:1.48*np.median(abs(v-np.median(v)));q=R[R.star!=TID].groupby('img').agg(t=('t','first'),band=('band','first'),fwhm=('fwhm','first'),n=('x','size'),mx=('x','median'),my=('y','median'),sx=('x',mad),sy=('y',mad));T=R[R.star==TID].set_index('img')[['x','y','s','n','edge']].add_prefix('T_');print(q.join(T).sort_values('t').round(2).to_string())
