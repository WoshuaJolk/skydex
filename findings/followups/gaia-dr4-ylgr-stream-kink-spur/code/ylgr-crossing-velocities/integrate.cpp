// Fixed smooth Galaxy. Units are kpc and km/s.
// Symplectic sixth-order composition, Yoshida (1990), coefficients for solution A.
// Compile with g++ -O3 -shared -fPIC integrate.cpp -o liborbit.so
#include <cmath>

static inline void force(double* a,const double* x,const double* p) {
    const double k=43009.1727;
    double R=x[0]*x[0]+x[1]*x[1], z=x[2]*x[2], r=std::sqrt(R+z);
    double h=std::sqrt(z+p[1]*p[1]), S=p[0]+h, B=r+p[3], Q=p[6]*p[6];
    double t=R+S*S, disk=-k*p[2]/(t*std::sqrt(t));
    double bulge=-k*p[4]/(r*B*B), halo=-p[7]/(R+z/Q+p[5]*p[5]);
    a[0]=(disk+bulge+halo)*x[0];
    a[1]=(disk+bulge+halo)*x[1];
    a[2]=(disk*S/h+bulge+halo/Q)*x[2];
}

static inline void yoshida6(double* s,double* a,const double* p,double dt) {
    const double w1=-1.17767998417887100694641568, w2=.23557321335935813368479318;
    const double w3=.78451361047755726381949763, w0=1.-2.*(w1+w2+w3);
    const double dj[7]={w3,w2,w1,w0,w1,w2,w3};
    for(int j=0;j<7;j++) {
        double h=dj[j]*dt;
        for(int i=0;i<3;i++) {
            s[i+3]+=h*.5*a[i];
            s[i]+=h*s[i+3];
        }
        force(a,s,p);
        for(int i=0;i<3;i++)s[i+3]+=h*.5*a[i];
    }
}

extern "C" void hd(double* states,const double* p,int nobj,int n,double dt) {
    for(int j=0;j<nobj;j++) {
        double* s=states+6*j,a[3];
        force(a,s,p);
        for(int k=0;k<n;k++)yoshida6(s,a,p,dt);
    }
}

// For each star and cluster, maximize a straight-line Plummer impulse estimate over
// interior local minima closer than max_b kpc. Orbits stay uncoupled. We search
// every integration interval for an interior minimum of the chord separation.
#include <vector>
#include <algorithm>
extern "C" void encounters(
    const double *initial, const double *pot, int nobj, int nc, int nstep, double dt,
    int subdivisions, double max_b, const double *mass, const double *scale,
    double *dist, double *vel, double *at, double *imp, double *count
) {
    const int total = nobj + nc;
    const double max2 = max_b * max_b;
    std::vector<double> z(initial, initial + 6*total), accel(3*total), last(z);
    for (int j = 0; j < total; j++) force(accel.data() + 3*j, z.data() + 6*j, pot);
    for (int k = 0; k < nstep; k++) {
        last = z;
        for (int j = 0; j < total; j++) {
            for (int h = 0; h < subdivisions; h++) {
                yoshida6(z.data() + 6*j, accel.data() + 3*j, pot, dt / subdivisions);
            }
        }
        for (int i = 0; i < nobj; i++) {
            for (int j = 0; j < nc; j++) {
                int h = j + nobj;
                int a = i * nc + j;
                double r[3], dr[3], r2 = 0., rv = 0., v2 = 0.;
                for (int c = 0; c < 3; c++) {
                    r[c] = last[i*6+c] - last[h*6+c];
                    dr[c] = z[i*6+c] - z[h*6+c] - r[c];
                    r2 += r[c]*r[c];
                    rv += r[c]*dr[c];
                    v2 += dr[c]*dr[c];
                }
                if (rv >= 0 || -rv > v2) continue;
                double f = -rv / v2;
                double d2 = std::max(0., r2 + f*rv);
                if (d2 > max2) continue;
                double vrel2 = 0.;
                for (int c = 3; c < 6; c++) {
                    double u = last[i*6+c] - last[h*6+c];
                    double v = z[i*6+c] - z[h*6+c];
                    double t = u + f*(v-u);
                    vrel2 += t*t;
                }
                double b = std::sqrt(d2);
                double v = std::sqrt(vrel2);
                double kick = 2.*4.30091727e-6 * mass[j] * b / ((d2 + scale[j]*scale[j]) * v);
                count[a] += 1;
                if (kick > imp[a]) {
                    dist[a] = b;
                    vel[a] = v;
                    at[a] = k + f;
                    imp[a] = kick;
                }
            }
        }
    }
}
