from shape import *
for a,P,T0 in(('a',1.757204,2459967.9509),('b',1.990652,2460665.8903)):
    O=light(a); x=np.concatenate([((o[1]-T0+P/2)%P-P/2)*24 for o in O]); y=np.concatenate([o[2] for o in O]); w=1/np.concatenate([o[3] for o in O])**2; W=csv.writer(open(f'p_{a}.csv','w'),lineterminator='\n'); W.writerow(('h','pct'))
    for c in np.arange(-6,6.01,.25): m=abs(x-c)<.125; W.writerow((round(c,2),round((y*w)[m].sum()/w[m].sum(),3)))
