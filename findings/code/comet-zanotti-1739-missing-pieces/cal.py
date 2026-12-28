from strip import *; from alt import road
import glob
def roads():
    out={}
    for k in ('W1_288_0','W1_288_1','W1_5000_1','W1_30000_1','X2_288_0','X2_288_1','X2_1200_1','X2_5000_1','X2_30000_1'):
        f=glob.glob('alt_%s.npz'%k.replace('_288_','_287_')); g=np.load(f[0]); out[k]=road(g['s'],float(g['E0']))
    return out
def many(RR,tps,t):
    A=[sky(pos(b,R,tps,t),t) for b,R in RR.values()]; a=np.array([x[0] for x in A]); d=np.array([x[1] for x in A]); a0=(np.degrees(np.angle(np.exp(1j*np.radians(a)).mean(0))))%360; d0=d.mean(0); u=((a-a0+180)%360-180)*np.cos(np.radians(d0)); v=d-d0; return a0,d0,np.sqrt(u**2+v**2).max(0),A[0][2],A[0][3],A[0][4]
if __name__=='__main__':
    RR=roads()
    print('A. small pieces: where they show up, by arrival month (30 days before the closest point to the Sun)')
    for y,m in [(2027,k) for k in range(2,13)]+[(2028,1)]:
        T=jd(y,m,15); row=[]
        for back_ in (45,30,15,0,-15):
            a,d,w,r,D,el=many(RR,np.array([T]),T-back_); row.append((back_,a[0],d[0],w[0],r[0],D[0],el[0]))
        b=row[1]; print('%d-%02d-15  seen %s: RA %.1f Dec %+.1f +-%.1f dist %.2f | sun-angle at -45,-30,-15,0,+15 d: %s | Earth dist: %s'%(y,m,cal(T-30)[5:10],b[1],b[2],b[3],b[5],' '.join('%.0f'%q[6] for q in row),' '.join('%.2f'%q[5] for q in row)))
    print('B. later arrivals, seen early 2027')
    tp=np.array([jd(2027,7,1),jd(2028,1,1),jd(2028,7,1),jd(2029,1,1),jd(2030,1,1),jd(2032,1,1),jd(2035,1,1)])
    for d_ in ((2027,1,15),(2027,3,15),(2027,5,15),(2027,7,15)):
        t=jd(*d_); a,d,w,r,D,el=many(RR,tp,t); print('%d-%02d-%02d'%d_,' | '.join('%s: %.1f %+.1f +-%.1f sun %.0f big %.1f'%(cal(q)[:7],x,y,z,e,3.3+5*np.log10(rr*dd)+7.5*np.log10(rr) if 0 else 3.3+5*np.log10(dd)+10*np.log10(rr)) for q,x,y,z,e,rr,dd in zip(tp,a,d,w,el,r,D)))
    print('C. main body as bright as in 1739 (M1 3.3, 10 log r): magnitude at the May 2026 opposition, by arrival')
    t=jd(2026,5,15); tp=np.array([jd(y,1,1) for y in range(2027,2041)]); a,d,w,r,D,el=many(RR,tp,t); print(' '.join('%d:%.1f'%(2027+i,3.3+5*np.log10(D[i])+10*np.log10(r[i])) for i in range(len(tp)))); print('   distance from Sun',' '.join('%.0f'%x for x in r))
    print('   if brightness falls faster far out (bare 3 km rock, H 15):',' '.join('%d:%.1f'%(2027+i,15+5*np.log10(D[i]*r[i])) for i in range(len(tp))))
    print('D. naked eye? main body, best magnitude by arrival month')
    for m in range(1,13):
        T=jd(2028,m,15); best=(99,)
        for q in range(-60,91,5): a,d,w,r,D,el=many({'x':RR['X2_288_0']},np.array([T]),T+q); mg=3.3+5*np.log10(D[0])+10*np.log10(r[0]); best=min(best,(mg,q,el[0],D[0])) if el[0]>25 else best
        print('  arrival mid-%02d: mag %.1f at day %+d, sun-angle %.0f, dist %.2f'%(m,*best) if len(best)>1 else m)
