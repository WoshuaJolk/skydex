"""Dark body plus one hidden normal star: range of the dark body's weight (cost below 2.71 above the best, visible star fixed at Gaia's weight and free within its error)"""
from light import *
for sid in RE:
    w=N[N.source_id==sid];q=w[w.solution_type!='SB1'].iloc[0];sb=w[w.solution_type=='SB1'];k=sb.iloc[0] if len(sb) else q;v=S.loc[sid];b=v.tentative_parallax_bias;P=q.period/365.25;i=np.radians(q.inclination)
    K=(k.semi_amplitude_primary,k.semi_amplitude_primary_error) if k.semi_amplitude_primary==k.semi_amplitude_primary else KE[sid]
    a1=K[0]*k.period*86400*np.sqrt(1-k.eccentricity**2)/(2*np.pi)/1.495979e8/np.sin(i);e1=a1*np.sqrt((K[1]/K[0])**2+(np.radians(q.inclination_error)/np.tan(i))**2+(k.eccentricity*k.eccentricity_error/(1-k.eccentricity**2))**2)
    a0=q.semi_major_axis/(q.parallax-b);e0=a0*np.sqrt((q.semi_major_axis_error/q.semi_major_axis)**2+(q.parallax_error/(q.parallax-b))**2+.01**2);Mg=v.phot_g_mean_mag-v.ag+5*np.log10((q.parallax-b)/100);m0=M.m1[sid];sm=max(.08,(M.m1_upper[sid]-M.m1_lower[sid])/2)
    d=np.linspace(0,2.4,121)[:,None];s=np.linspace(.2,1.1,91)[None];l=10**(-.4*(MG(s)-Mg));x=d+s;C=np.full(x.shape,1e9)
    for m1 in np.linspace(m0-3*sm,m0+3*sm,41):a=((m1+x)*P*P)**(1/3);C=np.minimum(C,((a*x/(m1+x)-a1)/e1)**2+((a*(x/(m1+x)-l/(1+l))-a0)/e0)**2+((m1-m0)/sm)**2)
    j=np.unravel_index(C.argmin(),C.shape);ok=C<C.min()+2.71;print('%d best %.1f: dark %.2f + star %.2f; 90%% ranges dark %.2f to %.2f, star %.2f to %.2f'%(sid,C.min(),d[j[0],0],s[0,j[1]],d[ok.any(1)].min(),d[ok.any(1)].max(),s[0][ok.any(0)].min(),s[0][ok.any(0)].max()))
