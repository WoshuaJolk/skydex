"""Balmer profile measurements in SDSS-V DR20 for J0838-5943."""
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
root = Path(__file__).resolve().parent
spectra = np.genfromtxt(root/'spectra.csv',names=True,delimiter=',',dtype=None,encoding='ascii')
epochs = np.genfromtxt(root/'epochs.csv',names=True,delimiter=',',dtype=None,encoding='ascii')
centers = {'Ha':6564.61,'Hb':4862.68,'Hg':4341.68}
c = 299792.458

def profile(mjd,line,hdu=5):
    r = spectra[(spectra['mjd']==mjd)&(spectra['line']==line)&(spectra['hdu']==hdu)]
    w,f,v = r['wave'],r['flux'],r['ivar']
    x = w-centers[line]
    side = (r['good']==1)&(abs(x)>=48)&(abs(x)<95)
    X = np.c_[np.ones(len(w)),x]
    A = X[side]*v[side,None]
    cov = np.linalg.inv(A.T@X[side])
    y = f-X@(cov@A.T@f[side])
    return w,y,v,r['good']==1,X,cov

def index(mjd,line,lo=0,hi=1250,zero=0,hdu=5):
    w,y,v,ok,X,cov = profile(mjd,line,hdu)
    def window(a,b):
        l,r = centers[line]*(1+(np.array([a,b])+zero)/c)
        return np.maximum(0,np.minimum(w+np.gradient(w)/2,r)-np.maximum(w-np.gradient(w)/2,l))*ok
    R,B = window(lo,hi),window(-hi,-lo)
    total = (R+B)@y
    val = (R-B)@y/total
    u = (R-B-val*(R+B))/total
    error = np.sqrt(np.sum(u[ok]**2/v[ok])+(u@X)@cov@(u@X))
    return val,error

def shape(mjd,line):
    # Compare peaks after allowing both to move together. This is a descriptive model.
    w,y,v,ok,_,_ = profile(mjd,line)
    vel = (w/centers[line]-1)*c
    m = ok&(abs(vel)<1400)
    def residual(a):
        mid,sep,sig,blue,red = a
        x = vel[m]-mid
        fit = blue*np.exp(-.5*((x+sep)/sig)**2)+red*np.exp(-.5*((x-sep)/sig)**2)
        return (fit-y[m])*np.sqrt(v[m])
    fit = least_squares(residual,[0,480,250,8,8],bounds=([-400,200,90,0,0],[400,900,650,100,100]))
    return fit.x

if __name__=='__main__':
    for e in epochs:
        phase = ((e['btjd']-3042.556358)*1440/126.6293746)%1
        print(e['mjd'],phase,'phase half width',e['exposure_s']/120/126.6293746)
    for line in centers:
        for a,b in [(0,1250),(200,1250),(0,900),(200,900)]:
            (x,u),(y,v) = [index(k,line,a,b) for k in (60375,60376)]
            print(line,a,b,'A1,err,A2,err,change/error',np.round([x,u,y,v,(x-y)/np.hypot(u,v)],4))
        for k in (60375,60376):
            print(k,'zeros -200 to +200 step 50',np.round([index(k,line,zero=z)[0] for z in range(-200,201,50)],3))
            print('daily coadd',np.round(index(k,line,hdu=1),3),'two peaks (mid,half spacing,width,blue,red)',np.round(shape(k,line),2))

def shift_test(line,free):
    # Free night-to-night motion, flux scale and pedestal in both models.
    parts = []
    for night in (60375,60376):
        w,y,v,ok,_,_ = profile(night,line)
        vel = (w/centers[line]-1)*c
        m = ok&(abs(vel)<1600)
        parts.append((vel[m],y[m],np.sqrt(v[m])))
    def residual(a):
        sep,width = a[:2]
        rows = []
        for j,(vel,y,weight) in enumerate(parts):
            mid,blue,pedestal = a[2+3*j:5+3*j]
            ratio = a[8+j] if free else a[8]
            x = vel-mid
            model = pedestal+blue*(np.exp(-.5*((x+sep)/width)**2)+ratio*np.exp(-.5*((x-sep)/width)**2))
            rows.extend((model-y)*weight)
        return np.array(rows)
    nr = 2 if free else 1
    fit = least_squares(residual,[530,380]+[0,8,0]*2+[1]*nr,
                        bounds=([200,90]+[-500,0,-10]*2+[0]*nr,[900,650]+[500,100,10]*2+[10]*nr))
    return 2*fit.cost,fit.x[8:]

def gaia_check():
    a = np.genfromtxt(root/'gaia.csv',delimiter=',',skip_header=1)
    for period,epoch in [(126.6293746,3042.556358),(126.6446651,3042.559075),(126.62933324,3056.890234)]:
        lag = ((a[:,1]-epoch)*1440+period/2)%period-period/2
        for width in (7,8.34,10):
            def diff(x):
                m = abs(x)<width
                return np.median(a[m,2])-np.median(a[~m,2]) if m.sum()>=4 else np.nan
            contrast = np.array([diff((lag+q+period/2)%period-period/2) for q in np.arange(1000)*period/1000])
            print("Gaia P,half-window,n,median contrast, phase rank among evaluable offsets",period,width,
                  sum(abs(lag)<width),round(diff(lag),4),sum(contrast>=diff(lag)),sum(np.isfinite(contrast)))

if __name__=="__main__":
    for line in centers:
        a,r = shift_test(line,False)
        b,t = shift_test(line,True)
        print(line,"shared and separate ratios, delta chi2",r,t,a-b)
    gaia_check()
