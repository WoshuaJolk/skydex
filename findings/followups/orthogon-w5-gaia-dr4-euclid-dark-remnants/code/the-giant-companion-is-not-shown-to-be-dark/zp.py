"""Parallax correction measured from Gaia binaries whose companion gives (almost) no light: sky orbit = speed orbit x (parallax + z), so z = a0/a1 - parallax."""
import csv,glob,sys,numpy as np
from collections import defaultdict
G={r['source_id']:r for f in glob.glob('g_*.csv') for r in csv.DictReader(open(f))}
F=['parallax','parallax_error','period','eccentricity','semi_major_axis','semi_major_axis_error','inclination','inclination_error','semi_amplitude_primary','semi_amplitude_primary_error','gof','significance'];K=['phot_g_mean_mag','bp_rp','tentative_parallax_bias','ag','ecl_lat']
D=[];S=[]
for r in csv.DictReader(open('o.csv')):
    g=G.get(r['source_id'])
    try:D.append([float(r[k]) for k in F]+[float(g[k]) if g[k] else np.nan for k in K]);S.append(r['source_id'])
    except Exception:pass
D=np.array(D);S=np.array(S);p,ep,P,e,a0,ea,i,ei,k,ek,gof,sig,g,bp,zt,ag,lat=D.T;zt=-zt;ag=np.nan_to_num(ag).clip(0)
si=np.sin(np.radians(i));a1=k*P/365.25*np.sqrt(1-e*e)/(2*np.pi*4.74047)/si;rel=np.hypot(np.hypot(ea/a0,ek/k),abs(np.radians(ei)/np.tan(np.radians(i))));z=a0/a1-p;ez=np.hypot(a0/a1*rel,ep)
MG=g-ag+5*np.log10((p+.05).clip(.01)/100)
f=a1**3/(P/365.25)**2;m=np.full(len(f),1.)
for _ in range(60):m=(f*(1.3+m)**2)**(1/3)       # companion for a 1.3-sun giant
def wmed(x,w):o=np.argsort(x);c=np.cumsum(w[o]);return x[o][np.searchsorted(c,c[-1]/2)]
def est(s,rng=np.random.default_rng(1)):
    x,w=z[s],1/np.hypot(ez[s],.01)**2;b=[wmed(x[j],w[j]) for j in (rng.integers(0,len(x),len(x)) for _ in range(300))];r=((p+z)/(p+zt))[s];return wmed(x,w),np.std(b)
base=(abs(gof)<4)&(sig>40)&(abs(i-90)<55)&(e<.9)&(ez<.06)&np.isfinite(bp)&np.isfinite(zt)&(P>100)
if __name__=='__main__':
    q=base&(MG<1.);print('orbits',len(z),'giants kept',q.sum())
    def line(lab,s):
        if s.sum()<15:print('%-52s n %d'%(lab,s.sum()));return
        a,b=est(s);v=(a0/a1/(p+zt))[s];w=1/(rel[s]**2+(ep[s]/(p[s]+zt[s]))**2);print('%-52s n %5d measured correction %.4f +- %.4f | Gaia table %.4f | sky/speed ratio with the table %.3f'%(lab,s.sum(),a,b,np.median(zt[s]),wmed(v,w)))
    for lo,hi in((0,.2),(.2,.35),(.35,.5),(.5,.7),(.7,.9),(.9,1.2),(1.2,2)):line('companion %.2f-%.2f suns'%(lo,hi),q&(m>=lo)&(m<hi))
    L=q&(m<.7);print('--- companions below .7 suns')
    for a,b in((8,10),(10,11),(11,11.5),(11.5,12),(12,12.5),(12.5,13),(13,14.5)):line('G %.1f-%.1f'%(a,b),L&(g>=a)&(g<b))
    for a,b in((.9,1.1),(1.1,1.2),(1.2,1.3),(1.3,1.45),(1.45,1.6),(1.6,1.85),(1.85,3)):line('G 11-12.5 colour %.2f-%.2f'%(a,b),L&(g>11)&(g<12.5)&(bp>=a)&(bp<b))
    for a,b in((.05,.3),(.3,.45),(.45,.6),(.6,.8),(.8,1.1),(1.1,1.5)):line('G 11-12.5 parallax %.2f-%.2f'%(a,b),L&(g>11)&(g<12.5)&(p>=a)&(p<b))
    for a,b in((100,400),(400,800),(800,1300),(1300,1900),(1900,3000)):line('G 11-12.5 period %d-%d'%(a,b),L&(g>11)&(g<12.5)&(P>=a)&(P<b))
    line('like the giant: G 11.2-12.2 colour 1.4-2 par .25-.5',L&(g>11.2)&(g<12.2)&(bp>1.4)&(p>.25)&(p<.5))
    line('  and period 1000-3000',L&(g>11.2)&(g<12.2)&(bp>1.4)&(p>.25)&(p<.5)&(P>1000)&(P<3000))
    line('like flagship w6a: G 12.6-13.4 colour 1.15-1.5',base&(m<.7)&(MG<3.2)&(g>12.6)&(g<13.4)&(bp>1.15)&(bp<1.5))
    j=np.where(S=='2917354822118727680')[0];print('the giant: z needed for a dark companion',z[j],'+-',ez[j],'table',zt[j])
    w=csv.writer(open('pts_pop.csv','w'));w.writerow(['companion','ratio']);zc=.055;s0=q&(p>.2)
    for lo,hi in((.2,.3),(.3,.4),(.4,.5),(.5,.6),(.6,.7),(.7,.8),(.8,.9),(.9,1.),(1.,1.2),(1.2,1.4),(1.4,1.7),(1.7,2.),(2.,2.5),(2.5,3.)):
        s=s0&(m>=lo)&(m<hi);v=(a0/a1/(p+zc))[s];wt=1/(rel[s]**2+(ep[s]/(p[s]+zc))**2);print('plot: companion %.1f-%.1f n %d ratio %.3f'%(lo,hi,s.sum(),wmed(v,wt)));w.writerow([round((lo+hi)/2,2),round(wmed(v,wt),3)])
    print('the giant, companion for a 1.3-sun giant %.2f'%m[j][0])
