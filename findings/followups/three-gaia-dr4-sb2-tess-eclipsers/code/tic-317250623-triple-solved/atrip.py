"""TIC 317250623: does the pair swing with the outer orbit from Gaia positions? Plus TIC 168995190 without its one broken visit"""
from sb2 import *
GO=dict(P=1815.145,e=.20081,w=np.radians(209.96),tp=936.875+584.614,i=np.radians(93.512),a=5.45438/6.31872);KO=29.7847*GO['a']*np.sin(GO['i'])/(GO['P']/365.25)/np.sqrt(1-GO['e']**2)
if __name__=='__main__':
    print('swing if star 3 is dark %.2f km/s; photocentre orbit %.3f au'%(KO,GO['a']))
    lin=lambda p,t:p[0]*(t-1000)/1000
    lin.n=1;out=lambda p,t:p[0]*kepv(t,GO['P'],GO['e'],GO['w'],GO['tp']);out.n=1;sin=lambda p,t:p[0]*np.sin(2*np.pi*t/GO['P'])+p[1]*np.cos(2*np.pi*t/GO['P']);sin.n=2
    rep('a: pair only',fit('a'));rep('a: steady drift',fit('a',ext=lin));r=rep('a: outer orbit, size free',fit('a',ext=out));rep('a: 1815 d sine',fit('a',ext=sin))
    for f in(.1,.25,.4,.5,.6,.75,.9):
        g=lambda p,t:p[0]*kepv(t,GO['P'],GO['e'],GO['w'],GO['tp']+f*GO['P']);g.n=1;q=fit('a',ext=g);print('   outer clock shifted %.2f: chi2 %.0f swing %.1f'%(f,2*q[0].cost,q[0].x[6]))
    r,sw,(T,A,EA,B,EB),P=fit('a',ext=out);a,b=model(r.x,T,P);print([(round(t),round((x-u+y-v)/2,1),round(float(r.x[6]*kepv(np.array([t]),GO['P'],GO['e'],GO['w'],GO['tp'])[0]),1)) for t,x,u,y,v in zip(T,A,a,B,b)])
    t=load('b')[0];k=abs(t-1634.3)>.1;rep('b: all',fit('b'));rep('b: without the broken visit',fit('b',sel=k));rep('b: same, drift',fit('b',sel=k,ext=lin));rep('c: all',fit('c'));rep('c: drift',fit('c',ext=lin))
