"""Keep only the needed columns of the MIST tracks."""
import tarfile,io,os,numpy as np
O=os.environ['DATA']+'/mist/'; R={}
for f in ('p0.00','m0.50','m1.00'):
    T=tarfile.open(O+f+'.txz')
    for m in T:
        n=os.path.basename(m.name)
        if not n.endswith('M.track.eep'): continue
        M=int(n[:5])/100
        if not .8<=M<=8: continue
        L=T.extractfile(m).read().decode().split('\n'); h=[l for l in L if l.startswith('#')]; c=h[-1].split()[1:]; i=[c.index(k) for k in('star_age','star_mass','log_L','log_Teff','log_R','phase')]
        R['%s_%.2f'%(f,M)]=np.array([[float(x) for x in np.array(l.split())[i]] for l in L if l and l[0]!='#'])
np.savez_compressed(O+'tracks.npz',**R); print(len(R),sorted(R)[:5],[a[:2] for a in list(R.values())[:1]])
