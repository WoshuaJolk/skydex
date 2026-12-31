# joins data/part/NAME.xx.npz into data/NAME.npz (same times and planets; the planets do not feel the massless objects)
import glob,sys,collections,numpy as np
D=collections.defaultdict(list); [D[f.replace('\\','/').split('/')[-1].split('.')[0]].append(f) for f in sorted(glob.glob('data/part/*.npz'))]
for k,F in D.items():
    if len(sys.argv)>1 and not k.startswith(sys.argv[1]): continue
    Z=[np.load(f) for f in F]; assert len({len(z['t']) for z in Z})==1; dn=max(np.abs(z['nep'][:,1]-Z[0]['nep'][:,1]).max() for z in Z); np.savez_compressed(f'data/{k}.npz',t=Z[0]['t'],el=np.concatenate([z['el'] for z in Z],1),nep=Z[0]['nep'],lamN=np.concatenate([np.repeat(z['nep'][:,:1],z['el'].shape[1],1) for z in Z],1),dE=Z[0]['dE']); print(k,sum(z['el'].shape[1] for z in Z),'orbits; Neptune a differs between parts by at most %.1e au'%dn)
