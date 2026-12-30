"""Velocities from the re-reduced SOAR spectra (one shape per line for all twelve), the moonlit sky as a check of the wavelength scale."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from scipy.special import wofz
C=299792.458; Z=np.load('soar_spectra.npz'); R=list(csv.DictReader(open('soar_frames.csv'))); N=[r['frame'] for r in R]; vb=np.array([float(r['bary']) for r in R])
AIR={'Hb':4861.33,'Hg':4340.47,'Hd':4101.74,'He':3970.07,'H8':3889.05,'H9':3835.38}; HW={'Hb':3500,'Hg':3500,'Hd':3500,'He':1800,'H8':1800,'H9':1800}
def voigt(x,a,s,g): z=1j*g/(s*2**.5); return a*wofz(x/(s*2**.5)+z).real/wofz(z).real
def vel(lines,N=N):
    B=[]
    for i,n in enumerate(N):
        w,f,e=Z[n+'_w'],Z[n+'_f'],Z[n+'_e']
        for l in lines:
            x=(w/AIR[l]-1)*C; k=abs(x)<HW[l]
            if l=='He': k&=abs(w-3933.7)>8
            m=np.median(f[k]); fm=f/m; B.append((i,l,x[k],fm[k],np.maximum(e[k]/m,.004),HW[l]))
    n=len(N); L=list(lines)
    def res(p):
        o=[]
        for i,l,x,y,e,hw in B:
            a,ls,lg=p[n+3*L.index(l):n+3*L.index(l)+3]; t=1-voigt(x-p[i],a,np.exp(ls),np.exp(lg)); A=np.c_[t,t*x/hw,t*(x/hw)**2]/e[:,None]; o.append(A@np.linalg.lstsq(A,y/e,rcond=None)[0]-y/e)
        return np.concatenate(o)
    r=least_squares(res,[-150.]*n+[.6,5.5,6.2]*len(L),loss='soft_l1',f_scale=2.,x_scale=[50.]*n+[.1,.3,.3]*len(L),bounds=([-700.]*n+[.05,4.1,3.]*len(L),[600.]*n+[1.,7.3,8.]*len(L)),max_nfev=60)
    c=np.linalg.pinv(r.jac.T@r.jac); red=2*r.cost/(len(r.fun)-len(r.x)); return r.x[:n],np.sqrt(np.diag(c)[:n]*max(red,1)),red
def sky():
    """shift of the moonlit sky in each frame against the mean of all frames (km/s), after the lamp correction"""
    gr=np.arange(np.log(3950),np.log(4850),1e-4); F=[]
    for n in N: y=np.interp(gr,np.log(Z[n+'_w']),Z[n+'_s']); F.append(y/np.convolve(np.pad(y,200,'edge'),np.ones(401)/401,'valid')-1)
    F=np.array(F); o=np.zeros(len(N))
    from scipy.interpolate import CubicSpline
    for _ in range(3):
        T=np.mean([CubicSpline(gr,f)(gr+s/C) for f,s in zip(F,o)],0); d=np.gradient(T,gr)
        for i in range(len(N)): y=CubicSpline(gr,F[i])(gr+o[i]/C); k=slice(300,-300); A=np.c_[d[k],T[k],np.ones(len(T[k]))]; c=np.linalg.lstsq(A,y[k],rcond=None)[0]; o[i]-=c[0]/c[1]*C
    return o-o.mean()
if __name__=='__main__':
    v,e0,red=vel(AIR); jk=np.array([vel([l for l in AIR if l!=q])[0] for q in AIR]); ej=np.sqrt(5/6*((jk-jk.mean(0))**2).sum(0)); s=sky(); sg=s
    ent=list(csv.DictReader(open('entry/soar_2018.csv'))); T=np.array([float(r['bjd']) for r in R]); ph=(2.045216*(T-9000)-.16)%1
    print('reduced chi2 %.2f'%red); W=[]
    for i,r in enumerate(R):
        e=np.hypot(max(e0[i],ej[i]),3); W.append((r['frame'],r['night'],r['bjd'],round(ph[i],4),round(v[i]+vb[i],1),round(e,1),round(s[i],1),r['light_mid'],r['seeing_fwhm_arcsec'],ent[i]['published_velocity_read_from_figure'],ent[i]['error'])); print(W[-1],'entry own',ent[i]['own_reduction'],'ej %.1f e0 %.1f'%(ej[i],e0[i]))
    with open('soar_v.csv','w') as h: w=csv.writer(h); w.writerow('frame,night,bjd,phase,v,err,sky_shift,light,seeing,published,published_err'.split(',')); w.writerows(W)
