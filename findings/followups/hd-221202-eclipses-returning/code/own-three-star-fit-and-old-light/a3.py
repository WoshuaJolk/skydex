import pandas as pd,sys
def a3(f):
    ds=0;w=[]
    for l in open(f):
        if l.startswith('#dataset'):ds=int(l.split('=')[1].split(';')[0])
        if l.startswith('#desig'):de=l.split()[1]
        if l[0]=='#' or not l.strip():continue
        q=l.split();w.append([float(q[0])+49999.5,*map(float,q[1:6]),q[11],ds,de])
    return pd.DataFrame(w,columns='mjd m2 m0 m1 m3 m4 g ds de'.split())
