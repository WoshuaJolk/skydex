"""Neighbor check of the measured sources (rules: amendment A2)"""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from sp import *
r=pd.read_csv(os.path.join(OUT,'result.csv')); T=targets().set_index('name'); cat=load_video(); mos={1:Mosaic(1),2:Mosaic(2)}; rows=[]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':'#191919'}); fig,ax=plt.subplots(len(r),6,figsize=(11.5,2.02*len(r)+.5))
for k,o in r.iterrows():
    t=T.loc[o['name']]; R=Region(t.ra,t.dec,cat,mos); R.noise(np.random.default_rng(7),within=3/60 if LOCAL else None); q=R.cat; cd=np.cos(np.radians(t.dec))
    d=np.hypot((q.RA2000-t.ra_deg_video)*cd,q.DEC2000-t.dec_deg_video)*3600; me=q.ID[d.idxmin()]; ej=max(0.03,q.J_MAGERR_APER_2[d.idxmin()])
    def go(tag,ra,dec,**kw):
        m=R.both(ra,dec,self_id=me,**kw); v=verdict(o.j_ab,ej,m['f1'],m['s1'],m['f2'],m['s2']); rows.append(dict(name=o['name'],case=tag,f1=m['f1'],f2=m['f2'],c36_45=v['c36_45'],m36_minus_j=v['m36_minus_j'],sn1=v['sn1'],sn2=v['sn2'],verdict=v['verdict']))
    go('as measured',t.ra,t.dec); g={ch:R.measure(ch,t.ra,t.dec,self_id=me,model=True) for ch in(1,2)}
    for i in d[(d<6)&(q.ID!=me)].sort_values().index:
        f=[dict(zip(g[ch]['ids'],g[ch]['flux'])).get(q.ID[i],np.nan) for ch in(1,2)]
        print(o['name'],'neighbor %.2f arcsec, J %.2f Ks %.2f (AB, 2 arcsec), fitted 3.6: %.2f 4.5: %.2f microJy'%(d[i],q.J_MAG_APER_2[i]-JOFF,q.KS_MAG_APER_2[i],*f))
    for i in d[(d<4)&(q.ID!=me)].index: go('without neighbor at %.2f'%d[i],t.ra,t.dec,skip=[q.ID[i]])
    for a,(x,y) in dict(E=(1,0),W=(-1,0),N=(0,1),S=(0,-1)).items(): go('moved 0.2 '+a,t.ra+.2*x/3600/cd,t.dec+.2*y/3600)
    for ch in(1,2):
        lim=2.2*np.abs(g[ch]['nonb'][HW-3:HW+4,HW-3:HW+4]).max()*.5
        for j,(n,l) in enumerate((('im','image'),('nonb','neighbors removed'),('res','all removed'))):
            z=ax[k,3*(ch-1)+j]; z.imshow(g[ch][n],origin='lower',cmap='gray_r',vmin=-.25*lim,vmax=lim); z.set_xticks([]); z.set_yticks([]); z.add_patch(plt.Circle((HW,HW),1.8/PIX,fc='none',ec='#f47230',lw=1.2))
            if k==0: z.set_title(f'{["3.6","4.5"][ch-1]} microns: {l}',fontsize=8.5)
    ax[k,0].set_ylabel(o['name'].split('-')[0],fontsize=9)
fig.tight_layout(h_pad=.4,w_pad=.3); fig.savefig(os.path.join(OUT,'..','plots','five_sources.png'),dpi=130,facecolor='white')
n=pd.DataFrame(rows).round(3); print(n.to_string()); n.to_csv(os.path.join(OUT,'neighbor_check.csv'),index=False)
