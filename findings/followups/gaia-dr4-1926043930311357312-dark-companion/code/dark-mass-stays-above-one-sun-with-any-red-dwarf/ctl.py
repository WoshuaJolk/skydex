# controls for the light test: ordinary single stars of the same colour, as they are and with the light of a red dwarf added; and the dark mass for a wide range of the visible star's mass
import scen; from scen import *
R=[r for r in csv.DictReader(open('ctl.csv'))]; g=lambda r,k:float(r[k]); C=[]
for r in R:
    try: v=np.array([g(r,k) for k in('phot_g_mean_mag','phot_bp_mean_mag','phot_rp_mean_mag','j_m','h_m','ks_m','w1mpro','w2mpro')])
    except ValueError: continue
    if 1.33<v[1]-v[2]<1.6 and v[6]>8: C.append(v-5*np.log10(100/g(r,'parallax'))+5*np.log10(100/1.56))
rng=np.random.default_rng(2); rng.shuffle(C); C=np.array(C)[:300]; G=np.arange(.5,.761,.02)
def d(v,x,ex=np.r_[.3,.15]): # change of the best chi-square when a red dwarf of mass x is allowed for
    scen.OBS=v; a=min(sed(m,0)[0] for m in G); return a,min(sed(m,x)[0] for m in G)-a
scen.EXT=EXT; keep=OBS.copy(); print('control stars',len(C))
base=np.array([[d(v,x)[1] for x in(.3,.4,.5)] for v in C]); c0=np.array([d(v,.3)[0] for v in C]); print('single stars: chi2 median %.1f, 95%% %.1f (target %.1f)'%(np.median(c0),np.percentile(c0,95),d(keep,.3)[0]))
for i,x in enumerate((.3,.4,.5)):
    P_=np.array([-2.5*np.log10(10**(-.4*v)+10**(-.4*(mags(x)+5*np.log10(100/1.56)+.05))) for v in C]); w=np.array([d(v,x)[1] for v in P_]); t=d(keep,x)[1]; print('red dwarf %.1f: change of chi2 for the target %+.1f | single stars median %+.1f | with such a dwarf added median %+.1f; as high as the target: single %.2f, with dwarf %.2f'%(x,t,np.median(base[:,i]),np.median(w),(base[:,i]>=t).mean(),(w>=t).mean()))
scen.OBS=keep; h=lambda v:np.round(np.percentile(v,[2.5,50,97.5]),2).tolist(); print('dark mass (2.5, 50, 97.5%), parallax corrected / as listed')
for m in(.55,.6,.65,.7,.75):
    for x in(0,.2,.3): b=sed(m,x)[1]; A_,B_=[need(m,b,PL+k)-x for k in(.059,0)]; print('  visible %.2f red dwarf %.1f: %s / %s'%(m,x,h(A_),h(B_)))
mk=13.867-.03-5*np.log10(100/1.56); q=mk-7.5; print('mass from M_K %.2f (Mann et al. 2019): %.3f'%(mk,10**sum(a*q**i for i,a in enumerate([-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4]))))
