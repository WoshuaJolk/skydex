from test17 import *
def run2():
 q=pd.read_csv('data17.csv')
 sc=[3600*np.cos(np.deg2rad(q.pde.mean())),3600]
 g=grid()
 d=q[['pra','pde']].values;V=(d-d.mean(0))*sc
 axes=np.arange(-5,6)*.09
 shifts=np.stack(np.meshgrid(axes,axes),axis=-1).reshape(-1,2)
 shifts=shifts[np.hypot(*shifts.T)<=.451]
 scores=[]
 for i,r in enumerate(q.itertuples()):
    s,sd=get(r)
    P=np.stack([shifts-m*V[i]for m in [0,1,2]])
    shape=(len(g),3,len(shifts))
    F=s((g[:,None,None,:]+P).reshape(-1,2)).reshape(shape)
    scores.append(F)
 np.savez('fine17.npz',S=scores,shifts=shifts)
 S=np.stack(scores);M=np.nanmean(np.clip(S,-5,5),axis=0);M[np.isfinite(S).sum(0)<4]=np.nan
 idx=np.nanargmax(np.nan_to_num(M,nan=-999),axis=2)
 best=np.nanmax(M,axis=2)
 K=best[:,0]-np.maximum(best[:,1],best[:,2]);z=np.argmin(np.linalg.norm(shifts,axis=1))
 I=M[:,0,z]-best[:,1]
 print('best',best[0],shifts[idx[0]],'fixed',M[0,:,z],'sum',S[:,0,0,z],flush=True)
 for mat in [K,I]:print('rank',mat[0],sum(mat[1:]>=mat[0]),np.isfinite(mat[1:]).sum(),flush=True)
 pd.DataFrame(np.column_stack([g,best,K,I]),columns='east north forward static reverse benefit gain'.split()).to_csv('optim17.csv',index=False)
if __name__=='__main__':run2()
