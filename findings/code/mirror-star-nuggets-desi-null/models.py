"""Line strengths, jumps and Gaia magnitudes of the published mirror-star models, from the Cloudy continuum files.
EW = sum over the cell(s) of (line/continuum) * cell width; the continuum of a cell = total - outlin - reflin lines."""
import numpy as np,pandas as pd,glob,os,sys,re,json
W=os.path.dirname(os.path.abspath(__file__)); h,c=6.62607e-27,2.99792458e10
ZP={'G':25.6874,'Gbp':25.3385,'Grp':24.7479}; F={b:np.loadtxt(f'{W}/data/filt/{b}.dat',unpack=True) for b in ZP}
LINES={'Ha':6564.6,'Hb':4862.7,'Hg':4341.7,'HeI5877':5877.2,'HeI6680':6680.0,'OI7774':7774.0,'CaII8544':8544.4,'CaK':3934.8,'NaD':5893.,'HeII4687':4687.0}
def load(f):
    # columns are tab separated: wavelength micron, incident, trans, diffout, net trans, reflc, total, reflin, outlin
    a=pd.read_csv(f,sep='\t',header=None,skiprows=1,usecols=[0,6,7,8],comment='#',on_bad_lines='skip').apply(pd.to_numeric,errors='coerce').to_numpy(float); a=a[np.isfinite(a).all(1)]; a=a[np.argsort(a[:,0])]
    lam=a[:,0]*1e4; tot=a[:,1]; line=a[:,2]+a[:,3]; return lam,tot,line   # Angstrom, erg/s (nu L_nu)
def props(f):
    lam,tot,line=load(f); s=(lam>2500)&(lam<12500); lam,tot,line=lam[s],tot[s],line[s]; cont=np.clip(tot-line,1e-30,None); dl=np.gradient(lam)
    o={}; Ll=tot/lam   # erg/s/A
    d2=4*np.pi*(3.0857e19)**2; mag={}
    for b,(w,t) in F.items():
        T=np.interp(lam,w,t,left=0,right=0); N=7278*np.sum(Ll/d2*T*lam*1e-8*dl)/(h*c); mag[b]=-2.5*np.log10(N)+ZP[b]
    o['MG']=mag['G']; o['col']=mag['Gbp']-mag['Grp']
    for k,w in LINES.items():
        i=np.argmin(abs(lam-w)); j=slice(i,i+1) if k in('Ha','Hb') else slice(i-1,i+2); o['EW_'+k]=float(np.sum(line[j]/cont[j]*dl[j]))
    # smooth continuum on either side of the jumps, cont is lambda*L_lambda
    q=lambda a,b: np.median((cont/lam)[(lam>a)&(lam<b)])
    o['BJ']=float(q(3560,3640)/q(3900,4060)); o['PJ']=float(q(7900,8180)/q(8300,8700)); o['blue_red']=float(q(4400,4600)/q(6900,7200))
    return o
if __name__=='__main__':
    fs=sorted(glob.glob(sys.argv[1]+'/*.con')); R=[]
    for f in fs:
        try: o=props(f)
        except Exception as e: print('bad',os.path.basename(f),e); continue
        m=re.search(r'([\d.]+)RhoDM_Nugget(\d+)_Xi([\d.e+-]+)_Mass([\d.e+-]+)\.con',f); o.update(rho=float(m[1]),n=int(m[2]),xi=float(m[3]),mass=float(m[4]),file=os.path.basename(f)); R.append(o)
    R.sort(key=lambda o:o['MG']); json.dump(R,open(sys.argv[2],'w'))
    print('   MG   col  rho    xi       M      Ha     Hb    Hg  He5877 O7774 Ca8544  CaK   NaD | BJ  PJ  b/r')
    for o in R[:60]: print(f"{o['MG']:6.2f} {o['col']:5.2f} {o['rho']:5g} {o['xi']:.1e} {o['mass']:.1e} {o['EW_Ha']:7.1f} {o['EW_Hb']:6.1f} {o['EW_Hg']:5.1f} {o['EW_HeI5877']:5.1f} {o['EW_OI7774']:5.1f} {o['EW_CaII8544']:5.1f} {o['EW_CaK']:5.1f} {o['EW_NaD']:5.1f} | {o['BJ']:.2f} {o['PJ']:.2f} {o['blue_red']:.2f}")
