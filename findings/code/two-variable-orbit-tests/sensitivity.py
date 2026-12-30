"""Offline independent distance kernel for the two orbit tests."""
import numpy as np
from numba import njit
import csv
import control as m


@njit
def distances(x,v,h,nt,n_gc,ns):
    x=x.copy()
    v=v.copy()
    n=len(x)
    out=np.full((ns,n-ns),1.e80)
    gc=np.full(ns,1.e80)
    for k in range(nt):
        for i in range(n):
            a,b,c=x[i]
            r=max(1.e-7,(a*a+b*b+c*c)**.5)
            z=(c*c+.28**2)**.5
            fd=-4.30091e-6*6.8e10/(a*a+b*b+(3+z)**2)**1.5
            fh=-4.30091e-6*6.e11*(np.log1p(r/16)-r/(16+r))/r**3
            fb=-4.30091e-6*5.e9/(r*(r+.5)**2)
            kick=h*(.5 if k==0 else 1.)
            for l in range(3):
                v[i,l]+=kick*x[i,l]*(fd+fh+fb)
            v[i,2]+=kick*fd*3*c/z
        for i in range(ns):
            if k<n_gc:
                gc[i]=min(gc[i],minimum(x[i,0],x[i,1],x[i,2],v[i,0]*h,v[i,1]*h,v[i,2]*h))
            for j in range(ns,n):
                a=x[i,0]-x[j,0]
                b=x[i,1]-x[j,1]
                c=x[i,2]-x[j,2]
                u=h*(v[i,0]-v[j,0])
                w=h*(v[i,1]-v[j,1])
                z=h*(v[i,2]-v[j,2])
                out[i,j-ns]=min(out[i,j-ns],minimum(a,b,c,u,w,z))
        x+=h*v
    return 1000*np.sqrt(out),1000*np.sqrt(gc)


@njit
def minimum(a,b,c,u,w,z):
    f=max(0.,min(1.,-(a*u+b*w+c*z)/max(1.e-20,u*u+w*w+z*z)))
    return (a+f*u)**2+(b+f*w)**2+(c+f*z)**2


def experiment(s,nom):
    rng=np.random.default_rng(np.random.SeedSequence([m.BASE_SEED,int(s)]))
    all_values=[]
    for k in range(m.N_REAL):
        x,v=m.draw_realization(rng,s)
        p,g=distances(x,v,-.1/m.CONV,1000,300,m.NS)
        if k==0:
            orig=m.leapfrog_min(x,v)
            assert np.allclose(p,orig[0],rtol=0,atol=1e-5)
            assert np.allclose(g,orig[1],rtol=0,atol=1e-5)
        full=[p.min(),g.min(),p[m.i4514,m.im4],g[m.i3721]]
        p[m.i4514,m.im4]=np.inf
        g[m.i3721]=np.inf
        all_values.append(full+[p.min(),g.min(),np.delete(p,m.i4514,axis=0).min()])
    y=np.array(all_values)
    cut=np.array([nom['m4_nominal_pc'],nom['gc_3721_nominal_pc']])
    counts=np.sum(y<=cut[[0,1,0,1,0,1,0]],axis=0)
    return [s,len(y),*counts,int(np.sum(y[:,0]<50))]


if __name__=='__main__':
    nom=m.self_check_and_nominal()
    print(nom,flush=True)
    with (m.HERE/'leave_out.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('sigma_kms,trials,any_pair,any_gc,focal_pair,focal_gc,other_pair,other_gc,exclude_4514,any_pair_lt50'.split(','))
        for s in m.SCATTER_WIDTHS:
            res=experiment(s,nom)
            print(res,flush=True)
            writer.writerow(res)

