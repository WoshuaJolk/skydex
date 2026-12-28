"""Orbit numbers of the best solution."""
import json;from var import *
V=json.load(open('var.json'))
for nm in('best, restart','masses 0.85+0.47','light pair 0.30+0.57'):
    q=np.array(next(x for n,c,x in V if n==nm));m1,m2,m3=q[:3];M=m1+m2;Mt=M+m3
    # mean outer period from the times themselves: strongest swing period of the noiseless eclipse times
    tc,y,d,f=fc(q,-6000,6000);t=tc[f];k=np.round((t-t[0])/np.median(np.diff(t)));o=t-np.polyval(np.polyfit(k,t,1),k)
    Ps=np.linspace(60,75,6001);A=[np.abs((o*np.exp(-2j*np.pi*t/p)).sum()) for p in Ps];Pm=Ps[int(np.argmax(A))]
    # tilt cycle: spacing of depth minima centres
    tl,_,dl,fl=fc(q,-12000,6000);tl=tl[fl];lowt=tl[dl[fl]<2.5];gr=np.split(lowt,np.flatnonzero(np.diff(lowt)>1000)+1);c=[x.mean() for x in gr if len(x)>30][:-1];ao=(Mt*(Pm/365.25)**2)**(1/3)
    i,io,O=np.radians([q[7],q[12],q[13]]);tilt=np.degrees(np.arccos(np.cos(i)*np.cos(io)+np.sin(i)*np.sin(io)*np.cos(O)))
    print(nm,'mean outer period %.2f d; cycle %.2f yr; middle of the low phases'%(Pm,np.mean(np.diff(c))/365.25),yr(np.array(c)).round(1),'tilt %.2f'%tilt,'m3/(m1+m2) %.3f'%(m3/M),'outer orbit %.3f au; third star passes %.1f solar radii from the line'%(ao,abs(ao*RS*np.cos(io))),'speed swing of pair %.1f, of third star %.1f, of star 1 %.0f km/s'%(29.785*m3/Mt**(2/3)*(Pm/365.25)**(-1/3),29.785*M/Mt**(2/3)*(Pm/365.25)**(-1/3),212.9*m2/M**(2/3)*q[3]**(-1/3)))

    s=f&(tc+T0>2461400)&(tc+T0<2461460);print('   main eclipses',[(round(float(a+T0),4),round(float(b),2)) for a,b in zip(tc[s],d[s])]);s=~f&(abs(y-2027.02)<.03);print('   second eclipses',[(round(float(a+T0),4),round(float(b),2)) for a,b in zip(tc[s],d[s])])
import pandas as pd
a=pd.read_csv('gaia_dr4.csv');A=a.iloc[0];B=a.iloc[1];r=10**(-.4*(B.phot_g_mean_mag-A.phot_g_mean_mag));cd=np.cos(np.radians(A.dec))
x,y=(B.ra-A.ra)*cd*3600,(B.dec-A.dec)*3600;hx,hy=1.038*np.sin(np.radians(253)),1.038*np.cos(np.radians(253));D=1000/B.parallax
print('share of G light: fainter star %.3f; separation 2017.5 %.2f arcsec at %.0f deg (Hipparcos 1991.25: 1.04 at 253)'%(r/(1+r),np.hypot(x,y),np.degrees(np.arctan2(x,y))%360))
print('relative motion mas/yr: Gaia (%.1f, %.1f); from the positions 1991 to 2017 (%.1f, %.1f)'%(B.pmra-A.pmra,B.pmdec-A.pmdec,(x-hx)/26.25*1e3,(y-hy)/26.25*1e3))
v=4.74*np.hypot(B.pmra-A.pmra,B.pmdec-A.pmdec)/B.parallax;R=np.hypot(x,y)*D;print('sky separation %.0f au, sky speed %.1f km/s, escape speed for 2.8 Msun at that distance %.1f km/s'%(R,v,42.12*np.sqrt(2.8/R)))
