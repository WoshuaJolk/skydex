# the entry's own function on some of our orbits; expected speeds and distance on the sky in 2027
import json,numpy as np, g62 as K, orbit
def sol(q,j): P=np.exp(q[0]); return dict(P_yr=P,P_d=P*365.25,Tp_rel_d=q[2]*P*365.25,e=q[1],om_deg=np.degrees(q[3]),Om_deg=np.degrees(q[4]),inc_deg=np.degrees(q[5]),m2_mj=np.exp(q[6]),plx_use_mas=K.PLX,jit_a_mas=j['G'],jits_r_ms={'HARPS03':j['H']},include_cf=True)
F=json.load(open('mass_all_cf_n.json')); s0=K.SJ['solutions']['cf_e45']; print("entry's own function, entry's 19.2 MJ orbit: dBIC %.1f 2dLL %.1f"%(s0['dBIC_tot'],s0['2dLL_tot']))
for m,em,c,q,j in sorted(F,key=lambda r:r[0]):
    if em==.45 and m in(5,6,8,10,75,100): z=K.V.evaluate_solution(K.A,K.R,K.MS,None,sol(np.array(q),j)); print('  %g MJ, P %.0f, e %.2f: dBIC %.1f 2dLL %.1f node %.1f'%(m,np.exp(q[0]),q[1],z['dBIC_tot'],z['2dLL_tot'],z['d2LL_node_all']))
for f in('drop_cf_u','own_cf_u'):
    for em in(.45,.75,.95):
        Z=[r for r in json.load(open('mass_%s.json'%f)) if r[1]==em]; b=min(r[2] for r in Z)
        for m,_,c,q,j in sorted(Z):
            if c-b<4:
                q=np.array(q); v=K.vel(q,np.array([2012.4,2013.15,2027.2])-2017.5); x,n=K.sky(q,np.array([2027.2-2017.5])); a=np.hypot(x[0],n[0])*K.a0(q)*(K.MS+m*K.MJ)/(m*K.MJ); print(f,'e<%.2f %4g MJ +%.1f P %.0f: speed 2027 minus 2013 %+.0f m/s, distance %.2f arcsec'%(em,m,c-b,np.exp(q[0]),v[2]-v[1],a/1000))
