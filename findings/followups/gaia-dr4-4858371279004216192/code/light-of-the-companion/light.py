"""Does the companion shine? Orbit on the sky / orbit from the speeds"""
import pandas as pd,numpy as np
N=pd.read_csv('nss.csv');S=pd.read_csv('src.csv').set_index('source_id');M=pd.read_csv('mass.csv').set_index('source_id');n=100000
E=[l.split() for l in open('eem.txt') if l[:1] in 'FGKM' and len(l.split())>30];hd=next(l for l in open('eem.txt') if l.startswith('#SpT')).split();iM,iG=hd.index('Msun'),hd.index('M_G')
T=np.array(sorted({(float(e[iM]),float(e[iG])) for e in E if e[iM][0].isdigit() and e[iG][0].isdigit()}));MG=lambda m:np.interp(m,T[:,0],T[:,1])
RE={1874164131285937408:1.004,3082412751767070720:1.032,3138415654972991488:.982,345412574298262656:1.013,4798783250633738496:1.093,4858371279004216192:1.045,585288662443369344:1.044};KE={345412574298262656:(11.0,.8)}
def m2of(f,m1):
    m=np.full(n,1.5)
    for _ in range(80):m=(f*(m1+m)**2)**(1/3)
    return m
R=[]
if __name__=='__main__':
    for sid,re_ in RE.items():
        g=np.random.default_rng(1);G=lambda v,e:v+e*g.normal(size=n);w=N[N.source_id==sid];o=w[w.solution_type!='SB1'].iloc[0];sb=w[w.solution_type=='SB1'];k=sb.iloc[0] if len(sb) else o;s=S.loc[sid]
        K=(k.semi_amplitude_primary,k.semi_amplitude_primary_error) if k.semi_amplitude_primary==k.semi_amplitude_primary else KE[sid]
        i=np.radians(G(o.inclination,o.inclination_error));a1=G(*K)*k.period*86400*np.sqrt(1-G(k.eccentricity,k.eccentricity_error)**2)/(2*np.pi)/1.495979e8/np.sin(i);a0=G(o.semi_major_axis,o.semi_major_axis_error);px=G(o.parallax,o.parallax_error);m1=M.m1[sid];P=o.period/365.25
        rr,rc=(a0/(px-z)/a1 for z in(0,s.tentative_parallax_bias));m2=m2of(a1**3/P**2,m1);B=m2/(m1+m2);be=B*(1-rc);fl=be/(1-be);md=m2of((a0/(px-s.tentative_parallax_bias))**3/P**2,m1)
        Mg=s.phot_g_mean_mag-s.ag+5*np.log10((o.parallax-s.tentative_parallax_bias)/100)
        R.append((np.median(fl),fl.std(),M.fluxratio[sid],(M.fluxratio_upper[sid]-M.fluxratio_lower[sid])/2))
        print('%d m1 %.2f MG %.2f | ratio raw %.3f offset %.3f +- %.3f (entry %.3f) | M2 speeds %.2f+-%.2f, sky if dark %.2f+-%.2f | light %.3f +- %.3f, Gaia table %.3f (%.3f to %.3f)'%(sid,m1,Mg,np.median(rr),np.median(rc),rc.std(),re_,np.median(m2),m2.std(),np.median(md),md.std(),np.median(fl),fl.std(),M.fluxratio[sid],M.fluxratio_lower[sid],M.fluxratio_upper[sid]))
    R=np.array(R)
    for nm,v,e in(('own',R[:,0],R[:,1]),('Gaia table',R[:,2],R[:,3])):w=1/e**2;print(nm,'mean light %.4f +- %.4f'%((v*w).sum()/w.sum(),w.sum()**-.5))
