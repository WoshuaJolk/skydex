"""Where does the light go missing? TESS difference images of the four dips, against made-up dips at the 4 candidate places and against quiet times"""
import numpy as np
from multiprocessing import Pool
G=np.array([l.split() for l in open('g.tbl') if l[0] not in'\\|'],dtype=object);RA,DE=211.595886,-69.821012;cd=np.cos(np.radians(DE))
E={39:(2367.4505,6.6),65:(3069.5407,6.6),101:(4101.6425,6.6),102:(4142.9242,7.5)}
if __name__=='__main__':
    for s,(tc,du) in E.items():
        z=np.load(f'tc/{s}.npz');t=z['t']-56999.5;x=z['x'].astype(float);px,py=float(z['px']),float(z['py']);print(s,len(t),t.min().round(2),t.max().round(2),'pos',round(px,2),round(py,2),'in dip',(abs(t-tc)<du/48).sum(),'before',((t<tc-du/40)&(t>tc-1)).sum(),'after',((t>tc+du/40)&(t<tc+1)).sum())
        h=(t-tc)*24;w=abs(h)<20;o=w&(abs(h)>du/2+.5);i=abs(h)<du/2-1;b=np.median(x,0);X=np.vander(h/20,3);c=np.linalg.lstsq(X[o],x[o].reshape(o.sum(),-1),rcond=None)[0];d=(X[i]@c-x[i].reshape(i.sum(),-1)).mean(0).reshape(13,13);j,k=int(round(py)),int(round(px));print(d[j-3:j+4,k-3:k+4].round(1));print('median image',b[j-1:j+2,k-1:k+2].round(0).tolist())
