import os,numpy as np,pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # the tables sit next to the scripts
def rd(f,num=()):
    L=[l.rstrip('\n').split('\t') for l in open(f'd/{f}.tsv') if l.strip() and l[0]!='#']; d=pd.DataFrame(L[3:],columns=[c.strip() for c in L[0]]).apply(lambda s:s.str.strip())
    for c in num: d[c]=pd.to_numeric(d[c],errors='coerce')
    return d
