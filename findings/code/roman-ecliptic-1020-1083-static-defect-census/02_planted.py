import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import sys, time, csv
sys.path.insert(0,"code/muse_ecliptichotpixels")
import numpy as np
from calio import read_cal
from seedlib import seed_list

OUT="work/muse_ecliptichotpixels"
def gate():
    waits=0
    while True:
        load=float(open("/proc/loadavg").read().split()[0])
        if load<40: return waits,load
        waits+=1; time.sleep(20)

def main():
    sel=open(f"{OUT}/selected_exposures.txt").readline().rstrip("\n").split("\t")
    prog,exp,filt=sel[1],sel[2],sel[3]
    gate()
    key=f"roman/public/{prog}/L2/{exp}_wfi01_{filt}_cal.asdf"
    a,meta=read_cal(key,names=("data","dq","err"),nchunk=3)
    data=np.asarray(a["data"],dtype=np.float32); err=np.asarray(a["err"],dtype=np.float32); dq=np.asarray(a["dq"]).astype(np.uint32)
    print("pilot",key,meta,flush=True)
    y0,x0,sg0,ex0,_=seed_list(data,err,sigmin=5.0)
    seedmask=np.zeros(data.shape,dtype=bool); seedmask[y0,x0]=True
    med=float(np.nanmedian(data))
    finite=np.isfinite(data)&np.isfinite(err)&(err>0)
    quiet=finite&(data<med+4*np.where(np.isfinite(err),err,1))&((dq&2048)==0)&((dq&4096)==0)
    # no loose seed in 7x7: dilate seedmask by 3 via cumulative? use simple convolution-free check on candidates later
    from scipy import ndimage
    seed_dil=ndimage.maximum_filter(seedmask.astype(np.uint8),size=7,mode="constant")>0
    cand=np.argwhere(quiet&(~seed_dil))
    cand=cand[(cand[:,0]>10)&(cand[:,0]<4078)&(cand[:,1]>10)&(cand[:,1]<4078)]
    print("quiet candidates",len(cand),flush=True)
    rng=np.random.default_rng(20261214)
    order=rng.permutation(len(cand))
    chosen=[]
    for oi in order:
        yy,xx=int(cand[oi,0]),int(cand[oi,1])
        if all(abs(yy-cy)+abs(xx-cx)>14 for cy,cx in chosen):
            chosen.append((yy,xx))
            if len(chosen)>=280: break
    assert len(chosen)>=280, len(chosen)
    cells=[("static_strong",30,None),("static_weak",12,None),("transient",30,[0]),
           ("first_trio",30,[0,1,2]),("moving",30,None),("psf_static",30,None),("negative_static",-30,None)]
    # yy grid for PSF stamps
    rows=[]
    for ci,(name,sig,copies) in enumerate(cells):
        pos=chosen[ci*40:(ci+1)*40]
        for copyi in range(6):
            if copies is not None and copyi not in copies:
                hits=[False]*len(pos); hitpos=[None]*len(pos); invhits=[False]*len(pos)
                for pi,(yy,xx) in enumerate(pos):
                    rows.append(dict(cell=name,sig_in=sig,copy=copyi,pos=pi,y=yy,x=xx,seed_at_plant=0,inv_seed_at_plant=0,seed_at_nominal=0))
                continue
            mod=data.copy()
            plantpos=[]
            for pi,(yy,xx) in enumerate(pos):
                e=float(err[yy,xx])
                if name=="moving":
                    py,px=yy+5*copyi,xx+5*copyi; mod[py,px]+=sig*e; plantpos.append((py,px))
                elif name=="psf_static":
                    yy2,xx2=np.mgrid[yy-3:yy+4,xx-3:xx+4]
                    r2=((yy2-yy)**2+(xx2-xx)**2)
                    # Moffat FWHM 1.7 px, beta=2.5 approx via alpha=FWHM/(2*sqrt(2^(1/beta)-1))
                    beta=2.5; alpha=1.7/(2*np.sqrt(2**(1/beta)-1))
                    mod[yy-3:yy+4,xx-3:xx+4]+=sig*e*(1+r2/alpha**2)**(-beta)
                    plantpos.append((yy,xx))
                else:
                    mod[yy,xx]+=sig*e; plantpos.append((yy,xx))
            if name=="negative_static":
                yi,xi,sgi,exi,_=seed_list(-mod,err,sigmin=5.0)
                got=set(zip(yi.tolist(),xi.tolist())); got10=set(zip(yi[sgi>=10].tolist(),xi[sgi>=10].tolist()))
                for pi,(yy,xx) in enumerate(pos):
                    rows.append(dict(cell=name,sig_in=sig,copy=copyi,pos=pi,y=yy,x=xx,seed_at_plant=int((yy,xx) in got10),inv_seed_at_plant=int((yy,xx) in got10),seed_at_nominal=int((yy,xx) in got10)))
            else:
                yy_,xx_,sg_,ex_,_=seed_list(mod,err,sigmin=5.0)
                m10=sg_>=10
                got10=set(zip(yy_[m10].tolist(),xx_[m10].tolist()))
                for pi,(yy,xx) in enumerate(pos):
                    py,px=plantpos[pi]
                    rows.append(dict(cell=name,sig_in=sig,copy=copyi,pos=pi,y=yy,x=xx,seed_at_plant=int((py,px) in got10),inv_seed_at_plant=0,seed_at_nominal=int((yy,xx) in got10)))
            print(name,copyi,"done load",float(open("/proc/loadavg").read().split()[0]),flush=True)
            del mod
        # write incremental
        with open(f"{OUT}/planted.csv","w",newline="") as fh:
            w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    # summary
    summ=[]
    for name,sig,copies in cells:
        sub=[r for r in rows if r["cell"]==name]
        percopy=[sum(r["seed_at_plant"] for r in sub if r["copy"]==c) for c in range(6)]
        if name=="negative_static":
            percopy=[sum(r["inv_seed_at_plant"] for r in sub if r["copy"]==c) for c in range(6)]
        stat=0
        for pi in range(40):
            if name=="moving":
                k=sum(r["seed_at_nominal"] for r in sub if r["pos"]==pi)
            else:
                k=sum(r["seed_at_plant"] for r in sub if r["pos"]==pi)
            if name=="negative_static": k=sum(r["inv_seed_at_plant"] for r in sub if r["pos"]==pi)
            if k>=5: stat+=1
        summ.append(dict(cell=name,sig_in=sig,per_copy="/".join(map(str,percopy)),n_static_ge5=stat,n_pos=40))
        print(summ[-1],flush=True)
    with open(f"{OUT}/planted_summary.csv","w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=list(summ[0].keys())); w.writeheader(); w.writerows(summ)
    print("PLANTED DONE")
if __name__=="__main__": main()
