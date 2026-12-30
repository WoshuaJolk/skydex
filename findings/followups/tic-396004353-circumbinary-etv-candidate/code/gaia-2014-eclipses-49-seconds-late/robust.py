"""How safe is the Gaia result? The planet of the entry (fitted to TESS alone) against the Gaia points: with a free clock offset, without single points, in BP, and in ASAS-3 and ASAS-SN. Then planted shifts in ASAS-3."""
from model import *
import model,old3
A,qa,_=fit('p',False,.0);B,qb,_=fit('pq',True,.0);C_,qc,_=fit('p',True,.9);D_,qd,_=fit('p',True,.0)
def best(f,k=None,off=False):
    k=np.ones(len(tg),bool) if k is None else k
    z=least_squares(lambda h:gres(h[:5],f+(h[5] if off else 0))[k],H+([0.] if off else []),x_scale=[.01,.1,.01,.01,.01]+([5.] if off else []));return 2*z.cost,z.x
fa,fb=curve(tg,qa,'p'),curve(tg,qb,'pq');print('Gaia G: entry planet %.1f, planet + parabola %.1f'%(best(fa)[0],best(fb)[0]));c,h=best(fa,None,True);print('entry planet with a free Gaia clock offset: %.1f (offset %.1f s)'%(c,h[5]))
w=np.where((abs(pg)<.06)&(tg<900))[0]
for i in w:k=np.arange(len(tg))!=i;print('   without the point of day %.0f: entry %.1f, with offset %.1f, planet + parabola %.1f'%(tg[i],best(fa,k)[0],best(fa,k,True)[0],best(fb,k)[0]))
k=np.ones(len(tg),bool);k[w[tg[w]<500]]=False;print('   without all %d eclipse points before day 500: entry %.1f, planet + parabola %.1f'%((~k).sum(),best(fa,k)[0],best(fb,k)[0]))
tg,yg,eg,_=rows(b='bp');m=np.median(yg);model.tg,model.pg,model.yg,model.eg=tg,phase(tg),yg/m,np.hypot(eg/m,.005);fa,fb=curve(tg,qa,'p'),curve(tg,qb,'pq');print('Gaia BP (%d points): entry %.1f, with offset %.1f, planet + parabola %.1f'%(len(tg),best(fa)[0],best(fa,None,True)[0],best(fb)[0]))
a=old3.read('asas3.txt');t=a[:,0]-2457000+np.where(a[:,0]>2453736.5,65.184,64.184)/86400;y=10**(-.4*(a[:,1]-np.median(a[:,1])));p=phase(t);sg=.193;k=abs(y-1)<.8;t,y=t[k],y[k]
def cost3(f,y=y):p=phase(t-f/86400);z=np.mean([s(p+x/P/86400) for x in(-60,0,60)],0);A=np.c_[np.ones(len(t)),z-1];q,*_=np.linalg.lstsq(A,y,rcond=None);return np.sum(np.log1p(.25*((y-A@q)/sg)**2))*2.8,A@q
for n,q,kd in(('entry planet',qa,'p'),('planet circle + parabola',qb,'pq'),('planet circle 11 yr',qd,'p'),('planet ellipse 12 yr',qc,'p')):f=curve(t,q,kd);print('ASAS-3: %-26s cost %.1f, shift in 2005 %.0f s'%(n,cost3(f)[0]-cost3(0*t)[0],np.median(f)))
f0=cost3(0*t)[1];r=y-f0;g=np.random.default_rng(3);p0=phase(t)
for S in(0,200):
    o=[]
    for _ in range(60):yy=cost3(0*t+S)[1]+g.permutation(r);D=np.arange(-600,801,20.);o.append(D[np.argmin([cost3(0*t+d,yy)[0] for d in D])])
    print('ASAS-3 planted shift %d s: found %.0f +- %.0f, below 60: %.0f%%'%(S,np.median(o),np.std(o),100*np.mean(np.array(o)<60)))
x=np.arange(-150,4401,25.)
for n,q,kd in(('pts_entry.csv',qa,'p'),('pts_parab.csv',qb,'pq'),('pts_ell.csv',qc,'p')):csv.writer(open(n,'w')).writerows([('year','s')]+[(round(2014.94+a/365.25,3),round(b,2)) for a,b in zip(x,curve(x,q,kd))])
csv.writer(open('pts_tess.csv','w')).writerows([('year','s')]+[(round(2014.94+a/365.25,3),round(b,2)) for a,b in zip(ty,oc)])
