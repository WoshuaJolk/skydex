"""How much more does BP fade than RP? Measured fades against dust laws and pulsating giants"""
import pandas as pd,numpy as np,glob,warnings,csv;warnings.filterwarnings('ignore')
S={'ASAS J181416+1409.5':('4497703053893461120',None),'Gaia19fru':('5876060893578968576',None),'ASASSN-V J010336.71+395614.3':('371336584580064256',None),'Gaia DR4 4204095103883846784':('4204095103883846784',None),'LMC carbon star':('4755949644880473600',(57800,57990))}
def rd(s):
    d=pd.read_csv(f'ep/{s}.csv');o=pd.DataFrame({'t':d.mjd})
    for b in('g','bp','rp'):o[b]=25-2.5*np.log10(d[b+'_flux']);o['e'+b]=1.0857*d[b+'_flux_error']/d[b+'_flux']
    o=o[(o.eg<.01)&(o.ebp<.05)&(o.erp<.02)].dropna();k=np.round(o.t/2);return o.groupby(k).median()     # one value per visit group
def tls(x,y):   # slope of y against x with equal errors, outliers cut
    q=np.ones(len(x),bool)
    for _ in range(5):
        a,b=x[q]-x[q].mean(),y[q]-y[q].mean();sxx,syy,sxy=(a*a).sum(),(b*b).sum(),(a*b).sum();m=(syy-sxx+np.sqrt((syy-sxx)**2+4*sxy**2))/(2*sxy);r=(y-y[q].mean()-m*(x-x[q].mean()))/np.hypot(1,m);s=1.48*np.median(abs(r[q]))+.004;q=abs(r)<4*s
    return m,s,q.sum()
def boot(x,y,n=400):
    g=np.random.default_rng(0);o=[]
    for _ in range(n):
        i=g.integers(0,len(x),len(x))
        if np.ptp(x[i])>.1:o.append(tls(x[i],y[i])[0])
    return np.nanstd(o)
out={}
if __name__=='__main__':
    for n,(s,w) in S.items():
        d=rd(s)
        if w:d=d[(d.t>w[0])&(d.t<w[1])]
        x,y,g=d.rp.values,d.bp.values,d.g.values;m,sc,k=tls(x,y);mg,_,_=tls(x,g);print('%-30s visits %d range RP %.2f  BP/RP %.2f +- %.2f scatter %.3f  G/RP %.2f  mean colour %.2f'%(n,len(d),np.ptp(x),m,boot(x,y),sc,mg,np.median(y-x)))
    C=[]
    for r in csv.DictReader(open('ctl.csv')):
        try:d=rd(r['source_id'])
        except Exception:continue
        if len(d)<15 or np.ptp(d.rp)<.25:continue
        x,y=d.rp.values,d.bp.values;m,sc,k=tls(x,y);C.append((m,sc,np.ptp(x),np.median(y-x),np.ptp(d.g)))
    C=np.array(C);print('pulsating controls',len(C),'BP/RP: median %.2f, 5-95%% %.2f to %.2f, lowest %s'%(np.median(C[:,0]),*np.percentile(C[:,0],[5,95]),np.sort(C[:,0])[:5].round(2)));np.save('ctl.npy',C)
    print('controls with colour, slope:',sorted((round(c[3],1),round(c[0],2)) for c in C))
    F={b:np.loadtxt(f'f_{b}.txt') for b in('Gbp','G','Grp')};L=np.arange(330,1090,1.)
    T={b:np.interp(L,v[:,0]/10,v[:,1],0,0) for b,v in F.items()}
    def ccm(l,R):
        x=1000/l;a=np.where(x>1.1,0,.574*x**1.61);b=np.where(x>1.1,0,-.527*x**1.61);y=x-1.82
        A=1+.17699*y-.50447*y**2-.02427*y**3+.72085*y**4+.01979*y**5-.77530*y**6+.32999*y**7;Bb=1.41338*y+2.28305*y**2+1.07233*y**3-5.38434*y**4-.62251*y**5+5.30260*y**6-2.09002*y**7
        return np.where(x>1.1,A,a)+np.where(x>1.1,Bb,b)/R
    def band(sp,b):return (sp*T[b]*L).sum()
    vega=0
    def cal(T_,av):return L**-5./(np.exp(1.43878e7/L/T_)-1)*10**(-.4*av*ccm(L,3.1))
    v=cal(9700,0);zp={b:band(v,b) for b in T};col=lambda s:-2.5*np.log10(band(s,'Gbp')/zp['Gbp']/(band(s,'Grp')/zp['Grp']))
    for target in(1.0,1.5,2.7,3.2):
        for T_ in((3000,4500) if target>1.2 else (4500,6000)):
            a=np.linspace(0,12,241);c=np.array([col(cal(T_,z)) for z in a])
            if c[0]>target+.1:continue
            av=np.interp(target,c,a);s=cal(T_,av)
            for nm,law in(('interstellar R=3.1',ccm(L,3.1)),('interstellar R=5.5',ccm(L,5.5)),('fine soot 1/wavelength',550/L)):
                o=[]
                for t in(.5,1.,1.5):
                    k=law/law[np.argmin(abs(L-780))]*t;f=lambda b:-2.5*np.log10(band(s*10**(-.4*k),b)/band(s,b));o.append((f('Gbp')/f('Grp'),f('G')/f('Grp')))
                print('colour %.1f, T %d + dust %.1f: %s BP/RP %s G/RP %.2f'%(target,T_,av,nm,[round(z[0],2) for z in o],o[1][1]))
