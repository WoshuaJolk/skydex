"""Offline check of the claim's numbers from the two tables next to this file (standard library only)."""
import csv,os,collections,datetime as D
H=os.path.dirname(os.path.abspath(__file__)); L=lambda f:list(csv.DictReader(open(os.path.join(H,f))))
T=L('poss2_corrected_times.csv'); A=L('asteroid_checks.csv'); by={r['plateID']:r for r in T}
c=[r for r in T if r['corrected_UT']]; print('plates',len(T),dict(collections.Counter(r['status'] for r in T)))
for r in c:  # redo the arithmetic
    u=r['listed_UT']; t=D.datetime.fromisoformat(u[:10])+D.timedelta(days=int(r['shift_days']),minutes=round((int(u[11:13])+int(u[14:16])/100)*60))
    assert t.strftime('%Y-%m-%dT%H:%M')==r['corrected_UT'],r
day=sum(r['shift_days']=='1' for r in c); print('date one day early:',day,'| only the time wrong:',sum(r['shift_days']=='0' and int(r['error_min'])!=0 for r in c),'| right as listed:',sum(int(r['error_min'])==0 for r in c),'| placeholder:',len(T)-len(c))
print('impossible minutes (60-99):',sum(int(r['listed_UT'][14:16])>59 for r in T))
e=sorted(abs(int(r['error_min'])-1440*int(r['shift_days'])) for r in c); print('time of day, listed minus true: median',e[len(e)//2],'min, max',e[-1])
ok=sum(int(a['trail_day'])==int(by[a['plateID']]['shift_days']) for a in A); print('asteroid cases',len(A),'on',len({a['plateID'] for a in A}),'plates; day agrees with table:',ok)
f=[a for a in A if a['test']=='fresh']; print('written year rule, fresh test:',sum(int(a['trail_day'])==(int(a['listed_UT'][:4])%4!=1) for a in f),'of',len(f))
for k in('decimal','clock'):
    z=sorted(int(a[f'start_minus_{k}_min']) for a in A); print(f'trail start minus {k} reading: median {z[len(z)//2]} min, within 10 min {sum(abs(x)<=10 for x in z)} of {len(z)}')
assert ok==len(A); print('OK')
