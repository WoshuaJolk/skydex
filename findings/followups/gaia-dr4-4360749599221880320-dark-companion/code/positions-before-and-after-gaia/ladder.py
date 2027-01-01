"""Chi-squared (positions plus brightness term) with the companion held at a given mass"""
from fitall import *;from concurrent.futures import ProcessPoolExecutor
MS=[1.4,3,5,7,10,14,20,30,45,70,120]
def go(M):
    D=joint(raw_gaia(),[new()]);b=[]
    for sd in(1,2):
        s,l,a=S.run(D,seed=sd,N=60,burn=9000,n=3000,fixM=M);z=s.reshape(-1,9);z=z[np.argsort(-l.ravel())[:4000]];r=D.y-signal(z,D);iv=1/D.sig**2;c=((r*r)*iv).sum(1);H=np.einsum('i,ij,ik->jk',iv,D.L,D.L)+np.diag(1/np.array(D.wid,float)**2);B=(r*iv)@D.L;c-=np.einsum('nj,jk,nk->n',B,np.linalg.inv(H),B);br=-2*LOC(18.67422+5*np.log10(z[:,7])-10);k=(c+br).argmin();b.append((c[k]+br[k],c.min(),np.exp(z[k,0]),z[k,1]))
    return (M,)+min(b)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p:R=pd.DataFrame(p.map(go,MS),columns='mass chi2_with_brightness chi2_positions period ecc'.split())
    for c in('chi2_with_brightness','chi2_positions'):R['d_'+c]=R[c]-R[c].min()
    R.round(2).to_csv('mass_ladder.csv',index=False);print(R.round(2).to_string(index=False))
