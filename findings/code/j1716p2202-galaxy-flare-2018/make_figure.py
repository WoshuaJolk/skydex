"""make_figure.py : draws the figure of the page from series.csv and numbers.json (numpy, matplotlib, pillow)"""
import csv,json,os,sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from datetime import date
os.chdir(os.path.dirname(os.path.abspath(__file__))); out=sys.argv[1] if len(sys.argv)>1 else 'figure.webp'
S={}; [S.setdefault(r['series'],[]).append([float(r[k]) for k in('mjd','value','error')]) for r in csv.DictReader(open('series.csv'))]; S={k:np.array(v) for k,v in S.items()}; N=json.load(open('numbers.json'))
INK,SOFT,GRID='#191919','#666666','#e4e4e4'; C=dict(G='#257de0',g='#00a383',r='#f47230'); MK=dict(G='o',g='s',r='^')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12.5,'axes.edgecolor':'#9a9a9a','axes.labelcolor':INK,'xtick.color':SOFT,'ytick.color':SOFT,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False})
mj=lambda y,m,d:(date(y,m,d)-date(1858,11,17)).days; yr=lambda t:2000+(t-51544.5)/365.25
F,(a,b,c)=plt.subplots(3,1,figsize=(9.6,11.6),gridspec_kw=dict(height_ratios=[1,1.55,.95],hspace=.42)); F.patch.set_facecolor('white')
for x in(a,b,c): x.grid(axis='y',color=GRID,lw=.8); x.set_axisbelow(True); x.tick_params(length=3)
G=S['gaia_G_added_uJy']; q=N['gaia']['quiet_uJy']; g0=10**(-.4*(N['ztf_g']['quiet_mag']-23.9)); g=S['ztf_g_added_uJy']; M=S['ztf_g_month_uJy']
a.axhline(0,color='#9a9a9a',lw=1); a.plot(yr(np.r_[g[:,0],M[:,0]]),100*np.r_[g[:,1],M[:,1]]/g0,ls='',marker=MK['g'],ms=5,color=C['g'],mec='white',mew=.6,label='ZTF g (nights in 2018, then monthly medians)')
a.plot(yr(G[:,0]),100*G[:,1]/q,ls='',marker=MK['G'],ms=6.5,color=C['G'],mec='white',mew=.6,label='Gaia G (visits)')
a.set_ylabel('Change in light\n(% of quiet level)'); a.set_xlim(2014.4,2026); a.set_ylim(-12,95); a.set_title('One flare seen in eleven years',loc='left',fontsize=14,fontweight='bold'); a.legend(frameon=False,loc='upper right',fontsize=11.5)
r0,r1=mj(2018,3,9),mj(2018,6,21); b.axvspan(r0,r1,color='#f1efe9',zorder=0); b.text(r0+4,41,"ZTF's comparison\nimages were taken\nin these weeks",fontsize=11.5,color=SOFT,va='top')
b.axhline(0,color='#9a9a9a',lw=1)
for k,s,n in(('g','ztf_g_added_uJy','ZTF g'),('r','ztf_r_added_uJy','ZTF r'),('G','gaia_G_added_uJy','Gaia G')): x=S[s]; b.errorbar(x[:,0],x[:,1],x[:,2],ls='',marker=MK[k],ms=7 if k=='G' else 5.5,color=C[k],mec='white',mew=.6,elinewidth=1,label=n,zorder=4 if k=='G' else 3)
x=mj(2018,6,12); b.plot([x,x],[0,150],color=SOFT,lw=1,ls=(0,(4,3)),zorder=1); b.text(x+13,150,'12 June: first detection in public ZTF alerts,\n"fainter than the comparison image"',fontsize=11.5,color=INK,va='top')
b.set_ylim(-14,170); b.set_ylabel('Added light\n(microjansky, AB)'); b.set_title('The flare of 2018',loc='left',fontsize=14,fontweight='bold'); b.legend(frameon=False,loc='center right',fontsize=11.5,bbox_to_anchor=(1,.52))
D=S['g_minus_r']; c.errorbar(D[:,0],D[:,1],D[:,2],ls='',marker='o',ms=7,color=INK,mec='white',mew=.6,elinewidth=1.2); c.set_ylim(.45,-.85); c.set_ylabel('Colour of the added\nlight, g - r (mag)'); c.set_title('It stayed blue while it faded',loc='left',fontsize=14,fontweight='bold'); c.text(mj(2017,12,8),-.72,'bluer',color=SOFT,fontsize=11.5); c.text(mj(2017,12,8),.38,'redder',color=SOFT,fontsize=11.5)
tk=[(2017,12),(2018,1),(2018,2),(2018,3),(2018,4),(2018,5),(2018,6),(2018,7),(2018,8),(2018,9),(2018,10),(2018,11),(2018,12),(2019,1)]
for x in(b,c): x.set_xlim(mj(2017,12,1),mj(2019,1,5)); x.set_xticks([mj(y,m,1) for y,m in tk]); x.set_xticklabels(['Dec\n2017','Jan\n2018','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec','Jan\n2019'])
F.subplots_adjust(left=.13,right=.975,top=.965,bottom=.055); F.savefig('figure_tmp.png',dpi=140); from PIL import Image; Image.open('figure_tmp.png').convert('RGB').save(out,'WEBP',quality=88,method=6); os.remove('figure_tmp.png'); print(out,os.path.getsize(out)//1024,'KB')
