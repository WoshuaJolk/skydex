import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, csv, json, itertools
OUT="work/muse_ecliptichotpixels"; N=4088; NPIX=N*N
SEL=[]
for line in open(f"{OUT}/selected_exposures.txt"):
    g,prog,exp,filt,start,exptime,ra,dec=line.rstrip("\n").split("\t")
    SEL.append(dict(group=g,prog=prog,exp=exp,filt=filt,start=start,exptime=float(exptime)))
BYPROG={p:[s for s in SEL if s["prog"]==p] for p in ("1020","1083")}
SPLITS={"1020":([0,2,4],[1,3,5]),"1083":([0,1,2],[3,4,5])}
def prob_ge5(p):
    tot=0.0
    for r in (5,6):
        for comb in itertools.combinations(range(6),r):
            pr=1.0
            for i in range(6): pr*= p[i] if i in comb else (1-p[i])
            tot+=pr
    return tot
def seg_median(keys,sigs,uniq):
    order=np.argsort(keys,kind="stable"); ks=keys[order]; ss=sigs[order]
    idx=np.searchsorted(ks,uniq); idx2=np.searchsorted(ks,uniq,side="right")
    med=np.empty(len(uniq),dtype=np.float32)
    for i in range(len(uniq)): med[i]=np.median(ss[idx[i]:idx2[i]])
    return med
def flat(y,x): return y.astype(np.int64)*N+x.astype(np.int64)
def main():
    rows=[]; pooled={}
    patterns=[]
    for prog in ("1020","1083"):
        exps=BYPROG[prog]
        P=dict(prog=prog,n_static=0,n_hot_tier=0,n_warm_tier=0,n_ge6=0,n_ge4=0,n_rtn=0,n_inv=0,rec_any_num=0,rec_hw_num=0,static_hw=0,static_hw_notemp=0,static_hot=0,static_warm=0,static_dnu=0,rand_exp=0.0,valid_med=0)
        pat_counter={}
        for det in range(1,19):
            zs=[np.load(f"{OUT}/chunks/{prog}_{s[chr(101)+chr(120)+chr(112)]}_wfi{det:02d}.npz") for s in exps]
            seed_keys=[]; seed_sigs=[]; loose_keys=[]; loose_sigs=[]; inv_keys=[]
            per_idx_seed=[]
            dq_counts={}
            for bit,yk,xk in ((2048,"hy","hx"),(4096,"wy","wx"),(1,"ny","nx")):
                cnt=np.zeros(NPIX,dtype=np.uint8)
                for z in zs:
                    k=flat(z[yk],z[xk])
                    if len(k): cnt+=np.bincount(k,minlength=NPIX).astype(np.uint8)
                dq_counts[bit]=cnt.reshape(N,N)
            valids=[]
            for z in zs:
                sg=z["sig"]; m=sg>=10
                k=flat(z["y"][m],z["x"][m]); seed_keys.append(k); seed_sigs.append(sg[m]); per_idx_seed.append(set(k.tolist()))
                loose_keys.append(flat(z["y"],z["x"])); loose_sigs.append(sg)
                si=z["sigi"]; inv_keys.append(flat(z["yi"][si>=10],z["xi"][si>=10]))
                valids.append(int(z["nvalid"]))
            allk=np.concatenate(seed_keys); alls=np.concatenate(seed_sigs)
            uniq,cnts=np.unique(allk,return_counts=True)
            static_k=uniq[cnts>=5]
            med=seg_median(allk,alls,static_k) if len(static_k) else np.zeros(0,dtype=np.float32)
            hot_tier=int((med>=20).sum()); warm_tier=int(((med>=10)&(med<20)).sum())
            # RTN-like candidates (PR1055 form)
            cand=uniq[(cnts>=2)&(cnts<=4)]
            rtn=0
            if len(cand):
                candset=set(cand.tolist()); sig_by={}
                for lk,ls in zip(loose_keys,loose_sigs):
                    for kk,ss in zip(lk.tolist(),ls.tolist()):
                        if kk in candset: sig_by.setdefault(kk,[]).append(ss)
                for kk in cand.tolist():
                    v=sig_by.get(kk,[])
                    if 2<=len(v)<=4 and max(v)/max(min(v),1e-9)>=3: rtn+=1
            ik=np.concatenate(inv_keys) if inv_keys else np.array([],dtype=np.int64)
            iu,ic=np.unique(ik,return_counts=True) if len(ik) else (np.array([],dtype=np.int64),np.array([],dtype=np.int64))
            inv_pers=int((ic>=5).sum())
            s_hot=dq_counts[2048]>=5; s_warm=dq_counts[4096]>=5; s_dnu=dq_counts[1]>=5
            def at(mask,ks):
                if len(ks)==0: return np.zeros(0,dtype=bool)
                return mask[(ks//N).astype(int),(ks%N).astype(int)]
            emp_any=(at(s_hot,static_k)|at(s_warm,static_k)|at(s_dnu,static_k)) if len(static_k) else np.zeros(0,dtype=bool)
            emp_hw=(at(s_hot,static_k)|at(s_warm,static_k)) if len(static_k) else np.zeros(0,dtype=bool)
            # any-of-6 secondary
            any_hw_mask=(dq_counts[2048]>=1)|(dq_counts[4096]>=1)
            emp_any6=at(any_hw_mask,static_k) if len(static_k) else np.zeros(0,dtype=bool)
            hw_mask=s_hot|s_warm; static_hw=int(hw_mask.sum()); notemp=int(static_hw-int(emp_hw.sum()))
            # trio splits
            def ge2(idxs):
                sets=[per_idx_seed[i] for i in idxs]
                return (sets[0]&sets[1])|(sets[0]&sets[2])|(sets[1]&sets[2])
            t1idx,t2idx=SPLITS[prog]
            A=ge2(t1idx); B=ge2(t2idx)
            inter=len(A&B); union=len(A|B)
            p=[len(per_idx_seed[i])/NPIX for i in range(6)]
            rand_exp=prob_ge5(p)*NPIX
            # patterns for k>=2
            if prog=="1020":
                groups=[[0,1],[2,3],[4,5]]
            else:
                groups=[[0,1,2],[3,4,5]]
            pk=uniq[cnts>=2]
            for kk in pk.tolist():
                pat=tuple(sum(1 for i in g if kk in per_idx_seed[i]) for g in groups)
                pat_counter[pat]=pat_counter.get(pat,0)+1
            vmed=float(np.median(valids))
            row=dict(prog=prog,det=det,n_static=int(len(static_k)),n_hot_tier=hot_tier,n_warm_tier=warm_tier,
                n_ge6=int((cnts>=6).sum()),n_ge4=int((cnts>=4).sum()),n_loose_ge5=int((np.unique(np.concatenate(loose_keys),return_counts=True)[1]>=5).sum()),
                static_per1e6=float(len(static_k)/vmed*1e6),valid_med=vmed,
                dq_static_hot=int(s_hot.sum()),dq_static_warm=int(s_warm.sum()),dq_static_dnu=int(s_dnu.sum()),dq_static_hw=static_hw,
                dq_static_hw_per1e6=float(static_hw/vmed*1e6),
                rec_any=float(emp_any.mean()) if len(static_k) else 0.0,rec_hw=float(emp_hw.mean()) if len(static_k) else 0.0,
                rec_hw_any6=float(emp_any6.mean()) if len(static_k) else 0.0,
                n_emp_any=int(emp_any.sum()),n_emp_hw=int(emp_hw.sum()),n_emp_any6=int(emp_any6.sum()),n_emp_neither_static=int(len(static_k)-int(emp_any.sum())),
                false_hw=float(notemp/static_hw) if static_hw else 0.0,n_hw_notemp=notemp,
                n_rtn_like=int(rtn),n_inv_persistent=inv_pers,rand_expected_ge5=float(rand_exp),
                trio1_n=len(A),trio2_n=len(B),trio_overlap=inter,trio_union=union,
                trio_jaccard=float(inter/union) if union else 0.0,trio_overlap_coeff=float(inter/min(len(A),len(B))) if A and B else 0.0)
            rows.append(row)
            for kk2 in ("n_static","n_hot_tier","n_warm_tier","n_ge6","n_ge4","n_rtn","n_inv","rec_any_num","rec_hw_num","static_hw","static_hw_notemp","static_hot","static_warm","static_dnu"):
                pass
            P["n_static"]+=row["n_static"]; P["n_hot_tier"]+=hot_tier; P["n_warm_tier"]+=warm_tier; P["n_ge6"]+=row["n_ge6"]; P["n_ge4"]+=row["n_ge4"]
            P["n_rtn"]+=rtn; P["n_inv"]+=inv_pers; P["rec_any_num"]+=row["n_emp_any"]; P["rec_hw_num"]+=row["n_emp_hw"]
            P["static_hw"]+=static_hw; P["static_hw_notemp"]+=notemp; P["static_hot"]+=int(s_hot.sum()); P["static_warm"]+=int(s_warm.sum()); P["static_dnu"]+=int(s_dnu.sum())
            P["rand_exp"]+=float(rand_exp); P["valid_med"]+=vmed
            # save static coords per prog-det for figs/entry rebuild
            dy=(static_k//N).astype(np.int32) if len(static_k) else np.zeros(0,dtype=np.int32); dx=(static_k%N).astype(np.int32) if len(static_k) else np.zeros(0,dtype=np.int32)
            np.savez_compressed(f"{OUT}/static_{prog}_wfi{det:02d}.npz",y=dy,x=dx,medsig=med)
            print(prog,det,row,flush=True)
        for pat,c in sorted(pat_counter.items()):
            patterns.append(dict(prog=prog,pattern=",".join(map(str,pat)),n=c))
        P["rec_any"]=P["rec_any_num"]/P["n_static"] if P["n_static"] else 0.0
        P["rec_hw"]=P["rec_hw_num"]/P["n_static"] if P["n_static"] else 0.0
        P["false_hw"]=P["static_hw_notemp"]/P["static_hw"] if P["static_hw"] else 0.0
        pooled[prog]=P
    with open(f"{OUT}/per_detector.csv","w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(f"{OUT}/epoch_patterns.csv","w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=["prog","pattern","n"]); w.writeheader(); w.writerows(patterns)
    json.dump(dict(pooled=pooled,selected=SEL),open(f"{OUT}/summary.json","w"),indent=1)
    print(json.dumps(pooled,indent=1))
if __name__=="__main__": main()
