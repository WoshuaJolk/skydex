from cal import *; import csv
RR=roads(); arr=[jd(y,m,15) for y,m in [(2027,k) for k in range(1,13)]+[(2028,k) for k in range(1,13,2)]]+[jd(y,7,1) for y in (2029,2030,2031,2032,2034)]
dates=[jd(2027,1,1)+k*14 for k in range(27)]; out=csv.writer(open('search_map.csv','w')); out.writerow('sky_date_0h,arrival_date_at_sun,ra_deg_j2000,dec_deg_j2000,half_width_deg,sun_angle_deg,distance_from_earth_au,distance_from_sun_au'.split(',')); n=0
for t in dates:
    tp=np.array([a for a in arr if a>t-45]); a,d,w,r,D,el=many(RR,tp,t)
    for k in range(len(tp)):
        if el[k]>=30: out.writerow([cal(t)[:10],cal(tp[k])[:10],'%.2f'%a[k],'%.2f'%d[k],'%.2f'%max(w[k],.1),'%.0f'%el[k],'%.2f'%D[k],'%.2f'%r[k]]); n+=1
print(n,'rows')
x=json.load(open('obs_X2.json')); print('one station (N88), X2:',[(r['obstime'][5:10],r['mag']) for r in x if r['stn']=='N88' and r['mag']])
x=json.load(open('obs_W1.json')); print('N88, W1:',[(r['obstime'][5:10],r['mag']) for r in x if r['stn']=='N88' and r['mag']])
