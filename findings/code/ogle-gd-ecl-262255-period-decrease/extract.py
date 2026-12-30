"""Convert Ludvig Flink's CC BY 4.0 v1 archive into the two compact tables.
Optional. See README.md for provenance, license, units and usage.
"""
import hashlib
import io
import sys
import zipfile
import numpy as np
import pandas as pd

with open(sys.argv[1], 'rb') as fp:
    assert hashlib.sha256(fp.read()).hexdigest() == '31e7b97c7af751fa130a57a1dbc632ee99ba9fc5348f74b752818967ed468a2c'
with zipfile.ZipFile(sys.argv[1]) as z:
    a, b = [np.load(io.BytesIO(z.read('in/atl_'+f+'.npz')), allow_pickle=False) for f in ('gls','lc')]

# The 28 design columns are four seven-column blocks, only one active per row.
n = a['N'].reshape(-1,4,7)
h = n.sum(1)
assert np.array_equal(n, h[:,None,:]*(a['B'][:,None,None]==np.array(['oC','oS','cC','cS'])[None,:,None]))
assert np.array_equal(h[:,0]**2,h[:,1])
s = h[:,2:].argmax(1)
assert np.array_equal(h[:,2:],np.eye(5)[s])
pd.DataFrame(dict(t=a['ta'],f=a['F'],w=a['W'],bandsite=a['B'],z=h[:,0],season=s+2022)).to_csv('atlas.csv',index=False)
pd.DataFrame(dict(t=b['t']+5197.5,bandsite=np.char.add(b['fl'],b['src']),width=b['fw'],
                  **{k:b[k] for k in ['y15','y20','y25','y30','y40']})).to_csv('apertures.csv',index=False)

