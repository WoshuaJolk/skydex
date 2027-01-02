import numpy as np
def load(path,maxlogage=7.7,maxd=700,min_nrv=5,max_erv=2.0):
    L=[l.rstrip('\n').split('\t') for l in open(path,encoding='utf8') if l.strip() and l[0]!='#']
    h=L[0]; R=[dict(zip(h,[c.strip() for c in l])) for l in L[3:]]
    f=lambda r,k: float(r[k]) if r.get(k) else np.nan
    o=[]
    for r in R:
        if r['Type'] in 'om' and f(r,'logAge50')<=maxlogage and f(r,'dist50')<=maxd and f(r,'n_RV')>=min_nrv and f(r,'e_RV')<=max_erv and f(r,'CST')>=5:
            o.append(dict(name=r['Name'],type=r['Type'],n=f(r,'N'),ra=f(r,'RA_ICRS'),dec=f(r,'DE_ICRS'),pmra=f(r,'pmRA'),pmdec=f(r,'pmDE'),d=f(r,'dist50')/1e3,rv=f(r,'RV'),erv=f(r,'e_RV'),nrv=f(r,'n_RV'),age=10**(f(r,'logAge50')-6),rt=f(r,'rtpc'),r50=f(r,'r50pc')))
    return o
