import sys; sys.argv=['x']; exec(open('sim.py').read().split("if __name__")[0])
m=np.array(list(GM.values()))
def en(s): x,v=XV(s); return .5*(m*(v[:5]**2).sum(1)).sum()-sum(m[i]*m[j]/np.linalg.norm(x[i]-x[j]) for i in range(5) for j in range(i))
for dt in (.4,.2):
    s=base(); s.integrator='whfast'; s.dt=dt*YR; s.ri_whfast.safe_mode=0; E=[en(s)]
    for t in range(1,2001): s.integrate(t*50.3*YR,exact_finish_time=0); E.append(en(s))
    d=np.array(E)/E[0]-1; print('step',dt,'yr, 100,000 yr: energy error min %.1e max %.1e, mean of first and last fifth %.2e %.2e'%(d.min(),d.max(),d[1:400].mean(),d[-400:].mean()))
