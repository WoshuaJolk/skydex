"""WISE light of the star and of its neighbours, visit by visit"""
import csv,sys,numpy as np
from astropy.io import ascii
from astropy.coordinates import SkyCoord
import astropy.units as u
def run(s,ra,de,lim,show):
    t=ascii.read(f'neigh.tbl',format='ipac');F=lambda k:np.ma.filled(np.ma.asarray(t[k],float),np.nan)
    T,r,d=F('mjd'),F('ra'),F('dec');M={b:F(f'w{b}mpro') for b in'12'};E={b:F(f'w{b}sigmpro') for b in'12'}
    # group to stars on a grid of first positions
    c=SkyCoord(r*u.deg,d*u.deg);o=np.argsort(M['1']);left=np.ones(len(T),bool);S=[]
    xy=np.c_[(r-ra)*np.cos(np.radians(de))*3600,(d-de)*3600]
    from scipy.spatial import cKDTree
    tr=cKDTree(xy)
    q=tr.query_ball_point([0,0],2.5);S.append((0,0,np.array(q)));left[q]=0
    for i in o:
        if left[i]:
            q=[j for j in tr.query_ball_point(xy[i],2.5) if left[j]];left[q]=0
            if len(q)>150:S.append((*xy[q].mean(0),np.array(q)))
    v=np.unique(np.round(T/8));res={}
    for b in'12':
        A=np.full((len(S),len(v)),np.nan);N=A.copy();sg=A.copy()
        for n,(x,y,q) in enumerate(S):
            m=M[b][q]
            for k,g in enumerate(v):
                w=m[(np.round(T[q]/8)==g)&np.isfinite(m)]
                if len(w)>5:A[n,k]=np.median(w);N[n,k]=len(w);sg[n,k]=1.25*1.48*np.median(abs(w-A[n,k]))/len(w)**.5
        A-=np.nanmedian(A,1)[:,None];sd=1.48*np.nanmedian(abs(A),1);good=(sd<.02);good[0]=False;Z=np.nanmedian(A[good],0);A-=Z;res[b]=(A,sg,good,sd)
    TT=[np.mean(T[np.round(T/8)==g]) for g in v]
    A,sg,good,sd=res['1'];A2,sg2,g2,_=res['2'];print(s,'stars',len(S),'steady',good.sum(),g2.sum())
    for k in range(len(v)):
        w=A[good,k];w=w[np.isfinite(w)];print('%.1f W1 %+.3f(%.0f) W2 %+.3f(%.0f) | neighbours scatter %.3f, as faint %d of %d'%(TT[k],A[0,k],1e3*sg[0,k],A2[0,k],1e3*sg2[0,k],1.48*np.median(abs(w)),(w>=A[0,k]).sum(),len(w)))
    a=S[0][2]
    for lo,hi in show:
        k=(T[a]>lo)&(T[a]<hi);print(sorted((round(x,2),round(y,3),round(z,3)) for x,y,z in zip(T[a][k],M['1'][a][k],M['2'][a][k])))
run('76yr',289.611853,17.771830,11,[(57295,57315),(60040,60060)])

