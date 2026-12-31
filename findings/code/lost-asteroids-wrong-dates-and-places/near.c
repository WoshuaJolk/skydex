/* Which asteroids passed near given places at given times?  near DIR STEPS N H LINES MAXSEP MAXV
   Test particles in the field of the Sun, planets, Moon and Pluto (DE440), carried back with a Runge-Kutta method of order 8 in steps of H days; between two steps a two-body series. Without the pull of other asteroids
   and relativity this is good to about 1" (1985) or 2" (1930) for most asteroids, so search.py computes every match again with ephem.py.
   Reads planets.bin, rk.bin, sun.bin, start.bin, hmag.bin, shifts.bin and lines5.bin (one line per place, sorted by step: step, days from it, observer from the Sun, direction, observer at the five shifted times).
   Writes near5.bin: line, asteroid, offsets in the tangent plane (asteroid minus place, arcsec, east and north) at the five times, distances from the observer and the Sun (au). */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#define NB 11
#define L 512
#define W 23   /* node, dt, unit vector (3), east (3)... see near5.py */
static const double GM[NB] = {0.2959122082855911e-3, 4.91254957186794e-11, 7.24345233269844e-10, 8.887692390113509e-10, 1.093189565989898e-11, 9.54954869562239e-11,
                              2.82534584085505e-7, 8.45970607330847e-8, 1.29202482579265e-8, 1.52435910924974e-8, 2.17844105199052e-12};
static void *rd(const char *d, const char *n, size_t k, size_t sz) { char f[1024]; snprintf(f, sizeof f, "%s/%s", d, n); FILE *h = fopen(f, "rb"); void *p = malloc(k * sz); if (!h || fread(p, sz, k, h) != k) { fprintf(stderr, "cannot read %s\n", f); exit(1); } fclose(h); return p; }
int main(int c, char **v) {
  int S = atoi(v[2]); long n = atol(v[3]); double H = atof(v[4]); long nl = atol(v[5]); double maxsep = atof(v[6]), maxv = atof(v[7]); char f[1024];
  double *P = rd(v[1], "planets.bin", (size_t)S * 12 * NB * 3, 8), *X0 = rd(v[1], "start.bin", n * 6, 8), *A = rd(v[1], "rk.bin", 156, 8), *B = A + 144, *LN = rd(v[1], "lines5.bin", nl * W, 8), *HM = rd(v[1], "hmag.bin", n, 8), *SH = rd(v[1], "shifts.bin", 5, 8), *SUN = rd(v[1], "sun.bin", (size_t)(S + 1) * 6, 8);
  long *first = malloc((S + 2) * sizeof(long)); { long j = 0; for (int s = 0; s <= S; s++) { while (j < nl && LN[j*W] < s) j++; first[s] = j; } first[S+1] = nl; }
  snprintf(f, sizeof f, "%s/near5.bin", v[1]); FILE *o = fopen(f, "wb"); double cd = cos(maxsep / 206264.806), cd2 = cd * cd; long nb = (n + L - 1) / L, done = 0; double t0 = omp_get_wtime();
#pragma omp parallel for schedule(dynamic, 4)
  for (long q = 0; q < nb; q++) {
    static _Thread_local double x[6][L] __attribute__((aligned(64))), y[6][L] __attribute__((aligned(64))), k[12][6][L] __attribute__((aligned(64))), a[3][L] __attribute__((aligned(64)));
    long a0 = q * L, m = n - a0 < L ? n - a0 : L; for (int d = 0; d < 6; d++) for (int i = 0; i < L; i++) x[d][i] = X0[(a0 + (i < m ? i : 0)) * 6 + d];
    for (int s = 0; s <= S; s++) {
      if (first[s+1] > first[s]) {                                      /* the lines of this node */
        static _Thread_local double r[3][L] __attribute__((aligned(64))), w[3][L] __attribute__((aligned(64))), U[L] __attribute__((aligned(64))), p[L] __attribute__((aligned(64))), z[L] __attribute__((aligned(64))), t[L] __attribute__((aligned(64))); const double *su = SUN + (size_t)s * 6;
        for (int i = 0; i < L; i++) { for (int d = 0; d < 3; d++) { r[d][i] = x[d][i] - su[d]; w[d][i] = x[d+3][i] - su[d+3]; }
          double r2 = r[0][i]*r[0][i] + r[1][i]*r[1][i] + r[2][i]*r[2][i]; U[i] = GM[0] / (r2 * sqrt(r2)); p[i] = (r[0][i]*w[0][i] + r[1][i]*w[1][i] + r[2][i]*w[2][i]) / r2; z[i] = (w[0][i]*w[0][i] + w[1][i]*w[1][i] + w[2][i]*w[2][i]) / r2 - U[i]; }
        for (long j = first[s]; j < first[s+1]; j++) { const double *l = LN + j * W; double d = l[1], d2 = d * d, d3 = d2 * d, d4 = d3 * d; int any = 0;
          #pragma omp simd reduction(+:any)
          for (int i = 0; i < L; i++) { double F = 1 - U[i]*d2/2 + U[i]*p[i]*d3/2 + U[i]*(3*z[i] - 15*p[i]*p[i] + U[i])*d4/24, G = d - U[i]*d3/6 + U[i]*p[i]*d4/4;
            double g0 = r[0][i]*F + w[0][i]*G - l[2], g1 = r[1][i]*F + w[1][i]*G - l[3], g2 = r[2][i]*F + w[2][i]*G - l[4], b = g0*l[5] + g1*l[6] + g2*l[7], D2 = g0*g0 + g1*g1 + g2*g2; t[i] = b > 0 ? b*b/D2 : 0; any += t[i] > cd2; }
          if (any) for (int i = 0; i < m; i++) if (t[i] > cd2) {
            float out[14]; int *io = (int *)out; io[0] = j; io[1] = a0 + i; double se = sqrt(l[5]*l[5] + l[6]*l[6]), ex = -l[6]/se, ey = l[5]/se, nx = -l[7]*ey, ny = l[7]*ex, nz = l[5]*ey - l[6]*ex; int keepit = 1;
            for (int e5 = 0; e5 < 5; e5++) { const double *E = l + 8 + 3*e5; double dd = d + SH[e5], lt = 0, D = 0, h2 = 0, g0 = 0, g1 = 0, g2 = 0;
              for (int u = 0; u < 3; u++) { double e = dd - lt, e2 = e*e, e3 = e2*e, e4 = e3*e, F = 1 - U[i]*e2/2 + U[i]*p[i]*e3/2 + U[i]*(3*z[i] - 15*p[i]*p[i] + U[i])*e4/24, G = e - U[i]*e3/6 + U[i]*p[i]*e4/4, X = r[0][i]*F + w[0][i]*G, Y = r[1][i]*F + w[1][i]*G, Z = r[2][i]*F + w[2][i]*G; h2 = X*X + Y*Y + Z*Z; g0 = X - E[0]; g1 = Y - E[1]; g2 = Z - E[2]; D = sqrt(g0*g0 + g1*g1 + g2*g2); lt = D / 173.1446326742403; }
              double q0 = g0*l[5] + g1*l[6] + g2*l[7]; out[2 + 2*e5] = (g0*ex + g1*ey) / q0 * 206264.806; out[3 + 2*e5] = (g0*nx + g1*ny + g2*nz) / q0 * 206264.806;
              if (e5 == 2) { out[12] = D; out[13] = sqrt(h2); if (HM[a0 + i] + 5*log10(D*sqrt(h2)) > maxv) keepit = 0; } }
            if (keepit)
            #pragma omp critical
            fwrite(out, 4, 14, o); } } }
      if (s == S || first[S+1] == first[s+1]) break;
      for (int g = 0; g < 12; g++) { const double *pl = P + ((size_t)s * 12 + g) * NB * 3;
        for (int d = 0; d < 6; d++) { memcpy(y[d], x[d], sizeof y[d]); for (int l = 0; l < g; l++) { double e = H * A[g*12+l]; if (e) for (int i = 0; i < L; i++) y[d][i] += e * k[l][d][i]; } }
        memset(a, 0, sizeof a);
        for (int b = 0; b < NB; b++) { double p0 = pl[b*3], p1 = pl[b*3+1], p2 = pl[b*3+2], gm = GM[b]; for (int i = 0; i < L; i++) { double u = p0 - y[0][i], h = p1 - y[1][i], z = p2 - y[2][i], r2 = u*u + h*h + z*z, e = gm / (r2 * sqrt(r2)); a[0][i] += e*u; a[1][i] += e*h; a[2][i] += e*z; } }
        for (int d = 0; d < 3; d++) { memcpy(k[g][d], y[d+3], sizeof y[d]); memcpy(k[g][d+3], a[d], sizeof a[d]); } }
      for (int l = 0; l < 12; l++) { double e = H * B[l]; if (e) for (int d = 0; d < 6; d++) for (int i = 0; i < L; i++) x[d][i] += e * k[l][d][i]; } }
    #pragma omp critical
    { done++; if (done % 100 == 0) { fprintf(stderr, "%ld of %ld blocks, %.0f s\n", done, nb, omp_get_wtime() - t0); fflush(stderr); } } }
  fclose(o); return 0; }
