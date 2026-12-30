from two import *
D=365.25
def st1(a):return fitn(a[0],a[1],a[2],60)
if __name__=='__main__':
  with Pool(9) as pp:
    for ks in((),(1,2),(1,2,3)):
        J=[([P/D,e,f*P/D],.1,ks) for P in np.geomspace(60,4500,24) for e in(.1,.5) for f in(0,.25,.5,.75)]
        o=sorted(pp.map(st1,J,chunksize=4),key=lambda x:x[0])[0];r=sol(o[1],.1,ks)
        print('one orbit, scan-angle terms',ks,'chi2(ja .1) %.1f'%o[0],'P %.1f e %.2f'%(o[1][0][0]*D,o[1][0][1]),'rms %.3f'%r[2].std(),'size',size(np.r_[r[1][:5],r[1][5:9]])[0].round(2),flush=True)
    for ks in((),(2,),(1,2)):
        J=[([Po/D,.3,f*Po/D,P/D,.1,g*P/D],.02,ks) for Po in(1500,2000,3000) for f in(.25,.6,.9) for P in np.geomspace(40,900,30) for g in(0,.5)]
        o=sorted(pp.map(st1,J,chunksize=6),key=lambda x:x[0]);c,q=o[0];r=sol(q,.02,ks);print('two orbits, terms',ks,'chi2(ja .02) %.1f passes %d params %d'%(c,N,5+7*2+2*len(ks)),'rms %.3f'%r[2].std())
        seen=[]
        for c,q in o:
            k=(round(np.log(q[1][0])*15),round(np.log(q[0][0])*3))
            if k in seen:continue
            seen.append(k);p=sol(q,.02,ks)[1];print('   chi2 %.1f'%c,' | '.join('P %.1f e %.2f size %.2f tilt %.0f'%(q[i][0]*D,q[i][1],*size(np.r_[p[:5],p[5+4*i:9+4*i]])) for i in(0,1)),'plx %.3f'%p[4])
            if len(seen)==6:break
        sys.stdout.flush()
