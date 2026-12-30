/* test particles: Sun, planets, Moon, Pluto (DE440), 16 asteroids, relativity of the Sun. Writes the state only at the nodes that are asked for.
   integrate DIR STEPS N KEEP STEP NBIG NWANT; reads planets.bin start.bin rk.bin want.bin (pairs node, particle), writes out.bin */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#define NB 11
static const double GM[NB] = {0.2959122082855911e-3, 4.91254957186794e-11, 7.24345233269844e-10, 8.887692390113509e-10, 1.093189565989898e-11, 9.54954869562239e-11,
                              2.82534584085505e-7, 8.45970607330847e-8, 1.29202482579265e-8, 1.52435910924974e-8, 2.17844105199052e-12};
static const double GA[16] = {1.3964518123081070e-13,3.0471146330043200e-14,4.2823439677995011e-15,3.8548000225257904e-14,2.5416014973471498e-15,1.2542530761640810e-14,4.5107799051436795e-15,3.5445002842488978e-15,
                              2.4067012218937576e-15,5.9824315264869841e-15,2.0917175955133682e-15,4.8345606546105521e-15,2.6529436610356353e-15,3.2191392075878588e-15,8.6836253492286545e-15,6.3110343420878887e-15}, C2 = 173.1446326742403 * 173.1446326742403;
static void *rd(const char *d, const char *n, size_t k, size_t sz) {
  char f[1024]; snprintf(f, sizeof f, "%s/%s", d, n); FILE *h = fopen(f, "rb"); void *p = malloc(k * sz);
  if (!h || fread(p, sz, k, h) != k) { fprintf(stderr, "cannot read %s\n", f); exit(1); } fclose(h); return p; }
int main(int c, char **v) {
  int N = atoi(v[2]), n = atoi(v[3]), keep = atoi(v[4]); double H = atof(v[5]); int big = atoi(v[6]); long nw = atol(v[7]);
  double *P = rd(v[1], "planets.bin", (size_t)N * 12 * NB * 3, 8), *X = rd(v[1], "start.bin", (size_t)n * 6, 8), *A = rd(v[1], "rk.bin", 156, 8), *B = A + 144;
  int *W = rd(v[1], "want.bin", nw * 2, 4); long w0 = 0;
  double *K = malloc((size_t)12 * n * 48), *Y = malloc((size_t)n * 48); char f[1024]; snprintf(f, sizeof f, "%s/out.bin", v[1]); FILE *o = fopen(f, "wb");
  for (; w0 < nw && W[2*w0] == 0; w0++) fwrite(X + (size_t)W[2*w0+1]*6, 48, 1, o);
  for (int s = 0; s < N && w0 < nw; s++) {
    for (int q = 0; q < 12; q++) {
      const double *p = P + ((size_t)s * 12 + q) * NB * 3;
#pragma omp parallel for schedule(static)
      for (int i = 0; i < n; i++) for (int d = 0; d < 6; d++) { double a = 0; for (int l = 0; l < q; l++) a += A[q * 12 + l] * K[((size_t)l * n + i) * 6 + d]; Y[(size_t)i * 6 + d] = X[(size_t)i * 6 + d] + H * a; }
      double bp[16][3]; for (int b = 0; b < big; b++) for (int d = 0; d < 3; d++) bp[b][d] = Y[(size_t)b * 6 + d];
#pragma omp parallel for schedule(static)
      for (int i = 0; i < n; i++) {
        const double *y = Y + (size_t)i * 6; double *k = K + ((size_t)q * n + i) * 6, a0=0,a1=0,a2=0;
        for (int b = 0; b < NB; b++) { double x = p[b * 3] - y[0], w = p[b * 3 + 1] - y[1], z = p[b * 3 + 2] - y[2], r2 = x * x + w * w + z * z, g = GM[b] / (r2 * sqrt(r2)); a0 += g * x; a1 += g * w; a2 += g * z; }
        for (int b = 0; b < big; b++) { double x = bp[b][0] - y[0], w = bp[b][1] - y[1], z = bp[b][2] - y[2], r2 = x * x + w * w + z * z; double g = r2 < 1e-9 ? 0 : GA[b] / (r2 * sqrt(r2)); a0 += g * x; a1 += g * w; a2 += g * z; }
        double x = y[0] - p[0], w = y[1] - p[1], z = y[2] - p[2], r = sqrt(x * x + w * w + z * z), v2 = y[3] * y[3] + y[4] * y[4] + y[5] * y[5], rv = x * y[3] + w * y[4] + z * y[5], g = GM[0] / (C2 * r * r * r), e = 4 * GM[0] / r - v2;
        k[0] = y[3]; k[1] = y[4]; k[2] = y[5]; k[3] = a0 + g * (e * x + 4 * rv * y[3]); k[4] = a1 + g * (e * w + 4 * rv * y[4]); k[5] = a2 + g * (e * z + 4 * rv * y[5]);
      }
    }
#pragma omp parallel for schedule(static)
    for (int i = 0; i < n; i++) for (int d = 0; d < 6; d++) { double a = 0; for (int l = 0; l < 12; l++) a += B[l] * K[((size_t)l * n + i) * 6 + d]; X[(size_t)i * 6 + d] += H * a; }
    if ((s + 1) % keep == 0) { int node = (s + 1) / keep; for (; w0 < nw && W[2*w0] == node; w0++) fwrite(X + (size_t)W[2*w0+1]*6, 48, 1, o); }
  }
  fclose(o); if (w0 != nw) { fprintf(stderr, "%ld of %ld written\n", w0, nw); return 1; } return 0;
}
