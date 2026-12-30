from pathlib import Path
import numpy as np, pandas as pd
import sys
D = Path(__file__).resolve().parent
def read(name):
    return pd.read_csv(D / (name + ".csv"), dtype={"source_id":str,"transit_id":str})
a = read("catalog").set_index("source_id")
e = read("events").set_index("transit_id")
c = read("comparison")
af = read("detectors").sort_values("sec")
v = read("eight_stars")
assert len(a) == a.index.nunique() == 83
assert len(e) == e.index.nunique() == 172
assert set(e.source_id)==set(a.index) and set(af.transit_id)==set(e.index)
assert not set(c.transit_id).intersection(e.index)
print("Parent lists",a.parent_list.value_counts().to_dict())
print("Visits, sources, sources on multiple days")
base = (e.n_AF>=6)&(e.snr_G>=5)&(e.dG>=.30)&(e.others_5min==0)
both = base&(e.dBP>.1)&(e.dRP>.1)
contrast = both&(e.score_BP>=2)&(e.score_RP>=2)
for key,mask in [("base",base),("both",both),("contrast",contrast)]:
    assert (mask==e[key]).all()
    n = e[mask].groupby("source_id").day.nunique()
    print(key,mask.sum(),len(n),sum(n>=2))
    assert (e.groupby("source_id")[key].sum().reindex(a.index)==a["n_"+key]).all()
assert set(a.index[a.group=="profile"])==set(v.source_id)
assert set(e[base].source_id)==set(a.index[a.group!="context"])
print("Other visits",len(c))
def change(x, k=3):
    return np.median(x[-k:])-np.median(x[:k])
for tid,h in af.groupby("transit_id"):
    r=e.loc[tid]
    assert len(h)==r.n_AF and np.isclose(h.sec.max(),r.span_s,atol=1e-6,equal_nan=True) if len(h)>1 else r.n_AF==1
    if len(h)<6: continue
    x=h.ratio.to_numpy()
    diff=change(x)
    assert abs(r.edge-diff)<1e-6
    comp=c.loc[c.source_id==r.source_id,"edge"]
    k=(abs(comp)>=abs(round(diff,6))).sum()
    assert len(comp)==r.matched_n and k==r.as_large
    if a.loc[r.source_id,"group"]=="profile":
        print(r.source_id,tid,"2 and 3 detector ends",round(change(x,2),3),round(diff,3),"other visits as extreme",k,len(comp))
print("Screened visits exceeding all other comparison edges",sum(base&(e.as_large==0)))
print("Selected visit times and counts are fixed inputs. No orbital periods are fitted.")
# The original base list is fixed. Filter the same AF slots in each series
# by the same flag rules, keeping each original normalization fixed.
masks = read("masks").set_index("transit_id")
assert masks.index.is_unique and set(masks.index) == set(e.index)
masked = read("masked_control")
assert set(masked.transit_id) == set(c.transit_id)
controls = c.merge(masked, on="transit_id", validate="one_to_one")
assert (masks.n128 > 0).sum() == 53
assert (masks.n64_or_128 >= 3).sum() == 129
for snr, expected in [(3, 11), (5, 5)]:
    good = (masks.bp_snr >= snr) & (masks.rp_snr >= snr)
    fields = e.loc[both & good, "source_id"].nunique()
    print("BP and RP minimum S/N, fields", snr, fields)
    assert fields == expected

print("Mask, usable, falling, below all controls, exceeding all absolute changes, repeated days")
for label, expected in [("input", (89, 56, 8, 5, 2)), ("A", (70, 48, 8, 5, 1)),
                        ("B", (32, 22, 2, 2, 0))]:
    col = "edge" if label == "input" else "edge_" + label
    stats = controls.groupby("source_id")[col].agg(["min", "max"])
    rows = []
    for tid, h in af.groupby("transit_id"):
        if not base.loc[tid]:
            continue
        if label != "input":
            bits = int(masks.loc[tid, "mask_" + label])
            h = h[[bool(bits & (1 << (int(i)-1))) for i in h.af]]
        if len(h) < 6:
            continue
        sid = e.loc[tid, "source_id"]
        lo, hi = stats.loc[sid]
        assert np.isfinite([lo, hi]).all()
        edge = round(change(h.ratio.to_numpy()), 6)
        rows.append((sid, e.loc[tid, "day"], edge, edge < min(0, lo),
                     edge < -max(abs(lo), abs(hi))))
    subset = pd.DataFrame(rows, columns=["sid", "day", "edge", "below", "extreme"])
    negative = subset[subset.below]
    repeats = (negative.groupby("sid").day.nunique() >= 2).sum()
    counts = (len(subset), (subset.edge < 0).sum(), len(negative), subset.extreme.sum(), repeats)
    print(label, *counts)
    assert counts == expected
    if label == "B":
        print("Strict mask, negative extremes")
        print(negative.to_string(index=False))
        assert set(negative.sid) == {"5912657107319406848", "4800748966970009600"}

if "--plot" in sys.argv:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(2,2,figsize=(9.2,6.4),sharey=True,sharex=True)
    fig.subplots_adjust(left=.088,right=.975,bottom=.155,top=.808,hspace=.37,wspace=.13)
    fig.text(.065,.925,"What happens during a single Gaia crossing?",fontsize=18,weight="bold",color="#163147")
    fig.text(.065,.863,"Four white dwarf candidates    /    Each line follows one visit across the detector array.",fontsize=11,color="#374f63")
    for ax,pre,label in zip(axes.flat,["59126","48007","52243","61590"],["J1727−5909","J0518−4228","J1140−7654","J1242−3404"]):
        h=e[e.source_id.str.startswith(pre)].sort_values("t")
        ax.axhline(1,color="#788898",ls="--",lw=1)
        for i,tid in enumerate(h.index):
            b=af[af.transit_id==tid]
            ax.errorbar(b.sec,b.ratio,yerr=b.error,fmt="o-",color=["#087870","#c34a20"][i],ms=4,capsize=2,lw=1.45)
        ax.set(title=label,xlim=(-1,40.5),ylim=(-.05,1.38),xticks=[0,10,20,30,40])
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(alpha=.13)
    fig.text(.023,.49,"Flux / detector median",rotation=90,va="center",fontsize=11)
    fig.text(.5,.082,"Seconds from first valid reading",ha="center",fontsize=11)
    fig.text(.085,.025,"Teal = first selected visit     Orange = second visit     Dashed line = usual flux",size=10,color="#344859")
    fig.savefig(D.parents[1]/"assets"/D.name/"crossings.webp",dpi=160,pil_kwargs={"quality":90})
