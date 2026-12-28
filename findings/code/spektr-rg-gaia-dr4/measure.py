"""Recomputes the numbers of the page from the small files beside it (no downloads).
Run: uv run --with numpy,scipy python measure.py      (a few seconds; writes numbers.json and residuals.csv)"""
import csv,json,numpy as np
from scipy.special import erf
from scipy.optimize import least_squares
AU=149597870.7; AS=206264.80624709636; J=json.load(open('geometry.json')); OUT={}
# 1. where the orbit puts Spektr-RG and how fast it should cross the field
u=lambda a:a/np.linalg.norm(a); S,SV,G,GV,SUN=[np.array(J[k]) for k in ('spektr_rg_position','spektr_rg_velocity','gaia_position','gaia_velocity','sun_position')]
d=S-G; los=u(d); ra,de=np.radians(J['detection']['ra_deg']),np.radians(J['detection']['dec_deg']); east=np.array([-np.sin(ra),np.cos(ra),0]); north=np.array([-np.sin(de)*np.cos(ra),-np.sin(de)*np.sin(ra),np.cos(de)])
off=-np.array([los@east,los@north])*AS; rate=((SV-GV)-((SV-GV)@los)*los)/np.linalg.norm(d)/86400*AS*1000; psi=np.radians(J['scan_angle_deg']); al=lambda e,n:e*np.sin(psi)+n*np.cos(psi); ac=lambda e,n:e*np.cos(psi)-n*np.sin(psi); e,n=rate@east,rate@north; V=al(e,n)
phase=np.degrees(np.arccos(u(SUN-S)@-los))
OUT.update(distance_million_km=np.linalg.norm(d)/1e6,detection_minus_orbit_arcsec=[off[0],off[1]],offset_arcsec=np.hypot(*off),offset_km=np.hypot(*off)/AS*np.linalg.norm(d),predicted_speed_along_mas_s=V,predicted_speed_across_mas_s=ac(e,n),phase_angle_deg=phase)
print(f"Spektr-RG {OUT['distance_million_km']:.3f} million km from Gaia; detection {OUT['offset_arcsec']:.1f} arcsec ({OUT['offset_km']:.0f} km) from the smooth orbit (east {off[0]:+.2f}, north {off[1]:+.2f}); predicted motion {V:.1f} mas/s along scan, {ac(e,n):+.1f} across")
# 2. the sky mapper: star in the middle column, second source in the last one
sm=[r for r in csv.DictReader(open('sky_mapper.csv')) if int(r['crossing'])==J['star']['crossing']]; x=np.array(sorted({float(r['along_mas']) for r in sm})); im=np.array([float(r['electrons']) for r in sm]).reshape(20,3)
START=(J['detection']['crossing']//2**17-J['star']['crossing']//2**17)*204.8e-6*60000/1.0   # difference of the two detection times (ms), Gaia scans 60 arcsec/s
print(f"sky mapper: {START:.0f} mas after the star from the detection times; brightest samples {x[im[:,1].argmax()]:.0f} (star) and {x[im[:,2].argmax()]:.0f} mas (second source)"); OUT['start_mas']=START
# 3. the astrometric detectors: shape of star and still neighbour common to AF2..AF8, one background and one star brightness per detector, one moving source
W=[r for r in csv.DictReader(open('windows.csv')) if int(r['crossing'])==J['star']['crossing']]; D=sorted({r['detector'] for r in W}); C={k:tuple(np.array([float(r[c]) for r in W if r['detector']==k]) for c in ('sample_place_mas','electrons','mid_exposure_s')) for k in D}
PIX=58.92; EXP=4.42; g=lambda q,s:(erf((q+PIX/2)/s/2**.5)-erf((q-PIX/2)/s/2**.5))/2
def star(q,p): return (1-p[2])*g(q,np.exp(p[0]))+p[2]*g(q,np.exp(p[1]))
def mover(q,p,v): return np.mean([star(q-o,p) for o in np.linspace(-.5,.5,15)*abs(v)*EXP],0)
def model(q,v,start):
    M=[];Y=[]
    for i,k in enumerate(D):
        a,y,t=C[k]; c=q[3]+q[4]*(i-3); m=np.zeros((len(a),2*len(D)+1+(v is not None))); m[:,2*i]=1; m[:,2*i+1]=star(a-c,q); m[:,2*len(D)]=star(a-c-q[5],q)
        if v is not None: m[:,-1]=mover(a-c-start-v*t,q,v)
        M.append(m);Y.append(y)
    return np.vstack(M),np.concatenate(Y)
def solve(v=None,start=START,detail=False):
    def f(q,full=False):
        M,Y=model(q,v,start); s=np.sqrt(np.maximum(Y,30)+20+(.03*Y)**2); c=np.linalg.lstsq(M/s[:,None],Y/s,rcond=None)[0]; r=(Y-M@c)/s
        return (r,c,np.sqrt(np.diag(np.linalg.pinv((M/s[:,None]).T@(M/s[:,None])))),M,Y,s) if full else np.r_[r,(q[0]-np.log(50))/.4,(q[1]-np.log(150))/.5,(q[2]-.2)/.2]
    q=least_squares(f,(np.log(50),np.log(150),.2,-20.,0.,-370.),x_scale=[.1,.1,.05,10,1,10],max_nfev=80).x; r,c,ec,M,Y,s=f(q,True); return (r@r,q,c,ec,M,Y,s)
c0=solve(); T8=C['AF8'][2][0]; P=np.arange(120.,301.,4.); Z=[solve((p-START)/T8) for p in P]; chi=np.array([z[0] for z in Z]); k=chi.argmin(); ok=P[chi<chi[k]+1]; z=Z[k]; v=(P[k]-START)/T8; err=np.hypot((ok[-1]-ok[0])/2,12.)/T8; ratio=z[2][-1]/np.median(z[2][1:2*len(D):2])
OUT.update(still_model_chi2=c0[0],samples=12*len(D),delta_chi2=chi[k]-c0[0],place_in_AF8_mas=P[k],place_range=[ok[0],ok[-1]],speed_mas_s=v,speed_error=err,light_ratio=ratio,light_ratio_error=z[3][-1]/np.median(z[2][1:2*len(D):2]),still_source_would_stay_at_mas=START)
print(f"detectors AF2 to AF8: without a moving source chi2 {c0[0]:.0f} for {12*len(D)} samples; with it {chi[k]:.0f}. In AF8, {T8:.1f} s later, it is {P[k]:.0f} mas after the star ({ok[0]:.0f} to {ok[-1]:.0f}); a still source would be at {START:.0f}. Speed {v:.1f} +- {err:.1f} mas/s; {ratio:.2f} +- {OUT['light_ratio_error']:.2f} of the star's light in the window")
out=csv.writer(open('residuals.csv','w'),lineterminator='\n'); out.writerow('detector mas_from_star electrons_minus_star_model error moving_source_model'.split()); fixed=z[4][:,:-1]@z[2][:-1]; mv=z[4][:,-1]*z[2][-1]
for i,kk in enumerate(D):
    for j in range(12): a=12*i+j; out.writerow([kk,'%.1f'%(C[kk][0][j]-z[1][3]-z[1][4]*(i-3)),'%.1f'%(z[5][a]-fixed[a]),'%.1f'%z[6][a],'%.1f'%mv[a]])
# 4. other passes over the place
R=list(csv.DictReader(open('passes.csv'))); cov=[r for r in R if float(r['stars_seen'])>.5]; seen=[r for r in cov if float(r['nearest_arcsec'])<.6]; nxt=sorted(float(r['nearest_arcsec']) for r in cov)[1]; OUT.update(passes_covering=len(cov),passes_with_detection=len(seen),mean_share_of_stars_seen=np.mean([float(r['stars_seen']) for r in cov]),mean_share_of_faint_stars_seen=np.mean([float(r['faint_stars_seen']) for r in cov]),next_nearest_detection_arcsec=nxt)
print(f"passes that covered the place {len(cov)}, with a detection within 0.6 arcsec: {len(seen)} (nearest on any other pass {nxt:.2f} arcsec); stars brighter than G 20.3 beside it recorded on {100*OUT['mean_share_of_stars_seen']:.0f}% of them, those of G 19.7 to 20.3 on {100*OUT['mean_share_of_faint_stars_seen']:.0f}%")
# 5. the same search in other crossings of this star and four neighbours (same place after the star, speeds -36 to -28 mas/s in steps of 1); a crossing recorded for two blended stars counts once
Q=list(csv.DictReader(open('controls.csv'))); val=lambda r:[float(r[k]) for k in ('chi2_without_mover','delta_chi2_with_mover','light_ratio')]; me=val([r for r in Q if int(r['crossing'])==J['star']['crossing'] and int(r['star_gaia_dr4'])==J['star']['gaia_dr4']][0]); o=[val(r) for r in {r['crossing']:r for r in Q if int(r['crossing'])!=J['star']['crossing']}.values()]; good=[r for r in o if r[0]<=me[0]]; hit=lambda z:sum(r[1]<=me[1] and .5*me[2]<r[2]<2*me[2] for r in z)
OUT.update(control_crossings=len(o),controls_as_strong_and_like_light=hit(o),controls_with_good_star_fit=len(good),of_these_as_strong=sum(r[1]<=me[1] for r in good))
print(f"other crossings searched {len(o)}: as strong and of like light in {hit(o)}; of the {len(good)} where the star alone fits as well as here, as strong in {OUT['of_these_as_strong']}")
# 6. chance that an unrelated one-time detection lies this near the predicted place and shows, by accident, light that fits such a speed
N=20535; PASSES=6   # all detections of this pass in the 9.7 x 9.7 arcmin field of one_time_detections.csv; predicted passes searched
near=sum(int(r['detections_within_4.2_arcsec']) for r in csv.DictReader(open('one_time_detections.csv')) if int(r['crossing'])!=J['detection']['crossing'])/N; near6=1-(1-near)**PASSES; share=hit(o)/len(o)
OUT.update(chance_place_one_pass=near,chance_place_six_passes=near6,share_with_accidental_mover=share,chance_both=near6*share)
print(f"chance: place {100*near:.1f}% a pass, {100*near6:.1f}% over {PASSES} passes; accidental mover {hit(o)} of {len(o)}; both {near6*share:.5f}, 1 in {1/near6/share:.0f}")
json.dump(OUT,open('numbers.json','w'),indent=1)
