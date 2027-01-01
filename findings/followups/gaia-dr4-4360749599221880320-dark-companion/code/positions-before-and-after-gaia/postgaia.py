"""Gaia-only posterior: orbit sampler (two seeds), and grid posteriors for the sudden change of motion"""
import sys;from core import *
if __name__=='__main__':
    D=joint(raw_gaia());sd=int(sys.argv[1]);s,l,a=S.run(D,seed=sd,N=60,burn=16000,n=16000);show(f'gaia seed {sd}',s,l,a);np.savez(f'post_gaia_{sd}.npz',s=s,l=l)
