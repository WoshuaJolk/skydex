"""Mass if the star is half a magnitude fainter or brighter than assumed, or if its brightness is ignored"""
import sampler as S,json,sys;from fitall import *;from concurrent.futures import ProcessPoolExecutor
def go(a):
    n,sh,flat=a;S.LX=orb_x+sh
    if flat:S.LY=np.zeros_like(S.LY)
    s,l,_=S.run(joint(raw_gaia(),[new()]),seed=3,N=60,burn=14000,n=14000);return n,np.percentile(np.exp(s[:,:,3]),Q).round(1).tolist(),np.percentile(1/s[:,:,7],[16,50,84]).round(2).tolist()
orb_x=S.LX.copy()
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p:
        R=list(p.map(go,[('as assumed',0,0),('0.5 mag fainter',.5,0),('0.5 mag brighter',-.5,0),('brightness ignored',0,1)]));json.dump(R,open('distance.json','w'));[print(*r) for r in R]
