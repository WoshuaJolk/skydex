"""The fit of the eight other ATLAS pictures: shift = constant of the telescope + k * (- mean star motion * years since 2015.5); plain least squares, error by leaving out one picture. usage: eight_pictures_fit.py eight_pictures.csv"""
import csv,sys,numpy as np
R=list(csv.DictReader(open(sys.argv[1])))
def fit(R):
    g=lambda k:np.array([float(r[k]) for r in R]); T=g('years_since_2015.5'); y=np.r_[g('stands_east_mas'),g('stands_north_mas')]; x=-np.r_[g('star_motion_east_mas_per_year')*T,g('star_motion_north_mas_per_year')*T]
    s=sorted({r['source'] for r in R}); Z=np.array([[r['source']==q for q in s] for r in R],float); O=np.zeros_like(Z); A=np.c_[x,np.r_[np.c_[Z,O],np.c_[O,Z]]]; p,*_=np.linalg.lstsq(A,y,rcond=None); return p[0]
k=fit(R); J=np.array([fit(R[:i]+R[i+1:]) for i in range(len(R))]); n=len(J)
print(n,'pictures: k %.3f +- %.3f, without one picture %.2f to %.2f'%(k,((n-1)/n*((J-J.mean())**2).sum())**.5,J.min(),J.max()))
