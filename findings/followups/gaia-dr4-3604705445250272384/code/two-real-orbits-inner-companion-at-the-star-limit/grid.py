"""Grid over the three masses: how well does each set give the two wobbles and the star's brightness? Light of normal dwarfs, falling steeply below 0.078 suns as for old brown dwarfs."""
from masses import MT
import numpy as np,sys
D=365.25;B=np.load('b.npy');x=B[0];z=x[8]+.05;MG=15.458+5*np.log10(z/100);MK=11.478+5*np.log10(z/100)
Z=np.load('z.npy');h=lambda v:(np.percentile(v,84)-np.percentile(v,16))/2
SB=(h(B[1:,6]),h(B[1:,2]));si,so=h(Z[:,6]),h(Z[:,2]);cc=np.corrcoef(Z[:,6],Z[:,2])[0,1];C=np.linalg.inv([[si**2,cc*si*so],[cc*si*so,so**2]])
XT={'G':np.array([[.050,.070,.075],[26,20.5,17.6]]),'K':np.array([[.050,.070,.075],[17,12.2,10.9]])}
def L(m,b,dim=0.):T=np.hstack([XT[b],MT[b]]);v=np.where(m<.05,99,np.interp(m,*T));return 10**(-.4*(v+np.where(m<.13,dim,0)))
m1=np.arange(.09,.30,.004)[:,None,None];m2=np.arange(.02,.30,.002)[None,:,None];m3=np.arange(.01,.40,.002)[None,None,:]
def run(dim=0.,sk=.15,sg=.3,phot=True,fac=1.):
    l=[L(m,'G',dim) for m in(m1,m2,m3)];t=sum(l);M=m1+m2+m3;ai=((m1+m2)*(x[4]/D)**2)**(1/3)*z;ao=(M*(x[0]/D)**2)**(1/3)*z
    wi=ai*abs(m2*l[0]-m1*l[1])/(m1+m2)/t;wo=ao*abs(m3/M-l[2]/t);di,do=(wi-x[6])/fac,(wo-x[2])/fac;c=C[0,0]*di**2+2*C[0,1]*di*do+C[1,1]*do**2
    if phot:c=c+((-2.5*np.log10(t)-MG)/sg)**2+((-2.5*np.log10(sum(L(m,'K',dim) for m in(m1,m2,m3)))-MK)/sk)**2
    return np.where(m2<=m1,c,1e9),wi
def rep(lab,c):
    p=np.exp(-.5*(c-c.min()));p/=p.sum();q=lambda ax,g:np.interp([.025,.16,.5,.84,.975],np.cumsum(p.sum(tuple(i for i in range(3) if i!=ax))),g.ravel()).round(3);i=np.unravel_index(c.argmin(),c.shape)
    print(lab,'| best chi2 %.1f at %.3f %.3f %.3f'%(c.min(),m1[i[0],0,0],m2[0,i[1],0],m3[0,0,i[2]]),'\n   visible',q(0,m1),'inner',q(1,m2),'outer',q(2,m3));P=lambda a:p[np.broadcast_to(a,p.shape)].sum();mn=lambda a:np.where(np.broadcast_to(a,c.shape),c,1e9).min()-c.min()
    print('   inner above 0.075: %.0f%%, above 0.09: %.2f%% (extra chi2 %.1f), at 0.12: extra chi2 %.1f, twin of the visible star (within 20%%): extra %.1f | outer above 0.075: %.2f%% (extra chi2 %.1f)'%(100*P(m2>.075),100*P(m2>.09),mn(m2>.0905),mn(abs(m2-.122)<.0015),mn(m2>.8*m1),100*P(m3>.075),mn(m3>.0755)))
if __name__=='__main__':
    print('errors of the wobbles %.3f %.3f correlation %.2f; from redrawn passes %.3f %.3f'%(si,so,cc,*SB))
    for lab,a in(('normal light',{}),('small stars 0.5 mag brighter',dict(dim=-.5)),('small stars 0.5 mag fainter',dict(dim=.5)),('small stars 1 mag fainter',dict(dim=1.)),('without the brightness',dict(phot=False)),('wobble errors twice as large',dict(fac=2.))):rep(lab,run(**a)[0]);sys.stdout.flush()
    for n,a in(('normal',{}),('faint',dict(dim=.5))):
        c=run(**a)[0].min((0,2));c=c-c.min();open(f'pts_{n}.csv','w').write('mass,cost\n'+''.join('%.3f,%.2f\n'%(m,v) for m,v in zip(m2.ravel(),c) if v<40 and .06<=m<=.13))
