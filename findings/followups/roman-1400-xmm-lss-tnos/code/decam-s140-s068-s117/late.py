"""Do the orbits predict the later Roman positions (published separately, never used here)? Also barycentric elements and the tables for verify.py."""
import csv,pickle,numpy as np; from orb import *
IDX=['R1400-S140','R1400-S068','R1400-S117']; R=[r for r in csv.DictReader(open('../lra/positions.csv')) if r['id'] in IDX and r['part']=='later']
print('Roman ephemeris range',ROM.x[0],ROM.x[-1]); q=np.array([[float(v) for v in r.values()] for r in csv.DictReader(open('../lra/roman.csv'))]); RM=CubicHermiteSpline(q[:,0],q[:,1:4],q[:,4:7]); tt=np.linspace(61397.2,61401.7,7); print('two Roman ephemerides differ by km',np.abs(RM(tt)-ROM(tt)).max()*1.496e8 if ROM.x[-1]>61401.7 else 'n/a')
SM=GMS*(sum(M.values())); out=[]; orb=[]
for i in IDX:
    o=objs([i])[i]; r=[x for x in R if x['id']==i]; t=utc2tdb([float(x['mjd_utc_mid']) for x in r]); ob=RM(t); y=o.proj(o.unit(np.array([float(x['ra_deg']) for x in r]),np.array([float(x['dec_deg']) for x in r]))); er=np.hypot([float(x['err_mas'])/1000 for x in r],.006)
    pf,ch=pickle.load(open(f'orbit_{i}.pkl','rb')); pj,cj=pickle.load(open(f'final_{i}.pkl','rb')); f=lambda p:o.proj(o.sky(p,t,ob)[0])
    for n,p,c in(('frozen',pf,ch),('final',pj,cj)):
        d=y-f(p); sp=np.array([f(k) for k in c[::20]]).std(0).max(); print(i,n,'n',len(r),'mean resid mas',(1000*d.mean(0)).round(1),'rms',(1000*d.std(0)).round(1),'chi2',round(((d/er[:,None])**2).sum(),1),'/',2*len(r),'forecast sigma mas',round(1000*sp,1))
        if n=='frozen': D=d
        else: E=d
    for x,a,b,e in zip(r,D,E,er): out.append([i,x['mjd_utc_mid'],x['ra_deg'],x['dec_deg'],f'{1000*e:.1f}',*(f'{1000*k:.1f}' for k in(*a,*b)),x['exposure']])
    def bary(p):
        x,v=o.state(p); rr=np.linalg.norm(x); En=v@v/2-SM/rr; a=-SM/2/En; h=np.cross(x,v); e=np.sqrt(1+2*En*(h@h)/SM**2); ep=np.radians(23.4392911); return a,e,np.degrees(np.arccos(h@np.array([0,-np.sin(ep),np.cos(ep)])/np.linalg.norm(h))),a*(1-e),rr
    B=bary(pj); S=np.array([bary(k) for k in cj]).std(0); Hh=o.elems(pj); print('   barycentric a e i q r',np.round(B,4),'+-',S.round(4)); x,v=o.state(pj); xs,vs=EPH['sun'](T0),EPH['sun'](T0,1)
    orb.append([i,T0,*[f'{k:.12f}' for k in(*x,*v,*xs,*vs)],*[f'{k:.5f}' for k in B],*[f'{k:.5f}' for k in S]])
w=csv.writer(open('later_roman.csv','w',newline='')); w.writerow('object,mjd_utc_mid,ra_deg,dec_deg,err_mas,frozen_dx_mas,frozen_dy_mas,final_dx_mas,final_dy_mas,exposure'.split(',')); w.writerows(out)
w=csv.writer(open('orbits.csv','w',newline='')); w.writerow('object,epoch_mjd_tdb,x_au,y_au,z_au,vx_au_d,vy_au_d,vz_au_d,sun_x_au,sun_y_au,sun_z_au,sun_vx,sun_vy,sun_vz,a_bary_au,e_bary,i_deg,q_bary_au,r_bary_au,a_err,e_err,i_err,q_err,r_err'.split(',')); w.writerows(orb)
