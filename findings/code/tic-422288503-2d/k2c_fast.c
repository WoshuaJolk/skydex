/* fast loops for the faint neighbour-star search (30 Dec 2026): dip grid and period folding; same formulas as gp_search.py of the other effort */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <immintrin.h>
#define EX __declspec(dllexport)
static double shp(double x, double D){ double s = 0; for (int k = 0; k < 7; k++){ double u = fabs(x + (-.5 + k / 6.) * .0204), v = (D / 2 - u) / (.1 * D) + .5; s += v < 0 ? 0 : v > 1 ? 1 : v; } return s / 7; }
/* for every trial mid-time T: num = -h.K^-1.y, den = h.K^-1.h  (K: inverse covariance n x n, z = K y) */
EX void dipgrid(const double* t, int n, const double* K, const double* z, const double* T, int m, double d, double need, double* num, double* den){
  int a = 0; double H = d * .56 + .011, h[64];
  for (int u = 0; u < m; u++){
    if (T[u] < t[0] || T[u] > t[n - 1]) continue;
    while (a < n && t[a] <= T[u] - H) a++;
    int c = 0; while (a + c < n && t[a + c] < T[u] + H && c < 64){ h[c] = shp(t[a + c] - T[u], d); c++; }
    if (c < need) continue;
    double s = 0, q = 0; for (int i = 0; i < c; i++){ const double* k = K + (size_t)(a + i) * n + a; double r = 0; s -= h[i] * z[a + i]; for (int j = 0; j < c; j++) r += k[j] * h[j]; q += h[i] * r; }
    num[u] = s; den[u] = q; } }
/* strongest dip train per period: phase bins of one grid step, at least nmin dips with data. Same sums in the same order as in k2c.c; empty steps left out beforehand, the three sums of a bin added in one go; pos may be NULL */
EX void fold(const float* num, const float* den, int n, double st, const double* per, int np, int nmin, float* out, float* pos){
  double pm = 0; for (int k = 0; k < np; k++) if (per[k] > pm) pm = per[k];
  int cap = (int)(pm / st) + 8, c = 0; float* Q = (float*)_mm_malloc(sizeof(float) * 4 * cap, 32); float* V = (float*)_mm_malloc(sizeof(float) * 4 * (n + 1), 32); int* I = (int*)_mm_malloc(sizeof(int) * (n + 8), 32); int* J = (int*)_mm_malloc(sizeof(int) * (n + 8), 32);
  for (int i = 0; i < n; i++) if (den[i] > 0){ V[4 * c] = num[i]; V[4 * c + 1] = den[i]; V[4 * c + 2] = 1; V[4 * c + 3] = 0; I[c++] = i; }
  for (int k = 0; k < np; k++){
    double r = per[k] / st; int m = (int)floor(r + .5); double f = m / r; memset(Q, 0, sizeof(float) * 4 * (m + 4)); int base = 0;
    for (int i = 0; i < c; i++) J[i] = (int)(I[i] * f + .5);
    for (int i = 0; i < c; i++){ int j = J[i] - base; while (j >= m){ j -= m; base += m; } float* q = Q + 4 * (size_t)j; _mm_store_ps(q, _mm_add_ps(_mm_load_ps(q), _mm_load_ps(V + 4 * (size_t)i))); }
    __m128 B = _mm_setzero_ps(), M = _mm_set1_ps((float)nmin), O = _mm_setzero_ps();
    for (int j = 0; j < m; j += 4){ __m128 x = _mm_load_ps(Q + 4 * j), y = _mm_load_ps(Q + 4 * j + 4), z = _mm_load_ps(Q + 4 * j + 8), w = _mm_load_ps(Q + 4 * j + 12); _MM_TRANSPOSE4_PS(x, y, z, w); B = _mm_max_ps(_mm_and_ps(_mm_div_ps(_mm_mul_ps(x, x), y), _mm_and_ps(_mm_cmpge_ps(z, M), _mm_cmpgt_ps(x, O))), B); }
    float u[4]; _mm_storeu_ps(u, B); float b = u[0]; for (int j = 1; j < 4; j++) if (u[j] > b) b = u[j];
    out[k] = sqrtf(b); if (pos){ int bj = 0; if (b > 0) for (int j = 0; j < m; j++){ float* q = Q + 4 * j; if (q[2] >= nmin && q[0] > 0 && q[0] * q[0] / q[1] == b){ bj = j; break; } } pos[k] = (float)(bj / f * st); } }
  _mm_free(Q); _mm_free(V); _mm_free(I); _mm_free(J); }
/* covariance, upper triangle in row order: table of the slow part by the number of exposures between two moments + pixel terms + roll + white noise */
EX void covar(const int* lag, const double* A, const double* B, const double* R, const double* tab, int n, double a, double b, double r, double w2, double* K){
  for (int i = 0; i < n; i++){ size_t o = (size_t)i * n; const int* l = lag + o; const double *x = A + o, *y = B + o, *z = R + o; double* k = K + o; for (int j = i; j < n; j++) k[j] = tab[l[j]] + a * x[j] + b * y[j] + r * z[j]; k[i] += w2; } }
/* lower triangle := upper triangle */
EX void mirror(double* K, int n){ for (int p = 0; p < n; p += 32) for (int q = p; q < n; q += 32) for (int i = p; i < p + 32 && i < n; i++) for (int j = q > i ? q : i + 1; j < q + 32 && j < n; j++) K[(size_t)j * n + i] = K[(size_t)i * n + j]; }
