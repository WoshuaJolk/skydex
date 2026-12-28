# Step 2: the closest pass of every shortlisted star to each spacecraft, with 90% ranges from 2,000 random draws of the measurements.
# Reads the tables in this folder, writes passes.csv. Takes about 20 seconds; needs numpy and pandas.
import os,numpy as np,pandas as pd
from galaxy import meet
from probes import P
D=os.path.dirname(os.path.abspath(__file__))+'/'; rng=np.random.default_rng(11); N=2000; g=lambda value,error:rng.normal(value,error,N)
rd=lambda f:pd.read_csv(D+f,dtype={'source_id':str})
src=rd('stars.csv').set_index('source_id'); near=rd('nearby.csv'); comp=rd('companions.csv').set_index('source_id'); wd=rd('g203-47.csv').iloc[0]; short=rd('shortlist.csv')

# Blended doubles whose Gaia distance is false: they look very near but are far too faint for that. The last one was found by eye.
false=(src.ruwe>20)&(src.ipd_frac_multi_peak>=40)&(src.phot_g_mean_mag+5*np.log10(src.parallax/100)>12)
bad=set(src.index[false])|{'6886630929834585472'}
def gaia(r): return (r.ra,r.dec,g(r.parallax,r.parallax_error),g(r.pmra,max(r.pmra_error,.02)),g(r.pmdec,max(r.pmdec_error,.02)),g(r.radial_velocity,max(r.radial_velocity_error,.3)))
S={i:gaia(src.loc[i]) for i in short.source_id.unique() if i not in bad and i in src.index}
dropped=sorted(bad&set(short.source_id))

# The nearest stars: motions and speeds from Gaia DR4's table of stars within 10 parsecs.
def nearby(k): r=near[near.common_name.fillna(near.simbad)==k].iloc[-1]; return (r.ra,r.dec,g(r.parallax,r.parallax_error),g(r.pmra,r.pmra_error),g(r.pmdec,r.pmdec_error),g(r.rv_spect,max(r.rv_spect_tot_error,.2)))
for name,k in {'GJ 445':'G 254-29','Ross 248':'HH And','Proxima Cen':'Proxima Cen',"Barnard's star":"Barnard's Star",'Ross 128':'FI Vir','Ross 154':'Ross 154','UCAC4 642-113039':'UCAC4 642-113039','GJ 411':"Lalande 21185"}.items(): S[name]=nearby(k)

# Doubles and triples: use the motion of the centre of mass, not of one star. f is the share of the mass in the second star.
def pair(a,b,f,rv,erv,plx,ef=.04):
    A,B=[src.loc[i] if i in src.index else comp.loc[i] for i in(a,b)]; F=np.clip(g(f,ef),.02,.98)
    return (A.ra+(B.ra-A.ra)*f,A.dec+(B.dec-A.dec)*f,g(plx,.03),A.pmra*(1-F)+B.pmra*F,A.pmdec*(1-F)+B.pmdec*F,g(rv,erv))
for i in ('2264839952875245696','2264839957167921024','4490721567370064896','2007876324466455040','6768014417135465984','4237555510387302400','5853498713190525696','1926461164913660160','2078105327586616704','4472832822427129472','3796072592206250624','4075141768785646848','1952802469918554368','511134510185315200','469331318626249600','469332074538059008','2021076270851557504','2021076236491824768'): S.pop(i,None)
S['TOI-1452 (pair)']=pair('2264839957167921024','2264839952875245696',.476,-33.8,.5,32.785,.015)
F=np.clip(g(.24,.04),.1,.4); S['TYC 992-192-1 (triple)']=(263.2805,9.2437,g(31.62,.03),29.221*(1-F)+25.811*F,-15.351*(1-F)+2.890*F,g(-25.0,1.2))
F=np.clip(g(.395,.012),.33,.45); S['Kruger 60 (pair)']=(336.99119,57.69389,g(247.05,.08),-820.883+23.734*F,-219.421-465.249*F,g(-34.2,.7))
F=np.clip(g(.29,.03),.15,.45); S['HD 190412 (quadruple)']=(301.1931,1.1565,g(30.90,.05),g(-1.57,.3)*(1-F)+g(-.721,.05)*F,g(-27.33,.3)*(1-F)+g(-28.183,.05)*F,g(-55.34,.6))
S['h1 Sgr (triple)']=pair('6767920580693895808','6768014417135465984',.12,-28.8,.3,12.55)
S['TYC 3148-1740-1 + white dwarf']=pair('2078105327586616704','2078105327586616832',.42,-60.3,.8,36.614,.05)
S['511134510185315200 (pair)']=pair('511134510185315200','511134510194410496',.53,-59.7,1.5,18.0)
S['2021076236491824768 (pair)']=pair('2021076236491824768','2021076270851557504',.45,-34.27,.8,12.415)
F=.36; a,b=pair('469331318626249600','469331318620555136',.48,-35.07,1.5,18.03),src.loc['469332074538059008']; S['469331318626249600 (triple)']=(a[0],a[1],a[2],a[3]*(1-F)+b.pmra*F,a[4]*(1-F)+b.pmdec*F,g(-35.9,1.0))
S['G 203-47 (red dwarf + white dwarf)']=(wd.ra,wd.dec,g(wd.parallax,wd.parallax_error),g(wd.pmra,.05),g(wd.pmdec,.05),g(wd.radial_velocity,.5))

# Extra versions of four systems, printed by reproduce.py. TYC 992-192-1 and Kruger 60: right ascension, declination, parallax, motion (and speed).
# HD 190412: motion east, motion north, speed.
R4={'TYC 992-192-1':(263.2805,9.2437,31.62,28.40,-10.97),
    'Kruger 60':{'A':(336.99119,57.69389,247.05,-820.883,-219.421,-36.2),'pair':(336.99119,57.69389,247.05,-820.883+23.734*.395,-219.421-465.249*.395,-34.2)},
    'HD 190412':{'Hipparcos to Gaia':(-1.57,-27.33,-55.34),'white dwarf alone':(-.721,-28.183,-55.34),'Tycho-2':(-.6,-25.8,-55.34)}}

def table():
    R=[]
    for k,s in S.items():
        a=[np.broadcast_to(np.asarray(x,float),N) for x in s]
        for p in P:
            d0,t0,_=meet(*[x[:1] for x in a],w=P[p][0],grav=False)
            if t0[0]<0 or d0[0]>20: continue
            d,t,v=meet(*a,w=P[p][0],steps=70); m=np.median(d)
            if m<1.3 and np.median(t)<5000: R.append((p,k,*np.percentile(d,[5,50,95]),*np.percentile(t,[5,50,95]),np.median(v),s[2].mean(),s[5].mean()))
    return pd.DataFrame(R,columns='probe star d5 d d95 t5 t t95 v plx rv'.split())
if __name__=='__main__': table().to_csv(D+'all.csv',index=False)
