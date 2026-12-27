"""Older places of Gaia DR4 5601383548728752128, none of them measured by the entry's author.
Harvard plates: offsets per star and plate from the DASCH pipeline, published by Avi Agola (@Phytonking) in the follow-up harvard-pipeline-positions,
averaged here with separate code. 1999: 2MASS and UCAC4, calibrated on Gaia stars around the target (survey_field_stars.csv, from the Gaia archive).
Output: old_positions.csv. Times are years from 2017.5 (J2017.5). Places are mas east and north of the Gaia DR4 place at 2017.5."""
import csv,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));A=os.path.join(H,'..','harvard-pipeline-positions')
path=lambda yr:(-29.896+21.12317*(yr-2016),2.807+.03916*(yr-2016))   # straight Gaia DR3 path
rd=lambda f:list(csv.DictReader(open(f)))
stars=rd(f'{A}/stars.csv');T=[s['star'] for s in stars if s['src']=='5601383548728752128'][0];blend={s['star']:s['blend']=='True' for s in stars}
rows=[r for k in('a','b','mf') for r in rd(f'{A}/offsets_{k}.csv')];out=[]
def huber(d,s):
    m=np.median(d)
    for _ in range(60):
        z=abs(d-m)/s;w=np.where(z<1.5,1,1.5/np.maximum(z,1e-9))/s**2;m=(w*d).sum()/w.sum()
    return 1e3*m
def plates(group,label,ser,lo,hi):
    by={}
    for r in rows:
        if r['series'] in ser and lo<float(r['yr'])<hi and float(r['sx'])<1.6 and float(r['sy'])<1.6:by.setdefault(r['star'],[]).append([float(r[k]) for k in('yr','dx','sx','dy','sy')])
    f=lambda a:(huber(a[:,1],a[:,2]),huber(a[:,3],a[:,4]));t=np.array(by[T]);me=np.array(f(t))
    N=np.array([f(np.array(v)) for s,v in by.items() if s!=T and not blend[s] and len(v)>=max(3,.5*len(t))]);md=np.median(N,0);c=N-md
    e=[max(np.percentile(abs(c[:,k]),68.27),1.4826*np.median(abs(c[:,k]))) for k in(0,1)];me=me-md
    add(group,label,t[:,0].mean(),*me,*e,len(t),(np.hypot(*c.T)>=np.hypot(*me)).sum(),len(N))
def add(g,l,yr,x,y,ex,ey,n,far,tot):
    p=path(yr);out.append([g,l,'%.2f'%yr,'%.4f'%(yr-2017.5),'%.0f'%x,'%.0f'%y,'%.1f'%(p[0]+x),'%.1f'%(p[1]+y),'%.1f'%ex,'%.1f'%ey,n,far,tot]);print(*out[-1])
plates('harvard24','Harvard 24-inch',['a'],1885,1912);plates('harvard24','Harvard 24-inch',['a'],1912,1930);plates('harvard24','Harvard 24-inch',['a'],1930,1955)
plates('harvard8_10','Harvard 8-inch',['b','bi'],1885,1912);plates('harvard8_10','Harvard 8-inch',['b','bi'],1930,1955);plates('harvard8_10','Harvard 10-inch',['mf'],1912,1930);plates('harvard8_10','Harvard 10-inch',['mf'],1930,1955)
F=np.genfromtxt(f'{H}/survey_field_stars.csv',delimiter=',',names=True,dtype=None,encoding='utf8');X=F[0];B=F[1:];B=B[B['good']==1]
def survey(label,te,tn,t,pe,pn,h,ed):
    k=np.isfinite(te)&np.isfinite(tn);b=B[k];re=te[k]-b['east_mas']-b['motion_east']*(t+1.5);rn=tn[k]-b['north_mas']-b['motion_north']*(t+1.5)
    q=lambda r:abs(r-np.median(r))<4*1.4826*np.median(abs(r-np.median(r)));g=q(re)&q(rn);x,y,re,rn,mg=b['east_mas'][g]/6e4,b['north_mas'][g]/6e4,re[g],rn[g],b['magnitude'][g]
    def at(x0,y0,no=None):   # local plane, Gaussian weight h arcmin
        d=np.hypot(x-x0,y-y0);w=np.exp(-.5*(d/max(h,np.sort(d)[13]/2))**2)
        if no is not None:w[no]=0
        M=np.column_stack([np.ones_like(x),x-x0,y-y0])*np.sqrt(w)[:,None];return [np.linalg.lstsq(M,r*np.sqrt(w),rcond=None)[0][0] for r in(re,rn)]
    s=np.where((mg>12.3)&(mg<14.3)&(np.hypot(x,y)<13))[0];L=np.array([(re[i],rn[i]) for i in s])-np.array([at(x[i],y[i],i) for i in s])   # leave one out
    rob=1.4826*np.median(abs(L-np.median(L,0)),0);e=np.hypot(np.maximum(rob,np.sqrt((np.clip(L,-150,150)**2).mean(0))),ed);c=at(pe/6e4,pn/6e4);yr=t+2017.5;p=path(yr);off=(pe-c[0]-p[0],pn-c[1]-p[1])
    add('survey1999',label,yr,*off,*e,1,(np.hypot(*L.T)>=np.hypot(*off)).sum(),len(L))
f=lambda k:float(X[k]);t=f('S1_time_yr')
survey('2MASS',B['S1_east_mas'].astype(float),B['S1_north_mas'].astype(float),t,f('S1_east_mas'),f('S1_north_mas'),1.5,(0,0))
t=-18.3;S=lambda b,c:b[f'S2_{c}_mas'].astype(float)+b[f'S2_motion_{c}'].astype(float)*(t+17.5)   # UCAC4 line at its CCD exposures; their exact date is not listed (about 1998 to 2000.5): 5 and 4 mas added
survey('UCAC4',S(B,'east'),S(B,'north'),t,f('S2_east_mas')+f('S2_motion_east')*(t+17.5),f('S2_north_mas')+f('S2_motion_north')*(t+17.5),30.,(5,4))
with open(f'{H}/old_positions.csv','w',newline='') as o:
    w=csv.writer(o);w.writerow('group,source,year,time_yr,east_off_dr3_path_mas,north_off_dr3_path_mas,east_mas,north_mas,error_east_mas,error_north_mas,plates,comparison_stars_as_far_off,comparison_stars'.split(','));w.writerows(out)
