/* Two eclipses of constant depth and any shape, tried at every period. usage: all_periods FILE SHORTEST LONGEST HALFWIDTH (days)
   FILE: number of points (int64), then times, light lost, weights (doubles). Prints the 15 best distinct periods and their gain in chi-square.
   At each period the orbit is cut in bins of a third of a half width. A dip is a window of 7 bins, each with its own depth (never negative); the two best windows that do not overlap count.
   The gain is reduced by 2 for each of the 14 depths. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int main(int argc, char **v) {
  long n; FILE *f = fopen(v[1], "rb"); if (!f || fread(&n, 8, 1, f) != 1) return 1;
  double *t = malloc(8 * n), *d = malloc(8 * n), *w = malloc(8 * n), hw = atof(v[4]); if (fread(t, 8, n, f) + fread(d, 8, n, f) + fread(w, 8, n, f) != 3 * n) return 1;
  double T = t[n - 1] - t[0], t0 = t[0], bg[400], bp[400]; int nb = 0; static double C[4096], S[4096], G[4096], A[4096]; enum { W = 7 };
  for (long i = 0; i < n; i++) { t[i] -= t0; d[i] *= w[i]; }
  for (double q = 1 / atof(v[3]); q < 1 / atof(v[2]); q *= 1 + .3 * hw / T) {
    int N = ceil(3 / (hw * q)); if (N > 4000) N = 4000; if (N < 24) N = 24; memset(C, 0, 8 * N); memset(S, 0, 8 * N);
    for (long i = 0; i < n; i++) { double p = t[i] * q; int k = (p - (long)p) * N; C[k] += w[i]; S[k] += d[i]; }
    double s = 0, best = 0, second = 0; int j = 0;
    for (int k = 0; k < N; k++) G[k] = S[k] > 0 && C[k] > 0 ? S[k] * S[k] / C[k] : 0;
    for (int k = 0; k < W; k++) s += G[k];
    for (int k = 0; k < N; k++) { A[k] = s; if (s > best) best = s, j = k; s += G[(k + W) % N] - G[k]; }
    for (int k = 0; k < N; k++) { int x = abs(k - j); if (N - x < x) x = N - x; if (x >= W && A[k] > second) second = A[k]; }
    double g = best + second - 28; int h = -1, m = 0;
    for (int k = 0; k < nb; k++) { if (fabs(bp[k] * q - 1) < 3e-4) h = k; if (bg[k] < bg[m]) m = k; }
    if (h >= 0) { if (g > bg[h]) bg[h] = g, bp[h] = 1 / q; } else if (nb < 200) bg[nb] = g, bp[nb++] = 1 / q; else if (g > bg[m]) bg[m] = g, bp[m] = 1 / q;
  }
  for (int r = 0; r < 15 && r < nb; r++) { int m = 0; for (int k = 1; k < nb; k++) if (bg[k] > bg[m]) m = k; printf("%.6f %.1f\n", bp[m], bg[m]); bg[m] = -1; }
  return 0;
}
