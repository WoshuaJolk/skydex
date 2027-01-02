"""Second test: every row of the raw files against its OWN position (no SIMBAD). usage: count.py <raw dir>"""
import sys,numpy as np
D=sys.argv[1]+'/';r=np.radians;rng=np.random.default_rng(7)
def rot(ra,de,T):  # Newcomb (Kinoshita/Explanatory Supplement) from B1900, T centuries tropical
    ze=r((2304.250*T+.302*T*T+.018*T**3)/3600);z=ze+r(.791*T*T/3600);th=r((2004.682*T-.426*T*T-.042*T**3)/3600)
    a,d=r(ra)+ze,r(de)
    A=np.cos(d)*np.sin(a);B=np.cos(th)*np.cos(d)*np.cos(a)-np.sin(th)*np.sin(d);C=np.sin(th)*np.cos(d)*np.cos(a)+np.cos(th)*np.sin(d)
    return np.degrees(np.arctan2(A,B)+z)%360,np.degrees(np.arcsin(C))
def gal50(ra,de):
    a,d,p=r(ra-192.25),r(de),r(27.4)
    b=np.degrees(np.arcsin(np.sin(d)*np.sin(p)+np.cos(d)*np.cos(p)*np.cos(a)))
    l=(303+np.degrees(np.arctan2(np.sin(a),np.cos(a)*np.sin(p)-np.tan(d)*np.cos(p))))%360
    return l,b
def sep(l,b,m,c):return np.degrees(np.arccos(np.clip(np.sin(r(b))*np.sin(r(c))+np.cos(r(b))*np.cos(r(c))*np.cos(r(l-m)),-1,1)))
F={'III/51B':('III_51B_vol2.dat',42,53,73,80,86,),'III/80':('III_80_vol3.dat',42,53,73,80,86),'III/133':('III_133_vol4.dat',42,53,73,80,86),'III/214':('III_214_vol5.dat',46,58,78,85,91)}
S={}
for k,(f,ir,idd,ip,il,ib) in F.items():
    R=[];bad=0
    for L in open(D+f,encoding='latin1'):
        try:
            z=L[ir:];sg=L[idd];q=L[idd+1:]
            ra=15*(int(z[:2])+int(z[3:5])/60+float(z[6:10].strip() or 30)/3600)
            s=q[6:8].strip();de=(int(q[:2])+int(q[3:5])/60+float(s or 30)/3600)*(-1 if sg=='-' else 1)
            p=L[ip:ip+6];m=p[:3].replace('-','').strip();pv=(int(m or 0)*60+int(p[4:6]),int(m or 0),'-' in p) if p[4:6].strip() else (np.nan,-1,False)
            R.append((int(L[:6]),ra,de,float(L[ib:ib+5]),*pv,bool(s),float(L[il:il+5])))
        except ValueError:bad+=1
    hd,ra,de,g,pv,pm,mi,sec,gl=[np.array(x) for x in zip(*R)]
    l,b=gal50(*rot(ra,de,.5));e=3600*(rot(ra,de,1.)[1]-de)
    print('\n==',k,'rows',len(R),'unread',bad,'| median |b diff|',np.median(abs(g-b)).round(3))
    ok=abs(abs(g)-abs(b))<=.08+.0*b
    for nm,z in [('-90..-2',b<-2),('-2..-1',(b>=-2)&(b<-1)),('-1..-.1',(b>=-1)&(b<-.1)),('.1..1',(b>.1)&(b<=1)),('>1',b>1)]:
        print('  lat',nm,'match',(z&ok).sum(),'sign reversed',(z&ok&(g*b<0)).sum(),'| fits neither',(z&~ok).sum())
    lw=ok&(g*b<0)&(abs(b)>.1)
    print('  minus listed on |g|<.95:',((g<0)&(g>-.95)).sum(),' lat wrong distinct HD',len(set(hd[lw])))
    v=pv*np.where(mi,-1,1);okp=abs(pv-abs(e))<=3
    for nm,z in [('<-60',e<-60),('-60..-8',(e>=-60)&(e<-8)),('8..60',(e>8)&(e<=60)),('>60',e>60)]:
        print('  prec',nm,'match',(z&okp).sum(),'sign reversed',(z&okp&(v*e<0)).sum(),'| fits neither',(z&~okp&np.isfinite(pv)).sum())
    pw=okp&(v*e<0)&(abs(e)>8);print('  prec wrong distinct HD',len(set(hd[pw])),'error/arcsec: median',np.median(2*abs(e[pw])) if pw.any() else 0,'max',(2*abs(e[pw])).max() if pw.any() else 0)
    S[k]=(set(hd[lw]),set(hd[pw]))
    if k=='III/80':
        z=(g>0)&(g<1.05)&(b<-.1)&(b>-1.05);print('  shuffle whole volume',np.mean([(abs(g[lw]+rng.choice(b,lw.sum()))<=.08).sum() for _ in range(200)]),'of',lw.sum())
        x=(b<-1)&(b>-1.1)|(b<-.9)&(b>-1);o=np.argsort(b[x]);print('  around -1:',[(round(float(b[x][i]),3),float(g[x][i])) for i in o][::3])
        # also check with longitude, a second coordinate
        print('  of wrong rows, longitude agrees within .15:',(abs((gl[lw]-l[lw]+180)%360-180)<.15).sum())
        raw3={h:(bb) for h,bb in zip(hd[lw],b[lw])}
lat=set().union(*[S[k][0] for k in S]);pr=set().union(*[S[k][1] for k in S]);print('\nlat',len(lat),'prec',len(pr),'both',len(lat&pr))
# II/114
R=[]
for L in open(D+'II_114_catalog',encoding='latin1'):
    ra=15*(int(L[13:15])+int(L[16:18])/60+int(L[19:21])/3600);s=-1 if L[22]=='-' else 1;dd=int(L[23:25]);dm=float(L[26:30])
    R.append((L[:12],ra,s*(dd+dm/60),float(L[31:36]),float(L[37:42]),dd,dm,s))
n,ra,de,l,b,dd,dm,s=[np.array(x) for x in zip(*R)];x=sep(l,b,*gal50(ra,de));bad=x>.3
print('\nII/114 rows',len(R),'off>.3:',bad.sum(),'range',x[bad].min().round(2),x[bad].max().round(2),'median',np.median(x[bad]).round(2),'names',len(set(n[bad])))
for nm,z in [('north',s>0),('-0',(s<0)&(dd==0)),('-1..-9',(s<0)&(dd>0)&(dd<10)),('<=-10',(s<0)&(dd>=10))]:print('  ',nm,z.sum(),'off',(z&bad).sum())
fx=sep(l,b,*gal50(ra,dd-dm/60));print('  +deg -min fits',(bad&(fx<.3)).sum(),'other reading +deg +min',(bad&(sep(l,b,*gal50(ra,dd+dm/60))<.3)).sum(),'moved over 5 deg',(x[bad]>5).sum())
i=np.where(bad)[0];print('  shuffle',np.mean([(sep(l[i],b[i],*gal50(ra[j:=rng.permutation(i)],(dd-dm/60)[j]))<.3).sum() for _ in range(200)]))
t=gal50(ra,de);print('  latitude off by',np.percentile(abs(b-t[1])[bad],[0,50,100]).round(1),'longitudes',np.percentile(t[0][bad],[0,10,50,90,100]).round(0))
w114={' '.join(q.split()) for q in n[bad]}
# II/237
c=[0]*6;w=[]
for L in open(D+'II_237_colors.dat',encoding='latin1'):
    try:g=float(L[35:40]);ra_=15*(int(L[41:43])+int(L[44:46])/60+float(L[47:51].strip() or 30)/3600);d=(int(L[53:55])+int(L[56:58])/60)*(-1 if L[52]=='-' else 1)
    except ValueError:continue
    b_=float(gal50(ra_,d)[1])
    if -1<b_<-.1 and abs(abs(g)-abs(b_))<=.12:
        c[0]+=1
        if g>0:c[1]+=1;w.append((L[:14].strip(),g,round(b_,2)))
    if .1<b_<1 and abs(abs(g)-abs(b_))<=.12:c[2]+=1;c[3]+=g<0
    if b_<-1 and abs(abs(g)-abs(b_))<=.12:c[4]+=1;c[5]+=g>0
print('\nII/237 south0.x,rev,north0.x,rev,south1+,rev',c);print(w)
H=lambda s:int(''.join(q for q in s.split()[1] if q.isdigit())) if s.startswith('HD') else s
A={H(q) for q in w114};B={H(q[0]) for q in w}
print('114 in Mich',sorted(A&(lat|pr),key=str),'237 in vol3 lat',len(B&lat),sorted(map(str,B-lat)))
print('ALL',len(lat|pr|A|B),'lat+114+237',len(lat|A|B),'lat+114',len(lat|A))
