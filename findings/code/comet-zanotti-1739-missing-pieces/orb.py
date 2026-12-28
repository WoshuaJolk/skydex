# fitted orbits, kept as plain text in orbits.json
import json,os,numpy as np
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'orbits.json')
def load(name): return {k:np.array(v) for k,v in json.load(open(F))[name].items()}
def save(name,**kw):
    d=json.load(open(F)) if os.path.exists(F) else {}; d[name]={k:np.asarray(v).tolist() for k,v in kw.items()}; json.dump(d,open(F,'w'),indent=0,sort_keys=True)
