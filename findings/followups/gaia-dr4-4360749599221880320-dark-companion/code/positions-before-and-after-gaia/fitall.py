from core import *
def new(keep=None,skip=(),infl=1.,ps1=2.7,other=2.):
    """my epoch means; a 2.7 mas shared offset for Pan-STARRS1 and 2 mas each for VISTA and DECam"""
    T=pd.read_csv('target_epochs.csv');T['sv']=np.where(T.grp.str.startswith('ps1'),'ps1',np.where(T.grp=='vista10','vista','dec'));T=T[[not any(g.startswith(k) for k in skip) and (keep is None or any(g.startswith(k) for k in keep)) for g in T.grp]]
    T=T.assign(x=T.x_abs,y=T.y_abs,ex=T.ex*infl,ey=T.ey*infl);off={k:(ps1 if k=='ps1' else other) for k in T.sv.unique()};return T[['sv','t','x','y','ex','ey']].reset_index(drop=True),off
if __name__=='__main__':
    G=raw_gaia();Z=pub_ground(('ztf',));R=[table(joint(G),'Gaia'),table(joint(G,[new(['vista','dec'])]),'Gaia+VISTA+DECam (no PS1, no ZTF)'),table(joint(G,[new()]),'Gaia+PS1(mine)+VISTA+DECam'),table(joint(G,[new(),Z]),'+ their ZTF'),table(joint(G,[new(['vista'])]),'Gaia+VISTA'),table(joint(G,[new(['dec'])]),'Gaia+DECam'),table(joint(G,[new(['dec13','dec14','dec15'])]),'Gaia+DECam 2013-15'),table(joint(G,[new(['ps1'])]),'Gaia+PS1(mine)')]
    R=pd.DataFrame(R).round(2);R.to_csv('model_comparison.csv',index=False);print(R.to_string())
