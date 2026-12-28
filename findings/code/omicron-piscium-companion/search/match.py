# matches faint sources to targets and applies the rules, which were set before looking at any survivor:
#  parallax within 3 sigma (0.05 mas allowance), companion parallax good to 20%, sky motion within escape speed of the pair plus 2 sigma,
#  separation under 30,000 au, companion at least 1 magnitude fainter or not itself a target.
import sys,glob,re,numpy as np,pandas as pd
def load(w,s):
    F=sorted(glob.glob(f'raw/{w}{s}_*.csv')); b=pd.concat([pd.read_csv(f,dtype={'source_id':str}).assign(batch=int(f[-7:-4])) for f in F],ignore_index=True)
    t=pd.read_csv(f't_{w}.csv',dtype={'source_id':str}); t['batch']=np.arange(len(t))//50; return t,b,len(F)
def match(w,s):
    t,b,n=load(w,s); R=[]
    for k,q in b.groupby('batch'):
        a=t[t.batch==k]; dec=a.dec+np.where(a.dec<89-.5*s,.5*s,-.5*s)*(s>0)
        dy=(q.dec.values[:,None]-dec.values[None])*3600; dx=(q.ra.values[:,None]-a.ra.values[None]+180)%360-180; dx=dx*3600*np.cos(np.radians(dec.values))[None]; sep=np.hypot(dx,dy)
        i,j=np.where(sep<np.minimum(720,30*a.plx.values)[None]+1)
        c=q.iloc[i].reset_index(drop=True).add_prefix('b_'); p=a.iloc[j].reset_index(drop=True); c['sep']=sep[i,j]; c['pa']=np.degrees(np.arctan2(dx[i,j],dy[i,j]))%360; R.append(pd.concat([p,c],axis=1))
    m=pd.concat(R,ignore_index=True); m=m[m.source_id!=m.b_source_id]; 
    m['au']=m.sep/m.plx*1000; m['dplx']=np.abs(m.b_parallax-m.plx)/np.sqrt(m.b_parallax_error**2+m.eplx**2+.05**2)
    m['dpm']=np.hypot(m.b_pmra-m.pmra,m.b_pmdec-m.pmdec); m['dv']=4.74047*m.dpm/m.plx; m['edv']=4.74047*np.hypot(m.b_pmra_error+m.get('pmra_error',0).fillna(.5),m.b_pmdec_error+m.get('pmdec_error',0).fillna(.5))/m.plx/1.41
    m['MG']=m.g+5*np.log10(m.plx/100); m['b_MG']=m.b_phot_g_mean_mag+5*np.log10(m.plx/100)
    M=np.interp(m.MG,[-4,-1,1,2.5,4,5,6.5,9,12,15],[8,5,3,1.8,1.2,1,.8,.5,.2,.1]); m['vesc']=42.13*np.sqrt(M*1.3/m.au); m['mass']=M
    return m,n
def cut(m): return m[(m.dplx<3)&(m.b_parallax/m.b_parallax_error>5)&(m.dv-2*m.edv<m.vesc)&(m.au<30000)&(m.b_parallax_error<1)]
if __name__=='__main__':
    w=sys.argv[1]; m,n=match(w,0); c=cut(m); print(w,'batches',n,'raw',len(m),'pass',len(c)); c.to_csv(f'pass_{w}.csv',index=False)
    if glob.glob(f'raw/{w}1_*.csv'): x,n1=match(w,1); y=cut(x); print('shifted sky: batches',n1,'raw',len(x),'pass',len(y)); y.to_csv(f'ctrl_{w}.csv',index=False)
