# summary of the controls
import json,glob,numpy as np
for tag,hh in(('ctl','gh'),('no3','h')):
    for h in hh:
        for m in('plain','shape'):
            L=[json.load(open(f)) for f in glob.glob(f'{tag}_{h}_{m}_*.json')]; r=L[0]['real']; n=np.concatenate([x['nul'] for x in L]); p=np.concatenate([x['pla'] for x in L])
            print('all nights' if tag=='ctl' else 'without 2003',h,m,'real %.2f | shuffled n=%d 16/50/84 %s share>=real %.3f | planted %s share<=real %.3f'%(r,len(n),np.round(np.percentile(n,[16,50,84]),2),(n>=r).mean(),np.round(np.percentile(p,[16,50,84]),2),(p<=r).mean()))
L=[json.load(open(f)) for f in glob.glob('many_h_*.json')]; R=np.concatenate([x['R'] for x in L]); r=np.array(L[0]['real'])
for i,k in enumerate(L[0]['ks']): print('correction',k,'real %.2f share of shuffles >= %.3f'%(r[i],(R[:,i]>=r[i]).mean()))
print('best of six as good as the real best: %.4f of %d'%((R.max(1)>=r.max()).mean(),len(R)))
