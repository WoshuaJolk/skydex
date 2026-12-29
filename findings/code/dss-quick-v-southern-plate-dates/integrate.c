/* Asteroids as test particles: Sun, planets, Moon, Pluto, the four largest asteroids and the Sun's relativistic term.
   Fixed-step Dormand-Prince 8th order. Called by orbits.py: integrate DIR STEPS N KEEP STEP FIRST CERES PALLAS VESTA HYGIEA */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#define NB 11
static const double GM[NB] = {0.2959122082855911e-3, 4.91254957186794e-11, 7.24345233269844e-10, 8.887692390113509e-10, 1.093189565989898e-11, 9.54954869562239e-11,
                              2.82534584085505e-7, 8.45970607330847e-8, 1.29202482579265e-8, 1.52435910924974e-8, 2.17844105199052e-12};
static const double GA[4] = {1.3923e-13, 3.0471e-14, 3.8547e-14, 1.2130e-14}, C2 = 173.1446326742403 * 173.1446326742403;
static double *rd(const char *d, const char *n, size_t k) {
  char f[1024]; snprintf(f, sizeof f, "%s/%s", d, n); FILE *h = fopen(f, "rb"); double *p = malloc(k * 8);
  if (!h || fread(p, 8, k, h) != k) { fprintf(stderr, "cannot read %s\n", f); exit(1); } fclose(h); return p; }
int main(int c, char **v) {
  if (c < 11) return 1;
  int N = atoi(v[2]), n = atoi(v[3]), keep = atoi(v[4]), first = atoi(v[6]), big[4]; double H = atof(v[5]); for (int i = 0; i < 4; i++) big[i] = atoi(v[7 + i]);
  double *P = rd(v[1], "planets.bin", (size_t)N * 12 * NB * 3), *X = rd(v[1], "start.bin", (size_t)n * 6), *A = rd(v[1], "rk.bin", 156), *B = A + 144;
  double *K = malloc((size_t)12 * n * 48), *Y = malloc((size_t)n * 48); char f[1024]; snprintf(f, sizeof f, "%s/states.bin", v[1]); FILE *o = fopen(f, "wb"); if (!o) return 1;
  for (int s = 0; s < N; s++) {
    for (int q = 0; q < 12; q++) {
      const double *p = P + ((size_t)s * 12 + q) * NB * 3;
#pragma omp parallel for schedule(static)
      for (int i = 0; i < n; i++) for (int d = 0; d < 6; d++) { double a = 0; for (int l = 0; l < q; l++) a += A[q * 12 + l] * K[((size_t)l * n + i) * 6 + d]; Y[(size_t)i * 6 + d] = X[(size_t)i * 6 + d] + H * a; }
      double bp[4][3]; for (int b = 0; b < 4; b++) for (int d = 0; d < 3; d++) bp[b][d] = Y[(size_t)big[b] * 6 + d];
#pragma omp parallel for schedule(static)
      for (int i = 0; i < n; i++) {
        const double *y = Y + (size_t)i * 6; double *k = K + ((size_t)q * n + i) * 6, a[3] = {0, 0, 0};
        for (int b = 0; b < NB; b++) { double x = p[b * 3] - y[0], w = p[b * 3 + 1] - y[1], z = p[b * 3 + 2] - y[2], r2 = x * x + w * w + z * z, g = GM[b] / (r2 * sqrt(r2)); a[0] += g * x; a[1] += g * w; a[2] += g * z; }
        for (int b = 0; b < 4; b++) if (i != big[b]) { double x = bp[b][0] - y[0], w = bp[b][1] - y[1], z = bp[b][2] - y[2], r2 = x * x + w * w + z * z + 1e-12, g = GA[b] / (r2 * sqrt(r2)); a[0] += g * x; a[1] += g * w; a[2] += g * z; }
        double x = y[0] - p[0], w = y[1] - p[1], z = y[2] - p[2], r = sqrt(x * x + w * w + z * z), v2 = y[3] * y[3] + y[4] * y[4] + y[5] * y[5], rv = x * y[3] + w * y[4] + z * y[5], g = GM[0] / (C2 * r * r * r), e = 4 * GM[0] / r - v2;
        k[0] = y[3]; k[1] = y[4]; k[2] = y[5]; k[3] = a[0] + g * (e * x + 4 * rv * y[3]); k[4] = a[1] + g * (e * w + 4 * rv * y[4]); k[5] = a[2] + g * (e * z + 4 * rv * y[5]);
      }
    }
#pragma omp parallel for schedule(static)
    for (int i = 0; i < n; i++) for (int d = 0; d < 6; d++) { double a = 0; for (int l = 0; l < 12; l++) a += B[l] * K[((size_t)l * n + i) * 6 + d]; X[(size_t)i * 6 + d] += H * a; }
    if ((s + 1) % keep == 0 && (s + 1) / keep >= first) fwrite(X, 48, n, o);
  }
  return fclose(o);
}
