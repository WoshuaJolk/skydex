# groups, plot points, pull of the visible neighbours
import csv,math
C=list(csv.DictReader(open('cause.csv'))); curve={'4735187463722707968','31251045334952960','1491634483976350720','2586715870164766464','2359289449102200192','6610000744953155456'}
g={'noise':[],'curve':[],'open':[]}
for r in C: g['curve' if r['id'] in curve else 'noise' if float(r['p_noise'])>=.05 else 'open'].append(r)
for k,v in g.items():
    print(k,len(v),[(r['id'],round(float(r['P']),2),round(float(r['gain'])),r['p_noise']) for r in v]); open(f'pts_{k}.csv','w').write('period_days,gain\n'+''.join('%.3f,%s\n'%(float(r['P']),r['gain']) for r in sorted(v,key=lambda r:float(r['P']))))
print('single stars reach (median of best short period): %.0f to %.0f'%(min(float(r['sim_med']) for r in C),max(float(r['sim_med']) for r in C))); m=sorted(float(r['sim_med']) for r in C)[len(C)//2]; open('pts_line.csv','w').write(f'period_days,gain\n0,{m}\n95,{m}\n')
print('noise group: published period is not the best short one in',sum(float(r['best_short'])>float(r['gain'])+.5 for r in g['noise']),'of',len(g['noise']))
for nm,plx,ra,de,ra2,de2,a,M in(('HIP 15255',17.38,49.190248961202116,-52.928919419858104,49.19018308479617,-52.92793222696225,(.187,-.126),.35),('BD+12 168B',22.5,20.654506794967176,12.750998867188512,20.655149035965447,12.752468077982716,(.004,.051),.75)):
    x=(ra2-ra)*3600*math.cos(math.radians(de)); y=(de2-de)*3600; s=math.hypot(x,y); r=s/plx*1e3; print(nm,'neighbour %.2f arcsec, direction %.0f deg, %.0f au; its largest pull with %.2f suns %.4f mas/yr2; measured %.3f, direction %.0f deg; a body of 1 sun must be within %.0f au'%(s,math.degrees(math.atan2(x,y))%360,r,M,39.48*M/r**2*plx,math.hypot(*a),math.degrees(math.atan2(*a))%360,math.sqrt(39.48/(math.hypot(*a)/plx))))
