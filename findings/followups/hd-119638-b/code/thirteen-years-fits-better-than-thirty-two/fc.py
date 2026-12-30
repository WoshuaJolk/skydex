import json,numpy as np, like as K, prof as F
h=K.ins=='HARPS03'
for f in('full','clean'):
    O={(r[0],r[1]):r for r in json.load(open('like_%s.json'%f))}
    for P,em in((13,.45),(13,.75),(13,.95),(16,.45),(20,.45),(32,.75),(100,.95)):
        q=np.array(O[P,em][3]); m=F.vel(q,np.array([2012.5,2013.2])-2017.5).mean(); t=np.array([2015.154,2020.216,2027.2,2027.6,2028.2,2029.2,2030.2]); s=F.vel(q,t-2017.5)-m; Tp=2017.5+q[2]*P; Tp-=P*np.round((Tp-2017)/P); print('%-5s P%4g e<%.2f m %.2f'%(f,P,em,np.exp(q[6])),'peri %.1f'%Tp,'2015->2020 %+.1f'%(s[1]-s[0]),'vs 2012-13:',dict(zip(t[2:].tolist(),s[2:].round(1).tolist())))
