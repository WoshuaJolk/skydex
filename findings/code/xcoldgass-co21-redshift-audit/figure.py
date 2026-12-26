"""Plot the measured velocity offsets and the highest-S/N WILMA example."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import numpy as np
import pandas as pd

from audit import get_files, spectra


def plot(inputs,results):
    get_files(inputs,False)
    profiles=spectra(inputs)
    hq=pd.read_csv(results/'high_quality.csv').set_index('ID')
    ident=hq.loc[hq.backend21=='WILMA','sn21'].idxmax()
    row=hq.loc[ident]
    bg='#101a28'
    white='#edf4fc'
    subtle='#a9bfd4'
    grid='#304154'
    amber='#ffbf69'
    teal='#51e0cb'
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
                         'text.color':white,'axes.labelcolor':subtle,
                         'xtick.color':subtle,'ytick.color':subtle,
                         'axes.facecolor':bg,'figure.facecolor':bg,
                         'axes.spines.top':False,'axes.spines.right':False,
                         'axes.edgecolor':grid,'axes.axisbelow':True})
    fig=plt.figure(figsize=(8.4,8.4),dpi=125)
    left=0.13
    ax=fig.add_axes([left,0.575,0.82,0.255])
    fig.text(0.055,0.948,'xCOLD GASS    /    IRAM 30 m',fontsize=10,color=teal,weight='bold')
    fig.text(0.055,0.894,'One catalog field, two different patterns',fontsize=19.6,weight='bold')
    fig.text(0.055,0.855,'CO(2–1) velocities relative to the optical redshift, in km/s',color=subtle,fontsize=12.5)
    ax.grid(True,color=grid,alpha=.64,lw=.7)
    ax.set_xlim(-128,108)
    ax.set_ylim(-44,56)
    ax.xaxis.set_major_locator(MultipleLocator(25))
    ax.yaxis.set_major_locator(MultipleLocator(20))
    ax.axline((0,0),(20,20),ls=(0,(4,4)),lw=1.25,color=subtle)
    ax.axhline(0,color=amber,alpha=.45,lw=1)
    for be,color,m in [('FTS',teal,'o'),('WILMA',amber,'D')]:
        d=hq[hq.backend21==be]
        ax.scatter(d.edge21-d.vopt,d.vcat21-d.vopt,s=36,edgecolor=bg,
                   linewidths=.6,color=color,marker=m,zorder=4,alpha=.9)
    ax.set_xlabel('Measured from the spectrum',labelpad=5)
    ax.set_ylabel('Listed in catalog',labelpad=6)
    ax.text(.025,.89,'FTS    25 galaxies',transform=ax.transAxes,color=teal,weight='bold',fontsize=11)
    ax.text(.025,.79,'WILMA    48 galaxies',transform=ax.transAxes,color=amber,weight='bold',fontsize=11)
    ax.annotate(f'GASS {ident}',xy=(row.edge21-row.vopt,0),xytext=(81,12),
                ha='center',fontsize=10,color=amber,
                arrowprops=dict(arrowstyle='-',color=amber,lw=.9,shrinkB=7))
    ax.text(75,39,'Equal values',color=subtle,ha='center',fontsize=10)
    ax.plot([40,52],[39,39],ls=(0,(4,4)),color=subtle,lw=1)
    fig.text(0.055,0.426,f'GASS {ident}    /    highest CO(2–1) signal-to-noise',fontsize=14.7,weight='bold')
    mid=row.edge21-row.vopt
    fig.text(0.055,0.386,f'The CO(2–1) midpoint lies {mid:.1f} km/s above the listed value.',fontsize=11.5,color=subtle)
    spec=fig.add_axes([left,0.115,0.82,0.238])
    spec.grid(axis='y',color=grid,alpha=.64,lw=.7)
    spec.axhline(0,color=grid,lw=.9)
    spec.axvline(0,ls=(0,(3,3)),color=amber,lw=1.65)
    spec.axvline(mid,ls=(0,(3,3)),color=teal,lw=1.45)
    for line,color,label,lw in [('10',subtle,'CO(1–0)',1.65),('21',teal,'CO(2–1)',2.1)]:
        v,y=profiles[ident,line][:2]
        x=v-row.vopt
        y=y/np.nanmax(y[np.abs(x)<500])
        spec.step(x,y,where='mid',lw=lw,color=color,label=label)
        if line=='21':
            spec.fill_between(x,0,y,step='mid',color=teal,alpha=.1)
    spec.set_xlim(-390,390)
    spec.set_ylim(-.07,1.34)
    spec.set_yticks([0,.5,1])
    spec.set_xlabel('Velocity relative to SDSS (km/s)',labelpad=5)
    spec.set_ylabel('Normalized flux',labelpad=6)
    spec.text(-12,1.17,'Catalog  0',ha='right',color=amber,fontsize=10.7,weight='bold')
    spec.text(mid+10,1.17,f'Midpoint  +{mid:.1f}',ha='left',color=teal,fontsize=10.7,weight='bold')
    spec.legend(loc='upper left',frameon=False,labelcolor='linecolor',fontsize=10,handlelength=1.4)
    fig.text(.055,.027,'Matched high-quality line pairs. Each spectrum is scaled to its own peak.',fontsize=10,color=subtle)
    fig.savefig(results/'audit.png',dpi=125,pil_kwargs={'optimize':True})
    plt.close(fig)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--data',type=Path,default=Path('xcold_inputs'))
    p.add_argument('--out',type=Path,default=Path('xcold_results'))
    args=p.parse_args()
    plot(args.data,args.out)
