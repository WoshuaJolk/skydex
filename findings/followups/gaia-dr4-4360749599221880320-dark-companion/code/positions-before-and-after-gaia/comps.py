"""The same Gaia model comparison on comparison stars; scan-angle template"""
import csv,io;from core import *
csv.field_size_limit(10**8)
def split(f='comp_epochs_raw.csv'):
    R=list(csv.DictReader(open(f)));o={}
    for r in R:o.setdefault(r['source_id'],[]).append(r)
    return o
def reduce(rows):
    import tempfile;k=rows[0].keys();f=tempfile.NamedTemporaryFile('w',suffix='.csv',delete=False,newline='');w=csv.DictWriter(f,k);w.writeheader();w.writerows(rows);f.close();d=load(f.name);os.unlink(f.name);d['w']-=ZP*d['pf'];return d[d['s']<3]
if __name__=='__main__':
    C=split();g=pd.read_csv('field.csv').set_index('source_id');O=[];keep={};T=raw_gaia();D0=joint(T);_,P,e,tp=best_orbit(D0);X=np.column_stack([D0.L,D0.pf]);_,q=lsq(D0,xorb(D0,P,e,tp));sgn=xorb(D0,P,e,tp)@q[5:];sgn=sgn-X@np.linalg.lstsq(X/D0.sig[:,None],sgn/D0.sig,rcond=None)[0]
    for s,r in C.items():
        d=reduce(r)
        if len(d)<30:continue
        D=joint(d);a=lsq(D)[0];c=lsq(D,xpoly(D,2))[0];k,tk=best_kink(D);o=best_orbit(D)[0]
        # amplitude of the target's own residual pattern in this star, at shared transit times
        i=[np.argmin(abs(T['t']-t)) for t in d['t']];m=abs(T['t'][i]-d['t'])*365.25<.3;t_=sgn[i]*m;XX=np.column_stack([D.L,D.pf]);W=1/D.sig[:,None];B=np.linalg.lstsq(np.column_stack([XX,t_])*W,D.y/D.sig,rcond=None)[0][-1];V=np.linalg.pinv((np.column_stack([XX,t_])*W).T@(np.column_stack([XX,t_])*W))[-1,-1]**.5
        O.append((s,g.G[int(s)] if 'G' in g else g.phot_g_mean_mag[int(s)],g.bp_rp[int(s)],g.ruwe[int(s)],len(d),m.sum(),a,c,k,o,B,V))
    O=pd.DataFrame(O,columns='source_id G bp_rp ruwe transits shared straight acceleration sudden orbit template_amplitude template_error'.split());O.to_csv('comparison_gaia.csv',index=False,float_format='%.3f')
    print(len(O),'stars; straight/dof median',(O.straight/(O.transits-5)).median().round(2));
    for a in('acceleration','sudden','orbit'):x=O.straight-O[a];print(a,'gain median %.1f 84%% %.1f max %.1f'%(x.median(),x.quantile(.84),x.max()))
    print('template amplitude (target = 1): mean %.3f +- %.3f, scatter %.3f, max |.| %.2f'%(np.average(O.template_amplitude,weights=O.template_error**-2),(O.template_error**-2).sum()**-.5,O.template_amplitude.std(),abs(O.template_amplitude).max()));print(O.assign(g=O.straight-O.orbit).sort_values('g').tail(5).round(2).to_string())
