#!/usr/bin/env python3
"""Test delayed ingress vs changing dust optical depth in VHS J132435.56-425103.4.

Run from a Skydex checkout with the parent's data. Requires Python 3.10+,
numpy, scipy and pandas. Add --plot to make the diagnostic (matplotlib).
No network calls. See remeasure.py for the optional W1 image reconstruction.
"""
from pathlib import Path
from datetime import date, timedelta
import json
import sys
import numpy as np
import pandas as pd
from scipy.optimize import least_squares, brentq

HERE = Path(__file__).resolve().parent
PARENT = HERE.parents[3] / 'code' / HERE.parents[1].name
MJD0 = date(1858, 11, 17)
TREF = 51671.
MARCH1 = (date(2027, 3, 1) - MJD0).days
table = pd.read_csv(PARENT / 'cena_photometry.csv').query('flag == "ok"')
t, obs, err = table[['mjd', 'F', 'e']].to_numpy().T
band = table.band.to_numpy()
ir = np.isin(band, ['W1', 'W2'])
original = pd.read_csv(PARENT / 'cena_fits.csv').iloc[0]
period = original.P_d
q = json.loads((PARENT / 'cena_timing_fit.json').read_text())
cycle = np.floor((t-original.T0_mjd) / period + .35).astype(int)  # first is 0
fifth = cycle == 4
jan11 = (t > 55585) & (t < 55591)
allrows = np.ones(t.shape, bool)
names = ('T0_mjd', 'ln_w', 'ln_A0', 'ln_tau', 'kW', 'floor')


def iso(t0):
    return (MJD0 + timedelta(days=float(t0))).isoformat()


# Direct identity check on the published model and published epoch shifts.
# The clipping convention for the logistic matches the parent's verify.py.
def parent_flux(dx, params, infrared, mult=1.):
    _, lw, la, lt, kw, floor = (params[k] for k in names)
    w, tau = np.exp([lw, lt])
    A = mult * np.exp(la - np.maximum(dx, -3*w)/tau)
    A /= 1 + np.exp(-np.clip(dx/w, -50, 50))
    return np.where(infrared, 10**(-.4 * kw * A),
                    floor + (1-floor)*10**(-.4*A))


def check_identity():
    w, tau = np.exp([q['ln_w'], q['ln_tau']])
    delay = q['shift_ecl5_d']
    boost = np.exp(delay/tau)
    x_full = (t - original.T0_mjd + .35*period) % period - .35*period
    rigid = parent_flux(x_full, original, ir)
    shifts = np.select([cycle == 0, cycle == 2, fifth],
                       [q['shift_ecl1_d'], q['shift_ecl3_d'], delay], 0.)
    dx = (t - q['T0_mjd'] - shifts + .35*period) % period - .35*period
    shifted = parent_flux(dx, q, ir)
    x5 = t[fifth] - q['T0_mjd'] - 4*period
    def alternative(d):
        return parent_flux((x5-d+.35*period) % period - .35*period, q, ir[fifth], np.exp((delay-d)/tau))
    def crossing(a):
        return brentq(lambda v: parent_flux(v, q, False, a)-.5, -60, 0)
    opaque = shifted.copy()
    opaque[fifth] = alternative(0.)
    chi = [np.sum(((m-obs)/err)**2) for m in [rigid, shifted, opaque]]
    print('Parent: rows, E5 rows, max pre/first post epoch relative to unshifted T0')
    print(len(t), fifth.sum(), x5[x5 < 0].max(), x5[x5 > 0].min())
    print('Parent chi2 rigid / shifted / opacity', *chi)
    print('w, tau, shift, amplitude factor', w, tau, delay, boost)
    print('E5 half-light change at fixed clock', crossing(boost)-crossing(1.))
    print('Max absolute difference, all 310', max(abs(opaque-shifted)))
    assert len(t) == 310 and abs(chi[0]-463.2) < .1
    assert max(abs(opaque-shifted)) < 1e-6
    # Vary clock shift while compensating A0. A constructive example, not a CI.
    grid = np.arange(-45, 71, 1.)
    differences = [np.max(np.abs(alternative(d) - shifted[fifth])) for d in grid]
    print('Max flux difference over shifts from -45 to +70 d, 1 d step', max(differences))
    return x5, shifted[fifth], opaque[fifth]


# Independent smooth model. The optical-depth profile is the harmonic
# combination of rising and falling exponentials, parameterized close to
# half-light. The front and tail can have different slopes. The rising and
# declining edges need not translate together.
#
# p = [first crossing minus TREF, period, width, rise, decay, optical floor,
#      W1 factor, W2 factor, G log-depth*time, r+g log-depth*time, E5 delay]
# G and g+r options accommodate different effective extinctions on the tail.
def curve(dx, p, colour=0., infrared=False, ratio=1., boost=1.):
    width, rise, decay, f = p[2:6]
    d50 = -np.log((.5-f)/(1-f))
    denom = np.logaddexp(-dx/rise, (dx-width)/decay)
    depth = d50 * ratio * boost * np.exp(colour/decay - denom)
    floor = np.where(infrared, 0., f)
    return floor + (1-floor)*np.exp(-depth)


def model(p, opacity=False):
    extra = fifth * p[10]
    dx = t - (TREF + p[0]) - cycle * p[1] - (0 if opacity else extra)
    col = p[8]*(band == 'G') + p[9]*np.isin(band, ['r','g'])
    ratio = np.where(band == 'W1', p[6], np.where(band == 'W2', p[7], 1.))
    return curve(dx, p, col, ir, ratio, np.exp(extra/p[4]) if opacity else 1.)


def fit(mask=allrows, delay=True, colours=False, loss='linear', forced=None, extras=None):
    seed = np.array([0., 1956.8, 350., 3., 65., .036, .15, .15, 0., 0., 0.])
    lo = [-12, 1910, 150, .2, 15, .001, .01, .01, -75, -75, -125]
    hi = [ 12, 2015, 550, 15,175, .120, .75, .75,  75,  75,  125]
    active = list(range(6))
    if np.any(mask & ir):
        active.append(6)
    if colours:
        if np.any(mask & (band=='W2')):
            active.append(7)
        if np.any(mask & (band=='G')):
            active.append(8)
        if np.any(mask & np.isin(band,['g','r'])):
            active.append(9)
    if delay:
        active.append(10)
    if forced is not None:
        active.remove(1)
        seed[1] = forced
    def full(z):
        p = seed.copy()
        p[active] = z
        if 7 not in active:
            p[7] = p[6]
        return p
    def resid(z):
        p = full(z)
        dy = ((model(p) - obs)/err)[mask]
        return dy if extras is None else np.r_[dy,extras(p)]
    solutions = []
    for start in ([1956.8, 1937., 1949., 1969., 1981., 2000.] if forced is None else [forced]):
        p = seed.copy()
        p[1] = start
        p[2] = 358. - 3.4*(start-1957)
        opt = least_squares(resid, p[active], loss=loss,
                            bounds=(np.take(lo,active),np.take(hi,active)),max_nfev=400)
        if opt.success:
            solutions.append((2*opt.cost, full(opt.x)))
    return min(solutions, key=lambda v:v[0])


def forecast(p, times):
    # Assume E5's modification repeats at E6, with the same clock anchor.
    x = times - (TREF + p[0] + 5*p[1])
    return curve(x-p[10], p), curve(x, p, boost=np.exp(p[10]/p[4]))


def dates(p):
    t0 = TREF + p[0] + 5*p[1]
    return [brentq(lambda u: forecast(p,u)[j]-.5,t0-125,t0+145) for j in range(2)]


def tests():
    rows = [
        ('rigid', dict(delay=False)), ('rigid without Jan 2011',dict(delay=False,mask=~jan11)),
        ('rigid optical',dict(delay=False,mask=~ir)),
        ('E5 shift',{}),('separate colours',dict(colours=True)),
        ('no W2',dict(mask=band!='W2')),('no Gaia',dict(mask=band!='G')),
        ('no g,r',dict(mask=~np.isin(band,['g','r']))),
        ('no 2017 Jul i',dict(mask=abs(t-57952)>1)),
        ('colours, no W2',dict(colours=True,mask=band!='W2')),
        ('colours, no 2017 Jul i',dict(colours=True,mask=abs(t-57952)>1)),
        ('robust soft-L1',dict(loss='soft_l1')),
        ('robust Cauchy', dict(loss='cauchy'))]
    print('\nModel; cost (chi2 only for linear loss); P; E5 tail; A ratio; dates if repeated; F on Mar 1')
    cases={}
    for label,options in rows:
        cost, p = fit(**options)
        cases[label]=p
        print(f"{label:24s} {cost:7.2f} {p[1]:8.3f} {p[10]:6.2f} {np.exp(p[10]/p[4]):5.3f}",
              *(iso(z) for z in dates(p)), *(f'{v:.3f}' for v in forecast(p,MARCH1)))
    p=cases['E5 shift']
    print('Max change across fitted points after replacing E5 delay with opacity',
          np.max(np.abs(model(p)-model(p,True))))
    # Train only through event four. Exclude post-E5 baselines as well.
    train = cycle < 4
    _, h = fit(train, delay=False)
    def score(d,op=False):
        tmp=h.copy()
        tmp[10]=d
        return np.sum(((model(tmp,op)-obs)[fifth]/err[fifth])**2)
    grid=np.arange(-75.,106.,.05)
    for op in [False,True]:
        costs=np.array([score(d,op) for d in grid])
        print('E1-4 held-out E5 chi2, n, and post-hoc tail-only best d and chi2. opacity =',
              op, score(0,op),fifth.sum(),grid[costs.argmin()],costs.min())
    print('Held-out E5 training model',h)
    j = np.argmin(np.abs(t-59749))
    print('MJD 59749.15 observed vs withheld prediction',obs[j],model(h)[j])
    print('Four highest-loss E5 data:',sorted(zip((((model(h)-obs)/err)**2)[fifth],t[fifth]),reverse=True)[:4])
    return cases


def additional(cases):
    from photometry import decam, wise
    measured = decam()
    frames, ref = wise()
    # Stress test only. Replace BOTH Jan 2011 bands with the two new W1
    # group means; do not double-count raw frames and the published means.
    # Add a noise term corresponding to the eight-baseline-visit scatter.
    # Try a zero offset and the Jan 2022 residual as an additive offset.
    a = frames[frames.visit==556]
    w = a.groupby(a.mjd<55588).agg(mjd=('mjd','mean'), flux=('flux','mean'), se=('flux','sem'))
    offset = frames.loc[frames.visit==596,'flux'].median()
    sd = frames.groupby('visit').flux.median().loc[[552,567,570,574,585,588,592,603]].std()
    d = measured.groupby(measured.mjd.astype(int)).agg(mjd=('mjd','mean'), flux=('ratio','median'))
    for zero in [0.,offset]:
        def extra(p):
            front = curve(w.mjd.to_numpy()-TREF-p[0]-2*p[1],p,infrared=True,ratio=p[6])
            # Keep a 1% full-light error per DECam night, larger than
            # the 0.7-point difference between aperture medians.
            tail = curve(d.mjd.to_numpy()-TREF-p[0]-3*p[1],p)
            return np.r_[((ref.flux-zero)*front+zero-w.flux.to_numpy())/
                         np.hypot(w.se.to_numpy(),sd), (tail-d.flux.to_numpy())/.01]
        for adjust in [False,True]:
            _,p = fit(~jan11,colours=adjust,extras=extra)
            print('Replacing Jan11 with W1 split plus DECam E4 (sensitivity only)',
                  'W1 offset',round(zero,2),'colours',adjust,
                  'P, delay',p[1],p[10],*(iso(day) for day in dates(p)))
            cases[f'W1 replacement {zero:.1f} {adjust}'] = p
    return measured, frames, ref


if __name__ == '__main__':
    check_identity()
    cases=tests()
    measured, frames, ref = additional(cases)
    if '--plot' in sys.argv:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from matplotlib.ticker import PercentFormatter

        colors = dict(ink='#132B42',steel='#486079',delay='#A6430B',dust='#007579',grid='#D9E3EA')
        ink, steel, late, thick, grid = colors.values()
        plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.right':False,
            'axes.spines.top':False, 'axes.spines.left':False,'axes.edgecolor':grid,
            'axes.titlecolor':ink,'axes.labelcolor':steel,'text.color':ink,
            'xtick.color':steel,'ytick.color':steel,'xtick.labelsize':9,'ytick.labelsize':9,
            'font.size':10,'axes.titleweight':'bold','axes.titlesize':12})
        fig,(ax,bx) = plt.subplots(1,2,figsize=(12,5.4),gridspec_kw={'width_ratios':[1,1.12]})
        fig.subplots_adjust(left=.072, right=.98,bottom=.23,top=.71,wspace=.20)
        fig.text(.04,.92,'VHS J132435.56−425103.4     /     SYSTEM A',fontsize=9,weight='bold',color=steel)
        fig.text(.04,.84,'The same recovery can hide two different starts',fontsize=21,weight='bold')
        fig.text(.04,.775,'A gap hid the start of eclipse 5. If the change repeats, the models predict different dates in early 2027.',fontsize=11,color=steel)
        def mj(s):
            return (date.fromisoformat(s)-MJD0).days
        def style(a,x,labels):
            a.set_xticks([mj(j) for j in x],labels)
            a.set_ylim(-.045,1.14)
            a.set_yticks([0,.25,.5,.75,1.])
            a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
            a.grid(axis='y',color=grid,lw=.75)
            a.tick_params(length=0,pad=6)
            a.set_axisbelow(True)
        p=cases['E5 shift']
        a,b=t[(t>59400)&(t<59402)].max(), t[(t>59606)&(t<59608)].min()
        ax.set_xlim(59370,60085)
        ax.axvspan(a,b,color='#EDF1F6')
        xt=np.linspace(59370,60085,1800)
        xx=xt-TREF-p[0]-4*p[1]
        ax.plot(xt,curve(xx-p[10],p),color=late,lw=3)
        ax.plot(xt,curve(xx,p,boost=np.exp(p[10]/p[4])),color=thick,ls='--',lw=2.2)
        choose=(band=='i')&fifth&(t<=60085)
        ax.scatter(t[choose],obs[choose],s=24,color=ink,edgecolors='white',linewidth=.6,zorder=4)
        style(ax,['2021-07-01','2022-01-01','2022-07-01','2023-01-01'],['Jul 2021','Jan 2022','Jul 2022','Jan 2023'])
        ax.set_ylabel('Relative optical flux')
        ax.text(59510,1.085,'206-day gap',ha='center',fontsize=9,color=steel,weight='bold')
        ax.text(59685,.71,'VST i-band data',fontsize=10,weight='bold')
        ax.annotate('',xy=(59708,.08),xytext=(59746,.67),arrowprops=dict(arrowstyle='->',color=ink,lw=1))
        ax.text(59905,.15,'Shared\nrecovery',fontsize=10,color=steel)
        bx.set_xlim(mj('2027-02-01'),mj('2027-03-31'))
        xt=np.linspace(*bx.get_xlim(),550)
        # Sensitivity between filtered fits. Deliberately not a confidence band.
        vals=np.stack([forecast(par,xt) for k,par in cases.items() if not k.startswith('rigid')])
        for j,col in enumerate([late,thick]):
            bx.fill_between(xt,vals[:,j,:].min(axis=0),vals[:,j,:].max(axis=0),color=col,alpha=.13,lw=0)
        delayed,opaque=forecast(p,xt)
        bx.plot(xt,delayed,color=late,lw=3)
        bx.plot(xt,opaque,color=thick,ls='--',lw=2.5)
        bx.axvline(MARCH1,color=ink,lw=1,ls=':')
        bx.text(MARCH1-1.2,.64,'1 Mar',color=ink,ha='right',weight='bold')
        for j,col in enumerate([late,thick]):
            val=forecast(p,MARCH1)[j]
            bx.scatter([MARCH1],[val],s=55,color=col,edgecolors='white',lw=1.2,zorder=6)
        bx.text(MARCH1+1,.89,'99.5%',color=late,weight='bold')
        bx.text(MARCH1+1,.095,'3.6%',color=thick,weight='bold')
        bx.text(mj('2027-02-02'),.23,'Denser dust\n17 Feb',color=thick,fontsize=10,weight='bold')
        bx.text(mj('2027-03-25'),.79,'Late start\n15 Mar',ha='center',color=late,fontsize=10,weight='bold')
        style(bx,['2027-02-01','2027-02-15','2027-03-01','2027-03-15','2027-03-29'],['1 Feb','15 Feb','1 Mar','15 Mar','29 Mar'])
        fig.text(.073,.105,'Dashed teal = higher optical depth.  Solid rust = shifted eclipse.  Shading spans sensitivity checks for each scenario.',fontsize=10,color=steel)
        fig.text(.073,.052,'Dates mark half of normal light. Curves are conditional examples. Data from B. Jordan (Skydex), refit by @uson1x.',fontsize=9,color=steel)
        fig.savefig('cena-scenarios.png',dpi=128)
