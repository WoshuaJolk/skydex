"""Does HD 37044 carry the extra near-ultraviolet light of the proposed companions?"""
import csv,numpy as np
rng=np.random.default_rng(1)
def load(f):
    R=[r for r in csv.DictReader(open(f)) if r['mh_gspspec'] and r['nuv_artifact'] in('0','') and float(r['fov_radius'])<.55]
    g=lambda k:np.array([float(r[k]) for r in R])
    return dict(id=[r['source_id'] for r in R],G=g('phot_g_mean_mag'),c=g('bp_rp'),M=g('phot_g_mean_mag')+5*np.log10(g('parallax'))-10,mh=g('mh_gspspec'),lg=g('logg_gspspec'),T=g('teff_gspspec'),ebv=g('e_bv'),N=g('nuv_mag'),e=g('nuv_magerr'))
sel=lambda d,k:{a:(np.array(b)[k]) for a,b in d.items()}
S=load('self_nuv.csv');A=load('giants1_nuv.csv');D=load('dwarfs1_nuv.csv')
A=sel(A,(np.abs(A['M']-.55)<.6)&(A['mh']>-.5)&(A['mh']<.4)&(A['ebv']<.08)&(A['N']>14.5)&(np.array(A['id'])!='2909176963869265536'))
D=sel(D,(D['ebv']<.08)&(D['N']>14)&(np.abs(D['mh'])<.4))
def robust(X,y,n=30):
    k=np.ones(len(y),bool)
    for _ in range(n):
        p=np.linalg.lstsq(X[k],y[k],rcond=None)[0];r=y-X@p;s=1.4826*np.median(np.abs(r[k]-np.median(r[k])));k=np.abs(r)<3*s
    return p,r,s,k
c0=1.13
gx=lambda d,c:np.array([np.ones_like(c),c-c0,(c-c0)**2,d['M']-.55,d['mh'],d['ebv']-.03]).T
pg,rg,sg,kg=robust(gx(A,A['c']),A['N']-A['G'])
print(f"giants {len(A['N'])}: scatter {sg:.3f} mag, brighter than -3 sigma {np.mean(rg<-3*sg):.3f}, coeffs",pg.round(2))
dx=lambda M,mh,e:np.array([np.ones_like(M),M-4.6,(M-4.6)**2,mh,e-.03]).T
pd,rd,sd,kd=robust(dx(D['M'],D['mh'],D['ebv']),D['N']-D['G'])
dc=lambda M:np.array([np.ones_like(M),M-4.6,(M-4.6)**2]).T
pc,rc,sc,_=robust(dc(D['M']),D['c'])
print(f"dwarfs {len(D['N'])}: scatter {sd:.3f}, coeffs",pd.round(2),'colour',pc.round(3),round(sc,3))
one=lambda d,c:(gx(d,c)@pg)
alone=S['G']+one(S,S['c'])
print('target NUV',S['N'],'predicted for a single giant of its colour',alone.round(3),'difference',(S['N']-alone).round(3),'in sigma',((S['N']-alone)/sg).round(2),'mh',S['mh'])
z=rg/sg;x=((S['N']-alone)/sg)[0];print('share of control giants fainter than it by residual',np.mean(z>x).round(3))
G0=S['G'][0];mu=G0-S['M'][0]
def pred(f,n,mh,extra=0.):
    """total NUV when n equal dwarfs give a share f of G light; the giant is then redder than the sum"""
    Gc=G0-2.5*np.log10(f);Gg=G0-2.5*np.log10(1-f);Md=Gc+2.5*np.log10(n)-mu
    cd=(dc(np.array([Md]))@pc)[0]
    # split BP and RP light: colour of giant so that the sum has the observed colour (to first order in f)
    cg=S['c'][0]
    for _ in range(20):
        # weights in BP and RP relative to G, G ~ average of BP and RP mags
        F=lambda G,c:(10**(-.4*(G+c/2)),10**(-.4*(G-c/2)))
        a=F(Gg,cg);b=F(Gc,cd);tot=-2.5*np.log10((a[0]+b[0])/(a[1]+b[1]));cg+=S['c'][0]-tot
    d=dict(M=np.array([Gg-mu]),mh=np.array([mh]),ebv=S['ebv'])
    ng=Gg+one(d,np.array([cg]))[0];nd=Gc+(dx(np.array([Md]),np.array([mh]),S['ebv'])@pd)[0]
    return -2.5*np.log10(10**(-.4*ng)+10**(-.4*nd)),ng,nd,cg,Md,cd
print('case, light share: total NUV, giant, companion, giant colour, M_G each, colour each; observed minus predicted')
for n in(1,2,3):
    for f in(.034,.040,.047,.054):
        p=pred(f,n,.1);print(n,f,np.round(p,3),'O-P',round(S['N'][0]-p[0],2),'sigma',round((S['N'][0]-p[0])/sg,1))
np.savez('uv.npz',rg=rg,sg=sg,rd=rd,sd=sd)
