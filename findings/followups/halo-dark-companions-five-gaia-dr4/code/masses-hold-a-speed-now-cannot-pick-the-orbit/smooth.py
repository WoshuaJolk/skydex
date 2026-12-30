"""Bright control star: swing for templates of different smoothness (km/s between the knots)"""
import final as f
d,ja,q,p,Kd=f.orb('c');t,X,F,E=f.spectra('c');h=f.shape(q,p,t)
for k in f.T_:
    for n in(12.,16.,20.,25.,30.,40.):f.KNOT=n;Q=f.run('c',f.tmpl(k),k,X,F,E,h,[.8,1.])[3];print('template',k,'knots %.0f km/s: K %.1f'%(n,f.bestK(Q,f.Ks)[0]))
