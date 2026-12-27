"""Star plus two hidden bodies on two separate, stable orbits, against one body. Needs gcc; about 15 minutes on 2 cores. Writes two_bodies.json."""
import json,os,subprocess,numpy as np
from multiprocessing.pool import ThreadPool
import orbit as o
H=o.H;T='/tmp/two_bodies';os.makedirs(T,exist_ok=True);subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-o',f'{T}/tb',f'{H}/two_bodies.c','-lm'])
A,B,S=o.OLD['harvard24'],o.OLD['harvard8_10'],o.OLD['survey1999'];R=json.load(open(f'{H}/results.json'));D=o.DROP
SET={'all':A+B+S,'all, errors doubled':[r[:3]+[2*r[3],2*r[4]] for r in A+B+S],'surveys, 8- and 10-inch':S+B};fn={k:f'{T}/{i}.txt' for i,k in enumerate(SET)}
for k,O in SET.items():
    with open(fn[k],'w') as f:
        f.write(f"{len(D['y'])} {len(o.RV['t'])} {len(O)}\n")
        for q in(zip(*[D[x] for x in('y','w','e','s','c','pf')]),zip(o.RV['t'],o.RV['v'],o.RV['e']),O):
            for r in q:f.write(' '.join('%.15g'%x for x in r)+'\n')
for m in(1.4,2.3,8):
    L=o.lib(m)[1];c=np.argsort([(o.model(x,.95,m,[])**2).sum() for x in L])[:90]
    with open(f'{T}/s{m}','w') as f:
        for i in c:
            p=L[i];P=np.exp(p[0]);e=1/(1+np.exp(-p[1]))
            if P<300 and e<.93:f.write(' '.join('%.10g'%x for x in(p[0],e,(-p[2]/P)%1,p[3]/2/np.pi%1,np.clip(np.tanh(p[4]),-.9999,.9999),p[5]/2/np.pi%1))+'\n')
J=[('all',8,1e-6,1,2500)]+[(k,m,m,s,4500) for s in(1,2) for k in SET for m in(1.4,2.3)]
def run(j):
    k,a,b,s,n=j;q=[float(x) for x in subprocess.check_output([f'{T}/tb',fn[k],f'{T}/s{a}',str(a),str(b),str(s),str(n),'12','400',str(o.BIAS)],text=True).replace('stab','').split()]
    one=R[k]['chi2'];d=dict(data=k,inner=a,outer=b,seed=s,chi2=round(q[0],1),above_one_body=round(q[0]-one,1),inner_period=round(np.exp(q[1]),1),outer_period=round(np.exp(q[7]),0),inner_e=round(q[2],2),outer_e=round(q[8],2),stability=round(q[-1],2));print(d,flush=True);return d
json.dump(ThreadPool(2).map(run,J,1),open(f'{H}/two_bodies.json','w'),indent=1)
