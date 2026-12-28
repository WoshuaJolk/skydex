"""Own TESS photometry from the raw image cutouts, each eclipse timed on its own"""
import sys,glob
from rate import *
import af
from astropy.io import fits
from astropy.wcs import WCS
lam,a1,a2,b1,b2,x3=em.BANDS['tess'];af.a1,af.a2,af.b1,af.b2=a1,a2,b1,b2
def phot(s_,rad):
    f=fits.open(glob.glob(f'tc/s{s_}/*.fits')[0]);h=f[1].data;w=WCS(f[2].header);x,y=w.all_world2pix(101.433141,-8.843198,0);t=h['TIME'];F=h['FLUX'];q=(h['QUALITY']==0)&np.isfinite(t)&(np.nansum(F,(1,2))!=0);t,F=t[q],F[q]
    yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);b=np.array([np.nanmedian(i[(r>3.6)&(i<=np.nanpercentile(i[r>3.6],40))]) for i in F]);a=r<rad;return t+56999.5,np.nansum(F[:,a],1)-b*a.sum(),f[0].header['CAMERA'],f[0].header['CCD'],b
def run(s_,rad,mode):
    t,f,cam,ccd,b=phot(s_,rad);exp={6:1800,33:600}.get(s_,200);o=[]
    sub=np.array([-.4,-.2,0,.2,.4])*exp/86400/P
    for e_,off in((1,0.),(2,PH2)):
        n0,n1=int(np.floor((t.min()-T0)/P-off)),int(np.ceil((t.max()-T0)/P-off))
        for c in range(n0,n1+1):
            h=((t-T0)/P-off-c)*P*24;k=abs(h)<5.5
            if (abs(h)<1.3).sum()<2.0*3600/exp or (h[k]<-2.8).sum()<3 or (h[k]>2.8).sum()<3:continue
            hh,y=h[k],f[k];y=y/np.median(y[abs(hh)>2.9]);g=np.ones(len(y),bool)
            if mode=='in':w_=hh<0.4
            elif mode=='out':w_=hh>-0.4
            else:w_=np.ones(len(hh),bool)
            def rs(p,full=False):
                ph=(hh-p[0]/60)/24/P-(0 if e_==1 else PH2-p2-PH2)*0
                base=ph if e_==1 else ph+p2
                m=np.mean([flux(((base+j)+.5)%1-.5,90-p[1],em.Q_TESS,.12) for j in sub],0);A=np.array([m,m*hh] if mode!='flat' else [m]).T;C=np.linalg.lstsq(A[g&w_],y[g&w_],rcond=None)[0];z=(y-A@C)*1e3;return z if full else z[g&w_]
            for _ in range(2):
                r=least_squares(rs,[0,5.],x_scale=[1,.2]);z=rs(r.x,True);g=abs(z)<4*1.48*np.median(abs(z[w_]))
            C=np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac))*2*r.cost/max(1,(g&w_).sum()-4));o.append((s_,e_,T0+P*(c+off),r.x[0],C[0],abs(r.x[1]),C[1],1.48*np.median(abs(z)),int(g.sum())))
    return o,(cam,ccd)
if __name__=='__main__':
    s_=int(sys.argv[1])
    for rad,mode in((1.6,'full'),(2.6,'full'),(1.6,'flat'),(1.6,'in'),(1.6,'out')):
        o,cc=run(s_,rad,mode);print('sector',s_,'camera/ccd',cc,'aperture',rad,mode)
        for e_ in(1,2):print('   ','main  ' if e_==1 else 'second',' '.join('%.1f:%+.2f(%.2f)/%.2f'%(a[2]-56999.5,a[3],a[4],a[5]) for a in o if a[1]==e_))
        if mode=='full' and rad==1.6:np.savetxt(f'own_{s_}.csv',np.array(o),delimiter=',',header='sector,eclipse,mjd_expected,late_min,err_min,edge_deg,err_deg,scatter_ppt,n',comments='',fmt='%.5f')
