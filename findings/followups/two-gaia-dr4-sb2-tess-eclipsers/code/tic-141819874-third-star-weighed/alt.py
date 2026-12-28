"""Is it really a third star moving with the outer orbit?"""
from fit3 import *
B=[81,80.9,-15.9,13.6,2.7,.403,.166];fr=[0,1,2,3,4,5,6];sc=[2,2,1,2,.4,.05,.05]
def job(a):
    k,x=a
    if k=='third star standing still':p=B[:4]+[0]+B[5:];return a,opt((k,p,[0,1,2,3,5,6],[2,2,1,2,.05,.05]))
    if k=='outer clock shifted':p=B+g[:3]+[g[3]+x*g[0]];return a,opt((k,p,fr,sc))
    if k=='outer period':p=B+[g[0]*x]+g[1:3]+[g[3]];return a,opt((k,p,fr,sc))
    if k=='half':
        use=list(range(x,28,2));r=opt((k,B,fr,sc),use=use);r2=opt((k,[83.98,75.03,-15.363,9.408,0,.517,0],[0,1,2,3,5],[2,2,1,2,.05]),use=use);return a,(r[0],r[1]-r2[1],r[2],0)
if __name__=='__main__':
    J=[('third star standing still',0),('half',0),('half',1)]+[('outer clock shifted',f) for f in(1/6,2/6,.5,4/6,5/6)]+[('outer period',f) for f in(.8,.9,1.1,1.25)]
    with Pool(5) as p:
        for a,r in p.imap(job,J):print(a,'%.1f'%r[1],r[2].round(2),'masses',np.round(masses(r[2]),2),flush=True)
