"""The plate giants' false F-star share against temperature, gravity, metals: what does the target look like once this is taken out?"""
import re,numpy as np
o=[]
for l in open('break.txt'):
    m=re.match(r"  plate giant (\d+) \['([\d.]+)', '([\d.]+)', '([-\d.]+)', '([\d.]+)'\] share ([-\d.]+)",l)
    if m:o.append([float(x) for x in m.groups()])
o=np.array(o);Q=lambda t,g,f:np.c_[np.ones(np.size(t)),(np.atleast_1d(t)-4770)/100,(np.atleast_1d(g)-2.58)/.2,(np.atleast_1d(f)+.21)/.15]
sd=lambda v:(np.percentile(v,84)-np.percentile(v,16))/2
for n,k in(('all',o[:,4]>0),('blue S/N 18-40',(o[:,4]>18)&(o[:,4]<40))):
    a=o[k];A=Q(a[:,1],a[:,2],a[:,3]);w=np.ones(len(a))
    for _ in range(20):p=np.linalg.lstsq(A*w[:,None],a[:,5]*w,rcond=None)[0];r=a[:,5]-A@p;w=1/np.sqrt(1+(r/(1.5*sd(r)))**2)
    e=(Q(4769.53,2.577,-.208)@p)[0];print('%s %d giants: share = %.2f %+.2f per 100 K %+.2f per .2 gravity %+.2f per .15 metals | scatter left %.2f | expected for the target if single %.2f, seen 1.14: excess %.2f = %.1f scatter; giants with a larger excess: %d'%(n,len(a),*p,sd(r),e,1.14-e,(1.14-e)/sd(r),(r>1.14-e).sum()))
