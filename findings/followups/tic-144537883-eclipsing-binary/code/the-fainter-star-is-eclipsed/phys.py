"""What each choice would mean: size and weight of the eclipsing body, speed of the star, and the orbit of the two stars"""
import numpy as np,pandas as pd,json
S=pd.read_csv('src.csv').set_index('source_id');D=pd.read_csv('src3.csv').set_index('source_id');a,b=5060766291366909184,5060766291363683968;f=.183;P=4.8072816
T=[(.1,.12),(.15,.18),(.2,.22),(.25,.27),(.3,.31)]   # weight, radius of red dwarfs (Suns), typical
K=lambda m1,m2:212.9*m2/(m1+m2)**(2/3)*P**(-1/3)
for nm,i in(('A',a),('B',b)):
    r=S.loc[i];pb=S.tentative_parallax_bias[b];px=r.parallax-pb;print(nm,'G %.2f parallax %.3f offset %.3f absolute G %.2f (no dust) | RV %.2f +- %.2f from %d transits, gof %.1f'%(r.phot_g_mean_mag,r.parallax,pb,r.phot_g_mean_mag+5*np.log10(px/100),r.radial_velocity,r.radial_velocity_error,r.rv_nb_transits,r.rv_renormalised_gof))
S['tentative_parallax_bias']=S.tentative_parallax_bias.fillna(S.tentative_parallax_bias[b])
print('DR3 peak-to-peak speed of A %.1f km/s from %d clean transits'%(D.rv_amplitude_robust[a],D.rv_nb_deblended_transits[a]))
for nm,l,R,m1 in(('A',1-f,1.25,1.05),('B',f,.76,.80)):
    d=.0133/l;k=np.sqrt(d);r2=k*R;m2=np.interp(r2,[t[1] for t in T],[t[0] for t in T]);print('%s eclipsed: its own light drops %.1f%%, small body %.2f Suns wide, about %.2f Suns heavy; speed swing K %.0f km/s, peak to peak %.0f; second eclipse %.2f%% of its light'%(nm,100*d,r2,m2,K(m1,m2),2*K(m1,m2),.13/l))
print('lightest star (0.08 Suns) around A: K %.1f, peak to peak %.1f km/s; K of 2.6 km/s (half of 5.2) means %.3f Suns'%(K(1.05,.08),2*K(1.05,.08),2.6/K(1.05,.02)*.02))
dpm=np.hypot(S.pmra[a]-S.pmra[b],S.pmdec[a]-S.pmdec[b]);px=S.parallax[a]-S.tentative_parallax_bias[a];s=1.058/px*1000;print('A and B: parallax difference %.3f +- %.3f mas, relative motion %.2f mas/yr = %.2f km/s, apart %.0f au on the sky, escape speed there %.1f km/s'%(S.parallax[a]-S.parallax[b],np.hypot(S.parallax_error[a],S.parallax_error[b]),dpm,4.74*dpm/px,s,42.12*np.sqrt(2.05/s)))
R=json.load(open('odds.json'));x=np.array([q[0] for _,S_ in R for q in S_]);print('plain mean of %d eclipses %.2f +- %.2f, on the B side of A %d; by sector'%(len(x),x.mean(),x.std(ddof=1)/len(x)**.5,(x>-.191).sum()),{k:round(float(np.mean([q[0] for q in S_])),2) for k,S_ in R})
