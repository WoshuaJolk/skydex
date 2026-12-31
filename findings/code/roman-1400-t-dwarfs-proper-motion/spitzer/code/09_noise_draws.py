"""Sensitivity: signal-to-noise and verdicts with both noise estimates and N random choices of blank places (about 7 minutes for 20)
python3 09_noise_draws.py [N] [FILE]     noise 'near' + sky offset removed = the published run (A1); 'region' + not removed = the original estimate"""
import sys
from sp import *
from multiprocessing import Pool
N=int(sys.argv[1]) if len(sys.argv)>1 else 20; F=sys.argv[2] if len(sys.argv)>2 else os.path.join(OUT,'noise_draws.csv')
def go(name):
    cat=load_video(); mos={1:Mosaic(1),2:Mosaic(2)}; T=targets().set_index('name'); o=T.loc[name]; R=Region(o.ra,o.dec,cat,mos); q=R.cat
    d=np.hypot((q.RA2000-o.ra_deg_video)*np.cos(np.radians(o.dec)),q.DEC2000-o.dec_deg_video)*3600; me=d.idxmin(); ej=max(.03,q.J_MAGERR_APER_2[me]); rows=[]
    m={ch:R.measure(ch,o.ra,o.dec,self_id=q.ID[me]) for ch in(1,2)}
    for w,tag in((3/60,'near'),(None,'region')):
        for seed in ([7]+list(range(100,200)))[:N]:
            R.noise(np.random.default_rng(seed),within=w); b=R.b
            for sub in(True,False):
                x={}
                for ch in(1,2):
                    f=m[ch][0]-(b[ch]['zero'] if sub else 0); a=m[ch][2]-(b[ch]['zero2'] if sub else 0); x[ch]=(f,np.hypot(m[ch][1]*b[ch]['k1'],.03*f),a,np.hypot(m[ch][1]*b[ch]['k2'],.03*a))
                v=verdict(o.j_ab,ej,x[1][0],x[1][1],x[2][0],x[2][1]); v2=verdict(o.j_ab,ej,x[1][2],x[1][3],x[2][2],x[2][3])
                rows.append(dict(name=name,noise=tag,offset_removed=sub,seed=seed,sn1=v['sn1'],sn2=v['sn2'],a_sn1=v2['sn1'],a_sn2=v2['sn2'],verdict=v['verdict'],verdict2=v2['verdict'],zero1=b[1]['zero'],zero2=b[2]['zero'],k1=b[1]['k1'],k2=b[2]['k1']))
    return rows
if __name__=='__main__':
    n=pd.read_csv(os.path.join(OUT,'result.csv')).name
    with Pool(4) as p: r=pd.DataFrame(sum(p.map(go,n,chunksize=1),[]))
    r.round(4).to_csv(F,index=False)
    print(r[r.seed==7].round(3).to_string())
    print(r.groupby(['name','noise','offset_removed']).agg(sn1=('sn1','mean'),sd=('sn1','std'),lo=('sn1','min'),hi=('sn1','max'),sn2lo=('sn2','min'),a_lo=('a_sn1','min'),a_hi=('a_sn1','max'),npass=('verdict',lambda v:(v=='pass').sum()),npass2=('verdict2',lambda v:(v=='pass').sum()),n=('seed','size')).round(2).to_string())
