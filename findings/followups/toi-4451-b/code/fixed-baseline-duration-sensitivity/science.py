"""Read public light curves and execute reproducible numerical experiments."""
import hashlib
import json
import re
import struct
import urllib.request
import time
from pathlib import Path
import numpy as np
import quickjs

SKY = "https://skydex.org/"
SOURCE = "https://raw.githubusercontent.com/macrogrants/skydex/main/findings/"
MAST = "https://archive.stsci.edu/missions/"


def fetch(url, manifest):
    if url.startswith(MAST):
        time.sleep(3.5)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=25) as response:
                data = response.read(4_000_001)
            break
        except (urllib.error.URLError, TimeoutError, ConnectionResetError) as error:
            if attempt == 2 or getattr(error, "code", 503) not in (408,429,500,502,503,504):
                raise
            if getattr(error,"code",0) in (429,503):
                delay=error.headers.get("Retry-After","")
                if delay and not delay.isdigit():
                    raise
                wait=max(int(delay or 0),60*2**attempt)
                if wait>240:
                    raise
                time.sleep(wait)
            else:
                time.sleep(2**attempt)
    if len(data) > 4_000_000:
        raise ValueError("Oversized input")
    manifest[url] = hashlib.sha256(data).hexdigest()
    return data


def header(data, start):
    values = {}
    for i in range(start, min(start+86400,len(data)),80):
        key = data[i:i+8].decode().strip()
        if key == "END":
            return values, (i//2880+1)*2880
        values[key] = data[i+10:i+30].decode().strip(" '")
    raise ValueError("Incomplete FITS header")


def lightcurve(data, target):
    h, offset = header(data,0)
    b, offset = header(data,offset)
    tess = 'TICID' in h
    assert int(h['TICID' if tess else 'KEPLERID']) == target
    assert [b[f'TFORM{i}'] for i in range(1,11)] == list('DEJEEEEEEJ')
    assert [b[f'TTYPE{i}'] for i in (1,4,8,10)] == [
        'TIME','SAP_FLUX','PDCSAP_FLUX','QUALITY' if tess else 'SAP_QUALITY']
    ref = int(b['BJDREFI']) + float(b.get('BJDREFF',0)) - 2454833
    segment = int(h['SECTOR' if tess else 'QUARTER'])
    if int(b["NAXIS1"])<44 or offset+int(b["NAXIS1"])*int(b["NAXIS2"])>len(data):
        raise ValueError("Truncated FITS table")
    rows = []
    for i in range(int(b['NAXIS2'])):
        t,sap,pdc,flag = struct.unpack_from('>d8xf12xf4xi',data,offset+i*int(b['NAXIS1']))
        if flag == 0 and np.isfinite(t+sap+pdc) and min(sap,pdc)>0:
            rows.append([t+ref,sap,pdc,segment])
    a = np.array(rows)
    a[:,1:3] /= np.median(a[:,1:3],axis=0)
    return a.tolist()


def archive(manifest, mission, target, sectors, limit=18):
    rows = []
    if mission == 'KIC':
        base = f'{MAST}kepler/lightcurves/{str(target).zfill(9)[:4]}/{target:09}/'
        names = re.findall(fr'kplr{target:09}-[0-9]+_llc\.fits',fetch(base,manifest).decode())
        for name in sorted(set(names))[:limit]:
            rows.extend(lightcurve(fetch(base+name,manifest),target))
    elif mission == 'TIC':
        tic = f'{target:016}'
        path = '/'.join(tic[i:i+4] for i in range(0,16,4))
        for sector in sectors:
            base = f'{MAST}tess/tid/s{sector:04}/{path}/'
            try:
                listing = fetch(base,manifest).decode()
            except urllib.error.HTTPError as exc:
                if exc.code == 404:
                    continue
                raise
            names = re.findall(fr'tess\d+-s{sector:04}-{tic}-\d+-s_lc\.fits',listing)
            if names:
                rows.extend(lightcurve(fetch(base+sorted(names)[-1],manifest),target))
    if not rows:
        raise ValueError('No usable archive rows')
    return sorted(rows,key=lambda r:r[0])


def observations(manifest, selection):
    mission = selection['mission']
    target = archive(manifest, mission, int(selection['target']), selection['sectors'])
    control = archive(manifest,mission,11446443,[],2) if mission=='KIC' else archive(manifest,mission,100100827,[2])
    return {'X':target,'C':control}


def positive_control(rows, mission):
    period = 2.470613 if mission == "KIC" else 0.94145
    t, _, flux, _ = np.array(rows).T
    bins = np.floor((t/period % 1)*50).astype(int)
    profile = np.array([np.median(flux[bins==i]) for i in range(50) if sum(bins==i)>=5])
    if len(profile)<40:
        raise ValueError("Sparse positive control")
    med = np.median(profile)
    depth = float(med-min(profile))
    scatter = float(1.4826*np.median(abs(profile-med)))
    if depth < max(.003,4*scatter):
        raise ValueError("Positive-control depth check failed")
    return dict(period_days=period, pdcsap_depth=depth, robust_scatter=scatter, populated=len(profile))


def event_check(data, spec):
    """Fixed-ephemeris depth and local timing sensitivity with paired injections."""
    p,t0,d,ppm = [float(spec[k]) for k in ('period','epoch','duration','ppm')]
    if not (.1 <= p <= 3000 and abs(t0)<1e6 and .002<=d<=.09*p and 1<=ppm<=500000):
        raise ValueError('Use a valid period, BKJD epoch, duration <=9% of period and injection ppm')
    a=np.asarray(data['X'],dtype=float)
    t=a[:,0]
    cadence=float(np.median(np.diff(t)))
    if d<2*cadence or np.ptp(t)/p>4000:
        raise ValueError('Insufficient cadence or too many events')
    cycles=np.rint((t-t0)/p).astype(int)
    phase=t-t0-cycles*p
    # Differences of ramps integrate a symmetric trapezoid over one exposure.
    def profile(x):
        def primitive(z):
            return sum(sign*np.maximum(z-edge*d,0)**2 for edge,sign in
                       ((-.5,1),(-.3,-1),(.3,-1),(.5,1)))/(.4*d)
        return (primitive(x+cadence/2)-primitive(x-cadence/2))/cadence

    def measure(offset, timing=False):
        x=phase-offset*p
        good=np.abs(x)<=1.5*d
        x=x[good]
        y=a[good,1:3]
        group=cycles[good]
        depths=[]
        shifts=[]
        for idx in np.split(np.arange(len(x)),np.flatnonzero(np.diff(group))+1):
            u=x[idx]
            if min(sum(u<-.75*d),sum(u>.75*d),sum(abs(u)<.4*d))<2:
                continue
            baseline=np.column_stack((np.ones(len(u)),u/d))
            q=np.linalg.qr(baseline,mode='reduced')[0]
            flux=y[idx]
            if timing:
                flux=np.column_stack((flux,flux[:,1]-ppm*1e-6*profile(u-.1*d)))
            residual=flux-q@(q.T@flux)
            grid=np.linspace(-.3,.3,31)*d if timing else np.zeros(1)
            h=profile(u[:,None]-grid)
            h-=q@(q.T@h)
            norms=np.sum(h*h,axis=0)
            if norms[len(grid)//2]<.05:
                continue
            amplitudes=-(h.T@residual)/np.maximum(norms[:,None],.05)
            depths.append(amplitudes[len(grid)//2]*1e6)
            if timing:
                scores=np.where(norms[:,None]>=.05,np.maximum(amplitudes,0)**2*norms[:,None],0)
                peak=np.argmax(scores,axis=0)
                shifts.append(np.where(scores.max(axis=0)>0,grid[peak]/d,np.nan))
        return np.asarray(depths),np.asarray(shifts)

    depth,shift=measure(0,True)
    if len(depth)<4:
        raise ValueError('Fewer than four events with two-sided coverage')
    # Keep shifted windows in the same cycle, outside the real event.
    offsets=np.r_[np.linspace(-.35,-2.3*d/p,20),np.linspace(2.3*d/p,.35,20)]
    controls=[]
    for offset in offsets:
        values=measure(offset)[0]
        if len(values)>=max(4,.75*len(depth)):
            controls.append((len(values),*values.mean(axis=0)))
    if len(controls)<8:
        raise ValueError('Too few shifted controls')
    null=np.array(controls)
    probe,loc=measure(.27,True)
    if len(probe)<4:
        raise ValueError('Sparse injection windows')
    rng=np.random.default_rng(190)
    means=depth.mean(axis=0)
    out=dict(eligible=len(depth),cadence_days=cadence,shift_trials=len(null),
             shifted_event_count_range=[int(null[:,0].min()),int(null[:,0].max())],
             injected_events=len(probe),injected_offset_duration=.1,
             injected_depth_ppm=ppm)
    def available_median(v):
        valid=v[np.isfinite(v)]
        return float(np.median(valid)) if len(valid) else None

    for i,name in enumerate(('SAP','PDCSAP')):
        values=depth[:,i]
        boot=rng.choice(values,(2000,len(values))).mean(axis=1)
        out[name]=dict(mean_ppm=float(means[i]),positive=int(sum(values>0)),
                       event_bootstrap95_ppm=np.percentile(boot,[2.5,97.5]).tolist(),
                       half_means_ppm=[float(part.mean()) for part in np.array_split(values,2)],
                       shifted_means_ge=int(sum(null[:,i+1]>=means[i])),
                       shifted_median_ppm=float(np.median(null[:,i+1])),
                       timing_unavailable=int(sum(~np.isfinite(shift[:,i]))),
                       timing_grid_edge_count=int(sum(abs(shift[:,i])>=.299)),
                       median_offset_duration=available_median(shift[:,i]))
    out['PDCSAP'].update(injected_window_mean_ppm=float(probe[:,2].mean()),
        uninjected_window_mean_ppm=float(probe[:,1].mean()),
        injected_positive=int(sum(probe[:,2]>0)),injection_increment_ppm=float(np.mean(probe[:,2]-probe[:,1])),
        injected_median_absolute_offset_error_duration=available_median(abs(loc[:,2]-.1)),
        injected_timing_unavailable=int(sum(~np.isfinite(loc[:,2]))),
        injected_grid_edge_count=int(sum(abs(loc[:,2])>=.299)))
    return out


def held_out_control(rows, mission):
    p,d,ppm=(2.470613,.075,14000) if mission=='KIC' else (.94145,.08,9000)
    t,_,y,_=np.asarray(rows,dtype=float).T
    split=int(.4*len(rows))
    phase=((t[:split]-t[0])/p)%1
    grid=np.arange(200)/200
    scores=[]
    for center in grid:
        mask=np.abs((phase-center+.5)%1-.5)<.4*d/p
        scores.append(np.mean(y[:split][mask]) if mask.sum()>=5 else np.inf)
    if not np.isfinite(min(scores)):
        raise ValueError('Control training sample too small')
    epoch=t[0]+grid[np.argmin(scores)]*p
    # A full-period guard separates phase selection and measurement.
    test=np.searchsorted(t,t[split]+p)
    if len(t)-test<100:
        raise ValueError('Control test sample too small')
    settings=dict(period=p,epoch=float(epoch),duration=d,ppm=ppm)
    result=event_check({'X':rows[test:]},settings)
    return dict(settings=settings,training_rows=split,held_out_rows=int(len(t)-test),result=result)


def compute(data, code, usage=None):
    if code in ('CONTROL TIC','CONTROL KIC'):
        return held_out_control(data['C'],code.split()[1])
    if code.startswith("EVENT "):
        result=event_check(data,json.loads(code[6:]))
        if usage is not None:
            usage['target_rows_read']=len(data['X'])
        return result
    js = quickjs.Context()
    js.set_memory_limit(192*1024*1024)
    js.set_time_limit(30)
    js.eval('const {X,C}='+json.dumps(data,allow_nan=False)+';')
    if 'X' in data:
        js.eval('''const readRows = new Set(), series = new Proxy(X, {
          get(a,p) { if (typeof p === 'string' && /^\\d+$/.test(p) && +p < a.length) readRows.add(p); return a[p]; }
        });''')
    js.eval('let seed=190; Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);')
    target = 'series' if 'X' in data else 'X'
    out = js.eval('JSON.stringify(((X)=>{\n'+code+'\n})('+target+'))')
    if usage is not None and 'X' in data:
        usage['target_rows_read'] = js.eval('readRows.size')
    if not out or out == 'null' or len(out)>8000:
        raise ValueError("Return a non-null JSON result up to 8000 characters")
    return json.loads(out)


def matches(a,b):
    if isinstance(a,dict) and isinstance(b,dict):
        return a.keys()==b.keys() and all(matches(a[k],b[k]) for k in a)
    if isinstance(a,list) and isinstance(b,list):
        return len(a)==len(b) and all(matches(x,y) for x,y in zip(a,b))
    if isinstance(a,(float,int)) and isinstance(b,(float,int)):
        return bool(np.isclose(a,b,rtol=1e-10,atol=1e-10))
    return a==b


def inputs(manifest):
    return {k:v for k,v in manifest.items() if k.endswith(('.fits','.csv'))}


if __name__ == '__main__':
    import sys
    record = json.loads(Path(sys.argv[1]).read_text())
    hashes = {}
    data = observations(hashes,record.get('selection'))
    if record.get('selection') and not matches(positive_control(data['C'],record['selection']['mission']),record['control']):
        raise ValueError("Control changed")
    if inputs(hashes) != inputs(record['manifest']):
        raise ValueError('Input set or content changed')
    if not any('result' in step for step in record['experiments']):
        raise ValueError('No results to reproduce')
    for step in record['experiments']:
        if 'result' in step:
            actual = compute(data,step['code'])
            print(step['question'], actual)
            if not matches(actual,step['result']):
                raise ValueError('Replay mismatch')
