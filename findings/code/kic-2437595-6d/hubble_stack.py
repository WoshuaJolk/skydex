"""hubble_stack.py <folder with the cut-outs> <green|red> <turn180|turn90> : as hubble_limits.py, for two images of nearly the same colour together. green = F606W and F547M, red = F814W of WFC3 and of ACS (weights from the scatter 0.5 to 1.5 arcsec away). Writes stack_<colour>_<way>.csv and the map of leftover light."""
import sys,csv; COL,WAY=sys.argv[2:4]; sys.argv=[sys.argv[0],sys.argv[1],'none_'+COL]
src=open('hubble_limits.py',encoding='utf8').read(); exec(src[:src.index('for name in FILT:')])
FILES=dict(green=['wfc3_uvis_f606w','wfc3_uvis_f547m'],red=['wfc3_uvis_f814w','acs_wfc_f814w'])[COL]; clean=(lambda S:S-np.rot90(S,2)) if WAY=='turn180' else (lambda S:S-np.median([np.rot90(S,k) for k in (1,2,3)],0)); D=[]
for n in FILES:
    f=[q for q in glob.glob(sys.argv[1]+'/*.fits') if q.endswith(n+'.fits')][0]; I,pos=load(f); e1,n1,_=centre(I,pos,0,0,.12,.6); e2,n2,_=centre(I,pos,NE,NN,.06,.3); S=grid(I,pos,e1,n1); P=grid(I,pos,e2,n2); P=P-np.median(P[(RR>.45)&(RR<.6)]); P=np.where(RR<.32,P,0); K=np.where(RR<.13,P,0); D.append((S,P,K/(K**2).sum()))
fit=lambda R,K: fftconvolve(R,K[::-1,::-1],mode='same'); A=[fit(clean(S),K) for S,_,K in D]; m=(RR>.5)&(RR<1.5); W=np.array([(1.4826*np.median(np.abs(a[m]-np.median(a[m]))))**-2. for a in A]); W/=W.sum(); mix=lambda Q: sum(w*q for w,q in zip(W,Q)); A0=mix(A); print(COL,WAY,'weights',W.round(2))
R_={d:A0[np.abs(RR-d)<.04] for d in SEP}; med={d:np.median(v) for d,v in R_.items()}; sig={d:1.4826*np.median(np.abs(v-med[d])) for d,v in R_.items()}; out=[]
for d in SEP:
    lim=''; 
    for mag in np.arange(2.5,9.6,.25):
        k=0
        for t in np.radians(ANG):
            x,y=d*np.cos(t),d*np.sin(t); c=[(Y-y)/PX+N,(X-x)/PX+N]; B=mix([fit(clean(S+map_coordinates(P,c,order=1)*10**(-.4*(mag-DM))),K) for S,P,K in D]); j,i=int(round(y/PX))+N,int(round(x/PX))+N; k+=B[j-1:j+2,i-1:i+2].max()-med[d]>5*sig[d]
        if k<.9*len(ANG): break
        lim=mag
    out.append((d,lim,round(DM-2.5*np.log10(5*sig[d]),2)))
w=csv.writer(open('stack_%s_%s.csv'%(COL,WAY),'w',newline='')); w.writerow(['separation_arcsec','limit_90_percent_found','limit_5_sigma']); w.writerows(out); np.save('map_%s_%s.npy'%(COL,WAY),A0); print(' '.join('%.2f:%s/%.1f'%q for q in out),flush=True)
