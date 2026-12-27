"""Figure: where the star stood, and the weights each set of places allows. Reads old_positions.csv, results.json, curves.json."""
import csv,json,os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__));R=json.load(open(f'{H}/results.json'));C=json.load(open(f'{H}/curves.json'));P=list(csv.DictReader(open(f'{H}/old_positions.csv')))
plt.rcParams.update({'font.family':['Inter','DejaVu Sans'],'font.size':10.5,'axes.edgecolor':'#bbbbbb','text.color':'#191919','axes.labelcolor':'#191919','xtick.color':'#555555','ytick.color':'#555555'})
f,(a,b)=plt.subplots(1,2,figsize=(13.4,5.3),gridspec_kw=dict(width_ratios=[1.18,1],wspace=.86))
for m,s,l in(('8','-','8 Suns'),('2.3','--','2.3 Suns'),('1.4',':','1.4 Suns')):
    c=np.array(C[m]);a.plot(c[:,0],c[:,2],s,color='#444444',lw=2 if m=='8' else 1.6,zorder=2);k=np.argmin(abs(c[:,0]-1896));a.annotate(l,(1894,c[0,2]),ha='right',va='center',fontsize=10,color='#191919',annotation_clip=False)
for g,l,col,mk in(('harvard8_10','Harvard 8- and 10-inch','#f47230','s'),('harvard24','Harvard 24-inch','#257de0','o'),('survey1999','2MASS and UCAC4','#00b894','D')):
    q=[p for p in P if p['group']==g];a.errorbar([float(p['year'])+(1.2 if p['source']=='2MASS' else 0) for p in q],[float(p['north_off_dr3_path_mas']) for p in q],yerr=[float(p['error_north_mas']) for p in q],fmt=mk,ms=7,color=col,elinewidth=1.6,mec='white',mew=1,label=l,zorder=4)
Q=R['photographs of the entry, not used']['measured'];q=[(1956.2,Q['Palomar 1956, entry'][1],65),(1979.8,Q['UK 1979-80, entry'][1],59),(1992.18,Q['UK 1992, entry'][1],67)]
a.errorbar([x[0] for x in q],[x[1] for x in q],yerr=[x[2] for x in q],fmt='^',ms=7,color='white',mec='#666666',ecolor='#999999',elinewidth=1.4,mew=1.4,label="Palomar and UK, the entry's\n(not used in the fit)",zorder=3)
a.axhline(0,color='#cccccc',lw=1,zorder=1);a.set(xlim=(1895,2022),ylim=(-1800,120),xlabel='Year',ylabel='North of the straight Gaia DR3 path (mas)');a.set_title('Where the star stood',loc='left',fontweight='bold',fontsize=12);a.legend(frameon=False,fontsize=9.5,loc='lower right')
N=[('Gaia only','Gaia alone'),('surveys of 1999','with 2MASS, UCAC4 (1999)'),('Harvard 8- and 10-inch','with Harvard 8- and 10-inch'),('Harvard 24-inch','with Harvard 24-inch'),('all','with all of them'),('all, errors doubled','with all, errors doubled')]
for i,(k,l) in enumerate(N):
    for dy,t,al in((.0,'',1),):
        r=R[k];lo,hi=[(v if v else (.7,45)[j]) for j,v in enumerate(r['range997'])];b.plot([lo,hi],[i,i],color='#a9cbf3',lw=6,solid_capstyle='round',zorder=2);b.plot(r['range95'],[i,i],color='#257de0',lw=6,solid_capstyle='round',zorder=3)
        b.text(50,i,f"{r['range95'][0]:.1f} to {r['range95'][1]:.1f}",va='center',ha='left',fontsize=10)
b.axvline(1.4,color='#888888',lw=1,ls=':',zorder=1);b.axvline(2.3,color='#888888',lw=1,ls='--',zorder=1);b.text(1.36,-.62,'white\ndwarf',ha='right',va='center',fontsize=8.8,color='#555555');b.text(2.42,-.62,'neutron\nstar',ha='left',va='center',fontsize=8.8,color='#555555')
b.set(xscale='log',xlim=(.6,45),ylim=(5.6,-1),xlabel='Weight of the hidden body (Suns)');b.set_yticks(range(6),[l for _,l in N]);b.set_xticks([1,2,5,10,20,40],['1','2','5','10','20','40']);b.minorticks_off();b.set_title('Weights allowed: 95% (dark), 99.7% (light)',loc='left',fontweight='bold',fontsize=12);b.text(50,-.62,'95% range',fontsize=9,va='center',color='#555555')
for x in(a,b):x.spines[['top','right']].set_visible(False);x.grid(axis='x' if x is b else 'y',color='#eeeeee',zorder=0);x.set_axisbelow(True)
a.set_ylabel('');a.text(1895,175,'North of the straight Gaia DR3 path, in mas',fontsize=9.5,color='#555555');a.set_title('Where the star stood',loc='left',fontweight='bold',fontsize=12,pad=24);b.set_title('Weights allowed: 95% (dark), 99.7% (light)',loc='left',fontweight='bold',fontsize=12,pad=24);a.yaxis.tick_right();a.spines['left'].set_visible(False)
out=sys.argv[1] if len(sys.argv)>1 else f'{H}/../../assets/{os.path.basename(H)}/figure.webp';f.savefig('/tmp/fig.png',dpi=130,bbox_inches='tight',facecolor='white')
from PIL import Image;Image.open('/tmp/fig.png').convert('RGB').save(out,quality=88,method=6);print(os.path.getsize(out))
