# summary of the saved chains
import glob,numpy as np
MJ=9.5458e-4; h=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),3).tolist()
print('-- neighbour as the only companion (percentiles 2.5,16,50,84,97.5)')
F={}
for sp in('entry','dace'):
    o=np.concatenate([np.load(f) for f in sorted(glob.glob(f'two_{sp}_all_1[1234].npy'))]); F[sp]=o[:,10].max(); m=np.exp(o[:,1])*MJ; print(sp,'mass Msun',h(m),'below 0.10: %.4f'%(m<.1).mean(),'P yr',h(np.exp(o[:,0])),'e',h(o[:,2]),'highest ln L %.2f'%o[:,11].max())
print('-- mass fixed: ln likelihood (with offsets) below the free fit')
for sp in F:
    for m in(.08,.09,.1,.12,.15): o=np.load(f'two_{sp}_all_21_m{m:g}.npy'); print(sp,m,'%.1f'%(F[sp]-o[:,10].max()))
print('-- wrong angle, entry speeds: highest ln L')
for a in(45,90,135,180,225,270,315): o=np.load(f'two_entry_all_1_{a}.npy'); print(a,'%.1f'%o[:,11].max())
print('-- free unseen companion, entry speeds')
for t,n in(('cap','P<200 yr, e<0.45'),('open','P<10000 yr, e<0.95')):
    o=np.concatenate([np.load(f) for f in glob.glob(f'post_{t}_[0-9].npy')]); m=np.exp(o[:,1]); print(n,'mass MJ',h(m),'above 13 MJ %.2f'%(m>13).mean(),'highest ln L %.2f'%o[:,9].max())
