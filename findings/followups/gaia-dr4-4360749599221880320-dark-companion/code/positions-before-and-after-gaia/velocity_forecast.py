"""Velocity changes expected in 2027-2028, size of the orbit, and normal stars or white dwarfs as the companion. The sign of the change is not known from positions alone."""
import json;from core import *
def draws_():
    z=np.concatenate([np.load(f)['s'].reshape(-1,9) for f in('post_new_1.npz','post_new_2.npz')]);return z[np.random.default_rng(0).choice(len(z),30000)]
z=draws_();P,e,tp,M2,ci,w,pl=np.exp(z[:,0]),z[:,1],z[:,2]+2017.5,np.exp(z[:,3]),z[:,4],z[:,5],z[:,7];M1=m1_of(pl);si=np.sqrt(1-ci**2);a=((M1+M2)*P*P)**(1/3);a1=a*M2/(M1+M2);K=2*np.pi*4.74047*a1*si/P/np.sqrt(1-e*e)
def v(t):E=kep(2*np.pi*(t-tp)/P,e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return K*(np.cos(nu+w)+e*np.cos(w))
q=lambda x,n=1:np.percentile(x,Q).round(n).tolist()
nx=tp+P*np.ceil((2027.-tp)/P)
for n,x in(('mass',M2),('period',P),('ecc',e),('inclination',np.degrees(np.arccos(ci))),('last periastron',tp),('next periastron',nx),('a au',a),('periastron au',a*(1-e)),('a0 mas',a1*pl),('half range km/s',K),('distance kpc',1/pl),('M1',M1),('mass function',M2**3/(M1+M2)**2)):print(n,q(x,2))
print('P(next periastron before 2029, 2031)',(nx<2029).mean().round(3),(nx<2031).mean().round(3));print('P(M>x)',{m:round(float((M2>m).mean()),4) for m in(3,5,10,15,20,30,45)})
for g,l in((-2.3,'M^-2.3'),(1,'flat in M')):W=M2**(g+1);o=np.argsort(M2);print('prior',l,np.interp([.025,.16,.5,.84,.975],np.cumsum(W[o])/W.sum(),M2[o]).round(1))
T0=2027.17;rows=[]
for t in(2027.25,2027.42,2027.58,2027.75,2028.17,2028.42,2028.67,2029.17,2030.17):x=abs(v(t)-v(T0));rows.append((t,*q(x),round(float((x<1).mean()),3),round(float((x<3).mean()),3)))
V=pd.DataFrame(rows,columns='t p2_5 p16 p50 p84 p97_5 chance_below_1 chance_below_3'.split());V.to_csv('velocity_forecast.csv',index=False);print('change from 2027.17 (March 2027)');print(V.to_string(index=False))
r=np.ptp(np.array([v(t) for t in(2027.17,2027.67,2028.17,2028.67)]),0);print('full range over 4 visits Mar 2027 - Sep 2028',q(r),'P<1',(r<1).mean().round(4),'P<3',(r<3).mean().round(4))
# luminous companions: light shrinks the motion Gaia sees
m=.88*np.array([1.25,1.1,1.0,.95,.87,.78,.73,.68,.63,.57,.50,.40,.30,.20,.12,.08]);Gm=np.array([3.6,4.2,4.7,5.0,5.6,6.1,6.5,7.0,7.5,8.2,8.9,9.9,11.,12.4,14.5,17.]);L=lambda x:10**(-.4*np.interp(-np.asarray(x),-m,Gm));f=np.percentile(M2**3/(M1+M2)**2,[.15,2.5,50]);print('mass function needed 0.15, 2.5, 50 pct',f.round(1))
for m1 in(.62,.72,.85):
    for lab,n in(('one dwarf',1),('two equal dwarfs',2),('three equal dwarfs',3)):s=np.linspace(.08,m1,400);k=n*s/(m1+n*s)-n*L(s)/(L(m1)+n*L(s));F_=k**3*(m1+n*s);j=F_.argmax();print(m1,lab,'best mass function %.3f; orbit too small by %.1f (97.5%% limit)'%(F_[j],(f[1]/F_[j])**(1/3)))
