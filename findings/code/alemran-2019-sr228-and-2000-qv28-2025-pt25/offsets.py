"""Keep all translated-position scores to permit alternative tests and thresholds."""
from measure import *
data=np.load('images.npz')
scores={k[9:]:data[k] for k in data if k.startswith('controls_')}
grid=[(0,0)]+[(a,b) for a in range(-60,61,4) for b in range(-60,61,4) if np.hypot(a,b)>=8]
out=[dict(east=a,north=b,**{k:round(v[i],6) if np.isfinite(v[i]) else '' for k,v in scores.items()}) for i,(a,b) in enumerate(grid)]
save('offsets.csv',out)
