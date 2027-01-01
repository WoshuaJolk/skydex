#!/usr/bin/env python3
"""TIC 116158958: the period search of blind_search.py on a graphics card (minutes instead of hours). Same light, noise model, periods, random shifts and rules, all read from blind_search.py; only the adding up is done by the card.
usage: SIGNAL=b python3 blind_search_gpu.py [copies]   (also c and d; writes blind_gpu_b.json ...; needs numpy, scipy, cupy and an NVIDIA card).   With CHECK=5 in the environment it first compares 5 periods with the processor version."""
import os, sys, json, time, re, pickle
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[v] = '1'
if 'GBDIR' not in os.environ: os.environ['GBDIR'] = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/') + '/'; os.environ['GBCOP'] = sys.argv[1] if len(sys.argv) > 1 else '40'; os.environ['GBMODE'] = sys.argv[2] if len(sys.argv) > 2 else 'all'          # the helper processes start this file again with another command line
D = os.environ['GBDIR']; C = int(os.environ['GBCOP']); sys.argv = ['blind_search.py', str(C)]; os.chdir(D); sys.path.insert(0, D)
import numpy as np, blind_search as b
from multiprocessing import Pool
SRC = r'''
extern "C" __global__ void run(const float* Q, const int* e0, const int* f0, const int* sz, const int* n, const int* B, const int* c0, const int* r, int nP, int nV, int nx, int K, int L, int nB, int T, int C, float* S){
  long long id=(long long)blockIdx.x*blockDim.x+threadIdx.x; if(id>=(long long)nP*nV*nx) return; int x=(int)(id%nx); long long q=id/nx; int v=(int)(q%nV), p=(int)(q/nV); if(x>=n[p]){ S[id]=0; return; }
  float sn[4]={0,0,0,0}, sd[4]={0,0,0,0}; int ct[4]={0,0,0,0}; long long kind=(v>=C&&v<2*C)?1:0; const int* b=B+(long long)p*nB;
  for(int k=0;k<K;k++){ int kk=x+(v<2*C?r[((long long)p*C+(v%C))*K+k]:0); if(kk>=n[p]) kk-=n[p]; int end=f0[k]+sz[k];
    for(int c=c0[p*K+k]; b[c]<end; c++){ int i=b[c]+kk; if(i<f0[k]||i>=end||i>=b[c+1]) continue; const float* a=Q+(kind*T+e0[k]+i-f0[k])*2*L; for(int l=0;l<L;l++) if(a[2*l+1]>0){ sn[l]+=a[2*l]; sd[l]+=a[2*l+1]; ct[l]++; } } }
  float m=0, sg=v==2*C+1?-1.f:1.f; for(int l=0;l<L;l++) if(ct[l]>=3){ float s=sg*sn[l]/sqrtf(sd[l]); if(s>m) m=s; } S[id]=m; }
'''
def search(S, P, shift, say=True):
    """Largest strength at every period: copies of the full light, copies without the dips, real light, upside down."""
    import cupy as cp
    fn = cp.RawModule(code=SRC).get_function('run'); K = len(S); L = len(b.LENGTHS); I = b.I; sz = np.array([s['size'] for s in S], 'i4'); e0 = np.concatenate([[0], np.cumsum(sz)[:-1]]).astype('i4'); f0 = I[e0].astype('i4'); T = len(I); C = len(shift); nV = 2 * C + 2
    Q = np.zeros((2, T, L, 2), 'f4')
    for kind, X in enumerate((b.V, b.U)):
        for l, (N, W) in enumerate(X): Q[kind, :, l, 0], Q[kind, :, l, 1] = N, W
    Q, E, F, Z = (cp.asarray(v) for v in (Q, e0, f0, sz)); out = np.zeros((len(P), nV), 'f4'); a = 0; t0 = time.time()
    while a < len(P):
        nx = int(np.ceil(P[a] / b.DT * 1.02)) + 2; m = max(1, int(12e6 / (nV * nx))); p = P[a:a + m]; p = p[np.ceil(p / b.DT) <= nx]; pp = p / b.DT; nB = int((I.max() + 1) / pp[0]) + 4; bb = np.ceil(np.arange(nB)[None] * pp[:, None] - .5).astype('i4'); n = np.ceil(pp).astype('i4')
        c0 = np.maximum((bb[:, None, :] <= f0[None, :, None]).sum(2) - 1, 0).astype('i4'); r = (((shift[None] % p[:, None, None]) / b.DT).astype(np.int64) % n[:, None, None]).astype('i4'); R = cp.empty(len(p) * nV * nx, 'f4')
        fn(((R.size + 255) // 256,), (256,), (Q, E, F, Z, cp.asarray(n), cp.asarray(bb.ravel()), cp.asarray(c0.ravel()), cp.asarray(r.ravel()), *(np.int32(v) for v in (len(p), nV, nx, K, L, nB, T, C)), R)); out[a:a + len(p)] = cp.asnumpy(R.reshape(len(p), nV, nx).max(2)); k = a * 10 // len(P); a += len(p)
        if say and a * 10 // len(P) > k: print('%3.0f %% | %.0f s | real %.2f, copies up to %.2f, without the dips %.2f' % (100 * a / len(P), time.time() - t0, out[:, 2 * C].max(), out[:, :C].max(), out[:, C:2 * C].max()), flush=True)
    return out
if __name__ == '__main__':
    t = time.time()
    jobs = eval(re.search(r'pool\.map\(filtered, (\[.*\]), chunksize=1\)', open('blind_search.py', encoding='utf8').read())[1], dict(vars(b))); key = [(f, int(s), os.path.getmtime(f), os.path.getmtime('analyze.py')) for f, s in jobs]          # the same light files and sectors as the page's own program
    S = None
    if os.path.exists('blind_noise_%s.pkl' % os.environ.get('SIGNAL', 'b')): k0, S = pickle.load(open('blind_noise_%s.pkl' % os.environ.get('SIGNAL', 'b'), 'rb')); S = S if k0 == key else None
    if S is None:
        with Pool(int(os.environ.get('GBPOOL', '6'))) as pool: S = pool.map(b.filtered, jobs, chunksize=1)
        pickle.dump((key, S), open('blind_noise_%s.pkl' % os.environ.get('SIGNAL', 'b'), 'wb'))
    if os.environ['GBMODE'] == 'noise': print('noise step %.0f s, %d sectors' % (time.time() - t, len(S))); sys.exit()
    b.ready(S); span = np.ptp(b.I) * b.DT; P = np.exp(np.arange(np.log(b.SHORT), np.log(b.LONG), b.DRIFT / span)); TICNO = int(open('blind_search.py', encoding='utf8').read().split('default_rng(')[1].split(')')[0]); shift = np.random.default_rng(TICNO).uniform(0, 1000, (C, len(S))); print('noise step %.0f s | %d sectors | %d periods | lengths %s' % (time.time() - t, len(S), len(P), b.LENGTHS), flush=True)
    if os.environ.get('CHECK'):
        k = np.linspace(0, len(P) - 1, int(os.environ['CHECK'])).astype(int); t = time.time(); x = b.part((P[k], shift)); t1 = time.time(); y = np.vstack([search(S, P[j:j + 1], shift, False) for j in k]); t2 = time.time(); print('check at %d periods (processor %.1f s): largest difference real %.1e, upside down %.1e | copies: largest strength %.4f / %.4f and %.4f / %.4f' % (len(k), t1 - t, np.abs(x[0][:, 0] - y[:, 2 * C]).max(), np.abs(x[1] - y[:, 2 * C + 1]).max(), x[2][0].max(), y[:, :C].max(), x[2][1].max(), y[:, C:2 * C].max()), '| all copies agree to %.1e' % max(np.abs(x[2][0] - y[:, :C].max(0)).max(), np.abs(x[2][1] - y[:, C:2 * C].max(0)).max()), flush=True); sys.exit() if os.environ.get('ONLYCHECK') else None
    t = time.time(); o = search(S, P, shift); copy, cut = np.sort(o[:, :C].max(0)), np.sort(o[:, C:2 * C].max(0)); real, down = o[:, 2 * C], o[:, 2 * C + 1]; best = []
    for k in np.argsort(-real):
        if all(abs(P[k] / x[1] - 1) > .003 for x in best): z = b.part((P[k:k + 1], np.zeros((0, len(S)))))[0][0]; best.append([round(float(z[0]), 2), round(float(P[k]), 4), round(float(z[1]) / 6, 1), round(float(z[3]))])
        if len(best) == 6: break
    s = best[0][0]; R = dict(periods_searched=len(P), range_days=[b.SHORT, b.LONG], strongest=[dict(zip(('sigma', 'period_d', 'length_h', 'depth_ppm'), x)) for x in best], upside_down_strongest=round(float(down.max()), 2), upside_down_period_d=round(float(P[down.argmax()]), 3), copies=C, copies_strongest=[round(float(v), 2) for v in copy], copies_as_strong_as_real=int((copy >= s).sum()), chance_extrapolated=b.chance(copy, s), copies_without_dips_strongest=[round(float(v), 2) for v in cut], copies_without_dips_as_strong_as_real=int((cut >= s).sum()), chance_extrapolated_without_dips=b.chance(cut, s), graphics_card_seconds=round(time.time() - t))
    json.dump(R, open('blind_gpu_%s.json' % os.environ.get('SIGNAL', 'b'), 'w'), indent=1); print({k: v for k, v in R.items() if 'copies_strongest' not in k and 'dips_strongest' not in k}); print('copies: median %.2f, largest %.2f | without the dips: median %.2f, largest %.2f' % (np.median(copy), copy[-1], np.median(cut), cut[-1]))
