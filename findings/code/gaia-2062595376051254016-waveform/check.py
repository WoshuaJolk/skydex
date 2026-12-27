"""Fixed trial frequency comparison. Python 3 and NumPy.
The input frequency sets in trials.json were chosen using these data.
Holdouts diagnose stability conditional on that choice. They do not repeat
the original frequency search. Output gives total relative reduction in
weighted squared prediction error, then the number of groups improved.
Offset-only baseline fits use the evaluation group's own weighted mean.
Each larger fit transfers all sine/cosine coefficients to the omitted
group and fits only an offset there. This tests variability within groups.
G, g and r are grouped by year for the cross-survey runs. For DREAMS z
and r each group is a night. Interpret the bands separately.
"""
import csv,json,numpy as np
from pathlib import Path
base=Path(__file__).resolve().parent
def compare(d,models):
    t,y,e,g=d.T
    w=e**-2
    vals=[]
    for fs in models:
        X=np.column_stack([fn(2*np.pi*t*f) for f in fs for fn in [np.cos,np.sin]])
        Z=np.eye(len(np.unique(g)))[np.unique(g,return_inverse=True)[1].reshape(-1)]
        de=lambda a:a-Z@((Z.T@(w[:,None]*a))/(Z.T@w)[:,None])
        x=de(X)/e[:,None];u=de(y[:,None])[:,0]/e
        predict=lambda m:np.linalg.lstsq(x[m],u[m],rcond=None)[0]
        b=predict(np.ones(len(g),bool))
        if len(fs)==2:
            angle=np.linspace(0,2*np.pi,20000)
            wave=b@np.array([np.cos(angle),np.sin(angle),np.cos(2*angle),np.sin(2*angle)])
            pp=float(np.ptp(wave))
        losses=[]
        for group in np.unique(g):
            train=g!=group
            losses.append(float(np.sum((u[~train]-x[~train]@predict(train))**2)))
        vals.append(dict(power=float(1-np.sum((u-x@b)**2)/np.sum(u*u)),loss=losses))
    a,b=np.array([v['loss'] for v in vals[-2:]])
    return dict(two_harmonic_peak_to_peak_mmag=pp,n=len(t),groups=len(a),number_improved=int(sum(b<a)),fraction_reduced=float(1-b.sum()/a.sum()),powers=[v['power'] for v in vals],loss_by_group=[v['loss'] for v in vals])
def main():
    cfg=json.loads((base/'trials.json').read_text())
    with open(base/'measurements.csv') as f:raw=list(csv.reader(f))[1:]
    return {k:compare(np.array([v[1:] for v in raw if v[0]==k],float),cfg['models']) for k in sorted(set(v[0] for v in raw))}
if __name__=='__main__':print(json.dumps(main(),indent=2))
