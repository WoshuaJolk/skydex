"""Plot: every ASAS-SN night near a main eclipse, against hours from the predicted middle; and depth by date"""
import sys,json;sys.argv=['x','full'];from fit3 import *;from derive3 import ecl,yr
C=np.load('chain_full.npy').reshape(-1,19);q=np.median(C,0);p,R1,R2,lv,lg=unpack(np.load('best_full_1.npy'))
tc,b,pr=ecl(p,-1300,3500);t=tc[pr];o=traj(p,t);dep=-2.5*np.log10(flux(o,R1,R2,lg));J={'mid':[[round(yr(x),3),round(float(y),3)] for x,y in zip(t,dep)]}
B=[np.load('best_blind_1.npy')];p2,r1,r2,_,_=unpack(B[0]);tb,bb,pb=ecl(p2,-1300,3500);o2=traj(p2,tb[pb]);J['blind']=[[round(yr(x),3),round(float(y),3)] for x,y in zip(tb[pb],-2.5*np.log10(flux(o2,r1,r2,lg)))]
f=pd.read_csv('pred_full.csv');J['asn']=f[['yr','r']].round(3).values.tolist();J['mod']=f[['yr','mod']].round(3).values.tolist()
bl=pd.read_csv('pred_blind.csv');J['bl']=bl[(bl.q==0)&(bl.yr>2018)&((bl.r>.03))][['yr','mod']].round(3).values.tolist()
J['tess']=[[2019.21,round(-2.5*np.log10(1-.4511),3)]]
json.dump(J,open('plot.json','w'));print(J['asn'],J['bl'],len(J['mid']));print([x for x in J['mid']])
