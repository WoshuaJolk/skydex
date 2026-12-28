import sys;sys.argv=['x','full'];from fit3 import *;from derive3 import ecl,yr
C=np.load('chain_full.npy').reshape(-1,19);G=np.random.default_rng(7);D=C[G.choice(len(C),60,False)]
P=(2287.2872-1559.51227)/18;best=np.load('best_full_1.npy')
def table(q):
    p,R1,R2,_,_=unpack(q);t0=1559.51227+B0;k=np.arange(-45,45);tc,b,pr=conj(p,t0+k*P+0,6);return k,tc,b,(tc-(t0+k*P))*24
T=[table(q) for q in D];off=np.array([x[3] for x in T]);b=np.array([x[2] for x in T]);k=T[0][0]
for i in range(5,90,4):print(k[i],'%.2f'%yr(1559.51227+B0+k[i]*P),'late by %.1f +- %.1f h'%(np.median(off[:,i]),off[:,i].std()),'b %.2f'%np.median(b[:,i]))
for Y in(2017.213,2017.767,2018.21,2018.985):
    i=np.argmin(abs(yr(1559.51227+B0+k*P)-Y));print(Y,'late by %.1f +- %.1f h, b %.2f'%(np.median(off[:,i]),off[:,i].std(),np.median(b[:,i])))
# wrong times: same model shifted
p,R1,R2,lv,lg=unpack(best);a=asn();t=a.t.values;s=a.camera.map({'bg':.012,'bG':.014,'bo':.022,'bk':.028}).values*np.where(a.quality==0,1,1.8);l=np.where(a.band=='V',lv,lg);r=a.r.values/s
def gain(dt):
    m=-2.5*np.log10(flux(traj(p,t+dt),R1,R2,l))/s;return (np.minimum(abs(r),8)**2-np.minimum(abs(r-m),8)**2).sum()
S=np.array([gain(x) for x in np.arange(-20,20.1,.5)]);x=np.arange(-20,20.1,.5);print('gain real time %.0f, shifted by 1 d or more: best %.0f, median %.0f'%(gain(0),S[abs(x)>=1].max(),np.median(S[abs(x)>=1])))
f=traj(p,np.linspace(-1100,3400,3000),.1);g=traj(p,np.linspace(-1100,3400,3000),.03);print('step size error %.4f R_sun'%(np.abs(f-g)[:,:3].max()*215))
q=a[(a.quality==0)&(a.r>.1)];q=q.assign(m=-2.5*np.log10(flux(traj(p,q.t.values),R1,R2,.3)));print('all good images %d; fainter by >0.1 mag:'%(a.quality==0).sum());print(q.groupby(q.bjd.round(0)).agg(yr=('yr','mean'),n=('r','size'),r=('r','median'),m=('m','median'),cam=('camera','first')).round(3).to_string())
# ASAS-3
A=pd.read_csv('asas3.csv');A=A[A.g.isin(['A','B'])];rr=A.m0-A.groupby('ds').m0.transform('median');ta=A.hjd.values-T0
fr=[];
for q_ in D[:30]:
    p_,R1,R2,_,_=unpack(q_);z=flux(traj(p_,ta),R1,R2,.3);fr.append((z<.98).sum())
print('ASAS-3 images %d, model puts in eclipse (30 draws): max %d; images >0.1 mag faint: %s'%(len(A),max(fr),[(round(h,1),round(v,2)) for h,v in zip(A.hjd[rr>.1],rr[rr>.1])]))
