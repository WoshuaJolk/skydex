# summary of the saved chains
import glob,numpy as np
MJ=9.5458e-4; h=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),3).tolist()
print('-- red dwarf as the only companion (percentiles 2.5,16,50,84,97.5)')
for sp in('teklu','cls'):
    o=np.concatenate([np.load(f) for f in sorted(glob.glob(f'two_{sp}_all_1[123].npy'))]); print(sp,'mass Msun',h(np.exp(o[:,1])*MJ),'P yr',h(np.exp(o[:,0])),'e',h(o[:,2]),'i',h(np.degrees(np.arccos(o[:,3]))),'highest ln L %.2f'%o[:,11].max())
print('-- wrong angle: highest ln L of Gaia, motion and speeds')
for a in(45,90,180,270,315): o=np.load(f'two_teklu_all_1_{a}.npy'); print(a,'%.1f'%o[:,11].max())
print('-- no dwarf known, free companion')
for t,n in(('cap','P<300 yr, e<0.45, 59 speeds'),('cap75','P<300 yr, e<0.75, 59 speeds'),('open','P<10000 yr, e<0.95, 59 speeds'),('cls','P<10000 yr, e<0.95, 68 CLS speeds')):
    o=np.concatenate([np.load(f) for f in glob.glob(f'post_{t}_[0-9].npy')]); m=np.exp(o[:,1]); print(n,'mass MJ',h(m),'above 13 MJ %.2f'%(m>13).mean(),'highest ln L %.2f'%o[:,9].max())
