"""Fast box search on the graphics card: one block per trial period, histogram in on-chip memory with integer atomics.
scan(t,y,e) -> best dip and best brightening statistic at every trial frequency (delta chi2), with phase and width."""
import numpy as np,cupy as cp
BASE=.03; DF=.035/(2*1460); FREQ=np.arange(1/40,1/.8,DF)
K=r"""
#define NBMAX 1340
extern "C" __global__ void fold(const float* t, const int* w, const int* q, int n, const float* freq, float sw, float sq, float* out) {
    __shared__ int A[NBMAX + 8], Y[NBMAX + 8]; __shared__ float bd[2][256]; __shared__ int bi[2][256];
    int id = threadIdx.x; float f = freq[blockIdx.x], P = 1.f / f; int nb = (int)(P / 0.03f); if (nb > NBMAX) nb = NBMAX;
    for (int j = id; j < nb + 8; j += 256) { A[j] = 0; Y[j] = 0; }
    __syncthreads();
    for (int i = id; i < n; i += 256) { float x = t[i] * f; x -= floorf(x); int j = (int)(x * nb); if (j >= nb) j = nb - 1; atomicAdd(&A[j], w[i]); atomicAdd(&Y[j], q[i]); }
    __syncthreads();
    for (int j = id; j < 7; j += 256) { A[nb + j] = A[j]; Y[nb + j] = Y[j]; }
    __syncthreads();
    float b0 = 0.f, b1 = 0.f; int i0 = 0, i1 = 0;
    for (int j = id; j < nb; j += 256) { int a = 0, y = 0;
        for (int m = 1; m <= 7; m++) { a += A[j + m - 1]; y += Y[j + m - 1]; if (m != 2 && m != 4 && m != 7) continue; if (a <= 0) continue;
            float W = a * sw, S = y * sq, d = S * S / fmaxf(W * (1.f - W), 1e-9f); if (W < 1.2e-4f) continue;
            if (S < 0.f) { if (d > b0) { b0 = d; i0 = j * 8 + m; } } else if (d > b1) { b1 = d; i1 = j * 8 + m; } } }
    bd[0][id] = b0; bd[1][id] = b1; bi[0][id] = i0; bi[1][id] = i1; __syncthreads();
    for (int s = 128; s > 0; s >>= 1) { if (id < s) for (int k = 0; k < 2; k++) if (bd[k][id + s] > bd[k][id]) { bd[k][id] = bd[k][id + s]; bi[k][id] = bi[k][id + s]; } __syncthreads(); }
    if (id == 0) for (int k = 0; k < 2; k++) { float* o = out + ((size_t)blockIdx.x * 2 + k) * 3; int m = bi[k][0] & 7, j = bi[k][0] >> 3; o[0] = bd[k][0]; o[1] = (j + 0.5f * m) / nb; o[2] = m * P / nb; }
}
"""
ker=cp.RawKernel(K,"fold"); FG=cp.asarray(FREQ,dtype=cp.float32); OUT=cp.zeros((len(FREQ),2,3),dtype=cp.float32)
def scan(t,y,e,parts=2,clip=25):
    w=e**-2.; W=w.sum(); w=w/W; y=np.clip(y,-clip*e,clip*e); r=w*(y-(w*y).sum()); sw=w.sum()/1.6e9; sq=np.abs(r).sum()/1.6e9
    wi=np.rint(w/sw).astype(np.int32); qi=np.rint(r/sq).astype(np.int32); a=[cp.asarray(t,dtype=cp.float32),cp.asarray(wi),cp.asarray(qi)]
    for p in np.array_split(np.arange(len(FREQ)),parts): ker((len(p),),(256,),(a[0],a[1],a[2],cp.int32(len(t)),FG[int(p[0]):int(p[-1])+1],cp.float32(sw),cp.float32(sq),OUT[int(p[0]):int(p[-1])+1]))
    o=cp.asnumpy(OUT).astype(float); o[...,0]*=W; return o
def best(o,k=0,lo=.8,hi=30):
    g=(1/FREQ>=lo)&(1/FREQ<=hi); j=np.where(g)[0][o[g,k,0].argmax()]; return o[j,k,0],1/FREQ[j],o[j,k,1],o[j,k,2]
