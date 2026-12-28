"""Correct the UT dates and times of the Palomar POSS-II plates in STScI's SurveyPlateList.txt. usage: make_table.py IMPOSS.py LIST OUT.csv"""
import sys,io,contextlib,re,collections,csv
imp,lst,out=sys.argv[1:4]; sys.argv=[imp,lst]
with contextlib.redirect_stdout(io.StringIO()): exec(open(imp).read())
def cal(j):
    z=int(j+.5); f=j+.5-z; a=int((z-1867216.25)/36524.25); a=z+1+a-a//4; b=a+1524; c=int((b-122.1)/365.25); d=int(365.25*c); e=int((b-d)/30.6001); day=b-d-int(30.6001*e); mo=e-1 if e<14 else e-13; y=c-4716 if mo>2 else c-4715; return y,mo,day,f
rows=[]; N=collections.Counter()
for k,v in C.items():
    if not(k[1].startswith('POSSII') and 'Oschin' in k[0]): continue
    for x in v:
        r=x[4]; u=r['UTobservation']; y=int(u[:4]); base=jd(u[:10]+'T00:00'); h=int(u[11:13])+int(u[14:16])/100
        rule=0 if y%4==1 else 1; l=abs((float(r['hourangle'])+12)%24-12); d={}
        for s in(-1,0,1,2):
            ha=look(base+s+h/24,float(r['RightAscension']),float(r['Declination']),float(r['longitude']),float(r['latitude']))[2]; d[s]=min(abs(ha-l),abs(ha+l))*60
        best=min(d,key=d.get); amb=l<.2; hv='unclear' if amb or d[best]>1.6 else 'agrees' if best==rule else 'disagrees'
        L=366 if y%4==0 else 365; ed=(float(r['Epoch'])-y)*L-(base-jd(f'{y}-01-01T00:00')); s=round(ed-h/24); res=ed-h/24-s
        ph=u.startswith('1952-08-22T05:53')
        hv='unclear' if amb or d[best]>1.6 else 'agrees' if best==s else 'disagrees'
        st='placeholder' if ph else 'epoch unusable' if s not in(0,1) or abs(res)>.35 else 'day confirmed by hour angle' if hv=='agrees' else 'day from epoch only' if hv=='unclear' else 'provisional: hour angle disagrees'
        N[st]+=1; ok=st.startswith(('day','prov')); Y,M,D,_=cal(base+(s if ok else 0)); mi=round(h*60); assert mi<1440; rule=s; ev=round(res,2)
        if ph: E0=float(r['Epoch']); y0=int(E0); J=jd(f'{y0}-01-01T00:00')+(E0-y0)*(366 if y0%4==0 else 365); Y,M,D,_=cal(J)
        rows.append(dict(plateID=r['plateID'],plateLabel=r['plateLabel'],survey=r['Survey'],region=r['Region'],listed_UT=u.rstrip('.'),corrected_UT=f'{Y}-{M:02d}-{D:02d}T{mi//60:02d}:{mi%60:02d}' if ok else '',error_min=round(((rule*24+h)-(int(u[11:13])+int(u[14:16])/60))*60) if ok else '',hour_angle=hv,epoch_residual_days=ev,status=st,approx_date_from_epoch=f'{Y}-{M:02d}-{D:02d}' if ph else '',shift_days=s if ok else '',_de=round(ed,2),_best=best))
rows.sort(key=lambda r:(r['survey'],r['plateLabel']))
with open(out,'w',newline='') as f: w=csv.DictWriter(f,[c for c in rows[0] if c[0]!='_'],extrasaction='ignore'); w.writeheader(); w.writerows(rows)
print(len(rows),dict(N)); g=[r for r in rows if r['corrected_UT']]; print('date changes',sum(r['corrected_UT'][:10]!=r['listed_UT'][:10] for r in g),'| only the time changes',sum(r['corrected_UT'][:10]==r['listed_UT'][:10] and r['error_min']!=0 for r in g),'| nothing changes',sum(r['error_min']==0 for r in g))
print(collections.Counter((r['listed_UT'][:4],r['shift_days']) for r in g if (r['shift_days']==0)!=(int(r['listed_UT'][:4])%4==1)))
print('exceptions to year rule:',[(r['listed_UT'],r['shift_days']) for r in g if (r['shift_days']==0)!=(int(r['listed_UT'][:4])%4==1)][:60])
for r in rows:
    if r['status'] in('epoch unusable',): print(r['plateID'],r['plateLabel'],r['listed_UT'],'epoch-listed',r['_de'],r['epoch_residual_days'],r['hour_angle'])
e=[abs(int(r['error_min'])) for r in g if r['shift_days']==0]; e2=[abs(int(r['error_min'])-1440*r['shift_days']) for r in g]; print('time-of-day error: median',sorted(e2)[len(e2)//2],'max',max(e2),'over 10 min',sum(a>10 for a in e2))
